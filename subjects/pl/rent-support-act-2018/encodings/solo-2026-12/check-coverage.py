#!/usr/bin/env python3
"""Join the coverage table of NOTES.md to Nomystria's fragment addresses.

Usage:  python3 -I check-coverage.py NOTES.md DU_2018_1540.csv

NOTES.md holds the coverage table under the heading "## Coverage": a markdown
table whose first column is an address in Nomystria's form ("art. 16 ust. 9a",
"art. 2 pkt 6") and whose third column is the disposition.
The CSV is Nomystria's hand-checked classification of the Act's fragments
(github.com/michalasobczak/nomystria-polskie-prawo-lean); it is not deposited
here, and NOTES.md gives its sha256.  Only its `adres` column is read.

A CSV address A falls under a row R when A == R or A starts with R + " ".
A row written "X (alone)" matches only the address X itself, so that the
lead-in of an article or paragraph can have its own disposition while its
points have others.  The check fails when
  * a CSV address matches no row, or more than one row;
  * a row matches no CSV address (printed, not a failure, for rows that say
    "not in the CSV");
  * two rows overlap (one is a prefix of the other, without "(alone)").
It prints, per disposition, the number of rows and of CSV fragments.
"""
import csv
import re
import sys


def read_rows(notes_path):
    text = open(notes_path, encoding="utf-8").read()
    m = re.search(r"^## Coverage\s*$(.*?)(?=^## )", text, re.S | re.M)
    if not m:
        sys.exit("no '## Coverage' section in " + notes_path)
    rows = []
    for line in m.group(1).split("\n"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0].lower() in ("address", "adres") or set(cells[0]) <= set("-: "):
            continue
        rows.append((cells[0], cells[1], cells[2]))
    return rows


def spec(addr):
    alone = addr.endswith(" (alone)")
    return (addr[: -len(" (alone)")] if alone else addr), alone


def matches(frag, row_addr):
    base, alone = spec(row_addr)
    if alone:
        return frag == base
    return frag == base or frag.startswith(base + " ")


def main():
    notes, csv_path = sys.argv[1], sys.argv[2]
    rows = read_rows(notes)
    frags = [r["adres"].strip() for r in csv.DictReader(open(csv_path, encoding="utf-8"))]
    bad = 0
    # overlap between rows
    for i, (a, _, _) in enumerate(rows):
        for j, (b, _, _) in enumerate(rows):
            if i == j:
                continue
            ba, aa = spec(a)
            bb, _ab = spec(b)
            if not aa and (bb == ba or bb.startswith(ba + " ")):
                print("OVERLAP: row %r contains row %r" % (a, b))
                bad += 1
    per_row = {a: 0 for a, _, _ in rows}
    for f in frags:
        hit = [a for a, _, _ in rows if matches(f, a)]
        if len(hit) != 1:
            print("FRAGMENT %r matches %d rows: %s" % (f, len(hit), hit))
            bad += 1
        for a in hit:
            per_row[a] += 1
    for a, subj, disp in rows:
        if per_row[a] == 0 and "not in the CSV" not in subj + disp:
            print("row with no CSV fragment: %r" % a)
    tally = {}
    for a, subj, disp in rows:
        key = disp.split(";")[0].split(":")[0].strip().lower()
        r, fr = tally.get(key, (0, 0))
        tally[key] = (r + 1, fr + per_row[a])
    print("CSV fragments: %d (distinct addresses %d); rows: %d" % (len(frags), len(set(frags)), len(rows)))
    for k, (r, fr) in sorted(tally.items()):
        print("  %-14s rows %3d  fragments %3d" % (k, r, fr))
    print("problems: %d" % bad)
    sys.exit(1 if bad else 0)


main()
