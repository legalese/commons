# PLAN-P3.md -- P3 of Regulation (EU) 2016/679 (GDPR): Articles 25 to 34

Written by P3 (Sonnet 5.5) for the parts that follow and for the lead who merges.
Status of this file: proposed for merging, assumed, not ruled, not read by a lawyer.
How it was checked, on 2026-11-26: the tables of section 3.0 are written by `notes/gen-plan-p3.py` from the layer-1 files themselves, and the script stops if any input named in a seam row of section 4.1 is not an input of the function it names, so the two tables cannot disagree with the code; every count is counted from the files by the same script; `check.sh` (numbers in `notes/P3-NOTES.md`) was run on the main build; the lines marked "not checked" are the exceptions.
Later parts read this file and do NOT read P3's code.
Target compiler: `main`, build 1.6.112 (`e4f4bf3`, 2026-11-18); leave `JL4_LIBRARY_PATH` unset.
The text is the Publications Office consolidated version of 4.5.2016 (a documentation tool with no legal effect; the Official Journal text is authentic).
No recital is encoded or quoted; the status of the whole encoding is `draft`.

## 1 Purpose and who may edit what

P3 encodes Articles 25 to 34 of the consolidated text (lines 313-410, 2,940 words): data protection by design and by default, joint controllers, representatives of controllers or processors not established in the Union, the processor, processing under the authority of the controller or processor, records of processing activities, cooperation with the supervisory authority, security of processing, notification of a personal data breach to the authority, and communication of a breach to the data subject.
Articles 25 to 34 are mostly duties of the controller, of the processor and of their representatives, with grants (Art 25(3), 26(1) last sentence, 26(3), 28(5) to (8), 32(3), 33(4), 34(4)) and the exemptions of Art 27(2), 30(5) and 34(3).

| file | what it is | who may edit |
| --- | --- | --- |
| `P3-art-25.l4` ... `P3-art-34.l4` | layer 1, one module per Article; Article 28 is two (`P3-art-28.l4` for paragraphs 1, 2 and 4 to 10, `P3-art-28b.l4` for paragraph 3) and Article 30 is two (`P3-art-30.l4` for paragraph 1, `P3-art-30b.l4` for paragraphs 2 to 5); each also carries its `#TRACE`s | P3 only |
| `P3-tests-art-25.l4` ... `P3-tests-art-34.l4` | their tests (one file per layer-1 module, `P3-tests-art-28b.l4` and `P3-tests-art-30b.l4` included) | P3 only |
| `P3-seat-subject.l4`, `P3-seat-controller.l4`, `P3-seat-processor.l4`, `P3-seat-rep.l4` | the four seats (@@QTOTAL@@ questions: data subject @@QSUBJ@@, controller @@QCTRL@@, processor @@QPROC@@, representative @@QREP@@) | P3 only; written by `notes/gen-seats-p3.py` |
| `P3-cases-seat-subject.l4`, `P3-cases-seat-controller.l4`, `P3-cases-seat-processor.l4`, `P3-cases-seat-rep.l4`, `P3-cases-mirror.l4` | the seat cases and the mirror cases | P3 only; written by the same script from `notes/cases-spec-p3.py`, whose expected values were written by hand from the text |
| `PLAN-P3.md`, `notes/P3-NOTES.md`, `notes/P3-PROGRESS.md` | records | P3 only; a lead merges the notes into `NOTES.md` and `PLAN.md` |
| `notes/*.py`, `notes/*.sh`, `notes/*.txt`, `notes/gen/` | the scripts that wrote and checked the files above, and the on-disk records the notes were composed from | P3 only |

