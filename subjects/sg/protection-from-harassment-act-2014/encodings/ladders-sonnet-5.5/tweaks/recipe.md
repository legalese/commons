# How to reproduce one before-and-after pair

Status: draft.
No lawyer has read anything here.
Choices that are the writer's own are marked "decided by Claude 2026-12-01, pending Meng's review".

A pair is one edit to one key decision, drawn before and after.
Each step below is marked DETERMINISTIC (a script; the same bytes every time) or MODEL (a language model decides or writes).
Paths are given relative to the row folder (`ENC`, the folder that holds `pha-s12-2.l4` and `check.sh`); `SUBJ` is the subject folder that holds `registers/source-bundle/` and `SOURCE-LICENSE.md`.

## Environment

- `L4LADDER`: the picture kit's command, for example `node <kit folder>/bin/l4-ladder.mjs`.
- `L4_BIN`, `LSP_BIN`, `TAG`: the `l4`, the `jl4-lsp` and the prerelease tag to pin (optional; the kit has its own).
- `LOCK`: a wrapper that lets one `jl4-lsp` run at a time (optional on a machine that has only one job).
- `L4`: the `l4` that `check.sh` runs; `L4_MAIN_BUILD=98` pins the main build that `check.sh` compares with (leave it unset for the newest main).
- Node 24 or later for the kit.

## Steps for one pair (here t2, kind "answer")

1. MODEL: choose the key decision and the edit.
   The decision should be small (6 to 9 leaves) and, for an edit that changes the answer, have a fork in the register (`NOTES.md`, "Fork register") whose reading B can be written as a few lines of the formula.
   An edit of the wording or of the shape needs no fork; say so in the table ("none").
2. MODEL: copy the module and its tests into `tN/before/` unchanged and into `tN/after/`.
   Edit the module in `tN/after/` (the formula, a `GIVEN` for a new input, the `@desc` where the answer changes) and put a `-- tweak:` comment above the first quotation line that says what the edit is and, for a choice of yours, "decided by Claude <date>, pending Meng's review".
3. MODEL for the content, DETERMINISTIC for the plumbing: write the tests of the after side.
   - Wording edit: rename the label in the tests by one string replacement; no assertion changes.
   - Shape edit: the tests stay the same file.
   - Answer-changing edit: add (a) the assertion that tells the readings apart (the facts, the expected value, the Act's words sliced from the deposit as `-- src:` lines, never typed), and (b) controls that answer the same under both readings.
     If the edit adds an input, add it to every older assertion as FALSE by script.
   `make-pairs.py` is the record of all six of these edits as string replacements, and it slices the quotations; run it as `python3 -I tweaks/make-pairs.py ENC <OUT> SUBJ` to write every `tN/before` and `tN/after` (module, tests, `ladder/decisions.json`, and the copies of `build.sh` and `make-recipe.py`) and compare the result with the files in `tweaks/`.
4. DETERMINISTIC: run the tests on both sides and read the counts, not the exit code.
   `L4=<l4> L4_MAIN_BUILD=98 ENC/check.sh ENC/tweaks/t2/before`, the same for `after`, and again without `L4_MAIN_BUILD`.
   Read the table: errors, satisfied, failed, refused, then the same on the main build.
   Expect 0 errors, 0 failed and 0 refused on both sides.
5. DETERMINISTIC: show that the new assertion is what tells the readings apart.
   Run the after tests on the before module (t2: 16 satisfied and 1 failed), or on the after module with the new leaf taken out of the formula (t3: the same).
   This is done in a scratch folder with `check.sh <folder>`; nothing from it is kept.
6. DETERMINISTIC: `python3 -I tweaks/truth-table.py ENC/tweaks <scratch folder> ENC/check.sh` checks every input row (128, or 256 with a new input) against a hand-written mirror of the formula, counts the rows on which before and after differ, and runs every row of the after module in the language.
   The mirror is not the decision; the L4 tests are.
   If you edit the formula, edit the mirror in `truth-table.py` (the functions `base`, `t2`, `t3`) too.
7. MODEL: write `ladder/decisions.json` for each side.
   One decision: the tweaked one.
   The caption is the same on both sides except that the after caption ends with a sentence that says plainly what the edit changes ("changes only the picture's wording", "changes only the picture's shape" or "changes what the decision answers").
   Quotation lines are line ranges of the deposit; `make-recipe.py` slices them.
   For a split (t5) the after side lists the helper as a second decision.
8. DETERMINISTIC: build the pages.
   `L4LADDER="..." SUBJ_DIR=<SUBJ> tweaks/build-all.sh` (all pairs) or `... tweaks/build-all.sh t6` (named pairs), or for one side `cd tweaks/t2/after/ladder && SUBJ_DIR=<SUBJ> ./build.sh`.
   `build.sh` is the row's own, unchanged: it takes the folder above `ladder/` as the encoding folder, which is why the module and the tests sit in `tN/before/` and `tN/after/`.
   The page ends up in `tN/before/page/` and `tN/after/page/`; `stage/` is a work folder and is ignored.
   Every decision must show in `ladder/list-output.txt`; a module that does not type-check lists nothing.
9. DETERMINISTIC: compare the pictures.
   `python3 -I tweaks/picture-table.py tweaks` prints each side's size and the hashes of the drawn pictures, and says whether the main decision's drawing is the same before and after.
   Read it before writing "changes the shape": for t4 the drawing is identical, so the edit changes nothing the reader sees.
10. DETERMINISTIC: run the kit's browser check on the page, from the kit's folder: `node tools/browser-check.mjs <page.html> --out <a scratch folder> --width 390`.
    Its output is JSON with a `verdict` dictionary; every value should be true.
    The build does not run it, and the build's receipts say so.
11. MODEL: write the row of the table in `README.md`: kind, reason, fork entry (or "none"), what changes (wording, shape or answer), the test, links.
    For an answer-changing edit write the register line an editor would add, marked "proposed, not landed", and name the register sentences it would make untrue.

## What a replay compares

The deterministic steps are 4, 5, 6, 8, 9 and 10, and the plumbing of step 3 (`make-pairs.py`, which writes the same files from the same edits).
A replay of them compares the files byte for byte, apart from the page's stamp line (the `STAMP` variable of `build.sh`).
Steps 1, 2, 3 (the content), 7 and 11 are model work: the choice of edit, the wording of a new input, the tests' comments and the captions may come out differently on a second run, and that is not a defect.
