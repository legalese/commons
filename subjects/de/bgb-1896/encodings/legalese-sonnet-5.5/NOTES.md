# NOTES: BGB limitation (§§ 187 to 218), encoding `legalese-sonnet-5.5`

**Status, read on 2026-11-29: draft.**
One Sonnet 5.5 agent worked alone from a brief, on 2026-11-29.
No domain expert has read this encoding against the text.
The tests in `vj-tests.l4` and `vj-cases-seat.l4` have expected values written by the encoder from the text and the calendar, before each run.
A separate test author, who had read only the brief and the deposited statute texts, then wrote 509 assertions with expected answers fixed before it opened any module of this encoding (section 9); 33 of them fail, by design, and are declared expected failures in `check.sh` and `encoding.json`.
Every reading marked "taken by Claude 2026-11-29" below is the encoder's, and none is a legal ruling.
A fresh reviewer, who had written neither the encoding nor the tests, read this file against the deposited sources and the code on 2026-11-29; each of its findings was checked again against the deposited text, and those that held were fixed in later commits.
The file `encoding.json` says the same in its `not_reviewed` field.

## 1. Scope, seats and target

**Scope.**
Sections 187 to 193 of the Bürgerliches Gesetzbuch (how periods and dates are counted) as support, and sections 194 to 218 (limitation: the subject, the length of the period, its start, agreements about it, suspension, delayed expiry, a new start, and the effect of limitation), as printed on gesetze-im-internet.de and read on 2026-11-29.
The aim is to give the facts about one claim and get back the day on which it is time-barred, which events moved that day and by how many days, and what the debtor may do on a given day.
**Seats.**
Two, both a person to whom the law is applied: the creditor (`vj-seat-creditor.l4`, 18 questions) and the debtor (`vj-seat-debtor.l4`, 9 questions); 9 of these 27 are twins that answer on another reading of the text (below).
Neither a court nor an official has a seat; a court appears only as what it means for the person in the seat (a final decision is a date the person gives).
**Target.**
The main compiler, build 98 or later; `check.sh` runs every module on two builds and compares the counts (section 7).
**One uncertainty that every suspension answer carries.**
The Code does not say whether the day on which a suspension begins, and the day on which it ends, are days on which the period is suspended (fork F2).
This encoding counts both: negotiations from 1 March to 31 March 2023 suspend 31 days.
A test author who read the text alone counted end day minus first day, 30 days, which is § 187(1) applied to the suspension; on that reading every date that depends on a suspension (negotiations, a legal step with its six months, an agreement under § 205, force majeure, a family relationship) is one day earlier.
So every answer that rests on a suspension may be one day later than the other reading gives for each separate suspended span (two negotiations may differ by two days), and a caller who relies on the exact last day of such a claim should ask both questions.
The twin questions, which end "if the day an event begins a suspension runs", give the other reading; one exception is built into both: a step taken on the last day of the period itself saves the claim.
The arithmetic, what it does and does not decide, and the 25 independent assertions that the twin reproduces are in the F2 entry of section 5; the default is a reading of the text and not a consequence of it.
**The three readings to rule on first.**
A German-law reader should rule on three places before any other.
Fork F2: which days of a suspension are subtracted; it moves every date that rests on a suspension by a day for each separate suspended span, and the twin questions give the other count.
Fork F10: what applies to an agreement of more than thirty years (§ 202(2)); the encoding gives no answer, the independent author read it as cut back to thirty years, and the twin question gives that date.
Fork F13: whether `section 214(1) lets the debtor refuse performance on` answers "no" or gives no answer on a day before the time-bar; the encoding gives no answer.
The first changes the date by a day, the second and the third decide whether the encoding answers at all; the rest of the register is in section 5.
**Prefix and slug.**
The module prefix is `vj` (Verjährung).
The slug `bgb-1896` is the encoder's choice: it carries the year of the Code's Ausfertigung (the site gives 1896-08-18).
The deposited text is the site's reading version of 2026-11-29, not the wording of the Neufassung of 2 January 2002, which `bgb-stand.txt` gives as the date the whole Code was last republished: § 204(1) no. 3 cites a Regulation of 12 December 2006 and no. 10a the Unternehmensstabilisierungs- und -restrukturierungsgesetz (`bgb-204.txt`, lines 6 and 18).
The deposited material does not say when §§ 194 to 218 took their present structure, so the slug is the encoder's choice and someone else might file the same subject under another year; that is open question 16 in section 11.

## 2. Sources

One file per section in `registers/source-bundle/`: `bgb-187.txt` to `bgb-218.txt` with a `.meta.json` each, and `bgb-stand.txt`, the site's metadata for the Code.
Each section file was taken from the site's per-norm page, converted to one line per paragraph or list item, and compared with the text of the same section in the XML the site offers for the whole Code; the comparison found no difference (the check is recorded in each `.meta.json`, field `verified_how`).
The site's Stand line, deposited in `bgb-stand.txt`: "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226".
The per-norm pages carry no Stand line of their own, so what the encoding reads is the site's reading version on 2026-11-29, not the Reichsgesetzblatt or the Bundesgesetzblatt.
The terms of use were read on 2026-11-29 and are in `SOURCE-LICENSE.md`; § 5(1) UrhG puts statutes outside copyright.
Nothing but the section pages, the site's XML for the Code, `robots.txt`, the contents page, the imprint and § 5 UrhG was fetched; no commentary, no case law and no other site was read.
The German is the only authoritative language; every English phrase in the modules is a gloss.

## 3. How the encoding is built

| module | what it holds | assertions |
| --- | --- | --- |
| `vj-nouns.l4` | the nouns: the kinds of claim, the claim record, agreements, negotiations, legal steps, events, day ranges, the switches used to show how far a group of rules moved the date | 0 |
| `vj-law-fristen.l4` | §§ 187 to 193: the first day counted, the last day of a period of days, weeks or months, half years, quarters and half months, extensions, periods that need not run on end, the beginning, middle and end of a month, rest days, the day a year of life is completed | 0 |
| `vj-law-period.l4` | §§ 194 to 202: which claims are subject to limitation, the length of the main period by kind of claim, its start, the maximum periods of § 199, and agreements about the period | 0 |
| `vj-law-stops.l4` | §§ 203 to 213: the days that do not count, the delays of expiry, the new start, the walk over the calendar that finds the last day, and the figures for how far each group of rules moved it | 0 |
| `vj-law-effects.l4` | §§ 214 to 218: the debtor's right to refuse, what cannot be got back, set-off, secured claims, ancillary claims, rescission | 0 |
| `vj-seat-facts.l4` | builds the law layer's records from plain facts, so that the two seats cannot disagree about the law | 0 |
| `vj-seat-creditor.l4` | the creditor's 18 questions, each `@export` with an `@desc` on every input; 7 of them answer on another reading of the text (forks F2, F6b, F10) | 0 |
| `vj-seat-debtor.l4` | the debtor's 9 questions, the same; 2 of them answer on the other counting of a suspension | 0 |
| `vj-tests.l4` | tests of the law layer, with the hand calculation in the comment above each group | 231 |
| `vj-cases-seat.l4` | mirror cases asked through both seats, and the twin questions | 82 |
| `tests-independent.l4` | the separate test author's 509 assertions (section 9); 33 fail by design | 476 satisfied, 33 failed (expected) |
| `tests-independent-other-readings.l4` | the author's assertions that differ from the encoding on forks F2 and F10, and the others of the same scenarios, copied with the name of the function changed to the twin that reads the text the author's way (in five F10 assertions the agreement argument is wrapped as well) | 158 |

The law is split along the statute's own structure; the seats call it and restate nothing.
**Three mechanisms, kept apart.**
A suspension (Hemmung, §§ 203 to 209) means the days do not count, and the period resumes where it stopped.
A delay of expiry (Ablaufhemmung, § 203 sentence 2, §§ 210 and 211) means the claim cannot expire before a stated day, and moves the date only if it would otherwise fall earlier.
A new start (Neubeginn, § 212) means the period begins again in full.
The three move the date by different amounts in different cases, so the encoding does not merge them (section 10, scenario 1).
**The computation.**
Several periods run against a claim at once: the main period, and the maximum periods of § 199(2), (3), (3a) and (4) where the kind of claim has them; the claim is time-barred when the first of them ends.
Each period has a start (§§ 187, 199(1), 200, 201) and a length in months (§§ 195 to 197, 202), and its last day by the calendar (§ 188).
The days of every suspension are put in order of their first day, and a walk over them finds the day on which the days that count are used up, by day numbers and not by counting day by day; a day in two suspensions counts once.
A new start restarts a period only if it falls after the period began and no later than its last day as it then stands (fork F7).
The delays of expiry are applied last, as floors under the date.
The figures for "by how many days did this move the last day" are the last day with every rule applied, less the last day with that group of rules switched off (fork F12).
**Inputs the seats ask, and inputs they do not.**
Both seats take the same 28 plain facts in the same order, for every question that needs the whole timeline: 11 about the claim, 3 about an agreement on the period, 14 about what happened (one stretch of negotiations, up to two legal steps with their days and end days, up to two acknowledgements, one agreement that the debtor may refuse for the time being).
The seats do not ask for enforcement acts (§ 212(1) no. 2), force majeure (§ 206), family relationships (§ 207), injury to sexual self-determination (§ 208), lack of capacity or of a representative (§ 210), claims belonging to an estate (§ 211), alternative claims (§ 213) or ancillary claims (§ 217).
Those are in the law layer and are tested there (section 4 says which tests), and `vj-seat-facts.l4` fixes them to "none" with a comment at each place.
A caller who needs them uses the law layer's `the last day of the claim` with a `Claim`, an agreement and an `Events` record directly.
**Dates and numbers.**
Dates are `Date day month year`; the last day is the day at the end of which the claim is time-barred, and the claim is time-barred on a day exactly when that day is after it (§ 188(2): a period of years, months or weeks ends with the expiry of a day; § 188(1) says the same of a period of days).
A question the text does not answer returns `NOTHING` and is asserted: a claim whose period another provision sets, a date the encoding needs and was not given, a suspension with no end, a judgment claim with no date of the judgment, an agreement of more than 360 months.
A flat negative in the text (§ 214(2), § 216(2)) answers `JUST FALSE`; a grant whose gate has not been met answers `NOTHING`, with a fork line (F13).

## 4. Coverage table

Every section in scope has a row, with its disposition: **encoded**, **inert** (named, and its content is not needed), **out-of-scope** (outside §§ 187 to 218) or **deferred** (in scope and not built, with the reason); so does every footnote of a deposited section and the transitional law.
"Law" is the module and function; "tests" is the label of the group of assertions in `vj-tests.l4`; "seats" says whether either seat asks it.

