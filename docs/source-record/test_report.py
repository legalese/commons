#!/usr/bin/env python3
"""Tests for report.py and for the schema.  Run:  python3 -I docs/source-record/test_report.py
Each test that needs a tree builds a small one in a temporary folder (removed at the end), from the files in fixtures/.
The schema is checked with a small checker written here, which supports only the keywords the schema uses and raises on
any other, so a schema that outgrows it fails loudly instead of passing unchecked."""
import contextlib
import datetime
import importlib.util
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True      # loading report.py must not leave a __pycache__ folder in the tree
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(HERE, 'fixtures')
spec = importlib.util.spec_from_file_location('report', os.path.join(HERE, 'report.py'))
report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report)

SB = 'subjects/xx/act-1/registers/source-bundle'


def fixture(name):
    with open(os.path.join(FIXTURES, name), encoding='utf-8') as fh:
        return json.load(fh)


class Tree:
    """A temporary tree.  put() copies a fixture in (or writes text); close() removes it."""

    def __init__(self):
        self.root = tempfile.mkdtemp(prefix='srcrec-test-')

    def put(self, rel, text=None, fixture_name=None):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if fixture_name:
            shutil.copy(os.path.join(FIXTURES, fixture_name), p)
        else:
            with open(p, 'w', encoding='utf-8') as fh:
                fh.write(text)
        return p

    def close(self):
        shutil.rmtree(self.root, ignore_errors=True)


def run_main(args, env=None):
    """-> (exit status, stdout).  Runs report.main with the given environment variables set for the call."""
    names = set(env or {}) | {'GITHUB_STEP_SUMMARY'}
    old = {k: os.environ.get(k) for k in names}
    os.environ.pop('GITHUB_STEP_SUMMARY', None)       # in CI it names the job's real summary, which a test must not write to
    os.environ.update(env or {})
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            code = report.main(args)
    finally:
        for k, v in old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    return code, buf.getvalue()


class DateParsing(unittest.TestCase):
    CASES = [
        ('iso', '2026-10-13', ('bare', '2026-10-13')),
        ('iso with a time', '2026-10-13T08:15:00Z', ('bare', '2026-10-13')),
        ('eight digits', '20250309', ('bare', '2025-03-09')),
        ('day month-name year', '1 November 2025', ('bare', '2025-11-01')),
        ('ordinal day', '9th June 2026', ('bare', '2026-06-09')),
        ('month-name day, year', 'January 1, 2005', ('bare', '2005-01-01')),
        ('dots are day first', '9.7.2026', ('bare', '2026-07-09')),
        ('slashes, month first, day above 12', '10/19/2026', ('bare', '2026-10-19')),
        ('slashes, both parts 12 or under: ambiguous, refused', '3/4/2026', None),
        ('slashes, day first with a day above 12', '13/4/2026', ('bare', '2026-04-13')),
        ('slashes, day first, end of year', '31/12/2026', ('bare', '2026-12-31')),
        ('a day that does not exist', '2026-02-30', None),
        ('a month name that does not exist', '13 Smarch 2026', None),
        ('September 31', '31 September 2026', None),
        ('a date in a short sentence is read as words', 'Current version as at 09 Oct 2026', ('words', '2026-10-09')),
        ('a date among many words', 'The consolidation was made up to the first of 2026-10-09 by the register staff', ('words', '2026-10-09')),
        ('no date', 'in force', None),
        ('empty', '', None),
        ('not a string', 20261013, None),
    ]

    def test_cases(self):
        self.assertGreaterEqual(len(self.CASES), 10)
        for label, value, expected in self.CASES:
            with self.subTest(label):
                self.assertEqual(report.parse_date(value), expected)

    def test_a_date_after_the_word_read_is_skipped_only_when_asked(self):
        v = "Code current through the 2025 Session (register's statement, read 2026-10-20)"
        self.assertEqual(report.parse_date(v), ('words', '2026-10-20'))
        self.assertIsNone(report.parse_date(v, skip_read=True))
        self.assertEqual(report.parse_date('read on 2026-10-20 and 2026-10-01', skip_read=True), ('words', '2026-10-01'))

    def test_dates_in_gives_every_date_in_order_with_spans(self):
        s = 'from 01 Sep 2022 to 10 Jan 2024'
        got = report.dates_in(s)
        self.assertEqual([d for _, _, d in got], ['2022-09-01', '2024-01-10'])
        self.assertEqual(s[got[0][0]:got[0][1]], '01 Sep 2022')


