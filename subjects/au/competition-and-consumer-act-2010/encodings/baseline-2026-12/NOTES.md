# Competition and Consumer Act 2010 (Cth) and the Notification of Acquisitions Determination 2025 — baseline-2026-12

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the acquirer. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. Earlier encodings of this subject, if any, are left as they are.

## Edition

The Act, Compilation No. 168, compilation date 27 October 2026 (C2026C00486), and the Competition and Consumer (Notification of Acquisitions) Determination 2025, Compilation No. 1, compilation date 1 January 2026 (F2026C00002), both deposited on 20 December 2026 at ../../registers/source-bundle/ beside the older deposit C2004A00109.txt, which is unchanged.

## Seats

- `cca-merger-notice.l4`: SEAT: the acquirer, the principal party to an acquisition of shares or assets (s 51ABI(1)(a)): "Must I notify?", "When can I complete?", "What fee do I pay?", "What happens if I complete without clearance?". A layer beside baseline-2026-10 (which asks whether to notify with the thresholds as an input), baseline-2026-11 and naive-2026-10, which stay untouched.

## Checks

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `cca-merger-notice-cases.l4` | 74 | 74 | 0 | 0 |

Total: 74 of 74 satisfied.

## Scope

- `cca-merger-notice.l4`: 

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

F1: 51ABK "between 23 December and the following 10 January" read inclusive.
F2: "Australian revenue being acquired" one input (sum of 1-9(1)(c)-(e)); accumulated figure the user nets per 1-11(3),(4).
F3: indexation from 1 Jan 2027 (s 7-1): 2027 needs factor input; 2028+ "cannot say".
F4: phase 2 fee: no small business exemption written in 7-51 (7-50(2) reaches only s 7-50(1) fees).
F5: Part 3 class (supermarkets) checked before Part 2 Div 2 exceptions (s 2-19 "unless ... Division 1 of Part 3").
F6: gate order 51ABT before 51ABS; 51ABT exemption not displaced by 51ABS(5) classes (text: (5) says "Despite subsection (1)" only).
Finding 1: s 45AZA voids only stays under 51ABE(3),(4),(5); never-notified required acquisition (51ABE(2)) is not void by force of law; s 77E Court must declare void on ACCC application within 6 years unless undesirable. baseline-2026-10 (comp 166) predates? check.
Finding 2: s 2-4 asset thresholds apply only to acquisitions put into effect from 1 Apr 2026 (s 10-6(2)); Part 3 Div 2 too (10-6(3)).
Finding 3: voluntary notification also stays (51ABE(3)).
Not modelled: extensions 51ABZZE, 51ABZZL-M hostile bids, 51ABZB material change resets, penalties s 76, conditions content.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.
