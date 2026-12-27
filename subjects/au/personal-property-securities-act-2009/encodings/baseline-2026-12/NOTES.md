# Personal Property Securities Act 2009 (Cth), with Corporations Act s 588FL — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `ppsa-lender.l4` | `ppsa-lender-law.l4` | 7 |

- **The 7 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 41 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the secured lender. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. Earlier encodings of this subject, if any, are left as they are.

## Edition

PPSA Compilation No. 22 (C2024C00719), ../../registers/source-bundle/C2009A00130.txt (already in the repository), still the latest on 20 December 2026. Corporations Act ss 9, 588FL and 588FN from Compilation No. 151 (C2026C00553), deposited in ../../../corporations-act-2001/registers/source-bundle/.

## Seats

- `ppsa-lender.l4`: SEAT: a lender, supplier or lessor that holds (or is about to take) a security interest: "Is this lease a PPS lease? Do I get purchase money super-priority if I register by then? Who ranks first? Is my registration defective? If the grantor goes into administration or liquidation, do I lose my interest?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `ppsa-lender-cases.l4` 41 of 41: **41 of 41 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `ppsa-lender-cases.l4` | 41 | 41 | 0 | 0 |

Total: 41 of 41 satisfied.

## Scope

- `ppsa-lender.l4`: PROVISIONS COVERED: PPSA ss 10 (business day), 13(1)-(3), 55(2)-(5), 57(1), 62(2)-(3), 63, 164(1), 165, 267(1)-(2), 267A(1), 268(1) (as an input); Corporations Act ss 588FL(1), (2)(a), (2)(b)(i), (ii), (iv), (4), 588FN (as an input). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 PPSA s 10(c) "between Christmas Day and New Year's Day": 26-31 Dec (25 Dec and 1 Jan are whole-State holidays anyway).
- F2 Corporations Act s 588FL(2)(b) times read as calendar days: registration on the day of the latest time is not "after" it.
- Finding 1: PPSA s 13(1) now has only (a), (c), (d); Corporations Act s 588FN(1)(b) still refers to "paragraph (e) (serial numbered goods) of the definition of PPS lease in subsection 13(1)" — a dead cross-reference; 588FN(1)(b) can no longer apply.
- Finding 2: two business-day rules meet in one deal: PPSA s 10 (whole-State/ACT/NT holidays, 26-31 Dec, register outages) for the 15-day PMSI window; Corporations Act s 9 (place concerned) for the 20-day s 588FL window.
- Finding 3: s 588FL(2)(b)(ii) caps the 20-business-day window at the critical time; a security agreement made days before an appointment must be registered by the critical time.
- Not modelled: s 14 PMSI definition (input), s 20 enforceability, s 21 perfection (inputs), s 64, s 166 temporary effectiveness, s 293 extensions, s 267(3)/267A(2)/588FL(5) good-faith purchasers, s 588FL(2)(b)(iii) foreign agreements, interests arising after the critical time.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

