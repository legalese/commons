#!/usr/bin/env python3
"""Check that every library copied into an encoding is still the original, and that every
jurisdiction library says where its data came from.

Run from anywhere:   python3 -I docs/check-library-copies.py [--root <repo root>] [-v]
Exit 0: nothing differs.  Exit 1: at least one finding.  Exit 2: the check itself could not run.

Two checks, both read-only.

1. COPIES.  An encoding that imports a jurisdiction library holds a copy of it beside its own
   modules and records, in its encoding.json, where the original is and the original's sha256:

       "copied_modules": {
         "uk-holidays.l4": {
           "original": "subjects/uk/_jurisdiction/library/uk-holidays.l4",
           "sha256":   "<64 hex digits>"
         }
       }

   The copy is the file of that name in the encoding.json's own folder, so the key is a bare
   file name: one containing "/", "\\" or ".." is a finding.  `original` is a path from the
   repository root to the file of the same name in a jurisdiction library,
   `subjects/<jur>/_jurisdiction/library/` (or `<jur>/<part>/`, as in us/ca); anything else is a
   finding, and so is an original reached through a symbolic link, or one that is the copy
   itself.  A JSON file that gives a key twice in one object is a finding.  The check FAILS when the copy's sha256 is not the original's,
   or when the recorded sha256 is neither, so that a correction lands in the original first
   and the copy is refreshed on purpose (copy the file, then write the new sha256 here).
   An entry whose value is a plain path string (the older form, no checksum) is counted and
   reported, never failed: it records no checksum to compare.

2. PROVENANCE.  Every `subjects/<jur>/_jurisdiction/library/<name>.PROVENANCE.json` is a JSON
   object that names the module, which must be `<name>.l4`, the official source, its licence, the day it was retrieved, the
   sha256 of what was retrieved, and the first and last day the module covers.  The module sits
   beside it (not a symbolic link) and defines those two days in its code, each exactly once, in
   this shape, with nothing after the day on that line or on an indented line below it:

       `... table starts on` MEANS YMD 2021 1 1
       `... table ends on`   MEANS YMD 2029 12 31

   The check reads the module with its comments, its annotations and the contents of its
   string literals taken out, and compares these two definitions with first_day and last_day.
   It does not run the module, and it does not read its comments, messages or tests, so those
   can still disagree with the window.

NOT CHECKED.  A copy that no `copied_modules` entry records.  A `copied_modules` that is a
list, and an entry whose value is a plain path (counted, as above).  A library that has no
PROVENANCE.json.  Whether any date in a table is right.  Nothing is evaluated: a module that
gives `YMD` another meaning, or whose functions do not use the two window definitions, passes.
Whether the original is the library of the encoding's own jurisdiction.  No workflow runs this
check: it says something only when someone runs it.  Source written to mislead the check: it
follows how L4 reads ordinary source, as a guard against a window moving by accident, and a
module contrived so that L4 and this check read it differently may pass.

No network.  No file is written.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys

PROVENANCE_KEYS = (
    "module",
    "official_source",
    "licence",
    "retrieved",
    "retrieved_sha256",
    "first_day",
    "last_day",
)
HEX64 = re.compile(r"^[0-9a-f]{64}$")
WINDOW_DEF = re.compile(
    r"^`[^`\n]*\btable (starts|ends) on`\s+MEANS\s+YMD[ \t]+(\d+)[ \t]+(\d+)[ \t]+(\d+)[ \t\r]*$",
    re.MULTILINE,
)
LIBRARY_FILE = re.compile(r"^subjects/[a-z]{2}(?:/[a-z]{2,3})?/_jurisdiction/library/([^/\\]+)$")


def unique_keys(pairs):
    """json's object hook: a key given twice would silently hide its first value."""
    d = {}
    for k, v in pairs:
        if k in d:
            raise ValueError(f"the key {k!r} is given twice in one object")
        d[k] = v
    return d


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f, object_pairs_hook=unique_keys)


def reached_through_link(root, rel):
    """True when some part of `rel`, a '/'-separated path under `root`, is a symbolic link."""
    return os.path.realpath(os.path.join(root, rel)) != os.path.join(os.path.realpath(root), *rel.split("/"))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def iso(s):
    try:
        return datetime.date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


NONASSERTABLE = re.compile(r"@nonassertable(?!\w)")


