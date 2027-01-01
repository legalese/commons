#!/usr/bin/env python3
"""Derive `source_records` for each encoding.json from what is in the tree.  Nothing is filled in by hand.

  python3 -I docs/source-record/derive_sources.py [--root DIR] [--write]

Without --write it prints what it would do and writes nothing.
Only the sources of the first kind are written into encoding.json; checked_page.py derives the single record itself.

* An encoding whose .l4 files quote deposited text with `-- src:` lines: its sources are the records of the quoted
  files.  `matches_text_read_on` is the record's `read_on`, only when every quoted line is found in the committed file
  and the words hash in the record is the hash of the committed bytes.  It says which reading of the source the
  quotations match; it is not the day on which anyone compared them.
* Otherwise, a subject with exactly one record: that record, with no `matches_text_read_on`, because no line of
  the encoding was looked for in it.
* Otherwise: nothing.

Which text a quotation is from is decided as check.sh decides it (`quotes` in that script).
It moves no encoding's `version`, and it changes no other key of an encoding.json.
"""
import argparse
import collections
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
import checked_as_at as C       # noqa: E402
import linked as L              # noqa: E402
import report as R              # noqa: E402

ID = r'(?:([A-Za-z][A-Za-z0-9_.-]*):)?'
QUOTE = re.compile(r'--[ \t]*src:' + ID + r'([0-9]+)(?:-([0-9]+))?[ \t]*\|')
SPACES = re.compile('[\u00a0\u2000-\u200a\u202f\u205f\u3000]')
UNSEEN = re.compile('[\u200b\u200d-\u200f\u202a-\u202e\u2066-\u2069\ufeff]')
ALNUM2 = re.compile(r'^[A-Za-z0-9]{2}$')


def squeeze(s):
    s = UNSEEN.sub('', SPACES.sub(' ', s))
    return re.sub(r'[ \t\r]+', ' ', s).strip(' ')


def read_lines(path):
    with open(path, 'rb') as fh:
        lines = fh.read().decode('utf-8', 'surrogateescape').split('\n')
    return lines[:-1] if lines and lines[-1] == '' else lines


def holds(whole, part, cut):
    """Is `part` in `whole`, without cutting a word or a number at either end?  After a cut mark the end may be anywhere."""
    i = whole.find(part)
    while i >= 0:
        before = whole[max(i - 1, 0):i] + part[:1]
        after = part[-1:] + whole[i + len(part):i + len(part) + 1]
        if not ALNUM2.match(before) and (cut or not ALNUM2.match(after)):
            return True
        i = whole.find(part, i + 1)
    return False


class Text:
    def __init__(self, path):
        self.path = path
        self.base = os.path.basename(path)
        self.lines = [squeeze(x) for x in read_lines(path)]
        self.excerpt = 'excerpt' in self.base
        self.whole = ' '.join(self.lines) if self.excerpt else None

    def fits(self, q):
        first, last, words = q
        cut = bool(re.search(r' *(\.\.\.|…)$', words))
        words = re.sub(r' *(\.\.\.|…)$', '', words)
        if not words:
            return False
        if self.excerpt:
            return holds(self.whole, words, cut)
        if first < 1 or first > last or last > len(self.lines):
            return False
        return holds(squeeze(' '.join(self.lines[first - 1:last])), words, cut)


def texts_of(root, subject):
    found = []
    for sub in ('registers', 'source'):
        for dirpath, _, names in os.walk(os.path.join(root, subject, sub)):
            found += [os.path.join(dirpath, n) for n in names
                      if n.endswith(('.txt', '.wiki', '.md')) and n != 'README.md']
    return sorted(found)


def quote_groups(folder):
    """-> {(l4 file name, id): [(first, last, words)]} for the .l4 files directly in an encoding's folder."""
    groups = collections.OrderedDict()
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if not name.endswith('.l4') or not os.path.isfile(path):
            continue
        for line in read_lines(path):
            m = QUOTE.search(line)
            if m:
                first = int(m.group(2))
                last = int(m.group(3) or m.group(2))
                groups.setdefault((name, m.group(1) or ''), []).append((first, last, squeeze(line[m.end():])))
    return groups