| § | heading | disposition | law, and what it says | tests | seats |
| --- | --- | --- | --- | --- | --- |
| 187 | Fristbeginn (start of a period) | encoded | fristen: `the first day counted`; (2) sentence 2 `the day on which a year of life is completed` | A1, A2, A11 | through every date; the year of life through § 207 and § 208 (not asked) |
| 188 | Fristende (end of a period) | encoded | fristen: `the last day of a period of days`, `... of weeks`, `... of months` (clamping at the end of a month is subsection (3)) | A1 to A5 | through every date |
| 189 | Berechnung einzelner Fristen (half year, quarter, half month) | encoded | fristen: `the number of months in a half year` and the others | A6 | no rule of §§ 194 to 218 calls it (grep of the law and seat modules, 2026-11-29) |
| 190 | Fristverlängerung (extension of a period) | encoded | fristen: `the start of an extension` | A7 | no rule of §§ 194 to 218 calls it |
| 191 | Berechnung von Zeiträumen (periods that need not run on end) | encoded | fristen: `the days in months that need not run on end`, `... in years ...` | A8 | no rule of §§ 194 to 218 calls it |
| 192 | Anfang, Mitte, Ende des Monats (beginning, middle, end of a month) | encoded | fristen: `the day meant by` | A9 | no rule of §§ 194 to 218 calls it |
| 193 | Sonn- und Feiertag; Sonnabend (Sunday, holiday, Saturday) | encoded | fristen: `is a working day`, `the day that counts under section 193`; not applied to the end of a limitation period (fork F1) | A10, B1 | not asked |
| 194 | Gegenstand der Verjährung (subject of limitation) | encoded | period: `the claim is subject to limitation` (subsection (2) nos. 1 and 2 are the two inputs) | E1 | creditor, 1 question |
| 195 | Regelmäßige Verjährungsfrist (regular period) | encoded | period: `the length of the main period in months by statute` | B1 to B8 | both |
| 196 | Verjährungsfrist bei Rechten an einem Grundstück (rights in land) | encoded | period: the kind `a claim to transfer or encumber land or a right in land, or to the counter-performance` | C1 | both |
| 197 | Dreißigjährige Verjährungsfrist (thirty-year period) | encoded | period: kinds for nos. 1 to 6; subsection (2) in `thirty years, or the regular period for future recurring benefits` | C2 to C5 | both |
| 198 | Verjährung bei Rechtsnachfolge (succession in possession) | encoded | period: `the day to count from against the possessor` | the § 198 block after A11 (two assertions) | not asked: the person gives the day to count from |
| 199 | Beginn der regelmäßigen Verjährungsfrist und Verjährungshöchstfristen (start of the regular period, maximum periods) | encoded | period: `the start of the regular period`, `the day the creditor knew or should have known`, `the maximum periods by statute` | B1 to B8, D1 to D3 | both |
| 200 | Beginn anderer Verjährungsfristen (start of other periods) | encoded | period: `the start of a period that is not the regular one` | C1, C2 | both |
| 201 | Beginn der Verjährungsfrist von festgestellten Ansprüchen (start of periods for established claims) | encoded | period: `the start of a period for a claim that has been established`, `the start of a period for the costs of enforcement` (the day of the enforceable cost decision, when given, fork F8) | C4, C5; T06 of the independent tests | both |
| 202 | Unzulässigkeit von Vereinbarungen über die Verjährung (agreements about limitation) | encoded | period: `the length of the main period in months under an agreement`, `a maximum period under any agreement` | F1 to F7 | both (the agreement inputs) |
| 203 | Hemmung der Verjährung bei Verhandlungen (suspension during negotiations; delay of expiry) | encoded | stops: `the days suspended by negotiations`, `the day numbers before which negotiations keep the claim from expiring` | G1 to G5 | both |
| 204 | Hemmung der Verjährung durch Rechtsverfolgung (suspension by legal steps) | encoded | stops: `the days suspended by legal steps` (subsection (1) nos. 1 to 14 as the 16 kinds of step, subsection (2) in full; nos. 4 and 14 by the day the suspension began, and the requirements of nos. 4(b), 6a, 9, 12 and 13 through the condition of the step, fork F16) | H1 to H9, H5b | both (two steps) |
| 205 | Hemmung der Verjährung bei Leistungsverweigerungsrecht (agreement that the debtor may refuse for the time being) | encoded | stops: `the days suspended by an agreement that the debtor may refuse for the time being` | J1 | both (one agreement) |
| 206 | Hemmung der Verjährung bei höherer Gewalt (force majeure in the last six months) | encoded | stops: `the days suspended by force majeure inside the window` | J2, J3 | not asked |
| 207 | Hemmung der Verjährung aus familiären und ähnlichen Gründen (family and similar relationships) | encoded | stops: `the days suspended by a family relationship` (seven relationships) | J4 | not asked |
| 208 | Hemmung der Verjährung bei Ansprüchen wegen Verletzung der sexuellen Selbstbestimmung (injury to sexual self-determination) | encoded | stops: `the days suspended under section 208, if it applies` | J5 | not asked |
| 209 | Wirkung der Hemmung (effect of a suspension) | encoded | stops: the walk `the day number on which the needed days that count are used up` | G, H, J | through every date |
| 210 | Ablaufhemmung bei nicht voll Geschäftsfähigen (delay of expiry for persons without full capacity) | encoded | stops: `the floor under section 210` | J6 | not asked |
| 211 | Ablaufhemmung in Nachlassfällen (delay of expiry in estates) | encoded | stops: `the floor under section 211` | J7 | not asked |
| 212 | Neubeginn der Verjährung (new start) | encoded | stops: `the days the period starts again`, `the period after the new starts` (acknowledgement, enforcement acts) | I1 to I7 | acknowledgements only: both; enforcement acts not asked |
| 213 | Hemmung, Ablaufhemmung und erneuter Beginn der Verjährung bei anderen Ansprüchen (alternative claims) | encoded | stops: `the events that count for the claim` | J8 | not asked |
| 214 | Wirkung der Verjährung (effect of limitation) | encoded | effects: `section 214(1) lets the debtor refuse performance on`, `the debtor can get back what he gave to satisfy the claim, acknowledge it or secure it on` | K1, K2 | both |
| 215 | Aufrechnung und Zurückbehaltungsrecht nach Eintritt der Verjährung (set-off and retention) | encoded | effects: `section 215 still allows set-off or refusal with the claim` | K3 | debtor |
| 216 | Wirkung der Verjährung bei gesicherten Ansprüchen (secured claims) | encoded | effects: `the creditor can still seek satisfaction from the burdened thing`, `the debtor can demand the right back because the claim is time-barred`, `the seller can still rescind the contract` | K4 | creditor (subsection (1) and (2) sentence 2) |
| 217 | Verjährung von Nebenleistungen (ancillary claims) | encoded | effects: `the ancillary claim is time-barred with the main claim` | K5 | not asked |
| 218 | Unwirksamkeit des Rücktritts (rescission) | encoded | effects: `section 218(1) makes the rescission ineffective`, `the debtor can get back what he performed in carrying out the rescission` | K6 | debtor (subsection (1)) |
| 204(1) nos. 9, 12, 13; 204(3) | the requirements these items attach (an order served within one month, an action brought within three months), and the application of §§ 206, 210, 211 to the windows of nos. 9, 12 and 13; § 204(3) also names no. 6a, but the deposited no. 6a (`bgb-204.txt`, line 13) has no period or window, only the registration of the claim, so there is nothing in the deposited text to apply them to there | deferred | `Legal step`'s `the item's own condition is met`: the person states whether the requirement was met; the same condition carries the consent of no. 4(b) and the registration of no. 6a | H5 | both |
| 197(1) no. 2 | the cross-references to §§ 2018, 2130 and 2362 | inert | named in the kind; their content is not needed | C2 | both |
| 218(1) sentence 2 | the cross-references to § 275(1) to (3), § 439(4) and § 635(3) | out-of-scope | the encoding tests the claim as it would stand; whether the debtor need not perform under those sections is not asked | K6 | debtor |
| § 207(1): relationships not listed | a grandparent, a sibling or any relationship the section does not list (independent scenario H10) | inert | no constructor and no suspension: the text gives these none, and a caller gives no family stretch | H10 of the independent tests (the author could not write it: no input for a grandparent) | not asked |
| § 214(1): the claim still exists | whether the creditor can still enforce the claim when the debtor does not invoke the time-bar (independent scenario B06, second half) | out-of-scope | §§ 187 to 218 give the debtor a right to refuse and say nothing of extinction or of enforcement; no input says the claim still exists, and no question asks it; the answer "may refuse: yes" is what the encoding offers | K1 | not asked |
| periods set elsewhere | the periods other statutes and other parts of the Code set (§ 197(1) is "soweit nicht ein anderes bestimmt ist") | out-of-scope | the kind `a claim whose period another provision sets` answers `NOTHING` | E2 | both |
| § 187, footnote (`bgb-187.txt`, lines 4 and 5) | the site's footnote "Zur Anwendung vgl. § 31 Abs. 5 KVBG" | out-of-scope | it points to another statute's application of § 187; that statute is not in the deposit and was not read, and nothing in §§ 187 to 218 needs it | none | not asked |
| § 188, footnote (`bgb-188.txt`, lines 5 and 6) | the site's footnote "Zur Anwendung vgl. § 31 Abs. 5 KVBG" | out-of-scope | the same footnote as for § 187; not read, and not needed | none | not asked |
| § 204, footnotes (`bgb-204.txt`, lines 25 and 26) | the site's footnotes "Zur Anwendung vgl. Art. 65 § 204a BGBEG" and, for subsection (2) sentence 1, "Zur Anwendung vgl. § 204a Abs. 3 Satz 1" | out-of-scope | they name two provisions of other texts (Art. 65 § 204a BGBEG and § 204a(3) sentence 1) that are not in the deposit and were not read; what they provide is not known here and is not encoded | none | not asked |
| transitional law | which text of §§ 187 to 218 governs a claim that arose, or a step that was taken, before the present text | out-of-scope | the encoding applies today's text to every date; tests have arising days before 2002 (`vj-tests.l4` C2: 5 September 1990, D3: 1 March 1990, D1: 20 November 1996, E1 and E2: 1 January 1990; `tests-independent.l4` M01 and M02: 10 June 1995, M09: 1 March 1990) and days of the act before 2002 (`vj-tests.l4` C3: 1 October 1998, D1: 10 October 1995, D2b: 1 May 1990; `tests-independent.l4` M05 and M06: 1 June 1990), so for such a claim the answer is the answer under today's text only; rules on which text governs an older claim, if there are any, are not in the deposit, and the two provisions named in the § 204 footnote were not read; an agreement under § 202 can also fail under other law than the sections encoded | C2, C3, D1, D2b, D3, E1, E2 | both |

**Counts by disposition:** encoded 32, inert 2, out-of-scope 7, deferred 1 (42 rows).
The one deferred row is deferred because counting those windows needs the day each application was dealt with and the day the action was brought, which no seat asks and the brief (not deposited with the encoding) did not ask for; the stated fact carries the requirement meanwhile (fork F16).
**What the labels of the steps drop or merge.**
The sixteen kinds of step (`Legal step kind`) keep the labels of the first draft, because `tests-independent.l4` names them and its assertions are not edited; a comment at each declaration in `vj-nouns.l4` says what the label leaves out.
No. 1 leaves out the action for an enforcement judgment (Vollstreckungsurteil); the kind covers it.
No. 4 merges its two alternatives, (a) a state or state-recognised body and (b) another body when the proceedings are conducted by agreement with the other side; the consent of (b) is stated through the condition of the step.
No. 6 is labelled "a notice of a third party's claim in a lawsuit", which is wrong: the text is the service of a notice of the pending lawsuit on a third party (Zustellung der Streitverkündung).
No. 6a is labelled "a claim registered for model proceedings", which puts the condition where the event is: the event is the public announcement of the referral order (öffentliche Bekanntmachung des Vorlagebeschlusses), and the condition is that the claim is registered.
No. 10 leaves out the shipping-law distribution proceedings (Schifffahrtsrechtliches Verteilungsverfahren); the kind covers them.
"Encoded" for §§ 206, 207, 208, 210, 211, 213 and 217 means the law layer and its tests, not an answer a seat gives (the seats column says so).

## 5. Fork register

The register is `registers/fork-register.json` (28 entries, validated against the `fork-register` schema, section 7); this section is generated from it, so the two cannot differ.
Every taken reading below is **taken by Claude 2026-11-29, no domain expert has reviewed it**.
"Hand calculation, not run" (or "date arithmetic, not run in L4") marks a figure for another reading that the code has no switch for, so no test runs it; where a twin function runs the reading, the entry names the test.
The code comments cite F6 for the maximum periods as a group (F6a to F6e here) and F9 for § 202(1).
Each heading is the question the fork settles, one plain line; it is the first note of the entry in the register (the schema has no title field), and `Where` names the definition the fork sits at.

### F1: Is the last day of a limitation period moved off a Sunday or holiday?

Provisions: BGB § 193; BGB § 188(2).
Where: `vj-law-fristen.l4`, `the day that counts under section 193`.
The text: "Ist an einem bestimmten Tage oder innerhalb einer Frist eine Willenserklärung abzugeben oder eine Leistung zu bewirken und fällt der bestimmte Tag oder der letzte Tag der Frist auf einen Sonntag, einen am Erklärungs- oder Leistungsort staatlich anerkannten allgemeinen Feiertag oder einen Sonnabend, so tritt an die Stelle eines solchen Tages der nächste Werktag."

- **noShift** (taken): The last day of a limitation period is not a day on which a declaration is to be made or a performance rendered, so § 193 does not move it: a period that ends on a Sunday ends that Sunday.
- **shiftToWorkingDay** (live): The last day of the limitation period is "der letzte Tag der Frist" and moves to the next working day when it falls on a Sunday, a public holiday or a Saturday.

Taken: **noShift**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The text names a declaration to be made or a performance to be rendered on or within a period; the end of a limitation period is neither. The function that would shift it is in the law layer (`the day that counts under section 193`, with the holidays as an input) and is tested; the timeline does not call it. A domain expert should say whether courts apply § 193 to the end of a limitation period.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 B1 (the claim of 2020 ends on Sunday 31 December 2023; the code does not shift it).
Note: Hand calculation, not run: the code has no switch for this reading. Under shiftToWorkingDay the day would be Tuesday 2 January 2024: 1 January 2024 is a public holiday (A10 in the same file).

### F2: Are both end days of a suspension suspended days?

Provisions: BGB § 203 sentence 1; BGB § 204(2) sentence 1; BGB § 205; BGB § 209.
Where: `vj-law-stops.l4`, `the days from a day to a day that may be missing`.
The text: "Der Zeitraum, während dessen die Verjährung gehemmt ist, wird in die Verjährungsfrist nicht eingerechnet."

- **bothEndsCount** (taken): The suspended days run from the day the event happens (the day negotiations began, the day of the step, the day an agreement began) to the day it ends (the day one side refused, the end of the six months, the day the agreement ended), both included.
- **endDayDoesNotCount** (live): The day the suspension ends is not suspended: "bis" excludes it, and the period runs again from that day. The last day is one day earlier than under bothEndsCount.
- **startDayDoesNotCount** (live): The day the suspension begins still runs as an ordinary day of the period (§ 187(1) applied to the suspension: the day of the event is not counted), and every later day of the suspension, up to and including its last day, is suspended: end day minus first day. This is the reading an independent reader of the text alone took. The encoding offers it as the twin functions and questions ending "under the other counting" and "if the day an event begins a suspension runs". One exception: a step taken on the last day of the period itself still saves the claim, because an action served on that day is in time and the day would otherwise complete the period while the suspension is already in force.

Taken: **bothEndsCount**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The Code does not say whether the first and the last day of a suspension are suspended. Arithmetic: negotiations from 1 March to 31 March 2023 suspend 31 days if both ends count (31 December 2024 + 31 days = 31 January 2025) and 30 if the day they began runs (30 January 2025). What the last-day case shows, and what it does not: an action served on the last day of the period, 31 December 2024, is in time, because a period of years ends with the expiry of the day that corresponds to the day of the event (§ 188(2)). If the day of the event ran as an ordinary day and nothing else were said, that day would complete the period while the suspension was already in force, and the claim would be time-barred from 1 January 2025 although the action had been brought. That proves only that the end-minus-first-day count needs an exception for a step on the last day, which the twin makes (test H9); it does not decide between the counts, because with that exception both give 1 July 2025 (tests H8 and H9). The default rests on a reading, not on a consequence: the Code counts whole days (§ 188), a day on which a suspension begins is not a day on which the period has wholly run, so the default counts that day, and the day the suspension ends, as suspended. A German-law reader should rule between the two counts. An independent reader counted end day minus first day; its 25 assertions that differ from the default for this reason are all satisfied on the twin (tests-independent-other-readings.l4), and each of them fails on the default in tests-independent.l4, where they are declared expected failures. A 26th failing assertion, N06, and the near-side assertions of F04, follow another convention and are fork F2b. Every answer that depends on a suspension carries a one-day uncertainty for each separate suspended span: two negotiations differ by two days (independent N05 and C04).
Divergence: observable; status: resolved.
Witness: vj-tests.l4 G1 (negotiations 1 to 31 March 2023: 31 suspended days, both ends counted) and H8 (an action on the last day of the period saves the claim).
Witness: vj-tests.l4 J-twin 1 to J-twin 7 (the other counting: 30 January 2025 for G1, 10 December 2025 for H1, 26 July 2025 for H2).
Witness: tests-independent-other-readings.l4 (25 of the independent reader's assertions that fail on the default, N01, N05, C01 to C04, C08, C10 to C25, C27 and the seat assertion Q03, all satisfied on the twin, and the near-side assertions of F01, F02, F04, C05 and N08).
Note: Under endDayDoesNotCount (not implemented) the same negotiations would suspend 30 days as well; hand calculation, not run: the code has no switch for it.
Note: Independent testing (NOTES.md section 9): 25 of the 39 failures of the committed file of the independent tests belong to this fork, and the twin reproduces all 25; N06, which neither counting reproduces, is fork F2b.

### F2b: Is the first day of a period that begins inside a suspension suspended?

Provisions: BGB § 209; BGB § 187(2); BGB § 206.
Where: `vj-law-stops.l4`, `the days from a day to a day that may be missing`.
The text: "Der Zeitraum, während dessen die Verjährung gehemmt ist, wird in die Verjährungsfrist nicht eingerechnet."

- **wholeOverlapIsSuspended** (taken): A suspension already in force when the period (or the window of § 206) begins suspends every day of the period from its first day to the end of the suspension. The first day of the period is a suspended day: no event of the suspension happens on it, so the day-of-the-event question of fork F2 does not arise there, and both countings of F2 give the same days.
- **firstDayOfThePeriodRuns** (live): The suspended days are counted as end day minus first day from the first day of the period (or of the window), as if the beginning of the period were the event that began the suspension: the first day of the period runs as an ordinary day. This is the count of the independent reader in N06 and F04 (its convention K6).

Taken: **wholeOverlapIsSuspended**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Where a suspension is already in force when the period begins, every day from the first day of the period to the end of the suspension is a day during which the period is suspended (§ 209), and the first day of the period belongs to the period whole (§ 187(2): a period that begins with the start of a day counts that day). The reasoning for the other counting in F2 concerns the day on which an event begins a suspension, and the day the period begins is not that day. So the count is the same on both countings of F2: 1 January to 10 February 2025 is 41 days. The independent reader counted 40 (N06) and, in F04, a last day one day earlier than either counting gives; neither counting of this encoding reproduces them, and there is no twin for this reading.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 J-twin 2c (arose and learned 1 March 2024, negotiations 10 December 2024 to 10 February 2025: 41 days of the period suspended, last day 10 February 2028, on either counting of F2).
Witness: tests-independent.l4 N06 (the author's last day 9 February 2028; a declared expected failure).
Witness: the independent F04 (a hindrance that begins before the window of the last six months and ends inside it, 1 May to 1 August 2026: the author's last day 31 January 2027, the encoding's 1 February 2027; the author asserted the near side only, and its assertions pass).
Note: Hand calculation, not run: under firstDayOfThePeriodRuns the facts of J-twin 2c would end on 9 February 2028, 40 days after 31 December 2027, the independent reader's N06; the code has no switch for it.

### F3: Are the six months after an action ends suspended days, or only a floor?

Provisions: BGB § 204(2) sentence 1; BGB § 203 sentence 2; BGB § 209.
Where: `vj-law-stops.l4`, `the days suspended by legal steps`.
The text: "Die Hemmung nach Absatz 1 endet sechs Monate nach der rechtskräftigen Entscheidung oder anderweitigen Beendigung des eingeleiteten Verfahrens."

- **sixMonthsAreSuspension** (taken): The suspension itself ends six months after the final decision: the six months are suspended days (§ 209), and the days of the period that were left when the action was brought run after them.
- **sixMonthsAreFloor** (rejected): The suspension ends with the decision and the claim cannot expire before six months after it (a delay of expiry, as in § 203 sentence 2). (rejected: The text says the Hemmung ("Die Hemmung ... endet") ends six months after the decision. A delay of expiry is worded as in § 203 sentence 2, "Die Verjährung tritt frühestens ... ein", which § 204(2) is not.)

Taken: **sixMonthsAreSuspension**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The words are those of a Hemmung ending, and § 209 says what a Hemmung does. The two readings differ by the smaller of the days of the period left when the action is brought and the six months, so they differ in every case where any day is left: by the whole six months where much is left (H1: action 2 May 2023, decision 10 October 2023, 11 December 2025 on the reading taken and 11 June 2025 on the floor reading, 183 days apart) and by the days left where little is left (H2: 12 days, 27 July 2025 against 15 July 2025). The tests set both cases.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 H2 (action brought 20 December 2024, final decision 15 January 2025: 27 July 2025).
Note: Under sixMonthsAreFloor the claim would expire on 15 July 2025: the suspension would run 20 December 2024 to 15 January 2025 (27 days), the 12 remaining days would end on 27 January 2025, and the floor of six months after the decision is 15 July 2025. The comment on H2 says the same (hand calculation, not run).
Note: The brief asked for this place to be checked: what section 204 says about the end of the suspension (six months after the end of the proceedings).

### F4: Is the last-six-months window counted with other suspensions, or on the calendar?

Provisions: BGB § 206.
Where: `vj-law-stops.l4`, `the first day of the last six months of the period`.
The text: "Die Verjährung ist gehemmt, solange der Gläubiger innerhalb der letzten sechs Monate der Verjährungsfrist durch höhere Gewalt an der Rechtsverfolgung gehindert ist."

- **lastSixMonthsOfRunningPeriod** (taken): The last six months are the last six calendar months of the period as it runs, other suspensions counted: the window moves later when other days are suspended before it.
- **lastSixMonthsOfStatutoryPeriod** (live): The last six months are those of the period as the calendar fixes it (§ 188), whatever else suspends it.

Taken: **lastSixMonthsOfRunningPeriod**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: A suspended period does not run (§ 209); "die letzten sechs Monate" of the time that has to run are the last six months of the running time. The window is counted in running days from the first day of the period, so a suspension before the window moves it.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 J3 (negotiations of 31 days move the window; a hindrance 1 to 31 July 2024 then has no effect, one 1 to 31 August 2024 adds 31 days).
Note: Hand calculation, not run: the code has no switch for this reading. Under lastSixMonthsOfStatutoryPeriod the window of that claim would begin 1 July 2024 whatever the negotiations did, so the July hindrance would count as well: 31 December 2024 + 31 + 31 days = 3 March 2025 (J1 counts 62 days to 3 March 2025).

### F5: Do three months of delayed expiry follow negotiations held after the period expired?

Provisions: BGB § 203 sentence 2.
Where: `vj-law-stops.l4`, `the day numbers before which negotiations keep the claim from expiring`.
The text: "Die Verjährung tritt frühestens drei Monate nach dem Ende der Hemmung ein."

- **onlyNegotiationsInTheRunningPeriod** (taken): The three months follow only a suspension that took place: negotiations that began no later than the day the period would otherwise expire, and that were still going on on or after the first day of the period.
- **everyNegotiation** (live): Any negotiations, whenever they took place, hold the claim for three months after they end, even negotiations that began after the claim was time-barred.

Taken: **onlyNegotiationsInTheRunningPeriod**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The sentence presupposes a Hemmung; negotiations after the last day suspend nothing, so there is no Ende der Hemmung to add three months to, and under everyNegotiation negotiations would bring a time-barred claim back.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 G4 (negotiations 15 to 20 January 2025, after the last day 31 December 2024: the last day stays).
Note: Hand calculation, not run: the code has no switch for this reading. Under everyNegotiation the claim would not be time-barred before 20 April 2025, three months after the refusal on 20 January 2025.

### F6a: Does the ten-year maximum of § 199(4) reach claims with their own periods?

Provisions: BGB § 199(4); BGB § 197(1); BGB § 196.
Where: `vj-law-period.l4`, `the maximum periods by statute`.
The text: "Andere Ansprüche als die nach den Absätzen 2 bis 3a verjähren ohne Rücksicht auf die Kenntnis oder grob fahrlässige Unkenntnis in zehn Jahren von ihrer Entstehung an."

- **tenYearsForTheRegularPeriodOnly** (taken): The ten-year limit of subsection (4) is a limit on the regular period (the section is headed "Beginn der regelmäßigen Verjährungsfrist und Verjährungshöchstfristen" and its subsection (1) is about the regular period). It reaches the ordinary claim and the claims § 197(2) puts under the regular period, and not the claims of §§ 196 and 197(1), which keep the periods those sections set. Subsections (2), (3) and (3a) apply to the kinds of claim they name.
- **tenYearsForEveryOtherClaim** (rejected): Subsection (4) says "Andere Ansprüche als die nach den Absätzen 2 bis 3a": every other claim has the ten-year limit, including the claims of §§ 196 and 197(1). (rejected: Read literally it cuts every 30-year claim of § 197(1) to ten years and leaves § 197(1) without work to do; § 196 already says ten years.)

Taken: **tenYearsForTheRegularPeriodOnly**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Rejecting the literal reading is what keeps § 197 meaningful. The encoding applies the ten-year limit of § 199(4) to the ordinary claim and, for a claim under § 197(1) nos. 3 to 5 for recurring benefits that fall due in future, to the claim on which § 197(2) puts the regular period (taken: the regular period carries its limit with it). The kinds of claim that subsections (2), (3) and (3a) name have the limits those subsections give (F6b to F6d), and for intentional injury that includes subsection (2), which this encoding applies although § 197(1) no. 1 sets the period (F6b).
Divergence: observable; status: resolved.
Witness: vj-tests.l4 C4 (a claim established by a final judgment: 30 years from the judgment, 20 June 2052).
Note: Hand calculation, not run: under tenYearsForEveryOtherClaim the judgment claim of C4 would end ten years from its arising on 3 January 2018, on 3 January 2028.
Note: C5 (recurring benefits under a judgment) takes the regular period of 3 years with the limit of section 199(4); in C5 that limit, 1 December 2032, is later than the end of the regular period, so the test does not tell the two readings apart for those claims.
Note: The brief asked for the treatment of section 199(3) and its interaction with (1) and (3a) to be checked: F6a to F6e.
Note: The code comments in vj-law-period.l4 and vj-tests.l4 cite "fork F6" for the maximum periods as a group: F6a to F6e here.

### F6b: Does the 30-year maximum from the act also limit intentional injury claims?

Provisions: BGB § 199(2); BGB § 197(1) no. 1.
Where: `vj-law-period.l4`, `the maximum periods by statute`.
The text: "Schadensersatzansprüche, die auf der Verletzung des Lebens, des Körpers, der Gesundheit oder der Freiheit beruhen, verjähren ohne Rücksicht auf ihre Entstehung und die Kenntnis oder grob fahrlässige Unkenntnis in 30 Jahren von der Begehung der Handlung, der Pflichtverletzung oder dem sonstigen, den Schaden auslösenden Ereignis an."

- **bothThirtyYearsApply** (taken): Damages for intentional injury to life, body, health, freedom or sexual self-determination have the 30 years from the arising of § 197(1) no. 1 (start by § 200) and also the 30 years from the act of § 199(2), which has no exception for intent: the earlier ends the claim. Subsection (2) names life, body, health and freedom only, and the encoding applies it to the sexual self-determination branch too (see the note below). The two differ only where the harm arose after the act.
- **onlyThirtyYearsFromArising** (live): § 197(1) no. 1 sets the period "soweit nicht ein anderes bestimmt ist" and is the whole rule for intentional injury: § 199(2) does not apply to it.

Taken: **bothThirtyYearsApply**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Subsection (2) has no exception, and does not list sexual self-determination, which no. 1 does; the encoding applies both and says so. A claim where the act and the arising are the same day, the usual case, is the same under both readings.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 C3 (an act on 1 October 1998 and harm arising 1 October 2000: last day 1 October 2028; with act and harm on the same day, 1 October 2030).
Note: Under onlyThirtyYearsFromArising the first case (act 1 October 1998, harm 1 October 2000) would end on 1 October 2030, 30 years from the arising (hand calculation, not run on that case); the reading itself is run by the twin `the claim read with thirty years from the arising only` on another case: act 1 May 1990, arose 1 May 2000, 1 May 2030 (vj-tests.l4 D2b, vj-cases-seat.l4 case X4).
Note: An independent reader took onlyThirtyYearsFromArising (§ 197(1) no. 1 with § 200): act 1 May 1990, arose 1 May 2000: 1 May 2030; the encoding, which also applies § 199(2), gives 1 May 2020 (vj-tests.l4 D2b). The twin function `the claim read with thirty years from the arising only` and the seat question "... if intentional injury has thirty years from the arising only" give the reader's date (vj-cases-seat.l4 case X4).
Note: The independent tests H11 to H13 pass only because their facts give an act day equal to the arising day; the frozen facts had none, and the encoding gave no answer to ten of their assertions.
Note: Scope of subsection (2): the text names only life, body, health and freedom ("des Lebens, des Körpers, der Gesundheit oder der Freiheit"); sexual self-determination, which § 197(1) no. 1 names, is not in subsection (2). The encoding has one kind of claim for all five interests, so it applies the 30 years from the act to the sexual self-determination branch too (vj-law-period.l4, `the maximum periods by statute`); that is part of the reading bothThirtyYearsApply as taken, not a separate ruling. The alternative, not implemented: the act-based maximum reaches only the first four interests and a claim for injury to sexual self-determination has only § 197(1) no. 1 with § 200, thirty years from the arising, with no maximum and no day of the act needed (as under onlyThirtyYearsFromArising, but for that branch alone). It differs only where the harm arose after the act: act 1 May 1990, arose 1 May 2000 gives 1 May 2020 as encoded and 1 May 2030 on the alternative (hand calculation for that branch; the twin of this fork runs the same dates for the whole kind, vj-tests.l4 D2b). The independent tests H11 to H13 give the act day equal to the arising day and so do not tell the two apart.

### F6c: Does a claim based on an inheritance keep its regular period under § 199(3a)?

Provisions: BGB § 199(1); BGB § 199(3a); BGB § 199(4).
Where: `vj-law-period.l4`, `the maximum periods by statute`.
The text: "Ansprüche, die auf einem Erbfall beruhen oder deren Geltendmachung die Kenntnis einer Verfügung von Todes wegen voraussetzt, verjähren ohne Rücksicht auf die Kenntnis oder grob fahrlässige Unkenntnis in 30 Jahren von der Entstehung des Anspruchs an."

- **regularPeriodAndThirtyYearMaximum** (taken): A claim based on an inheritance has the regular three-year period from the end of the year of arising and knowledge (§ 199(1)), and § 199(3a) puts its outer limit at 30 years from the arising instead of the ten years of subsection (4). The claim is time-barred when the first of the two ends.
- **thirtyYearsOnly** (rejected): § 199(3a) is the period for these claims: 30 years from the arising, with no regular period. (rejected: "ohne Rücksicht auf die Kenntnis" says the 30 years run whatever the creditor knows; it does not say the regular period, which runs from knowledge, does not run.)

Taken: **regularPeriodAndThirtyYearMaximum**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The text of subsection (3a) is worded as the other maximum periods are, "ohne Rücksicht auf die Kenntnis", which are limits on the regular period, not replacements for it. The ordinary claim, with the ten years of (4), would be cut at 1 March 2000 on the tests' facts, an inheritance claim at 1 March 2020.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 D3 (arose 1 March 1990; learned of 4 April 2021: 1 March 2020; learned of 4 April 2010: 31 December 2013; an ordinary claim on the first facts: 1 March 2000).
Note: Hand calculation, not run: the code has no switch for this reading. Under thirtyYearsOnly the claim learned of in 2010 would end 1 March 2020, not 31 December 2013.
Note: The brief asked for the interaction of section 199(1) with section 199(3a) to be checked.

### F6d: What does the encoding answer where the day of the act is not given?

Provisions: BGB § 199(2); BGB § 199(3).
Where: `vj-law-period.l4`, `the facts the maximum periods need are given`.
The text: "Sonstige Schadensersatzansprüche verjähren 1. ohne Rücksicht auf die Kenntnis oder grob fahrlässige Unkenntnis in zehn Jahren von ihrer Entstehung an und 2. ohne Rücksicht auf ihre Entstehung und die Kenntnis oder grob fahrlässige Unkenntnis in 30 Jahren von der Begehung der Handlung, der Pflichtverletzung oder dem sonstigen, den Schaden auslösenden Ereignis an. Maßgeblich ist die früher endende Frist."

- **noAnswerWithoutTheDayOfTheAct** (taken): Damages claims whose maximum period runs from the act (section 199(2), and section 199(3) no. 2) need the day of the act; where it is not given, the encoding gives no answer (NOTHING).
- **leaveOutThatLimb** (live): Where the day of the act is not given, that maximum period is left out and the other periods decide.

Taken: **noAnswerWithoutTheDayOfTheAct**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: A missing day is a gap in the facts and the answer would err in the creditor's favour if the limb were left out: the claim could already be cut by it. The answer NOTHING says the encoding cannot tell; the person can supply the day.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 D2 (other damages, no day of the act: no answer).
Note: Hand calculation, not run: the code has no switch for this reading. Under leaveOutThatLimb the same facts (arose 2 February 2010, learned of 12 March 2012) would end on 31 December 2015, the end of the regular period; the ten-year maximum of 2 February 2020 is later.
Note: The brief asked for the treatment of section 199(3) to be checked: the two limbs and "Maßgeblich ist die früher endende Frist" are read as in vj-tests.l4 D1 and D2, the earliest of all the periods decides.
Note: For intentional injury the encoding gives no answer where the day of the act is missing (the independent reader's first run: 10 assertions of H11 to H13 gave NOTHING); the twin of F6b reads § 197(1) no. 1 with § 200 alone and needs no day of the act.

### F6e: Can one claim be of two kinds, such as damages resting on an inheritance?

Provisions: BGB § 199(3); BGB § 199(3a).
Where: `vj-nouns.l4`, `Kind of claim`.
The text: "Sonstige Schadensersatzansprüche verjähren 1. ohne Rücksicht auf die Kenntnis oder grob fahrlässige Unkenntnis in zehn Jahren von ihrer Entstehung an und 2. ohne Rücksicht auf ihre Entstehung und die Kenntnis oder grob fahrlässige Unkenntnis in 30 Jahren von der Begehung der Handlung, der Pflichtverletzung oder dem sonstigen, den Schaden auslösenden Ereignis an. Maßgeblich ist die früher endende Frist."

- **oneKindPerClaim** (taken): A claim is one of the twelve kinds; a claim that fits two (damages that rest on an inheritance, § 199(3) and (3a)) is entered as the kind the person judges closer, and the encoding does not combine them.
- **combineTheMaxima** (live): A damages claim based on an inheritance has all the maxima of both subsections, and the earliest ends it.

Taken: **oneKindPerClaim**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Subsection (4) excludes the claims "nach den Absätzen 2 bis 3a" from the ten years, which says the subsections are meant to be exclusive of each other, but the text does not say which prevails where two fit. The kind is an input the person states.
Divergence: unassessed; status: resolved.
Note: No test: the encoding has no combined kind; a claim is one of twelve kinds.

### F7: Does an acknowledgement after the last day start a new period?

Provisions: BGB § 212(1); BGB § 214.
Where: `vj-law-stops.l4`, `the period after the new starts`.
The text: "Die Verjährung beginnt erneut, wenn 1. der Schuldner dem Gläubiger gegenüber den Anspruch durch Abschlagszahlung, Zinszahlung, Sicherheitsleistung oder in anderer Weise anerkennt oder 2. eine gerichtliche oder behördliche Vollstreckungshandlung vorgenommen oder beantragt wird."

- **onlyWhileTheClaimIsInTime** (taken): An acknowledgement or an act of enforcement starts the period again only if it falls on a day after the period began and no later than the last day of the period as it then stands (suspensions and later-expiry rules counted). After the last day the claim is time-barred and nothing starts the period again.
- **alsoAfterTheLastDay** (live): An acknowledgement after the period has run out starts a new period, so the claim is no longer time-barred.

Taken: **onlyWhileTheClaimIsInTime**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Section 214(2) treats a "vertragsmäßiges Anerkenntnis" after the time-bar as one that cannot be got back, which presupposes the claim is still time-barred after it; and "beginnt erneut" presupposes a period that is running.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 I2 (acknowledgement on 1 March 2025, after the last day 31 December 2024: the last day stays).
Note: Hand calculation, not run: the code has no switch for this reading. Under alsoAfterTheLastDay a new period of 36 months would run from that day, to 1 March 2028.

### F7b: Does a new start also restart the maximum periods of § 199?

Provisions: BGB § 212(1); BGB § 199.
Where: `vj-law-stops.l4`, `the period after the new starts`.
The text: "Die Verjährung beginnt erneut, wenn 1. der Schuldner dem Gläubiger gegenüber den Anspruch durch Abschlagszahlung, Zinszahlung, Sicherheitsleistung oder in anderer Weise anerkennt oder 2. eine gerichtliche oder behördliche Vollstreckungshandlung vorgenommen oder beantragt wird."

- **restartReachesEveryPeriod** (taken): The new start applies to every period that runs against the claim, the maximum periods of § 199 included: each starts again from the day after the event, if it was still running that day.
- **restartOnlyTheMainPeriod** (live): The new start applies to the main period; the maximum periods keep their fixed starts (the arising, the act).

Taken: **restartReachesEveryPeriod**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Section 212 says "Die Verjährung" and does not limit it to one period; the maximum periods are Verjährungsfristen. Under the other reading the maximum periods would be as hard as they sound; the tests keep both outcomes visible.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 I5 (arose 15 March 2010, learned of 2 February 2019, acknowledgement 10 January 2020: 10 January 2023).
Witness: vj-tests.l4 I5b (acknowledgement 20 March 2020, after the maximum period ended on 15 March 2020: 15 March 2020).
Note: Hand calculation, not run: the code has no switch for this reading. Under restartOnlyTheMainPeriod the claim of I5 would end on 15 March 2020, the end of the maximum period of section 199(4), which the acknowledgement would not have moved.

### F7c: From which day does the new period run after a new start?

Provisions: BGB § 212(1); BGB § 187(1); BGB § 199(1).
Where: `vj-law-stops.l4`, `the period after the new starts`.
The text: "Die Verjährung beginnt erneut, wenn 1. der Schuldner dem Gläubiger gegenüber den Anspruch durch Abschlagszahlung, Zinszahlung, Sicherheitsleistung oder in anderer Weise anerkennt oder 2. eine gerichtliche oder behördliche Vollstreckungshandlung vorgenommen oder beantragt wird."

- **startsTheDayAfterTheEvent** (taken): The new period starts from the day after the event (§ 187(1)) and runs in full: an acknowledgement on 15 June 2023 gives a regular period ending 15 June 2026.
- **startsAtTheEndOfTheYear** (live): The new period starts as § 199(1) says the regular period starts, with the end of the year of the event: an acknowledgement on 15 June 2023 gives 31 December 2026.

Taken: **startsTheDayAfterTheEvent**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Section 199(1) says the regular period starts at the end of the year in which the claim arose and the creditor knew, which does not describe a restart; § 212 says the period begins "erneut" on an event, and § 187(1) says how a period that starts from an event is counted.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 I1 (part payment 15 June 2023: 15 June 2026).
Note: Hand calculation, not run: the code has no switch for this reading. Under startsAtTheEndOfTheYear the new period would start with 1 January 2024 and end on 31 December 2026.

### F8: From which day does the period for the costs of enforcement run?

Provisions: BGB § 197(1) no. 6; BGB § 201.
Where: `vj-law-period.l4`, `the start of a period for the costs of enforcement`.
The text: "Die Verjährung von Ansprüchen der in § 197 Abs. 1 Nr. 3 bis 6 bezeichneten Art beginnt mit der Rechtskraft der Entscheidung, der Errichtung des vollstreckbaren Titels oder der Feststellung im Insolvenzverfahren, nicht jedoch vor der Entstehung des Anspruchs."

- **startsWithTheTitleWhenGiven** (taken): A claim for the costs of enforcement (no. 6) is among the claims § 201 names. The enforceable decision that fixes the costs is the "vollstreckbarer Titel" of § 201: where its day is given, the period starts with the later of that day and the arising ("nicht jedoch vor der Entstehung des Anspruchs"); where no such day is given, the arising, which is the floor § 201 sets.
- **startsWithTheArisingOnly** (rejected): A claim for the costs of enforcement has no judgment, title or determination of its own, so the only start is the arising (§ 200), and a title day the person supplies is ignored. (rejected: It ignores a day the person supplies that § 201 names as the start for the claims of § 197(1) nos. 3 to 6; the encoding took this reading first, and an independent reader of the text showed it was an encoding error (its scenario T06).)
- **notCovered** (live): § 201 names no start for no. 6: the encoding gives no answer.

Taken: **startsWithTheTitleWhenGiven**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Section 201 sentence 1 gives, for the claims of § 197(1) nos. 3 to 6, three starting events and a floor; the decision that fixes enforcement costs is the enforceable title. For nos. 3 to 5 a missing title day is a missing input and the answer is NOTHING; for no. 6 the kind does not presuppose a title (the costs may not have been fixed yet), so with no day given the arising is used.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 C4 (costs of enforcement, no title day: arising 5 May 2022, last day 5 May 2052) and its two assertions with a title day (arose 10 March 2024, decision 20 May 2024: 20 May 2054; decision 1 February 2024: 10 March 2054).
Witness: tests-independent.l4 T06 (the independent reader's scenario: 20 May 2054, satisfied).
Note: Hand calculation, not run: under startsWithTheArisingOnly the facts of T06 end on 10 March 2054, the date the encoding gave before this fix.

### F9: Does 'im Voraus' mean before the claim arose, or before the period ran out?

Provisions: BGB § 202(1).
Where: `vj-law-period.l4`, `the agreement eases the period in advance for liability for intent`.
The text: "Die Verjährung kann bei Haftung wegen Vorsatzes nicht im Voraus durch Rechtsgeschäft erleichtert werden."

- **beforeTheClaimArose** (taken): "Im Voraus" means: the agreement was made before the claim arose.
- **beforeTheLastDay** (live): "Im Voraus" means: the agreement was made before the period ran out; an easing agreed after the claim arose is still forbidden for liability for intent until then.

Taken: **beforeTheClaimArose**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The text gives no point in time. The claim arising is the point from which liability for intent is a fact, and an agreement afterwards settles an existing claim; the tests show both sides of the arising day.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 F2 (agreement of 12 months made 1 February 2020, before the claim arose on 15 March 2020, liability for intent: 31 December 2023).
Witness: vj-tests.l4 F3 (the same agreement made 1 July 2020, after the claim arose: 31 December 2021).
Note: Hand calculation, not run: the code has no switch for this reading. Under beforeTheLastDay the agreement of F3 would also be forbidden for liability for intent, and the last day would be 31 December 2023.
Note: The same entry records that a forbidden easing is taken to have no effect: the statutory period applies, as if there were no agreement (code comment at vj-law-period.l4, near `the agreement eases the period in advance for liability for intent`). For an agreement that shortens the period the other possible reading, effective as far as the law lets it be, gives the same answer, so no separate entry is kept.

### F9c: Does an agreed longer period also lift the maximum periods of § 199?

Provisions: BGB § 202(2); BGB § 199.
Where: `vj-law-period.l4`, `a maximum period under any agreement`.
The text: "Die Verjährung kann durch Rechtsgeschäft nicht über eine Verjährungsfrist von 30 Jahren ab dem gesetzlichen Verjährungsbeginn hinaus erschwert werden."

- **agreementLiftsTheMaxima** (taken): An agreement that lengthens the period raises each maximum period of § 199 to the agreed length, counted from its own start, where that is longer; a shorter or ineffective agreement leaves them.
- **maximaStay** (live): The maximum periods of § 199 stay as they are: an agreement lengthens only the main period.

Taken: **agreementLiftsTheMaxima**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The 30-year limit of § 202(2) counts from "dem gesetzlichen Verjährungsbeginn", which for a regular claim is long before any maximum could reach 30 years; if the maxima stayed, an agreement for more than ten years would never take effect for an ordinary claim, and the limit of thirty would have no work to do.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 F5 (agreement of 360 months made 1 February 2020: 15 March 2050).
Witness: vj-tests.l4 F4 (agreement of 60 months: 31 December 2025).
Note: Hand calculation, not run: the code has no switch for this reading. Under maximaStay the claim of F5 would end 15 March 2030, the ten-year maximum of section 199(4).
Note: An independent reader took maximaStay (its scenario G09: the agreement lengthens the regular period only and the ten-year maximum stays). Agreement of 240 months on a claim that arose and was learned of on 10 May 2024: that reading gives 10 May 2034, the encoding 10 May 2044 (vj-tests.l4 F4b). Its assertions of G09 that expect 10 May 2034 fail on the encoding and are declared expected failures; there is no twin for this reading.

### F10: What applies to an agreement of more than thirty years?

Provisions: BGB § 202(2).
Where: `vj-law-period.l4`, `the length of the main period in months under an agreement`.
The text: "Die Verjährung kann durch Rechtsgeschäft nicht über eine Verjährungsfrist von 30 Jahren ab dem gesetzlichen Verjährungsbeginn hinaus erschwert werden."

- **notCovered** (taken): The text says what an agreement cannot do, and not what then applies: the encoding gives no answer (NOTHING) for an agreement of more than 360 months from the statutory start.
- **capAtThirtyYears** (live): The agreement is effective up to 30 years from the statutory start and ineffective beyond.
- **statutoryPeriodApplies** (live): The whole agreement is ineffective and the statutory period applies.

Taken: **notCovered**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The sentence is a prohibition with no stated consequence; the three consequences give different dates and none is in the text. Exactly 360 months is allowed; 361 is not covered.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 F6 (361 months: no answer) and F7 (a judgment claim agreed to 361 months: no answer; to 360 months: 20 June 2052).
Note: Under capAtThirtyYears the claim of F6 ends 15 March 2050, as for 360 months: run by the twin `the agreement cut back to thirty years` (vj-tests.l4 F6c, vj-cases-seat.l4 case X3); under statutoryPeriodApplies it would end on 31 December 2023 (hand calculation, not run).
Note: An independent reader took capAtThirtyYears as its primary reading (scenarios G07, G09): an agreement for 40 years on a claim to transfer land that arose on 15 March 2020 is cut back to 30 years: 15 March 2050. The encoding gives no answer. The twin function `the agreement cut back to thirty years` and the seat question "... if an agreement for more than thirty years is cut back to thirty years" give that date (vj-tests.l4 F6c, vj-cases-seat.l4 case X3); the independent reader's G07 (3 assertions) and the two assertions of G09 that hold on either reading of the maximum period are satisfied on the twin (tests-independent-other-readings.l4), and fail on the default in tests-independent.l4, where they are declared expected failures.
Note: The words are "nicht über eine Verjährungsfrist von 30 Jahren ab dem gesetzlichen Verjährungsbeginn hinaus erschwert werden"; "nicht über ... hinaus" reads naturally as a cap, and the encoder kept notCovered only because the sentence does not say what then applies.

### F11: What does the count do where a child's date of birth is missing?

Provisions: BGB § 207(1) sentence 2 no. 2.
Where: `vj-law-stops.l4`, `the days suspended by a family relationship`.
The text: "bis zur Vollendung des 21. Lebensjahres des Kindes,"

- **stretchLeftOutWithoutBirthday** (taken): Where the child's date of birth is not given, the stretch is left out of the count (no suspension), and the answer is only as good as the facts.
- **noAnswer** (live): Where the date is not given the encoding gives no answer.

Taken: **stretchLeftOutWithoutBirthday**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The seats do not ask the family facts (NOTES.md), so the choice only matters for a caller of the law layer; the missing date is a gap, and an answer that ignored it would err against the creditor. A reviewer may prefer no answer.
Divergence: unassessed; status: resolved.
Note: No test for a missing date of birth: `the days suspended by a family relationship` leaves such a stretch out (vj-law-stops.l4). The seat layers do not ask section 207.

### F12: How are the days that one rule group moved the last day measured?

Provisions: BGB § 209.
Where: `vj-law-stops.l4`, `the days the agreement moved the last day`.
The text: "Der Zeitraum, während dessen die Verjährung gehemmt ist, wird in die Verjährungsfrist nicht eingerechnet."

- **leaveOneOut** (taken): How far a group of rules moved the last day is the last day with every rule applied, less the last day with that group left out. Where two groups overlap (two suspensions on the same days) the figures do not add up to the total.
- **inOrder** (live): Apply the groups one after another in the order of the sections and report the step each makes. The figures add up, and depend on the order.

Taken: **leaveOneOut**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The figure then answers one question: "what would the last day be without this?". It does not depend on the order in which the sections are listed. The cost is that the figures need not add up.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 G2b (negotiations 20 to 28 December 2024: 87 days for sections 203 sentences 1 and 2 together; 78 of them from the later-expiry rule, see G2).
Note: Hand calculation, not run: the code has no switch for this reading. Taking the negotiations out alone, with the floor of sentence 2 left in, would move the last day by 0 days in G2, because the floor already holds it at 28 March 2025; that is why `the days negotiations moved the last day, counting the three months of section 203 sentence 2` exists beside the plain one.
Note: No test has two suspensions on the same days in a leave-one-out figure, so the overlap case is untested.

### F13: Before the time-bar, does the debtor's right to refuse answer no, or nothing?

Provisions: BGB § 214(1); BGB § 214(2); BGB § 215; BGB § 216; BGB § 217.
Where: `vj-law-effects.l4`, `section 214(1) lets the debtor refuse performance on`.
The text: "Nach Eintritt der Verjährung ist der Schuldner berechtigt, die Leistung zu verweigern."

- **nothingBeforeTheTimeBar** (taken): The function answers NOTHING on a day before the time-bar: the section gives the right only after it, and does not say the debtor has none from another source.
- **falseBeforeTheTimeBar** (live): The function answers JUST FALSE before the time-bar: "Nach Eintritt" is a gate like "when" or "upon", and the guide reads a failed gate of that kind as the text's own no.

Taken: **nothingBeforeTheTimeBar**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: docs/ENCODING-GUIDE.md does not settle this site, and says so. The ruling on functions named for a grant or a power (2026-11-12, not confirmed by the maintainer) answers NOTHING with one fork line where the gate failed (limit 1); its limit 3 lists, and does not change, a grant whose gate is "when" or "upon" and an "entitled"-named function, because the periods ruling of 2026-11-05 (b) and ruling (c) of the same date, that "when", "upon" and "whenever" count as "where", say JUST FALSE. "Nach Eintritt der Verjährung" is both: a gate of the "upon" kind, and "berechtigt". The plain question "is the claim time-barred on that day?" answers JUST FALSE before the last day (`the claim is time-barred on`) and is exported beside it, so a reader gets a yes or no either way. The same reading is taken for § 215 and § 216 (a grant under a condition) and § 217; where the text says no in its own words (§ 214(2): "kann nicht zurückgefordert werden"; § 216(2): "nicht ... gefordert werden") the answer is JUST FALSE.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 K1 (before and on the last day: no answer), K3 (set-off before and after: JUST TRUE and no answer), K5 (the ancillary claim).
Note: Hand calculation, not run: under falseBeforeTheTimeBar K1 would answer JUST FALSE on and before 31 December 2023.
Note: Listed for the maintainer or a lawyer, as limit 3 of the grant ruling asks; the encoder has not ruled.

### F14: What does § 218(2) mean by applying § 214(2) correspondingly?

Provisions: BGB § 218(2); BGB § 214(2).
Where: `vj-law-effects.l4`, `the debtor can get back what he performed in carrying out the rescission`.
The text: "(2) § 214 Abs. 2 findet entsprechende Anwendung."

- **whatTheDebtorPerformedCannotBeReclaimed** (taken): What the debtor performed in carrying out a rescission that § 218(1) makes ineffective cannot be got back, as § 214(2) says of what is given to satisfy a time-barred claim.
- **otherApplication** (live): The corresponding application of § 214(2) is to something else: for example, the creditor's performance of restitution.

Taken: **whatTheDebtorPerformedCannotBeReclaimed**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The text names no object for the corresponding application; the debtor's performance is the nearest to what § 214(2) speaks of. A domain expert should say what is meant.
Divergence: unassessed; status: resolved.
Note: vj-tests.l4 K6 (last assertions) checks what the code does; nothing in the sources says what the corresponding application is.

### F15: Does a suspension move the end by a count of days or by calendar months?

Provisions: BGB § 209; BGB § 188.
Where: `vj-law-stops.l4`, `the day number on which the needed days that count are used up`.
The text: "Der Zeitraum, während dessen die Verjährung gehemmt ist, wird in die Verjährungsfrist nicht eingerechnet."

- **shiftByDays** (taken): A period fixed in years or months has a number of days by the calendar (from its first day to its last, § 188); the days of suspension are skipped, and the period ends on the day the last of those days has run.
- **shiftByCalendarMonths** (live): The period runs in months; a suspension of several months moves the end by the same number of calendar months.

Taken: **shiftByDays**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Counting days is the one measure that stays the same however the suspension is cut into pieces; the Code says only that the time of the suspension is not counted.
Divergence: unassessed; status: resolved.
Note: The calendar-month alternative was not computed.
Note: vj-tests.l4 H1 checks the taken reading: 345 suspended days from 31 December 2024 give 11 December 2025.

### F16: Is a step's requirement stated by the person, or counted by the encoding?

Provisions: BGB § 204(1) nos. 4, 6a, 9, 12, 13, 14; BGB § 204(3).
Where: `vj-nouns.l4`, `Legal step`.
The text: "12. die Einreichung des Antrags bei einer Behörde, wenn die Zulässigkeit der Klage von der Vorentscheidung dieser Behörde abhängt und innerhalb von drei Monaten nach Erledigung des Gesuchs die Klage erhoben wird; dies gilt entsprechend für bei einem Gericht oder bei einer in Nummer 4 bezeichneten Streitbeilegungsstelle zu stellende Anträge, deren Zulässigkeit von der Vorentscheidung einer Behörde abhängt,"

- **theConditionIsAFact** (taken): The requirements that § 204(1) attaches to some steps are a fact the person states: `the item's own condition is met`; a step whose requirement is not met suspends nothing. They are: no. 4(b), a dispute-resolution body that is neither state nor state-recognised, the proceedings are conducted by agreement with the other side ("im Einvernehmen mit dem Antragsgegner"); no. 6a, the claim is registered for the model proceedings; no. 9, where the application itself was not served, that the order was served on the debtor within one month of its pronouncement or of its service on the creditor (where the application was served the suspension begins with the service and nothing more is required); no. 12, that the admissibility of the action (or of an application to a court or to a body of no. 4) depends on the authority's decision and that the action or application follows within three months after the application was dealt with; no. 13, that the higher court has to name the competent court and the action, or the application for which it is named, follows within three months. No. 4(a) and no. 14 have no requirement of their own: the suspension begins with the notice (Veranlassung der Bekanntgabe), and already with the filing if the notice follows soon after ("demnächst"); the person gives as the day of the step the day the suspension began and leaves the condition TRUE. The encoding does not count the three months or the one month, and so does not apply §§ 206, 210 and 211 to them (§ 204(3)).
- **theEncodingCountsTheMonths** (live): The encoding takes the date of the application, the day it was dealt with and the day the action was brought, counts the three months by § 188(2) and applies §§ 206, 210 and 211 to them.