class Mapping(unittest.TestCase):
    def test_an_empty_record_maps_to_gaps(self):
        m = report.map_record(SB + '/e.meta.json', fixture('empty.meta.json'))
        for f in ('name', 'edition_from', 'edition_asof', 'edition_words', 'read_on', 'later_check'):
            self.assertEqual(m[f][0], 'gap', f)
        self.assertFalse(m['deposited'])
        for f in ('words', 'proof', 'converter'):
            self.assertEqual(m[f][0], 'na', f)       # not asked of a record whose text is not deposited
        self.assertEqual(m['edition_state'], 'none')

    def test_an_empty_record_with_a_text_file_beside_it_has_gaps_in_words_and_proof(self):
        path = SB + '/e.meta.json'
        m = report.map_record(path, {}, files=frozenset({SB + '/e.txt'}))
        self.assertTrue(m['deposited'])
        for f in ('words', 'proof', 'converter'):
            self.assertEqual(m[f][0], 'gap', f)

    def test_a_full_record_maps_to_ok(self):
        m = report.map_record(SB + '/full.meta.json', fixture('full.meta.json'))
        self.assertTrue(m['deposited'])
        for f in ('name', 'edition_from', 'edition_asof', 'read_on', 'words', 'proof', 'converter'):
            self.assertEqual(m[f][0], 'ok', f)
        self.assertEqual(m['edition_words'][0], 'words')    # the register's own sentence is words, never ok
        self.assertEqual(m['edition_state'], 'date')
        self.assertEqual(m['later_check'][0], 'gap')
        self.assertTrue(m['converter_hash'])
        self.assertEqual(m['register'], 'register.example.org')

    def test_an_as_of_date_equal_to_the_read_date_is_not_an_edition_date(self):
        r = {'law_id': 'X', 'as_at': '2026-12-10', 'retrieved_date': '2026-12-10'}
        self.assertEqual(report.map_record(SB + '/a.meta.json', r)['edition_state'], 'read date only')
        r['as_at'] = '2026-12-01'
        self.assertEqual(report.map_record(SB + '/a.meta.json', r)['edition_state'], 'date')

    def test_a_reason_explains_only_its_own_field(self):
        m = report.map_record(SB + '/r.meta.json', {'covers_absent_reason': 'the register gives no dates'})
        self.assertEqual([m[f][0] for f in ('edition_from', 'edition_asof', 'edition_words')], ['reason'] * 3)
        self.assertEqual(m['edition_state'], 'reason')
        # a reason why no text is deposited explains no edition field
        m = report.map_record(SB + '/r.meta.json', {'text_not_deposited_reason': 'the register forbids it'})
        self.assertEqual(m['edition_from'][0], 'gap')
        self.assertEqual(m['edition_state'], 'none')
        # ... and, on a record whose text is deposited, no words, proof or converter
        m = report.map_record(SB + '/r.meta.json', {'text_held_back': 'x'}, files=frozenset({SB + '/r.txt'}))
        self.assertTrue(m['deposited'])
        self.assertEqual([m[f][0] for f in ('words', 'proof', 'converter')], ['gap'] * 3)
        # each field's own reason explains it
        m = report.map_record(SB + '/r.meta.json', {'text_deposited': True, 'words_absent_reason': 'a', 'proof_absent_reason': 'b',
                                                    'converter_absent_reason': 'c'})
        self.assertEqual([m[f][0] for f in ('words', 'proof', 'converter')], ['reason'] * 3)
        m = report.map_record(SB + '/r.meta.json', {'text_deposited': True, 'integrity': {'sha256_absent_reason': 'x'}})
        self.assertEqual((m['words'][0], m['proof'][0]), ('gap', 'reason'))

    def test_a_hash_counts_in_the_nested_keys_the_tables_list(self):
        h = 'a' * 64
        cases = [
            ('text.sha256', {'text': {'sha256': h}}, 'words'),
            ('sections[].download_sha256', {'sections': [{'section': 'a', 'download_sha256': h}]}, 'proof'),
            ('download.sha256', {'download': {'sha256': h}}, 'proof'),
            ('downloads[].sha256', {'downloads': [{'note': 'x'}, {'sha256': h}]}, 'proof'),
            ('download_sha256_combined', {'download_sha256_combined': h}, 'proof'),
            ('hand_saved_*.sha256', {'hand_saved_2026_11_06': {'sha256': h}}, 'proof'),
            ('text.conversion', {'text': {'conversion': 'pdftotext'}}, 'converter'),
            ('text.converter', {'text': {'converter': 'pdftotext'}}, 'converter'),
        ]
        for label, rec, field in cases:
            with self.subTest(label):
                m = report.map_record(SB + '/n.meta.json', dict(rec, text_deposited=True))
                self.assertEqual(m[field][0], 'ok')

    def test_a_value_that_is_not_a_hash_is_not_a_hash_and_an_unlisted_key_is_not_read(self):
        h = 'a' * 64
        r = {'text_deposited': True, 'text_sha256': 'pending', 'download_sha256': 'n/a', 'downloads': [{'sha256': 'abc'}],
             'members': [{'sha256': h}], 'converter_sha256': 'unknown'}
        m = report.map_record(SB + '/n.meta.json', r)
        self.assertEqual((m['words'][0], m['proof'][0]), ('gap', 'gap'))
        self.assertFalse(m['converter_hash'])

    def test_indexed_date_is_a_listing_without_a_text_and_a_read_date_of_its_own_kind_with_one(self):
        listing = report.map_record(SB + '/i.meta.json', {'indexed_date': '2026-11-01', 'text_deposited': False})
        self.assertEqual(listing['read_on'][0:2], ('index', '2026-11-01'))
        deposited = report.map_record(SB + '/i.meta.json', {'indexed_date': '2026-11-01', 'text_deposited': True})
        self.assertEqual(deposited['read_on'][0:2], ('indexed', '2026-11-01'))

    def test_a_publication_or_commencement_date_is_a_date_of_another_kind_and_not_an_edition_date(self):
        for rec in ({'current_version': {'publication_date': '2020-01-01'}}, {'commenced': 'registered 31 March 2009'}):
            with self.subTest(list(rec)[0]):
                m = report.map_record(SB + '/o.meta.json', dict(rec, retrieved_date='2026-12-01'))
                self.assertEqual(m['edition_from'][0], 'gap')
                self.assertEqual(m['edition_state'], 'other date')

    def test_a_from_date_comes_only_from_before_the_word_to(self):
        m = report.map_record(SB + '/f.meta.json', {'version': 'Showing the law from Jan 2022 to 31 Dec 2024'})
        self.assertEqual(m['edition_from'][0], 'gap')                 # "Jan 2022" is no date, and 31 Dec 2024 is the end
        self.assertEqual(m['edition_to'][1], '2025-01-01')

    def test_a_statement_that_begins_no_or_not_gives_no_from_date_from_a_commencement_phrase(self):
        r = {'in_force': 'not yet: comes into operation on a day to be fixed; Bill dated 1 May 2026'}
        self.assertEqual(report.map_record(SB + '/n.meta.json', r)['edition_from'][0], 'gap')
        for text in ('Not in force: the Bill comes into operation on 1 May 2026 if passed', 'No, the Act comes into operation on 1 May 2026 only if passed'):
            self.assertEqual(report.map_record(SB + '/n.meta.json', {'in_force': text})['edition_from'][0], 'gap')   # the guard on "no" and "not" alone
        r = {'in_force': 'Comes into operation on 1 May 2026'}
        self.assertEqual(report.map_record(SB + '/n.meta.json', r)['edition_from'][0:2], ('words', '2026-05-01'))

    def test_a_name_is_ok_with_a_publishers_key_a_slug_or_register_style_and_a_gap_with_none(self):
        states = {k: report.map_record(SB + '/n.meta.json', rec)['name'][0] for k, rec in {
            'ok': {'law_id': 'EX-1'}, 'slug': {'source_id': 'my-slug-name'}, 'words': {'source_id': 'C2004A00467'},
            'url only': {'landing_url': 'https://register.example.org/x'}, 'gap': {}}.items()}
        self.assertEqual(states, {'ok': 'ok', 'slug': 'slug', 'words': 'words', 'url only': 'words', 'gap': 'gap'})

    def test_an_inclusive_end_date_becomes_an_exclusive_to_one_day_later(self):
        m = report.map_record(SB + '/j.meta.json', fixture('jersey.meta.json'))
        self.assertEqual(m['edition_from'][1], '2022-09-01')
        self.assertEqual(m['edition_to'][1], '2024-01-11')          # the register's last day is 2024-01-10

    def test_the_end_dates_of_today_s_keys_are_the_last_day_and_the_new_keys_are_exclusive(self):
        m = report.map_record(SB + '/e.meta.json', {'in_force_from': '2006-07-01', 'in_force_to': '2006-09-27'})
        self.assertEqual((m['edition_from'][1], m['edition_to'][1]), ('2006-07-01', '2006-09-28'))
        m = report.map_record(SB + '/e.meta.json', {'covers': {'from': '2025-04-01', 'to': '2025-04-01'}})
        self.assertEqual(m['edition_to'][1], '2025-04-02')              # a one-day edition is not empty
        m = report.map_record(SB + '/e.meta.json', {'in_force_to': '2026-12-31'})
        self.assertEqual(m['edition_to'][1], '2027-01-01')
        m = report.map_record(SB + '/e.meta.json', {'edition': {'from': '2024-01-01', 'to': '2025-01-01'}})
        self.assertEqual(m['edition_to'][1], '2025-01-01')              # the record's own to is already exclusive
        self.assertIsNone(report.map_record(SB + '/e.meta.json', {'covers': {'from': '2024-01-01', 'to': None}})['edition_to'])

    def test_an_as_at_date_is_a_from_date_when_the_record_calls_it_a_version_date_and_a_currency_date_otherwise(self):
        base = {'as_at': '2024-08-20', 'retrieved_date': '2026-12-21'}
        for kind in ('NSW Legislation point-in-time version identifier, as recorded by the corpus',
                     "the register's version date (d.m.yyyy) stamped in the RTF"):
            with self.subTest(kind):
                m = report.map_record(SB + '/a.meta.json', dict(base, version_kind=kind))
                self.assertEqual((m['edition_from'][0:2], m['edition_asof'][0]), (('ok', '2024-08-20'), 'gap'))
        m = report.map_record(SB + '/a.meta.json', dict(base, version_kind='OLRC release point (current through this date)'))
        self.assertEqual((m['edition_from'][0], m['edition_asof'][0:2]), ('gap', ('ok', '2024-08-20')))
        m = report.map_record(SB + '/a.meta.json', base)
        self.assertEqual((m['edition_from'][0], m['edition_asof'][0]), ('gap', 'ok'))

    def test_the_day_we_read_a_page_is_not_a_date_the_register_vouches_for(self):
        r = {'version_as_at': "Code current through the 2025 Session of the General Assembly (register's statement, read 2026-10-20)",
             'retrieved_utc_first': '2026-10-19T18:08:35Z'}
        m = report.map_record(SB + '/s.meta.json', r)
        self.assertEqual(m['edition_asof'][0], 'gap')
        self.assertEqual((m['edition_words'][0], m['edition_state']), ('words', 'words only'))

    def test_an_in_force_verdict_that_says_as_read_on_a_day_is_only_our_read_date(self):
        r = {'in_force': 'yes, as read on 2026-11-02', 'retrieved_date': '2026-11-02'}
        self.assertEqual(report.map_record(SB + '/g.meta.json', r)['edition_state'], 'read date only')

    def test_an_edition_of_one_day_is_not_empty(self):
        m = report.map_record(SB + '/s.meta.json', fixture('single-day.meta.json'))
        self.assertEqual((m['edition_from'][1], m['edition_to'][1]), ('2024-03-05', '2024-03-06'))

    def test_the_day_after_the_last_day_of_a_year_is_in_the_next_year(self):
        m = report.map_record(SB + '/y.meta.json', fixture('year-end.meta.json'))
        self.assertEqual((m['edition_from'][1], m['edition_to'][1]), ('2024-01-01', '2025-01-01'))

    def test_a_label_that_runs_to_current_has_a_start_and_no_end(self):
        r = {'version': 'Showing the law from 11 Jan 2024 to Current', 'retrieved_date': '2026-11-02'}
        m = report.map_record(SB + '/c.meta.json', r)
        self.assertEqual(m['edition_from'][1], '2024-01-11')
        self.assertIsNone(m['edition_to'])

    def test_the_date_at_the_end_of_a_version_id_is_a_from_date_counted_as_words(self):
        m = report.map_record(SB + '/n.meta.json', fixture('version-id.meta.json'))
        self.assertEqual(m['edition_from'][0:2], ('words', '2026-10-01'))

    def test_a_later_dated_check_counts_and_an_earlier_one_does_not(self):
        later = report.map_record(SB + '/l.meta.json', fixture('later-check.meta.json'))
        self.assertEqual(later['later_check'][0:2], ('ok', '2026-12-01'))     # the earlier key is listed first and does not hide it
        earlier = report.map_record(SB + '/e.meta.json', fixture('earlier-check.meta.json'))
        self.assertEqual(earlier['later_check'][0], 'gap')                    # one before the read date, one on the same day

    def test_the_latest_of_several_later_checks_is_the_one_kept(self):
        r = {'retrieved_date': '2026-11-01', 'check_2026_12_01': 'x', 'recheck_2026_12_15': 'y', 'landing_check_2026_11_20': 'z'}
        self.assertEqual(report.map_record(SB + '/m.meta.json', r)['later_check'][0:2], ('ok', '2026-12-15'))

    def test_a_check_with_no_read_date_to_compare_with_does_not_count(self):
        m = report.map_record(SB + '/x.meta.json', {'recheck_2026_12_01': 'checked'})
        self.assertEqual(m['later_check'][0], 'gap')

    def test_a_bundle_document_is_one_record_and_takes_the_bundles_hash_and_currency_statement(self):
        b = fixture('bundle.source-bundle.json')
        cur = report.map_bundle_document('subjects/xx/act-1/registers/source-bundle.json', b, b['documents'][0])
        old = report.map_bundle_document('subjects/xx/act-1/registers/source-bundle.json', b, b['documents'][1])
        self.assertEqual(cur['kind'], 'bundle')
        self.assertEqual(cur['words'][0], 'ok')                     # the assembled text's hash, at bundle level
        self.assertEqual(cur['proof'][0], 'ok')
        self.assertEqual(cur['edition_words'][0], 'words')          # lifted from the bundle onto the current document only
        self.assertEqual(old['edition_words'][0], 'gap')
        self.assertEqual(old['proof'][0], 'reason')                 # integrity.sha256_absent_reason
        self.assertEqual(old['role'], 'historical')
        self.assertEqual(old['edition_to'][1], '2024-01-01')          # covers.to is the last day (2023-12-31), so one day is added
        self.assertEqual(cur['edition_from'][1], '2024-01-01')
        self.assertIsNone(cur['edition_to'])                          # covers.to is null

    def test_a_bundle_whose_in_force_is_a_sentence_is_lifted_onto_its_current_document(self):
        b = {'in_force': 'In force on 2026-12-01', 'documents': [{'id': 'a', 'role': 'current', 'url': 'https://register.example.org/a'},
                                                                  {'id': 'b', 'role': 'historical', 'url': 'https://register.example.org/b'}]}
        a, bb = (report.map_bundle_document('subjects/xx/s/registers/source-bundle.json', b, d) for d in b['documents'])
        self.assertEqual(a['edition_words'][0], 'words')
        self.assertEqual(bb['edition_words'][0], 'gap')

    def test_an_as_of_date_on_or_after_the_read_date_is_only_our_read_date(self):
        for asof, state in (('2026-12-09', 'date'), ('2026-12-10', 'read date only'), ('2026-12-11', 'read date only'), ('2027-01-01', 'read date only')):
            with self.subTest(asof):
                m = report.map_record(SB + '/a.meta.json', {'as_at': asof, 'retrieved_date': '2026-12-10'})
                self.assertEqual(m['edition_state'], state)
        self.assertEqual(report.map_record(SB + '/a.meta.json', {'as_at': '2027-01-01'})['edition_state'], 'date')   # no read date to compare with
        m = report.map_record(SB + '/a.meta.json', {'as_at': '2026-12-11', 'retrieved_date': '2026-12-10', 'applicable_from': '2020-01-01'})
        self.assertEqual(m['edition_state'], 'date')                                                                    # a from-date is a date

    def test_a_bare_version_date_is_a_from_date_or_an_as_of_date_and_never_both(self):
        kind = "the register's version date (d.m.yyyy) stamped in the RTF"
        m = report.map_record(SB + '/v.meta.json', {'as_at': '2025-04-01', 'version': '2025-04-01', 'version_kind': kind})
        self.assertEqual((m['edition_from'][0:2], m['edition_asof'][0]), (('ok', '2025-04-01'), 'gap'))
        m = report.map_record(SB + '/v.meta.json', {'listed_version': '20.11.2025', 'as_at': '2025-11-20', 'version': '20.11.2025',
                                                   'version_kind': 'SA register version label: the date the current version took effect'})
        self.assertEqual((m['edition_from'][0:2], m['edition_asof'][0]), (('ok', '2025-11-20'), 'gap'))
        m = report.map_record(SB + '/v.meta.json', {'version': '2025-04-01', 'version_kind': 'HKeL version date'})
        self.assertEqual((m['edition_from'][0:2], m['edition_asof'][0]), (('ok', '2025-04-01'), 'gap'))
        m = report.map_record(SB + '/v.meta.json', {'version': '2025-04-01', 'version_kind': 'point in time of the consolidation'})
        self.assertEqual((m['edition_from'][0], m['edition_asof'][0:2]), ('gap', ('ok', '2025-04-01')))

    def test_a_day_to_be_appointed_is_no_from_date_and_made_on_is_no_as_of_date(self):
        for text in ('To come into force on a day to be appointed; see the Bill of 1 May 2026', 'comes into operation on a day to be fixed (1 May 2026)',
                     'to take effect on a day to be proclaimed: Gazette of 1 May 2026'):
            with self.subTest(text):
                m = report.map_record(SB + '/f.meta.json', {'in_force': text})
                self.assertEqual((m['edition_from'][0], m['edition_asof'][0]), ('gap', 'gap'))
        m = report.map_record(SB + '/f.meta.json', {'in_force': 'comes into operation on 1 May 2026'})
        self.assertEqual(m['edition_from'][0:2], ('words', '2026-05-01'))
        m = report.map_record(SB + '/f.meta.json', {'in_force': 'Made on 30 October 2012 under the Act'})
        self.assertEqual(m['edition_asof'][0], 'gap')
        m = report.map_record(SB + '/f.meta.json', {'in_force': 'yes, current on 30 October 2012'})
        self.assertEqual(m['edition_asof'][0:2], ('words', '2012-10-30'))

    def test_an_end_date_with_no_day_after_it_is_no_end_and_does_not_drop_the_record(self):
        m = report.map_record(SB + '/e.meta.json', {'in_force_from': '2020-01-01', 'in_force_to': '9999-12-31'})
        self.assertIsNone(m['edition_to'])
        self.assertEqual(m['edition_from'][0:2], ('ok', '2020-01-01'))
        m = report.map_record(SB + '/e.meta.json', {'version': 'from 1 January 2020 to 31 December 9999'})
        self.assertIsNone(m['edition_to'])
        self.assertEqual(report.next_day('2026-12-31'), '2027-01-01')

    def test_a_proof_by_archive_copy_is_a_proof(self):
        rec = {'text_deposited': True, 'proof': {'inputs': [{'archive': {'url': 'https://archive.example.org/x', 'archived_at': '2026-12-01'}}]}}
        self.assertEqual(report.map_record(SB + '/p.meta.json', rec)['proof'][0], 'ok')
        rec['proof']['inputs'][0]['archive'] = {'archived_at': '2026-12-01'}
        self.assertEqual(report.map_record(SB + '/p.meta.json', rec)['proof'][0], 'gap')

    def test_in_force_as_at_is_an_as_of_date(self):
        m = report.map_record(SB + '/a.meta.json', {'in_force_as_at': '2025-03-01'})
        self.assertEqual(m['edition_asof'][0:2], ('ok', '2025-03-01'))

    def test_an_uppercase_or_prefixed_hash_is_a_hash(self):
        h = 'ab' * 32
        for v in (h, h.upper(), 'sha256:' + h):
            with self.subTest(v[:12]):
                self.assertTrue(report.is_hash(v))
        for v in (h[:-1], h + 'a', 'sha1:' + h):
            with self.subTest(v[:12]):
                self.assertFalse(report.is_hash(v))

    def test_records_that_name_changes_not_in_their_text_are_counted(self):
        for rec, want in (({'outstanding_effects': 2}, True), ({'outstanding_effects': 0}, False), ({'amendments_in_cellar_after_consolidation_date': ['x']}, True),
                          ({'edition': {'known_changes_not_in_text': True}}, True), ({}, False)):
            with self.subTest(str(rec)):
                self.assertEqual(report.map_record(SB + '/k.meta.json', rec)['known_changes_not_in_text'], want)
        t = Tree()
        self.addCleanup(t.close)
        t.put('subjects/xx/act-1/a.meta.json', '{"outstanding_effects": 2}')
        t.put('subjects/xx/act-1/b.meta.json', '{}')
        summary = report.summarise(report.collect(t.root), 'c')[0]
        self.assertEqual(summary['extras']['records_with_known_changes_not_in_text'], 1)


