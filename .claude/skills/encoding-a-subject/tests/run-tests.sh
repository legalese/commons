#!/usr/bin/env bash
# Tests for what check.sh does with an encoding whose target is unstable, and for newest-unstable.sh.
#
#   L4_MAIN=/path/to/main/l4 L4_UNSTABLE=/path/to/unstable/l4 .claude/skills/encoding-a-subject/tests/run-tests.sh
#
# It makes a folder shaped like subjects/xx/test/encodings/fixture/ under $TMPDIR, copies the files of tests/fixtures/ into it,
# and runs check.sh there; it removes the folder at the end, unless KEEP is set. Nothing in the repository is written.
# Exit status: 0 every case passed; 1 a case failed; 2 a case was skipped because a binary is missing (and none failed).
#
# Cases (h) to (m) need a file with warnings that the main release and the unstable build both print: tests/fixtures/two-warnings.l4
# has two rules with a wording in one language each (lint/lone-lang-tag), which gives two warnings on every build tried.
# Case (a) needs one construct that the main release rejects and the unstable release reads: tests/fixtures/unstable-only.l4
# uses SET OF to make a set. When a main release reads that too, case (a) and case (d) fail, with a line that says
# so: pick another construct from the table in writing-l4-rules/references/dialects.md, and change that file.
# check.sh asks GitHub which main release is the newest, and fails when L4_MAIN is an older one. This suite does not depend on that,
# or on the network: check() puts a curl that fails first on PATH, so that check.sh prints a note that GitHub could not be asked.
# The failures that the cases look for are therefore the ones in the files, and never that one.
set -u -o pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL="$(cd "$HERE/.." && pwd)"
FIX="$HERE/fixtures"
CHECK="$SKILL/check.sh"
passed=0 failed=0 skipped=0

WORK="$(mktemp -d "${TMPDIR:-/tmp}/check-tests.XXXXXX")" || { echo "run-tests.sh: a temporary folder could not be made" >&2; exit 2; }
mkdir "$WORK/no-network" && printf '#!/bin/sh\nexit 6\n' > "$WORK/no-network/curl" && chmod +x "$WORK/no-network/curl"
if [ -n "${KEEP:-}" ]; then echo "KEEP is set: the folders and what check.sh printed (a.out, b.out, ...) stay in $WORK"; else trap 'rm -rf "$WORK"' EXIT; fi

pass() { passed=$((passed + 1)); printf 'PASS  %s\n' "$1"; }
fail() { failed=$((failed + 1)); printf 'FAIL  %s\n' "$1"; shift; for line in "$@"; do printf '        %s\n' "$line"; done; }
skip() { skipped=$((skipped + 1)); printf 'SKIPPED  %s\n' "$*"; }

# tree NAME TARGET MODULE [EXTRA]: a folder shaped like an encoding in Commons, whose one module is the fixture MODULE, and
# whose encoding.json has the text EXTRA (more fields, each after a comma) at its end; prints its path.
tree() {
  local dir="$WORK/$1/subjects/xx/test/encodings/fixture" json
  mkdir -p "$dir"
  cp "$FIX/subject.json" "$WORK/$1/subjects/xx/test/subject.json"
  cp "$FIX/NOTES.md" "$FIX/SOURCE-LICENSE.md" "$dir/"
  json="$(cat "$FIX/encoding.json.in")"; json="${json//@TARGET@/$2}"; json="${json//@EXTRA@/${4:-}}"
  printf '%s\n' "$json" > "$dir/encoding.json"
  cp "$FIX/$3" "$dir/rule.l4"
  echo "$dir"
}

# check NAME FOLDER [VAR=VALUE ...]: run check.sh on FOLDER with the environment as given (L4 and L4_UNSTABLE are unset first, and
# CHECK_PINS is none, so that the pinned-builds file of this repository does not decide the cases below; (r) to (u) set it);
# the output is in $WORK/NAME.out and the exit status in $status.
check() {
  local name="$1" folder="$2"; shift 2
  status=0
  env -u L4 -u L4_UNSTABLE -u JL4_LIBRARY_PATH CHECK_PINS=none PATH="$WORK/no-network:$PATH" "$@" "$CHECK" "$folder" > "$WORK/$name.out" 2>&1 || status=$?
}

