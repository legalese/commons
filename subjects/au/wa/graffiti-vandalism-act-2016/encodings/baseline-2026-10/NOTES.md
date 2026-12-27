# Graffiti Vandalism Act 2016 (WA): baseline encoding for three seats

BASELINE, 25 October 2026. Not for public use as advice.

## Method

Written straight from the deposited text with the `writing-l4-rules` skill. It follows the design the main session set for Michael (the D1 to D8 decisions below) and the defaults ruled on 2026-10-18.

There are three modules:

- `gva-core.l4`, a seat-neutral core of the Act's operative provisions, in its own actors and terms, with ten regulative rules;
- `gva-dates.l4`, a small date module (no `daydate` import). It also holds the Interpretation Act 1984 s 61(1)(e) move of a last day off an excluded day, with the excluded days of s 61(2) worked out from the Public and Bank Holidays Act 1972 Second Schedule;
- `gva-seat.l4`, one seat layer for all three seats. It IMPORTs the core, restates no rule, and projects each regulative rule a seat meets into plain questions.

There are two case files: `gva-cases-core.l4` and `gva-cases-seat.l4`.

**What the site's question form needs from a seat layer:** the seat, and each situation a question arises in, as shared inputs, each of which settles a question to `does not arise for you` on its own. The form asks only the inputs that can still change an open question, so a question it should drop must take the fact that drops it, and the questions of one situation must all take the same input (D8).

Checked with the stable `l4` of VS Code extension 1.6.98, with `JL4_LIBRARY_PATH` unset. There was no pipeline, no coverage table and no human gate. An independent verification pass (gva-ver, 25 October 2026) found 3 major and 6 minor issues; the fix pass that followed is recorded under "Fixes after the verification" below. A situations pass (gva-sit, 25 October 2026) then applied D8; it is recorded under D8 and points D8.1 to D8.9. An independent verification of that pass (gva-sit-ver, 25 October 2026) found no error in the code. It raised one major point in D8's own split, which is for Michael, and some minor ones. The fix pass that followed (gva-sit-fix) changed no code; it recorded those points in D8.10 to D8.12 and widened D8.3 and D8.5. The main session then decided the major point for Michael: a correction to D8 (gva-d8c, 26 October 2026) makes the notice, not consent, the situation of the notice questions, and settles D8.5. It is recorded in D8.10, which replaces that point's open question. An independent verification of the correction (gva-d8c-ver, 26 October 2026) found no error in the code and no wrong answer. It raised one gap in the cases, two points for Michael and one already recorded. The fix pass that followed (gva-d8c-fix) added cases and changed no exported question; it is recorded in D8.13 to D8.15.

There was no earlier encoding of this Act, so nothing is replaced.

## Edition

The compilation of the Graffiti Vandalism Act 2016 (No. 16 of 2016) at legislation.wa.gov.au (law_a147110, mrdoc 29645), retrieved 7 September 2026. It is deposited at `../../registers/source-bundle/mrdoc_29645.txt`.

- **Commencement:** Part 1 on 11 July 2016; the rest on 12 October 2016.
- **Amendments included:** the Local Government Legislation Amendment Act 2016 (No. 26 of 2016) Pt 3 Div 14, in force 21 January 2017. It amended s 4.

These deposited Acts are read and cited, but not encoded:

- the Sentencing Act 1995 s 9 (`subjects/au/wa/sentencing-act-1995/`);
- the Interpretation Act 1984 ss 64 and 71 (`subjects/au/wa/interpretation-act-1984/`);
- the State Administrative Tribunal Act 2004 s 92 (`subjects/au/wa/state-administrative-tribunal-act-2004/`);
- The Criminal Code s 731 (`subjects/au/wa/criminal-code-act-compilation-act-1913/`);
- the Local Government Act 1995 s 1.4, for "owner" and "occupier" (`subjects/au/wa/local-government-act-1995/`).

These are encoded, as far as the Act's periods need them, in `gva-dates.l4`:

- the Interpretation Act 1984 s 61(1)(b), (e) and (2) (`subjects/au/wa/interpretation-act-1984/`);
- the Public and Bank Holidays Act 1972 s 5 and Second Schedule, apart from the days appointed by proclamation (`subjects/au/wa/public-and-bank-holidays-act-1972/`). The days are worked out as in that Act's baseline encoding (`pbha-holidays.l4`), restated because l4 cannot import across folders. Easter is the Gregorian computus, that encoding's choice too.

## Checks

Each command was `l4 run <file>.l4`, run from this folder with the stable `l4` 1.6.98. `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read.

| File | Assertions written | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `gva-dates.l4` | 0 | 0 | 0 | 0 |
| `gva-core.l4` | 0 | 0 | 0 | 0 |
| `gva-seat.l4` | 0 | 0 | 0 | 0 |
| `gva-cases-core.l4` | 175 | 175 | 0 | 0 |
| `gva-cases-seat.l4` | 319 | 319 | 0 | 0 |

- **`gva-cases-core.l4`** has 22 `#TRACE`s, each with an `-- expect:` line, and each was read and came out as expected:
  - 12 breaches: s 5 twice, s 6 once, s 7 twice, s 18 twice, s 24 once and ss 27-28 four times;
  - 5 rules still waiting: s 5, s 18, the s 19(3) permission after a reasonable excuse, s 25, and the entry permission;
  - 3 permissions lapsed without a breach: s 22 twice (a notice whose 28th day is Easter Monday, and one whose 28th day is a working day) and s 23;
  - 2 fulfilled after the lapse: further time allowed to object, and an extension sought.
- **`l4 check gva-seat.l4`** reports `Check succeeded`.
- **A script read every `@export` block in `gva-seat.l4`** and listed each question's inputs with their types and `@desc` text (gva-sit; re-run after the D8 correction, gva-d8c, with the correction's table of which question takes which situation input, and where). It found 38 exported questions, with the same names and question texts as before D8.
  - Each takes `my role` IS A Role as its first input, with `@desc Which of these describes you`.
  - Each of the six situation inputs (D8) has the same name, type and `@desc`, character for character, in every question that takes it, as a situation or as an ordinary input. Each comes straight after `my role`, except the objection, which comes after the notice in the s 24 question. Consent is also an ordinary input of "Must I have the graffiti obliterated" (3rd, after the notice), and the objection of the s 19 question (7th).
  - In each question with a situation input, the role branch reads that input before anything else, through the expected check: `the notice situation does not hold` in 12 notice questions, `no notice, or I am not an affected person` in the six of an affected person's own times (D8.10), and the accusation, entry, removal-work and consent checks in the rest.
  - None takes a DEONTIC or EVENT input: their inputs are BOOLEAN, NUMBER, DATE, Role and five plain enumerations.
