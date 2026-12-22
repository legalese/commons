# Notes — Turkish Code of Civil Procedure (Law No. 6100 / HMK)

## About this review (2026-12-22)

The contributor `mfurkanakinci` made this encoding.
It was reviewed for Commons on 2026-12-22 with the help of Claude, an AI model, and **no Turkish lawyer has read the review**: every reading of Turkish law in the fork register and in the open questions below is a question for a lawyer, not a ruling.
The review's changes sit on top of the contributor's own commit as separate commits, so that their commit and authorship stay.
The review changed no rule, no `@desc` and no test; the section "Changes made on review" lists what it did change, which is these notes and `encoding.json`.
The deposited statute text is the contributor's, exactly as fetched; nothing under `../../registers/` was changed.

## Source text

Two files are deposited in `../../registers/source-bundle/`.
Line numbers in this file are lines of these files: `T:N` is line N of `tr-6100-tr.txt`, and `H:N` is line N of `tr-6100-historical-tr.txt`.

- `tr-6100-tr.txt` (52 lines): the consolidated extract of Articles 107, 109, 176, 177, 345 and 361 from Mevzuat Bilgi Sistemi, retrieved on 2026-12-20.
- `tr-6100-historical-tr.txt` (50 lines): the original 2011 text of Arts. 93, 107, 109 and 448, and extracts of Law No. 6644 (Arts. 4-5), Law No. 7251 (Arts. 7 and 63) and Law No. 7589 (Arts. 19-20, Temporary Art. 1 and Art. 26).

Both files match the `sha256`, byte and line counts recorded beside them (checked on 2026-12-22 with `shasum -a 256` and `wc`).
The text is exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.
All 25 `src:` quotations in the rules are lines of `tr-6100-tr.txt`; no quotation cites the historical file.

## Temporal vintages modelled

1. **Law No. 6644 (`2015-04-11`) — Article 109(2) repeal.**
   Before 11 April 2015, Article 109(2) barred partial claims (*kısmi dava*) when the amount of the claim was undisputed or clearly determinable (H:11).
   Law No. 6644 Art. 4 repeals it (H:19) and Art. 5 puts the law into force on publication (H:21; Gazette of 11 April 2015, H:18).
   After the repeal, divisible claims may be brought partially regardless of determinability.
2. **Law No. 7251 (`2020-07-28`) — Article 177(2) post-remand *ıslah*.**
   Before 28 July 2020 the encoding reads Article 177(1) alone ("Islah, tahkikatın sona ermesine kadar yapılabilir", T:30): an amendment (*ıslah*) is barred once the first-instance investigation phase has ended.
   The contributor's earlier note added that this was "settled by Court of Cassation Unification of Case-Law decisions"; those decisions are not in the deposit and were not checked for this review.
   Article 177(2) allows an amendment after a Cassation reversal (*bozma*) or a regional appellate removal (*kaldırma*), if the first-instance court performs an investigation act, until that investigation ends, and the position that arose by complying with the reversal cannot be undone (T:31-35).
3. **Law No. 7589 (`2026-07-31`) — Article 107 repeal and Article 109(4).**
   Law No. 7589 repealed the indefinite-debt claim (*belirsiz alacak davası*, Art. 107) and added Article 109(4): in a suit for only part of a claim, the claim may be raised once, up to the end of the investigation, free of the ban on expanding the claim, and limitation is treated as interrupted for the increased part from the date of the suit (T:17-20).
   Temporary Article 1(10) of Law No. 7589 keeps the repealed Article 107 for suits opened before the repeal (H:44).
4. **Arts. 345(1) and 361(1) have one vintage**: the consolidated text retrieved on 2026-12-20, applied to every service date.
   The deposit holds no earlier text of either article.

The dates used are the dates of publication in the Official Gazette, not the dates printed in the consolidated notes.
The notes at T:6 and T:17 print 16/7/2026, at T:31 22/7/2020, and at T:12 1/4/2015, which are the dates of acceptance of Laws No. 7589, 7251 and 6644 (H:29, H:23, H:18).
Law No. 7251 Art. 63 and Law No. 6644 Art. 5 put those laws into force on publication, and Law No. 7589 Art. 26(1)(c) (H:49-50) does so for every article of it that (a) and (b) do not name, Arts. 19 and 20 among them; the Gazette dates are 28 July 2020, 11 April 2015 and 31 July 2026 (H:23, H:18, H:29).

