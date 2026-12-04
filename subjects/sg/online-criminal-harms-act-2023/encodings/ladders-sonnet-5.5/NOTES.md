# Online Criminal Harms Act 2023: eight key provisions as yes or no decisions (`ladders-sonnet-5.5`)

Status: draft, not read by a lawyer.
It describes what the Act says and takes no view on whether the Act is good policy.
Every reading choice below is marked "decided by Claude 2026-12-01, pending Meng's review".

Findings: none.
The Act prints two Illustrations, both under the definition of "internet access service" in section 2(1): "Service of an Internet Access Service Provider licensed under the Telecommunications Act 1999." and "Internet reseller service, localised or non-localised." (lines 275 to 280; the only hit for "Illustration" in the deposit).
Each says that a service is an internet access service, and the definition (lines 268 to 273) does not exclude either, so neither disagrees with the text.
Both bear on section 7 (`ocha-s7.l4`, which uses "internet access service" in inputs 7 and 10), so each is tested by two ordinary assertions at the end of `ocha-s7-tests.l4`: there is no illustration module, no `findings.json` and no expected-failed assertion.
The Act does not say what "localised" and "non-localised" mean; the assertions take each Illustration as saying that the service is an internet access service.
Every assertion in this folder passes on every build run (see "What check.sh prints").

## Seat

The repository's `CLAUDE.md` rules (2026-10-18) that every encoding is written from the seat of the individual to whom the law is applied, and gives officials no seat.
This row draws key provisions for illustration as ladder diagrams, and 5 of its 8 drawn decisions (`s6`, `s7`, `s29`, `s42`, `s48`) are put from the side of the court, a Minister, the Authority, the Commissioner, a Tribunal or an officer, which the seat rule gives no seat.
The other decisions are put from the side of the person the Act applies to.
No seat layer is written for the official-side decisions.
That departs from the ruling for those decisions: decided by Claude 2026-12-01, pending Meng's review.

## What this folder holds

- Eight decisions, each a rule that answers TRUE or FALSE and is meant to be drawn as a ladder diagram.
  The first batch is `ocha-s6.l4`, `ocha-s50.l4` and `ocha-s13.l4`; the second batch is `ocha-s7.l4`, `ocha-s42.l4`, `ocha-s29.l4`, `ocha-s48.l4` and `ocha-s57.l4`.
- Tests for each, written from the Act's own words: `ocha-s6-tests.l4`, `ocha-s50-tests.l4`, `ocha-s13-tests.l4`, `ocha-s7-tests.l4`, `ocha-s42-tests.l4`, `ocha-s29-tests.l4`, `ocha-s48-tests.l4` and `ocha-s57-tests.l4`.
- The second batch changed no file of the first: the sha-256 of the six first-batch modules was taken before the second batch and compared after it, and matched.
  Comment lines were added to `ocha-s13.l4`, `ocha-s50.l4` and `ocha-s7.l4` afterwards, in answer to a review, two inputs of `ocha-s29.l4` and three of `ocha-s48.l4` were reworded; no formula changed.
- `check.sh`, `fetch-main-l4.sh` and `srcrefs.py`, copied byte for byte from the Broadcasting Act row (`../../../broadcasting-act-1994/encodings/legalese-sonnet-5.5/`); `cmp` printed no difference on 2026-12-01.
- `encoding.json` and `SOURCE-LICENSE.md`.
- The naive row beside this one (`../naive-2026-10/`) was not edited, and nothing was imported or copied from it.
  The first batch read its `NOTES.md` lines 1 to 60 and the comment lines of `ocha-directions.l4`; its code was not read.
  The second batch read only the earlier pass's summary of it, and did not open the naive row.

The deposited text is `../../registers/source-bundle/OCHA2023.txt`, the informal consolidation "version in force from 15/9/2026".
Every quotation in the `.l4` files is a line of that file, copied by `srcrefs.py quote` with its line number, and re-checked by `srcrefs.py check`.
The `.l4` files were written by a generator that calls `srcrefs.py quote`; no quotation line was typed.

## Scope: which key provisions, and why each

The key provisions were proposed in an earlier pass over the Act, as twelve ids K1 to K12, ranked by how central each is and how well it draws.
The key list as a whole is eight: the first batch encoded K1, K2 and K4, and the second batch encoded K3, K5, K9, K7 and K8, in that order.

| key | module | provision | question | why it was chosen |
|---|---|---|---|---|
| K1 | `ocha-s6.l4` | section 6(1) | May a designated officer give a Part 2 direction under section 6(1)? | It is the gateway to every Part 2 direction: the table in section 7, the content sections 8 to 12, the challenge route in Part 3 and the offence in section 50 all presuppose a direction given under it. A reader learns that there are two routes with different standards, and that limb (b) does not need the offence to have been committed. |
| K2 | `ocha-s50.l4` | section 50(1) to (5), read with section 54(1) and (3) | Does a person commit an offence under section 50 by not complying with a Part 2 direction? | It is the offence provision for Part 2 directions. A reader learns what does and does not excuse non-compliance, and that the section 54(3) defence is not available for a stop communication direction. |
| K4 | `ocha-s13.l4` | section 13(5), with section 13(8) | Must the recipient still comply with a Part 2 direction under section 13(5)? | It says until when the duty to comply lasts. It joins sections 13, 14, 16, 17, 18 and 41 in one place, and a pending reconsideration or appeal is not an event that ends it. |
| K3 | `ocha-s7.l4` | section 7 | May this kind of Part 2 direction be given to this person under section 7? | It says which kind of direction may be given to which kind of person, and section 42(1)(b) makes a wrong recipient a ground for cancellation. A reader learns that the only row naming a person who has control of material is the stop communication direction. |
| K5 | `ocha-s42.l4` | section 42(1), with section 41(3) | May a Reviewing Tribunal cancel a Part 2 direction under section 42(1)? | It limits the grounds on which a Reviewing Tribunal may cancel a Part 2 direction, and two of its three grounds refer to section 6(1) (K1) and section 7 (K3). |
| K9 | `ocha-s29.l4` | section 29(2), with section 28(1) | May an online location be specified in an access blocking order under section 29(2)? | It is the step from non-compliance to a Part 6 order addressed to the provider of an internet access service, and section 42(2)(a) makes a location that does not satisfy section 29(2) a ground for cancellation. |
| K7 | `ocha-s48.l4` | section 48(1) | May a police officer or enforcement officer require information by written notice under section 48(1)? | It is the information power of police officers and enforcement officers. Its condition uses "specified offence" (line 1930) as section 6(1)(a) does (line 580), so an offence listed only in Part 2 of the First Schedule is not enough on its own. |
| K8 | `ocha-s57.l4` | section 57(1) | Is a person protected from liability by section 57(1)? | It sits beside K2: K2 says when not complying is an offence, and section 57(1) says when acts done to comply carry no liability. |

**Also considered, not in the first eight.**
Four other key provisions were proposed and are not encoded: K6 (sections 18(1) and 43(1): the conditions for an appeal to a Reviewing Tribunal, with the 30-day limit and its equitable exception), K10 (section 20(1): designating an online service), K11 (section 22(1): a code application notice) and K12 (section 16 with 15: applying for reconsideration of a Part 2 direction).
The earlier pass ranked them 9th to 12th of twelve.
Each reads `deferred: key provision considered, not in the first eight` in the coverage table.
Nothing in them was encoded.

## What each decision says, in the Act's order

The size given with each decision is that of its picture on the committed page (`decisions[].size` in `page/ocha.manifest.json`).

**`May a designated officer give a Part 2 direction under section 6(1)?`** (`ocha-s6.l4`, seven inputs, 1559 x 428 px)

- The person giving the direction is a designated officer; AND EITHER
- limb (a): the offence is a specified offence, AND the officer reasonably suspects it has been committed, AND the officer reasonably suspects that online activity is in furtherance of it; OR
- limb (b): the offence is a scam or malicious cyber activity offence, AND the officer suspects or has reason to believe that online activity is preparatory to it OR in furtherance of it.

There is no exception clause.
The Act says "may", so the decision answers whether the power is available on the facts, not whether a direction must be given.

**`Does a person commit an offence under section 50 by not complying with a Part 2 direction?`** (`ocha-s50.l4`, six inputs, 2234 x 380 px)

- The person is given a Part 2 direction; AND
- the person fails to comply with any requirement of it; AND NOT
- the person has a reasonable excuse; AND NOT
- the section 54(3) defence: the direction is NOT a stop communication direction, AND (the accused proves that it was not reasonably practicable to do more than was in fact done, OR the accused proves that there was no better practicable means than was in fact used).