- **`gva-cases-seat.l4` has 319 cases:** 7 on the rule-run helper; 76 asking each question for the two roles it is not about; 39 asking each question, for its own role, with each value of its situation input under which the situation does not hold (every later input ASSUMEd); and 197 in the situation that holds. The 39 are: no notice for the 18 notice questions, the occupier whose landlord was given the notice for the six of an affected person's own times, no objection for s 24, consent for ss 25 and 5, the three entry questions, s 12, and the eight accusation cases. Of the 197, 19 ask every notice question, and the first s 18 question, on one notice given for graffiti said to be put up without consent (D8.10). Each of the nine questions of an affected person's rights (written reasons, may I object, the three of s 22(2), may I apply now, and the three of s 23(3)) is asked for each of the four notice values under which the person is an affected person (s 20), as well as for the occupier whose landlord was given the notice and for no notice (D8.13).
- **Old-against-new comparisons** (gva-d8c), by `#EVAL` rows run on both versions with the same inputs, after the verifier's comparison (gva-sit-ver). Up to 300 rows a question, sampled where the inputs allow more; no error or warning in any run.
  - Against 7fe8ca81f (D8 before the correction), 3 696 rows over all 38 questions, where the situation holds and nothing in the correction changes the answer: consent TRUE on the old side; the five notice values but no notice; the six without the occupier of D8.10 (4). The 20 questions the correction does not touch were run over every value of their situation inputs. No row differs.
  - Against 42f6e7a9a (before D8), 3 113 rows over the 18 notice questions with a notice given, the occupier of (4) left out of the six. "Must I have the graffiti obliterated" was run with consent TRUE and FALSE, so its 42f6e7a9a answers are restored (D8.10 (2)); the other 17 took no consent then and take none now. No row differs.
  - The rows the correction changes, against 7fe8ca81f: for the occupier of (4), every row of the six differs (522 rows: 7fe8ca81f gave a date, an outcome or yes, now `does not arise for you`); for no notice, every row of the 18 is `does not arise for you` in both.
- **Negative controls**, each on a scratch copy, each caught:
  - with the s 61(1)(e) move switched off, 17 seat cases and 13 core cases fail;
  - with the written-notice date ignored in the s 23 route, the 2 cases of an application made before a later written notice fail;
  - with the s 12 owner fact ignored, the tenant case fails in the seat cases and 2 core cases fail.
- **Negative controls for D8** (gva-sit), each on a scratch copy. Each moves a read in front of a situation check:
  - the notice read before consent: the 18 cases without consent failed (this control was for the order the correction removed);
  - an entry fact read before the entry situation: its case fails;
  - the s 5 consent read before the accusation: the s 6 case fails (with 3 cases that ASSUME that consent anyway);
  - the s 24 decision read before the objection: its case fails;
  - the s 12 owner fact read before the removal-work situation: its case fails;
  - the accusation read before the role, in the s 5 fine question: the seller and owner cases fail. With the helper written with OTHERWISE, as before, the same move is not caught (finding 31).
- **Negative controls for the D8 correction** (gva-d8c), each on a scratch copy of `gva-seat.l4`, with `gva-cases-seat.l4` run against it:
  - consent read before the notice in "Must I have the graffiti obliterated": its no-notice case and its notice-to-my-occupier case fail (2);
  - the six of an affected person's own times checked with `the notice situation does not hold` instead: their six cases for the occupier of D8.10 (4) fail;
  - the objection read before the notice in s 24: its no-notice case fails;
  - the further days read before the notice in "By what date must I lodge my objection": its no-notice and (4) cases fail (2);
  - the notice read before the role in "Can the local government still allow me further time to object": its accused and seller cases fail (2). With `no notice, or I am not an affected person` written with OTHERWISE, the same move is not caught (finding 31), so that helper lists every value.
