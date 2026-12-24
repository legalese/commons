# 26 U.S.C. ss 3301, 3302 and 3306: federal unemployment tax (FUTA)

Draft baseline. No domain expert has read it against the text.

## What is encoded

The imposition and rate of the tax (s 3301), the credits against it (s 3302) and the definitions of s 3306: employer, wages, employment and the rest.
Two employer questions give the credit and the tax after credits. They assume all the wages are attributable to **one State**.
The other tax questions, and every one in the employee seat, are **before credits**.
The State's figures and the Secretary of Labor's determinations are not held here: they are asked for.
Borrowed provisions (ss 101(a)(15), 214(c) of the Immigration and Nationality Act, ss 119, 125, 401-414, 501, 3101, 3121, 6053 and others) are asked as facts, worded as the thing they test.

## Seats

- `futa-seat.l4`: the employee, the individual seat.
- `futa-seat-employer.l4`: the employer, on whom s 3301 puts the tax.
- `futa-choices.l4`: the plain choices both seats offer. Where a choice stands for a fact with a condition, the condition is in the choice's words.

The seats offer only common cases. The law modules hold every paragraph; a seat question does not reach, for example, s 3306(c)(6)-(7) instrumentalities, (c)(10)(A)-(C), (c)(12), (c)(17), (c)(19), most of (b)(5) and (b)(6), (p) or (r)(2).
Each seat question looks at one thing. "Not left out" by one question does not mean the work is employment: the place, the farm and household tests and the other exceptions are separate questions.

## Coverage

| provision | heading | disposition | where |
|---|---|---|---|
| 3301 | Rate of tax | encoded | futa-tax |
| 3302(a)(1)-(5) | contributions to State funds | encoded | futa-credits |
| 3302(b) | additional credit | encoded; certification under s 3303 is asked | futa-credits |
| 3302(c)(1), (d)(1) | 90 percent limit, 6 percent | encoded | futa-credits |
| 3302(c)(2)-(3), (d)(3)-(6) | credit reduction | encoded; the seat asks for the certified percentage | futa-reduction |
| 3302(d)(2) | wages attributable to a State | inert here: the seat assumes one State; regulations decide the rest | |
| 3302(d)(7) | certification of percentages | inert: a duty of the Secretary of Labor and the State | |
| 3302(e) | successor employer | encoded; the predecessor's credits are entered as one figure | futa-credits |
| 3302(f)(1)-(2), (4)-(5), (8) | limitation on reduction | encoded | futa-reduction |
| 3302(f)(3) | years not taken into account | applied by the person counting the January 1s, as the question says | futa-seat-employer |
| 3302(f)(6), (g)(4) | reports | inert: powers of the Secretary of Labor | |
| 3302(f)(7) | definitions of (d) apply to (f) | inert | |
| 3302(g)(1)-(3) | repayments | encoded; potential additional taxes are entered; (3)(B), what is not a repayment, is inert | futa-reduction |
| 3302(h) | professional employer organizations | encoded | futa-credits |
| 3306(a)(1)-(4) | Employer | encoded | futa-employer |
| 3306(b)(1) | wage base, successor employer | encoded | futa-wages |
| 3306(b)(2), (4)-(7), (9)-(11), (13)-(20) | exclusions | encoded | futa-wages |
| 3306(b)(3), (8), (12) | | out-of-scope: the text shows each repealed | |
| 3306(b), closing words | third party payer | encoded; the last sentence, on regulations under chapter 24, is inert (it directs how regulations are read) | futa-wages |
| 3306(c), opening words | Employment | encoded, except service before 1955 (out-of-scope: it turns on the 1939 Code) | futa-employment |
| 3306(c)(1)-(21) | exceptions | encoded | futa-employment |
| 3306(d) | pay period | encoded | futa-employment |
| 3306(e)-(h) | State agency, fund, contributions, compensation | encoded | futa-state |
| 3306(i) | Employee | encoded as the carve-outs from s 3121(d), which is not encoded | futa-state |
| 3306(j) | State, United States, American employer | encoded | futa-state, futa-employment |
| 3306(k) | Agricultural labor | encoded only as the one change to s 3121(g), which is not encoded | futa-state |
| 3306(l) | | out-of-scope: the text shows it repealed | |
| 3306(m) | American vessel and aircraft | encoded | futa-employment |
| 3306(n) | general agent crews | encoded; that the agent is a separate employer is inert | futa-employment |
| 3306(o)(1)-(3) | crew leaders | encoded; (o)(2)(B), cash deemed paid by the other person, is inert: enter that cash in the payroll | futa-employment |
| 3306(p) | common paymaster | encoded | futa-wages |
| 3306(q) | full time student | encoded | futa-employment |
| 3306(r) | deferred compensation | encoded | futa-wages |
| 3306(s) | Tips | encoded | futa-wages |
| 3306(t) | Self-employment assistance | encoded | futa-state |
| 3306(u) | Indian tribe | encoded; the definition in 25 U.S.C. 5304(e) is an input | futa-state |
| 3306(v) | Short-time compensation | encoded | futa-state |