def code_only(text):
    """An L4 module's text without its comments (`--`, `//`, and the nesting `{- -}` and
    `/* */`) and annotations (`<<...>>`, `[...]`, and `@` to the end of its line), and with the
    contents of its string literals blanked.  Quoted names stay.  `@nonassertable` takes only
    itself out, because what follows it on its line is still read as code.  Whatever stays
    keeps its line and column, which is what L4 reads layout by."""
    out, closers, i, n = [], [], 0, len(text)
    while i < n:
        two = text[i:i + 2]
        if two in ("{-", "/*"):
            closers.append("-}" if two == "{-" else "*/")
            out.append("  ")
            i += 2
        elif closers:
            if two == closers[-1]:
                closers.pop()
                out.append("  ")
                i += 2
            else:
                out.append("\n" if text[i] == "\n" else " ")
                i += 1
        elif two == "<<" or text[i] == "[":
            # An annotation that may run over lines; a backslash escapes its closing mark.
            opening, closing, escapable = ("<<", ">>", ("\\", ">")) if two == "<<" else ("[", "]", ("\\", "%", "]", "["))
            j = i + len(opening)
            while j < n and not text.startswith(closing, j):
                j += 2 if text[j] == "\\" and text[j + 1:j + 2] in escapable else 1
            j = min(j + len(closing), n)
            out.append(re.sub(r"[^\n]", " ", text[i:j]))
            i = j
        elif NONASSERTABLE.match(text, i):
            end = NONASSERTABLE.match(text, i).end()
            out.append(" " * (end - i))
            i = end
        elif two in ("--", "//") or text[i] == "@":
            end = text.find("\n", i)
            i = n if end < 0 else end
        elif text[i] == "`":
            end = text.find("`", i + 1)
            end = n - 1 if end < 0 else end
            out.append(text[i:end + 1])
            i = end + 1
        elif text[i] == '"':
            j = i + 1
            while j < n and text[j] != '"':
                # `\^X` is a control character, and X may itself be a backslash.
                j += 3 if text[j:j + 2] == "\\^" else 2 if text[j] == "\\" else 1
            out.append('"' + re.sub(r"[^\n]", " ", text[i + 1:j]) + '"')
            i = j + 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def continued(code, end):
    """True when the first line with anything on it after position `end` is indented, so that L4
    reads it as more of the same expression (`    PLUS 366`)."""
    for line in code[end:].split("\n")[1:]:
        if line.strip():
            return line[0].isspace()
    return False


def window_in_code(text):
    """The days a module's code gives its window: {"starts": [...], "ends": [...]} as ISO text.
    A definition that goes on past its day is not one of them."""
    found = {"starts": [], "ends": []}
    code = code_only(text)
    for hit in WINDOW_DEF.finditer(code):
        if continued(code, hit.end()):
            continue
        which, y, m, d = hit.groups()
        found[which].append(f"{int(y):04d}-{int(m):02d}-{int(d):02d}")
    return found


def find(root, name_ok, skip=(".git", "node_modules", "dist-newstyle")):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in skip]
        for fn in filenames:
            if name_ok(dirpath, fn):
                yield os.path.join(dirpath, fn)


def check_copies(root, verbose):
    findings, pinned, unpinned = [], 0, 0
    for ej in sorted(find(root, lambda d, f: f == "encoding.json")):
        rel = os.path.relpath(ej, root)
        try:
            doc = load_json(ej)
        except (OSError, ValueError) as e:
            findings.append(f"{rel}: cannot read: {e}")
            continue
        cm = doc.get("copied_modules") if isinstance(doc, dict) else None
        if not cm:
            continue
        entries = cm.items() if isinstance(cm, dict) else []
        for name, val in entries:
            if not isinstance(val, dict):
                unpinned += 1
                continue
            pinned += 1
            where = f"{rel}: copied_modules[{name!r}]"
            if "/" in name or "\\" in name or ".." in name:
                findings.append(f"{where}: the key must be a bare file name, without '/', '\\' or '..': the copy sits beside this encoding.json")
                continue
            orig_rel, want = val.get("original"), val.get("sha256")
            if not isinstance(orig_rel, str) or not isinstance(want, str) or not HEX64.match(want):
                findings.append(f"{where}: needs 'original' (a path from the repository root) and 'sha256' (64 lowercase hex digits)")
                continue
            library = LIBRARY_FILE.match(orig_rel)
            if not library or library.group(1) != name:
                findings.append(f"{where}: the original must be subjects/<jur>/_jurisdiction/library/{name}, not {orig_rel}")
                continue
            copy_path = os.path.join(os.path.dirname(ej), name)
            orig_path = os.path.join(root, orig_rel)
            if not os.path.isfile(copy_path):
                findings.append(f"{where}: the copy {os.path.relpath(copy_path, root)} does not exist")
                continue
            if not os.path.isfile(orig_path):
                findings.append(f"{where}: the original {orig_rel} does not exist")
                continue
            if reached_through_link(root, orig_rel):
                findings.append(f"{where}: the original {orig_rel} is reached through a symbolic link")
                continue
            if os.path.samefile(copy_path, orig_path):
                findings.append(f"{where}: the copy is the original itself, so nothing is compared")
                continue
            have_copy, have_orig = sha256(copy_path), sha256(orig_path)
            if have_copy != have_orig:
                findings.append(
                    f"{where}: the copy differs from its original {orig_rel} "
                    f"(copy {have_copy[:12]}, original {have_orig[:12]}); refresh the copy from the original, "
                    f"or correct the original first"
                )
            elif have_copy != want:
                findings.append(
                    f"{where}: copy and original agree ({have_copy[:12]}) but the recorded sha256 is {want[:12]}; record the new one"
                )
            elif verbose:
                print(f"ok  {where}  {have_copy[:12]}")
    return findings, pinned, unpinned


