# Rates and Charges (Rebates and Deferments) Act 1992 (WA) — baseline encoding

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `rcrd-qa.l4` | `rcrd-qa-law.l4` | 37 |
| `rcrd-rebates.l4` | `rcrd-rebates-law.l4` | 27 |

- **The 64 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 307 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

## Method

**Baseline.** Written straight from the deposited text with the `writing-l4-rules` skill, from the seat of the individual the law is applied to. It follows the design defaults ruled on 2026-10-18. It uses no REFUSE. It was checked with the stable `l4` from VS Code extension 1.6.98.

There was no pipeline, no coverage table, no independent test pass and no human gate. Not for public use as advice.

There was no earlier encoding of this Act to replace.

Every question is exported for Legalese Cloud with `@export` and `@desc`.

Files:

- `rcrd-rebates.l4`: the module. It covers who is an eligible pensioner or eligible senior, whether the home counts and the entitlement must be registered, arrears, the rebate and its prescribed limits, the deadline for the rebated amount, deferment, and when deferred charges become payable.
- `rcrd-cases-rebates.l4`: the worked cases, built by the scratchpad generator `gen_wa_rates-and-charges-rebates-and-deferments-act-1992_baseline.py`.

Conventions: a rating year runs 1 July to 30 June and is named by the calendar year in which it ends (2073/74 is 2074). A day is the number YYYYMMDD. A share of land is a fraction.

## Edition

- **The Act.** The compilation of the Rates and Charges (Rebates and Deferments) Act 1992 (No. 31 of 1992) deposited at `../../registers/source-bundle/mrdoc_47938.txt` (legislation.wa.gov.au mrdoc 47938, retrieved 2026-09-07). The latest amendment noted in the deposit is No. 42 of 2024 s 58 (s 29A).
- **The Regulations.** The Rates and Charges (Rebates and Deferments) Regulations 1992, version 04-h0-02 (currency from 13 Jun 2018), deposited at `subjects/au/wa/rates-and-charges-rebates-and-deferments-regulations-1992/registers/source-bundle/mrdoc_40959.txt` (mrdoc 40959, retrieved 2026-10-20). They hold only r 1 (citation), r 3 (seniors' limits) and r 4 (pensioners' limits). The plan listed them as not deposited; they now are, and their limits are used, not asked.
- **The equations.** The equations in s 40(5), (6) and (7) are images in the original and did not survive conversion into the `.txt`. They are transcribed by hand from the authorised Word rendering of the same document (mrdoc 47938, fetched 2026-10-21) in `../../registers/source-bundle/mrdoc_47938.formulas.md`, and encoded from there (see finding 10).
- The charges used in the cases (council rates of $1,800, a levy of $90, a water supply charge of $250) are **illustrative**.

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `rcrd-cases-rebates.l4` 43 of 43, `rcrd-qa-cases.l4` 264 of 264: **307 of 307 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

One case file: **43 assertions satisfied**, 0 errors, 0 warnings (re-run 2026-10-21 after encoding the recovered s 40(5)–(7) equations), with the stable `l4` (VS Code extension 1.6.98). `l4 run rcrd-rebates.l4` reports "Checking succeeded" with no diagnostics.

As a control, a copy with two expected values altered (360 to 361, 1050 to 1051) was run. The runner reported both failures.

## Seat

**The pensioner or senior ratepayer.** The life asks "is he eligible for the rates rebate?". The Act's benefits go to the "eligible person" whose entitlement to the land is registered (ss 27(2), 40(1)).

The administrative authority (the council or the Water Corporation) registers, allows the rebate, permits or declines deferment and recovers deferred charges. The Minister may extend time. Those powers appear only as what they mean for the ratepayer.

How each 2026-10-18 default was applied:

