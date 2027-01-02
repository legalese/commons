# The Annual Leave Law 5711-1951 and six instruments under it, in L4

The Annual Leave Law 5711-1951 (חוק חופשה שנתית) and six instruments made under it were read as a whole: the longer-leave regulations 5724-1963, the leave register regulations 5717-1957, the notice on who must keep a register (1957), the regulations on another way of paying 5731-1971, on the use of leave fund money 5724-1964 and on leave funds 5711-1951.
The provisions on leave, pay, payment in place of leave, the leave register and offences are encoded.
How leave funds are set up, run and supervised is not (sections 18 to 25; leave funds regulations 1 to 14), and of the regulations on the use of leave fund money nothing is encoded.
It answers whether a worker has annual leave and how many days, what is paid for them, what is paid when the work ends or in place of leave, and when and how leave is taken.
Other regulations and orders made under the Law are not held and not encoded.
Nothing here is legal advice, and nobody has reviewed it (see "Not reviewed").

## Seats

- **The worker** (`al-seat.l4`) and **the employer's payroll clerk** (`al-seat-employer.l4`): the same ten questions, in the words of each seat.
  Each case of one seat has its mirror in the other, with the same facts and answer.

Both pass plain facts to `al-facts.l4`.
For questions 1 to 5 it first works out where the worker stands, on each reading (`where the worker stands`), and every number and sum starts from it.
Questions 6 to 10 do not ask for it.

**No question is published yet.**
Each carries its `@export` line as a comment (`-- publish as:`), to be added once a reader who did not make the latest changes has put cases to the question and found nothing wrong.

### The questions and what they ask

"The facts of the job" are: on what basis the pay is set, and whether any part is by the hour, day, week or piece, or by the month or longer; the day the employment began, began again and had earlier ended; the last day; the year asked about and, if known, which year of work with the employer it is; the days actually worked in it and the days of work in a week; the longest run of days of work, whether an earlier employment there reached 75 days in a row, and the days on the calendar of the run; a written contract over 74 days; agriculture paid only in kind; casual work and whether it is for the employer's business; a crew, and whether a direct engagement would have made an employee; work on the 1963 list and the days at it in the year after; whether anything gives more than the Law.

| question | asks |
|---|---|
| 1 whether there is annual leave, and how many days | the facts of the job |
| 2 how many days are left | the facts of the job; the days of that year given, outside and inside a notice of dismissal, and the notice; for each of the two years before, the days worked, the days given and any number said to be left; days agreed to be carried; days said never given of still earlier years; listed work two and three years back; how the days were counted; in a week of fewer than six days, how many of the days were the other day off; the balance on the payslip |
| 3 leave pay for a leave | the facts of the job; the pay (three monthly payslips, or the pay of the three months before; the fullest quarter where a month was not full; a stated pay for one day; an approved agreement); the days of the leave, those that do not count, those given before and those carried; the first day; in a week of fewer than six days, how many of the days were the other day off; paid work during the leave, whether regular and on how many days; the day of asking |
| 4 money for leave not taken | the facts of the job, without the year asked about; the pay; the facts of question 2; the day of asking |
| 5 payment in place of leave | the facts of the job that do not turn on a year; the wages payslip by payslip, the overtime and expense sums among them, whether they are paid through the payments section; the day of asking |
| 6 which days of a leave count | the days the leave was set for; those of reserve duty, holidays, a birth and parenthood period, illness or accident, mourning, strike or lockout and notice; 1 May; the first day; the last day of employment; the week, and in a week of fewer than six days how many of the days were the other day off |
| 7 by when leave is given and what is carried over | the year the leave is for, the day the employment began, listed work, the days of leave for the year and those taken, how they were counted, the employer's consent |
| 8 a day of the worker's choosing or a listed day | the year, the day wanted and the day the employer was told, days already taken, the listed day, the relationship, whether the workplace works that day |
| 9 warning of the date of leave | the days in that part of the leave, the day the date was fixed, the first day |
| 10 by when leave pay is paid | the usual pay day, the first day and the days of the leave, whether payment before the leave was asked |

The answers to questions 1 to 5 say that a day of leave is not a working day: at most one weekly rest day in each seven is included, and in a week of fewer than six days of work the Law does not say whether the other day off counts.
Where fewer than six days are entered, both readings of the other day off are shown (questions 1 to 4 and 6; question 7 only says that there are two).
For the forks marked "both shown" in the fork register, where the two readings differ on the facts given, no single figure is given: each reading is listed with its words, its own steps, who owes, and what it gives; what is the same on every reading is said once.
For the forks marked "one taken" the answer follows one reading, and only for F11, F12, F13, F14 and F15 (leave pay) does it tell the person that there is another.
Where the readings give the same days of leave and differ only in the working days those come to, the days are given and each reading is listed.
0 is answered only where the Law itself gives nothing on the facts (see "When the answer is 0").

