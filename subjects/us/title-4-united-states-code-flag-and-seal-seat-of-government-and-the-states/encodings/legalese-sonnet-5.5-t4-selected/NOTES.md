# NOTES: selected sections of Title 4 of the United States Code, row `legalese-sonnet-5.5-t4-selected`

**Use [`legalese-sonnet-5.6-title4`](../legalese-sonnet-5.6-title4/NOTES.md) instead, if you are new here** (note of 28 December 2026).
That row covers all 47 sections and mends the faults below.
This one stays as it was, for anybody who already uses it.
Readers have found that its questions answer wrongly, or without a warning, in these cases:

- **Sections 105 and 106:** a support activity in the Capitol that a law printed as a note after section 105 exempts from sales tax; aircraft fuel, landing charges and old leases at a civil airport that the United States owns (note after section 104); and pay or a pension that section 111, 113, 114 or 115 keeps from the State that asks.
- **Section 107:** a purchase before 3 September 1954 by a member of the Air Force or the Marine Corps.
- **Section 3:** a flag of another country, on one of the two readings of the definition; and an act before 5 July 1968, when the section also punished mutilation.
- **Section 114:** a Member of Congress whom a State counts as its resident although section 113 forbids it.
- **Section 120:** a provider that used the database of the State itself, which section 119(c) protects and this question does not mention; a bill issued before an assignment was changed under section 121; and any day after a judgment that section 125 describes.

These are the known ones, and there are probably others.

STATUS: draft. No domain expert has read this encoding against the statute.
Three checks by other hands have run against it, and section 13 says what each changed: an independent test pass (`t4-test-independent.l4`, written by another session before it read the encoding), an adversarial review of the encoding (13 findings), and a second reader of the changes that answered them.
This text describes the encoding after the changes of 2026-12-17 that answered both; every reading taken in them is decided by Claude 2026-12-17, pending Meng's review.
Written 2026-12-17 by one Sonnet 5.5 agent working alone from a brief (two files, `brief-e2-title4.md` and `brief-common.md`, that are not part of this deposit), against release point Public Law 119-142 of the United States Code.

