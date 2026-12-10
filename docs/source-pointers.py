#!/usr/bin/env python3
"""Source pointers: a source text that lives in someone else's public git repository, pinned to a commit.

PROPOSED, NOT LANDED.  The convention is section 4.8 of docs/directory-conventions.md; the schema is
docs/source-pointer.schema.json; this tool is its reference implementation (standard library and git only).

  python3 -I source-pointers.py check DIR...            offline.  Validate every *.pointer.json under DIR.
  python3 -I source-pointers.py fetch DIR... [--cache C]       fill the cache with the pinned commits (a depth-1 treeless
                                                         partial clone, no checkout), and check that each pinned blob id
                                                         is what git says the path holds at the pinned commit.
  python3 -I source-pointers.py materialise DIR OUT [--cache C]
                                                         write OUT/<source_id>.txt for every pointer in DIR, each one
                                                         checked against its blob pin and its text_sha256.  OUT is the folder
                                                         srcrefs.py reads (it looks up src:ID:N in ID.txt beside RAW).

Exit 0: nothing wrong.  Exit 1: a finding (printed as `FAIL file: reason`).  Exit 2: the tool could not run (no git).
A run that finds no pointer file at all is a finding, not a pass: a mistyped path must not look like a clean check.

What a pointer is.  One file, `<source_id>.pointer.json`, in the place where `<source_id>.txt` and `<source_id>.meta.json`
would be.  It names the repository, the COMMIT (40 hex digits, mandatory: a branch name pins nothing), the path, the git
blob id of the file at that commit, a named view (the fixed transformation from the file's bytes to the text the
quotations are checked against), the sha256 of that text, the retrieval date, whether the text is authoritative, and the
licence basis.  A pointer with no commit, a short commit, or a ref alone is refused.

What `fetch` costs.  A depth-1 treeless fetch of one commit is a few hundred kilobytes; naming a path then makes git fetch the
trees on the way to it: 177 MB for germany-law at one commit, 66 and 70 seconds from an empty cache in two runs (measured 2026-12-03).  A
checkout of the same paths (not done here) pulled about 1 GB.  The cache is OUTSIDE the repository, in
$COMMONS_SOURCE_CACHE or ~/.cache/commons-sources, one folder per owner and repository; on a machine with a small internal
disk, point the variable at a bigger volume.  The tool refuses a cache inside the repository, however the path is spelled.

Network.  Only `fetch` talks to a network, and only to https://github.com/<owner>/<repo>.git (or to $COMMONS_SOURCE_GITHUB_BASE,
which exists so the tests can use a local repository).  `check` and `materialise` read the cache and never fetch: a blob or tree
the cache lacks is an error that says to run fetch first.  The tool clears every GIT_* variable from the environment of the git
commands it runs, so a GIT_DIR left by a hook cannot point it at another repository.  It never writes inside the repository.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

SCHEMA = "commons-source-pointer/1"
# Patterns are used with re.fullmatch, so a trailing newline never matches (Python's `$` alone would let one through).
P_HEX40 = r"^[0-9a-f]{40}$"
P_HEX64 = r"^[0-9a-f]{64}$"
P_SOURCE_ID = r"^[A-Za-z][A-Za-z0-9_.-]*$"
P_REPO_PART = r"^[A-Za-z0-9][A-Za-z0-9_.-]*$"
P_DATE = r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$"
HEX40, HEX64, SOURCE_ID, REPO_PART, DATE = (re.compile(p) for p in (P_HEX40, P_HEX64, P_SOURCE_ID, P_REPO_PART, P_DATE))
TOP_REQUIRED = ("schema", "source_id", "title", "source", "view", "text_sha256", "retrieved", "authoritative", "licence", "origin")
TOP_OPTIONAL = ("notes", "status_checked", "unreachable_since")
SOURCE_REQUIRED = ("host", "repo", "commit", "path", "blob")
SOURCE_OPTIONAL = ("ref",)
LICENCE_REQUIRED = ("statement", "basis")
LICENCE_OPTIONAL = ("url",)
ORIGIN_REQUIRED = ("landing_url", "kind")
ORIGIN_OPTIONAL = ("note",)
HOSTS = ("github",)
BAD_CHARS = re.compile("[\x00-\x1f\x7f\u0085  ]")


# ---- views: the fixed transformation from the fetched file to the text the quotations are checked against -------------

MARKER = re.compile(r"(\(\w+\)|\w+\.|[a-z]\))")


def view_verbatim(raw, title):
    """verbatim/1.  The file's text as it is; its first line must be the pointer's title."""
    if raw.split("\n", 1)[0] != title:
        raise ValueError("verbatim/1: the file's first line is not the pointer's title")
    return raw


def view_lexifina_md_1(raw, title):
    """lexifina-md/1.  The file is `# <heading, possibly over several lines>`, a blank line, then the norm's paragraphs.
    The heading block (from the `# ` line to the first blank line) is replaced by `title`; blank lines are dropped;
    leading and trailing white space is stripped from every line; a line that is only a list marker ((1), a), 1.) is
    joined, with one space, to the line after it.  Footnotes are not in the file, so they are not in the text.
    The title is the pointer's, not the file's: line 1 of the text is identical to the pointer by construction."""
    lines = raw.split("\n")
    if not lines or not lines[0].startswith("# "):
        raise ValueError("lexifina-md/1: the file does not start with a '# ' heading line")
    i = 1
    while i < len(lines) and lines[i].strip() != "":
        i += 1
    body = [ln.strip() for ln in lines[i:] if ln.strip() != ""]
    out, j = [], 0
    while j < len(body):
        if MARKER.fullmatch(body[j]) and j + 1 < len(body):
            out.append(body[j] + " " + body[j + 1])
            j += 2
        else:
            out.append(body[j])
            j += 1
    return title + "\n" + "\n".join(out) + "\n"


VIEWS = {"verbatim/1": view_verbatim, "lexifina-md/1": view_lexifina_md_1}


# ---- loading and validation --------------------------------------------------------------------------------------------

class PointerFileError(Exception):
    pass


def _no_dups(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise PointerFileError(f"duplicate key {k!r} (the last would win and the first would stay hidden)")
        d[k] = v
    return d


def _no_const(name):
    raise PointerFileError(f"{name} is not allowed in a pointer")


def load(path):
    """Read a pointer file strictly: UTF-8, no duplicate keys, no NaN or Infinity, an object at the top."""
    try:
        with open(path, "rb") as f:
            data = f.read()
        text = data.decode("utf-8")
        doc = json.loads(text, object_pairs_hook=_no_dups, parse_constant=_no_const)
    except (OSError, UnicodeDecodeError, ValueError, RecursionError) as e:
        raise PointerFileError(f"cannot read: {type(e).__name__}: {e}") from None
    if not isinstance(doc, dict):
        raise PointerFileError("not a JSON object")
    return doc


def iso(s):
    if not (isinstance(s, str) and DATE.fullmatch(s)):
        return None
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


def is_text(v):
    """A string that is non-empty after stripping, has no control or line-separator characters, and no edge white space."""
    return isinstance(v, str) and v.strip() != "" and v == v.strip() and not BAD_CHARS.search(v)


def valid_repo(r):
    if not (isinstance(r, str) and r.count("/") == 1):
        return False
    return all(REPO_PART.fullmatch(p) and ".." not in p and not p.endswith(".git") and p not in (".", "..") for p in r.split("/"))


def valid_path(p):
    if not is_text(p) or "\\" in p or "%" in p or p.endswith("/"):
        return False
    return all(seg not in ("", ".", "..") for seg in p.split("/"))


def validate(doc, stem):
    """Return a list of reasons the pointer is refused (empty: accepted)."""
    bad = []
    if not isinstance(doc, dict):
        return ["not a JSON object"]

    def block(name, d, req, opt):
        if not isinstance(d, dict):
            bad.append(f"{name}: must be an object")
            return False
        miss = [k for k in req if k not in d or d[k] in (None, "")]
        if miss:
            bad.append(f"{name}: missing {', '.join(miss)}")
        extra = [k for k in d if k not in req and k not in opt]
        if extra:
            bad.append(f"{name}: unknown key {', '.join(extra)}")
        return not miss

    block("pointer", doc, TOP_REQUIRED, TOP_OPTIONAL)
    if "schema" in doc and doc["schema"] != SCHEMA:
        bad.append(f"schema must be {SCHEMA!r}")
    sid = doc.get("source_id")
    if sid is not None:
        if not (isinstance(sid, str) and SOURCE_ID.fullmatch(sid)):
            bad.append("source_id must be ASCII letters, digits and ._- , starting with a letter")
        elif sid != stem:
            bad.append(f"source_id {sid!r} is not the file's own stem {stem!r}")
    if "title" in doc and not is_text(doc["title"]):
        bad.append("title must be one non-empty line of text with no control characters")
    src = doc.get("source")
    if block("source", src, SOURCE_REQUIRED, SOURCE_OPTIONAL) or isinstance(src, dict):
        if "host" in src and src["host"] not in HOSTS:
            bad.append(f"source.host must be one of {', '.join(HOSTS)}")
        if "commit" not in src or src.get("commit") in (None, ""):
            bad.append("source.commit is mandatory: a pointer with no commit pin is refused (a ref alone pins nothing)")
        elif not (isinstance(src["commit"], str) and HEX40.fullmatch(src["commit"])):
            bad.append("source.commit must be 40 lowercase hex digits (a full commit id, not a branch, a tag or a short id)")
        if "repo" in src and not valid_repo(src["repo"]):
            bad.append("source.repo must be <owner>/<name>: letters, digits and ._-, starting with a letter or digit, no '..', no '.git' suffix")
        if "path" in src and not valid_path(src["path"]):
            bad.append("source.path must be a relative path inside the repository: no '.', '..' or empty segment, no trailing '/', no backslash, no percent sign, no control characters")
        if "blob" in src and not (isinstance(src["blob"], str) and HEX40.fullmatch(src["blob"])):
            bad.append("source.blob must be 40 lowercase hex digits (the git blob id of the file at the commit)")
        if "ref" in src and not is_text(src["ref"]):
            bad.append("source.ref must be a non-empty line of text")
    if "view" in doc and not (isinstance(doc["view"], str) and doc["view"] in VIEWS):
        bad.append(f"view must be one of {', '.join(sorted(VIEWS))}")
    if "text_sha256" in doc and not (isinstance(doc["text_sha256"], str) and HEX64.fullmatch(doc["text_sha256"])):
        bad.append("text_sha256 must be 64 lowercase hex digits")
    for key in ("retrieved", "status_checked", "unreachable_since"):
        if key in doc and iso(doc[key]) is None:
            bad.append(f"{key} must be an ISO date, YYYY-MM-DD")
    if "authoritative" in doc and not isinstance(doc["authoritative"], bool):
        bad.append("authoritative must be true or false (not a string or a number)")
    if "notes" in doc and not (isinstance(doc["notes"], str) and doc["notes"].strip()):
        bad.append("notes must be a non-empty string")
    if "licence" in doc and block("licence", doc["licence"], LICENCE_REQUIRED, LICENCE_OPTIONAL):
        lic = doc["licence"]
        for k in ("statement", "basis"):
            if not (isinstance(lic[k], str) and lic[k].strip()):
                bad.append(f"licence.{k} must be a non-empty string")
        if "url" in lic and not (isinstance(lic["url"], str) and lic["url"].startswith("https://") and len(lic["url"]) > len("https://")):
            bad.append("licence.url must be an https URL")
    if "origin" in doc and block("origin", doc["origin"], ORIGIN_REQUIRED, ORIGIN_OPTIONAL):
        o = doc["origin"]
        u = o["landing_url"]
        if not (isinstance(u, str) and u.startswith("https://") and "/" not in u[8:].split("/")[0] and u[8:].split("/")[0] != "" and not BAD_CHARS.search(u)):
            bad.append("origin.landing_url must be an https URL with a host")
        if not is_text(o["kind"]):
            bad.append("origin.kind must be a non-empty line of text")
        if "note" in o and not (isinstance(o["note"], str) and o["note"].strip()):
            bad.append("origin.note must be a non-empty string")
    return bad


def pointer_files(paths):
    """Yield (path, problem) for every pointer file under the given folders or files; problem is None for a good name."""
    for d in paths:
        if os.path.isfile(d) or os.path.islink(d):
            yield d, (None if d.endswith(".pointer.json") else "not named <source_id>.pointer.json")
            continue
        for dp, dn, fn in os.walk(d):
            dn[:] = sorted(x for x in dn if x not in (".git", "node_modules"))
            for f in sorted(fn):
                if f.lower().endswith(".pointer.json"):
                    yield os.path.join(dp, f), (None if f.endswith(".pointer.json") else "named like a pointer but not exactly <source_id>.pointer.json (case matters)")


def stem_of(pf):
    return os.path.basename(pf)[: -len(".pointer.json")]


def scan(paths):
    """Return (pointers [(path, doc)], findings).  Refuses: a missing folder, no pointer at all, a symlink, a bad name,
    two pointers with one source id (they would overwrite each other in one materialised folder)."""
    findings, found, seen = [], [], {}
    for p in paths:
        if not os.path.exists(p):
            findings.append(f"{p}: does not exist")
    for pf, problem in pointer_files([p for p in paths if os.path.exists(p)]):
        if problem:
            findings.append(f"{pf}: {problem}")
            continue
        if os.path.islink(pf):
            findings.append(f"{pf}: a symbolic link is refused (the pointer must be the file itself)")
            continue
        stem = stem_of(pf)
        if stem in seen:
            findings.append(f"{pf}: source id {stem!r} is also used by {seen[stem]}; the materialised files would overwrite each other")
            continue
        seen[stem] = pf
        try:
            doc = load(pf)
        except PointerFileError as e:
            findings.append(f"{pf}: {e}")
            continue
        for reason in validate(doc, stem):
            findings.append(f"{pf}: {reason}")
        for twin in (stem + ".txt", stem + ".meta.json"):
            if os.path.exists(os.path.join(os.path.dirname(pf), twin)):
                findings.append(f"{pf}: {twin} sits beside it: one source, one form (a vendored pair or a pointer, not both)")
        found.append((pf, doc))
    if not found and not findings:
        findings.append(f"{', '.join(paths)}: found no *.pointer.json file (a clean check must have looked at something)")
    return found, findings


def cmd_check(args):
    found, findings = scan(args.dirs)
    for line in findings:
        print("FAIL " + line)
    print(f"source pointers: {len(found)} read, {len(findings)} finding(s)")
    return 1 if findings else 0


# ---- cache and git ----------------------------------------------------------------------------------------------------

def repo_root():
    return os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def inside(path, root):
    """True if path is root or lies inside it, comparing by file identity so that case and symlinks cannot hide it."""
    p = os.path.realpath(path)
    while True:
        if os.path.exists(p) and os.path.samefile(p, root):
            return True
        parent = os.path.dirname(p)
        if parent == p:
            return False
        p = parent


def cache_dir(arg):
    c = os.path.realpath(os.path.expanduser(arg or os.environ.get("COMMONS_SOURCE_CACHE") or "~/.cache/commons-sources"))
    if inside(c, repo_root()):
        raise SystemExit(f"the cache {c} is inside the repository {repo_root()}: refused (a fetched source must never be committed by accident)")
    return c


def git(cwd, *a, check=True, lazy=True):
    """Run git in cwd with every GIT_* variable cleared; lazy=False forbids fetching a missing object."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env["GIT_TERMINAL_PROMPT"] = "0"
    if not lazy:
        env["GIT_NO_LAZY_FETCH"] = "1"
    p = subprocess.run(["git", *a], cwd=cwd, capture_output=True, env=env)
    if check and p.returncode != 0:
        raise RuntimeError(f"git {' '.join(a)}: {p.stderr.decode('utf-8', 'replace').strip()}")
    return p


