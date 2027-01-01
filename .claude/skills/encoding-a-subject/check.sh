#!/usr/bin/env bash
# Check that an encoding has what ENCODING-GUIDE.md asks for. Run it from this folder; never copy it into an encoding.
#
#   check.sh [--texts DIR] [FOLDER]  check the encoding in FOLDER (default: the current folder)
#   check.sh quotes [--texts DIR] [FOLDER]
#                                    check only its quote lines, and print what record_comparison.py reads (no l4 is needed)
#   check.sh quote FILE FROM [TO]    print lines FROM to TO of a source text as quote lines, ready to paste
#
# What it checks:
#   files      NOTES.md (with a `## Seat` or `## Seats` section), SOURCE-LICENSE.md, encoding.json, and the subject's
#              subject.json and deposited text
#   records    encoding.json and subject.json fit the schemas in schemas/; `modules` and `cases` list exactly the .l4 files
#              in the folder; no .l4 file has the name of a library that ships with l4
#   quotes     every `-- src:N | text` line is in the deposited text, and every `src:` locator on an `@ref` is quoted.
#              A linked source (a record with `words.text_file_absent_reason`: its words' hash is kept and not its words)
#              is compared with the copy in DIR, or in $SOURCE_TEXT_DIR, named <sha256>.txt or <record stem>.txt.
#              Each such quote line is compared, or NOT COMPARED because the text is not here, or wrong: it does not match,
#              or the text at hand is not the record's. The last line of the output counts the ones not compared.
#   duties     how many duty rules take no input and test nothing (bare-duties.py): printed as notes, and never a failure
#   l4         every .l4 file runs with the main release this repository pins (.github/check-encoding/pinned-builds; without that
#              file, the newest main release), or with the unstable build when encoding.json says the target is `unstable`:
#              no error, as many warnings as `expected_warnings` in encoding.json says (none, for a file
#              it does not name), and as many failed and refused assertions as `expected_red` says (none, for a file it does
#              not name). Both targets are checked as strictly.
# It cannot tell whether the encoding is right: that takes the independent test pass and a person who knows the law.
#
# It needs l4 (from PATH, or set L4=/path/to/l4), curl, and the usual awk, grep and sed. On Windows, run it in Git Bash.
# An encoding whose target is `unstable` needs an unstable build too: set L4_UNSTABLE=/path/to/l4 (the main release stays in
# L4, and is used only to say whether main reads the encoding the same way). Builds: https://github.com/legalese/prereleases/releases
# CI checks with the two builds named in .github/check-encoding/pinned-builds, which change only in a pull request that changes that
# file. When this script runs in a checkout of the repository it reads that file: a main release that is not the pinned one is a
# failure that says which build to use, and an unstable build that is not the pinned one is a note. CHECK_PINS=none ignores the file
# (for the tests of this script), and CHECK_PINS=PATH reads another.
# Exit status: 0 nothing to fix; 1 something to fix; 2 the check could not be made.
set -u -o pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
L4="${L4:-l4}"
INSTALL="curl -fsSL https://legalese.com/l4/install.sh | sh"
SHELF="https://github.com/legalese/prereleases/releases"
MAIN_RELEASES="https://github.com/legalese/l4-ide/releases/tag"
PINS="${CHECK_PINS-$HERE/../../../.github/check-encoding/pinned-builds}"
PINNED_MAIN="" PINNED_UNSTABLE=""   # the builds CI checks with, when this runs in a checkout that pins them
if [ "$PINS" != none ] && [ -f "$PINS" ]; then
  PINNED_MAIN="$(tr -d '\r' < "$PINS" | sed -n 's/^main=l4-ide-build-\([0-9][0-9]*\)[[:space:]]*$/\1/p' | head -n 1)"
  PINNED_UNSTABLE="$(tr -d '\r' < "$PINS" | sed -n 's/^unstable=\(unstable-[0-9]*-[0-9a-f]*\)[[:space:]]*$/\1/p' | head -n 1)"
  [ -n "$PINNED_MAIN" ] || { printf 'check.sh: %s has no line main=l4-ide-build-N, so the build to check with is not known\n' "$PINS" >&2; exit 2; }
  INSTALL="curl -fsSL https://legalese.com/l4/install.sh | L4_RELEASE=l4-ide-build-$PINNED_MAIN sh"
fi
failures=0
MAIN=""      # the main release, when the target is unstable and L4_UNSTABLE says which l4 runs the encoding
NO_RUN=""    # set when the target is unstable and the l4 that was to run it is a main release

fail() { failures=$((failures + 1)); printf '  FAIL  %s\n' "$*"; }
note() { printf '  note  %s\n' "$*"; }
stop() { printf 'check.sh: %s\n' "$*" >&2; exit 2; }
# Report each line of the input as a failure.
fail_lines() { local line; while IFS= read -r line; do [ -z "$line" ] || fail "$line"; done; }

# --- JSON -------------------------------------------------------------------------------------------------------------
# flatten: JSON on stdin to lines of `"path","to",0<TAB>value`, with `{` or `[` as the value of an object or array.
# Trimmed from JSON.sh, https://github.com/dominictarr/JSON.sh; its licence is at the end of this file.

json_throw() { echo "$*" >&2; exit 1; }

json_tokens() {
  local char='[^[:cntrl:]"\\]' escape='(\\[^u[:cntrl:]]|\\u[0-9a-fA-F]{4})'
  LC_ALL=C grep -aoE "\"$char*($escape$char*)*\"|-?(0|[1-9][0-9]*)([.][0-9]*)?([eE][+-]?[0-9]*)?|null|false|true|[[:space:]]+|." |
    LC_ALL=C grep -avE '^[[:space:]]+$'
}

