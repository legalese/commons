#!/usr/bin/env python3
"""Read every source record in a checked-out tree and print a table of what each is missing.

Run from the repository root:   python3 -I docs/source-record/report.py [--root DIR] [--out DIR] [--commit SHA]

  --root DIR    the checked-out tree to read (default: the current directory)
  --out DIR     also write records.tsv (one row per record) and summary.json there
  --commit SHA  the commit to name in the report (default: $GITHUB_SHA, else `git rev-parse HEAD`, else unknown)

It reads, and only reads:
  * every  *.meta.json                      (one record per file)
  * every  source-bundle.json               (one record per documents[] entry)
and counts, without mapping, the other manifests it finds (sources.json, *-manifest.json, *.source.json,
*.versions.json).  It reads the .l4 files only to count which encodings quote a deposited text.
It makes no network request and writes nothing into the tree.  The folder docs/source-record/ is skipped,
because its fixtures and examples are not deposits.

Exit status: 0 whatever the data contains.  A file that is not valid JSON, or not a JSON object, or that the mapping
cannot read, is counted and listed in the output; it is never fatal.  A non-zero status means a bug in this script
(an uncaught exception) or a root that is not a folder (2), and the workflow that runs it lets that step fail
without failing the pull request.

A field of the one record has one of five states:
  ok       a machine-readable value was found (a bare date, a hash, an identifier)
  words    only prose was found; for a date, the date was read out of the prose
  reason   absent, and the record says why (a key in one of the *_REASON_KEYS lists below)
  na       the field does not apply (words and proof when no text is deposited)
  gap      absent with no reason

The tables of key names at the top of this file ARE the definition of the mapping from today's keys to the record
described in README.md; the table in the README is for reading.  Change a mapping here, in one place.
"""
import argparse
import collections
import csv
import datetime
import json
import os
import re
import subprocess
import sys
import time
from urllib.parse import urlparse

# ----------------------------------------------------------------------------------------------
# THE MAPPING: names in use today -> the one record
#
# Every choice in this file is decided by Claude 2026-12-29, pending Meng's review: the tables of key names in this
# block (which key stands for which field, which comes first when a record has several), the date rules (DATE_RX),
# which reason explains which field, what counts as a hash, and each special case in map_record and
# map_bundle_document (each is marked again where it is made).  A key that no table lists is not read: its field
# counts as a gap.
# ----------------------------------------------------------------------------------------------
NAME_STRONG = ['law_id', 'act_id', 'sso_id', 'hkel_identifier', 'eli', 'act_no', 'urn', 'ecli', 'base_celex', 'celex', 'mrdoc_id', 'name.id']   # the work's id before a version's
NAME_WEAK = ['source_id', 'id', 'number', 'citation', 'designation']          # may be our own slug; counted apart
URL_KEYS = ['landing_url', 'url', 'register_url', 'text_url', 'pdf_url', 'xml_url', 'official_url', 'listing_page', 'versions_api', 'name.url']
READ_ON_KEYS = ['retrieved_date', 'retrieved_at_utc', 'retrieved_utc', 'retrieved_at', 'retrieved', 'retrieved_utc_first',
                'text_retrieved_at', 'api_retrieved_at_utc', 'pdf_retrieved_utc', 'deposited_date', 'text_deposited_date',
                'retrieved_date_local', 'fetched_on', 'read_on']
INDEX_KEYS = ['indexed_date', 'listing_read_on']                                                  # read_on for an entry whose text is not deposited
EDITION_LABEL_KEYS = ['version_id', 'listed_version', 'compilation_number', 'version', 'version_served', 'edition_date',
                      'version_basis', 'compilation_id', 'historical_versions', 'edition.label']
EDITION_FROM_KEYS = ['in_force_from', 'applicable_from', 'effective_date', 'consolidation_from', 'currency_start',
                     'compilation_date', 'version_date', 'listed_version', 'covers.from', 'edition.from']
# A date of another kind: a publication, registration or commencement date.  It is not an edition date, so it is
# counted apart (edition state 'other date') and never as a from-date.
OTHER_DATE_KEYS = ['current_version.publication_date', 'commenced']
# An end date in today's keys is the register's last day (inclusive); the record's `to` is the day after, so one day is added.
# The record's own `edition.to` is already exclusive and is read as given.  Decided by Claude 2026-12-29, pending Meng's review.
INCLUSIVE_END_KEYS = ['in_force_to', 'covers.to']
EXCLUSIVE_END_KEYS = ['edition.to']
EDITION_ASOF_KEYS = ['as_at', 'in_force_as_at', 'as_in_force_at', 'currency_date', 'current_to', 'xml_lims_current_date',
                     'current_version.point_in_time', 'version_as_at', 'in_force.as_of', 'edition.current_to']
EDITION_WORDS_KEYS = ['in_force', 'version_as_at', 'currency', 'in_force_note', 'in_force_check', 'version_served',
                      'in_force.statement', 'currency_notes', 'doc_status', 'edition.words']
