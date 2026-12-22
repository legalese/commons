# PLAN-P10.md -- P10 of Regulation (EU) 2016/679 (GDPR): Articles 92 to 98

Written by P10 (Sonnet 5.5) for the parts that follow and for the lead's merge.
Status of this file: every statement below was checked against the files in this folder, first on 2026-11-26 and again on 2026-12-22 in fix round 2, when the builds, the counts and the traces were measured afresh (the check is `check.sh` on three builds, whose output is in `notes/P10-NOTES.md`, "What check.sh prints"), except the lines marked "not checked".
Later parts read this file and do NOT read P10's code.
Target compiler: `main`; leave `JL4_LIBRARY_PATH` unset.
Measured on 2026-12-22: main `1.7.119 (main, 48f25ea, 2026-12-20)`, an unstable build and the merged build (an unmerged build of the next unstable): the module counts are equal on the three (`notes/P10-NOTES.md`, "Target and binary").
The first round (2026-11-26) used main `1.6.112 (main, e4f4bf3, 2026-11-18)` only.
The text is the Publications Office consolidated version of 4.5.2016 (a documentation tool with no legal effect; the Official Journal text is authentic).
No recital was read or encoded.

## 1 What P10 wrote, and who may edit it

P10 encodes Articles 92 to 98: lines 1040-1075 of `eu-gdpr-2016-679-consolidated-20160504.txt` (the Chapter X heading at lines 1038-1039 is recorded as a heading of its chapter).
Articles 92 and 93 are `inert (2)` machinery (delegated acts, committee procedure): they have no module.
Articles 94 to 98 are encoded, one module each.

| file | what it is | who may edit |
| --- | --- | --- |
| `P10-art-94.l4`, `P10-tests-art-94.l4` | Art 94(1) the repeal of Directive 95/46/EC as a date; Art 94(2) what a reference to the Directive or to its Working Party is construed as | P10 only |
| `P10-art-95.l4`, `P10-tests-art-95.l4` | Art 95: no additional obligation where Directive 2002/58/EC has specific obligations with the same objective | P10 only |
| `P10-art-96.l4`, `P10-tests-art-96.l4` | Art 96: international agreements concluded by Member States before 24 May 2016 remain in force | P10 only |
| `P10-art-97.l4`, `P10-tests-art-97.l4` | Art 97: the Commission's reports (due dates, in time, made public), the matters examined, the permission to request information, the sources taken into account, the proposals "if necessary"; six regulative rules | P10 only |
| `P10-art-98.l4`, `P10-tests-art-98.l4` | Art 98: the Commission's proposals to amend other Union acts "if appropriate", and what they shall in particular concern; one regulative rule | P10 only |
| `P10-seat-controller.l4`, `P10-cases-seat-controller.l4` | the controller's seat (4 questions) and its cases | P10 only |
| `P10-seat-subject.l4`, `P10-cases-seat-subject.l4` | the data subject's seat (10 questions) and its cases | P10 only |
| `P10-cases-mirror.l4` | the same facts put to both seats (the four relations both seats are asked) | P10 only |
| `tests-independent-p10.l4` | NOT written by P10: an independent author's tests of Articles 92 to 98, written from the text before the deposit was opened (87 `#ASSERT` and 21 `#TRACE`, all 87 satisfied on main 1.7.119, an unstable build and the merged build, 2026-12-22; `check.sh` counts them and has no `expected_failed` entry for the file because none fails); see `notes/P10-NOTES.md`, "Independent test pass" | its author; P10 edited it only in fix round 2 (2026-12-22): four renamed calls and three header comment lines, no assertion, input or expected value moved |
| `PLAN-P10.md`, `notes/P10-NOTES.md`, `notes/P10-PROGRESS.md`, `notes/trace-view.py`, `notes/check-kinds.py` | records and two read-only tools (the first prints the result of every `#TRACE` beside its `-- expected:` comment; the second checks that every quotation in a FALSE-kind or NOTHING-kind comment is a verbatim slice of the consolidated text) | P10 only |

