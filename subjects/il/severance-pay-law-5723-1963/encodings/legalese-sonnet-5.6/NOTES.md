# Severance pay: the Law of 5723-1963 and five instruments made under it

This encoding renders the Severance Pay Law 5723-1963 and five instruments made under it in L4.
It answers whether severance pay is owed, by whom, how much, and what payments into funds replace.
It does not give the day the sum falls due: section 20 of the Wage Protection Law 5718-1958 sets that, and this encoding does not hold that Law.
The status is draft.

## Method

One agent wrote it from the six texts below, in one session, with no sub-agents and no web access.
The nouns shared with other labour-law encodings are a byte-for-byte copy (`il-work-nouns.l4`); what they lack is in `sv-nouns.l4`.
Quote lines were copied from the text files by a script and were not typed.
Every choice of reading is listed in the fork register below and was decided by Claude 2027-01-02, pending Meng's review.
No other encoding of this subject was read or copied from.

## Edition encoded

The texts are plain Hebrew from an unofficial consolidation of 1 November 2026.
They are not deposited in the subject's source records.
A quote line cites `pNNNNNN:L`, where `NNNNNN` is the page number of the text and `L` is the line of the text file.

| page id | instrument | sha256 of the text file read |
| --- | --- | --- |
| p282888 | Severance Pay Law 5723-1963 | `7b3450786075a9a297a498a9be244f2ef2ae75e9e109cebffe8b1f4968921d07` |
| p1704051 | Severance Pay (Rates for a Wage Worker) Regulations 5743-1983 | `da99a42d357410659810a9be00886096732d89531d69a970bb356b9e6ab3eb0b` |
| p282664 | Severance Pay (Computation, and Resignation Treated as Dismissal) Regulations 5724-1964 | `4b5395c94c07b649ec293f4aa167a9e67c77e5acf144b5126898d0fab462e6b1` |
| p473010 | Severance Pay (Duty to Give Notices to the Employer) Regulations 5748-1988 | `213bc786f198e136c27ac6560740af5c2cff4e8ec05a1ae285d0dffccab22159` |
| p1740053 | General approval of employers' payments to a pension fund and an insurance fund in place of severance pay, 1998 | `c6e1c197a72821d7133628ec5233ab7c11081469ec4cb120667c80bd91bac130` |
| p1740059 | Notice cancelling approvals and keeping approvals in force, 2002 | `49bd8c61ad63878e4385f09da79954faae5815e31bb67b96ee23a01fea10afb2` |

Each text file ends with the page's footnotes, and one footnote is quoted: the temporary provision on section 11(c)(5).
Section 12 was corrected in 1964, and the consolidation still prints the old words (below).
The list of amendments in the consolidation was compared with the laws published in Sefer HaChukim as held by github.com/lexifina/israel-law at commit d5e82f6532ca (newest 2 August 2026), and none that amends this law was missing; the amended words were not compared, and later amendments were not looked for.

Texts that these point to and that are not held here: deposit orders under section 21, the Wage Protection Law, the law on advance notice, any collective agreement or extension order, any individual approval, the Discharged Soldiers Law, the National Insurance Law, the Women's Employment Law, the Manpower Contractors Law, the insolvency laws, and any order extending the determining period.
Nothing in them is supplied from memory: where an answer turns on one, it is an input or the rule refuses.

## Section 12 as corrected in 1964

The consolidation still prints "בעובד במשכורת" and "בעובד בשכר".
Sefer HaChukim 412, 2 January 1964, p. 37, corrects them to "כעובד במשכורת" and "כעובד בשכר": each year of work is paid as for a salaried worker or as for a wage worker.
The encoding follows the corrected words, so it asks what most of the pay was based on in the work before 1 August 1983.
What the worker was later changes nothing, because from that day both rates are a month's pay.

One example, with work from 1 August 1973 to 31 July 1986, pay of 6,000 a month and 2,800 for two weeks.
The printed words are read here as the worker's standing at the end ruling every year.

| the worker | corrected words (encoded) | printed words |
| --- | --- | --- |
| a wage worker until August 1983, salaried at the end | 46,000 | 78,000 |
| salaried until August 1983, a wage worker at the end | 78,000 | 46,000 |

