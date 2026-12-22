# Fair Work Act 2009 (Cth) — baseline-2026-12

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 22 December 2026 straight from the deposited text, from the seat of the employer: the buyer or incoming contractor, the seller, and an employer facing a stoppage. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A seat layer for the employer. The employee-seat encodings baseline-2026-10, baseline-2026-11 and naive-2026-10 are left as they are.

## Edition

Compilation No. 73, in force from 7 July 2026 (C2026C00355), ../../registers/source-bundle/C2009A00028.txt (already in the repository), still the latest on 22 December 2026.

## Seats

- `fwa-employer-transfer-standdown.l4`: SEATS: (1) the buyer or incoming contractor (the new employer): "Is this a transfer of business? Do the seller's enterprise agreement and awards come with the employees?"; (2) the seller (the old employer): "Do I owe redundancy pay to employees the buyer takes on, or who refuse the buyer's offer?"; (3) an employer facing a stoppage: "May I stand employees down without pay?".

## Checks

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `fwa-employer-transfer-standdown-cases.l4` | 24 | 24 | 0 | 0 |

Total: 24 of 24 satisfied.

## Scope

- `fwa-employer-transfer-standdown.l4`: PROVISIONS COVERED: s 311(1)-(6) (transfer of business; connection by assets, outsourcing, insourcing, associated entity); ss 312, 313(1) (transferable instruments follow the transferring employees, subject to an FWC order under s 318); s 22(5), (7), (8) with s 122(1)-(3) (service carried over; redundancy pay); ss 524, 525 (stand down). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 311(1)(b) "within 3 months after the termination": on or before the same day three months on, month-end clamped, and after the day of termination.
- Finding 1: only an approved enterprise agreement, a workplace determination or a named employer award transfers (s 312); an industry or occupational modern award does not travel under Part 2-8.
- Finding 2: a seller does not owe redundancy pay where service carries over (associated entities, or a non-associated buyer that recognises service), nor where the employee refuses a comparable offer that recognises service; the FWC may still order some in the second case (s 122(4)).
- Finding 3: s 524(2) takes the stand down out of s 524 where an enterprise agreement or contract provides for it; the instrument then governs.
- Not modelled: s 22(7) transfer of employment test (an input); ss 313(2), 314-320 (non-transferring employees, FWC orders); s 22(6) double counting; ss 119-121, 123 (redundancy pay amounts and exclusions); s 526 disputes; Part 6-3A (state public sector transfers); modern awards (waiting on hand-saved FWC files).

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.
