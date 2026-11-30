#!/usr/bin/env bash
# Run every .l4 module in an encoding and print, per module, the numbers that matter:
# error diagnostics, assertions satisfied, assertions failed, assertions refused.
#
# Why not trust the exit code: `l4 run` exits 0 when an #ASSERT refuses, an l4
# built before legalese/l4-ide#518 exits 0 when one fails too, and no exit code
# says which assertion failed or how many ran. An encoding that "ran green" by
# exit code can be carrying any of those.
#
# Why read the line AFTER "Message:": l4 prints some outcomes on the Message line
# itself ("Message:  assertion failed") and others on the next one:
#   * `#ASSERT REFUSED e` where e produces a value: "assertion failed: expected a
#     refusal, but the expression produced a value" (Error severity);
#   * `#ASSERT e` where e REFUSES: "assertion refused: ..." (Warning severity, so it
#     never shows up as an error at all).
# A script that greps the Message line alone undercounts the first and never sees the
# second; a refusing assertion then looks green.
#
# The target check. An encoding is written for a TARGET compiler, `main` or `unstable`, and the
# target comes from the brief, not from the binary you happen to run. `main` rejects, or reads
# differently, much of what `unstable` accepts (references/dialects.md in the writing-l4-rules
# skill), and the only mechanical way to know is to run a main build over the module too. With the
# target `main` (the default) this script runs every module with BOTH binaries and compares the four
# counts. A module whose counts differ, or that errors on main, is red, its line says "reads
# differently on main", and the next line shows the first error main gives.
#
# WHAT IT DOES NOT SEE. It counts error diagnostics and assertion lines, and nothing else. So it
# catches a module main rejects, and a difference that changes an #ASSERT's outcome. It does NOT
# see a different #TRACE outcome: a trace prints FULFILLED or BREACH or a residual obligation, never
# an assertion line, so no count moves. Several differences between main and unstable live there
# (dialects.md marks them "degrades": an input named in a MUST action matches any payload on main,
# a MAY with a LEST lapses to BREACH on unstable and to FULFILLED on main). A trace is compared by
# running it with both builds and reading the two outcomes; this script will not tell you.
#
# TWO RUNS, THE SAME ENVIRONMENT. With the target main every module is run twice with `l4 run`,
# once with your l4 and once with the main build (in the module's directory), and both get your
# environment except that the main run has JL4_LIBRARY_PATH unset. A module that FETCHes or POSTs
# over the network, or reads ENV, does that twice, once with main. For such a module use
# L4_TARGET=unstable and compare by hand, or keep it out of the directory you check against main.
# The comparison is of COUNTS: equal counts can hide a different assertion failing on each side.
#
# Usage:  check.sh [DIR]          (DIR defaults to the directory this script is in)
# Env:    L4         the l4 binary you write with        (default: `l4` on PATH)
#         L4_TARGET  main | unstable                    (default: main)
#                    `unstable` skips the main check and says so on stderr; stdout and the exit
#                    status are then what this script printed before the target check existed.
#         L4_MAIN    the path of a main-build l4         (default: whatever fetch-main-l4.sh,
#                    next to this script, prints: the newest main build, cached)
#         L4_FETCH   a fetch-main-l4.sh somewhere else   (default: next to this script)
#         L4_MAIN_BUILD  a main build number for fetch-main-l4.sh to fetch instead of the newest
#                    (ignored, with a line on stderr, when L4_MAIN is set: it is read only when L4_MAIN is not)
#         L4_MAIN_TIMEOUT  seconds each module may take on the main build (default: 300; 0 = no limit).
#                    A module that main cannot finish in that time is red: main is the compiler
#                    that has to read it. Your own l4 is never timed.
#         L4_F11_READING  both | a | c                   (default: both when bis-reading.l4 is in DIR, else a)
#                    Fork F11 (NOTES.md) has one switch, `the taken reading of fork F11` in bis-reading.l4, and a
#                    check that runs one reading cannot see a wiring mistake that only shows on the other: a display
#                    function that ignores the switch, a deemed service that counts its own weeks, a wrapper tied to the
#                    pinned reading (a) all pass under (a) and fail under (c). So the default is TWO PASSES, each a full
#                    run of this script, and the run is red if either pass is: pass 1 with the reading taken, (a), on
#                    DIR as it stands; pass 2 with reading (c), on a temporary copy of DIR's .l4 files in which ONE line
#                    is edited, the MEANS line of the switch in bis-reading.l4 (it must be present exactly once, or this
#                    exits 2). The checked-in files are never touched. `a` runs only pass 1, which is how this script
#                    behaved before the switch existed; `c` runs only pass 2. In pass 2 the expected failures are the
#                    second set, expected_failed_c below (it states reading (a) in several places and so goes red under
#                    (c) by design), also in encoding.json as expected_red_reading_c. In both passes each module's
#                    failed assertions must be at the declared LINES, not only as many: tests-independent-added.l4
#                    fails 8 assertions under (a) and 8 under (c), and they are different eight, which a count cannot
#                    tell. Each pass is a full run, so the default takes about twice as long. Setting `a` or `c` prints
#                    one line on stderr naming the pass that was skipped.
#
# Exit status: 0 only when no module has an error other than its expected failed
# assertions, no assertion refused, each module fails exactly as often as
# expected_failed says, and (target main) every module reads the same on main.
# 2 when a step could not be run: no l4, a bad L4_TARGET, or target main and no main binary.
# A run with a step missing is not a full check, so it does not return 0 or 1.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIR="${1:-$HERE}"
L4="${L4:-l4}"
TARGET="${L4_TARGET:-main}"
MAIN_TIMEOUT="${L4_MAIN_TIMEOUT:-300}"

