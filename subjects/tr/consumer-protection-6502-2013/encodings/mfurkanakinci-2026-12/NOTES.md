# Notes — Turkish Law on the Protection of the Consumer (Law No. 6502 / TKHK)

## Source text

Deposited in `../../registers/source-bundle/tr-6502-tr.txt` (Mevzuat Bilgi Sistemi consolidated extract of Articles 8, 10, 11, 12, 18, 47, 48, and 56). Exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.

## Seats and structure

- Primary seat: `tr-6502-seat.l4` (consumer checking defect burden of proof, Article 11 elective remedies, Article 12 limitation, and Articles 18/47/48 withdrawal rights).
- Secondary seat: `tr-6502-seat-seller.l4` (seller/provider checking Article 48(3) 30-day delivery compliance, Article 56 warranty compliance, and Article 47(4) written-form asymmetry).

## Modelling notes

1. **Uninformed withdrawal 1-year extension (Articles 47(6) and 48(4)):** Computed using exact calendar arithmetic via `daydate`: `add years (Date (Day start PLUS 14)) 1`, handling both 379-day non-leap spans and 380-day leap-year spans crossing 29 February.
2. **Article 11(4) regulation override:** Article 11(4) sets general fulfilment limits of `30` business days (movables) and `60` business days (residential/holiday immovables), while allowing the After-Sales Services Regulation (*Satış Sonrası Hizmetler Yönetmeliği*, under Art. 58) to set specific maximum repair times for listed goods (e.g. `20` business days for many consumer electronics). Only the statutory 30/60 business-day rules are encoded here.
3. **Article 11(2) respondent asymmetry:** Rescission (*sözleşmeden dönme*) and proportional price reduction (*bedelden indirim*) can be exercised only against the seller; free repair and replacement can be exercised against the seller, manufacturer, or importer jointly and severally, subject to the manufacturer/importer's defence that the defect arose after market placement.
4. **Article 10(1) 6-month presumption:** Computed using exact `daydate` `add months deliveryDate 6` against `defect appearance date`, together with the statutory compatibility condition (`presumption compatible with nature of good or defect`).

## Seat

Primary seat: `tr-6502-seat.l4` (consumer, cross-gating Art. 10(2) known-defect and Art. 12 limitation bars into remedy status and exposing all Art. 18(3)–(4) exceptions). Secondary seat: `tr-6502-seat-seller.l4` (seller/provider).

## Historical source texts

Consolidated current text in `../../registers/source-bundle/tr-6502-tr.txt` (incorporating Law No. 7392 Art. 7 on Art. 48(3)).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **5 modules; 0 errors; 31 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-6502-tr.txt *.l4: 69 src: lines, 7 runs, 7 locators, 0 problems`.

## Before trusting this encoding

- **Calendar precision:** Uses `daydate` exact `add months` (6 months from delivery to defect appearance under Art. 10(1)) and `add years` (1 year after the 14-day withdrawal period under Arts. 47(6) & 48(4), preserving leap-year 380-day spans).
- **Before trusting this encoding:** Independent Turkish consumer-law review (HG1), After-Sales Services Regulation product repair tables (Art. 58), Distance Contracts Regulation Art. 15 enumerated exceptions, and consumer arbitration board monetary ceilings are out of scope.