- **Negative controls for the added cases** (gva-d8c-fix), each on a scratch copy of `gva-seat.l4`, run with the 319 cases and with the 306 cases of 28b4d88ac:
  - `no notice, or I am not an affected person` made TRUE for an occupier who was given the notice, which would hide the six from a tenant given it: 6 of the 319 fail; all 306 passed (the verifier's finding, D8.13);
  - the same helper made TRUE for an owner whose occupier was given the notice: 6 fail (3 before);
  - `the s 20 position of` made "someone else" for an occupier who was given the notice: 3 fail (written reasons, may I object, may I apply now; 1 before);
  - "Did I lodge my objection in time", "By what date must I apply to the State Administrative Tribunal" and "Did I apply to the State Administrative Tribunal in time", each on its own, made to arise only for the person given the notice, so not for an owner whose occupier was given it: 1 fails for each; none was caught before.
- **`l4 batch`** was run on two questions as a spot check in the first pass. The entry question returns `no` at 23.99 hours and `yes` at 24. `l4 batch` requires every input in each row, even inputs the function never reads (finding 28). So "never asked" is shown by the ASSUMEd inputs in `gva-cases-seat.l4`, not by batch rows.

## Seats

The seat is a parameter. Every exported question takes `my role` first ("Which of these describes you"), as one of:

- `I put graffiti on property, or am accused of it`: the individual to whom the law is applied (ss 5, 6, 8, 10, 13). This seat comes first.
- `I sell spray paint or wide markers`: the seller on whom s 7 puts a duty. A shop or small business is fine.
- `I own or occupy property with graffiti on it`: the owner or occupier on whom Part 3 puts duties and costs, with the rights to object, seek review and refuse entry.

The local government is an actor in the core, with duties and powers. It is never a seat. Nor are the court, the State Administrative Tribunal or the police.

Within a role, the situation is a parameter too (D8, below).

**Questions by role.** These are the exported names, in the layer's order.

- **Accused** (9):
  - `Is it an offence for me to put this mark on this property`
  - `What is the most I can be fined for damaging property by graffiti`
  - `What is the longest I can be imprisoned for damaging property by graffiti`
  - `What is the least penalty I can be given for damaging property by graffiti`
  - `How many hours of unpaid community work must my community order require`
  - `Can the court order me to restore the property or pay for its restoration`
  - `Can the court order this thing of mine forfeited`
  - `Is it an offence for me to have this thing with me`
  - `What is the most I can be fined for having a thing to use for graffiti`
- **Seller** (4):
  - `Is this item a graffiti implement`
  - `Is my sale of this item to this buyer an offence`
  - `Do I have the defence that I believed the buyer was an adult`
  - `What is the most I can be fined for selling a graffiti implement to a child`
- **Owner or occupier** (25):
  - s 18: `Can the local government require me to have the graffiti obliterated`, `Must I have the graffiti obliterated`, `By what date must the graffiti be obliterated`, `Has the notice been complied with in time`, `What is the most I can be fined for not complying with the notice`, `How much is the further fine for each day the notice is not complied with`, `Must the owner be told in writing that the notice was given`
  - s 19: `What may the local government do if the notice is not complied with`, `Can I get some of what the notice cost me back from the owner or occupier`
  - ss 20-22: `Must I be given written reasons for the notice and told of my rights`, `May I object to the notice`, `By what date must I lodge my objection`, `Did I lodge my objection in time`, `Can the local government still allow me further time to object`
  - s 23: `May I apply to the State Administrative Tribunal for a review now`, `By what date must I apply to the State Administrative Tribunal`, `Did I apply to the State Administrative Tribunal in time`, `Can I ask the Tribunal to extend my time to apply`
  - s 24: `Is the notice suspended while my objection or review is decided`
  - ss 27-30: `May the local government enter my land`, `How much notice of entry must I be given`, `Must the person entering tell me the power under which they enter`
  - ss 25 and 5: `May the local government remove graffiti put on my property without consent`, `Was it an offence to put this mark on my property`
  - s 12: `Can I be sued if someone is hurt removing graffiti on my property`

**Situation inputs by role** (D8):

- the accused's 9 questions: 8 take `what I am accused of`; forfeiture takes no situation input;
- the seller's 4: none takes a situation input;
- the owner's or occupier's 25: each takes one. 18 take the notice, and 1 of the 18 also the objection; 3 take consent (the first s 18 question, s 25 and the owner's s 5 question); 3 take the entry situation, and 1 the s 12 situation (D8, as corrected in D8.10). "Must I have the graffiti obliterated" also takes consent, as an ordinary input after the notice.

Twelve questions settle on the role and their situation inputs alone, with nothing else asked:
- the s 5 fine, the s 5 prison term, the s 10 hours, the s 8 order and the s 6 fine;
- the daily fine, the owner told, the written reasons, further time to object and the SAT extension;
- the hours of notice of entry, and s 30.

**Mirror cases.** The accused's s 5 question and the owner's "was it an offence" question are asked on the same facts in `gva-cases-seat.l4`. A fence sprayed without consent is yes from both seats, and a sticker no from both. For the fence sprayed with the owner's consent, the accused's answer is no, and the owner's question does not arise (D8: consented graffiti is a s 18 matter). The two do not conflict.

## Design decisions

Michael decided D1 to D7, through the main session. They are followed as set out here; where the encoding meets one in a way the decision did not spell out, that is said under the decision.

- **D1. The core is seat-neutral** (`gva-core.l4`) and uses the Act's own actors: `the person`, `the seller`, `the notice recipient`, `the affected person` and `the local government`.
  - Duties, prohibitions and permissions with deadlines are regulative rules: s 5, s 6, s 7 (with the s 7(2) defence), s 18 (with the time the notice gives, the s 18(2) manner and the s 18(5) excuse), s 22, s 23 (from the day the right arose), s 24, and ss 27-28.
  - Two permissions without deadlines are rules as well, because they are what a rule's LEST leads to or what the owner meets: the s 19(3) power to obliterate (the s 18 rule's LEST after a reasonable excuse) and s 25. That makes ten rules (open point 5).
  - Computations are functions: the penalties, the minimum penalty for an adult or a child, the s 18(5) daily further fine, the s 19(4) cost recovery (who the debt is due from) and the court's power to apportion (s 19(5)-(7)).
  - The local government is an actor, never a seat.
- **D2. The seat is a parameter.** `DECLARE Role IS ONE OF` the three names above, unchanged. Every exported question takes `my role` IS A Role first, with `@desc Which of these describes you`.
- **D3. There is one seat layer**, `gva-seat.l4`, for all three seats. There is no per-seat layer and no per-seat deployment.
  - This departs from CLAUDE.md's `<prefix>-seat-<party>.l4` pattern for further seats.
  - One deployment serves all three seats, for example `au-wa-graffiti-vandalism-act-2016` (33 characters).
- **D4. Every answer type has an explicit `does not arise for you`.**
  - The types are `Yes or no`, `Amount`, `Years`, `Hours`, `Date answer`, `Done in time or not`, `Least penalty`, `What the local government may do`, `Who may be ordered to pay me back` and `Whether I can be sued`.
  - A question about another role returns `does not arise for you` without reading any other input. `gva-cases-seat.l4` asks all 38 questions for the two roles they are not about, with ASSUMEd inputs that would stop evaluation if read.
  - Ten questions settle on the role alone, so the form can drop them: fines and prison terms, the least hours, the s 8 order, the daily fine, further time to object, the SAT extension, the hours of notice of entry, and s 30. Under D8 these ten settle on the role and their situation inputs, as do the owner told and the written reasons (see "Questions by role").
- **D5. Each regulative rule is projected into plain questions.**
  - (a) Does it apply to me?
  - (b) By when? The deadline is computed from the same function the rule's WITHIN uses (`the days the notice allows`; `s 22(2) -- the last day to object`; `s 23(3) -- the last day to apply`, through `s 23(3) -- the days from the day the right arose to the last day to apply`; `s 28(3) -- the hours of notice ...`), never from a restated number.
  - (c) Have I complied? The rule is run over what happened, inside the question, with CONSIDER EVALTRACE ... WHEN FULFILLED.
    - D5 asked for a test that a breach is told apart on the stable l4, with deadline arithmetic as the fallback if it is not. `WHEN BREACH` does not parse, and OTHERWISE takes a breach and a waiting rule alike (finding 20).
    - The outcomes the questions need are still told apart by running the rule. Where the act was done, FULFILLED means in time. Where it was not, the helper runs the rule against the act done now, and FULFILLED then means still open. So the three outcomes (done in time, not done in time, still open until) come from the rule, and the fallback was not needed for them. This is a judgment on D5, recorded so Michael can overrule it.
    - The fallback is used where the rule truly cannot tell: an act dated before the rule starts counts as in time (finding 23). The s 22 objection lodged before the notice, the s 23 application made before the right arose, and the s 18 obliteration before the notice are settled from the dates first.
  - (d) What follows if not?
  - No exported question takes a DEONTIC or EVENT input; the rules and events are built inside the seat layer.
- **D6. The questions per role follow the guide,** with the additions listed below.
- **D7. Scope out:** s 2, Part 3 Div 1 delegations (ss 15-17), Part 4, Parts 5-6, s 11 and s 31.
  - s 12 is kept as a one-line owner question, because it is natural there.
  - Judgments are inputs, answered conditionally: unsightly or offensive, a manner acceptable to the local government, reasonable excuse, reasonable suspicion, reasonable grounds, gross negligence, and what is fair and reasonable.
- **D8. The situation is a parameter, like the seat.** The main session decided this for Michael after a first run of the site's question form.
  - **Why.** The form asks only the inputs that can still change an open question. It drops a question whose answer is `does not arise for you`, together with every input only that question needs. It cannot drop a question whose function does not take the fact that says the question does not arise. Before D8, an owner or occupier who answered that no notice had been given was still asked for dates. "By what date must the graffiti be obliterated", the objection and review deadlines, entry and the rest stayed open, because those functions did not take that fact.
  - **The rule.** Within a role, every question that arises only in a situation takes that situation's fact as an input placed straight after `my role`. When the situation does not hold, it returns `does not arise for you` without reading any other input, exactly as D4 does for the role.
  - **One input per situation.** The questions of one situation share one input: the same name, the same type and the same `@desc`, character for character. So the form asks it once, and one answer removes every question of that situation.
  - A question that arises in every situation of its role takes no situation input. The seller's four questions arise for every seller, so the seller has none.
  - Every other answer is as before wherever the situation holds, and the 38 names, the core, the dates module and D1-D7 are unchanged.
  - **Corrected (D8.10, 26 October 2026).** The main session corrected D8 for Michael: the notice, not consent, is the situation of every question that needs a notice, and consent is a situation only where it is one. The table below is the corrected one.

  | Situation input | Type | Place | Taken by | Does not arise when |
  |---|---|---|---|---|
  | `the notice and me` | `The notice and me` (the existing input) | 2nd | 18 owner questions: every s 18 question but the first, both s 19 questions, the five of ss 20-22, the four of s 23, and s 24 | `no notice has been given to me, or to the owner or occupier of my property`; for the six of an affected person's own times (D8.10 (4)), also `it was given to the owner, and I occupy the property but do not own it` |
  | `I have objected or applied for a review` | BOOLEAN (the existing input) | 3rd, after the notice | s 24 (`Is the notice suspended while my objection or review is decided`). The s 19 question also takes it, 7th, as an ordinary input read only once the notice's time has run out | FALSE |
  | `the graffiti was put there with the consent of the owner or occupier` | BOOLEAN (the existing input) | 2nd | 3 owner questions: the first s 18 question, s 25 and the owner's s 5 question. "Must I have the graffiti obliterated" also takes it, 3rd, as an ordinary input (D8.10 (2)) | TRUE, for s 25 and s 5. The first s 18 question answers no when it is FALSE (D8.1) |
  | `the local government wants to come on to my land` | BOOLEAN (new) | 2nd | the three of ss 27-30 | FALSE |
  | `graffiti removal work has been or will be done on my property` | BOOLEAN (new) | 2nd | s 12 | FALSE |
  | `what I am accused of` | `What I am accused of` (new: `damaging property by graffiti (s 5)`, `having a thing with me to use for graffiti (s 6)`, `both`) | 2nd | 8 accused questions: the s 5 offence, fine, prison, least penalty, s 10 hours and s 8 order; and the s 6 offence and fine | the s 6 value, for the six s 5 questions; the s 5 value, for the two s 6 questions |

  - The new inputs' `@desc` texts:
    - `the local government wants to come on to my land`: "Whether the local government, or someone it authorised, wants to enter your land under Part 3 (to obliterate graffiti, or to see whether a notice has been complied with)".
    - `graffiti removal work has been or will be done on my property`: "Whether graffiti removal work is done on your property under the Act, or by someone doing community work under a court order".
    - `what I am accused of`: "What you did, or are accused of, under the Act".
  - The `§§§` headings of the owner's questions no longer carry a "(situation: ...)" note, since the inputs now carry the situations. Each names its section group (for example `s 18 -- a notice to remove graffiti`), and the site groups the form by them.
  - The exact question names for each input are in `encoding.json` (`"situation_parameters"`). The points D8 left open are D8.1 to D8.15 below. They are numbered apart from the findings, which also run to 31.

These are the points the design left open, and what was decided:

1. **The s 7(2) defence sits in the s 7 rule's LEST.** Where it is proved, the sale leads to FULFILLED (nothing more is owed); where it is not, it is a breach. So "Is my sale ... an offence" runs the rule with the defence facts, and the defence is also its own question.
2. **The s 18 rule takes only the days the notice allows and the reasonable excuse.** The s 18(1) conditions and "was the notice given to me" are in question (a), not in the rule: the rule is the duty a notice creates.
3. **The s 18(2) manner is the act's own field.** "In a manner acceptable to the local government" is `ensure the graffiti is obliterated` HAS `the manner`, and the rule matches only the acceptable manner. A cover-up the council rejects does not discharge the duty (asserted).
4. **The s 22 and s 23 permissions are written with DO, not MAY** (finding 21). Their LESTs are not breaches: the council may allow further time, and the person may ask the Tribunal for more time.
5. **There are ten regulative rules, not eight.** s 19(3) (the council may obliterate, the s 18 rule's LEST after an excuse) and s 25 (the council may obliterate graffiti applied without consent) are rules too. s 19(4), the cost recovery, is a function, as D1 says.
6. **The rule-run helper (`the outcome of`) is in the seat layer, not the core.** It is projection machinery, not a provision.
7. **The s 23 route is worked out from facts, not chosen.** The facts are whether an objection was lodged, whether written notice of the decision was given, and the days since lodging, all as at the day judged on: today, or the day of the application if one was made. For an application already made, the written notice counts only if it was given by that day, so the in-time question asks the day it was given. The core gives the first day, the day the right arose and the last day. The seat adds two outcomes the generic answer type needs for s 23(1)(b): `done too early, before the right to do it arose on` and `not open yet: it opens on`.
8. **`amount 0` is used where the role is right but the facts give no offence.** Examples are a notice given to the occupier rather than me, compliance in time, or a reasonable excuse. `does not arise for you` is kept for the role and, under D8, for a situation that does not hold.
9. **The owner or occupier states one fact about the notice:** who it was given to, and how they stand to the property (`The notice and me`, six values). That one input serves ss 18(3), 18(5), 19, 20, 21, 22 and 23. Under D8, as corrected (D8.10), it is also the notice situation, the second input of the questions of ss 18-24 after the first. s 12 asks separately whether the person is an owner of the place, since it is not a notice question.
10. **The prohibitions without a deadline (ss 5, 6, 7) have no (b).** Question (c) is the same as "is it an offence", which runs the rule over the act.
11. **The entry rule counts whole minutes from the notice of entry.** The seat truncates the stated hours to whole minutes, so 23.99 hours is short of 24.
12. **Questions were added where the text gives the owner something:**
    - s 18(3), the owner told in writing;
    - s 21, written reasons and rights;
    - s 30, the particulars of the power of entry;
    - further time to object after the 28 days (Interpretation Act s 64(1));
    - an extension of time from the Tribunal (SAT Act s 92).

    The seller also gets `Is this item a graffiti implement`.
13. **Forfeiture (s 13) is asked of the accused only.** s 13 also follows a seller's s 7 conviction, but that is not asked.
14. **The compliance questions pass FALSE for the excuse.** The reasonable excuse changes what follows a failure, not whether the act was in time, so the fine question asks it instead. A comment marks the placeholder.

### Fixes after the verification (gva-ver, 25 October 2026)

Each issue was checked against the deposit first. These were decided in the fix pass:

15. **Excluded days (verifier M2): fixed by encoding them.**
    - The last day to object (s 22(2)) and to apply for review (s 23(3)) moves off a Saturday, Sunday or Second Schedule public holiday to the next day that is not one (Interpretation Act s 61(1)(e), (2)).
    - The rules' WITHINs count to the moved last day, so (b) and (c) still share one count.
    - Not counted, because nothing deposited fixes them: the King's Birthday and other days appointed by proclamation (Public and Bank Holidays Act ss 7, 8 and the Schedule), public service holidays, and holidays in only part of the State. Each affected question says so in its text.
    - This departs from the "Act alone" default. It is made for the same reason s 61(1)(b) is used: the Act's periods need a counting rule.
    - The cases the verifier named now give the answers at law: lodging on 30 March 2027 is in time (29 March is Easter Monday); applying on 23 May 2027 is in time (22 May is a Saturday); applying on 6 June 2027 is in time (the last day is 8 June, after the weekend and Western Australia Day).
16. **The time in a s 18 notice is not moved.** It is the notice's time, not one a written law limits. If s 61(1)(e) does reach it, the last day can only be later, so the date given is the earlier, safer one (the same choice as finding 1).
17. **The s 23 route for an application already made (verifier M1): fixed.** The in-time question asks `the day I was given written notice of the decision`. A notice given after the application does not change the route it was made under. The verifier's case (objection 1 January 2027, applied 10 February, written decision 20 February) is now `done in time`, and asserted.
18. **The s 12 immunity (verifier M3): fixed.** The question asks `I am an owner of the place` (the LG Act s 1.4 owner, through s 3). An occupier who is not the owner gets `s 12 does not protect you: it protects only the owner of the place, not an occupier who is not its owner`, and gross negligence is not asked. The answer type is `Whether I can be sued`, with `does not arise for you`.
19. **D5 and its fallback (verifier m1): NOTES corrected; the helper kept.** The reason is under D5 above. The earlier claim that the design was "followed exactly" is withdrawn.
20. **s 19 (verifier m2): code and NOTES aligned with D1.** The s 19 rule is now only the s 19(3) permission. The s 19(4) cost recovery is a function, `s 19(4) -- who the local government may recover its reasonable cost from`, which the s 19 question uses. The `pay the local government ...` act is gone.
21. **The permission questions now look at time (verifier m3): fixed.**
    - `May I object to the notice` asks the day of the notice, any further days and today's date. It answers `yes` only while the time to object is open.
    - `May I apply to the State Administrative Tribunal for a review now` asks the day of the notice and the day the objection was decided. It answers `yes` only from the first day to the last day of the route open today.
    - Both run the rule over an act done today, as the (c) questions do. The verifier's case (no objection, notice 1 January 2027, asked 1 September 2027) is now `no`.
22. **The s 24 suspension in the s 19 question (verifier m4): fixed.** Once the time in the notice has run out, the question asks the four s 24 facts. While the notice is suspended it answers `nothing for now: the notice is suspended until the objection or review is decided (s 24)`.
    - The s 18 compliance, fine and date questions still count on the notice's own dates. How the notice's time runs after a suspension is the Act's silence (finding 4), and without the day of the objection a suspension cannot be placed against the notice's days. Their question texts now say that no allowance is made for a suspension.
23. **Entry "by when" (verifier m5): no change.** s 28(3) sets the least notice before entry, in hours. A date and time out would need the time the notice was given, and the question is what notice the owner must be given. The verifier rated it acceptable.
24. **Acts before a rule starts (verifier m6): fixed in the questions.** An objection lodged before the notice is `done too early, before the right to do it arose on` the notice day. An objection not lodged, asked about before the notice, is `not open yet`. An obliteration before the notice is `done in time`: graffiti already gone leaves the notice nothing to require. This last one is a reading. All three are settled from the dates before the rule is run, and asserted.

### Points D8 left open (gva-sit, 25 October 2026)

These are numbered D8.1 onwards, apart from the findings below, which also run to 31.

- **D8.1. The first s 18 question answers no without consent, not `does not arise`.** "Can the local government require me to have the graffiti obliterated" already took consent second. After the correction (D8.10) it is the one s 18 question with consent as its situation input. D8 asked for FALSE to give `does not arise` unless the text shows the answer no is more useful, and it does. s 18(1)(a) confines the notice to graffiti "applied to property with the consent of the owner or occupier", and s 25 gives the council its own power over the rest. An owner whose wall was tagged wants to know that they cannot be made to remove it, and `no` tells them so. With FALSE nothing else is read, so the form asks nothing more for it. The question keeps its answers.
- **D8.2. The owner's s 5 question no longer asks whether the person the property belongs to consented.** The owner's "Was it an offence to put this mark on my property" now takes consent second and arises only without it. In that situation neither the owner nor the occupier consented, and "my property" belongs to one of them. So the s 5(1) consent of "that other person" is FALSE by the situation's own terms. The old input `the person the property belongs to consented` could then only be answered no, so it was dropped, and FALSE is passed with a comment, as the question already passes TRUE for "the property of another person".
  - Its one old case with that consent TRUE (expected no) is now the case with consent TRUE, which does not arise.
  - An edge D8 gives up: a tenant lets someone paint the landlord's wall, and the landlord does not consent. The owner's question then does not arise (one of the owner or occupier consented), though s 5 may make the painting an offence against the landlord. The accused's s 5 question still answers it.
  - A mark on a thing that belongs to neither the owner nor the occupier is outside this question, which asks about "my property".
- **D8.3. Forfeiture (s 13) takes no accusation input.** D8 says both that every accused question takes `what I am accused of`, and that a question arising in every situation of its role takes no situation input. s 13 follows a conviction for any offence under the Act, so it arises for every value, and the second rule was followed.
  - The value `a thing the offender used to record, store or send images of the graffiti they caused` rests on s 13(2)(b), and "offender" there is a person who has committed an offence under s 5 (s 4). That turns on what the person did, not on what they are accused of: someone convicted only under s 6 who put the graffiti up without consent has still committed the s 5 offence. So the accusation could not settle it, and the value's text already asks for graffiti the person caused (gva-sit-ver; not changed).
  - One narrow edge is left: graffiti the person put up with the owner's consent is not a s 5 offence, so a phone that recorded only that graffiti is outside s 13(2)(b), and the value does not exclude it.
- **D8.4. The s 19 answer `nothing under s 19: no notice under s 18 has been given` was removed** from `What the local government may do`. With no notice the question now does not arise, so that answer could no longer be given.
- **D8.5. Answers for the other notice values are kept, as D8 says; settled for one value by the correction (D8.10 (4)).** One value needs a look: `it was given to the owner, and I occupy the property but do not own it`.
  - That occupier is not an affected person (s 20), so they get no reasons and cannot object or seek review. "Must I be given written reasons for the notice and told of my rights", "May I object to the notice" and "May I apply to the State Administrative Tribunal for a review now" answer no.
  - Six questions still answer as if they could. Checked by `#EVAL` on a scratch copy (gva-sit-fix), with a notice given on 1 March 2027:
    - "By what date must I lodge my objection" gives `by` 30 March 2027;
    - "Did I lodge my objection in time" gives `done in time`, or `still open until` 30 March 2027;
    - "Can the local government still allow me further time to object" answers yes;
    - "By what date must I apply to the State Administrative Tribunal" gives `by` 12 April 2027;
    - "Did I apply to the State Administrative Tribunal in time" gives `done in time`;
    - "Can I ask the Tribunal to extend my time to apply" answers yes.
  - The two yes questions say "My time ... has run out", which such an occupier never had. The gva-sit pass named those two; the verification (gva-sit-ver) found the four date questions.
  - D8 said to keep these answers, and the notice situation holds for that value, so gva-sit left them unchanged and left narrowing the six to Michael. The correction narrowed them: for that value the six now answer `does not arise for you` and read nothing after the notice (D8.10 (4)). The three no answers above are kept.
- **D8.6. The situation cases give the earlier situations values under which they hold.** The objection is read only after the notice, so the no-objection case gives a notice given to me. Every input after the situation tested is ASSUMEd. (Before the correction the notice was read only after consent, and the no-notice cases gave consent TRUE; they now give nothing after the notice.)
- **D8.7. The seat's helpers over the notice and the accusation list every value, with no OTHERWISE.** This covers `the notice was given to me`, `the s 20 position of`, `the person given the notice is`, `the notice situation does not hold`, `no notice, or I am not an affected person` (added by the correction), and the two accusation helpers. A CONSIDER with OTHERWISE does not fail on an ASSUMEd value (finding 31), so a read of an ASSUMEd notice or accusation would otherwise go unnoticed in the cases. Their answers are unchanged.
  - After the correction no "not read" check of a notice question rests on reading the code alone. Every input after the notice in the 18 notice questions is a BOOLEAN, NUMBER or DATE, which fails if an ASSUMEd value is read, and the notice itself is read only through the five helpers above. The order checks that do rest on reading the code are the script's (D8.8): that each question starts with the role, and each role branch with its situation check.
- **D8.8. The order of the role and situation checks is also checked by script.** Three core functions read an enumeration through OTHERWISE: `s 3 -- the mark is graffiti` (`How the mark was applied`), `s 4 -- the item is a graffiti implement` (`Kind of item`) and the s 13 forfeiture function (`Thing that may be forfeited`). The core is unchanged, so for those inputs the cases cannot show "not read". The parameter script shows instead that each question starts with the role, and that each role branch reads its situation input first.
- **D8.9. Not changed: two shared non-situation inputs have different `@desc` texts.** `today's date` in the s 18(5) fine question adds "the further fine is counted to this day while the graffiti remains". `how the mark was applied` is worded from each seat ("was, or would be, put" for the accused; "was put" for the owner). Neither is a situation input. If the form merges inputs by name, it will show one of the two texts.

### Points from the verification of D8 (gva-sit-ver, 25 October 2026)

The verification found no error in the code. Every answer where the situation holds is unchanged, and no question reads another input where its situation does not hold. Each point below was checked against the code and the deposit. Each follows from D8's own rule or wording, so none changes the code; they are for Michael.

- **D8.10. Corrected: the notice, not consent, opens ss 18(2)-24.** The verification (gva-sit-ver) found this against d96d7a56b, and it was recorded here as open for Michael. The main session decided it for Michael, the owner, on 26 October 2026, as a correction to D8, and gva-d8c applied it. This replaces the open point.
  - **The finding.** D8(a) made consent the first situation of every question of ss 18-24. An owner or occupier given a notice who said the graffiti was put up without consent answered consent FALSE, and was told that none of the notice questions arose: the 28-day objection deadline (s 22(2)), the 42-day review deadline (s 23(3)), the s 24 suspension and the s 18(5) fine ($5 000 and $500 a day) among them. Those are exactly what that person needs to dispute the notice. ss 18(2)-(5), 19, 20, 21, 22 and 23 tie these to a notice having been given under s 18, not to consent; whether there was consent is a ground of objection or review, not a gate on it. An example is a new owner whose predecessor commissioned a mural.
  - **(1) The notice is the situation** of every question that needs a notice: every s 18 question but "Can the local government require me to have the graffiti obliterated", both s 19 questions, the five of ss 20-22, the four of s 23 and s 24. Each takes `the notice and me` (name, type and `@desc` unchanged) second, straight after `my role`. For `no notice has been given to me, or to the owner or occupier of my property` each answers `does not arise for you` without reading anything else.
  - **(2) Consent is no longer a situation of those questions.** Of them, only "Must I have the graffiti obliterated" took consent at 42f6e7a9a, before D8: it reads consent, visibility and the local government's view in s 18(1). It keeps consent as an ordinary input after the notice (3rd), with the answer it gave at 42f6e7a9a: with a notice given and consent FALSE it answers no (s 18(1)(a)), and visibility and the local government's view are not asked. The other 17 took no consent at 42f6e7a9a, and drop it again.
  - **(3) Consent stays a situation only where it is one:** "Can the local government require me to have the graffiti obliterated" (FALSE answers no, D8.1), and the two s 25 and s 5 owner questions, "May the local government remove graffiti put on my property without consent" and "Was it an offence to put this mark on my property" (TRUE gives `does not arise for you`, D8.2, D8.11).
  - **(4) An occupier whose landlord was given the notice** (`it was given to the owner, and I occupy the property but do not own it`) is not an affected person. s 20, read in the deposit, says that if the person given the notice "is not the owner of the property to which the notice relates, the owner is also an affected person": the affected person is the person given the notice, and the owner where that is someone else. Such an occupier is neither, so has no right to object (s 22(1)) or to seek review (s 23(1)), and the deposit agrees with the correction.
    - For that value the six questions of an affected person's own times answer `does not arise for you` and read nothing after the notice. They are "By what date must I lodge my objection", "Did I lodge my objection in time", "Can the local government still allow me further time to object", "By what date must I apply to the State Administrative Tribunal", "Did I apply to the State Administrative Tribunal in time" and "Can I ask the Tribunal to extend my time to apply". They check `no notice, or I am not an affected person`, which lists every value.
    - "May I object to the notice" and "May I apply to the State Administrative Tribunal for a review now" keep their answer no for that value, the answer that tells the occupier where they stand. Their texts already ask "am I an affected person" and "do I have the right".
  - Everything else in D8 stands: the entry, s 12 and accusation situations, `my role` first, shared situation inputs identical in name, type and `@desc` wherever taken, no DEONTIC or EVENT input, the 38 question names and texts, and every answer where the situation holds, apart from the 42f6e7a9a answers (2) restores. `encoding.json` is at 0.3.0, since the inputs changed.
  - **Checked** as set out under "Checks": the parameter script, the five files with no error or warning, 306 seat cases (319 after gva-d8c-fix, D8.13), the old-against-new comparisons against 7fe8ca81f and 42f6e7a9a, and five negative controls.
  - **What the correction left open, and what was decided (gva-d8c):**
    - The six question texts gain no clause for (4). The form drops those six for that occupier once the notice is answered, so a clause would be read only by people it does not concern. This NOTES point and the comments say why they do not arise.
    - "Must I be given written reasons for the notice and told of my rights" keeps its answer no for that occupier, like the two questions (4) names. The reason is the same: no is the useful answer, and the question needs no time or later input.
    - The s 19 questions and s 24 keep their answers for that occupier. s 24(1) turns on an objection or application having been made, by whoever made it (the input's `@desc` says "you (or another affected person)"). s 19(3)-(4) turns on the failure of the person given the notice, and the cost-recovery question already answers "the notice was not given to you".
    - The owner whose occupier was given the notice (`it was given to the occupier, and I own the property`) is an affected person (s 20), so the six keep their answers for that value. Cases assert three of them.
    - The s 18 date, compliance and fine questions, and s 19, now answer a person who says there was no consent as the notice stands. "Must I have the graffiti obliterated" answers no on the same facts. Both follow the text. s 18(1)(a) limits the graffiti a notice may be given for, and that no is the ground for objecting. ss 18(5), 19, 22 and 23 act on the notice as given, until an objection, a review or a court decides otherwise. The fine question still asks for a reasonable excuse, and whether a dispute about consent could be one is for a court.
- **D8.11. The s 25 question for graffiti put up with consent.** Before D8 it answered `no` when consent was TRUE, since s 25 gives the council no power over consented graffiti. It now answers `does not arise for you`, as D8(a) says. The question's own text ("Someone put graffiti on my property without consent") assumes there was none, and the s 18 questions answer for consented graffiti, so little is lost. Not changed.
- **D8.12. An entry already made.** The entry situation's `@desc` says the local government "wants to enter". Someone asking after an entry whether it was lawful may answer no, and then all three questions of ss 27-30 do not arise. Yet the entry question's own inputs allow for an entry made ("the entry (or the intended entry)"). The name and `@desc` are D8's own, character for character, so they are kept. A wording such as "wants to enter, or has entered" is for Michael.

### Points from the verification of the D8 correction (gva-d8c-ver, 26 October 2026)

The verification re-ran the five files, compared 34 128 `#EVAL` rows against 7fe8ca81f and 42f6e7a9a, ran its own 97 assertions and 12 read-order mutants, and read s 20 in the deposit. It found no error in the code, no wrong answer, no situation value that reads another input, and no shared situation input that differs. Each point below was checked against the code and the deposit in the fix pass (gva-d8c-fix). The fix added cases only. `gva-seat.l4` is unchanged, so no exported question's name, text, inputs or answers changed, and the deployment needs no update for this pass.

- **D8.13. Fixed: the cases now guard the six for an occupier who was given the notice.** That occupier is an affected person as the person given the notice: s 20 adds the owner to "the person to whom the notice was given", it does not take that person out. The code was right, but none of the 306 cases asked the six for `it was given to me, and I occupy the property but do not own it`. A helper that wrongly hid the six from that tenant passed every case.
  - Added 13 cases, so that each of the nine questions of an affected person's rights (ss 20-23) is asked for each of the four values under which the person is an affected person: the notice given to me as owner, as occupier, or as both, and to my occupier while I own. The value of an occupier whose landlord was given the notice, and no notice, were already asked for all nine. The 13 are:
    - the six, "May I object" and "May I apply … now" for the occupier given the notice (8; the written reasons were already asked for that value);
    - "May I object", "Did I lodge my objection in time", "By what date must I apply" and "Did I apply … in time" for the owner whose occupier was given the notice (4);
    - the written reasons for the owner given the notice (1).
  - Each expected value was worked by hand on the notice of 1 March 2027, the same as the owner's cases (object by 30 March, since the 28th day is Easter Monday; apply by 12 April; with an objection of 20 March undecided, between 25 April and 8 June). The negative controls are under "Checks".
- **D8.14. For Michael: a notice for graffiti said to be put up without consent.** With a notice given and consent FALSE, "Must I have the graffiti obliterated" answers no (D8.10 (2)). On the same facts the compliance question answers `not done in time`, the fine question gives the s 18(5) fine (for example $7 500 on 20 March 2027 for the notice of 1 March allowing 14 days), and the s 19 question says the local government may obliterate the graffiti and recover its cost from the person.
  - On the person's own account the fine may overstate. s 18(5) makes it an offence to fail to comply with "a notice under subsection (2)". s 18(2) lets a notice be given only for graffiti "described in subsection (1)", and s 18(1)(a) describes graffiti applied with consent. s 19(1) likewise applies "when a notice is given under section 18".
  - The other way round, a bare no may lead someone to ignore a notice that stands until an objection, a review or a court decides otherwise. They then risk the fine if their account of consent is not accepted.
  - Neither question text says so. The correction fixes these answers (every answer where the situation holds, apart from (2)) and these texts (a clause only where (4) needs one). It also bars consent as an input of the other notice questions (D8.10 (2)). So no fix stays within D1-D8 as corrected, and none was made. A clause in the texts of "Must I have the graffiti obliterated" and the fine question, or consent as an input of the fine, compliance and s 19 questions, is for Michael. The reasonable-excuse `@desc` was not used for it either: whether a notice outside s 18(1) is "a notice under subsection (2)" is a question of the notice's validity, not of an excuse.
- **D8.15. For Michael: the s 24 question's wording for an occupier who cannot object.** The question text says the notice is suspended "while my objection or application for review is being decided". It keeps answering yes for an occupier whose landlord was given the notice and objected, as D8.10 decided, since s 24(1) turns on "an objection" or "an application", whoever made it. That occupier cannot object (s 20, s 22(1)), so "my objection" is the owner's. The input's `@desc` covers this ("you (or another affected person)"), but the text does not. The text is D8's own, and the correction's (4) does not name s 24, so it is kept. A wording such as "while an objection or application for review is being decided" is for Michael.
- **D8.9 again (not changed).** The verification noted again that `today's date` and `how the mark was applied` carry different `@desc` texts in different questions. Neither is a situation input, and the point is already Michael's under D8.9.

## Defaults (ruled 2026-10-18)

Followed:

- **The Act alone,** with the departures below. The instruments that bear on its numbers and dates are deposited and cited, but not encoded. These are Sentencing Act s 9(2), (3), (6) and (7), Interpretation Act ss 64(1) and 71, SAT Act s 92, Criminal Code s 731 and LG Act s 1.4.
- **The actors the text names.**
- **Judgments answered conditionally** (D7).
- **The Act's own definitions worked out from facts:** graffiti (s 3), adult and child, graffiti implement and offender (s 4), and affected person (s 20). The borrowed terms "owner" (LG Act s 1.4, through s 3) and "occupier" (s 14) are asked as facts.
- **One case is the text's natural unit:** one mark, one thing possessed, one sale, one notice, one entry.
- **The Act's own terms**, glossed in comments and `@desc`.
- **Machinery out.**

Departed from:

- **Three seats in one layer, not one module per seat** (D3, Michael's decision).
- **Days are counted under the Interpretation Act s 61(1)(b)**, the first day left out. This is a general instrument, not one that sets the Act's numbers; it is used because the Act's periods ("within 28 days after") need a counting rule.
- **A last day to object or apply for review moves off an excluded day under s 61(1)(e)**, with the excluded days taken from s 61(2) and the Public and Bank Holidays Act 1972 Second Schedule (fix 15). The reason is the same.

## Scope

**In:**

- s 3 (graffiti);
- s 4 (adult, child, graffiti implement, offender, possession);
- ss 5 and 6, and s 7 with the s 7(2) defence;
- ss 8, 10 and 13 (the court's orders);
- s 12 (the owner's immunity, with "owner" asked as a fact);
- s 14 (public place, as a gloss);
- s 18(1)-(5) and s 19(3)-(7);
- ss 20, 21, 22, 23 and 24(1), (3);
- s 25;
- ss 27, 28 and 29 (the warrant as an input) and s 30.

**Out:**

- s 1;
- s 2, commencement;
- s 9, which applies the Sentencing Act to s 8 orders: not encoded;
- s 11, the immunity of the person removing graffiti, who is not a seat;
- ss 15-17, delegations;
- s 22(3), the procedure under LG Act Part 9 and s 9.6;
- s 26, the application of Division 4 (noted in comments);
- s 31, protection from liability;
- s 32, review of the Act;
- ss 33-44, amendments to other Acts.

## What the Act turns out to say

1. **s 23(3) sets a 42-day period in its chapeau, and its paragraph (c) can differ from it.** The chapeau gives 42 days "after the right to make it arose". Under s 23(2) that right arises once written notice of the decision has been given. Paragraph (c) says "within 42 days after the objection was decided". Where the written notice comes later than the decision, the chapeau gives a later last day. The encoding takes (c), the earlier and safer date. Asserted: decided 10 April 2027, the 42nd day is Saturday 22 May, so apply by Monday 24 May 2027.
2. **s 23(3)(b), "more than 35 days, but within 77 days" after lodging, agrees with the chapeau** (35 + 42 = 77). An application on or before day 35 comes before the right exists. The first day is the 36th. Asserted: lodged 20 March 2027; 20 April is too early; 25 April, 5 June, 6 June and 8 June are in time (the 77th day, Saturday 5 June, moves past Sunday and Western Australia Day); 9 June is late.
3. **s 23(1)(b) and (2) overlap when the written decision arrives after day 35.** The person had the (1)(b) right and then gains the (2) right. The Act does not say whether (1)(b) survives. The encoding takes (2) once written notice has been given, and (1)(b) for an application made before then (fix 17).
4. **s 24 suspends "the effect of the notice", but does not say how the notice's time runs afterwards.** It may restart, or the days of suspension may be added. The deadline questions give the notice's own date and say it may be suspended. The s 19 question applies the suspension while it lasts (fix 22).
5. **s 18(5)(b) imposes "a further fine of $500 in respect of each day or part of a day during which the offence continues".**
   - It is read as counting from the day after the last day to comply up to the day the graffiti is obliterated (or the day asked about), with that day a part day.
   - Sentencing Act s 9(7) supports a daily penalty "for each day or part of a day during which the offence continues, in addition to any other penalty".
   - Interpretation Act s 71(1)(e)-(f) makes a failure that continues after conviction a further offence for each day after conviction, at $50 "unless otherwise provided". s 18(5)(b) provides otherwise as to the amount.
   - Whether the $500 runs from the failure or only after conviction is not settled by the text. The encoding counts from the failure, the larger maximum. Asserted: 5 days late, $7 500.
6. **s 7(1)(b) gives "a subsequent offence" a higher fine but does not define it.** It is read as an offence after an earlier conviction under s 7(1).
7. **The minimum penalty in s 5(1)(a), (b) depends on whether the offender is an adult or a child, but not as at when.** It is read as at the time of the offence, and asked as "your age when it happened".
8. **s 5(1)'s fine and imprisonment are maximums, and the minimum penalty binds the court.** The Sentencing Act makes the figures maximums (s 9(2)), lets them be imposed together or alone (s 9(6)), and makes the court impose at least the minimum (s 9(3)). s 5(3) and s 44 put the minimum beyond Young Offenders Act s 46(5a).
9. **s 8 (cleaning orders) and s 10 (at least 10 hours of community work) apply only to a s 5 offender** ("offender", s 4), not to s 6 or s 7. s 13 forfeiture follows any offence under the Act, but only on the prosecutor's application (s 13(4)). Criminal Code s 731(1) then says the court "may" order it, after the owner has had the chance to show cause (s 731(2)).
10. **s 20 adds only the owner as an affected person.** An occupier whose landlord was given the notice is not an affected person: they get no reasons and cannot object or seek review. Only the notice recipient can seek costs under s 19(5). Asserted.
11. **Interpretation Act s 61(1)(e) moves the last day of the Act's own periods off an excluded day** (fix 15).
    - Applied to s 22(2) and s 23(3). Asserted: notice 1 March 2027, object by Tuesday 30 March (29 March is Easter Monday).
    - The excluded days counted are Saturdays, Sundays and the Second Schedule days that the calendar fixes: New Year's Day, Australia Day, Labour Day, Good Friday, Easter Sunday, Easter Monday, Anzac Day, Western Australia Day, Christmas Day and Boxing Day, with the Schedule's weekend extra days.
    - Not counted: the King's Birthday (by proclamation each year), proclaimed special or substituted days, public service holidays, and local holidays. A last day that lands on one of those is a day early in the answer.
    - Not applied to the time a s 18 notice sets (fix 16).
12. **s 18(1) and s 25 divide graffiti by consent.** Graffiti applied with the consent of the owner or occupier is a notice case (s 18). Graffiti applied "without the consent of the owner or occupier" may be removed by the council (s 25), read as neither having consented. Graffiti not visible from a public place falls under neither section. Asserted.
13. **s 22(2)'s "such further time as the local government may allow" can be allowed after the 28 days have passed.** Interpretation Act s 64(1) says a power to extend time may be used though the application comes after the time expired. Asserted as the s 22 rule's LEST: further time allowed on day 31, FULFILLED.
14. **s 28(3)'s "not less than 24 hours" counts hours, not days,** so s 61(1)(f) (clear days) does not apply. Entry exactly 24 hours after the notice is lawful; 23 hours 59 minutes is not. Asserted.
15. **s 27(2) lets the owner, occupier or a person they authorise stop a notified entry by objecting.** The council then needs a warrant (s 29(2)(a)). Asserted.
16. **s 18(2) requires obliteration "in a manner acceptable to the local government".** A cover-up the council does not accept does not discharge the notice. Asserted.
17. **s 18(4): the terms on which land is occupied do not prevent compliance,** so a tenant cannot rely on the lease. Noted in comments.
18. **The s 7(2) defence covers "a person acting on behalf of the accused",** such as a shop assistant. The accused must prove it.
19. **s 12 protects only "the owner of a place"** (s 12(1)-(2)), and only against death or injury suffered in graffiti removal under the Act or a community order, short of gross negligence.
    - The action lies against the State instead (s 12(3)), and the State may recover from a grossly negligent owner (s 12(4)).
    - "owner" is the LG Act s 1.4 owner (s 3). In the main that is the freeholder in possession, a purchaser with a right to the fee simple, a strata leasehold lot owner, a Crown lessee or a lessee of land rateable only in their hands, a mortgagee, or a trustee or agent of one of them. An ordinary tenant of private land is an occupier but not an owner, so s 12 does not protect them. Asserted (fix 18).

## What the stable l4 (1.6.98) turned out to do

20. **CONSIDER EVALTRACE can match FULFILLED, but not BREACH.**
    - `WHEN BREACH` is a parse error, bare or as `WHEN BREACH BY p BECAUSE r`.
    - OTHERWISE takes a breached trace without error, but cannot tell a breach from a rule still waiting.
    - `EVALTRACE ... EQUALS` on a breached trace errors both ways ("Trying to check equality on types that do not support it").

    So `the outcome of` runs the rule once. Where the act was done, a FULFILLED trace means in time. Where it was not, the helper asks whether doing it now would keep the rule: if so the rule is still open, and if not the time has run out. It gives `done in time`, `not done in time` and `still open until` correctly, including at the edges (the last day, the day after, a lapse with a reasonable excuse that leads to s 19 rather than a breach). How this meets D5 is under D5 above. Asserted in the helper cases.
21. **A MAY with a WITHIN took its HENCE whether it was used in time or let the time run out,** so its trace could not tell lodging in time from lodging late. The s 22 and s 23 permissions were therefore written with DO, whose LEST is not a breach. From l4-ide-build-121 a MAY goes to its LEST when the time runs out, so either word works here.
22. **BREACH ends a trace.** The s 19 power, which arises "for any reason" the notice is not complied with, cannot follow the s 18 breach in the same trace. It follows only the reasonable-excuse branch. The breach's BECAUSE names s 19, and the seat's s 19 question uses the compliance outcome.
23. **An event before a rule's start counts as in time.** The questions check that case from the dates before running the rule: the s 23(1)(b) "too early" check from the first day, the s 22 objection before the notice, and the s 18 obliteration before the notice (fix 24).
24. **The event that passes a deadline is matched against the rule that follows** (from l4-ide-build-121). The helper still puts a WAITUNTIL before each event, which gives the same answers. A #TRACE shows the entry permission used without it.
25. **`LIST OF EVENT ...` is not accepted as a GIVEN type** ("could not find a definition for the identifier EVENT"). The helper therefore takes the rule, party, act and times, and builds the event list itself. This also keeps EVENT values out of every signature.
26. **`IF NOT a AND (b)` on one line parses as `NOT (a AND b)`.** A case caught it in the s 23 in-time question, and it is now bracketed. Every NOT in the modules is bracketed.
27. **A WHERE-local name spelled like a field of a declared type** (`the first day`, `the last day`) gives "multiple definitions". The locals were renamed.
28. **`l4 batch` requires every input in each row,** even inputs the function never reads for that role.
29. **A constructor in a rule's action pattern matches only that constructor.** This is the s 18(2) manner. PROVIDED works too.
30. **An expression after WITHIN cannot run on to the next line.** Splitting `the days from` *a* `to` *b* across two lines left the function with one argument and `to` undefined. The s 23 WITHIN is therefore a named function, `s 23(3) -- the days from the day the right arose to the last day to apply`. A function may call itself: the s 61(1)(e) move does, one day at a time.
31. **A CONSIDER with OTHERWISE takes the OTHERWISE branch for an ASSUMEd value; it does not fail** (gva-sit). Probed on 1.6.98:
    - Reading an ASSUMEd BOOLEAN (in IF, AND or NOT), NUMBER or DATE is an error, so the assertion fails.
    - A CONSIDER that lists every value and has no OTHERWISE also fails on an ASSUMEd value.
    - A CONSIDER with OTHERWISE quietly returns its OTHERWISE value: an ASSUMEd `The notice and me` read "not given to me".

    So an ASSUMEd input shows "never read" for BOOLEAN, NUMBER and DATE inputs, and for enumerations read only through exhaustive CONSIDERs, but not for an enumeration read through OTHERWISE. The earlier claim that reading an ASSUMEd term always fails the assertion is narrowed to that. D8.7 and D8.8 above say what was done. Negative control: with the accusation helper written with OTHERWISE, an accusation read before the role is not caught; written without it, it is.

## Before relying on it

- An independent test pass of fixes 15-24, and the human gates (HG1, HG2). D8 has had one (gva-sit-ver), and so has its correction (D8.10, gva-d8c-ver); neither found an error in the code.
- **A run of the site's question form on a deployment of the D8 layer,** to confirm that one answer to each situation input drops its questions. Changing the inputs is a breaking change, so the deployment must be updated under the same name.
- **The s 5 edge in D8.2**, **the entry wording in D8.12**, **the no-consent notice answers in D8.14** and **the s 24 wording in D8.15**, for Michael.
- **Proclaimed and local holidays** (finding 11): the King's Birthday and other proclaimed days, public service holidays and local holidays are not counted as excluded days. They would need deposited proclamations, or an input.
- **How the notice's time runs after a s 24 suspension** (finding 4), and how the s 18(5)(b) days are counted (finding 5). Both need case law or departmental guidance.
- **Whether s 61(1)(e) reaches the time a s 18 notice sets** (fix 16).
- **The State Administrative Tribunal Rules 2004,** which carry the s 92 extension power, are not deposited. The SAT extension answer is "you may ask", not "it will be granted".
- **The procedure for an objection** under LG Act Part 9 and s 9.6 (s 22(3)), the Sentencing Act orders behind ss 8-10, and Criminal Code s 731 are cited, not encoded.
- **Deployment** as one deployment for the three seats (D3) is done by a person with Legalese Cloud access.