The two readings are tests in `sv-tests-sum.l4`, each named for its reading.

## Checks

Run on 2027-01-02 with `.claude/skills/encoding-a-subject/check.sh` on build 124 (`1.7.124 (main, 78e7e3b)`), the pinned main release.

- Every module: 0 errors, 0 warnings.
- Assertions: 720 satisfied, 0 failed, 0 refused.
- Duty rules: 0.
- In this folder as it stands, `check.sh` reports PASSED: 182 quote lines, 169 of them NOT COMPARED because the six texts are linked and not here.
- With the six converted texts given by `--texts`, it reports PASSED: 182 quote lines, none left uncompared.
- A control on a throwaway copy, with three letters added to one quote line, reports that quotation as held by no text.

The same `.l4` files also run on build 128 with 720 satisfied and no errors or warnings; `check.sh` fails that run on one item only, that the repository checks with build 124.

Each of the six texts has a record in `registers/source-bundle/`. The converter they name, `hewiki_openlaw.py` version 1, is not yet a file under `docs/source-record/converters/` here: it is being added separately.

The published minimum-wage figures copied here run from 1 April 2025, so the floor of section 13B refuses for a last day of work before that (other than 1987-88) unless the monthly minimum wage is given.

## Files

- `il-work-nouns.l4`, `sv-nouns.l4`: the nouns.
- `sv-right.l4`: the right, continuity, the worker who died, and what takes the right away.
- `sv-sum.l4`: the sum.
- `sv-grounds.l4`: how the work ended, the grounds on which nothing is owed, who pays, and where the money of a worker who died goes.
- `sv-how-much.l4`: how much is owed, starting from the right, with the sums under each reading where the words leave it open, and what the answer says about the minimum wage and pay by the hour.
- `sv-funds.l4`: payments into funds, deposit and priority.
- `sv-seat-facts.l4`: builders that the two seat files share.
- `sv-seat.l4`, `sv-seat-employer.l4`: the two seats.
- `sv-test-facts.l4` and `sv-tests-*.l4`: the cases.
- `mw-il32-nouns.l4`, `mw-s1-definitions.l4`, `mw-il32-published-figures.l4`: copied modules (below).

## Seats

The first seat is a worker whose work ended, and the family of a worker who died (`sv-seat.l4`).
The second is the employer's payroll clerk with the same questions (`sv-seat-employer.l4`).
Each has thirteen questions: a plain yes or no on entitlement; whether severance pay is owed and who pays it; how much is still owed; how much the fund payments replace; whether a resignation counts for health, for the care of a child, for a move of home, or for another reason; from which day a father who resigned may have the sum; whether a person is among those who get the sum of a worker who died; whether the money of a worker who died is paid to the family or deposited at the labour court; when it is due; and whether a settlement or receipt takes effect.
The questions about the due date answer with a sentence saying that the date is not here.
The question about how much starts from the same rule as the question about whether it is owed.
It gives 0 only where the Law itself leaves nothing due from anybody (F33), and then lists why, points to a fund where the facts tell of payments into one, and says what the 0 leaves open.
Where an agreement or order takes the place of the Law's sum it refuses and says where to look.
Where a pension from the employer takes the place of severance pay it says so and whom to ask.
Where a sum is owed it names who pays it and, after a death, to whom, and says apart what payments into a fund take the place of.
It also says when pay was raised to the minimum wage (with the figure used and the day it was taken for), when the regulations give no method for pay by the hour, day or week, and, where the words leave the sum open (F29), the figure under each reading.
A sum that a contract, agreement or custom gives, which the Law does not take away, is the answer where nothing is owed under the Law, and is named as coming from there.

No question carries `@export`.
The encoding guide, section 3, rule 1, asks for a fresh reader to find nothing in a question before it is published, and no such reader has read these.
Each carries a `-- publish as: @export` comment with the title it would take.

The main questions take what happened, as a letter or the event shows it, and for a resignation the reason in plain words.
For a reason with conditions the person first asks the question about that reason and gives its answer; without it the main question refuses and says what is missing.
Retirement age and the ban on dismissing bereaved families need no second question.
A fact that the person does not know is not guessed: a collective agreement may be answered "not known", and other facts refuse where the text turns on them.