The list-splitting rule of the skill was applied only as far as one constructor for each paragraph or limb: alternatives inside a phrase (for example "sickness or accident disability") are not separate leaves. This falls short of that rule.

## Fork register

1. **The two farm tests differ.** (a)(2) counts "wages" and employment; (c)(1)(A) counts cash only and includes H-2A workers. They are separate fields and separate rules. Reading them as one test would be simpler and wrong on the words.
2. **What "wages" means in (a)(1) and (a)(2).** "Wages" is defined with the $7,000 base, so a payroll figure for (a) could be read as leaving out pay above the base. The payroll inputs take the figure as given; the seat asks "wages you paid" and does not say which. Open.
3. **A "week".** (a) and (c)(1) ask for days "each day being in a different calendar week"; this is entered as a number of weeks.
4. **Unreported tips.** (s) says reported tips are included and is silent on others. The answer is `NOTHING`, not no. The other reading: by naming reported tips, it leaves the rest out.
5. **Premiums under a sickness plan.** (b)(2)(A)'s workers' compensation limit is "in the case of payments made to an employee or any of his dependents", so a payment on their behalf is excluded whether or not it is under such a law.
6. **"After the expiration of 6 calendar months" ((b)(4)).** Entered as calendar months since the last month worked; more than 6 excludes.
7. **(c)(10)(A) "other than an organization described in section 401(a)".** A 401(a) organization is taken to be outside (A), so its small payments are not excepted by it.
8. **A pay period split exactly in half ((d)).** "One-half or more" employment makes it all employment; "more than one-half" not employment makes it none. Equal halves are all employment. Both sentences agree.
9. **(n) and (c)(6).** (n) removes only the exclusion that rests on the vessel being the United States'. It is encoded as setting aside the (c)(6) facts and no other exception.
10. **(o) and a worker who is the other person's own employee.** (o)(2) covers anyone furnished by a crew leader and not treated as the leader's employee under (1), so the other person is the employer whether (1)(A) or (1)(B) failed.
11. **(r)(1) against (b).** An elective 401(k) contribution or salary-reduction pickup in a payment keeps it in wages even where another paragraph of (b) other than (1) would exclude it. The wage base still applies.
12. **Short-time compensation, (v)(3).** "Reduced by at least 10 percent" is encoded as the State program's lower limit being 10 percent exactly. A program with a higher floor might also qualify. Open.
13. **(f), administration expenses.** (f) allows "compensation (exclusive of expenses of administration)", so paying administration from the fund is not a permitted use, apart from (f)(2), which is its own use here.
14. **Late contributions with the 90 percent limit ((a)(3), (c)(1)).** Late contributions get 90 percent of what they would have *added* to the allowable credit had they been on time, so the limit is applied first. The other reading takes 90 percent of the late sum and then applies the limit, and gives more credit where on-time and late sums together pass the limit.
15. **(c)(2) is cumulative.** The 0.3 percent steps of (A) keep running in the years where (B) or (C) also applies.
16. **Rounding ((d)(6)).** A percentage exactly half way between two tenths answers `NOTHING`. In (B) the figure rounded is the percentage after multiplying by the wage fraction. (f)(5)(D), "reduced to the nearest", is read as rounding down.
17. **The additional credit and lateness.** (a)(3) speaks of credit for contributions paid, so it is not applied to the additional credit of (b). (b) is not made to depend on certification under s 3304.
18. **(f)(8)(C).** "Not below the limitation under paragraph (1)" is the greater of last year's reduction and 0.6 percent; a reduction already lower is not raised to it.

## Relation to SARA

The longlist row for SARA covers these sections and others. This encoding was written from the statute. SARA's Prolog and cases were not read. SARA rests on an earlier version of the Code (not checked here), so its expected answers were not compared.

## check.sh

13 modules, 0 errors, 0 warnings, 237 assertions satisfied, 0 failed, 0 refused (l4 1.7.122). None is meant to fail or refuse.

## Open questions

Forks 2, 12 and 14.
