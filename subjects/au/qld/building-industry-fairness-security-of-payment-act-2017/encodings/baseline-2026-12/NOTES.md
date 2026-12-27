# Building Industry Fairness (Security of Payment) Act 2017 (Qld), chapter 3 — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `sop-qld.l4` | `sop-qld-law.l4` | 13 |

- **The 13 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 39 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 21 December 2026 straight from the deposited text, from the seat of the claimant (contractor or subcontractor) and the respondent. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding; the first of this subject. It mirrors the WA 2021 Act encoding (au/wa/building-and-construction-industry-security-of-payment-act-2021, baseline-2026-12), so the two states can be compared question by question.

## Edition

The current in-force version on 21 December 2026, fetched that day from legislation.qld.gov.au and deposited at ../../registers/source-bundle/act-2017-043.txt with its .meta.json.

## Seats

- `sop-qld.l4`: SEATS: (1) the claimant (a contractor or subcontractor): "When must I be paid? What can I do if I am not? By when must I apply for adjudication, give a warning notice, or claim at all? When may I suspend work?"; (2) the respondent (the party liable to pay): "By when must I give a payment schedule? By when must I respond to an adjudication, and pay what the adjudicator decides?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `sop-qld-cases.l4` 39 of 39: **39 of 39 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `sop-qld-cases.l4` | 39 | 39 | 0 | 0 |

Total: 39 of 39 satisfied.

## Scope

- `sop-qld.l4`: PROVISIONS COVERED: s 61 (application, the carve-outs as inputs); s 64 (complex payment claim); s 73(1), (4) (due date); s 75(2), (3) (time to give a payment claim); s 76(1)-(3) (payment schedule); ss 77, 78 (what is owed and what the claimant may do); s 79(1), (2)(b) (adjudication application deadlines); s 83(1)-(3), (5) (adjudication response); ss 85, 86(2)(b), (3)(b) (time for deciding); s 90(2) (paying the adjudicated amount); s 98(1) (suspension); s 99(3), (4) (warning notice); schedule 2 (business day). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 73(4)(b), (c): read literally — every construction management trade contract or subcontract "mentioned in" QBCC Act s 67U, and every commercial building contract "mentioned in" s 67W, takes the 10-business-day due date under s 73(1)(b), whatever its own term (even an earlier day). The QBCC Act is not deposited; whether "mentioned in" covers only contracts whose payment term s 67U or 67W makes void was not checked. This needs a lawyer's reading.
- F2 s 75(2), (3) "6 months after": the same day six months later, month-end clamped (31 Aug → 28 Feb); "28 days after": the 28th day after.
- F3 s 99(4) "before the end of 5 business days after giving ... the warning notice" and s 98(1) "at least 2 business days have passed since": the action may be taken from the day after the 5th (or 2nd) business day after the notice.
- F4 s 83(3) "an extension of time, of up to 15 additional business days": business days added after the end of the s 83(2) period; a figure above 15 is capped at 15.
- Finding 1: the Qld business day (schedule 2) excludes 22-24 Dec, 27-31 Dec and 2-10 Jan, but not 25 Dec, 26 Dec or 1 Jan: those drop out only as public holidays, so they must be in the holiday list. WA's 2021 Act instead excludes the whole of 22 Dec to 10 Jan.
- Finding 2: Qld requires a warning notice (s 99) no later than 30 business days after the due date, and a 5-business-day wait, before suing for the unpaid amount; the WA Act has no such step.
- Finding 3: claims over $750,000 are "complex" (s 64) and get longer response and decision times (ss 83(2), 85(1)(b)) and an extension the adjudicator may grant (s 83(3)).
- Finding 4: s 79(2)(b) gives three different adjudication deadlines depending on the ground: 30 business days after the later of the due date and the last schedule day (no schedule); 20 after the due date (scheduled amount unpaid); 30 after receiving a short schedule.
- Not modelled: chapter 2 project trust accounts; Part 4A retention by a higher party (ss 97A-97H); Part 6A charges over property; adjudicator fees (ss 95-96); s 88 valuation and s 87 later applications; s 94 new applications; s 79(4)-(5) service and referral steps; s 86(2)(a) agreed extra time (no limit); information prescribed by regulation for claims and schedules; interest rates under s 73(2), (3).

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

