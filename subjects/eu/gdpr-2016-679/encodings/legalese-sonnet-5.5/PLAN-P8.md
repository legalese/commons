# PLAN-P8.md -- P8 of Regulation (EU) 2016/679 (GDPR): Articles 68 to 76, the European Data Protection Board

Written by P8 (Sonnet 5.5) for the parts that follow and for the lead who merges.
Status of this file: every statement below was checked against the files in this folder on 2026-11-26 and again on 2026-12-22, after the blind review (the check is `check.sh`, whose output is in `notes/P8-NOTES.md`), except the lines marked "not checked".
Later parts read this file and do NOT read P8's code.
Target compiler: `main`; measured on build 1.6.112 (`e4f4bf3`, 2026-11-18) on 2026-11-26 and on build 1.7.119 (`48f25ea`, 2026-12-20) on 2026-12-22, with the same counts on both (`notes/P8-NOTES.md`, "What check.sh prints"); leave `JL4_LIBRARY_PATH` unset.
The text is the Publications Office consolidated version of 4.5.2016 (a documentation tool with no legal effect; the Official Journal text is authentic).
No recital was read or encoded.
**Four corrections of the corrigendum of OJ L 127, 23.5.2018 fall in this range** (Articles 69(2), 70(1)(l), (o) and (p)); the brief said none did.
The consolidated text carries them (`▼C1` markers at lines 861, 878 and 883) and is the text encoded; `notes/P8-NOTES.md` says what each changes.

## 1 Purpose and who may edit what

P8 encodes Articles 68 to 76 (lines 850-940 of `eu-gdpr-2016-679-consolidated-20160504.txt`, 1,784 words): the European Data Protection Board, its independence, tasks, reports, procedure, Chair, secretariat and confidentiality.
The provisions address the Board, its Chair and its secretariat, the Commission and the supervisory authorities.
A provision is `inert` (machinery, reason 2) when it only constitutes, staffs, represents or organises the Board and its secretariat; it is encoded when it says what the Board must or may do towards someone outside it or the public, whether its act exists or binds, or who votes.
Articles 73 and 75 are wholly inert and have no module.

| file | what it is | who may edit |
| --- | --- | --- |
| `P8-art-68.l4`, `P8-art-69.l4`, `P8-art-70.l4`, `P8-art-71.l4`, `P8-art-72.l4`, `P8-art-74.l4`, `P8-art-76.l4` | layer 1, one module per Article that has an encoded row | P8 only |
| `P8-tests-art-68.l4` ... `P8-tests-art-76.l4` (the same seven) | their tests; `P8-tests-art-70.l4` is written by `notes/gen-tests-70.py` | P8 only |
| `P8-seat-subject.l4`, `P8-cases-seat-subject.l4` | the data subject's seat (3 questions) and its cases | P8 only |
| `P8-seat-controller.l4`, `P8-cases-seat-controller.l4` | the controller's seat (5 questions) and its cases | P8 only |
| `P8-cases-mirror.l4` | the same facts put to both seats, asserting equal answers | P8 only |
| `PLAN-P8.md`, `notes/P8-NOTES.md`, `notes/P8-PROGRESS.md` | records | P8 only; a lead merges the notes into `NOTES.md` and `PLAN.md` |
| `notes/src/*.l4.in`, `notes/expand-quotes.py`, `notes/gen-tests-70.py`, `notes/gen-plan-table.py`, `notes/build-docs.py`, `notes/check-kinds.py`, `notes/count.py`, `notes/mutate.py`, `notes/run-view.py` | the scripts that wrote and checked the files above (the quotations in the layer-1 modules are written by `expand-quotes.py` from `srcrefs.py quote`, never typed) | P8 only |

How to take a name from P8: a later part in the same folder may IMPORT a `P8-art-N` module (it imports `prelude`, and `gdpr-core` for `Duty outcome`); in a sandbox without it, take the answer as an INPUT fact with the name given in section 3.
Do NOT import a `P8-seat-` or `P8-cases-` module.
P8's modules import `prelude` and, where a function answers `Duty outcome`, the keel's `gdpr-core.l4` (`P8-art-69`, `-70`, `-71`, `-72`, `-76`); `P8-art-68` and `P8-art-74` import `prelude` only; no module calls a function of `gdpr-definitions` or `gdpr-definitions-2`.

## 2 Naming rule (PLAN-P1.md section 2, followed unchanged)

