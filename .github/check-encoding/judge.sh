#!/usr/bin/env bash
# judge.sh FOLDER [BASE]: check one encoding with check.sh, and judge the change, not the history.
#
# Run it from the root of the repository, with FOLDER relative to it, as check-encoding.yml does.
# It runs check.sh on FOLDER.
# When that passes, so does judge.sh.
# When it fails, judge.sh runs check.sh again on the same folder as it was at BASE (default HEAD^1, the commit the pull request
# is merged into), with the same builds of l4, and fails only for what the change adds:
#   - a file with more warnings (or more errors in the file itself) than it had at BASE, or a file that is new;
#   - a warning or an error whose message the file did not print at BASE, when BASE printed all of them (check.sh prints three of
#     each kind and counts the rest, so a file with more than three is judged by its count);
#   - a count that is higher, or further from what expected_red or expected_warnings declares, than it was at BASE;
#   - any other failure line (a missing field, a stale target, a quotation that does not match) that BASE did not print as often.
#     When two lines are compared, a line number after the file name, "line N" and "column N" in a message, and the folder the
#     repository is checked out in are left out, so a line inserted above an old fault does not make it new.
# What was already failing at BASE is printed and not counted: nobody is stopped by a fault they did not make, and no
# encoding.json carries a number only to let a fault through.
# One fault is never history: a stale `target`. encoding.json says the row was checked with that build (ENCODING-GUIDE.md), and a
# change that adds, changes, deletes or renames a .l4 file in the folder (not one in a folder below it: check.sh runs only the
# files directly in it) has just had the row checked with the pinned build, so it fails until the target says so, and the message
# gives the line to write. A change to the row's other files (notes, licence, provenance) leaves it printed and not counted.
# A row whose target is `unstable` has no such line and is not affected.
# A warning that appears in a file that had errors at BASE and no warnings counts as added, and the message says that the errors
# may have hidden it: a file that does not compile can print fewer warnings and failed assertions.
# A .l4 file renamed within the folder is followed.
# A folder that is new has no BASE and is judged as check.sh judges it, except for the faults of its subject: the lines that begin
# `subject.json:` or `the subject` are history when the subject has another encoding at BASE with the same line.
# A renamed folder is new.
# It judges only what check.sh prints, so a fault that check.sh does not see is not seen here either, and it fails when it cannot
# read all that check.sh printed.
# The folder at BASE is a checkout of the whole of BASE, because an encoding can quote the text of another subject. It is made once
# in JUDGE_BASE_TREE (default: a folder of its own that is removed afterwards), and a caller that checks several folders sets that
# variable to keep it between them; a tree that holds another commit than BASE is made again.
# If check.sh could not make the check (exit status 2), or could not at BASE, the verdict of the run on FOLDER stands.
# Exit status: 0 nothing added; 1 something added, or the check failed and could not be compared; 2 the check could not be made.
#
# JUDGE_ROOT (default: the repository this file is in) and JUDGE_CHECK (default: the skill's check.sh) are for test-judge.sh.
set -u -o pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="${JUDGE_ROOT:-$(cd "$HERE/../.." && pwd)}"
CHECK="${JUDGE_CHECK:-$ROOT/.claude/skills/encoding-a-subject/check.sh}"
folder="${1:?usage: judge.sh FOLDER [BASE]}"
base="${2:-HEAD^1}"
cd "$ROOT" || exit 2

tmp="$(mktemp -d "${TMPDIR:-/tmp}/judge.XXXXXX")" || { echo "judge.sh: a temporary folder could not be made" >&2; exit 2; }
basetree="${JUDGE_BASE_TREE:-$tmp/base}"
made_here=""
cleanup() {
  if [ -n "$made_here" ]; then git -C "$ROOT" worktree remove --force "$basetree" > /dev/null 2>&1 || git -C "$ROOT" worktree prune > /dev/null 2>&1; fi
  rm -rf "$tmp"
}
trap cleanup EXIT

status=0
bash "$CHECK" "$folder" > "$tmp/head.out" 2>&1 || status=$?
cat "$tmp/head.out"
[ "$status" -ne 0 ] || exit 0
if [ "$status" -ne 1 ]; then
  echo "judge: check.sh could not make the check (exit status $status), so there is nothing to compare."
  exit "$status"
fi

