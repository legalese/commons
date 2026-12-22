### 3.1 What the regulative rules count

P9 writes 23 regulative rules, in 10 modules (Articles 77, 78, 81, 82, 83 (paragraphs 1 and 2, and 9), 84, 85, 88, 90).
Four have a deadline the text states and a consequence the language can name, and each has a trace that reaches `BREACH`: Art 83(9), Art 84(2), Art 88(3) and Art 90(2), first limb, "by 25 May 2018".
Each of those four is `MUST ... WITHIN <instant> HENCE FULFILLED LEST BREACH BY <the Member State> BECAUSE "..."`; the instant is a `NUMBER` on the trace's clock, because main has no `BEFORE` and no `WITHIN ... OF`, and the decision function beside it compares real `DATE`s (`Date 25 5 2018`).
The other 19 have no breach path: 16 bare `MUST` rules with no deadline and no consequence in the text, and 3 `MAY` rules, which cannot be breached.
`notes/P9-NOTES.md`, "Rules with no breach path", lists each one.
The party of an Article 77, 78, 83(1) or 83(2) rule is `supervisory authority` of the keel's `Role in the Regulation`; of an Article 81 rule, `Art 81 competent court of a Member State`; of the other rules, a party type of its own named for the provision (`Art 84(1) Member State`).
There is no seat for any of them.

### 3.2 Seats

A data subject `[subject]` (45 questions, required), a controller `[controller]` (56 questions), a processor `[processor]` (26 questions) and a certification or monitoring body `[certbody]` (3 questions).
A joint controller is the controller's seat.
There is NEVER a seat for a supervisory authority, a court, a Member State, the Commission or the Board: where a provision addresses only one of them, the question is asked from the person's seat and says what it means for them.
The role facts: every question fixes the role facts its layer-1 function takes at TRUE, because the question's name already says the role (`the person is the data subject` in the data subject's seat; `the body is a controller involved in the processing` and `the body is a processor` in Article 82(2), for whichever body the question is about).
Seat helper types: `P9 subject answer`, `P9 controller answer`, `P9 processor answer` (yes, no, not sure) with `P9 subject answer as a yes or no` and its two siblings; the other seat helpers each begin `P9 <seat> ...` (the cap of Article 83(3), the amount where the infringer may be a public authority or body, the list of the provisions infringed, one matter of Article 83(2) or 88(2) as a list).
Mirror cases (`P9-cases-mirror.l4`): 47 groups and 278 assertions, where two or three seats ask the same relation.

## 4 Seams

What I read outside my range: the keel (`gdpr-core.l4`, `gdpr-core-2.l4`, `gdpr-definitions.l4`, `gdpr-definitions-2.l4` and their tests, to learn the names), the plans of P1, K2 and P2, `LESSONS-P2.md`, and recitals 142 and 150 of the uncorrected text.
I read the text of no Article outside 77 to 91.
Every seam below is therefore a plain input named for the fact the asking provision needs, taken from a cross-reference inside my range or from the plans; none was checked against the answering provision's text (not checked).

### 4.1 Seams P9 TAKES (each is a plain input of the layer-1 function named; the answering provision is another part's)