## Scope

**Encoded:** the paragraphs that the coverage table below marks `encoded`.
That is Article 93(1) as a number of extra days typed by the caller; Article 107(1) as it stood until Law No. 7589 repealed it, with the repeal; Article 109(1)-(4), with (2) as it stood until Law No. 6644; Article 176(2); Article 177(1) and the first sentence of 177(2); Article 345(1), first two sentences; Article 361(1), the period; and Article 448(1) only as the text behind Forks F1, F4 and F5.

**Not encoded:** every other paragraph of the deposited articles, each marked `inert`, `out-of-scope` or `deferred` with a reason in the coverage table; Article 107(2) in either version; limitation periods; special laws that set other appeal periods; jurisdiction, evidence, monetary appeal thresholds (the contributor's notes place them in Arts. 341 and 362, which are not deposited) and enforcement.
The deadline answers take no judicial recess into account; this is held (see "Open questions").

## Seat

Primary seat: the civil litigant (`tr-6100-seat.l4`), with three exported questions: whether a partial or indefinite-debt claim may be filed (Arts. 107 and 109), whether an amendment (*ıslah*) is still open (Arts. 176 and 177), and whether an appeal is in time (Arts. 345 and 361, with the extension of Art. 93).

## Provision coverage table

One row for each paragraph (*fıkra*) of each deposited article, in the order of the deposit; where one paragraph has parts with different dispositions, each part has a row.
The deposit prints the paragraph numbers; the consolidated Art. 107 is only its repeal note (T:6).
The headings are the consolidated file's; the historical file prints none of its own (its four bare lines are discussed under "Deposit artefacts").
Dispositions: `encoded` (a rule or an input carries it), `inert` (quoted or noted but nothing to compute), `out-of-scope` (with the reason), `deferred` (operative and encodable from the deposit, not done).
Dispositions on this review's rows were decided by Claude 2026-12-22, pending Meng's review.

### Law No. 6100, consolidated text (`tr-6100-tr.txt`)

#### Art. 107 — Belirsiz alacak davası

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 107 (only the repeal note) | T:6 | encoded | For a filing date on or after 31 July 2026 the answer is `inadmissible` "Article 107 indefinite-debt claim was repealed by Law No. 7589 effective 2026-07-31". The repealed text is in the rows from the historical file below. |

#### Art. 109 — Kısmi dava

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 109(1) | T:10-11 | encoded | A partial claim needs a divisible subject matter: input `subject matter is divisible`; otherwise `inadmissible` "Article 109(1) requires a divisible subject matter". |
| 109(2) | T:12 | encoded | Repealed by Law No. 6644 Art. 4, so the consolidated text keeps only the note. The text before the repeal is encoded from H:11 (row below). |
| 109(3) | T:14-16 | encoded | An express waiver of the remainder when the suit is opened gives `admissible with express waiver of remaining portion (Art. 109(3))`; without one, `admissible without implied waiver of remainder`. Its effect on 109(4) is Fork F2. |
| 109(4), first sentence | T:17-19 | encoded | One increase in the same suit, up to the end of the investigation, free of the ban on expanding the claim: inputs `already used Art 109(4) increase` and `investigation phase still open`. Only an increase requested on or after 31 July 2026 gets it, whenever the suit was filed (Fork F1). |
| 109(4), second sentence | T:19-20 | inert | Limitation is treated as interrupted for the increased part from the date of the suit. The words are in the name of the answer (`retroactive limitation tolling`); no limitation period is computed, because none is deposited. |

#### Art. 176 — Kapsamı ve sayısı

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 176(1) | T:24-25 | inert | Each party may amend the procedural acts it has made, in part or in whole. The question asks whether a party may still use that right, so the right itself is assumed and no input depends on it. |
| 176(2) | T:26 | encoded | Only one amendment in the same suit: input `prior amendments by this party`; one or more gives `amendment barred`. The encoding counts per party (Fork F6). |

#### Art. 177 — Islahın zamanı ve şekli

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 177(1) | T:30 | encoded | Amendment until the end of the investigation: input `initial investigation phase ended`. |
| 177(2), first sentence | T:31-34 | encoded | After a reversal or removal and the return of the file, an amendment is possible until the investigation ends if the first-instance court takes an investigative step: inputs `post-remand investigation act performed` and `post-remand investigation phase ended`. Only for an amendment dated on or after 28 July 2020 (Fork F5). |
| 177(2), second sentence | T:34-35 | out-of-scope | "Ancak bozma kararına uymakla ortaya çıkan hukuki durum ortadan kaldırılamaz": the position created by complying with the reversal cannot be undone. Whether a given amendment would undo it depends on what the amendment asks for and on what the compliance created, which the three inputs cannot say; the contributor treated it as a case-specific judicial determination. The answer `amendment permitted after remand/reversal (Article 177(2))` does not carry the limit (see "Limits"). |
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
| 107(1) | H:5 | encoded | Where the claimant cannot be expected to fix the amount or value exactly at filing, or it is impossible, the claimant may bring an indefinite-debt claim by stating the legal relationship and a minimum amount or value: inputs `amount was undisputed or determinable` (TRUE gives `inadmissible`) and `legal relationship and minimum amount stated`. It applies to a filing date before 31 July 2026 (Temp. Art. 1(10) of Law No. 7589). |
| 107(2) | H:6 | deferred | When the other side's information or the investigation lets the amount be fixed, the claimant may raise the request free of the ban on expanding the claim. No rule: for a claim of the Art. 107 kind the inputs `increase request date` and `investigation phase still open` are accepted and ignored (see "Limits"). Replaced from 28 July 2020 by Law No. 7251 Art. 7 (row below). |
| 107(3) | H:7 | out-of-scope | A declaratory suit may also be brought where a suit for part performance could be, and a legal interest is then presumed. The question is about the claim for performance, not a declaratory suit. Repealed by Law No. 7251 Art. 7 (H:24). |

#### Art. 109

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 109(1) | H:10 | encoded | The same words as T:10-11. |
| 109(2) | H:11 | encoded | "Talep konusunun miktarı, taraflar arasında tartışmasız veya açıkça belirli ise kısmi dava açılamaz": no partial suit if the amount is undisputed or clearly determined. Input `amount was undisputed or determinable`; applied to a filing date before 11 April 2015 (Law No. 6644 Arts. 4-5; Fork F4). |
| 109(3) | H:12 | encoded | The same words as T:14-16. |

#### Art. 448

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 448(1) | H:15 | encoded (as a reading) | "Bu Kanun hükümleri, tamamlanmış işlemleri etkilememek kaydıyla derhâl uygulanır": the Code's provisions apply at once, without affecting completed acts. No rule quotes it and no input stands for it; it is the text behind the readings of Forks F1, F4 and F5. |

### Law No. 6644 (`tr-6100-historical-tr.txt`, H:18-21)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| Art. 4 | H:19 | encoded | Repeals Art. 109(2): constant `Law 6644 effective date`. |
| Art. 5 | H:21 | encoded | In force on publication, 11 April 2015 (the Gazette date, H:18): the same constant. A filing on 11 April 2015 is after the repeal (tested). |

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

## Deposit artefacts

Recorded, not edited: a deposit stays exactly as fetched.

- `tr-6100-historical-tr.txt` lines 3, 8, 13 and 16 are bare lines ("Kesin süre", "İnşaî dava", "Davaların yığılması", "Yönetmelik") that follow the original Arts. 93, 107, 109 and 448 and are not paragraphs of them.
  They look like margin headings of articles that follow, which the extract did not include.
  The encoding quotes none of them and the coverage table has no row for them.

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-6100-historical-tr.txt`: the original Law No. 6100 Arts. 93, 107, 109 and 448; Law No. 6644 Arts. 4-5; Law No. 7251 Arts. 7 and 63; Law No. 7589 Arts. 19-20, Temporary Art. 1(1)-(10) and Art. 26.

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **4 modules; 0 errors; 16 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-6100-tr.txt *.l4: 25 src: lines, 3 runs, 3 locators, 0 problems`.

## Before trusting this encoding

- **Before trusting this encoding:** Independent Turkish civil-procedure review (HG1), monetary appeal floors (Arts. 341 & 362), judicial recess (Arts. 102–104), and case-specific vested-right preservation under Art. 177(2) sentence 2 are out of scope.