How to take a name from P3: a later part in the same folder may IMPORT a `P3-art-N` module; in a sandbox without it, take the answer as an INPUT fact with the name given in section 3.0 (the name is the function's name).
Do NOT import a `P3-seat-` or `P3-cases-` module.
P3 imports the keel (`gdpr-core.l4`); `P3-art-26.l4` also imports `gdpr-definitions.l4` and calls its `Art 4(7) how the body determines the purposes and means` for Art 26(1) first sentence (PLAN-P1.md section 4.2 says to call it).
No other P3 module imports or calls anything of `gdpr-definitions.l4`, `gdpr-definitions-2.l4` or any `P1-`, `K2-` or `P2-` module (section 4.1 says why for each).
A P3 seat imports the P3 layer-1 modules it calls.

## 2 Naming rule (PLAN-P1.md section 2, followed unchanged)

- Every top-level name P3 defines begins with the label of the provision it implements (`Art 25(1) ...`, `Art 30(1)(e) ...`), types and constructors included.
- The types P3 declares: `Art 25 action`, `Art 26 action`, `Art 27 action`, `Art 28 action`, `Art 28(3) action`, `Art 29 action`, `Art 30(1) action`, `Art 30(2) action`, `Art 30(4) action`, `Art 31 action`, `Art 32 action`, `Art 33 action`, `Art 34 action` (the action type of the regulative rules of each module).
- The shared PARTY type of every regulative rule is `Role in the Regulation` of `gdpr-core.l4`; the parties used are `controller`, `joint controller`, `processor` and `representative`.
- The seat names begin `P3 subject ...`, `P3 controller ...`, `P3 processor ...` and `P3 rep ...` (`P3 controller answer`, `P3 controller answer as a yes or no`); the questions begin `Under Article N, as a data subject, ...`, `as a controller, ...`, `as a processor, ...`, `as a representative of a controller or processor not established in the Union, ...`.
- A function that takes the answer of another function of this part (or of another part) as an input gives the input the answering function's own name; inside the function the name is the input, so it shadows the function without any diagnostic (measured on 1.6.112: no warning and no error).
- Measured: `check.sh` over the folder of the keel, the given definitions files and the P3 files together reports 0 errors for every module, so there is no "multiple definitions" diagnostic among them.
  The `P1-`, `K2-` and `P2-` modules are not in this folder, so a clash between a P3 name and a name of those modules was NOT measured; the lead's merge must run `check.sh` over the merged folder.
- A later part writes `P4 controller ...` and so on, and names its own functions with its own provision labels.

## 3 The layer-1 modules (read these names; they are the names to take as inputs)

Reading a result: every decision function answers `MAYBE BOOLEAN` or `MAYBE Duty outcome` (core); `JUST TRUE` and `JUST FALSE` are answers the Regulation gives in its own words (or, where the code says "split site (i)", the answer to the provision's own question when a "shall" is unmet), and `NOTHING` is "not covered": a caller must never turn `NOTHING` into `FALSE`.
`MAYBE Duty outcome`: `the duty does not arise` (a gate failed: "where", "if", "when", "in the case of", "on request", "as appropriate"), `the duty arises and is met`, `the duty arises and is not met`, and `NOTHING` for "not covered".
A regulative rule answers a `DEONTIC` and cannot be compared in `#ASSERT`; it is traced.
A MAYBE input is written as an argument in brackets: `(JUST TRUE)`, `NOTHING`.
A date is not used in this part: the one clock is a number the caller chooses (hours for Art 33(1), "the last instant before the processing begins" for Art 28(3)(a)).
There are @@NFUNCS@@ functions: @@NDEC@@ decision functions and @@NREG@@ regulative rules, and one constant.

### 3.0 Every function, by module

@@FUNCTIONS@@

### 3.1 What the regulative rules count

`Art 33(1) the controller must notify ...` counts hours from the instant the controller becomes aware of the breach (`AT 0`): where notifying within 72 hours is feasible, `WITHIN 72` with the deadline inclusive (an act at 72 is timely, `(WAITUNTIL 73)` or an act at 73 is `BREACH BY controller`); where it is not feasible the rule has no number and cannot be breached (the text says only "without undue delay").
`Art 28(3)(a) the processor must inform the controller ...` counts `WITHIN` the caller's number `the last instant before the processing begins` (an act at the limit is timely).
Four rules have a `WITHIN`: `Art 25(1) the controller must implement ... at the time of the determination of the means for processing` and `... at the time of the processing itself` (each WITHIN a number the caller gives, the instant, on the caller's clock; the limit is inclusive; "at the time of" is read as "by the time of", fork F25-3), `Art 28(3)(a)` and `Art 33(1)` (above).
Three rules are prohibitions (`SHANT`) and are breached by the act itself, with no deadline: `Art 28(1) the controller must not use a processor ...`, `Art 28(2) the processor must not engage another processor ...` and `Art 29 the processor must not process ...`.
Every other regulative rule is a `MUST` with no time limit and no consequence the text states, so no trace can show it breached: `NOTES` lists each under "Rules with no breach path".
Where a gate fails, a regulative rule answers `FULFILLED` (no duty is claimed); a DEONTIC cannot say "not covered", so a caller reads `NOTHING` from the decision function of the same provision, never from the rule.
Each trace result was read against its `-- expected` comment (the first reading, in November, on main 1.6.112; the readings of 2026-12-22 on the unstable prerelease, and the class of every result compared on the three builds: see `notes/P3-NOTES.md`): @@TRACES@@ `#TRACE`s in the layer-1 modules (sixteen more, each a duplicate of a layer-1 trace, are in the test files of Articles 25 to 27).

## 4 Seams

I read ONLY the range of P3 for the code.
For the seams to other parts I grepped the consolidated text for cross-references to Articles 25 to 34 (lines given) and read PLAN-P1.md, PLAN-K2.md and PLAN-P2.md; I did not read the asking provisions whole.

### 4.1 Seams P3 TAKES (each is a plain input of the layer-1 function named; the answering provision is another part's)

Where another part, or the keel, names the same fact differently, section 4.3 holds the alias rows (one P3 name per fact, and the keel function whose answer the plain input stands for).

@@SEAMS@@

Findings recorded in the NOTES (Findings) and listed here because later parts may expect the opposite: F-1, `Art 4(12)` is not called, though PLAN-K2.md section 5.1 says to call it (three more inputs at three functions and their seat questions); F-2, `Art 13(1)` and `Art 14(1)` are not called, though PLAN-P2.md section 4.2 lists Art 26(1) as an asker of them (the paragraph names the duties as a matter the arrangement settles and does not ask whether they are met); F-3, `Art 4(18)` is not called (the paragraph says "an enterprise or an organisation" and the Regulation defines only the first); F-4, `Art 4(17)` is not called, because its own input is "designated by the controller or processor in writing pursuant to Article 27", which is this part's answer (the two definitions point at each other; fork F27-1); F-5, `Art 4(7)` is called in Art 26(1) first sentence (the keel's `Art 4(7) how the body determines the purposes and means`, which answers `jointly with others` for a body that decides the purposes and means jointly with another body), and `Art 4(8)` is not called: no function of the range asks whether a body is a processor (the processor is named in the sentence: Art 28(4) second sentence and Art 28(10) confer a status on "the initial processor" and on "a processor", so the functions take no role input; fork F-ROLE); the one role fact left is whether a representative has been designated (section 4.3); F-6, `Art 4(5)` is not called, though PLAN-K2.md section 5.1 says to call it for Art 25 and 32 (four more inputs).

### 4.2 Seams other parts will have with P3's range (answer to take as an input, with the name to use)

I grepped the consolidated text for the cross-reference (lines given); I did not read the asking provisions whole.

| asking provision (part) | answering provision | input (name, type) |
| --- | --- | --- |
| Art 4(17) (K2) (line 57): "designated by the controller or processor in writing pursuant to Article 27" | Art 27(1) | K2's `the person is designated by the controller or processor in writing pursuant to Article 27` BOOLEAN is TRUE when both `the controller or the processor has designated a representative in the Union` and `the designation is in writing` (inputs of `Art 27(1) the controller or the processor designates ...`) are TRUE |
| Art 13(1)(a), Art 14(1)(a) (P2), and P3's own Art 27(5), Art 30, Art 31 | Art 27(1) | `the controller or the processor has designated a representative in the Union` BOOLEAN is the one name P3 uses for the fact (section 4.3); P2's `the controller has a representative` (PLAN-P2.md 4.1) is the same fact asked of the controller |
| Art 23(1) (P2) (line 284): "the obligations and rights provided for in Articles 12 to 22 and Article 34" | Art 34 | none: P3's `Art 34(1) ...` does not take P2's `Art 23(1) the law is a necessary and proportionate measure ...` (PLAN-P2.md section 4.2 gives that name); a caller who has such a law asks P2's function itself, and a restriction under Art 23(1) is not an input of Art 34(1) (nothing in Art 34 refers to it) |
| Art 40(2)(h), (i) (P4) (lines 490, 491): "the measures and procedures referred to in Articles 24 and 25 and the measures to ensure security of processing referred to in Article 32"; "the notification of personal data breaches ... and the communication of such personal data breaches" | Art 25, 32, 33, 34 | `Art 25(1) the controller implements ...`, `Art 25(2) the controller implements ...`, `Art 32(1) the controller and the processor implement ...` (each MAYBE BOOLEAN) and `Art 33(1) the controller notifies ...`, `Art 34(1) the controller communicates ...` (each MAYBE Duty outcome) |
| Art 49(6) (P5) (line 630): "document the assessment as well as the suitable safeguards ... in the records referred to in Article 30" | Art 30(1)(e), 30(2)(c) | `Art 30(1)(e) where applicable, the record contains transfers ...` and `Art 30(2)(c) where applicable, the record contains transfers ...` (MAYBE Duty outcome); the fact is the input `the record contains the documentation of suitable safeguards` BOOLEAN |
| Art 58(2)(e) (P6) (line 735): "to order the controller to communicate a personal data breach to the data subject" | Art 34(1), 34(4) | `Art 34(1) the controller communicates the personal data breach to the data subject without undue delay` (MAYBE Duty outcome) and `Art 34(4) the supervisory authority may require the controller to communicate the personal data breach to the data subject` (MAYBE BOOLEAN) |
| Art 58(3)(j), Art 58(1) and Art 64(1)(d) (P6, P7) (lines 703, 748, 811): "standard contractual clauses referred to in Article 28(8)" | Art 28(8) | `Art 28(8) the clauses are standard contractual clauses a supervisory authority may adopt for the matters referred to in paragraph 3 and 4` (MAYBE BOOLEAN) |
| Art 70(1)(g), (h) (P8) (lines 873, 874): "the undue delay referred to in Article 33(1) and (2)"; "a personal data breach is likely to result in a high risk" | Art 33(1), 33(2), 34(1) | the judgments are plain BOOLEANs of this part: `the controller notified it without undue delay` (Art 33(1)), `the processor notified the controller without undue delay` (Art 33(2)) and `the personal data breach is likely to result in a high risk to the rights and freedoms of natural persons` (Art 34(1)) |
| Art 82(2) (P9) (line 967): "obligations of this Regulation specifically directed to processors or ... acted outside or contrary to lawful instructions of the controller" | Art 28 to 33 | not checked against Art 82 (not read): the provisions of this range addressed to a processor are `Art 28(2)`, `Art 28(3)(a) in such a case ...`, `Art 28(3) the processor immediately informs ...`, `Art 28(4)`, `Art 29`, `Art 30(2)`, `Art 30(4)`, `Art 31`, `Art 32(1)`, `Art 32(4)` and `Art 33(2)`; "acted outside ... lawful instructions" is `Art 29`, whose answer `JUST FALSE` is processing without instructions and without a legal requirement |
| Art 83(2)(d) (P9) (line 979): "technical and organisational measures implemented by them pursuant to Articles 25 and 32" | Art 25, 32 | `Art 25(1) ...`, `Art 25(2) ...` and `Art 32(1) ...` (MAYBE BOOLEAN) |
| Art 83(4)(a) (P9) (line 989): "the obligations of the controller and the processor pursuant to Articles 8, 11, 25 to 39 and 42 and 43" | every provision of Articles 25 to 34 | each function of section 3.0: an unmet duty answers `JUST FALSE` (a MAYBE BOOLEAN function) or `the duty arises and is not met` (a MAYBE Duty outcome function); a failed gate answers `the duty does not arise` and is not an infringement; the `MAYBE BOOLEAN` functions that answer `JUST FALSE` on a failed gate (Art 28(4) second sentence, Art 28(10), the conditions of Art 34(3), the exemption of Art 30(5)) confer a liability, a status, a condition or a relief and state no duty, so their `JUST FALSE` is not an infringement either |

### 4.3 One name per fact (alias rows)

Where another part, or this part before the fix round, named one fact in several ways, P3 uses the one name below and every other name is an alias of it: a later part that asks the fact takes the P3 name, and a caller who holds the answer under the other name passes it as the same input.

@@ALIASES@@

## 5 Traps on the stable binary that I met

Loud means the binary or the gate stops with an error; silent means the answer is wrong and nothing is reported.

- **Silent.** A one-line `(NOT (x)) OR y` must be written with the brackets shown: `NOT (x) OR y` on one line reads as `NOT ((x) OR y)` even when the operand of `NOT` is bracketed.
  My first draft of three branches (`Art 30(1)(d)`, `Art 30(1)(e)`, `Art 30(2)(c)`) had it, and three correct tests failed; the tests were the instrument that found it.
  A `NOT (x)` at the head of a line, continued by an `AND` on the next line, is read correctly (tested at `Art 27(2)(a)`).
- **Silent.** A `#TRACE` result is not an assertion and `check.sh` does not count it; every trace was read by eye with `notes/trace-view.py`, which prints each result beside its `-- expected` comment.
- **Silent.** A gate input of a DEONTIC function that fails answers `FULFILLED`; that is "no duty claimed", and the decision function of the same provision is the one that answers `NOTHING` or `the duty does not arise`.
- **Silent, environment.** `l4 run` prints `Warning | [Import Resolution] Multiple differing copies of module prelude (and daydate)` on this machine; `check.sh` does not count it.
- **Loud, not a defect.** `check.sh` in this folder has no execute permission, so `./check.sh` answers `permission denied`; `bash check.sh` runs it.
- **Accepted.** A DEONTIC function may be written `IF gate THEN PARTY ... MUST ... ELSE FULFILLED` and as a `BRANCH` with a `PARTY ... MUST ... WITHIN ... HENCE ... LEST BREACH BY ... BECAUSE ...` arm; `WITHIN` accepts the name of a NUMBER input.
- **Loud.** `srcrefs.py check --strict` requires each locator to be covered by the quote run in its own block, or by the nearest run above when the declaration has none: a second function citing a paragraph that is not the nearest quoted one needs its own `-- src:N` line.

## 6 The seat layer

Seats of P3: a data subject `[subject]` (@@QSUBJ@@ questions), a controller `[controller]` (@@QCTRL@@), a processor `[processor]` (@@QPROC@@, a new seat: slug `processor`, role phrase `As a processor,`) and a representative `[rep]` (@@QREP@@, slug `rep`, role phrase `As a representative of a controller or processor not established in the Union,`), in the form of PLAN-P1.md section 6.
A joint controller is the same seat as the controller (Art 26(1) first sentence takes the keel's three plain inputs `the body decides the purposes of the processing`, `the body decides the means of the processing` and `the body decides them jointly with another body`).
There is NEVER a seat for a supervisory authority, the Commission or any other official: Art 28(7), 28(8) and 34(4) are asked from the controller's seat, for what they mean to it.
The one role fact that remains is `the controller or the processor has designated a representative in the Union`: it is asked at the controller's and the processor's seats, and fixed TRUE at the representative's seat (four questions, each with a `-- presupposition:` comment in the seat file saying why).
The role inputs the first version had (`the person is the data subject`, `the body is one of the controllers referred to in paragraph 1`, `the body is a processor`, `the body is the initial processor that engaged that other processor`) are gone: Art 26(3), Art 28(4) second sentence and Art 28(10) confer a power or a status on a holder the sentence names, and answer for that holder with no role input. Art 26(3) asks one fact instead of the role, whether the controllers are joint controllers (it takes the answer of `Art 26(1) the controllers are joint controllers`, the three plain inputs of that function at the two seats), and answers `NOTHING` where they are not shown to be (fork F26-3, decided by Claude 2026-12-22, pending Meng's review).
Seat helper types: each seat module declares `P3 <seat> answer` (yes, no, not sure) with `P3 <seat> answer as a yes or no`; they are used for one input only, `Art 3(2) the territorial limb: ...` (K2's answer), which is asked at the controller's and the processor's seats of Art 27(1), so the data subject's and the representative's modules declare the type and do not use it.
Where a question needs the answer of another P3 function (Art 26(1) first sentence for the second, Art 27(2) for Art 27(1), Art 30(5) for Art 30(1), (2) and (4), the points for the whole at Art 28(3), 30(1), 30(2), 33(3), 34(3), and Art 34(3) for Art 34(1)), the seat computes it from plain inputs and calls the same function; no rule is restated.
Shared inputs that P3 asks, with the same name and type wherever P3 asks them, and that other parts' seats are likely to ask: `Art 9(1) the categories processed include one that paragraph 1 names` (BOOLEAN), `the personal data relate to criminal convictions and offences or related security measures` (BOOLEAN), `the controller or the processor has designated a representative in the Union` (BOOLEAN), `the controller or the processor has designated a data protection officer` (BOOLEAN), `the processing is occasional` (BOOLEAN) and `Art 3(2) the territorial limb: ...` (a yes, no or not sure answer).
A later part writes `P4 subject ...`, `P4 controller ...`.

## 7 What P3 did not see

Every provision outside lines 313-410 except the grep results of section 4, and every recital.
The exact spelling of P1's, K2's and P2's functions: only PLAN-P1.md, PLAN-K2.md, PLAN-P2.md and NOTES-P1.md; the seam names of section 4.1 are theirs, not read from their code.
