# Notes: Minimum Wage Law 5747-1987 (row IL-32, run IL-32-20261008, agent enc-il-32)

Status: draft.
No domain expert has read this against the source.
The text is the unofficial Wikisource consolidation deposited at `../../registers/source-bundle/minimum-wage-law-5747-1987.he.wiki.txt` (sha256 `d74633b3e230f83e486642c2815a81fe98b3259450ee85f01bc6f1b972ef78f5`, amendments to 5778).

## Seat

**The employee.** The rules decide the minimum monthly, daily or hourly wage they must be paid, and which pay counts towards it. The author recorded no seat; this one was worked out from the rules on 23 December 2026.

## 1. What is encoded and what is not

Encoded, from the Hebrew text: the three minimum wages of s 1 (monthly as 47.5 percent of the average wage, daily as a 25th or a 21 2/3rd, hourly on the 182 hours of the extension order of 2018, or as the 186th that the Law prints for an employee whom the order leaves out; the daily and hourly fractions also as they stood before, section 3b), the right of s 2(a) by pay basis, the part-time proportion of s 2(b), the reduction for absence of s 2(c), the pay components that count in s 3, the non-reduction rule of s 5, and the two amounts printed in s 21 (reached by the dated lookup since v0.1.1).
Taken as published inputs, in their own clearly marked module (`mw-il32-published-figures.l4`): the shekel amounts since 1 April 2025 (6,247.67 and 6,443.85) and the average wage of 13,566, all reused from row IL-05 with its provenance; nothing was fetched by this row.
Refused by name: the rate for an employee under 18 (s 16 regulations), for an employee in a class covered by s 17 regulations, any daily or hourly part-time proportion, any date before 1 April 1987, from 1 April 1988 to 31 March 2025 and from 1 April 2027.

The Law itself contains no youth rate, no apprentice rate and no age band expressed as a fraction.
Section 16 delegates all of that to regulations, which are not deposited, so the brief's "youth and apprentice rates and the age bands the Law sets as fractions" has nothing to encode: the Law sets none.
The only shekel amounts the Law prints are 525 and 551 of s 21 (1987).

## 2. Coverage table

Source lines are in the deposited file.

| Provision | Heading | Disposition | Where |
|---|---|---|---|
| s 1 (lines 11-22) | definitions of bodies of law, the Minister | out-of-scope | cross-references to other Laws, with no operative content for the minimum |
| s 1 "היום הקובע", "המדד" (21-22) | repealed definitions | inert | the text says "(נמחקה)" |
| s 1 "שכר מינימום" (23) | monthly minimum wage | encoded | `mw-s1-definitions.l4`; the average wage is an input; the increases under s 4 arrive through the published figure |
| s 1 "שכר מינימום יומי" (24) | daily | encoded by day: a 25th for every week before 1 April 1997; without the floor that regulations of 1998 add, which the answer says in words | `mw-s1-definitions.l4`, `mw-il32-answers.l4`, sections 3b and 3d |
| s 1 "שכר מינימום לשעה" (25) | hourly | encoded by day: a 200th before 1 April 1997, a 191st to 30 June 1997, a 186th from 1 July 1997; and beside it the 182 hours of clause 2.8 of the extension order of 2018 | `mw-s1-definitions.l4`, section 3b, fork F14 |
| s 2(a) (28) | the right, full position, age 18 | encoded | `mw-s2-the-right.l4`, forks F13, F14 |
| s 2(b) (29) | part-time proportion | encoded (monthly basis; others refused) | `mw-s2-the-right.l4`, forks F1, F10, F14 |
| s 2(c) (30) | absence | encoded | `mw-s2-the-right.l4`, fork F5 |
| s 3(a) (33) | the pay for a regular working day | encoded | `mw-s3-pay-that-counts.l4` |
| s 3(b)(1)-(3), proviso (35-37, 40) | components that count and do not | encoded | same |
| s 3(b)(4), (5), (c), (e), (f) | repealed | inert | "(פקעה)", "(בוטל)" |
| s 3(d) (42) | pay not by components (1), (2) | encoded | same, fork F2 |
| s 4 (47) | increase by collective-agreement rates | out-of-scope as a rule; carried by the published figure | the increases are the Minister's notices (s 6(3)), not held except through the 2025 and 2026 figures |
| s 5 (50) | no reduction on update | encoded | `mw-s1-definitions.l4` |
| s 6 (54-58) | publication by the Minister | inert; it is why the figures are published inputs | `mw-il32-published-figures.l4` |
| s 6A (60-65) | the actual employer | out-of-scope | liability of a second person, not the amount |
| s 6B (67-75) | notice at the workplace | out-of-scope | a duty to post a notice; no amount |
| s 7 (77) | right to sue | out-of-scope | procedure |
| s 7A (80) | protection of a complainant | out-of-scope | not about the amount |
| s 7B (83-89) | presumptions | out-of-scope | evidentiary presumptions in proceedings against an employer; they decide who proves non-payment, not what is owed |
| s 8, 8A (91, 94) | enlarged compensation; injunction | out-of-scope | remedies |
| s 9 (97) | limit on a claim | out-of-scope | no claim to a raise above the minimum merely because it rose |
| s 10 (100) | average wage | out-of-scope | adjustments of wages tied to the average wage |
| s 11 (104) | saving of rights | inert | the Law adds to other rights; the encoding computes only the statutory floor |
| s 12 (107) | no waiver or contracting out | inert | the floor is computed from the Law whatever a contract says |
| s 13 (110) | the State as employer | inert | no separate rule: the State is an employer like any other |
| s 14, 14A (113-118) | penalties | out-of-scope | punishments, under Penal Law s 61, not deposited |
| s 15-15D (120-144) | managers' liability, limitation, inspectors, obstruction, public authorities | out-of-scope | enforcement |
| s 16 (146-148) | working youth | refused by name | regulations not held |
| s 17 (150-153) | sheltered workshops, people with limitations | refused by name | regulations not held |
| s 18(a)-(c) (155-162) | regulations | refused by name where they would change an amount | s 18(b)(1), (2) pay not by month, day or hour: not held; s 18(c) supplementary rules: the regulations of 5759-1998 on the daily minimum wage are deposited and not computed, which the daily answer says (section 3d) |
| s 18A (164) | jurisdiction | out-of-scope | labour court |
| s 19 (167) | merged text | inert | editorial |
| s 20 (170) | commencement 1 April 1987 | encoded for the daily and hourly fractions, which are refused for an earlier day; a month's minimum for an earlier day is refused as having no source | `mw-s1-definitions.l4` |
| s 21 (173-177) | transitional amounts | encoded; the dated lookup `the full monthly minimum wage ... on` DAY reaches them (v0.1.1): 525 from 1 April 1987, 551 by its own name only: the dated lookup declines from 1 October 1987 to 31 March 1988, because s 21(a)(2) does not detract from s 4 and the notices of an increase are not held (F6, v0.2.1) | `mw-s1-definitions.l4`, `mw-il32-published-figures.l4` |

