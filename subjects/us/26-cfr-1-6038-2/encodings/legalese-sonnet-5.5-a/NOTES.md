# NOTES: 26 CFR 1.6038-2(a), which form a United States person files for a foreign corporation it controls

Encoding `legalese-sonnet-5.5-a`: a single Sonnet 5.5 agent working alone from the brief of the Bommarito session, 2026-12-17.

**Status: draft, written 2026-12-17.**
No domain expert has read it against the text.
How each claim below was checked: quotations of the text, and the locators on every `@ref`, by `srcrefs.py check --refs` and `--strict` (output below);
assertion counts by `check.sh` (output below, pasted from its run, not typed);
solver verdicts by `proofs/prove.sh` (output below);
what the 1985 Federal Register page prints, by looking at the scanned page rendered from `fr50-30160-td8040.pdf` (PDF page 4, at 500 dpi), and not only at the OCR text beside it.

**Target: `main`, build 109 or later.**
Decided by Claude 2026-12-16, pending Meng's review: build 109 is the first `main` build that reads `REFUSE`, and honest abstention is part of what this encoding shows.
Written with the unstable prerelease `unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16)`; compared with `main` 1.7.116 (the build that `check.sh` picks by default, which it takes to be the newest) and with `main` 1.6.109.
The proofs target `unstable` (they use a section `GIVEN`, which `main` does not read), so `check.sh` does not run them.

## Seat

A United States person who controls a foreign corporation, asking which form to file for one annual accounting period.
Why this seat: paragraph (a) says "Every U.S. person shall make a separate annual information return", so the person to whom the law is applied is the filer.
There is no seat for the Internal Revenue Service.
The seat layer is `c6038-seat.l4`: three exported questions (does the section apply to the year; which form must I file; and what (a)(1) to (a)(3) prescribe for a taxable year ending on a given date, as the rule is written), each with `@export` and a `@desc` on every input, and the cases in `c6038-cases-seat.l4`.
The individual's question, `which form must I file`, refuses for a taxable year that began before 3 October 2018, because paragraph (m)(1) says the 2025 section does not govern it (fork F4, decided by Claude 2026-12-17, pending Meng's review), and refuses where the dates it is given do not fit together (fork F6, the same label).
After those two refusals, forks F1 and F2 change no answer of that question on consistent dates: every date the form rule can then read is on or after the start of a year that began on or after 3 October 2018, so (a)(2) gives Form 5471.
The two forks act through the exported rule as written (`what paragraphs (a)(1) to (a)(3) prescribe for a taxable year ending on this date`), which takes an end date and the reading of the year in (a)(3); F2 decides which of three end dates a caller passes to it.
Whether the person is a U.S. person (paragraph (d)) and whether the person controls the foreign corporation (paragraphs (b) and (c)) are asked as two yes/no facts and are not decided here.

## What is encoded and what is not

Encoded: the lead-in of paragraph (a) (who is obliged), paragraphs (a)(1), (a)(2) and (a)(3) (which form, by the date a taxable year ends), and, beyond the brief, paragraph (m)(1) (the taxable years the section applies to), which gates the individual's question; see finding 1.
Not encoded: paragraphs (b) to (l) and (m)(2) to (m)(5), each with a row in the coverage table.
One edition only: the annual edition revised as of 1 April 2025, the authoritative text deposited as `cfr26-1.6038-2.txt`.
The 1985 text (T.D. 8040, 50 FR 30163) is the earliest form of this paragraph deposited here, and it already reads "1963"; it is not the first publication of it, because T.D. 8040 says it adopts amendments proposed on December 19, 1983 (48 FR 56076, not deposited; 50 FR 30161, PDF page 2 of the extract), so whether the proposal read "1963" is not known.
The 1985 text is read as evidence for forks F1, F2 and F3 and is not encoded; vintages are not merged.
The 2018 revision that paragraph (m)(1) points to is not in the sources.

Modules, in reading order: `c6038-nouns.l4` (the types), `c6038-a.l4` (the rules), `c6038-seat.l4` (the seat layer, with the only `REFUSE`s a person meets), then `c6038-tests.l4` and `c6038-cases-seat.l4`, and `proofs/` (not run by `check.sh`).
Every predicate in `c6038-a.l4` is separately callable, because the proof obligations are about them.
The one `REFUSE` in `c6038-a.l4` is in `the form that paragraphs (a)(1) to (a)(3) prescribe`, which the proofs do not call.
Dates are `DATE`, built with `DATE_FROM_DMY day month year` and compared with `AT LEAST` and `LESS THAN`; no day arithmetic anywhere, so no `#EVAL` here uses `Day` or `DATE_SERIAL`.

