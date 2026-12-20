# Foreign Acquisitions and Takeovers Act 1975 (Cth) and Regulation 2015 — baseline-2026-12

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the foreign acquirer of a business or entity. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. Earlier encodings of this subject, if any, are left as they are.

## Edition

Act Compilation No. 35 (C2025C00672), in force from 5 December 2025, ../../registers/source-bundle/C2004A01402.txt (already in the repository), checked on the register on 20 December 2026 as still the latest; Regulation Compilation No. 20 (F2025C01038), in force from 1 November 2025, still the latest.

## Seats

- `fata-business.l4`: SEAT: an investor proposing to buy shares (or units) in an Australian company or unit trust: "Am I a foreign person? Must I notify the Treasurer before I complete? If I may notify voluntarily, should I expect a review? When may I complete if the Treasurer says nothing?".

## Checks

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `fata-business-cases.l4` | 30 | 30 | 0 | 0 |

Total: 30 of 30 satisfied.

## Scope

- `fata-business.l4`: PROVISIONS COVERED: Act s 4 (foreign person, substantial interest, aggregate substantial interest), s 17(1), (2) (interest of a percentage), s 40(2)(b), (3), (4)(a), (6), (7)(a) (significant action, securities), s 47(2)(b), (3), (4), (5) (notifiable action, substantial interest), s 51 items 2, 2A (threshold value), s 54(2)-(4) (change in control, read through its "taken to control" rule), s 55B(1)(b), (c) (notifiable national security action, as inputs), s 77(6) item 1, (8)(a), s 77A (decision period), s 81(1), s 82(2) (no completion before); Regulation ss 16, 17(1)(a), (b) (direct interest, foreign government investor), s 51(1), (2) (threshold values), s 56(1)(a), (3) (foreign government investors), s 58 (indexation, as an input). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 47(2)(b) "acquire a substantial interest": read as crossing from below 20% to 20%+; s 20's wider meaning (increasing an existing substantial interest) not modelled — a 25%→30% increase shows as significant-only here; must be checked against s 20 before reliance.
- F2 ss 77(8)(a), 82(2)(a): decision period ends on the 30th day after receipt (fee paid); completion allowed on the 10th day after that.
- Finding 1: Reg s 58(2) indexation formula is an embedded image and the GDP deflator values are not deposited; indexed thresholds are an input. Values as made: $275m general, $1,192m agreement country, $500m India services.
- Finding 2: s 54(4)(b) "taken to control" at 20% links significant-action control to the same 20% line as the substantial interest, subject to s 54(5) Treasurer satisfaction (not modelled).
- Not modelled: s 4(g), Reg 17(2) passive-fund carve-out, s 20 acquisition meaning, s 40(2)(a),(c)-(e), s 41 businesses, land (s 43, 52), agribusiness, s 55D reviewable NS actions, Reg 56(1)(b),(c), fees (Part 6), penalties.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.
