# P9 refuter findings (Arts 77-91), 2026-11-26

Reviewer: adversarial refuter, Claude Opus 5.5.
Paths are relative to `DEPOSIT/encodings/legalese-sonnet-5.5/`.
`src:N` is line N of `inputs/eu-gdpr-2016-679-consolidated-20160504.txt`.
Nothing under DEPOSIT was written.
Probes ran on a scratch copy of the deposit's `.l4` files, with the MAIN binary (`<the main 1.6.112 build>`, run with `env -u JL4_LIBRARY_PATH`).
The predictions were written before any body was opened: `lead/refuter-predictions.md`.

Format: `R<n> | lens | severity | file:line | text's words (src) | encoding's words | why wrong | fix`.

## Errors

**R1 | a, b, e | error | `P9-art-83c.l4:63`; `P9-seat-subject.l4:339`; `P9-seat-controller.l4:348`; cases `P9-cases-seat-subject.l4:243`, `P9-cases-seat-controller.l4:254,256`**
- Text (src:1000): "The exercise by the supervisory authority of its powers under this Article shall be subject to appropriate procedural safeguards ... including effective judicial remedy and due process."
- Encoding: given "no due process" or "no effective judicial remedy", it answers JUST FALSE to "is the supervisory authority's exercise of its powers to fine [me] subject to appropriate procedural safeguards ...?".
- Why wrong: the text makes every exercise under Art 83 subject to the safeguards, so that is a status the provision confers.
  A missing safeguard is a breach of that requirement, not proof that the exercise is "not subject" to it.
  The question asks a status and the body answers a compliance fact, against LESSONS-P2 1 and 9.
  The Hohfeld table itself gives the controller a claim here, and a claim does not vanish because it is unmet.
- Fix: either answer JUST TRUE whenever the power is exercised under this Article (NOTHING otherwise), or return a `Duty outcome` and rename the question "what is the position on the safeguards ...".

**R2 | a, b | error | `P9-art-91.l4:36-45`; `P9-seat-controller.l4:560`; case `P9-cases-seat-controller.l4:426`**
- Text (src:1037): "Churches and religious associations which apply comprehensive rules in accordance with paragraph 1 ... shall be subject to the supervision of an independent supervisory authority".
- Encoding: the input `the church or religious association is subject to the supervision of an independent supervisory authority` is returned as the answer (TRUE gives JUST TRUE, FALSE gives JUST FALSE).
- Why wrong: the function asks the user the provision's own question and echoes it back.
  The text answers it: a church under paragraph 1 is subject to that supervision.
  "We are not supervised" is a breach, not "not subject".
- Fix: JUST TRUE when the paragraph 1 gate holds, and a separate `Duty outcome` question for "is it in fact supervised".

**R3 | a, b | error | `P9-art-89.l4:23`; `P9-seat-subject.l4:447`; `P9-seat-controller.l4:456`; case `P9-cases-seat-subject.l4:332`**
- Text (src:1026): "Processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes, shall be subject to appropriate safeguards".
- Encoding: for statistical purposes with "no safeguards" it answers JUST FALSE to "is processing ... for this purpose subject to appropriate safeguards".
- Why wrong: this is the same defect as R1, a conferred status answered as a compliance fact.
- Fix: keep the seam `Art 89(1) the processing is in accordance with Article 89(1)` (`:104`), because P1 and P2 legitimately need the compliance answer.
  Rename the sentence function and the two seat questions to "are appropriate safeguards in place", or return a `Duty outcome`.

**R4 | a, e | error | `P9-seat-processor.l4:80` (and `P9-seat-controller.l4:209`); `P9-art-82.l4:20,55`**
- Text: 82(1) (src:966) gives a right to compensation "from the controller or processor".
  82(2) (src:967) adds that "A processor shall be liable ... only where it has not complied with obligations ... specifically directed to processors or where it has acted outside or contrary to lawful instructions".
- Encoding: the processor seat asks "does a person have the right to receive compensation from me" and calls the 82(1) function, which never asks who caused the damage.
- Why wrong: probe `refuter-probe/R-probe-82.l4` puts one set of facts to both questions: material damage from an infringement by the controller, and a processor that complied.
  Article 82(1) answers JUST TRUE ("from me") and Article 82(2) answers JUST FALSE ("I am not liable"), so the seat contradicts itself.
  The name says "from me" while the body answers "from the controller or processor" (LESSONS-P2 1).
  The controller seat has the same shape against 82(3).