How to take a name from P10: P10's layer-1 modules are NOT importable by another part (parts live in separate sandboxes); take the answer as an INPUT fact named for the answering provision, with the type shown in section 3.
P10 imports only the keel: `prelude`, `daydate`, `gdpr-core` (for `Duty outcome` and `Kind of person or body`).
`gdpr-core-2`, `gdpr-definitions` and `gdpr-definitions-2` are not imported by any P10 module.
The merged folder was probed by importing every P10 layer-1 and seat module together with the four keel modules and calling one function of each of three groups: 6 assertions satisfied, no "multiple definitions" error (probe not kept).

## 2 Naming rule (PLAN-P1.md section 2, followed unchanged)

- Every top-level name P10 defines begins with the label of the provision it implements (`Art 94(1) ...`, `Art 97(2)(a) ...`), types and constructors included.
- The seat names of P10 are the questions themselves: `Under Article N, as a controller, ...` and `Under Article N, as a data subject, ...`; P10's seat modules define no helper and no helper type, so no `P10 controller ...` or `P10 subject ...` name exists.
- The test modules define three short names for the tests only (`Art 97(2)(a) in the tests: point (a)`, `Art 97(2)(b) in the tests: point (b)`, `Art 97(2) in the tests: some other matter`); no module imports them.
- Module names begin `P10-`.

## 3 The layer-1 modules of P10 (read these names; do not import them)

Result `MAYBE BOOLEAN` unless the last column says otherwise.
Names are exact (listed from the code by a script on the day of writing).