## Coverage

A disposition is `encoded`, `inert` (quoted or noted, not operative), `out-of-scope` or `deferred`.

### Severance Pay Law (p282888)

| provision | condition, exception or limit | disposition |
| --- | --- | --- |
| 1(a) | one year of continuous work, or for a seasonal worker two seasons in two consecutive years | encoded |
| 1(a) | one employer or one workplace | encoded: the first day given is the day that work began |
| 1(a) | dismissed; paid by the employer who dismissed | encoded |
| 1 "season" | three consecutive months in a year, at least 60 days worked | encoded |
| 1(b) | moved between workplaces of one employer and the employers at the present one were replaced: the previous employer pays up to that day | encoded |
| 1(b) | written undertaking by the new employer: the previous one is exempt and the earlier time counts | encoded |
| 2(1) | military service, partial service, reserve service keep the work continuous; not career service whose return conditions were not met | encoded; those conditions are an input |
| 2(2)-(8), (10) | rest days and holidays, annual leave, paid and unpaid leave, strike or lockout, accident or illness, mourning, emergency labour training | encoded |
| 2(9) | a passing break without severing the relationship, or a severing of at most six months | encoded |
| 3 | dismissal shortly before the end of the first year is deemed to avoid payment unless the contrary is proved | encoded; "shortly before" and the proof are inputs |
| 4 | employer died or went bankrupt; a corporation wound up or struck off | encoded |
| 5(a) | survivors: spouse, including a known partner living with the worker, and dependent child | encoded |
| 5(a) | failing them, children and parents mainly supported by the worker, and siblings living in the home 12 months and wholly supported | encoded |
| 5(b) | paid to others than spouse or dependent child: deposit at the regional labour court, which divides | encoded; the division is the court's |
| 5(b1)(1) | definitions and the determining period from 7 October 2023 | encoded; the day the declaration ended is an input |
| 5(b1)(2)-(3) | death in that period: pay to spouse and dependent child; failing them, heirs | encoded |
| 5(b1)(4) | extension by order, at most 12 months in all | encoded as an input day, limited to 12 months |
| 5(c) | not part of the estate | encoded |
| 6 | resignation for the health of the worker or a family member, with sufficient reason | encoded; sufficiency is an input |
| 7(a) | woman, within nine months of birth, to care for the child | encoded |
| 7(a)(1)-(3) | adoption under 13 with notice; surrogacy as intended parent; foster child not above ten with the counsellor's certificate | encoded |
| 7(b)(1)-(3) | a man: partner employed six months; sole custody or sole care; partner self-employed twelve months who did not stop | encoded |
| 7(c) | only one of the two partners | encoded |
| 7(d)-(e) | powers to make regulations on notices and on self-employment | notices encoded (p473010); the self-employment regulations are not held, so it is an input |
| 7A | stay of at least 60 days at an approved shelter just before | encoded; approval is an input |
| 8(1)-(3) | move for marriage; to an agricultural or development locality; other prescribed reasons | encoded with regulation 12 |
| 9(a) | end of a fixed term is a dismissal unless an offer to renew; a refused offer is a resignation | encoded |
| 9(b) | offer at least three months before the end | encoded |
| 9A(a) | definitions by the Manpower Contractors Law | out-of-scope: not held; that the parties are such is an input |
| 9A(b) | contractor replaced and the worker moves to the new one: the old one pays, even if it offered other work | encoded; the offer is not an input and changes nothing |
| 9A(c) | section 1 and section 12A of the Manpower Contractors Law are kept | section 1 applies as above; 12A out-of-scope, not held |
| 10 | repealed | inert |
| 11(a) | substantial worsening of conditions, or other circumstances | encoded; substantial and unreasonable are inputs |
| 11(b) | seasonal worker, three seasons, not promised continuous work | encoded |
| 11(c)(1), (2), (4) | resigned shortly before and because of: regular service; civil service of six months; volunteer service of six months that deferred regular service | encoded |
| 11(c)(3) | deleted | inert |
| 11(c)(5) | national-civic service of six months; a temporary provision until 31 August 2026, and after that day only for service begun before it | encoded; the day the service began and the day of resignation are inputs |
| 11(d) | elected head or deputy paid from the authority's funds; not if the employer agreed in writing to unpaid leave | encoded |
| 11(e) | resignation at retirement age; a fund sum from the employer's payments may be set against or take the place of the pay | encoded |
| 11(f) | resignation while dismissal is forbidden under section 32B of the Fallen Soldiers Families Law | encoded; that the period applied is an input |
| 11A(1)-(3) | police or prison enlistment: six months served; or ended on a ground giving severance pay; or found unsuitable, unless the circumstances would give no retirement compensation | encoded |
| 12(a) | a month's pay a year for a salaried worker, two weeks' for a wage worker; part years in proportion; seasonal parts count without making a year | encoded as corrected in 1964: each year by what the worker was in it; see the regulations of 1983 |
| 12(a) | salaried means most pay is set by the month or longer | encoded as an input |
| 12(b) | power to raise the wage worker's rate | inert; used by p1704051 |
| 13 | power to prescribe components, method and breaks | inert; used by p282664 |
| 13A | temporary cut under a collective agreement is disregarded | encoded |
| 13B | pay not below the minimum wage for the share of a position | encoded |
| 14 | fund payments replace severance pay only as a collective agreement says or the minister approved, and to that extent | encoded |
| 15 | a pension from the employer under a law takes the place of severance pay | encoded |
| 16 | agreement may deny or reduce where the circumstances justify dismissal without pay | encoded; the share left is an input |
| 17 | labour court, where the branch has no agreement | encoded; the share left is an input |
| 18 | certificate that an agreement applies is decisive | encoded |
| 19 | priority right to return after cutbacks: agreements govern | deferred: the agreements are not held, so the rule refuses |
| 20 | agreement may set ways of paying, including deposits | encoded |
| 21-22 | deposit orders and their contents | out-of-scope: no order is held |
| 23 | regulations on deposited money | out-of-scope: a power, and no such regulations are held |
| 24 | collection of deposits as a tax | out-of-scope: collection machinery for orders not held |
| 25 | deposit within 42 days of the pay; extension of at most three months | encoded as a date |
| 26(a)(1) | not returnable, chargeable or attachable, with its proviso | encoded |
| 26(a)(2) | not the employer's assets on death, bankruptcy or winding up while claims are unpaid | encoded |
| 26(b) | interest and linkage too | encoded |
| 27 | priority, severance pay and wages together at most 150 percent of the largest wage put first | encoded; that largest wage is an input |
| 27 | priority also on winding up a cooperative or Ottoman society | inert: no figure or condition |
| 28 | agreement that pay includes severance pay: express, approved, and no collective agreement requiring it | encoded |
| 29 | settlement or receipt effective only if written and express | encoded |
| 30(a) | the State as employer is like any other | inert |
| 30(b)(1)-(4) | police and prison staff: no sections 2(6), 8, 17; section 3 exception; changes under service rules; standing orders for the agreement | encoded |
| 31(a) | better rights under law, agreement, contract or custom are kept | encoded: the larger sum is an input |
| 31(b) | rights that depend on seniority are kept | encoded |
| 32 | duty to consult before regulations | out-of-scope: binds the minister's rule-making, not these seats |
| 33 | the minister carries out the Law | inert |
| 34 | in force on 1 January 1964 | encoded |

