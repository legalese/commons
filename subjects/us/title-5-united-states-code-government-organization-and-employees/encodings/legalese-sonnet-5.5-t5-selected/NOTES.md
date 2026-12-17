# NOTES: 5 U.S.C. sections 5303(a), 6303(a), 8415(a) and 8331(1)(E)

Encoding `legalese-sonnet-5.5-t5-selected`: a single Sonnet 5.5 agent working alone from the brief, 2026-12-17.

**Status: draft, written 2026-12-17.**
No domain expert has read it against the text, and no independent test author has written tests from the text without seeing the encoding.
How each claim below was checked: statements about what the text says are quotations, checked mechanically by `srcrefs.py check --refs` and `--strict` (0 problems at each at the last run, the output is below);
every count of assertions is printed by `check.sh`, not typed by hand (the last runs are below);
every expected value in the tests is worked by hand from the text, except the twelve refusal messages in `t5-tests-s8415a.l4`, which a script generated from the module's own text, so they check that the refusal fires and says that text, not that the text is right (a second script checked that each message names the subsection of its own constructor, for all twelve);
statements about what `l4 prove` says are copied from its output (below).
A claim about a published example or about the history of an office is marked as taken from the brief where this encoding cannot check it.

## Target and tools

- **Target: `main`, build 109 or later** (the brief's choice: build 109 is the first `main` build that reads `REFUSE`).
  `check.sh` was run with `L4_MAIN_BUILD=109` and with the newest main build its fetch script found (`1.7.116 (main, e6f53e1, 2026-12-14)`); both are below.
- **The target departs from the commons encoding guide's section 5**, which says to write no `REFUSE` (it was written for the stable build then).
  The brief's choice stands: build 109 is the first `main` build that reads `REFUSE`, and the refusals are the point of several of these functions.
- **Written with** `unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16)`, sha256 `20f3d0301ba35dc6d21f2c28d34e3a3056cd8598a3edbe44909b2c16c462c606`, with `JL4_LIBRARY_PATH` unset.
- **Proofs target `unstable`.**
  `l4 prove` reads a section `GIVEN` and `main` does not, so `proofs/t5-proofs.l4` is not a module for `main` and sits in `proofs/`, where `check.sh` does not run it.
- **Edition encoded:** 5 U.S.C. as in force at the OLRC release point Public Law 119-142 (current through 2026-11-10), the deposited file `registers/source-bundle/usc05.txt` (sha256 `1987c14543e6cc4c6eb2d089f720a7f57e43709fc5406f413ad44ecf363fa979`).
  Title 5 is enacted into positive law, so its text is legal evidence of the law (1 U.S.C. 204, as the deposit's header says).
  No earlier or later version is encoded.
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
Each module has two kinds of function.
The first kind is a pure calculation on `NUMBER`, `BOOLEAN`, records and enumerations.
The last function of each module (the individual's function) adds the refusals and calls the first kind.
This split is forced by the solver: `l4 prove` reads neither `REFUSE` nor `STRING`, `LIST`, `MAYBE` or `DATE` (finding 12), so a rule that is to be proved cannot contain a refusal.

- **5303(a):** the percentage by which the rates of basic pay rise in January of year Y.
  Inputs: the two ECI index levels (a record carrying the calendar year of each base quarter), whether a plan under 5303(b) is in effect, and the two readings of the text.
  Not encoded: the effective date of the increase, 5303(b) as machinery, 5303(c) to (g).
- **6303(a):** the days of annual leave for one full biweekly pay period, and for a leave year of N such periods, and the years of service that count.
  Not encoded: 6303(b) to (f), and what makes service creditable under 8332 (an input).
- **8415(a):** 1 percent of average pay times total service, in dollars a year.
  Not encoded: 8415(b) to (n): the person names the one that applies and the function refuses, naming it.
- **8331(1)(E):** whether a Commissioner whose pay in each of three consecutive calendar years is given is an employee under (E).
  Not encoded: the other paragraphs of 8331(1); its clauses (i) to (xii) are one input.

## Coverage table

Every provision named in the brief, and every provision they refer to, has a row.
Dispositions: `encoded` (a rule, a leaf or an input in the L4), `inert` (quoted, not operative here: headings, source credits, evidence rules), `out-of-scope` (with the reason), `deferred` (none).
`In` names the construct that carries the row.
A row marked `assumed` is a choice made by this encoding, not ruled.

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
| 50 | 8415(a), "Except as otherwise provided in this section" | | 16480 | encoded | the input `Provision of section 8415 other than subsection (a)`, and the refusal |
| 51 | 8415(a), "the annuity of an employee retiring under this subchapter is 1 percent of that individual's average pay multiplied by such individual's total service" | the rule | 16480 | encoded | `8415(a) annuity in dollars a year` |
| 52 | 8415(b) | a Member: 1.7 percent of average pay for up to 20 years of Member or Congressional service, with at least 5 | 16481 | out-of-scope: brief; named by an input that makes the function refuse | `8415(b) a Member, …` |
| 53 | 8415(c) | a Congressional employee: the same | 16482 | out-of-scope: brief; the same | `8415(c) a Congressional employee, …` |
| 54 | 8415(d) | a revised annuity employee described in (b) or (c) is computed as under (a) | 16483 | out-of-scope: it sends the person back to (a), so it is not a choice of the input (finding 9) | |
| 55 | 8415(e) | retiring under 8412(d)(1) or (e), or 8425(a) to (c): 1.7 percent up to 20 years, 1 percent above | 16484 to 16486 | out-of-scope: brief; named by an input | `8415(e) retiring under section 8412(d)(1) or (e), …` |
| 56 | 8415(f) | an air traffic controller | 16487 to 16491 | out-of-scope: brief; named by an input | `8415(f) an air traffic controller …` |
| 57 | 8415(g) | service performed on a part-time basis | 16492 to 16496 | out-of-scope: brief; named by an input | `8415(g) service performed on a part-time basis` |
| 58 | 8415(h) | retiring under 8412(g) or 8413(b): reduced by five-twelfths of 1 percent for each full month before age 62 | 16497 to 16501 | out-of-scope: brief; named by an input | `8415(h) retiring under section 8412(g) or 8413(b)` |
| 59 | 8415(i) | at least 62 and 20 years of service, retiring entitled under 8412: 1.1 percent, not 1 percent | 16502 to 16507 | out-of-scope: brief; named by an input (finding 9) | `8415(i) retiring entitled to an annuity under section 8412, …` |
| 60 | 8415(j) | a Member who served in a reduced-pay executive branch position | 16508 | out-of-scope: brief; named by an input | `8415(j) a Member who served …` |
| 61 | 8415(k) | a physicians comparability allowance | 16509 to 16523 | out-of-scope: brief; named by an input | `8415(k) a physicians comparability allowance` |
| 62 | 8415(l) | service credited under 8411(b)(6) | 16524 to 16527 | out-of-scope: brief; named by an input | `8415(l) service credited under section 8411(b)(6)` |
| 63 | 8415(m) | days of unused sick leave are part of total service | 16528 to 16534 | out-of-scope: brief; named by an input (finding 9) | `8415(m) days of unused sick leave` |
| 64 | 8415(n) | credit under 8411(d) while receiving benefits under chapter 81: 1 percentage point more | 16535 | out-of-scope: brief; named by an input | `8415(n) credit under section 8411(d) …` |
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

**Row counts by disposition (counted by script on this table):** see "What the checks print", below.

## Fork register

Each row is a reading the text leaves open.
Where the reading is an input, the column "Input" names it, and every test file tests both values.
"Taken" is the value that the brief's expected answers presuppose, or the one this encoding would choose where the brief is silent.

| # | Unit | The question | Taken, and the other reading | Text | Input | Tested |
|---|---|---|---|---|---|---|
| F1 | 5303(a) | How a tie at the rounding step goes ("rounded to the nearest one-tenth") | Both are inputs. TRUE: a tie goes to the greater tenth (3.25 gives 3.3). FALSE: to the even tenth (3.25 gives 3.2), which is what L4's `ROUND` does. For a negative tie, "greater" is toward zero (-0.35 gives -0.3); half away from zero, which would give -0.4 there, is not encoded | line 7433 says "rounded to the nearest one-tenth of 1 percent" and nothing about a tie | `a tie at the rounding step rounds up` | tests, both values at 3.75, 4.05, 0.55, 0.15 |
| F2 | 5303(a) | What "(if at all)" means where the ECI rose by less than half a point, or fell | Both are inputs. TRUE: no increase. FALSE: a negative adjustment, the rise less 0.5 rounded, so 0.3 percent gives -0.2 and a fall of 1 percent gives -1.5. A third reading is not encoded: take the excess as nothing where there is none, so any fall gives -0.5 | "(if at all)" follows "the percentage by which the ECI … exceeds the ECI …" (line 7433) | `"(if at all)" means there is no negative adjustment` | tests, both values, for rises of 0.5, 0.55, 0.3, 0.15, 0.45 and 0, and falls of 1 |
| F3 | 5303(a) | The order of the steps | The text's: the percentage by which the ECI rose, less 0.5, then rounded. The other order (round the rise, then take off 0.5) gives the same answer where a tie goes up and a different one where a tie goes to the even tenth: 3.75 gives 3.2 in the text's order and 3.3 in the other | "the percentage (rounded …) equal to one-half of 1 percentage point less than the percentage by which …" (line 7433) | not an input | tests, "The order of the steps matters only for a tie that goes to the even tenth" |
| F4 | 5303(a) | The percentage is taken from the index levels as given, unrounded | The text names the ECI for two base quarters, so the percentage is worked out from the two levels. It says nothing about rounding the levels or a published percentage change; this encoding does neither | line 7433 | not an input | the tests' use of 207.5 over 200 and of 100.15 over 100 |
| F5 | 5303(a) | Which two years | For January of Y, "the preceding calendar year" is Y-1, so "the year before the preceding calendar year" is Y-2 (the later quarter) and "the second year before" it is Y-3 (the earlier). The base quarter of a year ends on September 30 of that year (5302(3)). The function refuses readings for other years | lines 7433 and 7423 | the record field `calendar year of the base quarter` | tests, for 2030 and 2031, and three wrong-year cases and three cases of a level that is not an index level |
| F6 | 5303(a) | A plan under 5303(b) | Whether one is in effect is a fact the person states; where it is, the function refuses: the plan, not (a), sets the rate | line 7437 | `a plan under subsection (b) is in effect for the year` | tests, both values |
| F7 | 6303(a) | A leave year of 27 full biweekly pay periods | The text gives a rate for each pay period and no annual figure, so the year is the sum: 13.5, 20.75 and 27 days. It is not capped at the 26-period totals of 13, 20 and 26 | lines 11416 to 11418 | fixed reading (the count of periods is the input, the reading is not) | tests, 25, 26, 27 periods |
| F8 | 6303(a) | A pay period that is not full | The text speaks only of "each full biweekly pay period", so a pay period that is not full accrues nothing under (a); the input is a count of full periods, and 6302(b) says when a period is full (finding 5) | lines 11416 to 11418, 11406 | the count | not tested: it is a reading of the input |
| F9 | 6303(a) | Whole or fractional years of service | Years may be fractions. Every threshold in the text (3 and 15) is a whole number, so the choice cannot change which paragraph applies | lines 11416 to 11418 | `years of service credited` | tests at 2.99, 35/12, 3, 14.99, 179/12, 15 |
| F10 | 6303(a)(B) | "that service": all the active military service, or only the part in a war or campaign | Only the part that meets (B) counts under (B) alone; (A) and (C) open all of it. The other reading (any qualifying service opens all of it) is not encoded: it would make the "years of that service" input a yes or no | line 11419 and 11423 | fixed reading (the years are the input, the reading is not) | tests |
| F11 | 6303(a)(B) | "in a war, or in a campaign or expedition for which a campaign badge has been authorized": one number or two | One number: the two alternatives overlap in time, and two counts would invite counting a year twice. The name keeps the text's " or " for that reason | line 11423 | the same | not tested |
| F12 | 6303(a)(C) | "on November 30, 1964, he was employed … and thereafter … without a break in service of more than 30 days" | Whether he was employed that day is a yes or no, and the longest break since is a number of days: a break of 30 days is not "more than 30 days", and one of 31 is. No `DATE` is used | line 11424 | two fields of `Service history for annual leave` | tests at 29, 30, 31 days |
| F13 | 6303(a) | A change of band during the leave year | The years of service are one number for the whole year. 6303(c) says when a change takes effect and is not encoded | lines 11416 to 11418, 11427 | not an input | not tested |
| F14 | 6303(a) | "the year" in "the last full biweekly pay period in the year" | Taken as the leave year, as the brief puts it. The text says "the year" and 6303 does not define it | line 11417 | not an input | not tested |
| F15 | 8415(a) | How total service is counted in years and months | As 8411(a)(1) says: the full years and twelfth parts of a year, with the fractional part of a month left out. The input is a whole number of full years and a number of further months, from 0 up to but not including 12, and a fraction of a month in that number is dropped | line 16197 | `Total service` | tests at 20 y 6 m, 20 y 6.9 m, 20 y 11 m, 20 y 11.99 m |
| F16 | 8415(a) | The unit of the annuity | Dollars a year: average pay is "the largest annual rate" (8401(3), line 16044), and 8415(a) multiplies it by service in years. 8415(a) does not say "a year" | lines 16480, 16044 | not an input | tests |
| F17 | 8415(a) | Rounding of dollars | None: 8415(a) states none. Whether another provision rounds the annuity was not read | line 16480 | not an input | tests at 100,000 times 251/12 years |
| F18 | 8415(a) | Which other provision applies, and what it does to the answer | The person names one provision, and the function refuses, naming it. It refuses even for provisions that change what total service or average pay means ((g), (k), (m)) and not the percentage, because the brief says to. (d) is not a choice: it sends a Member or Congressional employee who is a revised annuity employee back to (a), so such a person names none | lines 16480 to 16535 | `Provision of section 8415 other than subsection (a)` | tests, every provision |
| F19 | 8331(1)(E) | What "the last 3 consecutive calendar years" are last before | The text does not say. An input, `the last of the 3 calendar years` (for example the year the Commissioner's service ended, or the latest completed year when the question is asked) | line 14629 | the record field | tests, anchors 1953 to 1960 |
| F20 | 8331(1)(E) | "ending after December 31, 1954": of each of the 3 years, or of the period | An input. TRUE (the brief's expected answers): each year must end after that day, so the first of the three must be 1955 or later. FALSE: the period must end after it, which only the last year decides, so 1954 to 1956 would qualify | line 14629 | `ending after December 31, 1954 is tested on each of the 3 calendar years` | tests, both values at anchors 1953 to 1957 |
| F21 | 8331(1)(E) | A calendar year as a number, not a date | The text's unit is the calendar year, and the brief asks for that year as an input: a whole number such as 1957. A calendar year ends on December 31 of its number, so it ends after December 31, 1954 when the number is above 1954. The common brief says not to rewrite a date as a number to get a proof; this is a year, not a date, and a side effect is that obligation 4 is in the fragment `l4 prove` reads (it does not read dates). `t5-tests-s8331e.l4` checks the number against `DATE_FROM_DMY 31 12 N` for 1953 to 1958 | line 14629 | fixed reading, not an input | tests |
| F22 | 8331(1)(E) | "total pay for services performed as Commissioner" | Pay for services as Commissioner only, in dollars and cents; pay for another capacity is not counted. $3,000 exactly is "not less than $3,000" | line 14629 | three fields | tests at 2,999.99, 3,000, 3,000.01 in each year |
| F23 | 8331(1) | The exclusions "but does not include" (i) to (xii) | One input says whether any clause applies; when one does, the person is not an employee. The seat's question is "under (E)", and a person who is an employee under another paragraph is not asked | lines 14637 to 14649 | `one of the clauses (i) to (xii) of paragraph (1) applies to me` | tests |

Which forks are inputs, and which are fixed readings:

- **Reading inputs, both values tested:** F1 (the tie), F2 (`(if at all)`), F20 (`ending after December 31, 1954`).
- **Other inputs that answer the fork, tested at several values:** F19 (the last of the 3 years, 1953 to 1960), F6 (a plan under (b): both values), F18 (every provision, and none), F23 (a clause of (i) to (xii) applies: both values).
- **Fixed readings, not inputs:** F3, F4, F5, F7, F8, F9, F10, F11, F13, F14, F15, F16, F17, F21, F22.
  F12 is a fixed reading whose facts are two inputs, tested at 29, 30 and 31 days.
  Where the reading matters, a test shows what the other reading would have given (F3), or the register names it and nothing tests it (F7, F10).

## Answer tables

**5303(a), January 2030** (the later ECI level over the earlier, which is 100; the first flag is F1, the second F2):

| Rise | Less 0.5 | Tie up, no negative | Tie even, no negative | Tie up, negative | Tie even, negative |
|---|---|---|---|---|---|
| 4.0 percent | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 |
| 3.75 percent | 3.25 (a tie) | 3.3 | 3.2 | 3.3 | 3.2 |
| 0.55 percent | 0.05 (a tie) | 0.1 | 0.0 | 0.1 | 0.0 |
| 0.5 percent | 0.0 | 0 | 0 | 0 | 0 |
| 0.3 percent | -0.2 | 0 | 0 | -0.2 | -0.2 |
| 0.15 percent | -0.35 (a tie) | 0 | 0 | -0.3 | -0.4 |
| a fall of 1 percent | -1.5 | 0 | 0 | -1.5 | -1.5 |

**6303(a), days of annual leave** (hand-worked: 26 periods is 26 times 1/2, 25 times 3/4 plus 5/4, and 26 times 1):

| Years of service | One period | The last period of the year | 26 periods | 27 periods |
|---|---|---|---|---|
| under 3 (2.99) | 0.5 | 0.5 | 13 | 13.5 |
| 3 up to under 15 (3, 14.99) | 0.75 | 1.25 | 20 | 20.75 |
| 15 or more (15) | 1 | 1 | 26 | 27 |

**8415(a):** average pay $100,000 and 20 years 6 months (20.5 years): $1,000 times 20.5, which is **$20,500** a year.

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
8. **The text of 8415(a) does not say whether the annuity is a yearly amount** (F16); the unit comes from 8401(3).
9. **The brief's headline annuity holds only where no other provision applies, and some of them are not limited to special categories of retirees.**
   The example of $20,500 on average pay of $100,000 and 20.5 years is 1 percent times average pay times service.
   If the retiree is at least 62 and has at least 20 years of service and retires entitled to an annuity under 8412, 8415(i) (lines 16503 to 16507) makes it 1.1 percent, which would give $22,550; this encoding refuses in that case.
   (i) is not drawn by category: it lists the categories it does not apply to (a Congressional employee, a military technician (dual status), a law enforcement officer, a member of the Supreme Court Police, a firefighter, a nuclear materials courier, an air traffic controller, a customs and border protection officer), and applies to an employee who retires entitled to an annuity under 8412 at 62 with 20 years and is in none of them.
   8415(m) (lines 16529 to 16534) adds to total service the days of unused sick leave, at 100 percent where the separation is after December 31, 2013 (line 16534); this encoding refuses for it too, though it changes what "total service" means and not the formula.
   (d) (line 16483) sends a revised annuity employee who is a Member or a Congressional employee back to (a), so (b) and (c) do not apply to such a person.
10. **The text has a defect at 8415(i)(2):** the source marks it "[Footnote: 1 So in original. Probably should be followed by a period.]" (line 16507).
    The list of employees to whom (i) does not apply ends there without a period, so where it ends is marked by the converter and not by the text.
11. **`BUT WITH` and a section `GIVEN` are not read by `main` (builds 109 and 116),** so the tests build every record field by field, and the proofs sit in a file `main` is never asked to read.
    Measured 2026-12-17 on both builds: `BUT WITH` stops at "unexpected WITH", and a section `GIVEN` followed by two rules stops at "unexpected GIVEN" (the same as `dialects.md`, probe 08).
12. **`l4 prove` does not read `REFUSE`.**
    A rule with a refusal anywhere in it is "unknown (out of fragment: this kind of expression)" even for inputs that do not reach the refusal (further check B below), so each unit has a pure core that is proved and a wrapper that refuses; the wrapper is tested with `#ASSERT REFUSED`.
    The same page says it does not read `STRING`, `DATE`, `LIST` or `MAYBE`, and that is why a calendar year is a number (F21).

## Proofs

`proofs/t5-proofs.l4` and `proofs/prove.sh`, with the unstable build above.
`prove.sh` exits non-zero (2) because obligation 5 is refuted on purpose; read the verdict lines.
The verdict lines are printed under "What the checks print", below.

| Obligation | Rule proved | Verdict |
|---|---|---|
| 1 | 5303(a): when the ECI rose by zero or more, the increase is never more than the rise, under both readings of "(if at all)" and both tie rules (not stated over falls) | proved |
| 2 | 6303(a): over a leave year of 26 periods, accrual never decreases as years of service increase | proved |
| 3 | 8415(a): the annuity is 1 percent of average pay times total service (the pure rule: the refusal for another provision is outside the fragment) | proved |
| 4 | 8331(1)(E): with $3,000 or more in each year, the answer does not depend on how far above $3,000 the pay is | proved |
| 5 | a unit bug: a version taking the pay in cents and comparing it with 3000 does not agree with the faithful version | refuted, with the counterexample in the output below; the same version corrected to 300000 is proved |
| A (extra) | 5303(a): where the ECI rose by 0.5 or more, the increase is within 0.05 of the rise less 0.5, whichever way a tie goes | proved |
| B (extra) | 8415(a): the individual's function with no other provision applying and valid inputs gives the same annuity | unknown (out of fragment: this kind of expression), because the function contains a refusal |

None of the four main verdicts is "decided by evaluation": each was sent to the solver (z3).
An assertion that restated the rule in the same shape would have been "decided by evaluation, not re-proved" and was written in a different shape.
A control, kept out of the deposit, asserted the opposite of obligation 1 (the increase is never less than the rise) and `l4 prove` refuted it with a counterexample, so the proofs are not vacuous.
The dates are not an obstacle here, because no proof reads a date.

## What the checks print

Row counts of the coverage table by disposition, counted by script on the table above: 91 rows, of which 28 `encoded`, 10 `inert`, 53 `out-of-scope` and 0 `deferred`.

**`check.sh`, target `main`, with `L4_MAIN_BUILD=109`** (written with the unstable build above; the right-hand columns are the main build's):

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.109 (main, 4c887e0, 2026-11-04)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
t5-cases-seat.l4                               0        40       0        0         0 |      0        40       0        0  same
t5-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
t5-s5303a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s6303a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s8331e.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s8415a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-seat.l4                                     0         0       0        0         0 |      0         0       0        0  same
t5-tests-s5303a.l4                             0        58       0        0         0 |      0        58       0        0  same
t5-tests-s6303a.l4                             0        66       0        0         0 |      0        66       0        0  same
t5-tests-s8331e.l4                             0        60       0        0         0 |      0        60       0        0  same
t5-tests-s8415a.l4                             0        35       0        0         0 |      0        35       0        0  same
TOTAL (11 modules)                             0       259       0        0           |      0       259       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.6.109 (main, 4c887e0, 2026-11-04), clean=true
```

Exit status 0.

**`check.sh`, target `main`, with the newest main build the fetch script found:**

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.116 (main, e6f53e1, 2026-12-14)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
t5-cases-seat.l4                               0        40       0        0         0 |      0        40       0        0  same
t5-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
t5-s5303a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s6303a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s8331e.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-s8415a.l4                                   0         0       0        0         0 |      0         0       0        0  same
t5-seat.l4                                     0         0       0        0         0 |      0         0       0        0  same
t5-tests-s5303a.l4                             0        58       0        0         0 |      0        58       0        0  same
t5-tests-s6303a.l4                             0        66       0        0         0 |      0        66       0        0  same
t5-tests-s8331e.l4                             0        60       0        0         0 |      0        60       0        0  same
t5-tests-s8415a.l4                             0        35       0        0         0 |      0        35       0        0  same
TOTAL (11 modules)                             0       259       0        0           |      0       259       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.7.116 (main, e6f53e1, 2026-12-14), clean=true
```

Exit status 0.
In both runs every module has the same four counts on the main build as on the unstable build.
`check.sh` does not see a different `#TRACE` outcome; no module here has a `#TRACE`, because no regulative rule is encoded.
No module's output has a `DiagnosticSeverity_Error` or `_Warning`, and none has an "Unknown annotation", "is at the end of the file" or "follows code on its line" message (scanned with `l4 run` on each, after the last edit).
`encoding.json` holds the `checked_with` rows that `check.sh` wrote: the writer build, and main 109 and main 116, each with the `modules_sha256` of the modules as they were at the last run.
No assertion is expected to fail, and none is.

**`srcrefs.py`** (the seat's `@ref`s carry locators and quote their lines, as every other `@ref` does):

```
$ python3 -I srcrefs.py check --refs ../../registers/source-bundle/usc05.txt *.l4
srcrefs check: 105 src: lines, 37 runs, 45 locators, 0 problems
$ python3 -I srcrefs.py check --strict ../../registers/source-bundle/usc05.txt *.l4
srcrefs check: 105 src: lines, 37 runs, 45 locators, 0 problems
```

**`l4 prove`** (`L4=<unstable build> proofs/prove.sh`; the exit status is 2 because of obligation 5):

```
unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16)
l4 prove: t5-proofs.l4
  proved   t5-proofs.l4:54:1-184  #ASSERT (earlier GREATER THAN 0 AND later AT LEAST earlier) IMPLIES ((`the increase from the two levels` OF later, earlier, tie, noneg) AT MOST (`the rise from the two levels` OF later, earlier))  (the evaluator agreed at 64 sample points, 40 of them where the premises hold)
  proved   t5-proofs.l4:59:1-170  #ASSERT (y1 AT LEAST 0 AND y1 AT MOST y2) IMPLIES ((`6303(a) days of annual leave for a leave year` OF y1, 26) AT MOST (`6303(a) days of annual leave for a leave year` OF y2, 26))  (the evaluator agreed at 64 sample points, 45 of them where the premises hold)
  proved   t5-proofs.l4:64:1-149  #ASSERT (`8415(a) annuity in dollars a year` OF pay, (`Total service` OF yrs, mos)) EQUALS ((pay TIMES (yrs PLUS ((FLOOR OF mos) DIVIDED BY 12))) DIVIDED BY 100)  (the evaluator agreed at 64 sample points)
  proved   t5-proofs.l4:69:1-382  #ASSERT (p1 AT LEAST 3000 AND p2 AT LEAST 3000 AND p3 AT LEAST 3000) IMPLIES ((`8331(1)(E) a Commissioner whose pay and years meet the text` OF (`Commissioner's pay in the last 3 calendar years` OF lastyear, p1, p2, p3), each) EQUALS (`8331(1)(E) a Commissioner whose pay and years meet the text` OF (`Commissioner's pay in the last 3 calendar years` OF lastyear, 3000, 3000, 3000), each))  (the evaluator agreed at 64 sample points, 3 of them where the premises hold)
  refuted  t5-proofs.l4:75:1-288  #ASSERT (`8331(1)(E) with the pay in cents and the comparison left at 3000` OF lastyear, (100 TIMES d1), (100 TIMES d2), (100 TIMES d3), each) EQUALS (`8331(1)(E) a Commissioner whose pay and years meet the text` OF (`Commissioner's pay in the last 3 calendar years` OF lastyear, d1, d2, d3), each)
      counterexample: lastyear = 1957, d1 = 30, d2 = 30, d3 = 30, each = FALSE
      the evaluator agrees: the assertion is FALSE there
  proved   t5-proofs.l4:78:1-295  #ASSERT (`8331(1)(E) with the pay in cents and the comparison corrected to 300000` OF lastyear, (100 TIMES d1), (100 TIMES d2), (100 TIMES d3), each) EQUALS (`8331(1)(E) a Commissioner whose pay and years meet the text` OF (`Commissioner's pay in the last 3 calendar years` OF lastyear, d1, d2, d3), each)  (the evaluator agreed at 64 sample points)
  proved   t5-proofs.l4:83:1-393  #ASSERT (earlier GREATER THAN 0 AND (`the rise from the two levels` OF later, earlier) AT LEAST 0.5) IMPLIES (((`the increase from the two levels` OF later, earlier, tie, noneg) MINUS ((`the rise from the two levels` OF later, earlier) MINUS 0.5)) AT MOST 0.05 AND (((`the rise from the two levels` OF later, earlier) MINUS 0.5) MINUS (`the increase from the two levels` OF later, earlier, tie, noneg)) AT MOST 0.05)  (the evaluator agreed at 64 sample points, 8 of them where the premises hold)
  unknown  t5-proofs.l4:88:1-314  #ASSERT (pay AT LEAST 0 AND yrs AT LEAST 0 AND (FLOOR OF yrs) EQUALS yrs AND mos AT LEAST 0 AND mos LESS THAN 12) IMPLIES ((`8415(a) my basic annuity in dollars a year` OF `no other provision of section 8415 applies`, pay, (`Total service` OF yrs, mos)) EQUALS ((pay TIMES (yrs PLUS ((FLOOR OF mos) DIVIDED BY 12))) DIVIDED BY 100))
      out of fragment: this kind of expression
coverage: 8 #ASSERT: 0 decided by evaluation, not re-proved; 8 obligations: 6 proved, 1 refuted, 1 unknown
not attempted: (the line lists the imported rules `l4 prove` followed without its safety check; omitted here)
solver: Z3 version 4.16.0 - 64 bit
prove.sh: l4 prove exited 2 (non-zero is expected: obligation 5 is refuted on purpose)
```

## Failures, sorted into loud and silent

A **loud** failure says so: the function refuses, with a reason, and `l4 batch` or the service reports the status `refused`.
(`l4 run` exits 0 on a refusing `#EVAL`, so read the status or the diagnostics, not the exit code.)
A **silent** failure returns a number or a yes or no with nothing to say it is wrong.
The silent ones deserve the attention:

| Failure | Loud or silent |
|---|---|
| ECI readings for the wrong years, an index level of zero or less, a negative pay, years or break in days, a year that is not whole, a leave year with a part of a pay period, months of service outside 0 to 11 | loud: refused |
| a plan under 5303(b) in effect, or another provision of 8415 named | loud: refused, naming it |
| the year written on an ECI reading is a label the caller types: the function checks the label against the year of the adjustment, and cannot check that the number is the Bureau's figure for that quarter | silent |
| a reading chosen for F1, F2, F20 (an input): either value gives an answer, and nothing says the other reading would differ | silent |
| `the last of the 3 calendar years` (F19) is a choice: another year gives another answer | silent |
| naming `no other provision of section 8415 applies` when one does (for instance 8415(i) at 62 with 20 years): the function answers at 1 percent | silent |
| an employee to whom 6303(b) or (f) or 6302(c) applies (findings 5 and 6): the function answers as if (a) alone governed | silent |
| average pay that is not "the largest annual rate" over 3 consecutive years, or service that includes a part of a month: the second is dropped, the first is not checked | silent |
| a pay that is the wrong unit (cents for dollars): the unit bug of obligation 5 | silent, and the reason obligation 5 exists |
| a Commissioner whose pay is for services in another capacity, counted by mistake | silent |

## Open questions for a domain expert

1. 5303(a): does "(if at all)" mean no negative adjustment (F2), and how does a tie round (F1)?
   Is the unencoded third reading of F2 (any fall gives -0.5) one anyone holds?
2. 6303(a): in a leave year with 27 pay periods, is the accrual the sum of the rates (F7)?
   Are 6303(b) and (f) the only provisions that displace (a), and does 6302(c) change the answer for a part-time employee (finding 5)?
3. 8415(a): for which retirees does a provision of 8415(b) to (n) not apply?
   Is the function right to refuse for (g), (k) and (m), which change what the inputs mean and not the percentage (F18)?
4. 8331(1)(E): what are "the last 3 consecutive calendar years" last before (F19), and is "ending after December 31, 1954" of each year (F20)?
5. Does the published citation "5 U.S.C. § 8461 referencing § 8331(1)" refer to 8401(11)(A) or 8332(i), or to 8461(n)(1) through 2105(c) (finding 1)?

## Copied modules

None. `daydate` (a library that ships with `l4`) is imported by `t5-tests-s8331e.l4` alone, for the check of F21.
