# Online Safety (Relief and Accountability) Act 2025: eight key provisions as yes or no decisions (`ladders-sonnet-5.5`)

Status: draft, not read by a lawyer.
It describes what the Act says and takes no view on whether the Act is good policy.
Every reading choice below is marked "decided by Claude 2026-12-01, pending Meng's review".

Findings: none.
Each Illustration that bears on a decision was tested against the formula with the inputs set as the Illustration states them, and the formula gives the Illustration's answer; so there is no `findings.json` and no expected-failed assertion, and every assertion in this row is satisfied.
Two Illustrations are read under a stated reading, and the assertions for them are marked reading-dependent: Illustration (b) to section 9(2) (fork F-OSRAA-26) and Illustrations (a) and (c) to section 13(2) (fork F-OSRAA-27).
In the five provisions of the second batch, the Act prints Illustrations to sections 9(1), 9(2), 9(3), 15 and 91(4), and none to sections 22, 43 and 44 (deposit lines 1811 to 1864 and 2734 to 2798, read).
Those to sections 9 and 15 are tested.
The three Illustrations to section 91(4) are about the reasonable steps of section 91(3)(b).
Illustration (b) does not say whether the posts were removed, which is limb (d) of section 91(6); the assertion for card P18 adds that one fact and records the presumption arising, and the Illustration's answer is the contrary that section 91(6) lets be proved, outside the decision (fork F-OSRAA-18).
The Illustrations to section 9(3) are tested through the decision for section 9(3) (fork F-OSRAA-14).

The key-provision list, the coverage list and the in-force note named below were drawn up before the encoding; they are not kept in this folder, and what this file takes from them is stated where it is used.

## Seat

The repository's `CLAUDE.md` rules (2026-10-18) that every encoding is written from the seat of the individual to whom the law is applied, and gives officials no seat.
This row draws key provisions for illustration as ladder diagrams, and 2 of its 14 drawn decisions (`s26`, `s43`) are put from the side of the court, a Minister, the Authority, the Commissioner, a Tribunal or an officer, which the seat rule gives no seat.
The other decisions are put from the side of the person the Act applies to.
No seat layer is written for the official-side decisions.
That departs from the ruling for those decisions: decided by Claude 2026-12-01, pending Meng's review.

## What this folder holds

- Fourteen decisions in eight modules, each a rule that answers TRUE or FALSE and is meant to be drawn as a ladder diagram.
  The first batch: `osraa-s71.l4` (one decision), `osraa-s13.l4` (three decisions: the key decision, and the meaning of "intimate image or recording" and of "private act") and `osraa-s26.l4` (one decision).
  The second batch: `osraa-s9.l4` (two decisions: the key decision, and section 9(3), who else may be a victim), `osraa-s22.l4` (four decisions: the key decision, an OR of three limbs, and one decision for each of section 22(1), 22(2) and 22(3)), `osraa-s91.l4` (one decision), `osraa-s43.l4` (one decision) and `osraa-s15.l4` (one decision).
- Tests for each, written from the Act's own words and Illustrations: `osraa-s71-tests.l4`, `osraa-s13-tests.l4`, `osraa-s26-tests.l4`, `osraa-s9-tests.l4`, `osraa-s22-tests.l4`, `osraa-s91-tests.l4`, `osraa-s43-tests.l4` and `osraa-s15-tests.l4`.
- `check.sh`, `fetch-main-l4.sh` and `srcrefs.py`, copied byte for byte from the Broadcasting Act row (`../../../broadcasting-act-1994/encodings/legalese-sonnet-5.5/`).
- `encoding.json` and `SOURCE-LICENSE.md`.
- `ladder/` (the recipe and the build of the page: `decisions.json`, `build.sh`, `recipe.md`) and `page/osraa.html` (the built page); see "The page" below.
- The naive row beside this one (`../naive-2026-10/`) was not edited, nothing was imported from it and no module was copied from it.
  Read: its `NOTES.md`, lines 1 to 60.
  Not read: its `.l4` modules.

The deposited text is `../../registers/source-bundle/OSRAA2025.txt`, the informal consolidation "version in force from 29/6/2026".
Every quotation in the `.l4` files is a line of that file, copied by `srcrefs.py quote` with its line number, and re-checked by `srcrefs.py check`.

## Scope: which key provisions, and why each

Thirteen key provisions are proposed for the Act (the key-provision list drawn up before the encoding); the first eight are encoded here, in two batches (the first batch: `s71`, `s13`, `s26`; the second batch: `s9`, `s22`, `s91`, `s43`, `s15`), and five were considered and are not in the first eight.

| key | provision | question | why it was chosen |
|---|---|---|---|
| `s71` | sections 71(1) and 73(1) and (3) | Is failing to comply with a Part 5 direction an offence under section 71? | It is the Act's offence for ignoring a direction. A reader learns that the offence has two conditions, that a reasonable excuse answers it, and that the accused carries the burden of the two defences of section 73(3). |
| `s13` | section 13(1), (2) and (3) | Is the communication intimate image abuse under section 13? | It is a Part 3 test with a list of alternative contents and a reasonable-person limb; the same definition is used by the tort in section 83 and by the activities in sections 89(1) and 93(1). |
| `s26` | section 26(1), (2), (5) and (6) | May the Commissioner give a Part 5 direction other than a right-of-reply direction under section 26? | It is the Act's answer to when the Commissioner can act, and where the Act separates the activities for which only a right of reply is available from the others. |
| `s9` | section 9(1) to (4), with section 3(1) "online harassment" and section 9(3) | Is the communication online harassment under section 9? | It is the first of the Part 3 tests, and section 3(1) gives it two meanings, one for Parts 4, 5 and 6 and one for Parts 11 and 12; the second leaves out the combination rule of section 9(4). A reader learns that the test is about what a reasonable person would conclude, and that sexual or indecent material for science, medicine, education or art is outside it. |
| `s22` | sections 22(1) to (3) and 4(1) | Is the person eligible to make a report to the Commissioner under section 22? | It answers who may use the Act at all: the victim, a person on a victim's behalf, and a person reporting incitement of enmity or violence, each with its own conditions; section 4(1) says a public agency may not report under section 22(1) or (3). |
| `s91` | section 91(6), with sections 89(1) and 91(5) | Is the administrator presumed under section 91(6) to have failed to take the reasonable steps? | It is how the Act reaches those who run groups, forums and pages; a reader sees what a victim has to prove. |
| `s43` | sections 43(1) and 44(1) and (2) | May the Commissioner give an access blocking order under sections 43 and 44? | It is the step the Act takes when a Part 5 direction is not followed, and the place where the Act reaches providers of internet access services. |
| `s15` | section 15 | Is the online activity online impersonation under section 15? | It is the smallest of the Part 3 tests: conduct, a reasonable-person limb and an express exception, in four conditions. |

Five other key provisions were considered and are not in the first eight: `s14`, `s19`, `s16`, `s20` and `s90`.
Their rows in the coverage table below read `deferred: key provision considered, not in the first eight`.
Nothing in them was encoded.
Also considered: `s14` image-based child abuse (section 14), `s19` online instigation of disproportionate harm (section 19), `s16` inauthentic material abuse (section 16), `s20` incitement of enmity (section 20) and `s90` facilitating or permitting an applicable online harmful activity (section 90).

## What each decision says, in the Act's order

**`Is failing to comply with a Part 5 direction an offence under section 71?`** (`osraa-s71.l4`, six inputs)

- The person is given a Part 5 direction; AND
- the person fails to comply with a requirement of it; AND NOT
- the person has a reasonable excuse other than the matters in section 73(3); AND NOT
- (the accused proves, on a balance of probabilities, that (it was not reasonably practicable to do more than what was in fact done, OR there was no better practicable means than what was in fact used)).

**`Is the communication intimate image abuse under section 13?`** (`osraa-s13.l4`, six inputs)

- Online material was communicated; AND
- the material contains an intimate image or recording of the victim, OR an offer to sell or distribute one, OR an advertisement of one; AND
- the contents are without the victim's consent; AND
- a reasonable person would conclude that the material is likely to cause the victim harassment, alarm, distress or humiliation.

**`Is the image or recording an intimate image or recording under section 13(2)?`** (`osraa-s13.l4`, four inputs)

- The image or recording is of the person's genital or anal region (bare or covered by underwear), OR of the person's breasts, the person being a female (bare or covered by underwear), OR of the person doing a private act; AND NOT
- no reasonable person would believe it depicts that person.

**`Is the person doing a private act under section 13(3)?`** (`osraa-s13.l4`, four inputs)

- The person has a reasonable expectation of privacy in the circumstances; AND
- the person is in a state of exposure or underwear, OR is using a toilet, showering or bathing, OR is doing a sexual act that is not of a kind ordinarily done in public.

**`May the Commissioner give a Part 5 direction other than a right-of-reply direction under section 26?`** (`osraa-s26.l4`, eleven inputs)

- A report was made by or on behalf of a person mentioned in section 22(1) or (3); AND
- the Commissioner has reason to suspect that online harmful activity was conducted in respect of the person or the group; AND NOT
- the activity is a publication of statement harmful to reputation (section 26(6)); AND NOT
- (the activity is a publication of false material (section 26(5)) AND NOT ((the false statement of fact is that the victim approved, endorsed, promoted, provided a testimonial for or invested in, OR is affiliated or associated with) AND the false statement of fact is about any genuine or purported trade, OR investment, OR business, OR commercial activity, OR online location soliciting funding, donations or financial support)).

**`Is the communication online harassment under section 9?`** (`osraa-s9.l4`, ten inputs, twelve boxes)

- Online material was communicated; AND
- ((a reasonable person would conclude the material is threatening, OR abusive, OR insulting, OR sexual, OR indecent; AND a reasonable person would conclude it is likely to cause a person harassment, alarm, distress or humiliation) OR (the term is used for the purposes of Parts 4, 5 and 6 AND, considered together with one or more other communications of online material, the communication would satisfy the requirements of section 9(1))); AND NOT
- ((the material is sexual, OR indecent) AND it has a legitimate purpose related to science, medicine, education or art).

The sexual and indecent inputs appear twice, as the same two inputs, so the picture has twelve boxes for ten inputs.

**`May a person to whom the communication is not directed also be a victim under section 9(3)?`** (`osraa-s9.l4`, two inputs)