# verdict NAME TITLE WANTED_STATUS PATTERN...: PASS when the exit status of the last check NAME is the wanted one (or WANTED_STATUS is
# any) and its output
# has a line for each PATTERN (an extended regular expression). A pattern that begins with ! must not match.
verdict() {
  local out="$WORK/$1.out" title="$2" want="$3" pattern bad=()
  shift 3
  [ "$want" = any ] || [ "$status" -eq "$want" ] || bad+=("exit status $status, not $want")
  for pattern in "$@"; do
    case "$pattern" in
      '!'*) ! grep -Eq -- "${pattern#!}" "$out" || bad+=("the output has: ${pattern#!}") ;;
      *) grep -Eq -- "$pattern" "$out" || bad+=("the output does not have: $pattern") ;;
    esac
  done
  if [ "${#bad[@]}" -eq 0 ]; then pass "$title"; else
    fail "$title" "${bad[@]}" "check.sh printed:" "$(sed 's/^/          | /' "$out")"
  fi
}

# --- (f) newest-unstable.sh: the newest by publication date, not by name or by place in the list -------------------------------

f="(f) newest-unstable.sh chooses by published_at: not a draft, not another tag, not the name, not the place in the list"
if ! command -v jq >/dev/null 2>&1; then skip "$f: jq is not installed"
else
  want=unstable-20261223-3428b30
  got="$("$SKILL/newest-unstable.sh" "$FIX/releases.json" 2> "$WORK/f.err")" || true
  # What `gh api --paginate` prints: the pages one after the other, as separate arrays.
  { jq -c '.[0:1]' "$FIX/releases.json"; jq -c '.[1:]' "$FIX/releases.json"; } > "$WORK/pages.json"
  got_pages="$("$SKILL/newest-unstable.sh" "$WORK/pages.json" 2>> "$WORK/f.err")" || true
  if [ "$got" = "$want" ] && [ "$got_pages" = "$want" ]; then pass "$f"
  else fail "$f" "one array: got '$got'; pages one after the other: got '$got_pages'; wanted '$want'" "$(cat "$WORK/f.err")"; fi
fi

# --- linked sources: the three outcomes of a quotation, and the voiding of a recorded comparison (no l4 is needed) ------------

# linked NAME [EXTRA]: a folder as `tree` makes it, whose subject's one source is linked and not stored.
linked() {
  local dir rec
  dir="$(tree "$1" l4-ide-build-1 linked/linked.l4 "${2:-}")"
  rec="$WORK/$1/subjects/xx/test/registers/source-bundle"
  mkdir -p "$rec" && cp "$FIX/linked/act.meta.json.in" "$rec/act.meta.json"
  echo "$dir"
}
quotes() { # NAME FOLDER [--texts DIR]: as `check`, for `check.sh quotes`
  local name="$1" folder="$2"; shift 2
  status=0
  env -u SOURCE_TEXT_DIR "$CHECK" quotes "$@" "$folder" > "$WORK/$name.out" 2>&1 || status=$?
}
text="$(ls "$FIX/linked/texts")"
mkdir -p "$WORK/empty-texts" "$WORK/bad-texts" && sed 's/18/21/' "$FIX/linked/texts/$text" > "$WORK/bad-texts/$text"

dir="$(linked la)"
quotes la "$dir" --texts "$FIX/linked/texts"
verdict la "(la) with the record's text at hand the quote line is compared" 0 \
  '1 quote lines, 0 of them NOT COMPARED' '^COUNTS total=1 not_compared=0 wrong=0$' '^USED .*/act.meta.json$' '!FAIL'
quotes lb "$dir"
verdict lb "(lb) without a folder of texts the quote line is NOT COMPARED, and that is no failure" 0 \
  '1 quote lines, 1 of them NOT COMPARED' '^COUNTS total=1 not_compared=1 wrong=0$' '!FAIL' '!^USED'
