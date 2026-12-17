#!/usr/bin/env python3
"""Find, in the graph `l4 explore` builds for pet-z1-model.l4, the positions in which the competent body
owes the art. 7(2) summons and no move it or time can make avoids its breach.

usage:
    l4 explore pet-z1-model.l4 --grid 1 --until 75 --json > z1-graph.json
    python3 -I check-z1-model.py z1-graph.json [-v]

`l4 explore` builds the graph by running the rules: from every position it tries every act the rules offer,
on every day up to the horizon (`--grid 1 --until N`), and the passing of every deadline.
No event date is chosen by hand; the horizon is, and any horizon from day 31 gives the same shortest delay.
The explorer's own property flags (`--always`, `--reachable`) take ledger cells as inputs, and this model keeps
no ledger; the property below is also about successors, not about one position. So the question is put to the
graph that `--json` prints:

    a position is a TRAP when it is not breached, its contract is the competent body's duty to summon,
    it has at least one move, and every move from it (the summons itself included) ends in a breach
    that names the competent body.

For each contract the script prints the size of the graph, the number of traps, the days on which the
petition reaches them, every day of forwarding from which a delivery leads into one, and the path with the
shortest delay between forwarding and receipt, written as a #TRACE that `l4 run` replays.
Under `--grid` the clock is part of a position, so every move into a trap happens on the trap's own day.

Exit status:
  0  the graph is complete (see below), the literal reading has a trap that a delivery of at most
     MAX_DELAY days reaches after a forwarding within the 30 days of art. 6(1), and the purposive reading has no trap:
     finding Z1 as the encoding states it;
  1  the graph is complete, and the finding is not as the encoding states it;
  2  the input cannot be read, or is not the JSON `l4 explore --json` prints;
  3  the graph cannot answer: it was not built with `--grid`, or its frontier was not exhausted, or an act
     was refused, or a move was left untried other than the lapse of the delivery, which has no deadline
     and so no lapse to try. (`l4 explore` itself exits 2 for that one entry, and 2 outranks its own 3,
     so its exit status cannot tell a cut-off search from a complete one; this check can.)
"""
import json
import re
import sys

COMPETENT = "`podmiot właściwy`"
FORWARD = "`przesłać petycję do podmiotu właściwego`"
DELIVER = "`doręczyć petycję podmiotowi właściwemu`"
MAX_DELAY = 1  # days between forwarding and receipt: an assumption (a day's delivery, by post for example)
EXPECTED_UNTRIED = "time runs out on " + DELIVER


class Unreadable(Exception):
    pass


def day_of(path, act):
    for event in path:
        if act in event:
            m = re.search(r" AT (-?\d+(?:\.\d+)?)\s*$", event)
            if m:
                return float(m.group(1))
    return None


def fmt(day):
    return str(int(day)) if day is not None and day == int(day) else str(day)


def incomplete(graph):
    """Why this graph cannot answer, or None."""
    cov = graph["coverage"]
    why = []
    if "grid" not in cov["time"]:
        why.append("not built with --grid, so positions at different clocks are merged")
    if not cov["frontierExhausted"]:
        why.append("frontier not exhausted")
    if cov["stops"]:
        why.append("stopped: %s" % json.dumps(cov["stops"], ensure_ascii=False))
    if cov["refused"]:
        why.append("refused: %s" % json.dumps(cov["refused"], ensure_ascii=False))
    other = [u for u in cov["untried"] if u.get("what") != EXPECTED_UNTRIED]
    if other:
        why.append("untried: %s" % json.dumps(other, ensure_ascii=False))
    return "; ".join(why) or None


def traps(graph):
    states = {s["id"]: s for s in graph["states"]}
    out = {}
    for t in graph["transitions"]:
        if t["kind"] != "terminal":
            out.setdefault(t["from"], []).append(t)
    found = []
    for s in graph["states"]:
        if s["breached"] or not s["residual"].startswith("PARTY " + COMPETENT + " MUST"):
            continue
        moves = out.get(s["id"], [])
        if moves and all(
            states[t["to"]]["breached"] and COMPETENT in states[t["to"]]["breach"] for t in moves
        ):
            found.append(s)
    return states, found


