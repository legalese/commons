# NOTES — Turkish Labor Law (Law No. 4857 / 4857 sayılı İş Kanunu)

## About this review (2026-12-22)

The contributor `mfurkanakinci` made this encoding.
It was reviewed for Commons on 2026-12-22 with the help of Claude, an AI model, and **nobody has reviewed the encoding or the review as a whole**: every reading of Turkish law in the fork register and in the changes below is a question for a lawyer, not a ruling.
The fixes sit on top of the contributor's own commit as separate commits, so that their commit and authorship stay.
Where the text does not settle a reading, the contributor's reading stays the default and the other reading is recorded in the fork register; the section "Changes made on review" lists each change with its old and new answer.
The deposited statute text is the contributor's, exactly as fetched; nothing under `../../registers/` was changed.

## Method

- **Sources.** The contributor deposited the consolidated text of ten articles of Law No. 4857 from Mevzuat Bilgi Sistemi (`../../registers/source-bundle/tr-4857-tr.txt`) and a companion extract of three amending laws, Laws No. 6552, 6645 and 7036 (`tr-4857-historical-tr.txt`).
  Line numbers (`src:N`) in this file and in the L4 are lines of those files.
  The deposit has no paragraph numbers; the paragraph numbers used here follow the contributor's own citations (17(6), 41(6)-(10), 53(4)-(5), 71(4)-(5)) and the layout of the lines.