quotes lc "$dir" --texts "$WORK/empty-texts"
verdict lc "(lc) a folder without the text is the same: NOT COMPARED" 0 '^COUNTS total=1 not_compared=1 wrong=0$' '!FAIL'
quotes ld "$dir" --texts "$WORK/bad-texts"
verdict ld "(ld) a text whose sha256 is not the record's is wrong" 1 "FAIL  act: the text at hand is not the record's" 'wrong=1$'
quotes le "$dir" --texts "$WORK/no-such-folder"
verdict le "(le) a folder that does not exist stops the check, so that a mistyped one is not read as 'not compared'" 2 'there is no folder'

dir="$(linked lf)"
sed 's/age of 18\./age of 81./' "$dir/rule.l4" > "$dir/rule.l4.new" && mv "$dir/rule.l4.new" "$dir/rule.l4"
quotes lf "$dir" --texts "$FIX/linked/texts"
verdict lf "(lf) a quote line that the text does not hold is wrong" 1 'FAIL  rule.l4:2: .*is not what|FAIL  rule.l4: no deposited text holds' 'wrong=1$'

dir="$(linked lg)"
printf '@ref s 1 (src:2)\nGIVEN x IS A BOOLEAN\nGIVETH A BOOLEAN\n`other` x MEANS x\n' >> "$dir/rule.l4"
quotes lg "$dir"
verdict lg "(lg) an @ref locator that no quote line covers fails without the text" 1 'FAIL  rule.l4:[0-9]+: the @ref cites src:2'

# the recorded comparison: a note while the quote lines are the same, void once they change
made='"encoder_comparison": {"by": "encoder", "note": "test", "on": "2026-12-24", "quote_lines": 1, "quote_lines_sha256": "@D@", "texts": [{"record": "subjects/xx/test/registers/source-bundle/act.meta.json", "words_sha256": "@W@"}]}'
digest="$(printf 'rule.l4\t-- src:1 | A person is an adult at the age of 18.\n' | { sha256sum 2>/dev/null || shasum -a 256; } | cut -c1-64)"

# --- the two binaries ----------------------------------------------------------------------------------------------------------

L4_MAIN="${L4_MAIN:-}" L4_UNSTABLE="${L4_UNSTABLE:-}"
version_main=""
if [ -z "$L4_MAIN" ] || [ -z "$L4_UNSTABLE" ] || [ ! -x "$L4_MAIN" ] || [ ! -x "$L4_UNSTABLE" ]; then
  skip "(a) to (e) and (g) need L4_MAIN and L4_UNSTABLE, the paths of a main release of l4 and of an unstable build (L4_MAIN='${L4_MAIN}', L4_UNSTABLE='${L4_UNSTABLE}')"
else
  version_main="$("$L4_MAIN" --version 2>/dev/null)"
  case "$version_main" in
    [0-9]*"(main,"*) ;;
    *) skip "(a) to (e) and (g): L4_MAIN says '$version_main', which is not a main release"; version_main="" ;;
  esac
fi