VERDICT_ONLY = {'yes', 'no', 'unclear', 'true', 'false', 'n/a'}                # in_force that is only our verdict, not the publisher's words
# A later check is a key that carries its date in its name: check_2026_12_01, recheck_2026_12_01, landing_check_2026_12_01.
# It counts only when that date is later than read_on.  checked_on defaults to read_on, so a record with no such key has none.
LATER_CHECK_DATED = re.compile(r'^(?:re|landing_)?check_(\d{4})_(\d{2})_(\d{2})$|^recheck_(\d{4})_(\d{2})_(\d{2})$')
# A path may reach into an object (`text.sha256`) or into a list of objects (`downloads[].sha256`).  A hash key counts only
# when its value is 64 hexadecimal digits, so "pending" is not a hash.  A key `hand_saved_YYYY_MM_DD` also counts as
# proof when it has a `sha256`.
WORDS_HASH_KEYS = ['text_sha256', 'sha256_text', 'source_text_sha256', 'text_sha256_if_converted', 'text.sha256', 'words.sha256']
PROOF_KEYS = ['download_sha256', 'pdf_sha256', 'html_sha256', 'sha256_downloads_concatenated', 'xml_sha256', 'integrity.sha256',
              'download.sha256', 'downloads[].sha256', 'download_sha256_combined', 'sections[].download_sha256',
              'proof.inputs[].download_sha256']
CONVERTER_KEYS = ['converter', 'conversion', 'text_extraction', 'pdftotext_version', 'text_route', 'text.conversion', 'text.converter', 'proof.converter']
CONVERTER_HASH_KEYS = ['converter_sha256', 'proof.converter.converter_sha256']
# A `version_kind` that calls the `as_at` date a version identifier or a version date makes `as_at` the date of the version
# (a from-date) and not the date to which the text is current.  Decided by Claude 2026-12-29, pending Meng's review.
VERSION_DATE_KIND = re.compile(r'version (?:identifier|date|label)', re.I)
# In a key that gives the register's own words, a date that follows the word "read" ("read 2026-10-20") is the day we read the page,
# not a date the register vouches for, and is not counted.  (An `in_force` sentence that is our own verdict, "yes, as read on D",
# is not treated this way: its date is counted as an as-of date, and the edition state says it is only our read date.)
# Decided by Claude 2026-12-29, pending Meng's review.
READ_MARK = re.compile(r'\bread(?:\s+on)?\s*:?\s*$', re.I)
HAND_SAVED = re.compile(r'^hand_saved_\d{4}_\d{2}_\d{2}$')
TO_BE_FIXED = re.compile(r'\bto be (?:appointed|fixed|proclaimed|notified|determined|named|set)\b|\bnot yet\b', re.I)
HEX64 = re.compile(r'^(?:sha256:)?[0-9a-fA-F]{64}$')
# A reason explains only its own field.  A field that is absent without a reason of its own is a gap, whatever other
# reasons the record gives (a reason why no text is deposited does not explain a missing edition, hash or converter).
EDITION_REASON_KEYS = ['edition_absent_reason', 'covers_absent_reason']
FROM_REASON_KEYS = EDITION_REASON_KEYS + ['edition.from_absent_reason']
ASOF_REASON_KEYS = EDITION_REASON_KEYS + ['edition.current_to_absent_reason']
EDWORDS_REASON_KEYS = EDITION_REASON_KEYS + ['edition.words_absent_reason']
WORDS_REASON_KEYS = ['words_absent_reason', 'text_sha256_absent_reason']
PROOF_REASON_KEYS = ['proof_absent_reason', 'integrity.sha256_absent_reason']
CONVERTER_REASON_KEYS = ['converter_absent_reason', 'proof.converter_absent_reason']
REGISTER_NAMES = {'legislation.gov.au': 'legislation.gov.au (Federal Register of Legislation)', 'www.legislation.gov.au': 'legislation.gov.au (Federal Register of Legislation)'}
FIELDS = ['name', 'edition_from', 'edition_asof', 'edition_words', 'read_on', 'later_check', 'words', 'proof', 'converter']
TEXT_EXTENSIONS = ('.txt', '.xml', '.html', '.pdf')     # a file of the same stem with one of these beside a record is its text
SKIP_PREFIX = 'docs/source-record'                      # this folder's fixtures and examples are not deposits

MONTHS = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)+$')       # lowercase kebab-case: ours (a folder or file slug), not a register's


def _ymd(y, m, d):
    try:
        return datetime.date(int(y), int(m), int(d)).isoformat()
    except (ValueError, TypeError):
        return None


def next_day(iso):
    """The day after an ISO date, or None for 9999-12-31, which has no day after it: a record that ends on that day has no end."""
    d = datetime.date.fromisoformat(iso)
    return None if d == datetime.date.max else (d + datetime.timedelta(days=1)).isoformat()


def _month(name):
    return MONTHS.get(name[:3].lower())


# The date rules: ISO and eight digits; day month-name year; month-name day, year; dots are day first; a slash form is read
# only when the order is certain: month first with a day above 12 (10/19/2026), or day first with a day above 12
# (19/10/2026); a slash date whose day and month are both 12 or under is refused.  Decided by Claude 2026-12-29,
# pending Meng's review.
DATE_RX = [
    re.compile(r'(?<![\d-])(\d{4})-(\d{2})-(\d{2})(?!\d)'),                                           # ISO
    re.compile(r'(?<!\d)(\d{4})(\d{2})(\d{2})(?!\d)'),                                                # 20250309
    re.compile(r'(?<!\d)(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]{3,9})\.?,?\s+(\d{4})'),                  # 1 November 2025
    re.compile(r'(?<![A-Za-z])([A-Za-z]{3,9})\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})'),            # January 1, 2005
    re.compile(r'(?<!\d)(\d{1,2})\.(\d{1,2})\.(\d{4})(?!\d)'),                                         # 9.7.2026 (day first)
    re.compile(r'(?<!\d)(\d{1,2})/(\d{1,2})/(\d{4})(?!\d)'),                                           # 10/19/2026 or 19/10/2026 (read only when one number is above 12; otherwise refused)
]


