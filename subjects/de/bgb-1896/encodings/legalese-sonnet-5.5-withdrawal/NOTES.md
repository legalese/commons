# NOTES: BGB consumer withdrawal (§§ 355 to 361), encoding `legalese-sonnet-5.5-withdrawal`

**Status, read on 2026-12-02: draft.**
One Sonnet 5.5 agent worked alone from a brief, on 2026-11-30, and revised the encoding on 2026-12-02 after an independent test pass and two independent reviews.
No domain expert has read this encoding against the text.
A separate test author then wrote `tests-independent.l4` (316 assertions, 311 satisfied, 5 failing by design, each declared with its reason: section 9); every expected value in `wd-tests.l4` and `wd-cases-seat.l4` was written by the encoder, from the text and the calendar, before the run.
Two independent reviews of the committed text followed the tests (section 8 and section 9 say what each found and what changed).
Every reading marked "taken by Claude (2026-11-30, revised 2026-12-02)" below is the encoder's, and none is a legal ruling.
The file `encoding.json` says the same in its `not_reviewed` field.

## 1. Scope, seats and target

**Scope.**
The consumer's right of withdrawal, sections 355 to 361 of the Bürgerliches Gesetzbuch, 17 sections (355, 356, 356a to 356e, 357, 357a to 357e, 358, 359, 360, 361), as printed on gesetze-im-internet.de and read on 2026-11-30.
That is: the right and how it is exercised (§ 355), the start and the end of the period by kind of contract (§ 356 and its lettered sections), what each side owes after a withdrawal (§ 357 and its lettered sections), linked and related contracts (§§ 358 to 360) and the closing provisions (§ 361).
The aim is to give the facts about one contract and get back until which day the consumer may withdraw, whether a given declaration was in time, by which day each side must give back what it received, whether the refund is overdue on a given day, and what the consumer may owe for use.
The encoding answers whether a payment or a compensation is owed, for how many days a borrowing rate runs and on what basis a compensation is calculated; it does not work out an amount of money (the coverage rows say so for each).
The kind of contract (a distance or off-premises sale, a loan, a timeshare and so on) is an input where the text routes by it; the definitions of those kinds are in other sections and are not encoded (fork W20, coverage table).
**Seats.**
Two, both a person to whom the law is applied: the consumer (`wd-seat-consumer.l4`, 41 questions) and the business (`wd-seat-business.l4`, 14 questions).
Four of the consumer's questions are twins that answer on another reading of the text (forks W1, W5, W10, W15); each has "if" in its name and says which reading it takes.
Neither a court nor an official has a seat.
A question the business asks mirrors a consumer question where it can, and `wd-cases-seat.l4` asks both seats the same facts and expects the same answer.
**Target.**
The main compiler, build 98 or later; `check.sh` runs every module on two builds and compares the counts (section 7).
**Where the encoding answers "no answer".**
A question the text does not answer returns `NOTHING` and is asserted: an outer limit while the document that fixes it has not come (fork W22), the day a business must refund before its declaration has reached it, a kind of contract for which a section gives no fixed number of days, a right that a section grants only in some cases (fork W19).
A flat negative in the text, or a condition the text introduces with "wenn" that has failed for a duty or a liability, answers `JUST FALSE` (fork W12).
**The three readings to rule on first.**
A German-law reader should look first at forks W3, W1 and W12, because each decides a date or whether the encoding answers at all.
Fork W3: whether a late instruction still ends the right at twelve months and 14 days after the delivery; the encoding says it does, so a consumer instructed five days before that day has five days, not 14.
Fork W1: whether § 193 moves a last day that falls on a Saturday, a Sunday or a holiday, for the 14 days and for the outer limit; the encoding says it does, and the twin questions give the other reading.
Fork W12: whether a duty or liability whose condition has failed answers "no" or gives no answer; the encoding answers "no" for the duties and liabilities and gives no answer for a right that is granted only in some cases (fork W19).
The rest of the register is in section 5, and section 11 lists the questions in the order of the text.
**Prefix.**
The module prefix is `wd` (Widerruf).
The subject folder is the existing `de/bgb-1896`, which carries the year of the Code's Ausfertigung; this row adds sections 355 to 361 to it and does not edit the subject's `subject.json`, `NOTICE` or README row, so the subject's `display_name` still describes sections 187 to 218 only.

## 2. Sources

One file per section in `../../registers/source-bundle/`: `bgb-355.txt` to `bgb-361.txt` (the 17 sections above) with a `.meta.json` each.
Each section was taken from the site's per-norm page, fetched on 2026-11-30 with the commons source-fetcher User-Agent, `robots.txt` read first and every request at least 20 seconds after the last; the page's HTML was converted to one line per paragraph or list item, and the text was compared, white space ignored, with the text of the same section in the XML the site offers for the whole Code; the comparison found no difference in any of the 17 (the check is recorded in each `.meta.json`, field `verified_how`).
The XML zip was fetched again and has the same hashes as recorded in each `.meta.json` (the zip `8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3`, the unpacked `BJNR001950896.xml` `2989f06f25f0a109e4ae7f9fe7a1583722bff852b00d2fd3277aa9c2a6f00c0b`).
The site's Stand line is in the existing `bgb-stand.txt`, which this row did not touch: "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226".
The per-norm pages carry no Stand line of their own, so what the encoding reads is the site's reading version on 2026-11-30, not the Reichsgesetzblatt or the Bundesgesetzblatt.
The terms of use are those recorded in the sibling row's `SOURCE-LICENSE.md` (read there on 2026-11-29) and repeated in this row's `SOURCE-LICENSE.md`; § 5(1) UrhG puts statutes outside copyright.
Nothing but the 17 section pages, `robots.txt` and the site's XML zip for the Code was fetched in this row; no commentary, no case law and no other site was read.
The footnote the site prints under § 356a ("Zur Anwendung vgl. § 8 Abs. 1 VVG 2008") is part of the deposited text and is in the coverage table.
The German is the only authoritative language; every English phrase in the modules is a gloss.

## 3. How the encoding is built

| module | what it holds | assertions |
| --- | --- | --- |
| `vj-nouns.l4` | copied byte for byte from the sibling row (below): the nouns the calendar module uses | 0 |
| `vj-law-fristen.l4` | copied byte for byte from the sibling row: §§ 187 to 193, the first day counted, the last day of a period of days, weeks or months, and the shift off a rest day | 0 |
| `wd-nouns.l4` | the kinds of contract (11) and the ways goods are delivered (4), the withdrawal case, the declaration, the holidays, and the records of what happened afterwards (return, performance, use, linked contracts) | 0 |
| `wd-law-right.l4` | §§ 355(1), 355(2), 356, 356a to 356e: whether there is a withdrawal, where the period runs from, when the requirements are met, the last day of the 14 days, the outer limit, § 193, whether a declaration sent on a day is in time, the early end of the right by performance, the online function, the form rules | 0 |
| `wd-law-effects.l4` | §§ 355(3), 357 to 357e: the days for giving back, the right to hold the refund back, whether a refund is overdue, who bears the cost of the return, compensation for loss in value, for services, for financial services, for the accommodation and for work done, the borrowing rate | 0 |
| `wd-law-linked.l4` | §§ 358 to 361: when contracts are linked, the effect of one withdrawal on the other, the loan's extended period, the lender's entry into the business's rights, objections against the loan, related contracts, the closing provisions | 0 |
| `wd-seat-facts.l4` | builds the law layer's records from plain facts, so that the two seats cannot disagree about the law | 0 |
| `wd-seat-consumer.l4` | the consumer's 41 questions, each `@export` with an `@desc` on every input | 0 |
| `wd-seat-business.l4` | the business's 14 questions, the same | 0 |
| `wd-tests.l4` | tests of the law layer in seventeen groups (A to Q), with the hand calculation in the comment above each | 335 |
| `wd-cases-seat.l4` | cases asked through the seats, many of them through both | 156 |
| `tests-independent.l4` | the independent test author's assertions (section 9); the author's file, changed once by a mechanical rename of one constructor | 311 satisfied, 5 failing by design |

The law is split along the statute's own structure; the seats call it and restate nothing.
**The copied modules.**
`vj-nouns.l4` and `vj-law-fristen.l4` were copied from `subjects/de/bgb-1896/encodings/legalese-sonnet-5.5/` at commons commit `c70407275af17f838626c7147b4dd49d82693b45` and not edited: `vj-nouns.l4` `bcaac4cce0b5929a11a9a74cbe6e0f248a29d5644bb12ad9b5f26232b17f21ab`, `vj-law-fristen.l4` `9b8a24433c7318153df723f3bbef0f612e51365614606cf2025cd7fb802b5044` (sha256).
`check.sh`, `fetch-main-l4.sh` and `srcrefs.py` were copied from the same folder; the only edit is to the table of expected failures in `check.sh`, which here has none; `fetch-main-l4.sh` is `a57bc127cc15ff0e8e56d2793a9b156ac70cff0c3a9104b93ecd9f7138af34a9` and `srcrefs.py` `71dcc742fd85f0edefe657f4d154744be6376478429ecd6e534196d38679c4d3`.
`vj-nouns.l4` carries comments that cite the forks F2 and F16 of the sibling's register (`vj-law-fristen.l4` carries none); this row's forks are numbered W1 to W29 so that the two cannot be mistaken for one another.
**How the period is counted.**
Each period is a start (an event) and a length; the last day is found by the copied functions, which put the first day after the event (§ 187(1)), end a period of days on its last day, a period of months on the day with the same number (§ 188(2), with the month-end rule of § 188(3)), and move a last day off a Saturday, a Sunday or a holiday (§ 193).
The 14 days of § 355(2) run from the later of the base day (the contract, or the receipt of the goods by kind of delivery) and the day the requirements are met (the instruction given, for a loan the document and the copy, for a timeshare the pre-contractual information).
The outer limit is twelve months and 14 days after the base day (three months and 14 days for a timeshare whose pre-contractual information is missing), and the right ends at the earlier of the ordinary last day and the outer limit.
Public holidays are an input: a list of dates at the consumer's place for the consumer's days and a second at the business's place for the business's, because § 193 names the place of the declaration or of the performance.
**Inputs the seats ask, and inputs they do not.**
The seats take 77 plain facts in all, each asked by name where a question needs it and fixed to a placeholder where it does not.
A field a question does not ask gets: false for a yes-or-no fact, no day for a day, no item for a list of days, and 1 January 2000 for a day that cannot be absent; the placeholder is chosen so that the rules the question calls do not read it.
Five fields of `Performance facts` are facts about how the business performed: that the contract is for digital content without a physical medium (§ 356(6)), the day the business began performing, that the consumer asked for a repair visit (§ 356(5) no. 3), the day of the confirmation under § 312f, and that a financial-services contract was fully performed by both sides at the consumer's wish (§ 356(5) no. 4).
What is closed: the five are inputs of `on what day does my right end because the business has performed completely`, of the three questions that end "whatever the business performed" (the declaration in time, the day the business must have paid back, the day the consumer must send back what was received), of four further consumer questions (the other reading of § 193 for the refund, the risk of the return, the time kept for sending back, the overdue refund), of the business's three questions that follow a declaration (in time, paid back, overdue), and, for the digital-content flag only, of the consumer's compensation question `do I owe compensation for services or supplies the business already provided`.
What is left as a stated assumption: the three older consumer questions `is my declaration of withdrawal in time if I send it on a day`, `by what day must the business have paid me back` and `by what day must I send back what I received` keep their inputs, because the independent tests call them and adding arguments to the tester's call sites is not a mechanical adaptation; they assume no repair visit, no digital content and no performance by both sides, their `@export` descriptions say so, and each points to its twin that ends "whatever the business performed".
Where the five are not inputs, `wd-seat-facts.l4` fixes them at false and no day.
**Dates and numbers.**
Dates are `Date day month year`; the last day is the day on which the period is last open.
A refund is overdue on a day that is after the last day, on which nothing has been refunded and the business may no longer hold it back.

## 4. Coverage table

Every provision of the 17 sections has a row, with one disposition: `encoded`, `inert`, `out-of-scope` or `deferred`.
The count: encoded 70, inert 3, out-of-scope 5, deferred 6 (84 rows).
"Tests" names a group of `wd-tests.l4` (section 3); "seats" says which seat asks it.
A script listed the lines of the 17 deposited files that no `-- src:` line quotes: the 17 heading lines, `bgb-356a` lines 3 to 7, 10 and 11, `bgb-357` line 9 and `bgb-357b` lines 6 to 9; each of the last three groups is in a row below (`deferred` or `out-of-scope`).
**Amounts.** The rows for §§ 357(2), 357a, 357b, 357c(2) and 357e say whether a payment or compensation is owed, for how many days, or on what basis; none works out an amount of money, and the seat descriptions of those questions say so (section 9 lists this among the gaps).

