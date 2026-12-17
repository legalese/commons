#!/usr/bin/env bash
# proofs/prove.sh : run `l4 prove` over t4-proofs.l4 in a fresh directory, and print every verdict line.
#
# The proofs file imports the encoding's modules by name, and `l4 prove` finds an import only beside the importing file, so this script copies
# the encoding's t4-*.l4 files (the rule modules, and the independent test file, whose name starts the same way and which nothing imports) and the
# proofs file into a new temporary directory and runs there. The directory is removed on exit.
#
# Target: `unstable`. `l4 prove` is not in a main build, and the proofs read section GIVENs, which main rejects; check.sh never runs this folder.
#
# The script does not judge the verdicts. NOTES.md section 8 records them for the build named there, and a reader compares.
# A refutation or an unknown does not fail it (several refutations are expected: obligation 4 with the incidence untied, and with F15 FALSE), so a
# newer prover that reads more, and turns an unknown into another verdict, needs no change here.
# READ THE VERDICT LINES: a proof that has stopped proving does not fail the script either.
# It fails only where the run itself cannot be relied on:
#   the file did not check or no solver answered (`l4 prove` exit status 1, or any status that is not 0, 2 or 3);
#   an ENCODING DEFECT (status 4, or a verdict line that says so);
#   the report did not finish (no `coverage:` line);
#   an #ASSERT that the evaluator ran itself came out false, or raised an error.
#
# Exit status of this script: 0 the run can be relied on; 1 it cannot. `l4 prove`'s own exit status is printed, and is a different thing.
#
# Usage:  L4=/path/to/l4 ./prove.sh        (needs z3 on PATH, or Z3_EXE)
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENC="$(cd "$HERE/.." && pwd)"
L4="${L4:-l4}"

TMP="$(mktemp -d "${TMPDIR:-/tmp}/t4-prove.XXXXXX")" || { echo "prove.sh: cannot make a temporary directory" >&2; exit 1; }
trap 'rm -rf "$TMP"' EXIT

cp "$ENC"/t4-*.l4 "$TMP"/ || exit 1
cp "$HERE/t4-proofs.l4" "$TMP"/ || exit 1

fail() {
  echo "prove.sh: FAIL: $1"
  exit 1
}

echo "l4: $("$L4" --version 2>&1 | head -1)"
echo "solver: $(${Z3_EXE:-z3} --version 2>&1 | head -1)"
out="$(cd "$TMP" && "$L4" prove t4-proofs.l4 2>&1)"
rc=$?
printf '%s\n' "$out"
echo "l4 prove exit status: $rc (0 all proved; 1 did not check or no solver; 2 a refutation; 3 an unknown; 4 an encoding defect)"

case "$rc" in
  0 | 2 | 3) ;;
  4) fail "l4 prove reports an encoding defect" ;;
  *) fail "l4 prove did not run to a verdict (status $rc)" ;;
esac
printf '%s\n' "$out" | grep -q '^  ENCODING DEFECT' && fail "an ENCODING DEFECT line"
printf '%s\n' "$out" | grep -q '^coverage: ' || fail "no coverage line: the report did not finish"
printf '%s\n' "$out" | grep -q -E '^      (by evaluation: assertion failed|not an obligation: the evaluator reports an error)' &&
  fail "an #ASSERT that the evaluator ran itself failed or raised"

echo "prove.sh: the run can be relied on; read the verdict lines above (NOTES.md section 8 records them)"
exit 0