def dates_in(s):
    """All dates in a string, as ISO, with the character span of each: [(start, end, iso)], in order of position."""
    out = []
    for i, rx in enumerate(DATE_RX):
        for m in rx.finditer(s):
            g = m.groups()
            if i in (0, 1):
                iso = _ymd(g[0], g[1], g[2])
            elif i == 2:
                mo = _month(g[1])
                iso = _ymd(g[2], mo, g[0]) if mo else None
            elif i == 3:
                mo = _month(g[0])
                iso = _ymd(g[2], mo, g[1]) if mo else None
            elif i == 4:
                iso = _ymd(g[2], g[1], g[0])
            else:
                a, b = int(g[0]), int(g[1])
                if a <= 12 and b > 12:
                    iso = _ymd(g[2], a, b)
                elif a > 12 and b <= 12:
                    iso = _ymd(g[2], b, a)
                else:
                    iso = None
            if iso:
                out.append((m.start(), m.end(), iso))
    out.sort()
    return out


def parse_date(v, skip_read=False):
    """-> ('bare', iso) when the value is a date and nothing much else, ('words', iso) when a date sits in prose, else None.
    With skip_read, a date that follows the word "read" is not counted."""
    if not isinstance(v, str):
        return None
    s = v.strip()
    ds = dates_in(s)
    if skip_read:
        ds = [d for d in ds if not READ_MARK.search(s[:d[0]])]
    if not ds:
        return None
    a, b, iso = ds[0]
    rest = (s[:a] + s[b:]).strip()
    if re.fullmatch(r'[T\s\d:.+Z()A-Za-z-]{0,40}', rest or '') and len(rest) <= 12 + len('(recorded)') and not re.search(r'[a-z]{4,}', rest):
        return ('bare', iso)
    return ('words', iso)


def subject_of(path):
    """The subject folder of a record or an L4 file: the path cut at the earliest of /registers/, /source/, /encodings/."""
    cuts = [path.index(sep) for sep in ('/registers/', '/source/', '/encodings/') if sep in path]
    return path[:min(cuts)] if cuts else '/'.join(path.split('/')[:3])


def present(v):
    return v not in (None, '', [], {}, False)


def get(r, dotted):
    cur = r
    for part in dotted.split('.'):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return None
    return cur


def first_date(r, keys, skip_read=False):
    """-> (state, iso, key); state ok (bare date) | words (date read out of prose) | None."""
    best = None
    for k in keys:
        v = get(r, k)
        if not present(v):
            continue
        pd = parse_date(v, skip_read) if isinstance(v, str) else None
        if pd and pd[0] == 'bare':
            return ('ok', pd[1], k)
        if pd and best is None:
            best = ('words', pd[1], k)
        if isinstance(v, list) and v and isinstance(v[0], str) and best is None:
            best = ('words', None, k)
    return best


def host_of(r):
    for k in URL_KEYS:
        v = get(r, k)
        if isinstance(v, str) and v.startswith('http'):
            return urlparse(v).hostname or ''
    su = r.get('source_urls')
    if isinstance(su, list) and su and isinstance(su[0], str):
        return urlparse(su[0]).hostname or ''
    return ''


def values_at(r, path):
    """The values at a dotted path, going through lists where a part ends in `[]`: values_at(r, 'downloads[].sha256')."""
    cur = [r]
    for part in path.split('.'):
        is_list = part.endswith('[]')
        name = part[:-2] if is_list else part
        nxt = []
        for c in cur:
            if isinstance(c, dict) and name in c:
                v = c[name]
                if is_list:
                    nxt.extend(v if isinstance(v, list) else [])
                else:
                    nxt.append(v)
        cur = nxt
    return cur


def is_hash(v):
    return isinstance(v, str) and bool(HEX64.match(v.strip()))


def hash_keys(r, keys, hand_saved=False):
    """The keys among `keys` (and, for proof, the hand_saved_* keys) under which the record has a real hash."""
    ks = list(keys) + ([k + '.sha256' for k in r if HAND_SAVED.match(k)] if hand_saved else [])
    return [k for k in ks if any(is_hash(v) for v in values_at(r, k))]


def has_key(r, keys):
    return any(present(get(r, k)) for k in keys)


