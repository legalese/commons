#!/usr/bin/env python3
"""How far a deposited text has been checked, and the sentence a reply says about it.

For one source record it derives `checked_on` (never written into the record), and the source's *reach*: the earliest of
`checked_on`, `current_to` (where the record has one) and `matches_text_read_on`: the record's day of reading, kept
only where every line the encoding quotes was found in the deposited text.  That is not a day of comparison.  For the
sources of one encoding, D ("text checked as at") is the earliest reach.  A source with no reach makes D unknown, and it
is named.  No date is ever invented.  Standard library only; it makes no network request.

The mapping from today's keys to `read_on`, a later check and `current_to` is the one in report.py.
Every choice here that is not a ruling is listed in README.md, "Choices pending review".
"""
import datetime
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
import report as R              # noqa: E402

STALE_AFTER_DAYS = 30
# Every word a reply says is here.  Form 1: the encoding's quoted lines were all found in the deposited text, which does
# not check the rules written from them.  Form 2: not form 1, and the source text was retrieved no later than the day the
# L4 last changed.  Form 3: neither, or the day form 1 would give looks like the date of an edition.
WORDING = {
    1: 'Text checked as at {day}',
    2: 'Source text retrieved on {day}',
    'earliest': 'Earliest source text retrieved on {day}',      # form 2, where the counted records have different days
    3: 'We have not established when this text was checked.',
    'age': ', {n:,} days ago',
    'no_text': ' We hold no text for {q}.',
    'dated_rule': " This answer follows the encoding's dated rule, citing {instrument}; that text was not checked here.",
    'from_not_established': ' We have not established from what date it applied.',
}
# Keys report.py reads as "as of" that are not a statement of how current a text is: a bare `version` date is the day a
# version took effect, and a date read out of the prose of `in_force` is a commencement or publication date.
NOT_CURRENCY_KEYS = ('version', 'in_force')
# `as_at` and `as_in_force_at` hold, in some records, a reprint's or version's cover date.  One of them counts only where
# the record says it is how current the text is, in one of these words, or where it is also a day of reading.
AMBIGUOUS_KEYS = ('as_at', 'as_in_force_at')
CURRENCY_WORDS = re.compile(r'current (?:through|to|as)\b|currency|release point|point in time|consolidation (?:date|current)'
                            r'|enacted as of|revised as of', re.I)
COVER = re.compile(r'from the (?:document )?cover', re.I)
# The guard on a day of form 1 that is not a day of reading: too old for the encoding, or a day the record gives as the
# date of a version or a commencement.
OLDEST = '2025-01-01'
MOST_DAYS_BEFORE_L4 = 60
READING_KEYS = R.READ_ON_KEYS + ['fetched', 'checked_on']
VERSION_KEYS = ('version', 'version_date', 'version_kind', 'version_basis', 'version_id', 'listed_version', 'edition_date',
                'in_force', 'in_force_from', 'applicable_from', 'effective_date', 'consolidation_from', 'currency_start',
                'compilation_date', 'commenced', 'current_version.publication_date', 'covers.from', 'edition.from')
STATED_CURRENT = re.compile(r'(?:current (?:to|through|as (?:at|of))|enacted as of)\W*$', re.I)
MONTH_NAMES = ('January February March April May June July August September October November December').split()


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, (dict, list)):
        for v in value.values() if isinstance(value, dict) else value:
            yield from _strings(v)


def _days(raw, keys, skip_stated_current=False):
    return {d[2] for k in keys for s in _strings(R.get(raw, k)) for d in R.dates_in(s)
            if not (skip_stated_current and STATED_CURRENT.search(s[:d[0]]))}


def dates_of_record(raw):
    """What the guard and `current_to` need from a record's own keys."""
    later = {'-'.join(m.groups()[-3:]) for m in (re.search(r'check_(\d{4})_(\d{2})_(\d{2})$', k) for k in raw) if m}
    said = ' '.join(s for k in ('version_kind', 'as_at', 'as_in_force_at', 'edition') for s in _strings(raw.get(k)))
    return {'reading_days': _days(raw, READING_KEYS) | later,
            'version_days': _days(raw, VERSION_KEYS, skip_stated_current=True),
            'states_currency': bool(CURRENCY_WORDS.search(said)) and not COVER.search(said)}


def facts_of(mapped):
    """-> {'read_on', 'checked_on', 'current_to'} (ISO dates or None) from a record as Records returns it.

    A date from `indexed_date` alone is not a read date of a text: it is left out."""
    ro = mapped['read_on']
    read_on = ro[1] if ro[0] in ('ok', 'words') else None
    later = mapped['later_check']
    checked_on = later[1] if later[0] == 'ok' else read_on
    asof = mapped['edition_asof']
    current_to = asof[1] if asof[0] in ('ok', 'words') and asof[2] not in NOT_CURRENCY_KEYS else None
    if asof[2] in AMBIGUOUS_KEYS and not mapped['states_currency'] and current_to not in mapped['reading_days']:
        current_to = None
    return {'read_on': read_on, 'checked_on': checked_on, 'current_to': current_to}


