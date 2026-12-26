#!/usr/bin/env bash
# Tests list-encodings.sh on small repositories made for the purpose.
# Each case sets up a change, then says which folders must be listed and which must be
# named "note only, not run". It exits 1 if any case is wrong.
#
#   test-list-encodings.sh
set -uo pipefail
export LC_ALL=en_US.UTF-8   # the script sets its own; this makes the cases show it

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
script="$here/list-encodings.sh"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

row1=subjects/xx/act/encodings/row1
row2=subjects/xx/act/encodings/row2
row3=subjects/xx/act/encodings/row3
failed=0
total=0

# stops: the script, run as given, must exit with a status other than 0 and print nothing on stdout.
stops() { # NAME ARGS...
  local name="$1" out status; shift
  total=$((total + 1))
  out="$("$script" "$@" 2> /dev/null)"; status=$?
  if [ "$status" -ne 0 ] && [ -z "$out" ]; then printf 'ok    %s\n' "$name"; else failed=$((failed + 1)); printf 'FAIL  %s (status %s, stdout [%s])\n' "$name" "$status" "$out"; fi
}

shim() { # SUBCOMMAND: put a git on PATH that fails when asked for SUBCOMMAND and is the real git otherwise
  local real; real="$(command -v git)"
  mkdir -p "$work/shim"
  printf '#!/bin/sh\nfor a in "$@"; do [ "$a" = "%s" ] && exit 3; done\nexec "%s" "$@"\n' "$1" "$real" > "$work/shim/git"
  chmod +x "$work/shim/git"
}

L1="$row1 "; L2="$row2 "; L12="$row1 $row2 "; NONE=""

# repo: a fresh repository with one encoding folder or two, one commit, and the working tree on it.
repo() {
  rm -rf "$work/r"; mkdir -p "$work/r"; cd "$work/r" || exit 2
  git init -q -b main .
  git config user.name test; git config user.email test@example.com; git config commit.gpgsign false
  mkdir -p "$row1" "$row2" subjects/xx/act/registers/source-bundle
  for f in a.l4 b.l4 encoding.json NOTES.md SOURCE-LICENSE.md; do echo "$f" > "$row1/$f"; done
  for f in c.l4 encoding.json SOURCE-LICENSE.md; do echo "$f" > "$row2/$f"; done
  echo "licence" > subjects/xx/act/SOURCE-LICENSE.md
  echo "text" > subjects/xx/act/registers/source-bundle/X.txt
  git add -A; git commit -q -m base
}

# The changes are made in the index and not in the working tree, so that the cases do not depend on the
# file system (a case-insensitive one would make "source-license.md" the same file as the note).
put() { # PATH [CONTENT]: add or change a file
  git update-index --add --cacheinfo "100644,$(printf '%s' "${2:-new}" | git hash-object -w --stdin),$1"
}
put_link() { # PATH TARGET: add or change a symbolic link
  git update-index --add --cacheinfo "120000,$(printf '%s' "$2" | git hash-object -w --stdin),$1"
}
put_gitlink() { # PATH: add or change a submodule entry
  git update-index --add --cacheinfo "160000,$(printf 'x' | git hash-object -w --stdin),$1"
}
del() { # PATH: remove a file
  git update-index --force-remove -- "$1"
}

# check NAME "listed folders" "note-only folders": commit what is in the index and run the script on that change.
check() {
  local name="$1" want_list="$2" want_note="$3" out err status
  total=$((total + 1))
  git commit -q -m change --allow-empty
  out="$("$script" HEAD~1 HEAD 2> "$work/err")"; status=$?
  err="$(sed -n 's/^note only, not run: //p' "$work/err" | sort | tr '\n' ' ')"
  out="$(printf '%s' "$out" | sort | tr '\n' ' ')"
  if [ "$status" -ne 0 ] || [ "$out" != "$want_list" ] || [ "$err" != "$want_note" ]; then
    failed=$((failed + 1))
    printf 'FAIL  %s\n      status %s\n      listed    [%s]\n      want      [%s]\n      note only [%s]\n      want      [%s]\n' "$name" "$status" "$out" "$want_list" "$err" "$want_note"
  else
    printf 'ok    %s\n' "$name"
  fi
}

# refuses NAME: the change must make the script stop with status 1.
refuses() {
  local name="$1" status
  total=$((total + 1))
  git commit -q -m change --allow-empty
  "$script" HEAD~1 HEAD > /dev/null 2>&1; status=$?
  if [ "$status" -eq 1 ]; then printf 'ok    %s\n' "$name"; else failed=$((failed + 1)); printf 'FAIL  %s (status %s, wanted 1)\n' "$name" "$status"; fi
}