# The first error in a run's output, on one line: its kind (parse or type), where, and what it says.
# The same extraction as etc/dialect-census.sh.
first_error() {
  awk '
    /^File:/ { if (found) exit; src = ""; rng = "" }
    /^  Range:/ { rng = $2 }
    /^  Source:/ { src = $2 }
    /^  Severity: DiagnosticSeverity_Error/ { found = 1; next }
    found && /^  Message:/ { inmsg = 1; next }
    found && inmsg {
      line = $0
      if (line ~ /^ *[0-9]* *\|/) next
      if (line ~ /^ *$/) next
      sub(/^ +/, "", line); sub(/ +$/, "", line)
      text = text (taken ? " " : "") line; taken++
      if (taken >= ((src == "parser" || src == "lexer" || src ~ /^file:/) ? 1 : 3)) exit
    }
    END { if (found) printf "%s %s: %s\n", (src == "parser" || src == "lexer") ? "parse" : ((src == "check") ? "type" : ((src ~ /^file:/) ? "import" : src)), rng, substr(text, 1, 150) }
  '
}

# The main run is a child (and, for a wrapper-style binary, a tree of them) plus a watchdog that
# sleeps for L4_MAIN_TIMEOUT. However this script ends, including by SIGINT, SIGTERM or SIGHUP,
# what it started is killed and its temporary file removed.
kill_tree() { # kill_tree PID: PID and everything it started, children first, quietly
  local c
  if command -v pgrep >/dev/null 2>&1; then
    for c in $(pgrep -P "$1" 2>/dev/null); do kill_tree "$c"; done
  fi
  kill -9 "$1" 2>/dev/null
}
mpid="" wd="" mtmp="" f11tmp=""
cleanup() {
  if [ -n "$wd" ]; then kill_tree "$wd"; wd=""; fi
  if [ -n "$mpid" ]; then kill_tree "$mpid"; mpid=""; fi
  if [ -n "$mtmp" ]; then rm -f -- "$mtmp" "$mtmp.timeout"; mtmp=""; fi
  if [ -n "$f11tmp" ]; then rm -rf -- "$f11tmp"; f11tmp=""; fi
}
trap cleanup EXIT
trap 'cleanup; exit 130' INT
trap 'cleanup; exit 143' TERM
trap 'cleanup; exit 129' HUP

