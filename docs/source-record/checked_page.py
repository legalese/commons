#!/usr/bin/env python3
"""Generate `text_checked_as_at` in each encoding.json that has `source_records`, and subjects/CHECKED-AS-AT.md.

An encoding with no `source_records` rests, for the page, on what derive_sources.py derives for a single record, or else
on all of its subject's records; nothing is written into its encoding.json.

  python3 -I docs/source-record/checked_page.py --write [--root DIR]     write both
  python3 -I docs/source-record/checked_page.py --check [--root DIR]     exit 3 if either differs from what --write would give

The output depends on the files of the tree and on the git history of the .l4 files: no day of running, no age in days.
It needs the whole history, so it stops in a shallow clone.  --check exits 0 with a notice where the page does not exist, 3 when something is out of date, and 2 when it
cannot run.
"""
import argparse
import collections
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
import checked_as_at as C       # noqa: E402
import derive_sources as D      # noqa: E402
import l4_history as H          # noqa: E402
import linked as L              # noqa: E402
import report as R              # noqa: E402

PAGE = 'subjects/CHECKED-AS-AT.md'
REGENERATE = 'python3 -I docs/source-record/checked_page.py --write'
EDITIONS_MAX = 200
URL = re.compile(r'https?://[^\s|)>\]"\']+')
# Two hosts that are not written into a generated line, with or without a scheme.
HOSTS = re.compile('|'.join(re.escape(h) for h in ('sso.' + 'agc.gov.sg', 'legislation.' + 'gov.uk')))


def cell(text):
    """One table cell: one line, no address, no unescaped bar."""
    text = HOSTS.sub('(register)', URL.sub('(url)', ' '.join(str(text).split())))
    return text.replace('\\', '\\\\').replace('|', '\\|').replace('<', '&lt;').replace('`', "'")


def short(path):
    return path.removeprefix('subjects/')


def editions_of(data):
    v = data.get('versions_encoded')
    if isinstance(v, str):
        v = [v]
    if isinstance(v, list) and v and all(isinstance(x, str) for x in v):
        text = '; '.join(v)
    else:
        text = data.get('edition_encoded')
        text = text if isinstance(text, str) else ''
    if not text.strip():
        return 'not recorded'
    text = cell(text)
    return text if len(text) <= EDITIONS_MAX else text[:EDITIONS_MAX].rstrip(' \\') + '…'


Row = collections.namedtuple('Row', 'encoding form day earliest source sources first_day refs result text data')


def rests_on(tree, enc, data, first_day):
    """-> (result for text_checked_as_at or None, the records the encoding rests on)."""
    entries = data.get('source_records') or []
    # A linked source's quotations were compared only if the encoder's comparison still stands.  So were those of a
    # record that comparison names and that is linked no longer, unless its text is now stored with the recorded bytes.
    compared = None
    named = L.named_records(data)
    for i, e in enumerate(entries):
        m = tree.records.get(e['record'])
        linked = m and m.get('linked')
        if 'matches_text_read_on' in e and (linked or e['record'] in named):
            if compared is None:
                compared = L.compared_records(tree.root, os.path.dirname(enc), data)
            ref = e['record']
            stored = m and not linked and tree.hash_state(ref, tree.text_beside(ref)) == 'ok'
            if ref not in compared and not stored:
                entries = entries[:i] + [{k: v for k, v in e.items() if k != 'matches_text_read_on'}] + entries[i + 1:]
    entries = [e if 'matches_text_read_on' not in e or e.get('sha256') == tree.recorded_hash(e['record'])
               else {k: v for k, v in e.items() if k != 'matches_text_read_on'} for e in entries]
    result = C.checked_as_at(entries, tree.records, first_day)
    if entries:
        return result, [e['record'] for e in entries]
    # With none written: the single record derive_sources.py derives, else every record of the subject.
    return result, tree.by_subject.get(R.subject_of(enc), [])


def replies(root, history):
    """-> (one Row for each encoding, the tree).  `sources` are the records that give the day; `refs` those counted."""
    tree = D.Tree(root)
    rows = []
    for enc in tree.encodings:
        text = D.read_text(os.path.join(root, enc))
        data = D.json.loads(text)
        folder = os.path.dirname(enc)
        first_day, l4_day = history.of_folder(root, folder)
        result, refs = rests_on(tree, enc, data, first_day)
        form, day, source, earliest = C.form_of(result, refs, tree.records, l4_day, folder)
        if form == 2:
            refs = C.counted_for_form_2(refs, folder)
        sources = [source] if source else []
        if form == 1:
            sources = [e['record'] for e in data['source_records']
                       if C.reach(C.facts_of(tree.records.get(e['record'])), e.get('matches_text_read_on')) == day]
        rows.append(Row(enc, form, day, earliest, source, sources, first_day, refs, result, text, data))
    return rows, tree


