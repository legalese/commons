#!/usr/bin/env python3
"""Tests of dated_arms.py (README.md, section 13), on a small tree made for them.  Standard library only."""
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
sys.dont_write_bytecode = True
import dated_arms as D          # noqa: E402

RULES = '''IMPORT daydate
-- RULES EFFECTIVE DATE in a comment is not a read.

-- src:act2020:3 | comes into force on 1 January 2020
GIVETH A DATE
`the day it began` MEANS Date 1 1 2020

GIVETH A DATE
`the day it changed` MEANS Date 1 7 2021

GIVEN amendment IS A DATE
GIVETH A BOOLEAN
`the rules include` amendment MEANS
    `RULES EFFECTIVE DATE` AT LEAST amendment

`in force` MEANS
    DATE_SERIAL `RULES EFFECTIVE DATE` AT LEAST DATE_SERIAL `the day it began`

`not yet changed` MEANS
    `the day it changed` ABOVE `RULES EFFECTIVE DATE`

-- Act 7 of 2019
`the old limit applies` MEANS `the rules include` (Date 3 3 2019)

`computed` MEANS `RULES EFFECTIVE DATE` AT LEAST `a day` OF 1

`the day of the rules` MEANS `RULES EFFECTIVE DATE`

#ASSERT `RULES EFFECTIVE DATE` EQUALS Date 1 1 2020
'''
USES = '''IMPORT rules
`late` MEANS `the day of the rules` AT LEAST Date 1 1 2020
`uses a test` MEANS `in force`
'''


MORE = '''IMPORT daydate
-- src:act2020
`start` AKA `first day` MEANS Date 1 1 2020
`end` MEANS Date 31 12 2022
GIVEN amendment IS A DATE
`in force from` amendment MEANS `RULES EFFECTIVE DATE` AT LEAST amendment
GIVEN a IS A DATE
      b IS A DATE
`between` a b MEANS `RULES EFFECTIVE DATE` AT LEAST a AND `RULES EFFECTIVE DATE` AT MOST b
GIVEN d IS A DATE
`passes on` d MEANS `in force from` d
'''


def tree(folder, records, extra):
    base = os.path.join(folder, 'subjects', 'zz', 'act')
    os.makedirs(os.path.join(base, 'encodings', 'e'))
    os.makedirs(os.path.join(base, 'source'))
    for name, text in extra.items() or (('rules.l4', RULES), ('uses.l4', USES)):
        with open(os.path.join(base, 'encodings', 'e', name), 'w', encoding='utf-8') as fh:
            fh.write(text)
    for stem, record in records.items():
        with open(os.path.join(base, 'source', stem + '.meta.json'), 'w', encoding='utf-8') as fh:
            json.dump(record, fh)
    return folder


def results(records, **extra):
    """The result for each arm; `extra` gives the text of the modules in place of the two above."""
    with tempfile.TemporaryDirectory() as d:
        data = D.run(tree(d, records, {name + '.l4': text for name, text in extra.items()}))
    return {(os.path.basename(a.path), a.op, a.day): (state, words) for a, state, words, _ in data['rows']}, data