# A module that is MEANT to fail (a draft's test cases run against the text as made,
# say) is listed here with its exact count, and named in encoding.json `expected_red`.
# Every real `l4 run` prints "Checking succeeded." or, when it has anything to say, a block that
# starts with "File:" or "Evaluation[". Output with none of them did not come from an l4 that ran
# the module (a stub, `true`, a crash), and a count of zero from it is not a reading of the module.
produced_output() {
  printf '%s\n' "$1" | grep -a -q -E '^(Checking succeeded|File:|Evaluation\[)'
}

expected_failed() {
  if [ "$F11" = c ]; then expected_failed_c "$1"; return; fi
  case "$1" in
    # tests-red.l4) echo 3 ;;
    # Two assertions of the independent test author's file, left failing on purpose: D13 (fork F2, the end of the check period as an event on its last day)
    # and J4 (fork F5, the duty to tell the supervisory authority of an overrun of the check period). NOTES.md, "Independent testing".
    tests-independent.l4) echo 2 ;;
    # Two assertions that state the independent reader's reading of E4 (fork F9) and K5, second limb (fork F11) against the encoding's answers.
    bis-tests-disagreements.l4) echo 2 ;;
    # Eight assertions of the third independent test author's file, left failing on purpose: C06 to C12 and C16 (fork F11, the display of the decision made public and its deemed service on a weekend or holiday).
    # The author's other five disagreements (A06, A07 twice, A08, A20; fork F27) were corrected to the moved date and pass. NOTES.md, "Independent testing".
    tests-independent-added.l4) echo 8 ;;
    *) echo 0 ;;
  esac
}

# The same table with the switch of fork F11 set to reading (c), VwVfG 31(4): the display ends on its last day.
# The numbers come from a run, checked by hand against a prediction written before it (NOTES.md, fork F11).
#   * The eight assertions of tests-independent-added.l4 that state (c) against the plain functions (C06 to C12 and C16) pass, and the eight that state (a) against them, its "alternative S", fail.
#   * bis-tests-disagreements.l4: K5 second limb states (c) and passes; E4 (fork F9) still fails.
#   * tests-independent.l4: D13 (fork F2) and J4 (fork F5) are not about the display and do not move.
#   * The assertions in the other modules that state (a) against the plain functions fail.
expected_failed_c() {
  case "$1" in
    bis-tests-disagreements.l4) echo 1 ;;
    tests-independent.l4) echo 2 ;;
    tests-independent-added.l4) echo 8 ;;
    bis-tests.l4) echo 11 ;;
    bis-cases-seat.l4) echo 3 ;;
    bis-cases-seat-objector.l4) echo 5 ;;
    *) echo 0 ;;
  esac
}

# The failed assertions must be exactly these lines, in the module as it stands, under each reading.
# A line in a frozen file (tests-independent.l4, tests-independent-added.l4) cannot move; the others move only if the module is edited, and then these tables are regenerated.
# Under reading (a), the one taken: D13 and J4 (tests-independent.l4), E4 and K5 second limb (bis-tests-disagreements.l4), and C06 to C12 and C16 (tests-independent-added.l4), the eight that state (c).
expected_failed_lines_a() {
  case "$1" in
    bis-tests-disagreements.l4) echo "33 36" ;;
    tests-independent.l4) echo "221 378" ;;
    tests-independent-added.l4) echo "217 221 225 229 233 237 241 246" ;;
    *) echo "" ;;
  esac
}

expected_failed_lines_c() {
  case "$1" in
    bis-tests-disagreements.l4) echo "33" ;;
    tests-independent.l4) echo "221 378" ;;
    tests-independent-added.l4) echo "218 222 226 230 234 238 242 247" ;;
    bis-tests.l4) echo "445 446 447 449 467 553 557 560 562 616 649" ;;
    bis-cases-seat.l4) echo "130 131 229" ;;
    bis-cases-seat-objector.l4) echo "27 28 30 54 57" ;;
    *) echo "" ;;
  esac
}