class NewShape(unittest.TestCase):
    """The report reads the names of the proposed record as well as today's keys, so the two examples map as they should."""

    def example(self, name):
        with open(os.path.join(HERE, 'examples', name), encoding='utf-8') as fh:
            return json.load(fh)

    def test_the_full_example_maps_to_ok_everywhere(self):
        m = report.map_record(SB + '/ex.meta.json', self.example('example-full.json'))
        self.assertTrue(m['deposited'])
        for f in ('name', 'edition_from', 'edition_asof', 'read_on', 'words', 'proof', 'converter'):
            self.assertEqual(m[f][0], 'ok', f)
        self.assertEqual(m['edition_words'][0], 'words')
        self.assertEqual((m['edition_state'], m['register'], m['converter_hash']), ('date', 'register.example.org', True))
        self.assertEqual(m['later_check'][0], 'gap')                    # checked_on is the read day

    def test_the_example_with_reasons_maps_to_reasons_and_not_to_gaps(self):
        m = report.map_record(SB + '/ex.meta.json', self.example('example-with-reasons.json'))
        self.assertFalse(m['deposited'])
        self.assertEqual([m[f][0] for f in ('edition_from', 'edition_asof', 'edition_words')], ['reason', 'reason', 'words'])
        self.assertEqual((m['read_on'][0], m['name'][0]), ('index', 'words'))
        self.assertEqual([m[f][0] for f in ('words', 'proof', 'converter')], ['na'] * 3)

    def test_a_later_checked_on_counts_as_a_later_check(self):
        r = self.example('example-full.json')
        r['checked_on'] = '2026-12-20'
        self.assertEqual(report.map_record(SB + '/ex.meta.json', r)['later_check'][0:2], ('ok', '2026-12-20'))

    def test_reasons_inside_edition_explain_their_own_date(self):
        r = {'edition': {'from_absent_reason': 'the register gives none', 'current_to': '2026-12-01'}}
        m = report.map_record(SB + '/ex.meta.json', r)
        self.assertEqual((m['edition_from'][0], m['edition_asof'][0:2], m['edition_words'][0]), ('reason', ('ok', '2026-12-01'), 'gap'))