| § | what it says | disposition | law, and what it is | tests | seats |
| --- | --- | --- | --- | --- | --- |
| 355(1) sentence 1 | Widerrufsrecht bei Verbraucherverträgen: both sides are no longer bound once the consumer has withdrawn in time | encoded | effects: `the withdrawal is effective` (a declaration that is a withdrawal and was sent in time); the effect on a linked loan is § 358 | J, K, N | through every question that follows a withdrawal |
| 355(1) sentences 2 and 3 | the declaration is made to the business and clearly shows the decision | encoded | right: `the declaration is a withdrawal` | I | business: `is the consumer's declaration a withdrawal`; consumer: the input `your declaration was made to the business and clearly shows that you withdraw` |
| 355(1) sentence 4 | no reasons needed | encoded | right: `a withdrawal must give reasons` (FALSE, a flat negative) | I | not asked |
| 355(1) sentence 5 | the timely sending suffices | encoded | right: `a declaration sent on a day is in time`, `the declaration was sent in time` | A, F, H, I | both |
| 355(2) sentence 1 | the period is 14 days | encoded | right: `the last day of the ordinary period of 14 days` | A to F | both |
| 355(2) sentence 2 | the period begins with the contract unless otherwise provided | encoded | right: `the base day of the period` (every kind that has no delivery or document of its own) | C | both |
| 355(3) sentence 1 | what was received is to be returned "unverzüglich" | out-of-scope | the standard is "without culpable delay", a judgment about conduct with no day to compute; the maximum period of sentence 2 is encoded and is the only day the text gives; for a timeshare, a construction contract and a bare § 355 contract the Code names no maximum and the functions answer NOTHING | K | both (the answer is no day) |
| 355(3) sentence 2 | the maximum period begins for the business with the receipt and for the consumer with the Abgabe of the declaration | encoded | effects: `the last day for the business to return what it received`, `the last day for the consumer to return what was received` | J, K | both |
| 355(3) sentence 3 | the consumer keeps the time by sending the goods in time | encoded | effects: `the consumer kept the time for sending back` | J | consumer |
| 355(3) sentence 4 | the business bears the risk of the goods on their way back | encoded | effects: `the business bears the risk of the goods on their way back` | P | consumer |
| 356(1) sentence 1 | the business may offer a form or declaration on its website | inert | a permission to the business; it changes no period and no day | none | not asked |
| 356(1) sentence 2 | the business confirms receipt at once on a durable medium | encoded | right: `the business must confirm receipt of a declaration made through its website form` | P | business |
| 356(2) no. 1 (a) to (d) | the period begins with the receipt of the goods: one delivery, the last of several goods, the last consignment, the first of regular deliveries | encoded | right: `the day the goods were received that starts the period` | B | both (the days of receipt and whether the last has arrived) |
| 356(2) no. 2 | water, gas, electricity, district heating, digital content without a medium: the period begins with the contract | encoded | right: `the base day of the period` | C2 | both |
| 356(3) sentence 1 | the period does not begin before the business has given the required instruction | encoded | right: `the day the requirements are met`, `the day the period runs from` | A, C | both |
| 356(3) sentence 2 | financial services: not before the consumer has the terms and the business has given the required information | encoded | right: `the day the requirements are met` | C4 | both |
| 356(4) sentence 1 | the right ends at the latest twelve months and 14 days after the time of subsection (2) or § 355(2) sentence 2 | encoded | right: `the last day of the outer limit`, `twelve months and 14 days after` | A, C, G | both |
| 356(4) sentence 2 | financial services: no outer limit if the consumer was not told of the right | encoded | right: `the last day of the outer limit` | C4 | both |
| 356(5) nos. 1 to 4 | services: the right ends by complete performance, in four cases | encoded | right: `the day the right ended by performance`; nos. 1 to 3 apply to the service contracts other than a financial service and no. 4 only to a financial-services contract (fork W27) | H, group H4 for financial services | consumer: `on what day does my right end because the business has performed completely`, the in-time question that ends "whatever the business performed" and the twins for the refund and the return take the repair-visit and financial-service facts; the older in-time, refund and return questions assume none of them and say so |
| 356(6) nos. 1 and 2 | digital content without a medium: the right ends when the business begins, in two cases | encoded | right: `the day the right ended by performance` | H | law layer and tests; the seats fix the digital-content flag to false (section 3) |
| 356a(1) sentence 1 | a distance contract made through an online interface: the business must offer a withdrawal function | encoded | right: `the business must offer an online withdrawal function` | I | business |
| 356a(1) sentences 2 and 3, (2), (3) | how the function is labelled, where it is placed, what it carries, the confirmation function | deferred | not done in this row: these are conditions on the business's website that a person could state as yes-or-no facts, and § 356a(1) sentence 3 ties the availability to "während des Laufs der Widerrufsfrist", a period the encoding computes; subsection (3) is relied on by subsection (5) ("nach Absatz 3"); the row encodes only the duty to offer the function (sentence 1) and the confirmation of subsection (4), which is where the subtitle attaches a consequence to the consumer's day (independent review of 2026-11-30) | none | not asked |
| 356a(4) | the business confirms receipt on a durable medium once the confirmation function was activated | encoded | right: `the business must confirm receipt on a durable medium without delay` | I | business |
| 356a(5) | a declaration sent through the function before the period ends counts as received in the period | encoded | right: `the declaration counts as received in the period under section 356a(5)` | I | not asked (it adds nothing to § 355(1) sentence 5 for timeliness; finding in section 8) |
| 356a footnote | "Zur Anwendung vgl. § 8 Abs. 1 VVG 2008" | out-of-scope | it names the application of the section in the Insurance Contract Act, which is not in the deposit and was not read | none | not asked |
| 356b(1) | a loan: the period does not begin before the lender makes the document, application or copy available | encoded | right: `the day the requirements are met` | D | both |
| 356b(1a) | a general consumer loan: paper or the named durable medium; another medium is no ground of ineffectiveness | encoded | right: `the borrower may choose paper or the durable medium named in the loan contract`, `a withdrawal from the loan is ineffective only because it was made on another durable medium` | P | consumer |
| 356b(2) sentences 1 to 3 | missing mandatory details: the period begins when they are supplied and is one month | encoded | right: `the day the requirements are met`, `the ordinary period is one month` | D2, D3 | both |
| 356b(2) sentences 4 and 5 | the outer limit of a loan: from the contract or the document (land), or from the contract if the borrower was told of the right (general loan) | encoded | right: `the last day of the outer limit` | D | both |
| 356b(3) sentences 1 and 2 | a general loan with § 494(7): the period begins when the copy is received; § 356b(2) sentence 5 remains unaffected, so the outer limit still counts from the contract | encoded | right: `the day the requirements are met`, `the last day of the outer limit` | D5 | both |
| 356c(1) | text form | encoded | right: `the declaration must be made in text form` | P | consumer |
| 356c(2) | the period begins with the contract or the preliminary contract, or with the receipt of the document if later | encoded | right: `the base day of the period` | E5 | both |
| 356c(3) | missing pre-contractual information or form: the period begins at complete receipt; the outer limit is three months and 14 days | encoded | right: `the day the requirements are met`, `the last day of the outer limit`, `three months and 14 days after` (the later of the document day and the information day: fork W26) | E2, E4 | both |
| 356c(4) | missing instruction: the period begins at complete receipt; the outer limit is twelve months and 14 days | encoded | right: the same functions | E3, E4 | both |
| 356c(5) | a timeshare and an exchange contract offered together: one start, (3) and (4) correspondingly | encoded | right: `the day the period of an exchange contract offered together runs from`, `the last day of the outer limit of an exchange contract offered together` | P | not asked |
| 356d(1) | an instalment delivery contract that is neither at a distance nor off premises: not before the business has given the required instruction | encoded | right: `the day the requirements are met` | C5 | both |
| 356d(2) | § 356(1) applies correspondingly; the outer limit is twelve months and 14 days | encoded | right: `the business must confirm receipt of a declaration made through its website form`, `the last day of the outer limit` | C5, P | business |
| 356e | a consumer construction contract: not before the instruction; outer limit twelve months and 14 days | encoded | right: `the day the requirements are met`, `the last day of the outer limit` | C6 | both |
| 357(1) | the received performances are to be returned at the latest after 14 days | encoded | effects: `the number of days for returning what was received` | J, K | both |
| 357(2) | the business refunds the delivery payments, except the extra cost of a dearer delivery | encoded | effects: `the business must refund the delivery payments in full` (whether, not how much) | L | both (whether the delivery payments are refunded in full, not how much) |
| 357(3) | the same means of payment unless another was expressly agreed and costs nothing | encoded | effects: `the business must refund by the means the consumer paid with` | L | consumer |
| 357(4) | a sale of goods: the business may hold the refund back until the goods are back or dispatch is proved | encoded | effects: `the business may refuse to refund on a day`, `the refund is overdue on a day` | J | both |
| 357(5) | the consumer bears the direct cost of sending back if told | encoded | effects: `the consumer bears the direct costs of sending the goods back` | L | consumer |
| 357(6) | no duty to send back if the business offered to collect | encoded | effects: `the consumer need not send the goods back` | J, L | consumer |
| 357(7) | goods brought to the home when an off-premises contract was made: the business collects at its cost | encoded | effects: `the business must collect the goods at its own cost` | L | both |
| 357(8) | digital products: § 327p applies | out-of-scope | § 327p is another section, outside the deposit; a reference only | none | not asked |
| 357a(1) | loss in value of goods: handling beyond examination and the business informed the consumer | encoded | effects: `the consumer owes compensation for loss in value of the goods` (whether it is owed, not how much) | M | both (whether, not how much) |
| 357a(2) | services and utilities provided before the withdrawal: demand, durable medium, proper information; the basis of the amount | encoded | effects: `the consumer owes compensation for what the business provided before the withdrawal`, `the compensation is calculated on`; water, gas, electricity and district heating only, not digital content (§ 357a(3)); whether, or on what basis, not how much | M | consumer: `do I owe compensation for services or supplies the business already provided` (it now asks whether the supply is digital content), `what is the compensation for services based on` |
| 357a(3) | digital content without a medium: no compensation | encoded | effects: `the consumer owes compensation for digital content without a medium` | M | law layer and tests |
| 357b(1) | financial services: 30 days | encoded | effects: `the number of days for returning what was received` | K | both |
| 357b(2) sentence 1 (nos. 1 and 2) | compensation for financial services provided before the withdrawal | encoded | effects: `the consumer owes compensation for financial services provided before the withdrawal` (whether it is owed, not how much) | M | consumer (whether, not how much) |
| 357b(2) sentences 2 and 3 | financing aids caught by § 506(4): §§ 357(5) to (7) and 357a(1) and (2) apply correspondingly; compensation for digital content supplied under a financing aid | deferred | not done: the slice says to take the contract type as an input, and this row has no kind for a financing aid, so no function exists; the definitions of § 506 and its subsections are outside the deposit; adding the kind and the calls is the work left (independent review of 2026-11-30) | none | not asked |
| 357b(2) sentences 4 and 5 | the agreed price is the basis of the compensation; the market value of what was provided if the price is disproportionately high | deferred | not done: the text is conditional ("Ist im Vertrag eine Gegenleistung bestimmt") and silent where no consideration is fixed, which `the compensation is calculated on` cannot express (it takes the agreed price whenever the price is not disproportionate); and whether the two sentences govern sentence 1 (financial services) or only sentence 3 (digital content under a financing aid) is an open question (fork W28); the function exists and is called for § 357a(2) and § 357e only | none | not asked |
| 357b(3) sentence 1 | a consumer loan: the borrower owes the agreed borrowing rate for the time between payout and repayment | encoded | effects: `the borrower owes the agreed borrowing rate`, `the number of days the agreed borrowing rate runs` (a number of days, not the amount of interest) | M | consumer (days, not the sum) |
| 357b(3) sentence 2 | a loan secured on land: the borrower may prove a lower value of use | encoded | effects: `the borrower may prove that the use was worth less than the agreed rate` | M | law layer and tests |
| 357b(3) sentence 3 | where that is proved only the lower amount is owed | deferred | not done: the answer is a choice between the agreed rate and the value the borrower proved, which an enumeration like `Basis of the compensation` could hold; it needs the fact that the borrower proved a lower value, and no field of the records holds it; without it the yes of sentence 2 has no consequence in the encoding (independent review of 2026-11-30) | none | not asked |
| 357b(3) sentence 4 | financing aids under § 506 outside § 506(4): subsection (2) applies correspondingly, with the Art. 247 details in place of the instruction on the right | deferred | not done, for the same reason as § 357b(2) sentences 2 and 3: no kind for a financing aid, and § 506 is outside the deposit; this row concerns aids outside the exception of § 506(4), the other row aids inside it | none | not asked |
| 357b(3) sentence 5 | beyond the rate, only expenses the lender paid to public bodies and cannot recover | encoded | effects: `the borrower must reimburse a cost beyond the rate` | M | law layer and tests |
| 357c(1) | timeshare and similar: no cost to the consumer, the business reimburses, no payment for services or use of residential buildings | encoded | effects: `the consumer bears any cost of the withdrawal`, `the business must reimburse the costs of the contract, its performance and its unwinding`, `a payment for services given or for use of a residential building is owed` | M | law layer and tests |
| 357c(2) | compensation for loss in value of the accommodation only for use not in accordance with its purpose | encoded | effects: `the consumer owes compensation for loss in value of the accommodation` (whether, not how much) | M | consumer (whether, not how much) |
| 357d sentence 1 | an instalment contract: § 357(1) to (4) and (6) apply | encoded | effects: the same functions, which take the instalment kind where § 357d reaches it (`section 357(4) applies to the kind of contract`, `section 357d applies to the kind of contract`) | C5, J, K, L | both |
| 357d sentences 2 and 3 | the consumer bears the cost of sending back unless the business agreed; § 357a(1) with the information of Art. 246(3) | encoded | effects: `the consumer bears the direct costs of sending the goods back`, `the consumer owes compensation for loss in value of the goods` | L, M | consumer |
| 357e | a construction contract: compensation if return of the work is excluded by its nature; the basis of the amount | encoded | effects: `the consumer owes compensation for the work done`, `the compensation is calculated on` (whether, and the basis, not the amount) | M | consumer (whether and the basis, not how much) |
| 358(1) | withdrawal from the contract for goods or services frees the consumer from the linked loan | encoded | linked: `the consumer is no longer bound by the linked loan` | N | consumer |
| 358(2) | withdrawal from the loan under § 495(1) frees the consumer from the linked contract | encoded | linked: `the consumer is no longer bound by the linked contract for goods or services` | N | consumer |
| 358(2a) | a general consumer loan linked with a purchase with a long return right: the loan's period runs to the end of the return period | encoded | linked: `the last day to withdraw from the loan, with the return period` | N | consumer |
| 358(3) | when the contracts are linked: financing and an economic unit; the named cases; land | encoded | linked: `the two contracts form an economic unit`, `the contracts are linked` | N | consumer (through the questions that need the link) |
| 358(4) sentence 1 | which sections govern the unwinding of the linked contract (§ 355(3), § 357(1) to (3) and (5) to (8), §§ 357a to 357c) | deferred | the sections it names are the functions already called with the linked contract's own kind, and the one change it makes (§ 357(4) left out) is encoded; not done is "unabhängig von der Vertriebsform": a linked contract made in a shop, which no kind of this encoding expresses, so the unwinding rules cannot be asked for it (independent review of 2026-11-30) | N | not asked |
| 358(4) sentence 2 | digital content under a linked contract: compensation under the conditions of § 356(6) no. 2 | encoded | linked: `the consumer owes compensation for digital content under the linked contract` | N | law layer and tests |
| 358(4) sentence 3 | a linked instalment delivery contract: the sections listed | inert | a cross-reference, as sentence 1 | none | not asked |
| 358(4) sentence 4 | no claim for interest and costs of unwinding the loan against the consumer | encoded | linked: `the lender may claim interest and costs of unwinding the loan from the consumer` | N | law layer and tests |
| 358(4) sentence 5 | the lender steps into the business's rights and duties if the loan had already reached the business | encoded | linked: `the lender steps into the business's rights and duties` | N | consumer |
| 358(4) (the list) | § 357(4) is not among the sections that apply | encoded | linked: `section 357(4) applies to the unwinding of the linked contract` (FALSE) | N | law layer and tests |
| 358(5) | subsections (2) and (4) do not apply to a loan that finances financial instruments | encoded | linked: inside `the consumer is no longer bound by the linked contract for goods or services`, `the consumer may refuse to repay the loan` | N | consumer |
| 359(1) and (2) | the consumer may refuse to repay the loan because of objections from the linked contract | encoded | linked: `the consumer may refuse to repay the loan` | N | consumer |
| 360(1) sentence 1 | a related contract: the consumer is no longer bound | encoded | linked: `the consumer is no longer bound by the related contract` | N | consumer |
| 360(1) sentence 2 | the unwinding follows § 358(4) sentences 1 to 3 | inert | a cross-reference, as § 358(4) sentence 1 | none | not asked |
| 360(1) sentence 3 | a timeshare or long-term holiday product: no cost for the related contract; § 357c(1) sentences 2 and 3 correspondingly | encoded | linked: `the consumer bears any cost of the related contract` (the correspondingly applied reimbursement is the function of § 357c); the sentence names the timeshare contract and the long-term holiday product only, so a brokerage or exchange contract, which has its own kind, gets no answer (fork W24) | N | law layer and tests |
| 360(2) | what a related contract is | encoded | the two facts of `Linked facts` (`contract is related to the withdrawn contract`, `loan solely finances the withdrawn contract and names the business's performance exactly`), taken as inputs | N | consumer |
| 361(1) | no further claims against the consumer because of the withdrawal | encoded | linked: `a claim against the consumer because of the withdrawal exists` | N | law layer and tests |
| 361(2) | no departure to the consumer's disadvantage; circumventing arrangements | encoded | linked: `an agreement that departs from the subtitle binds the consumer`, `the subtitle applies to an arrangement that circumvents it` | N | law layer and tests |
| 361(3) | the business bears the burden of proof for the start of the period | encoded | linked: `who bears the burden of proof for the start of the period` | N | both |
| §§ 312b, 312c, 312g, 474, 481 to 485, 491 to 495, 506, 650i, 13, 14 | the definitions of the contract types the subtitle routes by, and the grants of the right ("Wird einem Verbraucher durch Gesetz ein Widerrufsrecht ... eingeräumt") | out-of-scope | other sections; the kind of contract is an input (fork W20) and a right under § 355 is taken as given | none | the kind is the first input of every question |
| Art. 242, 246, 246a, 246b, 247, 249 EGBGB; §§ 312f, 327p, 482, 482a, 492, 494(7) | what the information must contain, the confirmation, the mandatory details | out-of-scope | rules of the Introductory Act and of other sections, not in the deposit; the encoding takes the day the business had given the information as complete (fork W6) | none | the days are inputs |

