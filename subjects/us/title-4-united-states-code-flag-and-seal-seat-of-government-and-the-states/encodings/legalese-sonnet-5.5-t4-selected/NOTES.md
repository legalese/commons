# NOTES: selected sections of Title 4 of the United States Code, row `legalese-sonnet-5.5-t4-selected`

STATUS: draft. No domain expert has read this encoding against the statute, and no independent test pass was run.
Written 2026-12-17 by one Sonnet 5.5 agent working alone from a brief (two files, `brief-e2-title4.md` and `brief-common.md`, that are not part of this deposit), against release point Public Law 119-142 of the United States Code.

**Target compiler: `main`, build 109 or later** (decided by Claude 2026-12-16, pending Meng's review: build 109 is the first `main` build that reads `REFUSE`).
Every module was run with the `unstable` prerelease `unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16)` and with two `main` builds, `1.6.109 (main, 4c887e0, 2026-11-04)` and `1.7.116 (main, e6f53e1, 2026-12-14)`; section 8 has the output.
It is not written for build 98 and does not run there (no `REFUSE`).
`JL4_LIBRARY_PATH` was unset throughout.
The proofs in `proofs/` target `unstable`, because `l4 prove` is not in `main` and the proofs read section `GIVEN`s, which `main` rejects; `check.sh` does not run that folder.

**The source** is `../../registers/source-bundle/usc04.txt`, a plain-text rendering of the OLRC's USLM XML made by a converter script (`usc04.meta.json` records it, sha256 `073e0c0aadbd724ad63049a5e1e4bab34acf9ee7aed7649ecb1f973b0780c106`).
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
| ss 105-107, 109, 110, State taxes in Federal areas | `t4-federal-areas.l4` | a taxpayer | "May the State levy its sales or use tax, or its income tax, on this sale, use or income of mine, although it was in a Federal area?" The exported questions ask what the text answers: whether sections 105 to 110 *give the State the power* (TRUE: they do; FALSE: these sections do not give it, which is not a bar), and whether the Federal area is *no ground for relief* from a tax the State levied (fork F40). |
| s 114, retirement income | `t4-retirement-income.l4` | a retiree | "May State S tax this retirement income of mine?" |
| ss 119(a), 120, 121, 124, the safe harbor | `t4-mobile-sourcing.l4` | a home service provider | "Am I held harmless in State S on date D?" |

The guide (section 3) asks for a seat layer as a separate module that imports the longer modules.
Here each unit's module holds both the rules and the exported questions, in a closing `§` section called "The ... questions", because the brief fixes five units, each its own module after the shared one, and no longer encoding of Title 4 exists to layer over.
No official gets a seat: the Secretary of a department (s 107(b)), the President (s 10), a taxing jurisdiction (s 121) and the court (s 3) appear only as what they mean for the person in the seat, and as inputs.

The guide also asks for plain inputs, one for each fact the person can state.
These questions take records of facts, one `BOOLEAN` field for each alternative the text lists (the shared types are all in `t4-nouns.l4`), with an `@desc` on each record that says what the person is asked, because section 3 alone has 62 `BOOLEAN` leaves.
That is the house form 1 of the `writing-l4-rules` skill and the resolution the skill asks for, and a departure from the guide's form (section 9 below).

## What is encoded

Sections 1 and 2 (the 48 stars as enacted, one star added on each admission, effective on "the fourth day of July then next succeeding such admission"); section 3 in full (the three limbs, the definition, the punishment, and, as an input, whether 18 U.S.C. 3571 raises its fine, which takes 18 U.S.C. 3559(a)(8) and 3571(b)(1), (6) and (e) from the Title 18 deposit); sections 105, 106, 107, 109 and 110; section 114(a), (b)(1) to (4), the closing sentences of (b)(1), and (e); section 120, with sections 119(a), 121 and 124 as far as section 120 needs them.
It is **not** an encoding of Title 4: 47 sections are in the bundle, and this encodes sections 1, 2, 3, 105, 106, 107, 109, 110, 114, 120 and parts of 119, 121 and 124 (section 114 without its never-enacted (c) and (d), section 119 only as an input, section 121 only its deeming, section 124 only paragraphs (4) and (5)).
Section 10 is read and answered in section 4 below and is not encoded.

Modules, in the order to read them:

| file | what it holds |
| --- | --- |
| `t4-nouns.l4` | `DECLARE` only: 23 records and 2 enumerations, 196 fields (184 `BOOLEAN`, 5 `NUMBER`, 7 records), grouped by unit. |
| `t4-flag-stars.l4` | ss 1-2. Five exported questions. |
| `t4-flag-in-dc.l4` | s 3. Two exported questions. |
| `t4-federal-areas.l4` | ss 105-107, 109, 110. Four exported questions. |
| `t4-retirement-income.l4` | s 114. Two exported questions. Imports `t4-federal-areas.l4` for `the tax is an income tax` (s 114(b)(2) points at s 110(c)). |
| `t4-mobile-sourcing.l4` | ss 119(a), 120, 121, 124. Two exported questions. |
| `tests-flag-stars.l4`, `tests-flag-in-dc.l4`, `tests-federal-areas.l4`, `tests-retirement-income.l4`, `tests-mobile-sourcing.l4` | the assertions: 78, 165, 183, 134 and 174, 734 in all. |
| `proofs/t4-proofs.l4`, `proofs/prove.sh` | the four proof obligations of the brief (section 8). |

How the tests were made: for each definition made of lists, the expected values come from the structure of the text, and the leaf cases were generated from that structure by a throwaway script that is not kept here (for a list joined by "or", each member alone gives `TRUE` and none gives `FALSE`; for a list joined by "and", each member missing on its own gives `FALSE`; under a "not" or "except", the leaf true gives `FALSE`; leaves the rule does not read are true together and change nothing).
The composite cases (the brief's scenarios) were written by hand from the text.
No expected value is copied from the encoding's output.
Each test file except `tests-flag-stars.l4` opens with builder functions of the form ``A record true only for (LIST "word")``, written by the same script, so that a case names the fields that are true and a reader never counts positions; the fields are looked up by name, so reordering a `DECLARE` cannot change a case.

I mutated the rules by hand, in a scratch copy, to see that the tests can fail: the 1940 edge, the section 109 exclusion and the authorized-purchaser test (federal areas); the 10-year edge, the annual frequency, "resident or domiciliary" and the adjustment safe harbour (section 114); 18 and 6 months, "later of", "until", the 9-digit edge, the rebuttal and the designation duty (section 120); the fine and day edges, the $100 figure, a dropped alternative, the District of Columbia gate, the First Amendment refusal and one leaf of the definition (section 3).
Every mutation made at least one assertion fail.
Those mutations are not kept as files.

## 2. How the text is encoded

- **Inert style, one leaf for each alternative.** Each rule quotes the source on `-- src:N | ...` lines, cites it with an `@ref ... (src:N)`, and is written as the source reads: inert strings carry the connecting words and a leaf is a field of a record (`placing's matter`), joined with `...` (and) and `..` / `OR` (or), a bracket round every list.
- **Dates are `DATE`**, built with `DATE_FROM_DMY day month year`; compared with `AT MOST`, `LESS THAN`, `GREATER THAN`, `EQUALS`; month arithmetic only with `add months` and `add years`. No module calls `DATE_SERIAL` or `Day`, none subtracts dates or adds days to a date (checked by `grep` over the modules); `YMD` and `Date` are not used.
  The only periods stated in days are in section 3 (thirty days of imprisonment), which is a `NUMBER` of days compared with a `NUMBER`, not a date calculation.
- **Money** is a `NUMBER` named in dollars (`fine in dollars`, section 3). Each threshold has a test one cent below ($99.99), at ($100) and one cent above ($100.01), and, under the input F42 TRUE, at $4,999.99, $5,000 and $5,000.01; days are tested at 29, 30 and 31, and the Class C edges at 5, 5.01, 30 and 30.01.
- **What the law leaves to a court, a jury or an official is an input or a refusal, never a guess.** Findings the text hands to the finder are named inputs: "evidently purporting" and "the average person ... may believe" (s 3); "having jurisdiction to levy" (s 105); "permitted ... under regulations promulgated by the departmental Secretary" (s 107(b)); "otherwise taxed" (s 109); "substantially equal" (s 114); "due diligence" and whether the presumption was rebutted (s 120(a)); and every "described in section ... of the Internal Revenue Code".
- **What a rule prescribes is kept apart from whether it was complied with.** Section 3's maximum is one function and a check that a punishment imposed is within it is another; section 120(a)'s duty to designate one jurisdiction is one function and whether the provider did it is another; section 2's effective date is one function and "has the star taken effect by D" is another.
- **What the law permits is kept apart from what was done.** `section 105 gives the State the power to levy ...` takes no fact about whether a State levied a tax; `the State levied the tax` is an input only to the two questions about relief from a liability.
- **One event, one call.** One State's admission, one act (`What the person did` is a sum type), one sale, one stream of retirement income, one assignment. The list form of the star count only adds up single-State answers.
- **No `ASSUME`, no `TYPICALLY`, no `SUBJECT TO`, no section `GIVEN`, no `BUT WITH`** in any module of the encoding (the proofs use section `GIVEN`s and are for `unstable`).
- **Refusals.** Thirteen `REFUSE` sites, each naming what is missing, each tested with `#ASSERT REFUSED ... BECAUSE "<the exact message>"`, the long ones with the exact message and the others with the refusal alone: a State admitted on or before the enactment (s 2); a date before the enactment (s 1-2); a range of admission dates that is the wrong way round, or that straddles 4 July (s 2); a year of admission up to 1947, for the earliest and the latest possible date (s 2); a tax to which section 104 applies (s 105, s 105 relief); a punishment the First Amendment may bar (s 3, twice); a fine for an offence that is not a Class C misdemeanor (18 U.S.C. 3571(b), not encoded); a tax section 114(a) does not forbid but section 114 gives no power over (s 114); a safe harbor with no end date (s 120(b)).

## 3. Coverage table

Every row starts `deferred` and is moved as it lands; none is left `deferred`.
Rows are the sections named by the brief and the sections that they refer to; 26 U.S.C., ERISA, 10 U.S.C. and Executive Order 10834 are not deposited, so each is a row of its own, out of scope, and an input wherever the encoding needs it.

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
| 18 U.S.C. 3571(b)(1), (6), (e) | the fine an individual may be given: the greatest of the offence's own amount and $5,000 for a Class B or C misdemeanor; a lower fine kept only by specific reference | encoded | `t4-flag-in-dc.l4`, as the input F42 and the function it selects; the text is in `usc18.txt` (another subject's deposit) |
| 18 U.S.C. 3559(a)(8) | a Class C misdemeanor: thirty days or less but more than five days | encoded | `18 U.S.C. 3559(a)(8) classes ...` |
| 18 U.S.C. 3571(c), (d) | the fine for an organization; twice the gross gain or loss | out-of-scope | not encoded: (c) is another seat, (d) needs facts about gain and loss, and both can raise the figure |
| s 4 | the pledge of allegiance, how rendered | out-of-scope | not named by the brief, and no encoded provision refers to it |
| s 5 | codification of rules and customs of display; the flag "defined according to sections 1 and 2 ... and Executive Order 10834" | out-of-scope | read for section 4 below; its definition of the flag points at ss 1-2 (encoded) and at an Executive Order that is not deposited |
| ss 6-9 | time and occasions, position and manner, respect, conduct | out-of-scope | rules and customs of display, "should" not "shall"; not named by the brief |
| s 10 | the President may alter the rules and customs of display by proclamation | out-of-scope | read, and answered in section 4 below |
| E.O. 10834 | not deposited | out-of-scope | named in section 5; its content is not read |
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
| s 110(a) | "person" as 26 U.S.C. 3797 gives it | encoded | an input, `a person as section 3797 of title 26 gives the word` |
| s 110(b) | "sales or use tax" | encoded | `the tax is a sales or use tax` |
| s 110(c) | "income tax" | encoded | `the tax is an income tax`; used again by s 114(b)(2) |
| s 110(d) | "State" includes a Territory or possession | encoded | `the body that taxes is a State, or a duly constituted taxing authority therein, having jurisdiction` |
| s 110(e) | "Federal area", and its deeming within the State | encoded | the two `the place is a Federal area ...` functions |
| 26 U.S.C. 3797 | the meaning of "person" | out-of-scope | not deposited |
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
| ss 115-118 | Fort Campbell; mobile telecommunications: scope, sourcing, limitations | out-of-scope | not named by the brief; s 124 says its definitions are for "sections 116 through 126", which is a statement of scope, not a use |
| s 119(a) | the electronic database, by the State or a designated database provider, in a prescribed format | encoded | an input only: whether, and when, a database was provided (`a MAYBE DATE`) |
| s 119(b), (c) | notice of updates; a user is held harmless for errors in a database | out-of-scope | section 120 does not use them; (c) is the harbor for a provider that uses a database, not for one that does not |
| s 120(a) | the safe harbor, its conditions, the overlap duty, the deeming, the presumption | encoded | `t4-mobile-sourcing.l4` |
| s 120(b) | termination: the later of 18 months after the code's approval and 6 months after the database | encoded | `t4-mobile-sourcing.l4` |
| s 121(a) | binding notice to change an assignment, prospectively, with consent and a hearing | out-of-scope | read for "subject to section 121"; what it adds is in section 5 below; only the deeming is encoded, as an input |
| s 122, 123 | place of primary use; scope and special rules | out-of-scope | not referred to by section 120 |
| s 124(4), (5) | "enhanced zip code", "home service provider" | encoded | `t4-mobile-sourcing.l4` |
| s 124(3) | "designated database provider" | out-of-scope | the date of provision is one input, whoever provided it |
| s 124(8) | "place of primary use" | out-of-scope | only s 121(a)(1) uses it, and s 121(a)(1) is not encoded |
| s 124(1), (2), (6), (7), (9)-(12) | other definitions | out-of-scope | not used by the encoded provisions |
| ss 125, 126 | nonseverability; no inference | out-of-scope | not named by the brief |
| 26 U.S.C. 401 etc., ERISA s 514, 10 U.S.C. ch. 71 | the sections s 114 cites | out-of-scope | not deposited; each is an input |

**Row counts by disposition: 37 encoded, 4 inert, 19 out-of-scope, 0 deferred; 60 rows.**

## 4. Sections 10 and 5: does the President's power reach the stars?

Section 10 reads:

> Any rule or custom pertaining to the display of the flag of the United States of America, set forth herein, may be altered, modified, or repealed, or additional rules with respect thereto may be prescribed, by the Commander in Chief of the Armed Forces of the United States, whenever he deems it to be appropriate or desirable; and any such alteration or additional rule shall be set forth in a proclamation.

My reading: **it reaches the rules and customs of display that sections 6 to 9 set out, and not the definition of the flag in sections 1 and 2.**
What the text supports: s 10 speaks of "any rule or custom pertaining to the display of the flag ..., set forth herein", and an alteration "shall be set forth in a proclamation"; sections 1 and 2 are not rules of display but the definition of what the flag is (thirteen stripes, forty-eight stars, a star added for each State); and section 5, which introduces the display rules, says they are a "codification of existing rules and customs pertaining to the display and use of the flag" and that "the flag ... for the purpose of this chapter shall be defined according to sections 1 and 2 of this title and Executive Order 10834 issued pursuant thereto", which treats the definition as the thing the rules apply to.
What does not support a firm answer: "herein" is not defined (this section, this chapter or this Act), and the text never says in terms that section 10 does not touch sections 1 and 2.
So the stars are encoded as the statute fixes them, and a proclamation under section 10 is out of scope, but nothing in the encoding would survive a court holding that "display of the flag" includes its design.
Section 5 also incorporates Executive Order 10834 into the definition of the flag.
That order is not in the bundle and has not been read, so how a State's star is arranged on the union, and any rule the order makes about the date a star takes effect, are not known here; the encoding rests on section 2's own words.

## 5. Sections (e) and 121: what kind of provision, and what it adds

**Section 114(e)** says "Nothing in this section shall be construed as having any effect on the application of section 514 of the Employee Retirement Income Security Act of 1974."
It is a **savings clause, a rule of construction**: it creates no right, duty, power or condition, and changes the meaning of no other provision of section 114.
Its whole content is a statement about what section 114 does not do to something else, so there is no fact it could be applied to and no result it could change, and nothing in L4 would be executed by it.
It is quoted in `t4-retirement-income.l4` with its footnote and left inert.
The one thing a reader of the encoding needs from it is a caution: the encoding says whether section 114(a) forbids a State's tax, and not whether ERISA's own preemption (section 514, not deposited) affects the same tax.
The footnote reads "So in original. No subsecs. (c) and (d) have been enacted.", so (e) follows (b) with nothing between; that too is quoted as source data.

**Section 121** adds, to section 120(a)'s "subject to section 121", a power of a taxing jurisdiction (or a State on behalf of its jurisdictions) to give the provider **binding notice to change an assignment under section 120 prospectively, from the date of the notice**, if the jurisdiction decides the assignment does not reflect the correct jurisdiction, provided that a jurisdiction that is not a State has the consent of all affected jurisdictions in the State and that the provider has had an opportunity to show that the assignment is right (121(a)(2)(A) and (B)).
The same section gives the same power over the address used as a customer's place of primary use (121(a)(1)), which section 120 does not use.
Its effect on the harbor, as far as the text goes, is the deeming.
A provider that is told to change an assignment, and does, is protected by the sentence in section 120(a) that "Any enhanced zip code assignment changed in accordance with section 121 is deemed to be in compliance with this section"; that is the one limb encoded, as the input `assignment changed in accordance with section 121`.
The text does not say what follows if a provider does not change an assignment after a valid notice, and whether it then loses the harbor for that assignment is not encoded.
Section 121 has a footnote: "So in original. No subsec. (b) was enacted."

## 6. The fork register

Each row is a question the text leaves open, the reading taken, the other reading, and where it matters.
An **input** means the choice is a named input of the function and both values are tested; a **fork** means the reading is fixed in the rule and the other reading is described here.
Nothing here has been ruled by a court or an agency.

| id | provision | the question | reading taken | the other reading |
| --- | --- | --- | --- | --- |
| F1 | s 2 | a State admitted on 4 July itself: does the star take effect that day or on 4 July of the next year? | **input** `the admission day itself counts as "then next succeeding"`; both values tested | "next succeeding" means after, so the next year (FALSE); "then next succeeding such admission" counts the day itself (TRUE) |
| F2 | ss 1-2 | an admission on or before 30 July 1947 | refuse: it is one of the forty-eight stars of s 1, so a second star would count it twice | none known; a list entry before the enactment is an input error |
| F3 | ss 1-2 | the stars on a date before the enactment | refuse: the text was enacted that day and says nothing about earlier flags | the 48 apply to earlier dates too (the flag had 48 stars from before 1947) |
| F4 | s 2 | an admission date known only to a range or a year | the range function answers if both ends give the same date, else refuses; a year never settles it (finding 7.1) | a rule of thumb that treats the year as mid-year (rejected: it would guess) |
| F5 | s 3, defined term | do "made of any substance ... of any size evidently purporting ... upon which shall be shown ..." qualify every item of the list, including an actual flag, or only a picture or representation? | all of them (reading A): an actual flag must also purport, show the colors, stars and stripes, and be believed by the average person | only the images (reading B); the two readings differ only for an actual flag so worn or small that the average person would not take it for one |
| F6 | s 3 | "the colors, the stars and the stripes, in any number of either thereof, or of any part or parts of either": all three, or any one? | all three, because the list is joined by "and"; "in any number" and "any part" mean one is enough of each | any one of them (a striped cloth); the finding that the average person may believe it a flag then does the work |
| F7 | s 3 | "evidently purporting to be" and "by which the average person ... may believe": one finding or two? | two findings, so each can be tested alone; the brief treats them as one finding | one |
| F8 | s 3, second limb | does "within the District of Columbia" and "for exhibition or display" reach "expose ... to public view"? | the District of Columbia does (the limb continues the opening "Any person who, within the District of Columbia"); "for exhibition or display" does not (it qualifies "place or cause to be placed" in the first limb, and "expose to public view" is itself a display) | both reach it; then a flag exposed to public view but not "for exhibition or display" would be outside, which is hard to imagine |
| F9 | s 3, third limb | does "to advertise, call attention to, decorate, mark, or distinguish" qualify the placing of the representation, or the manufacture or sale? | the placing of the representation on the article ("upon which ... placed a representation ..., to advertise ...") | the dealing |
| F10 | s 3, third limb | "article or thing for carrying or transporting merchandise": two lists crossing | four leaves (article or thing, for carrying or transporting) | one leaf; no case separates them |
| F11 | s 3, second and third limbs | "any such flag": the defined term? | yes, the term as defined | an actual flag only |
| F12 | s 3, punishment | "a fine not exceeding $100 or ... imprisonment for not more than thirty days, or both" | the most is the fine and thirty days together (the fine is F42); "in the discretion of the court" adds nothing to encode | the most is one or the other |
| F13 | s 3 | the First Amendment | not encoded as law: the two individual's questions refuse wherever the text would punish, naming the cases; where the text does not reach the act the answer is FALSE and the punishment is nothing | none (the brief fixes this) |
| F14 | s 110(b) | does "of tangible personal property" qualify all five of "sales, receipts from sales, purchases, storage, or use"? | all five | only "use" |
| F15 | s 107(a), second limb | does "any tax with respect to" cover a tax "levied on" or "measured by" those things as well as one "with respect to" them? | yes, all three relations | only "with respect to"; then a tax levied on sales would escape the exception |
| F16 | s 107(a), second limb | is a voluntary unincorporated organization of personnel (s 107(b)) an "instrumentality" of the United States, so that goods it sells are "sold by ... any instrumentality thereof"? | an input: `sold by an instrumentality of the United States` is a separate finding from where the purchase was made | always yes, or always no |
| F17 | ss 105, 106 | the authorisation and the levy | the grant takes no fact about a levy; only the two relief questions take `the State levied the tax` | one function |
| F18 | s 105(b) | an event that is none of the five listed (a lease, a transfer) | FALSE: the subsection says "only with respect to" | outside the list, the text is silent |
| F19 | s 109 | "any Indian not otherwise taxed" | two leaves, `an Indian` and `otherwise taxed`, the second an input; Title 4 does not define either | a term of art with one meaning |
| F20 | s 105(a) | "No person shall be relieved": which "person"? | the input `a person as section 3797 of title 26 gives the word` | any taxpayer |
| F21 | s 104 | a tax to which section 104 applies | the questions refuse: s 110(b) excludes it from "sales or use tax" and s 104 has its own rule, not encoded | answer FALSE |
| F22 | s 114(b)(3) | for a political subdivision as the "State", is "a resident or domiciliary of such State" tested against the subdivision or the State around it? | the taxing body itself, as the input `a resident of the taxing State, as determined under its laws` is worded | the State around it; then a city's tax on a resident of the State who lives outside the city would be forbidden |
| F23 | s 114 | "may State S tax it?" | FALSE where s 114(a) forbids; a refusal where it does not, because s 114 only limits a State | TRUE where it does not forbid |
| F24 | s 114(b)(1)(I)(i) | "not less frequently than annually": a rate or a longest gap? | at least one payment a year (`payments made per year` AT LEAST 1) | a longest gap of twelve months, or at least one payment in each calendar year (a gap of nearly two years) |
| F25 | s 114(b)(1)(I)(i) | "a period of not less than 10 years" | `years the series is made for` AT LEAST 10, so 10 qualifies and 9.99 does not | none |
| F26 | s 114(b)(1)(I)(i) | adjustments of a kind the sentence does not list | outside the safe harbour: only "substantially equal as paid" can meet the test | the sentence is an example and other adjustments are treated alike |
| F27 | s 114(b)(1)(I)(i) | "which may include income described in subparagraphs (A) through (H)" | permissive, no leaf: it says the series may include such income | a condition that the series include some |
| F28 | s 120(a) | the duty to designate where an enhanced zip code overlaps: a condition of the harbor? | yes: s 120(b) applies the harbor to a provider "in compliance with the requirements of subsection (a)", and the sentence says "must" | an independent duty that does not affect the harbor |
| F29 | ss 120(a), 121 | "Any enhanced zip code assignment changed in accordance with section 121 is deemed to be in compliance" | the assignment is deemed compliant, whatever the provider's other conditions | the provider as a whole |
| F30 | s 120(a) | the rebuttable presumption, once rebutted | the finding on the evidence as a whole decides, as where no presumption arises | rebutted means due diligence is lacking |
| F31 | s 120(a), (b) | "(a) applies ... until ...": does it still apply on the termination date itself? | **input** `the harbor still applies on the termination date itself`; both values tested | n/a |
| F32 | s 120(b) | "the later of (1) and (2)" when a limb never happens (no database ever provided, or the code never approved) | **input** `with a limb that never happens, the later of (1) and (2) waits for it`; TRUE: no end date, the harbor does not end; FALSE: the later of the limbs that did happen; both tested, for either limb missing | n/a |
| F33 | s 120(a), (b) | the opening "If neither a State nor designated database provider provides an electronic database" against (b)(2), which keeps the harbor six months after one is provided | (b) controls: the opening condition is read as "no database has yet been provided, or one was provided within (b)'s period" (finding 7.4) | the harbor ends the day a database is provided |
| F34 | s 120(b) | "18 months after" a 31 August | `add months` clamps to the last day of a shorter month: 31 August 2027 plus 18 months is 28 February 2029, and 31 August 2027 plus 6 months is 29 February 2028 (a leap year) | roll-over: 31 February 2029 is 3 March 2029, three days later; the clamp is the usual convention (a corresponding date, else the last day of the month); no provision of Title 4 says how months are counted (the bundle's other uses of the word are in s 104(b), "the fifteenth day of each month", and in line 383), and Title 1's encoding found that 1 U.S.C. has no such rule either |
| F35 | s 120(b)(1) | approval "by the Federation of Tax Administrators and the Multistate Tax Commission": two bodies, two dates? | one input, the date on which both had approved | the date of the first approval |
| F36 | s 119(a), 120(b)(2) | the State or the designated database provider provides the database | one date, whoever provided it (s 119(a)(1) makes the provider an alternative to the State) | two dates, the earlier or the later |
| F37 | s 120(a) | "each level of taxing jurisdiction" | one `BOOLEAN` for each condition, meaning "at every level" | a finding for each level |
| F38 | s 124(4) | "a United States postal zip code of 9 or more digits" | `digits in the zip code it employs` AT LEAST 9 | none |
| F39 | s 107(a), second limb, and s 110(b) | is a tax on "receipts from sales" (which s 110(b) lists) a tax "with respect to sale, purchase, storage, or use" (which is all s 107(a)'s second limb lists)? | **input** `a tax on receipts from sales counts as a tax with respect to the sale`; both values tested and proved over (finding 7.3). FALSE keeps to the section's own list, TRUE counts such a tax | n/a |
| F40 | ss 105, 106 against s 114 | an exported question about a grant answers FALSE where the grant does not apply, but s 114's question about a limit refuses where the limit does not apply | the two sections do different things: ss 105 and 106 are grants, so "do these sections give the State the power?" is answered FALSE (not given) with no refusal, and the question and its `@export` say that FALSE is not a bar; s 114 only limits, so "may the State tax it?" has no answer from the text where the limit does not apply and refuses | refuse in both, or answer FALSE in both |
| F42 | s 3 and 18 U.S.C. 3571, 3559 | does 3571(b) replace section 3's "$100"? | **input** `18 U.S.C. 3571 sets the maximum fine for a misdemeanor under section 3`, both values tested. TRUE takes the greatest of $100 and 3571(b)(6)'s $5,000 (section 3's thirty days make it a Class C misdemeanor under 3559(a)(8)); FALSE takes the $100 that section 3 states. Section 3 makes no reference to 3571 or any other section (searched), so 3571(e)'s condition for keeping a lower fine, "by specific reference, exempts the offense", is not met on the face of section 3, and section 3 (last amended in 1968) predates 3571 (added in 1984) and could not have made one | n/a; 3571(d) (twice the gross gain or loss) and (c) (an organization) are not encoded and would raise the figure further |
| F41 | s 2, years up to 1947 | the earliest and the latest date a star can take effect for a State admitted "during" a year | for 1948 and later, 4 July of that year and of the next; for 1947 and earlier, refuse: a State admitted on or before 30 July 1947 is one of the 48 and gets no star, and the year alone does not say which | give 4 July 1948 for 1947 on the assumption that the State is a new State |

## 7. What the text turns out to say (findings)

7.1. **No year after 1947 alone settles the date a star takes effect.** Every calendar year from 1948 on contains 1 January (whose next 4 July is that year's) and 31 December (whose next 4 July is the next year's), on either reading of F1, so "admitted during 2027" gives two possible dates, 4 July 2027 and 4 July 2028; the year function refuses, and a range settles it only if it lies on one side of 4 July.
For 1947 and earlier the year function refuses for a different reason: a State admitted on or before 30 July 1947 is among the 48 of section 1 and gets no star (F2, F41), so the year does not even say whether there is a date.
The brief asks for a function that "answers when the year alone settles the date"; no year does, and the function that exists answers only where a range does.

7.2. **The heading of section 3 says "mutilation of flag", and no word of the text is of that kind.** A search of line 26 for `mutilat`, `burn`, `destroy`, `deface`, `cut`, `tear`, `trample` and `desecrat` finds none.
The acts the text lists are placing matter on a flag, exposing a flag that bears matter, and making or dealing in merchandise that bears a picture of one; the nearest to mutilation is placing a word, mark or design upon a flag.
The brief's phrase "advertising on or mutilating the flag" is therefore taken from the heading, not the text.

7.3. **The brief's fourth proof obligation is proved or refuted according to one reading, which is now an input (F39).**
Section 110(b) makes a tax "levied on, with respect to, or measured by, sales, receipts from sales, purchases, storage, or use" a sales or use tax.
Section 107(a)'s second limb excludes "any tax with respect to sale, purchase, storage, or use of tangible personal property sold by the United States ... to any authorized purchaser", with no "receipts from sales" in its list.
Whether a tax on receipts from a sale is a tax "with respect to" the sale is a question about the words "with respect to" that the text does not answer, so it is the input `a tax on receipts from sales counts as a tax with respect to the sale`, and the obligation was proved under each value.
Under TRUE, "sections 105 to 107 never authorize a sales or use tax on a sale by the United States to an authorized purchaser" is **proved** (the brief expected it proved).
Under FALSE (the section's own list), it is **refuted**, at this witness: property sold by the United States at a commissary under the Secretary's regulations, a tax levied with respect to receipts from sales only (no sale, purchase, storage or use), a State with jurisdiction, a Federal area within it, after 1940, and **nobody taxed**: no field of `Who is taxed` is true, so the first limb ("any tax on or from the United States or any instrumentality") does not apply either.
That witness is a tax on the receipts of a sale by the United States that falls on no one the section names; the encoding takes who is taxed and who sold as separate facts, and the text does not tie them.
Where the tax is, besides, one on or with respect to the sale, purchase, storage or use, the obligation is proved under either value.
I first reported the refutation as a gap in the statute, and that was too strong: it is a gap in the list under one reading of "with respect to".
It is a question for a lawyer whether the list was meant to be closed.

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
18 U.S.C. 3571(b) (text in the Title 18 deposit, `usc18.txt`, which is at release point Public Law 119-121, where Title 4 is at 119-142) lets an individual who has been found guilty of an offense be fined "not more than the greatest of" the amount the offence's own law specifies and several others, among them "(6) for a Class B or C misdemeanor that does not result in death, not more than $5,000":

> Except as provided in subsection (e) of this section, an individual who has been found guilty of an offense may be fined not more than the greatest of— (`usc18.txt` line 14949)
> (1) the amount specified in the law setting forth the offense; (`usc18.txt` line 14950)
> (6) for a Class B or C misdemeanor that does not result in death, not more than $5,000; or (`usc18.txt` line 14955)

3571(e) keeps a lower fine in the offence's own law only in one case:

> If a law setting forth an offense specifies no fine or a fine that is lower than the fine otherwise applicable under this section and such law, by specific reference, exempts the offense from the applicability of the fine otherwise applicable under this section, the defendant may not be fined more than the amount specified in the law setting forth the offense. (`usc18.txt` line 14969)

Section 3's text has no reference to any section, title or Code, and no "exempt", "notwithstanding" or "specific" (line 26 was searched for each; its only mention of a fine is "$100"), so on the face of section 3 that condition is not met.
Section 3's last amendment is 1968 and 3571 was added in 1984, so section 3 could not have referred to it; whether 3571(e) then leaves a pre-1984 fine in place, or 3571(b) replaces it, is a question of law, and the encoding does not answer it.
18 U.S.C. 3559(a)(8) classes an offense not otherwise graded by letter "if the maximum term of imprisonment authorized is ... (8) thirty days or less but more than five days, as a Class C misdemeanor", and section 3's thirty days fit.
The input `18 U.S.C. 3571 sets the maximum fine for a misdemeanor under section 3` takes the fine from 3571(b): TRUE gives $5,000, FALSE keeps section 3's $100, and the two exported punishment questions take it.
Not encoded, and each could raise the figure: 3571(d) (a fine of "twice the gross gain or twice the gross loss" where the person gained or another lost money), 3571(c) (an organization: $10,000 for a Class B or C misdemeanor), and every class of misdemeanor but the one section 3 falls in.
The lead's relay of a web-fetch report gave the same 3571(b)(6) figure, the (e) condition and the 3559(a)(8) class; I checked all three against the deposit rather than the report, and the deposit adds the "greatest of" wording and (d).

7.8. **Source quirks, quoted as data.** The heading of section 107 carries a footnote ("Probably should be 'purchasers'") and the heading of section 104 another ("Probably should be followed by a semicolon"); section 114 has no subsections (c) and (d); section 121 has no subsection (b).
The bundle's text keeps them as the OLRC prints them.

7.9. **The source credit of section 1 shows no amendment after 1947.** Section 1 still fixes "forty-eight stars", and the text has no list of States and no rule that makes the stars fifty today beyond section 2's one-star-per-admission and the Executive Order that section 5 cites.
A reader who asks "how many stars does the flag have today" must supply the admission dates after 30 July 1947 as inputs; the encoding does not know them, and I did not write them in from memory.

7.10. **`BUT WITH` is not read by `main` 109 or `main` 116.** `` `x` MEANS `y` BUT WITH f IS TRUE `` stops with `unexpected WITH` at the `WITH`, on both (probe run 2026-12-17).
`dialects.md` does not list it.
The tests build every record in full for that reason.

## 8. What the checks print

**`check.sh` with the newest cached `main` build (build 116), verbatim:**

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.116 (main, e6f53e1, 2026-12-14)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
t4-federal-areas.l4                            0         0       0        0         0 |      0         0       0        0  same
t4-flag-in-dc.l4                               0         0       0        0         0 |      0         0       0        0  same
t4-flag-stars.l4                               0         0       0        0         0 |      0         0       0        0  same
t4-mobile-sourcing.l4                          0         0       0        0         0 |      0         0       0        0  same
t4-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
t4-retirement-income.l4                        0         0       0        0         0 |      0         0       0        0  same
tests-federal-areas.l4                         0       183       0        0         0 |      0       183       0        0  same
tests-flag-in-dc.l4                            0       165       0        0         0 |      0       165       0        0  same
tests-flag-stars.l4                            0        78       0        0         0 |      0        78       0        0  same
tests-mobile-sourcing.l4                       0       174       0        0         0 |      0       174       0        0  same
tests-retirement-income.l4                     0       134       0        0         0 |      0       134       0        0  same
TOTAL (11 modules)                             0       734       0        0           |      0       734       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.7.116 (main, e6f53e1, 2026-12-14), clean=true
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
tests-federal-areas.l4                         0       183       0        0         0 |      0       183       0        0  same
tests-flag-in-dc.l4                            0       165       0        0         0 |      0       165       0        0  same
tests-flag-stars.l4                            0        78       0        0         0 |      0        78       0        0  same
tests-mobile-sourcing.l4                       0       174       0        0         0 |      0       174       0        0  same
tests-retirement-income.l4                     0       134       0        0         0 |      0       134       0        0  same
TOTAL (11 modules)                             0       734       0        0           |      0       734       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.6.109 (main, 4c887e0, 2026-11-04), clean=true
```

Every module reads the same on both `main` builds.
Neither run can see a different `#TRACE` outcome, and this encoding has no regulative rule and no `#TRACE`, so there is nothing for the check to miss on that count.
The `checked_with` list in `encoding.json` has the rows `check.sh` wrote: one for `unstable-20261216-c9fac6b`, role `writer`, and one for each `main` build, role `main-check`.

**`srcrefs.py check --refs` and `--strict`**, over the six modules and the five test files:

```
$ python3 -I srcrefs.py check --refs usc04.txt <the six modules and five test files>
srcrefs check: 111 src: lines, 70 runs, 99 locators, 0 problems
exit status 0
$ python3 -I srcrefs.py check --strict usc04.txt <the six modules and five test files>
srcrefs check: 111 src: lines, 70 runs, 99 locators, 0 problems
exit status 0
```

**`proofs/prove.sh`** (`unstable-20261216-c9fac6b`, z3 4.16.0), verbatim except that each long line is cut at 250 characters:

```
l4: unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16)
solver: Z3 version 4.16.0 - 64 bit
l4 prove: t4-proofs.l4
  unknown  t4-proofs.l4:23:1-276  #ASSERT (`a date of admission` GREATER THAN `the date sections 1 and 2 were enacted`) IMPLIES ((`the date the star for a State admitted on this date takes effect` OF `a date of admission`, `the admission day itself c
      out of fragment: DATE
  unknown  t4-proofs.l4:24:1-289  #ASSERT (`a date of admission` GREATER THAN `the date sections 1 and 2 were enacted`) IMPLIES ((`the date the star for a State admitted on this date takes effect` OF `a date of admission`, `the admission day itself c
      out of fragment: DATE
  unknown  t4-proofs.l4:30:1-237  #ASSERT (`the date the safe harbor terminates when both limbs have occurred` OF `the date the code was approved`, `the date the database was provided`) AT LEAST (`the date 18 months after the code was approved` OF `t
      out of fragment: DATE
  unknown  t4-proofs.l4:31:1-244  #ASSERT (`the date the safe harbor terminates when both limbs have occurred` OF `the date the code was approved`, `the date the database was provided`) AT LEAST (`the date 6 months after the database was provided` OF
      out of fragment: DATE
  proved   t4-proofs.l4:41:1-227  #ASSERT (taxing's `a resident of the taxing State, as determined under its laws`) IMPLIES (NOT (`section 114(a) forbids the State to impose its income tax on this retirement income` OF taxing, tax, source, recipient,
  proved   t4-proofs.l4:42:1-230  #ASSERT (taxing's `a domiciliary of the taxing State, as determined under its laws`) IMPLIES (NOT (`section 114(a) forbids the State to impose its income tax on this retirement income` OF taxing, tax, source, recipie
  proved   t4-proofs.l4:77:1-284  #ASSERT (broad AND (`a sales or use tax on a sale by the United States to an authorized purchaser` OF sale4, tax4)) IMPLIES (NOT (`section 105 gives the State the power to levy this sales or use tax in the Federal ar
  refuted  t4-proofs.l4:80:1-290  #ASSERT ((NOT broad) AND (`a sales or use tax on a sale by the United States to an authorized purchaser` OF sale4, tax4)) IMPLIES (NOT (`section 105 gives the State the power to levy this sales or use tax in the Fede
      counterexample: broad = FALSE, sale4 = `Sale of property by the United States or an instrumentality` OF TRUE, FALSE, TRUE, TRUE, FALSE, FALSE, TRUE, TRUE, tax4 = `Tax described in its own words` OF FALSE, TRUE, FALSE, FALSE, TRUE, FALSE, FALSE,
      the evaluator agrees: the assertion is FALSE there
  proved   t4-proofs.l4:83:1-269  #ASSERT (`the same, and the tax is on one of the four things section 107(a) lists` OF sale4, tax4) IMPLIES (NOT (`section 105 gives the State the power to levy this sales or use tax in the Federal area` OF body, tax4
coverage: 9 #ASSERT: 0 decided by evaluation, not re-proved; 9 obligations: 4 proved, 1 refuted, 4 unknown
not attempted: well-definedness obligations that no #ASSERT asks for; #ASSERTs in imported files; imported rules followed without the safety check, which reads only this file (`the recipient is a retired partner`, `the tax is an income tax`, `the pay
solver: Z3 version 4.16.0 - 64 bit
l4 prove exit status: 2 (0 all proved; 1 did not check or no solver; 2 a refutation; 3 an unknown; 4 an encoding defect)
```

What each verdict says:

| obligation | verdict | what it means |
| --- | --- | --- |
| 1. s 2: the effective date is never before the admission and at most one year after it | `unknown (out of fragment: DATE)`, both halves | `l4 prove` does not handle dates; recorded as the binary gives it, and not rewritten as a number |
| 2. s 120(b): the termination date is never earlier than either date it is the later of | `unknown (out of fragment: DATE)`, both halves | the same |
| 3. s 114: for a resident or a domiciliary of the State, s 114(a) never forbids its tax | `proved`, both halves, with 35 and 29 sample points on which the premise held | expected: proved; the premise is a field of the taxpayer's record and the claim holds over every income, tax, source, recipient, series and payment |
| 4a. ss 105-107: no sales or use tax on a sale by the United States to an authorized purchaser is authorized, with F39 TRUE (a tax on receipts from sales counts as "with respect to the sale") | `proved` | the brief expected `proved`; finding 7.3 |
| 4a. the same, with F39 FALSE (the section's own list) | `refuted` | the witness is in finding 7.3: a tax on receipts from sales only, with nobody taxed |
| 4b. the same, where the tax is on or with respect to the sale, purchase, storage or use | `proved`, under either value of F39 | non-vacuous: z3 found an input that meets the premises and the evaluator agreed there |

Exit status 2 (a refutation) hides the `unknown`s in the status alone; the verdict lines are the record.
The two date obligations will need a version of `l4 prove` that reads dates; until then the same properties are tested, not proved, in `tests-flag-stars.l4` (the effective date on both sides of 4 July and at the year's ends) and `tests-mobile-sourcing.l4` (the termination date in every order of the two dates).

## 9. Defaults of the guide departed from

- **`REFUSE`, `#ASSERT REFUSED`, `BECAUSE`** (guide, section 5, which says to avoid them for the stable binary): used, because the brief's target is `main` build 109 or later, which reads them, and the brief asks for refusals.
- **Dates**: `DATE_FROM_DMY`, not `Date day month year` (guide section 5), because the brief says so (`YMD` and `Date` cannot be reasoned about by `l4 prove`).
- **A seat layer as a separate module of plain inputs**: not done; see section 1. The questions take records.
- **`NOT`**: every `NOT` is bracketed.
- **Each `#ASSERT` on one line**: yes, except that `#ASSERT REFUSED ... BECAUSE` puts the message on the next line, which the language allows. The proofs file puts each premise in a helper rule so that each directive is one line.
- **`@export` and `@desc`**: on every exported question and on every input of an exported question.

## 10. Open questions for a domain expert

1. Section 2: should a State admitted on 4 July get its star that day? (F1)
2. Section 3: do the qualifiers of the definition reach an actual flag; must the colors, the stars and the stripes all be shown; and does 18 U.S.C. 3571(b) replace the $100, given that section 3 makes no reference to it and predates it? (F5, F6, F42, 7.7)
3. Section 107(a): is a tax on receipts from a sale a tax "with respect to" the sale, so that the omission of "receipts from sales" from its list changes nothing? (F39, 7.3)
4. Section 114: is a political subdivision tested for residence against itself or against its State (F22), and what does "not less frequently than annually" ask (F24)?
5. Section 120: does the harbor still apply on the termination date (F31), and what does "the later of" mean when a limb never happens (F32)?
6. Do the five questions, with their `@desc`s, read as a person would ask them? The inputs are records, not plain facts.

## 11. Copied modules

None. No module was copied from another encoding.
`t4-retirement-income.l4` imports `t4-federal-areas.l4`, which is in this folder and was written for this row.

## 12. What would need doing before this is worth relying on

- A lawyer reads each module section by section against the statute (the brief's step 11, "HG1") and rules on the forks of section 6.
- An independent test pass: a fresh session given the brief and the source decides the answers first, then writes `tests-independent.l4`. It was not run here.
- Whether 18 U.S.C. 3571 reaches section 3 (F42, 7.7) is settled by a lawyer, who also reads 3571(c) and (d), which are not encoded. *Spence v. Washington*, 418 U.S. 405 (1974) (per curiam) is cited as the brief gives it (the brief's author checked it against govinfo's U.S. Reports listing on 2026-12-17; I did not check it again).
*Texas v. Johnson*, 491 U.S. 397 (1989): a web search I ran on 2026-12-17 returned the page addresses `/491/397` at Cornell LII and Justia and a summary (decided 1989, 5-4, Brennan writing, the burning of a flag in political protest held to be protected expression); a web-fetch report of the Cornell page, relayed to me by the lead, gives the decision date as 21 June 1989 and "We hold that it is not" as the answer to whether a conviction under Tex. Penal Code 42.09(a)(3) is consistent with the First Amendment.
I did not read that report or the opinion myself.
The encoding names both cases and applies neither.
- Executive Order 10834, section 5's incorporation, is read.
- The Internal Revenue Code, ERISA and 26 U.S.C. 3797 findings (every "described in" input) are made by someone who has the sections.
