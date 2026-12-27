# Mining Act 1978 (WA) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `mining-wa-tenements.l4` | `mining-wa-tenements-law.l4` | 7 |

- **The 7 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 16 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the tenement holder, and a third party watching a tenement. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. Earlier encodings of this subject, if any, are left as they are.

## Edition

As retrieved from the WA Legislation site on 7 September 2026 (mrdoc_49463), ../../registers/source-bundle/mrdoc_49463.txt (already in the repository). DUE TO CHANGE: an amendment Bill passed Parliament on 12 November 2026; its commencement and its effect on these sections were not checked.

## Seats

- `mining-wa-tenements.l4`: SEATS: (1) the holder of an exploration licence or mining lease: "When does my tenement expire? When may I renew as of right? Is it liable to forfeiture? What is the most I could be fined instead?"; (2) a third party watching a tenement: "By when may I apply for forfeiture for unmet expenditure?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `mining-wa-tenements-cases.l4` 16 of 16: **16 of 16 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `mining-wa-tenements-cases.l4` | 16 | 16 | 0 | 0 |

Total: 16 of 16 satisfied.

## Scope

- `mining-wa-tenements.l4`: PROVISIONS COVERED: ss 61(1), (2), (3a) (exploration licence term); s 63A (liable to forfeiture); ss 78(1), (3), 79(2) (mining lease term and renewal); ss 96A(5), (6), 97(5), (6) (penalty instead of forfeiture); s 97A(2) (no restoration after a third party's expenditure forfeiture); s 98(2), (4A), (7) (third-party forfeiture applications); s 102(1) (exemption: amount limits, as a note). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 "5 years from and including the date ... granted": ends the day before the 5th anniversary; a 29 Feb grant takes 28 Feb as the anniversary (so ends 27 Feb) — contestable.
- F2 ss 96A(6), 97(6) "within 30 days of written notice": the 30th day after notice.
- F3 s 98(2) "within 8 months thereafter": the same day 8 months after the last day of the expenditure year (month-end clamped: 30 Jun → 28 Feb).
- Finding 1: DUE TO CHANGE — amendment Bill passed 12 Nov 2026, commencement unconfirmed; encodes the text retrieved 7 Sep 2026.
- Finding 2: forfeiture penalties differ by route: $75k/$150k (Minister, ss 96A/97) vs $10k (third-party expenditure plaint, ss 98(4A), 99).
- Finding 3: s 97A(2) bars restoration only where a non-Department person's application led to an expenditure forfeiture.
- Not modelled: ss 57-60 grant (largely discretionary/prescribed), s 62 expenditure amounts (regulations), s 74 application requirements, s 82 covenants, s 102 exemption grounds (discretionary; listed in NOTES), s 116 instrument, retention licences.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

