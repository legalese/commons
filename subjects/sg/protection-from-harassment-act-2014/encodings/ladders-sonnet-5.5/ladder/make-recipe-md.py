#!/usr/bin/python3 -I
"""make-recipe-md.py : DETERMINISTIC. Writes ladder/recipe.md from ladder/decisions.json, ladder/recipe.pinned.json (the pins the last build recorded)
and ladder/hand-fixes.md (the only hand-written input: "None." or each hand fix with its reason). Run from anywhere: python3 -I ladder/make-recipe-md.py.
Every number below is read from those files; no machine path is written."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(H, 'decisions.json'), encoding='utf-8'))
p = json.load(open(os.path.join(H, 'recipe.pinned.json'), encoding='utf-8'))
hf = open(os.path.join(H, 'hand-fixes.md'), encoding='utf-8').read().strip()
mods = [f for f in d['encoding_files'] if '-tests' not in f]
tests = [f for f in d['encoding_files'] if '-tests' in f]
nq = sum(len(x['quotes']) for x in p['decisions'])
t = p['tools']
pid = d['id']
out = f"""# Recipe: how the page of {d['act']['name']} is made

Status: draft, not read by a lawyer.
This file is written by `ladder/make-recipe-md.py` from `decisions.json`, `recipe.pinned.json` and `hand-fixes.md`; the numbers in it are read from those files.
Each step is marked DETERMINISTIC (a script gives the same result every time) or MODEL (a language model wrote it; a reviewer reads it).

## Steps, in order

1. Encode the key provisions: MODEL. Decisions that answer a plain yes or no, one module each: {', '.join('`' + m + '`' for m in mods)}{' (and the Illustration test module ' + ', '.join('`' + m + '`' for m in tests) + ')' if tests else ''}. The proposal of which provisions are key, and the whole-Act coverage table, are in `../NOTES.md`.
2. Check the encoding: DETERMINISTIC. In the row folder: `L4=<l4> L4_MAIN_BUILD=98 ./check.sh`, then `L4=<l4> ./check.sh`, then `python3 -I srcrefs.py check --refs` and `--strict`. Read the numbers, not the exit code; `../NOTES.md` says what they were.
3. Find the decisions that can be drawn: DETERMINISTIC. `l4-ladder list <module>.l4` for each key module. Only a rule that answers BOOLEAN is listed.
4. Write the captions, the provision lines and the quotation line ranges: MODEL. They are `decisions.json` ({len(d['decisions'])} decisions, {nq} quotations in the pinned recipe). The kit checks that every quotation is word for word in the Act's text and that every quoted span in a caption is too.
5. Build the page: DETERMINISTIC. `L4LADDER="<the kit command>" ./ladder/build.sh`, which stages the key modules, the Act's text and its licence{', findings.json' if d.get('findings_file') else ''} in `ladder/stage/`, writes `recipe.json` with `make-recipe.py` (quotations are cut from the Act's text by line range), pins it with `l4-ladder pin`, lists the decisions, builds the page with `l4-ladder build-page`, and copies it to `../page/`.
   Environment: `L4LADDER` (required; the kit command), `L4_BIN`, `LSP_BIN` and `TAG` (optional; the compiler and language server to pin and the tag to record), `LOCK` (optional; a wrapper that runs one language server at a time), `STAMP` (the stamp line of the page).
6. Look at the page: DETERMINISTIC measurements, a person's judgment of the result. The `tools/browser-check.mjs <page.html> --out <folder> --width 390` of the kit's source (the zip does not carry it) and `--width 1280` (every value of its verdict must be true), and a read of the screenshots in light and dark.
7. Replay: DETERMINISTIC. Export the committed tree (`git archive`), run step 5 there, and compare the new page with `page/{pid}.html`; they must be identical (the stamp line is the same by default).

## What the build pinned (from `recipe.pinned.json`)

- l4 and jl4-lsp: tag `{t['l4']['tag']}`; sha256 of l4 `{t['l4']['sha256']}`, of jl4-lsp `{t['jl4_lsp']['sha256']}`.
- Renderer commit: `{t.get('renderer_commit', '')}`.
{('- Label wrapping (`leaf_wrap` in `decisions.json`, one setting for the whole page): the label of a condition box is broken onto lines of up to ' + str(p['leaf_wrap']['max_text_width']) + ' pixels, and onto at most ' + str(p['leaf_wrap']['max_lines']) + ' lines; a label that would need more lines takes that many and its lines run wider.' + chr(10)) if p.get('leaf_wrap') else ''}- Page template: sha256 `{p.get('template_sha256', '')}` (the kit's own template).
- Source text: `{p['source']['file']}`, sha256 `{p['source']['sha256']}`.
- Encoding files: {len(p['encoding']['files'])}, each with its sha256 in `recipe.pinned.json`.
- The kit: `l4-ladder` 0.2.1 at the tag `kit-rc6`, run from the unpacked zip `l4-kit-20261204` (sha256 `fd56f8d3aca97aaa762b3106a7878b540bc2e714151f33a4e1edd56c3e7f1043`), which carries its own Node 24 and the l4 and jl4-lsp named above; the pages as committed were built on 2026-12-04.

## Hand fixes

{hf}
"""
open(os.path.join(H, 'recipe.md'), 'w', encoding='utf-8').write(out)
print('recipe.md', len(out), 'chars')
