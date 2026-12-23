# NOTES — Turkish Code of Obligations (Law No. 6098 / TBK)

## About this review (2026-12-22)

The contributor `mfurkanakinci` made this encoding.
It was reviewed for Commons on 2026-12-22 with the help of Claude, an AI model, and **nobody has reviewed the encoding or the review as a whole**: every reading of Turkish law in the fork register and in the changes below is a question for a lawyer, not a ruling.
The fixes sit on top of the contributor's own commit as separate commits, so that their commit and authorship stay.
Where the text does not settle a reading, one reading is the default and the other is recorded in the fork register (the default of Fork F1 is the one that the contributor advised in their comment on pull request #121, 2026-12-22); the section "Changes made on review" lists each change with its old and new answer.
The deposited statute text is the contributor's, exactly as fetched; nothing under `../../registers/` was changed.
Decisions the review made are marked "decided by Claude 2026-12-22, pending Meng's review".

## Method

- **Sources.** The contributor deposited the consolidated text of nine articles of Law No. 6098 (Arts. 88, 120, 342, 344, 346, 444, 445 and Temporary Arts. 1 and 2) from Mevzuat Bilgi Sistemi (`../../registers/source-bundle/tr-6098-tr.txt`, retrieved 2026-12-20) and a companion extract of three amending laws, Laws No. 7161, 7409 and 7456 (`tr-6098-historical-tr.txt`).
  `TR n` below means line n of the first file and `H n` line n of the second; `src:N` in the L4 is a line of the first.
  The recorded `sha256`, byte count and line count of both files match the files (checked on review with `shasum -a 256`, `wc -c` and `wc -l`).
  The deposit prints no paragraph numbers.
  The numbers used here follow the layout of the lines and the contributor's own citations (342(1), 344(1), (3), (4), 445(1)), and the deposit's own cross-references agree: Arts. 88(2) and 120(2)-(3) say "birinci fıkra" (TR 9, 16, 19), Temporary Arts. 1 and 2 speak of "344 üncü maddenin ikinci fıkrası" (TR 74-75, 86-87), and Art. 344(4) of "üçüncü fıkra" (TR 48-49).
- **Structure (the contributor's).** A domain module of nouns, one rules module, one seat module for the tenant, debtor or employee, and a tests module whose header says that every expected value is derived by hand from the deposit.
  Each rule carries an `@ref` with a `src:` locator and the quoted lines, checked by `srcrefs.py`.
- **How the review worked.** Read every file against the deposit; ran every module on three builds of `l4`; wrote the tests for each point from the words of the article first and kept the failing run; then made the smallest change, in its own commit.
  Tests added on review are in `tr-6098-tests-review.l4`.
  One contributor test was edited, because its expected value was the answer the fix changes; it is listed under "Changes made on review".
- **Dialect.** The target is `main` (`encoding.json`): the files read the same on `main` 1.7.119 and on the unstable builds, and use no `REFUSE`.

## Scope

**Encoded:** the paragraphs that the coverage table below marks `encoded`.
That is Article 88(2) (contract interest at most the statutory rate plus 50%); Article 120(2) (default interest at most the statutory rate plus 100%); Article 342(1) (a deposit of at most three months' rent); Article 344(1) (an agreed rent increase on renewal at most the CPI change), 344(3) once five years have passed (for a rent not in foreign currency, the verdict of the reading that the ceiling still binds an agreed increase, with the court reading named as the other: Fork F1; for a rent in foreign currency, a pointer to the court), and 344(4) (rent in foreign currency); Article 346 (what a tenant may be made to pay, and the void penalty and acceleration clauses); Articles 444 and 445(1) (post-employment non-compete); and Temporary Articles 1 and 2 (the 25% cap on dwelling rent increases, renewals from 11 June 2022 to 1 July 2024).
No question takes a rent or another amount of money: the rent questions take percentages.

**Not encoded:** the paragraphs marked `deferred` or `out-of-scope` in the coverage table, each with its reason: the rate that applies when none is agreed (88(1), 120(1)), the contract rate as default rate (120(3)), how a deposit is held and returned (342(2)-(3)), what the court fixes when the parties made no agreement (344(2)), and the court's limiting of an excessive non-compete (445(2)).
The deposit holds only the articles it holds; other articles of the Code, and other laws, are not encoded.
The contributor's own scope also named, as out of scope, the court's reduction of an excessive non-compete (Art. 445(2), which is deposited: see its coverage row), commercial interest freedom under the Turkish Commercial Code (Law No. 6102) Art. 8(1) and eviction grounds (Arts. 350-352); the last two are not deposited and their content was not checked on review.

## Seat

Primary seat: `tr-6098-seat.l4`, the individual who is tenant, debtor or employee and is protected by the mandatory ceilings of the deposited articles.
There is no second seat (no landlord, lender or employer module).

## Provision Coverage Table

One row for each paragraph (*fıkra*) of each deposited article, 19 rows, and one row for each deposited article of the amending laws, 6 rows.
Dispositions: `encoded` (a rule or an input carries it), `inert` (quoted or noted but nothing to compute), `out-of-scope` (with the reason), `deferred` (operative and encodable from the deposit, not done).
The dispositions were decided by Claude 2026-12-22, pending Meng's review.
No row is left undecided; the four `deferred` rows (120(3), 342(2), 342(3), 344(2)) are the gaps a reader should know about.

### Art. 88 — Contract interest

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 88(1) | TR 6-8 | out-of-scope | The rate that applies when none is agreed is "faiz borcunun doğduğu tarihte yürürlükte olan mevzuat hükümlerine göre belirlenir": other legislation fixes it, and that legislation is not deposited. The question takes the statutory rate in force when the interest debt arose as an input (`@desc` of `statutory annual rate percent`) and asks about an agreed rate, so it does not return the rate that applies when none is agreed. |
| 88(2) | TR 9-10 | encoded | An agreed annual rate may not exceed the rate of the first paragraph by 50% ("yüzde elli fazlasını aşamaz"): the ceiling is 1.5 times the statutory rate (`Article 88: assess contractual ordinary interest rate`). A rate equal to the ceiling is valid; the contributor tests both sides. |

### Art. 120 — Default interest

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 120(1) | TR 14-15 | out-of-scope | The default rate when none is agreed is fixed by the legislation in force when the interest debt arose; as for 88(1). |
| 120(2) | TR 16-17 | encoded | An agreed default rate may not exceed the rate of the first paragraph by 100% ("yüzde yüz fazlasını aşamaz"): the ceiling is 2 times the statutory rate. |
| 120(3) | TR 18-20 | deferred | If a contract rate is agreed but no default rate, and the contract rate is above the rate named in the first paragraph, the contract rate governs default interest. Encodable (two rates in, one rate out); not done, so no answer says which default rate applies when none was agreed. |

### Art. 342 — The tenant's deposit

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 342(1) | TR 24 | encoded | For dwellings and roofed workplaces the deposit may not exceed three months' rent. The question takes no lease kind and no date: it applies the deposited text as it stands. |
| 342(2) | TR 25 | deferred | Money given as a deposit goes to a term savings account that cannot be drawn without the landlord's consent, and securities to a bank; the bank returns them only on both parties' consent, a final enforcement proceeding or a final judgment. No rule; the question asks only the amount. |
| 342(3) | TR 26 | deferred | The bank must return the deposit at the tenant's request if the landlord has not told it in writing, within three months after the lease ended, that he has sued or begun enforcement or bankruptcy proceedings. Encodable (dates in, yes or no out); not done. |

### Art. 344 — Fixing the rent

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 344(1) | TR 30-33 | encoded | An agreement on the rent of a renewed period is valid if it does not exceed the change in the twelve-month-average CPI of the previous rent year; the second sentence (also for leases longer than one year) is carried by the question taking no lease length. The caller enters the CPI figure. Renewals before 1 January 2019 are refused as out of scope, because Law 7161 replaced the producer price index with the CPI from that date (H 2, H 6). What follows when the agreed increase is above the ceiling ("excess is void") is Fork F2. |
| 344(2) | TR 34-37 | deferred | If the parties made no agreement, the judge fixes the rent, at most the CPI change, with regard to the condition of the property. The question asks about an agreed increase, so it does not answer for a rent the court fixes. Temporary Arts. 1 and 2 bind the judge under this paragraph too (TR 74-75, 86-87); that is not encoded either. |
| 344(3) | TR 38-43 | encoded (a pointer to the court for a rent in foreign currency; for any other rent, the verdict of the default reading, with Fork F1) | First sentence: for a lease longer than five years or renewed after five years, and at the end of each five years after, the judge fixes the rent for the new year whether or not the parties made an agreement ("bakılmaksızın", TR 38). For a rent in foreign currency the answer points to the court (decision R2); for any other rent the answer applies the reading that the ceiling still binds an agreed increase when nobody asks the court, gives the ceiling and the verdict of that reading, and names the court reading as the other (Fork F1); what the court would fix is not computed. Second sentence (TR 42-43, the rent so fixed may be changed in each later year under the principles of the earlier paragraphs): used only as the meaning of the input `years since lease start or last 5-year court fix`, which the contributor resets to 0 at a court fix, so that the ceiling of 344(1) applies in the years after it (the contributor's test with 1 year since the last fix). Exactly five years is treated as "after five years" (open question 2). |
| 344(4) | TR 44-49 | encoded | A rent agreed in foreign currency cannot change for five years, subject to Law 1567 and Art. 138; after five years the third paragraph applies. Answers: freeze, hardship adaptation reserved (an input says Art. 138 is invoked), valid at 0; from five years on, the plain pointer to the court (no readings: decision R2). Law 1567 and Art. 138 are not deposited; the encoding only says they are reserved. |

### Art. 346 — Ban on arrangements against the tenant

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 346 | TR 53 | encoded | One paragraph, two sentences. First: no payment obligation beyond rent and ancillary expenses may be imposed on the tenant. Second: agreements that a penalty is due on late payment of rent, or that later rents fall due, are void. The three flags of the question carry them; the user classifies the clause, the encoding does not read it. The question takes no lease kind and no date. |

### Art. 444 — Non-compete

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 444(1) | TR 57 | encoded | A worker with full capacity may undertake in writing not to compete after the contract ends: the inputs `employee has full legal capacity` and `in writing`. |
| 444(2) | TR 58 | encoded | The clause is valid only if the employment gives access to the customers, production secrets or the employer's business, and use of that knowledge could cause the employer significant loss: two inputs. |

### Art. 445 — Limits of the non-compete

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 445(1) | TR 62 | encoded | The ban may not contain limits that are unsuitable in place ("yer"), time ("zaman") and kind of work ("işlerin türü") so as to endanger the employee's economic future unfairly, and may not last more than two years unless special circumstances. Three inputs carry the first part: place (`geographic scope reasonable`), kind of work (`business type scope reasonable`) and economic future (`does not unfairly endanger economic future`); none asks whether the limit in time is unsuitable, so time is reached only through the economic-future input and the two-year cap (a duration input and a special-circumstances input). Over two years without special circumstances answers `duration exceeds 2-year cap without special circumstances (Article 445)`. |
| 445(2) | TR 63 | out-of-scope | The judge may limit an excessive ban in scope or duration, with regard to all the circumstances and to what the employer gave in return. A discretion: the answers for an excessive limit name it in their label, and no limit the judge would set is computed. The answer `valid non-compete clause` does not name it, and the `@desc` of `agreed duration years` says so. See Limits for the wording of the labels. |

### Temporary Arts. 1 and 2 — The 25% cap

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| Temp. 1 | TR 67-75 | encoded | Dwellings only ("Konut kiraları bakımından"). Renewals from the day the article came into force (11 June 2022: H 13, H 17) to 1 July 2023 inclusive: the agreed increase is valid up to 25% of the previous year's rent, or the CPI change if that is below 25%; the excess alone is void; also for leases longer than one year. The last sentence binds the judge under 344(2); not encoded (344(2) is not). |
| Temp. 2 | TR 77-87 | encoded | The same rule for renewals from 2 July 2023 to 1 July 2024, "bu tarihler dâhil" (both days included). The encoding merges the two windows into one, 11 June 2022 to 1 July 2024. |

### The amending laws (`tr-6098-historical-tr.txt`)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| Law 7161 Art. 56 | H 2 | encoded (through the rent rule) | Replaces "üretici fiyat endeksindeki artış" (the producer price index) with the CPI twelve-month-average change in 344(1)-(3), and adds the reservation of Law 1567 to 344(4). Its effect in the encoding is the refusal before 1 January 2019, in the rent rule; it has no `@ref` of its own, only the comment above the date constant. |
| Law 7161 Art. 69 | H 4-11 | encoded (limb b, through the rent rule); out-of-scope (the other limbs) | Limb (b) puts Art. 56 in force from 1 January 2019 (H 6): the date `Law 7161 CPI effective date`, named in the comment above it and used by the rent rule. Limb (b) also names Art. 59 beside Art. 56 ("56 ncı ve 59 uncu maddeleri 1/1/2019 tarihinden geçerli", H 6); the text of Art. 59 is not deposited, so what it does is not known here. The other limbs concern other articles of Law 7161. |
| Law 7409 Art. 4 | H 14-15 | encoded (through the rent rule) | Its text is the text of Temp. Art. 1 at TR 68-75, word for word (compared on review, line breaks ignored); the rent rule cites that text (`src:68-72`), not the amending law. |
| Law 7409 Art. 5 | H 17 | encoded (through the rent rule) | The law comes into force on publication; the Official Gazette date is 11 June 2022 (H 13), the start of the 25% window: the date `Temp Art 1 start date`, named in the comment above it. |
| Law 7456 Art. 23 | H 20-21 | encoded (through the rent rule) | Its text is the text of Temp. Art. 2 at TR 80-87, word for word (compared on review); the rent rule cites that text (`src:80-84`), not the amending law. |
| Law 7456 Art. 30 | H 23-33 | inert | Which articles come into force when. Art. 23 is in none of limbs (a) to (g), so "ğ) Diğer hükümleri yayımı tarihinde" reaches it, publication 15 July 2023 (H 19). Not used: Temp. Art. 2's window is given by its own words. |

## Answer table

The figures the encoding applies, each with the words that fix it.

| Question | Figure | Provision (lines) |
|---|---|---|
| Contract interest | at most the statutory rate plus 50% (1.5 times) | Art. 88(2), TR 9-10 |
| Default interest | at most the statutory rate plus 100% (2 times) | Art. 120(2), TR 16-17 |
| Lease deposit | at most 3 months' rent | Art. 342(1), TR 24 |
| Rent increase on renewal | at most the change in the twelve-month-average CPI of the previous rent year | Art. 344(1), TR 30-32 |
| Rent increase on renewal, dwellings, 11 June 2022 to 1 July 2023 inclusive | at most 25%, or the CPI change if below 25% | Temp. Art. 1, TR 68-72 |
| Rent increase on renewal, dwellings, 2 July 2023 to 1 July 2024 inclusive | the same | Temp. Art. 2, TR 80-84 |
| Rent in foreign currency | no change for five years, Law 1567 and Art. 138 reserved | Art. 344(4), TR 44-47 |
| Rent not in foreign currency, five years or more, nobody asks the court (Fork F1, the reading applied) | the ceiling of the rows above still binds an agreed increase | Art. 344(1), TR 30-32; Temp. Arts. 1 and 2, TR 68-72, 80-84 |
| Court fixes the rent (the other reading of Fork F1; the plain pointer for a rent in foreign currency) | from five years after the start (or after the last fix) | Art. 344(3), TR 38-40 |
| Renewals under the CPI | from 1 January 2019; earlier renewals are refused | Law 7161 Art. 69(b), H 6 |
| Non-compete duration | at most 2 years unless special circumstances | Art. 445(1), TR 62 |

## Fork Register

### Fork F1 — Article 344(3): is an agreed increase still capped once five years have passed when nobody asks the court?

- **Text.** Art. 344(1): *"Tarafların yenilenen kira dönemlerinde uygulanacak kira bedeline ilişkin anlaşmaları, bir önceki kira yılında tüketici fiyat endeksindeki oniki aylık ortalamalara göre değişim oranını geçmemek koşuluyla geçerlidir. Bu kural, bir yıldan daha uzun süreli kira sözleşmelerinde de uygulanır."* (TR 30-33).
  Art. 344(2) uses the same words as a limit on the judge: *"… değişim oranını geçmemek koşuluyla hâkim tarafından … belirlenir"* (TR 34-37).
  Art. 344(3): *"Taraflarca bu konuda bir anlaşma yapılıp yapılmadığına bakılmaksızın, beş yıldan uzun süreli veya beş yıldan sonra yenilenen kira sözleşmelerinde ve bundan sonraki her beş yılın sonunda, yeni kira yılında uygulanacak kira bedeli, hâkim tarafından … hakkaniyete uygun biçimde belirlenir."* (TR 38-42).
  Temporary Arts. 1 and 2: the agreements of renewed periods are valid *"yüzde yirmi beşini geçmemek koşuluyla"*, also for leases longer than one year, and *"Bu fıkra hükmü, 344 üncü maddenin ikinci fıkrası uyarınca hâkim tarafından verilecek kararlar bakımından da uygulanır"* (TR 68-75 and TR 80-87).
- **Reading A (the other since 2026-12-22, and the default before; the reading of the contributor's first commit, whose test at that point expected the plain pointer).** Once five years have passed since the start of the lease ("beş yıldan sonra yenilenen", TR 39), and at the end of each five years after ("bundan sonraki her beş yılın sonunda", TR 39-40), the rent for the new year is the one the court fixes, whether or not the parties made an agreement ("bakılmaksızın", TR 38), so the answer is a pointer to the court and states no ceiling on an agreed figure.
  What licenses it: the words of 344(3) quoted above, which make the agreement beside the point; in 344(3) the CPI change, the condition of the property and comparable rents are things the judge takes into account ("göz önünde tutularak", TR 40-42), where 344(2) uses "geçmemek koşuluyla" for the CPI change (TR 36), so the third paragraph names no ceiling; and the last sentence of Temp. Arts. 1 and 2 extends the 25% to the judge under 344(2) and names no other paragraph.
  The contributor's comment on pull request #121 (2026-12-22) agrees with this reading for the case where a court is asked: in a rent-determination suit the court sets an equitable rent under 344(3) and is bound by neither the ceiling of 344(1) nor the 25%.
  The contributor cites Yargıtay 6. HD E. 2014/4518 K. 2015/27, Yargıtay 3. HD E. 2026/1213 K. 2026/1751 and Ankara BAM 15. HD E. 2024/2448 K. 2024/2670; decisions not read by us.
- **Reading B (the default since 2026-12-22, decided by Claude 2026-12-22, pending Meng's review, on the contributor's advice, citing Yargıtay 3. HD E. 2017/6550 K. 2018/7137; decisions not read by us).** Where nobody asks the court to fix the rent, an agreed increase is still capped by Art. 344(1) and, for a dwelling renewed inside the windows of Temp. Arts. 1 and 2, by the 25% or the CPI change if that is lower (Temp. Art. 1, TR 70-72; Temp. Art. 2, TR 82-84).
  What licenses it: 344(1) and the Temporary Articles say that agreements on the rent of renewed periods are valid only up to the ceiling, and say that this also applies to leases longer than one year, and the words of neither name an exception for a lease past its fifth year; 344(3) speaks of what the judge fixes and does not say that an agreement made without the court loses the ceiling.
  The contributor's view (their comment on pull request #121, 2026-12-22): completing five years does not by itself lift the statutory cap on a contractual renewal rate; where no rent-determination suit is brought, the ceiling still caps the agreed increase; and for a question that asks whether an agreed increase is valid when no court case has been filed, this reading is the better default.
  The decision they cite is Yargıtay 3. HD E. 2017/6550 K. 2018/7137; their reply on pull request #170 gives its official text, which we have not read (see "Their reply on pull request #170 (2026-12-22)").
  Law No. 7161 replaced the producer price index with the CPI from 1 January 2019 (H 2, H 6), and the 25% of Temporary Arts. 1 and 2 applies from 11 June 2022; open question 1 asks whether the ceiling binds in the same way there, and the contributor answers it in their reply on pull request #170 (see "Their reply on pull request #170 (2026-12-22)").
- **Words that bear on both.** The second sentence of 344(3), *"Her beş yıldan sonraki kira yılında bu biçimde belirlenen kira bedeli, önceki fıkralarda yer alan ilkelere göre değiştirilebilir"* (TR 42-43): the rent so fixed may be changed under the principles of the earlier paragraphs.
  The contributor reads it so that the ceiling applies again in the years after a court fix (the contributor's test with 1 year since the last fix); it says nothing directly about the time after five years when no court has fixed the rent.
- **Where the two readings give different answers.** For a rent not in foreign currency, at five years or more since the lease began or since the last court fix: Reading B (applied) gives the ceiling (the CPI figure, or 25 for a dwelling renewed from 11 June 2022 to 1 July 2024 when CPI is above 25) and says whether the agreed figure is above it; Reading A (named as the other) says only that the court fixes the rent and states no ceiling on an agreed figure.
  Example: a dwelling renewed on 1 March 2023, 6 years since the start, no court case, agreed 60%, CPI 70%: Reading B (applied), the ceiling is 25% and 60% is above it; Reading A (the other), the court fixes the rent.
- **Shape (decided by Claude 2026-12-22, pending Meng's review).** The answer carries both: the constructor `at 5 years or more the answer depends on the reading of Article 344(3): the ceiling still binds an agreed increase, or the court fixes the rent` has the reading applied, the other reading, the ceiling in percent on the reading applied and whether the agreed increase is above it.
  The text of the reading applied opens with a plain sentence, "If nobody has gone to court, the yearly cap still applies after five years, on the reading this encoding uses.", and then with the label "Ceiling reading" for Reading B; the other text opens with the label "Court reading" for Reading A.
  The constructor was renamed when the default changed, because its old name led with the court reading, which had become the other reading; the new name fits both (decided by Claude 2026-12-22, pending Meng's review; see R6).
  An extra input would have changed the exported question's signature and every call of it, including the contributor's tests.
  The default is Reading B since 2026-12-22 (decided by Claude 2026-12-22, pending Meng's review, on the contributor's advice); before that it was Reading A.
  The change made the two texts change places and renamed the two fields that hold the ceiling and the verdict, from "on the other reading" to "on the reading applied".
  The inputs of the question are the same, so a call still works, but the answer is not the same: both texts changed, and the ceiling and the verdict now belong to the reading applied.
  A caller that reads the two fields by name gets an error; a caller that reads them by position (a `CONSIDER ... WHEN` pattern, as the two helpers in `tr-6098-tests-review.l4` do) gets the changed meaning with no error.
- **Not settled.** The default follows the contributor's advice; the decisions that they cite under either reading were not read by us; whether a roofed workplace differs from a dwelling is open question 1, which the contributor answers in their reply on pull request #170: the temporary 25% covered dwellings only, and a roofed workplace stays under the ordinary CPI ceiling.
  The contributor found no published decision on the exact combination of a residential renewal after five years, no determination action and the temporary 25% ceiling, and would keep that qualification in these notes (see "Their reply on pull request #170 (2026-12-22)").
- **Looked in for other forks.** Each deposited paragraph (the coverage table), a reading of Arts. 88, 120, 342, 344, 346, 444-445 and Temp. Arts. 1 and 2 made from the deposit alone, and the contributor's tests.
  Two readings were found, F1 and F2.
  No other reading of the deposited text was found, apart from the point held (open question 4); the remaining points on this law concern the labels and gaps of the encoding, not a reading of the text, and are in Limits and Open questions.

### Fork F2 — Article 344(1): when an agreed increase is above the ceiling, is only the excess void?

- **Text.** Art. 344(1): agreements on the rent of renewed periods are valid *"… değişim oranını geçmemek koşuluyla geçerlidir"* (TR 31-32).
  Temporary Arts. 1 and 2, in their own sentence: *"Bu oranları geçecek şekilde yapılan sözleşmeler, fazla miktar yönünden geçersizdir"* (TR 73-74 and TR 85-86).
  Art. 344(2): if the parties made no agreement, the judge fixes the rent, at most the CPI change (TR 34-37).
- **Reading A (the default; the contributor's).** Only the excess is void: the agreement stands up to the ceiling.
  What licenses it: the Temporary Articles use the same condition ("geçmemek koşuluyla geçerlidir", TR 70-71, 82) and say in the next sentences that the contract is void as to the excess ("fazla miktar yönünden"), so the same condition in 344(1) can be read to have the same consequence.
- **Reading B (the other; Commons', decided by Claude 2026-12-22, pending Meng's review).** An agreement above the CPI figure does not meet the condition on which 344(1) makes it valid, so it is not valid as a whole, and the rent is as if nothing had been agreed: the judge fixes it under 344(2), at most the CPI change.
  What licenses it: 344(1) states a condition of validity and nothing about the excess; the words "fazla miktar yönünden geçersizdir" appear only in the Temporary Articles (TR 73-74, 85-86), so the text of 344(1) does not itself limit the invalidity to the excess.
- **Where the two readings give different answers.** For an agreed increase above the ceiling that the Temporary Articles' own sentence does not reach: a dwelling renewed outside 11 June 2022 to 1 July 2024, and a roofed workplace on any date.
  Both readings say that the agreed figure is above the ceiling and give the same ceiling; they differ in what follows (the excess is void and the rest stands, or the agreement falls and the court fixes the rent).
  The answer `exceeds statutory rent cap: excess is void` OF ceiling is Reading A there.
  For a dwelling renewed inside the windows the Temporary Articles say that only the excess is void, so there is no fork.
- **Shape (decided by Claude 2026-12-22, pending Meng's review).** The answer label is the contributor's and was not changed; the `@desc` of the input `agreed increase percent` says that "the excess is void" is the Temporary Articles' consequence for a dwelling in their windows and, for any other renewal, the contributor's reading of 344(1).
  From five years on, for a rent not in foreign currency, the answer is the one of Fork F1: it applies the ceiling and says whether the agreed figure is above it, and it states no consequence, so no "excess is void" sentence is given there and Fork F2 does not show in the answer.
  A nested answer like Fork F1's would name the reading in the answer itself; the only assertion outside the windows that would change is one added on review (the 4-year case in `tr-6098-tests-review.l4`).
- **The contributor's view (their comment on pull request #121, 2026-12-22).** They describe Reading A, that only the excess is void and the rent rises up to the ceiling, as settled under Art. 27(2) of the Code and the case law of the Court of Cassation, and hold that Reading B should not be weighted equally.
  They cite Art. 27(2) of the Code, Yargıtay 3. HD E. 2017/4999 K. 2019/307, Yargıtay 3. HD E. 2024/1083 K. 2025/1439, Yargıtay 12. HD E. 2024/5987 K. 2024/7709, and Yargıtay Hukuk Genel Kurulu E. 2025/502 K. 2026/15 (cited for the public-order character of the cap); decisions not read by us.
  The default already is Reading A, so no answer was changed.
  Facts for the reader: Art. 27(2) is not deposited and was not read by us; and the deposited Art. 344(1) has no sentence that says that only the excess is void (that sentence is in the Temporary Articles, TR 73-74 and 85-86, which is what licenses Reading A above).
- **Not settled.** No Turkish court decision or commentary was checked for this fork, and nobody has reviewed it as a whole.

## Decisions made on review (decided by Claude 2026-12-22, pending Meng's review)

- **R1. Shape of Fork F1:** one new answer constructor carrying both readings (above); Reading A was its default until 2026-12-22 and Reading B is since (R6).
- **R2. Fork F1 is not shown for a rent in foreign currency.** Past five years such a rent keeps the plain pointer to the court: Art. 344(4) says only that the third paragraph applies (TR 48-49), and whether any CPI ceiling bears on a rent in foreign currency is a different question (open question 3).
  Fork F1 is shown for both lease kinds (dwelling and roofed workplace), because the words that license each reading (344(1) and 344(3)) are not limited to dwellings; the 25% applies to dwellings only, as the Temporary Articles say.
- **R3. The coverage dispositions** above (which paragraphs are `deferred` and which `out-of-scope`).
- **R4. One contributor test edited:** see "Changes made on review", item 1.
- **R5. Shape of Fork F2:** the register and a sentence in the `@desc` of `agreed increase percent`; the contributor's answer label is unchanged.
- **R6. Default of Fork F1:** Reading B, that the ceiling still binds an agreed increase when nobody asks the court, on the contributor's advice (their comment on pull request #121, 2026-12-22); Reading A stays in the register and is named in the answer as the other reading.
  The answer constructor was renamed from `at 5-year cycle court determines equitable rent under Article 344(3), and whether an agreed increase is still capped depends on the reading` to `at 5 years or more the answer depends on the reading of Article 344(3): the ceiling still binds an agreed increase, or the court fixes the rent`, because the old name led with the reading that is no longer the default and the answer carries both texts (decided by Claude 2026-12-22, pending Meng's review).
  A caller that matches on the old name gets an error; the plain pointer for a rent in foreign currency keeps its name.
- **R7. Fork F2:** no change of default; the contributor's view and sources are recorded in the register.

## Checks

Measured on 2026-12-22 on the final tree, with `check.sh` as deposited in this folder (it does not read `L4_TARGET`; it was run with `L4_MAIN` set, so no download was made).
The figures below were measured again on 2026-12-22, on the tree that holds the corrections listed under "Corrected after the contributor's second comment".
Three builds of `l4` ran the modules: an unstable build (`l4 --version` prints `dev`; the binary file is dated 18 December 2026), an unmerged build of the next unstable (also `dev`; its file is dated 22 December 2026), and the main release `1.7.119 (main, 48f25ea, 2026-12-20)`, which `check.sh` uses as the comparison.

- Unstable build against main 1.7.119: **5 modules; 0 errors; 82 assertions satisfied (35 in `tr-6098-tests.l4`, 47 in `tr-6098-tests-review.l4`), 0 failed, 0 refused; every module has the same four counts on main; exit 0.**
- The unmerged next-unstable build against main 1.7.119: the same counts, exit 0.
- The answers to the first 17 questions of `tr-6098-tests-review.l4`, printed with `#EVAL` on the three builds, were identical when they were added; the 30 added since are asserted on all three builds by `check.sh`, with the same counts.
- `srcrefs.py check --strict --refs ../../registers/source-bundle/tr-6098-tr.txt *.l4`, and the same without `--strict`: 62 `src:` lines, 12 runs, 6 locators, 0 problems (it was 36 lines and 6 runs before the review and 56 lines and 11 runs before the corrections to the points the contributor commented on; the new lines quote Art. 344(4) above the assertions added then).
  `srcrefs.py` is not in this folder; the copy under `.claude/skills/encoding-a-subject/assets/` was used.
- `expected_failed` in `check.sh` is empty: no assertion is meant to fail.
- Not checked: `#TRACE` output (the encoding has none); any build other than these three; the encoding on Legalese Cloud or in the web form (the new answer is a constructor with text and number fields, and how a form shows it was not looked at); and the answers themselves against Turkish law, which nobody has reviewed as a whole.

## Changes made on review (2026-12-22)

The changes are commits on top of the contributor's commit (`303303fd6`); `git log` on this folder lists them, and each commit message says what it changes.
"Old" is the contributor's answer and "new" is the answer now, of the seat questions.

1. *Article 344(3) once five years have passed: the answer names both readings* (Fork F1).
   Commit subject: `tr/obligations-code-6098-2011: once five years have passed, name the two readings of Article 344(3) and give the ceiling the other reading would apply (Fork F1)`.
   Old: a dwelling renewed on 1 March 2023, 6 years since the start, no court case, agreed 60%, CPI 70%, answered `at 5-year cycle court determines equitable rent under Article 344(3)` and nothing about a ceiling.
   New: the same pointer, as the constructor with the reading applied, the other reading, the ceiling 25 and "above it" (TRUE).
   A rent in foreign currency past five years still gets the plain pointer.
   Contributor's test edited: `tr-6098-tests.l4`, the assertion for a dwelling renewed on 1 January 2025 with 5 years, agreed 40, CPI 50, expected the plain pointer; it now expects the pointer with the two readings (ceiling 50, not above it).
   The default was still the contributor's reading at that point; the answer added the other reading and its ceiling.
   The default changed on 2026-12-22 after the contributor's second comment: see item 7 of "Corrected after the contributor's second comment".
   New: `tr-6098-tests-review.l4` (17 assertions; 12 failed before the change, 5 passed before and after as controls), the `@desc` of the `years` input in the seat, and the answer constructor in the domain module.
2. *`NOTES.md` and `encoding.json`.*
   `NOTES.md` has one row for each paragraph in the coverage table, the method, the answer table, the fork register, the decisions, one `Checks` section, the limits and the open questions.
   `encoding.json` has a `scope` that says only what is encoded, the new test module and measured counts.
   Old `scope` said "Articles 88, 120(1)-(2)"; new: 88(2) and 120(2), because the first paragraph of each (the rate that applies when none is agreed) is not computed.
   Commit subject: `tr/obligations-code-6098-2011: notes for the review: coverage by paragraph, fork register, answer table, decisions, checks, open questions`.
3. *Corrections to items 1 and 2.* None of the following changes an answer or an assertion; each is its own commit, and every subject begins `tr/obligations-code-6098-2011: `.
   - Wording of Art. 344(3): the answer text, a domain comment, the test section title and comments and NOTES said the second reading appears "from the fifth year" and spoke of "years six to nine"; the article says "beş yıldan sonra" and the rule fires at 5 years or more since the start or the last court fix, at every larger value.
     Old: "from the fifth year". New: "once five years have passed", and "6 years since the start" for the example.
     Subject: `Article 344(3) applies once five years have passed, not "from the fifth year"`.
   - The other reading's text said "the 25%"; it is the 25% or the CPI change if that is lower (the ceiling field already said so).
     Subject: `the other reading's text says "the 25% or the CPI change if that is lower"`.
   - Fork F2, "the excess is void" under Art. 344(1) outside the Temporary Articles' windows: a reading, now registered, with a sentence in the `@desc` of `agreed increase percent`; the answer label (the contributor's) is unchanged.
     Old: the label and a test comment gave it as the article's consequence. New: Fork F2, decision R5, open question 6.
     Subject: `record "the excess is void" under Article 344(1) as a reading, Fork F2, and say so in the input's description`.
   - The coverage row for Art. 445(1) said "three inputs" cover place, time and kind of work; they cover place, kind of work and economic future, and none asks about the limit in time (now a Limit).
     Subject: `the coverage row for Article 445(1) says which limits the three inputs cover, and a limit says that time is not asked`.
   - The test comment on foreign-currency rent past five years now says that leaving out the readings is decision R2, not a consequence of the law.
     Subject: `the test comment on foreign-currency rent past five years says that leaving out the readings is decision R2`.
   - The quotation above the rent rule now includes src:43 and src:47-49 (srcrefs: 56 `src:` lines, was 52).
     Subject: `quote the rest of Article 344(3) and the whole of 344(4) above the rent rule`.
   - The rows for the amending laws say "encoded (through the rent rule)", because they have no `@ref` of their own.
     Subject: `the coverage rows for the amending laws say that they are encoded through the rent rule`.
   - Three wordings in NOTES: a lower agreed rent is valid on 344(1)'s words and refusing it is a Limit; "Scope" says that the contributor had named 445(2) as out of scope; "Checks" names the builds as facts.
     Subjects: `NOTES says that a lower agreed rent is valid on Article 344(1)'s words and that refusing it is a Limit`, `NOTES Scope says that the contributor named the judge's reduction under Article 445(2) as out of scope` and `NOTES Checks names the builds as facts`.
   - Wording only: the comments in the `.l4` files and the text of this file say what each point is, without naming the step of the review that raised it; the subjects quoted in this section are copied from the commit list.
     Subjects: `comments in the .l4 files no longer name the review that added them`, `NOTES says what each point is and no longer which step raised it` and `NOTES quotes the commit subjects word for word`.

## Corrected after the contributor's second comment

The contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), commented on this encoding on pull request #121 on 2026-12-22.
This section lists what was corrected because of that comment: what each text said, what it says now, who wrote the earlier text, and whether the contributor pointed it out.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.
Nothing here says that the contributor has approved these files.
The choices marked "decided by Claude 2026-12-22, pending Meng's review" are Commons' own.
Items 7 and 8 are the two forks of the fork register on which the comment advised.
Commit subjects begin `tr/obligations-code-6098-2011: `.

1. **A negative CPI figure was refused for a rent in foreign currency.**
   Old: the rent question answered `invalid negative input` whenever the CPI figure was below 0, whatever the kind of rent.
   A rent in foreign currency, 3 years, agreed 0 and CPI -1 was refused, although no answer for such a rent reads the CPI figure (with CPI 50 the same inputs answer `valid rent increase` OF 0, as `tr-6098-tests.l4` asserts).
   New: the CPI figure is refused for being negative only for a rent not in foreign currency, where the ceiling is built from it.
   The same inputs now answer `valid rent increase` OF 0; with agreed 5 the freeze; with Article 138 invoked the reserved answer; at 6 years the plain pointer to the court; and a renewal before 2019 gets the out-of-scope answer.
   The refusal of a negative agreed increase and of a negative number of years is unchanged for both kinds of rent, and a rent not in foreign currency still refuses a negative CPI figure, before and after five years and before 2019.
   The words and the answers: Article 344(4), TR 44-49, allows no change to a rent in foreign currency for five years, whatever the CPI figure, and then applies the third paragraph, where the judge weighs the CPI change among other things (TR 40-42).
   The answers of the encoding for such a rent are a figure of 0, the freeze, the reserved hardship answer and, from five years on, the pointer to the court; none of them computes anything from the CPI figure, so none reads it.
   Whether a CPI ceiling bears on such a rent after five years is open question 3.
   Who wrote it: the guard was in the contributor's first commit (`303303fd6`, found with `git log -S`), and the later changes to this folder kept it.
   Pointed out by the contributor: yes (their point 5: the guard runs before the foreign-currency branch).
   The exported question has the same inputs; 14 assertions were added to `tr-6098-tests-review.l4`, of which 5 failed before the change; no existing assertion changed.
   Six more were added afterwards, for a rent in foreign currency at 4.99 years and at exactly 5 years on both lease kinds; they passed before and after.

2. **The answer `valid non-compete clause` did not say that the judge may still limit a ban of two years or less.**
   Old: the `@desc` of the input `agreed duration years` read "Agreed duration of the non-compete in years."; the Limits named the judge's power as missing from the label of the duration answer only, and the coverage row for Art. 445(2) said that the answers for an excessive limit name it in their label.
   New: the `@desc` says that `valid non-compete clause` does not say that the judge may limit the ban under Art. 445(2), and that a ban of two years or less is not for that reason out of the judge's reach; the Limits and the coverage row say the same.
   No answer, assertion or signature changed, and no test was needed.
   The words that decide it: Art. 445(1), TR 62 ("yer, zaman ve işlerin türü bakımından uygun olmayan sınırlamalar": limits unsuitable in place, time and kind of work) and Art. 445(2), TR 63 ("kapsamı veya süresi bakımından sınırlayabilir": may limit in scope or duration).
   The choice of route is decided by Claude 2026-12-22, pending Meng's review: the note is in the input's description and in NOTES, not in the answer.
   A new answer for a short ban, or a note carried by `valid non-compete clause`, would change the answers that the contributor's assertions at `tr-6098-tests.l4` lines 53 and 55 expect (2 years, and 3 years with special circumstances: the plain `valid non-compete clause`), and the judge's power in TR 63 is not tied to the length of the ban.
   Who wrote it: the answer and the `@desc` were in the contributor's first commit (`303303fd6`); the Limits entry and the coverage row, which named the gap for the other labels only, are Commons' notes (`62988b4de`).
   Pointed out by the contributor: yes (their point 4: a ban shorter than two years can also be excessive in duration, and the judge may limit it under Art. 445(2)).

3. **A test comment called the renewal one year after a court fix "year 6"; it is the renewal that starts lease year 7.**
   Old: the comment above the assertion with 1 year since the last 5-year fix (`tr-6098-tests.l4`, line 33) read "Year 6 after a year-5 judicial rent fix".
   New: it reads "The renewal that starts lease year 7, one year after a judicial rent fix for year 6".
   The court fixes the rent for the new lease year that follows five years (Art. 344(3), TR 38-40), the input counts from that fix (its `@desc` says that it resets to 0 at a 5-year determination), so 1 year since the fix is the renewal after the year for which the rent was fixed.
   A comment only: the assertion, its inputs and its answer are unchanged.
   Who wrote it: the contributor's first commit (`303303fd6`).
   Pointed out by the contributor: yes (their point 5).

4. **The deposit note said "second sentence" of Art. 344(2); the paragraph is one sentence.**
   Old: the note on the blank line at `tr-6098-tr.txt` line 35 said that it is "in the middle of the second sentence of Art. 344(2)".
   New: it says "the one sentence of Art. 344(2)".
   Lines 34-37 of the deposit are one sentence (the only full stop is at the end of line 37), and the blank line is inside it.
   Only the wording of the note changed.
   Who wrote it: Commons' notes (`62988b4de`), not the contributor.
   Pointed out by the contributor: yes (their point 5).

5. **The notes called Decree No. 32 a Presidential Decree.**
   Old: the list "Before trusting this encoding" said "Presidential Decree No. 32 FX lease restrictions under Law No. 1567", and the next sentence said "the Presidential Decree".
   New: the list says "Decree No. 32" and the next sentence names it as "Decree No. 32"; a sentence adds that the contributor writes that it is a Council of Ministers Decree, amended by Presidential Decree No. 85, and that this has not been checked on an official page.
   Neither decree is deposited, so the deposit cannot settle it.
   Only the wording of the notes changed.
   Who wrote it: the contributor's own list, in the notes of their first commit (`303303fd6`), kept as written when the review wrote the notes (`62988b4de`).
   Pointed out by the contributor: yes (their point 5).
   Their reply on pull request #170 later gave the official pages for these decisions; we have not read them (see "Their reply on pull request #170 (2026-12-22)").

6. **The coverage row for Law 7161 Art. 69 named only Art. 56 for limb (b).**
   Old: the row said that limb (b) puts Art. 56 in force from 1 January 2019.
   New: the row also says that limb (b) names Art. 59 beside Art. 56, and that the text of Art. 59 is not deposited, so what it does is not known here.
   Nothing in the encoding changed: the date 2019-01-01 is the one that H 6 gives, and the answers do not read Art. 59.
   Who wrote it: Commons' notes (`62988b4de`).
   Pointed out by the contributor: yes (their point 4 names Arts. 59 and 69(b) of Law 7161 for the date of 1 January 2019).

7. **Fork F1: the default reading is now that the ceiling still binds an agreed increase when nobody asks the court.**
   Old: for a rent not in foreign currency, from five years on, the answer applied the reading that the court fixes the rent (Reading A) and named the reading that the ceiling still binds as the other one, with the ceiling and the verdict of that other reading.
   New: it applies the reading that the ceiling still binds (Reading B) and names the court reading as the other one; the two texts changed places, and the ceiling and the verdict now belong to the reading applied.
   Example: a dwelling renewed on 1 January 2025, 5 years since the start, agreed 40, CPI 50: the ceiling is 50 and the agreed 40 is not above it, as before; the answer now says that this is the reading applied (the text opens "If nobody has gone to court, the yearly cap still applies after five years, on the reading this encoding uses. Ceiling reading").
   The two fields that hold the ceiling and the verdict were renamed from "on the other reading" to "on the reading applied".
   The inputs of the question are the same, so a call with the old number of inputs still works, but for a rent not in foreign currency at five years or more the answer is not the same: both texts changed, and the ceiling and the verdict now belong to the reading applied.
   A caller that reads the two fields by name gets an error; a caller that reads them by position (a `CONSIDER ... WHEN` pattern, as the two helpers in `tr-6098-tests-review.l4` do) gets the changed meaning with no error.
   A rent in foreign currency still gets the plain pointer to the court, and a rent under five years the plain verdict.
   The choice is decided by Claude 2026-12-22, pending Meng's review, on the contributor's advice, citing Yargıtay 3. HD E. 2017/6550 K. 2018/7137; decisions not read by us.
   Who wrote the earlier text: the default was the reading of the contributor's first commit (its test expected the plain pointer), kept as the default by the first review of this folder (commit `33210fd66`, which added the two readings).
   Pointed out by the contributor: yes (their comment on pull request #121, 2026-12-22, point 1): they separate a rent-determination suit, where the court sets the rent under Art. 344(3) and neither ceiling binds it, from an ordinary renewal with no suit, where the ceiling still binds an agreed increase, and they advise the second as the default for a question about an agreed increase.
   Changed: the default and the texts of the answer.
   Recorded: both readings, their sources and their view in Fork F1 of the fork register; their further suggestion, a separate question or an input for a court's determination, is under "Open work pointed out by the contributor" and is not built.

8. **Fork F2: recorded, not changed.**
   The answer `exceeds statutory rent cap: excess is void` OF ceiling is Reading A, the default, and the contributor's view agrees with it; no answer, input, test or count changed.
   Who wrote the earlier text: the label is the contributor's first commit (`303303fd6`); the fork register entry is from the first review of this folder (commit `259572d6c`).
   Pointed out by the contributor: yes (their comment on pull request #121, 2026-12-22, point 2): that only the excess is void, as settled under Art. 27(2) of the Code and the case law, and that Reading B should not be weighted equally.
   Recorded: their view, the provisions and decisions they cite (decisions not read by us) and two facts about the text, in Fork F2 of the fork register; decision R7; and a question for them in open question 6.

### Their reply on pull request #170 (2026-12-22)

They agree with Reading B as the default of F1, including for residential renewals inside both 25% windows, and say they have no objection to the pull request being merged as it stands.
We have not read the decisions or the provisions they give, and nothing in the rules or the tests changed for this reply: this entry records what they say.

- **The five-year question (F1).**
  For a Turkish lira lease with an existing contractual increase clause, completing five years does not by itself release the clause from the statutory ceiling; if neither party seeks a judicial determination of the rent under Art. 344(3), the contractual increase stays within the ceiling that applies.
  The same holds for the two temporary residential provisions: Temporary Article 1 (Law No. 7409, Arts. 4 and 5; renewals from 11 June 2022 to 1 July 2023 inclusive) and Temporary Article 2 (Law No. 7456, Art. 23; renewals from 2 July 2023 to 1 July 2024 inclusive).
  Their links: Law No. 7409, Arts. 4 and 5, in the Official Gazette (https://www.resmigazete.gov.tr/eskiler/2022/06/20220611-1.htm); Law No. 7456, Art. 23, in the Official Gazette (https://www.resmigazete.gov.tr/eskiler/2023/07/20230715-2.htm); and the text of Law No. 6098 for Art. 345 (https://www.mevzuat.gov.tr/MevzuatMetin/1.5.6098.pdf).
  They say both invalidate only the excess and keep the lower CPI figure where the twelve-month average CPI change is below 25%, and neither makes an exception for a lease that has completed five years.
  Their final sentences extend the ceiling to a judicial determination under Art. 344(2) and not to one under Art. 344(3); a court under Art. 344(3) weighs CPI, the condition of the property and comparable rents, and neither the ordinary CPI ceiling nor the temporary 25% ceiling limits it; Art. 345 says when the figure takes effect.
  For roofed workplaces the same distinction applies, but the temporary 25% provisions covered residential leases only.
  They agree with the example of a dwelling renewed on 1 March 2023, six years after commencement, with an agreed increase of 60% and a CPI figure of 70%: the ceiling is 25% and the agreed increase exceeds it.
  Whether the ceiling also governs a separate rent agreement made later in the lease is debated in the literature (Özen, pp. 2038-2040), and they keep that question apart.
  Recorded here, because they suggest it: from five years on the answer gives the ceiling and does not say what follows if it is exceeded; on Reading B the consequence is the same as before five years, that only the excess is void.
- **Decisions they give for it** (all on the portal of the Ministry of Justice): 3rd Civil Chamber, E. 2017/6550, K. 2018/7137 (https://mevzuat.adalet.gov.tr/ictihat/430108600), which directed that rent be calculated under the contractual clause subject to the ceiling of Art. 344 for periods after 1 July 2012, all after the fifth year, with no determination action brought, and applied the former producer price index ceiling without discussing the five-year point; 12th Civil Chamber, E. 2022/12967, K. 2023/521, 26 January 2023 (https://mevzuat.adalet.gov.tr/ictihat/887379500); 3rd Civil Chamber, E. 2024/1143, K. 2024/2911, 9 October 2024 (https://mevzuat.adalet.gov.tr/ictihat/1091640200), a residential lease from 29 August 2017 whose sixth year began inside the first 25% window, which treated the clause as binding subject to the CPI limit, did not mention Temporary Article 1 and was quashed in the interest of the law, so they cite it for the survival of the ceiling after five years and not for the 25% figure; and the General Assembly of Civil Chambers, E. 2025/502, K. 2026/15, 21 January 2026, by majority (https://mevzuat.adalet.gov.tr/ictihat/1225412500), which describes Temporary Articles 1 and 2 as replacing the CPI limit with a fixed 25% limit for residential renewals.
  They found no published decision on the exact combination of a residential renewal after five years, no determination action and the temporary 25% ceiling; their answer on it follows from the wording and the distinction above, and they would keep that qualification in these notes.
- **F2 and open question 6.**
  They would keep Reading A as the default, on 3rd Civil Chamber, E. 2024/1083, K. 2025/1439, 10 March 2025 (https://mevzuat.adalet.gov.tr/ictihat/1155501400), and E. 2017/4999, K. 2019/307, 21 January 2019 (https://mevzuat.adalet.gov.tr/ictihat/483408800), with E. 2026/1213, K. 2026/1751, 30 March 2026 (https://mevzuat.adalet.gov.tr/ictihat/1219023400) and the 12th Civil Chamber, E. 2024/5987, K. 2024/7709, 25 September 2024 (https://mevzuat.adalet.gov.tr/ictihat/1106875800) as illustrations.
  They caution that the 2025 and 2026 decisions describe the CPI limit while explaining when a court may go beyond it, and that none says an agreed increase is free of the ceiling after five years if no action is brought.
  Their account of the reasoning: the statute limits the enforceable extent of the agreed increase, and the literature calls the result modified partial invalidity, the statutory maximum taking the place of the excessive rate by operation of law (Burak Özen, https://dergipark.org.tr/en/download/article-file/372918, pp. 2037-2038 and 2041).
- **The corrections in #160.**
  They confirm the six, and add for the last that Law No. 7161, Arts. 56, 59 and 69(b) (https://resmigazete.gov.tr/eskiler/2019/01/20190118-1.htm) confirm the effective date of 1 January 2019, and that Art. 59 added a paragraph to Provisional Article 2 of Law No. 6217, which makes the CPI provision apply on renewal to the workplace leases covered by the earlier postponement as well as to other existing leases.
  For the fifth correction (Decree No. 32 in these notes) they give the official pages.
  Decision No. 32 was adopted by the Council of Ministers under Decision No. 89/14391 of 7 August 1989 (https://mevzuat.gov.tr/MevzuatMetin/20.5.8914391.pdf).
  Presidential Decision No. 85 of 12 September 2018 added Art. 4(g) and Provisional Art. 8 (https://www.resmigazete.gov.tr/eskiler/2018/09/20180913-7.pdf).
  Communiqué No. 2018-32/52 amended Art. 8 of Communiqué No. 2008-32/34 (https://resmigazete.gov.tr/eskiler/2018/11/20181116-8.htm).
  We have not read these pages.
  They say that if the point held in open question 4 concerns merchant and legal-person tenants, Provisional Article 2 is probably the text to deposit; it is not deposited here.

## Open work pointed out by the contributor

The contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), pointed out the three items below in their comment on pull request #121 on 2026-12-22.
None of them is built.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.

- **A court's determination as a question of its own.**
  The contributor suggests that a court's determination of the rent under Art. 344(3) be modelled as a separate question or as an explicit input, apart from the question about an agreed increase (their point 1, last sentence).
  Not built: an input would be a new parameter of the exported rent question and would change every call of it, and a separate question is new scope; the encoding applies the ceiling and names the court reading as the other reading in the answer (Fork F1), except for a rent in foreign currency, which gets the plain pointer to the court.
  Pointed out by the contributor.
- **The source of the rates in Arts. 88(1) and 120(1).**
  The contributor writes that, for debts that are not commercial, the statutory and default rates which those paragraphs refer to come from Law No. 3095 Arts. 1-2 (their point 3).
  Not built: the questions take the statutory rate as an input, and Law No. 3095 is not deposited and was not checked; if it were deposited, the description of the input `statutory annual rate percent` could cite it.
  Pointed out by the contributor.
- **The ban on foreign-currency contracts before Art. 344(4).**
  The contributor writes that a lease in foreign currency is first subject to the ban on such contracts and its exceptions, in Council of Ministers Decree No. 32 Art. 4(g) as amended by Presidential Decree No. 85 and in Art. 8 of the implementing Communique (their point 4, on foreign-currency leases).
  Not built: neither text is deposited and neither was checked; of the answers for a rent in foreign currency, the freeze and the hardship answer name Law No. 1567 as reserved and the other two do not mention it (Limits).
  Pointed out by the contributor.

## Limits

- **Only the rent question takes a date.** The other questions (Arts. 88, 120, 342, 346, 444-445) apply the text as deposited (retrieved 2026-12-20), and no earlier or later text of those articles is deposited.
- **A rent reduction cannot be asked (a Limit).** An agreed increase below 0 answers `invalid negative input`, yet a lower agreed rent does not exceed the CPI figure, so on the words of 344(1) ("geçmemek koşuluyla geçerlidir") such an agreement is valid; the question refuses the input instead of giving that verdict. Not changed on review.
- **The edge of the CPI regime.** The contributor tests a renewal in 2017 only; the tests in `tr-6098-tests-review.l4` add 31 December 2018 and 1 January 2019, at six years since the start, so the edge is tested on both sides only in the fork branch.
- **No input asks whether the limit in time is unsuitable.** Art. 445(1) names place, time and kind of work ("yer, zaman ve işlerin türü", TR 62); the question has an input for place, one for kind of work and one for economic future. A ban of two years or less that is unsuitable in time can be reached only through the economic-future input.
- **The label of an excessive limit** (`excessive non-compete limitation (subject to judicial reduction or invalidity under Article 445)`) says "invalidity"; Art. 445(2) in the deposit says only that the judge may limit the ban ("sınırlayabilir", TR 63).
  The duration answer (`duration exceeds 2-year cap without special circumstances (Article 445)`) does not name the judge's power, though the other three do.
  Neither label was changed on review.
  The answer `valid non-compete clause` does not name the judge's power either, and it is given for a ban of two years or less and for a longer ban with special circumstances: Article 445(1) bars limits unsuitable in time as well as a duration over two years (TR 62), and Article 445(2) lets the judge limit an excessive ban in scope or duration (TR 63), so a ban of two years or less can also be limited.
  The `@desc` of `agreed duration years` in the seat now says this; the answer is unchanged (see "Corrected after the contributor's second comment", item 2).
- **Arts. 88 and 120 take the statutory rate from the caller** and cannot be asked when no rate is agreed (coverage rows 88(1), 120(1), 120(3)).
- **Commercial dealings.** The questions say "non-commercial contract" for interest; the Commercial Code is not deposited and the claim was not checked.
- **Law 1567 and Art. 138** are reserved in the answers and not deposited; the encoding does not say what they allow.
- **The `@ref` of the rent rule** reads `src:30-84`; the quotation above it covers lines 30-33, 38-49, 68-72 and 80-84 only, so the locator spans lines of Arts. 346 to 445 (51-63) and others that the rule does not cite.
- **Transitional provisions outside the deposit were not checked.**
  The rent answers apply the articles deposited here and the Temporary Articles 1 and 2; transitional provisions of other laws are not deposited and were not read, so the rent answers may not hold for every kind of tenant.

## Deposit artefacts

Recorded, not edited: a deposit stays exactly as fetched.

- `tr-6098-tr.txt` line 35 is a blank line in the middle of the one sentence of Art. 344(2) ("… bir önceki kira yılının" on line 34, "tüketici fiyat endeksindeki …" on line 36).
  `srcrefs.py` counts raw lines and leaves blank lines out of a quotation, so locators are not affected.
- The deposit prints no paragraph numbers (see Method).

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-6098-historical-tr.txt`: Law No. 7161 Arts. 56 and 69 (the CPI replaces the producer price index from 1 January 2019), Law No. 7409 Arts. 4 and 5 (Temporary Art. 1), and Law No. 7456 Arts. 23 and 30 (Temporary Art. 2).
The coverage table has one row for each.

## Open questions

Questions about how the encoding is built, for someone who knows Turkish obligations law or maintains this encoding; the readings of the law are in the fork register.

1. **Fork F1.** The default applies the reading that, once five years have passed, the ceiling of Art. 344(1) (and the 25% of the Temporary Articles) still binds an agreed increase when nobody asks the court, on the contributor's advice, citing Yargıtay 3. HD E. 2017/6550 K. 2018/7137, which we have not read.
   Does the ceiling bind in the same way for a dwelling renewed inside the 25% windows of 2022 to 2024?
   Is the answer different for a roofed workplace and for a dwelling?
   Answered by the contributor in their reply on pull request #170 (2026-12-22): they agree that the ceiling binds in the same way for a dwelling renewed inside both 25% windows, and say that the temporary 25% covered residential leases only, so a roofed workplace stayed under the ordinary CPI ceiling during those windows.
   They found no published decision on the exact combination; see "Their reply on pull request #170 (2026-12-22)".
2. **Exactly five years.** The encoding treats a lease with exactly five years since the start as "beş yıldan sonra yenilenen" (344(3)): the rule is `AT LEAST 5` and the contributor's test asserts it; the contributor's notes do not discuss the edge.
3. **Foreign-currency rent after five years.** The answer is the plain pointer to the court under 344(4); does the ceiling of 344(1) or the 25% bear on an agreed figure there, and in which currency would a CPI figure be entered?
4. **A point held.** The review found a point about a tenant's status under a transitional law; it is not encoded and nothing about it is stated here, because its text is not in the deposit.
   It is held until the text is deposited.
5. **Gaps marked `deferred`:** 120(3), 342(2), 342(3) and 344(2).
   Which of them should be encoded before the encoding is used?
6. **Fork F2.** When an agreed increase is above the ceiling of Art. 344(1) outside the Temporary Articles' windows, is only the excess void, or the whole agreement?
   The contributor holds that only the excess is void, citing Art. 27(2) and four decisions that we have not read.
   Which of those decisions states that where Art. 344(1) alone is the ground, outside the Temporary Articles' windows, and on what reasoning does the rent then rise to the ceiling and not fall to what the court fixes?
   Answered by the contributor in their reply on pull request #170 (2026-12-22): they give 3rd Civil Chamber E. 2024/1083, K. 2025/1439, which states the rule, and E. 2017/4999, K. 2019/307, which applies it, as the direct authorities, and for the reasoning the account of modified partial invalidity in Özen, pp. 2037-2038 and 2041.
   We have not read them; see "Their reply on pull request #170 (2026-12-22)".

## Before trusting this encoding

Nobody has reviewed the encoding or this review as a whole (HG1 and HG2 are not sought: see `encoding.json`).
The contributor's own list of what an independent practitioner review would need, kept as written except that the word "Presidential" before "Decree No. 32" is dropped (see "Corrected after the contributor's second comment", item 5): independent Turkish civil/obligations practitioner review (HG1), commercial-rate exceptions (Turkish Commercial Code Art. 8), general limitation periods (Arts. 146-147), and Decree No. 32 FX lease restrictions under Law No. 1567.
The Commercial Code, Arts. 146-147 and Decree No. 32 are not deposited and were not checked on review.
The contributor writes that Decree No. 32 is a Council of Ministers Decree, amended by Presidential Decree No. 85; we have not checked this on an official page.
Their reply on pull request #170 gives the official pages (see "Their reply on pull request #170 (2026-12-22)"), which we have not read.

The contributor's note on renewals, kept: renewals before `2019-01-01` were governed by the 12-month PPI (*ÜFE*) index prior to Law No. 7161 and are explicitly refused as out of scope.