# Fail closed: every failure line must be one that was counted, so that a change in what check.sh prints cannot make this pass.
printed="$(LC_ALL=C grep -c '^  FAIL  ' "$tmp/head.out")"
said="$(LC_ALL=C sed -n 's/^FAILED: \([0-9][0-9]*\) to fix.*/\1/p' "$tmp/head.out" | tail -n 1)"
if [ -z "$said" ] || [ "$printed" != "$said" ]; then
  echo
  echo "judge: check.sh printed $printed failure lines and said ${said:-nothing} to fix, so what it printed was not read, and the failures above count."
  exit 1
fi

# records FILE CHECKOUT [RENAMES]: what check.sh printed, as tab-separated records (CHECKOUT: the folder the repository is in, left
# out of messages; RENAMES: lines "old<TAB>new" for files renamed since BASE):
#   DIAG file kind message         a warning or an error in the file itself, without its line number
#   MORE file kind n               "n more warnings|errors" after the three it printed
#   MISM file|what distance text got   a count that is not what expected_red or expected_warnings says, and how far off it is
#   FAIL text                      any other failure line, without a line number after the file name
records() {
  LC_ALL=C awk -v root="$2" -v map="${3:-}" '
    BEGIN { if (map != "") while ((getline line < map) > 0) { split(line, a, "\t"); ren[a[1]] = a[2] } }
    function mapf(f) { return (f in ren) ? ren[f] : f }
    function clean(m,    i, out) {
      if (root != "") { out = ""; while ((i = index(m, root)) > 0) { out = out substr(m, 1, i - 1) "<root>"; m = substr(m, i + length(root)) }; m = out m }
      gsub(/line [0-9]+/, "line N", m); gsub(/column [0-9]+/, "column N", m)
      return m
    }
    /^  FAIL  / {
      t = substr($0, 9); sub(/\r$/, "", t)
      if (match(t, /^[^ :]+: (warning|error) at [^ :]+:[0-9]+: /)) {
        f = t; sub(/: .*/, "", f)
        kind = (t ~ /^[^ :]+: warning at /) ? "warning" : "error"
        print "DIAG\t" mapf(f) "\t" kind "\t" clean(substr(t, RSTART + RLENGTH)); next
      }
      if (match(t, /^[^ :]+: [0-9]+ more (warnings|errors); /)) {
        f = t; sub(/: .*/, "", f)
        n = split(t, p, " ")
        print "MORE\t" mapf(f) "\t" ((t ~ / more warnings; /) ? "warning" : "error") "\t" p[2]; next
      }
      if (match(t, /^[^ :]+: [0-9]+ (assertions failed|assertions refused|warnings), and (expected_red|expected_warnings) says [0-9]+$/)) {
        n = split(t, p, " ")
        f = p[1]; sub(/:$/, "", f)
        what = (t ~ /assertions failed/) ? "failed" : ((t ~ /assertions refused/) ? "refused" : "warnings")
        d = p[2] - p[n]; if (d < 0) d = -d
        print "MISM\t" mapf(f) "|" what "\t" d "\t" t "\t" p[2]; next
      }
      if (match(t, /^[^ :]+:[0-9]+: /)) { f = t; sub(/:.*/, "", f); t = mapf(f) ": " substr(t, RLENGTH + 1) }
      else if (match(t, /^[^ :]+\.l4: /)) { f = t; sub(/: .*/, "", f); t = mapf(f) ": " substr(t, RLENGTH + 1) }
      else if (match(t, /^[^ :]+\.l4 /)) { f = t; sub(/ .*/, "", f); t = mapf(f) " " substr(t, RLENGTH + 1) }
      print "FAIL\t" clean(t)
    }' "$1"
}

# The commit BASE names, and a checkout of it.
basecommit="$(git rev-parse --verify --quiet "$base^{commit}")" || {
  echo
  echo "judge: $base is not a commit here, so there is nothing to compare with: the failures above count."
  exit 1
}
if [ -d "$basetree" ] && [ "$(git -C "$basetree" rev-parse HEAD 2> /dev/null)" != "$basecommit" ]; then
  # Another commit than BASE (a tree kept from an earlier pull request): make it again. Only git removes it, and only a worktree.
  if ! git -C "$ROOT" worktree remove --force "$basetree" > /dev/null 2>&1; then
    echo
    echo "judge: $basetree holds another commit than $base and is not a worktree that git can remove, so the failures above count."
    exit 1
  fi
