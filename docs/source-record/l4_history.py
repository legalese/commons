#!/usr/bin/env python3
"""The days on which an encoding's L4 was first committed and last changed in content, from git history.

A rename that leaves a file's content as it was is not a change.  Days are the author's date, in UTC.
A folder with an uncommitted or untracked .l4 file, and a root that is not a git checkout, have no days.
"""
import os
import subprocess


def _git(root, *args):
    env = dict(os.environ, TZ='UTC')
    try:
        p = subprocess.run(['git', '-c', 'core.quotePath=false', '-c', 'diff.renameLimit=100000', '-C', root, *args],
                           capture_output=True, timeout=600, env=env)
    except (OSError, subprocess.SubprocessError):
        return None
    return p.stdout.decode('utf-8', 'surrogateescape') if p.returncode == 0 else None


def shallow(root):
    """True in a shallow clone, where every file would look as if added at the oldest commit fetched."""
    return (_git(root, 'rev-parse', '--is-shallow-repository') or '').strip() == 'true'


class History:
    def __init__(self, root):
        self.days = {}                      # current path -> [first day, last day of a change of content]
        self.dirty = []
        status = _git(root, 'status', '--porcelain', '-z', '--untracked-files=all', '--no-renames', '--', 'subjects')
        log = None if shallow(root) else _git(root, 'log', '--topo-order', '-M', '--name-status', '-z',
                                              '--date=format-local:%Y-%m-%d', '--format=%x01%ad', '--', 'subjects')
        if status is None or log is None:
            return
        self.dirty = [e[3:] for e in status.split('\0') if e.endswith('.l4')]
        self._read(log)
        for path in self.dirty:
            self.days.pop(path, None)

    def _read(self, log):
        """Newest first.  `now` maps a name used in older commits to the name the file has today."""
        now, ended, day = {}, set(), None
        fields = iter(log.split('\0'))
        for field in fields:
            field = field.lstrip('\n')
            if field.startswith('\x01'):
                day, _, rest = field[1:].partition('\n')
                field = rest.lstrip('\n')
            if not field:
                continue
            status, path = field, next(fields)
            old = None
            if status[0] in 'RC':
                old, path = path, next(fields)
            if not path.endswith('.l4') or status[0] == 'D' or path in ended:
                continue
            current = now.get(path, path)
            seen = self.days.setdefault(current, [day, None])
            seen[0] = min(seen[0], day)
            if status not in ('R100', 'C100'):
                seen[1] = max(seen[1] or day, day)
            if status[0] == 'R':
                now[old] = current
            elif status[0] == 'A':
                ended.add(path)             # anything older under this name was another file

    def of_folder(self, root, folder):
        """-> (first day, day of the last change) over the .l4 files under an encoding's folder; (None, None) if unknown."""
        names = []
        for dirpath, _, files in os.walk(os.path.join(root, folder)):
            names += [os.path.relpath(os.path.join(dirpath, f), root).replace(os.sep, '/') for f in files if f.endswith('.l4')]
        days = [self.days.get(n) for n in names]
        if not names or any(d is None or d[1] is None for d in days):
            return None, None
        return min(d[0] for d in days), max(d[1] for d in days)