def build(root, history):
    """-> {path: new text} for the page and every encoding.json that should differ, and the page's text."""
    rows, tree = replies(root, history)
    family = collections.defaultdict(dict)
    for r in rows:
        family[R.subject_of(r.encoding)][os.path.basename(os.path.dirname(r.encoding))] = r.data
    changed, lines = {}, []
    counts = collections.Counter()
    own_comparison = False
    for r in rows:
        enc, text, data, result, form, day, source, refs = r.encoding, r.text, r.data, r.result, r.form, r.day, r.source, r.refs
        new = D.drop_key(text, 'text_checked_as_at') if result is None else D.set_key(text, 'text_checked_as_at', result)
        if new != text:
            changed[enc] = new
        counts[f'form {form}'] += 1
        own_comparison |= form == 1 and any((tree.records.get(s) or {}).get('linked') for s in r.sources)
        counts['form 2, earliest'] += r.earliest
        subject, name = R.subject_of(enc), os.path.basename(os.path.dirname(enc))
        siblings = family[subject]
        among = editions = ''
        if len(siblings) > 1:
            editions = editions_of(data)
            if isinstance(data.get('continues'), str):
                among = 'continues ' + data['continues']
            else:
                later = sorted(n for n, d in siblings.items() if d.get('continues') == name)
                equals = sorted(n for n, d in siblings.items() if n != name and n not in later and d.get('continues') != name)
                parts = (['continued by ' + ', '.join(later)] if later else []) + (['equal with ' + ', '.join(equals)] if equals else [])
                among = '; '.join(parts)
        source_cell = source.removeprefix(subject + '/') if source else ''
        row = [cell(short(subject) + '/' + name), cell(C.reply_sentence(form, day, None, earliest=r.earliest)), cell(short(source_cell)), str(len(refs)),
               cell(among), editions]
        lines.append('| ' + ' | '.join(row) + ' |')
    head = [
        '# Text checked as at',
        '',
        f'This page is generated by `docs/source-record/checked_page.py`; edit the records, not this page, and run `{REGENERATE}`.',
        'What the three replies mean is in [`docs/source-record/README.md`](../docs/source-record/README.md), section 7.',
        f'It lists {len(rows)} encodings.',
        f'{counts["form 1"]} have the first reply: their quoted lines were all found in the {"source" if own_comparison else "deposited"} text, which does not check the rules written from them.',
        *(["Where a source is linked and its text is not kept here, the first reply rests on the encoder's own comparison, "
           'which no check in this repository has repeated.'] if own_comparison else []),
        f'For {counts["form 2"]} others the reply gives a day the source text was retrieved, and for {counts["form 3"]} we have not established when the text was checked.',
        '"Reply" is what a reply says, without the number of days a reply adds when the day is more than 30 days old.',
        'A day is the earliest among the records counted for that encoding, and an encoding may rest on a text that is not among them.',
        'For some registers a record holds the date a version took effect where a date of currency is looked for, so a date here can be earlier than the day the text was last checked.',
        '"Source" is the record with that day, as a path under the subject, and "Records" is how many are counted.',
        'A reply of retrieval does not count a record kept under another encoding\'s folder.',
        'The last two columns are filled where a subject has more than one encoding; encodings that do not say which continues which are listed as equals.',
        f'An edition statement longer than {EDITIONS_MAX} characters is cut, and its `encoding.json` has the whole of it.',
        '',
        '| Encoding | Reply | Source | Records | Among its siblings | Editions it says it covers |',
        '| --- | --- | --- | --- | --- | --- |',
    ]
    page = '\n'.join(head + lines) + '\n'
    path = os.path.join(root, PAGE)
    if not os.path.isfile(path) or D.read_text(path) != page:
        changed[PAGE] = page
    return changed, counts


def missing_files(root):
    """Tracked inputs that are not on disk, as in a sparse checkout: the output would silently leave them out."""
    try:
        p = subprocess.run(['git', '-C', root, 'ls-files', '-z', '--', 'subjects'], capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return []
    if p.returncode != 0:
        return []
    names = p.stdout.decode('utf-8', 'surrogateescape').split('\0')
    return [n for n in names if n.endswith(('/encoding.json', '.meta.json', '/source-bundle.json'))
            and not os.path.exists(os.path.join(root, n))]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', default='.')
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    a = ap.parse_args(argv)
    if a.check and not os.path.isfile(os.path.join(a.root, PAGE)):
        print(f'Notice: {PAGE} does not exist yet, so there is nothing to check. `{REGENERATE}` writes it.')
        return 0
    if H.shallow(a.root):
        print('checked_page.py: this is a shallow clone, and the replies depend on the whole history of the .l4 files. '
              'Run `git fetch --unshallow` first.', file=sys.stderr)
        return 2
    absent = missing_files(a.root)
    if absent:
        print(f'checked_page.py: {len(absent)} tracked files under subjects/ are not on disk (a sparse checkout?), '
              f'for example {absent[0]}. Run `git sparse-checkout add subjects` first.', file=sys.stderr)
        return 2
    history = H.History(a.root)
    changed, counts = build(a.root, history)
    dirty = history.dirty
    if dirty:
        print(f'Notice: {len(dirty)} .l4 files are not committed, so their encodings are taken to have no day of change; '
              'commit them and run this again.', file=sys.stderr)
    if a.write:
        for path, text in changed.items():
            D.write_text(os.path.join(a.root, path), text)
        print(f'{len(changed)} files written')
        for k, v in sorted(counts.items()):
            print(f'  {v:5}  {k}')
        return 0
    if not changed:
        print('The page and the generated fields are up to date.')
        return 0
    print(f'{len(changed)} files are not what the records give, for example:')
    for path in sorted(changed)[:10]:
        print('  ' + path)
    print('Regenerate them with this command, from the root of the repository, and commit what it writes:')
    print('  ' + REGENERATE)
    return 3


if __name__ == '__main__':
    sys.exit(main())
