# Security of Critical Infrastructure Act 2018 (Cth) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `soci-incident.l4` | `soci-incident-law.l4` | 6 |

- **The 6 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 44 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the responsible entity for a critical infrastructure asset. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. Earlier encodings of this subject, if any, are left as they are.

## Edition

Compilation No. 9, compilation date 4 June 2026, deposited at ../../registers/source-bundle/C2018A00029.txt (already in the repository).

## Seats

- `soci-incident.l4`: SEAT: the responsible entity for a critical infrastructure asset, in the hours after it learns of an incident: "Must I report this?", "How many hours do I have?", "I telephoned it in: what must follow?", "Am I late?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `soci-incident-cases.l4` 44 of 44: **44 of 44 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `soci-incident-cases.l4` | 44 | 44 | 0 | 0 |

Total: 44 of 44 satisfied.

## Scope

- `soci-incident.l4`: PROVISIONS COVERED: ss 30BB(1), (3), 30BC(1)-(5), 30BD(1)-(5), 30BE(1), 30BEA, 30BF, with s 8G(2) (relevant impact) and ss 12M, 12N (cyber security incident, unauthorised). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- SOCI F1: a critical incident (30BC) also meets 30BD's words; the shorter 12 h is given; reading two duties is possible (both reports).
- SOCI F2: "within 12 hours" -> a report at exactly 12 h is in time.
- SOCI: Part 2B assets: Application Rules s 5 (list (a)-(u), aviation (2), sugar mills out (3), (4) aviation/maritime under TS Act out; grace 3 months s 5(5)).

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