def map_record(path, r, kind='meta', files=frozenset()):
    """-> dict of field -> (state, value, key) plus bookkeeping.  `files` is the set of every path in the tree."""
    out = {'path': path, 'kind': kind}
    parts = path.split('/')
    out['country'] = parts[1] if len(parts) > 1 else ''
    host = host_of(r)
    out['register'] = (REGISTER_NAMES.get(host) or host.removeprefix('www.')) if host else '(no url) ' + out['country']
    td = r.get('text_deposited')
    if isinstance(td, str):
        td = {'true': True, 'false': False}.get(td.strip().lower(), td)
    stem = path[:-len('.meta.json')] if path.endswith('.meta.json') else None
    # A text file of the same stem beside the record counts as the deposited text when the record does not say
    # text_deposited itself.  Decided by Claude 2026-12-29, pending Meng's review.
    sibling = bool(stem) and any((stem + e) in files for e in TEXT_EXTENSIONS)
    has_text = (td is True) or (td is None and (any(present(r.get(k)) for k in WORDS_HASH_KEYS) or present(r.get('text_file')) or present(r.get('file')) or present(get(r, 'words.text_file')) or sibling))
    # A linked source keeps the hash of its words and not the words: nothing is deposited, and words, proof and converter
    # are still asked of it.  Decided by Claude 2027-01-02, pending Meng's review.
    out['linked'] = bool(present(get(r, 'words.text_file_absent_reason')))
    if out['linked']:
        has_text = False
    out['deposited'] = bool(has_text)

    # name
    strong = [k for k in NAME_STRONG if present(get(r, k))]
    weak = [k for k in NAME_WEAK if present(r.get(k))]
    if strong:
        out['name'] = ('ok', get(r, strong[0]), strong[0])
    elif weak:
        val = r[weak[0]]
        slug = isinstance(val, str) and bool(SLUG.match(val))
        out['name'] = ('slug', val, weak[0]) if slug else ('words', val, weak[0])   # words = register-style id or citation, origin not certain
    elif any(present(get(r, k)) for k in URL_KEYS):
        out['name'] = ('words', None, 'url')
    else:
        out['name'] = ('gap', None, None)

    # edition: from, to, as-of, words
    ef = first_date(r, EDITION_FROM_KEYS, skip_read=True)
    # A label of the form "from D to D" gives both ends: a date before the word "to" is the from-date and a date after it is
    # the end.  The end is the register's last day (inclusive), so the `to` of the record is one day later.  A date is
    # taken from the side it stands on, so "from Jan 2022 to 31 Dec 2024" has no from-date.
    # Decided by Claude 2026-12-29, pending Meng's review.
    v = r.get('version')
    vto = None
    lm = re.search(r'\bfrom\b(.*?)\bto\b', v, re.I | re.S) if isinstance(v, str) else None
    if lm:
        before, after = dates_in(v[lm.start(1):lm.end(1)]), dates_in(v[lm.end():])
        if before:
            ef = ('ok', before[0][2], 'version(from..to)')
        if after and next_day(after[0][2]):
            vto = ('ok', next_day(after[0][2]), 'version(to; inclusive end, +1 day)')
    # The date at the end of a version id (New Zealand's) is taken as the version's from-date.  Counted as 'words',
    # not 'ok'.  Decided by Claude 2026-12-29, pending Meng's review.
    vid = r.get('version_id')
    if ef is None and isinstance(vid, str):
        dv = dates_in(vid)
        if dv:
            ef = ('words', dv[-1][2], 'version_id(date suffix; assumed to be the version date)')
    asof_keys = EDITION_ASOF_KEYS
    if VERSION_DATE_KIND.search(str(r.get('version_kind', ''))) and present(r.get('as_at')):
        asof_keys = [k for k in EDITION_ASOF_KEYS if k != 'as_at']
        av = first_date(r, ['as_at'], skip_read=True)
        if ef is None and av:
            ef = (av[0], av[1], 'as_at(version date)')
    ea = first_date(r, asof_keys, skip_read=True)
    vv = r.get('version')
    # A bare-date `version` is a from-date when its version_kind calls it a version identifier or version date (and no other
    # key gave one), and an as-of date when version_kind names a point in time.  One date is never both.
    # Decided by Claude 2026-12-29, pending Meng's review.
    if isinstance(vv, str):
        pd = parse_date(vv)
        if pd and pd[0] == 'bare':
            if VERSION_DATE_KIND.search(str(r.get('version_kind', ''))):
                if ef is None:
                    ef = ('ok', pd[1], 'version(version date)')
            elif ea is None and re.search(r'point in time|consolidation date|current', str(r.get('version_kind', '')), re.I):
                ea = ('ok', pd[1], 'version')
    inf = r.get('in_force')
    # "comes into operation on D" in in_force is a from-date, unless the statement begins "no" or "not", or says that the day
    # is still to be appointed, fixed or proclaimed ("to come into force on a day to be appointed; see the Bill of D"): then the
    # date in it is not the start of anything.  A statement that begins "Made on D" gives the day of making, which is no
    # date of currency, so it gives no as-of date.
    # Decided by Claude 2026-12-29, pending Meng's review.
    if isinstance(inf, str) and re.search(r'comes? into (?:operation|force)|in force from|takes? effect', inf, re.I):
        pd = parse_date(inf)
        if pd and ef is None and not re.match(r'\s*(?:no|not)\b', inf, re.I) and not TO_BE_FIXED.search(inf):
            ef = ('words', pd[1], 'in_force(into operation)')
    elif ea is None and isinstance(inf, str) and not re.match(r'\s*made\s+on\b', inf, re.I):
        pd = parse_date(inf)
        if pd:
            ea = ('words', pd[1], 'in_force')
    out['edition_from'] = ef or (('reason', None, None) if has_key(r, FROM_REASON_KEYS) else ('gap', None, None))
    out['edition_asof'] = ea or (('reason', None, None) if has_key(r, ASOF_REASON_KEYS) else ('gap', None, None))
    wk = None
    for k in EDITION_WORDS_KEYS:
        val = get(r, k)
        if not present(val):
            continue
        if k == 'in_force' and isinstance(val, str) and val.strip().lower() in VERDICT_ONLY:
            continue
        if k == 'in_force' and isinstance(val, dict):
            continue
        wk = k
        break
    lab = [k for k in EDITION_LABEL_KEYS if present(get(r, k))]
    out['edition_label'] = lab[0] if lab else None
    out['edition_words'] = ('words', None, wk) if wk else (('reason', None, None) if has_key(r, EDWORDS_REASON_KEYS) else ('gap', None, None))
    et = first_date(r, INCLUSIVE_END_KEYS)
    if vto is None and et and et[1]:
        et = (et[0], next_day(et[1]), et[2] + '(inclusive end, +1 day)') if next_day(et[1]) else None
    out['edition_to'] = vto or et or first_date(r, EXCLUSIVE_END_KEYS)
    od = first_date(r, OTHER_DATE_KEYS)

    # read_on
    ro = first_date(r, READ_ON_KEYS)
    if ro is None:
        ri = first_date(r, INDEX_KEYS)
        if ri:
            # Where no text is deposited, indexed_date is the day the register's listing was read ('index').  Where a text is
            # deposited it is a read date of its own kind ('indexed'), counted apart from both.
            # Decided by Claude 2026-12-29, pending Meng's review.
            ro = ('indexed' if out['deposited'] else 'index', ri[1], 'indexed_date')
    out['read_on'] = ro or ('gap', None, None)

    # The edition's state: a date of its own (a from-date, or an as-of date before the day we read the text), an as-of date
    # on or after our own read date (a register cannot have vouched on the day we read it for a day that had not come, and
    # its clock may be a day ahead of ours), the register's words only, a label only, a reason, or nothing.
    # Decided by Claude 2026-12-29, pending Meng's review.
    ed = out['edition_asof'][1] if out['edition_asof'][0] in ('ok', 'words') else None
    has_from = out['edition_from'][0] in ('ok', 'words')
    if has_from or (ed and (out['read_on'][1] is None or ed < out['read_on'][1])):
        out['edition_state'] = 'date'
    elif ed:
        out['edition_state'] = 'read date only'
    elif od:
        out['edition_state'] = 'other date'
    elif out['edition_words'][0] == 'words':
        out['edition_state'] = 'words only'
    elif out['edition_label']:
        out['edition_state'] = 'label only'
    elif any(out[f][0] == 'reason' for f in ('edition_from', 'edition_asof', 'edition_words')):
        out['edition_state'] = 'reason'
    else:
        out['edition_state'] = 'none'

    # later check: the latest dated check key whose date is after read_on
    lc = None
    for k in r:
        m = LATER_CHECK_DATED.match(k)
        if m:
            g = [x for x in m.groups() if x]
            d = _ymd(*g)
            if d and out['read_on'][1] and d > out['read_on'][1] and (lc is None or d > lc[1]):
                lc = ('ok', d, k)
    co = parse_date(r.get('checked_on'))
    if co and co[0] == 'bare' and out['read_on'][1] and co[1] > out['read_on'][1] and (lc is None or co[1] > lc[1]):
        lc = ('ok', co[1], 'checked_on')
    out['later_check'] = lc or ('gap', None, None)

    # words, proof, converter (apply only when text is deposited)
    if not out['deposited'] and not out['linked']:
        for f in ('words', 'proof', 'converter'):
            out[f] = ('na', None, 'text not deposited')
    else:
        wh = hash_keys(r, WORDS_HASH_KEYS)
        # A bare `sha256` is read as the words hash when the record names a text file and no other hash, and as the proof
        # hash otherwise.  Decided by Claude 2026-12-29, pending Meng's review.
        sh = r.get('sha256') if is_hash(r.get('sha256')) else None
        if not wh and sh and (r.get('file') or r.get('text_file')) and not any(present(r.get(k)) for k in ('pdf_url', 'download_sha256', 'text_sha256')):
            wh = ['sha256']
        out['words'] = ('ok', None, wh[0]) if wh else (('reason', None, None) if has_key(r, WORDS_REASON_KEYS) else ('gap', None, None))
        ph = hash_keys(r, PROOF_KEYS, hand_saved=True)
        if not ph and any(isinstance(a, dict) and present(a.get('url')) for a in values_at(r, 'proof.inputs[].archive')):
            ph = ['proof.inputs[].archive']      # the proposed record allows an archive copy in place of a download hash
        if not ph and any(isinstance(a, dict) and present(a.get('commit')) and present(a.get('blob')) for a in values_at(r, 'proof.inputs[]')):
            ph = ['proof.inputs[].commit']       # a git pin: the mirror's words, not the publisher's
        if not ph and sh and wh != ['sha256']:
            ph = ['sha256']
        out['proof'] = ('ok', None, ph[0]) if ph else (('reason', None, None) if has_key(r, PROOF_REASON_KEYS) else ('gap', None, None))
        ck = [k for k in CONVERTER_KEYS if present(get(r, k))]
        out['converter'] = ('ok', None, ck[0]) if ck else (('reason', None, None) if has_key(r, CONVERTER_REASON_KEYS) else ('gap', None, None))
    oe = r.get('outstanding_effects')
    ac = r.get('amendments_in_cellar_after_consolidation_date')
    out['known_changes_not_in_text'] = bool((isinstance(oe, int) and oe > 0) or (isinstance(ac, list) and ac) or present(get(r, 'edition.known_changes_not_in_text')))
    out['converter_hash'] = bool(hash_keys(r, CONVERTER_HASH_KEYS))
    return out


