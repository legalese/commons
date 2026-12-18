#!/usr/bin/env bash
# Run the solver obligations of 21 CFR 520.441(d)(4)(iii)(C) with `l4 prove`, and check each verdict against the one recorded in NOTES.md.
#
#   L4=/path/to/an/l4/with/prove ./proofs/prove.sh
#
# `l4 prove` needs z3 on PATH (or Z3_EXE). It exits 2 when an obligation is refuted and 3 when one is unknown, so this script reads
# the verdict lines and does not go by the exit status. The proofs target `unstable`: they use a section GIVEN, which `main` does not read.
# An IMPORT reaches only the importing file's own folder, so the modules and the proofs file are copied into a fresh directory.
#
# Expected (2026-12-18, unstable-20261218-06ddf83, z3 4.16.0), in file order: obligation 1 twice `proved`; obligation 2 `proved`;
# obligation 3 `refuted` (three lines: F3 free, then fixed at each value); two ground witnesses `decided`, satisfied. Exit 0 only when exactly that is printed.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENC="$(cd "$HERE/.." && pwd)"
L4="${L4:-l4}"
WORK="$(mktemp -d)"
EMPTY_XDG="$(mktemp -d)"
trap 'rm -rf "$WORK" "$EMPTY_XDG"' EXIT
cp "$ENC"/c520441-nouns.l4 "$ENC"/c520441-d4iiiC.l4 "$HERE"/c520441-proofs.l4 "$WORK"/
out="$(cd "$WORK" && XDG_DATA_HOME="$EMPTY_XDG" "$L4" prove c520441-proofs.l4 2>&1)"
rc=$?
printf '%s\n' "$out"
echo "(l4 prove exit status $rc)"
got="$(printf '%s\n' "$out" | grep -E '^  (proved|refuted|unknown|decided|ENCODING DEFECT) ' | awk '{print $1}' | tr '\n' ' ')"
want="proved proved proved refuted refuted refuted decided decided "
if [ "$got" = "$want" ]; then
  echo "prove.sh: PASS (verdicts in file order: $got)"
else
  echo "prove.sh: FAIL (verdicts in file order: $got; wanted: $want)"
  exit 1
fi
