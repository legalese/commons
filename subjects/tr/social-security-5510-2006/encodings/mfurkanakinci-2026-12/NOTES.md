# NOTES — Turkish Social Insurance and General Health Insurance Law (Law No. 5510)

## About this review (2026-12-22)

The contributor `mfurkanakinci` made this encoding.
It was reviewed for Commons on 2026-12-22 with the help of Claude, an AI model, and **nobody has reviewed the encoding or the review as a whole**: every reading of Turkish law in the fork register and in the changes below is a question for a lawyer, not a ruling.
The fixes sit on top of the contributor's own commit as separate commits, so that their commit and authorship stay.
Where the text does not settle a reading, the contributor's reading stays the default and the other reading is recorded in the fork register; the section "Changes made on review" lists each change with its old and new answer.
The deposited statute text is the contributor's, exactly as fetched; nothing under `../../registers/` was changed.
New rulings below read "decided by Claude 2026-12-22, pending Meng's review", or the same with 2026-12-23.
On 2026-12-23 three results were changed after the contributor's comment on pull request #128: how the age is counted (R2, fork F9), the 55 of Article 28(7) (fork F7) and who paragraphs 2 and 3 of Article 28 reach (R3, R4).
That comment cites circulars of the Social Security Institution (SGK) and a regulation: the circulars have not been read for this encoding, so what it says about them is the contributor's statement, cited by the section and page the comment gives.
The section "Changes made on 2026-12-23" lists the changes.
The contributor's comment on pull request #181, also of 2026-12-23, asked for further changes; the ones made are in the same section: the answers for a person first insured from May 2008 on (R6, change 36) and the date deciding before May 2008 as well (R4, change 37).
Later on 2026-12-23 the seven routes of the temporary articles that those comments name were encoded (T1 to T7), after the articles were read on the official page.
The section "Routes of the temporary articles" says what the Law's words give, what we added to the contributor's table and what stays open (questions 12 to 24), and changes 42 to 74 list the commits.
On 2026-12-24 four grants were replaced by "not decided" after the contributor's comment on pull request #194 (changes 75 to 78); a section with one row for each point of that comment says which were taken and which wait for a text that we do not hold.
On the same day the Gazette page of 8 May 2008, which prints Law No. 5754, was read, and three changes rest on it (changes 81 to 83).
A claim from 30 April 2008 can have the grant of Temporary Article 9, first paragraph, and a person first insured from the commencement to 31 December 2008 has the days of items (d) and (e) of Temporary Article 6, seventh paragraph, for a claim before 15 January 2025 as well: both give grants that the encoding did not give before.
The other provisions came into force at the beginning of October 2008, so that many answers that named two readings of the commencement are plain, and any other claim before that month is "not decided".
A last change (change 86) makes a grant of Article 28(5) name the two readings of the commencement where it had not.

## Method

- **Sources.** The contributor deposited the consolidated text of Article 28 and Temporary Article 95 of Law No. 5510 from Mevzuat Bilgi Sistemi (`../../registers/source-bundle/tr-5510-tr.txt`, 78 lines) and a companion extract of Law No. 7438, which inserted Temporary Article 95 (`tr-5510-historical-tr.txt`, 6 lines).
  Line numbers (`src:N`) in this file and in the L4 are lines of those files.
  The recorded `sha256`, byte and line counts of both files match the files (checked 2026-12-22).
  Lines 1, 2, 4 and 67 of the main file are headings and header lines, not paragraphs of the article.
  The deposit has no paragraph numbers except in cross-references that fix the second paragraph of Article 28 (lines 9, 25, 41-42, 45); the other numbers are counted from the layout of the lines and agree with the contributor's citations (28(8), 28(9), 28(10)).
