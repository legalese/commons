#!/usr/bin/env python3
"""List the encodings whose .l4 files changed with neither a `changes` entry nor a new `version`.  It only reports.

  python3 -I docs/source-record/unrecorded_changes.py --base <ref> [--root DIR]

It compares HEAD with the commit where it left <ref>.  An encoding that did not exist there is new and is not listed.
It always exits 0.
"""
import argparse
import json
import subprocess
import sys


def git(root, *args):
    p = subprocess.run(['git', '-C', root, *args], capture_output=True, timeout=120)
    return p.stdout.decode('utf-8', 'surrogateescape') if p.returncode == 0 else None


def row_of(path):
    parts = path.split('/')
    if parts[0] != 'subjects' or 'encodings' not in parts:
        return None
    i = parts.index('encodings')
    return '/'.join(parts[:i + 2]) if len(parts) > i + 2 else None


def record_at(root, commit, row):
    """-> (version, number of `changes` entries) from encoding.json at a commit, or None."""
    text = git(root, 'show', f'{commit}:{row}/encoding.json')
    try:
        data = json.loads(text)
        changes = data.get('changes')
        return data.get('version'), len(changes) if isinstance(changes, list) else 0
    except (TypeError, ValueError, AttributeError):
        return None


def unrecorded(root, base):
    """-> {row: [changed .l4 files]}, or None when the two commits cannot be compared."""
    start = git(root, 'merge-base', base, 'HEAD')
    if start is None:
        return None
    start = start.strip()
    names = git(root, 'diff', '--name-only', '--no-renames', '-z', start, 'HEAD', '--', 'subjects')
    if names is None:
        return None
    rows = {}
    for name in names.split('\0'):
        row = row_of(name) if name.endswith('.l4') else None
        if row:
            rows.setdefault(row, []).append(name)
    out = {}
    for row, files in sorted(rows.items()):
        was, now = record_at(root, start, row), record_at(root, 'HEAD', row)
        if was and now and was[0] == now[0] and now[1] <= was[1]:
            out[row] = files
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--base', required=True)
    ap.add_argument('--root', default='.')
    a = ap.parse_args(argv)
    found = unrecorded(a.root, a.base)
    if found is None:
        print(f'The commits could not be compared with {a.base}; nothing is listed.')
    elif not found:
        print('Every encoding whose .l4 files changed has a new version or a new changes entry.')
    else:
        print(f'{len(found)} encodings have changed .l4 files with neither a new version nor a changes entry (report only):')
        for row, files in found.items():
            print(f'  {row} ({len(files)} files)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
