## Independent test pass

Written by the lead, not generated: `notes/gen-notes.py` appends this file.
Counts below were read from runs of the main build 1.6.112 on 2026-11-26, not copied from an agent's report.

**Procedure.**
A fresh test author who had not seen the encoding read Articles 60 to 67 (lines 762-849 of the consolidated text), `inputs/P7-BRIEF.md`, the Guide and `PLAN-P1.md` sections 2 and 6, and wrote `notes/P7-independent-answers.md` (294 numbered questions, each with its provision, the quoted words and an expected answer) before opening any file of the deposit.
It then read the layer-1 and seat modules for names and argument meanings only, and wrote `tests-independent-p7.l4` asserting its answers (350 `#ASSERT` and 26 `#TRACE`).
It reports having seen the encoder's branch comments for Art 61(2)-(3), 61(8), 64(3) and 64(6) while reading argument meanings; every expected value had been written before, and none was changed afterwards.
It did not open any `P7-tests-*`, `P7-cases-*`, `notes/` or `PLAN-P7.md` file.
Its questions that no encoded function can answer were not asserted (Art 61(9) and Art 67 are inert; some inputs cannot express the question).

**First run on main: 350 assertions, 325 satisfied, 25 failed, 0 refused, 0 other errors; all 26 traces as the author expected.**
Each failure was checked against the text and the Guide.

| class | assertions | what happened |
|---|---|---|
| encoder's error | 6 (3 sites: Art 62(2) first sentence, Art 64(6), Art 65(4)) | fixed in the specs, see below |
| open reading, settled by the lead toward the author's reading (a site call, assumed, not ruled) | 2 (2 sites: Art 62(6) "except", Art 60(7) second sentence) | the Guide leaves "an `except` once it is met" and a duty whose gate is not an "if" or "where" to a site call; the lead made both toward the author's reading, the builder added the fork lines (F62-5; F60-8, which the blind review of 2026-12-22 found missing and the fix pass added); the assertions are satisfied |
| open reading, the encoding keeps its answer | 14 (7 sites) | moved to `tests-independent-p7-open.l4`, counted in `check.sh`'s expected-failed table (14); each site has a fork line saying the author's reading is the other reading |
| author's error | 3 | expected value corrected in place, with a visible `LEAD CORRECTION` comment on the line |

**Encoder's errors, fixed** (the Guide's rulings govern where the brief differs).
- Art 62(2), first sentence: an authority of a Member State that is not one of those named answered `JUST FALSE`; the text names the right for "each of those Member States" with no "only", so `NOTHING` (periods ruling (c)); a failed "Where" stays `JUST FALSE` (F62-1; seat: controller).
- Art 64(6) and Art 65(4): outside the period answered `NOTHING`; the text fixes the period in its own words, so periods ruling (a) gives `JUST FALSE` (F64-4, F65-4; seat: controller, both).