- **Structure (the contributor's).** A domain module of nouns, one rules module, one seat (the insured worker) and a tests module; the review added two more test modules (`tr-5510-tests-review.l4` and `tr-5510-tests-temporary-articles.l4`).
  Each rule carries an `@ref` with a `src:` locator and the quoted lines, checked by `srcrefs.py`.
- **How the review worked.** Read every file against the deposit; ran every module on `main` 1.7.119 and on the unstable prerelease of 2026-12-18; for each point, wrote the test from the words of the article first and kept the failing run; then made the smallest change, in its own commit.
  Tests added on review are in `tr-5510-tests-review.l4`, and those of the routes of the temporary articles in `tr-5510-tests-temporary-articles.l4`; a contributor's test was edited only where the fix changed what it must call or what it expects, and each edit is listed below.
- **How the routes of the temporary articles were added (2026-12-23).** Read the articles on the official page; for each route, wrote the tests from the Law's words with the arithmetic beside each, ran them on the code before the route and kept the count that failed, then added the route in its own commit; ran every module on both builds after each commit (changes 42 to 74).
- **Thanks.** We thank the contributor: their table of four cases and an example, in the comment on pull request #181, led us to read the temporary articles, and the routes of this encoding (T1 to T7) exist because of it; the cases they gave are tests, and where the Law's words gave another answer the change is listed below.
- **Dialect.** The target is `main` (`encoding.json`): the files read the same on `main` 1.7.119 and on the unstable builds, and use no `REFUSE`.

## Scope

**Encoded:** the paragraphs that the coverage table marks `encoded`.
That is Article 28(2) to (10) as the conditions of the old-age pension of an insured person first insured under this Law (the age limits and their 2036-2048 phase-in, the day counts, the disability, work-capacity-loss, mining and early-ageing routes, the credit of the woman with a severely disabled child, the written claim and the self-employed insured's debt), Temporary Article 95(1) (the age waiver of Law No. 7438), and seven routes of the temporary articles of the Law that give a pension on other days, years or ages (T1 to T7: the section "Routes of the temporary articles", read on the official page and not deposited).
The first insured date decides, and the caller's answer to "first insured under this Law" does not (R4).
For a person first insured before 2008-05-01, whether the caller says TRUE or FALSE, an answer that rests on paragraph 2, 3 or 6 is "not decided", and a grant under paragraph 4, 5 or 7 is kept with the reading named (R3, R4, F8), unless the facts meet a route of the temporary articles, whose grant is then the answer (T1 to T7); from 2008-05-01 the answer is that of Temporary Article 7, ninth paragraph, and of R6.
From 2008-05-01 to 2008-09-30 a person who meets paragraph 2 or 3 has that grant, plain, whatever else the person reports; only a person who meets neither is looked at for the other routes: a grant under paragraph 4, 5 or 7 names the reading, paragraph 6 is "not decided", and a refusal of a person who reports a disability from before first working, a work-capacity loss of 40% or more or underground work is "not decided"; a person who meets one of the routes of the temporary articles has that route's grant in place of those answers (R6, T1 to T7).
From 2008-10-01, the first day of the month in which Article 28 came into force ("the beginning of October 2008", F10), Article 28 applies as a whole, except that a refusal of an Article 4(1)(a) insured who reports a disability or a work-capacity loss of 40% or more is "not decided" (R6), after the routes of the temporary articles have been tried (T1 to T7).
No benefit amount is computed.

**Not encoded:** the lump-sum payment of Article 28(1)(b); the control examination and the regulation named in Article 28(5) and (11); the paragraph of Temporary Article 95 that the deposit marks repealed; the rules of the earlier laws themselves, and the provisions of the temporary articles that were read and not encoded (the section "Routes of the temporary articles", "Read and not encoded"); provisions that are not in the deposit (see Open questions); and every article of the Law other than the two deposited and the provisions of the seven routes (read on the official page and not deposited).

## Seat

**The insured person claiming an old-age pension (`tr-5510-seat.l4`).**
One question, `check pension eligibility under Law 5510`, answers three things from one set of facts: the Article 28 answer (with the Article 28(8) credit wired in), the Temporary Article 95 answer, and the Article 28(8) credit on its own.
The function has 24 inputs: 20 before 2026-12-23 and four added for the routes of the temporary articles (the disability shown before starting work, T6; the continuity, the premium days and the calendar years of Temporary Article 9, fifth paragraph, item (a), T7).
The contributor named no other seat.

## Provision Coverage Table

One row for each paragraph of each deposited article, and one for each line group of the historical file.
Dispositions: `encoded` (a rule or an input carries it), `inert` (quoted or noted but nothing to compute), `out-of-scope` (with the reason), `deferred` (operative and encodable from the deposit, not done).
No row is `deferred`.
Dispositions on this review's rows were decided by Claude 2026-12-22, pending Meng's review.
Every row marked `encoded` is reached by an `@ref` locator in the L4 files, and `srcrefs.py` checks that the quotation under each locator is in the deposit and that every locator lies inside quoted lines; it does not check that a locator names the right provision.

### Article 28 — Yaşlılık sigortasından sağlanan haklar ve yararlanma şartları

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 28(1)(a) | 6-7 | inert | The list of rights names the old-age pension (`yaşlılık aylığı`), whose conditions are in paragraphs 2 to 10; there is nothing to compute in the line itself. |
| 28(1)(b) | 8 | out-of-scope | The lump-sum payment (`toptan ödeme`): the deposit says only that it is a right and holds no condition for it, so there is nothing to compute from the deposit. |
| 28(2), opening words | 9-10 | encoded | "İlk defa bu Kanuna göre sigortalı sayılanlara": the input `first insured under this Law`, which does not decide: for anyone first insured from 2008-05-01, paragraphs 2 and 3 apply whatever the input says (Temporary Article 7, ninth paragraph; R4), and from 2008-10-01 the rest of Article 28 does too (R6; 2008-10-01 is the reading applied: F10); for a person first insured earlier, with TRUE or with FALSE, an answer that rests on paragraph 2, 3 or 6 is "not decided" (R3, R4). TRUE with a first insured date before 2006-05-31, the day the Law was accepted (line 2), is refused as invalid input (R4). |
| 28(2)(a) | 11-14 | encoded | 58 (woman) or 60 (man) completed, and 9,000 days; 7,200 days for a person insured under Article 4(1)(a). The age is counted from the date of birth on the claim date, by subtraction field by field (R1, R2, F9). |
| 28(2)(b) | 15-24 | encoded | The seven age bands by the date the days of (a) were completed, and the last sentence that the limits of that date apply. The date is an input; F2 is about which days. |
| 28(3) | 25-27 | encoded | The age limits of paragraph 2 plus three years, never above 65, with 5,400 days. It changes paragraph 2's limits, so it reaches the people paragraph 2 reaches (R3). Fork F2. For an Article 4(1)(a) insured first insured from 2008-05-01 the 5,400 days become the days of item (b) of Temporary Article 6, seventh paragraph (T3). |
| 28(4) | 28-32 | encoded | Two conditions on the person, then 15 years insured and 3,960 days, no age. Kept, with the reading named (F8), for a person first insured before this Law and for one first insured from 2008-05-01 to 2008-09-30 (R6). The two conditions: an illness or disability, before first working, of the degree that Article 25(2) counts as invalid; and, for that reason, unable to draw the invalidity pension ("ve bu nedenle malûllük aylığından yararlanamayan", lines 29-30). Article 25 is not deposited, so both are one yes or no input, `pre-entry severe disability`, which the caller gives only if both hold (the contributor's input asked only for the first). For an Article 4(1)(a) insured the 3,960 days become the days of item (c) of Temporary Article 6, seventh paragraph, for a person first insured from the commencement (T2), and Temporary Article 10, first paragraph, asks 3,600 days of a person first insured before it, and another disability, for which there is no input (T5; F14). |
| 28(5), opening words | 33-35 | encoded | The percentage of loss of working capacity found by the Board is an input; the reports and the Board are not modelled. |
| 28(5)(a) | 37-38 | encoded | 50% to 59%: 16 years insured and 4,320 days. Kept, with the reading named (F8), for a person first insured before this Law and for one first insured from 2008-05-01 to 2008-09-30 (R6), except where a route applies: the days of item (d) of Temporary Article 6, seventh paragraph, for an Article 4(1)(a) insured (T1), and 5,760 days under Temporary Article 4, seventh paragraph, for an Article 4(1)(c) insured (T6). |
| 28(5)(b) | 39-40 | encoded | 40% to 49%: 18 years insured and 4,680 days. Kept, with the reading named (F8), for a person first insured before this Law and for one first insured from 2008-05-01 to 2008-09-30 (R6), except where a route applies: the days of item (e) of Temporary Article 6, seventh paragraph, for an Article 4(1)(a) insured (T1), and 6,480 days under Temporary Article 4, seventh paragraph, for an Article 4(1)(c) insured (T6). |
| 28(5), closing words | 41-42 | encoded | The age conditions of paragraph 2(a) are not required on these two routes. |
| 28(5), last sentence | 42-43 | out-of-scope | Control examination under Article 94, which is not deposited; no output depends on it. |
| 28(6) | 44-46 | encoded | 20 years in underground mining work: the age of paragraph 2 is 50. The text changes the age only, so the days of paragraph 2 are still needed (the contributor's reading, which is kept). It changes paragraph 2's age, so it reaches the people paragraph 2 reaches (R3); for a person first insured from 2008-05-01 to 2008-09-30 who meets neither paragraph 2 nor paragraph 3 a grant of paragraph 6 is "not decided", unless the person is certified prematurely aged and 55 (R6). The contributor's comment on pull request #128 says that the test is when the person first began underground work: Article 28(6) covers those who began after the start of October 2008, and Temporary Article 9 has separate rules for earlier miners. The encoding asks only for the years of underground work and no start date, so it cannot tell the two groups apart; Temporary Article 9, fifth paragraph, item (a), gives an Article 4(1)(a) insured first insured before the commencement a route of its own (T7), which is not a route for paragraph 6 (question 5a). |
| 28(7) | 47-48 | encoded | Age 55 completed (the age attained; the credit of paragraph 8 does not lower it, F7) and a finding of premature ageing, with "the other conditions except age". Forks F1 and F7: the answer names the reading. Kept, with the reading named (F8), for a person first insured before this Law and for one first insured from 2008-05-01 to 2008-09-30 (R6). |
| 28(8) | 49-53 | encoded | For the woman with a severely disabled child needing constant care: a quarter of the premium days after entry into force is added to the days and taken off the age limits. Forks F3, F4, F7. |
| 28(9) | 54-59 | encoded | The written claim after leaving work (4(1)(a)), after declaring whether activity stops (4(1)(b)), or after approval for retirement (4(1)(c)). One yes or no input stands for all three. |
| 28(10) | 60-63 | encoded | The self-employed insured (4(1)(b)) must owe no premium debt, health premium included, on the date of the written claim. The bar is theirs alone. |
| 28(11) | 64-65 | out-of-scope | A delegation: procedure and principles are set by a regulation of the Institution, which is not deposited. |

### Temporary Article 95 — EYT (Law No. 7438)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| heading and note | 67-69 | inert | The heading and the note "(Ek:1/3/2023-7438/1 md.)". |
| 95(1) | 70-77 | encoded | People who claim after the article's entry into force and who are to be given an old-age or retirement pension under four named provisions of earlier laws benefit if they meet those provisions' conditions other than age; nothing is paid for the past. The earlier provisions are not deposited: whether they cover the person and whether the other conditions are met are two inputs. Forks F5 and F6. |
| repealed paragraph | 78 | out-of-scope | "(Mülga fıkra: 28/7/2024-7524/30 md.)": a paragraph repealed by Law No. 7524. |

### Law No. 7438 (`tr-5510-historical-tr.txt`)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| header | 1 | inert | Law No. 7438: acceptance 1/3/2023, Official Gazette 3/3/2023 No. 32121. |
| Article 1, enacting words | 2 | inert | Adds a temporary article to Law No. 5510. |
| Article 1, Temporary Article 95 as inserted, first paragraph | 3 | inert | The same words as lines 70-77 of the main file, once the inserted heading "GEÇİCİ MADDE 95-" is left out (compared by script, 2026-12-22); the row for 95(1) above carries them. |
| Article 1, Temporary Article 95 as inserted, second paragraph | 4 | out-of-scope | A relief of the employer's share of the social-security support premium, paid by the Treasury, for people who start work again within 30 days. It is the only other paragraph deposited, so the repeal note at line 78 of the main file presumably means it; the deposit does not say so. Repealed, so not encoded. The contributor's comment on pull request #128 says that the repeal is Article 30 of Law No. 7524 (the number in the note at line 78), in force on 1 September 2024 under Article 60(1)(b) of that Law, which was published on 2 August 2024; that the repealed paragraph concerned an employer premium subsidy; and that the age waiver of the first paragraph is not affected. We have not read Law No. 7524; the statement fits the presumption above. |
| Article 3 | 6 | encoded | "Bu Kanun yayımı tarihinde yürürlüğe girer": in force on publication, which with line 1 gives the date constant 2023-03-03 (`Law 7438 EYT effective date`, whose `@ref` quotes lines 1 and 6 of this file). |

## Answer table

The figures of Article 28, with the lines that state them.

| Route | Age | Premium days | Years insured | Lines |
|---|---|---|---|---|
| 28(2)(a) | 58 (woman), 60 (man), by the band of the date the days were completed | 7,200 under Article 4(1)(a); 9,000 otherwise | | 11-14 |
| 28(3) | the limit of 28(2) plus 3, not above 65 | 5,400 | | 25-27 |
| 28(4) | none | 3,960 | 15 | 28-32 |
| 28(5)(a), loss 50% to 59% | none | 4,320 | 16 | 37-38 |
| 28(5)(b), loss 40% to 49% | none | 4,680 | 18 | 39-40 |
| 28(6) | 50, with 20 years in underground work | as 28(2)(a) | | 44-46 |
| 28(7) | 55 completed (the age attained, which the credit of 28(8) does not lower: F7), with the finding | F1: 5,400 (default) or as 28(2)(a) | | 47-48 |

The age limits of Article 28(2)(b), lines 16-22: from 1/1/2036 to 31/12/2037, 59 (woman) and 61 (man); to 31/12/2039, 60 and 62; to 31/12/2041, 61 and 63; to 31/12/2043, 62 and 64; to 31/12/2045, 63 and 65; to 31/12/2047, 64 and 65; from 1/1/2048, 65 for both.
Before 1/1/2036 the limits are 58 and 60 (line 11).

### The answers that name a missing fact

Four answers are "not decided" for want of one fact, and each says which; another provision that grants the pension is answered instead.

| Where | The answer | What to find out |
|---|---|---|
| Article 28(5), an Article 4(1)(a) insured first insured before the commencement who claims before 2025-01-15 (F8, F13) | `not decided: the missing fact is whether Article 28(5) applied to an Article 4(1)(a) insured first insured before the Law came into force who claims before 15 January 2025; the rules of Law No. 506 on the disability tax reduction, which were repealed on that day, are not encoded` | Which rules governed the claim before that day, and whether Law No. 506 on the disability tax reduction gave the person a pension |
| Temporary Article 9, fifth paragraph, item (a) (T7) | `not decided: the missing fact is when the person began the underground work; the years entered do not show that it began before the Law came into force, and Temporary Article 9(5) and (6) distinguish work begun before that day; the encoding has no input for the day it began` | The day the person began the underground work |
| Temporary Article 10, first paragraph (T5) | `not decided: the missing fact is whether the person counts as invalid under the former Article 53 of Law No. 506, which Temporary Article 10(1) refers to; the encoding's input answers the test of Article 25(2) of Law No. 5510, a different article` | Whether the illness or impairment from before first working met the former Article 53 of Law No. 506 |
| Temporary Article 4, seventh paragraph (T6) | `not decided: the missing fact is whether the person began work subject to Law No. 5434 before Law No. 5510 came into force, which Temporary Article 4(7) requires; the encoding has no input for it`, with the days of the paragraph | The day the person began work under Law No. 5434 |

## Routes of the temporary articles

On 2026-12-23 seven routes of the temporary articles of Law No. 5510 were encoded, T1 to T7.
The contributor's comment on pull request #128 and the one on pull request #181 led us to find them: they name the temporary articles, their figures and four cases (the contributor's table), and we read those articles on the official page and encoded what the Law's words give for them.
Every figure in the contributor's table for these provisions is a figure that the Law's words give, as we read them.
What the table leaves out is conditions, and each of them is an input or a test below ("What we added to the contributor's table").
The comments also cite circulars of the Social Security Institution and a regulation; we have not read them, and what the comments say about them is the contributor's statement.
Nobody has reviewed the encoding as a whole, and it is not legal advice: every reading of Turkish law here is a question for a lawyer.
Our choices read "decided by Claude 2026-12-23, pending Meng's review"; the cheap ones, easy to undo, read "assumed, not ruled".
The questions about these routes are questions 12 to 24 of the section "Open questions"; the contributor's comment on pull request #194 speaks to them, and the table of the section on that comment says what was taken and what waits.

### Where the words come from

- **The temporary articles.**
  The text of Temporary Articles 4, 6, 7, 9 and 10 was copied from the official consolidated page of Law No. 5510 (<https://www.mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatTur=1&MevzuatNo=5510&MevzuatTertip=5>) by script, from the results of a fetch tool, on 2026-12-22 and 2026-12-23.
  Nothing from the page is deposited: no `src:` locator points to it, each rule carries an `@ref` that names the article and this section, and the coverage table of the deposit does not count it.
  The fetch tool returned the page only as far as about 541,000 characters, which ends in the middle of the temporary articles (at Temporary Article 66 or 67), so Article 108, which gives the day of commencement, was not read there.
  The tool prints the item letter (c) as a copyright sign in Temporary Articles 7 and 9; we read it as the letter.
  The footnotes of Temporary Articles 4, 9 and 10 (marks 215 to 220) were not read, and may carry amendment or commencement notes.
- **Law No. 7538.**
  Articles 14 and 15 of Law No. 7538 changed items (d)(1) and (e)(1) of Temporary Article 6, seventh paragraph, and Temporary Article 10 (the notes on the page read 9/1/2025-7538/14 and 7538/15).
  Their first day is read from Article 23 of that Law as printed in the Official Gazette of 15 January 2025, No. 32783: Articles 10 and 17 on the first day of the month after publication, the other Articles on the date of publication.
  Our copy of that Gazette page prints every Turkish letter as a replacement character, so the sentence was read from its structure and its digits and not from its words.
  Nothing from it is deposited.
- **Law No. 5754.**
  Article 74 of Law No. 5754 (accepted 17/4/2008; Official Gazette of 8 May 2008, No. 26870) replaced Article 108 of Law No. 5510, which says when the parts of that Law come into force.
  It was read on the Gazette page of 8 May 2008 (<https://www.resmigazete.gov.tr/eskiler/2008/05/20080508-1.htm>) on 2026-12-24, and is not deposited.
  The copy that was read prints most Turkish letters as replacement characters, so what is said here of the page is read from its structure and its digits.
  Lettered paragraph (b) of the new Article 108 names, as coming into force "30/4/2008 tarihinde" (on 30/4/2008): Articles 72 and 73; Temporary Article 6, seventh paragraph, item (b); the last paragraph of Temporary Article 7; Temporary Article 9, "bir ilâ dördüncü fıkraları" (the first to the fourth paragraphs); Temporary Article 17; and the twelfth paragraph of Temporary Article 20.
  Its lettered paragraph (c) gives 1/7/2008 to a list of provisions that includes Temporary Articles 1, 3, 6 (fourth paragraph), 11 (second paragraph) and 12, and does not include the seventh paragraph of Temporary Article 6.
  Its lettered paragraph (d) reads "Diğer hükümleri 2008 yılı Ekim ayı başında" (the other provisions: at the beginning of October 2008), and then "yürürlüğe girer" (come into force); it names no day of October.
  Article 69 of Law No. 5754, read on the same page, gives items (b) to (e) of Temporary Article 6, seventh paragraph, their text of 2008.
  Items (d)(1) and (e)(1) then read "Bu Kanunun yürürlüğe girdiği tarih ile 31/12/2008 tarihleri arasında sigortalı sayılanlar için" (for those counted as insured between the day this Law came into force and 31/12/2008): 3,700 and 4,100 days.
  Of the items, the consolidated page marks only (d)(1) and (e)(1) as changed again, by Law No. 7538, Article 14.
  Later amendments of Article 108 were not checked beyond Laws No. 7438 and 7538: the deposited text of Law No. 7438 and the Gazette text of Law No. 7538 hold no amendment of it (the one "108" in the text of Law No. 7538 is a new Temporary Article 108), and the consolidated Article 108 is not held.
- **Not read:** the consolidated text of Article 108 of Law No. 5510; Articles 25, 38 and 53 (of Law No. 506) that the temporary articles refer to; the footnotes above; the circulars and the regulation that the contributor cites.

### The two dates

- **D1, the day Law No. 5510 came into force: the beginning of October 2008 (Article 108; fork F10).**
  Article 108, lettered paragraph (d), as replaced by Law No. 5754 Article 74, says so for the provisions that the paragraphs before it do not name (read on the Gazette page of 8 May 2008, not deposited); the encoding takes Article 28, Temporary Article 4, Temporary Article 6, seventh paragraph, items (c) to (e), Temporary Article 9 from its fifth paragraph and Temporary Article 10 to be among them.
  It names no day, so the encoding applies 1 October 2008 (the constant `Article 28 first day`), which is the contributor's date, and takes the last day of the month as the end of the range (`Law 5510 commencement: latest day`).
  A person first insured before 2008-10-01 is before the commencement, and a person first insured on 2008-10-31 or later is not.
  For a first insured date from 2008-10-01 to 2008-10-30 the answer is computed on 1 October (the reading applied) and on a later day of October; where only one grants, the answer is the constructor `the answer depends on a reading that the text does not settle` with both.
  The date of the claim is read against the same day: a claim before 2008-10-01 is "not decided" (the grant of Temporary Article 9, first paragraph, excepted: next line), a claim from 2008-10-31 is under the Law, and a claim in between names both readings where the verdict turns on it.
  Temporary Article 9, first to fourth paragraphs, came into force on 30 April 2008 (Article 108, lettered paragraph (b), read on the Gazette page of 8 May 2008, not deposited), as the contributor's comment on pull request #194 says: the grant of the first paragraph (T4) holds for a claim from 2008-04-30, and before that day the claim is "not decided" (decided by Claude 2026-12-24, pending Meng's review; change 81).
- **D2, the day Articles 14 and 15 of Law No. 7538 came into force: 2025-01-15 (fork F13).**
  Whether the new figures of items (d)(1) and (e)(1) apply to claims made from that day, or to rights that arose from it, is not in the text; the encoding takes the claim date (the input `pension claim date`), assumed, not ruled.
  Article 14 kept the figures, 3,700 and 4,100, and changed who is in the items: before it, those first insured from the commencement to 2008-12-31; since it, everyone first insured up to 2008-12-31.
  So for a person first insured from the commencement the figure is the same for a claim before and after 2025-01-15, and for a person first insured before the commencement who claims before that day the items set none: the answer is `not decided: items (d) and (e) of Temporary Article 6(7) do not reach the person, and the rules on a loss of work capacity that did are not encoded`, unless the rest of the assessment already grants.
  A grant under Article 28(5) to an Article 4(1)(a) insured first insured before the commencement does not count as such a grant: before 2025-01-15 it is "not decided" (F8, F13).

### The routes

Each route is a plain grant with its own answer constructor, where the Law's words fix every condition; where a reading is open the answer names it (the fork register, F10 to F16).
Where the facts fail a route, the answer is the one the encoding gave before the route, with two exceptions.
For T3 (item (b)) the encoding gave a notice before the route, and it now gives the grant or the refusal of the schedule (entry 44).
For T6 an Article 4(1)(c) insured first insured before the commencement who does not have the days of the paragraph had the grant of paragraph 4 or 5 that names who Article 28 reaches (F8), and now has the answer that names the two readings of the paragraph (F15), or "not decided" where the paragraph is read as replacing paragraphs 4 and 5 (entry 47).
The branch is the input `branch`; the first insured date decides whether the person is before the commencement (R4), whatever the caller says to "first insured under this Law".

| Route | Provision | Who | What the Law's words ask | Answer constructor |
|---|---|---|---|---|
| T1 | Temporary Article 6, seventh paragraph, items (d) and (e), with Article 28(5) | Article 4(1)(a), first insured at any time up to 2008-12-31 (item (1)) or from 2009-01-01 (item (2)) | a loss of 50% to 59% with 16 years insured and the days of item (d), or 40% to 49% with 18 years and the days of item (e); no age; for a first insured date before the commencement, a claim date of 2025-01-15 or later | `eligible under Article 28(5), with the days of Temporary Article 6, seventh paragraph, items (d) and (e)` (years, days) |
| T2 | the same, item (c), with Article 28(4) | Article 4(1)(a), first insured from the commencement | the disability of Article 28(4), 15 years insured and the days of item (c); no age | `eligible under Article 28(4), with the days of Temporary Article 6, seventh paragraph, item (c)` (years, days) |
| T3 | the same, item (b), with Article 28(3) | Article 4(1)(a), first insured from 2008-05-01 (fork F11 for 2008-04-30) | the days of item (b) in place of 5,400, at the age limit of Article 28(3) | `eligible under Article 28(3), with the days of Temporary Article 6, seventh paragraph, item (b)` (age, days) |
| T4 | Temporary Article 9, first paragraph | Article 4(1)(a), first insured from 1999-09-08 to 2008-04-30 | a woman at 58 or a man at 60, with 7,000 days; or at that age, 25 years since first insured and 4,500 days | `eligible under Temporary Article 9, first paragraph` (age, years, days) |
| T5 | Temporary Article 10, first paragraph | Article 4(1)(a), first insured before the commencement | the disability from before first working (fork F14), 15 years insured and 3,600 days; any age | `eligible under Temporary Article 10, first paragraph` (years, days), given to nobody since 2026-12-24 (below) |
| T6 | Temporary Article 4, seventh paragraph | Article 4(1)(c), first insured before the commencement | 5,400 days with a report of a disability of 40% or more obtained before starting work (or a congenital one); or a loss found after starting work: 5,760 days for 50% to 59%, 6,480 days for 40% to 49%; no years, no age | `eligible under Temporary Article 4, seventh paragraph` (days), given to nobody since 2026-12-24 (below) |
| T7 | Temporary Article 9, fifth paragraph, item (a) | Article 4(1)(a), first insured before the commencement | continuous work in the underground workplaces of the listed mines for 20 years (fork F16) and 5,000 days of premiums in that work, begun before the commencement (below); no age | `eligible under Temporary Article 9, fifth paragraph, item (a)` (years, days) |

The order in the rules is: invalid input, procedural bars and the plain grants of the ordinary assessment come first and are not displaced (a plain grant of paragraph 2 or 3, of Temporary Article 9, first paragraph, and so on); then the routes; then the answer the encoding gave before.
An ordinary grant that names a reading of F1 or F2 is not kept ahead of a route: a route that grants is tried first, so that a person with a grant on every reading gets the plain grant of the route and no fork is announced (R5).
The routes are computed on each reading of F10, then of F15 and F16, one inside the other, and an answer names a reading only where the verdicts differ (R5).

**T1.**
Items (d)(1) and (e)(1) give 3,700 days for Article 28(5)(a) and 4,100 days for Article 28(5)(b) to a person counted as insured before 31/12/2008, "dahil" (inclusive); item (2) gives, from 1/1/2009, 3,700 and 4,100 plus 100 days for each calendar year, not above 4,320 and 4,680 (fork F12).
The years (16 and 18) and the bands are those of Article 28(5); the items add no age.
The figures of item (1) are those of Law No. 5754, Article 69, for a person first insured from the commencement (read on the Gazette page of 8 May 2008, not deposited), so that person has the grant for a claim before 2025-01-15 as well (change 83).
For a claim from 2025-01-15 the grant is plain for a person first insured before 2008-05-01 too: the items then cover everyone first insured up to 2008-12-31 with no lower limit, and they presuppose that paragraph 5 reaches an Article 4(1)(a) insured first insured then, so the wording "may not reach a person first insured before this Law" (F8) is not used.
The days are fewer than the ordinary 4,320 and 4,680, so every person who had a grant of paragraph 5 has one for a claim from 2025-01-15; for a claim before that day see F8.
Before: the contributor's case 1 (first insured 2008-07-01, loss 55%, 17 years, 3,700 days) was "not decided" (R6); it is now the grant with 16 years and 3,700 days.

**T2.**
Item (c) with Article 28(4): the 3,960 days become 3,700 for a person counted as insured from the commencement of the Law to 31/12/2008, then 3,700 plus 100 for each calendar year from 2009, not above 3,960 (3,800 for 2009, 3,900 for 2010, 3,960 from 2011).
The person needs the disability of Article 28(4) (the input `pre-entry severe disability`) and 15 years; no age.
The lower limit is the commencement, so a person first insured before 2008-05-01 is not in it (Temporary Article 10, T5, is for such a person, and is "not decided"), a person first insured from 2008-05-01 to 2008-09-30 is not in it either, and a person first insured from 2008-10-01 to 2008-10-30 has the answer that names the two readings of F10 where only one grants.

**T3.**
Item (b) with Article 28(3): the 5,400 days become 4,600 for a person counted as insured between 30/4/2008 and 31/12/2008, then 4,600 plus 100 for each calendar year from 2009, not above 5,400 (4,700 for 2009, 5,300 for 2015, 5,400 from 2016).
The age limit is that of Article 28(3), on either reading of fork F2 (between the two limits the answer names F2).
The route replaces the notice of the contributor's encoding, which said that the encoding does not decide the cohort of item (b).
What the encoding answered before this route, measured 2026-12-23 on main 1.7.119 for a woman born 1974-01-01 with a claim date of 2035-06-01, an Article 4(1)(a) insured with 25 years: for a first insured date from 2008-05-01 to 2015-12-31 and 4,600 to 5,399 days the notice, whatever the year (a person first insured in 2010 with 4,800 days, who has the days of the schedule, got the notice); for 4,599 days "not yet eligible"; for a first insured date of 2008-04-29 or 2008-04-30 "not decided" for every day count; from 2016-01-01 "not yet eligible" under 5,400 days.
Now the grant of item (b) where the days of the schedule are met (4,800 days for a person first insured in 2010 and 4,799 not).
The notice, its constructor and the end date 2015-12-31 are removed.

**T4.**
Temporary Article 9, first paragraph: an Article 4(1)(a) insured counted as insured from 8/9/1999 to 30/4/2008 ("kadar": both days are in the range, assumed, not ruled) has the old-age pension at 58 (a woman) or 60 (a man) with 7,000 days of invalidity, old-age and death insurance premiums, or at that age with 25 years since first insured and at least 4,500 days.
The age is counted as for paragraph 2, with the credit of Article 28(8) (assumed, not ruled).
The caller's answer to "first insured under this Law" plays no part.
The grant holds for a claim from 2008-04-30, the day on which the first to fourth paragraphs came into force (read on the Gazette page of 8 May 2008, not deposited), whichever day the rest of the Law came into force (F10).
The credit of Article 28(8) counts only care days after the commencement, which are the caller's input (F4), so for a claim before the commencement that input should be 0; the encoding does not check it.
The contributor's example on pull request #181 (point 3), a woman born 1976-01-01, first insured 2007-01-01, 7,000 days, 59 on the claim date 2035-06-01, has the grant; before this route the answer was "not decided" (and "not yet eligible" with TRUE until change 37).
The second to fourth paragraphs of the article (a partial pension for an Article 4(1)(b) insured, for an Article 4(1)(c) insured and for a Law No. 2925 insured) are read and not encoded.

**T5.**
Temporary Article 10, first paragraph: an Article 4(1)(a) insured first insured before the commencement, who before first working had an illness or impairment of the degree that made a person invalid under Article 53 of Law No. 506 (repealed) and for that reason cannot draw the invalidity pension, has the old-age pension "yaşları ne olursa olsun" (whatever the age) with at least 15 years since first insured and 3,600 days.
Since 2026-12-24 the route grants nobody, until there is an input for the disability of the former Article 53 (decided by Claude 2026-12-24, pending Meng's review; change 77).
The input `pre-entry severe disability` carries the disability of Article 28(4), whose yardstick is Article 25(2) of this Law (lines 28-29), and the words of the two provisions name different articles, so the input does not establish the one that Temporary Article 10 asks (fork F14).
The other conditions stay in the code: an Article 4(1)(a) insured first insured before the commencement on some reading of it, for whom that input is TRUE, with 15 years and 3,600 days, gets `not decided: the missing fact is whether the person counts as invalid under the former Article 53 of Law No. 506, which Temporary Article 10(1) refers to; the encoding's input answers the test of Article 25(2) of Law No. 5510, a different article`, at any age, unless another provision grants the pension.
With 3,960 days the grant of Article 28(4) that names who Article 28 reaches (F8) is the answer; whether that paragraph reaches an earlier Article 4(1)(a) entrant at all is question 16.
The second paragraph (repealed by Article 15 of Law No. 7538), the third (as changed by that Article: it keeps paying pensions granted through the disability tax reduction and applies Article 28(5) and Article 94 to them) and the paragraph on the pension rate (not below the rate of 5,400 days) are read and not encoded.

**T6.**
Temporary Article 4, seventh paragraph: an Article 4(1)(c) insured on the claim date, who started work under Law No. 5434 before the commencement, with a health board report, obtained before starting work, of a disability of 40% or more (or with a congenital disability of 40% or more documented), has the old-age pension on at least 5,400 days; where the loss of work capacity was found after starting work, at least 5,760 days for a loss of 50% to 59% and 6,480 days for 40% to 49%.
No years and no age are asked.
Since 2026-12-24 the route grants nobody, until there is an input for an earlier participation under Law No. 5434 (decided by Claude 2026-12-24, pending Meng's review; change 78).
Until then the encoding read "started work under Law No. 5434 before the commencement" as: an Article 4(1)(c) insured first insured before the commencement; but the branch is the one on the claim date and the first insured date may be of another law, so the two do not show it (the example of the contributor's comment on pull request #194: first insured under Law No. 506 in 2005, a civil servant from 2010).
The other conditions stay in the code: an Article 4(1)(c) insured first insured before the commencement on some reading of it, with the report or the loss and the days, gets `not decided: the missing fact is whether the person began work subject to Law No. 5434 before Law No. 5510 came into force, which Temporary Article 4(7) requires; the encoding has no input for it`, with the days that the paragraph asks, unless another provision grants the pension; the caller's answer to "first insured under this Law" makes no difference (R4).
Where paragraph 4 or 5 of Article 28 grants, the answer is that grant, which names who Article 28 reaches (F8), and F15 is not named: if the person started work under Law No. 5434 before the commencement she has the pension by this paragraph, and if not the paragraph does not reach her and replaces nothing.
The paragraph says that the pension is granted at the person's request on the basis of the article; it does not say whether paragraphs 4 and 5 of Article 28 stay open to the person, and the answer names both readings where they differ (fork F15).
The paragraph on 25 service years of those retired for lack of a post (the sixth) is read and not encoded.

**T7.**
Temporary Article 9, fifth paragraph, item (a): an insured under Law No. 506 before the commencement who has worked continuously for at least 20 years ("20 yıldan beri") in the underground workplaces of the mines that the Ministry has listed, and paid at least 5,000 days of premiums in that work, has the old-age pension at the written request of the person without the age conditions of Article 28(2)(a).
The encoding takes an Article 4(1)(a) insured first insured before the commencement; the listing of the mine is the caller's statement.
It is not a route for Article 28(6): the item gives the pension without the age of paragraph 2(a) and says nothing of paragraph 6, and a person who has the facts of paragraph 6 only is answered as before.
Since 2026-12-24 the grant is given only where the facts show that the underground work began before the commencement: the claim date less the completed calendar years since the work began must be before 2008-10-01, the reading applied of the commencement (decided by Claude 2026-12-24, pending Meng's review; change 76).
Otherwise the answer is `not decided: the missing fact is when the person began the underground work; the years entered do not show that it began before the Law came into force, and Temporary Article 9(5) and (6) distinguish work begun before that day; the encoding has no input for the day it began`, unless another provision grants the pension: the encoding has no input for the day on which the work began.
With 20 years a claim up to 2028-09-30 has the grant and one from 2028-10-01 has not; for a claim on 2035-06-01, 27 years are enough and 26 are not.
The words we hold: the fifth paragraph is for those insured under Law No. 506 before the commencement; item (a) does not say when the work must have begun; the sixth paragraph separates those who began such work before the commencement from those who first begin it afterwards.
That both an earlier insurance and an earlier start of the work are asked is the contributor's account (the contributor's comment on pull request #194, which gives Circular 2018/38, PDF pp. 72 to 73, and says that the last two rows of the circular's table do not agree with its text and note); not read by us.
The test always counts the calendar years, on both readings of F16, because the years worked do not say when the work began, and it uses 1 October on both readings of the commencement (F10).
Items (b) (rotating underground work: 25 years and 4,000 days) and (c) (age 50 and 1,800 days) and the sixth paragraph (a quarter of the days added to the total, with the premium rates) are read and not encoded.

### The year-by-year schedules as encoded (reading A of fork F12, assumed, not ruled)

The figure is fixed by the year of the first insured date, and the first 100 days are added on 1/1/2009.
The days are the same for every first insured date in the year.

| First insured | (b) for Article 28(3) | (c) for Article 28(4) | (d) for Article 28(5)(a) | (e) for Article 28(5)(b) |
|---|---|---|---|---|
| up to 2008-12-31 | 4,600 (from 2008-05-01, fork F11) | 3,700 (from the commencement, F10) | 3,700 | 4,100 |
| 2009 | 4,700 | 3,800 | 3,800 | 4,200 |
| 2010 | 4,800 | 3,900 | 3,900 | 4,300 |
| 2011 | 4,900 | 3,960 (4,000 capped) | 4,000 | 4,400 |
| 2012 | 5,000 | 3,960 | 4,100 | 4,500 |
| 2013 | 5,100 | 3,960 | 4,200 | 4,600 |
| 2014 | 5,200 | 3,960 | 4,300 | 4,680 (4,700 capped) |
| 2015 | 5,300 | 3,960 | 4,320 (4,400 capped) | 4,680 |
| 2016 on | 5,400 | 3,960 | 4,320 | 4,680 |

Items (b) and (c) are for the days of Article 28(3) and 28(4); items (d) and (e) for the two bands of Article 28(5).
The edges are tested on both sides: 2008-12-31 and 2009-01-01, and the year before each cap.

### What we added to the contributor's table

The contributor's table (the comment on pull request #181, and the figures of the comment on pull request #128) says what each temporary article gives to a person in each of four cases and an example.
The Law's words add these conditions, and each is a test, an input, or a proxy that is marked as one; so that the contributor can object quickly, here they all are:

1. **Case 1 (Temporary Article 6(7)(d): 16 years, 3,700 days).**
   For a person first insured before the commencement the claim date must be 2025-01-15 or later (Article 23 of Law No. 7538); the existing input `pension claim date` carries it.
   The 55% is a loss found by the Institution's Health Board, as the existing input has it.
2. **Case 2 (Temporary Article 10(1): 15 years, 3,600 days).**
   The person must be an Article 4(1)(a) insured first insured before the commencement, as one first insured on 2008-07-01 is (F10).
   The disability is one of the degree of Article 53 of Law No. 506, and the person must be unable for that reason to draw the invalidity pension (F14): the encoding has no input for it, and the answer is "not decided" (T5).
3. **Case 3 (Temporary Article 9(5)(a): 5,000 days, no age).**
   The work must be continuous, in the underground workplaces of the mines that the Ministry has listed ("Bakanlıkça tespit edilen"), the 5,000 days must be paid in the underground work and not in all, and the 20 years run "since" the work began.
   The work must be shown to have begun before the commencement (T7, above; since 2026-12-24).
   The listing of the mine is the caller's statement, carried by the input of continuity: no test looks at a list.
   The pension is granted at the person's written request ("yazılı talepleri halinde"): the input for the written claim and the separation or declaration of Article 28(9) carries it, and a person who has not met it gets the procedural bar, as for every pension.
   Three new inputs carry them: `underground work was continuous (Temporary Article 9(5)(a))`, `premium days in that underground work (Temporary Article 9(5)(a))` and `calendar years since the underground work began (Temporary Article 9(5)(a))`.
   The person must also be insured under Law No. 506 before the commencement.
   The encoding has no input for the old law: it takes an Article 4(1)(a) insured with a first insured date before the commencement as that person (a proxy; assumed, not ruled; question 22).
4. **Case 4 (Temporary Article 4: 5,760 days).**
   The report of the disability must have been obtained before starting work (or the disability be congenital) for the 5,400 days: a new input, `disability of 40% or more shown before starting work, or congenital`.
   The person must be an Article 4(1)(c) insured on the claim date (the input `branch`).
   The person must have started work under Law No. 5434 before the commencement.
   The encoding has no input for it, and the answer is "not decided" for that reason unless another provision grants the pension (T6; question 22).
5. **The example (Temporary Article 9(1): a woman of 59, 7,000 days).**
   The person must be an Article 4(1)(a) insured, first insured from 8/9/1999 to 30/4/2008.

The seat's function now has 24 inputs: the four new ones are the Boolean of case 4 and the three of case 3; a caller that does not know them passes FALSE, FALSE, 0, 0 and gets no grant under T7 (T6 grants nobody at present, whatever the caller passes).
T1 to T5 and the second sentence of T6 use none of the new inputs, so such a caller can still get an answer other than the one given before the routes (the contributor's cases 1, 2 and 4 and the example of Temporary Article 9, first paragraph, are examples).

### Read and not encoded

- Temporary Article 4: all paragraphs but the seventh, including the sixth (25 service years for those retired for lack of a post, no age condition).
- Temporary Article 6: the repealed item (a) of the seventh paragraph (nothing to compute), and the paragraphs other than the seventh.
- Temporary Article 7: all paragraphs but the ninth (R4).
- Temporary Article 9: the second to fourth paragraphs (the partial pensions of an Article 4(1)(b), (c) and Law No. 2925 insured), items (b) and (c) of the fifth paragraph, and the sixth paragraph.
- Temporary Article 10: the third paragraph (as changed by Law No. 7538, Article 15), the paragraph on the rate, and the later paragraphs (invalidity applications made before the commencement, the lower limits of invalidity and death pensions, the recalculation of pensions of people insured from 1/1/2000); the second paragraph is repealed.
- Article 28(4), (5) and (7) for an Article 4(1)(b) insured, and Article 28(7) for an Article 4(1)(a) or (c) insured first insured before October 2008: the Law's words say nothing of earlier entrants, and the contributor says that these paragraphs apply to claims after the commencement, citing circulars that we have not read; the answers stay as they were ("not decided" or the grant that names who Article 28 reaches, F8).
- "Article 28(6) covers those who began underground work after the start of October 2008": the contributor says it, citing a circular we have not read; it is not in the words of Article 28(6), and nothing is encoded for it.
  Temporary Article 9, sixth paragraph, last sentence, says only that those who first start underground work after the commencement are under the Law's provisions on the addition for service of that kind.

## What the official page shows (read by a checker on 2026-12-22, not in the deposit)

The page is the official consolidated text of Law No. 5510 on Mevzuat Bilgi Sistemi: <https://www.mevzuat.gov.tr/mevzuatmetin/1.5.5510.htm>.
A checker read it on 2026-12-22, in several runs between 14:50Z and 14:54Z; the page then carried `Last-Modified: Tue, 15 Dec 2026 10:17:26 GMT`, which is earlier than the retrieval date of the deposit (2026-12-20, `tr-5510-tr.meta.json`), so the page cannot have changed between the two.
The page is not the deposit.
Nothing from it was added to `../../registers/source-bundle/`, no `src:` locator points to it and the coverage table does not count it; it is cited here by its address and the date it was read.
The Turkish below is the checker's copy of what the page prints, with the page's line breaks collapsed to single spaces.
Nobody on this review has compared it with the Official Gazette, and nobody has reviewed this section.

### (a) Article 28 and Temporary Article 95, as deposited

They match the page word for word.
The checker compared them token by token: deposit lines 6 to 65 against the page text of Article 28 (570 tokens on each side, no insertion, deletion or replacement), and deposit lines 67 to 78 against the page text of Temporary Article 95 (96 tokens against 97).
The one token the deposit lacks in Temporary Article 95 is the hyphen the page prints after "GEÇİCİ MADDE 95", where the deposit puts the heading and the note "(Ek:1/3/2023-7438/1 md.)" on separate lines; the page has no footnote there, and ends with "(Mülga fıkra: 28/7/2024-7524/30 md.)" as line 78 does.
The page's footnote marks were taken out of both sides before the comparison, and paragraph breaks and line wraps were not compared: the deposit is hard-wrapped and has no paragraph separators.

The page has five footnote marks on Article 28 that the deposit lacks.
Each footnote cites an earlier amending law, and the words it records are already in the deposited text (checked 2026-12-22 by reading lines 25-26, 29, 45, 47, 50-51 and 62).
The deposit has inline notes only for Law 5754, Article 16 (lines 9, 49 and 54), and names neither Law 6462 nor Law 6552.

| Mark | Where it sits on the page | Footnote cites | What the footnote says it changed | Where those words are in the deposit |
|---|---|---|---|---|
| [45] | the marginal heading of Article 28 | Law 5754, Article 16 (17/4/2008) | seventh paragraph: "50" became "55"; ninth paragraph: "prim ve her türlü borcunun" became "prim ve prime ilişkin her türlü borcunun" | line 47 ("55 yaşını"); line 62, which is 28(10) here: the footnote counts that paragraph as the ninth, and why is not known |
| [46] | end of the 5,400-day paragraph | Law 5754, Article 16 | "65 yaşını geçmemek üzere" added after "yaş hadlerine" | lines 25-26 (28(3)) |
| [47] | end of the 3,960-day paragraph | Law 6462, Article 1 (25/4/2013) | "hastalık veya özürü" became "hastalığı veya engelliliği" | line 29 (28(4)) |
| [48] | end of the mining paragraph | Law 6552, Article 41 (10/9/2014) | "55" became "50" | line 45 (28(6)) |
| [49] | end of the paragraph on women insured with a severely disabled child | Law 6552, Article 41 | "malûl" became "ağır engelli" | lines 50-51 (28(8)) |

### (b) Temporary Article 6, seventh paragraph, item (b)

Temporary Article 6 exists on the page ("GEÇİCİ MADDE 6-", under the marginal heading "506 sayılı Kanuna ilişkin geçiş hükümleri"); it has no footnote marks, and every amendment in it is an inline note.
By the quote check's count of the page's paragraphs it has 8, and the paragraph of the routes T1 to T3 is the 7th.
Its opening and its item (b) read:

> Aylık bağlama şartları bakımından bu Kanunun 4 üncü maddesinin birinci fıkrasının (a) bendi kapsamında sigortalı sayılarak aylık bağlanacaklar için;
> b) (Değişik: 17/4/2008-5754/69 md.) 28 inci maddenin üçüncü fıkrasında belirtilen 5400 günlük süre ilk defa;
> 1) 30/4/2008 tarihi ile 31/12/2008 tarihleri arasında sigortalı sayılanlar için 4600 gün olarak,
> 2) 1/1/2009 tarihinden itibaren sigortalı sayılanlar için ise her takvim yılı başında 4600 güne 100 gün eklenmek suretiyle 5400 günü geçmemek üzere,

As this review reads it (not a lawyer's translation): for those to be given a pension as insured within Article 4(1)(a), the 5,400-day period of the third paragraph of Article 28 applies as 4,600 days to those counted as insured between 30/4/2008 and 31/12/2008, and, to those counted as insured from 1/1/2009, as 4,600 days with 100 days added at the start of each calendar year, not above 5,400.
The paragraph goes on with items (c) to (e), which do the same for the 3,960-, 4,320- and 4,680-day periods of the fourth and fifth paragraphs of Article 28; the quote check did not quote them on 2026-12-22, and they were read in full on 2026-12-23 (section "Routes of the temporary articles").
The contributor's comment on pull request #128 says what items (c) to (e) give a person first insured under Article 4(1)(a) from October 2008: a graduated schedule that starts at 3,700 days for Article 28(4), 3,700 days for 28(5)(a) and 4,100 days for 28(5)(b), and rises by 100 days each year to the ordinary figures.
The Law's words differ from the comment in one point: items (d)(1) and (e)(1) start for everyone counted as insured up to 31/12/2008, with no lower limit, and item (c)(1) from the day the Law came into force.
The comment says that without items (c) to (e) the answers can be wrong in both directions; they are encoded since 2026-12-23 (T1 to T3).

What the page prints, and what it does not:

- **Printed:** the dates 30/4/2008 and 31/12/2008 as the two limits of item (b)(1) ("tarihi ile ... tarihleri arasında", between), without saying whether the two dates themselves are included; 4,600 days for that cohort; and, from 1/1/2009, 4,600 days plus 100 days at the start of each calendar year, "5400 günü geçmemek üzere" (not above 5,400).
- **Not printed:** 1 May 2008 ("1/5/2008" does not occur in the article); 31/12/2015 (it does not occur in Temporary Article 6); and 5,300 and 5,399 (neither number occurs anywhere on the page).
- **Arithmetic, not printed:** 100 days added at the start of each calendar year from 2009 reach 5,300 at the start of 2015 and 5,400 at the start of 2016, if the first addition is at 1 January 2009.
  The page does not say whether the first addition is at 1 January 2009.
  The end date 2015-12-31 and the figure 5,300 of the contributor's earlier notice (removed at change 44) were this arithmetic, and so was the upper edge of its range, 5,399 days ("less than 5,400").
- **The contributor's statement about the circular's table (the circular has not been read here).**
  The contributor's comment on pull request #128 says that the table in Circular 2018/38 of the Social Security Institution prints the schedule: 4,600 days for 1 May to 31 December 2008, 4,700 for 2009, then 100 more each year up to 5,300 for 2015, and 5,400 from 2016.
  It adds that the end date 2015-12-31 and the figure 5,300 are therefore published by the Institution as well as derivable by arithmetic.
  So there are two statements, and this review has checked only the first: the figures are arithmetic from the Law's page (the bullet above), and the contributor says that the circular's table prints them.

### (c) Other provisions that touch the age, days or premium conditions of Article 28

The checker split the page into its 115 temporary articles and searched them for "28 inci" and for age and day-count wording; it read in full only the five below, and took the sentences it quotes from them as the page prints them.
Temporary Articles 4, 6, 7, 9 and 10 were then read in full on 2026-12-23: the section "Routes of the temporary articles" says what they give.

- **Temporary Article 7** (marked 5754/68): "30/4/2008 tarihinden sonra 506, 1479, 5434, 2925 ve 2926 sayılı kanunlara göre ilk defa sigortalı veya iştirakçi olanlar hakkında bu Kanunun 28 inci maddesinin ikinci ve üçüncü fıkrası hükümleri uygulanır": paragraphs 2 and 3 of Article 28 apply to those first insured under the five named laws after 30/4/2008 ("sonra", after: the words do not include 30 April itself).
  The first sentence is "30/4/2008 tarihinden sonra" (after 30/4/2008), not "on or after": 30 April itself is left out and the group starts on 1 May 2008.
  The checker's sentence was read again on 2026-12-23 at `https://www.mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatTur=1&MevzuatNo=5510&MevzuatTertip=5` (the copy at the address above came back from the fetch tool with the Turkish letters replaced, and this one did not), through a fetch tool that gives quotations of at most 120 characters, and not from the legal-data-hunter connector, which was out of quota; the sentence took two quotations and agrees word for word with the checker's, and nothing is deposited.
  The paragraph is the ninth of ten on the page (the tenth, "Ek fıkra: 17/1/2012-6270/13 md.", is about the 2926 Law's Article 2 and the date 2/8/2003), and has a second sentence: "Geçici 2 nci maddenin birinci fıkrasının (b) bendinin son cümlesi hükmü bunlar hakkında uygulanmaz" (the last sentence of item (b) of the first paragraph of Temporary Article 2 does not apply to them).
  So "the last paragraph of Temporary Article 7" of the contributor's comment is the ninth paragraph for the text of 2008 and not the last one on today's page; Article 108, lettered paragraph (b), names "the last paragraph" (read on the Gazette page of 8 May 2008, not deposited), which was this one then.
  Since 2026-12-23 the seat applies paragraphs 2 and 3 to every person first insured on or after 2008-05-01 (the first day after 30 April), whatever the caller says about this Law (R3, R4); a person first insured before that day is "not decided" on them, with TRUE and with FALSE.
  The contributor's comment on pull request #181 says that this paragraph extends only paragraphs 2 and 3 of Article 28, and not the whole article, to a person first insured between May and September 2008, and that Article 28 as a whole commences at the beginning of October 2008 (Article 108(1)(d)); the Gazette page of 8 May 2008 says the same (not deposited; F10).
  Since 2026-12-23 the seat gives such a person the grant of paragraph 2 or 3 where the person meets one of them, whatever else is reported; a person who meets neither has the grant of a route of the temporary articles where the facts meet one (T1 to T7), the reading named for a grant under paragraph 4, 5 or 7, and "not decided" for paragraph 6 and for a refusal of a person who reports a disability, a work-capacity loss of 40% or more or underground work (R6).
- **Temporary Article 10**: for persons within Article 4(1)(a) first insured before the Law came into force who had, before first working, an illness or impairment of the kind that would count as invalidity and cannot get an invalidity pension, an old-age pension "yaşları ne olursa olsun" (whatever their age) on at least fifteen years and "en az 3600 gün" of premiums; and, for persons whose old-age pension was granted while they used the disability tax reduction, "Bunlar hakkında 28 inci maddenin beşinci fıkrası ile 94 üncü madde hükümleri uygulanır" (the paragraph marked 7538/15), with a pension rate not lower than the rate calculated on 5,400 days.
  The encoding has the route of 3,600 days since 2026-12-23 (T5), and since 2026-12-24 its answer is "not decided", for want of an input for its disability.
- **Temporary Article 2** (the paragraph marked 7538/12): for those who ask for a pension under the fifth paragraph of Article 28, the pension rate for service before the Law is set with the repealed Article 61(4) of Law 506 taken into account.
  It states no age, days or premium condition.
- **Temporary Article 4** (marked 5754/68, and the paragraph marked 7517/41): for persons who were under Law 5434 and now fall within Article 4(1)(c), an old-age pension on at least 5,400 days (with a health-board report of at least 40% disability from before starting work); and a pension "yaş şartı aranmaksızın" (with no age condition) on 25 service years for those retired for lack of a post.
  The first is the route T6, whose answer is "not decided" since 2026-12-24, for want of an input for the start under Law No. 5434; the second is read and not encoded.
  The contributor's comment on pull request #128 says that the paragraph of Temporary Article 4 that it cites for the 5,400 days with at least 40% disability before entry into service is the seventh paragraph in the current consolidated text, and that the implementing regulation still cites it as the sixth, its number before Law No. 7517 inserted a paragraph in 2024.
  On 2026-12-23 we counted the paragraphs on the page: it is the seventh, and the sixth is the one that Law No. 7517 inserted; we have not read the regulation.
- **Temporary Article 103** (marked 7517/42): refers to Temporary Articles 4 and 95; it concerns only the retirement bonus ("emekli ikramiyesi") and sets no age or days condition.

The checker did not read the other temporary articles in full, and did not read the supplementary (Ek) articles.
It read only the sentences that matched its search in Temporary Articles 17, 30, 39, 43, 44, 69 and 74: none of the sentences it read in 17, 30, 43, 44, 69 and 74 states an old-age condition of Article 28, and in 39 the sentences it read have age 50 or 55 and 5,000-day terms inside a pension-rate formula for old Law 506 pensions (it did not read the rest of that article).
The other temporary articles did not match its search at all, or matched only on "yaşlılık" in other contexts, and it did not open them.
So a provision that bears on Article 28 and avoids the words the checker searched for may be missing.
It also did not read the Official Gazette copies of Laws 5754 and 7538: every amendment note above is as the page prints it.

### (d) What the encoding answers for a person who may be under Temporary Article 4, 7, 9 or 10

These provisions may apply to people the seat answers.
Since 2026-12-23 the encoding has a route for each of them (section "Routes of the temporary articles": Temporary Article 4, seventh paragraph, T6; Temporary Article 6, seventh paragraph, T1 to T3; Temporary Article 7, ninth paragraph, R4; Temporary Article 9, first and fifth paragraphs, T4 and T7; Temporary Article 10, first paragraph, T5).
Measured 2026-12-23 on main 1.7.119 and the unstable prerelease of 2026-12-18 (the same answer on both), and pinned by tests in `tr-5510-tests-temporary-articles.l4` and `tr-5510-tests-review.l4`.
The person is a woman born 1974-01-01 with a claim date of 2035-06-01, an Article 4(1)(a) employee, unless the row says otherwise; the caller's answer to "first insured under this Law" makes no difference in these rows (R4), except that TRUE with a first insured date before 2006-05-31 is invalid input.

| Person | What the caller gives | The encoding answers |
|---|---|---|
| Temporary Article 7: first insured under an earlier law on 2008-07-01 | 7,200 days | the standard pension of Article 28(2) (limits 58 and 7,200) |
| the same | 5,400 days | the reduced pension of Article 28(3) (age limit 61) |
| the same | 5,000 days | the grant of item (b) of Temporary Article 6, seventh paragraph (age limit 61, 4,600 days: T3) |
| the same, first insured on 2008-04-30 instead | 7,200 days | the grant of Temporary Article 9, first paragraph (age 58, 7,000 days: T4) |
| the same, first insured on 2008-04-30 | 4,599 days | "not decided" (the earlier arrangements are not worked out) |
| the same | 4,600 to 6,999 days | the answer that names the two readings of 30 April 2008: the earlier arrangements, "not decided", or paragraph 2 or 3 (item (b) for fewer than 5,400 days), the grant (F11) |
| Temporary Article 9(1), as the contributor's comment on pull request #181 gives it: a woman born 1976-01-01, 59 on the claim date 2035-06-01, first insured 2007-01-01, 7,000 days | | the grant of Temporary Article 9, first paragraph (age 58, 7,000 days: T4); the comment says that the article grants her the pension at 58 with 7,000 days, and that TRUE gave "not yet eligible" (it did, until change 37) |
| Temporary Article 10: first insured 2000-01-01, an illness or impairment before first working, 15 years, 3,600 days | `pre-entry severe disability` TRUE | "not decided": the encoding has no input for the disability of the former Article 53 of Law No. 506 (T5) |
| the same | `pre-entry severe disability` FALSE | "not decided" (R3, R4) |
| the same, 3,960 days | `pre-entry severe disability` TRUE | the grant of Article 28(4) that names who Article 28 reaches (F8) |
| the same, 16 years, 4,320 days | work-capacity loss 55% | the grant of Article 28(5) with the days of item (d) (16 years, 3,700 days: T1) |
| Temporary Article 4: Article 4(1)(c), first insured 1985-01-01, 20 years, 5,400 days | nothing else | "not decided" (R3, R4) |
| the same | work-capacity loss 40% | the answer that names the two readings of Temporary Article 4, seventh paragraph: it replaces paragraph 5, "not decided" (the 6,480 days are not reached), or it adds a route, the grant of paragraph 5(b) that may not reach a person first insured before this Law (F15) |
| the same | `pre-entry severe disability` TRUE | the same two readings, with paragraph 4 for the second |
| the same | disability of 40% or more shown before starting work, TRUE | "not decided": the encoding has no input for work under Law No. 5434 begun before the commencement (T6) |
| Temporary Article 4, 25 service years: born 1960-01-01, 9,000 days, 25 years, claim date 2010-06-01 | | "not decided" (read and not encoded) |
| Temporary Article 6(7)(d), as the contributor's comment on pull request #181 gives it (case 1): Article 4(1)(a), first insured 2008-07-01, loss 55%, 17 years, 3,700 days | | the grant of Article 28(5) with the days of item (d) (16 years, 3,700 days: T1) |
| Temporary Article 10(1), the same comment (case 2): Article 4(1)(a), first insured 2008-07-01, disability from before first working, 17 years, 3,600 days | | "not decided", for the disability that Temporary Article 10 asks (T5) |
| Temporary Article 9(5)(a), the same comment (case 3): Article 4(1)(a), first insured 2008-07-01, 20 years of underground work, 5,400 days, aged 49 | no continuity, days in that work or calendar years given | "not decided" (R6) |
| the same | continuous, 5,400 days in that work, 20 calendar years since it began | "not decided": the claim date, 2034-06-01, less 20 years does not show that the work began before the commencement (T7) |
| the same | the same with 26 calendar years | the grant of Temporary Article 9, fifth paragraph, item (a) (20 years, 5,000 days: T7) |
| Temporary Article 4, the same comment (case 4): Article 4(1)(c), first insured 2008-07-01, loss 55%, 17 years, 4,320 days | | the answer that names the two readings of Temporary Article 4, seventh paragraph (F15), each inside the readings of the commencement (F10) |
| Article 4(1)(a), first insured 2008-10-01, a disability from before first working, 17 years, 3,700 days; the same with a loss of 55% (the first two of the contributor's three examples on pull request #128) | | the grant of Article 28(4) with the days of item (c) (15 years, 3,700 days: T2), and the grant of Article 28(5) with the days of item (d) (16 years, 3,700 days: T1) |
| Article 4(1)(c), first insured 1990-01-01, a loss of 55%, 17 years, 4,320 days (the third example; the comment gives no date) | FALSE | the answer that names the two readings of Temporary Article 4, seventh paragraph (it replaces paragraph 5, "not decided", or adds a route, the grant that may not reach a person first insured before this Law) |
| the same | TRUE | invalid input, because a person first insured before the Law was accepted cannot have been first insured under it (R4) |

So a person whose facts meet the words of a route has that route's plain grant; where a reading of the text is open and gives different verdicts, the answer names both; and a person who meets none of them gets the answer the encoding gave before the routes, which is "not decided" where only a provision that is read and not encoded could grant.
Not run: persons under the other provisions of part (c), and other facts than those in the table.

## Fork register

Each fork lists the reading taken (the default), the other reading, and the words that license each.
Every fork is named in the description of the input it concerns (`tr-5510-seat.l4`; the first insured date names F6, F8, F10, F11 and F12, the claim date F5, F10 and F13, the pre-entry disability F14, the disability of Temporary Article 4 F15, and the underground inputs F16), and F1, F2, F7 (for the 55 of paragraph 7), F8, F9, F10, F11, F12, F15 and F16 are named in the answer too, where the two readings give a different verdict; F13 is named in the reason of the answer "not decided".

**F1 — Article 28(7): which are "the other conditions" (the answer names the reading).**
Text: "55 yaşını dolduran ve erken yaşlanmış olduğu tespit edilen sigortalılar, yaş dışındaki diğer şartları taşımaları halinde yaşlılık aylığından yararlanırlar" (lines 47-48): those who have completed 55 and are found prematurely aged benefit if they meet the other conditions except age.
Reading A (the contributor's, the default): the other condition is 5,400 days.
It rests on SGK Circular 2018/38, as the contributor cites it; the circular is not in the deposit and no deposited text sets the figure.
The contributor's comment on pull request #128 answers this fork: the circular restates Article 28(7) as three conditions, a finding of premature ageing, completion of age 55 and at least 5,400 days (Part 2, Chapter 3, section 2.2.1.4; the comment gives the pages of four copies), and SGK's public guidance says the same; the comment adds that a 2021 article (Çalışma ve Toplum 2021/3, pp. 1800-1801) reports 5,400 days as the majority view and cites two authors for 7,200 or 9,000.
The comment keeps 5,400 as the default and the other reading as a minority view, and so does the encoding.
The nearest deposited figure is the 5,400 days of Article 28(3) (lines 26-27), the lowest day count in paragraphs 2 and 3.
Reading B: "yaş dışındaki diğer şartları" means every condition of paragraph 2 other than age, so the days of Article 28(2)(a): 7,200 under Article 4(1)(a), 9,000 for the others (lines 11-14).
That is how the neighbouring paragraphs change an age and leave the rest: paragraph 6 changes only the age of paragraph 2 to 50 (lines 45-46), and paragraph 5 lifts only "the age conditions of paragraph 2(a)" (lines 41-42).
The answers differ for a person certified prematurely aged, of 55 or more, with at least 5,400 days and fewer days than B needs, unless the person has the age of Article 28(3) on both readings of F2, that is the higher of the two limits (then every reading grants through Article 28(3) or 28(7), and the answer is the plain Article 28(7) one).
Between the two limits of F2 the person is eligible on the default reading of each fork, and on the other reading of either fork alone (through Article 28(3) at the lower limit, or through Article 28(7) with 5,400 days), and refused only if both other readings apply together; the answer's other reading says so (`Article 28(7): the other reading, together with the other age band of Article 28(3)`).
There the answer is the constructor `eligible under Article 28(7) early-ageing pathway on one reading of the other conditions`, holding the reading applied, what it rests on, the days on that reading (5,400), the other reading and its days (7,200 or 9,000).
Elsewhere the answer is the contributor's, unchanged.
On reading A the other conditions are the 5,400 days of Article 28(3), and item (b) of Temporary Article 6, seventh paragraph, lowers exactly that figure for a person first insured from 2008-05-01 (4,600 days for 2008, 4,800 for 2010, 5,300 for 2015: T3).
The encoding keeps 5,400 days for Article 28(7) beside item (b): a woman of 56 certified prematurely aged who has the days of item (b) and fewer than 5,400, first insured on 2008-07-01 with 4,600 or 5,399 days, in 2010 with 4,800 or in 2015 with 5,300, is "not yet eligible" (measured 2026-12-23 on main 1.7.119; four test rows).
The contributor quotes a circular for "En az 5400 gün" (at least 5,400 days; we have not read it), which fits this, and the words of Article 28(7) say "other conditions" without naming a schedule.
Assumed, not ruled; decided by Claude 2026-12-23, pending Meng's review (open question 24).

**F2 — Article 28(3): which date fixes the age band (the answer names the reading).**
Text: paragraph 2(b) ends "yaş hadlerinin uygulanmasında (a) bendinde belirtilen prim gün sayısı şartının doldurulduğu tarihte geçerli olan yaş hadleri esas alınır" (lines 23-24): the age limits that apply are those of the date the day-count condition of (a) was completed; paragraph 3 adds three years to the limits of (a) and (b) (lines 25-27).
Reading A (the contributor's, the default): the 3 years are added to the band of the date the days that Article 28(3) asks of the person were completed: 5,400 days, or for an Article 4(1)(a) insured first insured from 2008-05-01 whom item (b) of Temporary Article 6, seventh paragraph, reaches, the lower figure of that item (4,600 to 5,300 days; the input `date the days required by Article 28(3) were completed`).
Reading B: the band is that of the date the days of (a) (7,200 or 9,000) were completed, as the words say, and the 3 years are added to it.
They differ whenever the date of the 5,400 days and the date of the 7,200 (or 9,000) days fall in bands of Article 28(2)(b) with different limits, for example 5,400 days completed in 2037 and 7,200 days in 2041 give a woman the limits 62 and 64 (a test in `tr-5510-tests-review.l4`).
On the contributor's own test of a woman of 61 with 5,400 days (5,400 days completed 2035-12-31, 7,200 days completed 2040-06-01), A gives "eligible under Article 28(3)" at 61 and B gives "not yet eligible" with a limit of 64 (run on main 1.7.119 and the unstable prerelease, 2026-12-22).
The answer names the reading where the two readings give a different verdict, that is for a person with 5,400 days or more who has the default limit and not the other: the constructor `eligible under Article 28(3) reduced 5400-day old-age pension on one reading of the age band` holds the reading applied, what it rests on, the age limit on it (61 in the example), the other reading and its limit (64).
Elsewhere the answer is the contributor's, unchanged, and the description of the input says so too.
The contributor's own test of this woman (`tr-5510-tests.l4`, the first test of its second section) now expects that constructor with the same verdict; its comment says so.
The limit on the other reading is not checked against the order of the two dates: 7,200 days cannot be reached before 5,400, so the date of the days of (a) is never earlier than the date of the 5,400 days; if the caller gives it earlier, the other reading's limit is lower and the answer does not announce it.

**F3 — Article 28(8): how many days make a year (recorded, not changed).**
Text: the added periods "emeklilik yaş hadlerinden de indirilir" are taken off the age limits (lines 52-53); the article gives no conversion from days to years.
Reading A (the contributor's, the default): 360 days a year, 30 days a month; 1,500 credited days are 4 years and 2 months.
Reading B: 365 days a year (or calendar years): 1,500 days are about 4.11 years, against 4.17 years on A, so the age limit is about 20 days later.
The age is now counted on the same convention (R2, F9).
The contributor's comment on pull request #128 says that SGK Circular 2018/38, section 3.2.3, confirms the 360-day year (1,000 care days give a credit of 250 days, stated as 8 months and 10 days).

**F4 — Article 28(8): which days are counted (the description names the reading).**
Text: "bu Kanunun yürürlüğe girdiği tarihten sonra geçen prim ödeme gün sayılarının dörtte biri" (lines 51-52): a quarter of the premium days that passed after this Law came into force.
Reading A (the contributor's, the default): only the days after entry into force and while the child needed constant care.
Reading B: every premium day after entry into force; the words name no condition on the child for the days.
The caller supplies the days, so the readings differ in what is typed; the description of the input says so.
The contributor's comment on pull request #128 says that section 2.2.4 of Circular 2018/38 confirms Reading A as the default: days count from the date fixed by the Health Board of the Social Security Institution, and only after the Law's commencement.
It adds, citing the Institution's public guidance, that if the child dies or the need for care ends, the days up to that point still count.
We have not read the circular or the guidance; the default and the readings are unchanged.
The comment also says that the description of the input should not suggest that the need for care must still exist on the claim date; that was not changed (question 5a).

**F5 — Temporary Article 95: a claim on the day of entry into force (recorded, not changed).**
Text: "Bu maddenin yürürlük tarihinden sonra aylık bağlanması için talepte bulunanlardan" (line 70): those who claim after the article's entry into force date.
Reading A (the contributor's, the default, tested by the contributor): a claim on 2023-03-03 itself is covered.
Reading B: "sonra" is after; a claim on 2023-03-03 is not, and the first covered day is 2023-03-04.
They differ for one day only.
The contributor's comment on pull request #128 says that Circular 2023/13 treats a claim made on 3 March 2023 as covered, which confirms Reading A as the default.
We have not read the circular; the default and the readings are unchanged.

**F6 — Temporary Article 95: the 1999-09-08 line (recorded, not changed).**
The encoding answers "ineligible" for a person first insured after 1999-09-08 even when the caller says the four earlier provisions cover them, and its reason says "outside the pre-Law 4447 transitional provisions listed in Temporary Article 95".
No deposited text gives that date or names Law No. 4447: neither deposited file contains "1999" or "4447" (checked 2026-12-22 by search).
Reading A (the contributor's, the default): the cut-off is exact.
Reading B: no date test; the caller's answer about the four earlier provisions and their other conditions decides, because those provisions are what the article names (lines 71-74).
The earlier provisions are not deposited, so neither reading can be checked here.
The contributor's comment on pull request #128 says that Circular 2023/13 treats 8 September 1999 as included for first insurance, which confirms the default.
We have not read the circular; the default and the readings are unchanged.

**F7 — Article 28(8): which age limits the credit comes off (the answer names the reading for the 55 of paragraph 7).**
Text: "emeklilik yaş hadlerinden de indirilir" (line 53): the plural, "the retirement age limits"; Article 28(7) gives the pension to those "55 yaşını dolduran" (who have completed 55) and found prematurely aged (lines 47-48).
Part 1, the limits of paragraphs 2, 3 and 6 (recorded, not changed).
Reading A (the contributor's, the default): the credit comes off the limits of paragraphs 2 and 3 and the 50 of paragraph 6.
Reading B: it comes off the limits of paragraph 2 and, through it, paragraph 3 only.
They differ for a miner who is also a woman with the child.
Part 2, the 55 of paragraph 7 (changed 2026-12-23).
Reading A (the contributor's, the default): the 55 is the age the person has attained on the claim date, counted from the date of birth (F9), and the credit does not lower it.
The contributor's comment on pull request #128 gives the reason: Article 8(1) of the Regulation on the Determination of Invalidity and Loss of Work Capacity (Official Gazette 28/9/2021, No. 31612; the comment links its page on the Ministry's site) makes completion of 55 a condition of the finding itself.
A few words of that article were read on the Ministry's page on 2026-12-23: it applies the finding to insured persons who have completed 55 ("55 yaşını dolduran sigortalılardan"); the Regulation is not deposited, and the comment says that it found no source that addresses a credit combined with the 55.
Reading B (the encoding's until 2026-12-23): the 55 is one of the "emeklilik yaş hadleri", so the credit lowers it, and a woman of 54 with 5,400 days, 1,440 of them care days (a credit of 360 days, one year), is eligible under paragraph 7 if the certificate input is TRUE.
They differ only for a woman with the credit who is certified prematurely aged and has not completed 55, with the other conditions of paragraph 7 met on the credit reading.
For her the answer is the constructor `the answer depends on a reading that the text does not settle`: the reading applied (the 55 on the attained age), what it rests on, its answer, the other reading and its answer (the F1 constructor of paragraph 7).
Elsewhere the answer is the one it was: a man, a woman without the credit, a woman who has completed 55 and a person without the finding are answered as before.

**F8 — Article 28(4), (5) and (7): do they reach a person first insured before this Law (the answer names the reading).**
Text: paragraph 2 opens "İlk defa bu Kanuna göre sigortalı sayılanlara" (lines 9-10): to those first treated as insured under this Law.
Paragraph 4 gives the pension to "sigortalılara" who were disabled before first working (lines 28-32), paragraph 5 to "sigortalılar" found to have lost 40% to 59% of working capacity (lines 33-42, which names paragraph 2(a) only to switch its age conditions off), paragraph 7 to "sigortalılar" who have completed 55 and are found prematurely aged (lines 47-48).
Paragraphs 4 and 5 state their own conditions; paragraph 7 states its conditions only by reference, "yaş dışındaki diğer şartları" (the other conditions except age, lines 47-48), which on F1 are those of paragraph 2 (7,200 or 9,000 days) or of paragraph 3 (5,400 days).
None of the three says that it is for people first insured under this Law.
Reading A (the contributor's, the default): paragraphs 4, 5 and 7 reach every insured person, whenever first insured.
Reading B: the opening words of paragraph 2 govern the whole article; the deposit then says nothing of a person first insured earlier, and the answer for that person is "not decided".
For paragraph 7 the argument for B is stronger than for 4 and 5, because its other conditions are those of paragraph 2 or of paragraph 3 on either reading of F1, and those paragraphs are written for people first insured under this Law.
They differ for a person first insured before this Law who meets the conditions of paragraph 4, 5 or 7.
For that person the answer is the constructor `eligible under a paragraph of Article 28 that may not reach a person first insured before this Law`: the paragraph applied (4, 5(a), 5(b) or 7, and for 7 the reading of F1), the reading applied, what it rests on and the other reading.
For a person first insured under this Law the answer is the contributor's, unchanged, except in the cases of R6 (a refusal of an Article 4(1)(a) insured first insured from 2008-10-01 who reports a disability or a work-capacity loss of 40% or more).
The encoding takes a person first insured before 2008-05-01 as a person first insured before this Law, whatever the caller says (R4): the deposit does not give the date from which this Law applies.
For paragraph 7 the answer for a person first insured before this Law says that the other conditions hold "on every reading of them" only with the days of Article 28(2)(a) or more; with 5,400 days and fewer, at the age limit of Article 28(3) or above too, it is the F1 text (the other conditions read as 5,400 days, and on the other reading the days of paragraph 2(a) are needed), because Article 28(3), which makes the two readings of F1 agree for a person first insured under this Law, is "not decided" for a person first insured before it.
Paragraphs 3 and 6 are not part of this fork: their words change the age limit of paragraph 2 (lines 25-27 and 45-46), so they reach the people paragraph 2 reaches, and for a person first insured before 2008-05-01 the answer is "not decided" (R3, R4); that too is a reading, and the one the words support most closely.
From 2008-05-01 to 2008-09-30 the same wording is given for a grant under paragraph 4, 5 or 7 to a person first insured under an earlier law who meets neither paragraph 2 nor paragraph 3, whatever the caller says about this Law (R6): the contributor's comment on pull request #181 says that Temporary Article 7, ninth paragraph, extends only paragraphs 2 and 3 of Article 28, so that for these entrants paragraphs 4, 5 and 7 stay under the transitional rules of Temporary Articles 4, 6, 9 and 10; we have since read Temporary Articles 4, 6 (seventh paragraph), 9 and 10 on the official page (section "Routes of the temporary articles"), and the routes T1 to T7 give their plain grants where their words are met.
Paragraph 6 is "not decided" for them, unless they meet paragraph 2 or 3: the comment says that Circular 2018/38, sections 2.2.1 and 2.2.1.3 (KAYSIS PDF p. 68, as the comment gives it; not read here), ties it to underground work from October 2008, and that Temporary Article 9 has separate rules for earlier miners (item (a) of its fifth paragraph is T7, which is not a route for paragraph 6).
Since 2026-12-23 an Article 4(1)(a) insured who meets the words of T1 or T2 has that route's plain grant, and the wording of this fork stays for paragraph 7 and for paragraphs 4 and 5 where no route applies (an Article 4(1)(b) insured, an Article 4(1)(c) insured, in the readings of F15, and, for paragraph 4, an Article 4(1)(a) insured first insured before the commencement).
Since 2026-12-24 a grant under paragraph 5 to an Article 4(1)(a) insured first insured before the commencement who claims before 2025-01-15 is `not decided: the missing fact is whether Article 28(5) applied to an Article 4(1)(a) insured first insured before the Law came into force who claims before 15 January 2025; the rules of Law No. 506 on the disability tax reduction, which were repealed on that day, are not encoded` (decided by Claude 2026-12-24, pending Meng's review; change 75).
What we hold for it: Law No. 7538, in force on that day, repealed Temporary Article 87 of Law No. 506 and the second paragraph of Temporary Article 10 of this Law, and the third paragraph of Temporary Article 10, as that Law changed it, keeps in payment the pensions granted through the disability tax reduction and applies Article 28(5) to them.
That the Institution did not apply Article 28(5) to this group before that day is the contributor's account (the contributor's comment on pull request #194, which gives Circular 2018/38, PDF pp. 66, 68 and 73 to 74, incorporating Circular 2025/4); not read by us.
Only the grant of paragraph 5 is replaced: the person is assessed again without the loss, so a grant under another paragraph (paragraph 7, for a person of 55 found prematurely aged) is still the answer.
An Article 4(1)(b) or (c) insured keeps the wording of this fork.
For a person first insured from 2008-10-01 to 2008-10-30 the test is made on each reading of the commencement (F10): on the reading applied she is after it and has the plain grant of paragraph 5, and if the Law came into force after her first insured date she is an earlier entrant, "not decided", so the answer names both readings.
Where another provision grants without the loss, the answer stays the plain grant of paragraph 5 (decided by Claude 2026-12-24, pending Meng's review; change 86).
This includes a person whose only other grant is that of paragraph 6, which itself depends on the day of commencement (F10); that waits with paragraph 6.

**F9 — Article 28(2)(a): how the age is counted (the answer names the reading).**
Text: "yaşını doldurmuş olmaları" (has completed the age, line 11); the Law does not say how an age is counted in months and days.
Reading A (the contributor's, the default): the date of birth is subtracted from the claim date field by field and a month of 30 days is borrowed when a field is short; the result in years, months and days is taken in months of 30 days and years of 360 days.
The contributor's comment on pull request #128 says that SGK Circular 2018/38, section 3.1, Example 1, counts so (the comment links the circular's pages): born 25 June 1951, claim date 19 March 2009, 57 years, 8 months and 24 days.
The circular has not been read for this encoding; the arithmetic of that example is right.
Reading B (the encoding's until 2026-12-23): the completed calendar months since the date of birth, times 30, plus the real days since the last completed month (at most 29): the example gives 22 days, because February 2009 has 28.
They differ by a few days whenever the month borrowed does not have 30 days, and for a person born on 29 February: by the subtraction she is 58 on 1 March 2038 (born 1980-02-29) and, on B, on 28 February.
The answers differ only for a person on the edge: the woman born 1977-06-25 who claims on 2035-03-19 with 7,200 days, 384 of them care days (a credit of 96 days, 3 months and 6 days), is exactly at her limit of 57 years, 8 months and 24 days on A and 2 days short on B.
For her the answer is the constructor `the answer depends on a reading that the text does not settle`: the reading applied, what it rests on, its answer (eligible under Article 28(2)), the other reading and its answer (not yet eligible, with the limits 58, 7,200 and 61).
Elsewhere the answer is the one it was.
Forks F7 and F9 are applied one inside the other: F7 compares its two readings of the 55 on one way of counting the age, and F9 compares the verdicts of its two ways of counting, each on the default reading of F7.
A case in which the verdict changes only with the calendar count and the credit reading of F7 together gets a plain answer (the contributor's boundary case: a woman born 1980-07-25 on a claim date of 2035-04-18; open question 10).
A difference of 30 days (born on the 1st, claim date the 31st) is counted as 29 on A, so that no age is complete before its birthday (assumed, not ruled; kept as an explicit assumption, as the contributor's comment on pull request #181 asks: R2).
The contributor's comment on pull request #181 adds that section 3.1 of Circular 2018/38 (KAYSIS PDF p. 20, printed p. 7) expressly addresses private-sector employees born on 29 February who apply on 28 February in a non-leap year, and states that if the other conditions are met the pension starts on 1 March.
We have not read the circular: this is the contributor's statement.
What the encoding answers for that case (a woman born 1980-02-29 and an Article 4(1)(a) employee with 7,200 days, claiming on 2038-02-28, as in the test in `tr-5510-tests-review.l4`): the constructor `the answer depends on a reading that the text does not settle`, whose reading applied (the default, the subtraction field by field: 57 years, 11 months and 29 days) is "not yet eligible" and whose other reading, the real days, is "eligible"; on 2038-03-01 it is "eligible".
The verdict of the default reading on 28 February agrees with the passage as the contributor gives it (no pension on 28 February, a pension on 1 March), but the answer still offers the other reading, which the passage excludes for this group, and the encoding has no start date to say "from 1 March" (open question 11).
Nothing was changed.
The same comment adds that the next page of the circular exempts from refusal a claimant who completes the age within one month of the claim; no deposited text says so and the encoding does not encode it.

**F10 — Article 108: which day of October 2008 the Law came into force (the answer names the reading for the routes that turn on it).**
Text: Article 108, lettered paragraph (d), as replaced by Law No. 5754 Article 74: "Diğer hükümleri 2008 yılı Ekim ayı başında" (the other provisions: at the beginning of October 2008) (read on the Gazette page of 8 May 2008, not deposited).
The page names no day, and the consolidated text of Article 108 is not held (the section "Where the words come from").
Other words fit it: Temporary Article 7 speaks of "1/10/2008 tarihinden önceki yurt dışı borçlanma süreleri" (periods of purchased service abroad before 1/10/2008) and "2008 yılı Eylül ayında yürürlükte bulunan gelir tablosu" (the income table in force in September 2008), and its ninth paragraph shows that the old laws still took new entrants after 30/4/2008.
Reading A (the contributor's, the default): the Law came into force on 2008-10-01, the first day of the month (the constant `Article 28 first day`).
Reading B: it came into force on a later day of October 2008.
They differ for the routes that turn on being "before the commencement" (T1 for a claim before 2025-01-15, T2, T5, T6, T7) and for the grant of paragraph 5 to an Article 4(1)(a) insured who claims before that day (F8), and only for a first insured date from 2008-10-01 to 2008-10-30: a person first insured before 2008-10-01 is before the commencement, and a person first insured on 2008-10-31 or later is not, on both readings.
The page says the beginning of October and names no day, so the fork covers the whole month (our choice, on the safe side): a person first insured from 2008-10-01 to 2008-10-30 is before the commencement if it fell later in the month.
2008-10-31 itself has a plain answer, because nobody first insured on that day is before the commencement on any reading: the Law was in force by the last day of October on every reading (the constant `Law 5510 commencement: latest day`).
The contributor's comment on pull request #194 asks for a fork over 1 to 14 October only, and only for an Article 4(1)(a) or (c) insured who is paid on the 15th, on Article 3(14) of this Law (PDF p. 2) and Circular 2018/38 (PDF pp. 169 and 183): the contributor's account; not read by us; so the fork stays over the month and for every category until Article 3(14) is read.
Until 2026-12-24 the range was 2008-05-01 to 2008-12-30, from the words of Temporary Article 6 and 7 alone, because Article 108 had not been read (change 82).
The date of the claim turns on it too: the Law has to be in force when the claim is made.
Temporary Article 9, first to fourth paragraphs, came into force on 2008-04-30 (Article 108, lettered paragraph (b), read on the Gazette page of 8 May 2008, not deposited), so the grant of its first paragraph holds for a claim from that day and names no reading of the commencement; what follows is about every other answer.
A claim made before 2008-10-01 has the answer `not decided: the claim was made before the day the Law came into force`, whether or not the facts would give a pension.
Item (b) of Temporary Article 6, seventh paragraph, and the ninth paragraph of Temporary Article 7 are in lettered paragraph (b) as well, but they change and extend paragraphs 2 and 3 of Article 28, so a claim that rests on them waits for Article 28 (decided by Claude 2026-12-24, pending Meng's review).
A claim from 2008-10-31 is under the Law on every reading.
For a claim from 2008-10-01 to 2008-10-30 the answer names both readings where one of them grants: on reading A the Law is in force, and on reading B it came into force after the claim (measured 2026-12-24: a person first insured in 1985 with 20 years of continuous underground work and 5,000 days in it has the plain grant of Temporary Article 9, fifth paragraph, item (a), for a claim on 2008-10-31, the answer that names both readings for a claim on 2008-10-01 or 2008-10-30, and "not decided" for a claim on 2008-09-30).
Where no reading grants, the claim date in that range changes nothing and the answer is the ordinary one.
The same wrapper covers every answer, the ordinary grants and the refusals of the ordinary assessment as well as the routes of the temporary articles.
Invalid input and the procedural bars of Article 28(9) and (10) are about the inputs and not about the day, and stay.
Article 28(6) also turns on 2008-10-01 without naming F10: a person first insured from 2008-05-01 to 2008-09-30 who reports underground work is "not decided" unless paragraph 2 or 3 or a route grants, and from 2008-10-01 paragraph 6 grants at 50 (R6).
It is the same kind of case as the grant of paragraph 5 of change 86: for a person first insured from 2008-10-01 to 2008-10-30 the plain grant of paragraph 6 depends on the day of commencement and does not say so.
It is older than the changes of 2026-12-24, it is not changed, and it waits.
For a person in the range the answer is computed on each reading and is the constructor `the answer depends on a reading that the text does not settle` where the verdicts differ (a grant against no grant), with reading A as the reading applied.
Where both readings grant, the answer is the grant on the reading applied (for example the grant of Article 28(4) that names who Article 28 reaches and the grant of item (c) are different constructors with the same verdict, and the answer is the one of the reading applied).
The wrapper of the commencement compares whether the answer of each reading grants, and does not look inside an answer that names a reading of another fork: an answer of F1, F2 or F8 counts there as a grant (it grants on its reading applied), so that where both readings of the commencement give a grant or such an answer, the commencement is not named, even if one of them gives no grant on the other reading of that fork.
Where it hides a reading (measured 2026-12-24 on `main` 1.7.119 and the unstable prereleases of 2026-12-18 and 2026-12-23; each case has a test row): a woman of 61 first insured on 2008-10-15 with the facts of Temporary Article 9, fifth paragraph, item (a), 5,000 days and 7,200 days completed in 2040, has the answer of F2 for item (b), and the answer does not say that she has the plain grant of the paragraph if the Law came into force after that date.
A woman of 56 first insured on 2008-10-01 with the report and 5,400 days, found prematurely aged, has the grant of Article 28(7) on one reading of F1, and the commencement is not named, though on its other reading she has the answer of F8.
An Article 4(1)(b) insured of 56 with a loss of 55%, 26 years and 5,400 days first insured on 2008-10-15 has the plain grant of Article 28(5)(a) and no fork is named, though if the Law came into force after that date and paragraph 5 does not reach a person first insured before the Law (F8, reading B) she has none.
A woman of 56 with a loss of 55%, 16 years and 5,400 days, found prematurely aged and first insured on 2008-10-15, an Article 4(1)(a) insured who claims on 2024-12-01, has the plain grant of Article 28(5) and no fork is named: without the loss she has the grant of paragraph 7 on one reading of F1, which counts as a grant (change 86), though if the Law came into force after 2008-10-15 the grant of paragraph 5 is not shown to reach her (F8).
A woman of 52 with a loss of 55%, 16 years, 7,200 days and 20 years of underground work, first insured on 2008-10-01, an Article 4(1)(a) insured who claims on 2024-12-01, has the plain grant of Article 28(5) as well, though first insured on 2008-09-30 she is "not decided": here the reason is not the comparison but the grant of paragraph 6, which is given from 2008-10-01 on without naming the commencement; it waits with paragraph 6.
In a sample of 2,000 random cases checked on 2026-12-23, over the earlier range of 2008-05-01 to 2008-12-30, most of the cases that the plain comparison hid turned on F8; the sample is not kept in this repository and was not drawn again for the range of today.
Looking inside those answers would name the commencement for people who have the pension on every reading; the comparison is kept plain for that reason, and the cases above, but for the woman of 52, are its cost: a limit chosen by us (open question 23).
Decided by Claude 2026-12-24, pending Meng's review.

**F11 — Temporary Article 6(7)(b)(1), Temporary Article 9, first paragraph, Temporary Article 7, ninth paragraph: which regime has the day 2008-04-30 (the answer names the reading).**
Text: item (b)(1) runs "30/4/2008 tarihi ile 31/12/2008 tarihleri arasında" (between 30/4/2008 and 31/12/2008); Temporary Article 9, first paragraph, "8/9/1999 tarihinden 30/4/2008 tarihine kadar" (from 8/9/1999 to 30/4/2008); Temporary Article 7, ninth paragraph, "30/4/2008 tarihinden sonra" (after 30/4/2008).
Reading A (the contributor's, the default): 30 April 2008 is with the earlier arrangements, so a person first insured that day is under Temporary Article 9, first paragraph (T4) and has no paragraph 2 or 3 of Article 28; item (b) runs from 2008-05-01.
The contributor says that sections 2.1.2 and 2.1.3 of Circular 2018/38 place the day with the earlier arrangements and start the new one on 1 May, and that the statute prints 30 April 2008 in both Temporary Article 6 and Temporary Article 9 (we have not read the circular); Temporary Article 7, ninth paragraph, speaks of people first insured after that day, which fits.
Reading B: item (b)(1) takes the day as its words read, so that the person is among those first insured from that day, whom paragraphs 2 and 3 of Article 28 reach, and has the days of item (b) (4,600) for Article 28(3); a person with 5,400 days or more has paragraph 3 itself.
They differ for a woman first insured on 2008-04-30 with 4,600 days or more who is at the age limit of Article 28(3) and has no grant of Temporary Article 9, first paragraph: the answer is the constructor `the answer depends on a reading that the text does not settle`, with "not decided" (the earlier arrangements, apart from Temporary Article 9, are not worked out) as the reading applied and the grant of paragraph 2 or 3 on the other: the grant of item (b) for 4,600 to 5,399 days, and the grant of paragraph 3 for 5,400 days or more (measured 2026-12-23: 4,599 days "not decided"; 4,600 to 6,999 days the constructor; 7,000 days the plain grant of Temporary Article 9, first paragraph, which both readings give).
Where both readings grant (a woman of 61 with 25 years since first insured and 4,500 days, or 5,000 days, is the plain grant of Temporary Article 9, first paragraph) no reading is named (R5).
Both ends of Temporary Article 9, first paragraph ("kadar") are in the range: assumed, not ruled.
Item (b) is written for those under "4 üncü maddesinin birinci fıkrasının (a) bendi", the Article 4(1)(a) insured, so reading B is computed for that branch only; an Article 4(1)(b) or (c) insured first insured on 2008-04-30 whose only paragraphs are 2 and 3 is "not decided" on both readings, because the only words for such a person are those of Temporary Article 7, ninth paragraph, "30/4/2008 tarihinden sonra" (tested with 9,000 days and with 5,400 days); with other facts the answer is another one (an Article 4(1)(c) insured with the report and 5,400 days is "not decided" for the start of work under Law No. 5434, T6, and an Article 4(1)(b) insured with a loss of 55% and 5,400 days the grant of Article 28(5)(a) that names F8).
Where the answer applied is itself an answer that names a reading of F1, F2 or F8 and item (b) leaves the person under Article 28(3), the day is named too: a woman of 61 first insured on 2008-04-30 certified prematurely aged with 5,400 days has the grant of Article 28(7) on one reading of the other conditions (and that may not reach a person first insured before the Law), and on reading B the plain grant of Article 28(3) at 61.

**F12 — Temporary Article 6, seventh paragraph, items (b) to (e): when the first 100 days are added, and whose year counts.**
Text: item (2) of each item says "1/1/2009 tarihinden itibaren sigortalı sayılanlar için ise her takvim yılı başında [the figure] güne 100 gün eklenmek suretiyle [the cap] günü geçmemek üzere" (for those counted as insured from 1/1/2009, with 100 days added at the start of each calendar year to [the figure], not above [the cap]).
Reading A (ours, the default; the table of "The year-by-year schedules" above): 1/1/2009 is itself the start of a calendar year, so a person first insured in 2009 needs the figure plus 100; and the figure is fixed by the year of the first insured date, which is what "sigortalı sayılanlar" (those counted as insured) says.
Reading B: a person first insured in 2009 needs the figure and the first addition is on 1/1/2010, so that every row moves one year later ((b) reaches 5,400 in 2017, (c) 3,960 in 2012, (d) 4,320 in 2016, (e) 4,680 in 2015).
Reading C: the figure of one person climbs with each new calendar year until the claim.
Reading A is the more natural: on B item (2) gives a person first insured in 2009 the same figure as item (1), and the break at 31/12/2008 would do nothing; on C the words "sigortalı sayılanlar" would not matter.
The answer names A and B for a person first insured from 2009-01-01 where the verdicts differ: A refuses and B grants for days from B's figure up to A's (the figure of a person first insured in a year is, on B, the figure that A gives for the year before).
For a person first insured in 2009 that figure is the base that item (d)(2) and item (e)(2) state themselves, 3,700 and 4,100 days, whatever the claim date: Law No. 7538 changed items (d)(1) and (e)(1) only, so item (1) does not enter (decided by Claude 2026-12-23, pending Meng's review).
A woman first insured on 2009-01-01 with a loss of 55%, 16 years and a claim on 2025-01-14 therefore has, with 3,700 to 3,799 days, the answer that names F12 with the grant of 3,700 days on B, and with 3,800 to 4,319 days the plain grant of item (d)(2); item (e) is the same, with 4,100 and 4,200 days.
The schedules rise with the year, so the figure of B is never above that of A.
B is computed as the answer for the same person with a first insured date of 31 December of the year before (2008-12-31 for 2009).
Reading C is not computed, and the answer does not name it: on C the figure climbs with each calendar year until the claim, so it is never below the figure of A, and a person who is refused on A is refused on C too, while a person who is granted on A may be refused on C.
Reading A is applied (assumed, not ruled).
The contributor says that a circular prints the schedule of item (b) as A gives it (4,600 for 2008, 4,700 for 2009, 5,300 for 2015, 5,400 from 2016); we have not read it, and nothing is said of items (c) to (e).

**F13 — Law No. 7538, Articles 14 and 15: from which day the new figures apply.**
Text: Article 23 of Law No. 7538 puts Articles 14 and 15 in force on the date of publication, 2025-01-15 (the sentence was read from its structure and digits: the Turkish letters of our copy of the Gazette page are garbled).
Reading A (ours, the default): the figures of items (d)(1) and (e)(1) apply to claims made from 2025-01-15 (the input `pension claim date`) by a person first insured before the commencement; for an earlier claim by such a person the items set no figure, and the answer is "not decided" with that reason, unless the rest of the assessment already grants.
A person first insured from the commencement to 2008-12-31 had the same figures before Article 14, from Law No. 5754, Article 69 (read on the Gazette page of 8 May 2008, not deposited), so this fork does not touch that person (change 83).
Where it does, the answer is that grant: a person first insured on or after 2008-10-01 with a loss of 50% to 59% and 4,320 days, who claims on 2025-01-14, has the grant of Article 28(5)(a), whose 4,320 days are more than the 3,700 of item (d)(1); up to a first insured date of 2008-10-30 the answer names both readings of the commencement (F10), and from 2008-10-31 the grant is plain.
For an Article 4(1)(a) insured first insured before the commencement the grant of Article 28(5) is no such grant, and the answer is "not decided" (F8).
Reading B: they apply to rights that arose from that day, that is to a person who met the conditions from that day.
Reading C: they apply from the pension start.
The text does not say which; the answers do not name this fork.
The contributor says that the new figures apply to claims from 15 January 2025.
Assumed, not ruled.

**F14 — Temporary Article 10, first paragraph: beside Article 28(4) or in its place; the yardstick of the disability; "yaşları ne olursa olsun".**
Text: "yaşları ne olursa olsun en az onbeş yıldan beri sigortalı bulunmak ve en az 3600 gün ... primi ödemiş olmak şartıyla yaşlılık aylığından yararlanırlar" (whatever their age, with at least fifteen years since first insured and at least 3,600 days), for an Article 4(1)(a) insured first insured before the Law who, before first working, had an illness or impairment "506 sayılı ... Kanununun mülga 53 üncü maddesine göre malûl sayılmayı gerektirecek derecede" (of the degree that would make a person invalid under the repealed Article 53 of Law No. 506) and for that reason cannot draw the invalidity pension.
Part 1, beside or in place (the answer does not name it).
Reading A: the article stands beside Article 28(4), whose words are general.
Reading B: the article is the special rule for this very group and replaces it.
They differ for a person who meets the test of Article 28(4) with 3,960 days: on A she has the grant of paragraph 4, on B only the article, which is "not decided"; the answer is the grant of paragraph 4 that names who Article 28 reaches (F8), which is reading A (question 16).
Part 2, the yardstick (two facts since 2026-12-24).
The article's yardstick is Article 53 of Law No. 506, repealed and not read; the input `pre-entry severe disability` carries the yardstick of Article 25(2) of this Law (also not read).
Until 2026-12-24 the encoding took them as one fact; now the input does not establish the first, and the article is "not decided" (T5; decided by Claude 2026-12-24, pending Meng's review).
They differ for a person who meets Article 25(2) and not Article 53 of Law No. 506.
The contributor's account of the difference, not read by us (the contributor's comment on pull request #194, which gives Law No. 4958, Article 33, Law No. 506, PDF pp. 20 to 21, and Law No. 5510, Article 25, PDF p. 26): Article 53 asked a loss of at least two thirds of general work capacity, and Article 25 asks 60%, so a person with a loss of 62% from before first working can meet the second and not the first.
Part 3, "whatever the age".
Reading A (taken): no age condition for the pension.
Reading B: no age condition, but age may still matter in counting the 15 years, because Article 38(2) (not read) normally starts the insured period at the age of 18; the same question touches the 16 and 18 years of Article 28(5).
The encoding counts the years as the input `insurance period years`, as it does for Article 28(4).

**F15 — Temporary Article 4, seventh paragraph: does it replace paragraphs 4 and 5 of Article 28 for an Article 4(1)(c) insured, or add a route (the answer names the reading).**
Text: "istekleri halinde bu madde hükümleri esas alınarak yaşlılık aylığı bağlanır" (at their request the old-age pension is granted on the basis of the provisions of this article), for those who started work under Law No. 5434 before the Law with a report of a disability of 40% or more obtained before starting work, or a documented congenital one, and who on the claim date are insured under Article 4(1)(c); and for a loss found after starting work, "haklarında bu fıkra hükümleri uygulanır" (the provisions of this paragraph are applied to them) on 5,760 or 6,480 days.
Reading A (the contributor's, the default, applied): the paragraph replaces paragraphs 4 and 5 of Article 28 for this group: the fourth and fifth paragraphs of Temporary Article 4 put the group under Law No. 5434 unless this Law says otherwise, and the seventh paragraph is the special rule.
Reading B: the paragraph adds a route: the fourth paragraph yields to "aksine bir hüküm" (a contrary provision) of this Law, which paragraphs 4 and 5 of Article 28 could be, and the pension is granted "istekleri halinde" without excluding another.
They differ for the contributor's case 4 (an Article 4(1)(c) insured first insured 2008-07-01 with a loss of 55% found after starting work, 17 years, 4,320 days): on A the 5,760 days are not reached and, as for every person who reports a loss of 40% or more, the refusal is "not decided" (R6), on B she has the grant of Article 28(5)(a) (16 years, 4,320 days; worded as in F8 for a first insured date before October 2008).
The answer is the constructor `the answer depends on a reading that the text does not settle` with A as the reading applied.
It also differs for the same person first insured from 2008-10-01 to 2008-10-30: on the reading applied of the commencement (F10) she is first insured after it, and paragraph 5(a) grants (16 years, 4,320 days); if the Law came into force later than her first insured date she started work before it, and then she has "not yet eligible" on A and the grant of paragraph 5(a) on B.
The answer names F15 there as well, with the two readings of the commencement inside the reading applied (the nested answer is long, and the reading applied of F15 is the first of its two answers).
Two further readings, both assumed, not ruled: the person must be insured under Article 4(1)(c) on the claim date for the second sentence as for the first (the sentence may import the conditions of the first, or only its result); and, where the days of the paragraph are not met, the group whose paragraphs 4 and 5 it may replace is every Article 4(1)(c) insured first insured before the commencement (and the caller's answer to "first insured under this Law" makes no difference: change 50), though that does not show that the person started work under Law No. 5434 (T6).
A disability of 40% or more that existed before starting work but was shown by no report and is not congenital falls under the first sentence for want of a report, and the second covers a loss found after starting: which applies is not in the text.

**F16 — Temporary Article 9, fifth paragraph, item (a): "20 yıldan beri" (the answer names the reading).**
Text: "En az 20 yıldan beri Bakanlıkça tespit edilen maden işyerlerinin yeraltı işyerlerinde sürekli çalışan ve bu işlerde en az 5000 gün ... primi ödeyen sigortalılara yazılı talepleri halinde 28 inci maddenin ikinci fıkrasının (a) bendindeki yaş şartları aranmaksızın yaşlılık aylığı bağlanır" (for those insured under Law No. 506 who have worked continuously for at least 20 years in the underground workplaces of the mines the Ministry has listed and paid at least 5,000 days of premiums in that work: the pension at their written request, without the age conditions of paragraph 2(a)).
Reading A (ours, the default, applied): "20 yıldan beri" is 20 calendar years since the work began (the input `calendar years since the underground work began (Temporary Article 9(5)(a))`).
Reading B: 20 years worked (the input `underground mining years (Art. 28(6))`, as for paragraph 6).
They differ for a person who began 20 or more calendar years ago and has worked fewer than 20 years: the answer is the constructor `the answer depends on a reading that the text does not settle` with A applied.
Where the calendar years do not show that the work began before the commencement (T7) the answer is "not decided" on both readings, and this fork is not named.
The continuity ("sürekli"; what breaks it) and the listing of the mine are the caller's statement; the 5,000 days must be in that work and not in all (the input `premium days in that underground work (Temporary Article 9(5)(a))`).
The quarter that the sixth paragraph adds counts toward "toplam prim ödeme gün sayıları" (the total), which we read as not counting toward the 5,000: assumed, not ruled.
Paragraph 6 of Article 28 has no first-work date, so on its words an earlier entrant could use it as well as this item; the contributor's split (earlier miners under Temporary Article 9, later under Article 28(6)) rests on a circular that we have not read, and the encoding does not apply it: Article 28(6) is as it was (R3, R6).

## Decisions made on review

- **R1 — the age is measured on the claim date** (the input `pension claim date`, which the seat already asked for), not on today's date and not on the date the days were completed. The text says "yaşını doldurmuş olmaları" (has completed the age, line 11) and does not say when. Decided by Claude 2026-12-22, pending Meng's review.
- **R2 — the age is counted in 30-day months and a 360-day year, by subtracting the date of birth from the claim date field by field.**
  The days of the date of birth are taken from those of the claim date, then the months, then the years, and a month of 30 days is borrowed when a field is short; the credit comes off in the same unit (F3).
  So a person is exactly 58 on the 58th birthday and the day before is short of it.
  A difference of 30 days (born on the 1st, claim date the 31st) is counted as 29, so that no age is complete before its birthday (assumed, not ruled; kept as an explicit assumption, as the contributor's comment on pull request #181 asks).
  The comment says that without the cap a person born on 1 February would complete the age one day early, on 31 January.
  It says that Circular 2018/38 has no age example for this case, but that two limitation-period examples in the official consolidated circular (KAYSIS PDF p. 138, printed p. 125, and KAYSIS PDF p. 250, printed p. 237) subtract the 1st from the 31st and leave the 30 days without carrying them into a month, which for whole-year age thresholds gives the same result as the cap of 29.
  We have not read the circular or those pages: this is the contributor's statement.
  A person born on 29 February reaches an age on 1 March of a year that has no 29 February (born 1980-02-29: 57 years, 11 months and 29 days on 2038-02-28, 58 years and 2 days on 2038-03-01); on the other reading (F9) it is 28 February.
  No deposited text says so.
  Until 2026-12-23 R2 counted the real days after the last completed month; the contributor's comment on pull request #128 says that SGK Circular 2018/38, section 3.1, Example 1, subtracts field by field with a month of 30 days, and that this also confirms R1.
  The circular has not been read for this encoding.
  The way of counting stayed a reading the text does not settle and is fork F9.
  Decided by Claude 2026-12-22, changed 2026-12-23, pending Meng's review.
- **R3 — for a person first insured before 2008-05-01, an answer that rests on paragraph 2, 3 or 6 is "not decided"; a grant under paragraph 4, 5 or 7 stays, with the reading named (F8).** Paragraph 2 opens "İlk defa bu Kanuna göre sigortalı sayılanlara" (lines 9-10), and paragraphs 3 and 6 work by changing its age limit, so they reach the people it reaches. The deposit does not say what governs anyone else, so for them the seat gives neither a refusal nor a grant on paragraph 2, 3 or 6, and says that it is not decided. Paragraphs 4 and 5 state their own conditions and paragraph 7 states its own by reference to those of paragraph 2 or 3 (F8); none mentions first insurance, so the contributor's grants stay and the answer says what that reading rests on and gives the other reading (F8). The seat's own invalid-input checks, the invalid-input check of the Article 28 assessment and the procedural bars of paragraphs 9 and 10 apply to everyone, so a loss of 150% is invalid input whoever the person is. A miner who is also certified prematurely aged has paragraph 6's answer in the rules, which comes first; for a person first insured before 2008-05-01 the wrapper gives paragraph 7's grant (naming the reading), which paragraph 7 gives on the contributor's reading. Until 2026-12-23 this held for everyone whom the caller said was not first insured under this Law, whatever the first insured date, and not for one for whom the caller said TRUE; since then it holds for every first insured date before 2008-05-01, and for no later one (R4). Decided by Claude 2026-12-22, changed 2026-12-23, pending Meng's review.
- **R4 — the seat asks whether the person was first insured under this Law, and the first insured date decides, not the answer.**
  Temporary Article 7, ninth paragraph, applies paragraphs 2 and 3 of Article 28 to those first insured under Laws 506, 1479, 5434, 2925 and 2926 after 30/4/2008 (the section "What the official page shows", part (c); the article is not deposited).
  So for a first insured date on or after 2008-05-01 paragraphs 2 and 3 apply whatever the caller says: a person first insured under this Law, and a person first insured under one of those laws after 30 April, both have them; the rest of Article 28 applies from 2008-10-01 on, paragraph 6 included (R6; 2008-10-01 is the first day of the month that Article 108 names: F10).
  For a first insured date before 2008-05-01 the deposit does not say what governs such a person, and the seat does not work it out: whether the caller says TRUE or FALSE, an answer that rests on paragraph 2, 3 or 6 is "not decided", and a grant under paragraph 4, 5 or 7 names the reading (R3, F8).
  The contributor's comment on pull request #181 says that the date should control, because Article 28 took effect at the beginning of October 2008 (Article 108(1)(d); the Gazette page says the same: F10), and that TRUE before 2008-05-01 must not override the transitional regime: its example, a woman of 59 first insured on 2007-01-01 with 7,000 days, got "not yet eligible" with TRUE, although Temporary Article 9(1) grants her the pension at 58 with 7,000 days (not read here).
  It suggests returning "not decided" or rejecting TRUE before 2008-05-01.
  Since 2026-12-23 she gets "not decided" with TRUE and with FALSE (change 37), and, since the same day, the grant of Temporary Article 9, first paragraph, with both (T4, change 45).
  The input is kept, so that no caller's call has to change: the comment says that keeping it for backwards compatibility is fine, and our question whether it should go is answered by it.
  The deposit also gives the day the Law was accepted, 2006-05-31 (line 2), and nobody can have been first insured under a Law before it was accepted: TRUE with an earlier first insured date is refused as invalid input.
  That is a lower bound, not the date from which the Law applies, so TRUE with a date between the acceptance and 2008-05-01 is not refused.
  The caller's answer is consulted for that refusal only.
  Two other options, recorded and not taken: "not decided" for every answer with TRUE before 2008-05-01, which would make a grant of paragraph 4, 5 or 7 with TRUE "not decided" where FALSE names the reading and grants; and rejecting TRUE before 2008-05-01 as invalid input, which would make an existing call fail.
  The one taken is that TRUE gives what FALSE gives: the same facts, the same answer, whichever the caller says; this holds for the routes of the temporary articles too (change 50).
  Decided by Claude 2026-12-23, pending Meng's review.
  The contributor's comment on pull request #128 asks that the yes or no be dropped and paragraphs 2 and 3 tested against 2008-05-01; the input is kept.
- **R5 — the answers of F1 and F2 name the readings only where they differ.** A constructor that announced a fork where both readings give "eligible" would tell the person something that is not so. Decided by Claude 2026-12-22, pending Meng's review.
  Where one of the two answers that a fork names is itself an answer that depends on a reading, the fork is named if the verdicts of the two answers differ on any reading they name, and not only on the reading applied of the inner one (an Article 4(1)(c) insured with a loss of 55%, 17 years and 4,320 days first insured on 2008-10-15: the inner answer is not yet eligible on one reading of the commencement, and the outer reading of Temporary Article 4 that adds a route grants on both: F15 is named).
  The same holds for the wrapper on the date of the claim (a claim on 2008-10-15 of an Article 4(1)(c) insured first insured in 1990 with a loss of 55% found after starting work, 17 years and 4,320 days: the answer applied does not grant on every reading, and a commencement after the claim date is named) and for the wrapper on the day 2008-04-30 (F11), which is named where the answer applied does not grant on every reading and item (b) grants.
  The wrappers of the commencement, of the age of 55 (F7) and of how the age is counted (F9) compare whether the first reading of each answer grants and do not look inside it: an answer that names a reading counts as its reading applied does, and an answer of F1, F2 or F8 counts as a grant, so that they can hide a reading, and the commencement is not named where the answer applied grants and the answer on the other reading is such an answer (F10, the limits, open question 23).
  The wrappers of Temporary Articles 4 and 9 and of the first 100 days do look inside an answer that names a reading, so that the fork is named there if the verdicts of the two answers differ on any reading they name: they compare whether each answer grants on some reading that it names and on every one; but they count a single answer of F1, F2 or F8 as a grant on every reading, so that they can hide a reading of those forks (the limits, open question 23).
  Counting the answers of F1 and F2 in the wrappers of Temporary Articles 4 and 9 and of the first 100 days changes no assertion, and counting those of F8 as well changes six old assertions (three of `tr-5510-tests-review.l4` and three of `tr-5510-tests-temporary-articles.l4`) and the row of F16 that records the limit; in the wrapper of the commencement it names the commencement for people who have the pension on every reading.
  The wrappers keep the plain comparison as a limit chosen by us (assumed, not ruled; decided by Claude 2026-12-23, pending Meng's review).
  The wrappers of F7 and F9 compare the verdict of the first reading of each answer and do not look inside it, so that they can hide a reading: a woman born on 29 February 1980 who claims on 2041-02-28, first insured on 2009-06-01 with 4,650 days, is refused on the 30-day count of her age, and the answer is the plain refusal, though on the calendar count the answer names F12 with a grant on one reading of it.
  The wrappers are left so, because counting those answers there changes the contributor's boundary case of the age counted by the calendar and the credit reading of the 55 together (open question 10) from the plain refusal that the comment says it gets to an answer that names a reading: a known limit, assumed, not ruled (open question 23).
  A route of the temporary articles that grants whatever the reading of F1 or F2 is tried before an answer that names F1 or F2 is kept (2026-12-23: a woman of 61 first insured in 2008 with a loss of 55%, 16 years and 4,700 days has the grant of item (d) on every reading, and the answer is that grant and not "not yet eligible on the other reading").
- **R6 — a person first insured from 2008-05-01 on is answered on the transitional rules where the facts reported could bring one of them in.**
  The contributor's comment on pull request #181 says that Temporary Article 7, ninth paragraph, extends only paragraphs 2 and 3 of Article 28, and not the whole article, so that a person first insured under an earlier law between May and September 2008 who is sent through the whole of Article 28 loses the qualification of F8 and gets wrong outcomes where transitional rules govern.
  It gives four cases, each with the rule it says governs (Temporary Article 6(7)(d) as amended by Law No. 7538, Temporary Articles 10(1), 9(5)(a) and 4); all four were read on the official page on 2026-12-23 (section "Routes of the temporary articles"), and each has a route (T1, T5, T7, T6).
  From 2008-05-01 to 2008-09-30, whatever the caller says about this Law, the answer is made in this order:
  the procedural bars and invalid input give their ordinary answers;
  a person who meets paragraph 2 or paragraph 3 has that grant, plain, whatever else the person reports (a miner, a disability, a loss of work capacity, a finding of premature ageing), because Temporary Article 7, ninth paragraph, extends those two paragraphs to this group and the comment says that they keep their new answers;
  only a person who meets neither is looked at for the other routes: a grant under paragraph 4, 5 or 7 names the reading (F8), paragraph 6 is "not decided", except that a person certified prematurely aged and 55 has the grant of paragraph 7, as for a person first insured before 2008-05-01, and a refusal of a person who reports a disability from before first working, a work-capacity loss of 40% or more or underground work is "not decided";
  every other answer stays as the assessment gives it (the notice of Temporary Article 6 that this entry named was replaced by the schedule on 2026-12-23: T3).
  "Meets paragraph 2 or 3" is what the assessment gives for the same person with the disability, the loss, the underground years and the finding of premature ageing set aside, so that no other route is looked at first.
  Decided by Claude 2026-12-23, pending Meng's review: the order puts paragraph 2 or 3 before paragraphs 4, 5, 6 and 7, so that a woman of 58 with 7,200 days who also reports a loss of 55% is eligible under paragraph 2 and not "not decided" or the grant of paragraph 5 that names the reading.
  From 2008-10-01 (the reading applied of the commencement of Article 28: F10) the ordinary answer stands, except that for an Article 4(1)(a) insured who reports a disability from before first working or a work-capacity loss of 40% or more a refusal is "not decided": the comment on pull request #181 says that the graduated Temporary Article 6(7) schedule applies to later Article 4(1)(a) entrants and that "not decided" on refusal is the safest course until its tables are encoded; the items of that schedule, (c) to (e), are named in the contributor's comment on pull request #128.
  The answer is its own constructor, `not decided: the person reports a disability from before first working, a work-capacity loss of 40% or more or underground work, a transitional rule of Temporary Article 4, 6, 9 or 10 may set other conditions for such a person, and not every one of those rules is encoded`, and not the "not decided" of R3: that one says that paragraphs 2, 3 and 6 are read as written for people first insured under this Law, which would contradict the ordinary answers on paragraphs 2 and 3 that a person first insured from May to September 2008 gets.
  Our readings (assumed, not ruled): "on refusal" is a refusal of a person who reports one of those facts, and not every refusal; "underground work is reported" is more than 0 years of it; the graduated schedule is for the Article 4(1)(a) insured only, as the comment says, so a later Article 4(1)(b) or (c) insured keeps the refusal; and for a first insured date from 2008-05-01 the date decides whether the caller says TRUE or FALSE, as for paragraphs 2 and 3 (R4).
  The contributor's case 4 (an Article 4(1)(c) insured first insured on 2008-07-01 with a loss of 55%, 17 years and 4,320 days) is answered "not decided" when Temporary Article 4, seventh paragraph, replaces paragraph 5 and its days are not met, because she was first insured before 2008-10-01 and the refusal of a person first insured from 2008-05-01 to 2008-09-30 who reports a loss of 40% or more is "not decided".
  The same facts for an Article 4(1)(c) insured first insured on 2008-11-15 (a loss of 55%, 17 years and 4,320 days) are after the commencement: Temporary Article 4, seventh paragraph, does not reach her, and the answer is the plain grant of Article 28(5) (a loss of 50% to 59%, 16 years and 4,320 days, no age limit).
  The "not decided" for later entrants who report such a fact is for the Article 4(1)(a) insured only (measured 2026-12-23 on both builds).
  The schedules are encoded since 2026-12-23 (T1 to T3) and, on reading A of F12, reach the ordinary figures for first insured dates of 2011 (item (c)), 2014 (item (e)), 2015 (item (d)) and 2016 (item (b)); the refusal of a later Article 4(1)(a) insured who reports such a fact is nevertheless still "not decided", whatever the first insured date: kept as it was, not loosened (assumed, not ruled; decided by Claude 2026-12-23, pending Meng's review).
  The figures of the schedules are now the Law's (section "The year-by-year schedules as encoded"): the ordinary figures are reached by first insured dates of 2011 (3,960 days), 2015 (4,320) and 2014 (4,680).
  The other option for later entrants is "not decided" for every refusal; it would make a plain refusal of a later Article 4(1)(a) insured who reports none of the three facts, for example a woman of 59 first insured in 2010 with 7,000 days, "not decided", and nothing in the comment is about her.
  Done since 2026-12-23: the routes of the temporary articles (T1 to T7); where a provision is read and not encoded the answer is still "not decided" (open question 9).
  Decided by Claude 2026-12-23, pending Meng's review.

## Changes made on review (2026-12-22)

The changes are commits on top of the contributor's commit (`d82f257cf`); `git log` on this folder lists them, and each commit message says what it changes.
Each entry gives the subject of its commit.
"Old" is the answer before the commit and "new" the answer after it, of the seat question, unless it says otherwise; entries after 6 correct or extend earlier ones.

1. *The age is counted from the date of birth on the claim date.*
   Commit subject: `tr/social-security-5510-2006: ask for the date of birth and the claim date, so that months of age are not lost (Article 28(2), 28(8))`.
   Old: the seat asked `age years` "in completed years"; a woman of 53 years and 10 months with 6,000 care-period days (credit 1,500 days = 4 years 2 months, so a limit of 53 years 10 months) could only type 53 and was told "not yet eligible".
   New: the seat asks `date of birth` instead (same position) and measures the age on `pension claim date`; she is eligible on her 53y10m day and not the day before; a claim date before the date of birth is invalid input.
   The rules module is unchanged except for a new age function.
   Contributor's tests: the four seat calls got dates of birth that give exactly the ages 54, 54, 58 and 48 they had; no expected value changed.

2. *A person who was not first insured under this Law gets a different answer (Article 28(2)).*
   Commit subject: `tr/social-security-5510-2006: answer "not covered" for a person who was not first insured under this Law (Article 28(2))`.
   Old: Article 28(2)-(3) was applied to everyone: a man of 60 with 7,000 days was "not yet eligible" (60, 7,200, 63) and a woman of 61 with 5,400 days "eligible under Article 28(3)".
   New: a new input `first insured under this Law` (after `first insured date`); FALSE gives the new answer `not covered: ...` for every Article 28 answer (as committed; entry 13 narrows it to `not decided: ...` for paragraphs 2, 3 and 6 and keeps the grants of paragraphs 4, 5 and 7: R3, F8).
   Contributor's tests: the four seat calls got the new argument (TRUE in three, FALSE in the EYT call); no expected value changed.

3. *Article 28(7): the answer names the two readings of "the other conditions" (Fork F1).*
   Commit subject: `tr/social-security-5510-2006: name the two readings of "the other conditions" in the answer of Article 28(7)`.
   Old: a certified person of 55 with 5,400 days up to 7,199 (8,999 for the self-employed and civil servants) got "eligible under Article 28(7) premature aging pathway (age 55, 5400 days)".
   New: the same verdict inside the constructor that names both readings (F1).
   Contributor's test (`tr-5510-tests.l4`, a man of 55 with 5,400 days): the expected value is now the new constructor with the same verdict, and its comment "NOT 7,200/9,000" is replaced, because the comment gave one reading as the only one.

4. *Edge tests of every route.*
   Commit subject: `tr/social-security-5510-2006: test the edges of each route of Article 28(2) to (6), (8) and (9)-(10), and of the age bands of Article 28(2)(b)`.
   Tests only; all passed on the contributor's rules.
   The edges of the women's bands and most of the men's bands are tested here; the three that no test reached (the men's 2045-12-31, 2046-01-01 and 2048-01-01) were added in entry 15.

5. *Two descriptions say that the input rests on a reading (Forks F2 and F4).*
   Commit subject: `tr/social-security-5510-2006: say in two descriptions that the input rests on a reading (Article 28(3) date, Article 28(8) days)`.
   Descriptions only; no answer changed.

6. *The notes.*
   Commit subject: `tr/social-security-5510-2006: notes for the review: coverage table, fork register, answer table, decisions, checks, open questions`.
   This file and `encoding.json` (scope, versions encoded, counts, checks).

7. *Five remarks about where something came from are taken out.*
   Commit subject: `tr/social-security-5510-2006: take five remarks about where something came from out of the notes and the tests`.
   Comments and notes only.

8. *Article 28(4) also needs that the person cannot draw the invalidity pension (lines 29-30).*
   Commit subject: `tr/social-security-5510-2006: say that Article 28(4) also needs that the person cannot draw the invalidity pension`.
   Old: the input `pre-entry severe disability` asked only whether the person was disabled before first working to the degree of Article 25(2).
   New: its description, a comment at the field, a comment at the rule and the coverage row say that the caller answers TRUE only if the person also cannot draw the invalidity pension; no call and no answer changes, because Article 25 is not deposited and the input stays one yes or no.

9. *Every coverage row marked `encoded` has its `@ref`, or is marked `inert`.*
   Commit subject: `tr/social-security-5510-2006: give each coverage row marked encoded its @ref, or mark it inert`.
   Article 28(1)(a) and line 3 of the Law No. 7438 file are now `inert`; the date constant `Law 7438 EYT effective date` has an `@ref` that quotes lines 1 and 6 of that file.

10. *A first insured date before the Law was accepted is refused for a person said to be first insured under it (R4).*
   Commit subject: `tr/social-security-5510-2006: refuse a first insured date before the Law was accepted when the person is said to be first insured under it`.
   Old: TRUE with a first insured date of 1995-01-01 was answered "not yet eligible" like any other; the tests written by Commons used 2005-01-01.
   New: TRUE with a date before 2006-05-31 (line 2 of the deposit: "Kabul Tarihi") is a new invalid-input answer; the tests use 2016-01-01.

11. *The two readings of the Article 28(3) age band are in the answer (Fork F2), and F1 is rechecked against it.*
   Commit subject: `tr/social-security-5510-2006: name the two readings of the Article 28(3) age band in the answer (F2), and recheck F1 against it`.
   Old: a woman of 61 with 5,400 days completed 2035-12-31 and 7,200 completed 2040-06-01 was "eligible under Article 28(3)" at 61, with nothing in the answer about the other reading (limit 64); a man certified prematurely aged, 63, with 5,400 days completed 2034-12-31 and 7,200 completed 2046-01-01 was given the plain Article 28(7) answer, on the ground that both readings of F1 agree, which holds only on the default reading of F2.
   New: the first is the constructor that names both limits (61 and 64); the second names F1 with an other reading that says it is the two other readings together, because on the other reading of either fork alone he is still eligible.
   Contributor's test (`tr-5510-tests.l4`, the first test of the second section): the expected value is now the new constructor with the same verdict, and its comment says so.

12. *Decision R3 says which invalid-input checks still come first.*
   Commit subject: `tr/social-security-5510-2006: correct decision R3 on which invalid-input checks still come first`.
   Notes only; it was true only of the seat's own checks.

13. *"Not decided" and not "not covered"; the grants of Article 28(4), (5) and (7) are kept with the reading named (Fork F8).*
   Commit subject: `tr/social-security-5510-2006: say "not decided" and not "not covered", and keep the grants of Article 28(4), (5) and (7) with the reading named (F8)`.
   Old: for a person not first insured under this Law, every Article 28 answer, including the grants of paragraphs 4, 5 and 7, the procedural bars and a loss of 150%, was `not covered: ... is governed by a provision that is not encoded here`.
   New: `not decided: ...` where the answer rests on paragraph 2, 3 or 6; the grants of paragraphs 4, 5 and 7 inside a constructor that names the paragraph and the reading (F8); the bars and invalid input as for everyone.
   The commit added 23 assertion lines to `tr-5510-tests-review.l4` and removed 5: 18 are new, and of the 5 that were replaced, 4 have a new expected answer and 1 only the new helper.

14. *Which forks are named where.*
   Commit subject: `tr/social-security-5510-2006: say which forks are named where, and name F1, F3, F5, F6 and F7 in the descriptions of their inputs`.
   Descriptions and the head of the fork register.

15. *The three edges of the men's age bands that no test reached.*
   Commit subject: `tr/social-security-5510-2006: test the three edges of the men's age bands that no test reached`.
   Tests only; all passed.

16. *The list of changes, the counts and open question 8.*
   Commit subject: `tr/social-security-5510-2006: notes: the changes made since the notes commit, the counts, the checks and open question 8`.
   Open question 8: a work-capacity loss that is not a whole percentage.

17. *The "not decided" answer says that Article 28(2) is written for people first insured under this Law.*
   Commit subject: `tr/social-security-5510-2006: the "not decided" answer says that Article 28(2) is written for people first insured under this Law and that the deposit does not say what governs the others`.
   Old: `not decided: the deposit does not say whether Article 28(2), (3) and (6) reach a person first insured before this Law`; the deposit does say it of paragraph 2 (lines 9-10).
   New: `not decided: Article 28(2), (3) and (6) are read as written for people first insured under this Law, and the deposit does not say what governs a person first insured before it`; the same answers in the same cases (7 assertions renamed).

18. *Article 28(7) for a person first insured before this Law, at or above the age of Article 28(3): the F1 text, not "on every reading" (Fork F1).*
   Commit subject: `tr/social-security-5510-2006: do not tell a person first insured before this Law, at or above the age of Article 28(3), with 5,400 days, that Article 28(7) holds on every reading (Fork F1)`.
   Old: a man of 65, certified prematurely aged, with 5,400 days, not first insured under this Law, was told that Article 28(7) holds with "the other conditions, which this person has on every reading of them".
   New: the F1 text, "... with the other conditions read as 5400 days (NOTES.md fork F1: on the other reading the days of Article 28(2)(a) are needed)", whenever the person has fewer days than Article 28(2)(a) needs; with those days (7,200 or 9,000) the answer is as before.
   7 assertions added; 3 of them failed before the change.

19. *Article 28(7) gives its other conditions only by reference (Fork F8).*
   Commit subject: `tr/social-security-5510-2006: say that Article 28(7) gives its other conditions only by reference, and not that every paragraph "states its own conditions" (Fork F8)`.
   Old: the reading applied said that Articles 28(4), (5) and (7) are read as reaching every insured person "because each states its own conditions".
   New: because none of them says that it is for people first insured under this Law; paragraphs 4 and 5 state their own conditions and paragraph 7 gives its other conditions only by the words "yaş dışındaki diğer şartları"; the other reading adds that those are the conditions of paragraph 2 or 3 on either reading of F1.
   Two assertions pin the new wording.

20. *The notes say when the two readings of the Article 28(3) age band differ (Fork F2).*
   Commit subject: `tr/social-security-5510-2006: the notes say when the two readings of the Article 28(3) age band differ: whenever the two dates fall in bands with different limits, not only before 2036 (Fork F2)`.
   Old: "for a person whose 5,400 days were completed before 2036".
   New: whenever the two dates fall in bands of Article 28(2)(b) with different limits; example, 5,400 days in 2037 and 7,200 days in 2041 give a woman the limits 62 and 64.
   Two assertions added; they passed before the change, because the answers were right.

21. *The comment above the two readings of Article 28(7) says how far F1 is named.*
   Commit subject: `tr/social-security-5510-2006: the comment above the two readings of Article 28(7) says that the answer names F1 up to the higher limit of Article 28(3), not only below the age of Article 28(3)`.
   Comment only.

22. *Two limits are listed.*
   Commit subject: `tr/social-security-5510-2006: NOTES lists as limits that F2's other reading takes the two dates in order and that the F1 answer between the two age limits does not give the limits of F2`.
   Notes only: the section "Limits".

23. *Comments say what each point is, not which step added it.*
   Commit subject: `tr/social-security-5510-2006: comments in the .l4 files say what each point is and no longer which step added it or what a test used to expect`.
   Comments only; with every `--` comment removed the five `.l4` files are identical before and after.

24. *This list, the counts and the checks.*
   Commit subject: `tr/social-security-5510-2006: the list of changes in NOTES has one entry for each commit, and the counts and checks are those of the final tree`.
   Notes and `encoding.json` only (counts: 162 assertions, 21 and 141).

25. *NOTES says what the official page shows.*
   Commit subject: `tr/social-security-5510-2006: NOTES says what the official page of Law 5510 shows, as a checker read it on 2026-12-22, for Article 28, Temporary Article 95, the schedule of Temporary Article 6 and five other temporary articles`.
   Notes only: the new section "What the official page shows"; no answer changed.
   The page is cited by its address and the date it was read and is not part of the deposit.

26. *The Temporary Article 6 notice says what the official page prints for item (b) of its seventh paragraph.*
   Commit subject: `tr/social-security-5510-2006: the Temporary Article 6 notice says what the official page prints for item (b) of its seventh paragraph, and that the end date 2015-12-31 and the figure 5,300 are arithmetic`.
   Old: the notice read `out of scope: Law No. 5510 Temporary Article 6 graduated 4,600-5,300 day transitional schedule may grant eligibility for 2008-2015 entrants`: a "graduated 4,600-5,300 day" schedule for "2008-2015 entrants", figures and dates that the official page does not print.
   New: the notice names Temporary Article 6, seventh paragraph, item (b); says that it applies the 5,400-day period of Article 28(3) as 4,600 days to those first counted as insured from 30 April 2008 to 31 December 2008 and, to those first counted as insured from 1 January 2009, as 4,600 days plus 100 days added at the start of each calendar year, not above 5,400; and says that the end date 2015-12-31 and the figure of 5,300 days are arithmetic, not printed on the official page.
   The same inputs get the notice as before (the cohort, the first day 2008-05-01 and the range of 4,600 to 5,399 days were not changed; open question 4); only its words changed, and a person first insured on 30 April 2008 is answered as before.
   Two assertions quote the notice and were changed with it: one of the contributor's (the 2008-05-01 entrant at 61 with 4,600 days) and one of the tests added on review.
   The comment above the cohort's dates in the rules module says the same.

27. *The open question about provisions that are not in the deposit says what was read, what was not and what stays held.*
   Commit subject: `tr/social-security-5510-2006: the open questions say which provisions of Law 5510 the checker read on the official page, which it did not read, and which stay held`.
   Old: question 1 said that a point about the conditions of some insured persons under a transitional provision was not deposited, was not quoted, listed or encoded, and was held until its text was deposited.
   New: question 1 names the provisions the checker read on the page (Temporary Article 6, seventh paragraph, item (b), and Temporary Articles 7, 10, 2, 4 and 103), says that the other temporary articles and the supplementary articles were not read in full, and says which two provisions stay held.
   Question 4 says that only item (b) of the seventh paragraph of Temporary Article 6 is quoted.
   Notes only: no answer changed.

28. *The edges of the Temporary Article 6 cohort are pinned.*
   Commit subject: `tr/social-security-5510-2006: tests pin the edges of the cohort of the Temporary Article 6 notice, one day and one premium day either side of each end, and the Article 4(1)(b) case (tests only: no answer changed)`.
   Eleven assertions and one helper in `tr-5510-tests-review.l4`: first insured 2008-04-29, 2008-04-30, 2008-05-01, 2015-12-31 and 2016-01-01 with 5,000 days; first insured 2010-01-01 with 4,599, 4,600, 5,399 and 5,400 days; and an Article 4(1)(b) insured with the same facts.
   They record how the encoding answers, not what the law says; in particular a person first insured on 2008-04-30 gets no notice (open question 4).
   Moving the first day, the last day or the lower day count of the cohort by one makes at least one of them fail (checked 2026-12-22 on copies of the rules module).
   The tree after this commit had 173 assertions: 21 and 152.

29. *The notes say what the seat answers for a person first insured under an earlier law after 30/4/2008.*
   Commit subject: `tr/social-security-5510-2006: NOTES says that a person first insured under an earlier law after 30/4/2008, whom Temporary Article 7 puts under paragraphs 2 and 3 of Article 28, is answered "not decided" on them unless the caller says TRUE`.
   Old: the sentence on Temporary Article 7 in the section "What the official page shows" said that the seat does not say what to answer for such a person.
   New: it says what the seat does say (answer FALSE for anyone first insured under an earlier regime, so "not decided" on paragraphs 2, 3 and 6), and open question 2 says that Temporary Article 7 puts such a person under paragraphs 2 and 3.
   Notes only: no answer changed.

30. *The notice and the notes say "between 30 April 2008 and 31 December 2008", as item (b)(1) does, and say what the texts say about 30 April.*
   Commit subject: `tr/social-security-5510-2006: the Temporary Article 6 notice says between 30 April 2008 and 31 December 2008 as item (b)(1) does, and NOTES says what that item and Temporary Article 7 say about 30 April itself`.
   Old: the notice, section (b) and open question 4 said "from 30 April 2008 to 31 December 2008", and open question 4 said that a person first insured on 30 April 2008 is within item (b)(1) on the page's words and that the cohort starts one day late.
   New: "between 30 April 2008 and 31 December 2008" (item (b)(1) does not say whether the two dates are included); Temporary Article 7's "after 30/4/2008" excludes 30 April; the encoding's first day, 2008-05-01, is the first day after 30 April, and item (b)(1) may reach 30 April itself, which is an open question (question 4).
   The same inputs get the notice as before, and a person first insured on 30 April 2008 is answered as before: the ordinary answer.
   Two assertions quote the notice (as in entry 26) and one more through a helper; they changed with it and were run first against the old words, which they refused to load.

31. *What the encoding answers for a person who may be under Temporary Article 7, 10 or 4 is pinned and written down.*
   Commit subject: `tr/social-security-5510-2006: tests pin what the encoding answers for people who may be under Temporary Articles 7, 10 and 4, and NOTES lists those articles as provisions that may apply and are not encoded (tests and notes only: no answer changed)`.
   Thirteen assertions and one helper in `tr-5510-tests-review.l4`; NOTES part (d) of "What the official page shows" has the table, and open question 1 names the three articles.
   They record how the encoding answers: "not decided" where only the temporary article's own condition could give a grant, and the grant of paragraph 4 or 5 with the reading named where the facts also meet that paragraph.
   The tree after this commit had 186 assertions: 21 and 165.

### Changes made on 2026-12-23, after the contributor's comment on pull request #128

32. *The age is counted by subtracting the date of birth from the claim date field by field, with a month of 30 days (R2, fork F9).*
   Commit subject: `tr/social-security-5510-2006: count the age by subtracting the date of birth field by field with a month of 30 days, as the contributor says SGK Circular 2018/38 does, and name the other reading where the verdict differs (fork F9)`.
   Old: the age was the completed calendar months times 30 plus the real days after the last completed month; born 1951-06-25 with a claim date of 2009-03-19 it was 20,782 days of 360 (22 days after the last month, February 2009 having 28), and a woman born 1977-06-25 who claims on 2035-03-19 with 7,200 days, 384 of them care days, was "not yet eligible" (limits 58, 7,200 and 61).
   New: 20,784 days of 360 (57 years, 8 months, 24 days) for the first, and for the woman the constructor `the answer depends on a reading that the text does not settle`: the reading applied (the subtraction), what it rests on, its answer (eligible under Article 28(2), 58 and 7,200), the other reading (the real days) and its answer (not yet eligible).
   The constructor is used only where the two readings differ in whether the pension is granted (R5); a person on a birthday, or a person for whom the two ages fall on the same side of every limit, is answered as before.
   Contributor's tests: none edited.
   One test of the encoding's own, which asserted 30 days for 31 January to 28 February on the function that is now the subtraction, now names the function of the other reading, which gives the same value.
   Tests: sixteen assertions in `tr-5510-tests-review.l4`; seven of them failed on the code before the change (the age function on the 1951 example, on 31 January to 28 February and on 31 January to 1 March; the woman's claim dates of 19 and 20 March 2035; one claim date in a month borrowed from a month of 31 days; and the 29 February birth), and the others are guards.
   The age function agreed with a reference model on 120 random pairs of dates on main 1.7.119 and the unstable prerelease, and a model of it reached each of the ages 50, 55, 58, 60, 61 and 65 on the birthday and not before, for 144,000 pairs of a date of birth and a claim date within three days of that birthday (a person born on 29 February: 1 March in a year without one).
   The inputs of the exported function are unchanged.

33. *The 55 of Article 28(7) is the attained age, and the answer names the reading where the credit would lower it (fork F7).*
   Commit subject: `tr/social-security-5510-2006: require the 55 of Article 28(7) on the attained age, and name the other reading, on which the credit of Article 28(8) lowers it, where the verdict differs (fork F7)`.
   Old: a woman of 54 with 5,400 days, 1,440 of them care days (a credit of 360 days), certified prematurely aged, was "eligible under Article 28(7)" in the F1 constructor, because the credit was added to the age before the comparison with 55.
   New: the constructor `the answer depends on a reading that the text does not settle`, with the reading applied (the 55 on the attained age: not yet eligible under Article 28, limits 58, 7,200 and 61), what it rests on (Article 8(1) of the Regulation, as the contributor says), the other reading and its answer (the F1 constructor).
   A woman who has completed 55, a man, a woman without the credit and a person without the finding are answered as before; the credit still lowers the other limits, including the 50 of paragraph 6.
   Tests: six assertions in `tr-5510-tests-review.l4`; two failed on the code before the change (the woman of 54 and the woman one day short of 55), and four are guards.
   The inputs of the exported function are unchanged.

34. *Paragraphs 2 and 3 of Article 28 reach every person first insured from 2008-05-01, whatever the caller says about this Law (R3, R4).*
   Commit subject: `tr/social-security-5510-2006: apply paragraphs 2 and 3 of Article 28 to a person first insured from 2008-05-01 on, as Temporary Article 7, ninth paragraph, says, whatever the caller answers to "first insured under this Law"`.
   Old: the seat gave "not decided" on paragraphs 2, 3 and 6 (and a grant of paragraph 4, 5 or 7 with the reading named) to a person for whom the caller said FALSE, whatever the first insured date; a woman first insured under an earlier law on 2008-05-01, aged 59 with 7,200 days, was "not decided" with FALSE and eligible with TRUE.
   New: for a first insured date from 2008-05-01 the answer is the ordinary one with TRUE and with FALSE (the woman: eligible under Article 28(2), limits 58 and 7,200; with 5,000 days the notice of Temporary Article 6); for an earlier date the answer is as before.
   Callers: the seat has the same inputs in the same order; a caller who passed FALSE for a person first insured on or after 2008-05-01 now gets the ordinary answer where it got "not decided", and the grants of paragraphs 4, 5 and 7 without the reading named; a caller who passed TRUE gets the answers it got.
   The input stays because a date before 2008-05-01 still needed the caller's word (R4); the contributor's comment suggests dropping it.
   Entry 37 changes that: a date before 2008-05-01 no longer needs the caller's word.
   Contributor's tests: none edited (their calls say TRUE with a first insured date of 2016-01-01, and one FALSE call is of the EYT answer).
   Our own tests: nineteen rows of the first-insurance tests and one seat call that said FALSE with a first insured date of 2016-01-01 now say 2007-01-01, so that they still ask about a person not first insured under this Law and have the same expected answers; the row for FALSE with a first insured date of 2010-01-01 and the three rows for 2008-07-01 now expect the ordinary answers.
   Tests: eleven new assertions in `tr-5510-tests-review.l4` (ten in the new section on Temporary Article 7, ninth paragraph, one beside the notice rows) and three changed rows of the section on Temporary Articles 7, 10 and 4; ten of those fourteen failed on the code before the change on main 1.7.119 and the unstable prerelease (FALSE with first insured dates of 2008-05-01, 2008-09-30, 2008-10-01 and, in three rows, 2008-07-01; the man refused and the woman granted on the limits; the notice for 2008-05-01 and for 2010-01-01), and the other four are guards (the TRUE row, 2008-04-29, 2008-04-30 and the notice for 2008-04-30).
   The article is not in the deposit: the rule has an `@ref` to it and no `src:` locator, as the notice of Temporary Article 6 does.
   Article 108 (the commencement), items (c) to (e) of Temporary Article 6 and Temporary Article 9, which the contributor's comment names, were not read; Temporary Articles 4 and 10 and item (b) of Temporary Article 6 were read on the official page (part (c)), and nothing was added to `../../registers/`.

35. *The notes record the other statements of the contributor's comment as theirs, and say why each was not taken up.*
   Commit subject: `tr/social-security-5510-2006: NOTES records the other statements of the contributor's comment on pull request #128 as theirs (30 April 2008, the circular's table, F4 to F6, Temporary Articles 4 and 6, mining, Law No. 7524) and says why each was not taken up`.
   Old: question 4 left the first day to the contributor and said that the end date and 5,300 were arithmetic and not printed; question 5a gave one reason for all the points; the notes did not carry the statements on F4 to F6, the paragraph number of Temporary Article 4, items (c) to (e) of Temporary Article 6, mining or Law No. 7524.
   New: each statement is recorded as the contributor's, with the sentence that the circular or law has not been read here; question 4 marks the first day as answered by them and says that the figures are arithmetic from the Law's page and, on their statement, printed in the circular; question 5a gives a reason for each point, the three F8 examples with their measured answers, and two choices of ours (R2, R4) put to the contributor as questions.
   No rule, test, answer, seat or assertion count changed.

36. *A person first insured from May 2008 on is answered on the transitional rules where the facts reported could bring one of them in (R6).*
   Commit subject: `tr/social-security-5510-2006: for a person first insured from May 2008 on, name the reading under paragraphs 4, 5 and 7, and answer "not decided" for paragraph 6 and for a refusal where a disability, a loss of 40% or more or underground work is reported (R6)`.
   Old: a person first insured under an earlier law from 2008-05-01 to 2008-09-30 was answered on the whole of Article 28, with TRUE and with FALSE: an Article 4(1)(a) insured first insured on 2008-07-01 with a loss of 55%, 17 years and 3,700 days, or a disability from before first working, 17 years and 3,600 days, or 20 years of underground work and 5,400 days at 49, was "not yet eligible under Article 28" (limits 58, 7,200 and 61), and an Article 4(1)(c) insured with a loss of 55%, 17 years and 4,320 days had the plain grant of paragraph 5(a); a person first insured from 2008-10-01 with the same facts was refused too, except the Article 4(1)(c) insured with a loss of 55%, 17 years and 4,320 days, who has the plain grant of paragraph 5(a) from that date.
   The "Before" column of the contributor's table ("not decided" for the first three and the grant that names the reading for the fourth) is what the encoding on main gave (run 2026-12-23 on main 1.7.119 with the files of main).
   New: for a first insured date from 2008-05-01 to 2008-09-30, whatever the caller says: the answers of paragraphs 2 and 3, the notice, the bars and invalid input as before; a grant under paragraph 4, 5 or 7 names the reading (F8); paragraph 6 is "not decided" unless the person is certified prematurely aged and 55; a refusal of a person who reports a disability, a loss of 40% or more or underground work is the new answer `not decided: the person reports a disability ...`.
   From 2008-10-01 that answer replaces the refusal of an Article 4(1)(a) insured who reports a disability or a loss of 40% or more; every other answer is as before.
   A new constructor and a new constant, `Article 28 first day` (2008-10-01, the contributor's date); the inputs of the exported function are unchanged.
   Contributor's tests: none edited; our own tests: none changed.
   Tests: 52 new assertions in `tr-5510-tests-review.l4` (the four cases of the contributor's table first, with TRUE and FALSE; the figures of paragraphs 4, 5(a), 5(b), 6 and 7 one day or one year either side; 2008-04-30, 2008-05-01, 2008-09-30 and 2008-10-01; Article 4(1)(b) and (c); later entrants; and guards for everything that stays); 33 of them failed on the code before the change on main 1.7.119 and the unstable prerelease, and the other 19 are guards.
   Five mutations of the rules module each fail at least one of them: the first day of October moved by a day, "more than 0 years" of underground work changed to 20, 40% to 41%, the first day of May moved by a day, and the Article 4(1)(a) condition of the later entrants dropped (checked 2026-12-23 on copies).
   The tree after this commit had 270 assertions: 21 and 249.

37. *The first insured date decides before 2008-05-01 as well: TRUE for "first insured under this Law" no longer overrides the transitional rules (R4).*
   Commit subject: `tr/social-security-5510-2006: the first insured date decides before 2008-05-01 as well, so that TRUE for "first insured under this Law" no longer overrides the transitional rules (R4)`.
   Old: with TRUE and a first insured date from 2006-05-31 to 2008-04-30 the person was answered on paragraphs 2, 3 and 6 as written and on paragraphs 4, 5 and 7 without the reading named; with FALSE the same person was "not decided" on paragraphs 2, 3 and 6 and had the reading named.
   The contributor's example, a woman born 1976-01-01 (59 on the claim date 2035-06-01), first insured 2007-01-01, 7,000 days, was "not yet eligible under Article 28" (limits 58, 7,200 and 61) with TRUE and "not decided" with FALSE (run 2026-12-23 on main 1.7.119 and the unstable prerelease before the change).
   New: before 2008-05-01 the answer is the same with TRUE and with FALSE: "not decided" for her with both, and the reading named for a grant under paragraph 4, 5 or 7.
   TRUE with a first insured date before 2006-05-31 is still invalid input.
   The comment says that Temporary Article 9(1) grants her the pension at 58 with 7,000 days; that article is not encoded and has not been read here, so neither answer is the grant.
   Callers: the inputs are the same; a caller who passed TRUE for a person first insured from 2006-05-31 to 2008-04-30 now gets "not decided" where it got a grant, a refusal or the notice on paragraphs 2, 3 and 6, and the reading named on paragraphs 4, 5 and 7.
   Contributor's tests: none edited (their calls say TRUE with a first insured date of 2016-01-01).
   Our own tests: one row of the first-insurance tests (TRUE, first insured 2006-05-31) and the two rows of the Temporary Article 6 edges for TRUE with first insured dates of 2008-04-29 and 2008-04-30 now expect "not decided", where they expected the ordinary answer; the comments that said that TRUE is taken as given before 2008-05-01 say that the date decides.
   Tests: 17 new assertions in `tr-5510-tests-review.l4` (the new section on the first insured date); 14 of the 20 (17 new and 3 changed) failed on the code before the change on main 1.7.119 and the unstable prerelease, namely the three changed rows and 11 of the new ones, and the other 6 are guards (the same facts with FALSE, TRUE and FALSE on 2008-05-01, the procedural bar and the invalid inputs with TRUE).
   Evaluation: the answers of all 287 assertions, run as `#EVAL`, are identical on main 1.7.119 and the unstable prerelease (compared 2026-12-23).
   The tree after this commit had 287 assertions: 21 and 266.

38. *A test for the calendar count of the age and the credit reading of the 55 together (forks F7 and F9; open question 10).*
   Commit subject: `tr/social-security-5510-2006: add the contributor's boundary case for the age counted by the calendar and the credit reading of the 55 of Article 28(7) together, with what the encoding answers (forks F7 and F9)`.
   Old: no test of a person for whom the two forks together matter; the contributor's comment on pull request #181 (point 5) says that for a woman born 1980-07-25 who claims on 2035-04-18 with 5,400 days, 384 care days and a finding of premature ageing the verdict flips when the alternative readings of F7 and F9 are combined, and that the answer is a plain "not yet eligible".
   New: no rule and no answer changes; eight assertions in a new section of `tr-5510-tests-review.l4`: the two ways of counting her age on 2035-04-18 (19,703 and 19,704 days: 54 years, 8 months and 23 days is 656 * 30 + 23, and 24 real days after 2035-03-25 is 656 * 30 + 24), fork F7 on each of them with a credit of 96 days (a quarter of 384; 55 years are 19,800 days, and 19,703 + 96 = 19,799, 19,704 + 96 = 19,800), her answer end to end (plain `not yet eligible under Article 28` with the limits 58, 7,200 and 61, as the comment says), the answer one day later (which does name a reading), and the same woman without the finding.
   The comments say what the contributor suggests: an answer that says that the verdict depends on a reading.
   No answer shape is chosen for it (open question 10).
   Callers: no change.
   Tests: the eight assertions pass on main 1.7.119 and the unstable prerelease and did not fail before this commit, because they describe what the encoding already does; two mutations of the rules, 365 for 360 in the credit of fork F7 and one day fewer after the last completed month in the calendar count, each fail at least one of them (checked 2026-12-23 on copies).
   The tree after this commit had 295 assertions: 21 and 274.

39. *NOTES and test comments only: the contributor's answers to our questions, the cap of 29, the circular's passage on 29 February, and the cleanups of the contributor's list.*
   Commit subject: `tr/social-security-5510-2006: NOTES and comments only: record the contributor's answers on pull request #181 (the cap of 29 kept, the input kept with the date deciding, "not decided" for the transitional groups), the circular passage on 29 February, and correct the sentences that were out of date`.
   Old: R2 and the questions called the cap of 29 and the input `first insured under this Law` choices put to the contributor; no note said what section 3.1 of Circular 2018/38 says on a birth on 29 February; part (d) said that none of Temporary Articles 7, 10 and 4 is encoded; question 1 said that none of the provisions it lists is encoded; question 3 said "F1 to F8"; F8 said that the answer for a person first insured under this Law is the contributor's, unchanged.
   New: R2 and F9 record the contributor's statement on the cap of 29 (kept as an explicit assumption; KAYSIS PDF p. 138, printed p. 125, and p. 250, printed p. 237; not read here) and question 5a marks both choices as answered by the comment; F9 and question 11 record the passage of section 3.1 on a birth on 29 February (KAYSIS PDF p. 20, printed p. 7; not read here) and what the encoding answers for it (the default agrees on the verdict of 28 February, the other reading is still offered, and there is no pension start date); part (d), question 1, question 3 and F8 say what is true now (the ninth paragraph of Temporary Article 7 is encoded, F1 to F9, the exceptions of R6); the examples of question 5a say what each of the contributor's three cases answers with TRUE and with FALSE; the header, R6 and question 9 were made exact; `encoding.json` says what the repository check reported.
   Comments: two lines in `tr-5510-tests-review.l4`, before the tests of the birth on 29 February.
   Code: none; no answer changes; no assertion was added or removed (295, 21 and 274, as after entry 38).
   Not read: the circulars, Article 108, items (c) to (e) of Temporary Article 6 and Temporary Article 9; every statement about them is the contributor's.
   Temporary Articles 4 and 10 and item (b) of Temporary Article 6 were read on the official page (part (c)).

40. *A person first insured from May to September 2008 who meets paragraph 2 or 3 has that grant, whatever else the person reports (R6).*
   Commit subject: `tr/social-security-5510-2006: for a person first insured from May to September 2008, paragraph 2 or 3 comes first: its grant is given plain, whatever else is reported (R6)`.
   Old: entry 36 said that the answers of paragraphs 2 and 3 stay for this group.
   That was not so for a person who met paragraph 2 or 3 and also paragraph 4, 5, 6 or 7: the assessment gives the answer of the first route met (paragraphs 4, 5, 6 and 7 come before 2 and 3), and the function of entry 36 turned that into the grant that names the reading (paragraphs 4, 5 and 7) or into "not decided" (paragraph 6).
   A woman first insured on 2008-07-01, 58 years old with 7,200 days and 20 years of underground work, was "not decided"; with a disability from before first working and 15 years insured, a loss of 55% and 25 years insured, or a finding of premature ageing, she had the grant of paragraph 4, 5(a) or 7 that names the reading; at 61 with 5,400 days and a loss of 45% or a finding of premature ageing she had the grant of paragraph 5(b) or 7 that names the reading; at 61 with 7,200 days and 20 years of underground work she was "not decided".
   Before entry 36 each of them had a plain grant of the first route met (paragraph 4, 5, 6 or 7), and none had the grant of paragraph 2 or 3.
   New: the grant of paragraph 2 or paragraph 3, plain, in each of those cases; a person who meets neither is answered as under entry 36.
   Code: one function for this group that first passes invalid input, then gives what the assessment gives with the facts set aside if that is a grant under paragraph 2 or 3, and otherwise calls the function of entry 36 (renamed); a function that sets the facts aside; a function that tells whether an answer is a grant under paragraph 2 or 3.
   Callers: the inputs are the same; a caller whose person met paragraph 2 or 3 and another route from 2008-05-01 to 2008-09-30 gets the grant of paragraph 2 or 3.
   Contributor's tests: none edited; our own tests: none changed.
   Tests: 35 new assertions in `tr-5510-tests-review.l4`: 34 in the section on this group (a person who meets paragraph 2 or 3 and also a miner, a disability, a loss or a finding of premature ageing, at 58 and at 61, with TRUE and with FALSE, on the first and the last day of the group, for the three branches; the cases one month short of the age; a certified miner of 50, 52 and 54 years and 11 months and one of 55 years; a loss of 60%, 75% and 100% for this group and for the later entrants; four for the procedural bar and invalid input) and one in the section on fork F2 (a person who meets paragraph 3 on one reading of the age band and reports a disability); 17 of them failed on the code before the change on both builds (16 in the section on this group, each a grant of paragraph 2 or 3 for a person who also meets another route, and the one of fork F2), and the other 18 are guards.
   Mutations of the rules module that each fail at least one of them (checked 2026-12-23 on copies): the certified miner's 55 cut to 50, the refusal limited to a loss of 59% or less, paragraph 2, paragraph 3 or paragraph 3 on one reading of the age band not counted as a grant, the set-aside facts keeping the disability, the loss, the underground years or the finding, invalid input not passed first, and the check that paragraph 2 or 3 is met left out.
   The tree after this commit had 330 assertions: 21 and 309.

41. *A test that the premium debt of an Article 4(1)(b) insured is a bar before paragraph 2 for a person first insured from May to September 2008, and three corrected sentences.*
   Commit subject: `tr/social-security-5510-2006: test that the premium debt of an Article 4(1)(b) insured is a bar before paragraph 2 for a person first insured from May to September 2008, and correct three sentences of NOTES (the date of 2008-10-01 is the contributor's, the quoted subject, the setup)`.
   Old: no test had an Article 4(1)(b) insured with a premium debt from this group who meets paragraph 2; the debt was kept in the set-aside copy of the facts that entry 40 uses, and only the claim requirement was tested.
   New: six assertions in the section on this group: a woman of 58 with 9,000 days, 25 years insured and a debt has the bar of Article 28(10) (src:60-63), and not the grant of paragraph 2, also with 20 years of underground work, with a disability from before first working and with a finding of premature ageing; without the debt she has the grant of paragraph 2, and an Article 4(1)(a) insured with a debt has it too (the debt is the self-employed insured's alone).
   Code: none; no answer changes.
   Tests: the six assertions passed on the code before this commit, so there is no failing run; one mutation of the rules module, the set-aside copy of the facts dropping the debt, changes the answer of the first four from the bar to the grant of paragraph 2 and failed none of the earlier tests, and fails four of the six (checked 2026-12-23 on copies).
   Text: the date 2008-10-01 is called the contributor's date in the places that lacked it (three in NOTES.md and the scope in `encoding.json`); entry 40 quotes its commit subject exactly and its title no longer says "again"; the sentences about the setup of the checks are removed and only the two builds that were run are named.
   The tree after this commit had 336 assertions: 21 and 315.

### Changes made on 2026-12-23, after the contributor's comments on pull requests #128 and #181: the routes of the temporary articles

Entries 42 to 51 are commits on top of those above; each gives its subject.
Entries 52 to 61 are the commits of a later comparison of the routes with the Law's words, made on 2026-12-23, and entries 62 to 74 those of a further comparison the same day; each gives the start of its subject, and an earlier entry is corrected or extended where a later one says so.
The articles were read on the official page (section "Routes of the temporary articles"); nothing from the page is deposited.
Every expected value of the new tests comes from the words of the articles, with the arithmetic beside it.
Each new test was run on the code before its commit, and the count of those that failed is given; every assertion was run on main 1.7.119 and on the unstable prerelease of 2026-12-18 with the same result.
Old assertions of the two earlier test files were edited in the commit of the route that changes them, because a commit could not be green otherwise; each is listed with the words that change it.
Decided by Claude 2026-12-23, pending Meng's review, for every entry.

42. *T1: Temporary Article 6, seventh paragraph, items (d) and (e), with Article 28(5).*
   Commit subject: `tr-5510: T1, Temporary Article 6(7)(d) and (e) with Article 28(5): the days of the schedule`.
   Old: an Article 4(1)(a) insured first insured before October 2008 with a loss of 40% to 59% had "not decided" or the grant that names who Article 28 reaches (F8) on the ordinary 4,320 and 4,680 days; the contributor's case 1 (first insured 2008-07-01, loss 55%, 17 years, 3,700 days) was "not decided" (R6).
   New: the grant of Article 28(5) with the days of the schedule (16 years and 3,700 days for 50% to 59%, 18 years and 4,100 for 40% to 49%, plus 100 for each calendar year from 2009 to 4,320 and 4,680), no age; plain, also for a person first insured before 2008-05-01 (the Law's words presuppose that paragraph 5 reaches such a person).
   For a person first insured up to 2008-12-31 who claims before 2025-01-15 the answer is "not decided" with the reason that the figure is one we have not read (F13); the claim date of 2025-01-14 and of 2025-01-15 are tests.
   Old assertions changed: 15, from "not decided" or the grant that names who Article 28 reaches (F8): the contributor's case 1, the rows for 4,320 and 4,680 days of a person first insured in 2007, and the rows around 2008-05-01 to 2008-10-01 with 4,319 days.
   Contributor's tests: none edited.
   Tests: a new file, `tr-5510-tests-temporary-articles.l4` (named in `modules`/`cases` of `encoding.json`), with 76 assertions at this commit; 39 failed on the code before.
   Callers: the seat has the same inputs; the claim date goes into a new record of transitional facts.
   The tree after this commit had 412 assertions: 21, 315 and 76.

43. *T2: Temporary Article 6, seventh paragraph, item (c), with Article 28(4), and the two readings of the commencement (F10).*
   Commit subject: `tr-5510: T2, Temporary Article 6(7)(c) with Article 28(4): the days of the schedule, and the two readings of the commencement`.
   Old: an Article 4(1)(a) insured with the disability of Article 28(4) first insured from 2008-05-01 needed the 3,960 days of paragraph 4.
   New: 3,700 days to 2008-12-31, then 100 more for each calendar year from 2009 to 3,960 (3,800 for 2009, 3,900 for 2010, 3,960 from 2011), with 15 years and no age; for a first insured date from 2008-05-01 to 2008-12-30 the answer is computed on the contributor's date for the commencement and on the other side of the first insured date, and names both where only one grants.
   Old assertions changed: 1 (a person first insured on 2008-07-01 with the disability, 15 years and 3,959 days is now answered with both readings of the commencement); it changes again at entry 46.
   Contributor's tests: none edited.
   Tests: 110 assertions in the new file at this commit; 13 failed on the code before.
   The tree after this commit had 446 assertions: 21, 315 and 110.

44. *T3: Temporary Article 6, seventh paragraph, item (b), with Article 28(3): the schedule replaces the notice.*
   Commit subject: `tr-5510: T3, Temporary Article 6(7)(b) with Article 28(3): the days of the schedule, in place of the notice`.
   Old (measured 2026-12-23 on main 1.7.119, a woman born 1974-01-01, claim date 2035-06-01, an Article 4(1)(a) insured with 25 years): for a first insured date from 2008-05-01 to 2015-12-31 and 4,600 to 5,399 days, the notice that the encoding does not decide the cohort, whatever the year (a person first insured in 2010 with 4,800 days, who has the days of the schedule, got the notice); with 4,599 days "not yet eligible" (limits 58, 7,200 and 61); for a first insured date of 2008-04-29 or 2008-04-30 "not decided" for every day count from 4,599 to 5,400; from 2016-01-01 "not yet eligible" with 4,599 to 5,399 days and the plain grant of paragraph 3 with 5,400.
   New: the grant of Article 28(3) with the days of the schedule (4,600 to 2008-12-31, then 100 more for each calendar year, 5,400 from 2016), at the age limit of Article 28(3) on either reading of fork F2; a person first insured on 2008-04-30 has the answer that names the two readings of that day where they differ (F11); the notice, its constructor, the end date 2015-12-31 and the cohort binding are removed.
   Old assertions changed: 13 rows of `tr-5510-tests-review.l4` and one row of the contributor's test file.
   The 13 are the rows with the notice for a first insured date of 2010-01-01 (four rows: 5,000 days twice, 4,600 days and 5,399 days), 2008-04-29 (one), 2008-04-30 (two), 2008-05-01 (two), 2008-07-01 (three, one of them with 14 years) and 2015-12-31 (one).
   Two of them had their facts changed as well as their answer: the row for 2015-12-31 now has 5,300 days and not 5,000, and the row for 2010-01-01 with 4,600 days now has 4,800, because the days of the schedule for those years are 5,300 and 4,800.
   Contributor's tests: one edited, the row for a woman first insured on 2008-05-01 of 61 with 4,600 days, whose expected answer was the notice: it is now "not yet eligible" with the limits 58, 7,200 and 62 (Article 28(2)(b): 59 for 2036 to 2037, plus 3 is 62; the arithmetic is beside it), and a second row at 64 has the grant of item (b); the comment above it is rewritten.
   Tests: 163 assertions in the new file at this commit; 36 failed on the code before.
   The tree after this commit had 500 assertions: 22, 315 and 163.

45. *T4: Temporary Article 9, first paragraph.*
   Commit subject: `tr-5510: T4, Temporary Article 9, first paragraph: the old-age pension of an Article 4(1)(a) insured first insured from 1999-09-08 to 2008-04-30`.
   Old: such a person who met neither the age of Article 28(2) nor a paragraph with its own conditions was "not decided" or, with TRUE, "not yet eligible": the contributor's example on pull request #181 (a woman born 1976-01-01, 59, first insured 2007-01-01, 7,000 days) was "not decided".
   New: a woman at 58 or a man at 60 with 7,000 days, or with 25 years since first insured and 4,500 days, has the grant of Temporary Article 9, first paragraph; both days of the range of first insured dates are in it and the age is that of the assessment, with the credit of Article 28(8) (assumed, not ruled); the caller's answer to "first insured under this Law" plays no part.
   The second to fourth paragraphs of the article are read and not encoded.
   Old assertions changed: 15, from "not decided" or the grant that names who Article 28 reaches to the grant of the article; six sibling rows (24 years, a first insured date of 1999-09-07) were added in `tr-5510-tests-review.l4` with the old expected answers for a person the paragraph does not reach.
   Contributor's tests: none edited.
   Tests: 189 assertions in the new file at this commit; 13 failed on the code before.
   The tree after this commit had 532 assertions: 22, 321 and 189.

46. *T5: Temporary Article 10, first paragraph.*
   Commit subject: `tr-5510: T5, Temporary Article 10, first paragraph: the old-age pension at any age of an Article 4(1)(a) insured with a disability before first working`.
   Old: "not decided" (a person first insured before the Law who met only the conditions of this article), or the grant of paragraph 4 that names who Article 28 reaches with 3,960 days; the contributor's case 2 was "not decided" (R6).
   New: an Article 4(1)(a) insured first insured before the commencement with the disability, 15 years and 3,600 days has the grant of Temporary Article 10, first paragraph, at any age; the contributor's case 2 has the answer that names the two readings of the commencement (F10); the yardstick of the disability and the question beside or in place of Article 28(4) are in F14.
   Old assertions changed: 7, from "not decided", the grant that names who Article 28 reaches, or the two readings of entry 43, to the grant of this article, and one (the contributor's case 2), from "not decided" to the two readings of the commencement; and the rows of the T2 section of the new file for 2008-10-01 and 2008-12-30 with 3,699 days, and the two rows for a first insured date before the commencement, which now have the grant of this article where they had none.
   Contributor's tests: none edited.
   Tests: 234 assertions in the new file at this commit; 33 failed on the code before.
   The tree after this commit had 577 assertions: 22, 321 and 234.

47. *T6: Temporary Article 4, seventh paragraph.*
   Commit subject: `tr-5510: T6, Temporary Article 4, seventh paragraph: the old-age pension of an Article 4(1)(c) insured who started work under Law No. 5434 with a disability of 40% or more`.
   Old: an Article 4(1)(c) insured first insured before October 2008 with the facts of the paragraph got "not decided" or the grant that names who Article 28 reaches (paragraphs 4 and 5), and the contributor's case 4 (first insured 2008-07-01, loss 55%, 17 years, 4,320 days) had that grant with FALSE.
   New: 5,400 days with a report of a disability of 40% or more obtained before starting work (or a congenital one: a new Boolean input), 5,760 days for a loss of 50% to 59% found after starting work, 6,480 days for 40% to 49%; no years and no age; where the answer differs on whether the paragraph replaces paragraphs 4 and 5 of Article 28 or adds a route, it is the constructor `the answer depends on a reading that the text does not settle` with the replacing reading (the contributor's) applied (F15).
   Old assertions changed: 4, from the grant that names who Article 28 reaches to the answer that names the two readings: an Article 4(1)(c) insured first insured in 1985 with 5,400 days and a loss of 40%, the same with the disability of paragraph 4, and the contributor's case 4 and its 40% sibling at 2008-07-01.
   Contributor's tests: none edited; every call of the seat in the earlier tests gets the new input, FALSE.
   Tests: 293 assertions in the new file at this commit; 43 failed on the code before.
   The tree after this commit had 636 assertions: 22, 321 and 293.

48. *T7: Temporary Article 9, fifth paragraph, item (a).*
   Commit subject: `tr-5510: T7, Temporary Article 9, fifth paragraph, item (a): the old-age pension without the age of an Article 4(1)(a) insured with 20 years of continuous underground work and 5,000 days in it`.
   Old: no route for an earlier miner except Article 28(6) at 50 with the days of paragraph 2; the contributor's case 3 was "not decided" (R6).
   New: an Article 4(1)(a) insured first insured before the commencement who worked continuously for 20 years in the listed underground workplaces and paid 5,000 days in that work has the grant of the item, without the age of Article 28(2)(a); three new inputs (the continuity, the premium days in that work, the calendar years since the work began); "20 years" is read as calendar years since the work began, and the answer names the years worked as the other reading where the verdicts differ (F16); Article 28(6) is as it was.
   Old assertions changed: none; the contributor's case 3 as it gives the facts stays "not decided" because the continuity, the days in that work and the years since it began are not in it, and the same person with them given is a new test.
   Contributor's tests: none edited; every call of the seat in the earlier tests gets the three inputs (FALSE, 0, 0).
   Tests: 335 assertions in the new file at this commit; 28 failed on the code before.
   The tree after this commit had 678 assertions: 22, 321 and 335.

49. *The name of the answer "not decided: the person reports a disability ..." no longer says that none of the transitional rules is encoded.*
   Commit subject: `tr-5510: the name of the answer "not decided: the person reports a disability ..." no longer says that none of the transitional rules is encoded`.
   Old: the name ended "and none of those rules is encoded"; New: "and not every one of those rules is encoded"; mechanical, in the domain, the rules, the tests and NOTES.md; no answer changes in meaning and no assertion is added or removed.

50. *T6 does not look at the caller's answer to "first insured under this Law" (R4).*
   Commit subject: `tr-5510: T6 does not look at the caller's answer to "first insured under this Law": the first insured date decides, as before the commencement everywhere else (R4)`.
   Old: the route of entry 47 reached an Article 4(1)(c) insured first insured before the commencement only if the caller answered FALSE, so that TRUE gave another answer and broke R4 (TRUE gives what FALSE gives).
   New: the answer is the same with TRUE and with FALSE; the one condition is the last term of the definition of the group in the rules, assumed, not ruled, and easy to undo.
   Old assertions changed: 1 (the contributor's case 4 with TRUE has the answer that names the two readings, as with FALSE, where it had the grant that names who Article 28 reaches).
   Tests: 4 of the 339 assertions of the new file fail on the code before this commit (TRUE with first insured dates 2007-01-01 and 2008-04-30 with a report and 5,400 days; TRUE with a loss of 55% and 5,759 days; the case 4 with TRUE).
   The tree after this commit had 682 assertions: 22, 321 and 339.

51. *NOTES, `encoding.json` and comments.*
   Commit subject: `tr-5510: NOTES and encoding.json for the routes of the temporary articles (T1 to T7): the section, forks F10 to F16, questions 12 to 21, the counts and the target build 122`.
   This commit adds the section "Routes of the temporary articles", the forks F10 to F16, questions 12 to 21 and part (d) as measured; it brings the older sentences that said that these provisions were not read or not encoded up to date; the comments of the rules and the descriptions of three inputs of the seat that said so are corrected (no code changes); `encoding.json` has the target `l4-ide-build-122` and the counts.
   No rule, test or answer changes: the same 22, 321 and 339 assertions give the same results on both builds (compared as `#EVAL` of the left side of each assertion, 2026-12-23).

52. *The input that was named for the 5,400th day is the date of the days that apply to the person, and the contributor's row is restored.*
   Commit subject (start): `tr-5510: the input that was named for the 5,400th day is the date of the days that apply to the person, and the contributor's row is restored`.
   Old: the seat input `reduced 5400-day completion date` (field `reduced 5400-day completion date (Art. 28(3))`), whose name fixed the number of days although item (b) of Temporary Article 6, seventh paragraph, lowers the figure to 4,600 or more for some people; the contributor's row for a woman of 61 with 4,600 days (entry 44) had been given the date of the 5,400th day, 2037-06-01, and expected "not yet eligible" with the limit 62.
   New: the input is `date the days required by Article 28(3) were completed` (the record field has the suffix `(Art. 28(3))`), in the domain, rules, seat, tests and this file, with a description that says that it is the date on which the days that apply to this person (5,400, or the lower figure of item (b)) were completed; the code does not change.
   The contributor's row is given the date on which the 4,600 days were completed, 2035-05-01, with the arithmetic beside it, and expects what the Law's words give: the grant of item (b) at 61 on the contributor's reading of F2 with the other reading named, and the plain grant at 64.
   This corrects what entry 44 says of that row.
   Old assertions changed: 1, the contributor's row above; it passes on the code before the commit as well, as only the name, the description and the row's date changed.
   Tests: 5 rows through the seat, on both sides of 2036-01-01; none failed before.
   The tree after this commit had 687 assertions: 22, 321 and 344.

53. *A person first insured on 2008-04-30 with 5,400 days or more (F11).*
   Commit subject (start): `tr-5510: a person first insured on 2008-04-30 with 5,400 days or more has the grant of paragraph 3 on the other reading, and both readings granting is tested`.
   Old: the answer named the two readings of the day 2008-04-30 only where the other reading gave the grant of item (b), which is for fewer than 5,400 days; a woman of 61 with 5,400 to 6,999 days was "not decided" while one with 5,399 had the answer that names both readings.
   New: the other reading is looked at for any grant of paragraph 2 or 3 (and item (b)), and the text of F11 says so; where both readings grant, no reading is named (a woman of 61 with 27 years since first insured and 5,000 days has the plain grant of Temporary Article 9, first paragraph).
   Old assertions changed: 1, a woman born 1974-01-01 first insured on 2008-04-30 with 5,400 days and 20 years, from "not decided" to the answer that names both readings.
   Tests: 12 rows; 3 failed before (5,400 and 6,999 days for the woman, 5,400 days for a man).
   The tree after this commit had 699 assertions: 22, 321 and 356.

54. *Routes are tried before an answer that names a reading of F1 or F2 is kept.*
   Commit subject (start): `tr-5510: a route that grants on every reading is tried before an answer that names a reading of fork F1 or F2 is kept`.
   Old: a woman of 61 first insured on 2008-07-01 with a loss of 55%, 17 years and 4,700 days had item (b) of Temporary Article 6, seventh paragraph, on the contributor's reading of F2 and not on the other, so the ordinary assessment gave the answer that names F2 and the routes were never looked at, though item (d) gives her the pension at any age on every reading; the answer said "not yet eligible" on the other reading, and at 60 she had the plain grant.
   New: the routes are tried before such an answer is kept and kept if no route grants (R5); this is why the answer for a person who meets a route does not name F1 or F2.
   Old assertions changed: 1, a woman born 1975-01-01 first insured on 2008-07-01 with a disability from before first working, 20 years and 5,400 days, from the answer that names both age bands to the plain grant of Temporary Article 10, first paragraph, which asks no age.
   Tests: 8 rows; 5 failed before (items (d) and (e), Temporary Article 10, Temporary Article 9(5)(a) and Temporary Article 4(7), each for the woman of 61).
   The tree after this commit had 707 assertions: 22, 321 and 364.

55. *The date of the claim against the day the Law came into force (F10).*
   Commit subject (start): `tr-5510: a claim made before the Law was in force is "not decided", and a claim in the range of its day of commencement names both readings`.
   Old: the plain grants of Temporary Articles 4, 9 and 10 were given for a claim made in 2004, 2007 or on 2008-04-30, when the Law was in force on no reading.
   The words "in force on no reading" were wrong for the grant of Temporary Article 9, first paragraph, on 2008-04-30; change 81 corrects it.
   New: a claim up to 2008-04-30 is `not decided: the claim was made before the day the Law came into force`; a claim from 2008-12-31 is as before; a claim from 2008-05-01 to 2008-12-30 is under the Law or not according to the day of commencement, on the contributor's date from 2008-10-01, and the answer names both readings where the verdict turns on it.
   Old assertions changed: none (every old row has a claim date from 2009 on).
   Tests: 17 rows; 12 failed before.
   The tree after this commit had 724 assertions: 22, 321 and 381.

56. *The reading of Temporary Article 4 is named for a first insured date in the range of the commencement, and a refusal that dropped a reported loss is "not decided".*
   Commit subject (start): `tr-5510: a person insured under Article 4(1)(c) first insured in the range of the commencement has the reading of Temporary Article 4 named, and a refusal that dropped a reported loss is the same "not decided" as the others`.
   Old: an Article 4(1)(c) insured first insured from 2008-10-01 to 2008-12-30 with a loss of 55%, 17 years and 4,320 days had the answer that names the two readings of the commencement and not the reading of Temporary Article 4 (F15) on which the refusal depends; and the answer for an Article 4(1)(c) insured first insured on 2008-09-30 with a disability from before first working and 15 years was "not decided" with 3,959 days and "not yet eligible" with 3,960, because the answer where paragraph 4 is replaced dropped the report.
   New: a fork is named where the verdicts of its two answers differ on any reading that they name (the helpers `grants on some reading` and `grants on every reading`), and the answer where paragraph 4 or 5 is replaced and its days are not met is put through the rule of R6, so that both give the "not decided" of a person who reports a disability.
   Old assertions changed: 6: one row of a first insured date of 2008-10-01 (now names F15), and the contributor's case 4 with FALSE and with TRUE in both test files and its sibling with a loss of 40% (the refusal on the contributor's date is "not decided" and no longer "not yet eligible").
   Tests: 6 rows; 4 failed before.
   The tree after this commit had 730 assertions: 22, 321 and 387.

57. *The claim date and the day 2008-04-30 are named where the answer applied grants on one reading only; which route is named when T1 and T5 are both met.*
   Commit subject (start): `tr-5510: the claim date and the day 2008-04-30 are named where the answer applied grants on one reading only`.
   Old: the wrapper on the claim date and the one on the day 2008-04-30 were named only where the answer did not grant on its first reading.
   New: they are named where the answer applied does not grant on every reading.
   Old assertions changed: none.
   Tests: 5 rows; 4 failed before; the fifth fixes that a woman of 61 first insured on 2008-07-01 with a loss of 55%, 16 years, 3,700 days and a disability from before first working, who meets T1 and T5, has the answer of T1 (the first route in the order of the rules), and passes on the code before.
   The wrappers on the readings of the age of 55, of how the age is counted and of the commencement compared the first reading of each answer in this commit; entry 66 changed that of the commencement and entry 71 put it back, and question 23 says what the wrappers do not look at.
   The tree after this commit had 735 assertions: 22, 321 and 392.

58. *A negative number in the underground work of Temporary Article 9, fifth paragraph, is invalid input; the descriptions of the inputs name the forks.*
   Commit subject (start): `tr-5510: a negative number in the underground work of Temporary Article 9, fifth paragraph, item (a), is invalid input, and the input descriptions name the forks they decide`.
   Old: a negative number of days or of calendar years in that work gave "not decided" and not invalid input; the descriptions of the first insured date, the claim date, the Article 4(1)(c) disability input and the two underground inputs did not name F10 to F13, F15 and F16 or say what the claim date decides.
   New: the seat calls it invalid input, and the descriptions name the forks (the section "Fork register" says which input names which).
   Old assertions changed: none.
   Tests: 4 rows; 3 failed before.
   The tree after this commit had 739 assertions: 22, 321 and 396.

59. *Test rows with facts that the dates do not allow are repaired by moving the dates.*
   Commit subject (start): `tr-5510: test rows whose facts the dates do not allow are repaired by moving the dates, and not the expectations`.
   Old: 78 rows gave more years of insurance than the time from the first insured date to the claim date allows, or a first insured date before the date of birth.
   New: in 71 of them the date of birth and the claim date are moved later by the same number of years (the age at the claim and the first insured date are the same), 4 are repaired by hand (the claim date before 2025-01-15 stays before it; the first insured date of one row is moved to 1999-01-01; one row has 7 years and not 8), and the 3 rows of the claim date of entry 55 are given the facts of a person first insured in 1990.
   Not repaired: two rows of item (e) of Temporary Article 6, seventh paragraph, for a claim before 2025-01-15 (a person first insured from 2008-05-01 has 18 years only from 2026-05-01; a comment on each says so); a row of the review file with a claim before the date of birth, which is meant to be impossible; and four rows of the contributor's file, which give 20 or 24 years where the dates give 19 or 23, and which we have left alone.
   Old assertions changed: 3, the three rows of the claim date of entry 55 (claims on 2008-09-30, 2008-10-01 and 2008-11-15 of an Article 4(1)(c) insured with a loss of 55%, 17 years and 4,320 days): the first insured date moved from 2008-07-01 to 1990-01-01 and the date of birth from 1980-01-01 to 1965-01-01, because 17 years cannot have been insured from 2008-07-01 to a claim in 2008, and a person first insured in 1990 is before the commencement on every reading, so the expected answers lost the nested answer that names the commencement and hold "not decided for a person first insured before 2008-05-01" there.
   The other 75 repaired rows keep their expectations.
   The tree after this commit had 739 assertions: 22, 321 and 396.

60. *The first 100 days of the schedule of Temporary Article 6, seventh paragraph (F12).*
   Commit subject (start): `tr-5510: a person first insured from 2009 who is short of the schedule on the first reading and has the days on the second has the answer that names both readings of the first 100 days`.
   Old: F12 was disclosed in this file and not named in any answer, so a woman of 61 first insured on 2009-06-01 with 4,650 days was "not yet eligible" and not told that on the other reading she has the 4,600 days of item (b).
   New: the answer is the constructor that depends on a reading, with the first reading applied and the other reading (the answer for the same person with a first insured date of 31 December of the year before) beside it, where the verdicts differ; reading C is not computed.
   Old assertions changed: 32: 29 rows of the schedules one day short of the figure of reading A for a person first insured from 2009 (the refusal of A now has the grant of B beside it); a row with 5,300 days and a first insured date of 2016-01-01, 100 days short of the 5,400 of A; a row that was a grant on A, a claim on 2025-01-14 (and "not decided" on B, whose figure was taken to be the unread one of item (1): entry 62 corrects this, and the row is the plain grant of 3,800 days); and one row of the review file with a first insured date of 2016-01-01 and 5,399 days.
   Tests: 8 rows; 3 failed before.
   The tree after this commit had 747 assertions: 22, 321 and 404.

61. *NOTES, `encoding.json` and comments, after the comparison of entries 52 to 60.*
   This commit corrects the sentences that the comparison of entries 52 to 60 found wrong or incomplete: what a caller gets who passes FALSE, FALSE, 0, 0; the two exceptions to "the answer where the facts fail a route is the earlier one"; the list of what we added to the contributor's table (the Ministry's list, the written request, the two proxies and question 22); the list of old assertions changed in entry 44; the assumption about the earlier figure in F13 (and a question about it); the words of the section "About this review"; and a sentence that thanks the contributor.
   The comments and the names of the sections of the test files no longer carry the short labels of that comparison, and the counts and the scope of `encoding.json` are brought up to date.
   No rule, test or answer changes: the same 22, 321 and 404 assertions give the same results on both builds (compared as `#EVAL` of the left side of each assertion, 2026-12-23).

62. *The other reading of the first 100 days knows the figure of a person first insured in 2009 for every claim date (F12).*
   Commit subjects (start): `tr-5510: the other reading of the first 100 days knows the figure of a person first insured in 2009 for every claim date`, and `tr-5510: put back the row of 3,750 days for a person first insured in 2009 who claims on 2025-01-14`; the first commit dropped the old row of 3,750 days in favour of the new rows, and the second restores it as the answer that names F12.
   Old: reading B of F12 took the figure of a person first insured in 2009 from a first insured date of 2008-12-31, which put the person under item (1), whose figure before 2025-01-15 we have not read; a woman first insured on 2009-01-01 with a loss of 55%, 16 years and a claim on 2025-01-14 was told "not decided" on that reading, so that with 3,800 days, which is the plain grant of item (d)(2), the answer named F12 with "not decided" beside the grant.
   New: item (d)(2) and item (e)(2) state their own base (3,700 and 4,100 days) and Law No. 7538 changed items (d)(1) and (e)(1) only, so the figure of reading B for a person first insured from 2009-01-01 is known for every claim date; the routes take one more argument, that the person's own first insured date is from 2009-01-01 (decided by Claude 2026-12-23, pending Meng's review).
   With 3,700 or 3,799 days the answer names F12 with the grant of 3,700 days on B, and with 3,800 to 4,319 days it is the plain grant; item (e) is the same, with 4,100 and 4,200 days (the 18 years that item (e) asks cannot be had by a person first insured in 2009 before 2026 unless bought, and a comment on each row says so).
   Old assertions changed: 2: the row of 3,800 days (first insured 2009-01-01, a claim on 2025-01-14, a loss of 55%, 16 years), from the answer that names F12 with "not decided" on B to the plain grant of item (d); and the row of 3,750 days, from "not decided where a fact is reported" to the answer that names F12 with the grant of 3,700 days.
   Tests: 12 rows added (11 in the first commit, the row of 3,750 days in the second) and the row of 3,800 days changed; 11 of those 13 failed before (the others are the two controls of 3,699 and 4,099 days, which are short on both readings).
   The tree after this commit had 758 assertions: 22, 321 and 415.

63. *Item (b) for a person first insured on 2008-04-30 is for an Article 4(1)(a) insured only (F11).*
   Commit subject (start): `tr-5510: item (b) for a person first insured on 2008-04-30 is for an Article 4(1)(a) insured only`.
   Old: the wrapper of the day 2008-04-30 had lost its test of the branch when it was changed to look for any grant of paragraph 2 or 3, so that an Article 4(1)(b) or (c) insured first insured that day was given an answer whose other reading rested on item (b), which is written for those under Article 4(1)(a).
   New: the test is back; for such a person the only words are those of Temporary Article 7, ninth paragraph, "30/4/2008 tarihinden sonra", and the answer is "not decided".
   Old assertions changed: none.
   Tests: 3 rows, all failed before (a woman of 61 who is an Article 4(1)(c) insured with 9,000 days, and an Article 4(1)(c) and an Article 4(1)(b) insured with 5,400 days).
   The tree after this commit had 761 assertions: 22, 321 and 418.

64. *The day 2008-04-30 is named where the answer applied names a reading of F1, F2 or F8 and item (b) leaves the person under Article 28(3) (F11).*
   Commit subject (start): `tr-5510: the day 2008-04-30 is named where the answer applied is a grant that names a reading of F1, F2 or F8 and item (b) leaves the person under Article 28(3)`.
   Old: a woman of 61 first insured on 2008-04-30, certified prematurely aged, with 5,400 days had the grant of Article 28(7) that may not reach a person first insured before the Law (F8) and no word of the day, though on the other reading she is among those first insured from 2008-05-01 and has the grant of Article 28(3) at 61.
   New: the wrapper of the day counts the answers of F1, F2 and F8 as not granted on every reading (a comparison that this wrapper uses and no other), and the answer on the other reading is the answer of the group first insured from 2008-05-01 to 2008-09-30 for the facts set aside.
   For a person first insured on that day the answer applied has the answer of F1 already turned into the answer of F8, and the answer of F2 into "not decided", so that the lines of F1 and F2 of this comparison do nothing there: a copy of the rules without them gives the same answer to all 806 assertions (checked 2026-12-23).
   They stay so that the comparison reads the same for the three forks.
   Old assertions changed: none.
   Tests: 3 rows; the woman above failed before; the other two are controls (first insured on 2008-05-01; an Article 4(1)(c) insured on 2008-04-30).
   The tree after this commit had 764 assertions: 22, 321 and 421.

65. *A claim from 2008-05-01 to 2008-12-30 that no reading grants has the ordinary answer (F10).*
   Commit subject (start): `tr-5510: a claim from 2008-05-01 to 2008-12-30 that no reading grants has the ordinary answer, and not the words that the Law was not in force`.
   Old: the answer for the date of the claim said "not decided: the claim was made before the day the Law came into force" for a claim in that range on which no reading grants; the words are true on the contributor's date only, and no pension was lost either way.
   New: where no reading grants the claim date changes nothing and the answer is the ordinary one (decided by Claude 2026-12-23, pending Meng's review); the words are kept for claims up to 2008-04-30 and in the answers that name both readings where one grants.
   Old assertions changed: none.
   Tests: 10 rows (the message of the commit says eleven; ten were added); 5 failed before: a woman first insured on 1990-01-01 with 100 days who claims on 2008-05-01, 2008-06-15, 2008-09-30, 2008-10-01, 2008-12-30 and 2008-12-31 and on 2008-04-30, and a woman first insured on 2008-05-01 who claims on 2008-06-15, 2008-09-30 and 2008-10-01.
   The tree after this commit had 774 assertions: 22, 321 and 431.

66. *The commencement was named where the answer applied hid a reading of the age band (F10, F1, F2); entry 71 puts the earlier comparison back.*
   Commit subject (start): `tr/social-security-5510-2006: name the commencement where the answer applied hides a reading of the age band (forks F10, F1, F2)`.
   Old: the wrapper of the commencement compared whether the answer of each reading grants, an answer of F1 or F2 counting as a grant, so that a man of 63 first insured on 2008-07-01 with the grant of Temporary Article 4, seventh paragraph, on the contributor's date, who on the other reading of the commencement is under Article 28(3) and has the grant on one reading of F2 only, got the plain grant and no word of the commencement; so did a woman of 61 with the facts of Temporary Article 9, fifth paragraph, item (a).
   New: the wrapper counted an answer of F1 or F2 as not granted on every reading, through a comparison that only it used (the wrappers of Temporary Articles 4 and 9 and of the first 100 days kept the plain one).
   This named the commencement for people who have the pension on every reading (a woman of 61 first insured on 2008-07-01 with a loss of 55% and 6,000 days, and the cases of entry 71), and did not name it for others (a woman of 56 found prematurely aged), so that entry 71 puts the plain comparison back and records the limit; the sentences of R5 and F10 that said the commencement is named where the answer on the other reading is an answer of F1 or F2 were wrong and are replaced.
   The reason that the commit message gives for leaving the wrappers of Temporary Articles 4 and 9 and of the first 100 days as they were, that six old assertions expect Temporary Article 4 named, is not the true one: counting the answers of F1 and F2 there changes no assertion, and counting those of F8 as well changes six old assertions and, once entry 71 had added it, the row of F16 that records the limit (R5); the message of the commit cannot change.
   The wrappers of F7 and F9 were not changed: counting those answers there changes the contributor's boundary case of F7 and F9 together (question 10) to name a reading, and that is for the contributor and a Turkish lawyer (open question 23); the row of a woman born on 29 February 1980 records what the wrapper of F9 answers.
   Old assertions changed: 2, a woman of 61 first insured on 2008-07-01 with the facts of Temporary Article 9, fifth paragraph, item (a) and 5,000 days, and an Article 4(1)(c) woman first insured on 2008-07-01 with a report of a disability and 5,400 days, from the plain grant of the article to the answer that names the commencement; entry 71 gives them their earlier answers back.
   Tests: 5 rows added, of which three (a man of 63, a woman with 5,000 days and a woman with 5,400 days) recorded the answers of this comparison; entry 71 changes them to the plain grants.
   The tree after this commit had 779 assertions: 22, 321 and 436.

67. *Twelve rows get a person who was old enough to be insured.*
   Commit subject (start): `tr/social-security-5510-2006: give twelve rows a person who was old enough to be insured when first insured`.
   Old: twelve rows of `tr-5510-tests-temporary-articles.l4` had a person first insured at the age of two to five years: eight rows with a man or a woman born on 2005-01-01 first insured in 2007, 2008 or 2009, and four rows of a woman born on 1980-01-01 first insured on 1985-03-01.
   New: the eight rows are born on 1990-01-01 (45 on the claim date and not 30; four comments say so), and the four have a first insured date of 1996-03-01; no row of the three test files now has a person first insured under 14 except the row of the review file with a claim before the date of birth, which is meant to be impossible.
   Old assertions changed: none (the expectations are the same; the facts of 12 rows changed).
   Tests: the twelve rows pass unchanged on both builds.
   The tree after this commit had 779 assertions: 22, 321 and 436.

68. *Article 28(7) keeps its 5,400 days beside item (b) (F1).*
   Commit subject (start): `tr/social-security-5510-2006: test that Article 28(7) keeps its 5,400 days beside item (b) of the schedule (fork F1)`.
   Old: the encoding kept 5,400 days for Article 28(7) beside item (b), and no test said so.
   New: four rows fix it (a woman of 56 certified prematurely aged with 4,600 and 5,399 days first insured on 2008-07-01, 4,800 days first insured in 2010 and 5,300 days first insured in 2015: "not yet eligible"); the choice is in F1 and question 24.
   Old assertions changed: none.
   Tests: 4 rows; they pass on the code before the commit and all four fail when the 5,400 days of Article 28(7) are changed to 4,600 in a copy of the rules (checked 2026-12-23).
   The tree after this commit had 783 assertions: 22, 321 and 440.

69. *Four rows get the years of insurance that their dates allow.*
   Commit subject (start): `tr/social-security-5510-2006: give four rows the years of insurance that their dates allow, and say why four more cannot have them`.
   Old: three rows of a woman first insured on 2008-05-01 who claims in her first year (entry 65) gave 1 year of insurance, and a row of entry 68 gave 25 years for a person first insured in 2015, where the dates allow 20; four rows of entry 62, first insured on 2009-12-31 and a claim on 2025-01-14, give the 16 years of item (d) where the dates allow 15.
   New: the four rows give 0 and 20 years; the four rows of 2009-12-31 keep the 16 years, and a comment says that they are more than the dates allow, as the comment of the item (e) rows does (they show that the figure is the same for every first insured date of 2009).
   Old assertions changed: none (the facts of four rows changed; no expected answer changed).
   Tests: the four rows pass unchanged on both builds; the check of the dates (615 rows read) lists 15 rows with facts that the dates do not allow: the row of the review file meant to be impossible, the two rows of item (e) and the four of the contributor's file named in entry 59, the eight rows of entry 62 for which a comment says so (four of 2009-12-31, four of item (e)).
   The tree after this commit had 783 assertions: 22, 321 and 440.

70. *NOTES, `encoding.json` and a comment, after the further comparison.*
   This commit corrects what the entries and the fork register said where the commits above changed it or found it wrong: reading B of F12 (and the claim of a figure of item (1)); the claim date of F10; the branch of F11 and the answer of the day 2008-04-30 for a person who is under Article 28(3) on the other reading; the wrappers of the commencement, of F7 and of F9 (R5, entry 57, the limits and question 23); the example of the routes that are tried before F1 or F2 (4,700 days: R5); Article 28(7) beside item (b) (F1, the limits and question 24); the count and the list of old assertions changed in entries 59 and 60; the reason that the contributor's case 4 is "not decided" and a person first insured on 2008-11-15 with the same facts is "not yet eligible" (R6); the footnote mark 216 of Temporary Article 4; and the range of the changes in the section "About this review" and in the method.
   The counts and the scope of `encoding.json` are brought up to date.
   The only change outside NOTES and `encoding.json` is a stray space in a comment of the rules.
   No rule, test or answer changes: the same 22, 321 and 440 assertions give the same results on both builds (compared as `#EVAL` of the left side of each assertion with the tree of entry 69, 2026-12-23); against the tree before entry 62, 731 of the 747 old left sides give the same result, 4 give another (entries 62 and 66), and 12 changed their facts (entry 67).

71. *The commencement is compared on the first reading of each answer again, and its limits are recorded (F10, R5).*
   Commit subject (start): `tr/social-security-5510-2006: compare the commencement on the first reading of each answer, and record what that does not name`.
   Old: the wrapper of the commencement counted an answer of F1 or F2 as not granted on every reading (entry 66), which named the commencement for people who have the pension whichever way the Law came into force: a woman of 61 first insured on 2008-07-01, an Article 4(1)(c) insured with a loss of 55%, 26 years and 6,000 days (and with a loss of 45% and 6,480 days, or first insured on 2008-09-30, or with a disability from before first working and the report), a man of 63 with a loss of 55%, and a woman of 61 found prematurely aged with the full days of Article 28(2)(a) who claims in 2043.
   Each has the grant of Temporary Article 4, seventh paragraph, or of Temporary Article 9, fifth paragraph, item (a), if the Law came into force after the first insured date, and the same person first insured on 2008-11-15 has, on her facts, the grant of Article 28(5), 28(4), 28(7) or 28(6).
   New: the wrapper compares whether the answer of each reading grants, as before entry 66 (the wrappers of Temporary Articles 4 and 9 and of the first 100 days compare whether it grants on some reading and on every reading, and count a single answer of F1, F2 or F8 as a grant on every reading); where an answer names a reading of F1, F2 or F8 the commencement is not named, even if that hides a reading of it.
   That is a limit chosen by us (assumed, not ruled; decided by Claude 2026-12-23, pending Meng's review), in R5, F10, the limits and question 23, with a test row and a comment for each case.
   The comparison that only the commencement used is removed; that of the day 2008-04-30 keeps counting F1, F2 and F8 (entry 64).
   The comment of the rules that gave the reason for leaving the wrappers of Temporary Articles 4 and 9 and of the first 100 days as they were is corrected (entry 66).
   Old assertions changed: 5 against the tree of entry 70: the two that entry 66 had changed return to the plain grant of Temporary Article 9, fifth paragraph, item (a), and of Temporary Article 4, seventh paragraph, and three rows that entry 66 added (a man of 63 and two women of 61 first insured on 2008-07-01) now expect the plain grant, with a comment that records the limit.
   Against the tree before entry 62, 733 of the 747 old left sides give the same result, 2 give another (the two rows of the first 100 days of entry 62: 3,800 and 3,750 days), and 12 changed their facts (entry 67).
   Tests: 28 rows in the three sections of the commencement, 5 of them there before and 23 added; 14 rows fail on the code before: the two old assertions above, three rows of the section whose answer returns to the plain grant (the man of 63 and the two women of 61), and nine added rows (a woman of 61 first insured on 2008-07-01 with a loss of 55%, one with a loss of 45%, one first insured on 2008-09-30, a man of 63 with a loss of 55%, an Article 4(1)(c) woman with a disability from before first working and the report, two women found prematurely aged who claim in 2043, a woman of 56 first insured on 2008-10-01, and a woman of 61 with the facts of item (a) counted as 20 calendar years and 0 years worked).
   The other 14 added rows pass before and after: six of a person first insured on 2008-11-15, the limits of Temporary Articles 4 and 9 (F15, F16), a woman of 56 found prematurely aged with the plain grant of each route, the row of a woman born on 29 February 1976 (what the wrappers of F7 and F9 hide), and three edges: a person first insured on 2008-12-31 who claims on 2025-01-14 stays "not decided" (the row fails when item (2) of the first 100 days is made to start on 2008-12-31 in a copy of the rules), and an Article 4(1)(c) insured with the report and an Article 4(1)(b) insured with a loss of 55%, each first insured on 2008-04-30.
   The tree after this commit had 806 assertions: 22, 321 and 463.

72. *NOTES and `encoding.json`, after entry 71.*
   This commit corrects what the entries and the fork register said where entry 71 changed it or found it wrong: the wrapper of the commencement (F10, R5, entries 57 and 66, the limits and question 23); the reason for leaving the wrappers of Temporary Articles 4 and 9 and of the first 100 days as they were (R5, entry 66); the answer for an Article 4(1)(c) insured first insured on 2008-11-15 with a loss of 55%, 17 years and 4,320 days (R6); the days of an Article 4(1)(c) insured completed in 2042 (9,000 and not 7,200, in F10 and in a comment of a test row); the branch of F11 ("not decided" on both readings is for an Article 4(1)(b) or (c) insured whose only paragraphs are 2 and 3); the wrappers of F7 and F9 (the limits); and the words of entries 69 and 70.
   The counts of `encoding.json` are brought up to date.
   No rule, test or answer changes: NOTES and `encoding.json` are the only files of this commit.

73. *The rows and comments on what the wrappers hide are corrected, and three rows are added (F8, F9 with F11, F10, F15).*
   Commit subject (start): `tr-5510: correct the row of the wrapper of F9 with F11 and the comments on what the wrappers hide, and add rows for the answers of F8`.
   Old: the row of a woman born on 29 February 1976 who claims on 2037-02-28, first insured on 2008-04-30 with 5,000 days, typed 20 years of insurance and so gave the plain "not decided", but the case that its comment described has 28 years, and with 28 years she has the grant of Temporary Article 9, first paragraph; its comment gave 2035-12-31 for the day of her 7,200 days, a day before her claim although she has 5,000 days.
   Old: comments said that the wrappers of Temporary Articles 4 and 9 compare only whether the answer grants (they compare whether it grants on some reading and on every reading, and count a single answer of F1, F2 or F8 as a grant on every reading), that on reading B of F15 the answer is not the answer of F8 (it is the answer of F8 for Article 28(4)), and that a person first insured from 2008-05-01 to 2008-09-30 who is before the commencement has the grant of Temporary Article 4, seventh paragraph (an Article 4(1)(c) insured with the facts of that paragraph has it).
   New: the row is a woman born on 29 February 1972 who claims on 2033-02-28, an Article 4(1)(a) insured first insured on 2008-04-30 with 24 years and 5,000 days, her 4,600 days completed on 2032-01-01 and her 7,200 days on 2040-01-01: the plain "not decided" on the 30-day count (60.997 years) and F11 on the calendar count (61 years), which the wrapper of F9 does not look at.
   A row for the claim one day later records that both counts give 61 and the answer names F11, and two rows record the answers of F8 for an Article 4(1)(b) insured of 56 with a loss of 55% and 5,400 days (the plain grant of Article 28(5)(a) first insured on 2008-11-15, the answer of F8 first insured on 2008-07-01).
   The comments of the three limits and of the women of 56 are corrected as the old items say, and the title of the first section of the commencement names the exception of the miner (F10).
   Tests: 3 rows added and 1 replaced, none fails on the rules before or after, because no rule changes; the same 22, 321 and 466 answers are identical on both builds, and against the tree of entry 72 805 left sides give the same result, 1 is only in the tree before (the replaced row), 4 are only in the tree after and none changed.
   The tree after this commit had 809 assertions: 22, 321 and 466.

74. *NOTES and `encoding.json`, after entry 73.*
   This commit corrects what the fork register, R5, the limits, question 23 and entries 66 and 71 said about the wrappers of Temporary Articles 4 and 9 and of the first 100 days (they look inside an answer that names a reading and count a single answer of F1, F2 or F8 as a grant on every reading, and those of the commencement, F7 and F9 compare the first reading only), about the example of F9 with F11 (a woman born on 29 February 1972), and about what counting the answers of F8 changes (six old assertions and the row of F16 that records the limit).
   It adds to F10, the limits and question 23 the cases of F8 (an Article 4(1)(b) insured of 56 first insured on 2008-11-15 and on 2008-07-01) and the count of a sample of 2,000 random cases, says what the women of 56 first insured on 2008-07-01 are left with if the Law came into force before that date, adds the exception of the miner to the sentence on Article 28(6) in F10, and joins a sentence of F10 that was split over two lines.
   The range of the open questions (12 to 24) and of the entries (42 to 74) is corrected, and the counts of NOTES and of `encoding.json` are brought up to date: 809 assertions, 22, 321 and 466.
   No rule, test or answer changes: NOTES and `encoding.json` are the only files of this commit.

### Changes made on 2026-12-24, after the contributor's comment on pull request #194

An entry of kind K1 only turns a grant into "not decided": it creates no grant and no refusal that was not there, and another provision that grants the pension still does.
Decided by Claude 2026-12-24, pending Meng's review.

75. *No grant under Article 28(5) before 2025-01-15 for an earlier Article 4(1)(a) entrant (F8, F13).*
   Commit subject: `tr-5510: no grant under Article 28(5) before 15 January 2025 for an earlier Article 4(1)(a) entrant (review of #194, item 4)`.
   Old: an Article 4(1)(a) insured first insured on 2005-01-01 with a loss of 55%, 20 years and 4,320 days who claims on 2025-01-14 had the grant of Article 28(5)(a) that names who Article 28 reaches (F8), and with 4,319 days "not decided".
   New: "not decided" with 4,320 days too, with a reason of its own; from 2025-01-15 both have the grant of item (d) (T1).
   Kind K1: it only turns a grant into "not decided".
   Old assertions changed: 1 (first insured 2008-07-01, claim 2025-01-14, 4,320 days: the grant is now on the other reading of the commencement only).
   Tests: 9 rows added, in the section of T1.
   The tree after this commit had 818 assertions: 22, 321 and 475.

76. *The grant of Temporary Article 9, fifth paragraph, item (a), only where the underground work is shown to have begun before the commencement (T7).*
   Commit subject: `tr-5510: Temporary Article 9, fifth paragraph (a) grants only where the underground work is shown to have begun before the commencement (review of #194, item 5)`.
   Old: a person first insured in 2005 who first worked underground in 2010 had the grant in 2030, on 20 calendar years and 5,000 days in the work.
   New: "not decided" with a reason of its own where the claim date less the completed calendar years is not before 2008-10-01, unless another provision grants the pension.
   Kind K1: it only turns a grant into "not decided".
   Old assertions changed: on the old facts 35 rows lost the grant of the route; 32 of them keep their expected answer with other facts (an earlier claim date, or more calendar years since the work began), so that they still test the condition they were written for, and 3 now expect "not decided" (two rows with no calendar years, and the contributor's case 3 with 20 years).
   Tests: 13 rows added, in the section of T7, and the rows beside the changed ones take the same claim date.
   The tree after this commit had 831 assertions: 22, 321 and 488.

77. *Temporary Article 10, first paragraph, is "not decided" until the test of the former Article 53 of Law No. 506 is an input (T5, F14).*
   Commit subject: `tr-5510: Temporary Article 10, first paragraph answers not decided until the former Article 53 test is a fact (review of #194, item 6)`.
   Old: an Article 4(1)(a) insured first insured before the commencement, with the input of Article 28(4) TRUE, 15 years and 3,600 days, had the grant of the paragraph.
   New: "not decided" with a reason of its own, unless another provision grants the pension; after this change the paragraph grants nobody.
   Kind K1: it only turns a grant into "not decided", and where another grant stood behind the one replaced, that grant is the answer.
   Old assertions changed: on the old facts 50 rows lost the grant of the paragraph on some reading.
   Of them 31 expect "not decided"; 9 the grant of Article 28(4) that names who Article 28 reaches; 8 name the commencement, with the grant of item (c) on one reading and "not decided" on the other; and 2 the answer that names fork F2.
   Four of the 31, the rows on the claim date from 2008-05-01 to 2008-12-30, have the facts of Temporary Article 9, fifth paragraph, item (a), instead, so that they still test the claim date.
   Tests: 6 rows added, 5 in the section of T5 and one on the claim date.
   The tree after this commit had 837 assertions: 22, 321 and 494.

78. *Temporary Article 4, seventh paragraph, is "not decided" until earlier work under Law No. 5434 is an input (T6).*
   Commit subject: `tr-5510: Temporary Article 4, seventh paragraph answers not decided until earlier Law No. 5434 participation is a fact (review of #194, item 7)`.
   Old: an Article 4(1)(c) insured first insured before the commencement, with the report or the loss and the days, had the grant of the paragraph.
   New: "not decided" with a reason of its own and the days of the paragraph, unless another provision grants the pension; after this change the paragraph grants nobody.
   Kind K1: it only turns a grant into "not decided", and where another grant stood behind the one replaced, that grant is the answer.
   Old assertions changed: on the old facts 45 rows lost the grant of the paragraph on some reading.
   Of them 20 are "not decided" on the same facts, and 15 on fewer years (15 or 17 for 20), because with 20 years Article 28(5) grants.
   The other 10 have another grant: 8 that of Article 28(3) on one reading of F2, 1 that of Article 28(4) and 1 that of Article 28(7), both of which name who Article 28 reaches.
   Tests: 8 rows added, 3 of them the example of a civil servant from 2010 and its counterpart after the commencement.
   The tree after this commit had 845 assertions: 22, 321 and 502.

79. *Two adjacent days, the insurance period, and the record of the comment.*
   Commit subject: `tr-5510: NOTES records which points of the review were taken and which wait for texts we do not hold; two adjacent tests for 8 and 9 September 1999; the insurance-period description`.
   Tests and text only: no answer changed.
   New: 8 rows for a first insured date of 8 and of 9 September 1999, with and without the other conditions of Temporary Article 95; they record that both days have the grant of Temporary Article 9, first paragraph, and that only 8 September can have the waiver.
   New: the description of `insurance period years` asks for the duration that the law computes, and cites Temporary Article 6, first paragraph.
   New: the section on the contributor's comment on pull request #194, below, and beside the words "in force on no reading" its account of Article 108(b).
   New: two comments of `tr-5510-tests-review.l4` that said that Temporary Article 9 and the items (c) to (e) of Temporary Article 6, seventh paragraph, had not been read say that they are encoded.
   Old assertions changed: none.
   The tree after this commit had 853 assertions: 22, 321 and 510.

80. *The "not decided" answers of changes 75 to 78 name the missing fact.*
   Commit subject: `tr-5510: the four new "not decided" answers name the missing fact (review of #194, items 4 to 7)`.
   Old: the four answers gave the reason in words of the paragraph, and not every one said which fact to find out.
   New: each begins "the missing fact is" and names it; the table "The answers that name a missing fact" lists them.
   Only the words changed: the same facts have the same kind of answer.
   Tests: 4 rows, one for each answer; the old rows that expect these answers have the new words.
   The tree after this commit had 857 assertions: 22, 321 and 514.

81. *Temporary Article 9, first to fourth paragraphs, in force from 30 April 2008 (T4, F10).*
   Commit subject: `tr-5510: Temporary Article 9, first to fourth paragraphs, came into force on 30 April 2008 (Law No. 5754 Article 74, new Article 108(b))`.
   Old: a claim on 2008-04-30 with the facts of the first paragraph was "not decided", and one from 2008-05-01 to 2008-12-30 named the two readings of the commencement.
   New: the plain grant of the first paragraph for a claim from 2008-04-30; every other answer is as before.
   What it rests on: Article 108, lettered paragraph (b), as replaced by Law No. 5754 Article 74, read on the Gazette page of 8 May 2008, not deposited.
   Kind K2: it gives a grant where the answer was "not decided", and makes an answer that named two readings plain.
   Old assertions changed: 1 (first insured 1999-09-08, 7,000 days, a claim on 2008-04-30).
   Tests: 4 rows added (claims on 2008-04-29, 2008-05-01 and 2008-10-01, and 6,999 days on 2008-04-30).
   The tree after this commit had 861 assertions: 22, 321 and 518.

82. *The rest of the Law in force from the beginning of October 2008 (F10).*
   Commit subject: `tr-5510: the Law's other provisions came into force at the beginning of October 2008 (Law No. 5754 Article 74, new Article 108(d))`.
   Old: Article 108 had not been read, and the day of commencement was a fork over 2008-05-01 to 2008-12-30, for the first insured date and for the claim date.
   New: the fork is over October 2008 only, with 1 October the reading applied; a person first insured before that month is before the commencement and one first insured on 2008-10-31 or later is not; a claim before 2008-10-01 is "not decided" (the grant of Temporary Article 9, first paragraph, excepted: change 81), whatever the facts would give.
   The texts of the two readings say what the page prints, and the constant `Law 5510 commencement: latest day` is 2008-10-31 (it was 2008-12-31).
   What it rests on: Article 108, lettered paragraph (d), as replaced by Law No. 5754 Article 74, read on the Gazette page of 8 May 2008, not deposited.
   Kind K2: it changes answers in every direction, by the day on which the Law came into force.
   Old assertions changed: 36, four in `tr-5510-tests-review.l4` and 32 in `tr-5510-tests-temporary-articles.l4`.
   Of them 27 named the two readings of the commencement, and nine did not; the new answers are grants, refusals, "not decided", and answers that name another reading.
   Tests: 12 rows added, at 2008-10-30, 2008-10-31 and 2008-11-01 for the first insured date and the claim date, and for the limits of the wrapper.
   The tree after this commit had 873 assertions: 22, 321 and 530.

83. *The days of items (d)(1) and (e)(1) before Law No. 7538 (T1, F13).*
   Commit subject: `tr-5510: the figures of Temporary Article 6, seventh paragraph, items (d) and (e) were 3,700 and 4,100 days for those first insured from the commencement to 31 December 2008 (Law No. 5754 Article 69)`.
   Old: for a person first insured up to 2008-12-31 who claimed before 2025-01-15 the figure was one that we had not read, and the answer was "not decided".
   New: a person first insured from the commencement to 2008-12-31 has 3,700 and 4,100 days for every claim date; a person first insured before the commencement who claims before 2025-01-15 is still "not decided", with a reason that says the items set no figure for that person.
   What it rests on: Law No. 5754, Article 69, read on the Gazette page of 8 May 2008, not deposited.
   Kind K2: it gives a grant where the answer was "not decided".
   Old assertions changed: 1 (first insured 2008-12-31, a claim on 2025-01-14, 3,700 days); five other rows have the new name of the answer and the new reason.
   The answer `not decided: a figure of the temporary articles that the text we hold does not give` is renamed `not decided: items (d) and (e) of Temporary Article 6(7) do not reach the person, and the rules on a loss of work capacity that did are not encoded`, because no figure is missing any more.
   Tests: 9 rows added.
   The tree after this commit had 882 assertions: 22, 321 and 539.

84. *What the Gazette page of 8 May 2008 settles.*
   Commit subject: `tr-5510: NOTES records what the Gazette page of 8 May 2008 settled and what it did not`.
   Text only: the section "What the Gazette page of Law No. 5754 settles", below.

85. *Why the fork on the commencement covers 1 to 30 October 2008 (F10).*
   Commit subject: `tr-5510: NOTES says why the fork on the commencement covers 1 to 30 October 2008`.
   Text only: the reason is added to F10, for the range that change 82 set.

86. *A grant of Article 28(5) before 2025-01-15 names the two readings of the commencement for a person first insured in October 2008 (F8, F10).*
   Commit subject: `tr-5510: a grant of Article 28(5) before 15 January 2025 names the two readings of the commencement for a person first insured in October 2008`.
   Old: an Article 4(1)(a) insured first insured from 2008-10-01 to 2008-10-30 with a loss of 50% to 59%, 16 years and 4,320 days (or 40% to 49%, 18 years and 4,680 days) who claims before 2025-01-15 had the plain grant of Article 28(5), while with 4,319 days the answer named both readings of the commencement.
   New: the answer names both readings: the grant on 1 October, and, if the Law came into force later in the month, "not decided", as for any earlier entrant (change 75), unless another provision grants.
   Kind K1: it only takes a grant away on one reading.
   Old assertions changed: 1 (first insured 2008-10-01, a claim on 2025-01-14, 4,320 days).
   Tests: 17 rows added, in the section of T1; three of them, a woman of 52 with underground work first insured on 2008-09-30, 2008-10-01 and 2008-10-31, show a plain grant that depends on the day of commencement (F10).
   The tree after this commit had 899 assertions: 22, 321 and 556.

Changes 81 to 86 build on one another: 82 follows 81 in the same functions, 86 uses the readings of 82 and the answer of 83, and all of them share the counts and this list.
To undo one of them, undo the later ones first.

## The contributor's comment on pull request #194: what was taken and what waits

One row for each point of the comment, by its own sections 1 to 7, the numbers of our open questions (Q) that it answers, and the seven items of its suggested scope.
TAKEN NOW: the encoding or its text follows the comment; a change of kind K1 only turns a grant into "not decided", and a change of kind K2 gives a grant, or a plain answer in place of two readings.
WAITS: the point rests on a text that we do not hold, which the row names; the encoding is unchanged, and the reading in the row is the contributor's account; not read by us.
LATER: a new input, a question of design, or a point that the comment itself puts in a later pull request.
ALREADY SO: the encoding did this before the comment, at the place given.
The page numbers are those that the comment gives.
Which points were taken and which wait was decided by Claude 2026-12-24, pending Meng's review.

| Point | What the comment says | State | Where, or the text it waits for |
| --- | --- | --- | --- |
| 1 | Temporary Article 9, first paragraph, starts on 9 September 1999; 8 September is with the earlier group | WAITS | Circular 2018/38, PDF pp. 58 and 64; Law No. 506, Temporary Article 81, PDF pp. 13 to 15 and 19. The words we read ("8/9/1999 tarihinden") include 8 September, as the comment also says; `tr-5510-rules.l4:27` is unchanged |
| 1 | Tests for 8 and 9 September 1999, one with the other conditions of Temporary Article 95 met | TAKEN NOW (tests only) | Commit `tr-5510: NOTES records which points of the review were taken and which wait for texts we do not hold; two adjacent tests for 8 and 9 September 1999; the insurance-period description`: 8 rows that record what the encoding answers |
| 2, Q12 and F10 | In force on 30 April 2008: Temporary Article 9, first to fourth paragraphs | TAKEN NOW (kind K2) | Commit `tr-5510: Temporary Article 9, first to fourth paragraphs, came into force on 30 April 2008 (Law No. 5754 Article 74, new Article 108(b))` (change 81); Article 108, lettered paragraph (b), read on the Gazette page of 8 May 2008, not deposited |
| 2, Q12 and F10 | In force on 30 April 2008: Temporary Article 6, seventh paragraph, item (b); Temporary Article 7, ninth paragraph | ALREADY SO for the first insured date | The page says the same (read on the Gazette page of 8 May 2008, not deposited). Item (b) changes the days of Article 28(3), and the paragraph of Temporary Article 7 extends Article 28(2) and (3), so for a claim both follow the day of Article 28 (F10); the constants are `tr-5510-rules.l4:20` and `tr-5510-rules.l4:46` |
| 2 | That paragraph of Temporary Article 7 was the last one then and is the ninth now | ALREADY SO | The section "What the official page shows", part (c), reads the ninth paragraph; the page of the circular (2018/38, PDF p. 14) has not been read |
| 2, Q12 and F10 | The rest is in force from the beginning of October 2008 | TAKEN NOW (kind K2) | Commit `tr-5510: the Law's other provisions came into force at the beginning of October 2008 (Law No. 5754 Article 74, new Article 108(d))` (change 82); Article 108, lettered paragraph (d), read on the Gazette page of 8 May 2008, not deposited |
| 2 | A narrow fork for 1 to 14 October 2008, for an Article 4(1)(a) or (c) insured paid on the 15th | WAITS | Law No. 5510, Article 3(14), PDF p. 2; Circular 2018/38, PDF pp. 169 and 183. The page names the month and no day, so the fork is over October 2008 and for every category (F10) |
| 2 | The words "in force on no reading" for a claim up to 30 April 2008 need correcting; "not decided" may stay | TAKEN NOW | Corrected here, in the rules, the seat, the tests and `encoding.json`; a claim on that day has the grant of Temporary Article 9, first paragraph, where its facts are met (change 81) |
| 3, Q13 and F13 | For a person first insured from the commencement to 31 December 2008 the figures were 3,700 and 4,100 before Law No. 7538 as well | TAKEN NOW (kind K2) | Commit `tr-5510: the figures of Temporary Article 6, seventh paragraph, items (d) and (e) were 3,700 and 4,100 days for those first insured from the commencement to 31 December 2008 (Law No. 5754 Article 69)` (change 83); Law No. 5754, Article 69, read on the Gazette page of 8 May 2008, not deposited |
| 3, F13 | For an earlier Article 4(1)(a) insured who claims from 15 January 2025 the amended figures apply (the claim-date reading) | ALREADY SO | `tr-5510-rules.l4:713` and `:797`; Circular 2018/38, PDF pp. 66, 68 and 73 to 74, is the contributor's account; not read by us |
| 3 | For an earlier Article 4(1)(a) insured who claims before 15 January 2025, no grant under Article 28(5) | TAKEN NOW (kind K1) | Commit `tr-5510: no grant under Article 28(5) before 15 January 2025 for an earlier Article 4(1)(a) entrant (review of #194, item 4)` (change 75) |
| 4, Q16 and F14 | Temporary Article 10, first paragraph, is "not decided" until the test of the former Article 53 is a fact | TAKEN NOW (kind K1) | Commit `tr-5510: Temporary Article 10, first paragraph answers not decided until the former Article 53 test is a fact (review of #194, item 6)` (change 77). The two thirds and the 60% (Law No. 4958, Article 33; Law No. 506, PDF pp. 20 to 21; Law No. 5510, Article 25, PDF p. 26) are the contributor's account; not read by us |
| 4 | A separate input for the test of Article 53 and the bar to the invalidity pension | LATER | A new input; the comment gives it as the alternative to "not decided" |
| 4 | 15 insured years and 3,600 days, no age | ALREADY SO | `tr-5510-rules.l4:716-717` |
| 4 | The insured period counts from the age of 18, but for registrations under Law No. 506 before 1 April 1981: the description should ask for the legal duration | TAKEN NOW (description only) | Commit `tr-5510: NOTES records which points of the review were taken and which wait for texts we do not hold; two adjacent tests for 8 and 9 September 1999; the insurance-period description`. Temporary Article 6, first paragraph, was read on the official page; Article 38, PDF p. 37, and Circular 2018/38, PDF pp. 15 to 16, were not read |
| 5 | The figures 5,400, 5,760 and 6,480 | ALREADY SO | `tr-5510-rules.l4:748-750` |
| 5, Q17 and Q22 | Temporary Article 4, seventh paragraph, is "not decided" until earlier participation under Law No. 5434 is a fact | TAKEN NOW (kind K1) | Commit `tr-5510: Temporary Article 4, seventh paragraph answers not decided until earlier Law No. 5434 participation is a fact (review of #194, item 7)` (change 78) |
| 5 | An input for earlier participation under Law No. 5434 | LATER | A new input |
| 5, F15 | The paragraph replaces paragraphs 4 and 5 of Article 28 for the earlier Law No. 5434 group | ALREADY SO, as the reading applied | `tr-5510-rules.l4:855-866`; the other reading stays named, because Circular 2018/38, PDF p. 66, has not been read |
| 5, Q17 | The category on the claim date is asked for the second sentence too | ALREADY SO | `tr-5510-rules.l4:746`; the comment gives it as its own reading |
| 5, Q17 | A disability from before starting work, not congenital and with no report, does not give the 5,400 days; a bare percentage does not show when the loss arose | ALREADY SO for the 5,400 days; LATER for the rest | `tr-5510-rules.l4:748` asks for the report or a congenital disability; when the loss arose needs a new input |
| 6, Q18 and Q22 | Temporary Article 9, fifth paragraph, item (a), grants only where the underground work began before the commencement | TAKEN NOW (kind K1) | Commit `tr-5510: Temporary Article 9, fifth paragraph (a) grants only where the underground work is shown to have begun before the commencement (review of #194, item 5)` (change 76). That both an earlier insurance and an earlier start are asked (Circular 2018/38, PDF pp. 72 to 73) is the contributor's account; not read by us |
| 6 | The last two rows of the table of the circular do not agree with its note | WAITS | Circular 2018/38, PDF p. 73; recorded under T7 |
| 6 | An input for insurance under Law No. 506 | LATER | The assumption stays recorded (question 22) |
| 6, F16 | The 20 years are a duration and not 20 years of paid service | ALREADY SO, as the reading applied | `tr-5510-rules.l4:726`; the other reading stays named (F16), because the table of the circular has not been read; what interrupts the work stays question 18 |
| 6, Q18 | The workplaces are those the Ministry has identified | ALREADY SO | `tr-5510-seat.l4:58` |
| 6, Q18 | The quarter of the sixth paragraph does not count toward the 5,000 days | ALREADY SO | It is not encoded, so it adds to nothing (section "Read and not encoded"); that at least 1,800 days are needed for it is recorded for when it is |
| 6 | A review of Article 28(6) for work begun after the commencement | LATER | Circular 2018/38, PDF p. 68, the contributor's account; not read by us |
| 7, Q9 | The "not decided" in place of a refusal should end when each schedule reaches its ceiling: 2011 (c), 2014 (e), 2015 (d), 2016 (b) | LATER | The comment puts it in a later pull request |
| 7, Q10 and Q23 | A grant on every reading and a grant on some readings should be told apart, through F1, F2 and F8 | LATER | The comment puts it in a later pull request and calls it a question of design |
| 7, Q11 | For a birth on 29 February and an application on 28 February the pension starts on 1 March | LATER | Circular 2018/38, section 3.1, PDF p. 20, the contributor's account; not read by us; there is no input or answer for the start of the pension |
| 7, Q14 and F12 | The first 100 days are added for 2009, and the year of first insurance decides; the table of figures | ALREADY SO, as the reading applied | `tr-5510-rules.l4:557-562`; every figure of the comment's table is the one of "The year-by-year schedules"; Circular 2018/38, PDF pp. 65, 67 and 68, is the contributor's account; not read by us |
| 7, Q15 and F11 | 30 April 2008 is with the earlier arrangements, and the later ones start on 1 May | ALREADY SO, as the reading applied | `tr-5510-rules.l4:952` and what follows; Circular 2018/38, PDF pp. 64 to 65, is the contributor's account; not read by us |
| 7, Q19 | For an Article 4(1)(a) insured, 9 September 1999 to 30 April 2008, both days included | WAITS for the first day; ALREADY SO for the last | The first day is the first row of this table; the last is `tr-5510-rules.l4:31` |
| 7, Q19 | The credit of Article 28(8) lowers the 58 of Temporary Article 9, first paragraph; only days after the commencement count | ALREADY SO | `tr-5510-rules.l4:242`; the days after the commencement are the caller's input (F4); Circular 2018/38, PDF pp. 19 and 22, is the contributor's account; not read by us |
| 7, Q20 | Which category grants the pension for a person with more than one; one input for the category already determined is reasonable | LATER | Law No. 5510, Temporary Article 2, PDF p. 147, and Article 53, PDF p. 59; Circular 2018/38, PDF pp. 169 and 173, the contributor's account; not read by us; the encoding keeps one input |
| 7, Q21 | The provisions read and not encoded that give a pension of their own | LATER | The comment puts them in a later pull request; listed in "Read and not encoded" |
| 7, Q24 | Article 28(7) keeps 5,400 days and does not follow item (b) | ALREADY SO | `tr-5510-rules.l4:276-285`; Circular 2018/38, section 2.2.1.4, PDF p. 69, is the contributor's account; not read by us |
| Scope item 1 | Temporary Article 9, first paragraph, from 9 September 1999 | WAITS | As section 1 |
| Scope item 2 | Commencement dates by provision | TAKEN NOW (kind K2), but for the fork of 1 to 14 October, which WAITS | Changes 81 and 82 |
| Scope item 3 | 3,700 and 4,100 days whatever the claim date | TAKEN NOW (kind K2) | Change 83 |
| Scope item 4 | "Not decided" in place of the grant under Article 28(5) before 15 January 2025 | TAKEN NOW (kind K1) | Change 75 |
| Scope item 5 | Temporary Article 9, fifth paragraph, item (a), only where the start of the work is shown | TAKEN NOW (kind K1) | Change 76 |
| Scope item 6 | Temporary Article 10, first paragraph, "not decided" in the meantime | TAKEN NOW (kind K1) | Change 77 |
| Scope item 7 | Temporary Article 4, seventh paragraph, "not decided" in the meantime | TAKEN NOW (kind K1) | Change 78 |

## What the Gazette page of Law No. 5754 settles

The Official Gazette of 8 May 2008, No. 26870, prints Law No. 5754; its Articles 69, 70, 74 and 93 were read on 2026-12-24 (the section "Where the words come from").
Every row is read on the Gazette page of 8 May 2008, not deposited.
What each point changed was decided by Claude 2026-12-24, pending Meng's review.

| Point | What the page prints | What the encoding does |
| --- | --- | --- |
| Temporary Article 9, first to fourth paragraphs | In force on 30/4/2008 (Article 74: new Article 108, lettered paragraph (b)); read on the Gazette page of 8 May 2008, not deposited | The grant of the first paragraph holds for a claim from 2008-04-30 (change 81) |
| The provisions that the new Article 108 does not name | In force at the beginning of October 2008, no day named (Article 74: new Article 108, lettered paragraph (d)); read on the Gazette page of 8 May 2008, not deposited | A fork over October 2008 only, with 1 October applied; a claim before that month is "not decided" (change 82) |
| Temporary Article 6, seventh paragraph, items (d)(1) and (e)(1) | 3,700 and 4,100 days for those first insured from the commencement to 31/12/2008 (Article 69); read on the Gazette page of 8 May 2008, not deposited | These days for that group on every claim date (change 83) |
| The last paragraph of Temporary Article 7, now the ninth | In force on 30/4/2008 (Article 74); read on the Gazette page of 8 May 2008, not deposited | Already so: it reaches a person first insured from 2008-05-01, its own words being "after 30/4/2008" (`tr-5510-rules.l4:46`); no answer changed |
| Temporary Article 6, seventh paragraph, item (c) | 3,700 days from the commencement to 31/12/2008, then 100 more at the start of each calendar year to 3,960 (Article 69); read on the Gazette page of 8 May 2008, not deposited | Already so (T2); no answer changed |
| The same, item (b)(1), and items (d)(2) and (e)(2) | 4,600 days between 30/4/2008 and 31/12/2008; 100 days more at the start of each calendar year from 1/1/2009, to 4,320 and 4,680 (Article 69); read on the Gazette page of 8 May 2008, not deposited | Already so (T3, T1); no answer changed; item (b) is in force from 30/4/2008 (Article 74), and a claim under it waits for Article 28 (F10) |
| Temporary Article 9, first and third paragraphs | "30/4/2008" in place of the words for the day the Law came into force; for an Article 4(1)(b) insured, "8/9/1999 tarihinden 30/4/2008 tarihine kadar" (from 8/9/1999 to 30/4/2008) (Article 70); read on the Gazette page of 8 May 2008, not deposited | Already so for the last day of the first paragraph (T4); the rest is not encoded |
| The commencement of Law No. 5754 itself | The day of publication, 8 May 2008, but for Articles 76 to 78, 80, 87, 89 and 90 (first to fourth paragraphs), at the beginning of October 2008 (Article 93); read on the Gazette page of 8 May 2008, not deposited | Nothing turns on it |

What the page does not settle, and what each point waits for:

- **A fork of 1 to 14 October 2008, for an Article 4(1)(a) or (c) insured only.**
  The page names the month and no day; it waits for Article 3(14) of this Law and Circular 2018/38 (F10).
- **The first day of Temporary Article 9, first paragraph, 8 or 9 September 1999.**
  It waits for the Circular and for Temporary Article 81 of Law No. 506; `tr-5510-rules.l4:27` is unchanged.
- **Whether a person first insured on 30 April 2008 is under item (b)(1) of Temporary Article 6, seventh paragraph, or under the earlier arrangements.**
  The page prints 30/4/2008 in both articles; it waits for the Circular, and the answer names both readings (T3, F11).
- **What applied to an Article 4(1)(a) insured first insured before the commencement who claims under Article 28(5) before 15 January 2025.**
  It waits for the Circular and for the repealed rules of Law No. 506 (F8, F13).
- **Whether a later law changed Article 108.**
  It was not checked beyond Laws No. 7438 and 7538, and waits for the consolidated text.

## Limits

- **The other reading of F2 takes the two dates in their natural order.** The limit on the other reading comes from the date of the 7,200 or 9,000 days, which cannot be earlier than the date of the 5,400 days; the description of the input `date the days required by Article 28(3) were completed` says so, and the seat does not check it.
  If the caller gives an earlier date for the days of paragraph 2(a), the limit on the other reading is the lower one, and the answer is the default reading's without a word about the other (measured 2026-12-22 on main 1.7.119: a woman born 1975-01-01 on 2037-06-01 with 5,400 days, the 7,200 days completed 2035-06-01 and the 5,400 days 2040-06-01, is "not yet eligible" with the age limit 64, and the answer does not say that on the other reading she is eligible).
- **Between the two limits of Article 28(3) the answer for a person certified prematurely aged names F1 only.** For such a person with 5,400 days and fewer than those of paragraph 2(a), at an age between the limit of each reading of F2, the answer is the F1 constructor; its other reading says that it is the other conditions together with the other age band, but the answer does not give the two age limits of F2, which the answer for a person who is not certified does give.
- **The calendar count of the age and the credit reading of the 55 together are not compared (forks F7 and F9).** A person certified prematurely aged who is under 55 on the attained age on both ways of counting, and who would be 55 with the credit only on the calendar count, gets the plain refusal; the answer says nothing of the two readings (open question 10).
- **The wrappers of the age of 55 (F7) and of how the age is counted (F9) do not look inside the answers they compare.** An answer that names another fork on one reading counts there as a grant, so that a reading can be hidden: a woman born on 29 February 1980 who claims on 2041-02-28, first insured on 2009-06-01 with 4,650 days, gets the plain refusal, though on the calendar count the answer names F12; a woman born on 29 February 1972 who claims on 2033-02-28, an Article 4(1)(a) insured first insured on 2008-04-30 with 24 years and 5,000 days, gets the plain "not decided" of the day, though on the calendar count the answer names F11 with the grant of item (b), and one day later, when both counts give 61, the answer names F11 (R5; measured 2026-12-23 on main 1.7.119 and the unstable prerelease; a test row records each).
  Counting those answers there would also change the contributor's boundary case of F7 and F9 together (open question 23).
- **The wrappers of the commencement (F10), of Temporary Articles 4 and 9 (F15, F16) and of the first 100 days (F12) do not look inside the answers of F1, F2 and F8.** An answer of one of those forks counts there as a grant, so that a reading can be hidden (R5; measured 2026-12-23 and, for the commencement, 2026-12-24, on main 1.7.119 and the unstable prerelease; each case has a test row and a comment).
  The commencement: four persons of F10 first insured in October 2008 (a woman of 61 with the facts of Temporary Article 9, fifth paragraph, item (a); a woman of 56 found prematurely aged, without a loss of work capacity and with one of 55%; an Article 4(1)(b) insured of 56 with a loss of 55%).
  A fifth, a woman of 52 with a loss of 55% and 20 years of underground work, has a plain grant because the grant of paragraph 6 does not name the commencement (F10).
  Temporary Article 9: an Article 4(1)(a) insured of 56 first insured on 2007-01-01, found prematurely aged, with 5,400 days and 27 calendar years and 0 years worked in the facts of item (a), has the plain grant of the paragraph and F16 is not named, though on the years worked the paragraph does not reach her; with 5,000 days a woman of 61 first insured on 2008-07-01 with the same years has the answer that names F16 (F16).
  Temporary Article 4: an Article 4(1)(c) insured of 56 first insured on 2007-01-01, found prematurely aged, with a disability from before first working and 5,400 days, has the answer of F8 and F15 is not named, though if the paragraph does not replace paragraph 4, paragraph 4 is open to her (F15).
  Looking inside those answers would name the commencement for people who have the pension on every reading (F10); counting the answers of F1 and F2 in the wrappers of Temporary Articles 4 and 9 and of the first 100 days as not granted on every reading changes no assertion, and counting those of F8 as well changes six old assertions and the row of F16 that records the limit (R5).
  A limit chosen by us (assumed, not ruled; decided by Claude 2026-12-23, pending Meng's review; open question 23).
- **Article 28(7) keeps its 5,400 days beside item (b) of Temporary Article 6, seventh paragraph (F1).** A woman of 56 certified prematurely aged with the days of item (b) and fewer than 5,400 is "not yet eligible"; whether the days of item (b) lower the days of Article 28(7) is not decided by the words (assumed, not ruled; open question 24).
- **A later Article 4(1)(a) entrant who reports a disability or a loss of 40% or more is still "not decided" on refusal (R6).** The schedules of Temporary Article 6, seventh paragraph, now end at their caps (reading A of F12), but this answer was kept as it was, whatever the first insured date: a woman born 1980-01-01 first insured on 2025-01-01 with 900 days, 3 years and a disability from before first working, claiming on 2035-06-01, gets "not decided" (measured 2026-12-23 on main 1.7.119 and the unstable prerelease).
  Whether it should stop at the caps is for a Turkish lawyer (open question 9).
- **The routes read the Law's words and not the circulars.** The contributor cites circulars and a regulation for several points; we have not read them, and the routes follow the words of the articles as we read them (section "Routes of the temporary articles").
- **The premium days in the underground work of Temporary Article 9, fifth paragraph, item (a), are not checked against the total.** The seat takes `premium days in that underground work` and `total premium days` as two inputs and does not refuse the first being more than the second.
- **One category per person.** The routes turn on the category (`branch`); a person insured under two has one answer for the category the caller gives (question 20).
- **A lower bound, not a date, for first insurance (R4).** The seat refuses TRUE with a first insured date before the day the Law was accepted, and does not refuse any later date; the caller's answer is consulted for that refusal only.
- **Temporary Article 7, ninth paragraph, is read from the page and is not deposited.** The rule rests on one sentence of that paragraph (read on 2026-12-22 and 2026-12-23); Temporary Articles 4, 6 (seventh paragraph), 7, 9 and 10 were read on the official page and are not deposited, and Article 108 was read on the Gazette page of 8 May 2008 only (F10); seven routes are encoded and the provisions that were read and not encoded are listed in the section "Routes of the temporary articles", so what governs a person first insured before 2008-05-01 is encoded only as far as those routes go.
  A person first insured from that day who is under another provision as well has the grant of paragraph 2 or 3 where the person meets one of them; where the person meets neither and reports a disability, a work-capacity loss of 40% or more or underground work, the answer is "not decided" in place of a refusal (R6); a person under such a provision who reports none of the three is answered on paragraphs 2 and 3 only.

## Checks

- **What was run.** `l4 run` on every module with two builds: `main` 1.7.119 (`1.7.119 (main, 48f25ea, 2026-12-20)`) and the unstable prerelease of 2026-12-18 (prints `dev`); on 2026-12-24 also the unstable prerelease of 2026-12-23 (`unstable-20261223-3428b30`), with the same result; then `check.sh` with `main` 1.7.119 (last run on 2026-12-23, before the changes of 2026-12-24; the CI check on the pull request runs it again): 65 quote lines, 6 modules, and exactly two FAIL lines, about the installed build number (119, the newest main release being 122) and the target of `encoding.json` (`l4-ide-build-122`, the check being with build 119).
- **Result.** 6 modules; 0 errors; 899 assertions satisfied (22 in `tr-5510-tests.l4`, 321 in `tr-5510-tests-review.l4`, 556 in `tr-5510-tests-temporary-articles.l4`), 0 failed, 0 refused, 0 warnings, on `main` 1.7.119 and the unstable prerelease of 2026-12-23 (2026-12-24). The contributor's commit had 4 modules and 21 assertions, the tree after the first review had 186, and the tree before the routes 336 (21 and 315).
- **Answers.** With every `#ASSERT` of the three test files run as an `#EVAL` of its left side, the 22, 321 and 466 answers of the tree of entry 74 are identical on `main` 1.7.119 and the unstable prerelease of 2026-12-18 (compared 2026-12-23); the later rows are satisfied on both of them and on the unstable prerelease of 2026-12-23.
- **Source references.** `check.sh` reads the quotation under each `src:` locator against the deposit: 65 quote lines, no failure about them (last run on 2026-12-23, before the changes of 2026-12-24). The routes of the temporary articles have no `src:` locator, because their text is not deposited; their `@ref` lines name the article and this file.
- **Not run:** `jl4-service` or the website form: how the new constructors are shown there is not known.

## Open questions

For a Turkish social-security lawyer, in rough order of weight.

1. **Provisions that are not in the deposit.**
   Only Article 28 and Temporary Article 95 are deposited.
   For the other provisions of the Law that touch the age, days or premium conditions of Article 28, the section "What the official page shows" says what a checker read on the official page on 2026-12-22: the seventh paragraph of Temporary Article 6 (item (b) only) and Temporary Articles 7, 10, 2, 4 and 103; on 2026-12-23 Temporary Articles 4, 6 (seventh paragraph), 7, 9 and 10 were then read in full.
   Of them the ninth paragraph of Temporary Article 7 is encoded (paragraphs 2 and 3 of Article 28 reach a person first insured after 30/4/2008: R4), and since 2026-12-23 so are the routes T1 to T7 (Temporary Article 6, seventh paragraph, items (b) to (e); Temporary Articles 4, 9 and 10).
   Temporary Articles 4, 7, 9 and 10 may apply to persons the seat answers; the same section, part (d), says what the encoding answers for them.
   The checker did not read the other temporary articles in full, nor the supplementary (Ek) articles, so a provision that bears on Article 28 may be missing.
   Article 108 was read on the Gazette page of 8 May 2008 only, not in the consolidated text (F10); Temporary Articles 4, 6 (seventh paragraph), 7, 9 and 10 were read in full on 2026-12-23, and seven routes are encoded from them (section "Routes of the temporary articles", which lists what was read and not encoded).
   Until a Turkish lawyer has read the provisions that bear on Article 28, the answers for the persons they govern may be incomplete or wrong in either direction.
   For a person first insured before 2008-05-01, with TRUE or with FALSE, an answer that rests on paragraph 2, 3 or 6 is "not decided" (R3, R4, F8) unless the facts meet a route of the temporary articles (T1 to T7); for a person first insured from 2008-05-01 on the answer is the ordinary one except in the cases of R6 and the routes; everyone else gets the ordinary answer.
2. **Who is "first insured under this Law" (R4).** The answer no longer depends on the caller's yes or no (answered by the contributor's comment on pull request #181: the date should control). For a first insured date from 2008-05-01: Temporary Article 7, ninth paragraph, applies paragraphs 2 and 3 to those first insured under five earlier laws after 30/4/2008 (the section "What the official page shows", part (c)), and Article 28 as a whole applies from 2008-10-01 (F10, R6).
   For an earlier date the answer is "not decided" on paragraphs 2, 3 and 6 with TRUE and with FALSE; what would make it computable is what governs a person first insured before 2008-05-01, which is in Temporary Articles 4, 6, 9 and 10 (read on 2026-12-23, and encoded as the routes T1 to T7 as far as their words go) and in others that were not read.
   Two points for the contributor and a Turkish lawyer: whether a person first insured under this Law itself before 2008-05-01 can exist (the seat does not refuse TRUE from 2006-05-31 on, and answers as for FALSE), and whether paragraph 9 of Temporary Article 7 reaches a person first insured under another law than the five it names.
3. **F1 to F9 above.** In particular F1 (5,400 days from a circular that is not deposited, or the days of paragraph 2) and F2 (which days fix the age band of Article 28(3)).
4. **The Temporary Article 6 notice (replaced by the schedule on 2026-12-23: T3).**
   The encoding answered an Article 4(1)(a) insured first insured between 2008-05-01 and 2015-12-31 with 4,600 to 5,399 days with a notice that the encoding did not decide the person; since 2026-12-23 it gives the grant of item (b) with the days of the schedule (T3; change 44).
   The questions it held are now these: the first day, 30 April 2008 (F11, question 15); the first addition of 100 days and whose year counts (F12, question 14); and items (c) to (e) of the same paragraph, which are encoded (T1 and T2).
   The contributor's statements about them (the table of Circular 2018/38, and the placing of 30 April 2008) are recorded in part (b), F11 and F12; we have not read the circular.
5a. **The other points of the contributor's comment on pull request #128, not taken up here.**
   The comment says the following, and none of it was changed in this pull request.
   For each point the reason is that we have not read what the comment cites for it (the circulars and the Regulation; the temporary articles that the comment names were read on the official page on 2026-12-23), so we do not know whether it is right, and we ask the contributor whether to make the change.
   - **F2, and the name of the input `date the days required by Article 28(3) were completed`.**
     The comment says that Circular 2018/38 supports the default of F2 for Article 4(1)(a) entrants and leaves it open for 4(1)(b) and (c), and that the name of the input should not fix the number of days.
     Done on 2026-12-23: the input, which was named after the date of the 5,400th day, is renamed, and its description says that it is the date on which the days that Article 28(3) asks of this person were completed (5,400, or the lower figure of item (b) of Temporary Article 6, seventh paragraph), because the schedule of item (b) made the number vary; the two readings of F2 are as before.
     Not changed: the circular has not been read, so whether F2 should be settled for 4(1)(a), (b) and (c) as the comment says is still a question for the contributor.
   - **F4, the description of the care-days input.**
     The comment says that the description should not suggest that the need for care must still exist on the claim date.
     Not changed: section 2.2.4 of the circular and the Institution's guidance have not been read, and we ask whether to change the description.
   - **F8, the table for people first insured before October 2008, and "not decided" (answered by the contributor's comment on pull request #181, and done in R6).**
     The comment gives a table of what paragraphs 4, 5 and 7 give each category of person first insured before October 2008, and three examples whose answers, it says, are wrong in both directions.
     Done on 2026-12-23: the rows of the table that rest on the Law's words are encoded as the routes T1 to T7 (items (c) to (e) of Temporary Article 6, Articles 14 and 15 of Law No. 7538 as far as the garbled Gazette copy allows, and Temporary Articles 4, 9 and 10 were read); the section "Routes of the temporary articles" lists what we added to the table.
     Not encoded: the rows for Article 28(7) and for an Article 4(1)(b) insured, which rest on Circular 2025/4 and section 2.2.1 of the consolidated circular, and we have not read them.
     The comment suggested that "not decided" would be the safer answer for these groups until the rules are encoded, and we asked whether to make that change.
     The contributor's comment on pull request #181 answers yes, for a person first insured from May to September 2008 and for a later Article 4(1)(a) insured; R6 and change 36 say what was done.
     Their three examples now (measured on 2026-12-23 on main 1.7.119 and on the unstable prerelease, for a woman born on 1 January 1980 whose claim date is 1 June 2035; the first two gave "not decided" and the third the grant that may not reach a person first insured before this Law until the routes were added):
     - a person under Article 4(1)(a) first insured on 1 October 2008, with 17 years, 3,700 days and a qualifying disability from before entry: the grant of Article 28(4) with the days of item (c) of Temporary Article 6, seventh paragraph (15 years, 3,700 days: T2), with TRUE and with FALSE;
     - the same person with a loss of work capacity of 55% instead: the grant of Article 28(5) with the days of item (d) (16 years, 3,700 days: T1), with TRUE and with FALSE;
     - a Law No. 5434 participant under Article 4(1)(c), first insured on 1 January 1990 (the comment gives no date), with a loss of 55%, 17 years and 4,320 days: with FALSE the answer that names the two readings of Temporary Article 4, seventh paragraph (it replaces paragraph 5, "not decided", or adds a route, the grant that may not reach a person first insured before this Law: F15); with TRUE invalid input, because a person first insured before the Law was accepted cannot have been first insured under it (R4).
   - **A certified band for the loss of work capacity (question 8).**
     The comment says that Article 4 of the Regulation on the Determination of Invalidity and Loss of Work Capacity defines the 40-49% and 50-59% bands as "mild" and "moderate" loss, and that it would ask for the certified band, or flag a value such as 49.5 or 59.5 for checking and not answer "not yet eligible".
     Not changed: the Regulation has not been read here, and we ask whether to change the input.
   - **Mining: when the person first began underground work.**
     The comment says that the test is when the person first began underground work: Article 28(6) covers those who began after the start of October 2008, and Temporary Article 9 has separate rules for earlier miners.
     The encoding asks only for the years of underground work and no start date, so it cannot tell the two groups apart.
     Not changed: Temporary Article 9 was read on 2026-12-23 (T7, F16); whether to add a start date, so that Article 28(6) reaches only those who began after October 2008, is open (question 18).
   - **Temporary Article 95: the date of release, and the start of insurance.**
     The comment says that in Example 2 of Circular 2023/13 a Law No. 5434 participant who petitioned on 1 March 2023 and was released from service on 16 March 2023 receives the pension without an age condition, so that for this group the date of release should be tested; and that the input should ask for the legally effective start of insurance, because some purchases of service move the start back and others do not (purchased military service does not, for a Law No. 5434 participant).
     The encoding answers "ineligible" for a claim date of 2023-03-01 (the petition) and "eligible" for 2023-03-16 (the release), so the date entered decides; the seat does not ask for the date of release.
     Not changed: the circular has not been read, and we ask whether to change the inputs.
   - **Points recorded where they belong.**
     The comment's statements on the numbering of the paragraph of Temporary Article 4, on items (c) to (e) of Temporary Article 6, seventh paragraph, on the repeal of the second paragraph of Temporary Article 95 by Law No. 7524, and on the circulars' confirmation of F4, F5 and F6 are recorded as the contributor's in part (b), part (c), the coverage table and the fork register; they change no answer.
   - **Two choices of ours, put to the contributor and both answered by the contributor's comment on pull request #181.**
     A difference of exactly 30 days between the date of birth and the claim date (born on the 1st, claim date the 31st) is counted as 29 (R2): assumed, not ruled; the comment says to keep the cap as an explicit assumption and gives its reasons (R2, F9), which are the contributor's statement and have not been checked here.
     The input `first insured under this Law` is kept, and consulted only to refuse TRUE with a first insured date before 2006-05-31 (R4): answered by the contributor's comment on pull request #181 ("keeping the input for backwards compatibility is fine, but the date should control"), and done in change 37.
5. **The 29 February birth and the 30-day month (R2, F9).** No deposited text says how a person born on 29 February reaches an age, how an age is counted in months and days, or how many days a month has when a credit is taken off an age; the circular that the contributor cites for the subtraction has not been read for this encoding.
   A difference of exactly 30 days counted as 29 is our choice (assumed, not ruled), kept as an explicit assumption at the contributor's request (R2).
   For a person born on 29 February, the passage of section 3.1 of the circular that the contributor cites (the comment on pull request #181, not read here) agrees with the default on the verdict of 28 February and is not what the answer says: question 11.
6. **Article 28(9) as one input.** The three kinds of insured person have three different steps (leaving work, a declaration, an approval); the encoding takes one yes or no for all of them.
7. **The name of the credit input.** `qualifying post-2008 care-period premium days` carries the contributor's "2008"; the deposit says "after this Law came into force" and gives no year.
8. **A work-capacity loss that is not a whole percentage.** Article 28(5) names "% 50 ilâ %59" and "% 40 ilâ %49" (lines 37 and 39), and the encoding takes any number: a loss of 59.5% or 49.5% is on neither route and is answered "not yet eligible" with no notice (measured 2026-12-22 on main 1.7.119: 59.5 and 49.5 refused, 59, 50 and 49 granted). The words give whole percentages, so the question is whether a finding can be anything else.
9. **The transitional groups (R6).** Four points are for the contributor and a Turkish lawyer; none was changed beyond R6.
   - **Where the graduated schedule of Temporary Article 6(7) ends.** The encoding gives "not decided" in place of a refusal for every later Article 4(1)(a) insured who reports a disability from before first working or a loss of 40% or more, whatever the first insured date; it did not know where the schedule ends, and the schedules are now encoded and end at their caps (reading A of F12: 2011 for item (c), 2014 for item (e), 2015 for item (d), 2016 for item (b)), but the "not decided" was kept as it was (assumed, not ruled).
     We ask: should the "not decided" stop at the first insured dates after the caps, for the three facts?
   - **A later Article 4(1)(a) insured who reports none of the facts.** The comment says that "not decided" on refusal is the safest course for later Article 4(1)(a) entrants; R6 reads "refusal" as a refusal of a person who reports a disability from before first working or a loss of 40% or more (the facts items (c) to (e) of Temporary Article 6, seventh paragraph, are for), and keeps the other refusals, for example that of a woman of 59 first insured in 2010 with 7,000 days.
     We ask whether every refusal of such a person should be "not decided".
   - **Underground work of a later entrant.** From 2008-10-01 paragraph 6 is read as written, and a refusal of an insured person who reports underground work stays a refusal; the comment names no table for these entrants.
   - **An Article 4(1)(b) or (c) insured first insured from 2008-10-01.** The comment puts the graduated schedule with the Article 4(1)(a) insured, so these entrants keep the refusal; for a person first insured from May to September 2008 all three branches are "not decided" where they report one of the three facts.
10. **The calendar count of the age and the credit reading of the 55 together (forks F7 and F9; open item of 2026-12-23).**
   The contributor's comment on pull request #181 says that for a woman born 1980-07-25 who claims on 2035-04-18 with 5,400 days, 384 qualifying care days and a finding of premature ageing, the age is 19,703 days field by field and 19,704 by the calendar, so that combining the alternative readings of F7 and F9 flips the verdict, and that the answer is a plain "not yet eligible".
   The arithmetic is right (the test section on the two forks together): with the credit of 96 days she is 19,799 days old field by field, one day short of 55 years, and exactly 55 years (19,800 days) by the calendar, and the attained age is under 55 either way.
   The encoding answers a plain "not yet eligible" (limits 58, 7,200 and 61) because F9 compares the verdicts of the two ways of counting, each on the default reading of F7, and both refuse; the grant of the credit reading of F7 with the calendar count is not looked at.
   One day later, on 2035-04-19, the answer does name a reading (F7), because the credit reading then grants on both ways of counting.
   What the answer should say for the first day is for the contributor and a Turkish lawyer; we have not chosen a shape for it, and nothing in this encoding has been changed.
   We ask: should the answer for this woman say that the verdict depends on a reading, and if so which readings does it name?
11. **The birth on 29 February and the pension start (R2, F9; open item of 2026-12-23).**
   The contributor's comment on pull request #181 says that section 3.1 of Circular 2018/38 expressly addresses private-sector employees born on 29 February who apply on 28 February in a non-leap year, and states that the pension starts on 1 March if the other conditions are met (we have not read the circular).
   For a woman born 1980-02-29, an Article 4(1)(a) employee with 7,200 days, who claims on 2038-02-28, the encoding answers the constructor `the answer depends on a reading that the text does not settle`: "not yet eligible" on the default reading (57 years, 11 months and 29 days) and "eligible" on the other (the real days); it answers "eligible" on 2038-03-01.
   The default agrees with the passage as the contributor gives it for 28 February; the other reading is the one the passage, so given, does not support for this group, and the encoding has no pension start date to say that the pension starts on 1 March.
   We ask the contributor: for a person born on 29 February in the group the passage names, should the answer on 28 February be the plain "not yet eligible", and what should the answer say about 1 March for another branch of insurance (the passage, as given, is about private-sector employees)?
12. **The day of commencement (F10; the contributor's comment on pull request #194 speaks to it).**
   Article 108, as replaced by Law No. 5754 Article 74, puts the provisions that it does not name into force "at the beginning of October 2008" and names no day (read on the Gazette page of 8 May 2008, not deposited): is that 1 October for every person, or 15 October for some of them (Article 3(14), as the contributor's comment on pull request #194 says; not read by us)?
   If it is 1 October for everyone, the answers that name the two readings of the commencement (for a first insured date, or a claim date, from 2008-10-01 to 2008-10-30) become plain.
   Has a later law changed Article 108?
13. **Law No. 7538, Articles 14 and 15 (F13; the contributor's comment on pull request #194 speaks to it).**
   Do the new figures of items (d)(1) and (e)(1) of Temporary Article 6, seventh paragraph, apply to claims made from 2025-01-15, or to rights that arose from that day?
   Before that day the items were for those first insured from the commencement of the Law (Law No. 5754, Article 69, read on the Gazette page of 8 May 2008, not deposited): what days did a person first insured earlier need for a claim before 2025-01-15?
14. **The schedules of items (b) to (e) (F12; the contributor's comment on pull request #194 speaks to it).**
   Is the first addition of 100 days on 1/1/2009, and is the figure fixed by the year of first insurance and not by the year of the claim?
   The contributor says that a circular prints the schedule of item (b) as the encoding has it; is it the same for items (c) to (e)?
15. **The day 2008-04-30 (F11; the contributor's comment on pull request #194 speaks to it).**
   The contributor says that a circular places 30 April 2008 with the earlier arrangements, and the words of item (b)(1) say "between 30/4/2008 and 31/12/2008", and those of Temporary Article 9, first paragraph, "up to 30/4/2008": which holds for a person first insured that day?
   What governs such a person under paragraphs 2 and 3 of Article 28?
16. **Temporary Article 10, first paragraph (F14; the contributor's comment on pull request #194 speaks to it).**
   The disability of the article (Article 53 of Law No. 506) is not the same fact as that of Article 28(4) (Article 25(2) of this Law), as the contributor's comment on pull request #194 says: which input should ask for it, and for the bar to the invalidity pension that follows from it?
   Does Article 28(4) itself reach an Article 4(1)(a) insured first insured before the commencement, who now has that grant with 3,960 days (F8)?
   Does "whatever the age" leave a part for the age in counting the 15 years, since the insured period normally starts at the age of 18 (Article 38(2), not read)?
17. **Temporary Article 4, seventh paragraph (F15; the contributor's comment on pull request #194 speaks to it).**
   Does it replace paragraphs 4 and 5 of Article 28 for the person, or add a route?
   Must the person be insured under Article 4(1)(c) on the claim date for the second sentence (a loss found after starting work) as for the first?
   What of a disability of 40% or more that existed before starting work but was shown by no report and is not congenital?
   Which input should ask whether the person started work under Law No. 5434 before the commencement, which a first insured date before it does not show (the contributor's comment on pull request #194)?
18. **Temporary Article 9, fifth paragraph, item (a) (F16; the contributor's comment on pull request #194 speaks to it).**
   Are the 20 years calendar years since the work began, or years worked?
   Must the underground work, and not only the insurance, have begun before the commencement (T7; the contributor's comment on pull request #194 says that a circular asks both)?
   What breaks "continuous"?
   Does the quarter that the sixth paragraph adds count toward the 5,000 days (we think not: it is added to the total)?
   Is the person's work in the mine the caller's statement, or does the Ministry's list have a date?
19. **Temporary Article 9, first paragraph (T4; the contributor's comment on pull request #194 speaks to it).**
   Are both ends of the range, 8/9/1999 and 30/4/2008, in it?
   The contributor's comment on pull request #194 says that the last day is and that the first is not, on Circular 2018/38 (PDF pp. 58 and 64), which we have not read; the encoding keeps both days.
   Does the credit of Article 28(8) lower the age of 58 and 60?
20. **A person who is insured under more than one category (all routes; the contributor's comment on pull request #194 speaks to it).**
   The routes turn on the category under which the pension is granted (Temporary Article 6, seventh paragraph), on being within an item (Temporary Articles 9 and 10) and on the category on the claim date (Temporary Article 4, seventh paragraph); the encoding has one `branch` input.
   Which category counts for a person who has been insured under two?
21. **Which of the provisions read and not encoded matter (the contributor's comment on pull request #194 speaks to it).**
   The section "Routes of the temporary articles" lists them ("Read and not encoded").
   Which of them can give a pension that the encoding now refuses or leaves "not decided"?
   In particular: the paragraph of Temporary Article 4 on 25 service years of those retired for lack of a post; items (b) and (c) of Temporary Article 9, fifth paragraph; the second to fourth paragraphs of Temporary Article 9; and the third paragraph of Temporary Article 10 as changed by Law No. 7538.
22. **"Insured under Law No. 506" and "started work under Law No. 5434" (T7 and T6; the contributor's comment on pull request #194 speaks to it).**
   The encoding takes an Article 4(1)(a) insured with a first insured date before the commencement as insured under Law No. 506 (assumed, not ruled); it did the same for an Article 4(1)(c) insured and Law No. 5434 until 2026-12-24, and now answers "not decided" for want of an input (T6).
   Is that right for a person who was under another old law (Law No. 1479 or Law No. 2925) or who changed from one to another, and is there a date that the paragraph asks for?
23. **What the wrappers of F7, F9 and the commencement hide (the contributor's comment on pull request #194 speaks to it for F7 and F9 and for the answers of F1, F2 and F8, and does not name the commencement).**
   The wrappers of the age of 55 (F7), of how the age is counted (F9) and of the commencement (F10) compare whether the first reading of each answer grants and do not look inside it; those of Temporary Articles 4 and 9 (F15, F16) and of the first 100 days (F12) look inside an answer that names a reading (they compare whether it grants on some reading and on every reading) but count a single answer of F1, F2 or F8 as a grant on every reading.
   Should they look inside, or count those answers as not granted on every reading?
   For the commencement it would name the reading for people who have the pension on every reading, and not looking inside it hides the reading for four persons of F10, first insured in October 2008.
   For Temporary Articles 4 and 9 it hides F15 and F16 in the cases of the limits; counting the answers of F1 and F2 there as not granted on every reading changes no assertion, and counting those of F8 as well changes six old assertions and the row of F16 that records the limit.
   For F7 and F9 it would change the contributor's boundary case (question 10) from the plain refusal that the comment says it gets to an answer that names a reading, and it would name a reading for a woman born on 29 February 1980 who claims on 2041-02-28 and is first insured on 2009-06-01 with 4,650 days (R5).
24. **Article 28(7) and item (b) of Temporary Article 6, seventh paragraph (F1; the contributor's comment on pull request #194 speaks to it).**
   Do "the other conditions" of Article 28(7) follow item (b), which lowers the 5,400 days of Article 28(3) to 4,600 and up for a person first insured from 2008-05-01, or do they stay 5,400 days?
   The contributor quotes a circular for "En az 5400 gün" (not read), which supports 5,400, and the encoding keeps it (assumed, not ruled).
   Which is right for a woman of 56 certified prematurely aged who has the days of item (b)?
