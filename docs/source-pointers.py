#!/usr/bin/env python3
"""Source pointers: a source text that lives in someone else's public git repository, pinned to a commit.

PROPOSED, NOT LANDED.  The convention is section 4.8 of docs/directory-conventions.md; the schema is
docs/source-pointer.schema.json; this tool is its reference implementation (standard library and git only).

  python3 -I source-pointers.py check DIR...            offline.  Validate every *.pointer.json under DIR.
  python3 -I source-pointers.py fetch DIR... [--cache C]       fill the cache with the pinned commits (sparse, treeless),
                                                         and check that each pinned blob id is what git says the path holds.
  python3 -I source-pointers.py materialise DIR OUT [--cache C]
                                                         write OUT/<source_id>.txt for every pointer in DIR, each one
                                                         checked against its text_sha256.  OUT is the folder srcrefs.py
                                                         reads (it looks up src:ID:N in ID.txt beside RAW).

Exit 0: nothing wrong.  Exit 1: a finding (printed as `file: reason`).  Exit 2: the tool could not run (no git, bad usage).

What a pointer is.  One file, `<source_id>.pointer.json`, in the place where `<source_id>.txt` and `<source_id>.meta.json`
would be.  It names the repository, the COMMIT (40 hex digits, mandatory: a branch name pins nothing), the path, the git
blob id of the file at that commit, a named view (the fixed transformation from the file's bytes to the text the
quotations are checked against), the sha256 of that text, the retrieval date, whether the text is authoritative, and the
licence basis.  A pointer with no commit, a short commit, or a ref alone is refused.

What `fetch` costs.  A depth-1 treeless fetch of one commit is a few hundred kilobytes; naming a path then makes git fetch the
trees on the way to it, and for a very large repository that is hundreds of megabytes (germany-law: about 1 GB, measured
2026-12-03).  The cache is therefore OUTSIDE the repository, in $COMMONS_SOURCE_CACHE or ~/.cache/commons-sources; on a
machine with a small internal disk, point the variable at a bigger volume.  The tool refuses a cache inside the repository.

No network at `check` and `materialise`.  `fetch` talks only to https://github.com/<repo>.git (or to
$COMMONS_SOURCE_GITHUB_BASE, which exists so the tests can use a local repository).  It never writes inside the repository.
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
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
SOURCE_ID = re.compile(r"^[A-Za-z][\w.-]*$")
REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
TOP_REQUIRED = ("schema", "source_id", "title", "source", "view", "text_sha256", "retrieved", "authoritative", "licence", "origin")
TOP_OPTIONAL = ("notes", "status_checked", "unreachable_since")
SOURCE_REQUIRED = ("host", "repo", "commit", "path", "blob")
SOURCE_OPTIONAL = ("ref",)
LICENCE_REQUIRED = ("statement", "basis")
LICENCE_OPTIONAL = ("url",)
ORIGIN_REQUIRED = ("landing_url", "kind")
ORIGIN_OPTIONAL = ("note",)
HOSTS = ("github",)


# ---- views: the fixed transformation from the fetched file to the text the quotations are checked against -------------

MARKER = re.compile(r"(\(\w+\)|\w+\.|[a-z]\))")


def view_verbatim(raw, title):
    return raw


def view_lexifina_md_1(raw, title):
    """lexifina-md/1.  The file is `# <heading, possibly over several lines>`, a blank line, then the norm's paragraphs.
    The heading block (from the `# ` line to the first blank line) is replaced by `title`; blank lines are dropped;
    leading and trailing white space is stripped from every line; a line that is only a list marker ((1), a), 1.) is
    joined, with one space, to the line after it.  Footnotes are not in the file, so they are not in the text."""
    lines = raw.split("\n")
    if not lines or not lines[0].startswith("# "):
        raise ValueError("the file does not start with a '# ' heading line")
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


# ---- validation -------------------------------------------------------------------------------------------------------

def iso(s):
    try:
        return datetime.date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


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
    if doc.get("schema") != SCHEMA:
        bad.append(f"schema must be {SCHEMA!r}")
    sid = doc.get("source_id")
    if sid is not None:
        if not isinstance(sid, str) or not SOURCE_ID.match(sid):
            bad.append("source_id must match [A-Za-z][\\w.-]*")
        elif sid != stem:
            bad.append(f"source_id {sid!r} is not the file's own stem {stem!r}")
    t = doc.get("title")
    if t is not None and (not isinstance(t, str) or "\n" in t or not t.strip()):
        bad.append("title must be one non-empty line")
    src = doc.get("source")
    if block("source", src, SOURCE_REQUIRED, SOURCE_OPTIONAL) or isinstance(src, dict):
        if src.get("host") not in HOSTS:
            bad.append(f"source.host must be one of {', '.join(HOSTS)}")
        if "commit" not in src or src.get("commit") in (None, ""):
            bad.append("source.commit is mandatory: a pointer with no commit pin is refused (a ref alone pins nothing)")
        elif not (isinstance(src["commit"], str) and HEX40.match(src["commit"])):
            bad.append("source.commit must be 40 lowercase hex digits (a full commit id, not a branch, a tag or a short id)")
        if isinstance(src.get("repo"), str) and not REPO.match(src["repo"]):
            bad.append("source.repo must be <owner>/<name>")
        p = src.get("path")
        if isinstance(p, str) and (p.startswith("/") or ".." in p.split("/") or "\\" in p or p != p.strip()):
            bad.append("source.path must be a relative path inside the repository, with no '..'")
        if "blob" in src and not (isinstance(src["blob"], str) and HEX40.match(src["blob"])):
            bad.append("source.blob must be 40 lowercase hex digits (the git blob id of the file at the commit)")
    if doc.get("view") is not None and doc.get("view") not in VIEWS:
        bad.append(f"view must be one of {', '.join(sorted(VIEWS))}")
    h = doc.get("text_sha256")
    if h is not None and not (isinstance(h, str) and HEX64.match(h)):
        bad.append("text_sha256 must be 64 lowercase hex digits")
    for key in ("retrieved", "status_checked", "unreachable_since"):
        if key in doc and iso(doc[key]) is None:
            bad.append(f"{key} must be an ISO date (YYYY-MM-DD)")
    if "authoritative" in doc and not isinstance(doc["authoritative"], bool):
        bad.append("authoritative must be true or false")
    if "licence" in doc:
        block("licence", doc["licence"], LICENCE_REQUIRED, LICENCE_OPTIONAL)
    if "origin" in doc:
        block("origin", doc["origin"], ORIGIN_REQUIRED, ORIGIN_OPTIONAL)
        o = doc["origin"]
        if isinstance(o, dict) and isinstance(o.get("landing_url"), str) and not o["landing_url"].startswith("https://"):
            bad.append("origin.landing_url must be an https URL")
    return bad


def pointer_files(dirs):
    for d in dirs:
        if os.path.isfile(d):
            yield d
            continue
        for dp, dn, fn in os.walk(d):
            dn[:] = sorted(x for x in dn if x not in (".git", "node_modules"))
            for f in sorted(fn):
                if f.endswith(".pointer.json"):
                    yield os.path.join(dp, f)


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def cmd_check(args):
    findings, n = [], 0
    for pf in pointer_files(args.dirs):
        n += 1
        stem = os.path.basename(pf)[: -len(".pointer.json")]
        try:
            doc = load(pf)
        except (OSError, ValueError) as e:
            findings.append(f"{pf}: cannot read: {e}")
            continue
        for reason in validate(doc, stem):
            findings.append(f"{pf}: {reason}")
        twin = os.path.join(os.path.dirname(pf), stem + ".txt")
        if os.path.exists(twin):
            findings.append(f"{pf}: {stem}.txt sits beside it: one source, one form (a vendored text or a pointer, not both)")
    for line in findings:
        print("FAIL " + line)
    print(f"source pointers: {n} checked, {len(findings)} finding(s)")
    return 1 if findings else 0


# ---- cache and git ----------------------------------------------------------------------------------------------------

def repo_root():
    return os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def cache_dir(arg):
    c = os.path.realpath(os.path.expanduser(arg or os.environ.get("COMMONS_SOURCE_CACHE") or "~/.cache/commons-sources"))
    root = repo_root()
    if c == root or c.startswith(root + os.sep):
        raise SystemExit(f"the cache {c} is inside the repository {root}: refused (a fetched source must never be committed by accident)")
    return c


def git(cwd, *a, check=True, inp=None):
    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"
    p = subprocess.run(["git", *a], cwd=cwd, capture_output=True, env=env, input=inp)
    if check and p.returncode != 0:
        raise RuntimeError(f"git {' '.join(a)}: {p.stderr.decode('utf-8', 'replace').strip()}")
    return p


def remote_url(repo):
    base = os.environ.get("COMMONS_SOURCE_GITHUB_BASE", "https://github.com/")
    return f"{base}{repo}" + ("" if base.startswith("file:") else ".git")


def repo_cache(cache, repo):
    d = os.path.join(cache, repo.replace("/", "--"))
    if not os.path.isdir(os.path.join(d, ".git")):
        os.makedirs(d, exist_ok=True)
        git(d, "init", "-q", ".")
        git(d, "remote", "add", "origin", remote_url(repo))
        git(d, "config", "extensions.partialClone", "origin")
        git(d, "config", "remote.origin.promisor", "true")
        git(d, "config", "remote.origin.partialclonefilter", "tree:0")
        if os.environ.get("COMMONS_SOURCE_GITHUB_BASE", "").startswith("file:"):
            git(d, "config", "protocol.file.allow", "always")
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
    findings, n = [], 0
    for pf in pointer_files(args.dirs):
        doc = load(pf)
        stem = os.path.basename(pf)[: -len(".pointer.json")]
        bad = validate(doc, stem)
        if bad:
            findings.append(f"{pf}: refused before fetching: {bad[0]}")
            continue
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
        except RuntimeError as e:
            findings.append(f"{pf}: {e}")
    for line in findings:
        print("FAIL " + line)
    print(f"fetched into {cache}: {n} source(s) pinned and present, {len(findings)} finding(s)")
    return 1 if findings else 0


def materialise_one(cache, doc):
    s = doc["source"]
    d = os.path.join(cache, s["repo"].replace("/", "--"))
    if not os.path.isdir(os.path.join(d, ".git")):
        raise RuntimeError(f"the cache has no clone of {s['repo']}: run fetch first")
    blob = git(d, "cat-file", "blob", s["blob"]).stdout
    h = hashlib.sha1(b"blob %d\0" % len(blob) + blob).hexdigest()
    if h != s["blob"]:
        raise RuntimeError(f"the cached blob does not hash to {s['blob'][:12]} ({h[:12]})")
    text = VIEWS[doc["view"]](blob.decode("utf-8"), doc["title"])
    return text


def cmd_materialise(args):
    cache = cache_dir(args.cache)
    out = os.path.realpath(args.out)
    root = repo_root()
    if out == root or out.startswith(root + os.sep):
        raise SystemExit(f"the output {out} is inside the repository: refused")
    os.makedirs(out, exist_ok=True)
    findings, n = [], 0
    for pf in pointer_files([args.dir]):
        doc = load(pf)
        stem = os.path.basename(pf)[: -len(".pointer.json")]
        bad = validate(doc, stem)
        if bad:
            findings.append(f"{pf}: refused: {bad[0]}")
            continue
        try:
            text = materialise_one(cache, doc)
        except (RuntimeError, ValueError) as e:
            findings.append(f"{pf}: {e}")
            continue
        got = hashlib.sha256(text.encode("utf-8")).hexdigest()
        if got != doc["text_sha256"]:
            findings.append(f"{pf}: the text differs from the one the pointer pins (sha256 {got[:12]}, pinned {doc['text_sha256'][:12]})")
            continue
        with open(os.path.join(out, stem + ".txt"), "w", encoding="utf-8", newline="") as f:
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
