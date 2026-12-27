# International Arbitration Act 1974 (Cth) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `iaa-enforcement.l4` | `iaa-enforcement-law.l4` | 4 |

- **The 4 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 18 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 22 December 2026 straight from the deposited text, from the seat of the award creditor, the award debtor, and a party sued despite an arbitration agreement. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding; the first of this subject.

## Edition

Compilation No. 14, in force from 18 February 2022 (C2022C00086), ../../registers/source-bundle/C2004A00192.txt (already in the repository), still the latest on 22 December 2026.

## Seats

- `iaa-enforcement.l4`: SEATS: (1) the award creditor: "Can I enforce this foreign award here, and what must I file?"; (2) the award debtor: "On what grounds can enforcement be refused? By when must I apply to set aside an award made here?"; (3) a party sued in court despite an arbitration clause: "Must the court stay the proceedings?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `iaa-enforcement-cases.l4` 18 of 18: **18 of 18 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `iaa-enforcement-cases.l4` | 18 | 18 | 0 | 0 |

Total: 18 of 18 satisfied.

## Scope

- `iaa-enforcement.l4`: PROVISIONS COVERED: s 3(1) foreign award; s 7(1), (2), (5) (stay); s 8(1)-(3A), (5)-(7A) (enforcement and the only grounds of refusal); s 9(1), (3) (documents to produce); Schedule 2 (UNCITRAL Model Law) art 34(3) (three months to apply to set aside). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 Model Law art 34(3) "after three months have elapsed from the date": the last day is the same day three months on, month-end clamped.
- Finding 1: s 8(3A) makes the s 8(5) and (7) grounds exhaustive; they are discretionary ("may refuse").
- Finding 2: s 8(7A) puts fraud, corruption and a breach of natural justice within public policy, "to avoid doubt".
- Finding 3: the s 7 stay is mandatory ("shall") once its conditions are met, unless the agreement is null and void, inoperative or incapable of being performed.
- Not modelled: s 7(1) applicability details (one input); s 8(8)-(11) adjournment where a set-aside application is pending abroad; ss 10, 10A; Part III Model Law beyond art 34(3) (including art 33's 30 days, art 36); ss 16-30 (Model Law application, confidentiality, interest, costs); Part IV (ICSID).

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

