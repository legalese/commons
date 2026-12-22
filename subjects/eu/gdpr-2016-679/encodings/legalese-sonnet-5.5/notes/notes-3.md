## Marginal readings for a lawyer

Rule (a): a failed "if" counts as the text's no, clause by clause, within the provision that holds the "if" (an inference).
Rule (b): a prohibition or grant limited by its own wording does not count as no, so the answer is `NOTHING`.
Periods ruling (b) and (c) of 2026-11-05 (the Guide, which governs the brief where they differ): a failed "where" gives `JUST FALSE`, and "when", "upon" and "on the application" count as "where".
The branches below are listed by script from the `-- FALSE-kind` and `-- NOTHING-kind` tags of the layer-1 files; the other reading is stated at the head of each table.
Three sites deserve a lawyer's first look because the Guide does not settle them: the entitlement `Art 82(5) the body is entitled to claim back ...` (a "Where" gate on an entitlement answers `JUST FALSE`: grant ruling, limit 3, "not changed but listed"), the defence `Art 82(3) ... exempt ... if it proves` (`JUST FALSE` when not proved, worded "no exemption on these facts", defences ruling (b)), and `Art 83(8)` ("including effective judicial remedy and due process" read as two safeguards the text requires: fork F83-8).

@@MARGINAL@@

