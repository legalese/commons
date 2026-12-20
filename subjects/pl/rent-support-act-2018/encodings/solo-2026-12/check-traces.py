#!/usr/bin/env python3
"""Compare each #TRACE outcome of a test module with the key at the end of the `-- EXPECT:` line above it.

usage:  l4 run FILE.l4 > out.txt; python3 -I check-traces.py FILE.l4 out.txt [-v]
        -v also prints, for every checked trace, the key and the start of what the trace ended in

A trace with no `-- EXPECT:` line directly above it is not counted (the older traces of dop-testy-terminy.l4 are read by hand).
Keys, written in square brackets at the end of the EXPECT line:
  [FULFILLED]                              the trace ends FULFILLED
  [OWED: `party` MUST `action`]            the residual obligation starts with that party and action (and is not a breach)
  [NOT-OWED: `party` MUST `action`]        it does not
  [BREACH: `party`]                        the trace ends in a breach by that party
  [NOT-BREACHED]                           the trace does not end in a breach
  [NULLITY]                                an event before the window opens does not count: l4 reports it, or the duty it
                                           was meant to perform is still owed by the same party
Exit status 1 when some trace differs. (Written from the independent test author's `summ_traces.py`, generalised to any file name.)
"""
import re, sys, os

src = open(sys.argv[1], encoding="utf-8").read().split("\n")
out = open(sys.argv[2], encoding="utf-8").read()
base = re.escape(os.path.basename(sys.argv[1]))
blocks = re.split(r"\nEvaluation\[(\d+)\] @ " + base + r":(\d+):(\d+)-(?:(\d+):)?(\d+)\n", out)
res = {}
i = 1
while i < len(blocks):
    res[int(blocks[i + 1])] = blocks[i + 5]
    i += 6

ok = bad = 0
rows = []
for ln, l in enumerate(src, 1):
    if not l.startswith("#TRACE"):
        continue
    j = ln - 2
    while j >= 0 and src[j].strip() == "":
        j -= 1
    if j < 0 or not src[j].startswith("-- EXPECT"):
        continue
    e = src[j]
    key = re.search(r"\[((?:OWED|NOT-OWED|NOT-BREACHED|BREACH|FULFILLED|NULLITY).*?)\]\s*$", e)
    kk = key.group(1) if key else "?"
    body = res.get(ln, "(no result)")
    resbody = body.split("\nNotes:")[0].split("\nTrace:")[0]
    notes = body.split("\nNotes:")[1].split("\nTrace:")[0] if "\nNotes:" in body else ""
    flat = re.sub(r"\s+", " ", resbody.replace("Result:", "").strip())
    verdict = False
    if kk.startswith("FULFILLED"):
        verdict = flat.strip() == "FULFILLED"
    elif kk.startswith("NULLITY"):
        # l4 says so (unstable reports an act before an AFTER window), or the duty the act was meant to
        # perform is still owed by the same party (a PROVIDED guard on the act's day says nothing)
        verdict = "does not count as performance" in notes
        if not verdict:
            for l2 in src[ln:ln + 40]:
                ev = re.match(r"\s+PARTY (`[^`]+`|\S+) DOES (`[^`]+`|\S+)", l2)
                if ev:
                    p2 = ev.group(1).strip("`")
                    verdict = bool(re.search(r"^PARTY (?:`%s`|%s) MUST %s" % (re.escape(p2), re.escape(p2), re.escape(ev.group(2))), flat))
                    break
                if l2.startswith("#") or (l2.strip() and not l2.startswith((" ", "\t"))):
                    break
    elif kk.startswith("NOT-BREACHED"):
        verdict = "DEONTIC BREACHED" not in flat
    elif kk.startswith("NOT-OWED") or kk.startswith("OWED"):
        m = re.match(r"(?:NOT-)?OWED:\s*(`[^`]+`)\s+MUST\s+(`[^`]+`)", kk)
        p2 = m.group(1).strip("`")
        pat = r"^PARTY (?:`%s`|%s) MUST %s" % (re.escape(p2), re.escape(p2), re.escape(m.group(2)))
        hit = bool(re.search(pat, flat)) and not flat.startswith("DEONTIC BREACHED")
        verdict = (not hit) if kk.startswith("NOT-OWED") else hit
    elif kk.startswith("BREACH"):
        p = kk.split(":", 1)[1].strip().strip("`")
        verdict = "DEONTIC BREACHED" in flat and (("BY `%s`" % p) in flat or ("BY %s" % p) in flat)
    rows.append((ln, kk, verdict, flat[:200]))
    ok += bool(verdict)
    bad += not verdict
print("traces with an EXPECT line: %d match, %d differ" % (ok, bad))
for ln, kk, v, flat in rows:
    if "-v" in sys.argv[3:]:
        print("%s line %d | [%s] | %s" % ("ok  " if v else "DIFF", ln, kk[:70], flat[:110]))
    elif not v:
        print("DIFF line %d | expected [%s]\n     got: %s" % (ln, kk, flat))
sys.exit(1 if bad else 0)