| asking provision (P9) | answering provision | input (name, type) |
| --- | --- | --- |
| Art 78(2) (one function) | Arts 55 and 56 (P6) | `the supervisory authority is competent pursuant to Articles 55 and 56`, BOOLEAN |
| Art 78(2) | Art 77 (P9's own) | `a complaint has been lodged pursuant to Article 77`, BOOLEAN (a fact, not a call: the complaint's existence is not Art 77(1)'s answer) |
| Art 78(4) (a decision function and a rule) | Arts 64, 65 (P7, not checked) | `the decision was preceded by an opinion or a decision of the Board in the consistency mechanism`, BOOLEAN |
| Art 82(1), Art 82(2) controller (2 functions) | every Article a controller or processor can infringe (P1 to P6) | `the damage is a result of an infringement of this Regulation`, BOOLEAN; `the processing infringes this Regulation`, BOOLEAN. A caller derives each from the answering parts' functions: an unmet duty (`JUST FALSE`, or `the duty arises and is not met`) makes it TRUE |
| Art 82(2) processor | obligations "specifically directed to processors" (P3 Arts 28 to 33, 37, P5 Arts 44 to 49; not checked) | `the processor has not complied with obligations of this Regulation specifically directed to processors`, BOOLEAN; `the processor has acted outside or contrary to lawful instructions of the controller`, BOOLEAN (P3's Art 28(3)(a) and Art 29 answer the second) |
| Art 83(2), first sentence | Art 58(2) (P6) | `the measure is one of those referred to in points (a) to (h) and (j) of Article 58(2)`, BOOLEAN |
| Art 83(2), second sentence, matters (d), (j) | Arts 25 and 32 (P3); Arts 40 and 42 (P4) | none: the matters are `Art 83(2)(d)` and `Art 83(2)(j)` constructors; whether each applies in the case and was regarded are two plain facts the caller states |
| Art 83(4) to (6) (4 functions) | each Article the paragraphs name, Article 41(4), Article 58(1) and (2) | the one choice `Art 83(4) to (6) infringed provision` (47 named constructors and one for a provision the paragraphs do not name), with the table below. This is a deliberate departure from PLAN-P1.md 4.2, which asks one input per answering function: the fine depends on WHICH provision was infringed and not on whether each of 47 was, so the seam is one choice, and the answering part's own functions say whether the infringement happened |
| Art 83(4) to (6), Art 83(3) | "undertaking" (outside the sources: recital 150 reads it by Articles 101 and 102 TFEU) | `the infringer is an undertaking`, BOOLEAN; `the total worldwide annual turnover of the preceding financial year, in EUR`, NUMBER |
| Art 83(7) | the Member State's own rules (outside the sources) | `the Member State has laid down rules on whether and to what extent administrative fines may be imposed on public authorities and bodies`, BOOLEAN; `those rules allow an administrative fine to be imposed on the body`, BOOLEAN |
| Art 83(9), Art 84(2), Art 85(3), Art 88(3), Art 90(2) | the Member State's laws (outside the sources) | plain BOOLEANs and DATEs named for the fact (`the Member State has adopted the provisions pursuant to the paragraph`, `the date the Member State notified them to the Commission`, `the date on which the question is asked`) |
| Art 85(2) | Chapters II to VII and IX (every part) | the choice `Art 85(2) chapter of the Regulation` (7 chapters and `another chapter`): the chapter is named, the answers of its provisions are not read |
| Art 88(2) | Art 4(18), (19) (K2) | not called: see 4.3 |
| Art 89(1) | Art 5(1)(b) (the keel's core) | the keel's choice `Art 5(1)(b) purpose of archiving, research or statistics` |
| Art 89(2), (3) | Arts 15, 16, 18, 19, 20, 21 (P2) | the choice `Art 89(2) and (3) right of the data subject` (7 rights, Article 17 included so that a right the text does not name has a place, and `some other right`): the rights are named, P2's answers are not read |
| Art 90(1) | Art 58(1)(e), (f) (P6) | `the powers are those of the supervisory authorities laid down in points (e) and (f) of Article 58(1)`, BOOLEAN |
| Art 91(2) | Chapter VI (P6) | `the specific supervisory authority fulfils the conditions laid down in Chapter VI of this Regulation`, BOOLEAN |
| every function that asks "the person is the data subject", "the body is a controller", "the body is a processor" | Art 4(1), (7), (8) (keel) | plain BOOLEANs, as in P2 (LESSONS-P2.md, lesson 2): `the person is the data subject` (Arts 77(1), 78(2), 79(1), 80(1)), `the body is a controller involved in the processing`, `the body is a processor` (Art 82(2)); a caller derives each with `Art 4(1) ...`, `Art 4(7) ...`, `Art 4(8) ... EQUALS JUST TRUE` |

The table that maps each constructor of `Art 83(4) to (6) infringed provision` to the part that answers whether it was infringed, and to the answering functions where a plan gives them (so that a lead can wire the merged folder).
Names are given by their label and first words, as the plans give them; the full names are in PLAN-P1.md section 3.3 and PLAN-P2.md section 3.0.
No plan of P3, P4, P5 or P6 was available to P9, so for those groups the answering function is that part's own function for the Article and none is named.

| constructors | provision of Article 83 | answering part | answering functions where the plans give them |
| --- | --- | --- | --- |
| `Art 83(4)(a) Article 8` | 83(4)(a) | P1 | `Art 8(1) the processing of a child's personal data meets the condition of Art 8(1)`, `Art 8(2) ...`, `Art 8(3) ...` (PLAN-P1.md 3.3) |
| `Art 83(4)(a) Article 11` | 83(4)(a) | P1 | `Art 11(1) ...`, `Art 11(2) the controller informs the data subject ...` (a `Duty outcome`) |
| `Art 83(4)(a) Article 25` to `Article 34` (10) | 83(4)(a) | P3 (Articles 25 to 34) | none given |
| `Art 83(4)(a) Article 35` to `Article 39`, `Article 42`, `Article 43` (7) | 83(4)(a) | P4 | none given |
| `Art 83(4)(b) Article 42 (the certification body)`, `Article 43 (the certification body)` | 83(4)(b) | P4 | none given |
| `Art 83(4)(c) Article 41(4) (the monitoring body)` | 83(4)(c) | P4 | none given |
| `Art 83(5)(a) Article 5` | 83(5)(a) | P1 | `Art 5(1)(a)` to `Art 5(1)(f)`, `Art 5(2) the body is responsible ...`, `Art 5(2) the controller is able to demonstrate ...` |
| `Art 83(5)(a) Article 6` | 83(5)(a) | P1 | `Art 6(1) the condition is met that at least one of points (a) to (f) applies`, `Art 6(3) the basis ...`, `Art 6(3) the purpose ...`, `Art 6(4) the controller takes into account ...` (a `Duty outcome`) |
| `Art 83(5)(a) Article 7` | 83(5)(a) | P1 | `Art 7(1) the controller is able to demonstrate ...`, `Art 7(2) the request for consent is presented clearly ...` (both `Duty outcome`), `Art 7(2) the part of the declaration is binding`, `Art 7(3) ...`, `Art 7(4) ...` |
| `Art 83(5)(a) Article 9` | 83(5)(a) | P1 | `Art 9(1) the processing of personal data of a category named in paragraph 1 is prohibited`, `Art 9(2) one of points (a) to (j) applies`, `Art 9(3) ...`, `Art 9(4) ...` |
| `Art 83(5)(b) Article 12` | 83(5)(b) | P2 | `Art 12(1) the controller takes appropriate measures ...`, `Art 12(2) the controller facilitates the exercise of data subject rights ...`, `Art 12(2) the controller shall not refuse to act on the request ...`, `Art 12(3) the controller provides information on action taken ...`, `Art 12(3) the controller informs the data subject of the extension ...` (`Duty outcome`), `Art 12(4) the controller informs the data subject of the reasons for not taking action ...` (`Duty outcome`), `Art 12(5) the information, communication or action is provided free of charge` (PLAN-P2.md 3.0) |
| `Art 83(5)(b) Article 13` | 83(5)(b) | P2 | `Art 13(1) the controller provides the data subject with all of the following information`, `Art 13(2) ...`, `Art 13(3) ...` (each a `Duty outcome`) |
| `Art 83(5)(b) Article 14` | 83(5)(b) | P2 | `Art 14(1) ...`, `Art 14(2) ...`, `Art 14(4) ...`, `Art 14(5)(b) the controller takes appropriate measures to protect the data subject's rights and freedoms ...` (each a `Duty outcome`), `Art 14(3) the controller provides the information ... within the time that paragraph 3 allows` |
| `Art 83(5)(b) Article 15` | 83(5)(b) | P2 | `Art 15(1) the data subject has the right to obtain from the controller confirmation ... / access ... / the following information`, `Art 15(2) ...`, `Art 15(3) the controller provides a copy of the personal data undergoing processing` (`Duty outcome`) |
| `Art 83(5)(b) Article 16` | 83(5)(b) | P2 | `Art 16 the data subject has the right to obtain from the controller the rectification of inaccurate personal data`, `Art 16 the data subject has the right to have incomplete personal data completed` |
| `Art 83(5)(b) Article 17` | 83(5)(b) | P2 | `Art 17(1) the data subject has the right to obtain from the controller the erasure of personal data ...`, `Art 17(2) the controller takes reasonable steps ...` (`Duty outcome`) |
| `Art 83(5)(b) Article 18` | 83(5)(b) | P2 | `Art 18(1) the data subject has the right to obtain from the controller restriction of processing`, `Art 18(2) ...`, `Art 18(3) the controller informs the data subject ...` (both `Duty outcome`) |
| `Art 83(5)(b) Article 19` | 83(5)(b) | P2 | `Art 19 the controller communicates any rectification, erasure or restriction of processing ...`, `Art 19 the controller informs the data subject about those recipients ...` (both `Duty outcome`) |
| `Art 83(5)(b) Article 20` | 83(5)(b) | P2 | `Art 20(1) the data subject has the right to receive the personal data ...`, `Art 20(1) ... the right to transmit those data to another controller ...`, `Art 20(2) ...` |
| `Art 83(5)(b) Article 21` | 83(5)(b) | P2 | `Art 21(1) the data subject has the right to object ...`, `Art 21(1) the controller shall no longer process the personal data ...`, `Art 21(2) ...`, `Art 21(3) the personal data shall no longer be processed for direct marketing purposes`, `Art 21(4) ...`, `Art 21(5) ...`, `Art 21(6) ...` |
| `Art 83(5)(b) Article 22` | 83(5)(b) | P2 | `Art 22(1) the data subject has the right not to be subject to a decision based solely on automated processing ...`, `Art 22(3) ... the controller implements suitable measures ...` (`Duty outcome`), `Art 22(4) ...` |
| `Art 83(5)(c) Article 44` to `Article 49` (6) | 83(5)(c) | P5 | none given |
| `Art 83(5)(d) an obligation pursuant to Member State law adopted under Chapter IX` | 83(5)(d) | none: the law is the Member State's (P9's Articles 85 to 91 say what it may contain) | none |
| `Art 83(5)(e) non-compliance with an order or a temporary or definitive limitation on processing or the suspension of data flows pursuant to Article 58(2)`, `Art 83(5)(e) failure to provide access in violation of Article 58(1)`, `Art 83(6) non-compliance with an order of the supervisory authority as referred to in Article 58(2)` | 83(5)(e), 83(6) | P6 | none given |
| `Art 83(4) to (6) a provision that paragraphs 4, 5 and 6 do not name` | none | none | none (Articles 10, 24, 50 and the rest answer `NOTHING`) |

**How a caller adapts an answering function to "the provision was infringed".**
A caller who has the answer of the answering function chooses the constructor of the infringed provision only where the provision was infringed, in words as follows.
`JUST FALSE`, or `the duty arises and is not met`, means the provision was infringed (PLAN-P1.md 4.2: "an unmet principle is `JUST FALSE` or `the duty arises and is not met`"; PLAN-P2.md 4.2: the same for Articles 12 to 22).
`JUST TRUE`, `the duty arises and is met` or `the duty does not arise` means the provision was not infringed on those facts.
`NOTHING` stays `NOTHING`: it is not "not infringed", and a caller must not choose the constructor on a `NOTHING`.
Two cautions.
A function that answers `JUST TRUE` for "the data subject has the right ..." (PLAN-P2.md, Articles 15 to 22) says that the right exists and not that it was met; the infringement is read from the controller's duty function beside it (`Art 15(3) the controller provides a copy ...`, `Art 17(2) ...`, `Art 19 ...`), as PLAN-P2.md 4.2 says ("a right that is unmet is the controller's unmet duty").
A function that answers `JUST TRUE` for a condition (`Art 6(1) the condition is met that at least one of points (a) to (f) applies`, `Art 9(2) one of points (a) to (j) applies`) says that a lawful route exists: `JUST FALSE` there means that the Article's requirement was not met and the provision was infringed, `JUST TRUE` means it was not.

PLAN-P1.md 4.2 says Article 83 names neither Article 10 nor Article 24; the text at lines 989 and 993 agrees (checked by reading both lines).
Article 24 is `a provision that paragraphs 4, 5 and 6 do not name`, so its infringement carries no tier in the text, and `NOTHING` is the answer: a caller must not turn it into "no fine" (the other reading is a closed catalogue, `JUST FALSE`: fork F83-9 in NOTES).

### 4.2 Seams other parts will have with P9's range (answer to take as an input, with the name to use)

I grepped the consolidated text for every cross-reference to Articles 77 to 91 and to Chapters VIII and IX outside lines 941-1039; I did not read the asking provisions whole.

| asking provision (part) | answering provision | input (name, type) |
| --- | --- | --- |
| Art 5(1)(b) deeming sentence, Art 5(1)(e), Art 9(2)(j) (P1; lines 80, 83, 132) | Art 89(1) | `the processing is in accordance with Article 89(1)`, BOOLEAN (PLAN-P1.md 4.1). P9 answers it as `Art 89(1) the processing is in accordance with Article 89(1)` (MAYBE BOOLEAN, six inputs: see 3.0); a caller turns the answer into P1's BOOLEAN with `EQUALS JUST TRUE` |
| Art 17(3)(d), Art 21(6) (P2; lines 239, 270) | Art 89(1) | `the processing is in accordance with Article 89(1)` (Art 17(3)(d)) and `the processing is pursuant to Article 89(1)` (Art 21(6)), BOOLEAN: the same function; "pursuant to" is read as "in accordance with" (fork F89-6) |
| Art 14(5)(b) (P2; line 203) | Art 89(1) | none: P2 does not read "subject to the conditions and safeguards referred to in Article 89(1)" ("in particular", fork F14-3 of P2) |
| Art 28(10) (P3; line 352) | Arts 82, 83, 84 | none: "Without prejudice to Articles 82, 83 and 84" asks for no answer |
| Art 40(2)(k) (P4; line 493), Art 41(4) (line 514), Art 43(7) (line 552) | Arts 77, 79; Chapter VIII | none: "without prejudice to" |
| Art 47(2)(e) (P5; line 601) | Arts 77, 79 | none read: a list of what binding corporate rules must specify ("the right to lodge a complaint with the competent supervisory authority and before the competent courts"); a part that must test it may take `Art 77(1) the data subject has the right to lodge a complaint with a supervisory authority` and `Art 79(1) the data subject has the right to an effective judicial remedy where he or she considers that his or her rights have been infringed` (MAYBE BOOLEAN) |
| Art 57(1)(f) (P6; line 699) | Art 77, Art 80 | `Art 77(2) the supervisory authority informs the complainant on the progress and the outcome of the complaint including the possibility of a judicial remedy pursuant to Article 78` (MAYBE `Duty outcome`) states the duty to inform; Art 57(1)(f) adds "within a reasonable period", which P6 owns |
| Art 58(2)(i) (P6; line 739) | Art 83 | `Art 83(2) the administrative fine is imposed in addition to, or instead of, a measure referred to in points (a) to (h) and (j) of Article 58(2)` (MAYBE BOOLEAN, inputs `the measure is one of those ...`, `how the fine relates to the measure`) and `Art 83(4) to (6) the greatest administrative fine for an infringement of the provision, in EUR` (MAYBE NUMBER) |
| Art 70(1)(k) (P8; line 877) | Art 83 | none: guidelines on "the setting of administrative fines pursuant to Article 83" are the Board's task |
| Art 6(2), Art 6(3) (P1; lines 96, 100) | Chapter IX | none: "other specific processing situations as provided for in Chapter IX" points at Articles 85 to 91; P1 takes the Member State's law as plain BOOLEANs and does not read an answer of P9 |
| Art 78(2), Art 78(4) read the answers of P6 and P7 | see 4.1 | |

Shared names other parts may ask with the same name and type: `the supervisory authority is competent pursuant to Articles 55 and 56` (BOOLEAN), `the person is the data subject` (BOOLEAN; P2 uses the same name), `the processing infringes this Regulation` (BOOLEAN).
Alias to reconcile at the merge: P2's `the body is the controller` and P9's `the body is a controller involved in the processing` are one fact asked in two words; P9 did not take P2's name because P2's plan was read after the function was written (not checked against P2's code).

### 4.3 Where P9 departs from a plan or a lesson

- PLAN-K2.md 4 says Article 83 calls K2's `Art 4(18) 'enterprise'` and `Art 4(19) 'group of undertakings'`.
  Article 83(4) to (6) says "undertaking", which Article 4 does not define (point (18) defines 'enterprise', point (19) 'group of undertakings'), and the text does not say that the turnover is that of a group; recital 150 does, by Articles 101 and 102 TFEU, and a recital is not encoded.
  So `the infringer is an undertaking` and the turnover are plain inputs.
- LESSONS-P2.md lesson 14 says to use K2's `Art 4(19)` where one exists.
  Article 88(2) names "a group of undertakings, or a group of enterprises engaged in a joint economic activity" as an occasion for the measures; whether that occasion arises is the plain fact `the matter arises in the case`.
  Calling `Art 4(19)` would add two inputs (a controlling undertaking, every other undertaking controlled by it) and still not decide "a group of enterprises engaged in a joint economic activity", which no point of Article 4 defines.
  Recorded in the fork register as F88-3.
- PLAN-P1.md 4.2 asks one input per answering function for Article 83(4)(a) and (5)(a); P9 takes the one choice above (section 4.1).
- PLAN-P1.md section 6 says an input's name is the layer-1 fact's name.
  Where a layer-1 parameter is one word (`person`, `chapter`, `right`, `provision`), the seat names the fact in words (`the kind of person or body I am`, `the chapter`, `the right`, `the provision infringed`), and where a layer-1 function takes a list, the seat asks one yes or no per item and builds the list in a seat helper.
  NOTES, Findings, lists the fifteen names concerned.

## 5 Traps on the stable binary that I met

Loud means the binary stops with an error; silent means it answers wrongly with no error.

- **Silent.** A `#TRACE` result is not an assertion and `check.sh` does not count it; P9 reads all 78 traces with `notes/trace-view.py` against their `-- expected` comments, and two comments said FULFILLED where the result is the standing open permission (a `MAY` with no deadline): the comments were wrong, not the code.
- **Silent.** A `WITHIN` limit is an instant on the trace's clock (a `NUMBER`), while the decision function beside it compares `DATE`s; the two are separate encodings of one deadline, tied together only by the tests of the two (Arts 83(9), 84(2), 88(3), 90(2)).
- **Silent.** A one-line `NOT a OR b` reads as `NOT (a OR b)`; every `NOT` in P9's files is bracketed.
- **Silent.** `Art 83(4) to (6) the greatest administrative fine for an infringement of the provision, in EUR` answers `NOTHING` for a provision the paragraphs do not name; the helper beside it that answers `0` for such a provision exists only to let Article 83(3) take a maximum, and is not an answer about a fine.
- **Silent.** The layer-1 amount functions (`Art 83(3) the amount specified for the gravest infringement, in EUR`, `Art 83(4) to (6) the greatest administrative fine for an infringement of the provision, in EUR`) do not read whether the infringer is a public authority or body; Art 83(7) leaves "whether and to what extent" to the Member State, and the seats read it (the seat helper `P9 <seat> the amount, where the infringer may be a public authority or body`, F83-5). A caller outside P9 that reads those functions for a public authority must read `Art 83(7) an administrative fine may be imposed on the public authority or body` too; a comment in the header of `P9-art-83b.l4` records the same limit, and the State's rules may set a lower limit than the ceiling, which no question asks.
- **Silent.** `max 10_000_000 (turnover TIMES 2%)` is the higher of the two sums "whichever is higher"; for a body that is not an undertaking only the euro sum applies, and the turnover is not read.
- **Loud.** Several inputs separated by commas on one `GIVEN` line is a parse error (`unexpected IS`); P9 writes one `GIVEN` and continues on the next lines, aligned.
- **Loud.** `DECLARE ... IS ONE OF A, B` on one line is a parse error; the constructors go on separate lines, backticked.
- **Loud.** A MAYBE argument written `JUST TRUE FALSE` gives "expects 2 arguments, but you are applying it to 3"; write `(JUST TRUE) FALSE`.
- **Silent, environment.** `l4 run` prints `Warning | [Import Resolution] Multiple differing copies of module prelude (and daydate)` on this machine; `check.sh` does not count it.
- **Silent.** The keel's `check.sh` came without the execute bit in this deposit; `chmod +x check.sh` was the only change to it.

## 6 The seat layer

Seats of P9: a data subject `[subject]` (45 questions, required), a controller `[controller]` (56), a processor `[processor]` (26) and a certification or monitoring body `[certbody]` (3), in the form of PLAN-P1.md section 6.
Question names begin `Under Article N, as a data subject,`, `Under Article N, as a controller,`, `Under Article N, as a processor,` or `Under Article N, as a certification or monitoring body,`.
Every question has `@export` and every input has a `@desc` of the form PLAN-P1.md section 6 gives.
The cases for each seat are in `P9-cases-seat-<slug>.l4` (185, 228, 113 and 24 assertions) and the mirror cases in `P9-cases-mirror.l4` (278 assertions in 47 groups).
There are no seat questions for the notification duties of a Member State to the Commission (Arts 83(9), 84(2), 85(3), 88(3), 90(2)), for Art 83(1) and (2) from the data subject's seat, or for the duties of a court or a supervisory authority from the point of view of the court or the authority: a person asks what the duty means for them, and where that is nothing they can state, there is no question (NOTES, Seats).

## 7 What P9 did not see

The text of every Article outside 77 to 91, except the lines the keel and the plans quote.
So every input that names another part's provision (Arts 55, 56, 58, 64, 65, Chapter VI, the Articles in the table of section 4.1) is the fact the cross-reference in my range asks for, not a fact checked against the answering Article.
No recital other than 142 (Article 80) and 150 (Article 83) was read.