- **Structure (the contributor's).** A domain module of nouns, one rules module, an employee seat and an employer seat that call the rules, and a tests module whose header says that every expected value is derived by hand from the deposit.
  Each rule carries an `@ref` with a `src:` locator and the quoted lines, checked by `srcrefs.py`.
- **How the review worked.** Read every file against the deposit; ran every module on three builds of `l4`; for each point, wrote the test from the words of the article first and kept the failing run; then made the smallest change, in its own commit.
  Tests added on review are in `tr-4857-tests-review.l4`; a contributor's test was edited only where its expected value or comment said the wrong thing, and each such edit is listed below.
- **Dialect.** The target is `main` (`encoding.json`): the files read the same on `main` 1.7.119 and on the unstable builds, and use no `REFUSE`.

## Scope

**Encoded:** the paragraphs that the coverage table below marks `encoded`.
That is Article 15(1) and the first sentence of 15(2) (probation); Article 17(1)-(3) and (6) (notice brackets, contractual increase, and the three-times indemnity with a flag for the payment of 17(4)); Article 18(1) and (5), and 18(4) as the meaning of two inputs (job security); Article 20(1) (which procedure and which date regime); Article 21(1), (3) and (6) as constants; Article 41(1)-(4) and (6)-(10) (overtime and extra hours, consent, the 270-hour limit, underground mining) with Articles 42 and 43 as the reason for overtime; Article 53(1) and (3)-(5) (annual leave); Article 71(1) and (4)-(5) (child and young worker limits).
No money is computed: no rule takes a wage.

**Not encoded:** every other paragraph of those ten articles, each marked `inert`, `out-of-scope` or `deferred` with a reason in the coverage table; severance pay (*kıdem tazminatı*, which remains governed by surviving Article 14 of Law No. 1475 via Article 120); summary dismissal grounds (Arts. 24-25); collective redundancy (Art. 29); subcontracting (Art. 2); and the regulations that Articles 41 and 71 refer to, which are not deposited.

## Seats

1. **Employee (*işçi*) — primary required seat (`tr-4857-seat.l4`):** answers probation validity, statutory notice weeks, job security eligibility, reemployment challenge procedure, annual paid leave minimums, overtime and extra hours (two questions, see Fork F4), and child and young worker hour limits.
2. **Employer (*işveren*) — secondary seat (`tr-4857-seat-employer.l4`):** answers bad-faith termination indemnity exposure under Art. 17(6) and the statutory figures after an invalid dismissal under Art. 21, sharing `tr-4857-rules.l4` so the two seats cannot diverge.

## Provision Coverage Table

One row for each paragraph (*fıkra*) of each deposited article, 53 rows in all.
The deposit prints no paragraph numbers.
Its own cross-references fix some of them: the fourth paragraph of Art. 17 ("dördüncü fıkra", line 32); the first, third and fourth of Art. 20 (the amendment notes at lines 70, 82 and 85); the second and third of Art. 21 (lines 100-101 and 113-114); the eighth, ninth and tenth of Art. 41 (Law 6552 Art. 4 adds two paragraphs after the eighth, and its Art. 145(a) names the tenth: `tr-4857-historical-tr.txt` lines 12-13 and 31-33); the fourth of Art. 53 (Law 6552 Art. 5, historical lines 23-28); and the first, third, fourth and fifth of Art. 71, with the paragraph added at its end as the sixth (Law 6645 Art. 38, historical lines 61-67).
The other numbers are counted from the layout of the lines and agree with the contributor's citations (17(6), 41(6)-(10), 53(4)-(5), 71(4)-(5)); the `Lines` column says which lines each row means, so a reader can check a break that was counted and not cross-referenced.
Dispositions: `encoded` (a rule or an input carries it), `inert` (quoted or noted but nothing to compute), `out-of-scope` (with the reason), `deferred` (operative and encodable from the deposit, not done).
Dispositions on this review's rows were decided by Claude 2026-12-22, pending Meng's review.

### Art. 15 — Deneme süreli iş sözleşmesi

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 15(1) | 6 | encoded | Probation clause of at most 2 months, up to 4 months by collective agreement (`Article 15: assess probation period`). |
| 15(2) | 7 | encoded (first sentence); out-of-scope (second) | First sentence: no notice during probation; used as the `in valid probation` input of the Art. 17 question. The "tazminatsız" (without indemnity) half has no output, because the encoding has no indemnity amounts. Second sentence: the worker keeps pay and other rights for the days worked; no wage is computed. |

### Art. 17 — Süreli fesih

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 17(1) | 11-12 | encoded | Notice before ending an indefinite-term contract. A fixed-term contract answers `not applicable to fixed-term contract under Article 17`. |
| 17(2) | 13-22 | encoded | Brackets (a)-(d): 2, 4, 6 and 8 weeks. Forks F6 (exactly 18 months) and F7 (part-months). |
| 17(3) | 23 | encoded | The brackets are minima; a longer contractual period applies; a shorter one is overridden. Fork F3. |
| 17(4) | 24-25 | deferred | The party who gives no notice owes the pay for the notice period. Cited under the notice-weeks rule but not computed, because the encoding takes no wage; the Art. 17(6) answer carries a flag (`additional notice pay`) that points to it. |
| 17(5) | 26 | deferred | The employer may end the contract by paying the notice-period pay in advance. No rule; it appears only in the words of the employer seat's `notice requirement violated` input ("notice or pay in lieu"). |
| 17(6) | 27-33 | encoded (sentences 2 and 3); out-of-scope (sentence 1) | Sentences 2 and 3: three times the notice pay for abusive termination of a worker outside Arts. 18-21, and the extra payment of paragraph 4 if notice was not given (the multiplier 3 and a flag). Fork F8. Sentence 1 (failing to give notice, or paying in advance, does not stop Arts. 18-21 applying): nothing to compute, because the encoding answers each article separately. |
| 17(7) | 34-37 | out-of-scope | What counts as pay for notice pay and indemnities (money and benefits beyond the Art. 32(1) wage). Art. 32 is not deposited and the encoding takes no wage. |

### Art. 18 — Feshin geçerli sebebe dayandırılması

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 18(1) | 41-45 | encoded | Coverage test: 30 or more workers, at least 6 months of seniority, an indefinite-term contract; no seniority needed for underground work from 2014-09-11 (Law 6552 Art. 2). Coverage means the employer must rely on a valid reason; whether a given reason is valid is not decided. |
| 18(2) | 46 | out-of-scope | Periods under Art. 66 count towards the 6 months. Art. 66 is not deposited; the months input is asked as a total. |
| 18(3) | 47-59 | deferred | The six reasons that never justify dismissal (union membership and activity, union representation, complaints against the employer, race and similar grounds, absence during the Art. 74 periods, short absence through illness or accident). Operative and encodable one leaf for each reason; no rule, because the encoding has no input for the reason given. |
| 18(4) | 60-62 | encoded | As the meaning of two inputs: the service length is the total with the employer, and the worker count is the total across the employer's workplaces in the same line of business (the `@desc`s of `tenure months` and `workplace employee count` say so). The encoding does not compute either total. |
| 18(5) | 63-66 | encoded | Two kinds of employer representative are excluded: the manager of the whole enterprise and the deputy, and the manager of the whole workplace who can hire and dismiss. Fork F8. |

### Art. 20 — Fesih bildirimine itiraz ve usulü

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 20(1) | 70-79 | encoded | Which procedure applies, by filing date: from 2018-01-01 mediation first, then a suit within 2 weeks of the final report; the 2-week mediation window after a dismissal for skipping mediation. The question takes no notice date and returns a label, not a deadline. The pre-2018 answer has no source in the deposit (see "Limits"). |
| 20(2) | 80-81 | out-of-scope | Burden of proof: the employer proves the valid reason, the worker any other reason they allege. A rule for the court on who proves what; no input or answer of the encoding concerns evidence. |
| 20(3) | 82-84 | out-of-scope | The case is decided urgently; appeal rules. Court procedure. |
| 20(4) | 85-86 | inert | Annulled by Constitutional Court decision 19/10/2005 (E.:2003/66, K.:2005/72); no text remains. |

### Art. 21 — Geçersiz sebeple yapılan feshin sonuçları

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 21(1) | 90-94 | encoded | Reinstate within 1 month; otherwise an indemnity of at least 4 and at most 8 months of pay. The first sentence (lines 90-92) states the duty "when" invalidity is decided (*karar verildiğinde*) and has no express "from"; the second (lines 92-94) ties the indemnity to the employer not reinstating the worker within a month "on the worker's application" (*başvurusu üzerine*). Taking the application as the start of the month is our reading, not ruled. Returned as constants (the question takes no facts). |
| 21(2) | 95-96 | out-of-scope | The court or arbitrator fixes the indemnity amount when the worker is not reinstated. A judgment left to someone else; the encoding returns the range of 21(1). |
| 21(3) | 97-98 | encoded | Pay and other rights for the time not worked until the decision becomes final, up to 4 months. A constant. |
| 21(4) | 99-101 | out-of-scope | The court or arbitrator states the indemnity and the 21(3) pay in money, on the pay at the date of the suit. Needs a wage; the encoding takes none. |
| 21(5) | 102-105 | out-of-scope | Advance notice pay and severance pay are set off against the payment; notice pay not given is paid separately. Needs money amounts, and severance pay is out of scope. |
| 21(6) | 106-109 | encoded | The worker must apply to the employer within 10 working days of service of the final decision, or the dismissal stands. The 10 is a constant; the consequence of missing it is not computed. |
| 21(7) | 110-118 | deferred | If the parties agree in mediation to reinstate, the agreement must fix the start date, the pay of 21(3) and the indemnity of 21(2); otherwise there is no agreement; if the worker does not start on the date, the dismissal becomes valid. Operative, but needs mediation facts the encoding does not take. |
| 21(8) | 119-120 | inert | Paragraphs 1 to 3 cannot be changed by contract. The encoding returns their figures as constants and takes no contract terms, so there is nothing to compute. |

### Art. 41 — Fazla çalışma ücreti

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 41(1) | 124-129 | encoded (sentences 1 and 2); out-of-scope (sentence 3) | Overtime ("fazla çalışma") is work above 45 hours a week. Sentence 3 (under the Art. 63 equalisation system a week above 45 is not overtime if the average does not exceed the normal week): Art. 63 is not deposited; the question takes the hours worked "without equalization". |
| 41(2) | 130-131 | encoded | +50% for each hour above 45, carried as the label `overtime hours (1.50x)`; no pay amount is computed. |
| 41(3) | 132-136 | encoded | Hours between a contract shorter than 45 and 45 are "fazla sürelerle çalışma", +25% (`extra hours (1.25x)`). |
| 41(4) | 137-139 | encoded | Free time instead of pay: 1 hour 30 minutes for each overtime hour, 1 hour 15 minutes for each extra hour (`total free time minutes`). |
| 41(5) | 140-141 | deferred | The worker uses the free time within six months, in working time, without pay deduction. No rule: the questions take no dates for the free time. |
| 41(6) | 142-143 | encoded | No overtime in health-limited work (Art. 63) and night work (Art. 69). Fork F4. |
| 41(7) | 144 | encoded | The worker's consent is required. Without it the answer still carries the hours, their free time and the annual-cap flag, flags that consent is missing and names the reading applied, which is the contributor's: overtime actually worked is payable (Fork F5). |
| 41(8) | 145 | encoded | The 270-hour annual limit (the flag `within 270-hour annual cap`). The flag compares the annual total entered with 270 and does not decide whether the hours between a contract shorter than 45 and 45 count towards it (see Limits). |
| 41(9) | 146-147 | encoded | No overtime for underground mining outside Arts. 42 and 43, from 2014-09-11 (Law 6552 Art. 4). |
| 41(10) | 148-151 | encoded | Underground mining under Arts. 42 and 43: at least +100% above the weekly threshold, 36 hours from 2015-01-01 and 37.5 hours from 2015-04-23 (Law 6552 Art. 145(a), Law 6645 Art. 34). |
| 41(11) | 153-154 | out-of-scope | How overtime and extra hours are applied is shown in a regulation. Not deposited; it may bear on Fork F4. |

### Art. 42 — Zorunlu nedenlerle fazla çalışma

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 42(1) | 158-162 | encoded | Overtime for breakdown, urgent work or force majeure is taken as a reason (`compulsory reasons (Article 42)`); the answer notes that adequate rest is required but computes no rest. |
| 42(2) | 163-164 | encoded | Art. 41(1)-(3) apply to the pay for such overtime; the answer applies the hour classification of those paragraphs. |

### Art. 43 — Olağanüstü hallerde fazla çalışma

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 43(1) | 168-171 | encoded | Overtime during mobilisation is taken as a reason (`extraordinary circumstances (Article 43)`); the answer notes that the decree of the President is a prerequisite. What the decree may set is not computed. |
| 43(2) | 172-173 | encoded | Art. 41(1)-(3) apply to the pay; as for Art. 42(2). |

### Art. 53 — Yıllık ücretli izin hakkı ve izin süreleri

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 53(1) | 177-178 | encoded | At least one year of service, probation included, gives the right (`not yet eligible: less than one year of service`). Fork F7: a worker with 0.9 years is not yet eligible and one with 1 year is. |
| 53(2) | 179 | inert | The right to annual leave cannot be waived. The question returns the minimum entitlement and takes no waiver. |
| 53(3) | 180-181 | encoded | Seasonal or campaign work under one year is excluded. |
| 53(4) | 182-187 | encoded | 14, 20 and 26 days by length of service; +4 days for underground work from 2014-09-11. Forks F2 and F7: only completed years count, which is the contributor's reading, and the answer names the reading where counting a part-year would give another figure. |
| 53(5) | 188-189 | encoded | At least 20 days for workers aged 18 or under and 50 or over. Forks F1 and F2. |
| 53(6) | 190 | inert | Contracts may increase the leave. The answer is already a minimum (`minimum annual paid leave days`) and the question takes no contract term. |

### Art. 71 — Çalıştırma yaşı ve çocukları çalıştırma yasağı

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 71(1) | 194-202 | encoded | Under 15 prohibited; at 14 or over and past the compulsory primary-education age, light work; under 14, art, culture and advertising with a written contract and a permit for each activity. Forks F10; the age test was corrected on review (Finding 1). |
| 71(2) | 203-206 | out-of-scope | Safety, health and development are to be considered when placing children and young workers; the work must not stop schooling. A duty of care with no condition the encoding can test; the `light work` input stands for the regulation's list. |
| 71(3) | 207-212 | out-of-scope | The work forbidden to under-18s, the work allowed at 15 to 17, the light work for children of 14 past the compulsory age, and the kinds of work for 16- and 17-year-olds are set by a regulation of the Ministry that is not deposited. The `light work` input stands for it. Line 212 carries a deposit artefact (see "Deposit artefacts"). |
| 71(4) | 213-217 | encoded | Hours for a child past the compulsory primary-education age and not in formal schooling: 7 a day and 35 a week; art, culture and advertising 5 and 30; 8 and 40 from age 15. |
| 71(5) | 218-221 | encoded | Pre-school children and schoolchildren in the education period: 2 hours a day and 10 a week (first sentence, lines 218-219); in the school holidays the hours may not exceed the fourth paragraph's figures (second sentence, lines 220-221: the `during school term` FALSE branch gives them). Fork F9. The second sentence belongs to this paragraph: Law 6645 Art. 38 changes "birinci" to "dördüncü" in the fifth paragraph, and "dördüncü" occurs in this paragraph only at line 220. |
| 71(6) | 222-227 | out-of-scope | The scope of the art, culture and advertising work, the permits, the hours by age group and the rest are set by a regulation that is not deposited. |

## Figures

The figures the questions return, each with its provision and the deposit lines that state it.
No amount of money is computed.

| Figure | Value | Provision | Lines |
|---|---|---|---|
| Probation clause | at most 2 months; up to 4 months by collective agreement | 15(1) | 6 |
| Notice | under 6 months of service 2 weeks; 6 months up to 1.5 years 4 weeks; 1.5 years up to 3 years 6 weeks; more than 3 years 8 weeks (exactly 1.5 years: Fork F6) | 17(2)(a)-(d) | 14-21 |
| Abusive termination outside Arts. 18-21 | three times the notice pay | 17(6) | 29-32 |
| Job security | 30 or more workers; at least 6 months of seniority; indefinite-term contract | 18(1) | 41-44 |
| Reinstatement | within 1 month; the indemnity of 4 to 8 months of pay follows if the employer does not reinstate within a month of the worker's application (taking the application as the start is our reading, not ruled); the application is due within 10 working days of service of the final decision | 21(1), (6) | 90-94, 106-107 |
| Pay for time not worked | up to 4 months | 21(3) | 97-98 |
| Application to the employer | within 10 working days of service of the final decision | 21(6) | 106-107 |
| Overtime | work above 45 hours a week; +50%, or 1 hour 30 minutes of free time for each hour | 41(1), (2), (4) | 125-126, 130-131, 137-139 |
| Extra hours under a contract shorter than 45 | hours between the contract and 45; +25%, or 1 hour 15 minutes of free time for each hour | 41(3), (4) | 132-136, 137-139 |
| Annual overtime limit | 270 hours | 41(8) | 145 |
| Underground mining | no overtime outside Arts. 42-43 from 2014-09-11; in Arts. 42-43 cases, hours above 36 (from 2015-01-01) or 37.5 (from 2015-04-23) a week paid at least +100% | 41(9), (10) | 146-151 |
| Annual leave | 1 to 5 years (5 included) at least 14 days; more than 5 and under 15 years at least 20; 15 years or more at least 26; underground +4; age 18 or under, or 50 or over, at least 20 | 53(4), (5) | 182-189 |
| Children and young workers | under 15 prohibited except as stated; 7 hours a day and 35 a week (art, culture, advertising 5 and 30); 8 and 40 from age 15; pre-school and schoolchildren in the education period 2 and 10 | 71(1), (4), (5) | 194-202, 213-219 |

## Findings

What the text turns out to say, as the encoding and its tests rely on it.
Each is checked against the deposit lines named.

1. **Article 71 turns on the compulsory primary-education age, not on finishing school.**
   Article 71(1) and (4) say "zorunlu ilköğretim çağını tamamlamış" (lines 196-197, 213-214); the historical deposit shows that Law 6645 Art. 38 replaced "ilk öğretimini tamamlamış" (finished primary education) with those words in the third paragraph (`tr-4857-historical-tr.txt` lines 61-64).
   The age at which the compulsory age ends is fixed by another law that is not deposited, so the encoding asks it as a fact.
   Asserted in `tr-4857-tests-review.l4`.
2. **Article 41 uses three different phrases for hours:** "fazla çalışma" (work above 45 hours, +50%; lines 125-126, 130-131), "fazla sürelerle çalışma" (between a shorter contract and 45, +25%; lines 132-136) and "fazla saatlerle çalışmak" (the hours for which consent is required; line 144).
   Which of them the ban of 41(6) reaches is Fork F4.
   `tr-4857-tests.l4` asserts the ban only at 50 hours on a 45-hour contract, where both readings agree; `tr-4857-tests-review.l4` asserts a 40-hour contract at 44, 45, 46 and 50 hours on both readings (and at 47 on the other reading, with and without consent), and a 45-hour contract at 46.
3. **The underground-mining rules came in three steps.**
   The seniority waiver (Art. 2), the ban on overtime outside Arts. 42-43 (Art. 4, the ninth paragraph) and the 4 extra leave days (Art. 5) took effect on publication, 2014-09-11 (Law 6552 Art. 145(g); `tr-4857-historical-tr.txt` lines 3, 48-49); the +100% premium above 36 hours (Art. 4, the tenth paragraph) took effect on 2015-01-01 (Art. 145(a), lines 30-33); and the threshold became 37.5 hours on the publication of Law 6645, 2015-04-23 (its Art. 34, lines 56-58, which falls under Art. 88(e), lines 103-104, and the date at line 53).
   `tr-4857-tests.l4` asserts the seniority waiver and the leave days on 2014-09-10 and 2014-09-11, the premium on 2015-01-01, and the threshold on 2015-04-22 and 2015-04-23; it asserts the overtime ban on 2014-09-11 and 2014-12-31 but not on 2014-09-10, so the day before the ban is not tested.
4. **Mediation turns on the filing date.**
   Law 7036 Art. 11 changed Art. 20 and took effect on 2018-01-01 (Art. 38(1)(a), lines 144-146); its Temporary Art. 1(2) says that the provisions making mediation a condition of the suit do not apply to suits pending, on the date those provisions came into force, before the first-instance and regional courts and the Court of Cassation (lines 132-135).
   Asserted in `tr-4857-tests.l4`.
5. **Article 53 has two edges that the contributor registered:** the age-18 cliff (Fork F1) and the way the underground +4 days combine with the 20-day floor (Fork F2).
6. **Article 17(6)'s extra payment** for not giving notice is the paragraph-4 payment, owed in addition to the three-times figure (lines 32-33); the encoding carries it as a flag, not as an amount.

## Fork Register

### Fork F1 — Article 53(5) age 18 → 19 downward cliff
- **Text:** *"Ancak onsekiz ve daha küçük yaştaki işçilerle elli ve daha yukarı yaştaki işçilere verilecek yıllık ücretli izin süresi yirmi günden az olamaz."* (Art. 53(5), `src:188-189`).
- **Issue:** An employee with 1–5 years of tenure gets 20 days at age 18 (`<= 18`), then drops to 14 days upon turning 19 (`-6` days), before rising back to 20 days at year 6 or age 50.
- **Encoding:** Follows the literal statutory text (`age <= 18 OR age >= 50`), tested explicitly in `tr-4857-tests.l4`.

### Fork F2 — Combining Article 53(4) underground +4 days with Article 53(5) 20-day age floor
- **Text:** Art. 53(4) adds 4 days for underground workers (`src:186-187`); Art. 53(5) sets a minimum floor of 20 days for workers aged `<= 18` or `>= 50` (`src:188-189`).
- **Reading A (`floor applied after underground addition`):** Compute `base + 4` first, then apply `max(..., 20)`. For a 50-year-old underground worker with 2 years tenure: `max(14 + 4, 20) = 20` days.
- **Reading B (`underground addition applied after age floor`):** Apply the age floor first (`max(14, 20) = 20`), then add 4 underground days (`20 + 4 = 24` days), preserving the protective incentive of the 2014 underground amendment.
- **Discriminating test:** `tr-4857-tests.l4` asserts both `20` (Reading A) and `24` (Reading B) on the identical 50-year-old underground worker fixture.

### Fork F3 — Contractual notice period modifications (Article 17(3))
- **Text:** *"Bu süreler asgari olup sözleşmeler ile artırılabilir."* (`src:23`).
- **Reading taken:** Contractual extensions above the statutory minimum apply; contractual reductions below the statutory floor are overridden by the statutory floor. Whether an asymmetric extension solely binding the employee is valid under Turkish Court of Cassation (*Yargıtay*) case law is left open for human review.

### Fork F4 — Article 41(6): which hours the ban on health-limited and night work reaches (added on review, 2026-12-22)
- **Text:** Art. 41(6): *"63 üncü maddenin son fıkrasında yazılı sağlık nedenlerine dayanan kısa veya sınırlı süreli işlerde ve 69 uncu maddede belirtilen gece çalışmasında fazla çalışma yapılamaz."* (`src:142-143`).
  Art. 41(1): *"Fazla çalışma, Kanunda yazılı koşullar çerçevesinde, haftalık kırkbeş saati aşan çalışmalardır."* (`src:125-126`).
  Art. 41(3) gives the hours between a contract shorter than 45 and 45 another name: *"… ortalama haftalık çalışma süresini aşan ve kırkbeş saate kadar yapılan çalışmalar fazla sürelerle çalışmalardır."* (`src:132-134`).
- **Reading taken (the default; the contributor's):** the ban reaches every hour above the contracted hours.
  What licenses it: Art. 41(3) itself prices the hours above a short contract as *"her bir saat fazla çalışma için"*, each hour of "fazla çalışma" (`src:135-136`), so the text uses the words "fazla çalışma" for an hour above the contract too, and Art. 41(6) does not say that "fazla sürelerle çalışma" is left out.
- **Other reading (Commons' review, made with the help of Claude; nobody has reviewed it as a whole):** the ban reaches only hours above 45 a week.
  What licenses it: Art. 41(1) defines "fazla çalışma" as work above 45 hours, Art. 41(3) gives the hours between a shorter contract and 45 a different name, and Art. 41(6) names only "fazla çalışma".
- **Not in the deposit:** the last paragraph of Art. 41 says that the way "fazla çalışma" and "fazla sürelerle çalışma" are applied is shown in a regulation (`src:153-154`).
  That regulation is not deposited and has not been read; it may settle the question either way.
- **The same words in Article 41(9), read the other way by the encoding:** Art. 41(9) says *"… yer altında maden işlerinde çalışan işçilere fazla çalışma yaptırılamaz"* (`src:146-147`), in the words of Art. 41(6).
  The encoding bars a miner only above the weekly limit: a miner on a 30-hour contract who worked 34 hours is not barred and gets `overtime computation` OF 4 (4 hours of "fazla sürelerle çalışma"), as the contributor's tests assert (`tr-4857-tests.l4`: the 2014-09-11 miner at 40 and 44 hours, the 2025 miner at 30 and 34, and the comment "Extra hours ... remain preserved for underground miners").
  A night worker on a 30-hour contract who worked 34 hours is barred by the default reading of 41(6).
  So the contributor reads "fazla çalışma" as work above a threshold in 41(9) and as work above the contract in 41(6); that is evidence for the narrow reading of 41(6) inside the contributor's own work.
  The default of F4 stays, because it is the contributor's choice and nothing in the deposit settles it, but the two choices do not agree.
- **The threshold of the Article 41(9) ban:** the encoding starts the ban above the weekly limit, which is 45 from 2014-09-11 until 2014-12-31, 36 from 2015-01-01 and 37.5 from 2015-04-23.
  The 36 and 37.5 are the figures of Art. 41(10), which fixes the premium for Arts. 42-43 cases: *"haftalık otuz yedi buçuk saati aşan her bir saat fazla çalışma için"* (`src:149-150`), so for miners the text itself calls the hours above 37.5 "fazla çalışma", and that licenses starting the ban there.
  The other reading follows Art. 41(1), which defines "fazla çalışma" as work above 45 hours, so the ban would start above 45 for miners as for everyone; and a third reading, that of F4's default, would bar every hour above the contract.
  A miner on a 30-hour contract who worked 38 hours after 2015-04-23 is barred by the encoding; at 37 hours the same miner is not.
  `tr-4857-tests-review.l4` pins those two cases; the label of the ban does not say which threshold applied (see "Limits").
- **Where the readings differ:** whenever the contract is shorter than 45 and more hours are worked than the contract: the hours between the contract and 45 are barred on one reading and not on the other, whether the week stays within 45 or goes above it.
  On a 40-hour contract, 44 hours: the default bars 4 hours and the other reading none; 46 hours: the default bars all 6, the other reading bars 1 and leaves 5 at +25%.
  On a contract of 45 hours or more both readings bar the same hours, and the answer is the plain `overtime prohibited for health-limited or night work (Article 41(6))`.
- **What the encoding does:** `How is my overtime calculated` keeps the default and, wherever the readings differ, answers `overtime prohibited for health-limited or night work, on the reading that it bars every hour above the contract (Article 41(6))`, which carries the hours the other reading would not bar (the 5 at 46 hours) and the wording of the other reading.
  `How is my overtime calculated if Article 41(6) is read a stated way` takes the reading as an input (`Overtime ban reading`).
  On the other reading it answers `overtime computation` while the week stays within 45, and above 45 `overtime partly prohibited for health-limited or night work, on the reading that it bars only hours above 45 a week (Article 41(6))`, which carries the hours barred (1 at 46), the hours not barred (5), the free time of those 5 hours (5 x 75 = 375 minutes, Art. 41(4)), the annual-cap flag (Art. 41(8)) and the wording of the default reading, as `overtime computation` does for the hours it computes.
  Without consent (Art. 41(7), see F5) the answer is `overtime partly prohibited ..., employee consent required (Article 41(7))`, with the hours barred, the hours not barred, the free time of the hours not barred, the annual-cap flag, the flag `consent missing` TRUE, a sentence that applies the reading on pay (F5) to the hours not barred and says nothing about pay for the barred hours, and the wording of the default reading; at exactly 45 hours, where no hour is barred, the answer without consent is `employee consent required for Article 41 overtime` OF 5, 0, 375, TRUE, TRUE and the sentence.
  Where the readings agree (a contract of 45 or more) the plain label stays, and so does the contributor's 45-hour test.
  `tr-4857-tests-review.l4` tests both readings at 44, 45, 46 and 50 hours on a 40-hour contract, the other reading also at 47 hours and with and without consent, and both readings at 46 hours on a 45-hour contract.
- **Decided by Claude 2026-12-22, pending Meng's review:** the shape (a second question that takes the reading, so that no existing question changes its inputs, and an answer that names its reading).
  The reading itself is not decided.

### Fork F5 — Article 41(7): pay for overtime worked without the employee's consent (added on review, 2026-12-22)
- **Text:** Art. 41(7): *"Fazla saatlerle çalışmak için işçinin onayının alınması gerekir."* (`src:144`).
  Art. 41(2) prices each hour: *"Her bir saat fazla çalışma için verilecek ücret normal çalışma ücretinin saat başına düşen miktarının yüzde elli yükseltilmesi suretiyle ödenir."* (`src:130-131`).
- **What the deposited text does not decide:** whether pay for those hours is owed, or lost, when they were worked without consent.
  No deposited paragraph says that pay is lost without consent, and none says that it is owed.
- **Reading taken (the default; the contributor's):** overtime actually worked is still payable although the employee's consent was not obtained.
  The deposited paragraph requires consent and does not make pay depend on it.
  The contributor advised this in their comment on pull request #119, 2026-12-22, citing Article 102(c) of the Law (not deposited) and a decision of the General Assembly of Civil Chambers of the Court of Cassation (30.10.2013, K. 2013/1502, no E. number given); decisions not read by us.
  Two searches of public sources did not find the decision.
  Their reply on pull request #172 gives the E. number, E. 2013/208, and the official text (https://mevzuat.adalet.gov.tr/ictihat/77594600), which we have not read.
  Article 102(c), read through a summarising tool on the official page, names not paying the Art. 41 overtime wage and not obtaining the worker's consent as alternative conducts, each fined per affected worker, and does not say whether the fines stack.
- **Other reading:** pay is lost, or not owed, for hours worked without consent.
  No deposited paragraph supports it and no source for it is known; it is recorded because the text says only that consent must be obtained and is silent on pay.
- **What the encoding did before this change:** the answer carried the hours and the flag `consent missing` and said nothing about pay.
- **What the encoding does now:** both answers for overtime worked without consent, `employee consent required for Article 41 overtime` and `overtime partly prohibited ..., employee consent required (Article 41(7))`, carry the hours, their free time (75 minutes for each hour up to 45, 90 for each above), the annual-cap flag as in `overtime computation`, the flag `consent missing` and a sentence in the field `reading on pay` that says that the contributor's reading was applied and that the other was not.
  In the answer that lists hours barred by Art. 41(6), on its other reading, the sentence speaks of the hours not barred only and says that nothing is said about pay for the barred hours, because the contributor's advice concerned consent and not the ban of Art. 41(6).
  The answer for a 45-hour contract, 50 hours worked and no consent is `employee consent required for Article 41 overtime` OF 0, 5, 450, TRUE, TRUE and the sentence; with consent it is `overtime computation` OF 0, 5, 450, TRUE.
  No money amount is computed.
  Where the ban of Art. 41(6), on its other reading, bars only some of the hours (a 40-hour contract, more than 45 hours), the hours it does not bar need consent too, and the answer for that case without consent carries the same figures for those hours.
  The default reading bars every hour above the contract, so there is no hour left for consent to apply to.
- **Not changed:** the ban of Art. 41(9), and the ban of Art. 41(6) on a contract of 45 hours or more, still answer with a label and no hours (see "Limits").
- **Decided by Claude 2026-12-22, pending Meng's review:** to take the contributor's reading as the default, on the advice and the decision (not read by us) named above, and to keep the other reading in this register.
  Decided by Claude 2026-12-22, pending Meng's review: the annual-cap flag is carried in the answers without consent, so that they differ from the answers with consent only in the flag `consent missing` and the sentence.
  Decided by Claude 2026-12-22, pending Meng's review: for the other reading of Art. 41(6), the answer without consent stays a separate answer, `overtime partly prohibited ..., employee consent required (Article 41(7))`, from the answer with consent, as it was before the contributor's advice.
  Decided by Claude 2026-12-22, pending Meng's review: in the answer that lists barred hours, the sentence on pay is limited to the hours not barred, and says that nothing is said about pay for the barred hours.

### Fork F6 — Article 17(2): a worker with exactly 18 months of service (added on review, 2026-12-22)
- **Text:** Art. 17(2)(b): *"İşi altı aydan birbuçuk yıla kadar sürmüş olan işçi için … dört hafta sonra"*; (c): *"İşi birbuçuk yıldan üç yıla kadar sürmüş olan işçi için … altı hafta sonra"* (`src:16-19`).
- **Reading taken (the default; the contributor's):** exactly 18 months is in bracket (b), 4 weeks.
  What licenses it: (b) runs "up to" (*kadar*) one and a half years, which can be read as including it.
- **Other reading:** exactly 18 months is in bracket (c), 6 weeks.
  What licenses it: (c) begins "from" (*-dan*) one and a half years, which can be read as including it.
  The two ends that are plainly exclusive are in (a), *"altı aydan az"* (less than six months), and (d), *"üç yıldan fazla"* (more than three years); the text does not say the same of the end shared by (b) and (c).
- **What the encoding does:** at exactly 18 months it applies (b) and answers `statutory notice weeks, on the reading that exactly 18 months is in bracket (b)` with the weeks (4, or the contract's own figure if higher), the figure on the other reading (6) and a sentence that names the other reading.
  The two readings give the same figure when the contract's own notice is 6 weeks or more, and then the answer is the plain `statutory notice weeks`.
  The reading is not selectable; the `@desc` of the months input states the choice.
  One contributor test is edited, with only its expected answer changed: the 18-month test in `tr-4857-tests.l4` (`indefinite-term`, 18 months, no contractual notice), which expected `statutory notice weeks` 4 and now expects the constructor above with 4, 6 and the sentence.
  `tr-4857-tests-review.l4` tests 17.9 months (4 weeks) and 18.1 months (6 weeks), where both readings agree, and 18 months with a contractual notice of 5, 6 and 10 weeks.
- **Why it matters:** 4 weeks is the shorter figure.
  The fork was already named in "Before trusting this encoding" and is now in the register.

### Fork F7 — how part-months and part-years of service are counted (added on review, 2026-12-22)
- **Text:** Art. 17(2)(a) *"İşi altı aydan az sürmüş"* (less than six months) and (d) *"İşi üç yıldan fazla sürmüş"* (more than three years) (`src:14-21`); Art. 18(1) *"en az altı aylık kıdemi"* (at least six months) (`src:41-42`); Art. 53(4)(a)-(c) *"Bir yıldan beş yıla kadar (beş yıl dahil)"*, *"Beş yıldan fazla onbeş yıldan az"*, *"Onbeş yıl (dahil) ve daha fazla"* (`src:183-185`).
  The deposit says nothing about how a part-month or a part-year of service is counted.
- **Reading taken for annual leave (the default; the contributor's):** only completed years of service count, on the date the right to the leave is earned, so a worker with 5 years and 6 months has 5 completed years and 14 days, and does not step up to 20 days during the sixth year.
  The contributor advised this in their comment on pull request #119, 2026-12-22, citing Article 54 of the Law and Article 9 of the Annual Paid Leave Regulation (*Yıllık Ücretli İzin Yönetmeliği*); neither is deposited.
  The deposited tiers, with "beş yıl dahil" (five years included) in the 14-day tier, are consistent with this reading and do not require it.
  What we have read: Article 9 of the regulation on a secondary copy, through a summarising tool, which gives the length of leave by the service period on the date the worker earns the right (*"iznini hak ettiği tarihteki hizmet süresi"*), and Article 54 of the Law through a summarising tool on the official page; we have read neither in the official text, and question 4 under "Before trusting this encoding" asks which paragraph settles the point.
  Their reply on pull request #172 answers question 4: Article 9, first paragraph, of the regulation, read with Article 54(3) and (4) of the Law; we have not read these in the official text.
- **Other reading:** a part-year always counts, so that more than 5 and under 6 years is "more than five years" (20 days), and a part-month always counts, so that 36 months and 10 days is "more than three years" (8 weeks).
  What licenses it: the words "fazla" (more than) and "az" (less than) in the text above.
- **What the encoding does:**
  The leave question takes the tier from the whole years entered (`FLOOR`): 5.5 and 5.99 years give 14 days, 6 gives 20, 14.99 gives 20 and 15 gives 26; a worker with 0.9 years is not yet eligible and one with 1 year is.
  Where counting the part-year would give another number of days, the answer is `minimum annual paid leave days, on the reading that only completed years of service count (Article 53(4))` with the days, the days if a part-year counted, and a sentence that names both readings.
  The two counts differ only for more than 5 and under 6 years, and then only where the age floor of 20 days (age 18 or under, 50 or over) or the underground addition does not hide the difference: at 5.5 years, age 30, the answer is 14 against 20; underground, 18 against 24; at age 50, 20 on either count, so the plain answer stays, and so it does underground at age 50 when the underground addition is applied after the age floor (Fork F2: 24 on either count).
  The answer names the reading only when the part-year is entered: 5.5 gives the answer above, and 5, entered by a worker with 5 years and 6 months, gives the plain 14, because the answer cannot tell that 5 from the exact 5, for which both counts give 14.
  The description of `tenure years` says that only completed years count, that 5.5 gives 14 days, and that the answer names the reading when the part-year is entered (5.5, not 5) and would change the days.
  The notice question's months input and the job-security question's months input are not changed: they compare the number entered exactly with the thresholds, so 36 months and 10 days entered as 36 gives 6 weeks, entered as 36.33 gives 8 ("üç yıldan fazla"); the `@desc` of each says so.
  The contributor's advice is about leave only, and Article 54 and the regulation concern leave.
- **Before this change:** the contributor's description of `tenure years` said *completed* years of service including probation.
  Our own review of 2026-12-22 had added to it the sentence "to count a part-year, enter it as a decimal, so 5.5 gives 20", with a test pinning 5.5 as 20 days, and the answer did not name a reading.
- **Not done:** the inputs are not changed to whole numbers or rounded, because the deposit does not say how to round the months.
- **Considered and not done: a note in the notice answer at exactly 36 months, and in the leave answer at exactly 5 years.** The `@desc` of the input says how a fraction is entered and what each way gives.
  A note in the answer would fire for every worker who enters exactly 36, including a worker with exactly three years, for whom 6 weeks is right on the words of Art. 17(2)(c) ("üç yıla kadar"), because the answer cannot tell an exact 36 from a truncated 36.33.
  It would also need a new constructor in the notice answer and edits to the contributor's tests at exactly 36 months.
  The same holds for leave at exactly 5 years: a note would fire for a worker with exactly 5 years, for whom 14 days is right on either count, because the answer cannot tell an exact 5 from the 5 entered by a worker with 5 years and 6 months.
- **Decided by Claude 2026-12-22, pending Meng's review:** to take the contributor's reading for leave, on the advice named above, whose texts we have not read in the official form; to keep the other reading in this register; and to carry the other reading's figure in the answer and not to make it selectable by an input, because an input would change the exported question's signature.
  `tr-4857-tests-review.l4` pins the behaviour at 5.5, 5.99, 1.5, 14.5, 14.99 and 15.5 years, with the age floor and the underground addition, and the notice and job-security behaviour at 5.9, 36.33 and 5.9 months.

### Fork F8 — Article 17(6): does the 3x indemnity reach an employer representative excluded by Article 18(5)? (added on review, 2026-12-22)
- **Text:** Art. 17(6): the indemnity of three times the notice pay is owed to *"18 inci maddenin birinci fıkrası uyarınca bu Kanunun 18, 19, 20 ve 21 inci maddelerinin uygulanma alanı dışında kalan işçilerin"* (workers who fall outside Articles 18 to 21 by the first paragraph of Article 18) when the right to dismiss is abused (`src:29-32`).
  Art. 18(5): *"İşletmenin bütününü sevk ve idare eden işveren vekili ve yardımcıları ile işyerinin bütününü sevk ve idare eden ve işçiyi işe alma ve işten çıkarma yetkisi bulunan işveren vekilleri hakkında bu madde, 19 ve 21 inci maddeler ile 25 inci maddenin son fıkrası uygulanmaz."* (`src:63-66`).
- **Reading taken (the default; the contributor's):** an employer representative whom Art. 18(5) excludes is "not covered by job security", so the employer-seat question gives the 3x figure for them.
  What licenses it: Art. 18(5) says that Articles 18, 19 and 21 do not apply to them, so they are outside Articles 18 to 21 in fact.
- **Other reading:** Art. 17(6) is limited to those outside Articles 18 to 21 *by the first paragraph* of Art. 18 (fewer than 30 workers, or under six months of service), and a representative is outside them by the fifth paragraph, so no Art. 17(6) indemnity is due for them.
  What licenses it: the words *"birinci fıkrası uyarınca"* (by the first paragraph).
- **What the encoding does:** the employer-seat question takes "covered by job security" as an input, so it has no way to tell a representative from any other worker who is not covered; its `@desc` now states the default and the other reading.
  **The answer does not say which reading it applied, and there is no input yet that would let it.** Of the forks F4 to F10, only this one has an answer that does not name its reading (the notice and job-security answers of F7 depend on how a number is entered; see there).
  The question lacks the fact the answer would need: whether the worker is an employer representative whom Art. 18(5) excludes.
  An input for that fact would change the exported question's signature and five of the contributor's calls (and one of ours); it was not added, and whether to add it is an open question (see "Open questions").
  `tr-4857-tests-review.l4` pins the default with the Article 18 answer for the excluded representative and the employer-seat figure.
- **The contributor's advice:** in their comment on pull request #119, 2026-12-22, they advised that the default is supported by a decision of the 9th Civil Chamber of the Court of Cassation (E. 2017/4155, K. 2017/6723) on the bad-faith indemnity for employer representatives outside job security; decision not read by us.
  A search of public sources did not find it.
  Their reply on pull request #172 gives the official text (https://mevzuat.adalet.gov.tr/ictihat/326584600), which we have not read.
  Nothing in the encoding changed for this: the default was already this reading, and the answer still does not name its reading.
- **Not known:** which reading Turkish courts take; neither the deposit nor this review says, and we have not read the decision the contributor cites.

### Fork F9 — Article 71(5): is a pre-school child capped at 2 hours and 10 hours all year, or only in the education period? (added on review, 2026-12-22)
- **Text:** Art. 71(5), first sentence: *"Okul öncesi çocuklar ile okula devam eden çocukların eğitim dönemindeki çalışma süreleri, eğitim saatleri dışında olmak üzere, en fazla günde iki saat ve haftada on saat olabilir."*
  Second sentence: *"Okulun kapalı olduğu dönemlerde çalışma süreleri yukarıda dördüncü fıkrada öngörülen süreleri aşamaz."* (`src:218-221`).
  Both sentences are in the fifth paragraph: Law 6645 Art. 38 says that in the fifth paragraph "Okula devam eden" becomes "Okul öncesi çocuklar ile okula devam eden" and "birinci" becomes "dördüncü" (`tr-4857-historical-tr.txt` lines 64-66), and in the consolidated text "dördüncü" occurs in that place only at line 220.
- **Reading taken (the default; the contributor's):** a pre-school child is capped at 2 and 10 all year, including the school holidays.
  What licenses it: "Okul öncesi çocuklar" (pre-school children) stands outside the phrase "okula devam eden çocukların eğitim dönemindeki" (of school-attending children in the education period), joined to it by *ile* (and), so "eğitim dönemindeki" can be read as qualifying only the schoolchildren.
  This is a reading of the grammar made by Commons' review with the help of Claude; no Turkish speaker has checked it.
- **Other reading:** "eğitim dönemindeki" (in the education period) qualifies both groups, so the 2 and 10 cap applies to a pre-school child only in the education period, and in the periods when the school is closed the second sentence applies and the hours may not exceed the fourth paragraph's figures (for a child under 14 doing art, culture or advertising work, 5 and 30).
  What licenses it: the sentence has one "eğitim dönemindeki", and the next sentence of the same paragraph gives the school holidays a rule of their own.
  The amendment bears on this too: before Law 6645 the sentence began "Okula devam eden çocukların eğitim dönemindeki" (the consolidated words with the inserted ones taken out), and the law put "Okul öncesi çocuklar ile" in front of them; the deposit does not say whether the legislator meant the qualifier "eğitim dönemindeki" to reach the group that was added.
- **What the encoding does:** 2 and 10 all year for a pre-school child.
  The readings differ only for a child under 14 who is pre-school, in art, culture or advertising work with a written contract and permit, when the school is closed; there the answer is `permitted with limits, on the reading that a pre-school child is capped all year (Article 71(5))` OF 2, 10, the figures of the other reading (5, 30) and a sentence that names it.
  In the education period, and for a schoolchild in the holidays (5 and 30 on either reading), the answer is the plain `permitted with limits`.
  The `@desc` of the pre-school input states the default and the other reading.
  One contributor test is edited, with only its expected answer changed: the 4-year-old pre-school child in art with a permit and school closed, in the Art. 71 section of `tr-4857-tests.l4`, which expected `permitted with limits` 2 10.
  `tr-4857-tests-review.l4` pins the default in term and in the holidays, and the 5 and 30 figure for a schoolchild in the holidays.
- **Not known:** how the deposited text's "okul öncesi" is applied in practice, and whether a pre-school child is within Art. 71(1) at all.
  The deposit and this review do not say.

### Fork F10 — Article 71(1): a 14-year-old who is not past the compulsory primary-education age, in art, culture or advertising work (added on review, 2026-12-22)
- **Text:** Art. 71(1): *"On dört yaşını doldurmuş ve zorunlu ilköğretim çağını tamamlamış olan çocuklar; … hafif işlerde çalıştırılabilirler. On dört yaşını doldurmamış çocuklar ise … sanat, kültür ve reklam faaliyetlerinde yazılı sözleşme yapmak ve her bir faaliyet için ayrı izin almak şartıyla çalıştırılabilirler."* (`src:196-202`).
- **Reading taken (the default; the contributor's):** the art, culture and advertising exception is for children who have *not* completed 14; a 14-year-old who is not past the compulsory primary-education age is in neither limb, so Art. 71 prohibits the work.
  What licenses it: the words *"On dört yaşını doldurmamış çocuklar ise"* (children who have not completed 14).
- **Other reading:** the exception also reaches a 14-year-old who is not past that age, because otherwise a 13-year-old may do this work and a 14-year-old in the same position may not.
  The words of the text do not license it; it rests on that purpose, and on the fact that the first limb states the age condition for light work, not for the exception.
  This is Commons' review's argument, made with the help of Claude; nobody has reviewed it as a whole.
- **What the encoding does:** answers `prohibited under Article 71`.
  For a 14-year-old who is not past the age, in art, culture or advertising work with a written contract and permit, the message states the literal reading and then says that another reading exists, that the exception would then apply as for a child under 14, that the words of Art. 71(1) do not license it ("On dört yaşını doldurmamış çocuklar ise" names children who have not completed 14), and that it rests on the purpose that a 13-year-old may do this work and a 14-year-old in the same position may not.
  A 14-year-old who is past the age and does art, culture or advertising work that is not light work, with a written contract and permit, is refused with the plain message.
  The other reading of this fork is defined for a child who is not past the age, so it does not change that answer; the same purpose argument would reach this child too (a 13-year-old may do the work), but that is a wider reading than the one recorded here, and the answer does not name it.
  In the other refusals at 14 without a permit or outside art, culture and advertising work, the other reading recorded here refuses too, so the message is the plain one ("art/culture/advertising special permit applies only under age 14 under Art. 71(1))").
  The `@desc` of the activity input states the default and the other reading.
  One contributor test is edited, with only its expected message changed: the 14-year-old who is not past the age, in art with a permit, in the Art. 71 section of `tr-4857-tests.l4`.
  `tr-4857-tests-review.l4` pins the 13-year-old and the 14-year-old.

## Checks

Measured on 2026-12-22 on the final tree, with `check.sh` as deposited in this folder (it does not read `L4_TARGET`; it was run with `L4_MAIN` set, so no download was made).
Three builds of `l4` ran the modules: the unstable prerelease of 2026-12-18 (`l4 --version` prints `dev`), an unmerged build of the next unstable (also `dev`), and the main release `1.7.119 (main, 48f25ea, 2026-12-20)`, which `check.sh` uses as the comparison.

- Unstable prerelease against main 1.7.119: **6 modules; 0 errors; 149 assertions satisfied (73 in `tr-4857-tests-review.l4`, 76 in `tr-4857-tests.l4`), 0 failed, 0 refused; every module has the same four counts on main; exit 0.**
- The unmerged next-unstable build against main 1.7.119: the same counts, exit 0.
- The files read the same on the three builds: the `l4 run` output of all six modules is identical byte for byte (`cmp`).
- `srcrefs.py check --strict ../../registers/source-bundle/tr-4857-tr.txt *.l4`, and the same with `--refs`: 173 `src:` lines, 21 runs, 9 locators, 0 problems (it was 105 lines and 9 runs before this review; the new lines are quotations above the new tests, lines 220-221 in the rule for Art. 71 and lines 60-62 in the rule for Art. 18).
- `expected_failed` in `check.sh` is empty: no assertion is meant to fail.
- Not checked: `#TRACE` output (the encoding has none); any build other than these three; the encoding on Legalese Cloud or in the web form; and the answers themselves against Turkish law, which nobody has reviewed as a whole.

## Changes made on review (2026-12-22)

The changes are commits on top of the contributor's commit (`f6df42b95`); `git log` on this folder lists them, and each commit message says what it changes.
"Old" is the contributor's answer and "new" is the answer now, of the seat questions.

1. *Article 71 asks whether the 14-year-old is past the compulsory primary-education age, not whether school was finished.*
   The input `completed compulsory primary education` is now `past compulsory primary education age`, with a new `@desc` and a new refusal message.
   The same inputs give the same answers; what changed is what the question asks.
   Old: a 14-year-old who was past the compulsory age but had not finished primary school had to be entered as FALSE and was answered `prohibited under Article 71`.
   New: that child is entered TRUE and, for light work and out of formal education, gets `permitted with limits` OF 7, 35; the refusal message now says "being past the compulsory primary-education age".
   Contributor's tests edited: the message in two assertions and one comment; their expected answers (a refusal) are unchanged.
2. *Article 41(6) bans "fazla çalışma", which Article 41(1) puts above 45 hours: both readings are recorded, and an answer says which one it applies wherever they differ* (Fork F4).
   Old: a night worker on a 40-hour contract who worked 44 hours, with consent, got `overtime prohibited for health-limited or night work (Article 41(6))`.
   New: the same question answers `overtime prohibited for health-limited or night work, on the reading that it bars every hour above the contract (Article 41(6))` OF 4 and a sentence that names the other reading; the new question `How is my overtime calculated if Article 41(6) is read a stated way`, given the other reading, answers `overtime computation` OF 4, 0, 300, TRUE.
   Above 45 hours the readings still differ on a contract shorter than 45: on a 40-hour contract at 46 hours the default bars 6 hours, and the other reading bars 1 and leaves 5 at +25%.
   Old: night worker, 40-hour contract, 46 hours, consent: `overtime prohibited for health-limited or night work (Article 41(6))`.
   New: the default answers the reading-naming constructor OF 5 and the wording of the other reading; the other reading answers `overtime partly prohibited ... on the reading that it bars only hours above 45 a week (Article 41(6))` OF 1, 5, 375, TRUE and the wording of the default reading (hours barred, hours not barred, free time of the hours not barred, annual-cap flag); without consent it answers `overtime partly prohibited ..., employee consent required (Article 41(7))` OF 1, 5, 375, TRUE, TRUE, a sentence on pay and the wording (changed again on the contributor's advice: Fork F5).
   On a contract of 45 hours or more both readings give the plain label, as before (the contributor's 45/50 test is unchanged).
   The other reading must still report a missing consent for the hours it does not bar (Art. 41(7)).
   Without consent the answer of the other reading carries the same figures as with consent, the consent flag and a sentence on pay (changed again on the contributor's advice: Fork F5); with consent it carries the free time and the cap flag of the hours that are not barred, as the 45-hour answer does.
   46, 47 and 50 hours are tested with and without consent, 45 hours without consent, and the cap flag at annual totals of 270, 271 and 300.
   No contributor test edited.
3. *Article 41(7) overtime worked without consent returns the hours and a flag that consent is missing.*
   Old: a 45-hour contract, 50 hours worked, no consent: `employee consent required for Article 41 overtime`, with nothing else.
   New: the same constructor OF 0, 5, TRUE (extra hours 0, overtime hours 5, consent missing).
   Contributor's test edited: the one assertion that expected the bare constructor.
   Changed again on the contributor's advice (Fork F5, and entry 3 of "Pointed out by the contributor"): the constructor now carries the free time, the annual-cap flag and a sentence on pay, so that the same call gives OF 0, 5, 450, TRUE, TRUE and the sentence, and the same assertion was edited a second time, in its expected value only.
4. *Article 41(9): record that the encoding reads the words of 41(6) the other way for miners, and the weekly limit it uses* (Fork F4).
   The contributor's tests let a miner work the hours between the contract and the weekly limit (30-hour contract, 34 hours worked), which is the narrow reading of "fazla çalışma", while F4's default for night workers bars every hour above the contract.
   Fork F4 records this and the threshold of the 41(9) ban (45, 36 or 37.5 hours), with the words of both readings; the `works underground in mining` `@desc` says it; two tests pin the threshold (30-hour contract, 37 and 38 hours, 2025).
   No answer changed.
5. *Fork F6: an answer at exactly 18 months that names the reading.*
   A user who reads only the answer could not tell that 18 months fits two brackets.
   Old: `indefinite-term`, 18 months, no contractual notice: `statutory notice weeks` 4.
   New: `statutory notice weeks, on the reading that exactly 18 months is in bracket (b)` OF 4, 6 and a sentence naming the other reading; with a contractual notice of 6 weeks or more the plain `statutory notice weeks` stays, because both readings give the same figure.
   Contributor's test edited: the 18-month assertion in `tr-4857-tests.l4`, expected answer only.
6. *Fork F9: an answer for a pre-school child in the school holidays that names the reading.*
   Old: a 4-year-old pre-school child in art with a written contract and permit, school closed: `permitted with limits` 2 10, with nothing to show that the figure depends on a reading.
   New: `permitted with limits, on the reading that a pre-school child is capped all year (Article 71(5))` OF 2, 10, 5, 30 and a sentence naming the other reading; in term, and for a schoolchild, the plain `permitted with limits` stays.
   Contributor's test edited: the pre-school assertion in the Art. 71 section of `tr-4857-tests.l4`, expected answer only; one of ours has the same new expectation.
7. *Fork F10: the refusal of a 14-year-old in art work says that another reading exists, and that the words do not license it.*
   Old: age 14, not past the compulsory primary-education age, art with a written contract and permit: `prohibited under Article 71` with the message that states the literal rule only.
   New: the same constructor, and the message adds "other reading: ..." with the limits of the exception as for a child under 14, in this case only, and says that the words of Art. 71(1) do not license that reading and that it rests on purpose; the other refusals at 14 keep the plain message, because the other reading, as recorded in F10, refuses them too.
   Contributor's test edited: the one assertion for this case in `tr-4857-tests.l4`, expected message only.
8. *Register Article 17(2) at exactly 18 months* (F6), *how part-months and part-years of service are entered* (F7), *Article 17(6) and employer representatives excluded by Article 18(5)* (F8), *Article 71(5) and pre-school children in the school holidays* (F9), *and Article 71(1) and 14-year-olds in art, culture or advertising work* (F10) *as forks.*
   The `@desc` of each affected input states the default and the other reading, and new tests pin the default.
   The answers of F6, F9 and F10 now name the reading where the readings differ (items 5 to 7), and so does the leave answer of F7 since the contributor's advice (entry 4 of "Pointed out by the contributor"); the answer of F8 does not (see F8).
9. *Test all five Article 21 figures and say what the Article 20 test with a December 2017 date really tests.*
   Three assertions for the Article 21 constants that nothing tested; the comment above the 2017-12-29 assertion now says that the input is a filing date, not a notice date.
   The Article 20 and 21 questions themselves are unchanged (see "Limits").
10. *The Art. 71 rule cites its school-holiday sentence, and Article 71 has six paragraphs.*
   The rule for Art. 71 implemented the school-holiday cap but its `@ref` cited lines up to 219 only; it now reads 71(1), (4)-(5) with the line range extended to 221 and quotes lines 220-221.
   Law 6645 Art. 38 (historical lines 61-67) changes "birinci" to "dördüncü" in the fifth paragraph, and in the consolidated text "dördüncü" occurs in that place only at line 220, so lines 218-221 are one paragraph, the fifth; the paragraph added at the end (lines 222-227) is the sixth.
   The coverage table has 53 rows (71(5) is lines 218-221, 71(6) lines 222-227), and its introduction says which paragraph numbers the deposit's own cross-references fix.
   No answer changed.
11. *Fork F8 and the Art. 18 rule: the Art. 18 rule cites 18(4), and the answer of F8 says that it does not name its reading.*
   The `@ref` of the Art. 18 rule names 18(4) and quotes lines 60-62, which the table marks as encoded.
   The answer of F8 does not say which reading it applied (see F8).
   No answer changed.
12. *`NOTES.md` and `encoding.json`.*
   `NOTES.md` has one row for each paragraph in the coverage table, the method, the figures, the findings, one `Checks` section and the limits; `encoding.json` has a `scope` that says only what is encoded, no Law 6645 claim for Art. 71 in `versions_encoded`, and measured counts.
   Old `versions_encoded` said that Art. 71 was encoded in versions around Law 6645 (2015-04-23); the Art. 71 rule takes no date, so only the text as amended by Law 6645 is encoded.

## Pointed out by the contributor

The contributor, a faculty member in IT law at Boğaziçi University, by their own account, pointed out the slips below in a comment on pull request #119 on 2026-12-22.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.

1. *The one-month reinstatement window of Art. 21(1).*
   The Figures table said "within 1 month of the decision", and the coverage-table row for 21(1) gave a month with no start.
   The first sentence of the paragraph (`src:90-92`) states the duty "when" invalidity is decided and has no express "from".
   The sentence that attaches the indemnity ties the month to the application: "İşçiyi başvurusu üzerine işveren bir ay içinde işe başlatmaz ise ..." (`src:92-94`); the application itself is due within 10 working days of service of the final decision (`src:106-108`).
   Both rows now say that the indemnity follows if the employer does not reinstate within a month of the worker's application, and that taking the application as the start of the month is our reading, not ruled; the Figures row also gives the lines 106-107 for the application period.
   No rule, input or test changed: the constant 1 (`employer reinstatement window months`) carries no start point.
2. *The answer for the hours that Art. 41(6) does not bar, on the other reading.*
   On the reading that Art. 41(6) bars only hours above 45 a week, a night worker on a 40-hour contract with consent got `overtime computation` OF 5, 0, 375, TRUE at 45 hours worked, and at 46 hours got `overtime partly prohibited ...` OF 1, 5, FALSE with no free time and no annual-cap flag for the 5 hours that are not barred.
   With consent the answer now carries the free time of those hours (5 x 75 = 375 minutes, `src:137-139`) and the annual-cap flag (`src:145`), as the 45-hour answer does; without consent it carries the same figures in a separate answer, with the consent flag and a sentence on pay (changed again on the contributor's advice: entry 3 and Fork F5).
   Tests were added first for both cases.

The contributor also advised on three readings in the same comment; entries 3 to 5 say what we changed or recorded for each, and entries 6 and 7 are open work that is not built.

3. *Overtime worked without consent is still payable (Fork F5).*
   The contributor advised in their comment on pull request #119, 2026-12-22, that lack of prior consent does not leave pay open, citing Article 102(c) and a General Assembly decision of the Court of Cassation (30.10.2013, K. 2013/1502); decision not read by us.
   F5 had taken no reading, and the answer without consent carried the hours and the flag only.
   The answers without consent now carry the hours, their free time and the annual-cap flag, the flag that consent is missing and a sentence that says which reading was applied; the other reading stays in the register.
   Tests were added first.
4. *Annual leave counts only completed years of service (Fork F7).*
   The contributor advised in their comment on pull request #119, 2026-12-22, that entering 5.5 years to get 20 days can mislead, because the length of leave is fixed by the completed years of service on the date the right is earned, citing Article 54 of the Law and Article 9 of the Annual Paid Leave Regulation; we have not read either in the official text.
   Our own review of 2026-12-22 had added to the description of `tenure years` the sentence "to count a part-year, enter it as a decimal, so 5.5 gives 20", with a test pinning 5.5 as 20 days; the contributor's own description said *completed* years of service.
   The description no longer says that, 5.5 years gives 14 days, the answer says which reading it applied where the part-year is entered and would give another number of days, and the other reading stays in the register.
   Tests were added first.
5. *Article 17(6) and employer representatives excluded by Article 18(5) (Fork F8).*
   The contributor advised in their comment on pull request #119, 2026-12-22, that the default of F8 is supported by a decision of the 9th Civil Chamber of the Court of Cassation (E. 2017/4155, K. 2017/6723); decision not read by us.
   Only the register changed: it records the source, and question 5 under "Before trusting this encoding" asks where the decision can be read; no answer, input or test changed.
6. *Daily hours of night work (open work, not built).*
   The contributor pointed out in their comment on pull request #119, 2026-12-22, that both weekly readings of Art. 41(6) leave out a daily limit: under Art. 69(3) and case law of the Court of Cassation, neither deposited and the case law not read by us, night work above 7.5 hours a day is overtime even where the week stays at or under 45 hours, and the encoding takes no daily hours as input.
   Their reply on pull request #172 adds that the 9th Civil Chamber decision of 25 February 2020 (E. 2016/14314, K. 2020/2998) bears on this too, because they say it treats night work beyond 7.5 hours a day as payable overtime even when the weekly total stays within 45 hours; we have not read it.
7. *Part-time workers (open work, not built).*
   The contributor pointed out in their comment on pull request #119, 2026-12-22, that Article 8 of the overtime regulation (*Fazla Çalışma Yönetmeliği*, not deposited) separately bars the hours between a contract shorter than 45 and 45 (*fazla sürelerle çalışma*) for part-time workers, and the encoding has no input for part-time work.

**Their reply on pull request #172 (2026-12-22).**
They agree with the revised defaults of F5 and F7 and with keeping the default of F8, and call the wording suggestions below non-blocking.
In this entry "open question" N is item N under "Before trusting this encoding", the numbering their comment uses.
Open question 4 (F7, completed years of service): they say the provision is Article 9, first paragraph, of the Annual Paid Leave Regulation (Official Gazette of 3 March 2004, No. 25391; https://www.mevzuat.gov.tr/File/GeneratePdf?mevzuatNo=5451&mevzuatTur=KurumVeKurulusYonetmeligi&mevzuatTertip=5), read with Article 54(3) and (4) of Law No. 4857: the length of leave is fixed by the length of service on the date the entitlement arose.
They say that neither text tells the reader in terms to round down, that the completed-year calculation follows from the annual accrual cycle and the date on which the length is fixed, that Article 54 has five paragraphs in the official text, and that the sentence beginning "Şu kadar ki" belongs to the first.
We have not read these texts in the official text.
F5 (overtime worked without consent, open question 2): HGK 30 October 2013, E. 2013/208, K. 2013/1502 (https://mevzuat.adalet.gov.tr/ictihat/77594600).
They say it states that overtime pay is due where a worker was made to work beyond the limits of Articles 41 and following, but that the case was mainly about evidence (electronic entry and exit records) and did not decide a dispute about consent under Article 41(7), so it supports F5 through its general statement.
They add the 9th Civil Chamber, 25 February 2020, E. 2016/14314, K. 2020/2998 (https://mevzuat.adalet.gov.tr/ictihat/579531900) on the annual 270-hour limit, Article 102(c) of Law No. 4857, which lists failure to obtain consent as employer misconduct subject to an administrative fine and contains no provision that ends the wage entitlement, and Article 9 of the Overtime Regulation (https://mevzuat.adalet.gov.tr/mevzuat/113435), which requires written consent and allows its withdrawal on 30 days' written notice.
F8 (employer representatives and bad-faith termination, open question 5): 9th Civil Chamber, 17 April 2017, E. 2017/4155, K. 2017/6723 (https://mevzuat.adalet.gov.tr/ictihat/326584600).
They say its section E, paragraph 2, lists being an employer representative among the situations in which a worker outside job security can claim the bad-faith indemnity if the dismissal is found to be in bad faith; the claimant was a workshop supervisor and the Chamber reversed because the lower court had not first established whether the claimant had job security; it did not discuss the reference to Article 18(1) in Article 17(6).
They take the question to be whether the representative actually falls within the exclusion of Article 18(5), a managerial title alone being insufficient, and would leave a separate input for that to a later change.
On pay for the hours barred by Article 41(6), they agree with the scope of the sentence on pay in this pull request, which speaks of the hours not barred only, and say that pay for the barred hours is a separate legal question.
They say the 9th Civil Chamber decision of 25 February 2020 (above) is relevant to that question too, because it treats night work beyond 7.5 hours a day as payable overtime even when the weekly total stays within 45 hours.
They say this fits best with the open work on daily night hours listed in these notes (item 6 under "Pointed out by the contributor").
We changed: the comment above the comparison of the two counts in `tr-4857-rules.l4`, in the words they suggest, and the description of `tenure years`, which now says that someone who enters 5.5 describes their present position during the sixth year while the entitlement arose at five completed years; no answer, input or default changed.

## Limits

- **The annual-cap flag and the hours between a contract shorter than 45 and 45.** The flag `within 270-hour annual cap` only compares the annual total that the user enters with 270, and does not decide whether the hours between a contract shorter than 45 and 45 count towards it.
  Line 145 says *"Fazla çalışma süresinin toplamı bir yılda ikiyüzyetmiş saatten fazla olamaz"*, a cap on "fazla çalışma", which Art. 41 defines as work above 45 hours a week (lines 125-126), while lines 132-134 call the hours between a shorter contract and 45 "fazla sürelerle çalışma".
  Read narrowly, line 145 caps only the hours above 45 and the hours between the contract and 45 do not count; read broadly, it caps all of them.
  The deposited text does not say which.
  The flag is the same in `overtime computation`, where the contributor's code already computed it for the hours up to 45, and in `overtime partly prohibited ...`, which carries it for the hours that the other reading of Art. 41(6) does not bar, and in the answers without consent, which carry the same figures as the answers with consent.
  The answer for the other reading of Art. 41(6) treats those hours as "fazla sürelerle çalışma", which sits with the narrow reading, and its flag does not subtract them: the input `annual overtime hours total` is described as the overtime hours worked during the year, and the flag compares whatever total is entered.
  Decided by Claude 2026-12-22, pending Meng's review (assumed, not ruled): to compute the flag the same way in every answer that has it, and to leave the question to a Turkish lawyer (see "Before trusting this encoding", question 11).
- **Article 20 before 2018.** The deposit holds the amending text of Law 7036 and not the paragraph it replaced, so the answer "pre-2018 direct court filing within 1 month" has no source in the deposit.
  It rests on the contributor's reading and on the dates of the amending law.
- **Article 102(c) and Article 54 of the Law, and Article 9 of the Annual Paid Leave Regulation.** None is deposited, and we have read none of them in the official text: the regulation on a secondary copy, and Articles 54 and 102(c) through a summarising tool on the official page (Forks F5 and F7).
- **The Article 20 question** takes a filing date, not a notice date, and returns a label, not a deadline: "What deadline" is asked and no date is computed.
- **The Article 21 question** takes no facts and returns five constants, so it cannot say what follows from applying on day 11 or from a decision on a given date; its tests restate the constants.
- **The compulsory primary-education age** ends at an age fixed by another law that is not deposited (Finding 1).
- **Regulations.** The regulations named in the last paragraph of Art. 41 and in Art. 71(3) and (6) are not deposited.
- **Art. 71 for a 14-year-old past the age, in light work that is art, culture or advertising, with no permit:** the answer is `permitted with limits` 5 and 30, because the permit is only asked for under 14 (Art. 71(1), lines 199-202), so this follows the words, but it is not a case the contributor's tests or the tests added on review cover.
- **Art. 71(4), "Bu süre" (line 216):** the text lets "this period" be raised to 8 hours a day and 40 a week for children who have completed 15; the encoding gives 8 and 40 to every 15- to 17-year-old not at school in term, in art work too, which reads "Bu süre" as covering the art figures (5 and 30) as well as 7 and 35. The words could mean the 7 and 35 only. This is the contributor's behaviour and is not registered as a fork.
- **The bans of Art. 41(6) on a contract of 45 hours or more, and of Art. 41(9),** still answer with a label and no hours, unlike the consent case (Fork F5); the label of the Art. 41(9) ban does not say which weekly limit (45, 36 or 37.5) it used.

## Deposit artefacts

Recorded, not edited: a deposit stays exactly as fetched.

- `tr-4857-tr.txt` line 212 ends "belirlenir.2122": the digits after the full stop look like two footnote numbers (21 and 22) that ran into the text.
- `tr-4857-tr.txt` line 195 is a blank line in the middle of the sentence of Art. 71(1) that starts at line 194 ("On beş yaşını") and ends at line 196 ("doldurmamış çocukların …").
  `srcrefs.py` counts raw lines and leaves blank lines out of a quotation, so locators are not affected.

## Historical source texts

Companion historical amendment provisions deposited in `../../registers/source-bundle/tr-4857-historical-tr.txt`: Laws No. 6552 Arts. 2, 4, 5 and 145; 6645 Arts. 34, 38 and 88; and 7036 Art. 11, Temporary Art. 1 and Art. 38.

## Open questions

Questions about how the encoding is built, for someone who knows Turkish labour law or maintains this encoding; the readings of the law are listed under "Before trusting this encoding".
Every default in the fork register is the contributor's reading, kept because the deposited text does not settle the point (F10: because the words support it), and every answer shape below was decided by Claude 2026-12-22, pending Meng's review.

1. **Fork F8: an input for "excluded by Article 18(5)".** The employer-seat question cannot tell an excluded employer representative from any other worker who is not covered by job security, so its answer cannot name the reading it applied. An input would fix that, and would change the exported question's signature and five of the contributor's test calls.

## Before trusting this encoding

Nobody has reviewed the encoding or this review as a whole (HG1 and HG2 are not sought: see `encoding.json`).
The open questions for one:

1. Does Art. 41(6) bar the hours between a contract shorter than 45 and 45 (Fork F4), does Art. 41(9) bar them for miners, from which weekly limit, and what does the regulation named in Art. 41's last paragraph say?
2. Is pay owed for overtime worked without consent (Fork F5)? The answers apply the reading that it is, on the contributor's advice, citing Article 102(c) and the General Assembly decision of 30.10.2013, K. 2013/1502, which we have not read: where can that decision be read?
   Answered by the contributor in their reply on pull request #172 (2026-12-22): it is E. 2013/208, K. 2013/1502, with the official text at https://mevzuat.adalet.gov.tr/ictihat/77594600; we have not read it.
3. Is a worker with exactly 18 months in bracket (b) or (c) of Art. 17(2) (Fork F6)?
4. Does a part-year of service count for leave (Fork F7)? The answer applies the reading that only completed years count, on the contributor's advice, citing Article 54 and Article 9 of the Annual Paid Leave Regulation, which we have not read in the official text: which paragraph fixes the length by the completed years on the date the right is earned?
   Answered by the contributor in their reply on pull request #172 (2026-12-22): Article 9, first paragraph, of the Annual Paid Leave Regulation, read with Article 54(3) and (4) of Law No. 4857; we have not read these in the official text.
5. Does Art. 17(6) reach an employer representative excluded by Art. 18(5) (Fork F8)? The default is that it does, and the contributor cites the 9th Civil Chamber decision E. 2017/4155, K. 2017/6723, which we have not read: where can it be read?
   Answered by the contributor in their reply on pull request #172 (2026-12-22): the official text is at https://mevzuat.adalet.gov.tr/ictihat/326584600; we have not read it.
6. Is a pre-school child capped at 2 and 10 in the school holidays (Fork F9)?
7. Does the art, culture and advertising exception reach a 14-year-old who is not past the compulsory primary-education age (Fork F10)?
8. When does the compulsory primary-education age end, and what do the regulations of Art. 71(3) and (6) list?
9. What did Art. 20(1) say before Law 7036?
10. Whether a court would read Art. 17(3) so that an extension that binds only the employee is valid (Fork F3), as the contributor left open.
11. Do the hours between a contract shorter than 45 and 45 ("fazla sürelerle çalışma", lines 132-134) count towards the 270 hours of Art. 41(8) (line 145, "fazla çalışma süresinin toplamı")? The flag `within 270-hour annual cap` only compares the annual total entered with 270 (see Limits).
Severance pay (Art. 14 of Law No. 1475), just-cause dismissal (Arts. 24-26) and equalisation (Art. 63) are outside the encoding and would be needed before operational use.
