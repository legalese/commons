#!/usr/bin/env python3
"""Check that linked source records have the shape of source-record.schema.json, and any record's list of editions.

  python3 -I docs/source-record/check_records.py                    every *.meta.json under subjects/
  python3 -I docs/source-record/check_records.py RECORD [RECORD]    these files

Without arguments it checks that each record is JSON, and it checks the shape of the linked ones only: the older records
of stored texts are not written in this shape.  A record of either kind that has an `edition_list` has that list checked.
Exit status: 0 nothing to fix; 1 something to fix.
Decided by Claude 2027-01-02, pending Meng's review. Standard library only; it makes no network request.
"""
import argparse
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
sys.dont_write_bytecode = True
import editions as E            # noqa: E402
import linked as L              # noqa: E402
import test_report as T         # noqa: E402  (the checker of the schema's keywords)


def problems(path, every):
    """-> a list of what is wrong with one record. `every` is set for a file found by looking, not named."""
    try:
        with open(path, 'rb') as fh:
            record = json.loads(fh.read())
        assert isinstance(record, dict)
    except (OSError, ValueError, AssertionError):
        return ['it cannot be read as a JSON object']
    if every and not L.is_linked(record):
        return E.list_problems(record)
    with open(os.path.join(HERE, 'source-record.schema.json'), encoding='utf-8') as fh:
        schema = json.load(fh)
    found = []
    # The schema only says "fits none of the alternatives" of an input, so say which key is missing.
    proof = record.get('proof')
    inputs = proof.get('inputs') if isinstance(proof, dict) else None
    for n, item in enumerate(inputs if isinstance(inputs, list) else []):
        if isinstance(item, dict) and 'repository' not in item:
            wanted = ['url', 'edition'] + (['read_on', 'download_sha256'] if L.is_linked(record) else [])
            found += [f'$.proof.inputs[{n}] has no {key}'.replace('$.proof.', '') for key in wanted if key not in item]
    found += T.check_instance(record, schema, schema)
    found += [p for p in E.list_problems(record) if p not in found]
    if L.is_linked(record) and path.endswith('.meta.json'):
        stem = os.path.basename(path)[:-len('.meta.json')]
        if not (stem[:1].isascii() and stem[:1].isalpha()):
            found.append('the name of a linked record starts with a letter, or no quote line can name it')
    return found


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('records', nargs='*')
    ap.add_argument('--root', default='.')
    a = ap.parse_args(argv)
    paths = a.records or sorted(glob.glob(os.path.join(a.root, 'subjects', '**', '*.meta.json'), recursive=True))
    bad = 0
    for path in paths:
        found = problems(path, not a.records)
        bad += bool(found)
        for problem in found:
            print(f'{path}: {problem}')
    print(f'{len(paths)} records read, {bad} with something to fix')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