- Every top-level name P8 defines begins with the label of the provision it implements (`Art 70(3) ...`, `Art 72(1) ...`), types and constructors included.
- The types P8 declares: `Art 68(5) party`, `Art 68(5) action`, `Art 69(1) party`, `Art 69(1) action`, `Art 69(2) party`, `Art 69(2) action`, `Art 70 party`, `Art 70 action`, `Art 71 party`, `Art 71 action`, `Art 74 party`, `Art 74 action` (the party and action types of the regulative rules); `Art 70(1) task of the Board`, `Art 70(1) who sets the task in motion`, `Art 70(1)(o) entry`, `Art 70(1)(y) who took the decision`, `Art 70(3) output of the Board`, `Art 76(2) to whom the document was submitted` (the tables the text gives).
- The seat names begin `P8 subject ...` and `P8 controller ...`; its questions begin `Under Article N, as a data subject, ...` and `Under Article N, as a controller, ...`.
- The regulative rules do NOT use `Role in the Regulation` of `gdpr-core.l4`: it has no member for the Board, the Chair or the Commission, and a later part may not edit the core.
  Each of P8's party types is its own, so a part that traces a P8 rule uses the party and action constructors declared in that module (their names begin with the provision's label, for example `Art 70 the Board` and `Art 70(3) make the output public` in `P8-art-70.l4`).
- Measured: a probe module (not kept) imported `gdpr-core`, `gdpr-core-2`, `gdpr-definitions`, `gdpr-definitions-2`, all seven `P8-art-N` modules, `P8-seat-subject` and `P8-seat-controller` together and asserted one function of each of four P8 modules (`P8-art-68`, `-70`, `-72`, `P8-seat-controller`) and one function of the keel: 5 assertions satisfied, and no diagnostic containing "multiple definitions" (re-measured 2026-11-26 with the final files).
  The `P1-`, `K2-`, `P2-` and the other parts' modules are not in this folder, so a clash between a P8 name and a name of those was NOT measured; the lead's merge must run `check.sh` over the merged folder.

## 3 The layer-1 modules (read these names; they are the names to take as inputs)

Every function below answers what the last column says.
`MAYBE BOOLEAN`: `JUST TRUE` and `JUST FALSE` are answers the Regulation gives in its own words and `NOTHING` is "not covered"; a caller must never turn `NOTHING` into `FALSE`.
`MAYBE Duty outcome` (core): `the duty does not arise` (a gate failed), `the duty arises and is met`, `the duty arises and is not met`, and `NOTHING` for "not covered".
A DEONTIC cannot be compared in `#ASSERT`; it is traced (`#TRACE`).
A MAYBE BOOLEAN used as an input is written with brackets: `(JUST TRUE)`, `NOTHING`.
Two functions answer a plain BOOLEAN, the counting rules `Art 72(1) the votes in favour are a simple majority of the members of the Board` and `Art 72(2) the votes in favour are a two-thirds majority of the members of the Board` (the text does not define either; section 5 and fork F72-1).
A function with the input `task`, `who sets the task in motion`, `what the entry is`, `who took the decision`, `output` or `to whom the document was submitted` takes a constructor of the type of the same name in section 2.

### 3.0 Every function, by module

