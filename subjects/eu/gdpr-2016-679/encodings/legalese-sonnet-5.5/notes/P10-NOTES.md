# NOTES -- P10 of Regulation (EU) 2016/679 (GDPR): Articles 92 to 98 (delegated acts, committee procedure, final provisions)

> The helper scripts this part's builder used (generators, quote and trace checkers, a mutation probe) are, with the exceptions named in the next sentence, not shipped in this folder; the modules and tests they wrote are.
> Of the helper scripts this file names, `notes/check-kinds.py`, `notes/trace-view.py` are also in this folder, as the versions shipped with the earlier parts (K2 and P2); they may differ from the copy this part's builder ran, and `notes/check-kinds.py`, where named, reads only the `P2-art-*.l4` modules, so it does not give the numbers quoted here for this part's modules.
> The other scripts it names are not shipped, and the commands below that name a script are a record of how the numbers were obtained, not commands that run here.

Written by P10 (Sonnet 5.5).
Every claim below was checked against the files in this folder: on 2026-11-26, at the end of fix round 1, and again on 2026-12-22 in fix round 2, when the builds, the counts and the traces were measured afresh on three builds.
"Target and binary", "What the stable binary does not accept" and "What check.sh prints" say which command gave each figure; a statement that was not re-measured on 2026-12-22 says so.
The rulings used are the Guide's (section 5, rulings of 2026-11-04, 2026-11-05 and 2026-11-12, the last "not confirmed by the maintainer") and the rule of 2026-10-29 (assumed, not ruled by a lawyer).
Nothing here has been read by a lawyer: the status of the whole encoding is `draft`, not reviewed.
This file is the NOTES form of NOTES-P1.md for P10's range, to be merged into `NOTES.md`.

## What is encoded

**Scope, as provisions.**
Chapter X, Articles 92 to 93 (delegated acts and committee procedure), and Chapter XI, Articles 94 to 98 (repeal of Directive 95/46/EC, relationship with Directive 2002/58/EC, with previously concluded agreements, Commission reports, review of other Union acts).
Lines of `eu-gdpr-2016-679-consolidated-20160504.txt`: 1040-1075 (799 words, as the brief counts them); the Chapter X heading at lines 1038-1039 lies two lines before the range and is recorded because it heads my chapter.
Articles 92 and 93 are `inert (2)` machinery (a regulation-making power and the committee procedure that serves it), as the brief directs; Articles 94 to 98 are encoded.
Nothing else is encoded: Article 99 (lines 1076-1080) is K2's.

