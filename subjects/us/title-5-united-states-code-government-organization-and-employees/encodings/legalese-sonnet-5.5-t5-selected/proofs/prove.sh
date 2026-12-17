#!/usr/bin/env bash
# Run `l4 prove` on proofs/t5-proofs.l4 over the modules of this encoding.
# Copies the encoding's .l4 modules (everything beside proofs/) and the proofs file into a fresh temporary directory
# and runs `$L4 prove` there, so that nothing is written beside the modules and a stale copy cannot be read.
# Target: unstable (`l4 prove` is an unstable command, and the section GIVENs it reads are not read by main).
# EXIT STATUS: `l4 prove` exits non-zero when any obligation is refuted or unknown. Three assertions are refutations on purpose (obligation 5,
# the unit-bug version, and scopes B and D of obligation 2, which show where monotonicity stops), and one check is unknown (further check B), so a
# full run exits non-zero. Read the verdict lines, not the status.
# Usage: L4=/path/to/unstable/l4 proofs/prove.sh
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENC="$(cd "$HERE/.." && pwd)"
L4="${L4:-l4}"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/t5-prove.XXXXXX")" || exit 2
trap 'rm -rf "$TMP"' EXIT
cp "$ENC"/*.l4 "$TMP"/ || exit 2
cp "$HERE"/t5-proofs.l4 "$TMP"/ || exit 2
cd "$TMP" || exit 2
"$L4" --version | head -1
"$L4" prove t5-proofs.l4 "$@"
status=$?
echo "prove.sh: l4 prove exited $status (non-zero is expected: obligation 5 and scopes B and D of obligation 2 are refuted on purpose)"
exit $status
