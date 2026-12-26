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
# A folder is also listed when there is a symbolic link anywhere in its encodings folder
# at <head>, the folder of the rows, because a link could make the note a module (b.l4
# pointing at SOURCE-LICENSE.md) or a module the note.
#
# This stops with a status other than 0 when git fails: a revision that does not exist,
# or a failing listing of the tree. It never reports an empty list for that.
#
# A changed file whose name has a line break or a tab in it makes this stop with status 1:
# the list below is one folder to a line, and this does not guess at such a name.
set -euo pipefail

[ $# -eq 2 ] || { echo "usage: list-encodings.sh <base> <head>" >&2; exit 2; }

note="SOURCE-LICENSE.md"
re_row='^(subjects/.*/encodings/[^/]+)/.*$'
re_flat='^(subjects/.*/encodings)/([^/]+\.l4|encoding\.json)$'
tab=$'\t'
tmp="$(mktemp)"
trap 'rm -f "$tmp" "$tmp".*' EXIT

# The list of changed files is made by a command of its own, so that a failure of git stops this
# (a failure inside a process substitution, in the loop's input, would not be seen).
git -c core.quotePath=false diff -z --name-only --no-renames "$1" "$2" -- subjects > "$tmp.diff"

while IFS= read -r -d '' p; do
  case "$p" in
    *$'\n'* | *$'\r'* | *"$tab"*) echo "list-encodings.sh: a changed file name has a line break or a tab in it, and this does not guess at it." >&2; exit 1 ;;
  esac
  IFS=/ read -r -a c <<< "$p"
  n=${#c[@]}
  first=-1 count=0
  for ((k = 0; k < n; k++)); do
    if [ "${c[k]}" = encodings ]; then
      count=$((count + 1))
      if [ "$first" -lt 0 ] && [ "$k" -ge 2 ]; then first=$k; fi
    fi
  done
  # The note of an encoding folder: ...encodings/<row>/SOURCE-LICENSE.md, with no other folder called encodings.
  if [ "$first" -ge 0 ] && [ "$count" -eq 1 ] && [ $((first + 3)) -eq "$n" ] && [ "${c[n - 1]}" = "$note" ]; then
    printf 'N\t%s\n' "${p%/*}" >> "$tmp"
    continue
  fi
  # Any other file lists the outermost folder it is in, and the folders the earlier rule named.
  if [ "$first" -ge 0 ] && [ $((first + 2)) -lt "$n" ]; then
    folder="${c[0]}"
    for ((k = 1; k <= first + 1; k++)); do folder="$folder/${c[k]}"; done
    printf 'A\t%s\n' "$folder" >> "$tmp"
  fi
  if [[ "$p" =~ $re_row ]]; then printf 'A\t%s\n' "${BASH_REMATCH[1]}" >> "$tmp"; fi
  if [[ "$p" =~ $re_flat ]]; then printf 'A\t%s\n' "${BASH_REMATCH[1]}" >> "$tmp"; fi
done < "$tmp.diff"

LC_ALL=C awk -F'\t' '$1 == "A" { print $2 }' "$tmp" | LC_ALL=C sort -u > "$tmp.a"
LC_ALL=C awk -F'\t' '$1 == "N" { print $2 }' "$tmp" | LC_ALL=C sort -u > "$tmp.n"
LC_ALL=C comm -13 "$tmp.a" "$tmp.n" > "$tmp.only"

# A note-only folder with a symbolic link in its encodings folder is run after all.
: > "$tmp.run"
: > "$tmp.note"
while IFS= read -r folder; do
  git ls-tree -r "$2" -- "${folder%/*}" > "$tmp.ls"
  if awk '$1 == "120000" { found = 1 } END { exit !found }' "$tmp.ls"; then
    echo "$folder" >> "$tmp.run"
  else
    echo "$folder" >> "$tmp.note"
  fi
done < "$tmp.only"

{ cat "$tmp.a"; cat "$tmp.run"; } | LC_ALL=C sort -u
sed 's/^/note only, not run: /' "$tmp.note" >&2