- **The Act alone, with the instruments that set its numbers or dates.** Followed. The Regulations, which set the limits, are deposited and brought in.
- **The actors the text names.** Followed: the eligible pensioner and eligible senior, their spouse or de facto partner, co-owners, a dependant, the administrative authority, the Water Corporation, the Minister.
- **A judgment handed to someone else is answered conditionally.** Followed. These are inputs: the Minister's extension for exceptional circumstances (s 40(3A)), the authority's refusal of deferment because the land would not cover the charges (s 47), an arrears arrangement (s 33(6)), and the extra days the Water Corporation allows.
- **The Act's definitions worked out; borrowed terms asked as facts.** Followed. Worked out: eligible pensioner, eligible senior, land belonging to a person, ordinary place of residence while away, rebate, rebated amount, final payment day. Asked as facts: holding each card, the Commonwealth pension means test, the veterans' categories under Commonwealth Acts, the kind of relevant interest.
- **One case is the text's natural unit.** Followed: one person, one home, one prescribed charge, one charged period.
- **The Act's own terms, each with a plain gloss.** Followed. Comments quote the statutory words.
- **Operative sections in; machinery out.** Followed. Left out: purposes, ministerial directions and procedural manuals, delegation, reviews, compensation and reimbursement claims (ss 8–17), and the transitional provisions (ss 18–21, Schedule 1).

**Departures:**

- The relevant interests in ss 29–29C are one choice of interest, not worked out from their facts.
- Only rating years from 1 July 2018 are covered. The Regulations' tables for earlier years are left out; the life's event is in 2073.
- Separation and former joint occupation (s 31) and the surviving partner's registration (s 32A) are not modelled, except where s 44(2)(c) and s 45 use them.

## The lives

| Event | Decision asked | Answer in the encoding |
|---|---|---|
| Jake **k095** (2073-08-30), turns 67: the Disability Support Pension gives way to the Age Pension; the council rates rebate | `Am I an eligible pensioner`, `On which basis should I register`, `Must my entitlement be registered`, `Am I entitled to a rebate or deferment`, `How much is my rebate`, `What is my rebated amount`, `By what day must I pay my rebated rates`, `May I defer payment`, `What happens to the charge` | Yes. Jake holds a pensioner concession card and is within the means test (assumed, since he is paid the pension), so he is an eligible pensioner under s 23(1). He lives in the Cockburn Central strata apartment he owns alone, so his entitlement must be registered. On illustrative 2073/74 rates of $1,800 the rebate is 50%, held to the $750 limit, so he pays $1,050 by 30 June 2074. On a $90 levy it is $45 (no limit), and on a $250 water supply charge it is $108.86 (the limit). As sole owner of a strata lot he may defer instead. If he does not pay in time, the full charge is owed but deferred and not pursued. It falls due on his death, since he has no surviving partner. |

The plan cited only "ss 24-25 (pensioner rebate)" for this event. Jake's eligibility in fact comes from s 23(1). Section 24 needs an eligibility prescribed by regulation, and the deposited Regulations prescribe none. Section 25 only allows a means test to be prescribed, and none is.

## Why this scope

The scope is what the event asks: is a new Age Pensioner entitled to the rebate, and how much is it. It also covers what any pensioner or senior homeowner meets: the seniors' card and the Commonwealth seniors health card, a home shared with a partner or others, a stay in care, arrears, the deadline, deferment, and what happens to deferred charges on sale or death.

The Local Government Act 1995 and Emergency Services Levy baselines ask "am I entitled to a rebate or deferment under this Act?" as a fact. `Am I entitled to a rebate or deferment` answers that question here.

Left out, because no ratepayer in the lives meets them: administration and review machinery, back-dated charges (s 42), incorrect rebates (s 39) and the transitional provisions.

## What the Act turns out to say

