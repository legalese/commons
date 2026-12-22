# NOTES — Turkish Penal Code (Law No. 5237 / TCK)

## Scope

This encoding covers criminal responsibility age brackets, deaf-mute age shifts, juvenile sentencing caps (including Law No. 7593), short-term imprisonment conversion, and suspension of imprisonment under **Law No. 5237** (*Türk Ceza Kanunu*, Official Gazette No. 25611 of 2004-10-12) from `../../registers/source-bundle/tr-5237-tr.txt`: Articles 31(1)–(4), 33(1), 49(2), 50(1)–(4), and 51(1),(3).

## Seat

Primary seat: `tr-5237-seat.l4` (accused, juvenile, or convicted individual).

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-5237-historical-tr.txt` (Law No. 5377 Art. 5 pre-2026 Art. 31(2)–(3) brackets and Law No. 7593 Art. 2 effective `2026-08-18`).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **4 modules; 0 errors; 34 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-5237-tr.txt *.l4: 53 src: lines, 3 runs, 3 locators, 0 problems`.

## Before trusting this encoding

- **Article 61(6) sentence units:** `Imposed prison duration` keeps day-denominated and calendar-year-denominated sentences separate so a 1-calendar-year sentence is not silently conflated with a fixed 365-day count.
- **Before trusting this encoding:** Independent Turkish criminal-law review (HG1), special-part offence definitions, cumulative sentencing, and Law No. 5275 parole/execution rules are out of scope.