| module | function | inputs (name and type) | result |
| --- | --- | --- | --- |
| `P10-art-94.l4` | `Art 94(1) Directive 95/46/EC is repealed on the date` | `the date for which it is asked whether Directive 95/46/EC is repealed` (DATE) | MAYBE BOOLEAN: JUST FALSE before 25 May 2018, JUST TRUE from it |
| `P10-art-94.l4` | `Art 94(2) what a reference is construed as` | `what the reference is to` (`Art 94(2) what a reference is to`: a reference to Directive 95/46/EC, to the Working Party of Article 29, or to something else) | MAYBE `Art 94(2) construction of a reference` (this Regulation, or the European Data Protection Board; NOTHING for something else) |
| `P10-art-95.l4` | `Art 95 this Regulation imposes an additional obligation on the person in relation to the matter` | `the kind of the person or body` (`Kind of person or body`); `the processing is in connection with the provision of publicly available electronic communications services in public communication networks in the Union` (BOOLEAN); `the person is subject to specific obligations in relation to the matter that are set out in Directive 2002/58/EC` (BOOLEAN); `the specific obligations have the same objective as the obligation that this Regulation would impose` (BOOLEAN) | MAYBE BOOLEAN: JUST FALSE ("shall not impose") when all four hold, else NOTHING; never JUST TRUE |
| `P10-art-96.l4` | `Art 96 the international agreement remains in force under this Article` | `the agreement is an international agreement involving the transfer of personal data to third countries or international organisations` (BOOLEAN); `the agreement was concluded by one or more Member States` (BOOLEAN); `the date on which the agreement was concluded` (DATE); `the agreement complies with Union law as applicable prior to 24 May 2016` (BOOLEAN); `the agreement has been amended` (BOOLEAN); `the agreement has been replaced` (BOOLEAN); `the agreement has been revoked` (BOOLEAN) | MAYBE BOOLEAN: JUST TRUE inside the saving, JUST FALSE once amended, replaced or revoked, NOTHING outside the saving |
| `P10-art-97.l4` | `Art 97(1) the date by which the report of the given number is due` | `the number of the report` (NUMBER; the first report is 1) | MAYBE DATE (25 May 2020, 2024, 2028, ...; NOTHING for a number below 1 or a fraction) |
| `P10-art-97.l4` | `Art 97(1) the number of reports whose due date is on or before the date` | `the date up to which the due reports are counted` (DATE) | NUMBER |
| `P10-art-97.l4` | `Art 97(1) the Commission submitted the report by the date on which it is due` | `the number of the report` (NUMBER); `the date on which the Commission submitted the report` (DATE) | MAYBE BOOLEAN |
| `P10-art-97.l4` | `Art 97(1) the report is made public` | `the report has been submitted to the European Parliament and to the Council` (BOOLEAN); `the report has been made public` (BOOLEAN) | MAYBE BOOLEAN: JUST TRUE whenever the report is public (whether or not it is also stated to be submitted); JUST FALSE for a submitted report that is not public (F97-8); NOTHING for a report neither submitted nor public |
| `P10-art-97.l4` | `Art 97(2) the matter is one that the Commission shall examine in the evaluations and reviews` | `the matter of the evaluations and reviews` (`Art 97(2) matter`) | MAYBE BOOLEAN |
| `P10-art-97.l4` | `Art 97(2) the Commission examines the application and functioning of Chapter V and of Chapter VII` | `the Commission is carrying out the evaluations and reviews referred to in paragraph 1` (BOOLEAN); `the matters the Commission examined` (LIST OF `Art 97(2) matter`) | MAYBE `Duty outcome` |
| `P10-art-97.l4` | `Art 97(3) the Commission may request information from the body` | `the request is for the purpose of paragraph 1` (BOOLEAN); `the body asked` (`Art 97(3) body asked`) | MAYBE BOOLEAN |
| `P10-art-97.l4` | `Art 97(4) the Commission takes into account the positions and findings of the European Parliament, of the Council, and of other relevant bodies or sources` | `the Commission is carrying out the evaluations and reviews referred to in paragraphs 1 and 2` (BOOLEAN); `the sources whose positions and findings the Commission took into account` (LIST OF `Art 97(4) source of positions and findings`) | MAYBE `Duty outcome` |
| `P10-art-97.l4` | `Art 97(5) the Commission submits appropriate proposals to amend this Regulation` | `it is necessary to amend this Regulation` (BOOLEAN); `the Commission has submitted appropriate proposals to amend this Regulation` (BOOLEAN); `the proposals take into account developments in information technology and the state of progress in the information society` (BOOLEAN; READ: the matters named after "in particular" are required elements of the duty, F97-10) | MAYBE `Duty outcome`: `the duty does not arise` if not necessary; `the duty arises and is met` only if proposals were submitted AND they take the named developments into account; otherwise `the duty arises and is not met` |
| `P10-art-98.l4` | `Art 98 the Commission submits legislative proposals to amend other Union legal acts on the protection of personal data` | `it is appropriate to submit legislative proposals with a view to amending other Union legal acts on the protection of personal data` (BOOLEAN); `the Commission has submitted legislative proposals with a view to amending other Union legal acts on the protection of personal data` (BOOLEAN) | MAYBE `Duty outcome` |
| `P10-art-98.l4` | `Art 98 the matter is one that the proposals shall in particular concern` | `the matter of the proposals` (`Art 98 matter`) | MAYBE BOOLEAN |

Helpers in `P10-art-97.l4` that a caller does not need: the four constants of Art 97(1) (year 2020, four years, day 25, month 5), `Art 97(1) the date on which the report falls due that many steps after the first` (DATE), `Art 97(1) the number of days from the day the clock reads 0 to the date by which the report is due` (MAYBE NUMBER, which the regulative rule reads for its `WITHIN`).

Regulative rules (result `DEONTIC` of the party and action types of the module, one constructor of party each: `Art 97 the Commission`, `Art 98 the Commission`):