1. **There is no age in the Act.** An eligible senior is simply the holder of a seniors' card (s 22), whose conditions are "determined by the chief executive officer of the senior's card department" (s 5). Asserted.
2. **A seniors' card together with a Commonwealth seniors health card makes you a pensioner, not a senior.** Under s 23(4) the holder of both is an eligible pensioner, with the 50% rebate and the right to defer, and no means test in this Act. Asserted.
3. **A pensioner concession card is not enough on its own.** Section 23(1)(c) adds the Commonwealth pension means test, "unless the person is permanently blind". Asserted.
4. **The plan's sections are the wrong ones for Jake.** Section 24 needs an eligibility "of a kind prescribed", and s 25 only lets a means test be prescribed. The deposited Regulations prescribe neither, so Jake's entitlement rests on s 23(1). Asserted for s 23(1).
5. **A person who neither owns nor lives in the home can qualify.** Under s 23(5), a parent, grandparent, brother or sister of a disabled person who lives there qualifies if no owner lives there. Such a person may not defer (s 43(1b)). Asserted.
6. **The home can still count while you are in care.** Under s 30(1) it does if you left through ill-health or frailty, your belongings remain, it is empty, or occupied by a dependant, or occupied rent-free, and nothing else is registered. Letting it at a rent ends this. Asserted.
7. **Arrears block the rebate, but not registration.** Registration happens "even if arrears ... remain payable" (s 32(3)), but no rebate or deferment is allowed while arrears are due (s 33(3)). The exception is a pensioner with an agreed arrears arrangement who keeps to it (s 33(6)–(7)). Seniors have no such exception. Asserted.
8. **The rebate is 50% for pensioners and 25% for seniors, held to the Regulations' limits.** Pensioners: rates $750, water $108.86, sewerage $436.15, drainage $54.99, with no limit on the emergency services levy or the underground electricity charge (r 4(1A), (2)). Seniors: rates $100, water $18.14, sewerage $72.69, drainage $9.17, underground electricity $100 (r 3(2)). Asserted for rates, the levy and water.
9. **No limit is prescribed for a senior's rebate on the emergency services levy.** Section 40(9)(a) caps it only "up to such limit as is prescribed", and r 3(2) prescribes none for the levy. So a senior's levy rebate is an uncapped 25% (inference). Not asserted as an amount.
10. **The rebate is prorated by days registered.** The s 40(5)–(7) equations, recovered from the authorised Word text (`mrdoc_47938.formulas.md`), are R = PC × (DS / CY) for a senior, R = PC × (DP / CY) for a pensioner, and R = (PCS × (DS / CY)) + (PCP × (DP / CY)) for someone who is each for part of the period. They confirm the formula the first version of this baseline had inferred from the glosses. Whether a prescribed limit applies before or after apportionment for shared ownership is not stated; it is applied after (inference). Asserted.
11. **A resident partner's share counts as yours** (s 27(5)). A couple who own their home together get the full 50% on the whole charge. With any other co-owner, the charge and the rebate are apportioned by share and by residential use (s 28), and never above 50% (s 28(3)). Asserted for a half share.
12. **Pay the rebated amount by the end of the rating year**, which is 30 June for rates and the levy (s 40(2)(b)). A Water Corporation charge must be paid by the "final payment day": the 50th day after the notice, extendable by up to 70 more (s 3(1)). Paying in time ends the liability (s 41). Asserted.
13. **A pensioner who misses the day is deferred automatically, not pursued.** The pensioner then owes the full charge without rebate, but the authority "shall not seek to recover" it, and it may be deferred (s 44(1)). A senior has no equivalent and owes the full charge (inference from s 40(2)). Asserted.
14. **Only pensioners may defer, and only sole owners of the fee simple or a strata lot**, or co-owners within s 43(3)–(4), such as a spouse. Retirement village, caravan-park and relocatable-home residents (s 43(1a)) may not, nor may s 23(5) relatives (s 43(1b)). The authority may decline if the land would not cover the charges (s 47). Asserted.
15. **Deferred charges fall due on death, sale or moving out, whichever comes first** (s 44(2)). Two exceptions keep them deferred. On death, they stay deferred while a surviving spouse or de facto partner lives on, even one who is not eligible (s 45(1)). On moving out, they stay deferred if the move was for ill-health or frailty, or a partner or eligible dependant stays (ss 44(2)(c), 45(2)). Meanwhile they are a charge on the land (s 46), and the Limitation Act 2005 does not bar their recovery (s 49). Asserted, except s 49.
16. **One application covers rates and the levy.** An application to the council for rates "is to be taken to include" the emergency services levy (s 32(1a)). Encoded, not asserted.
17. **A death or loss of eligibility during the year does not take away that year's rebate**, except on a Water Corporation charge (s 33(2), s 37(1)(c)). Failing to report a change is an offence with a penalty of $1 000, and a prosecution must start within 5 years (ss 35, 38). Asserted for the Water Corporation exception and the penalty.

## What would need doing before this is worth anything

- Bring in the earlier limit tables (rating years 2002/03 to 2017/18) if any earlier year is needed.
- Encode s 31 (separation), s 32A (surviving partner), s 42 (back-dated charges) and the detail of ss 29–29C.
- Link `Am I entitled to a rebate or deferment` to the `I am entitled to a rebate or deferment` inputs in the Local Government Act 1995 and Emergency Services Levy baselines.
- Correct Jake's facts and the plan, which cite "ss 24-25", to s 23(1).
- An independent test pass, a coverage table and a human gate.

