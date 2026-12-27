# Higher Education Support Act 2003 — baseline encoding

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `hesa-formulas.l4` | `hesa-formulas-law.l4` | 10 |
| `hesa-help.l4` | `hesa-help-law.l4` | 36 |

- **The 46 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 97 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Method: baseline.** Written straight from the deposited text with the `writing-l4-rules`
skill, from the seat of the individual to whom the law is applied, with the design defaults
ruled on 2026-10-18. No REFUSE. Checked with the stable `l4` of VS Code extension 1.6.98.
No pipeline, no coverage table, no independent test pass, no human gate. Not for public use
as advice.

This encoding replaces the first-pass encoding `naive-2026-10`. It covers everything that
encoding covered and reuses its hand-checked values: the Lorraine, Paula and Kate examples,
the FEE-HELP loan fee, the 20% cut, and the c048 repayment. It adds:

- voluntary repayment (Division 151);
- re-crediting of the HELP balance on repayment (s 128-25);
- discharge on death (ss 137-20, 140-40);
- the notice on leaving Australia (s 154-18(1));
- the residence categories as one fact, so that New Zealanders and former humanitarian visa holders are handled.

**Edition:** Compilation No. 104, compilation date 1 July 2026 (includes amendments up to
Act No. 17, 2025), register id C2026C00297, deposited at
`../../registers/source-bundle/C2004A01234.txt`.

No regulation or guideline is deposited. The repayment thresholds and rates are the Act's own
(ss 154-10, 154-20). Section 154-25 indexes them for each income year after 2025-26, so for
later years the AWE figures that index them are inputs. The text deposit drops the formulas that the
Register prints as images: ss 93-5(1), 140-25(1), 140-26(2) and 154-25(2). They are transcribed by hand
from the Word rendering of the same compilation (fetched 2026-10-21) in
`../../registers/source-bundle/C2004A01234.formulas.md`, and encoded.

**Checks:** one module (`hesa-help.l4`) and one case file (`hesa-cases-help.l4`). 76
assertions satisfied, 0 errors, 0 warnings (70 re-run 2026-10-21 after the formulas were encoded, six added 2026-12-23, see the correction below). A deliberately wrong expected value ($676 for
$675) was run as a check, and it failed as it should. Added 2026-10-24: `hesa-formulas.l4` with `hesa-cases-formulas.l4`
(21 assertions, written by hand): 97 satisfied in all, 0 errors, 0 warnings in every file.

**Correction, 2026-12-23: amended assessments in the former accumulated HELP debt (s 140-5(1), steps 5 and 6).**
An amount by which a compulsory repayment amount is increased by an amended assessment was being added, and an amount by which it is reduced was being subtracted, which is the opposite of the Act.
Now an increase is subtracted (step 5), a reduction is added (step 6), and the sum is written with one operator on each line so that the steps are taken in the Act's order.
No case had an amendment before, so the tests did not cover steps 5 and 6; six cases with values worked by hand from the Act's steps now do.
A person with no amended assessment gets the same figure as before.

## Seat

