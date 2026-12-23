# NOTES: 5 U.S.C. sections 5303(a), 6303(a), 8415(a) and 8331(1)(E)

Encoding `legalese-sonnet-5.5-t5-selected`: a single Sonnet 5.5 agent working alone from the brief, 2026-12-17.

**Status: draft, written 2026-12-17, revised the same day after an independent test pass and an adversarial review, and revised again to read the statutory notes for application dates, elections and overrides (findings 18 to 21), and revised after an independent review of that reading.**
No domain expert has read it against the text.
An independent test author wrote `t5-test-independent.l4` (206 assertions) from the text before opening the encoding; all 206 pass, and the three gaps it found are closed (section "Independent tests" and the findings below).
A reviewer found seven things, none a wrong number for an input in the domain; each is dealt with (findings 13 to 17 and the changed forks).
A choice of reading that this revision made is marked "decided by Claude 2026-12-17, pending Meng's review".
How each claim below was checked: statements about what the text says are quotations, checked mechanically by `srcrefs.py check --refs` and `--strict` (0 problems at each at the last run, the output is below);
every count of assertions is printed by `check.sh`, not typed by hand (the last runs are below);
every expected value in the tests is worked by hand from the text, except the twelve refusal messages in `t5-tests-s8415a.l4`, which a script generated from the module's own text, so they check that the refusal fires and says that text, not that the text is right (a second script checked that each message names the subsection of its own constructor, for all twelve);
likewise the messages of the refusals that rest on the notes (findings 18 and 19) were generated from one table that also wrote the rules, so those tests check that the refusal fires for its year or facts and says that text, not that the reading of the note is right;
statements about what `l4 prove` says are copied from its output (below).
A claim about a published example or about the history of an office is marked as taken from the brief where this encoding cannot check it.

## Target and tools

