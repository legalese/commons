#!/usr/bin/env python3
"""Tests of checked_page.py.   python3 -I docs/source-record/test_checked_page.py"""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import checked_page as P    # noqa: E402


class Page(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = d.name
        record = 'subjects/x/a/registers/source-bundle/law.meta.json'
        self.write(record, {'retrieved_date': '2026-07-23'})
        self.write('subjects/x/a/encodings/one/encoding.json',
                   {'edition_encoded': 'as at | July, see https://example.org/x', 'source_records': [{'record': record, 'matches_text_read_on': '2026-07-23'}]})
        self.write('subjects/x/a/encodings/two/encoding.json', {'continues': 'one', 'text_checked_as_at': {'sources': 1}})
        self.write('subjects/x/b/registers/source-bundle/law.meta.json', {'retrieved_date': '2026-07-23', 'text_deposited': True})
        for row in ('early', 'moved', 'late'):
            self.write(f'subjects/x/b/encodings/{row}/encoding.json', {})
        self.git('init', '-q')
        self.l4('early', 'a', '2026-07-01')
        self.l4('moved', 'b', '2026-07-01')
        self.l4('late', 'c', '2026-08-01')
        os.rename(os.path.join(self.root, 'subjects/x/b/encodings/moved/r.l4'), os.path.join(self.root, 'subjects/x/b/encodings/moved/s.l4'))
        self.commit('2026-09-01')

    def git(self, *args, day=None):
        env = dict(os.environ, **({'GIT_AUTHOR_DATE': day + 'T12:00:00Z', 'GIT_COMMITTER_DATE': day + 'T12:00:00Z'} if day else {}))
        subprocess.run(['git', '-C', self.root, '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', '-c', 'core.hooksPath=/dev/null',
                        '-c', 'commit.gpgsign=false', *args], check=True, capture_output=True, env=env)

    def l4(self, row, body, day):
        with open(os.path.join(self.root, f'subjects/x/b/encodings/{row}/r.l4'), 'w') as fh:
            fh.write(body)
        self.commit(day)

    def commit(self, day):
        self.git('add', '-A')
        self.git('commit', '-q', '-m', 'x', day=day)

    def write(self, name, data):
        path = os.path.join(self.root, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(data, indent=2) + '\n')

    def read(self, name):
        with open(os.path.join(self.root, name), encoding='utf-8') as fh:
            return fh.read()

    def run_main(self, mode):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = P.main([mode, '--root', self.root])
        return code, out.getvalue()

    def test_check_passes_with_a_notice_where_there_is_no_page(self):
        code, out = self.run_main('--check')
        self.assertEqual(code, 0)
        self.assertIn('Notice', out)

    def test_check_fails_on_a_stale_page(self):
        os.makedirs(os.path.join(self.root, 'subjects'), exist_ok=True)
        with open(os.path.join(self.root, P.PAGE), 'w') as fh:
            fh.write('stale\n')
        code, out = self.run_main('--check')
        self.assertEqual(code, 3)
        self.assertIn(P.REGENERATE, out)
        self.run_main('--write')
        self.commit('2026-09-02')
        self.assertEqual(self.run_main('--check')[0], 0)

    def test_field_and_page(self):
        self.run_main('--write')
        one = json.loads(self.read('subjects/x/a/encodings/one/encoding.json'))
        self.assertEqual(one['text_checked_as_at']['date'], '2026-07-23')
        self.assertNotIn('text_checked_as_at', json.loads(self.read('subjects/x/a/encodings/two/encoding.json')))
        page = self.read(P.PAGE)
        self.assertIn('| x/a/one | Text checked as at 23 July 2026. | registers/source-bundle/law.meta.json | 1 | continued by two | as at \\| July, see (url) |', page)
        self.assertIn('| x/a/two | We have not established when this text was checked. |  | 1 | continues one | not recorded |', page)
        # read on 23 July: L4 last changed before it, renamed (not changed) after it, changed after it
        self.assertIn('| x/b/early | We have not established', page)
        self.assertIn('| x/b/moved | We have not established', page)
        self.assertIn('| x/b/late | Source text retrieved on 23 July 2026. |', page)
        self.assertNotIn('days ago,', page)
        self.assertNotIn('text_checked_as_at', self.read('subjects/x/b/encodings/late/encoding.json'))


if __name__ == '__main__':
    unittest.main()