class Records:
    """The source records of a tree, read when asked for.  A reference is a path from the root: `x/y.meta.json`, or
    `x/source-bundle.json#<document id>`."""

    def __init__(self, root):
        self.root = root
        self._cache = {}
        self._files = None

    def files(self):
        if self._files is None:
            self._files = frozenset(R.list_files(self.root))
        return self._files

    def get(self, ref):
        """The mapped record, or None when there is no such record or it cannot be read."""
        if ref not in self._cache:
            self._cache[ref] = self._read(ref)
        return self._cache[ref]

    def _read(self, ref):
        path, _, doc_id = ref.partition('#')
        try:
            data = R.read_json_object(self.root, path)
            if not doc_id:
                return dict(R.map_record(path, data, files=self.files()), **dates_of_record(data))
            for doc in data.get('documents') or []:
                if str(doc.get('id')) == doc_id:
                    mapped = R.map_bundle_document(path, data, doc, files=self.files())
                    return dict(mapped, **dates_of_record(dict(doc, in_force=data.get('in_force'))))
        except Exception:
            return None
        return None


def reach(facts, matches_text_read_on):
    """The earliest of checked_on, current_to (where there is one) and matches_text_read_on; None when the quoted lines
    were not all found in the source's text, or it has no date on which it was checked."""
    if not matches_text_read_on or not facts or not facts['checked_on']:
        return None
    return min(d for d in (facts['checked_on'], facts['current_to'], matches_text_read_on) if d)


def looks_like_edition(day, records, first_day):
    """Is `day`, given by these records, the date of an edition and not of a check?  `first_day` is the day the
    encoding's L4 was first committed (None if unknown).  A day of reading of one of the records is never one."""
    if any(day in m['reading_days'] for m in records):
        return False
    if day < OLDEST or first_day is None:
        return True
    if (datetime.date.fromisoformat(first_day) - datetime.date.fromisoformat(day)).days > MOST_DAYS_BEFORE_L4:
        return True
    return any(day in m['version_days'] for m in records)


def checked_as_at(sources, records, first_day):
    """`sources` is an encoding's list of {record, matches_text_read_on?}.  -> None when there are none; else
    {'date': D, 'earliest': ref, 'sources': n}, or {'unknown_for': [ref, ...], 'sources': n}, which has
    'looks_like_edition': D too where the day found is not one of a check (see looks_like_edition)."""
    if not sources:
        return None
    reaches = []
    unknown = []
    for s in sources:
        m = records.get(s['record'])
        r = reach(facts_of(m) if m else None, s.get('matches_text_read_on'))
        if r is None:
            unknown.append(s['record'])
        else:
            reaches.append((r, s['record']))
    if unknown:
        return {'unknown_for': sorted(unknown), 'sources': len(sources)}
    date, ref = min(reaches)
    at_date = sorted(x for d, x in reaches if d == date)
    if looks_like_edition(date, [records.get(x) for x in at_date], first_day):
        return {'unknown_for': at_date, 'looks_like_edition': date, 'sources': len(sources)}
    return {'date': date, 'earliest': ref, 'sources': len(sources)}


def long_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f'{d.day} {MONTH_NAMES[d.month - 1]} {d.year}'


def counted_for_form_2(refs, folder):
    """The records form 2 may count: not one under another encoding's folder.  `folder` is the encoding's own."""
    if not folder:
        return list(refs)
    others = folder.rsplit('/', 1)[0] + '/'
    return [r for r in refs if not r.startswith(others) or r.startswith(folder + '/')]


def reading_day(refs, records):
    """The earliest day of reading among records, the record that has it, and whether the days differ:
    (day, ref, differ), or None.

    A record that deposits no text is left out: no source text was read for it.  None when a record cannot be read, or
    one that deposits a text has no day of reading, or none is left."""
    days = []
    for ref in refs:
        m = records.get(ref)
        if m is None:
            return None
        if not m['deposited'] and not m.get('linked'):       # a linked source was read, though its text is not kept
            continue
        day = facts_of(m)['read_on']
        if day is None:
            return None
        days.append((day, ref))
    return (*min(days), len({d for d, _ in days}) > 1) if days else None


def form_of(result, refs, records, l4_day, folder=None):
    """Which form an encoding's replies take -> (form, day, ref, earliest).

    `result` is what checked_as_at returned (or None); `refs` are the records the encoding rests on, or all of the
    subject's when none is singled out; `l4_day` is the day its L4 last changed in content (None if unknown).
    `earliest` is True where form 2 gives the earliest of different days."""
    if result and 'date' in result:
        return 1, result['date'], result['earliest'], False
    if not (result and 'looks_like_edition' in result):
        read = reading_day(counted_for_form_2(refs, folder), records)
        if read and l4_day and read[0] <= l4_day:
            return 2, read[0], read[1], read[2]
    return 3, None, None, False


def reply_sentence(form, day, today, *, earliest=False, no_text_for=None, instrument=None, from_not_established=False):
    """The sentence a reply carries.  `form`, `day` and `earliest` are as form_of gives them; `today` is the day of
    asking, or None to leave the age out, as the page does.

    no_text_for           a date for which we hold no text; `instrument` is the amending instrument cited by the
                          encoding's dated rule for it, if it has one.
    from_not_established  the question is about a past date, we hold a text, and have not established from when it applied."""
    if form == 3:
        out = WORDING[3]
    else:
        out = WORDING['earliest' if form == 2 and earliest else form].format(day=long_date(day))
        if today:
            age = (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(day)).days
            out += WORDING['age'].format(n=age) if age > STALE_AFTER_DAYS else ''
        out += '.'
    if no_text_for:
        out += WORDING['no_text'].format(q=long_date(no_text_for))
        if instrument:
            out += WORDING['dated_rule'].format(instrument=instrument)
    elif from_not_established:
        out += WORDING['from_not_established']
    return out
