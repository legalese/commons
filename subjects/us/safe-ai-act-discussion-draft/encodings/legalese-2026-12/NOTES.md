# SAFE AI Act discussion draft — encoding `legalese-2026-12`

**Split into law modules and seat files on 25 December 2026.** `safe-ai-exports-law.l4` now holds the rules, with no `@export`; `safe-ai-exports.l4` keeps the 9 questions with their names, inputs, `@desc` and answer types, each a one-line call to the law modules. The exported rules are named `the law on: …` in the law modules. Assertion results are unchanged.

**Status: draft. A discussion draft is not law. This encoding has not been reviewed by a lawyer. Nothing here is legal advice, and nothing is deployed.**

This folder encodes the *Safe and Accountable Federal Evaluations on Artificial Intelligence Act (SAFE AI Act)*: the 108-page House discussion draft that Reps. Don Beyer, Sara Jacobs and Celeste Maloy released in December 2026.
The text is headed "A BILL" and has not been introduced, so nothing here describes current US law.

The encoding is a review of the draft. Its purpose is to find gaps and room for improvement.
Where the draft is silent or inconsistent, a choice was made so the rest could run, and recorded.
[`GAPS.md`](GAPS.md) holds the review choices (R1 to R6), the findings (G1 to G43) and the questions for a reviewing lawyer. **Start there for review.**

## Method

- A first pass over the whole draft, then five further passes (v0.2 to v0.6 in the changelog below). Each added provisions and gap checks.
- Sections are cited in `§` headings, in comments and, in some files, in `@ref` annotations that name the section (`@ref Section 4(a) of the SAFE AI Act`).
  None carries a `src:` line locator, so the quotations are not machine-checked against the deposited text.
- Tests sit in the `-tests` files and at the bottom of modules under `§ Tests`. Each finding that a rule can show is asserted in a gap-check file (`safe-ai-gap-*.l4`).
- Every figure the Director of CAISI may change by rule (the compute threshold, the notice period and others) is an input, with the statutory figure as the default (the `Regime` record in `safe-ai-types.l4`).
- No independent test pass (tests written from the source alone by a separate session) has been run.

## Edition encoded

The PDF published at <https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf>, retrieved 2026-12-12: 108 pages, HTTP Last-Modified 1 December 2026.
It is deposited, with a text extraction, in [`../../registers/source-bundle/`](../../registers/source-bundle/); the SHA-256 is in its `.meta.json`.
Section numbers (`s 202`, `s 405(a)(4)`) are those of the discussion draft and may change when it is introduced.

## Checks

`check.sh` in this folder, run 2026-12-12 with `l4` 1.7.115 (main, 8252640, 2026-12-11), compared with the main release `1.7.115 (main, bf26802, 2026-12-12)`:

