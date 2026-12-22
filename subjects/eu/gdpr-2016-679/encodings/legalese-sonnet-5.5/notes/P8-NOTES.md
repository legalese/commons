# NOTES -- P8 of Regulation (EU) 2016/679 (GDPR), Articles 68 to 76: the European Data Protection Board

> The helper scripts this part's builder used (generators, quote and trace checkers, a mutation probe) are, with the exceptions named in the next sentence, not shipped in this folder; the modules and tests they wrote are.
> Of the helper scripts this file names, `notes/check-kinds.py`, `notes/expand-quotes.py`, `notes/mutate.py` are also in this folder, as the versions shipped with the earlier parts (K2 and P2); they may differ from the copy this part's builder ran, and `notes/check-kinds.py`, where named, reads only the `P2-art-*.l4` modules, so it does not give the numbers quoted here for this part's modules.
> The other scripts it names are not shipped, and the commands below that name a script are a record of how the numbers were obtained, not commands that run here.

Written by P8 (Sonnet 5.5); revised on 2026-12-22 after a blind review (see "What review changed (fix round after the blind review, 2026-12-22)").
Every claim below was checked against the files in this folder on the day P8 stopped (2026-11-26) and again after the fix round; `check.sh`'s output is under "What check.sh prints", and the numbers in this file come from `notes/count.py`, `notes/gen-coverage.py`, `notes/check-kinds.py`, `notes/mutate.py` and `srcrefs.py`, not from memory.
The rulings used are the Guide's (section 5, rulings of 2026-11-04, 2026-11-05 and 2026-11-12, the last "not confirmed by the maintainer") and the rule of 2026-10-29 (assumed, not ruled by a lawyer).
Nothing here has been read by a lawyer: the status of the whole encoding is `draft`, not reviewed.

## What is encoded

**Scope, as provisions.**
Articles 68 to 76 of Chapter VII, Section 3: the European Data Protection Board (establishment, independence, tasks, reports, procedure, Chair, secretariat, confidentiality).
Lines 850-940 of `eu-gdpr-2016-679-consolidated-20160504.txt`, and the text of footnote 3 at line 1083, which the marker at line 937 points to.
Nothing else is encoded.
Lines 848-849 (the heading of Section 3) are P7's by `inputs/PARTS.md` (762-849); lines 939-940 (the heading of Chapter VIII) are in this part's line range and are recorded as inert (1).

**What is encoded and what is inert.**
The Guide (section 4) puts boards and their staffing out, and the brief says most rows of this range are machinery.
The line I drew, assumed and not ruled: a provision is `inert (2)` when it only constitutes, staffs, represents or organises the Board and its secretariat; it is encoded when it says what the Board must or may do towards someone outside it or the public, whether the Board's act exists or binds, or who votes.
So Articles 73 and 75 and the Board's composition (68(2) to (4)), its operational arrangements, the Chair's convening and agenda, and the allocation of tasks are inert (2); the nine headings and the Chapter VIII heading are inert (1); the abbreviation "(the 'Board')" is encoded (second run, refuter C-1).
The reviewer who thinks the line is drawn too tight has the best case for Article 73(2), "five years and be renewable once", the one inert row with a crisp counting rule; it would be a function of the number of terms already served, JUST FALSE for a second renewal.
Counts of rows by disposition are in "Coverage table".

**Edition and status of the text.**
The text is the Publications Office consolidated version of 4.5.2016 (CELEX 02016R0679-20160504, "000.002"), which applies the corrigendum of OJ L 127, 23.5.2018, p. 2.
It is a rendering made by a script from XHTML, and it is a documentation tool with no legal effect: the Official Journal text is authentic.
No recital was read and none is quoted as an authority.

**The corrigendum: FOUR of its fifteen corrections fall in this range, and the brief said none does.**
The brief for this part says: "the corrigendum: fifteen corrections. None falls in your range; say so in NOTES.md."
That is wrong for Articles 68 to 76.
I read the corrigendum file (`eu-gdpr-2016-679-corrigendum-20180523.txt`) and found these four, each marked `▼C1` in the consolidated text:
- Article 69(2) (line 861 marker; text at 862): "referred to in point (b) of Article 70(1) and in Article 70(2)" is corrected to "referred to in Article 70(1) and (2)".
  The published text pointed at point (b) of paragraph 1 and at paragraph 2; the corrected text points at paragraph 1 as a whole and at paragraph 2.
  P8 encodes the corrected text: `Art 69(2) ...` reads "a request by the Commission referred to in Article 70(1) or (2)".
- Article 70(1)(l) (line 878 marker; text at 879): "review the practical application of the guidelines, recommendations and best practices referred to in points (e) and (f)" is corrected to "... best practices;" with no reference.
  The corrected point reviews the practical application of all of the Board's guidelines, recommendations and best practices; Article 71(2) points to it ("referred to in point (l) of Article 70(1)").
- Article 70(1)(o) (line 883 marker; text at 884): the published text said "carry out the accreditation of certification bodies and its periodic review pursuant to Article 43 and maintain a public register of accredited bodies pursuant to Article 43(6) and of the accredited controllers or processors established in third countries pursuant to Article 42(7)"; the corrected text says "approve the criteria of certification pursuant to Article 42(5) and maintain a public register of certification mechanisms and data protection seals and marks pursuant to Article 42(8) and of the certified controllers or processors established in third countries pursuant to Article 42(7)".
  The task changed from accreditation to approving criteria, and the register changed from accredited bodies to certification mechanisms, seals and marks.
  P8 encodes the corrected text; the register function is `Art 70(1)(o) the Board's public register is to hold the entry`.
- Article 70(1)(p) (line 885): "specify the requirements referred to in Article 43(3) with a view to the accreditation of certification bodies under Article 42" is corrected to "approve the requirements referred to in Article 43(3) with a view to the accreditation of certification bodies referred to in Article 43".
The other eleven corrections (recital 71 and Articles 37(1)(c), 41(3), 41(5), 42(7), 43(3), 43(6), 57(1)(p), 64(1)(c), 64(6) to (8), 65(1)(a)) are not in this range.
The 2016 corrigendum (CELEX 32016R0679R(01)) and the 2021 one (OJ L 74, 4.3.2021, p. 35) were not retrievable (`inputs/SOURCES.md`); the 2021 one is reported by a search snippet not to concern the English version; I did not read either.
There is no date input and no version axis: the Regulation applies from 25 May 2018 (Art 99(2), not in this range) and the one text in force is the one encoded (assumed, not ruled).

**Target and binary.**
Target `main`.
First run (2026-11-26): the main build `1.6.112 (main, e4f4bf3, 2026-11-18)`; `check.sh` was run with `L4_TARGET=unstable` because the binary already was the main build (the lead ran both builds).
Fix round after the blind review (2026-12-22): three builds, each reached through a wrapper that limits its time and its memory: the unstable prerelease of 2026-12-18 (it reports itself as `dev`), with `check.sh` comparing every module against the main build `1.7.119 (main, 48f25ea, 2026-12-20)`; and an unmerged build of the next unstable (also `dev`) with `L4_TARGET=unstable`.
`JL4_LIBRARY_PATH` was unset in every run.
`l4 run` prints `Warning | [Import Resolution] Multiple differing copies of module prelude (and daydate)` on this machine because an older copy is in the XDG data directory; it is not a diagnostic of any module and `check.sh` does not count it.

**Method.**
Layer 1 first (one module per Article that has an encoded row), each rule with its `@ref` and its quoted lines; then the tests of each module; then a small seat layer; then these notes and `PLAN-P8.md`.
The quotations are written by `notes/expand-quotes.py` from `srcrefs.py quote`, never typed.
Every expected value in a test was written from the text before the run, and no expected value was edited to match the code's output (the Article 69(2) expectations were replaced in the second run because the reading they rested on was wrong; see "What review changed").
Every assertion passed on its first run (so no failing assertion was a finding); to show that the tests could have failed, `notes/mutate.py` changes one place of a layer-1 module in a scratch copy and runs that Article's tests: 47 mutants (one operator, one gate, one answer or one `RAND` at a time), all 47 killed (`check.sh` counts no trace, so a mutant that changes only a regulative rule is killed by a changed trace result, which the script compares).
The `-- FALSE-kind` and `-- NOTHING-kind` comments quote the text; `notes/check-kinds.py` checks that every quoted piece is a verbatim slice of lines 850-940 or 1083 (result below).
I read each FALSE-kind tag against its function once, as LESSONS-P2 item 13 asks: the quotation is the sentence the function encodes, not merely a sentence of the Article.

