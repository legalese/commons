# Competition and Consumer Act 2010 (Cth) and the Notification of Acquisitions Determination 2025 — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `cca-cartel.l4` | `cca-cartel-law.l4` | 6 |
| `cca-merger-notice.l4` | `cca-merger-notice-law.l4` | 5 |

- **The 11 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 101 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-22 December 2026 straight from the deposited text, from the seat of the acquirer (merger notification) and the business dealing with competitors (cartel conduct). Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

The merger notification module was added on 20 December 2026; the cartel conduct module on 22 December 2026. Earlier encodings of this subject (baseline-2026-10, baseline-2026-11, naive-2026-10) are left as they are.

## Edition

The Act, Compilation No. 168, compilation date 27 October 2026 (C2026C00486), and the Competition and Consumer (Notification of Acquisitions) Determination 2025, Compilation No. 1, compilation date 1 January 2026 (F2026C00002), both deposited on 20 December 2026 at ../../registers/source-bundle/ beside the older deposit C2004A00109.txt, which is unchanged. The Act's compilation was still the latest on 22 December 2026.

## Seats

- `cca-merger-notice.l4`: SEAT: the acquirer, the principal party to an acquisition of shares or assets (s 51ABI(1)(a)): "Must I notify?", "When can I complete?", "What fee do I pay?", "What happens if I complete without clearance?". A layer beside baseline-2026-10 (which asks whether to notify with the thresholds as an input), baseline-2026-11 and naive-2026-10, which stay untouched.
- `cca-cartel.l4`: SEATS: the business (its board, in-house counsel and the managers who deal with competitors): "Is this provision we are agreeing with a competitor a cartel provision? Does an exception cover it? What is the most we, or our people, could be fined, and over which turnover period?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `cca-cartel-cases.l4` 27 of 27, `cca-merger-notice-cases.l4` 74 of 74: **101 of 101 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `cca-merger-notice-cases.l4` | 74 | 74 | 0 | 0 |
| `cca-cartel-cases.l4` | 27 | 27 | 0 | 0 |

Total: 101 of 101 satisfied.

## Scope

- `cca-merger-notice.l4`: 
- `cca-cartel.l4`: PROVISIONS COVERED: s 45AD(1)-(4), (6) (cartel provision: purpose/effect, purpose and competition conditions; recommended prices); ss 45AF, 45AG (offences) and 45AJ, 45AK (civil penalty provisions) as the consequence; s 45AF(3), (4) and s 76(1A) item 1, (1B)(a), (b), (d) (maximum penalties); s 4 breach turnover period; exceptions s 45AL (collective bargaining notice), s 45AM (authorisation within 14 days), s 45AN (related bodies corporate), ss 45AO, 45AP (joint ventures), s 45AT(1) (acquisition of shares or assets), s 45AU (collective acquisition). Out, with reasons, in NOTES.md.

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

- F7 Subdivision D exceptions are tried in a fixed order (related bodies corporate, joint venture, collective acquisition, shares or assets, collective bargaining notice, authorisation); the first that fits is named, though more than one may apply.
- Finding 1: the body corporate ceiling is the same for the offence (ss 45AF(3), 45AG(3)) and the civil penalty (s 76(1A) item 1, (1B)): the greater of $100 million, 3 times the benefits obtained by anyone, or, if the benefits cannot be valued, 30% of adjusted turnover in the breach turnover period.
- Finding 2: the breach turnover period (s 4) is the longer of the 12 months ending at the end of the month the conduct ceased (or the company was charged or sued, if earlier) and the run from the start of the month it began; long-running cartels are measured over their whole life.
- Finding 3: the joint venture exceptions (ss 45AO, 45AP) put a legal burden on the defendant (balance of probabilities); the others carry only an evidential burden.
- Finding 4: a collective bargaining notice (s 45AL) never covers bid rigging, and the collective acquisition exception (s 45AU) covers only price provisions.
- Not modelled: s 45AC extended meaning of party; s 45AD(5), (7)-(11) as reading rules (inputs); ss 45AH, 45AI; s 45AMA (acquisition subject to notification); ss 45AQ, 45AR, 45AS (resale price maintenance, exclusive dealing, dual listed companies); s 45AT(3) notified acquisitions; s 45 (concerted practices), s 46, s 47; immunity and cooperation policies; ss 79, 80, 86C-87.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

