#!/usr/bin/env python3
"""Tests of linked sources.   python3 -I docs/source-record/test_linked.py

They need bash and check.sh, and no l4, no network and no git."""
import contextlib
import copy
import hashlib
import http.client
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import checked_as_at as C      # noqa: E402
import checked_page as P       # noqa: E402
import derive_sources as D     # noqa: E402
import fetch_again as F        # noqa: E402
import linked as L             # noqa: E402
import record_comparison as R  # noqa: E402
import report                  # noqa: E402
import test_report as T        # noqa: E402

sys.path.insert(0, os.path.join(HERE, 'converters'))
import nysenate_section as N   # noqa: E402

SUBJECT = 'subjects/xx/act-1'
ENC = SUBJECT + '/encodings/one'
REC = SUBJECT + '/registers/source-bundle/act.meta.json'
PAGES = [
    b'<html><body><div class="x"><div class="c-entry__text" id="entry">\n<p>* \xc2\xa7 1. Who.  1. An adult may sign&#039;s.</p>\n'
    b'<p class="note">* NB Effective January 1, 2027</p>  </div>\n</div></body></html>',
    b'<div id="entry"><p>\xc2\xa7 2. Age.</p>\n<p>An adult is 18.</p></div>',
]
TEXT = "* \u00a7 1. Who. 1. An adult may sign's.\n* NB Effective January 1, 2027\n\n\u00a7 2. Age.\nAn adult is 18.\n".encode()
SHA = hashlib.sha256(TEXT).hexdigest()
with open(os.path.join(HERE, 'converters', 'nysenate_section.py'), 'rb') as fh:
    CONVERTER = hashlib.sha256(fh.read()).hexdigest()


def a_record():
    return {
        'name': {'register': 'invented', 'id': 'XX-1', 'id_scheme': 'register-own', 'url': 'https://register.example.org/xx/1'},
        'edition': {'from': '2026-04-03', 'to': None, 'current_to_absent_reason': 'no statement', 'words': 'from 2026-04-03'},
        'in_force': {'on': '2027-01-01', 'words': 'Effective January 1, 2027'},
        'read_on': '2026-12-20', 'checked_on': '2026-12-20',
        'words': {'text_file_absent_reason': 'linked, not stored', 'sha256': SHA, 'chars': len(TEXT.decode())},
        'proof': {'inputs': [{'url': f'https://register.example.org/xx/{i}', 'edition': '2026-04-03', 'read_on': '2026-12-20',
                              'download_sha256': hashlib.sha256(p).hexdigest()} for i, p in enumerate(PAGES, 1)],
                  'converter': {'name': 'nysenate_section.py', 'version': N.VERSION, 'converter_sha256': CONVERTER}},
    }


QUOTES = b"-- src:1 | * \xc2\xa7 1. Who. 1. An adult may sign's.\n-- src:5 | An adult is 18.\n"


