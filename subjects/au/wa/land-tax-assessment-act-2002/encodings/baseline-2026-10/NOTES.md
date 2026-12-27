# Land Tax Assessment Act 2002 (WA) — baseline encoding

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `lta-landtax.l4` | `lta-landtax-law.l4` | 26 |
| `lta-qa.l4` | `lta-qa-law.l4` | 34 |

- **The 60 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 258 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

## Method

**Baseline.** Written straight from the deposited text with the `writing-l4-rules` skill, from the seat of the individual the law is applied to. It follows the design defaults ruled on 2026-10-18. It uses no REFUSE. It was checked with the stable `l4` from VS Code extension 1.6.98.

There was no pipeline, no coverage table, no independent test pass and no human gate. Not for public use as advice.

There was no earlier encoding of this Act to replace.

Every question is exported for Legalese Cloud with `@export` and `@desc`.

Files:

- `lta-landtax.l4`: the module. It covers when the tax is fixed, who is liable, the private residence exemption and its relatives (building, moving, care, death, a disabled relative), taxable value, the Land Tax Act 2002 rate scale, aggregation, and the owner's deadlines.
- `lta-cases-landtax.l4`: the worked cases, built by the scratchpad generator `gen_wa_land-tax-assessment-act-2002_baseline.py`.

Two conventions run through the module:

- A financial year is named by the calendar year in which it ends, so 2029/30 is 2030.
- A day is written as the number YYYYMMDD.

## Edition

- **The Act.** The compilation of the Land Tax Assessment Act 2002 (No. 52 of 2002) deposited at `../../registers/source-bundle/mrdoc_49123.txt` (legislation.wa.gov.au mrdoc 49123, retrieved 2026-09-07). The deposit gives no compilation number or date. It includes the Land Tax Assessment Amendment (Build-to-Rent) Act 2026 (No. 6 of 2026).
- **The rates.** The Land Tax Act 2002 (No. 51 of 2002) is deposited at `subjects/au/wa/land-tax-act-2002/registers/source-bundle/mrdoc_28122.txt` (mrdoc 28122, retrieved 2026-09-07). Its compilation table ends with the Land Tax Amendment Act 2015 (No. 24 of 2015). The encoding brings in s 5 Table 11, "Land tax rates for 2015/16 and subsequent financial years", as a data table.
- **Not deposited.** The regulations that set the "prescribed percentage" for the capped value (Glossary clause 6(4)) are not deposited, so that percentage is an input.

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `lta-cases-landtax.l4` 70 of 70, `lta-qa-cases.l4` 188 of 188: **258 of 258 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

One case file: **70 assertions satisfied**, 0 errors, 0 warnings, with the stable `l4` (VS Code extension 1.6.98). `l4 run lta-landtax.l4` reports "Checking succeeded" with no diagnostics.

As a control, a copy with two expected values altered (21550 changed to 21551) was run. The runner reported both failures.

## Seat

**The home owner, and the owner of other land.** This is the individual whose land is assessed. The life events ask the question from that seat: "Do I pay land tax on my home?"

The Commissioner assesses, grants, revokes and reassesses. Those powers appear only as what they mean for the owner:

- whether the owner is liable;
- whether the land is exempt;
- what the owner pays;
- by when the owner must pay, report or appeal.

How each 2026-10-18 default was applied:

