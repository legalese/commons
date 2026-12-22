# NOTES — Turkish Penal Code (Law No. 5237 / TCK)

The encoding was written by the contributor `mfurkanakinci` (their commit `33d092718`, unchanged).
Commons' review of 2026-12-22 added the commits listed under "Changes made on review (2026-12-22)" on top of it.
That review was made with the help of Claude, an AI model, and nobody has reviewed the encoding or these notes as a whole.
A reading of Turkish law in this file is a question for a Turkish lawyer, not a ruling.

## Scope

This encoding answers three questions of the person to whom the law is applied, from `../../registers/source-bundle/tr-5237-tr.txt` (Law No. 5237, *Türk Ceza Kanunu*, Official Gazette No. 25611 of 2004-10-12) and `../../registers/source-bundle/tr-5237-historical-tr.txt`.
Which sentence range or cap applies to a person under 18 (and to a deaf-mute person under 21): Articles 31(1)-(4) and 33(1), as Article 33(1) is applied to the ages of Article 31 only.
Whether a short-term prison sentence must or may be converted: Article 49(2) and Articles 50(1) (only that a short-term sentence may be converted: not the choice among its six alternatives), 50(2), 50(3) and 50(4).
Whether a prison sentence may be suspended, and the supervision period: Articles 51(1) and 51(3).
Only the Article 31 question takes an offence date: it covers offence dates from 8 July 2005 and answers an earlier offence date "not covered".
The Article 50 and Article 51 questions take no offence date and answer on the text of those articles as deposited.
Not encoded: Articles 49(1), 50(1)(b)-(f), 50(5)-(7) and 51(2), 51(4)-(8) (see the coverage table); special-part offence definitions, cumulative sentencing, and parole and execution (Law No. 5275).

## Seat

