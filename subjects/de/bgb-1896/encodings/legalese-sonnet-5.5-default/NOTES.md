# NOTES: BGB default of the debtor and default interest (§§ 286 to 288, with § 247), encoding `legalese-sonnet-5.5-default`

**Status, 2026-12-02: draft.**
One Sonnet 5.5 agent worked alone from a brief, on 2026-11-30, and revised the row in three further rounds after independent reviews, the last written and run on 2026-12-02 and committed on 2026-12-04.
No domain expert has read this encoding against the text.
The tests in `vz-tests.l4` and `vz-cases-seat.l4` have expected values written by the encoder from the text and the calendar before each run (the sums from a worksheet kept outside the row: every sum by pieces of a half-year, the sums on the actual-day counts also day by day, and the thirty-days-to-a-month sums and the sums with an excused stretch or a higher rate from another legal ground by pieces only); one value that contradicted its own comment was corrected to the comment's reasoning, and that is told in section 8.
An independent test author wrote 186 assertions from a list it worked out before opening the encoding: 179 are satisfied and 7 are red on purpose and declared in `check.sh` (section 9).
An independent reviewer read the head of the first round, and its findings were fixed in a second round; an independent delta review of that round found seven points, fixed in a third round, and an independent review of the third round found two points that gate a deposit and four nits, fixed in a fourth round (section 9).
**No domain expert has read this row.**
Every reading marked "taken by Claude 2026-11-30" below is the encoder's, and none is a legal ruling.
Forks F21 and F26 are marked "written; committed 2026-12-02, reasons revised 2026-12-02": their readings were written on 2026-11-30 and reached a commit on 2026-12-02, and their reasons were rewritten on 2026-12-02.
The file `encoding.json` says the same in its `not_reviewed` field.

## 1. Scope, seats and target

**Scope.**
Section 286 of the Bürgerliches Gesetzbuch (when the debtor falls into default and when not), § 287 (what the debtor answers for during default) and § 288 (default interest, the flat amount of 40 euros, further damage, and advance agreements about them), with § 247 (the base rate) as support, as printed on gesetze-im-internet.de and read on 2026-11-30.
The aim is to give the facts of one debt and get back the day default begins, the rate that applies on a day, the interest up to a day of payment, the flat amount, and what the debtor answers for.
Out: the other rules on damage (§§ 249 and following), the recitals of the Directive on late payment, §§ 289 to 292, §§ 13 and 14 (who is a consumer: an input), § 271 and § 271a (when a claim is due; agreements about the time of payment).
**What § 247 gets here.**
The base rate is an input and no rate is built in.
The Code does print a figure, "3,62 Prozent", in § 247(1) sentence 1, and its Fußnote says of the italic figure "Aktueller Stand des Basiszinssatzes vgl. Bekanntmachungen im Bundesanzeiger" (for the current value of the base rate see the announcements in the Bundesanzeiger); the encoding does not read the figure, and no rate was fetched from anywhere.
What it encodes from § 247 is when the rate changes (`vz-law-zins.l4`, `the day the base rate that applies on a day took effect`: 1 January or 1 July), how a change is worked out from the reference rate (`the base rate after a change`, with the reference rates as inputs), and the lookup of the rate in a list the person states.
Left out: the value of any rate, the reference rate itself (the rate of the European Central Bank's latest main refinancing operation), and the publication in the Bundesanzeiger (§ 247(2)).
**Seats.**
Two, both a person to whom the law is applied: the creditor (`vz-seat-creditor.l4`, 16 questions: "is the debtor in default, since when, what can I claim?") and the debtor (`vz-seat-debtor.l4`, 8 questions: "am I in default, since when, what will I owe?").
Neither a court nor an official has a seat.
**Target.**
The main compiler, build 98 or later; `check.sh` runs every module on two builds and compares the counts (section 7).
**Prefix and slug.**
The module prefix is `vz` (Verzug).
The row sits in the subject `bgb-1896`, the slug the limitation row chose; the deposited text is the site's reading version, not the wording of 1896.
**The two readings to rule on first.**
A German-law reader should rule first on F3 and F6.
F3 (does § 193 move the last day of the thirty days off a Saturday, Sunday or holiday?) moves the day default begins by a day or more, and with it the interest.
F6 (how the days of "das Jahr" are counted) moves the interest by cents on every debt: in the worked scenario of section 10 the three counts give 659.45, 657.72 and 655.83 euros.
The rest of the register is in section 5.

## 2. Sources

One file per section in `registers/source-bundle/` of the subject: `bgb-247.txt`, `bgb-286.txt`, `bgb-287.txt` and `bgb-288.txt`, each with a `.meta.json`, added by this row on 2026-11-30.
The limitation row's `bgb-187.txt` to `bgb-218.txt` are in the same folder; this row reads `bgb-193.txt` (the rest-day rule, through the copied module) and `bgb-stand.txt` and changed neither.
Each section file was taken from the site's per-norm page, converted to one line per paragraph or list item, and compared with the text of the same section in the XML the site offers for the whole Code.
The comparison is not the one of the limitation row, which ignored white space only: this row's script also removes the footnote marker `*)`, the word `Fußnote` and the Code's name, applies Unicode NFC, and then ignores white space; the comparison found no difference (recorded in each `.meta.json`, field `verified_how`, with the date 2026-11-30).
The same script, run over the limitation row's `bgb-187`, `bgb-204` and `bgb-218`, also found no difference with the XML.
The XML zip fetched on 2026-11-30 has the same sha256 as the one of 2026-11-29 (`8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3`, and `2989f06f25f0a109e4ae7f9fe7a1583722bff852b00d2fd3277aa9c2a6f00c0b` unpacked), so the Stand line of `bgb-stand.txt`, "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226", is the Stand of these four sections too.
Each of the three sections with a footnote of the "Amtlicher Hinweis" kind (§ 247, § 286, § 288) has it as one line beginning `*)`, and the "Fußnote" block follows under that word; this is how this row writes it, and the limitation row has no section with such a note.
The terms of use were read again on 2026-11-30 and are in `SOURCE-LICENSE.md`; § 5(1) UrhG puts statutes outside copyright.
Nothing but the four section pages, the site's XML for the Code, `robots.txt`, the imprint and § 5 UrhG was fetched; no commentary, no case law and no other site was read.
The German is the only authoritative language; every English phrase in the modules is a gloss.

## 3. How the encoding is built

| module | what it holds | assertions |
| --- | --- | --- |
| `vz-nouns.l4` | the nouns: the kinds of debt, the debt, the facts about how default can begin, the two readings that run both ways, the base rates, the three day counts, the kinds of advance agreement | 0 |
| `vz-law-verzug.l4` | § 286 and § 287: the routes into default (reminder, action, dunning notice; the calendar; an event and a time; refusal; special reasons; the thirty days), the excused stretch, the facts that contradict each other (`the facts leave default open`), the first day of default, "in default on a day", and what the debtor answers for during default | 0 |
| `vz-law-zins.l4` | § 247 and § 288: the day a base rate took effect, the lookup, the rate, the interest for a stretch of days by half-year pieces, the rounding, the flat amount and its crediting, further damage, advance agreements | 0 |
| `vz-seat-facts.l4` | builds the law layer's records from plain facts (euros to cents, a unit and a number to a time after an event), so that the two seats cannot disagree about the law | 0 |
| `vz-seat-creditor.l4` | the creditor's 16 questions, each `@export` with an `@desc` on every input; 6 of them are twins that answer on another reading (forks F1, F3, F6, F8, F10) | 0 |
| `vz-seat-debtor.l4` | the debtor's 8 questions, the same | 0 |
| `vz-tests.l4` | tests of the law layer, with the hand calculation in the comment above each assertion | 226 |
| `vz-cases-seat.l4` | mirror cases asked through both seats, and the twin questions | 158 |
| `tests-independent.l4` | an independent author's 186 assertions (section 9); 7 are red on purpose | 179 satisfied, 7 failed (expected) |
| `vj-law-fristen.l4`, `vj-nouns.l4` | copied from the limitation row, byte for byte (section 13): §§ 187 to 193, the counting of days, weeks and months, and the nouns the first imports | 0 |

The law is split along the statute's own structure; the seats call it and restate nothing.
**The computation.**
The days of default are the days from the day default begins to the day before the payment, less the days of the excused stretch of § 286(4).
They are cut at 1 January and 1 July, because the base rate changes there (§ 247(1) sentence 2), and each piece is worked out on its own: the amount in cents, times the percent per year over 100, times the days counted in the piece over the days that make up a year.
All the sums are exact fractions; they are added and rounded once, half up, to a whole cent.
A half-year for which the person gave no base rate makes the answer NOTHING.
**Default begins on the earliest route.**
§ 286(3) says "spätestens", so the thirty-day rule is a backstop: a reminder, an action or a dunning notice after the due day, a time fixed by the calendar (§ 286(2) nos. 1 and 2), a serious and final refusal, or special reasons can bring default forward.
The encoding finds each route's day and takes the earliest, never earlier than the due day.
**Dates and numbers.**
Dates are `Date day month year`; the first day of default is the day itself, included.
Money is in whole cents in the law layer and in euros and cents in the seats.
A question the text does not answer returns `NOTHING` and is asserted: a half-year with no base rate, a debt that is not for money (where § 288(1) speaks of a Geldschuld), an agreement that departs from § 286(1) to (3), the thirty-day rule against a consumer who was not warned, and so on.
**Inputs the seats ask.**
Every question carries the debt's own facts first (what the debt is for, the day it fell due, whether the debtor is a consumer; the interest questions add whether the creditor is one, and the amount) and then, where it needs them, the same 17 facts about how default began, in this order: the day an invoice reached the debtor; whether the invoice pointed out the consequences of late payment; whether the day it reached the debtor is uncertain; the day the debtor received the counter-performance; the day a reminder reached the debtor; the day an action for payment was served; the day a dunning notice was served; the day the calendar fixes for performance; the day of an event that a fixed time runs from; the unit of that time; its number; the day the debtor refused seriously and finally; whether special reasons justify immediate default (a court's finding); the first and the last day of an excuse for non-performance; whether an agreement departs from the Code on when default begins; the public holidays at the place of payment.
Questions about a day add the day; interest questions add the day of payment, the base rates (a list of days and percents, each from 1 January or 1 July) and a higher rate from another legal ground.
The blocks of both seat modules were generated from one table, so the inputs have the same names and order in both.
**Silent failures worth knowing.**
Each of these returns a wrong or empty answer with no error:
(a) a base rate entered with a day other than 1 January or 1 July is never found, and the answer for that half-year is NOTHING;
(b) a public holiday left out of the list moves nothing, so default begins a day or more early;
(c) an excuse given with only one of its two days is no excuse and is ignored (an excuse whose last day is before its first is not ignored: it leaves default open, see below);
(d) a time after an event given without its unit, or without its number, is no time and is ignored;
(e) a count of instalments in default of zero gives a flat amount of 0;
(f) `the debtor is in default on` and the flat-amount question take no day of payment, so they still answer for a day after the debtor has paid.
Loud, by contrast: a question outside what the text covers answers NOTHING, which the seat shows as no answer; so do facts that contradict each other (the day the calendar fixes for performance after the due day; a time fixed after an event that ends after the due day while a reminder, a refusal, special reasons, the calendar or the thirty days put default on or before its last day; an excuse that ends before it begins: `the facts leave default open`, fork F21), except that a day before the due day is then a day of no default and the interest on a payment on or before the due day is nil (an agreement that departs from the Code leaves every answer open); and a wrongly typed input is a type error.

## 4. Coverage table

Every provision in scope has a row, with its disposition: **encoded**, **inert** (named, and its content is not needed), **out-of-scope** (with a reason) or **deferred**; so does every footnote of a deposited section.
"Law" is the function in `vz-law-verzug.l4` or `vz-law-zins.l4`; "tests" is the group and label in `vz-tests.l4`; "seats" says whether either seat asks it.
No row is `deferred`.