- **Target: `main`, build 109 or later** (the brief's choice: build 109 is the first `main` build that reads `REFUSE`).
  `check.sh` was run with `L4_MAIN_BUILD=109` and with the newest main build its fetch script found (`1.7.117 (main, d5d1d05, 2026-12-17)`); both are below.
  The revision that read the notes was written and run with the `l4` on `PATH`, a `dev` build.
- **The target departs from the commons encoding guide's section 5**, which says to write no `REFUSE` (it was written for the stable build then).
  The brief's choice stands: build 109 is the first `main` build that reads `REFUSE`, and the refusals are the point of several of these functions.
- **Written with** `unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16)`, sha256 `20f3d0301ba35dc6d21f2c28d34e3a3056cd8598a3edbe44909b2c16c462c606`, with `JL4_LIBRARY_PATH` unset.
- **Proofs target `unstable`.**
  `l4 prove` reads a section `GIVEN` and `main` does not, so `proofs/t5-proofs.l4` is not a module for `main` and sits in `proofs/`, where `check.sh` does not run it.
- **Edition encoded:** 5 U.S.C. as in force at the OLRC release point Public Law 119-142 (current through 2026-11-10), the deposited file `registers/source-bundle/usc05.txt` (sha256 `79da69409fa6f42aabdfc0e8d0d275e07868f7065006979a8cd5037cf626936e`).
  Title 5 is enacted into positive law, so its text is legal evidence of the law (1 U.S.C. 204, as the deposit's header says).
  No earlier or later version is encoded.
- **The section-text deposit omits notes.**
  `usc05.txt` keeps section text and source credits only: no editorial or statutory note, and application dates, elections and transition rules live in the notes.
  The notes this encoding relies on are copied, each whole, from the same XML into `registers/source-bundle/usc05-notes.txt` (`usc05-notes.meta.json` says which), and the rules quote them as `src:usc05-notes:N`.
  **Read** (2026-12-17, from release point 119-142): the statutory notes under 5303 and its amendments note; the effective-date note under 5301; the effective-date notes under 5302, 6303 and 8415, and the other two statutory notes under 8415; the 2007 effective-date and transition note under 3307; under 8331 the chapter 84 election note, the 1997 open enrollment note, the definition of covered service in the temporary contribution adjustment note, the police retirement notes searched for annuity rules, and, in the Federal Erroneous Retirement Coverage Corrections Act note, the provisions on elections that are deemed (§§ 2131 and 2132); the note under 8402 on certain former employees (Pub. L. 106-168, § 202(c)).
  **Not read:** the other notes under 8331 (so whether any bears on 8331(1)(E) is not checked), the rest of the Coverage Corrections Act note, the other notes under 8402, and the notes under 8401 and 8411; 8463 has none.
  A law that the notes do not set out is not caught.
- **Acts read on govinfo.gov, not deposited** (2026-12-17). `srcrefs.py` does not check anything quoted from them.
  - For 1994, 1996 and 1997, where the note says the Act "made no adjustment":
    - Pub. L. 103-123, § 517B(a), 107 Stat. 1253: "Any adjustment required by section 5303 of title 5, United States Code, to become effective in fiscal year 1994 in the rates of basic pay for the statutory pay systems shall not be made." (read from the printed page, https://www.govinfo.gov/content/pkg/STATUTE-107/pdf/STATUTE-107-Pg1226.pdf)
    - Pub. L. 104-52, § 633, 109 Stat. 507: "For purposes of each provision of law amended by section 704(a)(2) of the Ethics Reform Act of 1989 (5 U.S.C. 5318 note), no adjustment under section 5303 of title 5, United States Code, shall be considered to have taken effect in fiscal year 1996 in the rates of basic pay for the statutory pay systems." (https://www.govinfo.gov/content/pkg/PLAW-104publ52/html/PLAW-104publ52.htm)
    - Pub. L. 104-208, § 637, 110 Stat. 3009-364: the same sentence for fiscal year 1997. (https://www.govinfo.gov/content/pkg/PLAW-104publ208/html/PLAW-104publ208.htm)
  - For the 1997 open enrollment: Pub. L. 105-61, § 642(c)(3), 111 Stat. 1319: the regulations shall "provide for treatment of such an election similar to the applicable provisions of title III of the Federal Employees' Retirement System Act of 1986 (Public Law 99-335; 100 Stat. 599 et seq.)". Pub. L. 105-66, § 348, amended § 642(b) and (c)(1) and left (c)(3) alone.
  - For the figures: the pay sections for fiscal years 1999 to 2006, 2008 and 2009 (Pub. L. 105-277, § 647; 106-58, § 646; 106-554, § 140; 107-67, § 646; 108-7, § 637; 108-199, § 640; 108-447, § 640; 109-115, § 843; 110-161, § 740; 110-329, § 142, which 111-8, § 738(a), extends in coverage) each set one figure "under sections 5303 and 5304"; those for 1995, 2010, 2019 and 2020 (Pub. L. 103-329, § 630(a)(1); 111-117, § 744; 116-6, § 748; 116-93, § 748) set a figure under section 5303. The Act for 1991 and the Acts behind the 1992, 1993 and 2011 to 2013 entries were not read; those years rest on the notes.
- **Quotations:** every `-- src:N | …` line is a slice of line N of that file, and `@ref` locators name the lines they rest on.
  The file renders `[Table]` blocks and loose text in its own way (its header says how); none of the four provisions encoded has a table, and the one in 8415(k)(3) (lines 16513 to 16520) is not encoded.

## Seat

The seat is **the individual to whom the law is applied**, in four situations, one for each provision:

- an employee under a statutory pay system, asking "By what percentage must my rates of basic pay rise in January?" (5303(a));
- an employee, asking "How much annual leave do I accrue for this pay period?", "… in a leave year of N full biweekly pay periods?" and "How many years of service are credited to me?" (6303(a));
- a retiring employee, asking "What is my basic annuity?" (8415(a));
- a United States Commissioner, asking "Am I an employee for this subchapter under (E)?" (8331(1)(E)).

There is no seat for the Office of Personnel Management, the Bureau of Labor Statistics, the President or an agency: their side appears only as what it means for the person (the President's plan under 5303(b) is an input that makes the function refuse).
`t5-seat.l4` is the seat layer (six questions, each with `@export` and `@desc`, grouped under `§` headings in the order of the provisions), and `t5-cases-seat.l4` holds worked cases for every question.
There is no second seat layer, so there are no mirror cases.
No regulative rule (`PARTY … MUST …`) is encoded: every provision here gives an amount or a status and imposes no duty on a named party.

## What is encoded and what is not

Four units, each its own module after the shared nouns module `t5-nouns.l4`, with a test file each:

| Unit | Module | Tests |
|---|---|---|
| 5303(a), the annual adjustment | `t5-s5303a.l4` | `t5-tests-s5303a.l4` |
| 6303(a), annual leave accrual | `t5-s6303a.l4` | `t5-tests-s6303a.l4` |
| 8415(a), the basic FERS annuity | `t5-s8415a.l4` | `t5-tests-s8415a.l4` |
| 8331(1)(E), a United States Commissioner | `t5-s8331e.l4` | `t5-tests-s8331e.l4` |

`t5-seat.l4` imports the five modules and builds their records from plain inputs.
`t5-test-independent.l4` is the independent test author's file, and `t5-cases-seat.l4` holds worked cases for the seat (section "Independent tests" below).
Each module has two kinds of function.
The first kind is a pure calculation on `NUMBER`, `BOOLEAN`, records and enumerations.
The last function of each module (the last two, in the 8415 module) adds the refusals and calls the first kind.
This split was forced by the build the proofs were first written with, `unstable-20261218-06ddf83`, which read neither `REFUSE` nor `STRING`, `LIST` or `MAYBE`, so that a rule to be proved could not contain a refusal; it is kept, and finding 12 says what a newer build does with a refusal.

- **5303(a):** the percentage by which the rates of basic pay rise in January of year Y.
  It refuses for the Januaries the notes take out of the formula (finding 18): every January before 1992, 1992 to 1995, 1999 to 2006, 2008 to 2013, 2019 and 2020.
  Inputs: the two ECI index levels (a record carrying the calendar year of each base quarter), whether a plan under 5303(b) is in effect, and the two readings of the text, each with three values (F1, F2).
  Not encoded: the effective date of the increase, 5303(b) as machinery, 5303(c) to (g).
- **6303(a):** the days of annual leave for one full biweekly pay period, and for N such periods (a whole leave year, or a count that stops short of the year's last period: F24), and the years of service that count.
  Not encoded: 6303(b) to (f), and what makes service creditable under 8332 (an input).
- **8415(a):** 1 percent of average pay times total service, in dollars a year.
  The person states the facts that the subsections (b) to (n) turn on (27 inputs: years of Member or Congressional service, age at separation, months of credit, the customs and border protection officer's election under § 535(e)(3), which bears on (i), and so on), and four more that rest on the notes: an election out of the Civil Service Retirement System (three inputs), and whether an officer was serving on the effective date (one).
  The function says which of them, if any, takes the annuity away from (a), and refuses, naming it and what it provides; where one sends the annuity back to (a) (a Member with 4 years of Member service, under (b)), it answers.
  Not encoded: what any of (b) to (n) provides.
- **8331(1)(E):** whether a Commissioner whose pay in each of three consecutive calendar years is given is an employee under (E).
  Not encoded: the other paragraphs of 8331(1); its clauses (i) to (xii) are one input.

## Coverage table

Every provision named in the brief, and every provision they refer to, has a row.
Dispositions: `encoded` (a rule, a leaf or an input in the L4), `inert` (quoted, not operative here: headings, source credits, evidence rules), `out-of-scope` (with the reason), `deferred` (none).
`In` names the construct that carries the row.
A row marked `assumed` is a choice made by this encoding, not ruled.
Rows 52 to 64 are `encoded` for the condition that brings a subsection in and the refusal that names it; what each provides is not encoded, which the brief forbids.

| # | Provision | What it says, in brief | Lines | Disposition | In |
|---|---|---|---|---|---|
| 1 | 5303, heading | "Annual adjustments to pay schedules" | 7432 | inert | the heading |
| 2 | 5303(a), "Effective as of the first day of the first applicable pay period beginning on or after January 1 of each calendar year" | when the increase takes effect | 7433 | out-of-scope: the question is the percentage; pay-period calendars are not facts the person gives here | |
| 3 | 5303(a), "the rates of basic pay for each statutory pay system shall be increased by the percentage" | the rule | 7433 | encoded | `5303(a) the percentage by which my rates of basic pay rise` |
| 4 | 5303(a), "(rounded to the nearest one-tenth of 1 percent)" | rounding | 7433 | encoded | `5303(a) rounded to the nearest one-tenth of 1 percent`; fork F1 |
| 5 | 5303(a), "one-half of 1 percentage point less than" | the 0.5 | 7433 | encoded | `5303(a) increase in the rates of basic pay, in percent` |
| 6 | 5303(a), "the percentage by which the ECI for the base quarter of the year before the preceding calendar year exceeds the ECI for the base quarter of the second year before the preceding calendar year" | the rise, and which two quarters | 7433 | encoded | `5303(a) percentage by which the later ECI exceeds the earlier`; the two year functions; fork F5 |
| 7 | 5303(a), "(if at all)" | what follows when the ECI did not rise enough | 7433 | encoded | `5303(a) increase in the rates of basic pay, in percent`; fork F2 |
| 8 | 5303(b), opening | the President's alternative plan | 7434 | out-of-scope: machinery | |
| 9 | 5303(b)(1), lead-in | the President may consider the (a) adjustment inappropriate | 7435 | out-of-scope: machinery; the fact that a plan is in effect is an input | |
| 10 | 5303(b)(1)(A) | plan to Congress before September 1 | 7436 | out-of-scope: machinery | |
| 11 | 5303(b)(1)(B) | pay adjusted "in accordance with such plan" | 7437 | encoded (the gate only) | the input `a plan under subsection (b) is in effect for the year`, and the refusal |
| 12 | 5303(b)(2) | economic measures the President considers | 7438 | out-of-scope: machinery | |
| 13 | 5303(b)(3) | impact report | 7439 | out-of-scope: machinery | |
| 14 | 5303(c) | rates take effect, printed in the Federal Register | 7440 to 7442 | out-of-scope: brief | |
| 15 | 5303(d) | not an equivalent increase under section 5335 | 7443 | out-of-scope: brief | |
| 16 | 5303(e) | other authority to fix pay | 7444 | out-of-scope: brief | |
| 17 | 5303(f) | cap at level V of the Executive Schedule | 7445 | out-of-scope: brief; a person at the cap is not told so | |
| 18 | 5303(g) | conversion rules | 7446 | out-of-scope: brief | |
| 19 | 5303, source credit | | 7447 | inert | |
| 20 | 5302(1), "statutory pay system" | General Schedule, Foreign Service, Veterans Health Administration pay systems | 7418 to 7421 | out-of-scope: the seat is an employee under one; no input asks | |
| 21 | 5302(2), "ECI" | the Employment Cost Index (wages and salaries, private industry workers) published quarterly by the Bureau of Labor Statistics | 7422 | encoded | the input `ECI index level`, named in the `@desc` |
| 22 | 5302(3), "base quarter" | the 3-month period ending September 30 of the year | 7423 | encoded | the field `calendar year of the base quarter` |
| 23 | 6303, heading | "Annual leave; accrual" | 11414 | inert | the heading |
| 24 | 6303(a), lead-in | an employee is entitled to annual leave with pay which accrues as follows | 11415 | encoded | the individual's functions |
| 25 | 6303(a)(1) | one-half day per full biweekly pay period, under 3 years | 11416 | encoded | `6303(a)(1) an employee with less than 3 years of service`, and the rate |
| 26 | 6303(a)(2), "three-fourths day for each full biweekly pay period" | 3 but less than 15 years | 11417 | encoded | `6303(a)(2) an employee with 3 but less than 15 years of service`, and the rate |
| 27 | 6303(a)(2), "except that the accrual for the last full biweekly pay period in the year is one and one-fourth days" | | 11417 | encoded | `6303(a) days of annual leave for one full biweekly pay period`; the leave-year total |
| 28 | 6303(a)(3) | one day per full biweekly pay period, 15 or more years | 11418 | encoded | `6303(a)(3) an employee with 15 or more years of service`, and the rate |
| 29 | 6303(a), "an employee is entitled to credit for all service of a type that would be creditable under section 8332 … and for all service which is creditable by virtue of subsection (e)" | which service counts | 11419 | encoded as inputs | the two year fields of `Service history for annual leave` |
| 30 | 6303(a), "However, an employee who is a retired member of a uniformed service as defined by section 3501 … only if" | the limit on active military service | 11419 | encoded | `6303(a) years of active military service credited` |
| 31 | 6303(a)(A) | retirement based on disability | 11420 | encoded | `6303(a)(A) the retirement was based on disability` |
| 32 | 6303(a)(A)(i) | disability from armed conflict | 11421 | encoded | one input |
| 33 | 6303(a)(A)(ii) | disability from an instrumentality of war | 11422 | encoded | one input |
| 34 | 6303(a)(B) | that service in a war, or in a campaign or expedition with a badge | 11423 | encoded | the input `years of that service performed in the armed forces during a war, or …`; fork F10 |
| 35 | 6303(a)(C) | employed on November 30, 1964 and no break of more than 30 days since | 11424 | encoded | `6303(a)(C) employed on November 30, 1964 and continuously since` |
| 36 | 6303(a), "The determination of years of service may be made on the basis of an affidavit of the employee." | evidence | 11425 | inert | |
| 37 | 6303(a), "Leave provided by this subchapter accrues to an employee who is not paid on the basis of biweekly pay periods on the same basis as it would accrue if the employee were paid on the basis of biweekly pay periods." | | 11425 | inert: the person counts the periods the sentence calls corresponding | |
| 38 | 6303(b) | employment limited to less than 90 days: entitled only after 90 days | 11426 | out-of-scope: brief (finding 6) | |
| 39 | 6303(c) | a change in the rate of accrual takes effect the pay period after the period of service is completed | 11427 | out-of-scope: brief; years of service are taken as the same throughout the leave year (fork F13) | |
| 40 | 6303(d) | travel time and awaiting transportation | 11428 to 11432 | out-of-scope: brief | |
| 41 | 6303(e)(1) to (3) | credit for prior service in a related position, by OPM regulation | 11433 to 11442 | out-of-scope: the years credited are an input | |
| 42 | 6303(f) | 1 day per full biweekly pay period for positions subject to section 5376 or 5383 | 11443 to 11445 | out-of-scope: brief (finding 6) | |
| 43 | 6303, source credit | | 11446 | inert | |
| 44 | 8332, "creditable service" | what service is creditable | 14732 | out-of-scope: an input (the years creditable) | |
| 45 | 3501(a)(2), "a retired member of a uniformed service" | a member or former member entitled, under statute, to retired, retirement or retainer pay on account of that service | 6119 | encoded | the input `a retired member of a uniformed service as defined by section 3501` |
| 46 | 38 U.S.C. 101 and 1101, "a period of war" | named by 6303(a)(A)(ii) | not deposited | out-of-scope: not deposited; the fact is an input | |
| 47 | 6302(b), "full biweekly pay period" | an employee is deemed employed for a full period if employed on the days within it, exclusive of holidays and nonworkdays | 11406 | out-of-scope: the count of full periods is an input (finding 5) | |
| 48 | 6302(c) | a part-time employee takes the benefits of 6303 on a pro rata basis | 11407 | out-of-scope: the seat is a full-time employee (finding 5) | |
| 49 | 8415, heading | "Computation of basic annuity" | 16479 | inert | the heading |
| 50 | 8415(a), "Except as otherwise provided in this section" | | 16480 | encoded | `8415 the provision other than subsection (a) that takes over`, and the refusal |
| 51 | 8415(a), "the annuity of an employee retiring under this subchapter is 1 percent of that individual's average pay multiplied by such individual's total service" | the rule | 16480 | encoded | `8415(a) annuity in dollars a year` |
| 52 | 8415(b) | a Member: 1.7 percent of average pay for up to 20 years of Member or Congressional service, with at least 5; otherwise "computed under subsection (a)" | 16481 | encoded: the condition (a Member, at least 5 years, not a revised annuity employee) and the refusal; what it provides is out-of-scope (brief) | `8415(b) takes the annuity away from subsection (a)` |
| 53 | 8415(c) | a Congressional employee: the same | 16482 | encoded: the same, for a Congressional employee | `8415(c) takes the annuity away from subsection (a)` |
| 54 | 8415(d) | a revised annuity employee described in (b) or (c) is computed as under (a) | 16483 | encoded: a fact that keeps (b) and (c) from taking over | the field `a revised annuity employee or a further revised annuity employee` |
| 55 | 8415(e) | retiring under 8412(d)(1) or (e), or 8425(a) to (c): 1.7 percent up to 20 years, 1 percent above | 16484 to 16486 | encoded: the condition and the refusal; what it provides is out-of-scope (brief) | `8415(e) takes the annuity away from subsection (a)` |
| 56 | 8415(f) | an air traffic controller retiring under 8412(a): 1.7 percent for the service as one, from 5 years of it | 16487 to 16491 | encoded: the condition (at least 5 years) and the refusal | `8415(f) takes the annuity away from subsection (a)` |
| 57 | 8415(g) | service performed on a part-time basis: average pay at full-time rates, the benefit multiplied by a fraction | 16492 to 16496 | encoded: the condition and the refusal | `8415(g) takes the annuity away from subsection (a)` |
| 58 | 8415(h) | retiring under 8412(g) or 8413(b): reduced by five-twelfths of 1 percent for each full month before age 62, unless (h)(2)(A) exempts | 16497 to 16501 | encoded: the condition (one full month, no exemption) and the refusal | `8415(h) takes the annuity away from subsection (a)` |
| 59 | 8415(i) | at least 62 and 20 years of service, retiring entitled under 8412, in none of the categories (i) excludes: 1.1 percent, not 1 percent | 16502 to 16507 | encoded: the condition (age, service, exclusions) and the refusal (finding 9) | `8415(i) takes the annuity away from subsection (a)` |
| 60 | 8415(j) | a Member who served in a reduced-pay executive branch position | 16508 | encoded: the condition and the refusal | `8415(j) takes the annuity away from subsection (a)` |
| 61 | 8415(k) | a physicians comparability allowance | 16509 to 16523 | encoded: the condition and the refusal | `8415(k) takes the annuity away from subsection (a)` |
| 62 | 8415(l) | service credited under 8411(b)(6) | 16524 to 16527 | encoded: the condition and the refusal | `8415(l) takes the annuity away from subsection (a)` |
| 63 | 8415(m) | days of unused sick leave are part of total service, on an immediate annuity | 16528 to 16534 | encoded: the condition and the refusal (finding 9) | `8415(m) takes the annuity away from subsection (a)` |
| 64 | 8415(n) | credit under 8411(d) while receiving benefits under chapter 81: 1 percentage point more, from 2 months | 16535 | encoded: the condition (2 months) and the refusal | `8415(n) takes the annuity away from subsection (a)` |
| 65 | 8415, source credit | | 16536 | inert | |
| 66 | the sections 8415(b) to (n) cite (8412, 8413, 8425, 2109, 8411(b)(6), 8411(d), 8422(g), 8331(3)(H), chapter 81) | | various | out-of-scope: the section numbers that (b) to (n) cite appear in the names of the inputs and nowhere else | |
| 67 | 8401(3), "average pay" | the largest annual rate resulting from averaging an employee's or Member's rates of basic pay over any 3 consecutive years of service | 16044 | out-of-scope: an input | `average pay in dollars a year` |
| 68 | 8411(a)(1), total service | the full years and twelfth parts thereof, excluding the fractional part of a month | 16197 | encoded | `Total service`, `8411(a)(1) total service in years` |
| 69 | 8331, heading | "Definitions" | 14622 | inert | |
| 70 | 8331(1), lead-in | "employee" means | 14623 to 14624 | inert | |
| 71 | 8331(1)(A) | an employee as defined by section 2105 | 14625 | out-of-scope: brief | |
| 72 | 8331(1)(B) | the Architect of the Capitol, its employees, Botanic Garden employees | 14626 | out-of-scope: brief | |
| 73 | 8331(1)(C) | a Congressional employee who gives notice | 14627 | out-of-scope: brief | |
| 74 | 8331(1)(D) | a temporary Congressional employee appointed at an annual rate of pay, who gives notice | 14628 | out-of-scope: brief | |
| 75 | 8331(1)(E), "a United States Commissioner" | the person | 14629 | out-of-scope: the seat is a Commissioner, so no input asks | |
| 76 | 8331(1)(E), "whose total pay for services performed as Commissioner is not less than $3,000" | the pay test | 14629 | encoded | `8331(1)(E) the total pay is not less than $3,000` |
| 77 | 8331(1)(E), "in each of the last 3 consecutive calendar years" | the three years | 14629 | encoded | the record `Commissioner's pay in the last 3 calendar years`; forks F19 and F21 |
| 78 | 8331(1)(E), "ending after December 31, 1954" | the cut-off | 14629 | encoded | `8331(1)(E) the last 3 consecutive calendar years end after December 31, 1954`; fork F20 |
| 79 | 8331(1)(F) | an individual employed by a county committee under section 590h(b) of title 16 | 14630 | out-of-scope: brief | |
| 80 | 8331(1)(G) | an individual first employed by the government of the District of Columbia before October 1, 1987 | 14631 | out-of-scope: brief | |
| 81 | 8331(1)(H) | an individual employed by Gallaudet College | 14632 | out-of-scope: brief | |
| 82 | 8331(1)(I) | office staff of a former President | 14633 | out-of-scope: brief | |
| 83 | 8331(1)(J) | an alien employed by a foreign government during an interruption of relations | 14634 | out-of-scope: brief | |
| 84 | 8331(1)(K) | office staff of a former President or Vice President under the Presidential Transition Act | 14635 | out-of-scope: brief | |
| 85 | 8331(1)(L) | an employee described in section 2105(c) who made an election under 8347(q)(1) | 14636 | out-of-scope: brief | |
| 86 | 8331(1), "but does not include" | the exclusions | 14637 | encoded | the input `one of the clauses (i) to (xii) of paragraph (1) applies to me` |
| 87 | 8331(1)(i) to (xii) | twelve exclusions (judges, employees under another retirement system, FERS employees, and others) | 14638 to 14649 | out-of-scope: brief; none is encoded, the person says whether one applies | |
| 88 | 8331(1), closing sentence on teachers | a teacher in the recess period between two school years | 14650 | out-of-scope: brief | |
| 89 | 8332(i), Commissioner service credit | an individual who qualifies under 8331(1)(E) is credited for service as a Commissioner | 14789 | out-of-scope: it refers to (E); (E) does not refer to it | |
| 90 | 8401(11)(A), chapter 84 "employee" | refers to subparagraph (E) of 8331(1) | 16056 | out-of-scope: it refers to (E); (E) does not refer to it | |
| 91 | 8461, "Authority of the Office of Personnel Management" | the whole section: (a) to (n) | 17723 to 17769 | out-of-scope: it does not bear on 8331(1)(E) (finding 1) | |
| 92 | 8463, "Rate of benefits" | each annuity is stated as an annual amount, one-twelfth of which, rounded to the next lower dollar, is the monthly rate | 17813 to 17814 | encoded | `8463 the monthly rate in dollars`; settles F16 and part of F17 |
| 93 | 5303, statutory notes (omitted from the section text): the 1990 Act's effective date; the appropriations Acts' percentages; Pub. L. 101-509, § 633(a)(1); Pub. L. 103-123, § 517B; Pub. L. 111-242, § 147(b) | the Januaries for which subsection (a) as it stands does not give the adjustment | usc05-notes 14 to 118, 475 | encoded | the year refusals of `5303(a) the percentage by which my rates of basic pay rise`; fork F26 |
| 94 | 8331 note: Pub. L. 99-335, § 302(a), elections under § 301, made or deemed (Pub. L. 106-265, §§ 2131 and 2132; Pub. L. 106-168, § 202(c)) | the annuity of an elector: a sum of a CSRS and a FERS benefit | usc05-notes 271 to 324, 587 to 726 | encoded | `302(a) the annuity of an electing person is the sum of two benefits`, `302(a)(12) the electing person was a reemployed annuitant whose annuity continued`, the description of the election input |
| 95 | 8331 note: Pub. L. 105-61, § 642, the 1997 open enrollment | a later election out of the Civil Service Retirement System, treated like one under § 301 | usc05-notes 373 | encoded | the same two functions as row 94; fork F27 |
| 96 | 3307 note: Pub. L. 110-161, § 535(e)(2)(C) and (3) | the incumbent customs and border protection officer's minimum annuity, and the election to be treated as before | usc05-notes 196 to 212 | encoded | `535(e)(2)(C) the minimum annuity of an incumbent customs and border protection officer applies`, the exclusion in `8415(i) takes the annuity away from subsection (a)`; fork F28 |

**Row counts by disposition (counted by script on this table):** see "What the checks print", below.

## Fork register

Each row is a reading the text leaves open.
Where the reading is an input, the column "Input" names it, and every test file tests every value.
"Taken" is the value that the brief's expected answers presuppose, or the one this encoding would choose where the brief is silent.

| # | Unit | The question | Taken, and the other reading | Text | Input | Tested |
|---|---|---|---|---|---|---|
| F1 | 5303(a) | How a tie at the rounding step goes ("rounded to the nearest one-tenth") | Three values, all inputs (decided by Claude 2026-12-17, pending Meng's review, as to which three). `to the greater tenth` (3.25 gives 3.3; for a negative tie toward zero: -0.15 gives -0.1). `to the even tenth` (3.25 gives 3.2, and -0.15 gives -0.2), which is what L4's `ROUND` does. `away from zero` (3.25 gives 3.3, and -0.15 gives -0.2); it is the first on a positive tie and differs from it only on a negative one | line 7433 says "rounded to the nearest one-tenth of 1 percent" and nothing about a tie | `the way a tie at the rounding step goes` | tests, every value at 3.75, 4.05, 0.55, 0.15, and ties of -0.15, -0.25, -0.35, -0.45 |
| F2 | 5303(a) | What "(if at all)" means where the ECI rose by less than half a point, or fell | Three values, all inputs (decided by Claude 2026-12-17, pending Meng's review, as to which three). `no negative adjustment`: no increase, so 0. `a negative adjustment`: the rise less 0.5 rounded, so 0.3 percent gives -0.2 and a fall of 1 percent gives -1.5. `a fall counts as a rise of zero`: as the second where the ECI rose, but any fall is taken as no rise, so gives -0.5 | "(if at all)" follows "the percentage by which the ECI … exceeds the ECI …" (line 7433) | `the meaning of "(if at all)"` | tests, every value, for rises of 4, 0.5, 0.55, 0.3, 0.15, 0.45 and 0, and falls of 1, 0.5, 0.01 and 50 |
| F3 | 5303(a) | The order of the steps | The text's: the percentage by which the ECI rose, less 0.5, then rounded. The other order (round the rise, then take off 0.5) gives the same answer where a tie goes up and a different one where a tie goes to the even tenth: 3.75 gives 3.2 in the text's order and 3.3 in the other | "the percentage (rounded …) equal to one-half of 1 percentage point less than the percentage by which …" (line 7433) | not an input | tests, "The order of the steps matters only for a tie that goes to the even tenth" |
| F4 | 5303(a) | The percentage is taken from the index levels as given, unrounded | The text names the ECI for two base quarters, so the percentage is worked out from the two levels. It says nothing about rounding the levels or a published percentage change; this encoding does neither | line 7433 | not an input | the tests' use of 207.5 over 200 and of 100.15 over 100 |
| F5 | 5303(a) | Which two years | For January of Y, "the preceding calendar year" is Y-1, so "the year before the preceding calendar year" is Y-2 (the later quarter) and "the second year before" it is Y-3 (the earlier). The base quarter of a year ends on September 30 of that year (5302(3)). The module's function refuses readings for other years; the seat builds both readings' years from the year of the adjustment, so through the seat that refusal cannot fire (finding 14) | lines 7433 and 7423 | the record field `calendar year of the base quarter` | tests, for 2030 and 2031, and three wrong-year cases and three cases of a level that is not an index level |
| F6 | 5303(a) | A plan under 5303(b) | Whether one is in effect is a fact the person states; where it is, the function refuses: the plan, not (a), sets the rate | line 7437 | `a plan under subsection (b) is in effect for the year` | tests, both values |
| F7 | 6303(a) | A leave year of 27 full biweekly pay periods | The text gives a rate for each pay period and no annual figure, so the year is the sum: 13.5, 20.75 and 27 days. It is not capped at the 26-period totals of 13, 20 and 26 | lines 11416 to 11418 | fixed reading (the count of periods is the input, the reading is not: F24, F25) | tests, 25, 26, 27 periods |
| F8 | 6303(a) | A pay period that is not full | The text speaks only of "each full biweekly pay period", so a pay period that is not full accrues nothing under (a); the input is a count of full periods, and 6302(b) says when a period is full (finding 5) | lines 11416 to 11418, 11406 | the count | not tested: it is a reading of the input |
| F9 | 6303(a) | Whole or fractional years of service | Years may be fractions. Every threshold in the text (3 and 15) is a whole number, so the choice cannot change which paragraph applies | lines 11416 to 11418 | `years of service credited` | tests at 2.99, 35/12, 3, 14.99, 179/12, 15 |
| F10 | 6303(a)(B) | "that service": all the active military service, or only the part in a war or campaign | Only the part that meets (B) counts under (B) alone; (A) and (C) open all of it. The other reading (any qualifying service opens all of it) is not encoded: it would make the "years of that service" input a yes or no | line 11419 and 11423 | fixed reading (the years are the input, the reading is not) | tests |
| F11 | 6303(a)(B) | "in a war, or in a campaign or expedition for which a campaign badge has been authorized": one number or two | One number: the two alternatives overlap in time, and two counts would invite counting a year twice. The name keeps the text's " or " for that reason | line 11423 | the same | not tested |
| F12 | 6303(a)(C) | "on November 30, 1964, he was employed … and thereafter … without a break in service of more than 30 days" | Whether he was employed that day is a yes or no, and the longest break since is a number of days: a break of 30 days is not "more than 30 days", and one of 31 is. No `DATE` is used | line 11424 | two fields of `Service history for annual leave` | tests at 29, 30, 31 days |
| F13 | 6303(a) | A change of band during the leave year | The years of service are one number for the whole year. 6303(c) says when a change takes effect and is not encoded | lines 11416 to 11418, 11427 | not an input | not tested |
| F14 | 6303(a) | "the year" in "the last full biweekly pay period in the year" | Taken as the leave year, as the brief puts it. The text says "the year" and 6303 does not define it | line 11417 | not an input | not tested |
| F15 | 8415(a) | How total service is counted in years and months | As 8411(a)(1) says: the full years and twelfth parts of a year, with the fractional part of a month left out. The input is a whole number of full years and a number of further months, from 0 up to but not including 12, and a fraction of a month in that number is dropped | line 16197 | `Total service` | tests at 20 y 6 m, 20 y 6.9 m, 20 y 11 m, 20 y 11.99 m |
| F16 | 8415(a) | The unit of the annuity | Dollars a year. Settled by the text: 8463 says "Each annuity payable from the Fund is stated as an annual amount, one-twelfth of which, rounded to the next lower dollar, constitutes the monthly rate" (line 17814), and average pay is "the largest annual rate" (8401(3), line 16044). The monthly rate on $20,500 is $1,708 (`8463 the monthly rate in dollars`) | lines 17813 to 17814, 16044 | not an input | tests |
| F17 | 8415(a) | Rounding of dollars | None in the annual amount, which agrees with 8463: the next lower dollar is taken only of the monthly rate. Whether another provision rounds the annuity further was not read | lines 16480, 17814 | not an input | tests at 100,000 times 251/12 years, and the monthly rate at 11.99, 12, 20,507.99, 20,508 |
| F18 | 8415(a) | Which other provision applies, and what it does to the answer | The person states the facts, and the function decides (decided by Claude 2026-12-17, pending Meng's review; an earlier version asked the person to name the subsection, and refused where the subsection sent the annuity back to (a)). (b) and (c) take over at 5 years of service as a Member or Congressional employee, for one who is not a revised annuity employee ((d) sends such a person back to (a)). (f) at 5 years of service as an air traffic controller or supervisor, for one retiring under 8412(a). (h) when the annuity begins at least one full month before the 62nd anniversary and (h)(2)(A) does not exempt. (i) at 62 years of age and 20 years of total service, retiring entitled under 8412, in none of the eight categories it excludes. (n) at 2 months of credit. (e), (g), (j), (k), (l) on the fact alone, and (m) on an immediate annuity with some unused sick leave. Where one takes over the function refuses, naming it and saying what it provides, though for (g), (k) and (m), which change what average pay or total service means, and for (g)(1)(B), which also scales the benefit, nothing is computed; where more than one does, the first in the order of the section | lines 16480 to 16535 | the 27 fields, of the record `Facts bearing on section 8415 other than subsection (a)`, that bear on (b) to (n): 26 about the subsections and the officer's election under § 535(e)(3), which bears on (i) | tests, every subsection at, below and above its threshold, and each of the eight exclusions of (i) alone |
| F19 | 8331(1)(E) | What "the last 3 consecutive calendar years" are last before | The text does not say. An input, `the last of the 3 calendar years` (for example the year the Commissioner's service ended, or the latest completed year when the question is asked) | line 14629 | the record field | tests, anchors 1953 to 1960 |
| F20 | 8331(1)(E) | "ending after December 31, 1954": of each of the 3 years, or of the period | An input. TRUE (the brief's expected answers): each year must end after that day, so the first of the three must be 1955 or later. FALSE: the period must end after it, which only the last year decides, so 1954 to 1956 would qualify | line 14629 | `ending after December 31, 1954 is tested on each of the 3 calendar years` | tests, both values at anchors 1953 to 1957 |
| F21 | 8331(1)(E) | A calendar year as a number, not a date | The text's unit is the calendar year, and the brief asks for that year as an input: a whole number such as 1957. A calendar year ends on December 31 of its number, so it ends after December 31, 1954 when the number is above 1954. The common brief says not to rewrite a date as a number to get a proof; this is a year, not a date, and obligation 4 is stated over that number. `t5-tests-s8331e.l4` checks the number against `DATE_FROM_DMY 31 12 N` for 1953 to 1958 | line 14629 | fixed reading, not an input | tests |
| F22 | 8331(1)(E) | "total pay for services performed as Commissioner" | Pay for services as Commissioner only, in dollars and cents; pay for another capacity is not counted. $3,000 exactly is "not less than $3,000" | line 14629 | three fields | tests at 2,999.99, 3,000, 3,000.01 in each year |
| F24 | 6303(a)(2) | Which period gets the one and one-fourth days | The text gives it to "the last full biweekly pay period in the year", not to whichever period is the employee's last. So the N periods counted include it or not, and the person says which (`the pay periods counted include the last full biweekly pay period in the year`): TRUE for a whole year, or for a count that ends with the year's last (the N-th gets 1.25 days at 3 but less than 15 years); FALSE for periods that stop short of it (10 periods at 3 but less than 15 years give 7.5, not 8). An earlier version always gave the N-th period the 1.25 days, so a count of 10 periods gave 8 (a review finding) | line 11417 | `the pay periods counted include the last full biweekly pay period in the year` | tests, both values, at N of 0, 1, 10, 26 and 27 |
| F25 | 6303(a) | How many full biweekly pay periods | The text states no number of pay periods in a year. The individual's function takes a whole number from 0 to 27 and refuses another, taking a leave year to have at most 27 (the brief names 26 and 27) | lines 11416 to 11418 | `the number of full biweekly pay periods counted` | tests at 0, 27, 28, 40, -1, 26.5 |
| F26 | 5303(a), notes | What "made no adjustment" means for fiscal years 1994, 1996 and 1997 | The Acts say different things, so they are treated differently (decided by Claude 2026-12-17, pending Meng's review). 1994 is refused: the adjustment "shall not be made". 1996 and 1997 are answered by the formula, or refused where a plan is in effect: those Acts deem no adjustment only for pay that the Ethics Reform Act ties to it. The other reading takes the note's three words alike | usc05-notes lines 108, 109 and 111; the Acts quoted above | fixed reading | tests |
| F27 | 8415(a), notes | How the annuity of a person who elected FERS in the 1997 open enrollment is computed | Like an election under § 301, with the same 5-year test and the same rule for a reemployed annuitant: § 642(c)(3) directs the regulations to treat it similarly to title III (decided by Claude 2026-12-17, pending Meng's review). The other reading refuses every such person, because "similar" treatment is left to regulations that were not read (5 CFR part 846) | the Act, quoted above; usc05-notes line 373 | `how I came under chapter 84 from the Civil Service Retirement System` | tests |
| F28 | 8415(a), notes | Whether the minimum annuity of 535(e)(2)(C) reaches an incumbent who elected to be treated as if the amendments had not been enacted | It does not (decided by Claude 2026-12-17, pending Meng's review): the election is "for all purposes", and the rule speaks of service rendered as a customs and border protection officer, a term those amendments brought in. The other reading gives the minimum to every officer serving on the effective date | usc05-notes lines 202 and 212 | `I am an incumbent customs and border protection officer who elected under section 535(e)(3) ...` | tests |
| F23 | 8331(1) | The exclusions "but does not include" (i) to (xii) | One input says whether any clause applies; when one does, the person is not an employee. The seat's question is "under (E)", and a person who is an employee under another paragraph is not asked | lines 14637 to 14649 | `one of the clauses (i) to (xii) of paragraph (1) applies to me` | tests |

Which forks are inputs, and which are fixed readings (three values for F1, F2 and F25's range are marked above as decided by Claude 2026-12-17, pending Meng's review, as are F18 and F24):

- **Reading inputs, every value tested:** F1 (the tie, three values), F2 (`(if at all)`, three values), F20 (`ending after December 31, 1954`, two values).
- **Other inputs that answer the fork, tested at several values:** F19 (the last of the 3 years, 1953 to 1960), F6 (a plan under (b): both values), F18 (the 27 facts: every subsection at, below and above its threshold), F23 (a clause of (i) to (xii) applies: both values), F24 (the last period: both values), F25 (the number of periods, 0 to 27).
- **Fixed readings, not inputs:** F3, F4, F5, F7 (the count of periods is the input, the reading is not), F8, F9, F10, F11, F13, F14, F15, F16, F17, F21, F22, F26, F28.
  F27 is a fixed refusal behind an input.
  F12 is a fixed reading whose facts are two inputs, tested at 29, 30 and 31 days.
  Where the reading matters, a test shows what the other reading would have given (F3), or the register names it and nothing tests it (F10).

## Answer tables

**5303(a), January 2030** (the later ECI level over the earlier, which is 100; the columns are F1 and F2; "up" is `to the greater tenth`, "even" is `to the even tenth`, "neg" is `a negative adjustment`, "none" is `no negative adjustment`):

| Rise | Less 0.5 | up, none | even, none | up, neg | even, neg |
|---|---|---|---|---|---|
| 4.0 percent | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 |
| 3.75 percent | 3.25 (a tie) | 3.3 | 3.2 | 3.3 | 3.2 |
| 0.55 percent | 0.05 (a tie) | 0.1 | 0.0 | 0.1 | 0.0 |
| 0.5 percent | 0.0 | 0 | 0 | 0 | 0 |
| 0.3 percent | -0.2 | 0 | 0 | -0.2 | -0.2 |
| 0.35 percent | -0.15 (a tie) | 0 | 0 | -0.1 | -0.2 |
| 0.15 percent | -0.35 (a tie) | 0 | 0 | -0.3 | -0.4 |
| a fall of 1 percent | -1.5 | 0 | 0 | -1.5 | -1.5 |

The two further values (decided by Claude 2026-12-17, pending Meng's review): a tie `away from zero` agrees with "up" on a positive tie and goes to the lesser tenth on a negative one (-0.15 gives -0.2, -0.35 gives -0.4, -0.25 gives -0.3, -0.45 gives -0.5); and `a fall counts as a rise of zero` agrees with "neg" where the ECI rose and gives -0.5 for any fall (a fall of 1 percent gives -0.5, and so does no change).

**6303(a), days of annual leave** (hand-worked: 26 periods is 26 times 1/2, 25 times 3/4 plus 5/4, and 26 times 1):

| Years of service | One period | The last period of the year | 26 periods | 27 periods |
|---|---|---|---|---|
| under 3 (2.99) | 0.5 | 0.5 | 13 | 13.5 |
| 3 up to under 15 (3, 14.99) | 0.75 | 1.25 | 20 | 20.75 |
| 15 or more (15) | 1 | 1 | 26 | 27 |

The 26 and 27 periods are whole leave years, which include the last full biweekly pay period.
Ten periods that stop short of the year's last (F24): 5, 7.5 and 10 days for the three bands (2.99, 3 and 15 years); ten that end with it: 5, 8 and 10.
The last period alone gives 1.25 days at 14.99 years and 1 day at 15 (finding 15).

**8415(a):** average pay $100,000 and 20 years 6 months (20.5 years), none of the subsections (b) to (n) taking over and none of the facts of the notes displacing (a) (findings 18 and 19): $1,000 times 20.5, which is **$20,500** a year, and by 8463 the monthly rate is one-twelfth of that rounded to the next lower dollar, **$1,708** (`8463 the monthly rate in dollars`, tested).
A Member with 4 years of Member service on $100,000 and 4 years: (b) computes the annuity under (a), so **$4,000**.
At 62 with 20 years of service, retiring entitled under 8412 and in none of the categories (i) excludes: (i) takes over, so the function refuses (1.1 percent would give $22,550).

**8331(1)(E):** $3,000 in each of 1955, 1956 and 1957: an employee. One year at $2,999.99: not. A three-year period that includes 1954: not (F20, taken value). $3,000 or more in 1955, 1957 and 1958 but not in 1956, with 1958 as the last year: not.

## What the text turns out to say

1. **The citation "5 U.S.C. § 8461 referencing § 8331(1)" does not hold** (the brief cites it as a published example, and says that it grepped 2026-12-17).
   Re-run for this encoding on 2026-12-17: `awk 'NR>=17723 && NR<=17772' usc05.txt | grep -n '8331\|3,000\|Commissioner'` printed nothing and exited 1, where 17723 is the heading of 8461 and 17772 is the heading of 8462.
   So 8461 (OPM's authority, lines 17723 to 17769) mentions neither 8331, $3,000 nor a Commissioner.
   The nearest connection runs through section 2105(c): 8461(n) (lines 17759 to 17769) concerns employees described in section 2105(c), and so does 8331(1)(L) (line 14636), whose election is under 8347(q)(1).
   That is a connection to (L), and neither mentions (E).
   The text that does refer to 8331(1)(E) is 8332(i) (line 14789, "An individual who qualifies as an employee under section 8331(1)(E) … is entitled to credit for his service as a United States Commissioner") and 8401(11)(A) (line 16056, "an individual referred to in subparagraph (A), (E), (F), (H), (I), (J), or (K) of section 8331(1)").
   Both were found by `grep -n '8331(1)' usc05.txt`; neither is encoded.
2. **Context, from the brief and not checkable here:** the office of United States Commissioner was replaced by United States magistrates under the Federal Magistrates Act of 1968.
   The deposited text shows only that 8331(25) (line 14714) defines "magistrate judge" as "an individual appointed under section 631 of title 28"; the Act of 1968 is not deposited.
   The text of (E) is encoded as it stands.
   Because, on the taken reading (F20), each of the three years must end after December 31, 1954, the earliest anchor year that can qualify is 1957.
3. **Under half-to-even rounding the order of the two steps in 5303(a) changes the answer.**
   Rounding the rise first and then taking off 0.5 gives the same answer as the text's order only where a tie goes up; where a tie goes to the even tenth, 3.75 gives 3.2 in the text's order and 3.3 the other way, because taking off 0.5 moves a tie between an even and an odd tenth (F3).
4. **"(if at all)" can make the adjustment negative.**
   Read as an instruction to make no increase, it gives 0; read as a formula, a rise of 0.3 percent gives -0.2 and a fall of 1 percent gives -1.5.
   The text says "increased by", which leans to the first reading, but nothing in 5303(a) says so (F2).
5. **"Full biweekly pay period" is defined elsewhere, and a part-time employee is pro-rated elsewhere.**
   6302(b) (line 11406) deems an employee employed for a full biweekly pay period if employed on the days within it, "exclusive of holidays and nonworkdays … which fall within his basic administrative workweek".
   6302(c) (line 11407) gives a part-time employee the benefits of 6303 "on a pro rata basis".
   Neither is encoded, so the leave functions answer for a full-time employee with a count of full periods, and a part-time employee is not told so.
6. **6303(b) and 6303(f) displace 6303(a) for some employees, and this encoding does not take them as inputs.**
   (b) (line 11426), "Notwithstanding subsection (a)", defers entitlement for an employee whose employment is limited to less than 90 days.
   (f) (lines 11443 to 11445), "Notwithstanding any other provision of this section", makes the accrual 1 day for each full biweekly pay period for a position subject to section 5376 or 5383 or an equivalent pay system.
   An employee in such a position who asks the seat's question is told 1/2 or 3/4 of a day, which is wrong.
   The brief limits the unit to 6303(a), so they are not encoded here, and the leave functions do not refuse for them.
7. **A leave year with a 27th pay period gives more than the 26-period totals** (F7): 20.75 days from 3 to under 15 years, not 20.
8. **8463 settles the unit of the annuity** (F16): "Each annuity payable from the Fund is stated as an annual amount, one-twelfth of which, rounded to the next lower dollar, constitutes the monthly rate" (line 17814).
   8415(a) does not say so, and an earlier version of this encoding took the unit from 8401(3) and said the text did not settle it.
   The annual figure here is unrounded, which agrees with 8463, and the monthly rate on $20,500 is $1,708, not $1,708.33.
9. **The brief's headline annuity holds only where no other provision takes over, and some subsections are not limited to special categories of retirees.**
   The example of $20,500 on average pay of $100,000 and 20.5 years is 1 percent times average pay times service.
   If the retiree retires entitled to an annuity under 8412, is at least 62 and has at least 20 years of service, and is in none of the categories (i) excludes, 8415(i) (lines 16503 to 16507) makes it 1.1 percent, which would give $22,550; the function refuses in that case, naming (i), and does not compute 1.1 percent.
   An officer who elected under Pub. L. 110-161, section 535(e)(3), to be treated as if the amendments had not been enacted is not excluded (finding 19).
   (i) is not drawn by category: it lists the categories it does not apply to (a Congressional employee, a military technician (dual status), a law enforcement officer, a member of the Supreme Court Police, a firefighter, a nuclear materials courier, an air traffic controller, a customs and border protection officer), and applies to an employee who retires entitled to an annuity under 8412 at 62 with 20 years and is in none of them.
   8415(m) (lines 16529 to 16534) adds to total service the days of unused sick leave, at 100 percent where the separation is after December 31, 2013 (line 16534); the function refuses for it too, saying that the total service it would multiply is not the total service given.
   (d) (line 16483) sends a revised annuity employee who is a Member or a Congressional employee back to (a), so (b) and (c) do not take over from such a person.
10. **The text has a defect at 8415(i)(2):** the source marks it "[Footnote: 1 So in original. Probably should be followed by a period.]" (line 16507).
    The list of employees to whom (i) does not apply ends there without a period, so where it ends is marked by the converter and not by the text.
11. **`BUT WITH` and a section `GIVEN` are not read by `main` (builds 109 and 116),** so the tests build every record field by field, and the proofs sit in a file `main` is never asked to read.
    Measured 2026-12-17 on both builds: `BUT WITH` stops at "unexpected WITH", and a section `GIVEN` followed by two rules stops at "unexpected GIVEN" (the same as `dialects.md`, probe 08).
12. **`l4 prove` did not read `REFUSE` on `unstable-20261218-06ddf83`; on `unstable` at c25b9c9da5 it reads one as a point at which a claim is not decided.**
    On the first build a rule with a refusal anywhere in it was "unknown (out of fragment: this kind of expression)" even for inputs that do not reach the refusal, so each unit has a pure core that is proved and a wrapper that refuses; the wrapper is tested with `#ASSERT REFUSED`.
    On the newer build, measured 2026-12-23, a claim that keeps away from the refusal is decided: further check B, which was unknown on the first build, is proved there once its months of service are whole, and without that premise it is refuted at 2.5 months, the part of a month that the function drops.
    The comments in `t5-s5303a.l4`, `t5-s6303a.l4`, `t5-s8331e.l4` and `t5-s8415a.l4` that say `l4 prove` does not read the refusals are as they were written for the first build, and are left as they are, because the `checked_with` rows in `encoding.json` record a hash of the modules.
    `l4 prove --help` on `unstable-20261218-06ddf83` says it refuses `STRING`, `LIST` and `MAYBE` by name, and that it reads `DATE`; a calendar year is a number here because the text's unit is the calendar year (F21).
13. **A subsection named for a class of person can send the annuity back to (a)** (found by the reviewer).
    8415(b) (line 16481) says the annuity of a Member "is computed under subsection (a), except that if the individual has had at least 5 years of service as a Member or Congressional employee" the 1.7 percent part applies; (c) (line 16482) is the same for a Congressional employee, (f) (line 16487) for an air traffic controller with at least 5 years, (h)(2)(A) (line 16500) exempts an employee or Member retiring under 8412(g) or 8413(b) who would meet the age and service requirements, (i)(2) (line 16507) does not apply to eight categories, and (n) (line 16535) is for "at least 2 months of credit".
    A Member with 4 years of Member service is "a Member … retiring under this subchapter" and has an annuity "computed under subsection (a)": $4,000 on $100,000 and 4 years.
    The earlier version asked the person to name the subsection and refused with a reason that contradicted (b).
    It now takes the thresholds as facts and refuses, naming the subsection, only where the subsection takes over (F18).
14. **The wrong-year refusal of 5303(a) cannot fire through the seat** (found by the reviewer).
    The seat builds both ECI records with years computed from the year of the adjustment (`t5-seat.l4`), so a person who types the levels for the wrong quarters is told a number with no warning.
    The refusal for readings of other years is in the module's function, which a caller who builds the records themselves reaches, and the tests reach it there.
    A year of the adjustment that is not a whole number is now refused at the seat.
15. **The accrual for the last full biweekly pay period falls from 1.25 days to 1 day at 15 years of service.**
    (a)(2) gives 1.25 days for the last full biweekly pay period in the year, from 3 up to 15 years; (a)(3) gives "one day for each full biweekly pay period" with no exception (lines 11417 and 11418).
    So accrual for that period falls as service rises: 1.25 at 14.99 years, 1 at 15.
    A whole year of 26 or 27 periods does not fall (20 at 14.99 years and 26 at 15), but a count of one period does, so obligation 2 is stated for 26 periods, and the proofs show it for every whole N of 2 or more (proved), and at N = 1 and for the last period alone (refuted: counterexamples y1 = 3, y2 = 15 and y1 = 14.875, y2 = 15).
16. **8415(g)(1)(B) also scales the benefit.**
    (g) (line 16495) says "the benefit so computed shall then be multiplied by a fraction equal to the ratio which the employee's actual service … bears to the total service that would be creditable … if all of the service had been performed on a full-time basis", and (g)(1)(A) takes average pay at the full-time rate.
    An earlier version said (g) changes only what the inputs mean; the refusal for (g) now says what it does.
17. **The number of pay periods in a leave year is not in the text.**
    The text states rates per full biweekly pay period; the brief names 26 and 27 periods.
    The individual's function takes a whole number from 0 to 27 (F25).

18. **The section-text deposit omits notes, and the notes change answers.**
    Before this revision the encoding gave a figure for each of the cases below, with nothing to say it was wrong.
    - **5303(a).** The formula as it stands does not give the adjustment of: every January before 1992 (the section as substituted took effect between 90 and 180 days after November 5, 1990, usc05-notes lines 14 and 19; for 1991 Congress set 4.1 percent); 1992 and 1993 (no half-point deduction, line 118); 1995, 1999 to 2006, 2008 to 2010, 2019 and 2020 (Congress set the percentage, lines 92 to 112); 1994 (the adjustment "shall not be made", F26); 2011 to 2013 (no statutory pay adjustment, line 80).
      A year the notes do not name is answered by the formula unless the person states that a plan under 5303(b) is in effect, and so are 1996 and 1997, which the note names but whose Acts do not reach statutory pay systems (F26).
    - **The figures in the notes are not all alike.** Those for 2010, 2019 and 2020 separate 5303 from the comparability payments of 5304 and 5304a; those for the other years "increased rates by" one figure.
      The Acts for 1999 to 2006, 2008 and 2009 set that figure for 5303 and 5304 together, so it includes locality pay, and the refusals say so; they compute nothing.
19. **Elections and a minimum in the notes displace 8415(a).**
    - **An election out of the Civil Service Retirement System** (note under 8331, Pub. L. 99-335, § 302(a)): a person who elected under § 301 and had 5 years or more of civilian service before the election that is not covered service gets a CSRS benefit plus a FERS benefit (lines 283 to 301); under 5 years the CSRS part is empty and 1 percent of average pay times the total creditable service gives it.
      For a person who was a reemployed annuitant when they elected, the annuity is not one computation either (§ 302(a)(12), lines 322 to 324).
      An election under the 1997 open enrollment is treated the same way (F27), and so is an election that another law deems to have been made: of FERS coverage under § 2131 of the Federal Erroneous Retirement Coverage Corrections Act, the deemed election of § 2132, or that of certain former Federal Reserve Board employees (Pub. L. 106-168, § 202(c)). The person says so through the election input, whose description names them.
      The function refuses where the sum or the reemployment rule applies.
    - **The customs and border protection officer** (note under 3307, Pub. L. 110-161, § 535(e)): (3) lets an incumbent elect to be treated as if the amendments had not been enacted, so (i) reaches such a person (line 212); (2)(C) gives an officer serving on the effective date under an earlier appointment a minimum annuity computed as under 8415(e) for service from that date (line 202), which 8415(a) alone does not give.
20. **Which Januaries are refused is the reading of one set of notes.**
    It rests on the notes at release point 119-142 and, for some years, the Acts named above; a later Act, or an Act the notes do not set out, is not caught.
21. **What the elections and the minimum change besides the annuity is not encoded:** survivor benefits, cost-of-living adjustments, sick leave and the computations of (b) to (n) for an elector (§ 302(a)(2) to (11)).

## Proofs

`proofs/t5-proofs.l4`, run on 2026-12-23 with an `l4` built from `unstable` at c25b9c9da5 (the commit of the prerelease `unstable-20261223-c25b9c9`; its `l4 --version` prints `dev`) and z3 4.16.0; it was first written and run with `unstable-20261218-06ddf83`, which gave the same verdict at every line but the last (further check B, below).
`l4 prove` exits non-zero (2) because three assertions are refuted, one of them (obligation 5) on purpose; read the verdict lines.
The verdict lines are printed under "What the checks print", below.

| Obligation | Rule proved | Verdict |
|---|---|---|
| 1 | 5303(a): when the ECI rose by zero or more, the increase is never more than the rise, under every one of the three readings of "(if at all)" and the three ways a tie goes (not stated over falls) | proved |
| 2 | 6303(a): over a leave year of 26 periods (which include the year's last), accrual never decreases as years of service increase | proved |
| 2, scope A | the same for every whole N of 2 or more periods that include the year's last | proved |
| 2, scope B | the same at N = 1 | refuted, counterexample y1 = 3, y2 = 15 (the one period is the last, which accrues 1.25 days at 14.99 years and 1 day at 15: finding 15) |
| 2, scope C | periods that do not include the year's last: monotone for every N of 0 or more | proved |
| 2, scope D | the accrual for the last full biweekly pay period alone | refuted, counterexample y1 = 14.875, y2 = 15 |
| 3 | 8415(a): where the months of service are a whole number, the annuity is pay times (years plus months over 12) over 100; the right-hand side does not use the module's `FLOOR` | proved |
| 3, scope | the part of a month is dropped: the annuity for months m equals that for FLOOR m. This is the module's own reading of 8411(a)(1) restated, and checks nothing against the text | proved |
| 3, which subsection | (b) takes over from (a) exactly at 5 years of Member service, for a Member who is not a revised annuity employee | proved |
| 3, which subsection | a revised annuity employee is never taken from (a) by (b) or (c), whatever the years | decided by evaluation (the result does not depend on the years, so the evaluator decided it for all of them; not sent to the solver) |
| 3, which subsection | (i) takes over exactly at 62 years of age and 20 years of total service, for a person retiring entitled under 8412 in none of the categories | proved |
| 4 | 8331(1)(E): with $3,000 or more in each year, the answer does not depend on how far above $3,000 the pay is | proved |
| 5 | a unit bug: a version taking the pay in cents and comparing it with 3000 does not agree with the faithful version | refuted, with the counterexample in the output below; the same version corrected to 300000 is proved |
| A (extra) | 5303(a): where the ECI rose by 0.5 or more, the increase is within 0.05 of the rise less 0.5, whatever the tie rule and the meaning of "(if at all)" | proved |
| B (extra) | 8415(a): the individual's function with no fact bearing on another subsection and valid inputs, with whole months of service, gives the same annuity | proved (unknown on `unstable-20261218-06ddf83`, which did not read the refusal that the function contains; refuted at 2.5 months without the whole-months premise) |

What obligation 3 leaves unchecked: that the individual's function returns the pure rule where nothing takes over (further check B proves it for valid inputs with whole months of service and the 26 facts of 8415 that the proofs' `facts of` takes unset, and the five facts from the statutory notes set to none; for any other combination of facts it is tested on examples and read, not proved), and that the module's 8411(a)(1) reading is the text's (the "scope" row restates it).
The brief's premise "where no other subsection applies" is carried by the structure: the individual's function calls the pure rule only where the function that decides which subsection takes over says none.
Apart from the one marked "decided by evaluation", every verdict above was sent to the solver (z3).
An assertion that restated the rule in the same shape would have been "decided by evaluation, not re-proved" and was written in a different shape.
A control, kept out of the deposit, asserted the opposite of obligation 1 (the increase is never less than the rise) and `l4 prove` refuted it with a counterexample, so the proofs are not vacuous.
No proof reads a date.

## Independent tests

`t5-test-independent.l4` (206 assertions, commit 986161809) was written by a separate agent from the text alone, before it opened the encoding, through the individual's questions in `t5-seat.l4`.
It was not edited in substance.
The seat's inputs changed in this revision, so only the shape of its calls changed, and each change is listed here:

1. Helper `rise in January 2026 for` (the 5303(a) question): the two flags `up` and `nonneg` were `BOOLEAN` inputs of the seat and are now the enumerations `Way a tie at the rounding step goes` and `Meaning of "(if at all)"`; the helper maps them, `IF up THEN \`to the greater tenth\` ELSE \`to the even tenth\`` and `IF nonneg THEN \`no negative adjustment\` ELSE \`a negative adjustment\``, so its 60 assertions through it are untouched.
2. Seven direct calls of the 5303(a) question (five in the section on a plan under 5303(b) with `REFUSED`, the one after them with `EQUALS 3.5`, and the one on an earlier level of zero): the last two flags written as the same two enumeration values, `TRUE` as `to the greater tenth` and `no negative adjustment` and `FALSE` as `to the even tenth` and `a negative adjustment`.
3. Helpers `days for a year of N periods at years of service` and `days over 26 periods for` (the leave-year question): a last input was added, `the pay periods counted include the last full biweekly pay period in the year`, and the helpers pass `TRUE`, which is what each of its assertions means (a whole leave year, or a count that ends with the year's last: its L3 section counts 1, 2 and 25 periods and gives the last of them one and one-fourth days).
4. Twenty-two calls of the annuity question (`What is my basic annuity`): the enumeration value that named a subsection is replaced by the 26 facts, with none of them set for the "no other provision" calls and, for each refusal, the facts that make the subsection take over (B1 a Member with 20 years of Member service, B2 a Congressional employee with 20, B3 retiring under 8412(d)(1) or (e), B4 an air traffic controller retiring under 8412(a) with 25 years, B5 part-time service, B6 retiring under 8412(g) with 12 months before 62, B7 retiring entitled under 8412 at 62 with 20 years 6 months of service, B8 (j), B9 (k), B10 (l), B11 retiring on an immediate annuity with 10 days of unused sick leave, B12 2 months of credit).
5. One comment line in its header says that the call shapes were edited.
6. The second revision added five inputs from the notes to the annuity question: the same 22 calls gained them, all set to none, and the header says so. A script checked that the 206 expectations are the same before and after.

A script compared the file before and after this edit, assertion by assertion: 206 assertions both times, no expected value changed (the text after the last `EQUALS` is the same in all 206, and the `REFUSED` ones stay `REFUSED`), and 29 assertion lines changed shape (22 of the annuity question and 7 of the pay-adjustment question).
All 206 pass, after the notes revision on main 109 and 117 and the `dev` build used for it (and before it on the unstable build and on main 109 and 116).
The author's own expectations for the readings the first encoding did not offer agree with this revision: a fall of 1.0 percent gives -0.5 where a fall counts as a rise of zero, and a raw figure of -0.15 gives -0.1 to the greater tenth and -0.2 to the even tenth and away from zero.
The three gaps it found were the third meaning of "(if at all)" (a fall counts as a rise of zero), the third way a tie goes (away from zero, which differs on a negative tie), and the case of 8415(i) (at 62 with 20 years of service, which the seat could not say without the person naming (i)); all three are now inputs or facts (F1, F2, F18), with tests of their own in `t5-tests-s5303a.l4` and `t5-tests-s8415a.l4`.

## What the checks print

Row counts of the coverage table by disposition, counted by script on the table above: 96 rows, of which 46 `encoded`, 10 `inert`, 40 `out-of-scope` and 0 `deferred`.

**`check.sh`, target `main`, with `L4_MAIN_BUILD=109`** (the first writing was with the unstable build above; the run below, after the notes revision, used the `l4` on `PATH`, a `dev` build; the right-hand columns are the main build's):

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.109 (main, 4c887e0, 2026-11-04)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
t5-cases-seat.l4                               0        67       0        0         0 |      0        67       0        0  same
t5-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
t5-s5303a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s6303a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s8331e.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s8415a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-seat.l4                                     0         0       0        0         0 |      0         0       0        0  same
t5-test-independent.l4                         0       206       0        0         0 |      0       206       0        0  same
t5-tests-s5303a.l4                             0       186       0        0         0 |      0       186       0        0  same
t5-tests-s6303a.l4                             0        94       0        0         0 |      0        94       0        0  same
t5-tests-s8331e.l4                             0        60       0        0         0 |      0        60       0        0  same
t5-tests-s8415a.l4                             0       139       0        0         0 |      0       139       0        0  same
TOTAL (12 modules)                             0       752       0        0           |      0       752       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: no row written for writer: l4 --version says dev; point L4 at a prerelease or main build to record one
checked_with: recorded 1 row(s) in encoding.json: main-check 1.6.109 (main, 4c887e0, 2026-11-04), clean=true
```

Exit status 0.

**`check.sh`, target `main`, with the newest main build the fetch script found:**

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.117 (main, d5d1d05, 2026-12-17)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
t5-cases-seat.l4                               0        67       0        0         0 |      0        67       0        0  same
t5-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
t5-s5303a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s6303a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s8331e.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s8415a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-seat.l4                                     0         0       0        0         0 |      0         0       0        0  same
t5-test-independent.l4                         0       206       0        0         0 |      0       206       0        0  same
t5-tests-s5303a.l4                             0       186       0        0         0 |      0       186       0        0  same
t5-tests-s6303a.l4                             0        94       0        0         0 |      0        94       0        0  same
t5-tests-s8331e.l4                             0        60       0        0         0 |      0        60       0        0  same
t5-tests-s8415a.l4                             0       139       0        0         0 |      0       139       0        0  same
TOTAL (12 modules)                             0       752       0        0           |      0       752       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: no row written for writer: l4 --version says dev; point L4 at a prerelease or main build to record one
checked_with: recorded 1 row(s) in encoding.json: main-check 1.7.117 (main, d5d1d05, 2026-12-17), clean=true
```

Exit status 0.
In both runs every module has the same four counts on the main build as on the writer build.
`check.sh` does not see a different `#TRACE` outcome; no module here has a `#TRACE`, because no regulative rule is encoded.
No module's output has a `DiagnosticSeverity_Error` or `_Warning`, and none has an "Unknown annotation", "is at the end of the file" or "follows code on its line" message (scanned with `l4 run` on each, after the last edit).
`encoding.json` holds the `checked_with` rows that `check.sh` wrote, each with the `modules_sha256` of the modules it ran over: the rows for the unstable writer and for main 116 are of the modules before the notes revision, and the rows for main 109 and main 117 are of the modules now. A `dev` build gets no row.
No assertion is expected to fail, and none is.

**`srcrefs.py`** (the seat's `@ref`s carry locators and quote their lines, as every other `@ref` does):

```
$ python3 -I srcrefs.py check --refs ../../registers/source-bundle/usc05.txt *.l4
srcrefs check: 191 src: lines, 59 runs, 76 locators, 0 problems
$ python3 -I srcrefs.py check --strict ../../registers/source-bundle/usc05.txt *.l4
srcrefs check: 191 src: lines, 59 runs, 76 locators, 0 problems
```

**`l4 prove`** (run 2026-12-23 in an empty temporary directory holding the encoding's modules and `proofs/t5-proofs.l4`, which is what `prove.sh` did and is no longer in the repository; the exit status is 2 because of the three refuted assertions):

```
l4 prove: t5-proofs.l4
  proved   t5-proofs.l4:94:1-186  #ASSERT (earlier GREATER THAN 0 AND later AT LEAST earlier) IMPLIES ((`the increase from the two levels` OF later, earlier, tie, reading) AT MOST (`the rise from the two levels` OF later, earlier))  (the evaluator agreed at 64 sample points, 40 of them where the premises hold)
  proved   t5-proofs.l4:99:1-206  #ASSERT (y1 AT LEAST 0 AND y1 AT MOST y2) IMPLIES ((`6303(a) days of annual leave for full biweekly pay periods` OF y1, 26, TRUE) AT MOST (`6303(a) days of annual leave for full biweekly pay periods` OF y2, 26, TRUE))  (the evaluator agreed at 64 sample points, 45 of them where the premises hold)
  proved   t5-proofs.l4:104:1-242  #ASSERT (y1 AT LEAST 0 AND y1 AT MOST y2 AND n AT LEAST 2 AND (FLOOR OF n) EQUALS n) IMPLIES ((`6303(a) days of annual leave for full biweekly pay periods` OF y1, n, TRUE) AT MOST (`6303(a) days of annual leave for full biweekly pay periods` OF y2, n, TRUE))  (the evaluator agreed at 64 sample points, 13 of them where the premises hold)
  refuted  t5-proofs.l4:109:1-204  #ASSERT (y1 AT LEAST 0 AND y1 AT MOST y2) IMPLIES ((`6303(a) days of annual leave for full biweekly pay periods` OF y1, 1, TRUE) AT MOST (`6303(a) days of annual leave for full biweekly pay periods` OF y2, 1, TRUE))
      counterexample: y1 = 3, y2 = 15
      the evaluator agrees: the assertion is FALSE there
  proved   t5-proofs.l4:114:1-223  #ASSERT (y1 AT LEAST 0 AND y1 AT MOST y2 AND n AT LEAST 0) IMPLIES ((`6303(a) days of annual leave for full biweekly pay periods` OF y1, n, FALSE) AT MOST (`6303(a) days of annual leave for full biweekly pay periods` OF y2, n, FALSE))  (the evaluator agreed at 64 sample points, 32 of them where the premises hold)
  refuted  t5-proofs.l4:119:1-206  #ASSERT (y1 AT LEAST 0 AND y1 AT MOST y2) IMPLIES ((`6303(a) days of annual leave for one full biweekly pay period` OF y1, TRUE) AT MOST (`6303(a) days of annual leave for one full biweekly pay period` OF y2, TRUE))
      counterexample: y1 = 14.875, y2 = 15
      the evaluator agrees: the assertion is FALSE there
  proved   t5-proofs.l4:124:1-172  #ASSERT ((FLOOR OF mos) EQUALS mos) IMPLIES ((`8415(a) annuity in dollars a year` OF pay, (`Total service` OF yrs, mos)) EQUALS ((pay TIMES (yrs PLUS (mos DIVIDED BY 12))) DIVIDED BY 100))  (the evaluator agreed at 64 sample points, 31 of them where the premises hold)
  proved   t5-proofs.l4:129:1-165  #ASSERT (`8415(a) annuity in dollars a year` OF pay, (`Total service` OF yrs, mos)) EQUALS (`8415(a) annuity in dollars a year` OF pay, (`Total service` OF yrs, (FLOOR OF mos)))  (the evaluator agreed at 64 sample points)
  proved   t5-proofs.l4:134:1-372  #ASSERT ((`8415 the provision other than subsection (a) that takes over` OF (`facts of` OF TRUE, FALSE, mcy, FALSE, FALSE, FALSE, 0, FALSE, FALSE, 0, FALSE, FALSE, 0, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, 0, 0), (`Total service` OF yrs, mos)) EQUALS `8415(b) a Member with at least 5 years of service as a Member or Congressional employee`) EQUALS (mcy AT LEAST 5)  (the evaluator agreed at 64 sample points)
  decided  t5-proofs.l4:139:1-322  #ASSERT (`8415 the provision other than subsection (a) that takes over` OF (`facts of` OF TRUE, TRUE, mcy, TRUE, FALSE, FALSE, 0, FALSE, FALSE, 0, FALSE, FALSE, 0, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, 0, 0), (`Total service` OF yrs, mos)) EQUALS `no other provision of section 8415 takes over from subsection (a)`
      by evaluation: assertion satisfied
  proved   t5-proofs.l4:144:1-528  #ASSERT ((`8415 the provision other than subsection (a) that takes over` OF (`facts of` OF FALSE, FALSE, 0, FALSE, FALSE, FALSE, 0, FALSE, FALSE, 0, FALSE, TRUE, age, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, 0, 0), (`Total service` OF yrs, mos)) EQUALS `8415(i) retiring entitled to an annuity under section 8412, at least 62 years of age with at least 20 years of service, in none of the categories (i) excludes`) EQUALS (age AT LEAST 62 AND (`8411(a)(1) total service in years` OF (`Total service` OF yrs, mos)) AT LEAST 20)  (the evaluator agreed at 64 sample points)
  proved   t5-proofs.l4:149:1-382  #ASSERT (p1 AT LEAST 3000 AND p2 AT LEAST 3000 AND p3 AT LEAST 3000) IMPLIES ((`8331(1)(E) a Commissioner whose pay and years meet the text` OF (`Commissioner's pay in the last 3 calendar years` OF lastyear, p1, p2, p3), each) EQUALS (`8331(1)(E) a Commissioner whose pay and years meet the text` OF (`Commissioner's pay in the last 3 calendar years` OF lastyear, 3000, 3000, 3000), each))  (the evaluator agreed at 64 sample points, 3 of them where the premises hold)
  refuted  t5-proofs.l4:155:1-288  #ASSERT (`8331(1)(E) with the pay in cents and the comparison left at 3000` OF lastyear, (100 TIMES d1), (100 TIMES d2), (100 TIMES d3), each) EQUALS (`8331(1)(E) a Commissioner whose pay and years meet the text` OF (`Commissioner's pay in the last 3 calendar years` OF lastyear, d1, d2, d3), each)
      counterexample: lastyear = 1957, d1 = 30, d2 = 30, d3 = 30, each = FALSE
      the evaluator agrees: the assertion is FALSE there
  proved   t5-proofs.l4:158:1-295  #ASSERT (`8331(1)(E) with the pay in cents and the comparison corrected to 300000` OF lastyear, (100 TIMES d1), (100 TIMES d2), (100 TIMES d3), each) EQUALS (`8331(1)(E) a Commissioner whose pay and years meet the text` OF (`Commissioner's pay in the last 3 calendar years` OF lastyear, d1, d2, d3), each)  (the evaluator agreed at 64 sample points)
  proved   t5-proofs.l4:163:1-397  #ASSERT (earlier GREATER THAN 0 AND (`the rise from the two levels` OF later, earlier) AT LEAST 0.5) IMPLIES (((`the increase from the two levels` OF later, earlier, tie, reading) MINUS ((`the rise from the two levels` OF later, earlier) MINUS 0.5)) AT MOST 0.05 AND (((`the rise from the two levels` OF later, earlier) MINUS 0.5) MINUS (`the increase from the two levels` OF later, earlier, tie, reading)) AT MOST 0.05)  (the evaluator agreed at 64 sample points, 8 of them where the premises hold)
  proved   t5-proofs.l4:168:1-431  #ASSERT (pay AT LEAST 0 AND yrs AT LEAST 0 AND (FLOOR OF yrs) EQUALS yrs AND mos AT LEAST 0 AND mos LESS THAN 12 AND (FLOOR OF mos) EQUALS mos) IMPLIES ((`8415(a) my basic annuity in dollars a year` OF (`facts of` OF FALSE, FALSE, 0, FALSE, FALSE, FALSE, 0, FALSE, FALSE, 0, FALSE, FALSE, 0, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, 0, 0), pay, (`Total service` OF yrs, mos)) EQUALS ((pay TIMES (yrs PLUS (mos DIVIDED BY 12))) DIVIDED BY 100))  (the evaluator agreed at 64 sample points, 10 of them where the premises hold)
coverage: 16 #ASSERT: 1 decided by evaluation, not re-proved; 15 obligations: 12 proved, 3 refuted, 0 unknown
not attempted: (the line lists the imported rules `l4 prove` followed without its safety check; omitted here)
solver: Z3 version 4.16.0 - 64 bit
```

The exit status was 2: three assertions are refuted, and obligation 5 and scopes B and D of obligation 2 are refuted on purpose.

## Failures, sorted into loud and silent

A **loud** failure says so: the function refuses, with a reason, and `l4 batch` or the service reports the status `refused`.
(`l4 run` exits 0 on a refusing `#EVAL`, so read the status or the diagnostics, not the exit code.)
A **silent** failure returns a number or a yes or no with nothing to say it is wrong.
The silent ones deserve the attention:

| Failure | Loud or silent |
|---|---|
| an index level of zero or less, a negative pay, years or break in days or any number in the 8415 facts, a year that is not whole (the year of the adjustment, the last of the 3 years), a number of pay periods that is not a whole number from 0 to 27, months of service outside 0 to 11 | loud: refused |
| ECI readings for the wrong years: loud in the module's function (which a caller who builds the records reaches), but the seat builds the years from the year of the adjustment, so a person who types the levels for the wrong quarters is told a number (finding 14) | silent at the seat |
| a plan under 5303(b) in effect, or a subsection of 8415 that takes over | loud: refused, naming it and what it provides |
| a January that a note sets, freezes or displaces; an election out of the Civil Service Retirement System that stops (a) giving the annuity; the officer's minimum | loud: refused, naming the law |
| a note fact stated wrongly or left as none (an election not ticked, too few years of non-covered service), or a later Act the notes do not set out | silent |
| the year written on an ECI reading is a label the caller types: the function checks the label against the year of the adjustment, and cannot check that the number is the Bureau's figure for that quarter | silent |
| a reading chosen for F1, F2, F20 (an input): each value gives an answer, and nothing says the other readings would differ | silent |
| `the last of the 3 calendar years` (F19) is a choice: another year gives another answer | silent |
| a fact of 8415 stated wrongly (an age or years of Member service too low, a category left unticked): the function answers at 1 percent where (b), (c), (f), (i) or another would have taken over | silent |
| the pay periods counted include the last full biweekly pay period in the year: said TRUE or FALSE wrongly (F24) changes the answer by 0.25 or 0.5 of a day | silent |
| an employee to whom 6303(b) or (f) or 6302(c) applies (findings 5 and 6): the function answers as if (a) alone governed | silent |
| average pay that is not "the largest annual rate" over 3 consecutive years, or service that includes a part of a month: the second is dropped, the first is not checked | silent |
| a pay that is the wrong unit (cents for dollars): the unit bug of obligation 5 | silent, and the reason obligation 5 exists |
| a Commissioner whose pay is for services in another capacity, counted by mistake | silent |

## Open questions for a domain expert

1. 5303(a): does "(if at all)" mean no negative adjustment (F2), and how does a tie round (F1)?
   Does anyone hold the third values, a tie away from zero and a fall counted as a rise of zero?
2. 6303(a): in a leave year with 27 pay periods, is the accrual the sum of the rates (F7), and does the one and one-fourth days go only to the year's last period (F24)?
   Are 6303(b) and (f) the only provisions that displace (a), and does 6302(c) change the answer for a part-time employee (finding 5)?
3. 8415(a): are the thresholds of F18 the text's (5 years for (b), (c) and (f); one full month and no exemption for (h); 62 and 20 years and eight exclusions for (i); 2 months for (n))?
   Is the function right to refuse for (g), (k) and (m), which change what the inputs mean, and for (g), which also scales the benefit, instead of computing what they provide?
4. 8331(1)(E): what are "the last 3 consecutive calendar years" last before (F19), and is "ending after December 31, 1954" of each year (F20)?
5. Does the published citation "5 U.S.C. § 8461 referencing § 8331(1)" refer to 8401(11)(A) or 8332(i), or to 8461(n)(1) through 2105(c) (finding 1)?

## Copied modules

None. `daydate` (a library that ships with `l4`) is imported by `t5-tests-s8331e.l4` alone, for the check of F21.
