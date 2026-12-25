# Legal Profession Act 1966, Part 7, as a process: the Court of Appeal's diagram and the Act

**Seat file added on 25 December 2026.** `iskandar-seat.l4` is an adapter for the solicitor (an advocate and solicitor whose conduct is complained of or referred to the Council; the individual the law is applied to, the required seat) and the complainant (the person who made the complaint, to whom the Act gives the review rights in ss 85(19A), 96 and 97 and on whom it puts duties and liabilities, s 85(17) to (19); a further seat, ENCODING-GUIDE section 2, "More than one seat"): 1 question with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. It has no case file: no existing assertion could be carried over, so its answers are type-checked but not tested. Not asked (10 rules whose inputs or answer a form cannot take): `a complaint is made`, `a conviction`, `a determination the Tribunal may make`, `an authority refers information`, `section 96 covers`, `the Council acts on its own motion`, `the Council imposes`, `the Council refers to the police if`, `the disciplinary process`, `who may apply under section 97`.

Status at 2026-12-15: `draft`.
No lawyer or other domain expert has read either file against the Act or against the judgment.
One blind adversarial review has run, the review of 2026-12-14, of the state whose source files have sha256 prefixes 932acbbc4004 (unstable/iskandar-para35.l4) and a68907cb361d (unstable/part7-act.l4); the same reviewer then checked the fixes twice on the same day and closed every finding; the last change to a rule, to the wording of the reason in fork 29, was checked by the encoding session against that reviewer's own probe. Since then only a comment has changed: on 2026-12-15 the "WHO TAKES EACH STEP" comment in both files was brought up to date when the performer check reached `unstable` (section 8).
The reviewer wrote expectations for nine situations from the Act before opening the files, and compared them with the traces; no independent test file was written, and the `Expected:` comments on the traces are the encoder's own.
Three kinds of claim appear below, and each says which it is.
**Carried** means it comes from the working notes of the session that wrote the two files, and was not re-checked when this folder was assembled.
**Verified on deposit** means the assembling session checked it against the text or by running the command named beside it.
**Noticed on deposit** means the assembling session found it while writing this file, and the `.l4` files do not say it.
The `.l4` files in `unstable/` are the source of truth and are edited there; the main slice is regenerated from them (section 7).
Section 8 says what is left of the comments that were out of date.

## 1. What is encoded and what is not

The folder holds two readings of one process, the disciplinary process that follows a complaint against an advocate and solicitor.
Each reading is a model of what each party may or must do next, run by `#TRACE` scenarios.
Neither file has a function that answers a question about the law for a user, and neither has an `#ASSERT`; the only `DECIDE` functions are guards on a step (fork 7).
A trace's result is `FULFILLED`, or a list of the duties and permissions still open.

- `iskandar-para35.l4` is the flowchart the Court of Appeal drew at [35] of *Iskandar bin Rahmat v Law Society of Singapore* [2021] SGCA 1, box by box, as the Act stood in January 2021.
  The judgment was given on 8 January 2021 and cites the 2009 Revised Edition (verified on deposit, from the judgment's text as LawPlain serves it: decision date 2021-01-08, "Cap 161, 2009 Rev Ed" at [1]).
  No text of the Act as it stood in January 2021 is deposited, so every comparison with the Act in this folder is made against the 2025 text.
- `part7-act.l4` is its twin, read from the Act in force from 17 April 2025 (2020 Revised Edition, informal consolidation, as deposited in `../../registers/source-bundle/LPA1966.txt`, retrieved from Singapore Statutes Online on 2026-10-01).
  It keeps the participant, step and rule names of the first file wherever the two agree.
  It marks every step the diagram lacks `NOT IN THE DIAGRAM` and every step the diagram draws differently `DIFFERS`.
- `unstable/` holds the two files as written, for an `unstable` build.
  The `.l4` files beside this one are the same two files for a `main` build, generated from them (section 7).

Part 7 is ss 81A to 106 of the Act: 36 sections.
The process runs through ss 85 to 98.
The table in section 3 gives every section a disposition.

Not encoded, whatever the section:

- **The amounts of penalties.** The Council's ($10,000, s 88(1)), the Tribunal-route Council's ($20,000, s 94(3)) and the court's ($100,000, s 98(1)) are not in either file.
  A sanction is a name, not a sum.
- **What the court of 3 Judges orders.** `the C3J decides` is a last step with no outcomes.
  The orders in s 98(1) and the court's powers in s 98(8) are not modelled.
- **The remedial measures themselves.** They are prescribed by rules the Council makes under s 97A with the Minister's approval, and those rules are not deposited.
  The files treat an order to comply as one step with a time allowed.
- **Periods.** No period in the Act is a condition in either file, except the time the Council sets for complying with remedial measures (fork 16).
- **Respondents other than an advocate and solicitor** (and, in s 94A only, a lawyer (NP) with a provisional practising certificate): ss 82A, 82B and 83A.
- **Appeals and judicial review beyond the diagram.** The right of appeal to the Court of Appeal from a Judge's decision under s 96, which is what *Iskandar* decided ([3] and [17]), is not encoded, and [18] leaves ss 95 and 97 for a later occasion (verified on deposit).
  Each judicial-review box is an end step with no consequence.
- **The formalities of a complaint** (s 85(1): in writing, a statutory declaration, a statement about other complaints), and the procedure inside each body.
  Both files take a complaint as one that satisfies s 85(1).

## 2. Seats, and the guide's defaults

The encoding is written for two seats.

- **The solicitor**: the advocate and solicitor whose conduct is complained of or referred to the Council.
  This is the individual the law is applied to, the required seat (ENCODING-GUIDE section 2).
- **The complainant**: the person who made the complaint, to whom the Act also gives the review rights in ss 85(19A), 96 and 97.
  This is a further seat, for a party the text puts duties or liabilities on, as ENCODING-GUIDE section 2 ("More than one seat") allows: the complainant must furnish declarations, affidavits, translations and transcripts, may be required to deposit up to $1,000, and can be ordered to pay costs of a frivolous or vexatious complaint (s 85(17) to (19)).

The Council, the Law Society, the Chairman of the Inquiry Panel, the Review Committee, the Inquiry Committee, the Disciplinary Tribunal, a Judge, the High Court, the court of 3 Judges and the Attorney-General are **parties** of the process and not seats.
The guide gives officials no seat, so their steps appear only as what they mean for the solicitor and the complainant.
Each seat appears as the party whose permissions and duties the trace shows: what the solicitor and the complainant may do next is the part of a trace's result that is theirs.

The guide's defaults (section 4), each followed or departed from:

| default | here |
| --- | --- |
| the Act alone, with the instruments that set its numbers or dates | departed from for `iskandar-para35.l4`, which is encoded from a judgment's diagram; `part7-act.l4` follows it. Also departed from: ENCODING-GUIDE section 8, "Encode only from a deposited source". The judgment is cited and linked, and quoted in a few short extracts for identification, but its text is not deposited, and the licence field claims no licence for the extracts (decided by Claude 2026-12-14, pending Meng's review) |
| the actors the text names | followed, with one renaming: the Act's "Chairperson" is `the Chairman of the Inquiry Panel`, the diagram's word (fork 20) |
| a judgment the law hands to someone else, answered conditionally | followed: each body's decision (the direction, the recommendation, the determination, the finding, the order) is a value carried by the step, never decided by the encoding |
| the Act's own definitions worked out from facts, borrowed terms asked as facts | followed in part: "made within 6 years", "by a judge or the Attorney-General", "asks for a Tribunal" and "an offence of fraud or dishonesty disclosed" are given as `BOOLEAN` inputs; the Review Committee's grounds for a dismissal direction (s 85(8)(a)) are not modelled at all, and the direction is a value |
| one case is the text's natural unit | followed: one complaint, one solicitor (*Iskandar*'s complaint was against his trial counsel, six advocates and solicitors; trace 1 has one `the solicitor`) |
| the Act's own terms, each with a plain gloss | partly: terms are the Act's, glosses are in the comments |
| the operative sections in scope, the machinery out | the process is the Society's machinery for the profession and is in scope; the constitution of the Inquiry Panel and the Tribunal is out |

Three further departures from the guide's form, stated so that a reader does not have to find them:

- **No seat-layer module, no `@export`, no `@desc`.** The files are process models run by traces, not questionnaires.
  The website's Interact form has nothing to ask of them.
- **Officials as `PARTY` in the model.** That is how a process with several bodies is drawn; the seats are the two above.
- **No assertions.** ENCODING-GUIDE section 5 asks for "assertions written equal to assertions satisfied" in every case file.
  Here the cases are `#TRACE` scenarios whose expected results are comments, and `check.sh` counts 0 assertions (section 9).

This deposit stands beside `naive-2026-10`, which is untouched and shares no module with it.

## 3. Coverage

The table is Part 7's sections as the Act numbers them.
**Every number and heading below was taken from the section's own body text in `LPA1966.txt` (its "N.—(1)" or "N." line, and the heading just above it).**
The table of contents at the head of Part 7 in that file is misaligned by one line in places and was not used.
The dispositions are those of the `encoding-a-subject` skill, with `inert` read as: states a status, a definition or a limit that no step of the process turns on.
"Encoded" in a row means a step or rule carries it; the last column says what the section has that the files do not.
The sections were read in the Act's text on 2026-12-14 (verified on deposit): ss 85 to 106 in full, and ss 81A to 84 in their opening subsections, enough to see whom each covers and what it orders (for s 83, subsections (3) to (7) as well).