### Rates regulations 1983 (p1704051)

| provision | condition, exception or limit | disposition |
| --- | --- | --- |
| 1 | a month's pay for each year, for work from commencement on, for a wage worker | encoded; the work is split at that day |
| 2 | commencement 1 August 1983 | encoded |

### Computation regulations 1964 (p282664)

| provision | condition, exception or limit | disposition |
| --- | --- | --- |
| 1(a) | the components: basic, seniority, cost of living, family | encoded |
| 1(b) | departmental or professional supplement is part of basic pay | encoded |
| 1(c) | pay not paid by these components: ordinary pay without additions | encoded |
| 1A | one position only | encoded |
| 2 | the agreement's method; for the time after 1 January 1964 the pay on the eve, before it at least 80 percent | encoded; the agreement's figures are inputs |
| 3 | certificate that an agreement applies is decisive | encoded |
| 4 | no agreement: last pay; before 1964 the average with the cost of living rate, at least 80 percent of the last pay | encoded |
| 5(a)-(b) | cost of living of a later day where the right is conditional or put off | encoded as an input supplement |
| 5A(1)-(2) | unpaid leave by law, or otherwise | encoded |
| 6 | a temporary change is disregarded | encoded |
| 7 | full and part time, each period in proportion | encoded |
| 8 | a cut in pay: the earlier pay for the earlier time | encoded |
| 9 | output, piece or turnover pay: average of the last twelve months | encoded |
| 10(1) | military service, and full career service, not counted | encoded |
| 10(2) | partial service over 120 days | encoded |
| 10(3) | unpaid leave over 14 days a year, except with a birth payment | encoded |
| 10(4) | accident or illness, except paid days up to 30 a year carried over | encoded |
| 10(5) | temporary breaks over 7 days a year | encoded |
| 11 | who is a family member for section 6 | encoded |
| 12(a) | marriage: new home at least 40 km from the old, by road, and further from work | encoded |
| 12(b) | agricultural or development locality: six months lived there; both terms defined, with a list | encoded; the list of localities as printed |
| 12(c), (e) | spouse in career military service, police or prison service transferred: 40 km and further from work | encoded |
| 12(d) | approved settlement or outpost, six months lived there | encoded |
| 12(f) | spouse abroad over six months for a listed body, and unpaid leave refused | encoded |
| 12(g) | divorce: 40 km and six months | encoded |
| 12(h) | spouse's government unit moved to Jerusalem, at least 40 km from the old home | encoded |
| 12(i) | spouse moves workplace and home, both at least 40 km away; further from work; six months | encoded |