Taken: **theConditionIsAFact**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The conditions are of different kinds (a period, a service, an announcement made "demnächst"); one boolean per step carries them, and the law layer then does what the section says with it. The seat layers take it as an input: `the condition of the first legal step is met` and its twin.
Divergence: unassessed; status: open.
Note: vj-tests.l4 H5: a step whose own condition is not met suspends nothing.
Note: The independent reader could not write its scenarios C05(b) and C31 (a legal-aid application whose notice came late) because the seat's description told the person to set the condition to FALSE for nos. 4 and 14, which suspends nothing; the description was corrected and vj-tests.l4 H5b has both cases.
Note: A review on 2026-11-29 found the corrected description overstated: no. 4(b) has a requirement (the consent of the other side), and the one-month requirement of no. 9 attaches only to the alternative where the application is filed but not served; the seat descriptions, the comment at `Legal step` in vj-nouns.l4 and this entry now say so. What the answer assumes: the person puts the requirement, whichever it is, into the one condition and gives the right day (no. 9: the day of service if the application was served, the day of filing if not); the encoding has no input that says separately whether the application itself was served, and takes the person's answer. Not tested separately: the mechanism is the one H5 tests for no. 12, and no new input was added.
Note: § 204(3) lists "Nr. 6a, 9, 12 und 13", but the deposited no. 6a (bgb-204.txt, line 13) contains no period or window, only the registration of the claim, so there is nothing in the deposited text for the cross-reference to attach to there; the deferred row of the coverage table says so.