**Open readings settled by the lead** (site calls, not encoder's errors; the blind author itself read two duty gates of the same shape differently, `NOTHING` at Art 60(7) and `the duty does not arise` at Art 61(5)): (1) Art 62(6), a reimbursement that is the one of paragraph 5, answered `NOTHING`; "with the exception of paragraph 5" is an "except", which the brief's list of the text's own no names, and the Guide's rulings of 2026-11-05 leave "an `except` once it is met" to a site call, so the lead settled it as `JUST FALSE`; the other reading is the new fork F62-5; (2) Art 60(7) second sentence, no complaint lodged: the encoding answered `the duty does not arise`; "with which a complaint has been lodged" is a scope limit with no "where" or "if", so the lead settled it as `NOTHING` (the `Duty outcome` constructor stays for the "Where" and "By derogation" gates of paragraphs 8 and 9; seat: data subject).

**Open readings** (the encoding keeps its answer; the author's reading is the other reading in the fork register, "assumed, not ruled").
- Art 60(6), 61(8) and 62(7) while the period still runs (or on its last day): the encoding answers `NOTHING` because the "Where" is not yet decided; the author reads a not-yet-met "Where" as `JUST FALSE` (F60-4, F61-4, F62-3).
- Art 62(3), no authorisation of the seconding authority: `NOTHING` (a grant limited by its own wording); the author reads `JUST FALSE` (F62-2; the question (ii) of the brief).
- Art 64(3), fourth sentence, for a member who objected, or while the reasonable period still runs: `NOTHING`; the author reads `JUST FALSE` (F64-3).
- Art 64(1) and Art 65(1), a measure or a case on no list: `the duty does not arise`; the author reads the list as not closed, `NOTHING` (F64-6, F65-6).

**Author's errors, corrected.**
Art 62(3) "in so far as the law ... permits", Art 66(2) and Art 66(3) "giving reasons": a limit on a grant in its own wording is not on the brief's list of the text's own no, so `NOTHING` (brief, reading (b) for a lawyer); the author's `JUST FALSE` is recorded as the other reading in F62-2 and F66-3.

**After the fixes (round 1):** `tests-independent-p7.l4` had 336 assertions, all satisfied; `tests-independent-p7-open.l4` had 14, all failing as expected.

**After the adversarial review (round 2), the state of the two files:** `tests-independent-p7.l4` has 334 assertions, 334 satisfied, 0 failed, on the main and the unstable build; `tests-independent-p7-open.l4` has 16 assertions, 16 failed as expected, on both (`check.sh` expects 16).
Two assertions moved from the first file to the second because round 2 changed the encoding's answer away from the author's: Art 61(5) with no refusal (the author reads `the duty does not arise`; the encoding now answers `NOTHING`, fork F61-6) and the Art 65(6) one-date-missing case (the author reads one authority as reporting both dates; the encoding now reads "respectively", fork F65-9 B).
The author's Art 65(6) "both dates" assertion that is still satisfied was adapted to the new signature (the lead flag is the first argument) and says so on its line.
Three references in the first file follow two renames (`Art 60(11) paragraph 11 makes the urgency procedure referred to in Article 66 apply`, `Art 64(8) paragraph 8 makes Article 65(1) apply`).
The 26 traces of the first file were compared by hand against the `expected:` comment above each, on both builds after the last change (26 of 26 agree on each).

## Adversarial review

One refuter (a stronger model than the builder) read the whole deposit against the text, the brief and the Guide, and wrote 16 findings: 7 wrong answers, 1 wrong claim, 5 missing items, 3 style.
Each was checked against the text or the code before it was routed; every one was accepted and fixed (round 2), and the refuter's probe file b, which covers its findings 1, 2, 3, 5, 6, 7 and 10, was re-run on the fixed deposit and gave the intended answers; the other findings were checked by reading the code, the tests and the fixed rows.
- Wrong answers: Art 65(4) bar ended before the Board's paragraph-3 period (two functions disagreed); Art 65(6) second sentence read "respectively" as both dates (F65-9); Art 62(6) `SHANT` had no gate, so a paragraph-5 reimbursement traced as a breach; Art 62(3) `MAY` named the wrong act (paragraph 1's joint operations); seven duty gates without a gate word (see below); two names claimed more than their provision (`Art 64(8)`, `Art 60(11)`); Art 65(1)(a) turned a `NOTHING` input into `JUST FALSE`.
- Wrong claim: five Jural relations rows (Art 61(3), 64(1), 65(4), 65(6), 66(1)).
- Missing: fork F60-6 ("is of the opinion that the objection is not relevant or reasoned"); Art 60(5) revised draft (a separate function with 14 days); two more regulative rules that dropped their twin's gate (Art 66(1), Art 65(3)); processor seat questions and mirror groups; PLAN-P7 section 4.1 rows for Art 4(16), 4(21), 4(22).
- Style: two tags quoting the wrong gate word, four declarations without `@ref`, seat `@desc` wording.
- The refuter's sweep (i), every `the duty does not arise` branch whose gate is not a "where", "if", "when", "after", "provided that" or "by derogation": seven sites. The lead's site call, assumed, not ruled: three relative-clause or noun scopes (Art 60(10) "which shall inform", Art 61(5) "any refusal", Art 62(5) second sentence "whose staff") answer `NOTHING` (F60-7, F61-6, F62-9); where a site refers back to an earlier "Where" (Art 62(2) second sentence twice, Art 62(5) first sentence, Art 66(1) second sentence) the failed inherited "Where" keeps `the duty does not arise`, with a tag that quotes it. A third round then found that the two Art 62(2) second-sentence functions had put the relative clause "which is competent pursuant to Article 56(1) or (4)" and "to the request ... to participate" into the same conjunction as the inherited "Where"; they now answer `NOTHING` for those two conjuncts (F62-6, F62-7), and the builder's sweep of every other conjunction found no further site.
- A claim in these notes that "a regulative rule is gated on the same facts as its decision function" was false at three rules before round 2 (Art 62(6), 66(1), 65(3)); all three are gated now, and the builder swept the others.
- What round 2 added and nobody has reviewed independently: 9 processor seat questions (11 to 20), 27 processor cases, 61 mirror assertions, 23 traces, and the new `Art 60(5)` function for a revised draft; they pass on both builds, and the blind test author never saw them.
  Every assertion of the layer-1 test files and the case files that round 2 removed or changed was compared by (call, expected value): 18 in the test files, all traceable to the Art 65(6) "respectively" signature, the two renames, the Art 65(1)(a) `NOTHING` input and the seven duty-gate sites; none in the case files.