No row is left deferred.

## 3. Fork register

All forks below are "ruled by Meng 2026-10-08 (SHRUG)" as a policy, except F13 and F14, which answer on one reading (sections 3a and 3c; decided by Claude 2027-01-02, pending Meng's review). The policy is: one named switch, default decline, other readings kept and tested, the default answering where the readings agree.
Forks marked "assumed, not ruled" are choices of this row, to be reverted alone if wrong.

| Fork | Question | Readings | Default |
|---|---|---|---|
| F1 | How is "the fraction of his position" (s 2(b), line 29) measured by hours? | A: hours worked over the hours of a full position customary at the workplace (s 2(a): "כנהוג במקום עבודתו"); B: hours worked over the full month that the hourly minimum wage is worked out on, the order's 182 hours or section 1's 186, which were 200 before 1 April 1997 (F14, section 3b) | decline where they differ; the fraction is capped at 1, so they agree when the full position is as many hours as that full month, or when the employee works at least as many hours as the longer of the two |
| F2 | When does s 3(d) (line 42) apply? | P: only a pay with neither a basic or combined wage nor a cost-of-living supplement; L: a pay lacking either of them | decline where the two amounts differ (a basic wage plus a fixed supplement and no cost-of-living supplement differ: 5,800 against 5,000) |
| F3 | Does a component the text neither lists nor excludes count (line 34 lists a closed set)? | it counts; it does not count | decline where counting changes the amount |
| F4 | Is a daily wage defined for a week of other than five or six days? | the text defines only those two | no fork: the working week is a two-valued input, so the question cannot be asked |
| F5 | In what unit is the time of absence measured (s 2(c), line 30)? | days; hours; working time | the caller supplies the fraction; the unit is the caller's (assumed, not ruled) |
| F6 | How long does a published figure hold? | until the next 1 April; until a notice | assumed, not ruled: a figure published for 1 April holds to 31 March 1 year later, as IL-05 recorded no change in between, and the 525 of s 21(a)(1) from 1 April to 30 September 1987; the dates from 1 April 2027 decline. The 551 of s 21(a)(2) is not carried: from 1 October 1987 to 31 March 1988 the lookup declines, because notices of an increase under s 4 were published (line 57) and are not held (section 6c; decided by Claude 2027-01-02, pending Meng's review) |
| F7 | Rounding of the daily and hourly figures | the Law prints none | no rounding: the encoding returns the exact quotient; the Institute prints rounded cents |
| F8 | May a pay for a day that is below the minimum be met by a pay for a month? | not asked | no comparison across periods; the caller supplies the figure of the same period |
| F9 | "שמלאו לו 18 שנים" (line 28): at 18 or from the day after? | 18 completed years or more | assumed, not ruled: age 18 is an adult |
| F11 | Does the s 5 floor apply in the dated lookup? | yes where two adjacent figures are held (6,247.67 to 6,443.85) | applied (v0.1.1; changes nothing on these figures) |
| F12 | A position of 0% (independent finding 3) | a position or not | the text does not say; refused; not a gating choice |
| F10 | What does a fraction of a position do to a daily or an hourly minimum wage? | the same fraction; none (an hourly wage is already per hour) | decline by name (only the monthly basis is answered) |
| F13 | Which minimum is meant for a full-time employee paid by the hour or the day (s 2(a), line 28: "הכל לפי הענין", as the case may be)? | P: the figure for the unit the pay is fixed in, so an employee paid by the hour is owed the hourly minimum for each hour; M: the month's minimum for a month of a full position, whatever the unit of pay | P, as since version 0.1.0: the minimum for the unit in which the pay is fixed; M is kept as a note, in section 3a and in the words of the hourly answer (section 3a; decided by Claude 2027-01-02, pending Meng's review) |
| F14 | Which full month is the hourly minimum wage worked out on: the 182 hours of the extension order of 2018 (clause 2.8) or the 186 of s 1 (line 25)? | 182 hours, or 186 for an employee in a group of section 30(a) of the Hours of Work and Rest Law, whom the order leaves out (regulations of 17 July 2023 give the hourly minimum on that reading); 186 hours for everybody | the first; for a day before 1 April 2018, section 1's month (section 3c; decided by Claude 2027-01-02, pending Meng's review) |

