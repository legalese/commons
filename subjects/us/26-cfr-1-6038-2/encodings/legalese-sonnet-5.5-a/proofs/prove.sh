#!/usr/bin/env bash
# Run the solver obligations of 26 CFR 1.6038-2(a) with `l4 prove`, and check each verdict against the one recorded in NOTES.md.
#
#   L4=/path/to/an/l4/with/prove ./proofs/prove.sh
#
# `l4 prove` needs z3 on PATH (or Z3_EXE). It exits 2 when an obligation is refuted and 3 when one is unknown, so this script reads
# the verdict lines and does not go by the exit status. The proofs target `unstable`: they use a section GIVEN, which `main` does not read.
# An IMPORT reaches only the importing file's own folder, so the modules and the proofs file are copied into a fresh directory.
#
# Expected today (2026-12-17, unstable-20261216-c9fac6b): the three date obligations are `unknown` (out of fragment: DATE);
# the two ground witnesses are `decided` (by evaluation: assertion satisfied). Exit 0 only when exactly that is printed.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENC="$(cd "$HERE/.." && pwd)"
L4="${L4:-l4}"
WORK="$(mktemp -d)"
EMPTY_XDG="$(mktemp -d)"
trap 'rm -rf "$WORK" "$EMPTY_XDG"' EXIT
cp "$ENC"/c6038-nouns.l4 "$ENC"/c6038-a.l4 "$HERE"/c6038-proofs.l4 "$WORK"/
out="$(cd "$WORK" && XDG_DATA_HOME="$EMPTY_XDG" "$L4" prove c6038-proofs.l4 2>&1)"
rc=$?
printf '%s\n' "$out"
echo "(l4 prove exit status $rc)"
n_unknown_date=$(printf '%s\n' "$out" | grep -c -E '^      out of fragment: DATE')
n_unknown=$(printf '%s\n' "$out" | grep -c -E '^  unknown ')
n_decided_ok=$(printf '%s\n' "$out" | grep -c -E 'by evaluation: assertion satisfied')
n_decided=$(printf '%s\n' "$out" | grep -c -E '^  decided ')
n_other=$(printf '%s\n' "$out" | grep -c -E '^  (proved|refuted|ENCODING DEFECT)')
if [ "$n_unknown" -eq 3 ] && [ "$n_unknown_date" -eq 3 ] && [ "$n_decided" -eq 2 ] && [ "$n_decided_ok" -eq 2 ] && [ "$n_other" -eq 0 ]; then
  echo "prove.sh: PASS (3 unknown, out of fragment: DATE; 2 decided, satisfied)"
else
  echo "prove.sh: FAIL (unknown=$n_unknown of which DATE=$n_unknown_date; decided=$n_decided satisfied=$n_decided_ok; other=$n_other)"
  exit 1
fi