def map_bundle_document(path, bundle, doc, files=frozenset()):
    """One record for one documents[] entry of a source-bundle.json."""
    r = {'title': doc.get('title'), 'citation': doc.get('citation'), 'url': doc.get('url'), 'retrieved': doc.get('retrieved'),
         'covers': doc.get('covers'), 'text_deposited': True, 'integrity': doc.get('integrity') or {},
         'source_id': doc.get('id'), 'converter': None}
    # The bundle's currency statement is lifted onto the document it names and onto every document whose role is current;
    # the bundle's words hash (one assembled text for all its documents) is lifted onto every document.
    # Decided by Claude 2026-12-29, pending Meng's review.
    inf = bundle.get('in_force')
    if inf and ((isinstance(inf, dict) and inf.get('document') == doc.get('id')) or doc.get('role') == 'current'):
        r['in_force'] = inf
    assembled = bundle.get('assembled')
    if isinstance(assembled, dict) and assembled.get('sha256'):
        r['text_sha256'] = assembled['sha256']
    if doc.get('covers_absent_reason'):
        r['covers_absent_reason'] = doc['covers_absent_reason']
    if not r['covers']:
        r.pop('covers')
    m = map_record(path + '#' + str(doc.get('id')), r, kind='bundle', files=files)
    m['converter'] = ('na', None, 'bundle documents carry no converter field')
    if doc.get('role') in ('current', 'historical', 'amendment', 'instrument'):
        m['role'] = doc['role']
    return m


