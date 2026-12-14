"""compare.py: compare the #TRACE outcomes of an `unstable` source file with those of its `main` twin.

The source runs on an unstable `l4` (the one on PATH, or $L4), the twin on each main build you name,
from the cache that fetch-main-l4.sh fills (${XDG_CACHE_HOME:-$HOME/.cache}/l4-main/<build>/l4).
Two results count as the same outcome when both are FULFILLED, both name a BREACH, and the same
(party, modal, step) clauses are open, counted with multiplicity. Layout, parentheses, day
numbers and the twin's pattern variable names are ignored; the clause list is what a reader acts on.

check.sh does not do this: a #TRACE prints no assertion line, so the counts it compares never move
when a trace's outcome does.

Usage, from this folder (the one that holds `unstable/`):

    python3 -I compare.py unstable/iskandar-para35.l4 iskandar-para35.l4 112 115
    python3 -I compare.py unstable/part7-act.l4 part7-act.l4 112 115

that is, `python3 -I compare.py SOURCE TWIN BUILD ...`. A main build must already be in the cache:
`./fetch-main-l4.sh 112` puts build 112 there and prints its path. For each build it prints how many
traces gave the same outcome, and shows the first 300 characters of each side for any that did not.
It exits 1 unless there is at least one trace and every trace gave the same outcome on every build named.
"""
import collections, os, re, subprocess, sys

CACHE = os.path.join(os.environ.get('XDG_CACHE_HOME') or os.path.expanduser('~/.cache'), 'l4-main')

def results(binary, path):
    # JL4_LIBRARY_PATH stays unset: the standard library is compiled into each build and matches it.
    env = {k: v for k, v in os.environ.items() if k != 'JL4_LIBRARY_PATH'}
    out = subprocess.run([binary, 'run', path], capture_output=True, text=True, env=env).stdout
    res = []
    for b in re.split(r'\n(?=Evaluation\[\d+\])', out):
        if not b.startswith('Evaluation['):
            continue
        r = b.split('Result:', 1)[1] if 'Result:' in b else b
        res.append(re.sub(r'\s+', ' ', r.split('\nTrace:')[0].replace('(', ' ').replace(')', ' ')).strip())
    return res

def key(r):
    c = collections.Counter(re.findall(r'PARTY (`[^`]+`|\w+) (MUST|MAY|SHANT) (`[^`]+`|\w+)', r))
    return ('BREACH' in r, r == 'FULFILLED', tuple(sorted(c.items())))

if len(sys.argv) < 4:
    sys.exit(__doc__)
src, twin, builds = sys.argv[1], sys.argv[2], sys.argv[3:]
bad = False
a = results(os.environ.get('L4', 'l4'), src)
for b in builds:
    m = results(os.path.join(CACHE, b, 'l4'), twin)
    same = sum(key(x) == key(y) for x, y in zip(a, m))
    print(f'{twin} build {b}: {len(a)} unstable, {len(m)} main, {same} same outcome')
    bad = bad or not (len(a) > 0 and len(a) == len(m) == same)
    for i, (x, y) in enumerate(zip(a, m)):
        if key(x) != key(y):
            print(f'   [{i}] unstable: {x[:300]}\n       main:     {y[:300]}')
sys.exit(1 if bad else 0)