json_value() { # PATH
  local index=0 key
  case "$token" in
    '{')
      printf '%s\t{\n' "$1"
      read -r token
      [ "$token" = '}' ] && return
      while :; do
        case "$token" in '"'*'"') key=$token ;; *) json_throw "expected a name, not ${token:-the end}" ;; esac
        read -r token; [ "$token" = ':' ] || json_throw "expected : after $key, not ${token:-the end}"
        read -r token; json_value "${1:+$1,}$key"
        read -r token
        case "$token" in '}') return ;; ',') read -r token ;; *) json_throw "expected , or } after $key, not ${token:-the end}" ;; esac
      done ;;
    '[')
      printf '%s\t[\n' "$1"
      read -r token
      [ "$token" = ']' ] && return
      while :; do
        json_value "${1:+$1,}$index"; index=$((index + 1))
        read -r token
        case "$token" in ']') return ;; ',') read -r token ;; *) json_throw "expected , or ], not ${token:-the end}" ;; esac
      done ;;
    ''|[!0-9]) json_throw "expected a value, not ${token:-the end}" ;;
    *) printf '%s\t%s\n' "$1" "$token" ;;
  esac
}

flatten() {
  json_tokens | {
    read -r token; json_value ""
    read -r token; [ -z "$token" ] || json_throw "expected the end, not $token"
  }
}

# json_get FILE PATH_REGEX: the values at the paths that match, without their quotes.
json_get() { LC_ALL=C awk -F '\t' -v path="^$2\$" '$1 ~ path { v = $2; gsub(/^"|"$/, "", v); print v }' "$1"; }
# json_get_exact FILE PATH: the values at that path, which is compared as a string. For a path with a file name in it: a name with
# a dot, a plus or a bracket is not a pattern, and `a.b.l4` is not `a-b.l4`.
json_get_exact() { P="$2" LC_ALL=C awk -F '\t' '$1 == ENVIRON["P"] { v = $2; gsub(/^"|"$/, "", v); print v }' "$1"; }

