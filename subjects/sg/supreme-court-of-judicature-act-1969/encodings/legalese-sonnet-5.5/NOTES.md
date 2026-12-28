# NOTES: Supreme Court of Judicature Act 1969 (Singapore), whole text with an individual's seat

Status: draft. No lawyer or other domain expert has read this encoding against the text, and it has not been checked against the official text.
Written on 2026-11-05 by Sonnet 5.5 agents (`claude-sonnet-5-5`) working in parallel, repaired through 2026-11-05 and 2026-11-06 (the machine's local date; the clock passed midnight during the repairs), and merged by the lead agent of the session that ran them.
Target dialect: `main`; every module runs on the main builds 1.6.109 and 1.6.108 with the same four counts.
The source is a plain-text rendering made by a converter script (`SCJA1969.txt`, 7,314 lines), not the official text.

## How this folder was made

One **keel** agent first wrote the shared vocabulary (`scja-core.l4` and its tests) and a plan (`notes/keel-PLAN.md`) that gives each part a range of the text and lists the seams between the parts.
3 **part** agents then encoded their ranges in parallel against the same keel, none reading another's work: `scja1` (lines 46 to 2309: the Arrangement of Sections, Part 1 (ss 1 and 2), Part 2 (ss 3 to 8A) and Part 3, Divisions 1 to 9 (ss 9 to 29E)), `scja2` (lines 2310 to 4320: Part 4 (the Appellate Division, ss 30 to 47), Part 5 (the Court of Appeal, ss 48 to 60M) and Part 6 (officers and offices, ss 61 to 72)), `scja3` (lines 4321 to 7314: Part 7 (ss 73 to 83), the First to Tenth Schedules and the Legislative History).
The keel's range is lines 1 to 45 (the cover page, the consolidation banner, the running title and the first lines of the Arrangement of Sections: the shared vocabulary `scja-core.l4` (nouns and the Act's own figures and dates, no rule) and its tests).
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

- **One seat module for the Act.** Each part wrote its own seat questions and cases. The lead concatenated them, in part order, into `scja-seat.l4` and `scja-cases-seat.l4`, with one banner comment per part and the IMPORT lines merged; the text under each banner is the part's, unchanged. Each part's questions are still those of its own range, so a question about a regulation is found under the banner of the part that owns that regulation.
- **Seams stay inputs.** Where a part needs an answer that belongs to another part or to the keel's definitions, it takes it as an input named for the answering provision (the seams are listed in `notes/keel-PLAN.md`; each part's "Seams" section says what it asks and answers). The merge does not wire one part's output into another's input, so the seat asks the person for the fact.
- **NEEDS-CORE requests are not hoisted.** Two parts recorded requests. `scja1` (`notes/scja1-NEEDS-CORE.md`) suggested one shared input for "every issue already decided" (asked by ss 17C(1)(a) and 22B(1)(b) of `scja1` and, per the plan, ss 38(1)(b) and 56(1)(b) of `scja2`), one for the public holidays (ss 10B(1) and 29B(2)(b)), a time of day for the extraction of a judgment (s 29B(2)(a)), and a member of `Kind of Judge` for a person who is not a Judge, without which the `JUST FALSE` branch of `s 2 Judge` cannot be reached from a `Judge` record; `scja2` (`notes/scja2-NEEDS-CORE.md`) asked for a count of Judges unable to continue in the core's `Hearing`, which its ss 36(3) and 54(3) take as plain number inputs. `scja3` made none. The keel's `scja-core.l4` is byte-identical in every part and is shipped as the keel wrote it; none of these is hoisted, and nothing in a part is blocked on it (assumed, not ruled).
- **The Singapore International Commercial Court is read two ways across the parts (a divergence the merge does not resolve).** The keel's note, taken by `scja1` (fork K1) and `scja2` (fork F1), is that the SICC is its own `Court` and not "the General Division", so wherever the text says "General Division" a decision of the SICC answers `NOTHING` (`scja1` ss 29, 29A, 29B(2); `scja2` ss 35(2)(a), 43(1), 53(2)(a), 60A(1)(a)); in `s 29C(2)` of `scja1` a `JUST TRUE` Sixth Schedule input decides the answer for the SICC too. `scja3` (fork S3-K1) takes the other reading for ss 73A(1), 73A(4), 73B(5)-(6), 73C(6)-(7), 73D(6)-(7), 74(1) and the scope of the Fourth, Fifth and Sixth Schedules: the SICC is counted with the General Division, through s 18A and s 18C. A person asking about an SICC decision can therefore get `NOTHING` from one part and a definite answer from another. A lawyer should rule on which; each part's notes give both readings.
- **Seam 11 has two names.** `scja1` asks one input, `s 34(1)(a) or s 52(1)(a) the place is one the Chief Justice appointed`, for ss 8A(6) and 11(1); `scja2` answers it as two functions, `s 34(1)(a) the place is one that the Chief Justice appointed` and `s 52(1)(a) the place is one that the Chief Justice appointed`. The names differ, so nothing could be wired even if the merge wired seams. Every other name in the plan's table of 20 seams (`notes/keel-PLAN.md`) was checked by script against both sides: the answering function exists in the answering part and the input exists in the asking part, with the same name and the same type (seams 19 and 20 are plain facts a party states, with no answering function). The plan's seams 14 and 16 are joined by two more, which `scja2` added in the fix round and `scja3` answers under the same names: `sch 7 the Seventh Schedule allows fewer than 3 Judges` and `sch 10 the Tenth Schedule allows a single Judge`.
- **Prohibitions with a gate: the convention is stated in `scja2` (fork F8) and applied less evenly in the other two parts.** `scja2` answers `JUST FALSE` from the "bar applies" function when a "where" or "if" gate is unmet, and `NOTHING` from the function named for the grant ("may Y be done"). `scja3` answers `JUST FALSE` for the unmet "Where" at ss 73B(2)(b), 73C(2)(b), 73D(2)(b) and 79(4) and added twelve "bar applies" functions; `scja1` added a bar function at s 28(2) and keeps `NOTHING` for some bare scope limits (its fork F15). The lead did not re-read every prohibition of `scja1` and `scja3` against `scja2`'s rule (assumed, not ruled), so a lawyer should expect sites where those two parts' grant and bar functions are not shaped like `scja2`'s.
- **The merge lost nothing:** the merged folder was gated as it stands and its total is 3593 = 23 (the keel's tests) + 1034 + 1108 + 1428 (each part's test and seat-case assertions, in part order), which are the parts' own totals as the lead measured them after the repairs.

