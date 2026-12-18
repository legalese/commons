# Canada Labour Code s 230: the L4 encoding against Lean Canadian Law

This folder compares two formalisations of individual termination under the Canada Labour Code, s 230.
One is this subject's L4 encoding, `encodings/solo-2026-12`.
The other is the s 230 pilot in Lean Canadian Law, [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law) at commit `a8a44ff47aa2f1689a93ee88bea0b7f45ba8e6ad`.

**The comparison is ours.**
Lean Canadian Law's authors have not reviewed it, and nothing here speaks for them.
Each of their answers below is cited to a file and line at that commit, so a reader can check it there.
No file of theirs is copied into this folder, and none of their text is quoted: their inputs and answers are restated in L4's terms.
Their repository's licence is not one GitHub identifies: `gh api repos/richardsondx/lean-canadian-law --jq .license.spdx_id` printed `NOASSERTION` on 2026-12-17.

## What was compared

**Their side.**
Four evaluators in `CaLaw/Semantics/Labour.lean`: `covered` (line 25, whether a termination is established, s 230(3)), `matchesTier` (line 45, which reads `minimumWeeks` at lines 37-39, the weeks owed by months of service, s 230(1.1)), `violation` (line 71, notice and pay short of the weeks owed, s 230(1)) and `missed` (line 117, the statement of benefits not delivered by its outer deadline, s 230(2.2)).
Their file also proves each evaluator equal to a stated reading for every input of its types (`covered_iff` at line 30, `tier_iff` at 56, `violation_iff` at 85, `missed_iff` at 128; `semantic/labour.md:7-8`).
We did not build or run their Lean, and did not check those proofs.
Fifteen worked examples: the fourteen `example` lines at the end of that file (lines 135 to 148) and the worked example in `semantic/labour.md` (lines 41 to 44).

**Our side.**
The L4 encoding at commons `52df79801` (its version 0.7.1).
The seven rule modules the comparison imports are copied here byte for byte from `encodings/solo-2026-12/`, so this folder runs on its own and stays pinned to the version compared.
The encoding has since moved to 0.8.0, which refuses, with a reason, many cases that 0.7.1 answered with NOTHING.
Running this folder's two probe files against the 0.8.0 modules on build 109 (2026-12-17, not committed) changed no value and no trace: four assertions that expected NOTHING were refused.
The pinned copies are:

| module                   | sha256                                                             |
| ------------------------ | ------------------------------------------------------------------ |
| `clc-nouns.l4`           | `a76041fa9a3c12bc60894aade7ebac9607347a528a54c6b533b07f4885d9d1d8` |
| `clc-dates.l4`           | `aa9c6e336c46add30a38c7a9a617d8298ad6f016cbc2f4fac4752b7550288605` |
| `clc-regulations.l4`     | `4e46626b28da4b96024d6f00b271c244ad81fb099cda4ab696ba34947c391cc8` |
| `clc-code-ss-166-189.l4` | `35c4e6329d47d601ef69c2ce686ccfd525f241f5aa760f2858a8019ecc8fabeb` |
| `clc-division-x.l4`      | `c2e2ce29dec80f5468fa7664d9e3ac11f292b67a99d8b9a3c2b1c12a71964643` |
| `clc-division-xi.l4`     | `624652ff540896d0393f4d88b0e4c94a76834ff0708c8b39003f0f9377dbaee2` |
| `clc-test-cases.l4`      | `e5bfbf094667b8177213c49df870b79a2cce50ed39f366aa7a849b74cd0688a1` |

`clc-parity.l4` and `clc-parity-further.l4` both import `clc-parity-common.l4`, which holds the calendar choice and the builders the rows share.
`check.sh`, `fetch-main-l4.sh` and `traces.py` are copied from the same folder; `check.sh` differs only in its table of expected failures.

**How.**
The table of their answers was written and hashed before the L4 encoding was begun.
The agents that wrote the first draft of the encoding and its independent tests were not given that table or Lean Canadian Law's files.
All of the agents audited below did start with the commissioning session's notes loaded, which name Lean Canadian Law as a project to learn from and to compare with; from 2026-12-16 18:12 UTC, partway through the encoder's fourth round, those notes also said that this encoding of s 230 had been started for parity with it.
Nothing in the notes describes the pilot's content, and the calls show no read of it.
An audit of every tool call made by the encoder (468, over all its rounds), the independent tester (50), the two refuters (110 and 99) and the reviewer of the question layers (109) finds no read of Lean Canadian Law's files or of the table.
The encoding was then revised in six rounds, from version 0.2.0 to 0.7.1, and three findings of the comparison reached the encoder in them:

- after the first comparison run, that a lay-off fact the case does not state is read as absent with no fork registered; the encoder registered it as F-LAYOFF-UNKNOWN, so X5, classed S in that run for want of a fork, is F from the second run on;
- after the second, that a part payment under s 231(b) left its breach weeks late (row G3 of `clc-parity-further.l4`, a point their pilot does not model); the encoder was shown that probe, and listed the folder it was in, so it saw the names of the comparison's files, though its calls show no read of any other file in that folder;
- after the second, that the day the 2018 amendments came into force, which the encoder had inferred, decides many answers; the day now used was taken from the consolidation's metadata.

The brief the encoder worked from was written by someone who had read their worked example (X15 below), and it asked for a case in which one duty is met and another breached.
Each of their examples is then restated in the encoding's terms, with their answer as the expected value, in `clc-parity.l4`.
Their day numbers become real dates: day n is n January 2027, so the termination on day 30 is 30 January 2027.
The employee is paid $25 an hour for four regular weeks of 40 hours, so a week of wages is $1,000.
A row that fails is a difference, and every difference is put in one of four classes:

- **T**: their reading departs from the words of the Code;
- **L**: ours does;
- **F**: the words leave the point open, and the encoding registers both readings as a fork in its `NOTES.md`;
- **S**: scope or modelling: one side does not model the point, or models it differently.

## The fifteen examples

| row | their example                                                                                              | their answer                    | L4 answer                                                                     | same?                       |
| --- | ---------------------------------------------------------------------------------------------------------- | ------------------------------- | ----------------------------------------------------------------------------- | --------------------------- |
| X1  | laid off, exception known not to apply; 36 months; 1 week of notice and 2 weeks of pay (`Labour.lean:135`) | no violation                    | s 230(1) duty fulfilled                                                       | same                        |
| X2  | the same with 1 and 1 (`:136`)                                                                             | violation                       | duty not fulfilled; still owed, not breached                                  | same (status: F-230-1-TIME) |
| X3  | laid off, exception applies; 1 and 1 (`:137`)                                                              | no violation                    | not a termination under Division X                                            | same                        |
| X4  | terminated outright and laid off with the exception applying; 1 and 1 (`:138`)                             | violation                       | duty not fulfilled (run as terminated outright: a case holds one termination) | same                        |
| X5  | laid off, whether the exception applies unknown (`:139`)                                                   | not covered                     | deemed terminated                                                             | **differs** (F)             |
| X6  | 2 completed months (`:140`)                                                                                | no tier                         | no answer (NOTHING)                                                           | same                        |
| X7  | 3 completed months (`:141`)                                                                                | 2 weeks                         | 2 weeks                                                                       | same                        |
| X8  | 120 completed months (`:142`)                                                                              | 8 weeks                         | 8 weeks                                                                       | same                        |
| X9  | termination day 30, notice and pay, notice day 23, statement day 23 (`:143`)                               | not missed                      | statement duty fulfilled                                                      | same                        |
| X10 | the same, statement day 24 (`:144`)                                                                        | missed                          | breached                                                                      | same                        |
| X11 | notice and pay, notice day 16, no statement, asked day 17 (`:145`)                                         | missed                          | breached                                                                      | same                        |
| X12 | pay only, no statement, asked day 30 (`:146`)                                                              | not missed                      | not breached                                                                  | same                        |
| X13 | the same, asked day 31 (`:147`)                                                                            | missed                          | breached                                                                      | same                        |
| X14 | notice only, statement day 17, asked day 17 (`:148`)                                                       | missed                          | breached                                                                      | same                        |
| X15 | 36 months, 1 week of notice on day 23 and 2 weeks of pay, statement day 24 (`semantic/labour.md:41-44`)    | s 230(1) met, s 230(2.2) missed | s 230(1) fulfilled, s 230(2.2) breached                                       | same                        |

14 of the 15 are the same.
**X5** is the one difference.
Section 230(3) deems a lay-off a termination "except where otherwise prescribed by regulation", and Regulations s 30(1) lists the lay-offs that are not.
Neither text says what follows when the facts that would bring a lay-off within s 30(1) are not known.
Their pilot withholds coverage then (their usage note, `semantic/labour.md:19-21`).
The L4 encoding reads an unstated fact as absent, so the deeming applies; it registers that choice, with the other reading beside it, as fork F-LAYOFF-UNKNOWN.
Its NOTES add that with an unknown fact the employee's answer overstates the entitlement and the employer's overstates the duty.

