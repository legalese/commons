# Internal Revenue Code s 86 (social security and tier 1 railroad retirement benefits)

Draft baseline. No domain expert has read it against the text.

## What is encoded

S 86(a) to (d)(3) and (e)(1). Not encoded: the definition of tier 1 railroad benefit (d)(4), check delivery timing (d)(5), the repayment deduction (d)(2)(B) and the computation of earlier years' increases for (e).

## Seats

the individual recipient.

## Coverage

| provision | disposition |
|---|---|
| 86(a), (b), (c) | encoded |
| 86(d)(1), (4) | asked in the benefits question |
| 86(d)(2)(A), (3) | encoded |
| 86(d)(2)(B) | out of scope: a deduction under s 165 |
| 86(d)(5) | inert: timing of early delivery |
| 86(e) | the limit encoded in the law module; not exported, since it needs earlier years' returns |
| 86(f) | inert: treatment for other sections |

## Fork register

1. **Married, not filing jointly, living together at any time:** both amounts are zero.
2. **Repayments** larger than the benefits give zero benefits, not a negative figure.
3. **The second tier** applies only where income plus half the benefits exceeds the adjusted base amount; at exactly that amount the first tier applies.


## check.sh

4 modules, 0 errors, 0 warnings, 15 assertions satisfied, 0 failed, 0 refused (l4 1.7.122). None is meant to fail or refuse.