| § | what the text says | disposition | law, and what it says | tests | seats |
| --- | --- | --- | --- | --- | --- |
| 247(1) sentence 1 | the base rate "beträgt 3,62 Prozent", in italics | inert | the figure is named and not read: the Fußnote sends the reader to the Bundesanzeiger for the current value, so the rate is an input and the encoding asserts none | none | not asked; the rates are an input of every interest question |
| 247(1) sentence 2, when | the rate changes on 1 January and 1 July | encoded | zins: `the day the base rate that applies on a day took effect`, `the last day of the half-year of`, `the base rate on a day` | A | through every interest question |
| 247(1) sentence 2, how much | by the movement of the reference rate since the last change | encoded | zins: `the base rate after a change`, with the reference rates as inputs | A | not asked: the person states the published rate, not its derivation |
| 247(1) sentence 3 | the reference rate is the rate of the European Central Bank's latest main refinancing operation before the first calendar day of the half-year | inert | named; the reference rates are inputs of `the base rate after a change` and the rate of the European Central Bank is not encoded | A | not asked |
| 247(2) | the Bundesbank publishes the rate in the Bundesanzeiger | inert | the reason the rate is an input; the encoding publishes and fetches nothing | none | not asked |
| 247, Amtlicher Hinweis | the section implements Article 3 of Directive 2000/35/EG | out-of-scope | the Directive is not deposited and its recitals are outside the brief | none | not asked |
| 247, Fußnote | of the italic figure in subsection (1) sentence 1: for the current value of the base rate see the announcements in the Bundesanzeiger | inert | see the first row | none | not asked |
| 286(1) sentence 1 | default by a reminder after the due date | encoded | verzug: `the day default begins by a reminder or what stands in for one`, `a day that is not before the due day` | B2 | both: the day a reminder reached the debtor |
| 286(1) sentence 2 | an action for performance and a dunning notice stand in for a reminder | encoded | verzug: the same function | B2 | both: the day an action was served; the day a dunning notice was served |
| 286(2) no. 1 | no reminder where the calendar fixes the time | encoded | verzug: `the day default begins because the calendar fixes the time`; a due day before the day fixed leaves default open, with no answer from the due day on (F21); a day fixed before the due day gives default on the due day (F26) | B7, B15 | both |
| 286(2) no. 2 | no reminder where an event comes first and a reasonable time after it is fixed by the calendar | encoded | verzug: `the day default begins because a time after an event is fixed` (the reasonableness is taken as given, F19); a time that ends after the due day while another route puts default inside it leaves default open, with no answer from the due day on (F21); one that ends before the due day gives default on the due day (F26) | B8, B8b, B8c, B15 | both |
| 286(2) no. 3 | no reminder where the debtor seriously and finally refuses | encoded | verzug: `the day default begins because the debtor refuses` | B9 | both |
| 286(2) no. 4 | no reminder where special reasons justify immediate default | encoded | verzug: `the day default begins because special reasons justify immediate default` (a court's finding, stated by the person, F19) | B10 | both |
| 286(3) sentence 1, first half | the debtor of a payment claim is in default at the latest 30 days after the due date and receipt of an invoice | encoded | verzug: `the day default begins by the thirty-day rule`, `the day the thirty days run from`, `the day that follows the thirty days` | B1, B2, B4 | both, and a twin (F1) |
| 286(3) sentence 1, second half | against a consumer only if the invoice pointed out the consequence | encoded | verzug: the same function | B5 | both |
| 286(3) sentence 2 | where the day of receipt is uncertain, a debtor who is not a consumer is in default at the latest 30 days after the due date and receipt of the counter-performance | encoded | verzug: the same function | B6 | both |
| 286(4) | no default while performance is withheld for a reason the debtor is not responsible for | encoded | verzug: `the day default begins`, `the day is inside the excused stretch`; zins: the interest skips the stretch | B11, F1 | both |
| 286(5) | an agreement that departs from subsections (1) to (3) is judged by § 271a(1) to (5) | inert | the subsection is named and refers to § 271a, which is not deposited; the code only answers NOTHING where the person says an agreement departs (`the facts leave default open`, F19) | B12 | both: whether an agreement departs |
| 286, Amtlicher Hinweis | the section partly implements Directive 2000/35/EG | out-of-scope | as the first such row | none | not asked |
| 286, Fußnote | "Zur Anwendung vgl. § 34 BGBEG" | out-of-scope | § 34 BGBEG is not deposited and was not read; the encoding applies today's text to every date, and the tests use days of 2024 and 2025 | none | not asked |
| 287 sentence 1 | during default the debtor answers for every negligence | encoded | verzug: `the debtor answers for every negligence on` | C | both |
| 287 sentence 2 | and for accident as to the performance, unless the damage would have happened with timely performance | encoded | verzug: `the debtor answers for accident as to the performance on` | C | both |
| 288(1) sentence 1 | a money debt bears interest during default | encoded | zins: `the default interest up to a payment day`, `the exact default interest over a stretch of days` | F | both |
| 288(1) sentence 2 | five points a year over the base rate | encoded | zins: `the percentage points over the base rate`, `the percent per year of default interest on a day`, and the three day counts | D, E, F | both |
| 288(2) | nine points for payment claims in transactions in which no consumer is involved | encoded | zins: the same functions (F12) | D | both |
| 288(3) | higher interest from another legal ground | encoded | zins: the higher rate is an input of `Terms of interest` | D, F | both |
| 288(4) | a claim for further damage is not excluded | encoded | zins: `default interest leaves a claim for further damage open on`, asked as "has default begun on or before the day" (F20; the damage itself is out of scope: §§ 249 and following) | G | creditor |
| 288(5) sentence 1 | the flat amount of 40 euros for a payment claim against a debtor who is not a consumer | encoded | zins: `the flat amount in cents on`, asked as "has default begun on or before the day" (F20) | G | both |
| 288(5) sentence 2 | also where the payment claim is an instalment | encoded | zins: the count of instalments in default (F10), and a twin | G | both, and a twin |
| 288(5) sentence 3 | the flat amount is credited against damages for the costs of legal enforcement | encoded | zins: `the damages for the costs of legal enforcement that remain after the flat amount` | G | creditor |
| 288(6) sentence 1 | an advance agreement that excludes default interest on a payment claim is ineffective | encoded | zins: `section 288(6) makes the agreement ineffective`; "im Voraus" is required for every kind (F22), and a claim that is not an Entgeltforderung answers NOTHING (F25) | H | both |
| 288(6) sentences 2 and 3 | limiting that claim, or excluding or limiting the flat amount or damages for the costs of legal enforcement, is ineffective if grossly unfair to the creditor; an exclusion of the flat amount or of those damages is in doubt grossly unfair | encoded | zins: the same function, with the court's finding as an input and the presumption of sentence 3 | H | both |
| 288(6) sentence 4 | sentences 1 to 3 do not apply to a claim against a consumer | encoded | zins: the same function (JUST FALSE, F16) | H | both |
| 288, Amtlicher Hinweis | the section partly implements Directive 2000/35/EG | out-of-scope | as the first such row | none | not asked |
| 288, Fußnote | "Zur Anwendung vgl. § 34 BGBEG" | out-of-scope | as for § 286 | none | not asked |
| §§ 13 and 14 | who is a consumer and who is an entrepreneur | out-of-scope | the brief says not to encode them; "the debtor is a consumer" and "the creditor is a consumer" are inputs | none | inputs |
| § 271 | when a claim is due | out-of-scope | not deposited; the day it fell due is an input | none | input |
| § 271a | agreements about the time of payment | out-of-scope | not deposited; § 286(5) sends agreements that depart to it, and the encoding answers NOTHING | B12 | input |
| § 276 | what the debtor is responsible for | out-of-scope | not deposited; the excuse of § 286(4) and the accident of § 287 are findings the person states (F19) | none | inputs |
| §§ 289 to 292 | interest on interest, interest from the day an action is brought, and the rest of the title | out-of-scope | not deposited and not in the brief; § 289 would forbid interest on default interest, which this encoding never computes (the debt is one principal) | none | not asked |
| §§ 249 and following | the rules on damage | out-of-scope | the brief puts them out | none | not asked |
| part payments, several debts, a schedule of instalments | what the encoding does not model | out-of-scope | one debt, one payment day; instalments are a count (F10) | none | not asked |

Counts by disposition: encoded 25, inert 5, out-of-scope 12, deferred 0 (42 rows: 35 for the provisions and footnotes of §§ 247, 286, 287 and 288, and 7 for provisions outside the deposit and what the encoding does not model).

## 5. Fork register

The register is `registers/fork-register.json` (26 entries, validated against the `fork-register` schema, section 7); this section is generated from it, so the two cannot differ.
Every taken reading below is **taken by Claude 2026-11-30, no domain expert has reviewed it**.
"Hand calculation, not run" marks a figure for another reading that the code has no switch for, so no test runs it; where a function or an input runs the other reading, the entry names the test.
The fork numbers in the code comments are the numbers here.
Each heading is the question the fork settles, one plain line.

### F1: From which day do the thirty days of § 286(3) run?

Provisions: BGB § 286(3) sentence 1.
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the day the thirty days run from`.
The text: "innerhalb von 30 Tagen nach Fälligkeit und Zugang einer Rechnung oder gleichwertigen Zahlungsaufstellung"

- **laterOfDueAndInvoice** (taken): The thirty days run from the later of the day the claim fell due and the day the invoice reached the debtor: "nach Fälligkeit und Zugang" asks for both to have happened, so the period cannot start before the second of them.
- **dueDay** (live): The thirty days run from the due day alone: the invoice is only a condition, and the period is counted "nach Fälligkeit"; a creditor who sends the invoice late cannot postpone default by it.
- **invoiceDay** (live): The thirty days run from the day the invoice reached the debtor, whatever the due day: the debtor needs the invoice to know what to pay, and a claim can fall due before the invoice exists.

Taken: **laterOfDueAndInvoice**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The word is "und", so both events must have occurred before the days can be counted from them; the later of two days is the only day on which both have. The best case for dueDay is that a late invoice should not postpone default; the best case for invoiceDay is that the debtor cannot pay what he has not been told. The encoding runs all three: the law layer takes the reading as an input (`From where the thirty days run`), and the creditor's seat has a twin question for dueDay. Sentence 2 (the day of receipt of the invoice is uncertain) takes the same three readings, with the day of receipt of the counter-performance in the place of the day the invoice reached the debtor; the twin question answers for both sentences (Case H2 of `vz-cases-seat.l4` asks sentence 2 through it: 5 March from the due day, 7 March under the taken reading).
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B4 (due 1 March 2024, invoice 10 March: 10 April under the taken reading, 3 April from the due day, 10 April from the invoice)
Witness: vz-tests.l4 B6 (sentence 2: goods received 1 February 2024, claim due 15 February: 19 March under the taken reading and from the due day; 5 March from the day of receipt of the counter-performance alone)
Witness: vz-cases-seat.l4 Case H2 (sentence 2 through the twin question: due 1 February, counter-performance 5 February: 7 March taken, 5 March from the due day)
Witness: vz-cases-seat.l4 Case C (the same, asked through both seats and the twin question)
Note: The three readings agree whenever the invoice reaches the debtor on the due day or before it (B1, B2).
Note: Consumers: the same three readings apply once the special warning is in the invoice (B5).

### F2: On which day does default begin after a period of days that the Code counts "innerhalb von 30 Tagen" or "30 Tage nach"?

Provisions: BGB § 286(3) sentences 1 and 2; BGB § 286(2) nos. 1 and 2.
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the day that follows the thirty days`.
The text: "wenn er nicht innerhalb von 30 Tagen nach Fälligkeit und Zugang einer Rechnung oder gleichwertigen Zahlungsaufstellung leistet"

- **dayAfterTheLastDay** (taken): Default begins on the day after the last day of the period: the debtor who pays on the thirtieth day has paid "innerhalb von 30 Tagen" and is not in default; the thirty days are counted by § 187(1) and § 188(1) (the copied module).
- **theLastDayItself** (live): Default begins on the last day of the period: sentence 2 says the debtor is in default "spätestens 30 Tage nach" the due day and the receipt, which can be read as on the thirtieth day itself.

Taken: **dayAfterTheLastDay**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Sentence 1 puts default on the debtor who "nicht innerhalb von 30 Tagen leistet": a payment on day 30 is within 30 days, so default cannot begin on it. Sentence 2 is the fall-back for the same rule when the day of receipt of the invoice is uncertain, and is read the same way. The best case for the other reading is the literal "30 Tage nach", which can be counted as a day, not a period.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B1 (15 May 2024 + 30 days: 14 June is the last day, default from 15 June)
Note: Hand calculation, not run: the code has no switch for this reading. In scenario S1 default would begin on 14 June 2024 instead of 15 June: 17 + 184 + 9 days, 1,000,000 x 24.19 / 365 = 66,274.0 cents, against 65,945 cents under the taken reading (the day count of F6 held at actual days over 365).
Note: The same fork applies to § 286(2) nos. 1 and 2, where the last day of the calendar period is the last day on which performance is in time.

### F3: Does § 193 move the last day of the thirty days, or of a time fixed by the calendar, off a Saturday, Sunday or holiday?

Provisions: BGB § 193; BGB § 286(2) nos. 1 and 2; BGB § 286(3).
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the last day on which performance is in time`.
The text: "Ist an einem bestimmten Tage oder innerhalb einer Frist eine Willenserklärung abzugeben oder eine Leistung zu bewirken und fällt der bestimmte Tag oder der letzte Tag der Frist auf einen Sonntag, einen am Erklärungs- oder Leistungsort staatlich anerkannten allgemeinen Feiertag oder einen Sonnabend, so tritt an die Stelle eines solchen Tages der nächste Werktag."

- **restDayMovesTheLastDay** (taken): The last day on which payment is in time moves to the next working day when it is a Saturday, a Sunday or a public holiday at the place of payment: payment is a performance to be rendered "an einem bestimmten Tage oder innerhalb einer Frist".
- **noShift** (live): The last day does not move: the thirty days of § 286(3) are a period after which default arises, not a period within which the debtor owes performance, and § 193 is about the day a performance is due.

Taken: **restDayMovesTheLastDay**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text of § 193 names a performance to be rendered on a fixed day or within a period, and that is what § 286(2) no. 1 and the thirty days of § 286(3) are for the debtor who wants to pay in time. This is the opposite of the limitation row's reading of the same section for the end of a limitation period (that row's fork F1), because the words of § 193 fit here. The best case for noShift is that the thirty days are a consequence the Code attaches, not a duty. The public holidays are an input; none is built in.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B3 (day 30 is Sunday 31 March 2024, Easter Monday 1 April is a stated holiday, default from 3 April; without the shift, 1 April)
Witness: vz-cases-seat.l4 Case C and Case D (the twin question gives the other reading)
Note: The shift applies to every route that ends in a period or a calendar day: § 286(2) nos. 1 and 2 and § 286(3). A reminder, an action, a refusal or special reasons have no last day to move.

### F4: Does a reminder served on the due day itself count as one that "nach dem Eintritt der Fälligkeit erfolgt"?

Provisions: BGB § 286(1) sentence 1.
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `a day that is not before the due day`.
The text: "die nach dem Eintritt der Fälligkeit erfolgt"

- **sameDayCounts** (taken): A reminder (or an action, or a dunning notice) that reaches the debtor on the due day counts: a claim with a calendar due day is due from the start of that day, so a reminder on it is after the due moment.
- **onlyAfterTheDueDay** (live): Only a reminder on a later day counts: the Code says "nach dem Eintritt", and the due day is the day on which the claim became due.

Taken: **sameDayCounts**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Day granularity cannot tell what moment of the due day the claim fell due, and a claim that falls due on a calendar day can be demanded from the beginning of it. The best case for the other reading is the plain "nach". A reminder before the due day counts under neither reading.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B2 (reminder on the due day 10 January 2024: default from 10 January)
Note: Hand calculation, not run: the code has no switch for this reading. In B2 a reminder on 10 January would be no reminder under the other reading, and default would begin on 10 February 2024 by the thirty-day rule.

### F5: On which day does default begin when it comes by a reminder?

Provisions: BGB § 286(1).
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the day default begins by a reminder or what stands in for one`.
The text: "so kommt er durch die Mahnung in Verzug"

- **theDayItReaches** (taken): On the day the reminder reaches the debtor ("durch die Mahnung"), the action is served or the dunning notice is served: the first day of default is that day.
- **theNextDay** (live): On the day after: the reminder is an event in the sense of § 187(1), the day of an event is not counted, and the debtor has no chance to pay before it reaches him.

Taken: **theDayItReaches**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text says the debtor falls into default "durch die Mahnung", which puts default at the reminder. The best case for theNextDay is § 187(1) read as covering the start of any state that is measured in days. The encoding asks for the day the reminder reached the debtor, which is the day it is effective.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B2 (reminder reaches the debtor 20 January 2024: default from 20 January)
Note: Hand calculation, not run: under theNextDay default begins on 21 January 2024 in B2.

### F6: How are the days of "das Jahr" counted in the default interest?

Provisions: BGB § 288(1) sentence 2.
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the days counted from the first day to the last day` and `the days that make up a year`.
The text: "Der Verzugszinssatz beträgt für das Jahr fünf Prozentpunkte über dem Basiszinssatz."

- **actualDaysOver365** (taken): Each actual day of default is 1/365 of a year, whatever the year.
- **actualDaysOverTheDaysOfEachCalendarYear** (live): Each actual day is 1/365 of a year in an ordinary year and 1/366 of it in a leap year; a stretch is cut at 1 January because the base rate changes there.
- **thirtyDaysToAMonthOver360** (live): The German bank method: a month is thirty days, a year 360, and the 31st of a month counts as the 30th; the 30th and 31st are one day in the count and February is not given special treatment.

Taken: **actualDaysOver365**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The Code says "für das Jahr" and no more. Counting the actual days over 365 is the plainest: every day weighs the same. The calendar-year count is what "ein Jahr" is in a leap year, and the 30/360 count is what banks use; both are in the encoding and in the seats as twin questions, so a reviewer can ask each. The text of § 191, which counts a year as 365 days where a period need not run on end, is not about interest and is not taken as support.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 E (the day counts alone) and F1, F2 (S1: 65,945 / 65,772 / 65,583 cents; S2: 4,438 / 4,426 / 4,444 cents)
Witness: vz-cases-seat.l4 Case A and Case E (the same in euros, through the twin questions)
Note: Scenario S1 crosses two base-rate changes and 29 February 2024; the three counts give three different cents. S2 runs from 10 January to 30 March 2024: 81 actual days, 80 days on 30/360 (the 31st of March is the 30th).
Note: 30/360 here treats the 31st as the 30th for the first and the last day alike, and does not treat the last day of February as the 30th; other versions of 30/360 differ, and no test runs them (hand calculation, not run).

### F7: Which days of default bear interest: the first day, the day of payment?

Provisions: BGB § 288(1) sentence 1.
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the exact interest of a money debt`.
The text: "Eine Geldschuld ist während des Verzugs zu verzinsen."

- **firstDayCountsPaymentDayDoesNot** (taken): The first day of default bears interest and the day of payment does not: the debtor is in default from the first day, and performance on the day of payment ends the default on that day.
- **bothCount** (live): Both the first day and the day of payment bear interest: the debtor is in default on the day he pays, until he has paid.
- **neitherCounts** (live): Neither bears interest: the first day is the day of the event (§ 187(1)) and the day of payment is the day the debt ends.

Taken: **firstDayCountsPaymentDayDoesNot**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Interest "während des Verzugs" runs while the debtor is in default; he is in default on the first day, and the day he pays he stops being. The best case for bothCount is that he is in default until the payment is made, which is during the payment day. The seat asks for the day of payment, and a caller who wants the other count asks for the next day.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 F1 (payment on 10 January 2025: 65,945 cents; payment on 11 January 2025, which is the same as counting the day of payment: 66,247 cents)
Note: Hand calculation, not run: the code has no switch for the first day not counting. In S1 the interest would start on 16 June 2024: 1,000,000 x 23.95 / 365 = 65,616.4 cents, against 65,945.2.

### F8: On which day is the base rate read when default runs over a base-rate change?

Provisions: BGB § 288(1) sentence 2; BGB § 247(1) sentence 2.
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the day the base rate is read on for a piece`.
The text: "Eine Geldschuld ist während des Verzugs zu verzinsen. Der Verzugszinssatz beträgt für das Jahr fünf Prozentpunkte über dem Basiszinssatz."

- **eachDayOfDefault** (taken): The base rate in force on each day of default: the interest rate moves with the base rate on 1 January and 1 July.
- **firstDayOfDefault** (live): The base rate in force on the first day of default is used throughout.
- **dayOfPayment** (live): The base rate in force on the day of payment is used throughout.

Taken: **eachDayOfDefault**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: "über dem Basiszinssatz" names the rate that is in force, and § 247(1) says that it changes on two fixed days; a debtor in default across such a day owes the new rate for the days after it. The best case for firstDayOfDefault is that a rate is fixed when the debt falls due, as in a loan; for dayOfPayment that the debt is settled at the payment day. All three run: the law layer takes the reading as an input of `Terms of interest`, and the creditor's seat has a twin for the first day.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 F1 (S1: 65,945 / 68,712 / 62,986 cents with base rates 3, 2.5 and 2 as stated by the scenario)
Note: When default begins and ends within one half-year, the three readings agree (S2, S3).

### F9: After an excuse under § 286(4) ends, does default resume at once?

Provisions: BGB § 286(4).
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the day default begins`.
The text: "Der Schuldner kommt nicht in Verzug, solange die Leistung infolge eines Umstands unterbleibt, den er nicht zu vertreten hat."

- **resumesAtOnce** (taken): The debtor is not in default only while the excuse lasts ("solange"); when it ends, the earlier reminder or the thirty days still stand and default is on, with no new reminder.
- **needsAFreshReminder** (live): The excuse breaks the chain: once it has ended, the debtor is in default only after a fresh reminder after its end.

Taken: **resumesAtOnce**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: "solange" ties the bar to the time the excuse lasts, and says nothing that undoes the earlier reminder. The best case for the other reading is that a reminder given while the debtor was excused was not one he could act on. Whether he was not responsible for the circumstance is a judgment for a court (F19): the person states the stretch as a finding.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B11 (excuse before default would begin: default from the day after it; excuse inside default: not in default inside the stretch and again from the day after) and F1 (62,397 cents)
Note: Hand calculation, not run: under needsAFreshReminder, interest in the S1 inside-excuse case stops at 24 June 2024: 1,000,000 x 0.12 x 10 / 365 = 3,287.7 cents, against 62,397 cents.

### F10: Is the flat amount of § 288(5) owed once for each instalment in default, or once for the claim?

Provisions: BGB § 288(5) sentence 1 and sentence 2.
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the flat amount in cents on`.
The text: "Dies gilt auch, wenn es sich bei der Entgeltforderung um eine Abschlagszahlung oder sonstige Ratenzahlung handelt."

- **oncePerInstalment** (taken): Each instalment or advance payment in default is an Entgeltforderung of its own that earns the forty euros.
- **oncePerClaim** (live): The flat amount is owed once for the whole claim, however many instalments are in default: the claim is the one the subsection names.

Taken: **oncePerInstalment**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Sentence 2 says the flat amount is owed "auch" where the Entgeltforderung is an instalment, which only has a use if each instalment can earn it. The best case for the other reading is that the subsection says "einen Anspruch", one claim. The creditor's seat has the twin question; the count of instalments in default is an input, and every instalment is taken to be in default from the same day (a limit: the encoding does not model a schedule of due days).
Divergence: observable; status: resolved.
Witness: vz-tests.l4 G (three instalments: 12,000 cents; once for the claim: 4,000 cents)
Witness: vz-cases-seat.l4 Case A (120 euros and 40 euros)

### F11: Does a higher rate from another legal ground replace the default rate, or is it added to it?

Provisions: BGB § 288(3).
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the percent per year of default interest, reading the base rate on`.
The text: "Der Gläubiger kann aus einem anderen Rechtsgrund höhere Zinsen verlangen."

- **replaces** (taken): The higher rate applies instead of the default rate, for the days of default: "höhere Zinsen" is a higher rate, and the creditor can demand it.
- **isAdded** (rejected): The other ground's rate is added to the default rate.

Taken: **replaces**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: A creditor can demand "höhere Zinsen", a higher interest: the better of two rates, not the sum. The summed reading would make the debtor pay twice for the same money and is rejected. A lower rate from another ground leaves the default rate alone. The encoding takes the other rate as given: whether the other ground really gives it is not decided here.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 D and F (14.5 percent over 12 percent; 10 percent under 12 percent; S2 with 9.5 percent: 5,271 cents)
Note: Hand calculation, not run: the rejected reading would give S2 17.5 percent: 250,000 x 0.175 x 81 / 365 = 9,708.9 cents, against 5,270.5 cents.

### F12: Who must not be a consumer for the nine points of § 288(2)?

Provisions: BGB § 288(2); BGB § 288(5) sentence 1.
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the percentage points over the base rate`.
The text: "Bei Rechtsgeschäften, an denen ein Verbraucher nicht beteiligt ist, beträgt der Zinssatz für Entgeltforderungen neun Prozentpunkte über dem Basiszinssatz."

- **noConsumerOnEitherSide** (taken): Nine points only where neither the debtor nor the creditor is a consumer: "an denen ein Verbraucher nicht beteiligt ist" speaks of the transaction, not of the debtor; subsection (5) says "dieser", the debtor, where it means the debtor.
- **debtorNotAConsumer** (live): Nine points whenever the debtor is not a consumer: the transaction is one in which a consumer takes part only if the debtor is one.

Taken: **noConsumerOnEitherSide**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The Code uses different words in subsection (2), "Rechtsgeschäfte, an denen ein Verbraucher nicht beteiligt ist", and in subsection (5), "wenn dieser kein Verbraucher ist", and a reading that gives them one meaning leaves one phrase idle. So the encoding takes the nine points to need no consumer on either side, and the flat amount to need only a debtor who is no consumer. The best case for the other reading is that the legislator meant a debtor protected as a consumer.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 D (a consumer creditor against a business debtor: five points, flat amount owed)
Witness: vz-cases-seat.l4 Case D
Note: Hand calculation, not run: under debtorNotAConsumer, S1 with a consumer creditor would bear 12 percent on 15 June 2024, not 8.
Note: The same debt thus has a five-point rate and a forty-euro flat amount: the encoding does not hide that the two subsections ask different questions.

### F13: How is the interest rounded?

Provisions: BGB § 288(1).
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `rounded half up to a whole cent`.
The text: "Eine Geldschuld ist während des Verzugs zu verzinsen."

- **onceHalfUpAtTheEnd** (taken): Every sum is exact, and the total is rounded once, half up, to a whole cent.
- **perPiece** (live): Each piece (one half-year) is rounded to the cent and the pieces are added.
- **halfToEven** (live): The total is rounded half to even, as this build's ROUND does.

Taken: **onceHalfUpAtTheEnd**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The Code says nothing about rounding. One rounding at the end loses the least, and half up is what an invoice does. The measurement is this: on this `l4` and on main build 98, ROUND 0.5 is 0, ROUND 1.5 is 2 and ROUND 2.5 is 2, so ROUND rounds half to even, and the encoding does not use it. For S1 the three readings give the same 65,945 cents (per piece: 5,260 + 57,973 + 2,712).
Divergence: observable; status: resolved.
Witness: vz-tests.l4 F6 (0.5 to 1, 2.5 to 3, 2.49 to 2; the exact interest of S1 is 4,814,000 / 73 cents)

### F14: Is the debtor "not in default" or "no answer" where no route into default is met on the facts given?

Provisions: BGB § 286(1) to (3).
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the debtor is in default on`.
The text: "so kommt er durch die Mahnung in Verzug"

- **notInDefault** (taken): JUST FALSE: § 286 says when the debtor "kommt ... in Verzug" and when he "nicht in Verzug" kommt; on the facts given no route is met, so he is not in default.
- **noAnswer** (live): NOTHING: the facts given may be incomplete, and the Code does not say that these are the only routes.

Taken: **notInDefault**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The conditions of § 286 are introduced by "wenn", "so" and "solange", words that give the text's own no where they fail, and the question "in default on this day?" has a day-level answer. The encoding returns NOTHING for the day default begins, where there is none, and for an agreement that departs (F19). The best case for noAnswer is that the person may have left a fact out; the seat's @desc asks for every route.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B13 (nothing stated: not in default) and B5 (a consumer without the warning)

### F15: Before default, does § 287 say the debtor does not answer for negligence or accident, or nothing?

Provisions: BGB § 287 sentences 1 and 2.
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the debtor answers for every negligence on`.
The text: "Der Schuldner hat während des Verzugs jede Fahrlässigkeit zu vertreten."

- **silentBeforeDefault** (taken): NOTHING before default: the section widens the debtor's responsibility "während des Verzugs" and says nothing outside it; § 276 and the rest of the law on responsibility, which are not deposited, may make negligence attributable outside default, so this section cannot say "no".
- **noBeforeDefault** (live): JUST FALSE before default: "während des Verzugs" is a period the text fixes in its own words, and the guide's convention for a period so fixed (the periods entry of docs/ENCODING-GUIDE.md dated 2026-11-05, limb (a), and the "while" variant in the guide's summary paragraph that begins "In short") answers JUST FALSE outside it, so outside default the section does not raise the standard.

Taken: **silentBeforeDefault**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The reason for NOTHING is that § 276 and the rest of the law on responsibility are not deposited and may make negligence attributable outside default, so a "no" from this section would say too much. The guide's convention for a scope limit with no "only" (limb (c)) also gives NOTHING, but limb (a) of the periods entry and the "while" variant of the guide's summary paragraph fit "während des Verzugs" at least as well, and they give JUST FALSE: that is the best case for the other reading. The independent tester read it that way (E2 and E5 of `tests-independent.l4`, left red and declared in `check.sh`); its own account is that it mapped the question as "does § 287 raise the standard", which is not the question the seats ask ("does the debtor answer for negligence on that day"), so the two rows are declared with the reason "tester mapping error". Within default, sentence 2's "es sei denn" is the text's own exception, so where the damage would have happened anyway the answer is JUST FALSE. The question is the open one of docs/design-question-false-or-nothing.md.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 C (before default: no answer; during default: yes; the exception: no)
Witness: tests-independent.l4 E2 and E5 (the tester expected JUST FALSE before default; both red)

### F16: Outside the gate of § 288(6), is an agreement "valid", or is there no answer?

Provisions: BGB § 288(6) sentences 1 to 4.
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `section 288(6) makes the agreement ineffective`.
The text: "Die Sätze 1 bis 3 sind nicht anzuwenden, wenn sich der Anspruch gegen einen Verbraucher richtet."

- **silentOutsideTheGate** (taken): The question is "does § 288(6) make it ineffective"; where the agreement was not made in advance or the claim is not an Entgeltforderung the subsection is silent: NOTHING. Against a consumer sentence 4 says the subsection does not apply: JUST FALSE.
- **validOutsideTheGate** (rejected): An agreement the subsection does not reach is valid: JUST FALSE for "ineffective" in every case outside the gate.

Taken: **silentOutsideTheGate**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Subsection (6) makes some agreements ineffective and does not say that every other agreement is valid; other rules (§ 307, for one, not deposited) may still strike it. The function therefore never answers "valid". Two readings of how far the gate reaches are forks of their own: F22 (does "im Voraus" reach sentences 2 and 3?) and F25 (a claim that is not an Entgeltforderung). Against a consumer the subsection itself says its sentences do not apply, and that is answered JUST FALSE for the question the function asks.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 H (six kinds of agreement, three findings of gross unfairness, and the three ways out of the gate) and vz-cases-seat.l4 Case I

### F17: Where the debtor of an Entgeltforderung is a consumer, or not yet in default, is the flat amount nothing, or no answer?

Provisions: BGB § 288(5) sentence 1.
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the flat amount in cents on`.
The text: "Der Gläubiger einer Entgeltforderung hat bei Verzug des Schuldners, wenn dieser kein Verbraucher ist, außerdem einen Anspruch auf Zahlung einer Pauschale in Höhe von 40 Euro."

- **zeroEuros** (taken): JUST 0: "bei Verzug" and "wenn dieser kein Verbraucher ist" are the text's own conditions, and where they fail the subsection gives no flat amount.
- **noAnswer** (live): NOTHING: where a condition fails, the Code gives the creditor no flat amount here, and says nothing about whether another provision does.

Taken: **zeroEuros**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The subsection is introduced by conditions it states itself, and the amount is a number; JUST 0 answers the question "what flat amount can I claim under this subsection". A claim that is not an Entgeltforderung is outside the subsection and answers NOTHING (the independent tester expected JUST 0 for a damages claim in default: fork F25). The best case for noAnswer is that "nothing under this subsection" is not "nothing at all".
Divergence: observable; status: resolved.
Witness: vz-tests.l4 G (consumer debtor: 0; before default: 0; another debt for money: no answer)

### F18: Which day is the day of payment: the day the debtor transfers the money, or the day it reaches the creditor?

Provisions: BGB § 288(1); BGB § 286(3).
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the exact default interest up to a payment day`.
The text: "Eine Geldschuld ist während des Verzugs zu verzinsen."

- **theDayItReachesTheCreditor** (taken): The day the money reaches the creditor's account: performance is rendered when the creditor can dispose of the money.
- **theDayTheDebtorTransfers** (live): The day the debtor makes the transfer: a debt for money is discharged by the act the debtor must do, and delay in the banks is not his.

Taken: **theDayItReachesTheCreditor**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The Code does not say, and neither of the two sections deposited here does. The encoding does not choose: the day of payment is an input, the seat's @desc names the day it reaches the creditor, and a caller who holds the other view gives the other day. Both the interest and the question whether the thirty days were kept depend on it.
Divergence: unassessed; status: resolved.
Note: The Code points to nothing here; no commentary or case was read.
Note: Where it shows (no test compares two answers): vz-seat-creditor.l4 and vz-seat-debtor.l4, the input `the day of payment`

### F19: Which judgments does the Code leave to a court, and how are they stated?

Provisions: BGB § 286(2) nos. 2 and 4; BGB § 286(3) sentence 2; BGB § 286(4); BGB § 286(5); BGB § 287 sentence 2; BGB § 288(6) sentences 2 and 3.
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `Facts about default` and `Terms of interest`.
The text: "aus besonderen Gründen unter Abwägung der beiderseitigen Interessen der sofortige Eintritt des Verzugs gerechtfertigt ist"

- **statedAsFindings** (taken): Each judgment is an input the person states as a finding ("a court finds ..."), and the answer is conditional on it: special reasons for immediate default, the reasonable time of a calendar period, the excuse, the uncertainty of the day of receipt, the gross unfairness of an agreement, whether the damage would have happened with timely performance.
- **guessedByTheEncoding** (rejected): The encoding decides these itself from the facts.

Taken: **statedAsFindings**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The repository's design default: a judgment the law hands to someone else is answered conditionally, never guessed. For § 286(2) no. 2 the encoding takes the time the person gives to be reasonable, since the Code gives no figure. For § 286(5) an agreement that departs from subsections (1) to (3) is judged by § 271a, which is not deposited, and the encoding answers NOTHING.
Divergence: unassessed; status: resolved.
Note: No finding is built in.
Note: Where it shows (no test compares two answers): vz-tests.l4 B11, B12 and H; vz-cases-seat.l4 Case G and Case I

### F20: Does a later excused stretch take back the flat amount of § 288(5) or the claim for further damage of § 288(4)?

Provisions: BGB § 288(5) sentence 1; BGB § 288(4); BGB § 286(4).
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the flat amount in cents on` and `the claim for further damage is open once default has begun on`.
The text: "Der Schuldner kommt nicht in Verzug, solange die Leistung infolge eines Umstands unterbleibt, den er nicht zu vertreten hat."

- **staysOnceEarned** (taken): The flat amount and the claim for further damage arise when default begins and stay: § 286(4) says only that the debtor is not in default while the excuse lasts, and nothing that takes back what default has already brought.
- **lapsesInTheExcuse** (live): On a day of the excused stretch the debtor is not in default, so the condition "bei Verzug" of § 288(5) is not met on that day, and the flat amount is not owed on it.

Taken: **staysOnceEarned**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: A flat amount is a sum owed once, not a rate that runs by the day, so it is earned at the moment default begins; the interest, which does run by the day, skips the excused days (F9). The best case for the other reading is the text of § 286(4) read at every day: no default on that day, no claim that depends on default. The question about a flat amount or about further damage is therefore asked as "has default begun on or before the day", not "is the debtor in default on the day"; the two are different questions in the law layer, and the second is false inside the stretch.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 G (1 July 2024 lies in the excused stretch 25 June to 5 July and default began on 15 June: the flat amount is 4,000 cents; "in default on" the same day is false)
Note: The question takes no day of payment, so it is still answered after the debt is paid; the same holds of `the debtor is in default on`. The seats ask about days on or before payment.

### F21: What does the encoding answer where the facts the person gives contradict each other: a day fixed by the calendar after the due day, a time fixed after an event that another route cuts short, or an excuse that ends before it begins?

Provisions: BGB § 286(2) no. 1; BGB § 286(2) no. 2; BGB § 286(3) sentence 1; BGB § 286(4).
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the facts leave default open`.
The text: "für die Leistung eine Zeit nach dem Kalender bestimmt ist"

- **noAnswerOnContradiction** (taken): Where (a) the day the calendar fixes for performance is after the due day the person gave, (b) a time fixed after an event ends after the due day and a reminder, a refusal, special reasons, the calendar or the thirty days put default on or before its last day, or (c) an excused stretch ends before it begins, the facts contradict each other, and the answer about default for a day on or after the due day is NOTHING. A day before the due day is a day of no default (JUST FALSE) on every reading, unless an agreement departs from the Code (then NOTHING). Taken by the encoder on an independent reviewer's reasoning; not ruled.
- **liftTheDueDay** (live): The due day is the later of the day the person gave and the day the calendar fixes (or the end of the time fixed): a claim cannot be demanded before the time fixed for performance (§ 271(2), recalled and not deposited: "im Zweifel" the creditor cannot demand it sooner), so the thirty days of § 286(3) run from that later day.
- **earliestRouteAsGiven** (live): The facts are taken as given and the earliest route wins. For a day fixed by the calendar this put default five weeks before an agreed day of payment (the first version of Case H), which is why the encoding does not do it. For a time fixed after an event it was the first version of this row: delivery and invoice on 1 March 2024, payable 60 days after delivery (30 April), the due day given as 1 March, gave default from 2 April 2024 by the thirty-day rule, inside the time fixed. An independent reviewer showed that the ground for it (the claim may fall due at the event with a time to pay) fits "payable by 16 March" equally, so it is an alternative and no longer the taken reading.

Taken: **noAnswerOnContradiction**, taken by Claude 2026-11-30 (written; committed 2026-12-02), reasons revised 2026-12-02, no domain expert has reviewed it.
Why: Both § 286(2) no. 1 and no. 2 speak of "Zeit für die Leistung" fixed by the calendar or by an event and the calendar. A person who gives a due day before the day or the end of the time that is fixed for performance has given facts of which at least one is wrong, and the encoding does not say which; nor does it put default inside the time fixed. liftTheDueDay is the helpful answer and rests on § 271(2), which is not deposited; its best case is that a person who gives the earlier day plainly means the claim the contract fixes. The best case for earliestRouteAsGiven is that a claim may fall due at the event while the debtor has a time to pay, that the thirty days of § 286(3) are a backstop ("spätestens") whose own text gives the earlier date, and that a person who states a due day of 1 March and a time of 60 days means exactly that; the same ground fits a calendar day ("payable by 16 March"), which is why the encoding treats the two alike, and both turn on § 271, not deposited. A time that ends on or before the due day contradicts nothing, and nor does one that no other route cuts short: default then begins on the day after it. The guard for no. 2 is not symmetric with the one for no. 1: a time after an event that ends after the due day with nothing else stated is accepted (tests B8, B8b), because a strict guard would call every such case a contradiction, including those a frozen test of the independent author asserts (1134 and 1136). The asymmetry follows what the live readings say. With nothing else stated, the taken reading (the time is accepted as it is) and liftTheDueDay (the due day lifted to the end of the time, 30 April) both give 1 May, so the answer is a day. With a reminder on 10 March inside the time they give 10 March and 1 May, because the lifted due day voids a reminder that comes before it ("nach dem Eintritt der Fälligkeit", § 286(1)), so the answer is NOTHING. The guard answers NOTHING where the two live readings differ; it is a conservative approximation of that, and it over-blocks where they agree: an excuse that covers both the thirty-day route and the end of the time (an excuse from 1 April to 5 May: both readings give 6 May), and a refusal or a reminder on the last day of the time (30 April: both give 30 April; a reminder differs under the other reading of F4); tests B8b record these as known over-blocks. The contradiction can also depend on how the thirty days are read (F1): an invoice that reached the debtor on 20 April gives 1 May under the taken reading, and NOTHING when the thirty days are counted from the due day (2 April, inside the time). An excuse given the wrong way round was first ignored, which gave a confident answer for a fact the person stated; it now leaves default open. For the days before the due day the answer is JUST FALSE, because no route puts default before the claim is due and no reading differs; an agreement that departs from the Code may have put default earlier, so there it stays NOTHING. The interest follows: a payment on or before the due day bears nothing on any reading (the day of payment bears no interest, F7), so the answer is JUST 0 (tests B17); a payment after it has no answer, as has the flat amount from the due day on, because both depend on the day default begins, which is what the facts leave open.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B7 (a calendar day of 16 March against a due day of 1 March: no day, no "in default", no interest, no flat amount), B8b (a time after an event: no day with an invoice, a reminder, a refusal or special reasons inside it; a day with nothing else, or with a reminder after it), B11b (the inverted excuse) and B16 (the days before the due day)
Witness: vz-tests.l4 B17 (the interest where the payment is on or before the due day: 0; after it: no answer)
Witness: vz-cases-seat.l4 Case H, Case H2 and Case B
Note: The first version of Case H had a due day of 10 January and a calendar day of 16 March and expected default on 10 February; an independent review found that the facts contradict each other. The case is re-posed on a due day of 16 March (default from 19 March) and the old facts now answer NOTHING. In round 3 the guard was extended to a time fixed after an event (B8b: 2 April became NOTHING).

### F22: Does "im Voraus" in § 288(6) sentence 1 reach sentences 2 and 3?

Provisions: BGB § 288(6) sentences 1 to 3.
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `section 288(6) makes the agreement ineffective`.
The text: "Gleiches gilt für eine Vereinbarung, die diesen Anspruch beschränkt oder den Anspruch des Gläubigers einer Entgeltforderung auf die Pauschale nach Absatz 5 oder auf Ersatz des Schadens, der in Kosten der Rechtsverfolgung begründet ist, ausschließt oder beschränkt, wenn sie im Hinblick auf die Belange des Gläubigers grob unbillig ist."

- **inAdvanceForAllSixKinds** (taken): The agreement must have been made in advance for every one of the six kinds: "Gleiches gilt" carries the legal consequence and the scope of sentence 1 over to the further kinds; an agreement made later is outside the subsection and the answer is NOTHING.
- **inAdvanceForSentence1Only** (live): Only sentence 1 says "im Voraus". An exclusion of the interest claim made after default is then not reached by any sentence (sentence 2 covers a limit of the interest claim and an exclusion or limit of the flat amount and of the costs, not an exclusion of the interest claim), so § 288(6) does not make it ineffective: JUST FALSE. The other five kinds are judged by sentences 2 and 3 whenever the agreement was made.

Taken: **inAdvanceForAllSixKinds**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The subsection is one provision about advance agreements, and sentence 2 begins "Gleiches gilt", the same applies, which is most naturally the same rule for further kinds of agreement. The best case for the other reading is the wording: sentence 3 has no "im Voraus" at all, and for an exclusion of the interest claim made later the text names no other sentence, so its own no is plausible; the independent tester read it so (J3 of `tests-independent.l4`, left red and declared). The question is also the open one of docs/design-question-false-or-nothing.md: whether a condition that fails gives JUST FALSE or NOTHING.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 H (not made in advance: no answer, for all six kinds)
Witness: tests-independent.l4 J3 (the tester expected JUST FALSE for an exclusion of interest agreed after default; red)
Note: Hand calculation, not run: the code has no switch for inAdvanceForSentence1Only.

### F23: On which day does default begin where the debtor refuses seriously and finally?

Provisions: BGB § 286(2) no. 3.
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the day default begins because the debtor refuses`.
The text: "der Schuldner die Leistung ernsthaft und endgültig verweigert"

- **laterOfRefusalAndDueDay** (taken): From the later of the day of the refusal and the due day: no reminder is needed, and default needs a claim that is due.
- **theNextDay** (live): From the day after the refusal, as for a reminder in fork F5.
- **onlyAfterTheDueDay** (live): A refusal before the claim is due gives no early default at all; default then needs a reminder or another route.

Taken: **laterOfRefusalAndDueDay**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text says a reminder is not needed ("Der Mahnung bedarf es nicht"), which puts default where it would have begun by reminder: when the refusal is made, if the claim is due. A refusal before the due day is the case where the later of the two days is the due day. The best case for onlyAfterTheDueDay is that a refusal of what is not yet due is no refusal of performance; for theNextDay, that F5 has the same question.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B9 (a refusal on 2 March before the due day 10 March: default from 10 March; on 15 March: from 15 March)
Note: Hand calculation, not run: under theNextDay a refusal on 15 March gives default from 16 March 2024.

### F24: Can an excused stretch begin after default has begun, given § 287?

Provisions: BGB § 286(4); BGB § 287 sentence 2.
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the day is inside the excused stretch`.
The text: "Er haftet wegen der Leistung auch für Zufall, es sei denn, dass der Schaden auch bei rechtzeitiger Leistung eingetreten sein würde."

- **mayBeginDuringDefault** (taken): The stretch is as the person states it, wherever it lies: § 286(4) says the debtor is not in default "solange" the circumstance lasts, and says nothing that limits when it can begin; default is interrupted for its days and the interest skips them.
- **onlyBeforeDefault** (live): An excuse can only keep default from beginning: once the debtor is in default § 287 makes him answer for every negligence and for accident as to the performance, so a circumstance that arises later is no ground for ending default for its days.

Taken: **mayBeginDuringDefault**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: § 286(4) is about when the debtor "kommt" into default and sets its own condition ("solange"); § 287 is about what he answers for in damages once in default, which is a different question from whether he is in default on a day. The best case for the other reading is that a debtor liable even for accident cannot be excused by a later circumstance, so a stretch inside default has no effect. The excuse itself is a finding the person states (F19).
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B11 and F1 (an excuse inside default: not in default for its days; 62,397 cents), vz-cases-seat.l4 Case B (561.78 euros)
Note: Hand calculation, not run: under onlyBeforeDefault the August stretch of scenario 1 changes nothing and the interest is 659.45 euros instead of 561.78.

### F25: Where the claim is not of the kind a subsection names, does the encoding answer NOTHING or a closed no?

Provisions: BGB § 288(5) sentence 1; BGB § 288(6); BGB § 288(1).
Where: `legalese-sonnet-5.5-default/vz-law-zins.l4`, `the flat amount in cents on`, `section 288(6) makes the agreement ineffective` and `the exact default interest up to a payment day`.
The text: "Der Gläubiger einer Entgeltforderung hat bei Verzug des Schuldners, wenn dieser kein Verbraucher ist, außerdem einen Anspruch auf Zahlung einer Pauschale in Höhe von 40 Euro."

- **nothingOutsideTheKind** (taken): For a claim that is not an Entgeltforderung (the flat amount, § 288(6)) or a debt that is not for money (the interest amount) the subsection is silent about it, and the answer is NOTHING.
- **closedNegative** (live): The subsection names the kind of claim it gives something to; for any other kind it gives nothing, and the answer to "what flat amount can I claim under it" is JUST 0, to "does § 288(6) make it ineffective" JUST FALSE, and to "how much interest under § 288(1)" JUST 0.

Taken: **nothingOutsideTheKind**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: A subsection that names a kind of claim ("Gläubiger einer Entgeltforderung", "Geldschuld") is a scope limit with no "only", and the guide's convention for such a limit is NOTHING (limb (c)); another section may give damages a claim of their own, which "0" would deny. The best case for closedNegative is that the question put to each function is "under this subsection", and the text is clear that the subsection gives a damages claim no flat amount; "no answer" there reads as "I cannot tell", which is not true. The independent tester read it so, in four rows (I4 and W4c for the flat amount of a damages claim in default, J12 for § 288(6), F11b for the interest amount of a debt that is not for money), all left red and declared in `check.sh`. The question is the open one of docs/design-question-false-or-nothing.md. Note that the encoding itself answers JUST 0 for a consumer debtor and for a day before default (F17), where the subsection's own conditions fail.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 G, H and F (another debt for money: no answer; a debt not for money: no answer)
Witness: tests-independent.l4 I4, J12, W4c, F11b (all red)

### F26: Where the day the calendar fixes, or the end of a time fixed after an event, is before the due day, when does default begin?

Provisions: BGB § 286(2) no. 1; BGB § 286(2) no. 2.
Where: `legalese-sonnet-5.5-default/vz-law-verzug.l4`, `the day default begins`.
The text: "für die Leistung eine Zeit nach dem Kalender bestimmt ist"

- **onTheDueDay** (taken): On the due day: the day after the calendar day or the end of the time is raised to the day the claim fell due, as every route is (default needs a claim that is due), as for a refusal before it (fork F23). Calendar 15 March, due 20 March: default from 20 March.
- **theDayAfterTheDueDay** (live): On the day after the due day: the debtor has the due day, the first day on which he can be asked, to perform in time, as where the calendar day is the due day (calendar 20 March, due 20 March: default from 21 March). Calendar 15 March, due 20 March: default from 21 March.
- **noAnswer** (live): NOTHING, as where the calendar day is after the due day (fork F21): a calendar day and a due day that differ are two facts of which one may be wrong.

Taken: **onTheDueDay**, taken by Claude 2026-11-30 (written; committed 2026-12-02), reasons revised 2026-12-02, no domain expert has reviewed it.
Why: The encoding raises the day of every route to the due day, because default needs a claim that is due: § 286(1) counts a reminder only if it comes "nach dem Eintritt der Fälligkeit" and § 286(3) counts thirty days "nach Fälligkeit"; the Code's statement that performance can be demanded at once is in § 271, which is not deposited. So a calendar day, or the end of a time fixed after an event, before the due day gives default on the due day itself: the first day on which the claim is due and the reminder is dispensed with by § 286(2) no. 1 or no. 2. Put plainly with fork F2 as taken: F2 puts default on the day after the last day for performance (16 March where the calendar day is 15 March); that day is before the due day of 20 March, so it is raised to the due day, and default begins on 20 March, the due day itself and not the day after it. Where the calendar day is the due day it gives the day after, by fork F2 (the debtor has the last day for performance in time). The two differ by a day, an edge of the encoding that the review found. Fork F2 enters only for a time that is still running on the due day: with the calendar day before the due day, the day after it (16 March in the example) is a day on which the claim was not yet due, and nothing in § 286 says the debtor must also be given the due day. The best case for theDayAfterTheDueDay is that F2's premise, that the debtor can perform on the last day of the time, applies equally to the due day, the first day on which he can be asked: a debtor whose time lapsed before the claim fell due still has that day to pay, and the two cases should not differ. The best case for noAnswer is that F21 treats a calendar day after the due day as a contradiction, and a calendar day before it is the same mismatch of two facts seen from the other side, so the answer would be NOTHING for every pair of different days (the assertions of B8c, B15 and Case H2 that give a date would then give NOTHING). Taken by the encoder; not ruled.
Divergence: observable; status: resolved.
Witness: vz-tests.l4 B8c and B15 (calendar 15 March against a due day of 20 March: 20 March; calendar 20 March: 21 March; a time after an event ending 15 March: 20 March; a time ending 30 April against a due day of 10 May: 10 May)
Witness: vz-cases-seat.l4 Case H2
Note: Hand calculation, not run: under theDayAfterTheDueDay the first three facts of B15 give 21 March, 21 March and 21 March, and the fact of B8c gives 11 May; under noAnswer all four give NOTHING.

## 6. Answer table

The 24 exported questions. "Inputs" counts the plain facts each takes.

| seat | question | answers | inputs |
| --- | --- | --- | --- |
| creditor | `is my debtor in default on a day` | yes, no, or no answer | 21 |
| creditor | `since what day is my debtor in default` | a date, or no answer | 20 |
| creditor | `since what day is my debtor in default if the thirty days run from the due day` | a date, or no answer | 20 |
| creditor | `since what day is my debtor in default if a rest day does not move the last day` | a date, or no answer | 20 |
| creditor | `what default interest rate does my debt bear on a day` | a percent per year, or no answer | 6 |
| creditor | `how much default interest do I get up to the day of payment, in euros` | an amount in euros, or no answer | 25 |
| creditor | `how much default interest do I get if each calendar year is counted by its own days` | an amount in euros, or no answer | 25 |
| creditor | `how much default interest do I get if a month is counted as thirty days over 360` | an amount in euros, or no answer | 25 |
| creditor | `how much default interest do I get if the base rate of the first day of default is used throughout` | an amount in euros, or no answer | 25 |
| creditor | `what flat amount can I claim on a day, in euros` | an amount in euros, or no answer | 22 |
| creditor | `what flat amount can I claim on a day if it is owed once for the whole claim` | an amount in euros, or no answer | 21 |
| creditor | `can I also claim further damage on a day` | yes, no, or no answer | 21 |
| creditor | `how much of my damages for the costs of legal enforcement remain after the flat amount, in euros` | a number of euros | 2 |
| creditor | `does my debtor answer for every negligence on a day` | yes, no, or no answer | 21 |
| creditor | `does my debtor answer for accident as to the performance on a day` | yes, no, or no answer | 22 |
| creditor | `does section 288(6) make my agreement ineffective` | yes, no, or no answer | 5 |
| debtor | `am I in default on a day` | yes, no, or no answer | 21 |
| debtor | `since what day am I in default` | a date, or no answer | 20 |
| debtor | `how much default interest will I owe if I pay on a day, in euros` | an amount in euros, or no answer | 25 |
| debtor | `what default interest rate applies to what I owe on a day` | a percent per year, or no answer | 6 |
| debtor | `what flat amount will I owe on a day, in euros` | an amount in euros, or no answer | 22 |
| debtor | `do I answer for every negligence on a day` | yes, no, or no answer | 21 |
| debtor | `do I answer for accident as to the performance on a day` | yes, no, or no answer | 22 |
| debtor | `does section 288(6) make the agreement I made ineffective` | yes, no, or no answer | 5 |

## 7. Checks run

All run on 2026-11-30 in the worktree, with `JL4_LIBRARY_PATH` unset, after the last change to any `.l4` file of the row; this file and `encoding.json` were written while the runs went on, and `check.sh` does not read them.

**Run 1: the installed development build against the newest cached main build.** `./check.sh`, with neither `L4_MAIN` nor `L4_MAIN_BUILD` set, run as `HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 ALL_PROXY=http://127.0.0.1:9 ./check.sh`.
The proxy was set so that the release lookup of `fetch-main-l4.sh` fails and no request leaves the machine; the script then falls back, as it says it will, to the newest build already cached, build 112.
The exit status of `check.sh` was 0. Standard output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent.l4                           7       179       7        0         7 |      7       179       7        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vz-cases-seat.l4                               0       158       0        0         0 |      0       158       0        0  same
vz-law-verzug.l4                               0         0       0        0         0 |      0         0       0        0  same
vz-law-zins.l4                                 0         0       0        0         0 |      0         0       0        0  same
vz-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vz-seat-creditor.l4                            0         0       0        0         0 |      0         0       0        0  same
vz-seat-debtor.l4                              0         0       0        0         0 |      0         0       0        0  same
vz-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vz-tests.l4                                    0       226       0        0         0 |      0       226       0        0  same
TOTAL (11 modules)                             7       563       7        0           |      7       563       7        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 1, verbatim:

```
lockedrun: waiting for the run lock (holder pid 14000); waited 0s
lockedrun: waiting for the run lock (holder pid 14000); waited 60s
lockedrun: waiting for the run lock (holder pid 14000); waited 120s
lockedrun: waiting for the run lock (holder pid 14000); waited 180s
fetch-main-l4: warning: could not look up the newest release (network failure?); using the newest build already cached, l4-ide-build-112. It may not be the newest main build.
```

**Run 2: the installed development build against build 98.** `L4_MAIN_BUILD=98 ./check.sh` (no `L4_MAIN`; build 98 was already in the cache, so nothing was fetched); exit status 0. Standard output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent.l4                           7       179       7        0         7 |      7       179       7        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vz-cases-seat.l4                               0       158       0        0         0 |      0       158       0        0  same
vz-law-verzug.l4                               0         0       0        0         0 |      0         0       0        0  same
vz-law-zins.l4                                 0         0       0        0         0 |      0         0       0        0  same
vz-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vz-seat-creditor.l4                            0         0       0        0         0 |      0         0       0        0  same
vz-seat-debtor.l4                              0         0       0        0         0 |      0         0       0        0  same
vz-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vz-tests.l4                                    0       226       0        0         0 |      0       226       0        0  same
TOTAL (11 modules)                             7       563       7        0           |      7       563       7        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 2, verbatim:

```
(empty)
```

Read: the counts of each module are in the table above, and for every module they are the same on the main build as on the development build.
`vz-tests.l4` has 226 satisfied assertions and `vz-cases-seat.l4` 158, in both runs; `tests-independent.l4` has 179 satisfied and 7 failed in both, which is the number `check.sh` expects for it (the column "expected"; the table in `check.sh` lists the seven by name and reason, and `check.sh` also compares the lines of the failed assertions with a list of the seven lines, so a run that fixed one and broke another goes red), so the run is green with those failures counted and named (section 9); the other modules have none, and are checked for errors only.
The diagnostics were read, not the exit codes: `check.sh` counts error diagnostics and assertion lines, and it does not see a different `#TRACE` outcome (this encoding has no `#TRACE`).
Equal counts do not prove that the same assertions passed on each side; they do show that no module is rejected by build 98 or by build 112.
**A later change of text only (2026-12-04), verified on another machine.**
The descriptions (`@desc`) of the three flat-amount questions and of the further-damage question now say what they answer where the facts contradict each other or an agreement departs from the Code (section 12).
Nothing else in any `.l4` file changed: four lines differ, each only in the text of its `@export` description.
Those four sentences were first checked by a probe through the seats (22 assertions on builds 98 and 112, all satisfied, with one deliberately wrong assertion added afterwards to show that the probe is evaluated; the probe is not part of the row).
`check.sh` was then run on another machine with build 112 as "your l4", once against the newest `main` build of that day (1.6.113 (main, 96cbcca, 2026-12-03)) and once against build 98 (`L4_MAIN_BUILD=98`): 11 modules, 563 satisfied, 7 failed on the declared lines, 0 refused, every module "same", exit status 0.
The development build on this machine was reinstalled on 2026-12-04, so the development-build runs above, of 2026-12-02, stand for the code of the `.l4` files and were not repeated.

On 2026-12-05 the integration run on the merged tree, which holds the bytes of this row as deposited, ran `check.sh` twice with one saved copy of the development build (sha256 `730474515ef363f14524baab6b2715f85200e62cd8b3d46878409f6e8e7c51d3`), against main 1.6.113 and against 1.6.98: 11 modules, 563 satisfied, 7 failed (the declared ones), 0 refused, every module the same on main, exit status 0 both times.
That run also printed `printf: write error: Broken pipe` lines from the `produced_output` function of `check.sh`, which closes its pipe early; they change no count, and they are left out below.

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.113 (main, 96cbcca, 2026-12-03)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent.l4                           7       179       7        0         7 |      7       179       7        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vz-cases-seat.l4                               0       158       0        0         0 |      0       158       0        0  same
vz-law-verzug.l4                               0         0       0        0         0 |      0         0       0        0  same
vz-law-zins.l4                                 0         0       0        0         0 |      0         0       0        0  same
vz-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vz-seat-creditor.l4                            0         0       0        0         0 |      0         0       0        0  same
vz-seat-debtor.l4                              0         0       0        0         0 |      0         0       0        0  same
vz-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vz-tests.l4                                    0       226       0        0         0 |      0       226       0        0  same
TOTAL (11 modules)                             7       563       7        0           |      7       563       7        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent.l4                           7       179       7        0         7 |      7       179       7        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vz-cases-seat.l4                               0       158       0        0         0 |      0       158       0        0  same
vz-law-verzug.l4                               0         0       0        0         0 |      0         0       0        0  same
vz-law-zins.l4                                 0         0       0        0         0 |      0         0       0        0  same
vz-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vz-seat-creditor.l4                            0         0       0        0         0 |      0         0       0        0  same
vz-seat-debtor.l4                              0         0       0        0         0 |      0         0       0        0  same
vz-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vz-tests.l4                                    0       226       0        0         0 |      0       226       0        0  same
TOTAL (11 modules)                             7       563       7        0           |      7       563       7        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

**Other checks:**
- `python3 -I srcrefs.py check --strict` over the deposited sources and every law, nouns and facts module: 0 problems (every `-- src:` line is a verbatim line of the deposited file, every `@ref` is covered by the quotation above it).
- `register-validate.mjs fork-register registers/fork-register.json` with `L4_GO_SCHEMA_DIR` set to the schema directory of `legalese/l4-pipeline`: ok, 17 rules checked, 2 skipped (`cross-refs-resolve` and `peer-subjects-agree`, which need files this subject does not have).
- Every quotation in the register was compared with the deposited section text by a script: all found.
- The two copied modules match the blobs of the limitation row at commit c70407275 (section 13).
- A search of the added lines for the words the brief says the committed text must not contain returned nothing. The repository's own scan, which the brief says is defined by a "DO-NOT-NAME" entry under `docs/`, was looked for there, in the whole tree of the base commit and in its history, and no such definition was found; so that scan was not run, and the search above is the encoder's own.

**Not run:** a read of the encoding by a domain expert; any check against a German commentary or a court decision; the `#TRACE` comparison (none is needed here); `check.sh` on any main build between 98 and 112 other than those two.

## 8. What the tests found

Before each file ran to the end, a run stopped on an error in how it was written: records in a `LIST` need brackets (the tests), `JUST` was written before a `DATE` (the tests), and a type with spaces in its name needs backticks (the seats).
The first run of `vz-tests.l4` that went to the end, when it had 168 assertions, had no failing assertion, and the first run of `vz-cases-seat.l4`, when it had 125, had one, which is the first item below (the files now have 226 and 158).
That means the tests found no defect in the code by failing; it is weaker evidence than a failure would be.
What did turn up, in order:
- **A wrong expected value, mine, found by the first run, and then a worse problem in the case.** One case in `vz-cases-seat.l4` (Case H) had a due day of 10 January, an invoice of 10 January and a calendar day of 16 March for performance; its comment said that the thirty-day rule gives 10 February, "which is earlier", and its expected value said 19 March. The code returned 10 February. The expected value contradicted its own comment, so it was a slip in writing the value down; it was corrected to 10 February, which is what the earliest-route model gives. The independent review then found the real fault: the facts contradict each other (a claim that is payable on 16 March cannot be demanded on 10 January), and the case asserted that the thirty-day rule can put the debtor in default five weeks before an agreed day of payment. The case is re-posed on a due day of 16 March (default from 19 March, the calendar route against 16 April for the thirty days), the old facts now answer NOTHING (fork F21), and the code has the guard. This is the one expected value changed after a run, and its replacement was worked out from the German text and the guard, not from the output.
- **A wrong hand figure, mine, found by the worksheet before any run.** The 14.5 percent case was first written as 83,014 cents; the worksheet gave 83,027 (1,000,000 x 0.145 x 209 / 365 = 83,027.4), and the expected value was corrected then, not after a run.
- **A test of the harness.** One expected value was changed on purpose (65,945 to 65,946); the run counted one failure, and the file was restored.
- **A type slip in the generator of the tests:** the day a base rate took effect and the last day of a half-year answer a `DATE`, and the first version of the tests wrote `JUST` before them; `l4` refused it at once.
- **Two silent defects in the code, found by a second reading before the report, that no assertion had reached.** (1) An excuse given the wrong way round (first day 31 August, last day 1 August): the start of default ignored it, but the split of the interest around it overlapped and counted the days between twice. The first fix ignored such a stretch; the independent review pointed out that this answers confidently from a fact the person stated, so the rule since the second round is that such facts leave default open (`the facts leave default open`, fork F21; what a day or a payment on or before the due day then answers was settled in the third and fourth rounds, below), with tests and cases whose expected values were rewritten from that rule before the run. (2) The flat amount and the claim for further damage were asked as "is the debtor in default on the day", which is false inside a later excused stretch although default had begun, so the flat amount already earned came out 0 on such a day; they are now asked as "has default begun on or before the day", with tests, and the choice is fork F20.
- **The language.** Three facts found while writing, each now in the code or here:
  `ROUND` in this build and in main build 98 rounds half to even (`ROUND 0.5` is 0, `ROUND 1.5` and `ROUND 2.5` are both 2), so the encoding rounds with `FLOOR (x PLUS 1/2)` and asserts it (F13);
  `daydate` already defines `the day after`, so a helper of that name is ambiguous and the encoding calls its own `the day that follows`;
  `NUMBER` arithmetic is exact (`(1 DIVIDED BY 3) TIMES 3` equals 1), which is why every sum is an exact fraction until the one rounding.
- **What the text turned out to say that the brief's summary did not.** § 286(5) sends an agreement that departs from subsections (1) to (3) to § 271a (not deposited); § 288(6) has a fourth sentence that takes consumers out; § 247(1) does print a figure (3,62 Prozent, in italics, with a Fußnote that sends the reader to the Bundesanzeiger for the current value); no rate was fetched, so whether 3,62 is the current value is not known here; § 288(2) and § 288(5) use different tests for who is a consumer (F12).

- **The second round, from the independent review (section 9).** A surviving mutation: sentence 2 of § 286(3) took the later of the due day and the day of receipt of the counter-performance, but no test had the counter-performance before the due day, so replacing the later day by the counter-performance alone left every assertion green. Now sentence 2 follows the same three readings as sentence 1 (fork F1), and tests have goods received on 1 February 2024 with the claim due on 15 February: 19 March from the later day and from the due day, 5 March from the day of receipt alone; run against the mutant, three assertions fail. The same round added the facts guard (F21), forks F21 to F25, an assertion that "in default on 1 March 2024" is true on both fact patterns of scenario 2 (B2), and `@ref` lines on five rule-bearing functions that had none.
- **How each test value was derived.** The dates are from the calendar and §§ 187, 188 and 193 as the copied module counts them (the weekday of each last day is in the comment of the test); the sums are from the worksheet kept outside the row (by pieces of a half-year; the actual-day sums also day by day); § 288(6) from the six kinds and the four sentences; the rest from the sentence of the Code the comment above the assertion cites. In the second round the values were written before the run from these sources: 19 March and 5 March from the review's worked example (checked against the calendar: 15 February 2024 + 30 days is Saturday 16 March, moved to Monday 18 March; 1 February + 30 days is Saturday 2 March, moved to Monday 4 March); the due day and the end of a time fixed after an event (B8b) from the thirty days (31 March is Easter Sunday, moved to Monday 1 April, which is Easter Monday but a working day here because no holiday is stated, so default from 2 April; 30 April + 30 days is 30 May, and the event route gives 1 May); NOTHING for the contradictory facts from the guard's own rule. No value was edited to agree with an output.

- **The third round, from the independent delta review (section 9).** The review found that the guard of the second round covered § 286(2) no. 1 and not no. 2, though both speak of a time for performance; it showed that the ground for accepting a time fixed after an event ("due at the event, with time to pay") fits "payable by 16 March" equally, so the guard now covers both: where a time fixed after an event ends after the due day and a reminder, the calendar, a refusal, special reasons or the thirty days put default on or before its last day, the answer is NOTHING (fork F21); a time that ends on or before the due day, or that no other route cuts short, is accepted as before. One expected value changed: `vz-tests.l4` line 1207 (line 1156 in the third round's file; B8b: delivery and invoice on 1 March 2024, payable 60 days after delivery, the due day given as 1 March), from 2 April 2024 to NOTHING. Its derivation: the thirty-day rule gives 31 March 2024 (Easter Sunday), moved to Monday 1 April, so default from 2 April; the time fixed ends on 30 April (2 March is day 1, 30 April is day 60); 2 April is inside it, and the time ends after the due day of 1 March; so the facts contradict each other and the day is NOTHING. The unchanged tests were run against the new code before any test was written, and that line was the only one that failed in `vz-tests.l4`; `vz-cases-seat.l4` had no failure and `tests-independent.l4` failed on the same seven lines as before, so the guard moves nothing else. The new assertions were derived from the text and the calendar before their first run: the event route alone (1 May), a reminder on 10 March, 30 April and 1 May, a refusal on 15 April, special reasons, a calendar day on the due day, and the due day given as the end of the time (30 April) with and without a reminder on it, each by the same reading of the thirty days, the calendar (2024: 1 March is a Friday, 30 April a Tuesday, 15 and 20 March a Friday and a Wednesday) and § 193; and 20 March and 21 March for a calendar day before and on the due day (F26). Two changes follow from the review that are not guards: for a day before the due day the facts that contradict each other now answer JUST FALSE (no route puts default before the claim is due, so no reading differs), and the same question stays NOTHING from the due day on; and, in the first version of this round, the interest figure and the other questions that need the day default begins stayed NOTHING under contradictory facts, although the flat amount asked of a day before the due day already answered 0; the fourth round changed the interest for a payment on or before the due day (below).
- **The fourth round, from the independent review of the third round (section 9).** No existing expected value changed: every assertion line of the third round (213 in `vz-tests.l4`, 152 in `vz-cases-seat.l4`) is in the files unchanged, and all are satisfied in the runs of section 7. New assertions, each derived from the text before its first run: (1) *Interest under contradictory facts.* No reading puts default before the due day (§ 286(1) counts a reminder only "nach dem Eintritt der Fälligkeit"; every route's day is raised to the due day) and the day of payment bears no interest (F7), so a payment on or before the due day bears nothing on any reading: JUST 0 for the calendar-day case (due 1 March, calendar 16 March; paid 29 February and 1 March), the time-after-an-event case (B8b; paid 29 February and 1 March) and the excuse given the wrong way round (due 15 May; paid 14 and 15 May); a payment one day after the due day has no answer (2 March; 16 May), because default may have begun on the due day; an agreement that departs from the Code stays NOTHING (14 May), because it may have put default earlier. The same through both seats in Case H2 (10,000.00 euros: JUST 0 on 29 February and on 1 March, NOTHING on 25 April). (2) *Known over-blocks* of the guard, recorded as assertions so that a later change is seen: a refusal and a reminder on 30 April, and an excuse from 1 April to 5 May, answer NOTHING where both live readings of F21 agree (30 April and 6 May). (3) *A contradiction that depends on F1*: delivery and invoice, the invoice reaching the debtor on 20 April inside a 60-day time from 1 March: 1 May under the taken reading (thirty days from 20 April end on 20 May, so 21 May; the event route gives 1 May, the earlier) and NOTHING with the thirty days counted from the due day (31 March is a Sunday, moved to Monday 1 April, so 2 April, inside the time). The F26 reason was rewritten (not "never in time") and its NOTHING reading (noAnswer) given its best case; F21 now says why the asymmetric guard is principled (both live readings give 1 May with nothing else, and 10 March against 1 May with a reminder) and lists the known over-blocks; the seat descriptions and the comment in `vz-law-verzug.l4` name all five routes that fire the guard (a reminder, the calendar, a refusal, special reasons, the thirty days); and the counts of combinations asserted in section 10 are corrected (six of nine, three by hand). Three mutants of the new interest rule, each a one-line change to a scratch copy of `vz-law-zins.l4` and run on `vz-tests.l4` alone, are all caught: the payment-day test made strict (3 assertions fail), the carve-out for an agreement removed (1), and the payment-day test widened by one day (2).
- **Nine mutants of the new guard, run on `vz-tests.l4` alone, all caught.** Each was a one-line change to a scratch copy of `vz-law-verzug.l4`: the boundary `other AT MOST lastInTime` made strict (1 failure, B8b reminder on 30 April); the due-day boundary `lastInTime AT MOST due` made strict (1, the due day given as the end of the time); each of the five other routes (reminder, calendar, refusal, special reasons, thirty days) dropped from the list in turn (2, 1, 1, 1 and 5 failures); the day-before-the-due-day answer widened from `LESS THAN` to `AT MOST` (2); and the carve-out for an agreement that departs removed (1). The unmutated file ran at 213 satisfied before them. The failing lines are in the scratch outputs, which are not part of the row.
- **The spread in section 10, corrected twice.** The first version said 31.29 euros; the second said "up to 57.26 euros" for two conventions; 57.26 is the spread of the day the base rate is read on alone (F8, actual days over 365: 687.12 against 629.86). Of the nine combinations of day count (F6) and that day (F8) the largest is 687.12 euros (actual days, the rate of the first day) and the smallest 626.39 euros (thirty days to a month over 360, the rate of the day of payment: 1,000,000 x 0.11 x 205 / 360 = 62,638.9 cents, asserted in F1), a spread of 60.73 euros; of the other seven, four are asserted in F1 (65,945, 65,772, 65,583 and 62,986 cents) and three are by hand in the worksheet (68,533, 62,822 and 68,333 cents).

## 9. Independent testing

**The test author.**
A second agent that had read the brief and the deposited texts, and not this encoding, froze a list of 157 scenarios and 12 alternative readings worked out from the statute (sha256 `7ad949f234490f755620875f78d52b4c326ecf3f16939adeb121ee090a92a078`) before it opened any module, and then wrote `tests-independent.l4`: 186 assertions, each tagged with its scenario and with how far the text decides it ([A] the text, [B] the text with §§ 187, 188 and 193, [C] open, the face-value reading taken, [O] no answer in the text).
On the encoding of each of the four rounds: **179 satisfied, 7 failed, 0 refused**, on both builds.
The whole-case scenarios W1 to W4 (a business debt, a consumer with and without the notice, a damages claim) agree with the encoding to the cent, among them interest of 192.19, 125.34 and 24.66 euros.
**What it found.**
The 7 red assertions are all of one shape: the author expected a closed negative (JUST FALSE or 0) and the encoding answers NOTHING, or the author mapped the question differently.
They come back to the open design question of `docs/design-question-false-or-nothing.md` (status OPEN, not ruled), and none was edited to agree with the encoding.
Each is declared in `check.sh` (the expected number for the module is 7), in `encoding.json` (`expected_red`) and in the register with the best case for the author's reading:

| assertion | question and what the author expected | what the encoding answers | fork |
| --- | --- | --- | --- |
| I4 | the flat amount of a damages claim in default: JUST 0 | NOTHING | F25 |
| W4c | the same, in the whole-case scenario of the damages claim: JUST 0 | NOTHING | F25 |
| J12 | does § 288(6) make an advance exclusion of interest ineffective, for a claim that is not a payment claim for goods or services: JUST FALSE | NOTHING | F25 |
| F11b | the interest amount of a debt that is not for money: JUST 0 | NOTHING | F25 |
| J3 | an exclusion of interest agreed after default, not in advance: sentence 1 does not make it ineffective: JUST FALSE | NOTHING | F22 |
| E2 | not in default: does the debtor answer for every negligence: JUST FALSE | NOTHING | F15 |
| E5 | not in default: does he answer for accident as to the performance: JUST FALSE | NOTHING | F15 |

E2 and E5 are declared with the reason "tester mapping error": the author's own account is that its frozen rows asked "does § 287 raise the standard", which is not the question the seats ask ("does the debtor answer for negligence on that day"); fork F15 still gives the best case for a closed negative before default.
**What I changed because of it.** Nothing in the encoding: the seven are disagreements about what a failed condition answers, and the encoding keeps NOTHING for a scope limit and for a period the text names (forks F15, F22, F25), with the best case for the closed negative in each fork.
**What I did not change, and why.** The question is open and not ruled; changing the seven answers to match would settle it by editing the test, which the brief forbids; and a reviewer or the repository's convention may choose either answer.
**Scenarios of the frozen list that could not be written** against this encoding's own inputs (listed at the end of `tests-independent.l4`), each with whether the gap is deliberate:
- A10-default (the default questions take no day of payment, so "in default on 10 March: no" cannot be asked): a gap, listed in section 12.
- A11 (two reminders, the first before the due day) and A12 (two reminders, both after it): deliberate; the seat takes one reminder day. A reminder before the due day counts for nothing (`a day that is not before the due day`), so in A11 the caller leaves it out and gives the second, and in A12 the earlier of the two decides, so the caller gives that one; each answer is then the one the author expected, and what cannot be written is only the pair in one call.
- G3 (actual days over 360): a gap, cheap to add as a fourth count; not added.
- G24 (an exact half cent): deliberate; the exact fraction is internal and the rounding is fork F13.
- H7 (the amount of further damage, §§ 249 and following): deliberate, out of scope.
- I3 (a consumer creditor against a business debtor, asked of the flat amount): deliberate; § 288(5) looks only at the debtor (F12), so the call is the same as for a business creditor, and the rate question does take the creditor's status.
- I11 (damage that is not costs of legal enforcement, credited against the flat amount): deliberate; § 288(5) sentence 3 credits only damage "in Kosten der Rechtsverfolgung begründet".
- J14 (an agreement excluding damage other than the costs of legal enforcement): deliberate; § 288(6) does not name it, so it is not among the six kinds.
- K8 ("is this a change date"): a gap of no weight; `the day the base rate that applies on a day took effect` answers it.
- K9 (the reference operation, the latest before the first calendar day of the half-year): deliberate; the rate of the European Central Bank is not encoded (the § 247(1) sentence 3 row of section 4).

**The reviewer.**
A reviewer who had written neither the encoding nor the tests read the first round's head with the deposited texts, ran both builds and 18 mutations, and found: the two builds reproduce section 7 exactly, every money figure of section 10 is asserted and matches hand calculation, coverage and the copied modules are right, and 17 of 18 mutations are caught.
Its findings and what became of them:
1. A wrong figure in section 10 (31.29 euros for the spread between the readings; on the section's own figures it is at least 57.26, 687.12 less 629.86): corrected.
2. Case H contradicted itself (due day 10 January, calendar day 16 March): re-posed, guard added, fork F21.
3. The two silent defects of the first round were real; ignoring an inverted excuse was itself a silent failure: now NOTHING (F21). F20 stands.
4. Forks missing: the reach of "im Voraus" (F22), the refusal day (F23), an excuse during default given § 287 (F24): registered.
5. F15 leaned on one limb of the guide's convention and called it a ruling: reworded, with the other limb as the best case, and "the guide's convention" in place of "ruling".
6. A surviving mutation in sentence 2 of § 286(3): a test and the switch of F1.
7. Section 10 claimed things about trees with no tool tried, and one assertion nowhere asserted: reworded; the assertion added (B2).
8. `@ref` missing on five rule-bearing functions: added.
9. § 286(5) marked encoded though the code only answers NOTHING: now inert.
Not checked by the reviewer: the debtor seat's `@desc` texts line by line, the source texts against the live site, § 34 BGBEG, commentary or case law.

**The delta reviewer.**
A second reviewer read the changes of the second round (the commits after the tester's), with the deposited texts, and ran both builds on another machine.
It found that `check.sh` reproduces section 7 on both builds (11 modules, 500 satisfied, 7 failed), that the 7 red lines are exactly the declared ones, that B6 agrees with hand calculation (19, 19, 5 and 17 March), that the mutation of sentence 2 fails three assertions, that findings 2 to 9 of the first review were fixed, and that F22 to F25 are fair.
Its findings and what became of them:
1. The guard covered § 286(2) no. 1 and not no. 2, though both say "Zeit für die Leistung ... bestimmt" (a reminder on 10 March against a 60-day time gave default on 10 March; a payment on 25 April, inside the time, gave 756 cents of interest and a flat amount of 4,000): the guard now covers both, with a boundary at the last day of the time (fork F21; tests B8b); the encoder's earlier reading (default from 2 April) is registered as a live alternative with its best case. A strict guard (any time ending after the due day) is not taken: it would also call the cases the independent author's frozen tests assert (lines 1134 and 1136) a contradiction.
2. A calendar day or the end of a time before the due day gave default on the due day, while the calendar day equal to the due day gave the day after, unregistered: registered as fork F26, with the answer unchanged and the other two readings as alternatives; tests B15.
3. The spread in section 10 was "57.26 euros" for two conventions, which is the spread of one of them: corrected (section 8).
4. Section 8 said the independent pass was still lacking: deleted.
5. Stale comments in `vz-law-verzug.l4` and `vz-law-zins.l4` that still said the inverted excuse is ignored and did not list the facts that contradict each other: corrected.
6. Contradictory facts answered NOTHING to "in default on 5 January", a day before either due day: a day before the due day is now JUST FALSE, whatever the contradiction, unless an agreement departs from the Code; tests B16 and Case H2.
7. Nits: § 271(2) was stated without "im Zweifel" and without saying it is not deposited (the comment now says it is recalled and not deposited); the "while" variant of F15 belongs to the summary paragraph of `docs/ENCODING-GUIDE.md`, not to the periods entry (corrected in F15); "moved to Monday 1 April" is Easter Monday and a working day only because the list of holidays is empty (said so); the register said the twin question answers for both sentences with no seat assertion to show it (Case H2 now asks sentence 2 through it); `check.sh` checked the count of expected failures and not which lines (it now checks the lines).

**The reviewer of the third round.**
A third reviewer read the commit of the third round, ran both builds on another machine, and probed the guard over 26 fact patterns (40 evaluations).
It found that `check.sh` reproduces section 7 on both builds (11 modules, 544 satisfied, 7 failed), that the guard answers NOTHING exactly where a time after an event ends after the due day and another route's own day is on or before its last day, that the one changed expected value (B8b: 2 April to NOTHING) is hand-checked (day 60 after 1 March is Tuesday 30 April; 31 March moved to Monday 1 April; default 2 April, inside the time), that the mutants are caught, that the line check of `check.sh` works, and that the earlier findings are fixed.
Its findings and what became of them:
1. NOTES said the interest and the flat amount stay NOTHING under contradictory facts, but the flat amount for a day before the due day was already 0, and the interest for a payment before the due day is 0 on every reading: the interest is now JUST 0 for a payment on or before the due day (agreement aside), with hand-derived tests; the text is corrected.
2. The reason of F26, "the debtor was never in time", was unsupported (the claim was not demandable before the due day, and F2 puts default on the day after the last day for performance): rewritten to say that default needs a claim that is due, how F2 enters (only for a time still running on the due day), and the other two readings with their best cases (theDayAfterTheDueDay, and noAnswer, which the reviewer notes is F21(a) read both ways). The reading taken is kept; not ruled.
3. The guard over-blocks where both live readings agree (an excuse from 1 April to 5 May; a refusal or a reminder on 30 April): recorded in F21 as known over-blocks and asserted, not widened or narrowed.
4. A contradiction that depends on the reading of F1 (invoice on 20 April): said in F21 and asserted.
5. The seat descriptions and a comment omitted special reasons and the calendar as routes that fire the guard: added.
6. Counts of combinations asserted in section 10 (six of nine, not "six by hand"), and the dates of F21 and F26: corrected.
The reviewer also notes that the extension of the guard to a time after an event is the encoder's choice and that the German gives 2 April or 1 May by reading: both are in the register.

## 10. WHAT L4 SHOWS HERE THAT A TREE CANNOT

The comparison is with a decision tree of Boolean criteria whose nodes come out true, false or undefined (the format RUML 1.0.0 of Rulemapping, as the brief describes it; I have not read its specification and ran no tool on it).
A tree of the default asks "was there a reminder?", "is the debtor a consumer?", "did the invoice carry the warning?", "is it an Entgeltforderung?" and ends in "in default", "not in default" or "undefined".
The encoding gives that verdict too (`the debtor is in default on`).
What the verdict leaves out is what the person asks next: since which day, at what rate on each day, how much money.
The published format, as described, has nodes that are true, false or undefined; it does not give a place for a date that comes out of other dates, or for a sum that depends on which half-year each day fell in.
That is a statement about nodes of that kind and not a test of any tool.
Every figure below is asserted in `vz-tests.l4` or `vz-cases-seat.l4`, except those marked "by hand".

**Scenario 1: an invoice, a due date, a payment (wall provisions § 286(3), § 288(1), (2), (5); Case A, tests B1, E and F).**
Facts: a payment claim of 10,000.00 euros between two businesses; the invoice reached the debtor on 15 May 2024, the day the claim fell due; no reminder; the debtor paid on 10 January 2025.
The base rates are those the scenario states, not published ones: 3 percent from 1 January 2024, 2.5 from 1 July 2024, 2 from 1 January 2025.

| date | what happens | provision |
| --- | --- | --- |
| Wednesday 15 May 2024 | the invoice reaches the debtor and the claim falls due; the thirty days are counted from this day, which is not counted | § 286(3) sentence 1, § 187(1) |
| Friday 14 June 2024 | day 30, the last day to pay in time; a working day, so no shift | § 286(3), § 188(1), § 193 |
| Saturday 15 June 2024 | the first day of default; rate 3 + 9 = 12 percent; the creditor has a flat amount of 40 euros | § 286(3), § 288(1) and (2), § 288(5) |
| Monday 1 July 2024 | the base rate changes to 2.5: the rate is 11.5 percent | § 247(1) sentence 2 |
| Wednesday 1 January 2025 | the base rate changes to 2: the rate is 11 percent | § 247(1) sentence 2 |
| Thursday 9 January 2025 | the last day that bears interest | § 288(1) |
| Friday 10 January 2025 | the payment reaches the creditor: 16 + 184 + 9 = 209 days of default | § 288(1) |

- Interest on the actual days over 365: 1,000,000 cents x (0.12 x 16 + 0.115 x 184 + 0.11 x 9) / 365 = 65,945.2 cents, so 659.45 euros.
- Counted by calendar year (2024 has 366 days): 63,060.1 + 2,712.3 = 65,772.4 cents, so 657.72 euros.
- Counted as thirty days to a month over 360 (16, 180 and 9 days): 65,583.3 cents, so 655.83 euros.
- With the base rate of the first day of default (3 percent) throughout: 687.12 euros; with that of the day of payment (2 percent): 629.86 euros (F8).
- Paid one day later, on 11 January: 662.47 euros, which is what counting the day of payment gives (F7).
- With the flat amount of 40 euros the creditor's claim beyond the debt is 699.45 euros on the first count (by hand: 659.45 + 40).
Two tree outcomes for these facts are the same, "in default" from 15 June, and the money differs by 57.26 euros between two readings of the day the base rate is read on alone (F8: 687.12 against 629.86 euros, actual days over 365), and by 60.73 euros over the nine combinations of that day and the count of the days of a year (F6): 687.12 euros at most (actual days, the rate of the first day) and 626.39 euros at least (thirty days to a month, the rate of the day of payment; asserted in F1); of the other seven, four are asserted in F1 (65,945, 65,772, 65,583 and 62,986 cents) and three are by hand in the worksheet (68,533, 62,822 and 68,333 cents).
The first day of default (15 June 2024, a Saturday) comes out of a date the debtor never sees: the last day of a period of days that starts the day after an event; the same arithmetic gives 3 April 2024 and not 1 April for an invoice of 1 March 2024, because day 30 is Easter Sunday and Monday is a holiday (scenario 3).

**Scenario 2: the same invoice, one more fact (B2, Case H).**
A debtor with the same invoice of 10 January 2024 would fall into default on 10 February 2024 (9 February + 1) by the thirty-day rule alone.
If a reminder reaches him on 20 January, day 10, default begins on 20 January: 21 days earlier (by hand: 10 February - 20 January).
"Is the debtor in default on 1 March 2024?" is true on both fact patterns (asserted in B2); the day default began, and so the interest, is not the same.
A reminder before the due day, on 5 January, changes nothing: default begins on 10 February.
And "spätestens" is why: the thirty days are a backstop and the earliest route wins, so the answer is the earliest of up to six dates; the published format, as described, gives no place for a minimum over dates.

**Scenario 3: day 30 is Easter Sunday (B3, Case C; fork F3).**
Due and invoiced on 1 March 2024: day 30 is Sunday 31 March; Monday 1 April is a holiday the scenario states; the next working day is Tuesday 2 April; default begins Wednesday 3 April 2024.
Without the shift of § 193 it begins on 1 April.
With the invoice reaching the debtor on 10 March instead, the thirty days run from 10 March and end on Tuesday 9 April: default from 10 April; from the due day alone, 3 April (F1).

**Scenario 4: who the debtor and the creditor are (D, G, Case A and Case D).**
The rate and the flat amount follow who is a consumer, and the three consumer tests of § 288 are not one: § 288(2) asks whether a consumer takes part in the transaction, § 288(5) whether the debtor is one, and § 288(6) sentence 4 whether the claim is against one.
- Business creditor and business debtor, base rate 3 percent on 15 June 2024: 12 percent and 40 euros.
- Consumer debtor: 8 percent, no flat amount; and no default by the thirty-day rule at all unless the invoice carried the warning (Case D: with the warning, default from 13 February 2024; without it, no day).
- Consumer creditor against a business debtor: 8 percent (five points, a consumer takes part) and 40 euros (the debtor is no consumer): the same debt has a five-point rate and a flat amount (F12).

**Scenario 5: performance withheld for a reason the debtor is not responsible for (B11, Case B).**
In scenario 1, with performance withheld from 1 to 31 August 2024 for such a reason, the debtor is not in default on 15 August and is again on 1 September; the interest runs for 16 + 31 + 122 + 9 days and is 561.78 euros against 659.45; counted as thirty days to a month, exactly 560.00 euros.
A node "was there an excuse?" is true or false; the published format, as described, gives no place for the days it removes from a period that also crosses two rate changes.

## 11. Open questions for a German-law expert

1. F3: does § 193 move the last day of the thirty days of § 286(3), and the day the calendar fixes under § 286(2) no. 1, off a Saturday, Sunday or holiday?
2. F2: does default begin on the day after the thirtieth day, or on the thirtieth day ("spätestens 30 Tage nach", sentence 2)?
3. F6: how are the days of "das Jahr" counted in § 288(1): actual days over 365, by calendar year, or thirty days to a month over 360? Is any of them the settled practice?
4. F1: from which day do the thirty days run: the later of the due day and receipt of the invoice, the due day, or receipt?
5. F12: does "an dem ein Verbraucher nicht beteiligt ist" in § 288(2) look at both sides of the transaction, as this encoding reads it, or only at the debtor?
6. F10: is the flat amount of § 288(5) owed once for each instalment in default, or once for the claim?
7. F18: is a payment made on the day the debtor transfers it, or on the day it reaches the creditor, for the thirty days and for the interest?
8. F9: after an excuse under § 286(4) ends, does default resume at once on the earlier reminder or invoice, or does it need a new one?
9. F4 and F5: does a reminder on the due day itself count, and does default begin on the day it reaches the debtor?
10. F7: do the first day of default and the day of payment bear interest?
11. F8: is the base rate read on each day of default, on the first day, or on the day of payment?
12. F11: does a higher rate from another legal ground replace the default rate, as read here?
13. § 286(2) no. 2: is the time the person gives always "angemessen", or must a court say so; and what counts as an uncertain day of receipt in § 286(3) sentence 2?
14. § 286(5) and § 271a, and § 34 BGBEG: which text governs a debt that arose before the present wording, and what does § 271a(1) to (5) do to an agreement that departs from the thirty days?
15. F21 to F26: what the encoding answers where the facts contradict each other, including a time fixed after an event that another route cuts short (F21), when default begins where the day the calendar fixes is before the due day (F26), whether "im Voraus" reaches sentences 2 and 3 of § 288(6) (F22), the day of a refusal (F23), whether an excuse can begin during default given § 287 (F24), and whether a claim outside the kind a subsection names answers NOTHING or a closed no (F25, with the open design question of `docs/design-question-false-or-nothing.md`).
16. Interest on interest (§ 289) and interest from the day an action is brought (§ 291) are not encoded: do they change any answer this encoding gives for a debt in default?

## 12. What was not done, and what was not checked

- No domain expert has read the encoding; the independent test pass and the independent review of section 9 were by agents, and 7 assertions of the test pass are red by design.
- No reading of any German commentary, case law or other source beyond the four deposited sections and, through the copied module, §§ 187 to 193 of the limitation row; the forks are the encoder's readings of the text alone.
- Transitional law (§ 34 BGBEG) is not read; the encoding applies today's text to every date.
- § 271a, §§ 13 and 14, § 271, § 276 and the Directive are not deposited; each is an input or a NOTHING (section 4).
- One debt and one payment: no part payments, no schedule of instalments with each instalment's own due day, no interest on a debt that is paid in parts.
- The other readings of F2, F4, F5, F7 (the first day not counting), F9, F11, F12 and F20 are hand calculations or have no figure, not runs: the code has no switch for them.
- `the debtor is in default on` and the flat-amount question take no day of payment, so they answer for days after payment too; a caller who asks about a later day gets "in default" and a flat amount, and the interest functions are the ones that take the payment day.
- The eleven scenarios of the independent author that could not be written are listed with their reasons in section 9.
- Under contradictory facts the questions that need the day default begins answer NOTHING: the interest figure for a payment after the due day, and the flat amount on a day from the due day on, because they depend on the day default begins, which is what the facts leave open. The interest for a payment on or before the due day is JUST 0 (no reading puts default before the claim is due, and the day of payment bears no interest), and the flat amount and "in default on a day" for a day before the due day are 0 and no (F21); the claim for further damage has no answer on any day under contradictory facts, since a day on which default has not begun gets no answer to that question and not a no; an agreement that departs from the Code leaves every answer NOTHING (F19).
- 30/360 is one version of that count (the 31st counts as the 30th on both ends, February is not treated specially); other versions are not run.
- The public holidays of a place and year are an input; none is built in, and nothing checks that the list is complete.
- The base rates are the scenario's own figures; no published rate is asserted anywhere, and the encoding cannot say whether a rate the person gives is the published one.
- The texts are the site's reading versions on 2026-11-30 and may change with the next amending law.
- The test generator and the worksheet are kept outside the row; the assertions are committed, the worksheet is not.

## 13. Copied modules

Two modules are copied from another row of this subject, byte for byte, because this encoding counts periods of days.
The source folder is `subjects/de/bgb-1896/encodings/legalese-sonnet-5.5/` (the limitation row, §§ 187 to 218), at commit c70407275af17f838626c7147b4dd49d82693b45; each copy was checked against the blob at that commit with `git show` and `shasum -a 256`.

| module | sha256 | why |
| --- | --- | --- |
| `vj-law-fristen.l4` | `9b8a24433c7318153df723f3bbef0f612e51365614606cf2025cd7fb802b5044` | §§ 187 to 193: the last day of a period of days, weeks and months, the rest-day rule |
| `vj-nouns.l4` | `bcaac4cce0b5929a11a9a74cbe6e0f248a29d5644bb12ad9b5f26232b17f21ab` | the nouns `vj-law-fristen.l4` imports |

The brief names `vj-law-period.l4` as the period module to copy.
That module holds §§ 194 to 202 (the lengths and starts of limitation periods) and imports the two above; nothing in this encoding reads it, and the counting of the thirty days is in `vj-law-fristen.l4`, so `vj-law-period.l4` was not copied.
The names this encoding uses are different from every name in the two copies (the nouns of the copy are `Claim`, `Negotiation`, `Events`, `Start of a period` and others, and none is used or redefined here).
The module `daydate` of the shipped library already has a `the day after`, which is why `vz-law-verzug.l4` calls its helper `the day that follows`.
The copied modules are not edited; if one needs a fix it is fixed in the limitation row first.
`check.sh`, `fetch-main-l4.sh` and `srcrefs.py` are copied from the limitation row as well: `fetch-main-l4.sh` and `srcrefs.py` are byte for byte the same; `check.sh` differs in its table of expected failures, which is reset to zero here (this row has no expected failure).

## 14. Files

| file | what it is |
| --- | --- |
| `vz-*.l4` | the eight modules of section 3 |
| `tests-independent.l4` | the independent author's assertions, not edited by the encoder (section 9) |
| `vj-law-fristen.l4`, `vj-nouns.l4` | the two copied modules of section 13 |
| `check.sh`, `fetch-main-l4.sh`, `srcrefs.py` | copied from the limitation row; `check.sh` runs every module on two builds, `srcrefs.py` checks the quotation lines |
| `encoding.json` | status `draft`, the `not_reviewed` note, the checks and the counts |
| `registers/fork-register.json` | the fork register of section 5 |
| `SOURCE-LICENSE.md` | the terms of the sources this row added |
| `../../registers/source-bundle/` | the four sections this row added (`bgb-247`, `bgb-286`, `bgb-287`, `bgb-288`, each with a `.meta.json`), beside the limitation row's files |