Rule (a) as tabulated above covers every failed-condition branch gated by "if", "where", "when", "on the application", "provided that", "unless" or "while" (32 branches in 26 functions; the three words the brief's list contains and an earlier version of this table left out are "provided that" (Art 89(1) third sentence, Art 91(1), Art 91(2)), "unless" (Art 79(2)) and "while" (Art 83(9)): the brief's list says the text says no at them, and rule (a) says that inference is a lawyer's to confirm).
The branches that answer `JUST FALSE` on a flat negative or a list closed with "only" ("only": 3, "only where": 2, "shall not": 1) are the text's own no and are not marginal.
The 37 branches (in 30 functions) that answer `JUST FALSE` or `the duty arises and is not met` as "the provision's own question" are the split sites (i), counted below; 14 branches carry a split-site (ii) tag (in 10 functions).

## Split sites (your part)

Two questions the Guide leaves to me, decided site by site on the text's own words.
A site is a decision function with a branch tagged `split site (i)` or `split site (ii)`; the answer taken is the answer of the tagged branch.
The counts below are made by `notes/count-sites.py`, and the one fork line for each site is in the register above (S1-01 to S1-30 and S2-01 to S2-10).

**(i) An unmet element of an infringement (here: of a duty, a requirement or a liability the text states with "shall"): JUST FALSE or NOTHING?**
30 sites: 26 take `the duty arises and is not met` (a `Duty outcome`; other reading `NOTHING`) and 4 take `JUST FALSE` (other reading `NOTHING`).
`the duty arises and is not met`, 26: Art 77(2); Art 78(4); Art 81(1); Art 83(1); Art 83(2); Art 83(8) the position on the safeguards; Art 83(9) second sentence, the position on the fines; Art 83(9) third sentence twice (by 25 May 2018, and without delay); Art 84(1) (rules laid down and implemented); Art 84(1) second sentence, the position on the penalties; Art 84(2) twice; Art 85(1); Art 85(2); Art 85(3) twice; Art 88(2); Art 88(3) twice; Art 89(1) first sentence, the position on appropriate safeguards; Art 89(1) second sentence, the position on technical and organisational measures; Art 89(1) fourth sentence; Art 90(2) twice; Art 91(2), the position on supervision.
`JUST FALSE`, 4: Art 78(3); Art 79(2); Art 82(6); Art 89(1) as a whole.
At 21 of the 26 `Duty outcome` sites the function also has a `NOTHING` branch, for the case where the bearer or the scope is outside the duty's own wording (for example the supervisory authority is not the one with which the complaint was lodged, Art 77(2)); those are not counted as sites of their own, because the same function carries the site; their other reading is `JUST FALSE` or `the duty does not arise`.
The rest of the failed gates of duties answer `the duty does not arise` ("Where", "When", periods ruling (b)): Art 78(4), Art 81(1), Art 83(2), Art 85(2), Art 89(1) fourth sentence; they are not split sites (the Guide rules on them), and are listed under "Marginal readings".

**(ii) A "may" gated by "where", "when", "upon", "on application" (and, as P1 counted, "unless" and "provided that"): JUST FALSE or NOTHING?**
10 sites, all answering `JUST FALSE` at the gate (other reading `NOTHING`): 7 are gated by "where" or "on the application" (Art 81(2) "where"; Art 81(3) "where" and "on the application"; Art 83(9) first sentence "where", and a second gate "while ensuring", fork F83-10; Art 89(2) "where"; Art 89(3) "where"; Art 90(1) "where"; Art 91(1) "where", and "provided that") and 3 by "unless" or "provided that" alone (Art 79(2) "unless"; Art 89(1) third sentence "provided that"; Art 91(2) "which may be specific, provided that"), which the brief's list already puts on the text's side; I counted them because each is a "may", as P1 did for its "provided that" sites.
One site answers both: Art 81(3) answers `JUST FALSE` at the "where" and "on the application" gates and `NOTHING` at the "if the court first seized has jurisdiction ... and its law permits the consolidation" gate (grant ruling, limit 1).
Art 79(2) is a site of both kinds (its first sentence is a "shall be brought", site (i); its second sentence is a "may be brought ... unless", site (ii)), so 30 + 10 - 1 = 39 distinct functions carry a site.
`NOTHING` is the answer at every "may" function whose gate is an "if" or a limit in the grant's own wording and that carries no "where" gate (Art 83(7), Art 86, Art 87, Art 88(1)); those are not (ii) sites.

@@SPLIT@@

## Rules with no breach path (your part)

A `MUST` with no time limit and no consequence stated can only stand or be fulfilled; no `#TRACE` can show it breached, and no deadline or consequence has been invented.
A `MAY` cannot be breached.
P9 has 23 regulative rules, 4 with a deadline the text states (the first limb of the notification of Arts 83(9), 84(2), 88(3), 90(2): "by 25 May 2018") and 19 without: 16 `MUST` and 3 `MAY`.
There are 78 traces (1 in a layer-1 module, 77 in test files): 51 reach `FULFILLED`, 19 stand (the open obligation or permission), 8 reach `BREACH` (two for each of the four dated rules).
Each trace's result was read from the diagnostics with `notes/trace-view.py` and compared with the `-- expected` comment under it (0 differences after two comments were corrected: Findings 2).
Every rule has at least one trace; each of the 19 has a `FULFILLED` trace (the party does the act, or the gate fails) and a standing trace (`WAITUNTIL` past the point where the act could occur), and none can reach `BREACH`.

@@RULES@@

The four dated rules are `MUST ... WITHIN <instant> HENCE FULFILLED LEST BREACH BY the Member State BECAUSE "..."`: the trace with the act after the instant, and the trace with no act and the clock past the instant, each reach `DEONTIC BREACHED`; the trace with the act before the instant is `FULFILLED`.
The 16 `MUST` rules without a deadline, by provision: Art 77(2), Art 78(4), Art 81(1), Art 82(1), Art 83(1), Art 83(2), Art 83(9) amendment limb, Art 84(1), Art 84(2) amendment limb, Art 85(1), Art 85(2), Art 85(3) both limbs, Art 88(2), Art 88(3) amendment limb, Art 90(2) amendment limb.
The 3 `MAY` rules: Art 81(2), Art 81(3), Art 82(5).
"Without delay" gives no number and the text states no consequence for a late notice of an amendment, so the amendment limbs have no breach path; whether the Member State acted without delay is a plain fact in the decision function (`the duty arises and is not met` when it did not).
Where an article's duty has no rule at all (Art 87 second sentence, Art 89, Art 91), the reason is the fork F87-1, F89-1 or F91-1: the text names no party and no act.

## What the stable binary does not accept

Binary 1.6.112 (main), measured on 2026-11-26 by the errors this encoding met, except where marked "from the dialect table".
Loud (the binary stops with an error):
- `DECLARE T IS ONE OF A, B` with the constructors on one line is a parse error; the constructors go on separate lines, backticked.
- Several inputs separated by commas on one `GIVEN` line is a parse error; one `GIVEN`, then the next inputs on aligned lines.
- A seat file that names a type in a helper must import the module that declares it: `Art 83(2) matter to which due regard is given` in `P9-seat-subject.l4` was "could not find a definition" until the seat imported `P9-art-83` (and `P9-art-83b`, `P9-art-88` for their types).
- A `DEONTIC` result cannot be asserted; the regulative rules are traced, and the gate and the decision function beside each are asserted.
- `WITHIN 5 OF THE DEADLINE` ("unexpected OF") and `AFTER ... BEFORE` windows are rejected on main (from the dialect table, `skills/writing-l4-rules/references/dialects.md` lines 143 and 184; not re-measured); a deadline is `WITHIN <instant>` with a `NUMBER` instant on the trace's clock, and the decision function compares `DATE`s.
Silent (the answer is wrong and nothing is reported):
- A one-line `NOT a OR b` reads as `NOT (a OR b)`; every `NOT` in P9's files is bracketed.
- A `#TRACE` is not counted by `check.sh`; `notes/trace-view.py` printed nothing for a file whose output began with its first `Evaluation` block (a defect of my script, found because the count was 77 and not 78, and fixed with a leading newline).
- A MAYBE argument must be bracketed: `(JUST TRUE)`, not `JUST TRUE`; the loud form is "expects 2 arguments, but you are applying it to 3".
Not tried, because the dialect table says main rejects them: `REFUSE`, `#ASSERT REFUSED`, `BECAUSE` outside `LEST BREACH` (I used `LEST BREACH BY ... BECAUSE "..."`, which main accepts), a section `GIVEN`, `TYPICALLY`, sets, an opaque `DECLARE`, `YMD` (dates are `Date day month year`), `@lang`, `@nonexhaustive`.

## What check.sh prints

Run from this folder on 2026-11-26, after the lead's last edit, as `L4=<the main 1.6.112 build> L4_TARGET=unstable ./check.sh`; exit status 0 (the nine failed assertions are the nine that `expected_failed` lists for `tests-independent-p9-open.l4`); every row of P9 is green.
The lead then ran the same folder with `L4=<the unstable build> L4_MAIN=<the main build> ./check.sh`: 51 modules, 1695 satisfied, 9 failed, 0 refused on each build, every module `same` on the main build, exit status 0.
The table below is the output of the last run of 2026-12-22 (after the re-check round), `L4=<the unstable prerelease of 2026-12-18> L4_MAIN=<main 1.7.119> L4_MAIN_TIMEOUT=0 ./check.sh` with the target `main`, which runs every module on both builds and prints the main columns beside them: 51 modules, 1877 satisfied, 9 failed, 0 refused on each, every module `same`, exit status 0.
The same folder on an unmerged build of the next unstable (`L4=<that build> L4_TARGET=unstable ./check.sh`): 51 modules, 1877 satisfied, 9 failed, 0 refused, every row equal to the first run's, exit status 0.
The 78 traces were compared on the three builds with `notes/trace-view.py` (the same 18 files on each): every result is the same after two suffixes that only the printing of a build adds are dropped, ` AT 10` after the 8 `DEONTIC BREACHED` lines on both unstable builds and ` NOTE: the clock stands at 1000` after 19 `HENCE FULFILLED` lines on the unmerged build; `notes/trace-output.txt` is the output of main 1.7.119.
Each of the 78 results agrees with the `-- expected` comment under its trace (51 `FULFILLED`, 19 standing, 8 `BREACH`; 0 disagreements, checked on 2026-12-22 by a short script that reads each result against its comment and by eye for the 8 `BREACH` ones).
The keel's `check.sh` came without its execute bit in this deposit (`chmod +x check.sh`); the lead added one row to its `expected_failed` table, `tests-independent-p9-open.l4) echo 9`; the table also carries a row for a file name this part does not have, `tests-independent-open.l4`, which came with the keel and matches nothing here.

```
@@CHECK@@
```

Per file: the 17 layer-1 modules carry no assertion (their 78 traces' results are read by hand); the 17 test files carry 560 assertions; the four seat case files 185, 228, 113 and 24 (550); the mirror file 278; the keel's two test files 201 and 121 (322): 560 + 550 + 278 + 322 = 1710.
The two files `tests-independent-p9.l4` and `tests-independent-p9-open.l4` belong to the lead and are run by `check.sh` too: the first holds 167 assertions and all are satisfied; the second holds 9 that are meant to fail and `expected_failed` says so (its row reads 9 errors, 9 failed, 9 expected).
With the 167 of `tests-independent-p9.l4` the TOTAL row is 560 + 550 + 278 + 322 + 167 = 1877.
P9's own rows are all green.
`python3 -I srcrefs.py check --refs RAW P9-*.l4` and `check --strict RAW P9-*.l4` (RAW the consolidated file): `srcrefs check: 152 src: lines, 108 runs, 108 locators, 0 problems` for both.
Over every `.l4` file of the folder, the keel's included (`check --refs RAW *.l4` and `check --strict RAW *.l4`): `srcrefs check: 201 src: lines, 143 runs, 143 locators, 0 problems` for both.
`python3 -I notes/check-kinds.py --raw RAW P9-art-*.l4 P9-seat-*.l4` (RAW the consolidated file): 197 tagged comments, 254 quoted pieces, 0 not verbatim (192 and 249 before fix round 3).

## Findings

1. **`check.sh` had no execute bit** in this deposit; `chmod +x check.sh` was the only change I made to it.
   (The first version of this finding said that the `expected_failed` table stays empty.
   That was true when I wrote it and stopped being true when the lead added the row for `tests-independent-p9-open.l4`: the table now lists nine expected failures, and the blind review of 2026-12-22 found the sentence out of date; corrected the same day.)
2. **Two `-- expected` comments of traces were wrong, not the code.** In `P9-tests-art-81.l4` two traces of a `MAY` rule with `WAITUNTIL` said `FULFILLED`; the result is the standing open permission, a `MAY` with no deadline never lapses, and the comment above the trace already said so.
   I corrected the two comments, not the code, and re-read all 78 traces.
3. **Seat input names are not always the layer-1 parameter names.** PLAN-P1.md section 6 says an input's name is the layer-1 fact's name.
   For 17 seat input names no layer-1 `GIVEN` has the same name (`notes/check-input-names.py` prints them; 15 before fix round 3, which added two, below): `the kind of person or body I am` (layer-1 `person`, Art 78(1)); `the chapter` (`chapter`, Art 85(2)); `the right` (`right`, Art 89(2) and (3)); `the purpose of the processing under Article 85` (layer-1 `the purpose of the processing`; renamed in fix round 1 because the Art 89 questions give that name another type); `the provision infringed`, `the first provision infringed`, `the second provision infringed`, `the third provision infringed`, `there is a third provision infringed` (`provision` and the list of provisions, Art 83); `the matter of Article 83(2)` and `the matter of Article 88(2)` (renamed in fix round 1, because one name had two types in the controller's seat); `the matter applies in my case`, `the matter arises in the case`, `the supervisory authority gave the matter due regard`, `the measures have particular regard to the matter` (the lists of matters of Arts 83(2) and 88(2), which the seat asks one matter at a time and builds into a list); and, since fix round 3, `this controller or processor is, under paragraphs 2 and 3, responsible for the damage caused by processing` (the data subject's seat) and `I am, under paragraphs 2 and 3, responsible for the damage caused by processing` (the controller's and the processor's), for the one layer-1 name `each controller or processor is held liable ...` that the text's own "each" gave Art 82(4); the layer-1 name quotes the text and is kept, and the seat names the fact for one body (fork F82-3).
   Each is a fact named in words where the layer-1 parameter is one word or a list; I did not rename the layer-1 parameters.
   No seat gives one name two types (the same script reports 0).
4. **All the seat cases and mirror assertions passed on the first run** (404 and 187 before fix round 1; 433 and 196 after it; 448 and 201 after fix round 2; I did not record the first run of the cases that fix round 3 added), which is weak evidence for a layer that was generated from a spec I wrote.
   I tested the layer by mutation (`notes/mutate.py`; a copy of the layer-1 file changed, the test and seat case files run, the copy deleted; output in `notes/mutation-output.txt`): Art 82(4) "at most 1" to "at most 0": 3 assertions fail; Art 82(5) share bound "at most 1" to "at most 100" (added in fix round 3): 4; Art 78(2) three months to two (both places): 6; Art 83(4) 2 % to 3 %: 9; Art 79(2) the "unless" bar removed: 3; Art 83(2) `all` to `any`: 3; Art 88(2) `all` to `any`: 2; Art 81(3) the first-instance gate removed: 3; Art 89(4) "only" to "always": 2; Art 84(2) "at most" to "less than" at the deadline: 2; Art 83(8) position, due process not required: 3; Art 91(2) position, supervision not required: 2; Art 83(9) position, dissuasive not required: 3; Art 84(1) position, proportionate not required: 1; Art 89(1) second-sentence position, measures not required: 5; Art 89(1) combined, the position function no longer read: 4; and the `WITHIN` of the first Art 84(2) rule removed: 0 assertions fail and the two `BREACH` traces of `P9-tests-art-84.l4` stop reaching `BREACH`, so only a trace noticed it.
   Sixteen of seventeen mutations were caught by assertions in the test files and the seat cases; the seventeenth only by a trace.
   The run of 2026-12-22 (fix round 3, `L4=<main 1.7.119 build> python3 -I notes/mutate.py`, output in `notes/mutation-output.txt`) gave the same numbers as before for the sixteen older mutations and 4 for the new one, and reports `not caught: 0`; so the fix did not make any older mutation harder to catch.
   The first version of this finding gave doubled numbers (6, 6, 18, 6, 6, 4, 6, 4, 4): I had counted lines of `l4 run` output with stdout and stderr together, and `l4` prints each failed assertion twice, as a diagnostic on stderr and as an `Evaluation` result on stdout; `notes/mutate.py` counts stdout only.
5. **The Art 83(4) to (6) seam is one choice and not one input per function** (a departure from PLAN-P1.md 4.2, explained in PLAN-P9.md 4.1): the fine depends on which provision was infringed and not on whether each of 47 was.
6. **K2's `Art 4(18)` and `Art 4(19)` are not called** (PLAN-K2.md names Art 83 as a caller): Art 83(4) to (6) says "undertaking", which Article 4 does not define; Art 88(2)'s "group of undertakings" is a matter whose occurrence is a plain fact (F88-3; P2's lesson 14 is not followed here, with the reason).
7. **A scan for a `GIVETH` with no `@ref` above its `GIVEN` block found four** (the three-month helper of Art 78(2), `Art 82(2) and (3) ...`, `Art 82(5) the part of the compensation ...`, `Art 83(3) the greatest fine of the provision ...`); `srcrefs.py` did not report them, because it checks the runs that exist, not the rules that lack one.
   I added the four `@ref`s with their quotes; the 83(3) one is in `notes/gen-art-83b.py` as well.
8. **Hohfeld and the code disagree at Art 82(5).** The text says "entitled to claim back": a claim, with the others' duty to pay.
   The code states a decision function (`entitled`) and a `MAY` rule, because the text states no duty of the others in so many words (F82-1).
9. **A function is generated in part.** `P9-art-83b.l4` was started by `notes/gen-art-83b.py` and the notification chunks of Arts 83(9), 84(2), 85(3), 88(3), 90(2) by `notes/gen-notifications.py`; the `.l4` is the source (edit it, not the generator).
   The four seat files, the four seat case files and the mirror file are generated by `notes/gen-seats-p9.py` from `notes/seats-spec-p9.py`; there the spec is the source.
10. **The `-- FALSE-kind` check is verbatim only.** `notes/check-kinds.py` finds each quoted piece in the consolidated text; it does not find a quote that is verbatim and the wrong sentence for its function.
    I read each of the 188 tags that the layer-1 files held on 2026-11-26 (75 `-- FALSE-kind` and 113 `-- NOTHING-kind`) against its branch while writing the split-site and marginal tables.
    Fix round 3 added one `-- NOTHING-kind` tag to layer 1 (the share bound of `Art 82(5) the part of the compensation ...`, kind `undefined term`) and one helper tag to each of the four seat files (`P9 <seat> the amount, where the infringer may be a public authority or body`, quoting Art 83(7)); I read those five on 2026-12-22.
    The layer-1 files now hold 189 tags (75 and 114; `notes/count-all.py`) and the layer-1 and seat files together 197 tagged comments (`notes/check-kinds.py`).
11. **A seat for a certification or monitoring body was added** beyond the three the brief names (the lead may drop it): PLAN-P1.md section 6 lists the role phrase, and Art 83(4)(b) and (c) address these bodies alone.
12. **Seat questions on courts' powers.** Arts 78(3), 78(4), 81(1) to (3), 82(6) address courts or the supervisory authority; the questions are asked from the person's seat and say what the power or duty means for them.
    Whether that is "no seat for an official" in spirit is a question for the lead; no question has a court, an authority, the Board, the Commission or a Member State as its asker.
13. **Recitals.** 142 and 150 were read; no rule is encoded from a recital, and each use is a `-- see recital N` comment.
14. **Three functions answered a compliance fact under a status name (fix round 1, from the independent test pass and the lead's check).**
    Art 83(8), Art 89(1) first sentence and Art 91(2) say that something "shall be subject to" a requirement; the layer-1 functions took the requirement as an input and answered `JUST FALSE` when it was absent, so "is the exercise ... subject to safeguards?" answered "no" for a fact the text does not make a no (LESSONS-P2, lessons 1 and 9).
    Each is now two functions: the status (the old name, a gate input only: `JUST TRUE` where the gate holds, `NOTHING` outside it) and the position (`Art 83(8) the position on the appropriate procedural safeguards ...`, `Art 89(1) the position on appropriate safeguards ...`, `Art 91(2) the position on the supervision ...`, a `Duty outcome`, tagged as split site (i)).
    The seam function `Art 89(1) the processing is in accordance with Article 89(1)` keeps its name, inputs and answers (P1 and P2 take it); it now reads the position function.
    Three split sites moved from `JUST FALSE` to `the duty arises and is not met`: (i) was 23 and 7 and not 20 and 10 after fix round 1; fix round 2 moved three more (Finding 15).
15. **Three more functions answered a compliance fact under the name of a requirement, and I audited the rest (fix round 2).**
    Art 83(9) second sentence ("In any event, the fines imposed shall be effective, proportionate and dissuasive"), Art 84(1) second sentence ("Such penalties shall be effective, proportionate and dissuasive") and Art 89(1) second sentence ("Those safeguards shall ensure that technical and organisational measures are in place") had the shape of Finding 14: the function took the fact the text requires as its input, answered it back, and returned `JUST FALSE` when it was absent, a no the text does not say.
    Each is now a status and a position.
    The status keeps the old name and takes only the gate: for Art 83(9) `the legal system of the Member State does not provide for administrative fines` (a new input; fork F83-13), for Art 84(1) `the penalties are those laid down by a Member State under paragraph 1`, for Art 89(1) the purpose; it answers `JUST TRUE` inside the gate and `NOTHING` outside it, and says that the text states the requirement, not that it is met.
    The position takes the gate and the old inputs and answers a `Duty outcome` (`Art 83(9) the position on the fines imposed being effective, proportionate and dissuasive`, `Art 84(1) the position on such penalties being effective, proportionate and dissuasive`, `Art 89(1) the position on technical and organisational measures being in place`), tagged as split site (i).
    The seam `Art 89(1) the processing is in accordance with Article 89(1)` keeps its name, inputs and answers and reads the new position function.
    The functions that changed arity: Art 83(9) the fines (3 inputs to 1 for the status, 4 for the position), Art 84(1) such penalties (4 inputs to 1 for the status, 4 for the position), Art 89(1) second sentence (3 inputs to 1 for the status, 3 for the position).
    The sites are still 30, because the three were already counted; 26 now take `the duty arises and is not met` and 4 take `JUST FALSE`.
    **The audit.** I read all 85 decision functions of layer 1 for the same shape: text that says "shall be", "shall ensure", "shall be subject to" or "shall have", whose body gives back an input that states what the text requires (the test: inside its gate, could the answer ever be anything but the input).
    Same shape, fixed in fix round 1: Art 83(8), Art 89(1) first sentence, Art 91(2) supervision.
    Same shape, fixed in fix round 2: Art 83(9) second sentence, Art 84(1) second sentence, Art 89(1) second sentence.
    Not the same shape, the input is a condition of a right or a power or a fact of its scope and not the thing required: the rights of Arts 77(1), 78(1), 78(2), 79(1), 80(1), 80(2), 82(1) and 82(5); the powers of Arts 81(2), 81(3), 83(7), 83(9) first sentence ("while ensuring"), 86, 87 first sentence, 88(1), 89(1) third sentence ("provided that"), 89(2), 89(3), 90(1) first sentence and 91(1), 91(2) "may be specific"; the liability and exemption of Arts 82(2), 82(3), 82(4); the requirement of Art 85(2), whose input "necessary" is the condition ("if they are necessary") and whose compliance is the `Duty outcome` that reads it; the cap of Art 83(3), whose inputs are conditions and amounts; the scope tests of Art 89(4) and Art 90(1) second sentence ("shall apply only").
    Not the same shape, a definition or a calculation: the three-month helper of Art 78(2), the tier and amount functions of Art 83(4) to (6), the amount of Art 82(5).
    Already statuses (the gate only): the "without prejudice" functions of Arts 77(1), 78(1) and (2), 79(1) and 83(7), Art 83(2) first sentence, Art 84(1) first sentence, Art 85(1) first function.
    Already positions: the 26 `Duty outcome` functions answer the compliance fact by construction; the seam `Art 89(1) the processing is in accordance with Article 89(1)` asks for a compliance verdict by design, because P1 and P2 take it.
    Closest calls, left as they were and listed for the lead: Art 87 second sentence ("shall be used only under appropriate safeguards"), where the encoding takes the missing safeguards as the text's own no ("only", the Guide's limit 2) and the other reading is a requirement with a position like Art 89(1); and the forum rules of Arts 78(3), 79(2) and 82(6), which classify a court by where it sits, so that a court elsewhere is not a forum (the text's own no, "shall be brought before the courts of"), where the other reading is a requirement that proceedings be brought there, with a position on whether they were.
16. **Five inputs are asked in seats and never read by layer 1** (they are documented here and not removed):
    `how the fine relates to the measure` (Art 83(2) first sentence: "in addition to, or instead of ... depending on the circumstances of each individual case"; asked so that a caller says which; both answers give `JUST TRUE`, F83-7);
    `where the complaint is lodged` (Art 77(1): "in particular in the Member State of ..."; asked because the text names the places; the answer does not change the result, F77-1);
    `the purpose of the rules` (Art 88(1): "in particular for the purposes of ..."; asked for the same reason; the answer does not change the result, F88-2);
    `Article 83 makes the infringement subject to administrative fines` (Art 84(1): "in particular for infringements which are not subject to administrative fines pursuant to Article 83"; the answer does not change the result, F84-1; the seat asks it of a data subject, which is a question of law, and "not sure" gives the same result as any other answer);
    `the measures are in place in order to ensure respect for the principle of data minimisation` (Art 89(1) second sentence: "in particular in order to ensure respect for the principle of data minimisation"; the answer does not change the result, F89-3, and the combined `Art 89(1) the processing is in accordance with Article 89(1)` passes it on without reading it).
17. **The lead's independent tests named questions that fix rounds 1 and 2 changed.** After fix round 1 `tests-independent-p9.l4` called the controller's Art 83(8) and Art 89(1) first-sentence questions with the old inputs, and called `Art 91(2) the church or religious association is subject to ...` with two inputs; after fix round 2 it called the controller's Art 89(1) second-sentence question by its old name and `Art 84(1) such penalties ...` with four inputs. Each of these calls has a compile error until it is re-pointed; the lead re-pointed all five (arity and called function only, expected values unchanged) and the file now runs with 167 satisfied and 0 failed on both builds.
18. **Two counts were wrong and are corrected.** The seat inputs were 357, not 356 as the first version said (it counted every line that contains `@desc`, and four header comments do); and the mutation counts were doubled (Finding 4).
    The 357 itself went stale: it was 362 after fix round 2, 440 after fix round 3 and is 445 after the re-check round (`python3 -I notes/count-all.py`, the line `seat inputs`), because fix round 3 added 15 seat questions and three inputs to each of the amount questions.
19. **The certification body's cases (fix round 1, B12).** The lead asked for a case at the turnover where 2 % equals EUR 10 000 000 and one case "outside Arts 42 and 43".
    Each of the three questions now has the turnovers 400 000 000, 500 000 000 and 600 000 000 EUR, with the expected values 10 000 000 (the euro sum is the higher), 10 000 000 (2 % is exactly the euro sum) and 12 000 000 (2 % is higher), worked out from "whichever is higher" in Art 83(4); the Art 41(4) question is the one that is outside Arts 42 and 43, and the seat has no question on any other provision.
    If a question on another provision is wanted, the choice `Art 83(4) to (6) infringed provision` is the way and the lead should say so.

## Blind review of 2026-12-22 and fix round 3

A reviewer who had not seen the notes read the consolidated text, drew 12 seat questions at random and put each to the deposit (`p9/review-blind/HANDBACK-gdpr-p9-blind.md`, outside this folder).
It found four wrong answers, all in the seat layer, four wrong or missing claims in these notes and two style points.
I checked each against the Regulation's words before changing anything.
Every finding stands; none is rejected.
Decisions that are new are "decided by Claude 2026-12-22, pending Meng's review".

| # | Finding (the reviewer's) | Disposition | What changed | Test, expected value from the text |
| --- | --- | --- | --- | --- |
| 1 | The Art 82(2) seat questions say "yes, you are liable" to a body that has proved its exemption | stands (Art 82(3): "shall be exempt from liability under paragraph 2 if it proves") | the Art 82(2) questions end "before any exemption under paragraph 3"; five new questions call `Art 82(2) and (3) the controller or processor is liable under paragraph 2 and is not exempt under paragraph 3` (the data subject's for a controller and for a processor, the controller's for itself and for its processor, the processor's for itself) | each new question has a case where the exemption is proved and the answer is `JUST FALSE` ("shall be exempt"), and one where it is not proved and the answer is `JUST TRUE` (Art 82(2) "shall be liable", Art 82(3) "if it proves") |
| 2 | A public authority is told it can be fined up to EUR 20 000 000 | stands (Art 83(7): "whether and to what extent"; fork F83-5 already took `NOTHING` unless the Member State's rules allow the fine) | the amount questions (Art 83(3) cap, Art 83(4) and (5), Art 83(4)(b), Art 83(4)(c)) take the three facts of the Art 83(7) question; a seat helper answers the amount only for a body that is not public or where the Art 83(7) question answers `JUST TRUE`, and `NOTHING` otherwise; the F83-5 entry says so | a municipality that infringes Article 6: no Member State rules gives `NOTHING`; rules that allow the fine give `JUST 20 000 000` (Art 83(5): up to EUR 20 000 000); rules that do not allow it give `NOTHING` |
| 3 | The data subject's Art 82(4) question says "each" and covers a body that is not responsible | stands (Art 82(4): "where they are, under paragraphs 2 and 3, responsible"; Art 82(2): a processor is liable "only where" it has not complied or has acted outside the instructions) | the question and the input are about "this controller or processor"; the layer-1 name keeps the text's "each" (it quotes the text), with a comment | a processor that met its obligations and followed the instructions, with a controller also involved, answers `JUST FALSE` (paragraph 4 does not apply) |
| 4 | A controller that has infringed nothing is told that a fine may be imposed in addition to a measure | stands (Art 83(2) first sentence presupposes the fine; what is subject to a fine is in paragraphs 4 to 6) | the controller's and the processor's questions begin "where an administrative fine is to be imposed on me, may it be imposed ..."; fork F83-7 records it | none: a wording fix, and the answers are unchanged, so no assertion can tell it from the old text; I read the new wording against the sentence (src:975) |
| 5 | Three statements in these notes are out of date, and the binary is named 1.6.112 throughout | stands | Findings 1 and 18 and the method paragraph corrected; every count re-measured (the next section); a dated line for 1.7.119; `verify-numbers.py` now fails if any of the three stale sentences comes back (`absent` checks at its end) | `notes/verify-numbers.py` prints `MISMATCHES: 0` after the changes; before them it printed 0 as well, which is why it did not catch these (it checked the count the notes quote, not every sentence that quotes one) |
| 6 | The processor's seat leaves out questions the text gives a processor, and the notes do not say why | stands | the processor's seat gains 10 questions (78(1), 79(2), 82(6), 83(1), 83(7), 83(8) two, 83(9) three); the Seats section states why the others are not asked, and the open question for the lead is added | the processor's cases of the added questions are the controller's cases with the same expected values, and each is in a mirror group with the controller's |
| 7 | An unnamed provision counts as EUR 0 in the Art 83(3) cap, and no fork says so | stands | fork F83-3 states both readings; a seat case documents reading A | Article 32 with Article 10, not an undertaking: `JUST 10 000 000` under reading A (paragraphs 4 to 6 specify no amount for Article 10) |
| 8 | A sole controller is told "no" on the entire damage, and the coverage row names no fork | stands | new fork F82-3; the coverage row for Art 82(4) names it; the question's description and "Reading a result" say that a no means paragraph 4 does not apply | one body involved, this one responsible: `JUST FALSE` ("Where more than one controller or processor ... are involved") |
| 9 | The share in Art 82(5) can be typed as a percentage | stands | the description says "Give a number from 0 to 1, for example 0.7 for 70 per cent"; `Art 82(5) the part of the compensation corresponding to the body's part of responsibility` answers `NOTHING` for a share below 0 or above 1 | share 70, 1.01 and -0.5 each give `NOTHING` (a part of the compensation cannot exceed the whole); share 1 gives the whole sum paid (`JUST 1000` for a payment of 1000) |
| 10 | Four scripts hold the author's absolute paths | stands | `check-kinds.py` and `expand-quotes.py` take the consolidated text as `--raw <path>` after the flag; `mutate.py` and `trace-view.py` take the l4 command from the environment variable `L4` (`trace-view.py` also from `--l4`); no file of this folder names a path of the machine that built it (the grep is in the hand-back) | none: the scripts were run with the new arguments |

Counts and the commands that gave them are in "Counts and how each was measured" below.
Layer 1 changed in one place only: the bound on the share in `Art 82(5) the part of the compensation corresponding to the body's part of responsibility` (3 new assertions in `P9-tests-art-82.l4`), with a one-line comment above `Art 82(4)` for finding 3.
The wrapper functions of the Art 83 amounts for a public authority are in the seat files, not in layer 1: a caller outside P9 that reads the layer-1 amount functions for a public authority gets the paragraphs' ceiling and must read `Art 83(7) an administrative fine may be imposed on the public authority or body` too (PLAN-P9.md, Traps).
`tests-independent-p9.l4` (the lead's file) was re-pointed in arity and called function only; no expected value was touched (below).

**Counts and how each was measured** (every figure below was measured on 2026-12-22 on the folder as it stood after fix round 3).
| figure | value on 2026-12-22 | command that gave it (run in this folder) |
| --- | --- | --- |
| seat questions, per seat and in all | 45, 56, 26, 3; 130 | `python3 -I notes/count-all.py` (lines `seat ... questions`, `seat questions total`); `@export` lines of each `P9-seat-*.l4` |
| seat cases, per seat | 185, 228, 113, 24 (550) | the same script; the `satisfied` column of the four `P9-cases-seat-*.l4` rows of `check.sh` |
| mirror assertions and groups | 278 in 47 | the same script; the row `P9-cases-mirror.l4` of `check.sh` |
| seat inputs | 445 | the same script, line `seat inputs`: a `GIVEN` line with `IS A` or `IS AN` and `@desc` in a seat file |
| assertions in the 17 test files | 560 | the same script (`#ASSERT in test files`); the 17 `P9-tests-art-*.l4` rows of `check.sh` |
| traces | 78 (1 in a layer-1 module, 77 in test files): 51 `FULFILLED`, 19 standing, 8 `BREACH` | the same script; `python3 -I notes/trace-view.py P9-art-77.l4 P9-tests-art-*.l4` (with `L4` set) read against the `-- expected` comments |
| `check.sh` total | 51 modules, 1877 satisfied, 9 failed, 0 refused | `check.sh`, three builds (above) |
| `tests-independent-p9.l4` and `-open.l4` | 167 satisfied; 9 failed by design | the two rows of `check.sh` |
| tags in layer 1 | 75 `-- FALSE-kind`, 114 `-- NOTHING-kind` (189); `undefined term` 4 | the same script (`FALSE-kind tags`, `NOTHING-kind by kind`) |
| tagged comments and quoted pieces, layer 1 and seat files | 197 and 254, 0 not verbatim | `python3 -I notes/check-kinds.py --raw RAW P9-art-*.l4 P9-seat-*.l4` |
| source lines, locators | P9 files: 152 `src:` lines, 108 runs, 108 locators, 0 problems; every `.l4` file of the folder: 201, 143, 143, 0 | `python3 -I srcrefs.py check --refs RAW P9-*.l4` and `check --strict RAW P9-*.l4`; the same with `*.l4` |
| decision functions, regulative rules | 85; 23 (4 with `WITHIN`, 3 `MAY`, 20 `MUST`) | the same script |
| coverage rows | 113: 53 encoded, 43 fork, 17 inert | `python3 -I notes/gen-notes.py` (prints it); the coverage table in this file |
| forks | 48 | the same; the fork register in this file |
| split sites | 30 of kind (i) and 10 of kind (ii) (one function of both: 39 functions) | `python3 -I notes/count-sites.py` |
| marginal-reading branches | rule (a) 32 branches in 26 functions, rule (b) 84 in 61 | `python3 -I notes/gen-marginal.py` |

`notes/split-tables.md` and `notes/marginal-tables.md` came out of the fix round byte-identical to their November versions, as the two counters above show on a copy of the folder (a copy, because both counters rewrite their table; they now take `--no-write`).
`RAW` is the consolidated text (`../../../inputs/eu-gdpr-2016-679-consolidated-20160504.txt` in the sandbox).
The counts of the November version of this file (557 test assertions, 448 seat cases, 201 mirror assertions, 113 questions, 362 inputs, 1695 satisfied) are the ones that fix round 3 and the re-check round changed; the differences are 3 new share-bound assertions in `P9-tests-art-82.l4`, 102 seat cases, 77 mirror assertions, 17 questions, 83 inputs and 182 satisfied (1877 against 1695), each the sum of the changes described above (the figures after fix round 3 alone were 1865 satisfied, 544 seat cases, 272 mirror assertions, 128 questions and 440 inputs).

### Re-check of 2026-12-22 and the round after it

A second reviewer re-ran the ten findings against the fixed deposit (`p9/review-blind/HANDBACK-gdpr-p9-recheck.md`, outside this folder).
It found all ten resolved and no new wrong answer; the verdict was "ready for a pull request" once the cache files are dropped, with four small points, all of which stand.
Decisions that are new are "decided by Claude 2026-12-22, pending Meng's review".

| point | what it said | disposition | what changed |
| --- | --- | --- | --- |
| A | the amount questions do not say that a Member State may set a lower limit for public bodies; only fork F83-5 did | stands (Art 83(7): "whether and to what extent") | the bracketed sentence of every amount question (Art 83(3), 83(4) and (5), 83(4)(b), 83(4)(c); the seats that ask them) now says that the rules of the Member State in which the body is established decide whether the fine may be imposed, and that they may set a lower limit than the amount given, which is not asked; no answer changed |
| B | the reason for leaving 78(3) out of the processor's seat no longer holds, because 78(1) is asked in it | stands | the processor's seat asks 78(3) and 78(4), with the controller's wording and the same cases (assumed, not ruled: 78(4) was added beside 78(3) because both govern the proceedings that 78(1) gives a processor); the reason for the Articles still left out is corrected under Seats (78(2) is a data subject's right where a complaint is not handled) |
| C | "that Member State" in the amount questions refers to nothing | stands | the descriptions of the three Art 83(7) inputs name the State (the one in which the body is established); the input names are the layer-1 names, which quote the text, and are unchanged, so no call and no answer changed |
| D | the layer-1 limit is recorded in PLAN-P9.md and here but not in `P9-art-83b.l4`, the file an importer opens | stands | one comment line in the header of `P9-art-83b.l4`, naming the two functions, the seat helper that reads Art 83(7), and where the limit is recorded |

Tests: the cases that cover the processor's two new questions are the cases of the shared relations, whose expected values come from Art 78(3) ("shall be brought before the courts of the Member State where the supervisory authority is established": a court of another Member State gives `JUST FALSE`) and Art 78(4) ("the supervisory authority shall forward that opinion or decision to the court": forwarded `the duty arises and is met`, not forwarded `the duty arises and is not met`, no Board opinion `the duty does not arise`), each in a mirror group with the data subject's and the controller's seats.
Points A and C change only words, so no assertion can tell them from the old words.
The same words occur once more outside the amount questions: the Art 80(2) questions of the controller's and the data subject's seats say "in that Member State" in an input description (`the complaint is lodged in that Member State`), after "the Member State has provided that the body has that right"; I did not change them (not in the re-check's points) and list them for the lead.

## Independent test pass and adversarial review

Written by the lead of the P9 pass, 2026-11-26.
The builder did not write this section; the builder's own findings are under Findings.

**The independent test pass.**
A fresh Sonnet test author read the consolidated text for Arts 77 to 91 (lines 941-1037), the Guide, the brief's seat and FALSE/NOTHING sections and PLAN-P1.md section 6, and wrote 186 questions with the expected answer and the quoted words of each (`notes/independent-answers-frozen.md`, copied aside before it opened any deposit file; every quoted piece was checked as a verbatim substring of the text by a script).
It then read the seat modules for names and types, although it also saw the helper definitions and the one-line `DECIDE` bodies of the subject seat (lines 35-234; `notes/independent-author-report.md`, item 2), and later (phase 3) the layer-1 signatures for the questions no seat asks, and wrote `tests-independent-p9.l4` and `tests-independent-p9-open.l4`; it was instructed not to open a test file, a case file, the notes or a plan of this encoding, and its own account of the files it opened is in `notes/independent-author-report.md`.
176 of the 186 questions were asserted; 10 could not be (no seat or layer-1 function returns a period, an amount of compensation, a limit that the text does not state, or a fact the functions take as a plain input).
Of the 176 assertions, 10 differed from the encoding on the first run (nine on the first run of phase 2, a tenth on phase 3), and the lead triaged each against the text:

| frozen question | provision | verdict | reason | fork |
| --- | --- | --- | --- | --- |
| Q4 | Art 77(1) | open | "in particular" and an authority of a Member State the text does not name: the author read `NOTHING`, the encoding `JUST TRUE` | F77-1 |
| Q7 | Art 77(2) | open | an authority silent after six weeks: the author read `NOTHING` (no period), the encoding `the duty arises and is not met` (split site (i)) | F77-3 |
| Q17 | Art 78(3) | open | a court of another Member State: the author read `NOTHING` (no "only"), the encoding `JUST FALSE` | F78-4 |
| Q28 | Art 79(2) | open | a court in neither place the text names: same | F78-4 |
| Q42 | Art 81(3) | author's error | the author froze `no` because of the "if"; the Guide's grant ruling (limit 1) answers `NOTHING` for a "may" whose "if" gate failed, and the Guide governs; corrected in the file with a visible comment | none |
| Q63 | Art 82(5) | open | a claim back from a processor that complied: the author read `JUST FALSE` (Art 82(2) "only where"), the encoding `NOTHING` | F82-2 |
| Q79 | Art 83(2)(i) | open | a matter that does not apply: the author read `the duty does not arise`, the encoding `the duty arises and is met` (empty list) | F83-11 |
| Q128 | Art 83(9) | open | a Member State whose legal system provides for fines and that adopted nothing: the author read `the duty does not arise`, the encoding `NOTHING` | F83-12 |
| Q148 | Art 87 | open | "In that case" with no conditions set: the author read `JUST FALSE`, the encoding `NOTHING` | F87-2 |
| Q168 | Art 89(2) | open | "in so far as ... likely to render impossible or seriously impair": the author read `JUST FALSE`, the encoding `NOTHING` | F89-4 |

The author's own opinion afterwards (`notes/independent-author-report.md`, item 6): Q7 and Q79 are probable encoder defects, Q128 an arguable one, Q4 is its own weaker answer, and the rest are open readings (it also notes that it read the whole of the brief and not only the sections it was told to read, and that it opened no test file, case file, note or plan of this encoding).
The lead's triage keeps Q7, Q79 and Q128 as open readings, because the text licenses both readings of each and the encoding takes one and records the other in a fork; a lawyer should decide the three.

So: 10 differences; encoder's errors found by the independent author: 0; author's error: 1 (Q42, corrected); open readings: 9, each asserted on the author's reading in `tests-independent-p9-open.l4` (9 assertions that fail by design; `check.sh` lists the file in `expected_failed` with 9) and each registered as a fork "assumed, not ruled" with the other reading and its licensing words.
`tests-independent-p9.l4` holds the other 167 assertions; all 167 were satisfied on the main build 1.6.112 and on the unstable build on 2026-11-26 and are satisfied on main 1.7.119, the unstable prerelease of 2026-12-18 and the unmerged next unstable on 2026-12-22 (after the re-pointing below).
Three assertions of it (Q121, Q160, Q184) were re-pointed by the lead after fix round 1 and two (Q131, Q161) after fix round 2, in the arity and the called function only; their frozen expected value (`JUST TRUE`, "yes, the text requires it") is unchanged, and the author's reading agreed with the refuter's findings R1 to R3 below before any fix.
After fix round 3 (2026-12-22) the builder re-pointed 45 further lines of `tests-independent-p9.l4`, in the called question's name and arity only and with every expected value untouched, because the blind review's fixes renamed and widened questions it calls: 10 calls changed name (the 82(2) controller and processor questions now end "before any exemption under paragraph 3", the data subject's 82(4) question says "this controller or processor", the controller's 83(2) first-sentence question begins "where an administrative fine is to be imposed on me") and 35 calls of the amount questions (Art 83(3), 83(4) and (5), 83(4)(b), 83(4)(c)) gained the three new inputs of the Art 83(7) question as `FALSE FALSE FALSE`, which says that the infringer is not a public authority or body and so leaves each answer as the file expected it.
The file is the lead's; the lead should read the 45 lines (`diff` against the November copy shows exactly them) and say whether it wants the file changed that way.
Questions not asserted: Q10, Q23, Q47, Q56, Q66, Q82, Q127, Q130, Q138 and Q141 (each with its reason in `notes/independent-answers-unmapped.md`).

**The adversarial review.**
An Opus refuter, given the text, the brief, the Guide, the plans and the deposit, drew ten seat questions at random (seed 77), answered each from the text before opening the encoding, and reported 19 findings: 4 errors, 8 doubts, 7 nits (`notes/refuter-findings.md`).
The lead checked each against the text and the code before routing it.
The four errors were all valid and are fixed: R1, R2 and R3 (Art 83(8), Art 91(2) and Art 89(1) first sentence: a status the text confers was answered as a compliance fact, `JUST FALSE` when an input said the safeguard or supervision was absent) and R4 (the processor seat's question on Art 82(1) said "from me" but its body is the provision's "from the controller or processor").
The fix is a status function (`JUST TRUE` where the gate holds, `NOTHING` outside it, no pass-through input) and a position function (a `Duty outcome`) for each, with seat questions for both.
At the end of fix round 1 the builder reported three more functions of the same shape (Art 83(9) second sentence, Art 84(1) second sentence, Art 89(1) second sentence) that it had not changed because the lead had not listed them; the lead had them fixed the same way in round 2, and the builder's audit of all 85 decision functions found no others.
After round 2 the lead (not the builder) renamed the three status functions "... are required to be ..." and "... are required to ensure ..." so that the name does not claim that the fines, penalties or measures meet the requirement; the builder's report `builder-fixround-2.md` still carries the old names.
Two closest calls were left as they are and recorded (Art 87 second sentence; the forum rules of Arts 78(3), 79(2), 82(6)); they are under Open questions.
Of the eight doubts, six became forks, marginal readings or notes (R5 as F83-9, R6 as F83-10, R7 as F77-3, R9 as F83-6, R10 in the marginal readings, R11 in F78-3), R8 became a paragraph in PLAN-P9.md 4.1, and R12 was left (a flag only).
Of the seven nits, six were done (R13 to R17, R19) and R18 was left (an impossible date order the text does not speak to).
Outside P9, for the lead of the merge: PLAN-K2.md line 134 names Art 83 (P9) as a caller of `Art 4(18)` and `Art 4(19)`; P9 calls neither, for the reason in Finding 6, so it is PLAN-K2's row that needs changing.

## Open questions

- Is a public authority, an agency or another body a "legal person" for Art 78(1)? (F78-3: `NOTHING` taken.)
- Is the turnover for an undertaking that belongs to a group the group's (recital 150) or its own? The encoding asks the caller to state the turnover (F83-4).
- Does "gravest infringement" in Art 83(3) mean the greatest maximum or the highest tier? (F83-3.)
- Is Art 82(5) a claim with a duty of the others, or the paying body's permission? (F82-1.)
- The Guide's periods ruling (b) and its grant ruling (limit 3) pull in opposite directions at the seven "may ... where" sites of split (ii); the answer taken is `JUST FALSE` at each, and the other reading is `NOTHING`.
  A lawyer should decide the seven together.
- Does a late notification meet the duty of Arts 83(9), 84(2), 88(3), 90(2) "by 25 May 2018"? (F83-6: not met.)
- May the lead keep the certification and monitoring body's seat, and the seat questions about courts' powers (Findings 11 and 12)?
- Is Art 87 second sentence ("shall be used only under appropriate safeguards") a requirement whose compliance is a position, split like Art 89(1), or a restriction whose "only" is the text's own no, as the encoding takes it (Finding 15)?
- Are the forum rules of Arts 78(3), 79(2) and 82(6) classifications of a court (taken), or requirements with a position on whether proceedings were brought there (Finding 15)?
- Does "In any event" in Art 83(9) lift the paragraph's gate, so that the fines of a Member State whose legal system provides for administrative fines are also required to be effective, proportionate and dissuasive here? (F83-13: the gate kept, `NOTHING` taken.)
- Does a Member State whose legal system provides for administrative fines owe the Art 83(9) notice (`NOTHING` taken) or is its duty absent (`the duty does not arise`)? (F83-12.)
- (Fix round 3, 2026-12-22.) Is a sole body told `JUST FALSE` on Art 82(4) (taken: the "where" gate, periods ruling (b); a no says that paragraph 4 does not apply) or `NOTHING`? (F82-3.)
- (Fix round 3.) Does an unnamed provision count as no amount in the Art 83(3) cap (taken) or can it be the gravest, so that there is no cap? (F83-3, finding 7 of the blind review.)
- (Fix round 3.) For a public authority or body, should the amount questions answer `NOTHING` unless the Member State's rules allow a fine (taken, as Art 83(7) answers), or the ceiling of paragraphs 4 to 6 unless the Member State exempts the body? (F83-5.)
- (Fix round 3 and the re-check round.) Should the processor's seat also ask Arts 77(1), 78(2), 79(1), 80, 81, 85 to 89 and 91, which are written for a data subject, a body that acts for one, courts or a Member State (not asked, with the reasons under Seats), or only Arts 82 and 83 as the brief scopes it? Twelve questions beyond the brief's scope were added (ten for finding 6 of the blind review, 78(3) and 78(4) for point B of the re-check).
- Should the Art 83(4) to (6) seam be the one choice of this encoding or one input per answering function as PLAN-P1.md 4.2 says? The per-function inputs are closer to the plan; the one choice is easier to wire and loses nothing the text says.

## Provenance of the other files

`PLAN-P9.md`: what other parts read (seams, names, traps).
`notes/P9-PROGRESS.md`: the disk memory kept during the work.
`notes/*.py`: the scripts named under Findings 9 and the counters named at the head of this file; `notes/counts.txt`, `notes/check-output.txt`, `notes/trace-output.txt`, `notes/rules-table.md`, `notes/split-tables.md`, `notes/marginal-tables.md`, `notes/plan-tables.md` are their outputs, kept as the record of the numbers above.
`notes/coverage-rows.py`, `notes/forks-rows.py`, `notes/jural-rows.py` hold the rows of the coverage table, the fork register and the Hohfeld table; `notes/notes-1.md` and `notes/notes-3.md` hold the prose; `notes/gen-notes.py` assembles this file from them and from the generated tables; `notes/plan-part-a.md`, `notes/plan-part-b.md` and `notes/plan-tables.md` assemble `PLAN-P9.md`; `notes/verify-numbers.py` recounts from the files every figure these two documents quote and fails if the text does not contain it (0 mismatches on the day P9 stopped).