### F17: Does a delay of expiry under §§ 210 and 211 reach every running period?

Provisions: BGB § 210; BGB § 211.
Where: `vj-law-stops.l4`, `the floors under the period`.
The text: "Die Verjährung eines Anspruchs, der zu einem Nachlass gehört oder sich gegen einen Nachlass richtet, tritt nicht vor dem Ablauf von sechs Monaten nach dem Zeitpunkt ein, in dem die Erbschaft von dem Erben angenommen oder das Insolvenzverfahren über den Nachlass eröffnet wird oder von dem an der Anspruch von einem oder gegen einen Vertreter geltend gemacht werden kann."

- **floorUnderEveryPeriod** (taken): Each delay of expiry applies to every period that runs against the claim, and the facts (no legal representative; a claim against an estate) are taken as they stand when the period would otherwise expire. The first of the periods to expire, after its floor, ends the claim.
- **floorUnderMainPeriodOnly** (live): The delay applies only to the main period.

Taken: **floorUnderEveryPeriod**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Sections 210 and 211 speak of "die Verjährung", not of one period; "oder" in § 211 is read as: the first of the three days.
Divergence: unassessed; status: resolved.
Note: Two tests, vj-tests.l4 J6 and J7, check the floor on claims whose main period ends first. No test has a claim whose maximum period ends first and that also meets section 210 or 211, so the two readings are not told apart.