class Reading(unittest.TestCase):
    def setUp(self):
        self.t = Tree()
        self.addCleanup(self.t.close)

    def test_a_text_file_of_the_same_stem_counts_as_deposited_when_the_record_is_silent(self):
        self.t.put(SB + '/with.meta.json', json.dumps({'source_id': 'with-text'}))
        self.t.put(SB + '/with.txt', 'text')
        self.t.put(SB + '/without.meta.json', json.dumps({'source_id': 'without-text'}))
        self.t.put(SB + '/other.txt', 'a text with another stem')
        data = report.collect(self.t.root)
        by = {m['path'].rsplit('/', 1)[1]: m for m in data['mapped']}
        self.assertTrue(by['with.meta.json']['deposited'])
        self.assertFalse(by['without.meta.json']['deposited'])

    def test_a_record_that_says_no_text_is_deposited_is_not_overruled_by_a_file(self):
        self.t.put(SB + '/no.meta.json', json.dumps({'source_id': 'no-text', 'text_deposited': False}))
        self.t.put(SB + '/no.txt', 'text')
        self.assertFalse(report.collect(self.t.root)['mapped'][0]['deposited'])

    def test_a_malformed_file_is_counted_and_listed_and_the_rest_is_still_read(self):
        self.t.put(SB + '/broken.meta.json', fixture_name='broken.meta.json')
        self.t.put(SB + '/list.meta.json', fixture_name='not-an-object.meta.json')
        self.t.put(SB + '/binary.meta.json', '')
        with open(os.path.join(self.t.root, SB, 'binary.meta.json'), 'wb') as fh:
            fh.write(b'\xff\xfe\x00garbage')
        self.t.put(SB + '/good.meta.json', fixture_name='full.meta.json')
        data = report.collect(self.t.root)
        self.assertEqual(len(data['meta']), 4)
        self.assertEqual(len(data['mapped']), 1)
        self.assertEqual(sorted(p for p, _ in data['failed']), [SB + '/binary.meta.json', SB + '/broken.meta.json', SB + '/list.meta.json'])
        reasons = dict(data['failed'])
        self.assertIn('not valid JSON', reasons[SB + '/broken.meta.json'])
        self.assertEqual(reasons[SB + '/list.meta.json'], 'not a JSON object')

    def test_a_record_the_mapping_cannot_read_is_counted_and_not_fatal(self):
        self.t.put(SB + '/odd.meta.json', json.dumps({'covers': 5, 'version': 3, 'in_force': ['a', 'b']}))
        self.t.put(SB + '/b.source-bundle.json', json.dumps({'documents': 'not a list'}))
        self.t.put('subjects/xx/act-2/registers/source-bundle.json', json.dumps({'documents': ['not an object', {'id': 'ok'}]}))
        data = report.collect(self.t.root)                      # must not raise
        self.assertGreaterEqual(len(data['mapped']), 2)
        self.assertTrue(any('could not be mapped' in why for _, why in data['failed']))

    def test_a_bundle_with_no_documents_is_listed_and_a_bundle_failing_the_same_way_for_each_document_is_one_file(self):
        self.t.put('subjects/xx/act-1/registers/source-bundle.json', json.dumps({'kind': 'source-bundle'}))
        self.t.put('subjects/xx/act-2/registers/source-bundle.json', json.dumps({'documents': ['a', 'b', 'c']}))
        data = report.collect(self.t.root)
        self.assertEqual(len(data['failed']), 2)
        why = dict(data['failed'])
        self.assertEqual(why['subjects/xx/act-1/registers/source-bundle.json'], 'no documents[] entries')
        self.assertIn('(for 3 documents)', why['subjects/xx/act-2/registers/source-bundle.json'])
        _, out = run_main(['--root', self.t.root])
        self.assertIn('2 files could not be read as records', out)

    def test_a_test_run_does_not_write_into_the_real_step_summary(self):
        f = os.path.join(self.t.root, 'outer-summary.md')
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write('outer\n')
        saved = os.environ.get('GITHUB_STEP_SUMMARY')
        os.environ['GITHUB_STEP_SUMMARY'] = f
        try:
            run_main(['--root', self.t.root])
            with open(f, encoding='utf-8') as fh:
                self.assertEqual(fh.read(), 'outer\n')
        finally:
            if saved is None:
                os.environ.pop('GITHUB_STEP_SUMMARY', None)
            else:
                os.environ['GITHUB_STEP_SUMMARY'] = saved

    def test_an_empty_folder_gives_an_empty_table_and_not_a_crash(self):
        data = report.collect(self.t.root)
        self.assertEqual((data['mapped'], data['failed'], data['meta'], data['manifests']), ([], [], [], []))
        code, out = run_main(['--root', self.t.root])
        self.assertEqual(code, 0)
        self.assertIn('| **all registers** | 0 | 0 |', out)
        self.assertIn('0 records', out)

    def test_a_tree_with_only_a_subjects_folder_and_no_records_is_also_empty(self):
        os.makedirs(os.path.join(self.t.root, 'subjects', 'xx', 'act-1'))
        code, out = run_main(['--root', self.t.root])
        self.assertEqual(code, 0)
        self.assertIn('0 records', out)

    def test_records_are_found_in_a_bundle_file_and_other_manifests_are_listed_not_mapped(self):
        self.t.put('subjects/xx/act-1/registers/source-bundle.json', fixture_name='bundle.source-bundle.json')
        self.t.put('subjects/xx/act-1/source/part1.versions.json', '{}')
        self.t.put('subjects/xx/fetch-manifest.json', '{}')
        data = report.collect(self.t.root)
        self.assertEqual(len(data['mapped']), 2)
        self.assertEqual(data['manifests'], ['subjects/xx/act-1/source/part1.versions.json', 'subjects/xx/fetch-manifest.json'])

    def test_the_documents_own_folder_is_not_read(self):
        self.t.put('docs/source-record/fixtures/x.meta.json', '{"law_id": "EX"}')
        self.t.put(SB + '/real.meta.json', '{"law_id": "EX-REAL"}')
        self.assertEqual([m['path'] for m in report.collect(self.t.root)['mapped']], [SB + '/real.meta.json'])

    def test_a_subject_with_an_l4_file_is_encoded_and_the_quoting_and_ref_counts_follow(self):
        self.t.put(SB + '/a.meta.json', '{"law_id": "A"}')
        self.t.put('subjects/yy/act-2/registers/source-bundle/b.meta.json', '{"law_id": "B"}')
        self.t.put('subjects/xx/act-1/encodings/e1/rules.l4',
                   '-- src:3 | text\n@ref act s 1 (src:act1:3-4)\n@ref act s 2 (src:7)\n')
        self.t.put('subjects/xx/act-1/encodings/e2/rules.l4', '-- no quotes here\n')
        data = report.collect(self.t.root)
        enc = {m['path']: m['encoded'] for m in data['mapped']}
        self.assertEqual(enc, {SB + '/a.meta.json': True, 'subjects/yy/act-2/registers/source-bundle/b.meta.json': False})
        self.assertEqual((data['encodings_with_l4'], data['encodings_quoting_a_deposited_file']), (2, 1))
        self.assertEqual((data['ref_noid'], data['ref_id']), (1, 1))

    def test_paths_are_listed_in_byte_order_of_the_path(self):
        for p in ('b/x.json', 'a/y.json', 'a-b/z.json', 'a.json'):
            self.t.put(p, '{}')
        self.assertEqual(report.list_files(self.t.root), ['a-b/z.json', 'a.json', 'a/y.json', 'b/x.json'])


