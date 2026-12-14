#!/usr/bin/env bash
# check-display.sh: the evidence that the one display difference compare.py allows is display only.
#
# A main build prints a permission that nothing has used yet as `PARTY applicant MAY ...` where the
# unstable build prints the party it belongs to. In traces K and L of part7-act.l4, which end at the
# Tribunal's determination, that is what happens, and compare.py can then check only the count, the
# modal and the step of those clauses, not which party holds them (NOTES.md, section 7).
#
# This script adds three probe traces to a COPY of unstable/part7-act.l4, each with one event after
# the determination, regenerates the main twin of the copy, and runs compare.py on the pair. After an
# event, main prints the named parties again, so the probe traces need no help from the display rule.
# It expects exactly the 5 clauses in 2 traces (K and L) that the display rule matches in the deposited
# file; if a probe trace needed the rule too, the numbers would be higher and this script fails.
# Nothing is written outside a temporary directory.
#
#   P1  trace K, then the Attorney-General applies under s 97
#   P2  trace K, then a complainant (there is none after a referral) applies
#   P3  trace L (a referral by the Director of Legal Services), then a complainant applies
#
# Usage, from this folder:   L4=/path/to/an/unstable/l4 ./check-display.sh
# Needs the main builds in the cache (./fetch-main-l4.sh 112 and 115); BUILDS="98 112 115" names others
# (default "112 115"). Exit status 0 when all is as expected, 1 when not.
set -eu
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
L4="${L4:-l4}"
BUILDS="${BUILDS:-112 115}"
export L4
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/unstable" "$tmp/main"
cp "$HERE/unstable/part7-act.l4" "$tmp/unstable/part7-act.l4"
base="$(grep -c '^#TRACE' "$HERE/unstable/part7-act.l4")"
cat >> "$tmp/unstable/part7-act.l4" <<'EOF'

-- P1. Trace K, then the Attorney-General uses the s 97 permission.
#TRACE `an authority refers information` TRUE TRUE AT (YMD 2025 5 1) WITH
    AT (YMD 2025 5 10)  PARTY `the Council` DOES `apply for the appointment of a Disciplinary Tribunal` `the Council`
    AT (YMD 2025 9 1)   PARTY `the Disciplinary Tribunal` DOES `record findings and determine` `the Disciplinary Tribunal` `no cause of sufficient gravity for disciplinary action exists`
    AT (YMD 2025 9 5)   PARTY `the Attorney-General` DOES `apply under section 97` `the Attorney-General`

-- P2. Trace K, then a complainant, who does not exist after a referral, applies.
#TRACE `an authority refers information` TRUE TRUE AT (YMD 2025 5 1) WITH
    AT (YMD 2025 5 10)  PARTY `the Council` DOES `apply for the appointment of a Disciplinary Tribunal` `the Council`
    AT (YMD 2025 9 1)   PARTY `the Disciplinary Tribunal` DOES `record findings and determine` `the Disciplinary Tribunal` `no cause of sufficient gravity for disciplinary action exists`
    AT (YMD 2025 9 5)   PARTY `the complainant` DOES `apply under section 97` `the complainant`

-- P3. Trace L (a referral by the Director of Legal Services), then a complainant applies.
#TRACE `an authority refers information` FALSE TRUE AT (YMD 2025 5 1) WITH
    AT (YMD 2025 5 10)  PARTY `the Council` DOES `apply for the appointment of a Disciplinary Tribunal` `the Council`
    AT (YMD 2025 9 1)   PARTY `the Disciplinary Tribunal` DOES `record findings and determine` `the Disciplinary Tribunal` `no cause of sufficient gravity for disciplinary action exists`
    AT (YMD 2025 9 5)   PARTY `the complainant` DOES `apply under section 97` `the complainant`
EOF
python3 -I "$HERE/twin.py" "$tmp/unstable" "$tmp/main" part7-act.l4 >/dev/null
total=$((base + 3))
status=0
out="$(python3 -I "$HERE/compare.py" "$tmp/unstable/part7-act.l4" "$tmp/main/part7-act.l4" $BUILDS)" || status=1
printf '%s\n' "$out" | sed "s#$tmp/main/##"
for b in $BUILDS; do
  printf '%s\n' "$out" | grep -q "build $b: $total unstable, $total main, $total same outcome (5 clause(s) in 2 trace(s) matched through the display rule)" || status=1
done
if [ "$status" -eq 0 ]; then echo "check-display: ok ($total traces on builds $BUILDS; only K and L needed the display rule)"; else echo "check-display: NOT as expected" >&2; fi
exit "$status"