## Where things are

| agent | text (lines) | layer-1 modules | assertions in its test modules | seat questions | seat cases |
| --- | --- | --- | --- | --- | --- |
| keel | 1 to 45 | 2 (`scja-core`, and `sgia-interpretation-time`, copied from the Interpretation Act row) | 23 | 0 | 0 |
| scja1 | 46 to 2309 | 10 | 862 | 58 | 172 |
| scja2 | 2310 to 4320 | 9 | 875 | 77 | 233 |
| scja3 | 4321 to 7314 | 14 | 1153 | 115 | 275 |
| seat, all parts | | `scja-seat.l4` (250 `@export` questions), `scja-cases-seat.l4` (680 assertions) | | | |

The folder holds 71 `.l4` modules in all: 35 layer-1 modules, 35 test modules (one per layer-1 module of a part, the keel's tests, and the seat cases), and the seat.

## The seat

The seat is the one the keel's brief gave the parts: a person who wishes to start, defend or appeal a civil case in the Singapore High Court or Court of Appeal, asking on facts they can state which court hears it, who may appear, what jurisdiction and powers apply, and the time limits the Act itself sets.
Each part's questions are phrased as that person asks them ("Under section 21(1), do I need permission to appeal from the decision?") and each has at least one case; the lead's gate found every one of each part's questions called by a case, 250 questions in all.
The notes of `scja1` and `scja2` (`notes/<agent>-NOTES.md`) have no "Seat" heading; this section is their seat section.

## Dependencies

- **One Commons module is copied in: `sgia-interpretation-time.l4`**, the Interpretation Act's rule for counting periods (the keel's plan staged it; 8 of this row's modules import it). The copy is the Interpretation Act row's file with a three-line header added, and nothing else: the original (`subjects/sg/interpretation-act/encodings/legalese-sonnet-5.5/sgia-interpretation-time.l4` at commons `main` d468311a6) has blob `fe60ab2c1f2326a5b061e163761bd63e4f47e12a`, and so does this copy without its header (checked with `git hash-object`). `sgia-p1-definitions.l4`, which the staging offered, is not used and is not copied.
- **No part imports another part.** The cross-part seams are inputs (the merge decisions above); a scripted check found no `IMPORT` of one part's module from another part's file.
- **Other instruments are not among the sources.** What the Act leaves to them (for example what the Rules of Court prescribe, and the appellate civil jurisdiction of section 23 of the Family Justice Act 2014) is a plain input named for the provision, or a line under "What the text does not answer" in the parts' notes. The Rules of Court 2021 are a separate row (`sg/rules-of-court-2021`) on the same branch; this row does not import it.

## Unstable dialect

No unstable-dialect encoding of this instrument is held in this folder.

## Duties that arise only if their condition holds, and duties that stand without one

Eight rules that said "must not" with no condition now take the inputs of the function that already held the text's condition, and call it: `IF <that function> <inputs> EQUALS JUST FALSE (or JUST TRUE) THEN <the prohibition> ELSE FULFILLED`.
They are ss 32(2), 36(2), 37(4), 54(2), 55(4), 60E(2), 60G(15) and 60I(1).
The condition is written once, in the function.
Where it does not hold the rule answers `FULFILLED`: nothing is owed.
Before the join each of them was owed in every case, whatever the facts.
Every `NOTHING` arm of the eight functions is marked "limited by its own wording" (the text does not reach that case), none is "silent" or "points outside the text", and no input of theirs is a `MAYBE`, so `ELSE FULFILLED` does not hide a "cannot tell".
Each rule's old `#TRACE` now passes the inputs that make the condition hold (same result as before); a second `#TRACE` passes inputs for which it does not hold and gives `FULFILLED`.
An independent reader who saw the statute and the nine rules first mended (the eight, and s 44) was asked for a case where the duty fails to arise although the text imposes it.
Found one, in s 44, which is therefore not joined (below).
Wording points the reader raised and that stay as they are: for s 60I(1) the permission input did not say what the permission is for, and now ends "to make the subsequent application"; for s 32(2) the forbidden act is named "hear or decide the appeal" although the duty also arises for a related matter; for s 60G(15) the input says "the most recent finding" where the text says "any such finding" (this can only keep the bar in place, never lift it).

Twelve duty rules still take no input and test nothing (a rule whose body is a regulative rule, with no `GIVEN` and no `IF`, `BRANCH`, `CONSIDER` or `WHERE`, read from the parse that `l4 ast` prints).
By kind, and not to be forced into the join:

- **A clock, not a condition (4).**
  The condition is a date from which a time runs, or an event the duty must come before.
  s 38(2) and s 56(2) ("Before summarily dismissing"): the function beside each is the verdict that the requirements were met, not the trigger; the rule needs the date of the dismissal as an input.
  s 41(8) and (10) and s 59(8) and (10) (the request within 7 days): the function beside each computes whether the request is in time from dates; the rule needs its deadline taken from it.
- **Partial (3).**
  s 44: the function's first input ("it is asked to reverse or substantially vary the decision ... on account of an error") is the forbidden act and not a condition of the duty; joining it as it stands would make the duty fail to arise when the court acts on its own motion (the independent reader's case).
  s 60G(1) and s 69(1): the first arm of the function beside each mixes "does the duty bind this person" with "was it done", so no function holds the condition alone.
