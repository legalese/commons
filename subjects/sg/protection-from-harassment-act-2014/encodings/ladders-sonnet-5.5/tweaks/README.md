# Six small edits to one decision, each drawn before and after

Status: draft.
No lawyer has read anything here.
It describes what the Act says and takes no view on whether the Act is good policy.
Choices that are the writer's own are marked "decided by Claude 2026-12-01, pending Meng's review".

The decision is `May the court make a protection order against the respondent under section 12(2)?` from `../pha-s12-2.l4` (section 12(1), (2), (2A) and (9) of the Protection from Harassment Act 2014).
There are six pairs: t1 to t5 are the five the brief asked for, and t6 was added at the lead's request in place of what t4 could not show.
Each pair is a `before` folder (the row's own module and tests, unchanged) and an `after` folder (one small edit), each with its own picture page.
Nothing in `..` is changed by these files.

## Read this first

- t4 is a recorded negative result, and a fact the skill should state: grouping a nested OR inside a chain of the same connective with no NOT draws a byte-identical picture.
  It does not deliver the brief's kind "picture shape only", and it fits none of the brief's three classes (wording, shape, answer).
  It is kept exactly as measured; t6 is the pair that shows an edit changing only the shape.
- t2 is not a literal AND-to-OR flip.
  No fork in the register is a pure connective flip: F-PHA-01, 03, 04, 08, 09 and 11 add or drop one leaf, F-PHA-06 replaces a leaf by a group of eight, and F-PHA-07 changes nesting inside section 4.
  t2 is the nearest thing to an AND/OR flip that the fork register offers: an OR group gains an AND branch (reading B of F-PHA-12).
- The kit's browser check was run on the before and after pages of t2 and t5 (the widest pictures) at width 390, and every value of its verdict is true; it was not run on the pages of t1, t3, t4 and t6 (see the end).

## Why this decision

It has 7 leaves, inside the 6 to 9 the brief asked for.
Four forks of the register in `../NOTES.md` touch it: F-PHA-02 (does a defence answer "has contravened"), F-PHA-04 (is the victim's application a condition), F-PHA-10 (section 6 and its knowledge condition) and F-PHA-12 (what "that contravention" refers to when the first limb rests on hurt alone).
Section 3 has one fork that touches its formula (F-PHA-01) and section 11A has one (F-PHA-03), so neither can supply two answer-changing edits from the register.
Section 12(2) supplies two (F-PHA-12, F-PHA-02), a wording that differs from the Act's (section 12(2A)(b)), and a block of limbs that the Act groups itself (section 12(2A)).

## The six pairs

| n | kind | reason | fork-register entry | what changes | the test that shows it | before | after |
| --- | --- | --- | --- | --- | --- | --- | --- |
| t1 | rename a leaf to the Act's exact words | the hurt limb of section 12(2A)(b) opens "the court is satisfied on the balance of probabilities that" (deposit lines 1409-1412) and the leaf dropped those words | none | the picture's wording only | all 14 assertions, with the same label renamed by script (14 lines), still pass | [module](t1/before/pha-s12-2.l4), [tests](t1/before/pha-s12-2-tests.l4), [page](t1/before/page/poha-s12-2-t1-before.html) | [module](t1/after/pha-s12-2.l4), [tests](t1/after/pha-s12-2-tests.l4), [page](t1/after/page/poha-s12-2-t1-after.html) |
| t2 | an OR group gains an AND branch (the nearest thing to an AND/OR flip the fork register offers) | reading B of fork F-PHA-12: where the first limb rests on hurt alone, "that contravention" has no referent, so only the likelihood of another contravention can be met | F-PHA-12, reading B | what the decision answers (one input row of 128) | [tests line 232](t2/after/pha-s12-2-tests.l4): hurt alone, likelihood of continuing only, answers FALSE after and TRUE before | [module](t2/before/pha-s12-2.l4), [tests](t2/before/pha-s12-2-tests.l4), [page](t2/before/page/poha-s12-2-t2-before.html) | [module](t2/after/pha-s12-2.l4), [tests](t2/after/pha-s12-2-tests.l4), [page](t2/after/page/poha-s12-2-t2-after.html) |
| t3 | add an exception as a NOT | reading B of fork F-PHA-02: "has contravened" means conduct for which there is no defence, so a defence the respondent proves answers a found contravention | F-PHA-02, reading B | what the decision answers (3 input rows of 256) | [tests line 243](t3/after/pha-s12-2-tests.l4): contravention found, defence proved, no conviction, no hurt, answers FALSE after and TRUE before | [module](t3/before/pha-s12-2.l4), [tests](t3/before/pha-s12-2-tests.l4), [page](t3/before/page/poha-s12-2-t3-before.html) | [module](t3/after/pha-s12-2.l4), [tests](t3/after/pha-s12-2-tests.l4), [page](t3/after/page/poha-s12-2-t3-after.html) |
| t4 | move two conditions into a group | the Act groups the conviction limb and the hurt limb in their own subsection (2A) | none | none of the three: the drawing is identical (a recorded negative result) | all 14 assertions unchanged, and 128 of 128 input rows agree | [module](t4/before/pha-s12-2.l4), [tests](t4/before/pha-s12-2-tests.l4), [page](t4/before/page/poha-s12-2-t4-before.html) | [module](t4/after/pha-s12-2.l4), [tests](t4/after/pha-s12-2-tests.l4), [page](t4/after/page/poha-s12-2-t4-after.html) |
| t5 | split into two named decisions, the second calling the first | section 12(2)(a) with subsection (2A) is one question in the Act: has the contravention been found or deemed | none | the picture's shape only | all 14 assertions unchanged, and 128 of 128 input rows agree | [module](t5/before/pha-s12-2.l4), [tests](t5/before/pha-s12-2-tests.l4), [page](t5/before/page/poha-s12-2-t5-before.html) | [module](t5/after/pha-s12-2.l4), [tests](t5/after/pha-s12-2-tests.l4), [page](t5/after/page/poha-s12-2-t5-after.html) |
| t6 | move a group: write (K OR N) before (C OR V OR H) | only to show that the order of groups can be edited; the Act prints paragraph (a) before paragraph (b), so this is not a reading of the Act | none | the picture's shape only (the drawing changes, the size does not) | all 14 assertions unchanged, and 128 of 128 input rows agree | [module](t6/before/pha-s12-2.l4), [tests](t6/before/pha-s12-2-tests.l4), [page](t6/before/page/poha-s12-2-t6-before.html) | [module](t6/after/pha-s12-2.l4), [tests](t6/after/pha-s12-2-tests.l4), [page](t6/after/page/poha-s12-2-t6-after.html) |

The tests of t4, t5 and t6 are the same file before and after.
Only t2 and t3 change what the decision answers.

## What each edit is

Inputs are written A (the applicant is the victim), J (just and equitable), C (the respondent has contravened), V (convicted), H (hurt), K (likely to continue that contravention), N (likely to commit another).
The formula before is A AND J AND (C OR V OR H) AND (K OR N).

### t1: rename (changes only the picture's wording)

The hurt leaf becomes `the court is satisfied on the balance of probabilities that the respondent has voluntarily caused hurt (within the meaning given by section 321 of the Penal Code 1871) to the victim`, which is the Act's own text of section 12(2A)(b) with its closing full stop left off.
The module changes in the `GIVEN` line and the formula line (4 lines added with the comment, 2 removed); the tests change in the 14 lines that name the leaf, by one string replacement.
The picture has the same shape; its width goes from 4496 to 4966 pixels because the label is longer.
Why the edit: the supplied fact is the court's own finding (the module's header says so), and the Act's words say whose finding.

### t2: an OR group gains an AND branch (changes what the decision answers)

Before: `AND (K OR N)`.
After: `AND ((K AND (C OR V)) OR N)`.
The likelihood of continuing "that contravention" counts only where a contravention was found or the respondent was convicted, because only then does "that contravention" refer to something.
Where the first limb rests on hurt alone, only the likelihood of another contravention can count.
The test that tells the readings apart is at [line 232](t2/after/pha-s12-2-tests.l4): A, J, H and K true; C, V and N false.
The answer is TRUE before (reading A) and FALSE after (reading B).
Two control assertions follow it and answer the same in both readings: a contravention found and hurt together, and a conviction alone, each with only K true.
The 14 assertions of the row all pass after the edit, because the row's hurt-only test (the one for section 12(2A)(b)) supplies N and not K, which is what the register says ("so that its answer does not depend on the reading").
The edit puts C and V twice on the rung, so the picture has two repeated boxes (9 boxes for 7 inputs) and is 5122 pixels wide.
Register line an editor would add, proposed and not landed: "F-PHA-12: reading B taken for `s12-2`, decided by Claude 2026-12-01, pending Meng's review."
The register says today that F-PHA-12 "touches no formula" and that the decision "takes neither reading in its shape"; both sentences would change with this edit.
The formalisation of "has a referent" as "C or V" is the writer's own (decided by Claude 2026-12-01, pending Meng's review); the Act does not say which findings give "that contravention" a referent.