## 3a. Fork F13: a full-time employee paid by the hour or the day

Section 2(a) gives an employee in "משרה מלאה, כנהוג במקום עבודתו", a full position as is customary at the workplace, pay not below "שכר המינימום לחודש, שכר המינימום היומי או שכר המינימום לשעה, הכל לפי הענין": the monthly, the daily or the hourly minimum, as the case may be (line 28).
It does not say what "the case" is, and two readings are open:

- **Reading P**: the case is the unit in which the employee's pay is fixed, so an employee paid by the hour is owed the hourly minimum for each hour.
- **Reading M**: an employee in a full position is owed the month's minimum for a month of it, whatever the unit of pay.

**How the encoding answers.** On reading P, as it has since version 0.1.0.
Reading M is kept as a note: its figures are below, and the answer for an hour says that an employee whose full position is shorter than the full month could claim the month's minimum on another reading.
The answer for a day does not say so.
Reading M has no name in the modules, so it cannot be chosen.
Decided by Claude 2027-01-02, pending Meng's review.

**When it matters.** The two agree for a full position of exactly as many hours as the full month of section 3c, and differ for any other.
From 1 April 2026, with a month's minimum of 6,443.85 shekels, a month of work is worth:

| hours of a full position in the month | P on a 182-hour month | P on a 186-hour month | M |
| --- | --- | --- | --- |
| 160 | 5,664.92 | 5,543.10 | 6,443.85 |
| 182 | 6,443.85 | 6,305.27 | 6,443.85 |
| 186 | 6,585.47 | 6,443.85 | 6,443.85 |
| 200 | 7,081.15 | 6,928.87 | 6,443.85 |

**Worked example.** An employee aged 30 is paid by the hour and works a full position of 160 hours in the month.
On reading P the answer is 35.41 an hour, so 5,664.92 for the month.
On reading M it would be 40.27 an hour, so 6,443.85 for the month.

For an employee paid by the day the readings agree at 25 days in a six-day week and at 21 2/3 days in a five-day week.

**Why reading P is the default.**

- Section 2(a) names three minimums, the month's, the day's and the hour's, "הכל לפי הענין", as the case may be. On reading P each of them has its own employees: those paid by the month, by the day and by the hour.
- Section 3(a) tests the pay by the day: the pay that counts for section 2 is "שכר העבודה שמשלם מעסיק לעובדו בעד יום עבודה רגיל כנהוג במקום עבודתו", the pay for a regular working day as customary at the workplace (line 33), and not the pay for a month.
- Section 18(b) sorts employees by the basis of their pay: it leaves to regulations an employee "ששכרו אינו משתלם על בסיס של חודש, יום או שעה", whose pay is not on the basis of a month, a day or an hour (line 158), and one who is paid partly on such a basis (line 159).
- The regulations of 1998 (section 3d) put a floor under the daily minimum wage, worked out for "אותו עובד", that same employee. They presuppose employees who are owed a daily minimum.
- The regulations of 17 July 2023 on contract workers (section 3c) give an hourly minimum, and so point the same way, but only weakly: they count a full position as 182 hours (regulation 4(g), line 55 of the converted consolidation), where the two readings give the same sum.

The independent test pass took the same reading (`DECIDED-ANSWERS.md`, A3).

**What reading M rests on.** "As the case may be" does not name the unit of pay, and the condition of a full position stands before all three figures.
On reading P an employee paid by the hour whose workplace has a shorter full position can work it in full and be paid less than the month's minimum for that month.
On reading M the daily and the hourly minimum would still serve a full-time employee who is engaged for less than a month, so the three names do not exclude it.

**A default that declines.** Meng's ruling of 2026-10-08 (SHRUG) is to decline where the text is ambiguous and the readings give different answers.
Applied here, it would ask for the hours or the days of a full position and decline wherever they are not exactly those of the full month: 182 hours (or 186), 25 days, or 21 2/3 days.
Claude took reading P as the default because the text points to it, and drafted the other default as a change of its own, which is set aside.
Decided by Claude 2027-01-02, pending Meng's review.

**How to get the other figure.** `the full-time minimum wage in the unit of pay for` an employee answers in the unit of pay, as its name says.
For the month's minimum, ask the same question with the pay fixed `paid by the month`, or ask `the full monthly minimum wage of an employee aged 18 or over on` the day.

## 3b. The daily and the hourly fractions, by date

Section 1 makes the daily and the hourly minimum wage fractions of the month's, and the fractions changed in 1997.
Version 0.1.1 gave today's fractions for every day, so its daily and hourly answers for 1 April 1987 to 31 March 1988 were worked out on the wrong fraction.
The texts are the page images in `../../registers/source-bundle/amending-laws/`: Sefer HaChukim 1211 p. 68 (the Law as enacted) and Sefer HaChukim 1621 pp. 128 and 129 (Amendment 2).

