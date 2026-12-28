# NOTES: Rules of Court 2021 (Singapore, G.N. No. S 914/2021), whole text with an individual's seat

Status: draft. No lawyer or other domain expert has read this encoding against the text, and it has not been checked against the official text.
Written on 2026-11-05 by Sonnet 5.5 agents (`claude-sonnet-5-5`) working in parallel, and merged by the lead agent of the session that ran them.
Target dialect: `main`; every module runs on the main builds 1.6.109 and 1.6.108 with the same four counts.
The source is a plain-text rendering made by a converter script (`SCJA1969-S914-2021.txt`, 12,250 lines), not the official text.

## How this folder was made

One **keel** agent first wrote the shared vocabulary (`roc-core.l4`, `roc-definitions.l4`, the tests of the keel's definitions) and a plan (`notes/keel-PLAN.md`) that gives each part a range of the text and lists the seams between the parts.
12 **part** agents then encoded their ranges in parallel against the same keel, none reading another's work: `roc1` (lines 137 to 727: Orders 2 to 8), `roc2` (lines 728 to 1404: Orders 9 to 14), `roc3` (lines 1405 to 2230: Orders 15 to 18), `roc4` (lines 2231 to 2875: Order 19), `roc5` (lines 2876 to 3555: Orders 20 to 22), `roc6` (lines 3556 to 4193: Orders 23 to 27), `roc7` (lines 4194 to 5050: Orders 28 to 33), `roc8` (lines 5051 to 5510: Orders 34 to 38), `roc9` (lines 5511 to 6101: Orders 39 to 45), `roc10` (lines 6102 to 6795: Orders 46 to 56 (including Order 46A)), `roc11` (lines 6796 to 7399: Orders 57 to 63), `roc12` (lines 7400 to 8829: Orders 64 to 70 and the First to Fourth Schedules).
The keel's range is lines 1 to 136 and 8830 to 12250 (the title block, the enacting words and Order 1 (lines 1 to 136), and the Table of Derivations that closes the text (it begins at line 8830): the shared vocabulary and the Order 1 definitions).
Each part was then read by an independent **Opus** test author (a different agent from the encoder) who decided the answers from the text alone, before opening the encoding or its notes, and wrote tests of its own (`notes/` does not hold them: they were run, not shipped).
The part's encoder then repaired the findings it judged to be the encoding's fault, under Meng's rulings of 2026-11-05 (the two bullets under "The conventions" below), and the lead ran the reviewer's tests again on the repaired part.
The lead merged the parts with a script; nothing in a part's modules was edited at the merge.
Every note a part wrote is kept, unchanged except that the lead's scratchpad path is replaced by a placeholder and the two 2026-11-05 ruling bullets are replaced by the guide's text, as `notes/<agent>-NOTES.md`, with its `PROGRESS.md`, its brief as `notes/<agent>-BRIEF.md` and its `NEEDS-CORE.md` where it wrote one.
**A part's NOTES.md is where its coverage table, fork register, marginal readings, jural relations and findings are.** They are not repeated or summed here.

## The conventions this row follows

The family's rule of 2026-10-29 for `JUST FALSE` and `NOTHING` (the guide, section 5): a function answers `JUST FALSE` only where the text itself says no to the case in its own words, and `NOTHING` where the text is silent, open, undefined or points outside it.
Four rulings of Meng's, recorded in the Commons guide and repeated here word for word:

- **E1** (bench `commons-negation-1030`; should a legal effect be one definition gathered from every section that gives it?): option B, as guidance for gathering a legal effect's routes by hand only, with no pilot run; option A (gathering by bare name) is withdrawn as a direction for the language, not deferred; option C (per-section answers) applies everywhere else; the Magna Carta pilot in the printed recommendation (chapters 2, 3, 4, 5, 37, 43, 46 and 53, with a blind second reader) is not to be run. Meng's lean, verbatim: "B but generally uncomfortable with this much magic because it takes the language from unopinionated to opinionated in ways that are hard to teach an l4 novice." Meng's note, verbatim: "Fundamentally I feel like we are trying to make the language do work that the human l4 drafter should do. Too much magic. Can’t we just decline to be this opinionated and say the programmer needs to do this thinking?" Marked 2026-11-03T23:19:02.812Z, ruled 2026-11-04. Bench: https://claude.ai/artifact/49q6k2H5xtuJqy5ttkwZ23
- **N2** (bench `commons-negation-1030`; does a flat negative count as the text's no?): option A as printed: flat negatives count as a no, and where the text names the bearer the prohibition (`SHANT`) is derived from that answer; the Hohfeld kinds stay in each row's "Jural relations" table; option C's wording (the kind typed in the person-facing answer) comes only after a lawyer confirms the typing, decided together with the S/E choice for how "not covered" is said. Meng's lean, verbatim: "Why are we even trying to do this work? Some of these rules are metatextual and require more homoiconicity than we currently have in L4." Meng's note: none written. Marked 2026-11-03T23:22:49.971Z, ruled 2026-11-04. Bench: https://claude.ai/artifact/49q6k2H5xtuJqy5ttkwZ23
- **Periods, "where" and scope limits** (a question raised on 2026-11-05 while checking an encoding of the Retirement and Re-employment Act 1993, not a bench): (a) a period the text fixes in its own words ("within one month", "begins from ... until the employee attains the age", "on the last day of employment"): outside the period the answer is `JUST FALSE`; (b) a "where ..." condition: when it fails the answer is `JUST FALSE`; (c) a scope limit with no "only" (for example "below" the minimum age): outside the scope the answer is `NOTHING`. Meng's words, verbatim apart from the trigger word that ended the message: "i agree with your lean: no for a and b; nothing for c." Typed 2026-11-05T04:30:00.322Z, ruled 2026-11-05.
- **Delegated definitions, defences and "until" bars** (questions raised on 2026-11-05 while checking encodings of the Proceeds of Crime Act 2002, the Terrorism Act 2000 and the Singapore Sale of Goods Act 1979, not a bench): (a) a definition the text itself hands to a list ("Schedule 9 has effect for determining what is a business in the regulated sector"): when no head in the list holds, the answer is `JUST FALSE`; a bare list with no such hand-off still answers `NOTHING`; (b) "it is a defence ... to prove that X": when X is not proved, the answer is `JUST FALSE` for that provision's defence, worded "this section gives no defence on these facts" and never "no defence at all"; (c) "when", "upon" and "whenever" count as "where" under rule (b) of the periods ruling above; (d) "the property does not pass until X": encode the bar ("the property cannot yet pass": `JUST TRUE` before X, `JUST FALSE` after X) and never claim that the property has passed. Meng approved these four readings as put to him by the general-manager session, in the word NOTHINGBURGER; his note on (d), verbatim apart from the bracket and the trigger word that ended the message: "in the case of Q5 [the "until" bar] i hope we are using the deontic mechanisms to examine a trace." The note is a request about how (d) is modelled, not part of the ruling. Typed 2026-11-05T06:04:54.553Z, ruled 2026-11-05.

**Reading a result** is explained in each part's notes (section "Reading the answers" or "Reading a result") and the keel's (`notes/keel-NOTES.md`).

## Merge decisions (assumed, not ruled)

- **One seat module for the Rules.** Each part wrote its own seat questions and cases. The lead concatenated them, in part order, into `roc-seat.l4` and `roc-cases-seat.l4`, with one banner comment per part and the IMPORT lines merged; the text under each banner is the part's, unchanged. Each part's questions are still those of its own range, so a question about a regulation is found under the banner of the part that owns that regulation.
- **Seams stay inputs.** Where a part needs an answer that belongs to another part or to the keel's definitions, it takes it as an input named for the answering provision (the seams are listed in `notes/keel-PLAN.md`; each part's "Seams" section says what it asks and answers). The merge does not wire one part's output into another's input, so the seat asks the person for the fact.
- **NEEDS-CORE requests are not hoisted.** Three parts asked for a `Years` constructor in the core's `Time unit` (`notes/roc3-NEEDS-CORE.md`, `notes/roc6-NEEDS-CORE.md`, `notes/roc7-NEEDS-CORE.md`): `roc3` (Order 15 rule 11(11), five years) and `roc7` (Order 28 rule 15(2)(c), seven years) wrote the period in months (60 and 84), and `roc6` (Order 27 rules 13 and 14(1), ages of an account in years, not periods that run from an event) uses plain NUMBER constants and says a `Years` unit is needed only if some part states a period that runs in years from an event. None is hoisted.
- **The keel's final `roc-definitions.l4` replaces the parts' copy.** All twelve parts were written and gated with the copy of `roc-definitions.l4` that the keel distributed first. The keel then changed three time-bar functions of Order 1 rule 2(4) (paragraphs (a), (b) and (c): notice of appeal within one month, after permission, and the application for permission within 7 working days) from `NOTHING` to `JUST FALSE` outside the period (ruling (a)); the keel's version is the one in this folder, and the check below was run against it.
- **The merge lost nothing:** the merged folder was gated as it stands and its total is 22238 = 289 (the keel's tests) + 1523 + 1646 + 1522 + 2016 + 1752 + 1274 + 3495 + 1203 + 2049 + 1963 + 1801 + 1705 (each part's test and seat-case assertions, in part order), which are the parts' own totals as the lead measured them after the repairs.

## Where things are

| agent | text (lines) | layer-1 modules | assertions in its test modules | seat questions | seat cases |
| --- | --- | --- | --- | --- | --- |
| keel | 1 to 136 and 8830 to 12250 | 2 (`roc-core`, `roc-definitions`) | 289 | 0 | 0 |
| roc1 | 137 to 727 | 9 | 1305 | 83 | 218 |
| roc2 | 728 to 1404 | 8 | 1357 | 133 | 289 |
| roc3 | 1405 to 2230 | 9 | 1373 | 58 | 149 |
| roc4 | 2231 to 2875 | 5 | 1102 | 293 | 914 |
| roc5 | 2876 to 3555 | 7 | 1090 | 273 | 662 |
| roc6 | 3556 to 4193 | 6 | 1171 | 39 | 103 |
| roc7 | 4194 to 5050 | 8 | 2195 | 397 | 1300 |
| roc8 | 5051 to 5510 | 6 | 1068 | 70 | 135 |
| roc9 | 5511 to 6101 | 7 | 1389 | 350 | 660 |
| roc10 | 6102 to 6795 | 13 | 1433 | 362 | 530 |
| roc11 | 6796 to 7399 | 7 | 1138 | 242 | 663 |
| roc12 | 7400 to 8829 | 15 | 1468 | 68 | 237 |
| seat, all parts | | `roc-seat.l4` (2368 `@export` questions), `roc-cases-seat.l4` (5860 assertions) | | | |

The folder holds 196 `.l4` modules in all: 102 layer-1 modules, 93 test modules (one per layer-1 module of a part, the keel's tests, and the seat cases), and the seat.

## The seat

The seat is the one the keel's brief gave the parts: a party to a civil action in the Singapore courts (a claimant, a defendant, a third party or an appellant), asking on facts they can state what they must file or serve, by when, how, at what cost, what the court may order, and what follows if they do not.
Each part's questions are phrased as that person asks them ("Under Order 9, rule 1(1), on what date is the case conference to be held?") and each has at least one case; the lead's gate found every one of each part's questions called by a case, 2368 questions in all.
The notes of `roc1`, `roc4`, `roc6`, `roc11` and `roc12` (`notes/<agent>-NOTES.md`) have no "Seat" heading; this section is their seat section.

## Dependencies

- **No other Commons module is imported.** The Rules are encoded on the keel's `roc-core.l4` and `roc-definitions.l4` alone; there is no Interpretation Act module in this row.
- **Time is computed by the caller.** Where a rule counts days, weeks or months from an event, the parts take the last day (Order 3 rule 3, the keel's seam S-T1 and S-T1b in `notes/keel-PLAN.md`) as an input rather than computing it; the lists of such inputs are in the parts' notes (section "Seams").
- **The Supreme Court of Judicature Act 1969, other Acts, practice directions and fees orders are not among the sources.** What a rule takes from them is a plain input named for the provision, listed in the parts' notes.

## Unstable dialect

No unstable-dialect encoding of this instrument is held in this folder.

## Duties that arise only if their condition holds, and duties that stand without one

A rule that imposes a duty, ban or permission and takes no input says "must" in every case, whatever the facts.
Of the 165 duty rules of this folder (a rule whose body is a regulative rule, read from the parse that `l4 ast` prints), 149 took no input and tested nothing, and 92 of those had a function of the same lines beside them that no duty called.
Fifty-three of them now take the inputs of a function that holds the text's condition and call it: `IF <that function> <inputs> EQUALS JUST TRUE THEN <the duty> ELSE FULFILLED`.
One of them, O 65 r 2(1), reads `CONSIDER` the function and refuses (`REFUSE`, which `main` reads from build 109) where the function cannot tell whether the Order applies.
Where the condition does not hold the rule answers `FULFILLED`: nothing is owed.
Each rule's old `#TRACE` passes the inputs that make the condition hold (the same standing as before), and a second `#TRACE` passes inputs for which it does not hold.
For 18 of the 53 the function that holds the condition is defined in another module of the folder, which the module of the duty imports, and for 35 in the module of the duty.
The 53: O 3 r 5(5); O 4 r 8(1), r 8(3); O 6 r 5(5), r 12(1), r 12(2); O 7 r 4(3); O 8 r 4(2), r 7(2); O 9 r 17(3), r 17(5); O 11 r 2(1), r 6; O 13 r 10(3); O 14 r 12(2); O 18 r 21(14)(a); O 23 r 8(2); O 30 r 5(2); O 33 r 2(4), r 2(5), r 20(3), r 22(2)(c); O 34 r 7(7)(b), (d) and (i); O 37 r 6(2)(b), r 6(5); O 40 r 6(3), r 6(4), r 10(3), r 16(3), r 19(4); O 41 r 1; O 42 r 5(1), r 20(1); O 46A r 2(b); O 53 r 21; O 54 r 2(3); O 57 r 12, r 13; O 64 r 2(3), r 2(7), r 4A(6), r 4A(7), r 4A(8), r 4A(11)(a) and (b); O 65 r 2(1), r 4(1); O 66 r 5(1); O 67 r 2(6); O 69 r 4(1); O 70 r 4(1).

Four more were joined and are put back.
An independent reader who saw the text and each joined rule first, and who was asked for a case where the duty fails to arise although the text imposes it, read all 57 rules that were joined, and found such a case in four.
- O 52 r 2(3), the claimant's duty to serve the notice of the adjourned hearing: the text says "subject to any directions given by the Court", and the input "the Court has given directions on the notice" lifts the duty when it is true, although a direction may only change how or when the notice is served.
- O 55 r 5, the duties as to the deposition: one input, "the order otherwise directs", lifts all three duties (the examiner's, and the Registrar's two), although an order may displace one of them.
- O 42 r 10(2) and O 42 r 5(3), the further deposits: a third input, "the Sheriff (the debtor) continues in possession (in custody) at the end of the period in question", is not a condition the text puts on the first further deposit; a claimant whose Sheriff leaves on day 20 owed the deposit on day 14.
The reader judged the other 53 right.
It listed, among them, O 69 r 4(1) as unsure, leaning right (a limited order in force beside an extended or general one), and noted for O 46A r 2(b) that the input "the Court has otherwise ordered" says nothing about which paragraph an order touches.
It noted that O 64 r 4A(7) makes the Minister's refusal a duty where the text says the Minister "may refuse", and that O 65 r 2(1) imposes the duty on an amended pleading that adds no fact and cites no new document, which paragraph (3) excludes; the rule did both before it was joined, and the join narrows each, so neither is new.

Ninety-six rules still take no input and test nothing.
By kind, and not to be forced into the join:

- **A clock, not a condition (35).**
  The only thing the text puts on the duty is a time that runs from an event, or an event that the duty must come before; the function beside it, where there is one, answers a date or whether the act was in time, which cannot be the trigger.
  None of the 35 is reached through the `HENCE` of another rule: no rule of this folder calls any of the 96 by name.
  O 66 r 4(1); O 67 r 3(2), r 7(2); O 70 r 5; O 14 r 1(2); O 9 r 25(8); O 24 r 2(2), r 4(2); O 24A r 2(10); O 27 r 7(4); O 34 r 6(3), r 6(5), r 7(3), r 14(4) (the debtor's permission to apply); O 36 r 2(4) (the debtor's permission to apply); O 37 r 7(2), r 7(3); O 38 r 5(3), r 7; O 39 r 8(1); O 42 r 5(2), r 10(1); O 57 r 8(1); O 60 r 8(1); O 61 r 4(4); O 63 r 4(4); O 6 r 9(1); O 17 r 3(5), r 3(6); O 18 r 9(3); O 19 r 8(3), r 25(1), r 41(2); O 33 r 18(9), r 41(5).
- **Partial (43).**
  The function beside the duty mixes the condition with whether the duty was kept, or one of its inputs is the act itself, or it describes one person where the duty is owed to a class, or an input lifts the duty in a case where the text only changes it, or only part of the text's condition is held by any function.
  O 64 r 5; O 65 r 2(4); O 66 r 3, r 7(1), r 8(1); O 67 r 10; O 9 r 7(2)(a); O 22 r 10(1), r 10(3), r 10(5), r 6(9)(a), r 6(9)(b)(ii), r 6(10); O 23 r 4(1), r 16(7); O 24 r 4(11); O 24A r 3(1); O 33 r 5(1)(b); O 25 r 8(1), r 3(5); O 27 r 17; O 34 r 14(4) (the bar on enforcing the award); O 36 r 2(4) (the bar on enforcing the adjudication determination); O 37 r 7(1)(b); O 6 r 6(1), r 6(2), r 7(1), r 7(2); O 8 r 4(1)(a); O 5 r 1(4); O 16 r 2(1); O 18 r 15, r 21(12), r 33(12); O 19 r 15(1), r 15(3), r 26(1), r 26(8), r 26(17); and the four put back above, O 42 r 5(3), O 42 r 10(2), O 52 r 2(3), O 55 r 5.
- **No condition (5).**
  The text imposes the duty outright; words after "must" say what is to be done or how.
  O 64 r 2(8); O 23 r 7(3), r 11(3); O 18 r 20(1); O 19 r 22.
- **No function holds the condition (1).**
  The text puts a condition on the duty, and no function of the folder states it.
  O 9 r 5(1)(b)(i).
- **Scope, not a trigger (12).**
  The words after the verb say whom or what the duty covers, and a condition does not mend that.
  O 64 r 2(9); O 68 r 3(1); O 69 r 3(2); O 70 r 3(2); O 27 r 3; O 34 r 4(1), r 8; O 41 r 6(2); O 8 r 7(1); O 19 r 14(1), r 35(14), r 36.

Day 0 of the 35 clock duties: 3 said in a comment what day 0 of a trace stands for, and 32 now carry one added line, `-- Day 0 of a trace: ...`, as the first line of the rule.
One of them reads "not named in the text", because the text names no event.
No input, test or code line was added, and a program checked that the only lines changed are those comment lines.
The 44 duties of kind partial and no function are in a table for a rule author, `DUTIES-FOR-A-RULE-AUTHOR.md`: for each, the section, the words of the condition copied from the deposit, what the encoding does now, and what is missing.
An independent reader checked each of the 44 rows against the text and the module: 5 rows were wrong in one respect (the kind, words quoted that were not a condition of the duty, or a function the row described wrongly), and were corrected; the corrected rows were not read a second time.

What the pass found in the rules and left as it was (each by the agent that read the module, none by the reader):
- O 34 r 14(4) and O 36 r 2(4), the bars on enforcing the award and the adjudication determination: the `WITHIN` is the plain 14 days, though the text runs the bar "until after the expiration of that period or, if the debtor applies within that period to set aside the order, until after the application is finally disposed of"; only the decision function carries the second limb, so a trace in which the creditor enforces on day 15 while the debtor's timely application is undisposed reads `FULFILLED` where the text bars it.
- O 34 r 8, the duty to apply to the appellate court for permission: the party is the applicant for a ruling on a question of law, though the text names no party and covers a decision of the Court on any application under the Act.
- O 34 r 6(10), the deposit of $5,000 when the originating application is filed, has a decision function and no regulative rule.
- O 27 r 7(4): the 15 days are counted from 31 December of the year, but the duty has no `year` input; the trace's day 0 stands for 31 December.
- O 40 r 6(3) and r 6(4) (joined): the rule's second duty, (b), follows the first, (a), through a `HENCE`, so where (a) is not performed (for example because the Court dispensed with service), (b) never starts, though the text imposes it independently; the reader noted it, and the rule did so before it was joined.

`bare-duties.py` (the skill's `encoding-a-subject`, step 7) lists these rules: on the folder as it was, `165 duty rules, 149 with no input and no test, 92 of those with a companion beside them that no duty calls`; on the folder as it is, `165 duty rules, 96 with no input and no test, 59 of those with a companion beside them that no duty calls`.
`encoding.json` names build 124 as the target, and `check.sh` with that build gives 0 errors, 22238 assertions satisfied, 0 failed, 0 refused.

## What check.sh prints

`check.sh` on the merged folder, with `l4` 1.6.109 (main, 4c887e0) as the encoding's build and 1.6.108 (main, 2ae7c9b, 2026-11-02) as the second main build: 196 modules, 0 errors, 22238 assertions satisfied, 0 failed, 0 refused, and every module has the same four counts on both ("same").
`srcrefs.py check --refs` against the converted text in `registers/source-bundle/`: every module checked clean, 10,501 `src:` lines in all over the 196 modules (counted by the lead on the merged folder).

## Independent test pass

Each part's reviewer worked from the text alone (its notes, progress files and own tests were withheld), wrote its answers first, then asserted them against the encoding.
After the encoders' repairs the lead ran the reviewers' assertions again on the final deposits.

| part | assertions | after repair: satisfied / failed |
| --- | --- | --- |
| roc1 | 272 | 254 / 18 |
| roc2 | 398 | 388 / 10 |
| roc3 | 333 | 326 / 7 |
| roc4 | 351 | 345 / 6 |
| roc5 | 312 | 311 / 1 |
| roc6 | 315 | 300 / 15 |
| roc7 | 506 | 487 / 19 |
| roc8 | 255 | 243 / 12 |
| roc9 | 302 | 289 / 13 |
| roc10 | 281 | 255 / 26 |
| roc11 | 309 | 289 / 20 |
| roc12 | 435 | 388 / 47 |

- **What the remaining failures are.** Each part's notes record the reviewer's findings and what the encoder did about them; the failures that remain have not all been sorted here.
- **Edits to the reviewers' files (arguments and names only).** After signature changes the lead re-pointed some of the reviewers' calls. Compared with the oldest backup of each file that the lead kept, the lines edited are: `roc4` 12; `roc5` 1; `roc6` 4; `roc7` 3; `roc8` 2; `roc9` 7; `roc10` 6; `roc12` 9; in 5 of them (`roc5` 1, `roc7` 2, `roc9` 2) the line was rewritten more than its arguments because the function it calls changed its name, an argument type or the shape of its result (for example `5330` became `JUST 5330`); the lead read each of those lines and the expected outcome is the same.
- **The reviewers' files are not shipped** (assumed, not ruled), so the failing assertions are not in this folder.

## What would need doing before the encoding is worth relying on

- A lawyer reads the readings each part flags (`notes/<part>-NOTES.md`, "Marginal readings for a lawyer" and the fork register) and rules on them; none is ruled here beyond Meng's four rulings above.
- The converted text is checked against the official text (Singapore Statutes Online), including anything the converter dropped.
- The inputs the Rules leave to other instruments are filled from their texts.
- The `NEEDS-CORE` requests are decided (see the merge decisions).
- Sort the reviewers' failing assertions, part by part, into the reviewer's mistakes, readings the encoder left open and encoder faults: each part's notes list the readings left open, but the lead has not sorted every one of them here (`roc12`'s notes say its reviewer's hearing-day fee assertions were not re-pointed to the days reading the encoding uses).
- Decide, for each cross-Order seam input (a yes/no or date input in one Order that a rule in another Order answers; `notes/<part>-NOTES.md`, section "Seams", and `notes/keel-PLAN.md`), whether to wire it to the answering rule or keep it an input; this merge keeps them inputs.