### F18: Do suspensions also move the maximum periods of § 199?

Provisions: BGB § 209; BGB § 199(2); BGB § 199(3); BGB § 199(4).
Where: `vj-law-stops.l4`, `the day number on which the needed days that count are used up`.
The text: "Der Zeitraum, während dessen die Verjährung gehemmt ist, wird in die Verjährungsfrist nicht eingerechnet."

- **suspensionReachesEveryPeriod** (taken): The days of a suspension do not count in any period that runs against the claim, the maximum periods of § 199 included: each is suspended by the days of the suspensions that fall inside it, and the first of the periods to end, after its suspensions, ends the claim.
- **suspensionOnlyTheMainPeriod** (live): The maximum periods are "ohne Rücksicht auf die Kenntnis" and run on a fixed calendar from their start: a suspension moves the main period only.

Taken: **suspensionReachesEveryPeriod**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: Sections 203 to 208 say "die Verjährung ist gehemmt", and § 209 speaks of "die Verjährungsfrist"; a Verjährungshöchstfrist is a Verjährungsfrist. The reading is the same as for the new start (F7b) and the delays of expiry (F17).
Divergence: observable; status: resolved.
Witness: vj-tests.l4 B7b (arose 15 March 2010, learned of 2 February 2019, negotiations 1 to 31 March 2019: 15 April 2020).
Note: Hand calculation, not run: under suspensionOnlyTheMainPeriod the claim of B7b would end on 15 March 2020, the end of the ten-year maximum period, which the negotiations of 2019 would not have moved.