def assign(groups, texts):
    """-> (used, unmatched): used maps a text's path to True when every line quoted from it is there."""
    used = collections.OrderedDict()
    unmatched = 0
    for (_, ident), quotes in groups.items():
        best, fewest = None, len(quotes)
        for round_ in (1, 2, 3):
            for t in texts:
                if not fewest:
                    break
                named = bool(ident) and t.base.startswith(ident + '.')
                if (round_ == 1) != named or (round_ == 2) != (not named and t.path in used):
                    continue
                n = 0
                for q in quotes:
                    n += not t.fits(q)
                    if n >= fewest:
                        break
                if n < fewest:
                    fewest, best = n, t
        if best is None or (2 * fewest > len(quotes) and not (ident and best.base.startswith(ident + '.'))):
            unmatched += 1
            continue
        used[best.path] = used.get(best.path, True) and fewest == 0
    return used, unmatched


class Tree:
    def __init__(self, root):
        self.root = root
        self.records = C.Records(root)
        files = self.records.files()
        self.encodings = sorted(f for f in files if f.startswith('subjects/') and f.endswith('/encoding.json')
                                and '/encodings/' in f)
        by_subject = collections.defaultdict(list)
        for f in sorted(files):
            if not f.startswith('subjects/'):
                continue
            if f.endswith('.meta.json'):
                by_subject[R.subject_of(f)].append(f)
            elif f.endswith('/source-bundle.json'):
                try:
                    docs = R.read_json_object(root, f).get('documents') or []
                except ValueError:
                    docs = []
                by_subject[R.subject_of(f)] += [f'{f}#{d.get("id")}' for d in docs if isinstance(d, dict)]
        self.by_subject = by_subject
        self._texts = {}

    def text(self, path):
        if path not in self._texts:
            self._texts[path] = Text(path)
        return self._texts[path]

    def record_of(self, text_path):
        """The record beside a text file: the same stem, else the one record there that names the file."""
        rel = os.path.relpath(text_path, self.root).replace(os.sep, '/')
        files = self.records.files()
        stem = rel.rsplit('.', 1)[0] + '.meta.json'
        if stem in files:
            return stem
        folder, base = rel.rsplit('/', 1)
        named = []
        for f in files:
            if f.endswith('.meta.json') and f.rsplit('/', 1)[0] == folder:
                try:
                    r = R.read_json_object(self.root, f)
                except ValueError:
                    continue
                names = [r.get('text_file'), r.get('file'), R.get(r, 'words.text_file')]
                if base in [os.path.basename(n) for n in names if isinstance(n, str)]:
                    named.append(f)
        return named[0] if len(named) == 1 else None

    def recorded_hash(self, ref):
        """The words hash a record states, as 64 lowercase hexadecimal digits, or None."""
        m = self.records.get(ref)
        if not m or m['words'][0] != 'ok':
            return None
        path, _, doc_id = ref.partition('#')
        data = R.read_json_object(self.root, path)
        if doc_id:
            data = {'text_sha256': R.get(data, 'assembled.sha256')}
        for v in R.values_at(data, m['words'][2]):
            if R.is_hash(v):
                return v.strip().lower().removeprefix('sha256:')
        return None

    def text_beside(self, ref):
        """The text file of a record, for the hash comparison, or None."""
        path, _, doc_id = ref.partition('#')
        if doc_id:
            return None
        r = R.read_json_object(self.root, path)
        folder = os.path.dirname(path)
        names = [r.get('text_file'), r.get('file'), R.get(r, 'words.text_file'), R.get(r, 'text.file')]
        names = [n for n in names if isinstance(n, str)]
        names.append(os.path.basename(path)[:-len('.meta.json')] + '.txt')
        for n in names:
            full = os.path.join(self.root, folder, n)
            if os.path.isfile(full):
                return full
        return None

    def hash_state(self, ref, text_path):
        """-> 'ok' | 'crlf' (only with CRLF line endings) | 'mismatch' | 'none' (no hash, or no text to compare)."""
        want = self.recorded_hash(ref)
        if not want or not text_path:
            return 'none'
        with open(text_path, 'rb') as fh:
            body = fh.read()
        if hashlib.sha256(body).hexdigest() == want:
            return 'ok'
        crlf = body.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
        return 'crlf' if hashlib.sha256(crlf).hexdigest() == want else 'mismatch'

    def derive(self, encoding, data):
        """-> (entries or None, why).  `why` is a key of the counts, saying how the entries were found or why not."""
        folder = os.path.join(self.root, os.path.dirname(encoding))
        subject = R.subject_of(encoding)
        groups = quote_groups(folder)
        if not groups:
            refs = self.by_subject.get(subject, [])
            if len(refs) != 1:
                return None, 'no quote lines, no record' if not refs else 'no quote lines, several records'
            entry = {'record': refs[0]}
            sha = self.recorded_hash(refs[0])
            if sha:
                entry['sha256'] = sha
            return [entry], 'single record'
        paths = texts_of(self.root, subject)
        for other in data.get('quoted_subjects') or []:
            paths += texts_of(self.root, other)
        used, unmatched = assign(groups, [self.text(p) for p in paths])
        # Quote lines from a linked source are in no file here.  They count only through the encoder's recorded
        # comparison, which is void once a quote line changes.
        compared = L.compared_records(self.root, os.path.dirname(encoding), data)
        if not compared and (unmatched or not used):
            return None, 'a quotation is in no deposited text'
        entries = []
        for ref, sha in compared.items():
            m = self.records.get(ref)
            entry = {'record': ref, 'sha256': sha}
            read_on = C.facts_of(m)['read_on'] if m else None
            if read_on:
                entry['matches_text_read_on'] = read_on
            entries.append(entry)
        for text_path, all_there in used.items():
            ref = self.record_of(text_path)
            if not ref:
                return None, 'a quoted text has no record'
            entry = {'record': ref}
            sha = self.recorded_hash(ref)
            if sha:
                entry['sha256'] = sha
            m = self.records.get(ref)
            read_on = C.facts_of(m)['read_on'] if m else None
            if all_there and read_on and self.hash_state(ref, text_path) == 'ok':
                entry['matches_text_read_on'] = read_on
            entries.append(entry)
        return sorted(entries, key=lambda e: e['record']), 'quoted texts'


