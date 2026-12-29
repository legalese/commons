#!/usr/bin/env python3
"""A test over the real tree: no date a reply says looks like the date of an edition.

  python3 -I docs/source-record/test_checked_dates.py

It takes every encoding whose reply is of form 1 or 2 and lists, and fails on, each date that
(a) is more than 60 days before the encoding's first commit, or is before 2025, or
(b) equals a version or commencement date in the record that gives it,
unless a day-of-reading field of that record gives the date.
It reads the records itself, with its own lists of keys, and does not use the rules of checked_as_at.py that it checks.
It needs the whole git history.
"""
import datetime
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import checked_page as P    # noqa: E402
import l4_history as H      # noqa: E402
import report as R          # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
READING = re.compile(r'^(?:read_on|retrieved\w*|\w*_retrieved\w*|fetched\w*|checked_on|deposited_date|text_deposited_date'
                     r'|(?:re|landing_)?check_\d{4}_\d{2}_\d{2}|recheck_\d{4}_\d{2}_\d{2})$')
VERSION = ('version', 'version_date', 'version_kind', 'version_basis', 'version_id', 'listed_version', 'edition_date',
           'in_force', 'in_force_from', 'applicable_from', 'effective_date', 'consolidation_from', 'currency_start',
           'compilation_date', 'commenced', 'current_version.publication_date', 'covers.from', 'edition.from')
# A date introduced by these words says how current a text is, so it is not the date of a version.
CURRENCY = re.compile(r'(?:current (?:to|through|as (?:at|of))|enacted as of)\W*$', re.I)


def raw_record(root, ref):
    path, _, doc_id = ref.partition('#')
    data = R.read_json_object(root, path)
    if not doc_id:
        return data
    doc = next(d for d in data.get('documents') or [] if str(d.get('id')) == doc_id)
    return dict(doc, in_force=data.get('in_force'))


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings(v)


def reading_days(record):
    days = set()
    for key, value in record.items():
        m = re.search(r'check_(\d{4})_(\d{2})_(\d{2})$', key)
        if m and READING.match(key):
            days.add('-'.join(m.groups()))
        elif READING.match(key):
            days |= {d[2] for s in strings(value) for d in R.dates_in(s)}
    return days


def version_days(record):
    days = set()
    for key in VERSION:
        for s in strings(R.get(record, key)):
            days |= {d[2] for d in R.dates_in(s) if not CURRENCY.search(s[:d[0]])}
    return days


def offences(root, rows):
    """`rows` is (encoding, form, day, [records that give the day], first commit day of the encoding or None)."""
    found = []
    for encoding, form, day, refs, first in rows:
        if form not in (1, 2):
            continue
        records = [raw_record(root, ref) for ref in refs]
        if any(day in reading_days(r) for r in records):
            continue
        why = []
        if day < '2025-01-01':
            why.append('before 2025')
        if first is None:
            why.append('the first commit is unknown')
        elif (datetime.date.fromisoformat(first) - datetime.date.fromisoformat(day)).days > 60:
            why.append(f'more than 60 days before the first commit, {first}')
        if any(day in version_days(r) for r in records):
            why.append('a version or commencement date of the record')
        if why:
            found.append(f'{encoding.removeprefix("subjects/").removesuffix("/encoding.json")}: form {form}, {day}, '
                         f'from {", ".join(refs).removeprefix("subjects/")}: {"; ".join(why)}')
    return sorted(found)


class RealTree(unittest.TestCase):
    def test_no_reply_gives_the_date_of_an_edition(self):
        self.assertFalse(H.shallow(ROOT), 'a shallow clone: run `git fetch --unshallow` first')
        rows = [(r.encoding, r.form, r.day, r.sources, r.first_day) for r in P.replies(ROOT, H.History(ROOT))[0]]
        self.assertGreater(len(rows), 0)
        found = offences(ROOT, rows)
        self.assertEqual(found, [], '\n' + '\n'.join(found))


if __name__ == '__main__':
    unittest.main()