Primary seat: `tr-5237-seat.l4` (accused, juvenile, or convicted individual).
No further seat layer.

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-5237-historical-tr.txt`: Law No. 5377 Art. 5 (the text of Article 31(2)-(3) from its publication on 8 July 2005, line 3) and Law No. 7593 Art. 2 (accepted 8/8/2026, Official Gazette 18/8/2026, line 27, the day the encoding takes as the start of the new figures: see the open questions).
The text of Article 31 before Law No. 5377 is not deposited.

## Coverage table

One row per paragraph of each deposited article; line numbers are those of `tr-5237-tr.txt`.
Dispositions: `encoded`, `inert` (quoted, nothing asked), `out-of-scope` (with the reason), `deferred` (not done, and a later pass should).

| Provision | Lines | Disposition | What the encoding does, or why not |
|---|---|---|---|
| 31(1) | 6-8 | encoded | A person who had not completed 12 at the offence has no criminal responsibility: answer "no criminal liability: child-specific security measures only". The bar on prosecution ("ceza kovuşturması yapılamaz") is not a separate answer. "May" (31(1), "uygulanabilir") and "must" (31(2), "hükmolunur") are one answer: fork register F3. |
| 31(2) | 9-18 | encoded | Aged 12 to 14: no responsibility without the capacity finding (input); with it, the range for aggravated life or life imprisonment, half of any other penalty up to the cap, in both vintages (Law No. 5377 and Law No. 7593). Answer table below. |
| 31(3) | 19-24 | encoded | Aged 15 to 17: the range for aggravated life or life imprisonment, a third off any other penalty up to the cap, in both vintages. Answer table below. |
| 31(4), the two sentences | 25, 30-35 | encoded | From Law No. 7593: for 15 to 17-year-olds who commit intentional homicide or aggravated injury, the court may not apply the third paragraph (answer: adult regime); for 12 to 14-year-olds with responsibility the court may apply the third paragraph instead of the second. Both turn on the court's finding, which is one input. The second sentence does not repeat the list of offences; the encoding applies the same list to it (open question Q6). Reaches a deaf-mute person through Article 33: fork register F1. |
| 31(4)(a)-(d) | 26-29 | inert | The four matters the court weighs ("kasta dayalı kusurun ağırlığı", "güdülen amaç ve saik", "suçun işleniş şekli", "daha önceden kasıtlı bir suçtan dolayı hapis cezasına mahkûm edilmiş olma"). A judgment the law hands to the court is an input ("Article 31(4) aggravating judicial finding applies"), not asked as four facts. |
| 33(1) | 39-45 | encoded | A deaf-mute person is moved three years up in the ages of Article 31 (under 15 as under 12, 15-17 as 12-14, 18-20 as 15-17). Applied to Article 31 only: the "under 18" limbs of Articles 50(3) and 51(1) are not shifted (open question Q3). |
| 49(1) | 49-50 | out-of-scope | A fixed-term prison sentence is not less than one month and not more than twenty years "kanunda aksi belirtilmeyen hallerde" (unless the law says otherwise). The encoding takes the imposed sentence as a fact and does not test that it is a lawful sentence; the exceptions are in the text of each offence (special part, out of scope). A sentence of 10 days is accepted as entered. How the one-month minimum fits with "otuz gün ve daha az" in 50(3) is open question Q5. |
| 49(2) | 51 | encoded | A sentence of one year or less is short-term. One year is taken as 365 days, because the deposit does not say (fork register F4). |
| 50(1), the permission | 55-56, 71 | encoded | A short-term sentence "çevrilebilir" (may be converted): answer "discretionary conversion to alternative sanction (Article 50(1))". The court's factors (the person's character, social and economic situation, remorse in the proceedings, the features of the offence) are the court's judgment and are not asked. |
| 50(1)(a) | 57 | encoded | A judicial fine, used by the answers of 50(2) (the flag) and 50(4) (negligence). |
| 50(1)(b) | 58-59 | out-of-scope | Full restoration or compensation of the harm. Which of the six alternatives the court uses is the court's choice, and the encoding says only that conversion may or must happen, not into what. |
| 50(1)(c) | 61-62 | out-of-scope | Attending, for at least two years, an educational institution to learn a trade or craft, with lodging where needed. The court's choice among the alternatives; not asked. |
| 50(1)(d) | 63-64 | out-of-scope | A ban on going to certain places or doing certain activities, for half to one times the sentence. The court's choice, and so is the duration (half to one times the sentence). |
| 50(1)(e) | 65-68 | out-of-scope | Withdrawal of licences and a ban on a trade, where the offence was committed by abusing the rights and powers the licence gave or by breaching the duty of care it required. The court's choice; it also needs a finding about how the offence was committed. |
| 50(1)(f) | 69-70 | out-of-scope | Voluntary public-benefit work, for half to one times the sentence. The court's choice, and so is the duration (half to one times the sentence). |
| 50(2) | 72-73 | encoded | If the offence offers imprisonment or a judicial fine as alternatives and imprisonment was imposed, the sentence is no longer converted to a fine: carried as the flag "fine conversion barred by Art 50(2)" on the answers of 50(1) and 50(3), and as its own answer for the negligence case. It bars conversion to a fine, not conversion altogether. |
| 50(3) | 74-77 | encoded | A first-time prison convict: 30 days or less, or one year or less where under 18 or "altmışbeş yaşını bitirmiş" at the offence: "çevrilir" (must be converted). A sentence entered as a fraction of a year is not accepted (decision R1). "Bitirmiş": fork register F2. |
| 50(4) | 78-80 | encoded | A prison sentence for a negligent offence, however long, may be converted to a fine under 50(1)(a); not where the negligence is conscious. |
| 50(5) | 81-82 | inert | States that after conversion the conviction is the fine or the measure. No question asks about it. |
| 50(6) | 83-87 | deferred | If, after the prosecutor's notice, the converted measure is not begun within thirty days or is not kept up, the execution judge orders the prison sentence served in whole or in part. A duty of the person with a period, which the answer "must be converted" does not mention. Not encoded by the contributor. |
| 50(7) | 88-89 | deferred | If the measure cannot be carried out for reasons outside the convict's control, the execution judge changes it. What may be done to the person after conversion; not encoded by the contributor. |
| 51(1) with (a) and (b) | 93-102 | encoded | A sentence of two years or less (three for a person under 18 or "altmışbeş yaşını bitirmiş" at the offence) may be suspended, if the person has not earlier been sentenced to more than three months for an intentional offence (input) and the court has formed the view that the person will not offend again (input). "Bitirmiş": fork register F2. |
| 51(2) | 103-107 | deferred | The court may make suspension conditional on full restoration or compensation of the harm, and until that is done the sentence continues to be served in the institution. The answer "eligible for suspension" does not say that the court may attach this condition. Not encoded by the contributor. |
| 51(3) | 108-109 | encoded | A supervision period of not less than one year and not more than three, and not less than the length of the sentence. |
| 51(4)(a)-(c) | 110-118 | out-of-scope | Measures the court may order during the supervision period (a training programme, supervised paid work, schooling for those under 18). They are the court's choice and describe what happens inside the period; the two questions encoded are whether suspension is available and how long the period is. |
| 51(5) | 119-124 | out-of-scope | The court may appoint an expert to guide the convict and receive quarterly reports. A step of the court's procedure; no input of the person decides it. |
| 51(6) | 125-127 | out-of-scope | The court may decide that the period passes with no obligation and no expert. The court's discretion over what is imposed inside the period, as for 51(4). |
| 51(7) | 128-131 | out-of-scope | Revocation: a new intentional offence in the period, or persistently ignoring the obligations after the execution judge's warning. Out of scope by the contributor's own decision; it would need the events of the supervision period as inputs. |
| 51(8) | 133-134 | deferred | If the period passes in line with the obligations or with good conduct, the sentence is treated as executed. The result a person wants to know; not encoded by the contributor. |

## Fork register

Each fork: the reading taken (the contributor's, kept as the default), the other reading, the words that license each.
For F1 and F2, where the two readings give different answers, the answer of the question that the seat asks says which reading it applies and gives both answers (constructors `answer depends on how ... is read` in `tr-5237-domain.l4`; the wording of the readings is in `tr-5237-rules.l4`), so that no answer reads one reading as settled law.
For F3 to F6 the answer does not name the reading: it is stated here and, where the `@desc` of the question mentions it, there.
Nothing in the deposit settles any of these: no commentary and no decision is deposited.

**F1. Does the court's finding under Article 31(4) reach a deaf-mute person through Article 33(1)?**
Taken (default): yes.
A deaf-mute person aged 18 to 20 is treated as a 15 to 17-year-old, so the court may disapply the third paragraph (adult regime); one aged 15 to 17 is treated as a 12 to 14-year-old, so the court may apply the third paragraph instead of the second.
Licence: Article 33(1) extends "Bu Kanunun ... hükümleri" (the provisions of this Code) about each younger age group to the deaf-mute person three years older (lines 39-45), and Article 31(4) is a provision of this Code about 15 to 17-year-olds and about 12 to 14-year-olds (lines 25-35).
Other reading: no.
The range of the second or third paragraph then applies to the deaf-mute person whatever the court's finding.
Licence: Article 31(4) only makes a harsher sentence possible, as a power of the court ("uygulanmayabilir", "uygulanabilir"); it was added in 2026 (line 25), and Article 33(1) carries no amendment note in the deposit (lines 37-45).
The argument for this reading is that a provision that takes a protection away need not travel with the provisions that give one, and that such a power is not among the "provisions relating to" the younger groups that Article 33(1) extends.
Answers differ only for a deaf-mute person aged 18 to 20, or aged 15 to 17 with the capacity finding, at an offence from 18 August 2026 of the kind listed in 31(4), with the finding made: tests in `tr-5237-tests-review.l4`.

**F2. "Altmışbeş yaşını bitirmiş" (Articles 50(3) and 51(1)): aged 65 or over, or older than 65?**
Taken (default): aged 65 or over.
Licence: the contributor read "yaşını bitirmiş" as having completed 65 years; both articles use the same words (lines 76 and 95), and the encoding gives the same threshold to both.
Other reading: older than 65, so that a person aged exactly 65 does not count.
Licence: in the five articles deposited (31, 33, 49, 50 and 51), the Code says "doldurmuş" or "doldurmamış" for the other ages it names in terms of completed years (12, 15, 18 and 21: for example lines 6 and 75, "oniki yaşını doldurmamış", "onsekiz yaşını doldurmamış") and "bitirmiş" only for 65 (lines 76 and 95), and a different word may mark a different point.
Article 51(4)(c) (line 115) says "Onsekiz yaşından küçük", a third wording for under 18, so the choice of word does not follow one pattern even in the deposit.
What the Code says in the articles that are not deposited is not known here.
No reading is supported by anything in the deposit.
Answers can differ only at exactly age 65: "must" or "may" convert (Article 50(3)); eligible or not eligible, or a ceiling of 3 or of 2 years, for suspension (Article 51(1)).
The answer is plain, with no reading named, where the two readings agree: 30 days or less, an earlier prison sentence, or a sentence of more than one year (Article 50(3)); a sentence of more than three years, an earlier sentence of more than three months for an intentional offence, or no finding of remorse, each of which refuses the suspension on both readings (Article 51(1)).

**F3. "May" and "must" are one answer (Article 31(1) and (2)).**
Under 12, security measures "uygulanabilir" (may be applied) and prosecution is barred (31(1), lines 7-8).
From 12 to 14 without the capacity finding, they "hükmolunur" (must be ordered, 31(2), line 12).
The encoding answers both "no criminal liability: child-specific security measures only", which says neither "may" nor "must", and nothing about prosecution.
What the answer therefore says: no criminal responsibility, with security measures as the other consequence, without saying whether they may or must be ordered.
Not changed: a separate answer for each would change a constructor that the contributor's tests assert (`tr-5237-tests.l4`, lines 12, 13 and 30), and what an answer says to the person is a choice for the people who rule on the encoding.
The joined answer `adult criminal regime applies (or Art. 31(4) judicial exception invoked)` (for a person aged 18 or over, and for a 15 to 17-year-old under a finding) likewise joins two situations, one of them the court's choice; also not changed, for the same reason.

**F4. One year is 365 days.**
Taken (default, the contributor's `isShortTerm`): a sentence of 365 days is "bir yıl veya daha az" (Article 49(2), line 51, and Article 50(3), line 76); 366 days is more.
Other reading: a year counted by the calendar (366 days in a leap year) or by months, so that 366 days may be one year.
The encoding cites Article 61(6) for the counting of days, months and years, but Article 61 is not deposited, so neither reading is supported by a deposited text.
Answers differ for a sentence of exactly 366 days (and of days between, if the counting were by months); the answer does not name this reading.
It is recorded here and in the tests (`tr-5237-tests-review.l4`, the 365 and 366 day tests, whose comments say so); it is not shown in the answer (the answer-naming shape of decision R3 was added for F1 and F2 only).

**F5. The court's finding under Article 31(4), and the four matters (a)-(d), are one input.**
Taken: the court's finding is a fact the person can state ("the court applied Article 31(4)").
Other reading: the four matters are facts the person can state and the encoding should decide.
Licence for the one taken: Article 31(4) says the court weighs "hususlarından biri ya da birkaçı" (one or several of the matters), which is a judgment, not a test.
The guide's rule that a judgment the law hands to someone else is an input applies (`ENCODING-GUIDE.md`, section 4).

**F6. Does Article 33(1) move the "under 18" limbs of Articles 50(3) and 51(1) for a deaf-mute person?**
Taken (default, the contributor's): no.
A deaf-mute person counts at the age they have in the Article 50 and Article 51 questions, and Article 33(1) is applied to Article 31 only.
Other reading: yes.
Article 33(1) extends "Bu Kanunun ... hükümleri" about persons aged 15 to 17 to deaf-mute persons aged 18 to 20 (lines 39-45), and Articles 50(3) and 51(1) have a limb for a person who has not completed 18 ("onsekiz yaşını doldurmamış", lines 75 and 94-95).
On that reading a deaf-mute person aged 18 to 20 would count as under 18 there.
Licence for the one taken: Articles 50 and 51 do not mention deaf-mute persons or Article 33 (lines 53-134), and no deposited text says how Article 33(1) applies outside Article 31.
Answers differ only for a deaf-mute person aged 18 to 20: a sentence of one year or less is converted ("must", Article 50(3)) and not "may", and a sentence of more than two and at most three years may be suspended (Article 51(1)).
It is not shown in the answer: the Article 50 and Article 51 questions have no input for a deaf-mute person, so the answer cannot tell.
The descriptions of the age input of both questions tell the person that Article 33(1) is not applied there.
It is also open question Q3.

## Decisions made on review

Each is decided by Claude 2026-12-22, pending Meng's review.

- **R1. A sentence in years must be a whole number of years.**
  A fraction of a year (0.08, 0.5, 1.5) is refused with "unit not accepted: enter the sentence in days or in whole calendar years", also where it could not have decided the answer (half a year for a person under 18, or over one year), because no deposited text says how a fraction of a year turns into days.
  The other choice (refuse only the fractions that could decide the answer) needs a number of days in a year, which the deposit does not give.
  Article 51's question takes years as a plain number and is not affected, since it has no day limit.
- **R2. Offence dates before 8 July 2005 are "not covered", for the whole of the Article 31 question.**
  The start is the publication date of Law No. 5377, 8 July 2005 (`tr-5237-historical-tr.txt` line 3, "RG: 8/7/2005-25869").
  The deposit gives an earlier date for the same law, its acceptance, 29 June 2005 (the same line, "Kabul: 29/6/2005", and "(Değişik: 29/6/2005 – 5377/5 md.)" against Article 31(2) and (3), lines 9 and 19 of `tr-5237-tr.txt`).
  The text before the law is not deposited and Law No. 5377's own commencement article is not deposited either, and nothing in the deposit shows that its text applied before it was published, so an offence on 29 June to 7 July 2005 is also "not covered".
  Article 31(1) carries no amendment note, but its earlier text is not deposited, so the whole question is refused for an earlier date.
  The deposit shows nothing about when the Code itself came into force, and this encoding does not say.
- **R3. The two readings F1 and F2 are shown in the answer, not asked as inputs.**
  An extra input would have changed every call of the exported questions and every test.
  The cost: where the readings differ (exactly age 65, and a deaf-mute person under a finding), the answer is a nested answer (the reading applied, its answer, the other reading, its answer), not a plain one.
  Two of the contributor's tests, at exactly age 65 (`tr-5237-tests.l4`, the Article 50 test and the Article 51 test with 3 years), were changed for this: the answer they expect is the same, now inside the new constructor beside the other reading's answer.
- **R4. F3 and the joined adult-regime answer are noted, not changed** (reasons under F3).

## Answer table

Article 31(2) and (3): the range (years) when the offence requires aggravated life imprisonment or life imprisonment, and the cap on any other prison sentence, which is halved (31(2)) or reduced by a third (31(3)) before the cap applies.
"Before" is Law No. 5377 Art. 5 (`tr-5237-historical-tr.txt` lines 7-25); "from 18 August 2026" is Law No. 7593 Art. 2 as it stands in the consolidated text (`tr-5237-tr.txt` lines 14-24; historical lines 31-37).

| Age group (and a deaf-mute person three years older) | Aggravated life imprisonment, before | from 18 Aug 2026 | Life imprisonment, before | from 18 Aug 2026 | Cap on other sentences, before | from 18 Aug 2026 |
|---|---|---|---|---|---|---|
| 12-14, with the capacity finding (31(2)) | 12-15 | 13-18 | 9-11 | 10-12 | 7 | 9 |
| 15-17 (31(3)) | 18-24 | 19-27 | 12-15 | 15-18 | 12 | 15 |

Article 50(3): 30 days or less, or one year or less for a person under 18 or "altmışbeş yaşını bitirmiş" (fork F2), with no earlier prison sentence: must be converted.
Article 51(1): suspension for a sentence of 2 years or less; 3 years for a person under 18 or "altmışbeş yaşını bitirmiş" (fork F2); supervision period at least 1 year and at most 3, never less than the sentence (51(3)).

## Checks

Run on 2026-12-22, from this folder, with a limit of 15 minutes and 4 GB of memory on each run.
The contributor's `checks.command`, `L4=l4 L4_MAIN=l4 ./check.sh`, runs one binary twice, so its "identical on main" compared a binary with itself.
What was compared on review: `check.sh` with an unstable build as `L4` (`l4 --version` prints `dev`; the file is dated 18 December 2026) against main `1.7.119 (main, 48f25ea, 2026-12-20)` as `L4_MAIN`; and `check.sh` with an unmerged build of the next unstable as `L4` (`--version` prints `dev`) against the same main build.
Both runs: **5 modules; 0 errors; 86 assertions satisfied (34 in `tr-5237-tests.l4`, 52 in `tr-5237-tests-review.l4`), 0 failed, 0 refused; every main column the same; check.sh exit 0.**
No assertion is expected to fail.
The counts do not see a different `#TRACE` outcome (there are no traces), and they compare counts, not which assertion passes.
- Source references: `srcrefs.py check --strict --refs ../../registers/source-bundle/tr-5237-tr.txt *.l4`: 59 src: lines, 5 runs, 6 locators, 0 problems (the script is the copy in `.claude/skills/encoding-a-subject/assets/`).