# ---------------------------------------------------------------- writing one key without reformatting the file
def top_members(text):
    """-> {key: (start of value, end of value)} for the top-level members of a JSON object, and the end of the last."""
    dec = json.JSONDecoder()
    ws = re.compile(r'[ \t\r\n]*')
    skip = lambda i: ws.match(text, i).end()
    i = skip(0)
    if text[i] != '{':
        raise ValueError('not a JSON object')
    i = skip(i + 1)
    members, last = {}, None
    while text[i] != '}':
        key, i = dec.raw_decode(text, i)
        i = skip(skip(i) + 1)                       # past the colon
        _, end = dec.raw_decode(text, i)
        members[key] = (i, end)
        last = end
        i = skip(end)
        if text[i] == ',':
            i = skip(i + 1)
    return members, last


def set_key(text, key, value):
    """The JSON text with one top-level key set; every other byte is as it was."""
    members, last = top_members(text)
    body = json.dumps(value, ensure_ascii=False, indent=2).replace('\n', '\n  ')
    if key in members:
        a, b = members[key]
        return text if json.loads(text[a:b]) == value else text[:a] + body + text[b:]
    return text[:last] + f',\n  "{key}": {body}' + text[last:]


def drop_key(text, key):
    """The JSON text without one top-level key, which must not be the first."""
    members, _ = top_members(text)
    if key not in members:
        return text
    before = [end for k, (_, end) in members.items() if end < members[key][0]]
    return text[:max(before)] + text[members[key][1]:]


def read_text(path):
    with open(path, 'rb') as fh:
        return fh.read().decode('utf-8')


def write_text(path, text):
    with open(path, 'wb') as fh:
        fh.write(text.encode('utf-8'))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', default='.')
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args(argv)
    tree = Tree(a.root)
    why = collections.Counter()
    hashes = collections.defaultdict(set)
    matched = changed = 0
    for enc in tree.encodings:
        full = os.path.join(a.root, enc)
        text = read_text(full)
        data = json.loads(text)
        entries, how = tree.derive(enc, data)
        why[how] += 1
        if entries is None:
            continue
        matched += all('matches_text_read_on' in e for e in entries)
        for e in entries:
            ref = e['record']
            path = tree.text_beside(ref)
            state = tree.hash_state(ref, path)
            hashes[state].add(ref)
        if how != 'quoted texts':          # a single record is derived by checked_page.py when it is needed
            continue
        new = set_key(text, 'source_records', entries)
        if new != text:
            changed += 1
            if a.write:
                write_text(full, new)
    print(f'{len(tree.encodings)} encodings')
    for k, v in sorted(why.items()):
        print(f'  {v:5}  {k}')
    print(f'  {matched:5}  with matches_text_read_on on every source')
    print(f'sources whose record hash is the committed bytes: {len(hashes["ok"])}; only with CRLF line endings: '
          f'{len(hashes["crlf"])}; neither: {len(hashes["mismatch"])}; no hash or no text to compare: {len(hashes["none"])}')
    for state in ('crlf', 'mismatch'):
        for ref in sorted(hashes[state]):
            print(f'  {state}: {ref}')
    print(f'{changed} encoding.json ' + ('written' if a.write else 'would change'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