# fits SCHEMA FLATTENED NAME: a line for each place the record does not fit. It knows these words of JSON Schema: type,
# enum, pattern (written for awk), minimum, required, properties, additionalProperties, items, and anyOf over `required` alone.
fits() {
  flatten < "$1" | LC_ALL=C awk -F '\t' -v name="$3" '
    function at(path, key) { return path == "" ? key : path "," key }
    function say(path, what) { gsub(/"/, "", path); gsub(/,/, ".", path); print name ": " (path == "" ? "" : path " ") what }
    function kind(v) {
      return v == "{" ? "object" : v == "[" ? "array" : v ~ /^"/ ? "string" : v ~ /^[tf]/ ? "boolean" : v == "null" ? "null" : v ~ /[.eE]/ ? "number" : "integer"
    }
    function plain(v) { gsub(/^"|"$/, "", v); return v }
    # The values of the schema array at `path`, joined for a message; `want` is looked for among them (found is set).
    function among(path, want,   i, all) {
      found = 0
      for (i = 0; at(path, i) in S; i++) { all = all (i ? " or " : "") plain(S[at(path, i)]); if (S[at(path, i)] == want) found = 1 }
      return all
    }
    function has_all(path, d,   i) {
      for (i = 0; at(path, i) in S; i++) if (!(at(d, S[at(path, i)]) in D)) return 0
      return 1
    }
    function check(s, d,   v, i, p, all, key, sub_s) {
      v = D[d]
      p = at(s, "\"type\"")
      if (p in S) {
        if (S[p] == "[") all = among(p, "\"" kind(v) "\""); else { all = plain(S[p]); found = all == kind(v) }
        if (!found) { say(d, "must be of type " all ", not " kind(v)); return }
      }
      p = at(s, "\"enum\""); if (p in S) { all = among(p, v); if (!found) say(d, "must be " all ", not " v) }
      p = at(s, "\"pattern\""); if (p in S && plain(v) !~ plain(S[p])) say(d, "is " v ", which does not have the form " plain(S[p]))
      p = at(s, "\"minimum\""); if (p in S && (kind(v) == "integer" || kind(v) == "number") && v + 0 < S[p] + 0) say(d, "is " v ", which is less than " plain(S[p]))
      p = at(s, "\"required\"")
      for (i = 0; at(p, i) in S; i++) if (!(at(d, S[at(p, i)]) in D)) say(d, "has no " plain(S[at(p, i)]))
      p = at(s, "\"anyOf\"")
      if (p in S) {
        found = 0; all = ""
        for (i = 0; at(p, i) in S; i++) if (has_all(at(at(p, i), "\"required\""), d)) found = 1
        if (!found) {
          for (i = 0; at(p, i) in S; i++) all = all (i ? ", or " : "") list(at(at(p, i), "\"required\""))
          say(d, "has no " all)
        }
      }
      for (i = 0; i < children[d]; i++) {
        key = child[d, i]
        sub_s = kind(v) == "array" ? at(s, "\"items\"") : at(at(s, "\"properties\""), key)
        if (!(sub_s in S) && kind(v) == "object") sub_s = at(s, "\"additionalProperties\"")
        if (sub_s in S) check(sub_s, at(d, key))
      }
    }
    function list(path,   i, all) { for (i = 0; at(path, i) in S; i++) all = all (i ? " and " : "") plain(S[at(path, i)]); return all }
    NR == FNR { S[$1] = $2; next }
    { D[$1] = $2
      if ($1 != "" && match($1, /("([^"\\]|\\.)*"|[0-9]+)$/)) {
        parent = substr($1, 1, RSTART - 1); sub(/,$/, "", parent)
        child[parent, children[parent]++] = substr($1, RSTART)
      }
    }
    END { check("", "") }
  ' - "$2"
}

# --- quotes -------------------------------------------------------------------------------------------------------------
# A quote line is a comment that copies lines of a deposited text: `-- src:N | text`, `-- src:N-M | text`, and with a
# second text `-- src:ID:N | text`. Which text a file quotes is found by looking: the one that its quotes fit best.

quote_lines() { # FILE FROM [TO]
  [ -f "$1" ] || stop "there is no file $1"
  LC_ALL=C awk -v from="$2" -v to="${3:-$2}" '
    NR >= from && NR <= to { gsub(/[ \t\r]+/, " "); sub(/^ /, ""); sub(/ $/, ""); if ($0 != "") print "-- src:" NR " | " $0 }' "$1"
}

quotes() { # the deposited texts and the .l4 files; ABSENT names the linked sources whose text is not here
  LC_ALL=C ABSENT="$ABSENT" LINKED="$LINKED" awk '
    # One space for each run of white space, of whatever width; marks that show nothing are left out.
    function squeeze(s) {
      if (s ~ /[\302\342\343\357]/) {
        gsub(/\302\240|\342\200[\200-\212\257]|\342\201\237|\343\200\200/, " ", s)
        gsub(/\342\200[\213\216\217\252-\256]|\342\201[\246-\251]|\357\273\277/, "", s)
      }
      gsub(/[ \t\r]+/, " ", s); sub(/^ /, "", s); sub(/ $/, "", s); return s
    }
    function base(path) { sub(/.*\//, "", path); return path }
    # Split "src:ID:N-M" into id, from and to.
    function locate(s,   n) {
      sub(/^src:/, "", s); id = ""
      if (match(s, /^[A-Za-z][A-Za-z0-9_.-]*:/)) { id = substr(s, 1, RLENGTH - 1); s = substr(s, RLENGTH + 1) }
      n = index(s, "-"); from = (n ? substr(s, 1, n - 1) : s) + 0; to = (n ? substr(s, n + 1) : s) + 0
    }
    # Is `part` in `whole`, without cutting a word or a number at either end? After a cut mark (...) the end may be anywhere.
    function holds(whole, part, cut,   i, before, after) {
      while (i = index(whole, part)) {
        before = substr(whole, i - 1, i > 1) substr(part, 1, 1)
        after = substr(part, length(part)) substr(whole, i + length(part), 1)
        if (before !~ /^[A-Za-z0-9][A-Za-z0-9]$/ && (cut || after !~ /^[A-Za-z0-9][A-Za-z0-9]$/)) return 1
        whole = substr(whole, i + 1)
      }
      return 0
    }
    # Does quote q fit this text? An excerpt is cited by the line numbers of the whole page, so there only the words count.
    function fits(q, text,   i, all, words, cut) {
      words = Words[q]; cut = sub(/ *(\.\.\.|…)$/, "", words)
      if (words == "") return 0
      if (base(text) ~ /excerpt/) return holds(Whole[text], words, cut)
      if (From[q] < 1 || From[q] > To[q] || To[q] > Lines[text]) return 0
      for (i = From[q]; i <= To[q]; i++) all = all " " Text[text, i]
      return holds(squeeze(all), words, cut)
    }
    # Does the ID of a quote line name this record or file?
    function names(id, stem) { return id != "" && (stem == id || index(stem, id ".") == 1) }
    function misfits(g, text, most,   i, n) {
      for (i = 1; i <= Size[g] && n < most; i++) n += !fits(Member[g, i], text)
      return n + 0
    }
    FILENAME !~ /\.l4$/ {
      if (FNR == 1) texts[++ntexts] = FILENAME
      Text[FILENAME, FNR] = squeeze($0); Lines[FILENAME] = FNR
      if (base(FILENAME) ~ /excerpt/) Whole[FILENAME] = Whole[FILENAME] " " squeeze($0)
      next
    }
    match($0, /--[ \t]*src:([A-Za-z][A-Za-z0-9_.-]*:)?[0-9]+(-[0-9]+)?[ \t]*\|/) {
      q++; mark = substr($0, RSTART, RLENGTH); Words[q] = squeeze(substr($0, RSTART + RLENGTH))
      gsub(/^--[ \t]*|[ \t]*\|$/, "", mark); locate(mark)
      File[q] = FILENAME; Line[q] = FNR; Mark[q] = mark; From[q] = from; To[q] = to
      g = FILENAME SUBSEP id
      if (!(g in Size)) { groups[++ngroups] = g; Id[g] = id }
      Member[g, ++Size[g]] = q
      for (i = from; i <= to && i < from + 5000; i++) Quoted[g, i] = 1
      next
    }
    # With a linked source the last line vouches for the count, so a quote line that cannot be read must not drop out of it.
    ENVIRON["LINKED"] != "" && /(--|\{-)[ \t]*[Ss][Rr][Cc]:[^|]*[0-9][ \t]*\|/ {
      print base(FILENAME) ":" FNR ": this looks like a quote line and cannot be read; an ID starts with a letter"
      next
    }
    /@ref[^-]/ && !/^[ \t]*--/ {
      rest = $0
      while (match(rest, /src:([A-Za-z][A-Za-z0-9_.-]*:)?[0-9]+(-[0-9]+)?/)) {
        r++; Ref[r] = substr(rest, RSTART, RLENGTH); RefFile[r] = FILENAME; RefLine[r] = FNR
        rest = substr(rest, RSTART + RLENGTH)
      }
    }
    END {
      nabsent = split(ENVIRON["ABSENT"], absent, "\n")
      if (nabsent && absent[nabsent] == "") nabsent--
      for (k = 1; k <= ngroups; k++) {
        g = groups[k]; best = ""; fewest = Size[g]
        for (round = 1; round <= 3 && fewest; round++)          # the text its ID names, one an earlier file quotes, any
          for (t = 1; t <= ntexts && fewest; t++) {
            named = Id[g] != "" && index(base(texts[t]), Id[g] ".") == 1
            if (ENVIRON["LINKED"] != "" && Id[g] != "" && !named) continue
            if ((round == 1) != named || (round == 2) != (!named && texts[t] in Used)) continue
            n = misfits(g, texts[t], fewest); if (n < fewest) { fewest = n; best = texts[t] }
          }
        split(g, part, SUBSEP)
        if (ENVIRON["LINKED"] != "" && Id[g] != "") {
          known = 0
          for (a = 1; a <= nabsent; a++) known += names(Id[g], absent[a])
          for (t = 1; t <= ntexts; t++) known += index(base(texts[t]), Id[g] ".") == 1
          if (!known) { print base(part[1]) ": " Id[g] " names no linked record and no text here"; continue }
        }
        if (nabsent) {
          named = best != "" && Id[g] != "" && index(base(best), Id[g] ".") == 1
          away = 0
          for (a = 1; a <= nabsent; a++) away += names(Id[g], absent[a])
          # A quote line from a text that is not here cannot be told from a wrong one, so it is counted, not failed.
          if (away && !named) { skipped += Size[g]; continue }
          if (!named && fewest) { skipped += fewest; if (fewest < Size[g]) Used[best] = 1; continue }
        }
        if (best == "" || (2 * fewest > Size[g] && !(Id[g] != "" && index(base(best), Id[g] ".") == 1))) {
          print base(part[1]) ": no deposited text holds what it quotes" (Id[g] == "" ? "" : " as " Id[g]) "; if it is the text of another law, name that subject in quoted_subjects"
          continue
        }
        Used[best] = 1
        for (i = 1; i <= Size[g] && fewest; i++) {
          m = Member[g, i]
          if (!fits(m, best)) print base(File[m]) ":" Line[m] ": " Mark[m] " is not what " base(best) " says there"
        }
      }
      for (k = 1; k <= r; k++) {
        locate(Ref[k]); g = RefFile[k] SUBSEP id
        if (from > to || !((g, from) in Quoted) || !((g, to) in Quoted))
          print base(RefFile[k]) ":" RefLine[k] ": the @ref cites " Ref[k] ", which the file does not quote"
      }
      for (t = 1; t <= ntexts; t++) if (texts[t] in Used) print "+" texts[t]
      print "~" skipped + 0
      print "=" q + 0
    }' "$@"
}

# --- l4 ------------------------------------------------------------------------------------------------------------------

# outcomes FILE_NAME: count what `l4 run` printed on stdin: "= errors warnings satisfied failed refused", and before that a
# line for each error and warning in the file itself.
outcomes() {
  LC_ALL=C awk -v name="$1" '
    function flush() {
      if (code == "") return
      if (code == "eval/assertion-passed") satisfied++
      else if (message ~ /assertion refused/) refused++
      else if (code == "eval/assertion-failed" || message ~ /assertion could not be evaluated/) failed++
      else if (severity == "Error") { errors++; if (file == name) show("error") }
      else if (severity == "Warning" && code != "eval/refused" && file == name) { warnings++; show("warning") }
      code = ""
    }
    function show(what) { if (++shown[what] <= 3) print what " at " file ":" line ": " substr(message, 1, 160) }
    { sub(/\r$/, "") }
    /^File: / { flush(); file = $2; sub(/.*[\/\\]/, "", file); inside = 0 }
    /^  Range: / { split($2, r, ":"); line = r[1] }
    /^  Severity: DiagnosticSeverity_/ { severity = $2; sub(/.*_/, "", severity) }
    /^  Code: / { code = $2 }
    /^  Message:/ { inside = 1; message = ""; sub(/^  Message:/, "") }
    /^Evaluation\[/ { inside = 0 }
    inside { gsub(/^ +| +$/, ""); if ($0 != "") message = message (message == "" ? "" : " ") $0 }
    /^(Checking succeeded|File: |Evaluation\[)/ { seen = 1 }
    END {
      flush()
      if (!seen) { errors++; print "l4 stopped without a result: " substr($0, 1, 160) }
      for (what in shown) if (shown[what] > 3) print shown[what] - 3 " more " what "s; `l4 run " name "` lists them"
      print "=", errors + 0, warnings + 0, satisfied + 0, failed + 0, refused + 0
    }'
}

# kind_of VERSION_LINE: what `l4 --version` printed is a main release, an unstable build, `dev` (a build from a working tree), or other.
kind_of() {
  case "$1" in
    *"(unstable,"*) echo unstable ;;
    [0-9]*"(main,"*) echo main ;;
    dev) echo dev ;;
    *) echo other ;;
  esac
}

check_release() { # the target encoding.json names
  local version build newest
  version="$("$L4" --version 2>/dev/null)"
  if [ "$1" = unstable ]; then
    case "$(kind_of "$version")" in
      main) fail "encoding.json: target is unstable, and this l4 is a main release (set L4_UNSTABLE to an unstable build, from $SHELF)"; return ;;
      dev) echo "  checked with: $version (unstable)"; note "this l4 says dev, so it cannot be told from an unstable build; the shelf build is what CI uses" ;;
      other) echo "  checked with: ${version:-no version} (unstable)"; note "this l4 says '${version:-nothing}', so it cannot be told from an unstable build; the shelf build is what CI uses" ;;
      *) echo "  checked with: $version (unstable)" ;;
    esac
    if [ -n "$PINNED_UNSTABLE" ] && [ "${version%% *}" != "$PINNED_UNSTABLE" ] && [ "$(kind_of "$version")" = unstable ]; then
      note "CI checks with $PINNED_UNSTABLE, and this is ${version%% *}: a warning that only one of them prints is the difference ($SHELF/tag/$PINNED_UNSTABLE)"
    fi
    return
  fi
  echo "  l4 $version"
  case "$version" in
    [0-9]*"(main,"*) build="${version%% *}"; build="${build##*.}" ;;
    *) fail "this l4 is not a main release. Install a main release: $INSTALL"; return ;;
  esac
  if [ -n "$PINNED_MAIN" ]; then
    # The pin, and not the newest release, is what CI checks with: a release published since changes nothing here.
    if [ "$build" -ne "$PINNED_MAIN" ]; then
      fail "this is build $build, and this repository checks with build $PINNED_MAIN (.github/check-encoding/pinned-builds), so an encoding checked with build $build would fail in CI. Install it: $INSTALL"
      return
    fi
  else
    newest="$(curl -sI --max-time 20 https://github.com/legalese/l4-ide/releases/latest | tr -d '\r' | sed -n 's/^[Ll]ocation:.*l4-ide-build-\([0-9]*\)$/\1/p')"
    if [ -z "$newest" ]; then
      note "GitHub could not be asked which main release is the newest"
    elif [ "$build" -lt "$newest" ]; then
      fail "this is build $build, and the newest main release is build $newest. Install it: $INSTALL"
    fi
  fi
  [ -z "$1" ] || [ "$1" = "l4-ide-build-$build" ] || fail "encoding.json: target is $1, and this check is with l4-ide-build-$build"
}