```
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
safe-ai-business-days.l4                       0        37       0        0         0 |      0        37       0        0  same
safe-ai-coverage-tests.l4                      0        14       0        0         0 |      0        14       0        0  same
safe-ai-coverage.l4                            0         0       0        0         0 |      0         0       0        0  same
safe-ai-exports.l4                             0        15       0        0         0 |      0        15       0        0  same
safe-ai-gap-penalty-tiers.l4                   0         7       0        0         0 |      0         7       0        0  same
safe-ai-gap-review-2.l4                        0         9       0        0         0 |      0         9       0        0  same
safe-ai-gap-review-3.l4                        0         5       0        0         0 |      0         5       0        0  same
safe-ai-gap-review-4.l4                        0         4       0        0         0 |      0         4       0        0  same
safe-ai-gap-review-5.l4                        0         8       0        0         0 |      0         8       0        0  same
safe-ai-gap-timelines.l4                       0         7       0        0         0 |      0         7       0        0  same
safe-ai-index.l4                               0         0       0        0         0 |      0         0       0        0  same
safe-ai-rulemaking.l4                          0        21       0        0         0 |      0        21       0        0  same
safe-ai-title1-caisi.l4                        0        24       0        0         0 |      0        24       0        0  same
safe-ai-title1-interagency.l4                  0         7       0        0         0 |      0         7       0        0  same
safe-ai-title1-structure.l4                    0        20       0        0         0 |      0        20       0        0  same
safe-ai-title1-verifier-procedure.l4           0        14       0        0         0 |      0        14       0        0  same
safe-ai-title1-verifiers.l4                    0        24       0        0         0 |      0        24       0        0  same
safe-ai-title2-baseline.l4                     0        14       0        0         0 |      0        14       0        0  same
safe-ai-title2-frameworks.l4                   0         8       0        0         0 |      0         8       0        0  same
safe-ai-title2-requirements.l4                 0        15       0        0         0 |      0        15       0        0  same
safe-ai-title3-predeployment.l4                0         0       0        0         0 |      0         0       0        0  same
safe-ai-title3-tests.l4                        0        11       0        0         0 |      0        11       0        0  same
safe-ai-title4-access.l4                       0         0       0        0         0 |      0         0       0        0  same
safe-ai-title4-adequacy.l4                     0         0       0        0         0 |      0         0       0        0  same
safe-ai-title4-assurance.l4                    0         0       0        0         0 |      0         0       0        0  same
safe-ai-title4-tests.l4                        0        43       0        0         0 |      0        43       0        0  same
safe-ai-title4-user-content.l4                 0        11       0        0         0 |      0        11       0        0  same
safe-ai-title5-filings.l4                      0        17       0        0         0 |      0        17       0        0  same
safe-ai-title5-measures.l4                     0        11       0        0         0 |      0        11       0        0  same
safe-ai-title6-incidents.l4                    0         0       0        0         0 |      0         0       0        0  same
safe-ai-title6-tests.l4                        0         5       0        0         0 |      0         5       0        0  same
safe-ai-title7-court.l4                        0        20       0        0         0 |      0        20       0        0  same
safe-ai-title7-enforcement.l4                  0         0       0        0         0 |      0         0       0        0  same
safe-ai-title7-state-actions.l4                0         7       0        0         0 |      0         7       0        0  same
safe-ai-title7-tests.l4                        0        26       0        0         0 |      0        26       0        0  same
safe-ai-title8-liability.l4                    0        10       0        0         0 |      0        10       0        0  same
safe-ai-title9-preemption.l4                   0        10       0        0         0 |      0        10       0        0  same
safe-ai-title9-schedule.l4                     0        14       0        0         0 |      0        14       0        0  same
safe-ai-types.l4                               0         0       0        0         0 |      0         0       0        0  same
TOTAL (39 modules)                             0       438       0        0           |      0       438       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(every module has the same four counts on the main release. That rules out a module it rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

- 39 modules, 0 errors, 438 assertions satisfied, 0 failed, 0 refused. Every module reads the same on the main release, and `check.sh` exits 0.
- 438 `#ASSERT`s are written, so every assertion written is satisfied. `l4 run` gives no warning on any module.
- Traces, which `check.sh` does not count, each end as their comments say. `safe-ai-title6-tests.l4` has 5: 3 FULFILLED and 2 BREACH (reports at hour 80, and the CAISI report at hour 30 against 24). `safe-ai-title7-court.l4` has 2: 1 FULFILLED and 1 BREACH, which here is the emergency order lapsing.
- `safe-ai-business-days.l4`: its 56 holiday dates for 2026 to 2030 were compared on 2026-12-12 with dates computed separately from 5 U.S.C. 6103(a) and (b): a Saturday holiday is observed on the Friday before, and a Sunday holiday on the Monday after. They agree. They were not compared with OPM's published table, and the calendar remains an assumption about what the draft means (review choice R3).

## Seat, and the design defaults

- **Seat.** The nine questions in [`safe-ai-exports.l4`](safe-ai-exports.l4) are asked from the seat of a covered developer, a company that develops frontier models. They ask whether the model is a frontier model, what the maximum civil penalty is, and when each of the developer's deadlines falls. That file is the seat layer, and each question carries `@export` and `@desc`. It is marked, not deployed.
- **The law layer states officials' duties.** The other modules are a law layer read section by section. Many of the draft's provisions are addressed to CAISI, the Director, the Secretary, verifiers, courts and States, and are encoded as rules of who may or must do what. No question is asked from an official's seat, but the law layer does state their duties, because the purpose is to review the whole draft (guide, section 2).
- **`REFUSE` (a departure from guide section 5).** Section 5 asks for an explicit "not covered" value instead of `REFUSE`. This encoding refuses where the draft gives no answer, and each refusal is a finding:
  - the baseline date (G10);
  - the 10 unplaced penalty tiers (G4);
  - the level on the oversight scale (G23);
  - the number of distinct actions that make performance "substantially autonomous" (G19);
  - what a developer can do when the Director does not act on a submission (G28);
  - whether legal process aimed at CAISI can reach user content (G31);
  - how Fund fees are divided (G35);
  - how often CAISI must monitor a verifier (G36);
  - where CAISI's evaluation methods end and the Institute's benchmarks begin (G37).

  The newest main release reads all of them (see Checks). If section 5 stands, each becomes a `MAYBE` that answers `NOTHING`, with the refusals asserted as `NOTHING`.