### F19: Does gross negligence in not learning of the claim also start the period?

Provisions: BGB § 199(1) no. 2.
Where: `vj-law-period.l4`, `the day the creditor knew or should have known`.
The text: "2. der Gläubiger von den den Anspruch begründenden Umständen und der Person des Schuldners Kenntnis erlangt oder ohne grobe Fahrlässigkeit erlangen müsste."

- **earlierOfTheTwoDays** (taken): The condition is met on the earlier of the day the creditor learned and the day the creditor would have learned without gross negligence; if only one is given, that one. Both conditions of subsection (1) must be met, and the year is that of the later of the arising and the knowledge.
- **learnedOnly** (live): Only the day the creditor learned counts; gross negligence is for a court to find.

Taken: **earlierOfTheTwoDays**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: "Oder" makes either enough, so the earlier day is the day the condition is first met. The person states both days as facts; whether the creditor would have learned without gross negligence is a judgment the person makes.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 B5 (learned of: none; ought to have learned 1 July 2021: 31 December 2024) against B6 (neither: only the ten-year maximum, 15 March 2030).
Note: Hand calculation, not run: the code has no switch for this reading. Under learnedOnly the claim of B5 would be in the situation of B6.

### F20: For a claim with no last day, is the answer 'no' or no answer?

Provisions: BGB § 194(2); BGB § 203 sentence 1; BGB § 204(2).
Where: `vj-law-effects.l4`, `the claim is time-barred on`.
The text: "(2) Der Verjährung unterliegen nicht"

- **falseWhenNoLastDay** (taken): A claim that is not subject to limitation, or whose suspension has not ended, is not time-barred on any day (JUST FALSE), and has no last day (NOTHING).
- **nothingWhenNoLastDay** (live): No last day, no answer: NOTHING for "is it time-barred".

Taken: **falseWhenNoLastDay**, taken by Claude 2026-11-29, no domain expert has reviewed it.
Why: The text says a claim of § 194(2) is not subject to limitation, and a suspended period does not run: "not time-barred" is an answer. "Not covered" (a claim whose period another provision sets, a date the encoding needs) is NOTHING.
Divergence: observable; status: resolved.
Witness: vj-tests.l4 E1 (crime not subject to limitation: JUST FALSE), E2 (period set elsewhere: NOTHING), G3 (negotiations still going on: no last day, JUST FALSE on any day), H6 (an action still pending: the same).

## 6. Answer table

The 27 exported questions. "Inputs" counts the plain facts each takes; the 28 common inputs are listed after the table.

| seat | question | answers | inputs |
| --- | --- | --- | --- |
| creditor | `is my claim subject to limitation at all` | yes or no | 2 |
| creditor | `what is the last day on which my claim is still in time` | a date, or no answer | 28 |
| creditor | `on what day may the debtor first refuse to perform because my claim is time-barred` | a date, or no answer | 28 |
| creditor | `is my claim time-barred on a day` | yes, no, or no answer | 29 |
| creditor | `what would the last day be if no agreement and no event had changed it` | a date, or no answer | 11 |
| creditor | `by how many days did my negotiations move the last day` | a number of days, or no answer | 28 |
| creditor | `by how many days did my court action or other legal steps move the last day` | a number of days, or no answer | 28 |
| creditor | `by how many days did the debtor's acknowledgement or part payment move the last day` | a number of days, or no answer | 28 |
| creditor | `by how many days did our agreement about the period move the last day` | a number of days, or no answer | 28 |
| creditor | `can I still seek satisfaction from the mortgaged or pledged thing` | yes, no, or no answer | 30 |
| creditor | `can I still rescind the contract because I reserved ownership` | yes, no, or no answer | 30 |
| creditor | `what is the last day on which my claim is still in time if the day an event begins a suspension runs` | a date, or no answer | 28 |
| creditor | `on what day may the debtor first refuse to perform because my claim is time-barred if the day an event begins a suspension runs` | a date, or no answer | 28 |
| creditor | `is my claim time-barred on a day if the day an event begins a suspension runs` | yes, no, or no answer | 29 |
| creditor | `by how many days did my negotiations move the last day if the day an event begins a suspension runs` | a number of days, or no answer | 28 |
| creditor | `by how many days did my court action or other legal steps move the last day if the day an event begins a suspension runs` | a number of days, or no answer | 28 |
| creditor | `what is the last day on which my claim is still in time if an agreement for more than thirty years is cut back to thirty years` | a date, or no answer | 28 |
| creditor | `what is the last day on which my claim is still in time if intentional injury has thirty years from the arising only` | a date, or no answer | 28 |
| debtor | `may I refuse to perform on a day` | yes, no, or no answer | 29 |
| debtor | `from which day may I refuse to perform` | a date, or no answer | 28 |
| debtor | `can I get back what I give, acknowledge or secure on a day` | yes, no, or no answer | 29 |
| debtor | `what would the last day be if I acknowledge the claim on a day` | a date, or no answer | 28 |
| debtor | `by how many days would my acknowledgement or part payment move the last day` | a number of days, or no answer | 28 |
| debtor | `may I still set off or refuse with my own time-barred claim` | yes, no, or no answer | 29 |
| debtor | `is the creditor's rescission ineffective because the claim is time-barred` | yes, no, or no answer | 31 |
| debtor | `may I refuse to perform on a day if the day an event begins a suspension runs` | yes, no, or no answer | 29 |
| debtor | `from which day may I refuse to perform if the day an event begins a suspension runs` | a date, or no answer | 28 |

The 28 common inputs, in order, with their types:

| # | input | type |
| --- | --- | --- |
| 1 | what the claim is for | `Kind of claim` |
| 2 | the day the claim arose | `DATE` |
| 3 | the claim is to refrain from something | `BOOLEAN` |
| 4 | the day of the contravention | `MAYBE DATE` |
| 5 | the day of the harmful act | `MAYBE DATE` |
| 6 | the day the creditor learned of the circumstances and the debtor | `MAYBE DATE` |
| 7 | the day the creditor would have learned without gross negligence | `MAYBE DATE` |
| 8 | the day of the title | `MAYBE DATE` |
| 9 | the claim is for recurring benefits that fall due in future | `BOOLEAN` |
| 10 | the claim grows from a crime that is not subject to limitation | `BOOLEAN` |
| 11 | the claim is a family claim to restore the state for the future or to consent to a genetic examination | `BOOLEAN` |
| 12 | the day an agreement about the period was made | `MAYBE DATE` |
| 13 | the number of months the agreement fixes | `MAYBE NUMBER` |
| 14 | the debtor's liability is liability for intent | `BOOLEAN` |
| 15 | the day negotiations began | `MAYBE DATE` |
| 16 | the day one side refused to continue the negotiations | `MAYBE DATE` |
| 17 | the kind of the first legal step | `MAYBE Legal step kind` |
| 18 | the day of the first legal step | `MAYBE DATE` |
| 19 | the day the first proceedings ended | `MAYBE DATE` |
| 20 | the condition of the first legal step is met | `BOOLEAN` |
| 21 | the kind of the second legal step | `MAYBE Legal step kind` |
| 22 | the day of the second legal step | `MAYBE DATE` |
| 23 | the day the second proceedings ended | `MAYBE DATE` |
| 24 | the condition of the second legal step is met | `BOOLEAN` |
| 25 | the first day the debtor acknowledged the claim | `MAYBE DATE` |
| 26 | the second day the debtor acknowledged the claim | `MAYBE DATE` |
| 27 | the day an agreement that the debtor may refuse for the time being began | `MAYBE DATE` |
| 28 | the day that agreement ended | `MAYBE DATE` |

The exact wording of each question and each input is the `@desc` in the seat module; this table does not repeat it.

## 7. Checks run

All run on 2026-11-29 in the worktree, with `JL4_LIBRARY_PATH` unset.

**Run 1: the installed development build against the newest cached main build.** `L4=<development build> ./check.sh`, with neither `L4_MAIN` nor `L4_MAIN_BUILD` set.
With neither set, `fetch-main-l4.sh` looks up the newest main release on GitHub; this run was made with a dead proxy set for that lookup so that no request left the machine (the brief, which is not deposited with the encoding, allows fetching only from the statute site), and the script fell back, as it says it will, to the newest build already cached, build 112.
The standard error below says so; the exit status of `check.sh` was 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent-other-readings.l4            0       158       0        0         0 |      0       158       0        0  same
tests-independent.l4                          33       476      33        0        33 |     33       476      33        0  same
vj-cases-seat.l4                               0        82       0        0         0 |      0        82       0        0  same
vj-law-effects.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-law-period.l4                               0         0       0        0         0 |      0         0       0        0  same
vj-law-stops.l4                                0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vj-seat-creditor.l4                            0         0       0        0         0 |      0         0       0        0  same
vj-seat-debtor.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vj-tests.l4                                    0       231       0        0         0 |      0       231       0        0  same
TOTAL (12 modules)                            33       947      33        0           |     33       947      33        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 1, verbatim:

```
fetch-main-l4: warning: could not look up the newest release (network failure?); using the newest build already cached, l4-ide-build-112. It may not be the newest main build.
```

**Run 2: the installed development build against build 98.** `L4=<development build> L4_MAIN_BUILD=98 ./check.sh` (no `L4_MAIN`; build 98 was already in the cache, so nothing was fetched); exit status 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent-other-readings.l4            0       158       0        0         0 |      0       158       0        0  same
tests-independent.l4                          33       476      33        0        33 |     33       476      33        0  same
vj-cases-seat.l4                               0        82       0        0         0 |      0        82       0        0  same
vj-law-effects.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-law-period.l4                               0         0       0        0         0 |      0         0       0        0  same
vj-law-stops.l4                                0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vj-seat-creditor.l4                            0         0       0        0         0 |      0         0       0        0  same
vj-seat-debtor.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vj-tests.l4                                    0       231       0        0         0 |      0       231       0        0  same
TOTAL (12 modules)                            33       947      33        0           |     33       947      33        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 2, verbatim:

