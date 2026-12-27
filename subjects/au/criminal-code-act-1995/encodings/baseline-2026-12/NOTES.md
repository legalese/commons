# Criminal Code Act 1995 (Cth), Division 70 — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `cc-foreign-bribery.l4` | `cc-foreign-bribery-law.l4` | 7 |

- **The 7 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 24 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the company (its board and compliance team). Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. The earlier baseline-2026-10 encoding (cc-accused.l4, the seat of the accused individual) is left as it is.

## Edition

Compilation No. 176, compilation date 6 December 2026 (C2026C00550), deposited on 21 December 2026 at ../../registers/source-bundle/C2026C00550.txt beside the older deposit C2004A04868.txt (C2026C00243), which is unchanged. Division 70 is the same in the two.

## Seats

- `cc-foreign-bribery.l4`: SEATS: the company (its board and compliance team): "Is this person our associate? Could we commit the failure to prevent offence, and do adequate procedures answer it? Does the facilitation payments defence apply? What is the most we could be fined, and over what turnover period?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `cc-foreign-bribery-cases.l4` 24 of 24: **24 of 24 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `cc-foreign-bribery-cases.l4` | 24 | 24 | 0 | 0 |

Total: 24 of 24 satisfied.

## Scope

- `cc-foreign-bribery.l4`: PROVISIONS COVERED: s 70.1 (associate); s 70.2(3), (4) (penalties); s 70.4(1), (2) (facilitation payments defence, with the routine government action test as an input); s 70.5A(1), (2), (3), (5), (6) (failing to prevent bribery; the adequate procedures defence; penalty); s 70.5C(1) (annual turnover). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 70.4(1)(d)(iii) "more than 7 years after the conduct occurred": instituted on a day after the same day seven years on (29 February goes to 28 February).
- Finding 1: s 70.5A(5) puts a legal burden on the company to prove adequate procedures (s 13.4); whether they are adequate is a judgment (the Minister's guidance under s 70.5B helps), an input here.
- Finding 2: the associate need not be convicted or even prosecuted (s 70.5A(3)); the conduct can be the associate's conduct abroad that would be a s 70.2 offence here, whether or not the associate has an Australian link.
- Finding 3: the body corporate maximum is the greatest of the three limbs, and limb (c) (10% of turnover) applies only when the benefit cannot be valued; the turnover period is the 12 months ending at the end of the month of the offence (s 70.2(4), s 70.5A(6)), and turnover counts related bodies corporate (s 70.5C).
- Finding 4 (source): Division 70 is the same in C2026C00243 (the October deposit) and C2026C00550 (in force from 6 December 2026).
- Not modelled: s 70.2(1) elements beyond an input (foreign public official, improperly influencing, business advantage); s 70.2(1A)-(2) "not legitimately due"; s 70.3 written law defence (as a note); s 70.5 territorial and nationality requirements; s 70.5B guidance; s 70.6 savings; the penalty unit value (Crimes Act 1914 s 4AA, an input); false accounting offences (Division 490).

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