class Tree(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = os.path.realpath(d.name)
        self.put(REC, a_record())
        self.put(SUBJECT + '/subject.json', {'id': 'act-1', 'display_name': 'Act 1', 'jurisdiction': 'XX', 'citation': 'none',
                 'source': {'provider': 'x', 'url': 'https://x.example.org', 'retrieved_date': '2026-12-20'},
                 'corpus_modules': [], 'projections': [], 'encoding_version': '0.0.0', 'status': 'draft', 'text_deposited': False})
        self.put(ENC + '/encoding.json', {'id': 'one', 'version': '0.1.0'})
        self.put(ENC + '/r.l4', QUOTES)
        self.texts = os.path.join(self.root, 'texts')
        self.put('texts/' + SHA + '.txt', TEXT)

    def put(self, rel, body):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as fh:
            fh.write(body if isinstance(body, bytes) else json.dumps(body, indent=2).encode() + b'\n')

    def data(self):
        return L.load(self.root, ENC + '/encoding.json')

    def compare(self, write=True, texts=None):
        return R.record(self.root, ENC, texts or self.texts, write)


class Schema(unittest.TestCase):
    schema = json.load(open(os.path.join(HERE, 'source-record.schema.json'), encoding='utf-8'))

    def errors(self, r):
        return T.check_instance(r, self.schema, self.schema)

    def without(self, *path):
        r = a_record()
        at = r
        for k in path[:-1]:
            at = at[k]
        del at[path[-1]]
        return r

    def test_a_linked_record_fits(self):
        self.assertEqual(self.errors(a_record()), [])

    def test_a_linked_record_needs_each_of_these(self):
        for path in [('words', 'chars'), ('words', 'sha256'), ('words', 'text_file_absent_reason'), ('proof',), ('in_force',),
                     ('checked_on',), ('proof', 'converter', 'converter_sha256')]:
            self.assertTrue(self.errors(self.without(*path)), path)
        for key in ('download_sha256', 'read_on', 'url'):
            r = a_record()
            del r['proof']['inputs'][0][key]
            self.assertTrue(self.errors(r), key)

    def test_proof_absent_reason_does_not_do_for_a_linked_record(self):
        r = self.without('proof')
        r['proof_absent_reason'] = 'none kept'
        self.assertTrue(self.errors(r))

    def test_a_converter_may_be_absent_with_its_reason(self):
        r = self.without('proof', 'converter')
        r['proof']['converter_absent_reason'] = 'lost'
        self.assertEqual(self.errors(r), [])

    def test_each_date_may_give_its_reason_and_not_both(self):
        r = self.without('in_force')
        r['in_force_absent_reason'] = 'the Act states none'
        self.assertEqual(self.errors(r), [])
        r['in_force'] = {'on': '2027-01-01', 'words': 'w'}
        self.assertTrue(self.errors(r))
        r = self.without('checked_on')
        r['checked_on_absent_reason'] = 'not looked again'
        self.assertEqual(self.errors(r), [])
        r['checked_on'] = '2026-12-20'
        self.assertTrue(self.errors(r))

    def test_in_force_exceptions_are_by_provision(self):
        r = a_record()
        r['in_force']['exceptions'] = [{'provision': 'section 3', 'on': '2026-03-27', 'words': 'immediately'}]
        self.assertEqual(self.errors(r), [])
        del r['in_force']['exceptions'][0]['provision']
        self.assertTrue(self.errors(r))

    def test_a_git_pin_says_it_pins_the_mirror(self):
        r = a_record()
        pin = {'repository': 'https://github.com/example/mirror', 'commit': 'a' * 40, 'path': 'x/1.md', 'blob': 'b' * 40,
               'pins': "the mirror's words, not the publisher's", 'read_on': '2026-12-20'}
        r['proof']['inputs'] = [pin]
        self.assertEqual(self.errors(r), [])
        self.assertEqual(report.map_record(REC, r)['proof'][0], 'ok')
        for key in ('pins', 'commit', 'blob', 'path'):
            bad = copy.deepcopy(r)
            del bad['proof']['inputs'][0][key]
            self.assertTrue(self.errors(bad), key)
        for key, value in [('commit', 'main'), ('pins', 'the publisher'), ('commit_date', '2026-01-01'), ('url', 'https://x.example.org')]:
            bad = copy.deepcopy(r)
            bad['proof']['inputs'][0][key] = value
            self.assertTrue(self.errors(bad), key)


class Report(unittest.TestCase):
    def test_a_linked_source_is_not_deposited_and_is_still_asked_for_its_words_and_proof(self):
        m = report.map_record(REC, a_record())
        self.assertFalse(m['deposited'])
        self.assertTrue(m['linked'])
        self.assertEqual([m[f][0] for f in ('words', 'proof', 'converter', 'read_on')], ['ok'] * 4)

    def test_the_day_in_force_is_not_read_as_an_edition_date(self):
        m = report.map_record(REC, a_record())
        self.assertEqual(m['edition_from'][1], '2026-04-03')
        self.assertNotEqual(m['edition_asof'][1], '2027-01-01')


class Converter(unittest.TestCase):
    def test_the_words_of_the_section_and_nothing_else(self):
        self.assertEqual(N.convert(PAGES).encode(), TEXT)

    def test_a_page_of_another_shape_is_not_converted(self):
        for bad in [b'<html>Just a moment</html>', b'<div id="entry"><p>a <b>b</b></p></div>', b'<div id="entry">loose<p>a</p></div>',
                    b'<div id="entry"><p>a</p><table></table></div>', b'<div id="entry"><p>a</p>', b'<div id="entry"></div>']:
            with self.assertRaises(ValueError, msg=bad):
                N.convert([bad])


class Comparison(Tree):
    def test_it_is_written_by_the_script_and_named_as_the_encoders(self):
        status, message = self.compare()
        self.assertEqual(status, 0, message)
        made = self.data()['encoder_comparison']
        self.assertEqual(made['by'], 'encoder')
        self.assertIn('CI has not repeated it', made['note'])
        self.assertEqual(made['quote_lines'], 2)
        self.assertEqual(made['texts'], [{'record': REC, 'words_sha256': SHA}])
        self.assertEqual(made['on'], R.today())
        self.assertEqual(self.data()['source_records'], [{'record': REC, 'sha256': SHA, 'matches_text_read_on': '2026-12-20'}])

    def test_check_sh_and_python_hash_the_same_quote_lines(self):
        self.put(ENC + '/a.l4', b'x -- src:act:5 | An adult is 18.   \r\n-- not a quote\n')
        self.assertEqual(self.compare()[0], 0)
        _, out = R.compare(self.root, ENC, self.texts)
        self.assertIn('encoder_comparison', self.data())
        script = (f'source <(sed -n "/^sha256_of()/,/^}}/p;/^quote_digest()/,/^}}/p" "{R.CHECK}"); TMP=$(mktemp -d); '
                  f'cd "{os.path.join(self.root, ENC)}" && quote_digest; rm -rf "$TMP"')
        got = subprocess.run(['bash', '-c', script], capture_output=True, text=True).stdout.strip()
        self.assertEqual(got, L.quote_digest(os.path.join(self.root, ENC)))

    def test_without_the_text_nothing_is_recorded(self):
        status, message = self.compare(texts=os.path.join(self.root, SUBJECT))
        self.assertEqual(status, 1)
        self.assertIn('2 quote lines were not compared', message)
        self.assertNotIn('encoder_comparison', self.data())

    def test_a_wrong_quotation_or_another_text_records_nothing(self):
        self.put(ENC + '/r.l4', QUOTES.replace(b'18', b'81'))
        self.assertEqual(self.compare()[0], 1)
        self.put(ENC + '/r.l4', QUOTES)
        self.put('texts/' + SHA + '.txt', TEXT + b'more\n')
        status, message = self.compare()
        self.assertEqual(status, 1)
        self.assertIn("not the record's", message)
        self.assertNotIn('encoder_comparison', self.data())

    def test_a_record_without_a_converter_gets_no_comparison(self):
        r = a_record()
        del r['proof']['converter']
        r['proof']['converter_absent_reason'] = 'lost'
        self.put(REC, r)
        status, message = self.compare()
        self.assertEqual(status, 1)
        self.assertIn('no converter', message)

    def test_a_changed_quote_line_voids_it(self):
        self.compare()
        self.assertEqual(L.compared_records(self.root, ENC, self.data()), {REC: SHA})
        self.put(ENC + '/r.l4', QUOTES + b'-- src:4 | \xc2\xa7 2. Age.\n')
        self.assertEqual(L.compared_records(self.root, ENC, self.data()), {})
        self.assertIsNone(D.Tree(self.root).derive(ENC + '/encoding.json', self.data())[0])

    def test_other_words_in_the_record_void_it(self):
        self.compare()
        r = a_record()
        r['words']['sha256'] = '0' * 64
        self.put(REC, r)
        self.assertEqual(L.compared_records(self.root, ENC, self.data()), {})

    def form(self):
        tree = D.Tree(self.root)
        data = self.data()
        result, refs = P.rests_on(tree, ENC + '/encoding.json', data, '2026-12-21')
        return C.form_of(result, refs, tree.records, '2026-12-21', ENC)

    def test_the_first_reply_rests_on_it_and_not_after_it_is_void(self):
        self.assertEqual(self.form()[:2], (2, '2026-12-20'))       # no comparison: retrieval only
        self.compare()
        self.assertEqual(self.form()[:2], (1, '2026-12-20'))
        self.put(ENC + '/r.l4', QUOTES + b'-- src:4 | \xc2\xa7 2. Age.\n')
        self.assertEqual(self.form()[:2], (2, '2026-12-20'))       # source_records is still in the file

    def test_the_page_says_once_that_it_is_the_encoders_comparison(self):
        class History:
            dirty = set()

            def of_folder(self, root, folder):
                return '2026-12-21', '2026-12-21'

        sentence = "the encoder's own comparison"
        page = P.build(self.root, History())[0][P.PAGE]
        self.assertNotIn(sentence, page)
        self.compare()
        page = P.build(self.root, History())[0][P.PAGE]
        self.assertEqual(page.count(sentence), 1)
        self.assertIn('Text checked as at 20 December 2026', page)


OLD = b'The stored law says ten days.\n'


class Review(Tree):
    """Faults found by an independent review on 2027-01-02.  Each failed before its mend."""

    def stored(self):
        self.put(SUBJECT + '/registers/source-bundle/old.txt', OLD)
        self.put(SUBJECT + '/registers/source-bundle/old.meta.json',
                 {'text_file': 'old.txt', 'text_sha256': hashlib.sha256(OLD).hexdigest(), 'retrieved': '2026-12-01'})
        self.put(ENC + '/two.l4', b'-- src:old:1 | The stored law says ten days.\n')

    def form(self):
        tree = D.Tree(self.root)
        result, refs = P.rests_on(tree, ENC + '/encoding.json', self.data(), '2026-12-21')
        return C.form_of(result, refs, tree.records, '2026-12-21', ENC)[0]

    def sh(self, *args, full=False):
        """check.sh, on the quote lines only or (with a stand-in for l4) all of it -> (status, output)."""
        stub = os.path.join(self.root, 'l4')
        self.put('l4', b'#!/bin/sh\n[ "$1" = --version ] && echo dev && exit 0\necho "Checking succeeded"\n')
        os.chmod(stub, 0o755)
        env = {**os.environ, 'L4': stub, 'CHECK_PINS': 'none', 'CHECK_DUTIES': 'none', 'SOURCE_TEXT_DIR': ''}
        p = subprocess.run(['bash', R.CHECK, *([] if full else ['quotes']), *args], capture_output=True, text=True, env=env)
        return p.returncode, p.stdout + p.stderr

    def folder(self):
        return os.path.join(self.root, ENC)

    def test_h1_the_first_reply_goes_when_the_record_stops_being_linked(self):
        self.assertEqual(self.compare()[0], 0)
        self.assertEqual(self.form(), 1)
        gone = a_record()
        del gone['words']
        gone['words_absent_reason'] = 'gone'
        stored = a_record()
        stored['words'] = {'text_file': 'act.txt', 'sha256': '0' * 64, 'chars': 5}
        for r in (gone, stored):
            self.put(REC, r)
            self.assertNotEqual(self.form(), 1, r.get('words'))

    def test_h1_a_stored_text_with_other_words_does_not_keep_the_first_reply(self):
        self.assertEqual(self.compare()[0], 0)
        self.assertEqual(self.form(), 1)
        self.put(SUBJECT + '/registers/source-bundle/act.txt', OLD)
        self.put(REC, {'text_file': 'act.txt', 'text_sha256': hashlib.sha256(OLD).hexdigest(), 'retrieved': '2026-12-01'})
        self.assertNotEqual(self.form(), 1)
        d = self.data()
        del d['encoder_comparison']
        self.put(ENC + '/encoding.json', d)
        self.assertNotEqual(self.form(), 1)

    def test_h3a_quote_lines_in_other_shapes_do_not_pass_unread(self):
        for line in (b'-- src: 7 | words nobody looks for\n', b'-- src:act:7, 8 | words nobody looks for\n',
                     b'x MEANS 1 -- src: 7 | words nobody looks for\n'):
            self.put(ENC + '/two.l4', line)
            status, out = self.sh(self.folder())
            self.assertEqual(status, 1, (line, out))
            self.assertIn('two.l4:1:', out)

    def test_h3b_a_linked_id_may_not_name_a_stored_text_too(self):
        other = 'subjects/xx/other'
        self.put(other + '/registers/source-bundle/act.txt', OLD)
        self.put(other + '/registers/source-bundle/act.meta.json', {'text_file': 'act.txt', 'retrieved': '2026-12-01'})
        d = self.data()
        d['quoted_subjects'] = [other]
        self.put(ENC + '/encoding.json', d)
        status, out = self.sh('--texts', self.texts, self.folder())
        self.assertEqual(status, 1, out)
        self.assertIn('names both', out)

    def test_h2_a_stored_text_changed_or_dropped_voids_the_comparison(self):
        self.stored()
        self.assertEqual(self.compare()[0], 0)
        self.assertEqual(self.form(), 1)
        self.assertEqual(len(self.data()['encoder_comparison']['stored_texts']), 1)
        self.put(SUBJECT + '/registers/source-bundle/old.txt', b'The stored law says twenty days.\n')
        self.assertEqual(L.compared_records(self.root, ENC, self.data()), {})
        self.assertIsNone(D.Tree(self.root).derive(ENC + '/encoding.json', self.data())[0])
        self.assertNotEqual(self.form(), 1)

    def test_h2_a_subject_no_longer_quoted_voids_the_comparison(self):
        other = 'subjects/xx/other'
        self.put(other + '/registers/source-bundle/old.txt', OLD)
        self.put(other + '/registers/source-bundle/old.meta.json', {'text_file': 'old.txt', 'retrieved': '2026-12-01'})
        self.put(ENC + '/two.l4', b'-- src:old:1 | The stored law says ten days.\n')
        d = self.data()
        d['quoted_subjects'] = [other]
        self.put(ENC + '/encoding.json', d)
        self.assertEqual(self.compare()[0], 0)
        d = self.data()
        self.assertEqual(L.compared_records(self.root, ENC, d), {REC: SHA})
        del d['quoted_subjects']
        self.assertEqual(L.compared_records(self.root, ENC, d), {})

    def test_h3a_a_quote_line_that_cannot_be_read_fails(self):
        self.put(ENC + '/two.l4', b'-- src:1usc3:2 | words nobody looks for\n')
        status, out = self.sh(self.folder())
        self.assertEqual(status, 1, out)
        self.assertIn('two.l4:1:', out)

    def test_h3a_prose_about_locators_is_still_prose(self):
        self.put(ENC + '/two.l4', b'-- src: locators into the text\n-- src:5: "words" | more\n')
        self.assertEqual(self.sh(self.folder())[0], 0)

    def test_h3b_a_text_beside_a_linked_record_fails(self):
        for name in ('act.txt', 'act.plain.txt', 'act.html', SHA + '.txt'):
            rel = SUBJECT + '/registers/source-bundle/' + name
            self.put(rel, b'anything\n')
            status, out = self.sh(self.folder())
            self.assertEqual(status, 1, name)
            self.assertIn(name, out)
            os.remove(os.path.join(self.root, rel))

    def test_m1_check_sh_does_not_say_that_a_void_comparison_stands(self):
        self.stored()
        self.assertEqual(self.compare()[0], 0)
        stands = 'the encoder compared these quote lines'
        self.assertIn(stands, self.sh(self.folder(), full=True)[1])
        self.put(SUBJECT + '/registers/source-bundle/old.txt', OLD + b'x\n')
        out = self.sh(self.folder(), full=True)[1]
        self.assertNotIn(stands, out)
        self.assertIn('is void', out)
        self.put(SUBJECT + '/registers/source-bundle/old.txt', OLD)
        r = a_record()
        r['words']['sha256'] = '0' * 64
        self.put(REC, r)
        out = self.sh(self.folder(), full=True)[1]
        self.assertNotIn(stands, out)
        self.assertIn('is void', out)

    def test_m2_two_linked_records_of_one_stem_are_both_kept(self):
        other, words = 'subjects/xx/other', b'Other law words here.\n'
        sha = hashlib.sha256(words).hexdigest()
        r = a_record()
        r['words'].update(sha256=sha, chars=len(words))
        self.put(other + '/registers/source-bundle/act.meta.json', r)
        self.put(f'texts/{sha}.txt', words)
        d = self.data()
        d['quoted_subjects'] = [other]
        self.put(ENC + '/encoding.json', d)
        status, out = self.sh('--texts', self.texts, self.folder())
        self.assertEqual(status, 0, out)
        used = [line for line in out.splitlines() if line.startswith('USED ')]
        self.assertEqual(len(used), 1, out)
        self.assertIn('/act-1/', used[0])

    def test_m3_an_id_that_names_nothing_fails_even_without_the_text(self):
        self.put(ENC + '/r.l4', QUOTES.replace(b'src:1 ', b'src:nosuch:1 '))
        for args in ([self.folder()], ['--texts', self.texts, self.folder()]):
            status, out = self.sh(*args)
            self.assertEqual(status, 1, out)
            self.assertIn('nosuch', out)

    def test_m4_a_script_validates_a_linked_record(self):
        def run(*files):
            p = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'check_records.py'), '--root', self.root, *files],
                               capture_output=True, text=True)
            return p.returncode, p.stdout + p.stderr

        self.assertEqual(run()[0], 0, run()[1])
        r = a_record()
        del r['proof']['inputs'][0]['edition']
        self.put(REC, r)
        status, out = run()
        self.assertEqual(status, 1, out)
        self.assertIn('inputs[0] has no edition', out)
        self.put(REC, {'words': {'text_file_absent_reason': 'x', 'sha256': SHA}})
        self.assertEqual(run()[0], 1)
        self.put(REC, b'not json, "text_file_absent_reason"')
        self.assertEqual(run()[0], 1)
        self.assertEqual(self.sh(self.folder())[0], 1)
        self.put(REC, a_record())
        self.put(SUBJECT + '/registers/source-bundle/1act.meta.json', a_record())
        self.assertIn('starts with a letter', run()[1])

    def test_m4_the_linked_example_fits(self):
        p = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'check_records.py'),
                            os.path.join(HERE, 'examples', 'example-linked.json')], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    def test_m5_a_cut_off_body_is_could_not_check(self):
        def cut(url):
            if url.endswith('robots.txt'):
                return 404, {}, b''
            raise http.client.IncompleteRead(b'x', 10)

        outcome, why, _ = F.fetch_again(a_record(), F.Web(cut, lambda s: None))
        self.assertEqual(outcome, F.UNCHECKED)

    def save(self, made, record=None):
        if record:
            self.put(REC, record)
        kept = os.path.join(self.root, 'kept')
        with contextlib.redirect_stdout(io.StringIO()):
            F.main([os.path.join(self.root, REC), '--save', kept], F.Web(Pages(made), lambda s: None))
        return kept

    def test_m6_two_addresses_with_one_last_part_are_two_files(self):
        r = a_record()
        made = {BASE + '/robots.txt': (404, {}, b'')}
        for i, (inp, page) in enumerate(zip(r['proof']['inputs'], PAGES), 1):
            inp['url'] = f'{BASE}/show?id={i}'
            made[inp['url']] = (200, {}, page)
        self.assertEqual(len(os.listdir(self.save(made, r))), 3)

    def test_m6_other_words_do_not_overwrite_the_records_text(self):
        kept = self.save(answers())
        before = {n: open(os.path.join(kept, n), 'rb').read() for n in os.listdir(kept)}
        self.save(answers([PAGES[0], PAGES[1].replace(b'18', b'21')]))
        for name, body in before.items():
            with open(os.path.join(kept, name), 'rb') as fh:
                self.assertEqual(fh.read(), body, name)
        self.assertEqual(len(os.listdir(kept)), 6)

    def test_m7_an_option_after_the_folder_stops(self):
        for args in ([self.folder(), '--texts', self.texts], [self.folder(), 'another']):
            self.assertEqual(self.sh(*args)[0], 2, args)

    def test_a_host_that_refused_robots_is_not_asked_again(self):
        fetch = Pages(answers(robots=(403, {}, b'')))
        web = F.Web(fetch, lambda s: None)
        for _ in range(3):
            F.fetch_again(a_record(), web)
        self.assertEqual(len(fetch.asked), 1)

    def test_a_redirect_to_another_host_is_refused(self):
        class Request:
            full_url = BASE + '/x'

        with self.assertRaises(F.Refused):
            F._Redirects().redirect_request(Request(), None, 302, '', {}, 'https://elsewhere.example.org/x')

    def test_the_register_of_australia_is_asked_slowly_and_little(self):
        waits, asked = [], []

        def fetch(url):
            asked.append(url)
            return 200, {}, b''

        web = F.Web(fetch, waits.append)
        with self.assertRaises(F.Refused):
            for i in range(25):
                web.download(f'https://www.legislation.gov.au/{i}')
        self.assertEqual(len(asked), 20)
        self.assertGreaterEqual(min(waits), 20)

    def test_a_length_that_is_not_the_texts_records_nothing(self):
        r = a_record()
        r['words']['chars'] += 1
        self.put(REC, r)
        status, message = self.compare()
        self.assertEqual(status, 1, message)
        self.assertIn('chars', message)