**Edition and status of the text.**
The text is the Publications Office consolidated version of 4.5.2016 (CELEX 02016R0679-20160504, "000.002"), which applies the corrigendum of OJ L 127, 23.5.2018, p. 2.
It is a rendering made by a script from XHTML, and it is a documentation tool with no legal effect: the Official Journal text is authentic.
No recital is encoded and none is quoted as an authority; I read no recital and wrote no `-- see recital N` comment.
**The corrigendum.**
None of the fifteen corrections of the corrigendum falls in this range: the corrigendum file has fifteen `for:` blocks, none names Article 92, 93, 94, 95, 96, 97 or 98 (a case-insensitive search of the file for "Article 92" to "Article 98", "Chapter X" and "Chapter XI" finds nothing), and no `▼C1`, `►C1` or `◄` marker lies in lines 1038-1076 of the consolidated text (the markers are at lines 3, 6, 7 and 451 to 886).
The sha256 of the consolidated file and of the corrigendum equals the value in `inputs/SOURCES.md`.
There is no date input except where the text itself names a date: the Regulation applies from 25 May 2018 (Art 99(2), K2's), and the one text in force is the one encoded (assumed, not ruled).

**Target and binary.**
Target `main`.
`JL4_LIBRARY_PATH` is unset in every run.
Fix round 2 measured three builds on 2026-12-22.
Each was run through a guard that stops a run after 15 minutes or 4 GB and lets two runs go at once on the machine, so a run may wait; no run was stopped.
The paths of the binaries are not recorded here.
- **main**: `1.7.119 (main, 48f25ea, 2026-12-20)`, the first line of its `--version`.
- **unstable**: the build that the coordinator named "the unstable prerelease of 2026-12-18".
  Its `--version` prints `dev`, so the date is not confirmed from the binary.
- **merged**: an unmerged build of the next unstable, as the coordinator described it.
  Its `--version` prints `dev`.

The first round (2026-11-26) used main `1.6.112 (main, e4f4bf3, 2026-11-18)` only.
Nothing in this file rests on 1.6.112 except where it says so.
The commands, both from the deposit folder, as `bash ./check.sh` because the file is not executable in this folder: `L4=<unstable> L4_MAIN=<main> L4_MAIN_TIMEOUT=0 bash ./check.sh` (target main: the unstable build against main) and `L4=<merged> L4_TARGET=unstable bash ./check.sh` (the merged build).
Their output is under "What check.sh prints".
`l4 run` printed `Warning | [Import Resolution] Multiple differing copies of module prelude (and daydate)` on all three builds on the machine where this was measured, because an older copy of each is in the XDG data directory (measured on 2026-12-22 in a probe run, below); it is not a diagnostic of any module and `check.sh` does not count it.

**Method.**
Read the plans and the Guide, then wrote one layer-1 module per Article that has an operative rule (94, 95, 96, 97, 98), each with its tests, then the two seats, their cases and the mirror cases, then these notes.
Each rule carries its `@ref` with a source locator and the quoted lines (`srcrefs.py check --refs` and `--strict`: see the numbers below).
Every expected value in a test was written from the text before the run; no assertion was edited to match the code's output (see Findings for the one trace comment that I corrected and why).
The `-- FALSE-kind` and `-- NOTHING-kind` comments quote the text: `notes/check-kinds.py` checked every quoted piece mechanically (31 quoted pieces in FALSE-kind and NOTHING-kind comments, 31 found verbatim, 0 not).
No subagent, advisor or second-opinion tool was used by me; the independent test pass is reported under "Independent test pass" and the review of fix round 1 under Findings.

**Design choices that are mine (assumed, not ruled).**
- Articles 92 and 93 are `inert (2)`, on the brief's word; Art 92(5) would be encodable and is recorded under Open questions.
- Art 94(1) is encoded as a date function and Art 94(2) as a rule of reading (what a reference is construed as): the brief says they "mean something to a controller".
- Art 95 answers `JUST FALSE` (the text's flat negative) inside its limits and `NOTHING` outside; it is named for what it says ("imposes an additional obligation"), so `JUST FALSE` reads "no additional obligation", never "no obligation".
- The Commission is the `PARTY` of the regulative rules of Articles 97 and 98 because the text names it, except in the rule for "The reports shall be made public" (Art 97(1), second sentence), a passive that names no party: there the Commission is an inference, fork F97-9 (assumed, not ruled).
  The party is not a seat.
- Articles 97 and 98 address only the Commission; they are asked from the data subject's seat, for what they mean to a person: by what date a report is due, whether it was submitted by then, whether it is made public, what the review shall examine, what the proposals shall in particular concern.
- A scope limit with no gate word ("In the context of the evaluations and reviews", "In carrying out the evaluations and reviews", "For the purpose of paragraph 1") answers `NOTHING` (periods ruling (c)), as P1 read "in such cases"; "if necessary" and "if appropriate" answer `the duty does not arise` (periods ruling (b), "if" is on the brief's list).
- The "report number" of Art 97(1) counts from 1 (the report due "By 25 May 2020"); the text numbers no report, so the numbering is the encoding's.
- A regulative rule answers `FULFILLED` where its gate fails or where no report has the number asked about, and says so in a comment; the decision function answers `the duty does not arise` or `NOTHING` for the same facts (see Reading a result).

### Reading a result: FALSE and NOTHING

Read in this subject's terms (the final provisions: what happens to the old Directive, to the other Directive's specific obligations, to old agreements, and what the Commission must do and by when).

- `JUST TRUE` means the Regulation says yes in its own words: the Directive is repealed on and after 25 May 2018; a reference to the Directive is construed as a reference to this Regulation; an agreement concluded by a Member State before 24 May 2016 remains in force; the Commission's report is due "By 25 May 2020 and every four years thereafter"; matter (a) and matter (b) are what the review shall examine; the Commission may request information from Member States and supervisory authorities for the purpose of paragraph 1.
- `JUST FALSE` means the Regulation itself says no, and only where it does: before 25 May 2018 the Directive is not repealed by Art 94(1) ("with effect from", a period the text fixes, periods ruling (a)); "This Regulation shall not impose additional obligations" (Art 95, a flat negative: the function is named for "imposes an additional obligation", so `JUST FALSE` is the text's no); an agreement stops remaining in force under Art 96 once it is "amended, replaced or revoked" ("until"); a report submitted after the date by which it is due ("By 25 May 2020 ...", periods ruling (a)); a submitted report that is not made public (the provision's own question of a "shall", split site (i)).
- `the duty does not arise` is the text's own no to a gate worded "if": "if necessary" (Art 97(5)) and "if appropriate" (Art 98).
  `the duty arises and is not met` is the provision's own question answered no (Art 97(2), (4), (5), Art 98).
- `NOTHING` means the Regulation does not answer on these facts: a reference to something other than the Directive or its Working Party; an Article 95 case outside its four limits (a person that is not a natural or legal person, a processing that is not in connection with such services, no specific obligation of Directive 2002/58/EC on the matter, a different objective); an agreement outside the saving of Article 96 (about something other than the transfer of personal data, concluded by no Member State, concluded on or after 24 May 2016, not complying with Union law as applicable before that date); a matter outside the two that the review "shall examine, in particular" and outside the two that the proposals "shall in particular concern" (a list the text does not close); a number below 1 for a report; a scope limit with no gate word (Art 97(2), (3), (4)).
- Article 95 answers for ONE MATTER at a time: a body can get `JUST FALSE` (no additional obligation) on a matter where Directive 2002/58/EC has specific obligations with the same objective, and `NOTHING` on another matter of the same processing where it has none; a `JUST FALSE` is never an answer for the processing as a whole.
- A caller must never turn `NOTHING` into `FALSE`.
  In particular: `NOTHING` from Art 96 does not mean "the agreement is not in force" (it may be in force on its own terms); `NOTHING` from Art 95 does not mean "this Regulation does impose an additional obligation"; `JUST FALSE` from Art 95 does not mean "this Regulation imposes no obligation on the person" (fork F95-2).
- A `Duty outcome` says one of three things: the duty does not arise (the gate failed); the duty arises and is met; the duty arises and is not met.
  `NOTHING` beside it is "not covered".
- **A regulative rule and its decision function can disagree on a failed gate, by design.**
  Where a gate fails, the decision function answers `the duty does not arise` (Art 97(5), Art 98) or `NOTHING` (Art 97(2), (4), a scope limit) and the regulative rule answers `FULFILLED`, because a rule with nothing to do is done; `FULFILLED` there does not mean the Commission acted.
  The same holds for `Art 97(1) the Commission must make the report public` when the report has not been submitted (the decision function answers `NOTHING` if the report is also not public, and `JUST TRUE` if it is public) and for `Art 97(1) the Commission must submit the report that is due` when no report has that number.
- Where the brief and the Guide differ, the Guide governs: the brief's list of markers on which the text says no does not contain "where", "when" or "upon"; the Guide's periods ruling (b) and the delegated ruling (c) of 2026-11-05 add them.
  P10 has no "where", "when" or "upon" gate: its gates are "if" (on the brief's list), "In the context of", "In carrying out" and "For the purpose of" (scope limits with no gate word, ruling (c): `NOTHING`).
  That is the one place a reader could take the other side (fork F97-1).

## Seats

- **A data subject** `[subject]` (required): `P10-seat-subject.l4`, 10 questions, `P10-cases-seat-subject.l4` (48 assertions).
  It asks what a data subject can state: whether Directive 95/46/EC is repealed on a date (Art 94(1)), what a reference to it or to its Working Party is construed as (Art 94(2)), whether this Regulation imposes an additional obligation on the body that processes her data where Directive 2002/58/EC has specific ones (Art 95), whether an old international agreement on the transfer of personal data remains in force (Art 96), and, for what the Commission's duties mean to her, by what date a report is due, how many are due by a date, whether it was submitted in time, whether it is public, which matters the review shall examine and which matters the proposals shall in particular concern (Art 97(1), (2), Art 98).
  The in-time question (Art 97(1), `did the Commission submit its report of this number by the date on which it was due`) needs the date of submission, so a data subject who knows of no report cannot ask whether it is overdue: that person asks the due-date question and compares the date it gives with today's date, and the layer 1 rule `Art 97(1) the Commission must submit the report that is due` reaches `BREACH` when the clock passes the due date with nothing submitted (`P10-tests-art-97.l4`, the trace with `(WAITUNTIL 25)`, line 127; a seat comment says the same).
  It has no question on Art 97(3), (4), (5) or on the duty of Art 98: they turn on facts that only the Commission can state ("it is necessary", "it is appropriate", what it took into account); their rules and tests are in layer 1.
- **A controller** `[controller]`: `P10-seat-controller.l4`, 4 questions, `P10-cases-seat-controller.l4` (25 assertions).
  It asks Art 94(1), 94(2), 95 and 96.
  Articles 97 and 98 address only the Commission, and a controller has no question on them.
- **A processor**, a data protection officer, a representative of a controller or processor not established in the Union, and a certification or monitoring body: no P10 seat and no P10 question.
  Article 95 is addressed to "natural or legal persons" and does not limit them to controllers, so a processor, or any other body of those kinds, that is a natural or legal person can rely on it for its own obligations under this Regulation.
  The layer 1 function `Art 95 this Regulation imposes an additional obligation on the person in relation to the matter` answers for any kind of person (it asks only for `Kind of person or body`), but no seat asks it on a processor's behalf: only a controller's seat and a data subject's seat were written (assumed, not ruled; decided by Claude 2026-12-22, pending Meng's review).
  Apart from Article 95, nothing in Articles 92 to 98 addresses these roles.
- **Never** a seat for the Commission, the European Parliament, the Council, a committee or a supervisory authority.
  Where a provision addresses only an official (Art 92 to 93, Art 97, Art 98), the question asks what it means to the data subject, or the provision is `inert (2)`.
- Mirror cases: `P10-cases-mirror.l4` puts the same facts to both seats and asserts that the answers are equal and equal to the text's answer (46 assertions, 23 cases in 4 groups: Art 94(1), Art 94(2), Art 95, Art 96); each seat's cases file marks its half `-- MIRROR` (23 cases in the controller's file, 23 in the data subject's).
- **Direction audit** (the brief asks for it): I read the name and the body of all 14 seat questions together (controller 4, data subject 10); each file carries the one-line audit in its header.
  None answers in the opposite direction to its name: "is the Directive repealed on this date" answers `JUST TRUE` for repealed; "does this Regulation impose an additional obligation" answers `JUST FALSE` for "no additional obligation" and never `JUST TRUE`; "does the agreement remain in force under this Article" answers `JUST TRUE` for yes and `JUST FALSE` for "no longer"; "did the Commission submit its report by the date on which it was due" answers `JUST TRUE` for in time and `JUST FALSE` for late; "has the report been made public" (no party named, fork F97-9) answers `JUST TRUE` for yes, whether or not the caller also states that the report was submitted, `JUST FALSE` for "submitted and not public" and `NOTHING` for "neither submitted nor public".
  No question says "must I" or "am I entitled to": none of the 14 asks a duty or an entitlement of the person in the seat.

## Coverage table

Dispositions: `encoded`, `inert` (with the reason (1), (2) or (3)), `fork` (row points at its entry in the fork register and at the rule that encodes the chosen reading), `repealed or blank in this text`.
There is no `out-of-scope` and no `deferred` row.
Modules are `P10-art-N.l4` (abbreviated `art-N`); tests are in `P10-tests-art-N.l4`.
Rule names are given by their label; each is the function whose name begins with it.

| provision (consolidated lines) | what it says | disposition | rule | test |
| --- | --- | --- | --- | --- |
| Chapter X heading (1038-1039) | "CHAPTER X / Delegated acts and implementing acts" (lines outside my range, in P9's; recorded because it heads my chapter) | inert (1): heading |  |  |
| Art 92 heading (1040-1041) | "Article 92 / Exercise of the delegation" | inert (1): heading |  |  |
| Art 92(1) (1042) | the power to adopt delegated acts is conferred on the Commission subject to the conditions of the Article | inert (2): regulation-making power |  |  |
| Art 92(2) (1043) | the delegation of Art 12(8) and Art 43(8) is conferred for an indeterminate period from 24 May 2016 | inert (2): regulation-making power |  |  |
| Art 92(3) first sentence (1044) | the delegation may be revoked at any time by the Parliament or the Council | inert (2): regulation-making power |  |  |
| Art 92(3) second sentence (1044) | a decision of revocation puts an end to the delegation specified in it | inert (2): regulation-making power |  |  |
| Art 92(3) third sentence (1044) | it takes effect the day after its publication in the Official Journal or at a later date specified | inert (2): regulation-making power |  |  |
| Art 92(3) fourth sentence (1044) | it does not affect the validity of delegated acts already in force | inert (2): regulation-making power |  |  |
| Art 92(4) (1045) | as soon as it adopts a delegated act the Commission notifies it simultaneously to the Parliament and the Council | inert (2): regulation-making power |  |  |
| Art 92(5) first sentence (1046) | a delegated act enters into force only if no objection within three months of notification, or both institutions inform the Commission that they will not object | inert (2): regulation-making power (see Open questions) |  |  |
| Art 92(5) second sentence (1046) | the period is extended by three months at the initiative of the Parliament or the Council | inert (2): regulation-making power |  |  |
| Art 93 heading (1047-1048) | "Article 93 / Committee procedure" | inert (1): heading |  |  |
| Art 93(1) first sentence (1049) | the Commission shall be assisted by a committee | inert (2): committee |  |  |
| Art 93(1) second sentence (1049) | the committee is a committee within the meaning of Regulation (EU) No 182/2011 | inert (2): committee |  |  |
| Art 93(2) (1050) | where reference is made to this paragraph, Article 5 of Regulation (EU) No 182/2011 applies | inert (2): regulation-making power (the procedure for the Commission's implementing acts) |  |  |
| Art 93(3) (1051) | where reference is made to this paragraph, Article 8 with Article 5 of Regulation (EU) No 182/2011 applies | inert (2): regulation-making power (the procedure for the Commission's implementing acts) |  |  |
| Chapter XI heading (1052-1053) | "CHAPTER XI / Final provisions" | inert (1): heading |  |  |
| Art 94 heading (1054-1055) | "Article 94 / Repeal of Directive 95/46/EC" | inert (1): heading |  |  |
| Art 94(1) (1056) | Directive 95/46/EC is repealed with effect from 25 May 2018 | fork F94-1 | art-94 `Art 94(1) Directive 95/46/EC is repealed on the date`, constant `Art 94(1) the date from which the repeal ...` | tests-art-94 §Article 94(1); seat Art 94(1) (both seats) |
| Art 94(2) first sentence (1057) | references to the repealed Directive are construed as references to this Regulation | fork F94-2, F94-3 | art-94 `Art 94(2) what a reference is construed as` | tests-art-94 §Article 94(2); seat Art 94(2) (both seats) |
| Art 94(2) second sentence (1057) | references to the Working Party established by Article 29 of Directive 95/46/EC are construed as references to the European Data Protection Board | fork F94-2, F94-3 | the same | the same |
| Art 95 heading (1058-1059) | "Article 95 / Relationship with Directive 2002/58/EC" | inert (1): heading |  |  |
| Art 95 "This Regulation shall not impose additional obligations" (1060) | a flat negative on what the Regulation imposes | fork F95-2 | art-95 `Art 95 this Regulation imposes an additional obligation on the person in relation to the matter` | tests-art-95; seat Art 95 (both seats) |
| Art 95 "on natural or legal persons" (1060) | the limit of the persons | fork F95-1 | the same | tests-art-95 (four kinds outside the limit) |
| Art 95 "in relation to processing in connection with the provision of publicly available electronic communications services in public communication networks in the Union" (1060) | the limit of the processing | fork F95-3 | the same | tests-art-95 (the processing missing) |
| Art 95 "in relation to matters for which they are subject to specific obligations ... set out in Directive 2002/58/EC" (1060) | the limit of the matters | fork F95-3 | the same | tests-art-95 (no specific obligation); both seats' cases, §`Article 95: the answer is for one matter at a time` |
| Art 95 "with the same objective" (1060) | the specific obligations have the same objective | encoded (an undefined term, a plain input) | the same | tests-art-95 (a different objective) |
| Art 96 heading (1061-1062) | "Article 96 / Relationship with previously concluded Agreements" | inert (1): heading |  |  |
| Art 96 "International agreements involving the transfer of personal data to third countries or international organisations" (1063) | the kind of agreement saved | encoded | art-96 `Art 96 the international agreement remains in force under this Article` | tests-art-96 §each other limit; seat Art 96 (both seats) |
| Art 96 "which were concluded by Member States" (1063) | by whom the agreement was concluded | fork F96-1, F96-4 | the same | tests-art-96 §each other limit |
| Art 96 "prior to 24 May 2016" (1063) | the date before which the agreement was concluded | encoded | the same, constant `Art 96 the day before which the agreement must have been concluded` | tests-art-96 §the date boundary (23, 24, 25 May 2016) |
| Art 96 "and which comply with Union law as applicable prior to that date" (1063) | the agreement complies with Union law as applicable before 24 May 2016 | fork F96-3, F96-4 | the same | tests-art-96 §each other limit |
| Art 96 "shall remain in force" (1063) | the saving | encoded | the same | tests-art-96 §an agreement the saving covers |
| Art 96 "until amended, replaced or revoked" (1063) | the saving ends on any of the three | fork F96-2 | the same | tests-art-96 §until amended, replaced or revoked |
| Art 97 heading (1064-1065) | "Article 97 / Commission reports" | inert (1): heading |  |  |
| Art 97(1) first sentence "By 25 May 2020 and every four years thereafter" (1066) | the due dates of the reports | fork F97-6, F97-7 | art-97 `Art 97(1) the date by which the report of the given number is due`, `... the number of reports whose due date is on or before the date`, `... the Commission submitted the report by the date on which it is due` | tests-art-97 §Art 97(1) (date, count, in time); seat Art 97(1) (data subject) |
| Art 97(1) first sentence "the Commission shall submit a report on the evaluation and review of this Regulation to the European Parliament and to the Council" (1066) | the duty to submit | encoded | art-97 `Art 97(1) the Commission must submit the report that is due` (a `MUST` with a deadline), `Art 97(1) the number of days from the day the clock reads 0 ...` | tests-art-97 §the days the clock counts, §the rule that the Commission must submit the report that is due (a breach path) |
| Art 97(1) second sentence "The reports shall be made public." (1066) | the duty to publish | fork F97-8, F97-9 | art-97 `Art 97(1) the report is made public`, `Art 97(1) the Commission must make the report public` (the party is an inference, F97-9) | tests-art-97 §the reports shall be made public, §the rule ... (no breach path); seat Art 97(1) (data subject) |
| Art 97(2) chapeau (1067) | in the context of the evaluations and reviews, the Commission shall examine, in particular, the application and functioning of: | fork F97-1, F97-10 | art-97 `Art 97(2) the Commission examines ...`, `Art 97(2) the Commission must examine ...`, `Art 97(2) the matter is one that the Commission shall examine ...` | tests-art-97 §Art 97(2) (three groups); seat Art 97(2) (data subject) |
| Art 97(2)(a) (1068) | Chapter V on transfers, with particular regard to decisions under Article 45(3) and Article 25(6) of Directive 95/46/EC | fork F97-2 | art-97 constructor `Art 97(2)(a) Chapter V on transfers, ...` | the same |
| Art 97(2)(b) (1069) | Chapter VII on cooperation and consistency | encoded | art-97 constructor `Art 97(2)(b) Chapter VII on cooperation and consistency` | the same |
| Art 97(3) (1070) | for the purpose of paragraph 1, the Commission may request information from Member States and supervisory authorities | fork F97-3 | art-97 `Art 97(3) the Commission may request information from the body`, `Art 97(3) the Commission may request information from Member States and supervisory authorities` (a `MAY` rule) | tests-art-97 §Art 97(3) |
| Art 97(4) (1071) | in carrying out the evaluations and reviews, the Commission shall take into account the positions and findings of the Parliament, the Council and other relevant bodies or sources | fork F97-1, F97-4 | art-97 `Art 97(4) the Commission takes into account ...`, `Art 97(4) the Commission must take into account ...` | tests-art-97 §Art 97(4) |
| Art 97(5) "The Commission shall, if necessary, submit appropriate proposals to amend this Regulation" (1072) | the duty to propose, if necessary | encoded | art-97 `Art 97(5) the Commission submits appropriate proposals to amend this Regulation`, `Art 97(5) the Commission must submit appropriate proposals to amend this Regulation if necessary` | tests-art-97 §Art 97(5) |
| Art 97(5) "in particular taking into account of developments in information technology and in the light of the state of progress in the information society" (1072) | the matters the proposals particularly take into account | fork F97-5, F97-10 | the same (the input is read: a required element of the duty) | tests-art-97 §Art 97(5) (proposals that do not take the developments into account do not meet the duty) |
| Art 98 heading (1073-1074) | "Article 98 / Review of other Union legal acts on data protection" | inert (1): heading |  |  |
| Art 98 first sentence "The Commission shall, if appropriate, submit legislative proposals with a view to amending other Union legal acts on the protection of personal data" (1075) | the duty to propose, if appropriate | encoded | art-98 `Art 98 the Commission submits legislative proposals ...`, `Art 98 the Commission must submit legislative proposals ... if appropriate` | tests-art-98 §first sentence |
| Art 98 first sentence "in order to ensure uniform and consistent protection of natural persons with regard to processing" (1075) | the purpose of the proposals | fork F98-2 | the same (no input: a purpose clause) | tests-art-98 §first sentence |
| Art 98 second sentence "This shall in particular concern the rules relating to the protection of natural persons with regard to processing by Union institutions, bodies, offices and agencies and on the free movement of such data" (1075) | what the proposals shall in particular concern | fork F98-1, F97-10 | art-98 `Art 98 the matter is one that the proposals shall in particular concern` | tests-art-98 §second sentence; seat Art 98 (data subject) |

Terms the range uses and does not define (taken as plain input facts; PLAN-P10.md section 4.2): the specific obligations of Directive 2002/58/EC and their objective, "publicly available electronic communications services in public communication networks" (no definition among the sources), "Union law as applicable prior to that date", an international agreement, "necessary", "appropriate", "relevant bodies or sources", "positions and findings".
Row count: 49 rows: 8 `encoded`, 19 `fork`, 9 `inert (1)` (headings), 13 `inert (2)` (machinery), 0 repealed or blank; there is no out-of-scope row and no deferred row.
Every fork id in the register (F94-1 to F98-2, 22 entries) is named in the disposition of at least one `fork` row (checked at the end of fix round 1 by a script: every register id appears in a `fork` row's disposition; every one also appears in a comment of the layer-1 code).

## Fork register

Each entry: the provision, the function, the readings with the text that licenses each, the one taken, and why.
"Other reading" is what a human reviewer may overrule.

| id | provision and function | readings | taken |
| --- | --- | --- | --- |
| F94-1 | Art 94(1) "with effect from 25 May 2018"; `Art 94(1) Directive 95/46/EC is repealed on the date` | A (taken): before 25 May 2018 the answer is `JUST FALSE` ("with effect from" fixes the day the repeal begins: periods ruling (a)). B: `NOTHING`, because the paragraph says when the repeal takes effect and not that the Directive is in force before. | A; `JUST FALSE` here means only "not yet repealed", and says nothing of what the Directive provided |
| F94-2 | Art 94(2) "References to the repealed Directive"; `Art 94(2) what a reference is construed as` | A (taken): the paragraph states no date of its own, so the function takes none: a reference to the Directive is construed as a reference to this Regulation whenever it is read, and the answer ASSUMES THAT THIS REGULATION APPLIES. B: only from 25 May 2018, the day of the repeal in paragraph 1 ("the repealed Directive" presupposes the repeal), and the day from which the whole Regulation applies: Article 99(2), line 1079 of the consolidated text, says "It shall apply from 25 May 2018" (K2's provision, not encoded here); an earlier reading of the reference would answer `NOTHING` or a date-dependent answer. A controller who asks on 1 March 2018 about a 2017 contract that cites Directive 95/46/EC gets two answers from the seat: the Directive is not yet repealed (`Art 94(1)`) and the reference is construed as one to this Regulation (`Art 94(2)`); on reading B the second answer would not be given before 25 May 2018. The seat comments say that the answer assumes the Regulation applies. The independent author's marginal answer "not covered before 25 May 2018" is reading B: it cannot be asked of the function, which takes no date. | A |
| F94-3 | Art 94(2) "References"; same function | A (taken): the reference may be in any text (a contract, a code, an Act): the paragraph does not limit it. B: only references in Union and Member State legal acts. | A |
| F95-1 | Art 95 "on natural or legal persons"; `Art 95 this Regulation imposes an additional obligation ...` | A (taken): the kind of body is taken as the caller states it; `natural person` and `legal person` are inside the limit, `public authority`, `agency`, `other body` and `not a person or body` are outside it (`NOTHING`). B: a public authority or agency that is a legal person is inside; a caller who wants B states `legal person`. The function does not decide whether a public authority is a legal person. | A (K2's finding on `Kind of person or body` applies: the kind is taken as stated) |
| F95-2 | Art 95 "shall not impose additional obligations"; same function | A (taken): the function says only that no obligation is ADDED to the specific obligations of Directive 2002/58/EC on the matter. B: the Regulation imposes NO obligation at all on the person on the matter (the Directive's specific obligations displace the Regulation's). The text says "additional" and does not say what happens to the Regulation's own obligations that coincide with the Directive's. The independent author read a Regulation obligation that is the same as the Directive's as not "additional" (reading B): the function cannot be told that the obligations are the same. | A |
| F95-3 | Art 95 the two "in relation to" limbs; same function | A (taken): both limbs must hold (the processing is in connection with such services AND the matter is one on which the person is subject to the Directive's specific obligations with the same objective); a case missing either is `NOTHING`. B: either limb suffices. The second limb is about a MATTER, not about the processing as a whole: "in relation to matters for which they are subject to specific obligations with the same objective". The layer 1 function says so in its name ("... in relation to the matter"), and since fix round 2 so do the two seat questions and their `DECIDE` names, which are asked of one matter at a time (the same telecommunications company can get `JUST FALSE` for the confidentiality of communications and `NOTHING` for an access request). | A |
| F96-1 | Art 96 "concluded by Member States"; `Art 96 the international agreement remains in force under this Article` | A (taken): "by Member States" covers an agreement concluded by one Member State (the input is `concluded by one or more Member States`). B: only an agreement concluded by more than one Member State. Whether an agreement concluded by the Union and Member States together is "concluded by Member States" is the caller's judgment. | A |
| F96-2 | Art 96 "until amended, replaced or revoked"; same function | A (taken): any amendment ends the saving (`JUST FALSE`). B: only an amendment that takes the agreement outside the saving, for example by making it non-compliant. | A |
| F96-3 | Art 96 "which comply with Union law as applicable prior to that date"; same function | A (taken): the caller states compliance with Union law as applicable before 24 May 2016 whenever the question is asked. B: compliance judged at the time of conclusion. The two differ only if compliance changed. | A |
| F96-4 | Art 96, the four limits of the saving; same function | A (taken): an agreement outside any of the four limits (not about transfers of personal data, not concluded by a Member State, concluded on or after 24 May 2016, not complying) is `NOTHING`: the saving is limited in its own wording and has no "only if". B: `JUST FALSE` for the "which comply" limb, reading the relative clause as a condition ("if"). | A; split site (i) |
| F97-1 | Art 97(2) "In the context of the evaluations and reviews referred to in paragraph 1" and Art 97(4) "In carrying out the evaluations and reviews referred to in paragraphs 1 and 2"; the two `... examines ...` and `... takes into account ...` functions | A (taken): a scope limit with no gate word (periods ruling (c), as P1 read "in such cases" in Art 8(2) and Art 11(2)): outside an evaluation or review the answer is `NOTHING`. B: a "where"-type gate (ruling (b)): `the duty does not arise`. | A |
| F97-2 | Art 97(2)(a) "with particular regard to decisions adopted pursuant to Article 45(3) ... and ... Article 25(6) of Directive 95/46/EC"; the constructor of matter (a) | A (taken): the clause is part of what matter (a) is, so the caller states that the Chapter V examination had that regard by choosing the constructor. B: a separate requirement of the examination, with its own input. | A |
| F97-3 | Art 97(3) "For the purpose of paragraph 1, the Commission may request"; `Art 97(3) the Commission may request information from the body` | A (taken): a grant limited by a purpose: for another purpose, or from another body, `NOTHING` (the grant ruling, limit 1). B: `JUST FALSE` ("For the purpose of" read as the only purpose). | A; split site (ii) (not a "where", "when" or "upon" gate) |
| F97-4 | Art 97(4) "the positions and findings of the European Parliament, of the Council, and of other relevant bodies or sources"; `Art 97(4) the Commission takes into account ...` | A (taken): the caller states which of the three kinds of source the Commission took into account; the duty is met only if all three are stated, and a source that expressed no position is stated as taken into account if the Commission looked at it. B: only sources that have expressed a position or findings are required. | A |
| F97-5 | Art 97(5) "in particular taking into account of developments in information technology and ..."; `Art 97(5) the Commission submits appropriate proposals ...` | A (taken, changed in fix round 1): the developments named after "in particular" are a required element of the duty (F97-10), so the input is READ: proposals that are submitted but do not take them into account answer `the duty arises and is not met` (the provision's own question, split site (i); Guide ruling of 2026-11-12, limit 2). B: "in particular" leaves them as examples, the input is not read and the answer does not depend on it (the reading of the first draft). | A |
| F97-6 | Art 97(1) "every four years thereafter"; `Art 97(1) the date by which the report of the given number is due` | A (taken): 25 May of every fourth year from 2020 (2024, 2028, ...), whenever an earlier report was in fact submitted. B: four years from the submission of the previous report. | A |
| F97-7 | Art 97(1) "By 25 May 2020"; the date, in-time and rule functions | A (taken): "By" a date includes that date (a submission on 25 May 2020 is in time; the rule's `WITHIN` is inclusive on main). B: "by" excludes the date. | A |
| F97-8 | Art 97(1) "The reports shall be made public"; `Art 97(1) the report is made public` | A (taken): `JUST TRUE` whenever the report is public (the test of `the report has been made public` comes first, so a caller's fact is not contradicted by `NOTHING`), `JUST FALSE` for a submitted report that is not made public, `NOTHING` (silent) for a report neither submitted nor public; the text states no time for publication, so no trace can show a breach. B: `NOTHING` for "not yet public", because "not yet" is not "not as required". | A; split site (i) |
| F97-9 | Art 97(1) "The reports shall be made public."; `Art 97(1) the Commission must make the report public` (a regulative rule) | A (taken, assumed, not ruled): the Commission is the `PARTY`, by inference: it is the subject of the first sentence and of the whole Article. B: the sentence is a passive and names no party, so (as P1's F24-1) a decision function only and no regulative rule. The seat question names no party ("has the report been made public"), and the jural relations row says "the Commission (inferred, F97-9)". | A |
| F97-10 | "in particular" at Art 97(2) ("shall examine, in particular, ... (a) ... (b)"), Art 97(5) ("in particular taking into account of developments in information technology and ...") and Art 98 second sentence ("shall in particular concern ...") | ONE reading at the three sites. A (taken): the matters named after "in particular" are required elements of the duty and the list stays open for others. Art 97(2): both points must be examined (`not met` if either is missing), another matter is neither required nor a breach. Art 97(5): proposals must take the named developments into account (`not met` otherwise). Art 98: the two named matters are `JUST TRUE` (required of the proposals), any other matter is `NOTHING`; but the duty function of the first sentence does not test them (F98-1). B: the matters after "in particular" are only examples and nothing is required of them: Art 97(2) met by examining anything, Art 97(5) met by any proposals, Art 98 both named matters `NOTHING`. | A |
| F98-1 | Art 98 second sentence "This shall in particular concern ..."; `Art 98 the matter is one that the proposals shall in particular concern` | A (taken): a separate function that says which matters the proposals shall in particular concern (the two named are `JUST TRUE`, so they are required of the proposals as F97-10 reads "in particular"; any other is `NOTHING`, the list being open); the two facts "the proposals concern the first matter" and "the proposals concern the second" are NOT inputs of the duty function of the first sentence, which therefore answers `the duty arises and is met` for proposals that are submitted whatever they concern. B: the two facts are inputs of the duty function and it is met only if the proposals concern both named matters (the same reading of "in particular" carried into the duty). | A (the lead's instruction of fix round 1; F97-10 says what reading the sentence itself carries) |
| F98-2 | Art 98 "in order to ensure uniform and consistent protection of natural persons with regard to processing"; `Art 98 the Commission submits legislative proposals ...` | A (taken): a purpose clause that creates no rule of its own; "appropriate" is the Commission's judgment, asked as a plain input. B: a condition on which proposals count as the proposals the duty asks for. | A |

## Jural relations

One row per provision that creates a relation.
"Right" below is a claim unless it says power, privilege or immunity; the correlative is in the next column.
A definition, a counting rule and a rule of reading are `none`.
The text names few holders of the Commission's duties: where it names none, the row says so and does not invent one.

| provision | holder | right, privilege, power or immunity | bearer | correlative | L4 rule |
| --- | --- | --- | --- | --- | --- |
| Art 92(1)-(3) | the Commission (adopt delegated acts); the European Parliament and the Council (revoke the delegation) | power of the Commission to adopt delegated acts (92(1), (2)); power of the Parliament and the Council to revoke the delegation at any time (92(3)) | the Commission (liable to have the delegation ended); whoever the delegated acts would bind | liability | none: `inert (2)` machinery |
| Art 92(4) | the European Parliament and the Council | claim to be notified of a delegated act simultaneously and as soon as it is adopted | the Commission | duty | none: `inert (2)` machinery |
| Art 92(5) first sentence | the European Parliament and the Council | power to object within three months of notification (or to inform the Commission that they will not object), so that the delegated act does or does not enter into force | the Commission (the act enters into force only if no objection) | liability | none: `inert (2)` machinery |
| Art 92(5) second sentence | the European Parliament and the Council | power to extend the period by three months at their initiative | the Commission | liability: its act waits three months longer | none: `inert (2)` machinery |
| Art 93(1)-(3) | none | none: the committee assists the Commission, and Art 93(2) and (3) say which procedure of Regulation (EU) No 182/2011 applies to the Commission's implementing acts; no relation to a person | | | none: `inert (2)` machinery |
| Art 94(1) | none | none (a date from which the repeal has effect; the Union legislature's power is exercised) | | | art-94 `Art 94(1)` |
| Art 94(2) | none | none (a rule of reading: it changes what a reference means, not who owes what) | | | art-94 `Art 94(2)` |
| Art 95 | a natural or legal person whose processing is in connection with the provision of publicly available electronic communications services in public communication networks in the Union and who is subject, on the matter, to specific obligations with the same objective set out in Directive 2002/58/EC (the text does not say the person is the provider) | immunity from additional obligations under this Regulation on matters on which Directive 2002/58/EC has specific obligations with the same objective | whoever applies the Regulation to the person (supervisory authorities, courts; the text names none) | disability to impose an additional obligation | art-95 `Art 95`; no `SHANT`, because the text names no party who must refrain |
| Art 96 | the Member State(s) party to the agreement, and its counterparty | immunity of the agreement from displacement by this Regulation (it "shall remain in force until amended, replaced or revoked") | whoever applies the Regulation to the agreement (the text names none) | disability to treat the agreement as displaced | art-96 `Art 96` |
| Art 97(1) first sentence | the European Parliament and the Council (the addressees of the report) | claim to a report on the evaluation and review of this Regulation by the due date | the Commission | duty (a `MUST` with a deadline, a breach path) | art-97 `Art 97(1) the Commission must submit the report that is due`, `Art 97(1) the Commission submitted the report ...` |
| Art 97(1) second sentence | the public, so any data subject (the text names none) | claim that the reports be made public | the Commission (inferred, F97-9: the sentence is a passive and names no party) | duty (no time limit, no breach path) | art-97 `Art 97(1) the Commission must make the report public`, `Art 97(1) the report is made public` |
| Art 97(1) due dates | none | none (a counting rule: 25 May 2020 and every fourth year) | | | art-97 `Art 97(1) the date by which ...`, `... the number of reports whose due date ...` |
| Art 97(2) | not named (the report's addressees, the Parliament and the Council, are the natural holders; the text does not say) | claim that the review examine Chapter V and Chapter VII | the Commission | duty (no time limit, no breach path) | art-97 `Art 97(2) the Commission must examine ...`, `Art 97(2) the matter ...`, `Art 97(2) the Commission examines ...` |
| Art 97(3) | the Commission | privilege to request information from Member States and supervisory authorities for the purpose of paragraph 1 | Member States and supervisory authorities | no-right: they have no claim that the Commission not ask; the text states no duty to answer, so no correlative duty is encoded | art-97 `Art 97(3)` (a `MAY` rule and a decision function) |
| Art 97(4) | the European Parliament, the Council, and other relevant bodies or sources | claim that their positions and findings be taken into account in the evaluations and reviews | the Commission | duty (no time limit, no breach path) | art-97 `Art 97(4)` (a rule and a decision function) |
| Art 97(5) | not named | claim that appropriate proposals to amend this Regulation be submitted if necessary | the Commission | duty (no time limit, no breach path) | art-97 `Art 97(5)` (a rule and a decision function) |
| Art 98 first sentence | not named | claim that legislative proposals to amend other Union acts on the protection of personal data be submitted if appropriate | the Commission | duty (no time limit, no breach path) | art-98 `Art 98 the Commission must submit ...`, `Art 98 the Commission submits ...` |
| Art 98 second sentence | not named (for a person whose data a Union institution processes, the matter concerns them; the text gives no claim) | none: a statement of what the proposals shall in particular concern | | | art-98 `Art 98 the matter is one ...` |

## Marginal readings for a lawyer

Rule (a): a failed "if" counts as the text's no, clause by clause, within the provision that holds the "if" (an inference).
Rule (b): a prohibition or grant limited by its own wording does not count as no, so the answer is NOTHING.
Periods ruling (a), (b) and (c) of 2026-11-05 (the Guide, which governs the brief where they differ): a period the text fixes gives `JUST FALSE` outside it; a failed "where" gives `JUST FALSE`; a scope limit with no "only" gives `NOTHING`.

**Branches that rest on (a) or on a period (JUST FALSE, or `the duty does not arise`), other reading: NOTHING.**
- Art 94(1) before 25 May 2018: `JUST FALSE` ("with effect from", periods ruling (a); fork F94-1).
- Art 96 once amended, replaced or revoked: `JUST FALSE` ("until"; on the brief's list; a closing word read as no).
- Art 97(1) `the Commission submitted the report by the date on which it is due`: `JUST FALSE` for a late submission ("By 25 May 2020 ...", periods ruling (a)).
- Art 97(5) and Art 98, `the duty does not arise` where "if necessary" or "if appropriate" fails (the "if" is the text's own no to the gate, clause by clause).
- Art 95 `JUST FALSE` inside the carve-out: a flat negative counted as the text's no (marginal rule (a): "flat negatives count as the text saying no"); the other reading of what it denies is fork F95-2.

**Branches that rest on the provision's own question of a "shall" (JUST FALSE, or `the duty arises and is not met`), other reading: NOTHING (split site (i)).**
- Art 97(1) `the report is made public` for a submitted report that is not public (F97-8); Art 97(2) when point (a) or (b) is missing; Art 97(4) when a source is missing; Art 97(5) when the duty arises and nothing was submitted or the proposals do not take the named developments into account (F97-10); Art 98 when the duty arises and nothing was submitted.
- Each of these tags cites the Guide ruling of 2026-11-12, limit 2 ("for a bar, a duty or the provision's own question"): that is the support for `JUST FALSE` here, and the other reading is `NOTHING`.
- Reading "in particular" as naming REQUIRED elements (Art 97(2), Art 97(5), Art 98 second sentence) is itself a marginal reading (fork F97-10); the other reading treats the named matters as examples.
- The `PARTY` of `Art 97(1) the Commission must make the report public` is an inference from a passive sentence (fork F97-9).
- Art 97(1) first sentence: the action is ONE act, "submit a report ... to the European Parliament and to the Council"; a submission to one of the two recipients only cannot be stated, so it can neither meet nor breach the duty in the encoding (found by the independent author; the other reading is two acts, one per recipient).

**Branches that rest on (b) (NOTHING), other reading: JUST FALSE.**
(A report numbered below 1 or not whole, answered `NOTHING` by Art 97(1) `the date by which the report of the given number is due` and the two functions that call it, is tagged `NOTHING-kind (silent)` in the code and is not a marginal reading under (b): the text says nothing of such a report.)
- Art 94(2) for a reference to something else; Art 95 at each of its four limits (F95-1, F95-3); Art 96 at each of its four limits (F96-4); `the report is made public` for a report neither submitted nor public (a `NOTHING-kind (silent)` branch); Art 97(2), Art 97(4) outside an evaluation or review (F97-1); Art 97(3) outside the purpose of paragraph 1 and for a body other than a Member State or a supervisory authority (F97-3); Art 97(2) and Art 98, a matter outside the two named ("in particular", list not closed).

## Split sites (your part)

Two questions the Guide leaves to me, decided site by site on the text's own words.
The sites are marked in the code with `SPLIT-SITE (i)` and `SPLIT-SITE (ii)` (8 markers for (i) and 1 for (ii) in `P10-art-9*.l4`), and counted from those markers.

**(i) An unmet element of an infringement: JUST FALSE or NOTHING?**
8 sites: 5 have a NOTHING branch, 6 have a JUST FALSE branch or a `the duty ... not met` or `the duty does not arise` branch, and 3 have one of each (5 + 6 - 3 = 8).
NOTHING (the text limits the saving, exemption or duty to the case, and the element is outside it; other reading JUST FALSE): Art 95 (four limits); Art 96 (four limits); Art 97(1) `the report is made public` (neither submitted nor public); Art 97(2) (outside an evaluation or review); Art 97(4) (outside an evaluation or review).
JUST FALSE or a duty answer (the element is part of a "shall" whose gate holds, or a period the text fixes; other reading NOTHING): Art 97(1) `submitted ... by the date on which it is due` (late: periods ruling (a)); Art 97(1) `the report is made public` (submitted, not public); Art 97(2) (`the duty arises and is not met`); Art 97(4) (the same); Art 97(5) (`the duty does not arise`, and `the duty arises and is not met` where nothing was submitted or the proposals do not take the named developments into account); Art 98 (the same two).
Both: Art 97(1) `the report is made public`, Art 97(2), Art 97(4).
Not counted: Art 94(1) (a date, not an infringement), Art 94(2), Art 97(1) `the date by which ...` (a number below 1), and the two "matter" functions (a list the text does not close).

**(ii) A grant or "may" gated by "where", "when", "upon", "on application", "with the consent of":**
1 site: Art 97(3) "For the purpose of paragraph 1, the Commission may request information from Member States and supervisory authorities": NOTHING taken at both limits (another purpose, another body); other reading JUST FALSE.
"For the purpose of" is not one of the listed words; I count it because it gates a "may" in the same way, and say so here so that the lead can drop it from the count.
No other "may" is encoded: Art 92(3) "may be revoked" is `inert (2)`.

## Rules with no breach path (your part)

A `MUST` with no time limit and no consequence stated can only stand or be fulfilled; no `#TRACE` can show it breached, and no deadline or consequence has been invented.
Each is traced to FULFILLED (the party does the act) and to the standing obligation (`WAITUNTIL 1000`), and to FULFILLED when the gate fails; the failed-gate path of each is also asserted (`#ASSERT <rule> <failed-gate facts> EQUALS FULFILLED`, satisfied on all three builds: 7 assertions, one for each trace whose `-- expected:` is FULFILLED because no duty stands: Art 97(1) number 0, Art 97(1) publication when not submitted, Art 97(2), Art 97(3), Art 97(4), Art 97(5), Art 98).

| rule | provision | what the traces give |
| --- | --- | --- |
| `Art 97(1) the Commission must make the report public` | Art 97(1), second sentence | FULFILLED; standing; FULFILLED when the report has not been submitted |
| `Art 97(2) the Commission must examine the application and functioning of Chapter V and of Chapter VII` | Art 97(2) | FULFILLED in either order; point (b) still standing after (a); both standing; FULFILLED outside an evaluation or review |
| `Art 97(4) the Commission must take into account the positions and findings ...` | Art 97(4) | FULFILLED; standing; FULFILLED outside an evaluation or review |
| `Art 97(5) the Commission must submit appropriate proposals to amend this Regulation if necessary` | Art 97(5) | FULFILLED; standing; FULFILLED when not necessary |
| `Art 98 the Commission must submit legislative proposals ... if appropriate` | Art 98, first sentence | FULFILLED; standing; FULFILLED when not appropriate |

Not listed because it is a permission, which cannot be breached: `Art 97(3) the Commission may request information from Member States and supervisory authorities` (FULFILLED when the Commission requests; the open permission, printed back, when it does not, with or without `WAITUNTIL`; FULFILLED when the purpose is not that of paragraph 1).
**A rule with a breach path:** `Art 97(1) the Commission must submit the report that is due` has a deadline ("By 25 May 2020 and every four years thereafter"), so its `LEST` is `BREACH BY Art 97 the Commission BECAUSE "..."`.
Its traces reach `DEONTIC BREACHED` when the Commission submits one day after the due date, when the clock passes the due date with nothing submitted, and when the clock starts after the due date; they reach FULFILLED on the due date itself (also with 0 days allowed), well within it, and across a leap year (145 days from 1 January 2028).
There are 32 `#TRACE` directives in 2 files, all in test files; each trace's result was read from the output of `notes/trace-view.py` and compared with its `-- expected:` comment.

## What the stable binary does not accept

Re-measured on 2026-12-22 on main 1.7.119, the unstable build and the merged build ("Target and binary").
The first round measured main 1.6.112 alone, on 2026-11-26, with probes that were not kept; a statement below that I did not re-measure says so.
Nothing P10 wrote is rejected by any of the three builds: `check.sh` gives 0 errors for every P10 module on each of them ("What check.sh prints").

**Measured and ACCEPTED** on all three builds, each because the construct is used in `P10-art-97.l4`, which loads with 0 errors on all three (`check.sh`, run 1 and run 2):
`WITHIN <name>` with a computed number of days (line 181); `CONSIDER` on a `MAYBE` with `WHEN NOTHING THEN ...` and `WHEN JUST x THEN ...` where the second arm holds a regulative rule (lines 129 to 181); `LET x MEANS ... IN ...` inside an `ELSE` (line 116); `FLOOR n EQUALS n` to test a whole number (line 104); `DATE_YEAR` (line 114); `Date 25 5 (2020 PLUS (4 TIMES m))` (line 92); `Day d1 MINUS Day d2` as a count of days (line 166); `(PARTY ... MUST ... HENCE FULFILLED) RAND (PARTY ... MUST ... HENCE FULFILLED)` inside `IF ... THEN ... ELSE FULFILLED` (line 247).
`WITHIN (<expression>)` in brackets is not used by any P10 module and was not re-measured.

**Silent** (the answer is surprising and nothing is reported), read from the traces by `notes/trace-view.py` on each build (`python3 -I notes/trace-view.py <l4> P10-tests-art-97.l4`, and the same on `P10-tests-art-98.l4` and `tests-independent-p10.l4`):
- A negative `WITHIN` (the clock starts after the due date) is accepted, and the first event is late: the trace at `P10-tests-art-97.l4:153` (the clock reads 0 on 26 May 2020) gives `DEONTIC BREACHED: BREACH BY` on all three builds.
  Main prints nothing more; the unstable and merged builds add ` AT 0 Notes: An obligation, MUST ...` to the result.
- An unused `MAY` with no `WITHIN` never lapses: the two traces of `Art 97(3)` (`P10-tests-art-97.l4:243` and `:246`) print the open permission, not `FULFILLED`, on all three builds.
- A trace with no event prints the rule with its `WITHIN` expression unevaluated (`P10-tests-art-97.l4:135`: `WITHIN days`), on all three builds.
- `#TRACE` results are not counted by `check.sh`: its loop counts the `Message:` lines that say `assertion satisfied`, `assertion failed`, `assertion could not be evaluated` or `assertion refused` and reads no trace result, and its header says so (read from `check.sh`, "WHAT IT DOES NOT SEE").
- **How the builds print a trace.**
  All 53 traces (32 of P10's two test files and 21 of the independent file) have the same outcome on the three builds: FULFILLED, BREACH or a standing duty or permission (a comparison of the three listings, which is not deposited; each result was also read against its `-- expected:` comment, see "What check.sh prints").
  The one-line text of the result is the same on all three builds for 29 of them and differs for 24: the unstable and merged builds print ` AT <day>` after a breach, put brackets round the `LEST` clause, and print `RAND` where main prints `AND`; the merged build adds ` NOTE: the clock stands at <day>` to a standing duty or permission.
  No outcome changes.

**Loud** (the build stops the assertion with an error): a regulative rule that still stands cannot be asserted.
`#ASSERT <rule> <facts> EQUALS FULFILLED` for a rule with a duty or a permission in force gives `eval/unsupported-equality`, "assertion could not be evaluated: Trying to check equality on types that do not support it", on all three builds; a rule whose gate fails answers `FULFILLED` and its assertion is satisfied on all three (a two-assertion probe on `Art 97(1) the Commission must make the report public`, run on 2026-12-22; the probe is not deposited).
P10 asserts the gates and the 7 failed-gate paths and traces every other path of a rule.

**Never tried.**
Not tried, because the dialect table says main rejects them: `REFUSE`, `#ASSERT REFUSED`, `BECAUSE` outside `LEST BREACH`, a section `GIVEN`, `TYPICALLY`, sets, an opaque `DECLARE`, `YMD`, `@lang`, `@nonexhaustive`, `AFTER`, `EVERY`, `WITHIN ... OF`, an input named in an action (the dates in the tests are `Date day month year`; `LEST BREACH BY` names one party).
Where a skill describes a construct main rejects, the binary governs, and P10 did not use the construct.

## What check.sh prints

Run on 2026-12-22 from the deposit folder, `JL4_LIBRARY_PATH` unset, the two runs one after the other, each module through the guarded build ("Target and binary").

**Run 1, target main: the unstable build against main 1.7.119** (`L4=<unstable> L4_MAIN=<main> L4_MAIN_TIMEOUT=0 bash ./check.sh`; exit status 0):

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.119 (main, 48f25ea, 2026-12-20)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
gdpr-core-2.l4                                 0         0       0        0         0 |      0         0       0        0  same
gdpr-core.l4                                   0         0       0        0         0 |      0         0       0        0  same
gdpr-definitions-2-tests.l4                    0       201       0        0         0 |      0       201       0        0  same
gdpr-definitions-2.l4                          0         0       0        0         0 |      0         0       0        0  same
gdpr-definitions-tests.l4                      0       121       0        0         0 |      0       121       0        0  same
gdpr-definitions.l4                            0         0       0        0         0 |      0         0       0        0  same
P10-art-94.l4                                  0         0       0        0         0 |      0         0       0        0  same
P10-art-95.l4                                  0         0       0        0         0 |      0         0       0        0  same
P10-art-96.l4                                  0         0       0        0         0 |      0         0       0        0  same
P10-art-97.l4                                  0         0       0        0         0 |      0         0       0        0  same
P10-art-98.l4                                  0         0       0        0         0 |      0         0       0        0  same
P10-cases-mirror.l4                            0        46       0        0         0 |      0        46       0        0  same
P10-cases-seat-controller.l4                   0        25       0        0         0 |      0        25       0        0  same
P10-cases-seat-subject.l4                      0        48       0        0         0 |      0        48       0        0  same
P10-seat-controller.l4                         0         0       0        0         0 |      0         0       0        0  same
P10-seat-subject.l4                            0         0       0        0         0 |      0         0       0        0  same
P10-tests-art-94.l4                            0        11       0        0         0 |      0        11       0        0  same
P10-tests-art-95.l4                            0        15       0        0         0 |      0        15       0        0  same
P10-tests-art-96.l4                            0        17       0        0         0 |      0        17       0        0  same
P10-tests-art-97.l4                            0        89       0        0         0 |      0        89       0        0  same
P10-tests-art-98.l4                            0         8       0        0         0 |      0         8       0        0  same
tests-independent-p10.l4                       0        87       0        0         0 |      0        87       0        0  same
TOTAL (22 modules)                             0       668       0        0           |      0       668       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

**Run 2, the merged build** (`L4=<merged> L4_TARGET=unstable bash ./check.sh`; exit status 0; it printed `check.sh: the target is unstable, so the main check was skipped.` on standard error):

```
module                                    errors satisfied  failed  refused  expected
gdpr-core-2.l4                                 0         0       0        0         0
gdpr-core.l4                                   0         0       0        0         0
gdpr-definitions-2-tests.l4                    0       201       0        0         0
gdpr-definitions-2.l4                          0         0       0        0         0
gdpr-definitions-tests.l4                      0       121       0        0         0
gdpr-definitions.l4                            0         0       0        0         0
P10-art-94.l4                                  0         0       0        0         0
P10-art-95.l4                                  0         0       0        0         0
P10-art-96.l4                                  0         0       0        0         0
P10-art-97.l4                                  0         0       0        0         0
P10-art-98.l4                                  0         0       0        0         0
P10-cases-mirror.l4                            0        46       0        0         0
P10-cases-seat-controller.l4                   0        25       0        0         0
P10-cases-seat-subject.l4                      0        48       0        0         0
P10-seat-controller.l4                         0         0       0        0         0
P10-seat-subject.l4                            0         0       0        0         0
P10-tests-art-94.l4                            0        11       0        0         0
P10-tests-art-95.l4                            0        15       0        0         0
P10-tests-art-96.l4                            0        17       0        0         0
P10-tests-art-97.l4                            0        89       0        0         0
P10-tests-art-98.l4                            0         8       0        0         0
tests-independent-p10.l4                       0        87       0        0         0
TOTAL (22 modules)                             0       668       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
```

- On all three builds: 22 modules, 668 assertions satisfied, 0 failed, 0 refused, 0 errors, and every module has the same four counts on main as on the unstable build ("same" in run 1).
- P10's own 15 modules (every file whose name begins `P10-`): 0 errors, 259 assertions satisfied, 0 failed, 0 refused; `cat P10-*.l4 | grep -c '^#ASSERT'` gives 259, and the rows of run 1 add up to the same (11 + 15 + 17 + 89 + 8 in the five test files, 46 + 25 + 48 in the cases files).
- `tests-independent-p10.l4`, written by an independent author (see "Independent test pass"): 0 errors, 87 assertions satisfied, 0 failed, 0 refused, expected 0 on each build; `grep -c '^#ASSERT'` gives 87.
  P10's 259 together with the independent author's 87 make 346; with the keel's 322 (the two `-tests` modules, 201 + 121) that is the 668 of the TOTAL line.
- The six keel modules (`gdpr-`): 0 errors on each build, 322 assertions satisfied; `shasum -a 256 -c` against the checksum list kept when the nine given files were handed over said OK for all nine on 2026-12-22 (the list is not deposited).
- `python3 -I srcrefs.py check --refs <consolidated text> P10-*.l4` and `... check --strict <consolidated text> P10-*.l4`, each: `srcrefs check: 36 src: lines, 30 runs, 30 locators, 0 problems`.
  Over every `*.l4` file of the folder, both: `85 src: lines, 65 runs, 65 locators, 0 problems`.
- `python3 -I notes/check-kinds.py <consolidated text> P10-art-9*.l4`: 31 quoted pieces in FALSE-kind and NOTHING-kind comments, 31 found verbatim, 0 not.
- Row and fork counts, from the files on 2026-12-22 by a script over the coverage table and the fork register: 49 coverage rows (8 `encoded`, 19 `fork`, 9 `inert (1)`, 13 `inert (2)`); 22 fork entries, each named in a `fork` row and each in a comment of the layer-1 code; `SPLIT-SITE (i)` 8 markers and `SPLIT-SITE (ii)` 1 marker in `P10-art-9*.l4` (`grep -c`).
- `check.sh` counts no trace.
  The 32 `#TRACE` directives of P10's test files (29 in `P10-tests-art-97.l4`, 3 in `P10-tests-art-98.l4`) and the 21 of the independent file were run on each of the three builds with `notes/trace-view.py`.
  I read every result of the main build against its `-- expected:` comment (the independent file puts the comment above its directive, the others below: the tool looks at both, since fix round 2): all 53 agree.
  The outcome of each is the same on the unstable and merged builds; where the one-line text differs between builds, see "What the stable binary does not accept".
- **Mutation check (mine, not the lead's), not repeated in fix round 2.**
  Before fix round 1 I applied 15 one-line mutations to the layer-1 modules in a copy (a boundary `AT LEAST` to `GREATER THAN` in Art 94(1) and Art 96, a count's `AT MOST` to `LESS THAN`, the interval 4 to 3, an `AND` to an `OR`, a swapped `JUST` answer, a gate's `NOT` removed, a dropped `OR` arm, a dropped purpose gate, the days to a due date plus one, a rule that ignores its days) and ran the module's tests: 14 were caught by a failed assertion; 1 (the regulative rule ignoring the days it is passed, `WITHIN 1000`) was caught only by a changed trace result, which `check.sh` does not count.
  The copy was deleted.
  The blind reviewer of 2026-12-22 made four mutations of its own (the repeal boundary, the Article 96 date, the four-year interval, the Article 95 answer) and each was caught by assertions.

## Independent test pass

The file is `tests-independent-p10.l4`, in this folder (the deposit folder), beside the encodings.
It was written by an independent author who had not seen the encoding; I did not write it, and I did not read the file of expected answers that its author worked from (not deposited).
In fix round 2 (2026-12-22) I changed it in two ways and in no other: four calls of the Article 95 seat questions were renamed to follow the renamed `DECIDE` names (no expected value and no trace was touched), and the three comment lines of its header that pointed at files that are not deposited were reworded.
The 186, 89, 97 and 67/6/24 figures below were reported by the coordinator and I did not re-measure them; the 87 assertions and the 21 traces I counted in the file with `grep -c`, and `check.sh` counts the 87 as satisfied (see "What check.sh prints").

- 186 questions were written from the text before the deposit was opened.
- 89 of them have an encoded function: the author wrote 87 `#ASSERT` and 21 `#TRACE` for them.
- Run on 2026-12-22 on main 1.7.119, the unstable build and the merged build: 87 satisfied, 0 failed, 0 refused on each (`check.sh`), and every one of its 21 traces gave the outcome written in the comment above it (read on main; the same outcome on the other two).
- 97 questions have no encoded function: 67 on Articles 92 and 93 and the Chapter XI heading, 6 on article titles or a purpose clause, and 24 on questions that no function can be asked (the lists are not deposited).
- Two mutations of the encoding were each caught by one of the author's assertions: the Art 94 date 25 May changed to 24 May, and the Art 96 date 24 May 2016 changed to 25 May 2016.
- `check.sh` counts the file's 87 assertions, and `expected_failed` in `check.sh` has no entry for it, because none fails (its only entry is for a different module, `tests-independent-open.l4`, `check.sh` line 123).

**Disagreements of reading, not failures.**
Each is a place where the independent author read the text another way; none is an assertion that fails.
- **(a) Art 92.**
  The author read Art 92(2) to (5) as encodable: the delegation from 24 May 2016 for an indeterminate period, revocation effective the day after publication or a later date, simultaneous notification, entry into force "only if" no objection within three months or both institutions say they will not object, and a three-month extension.
  The brief makes delegated acts `inert (2)`, so the encoding keeps them inert; the author's reading is the other reading, put beside the Art 92(5) item under Open questions (assumed, not ruled).
- **(b) Art 94(2).**
  The encoding takes no date (F94-2): the author's marginal answer "not covered before 25 May 2018" cannot be asked of the function.
- **(c) Art 97(1).**
  The action is one act, "submit ... to the European Parliament and to the Council", so a submission to one recipient only cannot be stated; listed under Marginal readings for a lawyer.
- **(d) Art 95.**
  The function cannot be told that the Regulation's obligation is the same as the Directive's and so not "additional" (F95-2, other reading B).

## Findings

- **A wrong expectation of mine, corrected.**
  My first `-- expected:` comment for the Art 97(3) trace with `(WAITUNTIL 1000)` said `FULFILLED`, on a belief that an unused `MAY` lapses.
  The binary prints the open permission; a `MAY` with no `WITHIN` never lapses, and the text states no period for the request, so the open permission is the answer the text supports.
  I corrected the comment (the code was not changed); it is the only expectation that I changed after seeing the output, and it is a trace comment, not an assertion.
- **No assertion was edited to match the code's output.**
  Every assertion passed on its first run (the layer-1 tests, the seat cases and the mirror cases); the one thing that failed first was a typo in a seat call (an unknown identifier).
  In fix round 1 three expected values were changed on the independent reviewer's findings, each time after the code was changed and from the text, not from the output: `Art 97(1) the report is made public` for a public report that is not stated to be submitted (`JUST TRUE`, not `NOTHING`), and `Art 97(5)` for proposals that do not take the named developments into account (`the duty arises and is not met`, not `met`; two assertions).
  That every assertion passed at once is not evidence that the tests are strong: see the mutation check.
- **A rule that ignored its days was invisible to the assertions.**
  The mutation `WITHIN 1000` for `WITHIN days` in the regulative rule changed only trace results.
  I added a helper (`Art 97(1) the number of days from the day the clock reads 0 to the date by which the report is due`) that the rule reads, and six assertions on it (24, 0, 145, 145, -1 and `NOTHING`); a mutation of the helper is now caught by an assertion, and a mutation that makes the rule ignore the helper is still caught only by the traces.
- **A clock that starts after the due date breaches at once** (negative `WITHIN`, measured): a caller who starts the clock late gets `BREACH` on the first event.
  `Art 97(1) the Commission submitted the report by the date on which it is due` answers the same question as a date, and is the function to use for a past report.
- **The text findings, each asserted.**
  Article 95 never says that the Regulation DOES impose an additional obligation; no branch of `Art 95 this Regulation imposes an additional obligation ...` answers `JUST TRUE` (read from the code; two combinations are asserted in `P10-tests-art-95.l4`).
  Article 96 saves an agreement concluded on 23 May 2016 and not one concluded on 24 May 2016 (boundary, asserted on each side in the layer-1 tests and in the seat cases).
  Article 97(1)'s due dates are 25 May 2020, 2024, 2028, ...; on 26 November 2026 two reports are due (asserted).
  Article 97(1) states no consequence of a late or an unpublished report, so only the submission has a breach path.
  Article 94(2) states no date of its own (F94-2).
  Article 98 gives K2's Art 2(3) no function: the text says "shall, if appropriate, submit legislative proposals", not when an act "has been adapted".
- **Fix round 1 (an independent review, checked by the lead against the text and the compiler).**
  F1: the test of `the report has been made public` now comes first in `Art 97(1) the report is made public` (public answers `JUST TRUE` whether or not it is stated to be submitted; `NOTHING` only when neither); the party of the publication rule is recorded as an inference (fork F97-9); the seat question and its `DECIDE` name no longer say "the Commission" or "as the Regulation requires".
  F2: one reading of "in particular" at Art 97(2), Art 97(5) and Art 98 second sentence (fork F97-10); `Art 97(5)` now reads the input about the named developments, and its action constructor names them so that the rule and the decision function agree.
  F3: the claim that a `DEONTIC` result cannot be asserted was too broad and is narrowed (see "What the stable binary does not accept"); 7 failed-gate assertions were added.
  F4 to F7: the Art 95 holder, the Art 92 rows, the seam rows for lines 269 and 568, the wording of this file and of the tags, and a duplicate assertion in `P10-tests-art-94.l4` removed.
- **Fix round 2 (a blind review of 2026-12-22; each finding checked against the text by the fixer, decided by Claude 2026-12-22, pending Meng's review).**
  A reviewer wrote the expected answers to 12 questions from the Regulation before opening the encoding, and ran the encoding on three builds: it agreed with the encoding on every question that has a rule, found one wrong answer (W1), three wrong or missing claims in these notes (N1 to N3) and four style points (S1 to S4).
  All eight stand.
  **W1, the Article 95 seat question dropped a limit of the text.**
  The text limits the relief twice: "in relation to processing in connection with the provision of publicly available electronic communications services ..." and "in relation to matters for which they are subject to specific obligations with the same objective set out in Directive 2002/58/EC" (line 1060).
  The two seat questions asked only "in relation to this processing", so a telecommunications company with a Directive obligation on the confidentiality of communications and none on an access request got `JUST FALSE` as if for the whole processing.
  Fixed: both `@export` questions now end "on this matter in relation to this processing" (`P10-seat-controller.l4:72`, `P10-seat-subject.l4:82`); the two `@desc`s of the obligation inputs say that the matter is the one the person asks about, one at a time, with the confidentiality of communications as the example; the `DECIDE` names now carry "in relation to the matter" (`P10-seat-controller.l4:78`, `P10-seat-subject.l4:88`), and every call of them was renamed in the cases files, the mirror file and `tests-independent-p10.l4` (four calls, names only).
  The layer 1 rule and its tests did not change (only the header comment of `P10-art-95.l4` that named a build).
  Test (new, expected values from the words "in relation to matters for which they are subject to specific obligations with the same objective"): the same sole trader (a natural person) with the same processing gets `JUST FALSE` on the confidentiality of the communications it carries (`TRUE TRUE TRUE`) and `NOTHING` on a request to see the data it holds (`TRUE FALSE FALSE`): `P10-cases-seat-controller.l4:56-63`, `P10-cases-seat-subject.l4:54-61`, section `Article 95: the answer is for one matter at a time`, and the second case in the mirror file (`P10-cases-mirror.l4:63-64`).
  The fork register entry F95-3 says that the second limb is about a matter, and "Reading a result" says that Article 95 answers for one matter at a time.
  **N1, "nothing in Articles 92 to 98 addresses" a processor was false.**
  Article 95 is addressed to "natural or legal persons".
  Fixed: the Seats section and `PLAN-P10.md` now say that a processor (and a representative, a data protection officer, a certification or monitoring body that is a natural or legal person) can rely on Article 95, that the layer 1 function answers for any kind of person, and that no seat asks it for them (assumed, not ruled; decided by Claude 2026-12-22, pending Meng's review).
  Not done: a one-question processor seat, the fuller fix; it would add a seat, its cases and mirror cases, and the seat slugs are the coordinator's to give (Open questions).
  **N2, F94-2 left out the strongest text for reading B.**
  Article 99(2) (line 1079: "It shall apply from 25 May 2018") gives the whole Regulation a date.
  Fixed: F94-2 now cites it under reading B and says that reading A assumes the Regulation applies; the same sentence is in the comment at the end of `P10-art-94.l4` (lines 64-66) and above the Article 94(2) question in both seats (`P10-seat-controller.l4:59`, `P10-seat-subject.l4:69`).
  No test: reading B is a reading the function does not take, so nothing is asserted either way.
  **N3, the build statements stopped at main 1.6.112.**
  Fixed: "Target and binary", "What the stable binary does not accept" and "What check.sh prints" were rewritten from the runs of 2026-12-22 on main 1.7.119, the unstable build and the merged build, each figure with the command that gave it; the headers of the seven P10 layer 1 and seat modules no longer name a build; two comments that said "measured on 1.6.112" now say what was measured on 2026-12-22.
  **S1, a public authority got no hint.**
  Fixed: the `@desc` of the kind input in both seats ends "If the public authority or agency is itself a legal person, choose legal person" (the function still does not decide whether it is: F95-1).
  **S2, an overdue report could not be asked about directly.**
  Fixed by a note: see Seats (the in-time question) and the comment above it in `P10-seat-subject.l4:126`.
  **S3, files and paths a Commons reader will not have.**
  Fixed: the two absolute paths of the machine and every pointer into the coordinator's working folder are gone from the notes, the plan and the header of `tests-independent-p10.l4`; a final search of every file of the deposit folder for the home-directory and volume prefixes of the machine, for the login name and for the names of the scratch folders finds none (the search strings are in the fix hand-back, not here).
  **S4, `notes/trace-view.py` paired the independent file's traces with the wrong comment.**
  Fixed: see Tools.
- **Line ranges.**
  My range (lines 1040-1075) starts two lines after the Chapter X heading (lines 1038-1039), which lies inside P9's range (941-1039 in `inputs/PARTS.md`); I recorded it as an inert heading of my chapter, as P1 did for the headings that head its chapters, and P9 may record it too.
- **Tools.**
  `check.sh` is not executable in this folder (`-rw-r--r--`); I ran it with `bash ./check.sh` and did not change its mode.
  `notes/trace-view.py` and `notes/check-kinds.py` are mine; they read files and write nothing.
  `notes/trace-view.py` paired each trace of the independent file with the `-- expected:` comment of the NEXT trace (it looked only below a directive, and that file puts the comment above), so correct results looked like failures; since fix round 2 it looks below the directive's body first and above it second, and says so in its header.

## Open questions

For a lawyer.
- Should Articles 92 and 93 be encoded rather than `inert (2)`? Art 92(5) is a crisp rule ("shall enter into force only if no objection has been expressed ... within a period of three months", extended by three months) that would fit the Guide's periods rulings; the brief directs `inert (2)`, and I followed it (assumed, not ruled).
  The independent author read Art 92(2) to (5) as encodable (the delegation from 24 May 2016 for an indeterminate period; revocation effective the day after publication or a later date; simultaneous notification; entry into force "only if" no objection within three months or both institutions say they will not object; a three-month extension): that is the other reading, put here beside the Art 92(5) item (assumed, not ruled; see "Independent test pass").
- Does the Regulation's own obligation survive where Article 95 applies, or is it displaced (F95-2)?
- Is a public authority a "natural or legal person" for Article 95 (F95-1)?
- Does any amendment end the saving of Article 96 (F96-2), and is compliance with "Union law as applicable prior to that date" judged now or at conclusion (F96-3)?
- Are the due dates of Article 97(1) fixed (25 May of every fourth year) or counted from the previous submission (F97-6)?
- Is a submitted report that is not yet public a failure of "shall be made public" when the text states no time (F97-8)?
- Does Article 94(2) apply to a reference read before 25 May 2018 (F94-2; Article 99(2) is the strongest text for "no")?
- Should a processor (and the other roles of the Seats section that are natural or legal persons) get a seat for Article 95, which is addressed to "natural or legal persons" and not to controllers only (assumed not: decided by Claude 2026-12-22, pending Meng's review)?
- Is "In the context of the evaluations and reviews" a scope limit (`NOTHING`) or a gate (`the duty does not arise`) (F97-1)?
- Does "in particular" make the named matters required elements of the duty at Art 97(2), Art 97(5) and Art 98 (F97-10)? The duty function of Art 98 does not yet test the two matters (F98-1).
- Is the Commission the party of "The reports shall be made public" (F97-9)?

## Provenance of the other files

`check.sh`, `fetch-main-l4.sh` and `srcrefs.py` were given and are unchanged, as are the six keel files: on 2026-12-22 `shasum -a 256 -c` against the checksum list kept when they were handed over (a list that is not deposited) said OK for all nine.
`NEEDS-CORE.md` is not written: P10 needs no type that the keel lacks (it uses `Duty outcome` and `Kind of person or body` of `gdpr-core.l4`, and defines the party, action and choice types of its own provisions under their labels).
`PLAN-P10.md` states the seams for the parts that follow; `notes/P10-PROGRESS.md` records the work.

## Files written by P10

- `P10-art-94.l4`
- `P10-art-95.l4`
- `P10-art-96.l4`
- `P10-art-97.l4`
- `P10-art-98.l4`
- `P10-cases-mirror.l4`
- `P10-cases-seat-controller.l4`
- `P10-cases-seat-subject.l4`
- `P10-seat-controller.l4`
- `P10-seat-subject.l4`
- `P10-tests-art-94.l4`
- `P10-tests-art-95.l4`
- `P10-tests-art-96.l4`
- `P10-tests-art-97.l4`
- `P10-tests-art-98.l4`
- `PLAN-P10.md`
- `notes/P10-NOTES.md`
- `notes/P10-PROGRESS.md`
- `notes/check-kinds.py`
- `notes/trace-view.py`
- (the nine given files, unchanged: `check.sh`, `fetch-main-l4.sh`, `srcrefs.py` and the six `gdpr-` keel files)
- `tests-independent-p10.l4` is in the deposit folder too but was NOT written by P10: it is the independent author's file (see "Independent test pass"); I edited it only in fix round 2 (2026-12-22): four renamed calls of the Article 95 seat questions and three reworded header comment lines; no assertion, input or expected value moved.