| function | gate input | what it says | breach path |
| --- | --- | --- | --- |
| `Art 97(1) the Commission must submit the report that is due` | `the number of the report` (NUMBER), `the date on which the clock reads 0` (DATE) | `MUST` submit WITHIN the days from the day the clock reads 0 to the due date; the `LEST` is `BREACH BY Art 97 the Commission` | yes: submit after the due date, or wait past it |
| `Art 97(1) the Commission must make the report public` | `the report has been submitted to the European Parliament and to the Council` | `MUST`, no time limit; the party is an INFERENCE (fork F97-9: the sentence "The reports shall be made public" is a passive and names no party) | none (no deadline, no consequence stated) |
| `Art 97(2) the Commission must examine the application and functioning of Chapter V and of Chapter VII` | `the Commission is carrying out the evaluations and reviews referred to in paragraph 1` | two `MUST`s joined by `RAND` | none |
| `Art 97(3) the Commission may request information from Member States and supervisory authorities` | `the request is for the purpose of paragraph 1` | `MAY` | none (a permission) |
| `Art 97(4) the Commission must take into account the positions and findings of the European Parliament, of the Council, and of other relevant bodies or sources` | `the Commission is carrying out the evaluations and reviews referred to in paragraphs 1 and 2` | `MUST`, no time limit | none |
| `Art 97(5) the Commission must submit appropriate proposals to amend this Regulation if necessary` | `it is necessary to amend this Regulation` | `MUST`, no time limit | none |
| `Art 98 the Commission must submit legislative proposals to amend other Union legal acts on the protection of personal data if appropriate` | `it is appropriate to submit legislative proposals with a view to amending other Union legal acts on the protection of personal data` | `MUST`, no time limit | none |

Each regulative rule answers `FULFILLED` on a failed gate; its decision function answers `the duty does not arise` (Art 97(5), Art 98) or NOTHING (Art 97(2) and (4), where the gate is a scope limit with no gate word) for the same facts: see `notes/P10-NOTES.md`, "Reading a result".
A regulative rule that still stands cannot be asserted: `#ASSERT <rule> <facts> EQUALS FULFILLED` for a rule with a duty or permission in force gives `assertion could not be evaluated` ("Trying to check equality on types that do not support it"; the error code is `eval/unsupported-equality`), measured on 2026-12-22 on main 1.7.119, an unstable build and the merged build, with a probe that is not deposited. A rule whose gate fails answers `FULFILLED` and can be asserted: P10 asserts each of the 7 failed-gate paths (`#ASSERT <rule> <failed-gate facts> EQUALS FULFILLED`, each satisfied on all three builds). The gates are asserted too, and every other path of a rule is traced.

## 4 Seams

### 4.1 Seams P10 PROVIDES (the answering side)

