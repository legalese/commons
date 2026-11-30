# NOTES: BGB standard terms (§§ 305 to 310), encoding `legalese-sonnet-5.5-standard-terms`

**Status, read on 2026-11-30: draft.**
One Sonnet 5.5 agent worked alone from a brief, on 2026-11-30.
No domain expert has read this encoding against the text.
The tests have expected values written by the encoder from the German text before each first run, and none was changed afterwards to match the code; every assertion passed on its first run, which is why section 7 also records a mutation check (three deliberate faults, each caught).
An independent test author and an adversarial reviewer are to come after this encoder and have not yet worked on it (section 9).
Every reading marked "Taken by the encoder; not ruled" below is the encoder's, and none is a legal ruling.
The file `encoding.json` says the same in its `not_reviewed` field.

## 1. Scope, seats and target

**Scope.**
Sections 305, 305a, 305b, 305c, 306, 306a, 307, 308, 309 and 310 of the Bürgerliches Gesetzbuch (inclusion of standard terms, individual agreements, surprising and unclear clauses, the consequences of non-inclusion and ineffectiveness, the ban on evasion, the review of content, the two lists of prohibited clauses, and the scope rules), as printed on gesetze-im-internet.de and read on 2026-11-30.
The sections are one shared unit: the Section ("Abschnitt 2, Gestaltung rechtsgeschäftlicher Schuldverhältnisse durch Allgemeine Geschäftsbedingungen") is the word the code comments use for §§ 305 to 310 together.
The input is a contract as a list of clauses, each with facts a witness could state (where the clause came from, what it does), and facts about the parties and about how the terms were shown to the other side.
The output, per clause, is whether the Section reaches it, whether it became part of the contract, whether an individual agreement takes its place, whether it is ineffective (and under which of §§ 307, 308 and 309), whether it binds, and, for the contract, what remains of it and which clauses fell away.
**Seats.**
Two, both persons to whom the law is applied.
The first and required one is the customer, the other party to the user of the terms: `ag-seat-customer.l4`, 7 questions.
The second is the user, the business that wrote the terms: `ag-seat-user.l4`, 3 questions; it calls the same law, and the mirror cases in `ag-cases-seat.l4` ask both seats the same facts.
No court or official has a seat; the court appears only as the evaluations the person gives (unreasonable disadvantage, unreasonable hardship) and the facts the person states.
**Target.**
The main compiler, build 98 or later; `check.sh` runs every module on two builds and compares the counts (section 7).
**The three readings to rule on first.**
A German-law reader should rule on three places before any other.
Fork F2: against an entrepreneur §§ 308 nos. 1 and 2 to 9 and 309 are off and § 307 decides on the person's evaluation; the encoding does not presume that a clause the lists name is unfair, and the reading that does is the one a court practice might take (the encoder read none).
Fork F9: where doubt remains after interpretation, the encoding tests the clause on the reading that burdens the user most; the clause with a prohibited reading under another reading is then effective as read.
Fork F5: where § 305(2) and (3) are off (a business contract, an employment contract) the Section gives no test for inclusion; the encoding lets the other party's agreement to the terms applying settle it, and leaves it open otherwise.
The first two move the answer for a whole class of clauses; the third decides whether the encoding answers at all.
The rest of the register is in section 5.
**Prefix and slug.**
The module prefix is `ag` (Allgemeine Geschäftsbedingungen).
The row is the second of the subject `bgb-1896`, beside the limitation row; the slug is the subject's, chosen there, and this row did not change the subject's descriptor.
The deposited wording of §§ 305 to 310 is the site's reading version of 2026-11-30, not the wording of the Neufassung of 2 January 2002; the Stand line is in `bgb-stand.txt`.

## 2. Sources