| days | a day of the month's minimum | an hour of it | the words |
| --- | --- | --- | --- |
| 1 April 1987 to 31 March 1997 | a 25th, whatever the working week | a 200th | "החלק ה־25 של שכר המינימום" and "החלק ה־8 של שכר המינימום היומי", an eighth of the day's (s 1 as enacted) |
| 1 April 1997 to 30 June 1997 | a 25th in a six-day week, a 21 2/3rd in a five-day week | a 191st | "החלק ה־191 של שכר המינימום" (Amendment 2, s 11, a transitional rule; s 12 commences the amendment on 1 April 1997) |
| from 1 July 1997 | the same | a 186th | "החלק ה־186 של שכר המינימום" (Amendment 2, s 1(5); the deposited consolidation, line 25) |

The dated questions have a month's figure for 1 April to 30 September 1987 and from 1 April 2025, so only the first and the last row reach them.
The functions that take a month's figure from the caller now ask for the day too, and reach all three.

**What changed in the answers, 1 April 1987, month's minimum 525 shekels:**

| question | version 0.1.1 | version 0.2.0 |
| --- | --- | --- |
| paid by the hour | 2.82 (a 186th) | 2.625 |
| paid by the day, five-day week | 24.23 (a 21 2/3rd) | 21 |
| paid by the day, six-day week | 21 | 21 |
| part-time, 93 hours of a 186-hour position, by default | 262.50 | declined: 262.50 on reading A, 244.125 on reading B (fork F1) |
| part-time, 100 hours of a 200-hour position, by default | declined | 262.50, on both readings |

No answer for a day from 1 April 2025 changed.

**What it rests on.** The consolidation lists the amendments of section 1 from 1997 on, and none before, so the 1987 fractions are taken to have stood until Amendment 2; that list is not an official text.
The Law's header also lists an amendment of 5755 (1995), which is not deposited and was not read.

**What is still today's text for every day.** These functions ask for no day, and no dated question uses them for 1987:

- The month's minimum as a share of the average wage is 47.5 percent, which is Amendment 2's (s 1(4)). The Law as enacted said 45 percent of the average wage on 1 April 1987, and s 21 fixed 525 and 551 shekels instead for that year.
- The rule of section 5, that an update does not reduce the minimum, is in Amendment 2's words (s 3). No dated question applies it in 1987; the section as enacted is on a page that is not deposited.
- The pay that counts (`mw-s3-pay-that-counts.l4`) follows section 3 as it stands. Until 31 March 1997 section 3(c) sent the counting of a premium to a general collective agreement, and the closing words of section 3(b) did not name premiums (Amendment 2, s 2).

Decided by Claude 2027-01-02, pending Meng's review.

## 3c. Fork F14: the full month that the hourly minimum wage is worked out on

Two texts in the bundle print a number of hours for a full month.
Section 1 of the Law makes the hourly minimum "החלק ה־186 של שכר המינימום", a 186th of the month's (line 25; section 3b has the earlier fractions).
The extension order on the shortening of the working week, signed on 15 March 2018, says in clause 2.8 of its Schedule: "בהתאמה לקיצור שבוע העבודה כאמור, שכר השעה יחושב על בסיס של 182 שעות לחודש עבודה", to match that shortening, the hourly wage is calculated on a basis of 182 hours to a month of work.
The order was read from the two page images of the Ministry of Labour's copy (`../../registers/source-bundle/official/extension-order-short-week-2018-ministry-copy.pdf`).

**How the encoding answers.** It asks a fact about the employee: whether the employee is in a group to which the Hours of Work and Rest Law, 5711-1951, does not apply under its section 30(a).
If not, the hour is worked out on 182 hours from the day the order can apply; if so, on section 1's 186.
That is the reading `182 hours, or 186 for an employee whom the extension order leaves out`.
The other reading has a name of its own, `186 hours for everybody, as section 1 of the Law prints`, and a caller who leaves the order aside chooses it.
For a day before 1 April 2018 the month is section 1's on both readings.
The same choice sets the divisor of reading B of fork F1, for a part-time position.
Decided by Claude 2027-01-02, pending Meng's review.

**Worked example.** An employee aged 30 is paid by the hour, on 1 April 2026, when the month's minimum is 6,443.85 shekels:

| employee | the first reading | 186 hours for everybody |
| --- | --- | --- |
| a waiter, in none of the groups | 35.41 | 34.64 |
| aircrew, in a group of section 30(a) | 34.64 | 34.64 |

From 1 April 2025 the two figures are 34.33 and 33.59.

**Who is left out.** The order applies to "כל העובדים והמעסיקים בישראל", all the employees and the employers in Israel (first paragraph), and its clause 2, which holds the 182 hours, does not apply to a person to whom the Hours of Work and Rest Law does not apply by force of its section 30(a) (clause 2.12).
Section 30(a) lists six groups: police officers and the Prison Service; employees of the State whose post requires them to be at work's disposal outside ordinary hours; seafarers and workers in fishing; aircrew; employees in posts of management or of special personal trust; and employees whose conditions of work allow the employer no supervision of their hours.
The question gives the six groups in its own words.
Where it is disputed whether an employee is in one of them, the Labour Court may be asked to decide (section 30(b)).
The section was read in the Hebrew Wikisource consolidation that `../../registers/source-bundle/SOURCES.json` lists and the bundle does not store.