```
(empty)
```

Read: both runs exit 0. In every module but one the counts are 0 errors, 0 failed, 0 refused, and the main column equals the left one; in `tests-independent.l4` the run has 33 failed assertions (counted as 33 errors), which is the number `check.sh` expects for that file (the column "expected"), so the run is green with the failures counted and named (section 9). The counts are the same in both runs and on build 98, build 112 and the development build (947 satisfied in all: 231 in `vj-tests.l4`, 82 in `vj-cases-seat.l4`, 476 in `tests-independent.l4`, 158 in `tests-independent-other-readings.l4`).
The diagnostics were read, not the exit codes: `check.sh` counts error diagnostics and assertion lines, and it does not see a different `#TRACE` outcome (this encoding has no `#TRACE`).
Equal counts do not prove that the same assertions passed on each side; they do show that no module is rejected by build 98 or by build 112.
**Other checks:**
- `python3 -I srcrefs.py check --strict` over the deposited source and every law and nouns module: 0 problems (every `-- src:` line is a verbatim line of the deposited file, every `@ref` is covered by the quotation above it).
- `register-validate.mjs fork-register registers/fork-register.json` with `L4_GO_SCHEMA_DIR` set to the schema directory of `legalese/l4-pipeline`: ok, 17 rules checked, 2 skipped (`cross-refs-resolve` and `peer-subjects-agree`, which need files this subject does not have).
- Every quotation in the register was compared with the deposited section text by a script: all found.
- A search of every deposited file for the terms that the brief (not deposited with the encoding) lists as not to be deposited returned nothing.

**Not run:** a read of the encoding by a domain expert (the reviewer of 2026-11-29 read this file against the sources and the code, which is not a test pass); any check against a German commentary or a court decision; any run of the `#TRACE` comparison (none is needed here).

## 8. What the tests found

