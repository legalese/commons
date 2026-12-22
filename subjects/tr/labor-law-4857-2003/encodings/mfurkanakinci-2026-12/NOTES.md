# NOTES — Turkish Labor Law (Law No. 4857 / 4857 sayılı İş Kanunu)

## Scope

This encoding covers the core individual-employment protections of **Law No. 4857** (*İş Kanunu*, enacted 2003-05-22, Official Gazette No. 25134 of 2003-06-10) from the deposited Mevzuat Bilgi Sistemi extract (`../../registers/source-bundle/tr-4857-tr.txt`): probation limits (Art. 15), statutory notice periods and bad-faith indemnity (Art. 17), job security eligibility (Art. 18), reemployment challenge procedure and financial consequences (Arts. 20–21), weekly overtime / extra hours / underground mining overtime (Arts. 41–43), minimum annual paid leave (Art. 53), and child/young worker age and hour limits (Art. 71).

Out of scope: severance pay (*kıdem tazminatı*, which remains governed by surviving Article 14 of Law No. 1475 via Article 120), summary dismissal grounds (Arts. 24–25), collective redundancy (Art. 29), subcontracting (Art. 2), and ministerial secondary regulations.

## Seats

1. **Employee (*işçi*) — primary required seat (`tr-4857-seat.l4`):** answers probation validity, statutory notice weeks, job security eligibility, reemployment challenge deadlines, annual paid leave minimums, overtime/extra-hours breakdown, and child/young worker hour limits.
2. **Employer (*işveren*) — secondary seat (`tr-4857-seat-employer.l4`):** answers bad-faith termination indemnity exposure under Art. 17(6) and statutory financial obligations upon invalid dismissal under Art. 21, sharing `tr-4857-rules.l4` so the two seats cannot diverge.

## Provision Coverage Table