# The cases the rule is for.

repo; put "$row1/SOURCE-LICENSE.md" changed;                                    check "the note alone is not run"            "$NONE" "$L1"
repo; put "$row1/SOURCE-LICENSE.md" changed; put "$row2/SOURCE-LICENSE.md" changed; check "two notes alone are not run"     "$NONE" "$L12"
repo; del "$row1/SOURCE-LICENSE.md";                                            check "the note deleted alone runs the folder (check.sh needs it)" "$L1" "$NONE"
repo; put "$row3/SOURCE-LICENSE.md";                                            check "a new folder with only a note runs" "$row3 " "$NONE"
repo; put "$row1/a.l4" changed;                                                 check "a .l4 file runs the folder"           "$L1" "$NONE"
repo; put "$row1/NOTES.md" changed;                                             check "NOTES.md runs the folder"             "$L1" "$NONE"
repo; put "$row1/encoding.json" changed;                                        check "encoding.json runs the folder"        "$L1" "$NONE"
repo; put "$row1/SOURCE-LICENSE.md" changed; put "$row1/a.l4" changed;          check "the note and a .l4 run the folder"    "$L1" "$NONE"
repo; put "$row1/SOURCE-LICENSE.md" changed; put "$row1/NOTES.md" changed;      check "the note and NOTES.md run the folder" "$L1" "$NONE"
repo; put "$row1/SOURCE-LICENSE.md" changed; put "$row1/encoding.json" changed; check "the note and encoding.json run the folder" "$L1" "$NONE"
repo; put "$row1/SOURCE-LICENSE.md" changed; put "$row2/c.l4" changed;          check "one folder note only, the other changed" "$L2" "$L1"

# Changes that are not in an encoding folder are as they were: not listed, not named.
repo; put "subjects/xx/act/SOURCE-LICENSE.md" changed;                          check "the subject's own note is no encoding" "$NONE" "$NONE"
repo; put "subjects/xx/act/registers/source-bundle/X.txt" changed;              check "a deposited text is no encoding"       "$NONE" "$NONE"
repo; put "subjects/xx/act/encodings/loose.l4";                                 check "a .l4 file directly in encodings/ lists encodings/" "subjects/xx/act/encodings " "$NONE"
repo; put "subjects/xx/act/encodings/SOURCE-LICENSE.md";                        check "a note directly in encodings/ is nothing" "$NONE" "$NONE"

# Ways to slip a change past the rule. Each must still run the folder.
repo; del "$row1/a.l4"; del "$row1/SOURCE-LICENSE.md"; put "$row1/SOURCE-LICENSE.md" a.l4; check "a .l4 renamed to SOURCE-LICENSE.md" "$L1" "$NONE"
repo; put "$row1/SOURCE-LICENSE.md.l4";                                         check "a file called SOURCE-LICENSE.md.l4"   "$L1" "$NONE"
repo; put "$row1/source-license.md";                                            check "the note in another case"             "$L1" "$NONE"
repo; put "$row1/SOURCE-LICENSE.md ";                                           check "the note with a space after it"       "$L1" "$NONE"
repo; put "$row1/sub/SOURCE-LICENSE.md";                                        check "a note one folder deeper"             "$L1" "$NONE"
repo; put "$row1/sub/m.l4";                                                     check "a .l4 file one folder deeper"         "$L1" "$NONE"
repo; put "$row3/SOURCE-LICENSE.md/m.l4";                                       check "a folder called SOURCE-LICENSE.md holding a .l4" "$row3 " "$NONE"
repo; put "$row1/encodings/inner/SOURCE-LICENSE.md";                            check "a note in a second folder called encodings" "$row1 $row1/encodings/inner " "$NONE"
repo; put "subjects/xx/act/encodings/encodings/SOURCE-LICENSE.md";                  check "a note in a folder called encodings" "subjects/xx/act/encodings/encodings " "$NONE"
repo; put "$row1/encodings/inner/m.l4";                                         check "a .l4 in a second folder called encodings" "$row1 $row1/encodings/inner " "$NONE"
repo; del "$row1/b.l4";                                                         check "a deleted .l4 runs the folder"        "$L1" "$NONE"
repo; put_link "$row1/SOURCE-LICENSE.md" a.l4;                                  check "the note made a link runs the folder" "$L1" "$NONE"
repo; put "$row1/$(printf 'a\nb.l4')";                                          refuses "a file name with a line break"
repo; put "$row1/$(printf 'a\tb.l4')";                                          refuses "a file name with a tab"