### Notices regulations 1988 (p473010)

| provision | condition, exception or limit | disposition |
| --- | --- | --- |
| 1 | written notice before resigning under section 7(b), signed by both, or by the worker alone in one case, in the form in the Schedule | encoded; the one case is read as the child in the worker's sole custody or sole care (decided by Claude 2027-01-02, pending Meng's review); the form's wording is not checked |
| 2 | medical certificate where the partner's disability or illness is the reason | encoded |
| 3 | severance pay under section 7(b) only after 15 days from compliance | encoded |
| 4 | customary advance notice is not affected | inert: advance notice is another law, not encoded |

### General approval 1998 (p1740053) and notice 2002 (p1740059)

| provision | condition, exception or limit | disposition |
| --- | --- | --- |
| approval, opening | payments from publication replace severance pay for the pay and time they were made on | encoded |
| approval, opening | payments split between a pension fund and an insurance fund | deferred: no rates are given for a split, so the rule refuses (F30) |
| (1)(a) | pension fund: 14 and a third; or 12 with 2 and a third besides; 12 alone replaces 72 percent | encoded |
| (1)(b)(1) | insurance fund: 13 and a third with disability insurance at the lower of the needed rate and 2.5 percent | encoded |
| (1)(b)(2) | 11 percent with disability insurance replaces 72 percent; with 2 and a third besides, 100 percent | encoded |
| (2) | written agreement within three months: consent naming payments and fund, with the approval's text | encoded |
| (2) | waiver of refunds, except on a court's denial under sections 16 or 17 or a withdrawal on no entitling event | encoded |
| (3) | nothing is taken away for pay above the exempted pay | encoded |
| notice (1) | individual approvals given by 30 June 1998 end on 1 June 2002 for workers not acted on by then | encoded |
| notice (2) | a change of pension fund after 1 January 1995 does not end an approval | encoded |

No rule is written as `PARTY ... MUST`.
The Law states severance pay as a right to a sum, its due date is in a law not held, and the one dated duty (section 25) turns on an order that is not held, so it is given as a date.

On 2 January 2027 nine prepared questions on severance pay were put to this encoding by a helper who saw no answers: the seven that the text settles and that could be put all agreed with answers written from the Hebrew text alone; what the other two showed has been mended. The questions and answers were written by a model, not by a lawyer.

## What the texts turn out to say