| Provision | Turkish Heading | Disposition | Notes |
|---|---|---|---|
| Art. 15 | Deneme süreli iş sözleşmesi | encoded | 2-month cap (4 months by collective agreement); notice-free termination during probation |
| Art. 17 | Süreli fesih | encoded | 2/4/6/8-week notice brackets; contractual increase; 3× bad-faith indemnity (Art. 17(6)) |
| Art. 18 | Feshin geçerli sebebe dayandırılması | encoded | 30+ workers, 6-month tenure, indefinite contract, senior representative exclusion, post-2014-09-11 underground waiver |
| Art. 20(1) | Fesih bildirimine itiraz ve usulü | encoded | Vintage split: pre-2018 direct court filing vs post-2018-01-01 (Law No. 7036) mandatory 1-month mediation + 2-week suit |
| Art. 21(1),(3),(6) | Geçersiz sebeple yapılan feshin sonuçları | encoded | 10-business-day employee application; 1-month reinstatement or 4–8 months indemnity + up to 4 months idle-time wages |
| Art. 41 | Fazla çalışma ücreti | encoded | 45h threshold (+50% / 90 min), contracted<45h extra hours (+25% / 75 min), consent, 270h/year cap, post-2014-09-11 underground mining ban & 37.5h / +100% rule |
| Art. 42 | Zorunlu nedenlerle fazla çalışma | encoded | Permissible overtime reason including underground mining |
| Art. 43 | Olağanüstü hallerde fazla çalışma | encoded | Permissible overtime reason including underground mining |
| Art. 53 | Yıllık ücretli izin hakkı ve izin süreleri | encoded | 14/20/26-day brackets, seasonal exclusion, age <=18 / >=50 floor of 20 days, post-2014-09-11 underground +4 days, Fork F2 explicit |
| Art. 71 | Çalıştırma yaşı ve çocukları çalıştırma yasağı | encoded | <14 art/culture/advertising permit, age 14 past the compulsory primary-education age, light work (7h/35h), age 15–17 (8h/40h), school-term cap (2h/10h) |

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
- **Other reading (Commons' review, made with the help of Claude; no Turkish lawyer has read it):** the ban reaches only hours above 45 a week.
  What licenses it: Art. 41(1) defines "fazla çalışma" as work above 45 hours, Art. 41(3) gives the hours between a shorter contract and 45 a different name, and Art. 41(6) names only "fazla çalışma".
- **Not in the deposit:** the last paragraph of Art. 41 says that the way "fazla çalışma" and "fazla sürelerle çalışma" are applied is shown in a regulation (`src:153-154`).
  That regulation is not deposited and has not been read; it may settle the question either way.
- **Where the readings differ:** only for hours above the contract and up to 45 a week (for a worker on a 40-hour contract, 41 to 45 hours worked).
  Above 45 both readings bar the hours, and the answer is the plain `overtime prohibited for health-limited or night work (Article 41(6))`.
- **What the encoding does:** `How is my overtime calculated` keeps the default and, where the readings differ, answers `overtime prohibited for health-limited or night work, on the reading that it bars every hour above the contract (Article 41(6))`, which carries the hours the other reading would not bar and the wording of the other reading.
  `How is my overtime calculated if Article 41(6) is read a stated way` takes the reading as an input (`Overtime ban reading`) and, on the other reading, answers `overtime computation` for the same hours.
  `tr-4857-tests-review.l4` tests both readings at 44, 45 and 46 hours.
- **Decided by Claude 2026-12-22, pending Meng's review:** the shape (a second question that takes the reading, so that no existing question changes its inputs, and an answer that names its reading).
  The reading itself is not decided.

### Fork F5 — Article 41(7): pay for overtime worked without the employee's consent (added on review, 2026-12-22)
- **Text:** Art. 41(7): *"Fazla saatlerle çalışmak için işçinin onayının alınması gerekir."* (`src:144`).
  Art. 41(2) prices each hour: *"Her bir saat fazla çalışma için verilecek ücret normal çalışma ücretinin saat başına düşen miktarının yüzde elli yükseltilmesi suretiyle ödenir."* (`src:130-131`).
- **What the deposited text does not decide:** whether pay for those hours is owed, or lost, when they were worked without consent.
  No deposited paragraph says that pay is lost without consent, and none says that it is owed.
  No reading is taken, and no reading is recorded as the default.
- **What the encoding did before this review:** answered only `employee consent required for Article 41 overtime`, with no hours, so a worker who had already worked the hours could read "consent required" as "nothing is owed".
- **What the encoding does now:** the same constructor carries the hours worked above the contract (the hours above the contract and up to the weekly limit, then the hours above it) and a flag `consent missing`.
  It says nothing about pay.
- **Not changed:** the bans of Art. 41(6) and Art. 41(9) still answer with a label and no hours (see the open questions).
- **Decided by Claude 2026-12-22, pending Meng's review:** to report the hours and the flag and to leave pay unsaid.

### Fork F6 — Article 17(1): a worker with exactly 18 months of service (added on review, 2026-12-22)
- **Text:** Art. 17(1)(b): *"İşi altı aydan birbuçuk yıla kadar sürmüş olan işçi için … dört hafta sonra"*; (c): *"İşi birbuçuk yıldan üç yıla kadar sürmüş olan işçi için … altı hafta sonra"* (`src:16-19`).
- **Reading taken (the default; the contributor's):** exactly 18 months is in bracket (b), 4 weeks.
  What licenses it: (b) runs "up to" (*kadar*) one and a half years, which can be read as including it.
- **Other reading:** exactly 18 months is in bracket (c), 6 weeks.
  What licenses it: (c) begins "from" (*-dan*) one and a half years, which can be read as including it.
  The two ends that are plainly exclusive are in (a), *"altı aydan az"* (less than six months), and (d), *"üç yıldan fazla"* (more than three years); the text does not say the same of the end shared by (b) and (c).
- **What the encoding does:** 4 weeks at exactly 18 months, with the choice stated in the `@desc` of the months input; the other reading is not selectable and the answer carries no wording about it (the answer type has no field for it, and changing it would change a contributor's test).
  `tr-4857-tests-review.l4` tests 17.9 months (4 weeks) and 18.1 months (6 weeks), where both readings agree.
- **Why it matters:** 4 weeks is the shorter figure.
  The fork was already named in "Before trusting this encoding" and is now in the register.

### Fork F7 — how part-months and part-years of service are entered (added on review, 2026-12-22)
- **Text:** Art. 17(1)(a) *"İşi altı aydan az sürmüş"* (less than six months) and (d) *"İşi üç yıldan fazla sürmüş"* (more than three years) (`src:14-21`); Art. 18(1) *"en az altı aylık kıdemi"* (at least six months) (`src:41-42`); Art. 53(4)(a)-(c) *"Bir yıldan beş yıla kadar (beş yıl dahil)"*, *"Beş yıldan fazla onbeş yıldan az"*, *"Onbeş yıl (dahil) ve daha fazla"* (`src:183-185`).
  The deposit says nothing about how a part-month or a part-year of service is counted.
- **What the encoding does (the default):** each question compares the number entered exactly with the thresholds.
  The leave question describes its input as *completed* years (the contributor's wording), so by default a worker with 5 years and 6 months enters 5 and gets 14 days; a decimal counts the part-year (5.5 gives 20 days, as "beş yıldan fazla" reads).
  The notice question's months input has no such wording: 36 months and 10 days entered as 36 gives 6 weeks, entered as 36.33 gives 8 ("üç yıldan fazla").
- **Other reading:** a part-year or part-month always counts, so that 5 years and 6 months is "more than five years" (20 days) and 36 months and 10 days is "more than three years" (8 weeks).
  What licenses it: the words "fazla" (more than) and "az" (less than) in the text above.
  Article 54 may bear on how years of service are counted for leave; it is not deposited and has not been read for this review, so it is not known whether it settles the leave case.
- **What changed on review:** the `@desc` of the three inputs (notice months, job-security months, leave years) now says how a fraction is entered and what each way gives.
  No answer changed.
  `tr-4857-tests-review.l4` pins the behaviour at 5.9, 36.33 and 5.5, 14.99 years, and 5.9 months for job security.
- **Not done:** the inputs are not changed to whole numbers or rounded, because the deposit does not say how to round.

### Fork F8 — Article 17(6): does the 3x indemnity reach an employer representative excluded by Article 18(5)? (added on review, 2026-12-22)
- **Text:** Art. 17(6): the indemnity of three times the notice pay is owed to *"18 inci maddenin birinci fıkrası uyarınca bu Kanunun 18, 19, 20 ve 21 inci maddelerinin uygulanma alanı dışında kalan işçilerin"* (workers who fall outside Articles 18 to 21 by the first paragraph of Article 18) when the right to dismiss is abused (`src:29-32`).
  Art. 18(5): *"İşletmenin bütününü sevk ve idare eden işveren vekili ve yardımcıları ile işyerinin bütününü sevk ve idare eden ve işçiyi işe alma ve işten çıkarma yetkisi bulunan işveren vekilleri hakkında bu madde, 19 ve 21 inci maddeler ile 25 inci maddenin son fıkrası uygulanmaz."* (`src:63-66`).
- **Reading taken (the default; the contributor's):** an employer representative whom Art. 18(5) excludes is "not covered by job security", so the employer-seat question gives the 3x figure for them.
  What licenses it: Art. 18(5) says that Articles 18, 19 and 21 do not apply to them, so they are outside Articles 18 to 21 in fact.
- **Other reading:** Art. 17(6) is limited to those outside Articles 18 to 21 *by the first paragraph* of Art. 18 (fewer than 30 workers, under six months, a fixed-term contract), and a representative is outside them by the fifth paragraph, so no Art. 17(6) indemnity is due for them.
  What licenses it: the words *"birinci fıkrası uyarınca"* (by the first paragraph).
- **What the encoding does:** the employer-seat question takes "covered by job security" as an input, so it has no way to tell a representative from any other worker who is not covered; its `@desc` now states the default and the other reading.
  The answer is not changed, because its constructor has no field for wording and adding one would change contributor tests; that is a limit of this fix.
  `tr-4857-tests-review.l4` pins the default with the Article 18 answer for the excluded representative and the employer-seat figure.
- **Not known:** which reading Turkish courts take; neither the deposit nor this review says.

### Fork F9 — Article 71(5): is a pre-school child capped at 2 hours and 10 hours all year, or only in the education period? (added on review, 2026-12-22)
- **Text:** Art. 71(5): *"Okul öncesi çocuklar ile okula devam eden çocukların eğitim dönemindeki çalışma süreleri, eğitim saatleri dışında olmak üzere, en fazla günde iki saat ve haftada on saat olabilir."*
  Art. 71(6): *"Okulun kapalı olduğu dönemlerde çalışma süreleri yukarıda dördüncü fıkrada öngörülen süreleri aşamaz."* (`src:218-221`).
- **Reading taken (the default; the contributor's):** a pre-school child is capped at 2 and 10 all year, including the school holidays.
  What licenses it: "Okul öncesi çocuklar" (pre-school children) stands outside the phrase "okula devam eden çocukların eğitim dönemindeki" (of school-attending children in the education period), joined to it by *ile* (and), so "eğitim dönemindeki" can be read as qualifying only the schoolchildren.
  This is a reading of the grammar made by Commons' review with the help of Claude; no Turkish speaker has checked it.
- **Other reading:** "eğitim dönemindeki" (in the education period) qualifies both groups, so the 2 and 10 cap applies to a pre-school child only in the education period, and in the periods when the school is closed Art. 71(6) applies and the hours may not exceed the fourth paragraph's figures (for a child under 14 doing art, culture or advertising work, 5 and 30).
  What licenses it: the sentence has one "eğitim dönemindeki", and Art. 71(6) gives the school holidays a sentence of their own.
- **What the encoding does:** 2 and 10 all year for a pre-school child; the `@desc` of the pre-school input now states the default and the other reading.
  The answer is not changed, because it has no field for wording.
  `tr-4857-tests-review.l4` pins the default in term and in the holidays, and the 5 and 30 figure for a schoolchild in the holidays.
- **Not known:** how the deposited text's "okul öncesi" is applied in practice, and whether a pre-school child is within Art. 71(1) at all.
  The deposit and this review do not say.

### Fork F10 — Article 71(1): a 14-year-old who is not past the compulsory primary-education age, in art, culture or advertising work (added on review, 2026-12-22)
- **Text:** Art. 71(1): *"On dört yaşını doldurmuş ve zorunlu ilköğretim çağını tamamlamış olan çocuklar; … hafif işlerde çalıştırılabilirler. On dört yaşını doldurmamış çocuklar ise … sanat, kültür ve reklam faaliyetlerinde yazılı sözleşme yapmak ve her bir faaliyet için ayrı izin almak şartıyla çalıştırılabilirler."* (`src:196-202`).
- **Reading taken (the default; the contributor's):** the art, culture and advertising exception is for children who have *not* completed 14; a 14-year-old who is not past the compulsory primary-education age is in neither limb, so Art. 71 prohibits the work.
  What licenses it: the words *"On dört yaşını doldurmamış çocuklar ise"* (children who have not completed 14).
- **Other reading:** the exception also reaches a 14-year-old who is not past that age, because otherwise a 13-year-old may do this work and a 14-year-old in the same position may not.
  The words of the text do not license it; it rests on that purpose, and on the fact that the first limb states the age condition for light work, not for the exception.
  This is Commons' review's argument, made with the help of Claude; no Turkish lawyer has read it.
- **What the encoding does:** answers `prohibited under Article 71` with a message that states the literal reading ("art/culture/advertising special permit applies only under age 14 under Art. 71(1))"); the `@desc` of the activity input now states the default and the other reading.
  `tr-4857-tests-review.l4` pins the 13-year-old and the 14-year-old.

## Checks

- `L4=l4 L4_MAIN=l4 ./check.sh` (`1.7.119 (main, 48f25ea, 2026-12-20)`): 5 modules, 0 errors, 76 assertions satisfied, 0 failed, 0 refused, identical on `main`.
- `srcrefs.py check --strict ../../registers/source-bundle/tr-4857-tr.txt *.l4`: 105 `src:` lines, 9 runs, 9 locators, 0 problems.

## Seat

Primary seat: `tr-4857-seat.l4` (employee). Secondary seat: `tr-4857-seat-employer.l4` (employer bad-faith indemnity and Article 21 reinstatement obligations). Paired same-fact tests verify both seats against shared rules.

## Historical source texts

Companion historical amendment provisions deposited in `../../registers/source-bundle/tr-4857-historical-tr.txt` (Laws No. 6552 Arts. 2/4/5/145, 6645 Arts. 34/38/88, and 7036 Art. 11/Temp. Art. 1/Art. 38).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **5 modules; 0 errors; 76 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-4857-tr.txt *.l4: 105 src: lines, 9 runs, 9 locators, 0 problems`.

## Before trusting this encoding

- **Article 17 18-month boundary:** Because clauses (b) (*altı aydan birbuçuk yıla kadar*) and (c) (*birbuçuk yıldan üç yıla kadar*) meet at 18 months, this encoding treats exact 18 months as `<= 18` (4 weeks) and > 18 to `<= 36` as 6 weeks; an alternative reading assigning exact 18 months to 6 weeks would shift that boundary point.
- **Underground mining overtime 3-phase vintage:** Law No. 6552 Art. 145 put the 36-hour threshold into force on `2015-01-01` (not `2014-09-11`), and Law No. 6645 Arts. 34 & 88 raised it to 37.5 hours effective `2015-04-23`.
- **Before trusting this encoding:** Independent Turkish labour-law practitioner review (HG1), severance pay (repealed Law No. 1475 Art. 14), just-cause dismissal deadlines (Arts. 24–26), and equalization schedules (Art. 63) are needed before operational use.