## Beyond the fifteen examples

The encoding was also run on grids of inputs around every boundary: 131 month counts, 243 hire and termination dates, 118 notice-and-pay combinations and 490 statement deliveries.
Those grids are **not deposited**.
Their expected values come from a Python transcription of the readings their four theorems state, which we wrote and checked only against their fourteen `example` lines.
It is a derivative of Lean Canadian Law's code, and so is not published here either.
What they found, with the line of their files each point rests on:

|     | point                                              | their side                                                                                                                                                                                                                                                | L4                                                                                                                                                                                                                                                                                                                                                                                                                                             | class               |
| --- | -------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- |
| D1  | exception unknown (X5 above)                       | not covered: a missing exception finding blocks the deeming, but does not establish that the lay-off is not a termination (`Labour.lean:15-16`, `semantic/labour.md:19-21`)                                                                               | deemed terminated; the fork's other reading, NOTHING, is close to theirs but not the same                                                                                                                                                                                                                                                                                                                                                      | F, F-LAYOFF-UNKNOWN |
| D2  | fewer than three completed months                  | no tier, so no violation (`Labour.lean:37-39`, `:72`); their note adds that a false result does not show compliance (`semantic/labour.md:23-25`)                                                                                                          | no answer (NOTHING)                                                                                                                                                                                                                                                                                                                                                                                                                            | F, F-UNDER-3-MONTHS |
| D3  | weeks of notice and of pay in fractions            | whole weeks only (`semantic/labour.md:25-26`, `:46`)                                                                                                                                                                                                      | fractions count                                                                                                                                                                                                                                                                                                                                                                                                                                | F, F-FRACTIONS      |
| D4  | wages in place of notice                           | a count of weeks of regular pay, supplied (`Labour.lean:5-6`, `:60-64`; `semantic/labour.md:25-27`)                                                                                                                                                       | an amount, priced at the regular rate for the regular hours (Regulations s 31)                                                                                                                                                                                                                                                                                                                                                                 | S                   |
| D5  | dismissal for just cause, s 229.1                  | not modelled: `Employment` and `Offer` have no input for it (`Labour.lean:10-13`, `:60-64`), and their note asks the reader to establish applicability first (`semantic/labour.md:19`); if that is not done, `violation` reports a violation              | Division X does not apply                                                                                                                                                                                                                                                                                                                                                                                                                      | S                   |
| D6  | the statement when there is no covered termination | `missed` reads no coverage (`Labour.lean:102-106`, `:117`); their rule record makes a covered termination a condition of the duty and leaves that composition to the caller (`CaLaw/Rules/Labour.lean:35`, `semantic/interpretations/clc-230.json:77-79`) | no statement is owed                                                                                                                                                                                                                                                                                                                                                                                                                           | S                   |
| D7  | a shortfall of notice and pay                      | a violation: notice and pay together fall below the weeks owed, a Boolean with no date (`Labour.lean:60-64`, `:71-74`; `semantic/labour.md:14`)                                                                                                           | still owed, never breached: the Code sets no time for wages in place of notice                                                                                                                                                                                                                                                                                                                                                                 | F, F-230-1-TIME     |
| D8  | notice or termination before 1 February 2024       | the current table applies: the pilot reads one revision of the text (`semantic/labour.md:5-6`, `semantic/interpretations/clc-230.json:4`) and counts months only (`Labour.lean:37-39`)                                                                    | the earlier text of Division X governs under 2018, c. 27, s. 522, which speaks of notice given before that day and which the encoding reads as turning on the day the employer first acted (fork F-522); that text is not deposited, so no number of weeks is given. The day 1 February 2024 is the in-force date the consolidation's XML gives the amended s 230, not text of a commencement order, and we did not check it against the order | S                   |

On the grids, the tiers agree on all 131 month counts and on all 102 dates from 1 February 2024 on, and the statement deadlines agree on all 490 deliveries.
D8 accounts for the other 141 dates, on that one date.
None of the differences found is one where, on our reading of the words, either side departs from them; no lawyer has read either side against the Code.

## What each side leaves out

**Lean Canadian Law's pilot** (`semantic/labour.md:46-48`) leaves out evidence, calendar dates, fractions of a week, the procedure for a trade union and for displacement, and remedies.
It takes as supplied findings whether a lay-off falls within the exceptions (`Labour.lean:5-6`) and how many weeks of regular pay were given (`:60-64`), and it does not model s 229.1, the Regulations, or Division XI.
It records the French text of s 230 beside the English, with hashes, and says it checks its readings against both (`semantic/labour.md:3-4`, `semantic/interpretations/clc-230.json`); we did not check that, and this folder does not use the French text.
What it has that the L4 encoding lacks is proof of its evaluators: each is proved equal to its stated reading for every input.

