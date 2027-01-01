#!/usr/bin/env python3
"""What the scripts here share about a linked source: a record that keeps the hash of the words and not the words.

The rules are in README.md, section 11.  Decided by Claude 2027-01-02, pending Meng's review.
Standard library only; it makes no network request.
"""
import hashlib
import json
import os
import re

HASH = re.compile(r'^[0-9a-f]{64}$')
# A quote line, as check.sh reads it.
QUOTE = re.compile(rb'--[ \t]*src:([A-Za-z][A-Za-z0-9_.-]*:)?[0-9]+(-[0-9]+)?[ \t]*\|')


def is_linked(record):
    """Is this record (a dict, as read from its file) a linked source?"""
    words = record.get('words') if isinstance(record, dict) else None
    return isinstance(words, dict) and bool(words.get('text_file_absent_reason'))


def quote_lines(folder):
    """The quote lines of the .l4 files directly in an encoding's folder, as check.sh's `quote_digest` writes them."""
    out = []
    for name in sorted(os.listdir(folder), key=os.fsencode):
        path = os.path.join(folder, name)
        if not name.endswith('.l4') or name.startswith('.') or not os.path.isfile(path):
            continue
        with open(path, 'rb') as fh:
            for line in fh.read().split(b'\n'):
                m = QUOTE.search(line)
                if m:
                    out.append(os.fsencode(name) + b'\t' + line[m.start():].rstrip(b' \t\r') + b'\n')
    return out


def quote_digest(folder):
    return hashlib.sha256(b''.join(quote_lines(folder))).hexdigest()


def load(root, rel):
    try:
        with open(os.path.join(root, rel), 'rb') as fh:
            data = json.loads(fh.read())
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def compared_records(root, folder, data):
    """-> the linked records that the encoding's recorded comparison still covers, as {record path: words sha256}.

    Empty, so that the whole of it is void, when there is no comparison; when the quote lines have changed since it was
    made; when a record it names is gone, is not a linked source, now gives other words or names no converter; when a
    stored text it used is gone or has other bytes; or when any of these is in a subject no longer quoted.
    `folder` is the encoding's folder as a path from `root`, and `data` is its encoding.json."""
    made = data.get('encoder_comparison')
    if not isinstance(made, dict) or made.get('quote_lines_sha256') != quote_digest(os.path.join(root, folder)):
        return {}
    subjects = [folder.split('/encodings/')[0], *(data.get('quoted_subjects') or [])]

    def quoted(rel):
        return isinstance(rel, str) and any(rel.startswith(s + '/') for s in subjects)

    for stored in made.get('stored_texts') or []:
        rel = stored.get('path') if isinstance(stored, dict) else None
        if not quoted(rel) or file_sha256(os.path.join(root, rel)) != stored.get('sha256'):
            return {}
    covered = {}
    for text in made.get('texts') or []:
        rel = text.get('record') if isinstance(text, dict) else None
        record = load(root, rel) if quoted(rel) else None
        if not record or not is_linked(record) or record['words'].get('sha256') != text.get('words_sha256'):
            return {}
        if not converter_of(record):
            return {}
        covered[rel] = text['words_sha256']
    return covered


def file_sha256(path):
    try:
        with open(path, 'rb') as fh:
            return hashlib.sha256(fh.read()).hexdigest()
    except OSError:
        return None


def named_records(data):
    """-> the records a recorded comparison names, whether or not it still stands."""
    made = data.get('encoder_comparison')
    texts = made.get('texts') if isinstance(made, dict) else None
    return {t.get('record') for t in texts or [] if isinstance(t, dict)}


def converter_of(record):
    """-> the record's converter entry when it names one with a hash, else None: without it no comparison can be repeated."""
    proof = record.get('proof')
    converter = proof.get('converter') if isinstance(proof, dict) else None
    return converter if isinstance(converter, dict) and converter.get('converter_sha256') else None
