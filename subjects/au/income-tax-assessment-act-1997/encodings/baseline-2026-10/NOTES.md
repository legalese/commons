# Income Tax Assessment Act 1997 — baseline encoding

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `itaa-business.l4` | `itaa-business-law.l4` | 7 |
| `itaa-business-formulas.l4` | `itaa-business-formulas-law.l4` | 3 |
| `itaa-cgt.l4` | `itaa-cgt-law.l4` | 8 |
| `itaa-cgt-formulas.l4` | `itaa-cgt-formulas-law.l4` | 3 |
| `itaa-cgt-indexation.l4` | `itaa-cgt-indexation-law.l4` | 3 |
| `itaa-income.l4` | `itaa-income-law.l4` | 13 |
| `itaa-income-formulas.l4` | `itaa-income-formulas-law.l4` | 6 |
| `itaa-super.l4` | `itaa-super-law.l4` | 9 |
| `itaa-super-formulas.l4` | `itaa-super-formulas-law.l4` | 12 |

- **The 64 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 189 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` was not run: only an unstable `l4` (`l4-unstable-20261012-708c40f`) was installed, not a main release. (5) The `§` groups are as they were.

## Method

**Baseline.** Written straight from the deposited text with the `writing-l4-rules` skill, from the seat of the individual to whom the law is applied, with the design defaults ruled on 2026-10-18.
There is no REFUSE in it.
It was checked with the stable `l4` of VS Code extension 1.6.98.
No pipeline, no coverage table, no independent test pass, no human gate.
**Not for public use as advice.**

Every question is a function named as the taxpayer would ask it (`What is my taxable income`, `How much income tax do I owe`, `Is the gain on my home disregarded`), exported with `@export` and a `@desc` on every input, so it can be deployed to Legalese Cloud.

This baseline replaces the first-pass encoding `naive-2026-10`. It covers everything that encoding covered and keeps its hand-checked values where they still hold. Two values changed: c048's tax is now computed from the Rates Act rather than taken from the scenario, and d071 is now answered through indexation as well as the discount.

## Edition

- **The Act:** Compilation No. 267, compilation date 27 August 2026, including amendments up to Act No. 79, 2026 (register id C2026C00400, 12 volumes), as deposited at `../../registers/source-bundle/C2004A05138.txt`.
- **The rates:** Income Tax Rates Act 1986, Compilation No. 66, compilation date 1 July 2026, including amendments up to Act No. 50, 2026 (register id C2026C00300), as deposited at `../../../income-tax-rates-act-1986/registers/source-bundle/C2004A03348.txt`. Used for s 3 (the $18,200 tax-free threshold), Schedule 7 Part I (the resident tables) and ss 23(2) and 23AA (the company rate). The rates are restated in `itaa-income.l4` with their citations, rather than imported, so that this encoding stands alone.
- **The rates for 2023-24 (dated arm, REQ-0056, 22 October 2026):** Income Tax Rates Act 1986, Compilation No. 62, compilation date 1 April 2024, including amendments up to Act No. 3, 2024 (register id C2024C00132), the compilation in force at the end of the 2023-24 year of income, as deposited at `../../../income-tax-rates-act-1986/registers/source-bundle/C2004A03348.2024-04-01.txt`. Its Schedule 7 Part I table "for the 2020-21, 2021-22, 2022-23 or 2023-24 year of income" (19% to $45,000, 32.5% to $120,000, 37% to $180,000, then 45%) is restated in `itaa-income.l4` for 2023-24 only. The 1997 Act is deposited only as at 2026. For 2023-24 its Low Income tax offset is read from that text, because s 61-110 applies "for the 2020-21 income year or a later income year". That reading assumes ss 61-110 and 61-115 read the same in 2023-24; the 2023-24 compilation of the 1997 Act is not deposited.
- **Not used:** the Income Tax Assessment (1997 Act) Regulations 2021. None of the provisions encoded here takes a number from them. The indexed caps (ss 291-20, 292-85, 294-35) are published by the Commissioner and are not in the deposit, so `itaa-super.l4` takes them as inputs; since 24 October 2026 `itaa-super-formulas.l4` works them out under s 960-285 from the AWOTE and CPI index numbers, which are inputs.
- **The formulas (24 October 2026):** every formula image of the compilation, transcribed and checked against its image in `../../registers/source-bundle/C2004A05138.formulas.md` ("Further entries, recovered 2026-10-24"). Where the image and the Register's alt text differ, the image governs.

## Checks

On 23 December 2026, after the split, with `l4-unstable-20261012-708c40f` (`l4 run` on every file; no error or warning in any; `check.sh` not run): `itaa-cases-business-formulas.l4` 9 of 9, `itaa-cases-business.l4` 12 of 12, `itaa-cases-cgt-formulas.l4` 13 of 13, `itaa-cases-cgt-indexation.l4` 27 of 27, `itaa-cases-cgt.l4` 19 of 19, `itaa-cases-income-formulas.l4` 24 of 24, `itaa-cases-income.l4` 30 of 30, `itaa-cases-super-formulas.l4` 39 of 39, `itaa-cases-super.l4` 16 of 16: **189 of 189 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Nine modules and nine case files: 189 assertions written, 189 satisfied, 0 errors, 0 warnings in every file (104 before the four formula modules of 24 October 2026; 77 before the indexation module of 22 October 2026; 70 before the 2023-24 arm of the same day).

| Module | Case file | Assertions |
|---|---|---|
| `itaa-income.l4` | `itaa-cases-income.l4` | 30 |
| `itaa-business.l4` | `itaa-cases-business.l4` | 12 |
| `itaa-cgt.l4` | `itaa-cases-cgt.l4` | 19 |
| `itaa-cgt-indexation.l4` (imports `itaa-cgt.l4`) | `itaa-cases-cgt-indexation.l4` | 27 |
| `itaa-super.l4` | `itaa-cases-super.l4` | 16 |
| `itaa-income-formulas.l4` (imports `itaa-income.l4`) | `itaa-cases-income-formulas.l4` | 24 |
| `itaa-super-formulas.l4` (imports `itaa-super.l4`) | `itaa-cases-super-formulas.l4` | 39 |
| `itaa-cgt-formulas.l4` (imports `itaa-cgt.l4`) | `itaa-cases-cgt-formulas.l4` | 13 |
| `itaa-business-formulas.l4` | `itaa-cases-business-formulas.l4` | 9 |

The case files are generated by `gen_income-tax-assessment-act-1997_baseline.py` in the session scratchpad. Every expected value was written by hand from the text.

### The formula modules (24 October 2026)

The Federal Register prints the Act's formulas as equation images, and the text deposit lost them. They are now transcribed in the sidecar. Four modules beside the existing ones compute from them what this encoding took as a supplied number or left out. No existing module or expected value changed. Each new module calls the existing rules rather than restating them.

| Was supplied or left out | Now computed by | From |
|---|---|---|
| `net labour income`, an input to `What working Australians tax offset do I get` | `itaa-income-formulas.l4`: `What is my net labour income`, `What working Australians tax offset do I get from my labour income` | s 61-155(2) |
| The small business income tax offset (not encoded) | `What small business income tax offset do I get`, `How much income tax do I owe with the small business offset` | ss 328-355, 328-357, 328-360 |
| The tax-free part of a genuine redundancy payment (not encoded) | `What is my tax-free redundancy limit`, `How much of my redundancy payment is tax-free` | s 83-170(3); ss 960-270, 960-275(1A), 960-280(4) |
| `concessional contributions cap`, `general transfer balance cap` and `indexed general cap for that year`, inputs to `What is my non-concessional cap` and `What is my transfer balance cap` | `itaa-super-formulas.l4`: `What is the concessional contributions cap`, `What is the general transfer balance cap`, `What is my non-concessional cap from the index numbers` | ss 291-20(2), 294-35(3), 960-285 |
| Proportional indexation (not encoded), and so `transfer balance cap`, an input to `What is my excess transfer balance` | `What is my unused cap percentage`, `What is my transfer balance cap for a later year`, `What is my excess transfer balance in a later year` | s 294-40(2), (3) |
| The defined benefit income cap; Division 296 (neither encoded) | `What is my defined benefit income cap`; `What is the large superannuation balance threshold`, `What is the very large superannuation balance threshold`, `What are my taxable superannuation earnings`, `What is my very large balance earnings component` | s 303-4(1); ss 296-30 to 296-45, 960-285 |
| The partial main residence exemption (not encoded) | `itaa-cgt-formulas.l4`: `What gain do I make on a home that was my main residence for part of the time` | s 118-185(2) |
| The discount percentage of a part-time foreign or temporary resident (the individual was "taken to be neither") | `What is my discount percentage as a part-time foreign or temporary resident`, `What is my net capital gain as a part-time foreign or temporary resident` | s 115-115(2), (3) |
| Decline in value and the small business pool (not encoded) | `itaa-business-formulas.l4`: `What is the decline in value by the diminishing value method`, `What is the decline in value by the prime cost method`, `What can I deduct for my small business pool` | ss 40-70, 40-72, 40-75, 328-190(1) |

These stay inputs:

- **Index numbers.** The AWOTE and CPI figures (ss 960-280(1), (4), 960-285(7)) are published by the Australian Statistician; none is deposited.
- **Amounts worked out from facts.** Total superannuation earnings (s 296-55), net small business income (s 328-365), and labour amounts and deductions (s 61-155(2)) are asked as facts.

Where a case falls outside a formula module, it answers an asserted `not covered` value. Examples: an income year with no deposited rates; the small business offset of someone under 18 (s 328-375); s 115-115(4) to (6); a dwelling that was the main residence throughout, or never.

The cases use the Act's own Examples where it has them: s 118-185 gives $1,000 and s 40-75 gives $978. Otherwise the figures are hand-worked and hypothetical, and the index numbers are assumed and labelled so.

`itaa-cgt.l4`'s `What is my capital gain` still takes a supplied indexation factor; `itaa-cgt-indexation.l4` (22 October 2026) already works it out from the s 960-275 formulas.

## Seat

**The taxpayer: an individual Australian resident.** The question is "How much income tax must I pay, and what is exempt or offset?" The Act is written in the second person ("Your assessable income ... includes", "You can deduct"), so the seat is its own.

The 2026-10-18 defaults, and where this encoding departs from them:

- **The Act alone, with the instruments that set its numbers.** The Income Tax Rates Act 1986 is brought in for the threshold, the resident rates and the company rate. The Regulations set none of the numbers used. Indexed caps are published figures that are not in the deposit, so they are inputs. The CGT indexation factor is now worked out under s 960-275(1B), (1C) and (5) in `itaa-cgt-indexation.l4`; only the CPI index numbers it is worked out from (s 960-280(1), published by the Australian Statistician, and for the lives' 2031 to 2050 quarters not yet published) are inputs. `itaa-cgt.l4`'s `What is my capital gain` still takes a supplied factor, and stays.
- **The actors the text names.** These are you, your spouse, your employer, the company, the Commissioner, and the beneficiary.
- **Judgments handed to others are answered conditionally.** The Commissioner's power to allow a longer period (s 292-102(1)(g)) is an input. So is the Commissioner's longer period under s 118-150 (that one is not modelled; see the comment).
- **The Act's definitions are worked out from facts:**
  - discount capital gain, discount percentage;
  - death benefits dependant;
  - the start-up conditions;
  - the base rate entity (Rates Act);
  - taxable income;
  - tax loss.

  Borrowed or factual terms are asked as facts: ordinary income, aggregated turnover, early stage innovation company, net value, total superannuation balance.
- **One case.** One taxpayer's income year, one asset, one contribution or one benefit.
- **The Act's own terms, each glossed.** Each term is given a plain gloss in a comment beside the quoted words.
- **Departure: the company questions.** Two events are about Jarrah Legal Technologies Pty Ltd, the company Daniel founded: d04a (its rate and its losses) and d049 (its R&D offset). The company is the taxpayer, and no individual is. These questions are asked from the founder's seat ("What rate does my company pay?", "What R&D offset does my company get?"). The facts are the ones the founder would state.
- **Departure: d093.** The CGT-on-death question is the deceased's own liability. It is phrased "Does my death make a capital gain", which the executor answers.

## The lives

Each event below is asserted on that life's facts. Where the scenario does not give a figure, the assertion uses a labelled hypothetical.

| Event | Question asked of this Act | Answer in this encoding |
|---|---|---|
| chloe c045 | Tax on $27,500 for 2023-24 | Taxable income $27,500; basic liability $1,767 (Rates Act Compilation No. 62); Low Income offset $700; income tax owed **$1,067**, not the scenario's nil (finding 9) |
| chloe c048 | Tax on $71,500 for 2024-25 | $12,238 before offsets; no Low Income offset; $12,238 owed |
| chloe c057 | Spouse contribution offset | $540 on $3,000 if Liam's income is $30,000 (hypothetical); nil at $40,000 |
| chloe c072, daniel d04b | Start-up ESS interests | Concession applies at a 10% discount (hypothetical); nothing assessable; fails at 20% or for a company incorporated 12 years |
| chloe c080 | CGT on Byford | Disregarded only with the s 118-150 choice |
| chloe c083 | Self-education fee | Deductible if it is connected to her current income; not deductible for a new career |
| chloe c085 | ESS buy-out; discount after deferral | Shares taken to cost market value (s 83A-30); cost base indexed element by element, the factor worked out from the CPI numbers (`itaa-cgt-indexation.l4`; figures assumed: $50,000 x 1.486 = $74,300, gain $325,700 on $400,000); discount 0% |
| chloe c087, c096; daniel d093 | Super to a surviving spouse | A dependant, so nothing assessable |
| chloe c092; daniel d083 | Pension after 60 | Nothing assessable (s 301-10); transfer balance cap $1.6m for 2017-18, indexed later (input) |
| chloe c094 | Downsizer, $300,000 each | $300,000 each |
| chloe c098; jake k098 | Super to adult children | Not dependants; taxable component assessable, at no more than 15% |
| daniel d049 | Small company R&D offset | 43.5% at a 25% company rate; refundable |
| daniel d04a | Company rate; loss carry-forward | 25% as a base rate entity; may choose to deduct nil of a loss |
| daniel d055 | CGT on the East Perth apartment | Disregarded |
| daniel d071 | CGT on the Jarrah share sale; Div 152 | Cost base indexed element by element, the third element left out, the factor worked out from the CPI numbers (`itaa-cgt-indexation.l4`; figures assumed: cost base $104,437.50, gain $23,895,562.50 on $24,000,000); not a discount gain; discount 0%; basic condition (c) fails at $40m |
| daniel d072 | $2,000,000 gift to a private ancillary fund | Deductible, limited by s 26-55 |
| daniel d093 | Testamentary gift; residue to the trust | Gift not deductible, but its gain is disregarded (s 118-60); residue: no gain |
| daniel d081 | Early stage investor offset | 20%, capped at $200,000; the $50,000 limit does not apply to a sophisticated investor |
| jake k043 | Sole trader's first return, $31,000 (2028-29) | Assessable; $1,792 basic; $1,092 owed, or $842 if Subdiv 61-E applies that year |
| jake k089 | $100,000 non-concessional | Within a cap of 4 × the concessional cap ($100,000 at the $25,000 base) |

## Why this scope

The Act runs to 12 volumes, about 100,000 lines of deposited text. This baseline keeps to what the individual taxpayer meets in these lives and to the definitions those answers need:

- taxable income and the tax owed, with the resident rates;
- deductions and gifts;
- tax losses;
- the two individual offsets;
- the ESS upfront regime;
- the CGT provisions a home seller, a founder selling shares and an estate meet;
- the superannuation provisions for contributions, pensions and death benefits;
- R&D and the early stage investor offset, only as far as Daniel's events need.

**Left out:**

- **Capital gains machinery:**
  - Subdiv 112-E (the deemed sale and reacquisition on 1 July 2027 of assets held on 30 June 2027);
  - cost base rules (Divs 110, 112) and Subdiv 960-M indexation factors;
  - loss ordering;
  - the foreign and temporary resident discount rules;
  - partial main residence exemptions and the absence rule;
  - the rest of Div 152.
- **Employee shares and investment:** Subdiv 83A-C deferral and Subdiv 130-D; Subdiv 360-B.
- **Gifts:** Subdiv 30-DB (spreading a gift deduction); gifts of property.
- **R&D:** Div 355 beyond the rate.
- **Superannuation:**
  - the non-concessional bring-forward;
  - transfer balance credits and debits in detail;
  - untaxed elements;
  - income streams to dependants under 60.
- **Everything outside these lives:** depreciation, trading stock, primary production, partnerships and trusts, consolidation, international tax, FBT interactions.
- **Other Acts:** the Medicare levy and HELP repayments.

## What the Act turns out to say

### 1. Individuals lose the 50% CGT discount on 1 July 2027, and indexation of the cost base comes back

Section 115-100(aa) gives an individual 50% only for a gain "from a *CGT event happening before 1 July 2027". After that date, only s 115-102 (a new residential dwelling) keeps 50%. Otherwise, para (f) gives "0% if none of the above paragraphs applies".

In its place, s 110-36(1A) indexes the cost base of an individual's or a trust's asset for a CGT event on or after 1 July 2027. The asset must have been held 12 months (s 114-10). A gain worked out with indexation is not a discount capital gain at all (s 115-20).

Daniel's Jarrah shares (d071, held from 2031) and Chloe's ESS shares (c085, from 2034) are both sold on 30 June 2050. On this compilation, each gain is proceeds less an indexed cost base, with no discount. d071 expects `cgt_discount: 0.5`; that is wrong on this text. Asserted.

### 2. The deposited Rates Act cannot answer Chloe's first return (superseded 22 October 2026 by finding 9)

The Rates Act compilation of 1 July 2026 has resident tables only for 2024-25 onward. Chloe's 2023-24 return (c045) therefore has no rate in the deposit, and the encoding answers NOTHING.

(Inference, not asserted: if the 2024-25 table applied, $27,500 would give $1,488 less the $700 offset, $788, not the scenario's nil.) Asserted as NOTHING.

### 3. Chloe's 2024-25 tax is $12,238, not $12,842

Under the 2024-25 table:

- $26,800 at 16% is $4,288.
- $26,500 at 30% is $7,950.
- The total is $12,238.

Her $71,500 is above the $66,667 ceiling of the Low Income offset, so she gets no offset. The scenario's $12,842 matches nothing in the text. Asserted.

### 4. Byford is exempt only by choice

The land contract was signed about 17 months before the family moved in. Section 118-110 needs the dwelling to be the main residence "throughout your *ownership period", so on its own it fails. Section 118-150 lets the owner choose to treat the dwelling as the main residence from acquisition, for up to 4 years, if they moved in as soon as practicable and stayed at least 3 months. c080's nil holds only with that choice. The East Perth apartment (d055) was lived in from purchase and is exempt outright. Asserted.

### 5. A testamentary gift earns no deduction, but its capital gain is disregarded

Section 30-15(2): "A testamentary gift or contribution is not deductible under this section." Section 118-60(1) still disregards the gain on a testamentary gift "that would have been deductible under section 30-15 if it had not been a testamentary gift". Without that, event K3 (s 104-215) would tax the transfer to an exempt entity.

The residue passing to the testamentary trust is disregarded under s 128-10 (d093). Daniel's lifetime gift of $2,000,000 to the private ancillary fund (d072) is deductible in full, subject to the s 26-55 limit. Asserted.

### 6. Start-up ESS shares: no tax on the discount, and the later gain runs from market value

When the s 83A-33 conditions hold, the discount drops out of assessable income entirely. The conditions are:

- unlisted;
- under 10 years incorporated;
- turnover of no more than $50 million;
- a discount of no more than 15%;
- an Australian-resident employer;
- the s 83A-45 conditions.

Section 83A-30(1) then treats the share as acquired for its market value, so the later capital gain (c085) is measured from that value. This does not apply to a start-up right (s 83A-30(2)).

Outside the start-up rules, s 83A-35 takes off at most $1,000, and only if the income test total is no more than $180,000. Asserted.

### 7. Superannuation death benefits: tax-free to a spouse, taxed to adult children

A lump sum paid to a death benefits dependant is not assessable (s 302-60). A dependant is a spouse or former spouse, a child under 18, an interdependent person, or a dependant (s 302-195). This covers Sue (c087), Chloe (c096) and Priya (d093).

Adult children who were not dependent are not dependants: Oliver and Ella (c098) and Ruby (k098). Their taxable component is assessable (s 302-145(1)), with an offset holding the rate to 15% on the element taxed in the fund. Asserted.

### 8. Smaller things

- **Low Income tax offset:** $700 up to $37,500, phasing out to nil at $66,667. Asserted.
- **Working Australians tax offset (Subdiv 61-E):** inserted by Act No. 49, 2026. The year it first applies is set in that Act, not in the compilation, so it is a fact here. If it applies to Jake's 2028-29 year it takes $250 off ($842 owed instead of $1,092). Asserted both ways.
- **Company losses:** a company may choose to deduct nil (s 36-17(2)). An individual must deduct the loss against the excess (s 36-15(2)). Asserted.
- **R&D:** under $20 million turnover, the rate is the company rate plus 18.5 points, and the offset is refundable. At 25% that is 43.5% (d049). Asserted.
- **Early stage investors:** 20%, capped at $200,000 with carry-forwards. A retail investor paying more than $50,000 in the year gets nothing; a sophisticated investor is outside that limit (d081). Asserted.
- **Div 152:** the $6,000,000 maximum net asset value test is far exceeded at a $40,000,000 sale (d071; using the sale price as the net value is an inference). Asserted.
- **Downsizer:** age 55 or over, the home held 10 years, the contribution made within 90 days (or longer if allowed), at most $300,000 each and no more than the proceeds (c094). Asserted.
- **Benefits at 60 or over:** "not assessable income and is not *exempt income" (s 301-10), covering c092 and d083. Asserted.
- **Non-concessional cap:** 4 times the concessional cap, and nil once the total super balance reaches the general transfer balance cap. Jake's $100,000 (k089) fits a cap of at least $25,000. Asserted.

### 9. Chloe's 2023-24 income tax is $1,067, not nil (c045)

Rates Act Compilation No. 62, in force for 2023-24, taxes a full-year resident at 19% on taxable income above the $18,200 threshold, up to $45,000. On $27,500 the basic income tax liability is 9,300 x 19% = $1,767. The Low Income tax offset is the full $700 at that income (s 61-115 item 1: taxable income not over $37,500). The working Australians offset (Subdiv 61-E, inserted in 2026) does not apply to 2023-24. So `How much income tax do I owe` 2023 gives $1,067.

The scenario expects nil tax on the 2023-24 return. That is wrong on the law then in force: the offset of $700 does not cover $1,767. The Medicare levy of $150 (Medicare Levy Act baseline, REQ-0024) and any HELP repayment are on top. The audit's unchecked recollection of $1,767 and $1,067 matches the deposited text. This is for the scenario's author. Asserted.

### 10. The indexation factor, worked out: each amount from its own quarter, the third element never

The s 960-275 formulas are images, and the text deposit dropped them ("... is:" and nothing). They are now transcribed from the authorised Word rendering of the same compilation in `../../registers/source-bundle/C2004A05138.formulas.md`. For indexation under s 110-36(1A), each is a fraction:

- (1B): the index number for the quarter in which the CGT event happens, over the index number for the quarter in which the expenditure is incurred;
- (1C): the same over the quarter in which the amount is paid, for an amount paid to the company on a share after it was acquired (a call on a partly-paid share).

The factor is worked to 3 decimal places, rounding up from a fourth decimal of 5 (s 960-275(5)), and an amount is not indexed if its factor is 1 or less (s 960-270(2)). The third element (costs of ownership) is never indexed (ss 114-1(1), 960-275(4)). So `itaa-cgt.l4`'s simplification, one factor on the whole cost base, overstates the cost base when there are costs of ownership or later expenditure. On the assumed d071 figures it gives $168,187.50 where the element-by-element rule gives $104,437.50. `itaa-cgt-indexation.l4` works the cost base out element by element and stands beside it. Asserted.

Two readings are recorded here:

- **(1B)'s exception.** (1B) applies "except the first element of the cost base of an asset covered by subsection (3)". Read alone, that would take a share's whole first element out of (1B). The section's own Example indexes the price a buyer pays for shares "under subsection 960-275(1B)" and only the later call under the share rule. The encoding follows the Example: a share's purchase price is under (1B), and only amounts paid to the company after acquisition are under (1C).
- **Expenditure before 1 July 2027.** Neither life reaches it: Daniel's shares were acquired in 2031 and Chloe's in 2034, so Subdiv 112-E does not apply. Such an amount answers `not covered`, as does an amount said to be paid to the company on or before the day of acquisition.

The lives give no cost base, proceeds or CPI figures (the CPI for 2031 to 2050 is not yet published), so the d071 and c085 cases use assumed figures, stated as such in the case file.

### 11. Division 296: the very large balance component has no "greater than nil" condition

Section 296-40(1)(b) gives taxable superannuation earnings only if "the amount of your *total superannuation earnings for the year is greater than nil". Section 296-45(1) gives the very large superannuation balance earnings component on the balance condition alone. Read literally, a year of negative earnings with a balance above $10,000,000 gives a negative component: on -$100,000 at 16.67%, -$16,670. The encoding follows the words and asserts it. How the Imposition Act treats a negative component is not in the deposit.

### 12. The Act does not round the indexed redundancy amounts

Section 83-170(3) indexes the $6,783 base amount and the $3,392 service amount annually (ss 960-270, 960-275(1A)), from the November AWOTE figures (s 960-280(4)). The Act rounds only the factor (s 960-275(5)); it gives no rounding for the indexed amount. The amounts the Commissioner publishes are whole dollars. The encoding applies no rounding, so on real AWOTE figures its amounts may differ from the published ones by cents. Asserted on assumed figures.

### 13. Jake's 2028-29 tax leaves out the small business income tax offset (k043)

`itaa-cases-income.l4` asserts $1,092 owed for k043, or $842 with the working Australians offset. Those values are right for the offsets that file covers, and they stay. But Jake is a sole trader with turnover far below the $5 million of s 328-357, so s 328-355 entitles him to the small business income tax offset.

Read his whole $31,000 as net small business income and as taxable income. Then s 328-360(1) gives 16% x (31,000 / 31,000) x $1,792 = $286.72, and he owes **$805.28**, or $555.28 if Subdivision 61-E applies. Asserted in `itaa-cases-income-formulas.l4`. This is for the scenario's author: the life should say whether the $31,000 is his net business income after deductions.

### 14. A part-time foreign or temporary resident keeps a discount after 1 July 2027

Section 115-100(aa) ends an individual's 50% for CGT events on or after 1 July 2027. Paragraph (c), "the percentage resulting from section 115-115 if section 115-105 or 115-110 applies to the gain", has no such date. So an individual who was a foreign or temporary resident for part of the discount testing period still gets the s 115-115 percentage after that date (up to 50% for the days resident). One resident throughout gets 0%, unless s 115-102 applies.

`itaa-cgt.l4`'s `What is my discount percentage` takes the individual to be neither, so it does not show this. `itaa-cgt-formulas.l4` computes the percentage with no date condition, as the text reads. Whether that is intended is a question for the drafter.

## What would need doing before this is worth anything

- **CGT after 1 July 2027:**
  - encode Subdiv 112-E and the deferred gain;
  - the Subdiv 960-M indexation factor from CPI and indexing by element: done (REQ-0057, `itaa-cgt-indexation.l4`); the cost base modifications (ss 114-15, 114-20, Div 112) and a CPI rebasing (s 960-280(3)) are not;
  - supply the lives' real cost bases, proceeds and published CPI numbers when the scenarios state them.

  Then correct d071 and c085 in the scenarios.
- **Rates for 2023-24:** done (REQ-0056), from Rates Act Compilation No. 62. Earlier years need their own compilations, of the Rates Act and of this Act (the low and middle income tax offset ran to 2021-22).
- **Subdiv 61-E:** read the application provision of Act No. 49, 2026.
- **Indexed caps:** now worked out from the AWOTE and CPI index numbers (`itaa-super-formulas.l4`, 24 October 2026). Deposit those published index numbers, with sources, so that they need not be inputs.
- **Formulas not yet encoded.** All are in the sidecar:
  - the ETP segments and cap (ss 82-150, 82-155, 82-160) and the unused long service leave periods (ss 83-95, 83-105, 83-115);
  - the special values for capped defined benefit income streams (ss 294-135, 294-145), s 303-4(2), and the disability and death benefit elements (ss 307-145, 307-150, 307-290);
  - the dependant (invalid and carer) offset (s 61-20(2)), s 152-125, s 118-190 and the s 328-225 adjustment;
  - averaging for primary producers (Division 392) and special professionals (Division 405);
  - the company, trust, consolidation, franking and international formulas outside this encoding's seat.
- **The rest of Div 152, Subdiv 83A-C and Subdiv 30-DB.** The last of these spreads Daniel's $2,000,000 deduction.
- **Other Acts:** the Medicare levy (Medicare Levy Act 1986) and HELP repayments (Higher Education Support Act 2003), for c045 and c048.
- **Wider sources:** no ATO ruling, regulation or case law was retrieved.