def remote_url(repo):
    base = os.environ.get("COMMONS_SOURCE_GITHUB_BASE", "https://github.com/")
    return f"{base}{repo}" + ("" if base.startswith("file:") else ".git")


def repo_cache(cache, repo):
    d = os.path.join(cache, *repo.split("/"))
    if not os.path.isdir(os.path.join(d, ".git")):
        os.makedirs(d, exist_ok=True)
        git(d, "init", "-q", ".")
        git(d, "remote", "add", "origin", remote_url(repo))
        git(d, "config", "extensions.partialClone", "origin")
        git(d, "config", "remote.origin.promisor", "true")
        git(d, "config", "remote.origin.partialclonefilter", "tree:0")
        if os.environ.get("COMMONS_SOURCE_GITHUB_BASE", "").startswith("file:"):
            git(d, "config", "protocol.file.allow", "always")
    have = git(d, "config", "--get", "remote.origin.url", check=False).stdout.decode().strip()
    if have != remote_url(repo):
        raise RuntimeError(f"the cache folder {d} points at {have!r}, not at {remote_url(repo)!r}: refused (delete it to start again)")
    return d


def ensure_commit(d, commit):
    """Fetch the commit alone (depth 1, no trees, no blobs) unless an earlier fetch recorded it.
    The record is a file, not `git cat-file -e`: in a partial clone git answers a probe for a missing commit by
    fetching it lazily from the promisor remote with no depth limit, which pulled the whole history (47 million
    objects, 6.8 GB, measured 2026-12-03 on germany-law) before this was found."""
    marker = os.path.join(d, ".git", "commons-fetched-commits")
    have = set(open(marker).read().split()) if os.path.exists(marker) else set()
    if commit not in have:
        git(d, "fetch", "-q", "--no-tags", "--depth=1", "--filter=tree:0", "origin", commit)
        with open(marker, "a") as f:
            f.write(commit + "\n")