class Tables(unittest.TestCase):
    """A register whose records give every column of Table 1 a different count, so that a swap of two columns shows."""

    URL = 'https://register.example.org/x'
    TEMPLATES = [   # (count, record)
        (1, {'applicable_from': '2024-01-01', 'retrieved_date': '2026-12-10'}),                    # a from-date
        (4, {'as_at': '2026-12-01', 'retrieved_date': '2026-12-10'}),                               # an as-of date of its own
        (2, {'as_at': '2026-12-10', 'retrieved_date': '2026-12-10'}),                               # as-of is only our read date
        (3, {'commenced': '2020-01-01', 'retrieved_date': '2026-12-10'}),                           # a date of another kind
        (12, {'in_force': 'In force as stated by the register', 'retrieved_date': '2026-12-10'}),   # words only
        (6, {'version_id': 'v12', 'text_deposited': True}),                                         # label only, deposited, no read date
        (7, {}),                                                                                    # nothing
        (8, {'covers_absent_reason': 'the register gives no dates'}),                               # a reason
        (9, {'retrieved_date': '2026-11-01', 'recheck_2026_12_01': 'checked again'}),               # a later check
        (10, {'indexed_date': '2026-11-01', 'text_deposited': True}),                               # indexed_date, text deposited
        (11, {'indexed_date': '2026-11-01'}),                                                       # a listing
    ]

    def setUp(self):
        self.t = Tree()
        self.addCleanup(self.t.close)

    def render(self):
        data = report.collect(self.t.root)
        summary, reg, tot, rows = report.summarise(data, 'c')
        return report.render(data, summary, reg, tot, rows, 'c', 0.0).split('\n')

    def test_table_1_row_has_each_count_in_its_own_column(self):
        n = 0
        for count, rec in self.TEMPLATES:
            for i in range(count):
                n += 1
                self.t.put(f'{SB}/r{n:03d}.meta.json', json.dumps(dict(rec, landing_url=self.URL)))
        rows = [l for l in self.render() if l.startswith('| register.example.org |')]
        # records, deposited, a date, from-date, read date only, other kind, words only, label only, none, reason,
        # fetched, indexed_date only with text, listing only, read gap, later check
        self.assertEqual(rows[0], '| register.example.org | 73 | 16 | 5 | 1 | 2 | 3 | 12 | 6 | 37 | 8 | 31 | 10 | 11 | 21 | 9 |')

    def test_table_3_row_counts_names_words_proof_and_converter(self):
        h = 'a' * 64
        recs = [{'law_id': 'EX-1', 'text_deposited': True, 'text_sha256': h, 'download_sha256': h, 'converter': 'x', 'converter_sha256': h},
                {'source_id': 'my-slug-one', 'text_deposited': True, 'text_sha256': h, 'download_sha256': h},
                {'source_id': 'my-slug-two', 'text_deposited': True, 'text_sha256': h},
                {'source_id': 'C2004A00467', 'text_deposited': True}, {'source_id': 'C2004A00468', 'text_deposited': True},
                {'source_id': 'C2004A00469', 'text_deposited': True}, {'source_id': 'C2004A00470', 'text_deposited': True},
                {'text_deposited': False}]
        for i, rec in enumerate(recs):
            self.t.put(f'{SB}/r{i}.meta.json', json.dumps(dict(rec, landing_url=self.URL) if i < 7 else rec))
        lines = self.render()
        # name: publisher id, register-style, slug, none; words hash, words gap; proof hash, proof gap; converter, converter gap; converter hash
        # (a register with fewer than 20 records has no row of its own, so this is the all-registers row; the one record
        # with no url and no id is the 'name: none')
        self.assertIn('| **all registers** | 1 | 4 | 2 | 1 | 3 | 4 | 2 | 5 | 1 | 6 | 1 |', lines)

    def test_table_2_counts_only_the_records_of_subjects_that_have_an_l4_file(self):
        self.t.put(SB + '/a.meta.json', json.dumps({'law_id': 'A', 'landing_url': self.URL}))
        self.t.put('subjects/yy/act-2/registers/source-bundle/b.meta.json', json.dumps({'law_id': 'B', 'landing_url': self.URL}))
        self.t.put('subjects/yy/act-2/registers/source-bundle/c.meta.json', json.dumps({'law_id': 'C', 'landing_url': self.URL}))
        self.t.put('subjects/xx/act-1/encodings/e/rules.l4', '-- no quotes\n')
        lines = self.render()
        self.assertTrue(any(l.startswith('| **all registers** | 3 |') for l in lines))
        self.assertTrue(any(l.startswith('| **all records of encoded subjects** | 1 |') for l in lines))
        self.assertTrue(any(l.startswith('| register.example.org | 1 |') for l in lines[lines.index('## Table 2: time, for the records of subjects that have an L4 encoding'):]))