# ----------------------------------------------------------------------------------------------
# Reading the tree
# ----------------------------------------------------------------------------------------------
OTHER_MANIFEST = re.compile(r'(?:^|/)(sources\.json|[^/]*-manifest\.json|[^/]*\.source\.json|[^/]*\.versions\.json)$')
RX_QUOTING = re.compile(rb'^-- src:', re.M)
RX_REF_NOID = re.compile(rb'^@ref .*src:[0-9]', re.M)
RX_REF_ID = re.compile(rb'^@ref .*src:[A-Za-z][A-Za-z0-9_.-]*:[0-9]', re.M)
ARMS_MARK = b'RULES EFFECTIVE DATE'


def list_files(root):
    """Every file under root as a '/'-separated path from root, in byte order of the path; .git and SKIP_PREFIX left out."""
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root).replace(os.sep, '/')
        rel_dir = '' if rel_dir == '.' else rel_dir
        dirnames[:] = [d for d in dirnames if d != '.git' and ((rel_dir + '/' + d) if rel_dir else d) != SKIP_PREFIX]
        for f in filenames:
            found.append((rel_dir + '/' + f) if rel_dir else f)
    found.sort(key=lambda p: p.encode('utf-8', 'surrogateescape'))
    return found


def read_json_object(root, rel):
    """-> the JSON object in the file; raises ValueError (with a short reason) when it cannot be read as one."""
    try:
        with open(os.path.join(root, rel), 'rb') as fh:
            body = fh.read()
    except OSError as e:
        raise ValueError('cannot read: ' + str(e.strerror or e)[:60])
    try:
        data = json.loads(body)
    except (ValueError, RecursionError) as e:       # UnicodeDecodeError is a ValueError
        raise ValueError('not valid JSON: ' + str(e)[:60])
    if not isinstance(data, dict):
        raise ValueError('not a JSON object')
    return data


def tidy_failures(failed):
    """One entry for each file and reason, with the number of documents when one bundle fails the same way for several."""
    counts = collections.Counter(failed)
    return [(p, why + (f' (for {n} documents)' if n > 1 else '')) for (p, why), n in counts.items()]


def collect(root):
    """Read the tree and return everything the report prints.  Never raises for what the data contains."""
    files = list_files(root)
    fileset = frozenset(files)
    meta = [f for f in files if f.endswith('.meta.json')]
    bundles = [f for f in files if f.endswith('/source-bundle.json') or f == 'source-bundle.json']
    manifests = [f for f in files if OTHER_MANIFEST.search(f)]

    mapped = []
    failed = []                                      # (path, reason): a file that could not be turned into records
    for f in meta:
        try:
            r = read_json_object(root, f)
        except ValueError as e:
            failed.append((f, str(e)))
            continue
        try:
            mapped.append(map_record(f, r, files=fileset))
        except Exception as e:                       # a record the mapping cannot read is a finding, not a crash
            failed.append((f, 'could not be mapped: ' + type(e).__name__ + ': ' + str(e)[:60]))
    for f in bundles:
        try:
            b = read_json_object(root, f)
        except ValueError as e:
            failed.append((f, str(e)))
            continue
        docs = b.get('documents')
        if not isinstance(docs, list) or not docs:
            failed.append((f, 'no documents[] entries'))
            continue
        for d in docs:
            try:
                mapped.append(map_bundle_document(f, b, d, files=fileset))
            except Exception as e:
                failed.append((f, 'a document could not be mapped: ' + type(e).__name__ + ': ' + str(e)[:60]))

    failed = tidy_failures(failed)

    # Which encodings quote a deposited text with -- src: lines, and how the @ref locators name their text.
    l4 = [f for f in files if f.endswith('.l4')]
    quoting, arms = set(), set()
    ref_noid = ref_id = 0
    for f in l4:
        try:
            with open(os.path.join(root, f), 'rb') as fh:
                body = fh.read()
        except OSError:
            continue
        if RX_QUOTING.search(body):
            quoting.add(f)
        if RX_REF_NOID.search(body):
            ref_noid += 1
        if RX_REF_ID.search(body):
            ref_id += 1
        if ARMS_MARK in body:
            arms.add(f)
    l4_subjects_files = [f for f in l4 if f.startswith('subjects/')]
    enc = collections.defaultdict(lambda: [0, 0])
    for f in l4_subjects_files:
        parts = f.split('/')
        if 'encodings' in parts:
            i = parts.index('encodings')
            key = '/'.join(parts[:i + 2])
        else:
            key = '/'.join(parts[:3])
        enc[key][0] += 1
        if f in quoting:
            enc[key][1] += 1
    l4_subjects = {subject_of(f) for f in l4_subjects_files}
    for m in mapped:
        m['encoded'] = subject_of(m['path']) in l4_subjects
    return {
        'meta': meta, 'bundles': bundles, 'manifests': manifests, 'mapped': mapped, 'failed': failed,
        'encodings_with_l4': len(enc), 'encodings_quoting_a_deposited_file': sum(1 for v in enc.values() if v[1]),
        'ref_noid': ref_noid, 'ref_id': ref_id,
        'arms': sorted(arms), 'arm_subjects': sorted({'/'.join(f.split('/')[:3]) for f in arms}),
    }