### t3: add an exception as a NOT (changes what the decision answers)

Before: `(C OR V OR H)`.
After: `((C AND NOT D) OR V OR H)`, with a new input D, `the respondent proves a defence provided by section 3(3), 4(3), 5(3), 6(4) or 7(7)`.
Those five subsections are the defences of Part 2 (deposit lines 451-454, 534-543, 643-653, 751 and 973-974).
The NOT sits on C alone, because a conviction (section 12(2A)(a)) and a finding of hurt (section 12(2A)(b)) deem the first limb met whatever the defences were (decided by Claude 2026-12-01, pending Meng's review).
The test that tells the readings apart is at [line 243](t3/after/pha-s12-2-tests.l4): A, J, C, D and K true; V, H and N false.
The answer is TRUE before (reading A, where D does not exist) and FALSE after.
Two control assertions follow it: the defence proved with a conviction, and the defence proved with hurt; each answers TRUE.
Every one of the 14 older assertions now also supplies D as FALSE (added by script), and all 14 pass.
The picture shows two boxes in series, C and then D with the word NOT above its box, as one branch of the OR (read in the SVG); it is 4933 by 335 pixels, one row taller.
Register line an editor would add, proposed and not landed: "F-PHA-02: reading B taken for `s12-2`, decided by Claude 2026-12-01, pending Meng's review."
The register's heading for F-PHA-02 says "inside one input of `s12-2`"; after this edit it would say that the fork touches the formula by one leaf.
The wording of D is the writer's own.

### t4: move two conditions into a group (the picture does not change)

Before: `(C OR V OR H)`.
After: `(C OR (V OR H))`, which follows subsection (2A): its two limbs, a conviction and hurt, deem the first limb of subsection (2)(a) met.
The module and the pictures were compared: the ladder JSON and the light SVG have the same sha256 before and after (`ladder 886b91a0149a`, `light svg 7c95b0585f2d`), and the size is 4496 by 311 in both.
The two pages differ only in the title and heading ("before" and "after"), the caption's last sentence and the recipe hash in the stamp line (read with a diff of the two HTML files).
So this edit changes only how the L4 reads, and nothing in the picture; it fits none of the brief's three classes.
Measured on 2026-12-01 with the kit's `draw` on this module: an OR inside an OR gives the same drawing as the flat OR, and so does an AND inside an AND (a `(A AND J)` group at the head of the chain; scratch run, not kept).
The drawing joins a group inside a group of the same connective.
A group changes the picture where it alternates the connective (an AND inside an OR, as in t2 and t3, or an OR inside an AND), and where it is a call to another rule (t5).
Whether a NOT placed over a group draws differently was not measured here.
A formula that uses each input once has no other grouping that gives the same answers, so a regrouping of such a formula without a NOT is a no-op; that is an argument from the shape of the formula and was not tried on another decision.
The pair that does change the shape with the same answers is t6.

### t6: move a group (changes only the picture's shape)

Before: `A AND J AND (C OR V OR H) AND (K OR N)`.
After: `A AND J AND (K OR N) AND (C OR V OR H)`.
The Act prints paragraph (a) before paragraph (b) of section 12(2), so this order is not how the Act reads; the swap is made only to show that the order of groups can be edited, and what it does to the picture (decided by Claude 2026-12-01, pending Meng's review).
The answers are the same for every input: the 14 assertions pass unchanged on both sides and 128 of 128 input rows agree.
The drawing changes (the ladder JSON and the light SVG differ, `ladder 199a1c23a213` and `light svg e2692b294738` against `886b91a0149a` and `7c95b0585f2d`), and the size stays 4496 by 311.
The two likelihood boxes now come first on the rung after A and J, and the three boxes for the first limb follow.
The two pages differ only in the title and heading, the caption's last sentence and the recipe hash in the stamp line (118 changed lines in a diff that splits the HTML at each tag, nearly all of them the two pictures).

### t5: split into two named decisions (changes only the picture's shape)

After the edit the module holds two decisions.
The first, `Is the court satisfied on the balance of probabilities that the respondent has contravened section 3, 4, 5, 6 or 7 in respect of the victim?`, is C OR V OR H (section 12(2)(a) with subsection (2A)).
The second is the original decision, with the same name and the same seven inputs, which calls the first: A AND J AND the first decision AND (K OR N).
The second answers what the original answered, for all 128 input rows; the first answers one limb of it.
The picture of the second shows the call as one box: the first decision's name, then the word OF, then its three inputs in full.
That one box is wide: the whole picture is 7141 pixels wide against 4496 before, and 245 high.
The first decision is drawn as its own picture, 1249 by 311.
The page for t5/after lists both decisions; `decisions.json` there has two entries, the only pair with more than one.
The module imports nothing: the helper sits in the same file.

## Numbers

All counts are from `../check.sh` run on the folder of each side, with the installed development `l4` and the main build; the two main builds read were 98 (1.6.98, 7689b0d, 2026-10-19) and the newest at the time, 112 (1.6.112, e4f4bf3, 2026-11-18).
For every side the dev build, build 98 and build 112 gave the same four counts, and 0 errors, 0 failed and 0 refused.

| pair | assertions satisfied before | assertions satisfied after | picture before | picture after |
| --- | --- | --- | --- | --- |
| t1 | 14 | 14 | 4496x311 | 4966x311 |
| t2 | 14 | 17 | 4496x311 | 5122x311 |
| t3 | 14 | 17 | 4496x311 | 4933x335 |
| t4 | 14 | 14 | 4496x311 | 4496x311, identical drawing |
| t5 | 14 | 14 | 4496x311 | 7141x245, and the first decision 1249x311 |
| t6 | 14 | 14 | 4496x311 | 4496x311, different drawing |

`list` shows the decision in every module (one name for each side, two for t5/after).
Two runs show that the new assertions are what tells the readings apart (checked in a scratch folder, not kept):

- t2: the after tests run on the before module give 16 satisfied and 1 failed (the hurt-only assertion).
- t3: the after tests run on the after module with the `AND NOT D` removed from the formula give 16 satisfied and 1 failed.

`truth-table.py` writes every input row of each after module as an assertion and runs it (128 rows for t1, t2, t4, t5 and t6; 256 for t3, which has the extra input).
On every row the language answers what a hand-written mirror of the formula says; the mirror agrees with all 14 assertions of every before file and with all 14 or 17 of every after file.
The mirrors of before and after differ on 0 rows for t1, t4, t5 and t6, on 1 row for t2 (A J c v H K n) and on 3 rows for t3 (A J C v h k N D; A J C v h K n D; A J C v h K N D, where a capital letter is TRUE).
The same 128 rows were run on the unedited module and agree with the mirror.

## What was not done

The kit's browser check (`tools/browser-check.mjs`, headless Chrome with outside hosts blocked, at width 390, in a light and a dark scheme) was run on the before and after pages of t2 and t5, the widest pictures: 4 pages.
Every value of its verdict was true on all four: markers found, dark and light CSS paths work, no sideways page scroll at the width, one SVG visible per decision in each scheme, every wide picture has a scroll frame, banner visible in both, and no request beyond the file.
It was not run on the pages of t1, t3, t4 and t6, and a person has not looked at any of the pages.
Each of the twelve builds printed 35 `ok` receipt lines and no refusal; the receipts check what a page contains, not what it looks like.
The kit is `l4-ladder 0.2.1` and the pinned `l4` and `jl4-lsp` are prerelease `unstable-20261126-1be4053`, as for the row's own page (`../ladder/recipe.pinned.json`).
The pages were rebuilt on 2026-12-04 with the same copy of the kit as the row's own page, to reword the licence statement; the pictures in them did not change.
`list-output.txt` and `build-output.txt` in each `ladder/` folder are the kit's logs, written by a build and not committed, with the folder prefix of the machine replaced by `tweaks/`.
The edits touch no file outside `tweaks/`; `../NOTES.md`, the fork register and `../encoding.json` are not updated for t2 and t3, because the register lines above are proposals.
