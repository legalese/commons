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

## Method

- **Sources.** The contributor deposited the consolidated text of Article 28 and Temporary Article 95 of Law No. 5510 from Mevzuat Bilgi Sistemi (`../../registers/source-bundle/tr-5510-tr.txt`, 78 lines) and a companion extract of Law No. 7438, which inserted Temporary Article 95 (`tr-5510-historical-tr.txt`, 6 lines).
  Line numbers (`src:N`) in this file and in the L4 are lines of those files.
  The recorded `sha256`, byte and line counts of both files match the files (checked 2026-12-22).
  Lines 1, 2, 4 and 67 of the main file are headings and header lines, not paragraphs of the article.
  The deposit has no paragraph numbers except in cross-references that fix the second paragraph of Article 28 (lines 9, 25, 41-42, 45); the other numbers are counted from the layout of the lines and agree with the contributor's citations (28(8), 28(9), 28(10)).
- **Structure (the contributor's).** A domain module of nouns, one rules module, one seat (the insured worker) and a tests module.
  Each rule carries an `@ref` with a `src:` locator and the quoted lines, checked by `srcrefs.py`.
- **How the review worked.** Read every file against the deposit; ran every module on `main` 1.7.119 and on the unstable prerelease of 2026-12-18; for each point, wrote the test from the words of the article first and kept the failing run; then made the smallest change, in its own commit.
  Tests added on review are in `tr-5510-tests-review.l4`; a contributor's test was edited only where the fix changed what it must call or what it asserted as settled, and each edit is listed below.
- **Dialect.** The target is `main` (`encoding.json`): the files read the same on `main` 1.7.119 and on the unstable builds, and use no `REFUSE`.

## Scope

**Encoded:** the paragraphs that the coverage table marks `encoded`.
That is Article 28(2) to (10) as the conditions of the old-age pension of an insured person first insured under this Law (the age limits and their 2036-2048 phase-in, the day counts, the disability, work-capacity-loss, mining and early-ageing routes, the credit of the woman with a severely disabled child, the written claim and the self-employed insured's debt), and Temporary Article 95(1) (the age waiver of Law No. 7438).
The first insured date decides, and the caller's answer to "first insured under this Law" does not (R4).
For a person first insured before 2008-05-01, whether the caller says TRUE or FALSE, an answer that rests on paragraph 2, 3 or 6 is "not decided", and a grant under paragraph 4, 5 or 7 is kept with the reading named (R3, R4, F8); from 2008-05-01 the answer is that of Temporary Article 7, ninth paragraph, and of R6.
From 2008-05-01 to 2008-09-30 a person who meets paragraph 2 or 3 has that grant, plain, whatever else the person reports; only a person who meets neither is looked at for the other routes: a grant under paragraph 4, 5 or 7 names the reading, paragraph 6 is "not decided", and a refusal of a person who reports a disability from before first working, a work-capacity loss of 40% or more or underground work is "not decided"; the notice of Temporary Article 6 is given as before (R6).
From 2008-10-01, the date the contributor gives for the commencement of Article 28 (Article 108 has not been read), Article 28 applies as a whole, except that a refusal of an Article 4(1)(a) insured who reports a disability or a work-capacity loss of 40% or more is "not decided" (R6).
No benefit amount is computed.

**Not encoded:** the lump-sum payment of Article 28(1)(b); the control examination and the regulation named in Article 28(5) and (11); the paragraph of Temporary Article 95 that the deposit marks repealed; the provisions that govern an insured person first insured under an earlier regime; provisions that are not in the deposit (see Open questions); and every article of the Law other than the two deposited.

## Seat

**The insured person claiming an old-age pension (`tr-5510-seat.l4`).**
One question, `check pension eligibility under Law 5510`, answers three things from one set of facts: the Article 28 answer (with the Article 28(8) credit wired in), the Temporary Article 95 answer, and the Article 28(8) credit on its own.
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
| 28(2), opening words | 9-10 | encoded | "İlk defa bu Kanuna göre sigortalı sayılanlara": the input `first insured under this Law`, which does not decide: for anyone first insured from 2008-05-01, paragraphs 2 and 3 apply whatever the input says (Temporary Article 7, ninth paragraph; R4), and from 2008-10-01 the rest of Article 28 does too (R6; 2008-10-01 is the contributor's date); for a person first insured earlier, with TRUE or with FALSE, an answer that rests on paragraph 2, 3 or 6 is "not decided" (R3, R4). TRUE with a first insured date before 2006-05-31, the day the Law was accepted (line 2), is refused as invalid input (R4). |
| 28(2)(a) | 11-14 | encoded | 58 (woman) or 60 (man) completed, and 9,000 days; 7,200 days for a person insured under Article 4(1)(a). The age is counted from the date of birth on the claim date, by subtraction field by field (R1, R2, F9). |
| 28(2)(b) | 15-24 | encoded | The seven age bands by the date the days of (a) were completed, and the last sentence that the limits of that date apply. The date is an input; F2 is about which days. |
| 28(3) | 25-27 | encoded | The age limits of paragraph 2 plus three years, never above 65, with 5,400 days. It changes paragraph 2's limits, so it reaches the people paragraph 2 reaches (R3). Fork F2. |
| 28(4) | 28-32 | encoded | Two conditions on the person, then 15 years insured and 3,960 days, no age. Kept, with the reading named (F8), for a person first insured before this Law and for one first insured from 2008-05-01 to 2008-09-30 (R6). The two conditions: an illness or disability, before first working, of the degree that Article 25(2) counts as invalid; and, for that reason, unable to draw the invalidity pension ("ve bu nedenle malûllük aylığından yararlanamayan", lines 29-30). Article 25 is not deposited, so both are one yes or no input, `pre-entry severe disability`, which the caller gives only if both hold (the contributor's input asked only for the first). |
| 28(5), opening words | 33-35 | encoded | The percentage of loss of working capacity found by the Board is an input; the reports and the Board are not modelled. |
| 28(5)(a) | 37-38 | encoded | 50% to 59%: 16 years insured and 4,320 days. Kept, with the reading named (F8), for a person first insured before this Law and for one first insured from 2008-05-01 to 2008-09-30 (R6). |
| 28(5)(b) | 39-40 | encoded | 40% to 49%: 18 years insured and 4,680 days. Kept, with the reading named (F8), for a person first insured before this Law and for one first insured from 2008-05-01 to 2008-09-30 (R6). |
| 28(5), closing words | 41-42 | encoded | The age conditions of paragraph 2(a) are not required on these two routes. |
| 28(5), last sentence | 42-43 | out-of-scope | Control examination under Article 94, which is not deposited; no output depends on it. |
| 28(6) | 44-46 | encoded | 20 years in underground mining work: the age of paragraph 2 is 50. The text changes the age only, so the days of paragraph 2 are still needed (the contributor's reading, which is kept). It changes paragraph 2's age, so it reaches the people paragraph 2 reaches (R3); for a person first insured from 2008-05-01 to 2008-09-30 who meets neither paragraph 2 nor paragraph 3 a grant of paragraph 6 is "not decided", unless the person is certified prematurely aged and 55 (R6). The contributor's comment on pull request #128 says that the test is when the person first began underground work: Article 28(6) covers those who began after the start of October 2008, and Temporary Article 9 has separate rules for earlier miners. The encoding asks only for the years of underground work and no start date, so it cannot tell the two groups apart; Temporary Article 9 has not been read here (question 5a). |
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
By the checker's count of the page's paragraphs it has 8, and the paragraph that the notice of this encoding is about is the 7th.
Its opening and its item (b) read:

> Aylık bağlama şartları bakımından bu Kanunun 4 üncü maddesinin birinci fıkrasının (a) bendi kapsamında sigortalı sayılarak aylık bağlanacaklar için;
> b) (Değişik: 17/4/2008-5754/69 md.) 28 inci maddenin üçüncü fıkrasında belirtilen 5400 günlük süre ilk defa;
> 1) 30/4/2008 tarihi ile 31/12/2008 tarihleri arasında sigortalı sayılanlar için 4600 gün olarak,
> 2) 1/1/2009 tarihinden itibaren sigortalı sayılanlar için ise her takvim yılı başında 4600 güne 100 gün eklenmek suretiyle 5400 günü geçmemek üzere,

As this review reads it (not a lawyer's translation): for those to be given a pension as insured within Article 4(1)(a), the 5,400-day period of the third paragraph of Article 28 applies as 4,600 days to those counted as insured between 30/4/2008 and 31/12/2008, and, to those counted as insured from 1/1/2009, as 4,600 days with 100 days added at the start of each calendar year, not above 5,400.
The paragraph goes on with items (c) to (e), which the checker did not quote and which, by its account, do the same for the 3,960-, 4,320- and 4,680-day periods of the fourth and fifth paragraphs of Article 28; the encoding applies none of them.
The contributor's comment on pull request #128 says what items (c) to (e) give a person first insured under Article 4(1)(a) from October 2008: a graduated schedule that starts at 3,700 days for Article 28(4), 3,700 days for 28(5)(a) and 4,100 days for 28(5)(b), and rises by 100 days each year to the ordinary figures.
We have not read items (c) to (e); the comment says that without them the answers can be wrong in both directions.

What the page prints, and what it does not:

- **Printed:** the dates 30/4/2008 and 31/12/2008 as the two limits of item (b)(1) ("tarihi ile ... tarihleri arasında", between), without saying whether the two dates themselves are included; 4,600 days for that cohort; and, from 1/1/2009, 4,600 days plus 100 days at the start of each calendar year, "5400 günü geçmemek üzere" (not above 5,400).
- **Not printed:** 1 May 2008 ("1/5/2008" does not occur in the article); 31/12/2015 (it does not occur in Temporary Article 6); and 5,300 and 5,399 (neither number occurs anywhere on the page).
- **Arithmetic, not printed:** 100 days added at the start of each calendar year from 2009 reach 5,300 at the start of 2015 and 5,400 at the start of 2016, if the first addition is at 1 January 2009.
  The page does not say whether the first addition is at 1 January 2009.
  The end date 2015-12-31 and the figure 5,300 of the contributor's notice are this arithmetic, and so is the upper edge of the encoding's range, 5,399 days ("less than 5,400").
- **The contributor's statement about the circular's table (the circular has not been read here).**
  The contributor's comment on pull request #128 says that the table in Circular 2018/38 of the Social Security Institution prints the schedule: 4,600 days for 1 May to 31 December 2008, 4,700 for 2009, then 100 more each year up to 5,300 for 2015, and 5,400 from 2016.
  It adds that the end date 2015-12-31 and the figure 5,300 are therefore published by the Institution as well as derivable by arithmetic.
  So there are two statements, and this review has checked only the first: the figures are arithmetic from the Law's page (the bullet above), and the contributor says that the circular's table prints them.

### (c) Other provisions that touch the age, days or premium conditions of Article 28

The checker split the page into its 115 temporary articles and searched them for "28 inci" and for age and day-count wording; it read in full only the five below, and took the sentences it quotes from them as the page prints them.

- **Temporary Article 7** (marked 5754/68): "30/4/2008 tarihinden sonra 506, 1479, 5434, 2925 ve 2926 sayılı kanunlara göre ilk defa sigortalı veya iştirakçi olanlar hakkında bu Kanunun 28 inci maddesinin ikinci ve üçüncü fıkrası hükümleri uygulanır": paragraphs 2 and 3 of Article 28 apply to those first insured under the five named laws after 30/4/2008 ("sonra", after: the words do not include 30 April itself).
  The first sentence is "30/4/2008 tarihinden sonra" (after 30/4/2008), not "on or after": 30 April itself is left out and the group starts on 1 May 2008.
  The checker's sentence was read again on 2026-12-23 at `https://www.mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatTur=1&MevzuatNo=5510&MevzuatTertip=5` (the copy at the address above came back from the fetch tool with the Turkish letters replaced, and this one did not), through a fetch tool that gives quotations of at most 120 characters, and not from the legal-data-hunter connector, which was out of quota; the sentence took two quotations and agrees word for word with the checker's, and nothing is deposited.
  The paragraph is the ninth of ten on the page (the tenth, "Ek fıkra: 17/1/2012-6270/13 md.", is about the 2926 Law's Article 2 and the date 2/8/2003), and has a second sentence: "Geçici 2 nci maddenin birinci fıkrasının (b) bendinin son cümlesi hükmü bunlar hakkında uygulanmaz" (the last sentence of item (b) of the first paragraph of Temporary Article 2 does not apply to them).
  So "the last paragraph of Temporary Article 7" of the contributor's comment is the ninth paragraph for the text of 2008 and not the last one on today's page; how Article 108 names it was not read.
  Since 2026-12-23 the seat applies paragraphs 2 and 3 to every person first insured on or after 2008-05-01 (the first day after 30 April), whatever the caller says about this Law (R3, R4); a person first insured before that day is "not decided" on them, with TRUE and with FALSE.
  The contributor's comment on pull request #181 says that this paragraph extends only paragraphs 2 and 3 of Article 28, and not the whole article, to a person first insured between May and September 2008, and that Article 28 as a whole commences at the beginning of October 2008 (Article 108(1)(d)); we have not read Article 108.
  Since 2026-12-23 the seat gives such a person the grant of paragraph 2 or 3 where the person meets one of them, whatever else is reported; a person who meets neither has the notice of Temporary Article 6 as before, the reading named for a grant under paragraph 4, 5 or 7, and "not decided" for paragraph 6 and for a refusal of a person who reports a disability, a work-capacity loss of 40% or more or underground work (R6).
- **Temporary Article 10**: for persons within Article 4(1)(a) first insured before the Law came into force who had, before first working, an illness or impairment of the kind that would count as invalidity and cannot get an invalidity pension, an old-age pension "yaşları ne olursa olsun" (whatever their age) on at least fifteen years and "en az 3600 gün" of premiums; and, for persons whose old-age pension was granted while they used the disability tax reduction, "Bunlar hakkında 28 inci maddenin beşinci fıkrası ile 94 üncü madde hükümleri uygulanır" (the paragraph marked 7538/15), with a pension rate not lower than the rate calculated on 5,400 days.
  The encoding has no route of 3,600 days.
- **Temporary Article 2** (the paragraph marked 7538/12): for those who ask for a pension under the fifth paragraph of Article 28, the pension rate for service before the Law is set with the repealed Article 61(4) of Law 506 taken into account.
  It states no age, days or premium condition.
- **Temporary Article 4** (marked 5754/68, and the paragraph marked 7517/41): for persons who were under Law 5434 and now fall within Article 4(1)(c), an old-age pension on at least 5,400 days (with a health-board report of at least 40% disability from before starting work); and a pension "yaş şartı aranmaksızın" (with no age condition) on 25 service years for those retired for lack of a post.
  The contributor's comment on pull request #128 says that the paragraph of Temporary Article 4 that it cites for the 5,400 days with at least 40% disability before entry into service is the seventh paragraph in the current consolidated text, and that the implementing regulation still cites it as the sixth, its number before Law No. 7517 inserted a paragraph in 2024.
  We have not counted the paragraphs on the page or read the regulation; this is their statement.
- **Temporary Article 103** (marked 7517/42): refers to Temporary Articles 4 and 95; it concerns only the retirement bonus ("emekli ikramiyesi") and sets no age or days condition.

The checker did not read the other temporary articles in full, and did not read the supplementary (Ek) articles.
It read only the sentences that matched its search in Temporary Articles 17, 30, 39, 43, 44, 69 and 74: none of the sentences it read in 17, 30, 43, 44, 69 and 74 states an old-age condition of Article 28, and in 39 the sentences it read have age 50 or 55 and 5,000-day terms inside a pension-rate formula for old Law 506 pensions (it did not read the rest of that article).
The other temporary articles did not match its search at all, or matched only on "yaşlılık" in other contexts, and it did not open them.
So a provision that bears on Article 28 and avoids the words the checker searched for may be missing.
It also did not read the Official Gazette copies of Laws 5754 and 7538: every amendment note above is as the page prints it.

### (d) What the encoding answers for a person who may be under Temporary Article 7, 10 or 4

These three provisions may apply to people the seat answers.
Temporary Articles 10 and 4 are not encoded, and of Temporary Article 7 only the ninth paragraph is, which applies paragraphs 2 and 3 of Article 28 to a person first insured after 30/4/2008 (R4).
The seat has no input for the 3,600 days of Temporary Article 10, for the report of at least 40% disability or the 5,400 days of Temporary Article 4, or for 25 service years; for a person first insured before this Law or under an earlier law before 2008-05-01 the answer is the same with TRUE and with FALSE (R4).
Measured 2026-12-22 on main 1.7.119 and the unstable prerelease of 2026-12-18 (the same answer on both; the rows that cite the contributor's comment on pull request #181, 2026-12-23 on the same two builds), and pinned by tests in `tr-5510-tests-review.l4` (the Temporary Article 7 rows as changed on 2026-12-23, entries 34 and 37); the person is a woman born 1974-01-01 with a claim date of 2035-06-01, an Article 4(1)(a) employee, unless the row says otherwise.

| Person | What the caller gives | The encoding answers |
|---|---|---|
| Temporary Article 7: first insured under an earlier law on 2008-07-01 | FALSE or TRUE; 7,200 days | the standard pension of Article 28(2) (limits 58 and 7,200) |
| the same | FALSE or TRUE; 5,400 days | the reduced pension of Article 28(3) |
| the same | FALSE or TRUE; 5,000 days | the notice of Temporary Article 6 |
| the same, first insured on 2008-04-30 instead | FALSE or TRUE; 7,200 days | "not decided" |
| Temporary Article 9(1), as the contributor's comment on pull request #181 gives it: a woman born 1976-01-01, 59 on the claim date 2035-06-01, first insured 2007-01-01, 7,000 days | FALSE or TRUE | "not decided"; the comment says that Temporary Article 9(1) grants her the pension at 58 with 7,000 days, and that TRUE gave "not yet eligible" (it did, until change 37) |
| Temporary Article 10: first insured 2000-01-01, an illness or impairment before first working, 15 years, 3,600 days | FALSE; the pre-entry flag TRUE or FALSE | "not decided", each time |
| the same, 3,960 days | FALSE; pre-entry flag TRUE | the grant of paragraph 4 that may not reach a person first insured before this Law, naming both readings (F8) |
| the same, 16 years, 4,320 days | FALSE; work-capacity loss 55% | the grant of paragraph 5(a), in the same form |
| Temporary Article 4: Article 4(1)(c), first insured 1985-01-01, 20 years, 5,400 days | FALSE; nothing else | "not decided" |
| the same | FALSE; work-capacity loss 40% | the grant of paragraph 5(b), in the same form |
| the same | FALSE; pre-entry flag TRUE | the grant of paragraph 4, in the same form |
| Temporary Article 4, 25 service years: born 1960-01-01, 9,000 days, 25 years, claim date 2010-06-01 | FALSE | "not decided" |
| Temporary Article 6(7)(d), as the contributor's comment on pull request #181 gives it: Article 4(1)(a), first insured 2008-07-01, loss 55%, 17 years, 3,700 days | FALSE or TRUE | "not decided" (the answer of R6) |
| Temporary Article 10(1), the same comment: Article 4(1)(a), first insured 2008-07-01, disability from before first working, 17 years, 3,600 days | FALSE or TRUE | "not decided" (R6) |
| Temporary Article 9(5)(a), the same comment: Article 4(1)(a), first insured 2008-07-01, 20 years of underground work, 5,400 days, aged 49 | FALSE or TRUE | "not decided" (R6) |
| Temporary Article 4, the same comment: Article 4(1)(c), first insured 2008-07-01, loss 55%, 17 years, 4,320 days | FALSE or TRUE | the grant of paragraph 5(a) that may not reach a person first insured before this Law, naming both readings (F8, R6) |

So a person whose only route would be the temporary article's own condition (the 3,600 days, the 40% report with 5,400 days, or the 25 service years) gets "not decided"; a person first insured under an earlier law after 30/4/2008 is answered on paragraphs 2 and 3, as Temporary Article 7 says, and gets "not decided" if first insured on or before that day, or if first insured from that day on and reporting one of the facts of R6 and refused.
A person whose facts also meet the days and years of paragraph 4 or 5 gets that grant with the two readings named, as for any person first insured before 2008-05-01 and for any first insured from 2008-05-01 to 2008-09-30 (R3, R4, R6, F8): that is not "not decided", and the answer says that the paragraph may not reach the person.
Not run: persons under the other provisions of part (c), and other facts than those in the table.

## Fork register

Each fork lists the reading taken (the default), the other reading, and the words that license each.
Every fork is named in the description of the input it concerns (`tr-5510-seat.l4`), and F1, F2, F7 (for the 55 of paragraph 7), F8 and F9 are named in the answer too, where the two readings give a different verdict.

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

**F2 — Article 28(3): which date fixes the age band (the answer names the reading).**
Text: paragraph 2(b) ends "yaş hadlerinin uygulanmasında (a) bendinde belirtilen prim gün sayısı şartının doldurulduğu tarihte geçerli olan yaş hadleri esas alınır" (lines 23-24): the age limits that apply are those of the date the day-count condition of (a) was completed; paragraph 3 adds three years to the limits of (a) and (b) (lines 25-27).
Reading A (the contributor's, the default): the 3 years are added to the band of the date the 5,400 days were completed (the input `reduced 5400-day completion date`).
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
From 2008-05-01 to 2008-09-30 the same wording is given for a grant under paragraph 4, 5 or 7 to a person first insured under an earlier law who meets neither paragraph 2 nor paragraph 3, whatever the caller says about this Law (R6): the contributor's comment on pull request #181 says that Temporary Article 7, ninth paragraph, extends only paragraphs 2 and 3 of Article 28, so that for these entrants paragraphs 4, 5 and 7 stay under the transitional rules of Temporary Articles 4, 6, 9 and 10; of these we read Temporary Articles 4 and 10 and item (b) of Temporary Article 6 on the official page (part (c)), and we have not read items (c) to (e) of Temporary Article 6 or Temporary Article 9.
Paragraph 6 is "not decided" for them, unless they meet paragraph 2 or 3: the comment says that Circular 2018/38, sections 2.2.1 and 2.2.1.3 (KAYSIS PDF p. 68, as the comment gives it; not read here), ties it to underground work from October 2008, and that Temporary Article 9 has separate rules for earlier miners (not read here).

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
  So for a first insured date on or after 2008-05-01 paragraphs 2 and 3 apply whatever the caller says: a person first insured under this Law, and a person first insured under one of those laws after 30 April, both have them; the rest of Article 28 applies from 2008-10-01 on, paragraph 6 included (R6; 2008-10-01 is the contributor's date, and Article 108 has not been read).
  For a first insured date before 2008-05-01 the deposit does not say what governs such a person, and the seat does not work it out: whether the caller says TRUE or FALSE, an answer that rests on paragraph 2, 3 or 6 is "not decided", and a grant under paragraph 4, 5 or 7 names the reading (R3, F8).
  The contributor's comment on pull request #181 says that the date should control, because Article 28 took effect at the beginning of October 2008 (Article 108(1)(d), not read here), and that TRUE before 2008-05-01 must not override the transitional regime: its example, a woman of 59 first insured on 2007-01-01 with 7,000 days, got "not yet eligible" with TRUE, although Temporary Article 9(1) grants her the pension at 58 with 7,000 days (not read here).
  It suggests returning "not decided" or rejecting TRUE before 2008-05-01.
  Since 2026-12-23 she gets "not decided" with TRUE and with FALSE (change 37); the grant that the comment says Temporary Article 9(1) gives is not encoded.
  The input is kept, so that no caller's call has to change: the comment says that keeping it for backwards compatibility is fine, and our question whether it should go is answered by it.
  The deposit also gives the day the Law was accepted, 2006-05-31 (line 2), and nobody can have been first insured under a Law before it was accepted: TRUE with an earlier first insured date is refused as invalid input.
  That is a lower bound, not the date from which the Law applies, so TRUE with a date between the acceptance and 2008-05-01 is not refused.
  The caller's answer is consulted for that refusal only.
  Two other options, recorded and not taken: "not decided" for every answer with TRUE before 2008-05-01, which would make a grant of paragraph 4, 5 or 7 with TRUE "not decided" where FALSE names the reading and grants; and rejecting TRUE before 2008-05-01 as invalid input, which would make an existing call fail.
  The one taken is that TRUE gives what FALSE gives: the same facts, the same answer, whichever the caller says.
  Decided by Claude 2026-12-23, pending Meng's review.
  The contributor's comment on pull request #128 asks that the yes or no be dropped and paragraphs 2 and 3 tested against 2008-05-01; the input is kept.
- **R5 — the answers of F1 and F2 name the readings only where they differ.** A constructor that announced a fork where both readings give "eligible" would tell the person something that is not so. Decided by Claude 2026-12-22, pending Meng's review.
- **R6 — a person first insured from 2008-05-01 on is answered on the transitional rules where the facts reported could bring one of them in.**
  The contributor's comment on pull request #181 says that Temporary Article 7, ninth paragraph, extends only paragraphs 2 and 3 of Article 28, and not the whole article, so that a person first insured under an earlier law between May and September 2008 who is sent through the whole of Article 28 loses the qualification of F8 and gets wrong outcomes where transitional rules govern.
  It gives four cases, each with the rule it says governs (Temporary Article 6(7)(d) as amended by Law No. 7538, Temporary Articles 10(1), 9(5)(a) and 4); of these we read Temporary Articles 10 and 4 on the official page (part (c)), and we have not read item (d) of Temporary Article 6, seventh paragraph, or Temporary Article 9.
  From 2008-05-01 to 2008-09-30, whatever the caller says about this Law, the answer is made in this order:
  the procedural bars and invalid input give their ordinary answers;
  a person who meets paragraph 2 or paragraph 3 has that grant, plain, whatever else the person reports (a miner, a disability, a loss of work capacity, a finding of premature ageing), because Temporary Article 7, ninth paragraph, extends those two paragraphs to this group and the comment says that they keep their new answers;
  only a person who meets neither is looked at for the other routes: a grant under paragraph 4, 5 or 7 names the reading (F8), paragraph 6 is "not decided", except that a person certified prematurely aged and 55 has the grant of paragraph 7, as for a person first insured before 2008-05-01, and a refusal of a person who reports a disability from before first working, a work-capacity loss of 40% or more or underground work is "not decided";
  the notice of Temporary Article 6 and every other answer stay as the assessment gives them.
  "Meets paragraph 2 or 3" is what the assessment gives for the same person with the disability, the loss, the underground years and the finding of premature ageing set aside, so that no other route is looked at first.
  Decided by Claude 2026-12-23, pending Meng's review: the order puts paragraph 2 or 3 before paragraphs 4, 5, 6 and 7, so that a woman of 58 with 7,200 days who also reports a loss of 55% is eligible under paragraph 2 and not "not decided" or the grant of paragraph 5 that names the reading.
  From 2008-10-01 (the contributor's date for the commencement of Article 28) the ordinary answer stands, except that for an Article 4(1)(a) insured who reports a disability from before first working or a work-capacity loss of 40% or more a refusal is "not decided": the comment on pull request #181 says that the graduated Temporary Article 6(7) schedule applies to later Article 4(1)(a) entrants and that "not decided" on refusal is the safest course until its tables are encoded; the items of that schedule, (c) to (e), are named in the contributor's comment on pull request #128.
  The answer is its own constructor, `not decided: the person reports a disability from before first working, a work-capacity loss of 40% or more or underground work, a transitional rule of Temporary Article 4, 6, 9 or 10 may set other conditions for such a person, and not every one of those rules is encoded`, and not the "not decided" of R3: that one says that paragraphs 2, 3 and 6 are read as written for people first insured under this Law, which would contradict the ordinary answers on paragraphs 2 and 3 that a person first insured from May to September 2008 gets.
  Our readings (assumed, not ruled): "on refusal" is a refusal of a person who reports one of those facts, and not every refusal; "underground work is reported" is more than 0 years of it; the graduated schedule is for the Article 4(1)(a) insured only, as the comment says, so a later Article 4(1)(b) or (c) insured keeps the refusal; and for a first insured date from 2008-05-01 the date decides whether the caller says TRUE or FALSE, as for paragraphs 2 and 3 (R4).
  The encoding does not know where the graduated schedule ends and has no end date for it: it answers "not decided" for every later Article 4(1)(a) refusal of that kind, whatever the first insured date (assumed, not ruled; decided by Claude 2026-12-23, pending Meng's review).
  The contributor's figures on pull request #128 (3,700, 3,700 and 4,100 days for October 2008 entrants, rising by 100 days a year) suggest that the schedule ends in the 2010s: our arithmetic from them, not read from any article, reaches the ordinary figures for entrants of about 2011 (3,960 days), 2015 (4,320) and 2014 (4,680).
  The other option for later entrants is "not decided" for every refusal; it would make a plain refusal of a later Article 4(1)(a) insured who reports none of the three facts, for example a woman of 59 first insured in 2010 with 7,000 days, "not decided", and nothing in the comment is about her.
  Not done: the comment's table of transitional groups (F8), which is for later; nothing is granted or refused on Temporary Articles 4, 6, 9 or 10 themselves, and what the encoding should say where it cannot tell is "not decided" (open question 9).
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
   Contributor's test (`tr-5510-tests.l4`, a man of 55 with 5,400 days): the expected value is now the new constructor with the same verdict, and its comment "NOT 7,200/9,000" is replaced, because the comment asserted one reading as settled.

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

## Limits

- **The other reading of F2 takes the two dates in their natural order.** The limit on the other reading comes from the date of the 7,200 or 9,000 days, which cannot be earlier than the date of the 5,400 days; the description of the input `reduced 5400-day completion date` says so, and the seat does not check it.
  If the caller gives an earlier date for the days of paragraph 2(a), the limit on the other reading is the lower one, and the answer is the default reading's without a word about the other (measured 2026-12-22 on main 1.7.119: a woman born 1975-01-01 on 2037-06-01 with 5,400 days, the 7,200 days completed 2035-06-01 and the 5,400 days 2040-06-01, is "not yet eligible" with the age limit 64, and the answer does not say that on the other reading she is eligible).
- **Between the two limits of Article 28(3) the answer for a person certified prematurely aged names F1 only.** For such a person with 5,400 days and fewer than those of paragraph 2(a), at an age between the limit of each reading of F2, the answer is the F1 constructor; its other reading says that it is the other conditions together with the other age band, but the answer does not give the two age limits of F2, which the answer for a person who is not certified does give.
- **The calendar count of the age and the credit reading of the 55 together are not compared (forks F7 and F9).** A person certified prematurely aged who is under 55 on the attained age on both ways of counting, and who would be 55 with the credit only on the calendar count, gets the plain refusal; the answer says nothing of the two readings (open question 10).
- **No end date for the graduated schedule of Temporary Article 6 (R6).** For an Article 4(1)(a) insured first insured from 2008-10-01 on, a refusal where a disability from before first working or a work-capacity loss of 40% or more is reported is "not decided", whatever the first insured date; a person first insured in 2025 with 900 days, 3 years and a disability gets "not decided" (measured 2026-12-23 on main 1.7.119).
  The encoding does not know where the schedule ends; on the contributor's figures it may end in the 2010s, and after that the refusal on the ordinary figures would be right (open question 9).
- **A lower bound, not a date, for first insurance (R4).** The seat refuses TRUE with a first insured date before the day the Law was accepted, and does not refuse any later date; the caller's answer is consulted for that refusal only.
- **Temporary Article 7, ninth paragraph, is read from the page and is not deposited.** The rule rests on one sentence of that paragraph (read on 2026-12-22 and 2026-12-23); Temporary Articles 7, 10 and 4 and item (b) of Temporary Article 6 were read on the official page (part (c)) and are not deposited, and Article 108, items (c) to (e) of Temporary Article 6 and Temporary Article 9 were not read, so what governs a person first insured before 2008-05-01 is not encoded.
  A person first insured from that day who is under another provision as well has the grant of paragraph 2 or 3 where the person meets one of them; where the person meets neither and reports a disability, a work-capacity loss of 40% or more or underground work, the answer is "not decided" in place of a refusal (R6); a person under such a provision who reports none of the three is answered on paragraphs 2 and 3 only.

## Checks

- **What was run.** `l4 run` on every module with two builds: `main` 1.7.119 (`1.7.119 (main, 48f25ea, 2026-12-20)`) and the unstable prerelease of 2026-12-18 (prints `dev`); then `check.sh` with `main` 1.7.119 (2026-12-23, after the last change), which reports 65 quote lines.
- **Result.** 5 modules; 0 errors; 336 assertions satisfied (21 in `tr-5510-tests.l4`, 315 in `tr-5510-tests-review.l4`), 0 failed, 0 refused, on `main` 1.7.119 and the unstable prerelease of 2026-12-18 (2026-12-23); `check.sh` with `main` 1.7.119 reports only the two build-number lines. The contributor's commit had 4 modules and 21 assertions, and the tree after the first review had 186.
- **Answers.** With every `#ASSERT` of both test files run as an `#EVAL` of its left side, the 315 answers of `tr-5510-tests-review.l4` and the 21 of `tr-5510-tests.l4` are identical on both builds (compared 2026-12-23).
- **Source references.** `srcrefs.py check --strict ../../registers/source-bundle/tr-5510-tr.txt *.l4`: 65 `src:` lines, 8 runs, 10 locators, 0 problems (2026-12-23; 59, 4, 4 in the contributor's commit: the added lines quote lines 9-10, 11 and 2 again, and lines 1 and 6 of the Law No. 7438 file).
- **Not run:** `jl4-service` or the website form: how the new constructors are shown there is not known.

## Open questions

For a Turkish social-security lawyer, in rough order of weight.

1. **Provisions that are not in the deposit.**
   Only Article 28 and Temporary Article 95 are deposited.
   For the other provisions of the Law that touch the age, days or premium conditions of Article 28, the section "What the official page shows" says what a checker read on the official page on 2026-12-22: the seventh paragraph of Temporary Article 6 (item (b) only) and Temporary Articles 7, 10, 2, 4 and 103.
   Of them only the ninth paragraph of Temporary Article 7 is encoded (paragraphs 2 and 3 of Article 28 reach a person first insured after 30/4/2008: R4); the notice of question 4 only names Temporary Article 6.
   Temporary Articles 7, 10 and 4 may apply to persons the seat answers; the same section, part (d), says what the encoding answers for them: "not decided" where only their own conditions could give a grant, and the grant of paragraph 4 or 5 with the reading named where the facts also meet that paragraph.
   The checker did not read the other temporary articles in full, nor the supplementary (Ek) articles, so a provision that bears on Article 28 may be missing.
   Two provisions stay held: Temporary Article 9 and Article 108 were left aside when the checker read the page, and are neither quoted nor encoded here.
   Until a Turkish lawyer has read the provisions that bear on Article 28, the answers for the persons they govern may be incomplete or wrong in either direction.
   For a person first insured before 2008-05-01, with TRUE or with FALSE, an answer that rests on paragraph 2, 3 or 6 is "not decided" (R3, R4, F8); for a person first insured from 2008-05-01 on the answer is the ordinary one except in the cases of R6; everyone else gets the ordinary answer.
2. **Who is "first insured under this Law" (R4).** The answer no longer depends on the caller's yes or no (answered by the contributor's comment on pull request #181: the date should control). For a first insured date from 2008-05-01: Temporary Article 7, ninth paragraph, applies paragraphs 2 and 3 to those first insured under five earlier laws after 30/4/2008 (the section "What the official page shows", part (c)), and Article 28 as a whole applies from 2008-10-01 (the contributor's date; R6).
   For an earlier date the answer is "not decided" on paragraphs 2, 3 and 6 with TRUE and with FALSE; what would make it computable is what governs a person first insured before 2008-05-01, which is in Temporary Articles 4, 9 and 10 and others that the deposit does not hold, and the day from which Article 28 applies (Article 108, which the contributor's comment says is the beginning of October 2008, was not read).
   Two points for the contributor and a Turkish lawyer: whether a person first insured under this Law itself before 2008-05-01 can exist (the seat does not refuse TRUE from 2006-05-31 on, and answers as for FALSE), and whether paragraph 9 of Temporary Article 7 reaches a person first insured under another law than the five it names.
3. **F1 to F9 above.** In particular F1 (5,400 days from a circular that is not deposited, or the days of paragraph 2) and F2 (which days fix the age band of Article 28(3)).
4. **The Temporary Article 6 notice.**
   For an Article 4(1)(a) insured first insured between 2008-05-01 and 2015-12-31 with 4,600 to 5,399 days, the encoding answers with a notice that names Temporary Article 6, seventh paragraph, item (b), says what the official page prints for it and says that the encoding does not decide the person's eligibility (the section "What the official page shows", part (b)).
   The notice, its cohort and its range of days are the contributor's; on review the words of the notice were changed to the page's words, and the dates and the range were not.
   Three points are for the contributor and for a Turkish lawyer.
   - **The first day: 30 April 2008 (answered by the contributor's comment on pull request #128; the circular has not been read here).**
     Temporary Article 7 says "30/4/2008 tarihinden sonra" (after 30/4/2008), which does not include 30 April itself.
     Item (b)(1) says "30/4/2008 tarihi ile 31/12/2008 tarihleri arasında sigortalı sayılanlar" (counted as insured between 30/4/2008 and 31/12/2008), and its words do not say whether 30/4/2008 and 31/12/2008 are themselves included.
     The encoding's cohort starts on 2008-05-01, the first day after 30/4/2008: that is the same day as Temporary Article 7's, and it is the same day as item (b)(1)'s only if item (b)(1) leaves 30 April out.
     For a person first insured on 30 April 2008 itself the encoding gives the ordinary Article 28 answer and no notice, the same answer as for a person first insured on 29 April 2008 and the same as before the words of the notice were changed (measured 2026-12-22 on main 1.7.119: a woman born 1974-01-01, first insured 2008-04-30, 5,000 days, on a claim date of 2035-06-01 is "not yet eligible under Article 28" with the limits 58, 7200 and 61).
     So item (b)(1) may reach that one day, and then that person should have had the notice; whether it does is an open question for the contributor (who gave the two dates of the cohort and, at the time, no reason for them; their comment on pull request #128 gives one, below) and for a Turkish lawyer.
     The rule was not changed: decided by Claude 2026-12-22, pending Meng's review.
     The contributor's comment on pull request #128 answers this half: it says that sections 2.1.2 and 2.1.3 of Circular 2018/38 place 30 April 2008 in the earlier regime and start the new one on 1 May, and that the statute prints 30 April 2008 in both Temporary Article 6 and Temporary Article 9.
     We have not read the circular, so this is their statement and not something checked here.
     The encoding's rule already starts the cohort on 1 May 2008, so it was not changed.
   - **The last day, the figure 5,300 and the range of days.**
     The Law's page prints neither 2015-12-31 nor 5,300 nor 5,399.
     The end date and 5,300 are the arithmetic of 100 days added at the start of each calendar year, which reaches 5,300 at the start of 2015 and 5,400 at the start of 2016 only if the first addition is at 1 January 2009, and the page does not say that it is.
     The range of days, 4,600 to 5,399, and the last day were kept as the contributor's.
     The contributor's comment on pull request #128 says that the table in Circular 2018/38 prints 4,600 days for 1 May to 31 December 2008, 4,700 for 2009, then 100 more each year up to 5,300 for 2015, and 5,400 from 2016 (part (b)).
     We have not read the circular, so both statements stand: the figures are arithmetic from the Law's page, and the contributor says that the circular prints them.
   - **The other three figures.**
     Items (c) to (e) of the same paragraph do the same, by the checker's account, for the 3,960-, 4,320- and 4,680-day periods of Article 28(4) and (5); the checker did not quote them, and the encoding gives no notice and applies none of them for those routes.
     The contributor's comment on pull request #128 gives their starting figures for people first insured under Article 4(1)(a) from October 2008: 3,700 days for Article 28(4), 3,700 for 28(5)(a) and 4,100 for 28(5)(b), rising by 100 days each year to the ordinary figures (part (b)); we have not read them.
   Only item (b) of the seventh paragraph is quoted here; the other paragraphs and items of Temporary Article 6 are not quoted, and what stays held is in question 1.
5a. **The other points of the contributor's comment on pull request #128, not taken up here.**
   The comment says the following, and none of it was changed in this pull request.
   For each point the reason is that we have not read what the comment cites for it (the circulars, the Regulation, items (c) to (e) of Temporary Article 6 and Temporary Article 9; Temporary Articles 4 and 10 were read on the official page), so we do not know whether it is right, and we ask the contributor whether to make the change.
   - **F2, and the name of the input `reduced 5400-day completion date`.**
     The comment says that Circular 2018/38 supports the default of F2 for Article 4(1)(a) entrants and leaves it open for 4(1)(b) and (c), and that the name of the input should not fix the number of days.
     Not changed: the circular has not been read, and we ask whether to rename the input.
   - **F4, the description of the care-days input.**
     The comment says that the description should not suggest that the need for care must still exist on the claim date.
     Not changed: section 2.2.4 of the circular and the Institution's guidance have not been read, and we ask whether to change the description.
   - **F8, the table for people first insured before October 2008, and "not decided" (answered by the contributor's comment on pull request #181, and done in R6).**
     The comment gives a table of what paragraphs 4, 5 and 7 give each category of person first insured before October 2008, and three examples whose answers, it says, are wrong in both directions.
     Not changed: the sources the comment cites for the table (items (c) to (e) of Temporary Article 6, Articles 14 and 15 of Law No. 7538, Circular 2025/4 and section 2.2.1 of the consolidated circular) have not been read here; Temporary Articles 4 and 10 were read on the official page (part (c)), but the rules in the table have not been checked against them, and the table is not encoded.
     The comment suggested that "not decided" would be the safer answer for these groups until the rules are encoded, and we asked whether to make that change.
     The contributor's comment on pull request #181 answers yes, for a person first insured from May to September 2008 and for a later Article 4(1)(a) insured; R6 and change 36 say what was done.
     Their three examples now (measured on 2026-12-23 on main 1.7.119 and on the unstable prerelease, for a woman born on 1 January 1980 whose claim date is 1 June 2035):
     - a person under Article 4(1)(a) first insured on 1 October 2008, with 17 years, 3,700 days and a qualifying disability from before entry: "not decided" (the answer of R6), with TRUE and with FALSE;
     - the same person with a loss of work capacity of 55% instead: "not decided" (R6), with TRUE and with FALSE;
     - a Law No. 5434 participant under Article 4(1)(c), first insured on 1 January 1990 (the comment gives no date), with a loss of 55%, 17 years and 4,320 days: with FALSE the grant of paragraph 5(a) that may not reach a person first insured before this Law, which is the answer "eligible under a paragraph of Article 28 that may not reach a person first insured before this Law"; with TRUE invalid input, because a person first insured before the Law was accepted cannot have been first insured under it (R4).
   - **A certified band for the loss of work capacity (question 8).**
     The comment says that Article 4 of the Regulation on the Determination of Invalidity and Loss of Work Capacity defines the 40-49% and 50-59% bands as "mild" and "moderate" loss, and that it would ask for the certified band, or flag a value such as 49.5 or 59.5 for checking and not answer "not yet eligible".
     Not changed: the Regulation has not been read here, and we ask whether to change the input.
   - **Mining: when the person first began underground work.**
     The comment says that the test is when the person first began underground work: Article 28(6) covers those who began after the start of October 2008, and Temporary Article 9 has separate rules for earlier miners.
     The encoding asks only for the years of underground work and no start date, so it cannot tell the two groups apart.
     Not changed: Temporary Article 9 has not been read here, and we ask whether to add a start date.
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
   - **Where the graduated schedule of Temporary Article 6(7) ends.** The encoding gives "not decided" in place of a refusal for every later Article 4(1)(a) insured who reports a disability from before first working or a loss of 40% or more, whatever the first insured date, because it does not know where the schedule ends (assumed, not ruled).
     On the figures of the comment on pull request #128 the ordinary figures are reached in the 2010s (our arithmetic, not read from any article: 2011, 3,960 days; 2015, 4,320; 2014, 4,680).
     We ask: for which first insured dates does the schedule apply, so that the "not decided" can stop there?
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