class Pages:
    """A fetch that answers from a dict, and keeps what was asked."""

    def __init__(self, answers):
        self.answers, self.asked = answers, []

    def __call__(self, url):
        self.asked.append(url)
        return self.answers.get(url, (404, {}, b''))


BASE = 'https://register.example.org'


def answers(pages=PAGES, robots=(404, {}, b'')):
    out = {BASE + '/robots.txt': robots}
    out.update({f'{BASE}/xx/{i}': (200, {}, p) for i, p in enumerate(pages, 1)})
    return out


class FetchAgain(Tree):
    def run_one(self, record, fetch):
        return F.fetch_again(record, F.Web(fetch, lambda s: None))

    def test_same_words_although_the_download_changed(self):
        pages = [PAGES[0].replace(b'<body>', b'<body><!-- another visit -->'), PAGES[1]]
        outcome, why, text = self.run_one(a_record(), Pages(answers(pages)))
        self.assertEqual((outcome, why, text), (F.SAME, None, TEXT))

    def test_different_words(self):
        outcome, _, _ = self.run_one(a_record(), Pages(answers([PAGES[0], PAGES[1].replace(b'18', b'21')])))
        self.assertEqual(outcome, F.DIFFERENT)

    def test_one_request_for_robots_and_one_for_each_input(self):
        fetch = Pages(answers())
        self.run_one(a_record(), fetch)
        self.assertEqual(fetch.asked, [BASE + '/robots.txt', BASE + '/xx/1', BASE + '/xx/2'])

    def test_could_not_check_and_why(self):
        cases = [
            ('robots.txt', answers(robots=(200, {}, b'User-agent: *\nDisallow: /\n'))),
            ('robots.txt', answers(robots=(403, {}, b''))),
            ('challenge', {**answers(), BASE + '/xx/1': (200, {}, b'<title>Just a moment...</title>')}),
            ('challenge', {**answers(), BASE + '/xx/1': (403, {'cf-mitigated': 'challenge'}, b'')}),
            ('HTTP 429', {**answers(), BASE + '/xx/1': (429, {}, b'')}),
            ('converter could not read', {**answers(), BASE + '/xx/1': (200, {}, b'<p>moved</p>')}),
        ]
        for says, made in cases:
            fetch = Pages(made)
            outcome, why, text = self.run_one(a_record(), fetch)
            self.assertEqual((outcome, text), (F.UNCHECKED, None), says)
            self.assertIn(says, why)
            self.assertLessEqual(len(fetch.asked), len(set(fetch.asked)), says)     # nothing is retried

    def test_after_a_refusal_the_host_is_asked_nothing_more(self):
        fetch = Pages({**answers(), BASE + '/xx/1': (403, {}, b'')})
        web = F.Web(fetch, lambda s: None)
        for _ in range(2):
            self.assertEqual(F.fetch_again(a_record(), web)[0], F.UNCHECKED)
        self.assertEqual(fetch.asked, [BASE + '/robots.txt', BASE + '/xx/1'])

    def test_no_request_to_a_held_host(self):
        for host in ('sso.' + 'agc.gov.sg', 'www.legislation.' + 'gov.uk'):
            r = a_record()
            r['proof']['inputs'][1]['url'] = f'https://{host}/x'
            fetch = Pages(answers())
            outcome, why, _ = self.run_one(r, fetch)
            self.assertEqual(outcome, F.UNCHECKED)
            self.assertIn('register hold', why)
            self.assertEqual(fetch.asked, [], 'not even the first input, or robots.txt')
            with self.assertRaises(F.Refused):
                F._Redirects().redirect_request(None, None, 302, '', {}, f'https://{host}/x')

    def test_a_converter_that_is_not_the_records_is_not_run(self):
        for change in ({'converter_sha256': '0' * 64}, {'name': '../linked.py'}, {'name': 'gone.py'}):
            r = a_record()
            r['proof']['converter'].update(change)
            fetch = Pages(answers())
            self.assertEqual(self.run_one(r, fetch)[0], F.UNCHECKED)
            self.assertEqual(fetch.asked, [])

    def test_a_git_pin_is_not_fetched(self):
        r = a_record()
        r['proof']['inputs'] = [{'repository': 'https://github.com/example/mirror', 'commit': 'a' * 40}]
        outcome, why, _ = self.run_one(r, Pages({}))
        self.assertEqual(outcome, F.UNCHECKED)
        self.assertIn('git pin', why)

    def test_the_command_says_one_of_three_things_and_repeats_the_comparison(self):
        def main(made, *more):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = F.main([os.path.join(self.root, REC), '--root', self.root, *more], F.Web(Pages(made), lambda s: None))
            return code, out.getvalue()

        code, out = main(answers(), '--compare', os.path.join(self.root, ENC))
        self.assertEqual(code, 0, out)
        self.assertIn(': same words\n', out)
        self.assertIn('encoder_comparison', self.data())
        kept = os.path.join(self.root, 'kept')
        code, out = main(answers([PAGES[0].replace(b'<body>', b'<body><!-- x -->'), PAGES[1]]), '--save', kept)
        self.assertIn('1 of 2 downloads have other bytes', out)
        self.assertEqual(sorted(os.listdir(kept)), ['act-1.html', 'act-2.html', 'act.txt'])
        code, out = main(answers([PAGES[1], PAGES[0]]))
        self.assertEqual(code, 3)
        self.assertIn('different words, look for a new edition', out)
        code, out = main({})
        self.assertEqual(code, 4)
        self.assertIn('could not check (', out)


if __name__ == '__main__':
    unittest.main()
