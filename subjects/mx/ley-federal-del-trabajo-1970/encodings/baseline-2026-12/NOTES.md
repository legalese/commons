# Mexico: final settlement, severance and the tax withheld on them

Status: draft, not read by a Mexican labour or tax lawyer.

## Seat

The employee whose employment ends.

## Method, edition and scope

Encoded on 30 December 2026 from the Federal Labour Law (reforms to 14-05-2026), the Income Tax Law (reforms to 01-04-2024), its 2015 Regulations, the 2026 tax tables of Anexo 8 as reproduced by UNAM, and INEGI's 2026 UMA notice and its press bulletin of 8 January 2026.
All copies were mirrors, not the official publisher's; no source text is deposited here, and each of these is recorded in `registers/source-bundle/` (see SOURCE-LICENSE.md).
The encoding carries no `-- src:` quote lines, so no check compares it with the words of its sources.
Scope: an indefinite-term contract; Labour Law amounts for any leaving date; exemption, taxable and tax figures only for leaving dates in 2026 (`null` otherwise).

## Files and checks

- `mx-severance.l4`: facts, rules and the exported `final settlement`.
- `mx-severance-tests.l4`: 66 assertions, whose expected figures were worked from the statute in a separate script by the same encoder.
- `l4 check mx-severance.l4` succeeds; `l4 run mx-severance-tests.l4` reports no failed or refused assertion.
- Checked on 30 December 2026 with `l4` 1.7.126 (stable) and `unstable-20261230-90b722e`: on both, all 66 assertions hold.
- No independent test pass by a second encoder has been run.
- The minimum wage figures in the tests are press figures, not taken from an official document.

## Inputs

- Field names are those of `Termination case` in `mx-severance.l4`; dates are `YYYY-MM-DD`.
- The three optional fields are `stated daily integrated wage`, `annual aguinaldo days agreed` and `vacation premium percentage` (25 means 25 %).
- `ordinary monthly wage for tax rate` is the last ordinary monthly wage of LISR art. 95 I.
- `daily UMA` is the value in force on the day of payment; `UMA-2026` gives 117.31 from 1 February 2026, so a January 2026 leaver needs the 2025 value.
- Inputs are not validated (a leaving date before the hiring date gives nonsense).

`reason for leaving` is one of the following.

| value | law | 3 months | 20 days a year | seniority premium |
| --- | --- | --- | --- | --- |
| resignation without cause | 162 III | no | no | from 15 years |
| mutual consent | 53 I, 162 III | no | no | from 15 years |
| rescission by the employer for just cause | 47, 185 | no | no | yes |
| dismissal without just cause | 48 | yes | no | yes |
| dismissal without just cause with the employer excused from reinstating | 49, 50 | yes | yes | yes |
| resignation for cause attributable to the employer | 51, 52, 50 | yes | yes | yes |
| death of the employee | 53 II, 162 V | no | no | yes |
| incapacity from a non-occupational risk | 53 IV, 54 | one month | no | yes |
| collective closure of the workplace | 434 I, II, III, V, 436 | yes | no | yes |
| reduction of staff for new machinery or procedures | 439 | four months | yes | yes |
| digital platform worker indemnified under article 50 IV | 50 IV | yes | yes | yes |

## Coverage

