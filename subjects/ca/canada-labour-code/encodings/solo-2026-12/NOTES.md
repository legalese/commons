# NOTES: Canada Labour Code, Part III, Divisions X and XI, with Canada Labour Standards Regulations ss 29 to 32

Row `solo-2026-12`: one Claude Sonnet 5.5 agent working alone, with no subagent and no advisor, from `BRIEF.md` in this folder.
It read the two deposited texts, the `encoding-a-subject` and `writing-l4-rules` skills, the commons `ENCODING-GUIDE.md`, and, as the brief allows, the Interpretation Act encoding's time module and its `NOTES.md` (to decide whether to copy it: it was not copied, F-IA-TIME).
It read no other formalisation of the Canada Labour Code, and used no web access.
Version 0.8.0 (0.1.0 was the first draft; section 15 says what changed after two refuters and the independent test pass, after two verifiers re-ran the refuters' probes, and, in 15.7, what the third round added: a decision on a lay-off fact that is not stated, the two seat layers, and the house rules of ENCODING-GUIDE section 9, which sections 16 to 18 answer item by item; and, in 15.9, what a review of the seat layers changed: the route inputs, the descriptions, the pins; in 15.11, what the follow-up on s 231(b) and the commencement days changed; and, in 15.13, what the re-check of 0.6.0 changed: the payment acts and the s 189 gate; and, in 15.17, what raising the target to `main` build 109 changed: refusals with their reasons).
Status: `draft`.
No domain expert or lawyer has read it against the Code or the Regulations.
An independent test author (`tests-independent.l4`, written before the encoding was opened) and two refuters have read it: section 15.

**Target compiler: `main`, build 109 or later.**
ENCODING-GUIDE section 5 (commons commit 1bfd02773) lets an encoding that targets `main` build 109 or later use `REFUSE`, `#ASSERT REFUSED` and `BECAUSE`, and this one does.
The modules were written with `unstable-20261217-8ef5061 (unstable, 8ef5061, 2026-12-17)` and checked with `main` build `1.6.109 (main, 4c887e0, 2026-11-04)`, the first build of the target, and with `1.7.117 (main, d5d1d05, 2026-12-17)`, the newest `main` build at the time: section 10 prints both runs.
`JL4_LIBRARY_PATH` was unset.
`XDG_DATA_HOME` pointed at an empty folder so that a copy of a library in the user's data folder could not be read in place of the one compiled into the binary.

## 0. The sources, and what they are not

- `registers/source-bundle/R.S.C.-1985-c.-L-2.txt` (sha256 `e7f3b0e9c52331bbba4aefc0087cc514238faf701c3546745a0cda40cf7ee2c4`) and `registers/source-bundle/C.R.C.-c.-986.txt` (sha256 `7dee4d51bc7ef754ceca0d81bc1040ea77ae696dd9c12f177ff0f3d109345186`).
  Both are conversions of the Justice Canada consolidations "current to 2026-10-29, last amended 2026-10-20" (their `.meta.json`); they are not official versions.
  The hashes were recomputed with `shasum -a 256` and agree with the metadata.
- **The French version** is equally authoritative, is not deposited, and was not reconstructed.
  Nothing here has been compared with it.
- **The two blocks at the end of the Code file** (`RELATED PROVISIONS`, from line 4566, and `AMENDMENTS NOT IN FORCE`, from line 4769) are not the Code in force.
  They were read for the vintage the brief names and for anything else that touches the scope.
  The vintage: 2018, c. 27, s. 484 (a new s 229.1, lines 4871 to 4875) and s. 457(2) (a new s 189(1.5), lines 4787 to 4790).
  The other items that touch the scope are in the coverage table, under "Related Provisions" and "Not in force": 2018, c. 27, ss 460, 478 to 482, 498(5), 505(3), 519 and 522; 2024, c. 17, ss 255, 256 and 257.
  Added in the fix round: 2018, c. 27, s. 521 (line 4888), which governs which vintage of Division X an employee has when a group notice was given before s 479 came into force: F-521.
  None changes the text of a provision in scope except the two of the vintage.
- Two things the brief did not name and that touch the scope are in the Regulations, outside the ss 29 to 32 the brief pins: **s 19(6)** (an employee in multi-employer employment is deemed continuously employed for ss 230(1) and 235(1)) and **s 20** (how the regular hourly rate of wages of an employee paid on a time basis other than hourly is determined).
  Neither is encoded: F-19-6 and F-RATE.
- **The commencement days of 2018, c. 27, ss 457 and 485 are not in the deposited text.**
  The encoding uses the `lims:inforce-start-date` values that the Justice Canada XML (commit 37bd482b, which the deposit was converted from) gives the provisions those sections amended; they were given to this encoding by a follow-up and are metadata of the consolidation, not statute text (F-COMMENCEMENT-DATES).
- The Code's own `week` is defined for Division I only (s 166); the Regulations define it for s 18.1 (and in s 18.1 alone is the word defined).
  Nothing defines it for Divisions X and XI: F-WEEK.

## 1. What is encoded, and what is not

**Encoded.**
Code s 166 (the definitions the provisions use: `employer` and `wages` encoded; `collective agreement`, `trade union`, `general holiday`, `overtime`, `day` and `week` as facts or conventions, see the table); s 189 as ss 234 and 237 apply it, in both vintages of s 189(1.5); Division X, ss 229.1 to 234 (s 233 inert); Division XI, ss 235 to 237 (s 236 inert; s 235(2)(b) repealed); Regulations ss 29, 30, 31 and 32 so far as Divisions X and XI rely on them.
Decision functions answer the applicable number of weeks, whether a lay-off is deemed a termination, whether an absence interrupts continuity, the regular hours of work, the latest day for each duty that has one, and the severance amount.
Regulative rules (`MUST ... WITHIN ...`, `SHANT`, with what follows a breach) carry the duties of s 230(1), s 230(2), s 230(2.2), s 231, s 232 and s 235(1), and each can be run as a `#TRACE`.

**Not encoded.**
Division IX (group termination) except as the provisions in scope refer to it; complaints and remedies (ss 240 to 246, 251.1 and following); whether Part III applies to an employer at all; Regulations s 19(6) and s 20; the earlier text of Division X that 2018, c. 27, s. 522 keeps alive (only the fact that it governs is encoded); the French version.
Each has a row in the coverage table with its reason.

## 2. Seats

Two seat layers (ENCODING-GUIDE sections 2 and 3: the rules of 2026-10-18 and 2026-10-21), written in version 0.4.0.
Each is its own module in this folder, over the same rule modules, so the two cannot disagree about the law.
Neither seat is an official's: the Minister and the Board appear nowhere.

1. **The employee** whose employment ends or who is laid off: `clc-seat-employee.l4`, 9 questions with 59 plain inputs, and its cases `clc-cases-seat-employee.l4` (92 assertions).
   "Am I owed notice, pay in lieu, a statement, severance, and by when?"
2. **The employer** that terminates or lays off: `clc-seat-employer.l4`, 10 questions with 62 plain inputs, and its cases `clc-cases-seat-employer.l4` (198 assertions, 74 mirror cases among them, each putting the same facts to both seats: the two answers are equal, or, in 28 of the cases, both refuse for the same reason and each seat is asserted on its own line).
   "What must I give this employee, and by when?"

Each question carries `@export` and `@desc`, takes plain inputs (yes or no, a number, a date, or a choice from a short list, each worded as that person would be asked), builds the records of the rule modules in its `WHERE` or in a helper at the end of the file, and calls the rule: no rule is restated.
A field that no rule called reads gets a fixed placeholder, and a comment says so.
The employee's names are first-person ("Am I", "my", "How many ... am I owed"); every employer function name begins "As the employer, ", and the question text the form shows does not (the worked example of ENCODING-GUIDE section 3 puts the prefix in the name, so that names do not clash).
The guide's pattern for the individual's module is `<prefix>-seat.l4`; this one is `clc-seat-employee.l4`, named for its party as the employer's is, so the two read as a pair: a departure from the pattern, recorded here (renaming is one `git mv` and the three `IMPORT` lines of the case files).
`clc-cases-seat-employer.l4` imports both layers, which shows that no name is defined twice.
Both layers read on `main` builds 109 and 117 and on `unstable` with no diagnostic; three questions of each layer were also put through `l4 batch` on all three, a refused row and an answered row for each, as a form would (F-SEAT-NOTHING).

The questions, under `§` headings in the order a person would ask them (not the Code's order, which would put the lay-off after the redundancy notice); a group that arises only in a situation the person may not be in says so in its heading's comment, so that the form can ask "Has this happened to you?" first (the lay-off, written notice and redundancy groups):

| group | employee | employer |
| --- | --- | --- |
| does the Division cover the termination (s 229.1) | "Does Division X of the Canada Labour Code cover my termination, if my employer is federally regulated?" | "Does Division X ... cover this employee's termination, if I am federally regulated?" |
| if laid off (s 230(3), Regulations s 30) | "Is my lay-off treated as a termination of my employment?" | "Is this lay-off treated as my having terminated the employment?" |
| notice or wages in place of notice (ss 230(1.1), 230(1)(b), 230(2.2)) | "How many weeks of notice, or of wages in place of notice, am I owed?"; "What is the least I must be paid in place of notice, in dollars, if none of the notice is worked?"; "By what day must I be given my statement of benefits and pay?" | the same three from the employer's side: "How many weeks ... must I give this employee?", "What is the least I must pay ...?", "By what day must I give this employee the statement ...?" |
| if written notice was given (s 232) | "From what day am I protected after the date named in my notice, if I am still working for my employer then?" | "From what day may I not end this employment without the employee's written consent, just cause or notice again, if the employee is still working then?" |
| notice that a position has become redundant (s 230(2); arises only in a unionised workplace) | "By what day must I be told that my position has become redundant?" | "Do the three conditions of s 230(2) hold, so that I must give notice that a position has become redundant (this does not say by when)?"; "By what day must I give notice that a position has become redundant?" |
| severance pay (s 235) | "Am I owed severance pay?"; "How much severance pay am I owed, in dollars?" | "Must I pay this employee severance pay?"; "How much severance pay must I pay this employee, in dollars?" |

The questions about coverage, weeks and wages take the two route inputs that the statement question takes (how the employment is being ended, and the day written notice was given): the rule modules decide which text of Division X governs by the day the employer first acted, which is the day written notice was given where that is earlier than the date of termination (section 522 of 2018, c. 27, F-522), and a seat that left the route out answered where the rule modules refuse (a review's finding, 15.9).
Each seat answer is a number, a date or a Boolean, or a refusal with its reason; it is NOTHING only for a fact the person did not give (F-SEAT-NOTHING).
The wages question gives the least (paragraph (b) says "at least the applicable number of weeks") and assumes none of the notice is worked.
The severance questions assume the employment has ended and do not read a lay-off; an employee or employer that only laid off should ask the lay-off question first.

Four decision functions were added to the rule modules so that a seat question calls a rule and does not restate one (each is tested in `clc-tests-division-x.l4` as well as through the seats): `the wages in lieu of notice for the applicable weeks` (s 230(1)(b)), `subsection 230(2) applies to the case` (the three conditions, now also read by `the duty under subsection 230(2) in the case`), `the last day for the notice of redundancy in the case` (s 230(2)) and `the latest day for the statement of benefits in the case` (s 230(2.2)).

Before 0.4.0 the two seats were answered by the functions of the rule modules, which take a whole `Case` record, and by the duties run as `#TRACE`; they are unchanged.
The traces remain the way to see an employer's duties in order (section 231, the combination of notice and wages in lieu under paragraph 230(1)(c), instalments), which a form question cannot ask: these are not seat questions.

**What the layers fix, and what would change if the fact were different.**
- The Code as consolidated is the law asked about (F-SEAT-VINTAGE).
- The days on which sections 457 and 485 of 2018, c. 27 came into force are fixed in the rule modules (1 September 2019 and 1 February 2024, F-COMMENCEMENT-DATES) and are not asked, so a question that depends on which text of Division X governs is refused where the day the employer first acted (the day written notice was given if that is earlier than the date of termination, else the date of termination) is before 1 February 2024, the earlier text governing (F-SEAT-COMMENCEMENT).
- The first day of continuous employment is a plain input; a transfer of the business (s 189) and the absences of Regulations s 29 are not asked (F-SEAT-FIRSTDAY).
- The hours of the four most recent complete weeks are four numbers (F-SEAT-HOURS).
- A recall in writing fixes a date or a period, one choice (F-SEAT-RECALL); one re-employment during a lay-off at most (F-SEAT-REEMPLOYMENT).
- A fact not stated is read as absent (F-LAYOFF-UNKNOWN); under twelve months of service the severance questions refuse (F-SEAT-UNDER-12).
- Whether the termination is a dismissal for just cause is a fact the person states, and the answers are conditional on it (ENCODING-GUIDE section 4: a judgment left to someone else is answered conditionally).
- The figures the Regulations set (three, six and twelve months and two weeks in s 30; 40 hours a week and eight a day in s 32; four complete weeks in s 31) are used as they stand, and are the rule modules', not the person's: the Governor in Council may amend them (s 233), and an amendment would change these answers.

**The design defaults of ENCODING-GUIDE section 4, each followed or departed from.**
- *The Act alone, with the instruments that set its numbers or dates brought in:* followed for Regulations ss 29 to 32 (the lay-off exceptions, continuity, and the regular hours of work, which the Code leaves to regulation, ss 233 and 236); departed from in one place: Regulations ss 19(6) and 20 touch the Divisions and are not encoded (F-19-6, F-RATE), so the rate of wages is an input.
- *The actors the text names:* followed: the employer, the employee and the trade union (`Party`); the Minister and the Board are not actors here.
- *A judgment handed to someone else, answered conditionally:* followed: dismissal for just cause is a fact stated; "the Division does not apply" is the answer when it is true; nothing is guessed.
- *The Act's own definitions worked out from facts, borrowed terms asked as facts:* followed: s 166 `employer` and `wages` are encoded (F-HELPERS); `collective agreement`, `trade union`, `general holiday` and `overtime` are asked as facts or fixed conventions.
- *One case is the text's natural unit:* followed: one employee, one employment, one termination or lay-off (`Case`).
- *The Act's own terms, each with a plain gloss:* followed for the names, which are the Code's and the Regulations' words; the gloss is in the comment above each function and in each seat question's `@desc`, and there is no separate glossary.
  That is a departure from the letter of the default, recorded here.
- *The operative sections in scope, the machinery out:* followed: the power of s 233 is inert (quoted), complaints and remedies are out; departed from in that ss 519 and 522 of 2018, c. 27 are in scope, because they decide which text of Division X governs (F-519, F-522).

**ENCODING-GUIDE section 5, read once against the modules** (the checks that could be run, and run on all 18 modules):
`REFUSE`, `#ASSERT REFUSED` and `BECAUSE` are used, as section 5 allows for a target of `main` build 109 or later, and each refusal is one named definition with its `@ref` (followed); every `NOT` over a conjunction is bracketed (a search for `NOT` followed by `AND` or `OR` outside brackets finds none in any module); each `#ASSERT` is on one line (a search for a continuation line finds none); `IMPORT` only within this folder; dates are `Date day month year` and no module defines `YMD`; `@export` and `@desc` on every seat question; every expected value is written by hand from the text; every file other than `clc-tests-red.l4` and `tests-independent.l4` has assertions written equal to assertions satisfied, and those two are the by-design and recorded failures of section 15.
`TYPICALLY`, `YMD`, `@lang`, `AFTER`, `BEFORE` and a section `GIVEN` are not used (section 11).

## 3. The modules

| module | covers | imports |
| --- | --- | --- |
| `clc-nouns.l4` | the shared nouns only: the vintage, the parties, employer, employee, remuneration, period of days, lay-off, absence, week, transfer of work, employment, route, redundancy, termination, case, the acts (notice, payment, statement, alteration, termination, severance), and the two outcome types | `prelude`, `daydate` |
| `clc-dates.l4` | the counting of weeks, days, completed months and years (written here, not copied: F-IA-TIME) | `prelude`, `daydate` |
| `clc-regulations.l4` | Regulations ss 29, 30, 31, 32 | nouns, dates |
| `clc-code-ss-166-189.l4` | s 166 `employer` and `wages`; s 189 as ss 234 and 237 apply it; where the period of continuous employment starts, for Division X and for Division XI | nouns, dates, regulations |
| `clc-division-x.l4` | ss 229.1 to 234 | the four above |
| `clc-division-xi.l4` | ss 235 to 237 | the four above |
| `clc-test-cases.l4` | builders for the cases the tests run (no `BUT WITH` on `main`) | nouns, dates |
| `clc-tests-regulations.l4` | 100 assertions on Regulations ss 29 to 32 | |
| `clc-tests-s166-s189.l4` | 90 assertions on s 166 and s 189 | |
| `clc-tests-division-x.l4` | 160 assertions on Division X | |
| `clc-tests-division-xi.l4` | 49 assertions on Division XI | |
| `clc-tests-traces.l4` | 98 `#TRACE`s of the duties, with 142 `-- expect:` lines that `traces.py` checks | |
| `clc-tests-red.l4` | 8 expectations the law does not meet, expected to fail | |
| `tests-independent.l4` | the independent test author's file, not edited: 210 assertions and 104 `#TRACE`s with 135 `-- expect:` lines; 6 assertions and 22 trace expectations are recorded disagreements (section 15) | |
| `clc-seat-employee.l4` | the employee's seat layer: 9 questions with `@export` and `@desc` (section 2) | nouns, dates, division X, division XI |
| `clc-seat-employer.l4` | the employer's seat layer: 10 questions (section 2) | nouns, dates, division X, division XI |
| `clc-cases-seat-employee.l4` | 92 assertions on the employee's questions | the employee's layer |
| `clc-cases-seat-employer.l4` | 198 assertions on the employer's questions, 74 mirror cases among them | both layers |

`traces.py` and `srcrefs.py` sit beside `check.sh`; the functions of `clc-dates.l4` are conventions (F-WEEK, F-MONTH, F-COMPLETED) and not provisions, and carry no `@ref`; `tests-independent.l4` was written by another author and is listed with the other test files in `encoding.json`'s `cases`.
`SOURCE-LICENSE.md` is a copy of the subject's, byte for byte (ENCODING-GUIDE section 9).
`srcrefs.py` is the copy from the skill's `assets/`.
`traces.py` was written for this encoding: it runs a module of `#TRACE` directives with the `l4` named in `L4`, and compares the printed result of each with the `-- expect:` lines under it.
`check.sh` is the skill's `assets/check.sh` with an `expected_refused` table beside its `expected_failed` table: a module passes when it fails and refuses exactly as often as the two tables say (`clc-tests-red.l4` 6 and 2, `tests-independent.l4` 5 and 11, every other module 0 and 0), and the run prints both expected counts.
`fetch-main-l4.sh` is the skill's, unchanged.

## 4. Conventions the modules share

- **The unit of time is the day.**
  Every number a `WITHIN` takes is a number of days, counted from the day the rule is armed, and every `#TRACE` starts at `AT (Day (Date d m y))` and stamps each event with `Day` of a real date, so that a trace reads in calendar dates.
  The tests use real dates, `Date day month year` with `IMPORT daydate`.
- **The vintage is an input**, `Case`'s `vintage`.
  Where the amended s 229.1(a) needs a fact the case does not give, the answer is NOTHING, and the consolidated vintage never reads that fact.
- **A missing fact, a silent text and a case the sources do not cover come back as different answers** (decided by Claude 2026-12-17; the refusal where the text is silent was kept on 2026-12-18, as below; the rest, including F-FOUR-WEEKS and F-NO-FIGURE, is pending Meng's review).
  This departs from ENCODING-GUIDE section 4, which answers NOTHING where the text is silent or a case falls outside a scope limit (ruling (c) of 2026-11-05 among its rulings).
  On 2026-12-18 Meng approved an update to a public page describing this encoding, offered as valid only if silent texts keep refusing; Meng did not use the word "keep".
  So the refusal on a silent text is kept as this encoding's own departure: making it the rule for every encoding was a separate option that was not taken, and ENCODING-GUIDE section 4 and ruling (c) are unchanged.
  A NOTHING that a question answers with means a fact the case does not give: the regular rate of wages per hour (F-RATE), whether the employee is a redundant employee to whom subsection 212.1(1) applies (F-229-1-A), the day the position becomes redundant (F-230-2-DAY), the route taken under s 230(1) (F-230-2-2-ROUTE), and whatever is computed from one of them.
  Inside the encoding a `MAYBE` helper or record field also holds NOTHING for "there is none": the notice day of a route that gives no notice, the recall date or period that was not fixed, and the days-of-wages case of the seats' severance-pay helper, which no question can reach.
  A refusal (`REFUSE`, with its reason in plain words) means that the text read here says nothing about the case: under three months of service (F-UNDER-3-MONTHS), an absence that Regulations s 29 does not deem (F-29-OTHER; the Code's own leave provisions are not encoded), work that became federal in another way than a change in its activities (F-1-3), and, at the seats, severance under twelve months of service (F-SEAT-UNDER-12).
  Fewer than four complete weeks on record is refused too (F-FOUR-WEEKS), whether the employee has not had four such weeks, of whom s 31 says nothing, or the case does not record them.
  A refusal also means that the deposited sources or this encoding do not cover the case: a day before 1 February 2024, for which the encoding applies the earlier text of Division X (F-522, F-COMMENCEMENT-DATES); and a termination before 1 September 2019 with a transfer, when the earlier s 189 governs (F-189-GATE).
  A third kind of refusal is neither of these: a number or a date asked of a case that the provision takes out, where the law's answer is that there is none and the type cannot say so (F-NO-FIGURE).
  A definite answer stays a value: FULFILLED, FALSE, and the constructors of `Notice outcome` and `Severance outcome`, among them `an earlier text of Division X governs the case`, from which the functions that need a figure or a rule then refuse.
  A refusal cannot be caught, so a rule that must still answer tests the condition before it calls: the severance outcome gives the days of wages where a day's wages cannot be worked out.
  Evaluation reads left to right, so where a case both lacks a fact and falls in a gap, the one met first comes back: for the weekly wages a missing rate is met before too few weeks.
  A refusal that serves more than one result type is declared `GIVEN a IS A TYPE`, and each is one named definition with its `@ref` and its quotation.
  **Section 231's `WITHIN`s count from the day notice was given**, so a #TRACE of section 231 starts there, `AT (Day <notice day>)`, and not on the day the employer set about terminating where the traces of ss 230(1) and 230(2.2) start (F-231-START).
  The two outcome types (`Notice outcome`, `Severance outcome`) say why a duty does not arise, as a definite answer, so that "no duty" is never confused with "no answer".
- **A regulative rule has a `WITHIN` only where the source gives a time.**
  Where it gives none (wages in lieu, the severance pay) the rule has no `WITHIN` and a trace leaves it owed, not breached: F-230-1-TIME.
- **Each alternative the source lists is a leaf**, in inert style, with the facts in records so that a leaf reads as a path (`lay-off's strike`).
  The names that still contain "or" or "and" are labels of provisions, defined spans, or doublets: "employs one or more employees", "federal work, undertaking or business" (a unit of the Code's vocabulary), "becomes a federal work due to the lease or transfer" (refers back to the lease and the transfer, which are separate leaves), "a displaced employee ... entitled to notice or wages in lieu" (the heading of s 230(2.1)), the acts "give a statement in writing of benefits and pay" and "give notice in writing of the intention to terminate", "alter a term or condition of employment" (the doublet "term or condition" of s 231(a)), "the day the work is transferred, or the first day the second employer carries it out" (two limbs of s 189(1.2)(b), one chosen by one fact), "the earlier of ... and ..." and "the greater of two days wages ... and five days wages" (s 189(1.2)'s two days and s 235(1)(a) and (b), each a function of two values).
  The strings in the inert chains are labels of the provisions, condensed; only the `-- src:` lines are verbatim quotations, and `srcrefs.py` checks those.

## 5. Coverage table

Every provision in scope by subsection and paragraph, and every row the brief says to register as out of scope.
Dispositions: `encoded`; `inert` (quoted, a power, a repeal, or a fact the encoding takes as given); `out-of-scope` (with the reason); `deferred` (none).
**Counts: 113 rows: 70 encoded, 18 inert, 25 out-of-scope, 0 deferred.**
The counts are the output of the script that built the table, not a reader's count.

| provision | what it says | disposition | where, or why |
| --- | --- | --- | --- |
| s 166 `employer` | any person who employs one or more employees | encoded | clc-code-ss-166-189 `is an employer` (a helper that no rule reads, F-HELPERS) |
| s 166 `wages` | every form of remuneration for work performed, not tips and other gratuities | encoded | clc-code-ss-166-189 `is wages` (F-WAGES; a helper that no rule reads, F-HELPERS: the acts that pay wages take a bare number) |
| s 166 `collective agreement` | an agreement in writing between an employer or employers' organization and a trade union | inert | used as one fact, `Redundancy`'s `employer bound by a collective agreement`; its elements (in writing, terms of employment, the two parties) are what a witness would establish, not rules |
| s 166 `trade union` | any organization of employees formed for purposes that include regulating relations with employers | inert | used as the recipient `to the trade union` of the notice of s 230(2); a fact, not a rule |
| s 166 `general holiday` | New Year's Day, Good Friday and the rest, and any substituted day | inert | used as the fact `Week`'s `general holiday occurs` (Regulations s 31(3)(a)); the list of holidays is not reproduced: the Regulations ask only whether one occurs in the week |
| s 166 `overtime` | hours of work in excess of standard hours of work | inert | used as the fact `hours worked excluding overtime` (Regulations s 31); the standard hours of s 169 are Division I, out of scope |
| s 166 `day` | any period of twenty-four consecutive hours | inert | the encoding counts calendar days (F-DAY); a `day` of wages is the regular hours of work in a day (Regulations ss 31(2), 32(2)) |
| s 166 `week` | in relation to Division I, midnight on Saturday to midnight on the next Saturday | inert | defined for Division I only, so it says nothing for Divisions X and XI: a week is taken as seven days (F-WEEK) |
| s 166 other definitions (health care practitioner, industrial establishment, order, and the three repealed; `standard hours of work` is named in the `overtime` row) | not used by any provision in scope | out-of-scope | the brief pins s 166 to the definitions the provisions in scope use; none of these is used |
| s 189(1) lead-in | despite a lease or transfer of the work, the employment before and after is deemed continuous with one employer | encoded | clc-code-ss-166-189 `section 189(1) applies`, `the employment before and after the transfer is deemed continuous with one employer` |
| s 189(1)(a) | the work, undertaking or business is a federal work | encoded | `section 189(1) applies` |
| s 189(1)(b) | it becomes a federal work due to the lease or transfer | encoded | `section 189(1) applies` |
| s 189(1.1) | retendering: the second employer becomes responsible for the federal work | encoded | `section 189(1.1) applies`: reads the work's own `a federal work` and not the (2) portions (F-1-1-FEDERAL); section 519 of 2018, c. 27 is applied to it (F-519) |
| s 189(1.2) lead-in | (1) and (1.1) do not apply if the first day with the second employer is more than 13 weeks after the earlier of (a) and (b) | encoded | `section 189(1.2) disapplies subsections (1) and (1.1)` (F-13-WEEKS) |
| s 189(1.2)(a) | the employee's last day of employment by the first employer | encoded | `the earlier of the employee's last day with the first employer and the day of the transfer` |
| s 189(1.2)(b) | the day the work is transferred or the first day the second employer carries it out | encoded | `the day the work is transferred, or the first day the second employer carries it out` (F-1-2-CASE) |
| s 189(1.3) | for greater certainty, time before the work became federal counts if it became federal by a change in its activities | encoded | `first day of employment counting the time before the work became federal` (F-1-3) |
| s 189(1.4) | the period between the two employments is not counted | encoded | `the second employer's first day, moved back by the first employment` (F-GAP) |
| s 189(1.5) as consolidated | does not apply to the s 230 entitlement if the first employer complied with s 230 | encoded | `first employer complied, as the consolidated subsection 189(1.5) reads` |
| s 189(1.5) as replaced by 2018, c. 27, s. 457(2) (not in force) | ... if the first employer complied with subsection 212.1(1) or section 230, as the case may be | encoded | `first employer complied, as the amended subsection 189(1.5) would read` (F-1-5-CASE); the vintage is an input |
| s 189(1.6) | does not apply to the s 235 entitlement if the first employer paid severance pay | encoded | `first employer paid severance pay, subsection 189(1.6)` |
| s 189(2)(a) | for the purposes of subsection (1), a federal work includes a portion of the federal public administration deleted from Schedule I, IV or V to the Financial Administration Act and established as or becoming part of a corporation or federal work | encoded | `section 189(2)(a) applies to the portion`: seven leaves (Schedule I, IV, V; deleted; established as a corporation; becomes part of a corporation; becomes part of a federal work), each flipped by a test |
| s 189(2)(b) | ... and a portion included in such a portion that is severed from it and established as or becoming part of such a corporation or federal work | encoded | `section 189(2)(b) applies to the portion`: seven leaves, each flipped by a test |
| s 229.1 as consolidated | this Division does not apply to an employee whose termination is by way of dismissal for just cause | encoded | clc-division-x `section 229.1 as consolidated: this Division applies` |
| s 229.1(a) as replaced by 2018, c. 27, s. 484 (not in force) | a redundant employee to whom subsection 212.1(1) applies | encoded | `section 229.1 as replaced: this Division applies`; the fact is an input that may be NOTHING (F-229-1-A); s 212.1(1) is registered below |
| s 229.1(b) as replaced (not in force) | whose termination is by way of dismissal for just cause | encoded | `section 229.1 as replaced: this Division applies` |
| s 230(1) lead-in | an employer who terminates the employment must give the employee ... | encoded | `the employer's duty under subsection 230(1)`, `the duty under subsection 230(1) in the case` (regulative; F-230-1-TIME) |
| s 230(1)(a) | notice in writing of the intention to terminate on a date specified, at least the applicable number of weeks before that date | encoded | `paragraph 230(1)(a)` (F-AT-LEAST) |
| s 230(1)(b) | wages in lieu of notice, at the regular rate for the regular hours, for at least the applicable number of weeks | encoded | `paragraph 230(1)(b)` (F-230-1-TIME, F-RATE); the amount, as a decision function: `the wages in lieu of notice for the applicable weeks` |
| s 230(1)(c) | any combination of notice and wages in lieu totalling at least the applicable number of weeks | encoded | `paragraph 230(1)(c)` |
| s 230(1.01) | whether or not the employee has a right to redress | encoded | `the obligation under subsection 230(1) applies, whether or not the employee has a right to redress` (F-230-1-01) |
| s 230(1.1) lead-in | the applicable number of weeks for subsections (1) and (2) | encoded | `the applicable number of weeks` |
| s 230(1.1)(a) | two weeks, at least three consecutive months | encoded | `the weeks set out in subsection 230(1.1) for completed months` |
| s 230(1.1)(b) | three weeks, at least three consecutive years | encoded | same |
| s 230(1.1)(c) | four weeks, at least four consecutive years | encoded | same |
| s 230(1.1)(d) | five weeks, at least five consecutive years | encoded | same |
| s 230(1.1)(e) | six weeks, at least six consecutive years | encoded | same |
| s 230(1.1)(f) | seven weeks, at least seven consecutive years | encoded | same |
| s 230(1.1)(g) | eight weeks, at least eight consecutive years | encoded | same |
| s 230(2) | notice in writing to the trade union and the employee that the employee's position has become redundant | encoded | `the employer's duty under subsection 230(2)`, `the duty under subsection 230(2) in the case`: turns on its three conditions and on no termination (F-230-2-NOTERM, F-230-2-DAY); the three conditions as a decision function, `subsection 230(2) applies to the case`, and the last day for the notice, `the last day for the notice of redundancy in the case` |
| s 230(2.1) | for greater certainty, a displaced employee whose employment is terminated is entitled to notice or wages in lieu | encoded | `a displaced employee whose employment is terminated is entitled to notice or wages in lieu` |
| s 230(2.2) lead-in | a statement in writing of vacation benefits, wages, severance pay and any other benefits and pay as at its date | encoded | `the employer's duty under subsection 230(2.2)`, `the duty under subsection 230(2.2) in the case`: owed whatever the weeks, and with no WITHIN where the route is not known (F-230-2-2-ROUTE, F-ASAP) |
| s 230(2.2)(a) | notice route: as soon as possible, not later than two weeks before the termination | encoded | `the latest day for the statement of benefits`, and in a case `the latest day for the statement of benefits in the case` |
| s 230(2.2)(b) | wages in lieu route: not later than the date of termination | encoded | same |
| s 230(2.2)(c) | combination route: as soon as possible, not later than two weeks before, unless the notice is shorter, then the day notice is given | encoded | same |
| s 230(3) | except where prescribed by regulation, a lay-off is a termination | encoded | `the employer is deemed to have terminated the employment, Division X` |
| s 231 lead-in | where notice is given under s 230(1), the employer ... | encoded | `the employer's duty under section 231`, `the duty under section 231 in the case`: asks s 229.1 and s 522 first (F-231-START) |
| s 231(a) | shall not thereafter reduce the rate of wages or alter any other term or condition except with the written consent | encoded | `paragraph 231(a)` (two acts, F-231-END) |
| s 231(b) | shall pay regular wages for regular hours between the notice and the date specified | encoded | `paragraph 231(b)`: one payment or instalments (F-231-B, F-INSTALMENTS) |
| s 232 | after more than two weeks past the date specified, employment shall not be terminated except by consent, for just cause, or if the employer again complies with s 230(1) | encoded | `the employer's duty under section 232`, `the first day on which section 232 protects the employment` (F-232-DAY); asks s 229.1 and s 522 first |
| s 233 lead-in | the Governor in Council may make regulations | inert | a power; the regulations made under it that are in scope are encoded in clc-regulations.l4 |
| s 233(a) | circumstances in which a lay-off is not deemed a termination | inert | exercised by Regulations s 30 (encoded) |
| s 233(b) | [Repealed, R.S., 1985, c. 9 (1st Supp.), s. 11] | inert | repealed |
| s 233(c) | absences deemed not to interrupt continuity; `regular hours of work` | inert | exercised by Regulations ss 29, 31, 32 (encoded) |
| s 234 | section 189 applies for the purposes of this Division | encoded | `first day of the period of continuous employment, Division X` |
| s 235(1) lead-in | an employer who terminates the employment of an employee with twelve consecutive months of continuous employment shall, except for just cause, pay the greater of (a) and (b) | encoded | `the severance outcome` (days of wages when there is no rate: F-RATE), `the employer's duty under subsection 235(1), with no day set` / `with a day set` (F-INSTALMENTS) |
| s 235(1)(a) | two days wages at the regular rate for the regular hours for each completed year of employment within the term of continuous employment | encoded | `the greater of two days wages for each completed year and five days wages` (F-SEVERANCE-YEARS) |
| s 235(1)(b) | five days wages at the regular rate for the regular hours | encoded | same |
| s 235(1.1) | whether or not the employee has a right to redress | encoded | `the severance outcome, whether or not the employee has a right to redress` (F-235-1-1) |
| s 235(2)(a) | except where otherwise provided by regulation, a lay-off is a termination | encoded | `the employer is deemed to have terminated the employment, Division XI` |
| s 235(2)(b) | [Repealed, 2011, c. 24, s. 167] | inert | repealed |
| s 236 lead-in | the Governor in Council may make regulations for the purposes of this Division | inert | a power; see s 233 |
| s 236(a) | circumstances in which a lay-off is not deemed a termination | inert | exercised by Regulations s 30 (encoded) |
| s 236(b) | [Repealed, R.S., 1985, c. 9 (1st Supp.), s. 12] | inert | repealed |
| s 236(c) | methods for determining whether severance benefits under an employer's plan are equivalent to those required | inert | a power; no regulation made under it is in the deposited Regulations ss 29 to 32 or in scope |
| s 236(d) | absences deemed not to interrupt continuity; `regular hours of work` | inert | exercised by Regulations ss 29, 31, 32 (encoded) |
| s 237 | section 189 applies for the purposes of this Division | encoded | `first day of the period of continuous employment, Division XI`: with a transfer and a date of termination before 2019-09-01, when s 189(1) to (1.6) came into force, the encoding refuses (F-189-GATE) |
| Regulations s 29 lead-in | for Divisions IV, VII, VIII, X, XI, XIII, XIV and XV.2, an absence is deemed not to have interrupted continuity if (a) or (b) | encoded | clc-regulations `an absence is deemed not to have interrupted continuity of employment`, `continuity of employment was not interrupted` (Divisions X and XI only; F-29-OTHER) |
| Regulations s 29(a) | absent as a result of a lay-off that is not a termination under the Regulations | encoded | `Regulations s 29(a)` |
| Regulations s 29(b) | the employer permits or condones the absence | encoded | `Regulations s 29(b)` (two leaves: permits; condones) |
| Regulations s 30(1) lead-in | for Divisions IX, X and XI, subject to (2), a lay-off is not deemed a termination where (a) to (f) | encoded | `a lay-off is not deemed a termination under Regulations s 30(1)` (Divisions X and XI only) |
| Regulations s 30(1)(a) | a result of a strike or lockout | encoded | `Regulations s 30(1)(a)` (two leaves) |
| Regulations s 30(1)(b) | 12 months or less and mandatory under a minimum work guarantee in a collective agreement | encoded | `Regulations s 30(1)(b)` |
| Regulations s 30(1)(c) | three months or less | encoded | `Regulations s 30(1)(c)` |
| Regulations s 30(1)(d) | more than three months, notified in writing, recalled as notified | encoded | `Regulations s 30(1)(d)` (F-30-1-D) |
| Regulations s 30(1)(e) | more than three months and (i) payments, (ii) pension or insurance payments, (iii) SUB, (iv) disqualified from SUB | encoded | `Regulations s 30(1)(e)` (six leaves) |
| Regulations s 30(1)(f) | more than three months but not more than 12 and recall rights under a collective agreement | encoded | `Regulations s 30(1)(f)` |
| Regulations s 30(1.1) | [Repealed, SOR/2020-138, s. 1] | inert | repealed |
| Regulations s 30(1.2) | [Repealed, SOR/2020-138, s. 1] | inert | repealed |
| Regulations s 30(2) | re-employment of less than two weeks is not included in the term for (1)(c), (d) and (f) | encoded | `the term of the lay-off, leaving out re-employment of less than two weeks, is at most this many months` (F-30-2-SCOPE, F-TWO-WEEKS) |
| Regulations s 31(1) | Division X: regular hours in a week, hours not averaged: actual hours excluding overtime in the four complete weeks, divided by four | encoded | `Regulations s 31(1)` (F-FOUR-WEEKS) |
| Regulations s 31(2) | Division XI: regular hours in a day: the same hours divided by 20 | encoded | `Regulations s 31(2)` |
| Regulations s 31(3)(a) | a complete week: no general holiday occurs | encoded | `is a complete week` |
| Regulations s 31(3)(b) | no annual vacation is taken | encoded | `is a complete week` |
| Regulations s 31(3)(c) | the employee was not absent from work for any other reason | encoded | `is a complete week` |
| Regulations s 32(1) | Division X: regular hours in a week where hours are averaged: 40 | encoded | `regular hours of work in a week, for Division X` |
| Regulations s 32(2) | Division XI: regular hours in a day where hours are averaged: eight | encoded | `regular hours of work in a day, for Division XI` |
| Code Division IX, ss 211 to 229 (group termination) | notice and duties on a group termination; s 228 waiver; s 229 collective-agreement displacement | out-of-scope | pinned out by the brief, except as the provisions in scope refer to it; Division X's only reference is the not-in-force s 229.1(a) to s 212.1(1), which is taken as an input |
| Code s 212.1(1), not in the in-force text | the redundant employee's notice, wages in lieu or both (2018, c. 27, s. 480, not in force) | out-of-scope | referred to by the not-in-force s 229.1(a) and s 189(1.5); the section is in the Code's AMENDMENTS NOT IN FORCE block and Division IX is out of scope: registered, not encoded (F-229-1-A) |
| Code ss 240 to 246 (unjust dismissal and remedies) | complaints, reports, orders | out-of-scope | pinned out by the brief; ss 230(1.01) and 235(1.1) say the duties apply whether or not these exist (the other provisions of these Divisions that name Division X or XI are in the row below) |
| Code ss 251.1 and following (payment orders) | inspection, payment orders, appeals | out-of-scope | pinned out by the brief |
| Code s 167 and Part III generally: application | which employers and employees Part III applies to | out-of-scope | pinned out by the brief: whether Part III applies to an employer at all is an input of the caller, not encoded |
| Code s 168(1) | more favourable rights and benefits under another law, custom or contract are saved | out-of-scope | it limits what Part III takes away; it adds no rule to Divisions X and XI, and the sources give no rule for comparing benefits |
| Regulations s 29.1 to 29.3 | prescribed circumstances for complaints under ss 240(3)(b), 247.99(3)(b), 251.01(3)(b) | out-of-scope | complaints, pinned out by the brief |
| Regulations ss 17, 18 and 18.1 (regular rate of wages for other purposes) | regular rate of wages for general holidays, leaves and appeal attendance | out-of-scope | each names the sections of the Code it is for (197, 206.51, 206.6, 206.7, 210, 239, 251.12); none names Division X or XI |
| Regulations s 19(6) (multi-employer employment) | for the purposes of subsections ... 230(1), 235(1) ... an employee engaged in multi-employer employment is deemed continuously employed | out-of-scope | TOUCHES SCOPE: it says how continuity is read for ss 230(1) and 235(1) for longshoring employees of a multi-employer unit; the brief pins the Regulations to ss 29 to 32; not encoded (F-19-6) |
| Regulations s 20(1) to (3) (determination of hourly rate of wages) | for an employee paid on a time basis other than hourly, the regular hourly rate is the wages paid for work performed divided by the hours required to perform it | out-of-scope | TOUCHES SCOPE: it is the only method in the deposited Regulations for a `regular rate of wages` of a time-paid employee who is not paid by the hour, and sections 230(1)(b) and 235(1) use that expression; the brief pins the Regulations to ss 29 to 32, so the rate is an input (F-RATE) |
| Regulations s 28 and the rest of the Regulations outside ss 29 to 32 | exemptions from Division IX and everything else | out-of-scope | pinned out by the brief |
| Related Provisions: 2018, c. 27, s. 519 | s 189(1.1) applies only if the second employer first carries out the work on or after the day s 457 came into force | encoded | `section 189(1.1) is in force for the first day the second employer carries out the work`: (1.1) applies where the first day is on or after 2019-09-01, the day s 457 came into force (the consolidation's metadata, not statute text: F-519, F-COMMENCEMENT-DATES) |
| Related Provisions: 2018, c. 27, s. 522 | notice under 230(1)(a) given before s 485 came into force is governed by Division X as it then read | encoded | `the text of Division X as consolidated governs the case`: before 2024-02-01, the day s 485 came into force, an earlier text governs and the weeks say so (`an earlier text of Division X governs the case`); on or after it the text governs; asked of every duty of the Division, including s 230(2) (of the redundancy day) and every route, which is a reading (F-522, F-COMMENCEMENT-DATES); the earlier text itself is not in the deposit |
| Not in force: 2018, c. 27, s. 521 (in the AMENDMENTS NOT IN FORCE block) | an employer who gave notice under s 212(1) before s 479 came into force: Divisions IX and X as they read on the day the notice was given apply to the employer and the employees affected | out-of-scope | it bears on which vintage of s 229.1 an employee has: for an employee affected by such a group notice the text of Division X is the text on the day the notice was given, and which s 229.1 that was depends on whether s 484 had commenced then, which the deposit does not say; the `Vintage` input is the caller's to choose by it (F-521) |
| Code ss 240(1.01), 242(5), 246.1(1.1), 247.99(1.1), 251(1.1) and 251.01(4) | remedies provisions that name Division X, Division XI or ss 230(1) and 235(1): compliance with Divisions X and XI does not affect a complaint; a payment under 230(1) or 235(1) may be taken into account in an order; the Head may find whether an employee was dismissed for just cause for Division X or XI | out-of-scope | complaints and remedies, pinned out by the brief; they add no rule to Division X or XI, but each names them: ss 230(1.01) and 235(1.1) are the only interaction that changes an answer here |
| Related Provisions: 2024, c. 17, s. 256 | ongoing complaints take ss 230(1.01) and 235(1.1) of the new Act | out-of-scope | complaints, pinned out by the brief |
| Not in force: 2018, c. 27, ss 478 to 480 (Division IX; new s 212.1) | group termination, including 212.1(7)(d) (refers to Division X) and 212.1(8) (a statement of benefits in the words of s 230(2.2)) | out-of-scope | Division IX; noted because 212.1(7)(d) and (8) would sit beside Division X if in force |
| Not in force: 2018, c. 27, s 481 (s 227(e) regular rate of wages and regular hours of work) | a regulation power for Division IX | out-of-scope | Division IX regulation power |
| Not in force: 2018, c. 27, s 482 (repeal of s 228) | Division IX waiver | out-of-scope | Division IX |
| Not in force: 2018, c. 27, s 498(5) (s 251.01(4)) | complaints may relate to amounts under 212.1(1), 230(1) and 235(1) | out-of-scope | complaints |
| Not in force: 2018, c. 27, s 505(3) (s 264(1)(e.1)) | regulations on wages and other amounts under Divisions V, VII, VIII, IX, X and XI for employees paid other than by time | out-of-scope | touches Divisions X and XI: it widens a regulation power that has no regulation in the deposit; the effect is that `regular rate of wages` for such employees is a gap either way (F-RATE) |
| Not in force: 2018, c. 27, s 460 (s 203(2)(b)) | multi-employer regulations may modify Divisions I.1, IV, V, VII, VIII, IX, X, XI, XIII or XIV | out-of-scope | multi-employer employment, not in the pinned scope; names Divisions X and XI |
| Not in force: 2024, c. 17, s 255 (s 264(1)(g), (g.1)) | regulations specifying activities that are or are not work, and defining expressions, for the Part or any Division | out-of-scope | a regulation power; no regulation is deposited |
| Not in force: 2024, c. 17, s 257 (212.1(1.1) and s 242(5)) | 212.1(1.1) repeats 230(1.01) for Division IX; 242(5) mentions payments under 212.1(1), 230(1) or 235(1) | out-of-scope | Division IX and complaints |
| Other not-in-force blocks of the Code (publication of convictions, leaves, Policy on Disconnecting, and so on) | 2017, c. 20; 2018, c. 27 s 312; 2021, c. 27; 2022, c. 10; 2023, c. 15; 2024, c. 15; 2024, c. 17 other sections | out-of-scope | none touches a provision in scope |
| Not in force: Regulations, SOR/2025-240, s 9(1) | adds `Leave for placement of child` to Schedule II | out-of-scope | does not touch ss 29 to 32 |

## 6. Fork register

Every ambiguity met: the readings seen, the one taken, and the words that license each.
A reading not taken is one a reviewer may choose; each says what it would change.

**F-IA-TIME. Copy the Interpretation Act encoding's time module, or write what is needed?**
Not copied.
The module `ca-interpretation-time.l4`'s `NOTES.md` says it refuses to count weeks ("the Act does not define a week"), which the notice rules need.
It is not a matter of the compiler: `main` build 109 reads its `@lang`, `REFUSE` and `YMD`.
`clc-dates.l4` is written here: the day arithmetic, weeks as seven days, and months counted as `add months` counts them.
Nothing is copied, so no module, commit or sha256 is recorded in section 13.

**F-WEEK. How long is a week?**
Readings: seven days (the ordinary meaning, and what a count of "weeks" over dates needs); no answer (the Code defines `week` for Division I only, s 166, and the Regulations for s 18.1 only, so nothing says it for Divisions X and XI).
Taken: seven days, in one place (`days in a week`).
The Interpretation Act encoding's time module takes the other reading and refuses.
Changing it changes every date limit.

**F-AT-LEAST. "at least the applicable number of weeks ... before that date" (s 230(1)(a)); "not later than two weeks before the date of the termination" (s 230(2.2)).**
Readings: (A) the notice is given on or before the day that is N weeks, 7 N days, before the date specified, so notice given on 1 December for a date of 15 December is two weeks; (B) the Interpretation Act s 27(1) counts "at least" a number of days between two events with both days excluded (the module's quotation of s 27(1)), which makes it 7 N plus one days.
Taken: (A).
The Code speaks of weeks, the Act of days, and nothing says a week reduces to days for s 27(1).
Under (B) the latest day for notice moves back one day and the weeks of notice in route (c) are (days minus one) over seven.
Where a duty is "not later than" a date, the encoding takes the date itself as the last day.
The independent test author took (B) as their primary reading (their scenario CB04: notice dated 35 days before a date, N = 5, needs 36): that assertion fails here and is kept failing (section 15, class c).

**F-MONTH. Months.**
A period of N months is counted with the day of the month kept, or the last day of a shorter month: `add months`, which is the Interpretation Act s 28(c) as the time module quotes it.
Taken: that.
Alternative: months of 30 days, or 30.4375 days: rejected, the sources and the Act count calendar months.

**F-COMPLETED. When are three months, or N years, "completed"?**
Readings: (A) on the day that is N months (12 N months) after the first day (an employee who began on 1 January has completed three months on 1 April); (B) on the day after that day (Interpretation Act s 28(b) excludes the specified day, so the three months after 1 January end on 1 April and are complete when 1 April has passed).
Taken: (A).
"has completed at least three consecutive months of continuous employment" counts the months of employment from the first day, and A is the usual reading for anniversaries.
Under (B) every completed-service tier starts one day later.
A first day of 29 February counts a year complete on 28 February, as `add months` clamps.
(Q), added in the fix round from the independent test author: employment on the first day counts, so a period is completed at the end of the day before its anniversary (an employee who began on 1 April has completed three months at the end of 30 June), and a date of termination of 30 June, on which the employee works, is a completed three months.
The words for (Q): the employment runs from the first day through the date of termination, and "has completed at least three consecutive months" is true of a period from 1 April to 30 June inclusive.
The words for (A): the date of termination is the day employment ends, a point, and the three months are complete on the anniversary day.
Under (Q) every tier starts one day earlier than under (A) and one day earlier than the anniversary; the answer table's pairs two days before and on the anniversary agree under every reading.
The test author's CB01 to CB03 (four assertions: the day before the 3-month, 12-month and 3-year anniversaries) take (Q); they fail here and are kept failing (section 15, class c).
The seat cases pin (A) at the anniversary, with a pair a day either side: first day 1 January 2024, employment ending 31 December 2026 gives two weeks and ending 1 January 2027 three; the same for three months (1 October 2026) and for twelve months of severance pay (1 January 2026); the seat's "day employment ends" asks for the date of termination, and which day that is for a person whose last day worked is 31 December is exactly this fork.

**F-AT-TERMINATION. At what date is service measured for the tiers of s 230(1.1) and the years of s 235(1)?**
Readings: the date of termination (the date specified in the notice); the day notice is given.
Taken: the date of termination, which is a field of the case.
Under the other reading an employee who passes a tier during the notice period loses it.
The sources do not say.

**F-UNDER-3-MONTHS. An employee with less than three months of continuous employment.**
Readings: the table of s 230(1.1) sets out no number of weeks, so there is none; or it means no notice is owed (0 weeks).
Taken: there is none, and the encoding refuses with that reason.
The words: "The applicable number of weeks ... is (a) two weeks, if the employee has completed at least three consecutive months" and nothing below it.
The brief forbids 0 as a default.
The duty under s 230(1) is then refused as well; the statement of s 230(2.2) is still owed (F-230-2-2-ROUTE).

**F-230-1-TIME. When must wages in lieu be paid, and the severance pay?**
Readings: no time is set (the text has none for (b), and none in Division XI); by the date of termination; with the next regular pay day (not in the sources).
Taken: no time.
So a rule for paragraph (b), and for s 235(1) when no day is supplied, has no `WITHIN`, and a trace leaves the payment owed, never breached (the traces of route (b) with $4,999 paid, of the severance pay with a year of silence, and of the severance pay with $1,199 paid, in `clc-tests-traces.l4`).
For s 235(1) the case may carry a day from another source (`day the employer must pay by`), and the rule then has that `WITHIN`.
Paragraph (a)'s time is set: the notice is "at least" N weeks before the date, so its `WITHIN` is the last day for it, and when that passes the notice route is lost and the pay routes still stand.
A reviewer who reads "by the date of termination" into (b) changes one `WITHIN` and makes route (b) breachable.
The independent test author asserts "breached as at 30 September 2027" for 21 scenarios in which no route is met (their OR-7, which in their own notes says the sources set no time and that a breach is not asserted): each is `not FULFILLED` here, with the pay routes still owed, and the 21 expectations `lacks "pay wages in lieu of notice"` are unmet and kept so (section 15, class c: one fork, not 21).

**F-230-1-OVERLAP. Routes (a) and (c).**
Route (c), "any combination", includes full notice with no wages, so (a) and (c) overlap.
Taken: three separate rules joined by `ROR`, one for each paragraph, which is what the text lists; a case that satisfies (a) satisfies the compound at once.
Route (c) is one state rule, `paragraph 230(1)(c)`: a notice or a payment, in either order, each taking its weeks off what is still owed (F-INSTALMENTS, F-FRACTIONS); the notice's `WITHIN` is the date of termination, counted from the arming day or, after a payment, from that payment (a late notice is still shut out by the day the notice itself carries: it must be given on or before the date specified); the payments have no `WITHIN` (same reason as (b)).

**F-230-2-DAY. From what day are the weeks of notice under s 230(2) counted?**
Readings: back from the day the position becomes redundant; back from the day the employee would be displaced; no day (the text gives none).
Taken: back from "the day the position becomes redundant", a field of the case that may be NOTHING, in which case the duty is NOTHING.
The duty is to give "at least the applicable number of weeks' notice ... in writing to the trade union ... and to the employee that the employee's position has become redundant"; the weeks are those of s 230(1.1).
Two recipients, each its own leaf (`to the trade union`, `to the employee`), joined by `RAND`: both must be told in time.
Which text of the Division governs is asked of the redundancy day (F-522), not of the day the notice is due, so the notice's own last day can fall before 1 February 2024 while the redundancy day does not: a redundancy on 1 February 2024 of an employee with four weeks has a last day of 4 January 2024 (the seat cases pin it, with a redundancy on 31 January 2024 being refused).
Two readings of a notice due before 1 February 2024: (A) taken: the consolidated text governs because the redundancy day is on or after the day s 485 came into force, so a notice due on 4 January 2024 is late under it; (B) section 522 keeps "Division X ... as it read immediately before" for a notice "given ... before the day on which section 485 ... comes into force", which supports that nothing under the consolidated s 230(2) can fall due before 1 February 2024, so the question is asked of the last day for the notice and the answer is refused (the earlier text) when that day is before 1 February 2024.
(B) changes the answer for a redundancy from 1 February to 27 March 2024 (eight weeks is 56 days: a redundancy on 27 March 2024 has the last day 31 January 2024, and one on 28 March 2024 has 1 February 2024, which is not before 1 February; with fewer weeks the range is shorter) whose last day falls before 1 February: a duty with a deadline already past (A) is refused (B); a redundancy later than that is the same under both.
Section 522 speaks of a notice under paragraph 230(1)(a) and not of s 230(2), which is a further reason the encoding takes (A).

**F-230-2-NOTERM. Does s 230(2) need a termination?**
The three conditions of s 230(2) are that the employer is bound by a collective agreement, that it lets an employee whose position becomes redundant displace another, and that the position of an employee so authorized becomes redundant.
Nothing in them requires that employee's employment to end (s 230(2.1): "any employee who is displaced and whose employment is terminated" is the one who gets notice or pay under s 230(1)).
The first draft asked whether the case's employer had terminated the employment, and a lay-off that is not a termination switched the duty off: wrong, and the refuters found it.
Taken: the duty turns on its three conditions, on s 229.1 (asked as it is for every duty of the Division) and on the day the position becomes redundant; the weeks are those of s 230(1.1) for the service completed on that day (F-230-2-DAY).
Left over: a `Case` still has a mandatory `Termination` record, so an employee who is never laid off or terminated at all must still be entered with a record; the duty reads nothing from it but `dismissal for just cause` and the s 212.1(1) fact (through s 229.1), and the tests enter the employee with a lay-off that is not a termination (`a case of a redundant position, employee laid off`).

**F-230-2-2-ROUTE. The statement of s 230(2.2) when the route taken under s 230(1) is not known.**
"An employer must give any employee whose employment is terminated a statement in writing ..." is owed whatever the weeks; only the latest day depends on the route, (a) to (c).
Readings: no answer (NOTHING) because the latest day cannot be computed; the statement is owed, with no day (a rule with no `WITHIN`, which a trace leaves owed and never breached).
Taken: the second; the same for an employee of under three months, whose weeks are refused, because the statement does not depend on the weeks.
The independent test author asserts NOTHING for a case with no route and no notice or wages (their S16, OR-9); that assertion fails here and is kept failing (section 15, class c).
Without a route the rule does not require "as soon as possible": it is a limb of (a) and (c) only and the route is unknown.

**F-ASAP. "as soon as possible" (s 230(2.2)(a) and (c)).**
It is a standard of conduct and not a date.
Taken: a fact the case supplies (`given as soon as possible` in the act), required as a leaf beside the latest day for routes (a) and (c) and NOT for route (b), whose paragraph does not say it (`the statement must be given as soon as possible`; a refuter found the first draft required it for every route).
The latest day is computed; whether the statement was given as soon as possible is not.
A statement that is not as soon as possible does not satisfy the rule, and the duty is then breached at the latest day.

**F-231-END. How long does s 231(a) last?**
"shall not thereafter reduce the rate of wages or alter any other term or condition of employment": nothing ends the "thereafter".
Taken: it ends at the date specified in the notice, which is also when the notice period ends.
Two acts, each its own leaf (reduce the rate of wages; alter a term or condition), joined by `RAND`.

**F-231-B. What does s 231(b) require, and by when?**
"shall, between the time when the notice is given and the date specified therein, pay to the employee his regular rate of wages for his regular hours of work."
Readings: pay for each hour as it falls due (no date within the period given); pay for the whole period by the date specified.
Taken: the amount is the weekly wages times the days of notice over seven, owed by the date specified, in one payment or instalments (F-INSTALMENTS).
The sources name no day of payment.

**F-231-START. When is section 231 armed?**
Its `WITHIN`s count from the day notice was given: "Where notice is given", "shall not thereafter", "between the time when the notice is given and the date specified".
A #TRACE of section 231 therefore starts `AT (Day <the day notice was given>)`, and not on the day the employer set about terminating, which is where the traces of s 230(1) and s 230(2.2) start.
Started earlier, the section 231(b) window ends too soon and a payment on the last day shows as a breach.
The function and the traces say so.

**F-INSTALMENTS. Is the pay, or the wages, one payment?**
Sections 230(1)(b) and (c), 231(b) and 235(1) say "pay" and "wages in lieu" and say nothing of a single payment, or of the notice coming before a payment.
Taken: payments accumulate: each takes its weeks (or dollars) off what is still owed, until nothing is.
Two acts record a payment where there are two: the instalment act (`pay an instalment of ...`), which carries the day it is paid, and the one-payment act (`pay regular wages for regular hours of work`, `pay severance pay`), which carries none.
**Where the text dates nothing, the acts count alike:** wages in lieu (paragraphs 230(1)(b) and (c), which have only the one-payment act) and severance with no day set (where both acts accumulate; a verifier found the instalment act ignored there, so that a full $1,200 paid as one instalment was owed for ever: fixed, with traces of a full instalment, two instalments, and the two acts mixed).
There a part payment counts, and a shortfall is owed and never a breach (F-230-1-TIME), a year on too.
**Where a day matters** (s 231(b), "between the time when the notice is given and the date specified therein, pay"; and s 235(1) with a day set) a shortfall left after the date specified (or the day set) is a breach on the next day.
There the instalment act counts at any size and is shut out if its day is after the date; but a part payment recorded with the one-payment act cannot be placed in time, and a window counted again from it ends late (a comparison probe: $1,999 of $2,000 paid on 20 January, the date specified 30 January, was breached only on 1 March).
**Recording convention, and its limit, stated plainly.**
The one-payment act is accepted in a dated rule for all that is still owed (FULFILLED).
A part payment made with it is not counted, and the result is a breach whose reason says to record a part payment with the instalment act.
This is a convention of the encoding and not what the Code requires: five weekly payments of $1,000, made in time, are FULFILLED recorded as instalments and a breach recorded with the one-payment act; $1,000 with the one-payment act and $1,000 as an instalment is a breach where two instalments are not; two payments of $600 for severance with a day set likewise.
In every such case the money was paid in time, and the result is a limit of the recording and not a finding that the employer breached s 231(b) or s 235(1).
Why a breach and not something softer: L4 has no result "cannot tell", and an obligation left open prints as owed, which is no better.
How it prints depends on the compiler: `main` prints the part payment's own breach (the reason "a part payment was recorded without its day: ... record a part payment with the instalment act, which carries its day") beside the lapse; `unstable` discards a breach inside a `ROR` side and prints only the open side, so there the advice is in the text of the lapse, which carries it too; both end in BREACHED with that advice in the printed result, and the traces check that.
The lapse reason is worded so that it is true in both cases, money short and a part payment recorded without its day: "the regular rate of wages for the regular hours of work is not shown to have been paid between the notice and the date specified: either the amount was not paid in full, or a part payment was recorded without its day (record a part payment with the instalment act, which carries its day)" (for s 235(1) with a day set, "the severance pay is not shown to have been paid by the day set: ...").
Its main clause does not say that nothing was paid, because on `unstable` that line is the only one printed and $600 plus $600 paid in time must not read as nothing paid; the words "was not paid" stay only in the alternative that is true when money is short, and one expectation of the independent file needs them (its trace H06, an undated $200 short payment, expects the result to contain "was not paid"; that file is not edited).
The one-payment act could not be given a day or removed: `tests-independent.l4`, which is not edited, builds it with one argument (the amount) in its traces of ss 231 and 235.
In paragraph (c) a payment re-arms the window of the notice leg from the payment (the notice act carries its own days, and `given AT MOST specified` still shuts out a notice dated after the date of termination), so the breach of a lost notice route can print late; it is not a breach of the duty, which has no payment deadline.
Route (c) takes a payment before the notice as well as after it.
**The day an act carries and the day it happens.**
A notice that bears an earlier date than the day it was really given is taken at its date (the traces start each notice at the day it carries).
An instalment likewise: the window for what is left is the days from the instalment's own day to the date specified, counted from the moment the act occurs, so an instalment made after the date specified but dated before it is accepted (a verifier's probe: $1,000 made on 25 January and dated 16 January, then $1,000 made on 5 February and dated 30 January, with the date specified 30 January 2027, was FULFILLED, where the honest dates are BREACHED).
The day an instalment carries is the day it counts: the encoding cannot check it against the clock of a trace.
`traces.py` checks that every instalment in a test is dated the day of its `AT`, so that a test cannot disagree with itself.
The first draft took one payment only and showed five weekly payments of an employee's ordinary pay as a breach of s 231(b); the second draft let a part payment with the one-payment act count (a verifier's finding), which made the shortfall undatable; version 0.6.0 counted a part payment only with the instalment act and let a part payment with the one-payment act vanish until the lapse (a verifier's finding: the same payments got opposite answers by act); version 0.7.0 made that loud and labelled it a recording convention; version 0.7.1 reworded the lapse reason so that its main clause is true in both cases.

**F-FRACTIONS. Fractions of a week in route (c).**
"the total of the number of weeks of notice in writing and the number of weeks for which wages are paid in lieu of notice is equivalent to at least the applicable number of weeks".
Readings: whole weeks on each side; fractions on each side.
Taken: fractions (days over seven, dollars over the weekly wages): 34 days of notice (4 weeks and 6 days) and $143 (0.143 of a week of $1,000) make five weeks.
Under whole weeks that employer owes a fifth week of wages.

**F-232-DAY. "continues to be employed ... for more than two weeks after the date specified" (s 232).**
Taken: the 15th day after the date specified is the first day on which the section protects the employment (`the first day on which section 232 protects the employment`); an employee kept on to the 14th day only is not protected.
Under the other reading ("more than two weeks" starts at the 14th day) one day moves.
The rule is a `SHANT` with no `WITHIN`, armed on that day.
Its three ways out (written consent; dismissal for just cause; again complying with s 230(1)) are leaves of the guard.

**F-229-1-A. The amended s 229.1(a) refers to s 212.1(1).**
Section 212.1(1) is in the Code's AMENDMENTS NOT IN FORCE block (2018, c. 27, s. 480) and not in the text in force; Division IX is out of scope.
Taken: whether the employee is "a redundant employee to whom subsection 212.1(1) applies" is an input, a MAYBE BOOLEAN, and the amended vintage answers NOTHING when it is NOTHING and the termination is not a dismissal for just cause.
The consolidated vintage does not read it.

**F-1-5-CASE. "complied with subsection 212.1(1) or section 230, as the case may be" (amended s 189(1.5)).**
Readings: subsection 212.1(1) where it applied to the first employer's termination, section 230 where it did not; either, whichever was complied with.
Taken: the first.
The consolidated vintage reads only "complied with that section" (s 230).

**F-1-3. Subsection 189(1.3).**
"if an employer's work ... becomes a federal work ... due to a change in its activities, ... an employee's period of continuous employment by the employer includes any period in which the work ... was not a federal work."
The text says what happens when it became federal by a change in its activities.
Taken: then the time before counts; if it became federal in another way, and the employment began before that day, the sources do not say, and the encoding refuses.

**F-GAP. Subsection 189(1.4): "any period between their employment by the first employer and their employment by the second employer is not included".**
Taken: the first employment's length in days (first day to last day, both counted) is subtracted from the second employer's first day, and years and months are counted from the day that gives.
Around a leap day the result can differ by a day from adding the two periods in years, months and days.

**F-13-WEEKS. "more than 13 weeks after the day that is the earlier of".**
Thirteen weeks are 91 days; "more than" is more than 91 days after.

**F-1-1-FEDERAL. Is s 189(2) read into s 189(1.1)?**
Subsection (2) begins "For the purposes of subsection (1), a federal work, undertaking or business includes ..."; subsection (1.1) speaks of "any particular federal work, undertaking or business".
Readings: (2) reaches only (1), as written; (2) also reaches (1.1).
Taken: as written: `section 189(1.1) applies` reads the work's own `a federal work` leaf.
The first draft read (2) into (1.1) and a refuter found it.
Under the other reading a retendering of a deleted portion that is no federal work would carry service over.

**F-1-2-CASE. 189(1.2)(b) "the day on which the federal work ... is transferred or the first day the second employer carries out the federal work ..., as the case may be".**
Taken: the first day the second employer carries it out where the second employer became responsible by retendering (subsection (1.1)); the day it was transferred otherwise.
The `Transfer of work` record holds both days.

**F-WAGES. "wages includes every form of remuneration for work performed but does not include tips and other gratuities".**
Taken: remuneration for work performed is wages unless it is a tip or another gratuity; "includes" is read as saying what is certainly wages, and the exclusion as certain.
The sources say nothing of a payment that is neither remuneration for work performed nor a gratuity.

**F-29-OTHER. Regulations s 29: "the absence ... is deemed not to have interrupted continuity of employment if (a) ... or (b) ...".**
Readings: any other absence interrupts continuity; any other absence does not; the sources do not say.
Taken: they do not say, so `continuity of employment was not interrupted` is `JUST TRUE` when every absence is within (a) or (b), and is refused when one is not; never FALSE.
The service start, the weeks and the severance are then refused too.
The Code's own leave provisions speak of continuity of employment for the purposes of calculating benefits (ss 209.2(4), 210.3(5), 239(12), 239.1(9) and 247.91(1)); they are not encoded, and whether notice and severance are such benefits is for a lawyer.

**F-FOUR-WEEKS. Regulations s 31: "the four complete weeks prior to termination of employment".**
Readings: the four weeks immediately before the termination, which gives no answer if any is incomplete; the four most recent complete weeks.
Taken: the four most recent complete weeks (a week with a general holiday, a vacation or another absence is skipped); fewer than four on record is refused, whether the employee has not had four such weeks or the case does not record them, except that the severance outcome still says the number of days of wages, which needs no hours.
Under the first reading the same case is refused too.

**F-TWO-WEEKS. Regulations s 30(2): "any period of re-employment of less than two weeks duration".**
Two weeks are 14 days; less than two weeks is fewer than 14 days counted first day to last day, both included.

**F-30-2-LONG. Regulations s 30(2): a re-employment of two weeks or more, and what "shall not be included" does.**
Two points.
(1) The text says nothing of a re-employment of two weeks or more.
Readings: it ends the lay-off, so it is two lay-offs (each with its own term); it stays inside the one lay-off's term; no answer.
Taken: it ends the lay-off, so two lay-offs are two records, each with its own term (the independent test author asserts two records and passes).
The function cannot see that: a record that does list a re-employment of fourteen days or more counts the days straight through, because it subtracts only the periods under fourteen days, and `clc-tests-regulations.l4` asserts that behaviour beside a comment citing this fork.
(2) "shall not be included" in the term.
Readings: the days are subtracted (the term is the days laid off); the lay-off is taken to run through the re-employment, so the period counts as lay-off and nothing is subtracted.
Taken: subtracted.

**F-30-2-SCOPE. Regulations s 30(2) "for the purposes of paragraphs (1)(c), (d) and (f)".**
Readings: the re-employment is left out of the term for (c), (d) and (f) only, as written; for every paragraph that reads the term.
Taken: as written, so (b) and (e) read the term as it stands; the difference is shown in `clc-tests-regulations.l4`.

**F-TERM-MONTHS. "the term of the lay-off is three months or less" (and 12 months).**
Taken: the term is N months or less when the day the employee returned to work is no later than the day N months after the first day of the lay-off (`add months`); with the re-employment of less than two weeks left out, the return day is moved back by its days.
A return on 1 April after a lay-off starting on 1 January is a term of three months.
The Interpretation Act s 28(b) would exclude the first day and so allow one more day.

**F-30-1-D. Regulations s 30(1)(d).**
(i) "notifies the employee in writing at or before the time of the lay-off that he will be recalled to work on a fixed date or within a fixed period neither of which shall be more than six months from the date of the lay-off", (ii) "recalls the employee ... in accordance with subparagraph (i)".
Taken: the fixed date and the end of the fixed period are two leaves, each a MAYBE DATE; (d) needs a fixed date or a fixed period (neither being no notice); neither date more than six months after the first day of the lay-off; and the return on the fixed date (not before, not after) or on or before the end of the period.
Whether a return before a fixed date is "in accordance" is a reading: taken as not.
The fixed period has an end and no start in the record: a recall before the period would begin counts as "within" it (the source gives no start), so the leaf is `recall fixed within a period ending on`.
The leaves are named for the whole condition the paragraph states: `notified in writing at or before the time of the lay-off`, `continues during the term of the lay-off to receive payments from the employer in an amount agreed on`, `would be entitled to supplementary unemployment benefits but disqualified`, `mandatory pursuant to a minimum work guarantee in a collective agreement`, `recall rights under a collective agreement throughout the term of the lay-off`; a caller sets each only if the whole condition is true, and no date of the notice or of the payments is compared (a refuter's finding: the timing is in the name, not in a comparison).

**F-LAYOFF. A lay-off is judged when it has ended.**
The record carries the day the employee returned; for a lay-off still running, the day as at which it is judged goes there, and the answer is for a lay-off that ended that day.
The sources say nothing of a lay-off whose end is still unknown.
Section 230(3) says the employer is deemed to terminate "when the employer lays off that employee"; the date of termination is a field of the case, not computed from the lay-off, and the tests do not tie the two.

**F-230-1-01, F-235-1-1, and s 230(2.1).**
"whether or not the employee has a right to avail themselves of any procedure for redress" (ss 230(1.01), 235(1.1)) and "for greater certainty, any employee who is displaced ... is entitled" (s 230(2.1)).
Taken: nothing else in the Divisions turns on a right to redress or on displacement, so the answers do not read `right to a procedure for redress` or `displaced under a seniority provision`; each has a function whose result equals the main answer and a test that flips the field.

**F-RATE. The regular rate of wages.**
Sections 230(1)(b), 231(b) and 235(1) use "regular rate of wages" and the Code does not define it for these Divisions.
The Regulations make rules for it in ss 17, 18, 18.1 and 20, and none of ss 17, 18 and 18.1 names these Divisions.
Section 20(1) gives a method for a time-paid employee who is not paid by the hour and is outside the sections the brief pins.
Taken: the rate per hour is an input, a MAYBE NUMBER, NOTHING when the case has none, which is a fact not given and so stays NOTHING and is not a refusal; an employee paid by the hour has it; no other basis is worked out here.
What NOTHING takes away is only what needs dollars: routes (b) and (c) of s 230(1), paragraph 231(b) and the sum of s 235(1) (the rule of paragraph 230(1)(a) and paragraph 231(a) do not read the rate, and `the duty under paragraph 230(1)(a) in the case` and `the duty under paragraph 231(a) in the case` are answered without it); and the severance outcome says the number of days of wages (`severance pay is payable for this many days of wages`), which the text fixes without a rate.
The independent test author asserts NOTHING for the whole severance outcome when there are fewer than four complete weeks on record (their K06); here the outcome is the days, and that assertion fails and is kept failing (section 15, class c).
Section 264(1)(d) and (e) of the Code empower regulations for it; 2018, c. 27, s. 505(3) (not in force) widens one of those powers.

**F-DAY. s 166 "day means any period of twenty-four consecutive hours".**
Dates are counted in calendar days.
A "day's wages" in s 235(1) is the regular rate of wages for the regular hours of work in a day (Regulations ss 31(2) and 32(2)), not twenty-four hours.

**F-SEVERANCE-YEARS. "each completed year of employment that is within the term of the employee's continuous employment".**
Taken: the completed years from the first day of the period of continuous employment to the date of termination (F-COMPLETED); the twelve consecutive months of s 235(1) are twelve completed months.
The greater of two days a year and five days is computed from the whole years: the five days are the greater up to two years, two days a year from three.

**F-19-6. Regulations s 19(6).**
Multi-employer employment is deemed continuous for ss 230(1) and 235(1).
It is outside the sections the brief pins and is not encoded.

**F-519. 2018, c. 27, s. 519: "Subsection 189(1.1) of the Canada Labour Code applies only if the first day on which the second employer ... carries out the federal work ... is on or after the day on which section 457 of this Act comes into force".**
The deposited text does not give that day; the consolidation's metadata does (F-COMMENCEMENT-DATES): s 457 came into force on 2019-09-01.
Taken: (1.1) applies where the first day the second employer carries out the work is on or after 2019-09-01 (`the day section 457 of 2018, c. 27 came into force`); the tests put the first day well before it (1 July 2010), the day before (31 August 2019), the day itself and a later day (1 July 2021).
Two readings of "the day on which section 457 ... comes into force": (A) taken: 2019-09-01, the day the provisions s 457 amended came into force; (B) literal: the AMENDMENTS NOT IN FORCE block prints s 457(2) (a new s 189(1.5)) as not in force, so section 457 as a whole has not come into force and (1.1) would apply to no retendering at all, which would make a subsection that the body of the Code already carries a dead letter; the encoding takes (A).

**F-522. 2018, c. 27, s. 522: a notice under paragraph 230(1)(a) given before s 485 came into force is governed by "Division X ... as it read immediately before that coming into force".**
Taken: s 485 came into force on 2024-02-01 (F-COMMENCEMENT-DATES); the day looked at is the day the employer first acted under s 230(1) (the earlier of the day notice was given, where a notice route was taken, and the date of termination); before 2024-02-01 an earlier text governs, which the weeks say (`an earlier text of Division X governs the case`) and every function that needs a rule or a figure of the Division refuses, s 230(2) among them (asked of the day the position becomes redundant); on or after it the consolidated text governs.
Section 522 names a notice "under paragraph 230(1)(a)"; the encoding asks the question of every route (a wages-in-lieu termination, a combination, and s 230(2)), because the Division it speaks of is one Division: that is a reading.
The earlier text of Division X is not in the deposit and is not encoded.
The tests put the pair 31 January and 1 February 2024 to the weeks, the duties and both seat layers.

**F-COMMENCEMENT-DATES. The commencement days of ss 457 and 485 of 2018, c. 27, and of subsection 230(1.01).**
The deposited text carries no commencement day: its Related Provisions say "the day on which section 457 of this Act comes into force" and "the day on which section 485 of this Act comes into force".
The Justice Canada XML that the deposit was converted from (commit 37bd482b) gives each amended provision a `lims:inforce-start-date`.
The follow-up that asked for this change gave this encoding those values, which it did not read for itself (it has no web access): s 230(1), (1.1), (2), (2.1) and (2.2) 2024-02-01 (enacted 2018-12-13; the historical note names 2018, c. 27, s. 485); s 229.1 2024-02-01 (s 483); s 189(1) to (1.6) 2019-09-01 (s 457); s 230(1.01) 2024-06-20 (2024, c. 17, s. 249); s 230(3) 2003-01-01 and s 189(2) 2005-04-01.
Readings: infer the days; ask the caller; take the metadata.
Taken: the metadata: s 485 came into force on 2024-02-01 and s 457 on 2019-09-01 (`the day section 485 of 2018, c. 27 came into force`, `the day section 457 of 2018, c. 27 came into force`).
They are values of the consolidation's metadata and not statute text, and no sentence of the deposit says them; if they are wrong these two constants are the places to change.
The first draft took both days to be 1 January 2018 as test days, and the second round inferred, from the layout of the consolidation, that any day on or after 29 October 2026 (the date it is current to) is after both (F-522-CURRENT, retired with the `Commencement` record and the 29 October 2026 constant): both are replaced by the dates above, and no case input or seat input carries a commencement day.
What turns on them: s 522 (the day the employer first acted against 2024-02-01: F-522) and s 519 (the first day the second employer carries out the work against 2019-09-01: F-519).
Subsection 230(1.01) came into force on 2024-06-20 and has no vintage here: no rule reads `right to a procedure for redress` (checked: only comments name the field), so the weeks, the duties and the amounts are the same for a termination before that day as after it, with or without the subsection; a reviewer who thinks the right to redress could have mattered before 2024-06-20 would add a vintage.
The not-in-force s 457(2) and s 484 stay as they are (the second vintage).

**F-189-GATE. s 189 as section 237 applies it, before 1 September 2019.**
Section 237 brings s 189 into Division XI, and s 189(1) to (1.6) are in force from 2019-09-01 (F-COMMENCEMENT-DATES); Division XI has no commencement day of its own.
Readings: apply s 189 as worded whatever the day of termination (the behaviour of 0.6.0, where a sale in 2015 carried the first employment over for a termination in 2018, on s 189(1.4) and (1.6) as worded from 2019); or gate it as Division X is gated by s 522.
Taken: gate it: where there is a transfer and the date of termination is before 2019-09-01 the first day of the period of continuous employment for Division XI, and so the severance outcome, is refused, because the earlier s 189 is not deposited.
The earlier s 189(1) may well have given a similar carry-over, so the refusal says that the source is missing and not that no carry-over arose; the sources give no reason not to gate.
With no transfer nothing is carried over and the day does not matter; Division X needs no gate of its own, because its terminations before 2024-02-01 are refused by s 522.
Tested: a lease on 1 March 2015 with a termination on 1 June 2018 and on 31 August 2019 (refused), on 1 September 2019 (nine completed years, 18 days, $3,600), on 1 June 2020 (ten years, $4,000; $2,000 where the first employer paid severance pay), and a termination on 1 June 2018 with no transfer ($3,200).

**F-521. 2018, c. 27, s. 521 (in the AMENDMENTS NOT IN FORCE block): a group notice under s 212(1) given before s 479 came into force keeps Divisions IX and X "as they read on the day on which that notice was given".**
The `Vintage` input is the caller's to choose: for an employee affected by such a notice the text of Division X is the text on the day the notice was given, and which s 229.1 that was depends on whether s 484 had commenced by then, which the deposit does not say (so the encoding does not say which vintage).
Not encoded: it turns on Division IX and on a day the deposit does not give.

**F-HELPERS. `is an employer` and `is wages`.**
Both are encoded from s 166 and no rule reads either: the acts that pay take a bare number, so a tip counted in a payment is not excluded by anything, and an employer that employs no employee gets the same duties (whether Part III applies at all is outside the brief).
They are helpers a caller or a later layer can use.

**F-LAYOFF-UNKNOWN. A fact of a lay-off that the case does not state, or the person is not sure of (Regulations s 30(1)(a) to (f)).**
Code s 230(3): "Except where otherwise prescribed by regulation, an employer shall, for the purposes of this Division, be deemed to have terminated the employment of an employee when the employer lays off that employee."
Regulations s 30(1): "a lay-off of an employee shall not be deemed to be a termination of the employee's employment by his employer where (a) the lay-off is a result of a strike or lockout; ..." and so to (f).
The facts those paragraphs name (a strike, a lockout, a minimum work guarantee, notice of recall in writing, payments, benefits, recall rights) are BOOLEAN leaves of `Lay-off`, so a fact the case does not state counts as a fact that is false, and s 230(3)'s deeming applies.
Readings: (i) keep the BOOLEANs, so that an unknown fact is read as absent and, with no paragraph shown to save it, the lay-off is deemed a termination; (ii) make the eleven BOOLEAN leaves `MAYBE BOOLEAN`, so that an unknown fact gives NOTHING for "deemed to have terminated", and every duty that turns on it gives NOTHING.
**The encoder's choice is (i).**
Why: (1) s 230(3) makes the deeming the rule, and the Regulations an exception introduced by "where": whoever relies on an exception has to show its fact, and the encoding reads a fact that is not shown as absent; this is the encoder's choice, and rests on no ruling: the corpus ruling of 2026-11-05 on "where" conditions (ENCODING-GUIDE section 5, "Periods, 'where' and scope limits", (b)) answers FALSE for a "where" condition that fails, and says nothing about one whose fact is unknown, which falls under the guide's bullet of 2026-11-05 (questions with no convention are decided case by case, one fork line each, for the reviewer to overrule), and this fork is that line; (2) in this encoding `MAYBE` marks a gap in the sources or a figure the case may lack (F-RATE, F-522), and every fact a case states is a BOOLEAN read as stated (a dismissal for just cause, a strike): reading (ii) would make the lay-off the one record whose facts the encoding doubts; (3) cost, which is a reason of effort and not of law: (ii) changes the eleven leaves, seven functions of `clc-regulations.l4` (the six paragraphs and the combined `a lay-off is not deemed a termination under Regulations s 30(1)`; the three recall helpers read only dates and would not change), three call sites in the rules (s 29(a), s 230(3), s 235(2)(a)), 65 lines of `clc-tests-regulations.l4` that name one of those functions, and the helper `it deemed a termination` of the independent test author's file, which this encoding does not edit and which takes that function as a BOOLEAN.
What (i) costs a person: someone who is not sure whether the lay-off was the result of a strike gets "deemed to have terminated" as the answer.
In the seats a fact cannot be left out (a missing input is an error, as `l4 batch` shows), so the reading is what a person does when unsure: each of the ten yes-or-no facts says in its own description, which the form shows, "Answer no if you are not sure; the answer then assumes it did not happen", and the comment above the question says the same.
The default runs in opposite directions for the two seats: an employee who answers no to a fact the employer holds (payments, benefits) is told the lay-off is a termination, which overstates the employee's entitlement; an employer who answers no is told the same, which overstates the employer's duty.
Not taken: offer yes, no and "not sure" for each fact, run the rule twice (unsure as false, unsure as true) and answer NOTHING when the two disagree, with no change to a rule module, because the deemed-termination function only ever falls when a fact is true; it costs a three-way choice for each of the ten facts and two runs a question.
Pinned by the two assertions of `clc-tests-regulations.l4` under "a fact that is not stated", and, in each seat's cases, by the last assertion of the lay-off group: a lay-off of 13 months with every fact answered no is a termination.
If a reviewer prefers (ii), the three call sites and the eleven leaves are the places to change.

**F-SEAT-VINTAGE. The seat layers ask about the Code as consolidated only.**
Readings: ask the vintage; fix it.
Taken: fixed, because the amendments of 2018, c. 27 that the second vintage stands for (a new s 229.1, a new s 189(1.5)) are not in force, and a person asks about the law as it is.
The two vintages stay in the rule modules and the tests.

**F-SEAT-COMMENCEMENT. The commencement days in the seat layers.**
Readings: ask the person for the days; fix them in the rule modules (F-COMMENCEMENT-DATES).
Taken: fixed: the person cannot state them, and they are no longer a case input.
So a question that depends on which text of Division X governs is refused where the day the employer first acted is before 1 February 2024, the earlier text governing: that is the date of termination, or the day written notice was given where that is earlier, so a notice given before 1 February 2024 for a termination on or after it is refused too, which is why the questions about coverage, weeks and wages ask for the route.
A day on or after 1 February 2024 is not refused for the governing text.
The severance questions (Division XI) do not read the commencement days.

**F-SEAT-NOTHING (retired). NOTHING in a seat answer no longer stands for several reasons.**
A seat answer is NOTHING only for a fact the person did not give, and every question takes all its facts, so a seat question answers or refuses.
Every other case with no value is a refusal carrying its reason: under three months of service (F-UNDER-3-MONTHS), the earlier text (F-522), severance under twelve months (F-SEAT-UNDER-12), and a figure for a case that the provision takes out (F-NO-FIGURE).
The first question of each layer ("Does Division X cover my termination?") returns TRUE or FALSE, or refuses where the earlier text governs.
Readings for the type of an answer: return the rule modules' own outcome types (`Notice outcome`, `Severance outcome`), which say why; or return a number, a date or a Boolean.
Taken: the second.
An enum answer with a field printed differently on two `main` builds when this was measured (`{"some":[740355]}` on build 98 and `{"some":{"n":740355}}` on build 116, in the third round); a number, a date or a Boolean printed the same.
Measured with `l4 batch` on `main` builds 109 and 117: a refused row has `"status":"refused"`, its result is `{"refused":{"reason":"..."}}`, its `diagnostics` are `The model refuses to answer:` and the reason, the batch goes on to the next row, and it exits 0.
`unstable` prints the same and adds an empty `presumed` list to each row.

**F-NO-FIGURE. A figure asked of a case that the provision takes out.**
`the wages in lieu of notice for the applicable weeks`, the last day for the notice of redundancy, the latest day for the statement, and at the seats the weeks and the severance pay in dollars, return a number or a date, and have none for a dismissal for just cause, a lay-off that is not a termination, or a case where s 230(2) does not apply.
The answer to those cases is definite, and the result type cannot carry it.
Readings: NOTHING, which would be read as a missing fact; 0, which the brief forbids as a default and which a day does not have; a refusal that says what takes the case out.
Taken: the refusal (decided by Claude 2026-12-17, pending Meng's review).
The duty functions answer the same cases with FULFILLED, and the outcome types with their constructors.

**F-SEAT-UNDER-12. Severance pay for an employee with under twelve months of continuous employment.**
Section 235(1) pays "an employee who has completed twelve consecutive months of continuous employment" and is silent about one who has not.
Readings: FALSE (no severance pay); no answer (the section does not say).
Taken: no answer, for "Am I owed severance pay?" and "How much severance pay am I owed?", under ruling (c) of 2026-11-05 (a scope limit with no "only": outside the scope the answer is NOTHING).
That no answer is now a refusal that says why, since NOTHING is kept for a fact not given (decided by Claude 2026-12-17; kept for this encoding on 2026-12-18, as section 4 records).
The module's own answer is the constructor `less than twelve consecutive months of continuous employment`, which the seat maps.
FALSE is what a person would expect; a reviewer who agrees changes one line in each layer.
The duty function reads the same case the other way about: `the duty under subsection 235(1)` is FULFILLED for under twelve months, so the encoding holds that no duty arises while the seat question refuses to say whether pay is owed.

**F-SEAT-RECALL. A recall fixed in writing: a date or a period.**
Regulations s 30(1)(d)(i) lets the notice fix a date, or a period, and the rule has a leaf for each.
The seat question offers one choice (a fixed date, a fixed period, or neither) and one date, so an employer that fixed both gives the date and is asked nothing more.
The other reading is two yes-or-no questions with two dates: it adds two inputs to a question that already has 17.

**F-SEAT-REEMPLOYMENT. Re-employment during a lay-off.**
Regulations s 30(2) leaves out any period of re-employment of less than two weeks.
The question has room for one such period (yes or no, a first day, a last day), because a plain input cannot be a list; a lay-off with two short re-employments cannot be put to the question as it stands.

**F-SEAT-FIRSTDAY. The first day of continuous employment is a plain input.**
Section 234 applies s 189 (a transfer of the business carries the first employment over); Regulations s 29 lets some absences not interrupt continuity.
The `Transfer of work` record has seventeen fields and a person cannot state them as plain inputs.
Taken: the person gives the first day of continuous employment as they count it, and the layers build an employment with no transfer and no absence.
The rule modules still do the s 189 working when a caller supplies the records.

**F-SEAT-HOURS. The regular hours of work, as four numbers.**
Regulations s 31(1) takes the hours of the four most recent complete weeks, and a week is complete when it has no general holiday, no annual vacation and no other absence (s 31(3)).
The question asks for the hours of "the most recent complete week", "the complete week before that", and so on, so every week given is complete by the wording of the question, and the rule's filter never removes one.
The other reading is to ask each week's three flags: twelve more inputs.
Whether the hours are averaged (Regulations s 32) is a yes or no.

## 7. Exceptions

Every place a provision makes an exception to another ("does not apply", "except", "unless ... in which case", "subject to", "deemed", "for greater certainty", "whether or not"), and how it is written.

| provision | the exception | how it is written |
| --- | --- | --- |
| s 229.1 (both vintages) | the Division "does not apply" to a dismissal for just cause (and, amended, to a redundant employee to whom s 212.1(1) applies) | `this Division applies to the employee`, a MAYBE BOOLEAN chosen by the vintage; every Division X function asks it first |
| s 230(1.01); s 235(1.1) | "whether or not" the employee has a right to redress | the answers do not read the field; a function equal to the main answer; tests flip the field |
| s 230(2.1) | "For greater certainty" a displaced employee is entitled | a function equal to the main answer; a test flips `displaced under a seniority provision` |
| s 230(2.2)(c) | not later than two weeks before, "unless the period of notice is shorter, in which case, the day on which notice is given" | `the latest day for the statement of benefits`: an `IF` on the notice's length against two weeks |
| s 230(3); s 235(2)(a) | "Except where otherwise prescribed by regulation" / "provided by regulation": a lay-off is deemed a termination | `the employer is deemed to have terminated the employment` asks Regulations s 30(1) |
| s 231(a) | "except with the written consent of the employee" | a guard `PROVIDED NOT consent` on the `SHANT` |
| s 232 | "except with the written consent", "except by way of dismissal for just cause", "unless the employer again complies with subsection 230(1)" | three leaves in the guard of the `SHANT` |
| s 235(1) | "except where the termination is by way of dismissal for just cause" | the first arm of `the severance outcome` |
| s 189(1) | "Despite the lease or transfer" the employment is deemed continuous | `the employment before and after the transfer is deemed continuous with one employer` |
| s 189(1.2) | "Non-application" if more than 13 weeks after the earlier day | a conjunct `NOT section 189(1.2) disapplies ...` |
| s 189(2) | "For the purposes of subsection (1)" a federal work includes two portions | read into (1) and not into (1.1) (F-1-1-FEDERAL) |
| 2018, c. 27, ss 519 and 522 | "applies only if" the first day is on or after s 457's day; a notice before s 485's day keeps the earlier text | `section 189(1.1) is in force for the first day ...`, `the text of Division X as consolidated governs the case`, with the case's `commencement` (F-519, F-522) |
| s 189(1.3) | "For greater certainty" the pre-federal time counts | F-1-3 |
| s 189(1.5), (1.6) | "this section does not apply ... if the first employer complied / paid" | `section 189 carries the first employment over for section 230` / `... 235`, which negate the first employer's compliance or payment; vintage-chosen for (1.5) |
| Regulations s 29 | an absence "is deemed not to have interrupted" continuity | F-29-OTHER |
| Regulations s 30(1), (2) | "subject to subsection (2)": the term leaves out re-employment of less than two weeks | F-30-2-SCOPE |
| Regulations s 31(3) | a "complete week" is one with no holiday, no vacation, no other absence | `is a complete week`, three leaves |

## 8. The answer table

The applicable number of weeks under s 230(1.1), by completed continuous employment at the date of termination (`the weeks set out in subsection 230(1.1) for completed months`; each row is asserted in `clc-tests-division-x.l4`):

| completed continuous employment | weeks | provision |
| --- | --- | --- |
| less than three months | refused (the table sets none) | s 230(1.1), F-UNDER-3-MONTHS |
| three months, less than three years | 2 | s 230(1.1)(a) |
| three years, less than four | 3 | s 230(1.1)(b) |
| four years, less than five | 4 | s 230(1.1)(c) |
| five years, less than six | 5 | s 230(1.1)(d) |
| six years, less than seven | 6 | s 230(1.1)(e) |
| seven years, less than eight | 7 | s 230(1.1)(f) |
| eight years or more | 8 | s 230(1.1)(g) |

The severance pay under s 235(1), by completed years of continuous employment, in days of wages and in dollars where a day's wages is $200 (a rate of $25 an hour for eight regular hours; each dollar row is asserted in `clc-tests-division-xi.l4`):

| completed continuous employment | two days a year, (a) | five days, (b) | pay | dollars at $200 a day |
| --- | --- | --- | --- | --- |
| less than twelve months | | | none: "less than twelve consecutive months of continuous employment" | 0 is not given; the outcome says why |
| 1 year | 2 days | 5 days | 5 days | 1,000 |
| 2 years | 4 days | 5 days | 5 days | 1,000 |
| 3 years | 6 days | 5 days | 6 days | 1,200 |
| 4 years | 8 days | 5 days | 8 days | 1,600 |
| 5 years | 10 days | 5 days | 10 days | 2,000 |
| 8 years | 16 days | 5 days | 16 days | 3,200 |
| 9 years | 18 days | 5 days | 18 days | 3,600 |
| 10 years | 20 days | 5 days | 20 days | 4,000 |

The rows for 6 and 7 years are 12 and 14 days (2,400 and 2,800 dollars).
Not payable at all: a dismissal for just cause (s 235(1)); a lay-off that is not a termination (Regulations s 30(1)); and, in dollars, a case with no regular rate of wages (NOTHING) or with fewer than four complete weeks (a refusal), neither of which is 0.

## 9. The tests

Written from the text of the Code and the Regulations, before the code was run.
In the first draft no expected value was changed to match what the code computed; one dollar figure in `clc-tests-division-xi.l4` was corrected by the author before its first run, from an arithmetic slip in a comment (1,800 for five completed years, which the text makes 2,000: ten days at $200).
In the fix round three expectations of my own tests were changed, each because a refuter's finding was checked against the source and held, and each is listed in section 15 (the statement duty with no route, and two severance outcomes with no rate of wages); the independent test author's file was not edited.
Both sides of every threshold: each tier of s 230(1.1) one day either side with real dates (hired 1 January 2026, so that every termination is on or after 1 February 2024); the pair 31 January and 1 February 2024 for the text that governs; the pair 31 August and 1 September 2019 for s 519; each period of Regulations s 30 at its edge (three months, six months, twelve months, 13 and 14 days of re-employment); the 91st and 92nd day of s 189(1.2); the statement's latest day for each route and at 13, 14 and 15 days of notice; the first day s 232 protects.
Each limb alone: each paragraph of s 229.1 (both vintages), s 30(1)(a) to (f) (the six leaves of (e) one by one), s 29(a) and (b), s 189(1)(a) and (b), (1.1), (1.5) and (1.6) in both vintages; each route of s 230(1) and of s 230(2.2).
`clc-tests-red.l4` holds eight expectations that are not met by design: six fail, and two are refused.
An assertion that expects no answer for a silence or a gap is written `#ASSERT REFUSED ... BECAUSE "..."`, with the reason written by hand from what the text leaves open; NOTHING is expected only where a fact is missing.
The traces that record a part payment with the one-payment act where a day matters are labelled RECORDING CONVENTION in `clc-tests-traces.l4`: they assert the convention of F-INSTALMENTS, with the money paid in time, and not what the Code requires.
The seat layers' cases (0.4.0) are written the same way, by hand from the text, with the arithmetic in the comment beside each answer: the terminations are on or after 1 February 2024 so that the consolidated text governs, and the cases that are not say so and are refused; every limb of Regulations s 30(1) and the two sides of s 30(2) are put to the lay-off question; each tier of s 230(1.1) the table gives is asked, and the three-month gap; the four routes of s 230(2.2); and the mirror cases put the same facts to both seats.
The day the employer first acted is put to each question that reads it: written notice given before 1 February 2024 for a termination after it (refused), the pair of days 31 January and 1 February 2024, a wages-in-lieu route and a combination; and a pair of cases a day either side of each anniversary (three months, twelve months, three years) pins F-COMPLETED reading (A) at the seat.
`tests-independent.l4` has five failing and eleven refused assertions and 22 unmet trace expectations, all recorded as forks and kept (15.2, 15.17).
The traces' expected results are the `-- expect:` lines, checked by `traces.py`.
**What `check.sh` and `traces.py` do not see:** a `#TRACE` prints no assertion line, so `check.sh` counts nothing for the traces; on the one difference that matters between the compilers here (after the notice route of s 230(1) is lost, `main` prints that route's breach and then the routes still open, `unstable` prints only the routes still open) the expectation is written to hold for both.

## 10. What `check.sh` prints

Both runs were made in this folder, with `L4` set to the `unstable` binary named above, `L4_TARGET` unset (target `main`), and `JL4_LIBRARY_PATH` and `L4_MAIN` unset.
The first run is with `L4_MAIN_BUILD=109`, the first build of the target, and the second with `L4_MAIN_BUILD=117`, the newest `main` build at the time.
The 11 failed assertions in each run are the six of `clc-tests-red.l4` and the five of `tests-independent.l4`; the 13 refused are the two of `clc-tests-red.l4` and the eleven of `tests-independent.l4`; `expected_failed` and `expected_refused` list those counts.

**`main` build 109:**

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.109 (main, 4c887e0, 2026-11-04)
module                                    errors satisfied  failed  refused  exp.fail   exp.ref | errors satisfied  failed  refused  main
clc-cases-seat-employee.l4                     0        92       0        0         0         0 |      0        92       0        0  same
clc-cases-seat-employer.l4                     0       198       0        0         0         0 |      0       198       0        0  same
clc-code-ss-166-189.l4                         0         0       0        0         0         0 |      0         0       0        0  same
clc-dates.l4                                   0         0       0        0         0         0 |      0         0       0        0  same
clc-division-x.l4                              0         0       0        0         0         0 |      0         0       0        0  same
clc-division-xi.l4                             0         0       0        0         0         0 |      0         0       0        0  same
clc-nouns.l4                                   0         0       0        0         0         0 |      0         0       0        0  same
clc-regulations.l4                             0         0       0        0         0         0 |      0         0       0        0  same
clc-seat-employee.l4                           0         0       0        0         0         0 |      0         0       0        0  same
clc-seat-employer.l4                           0         0       0        0         0         0 |      0         0       0        0  same
clc-test-cases.l4                              0         0       0        0         0         0 |      0         0       0        0  same
clc-tests-division-x.l4                        0       160       0        0         0         0 |      0       160       0        0  same
clc-tests-division-xi.l4                       0        49       0        0         0         0 |      0        49       0        0  same
clc-tests-red.l4                               6         0       6        2         6         2 |      6         0       6        2  same
clc-tests-regulations.l4                       0       100       0        0         0         0 |      0       100       0        0  same
clc-tests-s166-s189.l4                         0        90       0        0         0         0 |      0        90       0        0  same
clc-tests-traces.l4                            0         0       0        0         0         0 |      0         0       0        0  same
tests-independent.l4                           5       194       5       11         5        11 |      5       194       5       11  same
TOTAL (18 modules)                            11       883      11       13                     |     11       883      11       13
(a failed assertion is also an error; any other error, or a failed or refused count that differs from the expected one, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261217-8ef5061 (unstable, 8ef5061, 2026-12-17), clean=true; main-check 1.6.109 (main, 4c887e0, 2026-11-04), clean=true
```

**Newest `main` build:**

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.117 (main, d5d1d05, 2026-12-17)
module                                    errors satisfied  failed  refused  exp.fail   exp.ref | errors satisfied  failed  refused  main
clc-cases-seat-employee.l4                     0        92       0        0         0         0 |      0        92       0        0  same
clc-cases-seat-employer.l4                     0       198       0        0         0         0 |      0       198       0        0  same
clc-code-ss-166-189.l4                         0         0       0        0         0         0 |      0         0       0        0  same
clc-dates.l4                                   0         0       0        0         0         0 |      0         0       0        0  same
clc-division-x.l4                              0         0       0        0         0         0 |      0         0       0        0  same
clc-division-xi.l4                             0         0       0        0         0         0 |      0         0       0        0  same
clc-nouns.l4                                   0         0       0        0         0         0 |      0         0       0        0  same
clc-regulations.l4                             0         0       0        0         0         0 |      0         0       0        0  same
clc-seat-employee.l4                           0         0       0        0         0         0 |      0         0       0        0  same
clc-seat-employer.l4                           0         0       0        0         0         0 |      0         0       0        0  same
clc-test-cases.l4                              0         0       0        0         0         0 |      0         0       0        0  same
clc-tests-division-x.l4                        0       160       0        0         0         0 |      0       160       0        0  same
clc-tests-division-xi.l4                       0        49       0        0         0         0 |      0        49       0        0  same
clc-tests-red.l4                               6         0       6        2         6         2 |      6         0       6        2  same
clc-tests-regulations.l4                       0       100       0        0         0         0 |      0       100       0        0  same
clc-tests-s166-s189.l4                         0        90       0        0         0         0 |      0        90       0        0  same
clc-tests-traces.l4                            0         0       0        0         0         0 |      0         0       0        0  same
tests-independent.l4                           5       194       5       11         5        11 |      5       194       5       11  same
TOTAL (18 modules)                            11       883      11       13                     |     11       883      11       13
(a failed assertion is also an error; any other error, or a failed or refused count that differs from the expected one, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261217-8ef5061 (unstable, 8ef5061, 2026-12-17), clean=true; main-check 1.7.117 (main, d5d1d05, 2026-12-17), clean=true
```

The rows `check.sh` recorded in `encoding.json` (`checked_with`):

- `writer`: `unstable-20261217-8ef5061 (unstable, 8ef5061, 2026-12-17)`, commit `8ef5061`, target `main`, checked 2026-12-17, clean true, modules_sha256 `77179a41df06c6eb702e41692bf9174e1878077a0ea5dc346d076a15d3fd9a57`
- `main-check`: `1.6.109 (main, 4c887e0, 2026-11-04)`, commit `4c887e0`, target `main`, checked 2026-12-17, clean true, modules_sha256 `77179a41df06c6eb702e41692bf9174e1878077a0ea5dc346d076a15d3fd9a57`
- `main-check`: `1.7.117 (main, d5d1d05, 2026-12-17)`, commit `d5d1d05`, target `main`, checked 2026-12-17, clean true, modules_sha256 `77179a41df06c6eb702e41692bf9174e1878077a0ea5dc346d076a15d3fd9a57`

**`srcrefs.py check --strict --refs`** over the Code's quotations (the Regulations' quotations are `src:C.R.C.-c.-986:N`, read from the file beside it):

```
srcrefs check: 263 src: lines, 131 runs, 129 locators, 0 problems
```

**`traces.py clc-tests-traces.l4`** and **`traces.py tests-independent.l4 22`** (22 expectations expected unmet: section 15), with each of the three builds:

```
# unstable-20261217-8ef5061 (unstable, 8ef5061, 2026-12-17)
traces: 98 #TRACE directives, 142 expectations, 0 not met (l4)
traces: 104 #TRACE directives, 135 expectations, 22 not met, 22 expected unmet (l4)
# 1.6.109 (main, 4c887e0, 2026-11-04)
traces: 98 #TRACE directives, 142 expectations, 0 not met (l4)
traces: 104 #TRACE directives, 135 expectations, 22 not met, 22 expected unmet (l4)
# 1.7.117 (main, d5d1d05, 2026-12-17)
traces: 98 #TRACE directives, 142 expectations, 0 not met (l4)
traces: 104 #TRACE directives, 135 expectations, 22 not met, 22 expected unmet (l4)
```

## 11. What could not be done on `main`, and what is written instead

- **A dated `#TRACE`** (`AT (YMD ...)`, events stamped with dates) is `unstable` only: `main` builds 98 and 116 refused a `DATE` timestamp when this was written ("expected to be of type NUMBER").
  Written instead: `AT (Day (Date d m y))`, and every `WITHIN` a number of days from the arming day.
- **`AFTER`, `BEFORE`, `WITHIN ... OF`** are not on `main`.
  Section 232 starts on a day (the 15th after the date specified): the rule is a `SHANT` with no `WITHIN` and its trace is started on that day.
- **`REFUSE` and `#ASSERT REFUSED ... BECAUSE`** are used, from `main` build 109 (section 4).
- **`YMD` and `@lang`**: not used; `Date d m y`, no language line.
- **A section `GIVEN`**: every function has its own `GIVEN`.
- **`BUT WITH`** was not on `main` when this was written (builds 98 and 116 both stopped at `WITH`): the test cases are made by builders in `clc-test-cases.l4`.
- **A `MUST` that names an input**: not used; the actions bind wildcards and a `PROVIDED` guard compares them, as `dialects.md` says.
- **`LEST BREACH` alone**: every breach is `LEST BREACH BY ... BECAUSE "..."`.
- **A field of the `Party` type inside an act**: `unstable` read the recipient of a notice as the one performing it ("An actor may only perform its own actions") and `main` did not; the recipient is a `Recipient`, not a `Party`.
- **Prelude names**: `max`, `min`, `sum`, `map`, `filter`, `take`, `count`, `all`, `fromMaybe`, `isJust` and `isNothing` are on every build run; `add months` and `Day` are in `daydate`.
- **The instalment acts carry their own day** (`pay an instalment of ...`): `main` has no way to read the time of an event in a guard or to anchor a `WITHIN` to the deadline, so the rule counts the days left from the day the act says (F-INSTALMENTS).
- **A trace after a lost `ROR` side** prints differently on the two compilers (section 9); the `-- expect:` lines hold for both.

## 12. Open questions for a domain expert

1. Is a week seven days for s 230 (F-WEEK), and does notice "at least" N weeks before a date count that day (F-AT-LEAST)?
2. Is wages in lieu due at termination, or by a later day (F-230-1-TIME)?
   The encoding says nothing is due by a day.
3. Does an absence neither (a) nor (b) of Regulations s 29 interrupt continuity (F-29-OTHER)?
4. What is the regular rate of wages for an employee not paid by the hour, for Divisions X and XI: Regulations s 20, outside the scope the brief pins (F-RATE)?
5. Is a lay-off's deemed termination dated by its first day (F-LAYOFF)?
6. Does Regulations s 19(6) (multi-employer employment) belong in this encoding (F-19-6)?
7. Are the `lims:inforce-start-date` values of the consolidation (2019-09-01 for s 457, 2024-02-01 for s 485) the commencement days (F-519, F-522, F-COMMENCEMENT-DATES)?
8. Are payments cumulative, and is a fraction of a week counted (F-INSTALMENTS, F-FRACTIONS)?
9. Does employment on the date of termination count, so that a period is completed the day before its anniversary (F-COMPLETED, reading Q)?
10. Is the statement of s 230(2.2) owed with no day when the route is not known (F-230-2-2-ROUTE)?
11. Should a lay-off fact that is not stated give NOTHING, and not "deemed to have terminated" (F-LAYOFF-UNKNOWN)?
12. Should severance pay for an employee under twelve months of service be FALSE and not a refusal (F-SEAT-UNDER-12)?
13. Should the seat layers let a person state a transfer of the business, which they cannot, as the layers stand (F-SEAT-FIRSTDAY)?
14. Should a figure asked of a case that the provision takes out be a refusal, as here, or 0 (F-NO-FIGURE)?

## 13. Copied modules

None.
The Interpretation Act encoding's `ca-interpretation-time.l4` was read and not copied: it refuses to count weeks (F-IA-TIME).
No other encoding's module is copied.

## 14. What the brief got wrong or left unclear

- The brief says a new s 189(1.5) is in the not-in-force block (2018, c. 27, s. 457(2)); it is, and the Code as consolidated already has an s 189(1.5) (and a (1.6)) in the text: both vintages of (1.5) are encoded, and (1.6) is in both.
- The brief pins the Regulations to ss 29 to 32; ss 19(6) and 20 touch Divisions X and XI (section 0).
- The brief asks for "dates, not day numbers" and for `MUST ... WITHIN ...` rules: on `main` a trace takes `Day` of a date, and a `WITHIN` is a number of days from the arming day (section 11).
- The brief listed no seat-layer module, and ENCODING-GUIDE sections 2, 3 and 9 ask for them, with `SOURCE-LICENSE.md` and the items of section 16; the brief left the guide's house rules out.
  They were added in version 0.4.0 (section 2, section 15.7).
- "regular rate of wages" has no definition for Divisions X and XI in the pinned sources, so a duty to pay "at their regular rate of wages" cannot be priced for an employee not paid by the hour (F-RATE).

## 15. The fix round: two refuters and the independent test pass

Two refuters (one reading for the law and the dates, one for refusals, defaults and scope) and an independent test author reported on version 0.1.0.
Each finding was checked against the text of the Code or the Regulations before anything was changed.
Where it held, the encoding was fixed and a test that would have caught it was added; where it was a reading, it is a fork; nothing was dropped.

### 15.1 Refuter findings

Dates and law:

1. s 231(b), weekly payments shown as a breach: held (3474 says nothing of one payment). Fixed: instalments, `pay an instalment of regular wages ...` with the day it is paid (F-INSTALMENTS); traces: five weekly payments are FULFILLED, four are a breach, a late fifth is a breach.
2. s 230(2) switched off by "no termination": held (3461 has three conditions and no termination). Fixed (F-230-2-NOTERM); a trace of a lay-off case that is not a termination breaches the duty; assertions on the weeks as at the redundancy day (5 weeks on 8 December 2026, 4 on 31 December 2025).
3. ss 231 and 232 armed where s 229.1 takes the employee out: held (3443, 4873 to 4875). Fixed: both ask s 229.1 and s 522 first; traces in the amended vintage (a redundant employee) and for a dismissal for just cause; the independent file's V09 now passes.
4. s 230(2.2)(b) required "as soon as possible": held (3467 lacks it, 3466 and 3468 have it). Fixed (F-ASAP); a trace on route (b) with the statement not as soon as possible, given on the date of termination, is FULFILLED, and one on route (a) is a breach.
5. Payments in instalments, or before the notice, not counted (230(1)(b), (c), 235(1)): held. Fixed (F-INSTALMENTS); traces: two payments of $2,500; $2,143 then the notice; $1,000 and $1,143 then the notice; severance in two instalments, with and without a day set, and one late.
6. s 230(2.2) NOTHING when the weeks are NOTHING: held (3465 owes the statement to "any employee whose employment is terminated"). Fixed (F-230-2-2-ROUTE); a trace for an employee of two months and one with no route.
7. s 231 correct only from the notice day, and nothing said so: held. Fixed by saying it (F-231-START, the function's comment, section 4); the refuter's alternative of a start-day parameter was not taken.
8. s 189(2) applied to s 189(1.1): held (2751: "For the purposes of subsection (1)"). Fixed (F-1-1-FEDERAL); assertions on a retendering of a deleted portion.
9. 2018, c. 27, s. 521 missing: held (4888). Added: a coverage row and F-521; not encoded.
10. Route (c) counts fractions of a week: a reading, no code change; registered as F-FRACTIONS with the words for both.
11. s 30(1)(d)(i) "at or before the time of the lay-off" has no fact of its own: held. Fixed by naming the leaf for the whole condition (`notified in writing at or before the time of the lay-off`); no date is compared (F-30-1-D).

Refusals, defaults and scope:

- F1: the same as 4. F3: the same as 6. F5: the same as 8. F6: the same as 2. F7: the same as 3.
- F2, ss 519 and 522 disclosed but not guarded: held. Fixed (F-519, F-522): `Case`'s `commencement` carries the two days; before 2018 (1.1) does not apply and an earlier text of Division X governs; from 2018 on, no day is NOTHING; eleven assertions, and the weeks say `an earlier text of Division X governs the case`.
- F4, a NOTHING rate blanks route (a), paragraph 231(a) and the severance entitlement: held (3446 and 3473 read no rate; the days of 3487 to 3489 are fixed). Fixed: `the duty under paragraph 230(1)(a) in the case` and `the duty under paragraph 231(a) in the case` need no rate; the severance outcome gives `severance pay is payable for this many days of wages` when no day's wages can be priced (F-RATE).
- F5b, the lists in s 189(2)(a) and (b) not split: held. Fixed: two records (`Deleted portion`, `Severed portion`) of seven leaves each, every leaf flipped by a test (16 assertions).
- F8, conditions folded into one BOOLEAN under a narrower name (Regulations s 30): held for the names. Fixed by renaming five leaves to state the whole condition; the period of (d)(i) has an end and no start: registered (F-30-1-D).
- F9, a re-employment of two weeks or more, and "shall not be included": both points are readings. Registered (F-30-2-LONG); no code change.
- F10, coverage gaps: held. Added: s 521, the remedies provisions that name Divisions X and XI (ss 240(1.01), 242(5), 246.1(1.1), 247.99(1.1), 251(1.1), 251.01(4)), the `standard hours of work` reason, and the softened sentence on ss 240 to 246.
- F11, `is an employer` and `is wages` read by no rule: held. Said in their rows and in F-HELPERS; no code change.
- F12, cosmetic: partly fixed. `@ref` and a quotation on the headline functions (this Division applies, the weeks, the weekly wages, the paragraphs, and the six `... in the case` functions); the list of names containing "or" or "and" completed (section 4); the labels in the inert chains are condensed and not quotations (section 4); the trace helpers now return a loud breach, "the encoding gives no answer here", for a NOTHING, so that no trace of a NOTHING reads FULFILLED, with a trace that reads it.

### 15.2 The independent test author's file, `tests-independent.l4` (not edited)

210 assertions and 104 `#TRACE`s with 135 `-- expect:` lines.
Before the fixes: 6 assertions failed and 22 trace expectations were unmet.
Now: 194 assertions satisfied, 5 failed, 11 refused (15.17); 22 trace expectations unmet, on all three builds, on the same lines.
Each check, by class (a: encoding error, fixed; b: test-author error; c: genuine ambiguity, kept failing):

| check | class | what changed or which fork |
| --- | --- | --- |
| line 289, CB01: hired 2026-04-01, terminated 2026-06-30, weeks | c | F-COMPLETED reading (Q): kept; under reading (A) the employee is short of three months, and this encoding refuses |
| line 291, CB02: the day before the 12-month anniversary, severance | c | F-COMPLETED (Q) |
| line 293, CB03: the day before the 3-year anniversary, weeks | c | F-COMPLETED (Q) |
| line 294, CB03: the same, severance | c | F-COMPLETED (Q) |
| line 406, V09: just cause, no route, section 231 | a | fixed: section 231 asks s 229.1 first; now passes |
| line 407, V09: the same, section 232 | a | fixed; now passes |
| lines 332, 351, 370, 433, 442, 459, 468, 483, 499, 516, 526, 543, 559, 574, 589, 604, 619, 633, 641, 729, 749: 21 trace expectations `lacks "pay wages in lieu of notice"` (their BREACHED as at 30 September 2027, OR-7) | c | F-230-1-TIME: one fork, not 21; the other expectation of each of the 21 (`not FULFILLED`) holds |
| line 298, CB04: notice 35 days before, N = 5 | c | F-AT-LEAST (clear days) |
| line 847, S16: no route, no notice or wages, section 230(2.2) | c | F-230-2-2-ROUTE: the first draft answered NOTHING and passed; the refuters showed the statement is owed, so it is now a rule with no `WITHIN`, and the author's NOTHING fails |
| line 1153, K06: only three complete weeks, the severance outcome | c | F-RATE: the first draft answered NOTHING and passed; the severance outcome is now the number of days of wages, and the author's NOTHING fails |

No assertion was deleted, and none was edited; no check is class (b).
`check.sh`'s `expected_failed` for `tests-independent.l4` is 5 (lines 291, 293, 294, 847, 1153) and its `expected_refused` is 11 (lines 197, 198, 201, 202, 289, 626, 947, 948, 1150, 1151, 1152).
`traces.py tests-independent.l4 22` exits 0 when exactly the 22 unmet expectations of the list above are unmet: the 21 of OR-7 (lines 332, 351, 370, 433, 442, 459, 468, 483, 499, 516, 526, 543, 559, 574, 589, 604, 619, 633, 641, 729, 749) and the one of CB04 (line 298).

### 15.3 Expectations of my own tests that the fixes changed

- `clc-tests-division-x.l4`: `the duty under subsection 230(2.2) in the case` for a case with no route: `isNothing` became `isJust` (refuter finding 6, F3).
- `clc-tests-division-xi.l4`: `the severance outcome` for a case with no rate of wages, and for a case with only three complete weeks: `NOTHING` became `JUST (severance pay is payable for this many days of wages 6)` (refuter finding F4): three completed years is two days a year, six days, more than five.
- `clc-tests-s166-s189.l4`: the first-employer fixtures of the retendering test were corrected before its first run (the gap was more than 13 weeks, which disapplies (1.1): a mistake in my test data, not in a provision).

### 15.4 Counts after the first fix round (version 0.2.0)

- Coverage table: 113 rows: 70 encoded, 18 inert, 25 out-of-scope, 0 deferred (0.1.0: 111 rows).
- Fork register: 44 entries.
- Assertions: regulations 98, s166-s189 89, division X 108, division XI 41, red 8, independent 210; traces 69 with 89 expectations (mine), 104 with 135 (independent).
- `check.sh`: 14 modules, 540 satisfied, 14 failed (8 + 6, all expected), 0 refused; `srcrefs.py`: 191 quoted lines, 89 runs, 87 locators, 0 problems.


### 15.5 The second fix round: two verifiers re-ran the refuters' probes

Version 0.3.0.
Each point below was checked against the source text before anything was changed.

1. s 231(b), the one-payment act dropped a smaller payment that the instalment act counted: held (3474 names no form of payment). Fixed: the one-payment act accumulates too (F-INSTALMENTS), `paragraph 231(b)` is one rule with both acts; traces: part payment and instalments mixed, five weekly payments with the one-payment act (FULFILLED), nothing paid (BREACHED), and the part-payment remainder owed and undated.
2. s 235(1), the same payments FULFILLED with no day and BREACHED with a day set: held (3487). Fixed: one rule with both acts for a day set too; traces: two payments of $600 FULFILLED with a day set, the whole $1,200 a day late BREACHED, nothing paid BREACHED.
3. N-A, route (c) takes its notice's timing from the date the act carries: a reading, not a defect of the source; stated in F-INSTALMENTS (the notice, and every payment made with an act that carries no day, is believed as dated).
4. N-B and defaults N2, s 230(2) did not ask s 522: held as an inconsistency. Fixed: s 230(2) asks the question of the day the position becomes redundant (`the text of Division X as consolidated governs a duty on a day`); assertions for 2015, 2025 and 2025 with a test day.
5. Defaults N1, every Division X duty NOTHING for a current case unless the two commencement days are given: held (the Code file says "current to 2026-10-29" and its body is the text after s 485; line 2). Fixed: a day on or after the date the consolidation is current to is on or after both days (F-522-CURRENT, an inference from the layout and said to be); assertions at 28 and 29 October 2026 and for a retendering first carried out on 1 October and 1 November 2026.
6. Defaults N3, s 522 applied to every route though it names s 230(1)(a): registered as a reading in F-522.
7. Defaults N4, s 521 sharpened beyond the source: held. F-521 and the coverage row now say "the text of Division X on the day the notice was given" and no longer say which s 229.1 that was.
8. Defaults N5, section 4 omitted the commencement gaps: fixed (section 4).
9. The commencement fixtures: held. Three assertions depended on the fixture day: they now build the case with the test day, named as such; the comments "the day the section took effect was 1 June 2019" now say "a TEST DAY, not the real one".
10. Breach text on route (a) or (c) when the statement was on time but not as soon as possible: held. The reason now says "was not given as subsection 230(2.2) requires: by the latest day and, in paragraphs (a) and (c), as soon as possible".
11. The dangling fork id `F-30-1-D-START`: fixed (the sentence is in F-30-1-D).
12. (e)(i) "continues during the term": held (Regulations 406). The leaf is now `continues during the term of the lay-off to receive payments from the employer in an amount agreed on`.
13. F-30-2-LONG's "takes" against what the function does: held. The fork now says the function cannot see the reading and counts a listed longer re-employment straight through; the test beside it cites the fork.
14. The wrong section pointer in the account of finding 7: held. Section 4 now carries the sentence that the section 231 traces start at the notice day.
15. The helper definitions without `@ref`: held for ten (the three s 522 helpers, `the duty under subsection 230(2) in the case`, `paragraph 231(a)`, `the day notice was given, if the route gave one`, `first day of the period of continuous employment`, `first employer complied with the notice provisions, subsection 189(1.5)`, and, found in the same sweep, the statement rule with no route, the weeks as at a day, the Division XI day's wages and nine helpers of the Regulations); each now has a quotation and an `@ref`.
16. F-230-2-NOTERM's sentence that the case must be entered "with a record whose lay-off is not a termination" was narrower than the code needs: corrected.
17. F-RATE, F-519 and the s 519 and s 522 coverage rows: the "from 2018 on the case must give the day" now reads "from 1 January 2018 to the day before 29 October 2026".
18. The trace helpers print a NOTHING as a breach with the reason "the encoding gives no answer here (NOTHING)" (a verifier noted that a reader skimming for BREACHED will see a breach): kept, because a NOTHING must not read FULFILLED and the reason says what it is.

### 15.6 Counts after the second fix round

- Coverage table: 113 rows: 70 encoded, 18 inert, 25 out-of-scope, 0 deferred (unchanged in count from 0.2.0; the 519 and 522 rows and the s 521 row were reworded).
- Fork register: 45 entries (headings), citing 46 distinct fork ids (0.2.0: 44 and 46; new: F-522-CURRENT).
- Assertions: `clc-tests-regulations.l4` 98, `clc-tests-s166-s189.l4` 91, `clc-tests-division-x.l4` 114, `clc-tests-division-xi.l4` 41, `clc-tests-red.l4` 8, `tests-independent.l4` 210; `clc-tests-traces.l4` 76 `#TRACE`s with 98 expectations; `tests-independent.l4` 104 `#TRACE`s with 135 expectations.
- `check.sh`: 14 modules, 548 assertions satisfied, 14 failed (the 8 of `clc-tests-red.l4` and the 6 recorded in section 15.2, all expected), 0 refused, in both runs; `srcrefs.py check --strict`: 229 quoted lines, 114 runs, 112 locators, 0 problems; `traces.py`: 76 traces, 98 expectations, 0 unmet; the independent file's 22 unmet expectations are the 22 expected.

### 15.7 The third round: a lay-off fact that is not stated, the seat layers, and the house rules

Version 0.4.0.
Each point was checked before it was written.

1. A lay-off fact that is not stated (a comparison run found that the exception facts of Regulations s 30(1) are plain BOOLEANs, so an unknown fact counts as false and s 230(3)'s deeming applies): registered as F-LAYOFF-UNKNOWN with both readings.
   **The encoder's choice is to keep the BOOLEANs and read an unknown fact as absent, because s 230(3) makes the deeming the rule and the Regulations an exception introduced by "where", `MAYBE` in this encoding marks a gap in the sources and not a fact the case does not state, and the other reading changes eleven leaves, seven functions, three call sites, 65 test lines and a helper of the independent file that this encoding does not edit.**
   Two assertions pin the reading in `clc-tests-regulations.l4`, and each seat's cases carry one.
2. Four decision functions added to the rule modules (section 2): the wages in lieu in dollars, the three conditions of s 230(2), the last day for the notice of redundancy, and the latest day for the statement in a case; each has a quotation and an `@ref`, and `the duty under subsection 230(2) in the case` now reads the conditions from the new function (no trace or assertion changed).
3. Seat layers: `clc-seat-employee.l4` (9 questions, 53 plain inputs) and `clc-seat-employer.l4` (10 questions, 56 inputs), each question with `@export` and `@desc`, under `§` headings; their cases (66 and 112 assertions, 45 of the 112 mirror cases); nine forks (F-LAYOFF-UNKNOWN and eight F-SEAT-... ones, section 6).
4. `SOURCE-LICENSE.md` copied into the folder, byte for byte (ENCODING-GUIDE section 9).
5. `encoding.json`: `seat`, `seats` and `seat_questions`; `cases` lists every test and case file as the guide's field table asks; the two seat modules are in `modules`; the counts are those of section 15.8.
6. NOTES.md carries each item of ENCODING-GUIDE section 9 (sections 16 to 18) and the seats with each design default followed or departed from (section 2).
7. ENCODING-GUIDE sections 4, 5 and 9 read once against the modules: the one departure from a default is the plain gloss (section 2); no departure from section 5 was found by the searches listed in section 2.

### 15.8 Counts after the third round

- Coverage table: 113 rows: 70 encoded, 18 inert, 25 out-of-scope, 0 deferred (unchanged in count; the rows for s 230(1)(b), s 230(2) and s 230(2.2)(a) now name the four new decision functions).
- Fork register: 54 entries (headings), citing 55 distinct fork ids (0.3.0: 45 and 46; new: F-LAYOFF-UNKNOWN, F-SEAT-VINTAGE, F-SEAT-COMMENCEMENT, F-SEAT-NOTHING, F-SEAT-UNDER-12, F-SEAT-RECALL, F-SEAT-REEMPLOYMENT, F-SEAT-FIRSTDAY, F-SEAT-HOURS).
- Assertions: `clc-tests-regulations.l4` 100 (0.3.0: 98; two for F-LAYOFF-UNKNOWN), `clc-tests-s166-s189.l4` 91, `clc-tests-division-x.l4` 114, `clc-tests-division-xi.l4` 41, `clc-tests-red.l4` 8, `tests-independent.l4` 210 (not edited, sha256 `b6b20cee3e59f38cb3823c33b34b978e9d63fae7173332efadfa55f1a7eb3a25`), `clc-cases-seat-employee.l4` 66, `clc-cases-seat-employer.l4` 112 (45 mirror cases); `clc-tests-traces.l4` 76 `#TRACE`s with 98 expectations; `tests-independent.l4` 104 `#TRACE`s with 135 expectations.
- Seat layers: employee 9 questions, 53 plain inputs; employer 10 questions, 56 plain inputs.
- `check.sh`: 18 modules (0.3.0: 14), 728 assertions satisfied (0.3.0: 548), 14 failed (the 8 of `clc-tests-red.l4` and the 6 of section 15.2, all expected), 0 refused, in both runs, every module `same` on the `main` build; `srcrefs.py check --strict`: 235 quoted lines, 118 runs, 116 locators, 0 problems (0.3.0: 229, 114, 112); `traces.py`: 76 traces, 98 expectations, 0 unmet; the independent file's 22 unmet expectations are the 22 expected, on each of the three builds.

### 15.9 The review of the seat layers (version 0.5.0)

An independent review of the two seat modules, their cases, the four new functions and F-LAYOFF-UNKNOWN found one blocking problem and six minor ones.
Each point was checked against the code before anything was changed.

1. **B1, HELD: the coverage, weeks and wages questions passed no route, so the day the employer first acted collapsed to the date of termination, and they answered where the rule module answers NOTHING** (a notice given 1 October 2026 for a termination on 15 December 2026: the module gave NOTHING, the seat TRUE, 3 and 3000).
   Fixed in both seats: those three questions take the two route inputs the statement question took (how the employment is being ended; the day written notice was given) and build the route with the same helper.
   Added to both case files: the probe, the pair of notice days 28 and 29 October 2026, a combination with notice on 1 October, wages in place of notice, and a termination on 28 and on 29 October 2026, each mirrored.
   Corrected so that they say what the code does: the header of each seat, the four comments on the NOTHING reasons, the helper comment, the case-file headers, section 2 and F-SEAT-COMMENCEMENT.
2. **M1.1, HELD: the mitigation of F-LAYOFF-UNKNOWN was a comment the person cannot see, and a fact cannot be left out of a seat question.** Each of the ten yes-or-no facts now says "Answer no if you are not sure; the answer then assumes it did not happen" in its `@desc`, and the fork says "not sure" and not "not stated".
3. **M1.2, HELD: reason (1) cited the 2026-11-05 "where" ruling for a fact that is unknown.** Restated: it is the encoder's choice, resting on the structure of s 230(3), and the fork is the one line the guide's "no convention" bullet of 2026-11-05 asks for.
4. **M1.3, HELD: the pin claim was false for the employer's file, and the employee's last assertion duplicated another.** Both files now end the lay-off group with a distinct assertion (every fact answered no, a lay-off of 13 months: a termination), and the fork says so.
5. **M1.4, HELD: "ten functions" should be seven** (the three recall helpers read only dates): fixed in the fork, in 15.7 and in the handback.
6. **M1.5, HELD: the default runs in opposite directions for the two seats:** said in the fork.
7. **M1.6, an option, not taken:** the fork says why (a three-way choice for each of ten facts and two runs a question), and that it needs no change to a rule module.
8. **M2.1, HELD: the severance comments promised FALSE for a lay-off that is not a termination and NOTHING for an unknown first day, both unreachable.** Both seats now say FALSE for just cause only, delete the dead clause, and say the question assumes the employment has ended, so a lay-off question comes first.
9. **M2.2, HELD: the s 230(2) day question named an unreachable NOTHING and omitted the real one.** The comment now names the redundancy day before 29 October 2026.
10. **M2.3, HELD: "fewer than four complete weeks" is unreachable in the wages question:** deleted.
11. **M2.4, HELD: the first question's title promised more than it answers.** It now ends "if my employer is federally regulated" (the employer's, "if I am federally regulated"), and the comment says whether Part III applies is outside the encoding (F-HELPERS).
12. **M2.5, HELD: the wages question answers the least.** Retitled "What is the least ... if none of the notice is worked".
13. **M2.6, HELD: the s 232 question returned a date for an employee no longer working.** The text now says "if I am still working for my employer then", and the group is "If I was given written notice".
14. **M2.7, HELD: the employer's "must I give notice that a position has become redundant" answers whether the three conditions hold.** Renamed `As the employer, do the three conditions of subsection 230(2) hold`, with the text "(this does not say by when)", and the comment says the next question can be NOTHING where this one is TRUE.
15. **M2.8, HELD: "my position" against "the position of an employee with that right, such as yours".** The `@desc` now asks "Has your position, as an employee with that right, become redundant?".
16. **M2.9, HELD: the employer's `@export` texts began "As the employer," and the s 232 question was phrased from the employee's side.** The prefix is now in the function names only, as in the guide's worked example, and the s 232 question reads "From what day may I not end this employment without the employee's written consent, just cause or notice again, if the employee is still working then?".
17. **M2.10, HELD: the hourly rate presumes hourly pay.** The `@desc` says it asks for an hourly rate and that Regulations s 20 says how to work one out for other pay, which the form does not.
18. **M2.11, HELD: no case sat on an anniversary.** Both case files now have a pair a day either side of three months, twelve months and three years (reading A of F-COMPLETED, pinned), the end-day `@desc` says it asks for the date of termination, and F-COMPLETED says which fork the boundary is.
19. **M3, HELD: the four new functions had no test outside the seat cases.** 39 assertions added to `clc-tests-division-x.l4` (153 in all): a notice day in the gap, a wages-in-lieu route, a combination under two weeks, a lay-off that is not a termination, just cause, no route, no rate, hours averaged, under three months, the second vintage with and without the redundant-employee fact, each condition of s 230(2) false, and the 28 and 29 October 2026 pairs.
20. **M4.1, HELD: two groups mixed always-asked and conditional questions.** Split in both seats: "If I have been laid off" / "If I have laid an employee off", and "If I was given written notice" / "If I have given written notice", each with a comment saying when it arises; the redundancy group says so too.
21. **M4.2, HELD: "the order of the Code" was not true.** Section 2 now says the questions follow the order a person would ask them.
22. **M4.3, HELD: the employee's case file mixed `§` and `§§`.** Both case files use `§` throughout.
23. **M4.4, HELD: the module is named `clc-seat-employee.l4`, not `clc-seat.l4`.** Kept, with the reason and the cost of renaming in section 2.
24. **M5, HELD: the fork did not name the consequence that the day for the notice of redundancy asks which text governs of the redundancy day.** F-230-2-DAY now says so with the 29 October 2026 example, which both seats pin.
25. **M6, HELD: the two guard trees were duplicated and untied.** Their comments now say this day is NOTHING wherever the duty is NOTHING or FULFILLED (and, for the statement, wherever it is the rule with no route), and `clc-tests-division-x.l4` asserts the duty's NOTHING and its rule beside the day's NOTHING and date for the same cases.
   The trees are not shared: the duty needs the weeks and the arming day, the decision function needs the date.

### 15.10 Counts after the third fix round

- Coverage table: 113 rows: 70 encoded, 18 inert, 25 out-of-scope, 0 deferred (unchanged).
- Fork register: 54 entries (headings), citing 55 distinct fork ids (unchanged: no fork added; F-LAYOFF-UNKNOWN, F-SEAT-COMMENCEMENT, F-230-2-DAY and F-COMPLETED reworded).
- Assertions: `clc-tests-regulations.l4` 100, `clc-tests-s166-s189.l4` 91, `clc-tests-division-x.l4` 153 (0.4.0: 114; 39 for the four decision functions of the seat layers), `clc-tests-division-xi.l4` 41, `clc-tests-red.l4` 8, `tests-independent.l4` 210 (not edited, sha256 `b6b20cee3e59f38cb3823c33b34b978e9d63fae7173332efadfa55f1a7eb3a25`), `clc-cases-seat-employee.l4` 92 (0.4.0: 66), `clc-cases-seat-employer.l4` 170 (0.4.0: 112; 74 mirror cases, 0.4.0: 45); `clc-tests-traces.l4` 76 `#TRACE`s with 98 expectations; `tests-independent.l4` 104 `#TRACE`s with 135 expectations.
- Seat layers: employee 9 questions, 59 plain inputs (0.4.0: 53); employer 10 questions, 62 plain inputs (0.4.0: 56).
- `check.sh`: 18 modules, 851 assertions satisfied (0.4.0: 728), 14 failed (the 8 of `clc-tests-red.l4` and the 6 of section 15.2, all expected), 0 refused, in both runs, every module `same` on the `main` build; `srcrefs.py check --strict`: 235 quoted lines, 118 runs, 116 locators, 0 problems (unchanged); `traces.py`: 76 traces, 98 expectations, 0 unmet; the independent file's 22 unmet expectations are the 22 expected, on each of the three builds.

### 15.11 The follow-up: s 231(b), and the real commencement days (version 0.6.0)

A comparison run found two defects in the published encoding.
Each point was checked against the code before anything was changed.

1. **s 231(b), HELD: a shortfall left after the date specified was breached late, and only recorded with the one-payment act.** The probe ($1,999 of $2,000 paid on 20 January, the date specified 30 January) was breached on 1 March, not on 31 January: the one-payment act carries no day, so the window for what was left was counted again from the payment.
   Fixed (F-INSTALMENTS): the one-payment act counts only a payment of all that is still owed; a part payment is recorded with the instalment act, which carries its day; a shortfall is a breach on the day after the date specified with either act.
   The one-payment act could not be given a day or removed, because `tests-independent.l4` (not edited) builds it with one argument in its ss 231 and 235 traces; its six failing assertions and 22 unmet trace expectations are the same.
2. **s 235(1) with a day set, HELD, the same defect, the same fix.** With no day set nothing is dated and a part payment with either act counts.
3. **s 230(1)(b) and (c), checked, no defect of this kind: the text sets no time for wages in lieu (F-230-1-TIME).** A trace each, a year on: $4,999 of $5,000 under (b), and notice plus $2,142 under (c), are not FULFILLED and the payment is never a breach. In (c) a payment re-arms the notice leg's window, so the breach of a lost notice route prints late; said in F-INSTALMENTS.
4. **Traces added:** $1,999 of $2,000 with each act, on 20 January with the clock at 30 January (not breached) and 31 January (BREACHED); $2,000 with each act (FULFILLED); two instalments of $1,000 inside the window (FULFILLED) and the second dated 31 January (BREACHED); the same for severance with a day set ($1,199 of $1,200 with each act, 31 January and 1 February 2021; $1,200 with each act); five weekly payments as instalments (FULFILLED) and as one-payment acts (BREACHED). The traces that said "owed and not yet a breach" are replaced.
5. **Commencement days, HELD: replaced.** The 29 October 2026 constant, F-522-CURRENT, the `Commencement` record and the seat inputs are gone; `the day section 457 of 2018, c. 27 came into force` is 2019-09-01 and `the day section 485 of 2018, c. 27 came into force` is 2024-02-01 (F-COMMENCEMENT-DATES, which says they are metadata of the consolidation and not statute text, and that this encoding was given them and did not read the XML).
6. **s 519 and s 522 now turn on those dates:** `section 189(1.1) is in force for the first day the second employer carries out the work` (a BOOLEAN: 31 August 2019 no, 1 September 2019 yes), `the text of Division X as consolidated governs a duty on a day` and `... governs the case` (BOOLEANs: 31 January 2024 no, 1 February 2024 yes); no function of the encoding answers NOTHING for want of a commencement day.
7. **Subsection 230(1.01), one line:** no rule reads `right to a procedure for redress`, so nothing turns on its commencement (2024-06-20); said in F-COMMENCEMENT-DATES and in the module.
8. **Case files and tests:** the boundary pairs are 31 January and 1 February 2024 in both seat case files (coverage, weeks, wages, statement, redundancy), in the Division X tests and for the notice day (a notice given on 31 January 2024 for a termination on 15 March 2024 gives NOTHING); the s 189 tests have the pair 31 August and 1 September 2019; the threshold tests of s 230(1.1) moved to an employee hired on 1 January 2026, so that every termination is on or after 1 February 2024, with the same expected weeks at each step; assertions that named a test day now say nothing of one.
   Items 5, 9 and 17 of 15.5 and items 1, 9 and 24 of 15.9 describe the commencement handling of versions 0.3.0 to 0.5.0, which this item replaced.

### 15.12 Counts after the follow-up

- Coverage table: 113 rows: 70 encoded, 18 inert, 25 out-of-scope, 0 deferred (unchanged in count; the s 519 and s 522 rows now name the commencement days).
- Fork register: 54 entries (headings), citing 54 fork ids as headings (F-522-CURRENT retired, F-COMMENCEMENT-DATES new; history sections 15.x still name the retired one).
- Assertions: `clc-tests-regulations.l4` 100, `clc-tests-s166-s189.l4` 90 (0.5.0: 91; the s 519 block rewritten), `clc-tests-division-x.l4` 158 (0.5.0: 153), `clc-tests-division-xi.l4` 41, `clc-tests-red.l4` 8, `tests-independent.l4` 210 (not edited, sha256 `b6b20cee3e59f38cb3823c33b34b978e9d63fae7173332efadfa55f1a7eb3a25`), `clc-cases-seat-employee.l4` 92, `clc-cases-seat-employer.l4` 170 (74 mirror cases); `clc-tests-traces.l4` 93 `#TRACE`s with 130 expectations (0.5.0: 76 and 98); `tests-independent.l4` 104 `#TRACE`s with 135 expectations.
- Seat layers: employee 9 questions, 59 plain inputs; employer 10 questions, 62 plain inputs (unchanged: the seats never asked for a commencement day).
- `check.sh`: 18 modules, 855 assertions satisfied (0.5.0: 851), 14 failed (the 8 of `clc-tests-red.l4` and the 6 of section 15.2, all expected), 0 refused, in both runs, every module `same` on the `main` build; the writer was the unstable prerelease named above, the main build 1.7.116 in the first run and 1.6.98 in the second; `srcrefs.py check --strict`: 234 quoted lines, 117 runs, 115 locators, 0 problems (0.5.0: 235, 118, 116; the "current to" quotation is gone); `traces.py`: 93 traces, 130 expectations, 0 unmet; the independent file's 22 unmet expectations are the 22 expected, on the prerelease, main 1.7.116 and main 1.6.98.

### 15.13 The re-check of 0.6.0: the payment acts and the s 189 gate (version 0.7.0)

A re-check of 0.6.0 found two blocking and four minor problems.
Each point was checked against the code before anything was changed.

1. **B1, HELD: the severance rule with no day set ignored the instalment act, so a full $1,200 paid as one instalment was owed for ever.** Fixed: `the employer's duty under subsection 235(1), with no day set` takes both acts and accumulates with either (a `ROR` of the two); traces: a full instalment, two instalments, the two acts mixed (all FULFILLED), and $1,199 as an instalment (owed, no breach, a year on). The module comment and F-INSTALMENTS are true now.
2. **B2, HELD: the same payments, made in time, got opposite answers by act.** Fixed as far as L4 allows (F-INSTALMENTS): where both acts can be counted they give the same answer (no day set; a full payment with either act; wages in lieu); a part payment recorded with the one-payment act where a day matters is no longer dropped silently: it ends in a breach whose reason says the encoding could not place it and to record it with the instalment act, and the lapse reasons carry the same advice. L4 can say "cannot tell" only as a breach with a reason; that is registered in F-INSTALMENTS as a recording convention, with the limit stated plainly and the compiler difference (`unstable` prints only the lapse, `main` the part payment's own breach too).
3. **B2, the two traces recast:** the five weekly $1,000 payments and the two $600 severance payments with a day set are labelled RECORDING CONVENTION and assert the advice in the result, not "the Code was breached"; the other undated part-payment traces ($4,999, $1,999, $1,199, $1,000 plus an instalment) are recast the same way. F-INSTALMENTS no longer says "one fact has one meaning".
4. **M1, HELD: a backdated instalment re-arms the window.** `traces.py` now checks that every instalment in a test is dated the day of its `AT` (none disagreed), and F-INSTALMENTS names the instalment act, states the backdating limit and cites the verifier's probe; the day an instalment carries is the day it counts.
5. **M2, HELD: s 230(2)'s deadline can fall before 1 February 2024.** Both readings are registered in F-230-2-DAY, with what each changes; the encoding keeps the reading taken.
6. **M3, HELD: s 519 and the not-in-force s 457(2).** One sentence in F-519 gives both readings.
7. **M4, HELD: Division XI used s 189 as worded from 2019-09-01 for earlier terminations.** Gated (F-189-GATE): with a transfer and a date of termination before 1 September 2019 the first day, and so the severance outcome, is NOTHING; the fork records that the earlier s 189(1) may well have given a similar carry-over; eight assertions in `clc-tests-division-xi.l4`.
   Items 1 to 4 of 15.11 describe the 0.6.0 handling of part payments with the one-payment act, which this version replaced; item 2 there said that with no day set a part payment with either act counts, which was untrue of the instalment act until B1 above was fixed.

### 15.14 Counts after the re-check

- Coverage table: 113 rows: 70 encoded, 18 inert, 25 out-of-scope, 0 deferred (unchanged in count; the s 237 row names the gate).
- Fork register: 55 entries (headings), one new: F-189-GATE; F-INSTALMENTS, F-230-2-DAY, F-519 and F-COMMENCEMENT-DATES rewritten or extended.
- Assertions: `clc-tests-regulations.l4` 100, `clc-tests-s166-s189.l4` 90, `clc-tests-division-x.l4` 158, `clc-tests-division-xi.l4` 49 (0.6.0: 41; the s 189 gate), `clc-tests-red.l4` 8, `tests-independent.l4` 210 (not edited, sha256 `b6b20cee3e59f38cb3823c33b34b978e9d63fae7173332efadfa55f1a7eb3a25`), `clc-cases-seat-employee.l4` 92, `clc-cases-seat-employer.l4` 170 (74 mirror cases); `clc-tests-traces.l4` 98 `#TRACE`s with 142 expectations (0.6.0: 93 and 130); `tests-independent.l4` 104 `#TRACE`s with 135 expectations.
- `check.sh`: 18 modules, 863 assertions satisfied (0.6.0: 855), 14 failed (the 8 of `clc-tests-red.l4` and the 6 of section 15.2, all expected), 0 refused, in both runs, every module `same` on the `main` build; the writer was the unstable prerelease named above, the main build 1.7.116 in the first run and 1.6.98 in the second; `srcrefs.py check --strict`: 234 quoted lines, 117 runs, 115 locators, 0 problems (unchanged); `traces.py`: 98 traces, 142 expectations, 0 unmet, on the prerelease, main 1.7.116 and main 1.6.98; the independent file's 22 unmet expectations are the 22 expected, on each; `traces.py` also checks that every instalment in a test is dated the day of its `AT`.

### 15.15 The re-check of 0.7.0: the lapse reason and a date in F-230-2-DAY (version 0.7.1)

A re-check of 0.7.0 confirmed B1, M1, M3 and M4 and left two points.

1. **B2, HELD: the lapse reason of s 231(b) and of s 235(1) with a day set said in its main clause that the wages or the severance "was not paid", which is untrue where the money was paid in time and only the recording is the limit.** On `unstable` that line is the only one printed, so $600 plus $600 paid in time read exactly like nothing paid. Fixed in the four lapse reasons (the undated and the instalment rule of each): the main clause is now "is not shown to have been paid between the notice and the date specified" ("by the day set" for severance), followed by "either the amount was not paid in full, or a part payment was recorded without its day (record a part payment with the instalment act, which carries its day)". The independent file's trace H06 needs the words "was not paid" (an undated $200 short payment must print them), and H04 and H05 need them absent for full payments; so the words stay in the alternative that is true when money is short, and all three stay met. The expectations of `clc-tests-traces.l4` that asserted the old clause now assert "is not shown to have been paid" (the main clause, printed by both compilers); the expectation of the part-payment traces that asserts the advice text is unchanged.
2. **M2, HELD: the range in F-230-2-DAY ended on the wrong day.** Eight weeks is 56 days; 28 March 2024 minus 56 days is 1 February 2024, which is not before 1 February, so the redundancies whose last day falls before 1 February run from 1 February to 27 March 2024, not 28 March. Fixed in F-230-2-DAY with the arithmetic; two assertions in `clc-tests-division-x.l4` fix it (a redundancy on 27 March 2024 has the last day 31 January 2024; one on 28 March 2024 has 1 February 2024); no assertion depended on 28 March.

### 15.16 Counts after the re-check of 0.7.0

- Coverage table: 113 rows: 70 encoded, 18 inert, 25 out-of-scope, 0 deferred (unchanged).
- Fork register: 55 entries (headings), unchanged; F-INSTALMENTS and F-230-2-DAY corrected.
- Assertions: `clc-tests-regulations.l4` 100, `clc-tests-s166-s189.l4` 90, `clc-tests-division-x.l4` 160 (0.7.0: 158; the two assertions that fix the last day for 27 and 28 March 2024), `clc-tests-division-xi.l4` 49, `clc-tests-red.l4` 8, `tests-independent.l4` 210 (not edited, sha256 `b6b20cee3e59f38cb3823c33b34b978e9d63fae7173332efadfa55f1a7eb3a25`), `clc-cases-seat-employee.l4` 92, `clc-cases-seat-employer.l4` 170 (74 mirror cases); `clc-tests-traces.l4` 98 `#TRACE`s with 142 expectations (unchanged in number: the expectations that asserted the old clause now assert the new one); `tests-independent.l4` 104 `#TRACE`s with 135 expectations.
- `check.sh`: 18 modules, 865 assertions satisfied (0.7.0: 863), 14 failed (the 8 of `clc-tests-red.l4` and the 6 of section 15.2, all expected), 0 refused, in both runs, every module `same` on the `main` build; the writer was the unstable prerelease named above, the main build 1.7.116 in the first run and 1.6.98 in the second; `srcrefs.py check --strict`: 234 quoted lines, 117 runs, 115 locators, 0 problems (unchanged); `traces.py`: 98 traces, 142 expectations, 0 unmet, on the prerelease, main 1.7.116 and main 1.6.98; the independent file's 22 unmet expectations are the 22 expected, on each, and none of them is H06 (an undated $200 short payment, which still prints "was not paid") or H04 and H05.

### 15.17 The target raised to `main` build 109: refusals (version 0.8.0)

The design was decided by Claude 2026-12-17; section 4 says which part Meng has since kept and which is still pending review.

1. **NOTHING now means one thing: a fact the case does not give** (section 4 says where the encoding still holds it inside, for "there is none").
   Where the text is silent, or the sources or the encoding do not cover the case, the rule refuses with a named definition that says why: F-UNDER-3-MONTHS, F-FOUR-WEEKS, F-29-OTHER, F-1-3, F-189-GATE, F-522 and, at the seats, F-SEAT-UNDER-12.
2. **A figure asked of a case that the provision takes out refuses too** (F-NO-FIGURE, new): a dismissal for just cause, no termination, s 230(2) not applying.
3. **Uncatchable refusals.**
   The one rule that turned such a NOTHING into a value, the severance outcome (days of wages where a day's wages cannot be worked out), now tests `the regular hours of work can be worked out` before it calls.
   The duty of s 235(1) tells a missing rate (NOTHING) from too few weeks (a refusal).
   Every assertion that expected a value other than NOTHING and was met keeps that value.
4. **Tests.**
   42 assertions of the rule modules' tests that expected no answer are `#ASSERT REFUSED ... BECAUSE`.
   In the seat case files a refusing mirror case is two assertions, one for each seat, because two refusals cannot be compared with EQUALS.
5. **The independent file** is not edited, and eleven of its assertions are now refused.
   Lines 197, 198, 201, 202, 626, 947, 948, 1150, 1151 and 1152 expect NOTHING where the encoding declines.
   Line 289 expects two weeks of an employee who, under F-COMPLETED reading (A), has under three months.
6. **Red tests.** The first and fourth expectations of `clc-tests-red.l4` are refused and no longer fail.
7. **F-SEAT-NOTHING is retired**, and F-IA-TIME has one reason, not two.

### 15.18 Counts after raising the target

- Coverage table: 113 rows: 70 encoded, 18 inert, 25 out-of-scope, 0 deferred (unchanged).
- Fork register: 56 entries (headings), one new: F-NO-FIGURE; F-SEAT-NOTHING retired; F-IA-TIME, F-UNDER-3-MONTHS, F-230-2-DAY, F-1-3, F-29-OTHER, F-FOUR-WEEKS, F-RATE, F-519, F-522, F-189-GATE, F-SEAT-COMMENCEMENT, F-SEAT-UNDER-12, F-230-2-2-ROUTE and F-INSTALMENTS rewritten in part.
- Assertions: `clc-tests-regulations.l4` 100, `clc-tests-s166-s189.l4` 90, `clc-tests-division-x.l4` 160, `clc-tests-division-xi.l4` 49, `clc-tests-red.l4` 8, `tests-independent.l4` 210 (not edited, sha256 `b6b20cee3e59f38cb3823c33b34b978e9d63fae7173332efadfa55f1a7eb3a25`), `clc-cases-seat-employee.l4` 92, `clc-cases-seat-employer.l4` 198 (0.7.1: 170; the 74 mirror cases, 28 of them now two assertions each); `clc-tests-traces.l4` 98 `#TRACE`s with 142 expectations (unchanged); `tests-independent.l4` 104 `#TRACE`s with 135 expectations.
- `check.sh`: 18 modules, 883 assertions satisfied (0.7.1: 865), 11 failed (6 of `clc-tests-red.l4`, 5 of `tests-independent.l4`), 13 refused (2 and 11), all as expected, in both runs, every module `same` on the `main` build; the writer was the unstable prerelease named above, the main build 1.6.109 in the first run and 1.7.117 in the second; `srcrefs.py check --strict --refs`: 263 quoted lines, 131 runs, 129 locators, 0 problems; `traces.py`: 98 traces, 142 expectations, 0 unmet, on the prerelease, main 1.6.109 and main 1.7.117; the independent file's 22 unmet expectations are the same 22 as before, on each.

## 16. The items ENCODING-GUIDE section 9 asks NOTES.md for

- **The method.**
  The deposited texts were read for Division X, Division XI, s 166, s 189, Regulations ss 29 to 32 and the two end blocks of the Code file (section 0).
  The nouns went into one module with no rule in it; then the rules were written module by module (Regulations, then ss 166 and 189, then Division X, then Division XI), each provision quoted line by line (`-- src:` lines that `srcrefs.py --strict` checks against the deposited text), with one leaf for each alternative the source lists, and every ambiguity written down as a fork as it was met (section 6).
  The tests were written from the text before the code was run, with both sides of each threshold, then run on `unstable` and on two `main` builds (sections 9 and 10).
  The coverage table (section 5) is built by a script from one row for each provision, so that no provision is skipped silently and its counts are the script's.
  An independent test author, two refuters and two verifiers then read it, and each finding was checked against the source before anything changed (section 15).
  The two seat layers were written last, over the same modules (section 2).
- **The edition encoded.**
  The Canada Labour Code (R.S.C., 1985, c. L-2) and the Canada Labour Standards Regulations (C.R.C., c. 986), English version, the Justice Canada consolidations current to 2026-10-29 (last amended 2026-10-20), as deposited in `registers/source-bundle` with the hashes of section 0; two vintages chosen by an input (section 1).
- **The checks run.**
  `check.sh` on 18 modules with `unstable-20261217-8ef5061` and, as the target is `main`, with `main` 1.6.109 and with `main` 1.7.117; `srcrefs.py check --strict --refs`; `traces.py` on each of the two trace files, with each of the three builds; a search of the modules for local paths; and `l4 batch` on three questions of each seat layer, on all three builds.
  The output is in section 10 and the counts in section 15.18.
- **The seats, and each default followed or departed from:** section 2.
- **What is in and out of scope:** sections 1 and 5 (the coverage table).
- **Numbered findings, "What the Act turns out to say":** section 17.
- **What would need doing before the encoding is worth relying on:** section 18.

## 17. What the Act turns out to say

These are what encoding the Code and the Regulations showed, each with its fork.
They are findings about the text, not about the encoding.

1. The table of s 230(1.1) sets out no number of weeks for an employee with under three months of continuous employment, and nothing says what such an employee is owed (F-UNDER-3-MONTHS); the s 230(2.2) statement is owed all the same (F-230-2-2-ROUTE).
2. No time is set for wages in lieu of notice (s 230(1)(b)), for the severance pay (s 235(1)), or for the payment under s 231(b): only the notice of paragraph (a) has a last day, so on the text alone routes (b) and the severance duty can be left owed but never shown breached (F-230-1-TIME, F-231-B).
3. Neither the Code nor the Regulations define a week for Divisions X and XI: the Code defines it for Division I (s 166) and the Regulations for s 18.1 alone (F-WEEK), so every date limit counted in weeks rests on a convention.
4. The Code says "regular rate of wages" and the pinned sections give no method for an employee not paid by the hour; Regulations s 20 does, and is outside the sections the brief pins (F-RATE).
5. Section 230(2) needs three conditions and no termination: the employee whose position becomes redundant may displace another and stay (F-230-2-NOTERM), and the weeks of notice are counted from no named day (F-230-2-DAY).
6. Section 230(3) deems a lay-off a termination, and Regulations s 30(1) takes six kinds of lay-off out; s 30(2) leaves a re-employment of under two weeks out of the term only for paragraphs (c), (d) and (f), so (b) and (e) read the term as it stands (F-30-2-SCOPE), and nothing says how a lay-off that has not ended is judged (F-LAYOFF).
7. Regulations s 29 says when an absence does not interrupt continuity and never says when one does (F-29-OTHER).
8. The two commencement days of 2018, c. 27 (ss 457 and 485) are not in the deposited text, yet s 519 (subsection 189(1.1) applies only to a work first carried out on or after the first) and s 522 (an earlier Division X governs a notice given before the second) turn on them; the consolidation's own metadata gives 2019-09-01 and 2024-02-01 (F-519, F-522, F-COMMENCEMENT-DATES), and the encoding takes them from there.
9. Section 522 names a notice under paragraph 230(1)(a), though the Division is one and every route is affected (F-522).
10. Section 231 is armed on the day notice is given, not on the day the employer set about terminating (F-231-START), and section 232 protects the employment from the fifteenth day after the date the notice names (F-232-DAY).
11. The amended s 229.1(a) turns on subsection 212.1(1), a provision of Division IX that is not in the Code as consolidated: the second vintage needs a fact that the first never asks for (F-229-1-A).
12. The Code does not say how the Interpretation Act's rules for counting days (ss 27 and 28, as the Interpretation Act encoding quotes them) apply to "at least N weeks before" a date and to months "completed"; the independent test author and this encoding read it differently, and the differences are recorded as failing checks (F-AT-LEAST, F-COMPLETED).

13. Division XI has no commencement rule of its own, and s 237 brings s 189 into it: s 189(1) to (1.6) are in force from 2019-09-01 in the consolidation's metadata, so for a termination before that day with a transfer in play the sources give no text and no answer (F-189-GATE).

## 18. What would need doing before this is worth relying on

1. A lawyer who practises federal employment law reads the encoding against the Code and the Regulations, and rules on the forks of section 12 (the first ten the most: F-WEEK, F-AT-LEAST, F-230-1-TIME, F-29-OTHER, F-RATE).
2. The commencement days of 2018, c. 27 (ss 457 and 485), taken from the consolidation's metadata, are checked against the Act's own commencement orders and deposited as statute text (F-COMMENCEMENT-DATES).
3. The French version, which is equally authoritative, is compared with the English; nothing here has been.
4. Regulations ss 19(6) and 20 are encoded or ruled out, so that the rate of wages of an employee not paid by the hour can be priced (F-19-6, F-RATE).
5. The earlier text of Division X that s 522 keeps alive is deposited and encoded, if terminations before 1 February 2024 matter (F-522).
6. The reading of a lay-off fact that is not stated (F-LAYOFF-UNKNOWN) and the two seat answers for under twelve months of service and for dates before 1 February 2024 (F-SEAT-UNDER-12, F-SEAT-COMMENCEMENT) are put to the person who will use the form.
7. The seat layers are deployed and asked from a form once, by a person who is not the encoder, with real facts; they have been run with `l4 run` and `l4 batch` only.
8. Division IX (group termination) and complaints and remedies, which touch these Divisions (ss 240 to 246), are encoded if the seats are to answer "may I complain?".


