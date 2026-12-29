#!/usr/bin/env python3
"""Tests of checked_as_at.py.   python3 -I docs/source-record/test_checked_as_at.py"""
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import checked_as_at as C    # noqa: E402


def tree(records):
    d = tempfile.TemporaryDirectory()
    for name, data in records.items():
        with open(os.path.join(d.name, name), 'w', encoding='utf-8') as fh:
            json.dump(data, fh)
    return d


class Reach(unittest.TestCase):
    def facts(self, record):
        d = tree({'a.meta.json': record})
        self.addCleanup(d.cleanup)
        return C.facts_of(C.Records(d.name).get('a.meta.json'))

    def test_checked_on_is_read_on_without_a_later_check(self):
        f = self.facts({'retrieved_date': '2026-07-01'})
        self.assertEqual((f['checked_on'], f['current_to']), ('2026-07-01', None))

    def test_a_later_check_moves_checked_on(self):
        self.assertEqual(self.facts({'retrieved_date': '2026-07-01', 'check_2026_09_02': 'same'})['checked_on'], '2026-09-02')

    def test_an_indexed_date_is_not_a_read_date(self):
        self.assertIsNone(self.facts({'indexed_date': '2026-07-01'})['checked_on'])

    def test_a_version_date_or_commencement_is_not_current_to(self):
        self.assertIsNone(self.facts({'retrieved_date': '2026-07-01', 'version': '2008-10-01', 'version_kind': 'point in time'})['current_to'])
        self.assertIsNone(self.facts({'retrieved_date': '2026-07-01', 'in_force': 'yes; published 12 July 2024'})['current_to'])
        self.assertEqual(self.facts({'retrieved_date': '2026-07-01', 'as_at': '2026-05-01',
                                     'version_kind': 'release point'})['current_to'], '2026-05-01')
        for kind in ('reprint; the as-at date is read from the document cover', 'reprint REPI005', None):
            self.assertIsNone(self.facts({'retrieved_date': '2026-07-01', 'as_at': '2023-04-21', 'version_kind': kind})['current_to'])
        self.assertEqual(self.facts({'retrieved_date': '2026-07-01', 'as_at': '2026-07-01'})['current_to'], '2026-07-01')

    def test_reach_is_the_earliest_of_the_three(self):
        f = {'checked_on': '2026-09-02', 'current_to': '2026-06-30'}
        self.assertEqual(C.reach(f, '2026-07-05'), '2026-06-30')
        self.assertEqual(C.reach(dict(f, current_to=None), '2026-07-05'), '2026-07-05')
        self.assertEqual(C.reach(dict(f, current_to=None), '2026-10-05'), '2026-09-02')

    def test_no_comparison_or_no_check_is_no_reach(self):
        self.assertIsNone(C.reach({'checked_on': '2026-09-02', 'current_to': None}, None))
        self.assertIsNone(C.reach({'checked_on': None, 'current_to': '2026-01-01'}, '2026-09-02'))


class CheckedAsAt(unittest.TestCase):
    def setUp(self):
        d = tree({'a.meta.json': {'retrieved_date': '2026-07-01'}, 'b.meta.json': {'retrieved_date': '2026-08-01'},
                  'c.meta.json': {}})
        self.addCleanup(d.cleanup)
        self.records = C.Records(d.name)

    def ask(self, *pairs):
        return C.checked_as_at([{'record': r, **({'matches_text_read_on': c} if c else {})} for r, c in pairs], self.records, '2026-09-01')

    def test_earliest_reach_among_sources(self):
        self.assertEqual(self.ask(('a.meta.json', '2026-07-01'), ('b.meta.json', '2026-08-01')),
                         {'date': '2026-07-01', 'earliest': 'a.meta.json', 'sources': 2})

    def test_one_source_without_reach_makes_d_unknown_and_names_it(self):
        self.assertEqual(self.ask(('a.meta.json', '2026-07-01'), ('c.meta.json', '2026-07-01')),
                         {'unknown_for': ['c.meta.json'], 'sources': 2})
        self.assertEqual(self.ask(('a.meta.json', None))['unknown_for'], ['a.meta.json'])
        self.assertEqual(self.ask(('gone.meta.json', '2026-07-01'))['unknown_for'], ['gone.meta.json'])

    def test_a_date_that_looks_like_an_edition_is_not_given(self):
        for current_to, first, more in (('2024-12-31', '2025-01-02', {}), ('2026-07-01', '2026-09-01', {}),
                                        ('2026-08-01', '2026-08-02', {'version_date': '2026-08-01'}),
                                        ('2026-08-01', None, {})):
            d = tree({'e.meta.json': dict({'retrieved_date': '2026-09-02', 'current_to': current_to}, **more)})
            self.addCleanup(d.cleanup)
            records = C.Records(d.name)
            got = C.checked_as_at([{'record': 'e.meta.json', 'matches_text_read_on': '2026-09-02'}], records, first)
            self.assertEqual(got, {'unknown_for': ['e.meta.json'], 'looks_like_edition': current_to, 'sources': 1})
            self.assertEqual(C.form_of(got, ['e.meta.json'], records, '2026-09-03')[0], 3)

    def test_a_day_of_reading_is_never_an_edition(self):
        self.assertEqual(self.ask(('a.meta.json', '2026-07-01'))['date'], '2026-07-01')

    def test_no_sources(self):
        self.assertIsNone(C.checked_as_at([], self.records, '2026-09-01'))