## Open questions for a Turkish lawyer

- **Q1.** F1: does Article 31(4) reach a deaf-mute person through Article 33(1)?
- **Q2.** F2: "altmışbeş yaşını bitirmiş": 65 or over, or older than 65?
- **Q3.** Does Article 33(1) also move the "under 18" limbs of Articles 50(3) and 51(1) for a deaf-mute person under 21? The encoding shifts Article 31 only (fork register F6).
- **Q4.** When the court does not apply the third paragraph (Article 31(4), first sentence), which provisions apply? The encoding answers "adult regime"; the text says only that the third paragraph "uygulanmayabilir".
- **Q5.** How many days make a year, and how is a fraction of a year counted (Article 61(6), not deposited)? Also, Article 49(1) sets the minimum of a fixed-term sentence at one month "kanunda aksi belirtilmeyen hallerde", and Article 50(3) speaks of a sentence of "otuz gün ve daha az": which sentences of 30 days or less exist?
- **Q6.** The second sentence of Article 31(4) (12 to 14-year-olds with responsibility) does not repeat the list of offences of the first sentence (intentional homicide, aggravated injury); the encoding applies the same list to it. Is that right?
- **Q7.** Law No. 7593's own commencement is not deposited; the encoding takes its publication in the Official Gazette (18 August 2026, `tr-5237-historical-tr.txt` line 27) as the day from which the new figures apply, as the contributor did. The same question is open for Law No. 5377 (R2).
- **Q8.** Which figure in a range of penalties is the "base penalty" to which Article 31(2) and (3) apply the reduction ("diğer cezaların yarısı indirilir")?
- **Q9.** Article 61(6) is cited by the encoding for the counting of days, months and years, and Article 61 is not deposited. Deposit it if the encoding is to rely on its rule, and then add a months form of the sentence.