## 5. Fork register

The register is `registers/fork-register.json` (29 entries, validated against the `fork-register` schema, section 7); this section is generated from it, so the two cannot differ.
Every taken reading below is **taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it**.
The ids carry the letter W (Widerruf), so that they cannot be mistaken for the forks F1 to F20 of the limitation row: the copied module `vj-nouns.l4` still carries that row's comments, which cite its F2 and F16, and it was not edited (`vj-law-fristen.l4` carries no fork citation).
"Hand calculation, not run" marks a figure for another reading that the code has no switch for, so no test runs it; where a twin function or question runs the reading, the entry names it (W1, W5, W10, W15).
Each heading is the question the fork settles; `Where` names the definition the fork sits at.

### W1: Is a last day on a Saturday, Sunday or holiday moved to the next working day?

Provisions: BGB § 193; BGB § 355(1); BGB § 355(2); BGB § 356(4).
Where: `wd-law-right.l4`, `the last day to send the declaration`.
The text: "Ist an einem bestimmten Tage oder innerhalb einer Frist eine Willenserklärung abzugeben oder eine Leistung zu bewirken und fällt der bestimmte Tag oder der letzte Tag der Frist auf einen Sonntag, einen am Erklärungs- oder Leistungsort staatlich anerkannten allgemeinen Feiertag oder einen Sonnabend, so tritt an die Stelle eines solchen Tages der nächste Werktag."

- **shiftBoth** (taken): A withdrawal is "eine Willenserklärung ... innerhalb einer Frist abzugeben": § 193 moves the last day, whether of the 14 days or of the outer limit, to the next working day when it falls on a Saturday, a Sunday or a public holiday at the consumer's place.
- **shiftNeither** (live): The last day is fixed by § 188; § 193 is for the performance of a due act and does not reach the day a right of withdrawal expires. Run by the twin question "... if section 193 does not move the last day".
- **shiftOrdinaryOnly** (live): § 193 moves the last day of the 14 days, a Frist, but not the day a right "erlischt spätestens", the outer limit.

Taken: **shiftBoth**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The declaration of withdrawal is the very case § 193 names, a declaration to be given within a period; the outer limit is the last day for that same declaration, so it is moved as well. The limitation row took the opposite reading for the end of a limitation period (no declaration or performance is due then); here one is. A reader should say whether the outer limit, on which the text says the right "erlischt", is a Frist in the sense of § 193.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 F1 (contract Saturday 7 February 2026: last day Saturday 21 February moved to Monday 23 February; with 23 February a holiday, Tuesday 24 February; the twin gives 21 February) and F2 (outer limit Sunday 21 February 2027 moved to Monday 22 February 2027).
Witness: wd-cases-seat.l4 Case C.
Note: Hand calculation, not run: under shiftOrdinaryOnly the right of case F2 (the information never given) would end on Sunday 21 February 2027, not on Monday 22 February; the code has no switch for it.
Note: The twin `the last day to send the declaration, if section 193 does not apply` runs shiftNeither.

### W2: Is the day on which a late instruction is completed counted as the first day of the 14 days?

Provisions: BGB § 356(3) sentence 1; BGB § 187(1); BGB § 187(2).
Where: `wd-law-right.l4`, `the day the period runs from`.
The text: "Die Widerrufsfrist beginnt nicht, bevor der Unternehmer den Verbraucher entsprechend den Anforderungen des Artikels 246a § 1 Absatz 2 Satz 1 Nummer 1 des Einführungsgesetzes zum Bürgerlichen Gesetzbuche unterrichtet hat."

- **dayAfterTheInformation** (taken): The completion of the information is an event within a day: § 187(1) does not count that day, the first day is the next, and the 14th day is the information day plus 14.
- **informationDayCounts** (live): The period "beginnt" with the information; if the information is given at the beginning of a day that day counts (§ 187(2)) and the 14th day is the information day plus 13.

Taken: **dayAfterTheInformation**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: Nothing says the information is given at the beginning of a day, and a person who gives information does so at some time in the day. The same reading is taken for the other starting events (the contract, the receipt of goods, the supply of missing details).
Divergence: observable; status: resolved.
Witness: wd-tests.l4 A2 (information Thursday 19 November 2026: first day 20 November, last day 3 December 2026).
Note: Hand calculation, not run: under informationDayCounts the last day of case A2 would be Wednesday 2 December 2026.

### W3: Does a late instruction still end the right at twelve months and 14 days, or does the consumer then get the full 14 days?

Provisions: BGB § 356(3) sentence 1; BGB § 356(4) sentence 1.
Where: `wd-law-right.l4`, `the last day to send the declaration`.
The text: "Das Widerrufsrecht erlischt spätestens zwölf Monate und 14 Tage nach dem in Absatz 2 oder § 355 Absatz 2 Satz 2 genannten Zeitpunkt."