# ----------------------------------------------------------------------------------------------
# Counting and printing
# ----------------------------------------------------------------------------------------------
def count_by_register(mapped, only_encoded=False):
    reg = collections.defaultdict(collections.Counter)
    for m in mapped:
        if only_encoded and not m['encoded']:
            continue
        c = reg[m['register']]
        c['n'] += 1
        c['deposited'] += m['deposited']
        c['ed:' + m['edition_state']] += 1
        c['from'] += (m['edition_from'][0] in ('ok', 'words'))
        c['asof'] += (m['edition_asof'][0] in ('ok', 'words') and bool(m['edition_asof'][1]))
        c['ro:' + m['read_on'][0]] += 1
        c['lc:' + m['later_check'][0]] += 1
        c['name:' + m['name'][0]] += 1
        for f in ('words', 'proof', 'converter'):
            c[f + ':' + m[f][0]] += 1
        c['conv_hash'] += m['converter_hash']
    return reg


def summarise(data, commit):
    mapped = data['mapped']
    reg = count_by_register(mapped)
    tot = collections.Counter()
    for c in reg.values():
        tot.update(c)
    rows = sorted(reg.items(), key=lambda kv: -kv[1]['n'])
    by_subj = collections.defaultdict(list)
    for m in mapped:
        by_subj[subject_of(m['path'])].append(m)
    multi = {k: v for k, v in by_subj.items() if len(v) > 1}
    multi_days = {k: v for k, v in multi.items() if len({x['read_on'][1] for x in v if x['read_on'][1]}) > 1}
    extras = {'subjects_with_records': len(by_subj), 'subjects_with_more_than_one_record': len(multi),
              'of_those_read_on_different_days': len(multi_days),
              'records_with_an_end_date': sum(1 for m in mapped if m['edition_to'] and m['edition_to'][1]),
              'records_with_known_changes_not_in_text': sum(1 for m in mapped if m.get('known_changes_not_in_text')),
              'records_of_linked_sources': sum(1 for m in mapped if m.get('linked')),
              'l4_files_with_ref_locator_without_id': data['ref_noid'], 'l4_files_with_ref_locator_with_id': data['ref_id']}
    summary = {'commit': commit, 'records': len(mapped), 'meta_json_files': len(data['meta']), 'bundle_files': len(data['bundles']),
               'bundle_documents': sum(1 for m in mapped if m['kind'] == 'bundle'),
               'parse_failures': data['failed'], 'other_manifests_not_mapped': data['manifests'],
               'totals': {k: v for k, v in sorted(tot.items())},
               'registers_listed': {n: dict(c) for n, c in rows},
               'registers': len(reg), 'extras': extras,
               'encodings_with_l4': data['encodings_with_l4'], 'encodings_quoting_a_deposited_file': data['encodings_quoting_a_deposited_file'],
               'l4_files_RULES_EFFECTIVE_DATE': len(data['arms']), 'subject_folders_with_such_arms': len(data['arm_subjects']),
               'arms_by_subject': data['arm_subjects']}
    return summary, reg, tot, rows


