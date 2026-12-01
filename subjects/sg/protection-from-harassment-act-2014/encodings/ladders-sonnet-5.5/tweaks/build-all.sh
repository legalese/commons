#!/bin/sh
# build-all.sh : DETERMINISTIC. Builds the twelve pages (tN/before/page and tN/after/page), one build.sh per side, and writes each side's
# ladder/build-output.txt with the machine's folder prefix replaced by "tweaks/" (the log names the files it wrote).
# Usage: build-all.sh [t1 t2 ...]   (no argument: every pair)
# Environment: L4LADDER (required, the kit command) and SUBJ_DIR (required, the subject folder that holds registers/source-bundle and SOURCE-LICENSE.md);
#              L4_BIN, LSP_BIN, TAG, LOCK, STAMP as in ../ladder/build.sh.
set -eu
: "${L4LADDER:?set L4LADDER}"; : "${SUBJ_DIR:?set SUBJ_DIR}"
export L4LADDER SUBJ_DIR
HERE=$(cd "$(dirname "$0")" && pwd)
PAIRS=${*:-t1 t2 t3 t4 t5 t6}   # the pairs to build; default all
for t in $PAIRS; do for s in before after; do
  echo "== $t/$s"
  ( cd "$HERE/$t/$s/ladder" && ./build.sh ) | tail -2
  L="$HERE/$t/$s/ladder/build-output.txt"
  sed "s#$HERE/#tweaks/#g" "$L" > "$L.tmp" && mv "$L.tmp" "$L"
done; done
