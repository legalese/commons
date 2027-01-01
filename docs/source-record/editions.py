#!/usr/bin/env python3
"""Which listed edition answers for a day, from the list of editions a source record pins.

  python3 -I docs/source-record/editions.py RECORD DAY        DAY is YYYY-MM-DD

The rule and the limits of the answer are in README.md, section 12.  Decided by Claude 2027-01-02, pending Meng's review.
Exit status: 0 an edition covers the day; 4 no listed edition covers it; 3 not known, because the day is after the day the
list was read; 2 no answer (the record cannot be read, has no list, its list is wrong, or a bad DAY).  1 is never an
answer: it is what Python gives when a script stops on an error.
Standard library only; it makes no network request.
"""
import argparse
import datetime
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
sys.dont_write_bytecode = True
import test_report as T         # noqa: E402  (the checker of the schema's keywords)

EDITION, NO_EDITION, NOT_KNOWN = 'edition', 'no edition', 'not known'
BEFORE_FIRST = 'before the first listed edition'
AFTER_END = 'after the end of a listed edition, with no later one begun'
ONE_DAY = datetime.timedelta(days=1)
NEVER = '9999-99-99'            # after every date


def list_problems(record):
    """-> a list of what is wrong with the record's `edition_list`; empty when it has none."""
    if 'edition_list' not in record:
        return []
    with open(os.path.join(HERE, 'source-record.schema.json'), encoding='utf-8') as fh:
        schema = json.load(fh)
    found = T.check_instance(record['edition_list'], schema['$defs']['edition_list'], schema, '$.edition_list')
    if found:
        return found
    editions = record['edition_list']['editions']
    seen_urls = set()
    for n, item in enumerate(editions):
        where = f'$.edition_list.editions[{n}]'
        if 'to' in item and item['to'] <= item['from']:
            found.append(f'{where}: to is not after from')
        if item['url'] in seen_urls:
            found.append(f'{where}: the address is listed twice')
        seen_urls.add(item['url'])
        if n:
            before = editions[n - 1]
            if item['from'] == before['from']:
                found.append(f'{where}: a second edition from {item["from"]}')
            elif item['from'] < before['from']:
                found.append(f'{where}: out of order, {item["from"]} comes after {before["from"]}')
            elif before.get('to', '') > item['from']:
                found.append(f'{where}: begins before the edition before it ends')
    # One day more than today in UTC, because it may already be tomorrow where the list was read.
    if record['edition_list']['read_on'] > str(datetime.datetime.now(datetime.timezone.utc).date() + ONE_DAY):
        found.append('$.edition_list.read_on: a day that has not come yet')
    edition = record.get('edition')
    own = edition.get('from') if isinstance(edition, dict) else None
    if own is None:
        found.append('$.edition_list: the record gives no edition.from, so its own edition cannot be found in the list')
    elif own not in [item['from'] for item in editions]:
        found.append(f'$.edition_list: the record\'s own edition, from {own}, is not in the list')
    return found or _against_the_record(record, schema)


def _against_the_record(record, schema):
    """-> where a list that is right in itself says other than the record it is in, which would answer a day wrongly."""
    found = []
    edition, editions = record['edition'], record['edition_list']['editions']

    def day_at(holder, key, where):
        """The day, or None where the key is absent, null or (which is a fault) not a day."""
        value = holder.get(key)
        bad = [] if value is None else T.check_instance(value, schema['$defs']['date'], schema, where)
        found.extend(bad)
        return None if bad else value

    n = [item['from'] for item in editions].index(edition['from'])
    after = editions[n + 1]['from'] if n + 1 < len(editions) else None
    ends = editions[n].get('to', after)
    own_to = day_at(edition, 'to', '$.edition.to')
    if own_to and own_to != ends:
        found.append(f'$.edition_list.editions[{n}]: the record\'s own edition ends on {own_to} by edition.to, '
                     f'and {"on " + ends if ends else "has no end"} in the list')
    if 'to' in edition and edition['to'] is None:
        # The record says its edition was the current one on the last day it was looked at.
        looked = max([d for d in (day_at(record, k, '$.' + k) for k in ('read_on', 'checked_on')) if d], default='')
        if max(edition['from'], record['edition_list']['read_on']) <= looked \
                and _listed_for(editions, looked)[0] is not editions[n]:
            found.append(f'$.edition_list: the record shows its edition as current on {looked} (edition.to is null), '
                         'and the list does not give that edition for that day')
    law_ends = edition.get('law_ends')
    if law_ends is not None:
        last_to = editions[-1].get('to')
        on = day_at(law_ends, 'on', '$.edition.law_ends.on') if isinstance(law_ends, dict) else None
        if last_to is None:
            found.append('$.edition_list: the record says the law ends (edition.law_ends), and the last edition has no to')
        elif on and datetime.date.fromisoformat(last_to) - ONE_DAY > datetime.date.fromisoformat(on):
            found.append(f'$.edition_list: the last edition goes on after {on}, the last day of the law by edition.law_ends')
    return found