run_files() { # L4_BINARY OUT_FOLDER: run every .l4 file, and keep what each printed in OUT_FOLDER/<file>.out
  ls ./*.l4 | sed 's|^\./||' | env -u JL4_LIBRARY_PATH L4="$1" OUT="$2" xargs -P 4 -I '{}' sh -c '"$L4" run "$1" > "$OUT/$1.out" 2>&1' _ '{}'
}

run_all() { # L4_BINARY OUT_FOLDER: run every .l4 file, print the table, report what differs from expected_red and expected_warnings
  local f line counts want_failed want_refused want_warnings key total="0 0 0 0 0" out="$2"
  run_files "$1" "$out"
  printf '  %-44s %7s %8s %9s %7s %7s\n' "" errors warnings satisfied failed refused
  : > "$TMP/problems"; : > "$TMP/notes"
  for f in *.l4; do
    counts=""; : > "$TMP/filelines"
    outcomes "$f" < "$out/$f.out" > "$TMP/outcomes" # a file, because bash 3.2 keeps every <( ) in a loop open
    while IFS= read -r line; do
      case "$line" in "= "*) counts="${line#= }" ;; *) echo "$f: $line" >> "$TMP/filelines" ;; esac
    done < "$TMP/outcomes"
    set -- $counts $total
    total="$(($1 + $6)) $(($2 + $7)) $(($3 + $8)) $(($4 + $9)) $(($5 + ${10}))"
    printf '  %-44s %7d %8d %9d %7d %7d\n' "$f" "$1" "$2" "$3" "$4" "$5"
    # expected_warnings counts what the warnings column counts, so a count that is not what the entry says is a failure on
    # either side; when it is, the file's warning lines are no failure, and one note says why.
    want_warnings="$(json_get_exact "$TMP/record" "\"expected_warnings\",\"$f\",\"warnings\"")"
    case "$want_warnings" in
      ""|*[!0-9]*) cat "$TMP/filelines" >> "$TMP/problems" ;; # no entry, or one the record check reports as malformed
      *) if [ "$2" -eq "$want_warnings" ]; then
           LC_ALL=C awk -v prefix="$f: " 'index($0, prefix) == 1 && substr($0, length(prefix) + 1) ~ /^(warning at |[0-9]+ more warnings; )/ { next } { print }' "$TMP/filelines" >> "$TMP/problems"
           echo "$f: $2 warnings, as expected_warnings says: $(json_get_exact "$TMP/record" "\"expected_warnings\",\"$f\",\"why\"")" >> "$TMP/notes"
         else
           echo "$f: $2 warnings, and expected_warnings says $want_warnings" >> "$TMP/problems"
           cat "$TMP/filelines" >> "$TMP/problems"
         fi ;;
    esac
    key="\"expected_red\",\"$f\""
    want_failed="$(json_get_exact "$TMP/record" "$key,\"failed\"")"; want_refused="$(json_get_exact "$TMP/record" "$key,\"refused\"")"
    [ "$4" -eq "${want_failed:-0}" ] || echo "$f: $4 assertions failed, and expected_red says ${want_failed:-0}" >> "$TMP/problems"
    [ "$5" -eq "${want_refused:-0}" ] || echo "$f: $5 assertions refused, and expected_red says ${want_refused:-0}" >> "$TMP/problems"
  done
  printf '  %-44s %7d %8d %9d %7d %7d\n' TOTAL $total
  while IFS= read -r line; do note "$line"; done < "$TMP/notes"
  fail_lines < "$TMP/problems"
}

# --- the check ------------------------------------------------------------------------------------------------------------

# main_reads_alike: for an unstable target, say what the main release makes of the encoding: run the same files with it, and count
# as the table does. It only says; it never adds to `failures`, whatever it finds.
# Main "reads" the encoding when it gives no error in any file (it may warn, as an entry of expected_warnings allows), and reads it
# "alike" when, in every file, the counts of errors, warnings, satisfied, failed and refused assertions are the unstable build's.
# Only an error says that main cannot read it, so only an error says that it cannot be deployed or used on the website.
main_reads_alike() {
  local version build f mine theirs alike=1 reads=1
  [ -n "$MAIN" ] && command -v "$MAIN" >/dev/null 2>&1 && version="$("$MAIN" --version 2>/dev/null)" && [ "$(kind_of "$version")" = main ] ||
    { note "the check against the main release was not made"; return; }
  build="${version%% *}"; build="${build##*.}"
  mkdir "$TMP/main"
  run_files "$MAIN" "$TMP/main"
  for f in *.l4; do
    mine="$(outcomes "$f" < "$TMP/$f.out" | tail -n 1)"
    theirs="$(outcomes "$f" < "$TMP/main/$f.out" | tail -n 1)"
    set -- $theirs
    [ "${2:-x}" = 0 ] || reads=0
    [ "$mine" = "$theirs" ] || alike=0
  done
  if [ "$reads" -eq 0 ]; then
    note "main does not read this encoding (as its target says), so it cannot be deployed or used on the website"
  elif [ "$alike" -eq 1 ]; then
    note "main reads this encoding as the unstable release does: its target can be l4-ide-build-$build"
  else
    note "main reads this encoding without an error, but its warnings or assertions differ from the unstable release's"
  fi
}

linked_records() { # SUBJECT_FOLDER: the records of its linked sources
  find "$1/registers" "$1/source" -type f -name '*.meta.json' -exec grep -l '"text_file_absent_reason"' {} + 2>/dev/null
}

# quotes_only FOLDER: the comparison alone, for record_comparison.py: "COUNTS total=N not_compared=N wrong=N", and a
# "USED <path>" line for the record of each linked text that quote lines were found in.
quotes_only() {
  local stem record
  open_folder "${1:-.}"
  check_record encoding.json encoding.schema.json "$TMP/record"
  check_record "$SUBJECT/subject.json" subject.schema.json "$TMP/subject"
  failures=0
  UNDEPOSITED=""; [ "$(json_get "$TMP/subject" '"text_deposited"')" != false ] || UNDEPOSITED=1
  texts_of "$SUBJECT" > "$TMP/texts"
  check_quotes
  while IFS=$'\t' read -r stem record text; do
    ! grep -qxF "$text" "$TMP/used" || echo "USED $(cd "$(dirname "$record")" && pwd -P)/$(basename "$record")"
  done < "$TMP/records"
  while IFS= read -r text; do
    case "$text" in "$TMP"/*) ;; *) echo "STORED $(cd "$(dirname "$text")" && pwd -P)/$(basename "$text")" ;; esac
  done < "$TMP/used"
  echo "COUNTS total=${TOTAL_QUOTES:-0} not_compared=${NOT_COMPARED:-0} wrong=$failures"
  [ "$failures" -eq 0 ] || exit 1
}

check_record() { # FILE SCHEMA OUT: is the JSON file there, and does it fit?
  if [ ! -f "$1" ]; then
    fail "$(basename "$1") is missing"; : > "$3"
  elif ! flatten < "$1" > "$3" 2> "$TMP/error"; then
    fail "$(basename "$1") is not JSON: $(cat "$TMP/error")"; : > "$3"
  else
    fail_lines < <(fits "$HERE/schemas/$2" "$3" "$(basename "$1")")
  fi
}

check_lists() { # do modules and cases list the .l4 files, all of them, and nothing else?
  json_get "$TMP/record" '"(modules|cases)",[0-9]+' | sort -u > "$TMP/listed"
  ls ./*.l4 | sed 's|^\./||' | sort > "$TMP/present"
  fail_lines < <(comm -23 "$TMP/listed" "$TMP/present" | sed 's/$/ is listed in encoding.json, and is not in the folder/')
  fail_lines < <(comm -13 "$TMP/listed" "$TMP/present" | sed 's/$/ is in neither modules nor cases of encoding.json/')
}

check_expected_warnings() { # does expected_warnings name only .l4 files of this folder? (expected_red is not asked this)
  # a name is the one string after `"expected_warnings",` in the path; the paths of what is inside an entry have more after it
  LC_ALL=C awk -F '\t' 'BEGIN { p = "\"expected_warnings\"," } index($1, p) == 1 { k = substr($1, length(p) + 1); if (k ~ /^"([^"\\]|\\.)*"$/) { gsub(/^"|"$/, "", k); print k } }' "$TMP/record" | sort -u > "$TMP/warned"
  fail_lines < <(comm -23 "$TMP/warned" "$TMP/present" | sed 's/^/expected_warnings names /; s/$/, which is not a .l4 file of this folder/')
}

check_libraries() { # l4 can import a module from an empty folder only when it ships with l4
  mkdir "$TMP/empty"
  sed 's/\.l4$//; s/.*/IMPORT `&`/' "$TMP/present" > "$TMP/empty/probe.l4"
  (cd "$TMP/empty" && env -u JL4_LIBRARY_PATH "$L4" check probe.l4 2>&1) | tr -d '\r' |
    sed -n 's/.*could not find a module with this name: //p' | sort > "$TMP/unshipped"
  fail_lines < <(sed 's/\.l4$//' "$TMP/present" | sort | comm -23 - "$TMP/unshipped" | sed 's/.*/&.l4 is a library that ships with l4: delete the copy/')
}