**The L4 encoding** leaves out the French text, Division IX (group termination) except where the provisions in scope refer to it, Regulations s 19(6) and s 20, whether Part III applies to the employer at all, complaints and remedies, 2018, c. 27, s. 521, and the earlier text of Division X that s 522 keeps alive (its `NOTES.md`, scope and fork F-521).
The readings registered as forks in its `NOTES.md` have not been ruled on.
It has no proof of any evaluator against a stated reading.
It has one property proved, its month count, by four assertions (next section); otherwise what it offers is assertions and traces run on three compiler builds, not theorems.
No lawyer has read it against the Code.

## One property proved

Their evaluators take the number of completed months as supplied.
The encoding computes it from two dates (`months completed`, in `clc-dates.l4`), and `l4 prove` checks that computation for every pair of dates.
Save this beside `clc-dates.l4` under a new name, such as `months-proof.l4`, and run `l4 prove` on it:

```l4
IMPORT prelude
IMPORT daydate
IMPORT `clc-dates`

§ `the count of completed months`
    GIVEN start IS A DATE
          day   IS A DATE

#ASSERT (start AT MOST day) IMPLIES (day AT LEAST `add months` start (`months completed` start day))
#ASSERT (start AT MOST day) IMPLIES (day LESS THAN `add months` start ((`months completed` start day) PLUS 1))
#ASSERT (day LESS THAN start) IMPLIES (`months completed` start day EQUALS 0)

§ `add months rises with its count`
    GIVEN first IS A DATE
          n     IS A NUMBER

#ASSERT (n AT LEAST 0 AND n EQUALS FLOOR n) IMPLIES (`add months` first n LESS THAN `add months` first (n PLUS 1))
```

For a first day on or before the day, the first two assertions say that the count is a number m with the day on or after `add months` start m and before `add months` start (m PLUS 1), and the fourth says that `add months` rises with its count, so no other whole number does.
For a day before the first day, the third says that the count is 0.
With the `unstable-20261218-06ddf83` prerelease and z3 4.16.0, on 2026-12-18, it reports 4 proved, 0 refuted, 0 unknown, and lists the imported rules it followed without its own safety check, `add months` among them.
What is proved is that the count agrees with `add months` and with reading (A) of fork F-COMPLETED, that a period is complete on the day N months after the first day.
It is not proved that the Code counts so: reading (Q), which the independent tests of the encoding take, completes it a day earlier, and `add months` itself is fork F-MONTH.
Delete the file before running `check.sh`, which runs every `.l4` file in this folder.

Their `tier_iff` still has no counterpart here.
The rule that sets the weeks of s 230(1.1) returns `MAYBE NUMBER`, and in the 0.8.0 encoding its arm for under three months is a `REFUSE`; `l4 prove` reads neither, so an assertion about that rule for every number of months comes back `unknown`, on this folder's copy of the modules and on the 0.8.0 encoding's alike.

## Running it

```
L4=/path/to/l4 ./check.sh                 # also fetches the newest main build and compares
L4=/path/to/l4 python3 -I traces.py clc-parity.l4
L4=/path/to/l4 python3 -I traces.py clc-parity-further.l4 1
```

With the `unstable-20261216-c9fac6b` prerelease as `L4`, on 2026-12-17:

- `check.sh` against `main` 1.7.116 and again with `L4_MAIN_BUILD=98`: 10 modules, 21 assertions satisfied, 1 failed (X5, expected), 0 refused, every module the same on both builds;
- `traces.py` on `clc-parity.l4`: 12 traces, 13 expectations, all met;
- `traces.py` on `clc-parity-further.l4`: 11 traces, 12 expectations, 1 unmet as expected (G1, where the expected value is their `violation`; D5 above).

The same trace results were measured with `main` 1.7.116 and 1.6.98 as `L4`.

`clc-parity-further.l4` holds ten rows (G1 to G10) on points their pilot does not model: s 229.1, the Regulations' lay-off exceptions computed from facts, ss 231 and 232, Division XI severance, the s 230(2) redundancy notice, what the statement sets out, continuity of employment, s 522 and the regular hours of Regulations s 31.
Except in G1, their pilot has no answer to compare, so the expected values there are written from the words of the Code and the Regulations and from the encoding's fork register.
