# Internal Revenue Code s 221 (interest on education loans)

Draft baseline. No domain expert has read it against the text.

## What is encoded

S 221 as deposited, with the 2026 income amounts. Not encoded: the computation of modified adjusted gross income, the cost of attendance and the borrowed definitions, which are given.

## Seats

the individual taxpayer.

## Coverage

| provision | disposition |
|---|---|
| 221(a), (b)(1), (b)(2)(A)-(B) | encoded |
| 221(b)(2)(C) | inert: modified adjusted gross income is given |
| 221(c) | encoded |
| 221(d)(1)-(2) | encoded |
| 221(d)(3)-(4) | inert: they borrow definitions from ss 25A and 152 |
| 221(e)(1)-(2) | encoded |
| 221(e)(3) | inert: marital status follows s 7703 |
| 221(f) | taken from the Revenue Procedure figures; the computation is not encoded |

## Fork register

1. **Rounding of the reduced deduction.** The text states none; the ratio is applied exactly.
2. **Order of (e)(1).** Section 529 amounts come off before the $2,500 limit, as (e)(1) says. Interest deductible elsewhere or excluded under s 127 is taken off at the same point.


## check.sh

4 modules, 0 errors, 0 warnings, 20 assertions satisfied, 0 failed, 0 refused (l4 1.7.122). None is meant to fail or refuse.
