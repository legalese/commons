#!/usr/bin/env bash
# Run `l4 prove` on a proofs file against the encoding's modules, in a fresh temporary directory.
# Usage: L4=/path/to/l4 ./prove.sh [FILE.l4 ...]     (default: every *.l4 in this folder)
# The proofs target `unstable`: they use a section GIVEN (free inputs), which `main` does not read.
# XDG_DATA_HOME points at an empty folder so that no library in the user's data folder can change the answer.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
L4="${L4:-l4}"
TIMEOUT="${PROVE_TIMEOUT:-300}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir "$TMP/xdg" "$TMP/work"
cp "$HERE"/../s1030-nouns.l4 "$HERE"/../s1030-e-definitions.l4 "$HERE"/../s1030-harm-factors.l4 \
   "$HERE"/../s1030-a-offences.l4 "$HERE"/../s1030-c-penalties.l4 "$HERE"/../s1030-g-civil-action.l4 "$TMP/work/"
if [ "$#" -gt 0 ]; then FILES=("$@"); else FILES=("$HERE"/*.l4); fi
status=0
for f in "${FILES[@]}"; do
  case "$f" in /*) src="$f" ;; *) src="$HERE/$f" ;; esac
  cp "$src" "$TMP/work/"
  echo "=== $(basename "$src")"
  ( cd "$TMP/work" && XDG_DATA_HOME="$TMP/xdg" "$L4" prove --timeout "$TIMEOUT" "$(basename "$src")" ) || status=$?
done
exit $status
