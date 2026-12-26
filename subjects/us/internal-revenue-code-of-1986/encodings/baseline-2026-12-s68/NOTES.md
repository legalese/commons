# 26 U.S.C. s 68: overall limitation on itemized deductions

Draft baseline. No domain expert has read it against the text.

## What is encoded

s 68(a) and (b), and the effective date (taxable years beginning after 31 December 2025, Pub. L. 119-21 s 70111(c), deposited as `pl-119-21-s70111.txt`).
`s68-figures.l4` holds where the 37 percent bracket begins for 2026 (Rev. Proc. 2025-32 s 4.01).

## Seat

The individual taxpayer (`s68-seat.l4`). s 68 puts no duty on another party.

## Coverage

| provision | heading | disposition |
|---|---|---|
| 68(a)(1)-(2) | In general | encoded |
| 68(b) | Coordination with other limitations | encoded: the deductions entered are those left after every other limitation |
| Pub. L. 119-21 s 70111(a) | amendment of s 68 | inert: it is the text of s 68 itself |
| s 70111(b) | amendments of s 199A | out-of-scope: they amend s 199A, which is not encoded |
| s 70111(c) | Effective date | encoded |

## Fork register

1. **Negative taxable income.** (a)(2) adds the itemized deductions back to "taxable income". s 63 defines taxable income by subtraction and states no floor, but it is often reported as zero. The two readings differ only where the deductions exceed income and also exceed the bracket start. The law module takes the number given; the seat answers `NOTHING` where the two readings differ.
2. **"With respect to the taxpayer".** The bracket start is taken from the rate table for the filing status. A surviving spouse uses the joint table (s 1(j)(2)(A)).
3. **Rounding.** The text states none; 2/37 is applied exactly.
4. **"Itemized deductions otherwise allowable".** Entered as one figure. Which deductions are itemized deductions is s 63(d), not encoded here.

## Effect on another row

`../baseline-2026-10` (individual income tax, 2026) takes itemized deductions as entered and does not apply s 68. Where a taxpayer in the 37 percent bracket itemizes, its taxable income is lower than s 68 allows unless the figure entered is already reduced. That row is unchanged.

## Not encoded

s 199A(e)(1) and (g)(2)(B), now applied without regard to s 68. Other sections of the deposited text still refer to a "section 68(b)" applicable amount (ss 1(f), 151(d)(3)), which the present s 68 does not have.

## check.sh

5 modules, 0 errors, 0 warnings, 24 assertions satisfied, 0 failed, 0 refused (l4 1.7.122). None is meant to fail or refuse.