class Command(unittest.TestCase):
    def setUp(self):
        self.t = Tree()
        self.addCleanup(self.t.close)
        self.t.put(SB + '/full.meta.json', fixture_name='full.meta.json')
        self.t.put(SB + '/broken.meta.json', fixture_name='broken.meta.json')
        self.t.put(SB + '/empty.meta.json', fixture_name='empty.meta.json')

    def test_exit_status_is_zero_whatever_the_data_contains_and_the_broken_file_is_named_in_the_output(self):
        code, out = run_main(['--root', self.t.root, '--commit', 'abc123'])
        self.assertEqual(code, 0)
        self.assertIn('Tree at commit abc123. 2 records: 3 `.meta.json` files', out)
        self.assertIn('1 files could not be read as records', out)
        self.assertIn('`' + SB + '/broken.meta.json`: not valid JSON', out)
        self.assertRegex(out, r'Took [0-9.]+ s\.')

    def test_out_writes_records_tsv_and_summary_json(self):
        out_dir = os.path.join(self.t.root, 'out-dir-not-a-record')
        code, _ = run_main(['--root', self.t.root, '--out', out_dir, '--commit', 'abc123'])
        self.assertEqual(code, 0)
        with open(os.path.join(out_dir, 'records.tsv'), newline='', encoding='utf-8') as fh:
            rows = fh.read().split('\r\n')
        self.assertEqual(rows[0].split('\t')[:4], ['path', 'kind', 'register', 'deposited'])
        self.assertEqual(len([r for r in rows[1:] if r]), 2)
        with open(os.path.join(out_dir, 'summary.json'), encoding='utf-8') as fh:
            summary = json.load(fh)
        self.assertEqual((summary['commit'], summary['records'], len(summary['parse_failures'])), ('abc123', 2, 1))

    def test_the_report_is_appended_to_the_step_summary_file_when_one_is_named(self):
        summary_file = os.path.join(self.t.root, 'step-summary.md')
        with open(summary_file, 'w', encoding='utf-8') as fh:
            fh.write('earlier text\n')
        _, out = run_main(['--root', self.t.root], env={'GITHUB_STEP_SUMMARY': summary_file})
        with open(summary_file, encoding='utf-8') as fh:
            written = fh.read()
        self.assertTrue(written.startswith('earlier text\n'))
        self.assertIn('# Source records: gaps by register', written)

    def test_a_root_that_is_not_a_folder_is_status_two(self):
        code, _ = run_main(['--root', os.path.join(self.t.root, 'nowhere')])
        self.assertEqual(code, 2)

    def test_running_twice_gives_the_same_files(self):
        a, b = os.path.join(self.t.root, 'o1'), os.path.join(self.t.root, 'o2')
        run_main(['--root', self.t.root, '--out', a, '--commit', 'c'])
        run_main(['--root', self.t.root, '--out', b, '--commit', 'c'])
        for name in ('records.tsv', 'summary.json'):
            with open(os.path.join(a, name), 'rb') as f1, open(os.path.join(b, name), 'rb') as f2:
                self.assertEqual(f1.read(), f2.read(), name)