fi
if [ ! -d "$basetree/subjects" ]; then
  if ! git worktree add -q --detach "$basetree" "$basecommit" > "$tmp/worktree.out" 2>&1; then
    echo
    echo "judge: $base could not be checked out ($(head -n 1 "$tmp/worktree.out")), so the failures above count."
    exit 1
  fi
  [ -n "${JUDGE_BASE_TREE:-}" ] || made_here=yes   # a tree the caller named is kept for the next folder
fi

subject="${folder%%/encodings/*}"
sibling=""
if [ "$subject" = "$folder" ]; then
  echo
  echo "judge: $folder is not a folder of an encoding, so there is nothing to compare it with: the failures above count."
  exit 1
elif git cat-file -e "$basecommit:$folder" 2> /dev/null; then
  target="$folder"
elif git cat-file -e "$basecommit:$subject" 2> /dev/null; then
  # A new encoding of an old subject: the faults of the subject are history, and are read from the subject's smallest other encoding.
  sibling="$(git ls-tree -r --name-only "$basecommit" -- "$subject" | LC_ALL=C awk '
    /\/encoding\.json$/ { d = $0; sub(/\/encoding\.json$/, "", d); row[d] = 1; next }
    /\.l4$/ { d = $0; sub(/\/[^\/]*$/, "", d); n[d]++ }
    END { best = ""; for (d in row) if (best == "" || n[d] + 0 < n[best] + 0 || (n[d] + 0 == n[best] + 0 && d < best)) best = d; print best }')"
  if [ -z "$sibling" ]; then
    echo
    echo "judge: this folder is not in $base, and its subject has no encoding there, so the failures above count."
    exit 1
  fi
  target="$sibling"
else
  echo
  echo "judge: this folder is not in $base, so there is nothing to compare it with: the failures above count."
  exit 1
fi

bstatus=0
bash "$CHECK" "$basetree/$target" > "$tmp/base.out" 2>&1 || bstatus=$?
if [ "$bstatus" -gt 1 ]; then
  echo
  echo "judge: check.sh could not make the check at $base (exit status $bstatus), so the failures above count."
  exit 1
fi