def cmd_fetch(args):
    cache = cache_dir(args.cache)
    found, findings = scan(args.dirs)
    n = 0
    if not findings:
        for pf, doc in found:
            s = doc["source"]
            try:
                d = repo_cache(cache, s["repo"])
                ensure_commit(d, s["commit"])
                got = git(d, "rev-parse", f"{s['commit']}:{s['path']}").stdout.decode().strip()
                if got != s["blob"]:
                    findings.append(f"{pf}: the pinned blob {s['blob'][:12]} is not what {s['path']} holds at {s['commit'][:12]} ({got[:12]})")
                    continue
                git(d, "cat-file", "blob", s["blob"])  # fetches the blob if the cache lacks it
                n += 1
            except (RuntimeError, OSError) as e:
                findings.append(f"{pf}: {e}")
    for line in findings:
        print("FAIL " + line)
    print(f"fetched into {cache}: {n} source(s) pinned and present, {len(findings)} finding(s)")
    return 1 if findings else 0


def materialise_one(cache, doc):
    """The text of one pointer, from the cache only (no network).  Checks the pin (commit:path is the pinned blob), the blob's own
    hash, and the view."""
    s = doc["source"]
    d = os.path.join(cache, *s["repo"].split("/"))
    if not os.path.isdir(os.path.join(d, ".git")):
        raise RuntimeError(f"the cache has no clone of {s['repo']}: run fetch first")
    try:
        at = git(d, "rev-parse", f"{s['commit']}:{s['path']}", lazy=False).stdout.decode().strip()
        blob = git(d, "cat-file", "blob", s["blob"], lazy=False).stdout
    except RuntimeError as e:
        raise RuntimeError(f"the cache lacks what the pointer pins ({e}); run fetch first") from None
    if at != s["blob"]:
        raise RuntimeError(f"the pinned blob {s['blob'][:12]} is not what {s['path']} holds at {s['commit'][:12]} ({at[:12]})")
    h = hashlib.sha1(b"blob %d\0" % len(blob) + blob).hexdigest()
    if h != s["blob"]:
        raise RuntimeError(f"the cached blob does not hash to {s['blob'][:12]} ({h[:12]})")
    return VIEWS[doc["view"]](blob.decode("utf-8"), doc["title"])


