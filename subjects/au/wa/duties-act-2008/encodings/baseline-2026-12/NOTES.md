# Duties Act 2008 (WA), Chapter 3 — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `landholder-wa.l4` | `landholder-wa-law.l4` | 5 |

- **The 5 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 25 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the acquirer of shares or units in a landholder. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A layer beside baseline-2026-10 and naive-2026-10, which stay as they are. baseline-2026-10 covers landholder duty in outline (ss 155(2), 161, 163, 184, 186, 188; no s 189) from the individual's seat; this layer adds s 155(3), s 176, s 189, s 183 and s 200 for the acquirer.

## Edition

As retrieved from the WA Legislation site on 7 September 2026 (mrdoc_49812), ../../registers/source-bundle/mrdoc_49812.txt (already in the repository). Currency since then not rechecked.

## Seats

- `landholder-wa.l4`: SEAT: a buyer of shares or units in a company or unit trust that holds Western Australian land: "Is the target a landholder? Is my acquisition a relevant acquisition? How much duty? By when must I lodge?". This is a layer beside the baseline-2026-10 encoding, which covers landholder duty in outline from the individual's seat and stays as it is.

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `landholder-wa-cases.l4` 25 of 25: **25 of 25 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `landholder-wa-cases.l4` | 25 | 25 | 0 | 0 |

Total: 25 of 25 satisfied.

## Scope

- `landholder-wa.l4`: PROVISIONS COVERED: s 155(2), (3) (landholder; relevant arrangement as an input); s 161 (significant interest); s 163(1), (2) (relevant acquisition); s 176(2)-(4) (when the acquisition occurs); s 183 (when duty is payable); s 184 and Schedule 2 Division 1 (general rate); ss 186, 188, 189(1)-(3) (value and calculation; excluded interests as an input); s 200(3) (lodging the acquisition statement). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 189(1) "the value of the excluded interest or the sum of the values of each excluded interest": one combined value at one application of the Schedule 2 scale (not the scale applied to each interest separately).
- F2 s 200(3) "not later than 2 months after the day": the same day two months later, month-end clamped.
- Finding 1: the deduction in s 189 is the scale applied to the excluded value, not a proportion of the duty; because the scale is progressive, it is worth less than the excluded share of the duty.
- Finding 2: s 155(3)-(4) can make an entity with less than $2m of WA land a landholder when the acquisition is part of one arrangement across entities; s 155(6) applies that even if the arrangement forms later.
- Not modelled: ss 149-154B (entitlements and interest calculation; inputs), s 156-157 linked entities (input), s 162 related persons (input), Division 3 exemptions (ss 166-174), ss 177-178 agreements, s 180-182 determinations, s 187, ss 193-197A assessment and reassessment, s 201 periodical statements, Chapter 3A foreign landholder duty.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