### The two years before the year asked about

Questions 2 and 4 work out the days of each of the two years before from the days worked and the days of leave given in it, by the same rules as for the year asked about.

- A number of days that the person or a payslip gives is only set beside what is worked out, and the answer says where they differ; without the days worked and the days given, no figure is given.
- A year about which nothing at all is entered is taken as settled, and the answer says so and names the year.
- One of the two facts without the other asks for both.
- On the reading that only claims in time are due, of the year two before only the days said to have been agreed to be carried count; a number agreed that is larger than what is left of that year is turned back.
- Days of years three or more before are never added on a number alone: on the reading that only claims in time are due they do not matter, and on the other there is no figure.
- On work on the 1963 list, the days at it two and three years back are asked where an earlier year turns on them.

## Files

| file | what it holds |
| --- | --- |
| `il-work-nouns.l4` | shared vocabulary for the Israeli work laws, copied byte for byte |
| `al-nouns.l4` | the further nouns; declarations only |
| `al-days.l4`, `al-longer.l4` | sections 1 and 3; the longer-leave regulations |
| `al-temporary.l4` | sections 4, 15, 16 and 34; the regulations of 1971; leave funds regulations 15 to 17 |
| `al-taking.l4` | sections 5 to 9 and 32, the Schedule |
| `al-pay.l4`, `al-scope.l4` | sections 10 to 14 and 17; sections 2, 31, 35, 38 and 39 |
| `al-enforcement.l4` | sections 26 to 30, the register regulations and the notice |
| `al-facts.l4`, `al-seat*.l4` | plain facts to records, and the two seats |
| `al-fixtures.l4`, `*-tests.l4` | made-up facts and cases |
| [`READER-CASES.md`](READER-CASES.md) | ten stories of an independent reader, to put to the questions again after a change of words |

## The text encoded

Unofficial Hebrew consolidations from Hebrew Wikisource as they stood on 1 November 2026: pages 284196 (the Law), 321065, 1726065, 1726074, 1726061, 1726058 and 1726040.
Quote lines read `-- src:p<page>:<line> | words`; line numbers are those of the plain text of each page.
Texts of earlier versions are not held.
The seats round a sum of money to the nearest agora, and days of leave are whole days; the fines of section 28 are stated in pounds, as the text states them, and nothing is converted.
When a payment is late belongs to the Wage Protection Law 5718-1958, encoded separately.

The list of amendments in the consolidation was compared with the laws published in Sefer HaChukim as held by github.com/lexifina/israel-law at commit d5e82f6532ca (newest 2 August 2026), and none that amends this law was missing; the amended words were not compared, and later amendments were not looked for.
The regulations and the notice were not part of that comparison.

## Coverage

Disposition: **encoded** (a rule decides it), **input** (the person states it), **not held** (left to regulations or an order that are not here), **inert** (no answer turns on it), **out-of-scope** (with the reason).

### The Law (p284196)