## Levels (Bommarito's rungs; "L4" below always means the language)

Level 0, source text and provenance: every rule is under quoted `-- src:N |` lines of the deposited text, with `@ref` locators, checked by `srcrefs.py`.
Level 1, outline and cross-references: the coverage table below, one row for each paragraph of the section.
Level 2, typed quantities, dates and definitions: the dates are `DATE`s, the three forms and the two readings are enumerations, the cut-off dates are written once each.
Level 3, executable rules and solver checks: the rules run, and the three date obligations are written for `l4 prove`; today's binary answers `unknown (out of fragment: DATE)` to each, so the solver has not yet checked them.
Level 4, facts, judgment and legal weight: what the year in (a)(3) is meant to be (F1), whose year's end "such taxable year" is (F2), and whether a person (a) does not oblige files nothing (F5) are left as inputs or refusals, not decided.

## Coverage table

Line numbers are those of `registers/source-bundle/cfr26-1.6038-2.txt`.

| Row | Provision | Lines | Disposition | Where, or why not |
| --- | --- | --- | --- | --- |
| 1 | Heading of § 1.6038-2 | 2 | inert | a title; it has no rule in it |
| 2 | (a) lead-in: who must make a return | 4 | encoded | `paragraph (a) obliges the person to make a return`; the two facts it turns on are inputs |
| 3 | (a)(1) Form 2952 before December 31, 1982 | 5 | encoded | `paragraph (a)(1) applies` |
| 4 | (a)(2) Form 5471 on or after December 31, 1983 | 6 | encoded | `paragraph (a)(2) applies` |
| 5 | (a)(3) either form, on or after December 31, 1982 and before "December 31, 1963" | 7 | encoded | `paragraph (a)(3) applies`; the year is fork F1 |
| 6 | (b) Control: more than 50 percent of the voting power or value, and the chain rule | 8 | out-of-scope | the brief makes "controls the foreign corporation" an input; asked as `you control the foreign corporation at some time during its annual accounting period` |
| 7 | (b) Example (Corporations A to D) | 9-10 | out-of-scope | an illustration of control, which is an input |
| 8 | (c) Attribution rules, (c)(1) to (c)(3) and the closing sentence | 11-15 | out-of-scope | they decide control, which is an input |
| 9 | (d) U.S. person, (d)(1), (d)(2)(i), (d)(2)(ii), (d)(3) | 16-19 | out-of-scope | the brief makes "is a U.S. person" an input; asked as `you are a United States person` |
| 10 | (e) Period covered by return | 20 | out-of-scope | read as evidence for fork F2 (it says "ending with or within the United States person's taxable year"; it equates the annual accounting period with the corporation's taxable year only for a specified foreign corporation); the dates it gives rise to are inputs, and the seat refuses where the period ends after the person's year (fork F6) |
| 11 | (f) Contents of return, (f)(1) to (f)(18) | 21-60 | out-of-scope | what goes in a Form 5471, not which form is filed; the brief scopes (a) |
| 12 | (g) Financial statements | 61-68 | out-of-scope | what is attached to the return, not which form |
| 13 | (h) Method of reporting | 69 | out-of-scope | how amounts are reported, not which form |
| 14 | (i) Time and place for filing return | 70 | out-of-scope | when and where a Form 5471 is filed; it says "Returns on Form 5471 required under paragraph (a)", which bears on finding 2 |
| 15 | (j) Two or more persons required to submit the same information | 71-82 | out-of-scope | joint returns and exceptions, outside the brief's scope |
| 16 | (k) Failure to furnish information, (k)(1) to (k)(5) with the illustrations | 83-117 | out-of-scope | penalties, outside the brief's scope; the illustrations, Example 1 (a 1980 year, Form 2952) and Example 2 (a 1982 year, "Form 2952 or Form 5471"), are read as evidence for fork F1 (`src:98-113`) |
| 17 | (l) Other persons excepted from filing | 118-120 | out-of-scope | an exception to the duty to furnish information, outside the brief's scope |
| 18 | (m)(1) Applicability: taxable years beginning on or after October 3, 2018 | 121 | encoded | `paragraph (m)(1) makes this section apply to the taxable year`; `which form must I file` refuses where it is false, and `does this section apply to the taxable year` asks it alone (added beyond the brief; finding 1; fork F4) |
| 19 | (m)(2) to (m)(5) applicability of (f)(16) to (f)(18), hybrid arrangements, section 250 | 122-125 | out-of-scope | they date the later paragraphs of (f), not (a) |
| 20 | Citation line, T.D. 8040 and fourteen later documents | 126 | inert | a source credit |

Row counts by disposition: encoded 5 (rows 2, 3, 4, 5 and 18), inert 2 (rows 1 and 20), out-of-scope 13 (rows 6 to 17 and row 19), deferred 0; 20 rows in all.
Rows 2 to 5 are the brief's scope, paragraph (a) and its paragraphs (1) to (3); row 18 is the extra question.

## Fork register

Each fork is an input of the seat layer unless it says otherwise: a person chooses a value, and the encoding does not take one for them.
Every one is tested at both values (`c6038-tests.l4`, `c6038-cases-seat.l4`).

**F1. The year printed in paragraph (a)(3).** Input `how to read the year printed in paragraph (a)(3)`, two values.

- `as written: 1963`. Text supporting it: (a)(3) is printed "on or after December 31, 1982 and before December 31, 1963" (`src:7`), and the 1985 page prints the same words (`src:fr50-30163:57-60`); on the scanned page the last digits are 1963 (the 6 is plainly a 6, unlike the 8 of "1983" in (a)(2), four lines above, and of "1982" on the line above). Under this reading no date satisfies (a)(3), because its upper bound is before its lower bound. A taxable year ending on or after 31 December 1982 and before 31 December 1983 is then covered by none of (a)(1) to (a)(3), and the encoding refuses.
- `a misprint for 1983`. Text supporting it, from inside the section: the second illustration under (k)(5) takes a calendar-year taxpayer and a calendar-year foreign corporation "in or with respect to the 1982 taxable year", so a year ending 31 December 1982, says M "did not file Form 2952 or Form 5471" for it and has M file "a complete Form 5471" for the 1982 annual accounting period (`src:98`, `src:113`); that is the answer (a)(3) gives for a year ending 31 December 1982 if its upper bound is 1983, and it is no answer at all as written. And, from the paragraphs themselves: (a)(1) ends at "before December 31, 1982" (`src:5`) and (a)(2) begins at "on or after December 31, 1983" (`src:6`), so exactly the dates from 31 December 1982 to 30 December 1983 are left over; (a)(3) begins "on or after December 31, 1982", the first of them (`src:7`), and with 1983 as its upper bound it ends on the day before (a)(2) begins, so (1), (2) and (3) then cover every date exactly once; the paragraph's own purpose (a form for the dates between the other two) can be read only if its upper bound is 1983. Other years do not do this: 1982 makes (a)(3) empty again, 1984 makes it overlap (a)(2) for a year. The same text carries other one-character print slips, in the illustrations under (k)(5): "On June 1, 1961" in Example 1, between 15 March 1981 and 30 November 1981 (`src:99`); "section 8038(c)" and "section 8038 (b)" in the same example, for section 6038 (`src:111`); "On March 15, 1983. M filed" in Example 2, a full stop for a comma (`src:113`); the eCFR aid text carries the first two as well. So a slip of a digit in (a)(3) would not be alone in the section; that is no proof that it is one. A possible source of the slip, which is a guess and not text: the 1985 paragraph (a) a few lines above (`src:fr50-30163:38-39`) says "beginning after December 31, 1962", so the digits 1962 and 1963 are in the paragraph's neighbourhood.
- Taken: no default; the seat asks. The gap is met by the exported rule as written, `what paragraphs (a)(1) to (a)(3) prescribe for a taxable year ending on this date`, which refuses under `as written: 1963` with the reason that none of (a)(1), (a)(2) and (a)(3) applies to the date, so the text prescribes no form for it. The individual's question, `which form must I file`, does not reach the gap: it refuses first, under (m)(1), for every year that ends in the gap (fork F4).

**F2. Whose year's end "such taxable year" is.** Input `which year's end paragraphs (a)(1) to (a)(3) test`, three values (the third added after the adversarial review of 2026-12-17).
The 2025 text says "if such taxable year ends" in each of (1) to (3) (`src:5-7`) but the lead-in that gave "such taxable year" something to refer to is gone (finding 2).

- `the United States person's taxable year`. Text supporting it: the 1985 lead-in reads "The return shall be made, with respect to annual accounting periods ending with or within the United States person's taxable year, on—" (`src:fr50-30163:49-52`), after which "such taxable year" can only be the person's; paragraph (e) in 2025 still says the information is furnished "for the annual accounting period of the foreign corporation ending with or within the United States person's taxable year" (`src:20`).
- `the foreign corporation's annual accounting period`. Text supporting it: in the 2025 text, the only year-like thing paragraph (a) names before (1) is "each annual accounting period" and "such annual accounting period" (`src:4`), and (1) to (3) follow directly. The brief's own seat question is put in terms of the period.
- `the foreign corporation's taxable year`. Text supporting it: paragraph (m)(1) speaks of "taxable years of foreign corporations" (`src:121`), and paragraph (e) says the annual accounting period "is the annual period on the basis of which that corporation regularly computes its income in keeping its books", treating the corporation's taxable year as its annual accounting period only "in the case of a specified foreign corporation (as defined in section 898)" (`src:20`). So the period and the corporation's taxable year coincide only for a specified foreign corporation, and "such taxable year" read as the corporation's own year is a third candidate, the year (m)(1) keys on, distinct from the period the seat asks for in the second reading.
- The three readings give different forms in the rule as written when the dates they name fall on different sides of a cut-off date. After F4 and F6, they change no answer of `which form must I file` on consistent dates, because every date the form rule can read is then on or after the start of a year that began on or after 3 October 2018 and (a)(2) covers it; F2 decides which end date a caller passes to the exported rule as written, and is checked on the helper that makes the choice (`c6038-cases-seat.l4`, sections "Whose year's end is tested"). On inconsistent dates the seat refuses (F6).
- Taken: no default; the seat takes all three dates and asks which one is tested.

**F3. Whether (a)(1) has a lower bound.** Not an input.
The 2025 text of (a)(1) has none: "if such taxable year ends before December 31, 1982" (`src:5`), so a period ending in 1960 is covered and the text prescribes Form 2952.
The 1985 text confined the whole section to annual accounting periods "beginning after December 31, 1962" (`src:fr50-30163:38-39`), in (a) and in the heading of the section; the 2025 text has neither.
Taken: the 2025 text as it reads (the brief's test of a period ending in 1960 expects Form 2952 and asserts it); the 1985 bound is a different vintage and is not encoded.
Whether the omission is deliberate, and whether a year beginning before 1963 is within the section, I did not establish.

**F4. Whether the form question refuses where paragraph (m)(1) disapplies the section.** Not an input.
Decided by Claude 2026-12-17, pending Meng's review (the Bommarito session's lead decided it on my hand-back): `which form must I file` refuses whenever (m)(1) says the 2025 section does not govern the year, and the reason says which revision does: 26 CFR 1.6038-2 (revised as of April 1, 2018), which is not in the sources.
The brief's rule "never return a form the text does not prescribe" decides it: for a year beginning before 3 October 2018 the 2025 text prescribes no form; it points elsewhere.
My first reading (assumed, not ruled) was the other one: answer on the terms of (a)(1) to (a)(3) alone, as the brief scopes the question, and leave (m)(1) to a separate question; that was replaced.
Paragraphs (a)(1) to (a)(3) stay callable as the rule as written, over the date a taxable year ends (`what paragraphs (a)(1) to (a)(3) prescribe for a taxable year ending on this date`): that is what the F1 tests and the three proof obligations use, and it is not an answer to anyone's question.
The order of the refusals is: not a United States person, does not control, year not governed by (m)(1), the dates do not fit together (F6), then the gap; each has its own reason.

**F5. A person paragraph (a) does not oblige.** Not an input.
Where the person is not a United States person, or does not control the foreign corporation at any time during the period, the seat refuses, with a reason that names (a) and is neither (m)(1)'s nor the gap's.
The text of (a) says who must file and is silent on what anyone else files, so the answer is a refusal and not "no return is required" (the guide's rule for a duty whose condition is unmet is case by case; this is the case-by-case choice).

**F6. Whether the dates the person gives fit together.** Not an input.
Decided by Claude 2026-12-17, pending Meng's review (the Bommarito session's lead ruled that the seat check this, on the adversarial review's finding that a year beginning 1 January 2019 with a person's year ending 30 December 1982 was answered Form 2952).
After the (m)(1) check, `which form must I file` refuses when (i) the foreign corporation's taxable year ends before it begins, (ii) its annual accounting period ends before that year begins, or (iii) its annual accounting period ends after the end of the person's taxable year, which paragraph (e) rules out because the information is furnished for the period "ending with or within the United States person's taxable year" (`src:20`).
They are checked in that order, each with its own reason, and together they put every end date the form rule can read (the person's year, the period, the corporation's year) on or after the day the corporation's year begins.
A one-day period is allowed: an end date equal to the begin date is not refused (the first and the last day of a year both count; the lead's wording was "on or before", and I took the strict comparison, which refuses only an end that is before the beginning).
No upper bound is checked: the text I read does not fix how long a taxable year is (a 52 or 53 week year, a short period, "a period of less than one year" in (e), `src:20`), and no answer depends on it, because any end date on or after the start of a governed year is after 31 December 1983.
Not checked: that the corporation's period end lies within a year of the person's year end, and that the corporation's year contains its period end.
What the rule guarantees: on consistent dates a year the section governs gets Form 5471 under every value of F1 and F2 (tested: 4 date sets, 2 readings of 1963 and 3 of F2, all Form 5471).

No ambiguity was found in the three comparators themselves: "before" is strict and "on or after" is inclusive, in the text's own words, and each edge is tested on both sides and at the edge.

## Answer table

Each cell is the form that paragraphs (a)(1) to (a)(3) prescribe for a taxable year ending on the date, with the paragraph that does it: the rule as written, `what paragraphs (a)(1) to (a)(3) prescribe for a taxable year ending on this date`.
"refuses" means no paragraph covers the date and the encoding says so.
Through the individual's question, `which form must I file`, every row but the last refuses under (m)(1), because a year ending then began before 3 October 2018; the last row gets Form 5471 if the year began on or after that date.
Tested in `c6038-tests.l4`, section "The form the text prescribes", and in `c6038-cases-seat.l4`.

| Taxable year ends | As written (1963) | If 1963 is a misprint for 1983 |
| --- | --- | --- |
| 30 June 1960 | Form 2952, (a)(1) | Form 2952, (a)(1) |
| 30 December 1982 | Form 2952, (a)(1) | Form 2952, (a)(1) |
| 31 December 1982 | refuses (the gap) | either Form 5471 or Form 2952, (a)(3) |
| 30 June 1983 | refuses (the gap) | either Form 5471 or Form 2952, (a)(3) |
| 30 December 1983 | refuses (the gap) | either Form 5471 or Form 2952, (a)(3) |
| 31 December 1983 | Form 5471, (a)(2) | Form 5471, (a)(2) |
| 1 January 1984 | Form 5471, (a)(2) | Form 5471, (a)(2) |
| 2 October 2019 | Form 5471, (a)(2) | Form 5471, (a)(2) |

Every row of the table was run (`#ASSERT` in `c6038-tests.l4`), not only read off the text.

## What the text turns out to say

1. **Paragraph (m)(1) of the 2025 text, and T.D. 8040's own effective dates: on the deposited evidence the "1963" gap may never have governed anyone, in 1985 or in 2025.**
   (m)(1) reads "This section applies to taxable years of foreign corporations beginning on or after October 3, 2018. See 26 CFR 1.6038-2 (revised as of April 1, 2018) for rules applicable to taxable years of foreign corporations beginning before such date." (`src:121`).
   A year beginning on or after 3 October 2018 ends after 31 December 1983, so (a)(2) always covers it, whichever way "1963" is read: in the 2025 text the gap can never bite, and (a)(1) and (a)(3) govern no year.
   T.D. 8040's DATES paragraph (50 FR 30160, PDF page 1 of the deposited extract `fr50-30160-td8040.pdf`, right column; read on the scanned page, since the deposited text layer covers page 30163 only) says: "DATES: Effective August 24, 1985. The amendments under section 6038 with respect to penalties are applicable for information required with respect to annual accounting periods of the foreign corporations ending after September 3, 1982. The remaining amendments under setion [sic] 6038 are applicable for taxable years beginning after August 23, 1985. The amendments under section 6038A are applicable for taxable years beginning after December 31, 1983."
   The revised paragraph (a) is not a penalty provision, so on its face it is among "the remaining amendments", which apply only to taxable years beginning after 23 August 1985; every such year ends after 31 December 1983, and (a)(2) covers it. On that reading the gap in the 1985 text could not bite either. (The DATES paragraph does not list paragraphs; that (a) is one of "the remaining amendments" is my reading.)
   What is known: the text of (m)(1); the text of the DATES paragraph; that the 1985 text of (a), on page 30163, has (1), (2) and (3) with "1963"; that T.D. 8040 "adopted" amendments proposed on December 19, 1983 (48 FR 56076; 50 FR 30161).
   What is not known: what paragraph (a) read before T.D. 8040, which is the text that would have governed years ending in 1982-83 until the 1985 amendments applied, and is not deposited (whether it had (1) to (3), a Form 2952 and Form 5471 split, or "1963"); whether the 1983 proposal read "1963"; what later revisions did to (a)(3); whether the April 2018 revision prints it; and so whether any taxpayer was ever governed by the gap.
   I cannot say it never did; I can say that nothing deposited shows that it did.
   The misprint matters only in a vintage that governs a year ending in 1982-83, and the deposited evidence does not show that the 1985 text is one.
   So `which form must I file` refuses for a year that began before 3 October 2018, naming the 2018 revision (fork F4, decided by Claude 2026-12-17, pending Meng's review).
   Asserted: `c6038-tests.l4`, section "Paragraph (m)(1)" and the three assertions after it, and `c6038-cases-seat.l4`, the sections on the year the section applies to and on a year it does not.
2. **The 2025 paragraph (a) has lost the lead-in that made (a)(1) to (a)(3) read.**
   The 1985 text has, after the sentences that survive, "The return shall be made, with respect to annual accounting periods ending with or within the United States person's taxable year, on—" (`src:fr50-30163:49-52`), and then (1), (2) and (3).
   The 2025 text has none of that sentence: (a) ends with "at any time during such annual accounting period." (`src:4`), and (1) to (3) follow as three paragraphs with no verb and with "such taxable year" referring to nothing (the deposited XML has them as three `<P>` elements beside the one that holds (a), not inside it).
   The 2025 (a) also lacks three other things the 1985 (a) has: "beginning after December 31, 1962", "for an uninterrupted period of 30 days or more", and the sentence excusing a corporation "defined in section 1504(d) of the Code which makes a consolidated return" (`src:fr50-30163:36-49`).
   I did not establish which later document removed them: the citation line of the 2025 text (`src:126`) lists fourteen later documents after T.D. 8040, none deposited.
   The operative paragraphs after (a) speak only of Form 5471 ("The return on Form 5471 shall contain", (f), `src:21`; "Returns on Form 5471 required under paragraph (a)", (i), `src:70`); Form 2952 appears elsewhere in the section only in the illustrations under (k)(5) (`src:99`, `src:111`, `src:113`). That fits finding 1: the Form 2952 limbs of (a) are historical.
3. **The "1963" is in both texts.** It is printed on the 1985 page (checked on the scanned page, not only on the OCR) and in the 2025 edition.
   What this establishes is that the two deposited texts agree; it does not establish what the amendments in between did to (a)(3), or whether the 2018 revision prints 1963 too.
4. **A period ending in 1960 gets Form 2952 as the 2025 text reads** (fork F3). Asserted.
5. **The section has other print slips in its illustrations.**
   Example 1 under (k)(5) says the district director mailed notice "On June 1, 1961", between a return filed 15 March 1981 and a Form 2952 filed 30 November 1981 (`src:99`), and refers to "section 8038(c)" and "section 8038 (b)" where section 6038 is meant (`src:111`); Example 2 has "On March 15, 1983. M filed" (`src:113`).
   They are observed in the deposited text and in the eCFR aid text; I did not check them against any other copy.
   They bear on F1 only as a reason not to assume the text was proofread digit by digit.
6. **The illustrations under (k)(5) agree with the 1983 reading and not with the text as written.**
   Example 1 is a 1980 year with Form 2952 (`src:98-99`), which (a)(1) covers.
   Example 2 is a 1982 year of a calendar-year taxpayer and corporation, for which it speaks of "Form 2952 or Form 5471" and has the taxpayer file Form 5471 (`src:113`); only (a)(3) read with 1983 gives "either" for a year ending 31 December 1982.
   I found no illustration that supports the text as written.
   These are illustrations, not operative text, and Example 2 does not say which paragraph it relies on.
7. **The Form 2952 and Form 5471 titles** are quoted in (1) and (2) (`src:5-6`); they are not used by the rules.

## What `check.sh` prints

Target `main`.
Run with the unstable prerelease as `L4`, with `XDG_DATA_HOME` pointing at an empty folder so that a copy of the library in the user's data folder cannot be picked up (without it `l4` prints a "Multiple differing copies of module" notice on this machine that is not a diagnostic of the encoding), and `JL4_LIBRARY_PATH` unset.
The main build it compared with is the one on the second line of each output.

With the default `main` build (the newest one `check.sh` found):

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.116 (main, e6f53e1, 2026-12-14)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
c6038-a.l4                                     0         0       0        0         0 |      0         0       0        0  same
c6038-cases-seat.l4                            0        72       0        0         0 |      0        72       0        0  same
c6038-nouns.l4                                 0         0       0        0         0 |      0         0       0        0  same
c6038-seat.l4                                  0         0       0        0         0 |      0         0       0        0  same
c6038-test-independent.l4                      0       173       0        0         0 |      0       173       0        0  same
c6038-tests.l4                                 0        71       0        0         0 |      0        71       0        0  same
TOTAL (6 modules)                              0       316       0        0           |      0       316       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.7.116 (main, e6f53e1, 2026-12-14), clean=true
```

With `L4_MAIN_BUILD=109`, the build from which `REFUSE` is read:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.109 (main, 4c887e0, 2026-11-04)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
c6038-a.l4                                     0         0       0        0         0 |      0         0       0        0  same
c6038-cases-seat.l4                            0        72       0        0         0 |      0        72       0        0  same
c6038-nouns.l4                                 0         0       0        0         0 |      0         0       0        0  same
c6038-seat.l4                                  0         0       0        0         0 |      0         0       0        0  same
c6038-test-independent.l4                      0       173       0        0         0 |      0       173       0        0  same
c6038-tests.l4                                 0        71       0        0         0 |      0        71       0        0  same
TOTAL (6 modules)                              0       316       0        0           |      0       316       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.6.109 (main, 4c887e0, 2026-11-04), clean=true
```

`l4 run` on every module prints no `DiagnosticSeverity_Error` and no `_Warning`.
No assertion is expected to fail (`expected_failed` is empty): there is no test file that is meant to be red.
I did not run `L4_MAIN_BUILD=98`, because the encoding uses `REFUSE`, which build 98 does not read (the brief's target is build 109 or later).

Mutations: the tests, the cases and the independent tests were run against a copy of the rules with one deliberate change at a time, thirteen changes in all; each made at least two assertions fail or refuse across the three files: (a)(1) made `AT MOST` (13); (a)(2) made strict (11); the lower edge of (a)(3) made strict (7); the corrected year made 1984 (7); the as-written year made 1983 (26); the first two values of the F2 helper swapped (7); its third value swapped (2); the (m)(1) date made 3 October 2019 (55); the (m)(1) comparison made strict (19); each of the three consistency checks of F6 removed in turn (3, 2 and 2); the (m)(1) refusal removed from the seat (43). So the tests are not restating the code.

The quotations and `@ref` locators, `srcrefs.py check --refs` then `--strict`, run in this folder with `../../registers/source-bundle/cfr26-1.6038-2.txt` as the raw file:

```
srcrefs check: 12 src: lines, 7 runs, 9 locators, 0 problems
srcrefs check: 12 src: lines, 7 runs, 9 locators, 0 problems
```

## Proofs

`proofs/prove.sh` copies the modules and `proofs/c6038-proofs.l4` into a fresh directory and runs `l4 prove` there.
The proofs target `unstable`; the binary was `unstable-20261216-c9fac6b`.
Output:

```
l4 prove: c6038-proofs.l4
  unknown  c6038-proofs.l4:17:1-62  #ASSERT NOT (`paragraph (a)(3) applies` OF d, `as written: 1963`)
      out of fragment: DATE
  unknown  c6038-proofs.l4:22:1-88  #ASSERT (`how many of paragraphs (a)(1) to (a)(3) apply` OF d, `as written: 1963`) AT LEAST 1
      out of fragment: DATE
  unknown  c6038-proofs.l4:25:1-89  #ASSERT (`how many of paragraphs (a)(1) to (a)(3) apply` OF d, `a misprint for 1983`) EQUALS 1
      out of fragment: DATE
  decided  c6038-proofs.l4:28:1-111  #ASSERT (`how many of paragraphs (a)(1) to (a)(3) apply` OF (DATE_FROM_DMY OF 31, 12, 1982), `as written: 1963`) EQUALS 0
      by evaluation: assertion satisfied
  decided  c6038-proofs.l4:29:1-114  #ASSERT (`how many of paragraphs (a)(1) to (a)(3) apply` OF (DATE_FROM_DMY OF 31, 12, 1982), `a misprint for 1983`) EQUALS 1
      by evaluation: assertion satisfied
coverage: 5 #ASSERT: 2 decided by evaluation, not re-proved; 3 obligations: 0 proved, 0 refuted, 3 unknown
not attempted: well-definedness obligations that no #ASSERT asks for; #ASSERTs in imported files
(l4 prove exit status 3)
prove.sh: PASS (3 unknown, out of fragment: DATE; 2 decided, satisfied)
```

What each line is:

- Obligation 1 (line 17 of the proofs file): as written, no date satisfies (a)(3)'s condition. Verdict: `unknown`, `out of fragment: DATE`.
- Obligation 2 (line 22): as written, some date is covered by none of (a)(1) to (a)(3). `l4 prove` proves universal claims, so the obligation is written as its denial, "every date is covered by at least one", whose wanted verdict is `refuted` with a date as the counterexample. Verdict: `unknown`, `out of fragment: DATE`.
- Obligation 3 (line 25): if 1963 is a misprint for 1983, every date is covered by exactly one of (a)(1) to (a)(3). Verdict: `unknown`, `out of fragment: DATE`.
- The two ground witnesses (lines 28 and 29) are decided by the evaluator and say the same things at 31 December 1982: covered by none as written, by exactly one if 1983.
  They are evidence for one date, not a proof for all dates.

No date has been rewritten as a number to get a proof.
When `l4 prove` reads `DATE`, the same file should be run again; the verdicts wanted are: obligation 1 `proved`, obligation 2 `refuted` (counterexample 31 December 1982 or any date up to 30 December 1983), obligation 3 `proved`.
By hand, those three claims follow from the three comparisons in the code and from the edges tested in `c6038-tests.l4`, but nothing but the evaluator has checked them.

## Departures from the commons guide, ordered by the brief

The commons guide (section 5) says to write `Date day month year`, and to use no `REFUSE`, `#ASSERT REFUSED` or `BECAUSE`, so that the stable binary reads the file.
The brief for this encoding sets both aside: dates are built with `DATE_FROM_DMY` (`l4 prove` cannot reason about `Date` or `YMD`), and `REFUSE` and `#ASSERT REFUSED ... BECAUSE` are used (build 109 reads them, build 98 does not).
The `BECAUSE` of an `#ASSERT REFUSED` is on the line after it, indented, which is the one continuation `l4` allows.
Nothing in this encoding uses `ASSUME`, `TYPICALLY`, `SUBJECT TO` or `BUT WITH` (the last is not read by `main`).

## Open questions for a domain expert

1. Is the "1963" in (a)(3) a misprint, and for what year? What does the revision of 26 CFR 1.6038-2 as of April 1, 2018 (which (m)(1) points to) print in (a)(3), and in the lead-in of (a)?
2. Whose year's end is "such taxable year" in the 2025 text: the person's taxable year, or the foreign corporation's annual accounting period?
3. Which later document removed the lead-in "The return shall be made ... on—" and the words "beginning after December 31, 1962"? Was the removal meant to leave (1) to (3) as they now read?
4. What did paragraph (a) read before T.D. 8040, which is the text that would have governed years ending in 1982-83, and what did the proposal of December 19, 1983 (48 FR 56076) read? Neither is deposited. T.D. 8040's DATES paragraph suggests the revised (a) applied only to taxable years beginning after August 23, 1985, which would mean the 1985 text never governed a year ending before 1984; so encoding the 1985 vintage is not work to start until the earlier text is fetched and it is known which text governed 1982-83.
5. Is refusing under (m)(1) the right answer for a year that began before 3 October 2018 (fork F4, decided by Claude, pending Meng's review)?
6. Is the consistency rule of fork F6 the right one (decided by Claude, pending Meng's review)?

## Independent tests: call-shape edits

`c6038-test-independent.l4` was written by a separate test author before the encoding was opened, and is committed in d04a006b5 with 173 assertions.
After the review, the encoder changed its call shape and no expected value: the 67 calls of `which form must I file` each have one more date, the end of the foreign corporation's taxable year, inserted after the end of its annual accounting period (a copy of that date), and the 10 calls of `the date that paragraphs (a)(1) to (a)(3) test` each have a copy of their second date inserted as the new third argument.
Under those values the answers are the original ones, and all 173 assertions pass.
Two comment lines were added under the file's argument-order lines to say this.

## Copied modules

None. This encoding imports only `daydate` from the standard library.
