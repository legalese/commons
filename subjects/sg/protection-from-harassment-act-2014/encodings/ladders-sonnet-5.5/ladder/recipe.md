# Recipe: how the page of the Protection from Harassment Act 2014 is made

Status: draft, not read by a lawyer.
This file is written by `ladder/make-recipe-md.py` from `decisions.json`, `recipe.pinned.json` and `hand-fixes.md`; the numbers in it are read from those files.
Each step is marked DETERMINISTIC (a script gives the same result every time) or MODEL (a language model wrote it; a reviewer reads it).

## Steps, in order

1. Encode the key provisions: MODEL. Decisions that answer a plain yes or no, one module each: `pha-s3.l4`, `pha-s4.l4`, `pha-s5-1a.l4`, `pha-s7.l4`, `pha-s10.l4`, `pha-s11a.l4`, `pha-s12-2.l4`, `pha-s15a.l4` (and the Illustration test module `pha-s3-illustration-tests.l4`). The proposal of which provisions are key, and the whole-Act coverage table, are in `../NOTES.md`.
2. Check the encoding: DETERMINISTIC. In the row folder: `L4=<l4> L4_MAIN_BUILD=98 ./check.sh`, then `L4=<l4> ./check.sh`, then `python3 -I srcrefs.py check --refs` and `--strict`. Read the numbers, not the exit code; `../NOTES.md` says what they were.
3. Find the decisions that can be drawn: DETERMINISTIC. `l4-ladder list <module>.l4` for each key module. Only a rule that answers BOOLEAN is listed.
4. Write the captions, the provision lines and the quotation line ranges: MODEL. They are `decisions.json` (8 decisions, 32 quotations in the pinned recipe). The kit checks that every quotation is word for word in the Act's text and that every quoted span in a caption is too.
5. Build the page: DETERMINISTIC. `L4LADDER="<the kit command>" ./ladder/build.sh`, which stages the key modules, the Act's text and its licence, findings.json in `ladder/stage/`, writes `recipe.json` with `make-recipe.py` (quotations are cut from the Act's text by line range), pins it with `l4-ladder pin`, lists the decisions, builds the page with `l4-ladder build-page`, and copies it to `../page/`.
   Environment: `L4LADDER` (required; the kit command), `L4_BIN`, `LSP_BIN` and `TAG` (optional; the compiler and language server to pin and the tag to record), `LOCK` (optional; a wrapper that runs one language server at a time), `STAMP` (the stamp line of the page).
6. Look at the page: DETERMINISTIC measurements, a person's judgment of the result. The `tools/browser-check.mjs <page.html> --out <folder> --width 390` of the kit's source (the zip does not carry it) and `--width 1280` (every value of its verdict must be true), and a read of the screenshots in light and dark.
7. Replay: DETERMINISTIC. Export the committed tree (`git archive`), run step 5 there, and compare the new page with `page/poha.html`; they must be identical (the stamp line is the same by default).

## What the build pinned (from `recipe.pinned.json`)

- l4 and jl4-lsp: tag `unstable-20261126-1be4053`; sha256 of l4 `6edb8bd3dd089a8cd2b81bc08123e75583eae5fd091f662f928ea35b3b6a6441`, of jl4-lsp `dbff339ad6b46e8775b4c009f8eaaec17a78607903e316f065a5144195aea881`.
- Renderer commit: `cc6019c99351`.
- Label wrapping (`leaf_wrap` in `decisions.json`, one setting for the whole page): the label of a condition box is broken onto lines of up to 280 pixels, and onto at most 3 lines; a label that would need more lines takes that many and its lines run wider.
- Page template: sha256 `696c5d61fb75d7ae74a6bab9ba229e1a6054e9079477820f4bb0706d18c4daf7` (the kit's own template).
- Source text: `PHA2014.txt`, sha256 `acdae28b9f2d89537e38f6912b933f989200b1b1bf4ebc86e06141bfb574a6bd`.
- Encoding files: 9, each with its sha256 in `recipe.pinned.json`.
- The kit: `l4-ladder` 0.2.1 at the tag `kit-rc6`, run from the unpacked zip `l4-kit-20261204` (sha256 `fd56f8d3aca97aaa762b3106a7878b540bc2e714151f33a4e1edd56c3e7f1043`), which carries its own Node 24 and the l4 and jl4-lsp named above; the pages as committed were built on 2026-12-04.

## Hand fixes

Three hand fixes, all to make the kit accept `findings.json`; they stay in force.

1. `findings.json`, finding F1, `affects`: the decision's id from the recipe (`["s3"]`), not its name; the kit wants an id.
2. `decisions.json`, `encoding_files`: `pha-s3-illustration-tests.l4` is listed beside the eight key modules, although it is a test module. The kit wants a finding's `evidence.module` to be one of the recipe's encoding files, and F1's failing assertion is in that module. `l4-ladder list` therefore prints that module's declared failing assertion; it is the declared finding, not a new problem.
3. `findings.json`, finding F1, `sources`: the Illustration (b) quotation skips the page-furniture lines 466 to 471 of the deposited text, so a single quotation would not be word for word. It is two sources, "first part" (lines 463 to 465) and "second part" (lines 472 to 473), each contiguous.

The kit cannot replay these by itself: they are written into the committed `findings.json` and `decisions.json`.
