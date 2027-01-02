# Internal Revenue Code ss 3101 and 3102 (employee Social Security and Medicare taxes)

Draft baseline. No domain expert has read it against the text.

## What is encoded

Ss 3101 and 3102 as deposited, with the 2026 contribution and benefit base. Not encoded: the definition of wages and employment (s 3121, not deposited), the employer's own tax (s 3111), refunds where two employers together pass the base (s 6413(c)) and self-employment tax.

## Seats

the employee (the individual), the employer.

## Coverage

| provision | disposition |
|---|---|
| 3101(a), (b)(1) | encoded |
| 3101(b)(2) | encoded |
| 3101(c) | encoded: the amount covered by a foreign system is given |
| 3102(a) | encoded; the dollar thresholds themselves are in s 3121, not deposited |
| 3102(b) | inert: the employer is liable for the tax and indemnified for paying it |
| 3102(c)(1), (2), (4) | encoded as the part the employer cannot collect; the deadlines are quoted, not computed |
| 3102(c)(3) | inert: a regulatory power to let employers estimate tips |
| 3102(d), (e) | encoded as who pays; the statement requirements are inert |
| 3102(f) | encoded |

## Fork register

1. **The base.** s 3101 taxes "wages" as defined in s 3121(a); the cap is in s 3121(a)(1), which is not deposited. It is applied per employer here, with the figure of the Social Security notice.
2. **The additional tax on a joint return** is applied to the combined wages of both spouses against $250,000. The text imposes it on "every taxpayer" and names the joint return for the threshold.
3. **Self-employment income** also uses up the threshold under s 1401(b)(2)(B), which this encoding does not reach.
4. **Seats ask one wage figure.** Social Security wages and Medicare wages can differ under s 3121; the person gives the figure the question asks for.


## check.sh

6 modules, 0 errors, 0 warnings, 28 assertions satisfied, 0 failed, 0 refused (l4 1.7.122). None is meant to fail or refuse.