**`Must the recipient still comply with a Part 2 direction under section 13(5)?`** (`ocha-s13.l4`, five inputs, 720 x 616 px)

- NOT any one of: the stated expiry date and time is reached; the direction is cancelled or substituted under section 14(1); cancelled or substituted under section 17(1); cancelled under section 41(3); or (reading A, fork F-OCHA-05) an access blocking direction is deemed cancelled under section 13(8).

The picture draws all five as one stacked OR inside one NOT; the module brackets the second, third and fourth together, as section 13(5)(b) has them, and the picture does not show that grouping.

**`May this kind of Part 2 direction be given to this person under section 7?`** (`ocha-s7.l4`, twelve inputs, 1204 x 681 px)

- The direction is a stop communication direction, AND the person has control of the relevant material OR is the proprietor of the relevant location; OR
- the direction is a disabling direction OR an account restriction direction, AND the person is the provider of an online service, AND NOT (the online service is an internet access service OR the online service is an app distribution service); OR
- the direction is an access blocking direction, AND the person is the provider of an internet access service; OR
- the direction is an app removal direction, AND the person is the provider of an app distribution service.

The Act prints five rows.
The disabling row and the account restriction row have the same words in the recipient column, so they are drawn as one group with an OR of their two direction facts.
Drawn as five rows the decision would have 15 boxes; drawn this way it has 12, and no answer changes.
The Act says "may", so the decision answers whether the direction may be given to the person, not whether it must be.

**`May a Reviewing Tribunal cancel a Part 2 direction under section 42(1)?`** (`ocha-s42.l4`, three inputs, 598 x 389 px)

- ANY ONE of: the requirements of section 6(1) were not satisfied; the person that was given the direction was not a person to whom the direction may be given under section 7; it is not reasonably practicable to comply with the direction.

The Act says the Tribunal "may only" cancel on those grounds, so they are the whole list.
The decision answers whether a ground is available, not whether the Tribunal must cancel.
Each ground is a plain fact worded as the Act words it, so the decision draws as a pure OR with no negation.
The first two grounds correspond to the answers of two other decisions in this row, which this module does not import: input 1 is TRUE when `ocha-s6.l4` answers FALSE on the true facts (fork F-OCHA-08, reading A), and input 2 is TRUE when `ocha-s7.l4` answers FALSE on the facts.
Input 3 is a judgment and has no counterpart.

**`May an online location be specified in an access blocking order under section 29(2)?`** (`ocha-s29.l4`, nine inputs, 1779 x 579 px)

- Limb (a): the relevant location is an online location of a proprietor, AND the proprietor did not comply with a Part 2 direction in respect of that online location or online material accessible at that online location; OR
- limb (b): the relevant location is an online location at which an online service of an online service provider can be accessed, AND the provider did not comply with (a Part 2 direction OR a rectification notice OR an implementation directive OR a Part 6 order), AND the non-compliance is in relation to (that online service OR any online activity, online service, online material, online account, app or online location that can be accessed on or through that online service).

The Act says the location "must be" one of the two, so the decision answers whether the location is one that section 29(2) allows.
Limb (a) is drawn as two boxes, because its words state two things about the location and the proprietor; the earlier pass counted it as one input and eight in all, and this decision has nine.
Section 28(1) is quoted in the module for context and is not a box (fork F-OCHA-10).
The two "in relation to" boxes are about the same non-compliance as the instrument box that is TRUE, because the Act ties them in one clause (lines 1261 to 1265); a non-compliance with something that is not one of the four instruments, such as a written notice under section 48, sets none of those boxes (fork F-OCHA-09).

**`May a police officer or enforcement officer require information by written notice under section 48(1)?`** (`ocha-s48.l4`, eight inputs, 1981 x 428 px)

- The officer is a police officer of or above the rank of sergeant OR an enforcement officer; AND
- the offence is a specified offence; AND
- the officer reasonably suspects that the offence has been committed; AND
- the officer reasonably suspects that any online activity in furtherance of the offence has occurred; AND
- the officer reasonably suspects that the online activity has occurred on or through an online service OR through an online account OR at an online location.

There is no exception.
The offence is split from the officer's suspicion as section 6(1)(a) is (fork F-OCHA-02, reading A).
The three places are worded as suspicions of the officer, because paragraph (b) is read whole as what the officer reasonably suspects (fork F-OCHA-12, reading A).
The Act says "may", so the decision answers whether the power is available on the facts.

**`Is a person protected from liability by section 57(1)?`** (`ocha-s57.l4`, eight inputs, 1291 x 743 px)

- The act is done or omitted to be done with reasonable care; AND
- in good faith; AND
- for the purpose of complying with or giving effect to ANY ONE of: a Part 2 direction given to the person; a requirement of a code of practice applicable to the person; a rectification notice given to the person; an implementation directive given to the person; a Part 6 order given to the person; a written notice under section 47 or 48 given to the person.

The phrase "for the purpose of complying with or giving effect to" is repeated in each of the six boxes, so that each box is a whole sentence that reads as the Act reads.
The question is asked of the person to whom the instrument is given, or of an officer, employee or agent of that person; that is who the question is asked of, and not a box.

### Inputs

Every input is a supplied yes or no fact.
Where the Act leaves a point to a judgment ("reasonably suspects"; "suspects or has reason to believe"; "reasonable excuse"; "not reasonably practicable"; "no better practicable means"), the judgment is the input, named in the Act's words.
No input is a number.
No key module imports anything.

`ocha-s6.l4`:

1. the person giving the direction is a designated officer
2. the offence is a specified offence (an offence specified in Part 1 of the First Schedule)
3. the designated officer reasonably suspects that the offence has been committed
4. the designated officer reasonably suspects that any online activity is in furtherance of the commission of the offence
5. the offence is a scam or malicious cyber activity offence (an offence specified in Part 2 of the First Schedule)
6. the designated officer suspects or has reason to believe that any online activity is preparatory to the commission of the offence
7. the designated officer suspects or has reason to believe that any online activity is in furtherance of the commission of the offence

Inputs 3, 4, 6 and 7 are judgments of the designated officer, taken as supplied facts.
Inputs 2 and 5 are lookups against the two Parts of the First Schedule, which is not encoded here; each is one supplied fact.

`ocha-s50.l4`:

1. the person is given a Part 2 direction (a stop communication, disabling, access blocking, account restriction or app removal direction)
2. the person fails to comply with any requirement of the direction
3. the person has a reasonable excuse
4. the direction is a stop communication direction
5. the accused proves, on a balance of probabilities, that it was not reasonably practicable to do more than what was in fact done to comply with the Part 2 direction
6. the accused proves, on a balance of probabilities, that there was no better practicable means than was in fact used

Inputs 3, 5 and 6 are judgments, taken as supplied facts; for 5 and 6 the Act says the accused proves them.
For a stop communication direction section 54(3) does not apply, and the text does not say whether facts of the kind it names bear on input 2 or input 3; the decision does not read them into either (fork F-OCHA-14, reading A).
Section 50(1) to (5) have one shape, one subsection for each of the five directions.
They are drawn once; the kind of direction is folded into input 1, and input 4 is separate because section 54(3) turns on it.
Section 50(6) to (8) (penalties) and sections 51 to 53 (offences for other instruments) are not encoded.
Whether the person "is given" the direction depends on how it is served (section 45, with the rule on when service takes effect in subsection (7)); here it is input 1.
Whether a person given a direction outside the table in section 7, or where section 6(1) was not met, is "given" it for section 50 is not settled by the text (fork F-OCHA-16).

`ocha-s13.l4`:

1. the expiry date and time (if any) stated in the direction is reached
2. the Part 2 direction is cancelled or substituted under section 14(1)
3. the Part 2 direction is cancelled or substituted under section 17(1)
4. the Part 2 direction is cancelled under section 41(3)
5. the access blocking direction is deemed to be cancelled under section 13(8) (for the relevant material or relevant location concerned)

Inputs 2, 3 and 4 are outcomes of other sections (14(1), 17(1), 41(3)), taken as plain inputs and not flattened into this decision.
A direction that states no expiry date and time has none to reach, so input 1 is FALSE for it.
Whether the person is a recipient (a person given the direction in accordance with section 7) is not an input: the question is asked of the recipient.
A pending application for reconsideration (section 16(3), lines 846-847) and a pending appeal (section 18(2), lines 871-872) are not inputs, because each "does not affect the operation of the Part 2 direction"; the test module says so and has no assertion for them.

`ocha-s7.l4`:

1. the direction is a stop communication direction
2. the person has control of the relevant material
3. the person is the proprietor of the relevant location
4. the direction is a disabling direction
5. the direction is an account restriction direction
6. the person is the provider of an online service
7. the online service is an internet access service
8. the online service is an app distribution service
9. the direction is an access blocking direction
10. the person is the provider of an internet access service
11. the direction is an app removal direction
12. the person is the provider of an app distribution service

Inputs 1, 4, 5, 9 and 11 are the kind of direction in question, one for each row of the table.
Input 2 ("has control of the relevant material") is a supplied fact whose meaning the text does not settle for a provider of a service on which another person put the material (fork F-OCHA-15).
"the relevant material" and "the relevant location" are defined in section 2(1), and "proprietor" is defined there for an online location (lines 367-386); each is a supplied fact.
No input is a judgment.
Inputs 7 and 8 are facts about the online service whose provider is the person (fork F-OCHA-06, reading A); inputs 10 and 12 are facts about the person, for the access blocking and app removal rows.

`ocha-s42.l4`:

1. the requirements of section 6(1) were not satisfied
2. the person that was given the direction was not a person to whom the direction may be given under section 7
3. it is not reasonably practicable to comply with the direction

Input 3 is a judgment, taken as a supplied fact.
Inputs 1 and 2 are the outcomes of section 6(1) and section 7, taken as plain facts and not flattened into this decision; the module imports nothing.
That an appeal is before the Tribunal (section 41(1), lines 1530-1532) is not an input.

`ocha-s29.l4`:

1. the relevant location is an online location of a proprietor
2. the proprietor did not comply with a Part 2 direction in respect of that online location or online material accessible at that online location
3. the relevant location is an online location at which an online service of an online service provider can be accessed
4. the online service provider did not comply with a Part 2 direction
5. the online service provider did not comply with a rectification notice
6. the online service provider did not comply with an implementation directive
7. the online service provider did not comply with a Part 6 order
8. the non-compliance with that direction, notice, directive or order is in relation to that online service
9. the non-compliance with that direction, notice, directive or order is in relation to any online activity, online service, online material, online account, app or online location that can be accessed on or through that online service

No input is a judgment; each states whether a person did or did not comply with a named instrument, or what a location is.
Inputs 8 and 9 are about the non-compliance with the instrument whose input (4 to 7) is TRUE: the Act ties the instrument and the relation in one clause (lines 1261 to 1265), and the formula cannot tie two inputs to one event, so this is fixed by what the inputs say and not by the formula (fork F-OCHA-09).
The competent authority's decision to give the order ("may", section 28(1)) is not an input.

`ocha-s48.l4`:

1. the officer is a police officer of or above the rank of sergeant
2. the officer is an enforcement officer
3. the offence is a specified offence (an offence specified in Part 1 of the First Schedule)
4. the officer reasonably suspects that the offence has been committed
5. the officer reasonably suspects that any online activity in furtherance of the offence has occurred
6. the officer reasonably suspects that the online activity has occurred on or through an online service
7. the officer reasonably suspects that the online activity has occurred through an online account
8. the officer reasonably suspects that the online activity has occurred at an online location

Inputs 4 to 8 are judgments of the officer, taken as supplied facts; inputs 6 to 8 are worded as suspicions because paragraph (b) is read whole as what the officer reasonably suspects (fork F-OCHA-12).
Input 2 is a fact about the officer: "enforcement officer" is defined in section 48(2) as a person authorised in writing by the Commissioner of Police for the purposes of the section, or an officer of a prescribed law enforcement agency authorised in writing by the head of that law enforcement agency (lines 1960-1968); the definition is quoted in the module and is not unpacked.
Input 3 is a lookup against Part 1 of the First Schedule, which is not encoded.
"(whether in Singapore or outside Singapore)" adds no condition and is not an input.

`ocha-s57.l4`:

1. the act is done or omitted to be done with reasonable care
2. the act is done or omitted to be done in good faith
3 to 8. the act is done or omitted to be done for the purpose of complying with or giving effect to, in turn: any Part 2 direction given to the person; any requirement of a code of practice applicable to the person; any rectification notice given to the person; any implementation directive given to the person; any Part 6 order given to the person; any written notice under section 47 or 48 given to the person

Inputs 1 and 2 are judgments ("reasonable care"; "good faith"), taken as supplied facts.
The kinds of liability the section removes (civil or criminal liability under any written law or rule of law, breach of confidence, disciplinary action by a professional body) are what the decision answers about, not inputs.
Section 57(2), the protection of officers acting in the execution of the Act, is a separate decision and is not encoded.

## In-force statement

Checks of the sources were made by the earlier pass on 2026-12-01.
This row re-checked only the facts about the deposit itself, on 2026-12-01.
The second batch (K3, K5, K9, K7, K8) did not re-check any source: every statement below about the sources is the first batch's, and the second batch read only the deposited text.

- The deposit is an informal consolidation, "version in force from 15/9/2026" (the footer line appears on 56 lines of `OCHA2023.txt`; no footer line carries a different date), retrieved 2026-10-05 (`OCHA2023.meta.json`: `in_force` "Current version as at 05 Oct 2026", `retrieved_date` 2026-10-05, `historical_versions` 20240201, 20240624, 20250102, 20250901, 20260501, 20260817).
- The Act's own commencement provision is section 1 (deposit lines 173-175, sliced by script):

```
-- src:173 | 1. This Act is the Online Criminal Harms Act 2023 and comes into
-- src:174 | operation on a date that the Minister appoints by notification in the
-- src:175 | Gazette.
```

- There is no other commencement provision in the text, and no Part or section is marked in the deposit as not yet in operation.
- The deposit does not say on what date the Act came into operation.
  The earliest date the earlier pass found evidence for is 1 February 2024, from indirect evidence only (instruments made under the Act that say they come into operation on that day, and the earliest version date in the metadata).
  The appointing notification was not read, so that date is **not confirmed**, and **whether every Part began on that date is not established**.
- Singapore Statutes Online was **not checked**.
- Anything that changed the Act after 2026-10-05 is not in the deposit; that was not checked.
- No formula depends on a dated entry in the First Schedule, but the answers to its lookup inputs do: K1 uses the First Schedule as a lookup through inputs 2 and 5, and K7 does so through input 3, and each lookup changes if an item is added, removed or not yet in operation.
  Item 19A of Part 1 (the Maintenance of Racial Harmony Act 2025, line 2353) is annotated in the deposit "[Act 10 of 2025 wef 15/09/2026]" (line 2355), and item 2A of Part 2 (the Securities and Futures Act 2001, lines 2488 to 2491) carries "[S 527/2024 wef 24/06/2024]" (line 2495).
  A question about an offence under either Act turns on whether that item is in operation on the day in question.
  Both annotations are taken from the deposit, not independently checked.

To confirm before a page says "in force": the Act's page on Singapore Statutes Online and its version list; the Gazette notification that appointed the day or days under section 1; whether any amendment or order has taken effect after 2026-10-05; and whether the Maintenance of Racial Harmony Act 2025 has been brought into operation, and from what date.

## Whole-Act coverage

63 rows: 60 sections and the three Schedules, one row each, from the table of the earlier pass.
Dispositions: `encoded` (9 rows, eight decisions: this row), `deferred` (52 rows), `inert` (2 rows); `encoded` includes the rows encoded in part.
Line numbers are lines of `OCHA2023.txt`; words is the earlier table's word count for the provision.

**Reconciling 16 `key` rows with 12 key provisions.**
The earlier pass's coverage table marked 16 rows `key` but the key list has 12 keys, because four keys each span two sections (K2 with 54, K6 with 43, K9 with 28, K12 with 15), so no `key` row lies outside the list.
So the 16 rows are 12 first sections and 4 second sections: 54 (second section of K2), 43 (of K6), 28 (of K9) and 15 (of K12).
Row 15 is also read by K6 ("the section 15 table" is a dependency of K6), but it is counted once, under K12.
After the second batch, nine of the 16 rows are `encoded`: 6, 7, 13, 29, 42, 48, 50, 54 and 57.
The other seven stay `deferred`: row 28 (read with K9, see above), rows 15 and 16 (K12), rows 18 and 43 (K6), row 20 (K10) and row 22 (K11); the last six read `deferred: key provision considered, not in the first eight`.
The tallies, computed from the table below: 9 `encoded` + 52 `deferred` + 2 `inert` = 63.