class Arms(unittest.TestCase):
    def test_what_is_an_arm(self):
        got, data = results({})
        self.assertEqual(sorted(got, key=str), sorted([
            ('rules.l4', 'AT LEAST', '2020-01-01'), ('rules.l4', 'BELOW', '2021-07-01'),
            ('rules.l4', 'AT LEAST', '2019-03-03'), ('rules.l4', 'AT LEAST', None),
            ('uses.l4', 'AT LEAST', '2020-01-01')], key=str))
        self.assertEqual({state for state, _ in got.values()}, {D.NOT_TIED})
        self.assertEqual([os.path.basename(p) for p in data['through_import']], ['uses.l4'])
        why = ' '.join(w for _, _, w in data['other'])
        for words in ('test or probe', 'stands for the rules date', 'its calls are the arms'):
            self.assertIn(words, why)

    def test_tied_only_where_named(self):
        got, _ = results({'act2020': {'in_force': 'It comes into force on 1 January 2020.'}})
        self.assertEqual(got['rules.l4', 'AT LEAST', '2020-01-01'][0], D.TIED)
        # the other file has the same day and names no record
        self.assertEqual(got['uses.l4', 'AT LEAST', '2020-01-01'][0], D.SAME_DAY)

    def test_the_same_day_alone_is_not_a_tie(self):
        got, _ = results({'other9': {'effective_date': '2021-07-01'}})
        state, words = got['rules.l4', 'BELOW', '2021-07-01']
        self.assertEqual(state, D.SAME_DAY)
        self.assertTrue(words.startswith('not tied'))

    def test_instrument_number_and_listed_edition(self):
        got, _ = results({'r': {'title': 'Act 7 of 2019', 'edition_list': {'editions': [{'from': '2019-03-03'}]}}})
        self.assertEqual(got['rules.l4', 'AT LEAST', '2019-03-03'][0], D.TIED)

    def test_named_with_another_day(self):
        got, _ = results({'act2020': {'effective_date': '2020-02-02'}})
        state, words = got['rules.l4', 'AT LEAST', '2020-01-01']
        self.assertEqual(state, D.NOT_TIED)
        self.assertIn('2020-02-02', words)

    def test_a_sentence_about_another_instrument_is_not_read(self):
        record = {'title': 'Act 1 of 2000', 'in_force': 'Act 2 of 2001 came into operation on 1 January 2020.'}
        self.assertEqual(D.record_days(record), [])

    def arms(self, code, records=None):
        got, data = results(records or {}, more=MORE + code)
        return {(op, day): state for (_, op, day), (state, _) in got.items()}, data

    def test_a_ditto_mark_repeats_the_token_above(self):
        got, data = self.arms("""
`figure` MEANS
    BRANCH IF `in force from` `end`   THEN 3   {- é -}
           -- a comment line between them
           IF ^               `start` THEN 2
           IF ^               (Date 5 5 2005) THEN 1
           OTHERWISE 0
`other` MEANS
    BRANCH IF {- x -} "a" EQUALS "a" AND `RULES EFFECTIVE DATE` BELOW `end` THEN 3
           IF {- x -} "b" EQUALS "a" AND ^                      ^     `start` THEN 2
           OTHERWISE 0
""")
        self.assertEqual(set(got), {('AT LEAST', '2022-12-31'), ('AT LEAST', '2020-01-01'), ('AT LEAST', '2005-05-05'),
                                    ('BELOW', '2022-12-31'), ('BELOW', '2020-01-01')})
        self.assertEqual(len(data['rows']), 5)

    def test_symbols_and_another_name(self):
        got, _ = self.arms("`x` MEANS `RULES EFFECTIVE DATE` >= `first day`\n`y` MEANS `end` > `RULES EFFECTIVE DATE`\n",
                           {'act2020': {'effective_date': '2020-01-01'}})
        self.assertEqual(got, {('>=', '2020-01-01'): D.TIED, ('<', '2022-12-31'): D.NOT_TIED})

    def test_a_sum_is_not_the_day_in_it(self):
        for code in ('`RULES EFFECTIVE DATE` AT LEAST `start` PLUS 30', '`RULES EFFECTIVE DATE` AT LEAST (Date 1 1 2020) PLUS 30',
                     '30 PLUS `start` AT MOST `RULES EFFECTIVE DATE`', '`RULES EFFECTIVE DATE` >= `start` + 30'):
            got, _ = self.arms(f'`x` MEANS {code}\n', {'act2020': {'effective_date': '2020-01-01'}})
            self.assertEqual([(day, state) for (_, day), state in got.items()], [(None, D.NOT_TIED)], code)

    def test_a_day_inside_a_statement_does_not_name_the_statement(self):
        code = """
`computed` MEANS `d`
    WHERE `d` MEANS Date 1 1 2020
`x` MEANS `RULES EFFECTIVE DATE` AT LEAST `computed`
`y` MEANS `RULES EFFECTIVE DATE` AT MOST `start`
    WHERE `start` MEANS Date 9 9 2009
"""
        got, _ = self.arms(code)
        self.assertEqual(set(got), {('AT LEAST', None), ('AT MOST', '2009-09-09')})

    def test_a_name_with_two_days_has_none(self):
        got, data = self.arms('`start` MEANS Date 2 2 2022\n`x` MEANS `RULES EFFECTIVE DATE` AT LEAST `start`\n')
        self.assertEqual(set(got), {('AT LEAST', None)})
        self.assertIn('more than once', data['rows'][0][2])

    def test_functions_whose_calls_are_not_listed_say_so(self):
        got, data = self.arms('`x` MEANS `between` `start` `end`\n`y` MEANS `passes on` `start`\n')
        self.assertEqual(got, {})
        self.assertEqual(sum('NOT listed' in why for _, _, why in data['other']), 3)

    def test_one_arm_of_several_is_not_tied_by_words_about_another(self):
        code = """
@ref act2020
`x` MEANS
    BRANCH IF `RULES EFFECTIVE DATE` AT LEAST Date 7 7 2007 THEN 1   -- act2007
           IF `RULES EFFECTIVE DATE` AT LEAST Date 8 8 2008 THEN 2
           -- act2009
           IF `RULES EFFECTIVE DATE` AT LEAST Date 9 9 2009 THEN 3
           OTHERWISE 0
"""
        records = {'act2020': {'effective_date': '2008-08-08'}, 'act2007': {'effective_date': '2007-07-07'},
                   'act2009': {'effective_date': '2009-09-09'}}
        got, _ = self.arms(code, records)
        self.assertEqual(got, {('AT LEAST', '2007-07-07'): D.TIED, ('AT LEAST', '2008-08-08'): D.SAME_DAY,
                               ('AT LEAST', '2009-09-09'): D.TIED})

    def test_exceptions_to_commencement_and_a_copy_of_one_day(self):
        days = D.record_days({'in_force': {'on': '2026-01-01', 'exceptions': [{'provision': 's 2(6)', 'on': '2026-07-01'}]}})
        self.assertEqual([(day, kind) for day, kind, _ in days],
                         [('2026-01-01', 'commencement'), ('2026-07-01', 'commencement of s 2(6)')])
        self.assertEqual(D.record_days({'covers': {'from': '2025-04-01', 'to': '2025-04-01'}}), [])
        self.assertEqual(len(D.record_days({'covers': {'from': '2025-04-01', 'to': None}})), 1)

    def test_the_report_says_what_is_lacking(self):
        code = '`x` MEANS `RULES EFFECTIVE DATE` AT LEAST `start`\n`y` MEANS `RULES EFFECTIVE DATE` AT LEAST `end`\n' \
               '`z` MEANS `RULES EFFECTIVE DATE` BELOW `end`\n'
        text = D.render(self.arms(code)[1])
        self.assertIn('3 arms are not tied', text)
        self.assertIn(f'| 3 | {D.LACKS["record"]} | subjects/zz/act: 2022-12-31 (2), 2020-01-01 (1) |', text)
        text = D.render(self.arms(code, {'act2020': {'effective_date': '2020-01-01'}})[1])
        self.assertIn(f'| 2 | {D.LACKS["day"]} |', text)
        self.assertIn('Of the 2 arms whose subject has a record that does not give the day, 0 are in a subject where no record gives '
                      'any commencement day, 2 in one where no record gives any edition day, and 2 in one', text)


if __name__ == '__main__':
    unittest.main()