**Target compiler: `main`, build 109 or later** (decided by Claude 2026-12-16, pending Meng's review: build 109 is the first `main` build that reads `REFUSE`).
Every module was run with the `unstable` prerelease `unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16)` and with two `main` builds, `1.6.109 (main, 4c887e0, 2026-11-04)` and `1.7.117 (main, d5d1d05, 2026-12-17)`; section 8 has the output.
It is not written for build 98 and does not run there (no `REFUSE`).
`JL4_LIBRARY_PATH` was unset throughout.
The proofs in `proofs/` target `unstable`, because `l4 prove` is not in `main` and the proofs read section `GIVEN`s, which `main` rejects; `check.sh` does not run that folder.

**The source** is `../../registers/source-bundle/usc04.txt`, a plain-text rendering of the OLRC's USLM XML made by a converter script (`usc04.meta.json` records it, sha256 `5afb1f44edc54784a87231b9ca1cc8ae32dae0bfc9e0f0b8e7f0a5b6a77ff0c8`).
**The notes** the encoding relies on or reports are copied mechanically from the same XML into two more files of the source bundle, `usc04-notes.txt` (from the release point's `usc04.xml`; the zip's sha256 is the one `usc04.meta.json` records) and `usc18-notes-3559-3571.txt` (from the Title 18 deposit's release point, 119-121), each with its meta file. A note is not part of the text of the title; where a rule rests on one, it quotes it and cites it as `src:usc04-notes:N`.
Title 4 is enacted into positive law, so the text is legal evidence of the law (1 U.S.C. 204); this row has not been checked against the official XML.
Every `-- src:N | ...` line in the modules is a slice of line N of that file, copied by a script (not typed), and `srcrefs.py` checks it (section 8).
Section 3 is a single line (line 26) of 2,088 characters, so its quotations are word-boundary slices of that one line.

## 1. Seats, and what is encoded

## Seats

One seat for each unit, each the individual to whom the law is applied (`encoding.json` records them):

| unit | module | seat | the question |
| --- | --- | --- | --- |
| ss 1-2, the stars of the flag | `t4-flag-stars.l4` | a person making or displaying the flag | "How many stars does the flag have on date D?" "On what date does the star for a State admitted on date A take effect?" |
| s 3, the flag in the District of Columbia | `t4-flag-in-dc.l4` | the person who did the act | "Is what I did a misdemeanor under section 3, and what is the most it can be punished by?" |
| ss 105-107, 109, 110, State taxes in Federal areas | `t4-federal-areas.l4` | a taxpayer | "May the State levy its sales or use tax, or its income tax, on this sale, use or income of mine, although it was in a Federal area?" The exported questions ask what the text answers: whether sections 105 to 110 *give the State the power* (TRUE: they do; FALSE: these sections do not give it, which is not a bar), and whether section 105(a) or 106(a) *says* the Federal area is no ground for relief from a tax the State levied (TRUE: it says so; FALSE: it does not say so, which is not a statement that the Federal area is a ground for relief; a refusal where the subsection does not speak at all: fork F40). |
| s 114, retirement income | `t4-retirement-income.l4` | a retiree | "May State S tax this retirement income of mine?" |
| ss 116, 119(a), 120, 121, 124, the safe harbor | `t4-mobile-sourcing.l4` | a home service provider | "Am I held harmless in State S on a customer bill issued on date D?" |

The guide (section 3) asks for a seat layer as a separate module that imports the longer modules.
Here each unit's module holds both the rules and the exported questions, in a closing `§` section called "The ... questions", because the brief fixes five units, each its own module after the shared one, and no longer encoding of Title 4 exists to layer over.
No official gets a seat: the Secretary of a department (s 107(b)), the President (s 10), a taxing jurisdiction (s 121) and the court (s 3) appear only as what they mean for the person in the seat, and as inputs.

The guide also asks for plain inputs, one for each fact the person can state.
These questions take records of facts, one `BOOLEAN` field for each alternative the text lists (the shared types are all in `t4-nouns.l4`), with an `@desc` on each record that says what the person is asked, because section 3 alone has 64 `BOOLEAN` leaves about the act (besides its three readings and the three facts the fine takes).
That is the house form 1 of the `writing-l4-rules` skill and the resolution the skill asks for, and a departure from the guide's form (section 9 below).

## What is encoded

Sections 1 and 2 (the 48 stars as enacted, one star added on each admission, effective on "the fourth day of July then next succeeding such admission"); section 3 in full (the three limbs, the definition, the punishment, and, as an input, whether 18 U.S.C. 3571 raises its fine, which takes 18 U.S.C. 3559(a)(8), 3571(b)(1), (4), (6), (c)(1), (4), (6) and (e) from the Title 18 deposit); sections 105, 106, 107, 109 and 110; section 114(a), (b)(1) to (4), the closing sentences of (b)(1), and (e); section 116 (what sections 116 to 126 apply to and what they do not reach); section 120, with sections 119(a), 121 and 124 as far as sections 116 and 120 need them.
Three dates limit what is answered: section 114 applies to amounts received after 31 December 1995, sections 116 to 126 only to customer bills issued after 1 August 2002, and 18 U.S.C. 3571, which gives the $5,000 reading of section 3's fine, only to offenses committed from 1 November 1987.
It is **not** an encoding of Title 4: 47 sections are in the bundle, and this encodes sections 1, 2, 3, 105, 106, 107, 109, 110, 114, 116, 120 and parts of 119, 121 and 124 (section 114 without its never-enacted (c) and (d), section 119 only as an input, section 121 only its deeming and the date of a binding notice not complied with, section 124 only paragraphs (4), (5), (9) and (12)).
Section 10 is read and answered in section 4 below and is not encoded.

Modules, in the order to read them:

| file | what it holds |
| --- | --- |
| `t4-nouns.l4` | `DECLARE` only: 30 records and 3 enumerations, 241 fields (226 `BOOLEAN`, 6 `NUMBER`, 1 `MAYBE DATE`, 1 `DATE`, 7 records or enumerations), grouped by unit. Four of the records hold the readings (`Readings of section 3`, `... of sections 105 to 110`, `... of section 114`, `... of section 120`): one `BOOLEAN` for each question the text leaves open, named for the question. |
| `t4-flag-stars.l4` | ss 1-2. Five exported questions. The date section 2 gives is computed by a function with no refusal, `the fourth day of July next succeeding the admission`, which the exported question calls after refusing; obligation 1 is stated over it. |
| `t4-flag-in-dc.l4` | s 3. Two exported questions. |
| `t4-federal-areas.l4` | ss 105-107, 109, 110. Four exported questions. |
| `t4-retirement-income.l4` | s 114. Two exported questions. Imports `t4-federal-areas.l4` for `the tax is an income tax` (s 114(b)(2) points at s 110(c)). |
| `t4-mobile-sourcing.l4` | ss 116, 119(a), 120, 121, 124. Two exported questions. |
| `tests-flag-stars.l4`, `tests-flag-in-dc.l4`, `tests-federal-areas.l4`, `tests-retirement-income.l4`, `tests-mobile-sourcing.l4` | the assertions: 90, 213, 218, 181 and 416, 1118 in all. |
| `t4-test-independent.l4` | the independent test pass: 1818 assertions written by another session from the brief and the source before it read this encoding. I changed only its call shapes (section 13 lists each kind of edit) and no expected value. |
| `proofs/t4-proofs.l4`, `proofs/prove.sh` | the proof obligations of the brief, obligation 4 in ten parts (section 8). |

How the tests were made: for each definition made of lists, the expected values come from the structure of the text, and the leaf cases were generated from that structure by a throwaway script that is not kept here (for a list joined by "or", each member alone gives `TRUE` and none gives `FALSE`; for a list joined by "and", each member missing on its own gives `FALSE`; under a "not" or "except", the leaf true gives `FALSE`; leaves the rule does not read are true together and change nothing).
The composite cases (the brief's scenarios) were written by hand from the text.
No expected value is copied from the encoding's output.
Each reading of the text that the encoding takes as an input is tested with both values, in a section of its own at the end of the test file of its unit (`tests-flag-in-dc.l4` for F5, F6, F8 and the fine's person facts; `tests-federal-areas.l4` for F14 and F15; `tests-retirement-income.l4` for F22, F24, F26 and F43; `tests-mobile-sourcing.l4` for F28, F34, F45, F46, F51 and F54, both sides of section 116(a) and of each exception of (b) and (c), and both sides of the application dates of F44 and F47, the latter in `tests-retirement-income.l4`).
Each test file except `tests-flag-stars.l4` opens with builder functions of the form ``A record true only for (LIST "word")``, written by the same script, so that a case names the fields that are true and a reader never counts positions; the fields are looked up by name, so reordering a `DECLARE` cannot change a case.

I mutated the rules by hand, in a scratch copy, to see that the tests can fail: the 1940 edge, the section 109 exclusion and the authorized-purchaser test (federal areas); the 10-year edge, the annual frequency, "resident or domiciliary" and the adjustment safe harbour (section 114); 18 and 6 months, "later of", "until", the 9-digit edge, the rebuttal and the designation duty (section 120); the fine and day edges, the $100 figure, a dropped alternative, the District of Columbia gate, the First Amendment refusal and one leaf of the definition (section 3).
Every mutation made at least one assertion fail.
After the changes of 2026-12-17 I ran eighteen more, one at a time on a scratch copy, over the new code: the section 121 deeming without the provider and enhanced zip code conditions; the date guard of the exported question; a database not yet provided read as never; the binding notice ignored; each of the readings F5, F6, F8, F14, F15, F22, F24, F26, F28 and F43 ignored in turn; the individual or organization, and the death, ignored in the 3571 figure; one refusal of the 105(a) relief question; and the 1947 message merged with the earlier years'.
A further set, on the second round's code, moved or removed each of the three application dates, ignored the month-end reading, and built the carried-over day one too far; all 10 made at least one assertion fail.
A third, on the pending-limb answers, the range across 30 July 1947 and the binding notice, refused or always answered where this answers one way, removed the range test and ignored the notice reading; all 5 made at least one assertion fail.
A fourth, on section 116, stopped asking (a), (b) or (c); ignored the levy by a taxing jurisdiction, the words that may qualify the fixed charge and the reading of (c) on the harbor; dropped the proviso of (b)(3); and dropped one condition of (b)(4), one kind of (b)(1) and one service of (c); all 10 made at least one assertion fail.
Every one made at least one assertion fail. Those mutations are not kept as files.

## 2. How the text is encoded

- **Inert style, one leaf for each alternative.** Each rule quotes the source on `-- src:N | ...` lines, cites it with an `@ref ... (src:N)`, and is written as the source reads: inert strings carry the connecting words and a leaf is a field of a record (`placing's matter`), joined with `...` (and) and `..` / `OR` (or), a bracket round every list.
- **Dates are `DATE`**, built with `DATE_FROM_DMY day month year`; compared with `AT MOST`, `LESS THAN`, `GREATER THAN`, `EQUALS`; month arithmetic with `add months` and `add years`, and, on the other reading of F34, with `DATE_FROM_DMY` of a day number worked out from two dates' days (31 into a month of 28 days is the 3rd of the next month). No module calls `DATE_SERIAL` or `Day`, none subtracts dates or adds days to a date (checked by `grep` over the modules); `YMD` and `Date` are not used.
  The only periods stated in days are in section 3 (thirty days of imprisonment), which is a `NUMBER` of days compared with a `NUMBER`, not a date calculation.
- **Money** is a `NUMBER` named in dollars (`fine in dollars`, section 3). Each threshold has a test one cent below ($99.99), at ($100) and one cent above ($100.01), and, under the input F42 TRUE, at $4,999.99, $5,000 and $5,000.01; days are tested at 29, 30 and 31, and the Class C edges at 5, 5.01, 30 and 30.01.
- **A reading the text leaves open is an input wherever it changes an answer, with the exceptions section 6.1 lists.** F40, F44, F45, F48, F49, F50 and F53 are choices of this encoding that a reader could take otherwise, that change an answer, and that are not inputs; F3, F4, F11, F18, F21, F23, F27, F29, F30, F33 and F41 would also change an answer if taken the other way, and section 6.1 says why each is not treated as open. The readings are fields of four records (`Readings of section 3`, `... of sections 105 to 110`, `... of section 114`, `... of section 120`) that every exported question of the unit takes as a parameter, with an `@desc` that says what TRUE and FALSE mean; F1, F31, F32, F39 and F42 are single parameters. Section 6 lists every reading; for each one kept as a constant, section 6.1 says why it changes no answer, or what it does change.
- **What the law leaves to a court, a jury or an official is an input or a refusal, never a guess.** Findings the text hands to the finder are named inputs: "evidently purporting" and "the average person ... may believe" (s 3); "having jurisdiction to levy" (s 105); "permitted ... under regulations promulgated by the departmental Secretary" (s 107(b)); "otherwise taxed" (s 109); "substantially equal" (s 114); "due diligence" and whether the presumption was rebutted (s 120(a)); and every "described in section ... of the Internal Revenue Code".
- **What a rule prescribes is kept apart from whether it was complied with.** Section 3's maximum is one function and a check that a punishment imposed is within it is another; section 120(a)'s duty to designate one jurisdiction is one function and whether the provider did it is another; section 2's effective date is one function and "has the star taken effect by D" is another.
- **What the law permits is kept apart from what was done.** `section 105 gives the State the power to levy ...` takes no fact about whether a State levied a tax; `the State levied the tax` is an input only to the two questions about relief from a liability.
- **One event, one call.** One State's admission, one act (`What the person did` is a sum type), one sale, one stream of retirement income, one assignment. The list form of the star count only adds up single-State answers.
- **No `ASSUME`, no `TYPICALLY`, no `SUBJECT TO`, no section `GIVEN`, no `BUT WITH`** in any module of the encoding (the proofs use section `GIVEN`s and are for `unstable`).
- **Refusals.** 35 `REFUSE` sites (counted by `grep` over the six rule modules; several are the same message repeated in the functions that need it), each naming what is missing, carrying 29 different messages, each of which is tested with `#ASSERT REFUSED ... BECAUSE` and its exact text (further tests of the same refusals check the refusal alone): a State admitted on or before the enactment (s 2); a date before the enactment (s 1-2); a range of admission dates that is the wrong way round, runs across 30 July 1947, or straddles 4 July (s 2); a year of admission before 1947 (the year alone says the State is among the 48) and the year 1947 (it depends on which side of 30 July), each for the earliest date, the latest date and the year function, with a message that names the missing fact (s 2); a tax to which section 104 applies (s 105, s 105 relief); no levy, a body that is not a State or its authority with jurisdiction, a tax that is not of the kind the subsection names, and no connection with a Federal area, each for 105(a) and 106(a) (the two relief questions: finding 7.12); a punishment the First Amendment may bar (s 3, twice); a fine for an offence that is not a Class C misdemeanor (18 U.S.C. 3571(b), not encoded); a tax section 114(a) does not forbid but section 114 gives no power over (s 114); the end-date question where section 120(b) never ends the harbor, ends it no earlier than a date, or has no end date yet (s 120(b)); the harbor question where, with F32 FALSE, a bill after the dated limb's end turns on whether the other limb ever happens (F45); the harbor question for a customer bill issued on or before 1 August 2002 (F44); the harbor question for a charge that section 116(a) does not describe, for one that section 116(b) excepts, and, on one value of F51, for a service that section 116(c) leaves out, each with its own message (F50); and an act before 1 November 1987 on the reading that 18 U.S.C. 3571 sets the fine (F48).

## 3. Coverage table

Every row starts `deferred` and is moved as it lands; none is left `deferred`.
Rows are the sections named by the brief and the sections that they refer to; 26 U.S.C., ERISA and 10 U.S.C. are not deposited, and Executive Order 10834 is not part of the Code's text (it is printed in a note to section 1), so each is a row of its own, out of scope, and an input wherever the encoding needs it.

| provision | what it says | disposition | where, or why |
| --- | --- | --- | --- |
| s 1 | the flag: thirteen stripes, forty-eight stars, as enacted | encoded | `t4-flag-stars.l4`: the two constants |
| s 1, source credit | enacted 30 July 1947 | encoded | `the date sections 1 and 2 were enacted`, quoted from line 19 |
| s 2 | one star on admission, effective on the next 4 July | encoded | `t4-flag-stars.l4` |
| s 2, a date known to a range or a year | (derived: no text of its own) | encoded | the range function, the year function, the two possible dates; finding 7.1 |
| s 3, first limb | placing matter on a flag for exhibition or display | encoded | `t4-flag-in-dc.l4` |
| s 3, second limb | exposing to public view a flag that bears matter | encoded | `t4-flag-in-dc.l4` |
| s 3, third limb | making or dealing in merchandise bearing a representation of a flag | encoded | `t4-flag-in-dc.l4` |
| s 3, the definition of "flag, standard, colors, or ensign" | what counts as one | encoded | `t4-flag-in-dc.l4` |
| s 3, the punishment | a fine not exceeding $100 or thirty days, or both | encoded | the maximum, the check, the text-level answer |
| s 3, the heading "mutilation of flag" | a heading with no operative words of mutilation | inert | finding 7.2 |
| s 3, the First Amendment | not in the statute | encoded | the two exported questions refuse, naming the cases |
| 18 U.S.C. 3571(b)(1), (4), (6), (c)(1), (4), (6), (e) | the fine an individual or an organization may be given: the greatest of the offence's own amount and $5,000 or $10,000 for a Class B or C misdemeanor that does not result in death, and $250,000 or $500,000 for a misdemeanor resulting in death; a lower fine kept only by specific reference | encoded | `t4-flag-in-dc.l4`, as the input F42, the facts `an individual`, `the offense resulted in death` and `the date the offense was committed` (from 1 November 1987 only), and the function they select; the text is in `usc18.txt` (another subject's deposit) |
| 18 U.S.C. 3559(a)(8) | a Class C misdemeanor: thirty days or less but more than five days | encoded | `18 U.S.C. 3559(a)(8) classes ...` |
| 18 U.S.C. 3571(d) | twice the gross gain or loss | out-of-scope | not encoded: it needs facts about gain and loss and can raise the figure |
| s 4 | the pledge of allegiance, how rendered | out-of-scope | not named by the brief, and no encoded provision refers to it |
| s 5 | codification of rules and customs of display; the flag "defined according to sections 1 and 2 ... and Executive Order 10834" | out-of-scope | read for section 4 below; its definition of the flag points at ss 1-2 (encoded) and at an Executive Order that is not deposited |
| ss 6-9 | time and occasions, position and manner, respect, conduct | out-of-scope | rules and customs of display, "should" not "shall"; not named by the brief |
| s 10 | the President may alter the rules and customs of display by proclamation | out-of-scope | read, and answered in section 4 below |
| E.O. 10834 | printed in the note to section 1 | out-of-scope | named in section 5; its preamble, Part I and Part III are copied into `usc04-notes.txt` and read (section 4); not encoded |
| s 104 | State taxes on motor fuel sold on a reservation | out-of-scope | read only as far as section 110(b) refers to it: whether it applies is an input, and the questions refuse where it does |
| s 105(a) | no relief from a sales or use tax because the sale was in a Federal area; the State's power to levy | encoded | `t4-federal-areas.l4` |
| s 105(b) | only after 31 December 1940, only for five kinds of event | encoded | `section 105(b) lets section 105(a) apply ...` |
| s 106(a) | the same for an income tax | encoded | `t4-federal-areas.l4` |
| s 106(b) | only for income or receipts received after 31 December 1940 | encoded | `section 106(b) lets section 106(a) apply ...` |
| s 107(a), first limb | no tax on or from the United States or an instrumentality | encoded | `t4-federal-areas.l4` |
| s 107(a), second limb | no tax with respect to property sold by the United States to an authorized purchaser | encoded | `t4-federal-areas.l4`; finding 7.3 |
| s 107(b) | an authorized purchaser, only for permitted purchases from commissaries, ship's stores or voluntary organizations | encoded | `the purchase is one an authorized purchaser is permitted to make` |
| s 108 | the exclusive jurisdiction of the United States is unaffected | inert | quoted in `t4-federal-areas.l4`; it adds no rule about a State's tax |
| s 109 | Indians not otherwise taxed | encoded | `section 109 says sections 105 and 106 do not authorize this tax` |
| s 110(a) | "person" as 26 U.S.C. 3797 gives it | encoded | an input, `a person as section 3797 of title 26 gives the word`; the note to section 110 says this is section 3797 of the Internal Revenue Code of 1939, repealed in 1954 and now covered by 26 U.S.C. 7701(a)(1) (`usc04-notes.txt` line 37), so the input is the person as that paragraph gives the word |
| s 110(b) | "sales or use tax" | encoded | `the tax is a sales or use tax` |
| s 110(c) | "income tax" | encoded | `the tax is an income tax`; used again by s 114(b)(2) |
| s 110(d) | "State" includes a Territory or possession | encoded | `the body that taxes is a State, or a duly constituted taxing authority therein, having jurisdiction` |
| s 110(e) | "Federal area", and its deeming within the State | encoded | the two `the place is a Federal area ...` functions |
| 26 U.S.C. 3797 (1939 Code), now 7701(a)(1) | the meaning of "person" | out-of-scope | not deposited; see the row for s 110(a) |
| s 111 | State taxation of Federal employees' pay | out-of-scope | another subject, by the brief |
| ss 112, 113 | compacts against crime; residence of Members of Congress | out-of-scope | not named by the brief; s 113 uses s 110(c) but nothing encoded uses s 113 |
| s 114(a) | no State may impose an income tax on the retirement income of a nonresident | encoded | `t4-retirement-income.l4` |
| s 114(b)(1)(A) to (H) | retirement income: eight kinds of plan, trust or contract | encoded | one leaf each, (A) with its two conditions |
| s 114(b)(1)(I) | a third kind of arrangement, and its conditions (i) and (ii) | encoded | `t4-retirement-income.l4` |
| s 114(b)(1), the "substantially equal" sentence | adjustments do not defeat the test | encoded | `the payments meet the test of substantially equal periodic payments` |
| s 114(b)(1), the last sentence | "includes" retired or retainer pay of a uniform service | encoded | `the income is retired or retainer pay of a member or former member of a uniform service` |
| s 114(b)(2) | "income tax" as s 110(c) | encoded | calls `the tax is an income tax` |
| s 114(b)(3) | "State" includes a political subdivision, the District of Columbia and the possessions | encoded | `the taxing body is a State for the purposes of section 114` |
| s 114(b)(4) | "retired partner" | encoded | `the recipient is a retired partner` |
| s 114(c), (d) | never enacted ("So in original. No subsecs. (c) and (d) have been enacted.") | inert | the footnote is source data, quoted at (e) |
| s 114(e) | nothing in the section affects ERISA s 514 | inert | quoted; section 5 says what kind of provision it is |
| ss 115, 117, 118 | Fort Campbell; mobile telecommunications: sourcing, limitations | out-of-scope | not named by the brief; section 120 does not use them |
| s 116(a) | application: a tax, charge or fee levied by a taxing jurisdiction as a fixed charge for each customer or measured by gross amounts charged to customers for mobile telecommunications services | encoded | `section 116(a) brings this charge within sections 116 to 126` (F53, F54); the harbor question gives no answer for a charge it does not describe. "Regardless of" who the charge is imposed on and what it is called gets no input, and the `@desc` says so |
| s 116(b) | general exceptions: what sections 116 to 126 do not apply to | encoded | `section 116(b) excepts this tax, charge or fee`, with (b)(3) and (b)(4) as their own rules; the facts are the record `Tax, charge or fee billed`, an input of the harbor question, which gives no answer where an exception applies. (b)(3) takes nothing that (a) had not left out (7.13). "Levied upon or measured by" in (b)(1) is one leaf for each of the four bases, because either word gives the same answer here (in section 110(b) the two are split, and F15 turns on them) |
| s 116(c)(1), (3) | the taxing situs of prepaid telephone calling services and of air-ground radiotelephone service | encoded | `section 116(c) keeps the taxing situs of this service out of sections 116 to 126`; the record `Service billed`, an input of the harbor question; whether it takes the harbor away is F51, an input |
| s 116(c)(2) | no effect on the taxability of a sale or resale where the Internet Tax Freedom Act would preclude it | inert | it concerns whether a sale may be taxed, which the harbor does not turn on (F52) |
| s 119(a) | the electronic database, by the State or a designated database provider, in a prescribed format | encoded | an input only: whether, and when, a database was provided (`a MAYBE DATE`) |
| s 119(b), (c) | notice of updates; a user is held harmless for errors in a database | out-of-scope | section 120 does not use them; (c) is the harbor for a provider that uses a database, not for one that does not |
| s 120(a) | the safe harbor, its conditions, the overlap duty, the deeming, the presumption | encoded | `t4-mobile-sourcing.l4` |
| s 120(b) | termination: the later of 18 months after the code's approval and 6 months after the database | encoded | `t4-mobile-sourcing.l4`; a limb that has not happened yet is told apart from one that never will (F45) |
| Pub. L. 106-252 s 3 (note under s 116) | ss 116-126 apply only to customer bills issued after the first day of the first month beginning more than 2 years after 28 July 2000 | encoded | `the first day of the first month beginning more than 2 years after the enactment` (1 August 2002); a bill issued on or before it is refused (F44) |
| Pub. L. 104-95 s 1(c) and 109-264 s 1(b) (notes under s 114) | s 114 and its 2006 amendment apply to amounts received after 31 December 1995 | encoded | `section 114 applies to an amount received on this date`; one date, so there is no earlier version to encode (F47) |
| note under s 104 (Pub. L. 91-258 s 210) | civil airports owned by the United States: ss 104-110 apply, except for taxes on aircraft fuel and servicing and on landing and take-off, and under leases in effect on 28 September 1969 | out-of-scope | it keeps other federal law from preventing the application of ss 104-110 and does not itself take anything from the grant of s 105, which is what the questions ask; no fact says the Federal area is a civil airport. A lawyer may read subsection (b) otherwise (open question 8) |
| note under s 105 (Pub. L. 100-202 s 307) | notwithstanding s 105, no sales, use or personal property tax on essential support activities of non-governmental persons in the Capitol and other places under the control of Congress in the District of Columbia, after 31 December 1986 | out-of-scope | my reading, pending Meng's review: the District of Columbia is not among what s 110(d) adds to "State", so ss 105-107 give it no power there to begin with and the note takes nothing from an answer of the grant questions. The note itself says "Notwithstanding section 105", and whether a body is a State is what the caller says (open question 10) |
| amendment notes of ss 3 and 107 | s 3 lost a limb (mutilation and contempt) in 1968; s 107(b) said "Army or Navy personnel" until 1954 | out-of-scope | no note gives an application date; the encoding answers an earlier act or sale with the present text, and says so (finding 7.2, open question 9) |
| s 121(a) | binding notice to change an assignment, prospectively, with consent and a hearing | encoded | in part: read for "subject to section 121"; what it adds is in section 5 below; encoded are the deeming (an input, and only for a home service provider that uses an enhanced zip code: finding 1 of the review) and the date of a binding notice the provider has not complied with, with an input for whether that notice takes the harbor away (F46); the procedure for giving the notice is not |
| s 122, 123 | place of primary use; scope and special rules | out-of-scope | not referred to by section 120 |
| s 124(4), (5) | "enhanced zip code", "home service provider" | encoded | `t4-mobile-sourcing.l4` |
| s 124(3) | "designated database provider" | out-of-scope | the date of provision is one input, whoever provided it |
| s 124(8) | "place of primary use" | out-of-scope | only s 121(a)(1) uses it, and s 121(a)(1) is not encoded |
| s 124(9) | "prepaid telephone calling service" | encoded | the words the input of section 116(c)(1) is asked in; its elements are in the `@desc`, not separate leaves |
| s 124(12) | "taxing jurisdiction" | encoded | the words the first fact of section 116(a) is asked in; quoted and cited at the record of that fact, summarised in its `@desc`, not separate leaves |
| s 124(2), (7) | "customer", "mobile telecommunications service" | out-of-scope | only the words the facts of section 116(a) are asked in; no rule reads them. The `@desc` tells a caller who is not a customer (s 124(2)(B): a reseller, and a serving carrier outside the licensed service area); no leaf asks it |
| s 124(1), (6), (10), (11) | other definitions | out-of-scope | not used by the encoded provisions |
| ss 125, 126 | nonseverability; no inference | out-of-scope | not named by the brief |
| 26 U.S.C. 401 etc., ERISA s 514, 10 U.S.C. ch. 71 | the sections s 114 cites | out-of-scope | not deposited; each is an input |

**Row counts by disposition: 45 encoded, 5 inert, 22 out-of-scope, 0 deferred; 72 rows.**

## 4. Sections 10 and 5: does the President's power reach the stars?

Section 10 reads:

> Any rule or custom pertaining to the display of the flag of the United States of America, set forth herein, may be altered, modified, or repealed, or additional rules with respect thereto may be prescribed, by the Commander in Chief of the Armed Forces of the United States, whenever he deems it to be appropriate or desirable; and any such alteration or additional rule shall be set forth in a proclamation.

My reading: **it reaches the rules and customs of display that sections 6 to 9 set out, and not the definition of the flag in sections 1 and 2.**
What the text supports: s 10 speaks of "any rule or custom pertaining to the display of the flag ..., set forth herein", and an alteration "shall be set forth in a proclamation"; sections 1 and 2 are not rules of display but the definition of what the flag is (thirteen stripes, forty-eight stars, a star added for each State); and section 5, which introduces the display rules, says they are a "codification of existing rules and customs pertaining to the display and use of the flag" and that "the flag ... for the purpose of this chapter shall be defined according to sections 1 and 2 of this title and Executive Order 10834 issued pursuant thereto", which treats the definition as the thing the rules apply to.
What does not support a firm answer: "herein" is not defined (this section, this chapter or this Act), and the text never says in terms that section 10 does not touch sections 1 and 2.
So the stars are encoded as the statute fixes them, and a proclamation under section 10 is out of scope, but nothing in the encoding would survive a court holding that "display of the flag" includes its design.
Section 5 also incorporates Executive Order 10834 into the definition of the flag.
The order is printed in the note to section 1, and its preamble, Part I and Part III are copied into `usc04-notes.txt`.
Part I gives the design (thirteen stripes, a union of white stars on blue, the positions of the stars in an attachment that is an image and is not copied); it gives no number of stars in words.
Part III, section 31, makes the flag of Executive Order 10798 the official flag until 4 July 1960 and the order's own from that day, which is the date section 2 gives for Hawaii, admitted on 21 August 1959, the day of the order.
The encoding does not rest on the order: the stars are counted from section 2's own words.

## 5. Sections (e) and 121: what kind of provision, and what it adds

**Section 114(e)** says "Nothing in this section shall be construed as having any effect on the application of section 514 of the Employee Retirement Income Security Act of 1974."
It is a **savings clause, a rule of construction**: it creates no right, duty, power or condition, and changes the meaning of no other provision of section 114.
Its whole content is a statement about what section 114 does not do to something else, so there is no fact it could be applied to and no result it could change, and nothing in L4 would be executed by it.
It is quoted in `t4-retirement-income.l4` with its footnote and left inert.
The one thing a reader of the encoding needs from it is a caution: the encoding says whether section 114(a) forbids a State's tax, and not whether ERISA's own preemption (section 514, not deposited) affects the same tax.
The footnote reads "So in original. No subsecs. (c) and (d) have been enacted.", so (e) follows (b) with nothing between; that too is quoted as source data.

**Section 121** adds, to section 120(a)'s "subject to section 121", a power of a taxing jurisdiction (or a State on behalf of its jurisdictions) to give the provider **binding notice to change an assignment under section 120 prospectively, from the date of the notice**, if the jurisdiction decides the assignment does not reflect the correct jurisdiction, provided that a jurisdiction that is not a State has the consent of all affected jurisdictions in the State and that the provider has had an opportunity to show that the assignment is right (121(a)(2)(A) and (B)).
The same section gives the same power over the address used as a customer's place of primary use (121(a)(1)), which section 120 does not use.
Its effect on the harbor, as far as the text goes, is the deeming and the notice.
A provider that is told to change an assignment, and does, is protected by the sentence in section 120(a) that "Any enhanced zip code assignment changed in accordance with section 121 is deemed to be in compliance with this section"; that is encoded as the input `assignment changed in accordance with section 121`, and it works only for what the sentence is about, an enhanced zip code assignment made by a home service provider: a body that is not one, or one whose zip code is not an enhanced zip code, is not made compliant by it.
A provider that is told to change an assignment and does not is another matter, which the text does not state in terms.
Section 120(a) opens "Subject to section 121", and 121(a)(2) lets a taxing jurisdiction give binding notice to change the assignment "on a prospective basis from the date of notice"; whether an assignment that stands after a binding notice is still covered by the harbor is an input (F46): on one value it is not covered from the date of the notice, and on the other the notice alone takes nothing away.
The text says nothing on how long the provider has to comply, and on the first value the encoding takes the notice date itself (decided by Claude 2026-12-17, pending Meng's review).
Section 121 has a footnote: "So in original. No subsec. (b) was enacted."

## 6. The fork register

Each row is a question the text leaves open, the reading taken, the other reading, and where it matters.
An **input** means the choice is a named input of the function (a field of a record of readings, or a parameter), and both values are tested; a **constant** means the reading is fixed in the rule and the other reading is described here, and section 6.1 says why it is not an input.
Where the first deposit took a reading as a constant and this one makes it an input, the row names the value the constant had.
Every reading decided here is decided by Claude 2026-12-17, pending Meng's review.
Nothing here has been ruled by a court or an agency.

| id | provision | the question | reading taken | the other reading |
| --- | --- | --- | --- | --- |
| F1 | s 2 | a State admitted on 4 July itself: does the star take effect that day or on 4 July of the next year? | **input** `the admission day itself counts as "then next succeeding"`; both values tested | "next succeeding" means after, so the next year (FALSE); "then next succeeding such admission" counts the day itself (TRUE) |
| F2 | ss 1-2 | an admission on or before 30 July 1947 | refuse: it is one of the forty-eight stars of s 1, so a second star would count it twice | none known; a list entry before the enactment is an input error |
| F3 | ss 1-2 | the stars on a date before the enactment | refuse: the text was enacted that day and says nothing about earlier flags | the 48 apply to earlier dates too (the flag had 48 stars from before 1947) |
| F4 | s 2 | an admission date known only to a range or a year | the range function answers if both ends give the same date, else refuses; a year never settles it (finding 7.1) | a rule of thumb that treats the year as mid-year (rejected: it would guess) |
| F5 | s 3, defined term | do the qualifiers ("of the United States of America", "evidently purporting", "upon which shall be shown the colors, the stars and the stripes", "by which the average person ... may believe") reach an actual flag, or only a picture or representation of one? | **input** `the qualifiers of the definition reach an actual flag, standard, colors or ensign`, a field of `Readings of section 3`; both values tested; TRUE (every thing needs all of them) is the value the first deposit took as a constant. With FALSE the `itself` record is the caller's statement that the thing is a flag of the United States, and the findings are asked only of a picture or representation | the other value; the two differ only for an actual flag that lacks a finding. The independent assertions M7 (a genuine flag, no finding made, expected to count) pass under FALSE and M10 (a flag that is not of the United States, the other findings made, expected not to count) under TRUE, and no one value passes both, because M10's thing has every fact M7's has and more: section 13 |
| F6 | s 3 | "the colors, the stars and the stripes, in any number of either thereof, or of any part or parts of either": all three, or any one? | **input** `all three of the colors, the stars and the stripes must be shown`, a field of `Readings of section 3`; both values tested; TRUE (all three, because the list is joined by "and"; "in any number" and "any part" mean one is enough of each) is the first deposit's constant | FALSE: any one of them is enough, so a picture of the blue union with its stars and no stripes, which the definition lists as a "picture ... of any part or parts of either", is a flag; the individual's question then refuses where it answered FALSE |
| F7 | s 3 | "evidently purporting to be" and "by which the average person ... may believe": one finding or two? | two findings, each a field the caller states, both required; the brief treats them as one finding | one: a caller who reads them as one gives both fields the same value and gets the answer of the one-finding reading, so no answer changes (section 6.1) |
| F8 | s 3, second limb | do "within the District of Columbia" and "for exhibition or display" both reach "expose ... to public view"? | **input** `for exhibition or display also qualifies the second limb`, a field of `Readings of section 3`; both values tested; FALSE is the first deposit's constant (the District of Columbia reaches the limb, because the limb continues the opening "Any person who, within the District of Columbia"; "for exhibition or display" does not, because it qualifies "place or cause to be placed" in the first limb and "expose to public view" is itself a display); `Exposing a flag that bears matter` gained the two fields `for exhibition` and `for display` | TRUE: both reach it, as the two phrases stand in the same position before "shall place ...; or shall expose"; a flag exposed to public view but neither for exhibition nor for display is then outside |
| F9 | s 3, third limb | does "to advertise, call attention to, decorate, mark, or distinguish" qualify the placing of the representation, or the manufacture or sale? | the placing of the representation on the article ("upon which ... placed a representation ..., to advertise ...") | the dealing |
| F10 | s 3, third limb | "article or thing for carrying or transporting merchandise": two lists crossing | four leaves (article or thing, for carrying or transporting) | one leaf; no case separates them |
| F11 | s 3, second and third limbs | "any such flag": the defined term? | yes, the term as defined | an actual flag only |
| F12 | s 3, punishment | "a fine not exceeding $100 or ... imprisonment for not more than thirty days, or both" | the most is the fine and thirty days together (the fine is F42); "in the discretion of the court" adds nothing to encode | the most is one or the other |
| F13 | s 3 | the First Amendment | not encoded as law: the two individual's questions refuse wherever the text would punish, naming the cases; where the text does not reach the act the answer is FALSE and the punishment is nothing | none (the brief fixes this) |
| F14 | s 110(b) | does "of tangible personal property" qualify all five of "sales, receipts from sales, purchases, storage, or use"? | **input** `of tangible personal property qualifies every kind of tax in section 110(b)`, a field of `Readings of sections 105 to 110`; both values tested; TRUE (all five) is the first deposit's constant | FALSE: only "use", the word it follows; a tax on sales of services is then a sales or use tax |
| F15 | s 107(a), second limb | does "any tax with respect to" cover a tax "levied on" or "measured by" those things as well as one "with respect to" them? | **input** `with respect to in section 107(a) reaches a tax levied on or measured by the sale`, a field of `Readings of sections 105 to 110`; both values tested; TRUE (all three relations) is the first deposit's constant | FALSE: only "with respect to"; then a tax levied on a sale by the United States escapes the exception, and the fourth proof obligation is refuted (section 8) |
| F16 | s 107(a), second limb | is a voluntary unincorporated organization of personnel (s 107(b)) an "instrumentality" of the United States, so that goods it sells are "sold by ... any instrumentality thereof"? | an input: `sold by an instrumentality of the United States` is a separate finding from where the purchase was made | always yes, or always no |
| F17 | ss 105, 106 | the authorisation and the levy | the grant takes no fact about a levy; only the two relief questions take `the State levied the tax` | one function |
| F18 | s 105(b) | an event that is none of the five listed (a lease, a transfer) | FALSE for the grant (105(a) does not apply to it), and FALSE for "does section 105(a) say the Federal area is no ground for relief": the subsection says it applies "only with respect to" the five | outside the list, the text is silent (a refusal); see section 6.1 |
| F19 | s 109 | "any Indian not otherwise taxed" | two leaves, `an Indian` and `otherwise taxed`, the second an input; Title 4 does not define either | a term of art with one meaning |
| F20 | s 105(a) | "No person shall be relieved": which "person"? | the input `a person as section 3797 of title 26 gives the word` | any taxpayer |
| F21 | s 104 | a tax to which section 104 applies | the questions refuse: s 110(b) excludes it from "sales or use tax" and s 104 has its own rule, not encoded | answer FALSE |
| F22 | s 114(b)(3) | for a political subdivision as the "State", is "a resident or domiciliary of such State" tested against the subdivision or the State around it? | **input** `residence is tested against the taxing body itself, not the State around it`, a field of `Readings of section 114`; both values tested; TRUE (the subdivision itself) is the first deposit's constant: a person who lives in the State but outside the city is then a nonresident of the city, and the city's tax on that person's retirement income is forbidden | FALSE: the State around the subdivision; that person is then a resident of "such State", and the city's tax is not forbidden (it takes the new facts `a resident of the State around the taxing body` and `a domiciliary of the State around the taxing body`; for a taxing body that is not a subdivision the two readings are the same). The first deposit described this other reading the wrong way round (finding 6 of the review) |
| F23 | s 114 | "may State S tax it?" | FALSE where s 114(a) forbids; a refusal where it does not, because s 114 only limits a State | TRUE where it does not forbid |
| F24 | s 114(b)(1)(I)(i) | "not less frequently than annually": a rate or a longest gap? | **input** `not less frequently than annually is tested on the longest gap between payments`, a field of `Readings of section 114`; both values tested; FALSE (at least one payment a year, `payments made per year` AT LEAST 1) is the first deposit's constant | TRUE: no more than twelve months between two payments (the new field `longest gap between two payments, in months`) and at least one payment a year; a series paid in bursts, or every second year, shows the difference |
| F25 | s 114(b)(1)(I)(i) | "a period of not less than 10 years" | `years the series is made for` AT LEAST 10, so 10 qualifies and 9.99 does not | none |
| F26 | s 114(b)(1)(I)(i) | adjustments of a kind the sentence does not list | **input** `the adjustment sentence reaches adjustments of kinds it does not list`, a field of `Readings of section 114`; both values tested; FALSE (outside the safe harbour: only "substantially equal as paid" can meet the test) is the first deposit's constant | TRUE: the sentence is an example and other adjustments are treated alike |
| F27 | s 114(b)(1)(I)(i) | "which may include income described in subparagraphs (A) through (H)" | permissive, no leaf: it says the series may include such income | a condition that the series include some |
| F28 | s 120(a) | the duty to designate where an enhanced zip code overlaps: a condition of the harbor? | **input** `the duty to designate one jurisdiction is a condition of the harbor`, a field of `Readings of section 120`; both values tested; TRUE (s 120(b) applies the harbor to a provider "in compliance with the requirements of subsection (a)", and the sentence says "must") is the first deposit's constant | FALSE: an independent duty that does not affect the harbor |
| F29 | ss 120(a), 121 | "Any enhanced zip code assignment changed in accordance with section 121 is deemed to be in compliance" | the assignment is deemed compliant, whatever the provider's other conditions of due diligence and designation; **and only an enhanced zip code assignment made by a home service provider** (finding 1 of the review: the first deposit deemed compliant any body with the flag set) | the provider as a whole, or any assignment (see section 6.1: the text's subject is "assignment") |
| F30 | s 120(a) | the rebuttable presumption, once rebutted | the finding on the evidence as a whole decides, as where no presumption arises | rebutted means due diligence is lacking |
| F31 | s 120(a), (b) | "(a) applies ... until ...": does it still apply on the termination date itself? | **input** `the harbor still applies on the termination date itself`; both values tested | n/a |
| F32 | s 120(b) | "the later of (1) and (2)" when a limb **never** happens (no database ever provided, or the code never approved) | **input** `with a limb that never happens, the later of (1) and (2) waits for it`; TRUE: no end date, the harbor does not end; FALSE: the later of the limbs that did happen; both tested, for either limb missing. It also decides the harbor question for a bill after the dated limb's end while the other limb is pending, because that limb may turn out never to happen (F45) | n/a |
| F33 | s 120(a), (b) | the opening "If neither a State nor designated database provider provides an electronic database" against (b)(2), which keeps the harbor six months after one is provided | (b) controls: the opening condition is read as "no database has yet been provided, or one was provided within (b)'s period" (finding 7.4) | the harbor ends the day a database is provided; (b)(2) would then have no work to do (section 6.1) |
| F34 | s 120(b) | "18 months after" and "6 months after" a day that the later month does not have (31 August and 18 months is February) | **input** `a day that the later month does not have carries over into the next month`, a field of `Readings of section 120`; both values tested; FALSE (the last day of the later month, as `add months` does: 28 February 2029) is the first deposit's constant | TRUE: the days carry over (31 February 2029 is 3 March 2029). No text of Title 4 says how months are counted |
| F35 | s 120(b)(1) | approval "by the Federation of Tax Administrators and the Multistate Tax Commission": two bodies, two dates? | one input, the date on which both had approved | the date of the first approval |
| F36 | s 119(a), 120(b)(2) | the State or the designated database provider provides the database | one date, whoever provided it (s 119(a)(1) makes the provider an alternative to the State) | two dates, the earlier or the later |
| F37 | s 120(a) | "each level of taxing jurisdiction" | one `BOOLEAN` for each condition, meaning "at every level" | a finding for each level |
| F38 | s 124(4) | "a United States postal zip code of 9 or more digits" | `digits in the zip code it employs` AT LEAST 9 | none |
| F39 | s 107(a), second limb, and s 110(b) | is a tax on "receipts from sales" (which s 110(b) lists) a tax "with respect to sale, purchase, storage, or use" (which is all s 107(a)'s second limb lists)? | **input** `a tax on receipts from sales counts as a tax with respect to the sale`; both values tested and proved over (finding 7.3). FALSE keeps to the section's own list, TRUE counts such a tax | n/a |
| F40 | ss 105, 106 against s 114 | what a FALSE means in an exported question about a grant or about relief, against s 114's question about a limit | ss 105 and 106 are grants, so "do these sections give the State the power?" is answered FALSE (not given) with no refusal, and the question's `@export` says that FALSE is not a bar. The two relief questions are about what the subsection **says**: `does section 105(a) say the Federal area is no ground for relief from this sales or use tax` and `does section 106(a) say ... income tax`; TRUE means it says so, FALSE means it does not (not applicable on this date or to this event, section 107 or 109 takes the tax out, or the liability is none of the three), and FALSE is never a statement that the Federal area is a ground for relief, which sections 105 to 110 do not say either way; they refuse where the subsection does not speak at all (no levy, a body that is not a State or its authority with jurisdiction, a tax that is not of the kind the subsection names, no connection with a Federal area). s 114 only limits, so "does section 114 forbid?" is FALSE where the limit does not apply, an amount received before 1996 among those cases, and "may the State tax it?" refuses there; (section 120 differs: a bill the sections do not reach gets no answer, F44) (finding 3 of the review; the first deposit returned FALSE for the relief questions there, which read as "the Federal area is a ground for relief") | refuse in the grant questions too, or answer FALSE in both |
| F42 | s 3 and 18 U.S.C. 3571, 3559 | does 3571(b) replace section 3's "$100"? | **input** `18 U.S.C. 3571 sets the maximum fine for a misdemeanor under section 3`, both values tested. TRUE takes the greatest of $100 and the figure of 3571(b) or (c) for the person: $5,000 for an individual and $10,000 for an organization, where the offense did not result in death (section 3's thirty days make it a Class C misdemeanor under 3559(a)(8), and 3571(b)(6), (c)(6) apply), and $250,000 or $500,000 where it did ((b)(4), (c)(4)); the two inputs `an individual` and `the offense resulted in death` (a record `Person fined and what the offense did`) say which; FALSE takes the $100 that section 3 states and reads neither. Section 3 makes no reference to 3571 or any other section (searched), so 3571(e)'s condition for keeping a lower fine, "by specific reference, exempts the offense", is not met on the face of section 3, and section 3 (last amended in 1968) predates 3571 (added in 1984) and could not have made one | n/a; 3571(d) (twice the gross gain or loss) and (c) (an organization) are not encoded and would raise the figure further |
| F41 | s 2, years up to 1947 | the earliest and the latest date a star can take effect for a State admitted "during" a year | for 1948 and later, 4 July of that year and of the next; for 1947 and earlier, refuse, with two different messages: before 1947 the year alone says the State is one of the 48 and gets no star; for 1947 it does not say on which side of 30 July the State was admitted | give 4 July 1948 for 1947 on the assumption that the State is a new State |
| F43 | s 114(b)(1)(I) | a written arrangement "to be made to a retired partner": does it count when the person taxed is not that partner (a surviving spouse paid under it)? | **input** `a written partner arrangement counts whoever receives the income`, a field of `Readings of section 114`; both values tested; FALSE (the recipient must be the retired partner) is the first deposit's constant. TRUE reads the arrangement, through the new field `providing for the payments to be made to a retired partner`, or a recipient who is a retired partner | the other value (finding 7 of the review) |
| F44 | ss 116-126, the application of the Act | which date must be after 1 August 2002, and what an earlier one gets | Pub. L. 106-252 section 3(b), printed in the note to section 116: the amendment "shall apply only to customer bills issued after the first day of the first month beginning more than 2 years after" 28 July 2000, which is 1 August 2002. The date the harbor questions ask about is read as **the date the customer bill was issued**, and a bill issued on or before 1 August 2002 is refused; the question about the end date takes no bill date | answer FALSE for an earlier bill; or take the bill date as a fact separate from the date on which the harbor is asked about |
| F45 | s 120(b) | a limb of "the later of (1) and (2)" that has not happened **yet**, against one that **never** will | the dates are `MAYBE DATE`s, NOTHING when a limb has not happened, and two inputs `the code will never be approved` and `no database will ever be provided` say whether such a limb never will. **The harbor question**, for a bill already issued: a limb that has not happened yet cannot have ended the harbor, so with neither limb dated the bill is covered; with one dated and the other pending it is covered up to the dated limb's end (the day itself under F31) and, under F32 TRUE, after it too; under F32 FALSE, after it, whether the harbor covered the bill depends on whether the pending limb ever happens, and the question refuses. **The end-date question** gives no date while a limb is pending. An earlier draft read a pending limb as "never" (finding 4 of the review) | refuse whenever a limb is pending, or end the harbor on the dated limb |
| F46 | ss 120(a), 121(a)(2) | "subject to section 121": what follows if a provider does not comply with a binding notice to change an assignment? | **input** `a binding notice not complied with takes the harbor away from its date`, a field of `Readings of section 120`; both values tested; TRUE (the value the second deposit took as a constant): from the date of the notice the harbor does not cover the assignment. The notice is a fact in the provider's record, `date of a binding notice under section 121(a)(2) to change this assignment, not complied with` (a `MAYBE DATE`; no notice, or a notice complied with, is NOTHING). The text says "on a prospective basis from the date of notice" and nothing on how long a provider has to comply | FALSE: the notice alone does not take the harbor away, which is how the first deposit behaved and what finding 8 of the review questioned |
| F47 | s 114, the application of the Act | which amounts section 114 reaches | amounts received after 31 December 1995 (Pub. L. 104-95 section 1(c)); the 2006 amendment applies from the same day (Pub. L. 109-264 section 1(b)), so there is no earlier version of the text to answer with | n/a |
| F48 | 18 U.S.C. 3571 and 3559, application | offenses before the sections took effect | the notes say the sections apply to offenses committed after they took effect on 1 November 1987, and a prior section 3571 to offenses before that day, so an offense on 1 November 1987 or later is under them; under F42 TRUE an earlier act is **refused**, because the fine an earlier law allowed is not encoded; under F42 FALSE section 3's $100 stands and the date is not read. The text is as amended by Pub. L. 100-185 (December 1987), and an offense between 1 November and that amendment is answered with the amended figures (the notes give the amendment no application date) | answer $100 under F42 TRUE for an earlier act |
| F49 | s 120(b) | at what time the facts about the two limbs are stated | the facts are taken to be as matters stood no earlier than the day the bill was issued, and the `@desc`s of the two dates say so; then a limb stated as not happened had not happened when the bill was issued | the facts as they stood at some earlier time, which would leave later approvals or databases unknown |
| F50 | s 116(a) to (c) | what the harbor question says of a tax or service that the sections do not reach | no answer (a refusal), as for a bill before the application date: sections 116 to 126 neither hold the provider harmless nor say the provider is liable. The end-date question asks for no tax and no service, as it asks for no bill date. Decided by Claude 2026-12-18, pending Meng's review | answer FALSE |
| F51 | s 116(c)(1), (3) | does keeping the sections from "the determination of the taxing situs" of a service reach the harbor of section 120? The text does not say | **input** `section 116(c) takes the harbor away from prepaid calling and air-ground service`, a field of `Readings of section 120`; both values tested. TRUE, which the tests take unless they say otherwise: the harbor answers for liability "due solely as a result of an assignment of a street address to an incorrect taxing jurisdiction", and placing an address in a jurisdiction is how the sections determine situs, so these services get no answer. Decided by Claude 2026-12-18, pending Meng's review | FALSE: the harbor is relief from liability, not a determination of situs, and answers for these services as for others |
| F52 | s 116(c)(2) | does (c)(2) take any harbor answer away? | no: it says the sections "do not affect the taxability", not that they do not apply; no input. Decided by Claude 2026-12-18, pending Meng's review | treat a sale the Internet Tax Freedom Act shields as outside the sections; the harbor would then have nothing to protect from in any case |
| F53 | s 116(a) | is (a) a condition of what the sections reach, or a description that does not limit them? | a condition: a charge it does not describe gets no answer. "Levied by a taxing jurisdiction" is read to govern both ways of levying; the harbor concerns only liability from placing an address in the wrong taxing jurisdiction. Decided by Claude 2026-12-18, pending Meng's review | (a) does not limit, and every charge that (b) does not except is reached; for it, read as a condition (a) leaves (b)(3) nothing to except (7.13) |
| F54 | s 116(a) | does "for mobile telecommunications services" qualify the fixed charge for each customer, or only the gross amounts? | **input** `the words for mobile telecommunications services in section 116(a) qualify the fixed charge too`, a field of `Readings of section 120`, with the fact `that fixed charge is for mobile telecommunications services`; both values tested. For TRUE, which the tests take unless they say otherwise: a "customer" is defined by mobile services (s 124(2)) and the section is about charges for them. Decided by Claude 2026-12-18, pending Meng's review | FALSE: the words stand after "gross amounts charged to customers" alone, and any fixed charge for each customer is reached |

### 6.1 The readings kept as constants, and why none is an input

Every row above that is not marked **input** is a constant.
For each, this says whether an answer would change if the other reading were taken, and why it is not an input (every one is decided by Claude, on 2026-12-17 and, for F50 to F54, on 2026-12-18, pending Meng's review).

| id | does the other reading change an answer, and why it is not an input |
| --- | --- |
| F2 | No: an admission on or before 30 July 1947 is among the 48 stars, and a second star would count it twice; the other reading is an error of input, not a reading of the text. |
| F3 | The other reading answers where the encoding refuses (a date before 30 July 1947). It is a claim about the history of the flag that the text, enacted on that day, does not make; the refusal says what the text does not answer. |
| F4 | A rule of thumb that treats a year as mid-year would answer where the encoding refuses. It would guess; it is not a reading of any word. |
| F7 | No: the two findings are fields the caller states; a caller who reads them as one gives both the same value, and every answer of the one-finding reading is reproduced. |
| F9 | No answer on any facts the text contemplates: the clause "to advertise, call attention to, decorate, mark, or distinguish the article or thing on which so placed" has as its object the article on which the representation is placed, so the purpose attaches to the placing, and the other reading (the dealing) does not parse. |
| F10 | No: the four leaves are joined by "or", so any one true gives the answer that one leaf would. |
| F11 | The other reading (an actual flag only) would change the answer for a picture of a flag exposed or put on merchandise. It is not open: the definition says the words "as used herein" include the pictures, and "any such flag" in the second and third limbs uses the same words. |
| F12 | Not open: the text says "or both". |
| F13 | Fixed by the brief. |
| F16, F19, F20 | Inputs or leaves the caller states (`sold by an instrumentality of the United States`, `otherwise taxed`, `a person as section 3797 of title 26 gives the word`), so no reading is fixed in a rule. |
| F17 | A design choice, not a reading: the grant takes no fact about a levy, the two relief questions do. |
| F18 | The other reading (silent: refuse) would change the answer for an event that is none of the five. It is not open: 105(b) says 105(a) "applies only with respect to" the five, so for another event the subsection does not apply, and FALSE (it does not say so) is the text's answer. |
| F21 | Both answers are refusals or FALSE; the encoding refuses because section 104 has its own rule and the questions cannot say FALSE for a tax that rule may govern. |
| F23 | A design choice, not a reading: "may the State tax it" is TRUE only if the text gives the State power, and section 114 only limits; the other answer (TRUE where 114 does not forbid) would assert a power the text does not give. |
| F25 | No other reading: "not less than 10 years" is 10 or more. |
| F27 | The other reading (a condition that the series include income of (A) to (H)) would change the answer for a series that includes none. It is not open: "which may include" is permissive. |
| F29 | The other reading (the provider as a whole, or any assignment) would change the answer. It is not open: the sentence's subject is "any enhanced zip code assignment changed in accordance with section 121"; since finding 1 the encoding limits it to a home service provider and an enhanced zip code, which the definition of the assignment in 121(a)(2) names ("the assignment of a taxing jurisdiction by a home service provider under section 120"). |
| F30 | The other reading (a rebutted presumption means due diligence is lacking) would change the answer for a rebutted presumption with a finding of due diligence on the whole evidence. A rebuttable presumption that has been rebutted falls away and the question is decided on the evidence, which is the ordinary meaning and the one taken. |
| F33 | The other reading (the harbor ends the day a database is provided) would change the date. It would leave (b)(2), "6 months after such State or a designated database provider ... provides such database", with nothing to say, so (b) controls. |
| F35, F36 | No: the input is a date the caller states (the date both bodies had approved; the date a database was provided, by whoever provided it), so the caller's reading is the date given. |
| F37 | No: each condition is a finding the caller states, "at every level" being the finding. |
| F38 | No other reading: "9 or more digits". |
| F40 | **Yes:** FALSE in place of a refusal, or a refusal in place of FALSE. It is not a reading of words but of what a yes-or-no question about a grant, about relief or about a limit can say, and the answers chosen keep FALSE from saying more than the text does. Not an input. |
| F41 | The other reading (4 July 1948 for 1947) would answer where the encoding refuses; a State admitted in 1947 on or before 30 July is one of the 48, so the year alone does not say, and the message now says so. |
| F44 | **Yes:** a date other than the bill's issue date would give other answers. The application date is stated in Pub. L. 106-252 section 3(b) and is not open, and refusing an earlier bill was asked for in review; that the date asked about is the bill's issue date is a choice of this encoding. Not an input. |
| F45 | **Yes.** The dates and the two "never" facts are inputs; what a pending limb does to a bill already issued is not. It is taken from the order of time (a limb's period starts when the limb happens), and refused where the answer turns on the future. |
| F47 | No: the application date is stated in the notes; not a reading. |
| F48 | **Yes:** answering $100 for an earlier act under F42 TRUE would answer where this refuses. The date is stated in the notes; refusing rather than answering $100 is this encoding's choice, because an earlier fine law may have allowed more and it is not encoded. Not an input. |
| F49 | **Yes,** for facts stated as of an earlier time than the bill: a limb that happened in between would be missed. The encoding cannot know when facts were stated, so it says what it assumes. Not an input. |
| F50 | **Yes:** FALSE where this gives no answer. It is the form of the answer, not a reading of words, and it follows the application date (F44). Not an input. |
| F52 | No: a sale that may not be taxed leaves no liability for the harbor to relieve. |
| F53 | **Yes:** a charge (a) does not describe would be answered. Giving it no answer was asked for in review; that "levied by a taxing jurisdiction" governs both ways of levying is a choice of this encoding. Not treated as open: (a) is the section's statement of what the sections apply to, and read as not limiting they would apply to a tax on anything at all. The argument from (b)(3) against this is recorded (7.13). Not an input. |

## 7. What the text turns out to say (findings)

7.1. **No year after 1947 alone settles the date a star takes effect.** Every calendar year from 1948 on contains 1 January (whose next 4 July is that year's) and 31 December (whose next 4 July is the next year's), on either reading of F1, so "admitted during 2027" gives two possible dates, 4 July 2027 and 4 July 2028; the year function refuses, and a range settles it only if it lies on one side of 4 July.
For 1947 and earlier the year function refuses for other reasons (F2, F41): for a year before 1947 the year alone says that the State is among the 48 of section 1 and gets no star, so there is no date; for 1947 the year does not say whether the admission was on or before 30 July, which decides whether there is a date (4 July 1948) or none.
The brief asks for a function that "answers when the year alone settles the date"; no year does, and the function that exists answers only where a range does.

7.2. **The heading of section 3 says "mutilation of flag", and no word of the text is of that kind: the limb was struck out in 1968.**
The amendment note says Pub. L. 90-381 struck out "or who, within the District of Columbia, shall publicly mutilate, deface, defile or defy, trample upon, or cast contempt, either by word or act, upon any such flag, standard, colors, or ensign" (`usc04-notes.txt` line 25).
The heading is left over from the text as it was. The encoding is of the present text, and the three limbs take no date of the act, so an act before 5 July 1968 (the source credit, `usc04.txt` line 27) is answered without that limb. A search of line 26 for `mutilat`, `burn`, `destroy`, `deface`, `cut`, `tear`, `trample` and `desecrat` finds none.
The acts the text lists are placing matter on a flag, exposing a flag that bears matter, and making or dealing in merchandise that bears a picture of one; the nearest to mutilation is placing a word, mark or design upon a flag.
The brief's phrase "advertising on or mutilating the flag" is therefore taken from the heading, not the text.

7.3. **The brief's fourth proof obligation is proved or refuted according to readings the text leaves open, and according to a fact about who a tax falls on that the data model does not carry.**
Section 110(b) makes a tax "levied on, with respect to, or measured by, sales, receipts from sales, purchases, storage, or use" a sales or use tax.
Section 107(a)'s second limb excludes "any tax with respect to sale, purchase, storage, or use of tangible personal property sold by the United States ... to any authorized purchaser", with no "receipts from sales" in its list.
Two readings decide it: whether a tax on receipts from a sale is a tax "with respect to" the sale (F39), and whether "with respect to" reaches a tax levied on or measured by the sale (F15).
"Sections 105 to 107 never authorize a sales or use tax on a sale by the United States to an authorized purchaser" is checked through both grants, sections 105 and 106, since a tax can be both a sales or use tax and an income tax (7.6).
The verdicts are in section 8.
With F15 TRUE and F39 TRUE it is **proved**.
With F15 TRUE and F39 FALSE (the section's own list) it is **refuted** where nothing is said of who the tax falls on; the witness is a tax on receipts from sales only that is levied on, and collected from, nobody.
That witness is a model of nothing: receipts from a sale by the United States are received by the United States, and a tax on them is a tax "on or from the United States", which the first limb of 107(a) excludes.
The encoding takes the tax, the seller and who is taxed as separate facts and does not tie them (a user states each), so the tie is a premise of the obligation and not a rule of the encoding (finding 10 of the review; I registered the shape rather than changing it, decided by Claude 2026-12-17, pending Meng's review).
With the tie added as a premise ("a tax on receipts from sales alone falls on the seller that received them"), F39 FALSE is **proved**.
With F15 FALSE a tax levied on the sale, and not "with respect to" it, on someone who is not the United States escapes both limbs, so the obligation is **refuted** even with the tie: that is a consequence of the reading, not a defect of the encoding.
Where the tax is, besides, one on the sale, purchase, storage or use, the obligation is proved under either value of F39, with F15 TRUE.
It is a question for a lawyer whether the list of 107(a) was meant to be closed and what "with respect to" reaches.
The first deposit reported the refutation as turning on the words "with respect to" alone and checked only section 105; that was too much weight on an untied witness.

7.4. **Section 120(a) and (b)(2) point in opposite directions.** Subsection (a) opens "If neither a State nor designated database provider provides an electronic database under section 119", a condition that stops being true the day a database is provided.
Subsection (b) says (a) applies to a provider in compliance "with respect to a State for which an electronic database is not provided under section 119 until the later of ... (2) 6 months after such State or a designated database provider ... provides such database", which keeps (a) alive for six months after the State has one.
Read literally, (b)(2) has (a) apply to a State for which a database "is not provided" until six months after it is provided.
The encoding gives effect to (b) (F33): the harbor lasts until the termination date, whether or not a database has since been provided.

7.5. **"State" is defined three ways in the sections encoded.** Section 110(d): "includes any Territory or possession of the United States". Section 114(b)(3): "includes any political subdivision of a State, the District of Columbia, and the possessions of the United States". Section 104(c): "Territory" includes Guam.
The first does not include the District of Columbia or a political subdivision; the second does not mention a Territory.
Each section keeps its own definition and nothing carries one over to the other.

7.6. **A gross receipts tax on sales is both a "sales or use tax" (s 110(b), "receipts from sales") and an "income tax" (s 110(c), "gross receipts").** Sections 105 and 106 can both speak to it, with commencement dates on events and on receipts respectively; both are 31 December 1940.
The tests assert this (`tests-federal-areas.l4`).

7.7. **Section 3's "$100" is probably not the whole of the law, and whether it stands is an input (F42).**
Section 3 says "a fine not exceeding $100".
18 U.S.C. 3571(b) and (c) (text in the Title 18 deposit, `usc18.txt`, which is at release point Public Law 119-121, where Title 4 is at 119-142) let an individual, or an organization, who has been found guilty of an offense be fined "not more than the greatest of" the amount the offence's own law specifies and several others. For an individual, among them "(6) for a Class B or C misdemeanor that does not result in death, not more than $5,000" and "(4) for a misdemeanor resulting in death, not more than $250,000"; for an organization the figures are $10,000 and $500,000:

> Except as provided in subsection (e) of this section, an individual who has been found guilty of an offense may be fined not more than the greatest of— (`usc18.txt` line 14949)
> (1) the amount specified in the law setting forth the offense; (`usc18.txt` line 14950)
> (6) for a Class B or C misdemeanor that does not result in death, not more than $5,000; or (`usc18.txt` line 14955)

3571(e) keeps a lower fine in the offence's own law only in one case:

> If a law setting forth an offense specifies no fine or a fine that is lower than the fine otherwise applicable under this section and such law, by specific reference, exempts the offense from the applicability of the fine otherwise applicable under this section, the defendant may not be fined more than the amount specified in the law setting forth the offense. (`usc18.txt` line 14969)

Section 3's text has no reference to any section, title or Code, and no "exempt", "notwithstanding" or "specific" (line 26 was searched for each; its only mention of a fine is "$100"), so on the face of section 3 that condition is not met.
Section 3's last amendment is 1968 and 3571 was added in 1984, so section 3 could not have referred to it; whether 3571(e) then leaves a pre-1984 fine in place, or 3571(b) replaces it, is a question of law, and the encoding does not answer it.
The notes to 3559 and 3571 say that both apply only to offenses committed from 1 November 1987 (`usc18-notes-3559-3571.txt` lines 6, 9 and 15), so the fine takes the date of the act, and under F42 TRUE an earlier act is refused (F48): what an earlier fine law allowed is not encoded.
18 U.S.C. 3559(a)(8) classes an offense not otherwise graded by letter "if the maximum term of imprisonment authorized is ... (8) thirty days or less but more than five days, as a Class C misdemeanor", and section 3's thirty days fit.
The input `18 U.S.C. 3571 sets the maximum fine for a misdemeanor under section 3` takes the fine from 3571: TRUE takes the figure for the person (the inputs `an individual` and `the offense resulted in death`), FALSE keeps section 3's $100, and the punishment questions take it.
Section 3 punishes "any person", so the figure depends on the person; what an "organization" is (18 U.S.C. 18) was not read, and `an individual` FALSE means one.
Not encoded, and each could raise the figure: 3571(d) (a fine of "twice the gross gain or twice the gross loss" where the person gained or another lost money), and every class of misdemeanor but the one section 3 falls in.
The first deposit took only the individual's $5,000 and dropped the "individual" and "does not result in death" conditions (finding 9 of the review).
The lead's relay of a web-fetch report gave the same 3571(b)(6) figure, the (e) condition and the 3559(a)(8) class; I checked all three against the deposit rather than the report, and the deposit adds the "greatest of" wording and (d).

7.8. **Source quirks, quoted as data.** The heading of section 107 carries a footnote ("Probably should be 'purchasers'") and the heading of section 104 another ("Probably should be followed by a semicolon"); section 114 has no subsections (c) and (d); section 121 has no subsection (b).
The bundle's text keeps them as the OLRC prints them.

7.9. **The source credit of section 1 shows no amendment after 1947.** Section 1 still fixes "forty-eight stars", and the text has no list of States and no rule that makes the stars fifty today beyond section 2's one-star-per-admission and the Executive Order that section 5 cites.
A reader who asks "how many stars does the flag have today" must supply the admission dates after 30 July 1947 as inputs; the encoding does not know them, and I did not write them in from memory.

7.10. **`BUT WITH` is not read by `main` 109 or `main` 116.** `` `x` MEANS `y` BUT WITH f IS TRUE `` stops with `unexpected WITH` at the `WITH`, on both (probe run 2026-12-17).
`dialects.md` does not list it.
The tests build every record in full for that reason.

7.11. **What a section 120 limb "not yet" and "never" are.** "Until the later of (1) ... or (2) ..." states an end date only when both limbs have dates, or when one has a date and the other never will (F32 on the reading chosen).
For a bill already issued the question is narrower than the end date: a pending limb cannot have ended the harbor, so the bill is covered, except where a limb that never happens would be ignored (F32 FALSE) and the bill is dated after the other limb's end; only then does the answer depend on the future (F45).

7.12. **The relief questions and the grant questions mean different FALSEs.** "Do sections 105 to 110 give the State the power" is FALSE where they do not give it; "does section 105(a) say the Federal area is no ground for relief" is FALSE where the subsection is not applicable or an exception takes the tax out, and refuses where the subsection does not speak at all.
Neither FALSE says the State may not tax, or that the Federal area is a ground for relief.

7.13. **Section 116(b)(3) excepts nothing that (a) had not already left out.** Subsection (a) reaches a charge levied "as a fixed charge for each customer or measured by gross amounts charged to customers".
Paragraph (b)(3) excepts compensation for the use of public property "provided that such tax, charge, or fee is not levied by the taxing jurisdiction as a fixed charge for each customer or measured by gross amounts charged to customers", which are the same words.
So a charge that (b)(3) excepts is one that (a) never described, and the harbor question answers it under (a). The rule of (b)(3) is written out and tested on its own.

## 8. What the checks print

**`check.sh` with the newest cached `main` build (build 117), verbatim:**

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.117 (main, d5d1d05, 2026-12-17)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
t4-federal-areas.l4                            0         0       0        0         0 |      0         0       0        0  same
t4-flag-in-dc.l4                               0         0       0        0         0 |      0         0       0        0  same
t4-flag-stars.l4                               0         0       0        0         0 |      0         0       0        0  same
t4-mobile-sourcing.l4                          0         0       0        0         0 |      0         0       0        0  same
t4-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
t4-retirement-income.l4                        0         0       0        0         0 |      0         0       0        0  same
t4-test-independent.l4                         0      1818       0        0         0 |      0      1818       0        0  same
tests-federal-areas.l4                         0       218       0        0         0 |      0       218       0        0  same
tests-flag-in-dc.l4                            0       213       0        0         0 |      0       213       0        0  same
tests-flag-stars.l4                            0        90       0        0         0 |      0        90       0        0  same
tests-mobile-sourcing.l4                       0       416       0        0         0 |      0       416       0        0  same
tests-retirement-income.l4                     0       181       0        0         0 |      0       181       0        0  same
TOTAL (12 modules)                             0      2936       0        0           |      0      2936       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.7.117 (main, d5d1d05, 2026-12-17), clean=true
```

**`check.sh` with `L4_MAIN_BUILD=109`, verbatim:**

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.109 (main, 4c887e0, 2026-11-04)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
t4-federal-areas.l4                            0         0       0        0         0 |      0         0       0        0  same
t4-flag-in-dc.l4                               0         0       0        0         0 |      0         0       0        0  same
t4-flag-stars.l4                               0         0       0        0         0 |      0         0       0        0  same
t4-mobile-sourcing.l4                          0         0       0        0         0 |      0         0       0        0  same
t4-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
t4-retirement-income.l4                        0         0       0        0         0 |      0         0       0        0  same
t4-test-independent.l4                         0      1818       0        0         0 |      0      1818       0        0  same
tests-federal-areas.l4                         0       218       0        0         0 |      0       218       0        0  same
tests-flag-in-dc.l4                            0       213       0        0         0 |      0       213       0        0  same
tests-flag-stars.l4                            0        90       0        0         0 |      0        90       0        0  same
tests-mobile-sourcing.l4                       0       416       0        0         0 |      0       416       0        0  same
tests-retirement-income.l4                     0       181       0        0         0 |      0       181       0        0  same
TOTAL (12 modules)                             0      2936       0        0           |      0      2936       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.6.109 (main, 4c887e0, 2026-11-04), clean=true
```

Every module reads the same on both `main` builds.
Neither run can see a different `#TRACE` outcome, and this encoding has no regulative rule and no `#TRACE`, so there is nothing for the check to miss on that count.
The `checked_with` list in `encoding.json` has the rows `check.sh` wrote: one for `unstable-20261216-c9fac6b`, role `writer`, and one for each of the two `main` builds named above, role `main-check`, all over the present modules.

**`srcrefs.py check --refs` and `--strict`**, over the six modules and the five test files (the independent file has no source locators and is not checked):

```
$ python3 -I srcrefs.py check --refs usc04.txt <the six modules and five test files>
srcrefs check: 152 src: lines, 85 runs, 122 locators, 0 problems
exit status 0
$ python3 -I srcrefs.py check --strict usc04.txt <the six modules and five test files>
srcrefs check: 152 src: lines, 85 runs, 122 locators, 0 problems
exit status 0
```

**`proofs/prove.sh`** (`unstable-20261218-06ddf83`, z3 4.16.0), verbatim except that each long line is cut at 200 characters, keeping at the end of a proved line the tool's count of the points where the premises held:
Run again on 2026-12-23 with an `l4` built from `unstable` at c25b9c9da5 (the commit of the prerelease `unstable-20261223-c25b9c9`; its `l4 --version` prints `dev`) and z3 4.16.0, `l4 prove` gives the same verdict at every line and the same `coverage:` line.

```
l4: unstable-20261218-06ddf83 (unstable, 06ddf83, 2026-12-18)
solver: Z3 version 4.16.0 - 64 bit
l4 prove: t4-proofs.l4
  proved   t4-proofs.l4:25:1-264  #ASSERT (`a date of admission` GREATER THAN `the date sections 1 and 2 were enacted`) IMPLIES ((`the fourth day of July next succeeding the admission` OF `a date of a ... (the evaluator agreed at 44 sample points, 22 of them where the premises hold)
  proved   t4-proofs.l4:26:1-277  #ASSERT (`a date of admission` GREATER THAN `the date sections 1 and 2 were enacted`) IMPLIES ((`the fourth day of July next succeeding the admission` OF `a date of a ... (the evaluator agreed at 44 sample points, 22 of them where the premises hold)
  proved   t4-proofs.l4:33:1-255  #ASSERT (`the date the safe harbor terminates when both limbs have occurred` OF `the date the code was approved`, `the date the database was provided`, readings) AT L ... (the evaluator agreed at 64 sample points)
  proved   t4-proofs.l4:34:1-262  #ASSERT (`the date the safe harbor terminates when both limbs have occurred` OF `the date the code was approved`, `the date the database was provided`, readings) AT L ... (the evaluator agreed at 64 sample points)
  proved   t4-proofs.l4:49:1-443  #ASSERT (readings's `residence is tested against the taxing body itself, not the State around it` AND (taxing's `a resident of the taxing State, as determined under i ... (the evaluator agreed at 64 sample points, 22 of them where the premises hold)
  proved   t4-proofs.l4:50:1-505  #ASSERT ((NOT readings's `residence is tested against the taxing body itself, not the State around it`) AND (NOT taxing's `a political subdivision of a State`) AND (t ... (the evaluator agreed at 64 sample points, 12 of them where the premises hold)
  proved   t4-proofs.l4:51:1-531  #ASSERT ((NOT readings's `residence is tested against the taxing body itself, not the State around it`) AND taxing's `a political subdivision of a State` AND (taxing' ... (the evaluator agreed at 64 sample points, 9 of them where the premises hold)
  proved   t4-proofs.l4:104:1-403  #ASSERT (readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale` AND broad AND (`a sales or use tax on a sale by the United St ... (so the claim was checked at one point where the premises hold)
  proved   t4-proofs.l4:105:1-392  #ASSERT (readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale` AND broad AND (`a sales or use tax on a sale by the United St ... (so the claim was checked at one point where the premises hold)
  refuted  t4-proofs.l4:108:1-409  #ASSERT (readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale` AND (NOT broad) AND (`a sales or use tax on a sale by the Uni ...
      counterexample: readings = `Readings of sections 105 to 110` OF FALSE, TRUE, broad = FALSE, sale4 = `Sale of property by the United States or an instrumentality` OF TRUE, FALSE, TRUE, TRUE, FALS ...
      the evaluator agrees: the assertion is FALSE there
  refuted  t4-proofs.l4:109:1-398  #ASSERT (readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale` AND (NOT broad) AND (`a sales or use tax on a sale by the Uni ...
      counterexample: readings = `Readings of sections 105 to 110` OF FALSE, TRUE, broad = FALSE, sale4 = `Sale of property by the United States or an instrumentality` OF TRUE, FALSE, TRUE, TRUE, FALS ...
      the evaluator agrees: the assertion is FALSE there
  proved   t4-proofs.l4:112:1-490  #ASSERT (readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale` AND (NOT broad) AND (`a sales or use tax on a sale by the Uni ... (so the claim was checked at one point where the premises hold)
  proved   t4-proofs.l4:113:1-479  #ASSERT (readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale` AND (NOT broad) AND (`a sales or use tax on a sale by the Uni ... (so the claim was checked at one point where the premises hold)
  proved   t4-proofs.l4:116:1-388  #ASSERT (readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale` AND (`the same, and the tax is on one of the four things sect ... (so the claim was checked at one point where the premises hold)
  proved   t4-proofs.l4:117:1-377  #ASSERT (readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale` AND (`the same, and the tax is on one of the four things sect ... (so the claim was checked at one point where the premises hold)
  refuted  t4-proofs.l4:121:1-488  #ASSERT ((NOT readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale`) AND broad AND (`a sales or use tax on a sale by the Uni ...
      counterexample: readings = `Readings of sections 105 to 110` OF FALSE, FALSE, broad = TRUE, sale4 = `Sale of property by the United States or an instrumentality` OF TRUE, TRUE, TRUE, TRUE, FALSE ...
      the evaluator agrees: the assertion is FALSE there
  refuted  t4-proofs.l4:122:1-477  #ASSERT ((NOT readings's `with respect to in section 107(a) reaches a tax levied on or measured by the sale`) AND broad AND (`a sales or use tax on a sale by the Uni ...
      counterexample: readings = `Readings of sections 105 to 110` OF FALSE, FALSE, broad = TRUE, sale4 = `Sale of property by the United States or an instrumentality` OF TRUE, FALSE, TRUE, TRUE, FALS ...
      the evaluator agrees: the assertion is FALSE there
coverage: 17 #ASSERT: 0 decided by evaluation, not re-proved; 17 obligations: 13 proved, 4 refuted, 0 unknown
not attempted: well-definedness obligations that no #ASSERT asks for; #ASSERTs in imported files; imported rules followed without the safety check, which reads only this file (`the date sections 1 and ...
solver: Z3 version 4.16.0 - 64 bit
l4 prove exit status: 2 (0 all proved; 1 did not check or no solver; 2 a refutation; 3 an unknown; 4 an encoding defect)
prove.sh: the run can be relied on; read the verdict lines above (NOTES.md section 8 records them)
```

What each verdict says:

| obligation | verdict | what it means |
| --- | --- | --- |
| 1. s 2: the effective date is never before the admission and at most one year after it, stated over `the fourth day of July next succeeding the admission` | `proved`, both halves | for every date of admission after sections 1 and 2 were enacted, whether or not the admission day itself counts as "then next succeeding"; the premise held at 22 of 44 sample points |
| 2. s 120(b): the termination date is never earlier than either date it is the later of | `proved`, both halves | **true by construction**, being the definition of `the later of two dates`, and it covers only the case where both limbs have occurred |
| 3. s 114: for a resident or a domiciliary of the State, s 114(a) never forbids its tax | `proved`, three assertions (the taxing body itself under F22 TRUE; a body that is not a subdivision, and a subdivision's surrounding State, under F22 FALSE) | **true by construction**: the rule has the conjunct "not a resident or domiciliary" in it, so a proof shows the conjunct is there; the tests check that facts reach it |
| 4a, F15 TRUE and F39 TRUE, through s 105 and s 106 | `proved`, both | the brief expected `proved`; finding 7.3 |
| 4a, F15 TRUE and F39 FALSE, nothing said of who is taxed, through s 105 and s 106 | `refuted`, both | the witness is a tax on receipts from sales falling on nobody: a model of nothing (finding 7.3) |
| 4c, F15 TRUE and F39 FALSE, the incidence tied, through s 105 and s 106 | `proved`, both | the premise the data model does not carry: a tax on receipts alone falls on the seller |
| 4b, F15 TRUE, the tax on one of the four things s 107(a) lists, through s 105 and s 106 | `proved`, both | under either value of F39 |
| 4a, F15 FALSE, F39 TRUE and the incidence tied, through s 105 and s 106 | `refuted`, both | a tax levied on the sale, not "with respect to" it, on someone else: the consequence of the F15 FALSE reading |

Seventeen assertions: thirteen proved, four refuted, none unknown.
`l4 prove` exits 2 because of the refutations, so the verdict lines are the record.
`proofs/prove.sh` does not pass that status on: it exits 0 whatever the verdicts are, and 1 only where the run cannot be relied on (the file does not check or no solver answers, an `ENCODING DEFECT`, a report with no `coverage:` line, or an `#ASSERT` the evaluator ran itself that failed or raised).
So a proof that stops proving does not fail the script, and a prover that reads more needs no change to it; compare the lines with this table.
No proved verdict is vacuous: each proved implication says at how many points the premises held (22 of 44 sample points for both halves of obligation 1; 22, 12 and 9 of 64 for the three of obligation 3; one point, which the solver found, for each of the six proved in obligation 4), and each premise of obligations 1, 3 and 4, run as `premise IMPLIES FALSE`, is refuted.
Obligations 2 and 3 hold by construction as said above; obligations 1 and 4 do not.
No obligation covers the end date where a limb has not happened or never will (those dates are `MAYBE DATE`s and the function that gives the end date has `REFUSE` arms; on `unstable-20261218-06ddf83` `l4 prove` read neither, and on `unstable` at c25b9c9da5 it reads both, so the reason no obligation covers it is that none was written, not a limit of the prover); it is tested over the combinations in `tests-mobile-sourcing.l4` ("A limb that has not happened yet is not a limb that never will").
Obligations 1 and 2 are stated over functions that have no refusal and that build their dates with `DATE_FROM_DMY`, which needs no day number.
The same properties are also tested in `tests-flag-stars.l4` (the effective date on both sides of 4 July and at the year's ends) and `tests-mobile-sourcing.l4` (the termination date in every order of the two dates).
The `l4` of prerelease `unstable-20261218-cd9a20f` (l4-ide commit `cd9a20f80`, which added day-number support in legalese/l4-ide#1110) reads day numbers, `Date` and `YMD` too; an `l4` built from the source of that commit gives the verdicts and reasons recorded in this section, with z3 4.16.0.

## 9. Defaults of the guide departed from

- **`REFUSE`, `#ASSERT REFUSED`, `BECAUSE`** (guide, section 5, which says to avoid them for the stable binary): used, because the brief's target is `main` build 109 or later, which reads them, and the brief asks for refusals.
- **Dates**: `DATE_FROM_DMY`, not `Date day month year` (guide section 5), because the brief says so: when it was written, `l4 prove` could not reason about `YMD` or `Date`; the `l4` of prerelease `unstable-20261218-cd9a20f` (l4-ide commit `cd9a20f80`, which added day-number support in legalese/l4-ide#1110) can.
- **A seat layer as a separate module of plain inputs**: not done; see section 1. The questions take records.
- **`NOT`**: every `NOT` is bracketed.
- **Each `#ASSERT` on one line**: yes, except that `#ASSERT REFUSED ... BECAUSE` puts the message on the next line, which the language allows. The proofs file puts each premise in a helper rule so that each directive is one line.
- **`@export` and `@desc`**: on every exported question and on every input of an exported question.

## 10. Open questions for a domain expert

1. Section 2: should a State admitted on 4 July get its star that day? (F1)
2. Section 3: do the qualifiers of the definition reach an actual flag (and must an actual flag be shown to be of the United States); must the colors, the stars and the stripes all be shown; does "for exhibition or display" reach the second limb; and does 18 U.S.C. 3571 replace the $100, given that section 3 makes no reference to it and predates it? (F5, F6, F8, F42, 7.7)
3. Section 107(a): is a tax on receipts from a sale a tax "with respect to" the sale (F39), does "with respect to" reach a tax levied on or measured by the sale (F15), and was the list meant to be closed? (7.3)
4. Section 114: is a political subdivision tested for residence against itself or against the State around it (F22; a resident of the State who lives outside the city is forbidden the city's tax on the first reading and not on the second); what does "not less frequently than annually" ask (F24); does the partner arrangement count for a surviving spouse (F43)?
5. Section 120: does the harbor apply on the termination date (F31); what does "the later of" mean when a limb never happens (F32); is the date the harbor is asked about rightly read as the date the customer bill was issued (F44); when does a binding notice not complied with cost the harbor (F46)?
6. Section 120(b): does "18 months after" a day the later month does not have end on its last day, or carry over (F34)?
7. Do the questions, with their `@desc`s, read as a person would ask them? The inputs are records, not plain facts, and the readings are inputs a person may not know how to set.
8. Does subsection (b) of the note under section 104 (civil airports) take sales and use taxes on aircraft fuel and servicing out of the reach of section 105, or only out of the protection of subsection (a)?
9. Should an act before 5 July 1968 be answered under section 3 as it then read, or a sale before September 1954 under section 107(b) as it then read?
10. Does the note under section 105 (the Capitol and other places under the control of Congress) reach any tax that sections 105 to 107 authorize, given that section 110(d) does not name the District of Columbia?
11. Closed 2026-12-18: section 116(a) is now asked (F53, F54). Whether it is a condition at all is F53, with the argument the other way in 7.13.

## 11. Copied modules

None. No module was copied from another encoding.
`t4-retirement-income.l4` imports `t4-federal-areas.l4`, which is in this folder and was written for this row.

## 12. What would need doing before this is worth relying on

- A lawyer reads each module section by section against the statute (the brief's step 11, "HG1") and rules on the forks of section 6.
- The independent test pass was run (`t4-test-independent.l4`); a second one against the changed encoding was not.
- Whether 18 U.S.C. 3571 reaches section 3 (F42, 7.7) is settled by a lawyer, who also reads 3571(d), which is not encoded. *Spence v. Washington*, 418 U.S. 405 (1974) (per curiam) is cited as the brief gives it (the brief's author checked it against govinfo's U.S. Reports listing on 2026-12-17; I did not check it again).
*Texas v. Johnson*, 491 U.S. 397 (1989): a web search I ran on 2026-12-17 returned the page addresses `/491/397` at Cornell LII and Justia and a summary (decided 1989, 5-4, Brennan writing, the burning of a flag in political protest held to be protected expression); a web-fetch report of the Cornell page, relayed to me by the lead, gives the decision date as 21 June 1989 and "We hold that it is not" as the answer to whether a conviction under Tex. Penal Code 42.09(a)(3) is consistent with the First Amendment.
I did not read that report or the opinion myself.
The encoding names both cases and applies neither.
- The attachment to Executive Order 10834 (the positions of the stars) is looked at, if the design matters to a reader.
- The Internal Revenue Code, ERISA and 26 U.S.C. 3797 findings (every "described in" input) are made by someone who has the sections.

## 13. Changes after the independent tests and the adversarial review (2026-12-17)

Every choice below is decided by Claude 2026-12-17, pending Meng's review.
The review (13 findings) was run against the first deposit; each finding's number is used here.

| finding | what was wrong | what changed |
| --- | --- | --- |
| 1 | the section 121 deeming held harmless a body that is not a home service provider and uses no enhanced zip code | the deeming now needs both (F29); tests changed to match |
| 2 | no lower date bound for section 120 | a customer bill issued on or before 1 August 2002 is refused (F44) |
| 3 | the two "no ground for relief" exports returned FALSE where sections 105-110 say nothing, which read as "the Federal area is a ground for relief" | renamed to `does section 10x(a) say ...`, FALSE and refusals defined as in F40 |
| 4 | F32 FALSE treated "no database yet" as "never" and stated an end date a later database would move | not yet and never are told apart (F45); a pending limb refuses the harbor question only where F32 is FALSE and the bill is after the dated limb |
| 5 | readings the text leaves open were constants | F5, F6, F8, F14, F15, F22, F24, F26, F28, F34, F43 and F46 are inputs, tested both ways; section 6.1 says why each remaining constant is one |
| 6 | F22's other reading was described the wrong way round | corrected, and open question 4 |
| 7 | the partner arrangement counting for a non-partner was an unregistered fork | F43 |
| 8 | "subject to section 121" was encoded only in the provider's favour | the date of a binding notice not complied with, and an input for whether it takes the harbor away (F46) |
| 9 | the 3571 TRUE figure dropped "individual" and "does not result in death" | both are inputs, and (b)(4), (c)(4), (c)(6) are encoded; the `@desc` says so |
| 10 | obligation 4's "refuted" rested on a tax falling on nobody, and only section 105 was checked | the incidence is a premise, the obligation runs through 105 and 106, and the untied form is kept to show the dependence |
| 11 | obligations 2 and 3 hold by construction; nothing covered the end where a limb is NOTHING | said in section 8; tests cover the combinations |
| 12 | refusal messages that stated something false or did not name the missing fact | a year before 1947 and 1947 have different messages; the straddle message no longer asks for F1, which is an input |
| 13 | section 8 said of 4b something the tool did not print | section 8 reworded, and the non-vacuity of the proved verdicts was checked and is described there |

**The independent test file.** It was written by another session from the brief and the source, and run first against the first deposit (1,818 assertions, 2 failing: M7, an actual flag with no finding made).
I changed only its call shapes, no expected value, and it now passes: 1,818 assertions, 0 failing.
The edits, all mechanical:

- builder: `T4I Exposing a flag that bears matter` gains the fields `for exhibition` and `for display`
- builder: `T4I Source of the income` gains the field `providing for the payments to be made to a retired partner`
- builder: `T4I Taxing body and taxpayer` gains the fields about the State around the taxing body
- builder: `T4I Series of payments` gains the field `longest gap between two payments, in months`, 0 (read only under F24 TRUE, which no call of this file takes)
- builder: `T4I Home service provider` gains the field for the date of a binding notice, NOTHING (no notice)
- constants: one value for each of the four records of readings one for the person fined, and one each for the tax billed and the service billed of section 116 (a charge levied by a taxing jurisdiction as a fixed charge for each customer, for mobile telecommunications services, and a service neither exception names), placed before the first test section; the section 120 record includes `a binding notice not complied with takes the harbor away from its date`, TRUE (F46; no call of this file has a notice, so it changes no answer), `section 116(c) takes the harbor away from prepaid calling and air-ground service`, TRUE (F51), and `the words for mobile telecommunications services in section 116(a) qualify the fixed charge too`, TRUE (F54)
- call shape: 2 assertion(s) marked M7 take the readings with F5 FALSE (`T4I readings of section 3, an actual flag needing no qualifier`) in place of `T4I readings of section 3`
- call shape: 19 call(s) of `am I guilty of a misdemeanor under section 3` now take `T4I readings of section 3`
- call shape: 301 call(s) of `am I held harmless on this date` now take TRUE TRUE `T4I readings of section 120` `T4I tax billed` `T4I service billed`
- call shape: 69 call(s) of `do sections 105 to 110 give the State the power to levy its sales or use tax in the Federal area` now take `T4I readings of sections 105 to 110`
- call shape: 54 call(s) of `do sections 106 to 110 give the State the power to levy its income tax in the Federal area` now take `T4I readings of sections 105 to 110`
- call shape: 8 call(s) of `does section 105(a) say the Federal area is no ground for relief from this sales or use tax` now take `T4I readings of sections 105 to 110`
- call shape: 3 call(s) of `does section 106(a) say the Federal area is no ground for relief from this income tax` now take `T4I readings of sections 105 to 110`
- call shape: 101 call(s) of `does section 114 forbid the State to tax this retirement income` now take `T4I readings of section 114` `T4I date the amount was received`
- call shape: 27 call(s) of `may the State tax this retirement income` now take `T4I readings of section 114` `T4I date the amount was received`
- name: 3 call(s) of `is the Federal area no ground for relief from the income tax` now call `does section 106(a) say the Federal area is no ground for relief from this income tax` (finding 3)
- name: 8 call(s) of `is the Federal area no ground for relief from the sales or use tax` now call `does section 105(a) say the Federal area is no ground for relief from this sales or use tax` (finding 3)
- call shape: 17 call(s) of `section 105 gives the State the power to levy this sales or use tax in the Federal area` now take `T4I readings of sections 105 to 110`
- call shape: 2 call(s) of `section 120(a) holds the provider harmless from this liability` now take `T4I readings of section 120`
- call shape: 104 call(s) of `section 3 deems the person guilty of a misdemeanor` now take `T4I readings of section 3`
- call shape: 385 call(s) of `the date 18 months after the code was approved` now take `T4I readings of section 120`
- call shape: 384 call(s) of `the date 6 months after the database was provided` now take `T4I readings of section 120`
- call shape: 23 call(s) of `the date my safe harbor ends` now take TRUE TRUE `T4I readings of section 120`
- call shape: 17 call(s) of `the date the safe harbor terminates when both limbs have occurred` now take `T4I readings of section 120`
- call shape: 34 call(s) of `the date the safe harbor terminates, if it does` now take `T4I readings of section 120`
- call shape: 10 call(s) of `the most I can be punished by under section 3` now take `T4I person fined` `T4I readings of section 3`
- call shape: 3 call(s) of `the most section 3 allows a court to impose for a misdemeanor under it` now take `T4I person fined`
- call shape: 25 call(s) of `the most section 3 punishes this act by` now take `T4I person fined` `T4I readings of section 3`
- call shape: 10 call(s) of `the punishment imposed is within what section 3 allows` now take `T4I person fined`

**Where its two sets of expectations could not both hold.** M7 expects a genuine flag with no finding made to count; M10 expects a flag that is not of the United States, with the other findings made, not to count.
In the facts the model carries, M10's thing has every fact M7's has and more, and the rule is monotone in them: if M7's flag counts, M10's counts.
So no one value of F5 passes both.
The two M7 assertions are given F5 FALSE and every other assertion F5 TRUE (the value the first deposit took as a constant).
Under FALSE the `itself` record is the caller's statement that the thing is a flag of the United States; the other findings (of the United States, evidently purporting, colors, stars, stripes, the average person) are asked only of a picture or representation.
A lawyer who holds F5 FALSE and wants nationality asked of an actual flag would need a separate fact, which the model does not have.

**The second reader.** A second reader checked the result of these changes on 2026-12-17 and found no wrong TRUE or FALSE in what it probed.
It found that the harbor question refused every bill when neither limb had happened (now answered, F45), that the two grant questions did not say that FALSE is no bar (their `@export`s now say it), that this file claimed more about readings than the encoding bears out (sections 2 and 6.1), that the status text of the source files still said "no encoding", that the range of admission dates across 30 July 1947 did not name the missing fact, and that section 116's exclusions were not asked.
Section 116 was encoded afterwards (2026-12-18): (b) and (c) first, then (a), with F51 and F54 as inputs.
