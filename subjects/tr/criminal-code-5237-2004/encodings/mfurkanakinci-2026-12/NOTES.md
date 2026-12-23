# NOTES — Turkish Penal Code (Law No. 5237 / TCK)

The encoding was written by the contributor `mfurkanakinci` (their commit `33d092718`, unchanged).
Commons' review of 2026-12-22 added the commits listed under "Changes made on review (2026-12-22)" on top of it.
That review was made with the help of Claude, an AI model, and nobody has reviewed the encoding or these notes as a whole.
A follow-up, also made with the help of Claude, on 2026-12-23 dropped the other reading of "altmışbeş yaşını bitirmiş" (fork F2).
A reading of Turkish law in this file is a question for a Turkish lawyer, not a ruling.

## Scope

This encoding answers three questions of the person to whom the law is applied, from `../../registers/source-bundle/tr-5237-tr.txt` (Law No. 5237, *Türk Ceza Kanunu*, Official Gazette No. 25611 of 2004-10-12) and `../../registers/source-bundle/tr-5237-historical-tr.txt`.
Which sentence range or cap applies to a person under 18 (and to a deaf-mute person under 21): Articles 31(1)-(4) and 33(1), one question, which takes `is deaf and mute` and an offence date.
Article 33(1) is also applied, by default, to the "under 18" limbs of Articles 50(3) and 51(1), in the next two questions, each of which takes `is deaf and mute` right after the age (fork register F6).
Whether a short-term prison sentence must or may be converted: Article 49(2) and Articles 50(1) (only that a short-term sentence may be converted: not the choice among its six alternatives), 50(2), 50(3) and 50(4).
Whether a prison sentence may be suspended, and the supervision period: Articles 51(1) and 51(3).
Only the Article 31 question takes an offence date: it covers offence dates from 8 July 2005 (Articles 31(1)-(4) and 33(1) are that one question) and answers an earlier offence date "not covered".
The Article 50 and Article 51 questions take no offence date and answer on the text of those articles as deposited, read with Article 33(1) for a deaf-mute person.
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
| 31(4), the two sentences | 25, 30-35 | encoded | From Law No. 7593: for 15 to 17-year-olds who commit intentional homicide or aggravated injury, the court may leave the third paragraph unapplied (answer: the ranges, the one-third reduction and the caps of the third paragraph are not applied; nothing about adult status, and nothing about which rules apply instead: open question Q4); for 12 to 14-year-olds with responsibility the court may apply the third paragraph instead of the second. Both turn on the court's finding, which is one input. The second sentence does not repeat the list of offences; the encoding applies the same list to it (open question Q6). Reaches a deaf-mute person through Article 33: fork register F1. |
| 31(4)(a)-(d) | 26-29 | inert | The four matters the court weighs ("kasta dayalı kusurun ağırlığı", "güdülen amaç ve saik", "suçun işleniş şekli", "daha önceden kasıtlı bir suçtan dolayı hapis cezasına mahkûm edilmiş olma"). A judgment the law hands to the court is an input ("Article 31(4) aggravating judicial finding applies"), not asked as four facts. |
| 33(1) | 39-45 | encoded | A deaf-mute person is moved three years up in the ages of Article 31 (under 15 as under 12, 15-17 as 12-14, 18-20 as 15-17). Also applied by default to the "under 18" limbs of Articles 50(3) and 51(1), so that a deaf-mute person under 21 counts as under 18 there; the answer names the reading where the other would answer otherwise (fork register F6, open question Q3). |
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
| 50(3) | 74-77 | encoded | A first-time prison convict: 30 days or less, or one year or less where under 18 or "altmışbeş yaşını bitirmiş" at the offence: "çevrilir" (must be converted). A sentence entered as a fraction of a year is not accepted (decision R1). "Altmışbeş yaşını bitirmiş" is read as having completed 65 years, so aged 65 or over: fork register F2. |
| 50(4) | 78-80 | encoded | A prison sentence for a negligent offence, however long, may be converted to a fine under 50(1)(a); not where the negligence is conscious. |
| 50(5) | 81-82 | inert | States that after conversion the conviction is the fine or the measure. No question asks about it. |
| 50(6) | 83-87 | deferred | If, after the prosecutor's notice, the converted measure is not begun within thirty days or is not kept up, the execution judge orders the prison sentence served in whole or in part. A duty of the person with a period, which the answer "must be converted" does not mention. Not encoded by the contributor. |
| 50(7) | 88-89 | deferred | If the measure cannot be carried out for reasons outside the convict's control, the execution judge changes it. What may be done to the person after conversion; not encoded by the contributor. |
| 51(1) with (a) and (b) | 93-102 | encoded | A sentence of two years or less (three for a person under 18 or "altmışbeş yaşını bitirmiş" at the offence) may be suspended, if the person has not earlier been sentenced to more than three months for an intentional offence (input) and the court has formed the view that the person will not offend again (input). "Altmışbeş yaşını bitirmiş" is read as having completed 65 years, so aged 65 or over: fork register F2. |
| 51(2) | 103-107 | deferred | The court may make suspension conditional on full restoration or compensation of the harm, and until that is done the sentence continues to be served in the institution. The answer "eligible for suspension" does not say that the court may attach this condition. Not encoded by the contributor. |
| 51(3) | 108-109 | encoded | A supervision period of not less than one year and not more than three, and not less than the length of the sentence. |
| 51(4)(a)-(c) | 110-118 | out-of-scope | Measures the court may order during the supervision period (a training programme, supervised paid work, schooling for those under 18). They are the court's choice and describe what happens inside the period; the two questions encoded are whether suspension is available and how long the period is. |
| 51(5) | 119-124 | out-of-scope | The court may appoint an expert to guide the convict and receive quarterly reports. A step of the court's procedure; no input of the person decides it. |
| 51(6) | 125-127 | out-of-scope | The court may decide that the period passes with no obligation and no expert. The court's discretion over what is imposed inside the period, as for 51(4). |
| 51(7) | 128-131 | out-of-scope | Revocation: a new intentional offence in the period, or persistently ignoring the obligations after the execution judge's warning. Out of scope by the contributor's own decision; it would need the events of the supervision period as inputs. |
| 51(8) | 133-134 | deferred | If the period passes in line with the obligations or with good conduct, the sentence is treated as executed. The result a person wants to know; not encoded by the contributor. |