H1 = ('| register | records | text deposited | edition: a date | of which a from-date | as-of is only our read date | a date of another kind | words only | label only | none | absent, reason given | read on: fetched | read on: indexed_date only, text deposited | listing only | read on: gap | later check on record |\n'
      '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
H2 = ('| register | name: publisher id | name: register-style id, origin unsure | name: our slug only | name: none | words hash | words: gap | proof hash | proof: gap | converter named | converter: gap | converter hash |\n'
      '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')


def row1(name, c):
    return (f"| {name} | {c['n']} | {c['deposited']} | {c['ed:date']} | {c['from']} | {c['ed:read date only']} | {c['ed:other date']} | {c['ed:words only']} | {c['ed:label only']} | {c['ed:none']} | "
            f"{c['ed:reason']} | {c['ro:ok'] + c['ro:words']} | {c['ro:indexed']} | {c['ro:index']} | {c['ro:gap']} | {c['lc:ok']} |")


def row2(name, c):
    return (f"| {name} | {c['name:ok']} | {c['name:words']} | {c['name:slug']} | {c['name:gap']} | {c['words:ok']} | {c['words:gap']} | "
            f"{c['proof:ok']} | {c['proof:gap']} | {c['converter:ok']} | {c['converter:gap']} | {c['conv_hash']} |")


def render(data, summary, reg, tot, rows, commit, seconds):
    mapped = data['mapped']
    rest = collections.Counter()
    for _, c in rows:
        if c['n'] < 20:
            rest.update(c)
    nrest = sum(1 for _, c in rows if c['n'] < 20)
    shown = [('**all registers**', tot)] + [kv for kv in rows if kv[1]['n'] >= 20] + [(f'(other: {nrest} registers, under 20 records each)', rest)]

    reg_enc = count_by_register(mapped, only_encoded=True)
    tot_enc = collections.Counter()
    for c in reg_enc.values():
        tot_enc.update(c)
    rows_enc = sorted(reg_enc.items(), key=lambda kv: -kv[1]['n'])
    rest_enc = collections.Counter()
    for _, c in rows_enc[12:]:
        rest_enc.update(c)
    shown_enc = [('**all records of encoded subjects**', tot_enc)] + rows_enc[:12] + [(f'(other: {max(0, len(rows_enc) - 12)} registers)', rest_enc)]

    nbundle = summary['bundle_documents']
    L = []
    L.append('# Source records: gaps by register\n')
    L.append(f"Tree at commit {commit or 'unknown'}. {len(mapped)} records: {len(data['meta'])} `.meta.json` files and {nbundle} documents of "
             f"{len(data['bundles'])} `source-bundle.json` files; {len({p for p, _ in data['failed']})} files could not be read as records; "
             f"{len(data['manifests'])} other manifests are counted and not mapped.\n")
    L.append('A gap is absent with no reason of its own stated: a reason explains only the field it names. Words hash, proof and converter are not asked of a record whose text is not deposited. '
             'This report only reads files in the tree: it checks nothing against a register, and it does not check that a hash matches the file it names. '
             'A key that the tables in report.py do not list is not read, and its field counts as a gap.\n')
    L.append('## Table 1: time\n\n' + H1 + '\n' + '\n'.join(row1(n, c) for n, c in shown) + '\n')
    L.append('## Table 2: time, for the records of subjects that have an L4 encoding\n\n' + H1 + '\n' + '\n'.join(row1(n, c) for n, c in shown_enc) + '\n')
    L.append('## Table 3: name, words, proof\n\n' + H2 + '\n' + '\n'.join(row2(n, c) for n, c in shown) + '\n')
    if data['failed']:
        L.append('## Files that could not be read as records\n\n' + '\n'.join(f'- `{p}`: {why}' for p, why in data['failed'][:50])
                 + (f"\n- and {len(data['failed']) - 50} more" if len(data['failed']) > 50 else '') + '\n')
    if data['manifests']:
        L.append('## Other manifests (counted, not mapped)\n\n' + '\n'.join(f'- `{p}`' for p in data['manifests']) + '\n')
    ex = summary['extras']
    L.append('## Other counts\n\n'
             f"- subjects with records: {ex['subjects_with_records']}; with more than one record: {ex['subjects_with_more_than_one_record']}; "
             f"of those, read on different days: {ex['of_those_read_on_different_days']}\n"
             f"- records with an end date: {ex['records_with_an_end_date']}; naming changes not in the text: {ex['records_with_known_changes_not_in_text']}\n"
             f"- records of linked sources (the words' hash kept, not the words): {ex['records_of_linked_sources']}\n"
             f"- encoding folders with L4 files: {summary['encodings_with_l4']}; of those, quoting a deposited text with `-- src:` lines: "
             f"{summary['encodings_quoting_a_deposited_file']}\n"
             f"- `.l4` files with an `@ref` locator that names no text (`src:N`): {ex['l4_files_with_ref_locator_without_id']}; that names one (`src:ID:N`): "
             f"{ex['l4_files_with_ref_locator_with_id']}\n"
             f"- `.l4` files with a `RULES EFFECTIVE DATE`: {summary['l4_files_RULES_EFFECTIVE_DATE']}, in {summary['subject_folders_with_such_arms']} subject folders\n")
    L.append(f'Took {seconds:.1f} s.\n')
    return '\n'.join(L)


def write_outputs(out_dir, data, summary):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'records.tsv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh, delimiter='\t')
        w.writerow(['path', 'kind', 'register', 'deposited'] + FIELDS + ['edition_state', 'edition_to', 'edition_label', 'read_on_value', 'edition_asof_value', 'edition_from_value'])
        for m in data['mapped']:
            w.writerow([m['path'], m['kind'], m['register'], int(m['deposited'])] + [m[f][0] for f in FIELDS] + [m['edition_state']]
                       + [(m['edition_to'] or ('', '', ''))[1] if m['edition_to'] else '', m['edition_label'] or '',
                          m['read_on'][1] or '', m['edition_asof'][1] or '', m['edition_from'][1] or ''])
    with open(os.path.join(out_dir, 'summary.json'), 'w', encoding='utf-8') as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)


def head_commit(root):
    sha = os.environ.get('GITHUB_SHA')
    if sha:
        return sha
    try:
        p = subprocess.run(['git', '-C', root, 'rev-parse', 'HEAD'], capture_output=True, timeout=10)
        return p.stdout.decode().strip() or None if p.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', default='.')
    ap.add_argument('--out')
    ap.add_argument('--commit')
    a = ap.parse_args(argv)
    if not os.path.isdir(a.root):
        print(f'report.py: --root {a.root!r} is not a folder', file=sys.stderr)
        return 2
    t0 = time.monotonic()
    commit = a.commit or head_commit(a.root)
    data = collect(a.root)
    summary, reg, tot, rows = summarise(data, commit)
    if a.out:
        write_outputs(a.out, data, summary)
    text = render(data, summary, reg, tot, rows, commit, time.monotonic() - t0)
    print(text)
    path = os.environ.get('GITHUB_STEP_SUMMARY')
    if path:
        with open(path, 'a', encoding='utf-8') as fh:
            fh.write(text + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
