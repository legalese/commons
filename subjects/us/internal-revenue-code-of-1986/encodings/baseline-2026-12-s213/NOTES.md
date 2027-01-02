# Internal Revenue Code s 213 (medical and dental expenses)

Draft baseline. No domain expert has read it against the text.

## What is encoded

S 213 as deposited, with the 2026 long-term care premium limits. Not encoded: who is a dependent (s 152), the definitions borrowed from ss 7702B, 2053 and the Social Security Act, and the effect of s 68 on the total of itemized deductions.

## Seats

the individual taxpayer.

## Coverage

| provision | disposition |
|---|---|
| 213(a), (b) | encoded |
| 213(c) | encoded |
| 213(d)(1) | inert in the law module: whether an amount is for medical care is stated by the person, as the question describes it |
| 213(d)(2), (3), (6), (7), (9), (10)(A), (11) | encoded |
| 213(d)(4), (5), (8) | inert: definitions of physician, child of divorced parents, marital status |
| 213(d)(10)(B) | taken from the Revenue Procedure figures; the computation is not encoded |
| 213(e) | encoded |

## Fork register

1. **The 2026 premium table has lost a line break** in the deposited text of Rev. Proc. 2025-32: the row "More than 50 but not more than 60" shows no amount and one amount follows the last row. The five amounts are read in order: 500, 930, 1,860, 4,960, 6,200. Check against the published table.
2. **Negative adjusted gross income.** The floor is taken as zero: only expenses "to the extent that" they exceed it are deductible, so the deduction never exceeds the expenses.
3. **One long-term care contract.** The limit is per individual; the seat takes one person.


## check.sh

4 modules, 0 errors, 0 warnings, 34 assertions satisfied, 0 failed, 0 refused (l4 1.7.122). None is meant to fail or refuse.