- The person is not the person to whom the communication in section 9(1) is directed; AND
- by reason of the person's personal relationship with the person to whom the communication was directed, the communication is likely to cause the person harassment, alarm, distress or humiliation.

**`Is the person eligible to make a report to the Commissioner under section 22?`** (`osraa-s22.l4`, three inputs)

- The person is eligible under section 22(1); OR the person is eligible under section 22(2); OR the person is eligible under section 22(3).

**`Is the victim eligible to make a report to the Commissioner under section 22(1)?`** (`osraa-s22.l4`, six inputs)

- The person is a victim of the alleged online harmful activity; AND NOT
- the alleged activity is incitement of enmity or incitement of violence; AND
- (the person is a citizen of Singapore, OR a permanent resident of Singapore, OR a person who has a prescribed connection to Singapore); AND NOT
- the person is a public agency (section 4(1)).

**`Is the person eligible to make a report on behalf of a victim under section 22(2)?`** (`osraa-s22.l4`, five inputs)

- The report is made on behalf of a victim mentioned in section 22(1); AND
- ((the victim is below 18 years of age AND the person is the victim's parent or guardian) OR the person (including a public agency) is of a prescribed description OR the Commissioner is satisfied that the person (including a public agency) has obtained the written authorisation or written consent to make the report on behalf of the victim).

**`Is the person eligible to make a report about incitement of enmity or incitement of violence under section 22(3)?`** (`osraa-s22.l4`, six inputs)

- The alleged activity is incitement of enmity or incitement of violence; AND
- (the person is a citizen of Singapore, OR a permanent resident of Singapore, OR a person who has a prescribed connection to Singapore); AND
- the person fulfils the prescribed requirements; AND NOT
- the person is a public agency (section 4(1)).

**`Is the administrator presumed under section 91(6) to have failed to take the reasonable steps?`** (`osraa-s91.l4`, seven inputs)

- The proceedings are civil proceedings mentioned in section 91(5); AND
- the activity is an applicable online harmful activity under section 89(1); AND
- the victim proves that (a) an online harm notice was sent to the respondent in accordance with section 91(1) and (2); AND (b) the activity occurred at the online location administered by the respondent; AND (c) it involved the communication of online material; AND (d) after a reasonable period of time had passed since the notice was sent, that material was not removed from the location.

**`May the Commissioner give an access blocking order under sections 43 and 44?`** (`osraa-s43.l4`, eleven inputs)

- Any person has not complied with a requirement of a Part 5 direction; AND NOT
- the direction is a right-of-reply (user) direction or a right-of-reply (online service) direction; AND
- the order requires the provider of an internet access service to disable access by end-users in Singapore to the relevant location; AND
- ((the relevant location is an online location of an administrator who did not comply with a Part 5 direction in respect of (that online location OR any online material accessible at it OR any online activity conducted at it)) OR (the relevant location is an online location at which an online service of an online service provider can be accessed, where the provider did not comply with a Part 5 direction in respect of (that online service OR any online account, app, online material or online location accessible on or through it OR any online activity conducted on or through it))).

**`Is the online activity online impersonation under section 15?`** (`osraa-s15.l4`, four inputs)

- The online activity was conducted by one person in respect of another; AND
- it involves the person pretending to be the victim without the victim's consent; AND
- it would lead a reasonable person to believe that it was conducted by the victim when this was not in fact the case; AND NOT
- it is parody, satire or commentary which no reasonable person would believe is made by the victim.

### Inputs

Every input is a supplied yes or no fact.
Where the Act leaves a point to a judgment (reasonable excuse, reasonable person, likely to cause, reasonable expectation of privacy, reason to suspect), the judgment is the input, named in the Act's words.
Where the Act speaks of a defined term (Part 5 direction, publication of false material, publication of statement harmful to reputation, a person mentioned in section 22(1) or (3), "distribute", "communicate"), the term is inside the input that uses it; its own section is not re-encoded in these modules.

`osraa-s71.l4`:

1. the person is given a Part 5 direction
2. the person fails to comply with a requirement of the Part 5 direction
3. the person has a reasonable excuse other than the matters in section 73(3)
4. the accused proves, on a balance of probabilities, that
5. it was not reasonably practicable to do more than what was in fact done to comply with the Part 5 direction
6. there was no better practicable means than what was in fact used

`osraa-s13.l4`, the key decision:

1. online material was communicated
2. the material contains an intimate image or recording of the victim
3. the material contains an offer to sell or distribute an intimate image or recording of the victim
4. the material contains an advertisement of an intimate image or recording of the victim
5. the contents are without the victim's consent
6. a reasonable person would conclude that the material is likely to cause the victim harassment, alarm, distress or humiliation

`osraa-s13.l4`, section 13(2): the image or recording is of the person's genital or anal region, whether bare or covered by underwear; is of the person's breasts, the person being a female, whether bare or covered by underwear; is of the person doing a private act; and no reasonable person would believe the image or recording depicts that person.

`osraa-s13.l4`, section 13(3): the person has a reasonable expectation of privacy in the circumstances; is in a state where the genital or anal region, or breasts (if a female), are exposed or covered only by underwear; is using a toilet, showering or bathing; is doing a sexual act that is not of a kind ordinarily done in public.

`osraa-s26.l4`:

1. a report was made by or on behalf of a person mentioned in section 22(1) or (3)
2. the Commissioner has reason to suspect that online harmful activity was conducted in respect of the person or the group
3. the activity is a publication of statement harmful to reputation as defined in section 18
4. the activity is a publication of false material as defined in section 17
5. the false material published contains or consists of a false statement of fact that the victim approved, endorsed, promoted, provided a testimonial for or invested in
6. the false material published contains or consists of a false statement of fact that the victim is affiliated or associated with
7. to 11. the false statement of fact is about any genuine or purported trade; investment; business; commercial activity; online location soliciting funding, donations or financial support

### Inputs of the second batch

Every input below is a supplied yes or no fact, as above.

`osraa-s9.l4`, `Is the communication online harassment under section 9?`:

1. online material was communicated
2. a reasonable person would conclude that the material is threatening
3. a reasonable person would conclude that the material is abusive
4. a reasonable person would conclude that the material is insulting
5. a reasonable person would conclude that the material is sexual
6. a reasonable person would conclude that the material is indecent
7. a reasonable person would conclude that the material is likely to cause a person harassment, alarm, distress or humiliation
8. the term is used for the purposes of Parts 4, 5 and 6
9. considered together with one or more other communications of online material, the communication would satisfy the requirements of section 9(1), after taking into account their number, the period of time, their nature and the circumstances
10. the material has a legitimate purpose related to science, medicine, education or art

`osraa-s9.l4`, `May a person to whom the communication is not directed also be a victim under section 9(3)?`:

1. the person is not the person to whom the communication in section 9(1) is directed
2. by reason of the person's personal relationship with the person to whom the communication was directed, the communication is likely to cause the person harassment, alarm, distress or humiliation

`osraa-s22.l4`, `Is the person eligible to make a report to the Commissioner under section 22?`:

1. the person is eligible under section 22(1) to make a report about the alleged online harmful activity
2. the person is eligible under section 22(2) to make a report on behalf of a victim
3. the person is eligible under section 22(3) to make a report about the alleged incitement of enmity or incitement of violence

`osraa-s22.l4`, `Is the victim eligible to make a report to the Commissioner under section 22(1)?`:

1. the person is a victim of the alleged online harmful activity
2. the alleged online harmful activity is incitement of enmity or incitement of violence
3. the person is a citizen of Singapore
4. the person is a permanent resident of Singapore
5. the person is a person who has a prescribed connection to Singapore
6. the person is a public agency

`osraa-s22.l4`, `Is the person eligible to make a report on behalf of a victim under section 22(2)?`:

1. the report is made on behalf of a victim mentioned in section 22(1)
2. the victim is below 18 years of age
3. the person is the victim's parent or guardian
4. the person (including a public agency) is of such description as may be prescribed
5. the Commissioner is satisfied that the person (including a public agency) has obtained the written authorisation or written consent to make the report on behalf of the victim

`osraa-s22.l4`, `Is the person eligible to make a report about incitement of enmity or incitement of violence under section 22(3)?`:

1. the alleged online harmful activity is incitement of enmity or incitement of violence
2. the person is a citizen of Singapore
3. the person is a permanent resident of Singapore
4. the person is a person who has a prescribed connection to Singapore
5. the person fulfils the requirements that are prescribed in relation to the report on the alleged incitement of enmity or incitement of violence
6. the person is a public agency

`osraa-s91.l4`, `Is the administrator presumed under section 91(6) to have failed to take the reasonable steps?`:

1. the proceedings are civil proceedings mentioned in section 91(5)
2. the activity is an applicable online harmful activity under section 89(1)
3. the victim proves that
4. an online harm notice was sent to the respondent in accordance with section 91(1) and (2)
5. the applicable online harmful activity identified in the online harm notice occurred at the online location administered by the respondent
6. the applicable online harmful activity involved the communication of online material
7. after a reasonable period of time had passed since the online harm notice was sent, that online material was not removed from the online location administered by the respondent

`osraa-s43.l4`, `May the Commissioner give an access blocking order under sections 43 and 44?`:

1. any person has not complied with a requirement of a Part 5 direction
2. the direction is a right-of-reply (user) direction or a right-of-reply (online service) direction
3. the order requires the provider of an internet access service to disable access by end-users in Singapore to the relevant location by means of that internet access service
4. the relevant location is an online location of an administrator who did not comply with a Part 5 direction in respect of
5. that online location
6. any online material accessible at that online location
7. any online activity conducted at that online location
8. the relevant location is an online location at which an online service of an online service provider can be accessed, where the online service provider did not comply with a Part 5 direction in respect of
9. that online service
10. any online account, app, online material or online location accessible on or through that online service
11. any online activity conducted on or through that online service

`osraa-s15.l4`, `Is the online activity online impersonation under section 15?`:

1. the online activity was conducted by one person (X) in respect of another person (the victim)
2. the online activity involves X pretending to be the victim without the victim's consent
3. the online activity would lead a reasonable person to believe that it was conducted by the victim when this was not in fact the case
4. the online activity is parody, satire or commentary which no reasonable person would believe is made by the victim

## Pictures

These are the fourteen pictures of the committed `page/osraa.html`; every size in the table is a `decisions[].size` value of `page/osraa.manifest.json`.
The label of a box is broken onto at most three lines (the manifest records `leaf_wrap` with `max_text_width` 280 and `max_lines` 3), and a long label still makes a wide box: the widest box is 663 px, in `osraa-s9.l4`.
The text of every box in each light SVG of the page was compared by script with the inputs of the modules: in all fourteen the boxes are exactly the inputs, with two inputs of the `s9` key picture drawn twice.
The picture tool's `list` shows each of the fourteen decisions below.
The picture tool lists three decisions for `osraa-s13.l4`, and only the first is the key; a page that makes one card per listed name would show all three.
It lists two for `osraa-s9.l4` and four for `osraa-s22.l4`, and in each the first is the key.

| module | decision | leaves | size (px) |
|---|---|---|---|
| `osraa-s71.l4` | Is failing to comply with a Part 5 direction an offence under section 71? | 6 | 1844 x 360 |
| `osraa-s13.l4` | Is the communication intimate image abuse under section 13? | 6 | 1543 x 409 |
| `osraa-s13.l4` | Is the image or recording an intimate image or recording under section 13(2)? | 4 | 973 x 409 |
| `osraa-s13.l4` | Is the person doing a private act under section 13(3)? | 4 | 984 x 409 |
| `osraa-s26.l4` | May the Commissioner give a Part 5 direction other than a right-of-reply direction under section 26? | 11 | 2726 x 750 |
| `osraa-s9.l4` | Is the communication online harassment under section 9? | 12 | 2291 x 645 |
| `osraa-s9.l4` | May a person to whom the communication is not directed also be a victim under section 9(3)? | 2 | 1057 x 219 |
| `osraa-s22.l4` | Is the person eligible to make a report to the Commissioner under section 22? | 3 | 653 x 428 |
| `osraa-s22.l4` | Is the victim eligible to make a report to the Commissioner under section 22(1)? | 6 | 1608 x 370 |
| `osraa-s22.l4` | Is the person eligible to make a report on behalf of a victim under section 22(2)? | 5 | 1181 x 409 |
| `osraa-s22.l4` | Is the person eligible to make a report about incitement of enmity or incitement of violence under section 22(3)? | 6 | 1713 x 370 |
| `osraa-s91.l4` | Is the administrator presumed under section 91(6) to have failed to take the reasonable steps? | 7 | 2624 x 219 |
| `osraa-s43.l4` | May the Commissioner give an access blocking order under sections 43 and 44? | 11 | 2542 x 606 |
| `osraa-s15.l4` | Is the online activity online impersonation under section 15? | 4 | 1668 x 243 |

The `s26` picture has eleven leaves against the aim of three to nine; fork F-OSRAA-07 says why.
The second batch has the same departures from the aim: the `s9` key picture has twelve boxes for ten inputs (the sexual and indecent inputs are drawn twice; fork F-OSRAA-11), and `s43` has eleven (fork F-OSRAA-23).
The widest pictures are `s26` (2,726 px) and `s91` (2,624 px); `s91` has seven boxes, in one row.

### The first drawings (2026-12-01)

The pictures were first drawn on 2026-12-01 with the picture kit's `draw` and a dev `jl4-lsp`, and with the renderer of that time, which kept each label on one line.
Each of those was drawn into the encoder's scratch folder and looked at as an image; every box was one of the input sentences above.
For the second batch, the `s9`, `s43`, `s91`, `s15` and `s22` key pictures and the `s22(3)` picture were rendered to PNG and looked at, and for all nine pictures the leaf labels in the picture tool's JSON were compared with the decision's inputs: the same set in each, with twelve boxes for ten distinct inputs in the `s9` key picture and one box per input in the other eight.
The SVG files that `draw` wrote are not filed in this folder; the committed page holds its pictures inline.

## The page

`ladder/` holds what builds the page: `decisions.json` (the captions, the provision lines, the intro and the quotation line numbers, written by a model), `build.sh` and `make-recipe.py` (scripts), `recipe.md` (the steps, each marked deterministic or model) and `recipe.pinned.json`.
`page/osraa.html` is the built page, with its manifest and receipts: fourteen pictures, 35 quotations sliced from the deposit by line number, and 42 receipts, each marked ok (`page/osraa.receipts.json`).
Two of the 42 record a check that did not run: the comparison of the kit's files with `MANIFEST.sha256`, because the kit was run from the unpacked zip without being installed, which the receipt words as a source checkout, and the do-not-name list, which the recipe skips.
The manifest records `l4-ladder 0.2.1`, renderer commit `cc6019c99351ab147c2e889d12b853e3da916af1` and the stamp `2026-12-01T00:00:00Z`, which is a value handed to the build and not the time of the last build.
The pictures on the page are drawn with `l4` and `jl4-lsp` of prerelease `unstable-20261126-1be4053` (`ladder/recipe.pinned.json`), which are not the dev build and the main builds that `check.sh` runs; `check.sh` and the page build are separate runs.
The browser check of the page (the kit's `tools/browser-check.mjs`, run from the kit's source at `kit-rc6`; the zip does not carry it) passed on the page as built on 2026-12-05 at 390 and 1280 pixels, with every value of its verdict true both times; `page/osraa.manifest.json` records the last run (light and dark).
It tests the page's layout properties, not what a reader makes of the pictures (open question 7).
`decisions.json` carries no `findings_file` because the row has no `findings.json`.

## In-force position

What the deposit says, checked by `grep` on 2026-12-01:

- Every page carries the footer "Informal Consolidation – version in force from 29/6/2026" (134 occurrences of "Informal Consolidation").
- The deposit's metadata (`OSRAA2025.meta.json`) gives `retrieved_date` 2026-10-05 and `in_force` "Current version as at 05 Oct 2026", with an empty `historical_versions`.
- Section 1(1) (deposit lines 284 to 289) says the Act "comes into operation on a date that the Minister appoints by notification in the Gazette".
- Section 3(1), at line 566, defines "online harmful activity" as the listed types "other than an activity the definition of which in Part 3 has not been brought into operation"; sections 89(1) and 93(1) say the same (lines 4722 and 4959).

What the deposit does not say: it does not say which, if any, of the Part 3 definitions (sections 9 to 21) are not in operation, and it names no commencement notification.
That is "not shown by the deposit and not checked"; this row claims no provision is, or is not, in operation beyond those words.
The Singapore Statutes Online status line and the commencement notification were not checked (the in-force note drawn up before the encoding records that the site refused the request).

Where this touches a key: the `s9`, `s13` and `s15` pictures (Part 3 definitions), the `s22` and `s26` pictures (which speak of an online harmful activity) and the `s91` picture draw the tests as written and have no leaf for the exclusion (forks F-OSRAA-05 and F-OSRAA-25); in `s91` the exclusion's wording sits inside the supplied fact about section 89(1).
The `s43` picture does not use the term "online harmful activity".
The `s71` picture does not depend on a Part 3 definition: a Part 5 direction is defined in section 3(1) and is not one of the Part 3 activities.

## Fork register

Each fork is a place where the text supports two readings.
Reading A is taken in the code unless the entry says otherwise.
Every entry is decided by Claude 2026-12-01, pending Meng's review.
How a provision is drawn is a different matter and is listed under "Layout choices" below.
The numbers are shared by the two lists, and are kept because the modules cite them.

**F-OSRAA-01** (`s71`; sections 71(1)(b) and 73(3)).
Section 73(3) begins "Without limiting the meaning of reasonable excuse, it is a defence ... if the accused proves, on a balance of probabilities, that" (deposit lines 3985 to 3987).
Section 71(1)(b) says "without reasonable excuse" (line 3906) and states no burden.
Reading A: the two limbs are examples of reasonable excuse that count only when the accused proves them.
The picture draws them as one exception, and the reasonable-excuse leaf is a reasonable excuse other than the matters in section 73(3).
On facts where a limb holds but the accused does not prove it, and no other excuse is supplied, the answer is yes, an offence.
Reading B: the matters of the two limbs are within "reasonable excuse" in section 71(1)(b), which states no burden, so a matter that holds but is not proved by the accused may still be an excuse.
On those facts the answer turns on who must establish "without reasonable excuse", which the text does not say: if the prosecution must, the answer is no, and if the accused must, it is yes.
The two readings give different answers on facts such as card s71-6, where both limbs hold in fact and the accused does not prove them.
The assertions for such facts record Reading A and are marked reading-dependent.

**F-OSRAA-03** (`s13`; section 13(1)(a)).
The words "that contains, without a person's (called in this section the victim) consent" (lines 1262 and 1263) do not say consent to what.
Reading A: consent to the communication of the contents online.
Reading B: consent to the image at any stage, including its creation.
Section 83(3)(b) speaks of the victim's consent "to the communication of the intimate image or recording" (lines 4396 to 4398); section 13(1)(a) does not say which.
The input is worded in the Act's words, "the contents are without the victim's consent", and the reading decides what a person supplying the fact has to establish.

**F-OSRAA-04** (`s13`; section 13(1)(a)(ii) and (iii), and section 13(2)).
Reading A: limbs (a)(ii) and (a)(iii), the offer and the advertisement, are supplied facts that use the defined words "intimate image or recording".
Reading B: the section 13(2) test is applied to the offered or advertised image as well.
The first choice of this entry, how the definitions sit with the key decision, is listed under "Layout choices".

**F-OSRAA-05** (`s13`, `s26`; section 3(1)).
Reading question: does the picture need a leaf for the exclusion of a Part 3 definition that "has not been brought into operation"?
The deposit does not say which, if any, are not in operation (see the in-force position above).
Reading A: the pictures draw sections 13 and 26 as written and have no such leaf; whether the Part 3 definition behind a given report is in operation is a fact outside the picture.
Reading B: `s13` takes a leading leaf "the definition of intimate image abuse in Part 3 has been brought into operation", and `s26` takes one for the activity complained of.
No claim is made here that any definition is or is not in operation.

**F-OSRAA-06** (`s26`; section 26(5) and (6)).
The text says "in respect of a publication of false material" and "in respect of a publication of statement harmful to reputation" and does not say whether the limits attach to the activity or to the whole report.
Reading A: the question is asked about the activity complained of, so a report that also complains of another activity can still support another kind of direction for that other activity.
Reading B: the limits apply to the report as a whole once it concerns a section 17 or 18 activity.

**F-OSRAA-08** (`s26`; section 26(5) and (6)).
Section 26(5) lifts its own limit for a publication of false material within (a) to (g); section 26(6) has no exception; the text does not say which governs an activity that is both a section 17 publication within the exception and a section 18 publication.
Reading A: each limit applies by its own words, so such an activity stays within section 26(6) and the answer is no.
Reading B: the section 26(5) exception lifts the limit for the whole publication, so the answer is yes.
The test `osraa-s26-tests.l4` records Reading A.

**F-OSRAA-09** (`s13`; Illustrations to section 13(2)).
The Illustrations (a) and (c) say an image or recording of B "engaging in a sexual act" is an intimate image or recording, and Illustration (b) says one that no reasonable person would believe depicts B is not; none names the limb of section 13(2)(a) that applies.
Reading A: the tests take limb (iii), the person doing a private act, as the limb the Illustrations rest on.
Reading B: they rest on another limb, or on no particular limb.
The mapping is the encoder's; the answers in the tests do not depend on which limb carries them.

**F-OSRAA-10** (`s9`; section 3(1) "online harassment", section 9(4)).
Section 3(1) gives "online harassment" two meanings: for Parts 4, 5 and 6 the meaning given by section 9(1) to (4), and for Parts 11 and 12 the meaning given by section 9(1), (2) and (3) only (deposit lines 556 to 562); it gives no meaning for any other Part.
Reading A: one decision, with an input in the words of section 3(1), "the term is used for the purposes of Parts 4, 5 and 6", that opens the combination route of section 9(4); when it is false the route is closed, which is how the Parts 11 and 12 meaning is read.
Reading B: two decisions, one for each meaning, each its own picture.
In Reading A the cases of every other Part are folded into the false input, so for them the combination route is closed; the text neither opens nor closes it for them.

**F-OSRAA-11** (`s9`; section 9(2)).
Reading A: section 9(2) removes material from "online harassment" as soon as it is sexual or indecent with a legitimate purpose, whatever else it is; the test records this.
Reading B: it removes material only where sexual or indecent is the only quality relied on under section 9(1)(a), so material that is also threatening, abusive or insulting stays within the definition.
Second choice: section 9(2) says "sexual or indecent material" without the words "a reasonable person would conclude".
Reading A: the two limb (a) inputs, "a reasonable person would conclude that the material is sexual" and "... indecent", are the same two inputs in section 9(2), so the judgment is the same in both places; the picture shows them twice.
Reading B: section 9(2) has its own inputs for sexual and indecent, which could be answered differently from limb (a).
Third choice: the words "a reasonable person would conclude" begin section 9(1) once and govern limbs (a) and (b).
Reading A: each of the six limb inputs carries them.
Reading B: a leading leaf holds them, and the limb inputs do not carry them.

**F-OSRAA-12** (`s9`; sections 9(2) and 9(4)).
Section 9(4) treats a communication that does not on its own satisfy "the requirements of subsection (1)" as satisfying them when it would together with other communications; section 9(2) is a separate subsection that begins "For the purposes of subsection (1)".
Reading A: the exclusion of section 9(2) is drawn over both routes, the communication on its own and the communication together with others; the test records this.
Reading B: the exclusion applies only to the route on its own.

**F-OSRAA-13** (`s9`; section 9(4)).
The text does not say whether the other communications must come from the same person or concern the same victim.
Reading A: the input is one supplied judgment about the communication considered together with one or more other communications of online material, and it does not require either.
Reading B: the other communications must come from the same person or concern the same victim.
No assertion depends on it.

**F-OSRAA-14** (`s9`; section 9(3) and its Illustrations).
Reading A: section 9(3) is its own small decision beside the key; the key decision's harm input speaks of "a person" and does not call it.
Reading B: the key decision takes the answer of section 9(3) as an input or calls it.
Section 9(3) opens "To avoid doubt"; for a person to whom the communication is directed, who is a victim through section 9(1)(b), the decision answers false, because section 9(3) is not what makes that person a victim.
The Illustrations to section 9(3) say "A reasonable person would (not) conclude that X is likely to be caused harassment, alarm, distress or humiliation"; section 9(3) itself says "is likely to cause X".
Reading A: the tests take the Illustration's conclusion as the answer to the second input.
Reading B: the second input carries a reasonable-person standard the subsection does not state.
The mapping of the Illustrations onto the inputs is the encoder's, as in F-OSRAA-09.

**F-OSRAA-15** (`s22`; sections 22(2)(b) and (c) and 4(1)).
Section 4(1) says a public agency may not make a report under section 22(1) or (3), but may on behalf of a person make a report; sections 22(2)(b) and (c) say "(including a public agency)".
Reading A: the input "the person is a public agency" is inside the decisions for section 22(1) and (3), negated, and not in the decision for section 22(2).
Reading B: it is one leaf around the whole OR, which would also bar a public agency under section 22(2)(b) and (c).
The first choice of this entry, how the limbs sit with the key decision, is listed under "Layout choices".

**F-OSRAA-16** (`s22`; sections 22, 23(2) and (3), 24(4)).
Reading A: "eligible" in section 22 is the whole test of who may report; the decision is worded to follow it.
Reading B: eligibility is joined with the prescribed requirements and form in section 23(2) and (3), which section 24(4)(a) to (c) lists as separate grounds for the Commissioner to refuse a report, so the question is "may make a report" and not "is eligible".

**F-OSRAA-17** (`s22`; sections 22(2) and 22(4)).
Section 22(2) speaks of "a victim mentioned in subsection (1)", and section 22(4) says "victim" is the victim mentioned in the Part 3 definition of the type of activity reported.
Reading A: the victim of section 22(2) is one input in the Act's words, "the report is made on behalf of a victim mentioned in section 22(1)", which holds the whole test of section 22(1) for the victim (the type of activity, the connection to Singapore); the citizenship, residence and connection inputs of the decisions for section 22(1) and (3) are about the person who reports.
Reading B: the victim's side is spelled out in the decision for section 22(2) as separate inputs for the victim's citizenship, residence and connection.

**F-OSRAA-18** (`s91`; section 91(6)).
Section 91(6) says the respondent's failure is "presumed until the contrary is proved".
Reading A: this is not an input; the decision answers whether the presumption arises on the facts the victim proves, and a rebuttal ends the presumption without being a condition of it.
Reading B: an input "the contrary has not been proved" is a leaf of the decision.
Illustration (b) to section 91(4) (lines 4886 to 4891) does not say whether the posts were removed, which is limb (d) of section 91(6).
The assertion for card P18 adds that one fact and records the presumption arising on those facts.
The Illustration's answer, that X has taken reasonable steps, is the contrary that section 91(6) lets be proved; it is outside the decision and is not a disagreement with the operative words.

**F-OSRAA-19** (`s91`; sections 91(3) and 91(6)(d)).
Reading A: the "reasonable time" for the duty in section 91(3) and the "reasonable period of time" in section 91(6)(d) are one period.
Reading B: they are assessed separately, the second only for the presumption.
The decision holds only the period of limb (d) as an input, so the formula is the same either way; the question is what a person supplying the fact has to establish.

**F-OSRAA-21** (`s91`; sections 91(5), 91(6) and 89(1)).
Reading A: "civil proceedings mentioned in subsection (5)" is one input, which holds section 91(5)(a) and (b) (the claimant sent the notice in accordance with subsections (1) and (2) and is a victim of the activity it identifies); and "an applicable online harmful activity" is one input in the words of section 89(1), which holds the eight listed activities and the words "other than an activity the definition of which in Part 3 has not been brought into operation".
Reading B: section 91(5)(a) and (b) are separate leaves (section 91(6)(a) repeats the notice limb of section 91(5)(a)), and the eight activities of section 89(1) are eight leaves or a decision of their own.
The input about section 89(1) stands outside the words "the victim proves that", while limbs (b) and (c) speak of "the applicable online harmful activity" inside them.
The input restates what limbs (b) and (c) presuppose, and when it is false while they are true the decision answers false (card s91-4).

**F-OSRAA-22** (`s43`; sections 43(1) and 44(2)).
Reading A: the person who "has not complied" in section 43(1) is the administrator or the online service provider named in section 44(2), so the direction in the input about a right-of-reply direction is the one that administrator or provider did not comply with.
Reading B: section 43(1) is met by any person's non-compliance, and section 44(2) separately limits the location, so the direction in that input is the one that person did not comply with.
The formula is the same either way, and the answer is not.
Take a user who ignored a stop communication direction, and an administrator of the same forum who ignored only a right-of-reply direction (lines 2736 to 2743 and 2770 to 2771).
On Reading A the input about a right-of-reply direction is true and the answer is no.
On Reading B it is false and the answer is yes.
The assertion for card P15 records Reading A and is marked reading-dependent.

**F-OSRAA-24** (`s15`; the Explanation).
The Explanation says "Parody, satire or commentary which no reasonable person would believe is made by a person is not online impersonation of that person"; it covers much of the ground of limb (b).
Reading A: it is its own input, negated, beside limb (b).
Reading B: it is read as saying what limb (b) already means and has no input of its own.
In Reading A an answer that limb (b) is met and that the Explanation applies is a contradictory set of facts; the decision answers false, as the Explanation says, and the test of the Explanation says so.

**F-OSRAA-25** (`s9`, `s15`, `s22`, `s91`; section 3(1) and section 89(1)).
Reading question: as F-OSRAA-05, does a picture need a leaf for the exclusion of a Part 3 definition that "has not been brought into operation"?
The deposit does not say which, if any, are not in operation (see the in-force position above).
Reading A: the pictures draw sections 9, 15, 22 and 91 as written and have no such leaf; the exclusion's wording sits inside the supplied fact "the activity is an applicable online harmful activity under section 89(1)" in `s91`, and whether the Part 3 definition behind a given case is in operation is a fact outside the picture in `s9`, `s15` and `s22`.
Reading B: each takes a leading leaf "the definition ... has been brought into operation".
No claim is made here that any definition is or is not in operation.
`s43` does not use the term "online harmful activity".

**F-OSRAA-26** (`s9`; section 9(2) and its Illustrations).
Section 9(2) says "sexual or indecent material that has a legitimate purpose related to science, medicine, education or art" (lines 1024 to 1026), and the Explanation says "Online material has a legitimate purpose related to art which a reasonable person would regard as art" (line 1028).
The Illustrations say "X's communication has a legitimate purpose related to education" (a) (lines 1035 to 1036) and "X's posts do not have a legitimate purpose related to science, medicine, education or art" (b) (lines 1041 to 1042).
Illustration (b) gives its reason in the setting: the material "is unrelated to the group's work", and X "continues to do so despite requests".
Reading A: the input is the legitimate purpose of the material as communicated, judged in the setting of its communication, so the Illustrations show how it is judged; Illustration (b) states the value of the input, false, and the decision follows it.
Reading B: the input is the purpose of the material in itself, apart from the setting; sex-education graphics would then have a purpose related to education, the exclusion would apply on Illustration (b)'s facts, and under that reading the Illustration's answer would differ from the formula's.
Not filed as a finding: under Reading A the input is a supplied judgment, the Illustration states its value, and the formula gives the Illustration's answer.
The assertion for Illustration (b) is marked reading-dependent.

**F-OSRAA-27** (`s13`; sections 13(2) and 13(3)).
Section 13(3) says a person is doing a private act "if, under circumstances in which the person has a reasonable expectation of privacy", the person is in one of three states (lines 1326 to 1337).
Illustrations (a) and (c) to section 13(2) (lines 1311 to 1314 and 1322 to 1324) are about an altered or generated image of an event that did not take place.
Reading A: the section 13(3) question is asked of the circumstances the image or recording depicts, so the supplied fact that the image or recording is of the person doing a private act holds for a depicted sexual act, as the Illustrations say.
Reading B: no section 13(3) question is asked for an altered or generated image.
The assertions for Illustrations (a) and (c) and card s13p2-1 rest on Reading A.
F-OSRAA-09 is about which limb of section 13(2)(a) the Illustrations rest on; this entry is about how section 13(3) applies to depicted circumstances.

**F-OSRAA-28** (`s22`; section 22(2)(a)).
"where the victim is below 18 years of age" (line 1828) names no time.
Reading A: the age is the age when the report is made.
Reading B: the age is the age when the alleged online harmful activity took place.
Cards s22-5 and s22p2-3 (a victim who turned 18 last month) and the assertion for card P6 rest on Reading A.

**F-OSRAA-29** (`s91`; sections 91(5) and 91(6)).
Section 91(5) opens "If an administrator contravenes subsection (3)" (line 4900), and section 91(6) presumes failure "to take the reasonable steps mentioned in subsection (3)(b)" in "any civil proceedings mentioned in subsection (5)" (lines 4911 to 4913).
Reading A: the input about proceedings holds proceedings brought under section 91(5) that allege a contravention of section 91(3), so the presumption does not wait for a contravention to be established.
Reading B: the input holds proceedings in which a contravention is established.
The formula is the same either way; the reading decides what a person supplying the first input has to establish.

## Layout choices

These entries are about how a provision is drawn, not about two readings of the text.
Each keeps its F-OSRAA number because the modules cite it.
The Boolean is the same under both layouts, except where an entry says otherwise.

**F-OSRAA-02** (`s71`; section 73(3)).
The words "the accused proves, on a balance of probabilities, that" begin section 73(3) once and govern both limbs.
Layout A: they are one leaf, with the two limbs under it, which keeps each label short.
Layout B: each limb's leaf carries the words, which gives two leaves instead of three.
For every case in which the facts and the proof are consistent the two layouts give the same answer.

**F-OSRAA-04** (`s13`; sections 13(1), (2) and (3)): how the definitions sit with the key decision.
Layout A: the key decision does not call the decisions for sections 13(2) and 13(3); the answer of each is the supplied fact of the one above it, and each is its own picture.
Layout B: the key decision calls the decision for section 13(2), which calls the one for section 13(3).
Measured on 2026-12-01 with the renderer of that time, which kept each label on one line: the kit drew a call as one box labelled with the helper's name and every argument, and the first design (a call with seven arguments) drew at 7,509 x 311 px against 2,899 x 311 px for the decoupled design, so Layout A was taken.

**F-OSRAA-07** (`s26`; section 26(5)(a) to (g)).
How to lay out the exception "unless the false material published contains or consists of a false statement of fact that the victim (a) approved, endorsed, promoted, provided a testimonial for or invested in; or (b) is affiliated or associated with, any genuine or purported (c) trade; (d) investment; (e) business; (f) commercial activity; or (g) online location soliciting funding, donations or financial support" (lines 2003 to 2022).
Layout A: eleven leaves in the Act's own layout, with the lead-in words of (a) and (b) in their leaves and the five things as five leaves; this is above the aim of three to nine and is as the statute is built.
Each of the five leaves says that the false statement of fact is about that thing, because in the Act the five things are what the victim is said to have approved or to be associated with.
Layout B: a decision of its own for the exception, called from the key decision (a call box listing seven arguments), or the five things as one leaf.
The Boolean is the same provided each of the five leaves is read as tied to the false statement, as its label says; a leaf read only as "the post mentions a trade" would let a false approval of something not listed meet the exception when the post names a business elsewhere.

**F-OSRAA-15** (`s22`; sections 22(1) to (3)): how the limbs sit with the key decision.
Layout A: the key decision is an OR of three supplied facts and does not call the three limb decisions; each of the four is its own picture, and the answer of a limb decision is the supplied fact of the key decision (as F-OSRAA-04).
Layout B: the key decision calls the three limb decisions; the first batch measured a seven-argument call at 7,509 x 311 px (on 2026-12-01, with each label on one line), and the calls here were not drawn.

**F-OSRAA-20** (`s91`; section 91(6)).
The words "if the victim proves that" begin the list of limbs (a) to (d) once and govern all four.
Layout A: they are one leaf, with the four limbs after it (as F-OSRAA-02).
Layout B: each limb's leaf carries the words, which gives four leaves instead of five.
For every case in which the facts and the proof are consistent the two layouts give the same answer.

**F-OSRAA-23** (`s43`; section 44(2)).
How to lay out section 44(2)(a) and (b).
Layout A: a lead-in input ending "in respect of" and the three items under it as an OR, twice, as the Act lays them out (as F-OSRAA-07); this gives eleven inputs, above the aim of three to nine, and a picture 2,542 x 606 px on the committed page.
Layout B: a decision of its own for section 44(2), called from the key decision, or the three items of each paragraph as one input.
The Boolean is the same.

## Assertions that depend on a reading

Each is marked "Reading-dependent" or "reading taken" in its comment, and gives the answer of Reading A.
Under the other reading the answer on the same facts differs, or turns on a point the text does not state.

| assertion | fork | what the other reading changes |
|---|---|---|
| `osraa-s71-tests.l4`, limb (a) and limb (b) held but not proved | F-OSRAA-01 | the answer turns on who must establish "without reasonable excuse" |
| `osraa-s71-tests.l4`, card s71-6 | F-OSRAA-01 | the same |
| `osraa-s9-tests.l4`, Illustration (b) to section 9(2) | F-OSRAA-26 | the exclusion would apply, and the answer would be no |
| `osraa-s9-tests.l4`, card P1 (also threatening) | F-OSRAA-11 | the exclusion would not apply to material that is also threatening, and the answer would be yes |
| `osraa-s9-tests.l4`, card P2 (combination route) | F-OSRAA-12 and F-OSRAA-26 | the exclusion would not apply on the combination route, and the answer would be yes |
| `osraa-s13-tests.l4`, Illustrations (a) and (c) to section 13(2) | F-OSRAA-27 | a section 13(3) question would be asked of the generated image |
| `osraa-s22-tests.l4`, parent of a victim no longer below 18, and card P6 | F-OSRAA-28 | the age fact would be read at the time of the activity |
| `osraa-s26-tests.l4`, card P10 | F-OSRAA-08 | the answer would be yes |
| `osraa-s43-tests.l4`, card P15 | F-OSRAA-22 | the input about a right-of-reply direction would be false, and the answer would be yes |

## What check.sh prints

The run of 2026-12-01, after the fixes that followed the adversarial review, is a point-in-time record.
`L4` is the dev build at `l4 (the dev build; --version prints dev)` (`l4 --version` prints `dev`).
Every module reads the same on the main build; there are no errors, no failed and no refused assertions.

| module | errors | satisfied | failed | refused | main 98 (errors, satisfied, failed, refused) | newest main, 1.6.112 (errors, satisfied, failed, refused) |
|---|---|---|---|---|---|---|
| `osraa-s71.l4` | 0 | 0 | 0 | 0 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| `osraa-s71-tests.l4` | 0 | 13 | 0 | 0 | 0, 13, 0, 0 | 0, 13, 0, 0 |
| `osraa-s13.l4` | 0 | 0 | 0 | 0 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| `osraa-s13-tests.l4` | 0 | 28 | 0 | 0 | 0, 28, 0, 0 | 0, 28, 0, 0 |
| `osraa-s26.l4` | 0 | 0 | 0 | 0 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| `osraa-s26-tests.l4` | 0 | 26 | 0 | 0 | 0, 26, 0, 0 | 0, 26, 0, 0 |
| `osraa-s9.l4` | 0 | 0 | 0 | 0 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| `osraa-s9-tests.l4` | 0 | 29 | 0 | 0 | 0, 29, 0, 0 | 0, 29, 0, 0 |
| `osraa-s22.l4` | 0 | 0 | 0 | 0 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| `osraa-s22-tests.l4` | 0 | 29 | 0 | 0 | 0, 29, 0, 0 | 0, 29, 0, 0 |
| `osraa-s91.l4` | 0 | 0 | 0 | 0 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| `osraa-s91-tests.l4` | 0 | 11 | 0 | 0 | 0, 11, 0, 0 | 0, 11, 0, 0 |
| `osraa-s43.l4` | 0 | 0 | 0 | 0 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| `osraa-s43-tests.l4` | 0 | 21 | 0 | 0 | 0, 21, 0, 0 | 0, 21, 0, 0 |
| `osraa-s15.l4` | 0 | 0 | 0 | 0 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| `osraa-s15-tests.l4` | 0 | 6 | 0 | 0 | 0, 6, 0, 0 | 0, 6, 0, 0 |
| total, 16 modules | 0 | 163 | 0 | 0 | 0, 163, 0, 0 | 0, 163, 0, 0 |

`check.sh` exited 0 on both runs.
`python3 -I srcrefs.py check --refs` and `--strict` each printed `1070 src: lines, 177 runs, 14 locators, 0 problems` over the sixteen files.
The assertions of the first batch were mutation-checked on a copy in the scratch folder, with two edits made together in each key module (a `NOT` removed or added, and an `OR` and an `AND` exchanged): 5, 15 and 13 assertions then failed in the tests of `s71`, `s13` and `s26` on the dev build, so the tests do read the formulas.
The second batch was mutation-checked one edit at a time on a copy in the scratch folder, each edit a `NOT` removed or an `AND` and `OR` exchanged on one line of a key module's formula: every mutant failed at least one assertion of its tests, 12 of 12 for `s9`, 16 of 16 for `s22`, 6 of 6 for `s91`, 10 of 10 for `s43` and 3 of 3 for `s15`, on the dev build; the unmutated modules had 0 failed.
The copy was deleted afterwards.
The 24 assertions added after the adversarial review were not mutation-checked.
Every leaf of every decision is flipped alone by a pair of assertions, one answering yes and one no, that differ in that leaf only: a script that pairs the assertions of each test module found none unflipped after the last edit.
`check.sh` counts every `.l4` file as a module; the key modules hold no assertion and the test modules hold all 163.

## Target compiler

The target is `main`: build 98 (`1.6.98 (main, 7689b0d, 2026-10-19)`) is the minimum the brief names, and the newest main build in the cache is 1.6.112 (`1.6.112 (main, e4f4bf3, 2026-11-18)`); whether a newer build exists upstream was not checked.
The modules use only `GIVEN`, `GIVETH A BOOLEAN`, `DECIDE ... IF`, `AND`, `OR`, `NOT`, `IMPORT` of the module under test (in the tests), `#ASSERT` and `#ASSERT NOT`.
`l4 run` on each of the ten second-batch modules printed no warning on the dev build and on main build 98; a control file with `AND` and `OR` at one indentation printed `lint/and-or-same-indentation` on the dev build and a warning with no code on build 98, so the check would have shown one.
No `ASSUME`, no `REFUSE`, no section `GIVEN`.
`check.sh` shows the same four counts for every module on build 98 and on build 112; it does not see a different trace outcome, and these modules have no trace.

## Open questions

1. Which Part 3 definitions are in operation in the deposited version, what changed on 29/6/2026, and the number of the commencement notification: not checked (the in-force note drawn up before the encoding, sections 5 and 6).
2. The picture tool lists three decisions for `osraa-s13.l4`, two for `osraa-s9.l4` and four for `osraa-s22.l4`; whether the helper decisions get cards of their own on a page is a question for whoever builds the page.
3. Section 4(2) says a public agency "must not be given a direction or an order under Part 5".
   Section 26 and section 71 do not mention it; the recipient is not an input of `s26`, and for a public agency the first input of `s71` is not met.
   Section 4(2) is not encoded here.
4. Section 73(1) says a duty of confidentiality or privacy imposed by any rule of law, a duty imposed by any contract or rule of professional conduct, and an application for reconsideration or an appeal, are not defences to a charge under section 71.
   No input carries them, so no assertion can show it; the supplier of "the person has a reasonable excuse other than the matters in section 73(3)" is expected not to count them.
5. The matters the Act leaves to regulations (the prescribed connection in section 22, the prescribed manner and form of a report) are inside the supplied facts and are not in the deposit.
6. No lawyer has read the encoding.
   A blind reading of 69 scenario cards and an adversarial review were run on 2026-12-01 by the lead of the job; their files are not in this row, and this folder was revised after them.
7. What a reader makes of the pictures is not tested: the browser check of the page (the kit's `tools/browser-check.mjs`, run from the kit's source at `kit-rc6`; the zip does not carry it) passed on 2026-12-05 at 390 and 1280 pixels, and it tests the page's layout properties only.
8. Section 91: the companion question "May the victim bring civil proceedings against the administrator under section 91(5)?" (the duty in section 91(3), the standing in section 91(5)(a) and (b), and the defence of section 91(7)) is not encoded, and neither are the factors and Illustrations of section 91(4).
9. Section 9: which meaning of "online harassment" applies for a Part other than 4, 5, 6, 11 and 12 is not given by section 3(1); the decision closes the combination route for them (fork F-OSRAA-10).
10. Section 43: the decision takes no input for the recipient of the order, and section 4(2) is not encoded there (open question 3); section 45 (app removal order) has the same shape as section 44 and is not encoded.
11. The matters the Act leaves to regulations for the second batch are inside the supplied facts and are not in the deposit: the prescribed description of persons and the prescribed requirements in section 22(2)(b) and (3)(b), and the prescribed manner, form and particulars of an online harm notice in section 91(2)(b).

## Whole-Act coverage

The table is the coverage list drawn up before the encoding (112 rows: 111 sections and the Schedule), with the eight encoded keys marked `encoded`, section 73 marked as read by `s71`, sections 4, 44 and 89 marked as read by `s22`, `s43` and `s91`, and the five other proposed keys `deferred: key provision considered, not in the first eight`.
Every other row keeps the key-provision list's disposition and reason, except that the reasons of rows 84 and 86 name `s14` and `s16` as considered, not in the first eight, and that rows 3, 4 and 71 were reworded after the adversarial review.

| ref | part | heading | deposit line | words | disposition | reason |
|---|---|---|---|---|---|---|
| 1 | Part 1 Preliminary | Short title and commencement | 284 | 53 | inert | short title; the Act starts on a date the Minister appoints by Gazette notification (see INFORCE.md) |
| 2 | Part 1 Preliminary | Purposes of Act | 291 | 82 | inert | purposes of the Act: redress, online safety, deterrence, accountability |
| 3 | Part 1 Preliminary | General interpretation | 305 | 2501 | encoded in key s9 | section 3(1) "online harassment" (two meanings, lines 556 to 562) is an input of the key s9 decision and is quoted on the page; its definitions of administrator, communicate, publish, online harmful activity and relevant material are used inside the inputs of the key decisions |
| 4 | Part 1 Preliminary | Application of Act | 818 | 128 | encoded in key s22 | section 4(1) (a public agency may not make a report under s22(1) or (3), but may on a person's behalf) is the input `the person is a public agency` in the decisions for s22(1) and s22(3) of `osraa-s22.l4`; section 4(2) (a public agency "must not be given a direction or an order under Part 5 or a direction under Part 7") and section 4(3) (a public agency "may not commence any claim in civil proceedings under Part 10, 11 or 12, and shall not be liable in any proceedings under any of those Parts") are not encoded |
| 5 | Part 2 Administration of Act | Appointment of Commissioner, Deputy Commissioners and Assistant Commissioners of Online Safety | 848 | 327 | deferred | Minister appoints the Commissioner, Deputy Commissioners and Assistant Commissioners; the Commissioner's functions; administrative |
| 6 | Part 2 Administration of Act | Authorised officers | 911 | 284 | deferred | Commissioner appoints authorised officers (public officer, statutory body staff, trained individual) and may revoke; administrative |
| 7 | Part 2 Administration of Act | Consultation | 958 | 29 | deferred | Commissioner may consult any person; one power, no test |
| 8 | Part 2 Administration of Act | Advisory guidelines | 964 | 175 | deferred | Commissioner may issue written advisory guidelines; one power, no test |
| 9 | Part 3 Online harmful activities | Online harassment | 1007 | 503 | encoded | key provision, encoded in `osraa-s9.l4`: section 9(1), (2) and (4) with the two meanings of section 3(1) as the key decision, and section 9(3) (who else may be a victim) as a second decision beside it |
| 10 | Part 3 Online harmful activities | Doxxing | 1083 | 131 | deferred | doxxing: publication of identity information that a reasonable person would conclude was likely intended to cause harassment, alarm, distress or humiliation; two limbs, smaller than the key set |
| 11 | Part 3 Online harmful activities | Non‑consensual disclosure of private information | 1113 | 198 | deferred | non-consensual disclosure of private information: publication without consent AND likely harm, with an exception for information perceived in public; three leaves, held in reserve |
| 12 | Part 3 Online harmful activities | Online stalking | 1145 | 595 | deferred | online stalking: course of online conduct involving acts associated with stalking AND likely harm; the course-of-conduct rule in s12(4) is a good second diagram, held in reserve |
| 13 | Part 3 Online harmful activities | Intimate image abuse | 1257 | 494 | encoded | key provision, encoded in `osraa-s13.l4`: section 13(1) as the key decision, and section 13(2) and (3) as two decisions beside it |
| 14 | Part 3 Online harmful activities | Image‑based child abuse | 1346 | 463 | deferred: key provision considered, not in the first eight | s14: image-based child abuse: four kinds of material, the definition of a child abuse image (below 16, or appears or implied to be), and the art/science/education/medicine exception |
| 15 | Part 3 Online harmful activities | Online impersonation | 1431 | 135 | encoded | key provision, encoded in `osraa-s15.l4`: section 15 and its Explanation |
| 16 | Part 3 Online harmful activities | Inauthentic material abuse | 1457 | 387 | deferred: key provision considered, not in the first eight | s16: inauthentic material abuse: digitally altered or generated material that is a false or misleading depiction AND realistic enough AND likely harm because false or misleading; a prominent label can defeat the realism limb |
| 17 | Part 3 Online harmful activities | Publication of false material | 1515 | 152 | deferred | publication of false material: a false statement of fact about the victim AND likely harm; two leaves, used as a helper by key s26 |
| 18 | Part 3 Online harmful activities | Publication of statement harmful to reputation | 1542 | 163 | deferred | publication of statement harmful to reputation: reputational harm AND any additional harm; two leaves, used as a helper by key s26 |
| 19 | Part 3 Online harmful activities | Online instigation of disproportionate harm | 1572 | 882 | deferred: key provision considered, not in the first eight | s19: online instigation of disproportionate harm: three requirements, an OR for the person responded to, and four political exclusions |
| 20 | Part 3 Online harmful activities | Incitement of enmity | 1742 | 270 | deferred: key provision considered, not in the first eight | s20: incitement of enmity: reasonable-person test against any group in Singapore, with exclusions for private or domestic communication and for communication meant for the parties only |
| 21 | Part 3 Online harmful activities | Incitement of violence | 1792 | 57 | deferred | incitement of violence: a single reasonable-person condition (incites or is likely to incite unlawful force or violence against any group in Singapore); too small to draw alone |
| 22 | Part 4 Reports | Eligibility to make report | 1811 | 299 | encoded | key provision, encoded in `osraa-s22.l4`: section 22(1) to (3) as an OR of three limbs, each its own decision; section 4(1) sits in the limbs for 22(1) and 22(3); section 22(4) is inside the victim input; sections 23 and 24 are not part of it |
| 23 | Part 4 Reports | Report of online harmful activity | 1866 | 121 | deferred | how a report is made: prescribed requirements, form and manner set by the Commissioner, particulars the Commissioner requires |
| 24 | Part 4 Reports | Assessment and investigation of report, etc. | 1887 | 239 | deferred | Commissioner assesses a report and may suspend, discontinue or refuse in listed circumstances; a list of reasons with no combined test |
| 25 | Part 4 Reports | Trivial, frivolous or vexatious reports | 1933 | 199 | deferred | dismissal of trivial, frivolous or vexatious reports and a bar on future reports for up to 3 years; final, no reconsideration or appeal; held in reserve |
| 26 | Part 5 Powers to give directions and orders; Div 1 General matters | Part 5 direction — general | 1969 | 453 | encoded | key provision, encoded in `osraa-s26.l4`: section 26(1), (2), (5) and (6); section 26(3), (4) and section 27 are not encoded |
| 27 | Part 5 Powers to give directions and orders; Div 1 General matters | Part 5 direction — relevant factors | 2044 | 142 | deferred | nine factors the Commissioner may take into account in deciding whether and what direction to give; a factor list with no combined test |
| 28 | Part 5 Powers to give directions and orders; Div 1 General matters | Part 5 direction — given to whom | 2077 | 219 | deferred | table of which Part 5 direction may be given to which recipient (communicator, administrator, online service provider, prescribed provider); a table, no logic |
| 29 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Stop communication direction — content | 2154 | 149 | deferred | content of a stop communication direction: remove or stop storing material, suspend a location, similar material |
| 30 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Stop communication (class of material) direction — content | 2181 | 243 | deferred | content of a stop communication (class of material) direction: class identified by specific identifiers, may reach later material |
| 31 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Restraining direction — content | 2224 | 119 | deferred | content of a restraining direction: refrain for a period or indefinitely from similar communication, activity or administration |
| 32 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Access disabling direction — content | 2248 | 237 | deferred | content of an access disabling direction: online service provider disables access by end-users in Singapore; extra limbs for prescribed providers, up to 2 years |
| 33 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Access disabling (class of material) direction — content | 2283 | 221 | deferred | content of an access disabling (class of material) direction: class identified by specific identifiers |
| 34 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Right‑of‑reply (user) direction — content | 2323 | 300 | deferred | content of a right-of-reply (user) direction: reply notice in a specified form and manner; may only be given for s17, s18 and s19 activities |
| 35 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Right‑of‑reply (online service) direction — content | 2374 | 259 | deferred | content of a right-of-reply (online service) direction: reply notice to end-users who access the material; may only be given for s17, s18 and s19 activities |
| 36 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Reply notices must be easily perceived | 2418 | 428 | deferred | standard for an easily perceived reply notice: four features (conspicuous; easy to read and not easy to miss; placed near the material; no further access needed to understand it) and a regulations deeming rule |
| 37 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Labelling direction — content | 2484 | 132 | deferred | content of a labelling direction: a label at the location for up to 18 months |
| 38 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Account restriction (administrator) direction — content | 2513 | 150 | deferred | content of an account restriction (administrator) direction: disallow or restrict a relevant Singapore account; later accounts up to 2 years |
| 39 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Account restriction (online service) direction — content | 2547 | 281 | deferred | content of an account restriction (online service) direction: restrict interaction with or disable an account; later accounts up to 2 years |
| 40 | Part 5 Powers to give directions and orders; Div 2 Part 5 directions | Engagement reduction direction — content | 2607 | 258 | deferred | content of an engagement reduction direction: reduce engagement with a class of material for up to 3 months |
| 41 | Part 5 Powers to give directions and orders; Div 3 Other matters relating to directions | Part 5 directions — general supplementary provisions | 2654 | 331 | deferred | general supplementary provisions for directions: given individually or as a class, no hearing needed, must state it is an offence not to comply, duration of compliance |
| 42 | Part 5 Powers to give directions and orders; Div 3 Other matters relating to directions | Part 5 direction — self‑initiated cancellation or substitution | 2716 | 80 | deferred | Commissioner may cancel, vary or substitute a Part 5 direction on own initiative; notice of cancellation |
| 43 | Part 5 Powers to give directions and orders; Div 4 Orders following non‑compliance | Order following non‑compliance | 2734 | 135 | encoded | key provision, encoded in `osraa-s43.l4`: sections 43(1) and 44(1) and (2); section 43(2) and (3) are not encoded |
| 44 | Part 5 Powers to give directions and orders; Div 4 Orders following non‑compliance | Access blocking order — content | 2759 | 172 | encoded in key s43 | content of an access blocking order and the relevant-location test in s44(2): section 44(1) and (2) are inputs of the key s43 decision in `osraa-s43.l4` |
| 45 | Part 5 Powers to give directions and orders; Div 4 Orders following non‑compliance | App removal order — content | 2800 | 128 | deferred | content of an app removal order and the relevant-app test in s45(2); same shape as s44, not drawn separately |
| 46 | Part 5 Powers to give directions and orders; Div 4 Orders following non‑compliance | Order following non‑compliance — general supplementary provisions | 2821 | 306 | deferred | general supplementary provisions for orders following non-compliance: binding, no hearing needed, must state it is an offence not to comply |
| 47 | Part 5 Powers to give directions and orders; Div 4 Orders following non‑compliance | Order following non‑compliance — self‑initiated cancellation or substitution | 2879 | 77 | deferred | Commissioner may cancel, vary or substitute an order following non-compliance on own initiative |
| 48 | Part 6 Information and end‑user identity matters | Retention of records | 2905 | 146 | deferred | Commissioner may require an online service provider to retain records for one year; offence for non-compliance |
| 49 | Part 6 Information and end‑user identity matters | Power to require information and documents | 2929 | 547 | deferred | power to require any person to provide information or documents by written notice; offence provisions; investigative power |
| 50 | Part 6 Information and end‑user identity matters | Written notice may be given to persons outside Singapore, etc. | 3025 | 82 | deferred | written notice under s49 may be given to individuals and entities inside or outside Singapore |
| 51 | Part 6 Information and end‑user identity matters | Power to examine and secure attendance | 3041 | 279 | deferred | power to order attendance, examine orally and require documents when investigating a report or a suspected offence |
| 52 | Part 6 Information and end‑user identity matters | End‑user identity information collection notice | 3090 | 328 | deferred | notice to a prescribed online service provider to collect end-user identity information when the Commissioner reasonably suspects harmful activity; offence for non-compliance; one trigger condition |
| 53 | Part 6 Information and end‑user identity matters | Disclosure of end‑user identity information or contact details | 3140 | 360 | deferred | disclosure of end-user identity information to an applicant: applicant class, reasonable suspicion, prescribed purpose, form and fee; a good second diagram, held in reserve |
| 54 | Part 6 Information and end‑user identity matters | Preservation of secrecy | 3204 | 200 | deferred | preservation of secrecy: a specified person may disclose only in listed circumstances; offence |
| 55 | Part 6 Information and end‑user identity matters | Disclosure of information | 3246 | 337 | deferred | Commissioner's disclosure of information: seven alternative purposes, plus a rule for minors and anonymised publication; an OR list |
| 56 | Part 7 Reconsideration and appeals | Part 5 direction — eligibility to apply for reconsideration | 3304 | 235 | deferred | who may apply for reconsideration of a Part 5 direction decision: six classes of person in an OR list |
| 57 | Part 7 Reconsideration and appeals | Order following non‑compliance — eligibility to apply for reconsideration | 3341 | 82 | deferred | who may apply for reconsideration of an order following non-compliance: two classes of person |
| 58 | Part 7 Reconsideration and appeals | Application for reconsideration of Commissioner’s decision, Part 5 direction or order following non‑compliance | 3356 | 179 | deferred | how to apply for reconsideration: prescribed period, form, reasons; no suspension unless the Commissioner decides |
| 59 | Part 7 Reconsideration and appeals | Reconsideration of Commissioner’s decision, Part 5 direction or order following non‑compliance | 3391 | 338 | deferred | Commissioner's reconsideration: affirm, revoke, vary or substitute; may dismiss trivial, frivolous or not-in-good-faith applications |
| 60 | Part 7 Reconsideration and appeals | Online Safety Appeal Panel and Online Safety Appeal Committees | 3448 | 187 | deferred | establishes the Online Safety Appeal Panel; the Chairperson constitutes Appeal Committees of 3 or more members; administrative |
| 61 | Part 7 Reconsideration and appeals | Part 5 direction — eligibility to appeal | 3484 | 332 | deferred | who may appeal against a reconsidered decision on a Part 5 direction: six classes of person in an OR list, plus a second-appeal rule |
| 62 | Part 7 Reconsideration and appeals | Order following non‑compliance — eligibility to appeal | 3536 | 98 | deferred | who may appeal against a reconsidered decision on an order following non-compliance: two classes of person |
| 63 | Part 7 Reconsideration and appeals | Appeal against Commissioner’s reconsidered decision, etc. | 3553 | 218 | deferred | making an appeal: prescribed period and form, no suspension unless the Chairperson decides, no further appeal |
| 64 | Part 7 Reconsideration and appeals | Determination of appeal against Commissioner’s reconsidered decision, etc. | 3593 | 617 | deferred | determination of an appeal: Chairperson constitutes an Appeal Committee unless the appeal is out of form, trivial, frivolous or not in good faith; the Committee may remit, affirm, revoke, vary or substitute; it may not give or vary an order following non-compliance |
| 65 | Part 7 Reconsideration and appeals | Powers of Appeal Committees | 3711 | 144 | deferred | powers of Appeal Committees: request information and documents, ask the Commissioner to use investigative powers, regulate own procedure |
| 66 | Part 7 Reconsideration and appeals | Allowances | 3737 | 18 | deferred | allowances for members of an Appeal Committee |
| 67 | Part 7 Reconsideration and appeals | Validity of act or proceeding | 3742 | 123 | deferred | validity of an act or proceeding of an Appeal Committee is not affected by defects or vacancies |
| 68 | Part 8 Offences and enforcement | Notice to attend court | 3769 | 305 | deferred | notice to attend court in lieu of summons; criminal procedure steps |
| 69 | Part 8 Offences and enforcement | Offence of providing false information, etc. | 3810 | 410 | deferred | offence of giving false or misleading information to the Commissioner or Appeal bodies: four limbs and a materiality exception; penalties; held in reserve |
| 70 | Part 8 Offences and enforcement | Publicity regarding non‑compliance with directions, etc. | 3880 | 118 | deferred | Commissioner may publish a statement of non-compliance on the official website; absolute privilege |
| 71 | Part 8 Offences and enforcement | Offences of non‑compliance with directions | 3897 | 163 | encoded | key provision, encoded in `osraa-s71.l4`: section 71(1) and the defences of section 73(1) and (3); section 71(2) (penalties) is not encoded |
| 72 | Part 8 Offences and enforcement | Offences of non‑compliance with orders | 3926 | 195 | deferred | offences of failing to comply with an access blocking order or app removal order; same shape as s71 with fixed penalties |
| 73 | Part 8 Offences and enforcement | Defences | 3963 | 247 | encoded in key s71 | section 73(1) (not defences) is recorded in `osraa-s71.l4` as a comment and has no input; section 73(3) (the accused proves) is two leaves of the key s71 picture; section 73(2) (sections 49(5) and 52(3)) is not encoded |
| 74 | Part 8 Offences and enforcement | Offences by corporations | 4000 | 486 | deferred | offences by corporations: state of mind, officer liability; procedural |
| 75 | Part 8 Offences and enforcement | Offences by unincorporated associations or partnerships | 4090 | 549 | deferred | offences by unincorporated associations and partnerships: state of mind, officer liability; procedural |
| 76 | Part 8 Offences and enforcement | Online harmful activity remedial initiative | 4195 | 117 | deferred | Public Prosecutor may consider remedial action; Commissioner may specify, assess and certify remedial action |
| 77 | Part 8 Offences and enforcement | Composition of offences | 4220 | 97 | deferred | composition of offences: a sum up to one half of the maximum fine; payment into the Consolidated Fund |
| 78 | Part 8 Offences and enforcement | Jurisdiction of courts | 4235 | 72 | deferred | offences committed outside Singapore are dealt with as if within; District Court and Magistrate's Court jurisdiction |
| 79 | Part 9 General and miscellaneous | Service of documents | 4254 | 229 | deferred | power to make regulations on service of documents |
| 80 | Part 9 General and miscellaneous | Immunity | 4301 | 255 | deferred | immunity from civil and criminal liability for acts done in good faith and with reasonable care to comply with a direction, order or notice |
| 81 | Part 9 General and miscellaneous | General exemption for Parts 1 to 9 | 4332 | 60 | deferred | Minister may exempt activities from Parts 1 to 9 by order in the Gazette; power, no test |
| 82 | Part 9 General and miscellaneous | Regulations for Parts 1 to 9 | 4346 | 169 | deferred | power to make regulations for Parts 1 to 9 |
| 83 | Part 10 Online harmful activities — torts | Tort of intimate image abuse | 4380 | 141 | deferred | tort of intimate image abuse: communicating intimate image abuse, with three defences; builds on key s13 |
| 84 | Part 10 Online harmful activities — torts | Tort of image‑based child abuse | 4412 | 145 | deferred | tort of image-based child abuse: victim below 16 when depicted, with two defences; builds on s14 (considered, not in the first eight) |
| 85 | Part 10 Online harmful activities — torts | Tort of online impersonation | 4444 | 111 | deferred | tort of online impersonation: likely to cause harm, with two defences; builds on key s15 |
| 86 | Part 10 Online harmful activities — torts | Tort of inauthentic material abuse | 4464 | 130 | deferred | tort of inauthentic material abuse: knew or had reasonable grounds to believe, with two defences; builds on s16 (considered, not in the first eight) |
| 87 | Part 10 Online harmful activities — torts | Tort of online instigation of disproportionate harm | 4493 | 1061 | deferred | tort of online instigation of disproportionate harm: the s19 elements plus causation, foreseeability and reasonableness defences; long and nested, held in reserve |
| 88 | Part 10 Online harmful activities — torts | Tort of incitement of violence | 4701 | 88 | deferred | tort of incitement of violence: each member of the targeted group is a victim; one defence of reasonable conduct |
| 89 | Part 11 Administrators — duties and torts | Application of this Part | 4718 | 156 | encoded in key s91 | application of Part 11: eight online harmful activities, excluding any whose Part 3 definition has not been brought into operation; one input of the key s91 decision, with the exclusion's wording inside it; also the helper for s90, considered, not in the first eight |
| 90 | Part 11 Administrators — duties and torts | Tort of facilitating or permitting applicable online harmful activity | 4750 | 482 | deferred: key provision considered, not in the first eight | s90: administrator who facilitates or permits an applicable online harmful activity: manner AND intention-or-knowledge, with a reasonable-conduct defence |
| 91 | Part 11 Administrators — duties and torts | Tort of failing to respond reasonably to online harm notice | 4822 | 717 | encoded | key provision, encoded in `osraa-s91.l4`: the presumption in section 91(6), with section 89(1) and section 91(5) as one input each; section 91(3) (the duty), 91(4) (factors and Illustrations), 91(5) (the claim) and 91(7) (the non-receipt defence) are not encoded |
| 92 | Part 11 Administrators — duties and torts | Tort of sending frivolous or false online harm notices to administrators | 4942 | 61 | deferred | administrator's claim against the sender of a frivolous notice or one false in a material way and known to be false |
| 93 | Part 12 Online service providers — duties and torts | Application of this Part | 4955 | 156 | deferred | application of Part 12: the same eight activities as s89; helper |
| 94 | Part 12 Online service providers — duties and torts | Tort of failing to respond reasonably to online harm notice | 4986 | 893 | deferred | online service provider's duty on an online harm notice; parallel to s91 with prescribed periods for prescribed providers; not drawn separately |
| 95 | Part 12 Online service providers — duties and torts | Tort of sending frivolous or false online harm notices to online service providers | 5128 | 65 | deferred | online service provider's claim against the sender of a frivolous or materially false notice |
| 96 | Part 13 Damages and remedies | Damages in proceedings under Part 10, 11 or 12 | 5143 | 332 | deferred | damages: what is just and equitable, with maximum and minimum amounts set by regulations |
| 97 | Part 13 Damages and remedies | Damages for incitement of violence | 5190 | 178 | deferred | damages for incitement of violence awarded to members of the group; allocation by Rules of Court |
| 98 | Part 13 Damages and remedies | Enhanced damages under Part 10 or section 90 | 5217 | 346 | deferred | enhanced damages: reasonable written request AND failure without reasonable excuse to address within a reasonable time; the court may award; held in reserve |
| 99 | Part 13 Damages and remedies | Reliefs and remedies against respondents in proceedings under Part 10, 11 or 12 | 5273 | 600 | deferred | reliefs and remedies the court may grant against respondents; a list of orders |
| 100 | Part 13 Damages and remedies | Orders against third parties in proceedings under Part 10, 11 or 12 | 5378 | 306 | deferred | orders against third parties (likely communicator, administrator, online service provider) when material is likely to continue; a list of orders |
| 101 | Part 14 Jurisdictional, procedural and miscellaneous matters | Tort treated as taking place in Singapore | 5439 | 85 | deferred | a tort is treated as taking place in Singapore if any element was initiated there, is perceived there, or caused damage there; an OR of three, small |
| 102 | Part 14 Jurisdictional, procedural and miscellaneous matters | Limits to exclusion of liability | 5455 | 228 | deferred | contract terms inconsistent with Part 11 or 12 are void unless fair and reasonable; also ousts s26(1) of the Electronic Transactions Act 2010 for Part 12 and 13 liability |
| 103 | Part 14 Jurisdictional, procedural and miscellaneous matters | Regulations for Parts 10 to 14 | 5487 | 92 | deferred | power to make regulations for Parts 10 to 14 |
| 104 | Part 14 Jurisdictional, procedural and miscellaneous matters | Rules of Court | 5506 | 492 | deferred | Rules of Court power for civil proceedings under the Act (pre-action discovery and others) |
| 105 | Part 14 Jurisdictional, procedural and miscellaneous matters | Family Justice Rules | 5585 | 111 | deferred | Family Justice Rules power for civil proceedings under the Act |
| 106 | Part 14 Jurisdictional, procedural and miscellaneous matters | Commencement of proceedings in Family Court | 5606 | 369 | deferred | Part 10 proceedings may start in a Family Court with permission when related family proceedings are pending; transfer between courts; procedural |
| 107 | Part 15 Amendments to other Acts | Amendment of Defamation Act 1957 | 5670 | 368 | out-of-scope | amends the Defamation Act 1957 (new section 18A, enhanced damages when a defendant fails to publish a reply statement); amendment of another Act |
| 108 | Part 15 Amendments to other Acts | Amendment of Private Security Industry Act 2007 | 5739 | 115 | out-of-scope | amends section 17C of the Private Security Industry Act 2007 (wording of the harassment limbs); amendment of another Act |
| 109 | Part 15 Amendments to other Acts | Amendment of Protection from Harassment Act 2014 | 5759 | 73 | out-of-scope | gives effect to the Schedule (amendments to the Protection from Harassment Act 2014) and a 2-year saving and transitional order power; amendment of another Act |
| 110 | Part 15 Amendments to other Acts | Related amendment to Family Justice Act 2014 | 5770 | 227 | out-of-scope | amends the Family Justice Act 2014 (appeals from a Family Court; Family Court jurisdiction over Part 10 claims); amendment of another Act |
| 111 | Part 15 Amendments to other Acts | Related amendment to Info-communications Media Development Authority Act 2016 | 5817 | 133 | out-of-scope | amends section 5(1) of the Info-communications Media Development Authority Act 2016 (functions relating to online safety); amendment of another Act |
| The Schedule | Schedule | Amendments to Protection from Harassment Act 2014 | 5843 | 3116 | out-of-scope | 25 paragraphs amending the Protection from Harassment Act 2014 (new definitions including administrator, new orders against administrators, wording changes); amendments to another Act, not drawn |

