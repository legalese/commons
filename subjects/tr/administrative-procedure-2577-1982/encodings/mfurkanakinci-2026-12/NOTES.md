# Notes — Turkish Administrative Jurisdiction Procedures Law (Law No. 2577 / İYUK)

## Source text

Deposited in `../../registers/source-bundle/tr-2577-tr.txt` (Mevzuat Bilgi Sistemi consolidated extract of Articles 7, 10, 11, 20/A, 45, and 46). Exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.

**Source-extract note:** Line 98 of `tr-2577-tr.txt` preserves a stray consolidation footnote fragment (`"şekilde değiştirilmiştir."`) present in the Mevzuat Bilgi Sistemi PDF text extraction between lines 96 and 99 inside Article 45(1). The deposited text was preserved verbatim without manual tampering, and `src:` comments quote lines 93–96 and 99–100 around it.

## Temporal vintages modelled

1. **Law No. 7331 (`2021-07-14`) — Articles 10(2) and 11(2):** Shortened the implied-rejection (*zımni ret*) silence window from `60` days to `30` days, and shortened the maximum waiting period after a non-final reply under Article 10(2) from `6` months to `4` months.
2. **Law No. 7524 (`2024-08-02`) — Articles 45(1) and 46(1)(b):** Codified the base monetary appeal thresholds as `31,000 TL` for regional administrative appeal (*istinaf*) and `920,000 TL` for Council of State cassation (*temyiz*) following Constitutional Court decision `E.2023/36 K.2023/142`.
3. **Law No. 7589 (`2026-07-31`) — Article 46(2):** Opened 30-day cassation to the Council of State against Regional Administrative Court (*BİM*) decisions that removed the first-instance judgment and issued a new decision in non-Art. 46(1) cases, subject to the six statutory exceptions in Article 46(2)(a)–(f) (including single-judge cases and monetary differences not exceeding the Article 45(1) *istinaf* floor).

## Scope limits

- **Annual monetary revaluation (Additional Article 1 / *Ek Madde 1*):** The codified `31,000 TL` and `920,000 TL` base thresholds in Articles 45(1) and 46(1)(b) are revalued annually at the statutory revaluation rate (*yeniden değerleme oranı*). The rules encode the codified statutory base amounts directly; applying a specific calendar year's revalued threshold requires substituting the annual circular amount.
- **Non-monetary disputes (`dispute value TRY = 0`):** Purely non-monetary cancellation actions are treated as not barred by the monetary *istinaf* floor (Art. 45(1) applies the monetary finality bar to monetary-valued disputes).
- **Judicial recess and holiday extensions (Article 8):** Calendar extension of deadlines falling on weekends, public holidays (Law No. 2429), or the judicial recess (*adli tatil*) is outside the current single-statute encoding.

## Seat

Primary seat: `tr-2577-seat.l4` (citizen or taxpayer challenging an administrative act or court judgment, exposing Art. 7, Art. 10, Art. 11, Art. 20/A, Art. 45, and Art. 46 including all Art. 46(2) exclusions).

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-2577-historical-tr.txt` (Law No. 7331 Arts. 1–3, Art. 5 [Temp. Art. 10], & Art. 27 effective `2021-07-14`; Law No. 7524 Arts. 52–54 [Add. Art. 1] & Art. 60 effective `2024-08-02`; and Law No. 7589 Arts. 5–6, Temp. Art. 1(3), & Art. 26 effective `2026-07-31`).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **4 modules; 0 errors; 22 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-2577-tr.txt *.l4: 49 src: lines, 5 runs, 5 locators, 0 problems`.

## Before trusting this encoding

- **Enacting body:** Law No. 2577 was enacted on `1982-01-06` by the National Security Council (*Milli Güvenlik Konseyi*) and subsequently amended by the TBMM.
- **Additional Article 1 annual revaluation:** Callers may supply the filing-year revalued *istinaf*, former Art. 46(1)(c), and *temyiz* thresholds (or pass `0` to evaluate against the codified Law No. 7524 statutory base amounts).
- **Before trusting this encoding:** Independent Turkish administrative-law review (HG1), official annual Additional Art. 1 threshold circulars, Art. 8 judicial recess / holiday extensions, and Art. 27 stay-of-execution rules are needed.