## Deposit artefacts

Recorded, not edited: a deposit stays exactly as fetched.
- `tr-5237-tr.txt` line 87: the footnote numbers 9 and 10 run into the text ("uygulanmaz.910").
- `tr-5237-tr.txt` lines 44, 60, 97 and 132: blank lines where the text has none (line 44 in the middle of Article 33(1); line 60 inside the list of Article 50(1); line 97 inside the list of Article 51(1); line 132 between Article 51(7) and (8)).
- The historical file's metadata is named `tr-5237-historical-tr.txt.meta.json`, where the guide's form is `<source-id>.meta.json`, that is `tr-5237-historical-tr.meta.json`.
- Both deposits' recorded sha256, byte and line counts match the files (checked 2026-12-22 with `sha256sum`, `wc -c` and `wc -l`).
- Article 61 is cited by the encoding (the contributor's `NOTES.md` and `tr-5237-domain.l4`) but is not deposited.

## Changes made on review (2026-12-22)

Each change is one commit on top of the contributor's commit; the old answer is what the contributor's encoding returned, the new is what it returns now.

1. `do not let a fraction of a year slip past the 30-day rule of Article 50(3)`.
   Old: a first-time offender aged 40 given 0.08 years: "discretionary conversion to alternative sanction (Article 50(1))", while the same sentence as 29 days gave "mandatory conversion"; half a year at age 17: "mandatory conversion"; 1.5 years: "not eligible for Article 50 conversion".
   New: each of those fractions: "unit not accepted: enter the sentence in days or in whole calendar years".
   Whole years and days are answered as before.
2. `answer "not covered" for an offence before 8 July 2005 (Article 31(2)-(3))`.
   Old: an offence on 1 January 2004 or 7 July 2005, aged 16, life imprisonment: "reduced sentence range (years) 12 15" (and aged 11: "no criminal liability"; aged 30: "adult criminal regime applies").
   New: "not covered: offence before 8 July 2005 (...)" for each; 8 July 2005 itself is answered as before.
3. `test the ages at the edges of Articles 31 and 33 and a sentence of 365 and 366 days`.
   No answer changes: twelve new tests, all passing.
4. `name the two readings of "altmışbeş yaşını bitirmiş" in the answer at exactly age 65 (Articles 50(3) and 51(1))`.
   Old: age 65, one year, first-time: "mandatory conversion"; age 65, 3 years: "eligible for suspension, ceiling 3".
   New: the same answers inside "answer depends on how altmışbeş yaşını bitirmiş is read (...)", beside the other reading's answers ("discretionary conversion"; "not eligible for suspension").
   Other ages: unchanged.
5. `name the two readings of how Article 31(4) reaches a deaf-mute person through Article 33(1)`.
   Old: a deaf-mute person aged 18 with the court's finding: "adult criminal regime applies"; aged 16: "reduced sentence range 15 18".
   New: the same answers inside "answer depends on how Article 31(4) reaches deaf-mute persons through Article 33(1) (...)", beside the other reading's answers ("reduced sentence range 15 18"; "10 12").
   Every other case: unchanged.
6. `say which figure to enter as the base penalty (Article 31(2)-(3))`.
   Description only; no answer changes.
The next commits, 7 to 13, answer a second reading of the first six; "old" there is what the first six commits returned.

7. `do not announce two readings of "altmışbeş yaşını bitirmiş" for a sentence of more than three years (Article 51(1))`.
   Old: aged 65 with a sentence of 4 years (or 3.5): "answer depends on how altmışbeş yaşını bitirmiş is read", with "not eligible for suspension" on both sides, the two differing only in the encoding's own sentence (">= 65" against "> 65").
   New: the plain "not eligible for suspension" with the wording of the contributor's encoding.
8. `give the plain answer where a person aged 65 is refused a suspension on both readings (Article 51(1))`.
   Old: aged 65, a sentence of 3 or 2.5 years, with an earlier sentence of more than three months for an intentional offence (or with no finding of remorse): "answer depends on how altmışbeş yaşını bitirmiş is read", with "not eligible" on both sides and a different reason on each.
   New: the plain "not eligible for suspension" with the reason on the reading applied, which is true on the other reading too.
9. `say exactly which dates the deposit gives for Law No. 5377`.
   Wording of a comment and of decision R2 only; no answer changes.
10. `say in the age inputs that the answer at exactly 65 names both readings only where they differ`.
    Description only; no answer changes.
11. `say only what the deposited articles show about the words for age (Articles 50(3) and 51(1))`.
    Wording of the fork register and of the string that the answer prints for the other reading of F2; no verdict changes.
12. `state the notes and the build record as facts that can be checked`.
    Wording only.
13. `tell the person that a year is 365 days and that Article 33 is not applied to the age limits of Articles 50 and 51`.
    Descriptions only, and fork F6 in the register; no answer changes.
14. This `NOTES.md` and `encoding.json` (scope, `checks`, `cases`).

## Pointed out by the contributor

The contributor, who describes themselves as a faculty member in IT law at Boğaziçi University, pointed out the slips below in a comment on pull request #124 on 2026-12-22.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.
The entries below record two slips in our own files and what we changed, and nothing more.

- **Which questions take an offence date.**
  The Scope paragraph of this file and the `scope` field of `encoding.json` said that the encoding covers offence dates from 8 July 2005, which read as if every question took an offence date.
  Only the Article 31 question does; the Article 50 and Article 51 questions take none.
  Both sentences now say so.
  The `versions_encoded` field of `encoding.json`, which had the same wording, was changed with them.
- **What the second build is called.**
  The `command` field of `checks` in `encoding.json` called one of the two builds it compares a "merged build", and the next field, `l4_build`, called the same build an "unmerged build of the next unstable".
  It is the unmerged one, and the `command` field now says "unmerged build of the next unstable".

## Before trusting this encoding

- **Article 61(6) sentence units:** `Imposed prison duration` keeps day-denominated and calendar-year-denominated sentences separate, so a sentence of one calendar year is not entered as 365 days; but the rule that a short-term sentence is "one year or less" counts 365 days as one year (fork F4), and a fraction of a year is not accepted (R1).
- **Nobody has reviewed this encoding or Commons' review of it as a whole** (HG1 not sought); special-part offence definitions, cumulative sentencing and Law No. 5275 parole and execution rules are out of scope.
