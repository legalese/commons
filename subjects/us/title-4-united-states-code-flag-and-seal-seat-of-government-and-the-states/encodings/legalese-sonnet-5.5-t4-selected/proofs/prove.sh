#!/usr/bin/env bash
# proofs/prove.sh : run `l4 prove` over t4-proofs.l4 in a fresh directory, and print every verdict line and the exit status.
#
# The proofs file imports the encoding's modules by name, and `l4 prove` finds an import only beside the importing file, so this script copies
# the encoding's rule modules (t4-*.l4, not the tests) and the proofs file into a new temporary directory and runs there. The directory is removed on exit.
#
# Target: `unstable`. `l4 prove` is not in a main build, and the proofs read section GIVENs, which main rejects; check.sh never runs this folder.
#
# Exit status is `l4 prove`'s own, passed through unchanged:
#   0 every assertion proved   1 the file did not check, or no solver   2 an assertion refuted   3 an assertion unknown   4 an encoding defect.
# Expect 2 today: the obligation worded as the brief words it (4a) is refuted, and the date obligations (1, 2) are `unknown (out of fragment: DATE)`.
# Read the verdict lines, not only the status: 2 outranks 3, so a refutation hides the unknown ones in the status alone.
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

echo "l4: $("$L4" --version 2>&1 | head -1)"
echo "solver: $(${Z3_EXE:-z3} --version 2>&1 | head -1)"
( cd "$TMP" && "$L4" prove t4-proofs.l4 )
rc=$?
echo "l4 prove exit status: $rc (0 all proved; 1 did not check or no solver; 2 a refutation; 3 an unknown; 4 an encoding defect)"
exit $rc
