#!/usr/bin/env python3
"""Compare the materialised texts with the vendored deposit, source by source.
  python3 -I compare.py <materialised folder> <vendored source-bundle folder>
Classes: identical | footnote-only (the vendored text equals the materialised text plus a trailing 'Fußnote' block) | other."""
import os, sys
mat, ven = sys.argv[1], sys.argv[2]
ident, foot, other = [], [], []
for f in sorted(x for x in os.listdir(mat) if x.endswith(".txt")):
    m = open(os.path.join(mat, f), encoding="utf-8").read()
    v = open(os.path.join(ven, f), encoding="utf-8").read()
    if m == v: ident.append(f)
    else:
        vl = v.split("\n")
        if "Fußnote" in vl and "\n".join(vl[: vl.index("Fußnote")]) + "\n" == m: foot.append(f)
        else: other.append(f)
print(f"identical {len(ident)}; footnote-only {len(foot)} {foot}; other {len(other)} {other}")
sys.exit(1 if other else 0)