| provision | condition, exception or limit | disposition | where |
| --- | --- | --- | --- |
| 1 | "the leave", "labour inspector", "leave fund" | inert | defined words, used by later sections |
| 1 | wage worker: pay wholly or partly not by the month or longer | encoded | `the worker is a wage worker for annual leave` |
| 1 | year of work: twelve months from 1 January | encoded | `the year of work in which the day falls`, `the number of the year of work` |
| 2 | every worker is entitled to leave | encoded | `the worker is entitled to days of leave under this Law` |
| 3(a)(1),(3)-(5) | 16 days in years 1 to 5; 18; 21; then one more a year up to 28 | encoded | `the days of leave section 3(a) gives for a year of work` |
| 3(a)(2) | deleted (editors' note to line 25) | inert | |
| 3(a) | the Minister may set longer leave by regulations | encoded | the longer-leave regulations |
| 3(a) | at most one weekly rest in each seven days of leave | encoded | `the most weekly rest days that the days of leave include` |
| 3(b) | tie all year: full days at 200 days worked; else in proportion, part day dropped | encoded | `the days of leave under section 3(b)` |
| 3(c) | tie part of the year: the same with 240 | encoded | `the days of leave under section 3(c)` |
| 4(a) | no section 3 for a wage worker under 75 consecutive days, over one or two years | encoded; an earlier employment there of 75 days is read both ways (F27) | `section 3 does not apply to the worker` |
| 4(b)(1)-(8) | breaks that keep days consecutive | encoded | `the break leaves the days of work consecutive` |
| 5(a)(1)-(7) | days not counted as leave, notice over 14 days | encoded; 1 May and the days of a long notice are read both ways (F10, F30) | `the days that section 5(a) does not count as leave` |
| 5(b) | the leave stops and is made up in the same year | encoded | `the days of leave still to be made up` |
| 6(a) | last month of the year or the following year | encoded | `section 6(a) allows the leave for that year to be given on the day` |
| 6(b) | a day of choice and a listed day, 30 days' notice; section 5 unaffected | encoded | `the worker may take a day of leave on a day they choose`, `... on a listed day`, `the chosen day counts as a day of leave` |
| 6(c) | order adding listed days | not held | the Schedule as it stands |
| 7(a) | no accumulation, except after at least 7 days with consent, into two following years | encoded | `the days of leave that may be carried over` |
| 7(b) | regulations may forbid accumulation | encoded | regulation 5 of 1963 |
| 8 | continuous; split by consent and committee approval, one part of 7 days | encoded | `the leave may be given in these parts` |
| 9(a),(b) | start fixed 14 days ahead and recorded; not for parts under 7 days | encoded | `section 9(a) was observed in fixing the start date`, the duty to record |
| 10(a) | the employer pays the ordinary wage for the days | encoded | `the leave pay` |
| 10(b)(1) | pay by the month or longer: what would have been received | encoded (the sum is an input) | `the leave pay under section 10(b)(1)` |
| 10(b)(2) | wage worker: quarter / 90, or fullest quarter at the worker's choice | encoded; where a month is said not to be full and the fullest quarter is higher, both sums are shown (F21) | `the leave pay under section 10(b)(2)` |
| 10(c) | what counts; approved agreement; expenses | encoded; the agreement not held | `the pay counted under section 10(c)` |
| 11 | by pay day; two days before for 7 days or more on demand | encoded | `the latest day for paying the leave pay` |
| 12 | regular work for pay during leave loses leave pay; recovery | encoded; where the work was on part of the leave, read two ways (F24) | `the worker has lost the right to leave pay`, `the leave pay under one reading` |
| 13 | redemption when work ends before leave due was given | encoded | `the leave redemption`, `the days of leave due and not given when the work ended` |
| 14(a) | supplementary rules on the ordinary wage | not held | |
| 14(b) | a labour court decides differences | encoded | `a regional labour court decides the difference` |
| 15(a) | 4 percent, 1 to 74 days, no written contract over 74 days | encoded | `payment in place of leave is due under section 15(a)` |
| 15(b)-(d) | where it is paid, when, return past 74 days, how it reaches the worker | encoded; other ways partly not held | `al-temporary.l4` |
| 15(e) | fund may agree that leave pay be paid to it | encoded | `a leave fund may agree that leave pay be paid to it` |
| 16 | the payment is a debt to the fund | encoded | `the payment in place of leave is a debt owed to` |
| 17 | these payments are wages | encoded | `the sum is to be treated as wages` |
| 18 to 25 | setting up, supervising, by-laws, cancelling and registering leave funds | out-of-scope: how funds are run; no leave or pay answer turns on it (a fund's money moved by order, 23(b), needs an order not held) | |
| 26(a)-(c) | leave register, who, may be part of another | encoded | `the employer must keep a leave register` |
| 27(a) | inspector's powers under another ordinance | not held | |
| 27(b) | questions; no self-incrimination | encoded | `the person must answer the labour inspector` |
| 27(b) end, 27(c) | the protocol and its law | inert: evidence rules for the inspector's record | |
| 28(a),(b) | offences and fines in pounds | encoded | `the fine in pounds that section 28(a) states`, `the most fine in pounds that section 28(b) states` |
| 29 | officers of a body of persons, two defences | encoded | `the person is also regarded as guilty of the offence` |
| 30(a)-(c) | court orders of payment and their enforcement | encoded | `the court may order ...` |
| 31 | three years' limitation | encoded | `the claim is brought within the limitation period` |
| 32 | emergency postponement by order | encoded (the rule refuses where an order applies); the answer on when leave is given says that an order may move the date | `the leave may be given on the day, counting any order under section 32` |
| 33 | State employees are as others | inert: no rule asks who employs in that respect | |
| 34 | crews | encoded; the seats say that whoever gave the crew the work owes the payment, however long the work lasts | `section 34 treats the crew member as a wage worker with under 75 days` |
| 35(a)(1),(3) | agriculture paid in kind; casual work outside the business | encoded | `this Law does not apply to the worker` |
| 35(a)(2) | deleted (note to line 160) | inert | |
| 35(b) | regulations saying what casual work is | not held | casual is asked |
| 36, 37 | minister in charge, consultation before regulations | out-of-scope: powers and procedure of the Minister | |
| 38 | other sources keep what they give | encoded | `another source may give the worker more than this Law` |
| 39 | in force from 1 October 1951 | encoded | `the Annual Leave Law is in force on` |
| Schedule, items 1 to 9 | the days; relatives for items 8 and 9 | encoded | `al-taking.l4` |
| signatures, editors' notes | | inert | |

### Longer-leave regulations (p321065)

| provision | condition, exception or limit | disposition | where |
| --- | --- | --- | --- |
| 1 | monitored workplace, ionising radiation | input (the kind of work) | |
| 2(1)(a)-(g) | listed work, 150 days in one or two years, 21 days | encoded | `al-longer.l4` |
| 2(2)(a)-(c) | divers, boiler rooms, switchboards, 21 days | encoded | same |
| 3 | tuberculosis places, 200 days, 42 days; cleaners in contact | encoded | same |
| 4 | monitored workplaces, 21 days | encoded | same |
| 5 | no carrying over | encoded | `the days of leave that may be carried over` |
| 6 | from the year of work 1963/64 | encoded | refusal for 1963 and before |
| 7, 8 | repeal of 1953 regulations; name | inert | |

### Register regulations, notice and payment regulations

| provision | condition, exception or limit | disposition | where |
| --- | --- | --- | --- |
| p1726065 reg 1 | the particulars of the register | encoded | `regulation 1 requires the detail in the register` |
| reg 2 | approved card index instead | encoded | `regulation 1 does not apply to this employer` |
| reg 3, 4 | kept at the workplace; from 1 August 1957 | encoded | `the register is kept where regulation 3 requires` |
| reg 5 | name | inert | |
| p1726074 (1) | employer for business, profession or public service of a worker under section 3 | encoded | `the employer must keep a leave register` |
| (2) | may be part of another register | encoded | `the leave register may be part of that other register` |
| p1726061 reg 1 | payment through the payments section unless the Minister directed a fund | encoded | `where the payment in place of leave goes` |
| reg 2, schedule | repealed (notes) | inert | |
| p1726058 reg 1, 2 | how a fund invests; surplus for recreation | out-of-scope: the fund's own money, no worker's leave or pay turns on it | |

### Leave funds regulations (p1726040)

| provision | condition, exception or limit | disposition | where |
| --- | --- | --- | --- |
| 1 to 10 | applying for authorisation, the board, its term, disqualification, duties, first board | out-of-scope: how a fund is set up and managed | |
| 11 to 14 | State Comptroller, auditor, accounts and their publication | out-of-scope: a fund's accounts | |
| 15 | cash or cheque with a declaration, or an agreed and approved way | encoded | `the employer may pay the leave fund this way` |
| 16 | signed copy of the declaration to the worker | encoded | `the employer must give the worker a signed copy of the declaration` |
| 17 | paying under the agreement discharges the duty | encoded | `the employer has met the legal duty to pay by paying under the agreement` |
| 18 | payments due before 30 November 1951 | out-of-scope: spent, and any claim is past section 31 | |
| 19 to 22 | name; 20 to 22 repealed | inert | |

## When the answer is 0

Each ground is one of four kinds, and only the fourth is answered 0.

| ground | kind | what the seats answer |
| --- | --- | --- |
| a collective agreement fixes what counts as pay (10(c)) | 1, settled elsewhere | no figure; look in the agreement |
| a crew member who is not the employee of the person who gave the work (34) | 1 | no, no figure; ask whoever employs the member |
| leave pay or redemption asked for a worker who is paid in place of leave (4, 15, 34) | 1 and 3 | no figure; the employer pays a fund or the payments section, which holds the money; ask the payment-in-place question |
| a sum for work done long ago that a fund holds (15(d), 16) | 1 | the answer names the fund or the section |
| crew status not known; work during leave not known to be regular; payslips not given; work that ended in the middle of a month with only the last three monthly payslips, where the pay of the three months before the last day is needed; days of an earlier year said to be left, with no days worked and days given for that year; days of years three or more back, on the reading that all are still due; days given in a week of fewer than six days with the days that were the other day off not entered; a calendar, a number of the year or a day the earlier employment ended that the figure turns on | 2, missing | no figure; what is missing (where only the payslips are missing, the answer is yes, with no sum) |
| facts that cannot all be true: more days of work than days on the calendar, more overtime than wages, more days that do not count than days of leave, regular work on no day of the leave, days of notice that do not fit together | 2 | no figure; what to check |
| redemption asked while the work goes on; payment in place asked for a worker who has days of leave | 3, wrong question | no figure; the question to ask |
| written contract over 74 days and under 75 days worked | the readings differ (F18) | no single figure; each reading with what it gives, among them 0 |
| outside the Law: agriculture paid in kind, casual work (35(a)) | 4, the Law gives nothing | 0; another law or the terms of work may give |
| days of leave of a worker paid in place of leave | 3: the money is the answer | no figure; at least 4 percent is owed in place of leave; ask the payment-in-place question |
| work not in that year, or before 1951 (question 1; questions 2 and 3 ask for another year and give no figure); days worked give less than one whole day (3(b), (c)); no day worked in the year | 4 | 0 |
| no days of leave asked for; leave pay lost by regular work during the whole leave (12); no days left | 4 | 0 |
| a claim after three years (31) | not a ground for 0 | the figure, as owed, with the words that a claim may be too late |
| fewer than seven days taken, no consent, or longer leave: nothing is carried over (7(a), reg 5) | 4 | 0 |

Every money answer says, in `other sources`, that this is what the Law gives, and, unless the person has entered that nothing gives more, that another source gives or may give more (section 38); the answer about days says the same, by what the person says of other sources.

## Fork register

Each choice is **decided by Claude 2027-01-02, pending Meng's review**.
The words quoted are those the choice turns on.
"Both shown" means that where the two readings give different results on the facts given, the seats give no single figure and list each reading with what it gives.
"One taken" means that the rules follow the first reading.

| fork | words | one reading | other reading | what is answered |
| --- | --- | --- | --- | --- |
| F1 the first year of work | "לכל שנת עבודה אצל מעסיק אחד" | the year work began is year 1, even if part of a year | years are counted only from the first full year | both shown |
| F2 weekly rest in the days | "לא ייכלל אלא מנוחה שבועית אחת לכל שבעה ימי חופשה" | at most one for each whole seven | a further one for a remaining part of a week | one taken |
| F3 two years of listed work | "בשנת עבודה אחת או בשתי שנות עבודה רצופות" | the year asked and the one before it | the year asked and either the one before it or the one after it, whichever has more days at the work | both listed where they give different answers, once days in the year after are entered |
| F4 cleaners in contact with patients | "וכן, לעובדי נקיון במוסדות כאמור, הבאים במגע" | 42 days with no count of days of work | they too need 200 days | both shown |
| F5 longer leave below section 3(a) | "חופשה ארוכה מזו" | a regulation never shortens the leave of section 3(a) | the regulation's figure replaces the scale | one taken |
| F6 carry-over of longer leave | "החופשה לפי תקנות 1 עד 4 אינה ניתנת לצבירה" | barred where the regulations give at least what section 3(a) does | barred only where they give more | one taken |
| F7 days worked and longer leave | "יהיה מספר ימי החופשה כאמור בסעיף קטן (א)" | the longer leave is reduced by days worked too | the regulations' figure is not reduced | one taken |
| F8 birth and parenthood period | "חופשה או פגרה שניתנה לעובד על פי חוק" | it keeps days consecutive, as leave by law | it is not on the list | one taken |
| F9 what 75 days counts | "75 ימים רצופים", "רואים ימי עבודה כרצופים" | days of work, joined across the listed breaks | days on the calendar, breaks included | both shown |
| F10 days of a notice over 14 | "אלא אם עלו על ארבעה עשר ובמידה שעלו" | the excess over 14 of the whole notice may be counted | only days after the fourteenth of the notice | both shown |
| F11 made up "that year" | "תוך אותה שנת עבודה" | the year in which the leave falls | the year for which the leave is given | one taken, and said where a leave runs into the next year |
| F12 the 30 days | "ובלבד שהודיע" | they apply to both days of section 6(b) | to the listed day only | one taken, and said with a refusal |
| F13 listed days | the Schedule, items 1 to 7 | open to every worker | only to members of the community concerned | one taken, and said with a yes |
| F14 two following years | "בשתי שנות העבודה הבאות" | the two after the year the leave is for | the two after the year in which the days are taken | one taken, and question 7 names the second; the rule on joining carried days gives no answer for a year on which the two differ |
| F15 start of limitation | "תקופת ההתישנות לכל תביעה" | counted from the day work ended; for leave pay from the first day of the leave; the third anniversary is in time | another starting day, such as the day the payment fell due | one taken; for leave pay it is said that the pay falls due later |
| F16 register details after leaving | p1726065 reg 1 (6), (7) | required once the worker has stopped | required, blank, from the start | one taken |
| F17 first of the month | "בתחלת החודש" | the first day | a few days at the beginning | one taken |
| F18 written contract and under 75 days | 4(a), and 15(a) "ואין ביניהם חוזה עבודה בכתב" | no days of leave and no payment in place | the payment in place is due all the same (4(a), last sentence); or the worker is not temporary and section 3 applies | all three shown |
| F19 days older than two years | "החופשה המגיעה לו" (13), 7(a) | all days not given are still owed | only those still within their time: this year, the year before, and of the year before that those agreed to be carried | both shown for days left and money for leave not taken; the leave pay question sends to days left |
| F20 monthly pay for a number of days | "שכר העבודה שהעובד היה מקבל" | a stated pay for one day of the calendar is taken as that wage | a divisor of the monthly wage, which the Law does not give | one taken: with no such figure, or with the pay of a working day, no sum |
| F21 a month that was not full | "היו ברבע השנה כאמור חדשי עבודה לא־מלאה" | the month the person says was not full makes the fullest quarter count, by the worker's choice | it counts as full, since the text does not say what makes a month not full | both shown where the fullest quarter is higher |
| F22 pay partly by the month | 10(b)(1) "כולו או חלקו" and the definition of "עובד בשכר" | the wage that would have been received (10(b)(1)) | the quarter divided by 90 (10(b)(2)) | both shown |
| F23 wage for the 4 percent | "4% לפחות משכר העבודה" | all the wages | the wages for regular hours only, as 10(c) counts them | both shown where there are overtime or expense sums |
| F24 "regular work for pay" on part of a leave | "איבד את זכותו לדמי חופשה"; "בימי חופשתו", "עבודה סדירה בשכר" | regular work for pay on any day of the leave loses all the leave pay of the leave | only the leave pay of the days worked is lost | both listed, each with its words, where the work was on part of the leave; said first for both: the pay of the days worked is lost (with the least sum any reading gives), what was paid for them may be deducted or recovered, and the days of leave do not come back; whether the work was regular is asked, and "not known" gives no answer |
| F25 an approved agreement on what counts | "זולת אם נקבע אחרת בהסכם קיבוצי שאושר" | the Law's definition of pay | what the agreement says | where there is an agreement, no sum; where it is not known, the Law's sum, with the words that an agreement may say otherwise |
| F26 when 0 is answered | "זכאי", "תשולם", "לקרן החופשה" | 0 only where the Law itself gives nothing on the facts | 0 wherever the employer owes the worker nothing directly | one taken (see the table above) |
| F27 an earlier employment of 75 days | "אצל מעסיק אחד או במקום עבודה אחד, בין בשנת עבודה אחת ובין בשתי שנות עבודה רצופות" | each employment stands by itself | a worker who once reached 75 days in a row there is no longer one with fewer | both shown, unless the person says that no earlier employment reached 75 days |
| F28 years of work before a break | "לכל שנת עבודה אצל מעסיק אחד או במקום עבודה אחד" | the years worked there before the break are added | the count starts again | both shown where the day the earlier employment ended is given; where the number of the year is given it is used; with neither, that one of them is needed, if the two could differ |
| F29 a change of contractor in mid-year | "היה הקשר המשפטי שבין העובד ובין המעסיק קיים כל שנת העבודה", "במקום עבודה אחד" | one workplace all year, so the measure is 200 days of work | the tie with the new employer lasted part of the year, so the measure is 240 | one taken: the seats ask when the employment with this employer, or at this workplace, began |
| F30 1 May with the workplace closed | "ימי חג שאין עובדים בהם, אם על פי חוק ואם על פי הסכם או נוהג", "וכן אחד במאי" | a holiday not worked, which does not count as leave | 5(a)(2) does not name 1 May as 4(b)(2) does, so it counts | both shown |
| F31 the other day off where the week has fewer than six days of work | "לא ייכלל אלא מנוחה שבועית אחת לכל שבעה ימי חופשה" | it counts as a day of leave | it is a second weekly rest and does not count | both shown where the days of work in a week are fewer than six; days already given that fell on that day are taken off on the second |
| F32 a cleaner who meets no patient | regulation 3, "הבאים במגע עם חולים" | cleaning workers of such a place are on the list whether or not they meet patients | only cleaners who come into contact with patients are | both shown |

## Short words

The model that wrote the rules went through each section again for words that add or limit a condition. Where a word is not listed here, it is carried by the rule the coverage table names.

| section | words | carried by |
| --- | --- | --- |
| 1 | "כולו או חלקו" | `the worker is a wage worker for annual leave` |
| 3(a) | "עד", "ואילך", "לא ייכלל אלא" | `the days of leave section 3(a) gives for a year of work`, `the most weekly rest days that the days of leave include` |
| 3(b), (c) | "לפחות", "באותה שנה", "בפועל" | the two rules of 3(b) and (c); the input of days actually worked |
| 4(b) | "אפילו", "בין בשכר ובין שלא בשכר", "ללא הפסקת יחסי עבודה" | `the break leaves the days of work consecutive` |
| 5(a) | "להוציא ימי המנוחה השבועית", "אלא אם", "ובמידה שעלו" | the input for holidays; `the days of notice of dismissal that may be counted as leave` |
| 6(b) | "על אף הוראות סעיף קטן (א)" | `the day may be a day of leave for that year` and the answer on when leave is given |
| 6(b) | "ואולם", "ובלבד ש", "יום אחד ... ויום אחד נוסף" | `the chosen day counts as a day of leave`, `the employer was told at least 30 days ahead`, the two day rules |
| 7(a) | "ואולם", "בהסכמת המעסיק", "רק שבעה ימי חופשה לפחות" | `the days of leave that may be carried over` |
| 8, 9 | "אם ישנו", "ובלבד", "אם הוא חייב", "אינו חל על" | `the leave may be given in these parts`, the rules of section 9 |
| 10(b), (c) | "כולו או חלקו", "הכל לפי בחירת העובד", "זולת אם", "אין רואים" | the rules of section 10; F21 |
| 11 | "אך אם", "לפחות שבעה ימים, ודרש" | `the latest day for paying the leave pay` |
| 15(a) | "לפחות יום אחד אך פחות מ־75", "כאמור בסעיף 4", "ואין ביניהם" | `payment in place of leave is due under section 15(a)` |
| 28, 29, 30 | "בלי צידוק מספיק", "עד", "אם לא הוכיח", "לפי בקשת" | `al-enforcement.l4` |
| 34 | "אם היו רואים אותו כך", "כאמור" | `section 34 treats the crew member as a wage worker with under 75 days` |
| 35(a) | "כל גמול עבודתו", "או" | `this Law does not apply to the worker` |
| 321065 regs 2, 3, 5, 6 | "באחת מן העבודות", "בלבד", "שעיקרה", "מתמיד", "לרבות", "ואילך" | `al-longer.l4` |
| 1726065, 1726040 | "שחייב ... ושאושר", "אם מילא בזמן את כל" | `al-enforcement.l4`, `al-temporary.l4` |
| 1726058 reg 2 | "לאחר שיאושר" | none: the use of a fund's surplus is out of scope |

## What the person is asked, and what is refused

Where a crew member's status or whether work during leave was regular cannot be told, the answer is that more is needed, and what; where the answer follows either way, it says what follows on yes and on no.
Where it is not known whether an approved agreement sets what counts as pay, the Law's sum is given, with the words that an agreement may say otherwise.
A figure is also withheld where somebody else owes the money or fixes it, or the question is the wrong one (see "When the answer is 0").
No single figure is given where the two readings of a fork marked "both shown" differ (see the fork register).
A payslip's balance is only compared, and where the week is shorter than six days it is compared with the working days of each reading.
The pay of the three months before the day, parts of months included, is asked where the three monthly payslips may not hold it.
No sum is given for a monthly salary with no figure for one day of the calendar.
Some facts that cannot all be true are turned back, with what to check (the list is under "When the answer is 0").
Others are not: more days worked in a year than the employment lasted in it, or a last day before the first day, give an answer without a warning.
The law modules refuse with a reason rather than answer, for example where an emergency order applies, for longer leave before the year of work 1963/64, where an approved agreement decides what counts as pay, and where the payment in place of leave has nowhere set to go.

## Choices assumed

Each is decided by Claude 2027-01-02, pending Meng's review.

- No `@export` yet.
- The leave register, the offences, the giving of leave in parts (section 8), the emergency order and the last day of a leave are rules with no seat question: a few questions people ask were put first.
- The questions on days inside a leave, on carrying over, on a day of the worker's choosing, on the warning of the date and on when leave pay is due do not ask the facts of `where the worker stands`; they are for a worker who has days of leave.
  Their answers do not say this: a crew member, a worker paid in place of leave or a worker outside the Law gets an answer there as if they had days of leave, so question 1 is to be asked first.
- Quote-line ids are `p<page>`.
- A year before the one asked about, with nothing entered about it, is taken as settled.
- Days of years three or more back are never added on a number alone.
- The question on leave pay takes the days carried over as entered; it does not check them against the earlier years.
- The words that the employer may ask the leave fund for what it paid there are said only on a reading that reaches 75 days where the days of work do not.
- Where regular work during the leave is read both ways, the sum said to be lost on both is the least that any way of reading gives.

## What the Act turns out to say

On the readings taken; the fork register has the others.

1. A day of leave is a day of the calendar, with at most one weekly rest in each seven, so 16 days of leave, begun on the first day of a working week of five, are 12 working days, or 14 if the other day off is a weekly rest too (section 3(a); F31).
2. A year of work is the calendar year, and the full number of days comes with 200 days worked where the tie lasted the whole year, and with 240 where it did not (sections 1 and 3(b), (c)).
3. A wage worker with fewer than 75 consecutive days and no written contract for longer has no days of leave, and is owed at least 4 percent of the wage in place of it, paid to a leave fund or the payments section (sections 4(a) and 15).
4. Days of a notice of dismissal count as leave only so far as the notice is longer than 14 days (section 5(a)(7)).
5. Unused leave is not accumulated, save that a worker who takes at least seven days may, with consent, add the rest to the leave of the two following years (section 7(a)); the longer leave of 1963 is not accumulated at all (regulation 5).
6. Regular paid work during leave takes away leave pay, and the days of leave do not come back (section 12).
7. A member of a crew who would have been the worker of the person who gave the crew the work, had the two dealt directly, is treated as that person's worker with fewer than 75 days, however long the work lasts (section 34).

## Checks

2,151 tests pass on builds 124 and 128 of the main release: 531 on the rules, 810 on the worker's questions, and the same 810 in the employer's words.
The expected values were worked out by the models that wrote the encoding.
The tests compare verdicts, figures and the number of readings, and in a few places the words of an answer; they do not read the words of a question.
A test looks at one part of an answer, so every answer that the tests ask for was also worked out whole, on build 124: 580 answers, none of them a refusal or an error.
`check.sh --texts` passes on build 124: every file runs with no error and no warning, and the 152 quoted lines stand in the texts.
The notice on the classes of employers that must keep a leave register (`p1726074`) is cited by place and not quoted, because whether section 6 of the Copyright Act covers it is not decided here.

## Copied modules

`il-work-nouns.l4` is the shared vocabulary for the Israeli work laws, as supplied for this encoding; it is not yet in a deposited folder.
sha256 `7a1a495196f50cad1f9a91ab2e27266271e9ec547f28b739e131d9fe22cf5e3c`.

## Not reviewed

No person has read this encoding against the legal texts, and nobody who knows the law has read the fork register.
Readers, each a Claude agent that had not seen the rules, wrote cases from the texts and put them to the questions; their cases that failed stand in the case files, told as the person in them tells them.
The last ten, in [`READER-CASES.md`](READER-CASES.md), were put twice: 4 of 10 came out right in full the first time and 8 the second.
They put questions 1 to 7 of the worker's seat; questions 8, 9 and 10 and the employer's seat were not among them.
The two that did not, on paid work during a leave and on two years of work on the 1963 list, and the words of two inputs of question 4, have been changed since, and the changes have been tested only by their maker.
On paid work during a leave both readings are still shown, where the reader's own answer is the first of them.
The rules, the cases and the readers are all of one model family, so they can share a misreading of the law.

## Before relying on it

A wrong yes or no to a question of status (crew, casual work, written contract) gives a full figure for the wrong person with no warning; in the reader's case 10 that was 1,800 instead of 1,440 from somebody else.

1. Somebody who did not make the latest mends puts invented people to each question before any is published, and puts the cases of `READER-CASES.md` again after any change of words.
2. Somebody who knows the law reads the fork register, above all the rows where one reading is taken (F2, F5 to F8, F11 to F17, F20, F26, F29) and F9, F18, F19, F24, F27, F28 and F31.
3. The regulations and orders named as not held are gathered, or their absence is accepted.

## Open questions for a domain expert

- Are days of leave not given in years before the two of section 7(a) still paid when the work ends?
- Are the years of work before a break in the employment added to those after it?
- Which measure, 200 or 240 days, applies in the year in which a contractor changes?
- What is the pay for one day of leave of a worker paid by the month?
- How is a worker paid partly by the month and partly not paid?
- Which wage is the 4 percent of section 15(a) taken on?
- What does a wage worker with a written contract over 74 days get before 75 days have been worked?
