#!/usr/bin/env python3
"""Compare an encoding's quote lines with its linked sources, and write down that it was done.

  python3 -I docs/source-record/record_comparison.py FOLDER --texts DIR [--write] [--root DIR]

DIR holds the converted text of each linked source, as <sha256>.txt or <record stem>.txt.
The comparison is check.sh's own (`check.sh quotes`).
It is written only when every quote line was compared and found, and every linked text used has a converter on record.
With --write it adds `encoder_comparison` to the folder's encoding.json (the day in UTC, a hash of the quote lines and
the words hash of each linked text) and the `source_records` that derive_sources.py derives from it.
This is the encoder's own comparison: CI has no copy of the text and does not repeat it.
Exit status: 0 recorded (or would be); 1 not recorded, and why; 2 it could not be tried.
Decided by Claude 2027-01-02, pending Meng's review.
"""
import argparse
import datetime
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
import derive_sources as D      # noqa: E402
import linked as L              # noqa: E402

CHECK = os.path.join(HERE, '..', '..', '.claude', 'skills', 'encoding-a-subject', 'check.sh')
NOTE = "Compared by the encoder on a copy of the text that is not in this repository; CI has not repeated it."


def today():
    return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def compare(root, folder, texts):
    """-> (exit status of `check.sh quotes`, its output)."""
    p = subprocess.run(['bash', CHECK, 'quotes', '--texts', os.path.abspath(texts), os.path.join(os.path.abspath(root), folder)],
                       capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def record(root, folder, texts, write):
    """-> (exit status, message)."""
    status, out = compare(root, folder, texts)
    if status == 2:
        return 2, out
    counts = None
    used, stored = [], []
    for line in out.splitlines():
        if line.startswith('COUNTS '):
            counts = dict(part.split('=') for part in line.split()[1:])
        elif line.startswith('USED '):
            used.append(line[len('USED '):])
        elif line.startswith('STORED '):
            stored.append(line[len('STORED '):])
    if status != 0 or counts is None:
        return 1, 'Not recorded: the comparison found something to fix.\n' + out
    if int(counts['not_compared']):
        return 1, f'Not recorded: {counts["not_compared"]} quote lines were not compared.\n' + out
    covered = []
    for rel in used:
        path = os.path.relpath(rel, os.path.realpath(root)).replace(os.sep, '/')
        data = L.load(root, path)
        if not data or not L.is_linked(data):
            continue
        if not L.converter_of(data):
            return 1, f'Not recorded: {path} names no converter with a hash, so the comparison could not be repeated.'
        want = data['words']['sha256']
        stem = os.path.basename(path)[:-len('.meta.json')]
        for name in (want + '.txt', stem + '.txt'):
            full = os.path.join(texts, name)
            if L.file_sha256(full) == want:
                with open(full, 'rb') as fh:
                    chars = len(fh.read().decode('utf-8', 'replace'))
                if data['words'].get('chars') != chars:
                    return 1, f'Not recorded: {path} gives words.chars as {data["words"].get("chars")}, and the text has {chars}.'
                break
        covered.append({'record': path, 'words_sha256': want})
    if not covered:
        return 1, 'Not recorded: no quote line was compared with a linked source.'
    made = {'by': 'encoder', 'note': NOTE, 'on': today(), 'quote_lines': len(L.quote_lines(os.path.join(root, folder))),
            'quote_lines_sha256': L.quote_digest(os.path.join(root, folder)), 'texts': sorted(covered, key=lambda t: t['record']),
            'stored_texts': [{'path': os.path.relpath(p, os.path.realpath(root)).replace(os.sep, '/'), 'sha256': L.file_sha256(p)}
                             for p in sorted(stored)]}
    if not write:
        return 0, 'Would record:\n' + json.dumps(made, indent=2)
    enc = folder + '/encoding.json'
    full = os.path.join(root, enc)
    text = D.set_key(D.read_text(full), 'encoder_comparison', made)
    D.write_text(full, text)
    entries, _ = D.Tree(root).derive(enc, json.loads(text))
    if entries is not None:
        D.write_text(full, D.set_key(text, 'source_records', entries))
    return 0, (f'Recorded in {enc}: {made["quote_lines"]} quote lines.\n'
               'Run `python3 -I docs/source-record/checked_page.py --write` to bring the page up to date.')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('folder')
    ap.add_argument('--texts', required=True)
    ap.add_argument('--root', default='.')
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args(argv)
    folder = os.path.relpath(os.path.realpath(a.folder), os.path.realpath(a.root)).replace(os.sep, '/')
    if not os.path.isfile(os.path.join(a.root, folder, 'encoding.json')):
        print(f'record_comparison.py: there is no {folder}/encoding.json under {a.root}', file=sys.stderr)
        return 2
    status, message = record(a.root, folder, a.texts, a.write)
    print(message)
    return status


if __name__ == '__main__':
    sys.exit(main())