The first run of `vj-tests.l4` had 188 assertions and 3 of them failed.
All three were § 216(3) cases in `vj-law-effects.l4`, and the cause was an L4 reading rule, not a legal one: `IF NOT a OR b` reads as `NOT (a OR b)`, so a condition meant as "not time-barred, or the claim is for interest" was true in the wrong cases.
The fix was to parenthesise every `NOT` in `vj-law-effects.l4`; the expected values were not edited.
Two design faults were found by reading the code against the text before any test ran, and each has a test now.
A delay of expiry under § 203 sentence 2 applied to negotiations that began after the period had already expired, bringing a time-barred claim back; it now needs the negotiations to begin no later than the day the period would otherwise expire (fork F5, test G4).
The walk over suspended days moved backwards when a range ended before it began (a hindrance by force majeure ending before the window of § 206 opens, once the hindrance is cut to the window); such a range is now skipped, and test J2 has the case (a hindrance in January 2023).
A hand-calculation slip of one day in an expected date (2 March against 3 March 2025) was caught by a second calculation in Python before the first run; the expected value was corrected then, not after a failure.
Six assertions were added to `vj-tests.l4` after the first full run, each from a gap seen then: both effects of § 203 together (G2b, 2 assertions), an agreement of no months or of one month (F6b, 2), an acknowledgement after the maximum period had expired (I5b, 1), and a suspension that moves a maximum period (B7b, 1: the claim of B7 with 31 days of negotiations in March 2019 ends 15 April 2020, not 15 March 2020; its expected value was written before the run, and it passed); with them the file had 194; the fix round of section 9 raised it to 231.
On review before the handback, four things came out of it: one error found in the register, one check without a fault, one defect fixed in the code and one entry added.
Found: the register's first reading of § 199(4) said the maximum periods reach only claims under the regular period, which contradicted the reading taken for intentional injury (F6b) and the code, which applies § 199(2) to it; F6a now says that only the ten-year limit of subsection (4) is so limited, and so does the comment in `vj-law-period.l4`.
Checked, no fault: the acknowledgements are sorted by date in the law layer, so the order they are listed in does not matter (an `#EVAL` of the creditor's last day with the two orders swapped gave 10 June 2029 both ways, and the first assertion of I4 already lists the later day first); a debtor-seat case with the existing acknowledgement later than the one asked about was added to `vj-cases-seat.l4` (case D2).
Fixed: `IF NOT` with an unparenthesised operand in `the day that counts under section 193` is now `IF (NOT ...)`; a search of the ten modules for an `L4` `NOT` followed by anything but an opening bracket now finds only a comment.
Added: F18, the reading that the suspensions of §§ 203 to 208 also run against the maximum periods; before this no register entry recorded it and no test showed it.
After the independent tests (section 9) the encoder added: tests of the other counting of a suspension (J-twin 1 to 7, H8, H9), of the cost decision of § 201 (C4), of the cut-back of § 202(2) (F6c), of the two readings of intentional injury (D2b), of a legal-aid application whose notice came late (H5b) and of an agreement of 240 months (F4b); each expected value was worked out by hand before the run, and each passed on its first run.
The figure `the days negotiations moved the last day` leaves out the suspension and keeps the floor of sentence 2, so in G2 it would show 0 days (hand calculation, not run); `the days negotiations moved the last day, counting the three months of section 203 sentence 2` was added because that is not what the creditor means by "how far did the negotiations move it".

## 9. Independent testing

**Who and when.**
A separate test author, an agent that had read only the brief and the deposited statute texts and not opened any module of this encoding, wrote `tests-independent.l4` on 2026-11-29 and the file was committed as 65c6662b1.
Its expected answers were written to a separate file and frozen before it opened the encoding (sha256 74b2d32da23687cfb10cec936a30403bbcc4715f26f585646321172f8cce6b32, of the file `expected-answers.md`; that file is kept outside the repository, in the author's working folder, and is not deposited, so the hash cannot be checked from the repository; the encoder re-computed it from that file on 2026-11-29 and it matched); a later appendix records the three facts it added and the slips it found in its own file; nothing in the appendix edits a frozen value.
154 scenarios, 509 assertions, five scenarios declared ambiguous in advance.
218 of the assertion lines carry a tag in the file: 127 ROBUST (holds on any reading of which suspended days count), 65 EDGE (the exact day on one counting) and 26 AMBIGUOUS-A or AMBIGUOUS-both (the text supports two readings); the other 291 carry none (counted from the file at this commit).
**Result of the committed file.** 470 satisfied, 39 failed, 0 refused, 0 errors besides the failures, the same on the development build and on builds 98 and 112 (the counts in the author's report and in the commit message of 65c6662b1).
These are the counts of the file as committed, not of the author's first run: its header says that K14p and three facts (the act days of T01 and of H11 to H13) were added after the first run, and the author's report says 10 assertions of H11 to H13 gave no answer until the act day was set.
With the four act-day facts set back to NOTHING in the committed file, run here on the development build against the encoding as it stood at 65c6662b1, the file gives 457 satisfied and 52 failed (509 assertions): 13 more failures than the 39, which are the 4 assertions of T01 and 9 of the 10 of H11 to H13 (the tenth, H11's assertion on the last day at EDGE, was among the 39 on other grounds).
The author's own first run cannot be reproduced from the repository, because K14p, added after it, is in the file; 52 failed is the nearest figure that can be checked, and not the author's.
The author classed none of the 39 as a plain encoding error; each classification was re-checked against the text here, and one was not right (T06).

| failures | scenarios | what it was | what was done |
| --- | --- | --- | --- |
| 25 | N01, N05, C01 to C04, C08, C10 to C25, C27, Q03 | fork F2: the author counted a suspension as end day minus first day, the encoding counts both ends | kept as a reading: twin functions and questions "if the day an event begins a suspension runs"; all 25 are satisfied on the twin; declared expected failures |
| 2 | T06 | § 201 with § 197(1) no. 6: the author took the day of the cost decision as the start; the encoding took the arising and ignored a title day that was supplied | an encoding error, fixed: where the day of the enforceable decision is given the period starts with the later of it and the arising (fork F8); both assertions now pass |
| 7 | G07 (3), G09 (4) | fork F10 (and F9c for two of the four): an agreement of more than 30 years, which the author read as cut back to 30 years and the encoding does not answer | kept as a reading: twin function `the agreement cut back to thirty years` and a twin question; G07 and the two assertions of G09 that hold on either reading of the maximum period are satisfied on the twin; the two that expect the ten-year maximum to stay (10 May 2034) have no twin (fork F9c); declared expected failures |
| 1 | H11 | the author's slip: the first counted day is 2 June 2014 (§ 187(1)) | the author's assertion corrected in a separate commit (4923a0130), with a comment |
| 3 | K14 | the author's frozen facts were incoherent (the regular period had ended in 2015, before the payment of 2020) | the facts corrected to those of its own K14p, with a comment, in the same commit |
| 1 | N06 | fork F2b: the author's count of a suspension that begins before the period does: 1 January to 10 February is 40 days (end minus the first day of the overlap, K6), where the encoding counts the 41 days of the overlap on either counting, because the first day of the period lies inside negotiations begun on 10 December 2024 | kept as the author's value and declared an expected failure; an earlier commit edited it (4923a0130, as a slip) and it was restored; the encoder's own assertions J-twin 2c hold the 41 days on both countings |

After the corrections the file has 476 satisfied and 33 failed; the 33 are declared in `check.sh` (`expected_failed`) and in `encoding.json` (`expected_red`), by fork: 25 for F2 (all satisfied on the twin), 1 for F2b (N06, which neither counting reproduces and which has no twin) and 7 for F10 (two of the 7 also F9c).
The 33 remaining failing assertions have not been edited, deleted or moved; the twin file `tests-independent-other-readings.l4` re-asks them of the other reading, with only the name of the function changed (in five F10 assertions the agreement argument is also wrapped in the twin function `the agreement cut back to thirty years`), and 158 assertions (the failing ones and the others of the same scenarios) are satisfied there.
**Assertions that pass without agreeing.** In five scenarios the author asserted only the near side of its last day, so they pass on the encoding although the dates differ by one day; the twin reproduces four of the five.

| scenario | what it is | the author's last day | the encoding's | on the twin |
| --- | --- | --- | --- | --- |
| F01 | an agreed postponement (§ 205), 1 April to 1 October 2025 | 2 July 2027 | 3 July 2027 | 2 July 2027 |
| F02 | force majeure inside the last six months (§ 206), 1 August to 30 September 2026 | 1 March 2027 | 2 March 2027 | 1 March 2027 |
| F04 | force majeure that begins before the window of the last six months and ends inside it (1 May to 1 August 2026) | 31 January 2027 | 1 February 2027 | 1 February 2027 (the first day of the window is not the day of an event; the same difference as N06, fork F2b) |
| C05 | a legal-aid application, notice soon after filing (§ 204(1) no. 14) | 31 August 2027 | 1 September 2027 | 31 August 2027 |
| N08 | negotiations 1 January to 1 March 2019 against the ten-year maximum period | 29 June 2020 | 30 June 2020 | 29 June 2020 |

**What the author could not write, and what the encoding does about each.**
- C05(b) and C31 (a legal-aid application whose notice came late): the seat told the person to answer the condition FALSE for nos. 4 and 14, which suspends nothing; the text makes the suspension begin with the notice, and with the filing if the notice follows soon after. Fixed in the descriptions and the comment: give the day the suspension began and leave the condition TRUE (for no. 14 and for no. 4(a); no. 4(b) has the requirement of the other side's consent, which the person states through the same condition, fork F16); test H5b has both cases.
- B06, second half (the claim remains, only a right to refuse): not modelled; §§ 187 to 218 give a right to refuse and say nothing of extinction or enforcement, and no input says the claim still exists (a coverage row, out-of-scope).
- H10 (a grandparent): not modelled; § 207(1) lists the relationships and a grandparent is not one, so there is no input and no suspension (a coverage row, inert).
- H11 to H13 (intentional injury): the frozen facts had no day of the act and the encoding, which applies § 199(2) as well, gave no answer to 10 of its assertions (H11 5, H12 3, H13 2), and none to the 4 of T01, whose act day had been left out by a transcription slip; the author then set the act day equal to the arising day and they passed. A probe afterwards (act 1 May 1990, arose 1 May 2000) shows the disagreement the file hid: the author's reading (§ 197(1) no. 1 with § 200) gives 1 May 2030, the encoding 1 May 2020; the twin question gives the author's date (fork F6b, test D2b, case X4).
**Disclosures by the author.** It ran `git log` on the encoding once after freezing and saw three commit subjects; no expected value changed afterwards. Its commit message miscounts the split of the 39, and the file's header says K14p and the seat values of Q04 and Q05 were added after the first run when Q04 and Q05 were not; the commit is not amended.
**What the encoder disagrees with.** The author called its F2 dates "genuine ambiguity" and held that no failure is a plain encoding error; the first holds for the 25 assertions of fork F2 (N06 and F04 follow a convention, counting from the first day of the period or the window, that neither counting of the encoding shares: fork F2b), the second does not hold (T06 was an encoding error). The encoder first took N06 for the author's slip and edited it; the frozen file says it is the author's convention (K6), so the edit was reverted. The end-minus-start count follows § 187(1) (the day of the event is not counted) applied to a suspension that begins in the middle of a period; but it has no answer for a step on the last day of the period, which is in time, and the twin has to make that one exception (tests H8, H9).
One correction to an earlier commit message: the message of 4923a0130 says 477 satisfied and 32 failed "with the encoding at this commit"; those counts were taken with the encoding changes of the following commit in the working tree, and at 4923a0130 alone the file should have 34 failures (the 25 and 7 above and the two of T06; not re-run). That commit also edited N06, which the next commit restored; with N06 restored the file has 33.

## 10. WHAT THE TIMELINE SHOWS THAT A TREE CANNOT

A decision tree for limitation asks "was there a negotiation?", "was an action brought?", "was the claim acknowledged?" and returns a verdict or a fixed number of days.
Each scenario below has two or more fact patterns that a tree gives the same branch and that give different dates, because the answer depends on how many days of the period were left, in what order things happened, or whether two things overlapped.
The last days and the numbers of days moved in the tables below were computed by running `l4` (build 98 or the development build) on the law layer or the creditor's seat from the facts given; each is either asserted in `vj-tests.l4` or `vj-cases-seat.l4`, with the expected value written by hand before the run, or marked "from the run", which means the output of a run that no assertion holds.
The other dates in the tables, such as the day a period starts, the day a suspension ends, the first day the debtor may refuse and the dates of the counterfactual readings, are worked out by hand from those and are not asserted themselves.
Weekdays: 31 December 2024 was a Tuesday, 27 July 2025 a Sunday; the encoding does not move a last day that falls on a rest day (fork F1).

### Scenario 1: negotiations in the last fortnight, and the three months

Facts: the claim arose on 15 March 2021; the creditor learned of it on 1 June 2021; the two sides negotiated from 20 December 2024 until one of them refused on 28 December 2024.

| date | what happens | provision |
| --- | --- | --- |
| 1 January 2022 | the regular period starts, three years long | § 199(1), § 187(2), § 195 |
| 20 December 2024 | negotiations begin; 12 days of the period are left (20 to 31 December) | § 203 sentence 1 |
| 28 December 2024 | one side refuses; 9 days were suspended, both ends counted | § 203 sentence 1, § 209, fork F2 |
| 31 December 2024 | the last day if nothing had happened; not time-barred, and the debtor has no right to refuse yet | § 188(2), § 214(1) |
| 9 January 2025 | where the nine suspended days alone would have ended it | § 209 |
| 28 March 2025 | the last day: the claim cannot expire before three months after the end of the suspension; the encoding answers "not time-barred" on this day | § 203 sentence 2 |
| 29 March 2025 | time-barred; the debtor may refuse to perform | § 214(1) |

The negotiations moved the last day by 87 days: 9 from the suspension and 78 from the three months (G2, G2b).
The same one-month negotiation in March 2023 (1 to 31 March) moves it by 31 days only, to 31 January 2025, because the three months end long before the period does (G1).
A tree that asks only "were there negotiations?" gives both the same branch; the date depends on how much of the period was left when they began.
On the other counting of fork F2 the last day of the first negotiation is 28 March 2025 as well (the three months decide), and that of the March 2023 negotiation is 30 January 2025 (vj-tests.l4 J-twin 1 and 2).

### Scenario 2: an action early and an action late

Facts: the same claim (15 March 2021, learned of 1 June 2021, last day 31 December 2024 without events).
(a) An action is brought on 2 May 2023 and the decision is final on 10 October 2023.
(b) An action is brought on 20 December 2024 and the decision is final on 15 January 2025.

| date | what happens | provision |
| --- | --- | --- |
| 2 May 2023 | (a) action brought | § 204(1) no. 1 |
| 10 April 2024 | (a) the suspension ends, six months after the final decision of 10 October 2023; 345 days were suspended | § 204(2) sentence 1, § 209 |
| 11 December 2025 | (a) the last day, 345 days after 31 December 2024; first day the debtor may refuse: 12 December 2025 | § 209, § 214(1) |
| 20 December 2024 | (b) action brought with 12 days of the period left (20 to 31 December) | § 204(1) no. 1 |
| 15 July 2025 | (b) the suspension ends, six months after 15 January 2025 | § 204(2) sentence 1 |
| 16 to 27 July 2025 | (b) the 12 days left run | § 209 |
| 27 July 2025 | (b) the last day (a Sunday); first day the debtor may refuse: 28 July 2025 | § 214(1) |

The action moved the last day by 345 days in (a) and by 208 days in (b) (from the run).
If the six months were a floor under the date and not part of the suspension (fork F3), (b) would end on 15 July 2025, twelve days earlier, and (a) on 11 June 2025, 183 days earlier: 2 May to 10 October 2023 is 162 suspended days, 31 December 2024 + 162 days is 11 June 2025, and the floor of six months after the decision, 10 April 2024, would not bind (hand calculation and date arithmetic, not run in L4).
The two readings differ by the smaller of the days left when the action is brought and the six months, so they differ for both actions, and by the most for the early one.
A tree that asks "was the action brought in time?" returns one answer for both.
On the other counting of fork F2 the last day is 10 December 2025 in (a) and 26 July 2025 in (b) (vj-tests.l4 J-twin 3 and 4); an action brought on the last day itself, 31 December 2024, and ended the same day, ends 1 July 2025 on either counting (H8, H9); with the decision on 15 January 2025, as in (b), the last day is 16 July 2025 on either counting (from the run: `#EVAL` of the law layer, no assertion holds it).

### Scenario 3: the same acknowledgement, ten weeks apart

Facts: the claim arose on 15 March 2010 and the creditor learned of it on 2 February 2019.
Without events the claim is time-barred after 15 March 2020, ten years from its arising (§ 199(4)); the regular period would have run from 1 January 2020 to 31 December 2022.

| date | what happens | provision |
| --- | --- | --- |
| 1 January 2020 | the regular period starts (learned of in 2019) | § 199(1) |
| 10 January 2020 | (a) the debtor makes a part payment: the claim is still in time | § 212(1) no. 1 |
| 15 March 2020 | the maximum period would end the claim without (a) | § 199(4) |
| 20 March 2020 | (b) the debtor makes a part payment: five days after the last day; the claim is already time-barred and the payment does not revive it | § 212(1), § 214(2), fork F7 |
| 10 January 2023 | (a) the new last day: the main period starts again from 10 January 2020 and runs three years; the maximum period starts again too (to 10 January 2030, fork F7b) | § 212(1) |

The acknowledgement of 10 January 2020 moves the last day by 1031 days (from the run); the one of 20 March 2020 moves it by none.
A tree that asks "did the debtor acknowledge the claim?" returns one answer.

### Scenario 4: an agreement about the period, and the day it was made

Facts: the claim arose on 15 March 2020 and the creditor learned of it on 1 June 2020; without events the last day is 31 December 2023.
The parties agreed the period on 1 February 2020, before the claim arose.

| agreement | last day | provision |
| --- | --- | --- |
| 12 months, no liability for intent | 31 December 2021 (730 days earlier) | § 202(1) allows easing, and § 187(2) starts the 12 months on 1 January 2021 |
| 12 months, liability for intent | 31 December 2023 (the easing has no effect) | § 202(1), fork F9 |
| 360 months | 15 March 2050 (9571 days later, from the run; the maximum period is lifted with it, fork F9c) | § 202(2), § 199(4) |
| 361 months | no answer | § 202(2), fork F10 |

The same agreement made on 1 July 2020, after the claim arose, is allowed even for liability for intent (test F3, fork F9).
A tree on "is there an agreement?" cannot show that the day it was made, the kind of liability and the length each change the date.

### Scenario 5: two suspensions on the same days

Facts: the claim of scenario 1 (last day 31 December 2024 without events); negotiations from 1 March 2023 to 30 April 2023 (61 days), and an action brought on 1 April 2023 and ended that day, so the suspension runs to 1 October 2023 (184 days).

| what | last day | days moved |
| --- | --- | --- |
| negotiations alone | 2 March 2025 | 61 |
| action alone | 3 July 2025 (from the run) | 184 |
| both | 3 August 2025 | 215 |

Days in both count once (§ 209: "der Zeitraum, während dessen die Verjährung gehemmt ist"): 1 March to 1 October 2023 is 215 days, and 61 + 184 = 245 would have given 2 September 2025.
Taking each group out in turn from the case with both moves the last day by 31 days (the negotiations) and 154 (the action); these do not add up to 215, which is why fork F12 exists and why the seat layer says that where two things overlap the figures do not add up (from the run).
A tree that adds the periods of each suspension gets the wrong date.

## 11. Open questions for a German-law expert

Each is a place where the text did not settle the matter and the encoder took a reading; the fork number says where the readings are set out.

1. Does § 193 move the last day of a limitation period that falls on a Sunday, a holiday or a Saturday? (fork F1)
2. Are the first and the last day of a suspension both suspended days, or does the day of the event that begins a suspension run as an ordinary day (the reading of the independent test author, available as the twin questions)? (fork F2)
3. Where a suspension is already in force when a period (or the window of § 206) begins, is the first day of the period a suspended day, or does the count start from the day after it (the independent author's convention)? (fork F2b)
4. Are the six months after the end of proceedings (§ 204(2) sentence 1) part of the suspension, or a floor under the date as in § 203 sentence 2? (fork F3)
5. Are "the last six months of the period" in § 206 counted on the period as it runs, with other suspensions, or on the calendar? (fork F4)
6. Does the three-month rule of § 203 sentence 2 apply to negotiations held after the period expired? (fork F5)
7. Which claims do the maximum periods of § 199(2) to (4) reach, and does § 199(2) also limit intentional injury under § 197(1) no. 1 (the independent author read § 197(1) no. 1 with § 200 alone, available as a twin)? (forks F6a, F6b)
8. Does § 199(3a) replace the regular period for claims based on an inheritance, or only lift the outer limit from ten to thirty years? (fork F6c)
9. What does § 199(3) give where the day of the act is not known? (fork F6d)
10. Does a new start under § 212 restart the maximum periods too, can it follow the last day, and from which day does the new period run? (forks F7, F7b, F7c)
11. What is "im Voraus" in § 202(1), does an agreement for more than ten years lift the maximum periods, and what applies to an agreement of more than 30 years: is it cut back to 30 years (the independent author's primary reading, available as a twin), void, or not answered? (forks F9, F9c, F10)
12. Is "Nach Eintritt der Verjährung" in § 214(1) a gate that should answer "no" before the time-bar, or "not covered"? (fork F13)
13. What is the corresponding application of § 214(2) that § 218(2) orders? (fork F14)
14. Should the requirements § 204(1) attaches to nos. 4(b), 6a, 9, 12 and 13 (the consent of the other side, the registration of the claim, the service of the order within one month, the action within three months) be inputs of their own, and the windows of one and three months counted, with §§ 206, 210 and 211 applied to them under § 204(3)? (fork F16)
15. For the costs of enforcement (§ 197(1) no. 6), is the enforceable cost decision the title that § 201 names, and where no day for it is given is the arising the start? (fork F8)
16. The slug: is `bgb-1896` (the year of the Ausfertigung) or a later year the right name for a subject that encodes only these sections, whose deposited wording is the site's reading version of 2026-11-29 (the only other date the deposited material gives for the Code is its republication of 2 January 2002)? (no fork)

**Where the text was unclear, in the order met:** § 193 on a limitation period; the days at each end of a suspension, and the first day of a period that begins inside one; § 204(2) on what ends; § 206 on which six months; § 199(3) and (3a) on how the periods combine; § 199(4) "Andere Ansprüche als die nach den Absätzen 2 bis 3a"; § 202(1) "im Voraus"; § 202(2), which says what cannot be done and not what then applies; § 212, on whether the maximum periods start again; § 214(1) as a grant; § 218(2), "entsprechende Anwendung" with no object named.

## 12. What was not done, and what was not checked

- The independent test pass of section 9 was one separate author; the encoder's own tests have expected values written before each run; a fresh reviewer read this file against the sources and the code on 2026-11-29; no domain expert has read the encoding.
- The requirement of no. 4(b) (the other side's consent) and the service of the application in no. 9 are not inputs of their own: the person states them through the one condition of the step (fork F16), and no test checks them separately.
- Transitional law: the encoding applies today's text to every date, and the rules that say which text governs an older claim are not in the deposit (coverage table, section 4).
- Not modelled, each with a coverage row: whether the claim still exists when the debtor does not invoke the time-bar (independent scenario B06, second half); a relationship § 207(1) does not list, such as a grandparent (H10). Modelled after the independent tests: a legal-aid or dispute-resolution application whose notice came late (C05(b), C31), by giving the day the suspension began.
- Every answer that rests on a suspension carries the one-day uncertainty of fork F2 (section 1); the twin questions give the other reading, but the two readings have not been ruled between by anyone.
- No reading of any German commentary, case law or other source beyond the 32 deposited sections; the forks are the encoder's readings of the text alone.
- The public holidays of a place and year are an input to `the day that counts under section 193`; none is built in, and it is not applied to a limitation period (fork F1).
- The seats do not ask § 206, § 207, § 208, § 210, § 211, § 212(1) no. 2, § 213 or § 217; they are in the law layer and tested there.
- The figure for the other reading in each fork is a hand calculation where marked, not a run.
- The register has no cross-reference file or peer subject, so two of its rules were skipped by the validator.
- The texts are the site's reading versions on 2026-11-29 and may change with the next amending law.

## 13. Files

| file | what it is |
| --- | --- |
| `vj-*.l4, tests-independent.l4, tests-independent-other-readings.l4` | the twelve modules of section 3 |
| `check.sh, fetch-main-l4.sh, srcrefs.py` | copied from the `encoding-a-subject` skill's assets; `check.sh` runs every module on two builds, `srcrefs.py` checks the quotation lines |
| `encoding.json` | status `draft`, the `not_reviewed` note, the checks and the counts |
| `registers/fork-register.json` | the fork register of section 5 |
| `SOURCE-LICENSE.md` | the terms of the sources, as in the subject folder |
| `../../registers/source-bundle/` | the 32 sections and the Stand file, with `.meta.json` |


