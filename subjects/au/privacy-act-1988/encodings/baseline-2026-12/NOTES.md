# Privacy Act 1988 (Cth) — baseline-2026-12

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the entity that holds the personal information. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. Earlier encodings of this subject, if any, are left as they are.

## Edition

Compilation No. 104, compilation date 4 June 2026, deposited at ../../registers/source-bundle/C2004A03712.txt (already in the repository).

## Seats

- `pa-ndb-entity.l4`: SEAT: the APP entity, credit reporting body, credit provider or tax file number recipient whose information was accessed, disclosed or lost: "Is this an eligible data breach?", "Do I have to assess it, and by when?", "Must I tell the Commissioner and the people affected, and how?", "Does an exception let me off?". The seat of the person whose information it is, is in baseline-2026-10 beside this folder, which is unchanged.

## Checks

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `pa-ndb-entity-cases.l4` | 40 | 40 | 0 | 0 |

Total: 40 of 40 satisfied.

## Scope

- `pa-ndb-entity.l4`: PROVISIONS COVERED: ss 26WD, 26WE, 26WF, 26WH, 26WJ, 26WK(1)-(3), 26WL(1)-(3), 26WM, 26WN, 26WP(2), (3), (6), (7), 26WQ(1), (9), (10). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- PA F1: "within 30 days after" -> day 0 is the day of awareness, last day day 30.
- PA F2: s 26WL(2)(a)/(b) both practicable -> entity chooses; text "or".
- PA finding: s 26WN lifts s 26WL and 26WK(3)(d) only; the statement to the Commissioner is still owed.
- PA: 26WQ(9) pause applies until decision; 26WQ(10) bars an application if another entity applied first.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.