**Why the order is read as reaching the minimum wage.** Clause 2.8 speaks of "the hourly wage" and does not name the minimum wage.
Regulations signed by the Minister of Labour on 17 July 2023, with the approval of the Labour and Welfare Committee of the Knesset, do name it.
They fix what makes up the value of an hour of a contract worker in security, cleaning and catering (Kovetz HaTakanot 10737, 30 July 2023, from p. 2256; the issue and a consolidation are listed in `SOURCES.json` and not stored).
For catering they say that the hourly rate is not less than "שכר המינימום לפי חוק שכר מינימום ולפי צו הרחבה בדבר קיצור שבוע עבודה במשק (30.61 שקלים חדשים נכון ליום י׳ בניסן התשפ״ג (1 באפריל 2023))", the minimum wage under the Minimum Wage Law and under the extension order on the shortening of the working week, 30.61 shekels as at 1 April 2023 (First Schedule, part C, row 1, read from the page image of p. 2275; line 163 of the converted consolidation).
The order they mean is this one: they define it by the general collective agreement of 29 March 2017 that it extends.
The month's minimum was then 5,571.75 shekels (the note on line 23), and 5,571.75 / 182 is 30.61, where 5,571.75 / 186 is 29.96.
For cleaning they give the same 30.61 as the minimum wage (line 128 of the consolidation).

They show how the Minister, with that Committee, read the Law and the order together; they are not a court's ruling, and they bind for contract workers in those three fields only.
Clause 2.1 points the same way: it sets the week at 42 hours "ללא הפחתה בשכר", without a reduction in pay.

**What is open.**

- **A week that was already 42 hours or less.** Clause 2.8 is "to match" the shortening, and clause 2.10 says that the shortening is no ground for an employee who worked 42 hours or less before the order to claim a pay supplement, shorter hours or other conditions. Whether such an employee's hourly minimum is worked out on 182 hours is not settled by either text. The encoding gives 182.
- **The day the order began.** It takes effect on the first of the month after it is published, and the copy does not show the day. It cannot have begun before 1 April 2018, and the regulations count the minimum on it for 1 April 2023. In between it is assumed to have been in effect; no month's minimum is held for those years, so only a caller who supplies one meets the assumption.
- **Whether it has lapsed since.** Its third paragraph ends it if a law fixes a shortened working week with a long weekend, and no search for such a law was made.
- **A more favourable arrangement** on hours that was in force on the eve of the order's signature is not taken away by it (clause 2.9). Such an arrangement may have a full month of its own, which this question does not offer.

**Why this fork does not decline by default.** The two months never give the same hour, so a default that declines would leave every hourly question unanswered.
Meng's ruling of 2026-10-08 (SHRUG) is to decline where the text leaves two readings; here the regulations of 2023 choose between them, for the workers they cover, and the encoding follows them for everybody.
Meng may prefer the default that declines.

## 3d. The floor of the daily minimum wage, which the answer leaves out

The Minister used section 18(c) to add a rule for the daily minimum wage.
The Minimum Wage (Supplementary Provisions on Calculating a Daily Minimum Wage) Regulations, 5759-1998 (the English title is a working translation) say in regulation 1: "על אף האמור בסעיף 1 לחוק לא יפחת שכר המינימום היומי מהשכר שהיה משתלם לאותו עובד אילו חושב על בסיס שכר המינימום לשעה כאמור בסעיף 1 לחוק", despite section 1 of the Law, the daily minimum wage is not less than the pay that the same employee would have been paid, had it been worked out on the hourly minimum wage as stated in section 1.
They are on p. 180 of Kovetz HaTakanot 5942, 17 December 1998, whose page image is deposited (`../../registers/source-bundle/official/kt5942-5759-p180.png`), and took effect on the first of the month after publication, 1 January 1999 (regulation 2).

**What the regulation leaves unsaid.**

- **The hours to count.** It says nothing about them. Section 3(a) of the Law, which says what pay is compared with the minimum, speaks of a regular working day as customary at the workplace (line 33), so the answer's words mean the hours of that day, without overtime. That is a reading, and the regulation does not print it.
- **Which hour.** It means the hourly minimum wage "כאמור בסעיף 1 לחוק", as stated in section 1 of the Law, and section 1 makes that a 186th of the month's. Whether it is a 182nd where the extension order of 2018 applies (section 3c) is open, so the answer's words give both.

**How the encoding answers.** The sum for a day is section 1's fraction alone, and the answer now says in words that it leaves the floor out and for how long a day the floor is higher.
Version 0.1.1 gave the sum and said nothing.
`the full-time minimum wage in the unit of pay for` therefore gives a record, `A minimum wage in the unit of pay`: the `amount`, and `what the amount leaves out or takes for granted`, which is NOTHING where there is nothing to say.
The functions under it that take a month's figure still give a number; the daily one says the same in its description.
Decided by Claude 2027-01-02, pending Meng's review.

**Worked example.** An employee aged 30 is paid by the day in a six-day week, on 1 April 2026, when the month's minimum is 6,443.85 shekels, at a workplace whose regular working day is eight hours:

