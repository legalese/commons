#!/usr/bin/env python3
"""Run a module of #TRACE directives with an l4 binary and compare each printed result with the `-- expect:` lines under it.

  L4=/path/to/l4 python3 -I traces.py clc-tests-traces.l4
  L4=/path/to/l4 python3 -I traces.py tests-independent.l4 22

A #TRACE prints FULFILLED, a breach, or the obligation still owed, and prints no assertion line, so check.sh counts nothing for it.
This script is the check for those results.  An expect line is
  -- expect: FULFILLED          the whole printed result is exactly FULFILLED
  -- expect: not FULFILLED      the printed result is anything but exactly FULFILLED
  -- expect: has "text"         the printed result contains text
  -- expect: lacks "text"       the printed result does not contain text
Run it with each l4 build the encoding is checked with: the printing differs in layout between builds, so a `has` text is one that appears on one line of the result.
The optional second argument is the number of expectations that are EXPECTED not to be met (a file whose disagreements are recorded as forks, NOTES.md section 15):
the run then exits 0 when exactly that many are unmet, and prints the lines that are.
An instalment act carries the day it is paid, and the clock of the trace (`AT (Day ...)`) is the day the rule is re-armed from: the two must be the same day, or a backdated instalment would re-arm the window past the date specified (NOTES.md, F-INSTALMENTS).
So every event line that names an instalment act is checked: the date written in the act and the date written after `AT` must be the same, and a line where they differ is reported and counts as not met.
Exit status: 0 when every trace met every expectation (or exactly the expected number were unmet), 1 otherwise, 2 when the module could not be run.
"""
import os, re, subprocess, sys

def main():
    if len(sys.argv) not in (2, 3):
        print(__doc__); return 2
    path = sys.argv[1]
    expected_unmet = int(sys.argv[2]) if len(sys.argv) == 3 else 0
    l4 = os.environ.get("L4", "l4")
    src = open(path, encoding="utf-8").read().split("\n")
    # trace start lines (1-based) and the expectations that follow each one
    traces = {}
    i = 0
    while i < len(src):
        if src[i].startswith("#TRACE"):
            start = i + 1
            j = i + 1
            exp = []
            while j < len(src) and (src[j].startswith(" ") or src[j].startswith("--") or src[j] == ""):
                m = re.match(r"-- expect: (.*)$", src[j])
                if m:
                    exp.append(m.group(1).strip())
                elif src[j].startswith("--") or src[j] == "":
                    if exp and src[j] == "":
                        break
                j += 1
            traces[start] = exp
            i = j
        else:
            i += 1
    r = subprocess.run([l4, "run", os.path.basename(path)], cwd=os.path.dirname(os.path.abspath(path)),
                       capture_output=True, text=True)
    out = r.stdout + r.stderr
    blocks = re.split(r"\nEvaluation\[\d+\] @ ", "\n" + out)[1:]
    results = {}
    for b in blocks:
        m = re.match(r"[^:\n]+:(\d+):", b)
        if not m:
            continue
        line = int(m.group(1))
        mm = re.search(r"\nResult:\n(.*?)\n\n", b, re.S)
        results[line] = (mm.group(1) if mm else "")
    bad = 0
    for n, l in enumerate(src, 1):
        if l.lstrip().startswith("PARTY") and "instalment" in l and " AT (Day " in l:
            act_days = re.findall(r"\(Date (\d+ \d+ \d+)\)", l.split(" AT (Day ")[0])
            at_days = re.findall(r"\(Date (\d+ \d+ \d+)\)", l.split(" AT (Day ")[1])
            if act_days and at_days and act_days[-1] != at_days[0]:
                print(f"{path}:{n}: the instalment is dated {act_days[-1]} and its AT is {at_days[0]}: they must be the same day"); bad += 1
    for line, exp in sorted(traces.items()):
        got = results.get(line)
        if got is None:
            print(f"{path}:{line}: no result printed for this #TRACE"); bad += 1; continue
        flat = re.sub(r"\s+", " ", got).strip()
        for e in exp:
            if e == "FULFILLED":
                ok = flat == "FULFILLED"
            elif e == "not FULFILLED":
                ok = flat != "FULFILLED"
            elif e.startswith("has "):
                ok = e[4:].strip().strip('"') in flat
            elif e.startswith("lacks "):
                ok = e[6:].strip().strip('"') not in flat
            else:
                print(f"{path}:{line}: cannot read expectation: {e}"); bad += 1; continue
            if not ok:
                print(f"{path}:{line}: expected {e} ; got: {flat[:300]}"); bad += 1
        if not exp:
            print(f"{path}:{line}: no `-- expect:` line under this #TRACE"); bad += 1
    n_exp = sum(len(v) for v in traces.values())
    note = f", {expected_unmet} expected unmet" if expected_unmet else ""
    print(f"traces: {len(traces)} #TRACE directives, {n_exp} expectations, {bad} not met{note} ({os.path.basename(l4)})")
    return 0 if bad == expected_unmet else 1

sys.exit(main())