- **Readers differ (3).**
  s 50(2), s 60B and s 64(1)(c): one of two blind readers found no condition of the text missing from the rule (the words that look like a condition describe the act).
  s 60B has the same function as s 44 beside it, with the same first input.
- **No function holds the condition (1).**
  s 64(1)(a) and (b): the text puts the duty on process "given to him or her" by the Court; nothing beside the rule says so.
- **Scope, not a trigger (1).**
  s 66(2): what the text leaves out is which orders are meant (investing money and keeping accounts are missing, "payment, delivery or depositing" widened); a condition does not mend that.

## What check.sh prints

One assertion was added to `scja3-tests-s75-s79.l4` on 2026-12-17 (s 76, consent of the parties), after the run described next, so that file now has 91 and the folder 3594.

`check.sh` on the merged folder, with `l4` 1.6.109 (main, 4c887e0) as the encoding's build and 1.6.108 (main, 2ae7c9b, 2026-11-02) as the second main build: 71 modules, 0 errors, 3593 assertions satisfied, 0 failed, 0 refused, and every module has the same four counts on both ("same").
`srcrefs.py check --refs` against the converted text in `registers/source-bundle/`: every module checked clean, 3,639 `src:` lines in all (23 in the keel's `scja-core.l4`, and 979, 1,326 and 1,311 in the three parts', the parts' own gate counts, which the merged folder reproduces); the one copied Interpretation Act module (`sgia-interpretation-time.l4`) is checked separately against the Interpretation Act's text, with 131 `src:` lines and 0 problems.

## Independent test pass

Each part's reviewer worked from the text alone (its notes, progress files and own tests were withheld), wrote its answers first, then asserted them against the encoding.
After the encoders' repairs the lead ran the reviewers' assertions again on the final deposits.

| part | assertions | after repair: satisfied / failed |
| --- | --- | --- |
| scja1 | 295 | 280 / 15 |
| scja2 | 287 | 264 / 23 |
| scja3 | 301 | 296 / 5 |

- **What the remaining failures are.** 43 of the reviewers' 883 assertions still fail (15 in `scja1`, 23 in `scja2`, 5 in `scja3`). The lead read each against the part's notes. By the lead's sort (not a lawyer's), none is an encoding fault the lead knows of: 11 follow a convention the lead set for this Act on 2026-11-05 that the reviewers did not share (a bare "must" that is not met answers `NOTHING`, not `JUST FALSE`: `scja1` ss 17C(2) and 22B(2), `scja2` seven sites, `scja3` ss 73C(4)(b) and 80(4); assumed, not ruled); 4 read "in the following cases" (`scja1` ss 21(1)(a) and 29A(1)(b), and their two seat questions) as a scope limit with no "only", so `NOTHING`, where the reviewer read a closed list (assumed, not ruled); 13 ask a lifted bar ("must not ... unless") as a grant, which answers `NOTHING` with a separate "the bar applies" function answering `JUST FALSE` (`scja1` 1, `scja2` 9, `scja3` 3, the last three conceded by the reviewer itself); 4 ask "is it barred by this section?" of a case outside the section's own list (`scja1` ss 10(5), 17A(1) and 29, and one seat question), where the encoder keeps `NOTHING` and gives the textual reason in a fork line (F15); 9 are forks recorded with both readings (`scja1` the Registrar and a Sheriff, the offence elements of s 8(4), "consists of" at s 20; `scja2` panel sizes at ss 32(1) and 50(1) in five assertions, "other than" at s 37(1)); and 2 are the reviewer's own (`scja1` s 10(4), which it withdrew; `scja2` s 60M(1), where Meng's ruling of 2026-11-05 that "when", "upon" and "whenever" mean "where" gives `JUST FALSE`). Every failing assertion falls in one of these groups, 43 in all.
- **Edits to the reviewers' files (arguments and names, and in `scja2` seven lines whose expected value was turned the other way).** After signature changes the lead re-pointed some of the reviewers' calls. Compared with the oldest backup of each file that the lead kept, the lines edited are: `scja1` 7; `scja2` 29; `scja3` 6; in 7 of them (`scja2` 7) the line was rewritten more than its arguments. In `scja2` all seven are lines where the function the reviewer called asked "may it be done?" (ss 37(4), 55(4), 41(9), 59(9), 60G(13)) and the encoder replaced it with one that asks "does the bar apply?"; the lead pointed the call at the new function and turned the expected value the other way (`JUST FALSE` to `JUST TRUE`, and in one conjunction `NOT (... JUST FALSE)` to `NOT (... JUST TRUE)`), which says the same thing about the case. The lead read each of those lines.
- **The reviewers' files are not shipped** (assumed, not ruled), so the failing assertions are not in this folder.

## What would need doing before the encoding is worth relying on

- A lawyer reads the readings each part flags (`notes/<part>-NOTES.md`, "Marginal readings for a lawyer" and the fork register) and rules on them; none is ruled here beyond Meng's four rulings above.
- The converted text is checked against the official text (Singapore Statutes Online), including anything the converter dropped.
- The inputs the Act leaves to other instruments are filled from their texts.
- The `NEEDS-CORE` requests are decided (see the merge decisions).
- Rule on the Singapore International Commercial Court divergence above, and wire (or leave as inputs) each cross-part seam; seam 11 needs the two parts' names reconciled first.
- The Act does not fix the time for a notice of appeal, the court fees or rights of audience (the reviewers' items for `scja2` and `scja1`); those are left to other instruments (the Rules of Court among them); the Rules of Court 2021 are a separate row on the same branch, and nothing connects the two rows yet.