if [ -n "$version_main" ]; then
  build="${version_main%% *}"; build="${build##*.}"
  echo "main:     $version_main"
  echo "unstable: $("$L4_UNSTABLE" --version 2>/dev/null)"

  # (a) a construct that main rejects and unstable reads, target unstable: it passes, and the log says main reads it differently
  dir="$(tree a unstable unstable-only.l4)"
  check a "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
  verdict a "(a) an encoding that only the unstable release reads passes with target unstable, and says main reads it differently" 0 \
    'checked with: .*\(unstable\)' 'note  main does not read this encoding \(as its target says\), so it cannot be deployed or used on the website' '^PASSED$'
  grep -q 'main reads this encoding as the unstable release does' "$WORK/a.out" &&
    echo "        (main $version_main now reads SET OF: see the head of run-tests.sh)"

  # (b) the same, with one type error: a really broken unstable encoding still fails
  dir="$(tree b unstable unstable-only-with-error.l4)"
  check b "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
  verdict b "(b) a type error in an encoding with target unstable still fails" 1 \
    'FAIL  rule.l4: error at rule.l4:[0-9]+' '^FAILED: ' 'checked with: .*\(unstable\)'

  # (c) both binaries read it in the same way: it passes, and the log says the target can name the build
  dir="$(tree c unstable both-read.l4)"
  check c "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
  verdict c "(c) an encoding that both read alike passes, with a note and not a failure that its target can be l4-ide-build-$build" 0 \
    "note  main reads this encoding as the unstable release does: its target can be l4-ide-build-$build" '^PASSED$' '!FAIL'

  # (d) the encoding of (a) with the build of the main release as its target: as strict as ever, and it fails on the errors
  dir="$(tree d "l4-ide-build-$build" unstable-only.l4)"
  check d "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
  verdict d "(d) an encoding with target l4-ide-build-$build that main cannot read fails, on its errors" 1 \
    'FAIL  rule.l4: error at rule.l4:[0-9]+' '^FAILED: ' '!checked with:' '!target is'

  # (e) target unstable, no L4_UNSTABLE, and L4 is a main release: it says so, and does not run the files
  dir="$(tree e unstable unstable-only.l4)"
  check e "$dir" L4="$L4_MAIN"
  verdict e "(e) target unstable with L4 a main release and no L4_UNSTABLE fails, and says this l4 is a main release" 1 \
    'FAIL  encoding.json: target is unstable, and this l4 is a main release' '^FAILED: 1 to fix' '!TOTAL'

  # (g) target unstable with no main release at hand: the encoding is checked, and the log says the main check was not made
  dir="$(tree g unstable both-read.l4)"
  check g "$dir" L4="$L4_UNSTABLE"
  verdict g "(g) target unstable without a main release passes, and says that the check against main was not made" 0 \
    'note  the check against the main release was not made' '^PASSED$' '!FAIL'

  # (o) two declared warnings that main prints too, with the same table: main reads it alike, and nothing says it cannot be deployed
  dir="$(tree o unstable two-warnings.l4 ',"expected_warnings": {"rule.l4": {"warnings": 2, "why": "two lone language tags, kept for the test"}}')"
  check o "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
  verdict o "(o) declared warnings that main prints too: the note says its target can be l4-ide-build-$build, not that main cannot read it" 0 \
    "note  main reads this encoding as the unstable release does: its target can be l4-ide-build-$build" '^PASSED$' '!FAIL' '!cannot be deployed'

  # (p) a declared ASSUME warning that only the unstable build gives: main reads it without an error, and the note says only that
  # its warnings differ. (It needs a main release that does not warn about ASSUME; main 1.7.119 does not.)
  dir="$(tree p unstable assume.l4 ',"expected_warnings": {"rule.l4": {"warnings": 1, "why": "a stop kept as ASSUME, for the test"}}')"
  check p "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
  verdict p "(p) a declared warning that main does not give: main reads it without an error, and the note does not say it cannot be deployed" 0 \
    "note  main reads this encoding without an error, but its warnings or assertions differ from the unstable release's" '^PASSED$' '!FAIL' '!cannot be deployed'

  # expected_warnings. two-warnings.l4 has two warnings that every build prints (lint/lone-lang-tag), so the table's warnings
  # column says 2 with the main release and with the unstable one. Each case runs with target unstable (the unstable build runs the
  # files, main only compares) and with the main release as the target (main runs them): the same code path, the same answers.
  why="two lone language tags, kept for the test"
  for t in unstable "l4-ide-build-$build"; do
    sfx="$(echo "$t" | sed 's/^l4-ide-build-.*/main/')"
    run() { # NAME ENTRY_FOR_RULE_L4_OR_EMPTY
      local extra=""
      [ -z "$2" ] || extra=",\"expected_warnings\": {\"rule.l4\": $2}"
      dir="$(tree "$1-$sfx" "$t" two-warnings.l4 "$extra")"
      check "$1-$sfx" "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
    }
    # (h) an entry that says what the table counts: no failure, one note in place of the two warning lines
    run h "{\"warnings\": 2, \"why\": \"$why\"}"
    verdict "h-$sfx" "(h) expected_warnings equal to the count passes, with one note and no warning line (target $sfx)" 0 \
      "note  rule.l4: 2 warnings, as expected_warnings says: $why" '^PASSED$' '!FAIL' '!warning at'
    # (i) an entry one lower than the count fails, and the warnings are shown
    run i "{\"warnings\": 1, \"why\": \"$why\"}"
    verdict "i-$sfx" "(i) expected_warnings one lower than the count fails, and the warnings stay (target $sfx)" 1 \
      'FAIL  rule.l4: 2 warnings, and expected_warnings says 1' 'FAIL  rule.l4: warning at rule.l4:' '^FAILED: 3 to fix' '!as expected_warnings says'
    # (j) an entry one higher than the count fails too
    run j "{\"warnings\": 3, \"why\": \"$why\"}"
    verdict "j-$sfx" "(j) expected_warnings one higher than the count fails, and the warnings stay (target $sfx)" 1 \
      'FAIL  rule.l4: 2 warnings, and expected_warnings says 3' 'FAIL  rule.l4: warning at rule.l4:' '^FAILED: 3 to fix' '!as expected_warnings says'
    # (m) no entry: every warning is a failure, as it was
    run m ""
    verdict "m-$sfx" "(m) without expected_warnings each warning fails (target $sfx)" 1 \
      'FAIL  rule.l4: warning at rule.l4:' '^FAILED: 2 to fix' '!expected_warnings'
    # (l) an entry for a file that is not in the folder
    dir="$(tree "l-$sfx" "$t" two-warnings.l4 ",\"expected_warnings\": {\"rule.l4\": {\"warnings\": 2, \"why\": \"$why\"}, \"gone.l4\": {\"warnings\": 1, \"why\": \"$why\"}}")"
    check "l-$sfx" "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
    verdict "l-$sfx" "(l) an entry for a file that is not in the folder fails (target $sfx)" 1 \
      'FAIL  expected_warnings names gone.l4, which is not a .l4 file of this folder' '^FAILED: 1 to fix'
    # (n) a matching entry never hides an error: the file has the two warnings and a type error
    dir="$(tree "n-$sfx" "$t" two-warnings-with-error.l4 ",\"expected_warnings\": {\"rule.l4\": {\"warnings\": 2, \"why\": \"$why\"}}")"
    check "n-$sfx" "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
    verdict "n-$sfx" "(n) a type error in a file whose two warnings match its entry still fails (target $sfx)" 1 \
      'FAIL  rule.l4: error at rule.l4:[0-9]+' "note  rule.l4: 2 warnings, as expected_warnings says" '^FAILED: 1 to fix'
  done

  # (k) a malformed entry fails the record check, whatever else it says
  k=0
  for entry in "{\"warnings\": 2}" "{\"warnings\": 0, \"why\": \"$why\"}" "{\"warnings\": \"2\", \"why\": \"$why\"}"; do
    k=$((k + 1))
    case "$k" in 1) says='FAIL  encoding.json: expected_warnings.rule.l4 has no why' ;;
      2) says='FAIL  encoding.json: expected_warnings.rule.l4.warnings is 0, which is less than 1' ;;
      3) says='FAIL  encoding.json: expected_warnings.rule.l4.warnings must be of type integer, not string' ;; esac
    dir="$(tree "k$k" unstable two-warnings.l4 ",\"expected_warnings\": {\"rule.l4\": $entry}")"
    check "k$k" "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
    verdict "k$k" "(k) a malformed expected_warnings entry fails the record check: $entry" 1 "$says"
  done

  # (q) names are looked up as strings: a.b.l4 and a-b.l4 differ only where one has a dot, and each has its own entry.
  # The exit status is not asked: the library probe of check.sh reads a.b as the module a, and says that a.b.l4 ships with l4
  # (a fault of its own, which origin/main has too), so this case looks at what is said about the warnings.
  dir="$(tree q unstable two-warnings.l4 ",\"expected_warnings\": {\"a.b.l4\": {\"warnings\": 2, \"why\": \"$why\"}, \"a-b.l4\": {\"warnings\": 1, \"why\": \"$why\"}}")"
  mv "$dir/rule.l4" "$dir/a.b.l4"; cp "$FIX/one-warning.l4" "$dir/a-b.l4"
  sed 's/"modules": \["rule.l4"\]/"modules": ["a.b.l4", "a-b.l4"]/' "$dir/encoding.json" > "$dir/encoding.json.new" && mv "$dir/encoding.json.new" "$dir/encoding.json"
  check q "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE"
  verdict q "(q) two names that differ only where one has a dot each get their own entry" any \
    "note  a.b.l4: 2 warnings, as expected_warnings says" "note  a-b.l4: 1 warnings, as expected_warnings says" \
    '!and expected_warnings says' '!FAIL  a-b.l4' '!FAIL  a.b.l4: [0-9]+ warnings' '!FAIL  a.b.l4: warning at'

  # (r) to (u): the builds that .github/check-encoding/pinned-builds names. check.sh reads the file named by CHECK_PINS.
  unstable_tag="$("$L4_UNSTABLE" --version 2>/dev/null)"; unstable_tag="${unstable_tag%% *}"
  pins() { printf 'main=l4-ide-build-%s\nunstable=%s\n' "$1" "$2" > "$WORK/pins-$3"; echo "$WORK/pins-$3"; }
  # (r) the main release is the pinned build: it passes, and GitHub is not asked which release is newest
  dir="$(tree r "l4-ide-build-$build" both-read.l4)"
  check r "$dir" L4="$L4_MAIN" CHECK_PINS="$(pins "$build" "$unstable_tag" r)"
  verdict r "(r) a main release that is the pinned build passes, without asking GitHub which release is the newest" 0 '^PASSED$' '!FAIL' '!GitHub could not be asked'
  # (s) the pin is a later build than this l4: it fails, and says which build to use and where it is
  dir="$(tree s "l4-ide-build-$build" both-read.l4)"
  check s "$dir" L4="$L4_MAIN" CHECK_PINS="$(pins "$((build + 1))" "$unstable_tag" s)"
  verdict s "(s) a main release older than the pinned build fails, and names the pinned build" 1 \
    "FAIL  this is build $build, and this repository checks with build $((build + 1)) .*Install it: .*L4_RELEASE=l4-ide-build-$((build + 1)) sh" '^FAILED: 1 to fix'
  # (t) the pin is an earlier build than this l4: it fails too, because CI would refuse what this l4 passes
  dir="$(tree t "l4-ide-build-$build" both-read.l4)"
  check t "$dir" L4="$L4_MAIN" CHECK_PINS="$(pins "$((build - 1))" "$unstable_tag" t)"
  verdict t "(t) a main release newer than the pinned build fails, and names the pinned build" 1 \
    "FAIL  this is build $build, and this repository checks with build $((build - 1)) .*would fail in CI. Install it: .*L4_RELEASE=l4-ide-build-$((build - 1)) sh" '^FAILED: 1 to fix'
  # (u) an unstable build that is not the pinned one is a note and never a failure
  dir="$(tree u unstable both-read.l4)"
  check u "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE" CHECK_PINS="$(pins "$build" unstable-20200101-abcdef0 u)"
  verdict u "(u) an unstable build that is not the pinned one passes, with a note that says which build CI uses" 0 \
    "note  CI checks with unstable-20200101-abcdef0, and this is $unstable_tag" '^PASSED$' '!FAIL'
  # (v) a pin file that does not name a main build stops the check, and does not fall back to the newest release
  dir="$(tree v "l4-ide-build-$build" both-read.l4)"
  printf 'main=latest\n' > "$WORK/pins-v"
  check v "$dir" L4="$L4_MAIN" CHECK_PINS="$WORK/pins-v"
  verdict v "(v) a pin file without a main build stops the check with exit status 2" 2 'has no line main=l4-ide-build-N' '!PASSED' '!GitHub could not be asked'
  # (w) a pin file with a carriage return and a trailing space is read as it was meant
  dir="$(tree w "l4-ide-build-$build" both-read.l4)"
  printf 'main=l4-ide-build-%s \r\nunstable=%s\r\n' "$build" "$unstable_tag" > "$WORK/pins-w"
  check w "$dir" L4="$L4_MAIN" CHECK_PINS="$WORK/pins-w"
  verdict w "(w) a pin file with CRLF line ends and a trailing space is read" 0 '^PASSED$' '!FAIL'
  # (x) an unstable build that is the pinned one gives no note about the pin
  dir="$(tree x unstable both-read.l4)"
  check x "$dir" L4="$L4_MAIN" L4_UNSTABLE="$L4_UNSTABLE" CHECK_PINS="$(pins "$build" "$unstable_tag" x)"
  verdict x "(x) the pinned unstable build passes without a note about the pin" 0 '^PASSED$' '!FAIL' '!CI checks with'

  # (li) to (ll): the whole check on a linked source, whose last line counts the quote lines not compared
  dir="$(linked li)"
  sed "s/l4-ide-build-1\"/l4-ide-build-$build\"/" "$dir/encoding.json" > "$dir/e.new" && mv "$dir/e.new" "$dir/encoding.json"
  check li "$dir" L4="$L4_MAIN"
  verdict li "(li) no text: the check passes, and its last line says one quote line was not compared" 0 '^PASSED; quote lines NOT COMPARED, text not here: 1$' '!FAIL'
  [ "$(tail -n 1 "$WORK/li.out")" = "PASSED; quote lines NOT COMPARED, text not here: 1" ] && pass "(li) the count is on the last line" || fail "(li) the count is on the last line" "$(tail -n 3 "$WORK/li.out")"
  check lj "$dir" L4="$L4_MAIN" SOURCE_TEXT_DIR="$FIX/linked/texts"
  verdict lj "(lj) the text at hand: compared, and the last line says none was left out" 0 '^PASSED; quote lines NOT COMPARED, text not here: 0$' '!FAIL'
  check lk "$dir" L4="$L4_MAIN" SOURCE_TEXT_DIR="$WORK/bad-texts"
  verdict lk "(lk) another text at hand: the check fails, and the last line still counts" 1 '^FAILED: 1 to fix; quote lines NOT COMPARED, text not here: 1$'
  for state in same changed; do
    dir="$(linked "ll-$state" ",$(printf '%s' "${made//@D@/$digest}" | sed "s/@W@/${text%.txt}/")")"
    sed "s/l4-ide-build-1\"/l4-ide-build-$build\"/" "$dir/encoding.json" > "$dir/e.new" && mv "$dir/e.new" "$dir/encoding.json"
    [ "$state" = same ] || printf -- '-- src:2 | An adult may sign the form.\n' >> "$dir/rule.l4"
    # a comparison stands only where the record names a converter
    rec="$dir/../../registers/source-bundle/act.meta.json"
    sed 's/"converter_absent_reason": "the text is invented"/"converter": { "name": "invented.py", "version": "1", "converter_sha256": "00" }/' "$rec" > "$rec.new" && mv "$rec.new" "$rec"
    check "ll-$state" "$dir" L4="$L4_MAIN"
  done
  status=0
  verdict ll-same "(ll) a recorded comparison of these quote lines is noted, and is not taken for a comparison" any \
    'note  encoder_comparison: the encoder compared these quote lines on 2026-12-24' '^PASSED; quote lines NOT COMPARED, text not here: 1$'
  verdict ll-changed "(ll) after a quote line changes the recorded comparison is void" any \
    'note  encoder_comparison is void' '^PASSED; quote lines NOT COMPARED, text not here: 2$'

  # (y) bare-duties.py: tests/fixtures/bare-duties.l4 has two duties that take no input and test nothing, each with a function
  # beside it that no duty calls (one function's name holds a quotation mark), one such duty with no function, a negative
  # number, and one duty that calls its function; both builds print the same parse. (z) check.sh prints the count as a note and still passes; CHECK_DUTIES=none leaves it out.
  if ! command -v python3 >/dev/null 2>&1; then skip "(y) and (z) need python3"
  else
    for pair in "main:$L4_MAIN" "unstable:$L4_UNSTABLE"; do
      kind="${pair%%:*}" bin="${pair#*:}"
      status=0; "$SKILL/bare-duties.py" --l4 "$bin" "$FIX/bare-duties.l4" > "$WORK/y-$kind.out" 2>&1 || status=$?
      verdict "y-$kind" "(y) bare-duties.py lists the bare duties, with who does what and the inputs of the function beside each, and not the joined duty, with the $kind build" 0 \
        '`bare prohibition`  @ref s 1 \(src:10-12\)' 'who does what: `the court` `sit`' \
        'companion not called by any duty: `may sit` \(line 6, 1 input, gives MAYBE BOOLEAN\)' 'its inputs: `the matter is an appeal` IS A BOOLEAN' \
        '`bare duty without a companion`  @ref s 3' '!joined prohibition' \
        'companion not called by any duty: `s 4 "operator" the person is one`' '^[^ ].*bare duty beside a quoted name`  @ref s 4 \(src:act:30-31\)$' \
        '^4 duty rules, 3 with no input and no test, 2 of those with a companion beside them that no duty calls$' '!PROBLEM'
      status=0; "$SKILL/bare-duties.py" --l4 "$bin" --joined --quiet "$FIX/bare-duties.l4" > "$WORK/yj-$kind.out" 2>&1 || status=$?
      verdict "yj-$kind" "(y) with --joined it lists the duty that calls its function, with its party and act beside the inputs, with the $kind build" 0 \
        '`joined prohibition`  @ref s 2 \(src:13-14\)' 'who does what: `the clerk` `file`' \
        'calls `bar on filing` \(line 21\) with the inputs: `the matter is an appeal` IS A BOOLEAN' 'duty rules that take inputs and call a function of the same lines: 1$'
    done
    status=0; "$SKILL/bare-duties.py" --l4 "$WORK/no-such-l4" "$FIX/bare-duties.l4" > "$WORK/y-nol4.out" 2>&1 || status=$?
    verdict y-nol4 "(y) with no l4 at the path it names the file it could not read, counts it, and still exits 0" 0 \
      '^PROBLEM: could not read ' '^0 duty rules, 0 with no input and no test, 0 of those with a companion beside them that no duty calls; 1 of 1 files could not be read, and are not counted$'
    status=0; "$SKILL/bare-duties.py" --l4 "$WORK/no-such-l4" "$FIX/bare-duties-words-in-comments.l4" > "$WORK/y-words.out" 2>&1 || status=$?
    verdict y-words "(y) a file whose MUST, MAY, SHANT and DO are only in comments, strings and names between backticks is not parsed (no l4 is needed to say so)" 0 \
      '^0 duty rules, 0 with no input and no test, 0 of those with a companion beside them that no duty calls$' '!PROBLEM'
    # and a duty that is real is never skipped: each of these three holds one, hidden behind a quotation mark or a comment mark that the lexer reads otherwise
    for fx in annotation-quote inline-annotation nested-comment; do
      status=0; "$SKILL/bare-duties.py" --l4 "$WORK/no-such-l4" "$FIX/bare-duties-$fx.l4" > "$WORK/y-$fx.out" 2>&1 || status=$?
      verdict "y-$fx" "(y) a file with a duty in its code ($fx) is parsed, not skipped (no l4 is needed to say so)" 0 \
        '^PROBLEM: could not read ' '^0 duty rules, 0 with no input and no test, 0 of those with a companion beside them that no duty calls; 1 of 1 files could not be read, and are not counted$'
    done
    dir="$(tree z "l4-ide-build-$build" bare-duties.l4)"
    check z "$dir" L4="$L4_MAIN"
    verdict z "(z) check.sh prints the duty count as a note, and the folder still passes" 0 '^PASSED$' '!FAIL' \
      '^  note  4 duty rules, 3 with no input and no test, 2 of those with a companion beside them that no duty calls$'
    check z2 "$dir" L4="$L4_MAIN" CHECK_DUTIES=none
    verdict z2 "(z) CHECK_DUTIES=none leaves the note out" 0 '^PASSED$' '!duty rules'
  fi
fi

echo
echo "$passed passed, $failed failed, $skipped skipped"
[ "$failed" -eq 0 ] || exit 1
[ "$skipped" -eq 0 ] || exit 2
exit 0