| module | function | inputs (name and type, in order) | answer |
| --- | --- | --- | --- |
| `art-68` | `Art 68(1) the body is the 'Board' of this Regulation` | the body is the European Data Protection Board (BOOLEAN) | MAYBE BOOLEAN |
| `art-68` | `Art 68(1) the body has the legal personality that Article 68(1) gives the Board` | the body is the European Data Protection Board (BOOLEAN) | MAYBE BOOLEAN |
| `art-68` | `Art 68(5) the Commission has the right to participate in the activities and meetings of the Board` | none | MAYBE BOOLEAN |
| `art-68` | `Art 68(5) the Commission has a voting right in the Board` | none | MAYBE BOOLEAN |
| `art-68` | `Art 68(5) the Chair communicates to the Commission the activities of the Board` | the Chair has communicated to the Commission the activities of the Board (BOOLEAN) | MAYBE BOOLEAN |
| `art-68` | `Art 68(5) the Chair must communicate to the Commission the activities of the Board` | none | DEONTIC Art 68(5) party Art 68(5) action |
| `art-68` | `Art 68(6) the European Data Protection Supervisor has voting rights on the decision` | the decision is taken in a case referred to in Article 65 (BOOLEAN); the decision concerns principles and rules applicable to the Union institutions, bodies, offices and agencies (BOOLEAN); those principles and rules correspond in substance to those of this Regulation (BOOLEAN) | MAYBE BOOLEAN |
| `art-69` | `Art 69(1) the Board acts independently when performing its tasks or exercising its powers pursuant to Articles 70 and 71` | the Board is performing a task or exercising a power pursuant to Article 70 or 71 (BOOLEAN); the Board acts independently (BOOLEAN) | MAYBE Duty outcome |
| `art-69` | `Art 69(1) the Board must act independently when performing its tasks or exercising its powers pursuant to Articles 70 and 71` | the Board is performing a task or exercising a power pursuant to Article 70 or 71 (BOOLEAN) | DEONTIC Art 69(1) party Art 69(1) action |
| `art-69` | `Art 69(2) the Board neither seeks nor takes instructions from anybody` | the Board is performing its tasks or exercising its powers (BOOLEAN); the Board has sought instructions from anybody, other than by a request of the Commission referred to in Article 70(1) or (2) (BOOLEAN); the Board has taken instructions from anybody, other than by a request of the Commission referred to in Article 70(1) or (2) (BOOLEAN) | MAYBE Duty outcome |
| `art-69` | `Art 69(2) the Board shall neither seek nor take instructions from anybody` | the Board is performing its tasks or exercising its powers (BOOLEAN) | DEONTIC Art 69(2) party Art 69(2) action |
| `art-70` | `Art 70(1) the Board has the task` | task (Art 70(1) task of the Board) | MAYBE BOOLEAN |
| `art-70` | `Art 70(1)(a) the Board's task takes away a task of a national supervisory authority` | none | MAYBE BOOLEAN |
| `art-70` | `Art 70(1) the Board acts on the initiative or at the request of` | task (Art 70(1) task of the Board); who sets the task in motion (Art 70(1) who sets the task in motion); it is relevant for the Board to act at the request of the Commission (BOOLEAN) | MAYBE BOOLEAN |
| `art-70` | `Art 70(1)(t) Article 70(1) names the output of the task a binding decision pursuant to Article 65` | task (Art 70(1) task of the Board) | MAYBE BOOLEAN |
| `art-70` | `Art 70(1)(o) the Board's public register is to hold the entry` | what the entry is (Art 70(1)(o) entry) | MAYBE BOOLEAN |
| `art-70` | `Art 70(1)(y) the Board's publicly accessible electronic register is to hold the decision` | who took the decision (Art 70(1)(y) who took the decision); the decision is on an issue handled in the consistency mechanism (BOOLEAN) | MAYBE BOOLEAN |
| `art-70` | `Art 70(1)(v) the Board facilitates personnel exchanges with the supervisory authorities of third countries or with international organisations where appropriate` | it is appropriate to facilitate personnel exchanges with the supervisory authorities of third countries or with international organisations (BOOLEAN); the Board facilitates personnel exchanges with the supervisory authorities of third countries or with international organisations (BOOLEAN) | MAYBE Duty outcome |
| `art-70` | `Art 70(1)(s) the Commission provides the Board with all necessary documentation` | the Board is to provide the Commission with an opinion for the assessment of the adequacy of the level of protection (BOOLEAN); the Commission has provided the Board with all necessary documentation, including correspondence with the government of the third country or with the international organisation (BOOLEAN) | MAYBE BOOLEAN |
| `art-70` | `Art 70(1)(s) the Commission must provide the Board with all necessary documentation` | the Board is to provide the Commission with an opinion for the assessment of the adequacy of the level of protection (BOOLEAN) | DEONTIC Art 70 party Art 70 action |
| `art-70` | `Art 70(2) the Commission may indicate a time limit` | the Commission requests advice from the Board (BOOLEAN); the Commission takes into account the urgency of the matter (BOOLEAN) | MAYBE BOOLEAN |
| `art-70` | `Art 70(2) the Commission may indicate a time limit when it requests advice from the Board` | the Commission requests advice from the Board (BOOLEAN) | DEONTIC Art 70 party Art 70 action |
| `art-70` | `Art 70(3) the Board forwards its output to the Commission and to the committee referred to in Article 93 and makes it public` | output (Art 70(3) output of the Board); the Board has forwarded it to the Commission (BOOLEAN); the Board has forwarded it to the committee referred to in Article 93 (BOOLEAN); the Board has made it public (BOOLEAN) | MAYBE BOOLEAN |
| `art-70` | `Art 70(3) the Board is to make the output public` | output (Art 70(3) output of the Board) | MAYBE BOOLEAN |
| `art-70` | `Art 70(3) the Board must forward its opinions, guidelines, recommendations and best practices to the Commission and to the committee and make them public` | the Board has adopted an opinion, guideline, recommendation or best practice (BOOLEAN) | DEONTIC Art 70 party Art 70 action |
| `art-70` | `Art 70(4) the Board consults interested parties and gives them the opportunity to comment within a reasonable period` | it is appropriate to consult interested parties (BOOLEAN); the Board consults interested parties (BOOLEAN); the Board gives them the opportunity to comment (BOOLEAN); the period given for comment is reasonable (BOOLEAN) | MAYBE Duty outcome |
| `art-70` | `Art 70(4) the Board makes the results of the consultation procedure publicly available` | a consultation procedure was held (BOOLEAN); Article 76 applies to the results of the consultation procedure (BOOLEAN); the Board makes the results publicly available (BOOLEAN) | MAYBE Duty outcome |
| `art-70` | `Art 70(4) the Board must consult interested parties and give them the opportunity to comment within a reasonable period` | it is appropriate to consult interested parties (BOOLEAN) | DEONTIC Art 70 party Art 70 action |
| `art-70` | `Art 70(4) the Board must make the results of the consultation procedure publicly available` | a consultation procedure was held (BOOLEAN); Article 76 applies to the results of the consultation procedure (BOOLEAN) | DEONTIC Art 70 party Art 70 action |
| `art-71` | `Art 71(1) the Board draws up an annual report regarding the protection of natural persons with regard to processing in the Union` | the Board has drawn up an annual report (BOOLEAN); the report is regarding the protection of natural persons with regard to processing in the Union (BOOLEAN) | MAYBE BOOLEAN |
| `art-71` | `Art 71(1) the annual report covers processing in third countries and international organisations where relevant` | it is relevant to cover processing in third countries and international organisations (BOOLEAN); the report covers processing in third countries and international organisations (BOOLEAN) | MAYBE Duty outcome |
| `art-71` | `Art 71(1) the annual report is made public and transmitted to the European Parliament, to the Council and to the Commission` | the report has been made public (BOOLEAN); the report has been transmitted to the European Parliament (BOOLEAN); the report has been transmitted to the Council (BOOLEAN); the report has been transmitted to the Commission (BOOLEAN) | MAYBE BOOLEAN |
| `art-71` | `Art 71(1) the Board must draw up an annual report` | none | DEONTIC Art 71 party Art 71 action |
| `art-71` | `Art 71(1) the Board must make the annual report public and transmit it to the European Parliament, to the Council and to the Commission` | none | DEONTIC Art 71 party Art 71 action |
| `art-71` | `Art 71(2) the annual report includes a review of the guidelines, recommendations and best practices as well as of the binding decisions` | the report includes a review of the practical application of the guidelines, recommendations and best practices referred to in point (l) of Article 70(1) (BOOLEAN); the report includes a review of the binding decisions referred to in Article 65 (BOOLEAN) | MAYBE BOOLEAN |
| `art-72` | `Art 72(1) the votes in favour are a simple majority of the members of the Board` | the number of members of the Board (NUMBER); the number of members who voted in favour (NUMBER) | BOOLEAN |
| `art-72` | `Art 72(1) the Board takes the decision by a simple majority of its members` | the number of members of the Board (NUMBER); the number of members who voted in favour (NUMBER); this Regulation provides otherwise for the decision (BOOLEAN) | MAYBE Duty outcome |
| `art-72` | `Art 72(2) the votes in favour are a two-thirds majority of the members of the Board` | the number of members of the Board (NUMBER); the number of members who voted in favour (NUMBER) | BOOLEAN |
| `art-72` | `Art 72(2) the Board adopts its own rules of procedure by a two-thirds majority of its members` | the number of members of the Board (NUMBER); the number of members who voted in favour (NUMBER) | MAYBE BOOLEAN |
| `art-74` | `Art 74(1)(b) the Chair notifies the decision to the lead supervisory authority and the supervisory authorities concerned` | the decision is adopted by the Board pursuant to Article 65 (BOOLEAN); the Chair has notified the decision to the lead supervisory authority (BOOLEAN); the Chair has notified the decision to the supervisory authorities concerned (BOOLEAN) | MAYBE BOOLEAN |
| `art-74` | `Art 74(1)(b) the Chair must notify the decision to the lead supervisory authority and the supervisory authorities concerned` | the decision is adopted by the Board pursuant to Article 65 (BOOLEAN) | DEONTIC Art 74 party Art 74 action |
| `art-76` | `Art 76(1) the discussions of the Board are confidential where the Board deems it necessary` | the Board deems it necessary that its discussions be confidential (BOOLEAN); the discussions are kept confidential as provided for in the rules of procedure of the Board (BOOLEAN) | MAYBE Duty outcome |
| `art-76` | `Art 76(2) access to the document is governed by Regulation (EC) No 1049/2001` | to whom the document was submitted (Art 76(2) to whom the document was submitted) | MAYBE BOOLEAN |

