#!/usr/bin/env python3
"""Run one build of l4 over every module of every encoding, and compare two such runs.

This is the run that a pull request raising a pin in pinned-builds shows (see that file).

  sweep-build.py run TREE L4 OUTDIR [JOBS]
      Run `l4 check` on every top-level .l4 file of every folder under TREE/subjects that has an encoding.json,
      and keep, for each file, the diagnostics by severity and code.
      It can be stopped and started again: a file that has a result in OUTDIR is not run again.
      Leave JL4_LIBRARY_PATH unset; this script unsets it for the runs.
  sweep-build.py compare OLDDIR NEWDIR
      Say, for each encoding, which diagnostics the new build prints that the old one did not, and the totals.
      It prints Markdown, for the pull request.

`l4 check` prints the same warnings and errors as `l4 run` does for a file's own diagnostics, but it does not run the
#ASSERTs, so this sweep does not say anything about assertions: check.sh does, on the encodings a pull request touches.
"""
import hashlib, json, os, re, subprocess, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

BLOCK = re.compile(r'^File:\s+(\S+)\n(?:.*\n)*?\s+Range:\s+(\d+):(\d+)-(\d+):(\d+)\n(?:.*\n)*?'
                   r'\s+Severity:\s+DiagnosticSeverity_(\w+)\n\s+Code:\s+(\S*)', re.M)


def rows(tree):
    found = []
    for dirpath, dirnames, filenames in os.walk(os.path.join(tree, 'subjects')):
        if 'encoding.json' in filenames and '/encodings/' in dirpath + '/':
            found.append(dirpath)
            dirnames[:] = []
    return sorted(found)


def run_one(l4, tree, out, row, module):
    key = hashlib.sha1((row + '/' + module).encode()).hexdigest()
    path = os.path.join(out, key + '.json')
    if os.path.exists(path):
        return
    env = {k: v for k, v in os.environ.items() if k != 'JL4_LIBRARY_PATH'}
    started = time.time()
    try:
        p = subprocess.run([l4, 'check', module], cwd=row, env=env, capture_output=True, text=True, timeout=900)
        text, rc = p.stdout + '\n' + p.stderr, p.returncode
    except subprocess.TimeoutExpired:
        text, rc = '', 'timeout'
    seen = defaultdict(set)
    for m in BLOCK.finditer(text):
        file, a, b, c, d, severity, code = m.groups()
        seen[(file, code, severity)].add((int(a), int(b), int(c), int(d)))
    result = {'row': os.path.relpath(row, tree), 'module': module, 'rc': rc, 'seconds': round(time.time() - started, 1),
              'diagnostics': [{'file': k[0], 'code': k[1], 'severity': k[2], 'count': len(v)} for k, v in sorted(seen.items())]}
    if rc not in (0, 1) and not seen:
        result['tail'] = text[-600:]
    with open(path + '.tmp', 'w') as f:
        json.dump(result, f)
    os.replace(path + '.tmp', path)


def run(tree, l4, out, jobs):
    os.makedirs(out, exist_ok=True)
    work = [(r, f) for r in rows(tree) for f in sorted(os.listdir(r)) if f.endswith('.l4') and os.path.isfile(os.path.join(r, f))]
    print(f'{len(rows(tree))} encodings, {len(work)} modules', flush=True)
    done = 0
    with ThreadPoolExecutor(jobs) as pool:
        for _ in pool.map(lambda item: run_one(l4, tree, out, *item), work):
            done += 1
            if done % 500 == 0:
                print(f'{done}/{len(work)} {time.strftime("%H:%M:%S")}', flush=True)
    print('DONE', len(work), flush=True)


def load(directory):
    """{(row, module): Counter of (severity, code) for diagnostics in the module's own file}, and the modules that did not finish:
    a time-out, or an exit status other than 0 and 1 (a crash prints no diagnostics, and must not read as an improvement)."""
    counts, unfinished = {}, []
    for name in os.listdir(directory):
        if not name.endswith('.json'):
            continue
        r = json.load(open(os.path.join(directory, name)))
        own = Counter()
        for d in r['diagnostics']:
            if d['file'] == r['module'] and d['severity'] in ('Warning', 'Error'):
                own[(d['severity'], d['code'])] += d['count']
        counts[(r['row'], r['module'])] = own
        if r['rc'] not in (0, 1):
            unfinished.append((r['row'], r['module'], r['rc']))
    return counts, unfinished


def compare(old_dir, new_dir):
    old, old_unfinished = load(old_dir)
    new, new_unfinished = load(new_dir)
    added = defaultdict(Counter)
    removed = defaultdict(Counter)
    for key in sorted(set(old) | set(new)):
        a, b = old.get(key, Counter()), new.get(key, Counter())
        for kind in set(a) | set(b):
            if b[kind] > a[kind]:
                added[key[0]][kind] += b[kind] - a[kind]
            elif a[kind] > b[kind]:
                removed[key[0]][kind] += a[kind] - b[kind]
    total = Counter()
    for c in added.values():
        total.update(c)
    print(f'Modules compared: {len(set(old) & set(new))} (old {len(old)}, new {len(new)}).')
    print(f'Encodings with a diagnostic that the new build prints and the old one does not: {len(added)}.')
    print(f'Encodings with a diagnostic that the old build printed and the new one does not: {len(removed)}.')
    print()
    print('| diagnostic | added | encodings |')
    print('| --- | ---: | ---: |')
    for kind, n in sorted(total.items(), key=lambda kv: -kv[1]):
        e = sum(1 for c in added.values() if c[kind])
        print(f'| {kind[0]} {kind[1]} | {n} | {e} |')
    print()
    print('| encoding | added |')
    print('| --- | --- |')
    for row in sorted(added, key=lambda r: -sum(added[r].values())):
        what = ', '.join(f'{n} {k[1]}' for k, n in sorted(added[row].items()))
        print(f'| {row} | {what} |')
    for label, lst in (('old', old_unfinished), ('new', new_unfinished)):
        if lst:
            print(f'\nModules that did not finish in the {label} run (time-out or crash): {len(lst)}')
            for row, module, rc in sorted(lst)[:40]:
                print(f'- {row}/{module} ({rc})')


if __name__ == '__main__':
    argv = sys.argv[1:]
    if len(argv) >= 4 and argv[0] == 'run':
        run(argv[1], argv[2], argv[3], int(argv[4]) if len(argv) > 4 else 6)
    elif len(argv) == 3 and argv[0] == 'compare':
        compare(argv[1], argv[2])
    else:
        sys.exit(__doc__)