- **outerLimitCutsTheFourteenDays** (taken): The 14 days run from the late instruction, and the right ends "spätestens" 12 months and 14 days after the delivery: whichever comes first ends it. An instruction on 25 March 2027 for a delivery on 16 March 2026 leaves 5 days, not 14.
- **fourteenDaysAlwaysRun** (rejected): A late instruction always gives the consumer the full 14 days, because the period cannot start before the information; the outer limit matters only where no instruction was ever given. (rejected: § 356(3) sentence 1 only postpones the start of the period; § 356(4) sentence 1 is an unqualified "erlischt spätestens" counted from the time named in subsection (2), not from the instruction. The text of Directive 2011/83/EU Art. 10, read in the Legal Data Hunter database (source EU/EUR-Lex, document 32011L0083#art=10) on 2026-11-30 and not in the Official Journal, points the same way: where the trader gave no information the period expires 12 months from the end of the initial period (Art. 10(1)); where it gave it within 12 months of the delivery day the period expires 14 days after receipt (Art. 10(2)); information given after that is not within Art. 10(2), and my reading is that the 12-month end of Art. 10(1) stands)

Taken: **outerLimitCutsTheFourteenDays**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: "Erlischt spätestens" is a last day stated without exception, and its starting point is the time named in subsection (2), not the information. The cut bites only after the 12-month anniversary of the delivery: an instruction on the anniversary (16 March 2027 in the case below) still gets the full 14 days, to 30 March 2027; one on 17 March gets 13; one after 30 March gets none (hand calculation, not run, apart from the 25 March and 5 April cases). A reviewer may still check the reading against the Directive's Official Journal text and the case law, which this row did not read.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 A5 (information Thursday 25 March 2027: the 14 days would end on 8 April 2027, the right ends on 30 March 2027) and A6 (information Monday 5 April 2027, after the outer limit: a declaration sent on 10 April 2027 is too late).
Note: Hand calculation, not run: under fourteenDaysAlwaysRun case A5 would end on Thursday 8 April 2027 and case A6 on Monday 19 April 2027; the code has no switch for it.

### W4: Which receipts count, and when is a delivery the last one?

Provisions: BGB § 356(2) no. 1 (a) to (d).
Where: `wd-nouns.l4`, `Withdrawal case`.
The text: "sobald der Verbraucher oder ein von ihm benannter Dritter, der nicht Frachtführer ist, die Waren erhalten hat,"

- **personStatesQualifyingReceipt** (taken): The person gives the days on which the consumer, or a third party the consumer named who is not the carrier, received goods, and says whether the last good or consignment has arrived. For modes (b) and (c) there is a last good only when the person says all have arrived.
- **latestDayGivenIsTheLast** (rejected): The encoding takes the latest day given as the day of the last good, whether or not more are due, so the period begins with each delivery and moves on with the next. (rejected: the text says "die letzte Ware": until the last good has arrived there is none, and a period that began and was then moved on by a later delivery is not what the text says)

Taken: **personStatesQualifyingReceipt**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The carrier exclusion and the notion of the last good are facts the person can state; the encoding does not guess which delivery is the last.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 B1 and B2 (the last good received: 25 March 2026; not yet received: no day, the period has not begun), B3 and B4.
Note: Hand calculation, not run: under latestDayGivenIsTheLast case B2 would run from 20 March 2026 and end on 3 April 2026.

### W5: In "twelve months and 14 days", are the months counted first or the days?

Provisions: BGB § 356(4) sentence 1; BGB § 188(2); BGB § 188(3); BGB § 189(2).
Where: `wd-law-right.l4`, `twelve months and 14 days after`.
The text: "Das Widerrufsrecht erlischt spätestens zwölf Monate und 14 Tage nach dem in Absatz 2 oder § 355 Absatz 2 Satz 2 genannten Zeitpunkt."

- **monthsFirst** (taken): The twelve months are counted first (§ 188(2) and (3)) and the 14 days after them, as § 189(2) counts the 15 days of a half month last after whole months.
- **daysFirst** (live): The 14 days are counted first and twelve months after the day they end. Run by the twin `the last day of the outer limit, counting the 14 days first`. The best case for it: Directive 2011/83/EU Art. 10(1), in the Legal Data Hunter database (source EU/EUR-Lex, document 32011L0083#art=10), read on 2026-11-30, says the withdrawal period expires "12 months from the end of the initial withdrawal period", which is the 14 days first and the twelve months after them; a reviewer who reads the German text in conformity with the Directive would take this order, and it differs from the taken reading only where 29 February lies inside the 14 days of one count and not of the other.

Taken: **monthsFirst**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The words are "zwölf Monate und 14 Tage", months named first, and § 189(2) says that in a period of whole months and a half month the days are counted last. The two orders differ where 29 February lies inside the 14 days of one count and not of the other (the 14 days are counted a year apart in the two orders); G1 is such a case, A1 has no 29 February in either and agrees.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 G1 (contract Tuesday 15 February 2028: months first 1 March 2029, days first 28 February 2029).
Witness: wd-cases-seat.l4 Case B.
Note: The two orders agree outside the end of February: the outer limit of case A1 is 30 March 2027 both ways (wd-tests.l4 G1, last assertion).

### W6: Does a faulty or incomplete instruction start the period?

Provisions: BGB § 356(3) sentence 1; BGB § 356b(1); BGB § 356c(3); BGB § 356c(4); BGB § 356d(1); BGB § 356e.
Where: `wd-law-right.l4`, `the day the requirements are met`.
The text: "Die Widerrufsfrist beginnt nicht, bevor der Unternehmer den Verbraucher entsprechend den Anforderungen des Artikels 246a § 1 Absatz 2 Satz 1 Nummer 1 des Einführungsgesetzes zum Bürgerlichen Gesetzbuche unterrichtet hat."

- **onlyACompleteInstructionStartsThePeriod** (taken): The period starts only when the instruction is as complete and as correct as the cited Article of the Introductory Act requires; the person states the day it was complete, and the encoding makes no judgment of its own.
- **anyInstructionStartsThePeriod** (rejected): Any instruction on the right starts the period, whatever it left out. (rejected: the text says "entsprechend den Anforderungen")

Taken: **onlyACompleteInstructionStartsThePeriod**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The requirements are in the Introductory Act, which is not in the deposit; whether an instruction met them is a judgment handed to a court, answered here as a fact the person states. A faulty instruction is the same as none until the day a correct one is given.
Divergence: unassessed; status: resolved.
Note: No test: the day is an input.

### W7: From which day do the consumer's 14 days for sending the goods back run?

Provisions: BGB § 355(3) sentence 2; BGB § 355(3) sentence 3; BGB § 357(1).
Where: `wd-law-effects.l4`, `the last day for the consumer to return what was received`.
The text: "Bestimmt das Gesetz eine Höchstfrist für die Rückgewähr, so beginnt diese für den Unternehmer mit dem Zugang und für den Verbraucher mit der Abgabe der Widerrufserklärung."

- **abgabeIsTheSending** (taken): The consumer's 14 days run from the day the declaration was sent (its Abgabe) and need no receipt; the business's run from the day it reached the business (its Zugang).
- **abgabeIsTheReceipt** (live): The consumer's days run from the same day as the business's, the day the declaration reached the business.

Taken: **abgabeIsTheSending**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The sentence sets Zugang for the business and Abgabe for the consumer side by side, so they are two days; "Abgabe" of a declaration that needs receipt is the sending of it, as § 355(1) sentence 5 treats the sending. A declaration made by telephone or in person has no separate sending day: the person gives the day it was made.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 J (sent Monday 30 November 2026: the consumer's last day is Monday 14 December; the business's, from receipt on 2 December, Wednesday 16 December).
Note: Hand calculation, not run: under abgabeIsTheReceipt the consumer's last day in case J would be Wednesday 16 December 2026.

### W8: On the day the business completes its performance, may the consumer still withdraw?

Provisions: BGB § 356(5); BGB § 356(6).
Where: `wd-law-right.l4`, `the day the right ended by performance`.
The text: "Das Widerrufsrecht erlischt bei Verträgen über die Erbringung von Dienstleistungen auch unter folgenden Voraussetzungen:"

- **endedOnTheDay** (taken): The right ends "mit der vollständigen Erbringung": on the day of complete performance. A declaration sent that day is too late; one sent the day before is in time.
- **endedAfterTheDay** (live): The right ends with the end of the day of complete performance: a declaration sent that day is still in time.

Taken: **endedOnTheDay**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: A day is the encoding's finest grain; the text gives the moment of complete performance and a declaration is sent at some time in the day. The earlier reading protects the business from a declaration sent after the performance it saw complete. A reviewer may prefer the later one, which favours the consumer.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 H1 (performance complete Friday 20 March 2026: sent 19 March in time, 20 March too late).
Witness: wd-cases-seat.l4 Case I.
Note: Hand calculation, not run: under endedAfterTheDay the declaration sent on 20 March 2026 in H1 would be in time and the one sent on 21 March too late.

### W9: May the consumer withdraw before the period has begun?

Provisions: BGB § 355(1) sentence 1; BGB § 355(1) sentence 5; BGB § 355(2).
Where: `wd-law-right.l4`, `a declaration sent on a day is in time`.
The text: "Zur Fristwahrung genügt die rechtzeitige Absendung des Widerrufs."

- **noEarlierLimit** (taken): A declaration sent before the period has begun (before the goods arrive, say) is in time: the text names only an end.
- **onlyInsideThePeriod** (live): "Fristgerecht" means within the period: a declaration sent before the period begins is not in time.

Taken: **noEarlierLimit**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: Nothing in §§ 355 to 361 says the right cannot be exercised once the contract is made, and the period is set up as a time by which the declaration must have been sent. A reviewer should say whether the right can be exercised before the period begins.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 A1 (a declaration sent on 13 March 2026, before the goods arrived on 16 March, is in time).
Note: Hand calculation, not run: under onlyInsideThePeriod that declaration would not be in time.

### W10: Is the last day for the refund, or for the return, moved off a rest day?

Provisions: BGB § 193; BGB § 355(3); BGB § 357(1); BGB § 357b(1).
Where: `wd-law-effects.l4`, `the last day for the business to return what it received`.
The text: "Ist an einem bestimmten Tage oder innerhalb einer Frist eine Willenserklärung abzugeben oder eine Leistung zu bewirken und fällt der bestimmte Tag oder der letzte Tag der Frist auf einen Sonntag, einen am Erklärungs- oder Leistungsort staatlich anerkannten allgemeinen Feiertag oder einen Sonnabend, so tritt an die Stelle eines solchen Tages der nächste Werktag."

- **shiftThePerformanceDay** (taken): The refund is "eine Leistung zu bewirken" within a period: § 193 moves a last day on a rest day at the business's place to the next working day; the consumer's return is moved by the consumer's holidays.
- **noShiftOfTheDays** (live): The 14 (or 30) days are a maximum stated in days and end on the 14th day (or 30th), whatever the day of the week.

Taken: **shiftThePerformanceDay**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: § 193 names a performance to be rendered within a period; a refund is one. The twin `... if section 193 does not apply` gives the other reading.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 K (received Saturday 6 February 2027: Monday 22 February 2027; the twin 20 February; financial services with a holiday on 1 January 2027: Monday 4 January 2027).
Witness: wd-cases-seat.l4 Case C.

### W11: Do the two kinds of consumer loan take the 30 days of the financial-services rule?

Provisions: BGB § 357b(1); BGB § 357b(3).
Where: `wd-law-effects.l4`, `the number of days for returning what was received`.
The text: "Die empfangenen Leistungen sind spätestens nach 30 Tagen zurückzugewähren."

- **loansTakeThirtyDays** (taken): § 357b is headed "Verträgen über Finanzdienstleistungen" and its subsection (3) deals with consumer loans, so subsection (1) reaches them: 30 days.
- **loansHaveNoFixedDays** (live): Subsection (1) speaks of contracts for financial services and subsection (3) separately of loans; for a loan only the "unverzüglich" of § 355(3) sentence 1 applies, with no day.

Taken: **loansTakeThirtyDays**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The section sits under one heading and (3) is one of its subsections; a consumer loan is a financial service. The reading is the encoder's and not a statement about how courts class a loan.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 K (a general loan and a loan secured on land: 30 days).
Note: Hand calculation, not run: under loansHaveNoFixedDays the function answers NOTHING for a loan.

### W12: Where a condition of a duty is not met, is the answer "no" or no answer?

Provisions: BGB § 357(5); BGB § 357a(1); BGB § 357a(2); BGB § 357e; BGB § 356a(4).
Where: `wd-law-effects.l4`, `the consumer bears the direct costs of sending the goods back`.
The text: "Der Verbraucher trägt die unmittelbaren Kosten der Rücksendung der Waren, wenn der Unternehmer den Verbraucher nach Artikel 246a § 1 Absatz 2 Satz 1 Nummer 2 des Einführungsgesetzes zum Bürgerlichen Gesetzbuche von dieser Pflicht unterrichtet hat."

- **failedGateIsFalse** (taken): A duty or a liability the text lays down "wenn" or "ist" a condition holds answers JUST FALSE where the condition does not hold (the rule of the encoding guide for conditions the text introduces with "if").
- **failedGateIsNothing** (live): Where the condition does not hold the section says nothing, and the consumer may still bear the cost or owe compensation under other law, so the answer is NOTHING.

Taken: **failedGateIsFalse**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: Taken under the convention in docs/ENCODING-GUIDE.md, section "Rulings on negatives and legal effects", paragraph "In short": a condition the text introduces with "if" answers JUST FALSE where it fails. The guide calls it the convention of 2026-10-29 and leaves reading (a), that a failed "if" counts as the text's no, open for a lawyer (docs/design-question-false-or-nothing.md, section 2). The sites here are duties and liabilities of the consumer or the business, not grants: § 357(5), § 357a(1) and (2), § 357e, § 356a(4), § 357c(2), § 357b(2) sentence 1.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 L (§ 357(5): the business did not tell the consumer: FALSE) and M (§ 357a(1): not informed by the day of the declaration: FALSE).
Note: Hand calculation, not run: under failedGateIsNothing each of those answers would be NOTHING.

### W13: On the day the goods come back or dispatch is proved, may the business still hold the refund back?

Provisions: BGB § 357(4); BGB § 356c(3); BGB § 356c(4).
Where: `wd-law-effects.l4`, `the business may refuse to refund on a day`.
The text: "Bei einem Verbrauchsgüterkauf kann der Unternehmer die Rückzahlung verweigern, bis er die Waren zurückerhalten hat oder der Verbraucher den Nachweis erbracht hat, dass er die Waren abgesandt hat."

- **theEventDayEndsIt** (taken): On the day the goods are back, or the proof of dispatch is given, the business may no longer refuse; and a timeshare instruction or information given on the day of the contract counts as given before it.
- **theEventDayStillOpen** (live): The business may still refuse on that day, and the right to refuse ends with it; an instruction given on the day of the contract is "missing at the conclusion".
- **noDueDayAfterTheRetention** (live): The subtitle sets a latest day for the refund (§ 357(1), counted from the receipt of the declaration) and a right to hold it back until the goods are back (§ 357(4)); where the retention ends after the latest day the text names no day on which the refund then falls due (§ 355(3) sentence 1, "unverzüglich", gives none), so "is the refund overdue" has no answer: NOTHING. This is the independent tester's reading (X02, an expected failure), and its best case is that "overdue" in German law is default, with rules of its own in other sections that this row did not read, so a day after which the refund is overdue is the encoder's word and not a statement of the Code. Two further points for it: after the retention ends, "unverzüglich" (§ 355(3) sentence 1) still allows the business some time to pay, so the day the retention ends is not yet a day of default; and under the reading `theEventDayStillOpen` the independent test X02 itself answers FALSE (hand calculation, not run): the goods came back on 26 June 2026, and on that day the business may still refuse.

Taken: **theEventDayEndsIt**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: "Bis" with a perfect tense: once he "hat" the goods, he may no longer refuse. The same-day edge is a grain of the encoding (days) and not a ruling; a reviewer may prefer the other. The second site (a timeshare instruction on the contract day) has no test. The refund is read as due, once the retention ends after the latest day, on the day the retention ends (the question `the refund is overdue on a day`); the third reading above is the independent tester's and is not run by any twin.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 J (proof of dispatch on Friday 11 December 2026: may refuse on the 10th, not on the 11th).
Witness: tests-independent.l4 X02 (goods back after the latest refund day: the tester expected no answer, the encoding says overdue; an expected failure).
Note: Hand calculation, not run: under theEventDayStillOpen the business could still refuse on the day the goods come back, so in the late-return case of group J (goods back and proof on 18 December 2026) the refund would be overdue from 19 December instead of 18 December; in the on-time case (11 December) nothing changes, because the 14 days end on 16 December.

### W14: By when must the business have told the consumer of the right for compensation for loss in value to be owed?

Provisions: BGB § 357a(1) no. 2; BGB § 357d sentence 3.
Where: `wd-law-effects.l4`, `the business had informed the consumer by the day of the declaration`.
The text: "der Unternehmer den Verbraucher nach Artikel 246a § 1 Absatz 2 Satz 1 Nummer 1 des Einführungsgesetzes zum Bürgerlichen Gesetzbuche über dessen Widerrufsrecht unterrichtet hat."

- **informedByTheDayOfTheDeclaration** (taken): The information must have been given by the day the declaration was sent.
- **informedBeforeTheHandling** (live): The information must have been given before the consumer handled the goods; the encoding has no day of handling and cannot run this reading.
- **informedAtAnyTime** (live): Information given at any time counts, even after the declaration.

Taken: **informedByTheDayOfTheDeclaration**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The perfect tense is read at the time of the withdrawal, which is when the compensation is claimed; the handling has no day in the facts.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 M (information 19 November 2026, declaration sent 15 November: FALSE; sent 30 November: TRUE).
Note: Hand calculation, not run: under informedAtAnyTime the declaration sent 15 November 2026 would give TRUE.

### W15: How many days does "the time between payout and repayment" count?

Provisions: BGB § 357b(3) sentence 1.
Where: `wd-law-effects.l4`, `the number of days the agreed borrowing rate runs`.
The text: "Im Falle des Widerrufs von Verbraucherdarlehensverträgen hat der Darlehensnehmer für den Zeitraum zwischen der Auszahlung und der Rückzahlung des Darlehens den vereinbarten Sollzins zu entrichten."

- **paymentDayExcludedRepaymentDayIncluded** (taken): The day of payout is not counted and the day of repayment is (§ 187(1) by analogy): 214 days from 4 May to 4 December 2026.
- **bothDaysCount** (live): The day of payout counts too: 215 days. Run by the twin `... counting the day of payout`.
- **neitherDayCounts** (live): "Zwischen" excludes both: 213 days.

Taken: **paymentDayExcludedRepaymentDayIncluded**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: Interest on a loan runs from the day after payout to the day of repayment in the usual count; the text says only "Zeitraum zwischen".
Divergence: observable; status: resolved.
Witness: wd-tests.l4 M (payout Monday 4 May 2026, repayment Friday 4 December 2026: 214; twin 215).
Witness: wd-cases-seat.l4 Case F.
Note: Hand calculation, not run: under neitherDayCounts the count would be 213.

### W16: Is "told of the right" a separate fact from the completion of the information?

Provisions: BGB § 356(3) sentence 2; BGB § 356(4) sentence 2; BGB § 356b(2) sentence 5.
Where: `wd-nouns.l4`, `Withdrawal case`.
The text: "Bei Verträgen über Finanzdienstleistungen gilt Satz 1 nicht, wenn der Verbraucher nicht nach Artikel 246b § 1 Absatz 1 Nummer 16 des Einführungsgesetzes zum Bürgerlichen Gesetzbuche über sein Widerrufsrecht belehrt wurde."

- **separateFacts** (taken): "Told of the right of withdrawal" (Art. 246b § 1(1) no. 16) and "the information was completed" (Art. 246b § 2(1)) are two facts: the first decides whether an outer limit applies, the second when the period begins.
- **oneFact** (live): Telling the consumer of the right is part of the information whose completion starts the period; one date serves both.

Taken: **separateFacts**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The text cites two different provisions of the Introductory Act for the two things.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 C4 (told: outer limit 16 March 2027; not told: none).

### W17: Does the extension of the loan's period also lift the outer limit?

Provisions: BGB § 358(2a).
Where: `wd-law-linked.l4`, `the last day to withdraw from the loan, with the return period`.
The text: "verlängert sich die Frist für die Erklärung des Widerrufs des Darlehensvertrags bis zum Ablauf der Frist für die Rückgabe der Ware."

- **extendsTheOrdinaryPeriodOnly** (taken): The 14 days of the loan's period run to the end of the return period; the loan's outer limit still ends the right if it comes first.
- **extendsTheWholeRight** (live): The right to withdraw from the loan lasts to the end of the return period whatever the outer limit.

Taken: **extendsTheOrdinaryPeriodOnly**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The text says "die Frist" and the outer limit is a separate "erlischt spätestens".
Divergence: unassessed; status: resolved.
Note: No test tells the two readings apart: the outer limit of the tested loans is a year away. The extension itself is tested: wd-tests.l4 N (a loan made 2 March 2026 linked with a purchase returnable until 15 April 2026: 15 April 2026).

### W18: Has a loan that reaches the business on the day the withdrawal reaches it "already" reached it?

Provisions: BGB § 358(4); BGB § 355(1).
Where: `wd-law-linked.l4`, `the lender steps into the business's rights and duties`.
The text: "Der Darlehensgeber tritt im Verhältnis zum Verbraucher hinsichtlich der Rechtsfolgen des Widerrufs in die Rechte und Pflichten des Unternehmers aus dem verbundenen Vertrag ein, wenn das Darlehen dem Unternehmer bei Wirksamwerden des Widerrufs bereits zugeflossen ist."

- **onOrBeforeTheDayOfReceipt** (taken): The withdrawal takes effect when it reaches the business; the loan has "bereits" reached the business if it did so on or before that day.
- **strictlyBeforeTheDayOfReceipt** (live): "Bereits" means before the day the declaration reached the business.
- **whenTheLenderLearns** (live): The withdrawal takes effect against the lender when the lender learns of it, which the facts do not give.

Taken: **onOrBeforeTheDayOfReceipt**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The effect of a declaration that needs receipt begins with its receipt; the same-day edge is the grain of the encoding.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 N (loan paid 2 April 2026, the day the declaration reached the business: TRUE; 5 April: FALSE).
Note: Hand calculation, not run: under strictlyBeforeTheDayOfReceipt the 2 April case would be FALSE.

### W19: Where the text grants a right only in some cases, is the answer outside them "no" or no answer?

Provisions: BGB § 357(4); BGB § 359(1); BGB § 357b(3) sentence 2.
Where: `wd-law-effects.l4`, `the business may refuse to refund on a day`.
The text: "Der Verbraucher kann die Rückzahlung des Darlehens verweigern, soweit Einwendungen aus dem verbundenen Vertrag ihn gegenüber dem Unternehmer, mit dem er den verbundenen Vertrag geschlossen hat, zur Verweigerung seiner Leistung berechtigen würden."

- **nothingOutsideTheGrant** (taken): For a case outside a grant (the business's right to refuse for a contract that is not a sale of goods; the consumer's right to refuse repayment with no objection) the section says nothing: NOTHING. Where the text closes the grant itself ("bis", "Dies gilt nicht", "erst") the answer is FALSE.
- **falseOutsideTheGrant** (live): A grant that does not apply means the right does not exist: FALSE. The best case for it, and the independent tester's reading in F16 (an expected failure): § 357(4) is written for the sale of goods, so for a service contract the business has no right under it to hold the refund back, and a consumer asking "may the business hold my refund back?" is helped by a flat no; NOTHING looks like missing data and cannot be told from a question the encoding did not understand.

Taken: **nothingOutsideTheGrant**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: Taken under the entry "Functions named for a grant or a power" in docs/ENCODING-GUIDE.md, which the guide itself marks as not confirmed by the maintainer: a function named for a grant or a power whose "if" gate failed answers NOTHING, with one fork line; JUST FALSE stays where the text closes the gate itself ("only if", "unless", "until") and for a bar, a duty or the provision's own question; grants gated by "where", "when" or "upon" are listed and not changed. The functions here are the "may refuse" functions of § 357(4) and § 359(1) and the grants of § 357b(3) sentence 2; their gates are "bei" (in the case of) and "soweit" (to the extent), which the guide's list does not name, so they are listed here for the maintainer or a lawyer.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 K (case C1, a contract that is not a sale of goods: no retention right, NOTHING) and N (§ 359, no objection: NOTHING).
Note: Hand calculation, not run: under falseOutsideTheGrant those answers would be FALSE.

### W20: Does the encoding work out which kind of contract it is, or take it from the person?

Provisions: BGB § 356(2) no. 1; BGB § 312b; BGB § 312c; BGB § 474; BGB § 491.
Where: `wd-nouns.l4`, `Kind of contract`.
The text: "bei einem Verbrauchsgüterkauf,"

- **kindIsAnInput** (taken): The person names the kind of contract; the definitions of distance and off-premises contracts, consumer sales, loans and timeshare contracts, which are outside §§ 355 to 361, are not encoded.
- **kindIsDerived** (live): The kind is worked out from facts (where the contract was made, who the parties are, what is sold); this needs §§ 312b, 312c, 474 and 491 ff., which are not in the deposit.

Taken: **kindIsAnInput**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The brief puts those sections out of scope; the answer is conditional on the kind the person states.
Divergence: unassessed; status: resolved.
Note: No test: the kind is an input.

### W21: Does the deemed receipt of § 356a(5) start the business's days for the refund?

Provisions: BGB § 356a(5); BGB § 355(3) sentence 2.
Where: `wd-law-right.l4`, `the declaration counts as received in the period under section 356a(5)`.
The text: "Die Widerrufserklärung des Verbrauchers gilt als dem Unternehmer innerhalb der Widerrufsfrist zugegangen, wenn er die Widerrufserklärung nach Absatz 3 vor Ablauf dieser Frist über die Widerrufsfunktion versandt hat."

- **refundClockFromTheActualReceipt** (taken): The fiction concerns the period, whether the declaration came "innerhalb der Widerrufsfrist"; the business's 14 days still run from the day the declaration actually reached it.
- **refundClockFromTheSending** (live): The declaration is deemed received when sent through the function, so the business's days run from the sending.

Taken: **refundClockFromTheActualReceipt**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The sentence says the declaration is deemed received within the period; it does not say on which day. Subsection (4) makes the business confirm the date and time of receipt.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 I (§ 356a(5): sent through the function on the last day: counts as received in the period).
Note: Hand calculation, not run: under refundClockFromTheSending the business's last day in case J would be Monday 14 December 2026 and not Wednesday 16 December.
Note: For the question whether the declaration is in time the fiction adds nothing to § 355(1) sentence 5 (finding in NOTES.md).

### W22: While the day that fixes the outer limit has not come, is the outer limit counted provisionally from the contract day?

Provisions: BGB § 356b(2) sentence 4; BGB § 356c(2) sentence 2; BGB § 356(2) no. 1 (b); BGB § 356(2) no. 1 (c).
Where: `wd-law-right.l4`, `the last day of the outer limit`.
The text: "Das Widerrufsrecht bei einem Immobiliar-Verbraucherdarlehensvertrag erlischt spätestens zwölf Monate und 14 Tage nach dem Vertragsschluss oder nach dem in Absatz 1 genannten Zeitpunkt, wenn dieser nach dem Vertragsschluss liegt."

- **noDayWhileTheEventIsOutstanding** (taken): While the event that fixes the day the outer limit is counted from has not happened (the loan document not yet made available, the contract document of a timeshare contract not yet received, the last good not yet delivered), no outer day is named: NOTHING.
- **provisionalDayFromTheContract** (live): Until then the outer limit is counted from the contract day, and moves later if the event comes after it.

Taken: **noDayWhileTheEventIsOutstanding**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The answer "the latest day my right can end" would otherwise be a day that moves when the document arrives; the encoding names a day only when the day it is counted from has come. A reviewer may prefer the provisional day.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 D6 (a loan secured on land with no document yet: no outer day) and E5 (a timeshare contract whose document has not been received: no outer day), B2 (several goods, the last not yet received).
Note: Hand calculation, not run: under provisionalDayFromTheContract case D6 would have the outer limit 16 March 2027 (2 March 2027 + 14 days) until the document came.

### W23: Where a section is limited to a kind of contract, is the answer for another kind "no" or no answer?

Provisions: BGB § 356c(1); BGB § 356a(1); BGB § 355(1) sentence 2.
Where: `wd-law-right.l4`, `the declaration must be made in text form`, `the business must offer an online withdrawal function`.
The text: "Der Widerruf ist in Textform zu erklären."

- **nothingOutsideTheSection** (taken): A section that is limited in its own wording to a kind of contract (§ 356c(1) to the four kinds of § 356c; § 356a(1) to distance contracts made through an online interface) says nothing about a contract outside that kind, so a question about the duty answers NOTHING there.
- **falseOutsideTheSection** (live): For the ordinary distance sale the answer to "must I make my declaration in text form?" is no: § 355(1) sentence 2 requires only a declaration to the business and no form; and for a telephone sale the answer to "must I offer an online withdrawal function?" is no, because § 356a(1) names only contracts made through an online interface. A flat no is the answer the person acting on the question needs, and NOTHING reads as missing data. This is the independent tester's reading (E06 and E08, expected failures).

Taken: **nothingOutsideTheSection**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The convention of docs/ENCODING-GUIDE.md, section "Rulings on negatives and legal effects", gives NOTHING where the text limits a grant or a prohibition in its own wording and the case falls outside the limit, and docs/design-question-false-or-nothing.md records the question as open (reading (b) there); a duty or a form requirement limited to a kind of contract is treated alike, which is the encoder's extension of that wording. Fork W12 gives FALSE where a condition the person states has failed; the difference is that here the kind of contract, which the section itself names, is what takes the case outside.
Divergence: observable; status: resolved.
Witness: tests-independent.l4 E06 (a sale of goods: no text form, expected FALSE, got NOTHING) and E08 (a telephone sale: no online function, expected FALSE, got NOTHING); expected failures.
Witness: wd-tests.l4 P and wd-cases-seat.l4 case J (the same functions answer TRUE for the kinds the sections name).
Note: Hand calculation, not run: under falseOutsideTheSection both functions would answer JUST FALSE for the contracts outside the section; the code has no switch for it.

### W24: Does § 360(1) sentence 3 reach a brokerage or exchange contract?

Provisions: BGB § 356c; BGB § 357c(1); BGB § 360(1) sentence 3.
Where: `wd-nouns.l4`, `Kind of contract`.
The text: "Widerruft der Verbraucher einen Teilzeit-Wohnrechtevertrag oder einen Vertrag über ein langfristiges Urlaubsprodukt, hat er auch für den zusammenhängenden Vertrag keine Kosten zu tragen"

- **splitTheKind** (taken): § 356c and § 357c speak to four kinds of contract (timeshare, long-term holiday product, brokerage, exchange system), and § 360(1) sentence 3 only to the first two. The kind list has the constructor `a timeshare contract or a long-term holiday product` for the first two and `a brokerage or exchange contract` for the others; § 356c and § 357c treat both alike, and § 360(1) sentence 3 answers NOTHING for the second.
- **oneKindForFour** (rejected): One kind for all four: § 360(1) sentence 3 then answers JUST FALSE for a brokerage or exchange contract as well, which reads the sentence wider than its words (the independent review found this wrong in the first version of this row). (rejected: the sentence names only the timeshare contract and the long-term holiday product, and the text is silent about the other two)

Taken: **splitTheKind**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The words of § 360(1) sentence 3 are narrower than § 356c and § 357c. The constructor that carried all four kinds under a name listing four was renamed after the independent review (an API adaptation of the independent tests' one use of it, in its own commit), so the name now says exactly what it covers. The row has nine match sites on the kind: eight (the base day, the requirements, the outer limit and the text form in wd-law-right.l4, and the four functions of § 357c in wd-law-effects.l4) treat both constructors alike, and one (§ 360(1) sentence 3 in wd-law-linked.l4) differs. No exported question reaches § 360(1) sentence 3, so the seats cannot give a wrong answer for it; a direct caller of the law module who chose the timeshare constructor for an exchange contract would get the timeshare answer there.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 N (the related contract of a timeshare: JUST FALSE; of a brokerage or exchange contract: NOTHING) and group Q (the cases of group E asked for the new kind: all eight alike sites asserted, and the one difference).
Note: Hand calculation, not run: under oneKindForFour the new kind would answer JUST FALSE at § 360(1) sentence 3.

### W25: Where it is not shown whether a loan and a contract are linked, does § 360(1) still free the consumer from a related contract?

Provisions: BGB § 360(1) sentence 1; BGB § 358(3).
Where: `wd-law-linked.l4`, `the consumer is no longer bound by the related contract`.
The text: "und liegen die Voraussetzungen für einen verbundenen Vertrag nicht vor, so ist er auch an seine auf den Abschluss eines damit zusammenhängenden Vertrags gerichtete Willenserklärung nicht mehr gebunden."

- **unsettledLinkIsNotLinked** (taken): Where it is not shown that the contracts are linked (the loan finances the other contract but no economic unit is shown), the condition "the requirements for a linked contract are not met" counts as met, and § 360(1) answers yes for a related contract. § 358(1) and (2), which need a link, answer no answer.
- **unsettledLinkNoAnswer** (live): The two sections exclude each other, so where the link is unsettled both stay open: § 360(1) also answers no answer. Its best case is the symmetry with § 358, and that a person whose link is unsettled is told that the question cannot be answered yet instead of being told they are free of the related contract.

Taken: **unsettledLinkIsNotLinked**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: "Liegen die Voraussetzungen ... nicht vor" is a negative condition; the encoding treats a link that is not shown as not present, so the related contract is answered. The reading is the encoder's, and the other leaves the person with no answer in a case the facts do not settle.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 N (the loan finances the other contract, no economic unit shown, a related contract: yes).
Note: Hand calculation, not run: under unsettledLinkNoAnswer that case would answer NOTHING; the code has no switch for it.

### W26: In § 356c(3) and (4), does the late information replace the document day or only add to it?

Provisions: BGB § 356c(3) sentence 1; BGB § 356c(4) sentence 1; BGB § 356c(2).
Where: `wd-law-right.l4`, `the day the requirements are met`.
The text: "so beginnt die Widerrufsfrist abweichend von Absatz 2 erst mit dem vollständigen Erhalt der vorvertraglichen Informationen und des Formblatts in der vorgeschriebenen Sprache."

- **laterOfDocumentAndInformation** (taken): The period begins on the later of the day subsection (2) names (the contract, or the day the consumer received the document) and the day the complete pre-contractual information and the complete instruction were received: the information is a further requirement on top of subsection (2).
- **informationReplacesTheDocumentDay** (live): "Abweichend von Absatz 2" displaces subsection (2)'s start: the period begins with the complete receipt of the information and the form, whatever day the document was received.

Taken: **laterOfDocumentAndInformation**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: "Erst mit" says the period does not begin earlier; the text does not say that a document received after the information leaves the period unaffected. The readings differ only where the document comes after the complete information.
Divergence: unassessed; status: resolved.
Note: No test puts the document after the complete information for a timeshare contract; the readings differ only there.

### W27: Do § 356(5) nos. 1 to 3 reach a contract for a financial service?

Provisions: BGB § 356(5) nos. 1 to 4; BGB § 356(3) sentence 2; BGB § 356(4) sentence 2.
Where: `wd-law-right.l4`, `the day the right ended by performance`.
The text: "4. bei einem Vertrag über die Erbringung von Finanzdienstleistungen, wenn der Vertrag von beiden Seiten auf ausdrücklichen Wunsch des Verbrauchers vollständig erfüllt ist, bevor der Verbraucher sein Widerrufsrecht ausübt."

- **onlyNoFourForFinancialServices** (taken): Nos. 1 to 3 are for the other service contracts, and no. 4 is the case for a contract for financial services, with its own conditions (performance by both sides at the consumer's express wish, before the consumer withdraws). For a financial service the business's performance alone does not end the right, whatever the price.
- **nosOneToThreeReachFinancialServices** (live): The introductory words of subsection (5) speak of "Verträgen über die Erbringung von Dienstleistungen" and nos. 1 to 3 add no limit, so a financial service, which is a service in ordinary usage (the deposit defines no term), ends by performance under nos. 1 to 3 as well as under no. 4. The best case: no. 4 would not be redundant on this reading, because it ends the right on performance by both sides at the consumer's express wish without the confirmation of knowledge that no. 2 requires, and the "auch" that opens subsection (5) governs all four numbers alike and singles out none.

Taken: **onlyNoFourForFinancialServices**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: Taken on the argument of the independent delta review of 2026-12-02, after the first version of this row took the other reading (taken by Claude, not ruled): no. 4 names financial services and sets conditions of its own; if no. 2 also applied, the business's performance alone could end the right of a financial service and the words "von beiden Seiten" would do nothing for the cases nos. 1 and 2 cover; and sections 356(3) sentence 2 and 356(4) sentence 2 already take financial services out of the general rule for the start and the end of the period. The first version of this row took the other reading, and its register entry said no. 4 was "introduced by auch"; that was wrong: the "auch" opens subsection (5) and governs all four numbers, and it is no argument for either reading.
Divergence: observable; status: resolved.
Witness: wd-tests.l4 H4 (a financial service the business alone performed, with no price, and with a price, consent and confirmation: the right did not end, and 11 March 2026 is in time; the same performance facts for another service contract end the right on 10 March).
Witness: wd-cases-seat.l4 cases K and L.
Witness: tests-independent.l4 H13 (the first draft: a financial service with no price and only one side performed: expected in time, and the encoding now agrees).
Note: A limit, not a reading: where the both-sides flag is set and no day of completion is given the encoding says the right has not ended, because it dates the end of the right by the day the business completed performing; the person who sets the flag is expected to give the day (wd-tests.l4 H4, the case with no completion day).
Note: Hand calculation, not run: under nosOneToThreeReachFinancialServices the business-alone cases of H4 would end the right on 10 March 2026, and the first draft of H13 would be too late (that is the first version of this row, the code of commit 63d8ba3ca).

### W28: Do § 357b(2) sentences 4 and 5 give the basis for the compensation for financial services, or only for digital content under a financing aid?

Provisions: BGB § 357b(2) sentences 4 and 5; BGB § 357a(2) sentences 2 and 3.
Where: `wd-law-effects.l4`, `the compensation is calculated on`.
The text: "Ist im Vertrag eine Gegenleistung bestimmt, ist sie bei der Berechnung des Wertersatzes zu Grunde zu legen."

- **sentencesFourAndFiveGovernTheWholeSubsection** (taken): The two sentences close subsection (2) and govern the compensation of sentence 1 (financial services) as well as that of sentence 3 (digital content under a financing aid); the basis is the agreed price, or the market value if it is disproportionately high.
- **onlyTheFinancingAidDigitalContent** (live): The sentences follow the digital-content sentence directly and belong to it alone: the compensation for a financial service under sentence 1 has no stated basis.

Taken: **sentencesFourAndFiveGovernTheWholeSubsection**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The sentences speak of "dem Wertersatz" without limit, and are set off as a separate paragraph. The encoding does not apply them to § 357b(2): the row is deferred (NOTES.md section 4), so this fork records the question and no code runs either reading; the text is conditional ("Ist im Vertrag eine Gegenleistung bestimmt") and silent where no consideration is fixed, which the function for § 357a(2) cannot express.
Divergence: unassessed; status: resolved.
Note: Not encoded for § 357b(2): no test.

### W29: Where the withdrawal is not effective, is the answer to "is the consumer no longer bound by the linked loan?" no, or no answer?

Provisions: BGB § 358(1); BGB § 355(1) sentence 1.
Where: `wd-law-linked.l4`, `the consumer is no longer bound by the linked loan`.
The text: "so ist er auch an seine auf den Abschluss eines mit diesem Vertrag verbundenen Darlehensvertrags gerichtete Willenserklärung nicht mehr gebunden."

- **nothingWhereNotEffective** (taken): § 358(1) says what follows from an effective withdrawal ("Hat der Verbraucher ... wirksam widerrufen, so ist er auch ... nicht mehr gebunden") and never says that a consumer whose withdrawal was not effective is "still bound"; where the withdrawal is not effective the subsection gives no answer: NOTHING. The release is a favour to the consumer, which fork W19 answers with NOTHING where its gate has not been met.
- **stillBoundWhereNotEffective** (live): Where the withdrawal is not effective the consumer remains bound by the linked loan, so the question "is the consumer no longer bound?" answers JUST FALSE. This is the independent tester's reading (M01, an expected failure). The best case for it: a condition the text introduces with "wenn" or its equivalent fails, and fork W12 answers FALSE for that; the person asking whether they are still bound by a loan gets a flat no and not an empty answer.

Taken: **nothingWhereNotEffective**, taken by Claude (2026-11-30, revised 2026-12-02), no domain expert has reviewed it.
Why: The subsection is conditional on an effective withdrawal and names nothing for the case that it is not; whether the consumer is bound then is a matter of the loan contract and the rest of the Code, which this row does not encode. The fork lies between W12 (a failed gate of a duty or liability: FALSE) and W19 (a grant or release whose gate failed: NOTHING); the release of § 358(1) is read as the second.
Divergence: observable; status: resolved.
Witness: tests-independent.l4 M01 (the withdrawal is not effective: the tester expected JUST FALSE, the encoding answers NOTHING; an expected failure).
Witness: wd-tests.l4 N (a withdrawal that is not effective: NOTHING).
Note: Hand calculation, not run: under stillBoundWhereNotEffective the not-effective case of M01 would pass and the encoder's own N assertion for it would answer JUST FALSE.


## 6. Answer table

Every question is `@export`ed with an `@desc` on every input.
A question that answers "yes or no" returns a Boolean; one that may have no answer returns a `MAYBE`, and no answer is `NOTHING` (section 1).
A number of days is a `MAYBE NUMBER`.

| seat | question | answers | inputs |
| --- | --- | --- | --- |
| consumer | `has my period for withdrawing begun` | yes or no | 13 |
| consumer | `on what day does my period for withdrawing begin` | a date, or no answer | 13 |
| consumer | `until what day may I send my declaration of withdrawal` | a date, or no answer | 14 |
| consumer | `until what day may I send my declaration of withdrawal if section 193 does not move the last day` | a date, or no answer | 13 |
| consumer | `until what day may I send my declaration of withdrawal if the 14 days of the outer limit are counted before the twelve months` | a date, or no answer | 14 |
| consumer | `on what day does my right of withdrawal end at the latest` | a date, or no answer | 14 |
| consumer | `is my declaration of withdrawal in time if I send it on a day` | yes or no | 22 |
| consumer | `on what day does my right end because the business has performed completely` | a date, or no answer | 13 |
| consumer | `is my declaration of withdrawal in time if I send it on a day, whatever the business performed` | yes or no | 27 |
| consumer | `must I make my declaration in text form` | yes, no, or no answer | 1 |
| consumer | `may I choose paper or the durable medium named in my loan contract` | yes, no, or no answer | 1 |
| consumer | `is my withdrawal from my loan ineffective only because I used another durable medium` | yes, no, or no answer | 1 |
| consumer | `by what day must the business have paid me back` | a date, or no answer | 26 |
| consumer | `by what day must the business have paid me back, whatever the business performed` | a date, or no answer | 31 |
| consumer | `by what day must the business have paid me back if section 193 does not apply` | a date, or no answer | 30 |
| consumer | `by what day must I send back what I received` | a date, or no answer | 25 |
| consumer | `by what day must I send back what I received, whatever the business performed` | a date, or no answer | 30 |
| consumer | `who bears the risk of the goods on their way back` | yes, no, or no answer | 30 |
| consumer | `did I keep the time for sending the goods back` | yes, no, or no answer | 31 |
| consumer | `may the business still refuse to pay me back on a day` | yes, no, or no answer | 5 |
| consumer | `is the business's refund overdue on a day` | yes, no, or no answer | 36 |
| consumer | `must the business pay me back the delivery costs in full` | yes, no, or no answer | 2 |
| consumer | `must the business pay me back by the means I paid with` | yes, no, or no answer | 3 |
| consumer | `must I bear the direct costs of sending the goods back` | yes, no, or no answer | 3 |
| consumer | `must I send the goods back if the business offered to collect them` | yes, no, or no answer | 2 |
| consumer | `must the business collect the goods at its own cost` | yes, no, or no answer | 3 |
| consumer | `do I owe compensation for loss in value of the goods` | yes, no, or no answer | 4 |
| consumer | `do I owe compensation for services or supplies the business already provided` | yes, no, or no answer | 8 |
| consumer | `what is the compensation for services based on` | the agreed price, or the market value | 1 |
| consumer | `do I owe compensation for financial services already provided` | yes, no, or no answer | 3 |
| consumer | `for how many days must I pay the agreed borrowing rate` | a number of days, or no answer | 2 |
| consumer | `for how many days must I pay the agreed borrowing rate if the day of payout counts` | a number of days, or no answer | 2 |
| consumer | `do I owe compensation for loss in value of the accommodation` | yes, no, or no answer | 2 |
| consumer | `do I owe compensation for the work done under a consumer construction contract` | yes, no, or no answer | 2 |
| consumer | `am I still bound by my loan after I withdrew from the purchase` | yes, no, or no answer | 7 |
| consumer | `am I still bound by the purchase after I withdrew from my loan` | yes, no, or no answer | 8 |
| consumer | `may I refuse to repay the loan because of a defect in the purchase` | yes, no, or no answer | 11 |
| consumer | `until what day may I withdraw from my loan where the purchase has a right to return the goods` | a date, or no answer | 22 |
| consumer | `does the lender step into the business's rights and duties` | yes, no, or no answer | 10 |
| consumer | `am I still bound by a related contract` | yes, no, or no answer | 9 |
| consumer | `who must prove when my period began` | the business, the consumer, or no answer | 1 |
| business | `has the consumer's period for withdrawing begun` | yes or no | 13 |
| business | `until what day may the consumer still withdraw` | a date, or no answer | 14 |
| business | `was the consumer's declaration sent in time` | yes or no | 30 |
| business | `is the consumer's declaration a withdrawal` | yes or no | 4 |
| business | `by what day must I have paid the consumer back` | a date, or no answer | 31 |
| business | `may I still refuse to pay the consumer back on a day` | yes, no, or no answer | 5 |
| business | `is my refund overdue on a day` | yes, no, or no answer | 36 |
| business | `must I refund the delivery costs in full` | yes, no, or no answer | 2 |
| business | `must I collect the goods at my own cost` | yes, no, or no answer | 3 |
| business | `does the consumer owe me compensation for loss in value of the goods` | yes, no, or no answer | 4 |
| business | `must I confirm receipt of a declaration made through my website form` | yes or no | 1 |
| business | `must I offer an online withdrawal function` | yes, no, or no answer | 1 |
| business | `must I confirm receipt of the withdrawal on a durable medium without delay` | yes or no | 2 |
| business | `who must prove when the period began` | the business, the consumer, or no answer | 1 |

The inputs, with how many questions ask each; an input has the same name and meaning wherever it appears, and a business question words it from the business's side:

| input | type | questions that ask it |
| --- | --- | --- |
| `what kind of contract` | `Kind of contract` | 41 |
| `the day of the contract` | `DATE` | 22 |
| `how the goods are delivered` | `Way goods are delivered` | 22 |
| `the days on which you received goods` | `LIST OF DATE` | 22 |
| `all the goods or consignments have arrived` | `BOOLEAN` | 22 |
| `the day the business completed the information about your right of withdrawal` | `MAYBE DATE` | 22 |
| `the day you received the contract terms or the contract document` | `MAYBE DATE` | 22 |
| `the day you received all the pre-contractual information and the form` | `MAYBE DATE` | 22 |
| `you were told of your right of withdrawal` | `BOOLEAN` | 22 |
| `the loan document lacked mandatory details` | `BOOLEAN` | 22 |
| `the day the missing mandatory details were supplied` | `MAYBE DATE` | 22 |
| `a copy of the contract is owed to you under section 494(7)` | `BOOLEAN` | 22 |
| `the day you received that copy` | `MAYBE DATE` | 22 |
| `public holidays at your place` | `LIST OF DATE` | 18 |
| `public holidays at the business's place` | `LIST OF DATE` | 5 |
| `the contract is for services` | `BOOLEAN` | 15 |
| `you must pay a price` | `BOOLEAN` | 15 |
| `the contract was made off business premises` | `BOOLEAN` | 15 |
| `before the service began you expressly agreed that the business may begin before the period ends` | `BOOLEAN` | 14 |
| `you sent that agreement or demand on a durable medium` | `BOOLEAN` | 15 |
| `you confirmed that you knew your right ends when the business has fully performed` | `BOOLEAN` | 14 |
| `the day the business completed the service` | `MAYBE DATE` | 14 |
| `the contract is for digital content without a physical medium` | `BOOLEAN` | 12 |
| `the day the business began providing the digital content` | `MAYBE DATE` | 11 |
| `you expressly asked the business to visit you for repairs` | `BOOLEAN` | 11 |
| `the day the business gave you the confirmation under section 312f` | `MAYBE DATE` | 11 |
| `a contract for a financial service was fully performed by both sides at your express wish before you withdrew` | `BOOLEAN` | 11 |
| `the day you sent your declaration of withdrawal` | `MAYBE DATE` | 15 |
| `the day the business received your declaration` | `MAYBE DATE` | 13 |
| `your declaration was made to the business and clearly shows that you withdraw` | `BOOLEAN` | 12 |
| `you sent it through the business's online withdrawal function` | `BOOLEAN` | 12 |
| `the business offered to collect the goods` | `BOOLEAN` | 5 |
| `the day the business got the goods back` | `MAYBE DATE` | 4 |
| `the day you proved that you sent the goods` | `MAYBE DATE` | 4 |
| `the day you sent the goods back` | `MAYBE DATE` | 1 |
| `the day the business paid you back` | `MAYBE DATE` | 2 |
| `the day to ask about` | `DATE` | 6 |
| `you chose a dearer delivery than the cheapest standard delivery the business offered` | `BOOLEAN` | 2 |
| `another means of refund was expressly agreed` | `BOOLEAN` | 1 |
| `the other means of refund costs you nothing` | `BOOLEAN` | 1 |
| `the business told you that you would bear the costs of sending the goods back` | `BOOLEAN` | 1 |
| `the business agreed to bear the costs of sending back` | `BOOLEAN` | 1 |
| `the goods were brought to your home when an off-premises contract was made` | `BOOLEAN` | 2 |
| `the goods cannot be sent back by post` | `BOOLEAN` | 2 |
| `the day the business had told you of your right of withdrawal` | `MAYBE DATE` | 2 |
| `you handled the goods beyond what is needed to examine them` | `BOOLEAN` | 2 |
| `you expressly demanded that performance begin before the period ends` | `BOOLEAN` | 1 |
| `the business had informed you properly about your right and about paying for what it provided` | `BOOLEAN` | 1 |
| `the agreed total price is disproportionately high` | `BOOLEAN` | 1 |
| `before you made your contract declaration you were told that you would pay for services provided` | `BOOLEAN` | 1 |
| `you expressly agreed that the business begins before the period ends` | `BOOLEAN` | 1 |
| `the loss in value comes from use of the accommodation not in accordance with its purpose` | `BOOLEAN` | 1 |
| `giving back the work done is excluded by its nature` | `BOOLEAN` | 1 |
| `the day the loan was paid out` | `MAYBE DATE` | 2 |
| `the day you repaid the loan` | `MAYBE DATE` | 2 |
| `you validly withdrew from the contract for goods or services` | `BOOLEAN` | 3 |
| `you withdrew from the loan contract under section 495(1)` | `BOOLEAN` | 1 |
| `the loan finances the other contract wholly or partly` | `BOOLEAN` | 6 |
| `the business finances your payment itself` | `BOOLEAN` | 6 |
| `a third-party lender used the business to market, prepare or conclude the loan` | `BOOLEAN` | 6 |
| `the financed purchase is of land or a right equal to land` | `BOOLEAN` | 6 |
| `the lender itself provided the land or right` | `BOOLEAN` | 6 |
| `the lender furthered the purchase with the seller` | `BOOLEAN` | 6 |
| `the loan finances the purchase of financial instruments` | `BOOLEAN` | 2 |
| `the day the loan reached the business` | `MAYBE DATE` | 1 |
| `an objection from the other contract would let you refuse the business` | `BOOLEAN` | 1 |
| `the objection rests on a change agreed after the loan contract` | `BOOLEAN` | 1 |
| `you can demand subsequent performance` | `BOOLEAN` | 1 |
| `subsequent performance has failed` | `BOOLEAN` | 1 |
| `the other contract is related to the contract you withdrew from` | `BOOLEAN` | 1 |
| `the loan solely finances the contract you withdrew from and names the business's performance exactly` | `BOOLEAN` | 1 |
| `the purchase has a right to return the goods for more than 14 days with full refund` | `BOOLEAN` | 1 |
| `the day the return period for the goods ends` | `MAYBE DATE` | 1 |
| `the start of the period is disputed` | `BOOLEAN` | 2 |
| `you used the form on the business's website` | `BOOLEAN` | 1 |
| `the contract was made at a distance through an online interface` | `BOOLEAN` | 2 |
| `the consumer activated the confirmation function` | `BOOLEAN` | 1 |

## 7. Checks run

All run on 2026-12-02 in the worktree, with `JL4_LIBRARY_PATH` unset, on the installed `l4` (sha256 5b63638c56c6a5a9214354dd51c426946a2af16f6d97698abd218fe83bb57ce8; it prints `dev` as its version).

**Run 1: the installed `l4` against the newest cached main build.** `L4=l4 ./check.sh`, with neither `L4_MAIN` nor `L4_MAIN_BUILD` set.
With neither set, `fetch-main-l4.sh` looks up the newest main release on GitHub; this run was made with a dead proxy set for that lookup, so no request left the machine, and the script fell back, as it says it will, to the newest build already cached, build 112.
Standard error: `fetch-main-l4: warning: could not look up the newest release (network failure?); using the newest build already cached, l4-ide-build-112. It may not be the newest main build.`
The exit status of `check.sh` was 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent.l4                           5       311       5        0         5 |      5       311       5        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
wd-cases-seat.l4                               0       156       0        0         0 |      0       156       0        0  same
wd-law-effects.l4                              0         0       0        0         0 |      0         0       0        0  same
wd-law-linked.l4                               0         0       0        0         0 |      0         0       0        0  same
wd-law-right.l4                                0         0       0        0         0 |      0         0       0        0  same
wd-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
wd-seat-business.l4                            0         0       0        0         0 |      0         0       0        0  same
wd-seat-consumer.l4                            0         0       0        0         0 |      0         0       0        0  same
wd-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
wd-tests.l4                                    0       335       0        0         0 |      0       335       0        0  same
TOTAL (12 modules)                             5       802       5        0           |      5       802       5        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

**Run 2: the installed `l4` against main build 98.** `L4=l4 L4_MAIN_BUILD=98 ./check.sh`, with `L4_MAIN` unset.
Standard error was empty and the exit status 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent.l4                           5       311       5        0         5 |      5       311       5        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
wd-cases-seat.l4                               0       156       0        0         0 |      0       156       0        0  same
wd-law-effects.l4                              0         0       0        0         0 |      0         0       0        0  same
wd-law-linked.l4                               0         0       0        0         0 |      0         0       0        0  same
wd-law-right.l4                                0         0       0        0         0 |      0         0       0        0  same
wd-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
wd-seat-business.l4                            0         0       0        0         0 |      0         0       0        0  same
wd-seat-consumer.l4                            0         0       0        0         0 |      0         0       0        0  same
wd-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
wd-tests.l4                                    0       335       0        0         0 |      0       335       0        0  same
TOTAL (12 modules)                             5       802       5        0           |      5       802       5        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

The one module whose `failed` and `expected` columns are not zero is `tests-independent.l4`: its 5 failures are the declared expected failures of section 9, and `check.sh` counts them as expected (the `errors` and `failed` columns say 5 and the `expected` column says 5), so the exit status is 0.
Equal counts do not prove that the same assertions passed on each side; they do show that no module is rejected by build 98 or by build 112, and that no assertion differs between the installed `l4` and either.
**Other checks:**
- `python3 -I srcrefs.py check --strict` over the deposited source and every nouns and law module of the row: `138 src: lines, 73 runs, 109 locators, 0 problems`
- `register-validate.mjs fork-register registers/fork-register.json`, with `L4_GO_SCHEMA_DIR` set to the `spec/schemas` directory of the pipeline repository: `register-validate: ok`; 17 rule(s) checked, 2 skipped (the two skipped rules need files this subject does not have).
- Every quotation in the register was compared with the deposited section text by a script (white space ignored): all 22 found.
- A search of every file of this row, and of the 17 `.meta.json` and `.txt` files this row deposited, for each word and path the brief lists as not to appear in committed text, was run after this file was generated, with whole-word matching for names, and returned nothing; a substring search for a name also matches the German word "Menge" in the quoted statute text (bgb-356 line 9, bgb-357a line 5), which is not a name.
- A mutation check on `wd-tests.l4` (not on the seat cases): five deliberate faults, each made alone in a scratch copy of the row, which was deleted afterwards: the last day to send the declaration took the later of the two days instead of the earlier (22 assertions turned red); the right to hold the refund back lasted through the day the goods came back, which is the other reading of fork W13 (2); several goods took the earliest day of receipt instead of the latest (3); the outer limit of a sale of goods was counted from the day the period runs from instead of from the base day (6); the consumer's days for sending the goods back were counted from the receipt of the declaration instead of its sending (3).
- A control run with two deliberately wrong expected values in a scratch copy reported both as failed assertions, so a failure is visible.
- The copied modules and tools were compared with the sibling's with `diff -q`: identical.
- Corrections to statements in earlier commit messages, which are not rewritten: the message of the commit whose subject begins "de/bgb-1896 withdrawal row: second fix round" says the mutant that lets § 356(5) nos. 1 to 3 reach financial services again "turned two red"; what is true is in section 8 (two with the guard removed from no. 1 only and one test file; seven, of which one is the author's draft, with the guard removed from nos. 1 to 3 and three test files). The message of the commit whose subject begins "de/bgb-1896 withdrawal row: form rules, section 356c(5)" is corrected in section 8 (the history paragraph).

**Not run:** a read of the encoding by a domain expert; any check against a German commentary or a court decision; any `#TRACE` comparison (none is needed: no module in this row uses it); the repository's do-not-name scan, because its definition was not found (section 12).

## 8. What the tests found

No assertion failed on any run of the committed modules.
That is a weak statement, so what the work did find is listed here.
Before the first run of the group H tests the encoder found, by reading its own expected values against the text, that one of them was wrong: a declaration sent on 19 March 2026, in a case where the information had been given, was marked in time and was too late; the test was redesigned with the information never given (H1) and a second case added (H1b); no expected value was edited after a failure.
Several definitions were first written with a `CONSIDER` inside an expression or with an unbracketed `NOT`; on `main`, `NOT a AND b` reads as `NOT (a AND b)`, so each was rewritten as a helper function or with the `NOT` bracketed.
`srcrefs.py check --strict` found functions with no quotation line and a locator (`src:bgb-357:2`) that did not reach the highest quoted line (`5`); the quotation lines were added and the range locator `src:bgb-357:2-5` used.
A review of the coverage table against the law modules, once the seats were done, found five provisions with no function: the website form's confirmation (§ 356(1) sentence 2), the text form of a timeshare (§ 356c(1)), the loan's choice of medium (§ 356b(1a)), the exchange contract offered with a timeshare contract (§ 356c(5)) and the risk of the return (§ 355(3) sentence 4); each was added with group P, five seat questions and nine seat cases.
Writing the test of a loan secured on land whose document had not come showed that the outer limit had no answer in that case; the encoding names none (fork W22), and groups D and E hold the case.
Reading § 356a(5) against § 355(1) sentence 5 showed that the deemed receipt adds nothing to the timeliness test: a declaration sent through the function before the period ends is already in time because it was sent in time, so the function is kept for the record and group I holds the case, but no seat question asks it.
One correction to the commit history: the commit whose subject begins "de/bgb-1896 withdrawal row: form rules, section 356c(5), the risk of the return, fork W22" describes in its body the website-form, text-form, loan-medium and exchange-contract rules, the risk of the return, group P and the five seat questions; those landed in the commit before it, whose subject begins "de/bgb-1896 withdrawal row: two seats", and the later commit itself changed only a comment in `wd-law-right.l4`, groups D and E of `wd-tests.l4` (fork W22) and the register; the history was not rewritten.
After the independent tests and an independent review of head 6b5d59b57 (a fresh reader of the committed text), the encoder fixed two defects in the code and several statements in the text: `section 357a(2) reaches the contract` was true for the whole kind "utilities or unlimited digital content", although § 357a(2) names water, gas, electricity and district heating and § 357a(3) says no compensation is owed for digital content (it now answers no answer for a supply flagged as digital content, and the seat can say so); § 360(1) sentence 3 answered JUST FALSE for brokerage and exchange contracts, which it does not name (they now have a kind of their own and the answer is NOTHING, fork W24).
The first review also found that no test pinned the outer limit of a general loan to the contract day: a mutation that counted it from the later of the contract and the document turned nothing red.
Group D's case D5 did not help, because its document came on the contract day; the delta review said so and case D7 is the fix: a general loan whose document comes on 20 March 2026, after the contract of 2 March, with the outer limit 16 March 2027 asserted (the land-loan rule would give 3 April 2027).
The mutation was run on a scratch copy of the row that was deleted afterwards: counting the general loan's outer limit from the later of the contract and the document turned one assertion of `wd-tests.l4` red (the outer limit of D7); making § 356(5) nos. 1 to 3 reach a financial-services contract again (fork W27) was run twice: with the guard removed from no. 1 only and `wd-tests.l4` alone, two assertions of group H4 went red; with the guard removed from nos. 1 to 3 and all three test files, four assertions of `wd-tests.l4` (lines 516 to 519 of that file), two of `wd-cases-seat.l4` (lines 233 and 234) and one of the author's file (line 894, the author's first draft of H13, which is how the author's draft is tied to this reading) went red.
New assertions of the first fix round, each worked out from the German text before the run: the digital-content pair in group M, the outer limit in D5, the brokerage-or-exchange pair and the unsettled link in group N, and 16 seat cases (case K and the new kind) in `wd-cases-seat.l4`.
The delta review (an independent read of the first fix round) found two wrong statements (the register's account of the word "auch" in § 356(5), and the claim that the five performance facts reached every seat question), three overstated or unsupported statements and two nits, and argued for the other reading of § 356(5) for financial services; the second fix round answered them: the five performance facts now reach every question that follows a declaration except the three older ones (section 3); § 356(5) nos. 1 to 3 no longer reach a financial-services contract and no. 4 reaches only it (fork W27, whose first register entry said no. 4 was "introduced by auch", which is not what the text says: the "auch" opens subsection (5) and governs all four numbers); the constructor for the timeshare kind was renamed so that its name says exactly the two kinds § 360(1) sentence 3 names (fork W24); fork W29 records the M01 difference; the answer to the independent test X02 and the best case for it are in fork W13; and the statute's own words, "Bestätigung gemäß § 312f", are now the seat wording.
New assertions of the second round, each worked out from the German text before the run: the general loan whose document comes late (D7), the financial service performed by the business alone (H4), group Q (the cases of group E asked for a brokerage or exchange contract: every match site that treats the two kinds alike is now asserted), and 14 seat cases in `wd-cases-seat.l4` (case L, and the twins).
The mutation check (section 7) is the nearest thing to an independent test here: five deliberate faults each turned assertions red, and the largest turned 22.

## 9. Independent testing

**Who and when.**
A separate test author, an agent that had not written this encoding, wrote `tests-independent.l4` on 2026-11-30 in two commits, whose subjects begin "de/bgb-1896 withdrawal row: independent tests, 299 assertions from 167 scenarios" and "de/bgb-1896 withdrawal row: independent tests, re-transcribe the frozen \"no\" answers".
The file's header says every expected value was copied from a list of 174 scenarios worked out by hand from the statute texts and §§ 187 to 193 before the author opened this row's modules for names, and that the list is frozen with sha256 `81c00c8d0748ce3d9c5261f43aae747c178433771cd1ef77a673cca57931ed3d`; this row did not re-derive that hash, and the author's file is not edited here.
The file has 316 assertions: 311 satisfied and 5 failed on both builds, the same counts on each; the 5 are declared in `check.sh` and in `encoding.json` under `expected_red`, each with its reason.
**One change to the author's file.**
The file was changed once, by a mechanical API adaptation in its own commit (the subject begins "API adaptation only: constructor renamed in 1 place"): the kind `a timeshare, holiday-product, brokerage or exchange contract`, which had four names for two kinds, is written `a timeshare contract or a long-term holiday product` on its one line (line 174).
No assertion, expected value, call site or other token changed and no line moved. The changed words, from `git diff --word-diff=porcelain`:
```
-timeshare, holiday-product, brokerage
+timeshare contract
-exchange contract`
+a long-term holiday product`
```
A script check: replacing the new name by the old one in the renamed file gives a file identical to the file before (1155 lines and 316 assertion lines both ways).
A run on a scratch copy of the head before this round, with the rename applied to the modules and to the file and nothing else, gave 310 satisfied and 6 failed at the same six lines as before the rename (lines 694, 702, 769, 894, 1030 and 1130), so the rename moved no count.
**The failures, and what the encoder did.** The six lines that failed before the second round are E06, E08, F16, H13's first draft, M01 and X02; after it H13's first draft passes and the five that remain are declared.
- E06 (no text form for a sale of goods) and E08 (no online-function duty for a telephone sale): the author expected JUST FALSE; the encoding answers NOTHING, because § 356c(1) and § 356a(1) are limited in their own wording to kinds of contract.
  This is the open design question of `docs/design-question-false-or-nothing.md`, which is marked OPEN and not ruled there.
  Kept, declared, and fork W23 sets out both readings with the best case for the author's.
- F16 (no right to hold the refund back in a service contract): the same difference for a grant; kept, declared; the author's reading is the second reading of fork W19 with its best case.
- M01 (a withdrawal that is not effective leaves the consumer bound to the loan): the author expected JUST FALSE; the encoding answers NOTHING, because § 358(1) is conditional on an effective withdrawal and never says that the consumer is "still bound"; this falls between fork W12 (a failed gate of a duty: FALSE) and fork W19 (a grant or release whose gate failed: NOTHING), and fork W29 sets out both readings with the best case for the author's; declared as a difference of reading.
- H13, first draft (a financial service with no price, only the business performed, completed 10 June 2026; the author expected the right still alive on 11 June): the first round of this row read § 356(5) nos. 1 to 3 as reaching a financial-services contract, so no. 1 ended the right on completion and the line failed, which was declared a fixture error of the author's.
  The delta review argued the author's first draft states the better reading, and the second round took it (fork W27): nos. 1 to 3 are for the other service contracts and no. 4, which needs performance by both sides at the consumer's express wish, is the case for a financial service; the line now passes and is no longer declared.
  Three comments in the author's file are out of date or superseded and were not edited, because the file is frozen apart from the rename: line 21 (the header note that the first draft of H13 "is kept below and is red on purpose"), line 894 (the comment "KEPT RED ON PURPOSE" on the draft's own line, which now passes) and line 31 ("At the seat: H07, H08, H10 to H13 cannot be put through the exported in-time question", superseded by the twin question that takes the five performance facts).
- X02 (the goods come back after the last refund day): the author expected no answer, the encoding says the refund is overdue from the day the retention ends; the encoder re-read § 357(1) and (4), kept the reading, and added the author's to fork W13 with its best case; declared.
**What the two independent reviews changed** (separate reads of head 6b5d59b57 and of the first fix round by fresh readers; their findings are in section 8 and in the commit messages): the code defects (§ 357a(2) and digital content; § 360(1) sentence 3 and brokerage and exchange), the outer-limit assertion and its mutation check, the reasons for the deferred rows, four rows wrongly marked out-of-scope or inert (now deferred), the forks W25, W26 and W29, the reading of § 356(5) for financial services (W27), the best case for the days-first order in fork W5 and for NOTHING in fork W13, and the seat wording.
**What the author could not write, and whether that is deliberate or a gap.**
| the author's item | what it asked | deliberate or gap |
| --- | --- | --- |
| F11 to F13 | amounts of the refund | gap: the encoding answers whether the delivery payments are refunded in full, not how much; the seat descriptions now say so |
| G01, G04 | the amount of the compensation, and its pro rata amount for services | gap: the encoding answers whether it is owed and on what basis, not the sum |
| X04 | the amount of interest | gap: the encoding answers a number of days (fork W15) |
| E10 | the content of the acknowledgement of § 356a(4) (the declaration, the date and the time) | gap: the duty to confirm is encoded, its content is not |
| K13 | a telephone withdrawal of a loan | gap: the medium of the declaration is not an input, so § 356b(1a) is asked as a choice and not against the medium used |
| E11, X05 | that no statute grants the right, and which contracts carry it | deliberate: the kind of contract is an input and a right under § 355 is taken as given (fork W20) |
| N03, second half | an agreement that extends the period in the consumer's favour | deliberate: § 361(2) forbids only a departure to the consumer's disadvantage, and the question covers that |
| X01 | "unverzüglich": no day | deliberate: coverage row § 355(3) sentence 1 (out-of-scope) |
| X03 | the receipt of an email | deliberate: the day the declaration reached the business is an input; the text names no rule for email |
| H07, H08, H10 to H13 at the seat | a repair visit, digital content, performance by both sides | gap, closed except for three questions: the five facts are inputs of the new twins and of the four other consumer and three business questions that follow a declaration; the older in-time question and the older refund and return questions keep their inputs because the author's file calls them, assume none of the three, and say so in their descriptions (section 3) |
**What was not changed.**
The encoding still answers NOTHING where a section is limited to a kind of contract (E06, E08, F16), still answers NOTHING where the withdrawal is not effective (M01), and still says the refund is overdue from the day the retention ends (X02); a reader who prefers the author's reading on any of them should look at the register entry named (W23, W19, W29, W13), which carries its best case, and none has been ruled between.
No expected value in this row was changed to match an output, and the author's file was changed only by the rename above.

## 10. WHAT L4 SHOWS HERE THAT A TREE CANNOT

The comparison is with a decision tree of Boolean criteria whose nodes come out true, false or undefined, which is how the brief describes the published format RUML 1.0.0; the specification itself was not read and no tool was run, so each sentence below says what the encoding computes and what that format, as described, does not give a place for, not what a tool cannot do.
The question a consumer asks is not "may I still withdraw?", a yes or no for one day, but "until which day, and what happens to the money and the goods?", and the answer is a day computed from other days.
Each scenario below has fact patterns that give the same answers to the questions a tree would ask ("was the instruction given?", "did the consumer declare within 14 days?") and different dates.
Every date in the tables below is asserted in `wd-tests.l4` (group and case named), with the expected value written by hand before the run; the weekdays were read from a calendar.

### Scenario 1: one contract, one delivery, and the day the instruction was given

Facts: a distance sale of goods; the contract on Thursday 12 March 2026; the goods received on Monday 16 March 2026.
The business gives the instruction on the right of withdrawal on a day that differs from case to case; the consumer has no other fact in play.

| the instruction was completed | the last day for the declaration | what decides it | test |
| --- | --- | --- | --- |
| 12 March 2026, before the contract | Monday 30 March 2026 | the 14 days run from the receipt of the goods, 16 March (§ 355(2), § 356(2) no. 1 (a)) | A1 |
| Thursday 19 November 2026 | Thursday 3 December 2026 | the period "beginnt nicht, bevor" the instruction (§ 356(3)): 14 days from 19 November | A2 |
| Monday 15 March 2027 | Monday 29 March 2027 | 14 days from the instruction, a day before the outer limit | A4 |
| Thursday 25 March 2027 | Tuesday 30 March 2027 | the outer limit cuts the 14 days, which would have ended on Thursday 8 April 2027 (§ 356(4), fork W3) | A5 |
| never | Tuesday 30 March 2027 | the outer limit alone: twelve months after 16 March 2026 is 16 March 2027 and 14 days after that is 30 March 2027 | A3 |
| Monday 5 April 2027 | Tuesday 30 March 2027, already past on the day of the instruction | the right ended before the instruction came; the 14 days would end on Monday 19 April 2027 | A6 |

A tree that asks "was the instruction given?" has two branches; the five "given" patterns give four different last days (30 March 2026, 3 December 2026, 29 March 2027 and 30 March 2027), the one that was never given shares its last day with two of them, and the last pattern turns the "given" branch into "already over".
What the encoding adds is the arithmetic and the choice of the earlier of two periods that run from different events: the 14 days from the instruction and the outer limit from the delivery.
A declaration sent on Friday 4 December 2026 is too late under the instruction of 19 November 2026 and in time under "never" and under the instruction of 25 March 2027 (A2, A3, A5, `a declaration sent on a day is in time`).
The published format, as described, has Boolean nodes; it does not give a place for a node whose value is a day computed from two events and then compared with a third.

### Scenario 2: the declaration, the refund and the goods, day by day

Facts: the sale of case A2 above (instruction on 19 November 2026, so the right runs to Thursday 3 December 2026).
The consumer sends the declaration on Monday 30 November 2026; it reaches the business on Wednesday 2 December.

| what | the day | what decides it | test |
| --- | --- | --- | --- |
| the declaration is a withdrawal, in time | 30 November | before the last day, 3 December | J, case A of `wd-cases-seat.l4` |
| the consumer's last day to send the goods back | Monday 14 December | 14 days from the sending of the declaration (§ 355(3) sentence 2, fork W7) | J |
| the business's last day to refund | Wednesday 16 December | 14 days from the receipt of the declaration (§ 357(1)) | J |
| goods sent back, proof given | Friday 11 December | inside the consumer's days | J |
| may the business still hold the refund back? | yes on 10 December, no on 11 December | § 357(4): until the goods are back or the proof is given (fork W13) | J |
| the refund is overdue | not on Wednesday 16 December, yes on Thursday 17 December | the 14 days are over, nothing is refunded and the business may no longer hold it back | J, case A |

The same facts with the goods sent back on Friday 18 December 2026 and proved that day: the consumer did not keep the time (14 December), the business may hold the refund back on 17 December although its 14 days ended on 16 December, so the refund is not overdue on 17 December and is overdue on 18 December (J, and case A of `wd-cases-seat.l4`).
If the business had offered to collect the goods it may not hold the refund back at all, and the refund is overdue on 17 December although nothing came back (J).
Both seats give the same answers to the same facts: the consumer's "by what day must the business have paid me back" and the business's "by what day must I have paid the consumer back" return Wednesday 16 December 2026, and the consumer's "is the business's refund overdue on a day" and the business's "is my refund overdue on a day" return the same value on 16 December (not overdue), on 17 December (overdue) and on 17 December where the refund was made on 15 December (not overdue) (case A of `wd-cases-seat.l4`).
A tree can hold "was the refund made within 14 days?" as a node, but the two clocks (the consumer's from the sending, the business's from the receipt), the retention that ends on an event and the dependence of "overdue" on all three do not reduce to one Boolean without the dates; the published format, as described, has no place for the dates.

### Scenario 3: a last day on a Saturday, and two readings

Facts: a distance contract made on Saturday 7 February 2026, the instruction given the same day.
The 14th day is Saturday 21 February 2026.
With § 193 the declaration may be sent until Monday 23 February 2026; if 23 February is a holiday at the consumer's place, until Tuesday 24 February 2026 (F1, case C of `wd-cases-seat.l4`).
On the other reading, in which § 193 does not move the last day (fork W1), it is Saturday 21 February 2026, which the twin question gives.
The same contract with the instruction never given has the outer limit on Sunday 21 February 2027, which § 193 moves to Monday 22 February 2027 (F2).
The business's refund day moves the same way: a declaration reaching it on Saturday 6 February 2027 gives Saturday 20 February 2027 for the 14th day and Monday 22 February 2027 as the last day, and Saturday 20 February on the other reading (K, case C).
Whether the answer is Saturday, Monday or Tuesday depends on a list of holidays at a place and on a reading that the register lets the reader switch; the published format, as described, does not give a place for a calendar, for a list of holidays or for a reading that can be switched.

## 11. Open questions for a German-law expert

Each is a place where the text did not settle the matter and the encoder took a reading; the fork number says where the readings are set out.

1. Does a late instruction still end the right at twelve months and 14 days after the delivery, or does the consumer then get the full 14 days? (fork W3)
2. Does § 193 move the last day of the 14 days and of the outer limit, and the last day for the refund and the return? (forks W1, W10)
3. Is the day on which the instruction is completed the first day of the 14, or does it count? (fork W2)
4. Are the twelve months counted before the 14 days in "zwölf Monate und 14 Tage"? (fork W5)
5. Does a faulty or incomplete instruction start the period? (fork W6)
6. Is "told of the right" a fact apart from the completion of the information, for financial services and loans? (fork W16)
7. Which receipts start the period for several goods, and when is a delivery the last? (fork W4)
8. May the consumer withdraw before the period has begun? (fork W9)
9. On the day the business completes its performance, may the consumer still withdraw? (fork W8)
10. From which day do the consumer's 14 days for sending the goods back run, and does the business's retention end on the day the goods come back? (forks W7, W13)
11. Do the two kinds of consumer loan take the 30 days of the financial-services rule? (fork W11)
12. Where a condition of a duty is not met, is the answer "no" or no answer, and where a right is granted only in some cases, is the answer outside them "no" or no answer? (forks W12, W19)
13. By when must the business have told the consumer of the right for compensation for loss in value to be owed? (fork W14)
14. How many days does "the time between payout and repayment" count? (fork W15)
15. Does the extension of the loan's period under § 358(2a) also lift the outer limit, and does a loan that reaches the business on the day the declaration does count as "already" reached? (forks W17, W18)
16. Does the deemed receipt of § 356a(5) start the business's days for the refund? (fork W21)
17. While the day that fixes the outer limit has not come, is the outer limit counted provisionally from the contract day? (fork W22)
18. Does the encoding work out which kind of contract it is, or take it from the person? (fork W20)
19. Where a section is limited to a kind of contract, is the answer for another kind "no" or no answer? (fork W23)
20. Does § 360(1) sentence 3 reach a brokerage or exchange contract? (fork W24)
21. Where it is not shown whether a loan and a contract are linked, does § 360(1) still free the consumer from a related contract? (fork W25)
22. In § 356c(3) and (4), does the late information replace the document day or only add to it? (fork W26)
23. Do § 356(5) nos. 1 to 3 reach a contract for a financial service? (fork W27)
24. Do § 357b(2) sentences 4 and 5 give the basis for the compensation for financial services, or only for digital content under a financing aid? (fork W28)
25. Where the withdrawal is not effective, is the consumer still bound by the linked loan, or does § 358(1) give no answer? (fork W29)

**Where the text was unclear, in the order met:** § 193 on a withdrawal and on an expiry; the first day after an event; § 356(4) and a late instruction; the order of months and days; "entsprechend den Anforderungen"; "die letzte Ware"; "Abgabe"; "mit der vollständigen Erbringung"; "bis er ... zurückerhalten hat"; § 357b as a heading over loans; "bereits zugeflossen"; § 356a(5)'s "gilt als ... zugegangen".

## 12. What was not done, and what was not checked

- One independent test pass (section 9) by a single author; no domain expert has read the encoding; the encoder's expected values were written from the text and the calendar, and a reader who disagrees with a fork will find the expected value moves with it.
- The repository's do-not-name scan was not run as such, because its definition was not found by a search of the whole repository for "DO-NOT-NAME" (hyphens or spaces, any case); a search of every file of this row, the commit messages of the branch and the 17 source files for the words and paths the brief lists found nothing.
- The kind of contract is an input; §§ 312b, 312c, 312g, 474, 481 to 485, 491 to 495, 506 and the Introductory Act's rules on what the information must contain (Art. 242, 246, 246a, 246b, 247, 249) are not in the deposit and are not encoded (fork W20, W6).
- `deferred`, 6 rows of section 4, each with its reason: § 356a(1) sentences 2 and 3, (2), (3); § 357b(2) sentences 2 and 3; § 357b(2) sentences 4 and 5; § 357b(3) sentence 3; § 357b(3) sentence 4; § 358(4) sentence 1.
- The seats do not ask these encoded provisions, which are in the law layer and tested there where section 4 names a group: § 355(1) sentence 4; § 356(6) nos. 1 and 2; § 356a(5); § 356c(5); § 357a(3); § 357b(3) sentence 2; § 357b(3) sentence 5; § 357c(1); § 358(4) sentence 2; § 358(4) sentence 4; § 358(4) (the list); § 360(1) sentence 3; § 361(1); § 361(2).
- Amounts of money: none is worked out (the gap rows of section 9).
- A limit of the encoding: where the both-sides flag of § 356(5) no. 4 is set and no day of completion is given, the encoding says the right has not ended, because it dates the end of the right by the day the business completed performing; the text reading is that the right ends when both sides have fully performed, whatever the day, and the person who sets the flag is expected to give the day (fork W27, `wd-tests.l4` H4).
- The figure for the other reading in each fork is a hand calculation where marked "Hand calculation, not run", not a run; only the four twin questions (W1, W5, W10, W15) run another reading.
- The register has no cross-reference file or peer subject, so two of the validator's rules were skipped.
- Transitional law (the Introductory Act's rules on which text governs an older contract) is not in the deposit; the encoding applies today's text to every date.
- The texts are the site's reading versions on 2026-11-30 and may change with the next amending law.
- No reading of any German commentary, case law or other source beyond the 17 deposited sections; the forks are the encoder's readings of the text alone.

## 13. Files

| file | what it is |
| --- | --- |
| `vj-nouns.l4`, `vj-law-fristen.l4` | copied from the sibling row at c70407275, not edited (section 3) |
| `wd-*.l4` | the seven modules and two test files of section 3 |
| `tests-independent.l4` | the independent test author's file (section 9), not edited here |
| `check.sh`, `fetch-main-l4.sh`, `srcrefs.py` | copied from the sibling row; `check.sh` runs every module on two builds, `srcrefs.py` checks the quotation lines |
| `encoding.json` | status `draft`, the `not_reviewed` note, the checks and the counts |
| `registers/fork-register.json` | the fork register of section 5 |
| `SOURCE-LICENSE.md` | the terms of the sources |
| `../../registers/source-bundle/bgb-355` to `bgb-361` | the 17 sections, with `.meta.json` |