# A symbolic link in the encodings folder makes the note a possible module, so its folder runs.
repo; put_link "$row1/b.l4" SOURCE-LICENSE.md; git commit -q -m link; put "$row1/SOURCE-LICENSE.md" changed; check "a .l4 that is a link to the note, the note changed" "$L1" "$NONE"
repo; put_link "$row2/n.l4" ../row1/SOURCE-LICENSE.md; git commit -q -m link; put "$row1/SOURCE-LICENSE.md" changed; check "a link in another folder to the note, the note changed" "$L1" "$NONE"
repo; put_link "$row1/b.l4" SOURCE-LICENSE.md; git commit -q -m link; del "$row1/SOURCE-LICENSE.md"; check "a link to the note, the note deleted" "$L1" "$NONE"
repo; put_link "subjects/xx/act/registers/source-bundle/L.txt" X.txt; git commit -q -m link; put "$row1/SOURCE-LICENSE.md" changed; check "a link outside the encodings folder does not matter" "$NONE" "$L1"

# When git fails the script stops: it does not report an empty list.
repo; put "$row1/a.l4" changed; git commit -q -m change
stops "a revision that does not exist (base)" nosuch HEAD
stops "a revision that does not exist (head)" HEAD nosuch
stops "no arguments"
shim diff;     PATH="$work/shim:$PATH" stops "git diff failing" HEAD~1 HEAD
repo; put "$row1/SOURCE-LICENSE.md" changed; git commit -q -m change
shim ls-tree;  PATH="$work/shim:$PATH" stops "git ls-tree failing" HEAD~1 HEAD


# What check.sh needs of the note, and what a folder outside the encodings does not matter to.
repo; put "$row1/SOURCE-LICENSE.md" "";                                         check "the note emptied is still only the note" "$NONE" "$L1"
repo; git update-index --add --cacheinfo "100755,$(printf 'changed' | git hash-object -w --stdin),$row1/SOURCE-LICENSE.md"; check "the note made executable is still only the note" "$NONE" "$L1"
repo; put_gitlink "$row1/SOURCE-LICENSE.md";                                    check "the note made a submodule entry runs the folder" "$L1" "$NONE"
repo; put "subjects/xx/act/registers/$(printf 'a\tb.txt')";                     check "a tab in a name outside an encodings folder is ignored" "$NONE" "$NONE"
repo; put "subjects/xx/act/registers/$(printf 'a\nb.txt')";                     check "a line break in a name outside an encodings folder is ignored" "$NONE" "$NONE"

# A name that is not valid UTF-8, whatever the locale of the caller.
repo; LC_ALL=en_US.UTF-8 put "subjects/xx/act/encodings/r$(printf '\377')z.l4"; check "an invalid UTF-8 .l4 name directly in encodings/ lists encodings/" "subjects/xx/act/encodings " "$NONE"
repo; put "$row1/r$(printf '\377')z.l4";                                         check "an invalid UTF-8 name in a row lists the row" "$L1" "$NONE"

# Many note-only folders at once (the cost must not grow with the folders times the tree).
repo
many=600
mkdir -p "$work/blobs"; blob="$(printf 'text' | git hash-object -w --stdin)"; blob2="$(printf 'changed' | git hash-object -w --stdin)"
for ((i = 0; i < many; i++)); do
  printf '100644 %s\t%s\n100644 %s\t%s\n' "$blob" "subjects/xx/many/encodings/r$i/SOURCE-LICENSE.md" "$blob" "subjects/xx/many/encodings/r$i/encoding.json"
done | git update-index --add --index-info
git commit -q -m many
for ((i = 0; i < many; i++)); do printf '100644 %s\t%s\n' "$blob2" "subjects/xx/many/encodings/r$i/SOURCE-LICENSE.md"; done | git update-index --index-info
total=$((total + 1))
git commit -q -m "change"
out="$("$script" HEAD~1 HEAD 2> "$work/err")"; status=$?
noted="$(grep -c '^note only, not run: ' "$work/err")"
if [ "$status" -eq 0 ] && [ -z "$out" ] && [ "$noted" -eq "$many" ]; then printf 'ok    %s note-only folders at once\n' "$many"; else failed=$((failed + 1)); printf 'FAIL  many folders (status %s, listed %s, noted %s)\n' "$status" "$(printf '%s' "$out" | grep -c .)" "$noted"; fi

printf '%s of %s cases passed\n' "$((total - failed))" "$total"
[ "$failed" -eq 0 ]