1. The rates regulations raise a wage worker's rate only for work from 1 August 1983, so one period of work can be paid at two rates.
2. The breaks that do not count in the sum (regulation 10) are a different list from the breaks that leave the work continuous (section 2).
3. The general approval's percentages are written with thirds, so a figure written as 14.33 falls short of 14 and a third.

## Fork register

Each was decided by Claude 2027-01-02, pending Meng's review.

| # | question | reading taken | other reading |
| --- | --- | --- | --- |
| F1 | Section 14 names the collective agreement; does an extension order count? | yes | only the agreement |
| F2 | Two routes under section 14 apply at once | the larger share | add them, or the later one |
| F3 | Are the approval's thirds exact? | yes; a seat input lets a person say that 14.33, 13.33 and 2.33 stand for the thirds | two-decimal figures suffice |
| F4 | The three months for the written agreement run from | the later of the first payment and publication | the first payment |
| F5 | Replacement is measured by | share of the pay and time of each stretch | the money in the fund |
| F6 | The minimum wage of section 13B | the adult monthly figure in force on the last day, times the share of a position | a youth figure, or the figure of each period |
| F7 | Last day before 1 April 1987 | no floor | refuse |
| F8 | An agreement figure under regulation 2 | replaces the composition of regulation 1 | the components still limit it |
| F9 | Whether an agreement applies is not known | compute as if none, but refuse for time before 1964 | refuse always |
| F10 | A smaller part of a position | is regulation 7, not a cut under regulation 8 | a cut |
| F11 | Breaks | do not overlap | merge them |
| F12 | Days left out under regulation 10 | each is one day of the year of work it falls in | 365 days make a year |
| F13 | Allowances in a part year | in proportion | whole |
| F14 | Birth-payment and paid sick days | are the first days of the break | any days of it |
| F15 | A birth and parenthood period | is leave given by law for section 2 | not a break section 2 lists |
| F16 | Seasonal worker | days of the seasons over 365, without regulation 10 | anniversaries, with regulation 10 |
| F17 | Years of work | by anniversaries of the first day | days over 365 |
| F18 | "Lives with the worker and whose main support is on the worker" in regulation 11(4) goes with | both: where they part, no single answer is given and each is named: a grandchild, a grandparent and a parent of the spouse alike (נכדו של העובד, סבו או הורה של בן־זוגו הגר עם העובד ועיקר כלכלתו עליו) | or with the parent of the spouse only |
| F19 | "Within nine months" in section 7(a) (תוך תשעה חדשים מיום שילדה), for a resignation on the very day nine months later | both: where they part, no single answer is given and each is named: that day is within the months | or the months end before it |
| F20 | A foster child "whose age does not exceed ten" (ילד שגילו אינו עולה על עשר), past the tenth birthday | both: where they part, no single answer is given and each is named: ten in whole years does not exceed ten | or a child past the tenth birthday exceeds ten |
| F21 | Notice given after resigning | no entitlement under section 7(b) | entitlement 15 days after the late notice |
| F22 | An offer "at least three months before" | delivered no later than three months before the last day | 90 days |
| F23 | Does section 3 (פיטורים סמוך לפני סוף שנת עבודה ראשונה) reach an end that the Law only treats as a dismissal: a contract that ran out, an employer who died, went bankrupt or was wound up (כאילו פוטר, sections 4 and 9)? | both: where they part, no single answer is given and each is named: it speaks of a dismissal only (a resignation treated as a dismissal is read this way only) | or it reaches those ends too |
| F24 | The year of work | is also needed where the worker died or enlisted in the police | not needed there |
| F25 | Change of employers without a move of workplace | is not itself a dismissal by the previous employer | it is |
| F26 | Death in the determining period with no spouse or dependent child | heirs, even where a dependent parent survives | the other survivors of section 5(a) |
| F27 | Section 12(a) as gazetted in 1964 reads "כעובד במשכורת" and "כעובד בשכר"; the consolidation prints "בעובד במשכורת" and "בעובד בשכר" | the corrected words: each year by what the worker was in it (decided by Claude 2027-01-02, pending Meng's review) | the printed words: the standing at the end rules every year |
| F28 | National-civic service begun on or after 31 August 2026, after a resignation made on or before that day (section 11(c)(5) and the temporary provision: שהתחיל את שירותו לפני המועד האמור) | both: where they part, no single answer is given and each is named: only a service begun before that day is covered; a service begun on 31 August itself is not "before" it | or a resignation made while the paragraph was in force stays covered, once six months are served |
| F29 | Dismissed shortly before the end of the first year, nothing proved (section 3): how much is owed? Section 3 says "ואין פיטורים כאלה פוגעים בזכות הפיצויים" | none taken: the sum question gives a figure for each reading and no single one | (a) a whole year's pay, as section 3 keeps the right and regulation 1 of 1983 gives "שכר חודש אחד לכל שנת עבודה"; (b) the share of the year worked; (c) nothing by section 12(a), which gives a proportional sum for "חלק של שנה שלאחר שנת עבודה מזכה את העובד בפיצויים יחסיים" (for a seasonal worker the section gives the share even where the periods do not make a year, so no reading is left open there) |
| F30 | An employer who paid into a pension fund and an insurance fund at once: on which pay is each fund's rate tested? The approval speaks of "השכר שממנו שולמו התשלומים האמורים" | none taken: the rule refuses | (a) each fund's rate is tested on the part of the pay that went to that fund; (b) each fund's rate is tested on the whole pay |
| F31 | Pay by the hour, day or week: how is a month's pay reached? Regulations 282664 give no method (regulation 9 covers output, piece and turnover pay only) | the amounts entered as paid for the last month, with a statement in the answer that no factor was applied | a factor of days or hours a month, or an average over a longer time; none is applied |
| F32 | The minimum-wage floor for a part of a position, for pay by the hour: a full month is 182 or 186 hours | not decided here: the answer takes the part of a position as entered and says when the floor depends on that number | 182 hours; 186 hours |
| F33 | When does the question "how much am I still owed" answer 0? | 0 is answered only where nothing is due from anybody; the kinds of ground are listed below | 0 wherever the employer who is asked owes nothing under the Law |
| F34 | Do the cuts of sections 16 and 17 reach an end that is treated as a dismissal, such as a death or a resignation for health? | both: where they part, no single answer is given and each is named: yes, the Law treats it as a dismissal (כאילו פיטר אותו, כאילו פוטר) | or no: they speak of a worker who was dismissed (אם פוטר בנסיבות, פיטוריו של עובד) |
| F35 | Is an offer on worse terms an offer "to renew the contract" (לחדש את החוזה, section 9)? | both: where they part, no single answer is given and each is named: yes, and refusing it counts as resigning | or no, and the end of the term counts as a dismissal |
| F36 | "Resigned within nine months" (התפטרה): which day, where a letter was given before it took effect? | both: where they part, no single answer is given and each is named: the day of the letter | or the day the resignation took effect |
| F37 | The days that regulation 10(3) and (5) allow "for a year of work" (לשנת עבודה) | both: where they part, no single answer is given and each is named: each year of work has its own days | or the days of all the years are added up |
| F38 | A year of work is done, but less than a year counts for the sum (section 12(a): חלק של שנה שלאחר שנת עבודה) | none taken: the three figures of F29 are given | a whole year, the share counted, or nothing |
| F39 | A stretch of the work ended and was paid for in full, and the work went on at the same workplace | both: where they part, no single answer is given and each is named: one stretch (אצל מעסיק אחד או במקום עבודה אחד), and what was paid is taken off | or a new count begins after the paid stretch, for the right and for the sum |
| F40 | "Six months" in the new home (regulation 12), where they were not all in a row; regulation 12(d) says in a row (רצופים) and is read so | both: where they part, no single answer is given and each is named: months in a row | or months lived there in all |
| F41 | The family does not know whether the declaration of a special situation has ended (a fact, not a reading) | where the answer turns on it, it is asked for | none |
| F42 | A seasonal worker who worked a year without a break and not two seasons (section 1(a)) | both: where they part, no single answer is given and each is named: two seasons are needed (ובעובד עונתי שתי עונות בשתי שנים רצופות) | or a year of continuous work is enough for anyone (מי שעבד שנה אחת ברציפות) |

### F33: what the answer is, ground by ground

| ground, and where the text is | kind | the answer on how much |
| --- | --- | --- |
| The way the work ended is not one that the Law treats as a dismissal (sections 6 to 11E) | nothing due under the Law | 0, with why |
| Less than a year, or two seasons, and section 3 does not apply (section 1(a)) | nothing due under the Law | 0, with why |
| The notices that section 7(b) asks for were not given | nothing due under the Law | 0, with why |
| A labour court fixed that the dismissal gets nothing (section 17) | nothing due under the Law | 0, with why |
| Nobody listed in section 5 can take a dead worker's severance pay | nothing due under the Law | 0, with why |
| A collective agreement or service rules leave no share (sections 16 and 30(b)(4)) | an agreement decides | refused, with where to look |
| A written agreement that the minister approved puts severance pay inside the pay (section 28) | an agreement decides | refused, with where to look |
| A priority right to come back (section 19) | an agreement decides | refused, with where to look |
| A collective agreement sets how severance pay is paid (section 20) | an agreement decides | refused, with where to look |
| A collective agreement settles how the pay is computed and its figure is not given (regulation 2 of 282664) | an agreement decides | refused, with where to look |
| Payments into a fund take the place of some or all of the sum (section 14) | a fund pays in the employer's place | what the employer still owes, which may be 0, with the part the fund takes the place of and "ask the fund" |
| A pension from the employer takes the place of severance pay (section 15) | a pension comes instead | 0 as severance pay, and whom to ask for the pension |
| A change of employers with no written promise (section 1(b)) | another employer owes it | the sum, naming the previous employer |
| The contractor's engagement ended (section 9A) | another employer owes it | the sum, naming that contractor |
| A change of employers where the new employer promised in writing (section 1(b)) | another employer owes it | refused, naming the new employer: nothing is paid at the change |
| The worker died (section 5) | somebody else receives it | the sum, naming the survivors, the labour court or the heirs |

A share below one and above zero, fixed under section 16 or 17, is applied to the Law's sum as the person gives it.
Where the facts give both a ground under the Law and an agreement's ground, the answer is 0 with both.
Where a contract, agreement or custom gives a sum and nothing is owed under the Law, that sum is the answer.
A 0 is an answer under the Law alone on the facts told.
Section 31(a) keeps what a law, collective agreement or contract gives, and what a custom gives for section 12; the answer does not test which of these a told sum comes from.

## Open questions and what is needed before relying on it

- An independent reader has not read the encoding or its questions, and no separate test pass has been made.
- The minimum-wage figures cover only 1 April 2025 to 31 March 2027; earlier and later dates need the figure given.
- The agreements that sections 16, 19, 20 and 31(a) point to change answers and are not held.
- Sections 16 and 17 speak of a dismissal; the share a person gives is applied however the work ended, and the input asks about "a dismissal like this".
- Section 20 of the Wage Protection Law (the due date and the addition for delay) needs its own encoding joined to this one.
- A change between salaried and wage worker within the time before 1 August 1983 is not asked: one basis is taken for all of it.
- Split fund payments (a pension fund and an insurance fund together) need a ruling (F30).
- The sum where less than a year was worked and only section 3 gives the right needs a ruling (F29).
- How many days before the end of the first year is "shortly before": the Law gives no number, and the person must judge it.

## Copied modules

Copied byte for byte from `subjects/il/minimum-wage-law-5747-1987/encodings/legalese-2026-10-il-32/` at commit `4dc4f035bc0422e850a441755930acf0474e9e4e`.
Only `the full monthly minimum wage of an employee aged 18 or over on` is used.

| file | sha256 |
| --- | --- |
| `mw-il32-nouns.l4` | `a85b63588d9312203b8b5637dfa9d50bffe3925c1cd98e8b9f1783fb67abe46b` |
| `mw-il32-published-figures.l4` | `a04f819d45e607e3ce5e78dfd8d9dfb8a5ea9fefffac5204cde4fc8b16cd6d28` |
| `mw-s1-definitions.l4` | `b0f184abae45132572a2ef913fe171ab26a3171088c090d2615a73e8ac331742` |
