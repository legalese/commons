#!/usr/bin/env python3
"""Tests of unrecorded_changes.py.   python3 -I docs/source-record/test_unrecorded_changes.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import unrecorded_changes as U    # noqa: E402


class Listing(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = d.name
        self.git('init', '-q')
        for row in ('quiet', 'bumped', 'noted'):
            self.put(row, '0.1.0', [], 'one')
        self.commit()
        self.git('tag', 'base')

    def git(self, *args):
        subprocess.run(['git', '-C', self.root, '-c', 'user.name=t', '-c', 'user.email=t@example.invalid',
                        '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false', *args], check=True, capture_output=True)

    def put(self, row, version, changes, body):
        folder = os.path.join(self.root, 'subjects/x/a/encodings', row)
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, 'encoding.json'), 'w') as fh:
            json.dump({'version': version, 'changes': changes}, fh)
        with open(os.path.join(folder, 'r.l4'), 'w') as fh:
            fh.write(body)

    def commit(self):
        self.git('add', '-A')
        self.git('commit', '-q', '-m', 'x')

    def test_only_the_edit_without_a_record_is_listed(self):
        self.put('quiet', '0.1.0', [], 'two')
        self.put('bumped', '0.1.1', [], 'two')
        self.put('noted', '0.1.0', [{'what': 'x'}], 'two')
        self.put('new', '0.1.0', [], 'two')
        self.commit()
        self.assertEqual(list(U.unrecorded(self.root, 'base')), ['subjects/x/a/encodings/quiet'])

    def test_a_missing_base_is_not_an_error(self):
        self.assertIsNone(U.unrecorded(self.root, 'no-such-ref'))
        self.assertEqual(U.main(['--base', 'no-such-ref', '--root', self.root]), 0)


if __name__ == '__main__':
    unittest.main()
