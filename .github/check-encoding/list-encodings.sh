#!/usr/bin/env bash
# Lists the encoding folders that check.sh has to run for a change, one per line on stdout.
#
#   list-encodings.sh <base> <head>
#
# The files are those under subjects/ that differ between the two commits. A folder is
# listed when any file in it changed. The one exception is a folder in which the only
# file that changed is its own SOURCE-LICENSE.md: a licence note cannot change what an
# encoding answers, so check.sh is not run on it, and the folder is named on stderr
# ("note only, not run: <folder>") so that the log says so.
#
# "Its own SOURCE-LICENSE.md" means the file directly in the folder, in a path with one
# folder called encodings in it: subjects/<...>/encodings/<row>/SOURCE-LICENSE.md.
# A SOURCE-LICENSE.md anywhere deeper, in a path with a second folder called encodings,
# with another name or in another case, or a folder of that name, is an ordinary file.
# Every other changed file in a folder lists it, whatever it is called, so a change to
# NOTES.md, to encoding.json or to a .l4 file runs the check as it always did.
#
# Two more conditions keep a folder from being note only, because check.sh would act on them:
#   - The note is a regular file in the folder both at <base> and at <head>. check.sh fails a
#     folder with no SOURCE-LICENSE.md, so a deleted note, a note that is now a link or a
#     submodule, or a folder that is new, is run.
#   - There is no symbolic link anywhere in the encodings folder at <head>, because a link
#     could make the note a module (b.l4 pointing at SOURCE-LICENSE.md) or a module the note.
#
# This stops with a status other than 0 when git fails: a revision that does not exist,
# or a failing listing of a tree. It never reports an empty list for that.
#
# A changed file in an encodings folder whose name has a line break or a tab in it makes this
# stop with status 1: the list below is one folder to a line, and this does not guess at such
# a name. A changed file outside every encodings folder is not this script's concern, and such a
# name is ignored as it always was.
set -euo pipefail

# Bytes, not characters: a file name that is not valid UTF-8 must still match the patterns below.
export LC_ALL=C

[ $# -eq 2 ] || { echo "usage: list-encodings.sh <base> <head>" >&2; exit 2; }

note="SOURCE-LICENSE.md"
re_row='^(subjects/.*/encodings/[^/]+)/.*$'
re_flat='^(subjects/.*/encodings)/([^/]+\.l4|encoding\.json)$'
tmp="$(mktemp)"
trap 'rm -f "$tmp" "$tmp".*' EXIT

# The list of changed files is made by a command of its own, so that a failure of git stops this
# (a failure inside a process substitution, in the loop's input, would not be seen).
git -c core.quotePath=false diff -z --name-only --no-renames "$1" "$2" -- subjects > "$tmp.diff"

old_ifs=$IFS
while IFS= read -r -d '' p; do
  # Split at the slashes, and only at those: a name may hold a line break.
  IFS=/; set -f; c=($p); set +f; IFS=$old_ifs
  n=${#c[@]}
  first=-1 count=0
  for ((k = 0; k < n; k++)); do
    if [ "${c[k]}" = encodings ]; then
      count=$((count + 1))
      if [ "$first" -lt 0 ] && [ "$k" -ge 2 ]; then first=$k; fi
    fi
  done
  [ "$first" -ge 0 ] || continue   # not in an encodings folder
  case "$p" in
    *$'\n'* | *$'\r'* | *$'\t'*) echo "list-encodings.sh: a changed file in an encodings folder has a line break or a tab in its name, and this does not guess at it." >&2; exit 1 ;;
  esac
  # The note of an encoding folder: ...encodings/<row>/SOURCE-LICENSE.md, with no other folder called encodings.
  if [ "$count" -eq 1 ] && [ $((first + 3)) -eq "$n" ] && [ "${c[n - 1]}" = "$note" ]; then
    printf 'N\t%s\n' "${p%/*}" >> "$tmp"
    continue
  fi
  # Any other file lists the outermost folder it is in, and the folders the earlier rule named.
  if [ $((first + 2)) -lt "$n" ]; then
    folder="${c[0]}"
    for ((k = 1; k <= first + 1; k++)); do folder="$folder/${c[k]}"; done
    printf 'A\t%s\n' "$folder" >> "$tmp"
  fi
  if [[ "$p" =~ $re_row ]]; then printf 'A\t%s\n' "${BASH_REMATCH[1]}" >> "$tmp"; fi
  if [[ "$p" =~ $re_flat ]]; then printf 'A\t%s\n' "${BASH_REMATCH[1]}" >> "$tmp"; fi
done < "$tmp.diff"

awk -F'\t' '$1 == "A" { print $2 }' "$tmp" | sort -u > "$tmp.a"
awk -F'\t' '$1 == "N" { print $2 }' "$tmp" | sort -u > "$tmp.n"
comm -13 "$tmp.a" "$tmp.n" > "$tmp.only"

# Each folder that could be note only is decided at once from the two trees, with two git calls in all.
git ls-tree -r -z "$1" -- subjects | tr '\0' '\n' > "$tmp.t1"
git ls-tree -r -z "$2" -- subjects | tr '\0' '\n' > "$tmp.t2"
awk -F'\t' -v note="$note" '
  function regular(mode) { return mode == "100644" || mode == "100755" }
  FILENAME == ARGV[1] { split($1, m, " "); if (regular(m[1])) base[$2] = 1; next }
  FILENAME == ARGV[2] {
    split($1, m, " ")
    if (regular(m[1])) head[$2] = 1
    if (m[1] == "120000") link[++links] = $2
    next
  }
  {
    folder = $0
    where = folder; sub(/\/[^\/]*$/, "", where); where = where "/"
    ok = ((folder "/" note) in base) && ((folder "/" note) in head)
    for (i = 1; ok && i <= links; i++) if (index(link[i], where) == 1) ok = 0
    print (ok ? "NOTE" : "RUN") "\t" folder
  }' "$tmp.t1" "$tmp.t2" "$tmp.only" > "$tmp.decided"

{ cat "$tmp.a"; awk -F'\t' '$1 == "RUN" { print $2 }' "$tmp.decided"; } | sort -u
awk -F'\t' '$1 == "NOTE" { print "note only, not run: " $2 }' "$tmp.decided" >&2