## Q&A layer (seat and situations as parameters)

Added 6 November 2026 as a layer: `rcrd-qa.l4` (IMPORTs `prelude` and `rcrd-rebates`) and `rcrd-qa-cases.l4` (IMPORTs
those and `rcrd-qa`). The baseline's files are unchanged. The design is the Graffiti Vandalism Act 2016 encoding's (its
NOTES.md D2, D4, D8 and D8.1-D8.15): every exported question takes `my role` IS A Role first (`@desc Which of these
describes you`), and answers `does not arise for you` for a role it is not about without reading any other input; a
question that arises only in a situation takes that situation's fact second and answers `does not arise for you` when it
does not hold, reading nothing else. No exported question takes a DEONTIC or EVENT input. One deployment serves every
role.

### Roles, and why

| Role | Why | Questions |
|---|---|---|
| `I am a pensioner or senior, and I own or live in my home` | the baseline's seat | 27 |
| `My spouse or de facto partner is, or was, the pensioner or senior registered for our home` | new: s 45 keeps deferred charges deferred for the partner, eligible or not, after the pensioner's death or move; s 32A treats a surviving partner as registered | 5 |
| `I am buying, inheriting, lending on or administering a home on which rates or charges were deferred` | new: the deferred charges are a charge on the land (s 46) that falls due on death, sale or a move (s 44(2)), may be recorded on the title (s 48) and is not barred by time (s 49) | 5 |

37 questions in all. The administrative authority (the local government, the Water Corporation), the Minister, the
Registrar of Titles and the CEO who issues State concession cards are not seats. A relative of a disabled occupant
(s 23(5)) and a dependant left in the home (s 31(1)) are not separate roles: the first is a limb of the baseline's
eligible pensioner, asked through its cards record, and the second is an eligible person who would ask the baseline's
questions.

### Situation inputs

| Name | Type | Gives `does not arise for you` | Questions |
|---|---|---|---|
| `I have deferred rates or charges on my home` | BOOLEAN | FALSE | ratepayer, 4: `Do my deferred rates and charges become payable now` (ss 44(2), 45), `Are my unpaid deferred charges a charge on my home` (s 46(1)), `Can the passage of time stop my deferred charges being recovered` (s 49), `May I keep the deferment I already have if my income or assets rose` (s 35(4)) |
| `what has happened to my spouse or de facto partner` | `What has happened to my partner` (new: `my partner has died`, `my partner has stopped living in our home`, `neither of these`) | `neither of these`; and `my partner has stopped living in our home` for the four death questions, `my partner has died` for the s 45(2) question | partner, 5: the four of the death (s 45(1) payable now; s 32A(2) treated as registered; s 32A(5) the day to pay; s 32A(4A)-(4B) water back-dating) and the one of the move (ss 44(2)(c), 45(2) payable now) |

The partner's two situations are one input, so the form asks it once and one answer settles all five questions; it is
read through `my partner has died, as I say` and `my partner has moved out, as I say`, which list every value with no
OTHERWISE (graffiti finding 31). The buyer or executor has no situation input: the role is itself the situation (a home
with deferred charges), and each of its questions arises for every such person.

### Decisions

- **Deferred charges are the ratepayer's one situation.** ss 44(2), 45, 46, 49 and 35(4) are about charges already
  deferred, so a ratepayer with none is told they do not arise. Arrears (s 33) are not a situation: "may I still pay only
  the rebated amount" answers yes for a ratepayer with no arrears, which is what they want to know, and arrears are an
  ordinary input of the entitlement question too.
- **The pensioner's role keeps its baseline wording** for every question; only the s 33(3) arrears-arrangement input has
  one `@desc` across the two questions that take it (the baseline words it two ways), so the form asks it once.
- **Answer types.** The baseline's -1 for "no limit" is carried as `no limit` (`Limit`); its YYYYMMDD days stay numbers
  inside `Day answer`; its fraction is carried as `Share`.
- **The partner after the death (s 45(1)).** "Further deferred until that surviving spouse or de facto partner (c) dies;
  or (d) ceases to be a person to whom the land ... belongs." The partner who asks is alive, so (c) is not asked;
  (d) is an input. The baseline's `I die` branch is called for the rest.
