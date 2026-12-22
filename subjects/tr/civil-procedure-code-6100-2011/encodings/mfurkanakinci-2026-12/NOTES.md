# Notes — Turkish Code of Civil Procedure (Law No. 6100 / HMK)

## Source text

Deposited in `../../registers/source-bundle/tr-6100-tr.txt` (Mevzuat Bilgi Sistemi consolidated extract of Articles 107, 109, 176, 177, 345, and 361). Exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.

## Temporal vintages modelled

1. **Law No. 6644 (`2015-04-11`) — Article 109(2) repeal.** Before 11 April 2015, Article 109(2) barred partial claims (*kısmi dava*) when the amount of the claim was undisputed or clearly determinable. After repeal, divisible claims may be brought partially regardless of determinability.
2. **Law No. 7251 (`2020-07-28`) — Article 177(2) post-remand *ıslah*.** Before 28 July 2020, procedural amendment (*ıslah*) was barred once the first-instance investigation phase ended (settled by Court of Cassation Unification of Case-Law decisions). Law No. 7251 enacted Article 177(2), permitting *ıslah* after a Cassation reversal (*bozma*) or regional appellate removal (*kaldırma*) if the first-instance court performs an investigation act, without undoing vested rights acquired by compliance with reversal.
3. **Law No. 7589 (`2026-07-31`) — Article 107 repeal & Article 109(4).** Effective 31 July 2026, Law No. 7589 repealed the indefinite-debt claim (*belirsiz alacak davası*, Art. 107) and added Article 109(4), granting plaintiffs in partial claims a one-time claim increase up to the close of investigation exempt from the ban on expanding claims, with retroactive interruption of limitation back to the filing date.

## Seat and design choices

- Primary seat: `tr-6100-seat.l4` (civil litigant).
- `Articles 107 and 109` keeps pre-repeal Art. 107, pre-2015 Art. 109(2), Art. 109(3) express waiver, and post-2026 Art. 109(4) distinct by filing date.
- `Articles 345 and 361` encode the uniform 2-week (14-day) statutory *istinaf* and *temyiz* deadlines from service (*tebliğ*). Special statutory deadlines (such as enforcement or labour exceptions) and statutory monetary appeal floors (Arts. 341 and 362) are intentionally out of scope.
- Under Article 177(2) sentence 2 (*"bozma kararına uymakla ortaya çıkan hukuki durum ortadan kaldırılamaz"*), substantive vested-right preservation is a case-specific judicial determination not reduced to a boolean flag in the core admissibility check.

## Seat

Primary seat: `tr-6100-seat.l4` (civil litigant).

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-6100-historical-tr.txt` (original Law No. 6100 Arts. 93, 107, 109, 448; Law No. 6644 Arts. 4–5; Law No. 7251 Arts. 7 & 63; Law No. 7589 Arts. 19–20, Temp. Art. 1(10), and Art. 26).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **4 modules; 0 errors; 16 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-6100-tr.txt *.l4: 25 src: lines, 3 runs, 3 locators, 0 problems`.

## Before trusting this encoding

- **Before trusting this encoding:** Independent Turkish civil-procedure review (HG1), monetary appeal floors (Arts. 341 & 362), judicial recess (Arts. 102–104), and case-specific vested-right preservation under Art. 177(2) sentence 2 are out of scope.
