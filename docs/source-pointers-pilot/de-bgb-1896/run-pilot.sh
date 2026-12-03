#!/bin/sh
# The pilot, end to end.  Needs network and git.  Writes only into $COMMONS_SOURCE_CACHE and $WORK (both outside the repo).
#   COMMONS_SOURCE_CACHE=/big/volume/cache WORK=/big/volume/work sh run-pilot.sh
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../../.." && pwd)
: "${COMMONS_SOURCE_CACHE:?set it to a folder outside the repository, on a volume with 2 GB free}"
: "${WORK:?set it to a folder outside the repository}"
ENC=$ROOT/subjects/de/bgb-1896/encodings/legalese-sonnet-5.5
BUN=$ROOT/subjects/de/bgb-1896/registers/source-bundle
rm -rf "$WORK"; mkdir -p "$WORK"
# Run a command, show the last lines of its output, and return ITS exit status (a pipe into tail would hide a failure in plain sh).
run_tail() { if "$@" >"$WORK/step.out" 2>&1; then rc=0; else rc=$?; fi; tail -2 "$WORK/step.out"; return $rc; }
echo "== 1 check the pointers (offline)";            python3 -I "$ROOT/docs/source-pointers.py" check "$HERE/pointers"
echo "== 2 fetch (depth 1, treeless, no checkout)";       /usr/bin/time -p python3 -I "$ROOT/docs/source-pointers.py" fetch "$HERE/pointers" 2>&1
echo "== 3 materialise, each checked against its sha256"; python3 -I "$ROOT/docs/source-pointers.py" materialise "$HERE/pointers" "$WORK/mat"
echo "== 4 materialised against the vendored deposit"; python3 -I "$HERE/compare.py" "$WORK/mat" "$BUN"
MODS=$(cd "$ENC" && grep -l -E '^-- src:' *.l4 | sort | tr '\n' ' ')
echo "== 5 srcrefs --strict, CONTROL: against the vendored deposit"
(cd "$ENC" && run_tail python3 -I srcrefs.py check --strict "$BUN/bgb-187.txt" $MODS)
echo "== 6 srcrefs --strict against the MATERIALISED text"
(cd "$ENC" && run_tail python3 -I srcrefs.py check --strict "$WORK/mat/bgb-187.txt" $MODS)
echo "== 7 positive control: one word changed on a QUOTED line of a materialised file must be caught"
mkdir -p "$WORK/tampered"; cp "$WORK/mat/"*.txt "$WORK/tampered/"
python3 -I - "$WORK/tampered/bgb-193.txt" <<'PY'
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
lines = s.split("\n"); assert "bestimmten" in lines[1]          # line 2 of bgb-193 is quoted by the encoding
lines[1] = lines[1].replace("bestimmten", "bestimmte", 1); open(p, "w", encoding="utf-8").write("\n".join(lines))
PY
# srcrefs exits 1 when it finds problems; any other non-zero status is a crash, not a catch.
if (cd "$ENC" && python3 -I srcrefs.py check --strict "$WORK/tampered/bgb-187.txt" $MODS) >"$WORK/tampered.out" 2>&1; then rc=0; else rc=$?; fi
tail -3 "$WORK/tampered.out"
if [ "$rc" -eq 1 ] && grep -q -E '[1-9][0-9]* problems' "$WORK/tampered.out"; then echo "caught, as it must be"; else echo "NOT CAUGHT (exit $rc): the control failed"; exit 1; fi