# The start line of each failed assertion in one `l4 run` output, sorted, on one line.
failed_lines() {
  printf '%s\n' "$1" | awk '
    function flush() { if (blk ~ /assertion failed|assertion could not be evaluated/ && rng != "") print rng; blk = ""; rng = "" }
    /^Evaluation\[/ { flush(); stop = 1 }
    /^File:/ { flush(); stop = 0 }
    stop { next }
    /^  Range:/ { split($2, p, ":"); rng = p[1] }
    { blk = blk "\n" $0 }
    END { flush() }
  ' | sort -n | tr '\n' ' ' | sed 's/ $//'
}

if ! command -v "$L4" >/dev/null 2>&1; then
  echo "check.sh: no l4 binary at '$L4'. Set L4=/path/to/l4 or put l4 on PATH." >&2
  exit 2
fi

# --- the reading of fork F11 ------------------------------------------------------------------
# Unset or `both`, with bis-reading.l4 in DIR: two passes, this script run once with `a` and once with `c`, and the run is red if either is.
# `a`: nothing happens here. `c`: check a copy of DIR with the one definition flipped.
# HERE stays where it is: fetch-main-l4.sh is found next to this script, not in the copy.
F11="${L4_F11_READING:-both}"
F11_SWITCH_IN_DIR=0; [ -f "$DIR/bis-reading.l4" ] && F11_SWITCH_IN_DIR=1
# A pass is run in the background and waited for, so that a TERM, INT or HUP to this script is passed on to it and its temporary copy is removed when it
# stops (at the end of the module it is running: bash acts on a trap only between commands). A KILL cannot be passed on and leaves the copy.
# A pass that was killed did not finish, so a status above 2 is reported as 2, not as a red run.
if [ "$F11" != both ] && [ "$F11_SWITCH_IN_DIR" = 1 ] && [ -z "${L4_F11_PASS_OF_TWO:-}" ]; then
  case "$F11" in
    a) echo "check.sh: L4_F11_READING=a: only reading (a) is checked; the pass for reading (c) was skipped." >&2 ;;
    c) echo "check.sh: L4_F11_READING=c: only reading (c) is checked; the pass for reading (a) was skipped." >&2 ;;
  esac
fi
if [ "$F11" = both ]; then
  if [ "$F11_SWITCH_IN_DIR" = 1 ]; then
    child=""
    f11_stop() { if [ -n "$child" ]; then kill -TERM "$child" 2>/dev/null; wait "$child" 2>/dev/null; fi; exit "$1"; }
    trap 'f11_stop 143' TERM; trap 'f11_stop 130' INT; trap 'f11_stop 129' HUP
    echo "check.sh: pass 1 of 2: reading (a) of fork F11, the reading taken, on the directory as it stands. L4_F11_READING=a runs only this pass."
    L4_F11_READING=a L4_F11_PASS_OF_TWO=1 bash "${BASH_SOURCE[0]}" "$DIR" & child=$!
    wait "$child"; rc_a=$?; child=""
    echo "check.sh: pass 2 of 2: reading (c) of fork F11. L4_F11_READING=c runs only this pass."
    L4_F11_READING=c L4_F11_PASS_OF_TWO=1 bash "${BASH_SOURCE[0]}" "$DIR" & child=$!
    wait "$child"; rc_c=$?; child=""
    if [ "$rc_a" -gt 2 ]; then rc_a=2; fi
    if [ "$rc_c" -gt 2 ]; then rc_c=2; fi
    echo "check.sh: reading (a): exit status $rc_a; reading (c): exit status $rc_c."
    if [ "$rc_a" = 2 ] || [ "$rc_c" = 2 ]; then exit 2; fi
    if [ "$rc_a" != 0 ] || [ "$rc_c" != 0 ]; then exit 1; fi
    exit 0
  fi
  F11=a