I grepped the consolidated text for every citation of Articles 92 to 98 outside this range (method: `grep -n "Article 9N"` for N = 2 to 8, then read each hit's line) and for every mention of "Directive 95/46/EC" and "2002/58/EC" (`grep -n -o` on each phrase; the hits outside lines 1038-1075 are lines 4 and 10 (the title of the Regulation, "and repealing Directive 95/46/EC"), 269, 568, 574 and 589 (two hits), all placed below).
The hits are: Article 92 at lines 158 (Art 12(8)) and 553 (Art 43(8)); Article 93(2) at lines 349, 500, 554, 567, 569, 581, 582, 611, 788, 847, Article 93(3) at line 570, and Article 93 without a paragraph at line 897; Article 98 at line 27 (Art 2(3), K2's).
No other provision cites Article 94, 95, 96 or 97.

| answering provision | what P10 gives | how a later part uses it | asker |
| --- | --- | --- | --- |
| Art 98, for K2's Art 2(3) second sentence | NOTHING: no P10 function computes `the act has been adapted to the principles and rules of this Regulation in accordance with Article 98` | K2 keeps its plain BOOLEAN (PLAN-K2.md section 5.2). Article 98 tells the Commission to propose, and says nothing of when an act "has been adapted": a caller must never derive that BOOLEAN from `Art 98 the Commission submits ...` answering `the duty arises and is met` | K2 (`Art 2(3) the Union legal act applicable to such processing is adapted ...`), checked in PLAN-K2.md |
| Art 92, for Art 12(8) (P2) and Art 43(8) (P4) | none: Art 92 is `inert (2)` | PLAN-P2.md section 4.2 already says "none" for Art 12(8); Art 43(8) is not checked (P4's range, not read) | P2, P4 |
| Art 93(2), (3), for the implementing acts at the lines above (P3, P4, P5, P7, P8) | none: Art 93 is `inert (2)` | a part that meets "in accordance with the examination procedure referred to in Article 93(2)" records it as machinery and may cite Article 93 in a comment | lines 349 (P3), 500 and 554 (P4), 567, 569, 570, 581, 582, 611 (P5), 788, 847 (P7), 897 (P8): part by the line ranges of `inputs/PARTS.md`; each line read only as a grep hit, not checked in the asking provision |
| Art 94, 95, 96, 97 | the functions of section 3 | no other provision cites them; a part that wants one takes the function's answer as a plain input named as in section 3 | none found |
| Art 95, for Art 21(5) (P2, line 269: "In the context of the use of information society services, and notwithstanding Directive 2002/58/EC, the data subject may exercise his or her right to object by automated means using technical specifications") | none: P10 gives nothing to Art 21(5) | P2 takes Art 21(5) as it states it. TRAP: Art 95's `JUST FALSE` ("no additional obligation") must NOT be read as displacing or qualifying Art 21(5): Art 95 limits what this Regulation imposes on persons under specific obligations of Directive 2002/58/EC with the same objective, and says nothing of a right of the data subject; and `JUST FALSE` there is "no additional obligation", not "no obligation" (fork F95-2) | P2 (not checked in its range; read as a grep hit) |
| Art 94(1), 94(2), for the title and preamble of the Regulation (lines 4 and 10: "and repealing Directive 95/46/EC") | none: they are the title, not a rule | none | none |
| Art 97(2)(a), for Art 45(4) (P5, line 568: the Commission monitors "decisions adopted pursuant to paragraph 3 of this Article and decisions adopted on the basis of Article 25(6) of Directive 95/46/EC") | none: P10 gives nothing to Art 45(4); Art 97(2)(a) names the same decisions as a matter of the review and reads none of them | P5 takes Art 45(4) as it states it | P5 (not checked in its range; read as a grep hit) |

Two provisions of Chapter V are the same kind of saving as Article 96, and they are NOT answered by it: lines 574 (Art 45(9): decisions "on the basis of Article 25(6) of Directive 95/46/EC shall remain in force until amended, replaced or repealed") and 589 (Art 46(5), two such savings: authorisations on the basis of Article 26(2) and decisions on the basis of Article 26(4) of Directive 95/46/EC).
Each is a saving of its own, in P5's range, and cites no Article of P10; P5 encodes it as the text states it (not checked there; read as a grep hit only).

### 4.2 Seams P10 TAKES (the asking side; each is a plain input)

| asking provision of P10 | answering provision | input (name, type) |
| --- | --- | --- |
| Art 95 | Directive 2002/58/EC (not among the sources) | `the person is subject to specific obligations in relation to the matter that are set out in Directive 2002/58/EC` BOOLEAN; `the specific obligations have the same objective as the obligation that this Regulation would impose` BOOLEAN |
| Art 95 | "natural or legal persons" | `the kind of the person or body` (`Kind of person or body`, gdpr-core): a public authority stated only as a public authority is NOT a legal person here (fork F95-1) |
| Art 95 | "publicly available electronic communications services in public communication networks" (no definition among the sources) | `the processing is in connection with the provision of publicly available electronic communications services in public communication networks in the Union` BOOLEAN |
| Art 96 | the agreement itself, and "Union law as applicable prior to that date" (not among the sources) | the seven inputs of section 3 |
| Art 97(2)(a) | Chapter V (P5), decisions under Article 45(3) (P5) and Article 25(6) of Directive 95/46/EC (not among the sources) | none: they are named in the constructor of the matter, not read as inputs |
| Art 97(2)(b) | Chapter VII (P7) | none: named in the constructor, not read |
| Art 97(3) | "Member States and supervisory authorities" | the choice `the body asked` (`Art 97(3) body asked`), not a call of K2's `Art 4(21) the body is a supervisory authority` (a role fact, not a call: PLAN-P1 and LESSONS-P2 item 2; a call would add four inputs to a question that no seat asks) |
| Art 97(1), (2), (4), (5), Art 98 | what the Commission has done, whether it is "necessary" or "appropriate" | plain BOOLEANs, DATEs and LISTs named in section 3 (the judgments "necessary" and "appropriate" are left to the Commission and asked as inputs) |

Not taken from any part: P10 calls no function of P1, K2 or P2, and imports none of their modules except the nouns of `gdpr-core`.

## 5 Traps (loud means the binary or the gate stops with an error; silent means the answer is wrong or surprising and nothing is reported)

- **Silent (measured on 2026-12-22 on main 1.7.119, an unstable build and the merged build).** A `WITHIN` that is negative (the clock starts after the due date) is accepted, and the first event of the trace is then late: `BREACH`.
  `Art 97(1) the Commission must submit the report that is due` with a start date after the due date breaches on any act at time 0.
  The unstable and merged builds give the same outcome and add a note to the printed result (`AT 0 Notes: An obligation, MUST ...`); main adds nothing.
- **Silent (measured, same three builds).** An unused `MAY` with no `WITHIN` never lapses: a `#TRACE` with `(WAITUNTIL 1000)` prints the open permission, not `FULFILLED`.
  My first expectation for the Art 97(3) trace said `FULFILLED` and was wrong; the comment was corrected, not the code (NOTES, Findings).
- **Silent (printing).** A trace with no event prints the rule with its `WITHIN` expression unevaluated (`WITHIN days`, or `(Day OF due) MINUS (Day OF ...)`); a trace that has run some days prints the days left (`WITHIN 0` after `WAITUNTIL 24`).
- **Silent.** `#TRACE` results are not counted by `check.sh`: P10's test files have 32 traces (and the independent file 21 more, read by the lead), all read with `notes/trace-view.py` against their `-- expected:` comments, on main 1.7.119 (the same outcome on the unstable and merged builds, whose printed text differs: `AT <day>` after a breach, brackets round `LEST`, `RAND` for `AND`, and on the merged build a `NOTE: the clock stands at <day>`).
- **Silent.** `Art 95 this Regulation imposes an additional obligation ...` answers `JUST FALSE` for "no additional obligation", which is the Article's flat negative and NOT a statement that the person has no obligation under this Regulation (fork F95-2); it never answers `JUST TRUE`; and it answers `NOTHING` for a public authority stated only as such (fork F95-1).
- **Silent.** `Art 97(1) the report is made public` answers `JUST FALSE` for a submitted report that is not yet public although the text states no time for publication (fork F97-8).
- **Silent.** `Art 97(1) the report is made public` answers `JUST TRUE` for a public report even when the caller also states that it was not submitted (the text's yes is met when the report is public); `NOTHING` only when the report is neither submitted nor public.
- **Silent.** The party of `Art 97(1) the Commission must make the report public` is an inference (fork F97-9, assumed, not ruled): the sentence "The reports shall be made public" is a passive and names no party; the seat question therefore names none ("has the report been made public").
- **Silent.** `Art 97(5) ...` answers `the duty arises and is not met` for proposals that are submitted but do not take into account the developments the text names after "in particular" (fork F97-10: the matters named after "in particular" are required elements and the list stays open, at Art 97(2), Art 97(5) and Art 98 second sentence).
- **Silent.** Art 95's `JUST FALSE` ("no additional obligation") does not displace or qualify P2's Art 21(5) ("notwithstanding Directive 2002/58/EC", line 269); see section 4.1 and fork F95-2.
- **Silent, environment.** `l4 run` printed `Warning | [Import Resolution] Multiple differing copies of module prelude (and daydate)` on all three builds on the machine where this was measured (an older copy of each in the XDG data directory); `check.sh` does not count it.
- **Loud.** The binary rejects an identifier that a seat copies wrongly (`check/unknown-identifier`): I met it once, from a typo in a seat call, and the check showed it.
- Accepted on all three builds and measured on 2026-12-22 (each is used in `P10-art-97.l4`, which has 0 errors on all three): `WITHIN <name>`; `CONSIDER` on a `MAYBE` with `WHEN NOTHING THEN` and `WHEN JUST x THEN`; `LET x MEANS ... IN ...`; `FLOOR n EQUALS n` as a test for a whole number; `Date 25 5 (2020 PLUS (4 TIMES m))`; `Day d1 MINUS Day d2` as a count of days; `(PARTY ... MUST ... HENCE FULFILLED) RAND (PARTY ... MUST ... HENCE FULFILLED)` inside an `IF ... THEN ... ELSE FULFILLED`. `WITHIN (<expression>)` in brackets is not used by any P10 module and was not re-measured on 2026-12-22.

## 6 The seat layer

Seats of P10: a data subject `[subject]` (10 questions) and a controller `[controller]` (4 questions), in the form of PLAN-P1.md section 6.
No seat for the Commission, the Parliament, the Council or any authority; Articles 97 and 98 address only the Commission and are asked from the data subject's seat for what they mean to a person; a controller has no question on them.
Files: `P10-seat-controller.l4` with `P10-cases-seat-controller.l4`; `P10-seat-subject.l4` with `P10-cases-seat-subject.l4`; `P10-cases-mirror.l4`.
A processor, a DPO, a representative and a certification body have no P10 seat and no P10 question.
Article 95 is addressed to "natural or legal persons", not to controllers only, so a processor can rely on it for its own obligations under the Regulation: the layer 1 function of Art 95 answers for any kind of person, but no seat asks it on a processor's behalf (assumed, not ruled; decided by Claude 2026-12-22, pending Meng's review).
The two Article 95 seat questions are asked of ONE MATTER at a time ("... on this matter in relation to this processing"), as the text limits the relief to "matters for which they are subject to specific obligations with the same objective"; the `DECIDE` names are `Under Article 95, as a controller, does this Regulation impose an additional obligation on me in relation to the matter` and `Under Article 95, as a data subject, does this Regulation impose an additional obligation on the body in relation to the matter`.

Inputs that both of P10's seats ask with the same name and type (and that other parts' seats should ask with the same name if they ask the same fact):

| input name | type | provision |
| --- | --- | --- |
| `the date for which it is asked whether Directive 95/46/EC is repealed` | DATE | Art 94(1) |
| `what the reference is to` | choice `Art 94(2) what a reference is to` | Art 94(2) |
| `the kind of the person or body` | choice `Kind of person or body` | Art 95 |
| `the processing is in connection with the provision of publicly available electronic communications services in public communication networks in the Union` and the two facts of Art 95 | BOOLEAN | Art 95 |
| the seven inputs of section 3 for Art 96 (`the date on which the agreement was concluded` DATE, six BOOLEANs) | | Art 96 |

The data subject's seat also asks: `the number of the report` (NUMBER), `the date up to which the due reports are counted` (DATE), `the date on which the Commission submitted the report` (DATE), `the report has been submitted to the European Parliament and to the Council` and `the report has been made public` (BOOLEAN; the question is "has the report been made public", which names no party), `the matter of the evaluations and reviews` (choice `Art 97(2) matter`) and `the matter of the proposals` (choice `Art 98 matter`).
No layer-1 rule that a seat calls takes a `MAYBE` or a `LIST`, so the seats have no helper.
The `@desc` of each input follows PLAN-P1.md section 6 (BOOLEAN, DATE, NUMBER, choice).

## 7 What P10 read, and what it only saw

I read the range (lines 1038-1075), PLAN-P1.md, PLAN-K2.md, PLAN-P2.md in the lines that name Articles 92 to 98 and the seams table, LESSONS-P2.md, NOTES-P1.md (coverage, fork register, jural relations, split sites, "what the stable binary does not accept", "what check.sh prints"), the Guide section 5, HEADINGS.md, PARTS.md, SOURCES.md, the keel's files (`gdpr-core.l4`, `gdpr-definitions.l4` in part), `check.sh` and `srcrefs.py`, and the two skills' references on regulative rules, dialects and builtins.
A printout of lines 1030-1085 also showed me Articles 90 and 91 (lines 1030-1037) and Article 99 with the footnotes (lines 1076-1083); I did not encode or use them (Article 99 is K2's).
I grepped the whole consolidated text for "Article 92" to "Article 98", "Directive 95/46/EC" and "2002/58/EC" and read each hit's line (section 4.1).
I read no recital and no other encoding.