def check_provenance(root, verbose):
    findings, n = [], 0
    for pj in sorted(find(root, lambda d, f: f.endswith(".PROVENANCE.json") and d.replace(os.sep, "/").endswith("/_jurisdiction/library"))):
        n += 1
        rel = os.path.relpath(pj, root)
        try:
            doc = load_json(pj)
        except (OSError, ValueError) as e:
            findings.append(f"{rel}: cannot read: {e}")
            continue
        if not isinstance(doc, dict):
            findings.append(f"{rel}: must be a JSON object")
            continue
        missing = [k for k in PROVENANCE_KEYS if not doc.get(k)]
        if missing:
            findings.append(f"{rel}: missing {', '.join(missing)}")
            continue
        first, last, got = iso(doc["first_day"]), iso(doc["last_day"]), iso(doc["retrieved"])
        if not (first and last and got):
            findings.append(f"{rel}: first_day, last_day and retrieved must be ISO dates (YYYY-MM-DD)")
        elif first > last:
            findings.append(f"{rel}: first_day {doc['first_day']} is after last_day {doc['last_day']}")
        rs = doc["retrieved_sha256"]
        hashes = list(rs.values()) if isinstance(rs, dict) else rs if isinstance(rs, list) else [rs]
        if not hashes or not all(isinstance(h, str) and HEX64.match(h) for h in hashes):
            findings.append(f"{rel}: retrieved_sha256 must be 64 lowercase hex digits, or a list or object of them (one per file retrieved)")
        expected = os.path.basename(pj)[: -len(".PROVENANCE.json")] + ".l4"
        if doc["module"] != expected:
            findings.append(f"{rel}: module must be {expected}, the module this file is named for, not {doc['module']}")
            continue
        mod = os.path.join(os.path.dirname(pj), expected)
        if not os.path.isfile(mod):
            findings.append(f"{rel}: its module {doc['module']} is not beside it")
            continue
        if os.path.islink(mod):
            findings.append(f"{rel}: its module {doc['module']} is a symbolic link")
            continue
        with open(mod, encoding="utf-8", newline="") as f:  # a bare carriage return is not a new line to L4
            text = f.read()
        window = window_in_code(text)
        for key, which in (("first_day", "starts"), ("last_day", "ends")):
            days = window[which]
            if len(days) != 1:
                findings.append(
                    f"{rel}: the module {doc['module']} must define its {key} in code exactly once, "
                    f"as `... table {which} on` MEANS YMD year month day and nothing more (found {len(days)})"
                )
            elif days[0] != str(doc[key]):
                findings.append(f"{rel}: the module {doc['module']} {which} its window on {days[0]} in code, but {key} here is {doc[key]}")
        if verbose and not findings:
            print(f"ok  {rel}")
    return findings, n


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=None, help="repository root (default: the folder above this script's docs/)")
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.root or os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    if not os.path.isdir(os.path.join(root, "subjects")):
        print(f"no subjects/ folder under {root}", file=sys.stderr)
        return 2
    f1, pinned, unpinned = check_copies(root, a.verbose)
    f2, nprov = check_provenance(root, a.verbose)
    for line in f1 + f2:
        print("FAIL " + line)
    print(
        f"library copies: {pinned} checked against their originals, {unpinned} older entries with no checksum (not checked); "
        f"{nprov} provenance file(s); {len(f1) + len(f2)} finding(s)"
    )
    return 1 if (f1 or f2) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