- Fix: word both questions as the subject seat does ("from the controller or processor"), or have "from me" combine 82(1) with 82(2) and (3).

## Doubts

**R5 | b, c | doubt | `P9-art-83b.l4:139` (and `:159,196,240`); NOTES:60; PLAN-P9:344-347**
- Encoding: a provision that paragraphs 4 to 6 do not name gets NOTHING ("list not closed"), and the comment cites Art 84(1) as support.
- Why: Art 84(1) (src:1004), "infringements which are not subject to administrative fines pursuant to Article 83", assumes that some infringements fall outside the fines, which supports reading the list as closed (JUST FALSE for Art 10 or Art 24).
  The cited support points the other way, and there is no fork for this site (F85-2 is the analogue).
- Fix: add a fork F83-9 (reading B: JUST FALSE, by Art 84(1)) and correct the comment.

**R6 | b | doubt | `P9-art-83c.l4:91`**
- Encoding: a FALSE-kind "while" on "while ensuring that those legal remedies are effective and have an equivalent effect" (src:1001).
- Why: here "while ensuring" states an accompanying requirement, not the conditional "while" (as long as).
  On a "may", grant ruling limit 1 points to NOTHING.
  The site is absent from the marginal readings and from the gate column of S2.
- Fix: answer NOTHING, or record a fork and a marginal entry.

**R7 | b | doubt | `P9-art-77.l4:59`; `P9-tests-art-77.l4:40`**
- Text (src:944): "shall inform the complainant on the progress and the outcome".
- Encoding: a complaint that is still pending (progress reported, no outcome yet) gives `the duty arises and is not met`.
- Why: the outcome limb cannot fall due before there is an outcome.
- Fix: add the input "the complaint has reached an outcome".

**R8 | e | doubt (design) | PLAN-P9 4.1 and 4.3; NOTES Finding 5**
- The choice type `Art 83(4) to (6) infringed provision`, a departure from PLAN-P1 4.2, is justified by the text, which is a table from provision to tier.
- The risk: nothing adapts the answering functions' MAYBE BOOLEAN or `Duty outcome` into this type, so a merged caller decides "infringed" by itself and can silently turn NOTHING into either answer.
- Fix: keep the type and add an adaptor (JUST FALSE or "not met" gives infringed; JUST TRUE, "met" or "does not arise" gives not infringed; NOTHING gives NOTHING).
  Name the answering functions, not only the parts, in the PLAN-P9 4.1 mapping.

**R9 | b | doubt | F83-6; `P9-art-83c.l4:124`, `P9-art-84.l4:95`, and the Art 88(3) and 90(2) twins**
- Encoding: a provision adopted after 25 May 2018 gets NOTHING (silent).
  That reads "by 25 May 2018" as limiting which provisions must be notified.
- Why: the fork register does not record that reading; F83-6 covers only a late notification.
  In 84(2) ("shall notify to the Commission the provisions of its law which it adopts pursuant to paragraph 1, by 25 May 2018") the comma ties the date to "notify".
- Fix: add the reading to F83-6.
  The date arithmetic itself is sound (probe `R-probe-dates.l4`: 25 May is met; 26 May is not met; unnotified on 25 May gives NOTHING; on 26 May, not met).

**R10 | c, b | doubt | NOTES marginal readings, rule (a), about lines 397-425**
- The table lists only "if", "where", "when" and "on the application".
- The failed-condition branches of "provided that" (89(1) third sentence, 91(1), 91(2)), "unless" (79(2)) and "while" (83(9)) are left out as "the text's own no".
- The brief's lawyer reading (a), "a failed if counts as no", arguably covers them.
- Fix: list them.

**R11 | b | doubt | F78-3; `P9-art-78.l4:21`; `P9-seat-controller.l4:100`**
- Encoding: a public-authority controller gets NOTHING, because "natural or legal person" (src:947) does not name it.
- Why: most public authorities are legal persons.
  The fork is recorded, but the seat makes the user choose between "legal person" and "public authority", as if they were exclusive.
- For a lawyer.

**R12 | b | doubt (consistency) | `P9-art-80.l4:20`**
- Encoding: Art 80(1)'s "where provided for by Member State law" gives JUST FALSE when that law is silent, while 80(2) and 83(7) give NOTHING.
- The words may justify the difference; this is a flag only.

## Nits