| | shekels |
| --- | --- |
| the sum the encoding gives, a 25th | 257.75 |
| the floor, eight hours on a 186th | 277.15 |
| the floor, eight hours on a 182nd | 283.25 |

So the employee is owed at least 277.15 for that day and the sum is too low.
The sum is right where the regular working day is at most this long:

| working week | on a 186th | on a 182nd |
| --- | --- | --- |
| six days | 7.44 hours | 7.28 hours |
| five days | 8.58 hours | 8.4 hours |

**What adding the floor would cost.** The source is already here; what is missing is an input and a choice.
The question would ask how many hours the regular working day at the workplace is, and would decline, or go on saying the words, where the caller does not know.
Whether its hour is a 186th or a 182nd would be another reading to choose.
In the L4 it is one more input and one comparison, with its tests.

## 4. Answer table

The only dated answers are published figures, not law.
Monthly figure for an employee aged 18 or over, full position (the monthly basis).

The daily and hourly columns are the unit's own minimum (fork F13, reading P).
The daily columns leave out the floor of the regulations of 1998, from 1 January 1999 (section 3d).

| Day | Monthly | Six-day daily (a 25th) | Five-day daily (3/65 of the month) | Hourly (a 182nd, the extension order) | Hourly (a 186th, for an employee whom the order leaves out) |
|---|---|---|---|---|---|
| before 1 April 1987 | declined (the Law had not commenced; the refusal text is the generic no-source one) | | | | |
| 1 April 1987 to 30 September 1987 | 525 (s 21(a)(1)) | 21 | 21 (a 25th then) | no order yet | 2.625 (a 200th then) |
| 1 October 1987 to 31 March 1988 | declined: 551 before any increase under s 4, notices not held (F6) | declined: 22.04 from 551 | declined: 22.04 from 551 (a 25th then) | no order yet | declined: 2.755 from 551 (a 200th then) |
| 1 April 1988 to 31 March 2025 | declined, no source (including 1 April 2023, the editorial note) | | | | |
| 1 April 2025 to 31 March 2026 | 6,247.67 | 249.9068 | 288.354 | 34.32785... | 33.58962... |
| 1 April 2026 to 31 March 2027 | 6,443.85 | 257.754 | 297.4084... | 35.40576... | 34.64435... |
| 1 April 2027 and after | declined, not yet published | | | | |

The daily and hourly cells are quotients worked here from the monthly figure by the Law's fractions and the order's 182 hours, not figures the Institute printed.
Part-time, 1 April 2026, 91 of 182 hours, or, for an employee whom the order leaves out, 93 of 186: 3,221.925 on either reading.
Part-time, 1 April 2026, 93 hours of a 200-hour position, for an employee whom the order leaves out: reading A 2,996.39025, reading B 3,221.925, default declines.

## 5. check.sh output

Checked on 2 January 2027 with l4 build 124 (main, 1.7.124), sha256 `2482af1aebb29621d93c16dfcaffbf47427e46db6a1fc5e778a241671370aef1`.

```
                                              errors warnings satisfied  failed refused
mw-il32-answers.l4                                 0        0         0       0       0
mw-il32-nouns.l4                                   0        0         0       0       0
mw-il32-published-figures.l4                       0        0         0       0       0
mw-il32-tests.l4                                   0        0       135       0       0
mw-s1-definitions.l4                               0        0         0       0       0
mw-s2-the-right.l4                                 0        0         0       0       0
mw-s3-pay-that-counts.l4                           0        0         0       0       0
tests-independent.l4                               0        0        69       0       3
TOTAL                                              0        0       204       0       3
```

The three refusals are the independent tester's cases 4, 6 and 45, declared in `encoding.json`.
Nine faults were put into copies of the modules, one at a time, and each made assertions fail: 183 hours for the order's 182; an order in effect before it was signed; the groups of section 30(a) ignored; the reading of fork F14 ignored; 186 for the 200 hours of 1987; a five-day week's 21 2/3rd for the 25th of 1987; 551 given for October 1987; the floor of the daily minimum a year late; and a part-time default that always compares with 186.

## 6. Cross-checks of the Law against the published figure

47.5 percent of the Institute's average wage of 13,566 is 6,443.85, which is the figure published from 1 April 2026 (13,566 / 2 = 6,783; 13,566 x 0.025 = 339.15; 6,783 - 339.15 = 6,443.85): tested.
The Law's editorial note prints 5,571.75 from April 2023; 5,571.75 / 0.475 = 11,730, an average wage this row holds no source for, so it is arithmetic only and not a used figure.
6,247.67 / 0.475 is 13,152.99, again an implied average wage, not held.
The average wage the Law names is that of s 1 of the National Insurance Law [Consolidated Version] 5728-1968, which is not deposited; the match of 13,566 with the 1995 Law's average wage is an empirical match (it reproduces the published figure to the agora), not a reading of the 1968 text.

## 6a. Version 0.1.1 (independent pass, finding 1)