- **Protection comparisons** ("at least as protective") are CAISI judgments, so they are inputs and not computed.
- **Time units differ by file.** Days and dates are the default. Title VI reporting and the s 706 emergency order are in hours.
- **A `BREACH` in the s 706 rule** stands for the order lapsing. The draft does not call those failures breaches.

## Scope

| File | Draft sections | What it answers |
|---|---|---|
| `safe-ai-types.l4` | 6, 103(e), 201 | Risk domains; the `Regime` of thresholds in force |
| `safe-ai-coverage.l4` | 4, 5 | Frontier model? Covered developer? Coverage and pretraining notice dates |
| `safe-ai-title1-caisi.l4` | 101(e), 102, 103 | CAISI's limits on voluntary programs, who may perform nondelegable functions, hiring cap, conflicts, advisory committee, inaction |
| `safe-ai-title1-verifiers.l4` | 105 | Accreditation, rescission, independence, verifier liability |
| `safe-ai-title1-verifier-procedure.l4` | 105(d), (f), (g) | The Fund, no-conditioning, report requirements, discrepancy review |
| `safe-ai-title1-structure.l4` | 101(b)-(d), 104, 105(f)(1), 105(g)(5), (7) | CAISI's units, the Institute transfer, interagency help, the Fund's fees, verifier monitoring and publication |
| `safe-ai-title1-interagency.l4` | 104(e), 102(d)(3), 102(e)(2) | What the Energy and Institute agreements must provide; who counts as examination personnel |
| `safe-ai-rulemaking.l4` | 3(21), 3(27), 6, 204(d), 707 | Changing coverage thresholds by rule, substantial modification, imminence, interim final rules and review |
| `safe-ai-title2-frameworks.l4` | 205(a), 206(a), 207 | Framework filing, conformance, how a modification takes effect |
| `safe-ai-title2-baseline.l4` | 206(b), 207(b), 208(a) | Historical-commitments baseline; conformance review |
| `safe-ai-title2-requirements.l4` | 202-205, 103(e) | Framework contents checklist; limits on the requirements rule |
| `safe-ai-title3-predeployment.l4` | 301-304 | Notice before deployment, extensions, transparency documents |
| `safe-ai-title4-assurance.l4` | 401, 402, 105(e)-(f) | Who performs assurance; examination frequency; inconclusive evidence |
| `safe-ai-title4-access.l4` | 403, 404 | Access plans, objections, when refusing access is penalisable |
| `safe-ai-title4-adequacy.l4` | 405, 406 | Adequacy notices, safety cases |
| `safe-ai-title4-user-content.l4` | 403(c), 903(g) | Examiner access to user content, destruction, who may receive it |
| `safe-ai-title5-filings.l4` | 501-504 | Quarterly and material-change filings, material shifts |
| `safe-ai-title5-measures.l4` | 501(b)-(f), (l), 503 | Disclosure contents, computing-power figures, oversight scale, two autonomy tests, aggregate reports |
| `safe-ai-title6-incidents.l4` | 601-605 | Safety incidents; reporting duties as a `DEONTIC` rule (hours) |
| `safe-ai-title7-enforcement.l4` | 702, 405(a), 706(f) | Penalty ceilings, remediation before penalty, notice and order lifespans |
| `safe-ai-title7-court.l4` | 606, 704-707 | Emergency order as a `DEONTIC` rule; court orders; retaliation remedies |
| `safe-ai-title7-state-actions.l4` | 705 | Judicial continuation steps; State actions and the relief a court may grant |
| `safe-ai-title8-liability.l4` | 801-803 | Who is the developer; strict liability to third parties |
| `safe-ai-title9-schedule.l4` | 903-907 | Implementation schedule, confidentiality, funding, sunset |
| `safe-ai-title9-preemption.l4` | 901 | Effect on a State requirement; determinations of equivalence and their clocks |
| `safe-ai-business-days.l4` | none | **Assumed** US federal business-day calendar, 2026-2030 |
| `safe-ai-exports.l4` | 4(a), 301, 403, 501, 602, 603, 702(d) | Nine `@export` entry points (marked, **not deployed**) |
| `safe-ai-gap-penalty-tiers.l4` | 210, 304, 406, 504, 607, 701, 702 | Gap check G4: which penalty tier each listed violation falls in; 10 of 28 are unplaced |
| `safe-ai-gap-timelines.l4` | 905, 402, 403, 301, 206 | Gap checks G5-G8: timelines that do not line up |
| `safe-ai-gap-review-2.l4` | Title V, 705, 901 | Gap checks G16-G21 |
| `safe-ai-gap-review-3.l4` | 102, 103, 403, 903 | Gap checks G26, G28, G31 |
| `safe-ai-gap-review-4.l4` | 101, 104, 105, 905 | Gap checks G33-G36 |
| `safe-ai-gap-review-5.l4` | 3, 4, 6, 102, 204 | Gap checks G39-G43 |
| `GAPS.md` | | **Start here for review**: review choices, findings G1-G43, questions for a lawyer |
| `safe-ai-index.l4` | none | Imports every non-test file; one evaluation checks they compile together |
| `*-tests.l4` | | Tests for coverage, Title III, Title IV, Title VI, Title VII |

