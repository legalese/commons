# NOTES: 21 CFR 520.441(d)(4)(iii)(C), may a treated swine be slaughtered for food now

Encoding `legalese-sonnet-5.5-d4iiiC`: a single Sonnet 5.5 agent working alone from the brief of the Bommarito session, 2026-12-17.

**Status: draft, written 2026-12-17.**
No domain expert has read it against the text.
How each claim below was checked: quotations of the text, and the locators on every `@ref`, by `srcrefs.py check --refs` and `--strict` (output below);
assertion counts by `check.sh` (output below, pasted from its run, not typed);
solver verdicts by `proofs/prove.sh` (output below);
that the 2025 text of paragraphs (b)(1), (b)(3) and (d)(4)(iii)(C) is the text printed by the 2023 rule, by comparing the two with whitespace squeezed (identical).

**Target: `main`, build 109 or later.**
Decided by Claude 2026-12-16, pending Meng's review: build 109 is the first `main` build that reads `REFUSE`, and honest abstention is part of what this encoding shows.
Written with the unstable prerelease `unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16)`; compared with `main` 1.7.116 (the build that `check.sh` picks by default, which it takes to be the newest) and with `main` 1.6.109.
The proofs target `unstable` (they use a section `GIVEN`, which `main` does not read), so `check.sh` does not run them.

## Seat

