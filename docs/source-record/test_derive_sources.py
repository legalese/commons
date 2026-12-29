#!/usr/bin/env python3
"""Tests of derive_sources.py.   python3 -I docs/source-record/test_derive_sources.py"""
import hashlib
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import derive_sources as D    # noqa: E402

SUBJECT = 'subjects/x/a-law'
ENC = SUBJECT + '/encodings/one'
TEXT = b'1 A person must pay.\n2 The fee is 10 dollars.\n'


def tree(test, files):
    d = tempfile.TemporaryDirectory()
    test.addCleanup(d.cleanup)
    for name, body in files.items():
        path = os.path.join(d.name, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as fh:
            fh.write(body if isinstance(body, bytes) else json.dumps(body).encode())
    return D.Tree(d.name)


def record(sha=None, **more):
    r = {'retrieved_date': '2026-07-01', 'text_sha256': sha or hashlib.sha256(TEXT).hexdigest()}
    r.update(more)
    return r


class Derive(unittest.TestCase):
    def files(self, l4=b'-- src:1 | A person must pay.\n', rec=None):
        return {ENC + '/encoding.json': {'version': '0.3.0'}, ENC + '/r.l4': l4,
                SUBJECT + '/registers/source-bundle/law.txt': TEXT,
                SUBJECT + '/registers/source-bundle/law.meta.json': rec or record()}

    def derive(self, files):
        t = tree(self, files)
        return t.derive(ENC + '/encoding.json', {'version': '0.3.0'})

    def test_quoted_words_found_and_hash_right(self):
        entries, how = self.derive(self.files())
        self.assertEqual(how, 'quoted texts')
        self.assertEqual(entries[0]['matches_text_read_on'], '2026-07-01')
        self.assertNotIn('compared_at_version', entries[0])

    def test_a_quotation_that_is_not_there_gives_no_comparison(self):
        entries, _ = self.derive(self.files(l4=b'-- src:1 | A person must pay.\n-- src:2 | The fee is 10\n-- src:2 | The fee is 11\n'))
        self.assertNotIn('matches_text_read_on', entries[0])

    def test_crlf_only_hash_gives_no_comparison(self):
        crlf = hashlib.sha256(TEXT.replace(b'\n', b'\r\n')).hexdigest()
        entries, _ = self.derive(self.files(rec=record(crlf)))
        self.assertNotIn('matches_text_read_on', entries[0])

    def test_single_record_without_quotes(self):
        entries, how = self.derive(self.files(l4=b'-- no quotation\n'))
        self.assertEqual(how, 'single record')
        self.assertNotIn('matches_text_read_on', entries[0])

    def test_two_records_without_quotes_give_nothing(self):
        files = self.files(l4=b'\n')
        files[SUBJECT + '/registers/source-bundle/other.meta.json'] = record()
        self.assertIsNone(self.derive(files)[0])

    def test_a_quoted_text_without_a_record_gives_nothing(self):
        files = self.files()
        del files[SUBJECT + '/registers/source-bundle/law.meta.json']
        self.assertIsNone(self.derive(files)[0])


class SetKey(unittest.TestCase):
    def test_only_the_key_is_added(self):
        was = '{\n  "a": [1,2],\n  "b": {"c": "}"}\n}\n'
        now = D.set_key(was, 'k', [{'r': 'é'}])
        self.assertEqual(now, '{\n  "a": [1,2],\n  "b": {"c": "}"},\n  "k": [\n    {\n      "r": "é"\n    }\n  ]\n}\n')
        self.assertEqual(D.set_key(now, 'k', [{'r': 'é'}]), now)
        self.assertEqual(json.loads(D.set_key(now, 'k', 1)), {'a': [1, 2], 'b': {'c': '}'}, 'k': 1})


if __name__ == '__main__':
    unittest.main()
