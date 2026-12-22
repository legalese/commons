# Notes — Turkish Social Insurance and General Health Insurance Law (Law No. 5510)

## Source text

Deposited in `../../registers/source-bundle/tr-5510-tr.txt` (Mevzuat Bilgi Sistemi consolidated extract of Article 28 and Temporary Article 95). Exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.

## Key statutory features encoded

1. **Article 28(2)(a)–(b) gradual age phase-in (`2036–2048`):** Standard old-age pension requires `7,200` premium days for Art. 4(1)(a) employees (SSK) and `9,000` premium days for Art. 4(1)(b) self-employed (Bağ-Kur) and Art. 4(1)(c) civil servants. Crucially, the statute fixes the governing age threshold (`58`/`60` rising biennially from `2036-01-01` to `65` on `2048-01-01`) according to **the date on which the premium-day requirement is fulfilled**, not the claim date.
2. **Article 28(3) reduced-day pathway:** `5,400` premium days with `+3` years added to the governing Art. 28(2) age threshold, capped at `65`.
3. **Special pathways without standard age thresholds:**
   - Art. 28(4): pre-entry severe disability (15 insurance years + `3,960` days, no age requirement).
   - Art. 28(5)(a): 50%–59% certified work-capacity loss (16 years + `4,320` days, no age requirement).
   - Art. 28(5)(b): 40%–49% certified work-capacity loss (18 years + `4,680` days, no age requirement).
   - Art. 28(6): 20+ years underground mining -> age `50`.
   - Art. 28(7): certified premature aging -> age `55`.
4. **Article 28(8) disabled-child credit:** For female insured persons with a severely disabled child requiring constant care, one-quarter (`1/4`) of post-entry-into-force premium days is both added to total premium days and deducted from the retirement age threshold. Computed as a dedicated exact-rational output in `Article 28(8): compute disabled-child premium and age credit`; callers applying the credit to an Article 28(2) claim adjust their effective days/age accordingly.
5. **Procedural bars (Article 28(9)–(10)):** Job separation/declaration and written claim (Art. 28(9)), plus zero social security / general health insurance premium debt for Art. 4(1)(b) self-employed claimants at the claim date (Art. 28(10)).
6. **Temporary Article 95 — EYT (Law No. 7438, `2023-03-03`):** Waives the statutory age requirement for claimants filing on or after `2023-03-03` who entered social security on or before `1999-09-08` (covered by Law No. 506 Temp. Art. 81(1)(B), Law No. 1479 Temp. Art. 10(2), Law No. 2925 Temp. Art. 2(1)(B), or Law No. 5434 Temp. Art. 205) and meet all non-age conditions. Models the exact `1999-09-08` vs `1999-09-09` cohort cliff and the bar against retroactive payment for claims predating `2023-03-03`. Note that Law No. 506 Temp. Art. 81(1)(A) (pure pre-1999 full-period category, already age-free) and Law No. 7524's repeal of the former 5-point employer incentive subsection (Temp. Art. 95(2), `2024-09-01`) are separate from the core EYT worker age waiver.

## Seat

Primary seat: `tr-5510-seat.l4` (insured worker checking Art. 28 old-age pension eligibility with Art. 28(8) disabled-child credit wired directly into effective days/age, plus Temporary Art. 95 EYT eligibility).

## Historical source texts

Companion historical text deposited in `../../registers/source-bundle/tr-5510-historical-tr.txt` (Law No. 7438 enacting Temporary Art. 95 EYT effective `2023-03-03`).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **4 modules; 0 errors; 21 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-5510-tr.txt *.l4: 59 src: lines, 4 runs, 4 locators, 0 problems`.

## Before trusting this encoding

- **Art. 28(3) and Art. 28(7) specifics:** Art. 28(3)'s `+3` age threshold is anchored to the separate `reduced 5400-day completion date`, and Art. 28(7) premature aging applies a `5,400`-day premium requirement (per SGK Circular `2018/38`).
- **Temporary Article 6 guard:** For Art. 4(1)(a) workers first insured between `2008-05-01` and `2015-12-31` with `4,600–5,399` days, the encoding returns an explicit out-of-scope notice pointing to Temporary Article 6's graduated reduced-day table rather than misclassifying them as ineligible.
- **Before trusting this encoding:** Independent Turkish social-security practitioner review (HG1), Temporary Article 6 full graduated table, pre-1999 Law No. 506 Temp. Art. 81(1)(B) graduated premium tables, and pension benefit formulas (Art. 29) are needed.
