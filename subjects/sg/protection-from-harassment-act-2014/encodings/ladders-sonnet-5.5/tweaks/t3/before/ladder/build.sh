#!/bin/sh
# build.sh : DETERMINISTIC. Turns this row's key-provision modules, ladder/decisions.json (captions: the MODEL step) and the deposited Act text
# into the finished page with the l4-ladder kit. Run from anywhere:   L4LADDER="..." ./build.sh
# Environment (no machine path is written in this file):
#   L4LADDER  the kit command, required, for example  "$HOME/.local/l4-kit/bin/l4-ladder"  or  "node /path/to/l4-ladder-kit/bin/l4-ladder.mjs"
#   L4_BIN, LSP_BIN, TAG   optional: the l4 and jl4-lsp to pin and the tag to record; without them the kit uses its own binaries
#   LOCK      optional: a wrapper command that serialises language-server use
#   STAMP     the stamp line of the page (default 2026-12-01T00:00:00Z); a replay compares the page apart from this line
# Steps: 1 stage (copy modules, Act text, licence, findings.json into stage/)  2 make-recipe.py  3 kit pin  4 kit list (every decision must be drawable)
#        5 kit build-page  6 copy the page to ../page/   The browser check is a separate step (the kit's tools/browser-check.mjs).
set -eu
: "${L4LADDER:?set L4LADDER to the kit command}"
HERE=$(cd "$(dirname "$0")" && pwd)
ENC=$(cd "$HERE/.." && pwd)
SUBJ=${SUBJ_DIR:-$(cd "$ENC/../.." && pwd)}   # the folder that holds registers/source-bundle/ and SOURCE-LICENSE.md (override for a variant build)
LOCK=${LOCK:-}
STAMP=${STAMP:-2026-12-01T00:00:00Z}
TOOLARGS=""
[ -n "${LSP_BIN:-}" ] && TOOLARGS="$TOOLARGS --lsp $LSP_BIN"
[ -n "${L4_BIN:-}" ] && TOOLARGS="$TOOLARGS --l4 $L4_BIN"
PINARGS=$TOOLARGS
[ -n "${TAG:-}" ] && PINARGS="$PINARGS --tag $TAG"
ST=$HERE/stage
rm -rf "$ST"; mkdir -p "$ST"
ACT=$(python3 -I -c "import json;print(json.load(open('$HERE/decisions.json'))['source_text'])")
FILES=$(python3 -I -c "import json;print(' '.join(json.load(open('$HERE/decisions.json'))['encoding_files']))")
for f in $FILES; do cp "$ENC/$f" "$ST/$f"; done
cp "$SUBJ/registers/source-bundle/$ACT" "$ST/$ACT"
cp "$SUBJ/SOURCE-LICENSE.md" "$ST/SOURCE-LICENSE.md"
FIND=$(python3 -I -c "import json;print(json.load(open('$HERE/decisions.json')).get('findings_file') or '')")
if [ -n "$FIND" ]; then cp "$ENC/$FIND" "$ST/$FIND"; fi
python3 -I "$HERE/make-recipe.py" "$HERE/decisions.json" "$ST"
cd "$ST"
$LOCK $L4LADDER pin recipe.json $PINARGS
for f in $FILES; do $LOCK $L4LADDER list "$f" $TOOLARGS; done > "$HERE/list-output.txt" 2>&1 || true
OUT=$ST/out
mkdir -p "$OUT"
$LOCK $L4LADDER build-page recipe.json --out "$OUT" $TOOLARGS --stamp "$STAMP" --overwrite > "$HERE/build-output.txt" 2>&1
tail -3 "$HERE/build-output.txt"
mkdir -p "$ENC/page"; cp -R "$OUT"/. "$ENC/page/"
cp recipe.json "$HERE/recipe.pinned.json"
echo "page: $ENC/page"