- **The partner after a move (s 45(2)).** The baseline's `I stop living there` branch is called with the partner's
  staying as the spouse fact and the pensioner's ill-health as the reason; a family court order providing for payment
  (s 45(2)(e)) ends the s 45(2) deferral but not the s 44(2)(c)(ii) one (worked by hand: both keep the charges deferred
  independently). A dependant staying on (s 44(2)(c)(i)) is not asked of the partner and is passed as FALSE.
- **s 32A(2)** is asked as five facts, the two-period limb ((c)(ii), (d)(ii), (e)(ii)) folded into one input; the
  Minister's declaration for a late registration (s 32A(3), (4C)) is not encoded. s 32A(5) is answered as the later of
  two YYYYMMDD days, as the baseline counts days.
- **s 46 ranking** is answered against one other claim at a time: ahead of a mortgage or any charge not created by an
  Act; equally with another statutory charge; behind the Housing Authority (s 46(2)) and the Defence Homes Corporation
  (s 46(3)).
- **s 48** is answered yes for the buyer or executor: the Registrar "is empowered to record and register" the charge.

### Not covered for the new roles

For the partner: separation and former joint occupation (s 31(2), (3)); the Minister's declarations for late
registration (s 32A(3), (4C)); the partner's own rebate as a new registered person (the baseline's questions, asked from
the ratepayer's seat). For the buyer or executor: the tenants-in-common rule (s 44(3)); s 44(2)(d) (a person to whom
s 19 applies); the amount of the deferred charges, which the Act does not compute; how the authority recovers them.

### Cases

`rcrd-qa-cases.l4`: 264 assertions, all satisfied (262 as first written, and 2 added on 6 November 2026 for a charged
period of no days). 101 written by hand for the role each question is about (73 for the
ratepayer, 16 for the partner, 12 for the buyer or executor; the ratepayer's from the baseline's own cases, on its
fixtures, copied in); 73 that assert, for each of the ratepayer's hand-written cases, that the answer equals the baseline
export's on the same facts, carried in the answer type; 74 for the two roles a question is not about, every other input
ASSUMEd; 14 for the situation values that do not hold (4 for the ratepayer, 10 for the partner), the inputs after them
ASSUMEd. The last two groups and the baseline comparisons were generated by a scratch script from the parameter list and
the table above. Checked on stable l4 1.6.98: 0 errors and 0 warnings in all four files, 43 + 264 assertions satisfied,
`l4 check rcrd-qa.l4` succeeds, and a parameter script confirms `my role` first everywhere, each shared situation input
identical in name, type and @desc, each situation second and read first in each role branch, and no DEONTIC or EVENT
input.

### Fixes after verification (6 November 2026)

- **Export names distinct within 60 characters.** The service and the site's form engine shorten a function name to 60
  characters for its URL, so exports that agree in their first 60 characters are one function on the site. The
  partner's two s 45 questions did (the site ran the `died` one for the `moved out` question, which then failed for a
  missing input), and so did the ratepayer's s 41 water question with the baseline export of the same name (the site
  served the baseline's, which has no `my role`). They are renamed `Now that my partner has died, do the deferred
  charges on our home become payable`, `Now that my partner has moved out, do the deferred charges on our home become
  payable` and `As a pensioner or senior, how many days after my water notice is my final payment day`. The questions
  shown (the @export texts) are unchanged.
- **A charged period of no days.** s 40(5)-(7) divide by the days in the charged period (CY), so `How much is my
  rebate on this charge` and `How much must I pay after my rebate` failed with a division by zero when that input was 0.
  They now answer a `Rebate answer` (`does not arise for you`, `amount`, or `the charged period must have at least one
  day`), and give the last when the days in the charged period are 0 or fewer, without calling the baseline. Otherwise
  the answer is the baseline's, as before.
- **Not fixed here: questions on the baseline's records are kept for roles they are not about.** `Must my entitlement
  to my home be registered`, `Am I entitled to a rebate or deferment of the rates on my home` and `May I defer paying my
  rates and charges` take `My cards and circumstances` (10 yes/no fields) with `My home` (7 more and an enumeration).
  Each answers `does not arise for you` for the partner and the buyer from `my role` alone, but the form engine proves
  that only by trying every combination of the open yes/no and choice inputs, at most 1 024, and the service will not
  evaluate with an input missing. Lowering the count would mean restating the baseline's records, which the layer does
  not do. The fix belongs in the engine (for example: when the combinations exceed the cap, evaluate one completion with
  a trace and settle the question when the trace reads no open input).

