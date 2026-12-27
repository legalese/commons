#!/usr/bin/env bash
# Tests shard-encodings.sh on small folder trees made for the purpose. Exits 1 if any case is wrong.
#
#   test-shard-encodings.sh
set -uo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
script="$here/shard-encodings.sh"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
failed=0 total=0

mkdir -p "$work/r" && cd "$work/r" || exit 2
for n in 01 02 03 04 05; do mkdir -p "subjects/xx/act$n/encodings/row"; done
mkdir -p 'subjects/xx/a b/encodings/row' 'subjects/xx/a;b/encodings/row' 'subjects/xx/$x/encodings/row' 'subjects/xx/é/encodings/row' elsewhere/encodings/row

# case NAME LIST SIZE MOST EXPECTED-STDOUT EXPECTED-STATUS
case_() {
  local name=$1 list=$2 size=$3 most=$4 want=$5 want_status=$6 out status
  total=$((total + 1))
  printf '%b' "$list" > "$work/list.txt"
  out="$("$script" "$work/list.txt" "$size" "$most" 2> /dev/null)"; status=$?
  if [ "$out" = "$want" ] && [ "$status" -eq "$want_status" ]; then printf 'ok    %s\n' "$name"
  else failed=$((failed + 1)); printf 'FAIL  %s (status %s, stdout [%s], wanted status %s, stdout [%s])\n' "$name" "$status" "$out" "$want_status" "$want"; fi
}

a=subjects/xx/act01/encodings/row b=subjects/xx/act02/encodings/row c=subjects/xx/act03/encodings/row
d=subjects/xx/act04/encodings/row e=subjects/xx/act05/encodings/row

case_ "no folder"                    ""                                     2 10 '[]' 0
case_ "one folder"                   "$a\n"                                 2 10 '[{"shard":1,"folders":"'"$a"'"}]' 0
case_ "exactly one shard"            "$a\n$b\n"                             2 10 '[{"shard":1,"folders":"'"$a $b"'"}]' 0
case_ "one more than a shard"        "$a\n$b\n$c\n"                         2 10 '[{"shard":1,"folders":"'"$a $b"'"},{"shard":2,"folders":"'"$c"'"}]' 0
case_ "five folders, shards of two"  "$a\n$b\n$c\n$d\n$e\n"                 2 10 '[{"shard":1,"folders":"'"$a $b"'"},{"shard":2,"folders":"'"$c $d"'"},{"shard":3,"folders":"'"$e"'"}]' 0
case_ "no final newline"             "$a\n$b"                               2 10 '[{"shard":1,"folders":"'"$a $b"'"}]' 0
case_ "a deleted folder is dropped"  "$a\nsubjects/xx/gone/encodings/row\n$b\n" 2 10 '[{"shard":1,"folders":"'"$a $b"'"}]' 0
case_ "at the most"                  "$a\n$b\n$c\n"                         2 3 '[{"shard":1,"folders":"'"$a $b"'"},{"shard":2,"folders":"'"$c"'"}]' 0
case_ "over the most stops"          "$a\n$b\n$c\n"                         2 2 '' 1
case_ "a deleted folder is not counted against the most" "$a\n$b\nsubjects/xx/gone/encodings/row\n" 2 2 '[{"shard":1,"folders":"'"$a $b"'"}]' 0
case_ "a space in a name stops"      "$a\nsubjects/xx/a b/encodings/row\n"   2 10 '' 1
case_ "a semicolon in a name stops"  "$a\nsubjects/xx/a;b/encodings/row\n"   2 10 '' 1
case_ "a dollar sign in a name stops" "subjects/xx/\$x/encodings/row\n"       2 10 '' 1
case_ "a non-ASCII name stops"       "subjects/xx/é/encodings/row\n"           2 10 '' 1
case_ "a deleted folder with a refused name stops" "$a\nsubjects/xx/gone é/encodings/row\n" 2 10 '' 1
case_ "CRLF line endings stop"       "$a\r\n$b\r\n"                          2 10 '' 1
case_ "a folder outside subjects stops" "elsewhere/encodings/row\n"            2 10 '' 1
case_ "a dot-dot component stops"    "subjects/xx/act01/../act02/encodings/row\n" 2 10 '' 1
case_ "a name beginning with a hyphen that names no folder is dropped" "-r\n"  2 10 '[]' 0
case_ "an empty most stops"          "$a\n"                                    2 "" '' 2
case_ "a most of twenty digits stops" "$a\n"                                   2 99999999999999999999 '' 2
case_ "size 0 stops"                 "$a\n"                                 0 10 '' 2
case_ "a word for the size stops"    "$a\n"                                 two 10 '' 2

printf '\n%s of %s cases passed.\n' "$((total - failed))" "$total"
[ "$failed" -eq 0 ]
