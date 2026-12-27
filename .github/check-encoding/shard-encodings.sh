#!/usr/bin/env bash
# Splits the encoding folders a pull request changes into shards for the check-encoding workflow.
#
#   shard-encodings.sh <file> <size> <most>
#
# <file> holds one encoding folder per line (the output of list-encodings.sh). Run it from the
# root of the repository: a line that names no folder there is dropped, as the check always did.
# On stdout it prints one JSON array, one object to a shard of at most <size> folders:
#
#   [{"shard":1,"folders":"subjects/a/encodings/x subjects/b/encodings/y"},{"shard":2,"folders":"..."}]
#
# With no folder left it prints [].
#
# A line that names no folder is dropped, and the log says so ("gone, not run: <folder>"): the
# pull request deleted it. Every other line must name a folder under subjects/, with a folder
# called encodings in the path and no "." or ".." component.
# A name with a character outside the list below is refused whether or not the folder exists.
#
# It stops with status 1, and prints nothing on stdout, in three cases, so that a change is never
# reported as checked when part of it was not:
#   - more than <most> folders are left: the message says how many, and that the change must be split;
#   - a folder name has a character outside letters, digits, dot, underscore, hyphen and slash.
#     The names are passed on to a shell, and a name with anything else is not guessed at;
#   - a folder that exists is not under subjects/<...>/encodings/, or has a "." or ".." component.
set -euo pipefail
export LC_ALL=C

[ $# -eq 3 ] || { echo "usage: shard-encodings.sh <file> <size> <most>" >&2; exit 2; }
file=$1 size=$2 most=$3
for n in "$size" "$most"; do
  case $n in *[!0-9]*|"") echo "shard-encodings.sh: <size> and <most> must be numbers" >&2; exit 2 ;; esac
  [ "${#n}" -le 9 ] || { echo "shard-encodings.sh: <size> and <most> must be at most nine digits" >&2; exit 2; }
done
[ "$size" -ge 1 ] || { echo "shard-encodings.sh: <size> must be at least 1" >&2; exit 2; }

folders=()
while IFS= read -r folder || [ -n "$folder" ]; do
  [ -n "$folder" ] || continue
  # The character test comes first, so that a list with CRLF line endings (every name ends in a carriage return, and none is a folder) is refused and not dropped as "gone".
  case $folder in
    *[!A-Za-z0-9._/-]*) echo "shard-encodings.sh: the encoding folder name '$folder' has a character this check does not pass on to a shell; it was not checked. Rename it with only letters, digits, dot, underscore, hyphen and slash." >&2; exit 1 ;;
  esac
  if [ ! -d "$folder" ]; then echo "gone, not run: $folder" >&2; continue; fi
  case $folder in
    subjects/*/encodings/*) ;;
    *) echo "shard-encodings.sh: '$folder' is not a folder of the form subjects/<...>/encodings/<row>; it was not checked." >&2; exit 1 ;;
  esac
  case /$folder/ in
    */./*|*/../*|*//*) echo "shard-encodings.sh: '$folder' has a '.', '..' or empty component; it was not checked." >&2; exit 1 ;;
  esac
  folders+=("$folder")
done < "$file"

if [ "${#folders[@]}" -gt "$most" ]; then
  echo "This changes ${#folders[@]} encodings, and the most this check runs in one pull request is $most. None of them was checked as a sweep: split the change into pull requests of at most $most." >&2
  exit 1
fi

if [ "${#folders[@]}" -eq 0 ]; then echo '[]'; exit 0; fi

printf '%s\n' "${folders[@]}" | jq -R -s -c --argjson size "$size" '
  split("\n")[:-1] as $a
  | [range(0; $a | length; $size) as $i | {shard: (($i / $size | floor) + 1), folders: ($a[$i:$i + $size] | join(" "))}]'