# ----------------------------------------------------------------------------------------------
# A small checker for the keywords the schema uses
# ----------------------------------------------------------------------------------------------
ANNOTATIONS = {'$schema', '$id', '$comment', '$defs', 'title', 'description', 'examples', 'default'}


class UnsupportedKeyword(Exception):
    pass


def check_instance(value, schema, root, path='$'):
    """-> a list of problems (empty when the value fits).  Supports exactly the keywords below."""
    errs = []
    for key, arg in schema.items():
        if key in ANNOTATIONS:
            continue
        if key == '$ref':
            assert arg.startswith('#/$defs/'), arg
            errs += check_instance(value, root['$defs'][arg[len('#/$defs/'):]], root, path)
        elif key == 'type':
            types = arg if isinstance(arg, list) else [arg]
            ok = any(_is_type(value, t) for t in types)
            if not ok:
                errs.append(f'{path}: not of type {arg}')
        elif key == 'enum':
            if value not in arg:
                errs.append(f'{path}: {value!r} is not one of {arg}')
        elif key == 'const':
            if value != arg:
                errs.append(f'{path}: not {arg!r}')
        elif key == 'pattern':
            if isinstance(value, str) and not re.search(arg, value):
                errs.append(f'{path}: {value!r} does not match {arg}')
        elif key == 'format':
            if arg != 'date':
                raise UnsupportedKeyword(f'format {arg}')
            if isinstance(value, str):
                try:
                    datetime.date.fromisoformat(value)
                except ValueError:
                    errs.append(f'{path}: {value!r} is not a calendar date')
        elif key == 'minLength':
            if isinstance(value, str) and len(value) < arg:
                errs.append(f'{path}: shorter than {arg}')
        elif key == 'minItems':
            if isinstance(value, list) and len(value) < arg:
                errs.append(f'{path}: fewer than {arg} items')
        elif key == 'minimum':
            if _is_type(value, 'number') and value < arg:
                errs.append(f'{path}: below {arg}')
        elif key == 'required':
            if isinstance(value, dict):
                errs += [f'{path}: missing {k}' for k in arg if k not in value]
        elif key == 'properties':
            if isinstance(value, dict):
                for k, sub in arg.items():
                    if k in value:
                        errs += check_instance(value[k], sub, root, f'{path}.{k}')
        elif key == 'additionalProperties':
            if arg is not False:
                raise UnsupportedKeyword('additionalProperties other than false')
            if isinstance(value, dict):
                known = schema.get('properties', {})
                errs += [f'{path}: unexpected key {k}' for k in value if k not in known]
        elif key == 'items':
            if isinstance(value, list):
                for i, v in enumerate(value):
                    errs += check_instance(v, arg, root, f'{path}[{i}]')
        elif key == 'anyOf':
            if not any(not check_instance(value, s, root, path) for s in arg):
                errs.append(f'{path}: fits none of the alternatives')
        elif key == 'allOf':
            for s in arg:
                errs += check_instance(value, s, root, path)
        elif key == 'not':
            if not check_instance(value, arg, root, path):
                errs.append(f'{path}: fits a schema it must not fit')
        else:
            raise UnsupportedKeyword(key)
    return errs


SUPPORTED = {'$ref', 'type', 'enum', 'const', 'pattern', 'format', 'minLength', 'minItems', 'minimum', 'required', 'properties',
             'additionalProperties', 'items', 'anyOf', 'allOf', 'not'}


def walk_keywords(schema, used):
    """Collect every keyword used at any schema position (not the property names in a `properties` or `$defs` map)."""
    if not isinstance(schema, dict):
        return
    for key, arg in schema.items():
        used.add(key)
        if key in ('properties', '$defs'):
            for sub in arg.values():
                walk_keywords(sub, used)
        elif key in ('anyOf', 'allOf'):
            for sub in arg:
                walk_keywords(sub, used)
        elif key in ('items', 'not', 'additionalProperties'):
            walk_keywords(arg, used)