- **The Act alone, with the instruments that set its numbers.** Followed. The Land Tax Act 2002 sets the rates and is deposited, so its Table 11 is brought in. The capped-value regulations are not deposited, so their percentage is an input.
- **The actors the text names.** Followed: the owner, joint owners, the vendor and purchaser (s 8(3)), the executor or administrator (s 23), the Commissioner and the Minister (s 20).
- **A judgment handed to someone else is answered conditionally.** Followed. The Valuer-General's unimproved value is a fact the owner states. Whether several lots form one integrated home (Glossary clause 2(4)) is the Commissioner's judgment. It is not modelled, because one case is one lot.
- **The Act's definitions worked out; borrowed terms asked as facts.** Followed.
  - Worked out from facts: private residential property, the taxing moment (s 7(1)), the s 21 owner categories, the construction years from the commencement and completion dates, taxable value, and aggregated taxable value.
  - Asked as facts: primary residence ("sole or principal place of residence"), spouse and de facto relationship, the Social Security Act qualifications in ss 26A and 26B, war widow status (Veterans' Entitlements Act), and unimproved value (Valuation of Land Act 1978).
- **One case is the text's natural unit.** Followed. For an exemption, one lot at the taxing date. For the amount, one assessment: all of one person's own land, or all of one set of joint owners' land (s 12(3)).
- **The Act's own terms, each with a plain gloss.** Followed. Comments quote the statutory words.
- **Operative sections in; machinery out.** Followed. Left out: regulations (s 46), transitional provisions (s 47 and Schedule 1), and the Taxation Administration Act 2003 machinery.

**Departures:**

- Dates are YYYYMMDD numbers and years are numbers, so that the tests are simple comparisons.
- `On which day after the notice is my land tax due` returns 0 for a reassessment. That value means "see the notice" (s 6(2) defers to the Taxation Administration Act 2003). It does not mean "due at once".

## The lives

| Event | Decision asked | Answer in the encoding |
|---|---|---|
| Chloe **c055** (2029-07-15), handover of the new Byford house | `Is my land exempt while my new home is built`, `Is my land exempt under the two year building exemption`, `Is my land exempt under the one year building exemption`, `Is my home exempt as my primary residence`, `How much land tax must I pay` | The land is exempt for 2028/29 and 2029/30 under **s 24A** (and s 24 for 2029/30). The house is exempt under s 21 from 2030/31, as spouses living there at 30 June 2030. Even without an exemption, a lot at an assumed $250,000 pays nil. |
| Daniel **d055** (2038-05-20), apartment sold, Nedlands house bought | `Am I liable for the land tax on this land`, `Is my other home exempt while I move`, `Is my home exempt as my primary residence` | Not liable for Nedlands for 2037/38: the vendor owned it at 30 June 2037. From possession, liable but exempt under s 21. If both homes are owned at 30 June 2038, the one not lived in is exempt under **s 27** only if the first-acquired home is sold and handed over in 2038/39 and was not let. |
| Daniel **d084** (2064-01-15), "land tax: none on the home" | `Is my home exempt as my primary residence`, `How much land tax must I pay` | Wholly exempt for 2063/64 under s 21(1)(b) (spouses, at 30 June 2063). Nil to pay. Had it been let, the assumed $2,500,000 would cost $21,550. |

## Why this scope

The scope is what the three events ask, plus what any home owner meets on the way:

- when the tax is fixed and who is liable;
- the private residence exemption and its neighbours that an ordinary owner meets in a lifetime: building, moving, going into care, dying, a disabled relative at home;
- how the tax is worked out on other land (taxable value, the rate table, aggregation, joint land);
- the owner's deadlines and penalties.

Left out, because no owner in the lives meets them:

- the subdivision rules;
- non-strata home units;
- refurbishment and second-home construction (ss 25, 25A, 27A);
- the 2020–2023 construction stimulus (ss 28F–28K), whose commencement window closed on 30 June 2023;
- executor exemptions for a life tenant or future owner (ss 22, 23A);
- the inner city rebate;
- primary production;
- institutional, charitable, park and build-to-rent land;
- the earlier rate tables.

## What the Act turns out to say

1. **Chloe's land tax exemption during the build is s 24A, not s 21.** The life cites s 21. But s 21 tests use "at midnight on 30 June in the financial year before the assessment year", and on 30 June 2028 and 30 June 2029 there was no house to live in.
   - s 24A covers the 2 assessment years 2028/29 and 2029/30. The building contract (taken as made in February 2028) was in an earlier year, part of the construction was carried out in 2028/29, and completion was in 2029/30.
   - The land was owned at 30 June 2028 (settled 15 May 2028).
   - s 24 also covers 2029/30.
   - s 21 takes over from 2030/31.

   Asserted.
2. **Had the land settled after 30 June 2028, s 24A would fail.** The land must be owned at midnight on 30 June before the first year. s 24 would still cover 2029/30. A handover slipping to March 2031 moves the 2 years to 2029/30 and 2030/31, and leaves 2028/29 exposed. Asserted.
3. **Below $300,000 there is no land tax at all.** Table 11 charges nil on a taxable value "not exceeding" $300,000, and a flat $300 up to $420,000. A Byford lot at an assumed $250,000 pays nothing with or without an exemption. Asserted.
4. **The tax is fixed by who owned the land at midnight on 30 June (s 7(1)).** A contract does not shift it. Possession does: s 8(3) keeps the vendor liable "until the purchaser obtains possession". Daniel owes nothing on Nedlands for 2037/38. The seller of the apartment stays liable for 2038/39 if the buyer had not taken possession by 30 June 2038. Asserted.
5. **Moving house across 30 June needs s 27, and s 27 has conditions:**
   - the second home was acquired in the previous financial year;
   - the first-acquired home is sold *and* possession delivered during the assessment year;
   - no income was earned from the home not lived in while both were owned.

   Letting the old apartment, or failing to sell it by 30 June 2039, loses the exemption. The owner must tell the Commissioner when the handover happens (s 27(3)). Asserted.
6. **For spouses, one living there is enough.** The same holds for de facto partners of at least 2 years, whether or not they still live together (s 21(1)(b), (c)). Other co-owners need every owner who does not live there to be on the title only as a lender-required guarantor (s 21(2)). Property held in trust, and property owned by a company, are outside s 21 altogether. Asserted.
7. **Co-owners who are not partners: partial exemption (INFERENCE).** Where a co-owner neither lives there nor is a guarantor, s 21(2) denies the whole exemption. The encoding infers from s 12(2)(b) and s 18 that the interest of the owners who live there stays exempt. So a half share owned by a sibling living elsewhere leaves 50% exempt. Asserted.
8. **A house "ordinarily used for holiday accommodation" is not a private residence.** So it is not private residential property, whoever lives in it at the taxing date. Asserted.
9. **Aggregation raises the tax (s 11(1)).** A $650,000 rental and a $400,000 block held by one person are taxed on $1,050,000: **$2,200**. Taxed separately they would cost $875 + $300. An exempt home drops out of the aggregate. Jointly owned land is a separate assessment (s 12(3)). Every joint owner can be made to pay the whole of it (s 7(4)). Asserted.
10. **Taxable value is the lesser of the unimproved value and the capped value (Glossary clause 6).** The capped value is a "prescribed percentage" of last year's taxable value. The regulations that prescribe it are not deposited, so the 110% in the cases is illustrative. A lot created by subdivision in the previous year loses the cap. Asserted.
11. **The estate gets one more year, and only one (s 23).** That is the assessment year after the financial year of death, and only if no rent or income is derived before it ends. Asserted.
12. **Deadlines the owner meets:**
    - tax due on the 49th day after an original assessment notice (s 6(1));
    - errors in the notice reported by its due date, or within 21 days if it gives none, with a maximum fine of $5,000 (s 9A);
    - 60 days to appeal to the Minister against a refused or revoked s 20 exemption, and the tax is still payable meanwhile (s 20(4), (5));
    - a required report of a change affecting an exemption due no later than 30 September in the following financial year (s 20A(4)).

    Asserted.
13. **War widows and widowers get $10,000 off.** s 40 exempts "the first $10 000 of the value of the land on which land tax would otherwise be payable". Asserted.

## What would need doing before this is worth anything

- Deposit the regulations that prescribe the capped-value percentage, and bring them in.
- Check the s 21 partial-exemption inference (finding 7) and the joint-owner reading of ss 24 and 24A ("owned by an individual") against RevenueWA practice or a decision.
- Model several lots used as one home (Glossary clause 2(4)–(5)) and the partial use of a home for business (s 18(2)–(3), s 20(1)(a)).
- Add ss 22, 23A, 25, 25A, 27A and the subdivision rules if a life meets them.
- Add the Taxation Administration Act 2003 machinery (objections, interest, penalty tax) as its own encoding.
- Run the Legalese Studio stages this baseline skipped: Resolve, Refine and Test, an independent test pass, and the human gates.

## Q&A layer (seat and situations as parameters)

Added on 6 November 2026, following the design of the Graffiti Vandalism Act 2016 layer (its D2, D4 and D8). The
layer is `lta-qa.l4`, which imports `prelude` and `lta-landtax.l4`; its cases are `lta-qa-cases.l4`. Nothing in
`lta-landtax.l4` or `lta-cases-landtax.l4` was changed. The layer builds the baseline's records (`My position at the
taxing date`, `My home at the taxing date`, `My new home being built`, `My two homes`, `My home while I am in care`,
`My home after my death`) from plain answers and calls the baseline's functions. Every exported question takes
`my role` first (`@desc Which of these describes you`) and answers `does not arise for you` for a role it is not
about, without reading any other input. No exported question takes a DEONTIC or EVENT input.

**Roles.**

- `I own the land, or the home I live in`: the baseline's seat (26 questions, one for each of the baseline's 26
  exports; the s 23 question is kept as the owner's planning question).
- `I hold land for someone else, as their agent, a trustee, or an executor or administrator`: s 9 makes the agent or
  trustee liable as if owner, within limits, and s 23 gives an executor's estate its exemption (4 questions).
- `I rent or occupy land that someone else owns`: s 43 makes the occupier answer the Commissioner, and s 45 says a
  lease cannot shift the tax as against the Commissioner (4 questions).

The Commissioner, the Minister and the Valuer-General are not seats.

**Situation inputs.** Each is a BOOLEAN. FALSE gives `does not arise for you` without reading anything else.

| Name | Role | Questions that take it |
|---|---|---|
| `I own the land jointly or in common with others` | owner | s 7(4), s 12(3) |
| `I am building, or have built, a new home on the land` | owner | s 24, s 24A, and either |
| `I owned two homes at the taxing date, and am moving from one to the other` | owner | s 27, s 27(3) |
| `I was in full-time care at the taxing date` | owner | s 26B |
| `a disabled person lives on the land as their primary residence` | owner | s 26A |
| `I have been given a land tax assessment notice` | owner, holder | s 6(1), s 9A(2), s 9A fine; the holder's s 9(2) |
| `the Commissioner has refused or revoked an exemption or concession for my land` | owner | s 20(4), s 20(5) |
| `an event has happened that may affect my land's exemption or concession` | owner | s 20A(4)(b) |
| `the owner has died, and I am the executor or administrator of their estate` | holder | s 23 |
| `I have paid land tax I was required to pay for the owner or beneficiary` | holder | s 9(3) |
| `my lease or agreement says I am to pay the land tax, or pay it back to the owner` | occupier | s 45(1), s 45(3) |
| `the Commissioner or an investigator has asked me for information about the land` | occupier | s 43, s 43(2) fine |

Each situation is what the provision ties the rule to: joint ownership (s 7(4), s 12(3)), the construction
(ss 24, 24A), owning both homes at the taxing date (s 27(1)(a)), care at the taxing date (s 26B(3)(a)(ii)), the
disabled person's residence (s 26A(2)(a)), the notice (s 6, s 9A, s 9(2) "after receiving an assessment notice"), the
refusal or revocation (s 20(3)), the event (s 20A), the death (s 23), the payment (s 9(3)), the agreement (s 45) and
the request (s 43). The calendar, liability, s 21, taxable value and rate questions arise for every owner and take
none.

**Decisions.**

- **QA1. Where a situation is a field or input of the baseline's rule, it is passed TRUE within the situation.** This
  covers s 7(4) (`I am a joint owner`), s 27 (`I owned both at the taxing date`), s 26B (`I am in full-time care at
  the taxing date`) and s 26A (`a disabled person uses it as their primary residence`). Within the situation the
  answer equals the baseline's with that input TRUE. Outside it the question does not arise, where the baseline
  answered no.
- **QA2. s 23 is asked from two seats.** The baseline asks it of the owner planning ahead ("after I die"). That
  question is kept, with no situation. The executor's own question calls the same rule, takes the death as its
  situation, and words its inputs from the executor's seat. One case asserts the two agree on the same facts.
- **QA3. s 9(2) is a helper here.** The agent's or trustee's personal liability is the lesser of the taxes and the
  owner's or beneficiary's funds held or controlled after the notice. An executor or administrator is taken to be a
  trustee in whom the legal estate is vested (INFERENCE).
- **QA4. s 45 is answered both ways.** A lease term that puts the tax on the tenant is "wholly void and inoperative as
  against the Commissioner" (s 45(1)), but subsection (3) keeps it valid otherwise. So the tenant is not liable to the
  Commissioner, and is still bound to the owner.
- **QA5. The lots stay a list.** "How much land tax must I pay on my land" takes the baseline's `LIST OF Lot`, since
  one assessment is any number of lots. It is the one question with a record input.
- **QA6. Placeholders.** "Is my lot private residential property" passes fixed ownership fields the baseline's rule
  never reads.

**Not covered for the new roles.** For the holder: s 9(4) and (5) are given as one fixed answer, not projected onto
each owner's duty; ss 22 and 23A (executor exemptions for a beneficiary's right to reside or future ownership) are not
in the baseline and were not added; the separate assessment of trust land (s 11(2), (3)) is not encoded. For the
occupier: whether a particular lease term "affects the incidence" of land tax is taken as given by the situation; the
s 43 request's scope ("required for the purposes of a land tax Act") is not tested.

**Checks.** `lta-qa.l4` runs and `l4 check` succeeds, with 0 errors and 0 warnings. `lta-landtax.l4` and
`lta-cases-landtax.l4` still give 0 errors and 0 warnings, and 70 of 70 assertions. `lta-qa-cases.l4` has **188
assertions, 188 satisfied**:

- 98 worked by hand (84 owner, 10 holder, 4 occupier). Of these, 26 assert the owner's answer equal to the baseline
  export's on the same facts, one for each of the owner's 26 questions; one asserts the executor's s 23 answer equal to
  the owner's.
- 68 ask each question for each role it is not about, with every other input ASSUMEd.
- 22 ask each situation question, for its role, with the situation FALSE and the rest ASSUMEd.

The parameter script (`qa_params.py`, in the session scratchpad) lists all 34 exported questions with their
parameters. It checks that `my role` comes first in each, that each situation input is identical in name, type and
`@desc` wherever it appears (the notice input in the owner's three questions and the holder's one), and that no input
is DEONTIC or EVENT. It also generated the 90 role and situation cases. `Who owns it` is read by the baseline through a
CONSIDER that lists every value, so an ASSUMEd value would fail if read.