A producer whose animals were treated with chlortetracycline powder, asking whether an animal may be slaughtered for food now, given its treatment and the sponsor whose product was used.
Why this seat: paragraph (C) says "Do not slaughter animals for food within 5 days of treatment", so the person the rule is applied to is the one who holds the animal.
There is no seat for the Food and Drug Administration.
The seat layer is `c520441-seat.l4`: three exported questions (may I slaughter now; how long is the withdrawal period in hours; did my use follow the conditions of use), each with `@export` and a `@desc` on every input, and the cases in `c520441-cases-seat.l4`.
The first question reads, as exported, "May this treated animal be slaughtered for food now, so far as (C) goes?", and `true` answers yes: the withdrawal period in (C) has run and (C) does not bar slaughter now; `false` means (C) bars it.
`true` is not a clearance on any other ground (paragraph (c) sends the reader to § 556.150 for tolerances, which is not in the sources).
The wording of that export was corrected on 2026-12-17: it had asked "Does (C) bar slaughtering ... now?", the opposite of what `true` means, and a caller who took it at its word would have read every answer backwards.
The first question takes twelve inputs, because the three forks that the review made inputs (F1's third value, F2, F8) need facts the earlier version did not ask for: the hours since the first treatment, which treatment the clock counts from, how to read a use that broke the conditions, and the four facts of the use.

## What is encoded and what is not

Encoded: every sentence of paragraph (d)(4)(iii)(C), with paragraph (b) so far as it says which sponsor's product may be used as in paragraph (d)(4)(iii).
The sponsor is an input: an enumeration of the four numbers (C) names (066104, 069043, 069254, 076475) plus one constructor for any other sponsor, so that a producer whose product is some other sponsor's can ask and be refused (fork F5).
Elapsed time is an input in hours, in two counts, since the first treatment and since the last, with an input saying which one "within 5 days of treatment" counts from (fork F2).
Not encoded: the rest of the section, each other paragraph of (d)(4) with a row of its own (rows 7, 8, 9, 10 and 16 of the coverage table) and the rest of the section in one row (row 17).
One edition only: the annual edition revised as of 1 April 2025, the authoritative text deposited as `cfr21-520.441.txt`.
The 2023 rule (88 FR 16543) is read as evidence for fork F1 and is not a vintage of its own: its text of (b)(1), (b)(3) and (C) is the same as the 2025 text.

Modules, in reading order: `c520441-nouns.l4` (the types), `c520441-b-sponsors.l4` (paragraph (b)), `c520441-d4iiiC.l4` (the rules of (C)), `c520441-seat.l4` (the seat layer, which carries the `REFUSE`s a person meets), then `c520441-tests.l4` and `c520441-cases-seat.l4`, and `proofs/` (not run by `check.sh`).
The slaughter bars in `c520441-d4iiiC.l4` are plain BOOLEANs and NUMBERs over enumerations with no `REFUSE`, so that `l4 prove` can reach them; a `REFUSE` makes a rule `out of fragment`, which was measured on a ten-line file before the modules were written; the one `REFUSE` in that module is in `the withdrawal period in hours that paragraph (C) prescribes for the sponsor`, for a sponsor (C) does not name, and the proofs do not call it.
What (C) prescribes is kept apart from whether anyone complied with it: `the conditions of use that paragraph (C) prescribes` returns the values (a fresh solution each day, the sole source, at most 5 days, a veterinarian), and `the use followed the conditions of use` compares an observed use with them.
What the text permits is kept apart from what was done: the bars say what (C) forbids at a given time; nothing in them reads whether the producer complied with the conditions on use.
Time is a NUMBER of hours; the rules do no date arithmetic.

## Levels (Bommarito's rungs; "L4" below always means the language)

Level 0, source text and provenance: every rule is under the quoted line of the deposited text, with `@ref` locators, checked by `srcrefs.py`.
Level 1, outline and cross-references: the coverage table below, and paragraph (b)'s three listings as three predicates that the rules of (C) read.
Level 2, typed quantities, dates and definitions: periods are hours, the four sponsors are an enumeration, the two readings of the text are enumerations, "5 days" is written as 5 times the hours in a day.
Level 3, executable rules and solver checks: the rules run, and all three proof obligations are answered by the solver (two proved, one refuted with a counterexample).
Level 4, facts, judgment and legal weight: which sentence governs No. 069254 (F1), which treatment the clock counts from (F2), what "within" means at the edge (F3) and whether a day is 24 hours (F4) are left as inputs or flagged; the encoding does not settle them.

## Coverage table

Line numbers are those of `registers/source-bundle/cfr21-520.441.txt`.

| Row | Provision | Lines | Disposition | Where, or why not |
| --- | --- | --- | --- | --- |
| 1 | Heading of § 520.441 | 2 | inert | a title |
| 2 | (b) first sentence: "See sponsors in § 510.600(c) of this chapter for use as in paragraph (d) of this section." | 5 | out-of-scope | it points to § 510.600(c), which is not in the sources; what (b)(1) to (b)(3) list is all the encoding reads |
| 3 | (b)(1) No. 069254 for use as in paragraph (d) | 6 | encoded | `paragraph (b)(1) lists the sponsor for use as in paragraph (d)(4)(iii)` |
| 4 | (b)(2) No. 066104 for (d)(4)(i)(A), (d)(4)(i)(B) and (d)(4)(ii) through (d)(4)(iv) | 7 | encoded | `paragraph (b)(2) lists the sponsor ...`, so far as it reaches (d)(4)(iii); its other uses are out of scope |
| 5 | (b)(3) Nos. 069043 and 076475 for (d)(4)(i)(A), (d)(4)(i)(B) and (d)(4)(ii) and (iii) | 8 | encoded | `paragraph (b)(3) lists the sponsor ...`, so far as it reaches (d)(4)(iii) |
| 6 | (d)(4) lead-in: the uses "reviewed by the National Academy of Sciences/National Research Council (NAS/NRC) and found effective" | 23 | inert | says how the uses came to be listed; it has no rule in it |
| 7 | (d)(4)(i) Chickens, (A) to (C) with their indications and limitations | 24-32 | out-of-scope | another animal; the brief scopes (d)(4)(iii)(C) |
| 8 | (d)(4)(ii) Growing turkeys, (A) and (B) | 33-38 | out-of-scope | another animal |
| 9 | (d)(4)(iii)(A) Amount; the heading "Swine" | 39 | out-of-scope | the dose is out of scope; the heading "Swine" is used, as the animal the seat asks about (fork F6) |
| 10 | (d)(4)(iii)(B) Indications for use | 40 | out-of-scope | what the drug is for, not when an animal may be slaughtered |
| 11 | (d)(4)(iii)(C) sentence 1: "Prepare fresh solution daily as the sole source of chlortetracycline." | 41 | encoded | two leaves, `the fresh-solution condition is met` and `the sole-source condition is met` |
| 12 | (C) sentence 2: "Do not use for more than 5 days." | 41 | encoded | `the days-of-use limit is met` |
| 13 | (C) sentence 3: "For Nos. 066104, 069043, 069254, and 076475: Do not slaughter animals for food within 5 days of treatment." | 41 | encoded | `the 5-day sentence bars slaughter` |
| 14 | (C) sentence 4: "For No. 069254: Do not slaughter animals for food within 24 hours of treatment." | 41 | encoded | `the 24-hour sentence bars slaughter`; the fork with row 13 is F1 |
| 15 | (C) sentence 5: "Federal law restricts this drug to use by or on the order of a licensed veterinarian." | 41 | encoded | `the veterinarian condition is met`; read as a fourth condition on use (fork F7, assumed, not ruled) |
| 16 | (d)(4)(iv) Calves, beef cattle, and nonlactating dairy cattle, (A) to (C) | 42-44 | out-of-scope | other animals |
| 17 | The rest of § 520.441: (a) Specifications, (c) Related tolerances, (d)(1), (d)(2), (d)(3) and (d)(5) | 4, 9-22, 45-66 | out-of-scope | not paragraph (d)(4)(iii)(C) or (b); (c) sends the reader to § 556.150, which is not in the sources |
| 18 | Citation line and editorial note | 67-69 | inert | a source credit and a pointer to the List of CFR Sections Affected |

Row counts by disposition: encoded 8 (rows 3, 4, 5, 11, 12, 13, 14 and 15), inert 3 (rows 1, 6 and 18), out-of-scope 7 (rows 2, 7, 8, 9, 10, 16 and 17), deferred 0; 18 rows in all.

## Fork register

Each fork is an input of the seat layer unless it says otherwise: a person chooses a value, and the encoding does not take one for them.
Where it is an input, it is tested at both values (`c520441-tests.l4`, `c520441-cases-seat.l4`).

**F1. The two sentences of (C) that name No. 069254.** Input `how to read the two sentences that name No. 069254`, three values (the third added after the adversarial review of 2026-12-17).
"For Nos. 066104, 069043, 069254, and 076475: Do not slaughter animals for food within 5 days of treatment. For No. 069254: Do not slaughter animals for food within 24 hours of treatment." (`src:41`)

- `both sentences apply, so 5 days governs`. Text supporting it: No. 069254 is in the first sentence's list, which names it with the others and has no exception for it; the second sentence is a further prohibition ("Do not slaughter ... within 24 hours"), and nothing in it says "instead", "except" or "rather than"; a producer can obey both at once by waiting 5 days. The 2023 rule reprints the whole of (C), both sentences together, as item 9 (`src:fr88-16543:1206-1216`), and describes the change to (b) and (C) only as revising "the sponsor listings for uses of chlortetracycline in drinking water of various food-producing animals" (`src:fr88-16543:771-774`); if the first sentence's naming of No. 069254 did nothing, the 2023 rule revised a listing in which a name did nothing. That last step is an inference: the deposited text does not say which names the 2023 rule added.
- `the specific sentence displaces the general one, so 24 hours governs`. Text supporting it: the second sentence is addressed to No. 069254 alone and states a different period for it, and two periods stated for one sponsor in successive sentences are naturally read as the narrower, later sentence giving that sponsor's own period; within the same section, No. 069254 is the only sponsor (b) lists for use as in (d)(5) (it is listed for all of (d), `src:6`, and the other three only for (d)(4), `src:7-8`), and the swine entry of (d)(5), (d)(5)(iii)(C), says "do not administer to swine within 24 hours of slaughter" (`src:63`), so a 24-hour limit for swine is what the section gives that sponsor elsewhere. That specific governs general is a rule for reading, not a word of the text.
- The 2023 rule's wording does not settle it: it says nothing of what No. 069254's periods are, and I could not tell from the deposited text which of the two sentences it added or kept.
  The wording of (C) before 2023 (the annual edition revised as of April 1, 2022) is not deposited and would show which sentence about No. 069254 is the older.
- `the two sentences govern different products of No. 069254, so the sponsor number alone does not fix the period`. Raised by the adversarial review (lower confidence), adopted as an input value by the Bommarito session's lead. Text that leaves it open: paragraph (a) specifies more than one product ("not less than 15 milligrams per gram chlortetracycline hydrochloride, or chlortetracycline bisulfate equivalent to 25.6, 64 or 102.4 grams per pound", `src:4`); the (d)(4) lead-in covers "chlortetracycline hydrochloride or chlortetracycline bisulfate in drinking water or drench" (`src:23`); and No. 069254 is the sponsor (b) lists for all of (d) (`src:6`), so it is the one with several approved uses in the section. On this reading each sentence governs some of No. 069254's products, and the sponsor number alone does not fix the period. Nothing in (d)(4)(iii) mentions a product or a strength, so the text gives no hook linking either sentence to a product: this is a reading the text permits and does not support. The seat refuses for No. 069254 under it, for both the slaughter question and the period question; for the other three sponsors it changes nothing. The rule layer, called for No. 069254 under it, answers as if both sentences may apply and nothing relies on that (`the sponsor number fixes the withdrawal period` is what the seat asks).
- Under "both sentences apply" the 24-hour sentence changes no answer at any hour, because every hour it bars is already barred by the 5-day sentence (the grid below, and obligation 2 of the proofs): the sentence is then a dead letter, which is the strongest point for the displacement reading, and the strongest against it is that nothing in the text says it displaces.
- Taken: no default; the seat asks. It matters only for No. 069254: the other three sponsors are barred for 5 days under both values.

**F2. Which treatment the elapsed time counts from.** Input `which treatment the clock counts from`, two values (`from the last treatment`, `from the first treatment`), with two hour counts, `the hours since the last treatment` and `the hours since the first treatment`.
Made an input after the adversarial review of 2026-12-17: before it, the encoding took the last treatment by an instruction in a `@desc`, so the same animal, asked at hour 130 after the first dose of a 5-day course, got `true` or `false` by what the caller typed.
The text says "within 5 days of treatment" (`src:41`) and does not say the first or the last; the same paragraph lets a course run "not more than 5 days", so a treatment can be a course of several days.
- `from the last treatment`. Supporting reasoning (purpose, not text): counting 5 days from the first dose of a 5-day course would end the bar about the time the last dose is given, so the bar would do nothing for the longest permitted course; counting from the last dose keeps the animal from slaughter for 5 days after the drug was last given.
- `from the first treatment`. Supporting text: "of treatment", read as the start of the treatment; the paragraph also says "Do not use for more than 5 days", which bounds the course and so, on this reading, bounds how late the bar ends.
- The review's case, tested both ways: a course of doses at hours 0 to 96, asked at hour 130 after the first dose, is 34 hours after the last. For No. 066104 the 5-day bar is still running counted from the last treatment (`false`) and has run counted from the first (`true`) (`c520441-cases-seat.l4`, section "Which treatment the clock counts from").
- For a single dose the two counts are equal and the reading does not matter. The seat refuses where the first treatment is less far back than the last, and where the last is negative.
- F3, below, acts on the count the reading names.
- Taken: no default; the seat asks.

**F3. Whether exactly 120 hours (or exactly 24 hours) is still "within".** Input `how to read a slaughter exactly at the end of a period`, two values.
"within 5 days of treatment" is a bar that has run out at some instant; the text does not say whether at the instant itself the animal is still within it (the bar is closed, `exactly at the end is still within`) or no longer within it (open, `exactly at the end is no longer within`).
One input governs both periods, because the text uses the same word for both; the encoding cannot give the two periods different edges.
Taken: no default.
It matters only at exactly 24 and exactly 120 hours (the grid below).

**F4. Whether a day is 24 elapsed hours.** Not an input: `the number of hours in a day` is 24, so "5 days" is 120 hours.
The brief for this encoding says "Within 5 days is 120 hours"; the text does not say.
The other reading is a calendar day (an animal treated on a Monday afternoon is still within 5 days until the end of the following Saturday).
It would change every answer in the window and is not encoded.

**F5. A sponsor the text does not name.** Not an input; an enumeration constructor, `a sponsor not named in paragraph (d)(4)(iii)(C)`, and a refusal.
The brief gives the sponsor number as an enumeration of the four numbers the text names and also asks for a test of a sponsor not named in (C); the fifth constructor reconciles the two, and it is not in the text.
`paragraph (C) bars slaughter` is `false` for it, which is a true statement about what (C) says and is not a permission; the seat layer refuses, because (b) lists no such sponsor for use as in (d)(4)(iii) and (C) names no period for it.
The first sentence of (b) sends the reader to § 510.600(c) for sponsors, which is not in the sources, so whether another sponsor's product has its own withdrawal time is not answered here.

**F6. An animal other than swine.** Not an input; an enumeration constructor and a refusal.
Paragraph (d)(4)(iii) is headed "Swine" (`src:39`); the other paragraphs of (d)(4) give the other animals' limitations, which are not encoded.
The seat refuses for an animal other than swine, and the animal check comes before the sponsor check.

**F7. The veterinarian sentence as a condition on use.** Not an input (assumed, not ruled).
"Federal law restricts this drug to use by or on the order of a licensed veterinarian" (`src:41`) states a restriction that other law makes; whether this section itself prescribes it is not clear.
It is encoded as a fourth leaf of the conditions on use so that every sentence of (C) has a place; a reviewer who reads it as a recital would delete one leaf and one input.

**F8. What a use that broke the conditions of use does to the withdrawal clock.** Input `how to read a use that broke the conditions of use`, two values; the four facts of the use are inputs of the slaughter question.
The text sets withdrawal periods in the same paragraph as "Prepare fresh solution daily as the sole source of chlortetracycline. Do not use for more than 5 days." (`src:41`) and does not say what a use that broke them does to the clock. Made an input after the adversarial review of 2026-12-17; before it the encoding answered "yes, you may slaughter" for a producer whose 9-day course it said the text did not cover.
- `paragraph (C) still governs a use that broke the conditions of use`. Supporting: (C) states the withdrawal periods in sentences of their own ("Do not slaughter animals for food within 5 days of treatment"), with no condition that the use followed the other sentences, and a rule that kept residue out of food would not lapse because a use was wrong; the slaughter answer is then the bar's answer whatever the use facts are.
- `the withdrawal period assumes labelled use, so this section does not answer for a use that broke the conditions of use`. Supporting: the periods are given for use as the paragraph labels it (a fresh solution, the sole source, not more than 5 days, by or on the order of a veterinarian); a longer or different use is not the use the period was set for, and the text does not say what period fits it. The seat then refuses, with a reason saying so, whenever any of the four conditions failed; a use that followed all of them is answered as before.
- The slaughter question and the conditions-of-use question stay separate functions: `did my use follow the conditions of use` compares an observed use with what (C) prescribes and does not read the clock; the slaughter question calls it only to decide whether to refuse under the second value.
- The independent tests assume the first value and pass under it.
- Taken: no default; the seat asks.

**F9. Impossible numbers.** Not an input.
A negative number of hours since the last treatment, a first treatment less far back than the last, and a negative number of days of use are refused, each with its own reason.
The days check is in `did my use follow the conditions of use` and in the slaughter question.

No other ambiguity in the text of (b) or (C) was found. "(d)(4)(ii) through (d)(4)(iv)" in (b)(2) is read as the range (ii), (iii), (iv), so it includes (iii) (`src:7`); that is the ordinary reading of "through" and is tested.
"Do not use for more than 5 days" is read so that exactly 5 days is allowed (not more than 5), and 5.5 days is not; tested.

## Answer table

The withdrawal period that (C) prescribes for each sponsor, in hours (`the withdrawal period in hours that paragraph (C) prescribes for the sponsor`):

| Sponsor | Both sentences apply | The specific sentence displaces the general one |
| --- | --- | --- |
| No. 066104 | 120 | 120 |
| No. 069043 | 120 | 120 |
| No. 069254 | 120 | 24 |
| No. 076475 | 120 | 120 |
| a sponsor not named in (C) | refuses: no period prescribed | refuses: no period prescribed |

Whether a slaughter this many hours after the last treatment is allowed by (C) (`paragraph (C) bars slaughter` is false), for a sponsor whose governing period is 120 hours, and for one whose governing period is 24 hours, under each reading of F3.
"no" means (C) bars slaughter; "yes" means it does not.

| Governing period and F3 | 23 | 24 | 25 | 119 | 120 | 121 | 144 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 120 hours, exactly at the end is still within | no | no | no | no | no | yes | yes |
| 120 hours, exactly at the end is no longer within | no | no | no | no | yes | yes | yes |
| 24 hours, exactly at the end is still within | no | no | yes | yes | yes | yes | yes |
| 24 hours, exactly at the end is no longer within | no | yes | yes | yes | yes | yes | yes |

The 120-hour rows apply to Nos. 066104, 069043 and 076475 under both values of F1 and to No. 069254 if both sentences apply; the 24-hour rows apply to No. 069254 if the specific sentence displaces the general one.
Every cell of the first table and every cell of the second, for every sponsor named in (C), was run: the grid in `c520441-tests.l4` has 112 assertions (3 sponsors named only in the 5-day sentence, 2 readings of F1, 2 of F3, 7 hours, and No. 069254 with 2 readings of F1, 2 of F3 and 7 hours).

## What the text turns out to say

1. **The 2025 text of (b)(1), (b)(3) and (d)(4)(iii)(C) is the 2023 rule's text word for word.**
   Compared with whitespace squeezed (`src:6`, `src:8`, `src:41` against `src:fr88-16543:1188-1189`, `1195-1197` and `1206-1216`).
   So the 2023 rule does not help with F1 beyond showing that both sentences were published together.
   The citation line of the 2025 text, `src:67`, gives only "[57 FR 37324, Aug. 18, 1992]", although the section was revised after 1992: the deposited metadata for the 2023 document (`fr88-16543.meta.json`, `lsa_note`) records that the 2025 volume's List of CFR Sections Affected lists this 2023 revision of (b)(1), (b)(3) and (d)(4)(iii)(C), and an earlier one of (b)(1) in 2021 (86 FR); neither is deposited.
   So the annual edition's citation line is not a complete amendment history of the section.
2. **Every sponsor (C) names is listed by (b) for use as in (d)(4)(iii), and no other is.**
   (b)(1) lists 069254 for all of (d); (b)(2) lists 066104 for (d)(4)(ii) through (iv); (b)(3) lists 069043 and 076475 for (d)(4)(ii) and (iii).
   The four sets coincide, which is why `paragraph (b) lists the sponsor ...` and `the 5-day sentence names the sponsor` agree on every sponsor (tested).
3. **No. 069254 alone is listed for (d)(5), whose swine entry has a 24-hour limit (`src:63`)**, while (d)(4)(iii)(C) gives it both a 5-day and a 24-hour bar. This is the main evidence for each side of F1, and it settles neither.
4. **Counted from "treatment", a 5-day course and a 5-day bar are different things (F2).**
   "Do not use for more than 5 days" and "within 5 days of treatment" are both in (C); on the first-dose reading they would together let an animal on the longest course be slaughtered at about the time its last dose is given. Both readings are inputs and are tested.
5. **The seat's first answer is not a clearance.** `true` says only that the (C) bar has run.

## What `check.sh` prints

Target `main`.
Run with the unstable prerelease as `L4`, with `XDG_DATA_HOME` pointing at an empty folder so that a copy of the library in the user's data folder cannot be picked up (without it `l4` prints a "Multiple differing copies of module" notice on this machine that is not a diagnostic of the encoding), and `JL4_LIBRARY_PATH` unset.
The main build it compared with is the one on the second line of each output.

With the default `main` build (the newest one `check.sh` found):

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.116 (main, e6f53e1, 2026-12-14)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
c520441-b-sponsors.l4                          0         0       0        0         0 |      0         0       0        0  same
c520441-cases-seat.l4                          0        94       0        0         0 |      0        94       0        0  same
c520441-d4iiiC.l4                              0         0       0        0         0 |      0         0       0        0  same
c520441-nouns.l4                               0         0       0        0         0 |      0         0       0        0  same
c520441-seat.l4                                0         0       0        0         0 |      0         0       0        0  same
c520441-test-independent.l4                    0       336       0        0         0 |      0       336       0        0  same
c520441-tests.l4                               0       229       0        0         0 |      0       229       0        0  same
TOTAL (7 modules)                              0       659       0        0           |      0       659       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.7.116 (main, e6f53e1, 2026-12-14), clean=true
```

With `L4_MAIN_BUILD=109`, the build from which `REFUSE` is read:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.109 (main, 4c887e0, 2026-11-04)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
c520441-b-sponsors.l4                          0         0       0        0         0 |      0         0       0        0  same
c520441-cases-seat.l4                          0        94       0        0         0 |      0        94       0        0  same
c520441-d4iiiC.l4                              0         0       0        0         0 |      0         0       0        0  same
c520441-nouns.l4                               0         0       0        0         0 |      0         0       0        0  same
c520441-seat.l4                                0         0       0        0         0 |      0         0       0        0  same
c520441-test-independent.l4                    0       336       0        0         0 |      0       336       0        0  same
c520441-tests.l4                               0       229       0        0         0 |      0       229       0        0  same
TOTAL (7 modules)                              0       659       0        0           |      0       659       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261216-c9fac6b (unstable, c9fac6b, 2026-12-16), clean=true; main-check 1.6.109 (main, 4c887e0, 2026-11-04), clean=true
```

`l4 run` on every module prints no `DiagnosticSeverity_Error` and no `_Warning`.
No assertion is expected to fail (`expected_failed` is empty): there is no test file that is meant to be red.
I did not run `L4_MAIN_BUILD=98`, because the encoding uses `REFUSE`, which build 98 does not read (the brief's target is build 109 or later).
A first run on `main` found `BUT WITH` unread (`unexpected WITH`), and the test fixtures were rewritten with `WITH`.

The quotations and `@ref` locators, `srcrefs.py check --refs` then `--strict`, run in this folder with `../../registers/source-bundle/cfr21-520.441.txt` as the raw file:

```
srcrefs check: 9 src: lines, 5 runs, 23 locators, 0 problems
srcrefs check: 9 src: lines, 5 runs, 23 locators, 0 problems
```

Mutations: the tests, the cases and the independent tests were run against a copy of the rules with one deliberate change at a time, ten changes in all; each made at least two assertions fail or refuse across the three files: 5 days made 4 (84); the "within" comparison made strict (22); 24 hours made 25 (16); No. 076475 dropped from (b)(3) (73); the days limit made strict (19); the first-treatment clock made to read the last (5); the product reading ignored (5); the labelled-use refusal removed (12); the first-before-last check removed (2); the negative-days check of the conditions question removed (2). So the tests are not restating the code.

## Proofs

`proofs/prove.sh` copies the modules and `proofs/c520441-proofs.l4` into a fresh directory and runs `l4 prove` there.
The proofs target `unstable`; the binary was `unstable-20261216-c9fac6b`.
Output:

```
l4 prove: c520441-proofs.l4
  proved   c520441-proofs.l4:22:1-137  #ASSERT (`the 5-day sentence names the sponsor` OF sponsor) IMPLIES (NOT (`paragraph (C) bars slaughter` OF sponsor, `reading: both`, edge, 144))  (the evaluator agreed at 10 sample points, 8 of them where the premises hold)
  proved   c520441-proofs.l4:23:1-141  #ASSERT (`the 5-day sentence names the sponsor` OF sponsor) IMPLIES (NOT (`paragraph (C) bars slaughter` OF sponsor, `reading: specific`, edge, 144))  (the evaluator agreed at 10 sample points, 8 of them where the premises hold)
  proved   c520441-proofs.l4:27:1-174  #ASSERT (NOT (`paragraph (C) bars slaughter` OF `No. 069254`, `reading: both`, edge, hours)) IMPLIES (NOT (`paragraph (C) bars slaughter` OF `No. 066104`, `reading: both`, edge, hours))  (the spot check reached no point where the premises hold: none of the 36 sample points met them; z3 found one that does, at edge = `exactly at the end is no longer within`, hours = 120, and the evaluator agreed there, so the claim was checked at one point where the premises hold)
  refuted  c520441-proofs.l4:30:1-182  #ASSERT (NOT (`paragraph (C) bars slaughter` OF `No. 069254`, `reading: specific`, edge, hours)) IMPLIES (NOT (`paragraph (C) bars slaughter` OF `No. 066104`, `reading: specific`, edge, hours))
      counterexample: edge = `exactly at the end is no longer within`, hours = 24
      the evaluator agrees: the assertion is FALSE there
  refuted  c520441-proofs.l4:33:1-202  #ASSERT (NOT (`paragraph (C) bars slaughter` OF `No. 069254`, `reading: specific`, `edge: within`, hours)) IMPLIES (NOT (`paragraph (C) bars slaughter` OF `No. 066104`, `reading: specific`, `edge: within`, hours))
      counterexample: hours = 25
      the evaluator agrees: the assertion is FALSE there
  refuted  c520441-proofs.l4:34:1-202  #ASSERT (NOT (`paragraph (C) bars slaughter` OF `No. 069254`, `reading: specific`, `edge: beyond`, hours)) IMPLIES (NOT (`paragraph (C) bars slaughter` OF `No. 066104`, `reading: specific`, `edge: beyond`, hours))
      counterexample: hours = 24
      the evaluator agrees: the assertion is FALSE there
  decided  c520441-proofs.l4:38:1-96  #ASSERT NOT (`paragraph (C) bars slaughter` OF `No. 069254`, `reading: specific`, `edge: within`, 72)
      by evaluation: assertion satisfied
  decided  c520441-proofs.l4:39:1-90  #ASSERT `paragraph (C) bars slaughter` OF `No. 066104`, `reading: specific`, `edge: within`, 72
      by evaluation: assertion satisfied
coverage: 8 #ASSERT: 2 decided by evaluation, not re-proved; 6 obligations: 3 proved, 3 refuted, 0 unknown
not attempted: well-definedness obligations that no #ASSERT asks for; #ASSERTs in imported files; imported rules followed without the safety check, which reads only this file (`the number of hours in a day`, `the period of the 5-day sentence, in hours`, `the period of the 24-hour sentence, in hours`, `the 5-day sentence names the sponsor`, `the 24-hour sentence names the sponsor`, `the 5-day sentence applies to the sponsor`, `the 24-hour sentence applies to the sponsor`, `a slaughter this many hours after treatment is within the period`, `the 5-day sentence bars slaughter`, `the 24-hour sentence bars slaughter`, `paragraph (C) bars slaughter`)
solver: Z3 version 4.16.0 - 64 bit
(l4 prove exit status 2)
prove.sh: PASS (verdicts in file order: proved proved proved refuted refuted refuted decided decided )
```

What each line is:

- Obligation 1, at 144 hours every named sponsor's product allows slaughter, under both readings of F1 (lines 22 and 23 of the proofs file), with F3 free so that it holds under both values and the sponsor free with the premise that (C) names it: `proved`, twice.
- Obligation 2, under "both sentences apply", whenever No. 069254 allows slaughter so does No. 066104 (line 27): `proved`. The line says the sample points met no premise and z3 found one, at `edge = exactly at the end is no longer within`, `hours = 120`, where the evaluator agreed, so the proof is not vacuous.
- Obligation 3, the same claim under "the specific sentence displaces the general one" (line 30): `refuted`, with `edge = exactly at the end is no longer within`, `hours = 24`, which is a time between 24 and 120 hours at the edge of the 24-hour period. Lines 33 and 34 fix F3 at each value: `refuted` at `hours = 25` when exactly at the end is still within, and at `hours = 24` when it is no longer within. At 25 hours, No. 069254's product allows slaughter and No. 066104's does not.
- The two ground witnesses (lines 38 and 39) are decided by the evaluator: at 72 hours No. 069254 allows slaughter and No. 066104 does not, under the displacement reading, whichever value F3 takes.

## Departures from the commons guide, ordered by the brief

The commons guide (section 5) says to use no `REFUSE`, `#ASSERT REFUSED` or `BECAUSE`, so that the stable binary reads the file.
The brief for this encoding sets that aside: `REFUSE` and `#ASSERT REFUSED ... BECAUSE` are used (build 109 reads them, build 98 does not).
The `BECAUSE` of an `#ASSERT REFUSED` is on the line after it, indented, which is the one continuation `l4` allows.
No dates occur, so the brief's rule on `DATE_FROM_DMY` did not arise.
Nothing in this encoding uses `ASSUME`, `TYPICALLY`, `SUBJECT TO` or `BUT WITH`.
The generated grid of `c520441-tests.l4` was laid out by a script from the table in the header of that file (a sponsor's governing limit, and the edge), and then pasted; the script is not deposited.

## Open questions for a domain expert

1. Which of the two sentences about No. 069254 governs (F1)? What did (C) read before 2023, and what does the approved labelling of the products of Nos. 066104, 069043, 069254 and 076475 say about the swine slaughter withdrawal?
2. Does "of treatment" count from the first or the last treatment (F2)? Does a use that broke the conditions still leave the withdrawal period in force, or does it fall outside what the period was set for (F8)? Do the two sentences about No. 069254 govern different products (F1, third value)?
3. Is a slaughter exactly at 24 or 120 hours within the period (F3), and is a day 24 hours or a calendar day (F4)?
4. Is the veterinarian sentence a condition on the use (F7) or a recital of another law?
5. What does a producer do for a sponsor that (b) does not list (F5)? § 510.600(c) and § 556.150 are not in the sources.

## Independent tests: call-shape edits

`c520441-test-independent.l4` was written by a separate test author before the encoding was opened, and is committed in d04a006b5 with 336 assertions.
After the review, the encoder changed its call shape and no expected value: every call of `may I slaughter this animal for food now` (359 calls on 308 lines) now ends with the seven inputs the question gained, in this order: the hours since the first treatment (the same number as the hours since the last, copied from the call's third argument), `from the last treatment`, `paragraph (C) still governs a use that broke the conditions of use`, and a use that followed every condition (`TRUE TRUE 5 TRUE`).
Under those values the answers are the original ones, and all 336 assertions pass.
The calls of `how long is the withdrawal period in hours` (10) and of `did my use follow the conditions of use` (26) are unchanged.
Three comment lines were added under the file's argument-order line to say this.

## Copied modules

None. This encoding imports only `prelude` from the standard library.
