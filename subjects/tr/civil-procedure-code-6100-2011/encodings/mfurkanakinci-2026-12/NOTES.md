# Notes — Turkish Code of Civil Procedure (Law No. 6100 / HMK)

## About this review (2026-12-22)

The contributor `mfurkanakinci` made this encoding.
It was reviewed for Commons on 2026-12-22 with the help of Claude, an AI model, and **nobody has reviewed the encoding or the review as a whole**: every reading of Turkish law in the fork register and in the open questions below is a question for a lawyer, not a ruling.
The review's changes sit on top of the contributor's own commit as separate commits, so that their commit and authorship stay.
The review changed these notes and `encoding.json`, and also some rules, descriptions and tests (three of the contributor's assertions in their expected value: the increase in a suit filed before Law No. 7589, the waiver, and the pre-2015 assertion, whose reason and then whose answer changed (Fork F4); and the calls of one question, by one argument added and later removed).
The section "Changes made on review" lists every change, the section "Corrected after the contributor's second comment" lists the corrections that followed, and the section "Readings pointed out by the contributor" lists what was changed or recorded for the contributor's comments on the forks.
The deposited statute text is the contributor's, exactly as fetched; nothing under `../../registers/` was changed.

## Source text

Two files are deposited in `../../registers/source-bundle/`.
Line numbers in this file are lines of these files: `T:N` is line N of `tr-6100-tr.txt`, and `H:N` is line N of `tr-6100-historical-tr.txt`.

- `tr-6100-tr.txt` (52 lines): the consolidated extract of Articles 107, 109, 176, 177, 345 and 361 from Mevzuat Bilgi Sistemi, retrieved on 2026-12-20.
- `tr-6100-historical-tr.txt` (50 lines): the original 2011 text of Arts. 93, 107, 109 and 448, and extracts of Law No. 6644 (Arts. 4-5), Law No. 7251 (Arts. 7 and 63) and Law No. 7589 (Arts. 19-20, Temporary Art. 1 and Art. 26).

Both files match the `sha256`, byte and line counts recorded beside them (checked on 2026-12-22 with `shasum -a 256` and `wc`).
The text is exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.
The rules quote 29 lines: 25 of `tr-6100-tr.txt` (the contributor's) and 4 of the historical file (lines 2, 5, 11 and 15, cited as `src:tr-6100-historical-tr:N`).

## Temporal vintages modelled

1. **Law No. 6644 (`2015-04-11`) — Article 109(2) repeal.**
   Before 11 April 2015, Article 109(2) barred partial claims (*kısmi dava*) when the amount of the claim was undisputed or clearly determined ("açıkça belirli", H:11).
   Law No. 6644 Art. 4 repeals it (H:19) and Art. 5 puts the law into force on publication (H:21; Gazette of 11 April 2015, H:18).
   After the repeal, divisible claims may be brought partially regardless of determinability.
   The encoding takes the repeal to apply at once to every proceeding still pending on 11 April 2015, including one pending on appeal, whenever the suit was filed, and has no rule that tests a filing date against 11 April 2015; the other reading, that Art. 448(1) spares the filing of the suit as a completed act, would keep the bar (Fork F4).
2. **Law No. 7251 (`2020-07-28`) — Article 177(2) post-remand *ıslah*.**
   Before 28 July 2020 the encoding reads Article 177(1) alone ("Islah, tahkikatın sona ermesine kadar yapılabilir", T:30): an amendment (*ıslah*) is barred once the first-instance investigation phase has ended.
   The contributor's earlier note added that this was "settled by Court of Cassation Unification of Case-Law decisions"; those decisions are not in the deposit and were not checked.
   Article 177(2) allows an amendment after a Cassation reversal (*bozma*) or a regional appellate removal (*kaldırma*), if the first-instance court performs an investigation act, until that investigation ends, and the position that arose by complying with the reversal cannot be undone (T:31-35).
3. **Law No. 7589 (`2026-07-31`) — Article 107 repeal and Article 109(4).**
   Law No. 7589 repealed the indefinite-debt claim (*belirsiz alacak davası*, Art. 107) and added Article 109(4): in a suit for only part of a claim, the claim may be raised once, up to the end of the investigation, free of the ban on expanding the claim, and limitation is treated as interrupted for the increased part from the date of the suit (T:17-20).
   Temporary Article 1(10) of Law No. 7589 keeps the repealed Article 107 for suits opened before the repeal (H:44).
4. **Arts. 345(1) and 361(1) have one vintage**: the consolidated text retrieved on 2026-12-20, applied to every service date.
   The deposit holds no earlier text of either article.

The dates used are the dates of publication in the Official Gazette, not the dates printed in the consolidated notes.
The notes at T:6 and T:17 print 16/7/2026, at T:31 22/7/2020, and at T:12 1/4/2015, which are the dates of acceptance of Laws No. 7589, 7251 and 6644 (H:29, H:23, H:18).
Law No. 7251 Art. 63 and Law No. 6644 Art. 5 put those laws into force on publication, and Law No. 7589 Art. 26(1)(c) (H:49-50) does so for every article of it that (a) and (b) do not name, Arts. 19 and 20 among them; the Gazette dates are 28 July 2020, 11 April 2015 and 31 July 2026 (H:23, H:18, H:29).
No rule tests the date of Law No. 6644 any more (Fork F4): it appears in a comment of the rules and in these notes.

## Scope

**Encoded:** the paragraphs that the coverage table below marks `encoded`.
That is Article 93(1) as a number of extra days typed by the caller; Article 107(1) as it stood until Law No. 7589 repealed it, with the repeal; Article 109(1)-(3) and the first sentence of 109(4), with (2) quoted from its original text and not applied, because Law No. 6644 repealed it (Fork F4) (the second sentence of 109(4) is `inert`: its words are in the name of two answers, and no limitation period is computed); Article 176(2); Article 177(1) and the first sentence of 177(2); Article 345(1), first two sentences; Article 361(1), the period; and Article 448(1) only as the text behind Forks F1, F4 and F5.

**Not encoded:** every other paragraph of the deposited articles, each marked `inert`, `out-of-scope` or `deferred` with a reason in the coverage table; Article 107(2) in either version; limitation periods; special laws that set other appeal periods; jurisdiction, evidence, monetary appeal thresholds (the contributor's notes place them in Arts. 341 and 362, which are not deposited) and enforcement.
The deadline answers take no judicial recess into account; this is held (see "Open questions").

## Seat

Primary seat: the civil litigant (`tr-6100-seat.l4`), with three exported questions: whether a partial or indefinite-debt claim may be filed (Arts. 107 and 109), whether an amendment (*ıslah*) is still open (Arts. 176 and 177), and whether an appeal is in time (Arts. 345 and 361, with the extension of Art. 93).

## Provision coverage table

One row for each paragraph (*fıkra*) of each deposited article, in the order of the deposit; where one paragraph has parts with different dispositions, each part has a row.
The deposit prints the paragraph numbers; the consolidated Art. 107 is only its repeal note (T:6).
The headings are the consolidated file's; the historical file prints none of its own (its four bare lines are discussed under "Deposit artefacts").
Dispositions: `encoded` (a rule or an input carries it), `inert` (quoted or noted but nothing to compute), `out-of-scope` (with the reason), `deferred` (operative and encodable from the deposit, not done).
Dispositions in this table were decided by Claude 2026-12-22, pending Meng's review.
The rows for Law No. 7251 and 7589 rest on the two date constants of the rules (the section "Key statutory amendment dates", whose comments name the laws, Law No. 6644 among them) and on the branches that use them; the rows for Law No. 6644 rest on a comment and on the absence of a branch (Fork F4); no `@ref` names those laws' articles.
The rows for the original Arts. 93(1), 107(1), 109(2) and 448(1) are quoted, and cited in the `@ref` of the rule that uses them, by `src:tr-6100-historical-tr:N`.

### Law No. 6100, consolidated text (`tr-6100-tr.txt`)

#### Art. 107 — Belirsiz alacak davası

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 107 (only the repeal note) | T:6 | encoded | For a filing date on or after 31 July 2026 the answer is `inadmissible` "Article 107 indefinite-debt claim was repealed by Law No. 7589 effective 2026-07-31". The repealed text is in the rows from the historical file below. |

#### Art. 109 — Kısmi dava

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 109(1) | T:10-11 | encoded | A partial claim needs a divisible subject matter: input `subject matter is divisible`; otherwise `inadmissible` "Article 109(1) requires a divisible subject matter". |
| 109(2) | T:12 | inert | Repealed by Law No. 6644 Art. 4, so the consolidated text keeps only the note. The text before the repeal is quoted from H:11 (row below) and not applied (Fork F4). |
| 109(3) | T:14-16 | encoded | An express waiver of the remainder when the suit is opened gives `admissible with express waiver of remaining portion (Art. 109(3))`; without one, `admissible without implied waiver of remainder`. Its effect on 109(4) is Fork F2; where the readings differ, the answer names both. |
| 109(4), first sentence | T:17-19 | encoded | One increase in the same suit, up to the end of the investigation, free of the ban on expanding the claim: inputs `already used Art 109(4) increase` and `investigation phase still open`. Only an increase requested on or after 31 July 2026 gets it, whenever the suit was filed (Fork F1); for a suit filed before that day the answer names both readings. |
| 109(4), second sentence | T:19-20 | inert | Limitation is treated as interrupted for the increased part from the date of the suit (T:20, "dava tarihinden itibaren kesilmiş sayılır"). The words are in the name of the two answers for an allowed increase (`limitation deemed interrupted from the date of the suit`); no limitation period is computed, because none is deposited. |

#### Art. 176 — Kapsamı ve sayısı

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 176(1) | T:24-25 | inert | Each party may amend the procedural acts it has made, in part or in whole. The question asks whether a party may still use that right, so the right itself is assumed and no input depends on it. |
| 176(2) | T:26 | encoded | Only one amendment in the same suit: input `prior amendments by this party`; one or more gives `amendment barred`, a negative count `invalid negative count` and a fraction `invalid fractional count`. The encoding counts per party (Fork F6). |

#### Art. 177 — Islahın zamanı ve şekli

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 177(1) | T:30 | encoded | Amendment until the end of the investigation: input `initial investigation phase ended`. |
| 177(2), first sentence | T:31-34 | encoded | After a reversal or removal and the return of the file, an amendment is possible until the investigation ends if the first-instance court takes an investigative step: inputs `post-remand investigation act performed` and `post-remand investigation phase ended`. Only for an amendment dated on or after 28 July 2020 (Fork F5). |
| 177(2), second sentence | T:34-35 | out-of-scope | "Ancak bozma kararına uymakla ortaya çıkan hukuki durum ortadan kaldırılamaz": the position created by complying with the reversal cannot be undone. Whether a given amendment would undo it depends on what the amendment asks for and on what the compliance created, which the three inputs cannot say; the contributor treated it as a case-specific judicial determination. The answer `amendment permitted after remand/reversal (Article 177(2))` does not carry the limit; the `@desc` of the input `post-remand investigation act performed` says so (see "Limits"). |
| 177(3) | T:36-38 | out-of-scope | An amendment may be made orally or in writing, and a written request or the minutes are notified to a party who was absent. The question is whether and when a party may amend, not how it is made and notified, so this is not checked. |

#### Art. 345 — Başvuru süresi

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 345(1), first sentence | T:42 | encoded | Two weeks to apply for *istinaf*: `Articles 345 and 361` allows 14 days. |
| 345(1), second sentence | T:42-43 | encoded | The period starts on service of the judgment on each party: input `service date` is the date of service on the person asking, and the last day is the service date plus 14 days (the deposit does not say how a period of weeks is counted: Open question 4). |
| 345(1), third sentence | T:43-44 | out-of-scope | "İstinaf yoluna başvuru süresine ilişkin özel kanun hükümleri saklıdır": special-law provisions on the period are saved. No special law is deposited, so the encoding gives two weeks in every case; a special law with another period is not covered. |

#### Art. 361 — Temyiz edilebilen kararlar

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 361(1), the period | T:49-50 | encoded | Two weeks from service ("tebliğ tarihinden itibaren iki hafta içinde") to apply for cassation (*temyiz*): the same function as Art. 345. |
| 361(1), which decisions | T:48-49 | out-of-scope | "Bölge adliye mahkemesi hukuk dairelerinden verilen temyizi kabil nihai kararlar ile hakem kararlarının iptali talebi üzerine verilen kararlara karşı": which decisions can be taken to cassation. The question does not ask; it assumes a decision that can be. |
| 361(2) | T:51-52 | out-of-scope | The party who won the suit may also apply for cassation if it has a legal interest. This is about who may appeal, not when, and is not asked. |

### Law No. 6100, original text of 2011 (`tr-6100-historical-tr.txt`)

#### Art. 93

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 93(1), first sentence | H:2 | encoded | "Resmî tatil günleri, süreye dâhildir": official holidays count in the period. The encoding counts calendar days from service to filing, so a holiday inside the period counts. |
| 93(1), second sentence, the effect | H:2 | encoded | If the last day falls on an official holiday, the period ends at the end of working hours on the first working day after it: the extension is added to the 14 days (input `holiday extension days`). |
| 93(1), second sentence, which days | H:2 | out-of-scope | The deposit does not say which days are official holidays, so the caller types the number of extension days and the encoding does not check it against a calendar (Fork F3). "Çalışma saati sonunda" (at the end of working hours) is not modelled: the answer works in whole days. |

#### Art. 107

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 107(1) | H:5 | encoded | Where the claimant cannot be expected to fix the amount or value exactly at filing, or it is impossible, the claimant may bring an indefinite-debt claim by stating the legal relationship and a minimum amount or value: inputs `claimant could be expected to fix the exact amount` (TRUE gives `inadmissible`) and `legal relationship and minimum amount stated`. It applies to a filing date before 31 July 2026 (Temp. Art. 1(10) of Law No. 7589). |
| 107(2) | H:6 | deferred | When the other side's information or the investigation lets the amount be fixed, the claimant may raise the request free of the ban on expanding the claim. No rule: for a claim of the Art. 107 kind the inputs `increase request date` and `investigation phase still open` are accepted and ignored (see "Limits"). Replaced from 28 July 2020 by Law No. 7251 Art. 7 (row below). |
| 107(3) | H:7 | out-of-scope | A declaratory suit may also be brought where a suit for part performance could be, and a legal interest is then presumed. The question is about the claim for performance, not a declaratory suit. Repealed by Law No. 7251 Art. 7 (H:24). |

#### Art. 109

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 109(1) | H:10 | encoded | The same words as T:10-11. |
| 109(2) | H:11 | inert (quoted, not applied) | "Talep konusunun miktarı, taraflar arasında tartışmasız veya açıkça belirli ise kısmi dava açılamaz": no partial suit if the amount is undisputed or clearly determined. The rule quotes and cites it (`src:tr-6100-historical-tr:11`), but no input stands for it and no branch tests it: Law No. 6644 Art. 4 repealed it (H:19), in force on publication (H:21), 11 April 2015 (H:18), and the encoding takes the repeal to apply at once to a suit filed before that day that was still pending on 11 April 2015, including on appeal; Art. 448(1) spares completed acts (H:15), which is the words for the other reading (Fork F4). The input `amount was undisputed or clearly determined` (Fork F7) was removed. |
| 109(3) | H:12 | encoded | The same words as T:14-16. |

#### Art. 448

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 448(1) | H:15 | encoded (as a reading) | "Bu Kanun hükümleri, tamamlanmış işlemleri etkilememek kaydıyla derhâl uygulanır": the Code's provisions apply at once, without affecting completed acts. The `@ref` of the Art. 107 and 109 rule quotes and cites it (`src:tr-6100-historical-tr:15`), but no input stands for it and no branch tests it as a condition; it is the text behind the readings of Forks F1, F4 and F5. |

### Law No. 6644 (`tr-6100-historical-tr.txt`, H:18-21)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| Art. 4 | H:19 | encoded (as a reading) | Repeals Art. 109(2): taken to apply at once to every proceeding still pending on 11 April 2015, including one pending on appeal, so no rule tests its date (Fork F4). |
| Art. 5 | H:21 | encoded (as a reading) | In force on publication, 11 April 2015 (the Gazette date, H:18). No rule tests that date; the assertions for a filing on 1 January 2014, on 10 April 2015 and on 11 April 2015 give the same answer (Fork F4). |

### Law No. 7251 (`tr-6100-historical-tr.txt`, H:23-27)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| Art. 7, the heading of Art. 107 | H:24 | inert | The heading becomes "Belirsiz alacak davası". |
| Art. 7, the new Art. 107(2) | H:24-25 | deferred | Replaces 107(2): when the amount can be fixed, the judge sets a final period of two weeks, before the investigation ends, in which the claimant may fix the claim free of the ban on expanding the claim; otherwise the suit is heard on the amount or value stated in the claim. No rule, for the reason given at 107(2) above. |
| Art. 7, Art. 107(3) | H:24 | out-of-scope | Repeals 107(3): see that row. |
| Art. 63 | H:27 | encoded | In force on publication, 28 July 2020 (H:23): constant `Law 7251 effective date`, the date from which Art. 177(2) is applied (Fork F5). The text of Art. 18 of Law No. 7251, which added 177(2), is not in the historical file (T:31 names it); 177(2) is encoded from the consolidated text. |

### Law No. 7589 (`tr-6100-historical-tr.txt`, H:29-50)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| Art. 19 | H:30 | encoded | Repeals Art. 107 (the row at T:6). |
| Art. 20 | H:32-33 | encoded | Adds Art. 109(4): the same words as T:17-20. |
| Temp. Art. 1(1) | H:35 | out-of-scope | Changes to Art. 114 of Law No. 2004, for auctions announced before: another law. |
| Temp. Art. 1(2) | H:36 | out-of-scope | Changes to Art. 7 of Law No. 2576, for suits opened after: another law. |
| Temp. Art. 1(3) | H:37 | out-of-scope | Changes to Art. 46 of Law No. 2577, for regional administrative court decisions given after: another law. |
| Temp. Art. 1(4) | H:38 | out-of-scope | Terms of office of the chair and members of the forensic medicine specialisation board and of others, under Law No. 2659: another law. |
| Temp. Art. 1(5) | H:39 | out-of-scope | Changes to Arts. 440 and 444 of Law No. 4721, for auctions announced before: another law. |
| Temp. Art. 1(6) | H:40 | out-of-scope | Files under appeal on Arts. 157 or 158 of Law No. 5237 where the new fourth paragraph of Art. 158 applies: another law. |
| Temp. Art. 1(7) | H:41 | out-of-scope | Convicts in enforcement under Arts. 157 or 158 of Law No. 5237 and the effective-repentance rule of its Art. 168: another law. |
| Temp. Art. 1(8) | H:42 | out-of-scope | Change to Art. 308(1) of Law No. 5271, for files delivered after: another law. |
| Temp. Art. 1(9) | H:43 | out-of-scope | Change to Art. 55 of Law No. 6098, for wrongful acts and damaging events after: another law. |
| Temp. Art. 1(10) | H:44 | encoded | The repealed Art. 107 keeps applying to suits opened before the repeal: the pre-repeal Art. 107 rule, for a filing date before 31 July 2026. A suit filed on 31 July 2026 itself is treated as after the repeal (Open question 3). |
| Art. 26(1)(a) | H:47 | out-of-scope | Art. 3 of Law No. 7589, in force from 23 July 2026: another article. |
| Art. 26(1)(b) | H:48 | out-of-scope | Arts. 11, 12 and 22 of Law No. 7589, three months after publication: other articles. |
| Art. 26(1)(c) | H:49-50 | encoded | Every other article, Arts. 19 and 20 among them, in force on publication: constant `Law 7589 effective date`, 31 July 2026 (H:29). |

## Fork register

Every default below is the contributor's reading, kept because the deposited text does not settle the point; the exceptions are F7, whose default is the deposited words, the contributor's wording being its other reading, and F4, whose default became, after the contributor's comment on pull request #125 of 2026-12-22, the reading that the repeal applies at once to proceedings still pending on 11 April 2015, including those pending on appeal; the former default is its other reading.
Where the contributor commented on a fork, its entry has a bullet "The contributor's view" with the sources they name; the decisions they cite were not read by us.
F1, F2 and F3 are readings the contributor took without registering them; F4, F5 and F6 were found while writing the coverage table; F7 was found by comparing the input for Art. 109(2) with the deposited words.
For each, the other reading is the one a lawyer might prefer, with the words that license it.
No case law was checked and nobody has reviewed this register.
There is no switch for any of these readings: none of them is an input.
The answers for F1 and F2 name the reading they apply and the other reading, wherever the two readings differ; the answers for F3 to F6 do not (Open question 7).
Every probe quoted below was run on `l4` main 1.7.119 and on the unstable prerelease of 2026-12-18, with the same answers.

### Fork F1 — Article 109(4) and a suit filed before 31 July 2026 (added on review, 2026-12-22)

- **Text:** Art. 109(4) (T:17-20): "Alacağın sadece bir kısmının dava edildiği durumlarda talep konusu, aynı davada bir defaya mahsus olmak üzere iddianın genişletilmesi yasağına tabi olmaksızın tahkikatın sona ermesine kadar artırılabilir. Bu durumda zamanaşımı, artırılan kısım bakımından da dava tarihinden itibaren kesilmiş sayılır."
  Art. 448(1) (H:15): "Bu Kanun hükümleri, tamamlanmış işlemleri etkilememek kaydıyla derhâl uygulanır."
  Law No. 7589 Temp. Art. 1(1)-(10) (H:35-44) saves some changes by the date of the suit or decision and says nothing about the new Art. 109(4); only the repealed Art. 107 is saved for suits opened before the repeal (H:44).
- **Reading taken (the contributor's):** an increase requested on or after 31 July 2026 is open under Art. 109(4) even when the suit was filed earlier, if the investigation is still open and the increase was not used.
  The date that counts is the date of the request (`increase request date`), and a request before 31 July 2026 gets `Art. 109(4) increase unavailable`.
  Tested: filed 1 May 2026, increase requested 1 August 2026 gives the answer below that names both readings (`tr-6100-tests.l4`, the assertion after the comment "Pending pre-Law No. 7589 partial claim", which read "pre-2026" until it was corrected: see "Corrected after the contributor's second comment").
  The words for it: Art. 448(1) applies the Code at once and spares only completed acts, and the increase request is a new act, not a completed one; and the same law ties other changes to the date of the suit in so many words (Temp. Art. 1(2), "bu maddenin yürürlüğe girdiği tarihten sonra açılan davalar bakımından uygulanır", H:36, and Temp. Art. 1(3), H:37) and does not do so for Art. 109(4).
- **Other reading:** Art. 109(4) is open only in a suit filed on or after 31 July 2026.
  The words for it: the second sentence ties the interruption of limitation to "dava tarihinden itibaren", the date of the suit, so for an earlier suit it would reach back over the filing, and Art. 448(1) spares completed acts ("tamamlanmış işlemleri etkilememek kaydıyla"), which the filing of the suit was.
- **Where they differ:** a partial claim filed before 31 July 2026, increase requested on or after it, investigation open, no earlier increase, no waiver: the default says the increase is allowed; the other reading says it is unavailable.
- **What the answer says:** in exactly that case the answer is `admissible with one-time claim increase and limitation deemed interrupted from the date of the suit (Art. 109(4)) in a suit filed before Law No. 7589, on the reading that Art. 448(1) applies it` OF "Art. 109(4) is open only in a suit filed on or after 31 July 2026, so an increase in this suit would be unavailable (NOTES.md, Fork F1)".
  Filed on or after 31 July 2026 the two readings agree and the answer is the plain `admissible with one-time claim increase and limitation deemed interrupted from the date of the suit (Art. 109(4))`; where the increase is unavailable on both readings (a request before 31 July 2026, an increase already used, an investigation that has ended) the answer is the plain `Art. 109(4) increase unavailable` one.
  The contributor's assertion for the 1 August request on a suit filed on 1 May 2026 was changed in its expected value only; the facts and the reading are the contributor's (`tr-6100-tests-review.l4` tests both sides, with the day of publication).

### Fork F2 — an express waiver under Article 109(3) and the Article 109(4) increase (added on review, 2026-12-22)

- **Text:** Art. 109(3) (T:14-16): "Dava açılırken, talep konusunun kalan kısmından açıkça feragat edilmiş olması hâli dışında, kısmi dava açılması, talep konusunun geri kalan kısmından feragat edildiği anlamına gelmez."
  Art. 109(4) (T:17-20), quoted at F1.
- **Reading taken (the contributor's):** when the remainder was expressly waived, the answer is `admissible with express waiver of remaining portion (Art. 109(3))` and Art. 109(4) is not reached, whatever the other facts: the waiver is tested before every Art. 109(4) condition (`tr-6100-rules.l4`, in the branch for a partial claim).
  Tested: filed and increase requested on 1 August 2026, waiver TRUE, investigation open, no earlier increase gives the waiver answer that names both readings (below).
  The words for it: with the remainder expressly given up ("kalan kısmından açıkça feragat"), the suit is no longer one in which "alacağın sadece bir kısmının dava edildiği", for there is nothing left to raise.
- **Other reading:** the increase is judged by Art. 109(4)'s own conditions, whatever the waiver.
  The words for it: Art. 109(4) states three conditions (only part of the claim sued for, once, up to the end of the investigation) and names no exception for a waiver under Art. 109(3); on those words the increase is open whenever the three hold.
- **Where they differ:** waiver TRUE, increase requested on or after 31 July 2026, investigation open, no earlier increase: the default gives the waiver answer; the other reading gives the increase answer.
- **What the answer says:** in exactly that case the answer is `admissible with express waiver of remaining portion (Art. 109(3)); Art. 109(4) increase treated as closed by the waiver` OF "Art. 109(4) is judged by its own conditions whatever the waiver, so the one-time increase would be open (NOTES.md, Fork F2)".
  In a suit filed before 31 July 2026, where Fork F1 applies as well, the text ends instead "(NOTES.md, Fork F2); in a suit filed before 31 July 2026 Fork F1 applies as well".
  Where Art. 109(4) would be closed in any case (a request before 31 July 2026, an increase already used, an investigation that has ended) the readings agree and the answer is the plain `admissible with express waiver of remaining portion (Art. 109(3))`.
  The contributor's assertion for a waiver on 1 August 2026 was changed in its expected value only; the facts and the reading are the contributor's.
- **The contributor's view (their comment on pull request #125, 2026-12-22):** once a party has validly and expressly waived the remaining portion, Art. 109(4) cannot revive it, and the other reading should be removed; the input should stand for a valid, express, substantive waiver of the unfiled balance (Arts. 307, 309 and 311), and silence or an omitted reservation of rights is not one.
  Arts. 307, 309 and 311 are not in the deposit.
  The default is unchanged, and the answer still names the other reading, while Open question 8 is open.

### Fork F3 — Article 93: are a Saturday and a Sunday official holidays, and who counts the extension (added on review, 2026-12-22)

- **Text:** Art. 93(1) (H:2): "Resmî tatil günleri, süreye dâhildir. Sürenin son gününün resmî tatil gününe rastlaması hâlinde, süre tatili takip eden ilk iş günü çalışma saati sonunda biter."
- **Reading taken (the contributor's):** the caller types the number of extra days, and the `@desc` of that input says "Extra days until the next business day if the 14th day falls on a weekend or official holiday under HMK Art. 93 (0 if none)": a weekend extends the period like an official holiday.
  The encoding applies neither reading itself.
  It accepts any number: served 1 May 2026, filed 20 May 2026 with an extension of 5 is answered `timely` OF 0, though nothing in the deposit shows a holiday in that period.
- **Other reading:** only an official holiday ("resmî tatil günü") extends the period, so a last day that is an ordinary Saturday or Sunday does not; the extension is then 0, unless a holiday law (none is deposited) makes the day a holiday.
- **The words:** for the default, the period ends on "ilk iş günü", the first working day, and a Saturday or Sunday is not one; for the other reading, the trigger is "resmî tatil gününe rastlaması" and the text does not say that a weekend is an official holiday.
- **Where they differ:** a last day on a Saturday or Sunday that is no official holiday: on the default the caller types the days up to the next working day; on the other reading the caller types 0.
- **The contributor's view (their comment on pull request #125, 2026-12-22):** Art. 93, read with Law No. 2429 Art. 3 and Law No. 657 Art. 99, extends a last day that falls on a Saturday or Sunday to the next working day "in settled Yargitay practice", and the other reading is unnecessary.
  The default is unchanged, and the other reading stays in this entry while Open question 9 is open.

### Fork F4 — Article 109(2): is the bar tested at the filing date? (added on review, 2026-12-22; default changed after the contributor's comment of 2026-12-22)

- **Text:** the original Art. 109(2) (H:11): "Talep konusunun miktarı, taraflar arasında tartışmasız veya açıkça belirli ise kısmi dava açılamaz."
  Law No. 6644 Art. 4 repeals it (H:19) and Art. 5 puts the law into force on publication (H:21; Gazette of 11 April 2015, H:18).
  Art. 448(1) (H:15): "Bu Kanun hükümleri, tamamlanmış işlemleri etkilememek kaydıyla derhâl uygulanır": the Code's provisions apply at once, without affecting completed acts.
  The deposit holds only Arts. 4 and 5 of Law No. 6644, so it does not show whether that law has a transitional article.
  The contributor says that the full text of Law No. 6644 in the Official Gazette of 11 April 2015 (https://www.resmigazete.gov.tr/eskiler/2015/04/20150411-2.htm) has six articles and no transitional provision, and that Art. 4 repealed Art. 109(2) and Art. 5 brought the law into force on publication; we have not read that text.
- **Reading taken now (on the contributor's advice, citing Yargitay HGK 02.03.2016, E. 2014/19-732 (E. 2014/732 in the official database), K. 2016/227 and Yargitay HGK 08.07.2020, E. 2017/258, K. 2020/543, para. 24; decisions not read by us; the contributor has since given links, below):** the repeal applies at once to every proceeding still pending on 11 April 2015, including one pending on appeal, so a partial claim filed before 11 April 2015 is not barred by the repealed Art. 109(2), whatever its amount.
  The question is taken to be asked after 11 April 2015; it has no date of evaluation and no input for the bar (decided by Claude 2026-12-22, pending Meng's review).
  It does not ask whether the suit had been decided by that day; a suit decided before it gets the same answer, which this reading does not cover (decided by Claude 2026-12-22, pending Meng's review).
  Tested: filed 1 January 2014, 10 April 2015 and 11 April 2015, with an amount that is undisputed or clearly determined, all give the plain admissible answer, and so do the two filings of April 2015 with an increase requested on 1 August 2026, with and without a waiver (the answers of Forks F1 and F2); filed 10 April 2015 gave `inadmissible` until the bar was removed.
  The licence for this reading is the contributor's decisions, which we have not read.
  The deposited text does not give it: Art. 448(1) applies the Code at once, but "tamamlanmış işlemleri etkilememek kaydıyla".
- **Other reading (the earlier default, in the encoding since its first commit):** the bar is tested at the filing date and kept in pending suits: a partial claim filed before 11 April 2015 with an amount that is undisputed or clearly determined is `inadmissible`.
  The words for it: the bar is on opening the suit ("kısmi dava açılamaz"), and Art. 448(1) spares completed acts, which the filing of the suit was, as the other reading says at Fork F1.
  The deposited text of Art. 448(1) is the licence for this reading.
  Here and at Fork F1 the defaults treat a suit pending on the day as subject to the new text (the repeal here, Art. 109(4) there), and the other readings treat the filing as a completed act.
  The encoding does not carry it any more: the input for it, `amount was undisputed or clearly determined`, was removed with the bar (decided by Claude 2026-12-22, pending Meng's review).
  Before the input was removed a filing on 10 April 2015 with that input TRUE gave `inadmissible` OF "pre-2015 Article 109(2) barred partial claims where the claim amount was undisputed or clearly determined (açıkça belirli)".
- **Where they differ:** a suit filed before 11 April 2015 with an amount that is undisputed or clearly determined and still pending on 11 April 2015, including on appeal: the encoding says it is not barred; on the other reading it is barred.
  The answer does not say which reading it applied, because the question no longer takes the fact that tells the readings apart; the description of `filing date` says that the repealed bar is not applied (decided by Claude 2026-12-22, pending Meng's review).
- **The contributor's view (their comment on pull request #125, 2026-12-22):** the repeal of Art. 109(2) applies at once to pending actions, citing Yargitay HGK 02.03.2016, E. 2014/19-732 (E. 2014/732 in the official database), K. 2016/227 and Yargitay HGK 08.07.2020, E. 2017/258, K. 2020/543, para. 24; they suggest separating the filing date from the date of evaluation, with immediate application the default.
  We have not read the decisions they cite (Open question 12).
- **What changed for a caller:** the question has nine inputs and not ten.
  A caller that passes ten arguments gets the error `check/wrong-argument-count` and no answer.
  A caller written for the contributor's first commit passes nine, and its fifth argument, which was `amount was undisputed or determinable` there, is now read as `claimant could be expected to fix the exact amount`; both are BOOLEAN, so `l4` raises no error.

### Fork F5 — Article 177(2): which date counts (added on review, 2026-12-22)

- **Text:** Art. 177(2) (T:31-35): after "Yargıtayın bozma kararından veya bölge adliye mahkemesinin kaldırma kararından sonra" the file goes to the first-instance court and, if that court takes an investigative step, "tahkikat sona erinceye kadar da ıslah yapılabilir".
  Law No. 7251 Art. 63 puts the law into force on publication, 28 July 2020 (H:27, H:23).
  Art. 448(1) (H:15), quoted at F1.
  The deposit holds only Arts. 7 and 63 of Law No. 7251, so it does not show whether that law has a transitional article for Art. 177(2).
- **Reading taken (the contributor's):** only the date of the amendment counts: an amendment on or after 28 July 2020, with a post-remand investigative step and the investigation still open, is `amendment permitted after remand/reversal (Article 177(2))`, whenever the suit was filed and the reversal was given.
  Probe: amendment on 1 September 2026, first investigation ended, post-remand step taken, post-remand investigation open gives that answer; the rule reads no other date.
  The words for it: Art. 63 and Art. 448(1), and 177(2)'s own "tahkikat sona erinceye kadar da ıslah yapılabilir", which speaks of the amendment.
- **Other reading:** Art. 177(2) is open only where the reversal or removal was itself given on or after 28 July 2020 (or the suit was filed on or after it).
  The words for it: the paragraph runs from an event with its own date, "bozma kararından ... sonra", the reversal; the encoding does not ask for it.
- **Where they differ:** a reversal before 28 July 2020, a post-remand step and an amendment after that date: the default says permitted; the other reading says barred.
- **The contributor's view (their comment on pull request #125, 2026-12-22):** keying on the date of the amendment act (*ıslah*) is correct, and they cite the Unification Decisions (04.02.1948 E. 1944/10 K. 1948/3; 06.05.2016 E. 2015/1 K. 2016/1) and Yargitay 9. HD E. 2021/11252, K. 2021/16429; decisions not read by us.
  Two decisions of the 3rd Civil Chamber of the Court of Cassation are named on secondary web pages as contrary to that view: Yargıtay 3. HD E. 2020/3512, K. 2020/7931, 17.12.2020, and 3. HD E. 2024/2954, K. 2025/2609, 06.05.2025; decisions not read by us.
  The default is unchanged until the question is answered (Open question 10).

### Fork F6 — Article 176(2): once for each party, or once for the parties together (added on review, 2026-12-22)

- **Text:** Art. 176(1) (T:24-25): "Taraflardan her biri, yapmış olduğu usul işlemlerini kısmen veya tamamen ıslah edebilir."
  Art. 176(2) (T:26): "Aynı davada, taraflar ancak bir kez ıslah yoluna başvurabilir."
- **Reading taken (the contributor's):** each party may amend once: the input is `prior amendments by this party`, its `@desc` says "max 1", and the answer says "each party may amend only once in the same lawsuit (Article 176(2))".
  The words for it: paragraph (1) gives the right to "her biri", each of the parties, and paragraph (2) limits that right.
- **Other reading:** once in the suit for all parties together.
  The words for it: paragraph (2) has a plural subject, "taraflar", and no "her biri": "in the same suit the parties may resort to amendment only once".
- **Where they differ:** the other side has already amended and the person asking has not: the default says an amendment is open; on the other reading it is barred, and the encoding gives that answer only if the person enters the other side's amendment as their own, which the `@desc` of the input does not ask for ("this party").
- **The contributor's view (their comment on pull request #125, 2026-12-22):** each party has one amendment right independently, and the shared-right reading can be removed.
  The default is unchanged, and the other reading stays in this entry while Open question 11 is open.

### Fork F7 — Article 109(2): "açıkça belirli" (clearly determined), and the separate test of Article 107(1) (added on review, 2026-12-22)

- **Text:** the original Art. 109(2) (H:11): "Talep konusunun miktarı, taraflar arasında tartışmasız veya açıkça belirli ise kısmi dava açılamaz."
  Art. 107(1) (H:5): an indefinite-debt claim lies "alacağın miktarını yahut değerini tam ve kesin olarak belirleyebilmesinin kendisinden beklenemeyeceği veya bunun imkânsız olduğu hâllerde".
  Where the deposit means "can be determined" it uses other forms of the verb: "belirleyebilmesinin" (H:5) and "belirlenebilmesinin" (H:6).
- **What the contributor wrote:** one input, `amount was undisputed or determinable`, described as "undisputed or clearly determinable", served both Art. 109(2) and Art. 107(1), and these notes said "clearly determinable".
  The two tests are not the same: Art. 109(2) is about an amount that is undisputed between the parties or clearly determined, Art. 107(1) about what could be expected of the claimant when the suit was filed.
  A caller who followed the input's name could enter TRUE for a partial suit whose amount could merely have been worked out, and be told the suit is barred.
- **Reading taken now (the words):** "açıkça belirli" is an amount that is clearly determined, not one that could be worked out.
  The reading no longer decides an answer: the input for Art. 109(2), `amount was undisputed or clearly determined`, was removed when the repeal came to apply at once (Fork F4).
  Art. 107(1) has its own input, `claimant could be expected to fix the exact amount`, asked only for an indefinite-debt claim; each input is ignored for the other kind of claim.
  This reading was decided by Claude 2026-12-22, pending Meng's review.
- **Other reading (the contributor's wording):** "açıkça belirli" covers an amount that is clearly determinable: one that can be worked out with certainty, even if it is not yet fixed.
  The words for it: only "açıkça belirli" itself; whether "belirli" reaches an amount that is not yet fixed but can be worked out with certainty is a question of Turkish usage, which was not checked.
- **Where they differ:** no answer, since no input asks about Art. 109(2) any more (Fork F4); the entry keeps the reading for a reader who asks what the input of the contributor's first commit meant.
- **What changed in the contributor's tests:** every call of the Art. 107/109 question had one more argument (the value that leaves its answer unchanged), and the reason in the barred answer of the first assertion said "clearly determined (açıkça belirli)" where it said "clearly determinable"; the argument and the barred answer were removed later (Fork F4).

## Deposit artefacts

Recorded, not edited: a deposit stays exactly as fetched.

- `tr-6100-historical-tr.txt` lines 3, 8, 13 and 16 are bare lines ("Kesin süre", "İnşaî dava", "Davaların yığılması", "Yönetmelik") that follow the original Arts. 93, 107, 109 and 448 and are not paragraphs of them.
  They look like margin headings of articles that follow, which the extract did not include.
  The encoding quotes none of them and the coverage table has no row for them.

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-6100-historical-tr.txt`: the original Law No. 6100 Arts. 93, 107, 109 and 448; Law No. 6644 Arts. 4-5; Law No. 7251 Arts. 7 and 63; Law No. 7589 Arts. 19-20, Temporary Art. 1(1)-(10) and Art. 26.

## Checks

Measured on 2026-12-22 on the final tree, with `check.sh` as deposited in this folder (it does not read `L4_TARGET`; it was run with `L4_MAIN` set, so nothing was downloaded).
Three builds of `l4` ran the modules: an unstable build that prints `dev` (the file is dated 2026-12-18), an unmerged build of the next unstable that prints `dev` (dated 2026-12-22), and the main release `1.7.119 (main, 48f25ea, 2026-12-20)`, which `check.sh` uses as the comparison.

- The unstable build against main 1.7.119: **5 modules; 0 errors; 46 assertions satisfied (16 in `tr-6100-tests.l4`, the contributor's, and 30 in `tr-6100-tests-review.l4`: 16 added on review, less 2 removed with the input for Art. 109(2) (Fork F4), 11 added after the contributor's second comment, and 5 added for the repeal of Art. 109(2)), 0 failed, 0 refused; every module has the same four counts on main; exit 0.**
- The unmerged next-unstable build against main 1.7.119: the same counts, exit 0.
- The `l4 run` output of all five modules is the same byte for byte on the three builds (`cmp`).
- The contributor's commit has 4 modules and 16 assertions, all satisfied on the three builds; the 16 added on review are in `tr-6100-tests-review.l4` and listed under "Changes made on review" (2 of them removed later: Fork F4), the 11 added after the second comment are listed under "Corrected after the contributor's second comment", and the 5 for the repeal of Art. 109(2) are under "Readings pointed out by the contributor".
- `srcrefs.py check --refs ../../registers/source-bundle/tr-6100-tr.txt *.l4`, and the same with `--strict`: 29 `src:` lines, 3 runs, 5 locators, 0 problems (the contributor's commit had 25 lines and 3 locators; four quotations of the historical file and two locators were added).
- `expected_failed` in `check.sh` is empty: no assertion is meant to fail.
- Not checked: `#TRACE` output (the encoding has none); any build other than these three; the encoding on Legalese Cloud or in the web form; and the answers themselves against Turkish law, which nobody has reviewed as a whole.

## Changes made on review (2026-12-22)

The changes are commits on top of the contributor's commit (`d38515601`); `git log` on this folder lists them, and each commit message says what it changes.
Each subject begins `tr/civil-procedure-code-6100-2011: `, left out below.
Each item is one commit, in the order of `git log`.
Items 1 to 4 changed these notes and `encoding.json` and nothing else: no `.l4` file, no `@desc`, no test, no answer.
"Old" is what the notes or the record said before.

1. `notes get a coverage table with a row for each paragraph of every deposited article`.
   Old: no table, so nothing showed which paragraphs of the deposited text the rules carry.
   New: 49 rows with a disposition for each; Art. 107(2), in its 2011 text and as replaced by Law No. 7251, is marked `deferred`, which the notes did not say before.
   The same commit adds "Source text" (the checked `sha256`, byte and line counts), says why the Gazette dates are used and not the dates in the consolidated notes, says that Arts. 345(1) and 361(1) have one vintage, records four bare lines of the historical file as deposit artefacts, and marks the contributor's sentence that the pre-2020 bar on amending was "settled by Court of Cassation Unification of Case-Law decisions" as not in the deposit and not checked (Open question 5).
2. `notes register the six readings the rules take (Arts. 109(4) with 448, 109(3), 93, 109(2), 177(2), 176(2))`.
   Old: no register, and none of the six readings was named.
   New: F1 to F6, each with the other reading and the words for both; no answer changed.
3. `notes list the limits and the open questions, and hold two points whose text is not in the deposit`.
   Old: the judicial recess was named, with article numbers, in the list of things out of scope, and the appeal deadlines were called "uniform".
   New: the recess is held without a statement of what it says or which articles; a second point, about the cassation period for earlier decisions, is held in the same way; the notes say the deposit holds no earlier text of Arts. 345 and 361; limits and open questions are listed.
4. `scope line names Arts. 93 and 448, and the checks record the builds compared`.
   Old (`encoding.json`): "Operative encoding of Articles 107, 109(1)-(4), 176(1)-(2), 177(1)-(2), 345(1), and 361(1)", which named neither Art. 93 nor Art. 448, though both are in the rules, and listed Art. 176(1) and all of Art. 177(2), though the first only states a right and the second sentence of 177(2) has no rule.
   New: the scope line says which paragraphs are encoded and which are not, and that no judicial recess is taken into account; the same text is in these notes under "Scope".
   Old (`checks`): "identical on main" for a run recorded as `L4=l4 L4_MAIN=l4`, with both builds 1.7.119.
   New: the unstable build and an unmerged build of the next unstable were each compared with main 1.7.119 (section "Checks").
   `not_reviewed` now says that the review was made with the help of Claude and that nobody has reviewed the encoding or that review as a whole.
5. `name the other reading in the answer where Art. 109(4) reaches a suit filed before 31 July 2026 and where a waiver closes the increase (Arts. 109(3)-(4), 448(1))`.
   This is Forks F1 and F2.
   Old: the answer was the same for a suit filed before Law No. 7589 as for one filed after it, and the waiver answer never mentioned the increase.
   New: where the two readings differ the answer names the reading applied and the other reading (two new answer constructors, each with an `other reading` text); where they agree the answers are the old ones.
   The new module `tr-6100-tests-review.l4` tests both sides of each fork; 3 of its first 12 assertions failed before the rule changed.
   Two of the contributor's assertions in `tr-6100-tests.l4` (the 1 August 2026 increase request in a suit filed on 1 May 2026, and the waiver on 1 August 2026) changed in their expected value only; a comment above each says so.
   The `@desc` of the two inputs that carry the forks say that the answer names both readings.
6. `ask for "clearly determined" under Art. 109(2) and give Art. 107(1) its own input (a partial suit before 11 April 2015 could be wrongly refused)`.
   This is Fork F7.
   Old: one input, `amount was undisputed or determinable`, served both the Art. 109(2) bar and the Art. 107(1) test, and the words were "determinable" where H:11 says "açıkça belirli".
   New: two inputs, `amount was undisputed or clearly determined` (Art. 109(2), a filing before 11 April 2015) and `claimant could be expected to fix the exact amount` (Art. 107(1), an indefinite-debt claim), each ignored for the other kind of claim.
   Every call of the question in both test modules has one more argument, with the value that leaves its answer unchanged, and the reason in the first contributor assertion says "clearly determined (açıkça belirli)"; a comment above says so.
   Four assertions were added to `tr-6100-tests-review.l4`; 3 failed before the rules changed.
   The input for Art. 109(2) was removed later, with its argument and two of the four assertions: see Fork F4.
7. `say in the question that the post-remand answer does not apply the second sentence of Art. 177(2)`.
   Old: the limit was in these notes and the rule's quotation only.
   New: the `@desc` of `post-remand investigation act performed` quotes the sentence and says the answer does not apply it; the answer text is unchanged.
8. `the appeal question says that its answer applies the deposited two weeks to every date and takes no recess, earlier period or special period into account (Arts. 345(1), 361(1))`.
   Old: the question's text said nothing of what the answer leaves out.
   New: it says so, naming none of them, and points to these notes.
9. `quote the original Arts. 93(1), 107(1), 109(2) and 448(1) and cite them in the rules' references`.
   Old: the rows for Art. 93(1) and Art. 448(1) said `encoded` and no `@ref` named those articles.
   New: the two rules quote H:2, H:5, H:11 and H:15 and cite them as `src:tr-6100-historical-tr:N`; the rows for the amending laws are said, above the table, to have no `@ref`.
10. `encoding.json and the Scope line give each article the versions and paragraphs that are actually encoded (Arts. 107, 109(4))`.
   Old: Art. 107 had the three vintages of Art. 109 in `versions_encoded`, and all of Art. 109(4) was listed as encoded.
   New: three vintages for Art. 109; for Art. 107, paragraph (1) before and after its repeal, with Law No. 7251's replacement of 107(2) not encoded; only the first sentence of Art. 109(4) as encoded.
   Two smaller points are in Limits: an Art. 107 claim ignores "two inputs that Art. 107(2) would use", and an appeal filed before the service date is answered `invalid chronology or negative holiday extension`.
11. `notes and encoding.json state the changes to the rules, descriptions and tests, and the counts of the final tree`.
   Old: the About-this-review paragraph said the review changed no rule, `@desc` or test, the counts in "Checks" and in `checks` were 4 modules and 16 assertions, and `not_reviewed` said the review changed the notes and the file only.
   New: those statements say what changed in the rules, descriptions and tests, the counts are 5 modules and 32 assertions (measured on the final tree on three builds), and this list has items 5 to 11.
12. `the answer for a suit filed before 31 July 2026 keeps "and retroactive limitation tolling" (Art. 109(4), second sentence)`.
   Old: the answer of item 5 for a suit filed before Law No. 7589 lacked "and retroactive limitation tolling", which the answer for a later suit has, so a reader would think limitation is not interrupted in the earlier suit.
   New: the words are in the name of that answer (domain, rule, notes and the two assertions that name it).
   The words in the name were replaced later: see "Corrected after the contributor's second comment".
13. `comments in the tests say plain facts, and the description of the increase date says where the answer names both readings`.
   Old: comments above three contributor assertions and the header of `tr-6100-tests-review.l4` described how the file had been edited, and the `@desc` of `increase request date` said that every suit filed before 2026-07-31 gets an answer naming both readings.
   New: the comments say what the assertion shows, and the `@desc` says that the answer names both readings only where the increase is otherwise open.
14. `the notes say that three of the contributor's assertions changed in their expected value, not two`.
   Old: the About paragraph counted two changed assertions.
   New: it names three: the pending-suit increase, the waiver, and the reason of the pre-2015 bar.
15. `notes state the changes made and the checks, without the history of how they were made`.
   Old: the notes and `encoding.json` said which stage of the work made each change.
   New: each item above says what changed and why; the Checks, Fork and Limits sections and `not_reviewed` no longer say when.

## Corrected after the contributor's second comment

On 2026-12-22 the contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), made a second comment on pull request #125 with notes on the review's changes.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.
Each item below says what the text said, what it says now, who wrote the earlier text, and whether the contributor pointed it out.
"Written by" names the commit that first carried the text.
A change that belongs to a choice of ours is labelled as one.

1. **The citation of Art. 177(2) in the description of `amendment date` (`tr-6100-seat.l4`).**
   Said: "Law No. 7251 Art. 177(2) took effect 2020-07-28".
   The deposit marks the paragraph as added to Law No. 6100 by Law No. 7251 Art. 18 (T:31, "Ek:22/7/2020-7251/18 md."), so the citation named the wrong law's article.
   Says now: "Art. 177(2) of Law No. 6100, added by Law No. 7251 Art. 18, took effect 2020-07-28".
   The comment above the date constant `Law 7251 effective date` in `tr-6100-rules.l4` says the same.
   Not changed: the reason text of the answer `amendment barred` still says "amendment predates Law No. 7251 (Article 177)", which is loose and not wrong, and which the assertions quote.
   Written by the contributor's first commit (`d38515601`).
   The contributor pointed it out.
   No answer changed.
2. **The comment above the first assertion on a suit filed before Law No. 7589 (`tr-6100-tests.l4`).**
   Said: "Pending pre-2026 partial claim requesting Art. 109(4) increase on 2026-08-01".
   The assertion below it is for a suit filed on 1 May 2026, which is in 2026 and before Law No. 7589, so "pre-2026" did not describe it.
   Says now: "Pending pre-Law No. 7589 partial claim requesting Art. 109(4) increase on 2026-08-01".
   The Fork F1 entry quotes the comment, and says that it has been corrected.
   Written by the contributor's first commit (`d38515601`).
   The contributor pointed it out.
   No answer changed.
3. **The names of the two answers for an allowed Art. 109(4) increase.**
   Said: `admissible with one-time claim increase and retroactive limitation tolling (Art. 109(4))`, and the same with the suffix " in a suit filed before Law No. 7589, on the reading that Art. 448(1) applies it".
   The words "retroactive limitation tolling" stood in 9 places in the `.l4` files (the two answers in `tr-6100-domain.l4` and `tr-6100-rules.l4`, one assertion in `tr-6100-tests.l4` and four in `tr-6100-tests-review.l4`) and in 5 places in these notes.
   The second sentence of Art. 109(4) says that limitation "dava tarihinden itibaren kesilmiş sayılır" (T:20), that is, it is deemed interrupted from the date of the suit; "tolling" is not a word of the deposit.
   Says now: `admissible with one-time claim increase and limitation deemed interrupted from the date of the suit (Art. 109(4))`, and the same with the same suffix; the words are those of T:20 (decided by Claude 2026-12-22, pending Meng's review).
   Where the phrase was replaced: the two answers, the five assertions that name them (`tr-6100-tests.l4` line 23, the contributor's, and `tr-6100-tests-review.l4` lines 20, 22, 23 and 49; only the name in the expected value changed), the row for Art. 109(4), second sentence, the Scope paragraph, and Fork F1.
   Where the old words remain: item 12 of "Changes made on review" quotes the subject of a commit and the "Old" line under it, so the old words stand there, and a line after it says that they were replaced later.
   Written by the contributor's first commit (`d38515601`), in its answer for an allowed increase; a review commit (`8349972a6`) copied the words into the second answer, for a suit filed before Law No. 7589.
   The contributor pointed out the word.
   The two answers are different values from before, so a caller that matches on the old names must use the new ones; what each answer says about admissibility did not change.
4. **A fraction accepted as the count of earlier amendments (`prior amendments by this party`).**
   Said: the question took any number, and read 0.5 as no earlier amendment (`amendment (ıslah) permitted`) and 1.5 and 2.5 as a second amendment (`amendment barred`), while a negative count was refused with `invalid negative count`.
   Art. 176(2) lets a party use ıslah "bir kez" (once, T:26), so the input counts occasions, and occasions are whole numbers.
   Says now: a fraction is refused with the new answer `invalid fractional count`, tested after the negative count and before the rule for a second amendment, so a negative fraction still gets `invalid negative count`; the `@desc` of the input says "a whole number".
   The test of a whole number is that rounding the count down gives the count back (`FLOOR`); it gives the same result on the three builds named under "Checks" (probe of 12 values).
   The answer type has one more value, `invalid fractional count`, which a caller that lists the values of the type has to handle; its name is decided by Claude 2026-12-22, pending Meng's review.
   Nine assertions are new in `tr-6100-tests-review.l4`: the counts 0, 1 and 2, the fractions 0.5, 1.5 and 2.5, 0.5 with the facts of a post-remand amendment, and the negative counts -1 and -0.5 (the last two keep their answer).
   Written by the contributor's first commit (`d38515601`).
   The contributor pointed it out.
   The answers for a fraction changed (0.5 from permitted, 1.5 and 2.5 from barred); no answer for a whole number changed.
5. **The sentence about Fork F1 at the end of the other reading in the waiver answer (`tr-6100-rules.l4`).**
   Said: the text of the other reading ended "in a suit filed before 31 July 2026 Fork F1 applies as well" in every case where the answer names it, including a suit filed on 1 August 2026, where Fork F1 does not apply.
   Says now: the sentence is added only where the suit was filed before 31 July 2026; for a suit filed on or after that day the text ends "(NOTES.md, Fork F2)".
   The text has two forms, in two named values, and the rule chooses by the filing date (the same date test as the answer of Fork F1).
   Two assertions are new, for a suit filed on 30 July 2026 (with the sentence) and on 31 July 2026 (without it); the expected values of three assertions changed in their text, which they now spell out: `tr-6100-tests.l4` line 28 (the contributor's) and `tr-6100-tests-review.l4` lines 36 and 38.
   Written by a review commit (`657e03598`).
   The contributor did not point it out.
   The answer's constructor is the same; only the text of its `other reading` changed, for a suit filed on or after 31 July 2026.

## Readings pointed out by the contributor

On 2026-12-22 the contributor commented on pull request #125 on the forks of the register.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.
Each entry says what the contributor pointed out, and what was changed or recorded.
Where their view differs from the default, the default changed (Fork F4); where it agrees with the default, the default is unchanged, their view is recorded in the fork's entry with the source they name, and a question for them is among the open questions.
We have not read the decisions they cite.

1. **Fork F4 (their comment on pull request #125, 2026-12-22).**
   Pointed out: testing the repealed Art. 109(2) by the filing date alone, in a suit still pending, conflicts with the General Assembly of Civil Chambers applying the repeal at once, and they cite Yargitay HGK 02.03.2016, E. 2014/19-732 (E. 2014/732 in the official database), K. 2016/227 and Yargitay HGK 08.07.2020, E. 2017/258, K. 2020/543, para. 24; they suggest that the filing date and the date of evaluation be separate, with immediate application the default.
   Changed: the default.
   A partial claim filed before 11 April 2015 is no longer `inadmissible` for an amount that is undisputed or clearly determined; the question has nine inputs and not ten; the contributor's assertion in `tr-6100-tests.l4` for a filing on 10 April 2015 now expects the admissible answer.
   Six assertions in `tr-6100-tests-review.l4` are for the repeal: a filing on 10 April 2015, which existed and expects a new answer, and five new ones, for a filing on 1 January 2014 and, with an increase requested on 1 August 2026, for filings on 10 and 11 April 2015 without and with a waiver.
   Not built: a date of evaluation as an input, because the question is taken to be asked after 11 April 2015 (decided by Claude 2026-12-22, pending Meng's review; see also "Open work pointed out by the contributor", item 5).
   The earlier reading stays in the entry as the other reading, with the words for it and the deposited text of Art. 448(1) as its licence.
2. **Fork F2 (their comment on pull request #125, 2026-12-22).**
   Pointed out: a valid express waiver closes Art. 109(4) for good, the other reading should be removed, and the input should stand for a valid, express, substantive waiver (Arts. 307, 309 and 311).
   Recorded: their view in the entry, and Open question 8.
   No answer, input or description changed; the answer still names the other reading, while the open question on it is open.
   The point about the input is also in "Open work pointed out by the contributor", item 2.
3. **Fork F3 (their comment on pull request #125, 2026-12-22).**
   Pointed out: Art. 93, read with Law No. 2429 Art. 3 and Law No. 657 Art. 99, extends a Saturday or Sunday last day to the next working day, and the other reading is unnecessary.
   Recorded: their view in the entry, and Open question 9.
   No answer, input or description changed.
4. **Fork F5 (their comment on pull request #125, 2026-12-22).**
   Pointed out: keying on the date of the amendment act is correct, and they cite two Unification Decisions and a decision of the 9th Civil Chamber.
   Recorded: their view in the entry, with the two 3rd Civil Chamber decisions named on secondary pages as contrary to it, and Open question 10.
   No answer, input or description changed.
5. **Fork F6 (their comment on pull request #125, 2026-12-22).**
   Pointed out: each party has one amendment right independently, and the shared-right reading can be removed.
   Recorded: their view in the entry, and Open question 11.
   No answer, input or description changed.

**Their reply on pull request #169 (2026-12-22).**
They agree with the revised default of Fork F4 and with the nine-input design, and found nothing to change in the five corrections merged in pull request #163.
They give the judgments on the portal of the Ministry of Justice, which we have not read: HGK 2 March 2016, E. 2014/732, K. 2016/227 (https://mevzuat.adalet.gov.tr/ictihat/232611800; the official database lists it without the "19-" that these notes carried) and HGK 8 July 2020, E. 2017/258, K. 2020/543 (https://mevzuat.adalet.gov.tr/ictihat/607578300; they say its paragraph 20 names Law No. 6444 where Law No. 6644 is meant).
On the judgment of 2 March 2016 they say that the first-instance court had dismissed the partial claim in 2012, that the General Assembly quoted Art. 448(1), including its proviso on completed acts, and held that the repeal of Art. 109(2) applies to pending cases, and that by majority it reversed the decision and directed the court to consider the merits; they say it therefore addresses the provision on which the other reading in Fork F4 relies.
On the judgment of 8 July 2020 they say that the statement of claim was dated 26 March 2013 and that the first-instance court maintained its dismissal on 17 March 2015, before the repeal took effect (paragraphs 4 and 9), that the General Assembly unanimously reversed that decision, and that paragraph 24 relies on the repeal of Art. 109(2) and on the immediate application of procedural amendments without citing Art. 448(1) by number.
They also list public copies of the judgments, one of which gives the number of the 2020 judgment as E. 2017/15-258.
As a qualification they name HGK 2 March 2016, E. 2014/439, K. 2016/207 (https://mevzuat.adalet.gov.tr/ictihat/185748100), which treated the former wording as applicable but allowed the partial claim because the amount was disputed; they still take immediate application to be the better-supported reading.
They give as their reason that the judgment of 2 March 2016, E. 2014/732, reasons expressly from Art. 448(1), and that the 2020 judgment is later and unanimous.
They ask that the phrase "not yet decided" be written "proceedings still pending on 11 April 2015, including those pending on appeal", so that it cannot be read as leaving out an appeal, and that two test comments and one assertion be changed.
We changed: that phrase, in these notes, in the description of `filing date`, in the comments of the rules and in the comments of the tests; the two comments of `tr-6100-tests-review.l4` for a filing on 10 April 2015 and on 1 January 2014, which no longer say that the amount is undisputed or clearly determined; and the assertion for 10 April 2015 in that module, which now passes TRUE for the Art. 107(1) input (a partial claim ignores it) and expects the answer it expected before.
No answer, input or default changed.
They accept that an evaluation as of a date before 11 April 2015 stays documented future work.

## Open work pointed out by the contributor

The contributor's second comment points at five things that this encoding does not do.
None of them is built; each is listed here so that it is not lost, and each is the contributor's point.

1. The contributor pointed out that whether limitation is deemed interrupted for an amendment completed before 31 July 2026 is a separate question from whether a new increase request is admissible, and cited a 2026 decision of the Court of Cassation's General Assembly of Civil Chambers; this is not built, because the encoding computes no limitation (Art. 109(4), second sentence, is `inert` in the coverage table) and the decision is not in the deposit.
2. The contributor pointed out that the waiver input should stand for a valid, express and substantive waiver, naming Arts. 307, 309 and 311; this is not built, because the description of `expressly waived remaining portion` says only "expressly" and those articles are not in the deposit.
3. The contributor pointed out that the limit in the second sentence of Art. 177(2) should show in the answer itself and not only in the description of the input; this is not built, because the answer `amendment permitted after remand/reversal (Article 177(2))` would have to change, and with it the contributor's assertion at `tr-6100-tests.l4` line 35.
4. The contributor pointed out that the encoding should guard the date from which the Code applies, which they give as 1 October 2011 (Art. 451); this is not built, because the deposit holds neither that article nor that date (Limits, "No lower date").
5. The contributor suggested separating the filing date from the date of evaluation, with immediate application of the repeal of Art. 109(2) the default; the default is built and the date of evaluation is not, because the question is taken to be asked after 11 April 2015 and the bar is no longer applied (Fork F4); it would be needed to answer for a day before 11 April 2015.

## Limits

Places not changed: each is a place where the answer is narrower than the question reads, or where a claim has no source in the deposit.
Probes were run on `l4` main 1.7.119 and, for the first two, on the unstable prerelease too, with the same answers.

- **The Art. 93 extension is whatever number the caller types** (Fork F3).
  Served 1 May 2026, filed 20 May 2026, extension 5 is answered `timely` OF 0.
- **An Art. 107 claim ignores two inputs that Art. 107(2) would use.**
  `increase request date` and `investigation phase still open` are accepted for a claim of the Art. 107 kind and change nothing: filed 30 July 2026, increase requested 1 September 2026, investigation closed, is answered `admissible as indefinite-debt claim`.
  Only the chronology check (an increase request before the filing) applies to both kinds.
  This follows from Art. 107(2) being `deferred` in the coverage table.
- **No lower date.**
  The deposit prints the date of acceptance (2011-01-12) and of the Gazette (2011-02-04) of the Code (T:2) and does not say when it came into force, so the encoding answers for any filing date: an indefinite-debt claim filed on 1 January 2005, with the claimant not expected to fix the amount exactly and the relationship and minimum stated, is answered `admissible as indefinite-debt claim`.
- **The post-remand answer omits its limit, and the question's description says so.**
  `amendment permitted after remand/reversal (Article 177(2))` does not say that the position created by complying with the reversal cannot be undone (second sentence of 177(2), `out-of-scope` in the coverage table).
  The `@desc` of the input `post-remand investigation act performed` quotes the sentence and says the answer does not apply it; the answer itself is unchanged, because a new answer text would change the contributor's assertion for it.
- **A period is counted as the service date plus 14 days** (Open question 4), and the answer works in whole days: the end of working hours (Art. 93) is not modelled.
- **The amending laws have no `@ref`.**
  The rows for Laws No. 7251 and 7589 rest on date constants and branches, and the rows for Law No. 6644 on a comment of the rules (Fork F4); none of those laws' articles is quoted or cited with a locator.
  The original Arts. 93(1), 107(1), 109(2) and 448(1) are quoted, and the rules that use them cite a locator into the historical file.
- **An appeal filed before the service date is answered `invalid chronology or negative holiday extension`.**
  The deposit says only that the period starts on service (T:42-43, T:49-50); it does not say what a petition filed before service is.
  The answer is the contributor's choice and says nothing of what the law makes of such a petition.
- **The holiday in the Art. 93 test is not in the deposit.**
  The comment above the test with service on 9 April 2026 calls 23 April 2026 "National Sovereignty Day, official holiday"; no holiday law is deposited.
  The test shows only the arithmetic, with the extension of 1 typed by the caller.
- **Tests that are missing:** an indivisible claim (Art. 109(1)); an amendment on or after 28 July 2020 with the first investigation ended and no post-remand step; an appeal one day late with an extension; and the answers for impossible input (increase request before the filing, a filing before the service or a negative extension).
  `tr-6100-tests-review.l4` tests Art. 109(4) with the investigation closed, a suit filed on or after 31 July 2026 with an allowed increase, and an Art. 107 claim whose claimant could be expected to fix the amount.
- **The `checks` record said "identical on main" for a run whose two builds are recorded as the same one.**
  The recorded command was `L4=l4 L4_MAIN=l4 ./check.sh`, and `l4_build` and `main_build` are both 1.7.119 (main, 48f25ea, 2026-12-20).
  The section "Checks" says which builds were compared.

## Open questions

For someone who knows Turkish civil procedure, or who maintains this encoding.
Questions 1 and 2 are points the review found and holds, because the text they depend on is not in the deposit; the notes say nothing more about them and no rule, input or answer was changed for them.
How each question was handled was decided by Claude 2026-12-22, pending Meng's review.

1. **Held: a judicial recess.**
   The review found that the encoding does not take a judicial recess into account in the appeal-period answer.
   The point is held until the text is deposited: nothing in the deposit says whether there is a recess or what it does to a period, so these notes neither state nor encode it, and the answer of `Is my civil appeal timely under Articles 345 and 361` should not be read as allowing for one; the question's text says that the answer takes no judicial recess and no earlier or special period into account.
2. **Held: the cassation period for earlier decisions.**
   The review found a point about the period for a cassation appeal against a decision given before an earlier date, which the encoding does not take into account: it gives the two weeks of the deposited Art. 361(1) for every service date, and the review found that the period for earlier decisions may differ.
   The text of that earlier period is not in the deposit, so the point is held; the answer for a cassation appeal against an old decision should not be relied on until it is deposited, and the question's text says that the answer takes no earlier or special period into account.
3. **Is a suit filed on 31 July 2026 itself "before" the repeal?**
   Temp. Art. 1(10) keeps Art. 107 "yürürlükten kaldırılma tarihinden önce açılan davalar bakımından" (H:44), for suits opened before the date of the repeal.
   The encoding treats a filing on 31 July 2026, the day of publication, as after the repeal (tested: 30 July admissible, 31 July inadmissible).
   The deposit does not say from what hour the repeal took effect.
4. **How is a period of two weeks counted?**
   Arts. 345(1) and 361(1) say that the period starts on service (T:42-43) and runs "tebliğ tarihinden itibaren iki hafta içinde" (T:49-50).
   The encoding takes the last day to be the service date plus 14 days, and tests it on 1 May 2026 (last day 15 May).
   The deposit holds no rule on how a period is counted.
5. **Is the claim about Court of Cassation unification decisions right?**
   The contributor's note says that an amendment was barred after the end of the investigation before Law No. 7251 as "settled by Court of Cassation Unification of Case-Law decisions".
   Those decisions are not in the deposit and were not checked; the encoding's answer for that period rests on Art. 177(1) alone.
6. **The seven forks.**
   Each of F1 to F7 asks a lawyer which reading is right, with the words for each in the register.
7. **Should the other answers name the reading they apply?**
   The answers for F1 and F2 do, wherever the readings differ; the answers for F3 to F6 do not, and none of the six readings is an input.
   F3 is in the `@desc` of its input, F4 in the `@desc` of `filing date` and F6 in the wording of its answer; F5 would take a clause in a `@desc`, and the review left it in the notes (decided by Claude 2026-12-22, pending Meng's review).
8. **Fork F2: which decision or commentary holds that a valid express waiver closes Art. 109(4) for good?**
   The contributor holds that a waived remainder cannot be revived through Art. 109(4); the default is the same.
   We would like to cite a source for it: is there a decision or a commentary that deals with a waiver under Art. 109(3) and Art. 109(4), and which of Arts. 307, 309 and 311 says what makes a waiver valid and express?
9. **Fork F3: which decisions hold that a last day on a Saturday or a Sunday moves to the next working day?**
   The contributor reads Art. 93 with Law No. 2429 Art. 3 and Law No. 657 Art. 99 and describes the result as settled practice; the default is the same.
   We would like to cite the decisions: which are they, for a Saturday and for a Sunday?
10. **Fork F5: which of two lines of decisions does the contributor hold to be the Court of Cassation's present view?**
    The contributor holds that the date of the amendment act decides, citing the two Unification Decisions and the 9th Civil Chamber decision named at Fork F5; two decisions of the 3rd Civil Chamber are named on secondary web pages as contrary to that view; none of them was read by us.
    Which line should the encoding follow for an amendment made after a reversal?
11. **Fork F6: which decision or commentary holds that each party has one amendment right of its own?**
    The contributor holds that each party has one amendment right independently; the default is the same.
    We would like to cite a source for it: is there a decision or a commentary on Art. 176(2) that says whether the right is one for each party or one for the parties together?
12. **Fork F4: where can each of the two General Assembly decisions be read?**
    The contributor cites Yargitay HGK 02.03.2016, E. 2014/19-732 (E. 2014/732 in the official database), K. 2016/227 and Yargitay HGK 08.07.2020, E. 2017/258, K. 2020/543, para. 24 for applying the repeal of Art. 109(2) at once to pending actions; we have not read them.
    Where can each of them be read?
    Answered by the contributor in their reply on pull request #169 (2026-12-22): both are on the portal of the Ministry of Justice, the first at https://mevzuat.adalet.gov.tr/ictihat/232611800 and the second at https://mevzuat.adalet.gov.tr/ictihat/607578300; we have not read them.

## Before trusting this encoding

Nobody has reviewed the encoding or this review as a whole (HG1 and HG2 are not sought: see `encoding.json`).
The points for one:

1. A judicial recess is not taken into account (held, Open question 1).
2. The cassation period for earlier decisions is not taken into account (held, Open question 2).
3. The readings of Forks F1 to F7, and the question of the day of publication (Open question 3).
4. Special laws that set another period for an appeal (the third sentence of Art. 345(1), `out-of-scope`), and monetary appeal floors (Arts. 341 and 362 in the contributor's notes, not deposited).
5. The limit in the second sentence of Art. 177(2), which the answer does not carry.
6. Art. 107(2), in its 2011 text and as replaced by Law No. 7251, which has no rule (`deferred`).