sha256_of() { # FILE
  if command -v sha256sum >/dev/null 2>&1; then sha256sum < "$1" | cut -c1-64
  elif command -v shasum >/dev/null 2>&1; then shasum -a 256 < "$1" | cut -c1-64
  else stop "neither sha256sum nor shasum is installed, so a linked source's text cannot be checked"; fi
}

# linked_texts SUBJECT_FOLDER: for each linked source of the subject, put the text at hand (if it is the record's) with the
# others under $TMP/linked, by the record's stem; else name it in $TMP/absent. $TMP/records lists "stem<TAB>record path".
linked_texts() {
  local record stem sha text found kept n
  while IFS= read -r record; do
    stem="$(basename "$record" .meta.json)"
    if ! flatten < "$record" > "$TMP/meta" 2> /dev/null; then fail "$stem.meta.json is not JSON"; continue; fi
    [ -n "$(json_get "$TMP/meta" '"words","text_file_absent_reason"')" ] || continue
    case "$stem" in [A-Za-z]*) ;; *) fail "$stem.meta.json: a linked record's name starts with a letter, or no quote line can name it" ;; esac
    sha="$(json_get "$TMP/meta" '"words","sha256"')"
    n="$(($(wc -l < "$TMP/records") + 1))"
    kept="$TMP/linked/$n/$stem.txt"; mkdir -p "$TMP/linked/$n"
    printf '%s\t%s\t%s\n' "$stem" "$record" "$kept" >> "$TMP/records"
    case "$sha" in
      *[!0-9a-f]*|"") fail "$stem.meta.json: a linked source needs words.sha256, 64 lowercase hexadecimal digits"; echo "$stem" >> "$TMP/absent"; continue ;;
    esac
    while IFS= read -r text; do
      fail "$(basename "$text") is in the repository beside the linked record $stem.meta.json: a linked source's text and downloads are left out"
    done < <(find "$1" -type f \( -name "$stem.txt" -o -name "$stem.plain.txt" -o -name "$stem.wiki" -o -name "$stem.md" \
      -o -name "$stem.htm" -o -name "$stem.html" -o -name "$stem.xml" -o -name "$stem.pdf" -o -name "$stem.docx" -o -name "$sha.txt" \) 2>/dev/null)
    found=""
    if [ -n "$TEXTS" ]; then
      for text in "$TEXTS/$sha.txt" "$TEXTS/$stem.txt"; do
        [ ! -f "$text" ] || { found="$text"; break; }
      done
    fi
    if [ -z "$found" ]; then echo "$stem" >> "$TMP/absent"; continue; fi
    text="$(sha256_of "$found")"
    if [ "$text" != "$sha" ]; then
      fail "$stem: the text at hand is not the record's (its sha256 is $text, and the record says $sha)"
      echo "$stem" >> "$TMP/absent"; continue
    fi
    cp "$found" "$kept" && echo "$kept" >> "$TMP/texts"
  done < <(find "$1/registers" "$1/source" -type f -name '*.meta.json' -exec grep -l '"text_file_absent_reason"' {} + 2>/dev/null | LC_ALL=C sort)
}

