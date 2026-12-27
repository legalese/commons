# Duties Act 2001 (Qld), chapter 3 part 1 — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `landholder-qld.l4` | `landholder-qld-law.l4` | 5 |

- **The 5 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 19 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the acquirer of shares or units in a landholder. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A layer beside baseline-2026-10 (transfer duty for a home buyer), which stays as it is.

## Edition

The current in-force version on 22 September 2026, ../../registers/source-bundle/act-2001-071.txt (already in the repository). Currency since then not rechecked.

## Seats

- `landholder-qld.l4`: SEAT: a buyer of shares in a company, or units in a listed unit trust, that holds Queensland land: "Is the target a landholder? Is my acquisition a relevant acquisition? How much duty? By when must I lodge the statement?". A layer beside the baseline-2026-10 encoding (transfer duty on a home), which stays as it is.

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `landholder-qld-cases.l4` 19 of 19: **19 of 19 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `landholder-qld-cases.l4` | 19 | 19 | 0 | 0 |

Total: 19 of 19 satisfied.

## Scope

- `landholder-qld.l4`: PROVISIONS COVERED: s 165 (landholder); s 165A (private and public landholders); s 159(2) (significant interest); s 158(1) (relevant acquisition); s 163(2) (when the interest is acquired); ss 174, 175(1), 177 (liability and the statement); s 178A and schedule 3 (rate); s 179(1), (6) (private landholder dutiable value; excluded interests as an input); ss 179A(1), 179B(1) (public landholder: 10% of transfer duty). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 158(1)(a), (b): read as crossing the significant-interest line (below before, at or above after); for (b) the acquirer's own interest must rise.
- F2 s 179(1) "the interest ... constituting the relevant acquisition": the whole interest after for (a)/(b); the increase for s 158(1)(c) and s 179(2) cases (s 179(3)) — an input.
- F3 s 179A(1): the chapter 2 transfer duty taken at the schedule 3 general rate.
- F4 s 177 "within 30 days after": by the 30th day after.
- Finding 1: Qld public landholders pay 10% of the transfer duty on all Queensland land-holdings, whatever percentage is acquired (s 179A); private landholders pay on the proportion acquired.
- Finding 2: Qld's s 158(1)(c) needs landholder duty to have been imposed on the earlier significant interest; NSW's s 149(1)(c) catches any further acquisition once a significant interest is held.
- Not modelled: ss 160-162 interest and entitlement calculation, s 164 related persons (input), s 180 aggregation, ss 182-184 subsidiaries and co-ownership (input), ss 185-188 deductions, division 5 exemptions, chapter 3 part 2 corporate trustee duty, AFAD on relevant acquisitions.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