class Form(unittest.TestCase):
    def setUp(self):
        d = tree({'a.meta.json': {'retrieved_date': '2026-07-01', 'text_deposited': True},
                  'b.meta.json': {'retrieved_date': '2026-08-01', 'text_deposited': True},
                  'listed.meta.json': {'indexed_date': '2026-01-01'},
                  'undated.meta.json': {'text_deposited': True}})
        self.addCleanup(d.cleanup)
        self.records = C.Records(d.name)

    def form(self, refs, l4_day, result=None):
        return C.form_of(result, refs, self.records, l4_day)

    def test_compared_is_form_1(self):
        result = {'date': '2026-07-01', 'earliest': 'a.meta.json', 'sources': 1}
        self.assertEqual(self.form(['a.meta.json'], None, result), (1, '2026-07-01', 'a.meta.json', False))

    def test_form_2_takes_the_earliest_reading_no_later_than_the_l4(self):
        self.assertEqual(self.form(['b.meta.json', 'a.meta.json', 'listed.meta.json'], '2026-07-01'), (2, '2026-07-01', 'a.meta.json', True))
        self.assertEqual(self.form(['a.meta.json'], '2026-06-30')[0], 3)
        self.assertEqual(self.form(['a.meta.json'], None)[0], 3)

    def test_one_day_is_not_earliest_and_a_siblings_folder_is_not_counted(self):
        self.assertEqual(self.form(['a.meta.json'], '2026-07-01'), (2, '2026-07-01', 'a.meta.json', False))
        refs = ['s/encodings/other/x.meta.json', 's/encodings/one/y.meta.json', 's/registers/z.meta.json']
        self.assertEqual(C.counted_for_form_2(refs, 's/encodings/one'), refs[1:])

    def test_an_unknown_reading_is_form_3(self):
        for refs in ([], ['listed.meta.json'], ['a.meta.json', 'undated.meta.json'], ['gone.meta.json']):
            self.assertEqual(self.form(refs, '2026-09-01'), (3, None, None, False), refs)


class Reply(unittest.TestCase):
    def test_form_1_and_its_age(self):
        self.assertEqual(C.reply_sentence(1, '2026-07-23', '2026-08-22'), 'Text checked as at 23 July 2026.')
        self.assertEqual(C.reply_sentence(1, '2026-07-23', '2026-08-23'), 'Text checked as at 23 July 2026, 31 days ago.')
        self.assertEqual(C.reply_sentence(1, '2026-07-23', None), 'Text checked as at 23 July 2026.')

    def test_form_2_and_its_age(self):
        self.assertEqual(C.reply_sentence(2, '2026-07-23', '2026-08-22'), 'Source text retrieved on 23 July 2026.')
        self.assertEqual(C.reply_sentence(2, '2026-07-23', '2026-08-23'), 'Source text retrieved on 23 July 2026, 31 days ago.')
        self.assertEqual(C.reply_sentence(2, '2026-07-23', None, earliest=True), 'Earliest source text retrieved on 23 July 2026.')
        self.assertEqual(C.reply_sentence(2, '2023-04-21', '2026-12-30', earliest=True),
                         'Earliest source text retrieved on 21 April 2023, 1,349 days ago.')

    def test_form_3_has_no_age(self):
        self.assertEqual(C.reply_sentence(3, None, '2030-01-01'), 'We have not established when this text was checked.')

    def test_the_other_sentences_follow_any_form(self):
        for form, day in ((1, '2026-07-23'), (2, '2026-07-23'), (3, None)):
            first = C.reply_sentence(form, day, '2026-07-24')
            self.assertEqual(C.reply_sentence(form, day, '2026-07-24', from_not_established=True),
                             first + ' We have not established from what date it applied.')
            self.assertEqual(C.reply_sentence(form, day, '2026-07-24', no_text_for='2020-01-02'),
                             first + ' We hold no text for 2 January 2020.')
            self.assertEqual(C.reply_sentence(form, day, '2026-07-24', no_text_for='2020-01-02', instrument='S 1/2019'),
                             first + " We hold no text for 2 January 2020. This answer follows the encoding's dated rule, "
                             'citing S 1/2019; that text was not checked here.')


if __name__ == '__main__':
    unittest.main()