def _is_type(v, t):
    if t == 'null':
        return v is None
    if t == 'boolean':
        return isinstance(v, bool)
    if t == 'integer':
        return isinstance(v, int) and not isinstance(v, bool)
    if t == 'number':
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    if t == 'string':
        return isinstance(v, str)
    if t == 'object':
        return isinstance(v, dict)
    if t == 'array':
        return isinstance(v, list)
    raise UnsupportedKeyword('type ' + t)


class Schema(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, 'source-record.schema.json'), encoding='utf-8') as fh:
            cls.schema = json.load(fh)

    def errors(self, record):
        return check_instance(record, self.schema, self.schema)

    def example(self, name):
        with open(os.path.join(HERE, 'examples', name), encoding='utf-8') as fh:
            return json.load(fh)

    def test_the_schema_declares_draft_2020_12(self):
        self.assertEqual(self.schema['$schema'], 'https://json-schema.org/draft/2020-12/schema')

    def test_the_full_example_fits(self):
        self.assertEqual(self.errors(self.example('example-full.json')), [])

    def test_the_example_with_reasons_fits(self):
        self.assertEqual(self.errors(self.example('example-with-reasons.json')), [])

    def test_the_checker_supports_every_keyword_anywhere_in_the_schema(self):
        # The examples reach only some parts of the schema, so walk all of it.
        used = set()
        walk_keywords(self.schema, used)
        self.assertEqual(sorted(used - SUPPORTED - ANNOTATIONS), [])

    def test_a_missing_field_with_no_reason_is_refused(self):
        for field in ('edition', 'words', 'proof'):
            with self.subTest(field):
                r = self.example('example-full.json')
                del r[field]
                self.assertTrue(self.errors(r), field)

    def test_a_missing_field_with_a_reason_is_allowed(self):
        for field in ('edition', 'words', 'proof'):
            with self.subTest(field):
                r = self.example('example-full.json')
                del r[field]
                r[field + '_absent_reason'] = 'a reason'
                self.assertEqual(self.errors(r), [])

    def test_a_field_and_its_reason_together_are_refused(self):
        r = self.example('example-full.json')
        r['words_absent_reason'] = 'but the words are here'
        self.assertTrue(self.errors(r))

    def test_an_empty_reason_is_refused(self):
        r = self.example('example-with-reasons.json')
        r['words_absent_reason'] = ''
        self.assertTrue(self.errors(r))

    def test_a_deposited_text_always_has_a_read_date_and_only_a_listing_may_do_without(self):
        r = self.example('example-full.json')
        del r['read_on']
        self.assertTrue(self.errors(r))
        r['listing_read_on'] = '2026-12-10'                    # a listing date does not stand in for a deposited text's
        self.assertTrue(self.errors(r))
        r = self.example('example-full.json')
        del r['read_on']
        r['read_on_absent_reason'] = 'a reason'
        self.assertTrue(self.errors(r))
        listing = self.example('example-with-reasons.json')
        self.assertEqual(self.errors(listing), [])
        del listing['listing_read_on']
        self.assertTrue(self.errors(listing))
        listing['read_on_absent_reason'] = 'the listing carries no date'
        self.assertEqual(self.errors(listing), [])

    def test_a_missing_converter_needs_its_own_reason(self):
        r = self.example('example-full.json')
        del r['proof']['converter']
        self.assertTrue(self.errors(r))
        r['proof']['converter_absent_reason'] = 'the download is the text'
        self.assertEqual(self.errors(r), [])
        r['proof']['converter'] = {'name': 'x', 'version': '1'}
        self.assertTrue(self.errors(r))                          # a converter and a reason for none together

    def test_a_date_must_be_a_calendar_date_in_iso_form(self):
        for bad in ('2026-02-30', '10 December 2026', '2026-12-1', ''):
            with self.subTest(bad):
                r = self.example('example-full.json')
                r['read_on'] = bad
                self.assertTrue(self.errors(r))

    def test_inside_edition_each_date_needs_a_value_or_a_reason(self):
        r = self.example('example-full.json')
        del r['edition']['from']
        self.assertTrue(self.errors(r))
        r['edition']['from_absent_reason'] = 'the register publishes no edition dates'
        self.assertEqual(self.errors(r), [])

    def test_to_may_be_null_and_may_not_be_a_bad_date(self):
        r = self.example('example-full.json')
        self.assertIsNone(r['edition']['to'])
        r['edition']['to'] = '2027-01-01'
        self.assertEqual(self.errors(r), [])
        r['edition']['to'] = '01/01/2027'
        self.assertTrue(self.errors(r))

    def test_a_name_needs_an_id_with_its_scheme_or_a_reason(self):
        r = self.example('example-full.json')
        del r['name']['id_scheme']
        self.assertTrue(self.errors(r))
        del r['name']['id']
        self.assertTrue(self.errors(r))
        r['name']['id_absent_reason'] = 'the register gives no identifier'
        self.assertEqual(self.errors(r), [])

    def test_an_unknown_scheme_is_refused(self):
        r = self.example('example-full.json')
        r['name']['id_scheme'] = 'made-up'
        self.assertTrue(self.errors(r))

    def test_a_misspelt_key_inside_a_defined_object_is_refused(self):
        r = self.example('example-full.json')
        r['edition']['curent_to'] = '2026-12-01'
        self.assertTrue(self.errors(r))

    def test_a_hash_must_be_64_lowercase_hex_digits(self):
        for bad in ('abc', 'G' * 64, '0123456789ABCDEF' * 4):
            with self.subTest(bad[:8]):
                r = self.example('example-full.json')
                r['words']['sha256'] = bad
                self.assertTrue(self.errors(r))

    def test_a_download_needs_a_hash_or_an_archive_copy(self):
        r = self.example('example-full.json')
        inp = r['proof']['inputs'][0]
        del inp['download_sha256']
        self.assertTrue(self.errors(r))
        inp['archive'] = {'url': 'https://archive.example.org/web/1', 'archived_at': '2026-12-10T10:00:00Z'}
        self.assertEqual(self.errors(r), [])

    def test_a_text_assembled_from_several_downloads_lists_each_with_its_own_edition(self):
        r = self.example('example-full.json')
        second = dict(r['proof']['inputs'][0], edition='2025-02-18')
        r['proof']['inputs'].append(second)
        self.assertEqual(self.errors(r), [])
        del second['edition']
        self.assertTrue(self.errors(r))


if __name__ == '__main__':
    result = unittest.main(exit=False, verbosity=1).result
    print(f'{result.testsRun} tests, {len(result.failures)} failures, {len(result.errors)} errors')
    raise SystemExit(0 if result.wasSuccessful() else 1)