43 functions

The table is written by `notes/gen-plan-table.py` from the module files, so no name or type in it was typed by hand.

## 4 Seams

**What I read outside my range.**
I read nothing outside lines 850-940 and the footnote text at line 1083 (the text of footnote 3, which the marker `[^3]` at line 937 points to) except the single lines named below, which I found by searching the consolidated text for the cross-reference and read as lines, not as whole provisions: 419; 481, 498, 499, 502; 521, 525, 530, 540, 546, 550; 814, 815, 822, 823, 833, 834, 836, 843; and 988-996 (Article 83(4) and (5)).
Every seam to another part below is therefore a plain input named for the fact the asking provision needs; none was checked against the answering provision's whole text.

### 4.1 Seams P8 takes (each is a plain input)

| asking provision | answering provision | input (name, type) |
| --- | --- | --- |
| Art 68(6) | Art 65 (P7) | `the decision is taken in a case referred to in Article 65` BOOLEAN |
| Art 74(1)(b), Art 71(2) | Art 65 (P7) | `the decision is adopted by the Board pursuant to Article 65` BOOLEAN (74(1)(b)); Art 71(2) asks `the report includes a review of the binding decisions referred to in Article 65` BOOLEAN |
| Art 70(1)(y) | Articles 63 to 65 (P7) | `the decision is on an issue handled in the consistency mechanism` BOOLEAN |
| Art 74(1)(b) | Art 56 (P6), Art 4(22) (K2) | none called: `the Chair has notified the decision to the lead supervisory authority` and `the Chair has notified the decision to the supervisory authorities concerned` are plain BOOLEANs about the Chair's act; who the lead authority and the authorities concerned are is not asked |
| Art 70(1)(s) | Art 45 (P5) | `the Board is to provide the Commission with an opinion for the assessment of the adequacy of the level of protection` BOOLEAN |
| Art 69(2) | Art 70(1), (2) (P8's own) | none called: the Commission's requests of Article 70(1) and (2) are carved out in the words of two inputs about the instruction, `the Board has sought instructions from anybody, other than by a request of the Commission referred to in Article 70(1) or (2)` and the same for "taken" (BOOLEANs); a Commission request is not an input about the matter, because it does not switch the prohibition off |
| Art 76(1) | the Board's rules of procedure (not among the sources) | `the discussions are kept confidential as provided for in the rules of procedure of the Board` BOOLEAN |
| Art 76(2) | Regulation (EC) No 1049/2001 (not among the sources) | none: the answer says which instrument governs, not whether access is given |
| Art 70(1)(d), (f), (r) | Art 17(2), Art 22(2), Art 12(7) (P2) | NONE taken: PLAN-P2.md section 4.2 lists these three as seams P2 provides to P8 (`Art 17(2) the controller takes reasonable steps ...`, the functions of Article 22, `Art 12(7) the information may be provided in combination with standardised icons`), but points (d), (f) and (r) cite those Articles only to name the SUBJECT of the Board's guidelines or opinion ("procedures for erasing links ... as referred to in Article 17(2)", "decisions based on profiling pursuant to Article 22(2)", "the icons referred to in Article 12(7)"); no answer of P2 changes what the Board's task is, so no input is taken (finding F-2 in NOTES) |
| Art 70(1)(g), (h), (i), (j), (k), (m), (n), (o), (p), (q), (t), (x); Art 70(3); Art 71(2) | Arts 33, 34 (P3); 47, 49 (P5); 54, 58 (P6); 83 (P9); 40, 42, 43 (P4); 64, 65, 66 (P7); 93 (P10) | NONE taken, for the same reason: each cites an Article to name the subject of a task, the content of a register or the recipient of a forwarding |
| Art 70(1)(o) | Art 42(5), (7), (8) (P4) | none: the three kinds of entry are a choice, `Art 70(1)(o) entry`; the choices carry the text's own limits ("pursuant to Article 42(8)", "certified ... pursuant to Article 42(7)"), so a certificate of any other kind is `Art 70(1)(o) some other entry` |

### 4.2 Seams other parts will have with P8's range (answer to take as an input, with the name to use)

I grepped the consolidated text for the cross-reference (lines given); I did not read the asking provisions whole.

| asking provision (part) | answering provision | input (name, type) |
| --- | --- | --- |
| Art 64(3), Art 65(3), Art 66(4) (P7) (lines 815, 834, 843): "by simple majority of the members of the Board" | Art 72(1) | `Art 72(1) the votes in favour are a simple majority of the members of the Board` BOOLEAN, with the number of members and the number who voted in favour as its two NUMBER inputs; P7 may take it as a plain BOOLEAN. The number of members is Art 68(3)'s (one head of a supervisory authority per Member State, with a joint representative where a State has more than one (68(4)), plus the European Data Protection Supervisor); it is a NUMBER input, not derived from a number of Member States. Art 65(3) adds "Where the members of the Board are split, the decision shall by adopted by the vote of its Chair", which P8 does not encode: exactly half is NOT a simple majority here |
| Art 65(2) (P7) (line 833): "by a two-thirds majority of the members of the Board" | Art 72(2) | `Art 72(2) the votes in favour are a two-thirds majority of the members of the Board` BOOLEAN (at least two thirds of all the members: fork F72-2) |
| Art 65(2) (P7), Art 72(1) "unless otherwise provided for in this Regulation" | Art 72(1) | `Art 72(1) the Board takes the decision by a simple majority of its members` MAYBE `Duty outcome`: P7 sets its fact `this Regulation provides otherwise for the decision` TRUE for a decision of Art 65(2), and the answer is `the duty does not arise`; for a decision that Art 72(1) governs, `the duty arises and is not met` means only that the required majority was NOT reached (a vote that fails is no decision by that majority, not an infringement), and P7 should read it so |
| Art 65(5) (P7) (line 836): the Chair notifies the Board's decision "to the supervisory authorities concerned" | Art 74(1)(b) | `Art 74(1)(b) the Chair notifies the decision to the lead supervisory authority and the supervisory authorities concerned` MAYBE BOOLEAN; NOTE Art 65(5) as read at that line names only the authorities concerned, and Art 74(1)(b) names the lead authority too; there may be no difference, since under Art 4(22)(a) (line 63) the lead authority may itself be "concerned" (finding F-3 in NOTES) |
| Art 65(2) (P7) (line 833): the decision "binding on them" | Art 70(1)(t) | the constructor `Art 70(1)(t) issue binding decisions pursuant to Article 65, including in cases referred to in Article 66` of `Art 70(1) task of the Board`, answered by `Art 70(1) the Board has the task` and `Art 70(1)(t) Article 70(1) names the output of the task a binding decision pursuant to Article 65` (JUST TRUE says only that point (t) names it so; Art 65(2), line 833, makes the decision binding on the lead authority and the authorities concerned, not on a controller or a data subject) |
| Art 42(8) (P4) (line 530): "The Board shall collate all certification mechanisms and data protection seals and marks in a register and shall make them publicly available" | Art 70(1)(o) | `Art 70(1)(o) the Board's public register is to hold the entry` MAYBE BOOLEAN, with the entry `Art 70(1)(o) a certification mechanism pursuant to Article 42(8)` or `Art 70(1)(o) a data protection seal or mark pursuant to Article 42(8)` |
| Art 42(5) (P4) (line 525), Art 43(2)(b) and (3) (P4) (lines 540, 546): criteria or requirements "approved ... by the Board" | Art 70(1)(o), (p) | the constructors `Art 70(1)(o) approve the criteria of certification and maintain a public register of certification mechanisms and of certified controllers or processors` and `Art 70(1)(p) approve the requirements referred to in Article 43(3) with a view to the accreditation of certification bodies` of `Art 70(1) task of the Board` |
| Art 35(4) (P4) (line 419): lists "communicate[d] ... to the Board referred to in Article 68" | Art 68 | none: the Board is a body of the Union with legal personality (`Art 68(1) the body has the legal personality that Article 68(1) gives the Board`); the Article 35(4) duty is the supervisory authority's |
| Art 40(11) (P4) (line 502): "The Board shall collate all approved codes of conduct, amendments and extensions in a register" | Art 70(1) | none: Art 70(1) does not list a register of codes of conduct among points (o) and (y); the list is open ("in particular"), so `Art 70(1) the Board has the task` answers NOTHING for it |
| Art 83 (P9) (lines 988-996, read) | Arts 68 to 76 | none: Art 83(4) and (5) name Articles 8, 11, 25 to 39, 42, 43, 41(4), 5, 6, 7, 9, 12 to 22 and 44 to 49 and Chapter IX; none in Articles 68 to 76, so none of this range is among the provisions whose infringement Art 83(4) or (5) fines (F-4 in NOTES; Art 83(6) and the rest of Art 83 are not read) |

## 5 Traps on the stable binary that I met

Loud means the binary stops with an error; silent means it answers wrongly with no error.

- **Silent.** A one-line `NOT a OR b` reads as `NOT (a OR b)` (PLAN-P1.md section 5, re-measured by K2); every `NOT` in P8's files is bracketed, and the one `(NOT (...)) OR ...` in the regulative rules (Art 70(4) second sentence) is bracketed on both sides.
- **Silent.** A `#TRACE` result is not an assertion and `check.sh` does not count it; P8 read every trace by hand (`notes/run-view.py --traces`) and checked its tests by mutation (`notes/mutate.py`): of the mutants, those that change only a regulative rule (a `RAND` changed to `ROR`, a dropped gate) were caught by a changed trace and by no assertion.
- **Silent.** `ROR` and `RAND` are accepted in a rule of `MUST`s and `SHANT`s alike; only a changed trace tells them apart.
- **Silent, environment.** `l4 run` prints `Warning | [Import Resolution] Multiple differing copies of module prelude` on this machine; `check.sh` does not count it.
- **Silent.** `Art 69(2) the Board shall neither seek nor take instructions from anybody` stands FULFILLED when its gate says the Board is not performing its tasks or exercising its powers: that is "the prohibition is not engaged", and the decision function answers NOTHING for the same facts.  A Commission request does NOT switch the prohibition off: the rule has no gate on it, the act `Art 69(2) act on a request of the Commission referred to in Article 70(1) or (2)` is simply not prohibited, and instructions sought or taken from anybody else still breach it.
  The same holds for every gated rule of Article 70 (the gate fails: FULFILLED).
- **Loud (the gate).** `srcrefs.py` refuses a quote line that has no text; the footnote marker lines 937 and 938 (`[^3]`, `).`) are therefore not quoted, and the footnote's own text at line 1083 is.

## 6 The seat layer

Seats of P8: a data subject `[subject]` (3 questions) and a controller `[controller]` (5 questions), in the form of PLAN-P1.md section 6.
**There is NEVER a seat for the Board, the Chair, the Commission or a supervisory authority**; a processor has no question of its own (it states the controller's facts).
Almost every fact of layer 1 is a fact about what the Board has done, which no data subject or controller can state, so the seats ask only what a person can state: what kind of entry or decision the Board's two public registers hold (`Art 70(1)(o)`, `Art 70(1)(y)`), whether Article 70(1) names an output of the Board a binding decision pursuant to Article 65 (`Art 70(1)`; JUST TRUE says nothing about who is bound), whether the Board is to make an output of a kind public (`Art 70(3)`: the one fact is the kind of output), and to whom a document was submitted in the work of the Board (`Art 76(2)`).
Every question answers a layer-1 function directly; none restates a rule.
Shared inputs that P8 asks, with the same name and type wherever P8 asks them: `who took the decision` (choice `Art 70(1)(y) who took the decision`) and `the decision is on an issue handled in the consistency mechanism` (BOOLEAN), asked by both seats; a later seat that asks the same fact uses the same name and type.
Mirror cases: `P8-cases-mirror.l4` (12 assertions, 3 groups: the register of decisions, whether Article 70(1) names the output a binding decision, and whether the Board is to make the output public).

## 7 What P8 did not see

Every provision outside lines 850-940 except the single lines of section 4, the footnote text at line 1083, and every recital.
The Board's rules of procedure, Regulation (EC) No 1049/2001 and the Board's own practice are not among the sources and are not encoded.