## Fork register

Each fork: the reading taken (the contributor's, kept as the default; in F6 their advice replaced it), the other reading, the words that license each.
F2 is a settled point: its other reading was dropped on 2026-12-23, and F2 describes the reading taken, names the other reading in one sentence with the reason it was dropped, and says what the drop changed in the answers.
For F1 and F6, where the two readings give different answers, the answer of the question that the seat asks says which reading it applies and gives both answers (constructors `answer depends on how ... is read` in `tr-5237-domain.l4`; the wording of the readings is in `tr-5237-rules.l4`), so that no answer reads one reading as settled law.
For F3 to F5 the answer does not name the reading: it is stated here and, where the `@desc` of the question mentions it, there.
Nothing in the deposit settles any of these: no commentary and no decision is deposited.

**F1. Does the court's finding under Article 31(4) reach a deaf-mute person through Article 33(1)?**
Taken (default): yes.
A deaf-mute person aged 18 to 20 is treated as a 15 to 17-year-old, so the court may leave the third paragraph unapplied; one aged 15 to 17 is treated as a 12 to 14-year-old, so the court may apply the third paragraph instead of the second.
Licence: Article 33(1) extends "Bu Kanunun ... hükümleri" (the provisions of this Code) about each younger age group to the deaf-mute person three years older (lines 39-45), and Article 31(4) is a provision of this Code about 15 to 17-year-olds and about 12 to 14-year-olds (lines 25-35).
Other reading: no.
The range of the second or third paragraph then applies to the deaf-mute person whatever the court's finding.
Licence: Article 31(4) only makes a harsher sentence possible, as a power of the court ("uygulanmayabilir", "uygulanabilir"); it was added in 2026 (line 25), and Article 33(1) carries no amendment note in the deposit (lines 37-45).
The argument for this reading is that a provision that takes a protection away need not travel with the provisions that give one, and that such a power is not among the "provisions relating to" the younger groups that Article 33(1) extends.
Answers differ only for a deaf-mute person aged 18 to 20, or aged 15 to 17 with the capacity finding, at an offence from 18 August 2026 of the kind listed in 31(4), with the finding made: tests in `tr-5237-tests-review.l4`.

**F2. "Altmışbeş yaşını bitirmiş" (Articles 50(3) and 51(1)): having completed 65, so aged 65 or over (a settled point since 2026-12-23).**
Taken: aged 65 or over.
Both articles use the same words (lines 76 and 95), and the encoding gives the same threshold to both.
The age input is the completed age on the date of the offence, so a person aged 65 counts and a person aged 64 does not.
On the contributor's advice (their comments on pull requests #124 and #167), "altmışbeş yaşını bitirmiş" means having completed 65 years of age, the same as "doldurmuş", and the right condition is `age >= 65`.
We have not read any of the decisions they cite; they are listed here as they gave them, so that a Turkish lawyer can check them.
Cited by them for the wording: Yargıtay 17. CD E. 2015/2854, K. 2015/4177, 18 June 2015 (Article 50(3)); 3. CD E. 2016/12204, K. 2017/5863, 8 May 2017 (Article 51(1)); 7. CD E. 2022/4636, K. 2026/3772, 1 April 2026 (Article 51(1)), which by their account quotes the statutory wording in point 2 and then uses "65 yaşını doldurmuş" when it applies the three-year ceiling.
Cited by them for the boundary: 3. CD E. 2020/6144, K. 2020/9088, 9 July 2020, by their account a defendant born on 15 December 1951 who offended on 10 September 2017, so aged 65, where the Chamber accepted the Ministry of Justice's request for reversal in the interest of the law, which argued that conversion under Article 50(3) was mandatory; 4. CD E. 2023/16541, K. 2024/801, 23 January 2024, by their account Article 50(3) applied to a defendant born on 8 January 1956 who offended on 10 December 2021, again aged 65; 3. CD E. 2019/17857, K. 2020/2394, 10 February 2020, by their account on the other side of the boundary: the offence was 15 days before the defendant's 65th birthday, and suspending a sentence of two years, five months and five days contravened Article 51(1).
Their links are in "Pointed out by the contributor" below.
Nothing in the deposit settles the word either way: in the five articles deposited (31, 33, 49, 50 and 51), the Code says "doldurmuş" or "doldurmamış" for the other ages it names in terms of completed years (12, 15, 18 and 21: for example lines 6 and 75, "oniki yaşını doldurmamış", "onsekiz yaşını doldurmamış") and "bitirmiş" only for 65 (lines 76 and 95).
Article 51(4)(c) (line 115) says "Onsekiz yaşından küçük", a third wording for under 18, so the choice of word does not follow one pattern even in the deposit.
What the Code says in the articles that are not deposited is not known here.
The other reading, "older than 65", under which a person aged exactly 65 does not count, rested only on the different word, and was dropped on 2026-12-23 together with the answer that named both readings at exactly 65 (decided by Claude 2026-12-23, pending Meng's review; assumed, not ruled), because the contributor sees no reason to keep either.
What that did to the answer: at exactly age 65 the answers of Article 50(3) and Article 51(1) were a nested answer that named both readings, and are now the plain answer of the reading taken.
For a first-time convict with a sentence of one year, "mandatory conversion" instead of that beside "discretionary conversion"; for a sentence of three years, "eligible for suspension" with the ceiling 3 instead of that beside "not eligible for suspension"; for a sentence of two years or of one and a half, the ceiling 3 instead of the ceiling 3 beside the ceiling 2.
The same holds for a deaf-mute person aged exactly 65, because Article 33(1) reaches a deaf-mute person under 21 only (fork F6), so the answer there is plain too.
Every other age, and every sentence at 65 that was already answered plainly (30 days or less, more than one year, an earlier prison sentence, more than three years, an earlier sentence of more than three months for an intentional offence, no finding of remorse), is unchanged.
The refusal over the ceiling of Article 51(1) has one text, whatever the age: "imposed sentence exceeds statutory ceiling (2 years, or 3 years for age < 18 or >= 65; for a deaf and mute person under 21, see Article 33(1))" (`tr-5237-rules.l4`, `ceilingText`).
Tests at 64, 65 and 66 for both articles are in `tr-5237-tests-review.l4`.

**F3. "May" and "must" are one answer (Article 31(1) and (2)).**
Under 12, security measures "uygulanabilir" (may be applied) and prosecution is barred (31(1), lines 7-8).
From 12 to 14 without the capacity finding, they "hükmolunur" (must be ordered, 31(2), line 12).
The encoding answers both "no criminal liability: child-specific security measures only", which says neither "may" nor "must", and nothing about prosecution.
What the answer therefore says: no criminal responsibility, with security measures as the other consequence, without saying whether they may or must be ordered.
Not changed: a separate answer for each would change a constructor that the contributor's tests assert (`tr-5237-tests.l4`, lines 12, 13 and 31), and what an answer says to the person is a choice for the people who review the encoding.
The answer for a 15 to 17-year-old under a finding was joined with the answer for an adult, and was split from it on 2026-12-22 (decision R5); the may/must join of this fork is not changed, for the reason above.

**F4. One year is 365 days.**
Taken (default, the contributor's `isShortTerm`): a sentence of 365 days is "bir yıl veya daha az" (Article 49(2), line 51, and Article 50(3), line 76); 366 days is more.
Other reading: a year counted by the calendar (366 days in a leap year) or by months, so that 366 days may be one year.
The encoding cites Article 61(6) for the counting of days, months and years, but Article 61 is not deposited, so neither reading is supported by a deposited text.
Answers differ for a sentence of exactly 366 days (and of days between, if the counting were by months); the answer does not name this reading.
It is recorded here and in the tests (`tr-5237-tests-review.l4`, the 365 and 366 day tests, whose comments say so); it is not shown in the answer (the answer-naming shape of decision R3 is used for F1 and F6 only).

**F5. The court's finding under Article 31(4), and the four matters (a)-(d), are one input.**
Taken: the court's finding is a fact the person can state ("the court applied Article 31(4)").
Other reading: the four matters are facts the person can state and the encoding should decide.
Licence for the one taken: Article 31(4) says the court weighs "hususlarından biri ya da birkaçı" (one or several of the matters), which is a judgment, not a test.
The guide's rule that a judgment the law hands to someone else is an input applies (`ENCODING-GUIDE.md`, section 4).

**F6. Does Article 33(1) move the "under 18" limbs of Articles 50(3) and 51(1) for a deaf-mute person?**
Taken (default, since 2026-12-22): yes.
Decided by Claude 2026-12-22, pending Meng's review, on the contributor's advice (comment on pull request #124, 2026-12-22), citing the three Yargıtay decisions they name: 17. CD, 16.04.2019, E. 2019/3946, K. 2019/5566; 13. CD E. 2015/5546, K. 2016/10119; 6. CD E. 2021/9660, K. 2021/7674; decisions not read by us.
One other decision, 2. CD E. 2023/8192, K. 2025/1630, was first found paraphrased on a law-firm page (barandogan.av.tr, dated 2 February 2026) as applying the shift to Art. 50(3); we have not read it, and as far as our source check of 2026-12-22 found, the page does not mention Art. 51 or "erteleme".
In the contributor's comment on pull request #167 they say that this decision is available in full and confirms the same application of Article 50(3) in its point 1; that is their statement, and we have not read it.
The same comment says what each of the four decisions applied, as follows; it is their account, and we have not read any of the four (their links are in "Pointed out by the contributor").
17. CD E. 2019/3946, K. 2019/5566 (16 April 2019), which they call the most useful because it addresses both provisions: in point B/1, a sentence of two years and one month for theft was within the three-year ceiling of Article 51(1) by operation of Article 33, and the Chamber reversed because the trial court gave no reason for not suspending it; in point B/2, on a separate count of workplace trespass, conversion was mandatory under Articles 50(3) and 50(1) through Article 33(1).
13. CD E. 2015/5546, K. 2016/10119 (31 May 2016): point 1 identifies the defendant as having completed 18 but not 21 at the offence, and the Chamber applied Article 33(1) and held conversion under Article 50(3) mandatory, since the defendant had no earlier prison sentence.
6. CD E. 2021/9660, K. 2021/7674 (21 April 2021): in point 2, a further ground stated on the trial court's own findings ("kabule göre"), the Chamber held that the final clause of Article 33 required Articles 31(3) and 50(3) to be applied to a defendant who was deaf and mute and under 21.
2. CD E. 2023/8192, K. 2025/1630 (5 February 2025): the same application of Article 50(3), in point 1.
They say that, of the four, only the first directly addresses the three-year suspension ceiling of Article 51(1), and that all four support mandatory conversion under Article 50(3).
Article 33(1) extends "Bu Kanunun ... hükümleri" about persons aged 15 to 17 to deaf-mute persons aged 18 to 20 (lines 39-45), and Articles 50(3) and 51(1) have a limb for a person who has not completed 18 ("onsekiz yaşını doldurmamış", lines 75 and 94-95).
So a deaf-mute person under 21 counts as under 18 in both questions.
Other reading: no.
A deaf-mute person counts at the age they have in the Article 50 and Article 51 questions, and Article 33(1) is applied to Article 31 only; this was the contributor's original reading and the encoding's until 2026-12-22, and it stays in the register as the reading that their advice above replaced as the default.
Licence for it: Articles 50 and 51 do not mention deaf-mute persons or Article 33 (lines 53-134), and no deposited text says how Article 33(1) applies outside Article 31.
Article 33(1) carries over the provisions about three closed age groups (under 12, 12 to 14, and 15 to 17; lines 39-45), while the limb of Articles 50(3) and 51(1) is "onsekiz yaşını doldurmamış" (under 18), which covers everyone under 18 and is not worded as a provision about 15 to 17-year-olds.
The deposit does not settle it either way: Articles 31(2)-(4) do not mention Article 33 (lines 6-35) and the encoding applies Article 33(1) to them, and Article 33(1) opens with "Bu Kanunun" (line 39), the words of this Code as a whole.
Answers differ only for a deaf-mute person aged 18 to 20: a sentence of one year or less, with no earlier prison sentence, is converted ("must", Article 50(3)) on the default and "may" on the other reading; a sentence of more than two and at most three years may be suspended on the default and not on the other (Article 51(1)); a sentence of two years or less may be suspended on both, with a stated ceiling of three years on the default and of two on the other.
Where both readings refuse, the answer is plain and names no reading: a deaf-mute person aged 18 to 20 with a sentence of more than two and at most three years, and an earlier sentence of more than three months for an intentional offence or no finding of remorse, is told that reason; before 2026-12-22 the answer said that the sentence exceeded the ceiling.
The answer names the reading where they differ: `answer depends on how Article 33(1) is read for the age limit of Article 50(3) (the text leaves it open)` and its Article 51(1) twin, with the other reading's answer beside it; tests in `tr-5237-tests-readings.l4`.
Both questions take `is deaf and mute` right after the age.
How the other reading is carried: as the other answer inside the nested answer, and here in the register; not as a second input (decision R3; decided by Claude 2026-12-22, pending Meng's review).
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
- **R3. The readings F1 and F6 are shown in the answer, not asked as inputs.**
  An extra input would have changed every call of the exported questions and every test.
  The cost: where the readings differ (a deaf-mute person under a finding, and a deaf-mute person aged 18 to 20 in the Article 50 and Article 51 questions), the answer is a nested answer (the reading applied, its answer, the other reading, its answer), not a plain one.
  The reading of F2 was shown in the same way until 2026-12-23, when the other reading was dropped (fork F2).
  The contributor's two tests at exactly age 65 (`tr-5237-tests.l4`, the Article 50 test and the Article 51 test with 3 years) expect the plain answer, as they were written.
- **R4. F3 (may and must) is noted, not changed** (reasons under F3).
- **R5. A 15 to 17-year-old under a finding of Article 31(4) is not answered as an adult** (2026-12-22, after the contributor's comment on pull request #124).
  The first sentence says that the provisions of the third paragraph "uygulanmayabilir" (lines 32-33) and nothing else: not that the person becomes an adult, and not which rules apply instead (Q4).
  The answer for such a person is now `Article 31(3) not applied (Article 31(4) finding): no range, reduction or cap of Article 31(3) is given`; a person aged 18 or over (and a deaf-mute person aged 21 or over) still gets the adult answer.
  The adult answer was renamed from `adult criminal regime applies (or Art. 31(4) judicial exception invoked)` to `adult criminal regime applies`, because Article 31(4) does not apply to an adult and the old name said that it was invoked for every adult (decided by Claude 2026-12-22, pending Meng's review; names only, no verdict changed).
- **R6. A deaf-mute person aged 18 to 20 counts as under 18 in the Article 50 and Article 51 questions by default** (2026-12-22): fork F6.

## Answer table

Article 31(2) and (3): the range (years) when the offence requires aggravated life imprisonment or life imprisonment, and the cap on any other prison sentence, which is halved (31(2)) or reduced by a third (31(3)) before the cap applies.
"Before" is Law No. 5377 Art. 5 (`tr-5237-historical-tr.txt` lines 7-25); "from 18 August 2026" is Law No. 7593 Art. 2 as it stands in the consolidated text (`tr-5237-tr.txt` lines 14-24; historical lines 31-37).

| Age group (and a deaf-mute person three years older) | Aggravated life imprisonment, before | from 18 Aug 2026 | Life imprisonment, before | from 18 Aug 2026 | Cap on other sentences, before | from 18 Aug 2026 |
|---|---|---|---|---|---|---|
| 12-14, with the capacity finding (31(2)) | 12-15 | 13-18 | 9-11 | 10-12 | 7 | 9 |
| 15-17 (31(3)) | 18-24 | 19-27 | 12-15 | 15-18 | 12 | 15 |

Article 50(3): 30 days or less, or one year or less for a person under 18 (a deaf-mute person under 21: fork F6) or aged 65 or over ("altmışbeş yaşını bitirmiş": fork F2), with no earlier prison sentence: must be converted.
Article 51(1): suspension for a sentence of 2 years or less; 3 years for a person under 18 (a deaf-mute person under 21: fork F6) or aged 65 or over ("altmışbeş yaşını bitirmiş": fork F2); supervision period at least 1 year and at most 3, never less than the sentence (51(3)).

## Checks

Run on 2026-12-23, from this folder, with a limit of 15 minutes and 4 GB of memory on each run.
The contributor's `checks.command`, `L4=l4 L4_MAIN=l4 ./check.sh`, runs one binary twice, so its "identical on main" compared a binary with itself.
What was compared on review: `check.sh` with an unstable build as `L4` (`l4 --version` prints `dev`; the file is dated 18 December 2026) against main `1.7.119 (main, 48f25ea, 2026-12-20)` as `L4_MAIN`; and `check.sh` with an unmerged build of the next unstable as `L4` (`--version` prints `dev`) against the same main build.
Both runs: **6 modules; 0 errors; 123 assertions satisfied (34 in `tr-5237-tests.l4`, 56 in `tr-5237-tests-review.l4`, 33 in `tr-5237-tests-readings.l4`), 0 failed, 0 refused; every main column the same; check.sh exit 0.**
No assertion is expected to fail.
The counts do not see a different `#TRACE` outcome (there are no traces), and they compare counts, not which assertion passes.
- Source references: `srcrefs.py check --strict --refs ../../registers/source-bundle/tr-5237-tr.txt *.l4`: 87 src: lines, 10 runs, 8 locators, 0 problems (the script is the copy in `.claude/skills/encoding-a-subject/assets/`).

## Open questions for a Turkish lawyer

- **Q1.** F1: does Article 31(4) reach a deaf-mute person through Article 33(1)?
- **Q2.** F2: "altmışbeş yaşını bitirmiş": 65 or over, or older than 65? *Answered 2026-12-23 on the contributor's advice (decided by Claude, pending Meng's review; assumed, not ruled): having completed 65, so aged 65 or over; the decisions they cite are listed in fork F2 and are not read by us. A Turkish lawyer should confirm it.*
- **Q3.** Does Article 33(1) also move the "under 18" limbs of Articles 50(3) and 51(1) for a deaf-mute person under 21? The encoding says yes by default, on the contributor's advice, citing the three Yargıtay decisions they name (17. CD, 16.04.2019, E. 2019/3946, K. 2019/5566; 13. CD E. 2015/5546, K. 2016/10119; 6. CD E. 2021/9660, K. 2021/7674); a fourth, 2. CD E. 2023/8192, K. 2025/1630, was first found paraphrased on a law-firm page (barandogan.av.tr, dated 2 February 2026) as applying the shift to Art. 50(3); the answer names the reading (fork register F6). *Where the decisions can be read: answered by the links in the contributor's comment on pull request #167, which also says what each of the four applied (fork F6, their account). We have not read any of the four, and the question of law stays for a Turkish lawyer.*
- **Q4.** When the court does not apply the third paragraph (Article 31(4), first sentence), which provisions apply? The encoding answers that the ranges, the reduction and the caps of the third paragraph are not applied, and says nothing else; the text says only that the third paragraph "uygulanmayabilir".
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

Each change is one commit on top of the contributor's commit; the old answer is what the contributor's encoding returned, the new is what it returned when the commit was made.
Items 4, 7, 8, 10 and 11 describe the answer that named two readings of "altmışbeş yaşını bitirmiş" at exactly age 65; that answer was removed on 2026-12-23 (fork F2).
Of the answers that these items call new, only item 4's (the two readings named in one answer) is no longer returned.
The plain refusals that items 7 and 8 call new are still returned: only the answer that named two readings was removed from those two items.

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
    Descriptions only, and fork F6 in the register; no answer changes. The reading of F6 and the descriptions were changed again by items 15 to 20.
14. This `NOTES.md` and `encoding.json` (scope, `checks`, `cases`).

The next commits, 15 to 26, follow the contributor's comment on pull request #124 (2026-12-22); "old" there is what commit 14 returned.

15. `add an input for a deaf-mute person to the Article 50 and Article 51 questions`.
    Both questions take `is deaf and mute` right after the age; the two fact records, the seat and every call in the test files carry it.
    No answer changed: nothing read the input yet.
16. `add tests for Article 33(1) at the age limits of Articles 50(3) and 51(1), and for the answer to a finding under Article 31(4)`.
    New file `tr-5237-tests-readings.l4` (33 assertions, from the words of the articles); three assertions of the older files expected the adult answer for a person under 18 under a finding and were changed with them.
17. `read Article 33(1) as reaching the under-18 limb of Articles 50(3) and 51(1), and say so in the answer` (fork F6).
    Old: a deaf-mute person aged 19, one year, first sentence: "discretionary conversion"; three years, remorse: "not eligible for suspension"; two years: "eligible for suspension" with a ceiling of 2.
    New: nested answers naming the reading, with "mandatory conversion"; "eligible for suspension (erteleme)" 3 3 3; and "eligible" with a ceiling of 3, as the reading applied.
    Ages 17 and 21 of a deaf-mute person, a hearing person of 19, and every sentence on which the readings agree and give the same reason: unchanged.
    Where both readings refuse for different reasons (a deaf-mute person aged 18 to 20 with more than two and up to three years, and an earlier sentence of more than three months for an intentional offence, or no finding of remorse), the plain answer now gives that reason; it said before that the sentence exceeded the ceiling.
18. `answer a finding under Article 31(4) without saying that the person is an adult` (decision R5).
    Old: aged 15 to 17 with the finding: "adult criminal regime applies (or Art. 31(4) judicial exception invoked)"; a deaf-mute person aged 18 to 20 on the default reading of F1: the same, inside the nested answer.
    New: "Article 31(3) not applied (Article 31(4) finding): no range, reduction or cap of Article 31(3) is given" in both places.
    Aged 18 or over, and a deaf-mute person aged 21 or over: unchanged.
19. This `NOTES.md` and `encoding.json` (scope, `cases`, `checks`), the descriptions of the five seat inputs concerned (the age and `is deaf and mute` of the Article 50 and Article 51 questions, and the Article 31(4) finding), and the quoted lines of the deposit above the two `@ref`s that cite Article 33(1). No answer changes.
20. `say which question takes which input in the scope of the notes and of encoding.json`.
    Words only: Articles 31(1)-(4) and 33(1) are one question, under the offence-date limit; the Article 50 and Article 51 questions take `is deaf and mute` and no offence date. No answer changes.
21. `say in the notes whose reading each choice follows, and ask for a source on the 65-year reading`.
    Wording of the notes: the contributor's advice on F6 and F2, and a question for them in Q2. No answer changes.
22. `cite the comment where the contributor describes themselves, and the comment that raised the points`.
    Wording of the notes only. No answer changes.
23. `say which ages the new answer to a finding under Article 31(4) is given for`.
    A comment in `tr-5237-domain.l4` only. No answer changes.
24. This `NOTES.md`: the other Yargıtay decision, 2. CD E. 2023/8192, in Q3, the three closed age groups of Article 33(1) and the refusal reason in F6, the reason in R5, and the line numbers, counts and lists that earlier commits had made untrue (F3, F4, the opening of the fork register, items 17 and 19, and this list). No answer changes.
25. `rename the answer for an adult so that it does not say Article 31(4) was invoked` (decision R5), and this `NOTES.md`.
    Old: a person aged 18 or over, or a deaf-mute person aged 21 or over, with or without the finding: "adult criminal regime applies (or Art. 31(4) judicial exception invoked)".
    New: "adult criminal regime applies". Names only; no verdict changes.
26. `say in plainer words who decides what an answer says, and what was not read`.
    Wording of the notes only. No answer changes.

## Pointed out by the contributor

The contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), raised the points below in a comment on pull request #124 on 2026-12-22.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.
Each entry below names a point of that comment and what we changed for it.
We have not read the decisions they cite.

- **Which questions take an offence date.**
  The Scope paragraph of this file and the `scope` field of `encoding.json` said that the encoding covers offence dates from 8 July 2005, which read as if every question took an offence date.
  Only the Article 31 question does; the Article 50 and Article 51 questions take none.
  Both sentences now say so.
  The `versions_encoded` field of `encoding.json`, which had the same wording, was changed with them.
- **What the second build is called.**
  The `command` field of `checks` in `encoding.json` called one of the two builds it compares a "merged build", and the next field, `l4_build`, called the same build an "unmerged build of the next unstable".
  It is the unmerged one, and the `command` field now says "unmerged build of the next unstable".
- **Fork F6, point 4 of their comment on pull request #124, 2026-12-22: Article 33(1) and the "under 18" limbs of Articles 50(3) and 51(1).**
  They say that Yargıtay applies the shift of Article 33 to both articles for a deaf-mute person aged 18 to 20, and that this corrects the original encoding as well, citing 17. CD, 16.04.2019, E. 2019/3946, K. 2019/5566, and, "see also", 13. CD E. 2015/5546, K. 2016/10119, and 6. CD E. 2021/9660, K. 2021/7674; we have not read those decisions.
  We changed: the Article 50 and Article 51 questions take `is deaf and mute` right after the age, and a deaf-mute person under 21 counts as under 18 in both by default.
  Where the other reading would answer otherwise (a deaf-mute person aged 18 to 20), the answer says which reading it applies and gives both.
  Old answer, for a deaf-mute person aged 19 with a sentence of one year, a first sentence, no fine alternative and no negligence: "discretionary conversion to alternative sanction (Article 50(1))".
  New answer: "answer depends on how Article 33(1) is read for the age limit of Article 50(3) (the text leaves it open)", with "mandatory conversion to alternative sanction (Article 50(3))" as the reading applied and "discretionary conversion" as the other.
  Old answer, for the same person with a sentence of three years, no earlier sentence and a finding of remorse: "not eligible for suspension" (over the ceiling of two years).
  New answer: the nested answer of Article 51(1), with "eligible for suspension (erteleme)" 3 3 3 as the reading applied.
  Every caller of the two questions passes one more argument (see fork F6 and the changes below).
- **Fork F2, point 3 of their comment on pull request #124, 2026-12-22: "altmışbeş yaşını bitirmiş".**
  They say that settled Yargıtay case law reads it as having completed 65, citing 17. CD E. 2015/2854, K. 2015/4177; 3. CD E. 2016/12204, K. 2017/5863; and 7. CD E. 2022/4636, K. 2026/3772, and that the two-reading answer at exactly 65 can be dropped; we have not read those decisions.
  We changed nothing in the answers at the time: our default already was "aged 65 or over".
  Their source is recorded in fork F2.
  On 2026-12-23 we dropped the other reading and the answer that named both at exactly 65, after their reply on pull request #167 (below, and fork F2).
- **Article 31(4), point 5 of their comment on pull request #124, 2026-12-22: only the reduction of Article 31(3) is withheld.**
  They say that withholding the Article 31(3) reduction does not remove juvenile status as a whole.
  We changed: the answer for a 15 to 17-year-old under a finding no longer says "adult criminal regime applies (or Art. 31(4) judicial exception invoked)".
  It is now "Article 31(3) not applied (Article 31(4) finding): no range, reduction or cap of Article 31(3) is given", which says nothing about adult status and nothing about which rules apply instead (decision R5).
  A person aged 18 or over still gets the adult answer, now called "adult criminal regime applies" (decision R5).

- **Their reply on pull request #167, 2026-12-22: the text of the Article 51 ceiling, and the decisions.**
  They agree with the defaults of F2 and F6 and with the answer of R5 (Article 31(4)), and are happy for the pull request to be merged.
  They point out that the answer for a sentence over the ceiling said "age < 18 or >= 65", which leaves out a deaf-mute person under 21, to whom the three-year ceiling applies by default (fork F6).
  We changed: the text now ends "; for a deaf and mute person under 21, see Article 33(1))", in the rules, in the tests that quote it, and in the description of the age input of the Article 51 question; no verdict changed.
  They give these decisions on the portal of the Ministry of Justice, which we have not read.
  They also say what each of the four decisions for Article 33(1) applied, and that only the first directly addresses the three-year suspension ceiling while all four support mandatory conversion under Article 50(3); fork F6 has their account, and we have not read the decisions.
  For Article 33(1): 17. CD E. 2019/3946, K. 2019/5566 (https://mevzuat.adalet.gov.tr/ictihat/521202700); 13. CD E. 2015/5546, K. 2016/10119 (https://mevzuat.adalet.gov.tr/ictihat/201869800); 6. CD E. 2021/9660, K. 2021/7674 (https://mevzuat.adalet.gov.tr/ictihat/658091100); 2. CD E. 2023/8192, K. 2025/1630 (https://mevzuat.adalet.gov.tr/ictihat/1146240500).
  For "altmışbeş yaşını bitirmiş": 17. CD E. 2015/2854, K. 2015/4177 (https://mevzuat.adalet.gov.tr/ictihat/178675200); 3. CD E. 2016/12204, K. 2017/5863 (https://mevzuat.adalet.gov.tr/ictihat/335635500); 7. CD E. 2022/4636, K. 2026/3772 (https://mevzuat.adalet.gov.tr/ictihat/1220808400); 3. CD E. 2020/6144, K. 2020/9088 (https://mevzuat.adalet.gov.tr/ictihat/608150900); 4. CD E. 2023/16541, K. 2024/801 (https://mevzuat.adalet.gov.tr/ictihat/996966500); 3. CD E. 2019/17857, K. 2020/2394 (https://mevzuat.adalet.gov.tr/ictihat/584313500).
  They see no reason to keep the reading "older than 65", or the answer that names both readings at exactly 65, and say that this can be done separately.
  We did that in a follow-up on 2026-12-23 (decided by Claude 2026-12-23, pending Meng's review; assumed, not ruled): fork F2 has what it changed.
  They also name three further decisions on the boundary itself and describe each; fork F2 lists them as theirs, and we have not read them.

## Before trusting this encoding

- **Article 61(6) sentence units:** `Imposed prison duration` keeps day-denominated and calendar-year-denominated sentences separate, so a sentence of one calendar year is not entered as 365 days; but the rule that a short-term sentence is "one year or less" counts 365 days as one year (fork F4), and a fraction of a year is not accepted (R1).
- **Nobody has reviewed this encoding or Commons' review of it as a whole** (HG1 not sought); special-part offence definitions, cumulative sentencing and Law No. 5275 parole and execution rules are out of scope.
