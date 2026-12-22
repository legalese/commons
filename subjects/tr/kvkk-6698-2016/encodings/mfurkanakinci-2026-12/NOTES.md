# NOTES — Turkish Personal Data Protection Law (KVKK, Law No. 6698)

## Scope

This encoding covers the core data-processing and complaint rules of **Law No. 6698** (*Kişisel Verilerin Korunması Kanunu*, enacted 2016-03-24, Official Gazette No. 29677 of 2016-04-07) from `../../registers/source-bundle/tr-6698-tr.txt`: the three elements of valid explicit consent (Art. 3(1)(a)), all seven statutory processing bases for general personal data (Art. 5(2)(a)-(f)), special-category personal data across both the pre-2024 and post-`2024-06-01` Law No. 7499 regimes plus mandatory KVKK Board security measures (Art. 6), and the mandatory controller application + 30/60-day Board complaint deadlines (Arts. 13–14).

Out of scope: cross-border data transfers (Art. 9), erasure/anonymization regulation (Art. 7), VERBİS registration (Art. 16), and administrative fines (Art. 18).

## Seats

1. **Data subject (*ilgili kişi*) — primary required seat (`tr-6698-seat.l4`):** explicit consent validity, general data lawfulness, special-category lawfulness by date, and KVKK Board complaint eligibility.
2. **Data controller (*veri sorumlusu*) — secondary seat (`tr-6698-seat-controller.l4`):** explicit-consent clause permissibility when an Art. 5(2) statutory basis already exists (Fork F2).

## Provision Coverage Table

| Provision | Turkish Heading | Disposition | Notes |
|---|---|---|---|
| Art. 3(1)(a) | Tanımlar — Açık rıza | encoded | Three conjunctive leaves: specific subject, prior information, free will |
| Art. 5(1)-(2) | Kişisel verilerin işlenme şartları | encoded | Explicit consent + all 7 Art. 5(2)(a)-(f) statutory bases as individual leaves |
| Art. 6(1),(3)-(4) | Özel nitelikli kişisel verilerin işlenme şartları | encoded | Two vintages (pre-2024-06-01 vs Law No. 7499 post-2024-06-01) + mandatory Art. 6(4) Board security measures |
| Art. 11 | İlgili kişinin hakları | inert | Deposited in source bundle; enumerated substantive requests are preconditions for Art. 13 applications |
| Art. 13(2) | Veri sorumlusuna başvuru | encoded | Mandatory 30-day controller response window |
| Art. 14(1)-(2) | Kurula şikâyet | encoded | Mandatory exhaustion of Art. 13 + 30 days from learning response / 60 days absolute from application |

## Fork Register

### Fork F1 — Article 6 Law No. 7499 vintage transition (`2024-05-31` vs `2024-06-01`)
- **Text:** Law No. 7499 Art. 33 repealed Art. 6(2) and replaced Art. 6(3) effective `2024-06-01` (`src:43-65`).
- **Effect:** Before `2024-06-01`, processing health or sexual-life data without explicit consent was permitted solely for public health / medical secrecy purposes; from `2024-06-01`, eight exhaustive grounds apply uniformly across all special categories, including Art. 6(3)(d) right protection and Art. 6(3)(f) employment/OHS/social security obligations. Tested on `2024-05-31` vs `2024-06-01` in `tr-6698-tests.l4`.

### Fork F2 — Obtaining explicit consent when a statutory basis under Art. 5(2) already applies
- **Reading A (`strict Board practice: consent clause invalid when statutory basis applies`):** Established KVKK Board jurisprudence treats asking for explicit consent when an Art. 5(2) statutory basis already governs as misleading and abusive of rights (so a bundled consent clause is invalid).
- **Reading B (`textual reading: valid explicit consent suffices alongside statutory basis`):** Literal reading of Art. 5(1)–(2) does not expressly prohibit redundant consent if genuinely free, informed, and specific.
- **Discriminating test:** `tr-6698-tests.l4` asserts `FALSE` under Reading A and `TRUE` under Reading B when Art. 5(2)(c) contract necessity holds alongside valid consent.

### Fork F3 — Before 1 June 2024, "provided by law" with or without the word "expressly" (added on review)
- **Texts:** the present Art. 6(3)(b) reads "Kanunlarda açıkça öngörülmesi" (`src:47`); the original Art. 6(3) reads, for data other than health and sexual life, "kanunlarda öngörülen hâllerde" (`tr-6698-historical-tr.txt:4`), without "açıkça". For health and sexual life the original has no "provided by law" ground at all, only the public-health and secrecy purposes (`tr-6698-historical-tr.txt:4`).
- **Reading A (taken; the contributor's):** one input, `provided by law`, asks the present, "expressly" question for both periods. Both texts speak of what laws provide for ("öngörülmesi", "öngörülen"), and one input treats them as one question. A case that a law provides for without saying so expressly is answered `unlawful: valid legal basis missing` for a date before 2024-06-01.
- **Reading B (not taken):** the original has no "açıkça", the present text has it, so the two periods ask different questions and the earlier one is the looser. On that reading the same case is lawful before 2024-06-01 and the input is answered TRUE for any case a law provides for.
- **Where the readings give different answers:** only for non-health special-category data, before 2024-06-01, when a law provides for the processing without saying so expressly.
- **How the encoding shows it (shape decided by Claude 2026-12-22, pending Meng's review; assumed, not ruled):** there is no reading selector; adding an input would change the signature of the question. The `@desc` of `provided by law` in `tr-6698-seat.l4` states the default and what to answer on Reading B; the lawful answer for this ground names the reading it applied and the other one. The `unlawful: valid legal basis missing` answer cannot carry such text (the constructor has no field for it), so a user on Reading A who is told "unlawful" is told nothing of Reading B except through the question's `@desc`. Both readings are tested in `tr-6698-tests-review.l4`.
- **Not decided here:** which reading Turkish law takes. No Turkish lawyer has read this.

## Checks

- `L4=l4 L4_MAIN=l4 ./check.sh` (`1.7.119 (main, 48f25ea, 2026-12-20)`): 5 modules, 0 errors, 38 assertions satisfied, 0 failed, 0 refused, identical on `main`.
- `srcrefs.py check --strict ../../registers/source-bundle/tr-6698-tr.txt *.l4`: 50 `src:` lines, 4 runs, 4 locators, 0 problems.

## Seat

Primary seat: `tr-6698-seat.l4` (data subject / *ilgili kişi*). Secondary seat: `tr-6698-seat-controller.l4` (data controller / *veri sorumlusu*, exposing all seven Art. 5(2) statutory grounds for Fork F2).

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-6698-historical-tr.txt` (original Law No. 6698 Art. 6 from Official Gazette 2016-04-07 and Law No. 7499 Arts. 33 & 40).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **5 modules; 0 errors; 38 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-6698-tr.txt *.l4: 50 src: lines, 4 runs, 4 locators, 0 problems`.

## Before trusting this encoding

- **Late controller response (Art. 14(1)):** Consistent with KVKK Board Decision `2019/9`, a controller response delivered after the 30-day Article 13(2) deadline remains an independent ground for a Board complaint within the 30/60-day windows even if substantively adequate.
- **Before trusting this encoding:** Independent Turkish data-protection review (HG1), cross-border transfers (Art. 9 and its 1 September 2024 transition), data-subject rights (Art. 11), and Art. 28 full/partial exemptions are out of scope and would need encoding before reliance.
