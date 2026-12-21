# Duties Act 1997 (NSW), Chapter 4 Part 2 — baseline-2026-12

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the acquirer of shares or units in a landholder. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A layer beside baseline-2026-10 (transfer duty for a buyer), which stays as it is.

## Edition

The NSW Legislation version as at 1 January 2025, through the Open Australian Legal Corpus (collected 10 March 2025), ../../registers/source-bundle/act-1997-123.txt (already in the repository). NOT the current official text: legislation.nsw.gov.au refused automated access. Check the official site before relying on it.

## Seats

- `landholder-nsw.l4`: SEAT: a buyer of shares or units in a company or unit trust that holds New South Wales land: "Is the target a landholder? Is my acquisition a relevant acquisition? How much duty? By when must I lodge and pay?". A layer beside the baseline-2026-10 encoding (transfer duty for a buyer), which stays as it is.

## Checks

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `landholder-nsw-cases.l4` | 18 | 18 | 0 | 0 |

Total: 18 of 18 satisfied.

## Scope

- `landholder-nsw.l4`: PROVISIONS COVERED: s 146 (landholder; private and public); s 150(2) (significant interest); s 149(1) (relevant acquisition; the s 149(1A) one-arrangement rule as an input); ss 148, 152(1), 153(1) (liability, statement, payment); s 155(1)-(3) (private landholders; the s 155(4), (5) reductions as an input); s 156(1)-(3), (5) (public landholders); s 157 and s 32 (general rate; the year's indexed table as an input). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 157 "general rate": s 32 only; the s 32A premium rate for residential land is not applied in Chapter 4.
- F2 ss 152(1), 153(1) "within 3 months after": the same day three months later, month-end clamped.
- Finding 1: the deposited NSW text is as at 1 January 2025 (Open Australian Legal Corpus); the official site refused automated access. Thresholds in s 32 are indexed each 1 July; the year's table is an input.
- Finding 2: a private unit trust scheme's significant interest is 20% (s 150(2)(a)), not 50%.
- Finding 3: s 155(3) aggregates every acquisition in the 3-year statement period, each valued at its own date, before one general-rate calculation — the same 60% costs the same whether bought at once or in parts at those values.
- Not modelled: ss 151, 158-163 (acquisition, linked entities, valuation; inputs), s 149(1A)-(5) arrangement rules (input), s 155(4)-(6) reductions (one input), s 163A-163H exemptions and concessions, Part 2A surcharge on foreign persons, Division 2 wholesale unit trust registration.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.
