# NOTES — Turkish Code of Obligations (Law No. 6098 / TBK)

## Scope

This encoding covers the core mandatory contractual ceilings of **Law No. 6098** (*Türk Borçlar Kanunu*, Official Gazette No. 27836 of 2011-02-04) from `../../registers/source-bundle/tr-6098-tr.txt`: non-commercial ordinary and default interest caps (Arts. 88 and 120), residential and roofed workplace lease security deposit cap (Art. 342), renewal rent-increase caps across Temporary Articles 1 & 2 and general Art. 344, tenant penalty/acceleration ban (Art. 346), and post-employment non-compete validity and 2-year ceiling (Arts. 444–445).

Out of scope: commercial interest freedom under Turkish Commercial Code (Law No. 6102) Art. 8(1), eviction grounds (Arts. 350–352), and judicial reduction discretion under Art. 445(2).

## Seat

Primary seat: `tr-6098-seat.l4` (tenant, debtor, or employee).

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-6098-historical-tr.txt` (Law No. 7161 Arts. 56 & 69 replacing PPI/ÜFE with CPI/TÜFE effective `2019-01-01`, Law No. 7409 Art. 4, and Law No. 7456 Art. 23).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **4 modules; 0 errors; 35 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-6098-tr.txt *.l4: 36 src: lines, 6 runs, 6 locators, 0 problems`.

## Before trusting this encoding

- **Pre-2019 renewals:** Renewals before `2019-01-01` were governed by the 12-month PPI (*ÜFE*) index prior to Law No. 7161 and are explicitly refused as out of scope.
- **Before trusting this encoding:** Independent Turkish civil/obligations practitioner review (HG1), commercial-rate exceptions (Turkish Commercial Code Art. 8), general limitation periods (Arts. 146–147), and Presidential Decree No. 32 FX lease restrictions under Law No. 1567 would be needed.