def edition_on(edition_list, day):
    """The one rule: the listed edition with the latest `from` not after `day`, unless its `to` is on or before `day`;
    and for a day after the list was read, the answer is not known.

    `edition_list` is one that list_problems accepts; `day` is 'YYYY-MM-DD'.  -> a dict:
      answer        EDITION, NO_EDITION or NOT_KNOWN
      edition       the entry when the answer is EDITION, else None
      why_none      BEFORE_FIRST or AFTER_END when the answer is NO_EDITION, else None
      listed_then   when the answer is NOT_KNOWN, the entry the list showed for the day when it was read, or None
      list_read_on  the day the list was read
    Raises ValueError for a day that is not a date written that way (dates are compared as text)."""
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', day):
        raise ValueError(f'{day!r} is not a day written YYYY-MM-DD')
    datetime.date.fromisoformat(day)
    read_on = edition_list['read_on']
    listed, why = _listed_for(edition_list['editions'], day)
    answer = NOT_KNOWN if day > read_on else EDITION if listed else NO_EDITION
    return {'day': day, 'answer': answer, 'edition': listed if answer == EDITION else None,
            'why_none': why if answer == NO_EDITION else None,
            'listed_then': listed if answer == NOT_KNOWN else None, 'list_read_on': read_on}


def _listed_for(editions, day):
    """-> (the entry the list shows for the day, None), or (None, why there is none)."""
    begun = [item for item in editions if item['from'] <= day]
    if not begun:
        return None, BEFORE_FIRST
    return (None, AFTER_END) if begun[-1].get('to', NEVER) <= day else (begun[-1], None)


def say(answer):
    """-> the lines the command prints."""
    def words(item):
        end = f', to {item["to"]} (that day not included)' if 'to' in item else ''
        return f'the edition from {item["from"]}{end}: {item["url"]}'
    day, read_on, then = answer['day'], answer['list_read_on'], answer['listed_then']
    if answer['answer'] == NOT_KNOWN:
        lines = [f'{day}: not known, because the list was read on {read_on}, before that day. '
                 'The register may since have added, moved or ended an edition.',
                 f'On {read_on} the list showed for that day ' + (words(then) if then else 'no edition.')]
        if then and then['from'] > read_on:
            lines.append(f'That edition had not begun on {read_on}.')
        return lines
    first = words(answer['edition']) if answer['edition'] else f'no edition covers that day ({answer["why_none"]}).'
    return [f'{day}: {first}', f'This is from the list as read on {read_on}.']


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('record')
    ap.add_argument('day')
    a = ap.parse_args(argv)
    try:
        with open(a.record, 'rb') as fh:
            record = json.loads(fh.read())
        assert isinstance(record, dict)
    except (OSError, ValueError, AssertionError):
        print(f'{a.record}: it cannot be read as a JSON object', file=sys.stderr)
        return 2
    found = list_problems(record) if 'edition_list' in record else ['the record has no edition_list']
    if found:
        for problem in found:
            print(f'{a.record}: {problem}', file=sys.stderr)
        return 2
    try:
        answer = edition_on(record['edition_list'], a.day)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2
    print('\n'.join(say(answer)))
    return {EDITION: 0, NOT_KNOWN: 3, NO_EDITION: 4}[answer['answer']]


if __name__ == '__main__':
    sys.exit(main())