**The student, and later the former student repaying a HELP debt.** These are the people the
Act lends to and collects from. Their question is "What is deferred as a HELP debt, and when
must I repay?" Every exported question is phrased in their voice, for example `Am I entitled
to HECS-HELP assistance`, `Must I make a compulsory repayment` and `If I die how much of my
HELP debts can still be collected`.

The 2026-10-18 defaults:

- **The Act alone, with the instruments that set its numbers.** Followed. No instrument is deposited. The figures the text states are encoded as the text states them. Indexed figures (the loan limit, maximum contributions, thresholds after 2025-26, CPI, WPI) are inputs.
- **The actors the text names.** Followed: the student, the provider, the Secretary and the Commissioner. Provider-only duties are encoded as what they mean for the student. An example is `Could my provider lawfully tell me I am Commonwealth supported` (s 36-10).
- **Judgments handed to someone else, answered conditionally.** Followed. The following are asked as facts, never guessed:
  - the provider's academic-suitability assessment;
  - the Secretary's genuine-student determination;
  - the Student Learning Entitlement;
  - the Overseas Debtors Repayment Guidelines exceptions;
  - Medicare levy outcomes under s 8 of the Medicare Levy Act 1986.
- **The Act's own definitions worked out; borrowed terms asked.** Followed. Worked out from facts:
  - Commonwealth supported student;
  - HELP balance;
  - HELP debt;
  - accumulated HELP debt;
  - repayment income;
  - repayable debt.

  Borrowed terms are asked as facts: taxable income, reportable fringe benefits, and the visa classes.
- **One case is the text's natural unit.** Followed: one enrolment in one unit of study, since a debt is incurred unit by unit at its census date. One income year is the unit for repayment.
- **The Act's own terms with a plain gloss.** Followed, in comments and `@desc`.
- **Operative sections in; machinery out.** Followed. Grants, provider approval, assessments, PAYG, recovery and the regulation-making powers are out.

## The lives

- **Chloe c030 (2021, Bachelor of Commerce at UWA, HECS-HELP).** Is she Commonwealth supported and entitled to HECS-HELP? What is the most a commerce place costs (the s 93-10 figure, $14,500)? What debt does a 2021 unit create (the loan, uncut)? Yes, yes, $14,500, the loan.
- **Chloe c045 (first return, 2023-24, $27,500).** `Must I make a compulsory repayment`: no. She is under the threshold and pays no Medicare levy. The thresholds for 2023-24 are not in the deposit (`a repealed rule that is not in the deposit`).
- **Chloe c048 (second return, 2024-25, $71,500).** `Which repayment thresholds apply to my income year` returns `a repealed rule that is not in the deposit`. Read against the compiled 2025-26 rule, she is liable and repays $675 (15% of $4,500). See finding 1.
- **Daniel d020 (2014, Bachelor of Commerce at UWA, HECS-HELP).** Commonwealth supported and entitled to HECS-HELP. The student identifier rule does not reach a 2014 census date.
- **Daniel d022 (2017, Juris Doctor at UWA, FEE-HELP).** Not advised that he is Commonwealth supported, he is entitled to FEE-HELP and not HECS-HELP. A postgraduate FEE-HELP loan carries no loan fee ($20,000 lent is a $20,000 debt). Had UWA advised him, the answer reverses.

## Why this scope

The plan names Parts 2-2, 3-2, 3-3 and 4-2 and ss 154-1, 154-10 and 154-20. The brief adds what
the seat meets: indexation, voluntary repayment and the debt on death. The notice on leaving
Australia is included because it is a duty the former student carries, with a 7-day deadline.

Left out, because no event asks it and it is machinery or another loan scheme:

- OS-HELP, SA-HELP, STARTUP-HELP and VET FEE-HELP;
- the overseas debtors' levy;
- location-preferred debtors;
- re-crediting for special circumstances;
- assessments.

## What the Act turns out to say

1. **The deposited repayment rule is the 2025-26 rule, and Chloe's 2024-25 repayment ran on a text that is not deposited.** The endnotes show that ss 154-10, 154-20 and 154-25 were substituted in 2025 ("rs No 30, 2025"). Section 154-25(2) indexes from the income years "after the 2025-26 income year". *Inference:* the compiled $67,000 / 15% / 17% / 10% rule speaks to 2025-26. The encoding says so explicitly: `What is my minimum repayment income` returns `NOTHING` for years before 2025-26. Read literally against the compiled rule, c048 gives $675. Asserted.
2. **The repayment is the least of three amounts.** They are the marginal amount, 10% of repayment income, and the repayable debt (s 154-20(1)). On $200,000 the 10% cap binds ($20,000, not $21,450). On a $3,000 debt the debt binds. Liability needs income that *exceeds* the minimum, so exactly $67,000 owes nothing. Asserted.
3. **No Medicare levy, no HELP repayment.** Section 154-1(2) removes liability where s 8 of the Medicare Levy Act 1986 leaves no levy payable or reduces it. This is a second, independent reason c045 owes nothing. Asserted.
4. **A permanent resident can hold a Commonwealth supported place but cannot defer it.** Section 36-10(2)(c) admits a permanent visa holder. Sections 90-5 and 104-5 admit only the following:
   - citizens;
   - permanent humanitarian visa holders, eligible former permanent humanitarian visa holders and Pacific engagement visa holders;
   - New Zealanders meeting the special category test.

   An ordinary permanent visa holder is Commonwealth supported but entitled to neither HECS-HELP nor FEE-HELP. Asserted.
5. **The reverse also happens: an eligible former permanent humanitarian visa holder may get FEE-HELP and not a Commonwealth supported place.** The Dictionary's definition does not require the visa they now hold to be permanent. If it is not, s 36-10(2) bars Commonwealth support, but s 104-5(1)(b) admits them to FEE-HELP. *Inference* that the visa can be temporary. Asserted.
6. **Whether a Juris Doctor is Commonwealth supported is not a question the Act answers.** It turns on the provider's written advice (s 36-5(1)(a)) and on whether the provider could lawfully give it (s 36-10). FEE-HELP is available only to a student who is *not* Commonwealth supported (s 104-1(1)(d)). Asserted both ways for Daniel.
7. **The 20% cut is in the text twice.** Section 140-26(1) adds "Step 7" for the debt accumulated for 2024-25, which turns Lorraine's $13,364.25 into $10,691.40. Section 137-19A cuts debts incurred from 1 January to 1 June 2025. A debt is incurred "immediately after the census date". *Inference:* read here as the next day, so a 31 December 2024 census date is inside the window and 1 June 2025 is outside it. An undergraduate FEE-HELP loan of $10,000 with a March 2025 census date becomes $12,000 with the loan fee, then $9,600. Asserted.
8. **Repaying restores what you can borrow, even though the balance "ignores" repayment.** Section 128-15(2) says "it is immaterial whether amounts ... have been repaid". Yet s 128-25 re-credits the balance with every payment made from 2019-20 onward, and with the 20% cuts. The two are reconciled through the balance's "as reduced by any amounts previously re-credited" limb. Asserted ($76,319 becomes $81,319 after a $5,000 re-credit).
9. **A voluntary repayment can be made at any time, and the Act decides where it goes if you do not.** Section 151-1 sets no minimum. Without directions, money goes first to the accumulated HELP debt and then to newer HELP debts in the order incurred (s 151-10(2)). Anything beyond all Chapter 4 debts and primary tax debts is refunded (s 151-15). Asserted.
10. **Death discharges the debt but not the repayments already owed.** Under s 137-20 a HELP debt is "taken to have been paid". Under s 140-40(1) the accumulated debt is "discharged". Section 140-40(2) keeps compulsory repayment amounts, "whether or not those amounts were assessed before the person's death". Asserted.
11. **A debtor leaving Australia for 183 days or more must tell the Commissioner within 7 days** (s 154-18(1)), unless the Overseas Debtors Repayment Guidelines except them. The Guidelines are not deposited. Asserted.
12. **Without a student identifier, Chloe would not be Commonwealth supported at all.** Sections 36-10(1)(f) and 104-1(1)(ga) require one for census dates in 2021-22 where the course began in 2021 or later, and for every census date from 2023. Daniel's 2014 enrolment is outside the requirement. Asserted.
13. **The four lost formulas say what the first pass inferred, and a little more.** From the sidecar: a unit's student contribution amount is the amount for a place times the unit's EFTSL value, rounded down (s 93-5(1), (4)); the accumulated HELP debt is former debt + debts incurred − repayments − the location-preferred reduction (s 140-25(1), the first pass's inference, now confirmed); for 2024-25 only the net new debt is cut to 80% (s 140-26(2)); and each repayment threshold after 2025-26 is the 2025-26 amount times AWE for the year over AWE for 2025-26, rounded down (s 154-25(2), (3)). $16,992 × 0.0833 gives $1,415; Lorraine's cut debt with $3,000 incurred and $500 repaid gives $12,691 on 1 June 2025; $67,000 at AWE 2,000/1,900 gives $70,526 (hypothetical AWE). Asserted.

14. **The text is the 2026 text.** Daniel's 2014 and 2017 answers apply today's text to past facts, including the Student Learning Entitlement and student identifier conditions added later (endnotes record amendments to ss 36-5 and 36-10 in 2020, 2022 and 2024). That is the right shape, but it is not the law as it stood. Not asserted as history.

15. **Indexed figures are now computed from the recovered formulas (2026-10-24).** `hesa-formulas.l4` IMPORTs `hesa-help.l4`, leaves it unchanged, and works out from `../../registers/source-bundle/C2004A01234.formulas.md`:
    - the reduced HELP debt indexation factor for a person whose indexation the Secretary has reduced (s 140-10(1A)): 1 + ((A − 1) / 365) × (365 − B);
    - the Part 5-6 indexation factor and indexed amounts (ss 198-10, 198-15). The CPI ratio is rounded to 3 places, the 4th rounded up from 5. Nothing changes when the factor is 1 or less, and the result is rounded down to the dollar. These give the HELP loan limit in force from a known figure, year by year, and with it the HELP balance;
    - the repayment thresholds after 2025-26 from AWE (s 154-25(2), rounded down), and the compulsory repayment on them (ss 154-1, 154-20);
    - the most a provider may charge for a unit (s 36-45) and for a short accelerator program course (s 128C-10(1)(b), rounded down under (2)).

    The CPI and AWE figures are inputs. Whether the $106,319 that s 128-20 states was in force from 1 January of a given year is the caller's statement, because the compilation does not date it. Asserted, on illustrative figures.

No computed value disagrees with an existing assertion. **Left for later** (formulas in the sidecar, not encoded): the provider-grant adjustment (s 33-37(2)); and the VET FEE-HELP formulas of Schedule 1A cll 45D(3) and 46B(4).

## What would need doing before this is worth anything

- Deposit the 2023-24 and 2024-25 text of Division 154 (or the application provisions of the 2025 amending Act), so that c045 and c048 can be answered as the law stood. Do the same for the 2014 and 2017 texts for Daniel.
- Deposit the indexation instruments: the loan limit, the maximum contributions, and the thresholds from 2026-27.
- Deposit the published AWE figures, so that the thresholds from 2026-27 are worked out rather than asked.
- Encode s 8 of the Medicare Levy Act 1986 and the tax-law components of repayment income, so that they stop being inputs.
- Deposit the Overseas Debtors Repayment Guidelines and the Higher Education Provider Guidelines (genuine-student matters).
- Check the census-date boundary reading in finding 7 against departmental guidance.
- An independent test pass and the human gates.

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `hesa-cases-formulas.l4` 21 of 21, `hesa-cases-help.l4` 76 of 76: **97 of 97 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