One file per section in `registers/source-bundle/` of the subject: `bgb-305.txt`, `bgb-305a.txt`, `bgb-305b.txt`, `bgb-305c.txt`, `bgb-306.txt`, `bgb-306a.txt`, `bgb-307.txt`, `bgb-308.txt`, `bgb-309.txt` and `bgb-310.txt`, with a `.meta.json` each; `bgb-stand.txt`, the site's metadata for the Code, was deposited by the limitation row and is read here unchanged.
Each section file was taken from the site's per-norm page on 2026-11-30, converted to one line per paragraph or list item, and compared with the title, text and footnote of the same section in the XML the site offers for the whole Code; the comparison found no difference (the check is recorded in each `.meta.json`, field `verified_how`).
A list item that the page splits into a title in brackets and a text is one line; the footnote of §§ 308 and 310 follows the line `Fußnote`.
The XML zip fetched on 2026-11-30 has the sha256 `8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3` and the unpacked file `2989f06f25f0a109e4ae7f9fe7a1583722bff852b00d2fd3277aa9c2a6f00c0b`, the same two hashes the limitation row recorded on 2026-11-29, so the Stand line is the same: "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226".
The per-norm pages carry no Stand line of their own, so what the encoding reads is the site's reading version on 2026-11-30, not the Reichsgesetzblatt or the Bundesgesetzblatt.
The terms of use were read again on 2026-11-30 and are in `SOURCE-LICENSE.md`; § 5(1) UrhG puts statutes outside copyright.
Nothing but the ten section pages, the site's XML for the Code, `robots.txt`, the imprint and § 5 UrhG was fetched; no commentary, no case law and no other site was read.
The requests were at least 20 seconds apart, with the User-Agent `legalese-commons-source-fetcher/1.0 (+https://github.com/legalese/commons)`, and `robots.txt` allows all.
The German is the only authoritative language; every English phrase in the modules is a gloss.
The conversion of the HTML is done by a script that is not deposited (it lives in the encoder's scratch folder); the check that makes it safe is the comparison with the XML, which is recorded, and `srcrefs.py`, which compares every quotation in the modules with the deposited file.

## 3. How the encoding is built

| module | what it holds | assertions |
| --- | --- | --- |
| `vj-nouns.l4`, `vj-law-fristen.l4` | copied unchanged from the limitation row (below): the counting of periods of §§ 187 to 193 | 0 |
| `ag-logic.l4` | three-valued helpers over MAYBE BOOLEAN: either, both, the opposite, any | 0 |
| `ag-nouns.l4` | the nouns: the kinds of counterparty and contract, how the terms were shown, the contract's subject, the facts of § 310(1a), what a clause can do (one constructor for each thing a number of §§ 308 and 309 lists), the clause, the contract, and the two answer types | 0 |
| `ag-law-scope.l4` | § 305(1), § 306a, § 310: what standard terms are, and which rule of the Section reaches which clause | 0 |
| `ag-law-inclusion.l4` | §§ 305(2) and (3), 305a, 305b, 305c: whether the terms came in, whether an individual agreement takes the clause's place, which reading of an unclear clause counts | 0 |
| `ag-law-307.l4` | § 307: the review of content, on the person's evaluations and the presumption of paragraph 2 | 0 |
| `ag-law-308.l4` | § 308: one function for each number | 0 |
| `ag-law-309.l4` | § 309: one function for each number and letter | 0 |
| `ag-law-effects.l4` | the stages put together: ineffective or not, binds or not, what becomes of a clause; § 306: what remains of the contract | 0 |
| `ag-seat-customer.l4` | the customer's 7 questions, each `@export` with `@desc` on every input | 0 |
| `ag-seat-user.l4` | the user's 3 questions | 0 |
| `ag-fixtures.l4` | builders for the tests | 0 |
| `ag-tests-scope.l4` | tests of what reaches a clause (§§ 305(1), 306a, 310) | 83 |
| `ag-tests-inclusion.l4` | tests of §§ 305(2) and (3), 305a, 305b, 305c | 60 |
| `ag-tests-309.l4` | tests of § 309, number by number | 125 |
| `ag-tests-308-307.l4` | tests of § 308, number by number, and of § 307 | 77 |
| `ag-tests-effects.l4` | tests of the stages together and of § 306 | 46 |
| `ag-cases-seat.l4` | the worked scenario asked through both seats | 80 |

**471 assertions in all, every one satisfied on every build the row was run with (section 7).**
The law is split along the statute's own structure; the seats call it and restate nothing.
**The stages are kept apart.**
Whether a clause became part of the contract (§§ 305 to 305c), whether an individual agreement takes its place (§ 305b) and whether it is ineffective (§§ 307 to 309) are three answers, each JUST TRUE, JUST FALSE or NOTHING.
A stage that the facts do not settle does not blank the others: in a business contract where the other party did not agree to the terms, inclusion is open and a clause that is ineffective under § 308 no. 1a is still known not to bind (the worked scenario, run D).
**NOTHING is not "no".**
Where a section turns on an evaluation the person has not given (every MAYBE BOOLEAN field of `ag-nouns.l4`), the answer is NOTHING.
"No number of §§ 308 or 309 lists the clause" is JUST FALSE at those numbers and never makes a clause effective, because § 308 says "insbesondere" and § 307 is open: a clause is answered "not ineffective" only when all three of §§ 307, 308 and 309 answer no, and § 307's answer needs the person's evaluation.
**Which section reaches which clause** is decided in `ag-law-scope.l4`, one function for each rule: § 308 nos. 1 and 2 to 9 and § 309 are off against an entrepreneur and a body of public law, and nos. 1a and 1b stay on; § 307 stays on unless the VOB/B is taken in as a whole or § 310(1a) applies; § 310(2) switches §§ 308 and 309 off for supply contracts clause by clause; § 310(3) no. 2 extends only § 305c(2), § 306 and §§ 307 to 309 to terms meant for one use only; § 310(4) takes the whole Section away from contracts in the field of inheritance, family and company law and from collective, works and service agreements.
**Period counting.**
The slice counts calendar periods in two places: "innerhalb von vier Monaten nach Vertragsschluss" (§ 309 no. 1) and a term that binds "länger als zwei Jahre" (no. 9 a).
Both use `the last day of a period of months` of `vj-law-fristen.l4`, which is § 187 and § 188 written out (the making of a contract is an event, so its day is not counted; a term starts at the beginning of a day, so that day counts); fork F19.
Every other period of the Section is a number the contract states and the encoding compares: 30 and 15 days (§ 308 nos. 1a and 1b), a notice period against one month (no. 9 c, fork F14), and months of a limitation period (no. 8 b ee and ff).
**Copied modules.**
The brief says to copy the limitation row's period module where the slice counts a period.
That module is two files in the limitation row, `vj-law-fristen.l4` (§§ 187 to 193) and `vj-nouns.l4` (the nouns it imports); `vj-law-period.l4` of that row is the limitation periods of §§ 194 to 202, which this slice does not use, and it was not copied.
Both files were copied byte for byte from `subjects/de/bgb-1896/encodings/legalese-sonnet-5.5/` at commit `c70407275af17f838626c7147b4dd49d82693b45` and are not edited:

| file | sha256 |
| --- | --- |
| `vj-nouns.l4` | `bcaac4cce0b5929a11a9a74cbe6e0f248a29d5644bb12ad9b5f26232b17f21ab` |
| `vj-law-fristen.l4` | `9b8a24433c7318153df723f3bbef0f612e51365614606cf2025cd7fb802b5044` |

The copy brings the limitation row's nouns with it (`Claim`, `Events` and others, 14 declarations that this row does not use); no name of this row is defined there, which the run of every module confirms.
It brings no limitation law.
**Inputs the seats ask.**
The seats take the contract as one record (with its list of clauses) and the number of the clause, because a contract is a list of clauses and the facts about each clause are the facts the person can state; they do not take one plain input per fact, as the limitation row's seats do.
The Interact form of Legalese Commons cannot ask a list of records, so this encoding has no form until the form can; the questions are written to be called through a deployed API with a JSON contract, and have not been deployed (section 9).

## 4. The coverage table

Every provision of the ten sections, as the text numbers it, has a row: each paragraph, each sentence a rule turns on, each number and letter of §§ 308 and 309, each limb of § 310, and each footnote.
The rows were made by reading the ten deposited files line by line, and the nouns and function names in the "where" column were checked against the modules (every backticked name below appears, spelled the same, in a module of this row; that check was run by script on 2026-11-30 over all 78 rows and the 22 fork entries, with no name missing).
Counts: **78 rows; 68 encoded, 3 inert, 7 out-of-scope, 0 deferred.**
The "tests" column names the test groups as the test files head them: the letters A to G are in `ag-tests-scope.l4`, H to L in `ag-tests-inclusion.l4`, M to O in `ag-tests-effects.l4`, and the groups headed by a number of § 308, § 307 or § 309 are in `ag-tests-308-307.l4` and `ag-tests-309.l4`; the "seat questions" column says which question gives the rule a place in an answer.
The reasons of the `inert` and `out-of-scope` rows are in the "where" column, in full.

| provision | what it is | disposition | where it is encoded, or why not | tests | seat questions |
| --- | --- | --- | --- | --- | --- |
| 305(1) s. 1 | Allgemeine Geschäftsbedingungen (what standard terms are) | encoded | scope: `the clause is standard terms under section 305(1)`, with `the clause counts as put forward by the user` for "stellt" (§ 310(3) no. 1 in a consumer contract) | A1 to A8 | every clause question |
| 305(1) s. 2 | what makes no difference (a separate part of the contract or in the deed, length, typeface, form of the contract) | inert | no fact of the encoding reads the place, length, typeface or form of a clause; a clause is standard terms by its origin alone, and the sentence says nothing else counts | A1 (nothing varies on them) | not asked |
| 305(1) s. 3 | terms negotiated in detail are not standard terms | encoded | scope: the input `the parties negotiated it in detail` (fork F4), read in `the clause is standard terms under section 305(1)` | A2, C1, N2 | every clause question |
| 305(2) intro, no. 1, no. 2, closing words | the steps that bring standard terms into the contract | encoded | inclusion: `the user pointed the other party to the terms as section 305(2) no. 1 requires`, `the user gave the other party the chance to read the terms as section 305(2) no. 2 requires`, `section 305(2) is met`; "nur dann" closes the list, so a missing step answers no | H1 to H3, I1, I2 | did this clause become part of my contract |
| 305(3) | advance agreement on terms for a type of transaction | encoded | inclusion: `section 305(3) is met` (fork F5b) | H4, I3 | did this clause become part of my contract |
| 305a intro, nos. 1, 2 a, 2 b, 3 | inclusion in special cases (transport tariffs, gazette terms, investment terms) | encoded | inclusion: `section 305a is met`, over the five-valued `Special case of section 305a` with the gazette and difficulty facts of no. 2 | H5, I4 | did this clause become part of my contract |
| 305b | Vorrang der Individualabrede | encoded | inclusion: `an individual agreement takes the place of the clause` (fork F11) | K1 to K3, N1 | does this clause bind me; what becomes of this clause |
| 305c(1) | surprising clauses are not part of the contract | encoded | inclusion: `section 305c(1) keeps the clause out of the contract`; whether a clause is so unusual is the person's evaluation (fork F13), NOTHING where not given | J1 to J4, J6, J10; cases run A clause 4, run D clause 4 | did this clause become part of my contract |
| 305c(2) | doubt in interpretation is resolved against the user | encoded | inclusion: `what the clause does once doubt is resolved against the user` (fork F9) | L1 to L5; 309 clause-level doubt tests; cases run A clause 5 | every clause question that tests the clause |
| 306(1) | the contract stays in force without the clauses that fell away | encoded | effects: `the statute takes the place of the clause`, `the numbers of the clauses that fell away`, `what remains of the contract` | O1, O2, O8, O9 | what remains of my contract; which clauses of my contract fell away |
| 306(2) | the statute takes the place of the clauses that fell away | encoded | effects: the answer `the statute takes the place of the clause`; which statutory provision fills a given gap is out of the deposit and is not encoded (next row) | N1 to N3, O2 | which clauses of my contract fell away |
| 306(2), the content of the statutory provisions | which statutory provision fills the gap | out-of-scope | what the statute says in place of a clause that fell away depends on the contract type (sale, services, lease, and so on) and on the provision at issue, none of which is in §§ 305 to 310; the encoding says that the statute takes the place and not what it says | none | not asked |
| 306(3) | the contract is ineffective as a whole if holding on to it is an unreasonable hardship | encoded | effects: `what remains of the contract`; the hardship is the person's evaluation (fork F20) | O3 to O7; cases run A | what remains of my contract |
| 306a | Umgehungsverbot | encoded | scope: `the clause is standard terms, or an arrangement that gets round the Section`; the person states that the clause is such an arrangement (fork F10) | C1, C2, J9, M9 | every clause question |
| 307(1) s. 1 | unreasonable disadvantage contrary to good faith | encoded | 307: `section 307 makes the clause ineffective`; the evaluation is the person's (fork F13) | § 307 group of tests-308-307 | is this clause ineffective; which sections make this clause ineffective |
| 307(1) s. 2 | lack of clarity as a ground of unreasonable disadvantage | encoded | 307: the evaluation `it is not clear and understandable, and that disadvantages the other party unreasonably`, reached by `section 307(1) sentence 2 reaches the clause` for every term | § 307 group of tests-308-307; E6 | is this clause ineffective |
| 307(2) intro | presumption "im Zweifel" | encoded | 307: `the presumption of section 307(2) holds` (fork F6) | § 307 group of tests-308-307 | is this clause ineffective |
| 307(2) nos. 1 and 2 | incompatible with basic ideas of the statutory rule; restriction of essential rights so that the purpose is endangered | encoded | 307: the two facts in `Fairness view`, which the person states; their comparison with the statutory rule is not made by the code | § 307 group of tests-308-307 | is this clause ineffective |
| 307(3) s. 1 | paragraphs 1 and 2 and §§ 308 and 309 reach only terms that depart from or supplement legal provisions | encoded | scope: `the clause departs from legal provisions or supplements them` gates `sections 308 nos. 1 and 2 to 9 and 309 reach the clause`, `section 308 nos. 1a and 1b reach the clause` and `section 307(1) sentence 1 and (2) reach the clause` (fork F1) | E6 | is this clause ineffective |
| 307(3) s. 2 | other terms can be ineffective under paragraph 1 sentence 2 with sentence 1 | encoded | scope: `section 307(1) sentence 2 reaches the clause` (fork F1) | E6; § 307 group | is this clause ineffective |
| 308 opening words | insbesondere unwirksam: the list is open | encoded | 308: `section 308 makes the clause ineffective`; a clause that no number lists answers JUST FALSE at § 308 and is still reviewed under § 307, so "no number matches" never answers "effective" | M2, M3; § 308 clause level | is this clause ineffective |
| 308 no. 1 | Annahme- und Leistungsfrist | encoded | 308: `section 308 no. 1 lists the effect`, with the exception for performance after the withdrawal period of § 355(1) and (2); § 355 itself is out of the deposit and not encoded | § 308 no. 1 | is this clause ineffective |
| 308 no. 1a | Zahlungsfrist | encoded | 308: `section 308 no. 1a lists the effect`: more than 30 days, user not a consumer, presumed unreasonable unless the user shows otherwise (fork F6) | § 308 nos. 1a and 1b; § 308 clause level | is this clause ineffective |
| 308 no. 1b | Überprüfungs- und Abnahmefrist | encoded | 308: `section 308 no. 1b lists the effect`: more than 15 days, same presumption | § 308 nos. 1a and 1b | is this clause ineffective |
| 308 no. 2 | Nachfrist | encoded | 308: `section 308 no. 2 lists the effect`, only a period "abweichend von Rechtsvorschriften" | § 308 nos. 2 to 4 | is this clause ineffective |
| 308 no. 3 | Rücktrittsvorbehalt | encoded | 308: `section 308 no. 3 lists the effect`; "dies gilt nicht für Dauerschuldverhältnisse" answers JUST FALSE (fork F8) | § 308 nos. 2 to 4 | is this clause ineffective |
| 308 no. 4 | Änderungsvorbehalt | encoded | 308: `section 308 no. 4 lists the effect`; reasonableness for the other party is the person's evaluation | § 308 nos. 2 to 4; M4, M5 | is this clause ineffective |
| 308 no. 5 a and b | Fingierte Erklärungen | encoded | 308: `section 308 no. 5 lists the effect`: listed unless both a reasonable period (a) and an undertaking to point out the meaning (b) | § 308 nos. 5 to 9 | is this clause ineffective |
| 308 no. 6 | Fiktion des Zugangs | encoded | 308: `section 308 no. 6 lists the effect`; "von besonderer Bedeutung" is the person's evaluation | § 308 nos. 5 to 9 | is this clause ineffective |
| 308 no. 7 a and b | Abwicklung von Verträgen | encoded | 308: `section 308 no. 7 lists the effect`; "unangemessen hoch" (remuneration, expenses) is the person's evaluation | § 308 nos. 5 to 9 | is this clause ineffective |
| 308 no. 8 a and b | Nichtverfügbarkeit der Leistung | encoded | 308: `section 308 no. 8 lists the effect`; whether the reservation is one no. 3 allows is no. 3's question about the same clause | § 308 nos. 5 to 9 | is this clause ineffective |
| 308 no. 9 a and b, aa and bb, closing words | Abtretungsausschluss | encoded | 308: `section 308 no. 9 lists the effect`: money claims (a), other rights (b) with the user's protectable interest and the other party's interests as evaluations; the two exceptions of the closing words (payment services framework contracts; pension benefits) | § 308 nos. 5 to 9 | is this clause ineffective |
| 308, footnote | Zur Anwendung vgl. § 34 BGBEG | out-of-scope | the footnote points to a provision of the Einführungsgesetz zum Bürgerlichen Gesetzbuche on the application of § 308 (to old contracts); that text is not in the deposit and was not read, and nothing in §§ 305 to 310 needs it; the encoding applies today's text to every contract | none | not asked |
| 309 opening words | auch soweit eine Abweichung zulässig ist: the lists need no evaluation | encoded | 309: `section 309 makes the clause ineffective`; the numbers answer without an evaluation, except no. 8 b dd, which names one ("unverhältnismäßig hoch") | § 309 clause level | is this clause ineffective |
| 309 no. 1 | Kurzfristige Preiserhöhungen | encoded | 309: `section 309 no. 1 lists the effect`; four months counted by `the last day of a period of months` (fork F19); the exception for continuing obligations (fork F8) | § 309 no. 1 | is this clause ineffective |
| 309 no. 2 a and b | Leistungsverweigerungsrechte | encoded | 309: `section 309 no. 2 a lists the effect`, `section 309 no. 2 b lists the effect`; § 320 itself is out of the deposit | § 309 nos. 2 to 4 | is this clause ineffective |
| 309 no. 3 | Aufrechnungsverbot | encoded | 309: `section 309 no. 3 lists the effect`; listed if the ban reaches undisputed or finally determined claims | § 309 nos. 2 to 4 | is this clause ineffective |
| 309 no. 4 | Mahnung, Fristsetzung | encoded | 309: `section 309 no. 4 lists the effect` | § 309 nos. 2 to 4 | is this clause ineffective |
| 309 no. 5 a and b | Pauschalierung von Schadensersatzansprüchen | encoded | 309: `section 309 no. 5 lists the effect`: the flat sum against the damage normally to be expected, and whether proof of lower loss is expressly allowed (numbers, no evaluation) | § 309 no. 5 | is this clause ineffective |
| 309 no. 6 | Vertragsstrafe | encoded | 309: `section 309 no. 6 lists the effect`, over the four triggers of `Penalty trigger` | § 309 no. 6 | is this clause ineffective |
| 309 no. 7 a and b, closing words | Haftungsausschluss bei Verletzung von Leben, Körper, Gesundheit und bei grobem Verschulden | encoded | 309: `section 309 no. 7 lists the effect` over five facts about whose fault is covered, with the carriage-terms exception (both letters) and the lottery exception (letter b); a limit for the user's own intent is not listed here and is not encoded (next row) | § 309 no. 7 | is this clause ineffective |
| 309 no. 7, the user's own intent | liability for the user's own intent | out-of-scope | the letters of no. 7 speak of the user's negligence and gross negligence and of the intent of its representative or assistant, and not of the user's own intent; whatever rule governs a limit on liability for the user's own intent is outside the deposit and was not read, so the encoding gives a clause that limits it no answer from no. 7 | none (a limit of liability for the user's intent alone answers JUST FALSE at no. 7) | not asked |
| 309 no. 8 a | Ausschluss des Rechts, sich vom Vertrag zu lösen | encoded | 309: `section 309 no. 8 a lists the effect`, with the exception for the carriage terms of no. 7 | § 309 no. 8 a | is this clause ineffective |
| 309 no. 8 b aa | Mängel: Ausschluss und Verweisung auf Dritte | encoded | 309: `section 309 no. 8 b aa lists the effect`, only in contracts on newly made things and work performance | § 309 no. 8 b aa | is this clause ineffective |
| 309 no. 8 b bb | Mängel: Beschränkung auf Nacherfüllung | encoded | 309: `section 309 no. 8 b bb lists the effect`: reduction and (outside building work) withdrawal must be expressly reserved | § 309 no. 8 b bb | is this clause ineffective |
| 309 no. 8 b cc | Mängel: Aufwendungen bei Nacherfüllung | encoded | 309: `section 309 no. 8 b cc lists the effect`; §§ 439(2) and (3) and 635(2) are out of the deposit | § 309 no. 8 b cc | is this clause ineffective |
| 309 no. 8 b dd | Mängel: Vorenthalten der Nacherfüllung | encoded | 309: `section 309 no. 8 b dd lists the effect`: the whole price first, or a part that is disproportionately high (the person's evaluation) | § 309 no. 8 b dd | is this clause ineffective |
| 309 no. 8 b ee | Mängel: Ausschlussfrist für Mängelanzeige | encoded | 309: `section 309 no. 8 b ee lists the effect`, with `the shortest period in months that letter b ff allows` (fork F15) | § 309 no. 8 b ee | is this clause ineffective |
| 309 no. 8 b ff | Mängel: Erleichterung der Verjährung | encoded | 309: `section 309 no. 8 b ff lists the effect`; §§ 438(1) no. 2 and 634a(1) no. 2 are a fact the person states (fork F16) | § 309 no. 8 b ff | is this clause ineffective |
| 309 no. 9 (opening words and closing words) | which contracts no. 9 reaches | encoded | 309: `section 309 no. 9 applies to the contract`: regular delivery or services by the user; not things sold together; not insurance | § 309 no. 9 | is this clause ineffective |
| 309 no. 9 a | a term that binds for more than two years | encoded | 309: `section 309 no. 9 a lists the effect`, with `the last day of a period of months` over 24 months (fork F19) | § 309 no. 9 a | is this clause ineffective |
| 309 no. 9 b | tacit extension | encoded | 309: `section 309 no. 9 b lists the effect` | § 309 no. 9 b | is this clause ineffective |
| 309 no. 9 c | notice period longer than one month | encoded | 309: `section 309 no. 9 c lists the effect` (fork F14) | § 309 no. 9 c | is this clause ineffective |
| 309 no. 10 a and b | Wechsel des Vertragspartners | encoded | 309: `section 309 no. 10 lists the effect`, only in contracts of sale, loan, services or work | § 309 nos. 10 to 15 | is this clause ineffective |
| 309 no. 11 a and b | Haftung des Abschlussvertreters | encoded | 309: `section 309 no. 11 lists the effect`; whether the liability goes beyond § 179 is the person's fact (fork F16) | § 309 nos. 10 to 15 | is this clause ineffective |
| 309 no. 12 a and b, closing words | Beweislast | encoded | 309: `section 309 no. 12 lists the effect` (any change to the other party's detriment) and `section 309 no. 12 b lists the effect` (with the exception for separately signed acknowledgements of receipt); "insbesondere" makes a) an example, so a) has no function of its own | § 309 nos. 10 to 15 | is this clause ineffective |
| 309 no. 13 a, b and c | Form von Anzeigen und Erklärungen | encoded | 309: `section 309 no. 13 a and b list the effect`, `section 309 no. 13 c lists the effect`, with `the strictness of a form` (fork F17) | § 309 nos. 10 to 15 | is this clause ineffective |
| 309 no. 14 | Klageverzicht | encoded | 309: `section 309 no. 14 lists the effect` | § 309 nos. 10 to 15 | is this clause ineffective |
| 309 no. 15 a and b | Abschlagszahlungen und Sicherheitsleistung | encoded | 309: `section 309 no. 15 lists the effect`, in contracts for work; §§ 632a(1), 650m(1) and (2) are out of the deposit, so "wesentlich höher" is the person's fact (fork F16) | § 309 nos. 10 to 15 | is this clause ineffective |
| 310(1) s. 1 | no § 305(2) and (3), § 308 nos. 1 and 2 to 9, § 309 against an entrepreneur or a body of public law | encoded | scope: `the terms are used against an entrepreneur or a body of public law`, `the steps of section 305(2) and (3) are required`, `sections 308 nos. 1 and 2 to 9 and 309 reach the clause`; nos. 1a and 1b are not named and stay on | E2 to E4, I5 to I9 | every clause question |
| 310(1) s. 2 | § 307(1) and (2) apply also to the clauses the lists name; customs and usages of commerce | encoded | scope and 307: `section 307(1) sentence 1 and (2) reach the clause` do not depend on the lists being on (fork F2); "angemessen Rücksicht" is an instruction to the person who evaluates, written into the descriptions of the fields (fork F13) | E2; § 307 group; cases run B clauses 3 and 6 | is this clause ineffective |
| 310(1) s. 3 | contracts that take in the VOB/B as a whole | encoded | scope: `section 310(1) sentence 3 takes section 307(1) and (2) and section 308 nos. 1a and 1b away`; whether the VOB/B is taken in as a whole is a fact | E5 | every clause question |
| 310(1a) s. 1 nos. 1 and 2 | financial transactions between businesses: §§ 307 and 308 nos. 1a and 1b off | encoded | scope: `section 310(1a) takes sections 307 and 308 nos. 1a and 1b away` (forks F7b; the two numbers have one condition, finding in section 8) | G1 to G9 | every clause question |
| 310(1a) the six transactions | Geschäfte: banking, financial services, securities, payment services, asset management, exchanges | encoded | nouns: `Kind of financial transaction`; the definitions in the Kreditwesengesetz and the other Acts are out of the deposit, so which transaction the contract is about is the person's fact (fork F16) | G1, G3, G9 | not asked on its own |
| 310(1a) the size test | großer Unternehmer | encoded | scope: `the number of the three size criteria met in a year`, `the other party is a large entrepreneur` (fork F7); the figures of § 267 HGB are the person's facts | F1 to F8 | not asked on its own |
| 310(1a) the listed bodies | Bundesbank, KfW, public debt agency, resolution agency, World Bank and similar | encoded | scope: the fact `one of the parties is a body named in sentence 4` (fork F7b); the five bodies are one fact, not five | G6, G7 | not asked on its own |
| 310(2) s. 1 and s. 2 | supply contracts with special customers; waste water disposal | encoded | scope: `section 310(2) takes sections 308 and 309 away from the clause`, clause by clause (fork F21); the ordinances on general conditions of supply are out of the deposit and the departure is the person's fact | E7 to E10 | every clause question |
| 310(3) opening words | consumer contracts: the Section applies with three changes | encoded | scope: `this is a consumer contract` (an entrepreneur and a consumer) | A8 | every clause question |
| 310(3) no. 1 | terms count as put forward by the entrepreneur | encoded | scope: `the clause counts as put forward by the user` (fork F12) | A5 to A7 | every clause question |
| 310(3) no. 2 | terms meant for one use only | encoded | scope: `section 310(3) no. 2 extends the later rules to the clause`; the reference to Art. 46b EGBGB is out of the deposit and not encoded (next row) | D1 to D3, E14, J8, K3, L4, M8, N3 | every clause question |
| 310(3) no. 2, Art. 46b EGBGB | the reference to Art. 46b of the Einführungsgesetz | out-of-scope | Art. 46b EGBGB is not in the deposit and was not read; no rule of §§ 305 to 310 depends on it | none | not asked |
| 310(3) no. 3 | accompanying circumstances in the evaluation of unreasonable disadvantage | inert | an instruction to whoever evaluates under § 307(1) and (2); the encoding does not make the evaluation (fork F13), so no rule reads it, and it is written into the description of the evaluation fields | none | not asked |
| 310(4) s. 1 | no application to inheritance, family and company law, collective, works and service agreements | encoded | scope: `the Section applies to this kind of contract` | B, C2, E11, K2, L3, N6 | every clause question |
| 310(4) s. 2 | employment contracts: the Section applies, § 305(2) and (3) do not; the labour-law particularities are weighed | encoded | scope: `the steps of section 305(2) and (3) are required` is false for an employment contract; "angemessen berücksichtigen" is an instruction to the person who evaluates and is not code (fork F13) | E12, I8 | every clause question |
| 310(4) s. 3 | collective agreements, works agreements and service agreements count as legal provisions for § 307(3) | inert | written into the description of the field `it departs from legal provisions or supplements them`, which the person answers against such agreements too; the encoding has no separate fact for it | none | not asked |
| 310, footnote | Zur Anwendung vgl. § 34 BGBEG | out-of-scope | the same footnote as for § 308: a provision of the Einführungsgesetz on the application of § 310, outside the deposit and not read | none | not asked |
| the definitions of consumer and entrepreneur | Verbraucher, Unternehmer | out-of-scope | the definitions of consumer and entrepreneur are outside this slice and outside the deposit and were not read; the repository's guide says to ask borrowed terms as facts (docs/ENCODING-GUIDE.md), so the person says which the other party is and whether the user is an entrepreneur (fork F16) | every test builds the kind of party | asked as facts |
| transitional law | which text governs a contract made before the present text | out-of-scope | the encoding applies today's text to every contract; the rules on older contracts (the Einführungsgesetz named in the footnotes) are not in the deposit, so the answer for a contract made years ago is the answer under today's text only; the sections changed over the years | none | not asked |

## 5. The fork register

Every reading below is the encoder's: **Taken by the encoder; not ruled.**
No domain expert has read it, no commentary or decision was read, and a reading marked "arguable" is one the text does not foreclose and the encoder did not look up.
The same entries are in `registers/fork-register.json`, which the validator of the fork-register schema accepted on 2026-11-30 (17 rules checked, 2 skipped because no peer file was given).
There are 22 entries: 18 resolved at encode (one reading taken, the other recorded and not run), 4 delegated to a fact the person states.
None is a field of an `Interpretation` record: the encoding has none, so the other readings of each fork are recorded here and not run, and no twin function runs them.
**The three that move the most answers are F2, F9 and F5**, and F13 is the one that decides how often the encoding answers at all.

### F1: Does a clause that merely repeats the law get the review of § 307, and how far?

Provisions: BGB § 307(3); BGB § 307(1); BGB § 307(2).
Where: `ag-law-307.l4`, `section 307 makes the clause ineffective`.
The text: "Die Absätze 1 und 2 sowie die §§ 308 und 309 gelten nur für Bestimmungen in Allgemeinen Geschäftsbedingungen, durch die von Rechtsvorschriften abweichende oder diese ergänzende Regelungen vereinbart werden. Andere Bestimmungen können nach Absatz 1 Satz 2 in Verbindung mit Absatz 1 Satz 1 unwirksam sein."

- **transparencyOnly** (taken): A clause that does not depart from legal provisions or supplement them is out of §§ 308 and 309 and of the substantive review of § 307(1) sentence 1 and (2); it can still be ineffective for lack of clarity (§ 307(1) sentence 2 with sentence 1). The person says whether the clause departs.
- **outsideSection307** (rejected: Sentence 2 of paragraph 3 says that "Andere Bestimmungen" can be ineffective under paragraph 1 sentence 2 with sentence 1: the transparency route is named for exactly these clauses.): A clause that merely repeats the law is outside § 307 altogether, lack of clarity included.
- **fullReviewForAll** (rejected: Sentence 1 of paragraph 3 says paragraphs 1 and 2 and §§ 308 and 309 apply "nur" to clauses that depart from legal provisions or supplement them.): Every clause gets the whole of § 307(1) and (2), whether or not it departs from the law.

Taken: **transparencyOnly**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The text of paragraph 3 gives the two sentences exactly this shape. What the text does not give is the test for "weicht ab oder ergänzt": that is the person's fact (`it departs from legal provisions or supplements them`), asked of each clause. A collective agreement counts as a legal provision for it (§ 310(4) sentence 3).
Divergence: observable; status: resolved.
Witness: ag-tests-scope.l4 E6 (a clause that does not depart: 308, 309 and 307(1) sentence 1 and (2) do not reach it, 307(1) sentence 2 does)
Witness: ag-tests-308-307.l4 group § 307 (a repeating clause: unfair substance and presumption do not make it ineffective; an unclear one does)
Note: Best case for outsideSection307: a clause that only restates the statute adds nothing to the contract, so there is nothing for a clarity review to protect; paragraph 3 sentence 2 is read as naming terms that depart in a way sentence 1 does not catch. The text does not say that; sentence 2 is the stronger reading of the words.

### F2: Against an entrepreneur, is a clause that § 309 would list presumed to disadvantage unreasonably under § 307?

Provisions: BGB § 310(1) sentence 1; BGB § 310(1) sentence 2; BGB § 307(1); BGB § 308; BGB § 309.
Where: `ag-law-307.l4`, `section 307 makes the clause ineffective`.
The text: "§ 307 Abs. 1 und 2 findet in den Fällen des Satzes 1 auch insoweit Anwendung, als dies zur Unwirksamkeit von in § 308 Nummer 1, 2 bis 9 und § 309 genannten Vertragsbestimmungen führt; auf die im Handelsverkehr geltenden Gewohnheiten und Gebräuche ist angemessen Rücksicht zu nehmen."

- **independentEvaluation** (taken): Against an entrepreneur or a body of public law, § 308 nos. 1 and 2 to 9 and § 309 are off, and § 307(1) and (2) decide on the person's evaluation and the facts of paragraph 2: the encoding does not infer unreasonable disadvantage from the fact that the same clause would be listed against a consumer. Where the evaluation is not given, the answer is open.
- **listedClauseIsPresumed** (arguable): A clause that § 308 nos. 1 and 2 to 9 or § 309 would list is presumed to disadvantage unreasonably under § 307, unless the user shows otherwise.

Taken: **independentEvaluation**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: Sentence 2 brings § 307 back "auch insoweit" for clauses the lists name; it does not say that a listed clause is presumed unfair, and the encoder read no commentary and no decision, so a presumption would be an addition to the text. The person who evaluates is told, in the field description, that the customs and usages of commerce are to be taken into account (the closing words of sentence 2).
Divergence: observable; status: resolved.
Witness: ag-cases-seat.l4 run B clause 3 (the set-off ban stands against the entrepreneur on a "fair" evaluation) and clause 6 (the liability limit falls by § 307 alone)
Witness: ag-tests-effects.l4 M6
Note: Best case for listedClauseIsPresumed: sentence 2 exists to stop the switch-off of §§ 308 and 309 from leaving a clause unreviewed, and the lists describe the clauses the legislature thought unfair; a review that ignored them would make the sentence idle. It would make the answer for a listed clause in a business contract JUST TRUE unless the user rebuts, in place of the person's evaluation. No twin function runs it.

### F3: Is a clause that is ineffective in only one part cut back to what is allowed, or does the whole clause fall?

Provisions: BGB § 306(1); BGB § 306(2).
Where: `ag-law-effects.l4`, `the statute takes the place of the clause`.
The text: "Sind Allgemeine Geschäftsbedingungen ganz oder teilweise nicht Vertragsbestandteil geworden oder unwirksam, so bleibt der Vertrag im Übrigen wirksam."

- **wholeClauseFalls** (taken): The unit that falls away is the clause: it is not part of the contract, or it is ineffective, as a whole, and the statute takes its place (§ 306(2)).
- **separablePartStays** (arguable): Where the words of a clause can be separated into a part that passes and a part that does not, the part that passes stays.
- **cutBackToAllowed** (arguable): An ineffective clause is cut back to the extent the law allows, and stays to that extent.

Taken: **wholeClauseFalls**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: Paragraph 1 speaks of the terms ("Allgemeine Geschäftsbedingungen ... ganz oder teilweise") and paragraph 2 says the content follows the statute "soweit" the terms are not part or are ineffective; nothing in the Section says that a clause is reduced to a permitted core, and the encoding has no input for a separable part. A person who wants the separable part treated as its own clause lists it as one.
Divergence: observable; status: resolved.
Witness: ag-tests-effects.l4 O2 and O9 (the clause that fell away is listed whole)
Note: The question is outside what the text says; it is registered because a reader will ask it. Best case for separablePartStays: "teilweise" in paragraph 1 is about the extent of non-inclusion or ineffectiveness, and a clause with two independent limbs, one prohibited, can fairly be taken as two terms. The encoding supports that by splitting the clause into two entries of the list.

### F4: What counts as a clause "im Einzelnen ausgehandelt"?

Provisions: BGB § 305(1) sentence 3.
Where: `ag-nouns.l4`, `Clause`, field `the parties negotiated it in detail`.
The text: "Allgemeine Geschäftsbedingungen liegen nicht vor, soweit die Vertragsbedingungen zwischen den Vertragsparteien im Einzelnen ausgehandelt sind."

- **personStatesForTheWholeClause** (taken): The person states, of each clause as a whole, whether the parties negotiated it in detail. The text gives no criterion (no word on whether the other party had a real chance to change it, or whether a clause saying "negotiated" is enough), and none is added.
- **clauseSplitByNegotiatedPart** (live): "Soweit" means a clause negotiated in part is standard terms for the rest; the clause is split into the part negotiated and the part not.

Taken: **personStatesForTheWholeClause**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The encoding has no way to split a clause by itself. The person can split it into two entries of the list, which is the second reading made by the input rather than by the code.
Divergence: observable; status: resolved.
Witness: ag-tests-scope.l4 A2 (negotiated in detail: not standard terms)
Witness: ag-tests-effects.l4 N2
Note: Best case for adding a criterion: a clause the user puts forward and will not change is not "ausgehandelt" whatever the contract says. The encoding states in the field description that the answer is a fact about what the parties did, and does not add the criterion.

### F5: How do the terms come into a business contract, where the steps of § 305(2) and (3) are switched off?

Provisions: BGB § 310(1) sentence 1; BGB § 310(4) sentence 2; BGB § 305(2).
Where: `ag-law-inclusion.l4`, `the terms came in by the rules of section 305`.
The text: "§ 305 Absatz 2 und 3, § 308 Nummer 1, 2 bis 9 und § 309 finden keine Anwendung auf Allgemeine Geschäftsbedingungen, die gegenüber einem Unternehmer, einer juristischen Person des öffentlichen Rechts oder einem öffentlich-rechtlichen Sondervermögen verwendet werden."

- **agreementOrOpen** (taken): Where the steps are off, the terms are part of the contract if the other party agreed to their applying (the last limb of § 305(2) and of § 305a); without that agreement the Section gives no test and the answer is open (NOTHING). The same for an employment contract (§ 310(4) sentence 2).
- **alwaysOpen** (live): Where the steps are off, the Section says nothing about inclusion and the answer is always open, even if the other party agreed.
- **includedUnlessRefused** (arguable): Terms the user put forward are part of a business contract unless the other party refused them.

Taken: **agreementOrOpen**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The Section stops requiring the steps of paragraph 2 and says nothing in their place; how a contract between businesses takes in terms is the general law of contract, outside the sections deposited. Agreement to the terms applying is the one limb of § 305(2) that no sensible law of contract drops, so the encoding lets agreement settle the answer to yes and leaves the rest open. It does not say a business contract takes terms in without agreement.
Divergence: observable; status: resolved.
Witness: ag-tests-inclusion.l4 I5 to I9 and J5 to J7
Witness: ag-cases-seat.l4 runs B and D
Note: Best case for alwaysOpen: agreement to terms applying is a fact about the formation of the contract, which this Section no longer governs; a reader who treats it as sufficient has imported a rule of formation. Best case for includedUnlessRefused: commercial practice; the text does not support it.

### F5b: Does an advance agreement under § 305(3) stand in for the steps of § 305(2) at the later contract?

Provisions: BGB § 305(3); BGB § 305(2).
Where: `ag-law-inclusion.l4`, `section 305(3) is met`.
The text: "Die Vertragsparteien können für eine bestimmte Art von Rechtsgeschäften die Geltung bestimmter Allgemeiner Geschäftsbedingungen unter Beachtung der in Absatz 2 bezeichneten Erfordernisse im Voraus vereinbaren."

- **standsInForTheSteps** (taken): An advance agreement for this type of transaction, made observing paragraph 2, makes the terms part of a later contract of that type without the steps being taken again.
- **stepsAtEveryContract** (rejected: The paragraph would then say nothing: the parties could always follow paragraph 2 at each contract. It says "im Voraus", which only has a point if the advance agreement is enough for the later contract.): Paragraph 3 only says the parties may agree in advance; the steps of paragraph 2 are still needed at each later contract.

Taken: **standsInForTheSteps**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The person states that the parties agreed in advance, for this type of transaction, that these terms apply, observing § 305(2); the encoding does not check what the advance agreement said.
Divergence: observable; status: resolved.
Witness: ag-tests-inclusion.l4 H4 and I3

### F6: What does "im Zweifel anzunehmen" give in § 307(2) and in § 308 nos. 1a and 1b?

Provisions: BGB § 307(2); BGB § 308 no. 1a; BGB § 308 no. 1b.
Where: `ag-law-307.l4`, `the presumption of section 307(2) holds`.
The text: "Eine unangemessene Benachteiligung ist im Zweifel anzunehmen, wenn eine Bestimmung"

- **rebuttablePresumption** (taken): Where the facts of paragraph 2 (or more than 30, or 15, days for the user who is not a consumer) hold, unreasonable disadvantage (or unreasonable length) is taken to be so, unless the user shows that it is not; where the user shows it, the answer is no. Without the facts, the person's evaluation decides.
- **evaluationAlwaysDecides** (live): "Im Zweifel" only guides a court that cannot decide; where the person has given an evaluation, that decides, and the presumption adds nothing.
- **irrebuttable** (rejected: "Im Zweifel" is a presumption of doubt, which is the opposite of a rule that cannot be answered.): The facts of paragraph 2, or the number of days, settle the question whatever the user shows.

Taken: **rebuttablePresumption**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: "Im Zweifel anzunehmen" is a presumption the user can rebut, and the encoding gives the user one field to say that it has. It does not weigh the user's showing.
Divergence: observable; status: resolved.
Witness: ag-tests-308-307.l4 group § 307 (a presumed view and a rebutted view) and group § 308 nos. 1a and 1b (31 days with the evaluation given as "not unreasonable": listed)
Note: Best case for evaluationAlwaysDecides: the person who evaluates has already weighed the clause, including the facts of paragraph 2; making the presumption override the evaluation puts the encoder's reading above the person's. The text speaks of doubt, and an evaluation given is no doubt. No twin function runs it.

### F7: Does "zwei der drei Merkmale" in each of the two years mean the same two in both years?

Provisions: BGB § 310(1a) sentence 3.
Where: `ag-law-scope.l4`, `the other party is a large entrepreneur`.
The text: "Ein Unternehmer ist als großer Unternehmer nach Satz 1 Nummer 2 anzusehen, wenn er in jedem der beiden Kalenderjahre vor dem Vertragsschluss zwei der drei folgenden Merkmale erfüllt hat:"

- **anyTwoInEachYear** (taken): In each of the two years at least two of the three criteria are met; they need not be the same two.
- **sameTwoInBothYears** (live): The same two criteria are met in both years.

Taken: **anyTwoInEachYear**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The words are "in jedem der beiden Kalenderjahre ... zwei der drei Merkmale": two of the three, in each year. The comparison with the commercial code's size classes is outside the deposit.
Divergence: observable; status: resolved.
Witness: ag-tests-scope.l4 F6 (employees and turnover in one year, turnover and balance sheet total in the other: large)

### F7b: Does a listed body as a party make § 310(1a) apply without the other conditions of sentence 1?

Provisions: BGB § 310(1a) sentence 4; BGB § 310(1a) sentence 1.
Where: `ag-law-scope.l4`, `section 310(1a) takes sections 307 and 308 nos. 1a and 1b away`.
The text: "Satz 1 ist auch anzuwenden, wenn die folgenden Stellen eine der beiden Vertragsparteien sind:"

- **listedBodyAloneIsEnough** (taken): With a listed transaction, a listed body as a party is enough: sentence 1 applies "auch", and the other conditions (an entrepreneur who carries out the transaction lawfully, a counterparty who can) need not hold.
- **otherConditionsStillApply** (live): Sentence 4 only widens the counterparty (a listed body counts like an entrepreneur); the rest of sentence 1 still has to hold.

Taken: **listedBodyAloneIsEnough**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: "Satz 1 ist auch anzuwenden, wenn ..." names one condition and no other; the first reading is the plain one. The sentence still needs "Verträge über Geschäfte nach Satz 2": a listed transaction.
Divergence: observable; status: resolved.
Witness: ag-tests-scope.l4 G6 and G7
Note: Finding: nos. 1 and 2 of sentence 1 have the same condition on "tätigen kann"; no. 2 only adds the size test, and a large entrepreneur is an entrepreneur, so no. 1 already reaches it (ag-tests-scope.l4 G9).

### F8: Where a number says "dies gilt nicht" or "es sei denn", does the number answer no or give no answer?

Provisions: BGB § 309 no. 1; BGB § 308 no. 3; BGB § 309 no. 9; BGB § 309 no. 12 b.
Where: `ag-law-309.l4`, `section 309 no. 1 lists the effect`.
The text: "dies gilt nicht bei Waren oder Leistungen, die im Rahmen von Dauerschuldverhältnissen geliefert oder erbracht werden;"

- **numberAnswersNo** (taken): The exception takes the effect out of the number: the number does not list it (JUST FALSE). § 307 can still review the clause.
- **numberGivesNoAnswer** (live): The exception leaves the clause to other rules, so the number gives no answer (NOTHING).

Taken: **numberAnswersNo**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The text states the exceptions as flat negatives ("gilt nicht", "es sei denn"), which docs/ENCODING-GUIDE.md (ruling N2) counts as the text's own no, so JUST FALSE. A NOTHING would also make every later aggregation open for any clause with an exception.
Divergence: observable; status: resolved.
Witness: ag-tests-309.l4 no. 1 (continuing obligation), no. 7 (carriage terms, lottery), no. 8 a
Witness: ag-tests-308-307.l4 no. 3 (continuing obligation)

### F9: Which reading does § 305c(2) choose, and is the clause tested on it?

Provisions: BGB § 305c(2); BGB § 310(3) no. 2.
Where: `ag-law-inclusion.l4`, `what the clause does once doubt is resolved against the user`.
The text: "Zweifel bei der Auslegung Allgemeiner Geschäftsbedingungen gehen zu Lasten des Verwenders."

- **readingBurdeningUserCounts** (taken): Where doubt remains after interpretation, the reading that burdens the user most counts, and §§ 307 to 309 test the clause as read that way. The person states whether doubt remains and gives both readings.
- **mostHostileToTheCustomer** (arguable): For the review, the clause is tested on the reading that burdens the other party most (the reading that would make it ineffective), so a clause with a prohibited reading is ineffective.
- **doubtAfterReview** (arguable): The doubt rule applies only after the content review, to what remains of the clause.

Taken: **readingBurdeningUserCounts**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The words put the burden of doubt on the user; for the other party in his own contract that is the reading that suits him. The text does not distinguish the individual contract from other proceedings, and the seat is the other party in his own contract, so the first reading is the one that answers his question. The person, not the code, says whether doubt remains.
Divergence: observable; status: resolved.
Witness: ag-cases-seat.l4 run A clause 5 with and without doubt (one month's notice binds; three months is ineffective under § 309 no. 9 c)
Witness: ag-tests-309.l4 (doubt tests at the clause level)
Witness: ag-tests-inclusion.l4 L1 to L5
Note: Best case for mostHostileToTheCustomer: if doubt were resolved only in the other party's favour, a clause could escape the lists by being unclear, which § 307(1) sentence 2 is there to stop; a review of the clause as read against the other party closes that gap. The encoding closes it differently, through the transparency evaluation of § 307, which the person gives. No twin function runs the other reading.

### F10: What does § 306a make of an arrangement that gets round the Section?

Provisions: BGB § 306a.
Where: `ag-law-scope.l4`, `the clause is standard terms, or an arrangement that gets round the Section`.
The text: "Die Vorschriften dieses Abschnitts finden auch Anwendung, wenn sie durch anderweitige Gestaltungen umgangen werden."

- **treatedAsStandardTerms** (taken): The arrangement is treated as standard terms for every rule of the Section (inclusion, individual agreements, surprise, doubt, review).
- **contentRulesOnly** (live): The arrangement is reviewed under §§ 307 to 309 only; the rules on inclusion do not apply to it.

Taken: **treatedAsStandardTerms**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: "Die Vorschriften dieses Abschnitts" is the whole Section. The person states whether the clause is such an arrangement; what makes one is not in the text.
Divergence: observable; status: resolved.
Witness: ag-tests-scope.l4 C1 and C2
Witness: ag-tests-inclusion.l4 J9
Witness: ag-tests-effects.l4 M9

### F11: Is a clause that an individual agreement takes the place of "not part" or "ineffective" for § 306?

Provisions: BGB § 305b; BGB § 306(2).
Where: `ag-law-inclusion.l4`, `an individual agreement takes the place of the clause`.
The text: "Individuelle Vertragsabreden haben Vorrang vor Allgemeinen Geschäftsbedingungen."

- **displacedNotFallenAway** (taken): The clause gives way to the agreement; it is neither "nicht Vertragsbestandteil" nor "unwirksam", so § 306(2) does not fill its place: the agreement says what governs.
- **treatedAsNotPart** (live): To the extent of the conflict the clause is not part of the contract, and the statute fills any gap.

Taken: **displacedNotFallenAway**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: "Vorrang" is a rule of priority, not of non-inclusion or invalidity. The summary has its own value (`an individual agreement takes its place`) so a reader can see it.
Divergence: observable; status: resolved.
Witness: ag-tests-effects.l4 N1 and O8

### F12: Which clauses count as put forward in a consumer contract, and which rules reach terms meant for one use only?

Provisions: BGB § 310(3) no. 1; BGB § 310(3) no. 2.
Where: `ag-law-scope.l4`, `the clause counts as put forward by the user`.
The text: "1. Allgemeine Geschäftsbedingungen gelten als vom Unternehmer gestellt, es sei denn, dass sie durch den Verbraucher in den Vertrag eingeführt wurden;"

- **textAsWritten** (taken): In a contract between an entrepreneur and a consumer the terms count as put forward by the entrepreneur unless the consumer introduced them (no. 1). Pre-formulated conditions meant for one use only are reached by § 305c(2), § 306 and §§ 307 to 309 and by no other rule (no. 2), to the extent the consumer could not influence their content because of the pre-formulation; no. 2 asks nothing about who put them forward.
- **noTwoNeedsUserToPutForward** (live): No. 2 also needs that the entrepreneur put the conditions forward, by the deeming of no. 1.

Taken: **textAsWritten**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: No. 2 names its conditions and puts the rest into the word "soweit"; a consumer who introduced a term into the contract could influence it, which the "soweit" already covers.
Divergence: observable; status: resolved.
Witness: ag-tests-scope.l4 A5 to A7 and D1 to D3
Witness: ag-tests-inclusion.l4 J8 and K3

### F13: Who makes the evaluations the sections turn on ("unangemessen", "ungewöhnlich", "sachlich gerechtfertigt", "zumutbar", "unzumutbare Härte")?

Provisions: BGB § 307(1); BGB § 305c(1); BGB § 308 nos. 1 to 4, 6, 7, 9; BGB § 309 no. 8 b dd; BGB § 306(3).
Where: `ag-nouns.l4`, `Fairness view` and the MAYBE BOOLEAN fields of `What a clause does` and `Clause`.
The text: "wenn sie den Vertragspartner des Verwenders entgegen den Geboten von Treu und Glauben unangemessen benachteiligen."

- **personGivesTheEvaluation** (taken): Each such evaluation is an input (MAYBE BOOLEAN): JUST TRUE or JUST FALSE where the person gives it, NOTHING where not; where a rule turns on an evaluation not given, the answer is NOTHING, never "no". The seat is the person who holds the contract and asks whether the clause binds; the court's evaluation appears as the answer the person gives or expects.
- **encoderEvaluates** (rejected: The text gives no criterion beyond the examples of § 307(2) and the numbers of §§ 308 and 309, and the repository's CLAUDE.md says a judgment the law hands to someone else is answered conditionally, never guessed.): The encoder decides what is unreasonable from the clause's attributes.

Taken: **personGivesTheEvaluation**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The slice file asks for the evaluation to be taken as an input where a number is a bare evaluation. Listed numbers that need no evaluation (e.g. § 309) answer without one.
Divergence: observable; status: resolved.
Witness: ag-tests-308-307.l4 (evaluation given yes, no and not given for nos. 1, 1a, 1b, 2, 3, 4, 6, 7, 9 and for § 307)
Witness: ag-tests-effects.l4 M3, M4
Note: In a consumer contract the circumstances that accompany the making of the contract are also to be weighed (§ 310(3) no. 3), and against an entrepreneur the customs and usages of commerce (§ 310(1) sentence 2); both are instructions to the person who evaluates, written into the descriptions of the fields, not code.

### F14: When is a notice period given in weeks or days "länger als einen Monat"?

Provisions: BGB § 309 no. 9 c; BGB § 188(2).
Where: `ag-law-309.l4`, `section 309 no. 9 c lists the effect`.
The text: "c) eine zu Lasten des anderen Vertragsteils längere Kündigungsfrist als einen Monat vor Ablauf der zunächst vorgesehenen Vertragsdauer;"

- **longestMonth** (taken): A period of 31 days or fewer, or four weeks or fewer, is not longer than a month; 32 days or more, or five weeks or more, is. A period in months is compared as a number of months.
- **thirtyDays** (live): A month is 30 days: 31 days is already longer.
- **byTheCalendar** (arguable): The comparison is made by the calendar from the end of the term (counting back), so the same number of days can be longer than a month at one end of the year and not at another.

Taken: **longestMonth**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: A period of days counts as longer than a month only where it is longer than any month; this never calls a clause ineffective that a calendar count would pass, and the person who wants the calendar count states the period in months.
Divergence: observable; status: resolved.
Witness: ag-tests-309.l4 no. 9 c (28, 30, 31, 32 days; 4 and 5 weeks)
Note: Best case for thirtyDays: "ein Monat" is often counted as 30 days where the Code gives no better count; best case for byTheCalendar: § 188(2) counts a month by the calendar. the deposited §§ 187 to 193 count forward from an event or a start, and the encoding reads no rule there for counting back from the end of a term, so it does not.

### F15: What is "die nach dem Doppelbuchstaben ff zulässige Frist" in § 309 no. 8 b ee?

Provisions: BGB § 309 no. 8 b ee; BGB § 309 no. 8 b ff.
Where: `ag-law-309.l4`, `the shortest period in months that letter b ff allows`.
The text: "ee) (Ausschlussfrist für Mängelanzeige) der Verwender dem anderen Vertragsteil für die Anzeige nicht offensichtlicher Mängel eine Ausschlussfrist setzt, die kürzer ist als die nach dem Doppelbuchstaben ff zulässige Frist;"

- **shortestPermittedLimitationPeriod** (taken): The shortest period ff allows: where § 438(1) no. 2 or § 634a(1) no. 2 applies, the statutory limitation period (ff allows no easing there); in other cases twelve months (ff allows no period of less than a year from the statutory start).
- **alwaysOneYear** (live): One year in every case.
- **statutoryAlways** (live): The statutory limitation period in every case.

Taken: **shortestPermittedLimitationPeriod**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: "Zulässig" refers to what letter ff allows, and ff allows two different floors in its two cases. The statutory period in months, and whether the building case applies, are facts the person gives.
Divergence: observable; status: resolved.
Witness: ag-tests-309.l4 no. 8 b ee (6, 12, 18 months, no building case; 24 and 60 months, building case)

### F16: Are the sections that §§ 308 and 309 refer to encoded, or are the references facts?

Provisions: BGB § 309 no. 11 b; BGB § 309 no. 15; BGB § 309 no. 8 b cc; BGB § 308 no. 1; BGB § 310(1a).
Where: `ag-nouns.l4`, `What a clause does`: nos. 8 b bb and cc, 11 b, 15; `Contract`: VOB/B, § 310(1a) facts.
The text: "b) im Falle vollmachtsloser Vertretung eine über § 179 hinausgehende Haftung"

- **personSaysWhetherItGoesBeyond** (taken): The facts that depend on a section outside the deposit (§ 179, §§ 320, 355, 438, 439, 632a, 634a, 635, 650m BGB; §§ 267 HGB; the supply ordinances; the VOB/B; the lists of the Kreditwesengesetz and other Acts) are inputs: the person says whether the clause goes beyond § 179, whether the instalments are substantially higher than those of § 632a(1) and § 650m(1), and so on.
- **encodeThoseSections** (rejected: They are outside the sections of this slice and outside the deposit; encoding them from memory would add text nobody deposited.): Encode the other sections too.

Taken: **personSaysWhetherItGoesBeyond**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: Outside the deposit, so asked as facts (docs/ENCODING-GUIDE.md: ask borrowed terms as facts). The definitions of consumer and entrepreneur are outside the deposit and are asked the same way.
Divergence: observable; status: resolved.
Witness: ag-tests-309.l4 no. 11 and no. 15
Witness: ag-tests-scope.l4 F and G

### F17: What is the order of strictness of the forms in § 309 no. 13?

Provisions: BGB § 309 no. 13 a; BGB § 309 no. 13 b.
Where: `ag-law-309.l4`, `the strictness of a form`.
The text: "b) an eine strengere Form als die Textform in anderen als den in Buchstabe a genannten Verträgen oder"

- **fourRanks** (taken): No form, text form, written form, notarial recording or stricter, in that order; letter a lists a form above written form in a contract that needs notarial recording; letter b lists a form above text form in any other contract.
- **electronicFormBetween** (arguable): The electronic form with a qualified signature is a rank of its own between written form and notarial recording.

Taken: **fourRanks**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The number itself uses the three words "schriftliche Form", "Textform" and "notarielle Beurkundung"; the sections that define the forms are outside the deposit and were not read, so the order is the one the number uses.
Divergence: observable; status: resolved.
Witness: ag-tests-309.l4 no. 13

### F19: How are the two years of § 309 no. 9 a and the four months of no. 1 counted?

Provisions: BGB § 309 no. 1; BGB § 309 no. 9 a; BGB § 187; BGB § 188.
Where: `ag-law-309.l4`, `section 309 no. 1 lists the effect`, `section 309 no. 9 a lists the effect`.
The text: "a) eine den anderen Vertragsteil länger als zwei Jahre bindende Laufzeit des Vertrags,"

- **eventAndStartOfDay** (taken): Four months "nach Vertragsschluss": the making of the contract is an event, so its day is not counted (§ 187(1)) and the period ends with the matching day of the fourth month (§ 188(2), (3)); delivery on that day is still "innerhalb". Two years of a term: the term starts at the beginning of a day, so that day counts (§ 187(2)) and the two years end with the day before the matching day two years on. The sibling limitation row's `the last day of a period of months` does the counting.
- **termFromTheContract** (live): The two years are counted from the making of the contract, not from the start of the term.

Taken: **eventAndStartOfDay**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: The text speaks of the "Laufzeit" that binds the other party, which runs from the day it starts; a term that starts later than the contract is counted from its start. The person gives the day it starts and the last day it binds.
Divergence: observable; status: resolved.
Witness: ag-tests-309.l4 no. 1 (1 July 2026; 29 February 2024) and no. 9 a (31 December 2027; 14 March 2028; 28 February 2026)

### F20: How does the hardship of § 306(3) settle the contract where some clauses are still open?

Provisions: BGB § 306(3); BGB § 306(2).
Where: `ag-law-effects.l4`, `what remains of the contract`.
The text: "(3) Der Vertrag ist unwirksam, wenn das Festhalten an ihm auch unter Berücksichtigung der nach Absatz 2 vorgesehenen Änderung eine unzumutbare Härte für eine Vertragspartei darstellen würde."

- **personGivesHardshipAndItDecides** (taken): The person gives the evaluation; it matters only if at least one clause has fallen away (otherwise there is no change under paragraph 2 to weigh); if it is yes the contract is ineffective as a whole even where other clauses are not yet settled; if it is no, open clauses leave the contract's fate open; if not given and a clause fell away, the answer is open.
- **onlyWhenEveryClauseIsSettled** (live): The hardship is weighed only when every clause is settled.

Taken: **personGivesHardshipAndItDecides**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: A hardship evaluation that says the contract cannot be held to makes the open clauses moot. The text does not say the weighing waits.
Divergence: observable; status: resolved.
Witness: ag-tests-effects.l4 O3 to O7
Witness: ag-cases-seat.l4 run A (hardship yes, no, not given)

### F21: Is "soweit" in § 310(2) read clause by clause or for the whole contract?

Provisions: BGB § 310(2) sentence 1; BGB § 310(2) sentence 2.
Where: `ag-law-scope.l4`, `section 310(2) takes sections 308 and 309 away from the clause`.
The text: "soweit die Versorgungsbedingungen nicht zum Nachteil der Abnehmer von Verordnungen über Allgemeine Bedingungen für die Versorgung von Tarifkunden mit elektrischer Energie, Gas, Fernwärme und Wasser abweichen."

- **clauseByClause** (taken): "Soweit" is read clause by clause: §§ 308 and 309 are off for a clause that does not depart to the customers' detriment from the ordinances and on for a clause that does. The person says it of each clause.
- **wholeContract** (live): If any supply term departs to the customers' detriment, §§ 308 and 309 apply to all the terms of the contract.

Taken: **clauseByClause**. Taken by the encoder; not ruled (2026-11-30; no domain expert has reviewed it).
Why: "Soweit" is "to the extent that"; the sentence limits the switch-off to the part of the terms that does not depart.
Divergence: observable; status: resolved.
Witness: ag-tests-scope.l4 E7 to E10

## 6. The answer table: what the seats ask and what they give

Every question takes the contract as one record, `Contract`, and the number of one clause (except the two that are about the whole contract).
The record holds who the other party is (a consumer, an entrepreneur, a body of public law), whether the user is an entrepreneur and whether it is a consumer, the kind of contract, the day it was made, whether it takes in the VOB/B as a whole, what the contract is about, the facts for § 310(1a), how the terms were shown to the other party, an evaluation of unreasonable hardship (§ 306(3), `MAYBE BOOLEAN`), and the list of clauses.
Each clause holds where it came from (pre-formulated for many contracts, put forward by the user, introduced by the other party, negotiated in detail, meant for one use only), whether it gets round the Section, whether an individual agreement conflicts with it, whether it is so unusual that the other party need not have expected it (`MAYBE BOOLEAN`), whether doubt remains after interpretation, what it does on the usual reading and on the reading that burdens the user most (each a list of the things §§ 308 and 309 list), and the fairness view of § 307 (`MAYBE BOOLEAN` fields for the evaluations, plain booleans for the two facts of § 307(2) and for the user's showing that the presumption does not hold).
The `@desc` of each exported input says this in plain words.

| question (`@export`) | seat | what it gives | it gives no answer (`NOTHING`, or the last constructor) when |
| --- | --- | --- | --- |
| `does this clause bind me` | customer | yes only if the clause is part of the contract, no individual agreement takes its place and it is not ineffective under §§ 307 to 309; no if it is not part, is displaced or is ineffective | inclusion is open and nothing else settles it; an evaluation the person has not given decides it; the Section does not reach the clause (it was negotiated in detail, the user did not put it forward, the kind of contract is one § 310(4) leaves out); no clause has that number |
| `did this clause become part of my contract` | customer | yes if the steps of § 305(2) (or § 305(3), § 305a) were taken and § 305c(1) does not keep the clause out; no if a step is missing or the clause is surprising | § 305(2) and (3) are off (business contract, employment contract) and the other party did not agree to the terms applying; the person has not said whether the clause is so unusual; the Section does not reach the clause, which is no answer and not a "no" |
| `is this clause ineffective` | customer | yes if any of §§ 307, 308, 309 makes it ineffective; no only if all three say no | an evaluation the person has not given decides it (§ 307 needs one unless a presumption or a listed number settles it); the Section does not reach the clause |
| `which sections make this clause ineffective` | customer | the list of those sections ("section 307", "section 308", "section 309"), empty if none | never: a section whose answer is open, or that does not reach the clause, is left out of the list and not put in it |
| `what becomes of this clause` | customer | the first stage at which the clause fails, or that it passes: the Section does not reach it; not part of the contract; an individual agreement takes its place; ineffective under § 307, 308 or 309; part of the contract and passes the review; passes the review but inclusion is open; the facts do not settle it | the last constructor |
| `what remains of my contract` | customer | the contract stays as it is (no clause fell away); stays in force without the clauses that fell away and the statute takes their place; ineffective as a whole because holding on to it would be an unreasonable hardship; the facts do not settle it | a clause is still open and the hardship evaluation is not yes; a clause fell away and the hardship evaluation was not given |
| `which clauses of my contract fell away` | customer | the numbers of the clauses that are not part of the contract or are ineffective | never: a clause whose fate is open is left out of the list |
| `will this clause of my terms bind the other party` | user | the same as `does this clause bind me`, asked by the user about its own terms | the same |
| `which sections could bring this clause of my terms down` | user | the same as `which sections make this clause ineffective` | the same |
| `what will remain of my contract` | user | the same as `what remains of my contract` | the same |

Two things this table does not show, and the next sections do.
The answers `NOTHING` and "the facts given do not settle it" are the encoding saying that the facts or the evaluation are not given, and they are the right answer, not an error; the worked scenario (section 10) has runs that end there.
The sections 307, 308 and 309 are asked as three separate stages, so a clause can fail one and pass another, and the list says which.

## 7. Checks run

**Target.**
The encoding is written for the `main` compiler, build 98 or later.
No module uses a section `GIVEN`, `REFUSE`, `YMD`, a set, `TYPICALLY` or an opaque `DECLARE`, which build 98 does not read.
**What `check.sh` does and how it was run.**
`check.sh` (copied from the limitation row; only its table of expected failures was edited, to say that every module of this row is expected to have none) runs every module with the installed `l4` and again with a `main` build, and compares four counts for each module.
It was run twice on 2026-11-30, from this folder, with `XDG_DATA_HOME` pointing at an empty folder (so that a library left in the user's data store cannot decide a run) and `L4_MAIN_TIMEOUT=1200`.
The default of 300 seconds is too short here: with the machine busy, the scenario file `ag-cases-seat.l4` needs about 160 seconds, because every run type-checks the whole import closure again, and `check.sh` runs each module twice.
The installed `l4` is `~/.local/bin/l4`, which prints `dev` for its version (a build from a working tree), sha256 `247377a643a185ea8fb1dee4de9b0266621fc6df622f182a3f1e957338d66b69`.
**Run 1: the installed build against the newest cached `main` build (1.6.112).**
The proxy variables pointed at a dead address so that the lookup of the newest release failed and `check.sh` used the build already cached, which it said on its error output: `fetch-main-l4: warning: could not look up the newest release (network failure?); using the newest build already cached, l4-ide-build-112. It may not be the newest main build.`
The build is `1.6.112 (main, e4f4bf3, 2026-11-18)`, sha256 `cfdcaff3a333b084a2d7a9dc930892eea1c155cd2d20552146dede0c1cce8527`.
Exit status 0.

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
ag-cases-seat.l4                               0        80       0        0         0 |      0        80       0        0  same
ag-fixtures.l4                                 0         0       0        0         0 |      0         0       0        0  same
ag-law-307.l4                                  0         0       0        0         0 |      0         0       0        0  same
ag-law-308.l4                                  0         0       0        0         0 |      0         0       0        0  same
ag-law-309.l4                                  0         0       0        0         0 |      0         0       0        0  same
ag-law-effects.l4                              0         0       0        0         0 |      0         0       0        0  same
ag-law-inclusion.l4                            0         0       0        0         0 |      0         0       0        0  same
ag-law-scope.l4                                0         0       0        0         0 |      0         0       0        0  same
ag-logic.l4                                    0         0       0        0         0 |      0         0       0        0  same
ag-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
ag-seat-customer.l4                            0         0       0        0         0 |      0         0       0        0  same
ag-seat-user.l4                                0         0       0        0         0 |      0         0       0        0  same
ag-tests-308-307.l4                            0        77       0        0         0 |      0        77       0        0  same
ag-tests-309.l4                                0       125       0        0         0 |      0       125       0        0  same
ag-tests-effects.l4                            0        46       0        0         0 |      0        46       0        0  same
ag-tests-inclusion.l4                          0        60       0        0         0 |      0        60       0        0  same
ag-tests-scope.l4                              0        83       0        0         0 |      0        83       0        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
TOTAL (19 modules)                             0       471       0        0           |      0       471       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

**Run 2: the installed build against `main` build 98, `L4_MAIN_BUILD=98`, no `L4_MAIN`.**
The build is `1.6.98 (main, 7689b0d, 2026-10-19)`, sha256 `82ea44addf093ea4dd84c4e4416184920857ca9c762c5b31feed20541c20263e`, the build the brief names as the minimum.
Exit status 0.

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
ag-cases-seat.l4                               0        80       0        0         0 |      0        80       0        0  same
ag-fixtures.l4                                 0         0       0        0         0 |      0         0       0        0  same
ag-law-307.l4                                  0         0       0        0         0 |      0         0       0        0  same
ag-law-308.l4                                  0         0       0        0         0 |      0         0       0        0  same
ag-law-309.l4                                  0         0       0        0         0 |      0         0       0        0  same
ag-law-effects.l4                              0         0       0        0         0 |      0         0       0        0  same
ag-law-inclusion.l4                            0         0       0        0         0 |      0         0       0        0  same
ag-law-scope.l4                                0         0       0        0         0 |      0         0       0        0  same
ag-logic.l4                                    0         0       0        0         0 |      0         0       0        0  same
ag-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
ag-seat-customer.l4                            0         0       0        0         0 |      0         0       0        0  same
ag-seat-user.l4                                0         0       0        0         0 |      0         0       0        0  same
ag-tests-308-307.l4                            0        77       0        0         0 |      0        77       0        0  same
ag-tests-309.l4                                0       125       0        0         0 |      0       125       0        0  same
ag-tests-effects.l4                            0        46       0        0         0 |      0        46       0        0  same
ag-tests-inclusion.l4                          0        60       0        0         0 |      0        60       0        0  same
ag-tests-scope.l4                              0        83       0        0         0 |      0        83       0        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
TOTAL (19 modules)                             0       471       0        0           |      0       471       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

**How to read the two outputs.**
Every module has the same four counts on `main` as on the installed build ("same").
That rules out a module `main` rejects and a difference an assertion shows; it does not see a different trace outcome (this row has no `#TRACE`), or a difference that no assertion exercises.
The modules with 0 assertions are the law and the nouns, the seat modules and the fixtures: they are checked by being imported and run by the test files and by `l4 run` accepting them with no error.
**`srcrefs.py check --strict`** over the nouns module and every law module of this row, against the section files they quote: srcrefs check: 267 src: lines, 103 runs, 126 locators, 0 problems. Every top-level definition in those modules has an `@ref` directly above it (checked by script on 2026-11-30: 103 definitions, none without one).
Strict mode makes each `@ref` locator reach exactly the lowest and the highest quoted line of its block, so a citation that is too wide or too narrow is a finding.
**The mutation check.**
All of the tests passed on their first run, so the passing says nothing yet about whether the tests could fail.
On 2026-11-30 a copy of the row folder was edited, one fault per run, and the test file that covers each edit was run on build 98:

| fault put into a scratch copy | the test file that covers it | satisfied | failed |
| --- | --- | --- | --- |
| `ag-law-309.l4`, no. 1: `due AT MOST (...)` changed to `due LESS THAN (...)` (an edge: delivery exactly on the last day of the four months) | `ag-tests-309.l4` (122 assertions then; three more were added after) | 120 of 122 | 2 |
| `ag-law-scope.l4`, `section 308 nos. 1a and 1b reach the clause`: the condition that the VOB/B as a whole has not switched them off removed | `ag-tests-scope.l4` | 82 of 83 | 1 |
| `ag-law-308.l4`, no. 1a: `days GREATER THAN 30` changed to `days GREATER THAN 31` (an edge: exactly 31 days) | `ag-tests-308-307.l4` | 74 of 77 | 3 |

Each fault was caught by the tests whose expected values had been written for that edge, and the scratch copy was deleted afterwards; the three edits are the whole of the experiment and can be repeated from this table.
It is not a mutation-testing run over the code, which this row has not had: three faults show that the tests can fail at an edge, not that they find every defect.
**Why there is no file of tests meant to fail.**
The brief's recipe keeps tests that the text does not satisfy in their own file.
This row has none: the expected values come from the German text, not from a table the law does not meet, so every module is expected to have zero failed assertions (`check.sh` says so in `expected_failed`), and `encoding.json` lists no `expected_red`.

## 8. What the tests found

**No assertion failed on its first run.**
Every expected value was written from the German text before the module was first run, and none was changed afterwards: scope 83, inclusion 60, § 309 122, §§ 308 and 307 77, stages and § 306 46, the scenario 59 (the 21 mirror assertions through the user's seat and 3 on the scenario's term were added later and are in the totals of section 3).
That is a statement about the encoder's own reading, written by the same hand as the code, and it is not evidence that the reading is right.
The independent test pass is where disagreement is expected, and it has not been done (section 9).
**What came out of writing the tests against the text, in the order it was met.**

1. **§ 310(1a) sentence 1, nos. 1 and 2, share one condition.**
   No. 1 reaches "einem Unternehmer, der solche Geschäfte am Ort seines Sitzes oder einer Niederlassung auch als Erbringer der vertragstypischen Leistung rechtmäßig gewerbsmäßig tätigen kann"; no. 2 reaches "einem großen Unternehmer im Sinne des Satzes 3, der Geschäfte nach Satz 2 am Ort seines Sitzes oder einer Niederlassung auch als Erbringer der vertragstypischen Leistung rechtmäßig gewerbsmäßig tätigen kann": the same condition on carrying on the transactions, so no. 2 adds only the size test, and a large entrepreneur is already an entrepreneur: the answer is the same for a small and a large one (`ag-tests-scope.l4` G9).
   The size test of sentence 3 is encoded in full and, on this reading, decides nothing for the contract's answer.
   This is the encoder's reading of the structure, recorded in fork F7b's notes; a German-law reader should say whether no. 2 was meant to stand alone.
2. **A body of public law that is not one of the bodies of sentence 4 is not named by nos. 1 and 2.**
   Sentence 1 names entrepreneurs only, and the bodies of sentence 4 only widen it; `ag-tests-scope.l4` G8 asserts that a body outside the list gets no switch-off from § 310(1a).
   This is also a reading of the text and sits beside fork F7b.
3. **§ 308 says "insbesondere", so no number matching does not make a clause effective.**
   A clause that none of the numbers lists is still open under § 307 until the person gives an evaluation (`ag-tests-effects.l4` M2 and M3).
   A design that answered "effective" when no number lists the clause would have passed the same tests of the lists.
4. **§ 310(1) does not switch off § 305c(1).**
   The sentence names § 305(2) and (3), nos. 1 and 2 to 9 of § 308 and § 309: a surprising clause is still out of a contract between businesses (`ag-tests-inclusion.l4` J6; the scenario, run B clause 4).
5. **§ 308 nos. 1a and 1b stay on against an entrepreneur.**
   The sentence says "Nummer 1, 2 bis 9", which leaves out 1a and 1b: the 45-day clause is ineffective for the entrepreneur too (`ag-tests-scope.l4` E2; the scenario, run B clause 2).
6. **The text of § 309 no. 7 does not speak of the user's own intent**, only of its negligence and gross negligence and of the intent of its representative or assistant; that row is `out-of-scope` in section 4 for that reason.
7. **A flat exception inside a number is a "no" of that number, not of the clause.**
   The exceptions of, for example, § 309 nos. 1, 7, 8 a, 9, 10 and 12 b and § 308 nos. 3 and 9 turn the number off for the case (fork F8); § 307 can still review the clause, which the stage-by-stage design keeps visible.

**Defects met while building, before any test ran.**
They were found by the compiler, not by the tests, and they say little about the law: a constructor missing from `What becomes of a clause` for the case where a clause passes the review but inclusion is open (the summary function had no value to return for a business contract that did not agree to the terms), a constructor name that said "part of the contract but ineffective", which mixed two stages and was renamed, a pattern with the wrong number of arguments for a one-field constructor in no. 12 b, and a field-taking constructor written without its argument in a test.
**Cost.**
Every run type-checks the whole import closure again (about 17 seconds for the effects module alone, about 35 for the customer's seat module, and about 160 seconds for the scenario file, at a machine load average of about 25).
A trimmed copy of the scenario file that imports only the nouns, the scope and inclusion modules and the fixtures took 9.8, 10.1 and 10.4 seconds with 0, 1 and 40 identical assertions, so for that file the time is the import closure and not the number of assertions; the full scenario file is slower because it imports the whole law and both seats.

## 9. What was not done

- **No independent test pass.**
  Every expected value was written by the encoder who wrote the code.
  A fresh session that has not seen the encoding, given the brief and the ten section files, should decide the answers first and then write `tests-independent.l4`; every assertion it leaves failing is a disagreement worth reading.
- **No adversarial review and no domain expert.**
  No German lawyer has read the encoding or its fork register.
  The readings marked "arguable" in section 5 are readings the text does not foreclose and the encoder did not look up: no commentary, no case law and no practice was read, on purpose, because the brief asks for an encoding from the text.
- **No deployment and no form.**
  The seat questions take the contract as one record with a list of clauses, which the Interact form of Legalese Commons cannot ask; the questions are `@export`ed with `@desc` on every input and have not been called through a deployed service.
- **Seven provisions are `out-of-scope` and none is `deferred`** (section 4): the content of the statutory provisions that fill a gap (§ 306(2)), the user's own intent under § 309 no. 7, the transitional footnotes of §§ 308 and 310, Art. 46b EGBGB, the definitions of consumer and entrepreneur, and transitional law.
  The reasons are in the table.
- **Three rows are `inert`** (section 4): § 305(1) sentence 2 (what makes no difference), § 310(3) no. 3 (an instruction to whoever evaluates under § 307) and § 310(4) sentence 3 (collective agreements count as legal provisions; written into the description of one field).
  The labour-law weighing that § 310(4) sentence 2 asks for is likewise only an instruction in a field description; the rest of that sentence is encoded.
- **No tool of Rulemapping was tested, and the RUML specification was not read** (section 10).
- **No file of tests meant to fail** (section 7).
- **The evaluations are inputs.**
  The encoding does not decide what is "unangemessen", "so ungewöhnlich", "sachlich gerechtfertigt", "zumutbar" or an unreasonable hardship; where the person gives none, the answer is open (fork F13).
  A reader who wants a prediction of what a court would do has not been given one.
- **The deposited text is the site's reading version of 2026-11-30**, compared with the site's own XML for the Code and not with the Bundesgesetzblatt; amendments after that day are not in it.

## 10. WHAT L4 SHOWS HERE THAT A TREE CANNOT

**What this section compares, and what it does not.**
The comparison is with a decision tree of Boolean criteria whose nodes come out true, false or undefined, with one verdict at the root, which is how the brief describes the format RUML 1.0.0 of Rulemapping.
I did not read the RUML specification and I ran no tool of Rulemapping.
So nothing below says that the published format cannot do something; where it says a tree has no place for a thing, it means that a tree as just described has no node for it, that the published format does not give a place for it as far as that description goes, and that I did not test a tool.
What is claimed is limited to what the tests of this row show, and each claim names the assertions.

**The scenario.**
A gym operator (the user of the terms, an entrepreneur) made a membership contract on 1 March 2026 with six clauses, as a continuing obligation for the regular provision of services.
The clauses, each with the provision the scenario is built to reach:

| clause | what it says | what the scenario is built around |
| --- | --- | --- |
| 1 | membership from 1 April 2026 to 31 March 2029 | § 309 no. 9 a: more than two years |
| 2 | the user reserves 45 days to pay out a refund after the member's termination | § 308 no. 1a: more than 30 days, presumed unreasonable |
| 3 | the member may not set off, even an undisputed claim | § 309 no. 3 |
| 4 | an annual equipment fee set in a footnote under a heading about opening hours | § 305c(1): so unusual that the other party need not have expected it |
| 5 | notice "in good time before the end": three months on the usual reading, one month on the reading that burdens the user most, doubt remains | § 305c(2) against § 309 no. 9 c |
| 6 | liability for gross negligence excluded, and the other party's evaluation is that this is unfair | § 309 no. 7 b, and § 307 |

It is asked four times, with the same six clauses:

| run | the other party | how the terms were shown |
| --- | --- | --- |
| A | a consumer | every step of § 305(2) taken |
| B | an entrepreneur (a firm that buys memberships for its staff) | no step taken, but it agreed to the terms applying |
| C | a consumer | no step taken, no advance agreement |
| D | an entrepreneur | no step taken and no agreement to the terms |

**The hand calculation, made before the file was first run.**
Clause 1: a term starting at the beginning of 1 April 2026 counts that day (§ 187(2)), so two years end with the end of 31 March 2028 (§ 188(2)); the term to 31 March 2029 is longer, and § 309 no. 9 a lists it for a contract of regular supply.
Clause 2: 45 is more than 30, the user is not a consumer and nothing is shown to the contrary, so § 308 no. 1a presumes the time unreasonably long.
Clause 3: § 309 no. 3.
Clause 4: § 305c(1), on the other party's evaluation "so unusual".
Clause 5, with doubt: the reading that burdens the user most counts, which is one month; one month is not "länger als einen Monat", so § 309 no. 9 c does not list it.
Clause 5, without doubt: three months, which § 309 no. 9 c lists.
Clause 6: § 309 no. 7 b lists a limit of liability for gross negligence for other damage; and the evaluation under § 307 is "unfair".
Against an entrepreneur § 310(1) sentence 1 switches off § 305(2) and (3), § 308 nos. 1 and 2 to 9 and § 309, and does not name § 305c, § 308 nos. 1a and 1b or § 307; sentence 2 brings § 307(1) and (2) back for exactly the clauses the lists name.

**What the encoding gives, per clause and run.**
"Binds" is the answer of `does this clause bind me`; a cell with a star is not asserted on its own and follows from the asserted answer of `which clauses of my contract fell away`, so it is as sure as that answer.

| clause | A: consumer, steps taken | B: entrepreneur, agreed | C: consumer, no step | D: entrepreneur, no step, no agreement |
| --- | --- | --- | --- | --- |
| 1 | no (§ 309) | **yes** | no (not part; also ineffective) | open |
| 2 | no (§ 308) | no (§ 308) | no\* | **no** (ineffective; inclusion open) |
| 3 | no (§ 309) | **yes** | no\* | open |
| 4 | no (not part, § 305c(1)) | no (not part) | no\* | no (not part) |
| 5 | **yes** | yes | no | open\* |
| 6 | no (§ 309 and § 307) | no (§ 307 alone) | no\* | no (§ 307) |
| clauses that fell away | 1, 2, 3, 4, 6 | 2, 4, 6 | 1, 2, 3, 4, 5, 6 | 2, 4, 6 |
| what remains (§ 306) | stays in force, the statute takes their place | the same | not asked beyond the list | the facts given do not settle it |

The asserted values are in `ag-cases-seat.l4`: run A lines 59 to 94, run B 99 to 119, run C 124 to 130, run D 135 to 150, and the mirror asked through the user's seat from line 152.
With the hardship evaluation of § 306(3) varied on run A: given as yes, the contract is ineffective as a whole; not given, the answer is "the facts given do not settle it" (lines 85 and 86).

**What the scenario shows, one wall provision at a time.**

1. **§ 310(1): "finden keine Anwendung", with sentence 2 bringing § 307 back.**
   The same words give different answers by counterparty and by which section does the work.
   Clauses 1, 3 and 5 (without doubt) fall to § 309 against the consumer and stand against the entrepreneur (run A against run B: `does this clause bind me` JUST FALSE against JUST TRUE for clauses 1 and 3).
   Clause 6 falls against both, but the sections that bring it down differ: `which sections make this clause ineffective` gives `["section 309", "section 307"]` in run A and `["section 307"]` in run B.
   Clause 2 falls against both, to the same section, because § 308 no. 1a is not among the numbers sentence 1 switches off.
   A tree with one verdict per clause would give "no" for clause 2 in both runs and for clause 6 in both runs, and would say which section did it only if the reason is carried as a further output; the encoding's answer to "which sections" is a list that changes with the counterparty.
2. **§ 305c(2): "Zweifel ... gehen zu Lasten des Verwenders".**
   The rule changes which reading of the clause the other rules are applied to.
   Clause 5 with doubt binds the consumer (assertion `does this clause bind me` `run A` 5 is JUST TRUE) and the same words without the doubt do not (line 88: JUST FALSE, with `["section 309"]`, line 89), and against the entrepreneur the same words without the doubt bind (line 113: JUST TRUE) because § 309 is off.
   Here the input to the length test is not one value but a list of readings, and the rule about doubt chooses among them before the length is compared.
3. **§ 306(1): "so bleibt der Vertrag im Übrigen wirksam".**
   The answer about the contract is computed from the answers about its clauses: which clauses fell away (a list: `[1, 2, 3, 4, 6]`, `[2, 4, 6]`, `[1, 2, 3, 4, 5, 6]`, `[2, 4, 6]` for the four runs), and then what remains, with the hardship evaluation of paragraph 3 able to defeat it.
   The same function answers for one clause (the tests of section 306) and for six (the scenario): the input is the whole list.
4. **§ 305(1): "alle für eine Vielzahl von Verträgen vorformulierten Vertragsbedingungen".**
   The rule is about every clause of the contract, and a contract is a list whose length is not fixed by the rule; the encoding takes the list as its input, and the seats pick one clause by its number.
5. **The stages stay apart, and an open stage does not blank the others.**
   Run D: whether the clauses became part of the contract is open (`NOTHING`) for clauses 1, 3 and 5 because the Section gives no test where § 305(2) and (3) are off and the other party did not agree.
   Clause 2 is nonetheless known not to bind, because it is ineffective under § 308 no. 1a whatever the answer on inclusion is (`is this clause ineffective` JUST TRUE, `does this clause bind me` JUST FALSE, and `what becomes of this clause` for clause 1 says "it passes the review; the Section does not say whether it became part of the contract").
   Run C shows the reverse: clause 1 is both not part of the contract and ineffective, and the encoding says both (`did this clause become part` JUST FALSE, `is this clause ineffective` JUST TRUE).
   A tree whose root verdict is true, false or undefined would record "no" for clause 2 and "undefined" for clause 1 in run D, as the binding answers here do; what the encoding keeps in addition is the three answers underneath (part of the contract, ineffective, binds), which the question "what is left of my contract" needs.

**The date, computed and checked by hand.**
The two years of clause 1 run from 1 April 2026 to the end of 31 March 2028, so a term to 31 March 2028 is not longer than two years and a term to 1 April 2028, or to 31 March 2029, is.
The assertions are in `ag-tests-309.l4` (`binds the other party for a fixed term` (Date 1 4 2026) with 31 March 2028: JUST FALSE; with 1 April 2028: JUST TRUE; with 31 March 2029: JUST TRUE), computed by `the last day of a period of months` of the copied `vj-law-fristen.l4`.

**What this does not show.**
It does not show that the encoding's readings are right; the three that move the most answers are F2, F9 and F5 (section 1).
It does not show that a tree, or any tool of Rulemapping, gives a different or worse answer: no tool was run, the RUML specification was not read, and a tree could be run once per clause and per counterparty with the reasons carried as further outputs.
What it shows is that this encoding answers all four runs from one set of rules, with one input record, with the section that did the work named in the answer, and with an open question left open where a Boolean verdict would have to be made true or false.
The evaluations the sections turn on ("unangemessen", "so ungewöhnlich", the hardship) are the person's inputs; no part of this is a prediction of what a court would do.

## 11. Open questions for a German-law reader

In the order in which a wrong answer would move the most results.

1. **F2.**
   Against an entrepreneur, does the review of § 307 treat a clause that §§ 308 nos. 1 and 2 to 9 or 309 would list as presumed unfair, or does it decide on its own terms?
   The encoding takes the second; the scenario's run B (clauses 1, 3 and 5 without doubt stand, clause 6 falls on the person's evaluation) depends on it.
2. **F9.**
   Where doubt remains after interpretation, is the clause tested on the reading that burdens the user most, as the encoding does for the other party in his own contract, or on the reading that would make it ineffective?
3. **F5.**
   Where § 305(2) and (3) are switched off, how do terms come into a contract between businesses, and is the other party's agreement to their applying enough?
   The encoding lets agreement settle it and leaves everything else open.
4. **F3.**
   Is a clause ineffective in only one part cut back to the permitted part (the blue-pencil question)?
   The text of § 306 is read as speaking of the terms and not of parts of a clause, and the encoding treats the clause as the unit.
5. **F1.**
   Is a clause that only repeats the law outside § 307 altogether, or only outside its substantive review and inside the review for clarity (§ 307(3) sentence 2)?
6. **F7b and the finding in section 8.**
   Do nos. 1 and 2 of § 310(1a) sentence 1 have one condition, so that the size test of sentence 3 decides nothing, or was no. 2 meant to stand alone?
   And does a listed body in sentence 4 make the sentence apply without the other conditions?
7. **F6.**
   Where the person has evaluated a clause under § 307(2) or § 308 nos. 1a and 1b, does "im Zweifel" add anything to that evaluation?
8. **F13.**
   Is it right to leave every evaluation ("unangemessen", "so ungewöhnlich", "sachlich gerechtfertigt", "zumutbar", hardship) to the person and answer "open" where none is given, or does practice supply typical answers for some of them that the encoding should carry?
9. **F14.**
   For § 309 no. 9 c, is "länger als einen Monat" read for a notice period in days at 31 days, or at 30?
10. **F20.**
    Does the hardship evaluation of § 306(3) defeat the contract while other clauses are still open, as the encoding takes it?
11. **F12.**
    Which rules does § 310(3) no. 2 reach for pre-formulated terms meant for one use only, and does the "soweit" in it already exclude a clause the consumer could influence?
12. **F15 and F19.**
    The floor that no. 8 b ee takes from letter ff, and the counting of the two years and the four months from the making of the contract or from the start of the term.