**Design choices that are mine (assumed, not ruled).**
- A provision that CONFERS a status or a task (68(1) legal personality, the term 'Board' of 68(1), 68(5) the Commission's right to participate, the tasks of 70(1)) answers `JUST TRUE` with no input beyond the choice of which task (LESSONS-P2 item 9); the Regulation confers it, so it is not a fact a person states.
- A duty or requirement with no gate answers `MAYBE BOOLEAN` and `JUST FALSE` when unmet (the provision's own question, split site (i)); a duty with a gate ("where appropriate", "where relevant", "where the Board deems it necessary", "when performing its tasks", "unless otherwise provided") answers `MAYBE Duty outcome`, with `the duty does not arise` as the text's own no to a failed gate (periods ruling (b)).
- The Board, the Chair and the Commission are not members of the keel's `Role in the Regulation`; each regulative rule has a party type of its own (`Art 70 party`, ...), and the lead's merge must not take these for the keel's type.
- A regulative rule that has a gate stands `FULFILLED` when the gate fails ("nothing is owed"); that is not the decision function's answer for the same facts where the function answers `NOTHING` (Art 69(2) outside the Board's tasks, Art 70(1)(s) with no adequacy opinion, Art 70(3) with no output adopted or for an output the paragraph does not name, Art 70(4) second sentence with no consultation held and where Article 76 applies, Art 74(1)(b) for a decision not pursuant to Article 65); LESSONS-P2 item 12 asks this to be said, and "Reading a result" says it.
- The facts that need a judgment the text leaves to the case ("acts independently", "it is appropriate", "relevant", "reasonable") are plain BOOLEAN inputs, not tested by any rule.
- The counting rules of Article 72 take the number of members and the number of votes in favour as NUMBER inputs and do not check that the votes do not exceed the members: a witness states the counts.

### Reading a result: FALSE and NOTHING

Read in this subject's terms.

- `JUST TRUE` means the Regulation says yes in its own words: the Board has the task; the Commission has the right to take part in the Board's meetings; the register is to hold the entry; Article 70(1) names the Board's decisions of Article 65 a binding decision; a duty is met.
- `JUST FALSE` means the Regulation itself says no, and only where it does, on the brief's list: a flat negative ("without voting right": the Commission has no vote; "neither seek nor take instructions from anybody"); a list the text closes with "only" ("shall have voting rights only on decisions which concern ...": the European Data Protection Supervisor has no vote on another decision in an Article 65 case); and, as the provision's own question (split site (i)), an unmet "shall" ("shall communicate", "shall provide", "shall forward", "shall include", "shall notify", "shall draw up").
  Two inferences are used and are listed for a lawyer: a failed "where" gate gives `JUST FALSE` or `the duty does not arise` (periods ruling (b) of 2026-11-05: "where relevant", "Where the Commission requests advice", "where appropriate", "where the Board deems it necessary"), and "unless otherwise provided for" is read as an exception clause (`the duty does not arise`).
  **"Without prejudice to X" is read as a saving clause that leaves X unaffected, at three sites, and the phrase is on neither the brief's list nor the Guide's (all three readings are listed for a lawyer).** At Art 69(2) and Art 70(1)(a) X is a matter the function can answer from its own facts, so it does: a Commission request of the kind named is not "seeking or taking instructions" (the facts about the instruction exclude it; a Commission request alone is `the duty arises and is met`, and an instruction from anybody else still breaches on a matter the Commission requested), and the Board's monitoring takes none of the tasks of the national supervisory authorities away (`JUST FALSE`, forks F69-1, F70-12). At Art 70(4) second sentence X is Article 76, whose application turns on the Board's own deeming and rules of procedure, which are not among the sources, so the function answers NOTHING where Article 76 applies (fork F70-4; the other reading, `the duty does not arise`, is the same saving clause read the same way).
- `NOTHING` means the Regulation does not answer on these facts: it is silent (a body other than the Board is not the 'Board' and has no legal personality given by 68(1); Article 70(1) does not say whether a guideline binds); the list is not closed ("in particular": a task, a register entry or an output that is not listed); the answer lies in an instrument outside the sources (Regulation (EC) No 1049/2001, the Board's rules of procedure); or the provision limits a grant or a duty in its own wording and the case falls outside the limit (68(6) outside the cases of Article 65; 69 outside the Board's tasks and powers; 70(1)(s) with no adequacy opinion; 70(3) for an output it does not name; 70(4) second sentence with no consultation or where Article 76 applies; 74(1)(b) for a decision not pursuant to Article 65; 76(2) for a document submitted to anyone else).
- A caller must never turn `NOTHING` into `FALSE`: "the Regulation does not say" is not "the Regulation says no".
  The commonest misreading in this range: `Art 70(1)(t) Article 70(1) names the output of the task a binding decision pursuant to Article 65` answers `NOTHING` for guidelines, recommendations and best practices; that is NOT "guidelines are not binding", it is "paragraph 1 is silent whether they bind".
  `JUST TRUE` there says only that point (t) names the output a binding decision pursuant to Article 65, not who is bound: Article 65(2) (line 833, found by search, not read as a whole) addresses the decision to the lead supervisory authority and the supervisory authorities concerned and makes it "binding on them"; a controller, a processor and a data subject are not named there.
  Likewise `Art 70(1) the Board acts on the initiative or at the request of` answers `NOTHING` for a controller or a data subject: Article 70(1) does not name them, and another Article may (Article 64(2) names who may submit a matter, line 814, not read as a whole).
  For points (f), (g), (h), (i), (j) and (m) it answers `NOTHING` also for the Commission's request that is not relevant and for a member's request, because "in accordance with point (e) of this paragraph" can be read two ways that differ on exactly those two facts (fork F70-13): `NOTHING` there is "the text does not choose", never "no".
- A `Duty outcome` says one of three things: the duty does not arise (the gate failed; for 76(1) that does NOT say the discussions are open); the duty arises and is met; the duty arises and is not met.
  `NOTHING` beside it is "not covered".
- A regulative rule that stands `FULFILLED` for a failed gate means "nothing is owed on these facts"; it never means that the act was done.
  The pairs where the decision function answers `NOTHING` and the rule stands `FULFILLED` on the same facts are: Art 69(2) outside the Board's tasks and powers; Art 70(1)(s) with no adequacy opinion; Art 70(3) with no opinion, guideline, recommendation or best practice adopted (the function answers NOTHING for an output the paragraph does not name); Art 70(4) second sentence with no consultation held, and where Article 76 applies; Art 74(1)(b) for a decision not pursuant to Article 65.
  The pairs where the decision function answers `the duty does not arise` and the rule stands `FULFILLED` are: Art 69(1) when the Board is not performing a task or exercising a power of Article 70 or 71; Art 70(4) first sentence when consultation is not appropriate.
- Where the brief and the Guide differ, the Guide governs.
  The brief's list of markers ("if", "only if", "as long as", "unless", "so long as", "while", "until", "except", "save", "provided that") does not contain "where", "when" or "upon"; the Guide's periods ruling (b) and the delegated ruling (c) of 2026-11-05 add them, and I followed the Guide.
  The brief also says no correction of the corrigendum falls in this range; the corrigendum file says four do (above); the file governs.

## Seats

- **A data subject** `[subject]`: `P8-seat-subject.l4`, 3 questions, `P8-cases-seat-subject.l4` (12 assertions).
  It asks what kind of decision the Board's publicly accessible electronic register is to hold (Art 70(1)(y)), whether Article 70(1) names an output of the Board a binding decision pursuant to Article 65 (Art 70(1)), and whether the Board is to make an output of a kind public (Art 70(3), added in the fix round of 2026-12-22).
- **A controller** `[controller]`: `P8-seat-controller.l4`, 5 questions, `P8-cases-seat-controller.l4` (20 assertions).
  It asks what the Board's public register of certification is to hold (Art 70(1)(o): a controller or processor established in a third country and certified pursuant to Article 42(7) is one of the three kinds, and a certificate of any other kind is `some other entry`, NOTHING), the same three questions as the data subject, and whether access to a document it submitted, in the work of the Board, to a member of the Board, an expert or a representative of a third party is governed by Regulation (EC) No 1049/2001 (Art 76(2); fork F76-3).
- **A processor**: no seat module and no question; it states the controller's facts.
- **Never** a seat for the Board, the Chair, the Commission or a supervisory authority.
  Almost every fact of layer 1 is a fact about what the Board has done (the Chair has notified, the Board has made it public), which neither a data subject nor a controller can state, so the seats ask only the facts a person can state.
- Mirror cases: `P8-cases-mirror.l4` (12 assertions, 3 groups: the register of decisions, whether Article 70(1) names the output a binding decision, and whether the Board is to make the output public).
- **Direction audit** (the brief and LESSONS-P2 item 1 ask for it): I read the name and the body of all 8 seat questions together (data subject 3, controller 5).
  None answers in the opposite direction to its name: "is the decision one that the Board's register is to hold" answers `JUST TRUE` for "is to hold"; "does Article 70(1) name the output of the Board a binding decision pursuant to Article 65" answers `JUST TRUE` for "names it" and `NOTHING` for "is silent whether it binds" (it was named "does the text call the output binding" in the first run, whose NOTHING arm answered "does not say" to a question that asks "does"; the refuter's finding A-1; the input choice no longer carries the word "binding", so the JUST TRUE is not a tautology, and the seat comment says that Article 65(2) addresses the binding effect to supervisory authorities, not to a data subject or a controller); "is the entry one that the Board's public register is to hold" answers `JUST TRUE` for "is to hold"; "is access to the document governed by Regulation (EC) No 1049/2001" answers `JUST TRUE` for "governed"; "is the Board to make the output public" answers `JUST TRUE` for the text's "shall ... make them public" (the duty's own answer, so a question of "must" or "is to" and not of "may") and `NOTHING` for a kind of output the paragraph does not name.
  No question says "must I" or "may I".
- What a data subject or a controller is not asked of this range, and why (corrected on 2026-12-22 after the blind review, whose finding 3 showed that the first run's reason, that no such question can be put "without a fact about what the Board has done", was untrue): the questions left out were left out by choice (assumed, not ruled), not because none could be put.
  The public's claim to the Board's opinions, guidelines, recommendations and best practices (Art 70(3), line 897) needs one fact, the kind of output, and is asked since the fix round.
  Not asked: the public's claim to the annual report (Art 71(1), line 901: "The report shall be made public") and the consultation of interested parties (Art 70(4)), for which a controller can state that it was not consulted or was given two days; the lead left the second out in the second run (refuter's A-2, "a design choice"), and I leave the first out by a choice of the same kind (decided by Claude 2026-12-22, pending Meng's review).
  Article 70(4) also gives "interested parties" a chance to comment, and the text does not say who they are (open question 1).

## Coverage table

Dispositions: `encoded`, `inert (1)` (not operative), `inert (2)` (machinery), `fork` (row points at its entry in the fork register and at the rule that encodes the chosen reading), `repealed or blank in this text` (none in this range).
There is no `out-of-scope` and no `deferred` row.
Modules are `P8-art-N.l4` (abbreviated `art-N`); tests are in `P8-tests-art-N.l4` (`tests-art-N`).
Rule names are given by their label; each is the function whose name begins with it.
The table is written by `notes/gen-coverage.py`, which also checks that every line from 850 to 940 lies in a row, that every rule named in an `encoded` or `fork` row exists in the module, and that every test section named exists in the tests file.

| provision (consolidated lines) | what it says | disposition | rule | test |
| --- | --- | --- | --- | --- |
| Section 3 heading (P7's line range) (848-849) | "Section 3 / European data protection board" | inert (1): heading; the lines are in P7's range (762-849) and are listed so that the heading is not lost; not counted below |  |  |
| Art 68 heading (850-851) | "Article 68 / European Data Protection Board" | inert (1): heading |  |  |
| Art 68(1) 'Board' (852) | "(the 'Board')": the term for the body named in the sentence | encoded | art-68 `Art 68(1) the body is the 'Board' of this Regulation` | tests-art-68 §Art 68(1): the 'Board' |
| Art 68(1) established (852) | the Board "is hereby established as a body of the Union" | inert (2): constitutes the Board |  |  |
| Art 68(1) legal personality (852) | the Board "shall have legal personality" | encoded | art-68 `Art 68(1) the body has the legal personality that Article 68(1) gives the Board` | tests-art-68 §Art 68(1) |
| Art 68(2) (853) | the Board is represented by its Chair | inert (2): the Board's own representation |  |  |
| Art 68(3) (854) | composition: the head of one supervisory authority of each Member State, and the European Data Protection Supervisor, or their representatives | inert (2): staffing of the Board |  |  |
| Art 68(4) (855) | a joint representative where a Member State has more than one supervisory authority | inert (2): staffing of the Board |  |  |
| Art 68(5) first sentence, first half (856) | the Commission has the right to participate in the activities and meetings of the Board | encoded | art-68 `Art 68(5) the Commission has the right to participate in the activities and meetings of the Board` | tests-art-68 §Art 68(5) |
| Art 68(5) first sentence, second half (856) | "without voting right" | encoded | art-68 `Art 68(5) the Commission has a voting right in the Board` | tests-art-68 §Art 68(5) |
| Art 68(5) second sentence (856) | the Commission shall designate a representative | inert (2): staffing (the Commission's own representative) |  |  |
| Art 68(5) third sentence (856) | the Chair shall communicate to the Commission the activities of the Board | encoded | art-68 `Art 68(5) the Chair communicates ...`, `Art 68(5) the Chair must communicate ...` | tests-art-68 §Art 68(5) |
| Art 68(6) (857) | in the cases referred to in Article 65 the European Data Protection Supervisor has voting rights only on decisions about the Union institutions' corresponding rules | fork F68-1 | art-68 `Art 68(6) the European Data Protection Supervisor has voting rights on the decision` | tests-art-68 §Art 68(6) |
| Art 69 heading (858-859) | "Article 69 / Independence" | inert (1): heading |  |  |
| Art 69(1) (860) | the Board shall act independently when performing its tasks or exercising its powers pursuant to Articles 70 and 71 | fork F69-3 | art-69 `Art 69(1) the Board acts independently ...`, `Art 69(1) the Board must act independently ...` | tests-art-69 §Art 69(1) |
| Art 69(2) (861-863) | (corrected by the corrigendum) without prejudice to requests by the Commission referred to in Article 70(1) and (2), the Board shall neither seek nor take instructions from anybody; lines 861 and 863 are the markers `▼C1` and `▼B` | fork F69-1, F69-2 | art-69 `Art 69(2) the Board neither seeks nor takes instructions from anybody`, `Art 69(2) the Board shall neither seek nor take instructions from anybody` (SHANT) | tests-art-69 §Art 69(2) |
| Art 70 heading (864-865) | "Article 70 / Tasks of the Board" | inert (1): heading |  |  |
| Art 70(1) first sentence (866) | the Board shall ensure the consistent application of this Regulation | encoded | art-70 `Art 70(1) the Board has the task` (the constructor `Art 70(1) ensure the consistent application of this Regulation`) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1) second sentence (chapeau) (866) | "To that end, the Board shall, on its own initiative or, where relevant, at the request of the Commission, in particular:" | fork F70-1, F70-2 | art-70 `Art 70(1) the Board has the task` (open list), `Art 70(1) the Board acts on the initiative or at the request of` | tests-art-70 §Art 70(1): who sets a task in motion |
| Art 70(1)(a) (867) | monitor and ensure the correct application in the cases of Articles 64 and 65, without prejudice to the tasks of national supervisory authorities | fork F70-12 | art-70 `Art 70(1) the Board has the task` (the constructor of point (a)), `Art 70(1)(a) the Board's task takes away a task of a national supervisory authority` | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(b) (868) | advise the Commission on any issue related to the protection of personal data in the Union | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (b)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(c) (869) | advise the Commission on the format and procedures for the exchange of information for binding corporate rules | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (c)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(d) (870) | guidelines, recommendations and best practices on erasing links, copies or replications (the subject cites Article 17(2)) | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (d)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(e) (871) | examine any question on its own initiative, on request of one of its members or of the Commission, and issue guidelines, recommendations and best practices | fork F70-2 | art-70 `Art 70(1) the Board has the task` (the constructor of point (e)), `Art 70(1) the Board acts on the initiative or at the request of` | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(f) (872) | guidelines, recommendations and best practices "in accordance with point (e) of this paragraph" (so who may set it in motion is open) on decisions based on profiling (the subject cites Article 22(2)) | fork F70-13 | art-70 `Art 70(1) the Board has the task` (the constructor of point (f)), `Art 70(1) the Board acts on the initiative or at the request of` | tests-art-70 §Art 70(1): the Board has each task, §Art 70(1): who sets a task in motion |
| Art 70(1)(g) (873) | guidelines, recommendations and best practices "in accordance with point (e) of this paragraph" (so who may set it in motion is open) on establishing personal data breaches and the undue delay (cites Article 33(1) and (2)), and on the particular circumstances in which a controller or a processor is required to notify the personal data breach | fork F70-13 | art-70 `Art 70(1) the Board has the task` (the constructor of point (g)), `Art 70(1) the Board acts on the initiative or at the request of` | tests-art-70 §Art 70(1): the Board has each task, §Art 70(1): who sets a task in motion |
| Art 70(1)(h) (874) | guidelines, recommendations and best practices "in accordance with point (e) of this paragraph" (so who may set it in motion is open) on when a personal data breach is likely to result in a high risk (cites Article 34(1)) | fork F70-13 | art-70 `Art 70(1) the Board has the task` (the constructor of point (h)), `Art 70(1) the Board acts on the initiative or at the request of` | tests-art-70 §Art 70(1): the Board has each task, §Art 70(1): who sets a task in motion |
| Art 70(1)(i) (875) | guidelines, recommendations and best practices "in accordance with point (e) of this paragraph" (so who may set it in motion is open) on transfers based on binding corporate rules (cites Article 47) | fork F70-13 | art-70 `Art 70(1) the Board has the task` (the constructor of point (i)), `Art 70(1) the Board acts on the initiative or at the request of` | tests-art-70 §Art 70(1): the Board has each task, §Art 70(1): who sets a task in motion |
| Art 70(1)(j) (876) | guidelines, recommendations and best practices "in accordance with point (e) of this paragraph" (so who may set it in motion is open) on transfers on the basis of Article 49(1) | fork F70-13 | art-70 `Art 70(1) the Board has the task` (the constructor of point (j)), `Art 70(1) the Board acts on the initiative or at the request of` | tests-art-70 §Art 70(1): the Board has each task, §Art 70(1): who sets a task in motion |
| Art 70(1)(k) (877) | guidelines for supervisory authorities on measures (Article 58(1), (2), (3)) and administrative fines (Article 83) | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (k)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(l) (878-880) | (corrected by the corrigendum; lines 878 and 880 are the markers `▼C1` and `▼B`) review the practical application of the guidelines, recommendations and best practices | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (l)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(m) (881) | guidelines, recommendations and best practices "in accordance with point (e) of this paragraph" (so who may set it in motion is open) on common procedures for reporting infringements by natural persons (cites Article 54(2)) | fork F70-13 | art-70 `Art 70(1) the Board has the task` (the constructor of point (m)), `Art 70(1) the Board acts on the initiative or at the request of` | tests-art-70 §Art 70(1): the Board has each task, §Art 70(1): who sets a task in motion |
| Art 70(1)(n) (882) | encourage the drawing-up of codes of conduct and the establishment of data protection certification mechanisms and seals and marks | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (n)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(o) (883-884) | (corrected by the corrigendum; line 883 is the marker `▼C1`) approve the criteria of certification and maintain a public register of certification mechanisms and data protection seals and marks pursuant to Article 42(8) and of the certified controllers or processors established in third countries pursuant to Article 42(7) | fork F70-5 | art-70 `Art 70(1) the Board has the task` (the constructor of point (o)), `Art 70(1)(o) the Board's public register is to hold the entry` | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(p) (885-886) | (corrected by the corrigendum) approve the requirements referred to in Article 43(3) with a view to the accreditation of certification bodies; line 886 is the marker `▼B` | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (p)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(q) (887) | provide the Commission with an opinion on the certification requirements referred to in Article 43(8) | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (q)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(r) (888) | provide the Commission with an opinion on the icons referred to in Article 12(7) | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (r)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(s) (889) | first sentence: provide the Commission with an opinion for the assessment of the adequacy of the level of protection in a third country or international organisation | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (s)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(s) second sentence (889) | "To that end, the Commission shall provide the Board with all necessary documentation, including correspondence with the government of the third country ..." | fork F70-9 | art-70 `Art 70(1)(s) the Commission provides the Board with all necessary documentation`, `Art 70(1)(s) the Commission must provide the Board with all necessary documentation` | tests-art-70 §Art 70(1)(s) |
| Art 70(1)(t) (890) | opinions on draft decisions of supervisory authorities (Article 64(1)), on matters submitted (Article 64(2)), and binding decisions pursuant to Article 65, including in the cases of Article 66 | fork F70-3, F70-6 | art-70 `Art 70(1) the Board has the task` (three constructors), `Art 70(1)(t) Article 70(1) names the output of the task a binding decision pursuant to Article 65` | tests-art-70 §Art 70(1): the Board has each task, §whether Article 70(1) names the output of a task a binding decision pursuant to Article 65 |
| Art 70(1)(u) (891) | promote the cooperation and the effective bilateral and multilateral exchange of information and best practices between the supervisory authorities | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (u)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(v) first part (892) | promote common training programmes and facilitate personnel exchanges between the supervisory authorities | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (v)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(v) second part (892) | "and, where appropriate, with the supervisory authorities of third countries or with international organisations" | fork F70-10 | art-70 `Art 70(1)(v) the Board facilitates personnel exchanges with the supervisory authorities of third countries or with international organisations where appropriate` | tests-art-70 §Art 70(1)(v) |
| Art 70(1)(w) (893) | promote the exchange of knowledge and documentation on data protection legislation and practice with data protection supervisory authorities worldwide | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (w)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(x) (894) | opinions on codes of conduct drawn up at Union level pursuant to Article 40(9) | encoded | art-70 `Art 70(1) the Board has the task` (the constructor of point (x)) | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(1)(y) (895) | maintain a publicly accessible electronic register of decisions taken by supervisory authorities and courts on issues handled in the consistency mechanism | fork F70-5 | art-70 `Art 70(1) the Board has the task` (the constructor of point (y)), `Art 70(1)(y) the Board's publicly accessible electronic register is to hold the decision` | tests-art-70 §Art 70(1): the Board has each task |
| Art 70(2) (896) | where the Commission requests advice, it may indicate a time limit, taking into account the urgency of the matter | fork F70-7 | art-70 `Art 70(2) the Commission may indicate a time limit`, `Art 70(2) the Commission may indicate a time limit when it requests advice from the Board` | tests-art-70 §Art 70(2) |
| Art 70(3) (897) | the Board shall forward its opinions, guidelines, recommendations and best practices to the Commission and to the committee referred to in Article 93 and make them public | fork F70-8 | art-70 `Art 70(3) the Board forwards its output ...`, `Art 70(3) the Board is to make the output public`, `Art 70(3) the Board must forward ...` | tests-art-70 §Art 70(3) |
| Art 70(4) first sentence (898) | where appropriate, consult interested parties and give them the opportunity to comment within a reasonable period | fork F70-11 | art-70 `Art 70(4) the Board consults interested parties and gives them the opportunity to comment within a reasonable period`, `Art 70(4) the Board must consult ...` | tests-art-70 §Art 70(4) |
| Art 70(4) second sentence (898) | without prejudice to Article 76, make the results of the consultation procedure publicly available | fork F70-4 | art-70 `Art 70(4) the Board makes the results of the consultation procedure publicly available`, `Art 70(4) the Board must make the results ...` | tests-art-70 §Art 70(4) |
| Art 71 heading (899-900) | "Article 71 / Reports" | inert (1): heading |  |  |
| Art 71(1) first sentence, first limb (901) | the Board shall draw up an annual report regarding the protection of natural persons with regard to processing in the Union | fork F71-2 | art-71 `Art 71(1) the Board draws up an annual report ...`, `Art 71(1) the Board must draw up an annual report` | tests-art-71 §Art 71(1): the annual report is drawn up |
| Art 71(1) first sentence, second limb (901) | "and, where relevant, in third countries and international organisations" | fork F71-3 | art-71 `Art 71(1) the annual report covers processing in third countries and international organisations where relevant` | tests-art-71 §Art 71(1): third countries and international organisations |
| Art 71(1) second sentence (901) | the report shall be made public and be transmitted to the European Parliament, to the Council and to the Commission | fork F71-1 | art-71 `Art 71(1) the annual report is made public and transmitted ...`, `Art 71(1) the Board must make the annual report public and transmit it ...` | tests-art-71 §Art 71(1): the report is made public and transmitted |
| Art 71(2) (902) | the annual report shall include a review of the practical application of the guidelines, recommendations and best practices referred to in point (l) of Article 70(1) as well as of the binding decisions referred to in Article 65 | encoded | art-71 `Art 71(2) the annual report includes a review ...` | tests-art-71 §Art 71(2) |
| Art 72 heading (903-904) | "Article 72 / Procedure" | inert (1): heading |  |  |
| Art 72(1) (905) | decisions by a simple majority of its members, unless otherwise provided for in this Regulation | fork F72-1, F72-3 | art-72 `Art 72(1) the votes in favour are a simple majority of the members of the Board`, `Art 72(1) the Board takes the decision by a simple majority of its members` | tests-art-72 §Art 72(1) |
| Art 72(2) first half (906) | the Board shall adopt its own rules of procedure by a two-thirds majority of its members | fork F72-2 | art-72 `Art 72(2) the votes in favour are a two-thirds majority of the members of the Board`, `Art 72(2) the Board adopts its own rules of procedure by a two-thirds majority of its members` | tests-art-72 §Art 72(2) |
| Art 72(2) second half (906) | "and organise its own operational arrangements" | inert (2): the Board's own organisation |  |  |
| Art 73 heading (907-908) | "Article 73 / Chair" | inert (1): heading |  |  |
| Art 73(1) (909) | the Board elects a chair and two deputy chairs from amongst its members by simple majority | inert (2): staffing (the Board's officers) |  |  |
| Art 73(2) (910) | the term of office of the Chair and the deputy chairs is five years, renewable once | inert (2): staffing (the Board's officers) |  |  |
| Art 74 heading (911-912) | "Article 74 / Tasks of the Chair" | inert (1): heading |  |  |
| Art 74(1) chapeau (913) | the Chair shall have the following tasks | inert (2): the Chair's own office |  |  |
| Art 74(1)(a) (914) | convene the meetings of the Board and prepare its agenda | inert (2): the Board's own organisation |  |  |
| Art 74(1)(b) (915) | notify decisions adopted by the Board pursuant to Article 65 to the lead supervisory authority and the supervisory authorities concerned | encoded | art-74 `Art 74(1)(b) the Chair notifies the decision ...`, `Art 74(1)(b) the Chair must notify ...` | tests-art-74 §Art 74(1)(b) |
| Art 74(1)(c) (916) | ensure the timely performance of the tasks of the Board, in particular in relation to the consistency mechanism | inert (2): the Board's own organisation |  |  |
| Art 74(2) (917) | the Board lays down the allocation of tasks between the Chair and the deputy chairs in its rules of procedure | inert (2): the Board's own organisation |  |  |
| Art 75 heading (918-919) | "Article 75 / Secretariat" | inert (1): heading |  |  |
| Art 75(1) (920) | the Board has a secretariat, provided by the European Data Protection Supervisor | inert (2): the Board's secretariat and its staffing |  |  |
| Art 75(2) (921) | the secretariat performs its tasks exclusively under the instructions of the Chair | inert (2): the Board's secretariat and its staffing |  |  |
| Art 75(3) (922) | the staff of the European Data Protection Supervisor on Board tasks have separate reporting lines | inert (2): the Board's secretariat and its staffing |  |  |
| Art 75(4) (923) | where appropriate, the Board and the European Data Protection Supervisor establish and publish a Memorandum of Understanding on their cooperation | inert (2): the Board's secretariat and its staffing |  |  |
| Art 75(5) (924) | the secretariat provides analytical, administrative and logistical support to the Board | inert (2): the Board's secretariat and its staffing |  |  |
| Art 75(6) chapeau (925) | the secretariat is responsible in particular for: | inert (2): the Board's secretariat |  |  |
| Art 75(6)(a) (926) | the day-to-day business of the Board | inert (2): the Board's secretariat |  |  |
| Art 75(6)(b) (927) | communication between the members of the Board, its Chair and the Commission | inert (2): the Board's secretariat |  |  |
| Art 75(6)(c) (928) | communication with other institutions and the public | inert (2): the Board's secretariat |  |  |
| Art 75(6)(d) (929) | the use of electronic means for the internal and external communication | inert (2): the Board's secretariat |  |  |
| Art 75(6)(e) (930) | the translation of relevant information | inert (2): the Board's secretariat |  |  |
| Art 75(6)(f) (931) | the preparation and follow-up of the meetings of the Board | inert (2): the Board's secretariat |  |  |
| Art 75(6)(g) (932) | the preparation, drafting and publication of opinions, decisions on the settlement of disputes between supervisory authorities and other texts adopted by the Board | inert (2): the Board's secretariat |  |  |
| Art 76 heading (933-934) | "Article 76 / Confidentiality" | inert (1): heading |  |  |
| Art 76(1) (935) | the discussions of the Board are confidential where the Board deems it necessary, as provided for in its rules of procedure | fork F76-1 | art-76 `Art 76(1) the discussions of the Board are confidential where the Board deems it necessary` | tests-art-76 §Art 76(1) |
| Art 76(2) (936-938) | access to documents submitted to members of the Board, experts and representatives of third parties is governed by Regulation (EC) No 1049/2001; lines 937-938 are the footnote marker `[^3]` and the closing bracket, whose text is at line 1083 | fork F76-2, F76-3 | art-76 `Art 76(2) access to the document is governed by Regulation (EC) No 1049/2001` | tests-art-76 §Art 76(2) |
| CHAPTER VIII heading (939-940) | "CHAPTER VIII / Remedies, liability and penalties" | inert (1): heading (the line range of this part ends at 940; the Chapter is P9's) |  |  |

85 rows of lines 850-940 (the Section 3 heading row at 848-849 is P7's and is not counted): encoded 22, fork 28, inert (1) 10, inert (2) 25.

## Fork register

Each entry: the provision, the function, the readings with the text that licenses each, the one taken, and why.
"Other reading" is what a human reviewer may overrule.
Every entry is assumed, not ruled.

| id | provision and function | readings | taken |
| --- | --- | --- | --- |
| F68-1 | Art 68(6) "In the cases referred to in Article 65"; `Art 68(6) the European Data Protection Supervisor has voting rights on the decision` | A: a scope pointer with no gate word, so outside the cases of Article 65 the paragraph is silent: NOTHING (periods ruling (c)). B: a "where" gate, so outside them JUST FALSE (ruling (b)). B would say the EDPS has no vote outside Article 65 cases, which Article 68(3) (it is a member) does not license. | A |
| F69-1 | Art 69(2) "Without prejudice to requests by the Commission referred to in Article 70(1) and (2)"; `Art 69(2) the Board neither seeks nor takes instructions from anybody` (inputs: instructions sought or taken "other than by a request of the Commission referred to in Article 70(1) or (2)") and the SHANT (actions with the same words, and the permitted act `Art 69(2) act on a request of the Commission referred to in Article 70(1) or (2)`) | A (taken): the saving clause carves the Commission's own requests of that kind out of "instructions"; the carve-out is in the facts about the instruction, not in a fact about the matter, so a Commission request alone is `the duty arises and is met` and is no breach, and instructions sought or taken from anybody else are `the duty arises and is not met` and BREACH even on a matter the Commission requested. B: the clause only preserves the requests and does not say that acting on one is not "taking instructions": a request taken up is an instruction taken, or NOTHING. C (the independent author's, Q16): the clause is an exception to the whole prohibition for an act on a Commission request, so the duty `does not arise` (not `arises and is met`); the three inputs cannot say it, because a Commission request alone has both instruction inputs FALSE, exactly as no instruction at all has, so the author's Q16 and Q17 cannot both pass and Q16 is in the open file. The first run read the clause as switching the whole prohibition off for a matter the Commission requested (refuter B-1, rank 1); that reading is withdrawn. The marker "without prejudice to" is not on the brief's list at all (see "Reading a result"). | A |
| F69-2 | Art 69(2) "in the performance of its tasks or the exercise of its powers"; the same | A: a scope limit with no gate word: outside it NOTHING (ruling (c)); the SHANT stands FULFILLED outside. B: a "where" gate: `the duty does not arise`. | A |
| F69-3 | Art 69(1) "when performing its tasks or exercising its powers pursuant to Articles 70 and 71"; `Art 69(1) the Board acts independently when performing its tasks or exercising its powers pursuant to Articles 70 and 71` and its rule | A (taken): "when" counts as "where" (periods ruling (b) with the delegated ruling (c) of 2026-11-05), so when the Board is not performing a task or exercising a power of Article 70 or 71 the duty does not arise. B: a scope limit with no gate word, NOTHING (the first run's reading, withdrawn after refuter finding B-2). Art 69(2)'s "in the performance of" is not "when" and stays NOTHING (F69-2). | A |
| F70-1 | Art 70(1) "in particular"; `Art 70(1) the Board has the task` | A: the list is open, so a task not listed is NOTHING. B: the 25 points are the Board's only tasks, so JUST FALSE. A is licensed by "in particular" (periods ruling (c) and the brief's list-not-closed kind). Art 40(11) gives the Board a register of codes of conduct that is in no point of Article 70(1) (line 502), which A allows. | A |
| F70-2 | Art 70(1) chapeau "on its own initiative or, where relevant, at the request of the Commission", and point (e) "on its own initiative, on request of one of its members or on request of the Commission"; `Art 70(1) the Board acts on the initiative or at the request of` | A (taken): the Board's own initiative: JUST TRUE for any task; the Commission's request: JUST TRUE for point (e) (no "where relevant") and where relevant for the other tasks, JUST FALSE where it is not relevant (a failed "where" gate, periods ruling (b), split site (ii)); a member's request: JUST TRUE for point (e) only; anyone else (a controller, a data subject), or a member for another task: NOTHING. B: the failed gate is NOTHING (grant ruling limit 1). Points (f), (g), (h), (i), (j) and (m) are the exception: see F70-13 (the first run applied the reading taken here to them too, without saying so; the blind review of 2026-12-22, finding 2). | A, except points (f), (g), (h), (i), (j) and (m) (F70-13) |
| F70-3 | Art 70(1)(t) "issue opinions on draft decisions of supervisory authorities pursuant to the consistency mechanism referred to in Article 64(1), on matters submitted pursuant to Article 64(2) and to issue binding decisions pursuant to Article 65, including in cases referred to in Article 66" | A: three tasks (two kinds of opinion and the binding decisions), because only the last is called "binding". B: one task. The answers differ only for `Art 70(1)(t) Article 70(1) names the output of the task a binding decision pursuant to Article 65` (the first run named it `Art 70(1) the text calls the output of the task binding`; the second run renamed it, and this entry kept the old name until 2026-12-22). | A |
| F70-4 | Art 70(4) second sentence "without prejudice to Article 76"; `Art 70(4) the Board makes the results of the consultation procedure publicly available` and its rule | A: where Article 76 applies to the results, NOTHING (the text does not say which prevails). B: `the duty does not arise` (Article 76 prevails). | A |
| F70-5 | Art 70(1)(o) and (y), the two registers; `Art 70(1)(o) the Board's public register is to hold the entry`, `Art 70(1)(y) the Board's publicly accessible electronic register is to hold the decision` | A: the entries (or decisions) the text names are in the register; any other (a certified controller established in the Union; a certificate of a kind other than those "pursuant to Article 42(8)" and "pursuant to Article 42(7)", a private security certificate say; a decision of another body, or on an issue not handled in the consistency mechanism) is NOTHING, because the text says what the register is "of" without "only". B: JUST FALSE, reading the description as closed. The constructors of `Art 70(1)(o) entry` carry the words "pursuant to Article 42(8)" and "certified pursuant to Article 42(7)" since 2026-12-22 (the blind review, finding 1: the first run offered "a certified controller or processor established in a third country" with the limit dropped, so a controller with a private certificate was told yes). | A |
| F70-6 | Art 70(1) "binding" (point (t) only); `Art 70(1)(t) Article 70(1) names the output of the task a binding decision pursuant to Article 65` | A: JUST TRUE for the binding decisions of point (t) (Article 70(1) names them so); NOTHING for every other output: Article 70(1) is silent whether guidelines, recommendations, best practices, opinions and approvals bind. B: JUST FALSE for guidelines, recommendations and best practices, because by their names they bind no one (the text does not say so). The answer never says who is bound (Article 65(2), line 833, names the supervisory authorities). | A |
| F70-7 | Art 70(2) "Where the Commission requests advice from the Board, it may indicate a time limit, taking into account the urgency of the matter"; `Art 70(2) the Commission may indicate a time limit` and its MAY rule | Gate: A (taken): no request for advice: JUST FALSE (periods ruling (b); a "may" gated by "Where", split site (ii)). B: NOTHING (grant ruling limit 1). Manner: A (taken): a request but the urgency not taken into account: NOTHING (the text does not say what follows). B: JUST TRUE (a manner clause, not a condition). | A both ways |
| F70-8 | Art 70(3) "its opinions, guidelines, recommendations, and best practices"; `Art 70(3) the Board forwards its output ...` | A: an output that is not one of the four (a binding decision of Article 65, say) is NOTHING. B: JUST FALSE (the paragraph is the whole of what the Board forwards and publishes). The same reading is taken by `Art 70(3) the Board is to make the output public`, which the two seats ask. | A |
| F70-9 | Art 70(1)(s) second sentence "To that end, the Commission shall provide the Board with all necessary documentation, including correspondence ..."; `Art 70(1)(s) the Commission provides the Board with all necessary documentation` | Scope: A (taken): with no adequacy opinion to be given, NOTHING ("To that end" ties the sentence to the opinion). B: JUST FALSE. Content: A (taken): "including correspondence" names part of the necessary documentation, so one input carries it. B: two inputs, the correspondence being a second condition. | A both ways |
| F70-10 | Art 70(1)(v) "and, where appropriate, with the supervisory authorities of third countries or with international organisations"; `Art 70(1)(v) the Board facilitates personnel exchanges with the supervisory authorities of third countries or with international organisations where appropriate` | A (taken): "where appropriate" gates only the third-country limb; where it fails `the duty does not arise`. B: it gates the whole of point (v) ("promote common training programmes and facilitate personnel exchanges between the supervisory authorities and, where appropriate, with ..." reads A more naturally, since "and" precedes it); or the failed gate is NOTHING. | A |
| F70-11 | Art 70(4) first sentence "where appropriate"; `Art 70(4) the Board consults interested parties and gives them the opportunity to comment within a reasonable period` and its rule | A: a failed "where appropriate" gate: `the duty does not arise`. B: NOTHING. "interested parties" is undefined (open question 1), so no input names a role. | A |
| F70-12 | Art 70(1)(a) "without prejudice to the tasks of national supervisory authorities"; `Art 70(1)(a) the Board's task takes away a task of a national supervisory authority` | A (taken): a saving clause that leaves those tasks unaffected, so the monitoring takes none away: JUST FALSE. It is not a flat negative ("does not", "shall not", "may not"), and "without prejudice to" is not on the brief's list. B: NOTHING (the clause only preserves the tasks and does not say what the monitoring does to them). | A |
| F70-13 | Art 70(1)(f), (g), (h), (i), (j) and (m) "issue guidelines, recommendations and best practices in accordance with point (e) of this paragraph ..." (lines 872 to 876 and 881), with the chapeau "on its own initiative or, where relevant, at the request of the Commission" (line 866) and point (e) "on its own initiative, on request of one of its members or on request of the Commission" (line 871); `Art 70(1) the Board acts on the initiative or at the request of` | A: "in accordance with point (e)" brings in point (e)'s triggers, so the Commission's request counts with no "where relevant" (JUST TRUE) and a member's request counts (JUST TRUE). B: it governs only the manner of issuing, so the chapeau's "where relevant" stays on the Commission's request (JUST FALSE where it is not relevant, as F70-2) and no member is named (NOTHING). The readings agree on the Board's own initiative and on the Commission's relevant request (JUST TRUE) and on anyone else (NOTHING), and differ on the Commission's request that is not relevant and on a member's request. | Neither: JUST TRUE where A and B agree, NOTHING where they differ (the text does not choose; "not covered", never "no"). The first run applied B to these six points without a fork line (the blind review of 2026-12-22, finding 2: the Commission's request on point (g) came out JUST FALSE where point (e) says yes). Decided by Claude 2026-12-22, pending Meng's review. |
| F71-1 | Art 71(1) second sentence "The report shall be made public and be transmitted ...": passive | A (taken): the Board's duty, because the Board draws the report up (first sentence); a regulative rule is written. B: no party named, as in P1's F24-1: a decision function only. | A |
| F71-2 | Art 71(1) "an annual report" | A (taken): "annual" counts a period but names no date and no deadline, so none is invented: `Art 71(1) the Board must draw up an annual report` has no `WITHIN` and cannot be breached. B: a deadline of one year after the previous report (not stated). | A |
| F71-3 | Art 71(1) "and, where relevant, in third countries and international organisations"; `Art 71(1) the annual report covers processing in third countries and international organisations where relevant` | A: a failed "where relevant" gate: `the duty does not arise`. B: NOTHING. | A |
| F72-1 | Art 72(1) "a simple majority of its members"; `Art 72(1) the votes in favour are a simple majority of the members of the Board` | A (taken): more than half of ALL the members ("of its members"); exactly half is not a majority. B: more than half of the members present or voting (not what the words say). Articles 64(3), 65(3) and 66(4) (lines 815, 834, 843, found by search and read as single lines) say "simple majority of the members of the Board", and Article 65(3) treats "the members of the Board [being] split" as a case for the Chair's vote, which agrees with A. The text does not define "simple majority". | A |
| F72-2 | Art 72(2) "a two-thirds majority of its members"; `Art 72(2) the votes in favour are a two-thirds majority of the members of the Board` | A (taken): at least two thirds of all the members (27 members: 18 votes). B: more than two thirds (27 members: 19). | A |
| F72-3 | Art 72(1) "unless otherwise provided for in this Regulation"; `Art 72(1) the Board takes the decision by a simple majority of its members` | A (taken): `the duty does not arise` when another provision sets the majority (the answer is not "the decision was not validly taken"). B: NOTHING (the answer lies in the other provision). C: JUST FALSE (the "unless" marker), which a caller could misread as "not validly taken"; for that reason the function does not answer a plain BOOLEAN. | A |
| F76-1 | Art 76(1) "The discussions of the Board shall be confidential where the Board deems it necessary, as provided for in its rules of procedure": passive, gated, and referring to a document outside the sources | Party: A (taken): none named, so a decision function only and no regulative rule. B: the Board or its members. Gate: A (taken): a failed "where" gate: `the duty does not arise` (this does NOT say the discussions are open). B: NOTHING. Manner: A (taken): whether the discussions were kept confidential as the rules of procedure provide is one plain input; the rules are not read. B: the duty arises only if the rules of procedure so provide. | A throughout |
| F76-2 | Art 76(2) "shall be governed by Regulation (EC) No 1049/2001"; `Art 76(2) access to the document is governed by Regulation (EC) No 1049/2001` | A (taken): the function says which instrument governs access (JUST TRUE for the three named kinds of recipient, NOTHING for anyone else), not whether access is given, because the Regulation named is outside the sources. B: a function of access given or refused. | A |
| F76-3 | Art 76(2) "Access to documents submitted to members of the Board, experts and representatives of third parties" (line 936); the seat question `Under Article 76(2), as a controller, is access to the document governed by Regulation (EC) No 1049/2001` | A: "experts and representatives of third parties" are those in the work of the Board: the paragraph stands in the Section on the Board, the paragraph before it is about "The discussions of the Board", and the Regulation named is about public access to documents of the Parliament, the Council and the Commission (footnote 3, line 1083). B: any expert and any representative of any third party, because the words do not say "of the Board" after "experts" (a controller's own forensic expert would be one). | A, with NOTHING where the document is not one of the Board's work: the question and its choices now say "submitted, in the work of the Board"; a document given to an expert of the person's own choosing is `someone else`, NOTHING (reading A would say not covered; B would say JUST TRUE). The first run asked "to the person I describe" with no such limit, so a document given to the controller's own expert was told JUST TRUE (the blind review of 2026-12-22, finding 1, second half). Decided by Claude 2026-12-22, pending Meng's review. |

## Jural relations

One row per provision that creates a relation.
"Right" below is a claim unless it says power, privilege or immunity; the correlative is in the next column.
A definition and a scope rule are `none`; a counting rule is a power of the Board (Art 72(1), (2)), and its row says so.
Where the text names no bearer or no holder, the row says "not named" and gives the nearest reading in brackets.

| provision | holder | right, privilege, power or immunity | bearer | correlative | L4 rule |
| --- | --- | --- | --- | --- | --- |
| Art 68(1) 'Board' and legal personality | the Board | a status (the term names it; capacity to hold rights and duties as a legal person), not a relation | | none | art-68 `Art 68(1) the body is the 'Board' of this Regulation`, `Art 68(1) the body has the legal personality ...` |
| Art 68(1) "is hereby established" | the Union (by this Regulation) | power exercised: it creates the Board (inert (2)) | the Board's members | none (an act of constitution, not a continuing relation) | none (inert (2)) |
| Art 68(2) | the Chair | power: to act for the Board, so that the Chair's acts bind the Board ("shall be represented by its Chair"; inert (2)) | the Board | liability (the Board is bound by the Chair's acts) | none (inert (2)) |
| Art 68(3), (4) | the Board | claim to members: the head of one supervisory authority of each Member State and the European Data Protection Supervisor, or their representatives (68(3)); a joint representative where a Member State has more than one authority (68(4)) | each Member State (68(4): "in accordance with that Member State's law") | duty to appoint the joint representative | none (inert (2)) |
| Art 68(5) first sentence, first half | the Commission | claim to take part in the Board's activities and meetings | the Board (its members and Chair) | duty to admit it | art-68 `Art 68(5) the Commission has the right to participate ...` |
| Art 68(5) first sentence, second half | the members of the Board | immunity: the Commission's vote cannot count | the Commission | disability (no power to vote) | art-68 `Art 68(5) the Commission has a voting right ...` (a status; no SHANT is written, since the text says "without voting right" and does not say "shall not vote") |
| Art 68(5) second sentence | the Board | claim that the Commission designates a representative | the Commission | duty | none (inert (2)) |
| Art 68(5) third sentence | the Commission | claim to be told the Board's activities | the Chair | duty | art-68 `Art 68(5) the Chair communicates ...`, `Art 68(5) the Chair must communicate ...` |
| Art 68(6) | the European Data Protection Supervisor | power to vote on decisions that concern the Union institutions' principles and rules which correspond in substance to those of the Regulation, in Article 65 cases | the other members of the Board | liability (the vote counts); outside the power, disability (no power to vote on another decision in an Article 65 case) | art-68 `Art 68(6) ...` |
| Art 69(1) | those whose matters the Board decides (data subjects, controllers, processors, supervisory authorities, the Commission; not named) | claim that the Board acts independently when performing a task or exercising a power of Article 70 or 71 | the Board | duty (a MUST with no deadline: no breach path) | art-69 `Art 69(1) ...` (two) |
| Art 69(2) | the same (not named) | claim that the Board neither seeks nor takes instructions | the Board | duty (a SHANT, with a breach path); anybody else has a disability: no power to instruct the Board | art-69 `Art 69(2) ...` (two) |
| Art 69(2) "Without prejudice to requests by the Commission" | the Commission | privilege to make the requests of Article 70(1) and (2), which the Board may act on without seeking or taking instructions; the privilege is limited to the Commission's own requests of that kind and gives it no power to instruct the Board otherwise | the Board | no-right that the request be barred (the text does not say the Board must grant it) | art-69 (the carve-out in the facts about the instruction and in the actions of the SHANT) |
| Art 70(1) tasks | the Commission for points (b), (c), (q), (r), (s); supervisory authorities for (k); the public for the registers of (o) and (y); not named for the others | claim that the Board performs the task | the Board | duty | art-70 `Art 70(1) the Board has the task` |
| Art 70(1)(t) binding decisions | the Board | power to bind (Article 70(1) names the decisions "binding"); the supervisory authorities bound are named in Article 65(2), line 833, not in this range | the supervisory authorities addressed | liability | art-70 `Art 70(1)(t) Article 70(1) names the output of the task a binding decision pursuant to Article 65` |
| Art 70(1)(a) "without prejudice" | national supervisory authorities | immunity: the Board's monitoring takes none of their tasks away (a saving clause, fork F70-12) | the Board | disability | art-70 `Art 70(1)(a) the Board's task takes away ...` |
| Art 70(1) chapeau, (e), and (f), (g), (h), (i), (j), (m) "in accordance with point (e)" | the Commission "where relevant"; a member of the Board for point (e); for points (f), (g), (h), (i), (j) and (m) the text does not choose whether the Commission's request that is not relevant, or a member's request, is one (fork F70-13) | power to set the Board's task in motion | the Board | liability (the text does not say the Board must act on it) | art-70 `Art 70(1) the Board acts on the initiative or at the request of` |
| Art 70(1)(o), (y) | the public | claim to a public register (of certification mechanisms, seals and marks, certified controllers or processors established in third countries; of decisions in the consistency mechanism) | the Board | duty | art-70 the two register functions |
| Art 70(1)(s) second sentence | the Board | claim to all necessary documentation | the Commission | duty | art-70 `Art 70(1)(s) ...` (two) |
| Art 70(2) | the Commission | power to indicate a time limit when it requests advice (the MAY rule is the power's privilege form: the Board has the no-right that the Commission not indicate one) | the Board | liability (the text does not say the Board must meet it); the Board is the holder of the no-right | art-70 `Art 70(2) ...` (two) |
| Art 70(3) | the Commission, the committee referred to in Article 93, the public | claim to the Board's opinions, guidelines, recommendations and best practices | the Board | duty | art-70 `Art 70(3) ...` (three: forwards and publishes, the publication alone, the duty as a rule) |
| Art 70(4) first sentence | interested parties (undefined; open question 1) | claim to be consulted where appropriate and to comment within a reasonable period | the Board | duty | art-70 `Art 70(4) ... consults ...` (two) |
| Art 70(4) second sentence | the public | claim to the results of the consultation, without prejudice to Article 76 | the Board | duty | art-70 `Art 70(4) ... results ...` (two) |
| Art 71(1) | the European Parliament, the Council, the Commission, the public | claim to an annual report, made public and transmitted | the Board (passive for the second sentence: F71-1) | duty | art-71 `Art 71(1) ...` (four) |
| Art 71(2) | readers of the report | claim that it includes the two reviews | the Board (not named; no regulative rule) | duty | art-71 `Art 71(2) ...` |
| Art 72(1) | the Board | power to take decisions by a simple majority of its members, unless another provision sets another majority | those affected by the decision (supervisory authorities, the Commission, the public) | liability; a failed vote is no decision by that majority (the function's `the duty arises and is not met` means only that the majority was not reached) | art-72 `Art 72(1) ...` (two; the count of members is Art 68(3)'s) |
| Art 72(2) first half | the Board | power to adopt its own rules of procedure by a two-thirds majority of its members | those subject to the rules of procedure (the members, the Chair, the secretariat) | liability | art-72 `Art 72(2) ...` (two) |
| Art 72(2) second half | the Board | power to organise its own operational arrangements (inert (2)) | its members and staff | liability | none (inert (2)) |
| Art 74(1)(b) | the lead supervisory authority and the supervisory authorities concerned | claim to be notified of the Board's decisions pursuant to Article 65 | the Chair | duty | art-74 `Art 74(1)(b) ...` (two) |
| Art 73(1) | the Board | power to elect a chair and two deputy chairs from amongst its members by simple majority | its members | liability (the members are bound by the election) | none (inert (2)) |
| Art 73(2) | the Board | power to renew the term of the Chair and of the deputy chairs once (five years each) | the Chair and the deputy chairs | liability; after a renewal they have a disability (no third term) | none (inert (2)) |
| Art 74(1) chapeau, (a), (c), (2) | the Board | the Chair's tasks (convening and agenda; ensuring the timely performance of the Board's tasks); the allocation of tasks between the Chair and the deputy chairs in the rules of procedure | the Chair, the deputy chairs | duty; liability | none (inert (2)) |
| Art 75(1) | the Board | claim to a secretariat provided by the European Data Protection Supervisor | the European Data Protection Supervisor | duty | none (inert (2)) |
| Art 75(2) | the Chair | power to instruct the secretariat (it works "exclusively under the instructions of the Chair") | the secretariat; anyone else has a disability (no power to instruct it) | liability (to the Chair's instructions); disability | none (inert (2)) |
| Art 75(3) | the Board | claim that the staff of the European Data Protection Supervisor on the Board's tasks have separate reporting lines | the European Data Protection Supervisor | duty | none (inert (2)) |
| Art 75(4) | the Board and the European Data Protection Supervisor (and the public, to whom the Memorandum of Understanding is published) | claim, where appropriate, to a published Memorandum of Understanding on their cooperation | the Board and the European Data Protection Supervisor (each owes it to the other) | duty (gated by "where appropriate") | none (inert (2)) |
| Art 75(5), (6) | the Board | claim to analytical, administrative and logistical support, and to the seven responsibilities of (a) to (g) | the secretariat | duty | none (inert (2)) |
| Art 76(1) | the Board (and, in practice, whoever's matter is discussed; not named) | claim that its discussions are confidential where it deems it necessary | those present at the discussions (not named: F76-1) | duty | art-76 `Art 76(1) ...` |
| Art 76(2) | a person seeking access to a document submitted to a member, an expert or a representative of a third party | claim that access is governed by Regulation (EC) No 1049/2001 (the content of any right of access is in that Regulation, outside the sources) | the holder of the document (not named) | duty to apply Regulation (EC) No 1049/2001 to the request (content outside the sources) | art-76 `Art 76(2) ...` (which instrument governs only) |

## Marginal readings for a lawyer

Rule (a): a failed "if" counts as the text's no, clause by clause, within the provision that holds the "if" (an inference).
Rule (b): a prohibition or grant limited by its own wording does not count as no, so the answer is NOTHING.
Periods ruling (b) and (c) of 2026-11-05 (the Guide, which governs the brief where they differ): a failed "where" gives JUST FALSE, and "when", "upon" and "whenever" count as "where".

**Branches that rest on (a) or on a failed "where" gate or an exception clause (JUST FALSE, or `the duty does not arise`), other reading: NOTHING.**
- Art 70(1) the Board acts on the initiative or at the request of: the Commission's request where it is not relevant, JUST FALSE ("where relevant"; fork F70-2), except for points (f), (g), (h), (i), (j) and (m), where it is NOTHING (fork F70-13).
- Art 70(2) the Commission may indicate a time limit: no request for advice, JUST FALSE ("Where the Commission requests advice"; fork F70-7).
- Art 70(1)(v) third-country limb: not appropriate, `the duty does not arise` (fork F70-10).
- Art 70(4) first sentence: not appropriate, `the duty does not arise` (fork F70-11).
- Art 71(1) second limb: not relevant, `the duty does not arise` (fork F71-3).
- Art 76(1): the Board does not deem it necessary, `the duty does not arise` (fork F76-1).
- Art 72(1): another provision sets the majority, `the duty does not arise` ("unless otherwise provided"; fork F72-3).
- Art 69(1): the Board is not performing a task or exercising a power of Article 70 or 71, `the duty does not arise` (a failed "when" gate counts as "where"; fork F69-3; the first run answered NOTHING).
- "Without prejudice to" read as a saving clause (the phrase is on neither list): Art 69(2) (a Commission request of the kind named is not an instruction sought or taken; fork F69-1), Art 70(1)(a) (the Board's monitoring takes none of the national authorities' tasks away, `JUST FALSE`; fork F70-12), Art 70(4) second sentence (NOTHING where Article 76 applies; fork F70-4).
- An unmet "shall", the provision's own question (split site (i)): Art 68(5) third sentence, Art 70(1)(s), Art 70(3), Art 71(1) (two functions: drawn up; made public and transmitted), Art 71(2), Art 72(2), Art 74(1)(b): `JUST FALSE`; Art 69(1), Art 69(2), Art 70(1)(v), Art 70(4) (two), Art 71(1) second limb, Art 72(1) (the required majority was not reached), Art 76(1): `the duty arises and is not met`.

**Branches that rest on (b) (NOTHING), other reading: JUST FALSE.**
Art 68(1) for a body other than the Board (both functions); Art 68(6) outside the cases of Article 65 (F68-1); Art 69(2) outside the Board's tasks and powers (F69-2); Art 70(1) for a task not listed (F70-1), for a member's request on a task other than (e) and for anyone else's request (F70-2), for the Commission's request that is not relevant and for a member's request on points (f), (g), (h), (i), (j) and (m) (F70-13: two readings, JUST TRUE or JUST FALSE for the first and JUST TRUE for the second), the whole `Art 70(1)(t) Article 70(1) names the output of the task a binding decision pursuant to Article 65` but for point (t)'s binding decisions (F70-6), the register entries and decisions the text does not name (F70-5); Art 70(1)(s) with no adequacy opinion (F70-9); Art 70(2) when the urgency is not taken into account (F70-7); Art 70(3) for an output not named (F70-8); Art 70(4) second sentence with no consultation or where Article 76 applies (F70-4); Art 74(1)(b) for a decision not pursuant to Article 65; Art 76(2) for a document submitted to anyone else (F76-2), among them an expert of one's own choosing outside the work of the Board (F76-3; the other reading says JUST TRUE).

**Branches that rest on a closing word read as no (JUST FALSE), other reading: NOTHING.**
Art 68(6) "only on decisions which concern ..." (a grant closed with "only"; grant ruling limit 2).

## Split sites (your part)

Two questions the Guide leaves to me, decided site by site on the text's own words.
A site is a decision function of the 32 (the two BOOLEAN counting rules of Article 72 and the 30 other `MAYBE` functions: 32 in all; the 11 regulative rules are not counted).
The counts below were recounted from the files with `notes/branches.py`, which lists the answers each decision function gives.

**(i) An unmet element of an infringement: JUST FALSE or NOTHING?**
16 sites: 8 answer `JUST FALSE` for an unmet duty and 8 answer `the duty arises and is not met` (8 + 8 = 16); the 5 and the 6 below are counted within those 16, not in addition.
Art 72(1) is one of the 16: its `the duty arises and is not met` means only that the required majority was not reached (a vote that fails is not an infringement; the function keeps the form so that P7 can take it, and PLAN-P8.md section 4.2 says so).
`JUST FALSE`, other reading NOTHING, 8: Art 68(5) third sentence (Chair); Art 70(1)(s) second sentence; Art 70(3); Art 71(1) first limb; Art 71(1) second sentence; Art 71(2); Art 72(2); Art 74(1)(b).
`the duty arises and is not met`, other reading NOTHING, 8: Art 69(1); Art 69(2); Art 70(1)(v) third-country limb; Art 70(4) first sentence; Art 70(4) second sentence; Art 71(1) second limb; Art 72(1); Art 76(1).
Also a NOTHING branch (the element is outside the provision's own scope; other reading JUST FALSE or `the duty does not arise`), 5: Art 69(2); Art 70(1)(s); Art 70(3); Art 70(4) second sentence (two branches); Art 74(1)(b).
Also `the duty does not arise` (a "where", "when" or "unless" gate or exception fails; other reading NOTHING), 6: Art 69(1) (fork F69-3); Art 70(1)(v); Art 70(4) first sentence; Art 71(1) second limb; Art 72(1); Art 76(1).

**(ii) A grant or "may" gated by "where", "when", "upon", "only", "in the cases":**
3 sites: Art 68(6), Art 70(1) initiative, Art 70(2); 3 have a `JUST FALSE` branch and 2 a NOTHING branch (Art 68(6) and Art 70(2) have both), so 3 + 2 - 2 = 3.
`JUST FALSE`, other reading NOTHING, 3: Art 68(6) when the decision does not concern the Union institutions' corresponding rules ("only"; grant ruling limit 2); Art 70(1) the Commission's request where it is not relevant ("where relevant"; fork F70-2; not for points (e), (f), (g), (h), (i), (j) and (m)); Art 70(2) with no request for advice ("Where"; fork F70-7).
NOTHING, other reading JUST FALSE, 2: Art 68(6) outside the cases of Article 65 (F68-1); Art 70(2) when the urgency is not taken into account (F70-7).
Art 70(1) initiative also has NOTHING branches (a member's request for a task other than (e), and anyone else's: the text is silent on who else may ask, fork F70-2; and, for points (f), (g), (h), (i), (j) and (m), the Commission's request that is not relevant and a member's request: the text does not choose between two readings, fork F70-13), which are not the gate's.
Art 70(1)(v) and Art 70(4) first sentence ("where appropriate") gate a duty, not a grant, and are counted under (i).

## Rules with no breach path (your part)

A `MUST` with no time limit and no consequence stated can only stand or be fulfilled; no `#TRACE` can show it breached, and no deadline or consequence has been invented.
Each is traced to FULFILLED (the party does the act) and to the standing obligation (`WAITUNTIL 1000`), and to FULFILLED when its gate fails where it has one.
Of the 11 regulative rules, 10 have no breach path (9 `MUST` rules and one `MAY`); one has (the `SHANT` of Article 69(2)).
P8 writes no trace in a layer-1 module; all 35 traces are in the tests files (`tests-art-68` 2, `-69` 9, `-70` 16, `-71` 4, `-74` 4; `tests-art-72` and `-76` have none, since they have no regulative rule).
Each trace's result was read from the diagnostics (`notes/run-view.py --traces`) and compared with its comment.

| rule | provision | what the traces give |
| --- | --- | --- |
| `Art 68(5) the Chair must communicate to the Commission the activities of the Board` | Art 68(5) third sentence | FULFILLED; standing |
| `Art 69(1) the Board must act independently when performing its tasks or exercising its powers pursuant to Articles 70 and 71` | Art 69(1) | FULFILLED; standing; FULFILLED when the Board is not performing a task or exercising a power of Article 70 or 71 |
| `Art 70(1)(s) the Commission must provide the Board with all necessary documentation` | Art 70(1)(s) second sentence | FULFILLED; standing; FULFILLED when there is no adequacy opinion |
| `Art 70(3) the Board must forward its opinions, guidelines, recommendations and best practices to the Commission and to the committee and make them public` | Art 70(3) | FULFILLED (three acts); the third act still standing after two; all three standing; FULFILLED when the Board has adopted none of the four (the gate) |
| `Art 70(4) the Board must consult interested parties and give them the opportunity to comment within a reasonable period` | Art 70(4) first sentence | FULFILLED; standing; FULFILLED when not appropriate |
| `Art 70(4) the Board must make the results of the consultation procedure publicly available` | Art 70(4) second sentence | FULFILLED; standing; FULFILLED when Article 76 applies |
| `Art 71(1) the Board must draw up an annual report` | Art 71(1) first sentence | FULFILLED; standing |
| `Art 71(1) the Board must make the annual report public and transmit it to the European Parliament, to the Council and to the Commission` | Art 71(1) second sentence | FULFILLED (four acts); the transmission to the Council still standing after three |
| `Art 74(1)(b) the Chair must notify the decision to the lead supervisory authority and the supervisory authorities concerned` | Art 74(1)(b) | FULFILLED (both); the notification to the authorities concerned still standing after one; both standing; FULFILLED when not pursuant to Article 65 |

Not listed because it is a permission, which cannot be breached: `Art 70(2) the Commission may indicate a time limit when it requests advice from the Board` (FULFILLED when the Commission indicates one; the open permission when it does not; FULFILLED when there is no request for advice).
**A rule with a breach path:** `Art 69(2) the Board shall neither seek nor take instructions from anybody` is a `SHANT` over two acts; the act itself is the breach, with no deadline needed.
Its traces reach `DEONTIC BREACHED` when the Board takes instructions from somebody other than by a Commission request and when it seeks them (2 traces) and when it acts on a Commission request AND takes instructions from somebody else on the same matter (1 trace: a Commission request is no licence to take other instructions); the prohibition stands, unbroken, when the Board does nothing and when it only acts on a Commission request of the kind named (2 traces); and stands `FULFILLED` when the Board is not performing its tasks or exercising its powers (1 trace).

## What the stable binary does not accept

Binary 1.6.112 (main), measured on 2026-11-26 while writing P8; measured again on 2026-12-22 on main 1.7.119 (`48f25ea`) after the fix round (the new `AND (task EQUALS ... OR task EQUALS ...)` condition of `Art 70(1) the Board acts on the initiative or at the request of` and the other changes of that round gave the same counts on main as on the two unstable builds: "What check.sh prints").
Nothing I wrote was rejected by the binary, and no construct that the dialect table says main rejects was used.
Accepted, measured: a function with no `GIVEN` (`GIVETH A MAYBE BOOLEAN` and a name with `MEANS JUST TRUE`); `IF ... THEN FULFILLED ELSE (rule) RAND (rule)` as the body of a function answering a `DEONTIC`; `RAND` of three and of four `MUST`s; a `RAND` of two `SHANT`s; two `@ref` lines in one block (Article 76(2), the second for footnote 3); a `MAYBE` of the keel's `Duty outcome` with the three constructors as `JUST `the duty arises and is met``.
Silent (the answer is wrong and nothing is reported):
- A one-line `NOT a OR b` reads as `NOT (a OR b)` with no error (PLAN-P1.md section 5; I did not need to re-measure it); every `NOT` in P8's files is bracketed.
- A `#TRACE` is not counted by `check.sh`: each result was read from the diagnostics, and the mutants that change only a trace were killed by comparing trace results.
- `ROR` in place of `RAND` in a rule of `MUST`s or `SHANT`s is accepted with no warning and changes the trace (four of the 47 mutants are of this kind, and four more drop the gate of a regulative rule; each of those eight was killed by a changed trace and by no assertion).
- An event in a `#TRACE` that is the right party's action but that no rule of the trace names (the Board DOES `Art 69(2) act on a request of the Commission referred to in Article 70(1) or (2)`, which the SHANT does not prohibit) is accepted with no error and leaves the obligation standing, unbroken: measured on 1.6.112 in `tests-art-69` (it is how that test shows a Commission request alone is no breach).
- An input named in an action: `skills/writing-l4-rules/references/dialects.md` (line 118) says main DEGRADES, not rejects: it accepts it and reads a fresh name that matches any payload, so paying a stranger fulfils the obligation.  P8 names no input in an action (its actions are constructors with no fields), so it is not affected; I did not measure it.
Loud (the binary stops with an error):
- A `DEONTIC` result cannot be asserted (`eval/unsupported-equality`, PLAN-P1.md section 5); the regulative rules are traced and their gates asserted.
- `srcrefs.py` refuses a quote line that has no text: the footnote marker lines 937 and 938 (`[^3]` and `).`) cannot be quoted, and the footnote's text at line 1083 is quoted instead.
Not tried, because the dialect table says main rejects them: `REFUSE`, `#ASSERT REFUSED`, `BECAUSE` outside `LEST BREACH`, a section `GIVEN`, `TYPICALLY`, sets, an opaque `DECLARE`, `YMD`, `@lang`, `@nonexhaustive`.
Where a skill describes a construct main rejects, the binary governs, and P8 did not use the construct.

## What check.sh prints

The final runs, 2026-12-22 (after the fix round), over the whole folder, including the lead's two independent test files, `JL4_LIBRARY_PATH` unset: one run of the unstable prerelease of 2026-12-18 against main 1.7.119 (target `main`, so every module is run with both and the counts compared), and one run of the unmerged build of the next unstable (`L4_TARGET=unstable`).
Their totals, read from the output below:

- the unstable prerelease of 2026-12-18 against main 1.7.119, target main: 27 modules, 767 assertions satisfied, 7 failed, 0 refused, 7 errors (each failed assertion is also an error)
- the unmerged build of the next unstable, target unstable: 27 modules, 767 assertions satisfied, 7 failed, 0 refused, 7 errors (each failed assertion is also an error)

The first run of 2026-11-26 was on main 1.6.112 alone (`L4_TARGET=unstable`) and gave 717 satisfied, 7 failed and 0 refused over 27 modules before this round; the lead ran both builds (see "Independent test pass and adversarial review" below).

```
== the unstable prerelease of 2026-12-18 against main 1.7.119, target main
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.119 (main, 48f25ea, 2026-12-20)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
gdpr-core-2.l4                                 0         0       0        0         0 |      0         0       0        0  same
gdpr-core.l4                                   0         0       0        0         0 |      0         0       0        0  same
gdpr-definitions-2-tests.l4                    0       201       0        0         0 |      0       201       0        0  same
gdpr-definitions-2.l4                          0         0       0        0         0 |      0         0       0        0  same
gdpr-definitions-tests.l4                      0       121       0        0         0 |      0       121       0        0  same
gdpr-definitions.l4                            0         0       0        0         0 |      0         0       0        0  same
P8-art-68.l4                                   0         0       0        0         0 |      0         0       0        0  same
P8-art-69.l4                                   0         0       0        0         0 |      0         0       0        0  same
P8-art-70.l4                                   0         0       0        0         0 |      0         0       0        0  same
P8-art-71.l4                                   0         0       0        0         0 |      0         0       0        0  same
P8-art-72.l4                                   0         0       0        0         0 |      0         0       0        0  same
P8-art-74.l4                                   0         0       0        0         0 |      0         0       0        0  same
P8-art-76.l4                                   0         0       0        0         0 |      0         0       0        0  same
P8-cases-mirror.l4                             0        12       0        0         0 |      0        12       0        0  same
P8-cases-seat-controller.l4                    0        20       0        0         0 |      0        20       0        0  same
P8-cases-seat-subject.l4                       0        12       0        0         0 |      0        12       0        0  same
P8-seat-controller.l4                          0         0       0        0         0 |      0         0       0        0  same
P8-seat-subject.l4                             0         0       0        0         0 |      0         0       0        0  same
P8-tests-art-68.l4                             0        14       0        0         0 |      0        14       0        0  same
P8-tests-art-69.l4                             0        10       0        0         0 |      0        10       0        0  same
P8-tests-art-70.l4                             0       147       0        0         0 |      0       147       0        0  same
P8-tests-art-71.l4                             0        18       0        0         0 |      0        18       0        0  same
P8-tests-art-72.l4                             0        23       0        0         0 |      0        23       0        0  same
P8-tests-art-74.l4                             0         6       0        0         0 |      0         6       0        0  same
P8-tests-art-76.l4                             0         8       0        0         0 |      0         8       0        0  same
tests-independent-p8-open.l4                   7         0       7        0         7 |      7         0       7        0  same
tests-independent-p8.l4                        0       175       0        0         0 |      0       175       0        0  same
TOTAL (27 modules)                             7       767       7        0           |      7       767       7        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
exit 0

== the unmerged build of the next unstable, target unstable
check.sh: the target is unstable, so the main check was skipped.
module                                    errors satisfied  failed  refused  expected
gdpr-core-2.l4                                 0         0       0        0         0
gdpr-core.l4                                   0         0       0        0         0
gdpr-definitions-2-tests.l4                    0       201       0        0         0
gdpr-definitions-2.l4                          0         0       0        0         0
gdpr-definitions-tests.l4                      0       121       0        0         0
gdpr-definitions.l4                            0         0       0        0         0
P8-art-68.l4                                   0         0       0        0         0
P8-art-69.l4                                   0         0       0        0         0
P8-art-70.l4                                   0         0       0        0         0
P8-art-71.l4                                   0         0       0        0         0
P8-art-72.l4                                   0         0       0        0         0
P8-art-74.l4                                   0         0       0        0         0
P8-art-76.l4                                   0         0       0        0         0
P8-cases-mirror.l4                             0        12       0        0         0
P8-cases-seat-controller.l4                    0        20       0        0         0
P8-cases-seat-subject.l4                       0        12       0        0         0
P8-seat-controller.l4                          0         0       0        0         0
P8-seat-subject.l4                             0         0       0        0         0
P8-tests-art-68.l4                             0        14       0        0         0
P8-tests-art-69.l4                             0        10       0        0         0
P8-tests-art-70.l4                             0       147       0        0         0
P8-tests-art-71.l4                             0        18       0        0         0
P8-tests-art-72.l4                             0        23       0        0         0
P8-tests-art-74.l4                             0         6       0        0         0
P8-tests-art-76.l4                             0         8       0        0         0
tests-independent-p8-open.l4                   7         0       7        0         7
tests-independent-p8.l4                        0       175       0        0         0
TOTAL (27 modules)                             7       767       7        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
exit 0
```

- P8's own files (every file whose name begins `P8-`): see the counts below; none of its modules expects a failed assertion.
  The lead's `tests-independent-p8-open.l4` expects 7 failed assertions (open readings, see below), and `check.sh`'s `expected_failed` has a line for it (the line for `tests-independent-open.l4`, a file that is not in this folder, was removed on 2026-12-22).
  The 7 are 6 distinct assertions: Q89 and Q183 are the same call with the same expected value (lines 39 and 41 of the file), and Q16 has the inputs of the passing Q17 (see "Independent test pass").
- `srcrefs.py check --refs` and `--strict` over every `.l4` file in this folder: `--refs`: srcrefs check: 119 src: lines, 80 runs, 80 locators, 0 problems; `--strict`: srcrefs check: 119 src: lines, 80 runs, 80 locators, 0 problems
- `notes/check-kinds.py`: FALSE-kind tags: 27; NOTHING-kind tags: 19; quoted pieces not verbatim: 0
- `check.sh` counts no trace.
  All 35 `#TRACE` directives (in the tests files) were run on the main build 1.6.112 on 2026-11-26 and each result was read against its comment: all 35 comments agreed.
  The fix round of 2026-12-22 changed no regulative rule and added no trace; the trace results that were compared again are listed under "What review changed (fix round after the blind review, 2026-12-22)", bullet "Traces".
- The `Warning | [Import Resolution]` lines `l4` prints on this machine are not diagnostics of the modules and `check.sh` does not count them (see "What is encoded").
- There is no `encoding.json` in this deposit.

Counts of the P8 files (written by `notes/count.py`; `#ASSERT` and `#TRACE` are lines that start so; `DEONTIC` is the number of regulative rules; `MEANS` is the number of definitions of a function or a constant (a seat question's `DECIDE` counts as one); the tags are `-- FALSE-kind` and `-- NOTHING-kind` comments):

```
file                        #ASSERT  #TRACE  DEONTIC  MEANS  FALSE-k  NOTH-k  @ref
P8-art-68.l4                      0       0        1      7        3       3     7
P8-art-69.l4                      0       0        2      4        3       1     4
P8-art-70.l4                      0       0        5     18       10      13    19
P8-art-71.l4                      0       0        2      6        5       0     6
P8-art-72.l4                      0       0        0      4        3       0     4
P8-art-74.l4                      0       0        1      2        1       1     2
P8-art-76.l4                      0       0        0      2        2       1     3
P8-cases-mirror.l4               12       0        0      0        0       0     0
P8-cases-seat-controller.l4       20       0        0      0        0       0     0
P8-cases-seat-subject.l4         12       0        0      0        0       0     0
P8-seat-controller.l4             0       0        0      6        0       0     0
P8-seat-subject.l4                0       0        0      4        0       0     0
P8-tests-art-68.l4               14       2        0      0        0       0     0
P8-tests-art-69.l4               10       9        0      0        0       0     0
P8-tests-art-70.l4              147      16        0      0        0       0     0
P8-tests-art-71.l4               18       4        0      0        0       0     0
P8-tests-art-72.l4               23       0        0      0        0       0     0
P8-tests-art-74.l4                6       4        0      0        0       0     0
P8-tests-art-76.l4                8       0        0      0        0       0     0
TOTAL                           270      35       11     53       27      19    45
```

## What review changed (second run, 2026-11-26)

The lead's independent test author and adversarial refuter went through the first run; this is what changed, so that a later editor does not silently undo a repair.
Ids are the refuter's (`lead/refuter-findings.md`).
- **B-1 (rank 1), Art 69(2).** The first run read the saving clause as switching the whole prohibition off for a matter the Commission requested, so the Board could seek and take instructions from anybody on such a matter.
  The decision function now takes three inputs (performing; instructions sought, and taken, "other than by a request of the Commission referred to in Article 70(1) or (2)"); the SHANT's gate on the matter is gone, its two actions carry the same words, and a third constructor `Art 69(2) act on a request of the Commission referred to in Article 70(1) or (2)` is the one act the clause leaves alone.
  The assertion that said `the duty does not arise` "whether the Board has acted on it or not" and the trace that said FULFILLED "even if the Board takes it up" were wrong on the text and are replaced.
- **B-2 (rank 1 under the Guide), Art 69(1).** A failed "when" gate answers `the duty does not arise` and the function answers `MAYBE Duty outcome` (fork F69-3); it answered NOTHING.
- **New rank 2, Art 69(1)** is a "shall" naming party and act: a regulative rule and three traces were added.
- **B-5, Art 70(3).** The rule is gated on the Board having adopted an opinion, guideline, recommendation or best practice; one trace added.
- **A-1, Art 70(1) binding.** The function and the two seat questions were renamed to ask what they answer (JUST TRUE where Article 70(1) names the output a binding decision pursuant to Article 65, NOTHING otherwise), and the seat's input choice no longer carries the word "binding".
- **C-1.** The term 'Board' of 68(1) is encoded (`Art 68(1) the body is the 'Board' of this Regulation`), with a test; its row is `encoded`.
- **C-12.** The constructor for point (g) carries the second limb of line 873.
- **B-3.** "Without prejudice to" is read as a saving clause at 69(2), 70(1)(a) and 70(4); 70(1)(a) has its own fork F70-12 and is no longer called a flat negative; 70(4) stays NOTHING (F70-4).
- **B-4, D-2.** Art 72(1) keeps `the duty arises and is not met` and is counted at split site (i); NOTES and the PLAN say it means only "the required majority was not reached"; Art 72(1) and (2) have power rows in "Jural relations".
- **D-1, D-3, D-4.** Rows were added for the inert provisions that create a relation (68(1) "established", 68(2) to (4), 68(5) second sentence, 73(1), 73(2), 74(1) and (2), 75(1) to (6)); the no-right holder of the 70(2) privilege is named; the correlative of 76(2) is filled.
- **C-3.** The seam row cites lines 540 (Art 43(2)(b)) and 546 (Art 43(3)) for the Board's approval, not line 550.
- **C-2.** The number of the Board's members is Art 68(3)'s; it stays a NUMBER input (comment in `P8-art-72.l4`, PLAN 4.2).
- **E-2.** F-3 says the lead authority may itself be "concerned" under Art 4(22)(a).
- **B-7, B-8, C-5, C-6, C-7, C-9.** The register's NOTHING kind is "silent"; the list of pairs where the rule stands FULFILLED and the function answers NOTHING is complete; the 70(2) comment names F70-7; the Art 71(1) count is two JUST FALSE functions; "an input named in an action" is in the silent list; the locator `src:866-871` is split into `src:866` and `src:871` so that no locator spans unquoted lines.
- **Left as they were (the lead's ruling):** B-6, A-2, B-9, C-4, C-10, C-11, E-1.

## Independent test pass and adversarial review (lead, 2026-11-26)

Written by the lead, from the files and the runs; the builder wrote the section above this one.
**The text is the consolidated rendering, not the Official Journal text; where a reading is open it is listed as a fork "assumed, not ruled" for a lawyer.**

**The independent test pass.**
A fresh author who had not seen the encoding wrote 194 questions from lines 850 to 940 alone (`lead/answers.md`: L1 138, seat-subject 26, seat-controller 30; each row has its provision and the quoted words, 197 quotes, each checked against its line by the author and again by the lead: 197 of 197 verbatim), then, by its own report, read the deposit only for names and wrote `tests-independent-p8.l4`.
First run, on the encoding as the builder first left it: 182 assertions and 23 traces; 178 assertions satisfied, 4 failed, 0 errors; 22 of 23 traces matched (the 23rd, Q16, differed in form only: "standing" against FULFILLED, no breach either way).
Triage of the four failures, each read against the text: encoder's errors 0, author's errors 0, open 4 (Art 70(2) "Where ... it may", two assertions, fork F70-7; Art 70(4) "without prejudice to Article 76", two assertions, fork F70-4).
The author's 38 questions with no assertion were 24 provisions the author also called inert (the same ones the builder treats as machinery) and 14 where the author had an answer and the encoding had no function: Q12 (no rule for the Art 69(1) duty: the lead routed it, and the second run added the rule), and 13 whose expected answer is NOTHING or a plain restatement of the text (Art 70(1)(m) and a person reporting to the Board; "interested parties" undefined, three questions; Art 71(2) "include"; the rules of procedure and Regulation 1049/2001, three questions; a controller and the Chair's notification; a controller and a Board adequacy opinion; the register being publicly accessible; the urgency limb of 70(2)).
After the second run changed names and signatures the lead adapted `tests-independent-p8.l4` to them and took each expected value from `lead/answers.md`, never from the output.
Three assertions then moved to the open file because the author's reading differs from the new encoding on an open question: Art 69(1) Q13, two assertions (the author read "when ... pursuant to Articles 70 and 71" as a scope limit, NOTHING; the encoding follows the Guide, "when" counts as "where": `the duty does not arise`; fork F69-3), and Art 69(2) Q16 (the author: a Commission request alone is `the duty does not arise`; the encoding: both inputs FALSE, `the duty arises and is met`, the same answer as no instruction; fork F69-1, reading C).
The Q16 assertion has the same inputs as Q17, which passes: the author asserted both answers, and the new signature cannot give two; it is the one of the seven that shares its inputs with a passing assertion.
Final: `tests-independent-p8.l4` 175 assertions satisfied and 25 traces (the author's 23 and two for Art 69(1)), all 25 matching their comments on both builds; `tests-independent-p8-open.l4` 7 assertions that fail by design and are counted in `check.sh`'s `expected_failed`: Q13 (2, F69-3), Q16 (1, F69-1), Q78 (2, F70-7), Q89 and Q183 (2, F70-4).
Each failing line asserts the reading the encoding does not take; none was edited to match the code.

**The adversarial review.**
An Opus refuter read the first-run encoding against the brief, the Guide and the text (`lead/refuter-findings.md`): 30 findings, 2 of rank 1, 9 of rank 2, 19 of rank 3.
The lead checked each against the text before routing it.
Addressed in the second run (23): all 11 of rank 1 and 2 (B-1, B-2, A-1, B-3 as a fork and a relabel, B-4 as a statement of meaning, B-5, C-1, C-2 as a note, C-3, D-1, D-2), and 12 of rank 3 (B-7, B-8, C-5, C-6, C-7, C-8, C-9, C-12, D-3, D-4, D-5, E-2).
Left (7, rank 3, the lead's ruling): A-2 (no seat question for an "interested party"; a design choice), B-6, B-9, C-4, C-10, C-11, and E-1.
E-1: PLAN-P2.md section 4.2 names three inputs for Art 70(1)(d), (f), (r); P8 takes none, because no branch of any function reads an answer to Art 17(2), Art 22 or Art 12(7): those points cite them only to name the subject of a task.
The lead rules that this is right ("seam not taken") and that PLAN-P2's row should be marked "not taken by P8" at the merge.
Two readings were left open and not changed: "without prejudice to Article 76" at 70(4) (F70-4, the refuter's B-3) and the "may" gated by "Where" at 70(2) (F70-7, the author's Q78).
Both are in the open file above, read the other way.

**Counts after the second run, from the files (2026-11-26; the counts after the fix round are under "What review changed (fix round after the blind review, 2026-12-22)"):** 27 modules in the folder on both builds, 717 assertions satisfied, 7 failed (all in `tests-independent-p8-open.l4`, all expected), 0 refused, equal on main 1.6.112 and on the unstable build; P8's own 220 assertions all satisfied; 35 traces in the P8 tests files and 25 in the independent file, each read against its comment on both builds.

## What review changed (fix round after the blind review, 2026-12-22)

A fresh reviewer wrote 12 expected answers from the Regulation before opening the encoding, then tested the deposit.
Their report lists 2 wrong answers (1, 2), 4 wrong or missing claims in the notes and the plan (3 to 6) and 4 style points (S1 to S4); it confirmed the counts of the lead's final state on all three builds and found every one of its 12 questions answered in agreement with the text.
I checked each finding against the lines of the consolidated text before acting on it.
Every new ruling below was decided by Claude on 2026-12-22 and is pending Meng's review.

- **1. The controller's seat says yes to a controller whose certificate is not one of Article 42 (Art 70(1)(o)); stands.**
  Line 884: "the certified controllers or processors established in third countries pursuant to Article 42(7)"; the first run's choice read "a certified controller or processor established in a third country", the limit dropped, and the function answers JUST TRUE for any choice but `some other entry`.
  Fix: the constructors of `Art 70(1)(o) entry` carry the text's words (`... a certification mechanism pursuant to Article 42(8)`, `... a data protection seal or mark pursuant to Article 42(8)`, `... a controller or processor established in a third country and certified pursuant to Article 42(7)`), and the seat's `@desc` says that any other certificate is `some other entry`.
  Test: the renamed constructors in `P8-tests-art-70.l4`, `P8-cases-seat-controller.l4` and (names only, no expected value touched) `tests-independent-p8.l4`; the private-certificate case is `some other entry`, NOTHING, with its comment.
  No assertion could have failed on the old names, because the defect was in the words the person reads and not in an answer; the new names are what the assertions now call.
  Fork F70-5 says so.
- **1, second half. The Art 76(2) question offers "an expert" and "a representative of a third party" with nothing saying the document was submitted in the Board's work; stands as a gap in wording, with a new fork.**
  Line 936: "Access to documents submitted to members of the Board, experts and representatives of third parties shall be governed by Regulation (EC) No 1049/2001"; the words do not say "of the Board" after "experts".
  Fix: fork F76-3 (both readings; the Section on the Board and "The discussions of the Board" in 76(1) license A, the bare words license B); the question and its `@desc` say "submitted, in the work of the Board", and a document given to an expert of one's own choosing is `someone else`, NOTHING.
  The question's identifier is unchanged, so no test was renamed; the cases file's comment says what `someone else` covers.
- **2. Art 70(1)(f), (g), (h), (i), (j), (m): a request is answered no although those points send the reader to point (e); stands as an unrecorded fork.**
  Lines 872 to 876 and 881 each say "in accordance with point (e) of this paragraph", and point (e) (line 871) names "on request of one of its members or on request of the Commission" with no "where relevant"; the chapeau (line 866) says "where relevant".
  The first run answered JUST FALSE for the Commission's request that is not relevant and NOTHING for a member's request, both on the chapeau's reading, and its notes never discussed the phrase.
  Fix: fork F70-13; for the six points the function answers NOTHING where the two readings differ (the Commission's request that is not relevant; a member's request) and JUST TRUE where they agree.
  I did not take the reviewer's first option (treat the six points as point (e)), because that takes a reading the text does not choose.
  Tests: 30 new assertions in `P8-tests-art-70.l4`, 5 for each of the six points, written by `notes/gen-tests-70.py`; the expected values are the ones in F70-13 and none is the output of the code; three of the five (the Board's own initiative, the Commission's relevant request, anyone else) have the same answer on both readings, and the other two (the Commission's request that is not relevant, a member's request) are the NOTHING that F70-13 gives where the readings differ.
  Two new mutants of `notes/mutate.py` change this branch (the answer for the Commission's request that is not relevant; point (m) dropped from the list of six), and two more change the publication function; all four were killed by an assertion.
- **3. The reason given for so few seat questions was untrue; stands.**
  The notes' own jural table gives the public a claim to the Board's opinions, guidelines, recommendations and best practices (Art 70(3), line 897) and to the annual report (Art 71(1), line 901), and a question about the first needs one fact, the kind of output.
  Fix: a layer-1 function `Art 70(3) the Board is to make the output public` (JUST TRUE for the four named kinds, NOTHING for any other output; fork F70-8's reading), one question per seat, five assertions per seat and five mirror assertions; the sentence in "Seats" says that the other questions were left out by choice.
  Left out by that choice: the annual report (Art 71(1)) and the consultation (Art 70(4)).
- **4. The jural row for Art 68(2) had the relation the wrong way round; stands.**
  Line 853: "The Board shall be represented by its Chair."
  The row now has the Chair as the holder of the power and the Board as the bearer of the liability, and the "no-right" is gone.
- **5. Fork F70-3 named a function that does not exist and misquoted line 890; stands, both.**
  Corrected: the function's name, and the quotation, now in full from line 890 with no ellipsis (checked against the line).
- **6. Pointers and measurements; stand, all three.**
  `PLAN-P8.md` section 4.1 now says F-2 (F-1 is the corrigendum; checked in "Findings"); F-7 lists Article 73(1), line 909, as the fifth Article, and says that it does not say "of its members"; the notes and the plan give main 1.7.119 (`48f25ea`) beside 1.6.112, and the run is in "What check.sh prints".
- **S1. A path of one person's home directory in five files; stands.**
  Removed from every file of the deposit (`notes/P8-NOTES.md`, `notes/src/P8-NOTES.md.in`, `notes/build-docs.py`, `notes/mutate.py`, `notes/run-view.py`); the three scripts that do their work with the binary read it from the environment variable `L4`, and the three that read the consolidated text (`notes/build-docs.py`, `notes/check-kinds.py`, `notes/expand-quotes.py`) read it from `GDPR_TEXT` if that is set.
  The reviewer wrote four scripts read `../../../inputs/`; I found three.
  The default is still that folder, which exists in the part sandbox and not in the Commons layout, so there the variable must be set; the scripts say so when the file is missing.
- **S2. A line of `check.sh` for a file that is not in the folder; stands.** Removed.
- **S3. "for your processing" in the controller's Art 70(1)(y) question; stands.** The words are not in the text; the `@desc` is now the data subject's ("As far as you can tell, is it the case that ...").
- **S4. The same assertion twice, and a Q16 with the inputs of a passing assertion, in `tests-independent-p8-open.l4`; stands, as a disclosure.**
  The file is the lead's, and `check.sh` lists its 7 failures as expected; I did not edit it.
  The 7 failures are 6 distinct assertions (lines 39 and 41 are the same call); "What check.sh prints" says so.
- **Traces, compared again on 2026-12-22.**
  `check.sh` does not see a trace, so I ran `P8-tests-art-70.l4` (16 `#TRACE`, the one P8 test file whose module the round changed) and `tests-independent-p8.l4` (25 `#TRACE`) on the unstable prerelease, main 1.7.119 and the unmerged build, and compared the result of each `#TRACE` directive, with whitespace collapsed and line numbers dropped, with the result of the same directive in the file as it stood before the round, on the same build: all 16 and all 25 are identical on all three builds (the reviewer's recordings of `P8-tests-art-70.l4` on the three builds served as the "before" for the first file; I ran the second file's "before" myself from the reviewer's copy of the unchanged folder).
  The builds word some results differently from one another (3 of the 16 differ between unstable and main, 6 of the 16 between unstable and the unmerged build), and the same differences are in the reviewer's recordings; I did not analyse them here.
  The other 19 traces (`P8-tests-art-68.l4`, `-69`, `-71`, `-74`) were not run again: those test files and the modules they test (`P8-art-68.l4`, `-69`, `-71`, `-74`) and the keel are byte-identical to the files before the round (checked with `diff -rq` against a copy made before the first edit).
- **Not done.** I did not re-read the 25 traces of the independent file or its 194 questions, and the seat files are not mutated (`notes/mutate.py` changes layer-1 modules only); the reviewer did not re-read the traces or the questions either.

**Counts after the fix round, from the files:** 270 assertions in P8's own files (220 before the round), 8 seat questions (6 before: data subject 3, controller 5), 35 traces in the tests files, 47 mutants of which 47 killed (43 before), 26 entries in the fork register (24 before; F70-2, F70-3, F70-5 and F70-8 changed, F70-13 and F76-3 new).
The runs are under "What check.sh prints".

## Findings

- **F-1. The brief's statement about the corrigendum is wrong for this range.**
  Four of its fifteen corrections (Articles 69(2), 70(1)(l), (o), (p)) are in Articles 68 to 76; see "What is encoded".
  The brief said to write "none falls in your range"; I wrote what the corrigendum file shows.
  A copy of that statement elsewhere in the deposit (NOTES-P1.md says it for P1's own range, which is correct there) should not be generalised.
- **F-2. P2's seat to P8 is not used.**
  PLAN-P2.md section 4.2 lists Art 17(2), Art 22 and Art 12(7) as seams for Art 70(1)(d), (f), (r); points (d), (f) and (r) cite those Articles only to name the subject of the Board's guidelines or opinion, and no answer of P2 changes what the Board's task is, so no input is taken.
  I took no seam for the same reason on points (g) to (k), (m) to (q), (t) and (x) (PLAN-P8.md section 4.1).
- **F-3. Article 74(1)(b) and Article 65(5) may name different recipients, or the same.**
  Article 74(1)(b) says the Chair notifies a decision pursuant to Article 65 "to the lead supervisory authority and the supervisory authorities concerned"; Article 65(5), as read at line 836 (found by search, one line, not the whole Article), says the Chair "shall notify, without undue delay, the decision referred to in paragraph 1 to the supervisory authorities concerned" and "inform the Commission".
  There may be no difference: under Article 4(22)(a) (line 63, read) a supervisory authority is "concerned" because "the controller or processor is established on the territory of the Member State of that supervisory authority", and the lead supervisory authority, as the authority of the main establishment (Article 56, not read), is itself such an authority; if so the lead authority is one of the authorities concerned and the two provisions name the same recipients.
  P8 follows Article 74(1)(b) for its own range, asks the two notifications as two plain facts, and does not resolve the question; P7 will meet the other provision.
- **F-4. No provision of Articles 68 to 76 is among those whose infringement Article 83(4) and (5) fine.**
  Lines 988-996 (read) list Articles 8, 11, 25 to 39, 42, 43, 41(4), 5, 6, 7, 9, 12 to 22, 44 to 49 and the Member State law adopted under Chapter IX; Article 83(6) and the rest of Article 83 were not read.
- **F-5. Article 70(1) does not list the Board's register of codes of conduct.**
  Article 40(11) (line 502, found by search) gives the Board a register of approved codes of conduct; points (o) and (y) of Article 70(1) name two other registers.
  The list in Article 70(1) is open ("in particular"), so the encoding answers NOTHING for it (fork F70-1); it is not a conflict.
- **F-6. The two registers of certification overlap.**
  Article 42(8) (line 530) says the Board "shall collate all certification mechanisms and data protection seals and marks in a register"; Article 70(1)(o), as corrected, says the Board maintains "a public register of certification mechanisms and data protection seals and marks pursuant to Article 42(8) and of the certified controllers or processors established in third countries pursuant to Article 42(7)".
  P8 encodes Article 70(1)(o) only; a part that encodes Article 42(8) may take `Art 70(1)(o) the Board's public register is to hold the entry` for the first two kinds of entry.
- **F-7. "Simple majority" and "two-thirds majority" of the members are used by five Articles and defined by none.**
  Articles 64(3), 65(3) and 66(4) say "simple majority of the members of the Board" and Article 72(1) "a simple majority of its members" (lines 815, 834, 843, 905); Article 73(1) says "by simple majority" with no "of its members" (line 909: the election of the Chair and the deputy chairs, inert (2), so no function reads it); Article 65(2) says "two-thirds majority of the members of the Board" and Article 72(2) "a two-thirds majority of its members" (lines 833, 906).
  The five Articles are 64, 65, 66, 72 and 73; the first run listed four and left out Article 73(1) (the blind review of 2026-12-22, finding 6).
  P8 reads the base as all the members and "two-thirds" as at least two thirds (forks F72-1, F72-2); a part that encodes those Articles should take P8's two BOOLEAN functions as inputs or restate the same reading.
- **F-8. Point (t) is the one place in Article 70(1) that calls an output of the Board "binding".**
  ("Binding corporate rules" in points (c) and (i) is a term, and "binding decisions" in Article 71(2) is outside Article 70.)
  Article 65(2) (line 833, found by search) says the Board's decision there is "binding on" the lead supervisory authority and the supervisory authorities concerned, so the bearer of the binding effect is an authority, not a controller or a processor.
  The Regulation does not say, in the lines I read, whether the Board's guidelines bind a controller.
- **F-9. The footnote.**
  The marker `[^3]` at line 937 and the bracket at line 938 are rendering artifacts that `srcrefs.py` cannot quote; the footnote's text at line 1083 is quoted and cited for Article 76(2).
- **F-10. No expected value was edited to match the code's output.**
  All assertions passed on their first run, in both runs; the mutation check (47 mutants, all 47 killed) is the evidence that the tests could have failed.
  In the second run the expected values of the Article 69(2) tests were REPLACED, not edited to match the code: the refuter showed the first run's expectations rested on a wrong reading of the text (B-1), the code was changed first, and the new expectations were written from the text before the run.
  No P8 test is meant to fail; every `P8-` module expects 0 failures.
  The only assertions meant to fail are the lead's seven open readings in `tests-independent-p8-open.l4` (below).

## Open questions

For a lawyer.
1. Who are the "interested parties" of Article 70(4)?
   The Regulation does not say; the function takes the consultation's facts and names no role, so a controller, a processor and a data subject are not told whether they are among them.
2. Do the Board's guidelines, recommendations and best practices bind anyone (Art 70(1) NOTHING; fork F70-6)?
3. What is the base of "a simple majority of its members" and "a two-thirds majority of its members" (F72-1, F72-2), and what happens on a tie (Article 65(3) answers it for Article 65 only)?
4. Does "Without prejudice to requests by the Commission" (69(2)) take the Commission's own requests of the kind named out of "instructions" (F69-1, taken), and is "without prejudice to" a saving clause read the same way at 69(2), 70(1)(a) (F70-12) and 70(4) second sentence (F70-4, where NOTHING is kept)?
5. Where Article 76 applies to the results of a consultation, does the duty of Article 70(4) second sentence give way (F70-4)?
6. Is the line between inert and encoded drawn right for Article 73(2) (a term of five years, renewable once), Article 72(2) second half and Article 75(2) ("exclusively under the instructions of the Chair"), which I treat as machinery?
7. Names that two provisions of this part give related facts: `the decision is taken in a case referred to in Article 65` (68(6)) and `the decision is adopted by the Board pursuant to Article 65` (74(1)(b)); P7 may give either one name, and the merge should reconcile them.
8. Is a body "of the Union" with "legal personality" a "legal person" for the keel's `Kind of person or body`?
   P8 writes no function for it (fork not entered: no function reads it); a part that needs the Board as a `body` states `legal person` or `other body`.
9. Do the words "in accordance with point (e) of this paragraph" of points (f), (g), (h), (i), (j) and (m) bring in point (e)'s triggers (the Commission's request with no "where relevant", a member's request), or do they govern only the manner of issuing (F70-13)?
10. Are the "experts and representatives of third parties" of Article 76(2) only those in the work of the Board (F76-3)?
