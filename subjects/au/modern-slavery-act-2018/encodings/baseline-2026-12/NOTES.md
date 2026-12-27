# Modern Slavery Act 2018 (Cth) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `msa-reporting.l4` | `msa-reporting-law.l4` | 5 |

- **The 5 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 16 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 22 December 2026 straight from the deposited text, from the seat of the company that may have to report. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding; the first of this subject.

## Edition

Compilation No. 2, in force from 7 November 2024 (C2024C00747), ../../registers/source-bundle/C2018A00153.txt (already in the repository), still the latest on 22 December 2026.

## Seats

- `msa-reporting.l4`: SEATS: the company (its board, company secretary and sustainability team): "Are we a reporting entity this year? What must the statement cover, who approves and signs it, and by when must it be given?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `msa-reporting-cases.l4` 16 of 16: **16 of 16 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `msa-reporting-cases.l4` | 16 | 16 | 0 | 0 |

Total: 16 of 16 satisfied.

## Scope

- `msa-reporting.l4`: PROVISIONS COVERED: s 4 consolidated revenue (as an input), Australian entity (as an input); s 5(1)(a), (d) (reporting entity); s 6 (volunteering); s 13(1), (2) (single statements: approval, signing, 6 months); s 14(2)(d), (e), (f)(i) (joint statements: approval and signing); s 16(1), (2) (mandatory criteria); s 16A(1) (Minister's request: at least 28 days). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 ss 13(2)(e), 14(2)(f)(i) "within 6 months after the end of the reporting period": the six months run from the day after the period ends and end on the day before the same day six months on (30 June gives 31 December; where the month has no such day, its last day).
- Finding 1: the $100 million threshold is consolidated revenue of the group the entity controls, under the accounting standards, even if they do not otherwise apply.
- Finding 2: there are still no civil penalties for failing to report; the Minister's tools are a s 16A request (at least 28 days to respond) and publication on the register.
- Not modelled: s 5(1)(b), (c) and s 15 (the Commonwealth); s 4 definitions of Australian entity, control and modern slavery (inputs); s 14(1)-(2)(c) consultation; ss 16A(2), (4)-(6); Part 3 (the register); rules made under the Act.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