- **R13 | c | nit | NOTES:89; `notes/counts.txt:11`.** "356 inputs" is wrong: there are 352.
  The count includes 4 header comment lines that contain "@desc".
- **R14 | e | nit | seat files.** One input name carries two types within one seat, against PLAN-P1 section 6 ("share a name and a type").
  `the purpose of the processing` is typed both `Art 85(1) purpose of the processing` and `Art 5(1)(b) purpose of archiving, research or statistics`, in the subject and controller seats.
  `the matter` is typed for Art 83(2) and for Art 88(2) in the controller seat.
  Give each its own name.
- **R15 | e | nit | seat files.** Five inputs are asked and never read by the layer-1 function:
  - `how the fine relates to the measure` (83(2));
  - `where the complaint is lodged` (77(1));
  - `the purpose of the rules` (88(1));
  - `Article 83 makes the infringement subject to administrative fines` (84(1), which also asks a data subject a question of law);
  - the data-minimisation input (89(1)).
- **R16 | d | nit | jural table.** The forum rule 82(6) is marked `none`, while the forum rules 78(3) and 79(2) get power and claim rows.
- **R17 | c | nit | S2 split-site table.** The gate column says "where / on the application" for sites gated by "where" alone: 81(2), 89(2), 89(3), 90(1) and 91(1).
- **R18 | b | nit | notification functions.** A notification dated before adoption is accepted as met (probe: adopted 1 May 2018, notified 1 Jan 2017, gives "met").
- **R19 | c | nit | certbody cases.** There is no case at the 500m turnover threshold and none outside Arts 42 and 43.
  My probe covered the threshold and it is sound.
- **For the lead, outside P9:** PLAN-K2.md:134 names Art 83 (P9) as a caller of Art 4(18) and 4(19).
  P9 calls neither, with a correct reason (NOTES Finding 6; Art 4(18) defines "enterprise", src:58), so it is PLAN-K2's row that needs changing.

## Lens (a): ten questions (seed 77, over 105 `@export` lines)

| # | seat:line | provision | verdict |
| --- | --- | --- | --- |
| Q1 | subject:227 | 81(2) | agree |
| Q2 | subject:330 | 83(7) | agree |
| Q3 | subject:339 | 83(8) | **disagree** (R1) |
| Q4 | subject:388 | 85(2) | agree |
| Q5 | subject:408 | 87 | agree |
| Q6 | subject:455 | 89(2) | agree |
| Q7 | controller:100 | 78(1) | agree (R11 noted) |
| Q8 | controller:296 | 83(2) | agree (an input is unread, R15) |
| Q9 | controller:406 | 86 | agree; F86-1 forks the gates, not whether "for the performance of a task carried out in the public interest" qualifies all three holders |
| Q10 | certbody:77 | 83(4)(b) | agree |

## Counts

4 errors (R1 to R4), 8 doubts (R5 to R12), 7 nits (R13 to R19).

## Sound, per lens

- **(a)** 9 of 10 questions agree; the one disagreement is a status/compliance confusion (R1), which recurs at R2 and R3.
- **(b)** Every result branch is tagged (185 tags, all verbatim).
  The defects are in which kind a tag chose, not in missing tags: R1 to R3, R5, R6 and R9.
- **(c)** The 102 @ref locators and quotes are correct.
  The coverage table has 113 rows and covers every paragraph and point.
  All other counts match (1,126 assertions; 78 traces; 105 questions; 39 forks; 40 split sites; 23 rules), except the inputs (R13).
- **(d)** The Hohfeld holders are correct; there is one inconsistent row (R16).
- **(e)** The naming rule, @export and @desc are correct on all 105 questions, and there is no seat for an official.
  The 83(4) to (6) departure is justified but lacks an adaptor (R8).
  There are a type clash on names (R14) and a contradiction within the processor seat (R4).
- **Own lens (Art 83 arithmetic and dates).** Sound.
  Probe `R-probe-83.l4` passes 17 assertions: thresholds at 500m and 1bn, a body that is not an undertaking, 83(3) "gravest" across tiers, the cap at and above the limit.
  The `R-probe-dates.l4` probe covers 25 and 26 May 2018 and the Art 78(2) three months, including 30 Nov to 28 Feb.

## Not checked

- The answering provisions outside Arts 77 to 91, which belong to other parts.
- Whether other parts' plans use the same input names.
- Trace outcomes (taken from the lead).
- `check.sh`, which was not run, as instructed.