The dated lookup refused every date before 1 April 2025, so s 21 was claimed encoded but unreachable by date.
It answered 525 and 551 from then on, until version 0.2.1 (section 6c), and applies s 5 between adjacent held figures.
check.sh: 8 modules, 0 errors, 141 satisfied (75 in the row's tests, 66 in tests-independent), 0 failed, 2 refused (tests-independent cases 6 and 45, declared), exit 0; l4 sha256 `f0759b2e…` before and after.
The tester's cases 1, 3 and 4 passed with it; case 4 is refused again since version 0.2.1.

## 6b. Version 0.2.0 (the daily and hourly fractions by date)

The daily and hourly fractions follow the day asked about (section 3b).
The two dated questions of `mw-il32-answers.l4` take the same inputs as before.
The functions under them that take a month's figure now also take the day: `the daily minimum wage from`, `the hourly minimum wage from`, `the minimum wage under section 2(a) for`, `the partial minimum wage under section 2(b) for`, `the minimum wage of a part-time position under section 2(b) for` and `the fraction of a full position under section 2(b) for`.
`the hours in a month that the hourly minimum wage assumes` is now `the hours in a month that the hourly minimum wage assumes on` a day.
The switch value `by the 186 hours of a month that section 1 implies` (fork F1, reading B) is now `by the hours of the full month that the hourly minimum wage is worked out on`, and the words of that fork's refusal changed with it.
In both test files the calls that changed give 1 April 2026 as the day; no expected value changed.
In `tests-independent.l4` the cases on 525 and 551 in Part B are therefore arithmetic on today's fractions, and not what an employee was owed in 1987: the tester worked from the consolidation alone.
`../../../employed-parent-monthly-net/encodings/legalese-2026-10-il-07/` holds byte-for-byte copies of three of these modules; it asks only for the month's minimum, so none of its answers changes.

## 6c. Version 0.2.1 (1 October 1987 to 31 March 1988)

Section 21(a)(2) fixes the month's minimum at 551 shekels on 1 October 1987 and adds "הוראה זו אינה באה לגרוע מהוראות סעיף 4", this provision does not detract from section 4 (line 176).
Section 4 increases the minimum by the rates of general collective agreements, from the day their increases begin (line 47).
The editors' note under section 6 says "פורסמה הודעה בדבר שכר מינימום מוגדל (י״פ תשמ״ח, 250, 2034)", a notice of an increased minimum wage was published, in Official Notices 5748 at pages 250 and 2034 (line 57).
Those pages are not held, so the sum owed in those six months is not known.

| question, a day from 1 October 1987 to 31 March 1988 | version 0.2.0 | version 0.2.1 |
| --- | --- | --- |
| the month | 551 | declined, and the refusal gives 551 as the amount before any increase |
| a day, in any working week | 22.04 | declined |
| an hour | 2.755 | declined |
| part-time, 100 hours of a 200-hour position | 275.50 | declined |

The answer is a number and cannot carry the words "before any increase under section 4", so the question declines and the refusal says them.
The 551 stays available as `the monthly minimum wage that section 21(a)(2) fixes for 1 October 1987`, and the daily and hourly functions work from it: 22.04 and 2.755 are asserted that way.

**What stays open.** The 525 of section 21(a)(1) is still given for 1 April to 30 September 1987.
An increase under section 4 that began before 1 October 1987 would raise it too; the consolidation names no notice of that year, but a notice printed in the volume of 5748, a year that began in September 1987, could set an earlier day.
Decided by Claude 2027-01-02, pending Meng's review.

## 6d. Version 0.3.0 (fork F14)

The hour is worked out on 182 hours, or on 186 for an employee whom the extension order leaves out (section 3c).
`An employee` has one more field, `in a group to which the Hours of Work and Rest Law does not apply under its section 30(a)`, and the questions below take more inputs:

| question | new inputs |
| --- | --- |
| `the full-time minimum wage in the unit of pay for`, `the minimum wage under section 2(a) for` | the reading of fork F14 |
| `the monthly minimum wage of a part-time employee`, `the minimum wage of a part-time position under section 2(b) for` | the reading of fork F14 |
| `the hourly minimum wage from` | the employee; the reading of fork F14 |
| `the fraction of a full position under section 2(b) for` | the employee; the reading of fork F14 |

**Part-time answers that move.** By default, for an employee paid by the month whom the order reaches, from 1 April 2025, the first day since 30 September 1987 for which a month's minimum is held:

| hours worked, of a full position | day | version 0.2.1 | version 0.3.0 |
| --- | --- | --- | --- |
| 93 of 186 | 1 April 2025 | 3,123.835 | declined |
| 93 of 186 | 1 April 2026 | 3,221.925 | declined |
| 91 of 182 | 1 April 2025 | declined | 3,123.835 |
| 91 of 182 | 1 April 2026 | declined | 3,221.925 |

The readings of fork F1 agree where the full position is as many hours as the full month, and that month is now 182 hours for this employee.
For an employee whom the order leaves out, nothing moves.
A caller who supplies a month's figure meets the same change for a day from 1 April 2018.

**What changed in the tests.** No expected value of an earlier assertion changed, but more than arguments did:

- In `mw-il32-tests.l4` the ordinary employee is in none of the groups of section 30(a), so the earlier assertions worked on 186 hours, the hourly one and those of a part-time position, were moved to an employee whom the extension order leaves out.
- In `tests-independent.l4` the calls name the reading `186 hours for everybody`, which the tester decided (`DECIDED-ANSWERS.md`, A4), and the tester's own alternative values on a 182nd are asserted beside them.

Independent finding 8 asked whether the 186 of the deposited text is stale: the amending law of 1997 prints the same number (row `legalese-2026-11-il-48`, NOTES.md section 5), and the 182 comes from the order.
The official rate that the tester recalled and could not verify, 30.61 for April 2023, is printed in the regulations of 17 July 2023 (section 3c).

## 6e. Version 0.3.1 (the part-time default)

The default of fork F1 compared the hours of a full position with the hours of the full month, and so declined where both fractions are capped at 1 and the readings agree.
It now compares the two fractions.
An employee who works 186 hours of a 186-hour position, whom the order reaches, is now answered: 6,247.67 from 1 April 2025 and 6,443.85 from 1 April 2026.
Versions 0.1.0 to 0.2.0 had the same fault on section 1's 186 hours: 200 hours of a 190-hour position was declined.
No question that was answered before has another answer.
Decided by Claude 2027-01-02, pending Meng's review.

## 6f. Version 0.4.0 (words beside the sum)

`the full-time minimum wage in the unit of pay for` gives a record in place of a number, so that the sum for a day says that it leaves out the floor of the regulations of 1998 (section 3d), and the sum for an hour on 182 hours says what it takes for granted (section 3c).
No sum changed.
In `mw-il32-tests.l4` the earlier assertions of that question now read its `amount`; no expected value changed.

## 6g. Version 0.4.1 (the words follow the texts)

The words of two answers changed, and no sum did:

- The answer for a day said to multiply "the hours worked that day" by the hourly minimum wage, which the regulations of 1998 do not say and which could be read as counting overtime. It now speaks of the regular working day of section 3(a) of the Law, names the hour as section 1's, says that a 182nd is open, and gives the length of day above which the floor is higher (section 3d).
- The answer for an hour now names the other reading of section 2(a) in one sentence (fork F13, section 3a). For an employee whom the extension order leaves out it used to say nothing.

Fork F13 is registered with reading P as the default and its reasons (section 3a), and section 6d lists the part-time answers that moved, from 1 April 2025.
Decided by Claude 2027-01-02, pending Meng's review.

## 7. Open questions and what needs a source

- Should the daily answer ask for the hours of a regular working day at the workplace and add the floor of the regulations of 1998, and is the hour of that floor a 182nd or a 186th of the month's minimum (section 3d)?
- Needs a source: the notices of an increased minimum wage in Official Notices (ילקוט הפרסומים) 5748, pages 250 and 2034, named in the note under s 6 (line 57). They would say by how much and from what day the 551 of 1 October 1987, and perhaps the 525 before it, was increased.
- Needs a source: the regulations under s 16 (youth and apprentices) and under s 17, including the Minimum Wage (Adjusted Wage for an Employee with a Disability of Reduced Work Capacity) Regulations 5762-2002; the regulations under s 18(b) for pay not by month, day or hour; the Minister's notices under s 6 for each year before 2025 and any s 4 increase; the National Insurance Law [Consolidated Version] 5728-1968 s 1 for the average wage; Penal Law s 61 for the fines.
- Is a part-time employee's "fraction of a position" measured against the workplace's customary full position (reading A) or against the full month of the hourly wage, 182 or 186 hours (reading B)?
- Is a full-time employee paid by the hour or the day owed the month's minimum for a month of a full position, or, as the encoding answers, the minimum for each hour or day (fork F13, section 3a)?
- Is there a court's ruling on whether the 182 hours of the extension order of 2018 govern the hourly minimum wage (fork F14, section 3c)? The regulations of 2023 count it so for contract workers in three fields.
- On what day was the extension order published (it was treated as in effect on 1 April 2023), and is it still in effect?
- What full month is the hourly wage worked out on for an employee who keeps a more favourable arrangement on hours under clause 2.9 of the order, or whose week was already 42 hours or less?
- Does s 3(d) reach an employee paid a combined wage plus a fixed supplement?
- Is a figure in the Institute's table between two 1 April dates ever different (fork F6)?

## 8. Inputs the capstone does not supply today (for IL-55)

The capstone takes the Schedule K employee minimum as `the full monthly minimum wage of an employee aged 18 or over applies to the earner` and IL-05's two published figures.
This row would need it to supply: the earner's completed age; whether the pay is fixed by the month, the day or the hour; the working week (five or six days) for a daily wage; whether the earner is in a class covered by s 17 regulations; the hours worked in the month and, if known, the hours of a full position customary at the workplace; whether the earner is in a group of section 30(a) of the Hours of Work and Rest Law, and the reading of fork F14; and the F1 switch.
It replaces the boolean with `the full-time minimum wage in the unit of pay for ... on` DAY and, for a part-time earner, `the monthly minimum wage of a part-time employee ... on` DAY.
The capstone's second tester's finding F3 (a part-time Schedule K refusal broader than its gap) is answered for a monthly-paid earner by the part-time function: the minimum for 91 of 182 hours is half the figure.
The capstone's premise (K21: a partial or young worker's minimum is at most the full adult figure) holds for the part-time case (the fraction is capped at 1) and is not decided for a young worker, whose rate is fixed by regulations not held.

## 9. What was assumed rather than read

F5, F6, F9, that the extension order of 2018 is still in effect on the days from 1 April 2025, and that it reaches the hourly minimum wage of employees other than the contract workers of the regulations of 2023 (F14), and the cap of the fraction at 1; that the figures of 6,247.67 and 6,443.85 hold between their dates; that the average wage of 13,566 is the Law's average wage on 1 April 2026; that the pay components are classified by the caller.
