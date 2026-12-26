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
# A changed file whose name has a line break or a tab in it makes this stop with status 1:
# the list below is one folder to a line, and this does not guess at such a name.
set -euo pipefail

[ $# -eq 2 ] || { echo "usage: list-encodings.sh <base> <head>" >&2; exit 2; }

note="SOURCE-LICENSE.md"
re_row='^(subjects/.*/encodings/[^/]+)/.*$'
re_flat='^(subjects/.*/encodings)/([^/]+\.l4|encoding\.json)$'
tab=$'\t'
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT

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
done < <(git -c core.quotePath=false diff -z --name-only --no-renames "$1" "$2" -- subjects)

LC_ALL=C awk -F'\t' '$1 == "A" { print $2 }' "$tmp" | LC_ALL=C sort -u > "$tmp.a"
LC_ALL=C awk -F'\t' '$1 == "N" { print $2 }' "$tmp" | LC_ALL=C sort -u > "$tmp.n"
cat "$tmp.a"
LC_ALL=C comm -13 "$tmp.a" "$tmp.n" | sed 's/^/note only, not run: /' >&2
rm -f "$tmp.a" "$tmp.n"
