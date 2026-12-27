# Income Tax Assessment Act 1936 (Cth), Division 7A — baseline-2026-12

**Brought up to date on 23 December 2026** ([#184](https://github.com/legalese/commons/pull/184) is the model). The rules are in a **law module**, `itaa36-div7a-law.l4`, which has no `@export`. The 7 questions, which were in one file `itaa36-div7a.l4` for two seats, are now one **seat file for each seat**:

| seat file | seat | questions |
|---|---|---|
| `itaa36-div7a-seat-company.l4` | the private company (maximum term, complying loan agreement, remaining term, minimum yearly repayment) | 4 |
| `itaa36-div7a-seat-borrower.l4` | the shareholder or associate who borrowed (is the loan a dividend, the deemed dividend, the shortfall dividend) | 3 |

- **The 7 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split.
- **The cases file is changed in one line only:** `IMPORT itaa36-div7a` is now an import of the two seat files, because `itaa36-div7a.l4` no longer exists. Its 29 assertions are unchanged and pass.
- **The law functions have new names**, written from no seat, so that no name is defined in two files.
- **Not done in this pass.** (1) The law module's inputs still carry the seat's wording. (2) The rules were moved, not redrafted into the Act's own words. (3) No mirror cases between the company and the borrower. (4) `check.sh` was not run: only the unstable `l4` (`l4-unstable-20261012-708c40f`) was installed.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 22 December 2026 straight from the deposited text, from the seat of the private company and the shareholder or associate who borrowed. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. The earlier baseline-2026-10 encoding (Part VA, tax file numbers) is left as it is.

## Edition

Compilation No. 192 (C2026C00333), ../../registers/source-bundle/C1936A00027.txt, retrieved 22 September 2026, with the s 109E(6) formula from C1936A00027.formulas.md. The later Compilation No. 193 (C2026C00454, from 1 October 2026) was downloaded on 22 December 2026; its Division 7A is identical, so it was not deposited.

## Seats

- `itaa36-div7a.l4`: SEATS: the private company (its directors and tax adviser) and the shareholder or associate who borrowed: "Is this loan taken to be a dividend? Does the loan agreement keep it out? What is the minimum yearly repayment, and what happens if it is not made?".

## Checks

On 23 December 2026, after the split, with `l4-unstable-20261012-708c40f` (`l4 run` on every file; no error or warning in any; `check.sh` not run): `itaa36-div7a-cases.l4` **29 of 29 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `itaa36-div7a-cases.l4` | 29 | 29 | 0 | 0 |

Total: 29 of 29 satisfied.

## Scope

- `itaa36-div7a.l4`: PROVISIONS COVERED: s 109D(1), (1AA), (6) (loans treated as dividends; lodgment day); s 109E(1), (2), (5), (6) (amalgamated loans; minimum yearly repayment; the formula as transcribed in ../../registers/source-bundle/C1936A00027.formulas.md); s 109K (loans to companies); s 109M (ordinary course, arm's length); s 109N(1), (3)(a), (b) (complying loan agreements; maximum term). The benchmark interest rate (s 109N(2)) and the distributable surplus cap (s 109Y) are inputs. Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 109E(6) remaining term: with whole income years, the longest term less the number of income years since the loan year before the current one (the first repayment year has the full term).
- Finding 1 (source): the deposit is C2026C00333; the later C2026C00454 (from 1 October 2026) was downloaded and its Division 7A (ss 109B-109ZE) compared line by line with no difference, so it was not deposited.
- Finding 2: the s 109E(6) formula is an image in the Word text; the encoding uses the transcription in C1936A00027.formulas.md.
- Finding 3: a loan repaid in full before the lodgment day is not a dividend whatever its terms; s 109R (repayments followed by re-borrowing) is left to the input.
- Finding 4: the maximum term is 25 years only if the whole loan is secured by a registered mortgage over real property worth at least 110% of the loan when first made; 110% exactly qualifies.
- Not modelled: s 109C payments; s 109F, 109G forgiveness (except as a note); ss 109BC, 109NA, 109NB, 109Q (hardship, an input), 109R, 109T-109XI (interposed entities, trust UPEs), 109Y distributable surplus (an input), 109ZC-109ZD; the benchmark rate (s 109N(2), an input); regulations under s 109E(5) and 109N(3).

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