| ref | part | heading | line | words | disposition | reason |
|---|---|---|---|---|---|---|
| 1 | Pt 1 Preliminary | Short title and commencement | 172 | 26 | inert | short title and commencement: the Act starts on a day the Minister appoints by Gazette notification |
| 2 | Pt 1 Preliminary | Interpretation | 177 | 1416 | inert | interpretation: definitions only (they supply helper terms such as specified offence, originator and proprietor to the key provisions) |
| 3 | Pt 1 Preliminary | Competent authority | 480 | 143 | deferred | Minister appoints the competent authority; administration of the Act |
| 4 | Pt 1 Preliminary | Designated officers and authorised officers | 507 | 249 | deferred | Minister appoints designated officers and authorised officers; appointment mechanics |
| 5 | Pt 1 Preliminary | Delegation by competent authority | 550 | 166 | deferred | competent authority may delegate its powers to authorised officers |
| 6 | Pt 2 Directions against offences | Part 2 direction — general | 575 | 170 | encoded (in part) | K1, `ocha-s6.l4`: section 6(1) only; subsection (2) onward is not encoded |
| 7 | Pt 2 Directions against offences | Part 2 direction — given to whom | 606 | 105 | encoded | K3, `ocha-s7.l4`: the whole table; the disabling and account restriction rows have the same recipient words and are drawn as one group (F-OCHA-06, F-OCHA-07) |
| 8 | Pt 2 Directions against offences | Stop communication direction — content | 633 | 87 | deferred | content of a stop communication direction: the steps it may require |
| 9 | Pt 2 Directions against offences | Disabling direction — content | 651 | 81 | deferred | content of a disabling direction: the steps it may require |
| 10 | Pt 2 Directions against offences | Access blocking direction — content | 666 | 44 | deferred | content of an access blocking direction: the steps it may require |
| 11 | Pt 2 Directions against offences | Account restriction direction — content | 674 | 74 | deferred | content of an account restriction direction and the steps that may count as reasonable |
| 12 | Pt 2 Directions against offences | App removal direction — content | 686 | 50 | deferred | content of an app removal direction: the steps it may require |
| 13 | Pt 2 Directions against offences | Part 2 direction — supplementary provisions | 698 | 503 | encoded (in part) | K4, `ocha-s13.l4`: section 13(5), with the deemed cancellation in 13(8) under reading A (F-OCHA-05); subsections (1) to (4), (6) and (7) are not encoded |
| 14 | Pt 2 Directions against offences | Part 2 direction — self-initiated cancellation or substitution | 777 | 63 | deferred | designated officer may cancel or substitute a Part 2 direction on own initiative; its occurrence is an input to K4 |
| 15 | Pt 3 Part 2 direction — reconsideration and appeal; Div 1 General | Part 2 direction — appellants | 797 | 106 | deferred | deferred: key provision considered, not in the first eight (second section of K12, read with it): table of who may apply for reconsideration of, or appeal against, each type of Part 2 direction |
| 16 | Pt 3 Part 2 direction — reconsideration and appeal; Div 2 Reconsideration | Part 2 direction — application for reconsideration | 837 | 61 | deferred | deferred: key provision considered, not in the first eight (K12): the test for applying for reconsideration of a Part 2 direction (appellant, prescribed manner, 30 days) |
| 17 | Pt 3 Part 2 direction — reconsideration and appeal; Div 2 Reconsideration | Part 2 direction — reconsideration | 849 | 79 | deferred | outcome of reconsideration (affirm, cancel or substitute) and notice of it; no test of its own |
| 18 | Pt 3 Part 2 direction — reconsideration and appeal; Div 3 Appeal to Reviewing Tribunal | Appeal by appellant | 864 | 64 | deferred | deferred: key provision considered, not in the first eight (K6): the conditions for appealing a Part 2 direction to a Reviewing Tribunal (notice of decision, fee) |
| 19 | Pt 4 Designated online services | Part 4 — general | 881 | 282 | deferred | purpose of Part 4, reach to persons abroad, and override of confidentiality duties for code requirements |
| 20 | Pt 4 Designated online services | Designated online service and related offence group | 929 | 217 | deferred | deferred: key provision considered, not in the first eight (K10): the test for designating an online service as a designated online service |
| 21 | Pt 4 Designated online services | Codes of practice — issue by competent authority | 961 | 133 | deferred | competent authority may issue, vary and revoke codes of practice; codes have no legislative effect |
| 22 | Pt 4 Designated online services | Code application notice | 992 | 233 | deferred | deferred: key provision considered, not in the first eight (K11): the conditions for giving a code application notice, and the duty to comply with applicable codes |
| 23 | Pt 4 Designated online services | Rectification notice | 1030 | 159 | deferred | rectification notice: one condition (authority's opinion that a code was not complied with) and what the notice must state |
| 24 | Pt 4 Designated online services | Implementation directive | 1055 | 205 | deferred | implementation directive: one condition (authority satisfied the measure is necessary or expedient) and what it must state |
| 25 | Pt 5 Appeals arising from Part 4 | Appeal to Minister — appellants | 1097 | 148 | deferred | table of who may appeal to the Minister against each kind of Part 4 decision or requirement |
| 26 | Pt 5 Appeals arising from Part 4 | Appeal to Minister | 1131 | 430 | deferred | appeal to the Minister: 30-day time limit with alternative start dates, duty to comply meanwhile, no duty to hear in listed cases |
| 27 | Pt 5 Appeals arising from Part 4 | Appeals Advisory Committee | 1201 | 98 | deferred | Minister may appoint an Appeals Advisory Committee; administrative |
| 28 | Pt 6 Orders against non-compliance | Part 6 order — general | 1222 | 130 | deferred | read with section 29(2) (K9), not encoded: section 28(1) is quoted in `ocha-s29.l4` as context and is not a box, because limbs (a) and (b) of section 29(2) each state a non-compliance (F-OCHA-10); the power to give a Part 6 order is not encoded |
| 29 | Pt 6 Orders against non-compliance | Access blocking order — content | 1242 | 165 | encoded (in part) | K9, `ocha-s29.l4`: section 29(2); subsection (1), the content of the order, is not encoded |
| 30 | Pt 6 Orders against non-compliance | App removal order — content | 1273 | 178 | deferred | app removal order content and the test for the relevant app in subsection (2); parallel in form to section 29 |
| 31 | Pt 6 Orders against non-compliance | Service restriction order | 1303 | 55 | deferred | content of a service restriction order |
| 32 | Pt 6 Orders against non-compliance | Part 6 order — supplementary provisions | 1311 | 505 | deferred | supplementary provisions for Part 6 orders; parallel in form to section 13 |
| 33 | Pt 6 Orders against non-compliance | Part 6 order — self-initiated cancellation or substitution | 1390 | 65 | deferred | competent authority may cancel or substitute a Part 6 order on its own initiative; parallel to section 14 |
| 34 | Pt 7 Part 6 order — reconsideration and appeal; Div 1 General | Part 6 order — appellants | 1407 | 93 | deferred | table of who may apply for reconsideration of, or appeal against, each type of Part 6 order |
| 35 | Pt 7 Part 6 order — reconsideration and appeal; Div 2 Reconsideration | Part 6 order — application for reconsideration | 1435 | 61 | deferred | application for reconsideration of a Part 6 order; parallel to section 16 |
| 36 | Pt 7 Part 6 order — reconsideration and appeal; Div 2 Reconsideration | Part 6 order — reconsideration | 1447 | 83 | deferred | outcome of reconsideration of a Part 6 order; parallel to section 17 |
| 37 | Pt 7 Part 6 order — reconsideration and appeal; Div 3 Appeal to Reviewing Tribunal | Appeal by appellant | 1462 | 64 | deferred | appeal to a Reviewing Tribunal against a Part 6 order; parallel to section 18 |
| 38 | Pt 8 Reviewing Tribunals | Reviewing Tribunals — composition | 1479 | 180 | deferred | composition of a Reviewing Tribunal: District Judge or Magistrate, citizen of Singapore, 3-year term |
| 39 | Pt 8 Reviewing Tribunals | Reviewing Tribunal — remuneration and other terms | 1506 | 58 | deferred | remuneration and terms of service of the Tribunal member |
| 40 | Pt 8 Reviewing Tribunals | Reviewing Tribunal — resources | 1516 | 47 | deferred | expenses of the Tribunals and appointment of a Secretary |
| 41 | Pt 8 Reviewing Tribunals | Reviewing Tribunal — function | 1528 | 101 | deferred | function of a Tribunal: determine appeals, summarily dismiss frivolous appeals, affirm or cancel; K5 and K6 depend on it |
| 42 | Pt 8 Reviewing Tribunals | Reviewing Tribunal — grounds for cancellation | 1546 | 249 | encoded (in part) | K5, `ocha-s42.l4`: section 42(1), with the power in section 41(3) quoted for context; subsections (2) to (4), the parallel lists for Part 6 orders, are not encoded |
| 43 | Pt 8 Reviewing Tribunals | Procedure before Reviewing Tribunal | 1595 | 277 | deferred | deferred: key provision considered, not in the first eight (second section of K6, read with it): the 30-day limit on appeals and the equitable exception |
| 44 | Pt 8 Reviewing Tribunals | Rules for Reviewing Tribunal proceedings | 1636 | 395 | deferred | power to make rules of practice and procedure for Reviewing Tribunal proceedings |
| 45 | Pt 9 Service of notices, etc. | Service of notice, etc., given by designated officer, etc. | 1703 | 1112 | deferred | service of notices: methods of service and when service takes effect; procedural |
| 46 | Pt 9 Service of notices, etc. | Notices, etc., to designated officer, etc. | 1893 | 66 | deferred | manner in which notices to officers must be given |
| 47 | Pt 10 Powers to obtain information | Information for administration | 1913 | 82 | deferred | power to require information necessary for administration of the Act by written notice |
| 48 | Pt 10 Powers to obtain information | Information on online activity in furtherance of specified offence, etc. | 1924 | 259 | encoded (in part) | K7, `ocha-s48.l4`: section 48(1), with the definition of enforcement officer in subsection (2) quoted; the information that may be required in paragraphs (c) to (e) and the form of the notice are not encoded |
| 49 | Pt 10 Powers to obtain information | Written notice may be given to persons outside Singapore, etc. | 1973 | 74 | deferred | written notices under sections 47 and 48 may be given to persons anywhere |
| 50 | Pt 11 Offences, penalties and defences | Offences of non-compliance with Part 2 directions | 1988 | 417 | encoded (in part) | K2, `ocha-s50.l4`: section 50(1) to (5); the penalties in (6) to (8) are not encoded |
| 51 | Pt 11 Offences, penalties and defences | Offences of non-compliance with rectification notice or implementation directive | 2055 | 128 | deferred | offences of not complying with a rectification notice or implementation directive; penalty |
| 52 | Pt 11 Offences, penalties and defences | Offences of non-compliance with Part 6 orders | 2086 | 296 | deferred | offences of not complying with Part 6 orders; penalties |
| 53 | Pt 11 Offences, penalties and defences | Offence of non-compliance with written notice under section 47 or 48 | 2139 | 95 | deferred | offence of not complying with a written notice under section 47 or 48; penalty |
| 54 | Pt 11 Offences, penalties and defences | Defences | 2160 | 321 | encoded (in part) | K2, `ocha-s50.l4`: section 54(1) and (3), as the second section of K2; subsection (2) is not encoded |
| 55 | Pt 11 Offences, penalties and defences | Arrestable and bailable offences | 2208 | 84 | deferred | which offences are arrestable and bailable; procedural classification |
| 56 | Pt 11 Offences, penalties and defences | Jurisdiction of courts | 2229 | 69 | deferred | offences committed outside Singapore and jurisdiction of District and Magistrate's Courts |
| 57 | Pt 12 General | Immunity | 2243 | 200 | encoded (in part) | K8, `ocha-s57.l4`: section 57(1); subsection (2) is not encoded |
| 58 | Pt 12 General | General exemption | 2276 | 43 | deferred | power to exempt persons or classes by Gazette order |
| 59 | Pt 12 General | Amendment of Schedules | 2283 | 70 | deferred | power to amend the Schedules by Gazette order |
| 60 | Pt 12 General | Regulations | 2296 | 114 | deferred | power to make regulations, including offences punishable by fine up to $5,000 |
| First Schedule | Schedules | Specified offences and scam or malicious cyber activity offences | 2322 | 911 | deferred | lists of specified offences (Part 1, 45 numbered items and four lettered items: 19A, 29A, 40AA and 40A) and scam or malicious cyber activity offences (Part 2); lookup tables used by K1 and K7 |
| Second Schedule | Schedules | Offence groups | 2502 | 123 | deferred | offence groups (a scam or malicious cyber activity offence group); lookup used by Part 4 |
| Third Schedule | Schedules | Purposes of systems, processes or measures | 2529 | 270 | deferred | list of purposes of systems, processes or measures that a designated provider may be required to implement |

## What check.sh prints

Run on 2026-12-01 from this folder, with `L4=<dev l4>` and the main build named; `l4 --version` on the dev build printed `dev` on 2026-12-01.
The first batch ran with 6 modules; the figures below are for all 16 modules (8 decisions and 8 test modules), run after the changes made in answer to an independent review.

| run | main build | errors | satisfied | failed | refused | main column |
|---|---|---|---|---|---|---|
| `L4_MAIN_BUILD=98 ./check.sh` | 1.6.98 (main, 7689b0d, 2026-10-19) | 0 | 135 | 0 | 0 | same on all 16 modules |
| `./check.sh` (newest main) | 1.6.112 (main, e4f4bf3, 2026-11-18), the version the script printed | 0 | 135 | 0 | 0 | same on all 16 modules |

Per module, identical on both runs: each of the eight decision modules has 0 assertions; `ocha-s6-tests.l4` 18 satisfied; `ocha-s50-tests.l4` 17; `ocha-s13-tests.l4` 9; `ocha-s7-tests.l4` 33; `ocha-s42-tests.l4` 7; `ocha-s29-tests.l4` 22; `ocha-s48-tests.l4` 16; `ocha-s57-tests.l4` 13.
Both runs exit 0 and no assertion is declared expected-failed.
Each of the 16 modules also passes `l4 check` with "Check succeeded." and no warning on the dev build.
`python3 -I srcrefs.py check --refs` and `check --strict` over the 16 modules: 862 `src:` lines, 143 runs, 8 locators, 0 problems.
A script that parses every assertion found, for every leaf of every decision, a pair of assertions that differ in that leaf alone and expect different answers.
Seventeen assertions repeat the inputs of an earlier assertion in the same module; each says so in its comment, and each is kept for its own quotation or story.
The numbers are a point-in-time record of those runs.
Mutation check, run on copies outside this folder and not kept; the runs below were made before the later changes (two relabelled inputs in `ocha-s29.l4` and three in `ocha-s48.l4`, assertions added to seven test modules, one removed from `ocha-s7-tests.l4`) and were not repeated.
First batch: reversing the `NOT` on the reasonable-excuse input of `ocha-s50.l4`, removing the `NOT` around the events of `ocha-s13.l4`, and adding the designated-officer input to limb (a) of `ocha-s6.l4` each made assertions fail.
Second batch, with the number of error diagnostics each produced: `ocha-s7.l4` with the exclusion leaves swapped for the person-level facts, which is reading B of F-OCHA-06 (7), with the `NOT` removed (9), and with the account restriction fact removed (1); `ocha-s42.l4` with one OR changed to AND (2); `ocha-s29.l4` with the whole "in relation to" group removed (4), and with the "in relation to" group attached to the Part 6 order alone, which is reading B of F-OCHA-09 (3); `ocha-s48.l4` with the officer OR changed to AND (6) and with one place removed (1); `ocha-s57.l4` with the AND between care and good faith changed to OR (3).
So the tests do not pass whatever the decision says, and they tell reading A from reading B in both forks that touch a formula.

On 2026-12-01 the ladder tool (`l4-ladder`, `list` and `draw` with the dev `jl4-lsp`), with the renderer of that time, which kept each label on one line, listed all eight decisions and drew them at these sizes, which are not those of the committed page: 3182 x 311, 4217 x 301 and 1403 x 498 px (first batch), then 1737 x 564 (`ocha-s7.l4`), 1139 x 311 (`ocha-s42.l4`), 3864 x 442 (`ocha-s29.l4`), 3933 x 311 (`ocha-s48.l4`) and 2506 x 508 px (`ocha-s57.l4`).
The pictures were looked at before those changes; each box is one input, worded as the Act words it.
After `ocha-s29.l4` and `ocha-s48.l4` were relabelled they were drawn again (their sizes in the list just given); their box labels were read from the page's text version, and the two pictures were not looked at again.
`ocha-s7.l4` draws as four rows, with the disabling and account restriction facts as two stacked boxes before the shared recipient boxes and the exclusion inside one dashed NOT frame.
On the committed page the widest pictures are `ocha-s50.l4` (2234 px), `ocha-s48.l4` (1981 px) and `ocha-s29.l4` (1779 px), and the tallest is `ocha-s57.l4` (743 px), in which six whole sentences sit in parallel.
The label of a box is broken onto at most three lines (`page/ocha.manifest.json` records `leaf_wrap` with `max_text_width` 280 and `max_lines` 3), and a long label still makes a wide box: the widest box is 663 px, in `ocha-s29.l4`.

## Target compiler and why

The target is `main`, build 98 or later, the default when a brief is silent and the minimum named by `skills/writing-l4-rules/references/dialects.md` (read: lines 1 to 120, and the rows about `NOT`).
The modules use `GIVEN ... IS A BOOLEAN`, `GIVETH A BOOLEAN`, `DECIDE ... IF` with `AND`, `OR` and bracketed `NOT`, `@ref`, `@desc`, `IMPORT` (tests only) and `#ASSERT ... WITH ...`.
Both builds above read every module with the same counts.
`check.sh` does not see a different `#TRACE` outcome, and these modules have none.

## Fork register

Each fork is two readings of the text.
Each reading A below is the one the decision takes ("decided by Claude 2026-12-01, pending Meng's review"), except in F-OCHA-11, where the decision takes neither reading and both are recorded for a later decision about recipients, and in F-OCHA-15, where the decision takes neither reading and the case is folded into a supplied fact.

### F-OCHA-01: the two standards in section 6(1) (touches no leaf)

- The Act: limb (a) says the officer "reasonably suspects" (lines 580-582); limb (b) says the officer "suspects or has reason to believe" (lines 584-586).
  The text states the two standards in different words and does not say how they relate.
- Reading A (taken): they are separate supplied facts: inputs 3 and 4 for limb (a), inputs 6 and 7 for limb (b).
- Reading B: an officer who reasonably suspects also suspects, so one input of three levels (none; suspicion or reason to believe; reasonable suspicion) serves both limbs.
- Under reading A the decision needs only one limb to hold, so a case where the officer reasonably suspects but the limb (b) facts are not supplied is answered by limb (a) alone.

### F-OCHA-02: "a specified offence" apart from the suspicion (touches the formula by one leaf)

- The Act: limb (a) reads "reasonably suspects that a specified offence has been committed" (lines 580-581).
  "specified offence" is defined as "an offence specified in Part 1 of the First Schedule" (lines 466-467).
- Reading A (taken): whether the offence is on the Part 1 list is its own supplied fact (input 2), and the officer's suspicion that it has been committed is another (input 3).
- Reading B: the suspicion includes the offence's being a specified offence, so inputs 2 and 3 merge into one judgment and the decision has six leaves.
- Under reading A, a case where the officer reasonably suspects that an offence has been committed and the offence is not on the Part 1 list answers FALSE for limb (a); the case is folded into input 2.
  The Act's text does not say that in terms.
  The test "s 6(1)(a), 'a specified offence'" in `ocha-s6-tests.l4` depends on reading A.
- The same split is made for limb (b) (input 5 and inputs 6 and 7).
- Not a fork: some offences are listed in both Parts of the First Schedule (for example the Computer Misuse Act 1993, item 6 of Part 1 at line 2336 and item 1 of Part 2 at line 2476), so both limbs can apply to the same facts.
  The Act does not say which prevails, and the formula does not need it to; `ocha-s6-tests.l4` has a case where both hold.

### F-OCHA-03: section 54(1) and "reasonable excuse" (changes what one input means, not the picture)

- The Act: section 50 asks whether the person acted "without reasonable excuse" (for example lines 1995-1996).
  Section 54(1) says "It is not a defence to a charge for an offence under section 50, 52 or 53" that a duty under written law, a rule of law, a contract or a rule of professional conduct prevents or restricts compliance, or that the person has applied for a reconsideration of, or appealed against, the direction (lines 2162-2174).
  Section 54(3) begins "Without limiting the meaning of 'reasonable excuse'" and makes two matters a defence "except in relation to a stop communication direction" (lines 2196-2206).
  The text uses "defence" in section 54(1) and "reasonable excuse" in section 50 and does not say how they relate.
- Reading A (taken): "reasonable excuse" is an element of the offence, the section 54(1) matters are excluded from it entirely, and the section 54(3) matters are drawn as a defence of their own, for the directions to which section 54(3) applies.
  The decision has no input for the section 54(1) matters, and "the person has a reasonable excuse" is supplied after section 54(1) has been applied to it.
  The section 54(3) matters are drawn as a defence beside the reasonable-excuse limb; whether they are also a reasonable excuse for a stop communication direction, to which section 54(3) does not apply, is F-OCHA-14.
- Reading B: the section 54(1) matters are excluded only as free-standing defences and may still be weighed with other facts in deciding whether there was a reasonable excuse.
  The formula is the same; only what input 3 means changes.
- Section 54(1) has no input of its own.
  `ocha-s50-tests.l4` has two assertions for it (paragraphs (a) and (b)), each with input 3 FALSE, which is reading A.
- Section 45(9) says that the rules on service do not affect "the meaning of any reasonable excuse in section 50, 51, 52 or 53"; it is not an input.

### F-OCHA-04: who proves what in section 50 (touches no leaf)

- The Act: for the two section 54(3) matters, the accused "proves, on a balance of probabilities" them (lines 2198-2199).
  For a reasonable excuse in general the text is silent on who proves it.
- Reading A (taken): the burden is not a condition of the decision.
  Inputs 5 and 6 carry "the accused proves" in the Act's words, and input 3 is a plain fact.
- Reading B: record who carries the burden for a reasonable excuse, with further inputs.
  That would require a choice the text does not make.

### F-OCHA-05: section 13(8) and the end of the duty (touches the formula by one leaf)

- The Act: section 13(5) says the recipient must comply "until the earlier of the following occurs": the stated expiry date and time is reached; the direction is "cancelled or substituted under section 14(1) or 17(1), or cancelled under section 41(3)" (lines 746-753).
  Section 13(8) says an access blocking direction described in subsection (6) "is deemed to be cancelled (in relation to any relevant material or relevant location ...) when the data identifying the relevant material or relevant location is no longer accessible by the recipient" (lines 768-775).
  Section 13(5)(b) does not name section 13(8).
- Reading A (taken): a deemed cancellation under section 13(8) also ends the duty, for the material or location concerned.
  The decision has five leaves; input 5 is the one this reading adds.
- Reading B: the duty ends only on the events section 13(5) names, so the decision has four leaves.
  Reading B is the decision with input 5 removed.
- The decision's name says "under section 13(5)", the heading chosen for the key provision; under reading A it also answers section 13(8).

### F-OCHA-06: the exclusion in section 7 (touches the formula by two leaves)

- The Act: the recipient column of the disabling direction and the account restriction direction (lines 619-621 and 626-628) reads "The provider of an online service, excluding an internet access service or app distribution service."

```
-- src:619 | 2. Disabling direction The provider of an online service,
-- src:620 | excluding an internet access service
-- src:621 | or app distribution service.
```

```
-- src:626 | 4. Account restriction The provider of an online service,
-- src:627 | direction excluding an internet access service
-- src:628 | or app distribution service.
```
- Reading A (taken): the exclusion is about the service: the online service whose provider is the recipient must not itself be an internet access service or an app distribution service.
  Inputs 7 and 8 of `ocha-s7.l4` are facts about that online service; inputs 10 and 12 (the person is the provider of an internet access service, or of an app distribution service) belong to the access blocking and app removal rows only.
  The discriminating case is a person who provides an ordinary online service and, separately, an internet access service, and is given a disabling direction in respect of the ordinary service: reading A answers TRUE, and `ocha-s7-tests.l4` has it, with a separate app distribution service as the second case.
- Reading B: the exclusion is about the person: a provider who also supplies an internet access service or an app distribution service is outside the row altogether.
  The formula would use inputs 10 and 12 inside the NOT in place of inputs 7 and 8, so the decision would have ten distinct inputs, with inputs 10 and 12 each used twice, and the discriminating case would answer FALSE.
- Where the person provides only the one online service, the two readings give the same answer.

### F-OCHA-07: the table in the deposit (touches no leaf)

- The deposit prints the table of section 7 in two columns whose cells run together (lines 611-631, quoted in `ocha-s7.l4` as printed): a row's label is split across lines that also carry its recipient cell.
- Reading A (taken): each recipient cell belongs to the row whose label sits beside it, in the order of the rows.
  The earlier pass compared the deposit's section 7 with lawplain's text of section 7, which is in reading order, and found the same pairing; that comparison was not repeated in the second batch.
- Reading B: some other pairing of cells to rows.
  The deposit offers none, and nothing in this row supports one; if the pairing were wrong, only the recipient column of the affected rows would move.

### F-OCHA-08: ground (a) of section 42(1) (touches no leaf; changes what input 1 means)

- The Act: "the requirements of section 6(1) were not satisfied" (line 1551).
  Section 6(1) is worded in terms of what the officer "reasonably suspects", or "suspects or has reason to believe" (lines 580-586).

```
-- src:1548 | 42.—(1) A Reviewing Tribunal may only cancel a Part 2 direction
-- src:1549 | under section 41(3) on any of the following grounds:
-- src:1551 | (a) the requirements of section 6(1) were not satisfied;
```
- Reading A (taken): the ground asks whether section 6(1) was satisfied on the true facts, so input 1 of `ocha-s42.l4` is TRUE when `ocha-s6.l4` answers FALSE on the true facts.
- Reading B: the ground asks whether the officer's suspicion met the standard of section 6(1) on what the officer knew when giving the direction.
  The formula is the same; only what input 1 means changes.
- A case on which the readings can differ: several statements of drug sales are before the officer, and before the Tribunal they are shown to be invented and no sale took place.
  Ground (a) is "the requirements of section 6(1) were not satisfied" (line 1551), and section 6(1)(a) asks whether the officer "reasonably suspects that a specified offence has been committed" (lines 580-581).
  Under reading A the facts supplied are the ones the Tribunal finds (the statements are invented), and whether the suspicion was reasonable is judged on them; under reading B they are the ones the officer had when giving the direction, and a suspicion reasonable on the statements as they stood meets section 6(1).
  `ocha-s42-tests.l4` has no assertion for this case: input 1 is a supplied fact, and which way it is set is the whole difference.
- Not a fork: the Act says the Tribunal "may only" cancel on a listed ground (lines 1548-1549) and that it "may" determine an appeal by affirming or cancelling (lines 1537-1539).
  The decision therefore answers whether a ground is available, and not whether the direction must be cancelled.

### F-OCHA-09: "in relation to" in section 29(2)(b) (touches the formula by structure, not by a leaf)

- The Act: paragraph (b) lists four instruments and then ", in relation to" two things.

```
-- src:1261 | (b) an online location at which an online service of an online
-- src:1262 | service provider can be accessed, if the online service
-- src:1263 | provider did not comply with a Part 2 direction, a
-- src:1264 | rectification notice, an implementation directive or a
-- src:1265 | Part 6 order, in relation to —
-- src:1267 | (i) that online service; or
-- src:1269 | (ii) any online activity, online service, online material,
-- src:1270 | online account, app or online location that can be
-- src:1271 | accessed on or through that online service.
```
- The definition of "non-compliant online service" in section 2(1) uses the same words and the same comma before "in relation to", so it does not settle which reading is meant:

```
-- src:293 | “non-compliant online service” means an online service of an
-- src:294 | online service provider who did not comply with a Part 2
-- src:295 | direction, a rectification notice, an implementation directive
-- src:296 | or a Part 6 order, in relation to that online service or any
-- src:297 | online activity, online material, online account, app, online
-- src:298 | service or online location that can be accessed on or through
-- src:299 | that online service;
```
- Reading A (taken): "in relation to" applies to all four instruments, so the four are an OR that is ANDed with the OR of the two relations (inputs 4 to 7, then 8 and 9).
- Reading B: it applies only to the last, a Part 6 order, because of where the comma falls: the formula would be (a Part 2 direction OR a rectification notice OR an implementation directive OR (a Part 6 order AND (relation 1 OR relation 2))), and the first three would need no relation.
  `ocha-s29-tests.l4` has four cases (one for each instrument) in which the instrument was not complied with and the non-compliance is not in relation to the service or anything on or through it; three of them answer FALSE under reading A and TRUE under reading B.
- The same clause ties the instrument and the relation together: the provider did not comply with a Part 2 direction, a rectification notice, an implementation directive or a Part 6 order "in relation to" the service or what is accessible on or through it.
  The formula holds the instrument (inputs 4 to 7) and the relation (inputs 8 and 9) as separate inputs, so the pairing is carried by what the inputs say: inputs 8 and 9 are about the non-compliance with the instrument whose input is TRUE.
  A non-compliance with something that is not one of the four, such as a written notice under section 48, sets none of inputs 4 to 9, and `ocha-s29-tests.l4` has a case for it.

### F-OCHA-10: the gate in section 28(1) (touches the formula by one leaf if reading B)

- The Act: section 28(1) lets the competent authority give a Part 6 order if any person has not complied with a requirement of a Part 2 direction, a rectification notice, an implementation directive or a Part 6 order.

```
-- src:1224 | 28.—(1) The competent authority may give a Part 6 order if any
-- src:1225 | person has not complied with a requirement of a Part 2 direction, a
-- src:1226 | rectification notice, an implementation directive or a Part 6 order.
```
- Reading A (taken): the formula does not repeat the gate, because limb (a) and limb (b) of section 29(2) each already state a non-compliance.
  Section 28(1) is quoted in `ocha-s29.l4` as context and is not an input; row 28 of the coverage table is therefore `deferred` and not `encoded`.
- Reading B: section 28(1) is a separate gate: a tenth input, "any person has not complied with a requirement of a Part 2 direction, a rectification notice, an implementation directive or a Part 6 order", ANDed with the two limbs.
  Row 28 would then be `encoded (in part)`.

### F-OCHA-11: who receives a notice under section 48(1) (touches no leaf)

- The Act: the notice requires "the provider of the online service or the proprietor of the online location" to provide information (lines 1937-1940), and paragraph (d) lists information about "the proprietor of an online account" among what may be required (lines 1951-1953), but the account's proprietor is not named among the recipients.

```
-- src:1937 | the police officer or enforcement officer (as the case may be) may, by
-- src:1938 | written notice, require the provider of the online service or the
-- src:1939 | proprietor of the online location to provide all or any of the following
-- src:1940 | information (whichever is applicable, whether stored in Singapore or
```
```
-- src:1951 | (d) information about any online account, or the proprietor of
-- src:1952 | an online account, through which the online activity was
-- src:1953 | conducted;
```
- Reading A: where the activity was "through an online account", the notice may go to the provider of the online service on which the account is held.
- Reading B: the recipients are only those named, so an account-only activity needs the account to sit on an identified service.
- The decision asks whether the power is available on the officer's facts, not to whom the notice goes, so it takes neither reading; both are recorded because a later decision about recipients would have to choose.

### F-OCHA-12: where the officer's suspicion ends in section 48(1) (touches the wording of leaves)

- The Act: the officer "reasonably suspects that" (a) a specified offence has been committed and (b) any online activity in furtherance of the offence has occurred on or through an online service, through an online account or at an online location.

```
-- src:1927 | 48.—(1) Where a police officer of or above the rank of sergeant or
-- src:1928 | an enforcement officer reasonably suspects that —
-- src:1930 | (a) a specified offence has been committed; and
-- src:1932 | (b) any online activity in furtherance of the offence has
-- src:1933 | occurred (whether in Singapore or outside Singapore) on
-- src:1934 | or through an online service or through an online account
-- src:1935 | or at an online location,
```
- Reading A (taken): paragraph (b) is read whole as what the officer reasonably suspects.
  The suspicion of the online activity is input 5, and the three places (inputs 6 to 8) follow it as three alternatives, each worded as a suspicion of the officer ("the officer reasonably suspects that the online activity has occurred ...").
  The Act itself states the activity once and lists the places once, so the picture shows the same two steps.
- Reading B: the officer's suspicion reaches only the activity, and the places are facts to be shown apart from it, so inputs 6 to 8 would read "the online activity has occurred on or through an online service", "... through an online account" and "... at an online location".
  The formula is the same; only what inputs 6 to 8 mean changes.
- The offence is split from the officer's suspicion that it has been committed (inputs 3 and 4) exactly as in section 6(1)(a): see F-OCHA-02, reading A.

### F-OCHA-13: "for the purpose of complying with or giving effect to" in section 57(1) (touches no leaf; changes what inputs 3 to 8 mean)

- The Act: the act is done or omitted "with reasonable care and in good faith and for the purpose of complying with or giving effect to" one of six instruments.

```
-- src:2245 | 57.—(1) No person or officer, employee or agent of the person shall
-- src:2246 | incur any civil or criminal liability under any written law or rule of
-- src:2247 | law, or be liable for any breach of confidence or to any disciplinary
-- src:2248 | action by a professional body, for doing or omitting to do any act, if
-- src:2249 | the act is done or omitted to be done with reasonable care and in good
-- src:2250 | faith and for the purpose of complying with or giving effect to —
```
- Reading A (taken): the purpose covers only what the instrument requires.
- Reading B: it also covers steps reasonably incidental to carrying the instrument out.
  The text says "purpose", which does not settle how far an act may go beyond the instrument.
  The formula is the same; only what inputs 3 to 8 mean changes.

### F-OCHA-14: "all reasonable steps" and the section 54(3) matters for a stop communication direction (touches no leaf; changes what inputs 2 and 3 mean)

- The Act: a stop communication direction is "a direction requiring the recipient to take all reasonable steps to do one or more of the following" (lines 635-636); section 50(1)(b) asks whether the person, without reasonable excuse, "fails to comply with any requirement of the direction" (lines 1995-1996).
  Section 54(3) makes two matters a defence "except in relation to a stop communication direction" (lines 2197-2198), but begins "Without limiting the meaning of 'reasonable excuse'" (line 2196).
  The text does not say whether, for a stop communication direction, proof that it was not reasonably practicable to do more than was done, or that there was no better practicable means, bears on whether the person "fails to comply with" a requirement to take "all reasonable steps", or is a reasonable excuse.
- Reading A (taken): for a stop communication direction those matters are not read into input 2 or input 3.
  Input 2 is whether the person did not do what the direction required, input 3 is a reasonable excuse supplied as a plain fact, and a case with the matters proved and input 3 FALSE answers TRUE (`ocha-s50-tests.l4`, the two assertions for a stop communication direction with section 54(3) matters proved).
- Reading B: those facts may still make input 2 FALSE (the person took all reasonable steps) or input 3 TRUE (a reasonable excuse), and the same two assertions would answer FALSE.
  The formula is the same; only what inputs 2 and 3 mean changes.

### F-OCHA-15: "has control of the relevant material" in the first row of the table in section 7 (touches no leaf; changes what input 2 means)

- The Act: row 1 names "A person who has control of the relevant material or the proprietor of the relevant location" (lines 613-617).
  Section 2(1) defines "proprietor" for an online account as "a person who has control of the account" (lines 385-386) and for an online location by editorial control among other things (lines 379-383); it does not define "has control of" for material.
  Whether the provider of a service that stores material another person posted "has control of" that material, and so may receive a stop communication direction as well as a disabling direction, is not settled by the text.
- Reading A: such a provider has control of the material, so input 2 is TRUE for it.
- Reading B: only a person with a narrower control has it (for example the person who posted the material), and the provider is in the disabling row alone.
- The decision takes neither reading: input 2 is a supplied fact, and the case is folded into it ("decided by Claude 2026-12-01, pending Meng's review"); the formula does not change.

### F-OCHA-16: "is given" in section 50(1)(a) and "recipient" (touches no leaf; changes what input 1 means)

- The Act: section 50(1)(a) reads "is given a stop communication direction" (line 1990), and the other four subsections are in the same words.
  "recipient" is defined as "a person who is given the Part 2 direction in accordance with section 7" (lines 391-392); section 13(5) uses "recipient", and section 50 does not.
  The text does not say whether a person given a direction outside the table in section 7, or where section 6(1) was not met, is "given" it for section 50, or whether the answer lies in cancellation under section 42(1).
- Reading A (taken): input 1 is TRUE for any person who is given the direction, whether or not section 6(1) or section 7 was met.
- Reading B: input 1 is TRUE only for a recipient, a person given the direction in accordance with section 7.
  The formula is the same; only what input 1 means changes.

## What the Act does not say, and where each case is folded (FALSE versus not covered)

A plain yes or no decision cannot say "the Act does not say".
Every folding choice below is decided by Claude 2026-12-01, pending Meng's review.

- **K1, an offence in neither Part of the First Schedule.**
  Inputs 2 and 5 are both FALSE, so both limbs are FALSE and the decision answers FALSE; the Act's words give the power only on those two routes.
- **K1, a person who is not a designated officer.**
  The decision answers FALSE, as section 6(1) gives the power to "A designated officer" (input 1).
  How a person becomes a designated officer (section 4) is not encoded.
- **K2, a direction given but not served.**
  Whether the person "is given" the direction is input 1; a direction not yet served in a way that takes effect under section 45 is folded into input 1 being FALSE.
  Section 45 is not encoded.
- **K2, "whether in Singapore or outside Singapore".**
  It adds no condition and is not an input.
- **K2, penalties.**
  Section 50(6) to (8) is a table of penalties by direction type and is not a condition of the offence.
- **K4, a substituted direction.**
  Input 2 or 3 TRUE ends the duty under the direction that was substituted.
  Whether the substituting direction is itself a Part 2 direction that this decision is then asked of afresh is not asked here.
- **K4, a direction with no expiry.**
  Input 1 is FALSE.

- **K3, no direction fact TRUE, or more than one.**
  If none of inputs 1, 4, 5, 9 and 11 is TRUE the decision answers FALSE, because no row applies.
  If more than one is TRUE the decision answers TRUE when any one of those rows holds; the Act states one kind for each direction, so the decision does not check that exactly one is TRUE.
  The test module has no assertion for that case, because the Act gives no answer for it.
- **K3, inputs that are not independent.**
  Inputs 6 and 7 both TRUE (the person provides an online service that is an internet access service) imply input 10, and inputs 6 and 8 both TRUE imply input 12; several tests set the first pair without the third.
  The decision does not enforce this, and the answer does not turn on it: inputs 10 and 12 are read only by the access blocking and app removal rows, and inputs 7 and 8 only inside the NOT of the disabling and account restriction row.
- **K3, a recipient who is also a provider of another kind.**
  A person who provides an ordinary online service and also an internet access service is inside the disabling and account restriction row under reading A (F-OCHA-06); the Act does not say so in terms.
- **K5, a ground the Act does not list.**
  The Act says "may only", so the decision answers FALSE when none of the three grounds holds; whether the Tribunal could cancel for another reason is not asked.
- **K5, an appeal that is not before the Tribunal.**
  Section 41(1) (an appeal made under section 18 or 37 and served on the Secretary) is not an input; the decision asks only whether a ground exists.
- **K9, a location that meets neither limb.**
  The Act says the location "must be" one of the two, so the decision answers FALSE where neither limb holds.
  A non-compliance with an instrument that is not one of the four listed is not a fact here and is folded into the instrument inputs being FALSE.
- **K9, whether a person is a proprietor.**
  "proprietor" is defined in section 2(1) (lines 367-386); whether the person is the proprietor of the location is folded into input 1.
- **K7, an offence listed only in Part 2 of the First Schedule.**
  Input 3 is FALSE and the decision answers FALSE, because "specified offence" means an offence specified in Part 1 (lines 466-467); the Act's text does not say so about section 48(1) in terms.
- **K7, what the notice may require, and its form.**
  Paragraphs (c) to (e) (the information that may be required), the form, manner and time specified in the notice, and the reach of a notice to persons outside Singapore (section 49) are not conditions of the power and are not inputs.
- **K8, the kind of liability.**
  The decision answers whether the section's protection applies; it does not ask which kind of liability (civil, criminal, breach of confidence or disciplinary action by a professional body) is in question.
  A liability of a kind the section does not list is not asked about.
- **K8, an officer, employee or agent.**
  The question is asked of the person to whom the instrument is given, or of an officer, employee or agent of that person; the principal's instrument is the one each purpose box names.
- **K8, an act done for another purpose.**
  If none of inputs 3 to 8 is TRUE the decision answers FALSE; the Act's text does not say what protection, if any, such an act has, and section 57(2) (protection of officers of the Act) is a separate decision.

## Open questions

- The in-force date, as set out above.
- Whether reading A of F-OCHA-05 (five leaves) or reading B (four) is wanted for the page.
- Whether the page should connect `ocha-s42.l4` to `ocha-s6.l4` and `ocha-s7.l4` by calling them (each drawn as one box) instead of taking their answers as plain facts; the key modules import nothing, so this row does the second.
- Whether `ocha-s7.l4` should be drawn as five rows (15 boxes) instead of four groups (12), and whether the exclusion is about the service or the person (F-OCHA-06).
- Whether limb (a) of section 29(2) should be one box, as the Act prints it as one limb, or two as here; and whether section 28(1) should be a box (F-OCHA-10, which would make row 28 `encoded (in part)`).
- Whether the long leaf labels of `ocha-s57.l4` (the phrase "for the purpose of complying with or giving effect to" repeated in six parallel boxes, so that each box is a whole sentence) should be shortened with one leading box, as was done for the places in `ocha-s48.l4`; the six boxes are parallel, and the widest of them is 444 px on the committed page.
- Whether the four key provisions considered and not encoded (K6, K10, K11, K12) should be encoded.
- Whether the section 54(1) matters should be shown on a picture as inputs that do not change the answer, which the decision does not do (F-OCHA-03).
- Which reading of F-OCHA-14 (the section 54(3) matters for a stop communication direction), F-OCHA-15 (control of material) and F-OCHA-16 (a direction that is given outside section 7) is wanted.
- Whether the quotation of section 7 on the page should show the table in two columns: the deposited text prints the columns run together, and no choice of line ranges separates them.