fi
case "$F11" in
  a) ;;
  c)
    SRC_DIR="$DIR"
    SWITCH_FILE="bis-reading.l4"
    SWITCH_A='`the taken reading of fork F11` MEANS `a display ends on the next working day`'
    SWITCH_C='`the taken reading of fork F11` MEANS `a display ends on its last day`'
    [ -f "$SRC_DIR/$SWITCH_FILE" ] || { echo "check.sh: L4_F11_READING=c needs $SWITCH_FILE in $SRC_DIR, and it is not there." >&2; exit 2; }
    if [ "$(grep -c -x -F -- "$SWITCH_A" "$SRC_DIR/$SWITCH_FILE")" != 1 ]; then
      echo "check.sh: $SRC_DIR/$SWITCH_FILE must have the line  $SWITCH_A  exactly once (reading (a) set), and it does not." >&2
      exit 2
    fi
    f11tmp="$(mktemp -d "${TMPDIR:-/tmp}/check-f11.XXXXXX")" || { echo "check.sh: cannot make a temporary directory." >&2; exit 2; }
    cp "$SRC_DIR"/*.l4 "$f11tmp"/ || { echo "check.sh: cannot copy the modules of $SRC_DIR." >&2; exit 2; }
    # The one edit: rewrite the line, keeping the rest of the file byte for byte.
    awk -v a="$SWITCH_A" -v c="$SWITCH_C" '$0 == a { print c; next } { print }' "$SRC_DIR/$SWITCH_FILE" > "$f11tmp/$SWITCH_FILE" \
      || { echo "check.sh: cannot write the flipped $SWITCH_FILE." >&2; exit 2; }
    # Prove it is the one edit: exactly one line differs, and it is the one we meant.
    if [ "$(grep -c -x -F -- "$SWITCH_C" "$f11tmp/$SWITCH_FILE")" != 1 ] || [ "$(grep -c -x -F -- "$SWITCH_A" "$f11tmp/$SWITCH_FILE")" != 0 ] \
       || [ "$(diff "$SRC_DIR/$SWITCH_FILE" "$f11tmp/$SWITCH_FILE" | grep -c '^[<>]')" != 2 ]; then
      echo "check.sh: the flip of $SWITCH_FILE did not change exactly the one line it should have." >&2
      exit 2
    fi
    DIR="$f11tmp"
    echo "F11 reading: c (VwVfG 31(4)): the MEANS line of \`the taken reading of fork F11\` in $SWITCH_FILE is flipped in a copy of the directory; the checked-in files are untouched."
    ;;
  *) echo "check.sh: L4_F11_READING must be both, a or c, not '$F11'." >&2; exit 2 ;;
esac

# --- the main binary, when the target is main --------------------------------------------------
MAIN="" MAIN_VERSION=""
case "$TARGET" in
  unstable) echo "check.sh: the target is unstable, so the main check was skipped." >&2 ;;
  main)
    case "$MAIN_TIMEOUT" in
      ""|*[!0-9]*) echo "check.sh: L4_MAIN_TIMEOUT must be a number of seconds, not '$MAIN_TIMEOUT'." >&2; exit 2 ;;
    esac
    MAIN="${L4_MAIN:-}"
    if [ -n "$MAIN" ] && [ -n "${L4_MAIN_BUILD:-}" ]; then
      echo "check.sh: L4_MAIN_BUILD=$L4_MAIN_BUILD is ignored, because L4_MAIN is set; comparing with L4_MAIN=$MAIN." >&2
    fi
    if [ -z "$MAIN" ]; then
      fetch="${L4_FETCH:-$HERE/fetch-main-l4.sh}"
      [ -x "$fetch" ] || fetch="$(command -v fetch-main-l4.sh 2>/dev/null || true)"
      if [ -z "$fetch" ] || [ ! -x "$fetch" ]; then
        echo "check.sh: the target is main, and there is no main-build l4 to compare with: L4_MAIN is not set and fetch-main-l4.sh was not found next to this script." >&2
        echo "          Copy fetch-main-l4.sh from the encoding-a-subject skill's assets/ beside check.sh, or set L4_MAIN=/path/to/a/main/l4." >&2
        echo "          A run with this step missing is not a full check; if the brief says the target is unstable, set L4_TARGET=unstable." >&2
        exit 2
      fi
      MAIN="$("$fetch" ${L4_MAIN_BUILD:+"$L4_MAIN_BUILD"})" || {
        echo "check.sh: the target is main, and fetch-main-l4.sh could not get a main-build l4 (its message is above)." >&2
        echo "          A run with this step missing is not a full check. Set L4_MAIN=/path/to/a/main/l4 to supply one;" >&2
        echo "          if the brief says the target is unstable, set L4_TARGET=unstable." >&2
        exit 2
      }
    fi
    resolved="$(command -v "$MAIN" 2>/dev/null)" || resolved=""
    if [ -z "$resolved" ] || [ ! -x "$resolved" ]; then
      echo "check.sh: the target is main, and '$MAIN' is not an executable l4. A run with this step missing is not a full check." >&2
      exit 2
    fi
    # The main run happens in the module's directory, so a relative path to the binary must be made absolute now.
    case "$resolved" in
      /*) MAIN="$resolved" ;;
      *) MAIN="$(cd "$(dirname "$resolved")" && pwd)/$(basename "$resolved")" ;;
    esac
    MAIN_VERSION="$(env -u JL4_LIBRARY_PATH "$MAIN" --version 2>/dev/null | tr -d '\000' | head -n 1)"
    case "$MAIN_VERSION" in
      unstable-*)
        echo "check.sh: L4_MAIN is an unstable build ($MAIN_VERSION), not a main build. The target is main, so there is nothing to compare." >&2
        exit 2 ;;
      [0-9]*"(main,"*) ;;
      *) echo "check.sh: warning: cannot confirm that $MAIN is a main build (its --version says '${MAIN_VERSION:-nothing}')." >&2 ;;
    esac
    ;;
  *)
    echo "check.sh: L4_TARGET must be main or unstable, not '$TARGET'." >&2
    exit 2 ;;
esac

status=0 total_err=0 total_ok=0 total_bad=0 total_ref=0 n=0
m_err=0 m_ok=0 m_bad=0 m_ref=0 differ=0
if [ "$TARGET" = main ]; then
  echo "target: main. Each module is run with your l4 and with the main build below; the main columns must match."
  echo "main build: ${MAIN_VERSION:-unversioned}"
  printf '%-40s %7s %9s %7s %8s %9s | %6s %9s %7s %8s  %s\n' module errors satisfied failed refused expected "errors" satisfied failed refused "main"
else
  printf '%-40s %7s %9s %7s %8s %9s\n' module errors satisfied failed refused expected
fi
for f in "$DIR"/*.l4; do
  [ -e "$f" ] || { echo "check.sh: no .l4 files in $DIR" >&2; exit 2; }
  m="$(basename "$f")"
  out="$("$L4" run "$f" 2>&1)"; rc=$?
  msgs="$(printf '%s\n' "$out" | grep -A1 -E '^[[:space:]]*Message:')"
  err=$(printf '%s\n' "$out" | grep -c 'DiagnosticSeverity_Error')
  ok=$(printf '%s\n' "$msgs" | grep -cE 'assertion satisfied')
  bad=$(printf '%s\n' "$msgs" | grep -cE 'assertion failed|assertion could not be evaluated')
  ref=$(printf '%s\n' "$msgs" | grep -cE 'assertion refused')
  exp=$(expected_failed "$m")
  if [ "$TARGET" = main ] && ! produced_output "$out"; then
    echo "check.sh: your l4 ('$L4') printed nothing it recognises for $m, so the target check cannot compare anything. A run with this step missing is not a full check." >&2
    exit 2
  fi
  [ $((err - bad)) -eq 0 ] && [ "$ref" -eq 0 ] && [ "$bad" -eq "$exp" ] || status=1
  if [ "$F11_SWITCH_IN_DIR" = 1 ]; then
    got_lines="$(failed_lines "$out")"
    if [ "$F11" = c ]; then want_lines="$(expected_failed_lines_c "$m")"; else want_lines="$(expected_failed_lines_a "$m")"; fi
    if [ "$got_lines" != "$want_lines" ]; then
      status=1
      echo "check.sh: $m under reading ($F11): the failed assertions are at lines '$got_lines' and the declared ones are '$want_lines'." >&2
    fi
  fi
  total_err=$((total_err + err)) total_ok=$((total_ok + ok)) total_bad=$((total_bad + bad)) total_ref=$((total_ref + ref)) n=$((n + 1))
  if [ "$TARGET" = main ]; then
    # The same module, the same counting, with the main build. JL4_LIBRARY_PATH is unset for it: a
    # library path newer than the binary breaks it with errors that look like the module's.
    # It is bounded by L4_MAIN_TIMEOUT: a module main cannot finish is not readable by main.
    mtmp="$(mktemp "${TMPDIR:-/tmp}/check-main.XXXXXX")" || { echo "check.sh: cannot make a temporary file." >&2; exit 2; }
    ( cd "$DIR" && exec env -u JL4_LIBRARY_PATH "$MAIN" run "$m" >"$mtmp" 2>&1 ) &
    mpid=$!
    wd=""
    if [ "$MAIN_TIMEOUT" -gt 0 ]; then
      ( sleep "$MAIN_TIMEOUT"; kill_tree "$mpid" && touch "$mtmp.timeout" ) >/dev/null 2>&1 &
      wd=$!
    fi
    wait "$mpid" 2>/dev/null; mrc=$?
    mpid=""
    if [ -n "$wd" ]; then kill_tree "$wd"; wait "$wd" 2>/dev/null; wd=""; fi
    timedout=0; [ -e "$mtmp.timeout" ] && timedout=1
    mout="$(tr -d '\000' <"$mtmp")"
    rm -f -- "$mtmp" "$mtmp.timeout"; mtmp=""
    if [ "$timedout" = 0 ] && ! produced_output "$mout"; then
      echo "check.sh: the main build ('$MAIN') printed nothing it recognises for $m (it exited $mrc), so the main step could not run. A run with this step missing is not a full check." >&2
      exit 2
    fi
    mmsgs="$(printf '%s\n' "$mout" | grep -a -A1 -E '^[[:space:]]*Message:')"
    merr=$(printf '%s\n' "$mout" | grep -a -c 'DiagnosticSeverity_Error')
    mok=$(printf '%s\n' "$mmsgs" | grep -a -cE 'assertion satisfied')
    mbad=$(printf '%s\n' "$mmsgs" | grep -a -cE 'assertion failed|assertion could not be evaluated')
    mref=$(printf '%s\n' "$mmsgs" | grep -a -cE 'assertion refused')
    verdict="same"
    if [ "$timedout" = 1 ]; then
      verdict="reads differently on main (it did not finish in $MAIN_TIMEOUT s)"
    elif [ "$merr" -ne "$err" ] || [ "$mok" -ne "$ok" ] || [ "$mbad" -ne "$bad" ] || [ "$mref" -ne "$ref" ]; then
      verdict="reads differently on main"
    elif [ "$mrc" != 0 ] && [ "$merr" -eq 0 ] && [ "$rc" = 0 ]; then
      verdict="reads differently on main (it exited $mrc and printed no error)"
    fi
    [ "$verdict" = same ] || { status=1; differ=$((differ + 1)); }
    printf '%-40s %7d %9d %7d %8d %9d | %6d %9d %7d %8d  %s\n' "$m" "$err" "$ok" "$bad" "$ref" "$exp" "$merr" "$mok" "$mbad" "$mref" "$verdict"
    if [ "$verdict" != same ] && [ "$merr" -gt 0 ]; then
      printf '    main says: %s\n' "$(printf '%s\n' "$mout" | first_error)"
    fi
    m_err=$((m_err + merr)) m_ok=$((m_ok + mok)) m_bad=$((m_bad + mbad)) m_ref=$((m_ref + mref))
  else
    printf '%-40s %7d %9d %7d %8d %9d\n' "$m" "$err" "$ok" "$bad" "$ref" "$exp"
  fi
done
if [ "$TARGET" = main ]; then
  printf '%-40s %7d %9d %7d %8d %9s | %6d %9d %7d %8d\n' "TOTAL ($n modules)" "$total_err" "$total_ok" "$total_bad" "$total_ref" "" "$m_err" "$m_ok" "$m_bad" "$m_ref"
else
  printf '%-40s %7d %9d %7d %8d\n' "TOTAL ($n modules)" "$total_err" "$total_ok" "$total_bad" "$total_ref"
fi
echo "(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)"
if [ "$TARGET" = main ]; then
  if [ "$differ" -eq 0 ]; then
    echo "(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)"
  else
    echo "(target main: $differ module(s) read differently on main, so this encoding is not readable by main as it stands; see references/dialects.md in the writing-l4-rules skill, or set L4_TARGET=unstable if the brief says the target is unstable)"
  fi
fi
exit $status