| section | heading | disposition | what the files do, or why not |
| --- | --- | --- | --- |
| 81A | Reference to regulated legal practitioner excludes lawyer (NP) | inert | In Part 7, "regulated legal practitioner" leaves out a lawyer (NP) with a provisional practising certificate. It fixes who `the solicitor` is. Not cited in the files. Section 94A(1B) names that class again and is encoded. |
| 82 | Jurisdiction of Supreme Court over lawyers (NP), solicitors, Judicial Service Officers, Legal Service Officers and PD Officers | inert | Makes them officers of the Supreme Court. No step turns on it. |
| 82A | Disciplinary proceedings against Judicial Service Officers, Legal Service Officers, PD Officers, non-practising solicitors, and lawyers (NP) with no provisional practising certificates | out-of-scope | A separate route for people the rest of Part 7 does not apply to: the Chief Justice's permission, then a Tribunal under s 90 (s 82A(1), (4) to (6)). It has no Council, Review Committee or Inquiry Committee. The solicitor encoded here holds a practising certificate; this is another respondent's process and would be an encoding of its own. |
| 82B | Disciplinary proceedings against regulated non-practitioners | out-of-scope | Another class of respondent (s 82B(1): divestment, a penalty of up to $100,000, censure). |
| 83 | Power to strike off roll of advocates and solicitors, etc. | out-of-scope | The grounds ("due cause", s 83(2)) and the sanctions the court may order (s 83(1)) are the law of what misconduct is, not the process. The files take "cause of sufficient gravity exists" as the Tribunal's determination, an input. `naive-2026-10` encodes s 83(1) and (2) (its `encoding.json`, scope). Not encoded either: s 83(3) (a practice trainee, or a lawyer (NP) with a provisional practising certificate, is under "the same jurisdiction ... under this Part", with modifications), s 83(5) (past conduct) and s 83(6) (a conviction is final and conclusive). |
| 83A | Power to discipline regulated foreign lawyers | out-of-scope | Another class of respondent. |
| 84 | Appointment of Inquiry Panel | out-of-scope | The Chief Justice appoints the Panel, its terms, and its Chairperson and Deputy Chairperson. The files take the Panel as constituted and name its head as a participant (fork 20). |
| 85 | Complaints against regulated legal practitioners | encoded | Both files: (1A) the Council's referral; (6) the Chairman constitutes a Review Committee; (8) its direction, to dismiss or to refer back; (9)(a) the Council dismisses; (10) the Chairman constitutes an Inquiry Committee; (19) and (19A) to (19C) costs for a frivolous or vexatious complaint, as a field of the report, and the complainant's application to a Judge (in `part7-act.l4` the costs review exists only after a complaint: after the Council's own motion or a referral of information there is no costs order, fork 26). `part7-act.l4` adds (2) the Council's own motion, (3) an authority's referral, and (4A) to (4D) the 6-year bar and the court's permission. Not encoded: (1) formalities, (4) deferring or joining complaints, (4E) service, (5) telling the solicitor of the referral, (9)(b) informing the complainant and the solicitor of the dismissal and giving the complainant the Review Committee's reasons, (7) the Review Committee's requests, (8A) extension, (11) to (17B) procedure, translation and transcripts, (18) the deposit of up to $1,000, (20), (21) the offence of a knowingly false complaint. |
| 86 | Inquiry | encoded | The Inquiry Committee's report and its recommendation ((5), (7)), with the costs order and, in `part7-act.l4`, the disclosed offence ((9), with s 87(3)(b)) as fields of the report. The three recommendations are those of [34(b)]; a recommendation to dismiss ((7)(b)(v)) and a finding of no grounds ((5)) are read as `recommends no formal investigation` (fork 5). Not encoded: (1) to (4) periods and extensions, (6) calling the solicitor to answer, (8) an inquiry on the Committee's own motion, (10) the Council's continuing a withdrawn complaint, (11) to (13) powers and the offence of non-compliance. |
| 87 | Council's consideration of report | encoded | (1)(a) to (d) the four determinations; (1A) the referral back and the further report; (2)(a) the limit when a formal investigation is recommended; (4) informing the parties. `part7-act.l4` adds (3)(b), the police referral. Not encoded: (2)(b) as a step of its own (fork 6), (3)(a) a further charge, the periods. |
| 88 | Council's power to give warning, reprimand or order penalty | encoded | In `part7-act.l4`: (1) the Council's sanction, (1A) remedial measures and the failure to comply, (2) s 95 applies to a penalty. In `iskandar-para35.l4` it is the one box "warning, reprimand, remedial measure or penalty". Not encoded: the $10,000 limit, (1B) the cap on the total, (3) notice and a hearing before a sanction, (4) to (6) publication in the Gazette. |
| 89 | Application to appoint Disciplinary Tribunal | encoded | The Council applies to the Chief Justice (step `the Tribunal stage`). Not encoded: (2) deferring matters, (3) adding matters, (4) an additional charge. |
| 90 | Appointment of Disciplinary Tribunal | encoded | Cited at the same step. The Tribunal is taken as appointed once the Council applies. Not encoded: its composition, term, removal, secretary and remuneration. |
| 91 | Proceedings and powers of Disciplinary Tribunal | out-of-scope | Rules for hearings, a split decided by the president's decision, oaths, subpoenas, the Penal Code applied to its members: procedure inside the Tribunal, which changes no one else's next step. |
| 91A | Restriction of judicial review | inert | No judicial review of the Tribunal's acts except under ss 82A, 97 and 98. Not cited. The files draw no judicial review after the Tribunal, which agrees with it and with the last sentence of [34(c)] (verified on deposit). |
| 92 | Complaint made by Judge, etc., or Attorney-General | encoded | In `part7-act.l4` only. Where a Supreme Court Judge, a Judicial Commissioner, a Senior Judge, an International Judge, the Presiding Judge of the Family Justice Courts or the Presiding Judge of the State Courts, or the Attorney-General, refers information to the Society, "every reference in this Part to a person who made the complaint includes a reference to the Attorney-General" (s 92(1)). `How the matter began` has one value for a referral by a judge or the Attorney-General and another for one by the Director of Legal Services or the Institute, and `an authority refers information` takes `by a judge or the Attorney-General` as its first input (whether the referrer is one of s 92(2)'s office holders is that input). In s 97, `who may apply under section 97` and `an order the Judge may make under section 97` put the Attorney-General in the complainant's place after the first kind (fork 3); s 92 is read as not reaching s 96 (fork 23) or the costs review under s 85(19A) (fork 26). Every rule that applies s 92 cites it (`@ref LPA s 92`). Not encoded: the other places where Part 7 says "the person who made the complaint" (ss 96(5) and 97(5), conduct of the proceedings), which the files do not give the Attorney-General (fork 24). |
| 93 | Findings of Disciplinary Tribunal | encoded | (1) the three determinations, with the Tribunal unable to give a warning ((1)(b)(ii) says "reprimanded"). Not encoded: (2) and (2A) costs orders, (2B), (3) the six-month direction, (4) to (6) the report and its publication. |
| 94 | Society to apply to court if cause of sufficient gravity exists | encoded | (1) the Society applies after a finding of cause; (2) no further action after a finding of no cause; (3) and (3A) the Council agrees (and reprimands, penalises or orders remedial measures) or disagrees (and applies); (3A)(b) the failure to comply. Not encoded: (3B) the cap, (4) informing the parties of the Tribunal's determination and the Council's decision, the amounts. |
| 94A | Society to apply to court for cases involving fraud or dishonesty, or under section 33 | encoded | In `part7-act.l4` only (the diagram has no conviction route): (1), (1A), (1B). Not encoded: (2) the wait for an appeal against the conviction, (3). |
| 95 | Provisions as to penalties ordered by Council under section 88(1) or 94(3)(a) | encoded | (1) the solicitor applies to a Judge; (3) the Judge affirms, varies or sets aside. Not encoded: (2) procedure and costs, (4) and (5) payment and recovery. |
| 96 | Procedure for complainant dissatisfied with Council's determination under section 87(1)(a) or (b) | encoded | (1) the complainant applies; (4) the Judge affirms or directs the Society to apply for a Tribunal. Not encoded: (2) and (3) what accompanies the application, (5) the applicant's conduct of the proceedings (fork 11). |
| 97 | Application for review of Disciplinary Tribunal's decision | encoded | (1) the complainant, the solicitor or the Council applies; (4)(b) the Judge's orders; (6) the person directed applies to the C3J (the one-month period is not encoded; after a direction to the Council the Act has "the Society" apply and the files have the Council, fork 12). Not encoded: (2) and (3) service and the record, (4)(b)(iii) costs, (5) the person directed having conduct. |
| 97A | Remedial measures | inert | The Council's power, with the Minister's approval, to make rules prescribing remedial measures and the requirements for complying. Cited at the compliance step; the rules are not deposited. |
| 98 | Application for order that solicitor be struck off roll of advocates and solicitors, etc. | encoded | The application (`apply to the C3J`) and the last step `the C3J decides`. Not encoded: (1) the orders, (2) to (6) service, hearing and setting aside, (8) the court's powers, (9) the Chief Justice and other Judges standing aside. |
| 98A | Provisions as to penalties ordered by court | out-of-scope | A penalty ordered by the court is paid to the Registrar and recovered as a judgment debt: after the process ends. |
| 99 | Drawing up of order | out-of-scope | If the applicant has not drawn up an order within a week the Society may, and later proceedings go as if the Society had applied: post-judgment procedure. |
| 100 | Solicitor's or lawyer (NP)'s application to remove own name | out-of-scope | A separate application, not a step of the complaint process (s 100(5) bars an order while disciplinary action is pending). |
| 101 | Adverse orders to be noted on roll of advocates and solicitors | out-of-scope | The Society tells the Registrar of every adverse order and the Registrar notes it on the roll; remedial measures need not be entered (s 101(3)). An administrative consequence after an order. |
| 102 | Replacement on roll of advocates and solicitors of name of solicitor who has been struck off | out-of-scope | A later application before a court of 3 Judges that includes the Chief Justice, after the process. |
| 102A | Adverse orders to be noted on roll of lawyers (NP) | out-of-scope | As s 101, for lawyers (NP). |
| 102B | Replacement on roll of lawyers (NP) of name of lawyer (NP) who has been struck off | out-of-scope | As s 102, for lawyers (NP). |
| 102C | Applications under sections 102 and 102B may be made and heard at same time | out-of-scope | Joins two applications of the kind above. |
| 103 | Costs | out-of-scope | Subsections (1) and (2) are deleted. Subsections (3) and (4) leave the costs of proceedings under ss 97, 98, 100, 102 and 102B to the Judge or the court. Costs are not modelled; the diagram's two "costs may be ordered" boxes are left out (forks 8 and 9). |
| 104 | Absence of person under inquiry | out-of-scope | An inquiry or proceeding may go on without notice on proof of service if the person does not attend: procedure. |
| 105 | Provisions as to evidence | out-of-scope | The status of English professional publications as evidence, and affidavit evidence before a Tribunal. |
| 106 | No action in absence of bad faith | inert | An immunity of the Attorney-General, the Society, the Council, the committees and the Tribunal. No step turns on it. |

**Counts by disposition (36 rows):** encoded 14 (ss 85, 86, 87, 88, 89, 90, 92, 93, 94, 94A, 95, 96, 97, 98); inert 5 (ss 81A, 82, 91A, 97A, 106); deferred 0; out-of-scope 17 (ss 82A, 82B, 83, 83A, 84, 91, 98A, 99, 100, 101, 102, 102A, 102B, 102C, 103, 104, 105).
No row is deferred.

## 4. Fork register

Every reading taken, the readings not taken, and the text for each.
Where the court or the regulator settled a fork it says so; no fork here is settled by anyone.
Each fork says where it comes from: a comment in a file ("file"), the working notes ("notes"), or a finding of the assembling session ("noticed").
The register is not a ruling on any of them.

**A. Where the diagram and the Act differ (the two files take different readings)**

1. **The solicitor's s 95 route after a sanction without formal investigation** (file, notes).
   Boxes 19 and 31 and [34(b)] give the solicitor the route to a Judge under s 95 where the Council decides the solicitor "should be given a warning, reprimanded or ordered to pay a penalty".
   Section 95(1) opens for a practitioner "ordered to pay a penalty".
   Taken: `iskandar-para35.l4` follows the court (the route is open after any of them); `part7-act.l4` follows s 95(1) (open only where the sanction has a penalty).
   Not taken: the other in each.
2. **The Council's response to a no-cause finding** (file, notes).
   [34(c)]: "The Council may agree or disagree with the course recommended in the first two" determinations.
   Section 94(2) says no further action is needed on a no-cause determination unless the court directs it, and s 94(3) covers only s 93(1)(b).
   Taken: the diagram twin follows [34(c)]; the Act twin follows s 94(2) and (3), so only the three s 97 permissions remain.
   Whether the diagram's lines really join box 22 to boxes 29 and 30 is not clear from the raster, and the judgment itself says elsewhere that "it is unclear whether the Council has the power to disagree" on a no-cause determination ([22(d)(i)(A)]; see fork 28); the diagram twin follows [34(c)] (notes).
3. **Who may apply under ss 96 and 97 when there is no complaint** (file).
   Taken in `part7-act.l4`: after a complaint, the complainant, the solicitor and the Council may apply under s 97.
   After a referral by a judge or the Attorney-General, the Attorney-General takes the complainant's place in s 97 (s 92(1)), and may be directed to apply to the C3J under s 97(4)(b)(i).
   After a referral by the Director of Legal Services or the Institute, or on the Council's own motion, there is no complainant, and only the solicitor and the Council may apply.
   The complainant's s 96 application (fork 23) and judicial review (fork 22) exist only after a complaint; the costs review exists only after a complaint (fork 26).
   Not taken: no Attorney-General in s 97 (a referral has no complainant); the Attorney-General in s 97 after every referral by an authority.
   In `iskandar-para35.l4` every matter has a complainant.
4. **The s 96 scope** (file; the judgment's reading added on deposit).
   Taken: the words of s 96(1)(b), "a warning, reprimanded or ordered to pay a penalty", with the narrow reading they suggest, so that a determination of remedial measures alone gives the complainant no s 96 application.
   Not taken: the wider reading, which *Iskandar* uses when it describes the scheme.
   At [21(b)] it lists "ordered to comply with remedial measures" among the outcomes of s 87(1)(b).
   At [22(b)] it says that after a determination under "ss 87(1)(a) or 87(1)(b)", "under s 96(1), the complainant may apply to a Judge".
   At [34(b)] it says that where the Council does not refer the complaint for a formal investigation "the complainant may apply to a Judge under s 96".
   This is obiter, given in describing the scheme, and does not discuss the list in s 96(1)(b) (verified on deposit against the judgment's text as LawPlain serves it).
   The diagram twin follows the wider reading (box 15, remedial measures included, leads to s 96); the Act twin follows the words of s 96(1)(b).
   The heading's "section 87(1)(a) or (b)" also points to the wider reading.
   Finding 2.

**B. Readings of the diagram's own boxes**

5. **The Inquiry Committee's recommendation has three values** (notes; the folding of dismissal and of the sanctions noticed on deposit).
   [34(b)] lists three.
   Section 86(7)(b)(v) ("that the complaint be dismissed") and s 86(5) (no grounds) are read into `recommends no formal investigation`.
   The sanction a committee recommends under s 86(7)(b)(i) to (iv) is not named: one value, `recommends a sanction without formal investigation`.
   Not taken: separate values for dismissal and for each recommended sanction.
6. **Section 87(2)(b) is not a route of its own** (notes).
   Where the Committee recommends no formal investigation, the Council may if it disagrees ask the Chief Justice to appoint a Tribunal.
   Taken: the Council may determine `formal investigation necessary` whatever the recommendation, so s 87(2)(b) needs no step.
   Not taken: a separate step in which the Council asks the Chief Justice.
7. **Limits on the Council's determination** (file).
   (a) If the Committee recommends a formal investigation, the Council must determine one ([34(b)], s 87(2)(a)).
   (b) After a further report the Council may not refer the matter back again, because s 87(1A)(c) applies only s 87(1)(a) to (c) to it.
   The diagram draws the loop with no limit.
   Taken: a determination outside these limits is not taken as the Council's act, and its duty to determine stays open (traces 3a and 4).
   Not taken: treating it as a breach, or allowing it as the diagram draws (b).
   The guards `a determination the Council may make`, `a determination the Tribunal may make`, `an order the Judge may make under section 97` and `section 96 covers` answer true or false, and a false means "does not count as that body's act", not "the Act forbids it".
   No function in either file answers `JUST FALSE`, `NOTHING` or `REFUSE`, so the corpus rulings on those and the `2026S1bC` marker do not apply (verified on deposit by search: none of those words, and no `#ASSERT`, `@export` or `@desc`, is in either file).
8. **The costs order is a field of the report, not a box** (file).
   Box 9 is a part of `the Inquiry Committee reports` (`costs ordered against the complainant`), and the complainant's s 85(19A) application runs beside the Council's determination.
   Not taken: a step of its own that must come first.
9. **The Tribunal's costs orders are not encoded** (file).
   The two "costs may be ordered" boxes (23 and 25) are left out because, in the file's words, a costs order "changes nothing about who may act next, since s 97(1) is open on the first two determinations anyway".
   Not taken: encoding s 93(2) and (2A) costs orders and the review of them that s 97(1) mentions.
10. **Section 97 applications are independent** (file).
    The complainant, the solicitor and the Council each have their own permission and each application gets its own Judge, though in practice they would probably be heard together.
    Not taken: one hearing for all applicants.
    A set-aside under s 97 does not undo an earlier penalty (trace 4: the solicitor's s 95 permission on it stays open).
11. **One box for the Tribunal application, and conduct of proceedings** (file).
    Box 20 is reached after the Council's determination (s 89(1): the Council applies) and after a s 96 order (s 96(4)(b): the Society applies).
    Taken: `the Tribunal stage`, with the Council as the applicant, for both.
    Not taken: a Society step; the applicant's conduct of the proceedings under ss 96(5) and 97(5), which the files do not model.
12. **The direction under s 97(4)(b)(i) goes only to the complainant or the Council** (file).
    A direction to anyone else is not taken as the Judge's act (trace 8).
    In `part7-act.l4` the complainant counts only where there is one, and the Attorney-General after a referral by a judge or the Attorney-General.
    Section 97(6) says "that person or the Society (as the case may be)" must then apply within a month; the files have the Council apply, as in fork 11, where the Act has the Society.
13. **A rehearing is one value** (noticed).
    `set aside the determination and direct a rehearing` goes back to the Tribunal box.
    Section 97(4)(b)(ii) gives two orders: the Tribunal rehears, or the Society applies to the Chief Justice for another Tribunal.
    The second has its own application and is not a separate step here.
    The Act sets no limit on the rounds, and the encoding sets none.
14. **A Judge's s 97 order may leave the determination standing** (file).
    The diagram names two orders that move the matter on: a direction to apply to the C3J, and a set-aside with a rehearing.
    Section 97(4)(b) lets the Judge "make such orders as the Judge thinks fit, including" those, so `leave the determination standing` is a third value and ends that branch.
    Not taken: only the two orders the diagram draws.
    The court's "better view" at [22(d)(i)(D)] is that a Judge may advance the matter to the C3J, have the same Tribunal rehear it, or have a different Tribunal established, because it would "run contrary to the entire scheme of Part VII" for a Judge to "substitute the findings of a Disciplinary Tribunal".
    That excludes a Judge substituting the Tribunal's findings; it does not say that a Judge may not decline to disturb the determination, which is how the files read the third value, `leave the determination standing`.
    At [12] the court itself describes "the decision of a judge pursuant to s 97 of the LPA to affirm the Disciplinary Tribunal's determination", which is that third value.
    The files keep the Act's wider words.
15. **The Council informs the parties before the remedies run** (file).
    Section 87(4) has the Council inform the solicitor and the complainant within 14 days, and s 96(1) counts 14 days "of being notified of the determination".
    Taken: the notice is a step the Council must take (`inform the complainant and the solicitor`) and the s 96 and s 95 permissions follow it; in `part7-act.l4` the Council's own sanction follows it too, so the Council imposes only after informing.
    Not taken: imposing first or at the same time; the 14-day period; the separate notice and hearing before a sanction that s 88(3) requires, which is not encoded.

**C. Readings in `part7-act.l4`**

16. **Deadlines** (file, notes).
    No period in the Act is encoded, in either file.
    The reason, from the judgment ([9]): the Judge held that the Inquiry Committee's one-day delay "did not occasion any prejudice" and "did not invalidate the report", which is one late report held valid for want of prejudice and not a rule for every late act; and whether a party's late application can be heard is not in the diagram.
    The exception is the time the Council sets for complying with remedial measures (ss 88(1A)(b), 94(3A)(b)): `WITHIN days`, and missing it is the condition for a further sanction.
    The periods are listed in a comment in `iskandar-para35.l4`, read from the 2025 text; whether they were the same in January 2021 is inferred from the amendment markers and not checked against a 2021 text (the comment says so).
    Not taken: periods as conditions, with a breach.
17. **A sanction is one of seven** (file).
    `Sanction` has seven values (a penalty, a reprimand, a warning, remedial measures, and remedial measures with each of the other three), where the diagram has one box, so that s 95 attaches to a penalty only and s 96 covers all but remedial measures alone.
    The Tribunal cannot give a warning (s 93(1)(b)(ii) says "reprimanded").
    Costs and their review are left out (fork 9).
18. **Remedial measures: may after the Council, must after a Tribunal** (file; the second half noticed).
    After the Council's own determination the Council "may" sanction a failure to comply in time (s 88(1A)(b)); after a Tribunal it "must, if the determination so provides" (s 94(3A)(b)).
    Taken: a duty in the second case, whatever the determination says; `then a duty` is `TRUE` after a Tribunal.
    Not taken: an input for whether the Tribunal's determination provides for it.
    The content of the measures is opaque (s 97A rules not deposited), and the number of days is a field of the order.
19. **How a matter begins** (file).
    The 6-year clock (from the conduct or, for fraud, from its discovery) is a `BOOLEAN`, not computed from dates.
    Out of time, the Council may apply for the court's permission, the High Court must decide, and the Council may then refer (s 85(4C): "may, with the permission of the court").
    "The court" is read as `the High Court` and "a Judge" as `a Judge`, which agrees with s 2(1) (verified on deposit: "court" is the General Division of the High Court or a Judge sitting in open court in it; "Judge" is a Judge sitting in chambers in it).
    The Council's own motion is a `may` (s 85(2)), with its own bar (s 85(4B), (4C)(b)).
    A referral by an authority that asks for a Tribunal goes straight to the Council's application (s 85(3)(b)), with no committee.
    An offence of fraud or dishonesty disclosed by the report is a `BOOLEAN` field of the report, and the Council must then refer the matter to the police (s 87(3)(b)); that duty runs beside the determination, and a conviction that follows starts `a conviction`.
    A conviction goes straight to the C3J (s 94A): the Society must apply for fraud or dishonesty, or if the convicted person is a lawyer (NP) with a provisional practising certificate; for an offence under s 33 of an advocate and solicitor the Society may apply, or the Attorney-General may ask it to and then it must (an either-or, `ROR`).
    Not taken: the Attorney-General's request as a `BOOLEAN` input.

**D. Names and classes (noticed on deposit)**

20. **`the Chairman of the Inquiry Panel`** is the diagram's word.
    The Act says "Chairperson", and ss 85(6), (8A) and (10) let the Deputy Chairperson act in the same way.
    One participant stands for both.
21. **Who `the solicitor` is.**
    `part7-act.l4` says `the solicitor` stands for the Act's "regulated legal practitioner" in the case the file follows, an advocate and solicitor, and that s 2(1) defines the term more widely.
    That is so: s 2(1) gives it a wider meaning, an advocate and solicitor, a regulated foreign lawyer or, "except as otherwise expressly provided", a lawyer (NP) with a provisional practising certificate (verified on deposit); s 81A takes the last out for Part 7, and s 83(3) puts practice trainees and those lawyers (NP) under "the same jurisdiction ... under this Part", with modifications.
    The files model an advocate and solicitor, and, in s 94A(1B) only, a lawyer (NP) with a provisional practising certificate.
22. **A dismissal by the Review Committee gives the complainant leave to apply for judicial review** (file, [34(a)]) **and so does the Council's determination, for the complainant and for the solicitor** ([34(b)]).
    No section of Part 7 gives these; s 91A restricts judicial review of the Tribunal only.
    `part7-act.l4` keeps them, because the judgment draws them, and cites them to `@ref Iskandar [2021] SGCA 1` and, for the decision reviewed, to s 85 (the direction, s 85(8)) or ss 87 and 88 (the determination), with a comment that judicial review is the High Court's general jurisdiction and not in Part 7 (decided by Claude 2026-12-14, pending Meng's review).
    The period for leave is in the Rules of Court and was not looked up.
    The solicitor's is offered only after a sanction, never after "no formal investigation necessary" (in both files), although [34(b)] says only that "a complainant or solicitor" may seek it "concurrently" with the s 96 application.
    Not taken: leaving them out of the Act twin because the Act does not mention them; offering the solicitor's after every Council determination.

**E. Readings of s 92 in `part7-act.l4`**

23. **Section 92 does not reach s 96** (file).
    Section 92(1) makes the Attorney-General "a person who made the complaint" in "every reference in this Part to a person who made the complaint".
    Sections 97(1) and 97(4)(b)(i) use those words.
    Section 96(1) says "Where a person has made a complaint to the Society", and the file reads s 92 as not reaching it, so a referral gets no s 96 application, whoever referred.
    Not taken: s 92 reaches s 96, so that the Attorney-General may apply to a Judge under s 96 after a referral by a judge or the Attorney-General, where the Council determines that no formal investigation is necessary or imposes a warning, reprimand or penalty.
    Fork 26 keeps s 92 away from the costs review in the same way, on a different ground.
24. **The Attorney-General takes the complainant's place in s 97 and nowhere else** (noticed).
    The files put the Attorney-General in the complainant's place in the s 97 application and the s 97(4)(b)(i) direction (trace K).
    They do not give the Attorney-General the other things Part 7 says of "the person who made the complaint" or "the complainant": the s 96 application (fork 23), the costs review under s 85(19A) (fork 26), the conduct of proceedings under ss 96(5) and 97(5), the duties in s 85(17) and (18), and the judicial-review steps, which come from [34] and not from a section of Part 7.
    Not taken: the Attorney-General in each of them.
25. **Section 92(1) says "includes"** (noticed; decided by Claude 2026-12-14, pending Meng's review).
    Section 92(1) (l.12365-12366 of `LPA1966.txt`): "every reference in this Part to a person who made the complaint includes a reference to the Attorney-General".
    Taken: the Attorney-General takes the place of the complainant after a referral by a judge or the Attorney-General, and the referring judge has none (the files have no participant for a referring judge).
    Not taken: "includes" adds the Attorney-General to the referring office holder, who might then have standing under s 97(1) and might be directed under s 97(4)(b)(i).
    Section 98(9) (l.12996-12999) contemplates a referring judge's connection with the s 98 application, by keeping that judge off the court of 3 Judges.
26. **No costs order and no costs review after a referral of information** (decided by Claude 2026-12-14, pending Meng's review).
    Section 85 keeps "complaint" and "information" apart: s 85(3) has the office holders and the Attorney-General refer "any information"; ss 85(5), (6) and (10) say "any complaint or information"; s 85(8)(a) lets the Review Committee dismiss where "the complaint or information is frivolous, vexatious, misconceived or lacking in substance".
    Section 85(19) applies only "Where the complaint is found to be frivolous or vexatious" and orders "the complainant" to pay, and s 85(19A) gives "the complainant" the review (l.11726-11763).
    Taken in `part7-act.l4`: the costs review exists only after a complaint (trace P).
    On the Council's own motion and after any referral of information, by a judge or the Attorney-General or by the Director of Legal Services or the Institute, there is no costs order and no review, and a costs order the report records is not taken as made against anyone (traces N and O).
    Not taken: s 92(1) reaches "the complainant" in s 85(19A), so that after a referral by a judge or the Attorney-General the Attorney-General may review a costs order; and a costs-review permission for the complainant whatever the start.
    Fork 23 keeps s 92 away from s 96(1) because the words there ("Where a person has made a complaint to the Society") differ from s 92's; this fork keeps it away from s 85(19) and (19A) because they apply only to "the complaint", and a referral is "information" (s 85(3)).
    Neither extends s 92 beyond the phrase it uses, which ss 97(1) and 97(4)(b)(i) repeat exactly.

**F. Other readings added on deposit**

27. **Section 87(2)(a): may the Council refer a report back when a formal investigation is recommended?** (noticed; decided by Claude 2026-12-14, pending Meng's review).
    Taken in both files: a recommendation of a formal investigation binds the Council from the first report, so that a referral back after it does not count and the Council's duty to determine stays open (trace 3a; [34(b)]: "the Council is obliged to act accordingly"; [22]: a determination to advance the complaint "must be given effect", citing s 87(2)(a) for the Inquiry Committee).
    Not taken: s 87(2) opens "If the Inquiry Committee in its report, read with any response or further report submitted under subsection (1A)(b), recommends" (l.12027-12028), which contemplates a referral back under s 87(1)(d) before the recommendation binds, so that (2)(a) bites on the report read with the further report.
    The judgment supports the encoding's reading; for the Act twin the words leave it open.
28. **The diagram twin's s 97 step takes box 28 as it names the three parties** (decided by Claude 2026-12-14, pending Meng's review).
    `iskandar-para35.l4` opens the complainant's, the solicitor's and the Council's s 97 permissions as soon as the Tribunal determines, beside the Council's response.
    The judgment points both ways, and the file follows box 28.
    For the file: [25] says that on a determination short of cause the solicitor "may seek relief under s 97(1)" as well as under s 95(1), and that the Council's recourse under s 97(1) "overlaps substantially" with its own powers, so the avenues run side by side with the Council's response.
    The court sets out a puzzle and resolves it.
    [22(c)] says the complainant, the solicitor or the Council "may apply to a Judge" under s 97(1) and that s 97 "seemingly applies at a stage before the Council has come to a determination", adding that it will "analyse this further below".
    [33] repeats the point ("even before the Council has come to a determination") as its premise, then says "To make sense of this" it must return to the architecture of the provisions, and concludes for the complainant that the recourse "will be triggered after the Council has made its decision under s 94".
    Against the file: [34(c)] has the complainant apply "where the Council agrees" and the Council under s 97 "if it does not agree"; [22(d)(i)(C)] says that on a no-cause determination "the solicitor would not be the one making any application"; [22(d)(ii)] says that on a determination under s 93(1)(b) the Council would not "need to bring an application under s 97(1)".
    [22(d)(i)(A)] says of a no-cause determination "it is unclear whether the Council has the power to disagree", where the file makes the Council's response a duty.
    The judgment is in tension with itself, which this register records and does not resolve.
    The header says that where the diagram's arrows are ambiguous the step follows [34]; here it follows box 28.
    Whether box 28 is drawn unconditionally is a question about the image, which the assembling session could not see.
    Not taken: the sequence in which the Council's response comes first and s 97 follows.
29. **After a set-aside under s 97(4)(b)(ii), the Council's duty to respond and the other s 97 permissions stay open** (decided by Claude 2026-12-14, pending Meng's review).
    Both files run the Council's duty to respond to the Tribunal beside the s 97 permissions (`RAND`).
    A Judge's set-aside under s 97(4)(b)(ii) (l.12779-12787) does not discharge the duty, or the unused s 97 permissions of the other parties on the same determination.
    The Act gives them nothing to act on: ss 94(3) and (3A) run on "the determination of the Disciplinary Tribunal" (l.12493-12535), and that determination has been set aside.
    Trace M (`part7-act.l4`) shows it: after a set-aside, a rehearing, a finding of cause and the C3J's decision, the result still lists the Council's duty to respond and the complainant's and the Council's s 97 permissions.
    The open "disagrees and applies to the C3J" branch would begin a second s 98 application after the C3J has decided.
    Taken: not restructured.
    The reason is not that L4 cannot discharge the duty.
    An `ROR` can: the reviewer's first probe (`ror/ror-probe.l4`, a scratch file, not deposited) writes the s 97 branch once under each side of an `ROR`, for one applicant (on the left under the Council's response, on the right as the side itself, with the Council's response required again if the Judge leaves the determination standing), and on a set-aside the result is FULFILLED on a dev build and on main builds 98 and 115.
    But an `ROR` ends as soon as either side is fulfilled, and drops whatever is still pending on the other side.
    The reviewer's second probe (`ror3/ror-first-act.l4`, not deposited) takes the Council's response and the s 97 application as the two sides and gives the same results on a dev build and on main 98, 112 and 115: both sides stay open while either acts, and once the Council's side is completed the result is FULFILLED, with the Judge's pending duty to decide the solicitor's application dropped.
    So the Council's response and the s 97 applications written as an `ROR` would end the matter when either side finished, dropping a pending s 97 application and the Judge's duty to decide it, or the Council's pending response, where the Act keeps both alive (the court calls the arrangement anomalous and overlapping, [25] and [33]).
    The deposit has three applicants and a rehearing loop, and `twin.py` would have to carry an `ROR` through its `EVERY` rewrite, so a restructuring on the first probe's lines is not a patch.
    Not taken: that restructuring.
    A candidate L4 feature: a duty that ends on one particular later event, here a set-aside under s 97(4)(b)(ii), which `ROR` does not give, because an `ROR` ends on either side's completion and drops what is pending on the other side.
    The limit is recorded in a comment at each rule in both files and here.
    The same limit is in `iskandar-para35.l4`, with a comment at each rule; its trace 4 has the Council respond before the set-aside, so no trace of that file shows it, and trace M is the one that does.

## 5. Findings: what the Act turns out to say

1. **The diagram against the Act, in four places** (verified on deposit against the Act's text; a fifth, that the complainant's remedies exist only where there is a complainant, is fork 3).
   - The solicitor's s 95 route after a warning or reprimand: [34(b)] and the diagram give it; s 95(1) says "ordered to pay a penalty" (fork 1).
   - A no-cause finding: [34(c)] has the Council agree or disagree; s 94(2) says no further action unless the court directs it (fork 2).
   - Remedial measures alone give the complainant no s 96 application (finding 2).
   - The loop from the Council's referral back to the Inquiry Committee has no limit in the diagram; s 87(1A)(c) allows it once (fork 7).

   What the Act has and the diagram does not: the Council's own motion (s 85(2)); a referral by a judge, the Attorney-General, the Director of Legal Services or the Institute, which can go straight to a Tribunal (s 85(3)(b)); the 6-year bar and the court's permission (s 85(4A) to (4D)); the police referral (s 87(3)(b)); the Council's sanction under s 88(1) and remedial measures with a time the Council sets (s 88(1A)); a conviction, straight to the C3J (s 94A); and a Judge's power under s 97(4)(b) to leave a determination standing.

2. **Section 96 and remedial measures** (verified on deposit against `LPA1966.txt` and the judgment; the words of s 96(1)(b) and the court's description of the scheme point different ways, and Hansard does not explain the difference).
   Section 96(1) gives a complainant an application to a Judge where the Council has determined under s 87(1) "(a) that a formal investigation is not necessary; or (b) that no sufficient cause for a formal investigation exists but that the regulated legal practitioner concerned should be given a warning, reprimanded or ordered to pay a penalty".
   Remedial measures (s 87(1)(b)(iii) and, with a sanction, (iv)) are not in the list.
   So where the Council orders remedial measures alone, the text of s 96(1) gives the complainant no application, although the heading ("determination under section 87(1)(a) or (b)") would cover it.
   The 2018 amendment marker (22/2018, Act 22 of 2018) is on s 87(1) and ss 88(1A), 94(3A) and 97A; s 96(1) carries only [8/2011; 40/2014].
   That is consistent with the list in s 96(1)(b) not having been updated when remedial measures were added.
   It is a candidate drafting gap, not a finding that anyone meant to exclude them.
   *Iskandar* reads s 96 the wider way, in passing.
   At [21(b)] it lists "ordered to comply with remedial measures" among the outcomes of s 87(1)(b).
   At [22(b)] it says that after a determination under "ss 87(1)(a) or 87(1)(b)", "under s 96(1), the complainant may apply to a Judge".
   At [34(b)] it says that where the Council does not refer the complaint for a formal investigation "the complainant may apply to a Judge under s 96".
   That is obiter, given while describing the scheme, and does not discuss the list in s 96(1)(b); the diagram twin follows it and the Act twin takes the words (fork 4).
   It is the court's working description of the scheme, in the judgment the other file encodes.
   Hansard, searched by the session that wrote the files and re-read in part on deposit:
   - 20 March 2018, second reading of the Legal Profession (Amendment) Bill: LawPlain speeches 2018-03-20-060 to -065, all six re-read in full on deposit.
     They describe remedial measures as rehabilitative and not punitive (-060, -063, -065), imposed "in addition to, or in lieu of" a warning, reprimand or penalty (-060, -065), and (in -065) not entered against the lawyer's name on the roll.
     None of the six mentions s 96 or a complainant's application to a Judge.
     The Part 7 sections they name are ss 87, 88, 94(3A), 95 and 97A.
   - 2 February 2021, written answer (LawPlain 2021-02-02-120, re-read on deposit), topic "Review of Legal Profession Act to Clarify Jurisdiction of The Courts and Routes of Reviews and Appeals": the Minister for Law said the Ministry "has noted the remarks of the Court of Appeal, and will study the issue and consult the relevant stakeholders".
   - 7 November 2023, second reading of a Legal Profession (Amendment) Bill (LawPlain 2023-11-07-062, re-read in full on deposit): the Ministry is "currently conducting a broader review of the Act's disciplinary proceedings framework as a whole"; the speech does not mention s 96 or the complainant's route.
   - The debates on the 2022 amendments were searched by the session that wrote the files and are not re-read here (carried); they were found not to mention it, and the pages were read only in part verbatim.
   - Whether any case discusses the list in s 96(1)(b) has not been checked on deposit.

   Status: the words and the court's description differ, and no explanation was found.
3. **Section 92 and the person who made the complaint** (verified against `LPA1966.txt`; the readings are forks 3 and 23 to 26).
   Section 92(1) says that where a judge named in s 92(2) or the Attorney-General refers information to the Society, "every reference in this Part to a person who made the complaint includes a reference to the Attorney-General".
   Sections 97(1) and 97(4)(b)(i) use that phrase, so on their words s 92 reaches them: after such a referral the Attorney-General may apply under s 97 and may be directed to apply to the C3J (ss 97(5) and (6) give that person the conduct and the one-month period).
   Section 96(1) is worded "Where a person has made a complaint to the Society", so whether s 92 reaches s 96 is a reading (fork 23).
   For a referral by the Director of Legal Services or the Institute, and for the Council's own motion, s 92 does not apply.
   `part7-act.l4` encodes these readings, and traces K and L pin them (section 9); traces N, O and P pin the costs-review reading (fork 26).
4. **January 2021 and now** (notes; markers re-read on deposit).
   Among the markers examined on ss 85 to 98A, none after January 2021 sits on a line that changes who acts next for an advocate and solicitor; the content of the deleted s 98(10), and of the Act 25 of 2021 lines not examined, is not in the deposited materials, so this is a reading of the markers and not a finding that nothing changed.
   The markers on those sections after that date sit on:
   - Act 25 of 2021 (from 1 April 2022): procedural lines in ss 85, 91, 93, 95, 96, 97 and 98: those I could place in context are an originating application (ss 85(4D)(a), 85(19B)(a), 95(2), 96(2), 97(2)(a)) and the Registrar's assessment of costs (ss 85(19)(a)(ii), 93(2) and (2A)); the others were not examined; and the deletion of s 98(10), at l.13019 of `LPA1966.txt`: "(10) [Deleted by Act 25 of 2021 wef 01/04/2022]";
   - Act 33 of 2021 (from 14 January 2022): the lines that say who sits on a Review or Inquiry Committee, ss 85(6)(b)(i) and 85(10)(d), and ss 94A(3) and 98A;
   - Act 23 of 2022 (from 1 December 2022): ss 94A(3) and 98A;
   - Act 37 of 2023 (from 17 April 2025): s 94A(1B) and (2), s 98 and s 98A; and from 17 July 2024, s 98(1)(a)(i) and a marker at l.13021, the line after the deletion of s 98(10), which I cannot place (it is not the deletion's marker: the deletion is by Act 25 of 2021).

   The only new branch of the flow is s 94A(1B), for a lawyer (NP) with a provisional practising certificate, a class that did not exist in January 2021.
   What the other Acts changed is read from where their markers sit and from the words around them, not from the amending Acts, and no 2021 text of the Act is deposited.
   The deleted s 98(10) is a candidate for whoever checks this against a January 2021 text: its content is not in the deposited materials.
   `LPA1966.meta.json` lists SSO historical versions including `20210102`, which by the dates in that list would be the version in force on 8 January 2021, so the text that open question 11 asks for appears to exist; the assembling session made no request to SSO.
   The headers of both files give these lists (section 8).
5. **The box-by-box table** (carried from the working notes; the diagram is an image that the text of the judgment as LawPlain serves it does not carry, so this table was not re-checked against page 29; [34] was, and the rule names were checked to exist in `iskandar-para35.l4`).
   The diagram has 32 boxes, read top to bottom.

   | # | box on page 29 | rule in `iskandar-para35.l4` | how |
   | --- | --- | --- | --- |
   | 1 | Complaint made to the Law Society | `the disciplinary process` | the start of the rule |
   | 2 | Council refers complaint to Chairman | `the disciplinary process` | the Council must |
   | 3 | Chairman constitutes Review Committee | `the Review Committee stage` | the Chairman must |
   | 4 | Review Committee refers matter back to Chairman | `the Review Committee stage` | `give a direction`, one of two values |
   | 5 | Review Committee directs Council to dismiss matter | same | the other value |
   | 6 | Council dismisses matter | `after the Review Committee's direction` | the Council must |
   | 7 | Complainant may apply to the High Court for leave (after dismissal) | `the complainant may seek judicial review` | may; the diagram ends there |
   | 8 | Chairman constitutes Inquiry Committee | `after the Review Committee's direction` | the Chairman must |
   | 9 | Inquiry Committee may order costs if frivolous or vexatious | `the Inquiry Committee reports` | a field of the report, not its own step (fork 8) |
   | 10 | Complainant may apply to a Judge under s 85(19A) | `the complainant may challenge costs` | may, then a Judge must; runs beside the Council's determination |
   | 11 | Inquiry Committee reports findings and recommendations to Council | `the Inquiry Committee reports` | must, carrying the recommendation |
   | 12 | Council makes one of the following determinations | `the Council determines` | must, with two limits (fork 7) |
   | 13 | Matter is referred back to Inquiry Committee | `after the Council's determination` | back to box 11, as a further report |
   | 14 | No formal investigation necessary | same | then boxes 17 and 18, at once |
   | 15 | No formal investigation ... but warning, reprimand, remedial measure or penalty | same | then boxes 17, 19 and 18 (complainant and solicitor), at once |
   | 16 | Formal investigation necessary | same | then box 20 |
   | 17 | Complainant may apply to a Judge under s 96(1) | `the complainant may apply under section 96` | may, then a Judge must affirm or direct a Tribunal |
   | 18 | Complainant may apply to the High Court for leave (after the Council) | `the complainant may seek judicial review`, `the solicitor may seek judicial review` | the solicitor's from [34(b)], "a complainant or solicitor" |
   | 19 | Solicitor may apply to a Judge under s 95(1) (after the Council) | `the solicitor may apply under section 95` | may, then a Judge must |
   | 20 | Council applies for appointment of Disciplinary Tribunal | `the Tribunal stage` | the Council must; also reached from box 17 (fork 11) |
   | 21 | Disciplinary Tribunal records its findings and makes one of the following determinations | `the Tribunal hears the matter` | must, one of three values |
   | 22 | No cause of sufficient gravity | `after the Tribunal's determination` | then boxes 29 and 30 and 28, at once |
   | 23 | Costs may be ordered (under 22) | not encoded | fork 9 |
   | 24 | No cause ... but reprimand or penalty | `after the Tribunal's determination` | then boxes 29 and 30 and 28, at once |
   | 25 | Costs may be ordered (under 24) | not encoded | fork 9 |
   | 26 | Cause of sufficient gravity | `after the Tribunal's determination` | then box 27 only |
   | 27 | Law Society applies to C3J | same | the Law Society must, then box 32 |
   | 28 | Complainant, solicitor or Council may apply to a Judge under s 97(1) | `anyone aggrieved may apply under section 97` | each of the three may; each application gets a Judge (fork 10) |
   | 29 | Council agrees and imposes penalty | `after the Council's response` | on box 24: must impose, then box 31; on box 22: nothing to impose |
   | 30 | Council disagrees and applies to C3J | same | then box 32 |
   | 31 | Solicitor may apply to a Judge under s 95(1) (after the Tribunal) | `the solicitor may apply under section 95` | the same rule as box 19 |
   | 32 | C3J has full power to set aside ... | `the C3J decides` | must; the diagram ends here |

   Not in the diagram, added to the diagram twin: the Council informing the parties (s 87(4)), because s 96(1) counts from "being notified"; the limits on box 12; a Judge under s 97 leaving the determination standing (s 97(4)(b), "such orders as the Judge thinks fit"); and the Judge directing only the complainant or the Council to apply to the C3J (s 97(4)(b)(i)).

6. **A penalty for failing to comply with remedial measures has no s 95 route and is not gazetted, by the words** (verified on deposit against `LPA1966.txt`; a candidate drafting gap of the kind in finding 2; no explanation sought).
   Sections 88(1A)(b)(iii) (up to $10,000, l.12100-12101) and 94(3A)(b)(ii) (up to $20,000, l.12534-12535) let the Council penalise a failure to comply.
   Section 95(1) opens only for a penalty ordered "by the Council under section 88(1) or 94(3)(a)" (l.12631-12633), and s 88(2) applies s 95 only to a penalty "under subsection (1)" (l.12117-12118).
   Section 88(4) has the Gazette notice only for an order or a reprimand under s 88(1) or s 94(3)(a) (l.12128-12141).
   Subsections 88(1A) and 94(3A) carry [22/2018] (l.12103 and l.12537); s 95(1) carries only [8/2011; 40/2014] (l.12635).
   The files agree with the words: `sanction the failure to comply` is a last step, with no s 95 permission after it.
7. **Section 88(6) stays publication only while an application under s 97(1) is pending** (verified on deposit against `LPA1966.txt`; a candidate slip; no explanation sought).
   Section 88(6) (l.12155-12158) says that where "an application is made to a Judge by any person under section 97(1)", the Council must not publish the notice under s 88(4) until the application has been disposed of.
   Section 97(1) is the review of a Tribunal determination.
   A complainant's challenge to a Council reprimand or penalty under s 88(1) is under s 96, so by the words an application under s 96 does not stay publication of a Council reprimand.
   Whether that is a slip for s 96(1), or deliberate because s 88(4) also covers s 94(3)(a) orders, which the Tribunal route reaches, is a question for an expert (open question 14).
   Publication is not encoded, so no trace turns on it.

## 6. The case

Citation: *Iskandar bin Rahmat v Law Society of Singapore* [2021] SGCA 1, Civil Appeal No 9 of 2020 (Summons No 44 of 2020), decided 8 January 2021 by Sundaresh Menon CJ, Andrew Phang Boon Leong JCA, Judith Prakash JCA, Steven Chong JCA and Quentin Loh JAD.
Link: https://www.elitigation.sg/gd/s/2021_SGCA_1 (the URL LawPlain gives for it; not opened by the assembling session).
**The judgment is cited and linked and its text is not deposited.** The files and this file quote it in fragments of about a sentence or less, each with its paragraph number, and the diagram's box labels one box at a time (at [35], shortened where they run long); the rest is paraphrased.
No licence is claimed for any of the fragments, and the judgment's own terms of use were not looked up, so they are undetermined (ENCODING-GUIDE section 8 allows encoding only from a deposited source: this is a departure from it, decided by Claude 2026-12-14, pending Meng's review).

What trace 1 uses (verified on deposit against the judgment's text at [4] to [9], as LawPlain serves it):

| date | event | in the judgment |
| --- | --- | --- |
| 14 February 2018 | the complainant writes to the Law Society, against his trial counsel | [6] |
| 3 August 2018 | the Inquiry Committee is appointed | [6] |
| 7 February 2019 | the Committee's report: no formal investigation, and the complaint be dismissed | [7] |
| 20 March 2019 | the Law Society's letter: the Council determined that no formal investigation was necessary | [7] |
| 7 June 2019 | the s 96 application (HC/OS 716/2019) | [8] |
| 10 October 2019 | the Judge dismisses it | [9] |

The Council's determination is not dated in the judgment; trace 1 puts it on the day of the letter.
The referral to the Chairman (1 June 2018), the constitution of the Review Committee (15 June 2018) and its direction (13 July 2018) are not in the judgment, and their dates are made up; they only put the events in order, since no deadline is encoded.
Trace 1 ends with the complainant's judicial-review permission still open, because he never used it and no period is encoded.
Trace A of `part7-act.l4` repeats these events under the Act.
The complaint was against six advocates and solicitors, his trial counsel ([4]); the trace has one `the solicitor`.

What the court decided, in one sentence: that an appeal lies to the Court of Appeal from a Judge's decision under s 96, and that *Law Society of Singapore v Top Ten Entertainment Pte Ltd* [2011] 2 SLR 1279 was wrongly decided on that point ([3]).
The diagram at [35] reflects the court's summary of the process at [34], which it gives before turning to the jurisdiction question ([36]).
What happened in the case after that, and any later authority, was not examined.

## 7. The universal binary

The deposit holds the same two encodings twice, in two dialects, the way a universal binary holds one program for two processors.

- **Why two slices.** Commons wants encodings a `main` build can read: Legalese Cloud runs `main` releases, and an encoding only an `unstable` build accepts cannot be deployed there (ENCODING-GUIDE section 1).
  The two files as written use two things that `main` builds 112 and 115 reject (verified on deposit, 2026-12-14).
  Run on either build, each file in `unstable/` stops at its `EVERY applicant IN ...` line with `parse/unexpected-IN`.
  A `#TRACE` time written as a date, tried on a copy of the main slice with one start time put back as `AT (YMD 2018 2 14)`, gives `check/type-mismatch` on both builds: the timestamp "is expected to be of type NUMBER".
  So the files as written are kept as the source, in `unstable/`, and the `main` slice is derived from them.
- **What `twin.py` changes: exactly two things.**
  1. An `EVERY x IN xs MAY act x UPON EACH HENCE body` rule becomes a rule that recurses down the list, one `PARTY x MAY act ... PROVIDED ...` for each member, joined with `RAND`, which is what `UPON EACH` means.
     `main` reads a bare name in an action as a fresh pattern variable, so the member is pinned with `PROVIDED`.
  2. The times in a `#TRACE` become numbers: `main` takes a number, not a date.
     Every `AT (YMD y m d)` becomes the number of days from that trace's own start date, with the date kept in a comment.
  Everything else is copied byte for byte, except the GENERATED comment written at the top of each file.
  The script stops with an error on any `EVERY` it does not recognise.
  It rewrote one `EVERY` rule in each file.
- **Never edit the `main` slice by hand.** Change the file in `unstable/` and regenerate.
- **To regenerate and prove it is current**, from this folder:

  ```
  d=$(mktemp -d) && python3 -I twin.py unstable "$d" iskandar-para35.l4 part7-act.l4 \
    && diff "$d/iskandar-para35.l4" iskandar-para35.l4 && diff "$d/part7-act.l4" part7-act.l4 \
    && echo "regeneration identical"; rm -rf "$d"
  ```

  To overwrite the `main` slice, run `python3 -I twin.py unstable . iskandar-para35.l4 part7-act.l4`.
  Nothing in Commons runs this for you: there is no CI that regenerates and diffs.
  On 2026-12-14 the command above printed `regeneration identical`.
- **The slices give the same outcomes.** `python3 -I compare.py unstable/<file> <file> 112 115` runs the source on the unstable `l4` and the twin on each named `main` build and compares every trace's outcome, which is FULFILLED, or a breach, or the list of (party, modal, step) clauses still open, counted with multiplicity.
  It ignores layout, day numbers and the twin's pattern-variable names, so it is a comparison of what a reader would act on, not of the whole printed result.
  It allows one display difference and nothing wider (next bullet), and says how many clauses needed it.
  On 2026-12-15, with the unstable prerelease `unstable-20261214-1dc5b9d`: `iskandar-para35.l4`, builds 98, 112, 115 and 116: 10 unstable, 10 main, 10 same outcome, 0 clauses through the display rule, in each.
  `part7-act.l4`, builds 98, 112, 115 and 116: 16 unstable, 16 main, 16 same outcome, 5 clauses in 2 traces through the display rule, in each.
  That is 104 of 104.
  `check.sh` cannot see this, because a trace prints no assertion line and so no count moves.
- **A display difference between the slices, and the limit of the comparison.**
  A `main` build prints a permission that nothing has used yet as `PARTY applicant MAY ...`, the list variable of `twin.py`'s recursion, where the unstable build prints the party it belongs to.
  It shows in the two traces that end at the Tribunal's determination, K and L of `part7-act.l4`, and in no other.
  In every trace with an event after the determination the two builds list the same named parties.
  `compare.py` therefore accepts a clause on the main side whose party is a bare lower-case identifier (not a backticked name) against an unstable clause with the same modal and the same step, whichever party that is, and prints how many clauses it matched this way.
  Any other difference makes it exit 1; `test-compare.py` pins that rule with 14 cases (`python3 -I test-compare.py`: 14 of 14 as expected).
  **The limit, stated plainly: for K and L, which are the traces that pin s 92, `compare.py` checks the count, the modal and the step of the s 97 permissions and not which party holds them.**
  A reviewer showed it: replacing `the Attorney-General` with `the complainant` in the referral branch of the main twin's `who may apply under section 97` leaves K and L passing.
  `check-display.sh` (`L4=<unstable l4> ./check-display.sh`; `BUILDS="98 112 115 116"` adds builds) covers that.
  It adds three probe traces to a copy of `unstable/part7-act.l4`, each with an event after the determination, regenerates the twin, runs `compare.py` and requires that only K and L need the display rule:

  | trace | s 97 permissions open, unstable | main 112 | main 115 |
  | --- | --- | --- | --- |
  | K (in the file; no event after the determination) | the Attorney-General, the solicitor, the Council | `applicant`, three times | `applicant`, three times |
  | L (in the file; no event after the determination) | the solicitor, the Council | `applicant`, twice | `applicant`, twice |
  | X1: K, then the Attorney-General applies | the solicitor, the Council | the solicitor, the Council | the solicitor, the Council |
  | X2: K, then a complainant applies (the event does not count: there is none) | the Attorney-General, the solicitor, the Council | the same, named | the same, named |
  | X3: L, then a complainant applies | the solicitor, the Council | the same, named | the same, named |

  The other open clauses (the Judge's duties to order on each application) are the same on all three builds in all five rows.
  The table is from the run of 2026-12-14. On 2026-12-15 the script printed 19 unstable, 19 main, 19 same outcome on each of builds 98, 112, 115 and 116 (`BUILDS="98 112 115 116"`; its default is 112 and 115), with 5 clauses in 2 traces through the display rule, and `check-display: ok`.
  With the reviewer's mutation applied to the probe's main twin, the same comparison reported differences in X1 and X2 and exited 1; with the Tribunal's finding removed from X3 in the twin it also exited 1.
  The probe is a script and a heredoc, not a `.l4` file, so that `check.sh` does not count it as a module.
- **Provenance of the scripts.** `check.sh` and `fetch-main-l4.sh` are copies of the `encoding-a-subject` skill's `assets/` in `legalese/l4-ide` as of 2026-12-14 (`check.sh`'s last change there is commit `d3d834292c`).
  This repository's own copy of the skill is older and has no `checked_with` recording in its `check.sh`, which is why the l4-ide copies are used.
  `twin.py` and `compare.py` were written by the encoding session and edited on deposit: the paths in their docstrings are the deposited layout; `twin.py`'s GENERATED header names `unstable/<file>`, relative to the folder the main slice is in; `compare.py` reads the main builds from the cache `fetch-main-l4.sh` fills, takes the unstable `l4` from `$L4` or `PATH`, leaves `JL4_LIBRARY_PATH` unset, applies the display rule above, and exits 1 unless there is at least one trace and all agree; `test-compare.py` is the test of that rule, and `check-display.sh` the evidence for it, both written on deposit (the first was named with an underscore, which directory-conventions section 7 does not allow, and was renamed).
- **Two known issues with the layout** (decided by Claude 2026-12-14, pending Meng's review).
  1. It departs from `docs/directory-conventions.md` section 6, which keeps generated artifacts under a row's `projections/` and authored files at its top.
     Here the generated main slice sits at the row's top, and the authored source sits in `unstable/`, a row inside a row with its own `encoding.json`; section 4.1's row grammar does not mention a sub-row.
     The reason for the placement, carried from the brief and not tested here: `open_from_commons` and the L4 Notebook find a main encoding at the row's top.
  2. The MCP index, `.github/mcp-index/build-index.mjs` (read, not run), files `unstable/*.l4` under the same row as the files above, so each rule is indexed twice, and it does not read `unstable/encoding.json`.
     It also reads `seat`, not `seats`, so `encoding.json` carries `seat` (one string that names both seats) for the index to show.

## 8. Comments in the files

Two comments that were out of date were fixed in the source files, in `unstable/`, and the main slice regenerated: the `iskandar-para35.l4` header's list of amending Acts, and `part7-act.l4`'s, both now made exact from the amendment markers (finding 4).
The "Periods" comment in `iskandar-para35.l4` is fixed too: it now says that ss 85(6) and 85(10) carry Act 33 of 2021 (who sits on the committee, not the period), and its table has s 89(1).
One comment depends on a date:

- Both files, in the "WHO TAKES EACH STEP" comment: since legalese/l4-ide#1033 (on `unstable` from 2026-12-14) the actor check also checks a `MUST` or `MAY` written with fields, and main builds 98, 112, 115 and 116 do not have that change.
  Verified on deposit, 2026-12-15: see "The actor check" in section 9.
  Until 2026-12-15 the comment said the fix was on a branch, proposed, not landed; on 2026-12-14 the branch first had no commit of the change and then one commit on no remote branch.

## 9. What was run

Target: `main` for the files beside this one (the Commons deposit), `unstable` for the files in `unstable/` (the source).
The builds, by `l4 --version`:

| role | `--version` |
| --- | --- |
| writer (the `l4` that ran every module) | `unstable-20261214-1dc5b9d (unstable, 1dc5b9d, 2026-12-14)` |
| main build compared with, default (the newest `main` release on 2026-12-15) | `1.7.116 (main, e6f53e1, 2026-12-14)` |
| main build compared with, pinned (`L4_MAIN_BUILD=115`) | `1.7.115 (main, bf26802, 2026-12-12)` |
| main build compared with, pinned (`L4_MAIN_BUILD=112`; the L4 Notebook's checker) | `1.6.112 (main, e4f4bf3, 2026-11-18)` |
| main build compared with, the skill's default minimum (`L4_MAIN_BUILD=98`, no `L4_MAIN`) | `1.6.98 (main, 7689b0d, 2026-10-19)` |

These checks were last run on 2026-12-15, on the files as they are now.
The writer was the prerelease archive `l4-unstable-20261214-1dc5b9d-darwin-arm64.tar.gz` from `legalese/prereleases`, its sha256 (6ccd315aa51c81a3b493b37c8d7d0b049d6e2e692a6973e769ac16f60effccb9) equal to the one in that release's `SHA256SUMS`, unpacked outside the repository; a `dev` build gets no row from `check.sh`.

**The main slice**, `L4=<the unstable prerelease> ./check.sh` in this folder, against build 116:

```
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
iskandar-para35.l4                             0         0       0        0         0 |      0         0       0        0  same
part7-act.l4                                   0         0       0        0         0 |      0         0       0        0  same
TOTAL (2 modules)                              0         0       0        0           |      0         0       0        0
```

Exit status 0; it recorded `writer ... clean=true; main-check 1.7.116 ... clean=true`.
Again with `L4_MAIN_BUILD=115`, against build 115: the same three rows, `same` for both modules, exit status 0; `main-check 1.7.115 ... clean=true`.
Again with `L4_MAIN_BUILD=112`, against build 112: the same three rows, `same` for both modules, exit status 0; `main-check 1.6.112 ... clean=true`.
Again with `L4_MAIN_BUILD=98` and no `L4_MAIN`, against build 98: the same three rows, `same` for both modules, exit status 0; `main-check 1.6.98 ... clean=true`.
Build 98 reads both main files the same, so no construct in them needs a later build than 98; the minimum main build for the main slice is not raised above 98 by anything run here, and it was not run on any build earlier than 98 (`compare.py` and the direct runs below include build 98 too).

**The unstable slice**, `L4=<the unstable prerelease> L4_TARGET=unstable ../check.sh .` in `unstable/`:

```
module                                    errors satisfied  failed  refused  expected
iskandar-para35.l4                             0         0       0        0         0
part7-act.l4                                   0         0       0        0         0
TOTAL (2 modules)                              0         0       0        0
```

Exit status 0; `check.sh` said that the target is unstable, so the main check was skipped.

**Neither file has an `#ASSERT`, so `check.sh` counts no assertions: 0 satisfied, 0 failed, 0 refused, in every row above.**
That says the modules load and run on both builds, with no error, and nothing about whether the traces come out as intended: `check.sh` does not read the traces' `Expected:` comments.
The traces are checked in two other ways, and neither is a test that can fail by itself:

- `compare.py`, 104 of 104 (section 7), which shows the slices agree and not that either is right.
- Reading the printed result of each trace against its `Expected:` comment, by the assembling session on 2026-12-14: all 26 agree (the 20 that were read first, whose results did not change; K and L, read after s 92 was encoded; and M to P, read after the fixes of the review).
  The files have 10 and 16 traces (`#TRACE` count 10 in `iskandar-para35.l4` and 16 in `part7-act.l4`, in both slices).
  The hand-written `Expected:` comments are the only record of what each trace is meant to give.

Run directly (`l4 run` with `JL4_LIBRARY_PATH` unset), each of the ten file and build pairs (the two unstable files, and the two main files on each of builds 98, 112, 115 and 116) exited 0 and printed 10 evaluations (`iskandar-para35.l4`) or 16 (`part7-act.l4`) with 0 `DiagnosticSeverity_Error` and 0 `DiagnosticSeverity_Warning`; all 130 severity lines are `DiagnosticSeverity_Information`, the traces' results.

The traces (the results are the ones printed on 2026-12-14, all as the `Expected:` comments say):

| `iskandar-para35.l4` | path | result |
| --- | --- | --- |
| 1 | the complaint in *Iskandar* ([6] to [9]): Inquiry Committee, no formal investigation, s 96, Judge affirms | the complainant's permission to seek judicial review is still open |
| 2 | the Review Committee directs dismissal; judicial review | FULFILLED |
| 3 | formal investigation; cause of sufficient gravity; the Law Society to the C3J | FULFILLED |
| 3a | the Council goes against a formal-investigation recommendation | the Council's duty to determine is still open |
| 4 | referred back once (a second attempt does not count); s 97 rehearing; cause; the C3J | the solicitor's s 95 permission and the solicitor's and the Council's s 97 permissions are open |
| 5 | a sanction without formal investigation; ss 95 and 96 heard | both judicial-review permissions are open |
| 6 | s 96 Judge directs a Tribunal; no cause; the Council agrees | the three s 97 permissions and the complainant's judicial review are open |
| 7 | reprimand; the Council disagrees; the C3J | the three s 97 permissions are open |
| 8 | no cause; s 97; a direction to the solicitor does not count, to the complainant does; the C3J | the solicitor's and the Council's s 97 permissions are open |
| 9 | costs ordered; s 85(19A); the Council determines no formal investigation | the complainant's s 96 and judicial-review permissions are open |

| `part7-act.l4` | path | result |
| --- | --- | --- |
| A | the same events as trace 1, under the Act | the complainant's judicial-review permission is open |
| B | the Council's own motion | FULFILLED (no complainant, so nothing complainant-side) |
| C | a complaint after 6 years, with the court's permission | the Chairman's duty to constitute a Review Committee is open |
| D | a judge or the Attorney-General refers and asks for a Tribunal; cause found | FULFILLED, with no committee at all |
| E | remedial measures alone from the Council; the solicitor misses the 90 days | the Council may sanction the failure; both judicial-review permissions are open; no s 96 or s 95 |
| F | the Tribunal finds no cause | the three s 97 permissions only; a Council response does not count |
| G | the Tribunal orders remedial measures and a reprimand; the Council agrees, orders 60 days; the solicitor misses them | the Council must sanction the failure; the three s 97 permissions are open; no s 95 |
| H | a lawyer (NP) with a provisional practising certificate convicted under s 33 | FULFILLED |
| I | an advocate and solicitor convicted under s 33 | both sides of the either-or are open: the Society may apply, or the Attorney-General may ask |
| J | the Attorney-General asks; the Society applies; the court decides | FULFILLED |
| K | s 92(1): a judge refers and asks for a Tribunal; no cause found | the Attorney-General, the solicitor and the Council may each apply to a Judge under s 97; nothing for the complainant (there is none), and no Council response (s 94(2)) |
| L | the same, referred by the Director of Legal Services | only the solicitor and the Council may apply under s 97 |
| M | known limit (fork 29): a Tribunal penalty, the solicitor's s 97 application, a set-aside and rehearing, a finding of cause, the Society's application, the C3J's decision | the Council's duty to respond to the set-aside determination and the complainant's and the Council's s 97 permissions on it are still open |
| N | s 85(19), (19A): the Council's own motion, with a costs order in the report | FULFILLED: no costs-review permission, because there is no complainant |
| O | the same after a referral by a judge or the Attorney-General | FULFILLED: a referral is information, so there is no costs order and no costs review (fork 26); no s 96 for the Attorney-General (fork 23) |
| P | the same after a complaint | the complainant's costs-review, s 96 and judicial-review permissions are open |

**The actor check** (probed on deposit, 2026-12-14, on `unstable-20261213-b21254d`, and again on 2026-12-15, on copies of `unstable/iskandar-para35.l4` and of the main slice's `iskandar-para35.l4`).
Every `Step` carries its performer as its first field, `by`, so that a step names its performer twice, once as the party bound and once in the step.
L4's actor check then rejects a `#TRACE` event in which a party takes another party's step: with the solicitor as the party of an event that is the Council's step, `l4 run` gave one error, `check/regulative-actor-mismatch`, "An actor may only perform its own actions."
On `unstable-20261213-b21254d` it did not check a `MUST` or `MAY` written with fields: with `the solicitor` as the performer in the Council's `MUST` (`refer the complaint to the Chairman`), `l4 run` gave no error and printed the ten trace results.
legalese/l4-ide#1033, merged into `unstable` on 2026-12-14, added that check, and #1038 (merged the same day) narrowed it to what can be decided.
On 2026-12-15 the same probe on `unstable-20261214-1dc5b9d` gave `check/regulative-actor-mismatch`, "An actor may only perform its own actions.", and `l4 check` exited 1, while the unchanged files checked with exit 0 and no mismatch.
The same probe on the main slice gave no error on main builds 98, 112, 115 and 116 (`l4 check`, exit 0), so on `main` the performer of a step in a rule is still the encoder's word.
Every `Step` here names its performer first, which is the field the check reads as the performer; where a step's first actor field names a different known party from the one bound (an object written first, as in `hire Alice`), the obligation is refused, and that refusal was ruled to stand on 2026-12-14 (the ruling is in legalese/l4-ide#1040, open on 2026-12-15).

## 10. The `@ref` links

Each rule cites the sections it encodes with `@ref`, and `@ref-map` lines near the top of each file turn `LPA s N` into a link in SSO's usual section-anchor format: `https://sso.agc.gov.sg/Act/LPA1966?ProvIds=prN-#prN-`.
The sections mapped are ss 85 to 90 and 93 to 98 in `iskandar-para35.l4`, and ss 85 to 90, 92 to 94, 94A, 95 to 98 and 97A in `part7-act.l4`; no section outside those lists has a map or a rule that cites it (ss 91 and 91A are not cited by either file).
Both files also map `Iskandar [2021] SGCA 1` to https://www.elitigation.sg/gd/s/2021_SGCA_1, and cite it at the judicial-review steps.
**The SSO links are section-level and were not opened.** The session that wrote them could not, because SSO refused its requests on 2026-12-14, and the session that assembled this folder made no request to SSO.
They are built to SSO's format, not checked against it.
Subsection citations appear only in comments.

## 11. Open questions for a domain expert

1. **Section 92 and section 96.** Does s 92(1) reach s 96(1), which says "Where a person has made a complaint to the Society" (the file reads not; fork 23)?
   Does "includes" in s 92(1) add the Attorney-General to the referring office holder rather than replace the complainant (fork 25)?
   Does s 92(1) reach s 85(19A), which says "the complainant", although s 85 keeps "complaint" and "information" apart (fork 26), and the conduct of proceedings in ss 96(5) and 97(5) (fork 24)?
   Does a referral by the Director of Legal Services or the Institute leave nobody with a complainant's remedies?
2. **Section 96(1)(b) and remedial measures.** Is the omission of remedial measures a drafting gap or meant?
   Is there another route for a complainant aggrieved by a remedial-measures-only determination (judicial review)?
   Was it noticed in the review the Ministry announced in 2021 and 2023?
3. **Section 95(1) and a warning or reprimand.** [34(b)] has the solicitor apply to a Judge after a warning or reprimand as well as a penalty; s 95(1) says "ordered to pay a penalty".
   Which is right, and has a later decision settled it?
4. **A no-cause finding.** After s 93(1)(a), may the Council still apply under s 98 (the diagram) or only when the court directs it (s 94(2))?
5. **Lawyers (NP) and practice trainees.** Do ss 85 to 97 run for a lawyer (NP) with a provisional practising certificate, given s 81A's exclusion and s 83(3)'s "same jurisdiction ... under this Part"?
   The files give them only s 94A(1B).
6. **Section 94(3A)(b).** When does a Tribunal's determination "provide" that the Council must sanction a failure to comply?
7. **Section 97(4)(b)(ii)(B).** What are the steps when a Judge directs the Society to apply for another Tribunal?
8. **Late acts.** Can a late application (14 days in ss 96 and 97, 21 days in s 95) be heard, by an extension under the Rules of Court?
9. **Appeals.** *Iskandar* decided an appeal lies from a s 96 decision and left ss 95 and 97 to be decided ([18]).
   What is the law on them now, and what follows from it for the diagram?
10. **Judicial review.** Are the judicial-review steps in boxes 7 and 18 still the law, and what is the period for leave?
11. **The Act in January 2021.** Is the flow of Part 7 for an advocate and solicitor the same in a January 2021 text as in the 2025 text?
    Only the 2025 text is deposited, and what s 98(10), deleted by Act 25 of 2021, said is not in the deposited materials (finding 4).
12. **Since 1 October 2026.** The deposited text was retrieved on 2026-10-01 and is the version in force from 17 April 2025.
    Has the Ministry's review of the disciplinary framework produced legislation since?
13. **A set-aside under s 97(4)(b)(ii).** Once a Judge has set a Tribunal's determination aside, does the Council have anything left to respond to under ss 94(3) and (3A), and may the other parties' unused s 97 applications on it still be made (fork 29)?
    An `ROR` would discharge the Council's duty, but it ends as soon as either side is fulfilled and drops what is still pending on the other side, and the Act keeps the Council's response and the s 97 applications both alive; what is missing from L4 is a duty that ends on one particular later event, here a set-aside.
14. **Penalty for failing to comply, and publication.** Is it intended that a penalty for failing to comply with remedial measures (ss 88(1A)(b)(iii), 94(3A)(b)(ii)) has no s 95 route and is not gazetted (finding 6), and does s 88(6)'s reference to an application "under section 97(1)" mean s 96(1) (finding 7)?

## 12. Before anyone relies on this

- A domain expert reads both files against the Act, section by section (the HG1 review), and rules on the forks and the questions above.
- The readings of s 92 (forks 3 and 23 to 26) are ruled on, and so are forks 27 to 29.
- An independent author writes a test file (none has); the review so far is the one blind review and its two checks of the fixes (section at the top).
- An independent author writes expectations for the traces from the Act before reading the files, as the `encoding-a-subject` skill recommends (none is recorded in this folder); the `Expected:` comments here are the encoder's own.
- The actor-check fix lands and the files are re-run, so that a wrong performer in a `MUST` is caught.
- A text of the Act as it stood in January 2021 is deposited, if the diagram twin's date is to be tested against it.
- The periods the Act sets are encoded, if the process is to say when something is late.

Copied modules: none.
Answer table: none (the files answer by trace, not by a table of figures).

## Seat

The solicitor (an advocate and solicitor whose conduct is complained of or referred to the Council; the individual the law is applied to, the required seat) and the complainant (the person who made the complaint, to whom the Act gives the review rights in ss 85(19A), 96 and 97 and on whom it puts duties and liabilities, s 85(17) to (19); a further seat, ENCODING-GUIDE section 2, "More than one seat") (`iskandar-seat.l4`).
