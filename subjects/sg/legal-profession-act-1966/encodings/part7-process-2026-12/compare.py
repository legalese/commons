"""compare.py: compare the #TRACE outcomes of an `unstable` source file with those of its `main` twin.

The source runs on an unstable `l4` (the one on PATH, or $L4), the twin on each main build you name,
from the cache that fetch-main-l4.sh fills (${XDG_CACHE_HOME:-$HOME/.cache}/l4-main/<build>/l4).
Two results count as the same outcome when both are FULFILLED, both name a BREACH, and the same
(party, modal, step) clauses are open, counted with multiplicity. Layout, parentheses, day
numbers and the twin's pattern variable names are ignored; the clause list is what a reader acts on.

One display difference is allowed, and nothing wider. twin.py turns `EVERY applicant IN xs ...` into a
rule that recurses down the list, and a build of `main` prints a permission that has not been used yet
as `PARTY applicant MAY ...` (the list variable) where the unstable build prints the party it belongs to.
So a clause on the main side whose party is a bare lower-case identifier (not a backticked name) matches
an unstable clause with the same modal and the same step, whichever party that is. Every such clause is
counted and reported. Once an event follows, main prints the named parties again. The limit: for a trace
that needs the rule, this script checks the count, the modal and the step of those clauses and NOT which
party holds them. check-display.sh covers that, with probe traces that have an event after the point at
which main prints the variable. Any other difference is a difference.

check.sh does not do this comparison: a #TRACE prints no assertion line, so the counts it compares never
move when a trace's outcome does.

Usage, from this folder (the one that holds `unstable/`):

    python3 -I compare.py unstable/iskandar-para35.l4 iskandar-para35.l4 112 115
    python3 -I compare.py unstable/part7-act.l4 part7-act.l4 112 115

that is, `python3 -I compare.py SOURCE TWIN BUILD ...`. A main build must already be in the cache:
`./fetch-main-l4.sh 112` puts build 112 there and prints its path. For each build it prints how many
traces gave the same outcome and how many clauses needed the display rule, and shows the first 300
characters of each side for any trace that did not agree. It exits 1 unless there is at least one trace
and every trace gave the same outcome on every build named.
"""
import collections, os, re, subprocess, sys

CACHE = os.path.join(os.environ.get('XDG_CACHE_HOME') or os.path.expanduser('~/.cache'), 'l4-main')
CLAUSE = re.compile(r'PARTY (`[^`]+`|\w+) (MUST|MAY|SHANT) (`[^`]+`|\w+)')
BARE = re.compile(r"[a-z_][A-Za-z0-9_']*")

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

def outcome_same(unstable, main):
    """(same, n): whether the two printed results have the same outcome, and how many main-side clauses
    needed the display rule to match (a bare lower-case party matches any party with the same modal and step)."""
    if ('BREACH' in unstable) != ('BREACH' in main) or (unstable == 'FULFILLED') != (main == 'FULFILLED'):
        return False, 0
    cu, cm = collections.Counter(CLAUSE.findall(unstable)), collections.Counter(CLAUSE.findall(main))
    left_u, left_m = cu - cm, cm - cu
    if not all(BARE.fullmatch(party) for (party, _, _) in left_m):
        return False, 0
    need_u, need_m = collections.Counter(), collections.Counter()
    for (_, modal, step), n in left_u.items():
        need_u[(modal, step)] += n
    for (_, modal, step), n in left_m.items():
        need_m[(modal, step)] += n
    if need_u != need_m:
        return False, 0
    return True, sum(need_m.values())

if __name__ == '__main__':
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    src, twin, builds = sys.argv[1], sys.argv[2], sys.argv[3:]
    bad = False
    a = results(os.environ.get('L4', 'l4'), src)
    for b in builds:
        m = results(os.path.join(CACHE, b, 'l4'), twin)
        verdicts = [outcome_same(x, y) for x, y in zip(a, m)]
        same = sum(ok for ok, _ in verdicts)
        needed = sum(n for ok, n in verdicts if ok)
        via = sum(1 for ok, n in verdicts if ok and n)
        print(f'{twin} build {b}: {len(a)} unstable, {len(m)} main, {same} same outcome'
              f' ({needed} clause(s) in {via} trace(s) matched through the display rule)')
        bad = bad or not (len(a) > 0 and len(a) == len(m) == same)
        for i, (x, y) in enumerate(zip(a, m)):
            if not verdicts[i][0]:
                print(f'   [{i}] unstable: {x[:300]}\n       main:     {y[:300]}')
    sys.exit(1 if bad else 0)
