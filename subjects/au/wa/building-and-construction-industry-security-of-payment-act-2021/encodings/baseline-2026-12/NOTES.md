# Building and Construction Industry (Security of Payment) Act 2021 (WA) — baseline-2026-12

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the claimant (contractor or subcontractor) and the respondent. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. Earlier encodings of this subject, if any, are left as they are.

## Edition

As retrieved from the WA Legislation site on 7 September 2026 (mrdoc_46833), ../../registers/source-bundle/mrdoc_46833.txt (already in the repository). Currency since then not rechecked.

## Seats

- `sop-wa.l4`: SEATS: (1) a claimant (head contractor or subcontractor) chasing a progress payment: "When is it due? The schedule did not come -- what now? By when must I apply for adjudication?"; (2) a respondent (principal or head contractor): "By when must I give a payment schedule? If I miss it, what do I owe?".

## Checks

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `sop-wa-cases.l4` | 32 | 32 | 0 | 0 |

Total: 32 of 32 satisfied.

## Scope

- `sop-wa.l4`: PROVISIONS COVERED: s 4 (business day); s 9(1) and s 10(1) (application); s 20(1)-(3) (due date); s 25(1) (payment schedule); s 26 (claimed amount payable if no schedule); s 27(1), (2) (debt or adjudication); s 28(1), (2), (4) (when to apply); s 34(1) (adjudication response); s 37(2), (3) (time for determination). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 25(1) "before the earlier of ... 15 business days after the payment claim is made": on or before the 15th business day after the day the claim is made.
- F2 s 28(4) "within 20 business days after the claimant first becomes entitled": 20 business days counted from the end of (a) the day a short schedule is received (or the due date, if earlier), (b) the due date, (c) with no schedule, the 5th business day after the respondent got the s 28(2) notice.
- Finding 1: WA business days exclude 22 Dec to 10 Jan inclusive — a claim made mid-December has its 25 days run to mid-February.
- Finding 2: s 27 — debt or adjudication, "not both"; s 27 note 2: no debt claim if the schedule proposes nothing.
- Not modelled: home building s 20(3) details beyond the contract date; ss 23 (claim windows), 24 content, 30-33 application requirements, Part 4 reviews, Part 5 retention trusts, s 62 suspension, s 64 lien.
- Edition: WA Legislation as retrieved 7 Sep 2026; currency not rechecked.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.