def cmd_materialise(args):
    cache = cache_dir(args.cache)
    out = os.path.realpath(args.out)
    if inside(out, repo_root()):
        raise SystemExit(f"the output {out} is inside the repository: refused")
    found, findings = scan([args.dir])
    n = 0
    if not findings:
        os.makedirs(out, exist_ok=True)
        for pf, doc in found:
            try:
                text = materialise_one(cache, doc)
            except (RuntimeError, ValueError, UnicodeDecodeError) as e:
                findings.append(f"{pf}: {e}")
                continue
            got = hashlib.sha256(text.encode("utf-8")).hexdigest()
            if got != doc["text_sha256"]:
                findings.append(f"{pf}: the text differs from the one the pointer pins (sha256 {got[:12]}, pinned {doc['text_sha256'][:12]})")
                continue
            with open(os.path.join(out, stem_of(pf) + ".txt"), "w", encoding="utf-8", newline="") as f:
                f.write(text)
            n += 1
    for line in findings:
        print("FAIL " + line)
    print(f"materialised into {out}: {n} source(s), {len(findings)} finding(s)")
    return 1 if findings else 0


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("dirs", nargs="+")
    f = sub.add_parser("fetch"); f.add_argument("dirs", nargs="+"); f.add_argument("--cache")
    m = sub.add_parser("materialise"); m.add_argument("dir"); m.add_argument("out"); m.add_argument("--cache")
    a = ap.parse_args(argv)
    try:
        subprocess.run(["git", "--version"], capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        print("git is not available", file=sys.stderr)
        return 2
    return {"check": cmd_check, "fetch": cmd_fetch, "materialise": cmd_materialise}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
