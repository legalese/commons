#!/usr/bin/env bash
# Tests for judge.sh, with a stand-in for check.sh that prints what a file in the folder says, so that no build of l4 is needed.
# Run it from anywhere: bash .github/check-encoding/test-judge.sh
set -u -o pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
JUDGE="$HERE/judge.sh"
WORK="$(mktemp -d "${TMPDIR:-/tmp}/test-judge.XXXXXX")" || exit 2
trap 'rm -rf "$WORK"' EXIT
passed=0 failed=0

# The stand-in: prints FOLDER/out.txt, with @ROOT@ replaced by the folder the repository is checked out in (as l4 prints the
# path of a module it cannot find), and exits with the number in FOLDER/status.
STUB="$WORK/check-stub.sh"
cat > "$STUB" <<'STUBEOF'
#!/bin/sh
case "$1" in /*) root="${1%%/subjects/*}" ;; *) root="$(pwd)" ;; esac
sed "s|@ROOT@|$root|g" "$1/out.txt"
exit "$(cat "$1/status")"
STUBEOF
chmod +x "$STUB"

REPO="$WORK/repo"
FOLDER="subjects/xx/test/encodings/row"
mkdir -p "$REPO/$FOLDER"
git -C "$REPO" init -q -b main
git -C "$REPO" config user.email t@example.invalid
git -C "$REPO" config user.name test

# put OUTFILE STATUS [FOLDER]: the folder's output and exit status for the next commit
put() { local d="$REPO/${3:-$FOLDER}"; mkdir -p "$d"; cp "$1" "$d/out.txt"; echo "$2" > "$d/status"; }
commit() { git -C "$REPO" add -A && git -C "$REPO" commit -q --allow-empty -m "$1"; }
# table ROWS...: a check.sh table with the given rows, each "name errors warnings"
table() {
  printf '%s\n' '                                                errors warnings satisfied  failed refused'
  local r; for r in "$@"; do set -- $r; printf '  %-44s %7d %8d %9d %7d %7d\n' "$1" "$2" "$3" 5 0 0; done
  printf '  %-44s %7d %8d %9d %7d %7d\n' TOTAL 0 0 0 0 0
}
warn() { printf '  FAIL  %s: warning at %s:%d: %s\n' "$1" "$1" "$2" "${3:-This LEST can never be reached}"; }
err() { printf '  FAIL  %s: error at %s:%d: %s\n' "$1" "$1" "$2" "${3:-boom}"; }

verdict() { # NAME WANTED_STATUS PATTERN...: judge.sh on the folder, with HEAD^1 as the base
  local name="$1" want="$2" status=0 pattern bad=()
  shift 2
  JUDGE_ROOT="$REPO" JUDGE_CHECK="$STUB" "$JUDGE" "${JF:-$FOLDER}" > "$WORK/out.txt" 2>&1 || status=$?
  [ "$status" -eq "$want" ] || bad+=("exit status $status, not $want")
  for pattern in "$@"; do
    case "$pattern" in
      '!'*) ! grep -Eq -- "${pattern#!}" "$WORK/out.txt" || bad+=("the output has: ${pattern#!}") ;;
      *) grep -Eq -- "$pattern" "$WORK/out.txt" || bad+=("the output does not have: $pattern") ;;
    esac
  done
  if [ "${#bad[@]}" -eq 0 ]; then passed=$((passed + 1)); echo "PASS  $name"
  else failed=$((failed + 1)); echo "FAIL  $name"; printf '        %s\n' "${bad[@]}"; sed 's/^/          | /' "$WORK/out.txt"; fi
}

# scenario BASE_FILE BASE_STATUS HEAD_FILE HEAD_STATUS: two commits, the folder as check.sh printed it at the base and then at the head
scenario() { put "$1" "$2"; commit "base"; put "$3" "$4"; commit "head"; }
BASE="$WORK/base.txt"
# the base: a metadata fault, and two warnings in a.l4
{ echo "  FAIL  subject.json: source has no retrieved_date"; table "a.l4 0 2" "b.l4 0 0"; warn a.l4 10; warn a.l4 20; echo "FAILED: 3 to fix"; } > "$BASE"
META="  FAIL  subject.json: source has no retrieved_date"

# 1. nothing changes but a line number: the same two warnings and the same metadata fault are the history, and not counted
{ echo "$META"; table "a.l4 0 2" "b.l4 0 0"; warn a.l4 12; warn a.l4 22; echo "FAILED: 3 to fix"; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 1
verdict "(1) the same failures at other lines pass, and are printed as already there" 0 'already failing there, so not counted \(2\)' 'a.l4: 2 warnings, and 2 at the base' 'source has no retrieved_date' '^JUDGED: nothing added' '!^  added by this change'

# 2. one warning more in a file that had two: added
{ echo "$META"; table "a.l4 0 3" "b.l4 0 0"; warn a.l4 12; warn a.l4 22; warn a.l4 40; echo "FAILED: 4 to fix"; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 1
verdict "(2) a third warning in a file that had two fails, and says so" 1 'added by this change \(1\)' 'a.l4: 3 warnings, and 2 at the base' '^JUDGED: 1 to fix' 'already failing there, so not counted \(1\)'

# 3. a warning in a file that had none
{ echo "$META"; table "a.l4 0 2" "b.l4 0 1"; warn a.l4 12; warn a.l4 22; warn b.l4 3; echo "FAILED: 4 to fix"; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 1
verdict "(3) a warning in a file that had none fails" 1 'b.l4: 1 warnings, and 0 at the base' '^JUDGED: 1 to fix'

# 4. a warning in a file that is new
{ echo "$META"; table "a.l4 0 2" "b.l4 0 0" "c.l4 0 1"; warn a.l4 12; warn a.l4 22; warn c.l4 5; echo "FAILED: 4 to fix"; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 1
verdict "(4) a warning in a file that is new fails" 1 'c.l4: 1 warnings, and 0 at the base' '^JUDGED: 1 to fix'

# 5. a failure line that the base did not have
{ echo "$META"; echo "  FAIL  encoding.json: target is l4-ide-build-9, and this check is with l4-ide-build-10"; table "a.l4 0 2" "b.l4 0 0"; warn a.l4 12; warn a.l4 22; echo "FAILED: 4 to fix"; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 1
verdict "(5) a failure line the base did not print fails" 1 'encoding.json: target is l4-ide-build-9' '^JUDGED: 1 to fix' 'source has no retrieved_date'

# 6. fewer failures than the base: nothing added
{ echo "$META"; table "a.l4 0 1" "b.l4 0 0"; warn a.l4 12; echo "FAILED: 2 to fix"; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 1
verdict "(6) fewer warnings than the base pass" 0 '^JUDGED: nothing added' 'a.l4: 1 warnings, and 2 at the base'

# 7. a failure that appears twice where the base had it once
{ echo "$META"; echo "$META"; table "a.l4 0 2" "b.l4 0 0"; warn a.l4 12; warn a.l4 22; echo "FAILED: 4 to fix"; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 1
verdict "(7) a failure line printed twice where the base printed it once fails" 1 'added by this change \(1\)' '^JUDGED: 1 to fix'

# 8. a count that does not match what encoding.json declares is a failure line, judged by its text
{ table "a.l4 0 3" "b.l4 0 0"; echo "  FAIL  a.l4: 3 warnings, and expected_warnings says 2"; echo "FAILED: 1 to fix"; } > "$WORK/b8.txt"
{ table "a.l4 0 4" "b.l4 0 0"; echo "  FAIL  a.l4: 4 warnings, and expected_warnings says 2"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b8.txt" 1 "$WORK/h.txt" 1
verdict "(8) a mismatch with expected_warnings that changed its numbers fails" 1 'a.l4: 4 warnings, and expected_warnings says 2' '^JUDGED: 1 to fix'

# 8b. and one that did not change passes
{ table "a.l4 0 3" "b.l4 0 0"; echo "  FAIL  a.l4: 3 warnings, and expected_warnings says 2"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b8.txt" 1 "$WORK/h.txt" 1
verdict "(8b) a mismatch that is the same as at the base passes" 0 '^JUDGED: nothing added'

# 9. the head passes: judge.sh prints check.sh's output and exits 0 without running the base
{ table "a.l4 0 0" "b.l4 0 0"; echo PASSED; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 0
verdict "(9) a passing folder passes, with no comparison" 0 '^PASSED$' '!judge:' '!JUDGED'

# 10. a folder that the base did not have: the failures count
git -C "$REPO" rm -rq "$FOLDER" && git -C "$REPO" commit -q -m "no folder at the base"
mkdir -p "$REPO/$FOLDER"
{ table "a.l4 0 1" "b.l4 0 0"; warn a.l4 12; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
put "$WORK/h.txt" 1; commit "the folder, new"
verdict "(10) a folder the base did not have has its failures counted" 1 'nothing to compare it with' 'warning at a.l4'

# 11. check.sh could not make the check: the exit status is passed on
echo "check.sh: there is no l4" > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 2
verdict "(11) a check that could not be made exits 2 and compares nothing" 2 'could not make the check' '!JUDGED'

# 12. the base could not be checked: the failures at the head count
echo "check.sh: there is no l4" > "$WORK/b12.txt"
{ table "a.l4 0 1" "b.l4 0 0"; warn a.l4 12; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b12.txt" 2 "$WORK/h.txt" 1
verdict "(12) a base that could not be checked leaves the failures at the head counted" 1 'could not make the check at HEAD\^1' 'warning at a.l4'

# 13. a line inserted above an old fault that names a line (a quotation that does not match): the same fault, one line lower
{ echo "  FAIL  a.l4:30: src:3 is not what law.txt says there"; table "a.l4 0 0"; echo "FAILED: 1 to fix"; } > "$WORK/b13.txt"
{ echo "  FAIL  a.l4:31: src:3 is not what law.txt says there"; table "a.l4 0 0"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b13.txt" 1 "$WORK/h.txt" 1
verdict "(13) an old fault that names a line is the same fault one line lower" 0 '^JUDGED: nothing added'
{ echo "  FAIL  a.l4:31: src:4 is not what law.txt says there"; table "a.l4 0 0"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b13.txt" 1 "$WORK/h.txt" 1
verdict "(13b) a different quotation that does not match is added" 1 'src:4 is not what law.txt says there' '^JUDGED: 1 to fix'

# 14. errors in the file itself, and the lines "N more ..." after the three that are printed
{ err a.l4 5; table "a.l4 1 0"; echo "FAILED: 1 to fix"; } > "$WORK/b14.txt"
{ err a.l4 6; table "a.l4 1 0"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b14.txt" 1 "$WORK/h.txt" 1
verdict "(14) the same error one line lower passes" 0 '^JUDGED: nothing added'
{ err a.l4 6; err a.l4 9; table "a.l4 2 0"; echo "FAILED: 2 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b14.txt" 1 "$WORK/h.txt" 1
verdict "(14b) a second error in the file fails" 1 'a.l4: 2 errors, and 1 at the base' '^JUDGED: 1 to fix'
{ warn a.l4 1; warn a.l4 2; warn a.l4 3; echo "  FAIL  a.l4: 2 more warnings; \`l4 run a.l4\` lists them"; table "a.l4 0 5"; echo "FAILED: 4 to fix"; } > "$WORK/b14c.txt"
{ warn a.l4 1; warn a.l4 2; warn a.l4 3; echo "  FAIL  a.l4: 1 more warnings; \`l4 run a.l4\` lists them"; table "a.l4 0 4"; echo "FAILED: 4 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b14c.txt" 1 "$WORK/h.txt" 1
verdict "(14c) five warnings at the base and four now pass" 0 '^JUDGED: nothing added'
{ warn a.l4 1; warn a.l4 2; warn a.l4 3; echo "  FAIL  a.l4: 3 more warnings; \`l4 run a.l4\` lists them"; table "a.l4 0 6"; echo "FAILED: 4 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b14c.txt" 1 "$WORK/h.txt" 1
verdict "(14d) five warnings at the base and six now fail, though only three are printed" 1 'a.l4: 6 warnings, and 5 at the base' '^JUDGED: 1 to fix'

# 15. mending failed assertions that expected_red does not declare is not an addition, and making them worse is
{ table "a.l4 0 0"; echo "  FAIL  a.l4: 5 assertions failed, and expected_red says 0"; echo "FAILED: 1 to fix"; } > "$WORK/b15.txt"
{ table "a.l4 0 0"; echo "  FAIL  a.l4: 1 assertions failed, and expected_red says 0"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b15.txt" 1 "$WORK/h.txt" 1
verdict "(15) fewer failed assertions than at the base, with the same declaration, pass" 0 '^JUDGED: nothing added'
{ table "a.l4 0 0"; echo "  FAIL  a.l4: 6 assertions failed, and expected_red says 0"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b15.txt" 1 "$WORK/h.txt" 1
verdict "(15b) more failed assertions than at the base fail" 1 'a.l4: 6 assertions failed, and expected_red says 0' '^JUDGED: 1 to fix'

# 16. deleting an expected_warnings entry: the base passed with its warnings declared, so every warning is now new
{ table "a.l4 0 2"; echo PASSED; } > "$WORK/b16.txt"
{ table "a.l4 0 2"; warn a.l4 1; warn a.l4 2; echo "FAILED: 2 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b16.txt" 0 "$WORK/h.txt" 1
verdict "(16) warnings that were declared at the base and are not now are added" 1 'a.l4: 2 warnings, and 0 at the base' '^JUDGED: 1 to fix'

# 17. a warning swapped for another in the same file
{ warn a.l4 1 "first message"; table "a.l4 0 1"; echo "FAILED: 1 to fix"; } > "$WORK/b17.txt"
{ warn a.l4 1 "another message"; table "a.l4 0 1"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b17.txt" 1 "$WORK/h.txt" 1
verdict "(17) a warning swapped for another one fails" 1 'a warning that was not there at the base: another message' '^JUDGED: 1 to fix'

# 18. check.sh printed a failure that this script did not read: it fails
{ table "a.l4 0 0"; echo "  FAIL  something"; echo "FAILED: 2 to fix"; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 1
verdict "(18) failure lines that do not add up to what check.sh says fail closed" 1 'so what it printed was not read'
{ table "a.l4 0 0"; } > "$WORK/h.txt"
scenario "$BASE" 1 "$WORK/h.txt" 1
verdict "(18b) a failing check with no failure line fails closed" 1 'so what it printed was not read'

# 19. a .l4 file renamed inside the folder is followed
printf 'line one\nline two\nline three\nline four\n' > "$REPO/$FOLDER/x.l4"
{ warn x.l4 3; table "x.l4 0 1"; echo "FAILED: 1 to fix"; } > "$WORK/b19.txt"
put "$WORK/b19.txt" 1; commit "base with x.l4"
git -C "$REPO" mv "$FOLDER/x.l4" "$FOLDER/y.l4"
{ warn y.l4 3; table "y.l4 0 1"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
put "$WORK/h.txt" 1; commit "x.l4 is y.l4"
verdict "(19) a file renamed in the change keeps its old warnings" 0 '^JUDGED: nothing added'

# 20. JUDGE_BASE_TREE keeps the checkout of the base between folders
{ table "a.l4 0 1"; warn a.l4 5; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/h.txt" 1 "$WORK/h.txt" 1
rm -rf "$WORK/bt"
JUDGE_BASE_TREE="$WORK/bt" verdict "(20) with JUDGE_BASE_TREE set, the first folder makes the checkout" 0 '^JUDGED: nothing added'
if [ -d "$WORK/bt/subjects" ]; then passed=$((passed + 1)); echo "PASS  (20b) and it is still there afterwards, for the next folder"
else failed=$((failed + 1)); echo "FAIL  (20b) the checkout of the base was not kept"; fi
JUDGE_BASE_TREE="$WORK/bt" verdict "(20c) the second folder uses it" 0 '^JUDGED: nothing added'

# 21. "line N" and the checkout's folder inside a message are not part of what the message says
{ err c.l4 6 "The imported module m has errors (line 39: x). I tried file://@ROOT@/subjects/xx/m.l4"; table "c.l4 1 0"; echo "FAILED: 1 to fix"; } > "$WORK/b21.txt"
{ err c.l4 6 "The imported module m has errors (line 41: x). I tried file://@ROOT@/subjects/xx/m.l4"; table "c.l4 1 0"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b21.txt" 1 "$WORK/h.txt" 1
verdict "(21) the same message with another line number and another checkout folder passes" 0 '^JUDGED: nothing added'

# 22. a new kind of warning when the total falls
{ warn a.l4 1 "AAA"; warn a.l4 2 "AAA"; table "a.l4 0 2"; echo "FAILED: 2 to fix"; } > "$WORK/b22.txt"
{ warn a.l4 1 "BBB"; table "a.l4 0 1"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b22.txt" 1 "$WORK/h.txt" 1
verdict "(22) a warning of a kind the file did not have fails, though there are fewer warnings than before" 1 'a warning that was not there at the base: BBB' '^JUDGED: 1 to fix'

# 23. failed assertions that rise from the same distance on the other side of the declaration
{ table "a.l4 0 0"; echo "  FAIL  a.l4: 2 assertions failed, and expected_red says 4"; echo "FAILED: 1 to fix"; } > "$WORK/b23.txt"
{ table "a.l4 0 0"; echo "  FAIL  a.l4: 6 assertions failed, and expected_red says 4"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b23.txt" 1 "$WORK/h.txt" 1
verdict "(23) four more failed assertions at the same distance from the declaration fail" 1 'a.l4: 6 assertions failed, and expected_red says 4' '^JUDGED: 1 to fix'

# 24. a tree kept from another commit is made again
rm -rf "$WORK/bt2"
{ warn a.l4 1; table "a.l4 0 1"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
{ table "a.l4 0 0"; echo PASSED; } > "$WORK/clean.txt"
scenario "$WORK/h.txt" 1 "$WORK/h.txt" 1
JUDGE_BASE_TREE="$WORK/bt2" verdict "(24) the first run, with a base that has the warning" 0 '^JUDGED: nothing added'
put "$WORK/clean.txt" 0; commit "the warning mended"
put "$WORK/h.txt" 1; commit "the warning is back"
JUDGE_BASE_TREE="$WORK/bt2" verdict "(24b) the same tree, kept from the older base, is replaced: the new base is clean, so the warning is added" 1 'a.l4: 1 warnings, and 0 at the base' '^JUDGED: 1 to fix'

# 25. a new encoding of an old subject: the subject's faults are history, nothing else is
SUBJ_OLD="subjects/xx/test/encodings/row"; NEWROW="subjects/xx/test/encodings/row2"
{ echo "  FAIL  subject.json: source has no retrieved_date"; table "a.l4 0 0"; echo "FAILED: 1 to fix"; } > "$WORK/sib.txt"
put "$WORK/sib.txt" 1 "$SUBJ_OLD"; echo '{}' > "$REPO/$SUBJ_OLD/encoding.json"; commit "the old row, with a fault of its subject"
{ echo "  FAIL  subject.json: source has no retrieved_date"; table "a.l4 0 0"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
put "$WORK/h.txt" 1 "$NEWROW"; commit "a new row"
JF="$NEWROW" verdict "(25) a new row of an old subject is not charged for the subject's fault" 0 'the faults of its subject were read from subjects/xx/test/encodings/row' '^JUDGED: nothing added'
{ echo "  FAIL  subject.json: source has no retrieved_date"; warn a.l4 1; table "a.l4 0 1"; echo "FAILED: 2 to fix"; } > "$WORK/h.txt"
put "$WORK/h.txt" 1 "$NEWROW"; commit "a warning in the new row"
JF="$NEWROW" verdict "(25b) a warning in the new row is added, and the subject's fault is not" 1 'a.l4: 1 warnings, and 0 at the base' '^JUDGED: 1 to fix' '!added by this change \(2\)'
{ echo "  FAIL  subject.json: source has no source_url"; table "a.l4 0 0"; echo "FAILED: 1 to fix"; } > "$WORK/h.txt"
put "$WORK/h.txt" 1 "$NEWROW"; commit "another fault of the subject"
JF="$NEWROW" verdict "(25c) a fault of the subject that the old row did not have is added" 1 'subject.json: source has no source_url' '^JUDGED: 1 to fix'

# 26. a file with more warnings than check.sh prints: removing the first brings an old one into view, and it is not a new one
{ warn a.l4 1 AAA; warn a.l4 2 BBB; warn a.l4 3 CCC; echo "  FAIL  a.l4: 2 more warnings; \`l4 run a.l4\` lists them"; table "a.l4 0 5"; echo "FAILED: 4 to fix"; } > "$WORK/b26.txt"
{ warn a.l4 1 BBB; warn a.l4 2 CCC; warn a.l4 3 DDD; echo "  FAIL  a.l4: 1 more warnings; \`l4 run a.l4\` lists them"; table "a.l4 0 4"; echo "FAILED: 4 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b26.txt" 1 "$WORK/h.txt" 1
verdict "(26) a warning that comes into view when another is mended is not new, when the base printed only some" 0 '^JUDGED: nothing added'

# 27/28. a stale target: history when the change leaves the row's .l4 files alone, a fault to fix when it touches one
STALE="  FAIL  encoding.json: target is l4-ide-build-9, and this check is with l4-ide-build-124"
{ echo "$STALE"; table "a.l4 0 0"; echo "FAILED: 1 to fix"; } > "$WORK/stale.txt"
scenario "$WORK/stale.txt" 1 "$WORK/stale.txt" 1
verdict "(27) a stale target is not counted when the change touches no .l4 file of the row" 0 'already failing there' '^JUDGED: nothing added'
put "$WORK/stale.txt" 1; echo "version one" > "$REPO/$FOLDER/z.l4"; commit "base, with z.l4"
echo "version two" > "$REPO/$FOLDER/z.l4"; commit "z.l4 changed"
verdict "(28) a stale target fails when the change touches a .l4 file of the row, and the message gives the line to write" 1 'added by this change \(1\)' 'write: "target": "l4-ide-build-124"' '^JUDGED: 1 to fix'
git -C "$REPO" rm -q "$FOLDER/z.l4"; commit "z.l4 deleted"
verdict "(28b) deleting a .l4 file of the row counts as touching it" 1 'write: "target": "l4-ide-build-124"'
echo "notes" > "$REPO/$FOLDER/NOTES.md"; commit "only notes"
verdict "(28c) a change to notes only leaves it history again" 0 '^JUDGED: nothing added'

# 29. warnings that an error hid: they count as added when the error is mended, and the message says why
{ err a.l4 5; table "a.l4 1 0"; echo "FAILED: 1 to fix"; } > "$WORK/b29.txt"
{ warn a.l4 7; warn a.l4 9; table "a.l4 0 2"; echo "FAILED: 2 to fix"; } > "$WORK/h.txt"
scenario "$WORK/b29.txt" 1 "$WORK/h.txt" 1
verdict "(29) warnings that appear when an error is mended are added, with the reason" 1 'a.l4: 2 warnings, and 0 at the base \(a.l4 had 1 errors at the base, which may have hidden these' '^JUDGED: 1 to fix'

# 30-34. what counts as touching a .l4 file of the row (stale target in the base and in the head)
put "$WORK/stale.txt" 1; echo "version one" > "$REPO/$FOLDER/z.l4"; commit "base, with z.l4"
git -C "$REPO" mv "$FOLDER/z.l4" "$FOLDER/z.l4.txt"; commit "z.l4 renamed to z.l4.txt"
verdict "(30) renaming a .l4 file away counts as touching it (git sees one rename, and this lists the old name too)" 1 'write: "target": "l4-ide-build-124"'
echo "version one" > "$REPO/$FOLDER/"$'caf\303\251.l4'; echo "version one" > "$REPO/$FOLDER/"$'say "hi".l4'; commit "base, with a non-ASCII name and a name with quotes"
echo "version two" > "$REPO/$FOLDER/"$'caf\303\251.l4'; commit "the non-ASCII file changed"
verdict "(31) a .l4 file with a non-ASCII name counts as touching it" 1 'write: "target": "l4-ide-build-124"'
echo "version two" > "$REPO/$FOLDER/"$'say "hi".l4'; commit "the file with quotes changed"
verdict "(31b) so does one whose name has double quotes, which git prints quoted" 1 'write: "target": "l4-ide-build-124"'
mkdir -p "$REPO/$FOLDER/notes"; echo "version one" > "$REPO/$FOLDER/notes/probe.l4"; commit "base, with notes/probe.l4"
echo "version two" > "$REPO/$FOLDER/notes/probe.l4"; commit "notes/probe.l4 changed"
verdict "(32) a .l4 file in a folder below the row is not one check.sh runs, so it leaves the stale target as history" 0 'already failing there' '^JUDGED: nothing added'
echo "version two" > "$REPO/$FOLDER/README.l4.md"; echo "x" > "$REPO/$FOLDER/old.l4.bak"; commit "files that only look like .l4"
verdict "(33) .l4.md and .l4.bak are not .l4 files" 0 '^JUDGED: nothing added'

# 34. a row that targets unstable prints no stale-target line, so a change to its .l4 files is not failed for one
{ table "a.l4 0 0"; echo "PASSED"; } > "$WORK/ok.txt"
git -C "$REPO" rm -q -r -f "$FOLDER" > /dev/null; mkdir -p "$REPO/$FOLDER"; put "$WORK/ok.txt" 0; echo "one" > "$REPO/$FOLDER/a.l4"; commit "base: an unstable row that passes"
echo "two" > "$REPO/$FOLDER/a.l4"; commit "a.l4 changed"
verdict "(34) a passing row is not judged at all" 0 '!write: "target"'

# 35. the note about warnings that an error may have hidden: only for a warning, and only when the file had no warnings at the base
{ err a.l4 5; warn a.l4 6; table "a.l4 1 1"; echo "FAILED: 2 to fix"; } > "$WORK/b35.txt"
{ warn a.l4 7; warn a.l4 9; table "a.l4 0 2"; echo "FAILED: 2 to fix"; } > "$WORK/h35.txt"
scenario "$WORK/b35.txt" 1 "$WORK/h35.txt" 1
verdict "(35) a file that had a warning at the base is not told its errors hid the new one" 1 'a.l4: 2 warnings, and 1 at the base' '^JUDGED: 1 to fix' '!may have hidden'
{ err a.l4 5 boom; err a.l4 6 bang; table "a.l4 2 0"; echo "FAILED: 2 to fix"; } > "$WORK/b36.txt"
{ err a.l4 5 crash; table "a.l4 1 0"; echo "FAILED: 1 to fix"; } > "$WORK/h36.txt"
scenario "$WORK/b36.txt" 1 "$WORK/h36.txt" 1
verdict "(36) an added error is not told that errors hid it" 1 '^JUDGED: 1 to fix' '!may have hidden'

echo
echo "$passed passed, $failed failed"
[ "$failed" -eq 0 ]
