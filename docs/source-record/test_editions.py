#!/usr/bin/env python3
"""Tests of editions.py and of the checks of `edition_list` (README.md, section 12).  Standard library only."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
sys.dont_write_bytecode = True
import check_records as K       # noqa: E402
import editions as E            # noqa: E402

EXAMPLE = os.path.join(HERE, 'examples', 'example-edition-list.json')


def example():
    with open(EXAMPLE, encoding='utf-8') as fh:
        return json.load(fh)


def written(folder, record, name='ex.meta.json'):
    path = os.path.join(folder, name)
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(record, fh)
    return path


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = E.main(list(argv))
    return code, out.getvalue(), err.getvalue()


class Rule(unittest.TestCase):
    def answer(self, day):
        a = E.edition_on(example()['edition_list'], day)
        entry = a['edition'] or a['listed_then']
        return (a['answer'], entry and entry['from'], a['why_none'])

    def test_each_kind_of_day(self):
        cases = {
            '2023-12-31': (E.NO_EDITION, None, E.BEFORE_FIRST),
            '2024-01-01': (E.EDITION, '2024-01-01', None),      # from is the first day
            '2024-12-31': (E.EDITION, '2024-01-01', None),
            '2025-01-01': (E.NO_EDITION, None, E.AFTER_END),    # to is not included
            '2025-02-28': (E.NO_EDITION, None, E.AFTER_END),
            '2025-03-01': (E.EDITION, '2025-03-01', None),
            '2026-06-30': (E.EDITION, '2025-03-01', None),      # no `to`: until the next one begins
            '2026-12-10': (E.EDITION, '2026-07-01', None),      # the day the list was read is known
            '2026-12-11': (E.NOT_KNOWN, '2026-07-01', None),
            '2027-04-01': (E.NOT_KNOWN, '2027-04-01', None),
        }
        for day, want in cases.items():
            with self.subTest(day):
                self.assertEqual(self.answer(day), want)

    def test_a_day_after_the_list_was_read_has_no_edition_as_its_answer(self):
        a = E.edition_on(example()['edition_list'], '2026-12-11')
        self.assertIsNone(a['edition'])
        self.assertEqual(a['listed_then']['from'], '2026-07-01')

    def test_an_end_on_the_last_entry(self):
        listed = example()['edition_list']
        listed['editions'][-1]['to'] = '2027-05-01'
        a = E.edition_on(listed, '2027-05-01')
        self.assertEqual((a['answer'], a['edition'], a['listed_then']), (E.NOT_KNOWN, None, None))
        listed['read_on'] = '2027-05-01'
        a = E.edition_on(listed, '2027-05-01')
        self.assertEqual((a['answer'], a['why_none']), (E.NO_EDITION, E.AFTER_END))

    def test_a_day_not_written_as_a_date_is_refused(self):
        for bad in ('2026-1-1', '20260101', '2026-02-30', '2026-01-01\n', ''):
            with self.subTest(bad):
                with self.assertRaises(ValueError):
                    E.edition_on(example()['edition_list'], bad)


class Checks(unittest.TestCase):
    def problems(self, change):
        r = example()
        change(r)
        return E.list_problems(r)

    def test_the_example_is_right_in_both_checks(self):
        self.assertEqual(E.list_problems(example()), [])
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(K.problems(written(d, example()), True), [])
            self.assertEqual(K.problems(written(d, example()), False), [])

    def test_a_record_with_no_list_has_nothing_to_fix(self):
        self.assertEqual(self.problems(lambda r: r.pop('edition_list')), [])

    def test_each_fault(self):
        def entries(r):
            return r['edition_list']['editions']
        cases = {
            'out of order': lambda r: entries(r).reverse(),
            'a second edition from': lambda r: entries(r)[1].update({'from': '2024-01-01'}) or entries(r)[0].pop('to'),
            'address is listed twice': lambda r: entries(r)[1].update(url=entries(r)[0]['url']),
            'to is not after from': lambda r: entries(r)[0].update(to='2024-01-01'),
            'before the edition before it ends': lambda r: entries(r)[0].update(to='2025-03-02'),
            'missing read_on': lambda r: r['edition_list'].pop('read_on'),
            'missing url': lambda r: entries(r)[2].pop('url'),
            'is not in the list': lambda r: r['edition'].update({'from': '2026-07-02'}),
            'no edition.from': lambda r: r.pop('edition') and r.update(edition_absent_reason='none published'),
            'not a calendar date': lambda r: entries(r)[0].update({'from': '2024-02-30'}),
            'fewer than 1 items': lambda r: r['edition_list'].update(editions=[]),
            'unexpected key': lambda r: r['edition_list'].update(read='2026-12-10'),
            'not of type': lambda r: r.update(edition_list=[]),
            'has not come yet': lambda r: r['edition_list'].update(read_on='9000-01-01'),
        }
        for words, change in cases.items():
            with self.subTest(words):
                self.assertIn(words, ' / '.join(self.problems(change)))

    def test_an_end_the_record_gives_its_own_edition_is_the_end_in_the_list(self):
        def ended(to, entry_to=None):
            def change(r):
                r['edition']['to'] = to
                if entry_to:
                    r['edition_list']['editions'][2]['to'] = entry_to
            return ' / '.join(self.problems(change))
        self.assertIn('ends on 2026-10-01 by edition.to, and on 2027-04-01 in the list', ended('2026-10-01'))
        self.assertEqual(ended('2026-10-01', '2026-10-01'), '')
        self.assertEqual(ended('2027-04-01'), '')              # where the next one begins

        def last(r):
            r['edition']['to'] = '2026-10-01'
            r['edition_list']['editions'].pop()
        self.assertIn('has no end in the list', ' / '.join(self.problems(last)))

    def test_an_edition_the_record_shows_as_current_is_the_one_in_the_list_that_day(self):
        def older(r):
            r['edition']['from'] = '2025-03-01'
        self.assertIn('shows its edition as current on 2026-12-10', ' / '.join(self.problems(older)))

        def ended(r):
            r['edition_list']['editions'][2]['to'] = '2026-10-01'
        self.assertIn('shows its edition as current on 2026-12-10', ' / '.join(self.problems(ended)))

        def list_read_later(r):                                # the register may have added an edition in between
            older(r)
            r['edition_list']['read_on'] = '2026-12-11'
        self.assertEqual(self.problems(list_read_later), [])

        def not_begun(r):                                      # the record of an edition still to begin
            r['edition']['from'] = '2027-04-01'
        self.assertEqual(self.problems(not_begun), [])

    def test_a_law_that_ends_has_an_end_in_the_list(self):
        def ends(on, to):
            def change(r):
                r['edition'].update(to=to, law_ends={'kind': 'repealed', 'words': 'Repealed.'})
                if on:
                    r['edition']['law_ends']['on'] = on
                r['edition_list']['editions'].pop()
                if to:
                    r['edition_list']['editions'][-1]['to'] = to
            return ' / '.join(self.problems(change))
        self.assertIn('the last edition has no to', ends('2026-12-31', None))
        self.assertIn('the last edition has no to', ends(None, None))
        self.assertEqual(ends('2026-09-30', '2026-10-01'), '')  # `on` is the last day, `to` the day after it
        self.assertEqual(ends(None, '2026-10-01'), '')
        self.assertIn('goes on after 2026-09-30', ends('2026-09-30', '2026-10-02'))

    def test_a_day_in_the_record_that_is_not_a_day_is_a_fault_and_not_a_crash(self):
        for change in (lambda r: r['edition'].update(to='October'), lambda r: r.update(read_on=5),
                       lambda r: r['edition'].update(to='2027-04-01', law_ends={'on': '2026-02-30'})
                       or r['edition_list']['editions'][-1].update(to='2027-05-01')):
            found = self.problems(change)
            self.assertTrue(found and all('not a calendar date' in p or 'not of type' in p or 'does not match' in p for p in found), found)

    def test_check_records_checks_a_list_in_a_stored_record_found_by_looking(self):
        stored = {'edition': {'from': '2026-07-01'}, 'edition_list': example()['edition_list']}
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(K.problems(written(d, stored), True), [])
            stored['edition_list']['editions'].reverse()
            self.assertIn('out of order', ' / '.join(K.problems(written(d, stored), True)))

    def test_check_records_says_a_fault_of_shape_once(self):
        r = example()
        del r['edition_list']['read_on']
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(K.problems(written(d, r), True), ['$.edition_list: missing read_on'])


class Command(unittest.TestCase):
    def test_exit_status_and_words(self):
        for day, code, words in (('2026-08-01', 0, 'the edition from 2026-07-01'),
                                 ('2025-02-01', 4, 'no edition covers that day'),
                                 ('2027-01-01', 3, 'not known, because the list was read on 2026-12-10'),
                                 ('2027-04-02', 3, 'had not begun on 2026-12-10')):
            with self.subTest(day):
                got, out, _ = run(EXAMPLE, day)
                self.assertEqual(got, code)
                self.assertIn(words, out)

    def test_no_answer_is_status_two(self):
        with tempfile.TemporaryDirectory() as d:
            none, wrong = example(), example()
            del none['edition_list']
            wrong['edition_list']['editions'].reverse()
            for argv in ((written(d, none, 'a.json'), '2026-08-01'), (written(d, wrong, 'b.json'), '2026-08-01'),
                         (os.path.join(d, 'absent.json'), '2026-08-01'), (EXAMPLE, '1 August 2026')):
                with self.subTest(argv=argv):
                    got, out, err = run(*argv)
                    self.assertEqual((got, out), (2, ''))
                    self.assertTrue(err)


if __name__ == '__main__':
    unittest.main()