# quote_digest: the sha256 of the folder's quote lines, as docs/source-record/linked.py makes it.
quote_digest() {
  ls ./*.l4 | sed 's|^\./||' | LC_ALL=C sort | while IFS= read -r f; do
    F="$f" LC_ALL=C awk 'match($0, /--[ \t]*src:([A-Za-z][A-Za-z0-9_.-]*:)?[0-9]+(-[0-9]+)?[ \t]*\|/) {
      line = substr($0, RSTART); sub(/[ \t\r]+$/, "", line); print ENVIRON["F"] "\t" line }' "$f"
  done > "$TMP/quotelines"
  sha256_of "$TMP/quotelines"
}

# comparison_void: why the recorded comparison no longer stands, or nothing. The tests are those of
# docs/source-record/linked.py: the quote lines, each record and its words, each stored text, and the subject of each.
comparison_void() {
  local root i rel sha subjects
  [ "$(json_get "$TMP/record" '"encoder_comparison","quote_lines_sha256"')" = "$(quote_digest)" ] ||
    { echo "the quote lines have changed since it was written"; return; }
  root="${SUBJECT%%/subjects/*}"
  subjects="$(printf '%s\n' "${SUBJECT#"$root"/}"; json_get "$TMP/record" '"quoted_subjects",[0-9]+')"
  i=0
  while rel="$(json_get "$TMP/record" "\"encoder_comparison\",\"texts\",$i,\"record\"")"; [ -n "$rel" ]; do
    sha="$(json_get "$TMP/record" "\"encoder_comparison\",\"texts\",$i,\"words_sha256\"")"
    printf '%s\n' "$subjects" | grep -qxF "${rel%%/registers/*}" || printf '%s\n' "$subjects" | grep -qxF "${rel%%/source/*}" ||
      { echo "$rel is in a subject that is no longer quoted"; return; }
    if [ ! -f "$root/$rel" ] || ! flatten < "$root/$rel" > "$TMP/meta" 2> /dev/null ||
       [ -z "$(json_get "$TMP/meta" '"words","text_file_absent_reason"')" ] ||
       [ "$(json_get "$TMP/meta" '"words","sha256"')" != "$sha" ] ||
       [ -z "$(json_get "$TMP/meta" '"proof","converter","converter_sha256"')" ]; then
      echo "$rel no longer gives the words that were compared"; return
    fi
    i=$((i + 1))
  done
  i=0
  while rel="$(json_get "$TMP/record" "\"encoder_comparison\",\"stored_texts\",$i,\"path\"")"; [ -n "$rel" ]; do
    sha="$(json_get "$TMP/record" "\"encoder_comparison\",\"stored_texts\",$i,\"sha256\"")"
    printf '%s\n' "$subjects" | grep -qxF "${rel%%/registers/*}" || printf '%s\n' "$subjects" | grep -qxF "${rel%%/source/*}" ||
      { echo "$rel is in a subject that is no longer quoted"; return; }
    [ -f "$root/$rel" ] && [ "$(sha256_of "$root/$rel")" = "$sha" ] || { echo "$rel is not the text that was compared"; return; }
    i=$((i + 1))
  done
}

check_comparison() { # a recorded comparison by the encoder: say when it no longer covers what is here
  local why
  [ -n "$(json_get "$TMP/record" '"encoder_comparison","quote_lines_sha256"')" ] || return 0
  why="$(comparison_void)"
  if [ -z "$why" ]; then
    note "encoder_comparison: the encoder compared these quote lines on $(json_get "$TMP/record" '"encoder_comparison","on"'); this check does not take that for a comparison"
  else
    note "encoder_comparison is void: $why"
  fi
}

texts_of() { # SUBJECT_FOLDER: its deposited texts
  find "$1/registers" "$1/source" -type f \( -name '*.txt' -o -name '*.wiki' -o -name '*.md' \) ! -name README.md 2>/dev/null | sort
}

check_quotes() {
  local text line other count=0
  : > "$TMP/records"; : > "$TMP/absent"; : > "$TMP/used"; mkdir -p "$TMP/linked"
  linked_texts "$SUBJECT"
  while IFS= read -r other; do
    texts_of "${SUBJECT%%/subjects/*}/$other" > "$TMP/other"
    cat "$TMP/other" >> "$TMP/texts"
    count="$(wc -l < "$TMP/records")"
    linked_texts "${SUBJECT%%/subjects/*}/$other"
    [ -s "$TMP/other" ] || [ "$(wc -l < "$TMP/records")" -gt "$count" ] ||
      fail "encoding.json: quoted_subjects names $other, which has no text here"
  done < <(json_get "$TMP/record" '"quoted_subjects",[0-9]+')
  [ ! -s "$TMP/records" ] || LINKED=1
  while IFS=$'\t' read -r line _ _; do
    while IFS= read -r text; do
      case "$text" in "$TMP"/linked/*) ;; *) case "$(basename "$text")" in "$line".*) fail "the ID $line names both the linked record and $(basename "$text"): rename the record" ;; esac ;; esac
    done < "$TMP/texts"
  done < "$TMP/records"
  if [ -n "$LINKED" ] || [ -n "$UNDEPOSITED" ]; then NOT_COMPARED=0; fi
  set --
  while IFS= read -r text; do set -- "$@" "$text"; done < "$TMP/texts"
  line='src:([A-Za-z][A-Za-z0-9_.-]*:)?[0-9]'; [ -z "$LINKED" ] || line='[Ss][Rr][Cc]:'
  grep -lE "$line" "$PWD"/*.l4 > "$TMP/quoting" || return 0
  # With no text at all and no linked source there is nothing to look in: every quote line is not compared.
  if [ "$#" -eq 0 ] && [ -z "$LINKED" ]; then
    [ -n "$UNDEPOSITED" ] || return 0
    NOT_COMPARED="$(cat ./*.l4 | LC_ALL=C grep -cE -- '--[ \t]*src:([A-Za-z][A-Za-z0-9_.-]*:)?[0-9]+(-[0-9]+)?[ \t]*\|')"
    note "the quotes were not checked, because the text of this law is not deposited"
    return 0
  fi
  compare_quotes "$@"
}

compare_quotes() { # the texts at hand
  local line text total=0
  while IFS= read -r text; do set -- "$@" "$text"; done < "$TMP/quoting"
  ABSENT="$(cat "$TMP/absent")"
  while IFS= read -r line; do
    case "$line" in
      "="*) total="${line#=}" ;;
      "~"*) NOT_COMPARED="${line#\~}" ;;
      "+"*) echo "${line#+}" >> "$TMP/used" ;;
      *) fail "$line" ;;
    esac
  done < <(quotes "$@")
  TOTAL_QUOTES="$total"
  if [ -n "$LINKED" ] || [ -n "$UNDEPOSITED" ]; then
    echo "  $total quote lines, $NOT_COMPARED of them NOT COMPARED, text not here"
  else
    NOT_COMPARED=""
    echo "  $total quote lines"
  fi
}

# The duty check: how many duty rules take no input and test nothing, and how many of those have a function beside them that no
# duty calls. It prints notes and never fails a folder. It needs python3 and an l4 whose `ast` prints the parse; CHECK_DUTIES=none
# skips it.
check_duties() {
  [ "${CHECK_DUTIES:-}" != none ] || return 0
  [ -f "$HERE/bare-duties.py" ] || return 0
  command -v python3 >/dev/null 2>&1 || { note "the duty check was not made: python3 is not installed"; return 0; }
  local line
  python3 "$HERE/bare-duties.py" --l4 "$L4" --quiet "$PWD" 2>&1 | while IFS= read -r line; do note "$line"; done
}

open_folder() { # FOLDER: go there, and make the temporary folder
  local folder="$1"
  cd "$folder" 2>/dev/null || stop "there is no folder $folder"
  case "$PWD" in */subjects/*/encodings*) ;; *) stop "$PWD is not in subjects/<jurisdiction>/<slug>/encodings/" ;; esac
  ls ./*.l4 >/dev/null 2>&1 || stop "there are no .l4 files in $PWD"
  SUBJECT="${PWD%%/encodings*}"
  UNDEPOSITED="" LINKED="" NOT_COMPARED="" ABSENT=""
  TMP="$(mktemp -d)" || stop "a temporary folder could not be made"
  trap 'rm -rf "$TMP"' EXIT
}

main() {
  open_folder "${1:-.}"
  # The target is read first, because it says which l4 runs the encoding: an unstable one cannot be read by a main release.
  local target=""
  if [ -f encoding.json ] && flatten < encoding.json > "$TMP/peek" 2> /dev/null; then target="$(json_get "$TMP/peek" '"target"')"; fi
  if [ "$target" = unstable ]; then
    if [ -n "${L4_UNSTABLE:-}" ]; then MAIN="$L4"; L4="$L4_UNSTABLE"; fi
    command -v "$L4" >/dev/null 2>&1 || stop "there is no l4 at '$L4'. This encoding's target is unstable: install an unstable build from $SHELF, and set L4_UNSTABLE to it"
  else
    command -v "$L4" >/dev/null 2>&1 || stop "there is no l4 at '$L4'. Install a main release: $INSTALL"
  fi
  echo "$PWD"

  check_record encoding.json encoding.schema.json "$TMP/record"
  check_record "$SUBJECT/subject.json" subject.schema.json "$TMP/subject"
  local id; id="$(json_get "$TMP/record" '"id"')"
  [ -z "$id" ] || [ "$id" = "$(basename "$PWD")" ] || fail "encoding.json: id is $id, and the folder is $(basename "$PWD")"
  if [ ! -f NOTES.md ]; then fail "NOTES.md is missing"
  elif ! grep -qiE '^##+ .*seats?([^a-z]|$)' NOTES.md; then fail 'NOTES.md has no "## Seat" or "## Seats" section'; fi
  [ -f SOURCE-LICENSE.md ] || fail "SOURCE-LICENSE.md is missing"
  UNDEPOSITED=""; [ "$(json_get "$TMP/subject" '"text_deposited"')" != false ] || UNDEPOSITED=1
  texts_of "$SUBJECT" > "$TMP/texts"
  [ -s "$TMP/texts" ] || [ -n "$UNDEPOSITED" ] || [ -n "$(linked_records "$SUBJECT")" ] || [ -n "$(json_get "$TMP/record" '"quoted_subjects",0')" ] ||
    fail "the subject has no text in registers/source-bundle/"
  check_lists
  check_expected_warnings
  # A main release cannot read an unstable encoding, so it is not run over one: check_release says so, and nothing else runs.
  [ "$target" != unstable ] || [ "$(kind_of "$("$L4" --version 2>/dev/null)")" != main ] || NO_RUN=1
  [ -n "$NO_RUN" ] || check_libraries
  check_quotes
  check_comparison
  check_release "$target"
  [ -n "$NO_RUN" ] || run_all "$L4" "$TMP"
  [ -n "$NO_RUN" ] || check_duties
  [ -n "$NO_RUN" ] || [ "$target" != unstable ] || main_reads_alike

  # The count of quote lines not compared is on the last line, so that a pass is never read as a comparison that was made.
  local rest=""
  # A linked source's encoding says it even when the number is 0.
  [ -z "$NOT_COMPARED" ] || { [ -z "$LINKED" ] && [ "$NOT_COMPARED" = 0 ]; } || rest="; quote lines NOT COMPARED, text not here: $NOT_COMPARED"
  if [ "$failures" -eq 0 ]; then echo "PASSED$rest"; else echo "FAILED: $failures to fix$rest"; exit 1; fi
}

TEXTS="${SOURCE_TEXT_DIR:-}" TOTAL_QUOTES=""
set_texts() { # DIR: kept as a full path, because the check changes folder
  [ -z "$1" ] && return 0
  TEXTS="$(cd "$1" 2>/dev/null && pwd)" || stop "there is no folder $1 to take the texts of linked sources from"
}

command_=main
[ "${1:-}" != quotes ] || { command_=quotes_only; shift; }
if [ "${1:-}" = --texts ]; then
  [ $# -ge 2 ] || stop "--texts needs a folder"
  TEXTS="$2"; shift 2
fi
set_texts "$TEXTS"

case "${1:-}" in
  -h|--help) sed -n '2,/^set /{/^set /d;s/^# \{0,1\}//;p;}' "$0" ;;
  quote) [ $# -ge 3 ] || stop "usage: check.sh quote FILE FROM [TO]"; shift; quote_lines "$@" ;;
  -*) stop "there is no option $1; see check.sh --help" ;;
  *) [ $# -le 1 ] || stop "one folder at a time, and options go before it; there is nothing to do with: ${*:2}"
     "$command_" "$@" ;;
esac
exit $?

# JSON.sh is used under the MIT licence (it is also offered under Apache 2):
#
# Copyright (c) 2011 Dominic Tarr
#
# Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
# documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
# rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
# persons to whom the Software is furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
# Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
# WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
# COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
# OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