# .l4 files renamed inside the folder since BASE: "old name<TAB>new name"
: > "$tmp/renames.txt"
if [ -z "$sibling" ]; then
  git diff --name-status -M "$basecommit" HEAD -- "$folder" 2> /dev/null | LC_ALL=C awk -F'\t' '
    $1 ~ /^R/ { o = $2; n = $3; od = o; nd = n; sub(/[^\/]*$/, "", od); sub(/[^\/]*$/, "", nd); sub(/.*\//, "", o); sub(/.*\//, "", n)
                if (od == nd) print o "\t" n }' > "$tmp/renames.txt"
fi

# Does the change touch a .l4 file of the folder (added, changed, deleted or renamed)?
l4changed=""
if [ -z "$sibling" ]; then
  # -z: git quotes a name that has a quote, a backslash or a control character even with core.quotePath=false
  if ! git diff -z --no-renames --name-only "$basecommit" HEAD -- "$folder" > "$tmp/changed.z" 2> /dev/null || ! tr '\0' '\n' < "$tmp/changed.z" > "$tmp/changed.txt"; then
    echo
    echo "judge: the files this change touches in $folder could not be listed, so the failures above count."
    exit 1
  fi
  [ "$(LC_ALL=C awk -v prefix="$folder/" 'index($0, prefix) == 1 { r = substr($0, length(prefix) + 1); if (r !~ /\// && r ~ /\.l4$/) c++ } END { print c + 0 }' "$tmp/changed.txt")" -eq 0 ] || l4changed=1
fi

records "$tmp/base.out" "$basetree" "$tmp/renames.txt" > "$tmp/base.rec"
[ -z "$sibling" ] || { LC_ALL=C awk -F'\t' '$1 == "FAIL" && ($2 ~ /^subject\.json: / || $2 ~ /^the subject/)' "$tmp/base.rec" > "$tmp/base.sub" && mv "$tmp/base.sub" "$tmp/base.rec"; }
records "$tmp/head.out" "$ROOT" > "$tmp/head.rec"
if [ "$(wc -l < "$tmp/head.rec" | tr -d ' ')" != "$printed" ]; then
  echo
  echo "judge: $printed failure lines were printed and $(wc -l < "$tmp/head.rec" | tr -d ' ') were read, so the failures above count."
  exit 1
fi
if ! LC_ALL=C awk -F'\t' -v basefile="$tmp/base.rec" -v l4changed="$l4changed" '
  FILENAME == basefile {   # not FNR == NR: that is also true of the head when the base file is empty
    if ($1 == "DIAG") { bT[$2 SUBSEP $3]++; bM[$2 SUBSEP $3 SUBSEP $4]++ }
    else if ($1 == "MORE") { bT[$2 SUBSEP $3] += $4; bMore[$2 SUBSEP $3] = 1 }
    else if ($1 == "MISM") { bD[$2] = $3; bG[$2] = $5 }
    else if ($1 == "FAIL") bF[$2]++
    next
  }
  function emit(status, text, file, kind) { n++; st[n] = status; tx[n] = text; fl[n] = file; wk[n] = kind }
  $1 == "DIAG" { k = $2 SUBSEP $3; hT[k]++; keys[k] = 1; hM[k SUBSEP $4]++; msg[k SUBSEP $4] = 1; next }
  $1 == "MORE" { k = $2 SUBSEP $3; hT[k] += $4; keys[k] = 1; next }
  $1 == "MISM" { f = $2; sub(/\|.*/, "", f); worse = ($3 + 0 > bD[$2] + 0) || ($2 in bG && $5 + 0 > bG[$2] + 0); emit(worse ? "ADDED" : "BEFORE", $4, f); next }
  $1 == "FAIL" {
    seen[$2]++
    if (l4changed != "" && $2 ~ /^encoding\.json: target is .*, and this check is with l4-ide-build-[0-9]+$/) {
      w = split($2, parts, " ")
      emit("ADDED", $2 ". This change touches a .l4 file of the row, so write: \"target\": \"" parts[w] "\"", "")
    } else emit((seen[$2] > bF[$2]) ? "ADDED" : "BEFORE", $2, "")
    next
  }
  END {
    for (k in keys) {
      split(k, a, SUBSEP); f = a[1]; kind = a[2]; h = hT[k]; b = bT[k] + 0
      if (h > b) { emit("ADDED", f ": " h " " kind "s, and " b " at the base", f, kind); continue }
      swapped = ""
      if (!(k in bMore)) for (m in msg) { split(m, c, SUBSEP); if (c[1] == f && c[2] == kind && hM[m] > bM[m]) swapped = c[3] }
      if (swapped != "") emit("ADDED", f ": a " kind " that was not there at the base: " substr(swapped, 1, 120), f)
      else emit("BEFORE", f ": " h " " kind "s, and " b " at the base", f)
    }
    for (i = 1; i <= n; i++) {
      t = tx[i]; e = bT[fl[i] SUBSEP "error"] + 0
      if (st[i] == "ADDED" && fl[i] != "" && wk[i] == "warning" && e > hT[fl[i] SUBSEP "error"] + 0 && bT[fl[i] SUBSEP "warning"] + 0 == 0)
        t = t " (" fl[i] " had " e " errors at the base, which may have hidden these: a file that does not compile can print fewer warnings and failed assertions)"
      print st[i] "\t" t
    }
  }' "$tmp/base.rec" "$tmp/head.rec" > "$tmp/verdict.raw"; then
  echo
  echo "judge: the comparison failed to run, so the failures above count."
  exit 1
fi
LC_ALL=C sort "$tmp/verdict.raw" > "$tmp/verdict.txt"

added="$(LC_ALL=C grep -c '^ADDED' "$tmp/verdict.txt")"
before="$(LC_ALL=C grep -c '^BEFORE' "$tmp/verdict.txt")"
if [ $((added + before)) -eq 0 ]; then
  echo
  echo "judge: nothing that check.sh printed could be compared, so the failures above count."
  exit 1
fi
echo
echo "judge: compared with $base, checked with the same builds of l4"
[ -z "$sibling" ] || echo "  (this folder is new: the faults of its subject were read from $sibling at $base)"
if [ "$before" -gt 0 ]; then
  echo "  already failing there, so not counted ($before):"
  LC_ALL=C grep '^BEFORE' "$tmp/verdict.txt" | cut -f2 | cut -c1-200 | head -n 40 | sed 's/^/    /'
  [ "$before" -le 40 ] || echo "    ... and $((before - 40)) more"
fi
if [ "$added" -gt 0 ]; then
  echo "  added by this change ($added):"
  LC_ALL=C grep '^ADDED' "$tmp/verdict.txt" | cut -f2 | cut -c1-600 | sed 's/^/    /'
  echo "JUDGED: $added to fix, that this change adds"
  exit 1
fi
echo "JUDGED: nothing added by this change"
exit 0