Tests that are not in a `-tests` file sit at the bottom of the file under a `§ Tests` section
(title1-verifiers, title2-*, title5, title7-court, title8, title9, business-days).

### Not encoded

Interagency assistance and referral are encoded as rules of who may do what (104(d), (e)(1), (g)), and the two required agreements as checklists (104(e)); the agreements'
own text is not. The Fund's fee
schedule and CAISI's monitoring of verifiers are encoded only as far as the draft states them (105(f)(1), 105(g)(5), (7)). Rulemaking mechanics are encoded for ss 3(21), 6,
204(d) and 707 and the constraints in `safe-ai-title2-requirements.l4`; the rule contents themselves are for the Director: the requirements, the Title V measures, schema and
oversight scale under 501(c)-(e), the access-plan form and the notice-period rules (only their statutory frame is encoded); the court's findings and record in a
judicial continuation beyond the showing and timing in 705(a); the State-law preemption of specific State statutes (only the s 901 test is encoded);
the content of the sunset's transition plan.

## Review choices and findings

The six review choices R1 to R6 are recorded in [`GAPS.md`](GAPS.md). Each one names the field or rule to flip to see the other reading, and the test that shows the difference.
GAPS.md also gives the 43 findings, G1 to G43, each with:
- the provision;
- what the draft does;
- why it is a gap;
- a severity, which is the encoder's view and not a legal opinion;
- the evidence in the encoding.

Six are marked **High**:
- G4: 10 of 28 listed violations fall in no penalty tier.
- G5: the access plan can take effect after examinations begin.
- G16: nothing holds restrictions in place while a s 705(a) application is pending.
- G17: State halting suits are not coordinated with federal action.
- G26: the nondelegable functions can sit with an unconfirmed Deputy Director for an unlimited vacancy.
- G41: interim final rules and review under s 707.

GAPS.md ends with 22 questions for a reviewing lawyer.

## What would need doing before relying on it

- A lawyer's read of each module against the deposited source, section by section. HG1 has not been sought.
- An independent test pass, written from the source alone by a session that has not seen the encoding.
- `src:` line locators on the section citations, checked with the encoding skill's `srcrefs.py` against the deposited text.
- A decision on the `REFUSE` departure above.
- Answers to the questions in GAPS.md, and the review choices R1 to R6 confirmed or flipped.
- When the draft is introduced, the introduced text deposited beside this one and the encoding checked against it.

## Running it

Run `./check.sh` here: it runs every module with your `l4` and with the newest main release of `l4`, and compares the two.
Or open `safe-ai-index.l4`, which imports every module that is not a test file, and evaluate it, or evaluate each `-tests` file.

## Changelog

- Deposit, 12 December 2026: filed in Commons as encoding `legalese-2026-12`. The README became this NOTES.md, with method, edition, checks, seat and departures added, and the files' pointers to README.md now point here. No rule or test changed.
- v0.6, 12 December 2026: Director's rulemaking mechanics (ss 3(21), 3(27), 6, 204(d), 707), the s 104(e) agreement checklists and who counts as examination personnel; gap checks G39-G43 and findings G39-G43; review choice R6.
- v0.5, 12 December 2026: Title I structure, Institute transfer, interagency help, Fund fees, verifier monitoring (101(b)-(d), 104, 105(f)(1), (g)(5), (7)); gap checks G33-G36 and findings G33-G38.
- v0.4, 12 December 2026: Title I (ss 101(e), 102, 103), s 105 procedure (d), (f), (g), and user content (403(c), 903(g)); gap checks G26, G28, G31 and findings G26-G32.
- v0.3, 12 December 2026: Title V disclosure contents and computing-power figures (501), s 901 effect on State requirements and determinations, s 705 judicial
  continuation steps and State actions; gap checks G16-G21 and findings G16-G25.
- v0.2, 12 December 2026: review choices R1-R5 made explicit; gap log `GAPS.md`; gap checks for penalty tiers and timelines; nine `@export` entry points (not deployed);
  coverage termination now depends on the regime (G3).
- v0.1, 12 December 2026: first complete pass over the discussion draft; review draft status.