| article | disposition | note |
| --- | --- | --- |
| LFT 47 | encoded | as a reason; whether a cause exists is for the user; the written notice and its presumption make the reason "dismissal without just cause" |
| LFT 48 | encoded | three months in the settlement; back wages and interest in `back wages and interest`, outside the settlement |
| LFT 49 | encoded | as a reason; which of its six grounds applies is not tested |
| LFT 50 | encoded | II, III, IV; I is for fixed terms, out of scope |
| LFT 51 | encoded | as a reason; causes not tested |
| LFT 52 | encoded | indemnity and the 30-day limit |
| LFT 53, 54, 434, 436, 439 | encoded | outside the listed scope, taken as distinct reasons; 53 III and 434 IV concern fixed terms or works |
| LFT 76 | encoded | vacation table |
| LFT 77 | out of scope | discontinuous and seasonal work needs days worked, which the interface lacks |
| LFT 78 | inert | how vacation is taken |
| LFT 79 | encoded | proportional pay on ending |
| LFT 80 | encoded | 25 % floor |
| LFT 81 | encoded | read as: last completed year's days are still owed |
| LFT 84 | encoded | only aguinaldo and vacation premium when the integrated wage is computed |
| LFT 87 | encoded | 15-day floor, proportional part |
| LFT 89 | encoded | month divided by 30; variable pay averaging is left to the stated wage |
| LFT 161 | inert | restricts dismissal after 20 years; no sum |
| LFT 162 | encoded | I, II, III, V, VI; IV only defers payment |
| LFT 185 | inert | loss of confidence falls under rescission by the employer |
| LFT 485, 486 | encoded | applied to the seniority premium (and so to art. 54's twelve days) |
| LFT 516, 517, 518 | encoded | date functions, outside the settlement; suspension by conciliation not counted |
| LFT 519 | out of scope | work-risk claims and enforcement of awards |
| LFT 520, 521 | out of scope | suspension and interruption of limitation |
| LFT 522 | partly | calendar months used; holidays not rolled forward |
| LFT transitory, 1970, art. 5 | out of scope | expired windows for staff employed in 1970; its item V counts only years from 1970 |
| LFT transitory, decree of 27-12-2022 | noted | vacation table applies from 1 January 2023; earlier leaving dates are not modelled |
| LISR 93 | encoded | I, XIII, XIV; XV is the remainder |
| LISR 95 | partly | rate used at withholding (art. 96); the annual computation needs the year's other income and is not done |
| LISR 96 | encoded | monthly tariff, no-withholding rule, separation rate |
| RLISR 172 | encoded | separation total is net of the 93 XIII exemption |
| RLISR 171, 173 | out of scope | pensions paid as a lump sum |
| RLISR 174 | encoded | optional; separate function `salary items withholding under the article 174 option` |

## Corrections of 2026-12-30

- LISR 96's no-withholding rule now applies only where wages alone are paid (fork 27).
- The seniority premium now takes the cash daily wage (fork 3).
- `to the centavo` rounds half a centavo up.

## Fork register

Each entry gives the reading taken, then the other one. "Money" marks those that move a figure.

1. Money. Unjustified dismissal under art. 48 with indemnity gives three months and no twenty days; the other reading (common in settlement practice) adds twenty days a year to every unjustified dismissal.
2. Money. Mutual consent counts as voluntary separation, so the premium needs 15 years; the other reading treats it as a separation that pays the premium at any seniority.
3. Money. **Assumed, not ruled.** The wage for the seniority premium is the cash daily wage, floored at the minimum and capped at twice it (arts. 162 II, 485, 486); the other fork uses the integrated wage (arts. 84, 89) before the floor and cap. Published theses go both ways, and more of those found favour the cash wage; none was checked in the Semanario. The first draft took the integrated wage. The two differ only for a cash wage below twice the minimum wage.
4. Money. Arts. 485 and 486 are applied only to the premium, because art. 486 speaks of "this title" and art. 162 II borrows it; art. 50 and 436 indemnities are uncapped.
5. Money. The 486 cap uses the minimum wage of the zone, not the UMA, because it limits a wage.
6. Money. LISR art. 93 XIII and XIV speak of the general minimum wage; this is read as the UMA, relying on the INEGI bulletin's statement that the UMA is the reference for sums in federal laws; the literal reading uses the minimum wage, which is much higher and so exempts much more.
7. Money. Years of service include the fraction of the year in course, for twenty days, the premium and vacation; the other reading counts completed years only.
8. Money. Service runs from hiring to leaving, both days inclusive, and a fraction is measured against that service year's own length; the other reading divides total days by 365.
9. Money. Vacation owed is the last completed year's days plus the proportional part of the year in course, less days taken this service year, and earlier years are taken to be settled; the other reading is the proportional part less days taken.
10. Money. Art. 79's proportional pay applies to any year in course, not only the first.
11. Money. The vacation table from year six is 6 to 10: 22 days, 11 to 15: 24; the other reading adds the first two days only on completing five further years.
12. Money. Vacation pay, aguinaldo and unpaid wages use the cash daily wage; the other reading uses the integrated wage.
13. Money. Aguinaldo is for the calendar year of leaving, none of it yet paid; earlier years are settled.
14. Money. The computed integrated wage uses the vacation days of the service year in course (on its last day, that year) and divides by 365; the other reading uses the last completed year.
15. Money. Three months is 90 days, four months 120, one month 30 (art. 89's month of 30 days); the other reading counts calendar months.
16. Money. Art. 54's "one month and twelve days per year" is one month plus the seniority premium, not a second twelve days.
17. Money. A minimum wage earner (cash wage at or below the zone minimum) has aguinaldo, vacation premium and separation payments up to the legal minima exempt under 93 I; vacation pay is treated as salary and taxed; a contractual sum above the legal one under art. 439 is not modelled. Exempting the separation payments under 93 I is contested: fraction XIII is the specific rule, and no authority for this reading was found.
18. Money. The other separation payments of arts. 93 XIII and 95 are read as the indemnities, the premium and art. 54's month, not vacation pay, its premium or aguinaldo.
19. Money. The 93 XIII exemption is computed on the total and shared over the lines in proportion to their gross.
20. Money. Aguinaldo and premium exemptions (30 and 15 UMA) assume nothing used earlier in the calendar year, and that both are given generally.
21. Money. Withholding on the salary items applies the art. 96 monthly tariff to them alone, as the month's income known from the inputs; the other readings add them to the ordinary monthly wage and take the difference, or use the art. 174 option.
22. Money. The separation rate is the tax on the last ordinary monthly wage divided by that wage, unrounded, applied to the taxable separation total.
23. Money. "Payments lower than the last monthly wage" compares the taxable total, and then taxes it with the salary items in one tariff computation; the other reading compares the gross total. A later check judged this the weaker reading: art. 96's own sentence applies the tariff to those payments themselves. It has not been changed here.
24. Money. Twenty days a year for platform workers uses years from the hiring date; art. 50 IV says effectively worked time, which the interface does not carry.
25. No money in the settlement. Back wages "up to twelve months" is 365 days, and the 2 % interest is simple over the months given; the text's wording on capitalisation at payment could mean compounding.
26. No money. The premium's deferral under art. 162 IV b and c changes when it is paid, not how much.
27. Money. LISR art. 96's no-withholding rule (only those who receive a minimum wage and nothing else) applies only where wages alone are paid in the settlement; vacation pay is counted as something besides wages here (assumed, not ruled), and any aguinaldo, premium or separation payment ends the exception. The other reading applies it to the salary items of a minimum wage earner whatever else is paid. A settlement almost always carries some aguinaldo, so the rule will rarely if ever apply.

## Open questions for an expert

- Is the premium computed on the cash or the integrated daily wage? (cash is assumed, fork 3)
- Is the employment subsidy (a decree not in the sources) to be set against the withholding?
- Forks 1, 6 and 21 move the most money.