def report(g, verbose):
    """Print the account of one contract; return (trap count, shortest delay or None, why incomplete or None)."""
    name = g["contract"].strip("`")
    states, found = traps(g)
    cov = g["coverage"]
    gap = incomplete(g)
    print(f"{name}, from {g['at']}: {len(g['states'])} states, {len(g['transitions'])} transitions; {cov['time']}")
    if gap:
        print(f"  CANNOT ANSWER: {gap}")
    print(f"  traps: {len(found)}")
    if not found:
        return 0, None, gap
    rcv = sorted(day_of(s["path"], DELIVER) for s in found)
    print(f"  the petition reaches the competent body on day {fmt(rcv[0])}..{fmt(rcv[-1])} in them")
    if "grid" not in cov["time"]:
        return len(found), None, gap
    trap_ids = {s["id"] for s in found}
    entries = []
    for t in g["transitions"]:
        if t["kind"] == "act" and t["to"] in trap_ids and t.get("act") == DELIVER:
            f = day_of(states[t["from"]]["path"], FORWARD)
            r = day_of(states[t["to"]]["path"], DELIVER)
            entries.append((r - f, -f, t["from"], t["to"], f, r))
    if not entries:
        return len(found), None, gap
    fwds = sorted({e[4] for e in entries})
    print(f"  deliveries lead into them from forwarding on every day of {fmt(fwds[0])}..{fmt(fwds[-1])}: {len(fwds)} days, {len(entries)} moves")
    delay, _, frm, to, f, r = min(entries)
    first = day_of(states[to]["path"], FORWARD)
    print(f"  the shortest delay is {fmt(delay)} day(s): forwarded on day {fmt(f)}, received on day {fmt(r)}")
    print(f"  (trap s{to} is the position on day {fmt(r)}; the explorer's text output shows its first path, forwarded on day {fmt(first)})")
    print("  as a trace that `l4 run` replays:")
    print(f"    #TRACE {g['contract']} AT {g['at']} WITH")
    for event in states[frm]["path"]:
        print(f"        {event}")
    print(f"        PARTY doręczyciel DOES {DELIVER} AT {fmt(r)}")
    if verbose:
        for e in sorted(entries, key=lambda e: (e[5], e[4])):
            print(f"    forwarded {fmt(e[4])}, received {fmt(e[5])}: s{e[2]} -> s{e[3]}")
    return len(found), delay, gap


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    verbose = "-v" in sys.argv[2:]
    try:
        try:
            graphs = json.load(open(sys.argv[1], encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise Unreadable(str(e))
        if isinstance(graphs, dict):
            graphs = [graphs]
        if not isinstance(graphs, list) or not graphs:
            raise Unreadable("not a list of explored contracts")
        results = {}
        for g in graphs:
            results[g["contract"].strip("`")] = report(g, verbose)
    except Unreadable as e:
        print(f"cannot read {sys.argv[1]}: {e}")
        return 2
    except (KeyError, TypeError, AttributeError) as e:
        print(f"cannot read {sys.argv[1]}: not the JSON `l4 explore --json` prints ({type(e).__name__}: {e})")
        return 2
    lit, cel = results.get("Z1 literalnie"), results.get("Z1 celowościowo")
    if lit is None or cel is None:
        print("cannot answer: expected both `Z1 literalnie` and `Z1 celowościowo` in the graph")
        return 3
    if lit[2] or cel[2]:
        print("cannot answer: the graph is not complete enough (CANNOT ANSWER above)")
        return 3
    ok = lit[0] > 0 and lit[1] is not None and lit[1] <= MAX_DELAY and cel[0] == 0
    if ok:
        print(f"finding Z1: under the literal reading a delivery of {fmt(lit[1])} day(s), after a forwarding within the 30 days of art. 6(1), leads into a trap; the purposive reading has none")
    else:
        print(f"finding Z1 NOT as the encoding states it (literal: {lit[0]} traps, shortest delay {fmt(lit[1])}; purposive: {cel[0]} traps; MAX_DELAY {MAX_DELAY})")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
