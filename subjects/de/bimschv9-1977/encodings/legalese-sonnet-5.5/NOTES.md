# NOTES -- 9. BImSchV and BImSchG, the time limits of the permit procedure (wind turbines as the worked case), L4 encoding by agent `bis` (Sonnet 5.5, solo)

**Status of this file, 2026-11-29: draft, checked by its encoder, by two independent test passes and by one review read of this file against the sources; no domain expert has read it.**
The modules, tests and registers described here were run on 2026-11-29 with the results quoted under "Checks run".
No domain expert has read any of it against the German text.
The encoder wrote `bis-tests.l4` and the cases; an independent test author wrote `tests-independent.l4` from the source texts alone, a second one wrote `tests-independent-added.l4` for the functions added afterwards, and their results are under "Independent testing" (`encoding.json` says the same in `not_reviewed`).
Every reading marked "taken" below was taken by Claude 2026-11-29, and none of them is a legal ruling.

## What is encoded

The time limits of the permit procedure for a plant that needs a BImSchG permit, and what attaches to each: who must do what by when, what starts a period, what extends it, and what follows an overrun.
The worked case is a wind turbine.
Whether a plant is within Directive (EU) 2018/2001, which brings BImSchG § 10a into play, is a fact the applicant states (the input `plant within Directive 2018/2001`); no text deposited says a wind turbine is within the Directive, and the Directive itself is not deposited.
The texts are the reading versions of gesetze-im-internet.de read on 2026-11-29: the 9. BImSchV, BImSchG §§ 8a, 10, 10a, 12, 16, 16b and 19, BGB §§ 187 to 193, and VwVfG § 31 (an addition to the slice's list, because it is the text that applies the BGB's counting rules to administrative procedure).
Each text is deposited one file per section in `../../registers/source-bundle/` with the site's Stand lines in its `.meta.json`.
The bundle holds 38 texts, each with a `.meta.json` beside it (76 files): for the 9. BImSchV the front matter and §§ 2, 2b, 3, 4e, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 and 17 (one file), 18, 19, 20, 21a, 24 and 25 (not §§ 10a, 11a or 21); for the BImSchG the front matter and §§ 8a, 10, 10a, 12, 16, 16b and 19; BGB §§ 187 to 193; VwVfG § 31.
A row of the coverage table for a section that is not in the bundle (for the 9. BImSchV: §§ 1, 1a, 2a, 4 to 4d, 5, 10a, 11a, 21, 22, 23, 23a, 24a to 24c, 26 and 27, and the Anlage zu § 4e) rests on the encoder's read of the XML package of the Verordnung (its hash is in the front file's `.meta.json`); the package itself is not deposited, so a reader cannot check those rows from the bundle alone.
For the BImSchG the sections outside the bundle were not read one by one.
On 2026-11-29 the Act's official XML package (the zip whose sha256 is in `bimschg-front.meta.json`; kept in the encoder's scratch, not deposited) was scanned for Monat, Woche, Tag, Frist, Werktag, Jahr and unverzüglich: 58 sections outside the bundle contain at least one of them.
The occurrences that bear on a permit, a notification or a remedy were read in their sentences and have their own rows below (§§ 9(2), 14a, 15, 16(4), 16c, 17, 18(1), 21, 23, 23a, 23b), each marked as read at the official XML on 2026-11-29 and not modelled; the last row of the BImSchG table lists the other sections.
**The weekend and holiday end of a display period (F11) is open; for a one-month display it changes the last day in about a third of cases.**
Whether a display that ends on a Saturday, Sunday or holiday ends on its last day (VwVfG § 31(4)) or on the next working day (§ 31(3)) is one reading of two, and two independent readers working from the texts deposited took the other way from the encoding: the first for the display of the application (K5), the second for the display of the decision made public (C06 to C12 and C16).
The encoding keeps § 31(3) as its answer and gives § 31(4) as a twin; the objection period, the earliest day of a hearing and the deemed service of the decision all run from the end of a display, so the other reading moves them too.
The choice is now one definition, `the taken reading of fork F11` in `bis-reading.l4`, set to (a) by the encoder and not ruled; changing that one line moves the display functions and every date counted from them through the first day of display (the objection period, the deemed service, the six composed functions of `bis-law-from-display.l4`); it does not move the six functions that take the last day of the objection period as an input, nor the five seat questions that wrap them, and no seat question calls the composed functions (fork F11, (f)); `./check.sh` runs the whole suite on both readings.
By hand calculation with the independent calculator (not run in L4; nationwide holidays only), 84 of the 254 working days of 2026 taken as the first day of a one-month display give a last day on a Saturday, Sunday or holiday, and for the two-week display of the decision 7 of the 261 Monday-to-Friday notices of 2026 do.
Fork F11 and OQ1 lead with it.

The target compiler is `main`, build 98 or later.

The modules, in reading order:
`bis-nouns.l4` (the facts an applicant states), `bis-periods.l4` (the counting rules of BGB §§ 187 to 193 as VwVfG § 31 applies them, written out), `bis-law-check.l4` (9. BImSchV § 7 with BImSchG § 10a(4)), `bis-law-decision.l4` (the decision period and its extension, BImSchG §§ 10(6a), 10a(6), 16(3), 16b(2), (5), (7) and (8), 19), `bis-reading.l4` (the one definition that decides fork F11), `bis-law-participation.l4` (consultation, display, objections, hearing, service, electronic conduct), `bis-law-from-display.l4` (six dates that depend on the end of the objection period, counted from the first day of display so that they follow the switch), `bis-law-applicant.l4` (the applicant's own periods and the early start), `bis-seat.l4` (the applicant's seat: 54 exported questions), `bis-seat-objector.l4` (the objector's seat: 7 exported questions), `bis-tests.l4` (354 assertions), `bis-cases-seat.l4` (129) and `bis-cases-seat-objector.l4` (26), `tests-independent.l4` (153 assertions by an independent author; 2 fail on purpose) `bis-tests-disagreements.l4` (2 assertions, both fail on purpose) and `tests-independent-added.l4` (135 assertions by a second independent author; 8 fail on purpose), and `bis-tests-f11-switch.l4` (882 assertions that hold under either reading of fork F11).

## Seat

The seat is **the applicant**: the person or company applying for the permit.
Officials get no seat.
The questions, in `bis-seat.l4`, are put as the applicant would ask them: has the completeness check period ended and on what date; when does the decision period start and end, and what if I filed more documents later; may the authority extend and until when; what happens if the period is overrun and what must the authority tell its supervisory authority; which law applies to my application at the end of the consultation period.
A second seat, `bis-seat-objector.l4`, is for a member of the public who wishes to object: when does the objection period end, and what becomes of an objection that is late.
The inputs are facts the applicant can state: dates, counts, yes/no, and a choice from a short list.
The people the texts also address (the permitting authority, the consulted authorities, the supervisory authority) have no seat.

## Choice of slug

The slice's default was `bimschv9-1992`.
`docs/directory-conventions.md` § 2.3 says a statute's leaf slug takes the **enactment year**, and the site's head data give the 9. BImSchV's date of issue as 18 February 1977 (BGBl. I S. 274); 1992 (BGBl. I S. 1001) is the year it was re-published.
The existing German subjects use the date of issue (`aufenthv-2004`, `bkv-1997`, `sazv-2015`).
So the slug is `bimschv9-1977`.
The citation in `subject.json` names both dates.

## Method

One agent, working alone, from the deposited texts.
The coverage table below was written first, from the table of contents and a full read of the Verordnung's XML.
The dates in "The hand-calculated dates" were worked out from the quoted text with a small independent calculator (plain `datetime` arithmetic written from the BGB text, sharing no code with the L4) and checked by eye against the rules, before any test was run.
The nouns module came first (`bis-nouns.l4`), then the counting rules (`bis-periods.l4`), then four law modules split along the texts' own structure (`bis-law-check.l4`: 9. BImSchV § 7 with BImSchG § 10a(4); `bis-law-decision.l4`: BImSchG § 10(6a), 10a(6), 16(3), 19; `bis-law-participation.l4`: § 10(3), (5), (6), (8) with 9. BImSchV §§ 9 to 20; `bis-law-applicant.l4`: § 20(2) and § 8a).
Every rule that states a provision carries an `@ref` with source locators; the quotations are slices of the deposited files, copied by a script from the file and the line, and `srcrefs.py` checks them.
A script over `bis-periods.l4` and the four law modules (`bis-law-check.l4`, `bis-law-decision.l4`, `bis-law-participation.l4`, `bis-law-applicant.l4`) finds 13 definitions with no `@ref` in the block above them, and they are helpers or state that no provision exists: in `bis-periods.l4` `the end of a period of days`, `... of weeks`, `... of months`, `the day is after the end`, `the earlier of two starts`, `the earliest of`, `the latest of` and `the working day that ends a count of working days after`; in `bis-law-check.l4` `the completeness check period has ended by` and `a filing known only by its receipt and extension`; in `bis-law-decision.l4` `the decision period ends, if the extension is upheld, on` and the two functions that answer NOTHING because no text deposited deems anything (`the permit counts as granted because the decision period was overrun`, `the application counts as refused because the decision period was overrun`; fork F10).

## Coverage table

Every provision of the texts in scope, by number and heading, with its disposition.
`encoded` means a function answers it; `inert` means the provision is quoted or its effect is an input, and no function turns on it; `out-of-scope` carries its reason; `deferred` carries its reason.
A row can name several provisions that share a disposition (for example §§ 4 to 4d).
**Counts, by row:** 135 rows in all, of which 60 encoded, 29 inert, 40 out-of-scope, 6 deferred (9. BImSchV: 49 rows, 17 encoded, 15 inert, 17 out-of-scope; BImSchG: 73 rows, 35 encoded, 10 inert, 22 out-of-scope, 6 deferred; BGB and VwVfG: 13 rows, 8 encoded, 4 inert, 1 out-of-scope).
The deferred rows are time limits that the texts deposited do not give or that lie outside the brief's list of sections, each with its reason: the Widerspruchsfrist of BImSchG § 10(8) sentence 11, § 9(2), § 15, § 23a(2), § 23b(2) and § 23b(4), (4a).

### 9. BImSchV (Verordnung über das Genehmigungsverfahren)

| provision | heading | disposition | where, or why |
| --- | --- | --- | --- |
| § 1 | Anwendungsbereich | out-of-scope | which procedures the Verordnung governs; sets no period |
| § 1a | Gegenstand der Prüfung der Umweltverträglichkeit | out-of-scope | the protected goods of the environmental assessment; no period |
| § 2 | Antragstellung | inert | (2) says the authority is to discuss the timetable with the applicant; no date or period is fixed; the timetable it yields is what § 7(2) reports |
| § 2a | Unterrichtung über den Untersuchungsrahmen | out-of-scope | scoping of the environmental impact documents; "frühzeitig" with no period |
| § 2b | Projektmanager | inert | "Fristenkontrolle" is a task of the project manager; (2) leaves the decision to the authority; no period of its own |
| § 3 | Antragsinhalt | encoded | sentence 2, the applicant's request for the formal procedure, is the input `the applicant asked for the formal procedure instead` of `the kind of procedure` |
| §§ 4, 4a, 4b, 4c, 4d | Antragsunterlagen and the details of what they must contain | out-of-scope | the content of the documents; no period (searched the XML for Frist, Monat, Woche, Tag, Jahr, unverzüglich, binnen, Zeitraum, Zeitpunkt: only technical uses in 4a) |
| § 4e | Zusätzliche Angaben zur Prüfung der Umweltverträglichkeit | inert | (6) sentence 2: improvement of the environmental report "innerhalb einer angemessenen Frist", a period the authority sets; handled as the input period of `bis-law-applicant.l4` |
| § 5 | Vordrucke und elektronische Dateiformate | out-of-scope | forms and file formats |
| § 6 | Eingangsbestätigung | inert | "unverzüglich" with no date |
| § 7(1) sentence 1 | Prüfung der Vollständigkeit | encoded | `the completeness check period before any extension ends on`; two days of receipt: `the completeness check period ends on, counted from the later of the application and the documents` and its twin from the application alone (fork F23) |
| § 7(1) sentence 2 | the once-only extension by two weeks | encoded | `the two week extension of the check counts`, `the completeness check period ends on`, `the two week extension of the check is within the text` (once, justified case, not in an acceleration area, no consent asked, a decision after the period NOTHING) |
| § 7(1) sentence 3 | request to supplement | encoded | the trigger of the second limb of sentence 4; the applicant's period is an input |
| § 7(1) sentence 4 | start of the Genehmigungsfrist | encoded | `the arrival that starts the decision period after a request`, `when the decision period starts`, and the twin with the end of the check period an event: `when the decision period starts, the end of the check period counted as an event` (forks F2, F22, F26) |
| § 7(1) sentences 5 to 7 | partial checks; late filing of documents of minor significance | inert | "bis zum Beginn der Errichtung oder der Inbetriebnahme": a time limit with no date the applicant can compute |
| § 7(2) | Vollständigkeit; Vollständigkeitsdatum | encoded | `the date of completeness` (sentence 4); sentences 1 to 3 inform and define completeness |
| § 8 | Bekanntmachung des Vorhabens | inert | the public notice is made on the authority's website once the documents are complete; the notice date is an input of `bis-law-participation.l4` |
| § 9(1) no. 2 | Inhalt der Bekanntmachung | encoded | the notice states the first and last day of the display and objection periods: the first day is an input |
| § 9(2) | one week between notice and display | encoded | `the first day of display the ordinance expects`, `the notice keeps the gap of one week` |
| § 10 | Auslegung von Antrag und Unterlagen | inert | what lies open; the one-month period is in BImSchG § 10(3) |
| § 10a | Akteneinsicht | out-of-scope | discretionary access to files; no period |
| § 11 | Beteiligung anderer Behörden | encoded | `the consultation period ends on`, `the request went out no later than the public notice` |
| § 11a | Grenzüberschreitende Behörden- und Öffentlichkeitsbeteiligung | out-of-scope | applies Parts of the UVPG, which is not deposited; its periods are not in the texts deposited |
| § 12(1) | Einwendungen; decision on a hearing | encoded | `the earliest day of a hearing`: the decision on whether to hold one comes after the objection period |
| § 12(2) | disclosure of the objections | out-of-scope | no period |
| § 13 | Sachverständigengutachten | inert | "soll möglichst bis zum Zeitpunkt der Bekanntmachung" for ordering an expert opinion: a target with no date to compute |
| § 14(1) | Zweck des Erörterungstermins | inert | purpose of the hearing |
| § 14(2) | Rechtzeitig erhobene Einwendungen | encoded | `what becomes of the objection` |
| § 15 | Besondere Einwendungen | encoded | objections on private-law titles go to the ordinary courts: the third value of `what becomes of the objection` |
| §§ 16, 17 | (weggefallen) | out-of-scope | repealed; no period for notice of the hearing is left in the text deposited (a finding) |
| § 18(1) to (4) | Verlauf des Erörterungstermins | out-of-scope | conduct of the hearing |
| § 18(5) | Verlauf: written explanation after the hearing is called off | encoded | `the written explanation after a hearing is called off may be made until` |
| § 19 | Niederschrift | out-of-scope | the record of the hearing; its only time rule deletes recordings after the decision is final, which is not a period of the procedure |
| § 20(1) sentence 1 | Entscheidung: "unverzüglich" | inert | no date |
| § 20(1) sentence 2 | statements after the objection period or the hearing | encoded | `the statement of a consulted authority is left out of account` |
| § 20(1a) | zusammenfassende Darstellung | encoded | sentence 3: `the summary presentation is to be drawn up if possible by`; sentence 1 (only for a plant that needs an environmental impact assessment): `the summary presentation is owed, and its target day is`; the rest is the content of the assessment |
| § 20(1b) | Bewertung der Umweltauswirkungen | out-of-scope | content of the assessment |
| § 20(2) sentence 1 | Ablehnung | inert | refusal when the requirements are not met |
| § 20(2) sentence 2 | supplement period of at most three months | encoded | `the application should be refused for want of the documents`, `the period set stays within the three months the text expects` |
| § 20(3), (4) | refusal, other ending of the procedure | inert | duties to notify; no period |
| § 21 | Inhalt des Genehmigungsbescheids | out-of-scope | content of the permit; its only periods are monitoring intervals that are permit conditions |
| § 21a | Öffentliche Bekanntmachung des Bescheids | inert | refers to BImSchG § 10(8), which is encoded |
| §§ 22, 23, 23a | Teilgenehmigung, Vorbescheid, Raumverträglichkeitsprüfung | out-of-scope | other kinds of decision; BImSchG § 10(9) applies § 10(1) to (8) to a Vorbescheid, so the same functions compute its periods (fork F17) |
| § 24 | Vereinfachtes Verfahren | encoded | sentence 1 switches off §§ 8 to 10a, 12 and 14 to 19, so in the simplified procedure the functions on the public notice, the display, the objection period, the hearing and the display of the decision do not apply (module comment of `bis-law-participation.l4`); sentence 3 says "§ 11 gilt sinngemäß", so the consultation of other authorities does apply; `the months of the decision period` |
| § 24a | Zulassung vorzeitigen Beginns | inert | the period is BImSchG § 8a(1) sentence 2, which is encoded |
| §§ 24b, 24c | Verbundene Prüfverfahren; Interessenkonflikte | out-of-scope | no period |
| § 25 | Übergangsvorschrift | inert | a procedure begun before an amendment is finished under the amended Verordnung: which text applies to a pending application is an open question (OQ2) |
| §§ 26, 27 | (weggefallen) | out-of-scope | repealed |
| Anlage zu § 4e | Angaben des UVP-Berichts | out-of-scope | content of the report; one use of "Frist" is a heading of the content list |

### BImSchG (Bundes-Immissionsschutzgesetz)

| provision | heading | disposition | where, or why |
| --- | --- | --- | --- |
| § 8a(1) sentence 2 | Zulassung vorzeitigen Beginns: forecast within eight weeks | encoded | `the forecast decision on an early start is due by` |
| § 8a(1) sentence 1 and the rest | conditions of an early start | out-of-scope | the substantive conditions |
| § 10(1) | Genehmigungsverfahren: application, supplements | inert | sentence 3: the applicant supplements "innerhalb einer angemessenen Frist" on request: the period is set by the authority (input of `bis-law-applicant.l4`) |
| § 10(1a), (2) | Bericht über den Ausgangszustand; Geheimhaltung | out-of-scope | content of the documents |
| § 10(3) sentence 1 | notice on the website once the documents are complete | inert | the notice date is an input |
| § 10(3) sentence 2 | display for one month | encoded | `the last day of display`, which follows the switch of fork F11, with its pinned reading (a), `the last day of display, rolling to the next working day`; its twin on the reading of VwVfG § 31(4): `the last day of display, ending on its last day even on a weekend or holiday` (fork F11) |
| § 10(3) sentences 3 to 7 | how the documents are made available | out-of-scope | no period |
| § 10(3) sentence 8 | objections until two weeks after the display (one month for an IED plant) | encoded | `the objection period ends on` |
| § 10(3) sentences 9 and 10 | preclusion; objections on private-law titles | encoded | `what becomes of the objection` |
| § 10(3a), (4) | recognised associations; content of the notice | out-of-scope | no period |
| § 10(5) sentences 1 and 2 | consulting authorities; passing statements on | inert | "unverzüglich" with no date |
| § 10(5) sentence 3 | one month; deemed wish not to comment | encoded | `the consultation period ends on` |
| § 10(5) sentence 4 | law and facts at the end of the consultation period | encoded | `the law and facts of this date decide the application`, `that date also governs the interest` |
| § 10(5) sentences 5 to 7 | an expert opinion or the authority's own statement instead | inert | the date of sentence 4 governs them (sentence 6); military interests: fork F13 |
| § 10(5) sentence 8 | the authority tells its supervisory authority of every overrun | encoded | `the authority must tell its supervisory authority of an overrun of`, its twin `... of any period` (the wide reading, fork F5) and `... for the application` (a change permit, fork F25) |
| § 10(5) sentences 9 and 10 | consent that a consulted authority means to withhold | encoded | the input `the authority means to withhold a consent the law requires` of `the statement of a consulted authority is left out of account` |
| § 10(5) sentence 11 | coordination of other permits | out-of-scope | no period |
| § 10(6) | hearing on the applicant's application; online consultation of at least a week | encoded | `the earliest day of a hearing`, `the online consultation period is at least a week`, `a hearing on the objections can be held` (the procedure and the application) and `a hearing on the objections can be held on`, which also asks for an objection made in time and a day after the objection period |
| § 10(6a) | decision period: seven months, three in the simplified procedure, one extension, further extension, overrun | encoded | `the months of the decision period`, `the first extension counts`, `the further extension counts`, `the decision period ends on`, `the decision period has been overrun by`, `a further extension counts, for the special period or another`, `the decision period ends, before any extension, on, the end of the check period counted as an event` |
| § 10(7) | service of the decision | encoded | sentence 2 only: from 1 January 2028 electronically (`the decision must be served on the applicant electronically`); the function takes no procedure, although § 19(2) disapplies "Absatz ... 7 Satz 2 und 3" in the simplified procedure, because that cross-reference looks stale; its twin `the decision must be served on the applicant electronically, the cross-reference of section 19(2) read as printed` gives the other reading (fork F28); which date is tested against 1 January 2028, the day of service or the date of the decision, is fork F30 |
| § 10(8) sentence 3 | the decision made public lies open for two weeks from the day after the notice | encoded | `the display of the decision made public ends on`, which follows the switch of fork F11, with its pinned reading (a), `the display of the decision made public ends on, rolling to the next working day`, `the first day of display of the decision made public`, and its twin on the reading of VwVfG § 31(4): `the display of the decision made public ends on, ending on its last day even on a weekend or holiday` (fork F11) |
| § 10(8) sentence 10 | deemed service on third parties at the end of the display | encoded | `the decision counts as served on third parties who made no objection on`, which calls the display function and so follows the switch of fork F11, and `... , for the application`, which answers NOTHING in the simplified procedure (fork F28); the pinned reading (a) of each, `... on, the display rolling to the next working day`; the twins on the unmoved display, `... on, the display ending on its last day even on a weekend or holiday`, alone and `... , for the application, ...` (fork F11) |
| § 10(8) sentence 9 | what the notice must state | inert | content of the notice; it refers to a request "nach Satz 11" |
| § 10(8) sentence 11 | a person who made an objection may ask for the decision and its reasons after the notice until the Widerspruchsfrist ends | encoded | `the decision and its reasons may be asked for on`; the last day of the Widerspruchsfrist is an input, because its length and start are not in the texts deposited (scenarios E01 to E05, E07); false in the simplified procedure, where § 19(3) sentence 3 applies "Satz 2 bis 9" and not sentence 11 (fork F28) |
| the Widerspruchsfrist of § 10(8) sentence 11 | its length and start | deferred | a period of the law on remedies, which is not deposited; scenario E06 of the second independent pass expected a date from knowledge outside the deposit, and nothing asserts it |
| § 10(8) sentences 1, 2, 4 to 8 | public notice replaces service; how it is made; documents on the internet | out-of-scope | no period |
| § 10(8a) | publication of IED documents | out-of-scope | no period to compute: the publication lasts "bis zum Erlöschen der Genehmigung", an event (BImSchG § 18, not deposited) |
| § 10(9) | the same for a Vorbescheid | inert | fork F17 |
| § 10(10), (11) | powers to make regulations | out-of-scope | machinery |
| § 10a(1) | Sonderregelungen: scope | encoded | the input `plant within Directive 2018/2001` |
| § 10a(2), (3) | single point of contact; procedure manual | out-of-scope | no period |
| § 10a(4) | § 7 of the Verordnung with changes: 30 days, no extension, confirmation within 30 or 45 days | encoded | `the thirty day check period of section 10a(4) applies`, `the authority must confirm completeness, or ask for the missing documents, by`, `the first request for documents came in time`, `when the decision period starts` |
| § 10a(5) | electronic procedure from 21 November 2025 | encoded | `the procedure must be conducted electronically towards the person on` (added after the independent test pass, scenario L4) |
| § 10a(6) | six months (three, simplified) for repowering, plants below 150 kW and storage in an acceleration area; extension in exceptional circumstances | encoded | `the special period of section 10a(6) applies`, `the months of the decision period`, `the first extension counts` |
| § 12(2a) | reservation of later conditions where an authority does not respond in time | encoded | `the permit may be granted with a reservation of later conditions because of a late response` |
| § 12 (rest) | Nebenbestimmungen; a permit or part-permit for a fixed period, with a reservation of revocation | out-of-scope | content of the permit; "für einen bestimmten Zeitraum" in (2) and (3) is a term of the permit, not a period of the procedure |
| § 16(1), (5) | when a change needs a permit; no permit for a replacement within the permit given | out-of-scope | substantive; the application is taken as one that needs a permit |
| § 16(2) | no public notice for a change at the applicant's request | encoded | an input (`public notice and display are waived`) of `the months of the decision period` and of `the public notice, the display, the objection period and a hearing apply` |
| § 16(3) | six months for a substantial change, three in the case of (2); § 10(6a) sentences 2 to 4 apply | encoded | `the months of the decision period` (fork F7) |
| § 16(4) | a change that must be notified under § 15(1) may be applied for; it is then decided in the simplified procedure, and § 16(3) and § 19(3) apply | inert | the effect is the input `kind of procedure` of the application, which the caller states as simplified; no function turns on § 16(4) itself, and whether the three months of § 16(3) then apply is fork F7 |
| § 16b(1), (3), (4) | Repowering: what is examined, noise limits, the law it does not reach | out-of-scope | substantive: which requirements are examined |
| § 16b(2) sentence 1, sentence 2 no. 2 | what repowering covers; the distance between the old and the new plant | out-of-scope | substantive |
| § 16b(2) sentence 2 no. 1 | a complete replacement: the new plant is built within 48 months of the dismantling of the old | encoded | `the 48 months of section 16b(2) end on` (fork F27); `the 48 months of section 16b(2) end on, for the kind of replacement` answers NOTHING for a partial replacement (scenario A09) |
| § 16b(2) sentence 3 | the authority may extend that period for an important reason, on the operator's application, if the purpose of the Act is not endangered | encoded | `the 48 months of section 16b(2) may be extended`, `the 48 months of section 16b(2) end on, as extended by`; the text sets no length and no cap for the extension, so the length is an input (fork F27) |
| § 16b(5) sentences 1 and 2, (6) | what is examined for a small change to an approved turbine or an output increase, and what counts as small | out-of-scope | substantive: which requirements are examined, and the metres of sentence 2 |
| § 16b(5) sentence 3 | the permitting authority involves the military and air-traffic authorities within five working days | encoded | `the military and air-traffic authorities are to be involved by`, `the day is a working day`, `the working day that ends a count of working days after`; whether a Saturday counts is fork F29, whose third reading (the Saturday counts and a count that ends on one moves on) is `the military and air-traffic authorities are to be involved by, a Saturday counting but not as the last day` and `the working day that ends a count of working days after, moved on from a Saturday` |
| § 16b(5) sentence 4 | those authorities tell it the time of receipt within ten working days | encoded | `the military and air-traffic authorities are to tell the permitting authority when they received the documents by` (fork F29); the ten days run from the authority's own receipt (fork F31) |
| § 16b(5) sentence 5 | the authority tells the applicant the latest time notified | inert | no period; the time it tells is the input of `the three months of section 16b(7) end on`; the sentence refers to "Satz 6", which looks like an error in the printed text (fork F29, finding) |
| § 16b(5) sentence 6 | sentences 4 and 5 apply again to a supplemented or changed application | encoded | the same function for sentence 4, called with the date of the new request; there is no assertion of its own |
| § 16b(7), (8) | a permit deemed amended after three months, or six weeks | encoded | `the three months of section 16b(7) end on`; `the six weeks of section 16b(8) end on` gives NOTHING because the sentence names no start (scenarios L2, L3; the only deemed approvals in the texts, fork F10) |
| § 16b(9) | the operator of the old plant consents; no parallel operation | inert | the declaration is due "bis zum Zeitpunkt der Entscheidung über den Antrag", the decision's own date, so there is no period to compute |
| § 19(1) | Vereinfachtes Verfahren | encoded | `the kind of procedure` |
| § 19(2) | provisions that fall away in the simplified procedure: § 10(2), (3), (3a), (4), (6), (7) sentences 2 and 3, (8) and (9), and §§ 11 and 14 | encoded | `the public notice, the display, the objection period and a hearing apply`, `the decision counts as served on third parties who made no objection on, for the application`, the module comment of `bis-law-participation.l4` and `the kind of procedure`; the function on electronic service ignores the procedure (fork F28) |
| § 19(3) sentence 1 | on the applicant's request the permit is not given in the simplified procedure | encoded | `the kind of procedure` (the input `the applicant asked for the formal procedure instead`) |
| § 19(3) sentences 2 and 3 | on the applicant's request the decision is made public, and § 10(8) sentences 2 to 9 apply | encoded | `the display of the decision made public ends on`; sentence 10 is not among those applied, so the deemed service does not exist there (fork F28) |
| § 19(4) sentence 1 | a safety distance falling short bars the simplified procedure | encoded | `the kind of procedure` (the input `section 19(4) excludes the simplified procedure`), which `section 19(4) bars the simplified procedure, by its conditions` computes from an operating area, a shortfall by erection or by a change (first time, further, considerable rise of danger) and the exception of sentence 5 (scenarios D28 to D34) |
| § 19(4) sentence 2 | in that case the procedure of § 10 applies, without § 10(4) no. 3 and § 10(6) | encoded | `a hearing on the objections can be held`, `a hearing on the objections can be held on` |
| § 19(4) sentence 3 | who may object in that case | encoded | `a person may object in the procedure that section 19(4) forces`; whether an association meets § 3(1) or § 2(2) of the Umwelt-Rechtsbehelfsgesetz, which is not deposited, is an input (scenario D35) |
| § 19(4) sentence 4 | § 16(3) applies to a change relevant to major accidents | inert | the effect is the input `what it is for` (a substantial change, the six months of § 16(3)); no function turns on it |
| § 19(4) sentence 5 | sentences 1 to 4 do not apply where planning already secures the distance | encoded | the input `binding planning already secures the safety distance` of `section 19(4) bars the simplified procedure, by its conditions`; "soweit" means to the extent that, and the Boolean takes it as all or nothing, so a partial exception cannot be stated |
| § 9(2) | Vorbescheid: it lapses unless the permit is applied for within two years of its becoming unappealable, four on request | deferred | not in the deposited text; read at the official XML on 2026-11-29, not modelled: a time limit of a Vorbescheid, which § 10(9) puts through the same procedure; outside the brief's list of sections |
| § 14a | an action may be brought if an objection (Widerspruch) is not decided in three months | out-of-scope | appeals and courts; not in the deposited text; read at the official XML on 2026-11-29, not modelled |
| § 15(1), (2), (2a) | notification of a change that needs no permit: one month before it starts; the authority checks within one month, two for a change relevant to major accidents; the operator may go ahead when told that no permit is needed or when the authority stays silent for the month | deferred | not in the deposited text; read at the official XML on 2026-11-29, not modelled: a notification procedure beside the permit procedure, outside the brief's list of sections |
| § 16c | special rules for hydrogen infrastructure | out-of-scope | not in the deposited text; read at the official XML on 2026-11-29, not modelled: subsection (1) makes the procedure of § 10 an electronic one, and subsection (3) applies § 16b(1), (2) sentences 1 and 2 no. 1 and sentence 3, and (4) to a hydrogen plant, so the 48 months of § 16b(2) reach it; `the 48 months of section 16b(2) end on` takes no kind of plant, and nothing asserts it for a hydrogen plant |
| § 17(4a) sentences 3 and 4 | after a plant closes, orders for its duties on closing can be made for one year from the notification of the closing | out-of-scope | after the permit; not in the deposited text; read at the official XML on 2026-11-29, not modelled |
| § 18(1) | a permit lapses if the plant is not started within a period the authority sets, or is not run for more than three years | out-of-scope | the life of the permit after the procedure; not in the deposited text; read at the official XML on 2026-11-29, not modelled |
| § 21(2), (4) | revocation of a permit only within one year of the authority's knowledge; a claim must be made within one year of the authority pointing it out | out-of-scope | after the permit; not in the deposited text; read at the official XML on 2026-11-29, not modelled |
| § 23(1) no. 4a | notification of plants that need no permit "innerhalb einer angemessenen Frist" before building | out-of-scope | no length; not in the deposited text; read at the official XML on 2026-11-29, not modelled |
| § 23a(2) sentence 2 | notification of a plant that needs no permit and is part of an establishment under the major-accident rules: the authority's finding within two months of the notification | deferred | not in the deposited text; read at the official XML on 2026-11-29, not modelled: a procedure for plants that need no permit under § 4, outside the brief's list of sections |
| § 23b(2) | the permit procedure for such a plant: display for one month, objections within the period of § 10(3) sentence 8 | deferred | not in the deposited text; read at the official XML on 2026-11-29, not modelled: the lengths are those of § 10(3), but no function of `bis-law-participation.l4` is wired to § 23b |
| § 23b(4), (4a) | decision within seven months (a new plant) or six (a change) of receipt, extendable once by three months, a further extension only on application or consent; § 10(7) sentence 1 applies; § 10a applies accordingly | deferred | not in the deposited text; read at the official XML on 2026-11-29, not modelled: the same shape as § 10(6a), whose functions are not wired to § 23b, and § 23b(4a) would bring § 10a(4) and (6) to it |
| § 23b(1), (3), (5) | the permit for such a plant: when it is needed, other authorities, a power to make regulations | out-of-scope | substantive and machinery |
| all other sections of the Act | technical requirements, regulations, derogations, fuel obligations, air-quality and noise plans, officers, fines, transitional rules | out-of-scope | not read one by one; the scan of 2026-11-29 found a time word in §§ 4, 7, 7a, 11, 12a, 20, 25, 27, 28, 29a, 31, 31a to 31d, 31m, 37a to 37d, 37f to 37j, 37l, 37n, 40, 46a, 47, 47b to 47d, 48, 48b, 51a, 52a, 52b, 55, 58, 58b, 58e, 62, 62a, 63, 65, 67 and 67a, and their headings name rules of those kinds; a heading is not a reading, and § 63 (a Widerspruch to be justified within one month) and §§ 67 and 67a (transitional periods) are the ones an expert would want looked at first |

### Civil Code (BGB) and Administrative Procedure Act (VwVfG)

| provision | heading | disposition | where, or why |
| --- | --- | --- | --- |
| BGB § 187 | Fristbeginn | encoded | `the first day that counts in a period that starts`; the type `Start of a period` |
| BGB § 188 | Fristende | encoded | `the last day of a period of days`, `of weeks`, `of months` |
| BGB § 189 | Berechnung einzelner Fristen | inert | "halbes Jahr", "Vierteljahr" and the half month: no period here uses them (the periods are written in months and weeks) |
| BGB § 190 | Fristverlängerung | encoded | `the end of a period extended by days`, `by months` |
| BGB §§ 191, 192 | Zeiträume; Anfang, Mitte, Ende des Monats | inert | not used by any period in these texts |
| BGB § 193 | Sonn- und Feiertag; Sonnabend | encoded | `the next working day on or after`, through VwVfG § 31(3) |
| VwVfG § 31(1) | the BGB's counting rules apply | encoded | the premise of `bis-periods.l4` (fork F1) |
| VwVfG § 31(2) | a period an authority sets starts the day after notification | encoded | `the period the authority set ends on, counted from its length in days` (scenario I1); also agrees with the event type of start used for the consultation period |
| VwVfG § 31(3) | end on a weekend or holiday moves to the next working day | encoded | `the next working day on or after`; sentence 2 in `the period the authority set ends on` |
| VwVfG § 31(4) | a service period ends on its last day | encoded | the twin of the display period (fork F11): `the last day of display, ending on its last day even on a weekend or holiday`, `the objection period ends on, the display ending on its last day` |
| VwVfG § 31(5) | a date set by the authority | inert | no term of these texts is a date the authority sets |
| VwVfG § 31(6) | periods in hours | out-of-scope | no period is in hours |
| VwVfG § 31(7) | extending a period the authority set, also retroactively | inert | considered for an extension told after the period ended (fork F19) |

## The hand-calculated dates

Rules used, each from the quoted text.
A period that starts with an event during a day does not count that day (BGB § 187(1)); a period of months then ends on the day of the last month numbered like the event day, or on that month's last day if it has none (§ 188(2) first alternative, (3)).
A period that starts with the beginning of a day counts that day (§ 187(2)); a period of months then ends on the day before the day of the last month numbered like the first counted day, or on that month's last day if there is none (§ 188(2) second alternative, (3)); when the first counted day is the 1st, that is the last day of the month before.
A period of days ends on its last day (§ 188(1)); a period of weeks is counted like days, seven to the week.
An extension is counted from the end of the old period (§ 190).
Rows P3, P4 and P9, where a display ends on a weekend or a holiday, give the dates of reading (a) of fork F11, which the encoder took and which is the default of the switch in `bis-reading.l4`; `bis-tests.l4` states them against the plain functions, so they hold only while the switch is at (a), and with it at (c) the display of rows P3 and P4 ends on Saturday 4 April, the objection period of row P3 ends on Monday 20 April instead of Tuesday 21 April (that of row P4 is Monday 20 April either way), and the deemed service of row P9 falls on Monday 25 May.
A period that ends on a Saturday, a Sunday or a holiday ends with the next working day (VwVfG § 31(3)).
Holidays for these cases (an input; the dates are those that federal Germany shares, for 2026 and early 2027): 1 Jan, 3 Apr, 6 Apr, 1 May, 14 May, 25 May, 3 Oct, 25 Dec, 26 Dec 2026; 1 Jan, 26 Mar, 29 Mar 2027.

| id | facts | derivation | date |
| --- | --- | --- | --- |
| K1 | formal, filed Wed 28 Jan 2026 | one month: 28 Feb 2026 is a Saturday, next working day Mon 2 Mar | check period ends Mon 2 Mar 2026 |
| K2, K3, K4 | filed Thu 29, Fri 30, Sat 31 Jan 2026 | the day 29, 30, 31 Feb does not exist: § 188(3) gives Sat 28 Feb, then Mon 2 Mar | Mon 2 Mar 2026 each |
| K5 | filed Mon 31 Jan 2028 | 2028 is a leap year: Tue 29 Feb | Tue 29 Feb 2028 |
| K6 | filed Tue 31 Mar 2026 | no 31 April: Thu 30 Apr | Thu 30 Apr 2026 |
| K7 | filed Fri 6 Mar 2026, holidays as above | 6 Apr is Easter Monday, a holiday: Tue 7 Apr; with no holidays Mon 6 Apr | Tue 7 Apr 2026 |
| K8 | filed Sun 31 May 2026 | no 31 June: Tue 30 Jun | Tue 30 Jun 2026 |
| K9 | filed Thu 30 Apr 2026 | Sat 30 May, then Mon 1 Jun | Mon 1 Jun 2026 |
| T1 | acceleration area, plant within the Directive, filed Sun 1 Feb 2026 | 30 days, day of filing not counted: 1 Feb plus 30 | Tue 3 Mar 2026 |
| T2 | the same, filed Sat 31 Jan 2026 | 31 Jan plus 30 days (February has 28) | Mon 2 Mar 2026 |
| T3 | the same, filed Wed 1 Apr 2026 | 1 May is a Friday and a holiday: Mon 4 May | Mon 4 May 2026 |
| T4 | the same as T1, the authority "extended" by two weeks | § 10a(4) no. 1: sentence 2 of § 7(1) does not apply, so no extension | Tue 3 Mar 2026 |
| E1 | formal, filed Wed 28 Jan 2026, extended | old period ends Mon 2 Mar; extension starts Tue 3 Mar, 14 days | Mon 16 Mar 2026 |
| E2 | as E1 with 2 Mar a holiday | old period ends Tue 3 Mar; extension from Wed 4 Mar | Tue 17 Mar 2026 |
| E3 | formal, filed Wed 17 Jun 2026, extended | old period ends Fri 17 Jul; extension from Sat 18 Jul, 14 days | Fri 31 Jul 2026 |
| C1 | RED plant outside an acceleration area, filed Sun 1 Feb 2026 | confirmation of completeness due 45 days after receipt | Wed 18 Mar 2026 |
| C2 | RED plant in an acceleration area, filed Sun 1 Feb 2026 | 30 days | Tue 3 Mar 2026 |
| S1 | filed Wed 28 Jan 2026, no request | start of Tue 3 Mar 2026 (the day after Mon 2 Mar) | start: Tue 3 Mar 2026 |
| S2 | filed Tue 3 Feb 2026, three documents asked for on Tue 24 Feb, arriving Mon 2 Mar, Thu 12 Mar, Mon 16 Mar | taken: from the last arrival, an event on Mon 16 Mar; 7 months: 16 Oct | decision period ends Fri 16 Oct 2026 |
| S3 | as S2, other reading: from the first arrival, Mon 2 Mar | 7 months: 2 Oct | Fri 2 Oct 2026 |
| S4 | as S2 but only two documents have arrived | taken reading: the period has not started | no date |
| S5 | filed Tue 3 Feb 2026, request answered in full on Fri 6 Mar (after the check period ended on Tue 3 Mar) | event Fri 6 Mar; 7 months: 6 Oct | Tue 6 Oct 2026 |
| S6 | as S5, answered in full on Mon 2 Mar (before the check period ended) | event Mon 2 Mar; 7 months: 2 Oct | Fri 2 Oct 2026 |
| S7 | as S5, no request | start of Wed 4 Mar; 7 months: day 3 Oct, a Saturday and a holiday | Mon 5 Oct 2026 |
| S8 | as S2, documents of a second request arrive on Mon 30 Mar | moves nothing under § 7(1) sentence 4; completeness date is Mon 30 Mar | start unchanged; completeness Mon 30 Mar 2026 |
| S9 | RED plant, filed Mon 2 Feb 2026, authority confirms completeness Mon 23 Feb | start at the latest at the confirmation: event Mon 23 Feb, earlier than the start of Tue 3 Mar; 7 months: 23 Sep | Wed 23 Sep 2026 |
| S10 | as S9, confirmation on Wed 4 Mar | the ordinance's start (Tue 3 Mar) is earlier and stays; 7 months: 2 Oct | Fri 2 Oct 2026 |
| D1 | formal, new plant, filed Wed 28 Jan 2026 | start Tue 3 Mar; 7 months: day before the 3rd of October | Fri 2 Oct 2026 |
| D2 | as D1, simplified | 3 months: day before the 3rd of June | Tue 2 Jun 2026 |
| D3 | formal, filed Sat 30 May 2026 | check period ends Tue 30 Jun; start Wed 1 Jul (the 1st): 7 months end on the day before 1 Feb: Sun 31 Jan, then Mon 1 Feb | Mon 1 Feb 2027 |
| D4 | as D3, simplified | 3 months: the day before 1 Oct | Wed 30 Sep 2026 |
| D5 | substantial change, filed Mon 30 Mar 2026 | check ends Thu 30 Apr; start Fri 1 May; 6 months: day before 1 Nov is Sat 31 Oct, then Mon 2 Nov | Mon 2 Nov 2026 |
| D6 | formal, filed Tue 3 Mar 2026, holidays as above | one month: Fri 3 Apr (holiday), Sat, Sun, Mon 6 Apr (holiday): Tue 7 Apr; start Wed 8 Apr; 7 months: Sat 7 Nov, then Mon 9 Nov | Mon 9 Nov 2026 |
| D7 | repowering in an acceleration area for a plant within the Directive, filed Mon 30 Mar 2026 | 30 days, no two-week extension: Wed 29 Apr; start Thu 30 Apr; 6 months: day before 30 Oct; the same facts in the simplified procedure: 3 months, day before 30 Jul | 6 months: Thu 29 Oct 2026; 3 months: Wed 29 Jul 2026 |
| X1 | D1, extended by 3 months for difficulty of the review | old end Fri 2 Oct; new period from Sat 3 Oct, 3 months: day before the 3rd of January, Sat 2 Jan, then Mon 4 Jan | Mon 4 Jan 2027 |
| X2 | D4, extended by 3 months | old end Wed 30 Sep; new period from Thu 1 Oct, 3 months: the day before 1 Jan | Thu 31 Dec 2026 |
| X3 | D1, extended by 2 months | from Sat 3 Oct, 2 months: the day before 3 Dec | Wed 2 Dec 2026 |
| X8 | X1 and a further extension of 2 months with the applicant's consent | from Tue 5 Jan 2027, 2 months: the day before 5 Mar | Thu 4 Mar 2027 |
| Q1 | consulted authorities asked on Mon 9 Mar 2026 | one month | Thu 9 Apr 2026 |
| Q2 | asked on Fri 3 Apr 2026 | Sun 3 May, next working day (1 May is before it) | Mon 4 May 2026 |
| Q3 | asked on Sat 31 Jan 2026 | 28 Feb, a Saturday | Mon 2 Mar 2026 |
| P1 | notice Mon 2 Mar 2026, first day of display Mon 9 Mar | one month from the first day (counted): ends the day before 9 Apr; objections two weeks after | display Wed 8 Apr, objections Wed 22 Apr 2026 |
| P2 | the same, IED plant | objection period one month from Thu 9 Apr | Fri 8 May 2026 |
| P3 | first day of display Thu 5 Mar 2026, holidays as above | display would end Sat 4 Apr; Sun; Mon 6 Apr is a holiday: Tue 7 Apr; objections two weeks later | display Tue 7 Apr, objections Tue 21 Apr 2026 |
| P4 | as P3 with no holidays | display ends Mon 6 Apr; objections Mon 20 Apr | Mon 20 Apr 2026 |
| P5 | objection period ends Wed 22 Apr 2026 | a hearing may be held from the day after | Thu 23 Apr 2026 |
| P6 | hearing called off Fri 15 May 2026 | one month | Mon 15 Jun 2026 |
| P7 | summary presentation, objection period ended Wed 22 Apr; a hearing on Tue 5 May | one month after the end, or after the hearing | Fri 22 May 2026; Fri 5 Jun 2026 |
| P8 | decision made public Mon 18 May 2026 | two weeks from Tue 19 May | deemed served Mon 1 Jun 2026 |
| P9 | decision made public Mon 11 May 2026 | two weeks end Mon 25 May, Whit Monday | deemed served Tue 26 May 2026 |
| A1 | early-start application received Mon 9 Mar 2026 | eight weeks | Mon 4 May 2026 |
| A2 | request to supplement made known Mon 9 Mar 2026 | three months | Tue 9 Jun 2026 |
| A3 | authority names Sat 4 Apr 2026 as the end of the period, without pointing to the weekend rule | Sat, Sun, Mon 6 Apr (holiday): Tue 7 Apr | Tue 7 Apr 2026 |
| P10 | decision made public Mon 11 May 2026, the other reading (VwVfG § 31(4)) | two weeks end Mon 25 May, Whit Monday, and a display that is a service period is not moved | Mon 25 May 2026 |
| R1 | existing plant dismantled Mon 15 Mar 2027 | 48 months from Tue 16 Mar 2027 end on the day numbered like the event day: Sat 15 Mar 2031, next working day | Mon 17 Mar 2031 |
| R2 | dismantled Fri 12 Mar 2027 | Wed 12 Mar 2031 is a working day | Wed 12 Mar 2031 |
| R3 | dismantled Mon 31 Jan 2028 | Sat 31 Jan 2032, next working day | Mon 2 Feb 2032 |
| R4 | the 48 months of R1 extended by 12 months | counted from the end of the old period (§ 190): from Tue 18 Mar 2031, 12 months | Wed 17 Mar 2032 |
| R5 | complete documents Mon 15 Mar 2027, five working days | Tue 16, Wed 17, Thu 18, Fri 19, then Mon 22 (Sat not counted); with Saturday counted, Tue 16 to Sat 20 | Mon 22 Mar; Sat 20 Mar 2027 |
| R6 | complete documents Fri 12 Mar 2027, five working days | Mon 15 to Fri 19 (Sat not counted); with Saturday counted, Sat 13, Mon 15, Tue 16, Wed 17, Thu 18 | Fri 19 Mar; Thu 18 Mar 2027 |
| R7 | request reached Mon 22 Mar 2027, ten working days, Fri 26 and Mon 29 Mar holidays | Tue 23, Wed 24, Thu 25, Tue 30, Wed 31, Thu 1 Apr, Fri 2, Mon 5, Tue 6, Wed 7 (Sat not counted); with Saturday counted, Sat 27 and Sat 3 Apr count and Mon 5 Apr is the tenth | Wed 7 Apr; Mon 5 Apr 2027 |
| R8 | complete documents Mon 2 Mar 2026, five working days, the Saturday counting and a count that ends on a Saturday moved on (third reading, F29) | Tue 3 to Sat 7 Mar; the Saturday end moves to Mon 9 Mar | Mon 9 Mar 2026 |
| R9 | complete documents Mon 18 May 2026, five working days, Whit Monday 25 May a holiday, third reading | Tue 19 to Sat 23 May; the Saturday end moves past Sun 24 and Whit Monday | Tue 26 May 2026 |
| R10 | request reached Tue 3 Mar 2026, ten working days, third reading | Wed 4 to Sat 14 Mar (the Saturdays 7 and 14 count); the Saturday end moves | Mon 16 Mar 2026 |
| R11 | decision made public Sat 7 Mar 2026 | first day Sun 8 Mar, two weeks end Sat 21 Mar; moved on to Mon 23 Mar (taken), Sat 21 Mar on the other reading | Mon 23 Mar; Sat 21 Mar 2026 |

BGB § 188(3) and the beginning of a day: where the first counted day is the 1st of a month, the period of months ends on the last day of the month before the last month.
So a start on Wed 1 Jul 2026 with 6 months ends on Thu 31 Dec 2026, where counting from the end of the previous period (Tue 30 Jun) as an event would give Wed 30 Dec 2026.
The tests assert the first and show the second as the other reading.

## Answer table

No answer table exists in these texts: they set periods, not fees or rates, so every answer is computed from the facts and the counting rules.
The nearest thing is the next table, which lists each period the texts set, how long it is, who it binds, what starts it and what follows its end.
The dates it yields for worked cases are in "The hand-calculated dates" above and are asserted in `bis-tests.l4`.

## Where the texts give a period, who it binds, and what it does

| period | length | who it binds | starts with | what follows its end | source |
| --- | --- | --- | --- | --- | --- |
| completeness check | one month, once extendable by two weeks; 30 days with no extension in an acceleration area for a plant within the Directive | the authority | the receipt of the application and documents (an event) | the decision period starts (sentence 4); for a plant within the Directive the authority must confirm completeness, or ask for the missing documents, within 45 days (30 in an acceleration area) | 9. BImSchV § 7(1); BImSchG § 10a(4) |
| period set for supplements | "angemessen" (§ 10(1)); set by the authority, and it "soll" not pass three months even if extended (§ 20(2)) | the applicant | the day after the authority makes it known (VwVfG § 31(2)) | the application "soll abgelehnt werden" | BImSchG § 10(1) sentence 3; 9. BImSchV § 20(2) sentence 2; VwVfG § 31(2), (3) |
| decision period | 7 months; 3 in the simplified procedure; 6 (3) for repowering, plants below 150 kW and storage in an acceleration area; 6 (3) for a substantial change | the authority | the end of the check period (the beginning of the next day), or the arrival of the first-requested documents, or at the latest the confirmation of completeness | overrun: the authority tells its supervisory authority; no deemed grant or refusal | BImSchG § 10(6a), § 10a(4) and (6), § 16(3); 9. BImSchV § 7(1) sentence 4 |
| extension of the decision period | once, up to 3 months, on a ground the text names, with reasons; a further one only on the applicant's application or consent | the authority | the end of the old period | the new end; an extension the text does not support leaves the old end | BImSchG § 10(6a) sentences 2 to 4, § 10a(6) sentence 2 |
| consultation of other authorities | one month | the other authorities | the request reaching them (sent no later than the public notice) | a silent authority is taken not to wish to comment; on the applicant's application the law and facts of the last day fix the decision | BImSchG § 10(5); 9. BImSchV § 11 |
| display | one month | the authority | the first day the notice states (about a week after the notice) | the objection period | BImSchG § 10(3) sentence 2; 9. BImSchV § 9 |
| objection period | two weeks after the end of the display; one month for an IED plant (F21) | the public | the end of the display | later objections are excluded, except those on private-law titles, which go to the ordinary courts; a hearing may be held from the next day | BImSchG § 10(3) sentences 8 to 10, (6); 9. BImSchV §§ 12(1), 14(2), 15 |
| written explanation after a called-off hearing | one month | persons whose objections were not discussed | the hearing's being called off | none stated | 9. BImSchV § 18(5) |
| statements of consulted authorities | until the end of the objection period or, if a hearing was held, until the hearing | the other authorities | the request | later statements "sollen nicht mehr berücksichtigt werden" unless the public interests raised were already known to the authority, should have been, or matter for the assessment | 9. BImSchV § 20(1) sentence 2 |
| summary presentation (plants needing an environmental impact assessment) | "möglichst" one month | the authority | the end of the objection period, or the hearing | a target, no consequence stated | 9. BImSchV § 20(1a) |
| display of the decision made public | two weeks | the authority | the day after the notice (the first day, whatever its weekday) | in the formal procedure the decision counts as served on third parties who made no objection; in the simplified procedure there is no deemed service (fork F28) | BImSchG § 10(8) sentences 3 and 10; § 19(2), (3) |
| early start forecast | eight weeks | the authority | the application's receipt | none stated | BImSchG § 8a(1) sentence 2 |
| complete replacement of a plant | 48 months; the authority may extend it for an important reason on the operator's application, with no length or cap in the text | the operator | the completed dismantling of the existing plant (an event) | the new plant is to be built by the last day; the text states nothing on an overrun or a lapsed extension | BImSchG § 16b(2) sentences 2 and 3; BGB §§ 187(1), 188(2), 190; VwVfG § 31(3) |
| involving the military and air-traffic authorities | five working days ("Werktage"; whether a Saturday counts is fork F29) | the permitting authority | the receipt of the complete application documents | none stated | BImSchG § 16b(5) sentence 3 |
| the reply of those authorities | ten working days | the military and air-traffic authorities | the receipt of the request | the time of receipt they notify is the one the authority tells the applicant (sentence 5) and from which the three months of § 16b(7) run | BImSchG § 16b(5) sentences 4 and 5 |
| deemed amendment of a permit, small change | three months | the authority | the latest time notified under § 16b(5) | the permit counts as amended as applied for, unless the authority decides first or a hearing is applied for | BImSchG § 16b(7) |
| deemed amendment of a permit, output increase | six weeks | the authority | the text names no start | the permit counts as amended as applied for, unless the authority decides first or an application under subsection (5) is made | BImSchG § 16b(8) |

## Deemed approval and deemed refusal

**Check run 2026-11-29, over the 38 deposited texts:** `grep -o -i -E` for `gilt`, `gelten`, `davon auszugehen`, `42a`, `fiktion`, `fingier`, and for `als abgelehnt`, `als erteilt`, `als genehmigt`, `als zugestellt` and `als antragsgemäß`; every hit was then read in its sentence.
The provisions that deem something are these.
- BImSchG § 10(5) sentence 3 and 9. BImSchV § 11 sentence 3: a consulted authority that gave no statement within the month: "so ist davon auszugehen, dass die ... Behörde sich nicht äußern will".
  Not an approval of the permit.
- BImSchG § 10(8) sentence 10: "gilt der Bescheid auch gegenüber Dritten, die keine Einwendung erhoben haben, als zugestellt".
  Service, not approval.
- 9. BImSchV § 13(2): a report the applicant submits "gilt ... als Sachverständigengutachten" on conditions.
  Neither approval nor refusal.
- BImSchG § 16b(7) and (8): "gilt die Genehmigung ... als antragsgemäß geändert" three months after the latest date notified under subsection (5) for a small change to an approved turbine before it is built (site moved by at most 8 metres, total height raised by at most 20 metres, rotor clearance cut by at most 8 metres), or six weeks after an output increase without structural change (subsection (6)); in each case unless the authority decides first or an application under § 10(6) (for a hearing) respectively under subsection (5) is made. **These are the only deemed approvals found.**
  They govern the amendment of a permit already granted, not the permit procedure of § 10; they are encoded (`the three months of section 16b(7) end on`; `the six weeks of section 16b(8) end on`, which answers NOTHING because the sentence names no start); the time they count from, the latest time notified under subsection (5) sentence 5 or 6, is an input (forks F10, F29).
- BImSchG § 10(6a) and 9. BImSchV §§ 7 and 20: when the decision period runs out, no text deposited deems the permit granted or the application refused: neither `als abgelehnt` nor `als erteilt` occurs anywhere.
  The encoding answers NOTHING (fork F10) and says so in the seat.
The slice brief's hint said a first reading had found none and asked for it to be checked: it was right for the procedure of § 10 and § 19 and wrong for the texts as a whole.

## What the tests found, and the checks that run them

- **A defect in the first run.**
  The first run of `bis-tests.l4` had one failing assertion in 218: the assertion that a first request for documents made on 4 March 2026, for a plant within the Directive in an acceleration area filed on Sunday 1 February 2026 (the 30 days end Tuesday 3 March), came too late (`JUST FALSE`).
  The cause was in the law module: `the first request for documents came in time` compared the day of receipt of the application with the due date, because the filing record had no field for the day of the request.
  The field `the first request was made on` was added to `bis-nouns.l4` and the comparison corrected in `bis-law-check.l4`; the expected value did not change.
  The other assertions that build a filing with a request were given the field.
- **An arithmetic slip of the encoder's, in a case.**
  In `bis-cases-seat.l4` an assertion expected a first request on 19 March 2026 to be late for an application received on Monday 2 February 2026.
  The 45th day after 2 February is Thursday 19 March (28 February is day 26); 18 March is the 45th day for a filing on Sunday 1 February.
  The code was right and the first draft of the expectation wrong.
  It was corrected after a calculation outside the encoding, and the case now asserts 19 March in time (`JUST TRUE`) and 20 March late.
  The encoder recalls no other expected value changed after a run; the history cannot show it, because each module was committed only after it passed.
- **Do the tests bite?** Sixteen mutations of a scratch copy of the modules were run against the current `bis-tests.l4` (354 assertions) on 2026-11-29, each of which turned the run red: the 1st-of-month branch of `the last day of a period of months` counted naively (10 assertions failed); no move of a last day on a weekend or holiday (62); a period that starts with the beginning of a day not counting that day (23); the 30-day check period applied outside an acceleration area (6); the reading "all the documents of the first request" ignoring documents still outstanding (4); the "no ground stated" branch of the extension dropped (3); a Saturday always counting as a working day (5); the 48 months written as 24 (5); the deemed service of § 10(8) sentence 10 given in the simplified procedure (1); a hearing allowed where § 19(4) bars the simplified procedure (2); the twin on electronic service ignoring the procedure (1); the twin that moves a Saturday end ignoring the move (4); a hearing allowed with no objection made in time (1); the conditions of § 19(4) without the exception of sentence 5 (2); a request for the decision allowed after the Widerspruchsfrist (1); a partial replacement given the 48 months (1).
  The unmutated copy had none.
  The counts are of diagnostics with the code `eval/assertion-failed`; no other error code appeared in any of the seventeen runs.
  The mutations were made to a scratch copy, deleted afterwards, and the deposited modules were not touched.
  The first six were first run against the 218-assertion file of the first commit and are repeated here on the current file, so the counts differ from the first version of this file.
- **Rows added after the first table was committed.**
  D7 (the special period in an acceleration area), the Case A dates for a plant within the Directive (the 45th day, Monday 16 March 2026) and the Case B extension (told Monday 12 October 2026, ending Friday 29 January 2027) were written into the tests before those were first run, and were re-derived with the independent calculator after the final run; every one agreed.
  The same calculator re-derived every date in the timeline scenarios below.

## Independent testing

**Who and when.**
On 2026-11-29 a separate agent session, the independent test author, wrote `tests-independent.l4` from the deposited source texts alone.
It wrote its expected answers down first, as 110 scenarios with the arithmetic by hand and a calendar program for the weekdays (the file of answers is kept outside this repository, and its SHA-256 is in the header of `tests-independent.l4`), and opened the encoding only afterwards, to learn the names and the shapes of the inputs.
Its commit is 5fd6ae125.

**What it wrote.**
88 of the 110 scenarios could be written against the encoding's inputs, as 153 assertions; the other 22 could not, because no function carried them.
Of the 16 scenarios it tagged AMBIGUOUS (two readings allowed by the text), it wrote 13, and the encoding takes the same reading as the author in 11 of them (B5, D7, D8, D9, D14, E3, E16, H1, H2, H8, J5).
Every assertion it wrote for a scenario tagged FIXED passes, with one qualification: E4, tagged FIXED ("the extension needs a ground"), was written as the weaker assertion "not JUST TRUE", which passes, while its full answer (JUST FALSE) fails in `bis-tests-disagreements.l4` (fork F9).

**What it found.**
Run with my `l4` and with main builds 98 and 112: 153 assertions, 151 satisfied, 2 failed, 0 refused, the same on all three builds.
The two that fail are scenarios the author tagged AMBIGUOUS, and each is a fork this register records.
- D13 (fork F2): received Monday 31 January 2028, the check ends on 29 February; the author expected the decision period to end on Friday 29 September 2028, the encoding gives Monday 2 October 2028.
- J4 (fork F5): the authority misses the one-month check; the author expected the duty to tell the supervisory authority (JUST TRUE), the encoding answers NOTHING.
Two disagreements did not show as failed assertions, because the author's assertion was weaker than its expected answer or the scenario could not be written: E4 (fork F9) and K5, second limb (fork F11).

**What I did.**
1. D13 and J4.
   I re-read both against the text and kept my reading of each, so both readings are now visible.
   D13: BGB § 187(1) (an event) and § 187(2) (the beginning of a day) both fit a Frist that expires at the end of a day, and the text does not choose; the reading the author took is the twin `the decision period ends, before any extension, on, the end of the check period counted as an event`, asked in the seat as "on what date would my decision period end if the end of the check period counts as an event".
   J4: the wording alone ("jede", no limiting object, and BImSchG § 10a(4) itself calls the check period a Frist) favours the author's wide reading, and the place of each sentence in the subsection on its own period favours mine; the author's reading is the function `the authority must tell its supervisory authority of an overrun of any period`, asked in the seat as its own question.
   I could equally have taken the wide reading as the encoding's answer; I kept the narrow one because the text of each sentence stands beside the period it follows, and the change is one definition if an expert prefers the other.
   The author's two assertions stay in `tests-independent.l4` unedited and fail.
   `check.sh` lists the file with 2 expected failures (`expected_failed`), and `encoding.json` names them in `expected_red`, so the run is green with the failures counted and named.
2. E4 and K5.
   I wrote the author's reading of each as an assertion in `bis-tests-disagreements.l4` (2 expected failures): for E4 `the first extension counts` with no ground stated expecting JUST FALSE, for K5 `the last day of display` for a display from 15 February 2027 expecting Sunday 14 March.
   For K5 I also built the other reading as twin functions and seat questions (`the last day of display, ending on its last day even on a weekend or holiday`, `the objection period ends on, the display ending on its last day`), and asserted both readings in `bis-tests.l4`, section J; for E4 I did not build a twin, because the input records what the authority stated and not whether a ground existed, so the encoding cannot answer "not available" without knowing that (fork F9).
   On re-reading, VwVfG § 31(4) ("Leistungen ... für einen bestimmten Zeitraum ... endet dieser Zeitraum auch dann mit dem Ablauf seines letzten Tages") fits a display the authority has to keep up for a month at least as well as § 31(3) fits it as a Frist; the author's reading is text-supported, and so is mine.
3. The scenarios that could not be written.
   Each is either modelled now, with a function, a test in `bis-tests.l4` section J, a case in the seat's cases, and where the text is open a fork, or has a row in "What is not modelled" below.
   One answer of the first encoding was an overclaim and is corrected: the seat gave a change permit the duty to tell the supervisory authority of an overrun of the decision period as a new plant has it, but § 16(3) carries § 10(6a) sentences 2 to 4 and not sentence 5 (scenario E18, fork F25); the seat now answers NOTHING for a change permit.

### Second independent pass: the functions added after the review

**Who and when.**
On 2026-11-29 a second independent test author, a separate agent session, wrote `tests-independent-added.l4` for the functions added in the review round: the 48 months of § 16b(2), the working days of § 16b(5), the display of the decision made public (§ 10(8) sentences 3 and 10), § 19(2) to (4), § 10(6) and § 10(7), and forks F27 to F29.
It wrote 96 scenarios with their expected answers first (A01 to E07: 74 it could assert, 22 it could not write, 30 tagged AMBIGUOUS), hashed them (SHA-256 736052d7072cb248929dbf27d18613602a5e23761173be2a85e69ffed614217a, in the header of its file), and then opened the encoding.
It was not blind: it had read the message bodies of the two commits that added the functions, and says so at the top of its answers and in the header of its file; it took no expected value from them.
Its commit is 7892f9514.

**What it wrote.**
135 assertions; the first run had 122 satisfied and 13 failed, 0 refused, with my `l4` and with main builds 98 and 112.

**What disagreed, and what I did.**
1. The 48 months (A06, A07 twice, A08, A20: five assertions).
   The author took the last day unmoved on a weekend or holiday, and its own answers give the moved date as its Alternative S.
   I agree with the moved date, on the text: § 16b(2) sentence 3 calls the period "die Frist nach Nummer 1", and VwVfG § 31(1) and (3) speak of every Frist, with nothing in the texts deposited that limits § 31 to periods an authority keeps.
   I corrected the five assertions to the Alternative S values in a separate commit, each with a one-line comment and the header of the file noting it; the unmoved dates stay a recorded reading in F27, and F4 now names § 16b(2) sentence 3 because A20 follows from A07.
2. The display of the decision made public (C06 to C12 and C16: eight assertions).
   The author took VwVfG § 31(4), so the display ends on its last day even on a weekend or holiday; this is fork F11, and the first independent author took the same reading for the display of the application.
   I keep the encoding's default, add 10(8) to F11's provisions, add the twin that gives the deemed service on the unmoved display (C16), and declare the eight assertions expected failures (`check.sh`, `encoding.json`); the exact reasons are in the register.
3. Readings that show no failing assertion: F28 (the author reads § 19(2) as printed: no duty of electronic service in the simplified procedure; its D07 to D09 pass against the twin) and F29 (it counts a Saturday as a Werktag; passes with the Saturday input true).
   Both are recorded in their register entries.
   The author also named a third reading of § 16b(5), unrecorded until then: if the Saturday counts and a count ends on a Saturday, VwVfG § 31(3), which names the Sonnabend, moves the end on; for a receipt on Monday 2 March 2026 that is Monday 9 March where the Saturday-counting function gives Saturday 7 March.
   I checked it: the Saturday-counting function did leave such an end on the Saturday while every other period moves under § 31(3), which is inconsistent under that reading.
   The function stays as it was, because the second author's assertions pin it, and the third reading is added as its own functions and as F29 (c); with the Saturday not counted, the reading taken, no count ends on a Saturday.
   § 16b(5) does not use the word Frist (only § 16b(2) sentence 3 does), so the argument for the move rests on the inference that "spätestens innerhalb von fünf Werktagen" sets a period within which the authority must act.
4. A19 (the extension of a period from a month-end) and B15 (whose receipt starts the ten days) named other readings too; they are recorded, A19 under F2 and B15 as the new fork F31.
   D10 (the date tested against 1 January 2028) is the new fork F30.
5. D22 was a defect: `a hearing on the objections can be held` answered yes with no objection made in time and no day, because it asks only for the procedure and the application.
   The function is left as it was, because the author's assertions pin it, its seat question now says what it does not ask, and `a hearing on the objections can be held on` asks all four (objection in time, day after the last day of the objection period, the application, the procedure).

**The 22 scenarios it could not write.**
Each is now modelled or has a row in "What is not modelled" (A09, C15, C17, D10, D12, D13, D22, D28 to D35 and E01 to E07, which is 22); the other readings it named (A19, B15, C16) have rows there too.

## What is not modelled

Scenarios the independent author could not write against the encoding's inputs, and what became of each.
"Modelled" means a function, tests, a seat question and, where the text is open, a fork; "not modelled" means a row here with the provision and the reason.

| scenario | provision | disposition | reason, or where |
| --- | --- | --- | --- |
| A9 | 9. BImSchV § 7(1) sentence 1 | modelled | `the completeness check period ends on, counted from the later of the application and the documents` and its twin from the application alone; fork F23 |
| B2, B3, B7, B8 | 9. BImSchV § 7(1) sentence 2 | modelled | `the two week extension of the check is within the text`; B7 by omission: the function asks for no consent, because the sentence names none |
| E5 | BImSchG § 10(6a) sentence 3 (reasons must be given) | not modelled | a formal duty with no period or date; the input `ground the authority gave` records what was stated, and nothing computes from whether reasons were given |
| E15 | BImSchG § 10a(6) sentences 2 and 3 | modelled | `a further extension counts, for the special period or another` answers NOTHING for the special period: the subsection says nothing on a second extension |
| E18 | BImSchG § 16(3) sentence 2 | modelled | `the authority must tell its supervisory authority of an overrun of, for the application`; fork F25 |
| F1 | BImSchG § 19(2); 9. BImSchV § 24; BImSchG § 16(2) sentence 1 | modelled | `the public notice, the display, the objection period and a hearing apply`; seat questions in both seats |
| F5 | 9. BImSchV §§ 20(1) sentence 2, 24 | not modelled | in the simplified procedure there is neither an objection period nor a hearing, so the cut-off of § 20(1) sentence 2 has no day to be computed from, and § 24 does not disapply § 20; the text gives no other cut-off |
| G4 | BImSchG § 10(5) sentence 3; 9. BImSchV § 11 sentence 3 | not modelled as a function | the presumption is that a silent authority does not wish to comment, not that it consents, so there is nothing to compute; its effect is the input of `the law and facts of this date decide the application` |
| G10 | BImSchG § 10(5) sentence 2; 9. BImSchV § 6 | not modelled | "unverzüglich", with no number of days |
| G11 | BImSchG § 10(5) sentences 9 and 10 | not modelled | the authority that wants to withhold a required consent is to give the applicant a chance to comment in a Frist the permitting authority sets, and the length is not in the text; only the exception it makes to the cut-off of § 20(1) sentence 2 is encoded, as an input |
| H7 | VwVfG § 31(3) and (4); 9. BImSchV § 14 | modelled for other dates | the author's facts (a display whose last day is Sunday 28 March 2027) cannot arise with a one-month display; both readings are asserted for a display from 7 April 2027 and from 15 February 2027 |
| H15 | 9. BImSchV § 20(1a) | modelled | `the summary presentation is owed, and its target day is` answers NOTHING for a plant that needs no environmental impact assessment |
| H16 | BImSchG § 10(6); 9. BImSchV § 12(1) | not modelled | the text gives the earliest day of the hearing (the day after the objection period) and no latest day |
| I1 | VwVfG § 31(2) and (3) | modelled | `the period the authority set ends on, counted from its length in days` |
| I5 | BImSchG § 10(1) sentence 3; 9. BImSchV § 7(1) sentence 3 | not modelled | "angemessene Frist": no length in the text, so the length is an input |
| K2 | BImSchG § 10(8) sentence 11 | modelled with an input | `the decision and its reasons may be asked for on`, with the last day of the Widerspruchsfrist as an input, because "bis zum Ablauf der Widerspruchsfrist" names a Frist the deposited texts do not give (coverage table) |
| L2 | BImSchG § 16b(7) | modelled | `the three months of section 16b(7) end on`; the only deemed approvals in the texts (fork F10) |
| L3 | BImSchG § 16b(8) | modelled as NOTHING | the sentence names no event from which the six weeks run |
| L4 | BImSchG § 10a(5) | modelled | `the procedure must be conducted electronically towards the person on` |
| A09 | BImSchG § 16b(2) sentence 2 | modelled | `the 48 months of section 16b(2) end on, for the kind of replacement` answers NOTHING for a partial replacement |
| A19 | BGB § 190; BImSchG § 16b(2) sentence 3 | modelled, other reading recorded | the extension from a month-end starts with the beginning of the next day and ends on 31 July 2030; the event reading, 30 July, has no function (fork F2) |
| B01 (the third reading) | BImSchG § 16b(5) sentences 3 and 4; VwVfG § 31(3) | modelled | the twins `... a Saturday counting but not as the last day` (fork F29) |
| B15 | BImSchG § 16b(5) sentence 4 | modelled, other reading by input | the ten days run from the authority's own receipt; a caller who holds the other reading passes the permitting authority's receipt (fork F31) |
| C15, C17 | BImSchG § 10(8) sentence 3 | modelled | `the first day of display of the decision made public`; the 14 days are asserted in section L of `bis-tests.l4` |
| C16 | BImSchG § 10(8) sentence 10 | modelled | the twin on the unmoved display (fork F11) |
| D10 | BImSchG § 10(7) sentence 2 | modelled by input | the day of service is the input; the date of the decision is the other reading (fork F30) |
| D12 | BImSchG § 10(8) sentences 1 and 3 | not modelled | whether service was replaced by public notice (sentence 1, "kann") is the authority's choice; the display and deemed-service functions presuppose it and have no input for it; the seat's question says "where the decision is made public instead of served" |
| D13 | BImSchG § 10(8) sentences 1 and 10 | not modelled | the service on a person who made an objection is replaced by the notice itself, and no deemed-service date is derived for him; the function is for third parties who made no objection, by its name |
| D22 | BImSchG § 10(6) sentence 1 | modelled | `a hearing on the objections can be held on` asks for an objection made in time and a day after the objection period; the older function looks only at the procedure and the application, and its seat question says so |
| D28 to D34 | BImSchG § 19(4) sentences 1 and 5 | modelled, with a limit | `section 19(4) bars the simplified procedure, by its conditions`; "soweit" in sentence 5 is taken as all or nothing, so a partial exception cannot be stated |
| D35 | BImSchG § 19(4) sentence 3 | modelled | `a person may object in the procedure that section 19(4) forces`; whether an association meets § 3(1) or § 2(2) UmwRG, which is not deposited, is an input |
| E01 to E05, E07 | BImSchG § 10(8) sentence 11 | modelled with an input | the last day of the Widerspruchsfrist is an input; false in the simplified procedure |
| E06 | BImSchG § 10(8) sentence 11 | not modelled | the author's date comes from a period of the law on remedies, which is not deposited; nothing asserts it |
| the switch of fork F11 and the functions that take the last day of the objection period | BImSchG § 10(3), (6); 9. BImSchV §§ 14(2), 20(1) and (1a) | follow the switch only through `bis-law-from-display.l4` | `what becomes of the objection`, `the statement of a consulted authority is left out of account`, `the earliest day of a hearing`, `the summary presentation is to be drawn up if possible by`, `the summary presentation is owed, and its target day is` and `a hearing on the objections can be held on` take that last day as an input, so they do not move when the switch does; the functions of `bis-law-from-display.l4` take the first day of display instead; the seat questions on them (`from what day can a hearing be held`, `by when is the summary presentation to be drawn up if possible`, `is a summary presentation owed for my plant and by when`, `can a hearing on the objections be held on the day I have in mind`, `what becomes of my objection`) still take the last day, and no seat question exposes the composed functions |
| the text of the exported questions that call the plain display functions | BImSchG § 10(3) and (8); VwVfG § 31(3) and (4) | descriptions state both readings | `on what date does the display end`, `on what date does the objection period end`, `on what date does the decision count as served on third parties` (alone and in `my procedure`), `until what date does the decision made public lie open`, `until what date can I object` and `until what date do the documents lie open for me` follow the switch; their `@export` descriptions say that a last day on a weekend or holiday either moves to the next working day (§ 31(3)) or stays (§ 31(4)), that the reading set in `bis-reading.l4` decides which the question gives, and that the encoder took the first and no one has ruled, so they are true with either value set; the descriptions of the twin questions say that they give the reading in which the display ends on its last day, whichever reading the question beside them gives |

The fork register has four entries for what the independent pass showed and the first register did not cover: F23 (A9, the two days of receipt), F24 (H8, an objection before the display opens, which the encoding hears), F25 (E18, the duty for a change permit) and F26 (D7, a request made after the check period ran out).
Three more came from the review of 2026-11-29: F27 (the 48 months of a complete replacement), F28 (the simplified procedure and the decision made public) and F29 (Werktage in § 16b(5)).
Two came from the second independent pass: F30 (the date tested against 1 January 2028 in § 10(7) sentence 2) and F31 (whose receipt starts the ten working days of § 16b(5) sentence 4).

## Checks run

`./check.sh` in this folder, target `main`, on 2026-11-30, after the composed functions of fork F11 got hand-calculated dates and `check.sh` ran both readings by default; the earlier runs, for 14 and 17 modules, are in the git history of this file.
The `l4` used is `l4 --version` = `dev` (sha256 247377a643a185ea8fb1dee4de9b0266621fc6df622f182a3f1e957338d66b69); `XDG_DATA_HOME` pointed at an empty folder and `JL4_LIBRARY_PATH` was unset; each run was made with nothing else running on the machine from this encoding's side, one at a time.
The default of `./check.sh` is two passes, each a full run (fork F11, (f)): pass 1 with the switch at reading (a), the reading taken, and pass 2 with it at reading (c); each pass prints its own table and its own TOTAL line, and the last line says the exit status of each.

Run 1: held to build 98, the minimum for target `main` (`L4_MAIN_BUILD=98`, no `L4_MAIN`):

```
check.sh: pass 1 of 2: reading (a) of fork F11, the reading taken, on the directory as it stands. L4_F11_READING=a runs only this pass.
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
bis-cases-seat-objector.l4                     0        26       0        0         0 |      0        26       0        0  same
bis-cases-seat.l4                              0       129       0        0         0 |      0       129       0        0  same
bis-law-applicant.l4                           0         0       0        0         0 |      0         0       0        0  same
bis-law-check.l4                               0         0       0        0         0 |      0         0       0        0  same
bis-law-decision.l4                            0         0       0        0         0 |      0         0       0        0  same
bis-law-from-display.l4                        0         0       0        0         0 |      0         0       0        0  same
bis-law-participation.l4                       0         0       0        0         0 |      0         0       0        0  same
bis-nouns.l4                                   0         0       0        0         0 |      0         0       0        0  same
bis-periods.l4                                 0         0       0        0         0 |      0         0       0        0  same
bis-reading.l4                                 0         0       0        0         0 |      0         0       0        0  same
bis-seat-objector.l4                           0         0       0        0         0 |      0         0       0        0  same
bis-seat.l4                                    0         0       0        0         0 |      0         0       0        0  same
bis-tests-disagreements.l4                     2         0       2        0         2 |      2         0       2        0  same
bis-tests-f11-switch.l4                        0       882       0        0         0 |      0       882       0        0  same
bis-tests.l4                                   0       354       0        0         0 |      0       354       0        0  same
tests-independent-added.l4                     8       127       8        0         8 |      8       127       8        0  same
tests-independent.l4                           2       151       2        0         2 |      2       151       2        0  same
TOTAL (17 modules)                            12      1669      12        0           |     12      1669      12        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
check.sh: pass 2 of 2: reading (c) of fork F11. L4_F11_READING=c runs only this pass.
F11 reading: c (VwVfG 31(4)): the MEANS line of `the taken reading of fork F11` in bis-reading.l4 is flipped in a copy of the directory; the checked-in files are untouched.
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
bis-cases-seat-objector.l4                     5        21       5        0         5 |      5        21       5        0  same
bis-cases-seat.l4                              3       126       3        0         3 |      3       126       3        0  same
bis-law-applicant.l4                           0         0       0        0         0 |      0         0       0        0  same
bis-law-check.l4                               0         0       0        0         0 |      0         0       0        0  same
bis-law-decision.l4                            0         0       0        0         0 |      0         0       0        0  same
bis-law-from-display.l4                        0         0       0        0         0 |      0         0       0        0  same
bis-law-participation.l4                       0         0       0        0         0 |      0         0       0        0  same
bis-nouns.l4                                   0         0       0        0         0 |      0         0       0        0  same
bis-periods.l4                                 0         0       0        0         0 |      0         0       0        0  same
bis-reading.l4                                 0         0       0        0         0 |      0         0       0        0  same
bis-seat-objector.l4                           0         0       0        0         0 |      0         0       0        0  same
bis-seat.l4                                    0         0       0        0         0 |      0         0       0        0  same
bis-tests-disagreements.l4                     1         1       1        0         1 |      1         1       1        0  same
bis-tests-f11-switch.l4                        0       882       0        0         0 |      0       882       0        0  same
bis-tests.l4                                  11       343      11        0        11 |     11       343      11        0  same
tests-independent-added.l4                     8       127       8        0         8 |      8       127       8        0  same
tests-independent.l4                           2       151       2        0         2 |      2       151       2        0  same
TOTAL (17 modules)                            30      1651      30        0           |     30      1651      30        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
check.sh: reading (a): exit status 0; reading (c): exit status 0.
```

Run 2: held to build 112 (`L4_MAIN_BUILD=112`; on 2026-11-29 this run left `L4_MAIN_BUILD` unset and fetched the newest main build, which was 112):

```
check.sh: pass 1 of 2: reading (a) of fork F11, the reading taken, on the directory as it stands. L4_F11_READING=a runs only this pass.
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
bis-cases-seat-objector.l4                     0        26       0        0         0 |      0        26       0        0  same
bis-cases-seat.l4                              0       129       0        0         0 |      0       129       0        0  same
bis-law-applicant.l4                           0         0       0        0         0 |      0         0       0        0  same
bis-law-check.l4                               0         0       0        0         0 |      0         0       0        0  same
bis-law-decision.l4                            0         0       0        0         0 |      0         0       0        0  same
bis-law-from-display.l4                        0         0       0        0         0 |      0         0       0        0  same
bis-law-participation.l4                       0         0       0        0         0 |      0         0       0        0  same
bis-nouns.l4                                   0         0       0        0         0 |      0         0       0        0  same
bis-periods.l4                                 0         0       0        0         0 |      0         0       0        0  same
bis-reading.l4                                 0         0       0        0         0 |      0         0       0        0  same
bis-seat-objector.l4                           0         0       0        0         0 |      0         0       0        0  same
bis-seat.l4                                    0         0       0        0         0 |      0         0       0        0  same
bis-tests-disagreements.l4                     2         0       2        0         2 |      2         0       2        0  same
bis-tests-f11-switch.l4                        0       882       0        0         0 |      0       882       0        0  same
bis-tests.l4                                   0       354       0        0         0 |      0       354       0        0  same
tests-independent-added.l4                     8       127       8        0         8 |      8       127       8        0  same
tests-independent.l4                           2       151       2        0         2 |      2       151       2        0  same
TOTAL (17 modules)                            12      1669      12        0           |     12      1669      12        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
check.sh: pass 2 of 2: reading (c) of fork F11. L4_F11_READING=c runs only this pass.
F11 reading: c (VwVfG 31(4)): the MEANS line of `the taken reading of fork F11` in bis-reading.l4 is flipped in a copy of the directory; the checked-in files are untouched.
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
bis-cases-seat-objector.l4                     5        21       5        0         5 |      5        21       5        0  same
bis-cases-seat.l4                              3       126       3        0         3 |      3       126       3        0  same
bis-law-applicant.l4                           0         0       0        0         0 |      0         0       0        0  same
bis-law-check.l4                               0         0       0        0         0 |      0         0       0        0  same
bis-law-decision.l4                            0         0       0        0         0 |      0         0       0        0  same
bis-law-from-display.l4                        0         0       0        0         0 |      0         0       0        0  same
bis-law-participation.l4                       0         0       0        0         0 |      0         0       0        0  same
bis-nouns.l4                                   0         0       0        0         0 |      0         0       0        0  same
bis-periods.l4                                 0         0       0        0         0 |      0         0       0        0  same
bis-reading.l4                                 0         0       0        0         0 |      0         0       0        0  same
bis-seat-objector.l4                           0         0       0        0         0 |      0         0       0        0  same
bis-seat.l4                                    0         0       0        0         0 |      0         0       0        0  same
bis-tests-disagreements.l4                     1         1       1        0         1 |      1         1       1        0  same
bis-tests-f11-switch.l4                        0       882       0        0         0 |      0       882       0        0  same
bis-tests.l4                                  11       343      11        0        11 |     11       343      11        0  same
tests-independent-added.l4                     8       127       8        0         8 |      8       127       8        0  same
tests-independent.l4                           2       151       2        0         2 |      2       151       2        0  same
TOTAL (17 modules)                            30      1651      30        0           |     30      1651      30        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
check.sh: reading (a): exit status 0; reading (c): exit status 0.
```

Reading the numbers: each run is exit status 0, and nothing on stderr, which is where `check.sh` says that a module's failed assertions are not at the declared lines.
Pass 1, reading (a): 17 modules, 1669 assertions satisfied and 12 failed, 0 refused, on both builds; the 12 failed are the 12 expected ones and no others, at the declared lines, and they are the 12 of the 14-module run.
`bis-tests-f11-switch.l4` has 882 assertions, all satisfied; the other 787 satisfied are the 787 of the 14-module run.
`tests-independent.l4` has 153 assertions, 151 satisfied and 2 failed, `bis-tests-disagreements.l4` has 2 assertions, both failed, and `tests-independent-added.l4` has 135 assertions, 127 satisfied and 8 failed; the 2 error diagnostics of the first and the 8 of the third are those failed assertions, the `expected` column says 2, 2 and 8, from `expected_failed` in `check.sh`.
`bis-tests.l4` has 354 assertions, `bis-cases-seat.l4` 129 and `bis-cases-seat-objector.l4` 26.
Pass 2, reading (c): 1651 satisfied and 30 failed, 0 refused, on both builds; the 30 failed are the 30 declared in `expected_failed_c` of `check.sh` and in `expected_red_reading_c` of `encoding.json`, at the declared lines; a raw `l4 run` of the six modules with failures, on my `l4` and on both main builds, gave the same line list.
Both passes are the same 1681 assertions, 1669 + 12 and 1651 + 30.
The first line of pass 2, which only that pass prints, says that the flip happened in a copy; the checked-in `bis-reading.l4` was not changed.
`python3 -I srcrefs.py check --strict` on `bis-periods.l4`, `bis-law-check.l4`, `bis-law-decision.l4`, `bis-law-participation.l4`, `bis-law-applicant.l4`, `bis-law-from-display.l4` and `bis-reading.l4`: 0 problems in each (12, 16, 42, 54, 6, 0 and 0 quote lines; the two new modules quote no source, because no new law is stated in them).
`l4 check` on each of the 17 modules of the encoding printed `Check succeeded.`, and a case-insensitive search of each output for `warning` found none.
The check does not see a different trace outcome; the encoding has no regulative rule and no `#TRACE`.
`registers/fork-register.json` validates with `register-validate.mjs fork-register` (17 rules checked, 2 skipped for want of peer files), rerun on 2026-11-30 after the F11 entry gained the switch.

Does `bis-tests-f11-switch.l4` bite?
Nineteen mutations of a scratch copy of the modules were run against it on 2026-11-30, each under reading (a) and under reading (c), with my `l4`; each turned the file red under at least one reading, and none turned it red under neither.
Red under (c) only (the switch is ignored or a pinned (a) function is called, so the two agree under (a)): the plain last day of display always giving (a) (164 assertions failed); the deemed service counting its own weeks again, as before the switch (21); a composed function for the earliest day of a hearing, for the summary day and for the "owed" wrapper each built on the pinned (a) objection period (20, 17 and 17); the plain objection period counting from the pinned (a) display (142), or only its Directive branch doing so (82); the wrapper of the deemed service for the application calling the pinned (a) display (14) or the pinned (a) deemed service (14); the plain decision display always giving (a) (42); the plain deemed service calling the pinned (a) display (21).
Red under (a) only (a twin or the reading (c) is called, so the two agree under (c)): the plain last day of display always giving (c) (164), or its (a) branch giving the twin (164); a composed function for the fate of an objection, for the hearing, for the statement and for the earliest day of a hearing each calling the twin objection period (20 each).
Red under both: the two branches of the decision display swapped (42 under each); the hearing function given the first day of display where it needs the last day of the objection period (35 and 15).
The two-pass gate itself was run over copies of the whole directory with one mistake planted, on a second machine with main builds 112 and 98 as both binaries, and each run ended with exit status 1: the deemed service counting its own weeks, and the composed functions for the earliest day of a hearing and for the summary day built on the pinned (a) objection period, were green in pass 1 and red in pass 2; the composed functions for the fate of an objection and for the hearing calling the twin objection period were red in pass 1 and green in pass 2.
Pass 1 alone, which is what a plain `./check.sh` ran before the switch had two passes, would have passed the first three.
The mutations were made to a scratch copy, deleted afterwards, and the deposited modules were not touched.

## Fork register

The full register, with the citations for each reading, is `registers/fork-register.json` (31 entries, all `resolved`: 28 resolved at encode, 3 delegated to a fact the caller states).
Every reading below marked "taken" was **taken by Claude 2026-11-29, no domain expert has reviewed it**.

**F1. Whether the BGB's counting rules govern these periods.**
(a) They do, through VwVfG § 31(1) ("Für die Berechnung von Fristen ... gelten die §§ 187 bis 193 des Bürgerlichen Gesetzbuchs entsprechend"); taken.
(b) The permitting authority is a Land authority and its Land's VwVfG could read differently; not deposited.
(c) Plain calendar counting; rejected, because a month that starts on the 31st has no plain meaning.
Why no other encoding was imported: no encoding of the BGB or VwVfG exists in this repository for these sections, and the slice named the counting rule as one to write out in this module.

**F2. Event or beginning of a day.**
(a) Receipt, arrival, request and confirmation are events (§ 187(1)); a period that starts "mit Ablauf" of another, or on a stated first day, starts with the beginning of a day (§ 187(2)); taken.
(b) Every period is counted from the last day of the one before as an event.
They differ only where the first counted day is the 1st of a month: from Wednesday 1 July 2026, six months end on 31 December 2026 under (a) and on 30 December 2026 under (b).
An extension from a month-end is such a case (BGB § 190; scenario A19 of the second independent pass): 30 April 2030 plus 3 months ends on 31 July 2030 under (a) and on 30 July 2030 under (b); only the first has a function.
An independent reader of the text took (b) for the check that ends on the last day of a month (D13: received Monday 31 January 2028, the decision period ends Friday 29 September 2028 under (b), Monday 2 October 2028 under (a)).
The seat asks both: the question on the end of the decision period and its twin "if the end of the check period counts as an event".

**F3. "mit Eingang der von der Behörde erstmalig nachgeforderten Unterlagen" (9. BImSchV § 7(1) sentence 4).**
(a) The documents of the first request, as a set: the start is the last arrival; later requests move nothing; taken.
(b) The first of them to arrive; this is how the slice brief's scope hint put it ("when the first of them arrive"), and it is asked as the twin question of every seat question on the start and end.
(c) Each request restarts the period; rejected, because "erstmalig" limits the sentence to the first request.
With three documents arriving on 2, 12 and 16 March 2026 the two readings end the period on 16 October and 2 October 2026.
What "documents filed later" does: a document asked for in a later request, or filed unasked, moves nothing under sentence 4 and moves only the date of completeness (§ 7(2) sentence 4).
A request made after the check period has run out still counts; nothing says otherwise (F15).

**F4. An extension counted from the rolled end or from the nominal end.**
(a) From the end as it moves to a working day (§ 31(3) says the period "endet" then; BGB § 190 counts from the expiry of the old period); taken.
(b) From the calendar end, and only the new end moves.
With 2 March a holiday and a filing on 28 January the two weeks end on 17 March under (a), 16 March under (b).
BImSchG § 16b(2) sentence 3 extends a Frist in the same way (F27): the 48 months of a removal on Monday 2 March 2026 end on Saturday 2 March 2030 and so on Monday 4 March; one month more ends on Thursday 4 April 2030 under (a) and Tuesday 2 April 2030 under (b) (scenario A20).

**F5. Which overruns the duty to tell the supervisory authority covers.**
(a) The decision period (§ 10(6a) sentence 5) and the consultation period (§ 10(5) sentence 8); taken.
(b) "jede Überschreitung von Fristen" covers every period of the procedure, the check period of § 7(1) included; an independent reader of the text took it (J4), and it is a live reading, not taken.
The function answers NOTHING for the check period; the seat answers the wide reading as its own question (`the authority must tell its supervisory authority of an overrun of any period`).

**F6. Whether § 7(1) sentence 4 reaches the periods of § 10a(6) and § 16(3).**
(a) It does; taken, because it is the only start rule the texts give and § 10a(4) says the period of a Directive case starts "spätestens mit der Bestätigung".
(b) It names only the Genehmigungsfrist "nach § 10 Absatz 6a Satz 1", so for the other two the texts give no start.
See also F22, which asks from where sentence 4 starts the period.

**F7. "im Falle des Absatzes 2" in § 16(3).**
(a) The change decided without public notice (§ 16(2) sentence 1) or in the simplified procedure (sentence 3); taken.
(b) Only the case of sentence 1.
A change in the simplified procedure has three months under (a), six under (b).

**F8. The ground for extending the period of § 10a(6).**
(a) "außergewöhnliche Umstände" only; the grounds of § 10(6a) sentence 2 only elsewhere; taken.
(b) § 10a(1) applies the subsections "ergänzend", so both sets of grounds reach the special period.

**F9. An extension with no ground stated.**
(a) The text requires reasons and says nothing of an extension without them: NOTHING; taken.
(b) The extension is invalid, so it is not available; an independent reader of the text froze this answer (E4), and it is a live reading, not taken.
(c) The extension stands; the duty is one of form.
The encoding cannot tell (b) from a case where a ground existed and was not stated, because the input records what the authority stated.

**F10. Deemed approval and refusal.**
(a) None in the procedure of § 10, § 19 and the Verordnung: NOTHING; taken.
The list of every provision that deems anything is under "Deemed approval and deemed refusal" above.
(b) The "gilt ... als antragsgemäß geändert" of § 16b(7) and (8) is a general rule that also reaches an overrun of § 10(6a); rejected, because those two subsections are written for an amendment of a granted permit, name their own periods and refer to § 42a(3) VwVfG.

**F11. The display period and the weekend.**
(a) The month runs from the first day the notice states, counting that day; a last day on a weekend or holiday moves to the next working day (§ 31(3)); the objection period then runs from the moved day; taken.
(b) The month runs from the day after the notice; rejected, because § 9(2) puts the beginning of the display a week after the notice.
(c) The display is a service period, so § 31(4) ends it on its last day even on a weekend; an independent reader of the text took it (K5, second limb), and the seat of the person who objects answers it as a twin.
(d) The two-week display of the decision made public (BImSchG § 10(8) sentence 3) raises the same question, and the twin `the display of the decision made public ends on, ending on its last day even on a weekend or holiday` gives the other reading: for a notice on Monday 11 May 2026 the display ends on Tuesday 26 May under (a) and on Monday 25 May under (c) (Whit Monday, 25 May 2026).
No assertion of the independent author conflicts with either; its K1 has a display that ends on a Monday.
Both are asserted in `bis-tests.l4`, section K, and asked in the seat as two questions.
(e) Two independent readers took (c), the first for the display of the application (K5), the second for the display of the decision made public and its deemed service (C06 to C12 and C16); the encoding keeps (a), and the eight assertions of the second author that state (c) against the plain functions are declared expected failures in `check.sh` and `encoding.json`.
The twins that give (c) are `the last day of display, ending on its last day even on a weekend or holiday`, `the display of the decision made public ends on, ending on its last day even on a weekend or holiday` and `the decision counts as served on third parties who made no objection on, the display ending on its last day even on a weekend or holiday`.
A notice on Saturday 7 March 2026 gives the decision's display an end on Saturday 21 March under (c) and on Monday 23 March under (a), and the deemed service falls on the same day.
Of the 254 working days of 2026 taken as the first day of a one-month display, 84 give a last day on a Saturday, Sunday or holiday (hand calculation with the independent calculator, not run in L4; nationwide holidays only), and the objection period then runs from the moved day under (a) and from the unmoved one under (c).
(f) The choice is now one definition, so that every date counted from a display follows one reading and either reading can be run against the whole suite.
`the taken reading of fork F11` in `bis-reading.l4` is the one line to change.
It is set to (a), `a display ends on the next working day`, taken by the encoder; not ruled.
The other value is `a display ends on its last day`, reading (c).
The construct was probed before it was used: a type of two constructors, a definition with no inputs that returns one of them, and an IF on it in a second module that imports it by its hyphenated name, with the calling function written before the function it calls, type-checks and gives the same answers with my `l4` and with main builds 98 and 112, for either constructor (2026-11-30).
What follows the switch, in `bis-law-participation.l4`: `the last day of display` and `the display of the decision made public ends on` keep their names and inputs and choose between a pinned reading (a) function (`the last day of display, rolling to the next working day`, `the display of the decision made public ends on, rolling to the next working day`, which hold the bodies the plain functions had) and the twins of reading (c), which are unchanged.
`the objection period ends on` and `the decision counts as served on third parties who made no objection on, for the application` call those two functions and follow with no edit.
`the decision counts as served on third parties who made no objection on` did not follow: its body counted the two weeks itself and never called the display function, and a reading of what each function calls found it; it now calls `the display of the decision made public ends on`.
The pinned reading (a) of the objection period, of the deemed service and of its wrapper are `the objection period ends on, the display rolling to the next working day`, `the decision counts as served on third parties who made no objection on, the display rolling to the next working day` and the same with `, for the application,` before the last clause; each plain function is tested against the pinned function of the reading taken.
The exported questions that call those functions follow too: `on what date does the display end`, `on what date does the objection period end`, `on what date does the decision count as served on third parties` (alone and `in my procedure`), `until what date does the decision made public lie open`, `until what date can I object` and `until what date do the documents lie open for me`.
What does not follow it: the pinned functions and the twins, which are the two oracles; and six functions that take the last day of the objection period as an input, so that the date they use is whatever the caller passes: `what becomes of the objection` (the objection in time), `the statement of a consulted authority is left out of account` (the statement arrives after the end), `the earliest day of a hearing`, `the summary presentation is to be drawn up if possible by` and `the summary presentation is owed, and its target day is` (the 9. BImSchV § 20(1a) target and its "owed" wrapper), and `a hearing on the objections can be held on` in `bis-law-decision.l4`, with the five seat questions that wrap them (`what becomes of my objection`, `from what day can a hearing be held`, `by when is the summary presentation to be drawn up if possible`, `is a summary presentation owed for my plant and by when`, `can a hearing on the objections be held on the day I have in mind`).
They are found by a search of every module of the encoding for a parameter named `the last day of the objection period`; `bis-seat.l4` and `bis-seat-objector.l4` hold the five wrappers, and `bis-law-applicant.l4` holds none.
`bis-law-from-display.l4` adds six functions, one for each, that start from the first day of display, the Industrial Emissions Directive flag and the holidays, call `the objection period ends on`, and then call the existing function; the existing functions and their inputs are unchanged, and no seat question calls the new ones.
With a hearing the summary day is counted from the hearing, so `the summary presentation is to be drawn up if possible by, counting from the first day of display` does not change with the reading when a hearing was held.
The other forks that count a period are not touched: F27 (the weekend roll of the 48 months of BImSchG § 16b(2) is its own reading), F29 (whether a Saturday counts in the working days of § 16b(5)), F4 (whether an extension counts from the rolled end) and F2 (event or beginning of a day); the switch governs F11 only.
The `@export` descriptions of the questions that follow the switch say what both readings do and that the reading set in `bis-reading.l4` decides which the question gives, so they are true with either value set; the descriptions of their twins say that they give the reading in which the display ends on its last day, whichever reading the question beside them gives (a row in "What is not modelled").
One comment above the first twin in `bis-law-participation.l4`, which said that the reading taken is "above", now says that the plain functions give (a) or (c) as the switch says; the twin functions themselves are not edited.
`./check.sh` runs the suite on both readings, because a check of one reading cannot see a wiring mistake that only shows on the other.
It is two passes, each a full run: pass 1 with the switch at (a), on the directory as it stands, and pass 2 with the switch at (c), on a temporary copy of the `.l4` files in which the one MEANS line of `bis-reading.l4` is rewritten (it stops with status 2 if that line is not present exactly once or the rewrite changes more than that line); the run is red if either pass is, exits 2 if either could not run, and takes about twice as long as one.
`L4_F11_READING=a` runs only pass 1, which is what `check.sh` did before the switch, and `L4_F11_READING=c` only pass 2; either prints one line on stderr naming the pass it skipped.
A TERM, INT or HUP to `./check.sh` is passed on to the running pass, which removes its temporary copy when the module it is running ends; a pass that did not finish, killed or otherwise, counts as exit status 2 and not as red; a KILL cannot be passed on and leaves the temporary copy behind (a known limit).
In both passes every module's failed assertions must be at the declared lines, not only as many.
What each pass catches: a plain function that ignores the switch, a deemed service that counts its own weeks, a wrapper or the Directive branch of the objection period tied to the pinned (a) function, and a composed function that calls the pinned (a) function all pass under (a) and fail under (c); a composed function that calls the twin, and a plain function that always gives (c), pass under (c) and fail under (a); the two passes together catch every one of the 19 planted mistakes listed under "Checks run".
Under (c) the suite is not green by construction, because `bis-tests.l4`, `bis-cases-seat.l4` and `bis-cases-seat-objector.l4` state (a) against the plain functions and `tests-independent-added.l4` states both; the failures expected are declared in `check.sh` (`expected_failed_c` and `expected_failed_lines_c`, with the line of every failed assertion, since 8 assertions of `tests-independent-added.l4` fail under each reading and they are not the same eight; `expected_failed_lines_a` for reading (a)) and in `encoding.json` (`expected_red_reading_c`, and the lines in `expected_red`).
Under (c) the numbers are 30 failed and 1651 satisfied, 0 refused, on my `l4` and on main builds 98 and 112 (the full output is under "Checks run"): `bis-tests-f11-switch.l4` holds all 882, the eight assertions of `tests-independent-added.l4` that state (c) (C06 to C12, C16) pass and its eight "alternative S" assertions that state (a) fail, K5 second limb in `bis-tests-disagreements.l4` passes and E4 still fails, D13 and J4 of `tests-independent.l4` do not move, and 11 assertions of `bis-tests.l4`, 3 of `bis-cases-seat.l4` and 5 of `bis-cases-seat-objector.l4` that state (a) against a plain function fail.
The prediction of those numbers was written down before the run, from a calendar written in another language that evaluated every assertion naming a function that follows the switch; it was one assertion short, because it looked for the seat question `on what date does the objection period end` under a wrong name and so did not see `bis-cases-seat.l4` line 131, and every other line matched.
`bis-tests-f11-switch.l4` holds under either reading, and it compares the plain functions with the pinned function of the reading taken.
Its grid is 14 rows of first days of display of the application (13 distinct days: 6 March 2026 appears with and without the holidays), whose last day is on a weekday, a Saturday, a Sunday, a holiday, a holiday that is also a Saturday, or a month end with no 31st; 11 rows of notices of the decision made public (10 distinct days: 11 May 2026 appears with and without the holidays), among them Saturday 7 March 2026 and Monday 11 May 2026, Whit Monday 25 May 2026; the objection period with and without the Industrial Emissions Directive; and the six dependents.
For seven first days of display each of the six composed functions is also asserted against a date, a fate or a Boolean worked out by hand from the German rules, one for each reading, chosen with an IF on the taken reading.
Every dependent changes between the two readings on at least one row: for a display from Thursday 5 March 2026 outside the Directive the display ends Tuesday 7 April under (a) and Saturday 4 April under (c), the objection period Tuesday 21 April and Monday 20 April, the earliest day of a hearing Wednesday 22 April and Tuesday 21 April, and the summary target Thursday 21 May and Wednesday 20 May.
On Tuesday 21 April an objection is heard under (a) and excluded under (c), a statement of a consulted authority is not left out of account under (a) and is under (c), and a hearing cannot be held under (a) and can under (c).
Where the weekend or a holiday absorbs the difference, the grid says so: a Saturday or Sunday last day gives the same two-week objection period under both readings when the Monday that follows is a working day, and a display from Thursday 1 January 2026 gives different display ends and the same objection period; where a holiday follows the weekend the periods split (a display from Thursday 5 March 2026 ends Saturday 4 April under (c) and gives objections until Tuesday 21 April under (a) and Monday 20 April under (c), and a display from Friday 6 March 2026, ending on Sunday 5 April with Easter Monday a holiday, splits the same way).
Only the summary target with a hearing never changes, which is by design: it is counted from the hearing.

**F12. "soll" in § 20(2) sentence 2 and § 20(1) sentence 2.**
(a) A rule with room for atypical cases, so the answer is "must unless atypical" and whether the case is atypical is stated by the caller; taken.
(b) Discretion; rejected.

**F13. The date fixed by § 10(5) sentence 4, and military interests.**
(a) The date is fixed only where a consulted authority gave no statement within the month and the applicant applied; it covers species and habitat protection for a renewable-energy plant or one making hydrogen from it; taken.
(b) Military interests: sentence 4 carves out only species and habitat protection, while sentence 6 carves out military interests for the substitute statement; so the date may govern them (sentence 4 says nothing against it) or may not (the carve-out of sentence 6 shows what the legislature meant); both are text-supported and the function answers NOTHING.
One request date stands for every consulted authority; with several, the texts do not say which authority's month fixes the date.

**F14. "Zwischen der Bekanntmachung ... und dem Beginn der Auslegungsfrist soll eine Woche liegen".**
(a) The first day of display is seven days after the day of publication; taken.
(b) Eight days.

**F15. "Die Genehmigungsfrist beginnt spätestens mit der Bestätigung der Vollständigkeit" (§ 10a(4)).**
(a) At the latest at the confirmation, an event: the earlier start wins; taken.
(b) The confirmation is the start whether earlier or later.
(c) A request after the 30 or 45 days does not postpone the start; arguable; the encoding takes the start from the arrival whatever the date of the request.
The same question for every plant is F26.

**F16. Whether a "begründeter Ausnahmefall" exists for the two-week extension.**
The authority's judgment; the encoding takes the fact that the authority extended as stated; taken.
The other reading, that the encoding should test whether an exceptional case existed, is rejected: the applicant cannot state that judgment as a fact.

**F17. § 10(9): the same periods for a Vorbescheid.**
The caller states the application as one for a new plant; no separate kind is encoded; taken.
The other reading, a separate kind of application with its own periods, is rejected: § 10(9) gives it the same subsections and no other period for it is in the texts deposited.

**F18. The amendments the site says are in the text.**
The text as printed on 2026-11-29 is applied, including the two amendments the site's Hinweis lines say are in the text but not yet finished documentarily: Art. 1 G v. 13.10.2026 I Nr. 304 (BImSchG) and Art. 5 V v. 19.11.2026 I Nr. 352 (9. BImSchV).
The amending texts are not deposited, so their commencement dates are unknown; § 25(1) of the Verordnung sends a procedure begun earlier to the amended Verordnung; taken.
The other reading, the text before those two amendments, is arguable and not taken.

**F19. An extension told after the period had ended.**
(a) The text does not say whether a lapsed period can still be extended: NOTHING; taken.
(b) It cannot.
(c) It can, as a period an authority sets can be extended retroactively (VwVfG § 31(7) sentence 2); arguable, because § 31(7) speaks of periods set by an authority and this one is set by the Act.

**F20. The holidays.**
An input, a list of dates; Saturday and Sunday are never working days (§ 31(3)).
A built-in calendar was rejected: the holidays differ by Land and no calendar is deposited; the input is taken.

**F21. The month for an Industrial Emissions Directive plant (BImSchG § 10(3) sentence 8).**
(a) The month replaces the two weeks and runs, like them, from the end of the display; taken.
With display ending Wednesday 8 April 2026 it ends Friday 8 May 2026.
(b) The month runs from the start of the display and so ends with it; rejected, because the sentence puts it where "zwei Wochen nach Ablauf der Auslegungsfrist" stood.

**F22. From where the decision period runs: the receipt, or the end of the check period (BImSchG § 10(6a) sentence 1; 9. BImSchV § 7(1) sentence 4).**
(a) The Verordnung says when the Genehmigungsfrist "beginnt": at the end of the check period, or at the arrival of the documents first asked for; taken.
(b) The Act counts the seven months "nach Eingang des Antrags und der ... Unterlagen", from the receipt, and a regulation cannot postpone that start; arguable, because sentence 4 says in terms when the period begins and is the more specific text.
(c) The date of completeness (§ 7(2) sentence 4) is the start; rejected, because sentence 4 names its own starting events.
The gap between (a) and (b) is the length of the check period, a month or more: a filing on 28 January 2026 gives an end of Friday 2 October 2026 under (a) and Friday 28 August 2026 under (b).
The tests assert (a) only.

**F23. The two days of receipt (9. BImSchV § 7(1) sentence 1).**
(a) "nach Eingang des Antrags und der Unterlagen": the month runs from the arrival of the later of the two; taken.
(b) The month runs from the day the application arrives, and the documents are checked within it whenever they come.
A filing of the application on Monday 4 January 2027 and of the documents on Monday 11 January gives a check ending Thursday 11 February under (a) and Thursday 4 February under (b).
The older functions take one date for both; the new ones take two, and the seat asks both readings.

**F24. An objection before the display opens (BImSchG § 10(3) sentence 8; 9. BImSchV § 14(2)).**
(a) The sentence sets only an upper limit ("Bis zwei Wochen nach Ablauf der Auslegungsfrist"), so an objection that arrives before the display opens is in time and is heard; taken.
(b) The right to object belongs to the procedure that the notice and display open, so an objection before then is premature; arguable, because no text deposited sets a lower bound.

**F25. The duty to tell the supervisory authority for a change permit (BImSchG § 16(3) sentence 2).**
(a) Section 16(3) applies sentences 2 to 4 of § 10(6a) and not sentence 5, and the deposited § 16 does not say that § 10(5) applies: the duty is not derivable for a change permit, NOTHING; taken.
(b) On the wide reading of F5 the duty exists for every period of every procedure.
(c) A change permit has the duty as a new plant has; rejected, and the answer of the first version of the seat, corrected after the independent pass.

**F26. A request for documents made after the check period ran out (9. BImSchV § 7(1) sentence 4).**
(a) The start is the arrival of the documents first asked for, whenever the request was made, because the sentence sets no limit on the request; taken.
(b) A request made after the end of the check period cannot postpone a start that has already happened, so the period started at the end of the check period.
A request on Saturday 20 February 2027 for an application received on Monday 11 January, the document arriving Monday 1 March, gives an end of Friday 1 October 2027 under (a) and Monday 13 September 2027 under (b).
The other reading is not asked as a twin; for a plant within the Directive `the first request for documents came in time` answers whether the request was in time (F15).

**F27. The 48 months of a complete replacement (BImSchG § 16b(2) sentence 2 no. 1 and sentence 3).**
(a) The 48 months run from the day the dismantling of the existing plant is complete, which is an event and is not counted (BGB § 187(1)); a last day on a weekend or holiday moves to the next working day (VwVfG § 31(3)), because sentence 3 itself calls the period a Frist; taken.
(b) The 48 months run from the day the dismantling begins; rejected, because the words are "nach dem Rückbau".
(c) The 48 months are a condition the operator must meet to hold the permit and not a Frist in an administrative procedure, so § 31(3) does not move the last day; arguable, and a question for a court.
The text sets no length and no cap for the extension of sentence 3, only its conditions (the operator's application, an important reason, no danger to the purpose of the Act), so the length is an input and the extension counts from the end of the old period (BGB § 190).
An independent reader first took (c) for the last day on a weekend or holiday and its own frozen answers give (a) as the alternative; I agree with (a), because sentence 3 calls the period "die Frist nach Nummer 1" and VwVfG § 31(1) and (3) speak of every Frist.
The dates on (c): a removal on 29 February 2096 gives Sunday 28 February 2100; on 2 March 2026 Saturday 2 March 2030; on 1 January 2026 Tuesday 1 January 2030; one month more from the unmoved Saturday 2 March 2030 ends on Tuesday 2 April 2030.

**F28. The simplified procedure and the decision made public (BImSchG § 19(2) and (3); § 10(7) and (8)).**
(a) The deemed service of § 10(8) sentence 10 exists in the formal procedure only: § 19(2) disapplies § 10(8) in the simplified procedure, and § 19(3) sentence 3 applies only "§ 10 Absatz 8 Satz 2 bis 9" where the applicant has the decision made public, which leaves out sentence 10; so `the decision counts as served on third parties who made no objection on, for the application` answers NOTHING in the simplified procedure, while the display of the decision (sentence 3) still exists and has its own function; taken.
(b) The duty of § 10(7) sentence 2, to serve the decision on the applicant electronically from 1 January 2028, applies in every procedure, because the cross-reference of § 19(2) to "Absatz ... 7 Satz 2 und 3" looks stale: as printed, § 10(7) sentence 2 is that duty and sentence 3 is the first of the two sentences on public notice of the decision, which are sentences 3 and 4; if the 2028 sentence was inserted after § 19(2) was written, the two sentences on public notice were once sentences 2 and 3; taken, so `the decision must be served on the applicant electronically` takes no procedure and says so in its comment, and its twin `the decision must be served on the applicant electronically, the cross-reference of section 19(2) read as printed` answers (c); both are asserted in `bis-tests.l4`, section K.
(c) The cross-reference is read as printed, so there is no duty of electronic service in the simplified procedure.
What could be established: the printed cross-references and the printed order of the sentences.
What could not: whether the numbering was different when § 19(2) was written (no earlier text is deposited), or what the legislature meant.
An independent reader took (c) (D07 to D09: no duty of electronic service in the simplified procedure); its assertions pass against the twin.
Another cross-reference in the same block does not fit: § 10(8) sentence 9 speaks of a request "nach Satz 11", and § 19(3) sentence 3 applies only "Satz 2 bis 9", so sentence 11 is not applied where the applicant has the decision made public in the simplified procedure; `the decision and its reasons may be asked for on` answers false there, as printed.

**F29. "Werktage" in § 16b(5) sentences 3 and 4, and the numbering of § 16b(5).**
(a) A Werktag is a day that is not a Sunday, a holiday or a Saturday, because VwVfG § 31(3) and BGB § 193 both name those three as the days replaced by "der nächste Werktag"; § 16b(5) uses the word without defining it; taken.
(b) A Werktag is any day that is not a Sunday or a holiday, so a Saturday counts in a count of five or ten working days; an independent reader took this as its primary reading, and its assertions pass against the Saturday input.
(c) A Saturday counts, and a count that ends on a Saturday moves on to the next day that is no Saturday, Sunday or holiday, because VwVfG § 31(3) names the Sonnabend: for a receipt on Monday 2 March 2026 five working days end on Saturday 7 March under (b) and on Monday 9 March under (c), and from Monday 18 May 2026 on Tuesday 26 May under (c), past Whit Monday.
The functions with the Saturday input keep (b) as it was; (c) is `the military and air-traffic authorities are to be involved by, a Saturday counting but not as the last day` and the one for the ten days.
§ 16b(5) does not use the word Frist (only § 16b(2) sentence 3 does), so the argument for (c) rests on the inference that "spätestens innerhalb von fünf Werktagen" sets a period within which the authority must act; with the Saturday not counted, the reading taken, no count ends on a Saturday and the question does not arise.
No new rule for working days is missing: `bis-periods.l4` already treats Saturday, Sunday and holidays as non-working for a Frist (F20).
The open point is only whether a Saturday counts in a count of Werktage.
Both readings are computed: `the day is a working day` and the two functions take the input `a Saturday counts as a working day`, which is also an input of the two seat questions, and both are asserted in `bis-tests.l4`, section K.
A finding on the numbering of § 16b(5), from the printed text of the deposit (`bimschg-16b.txt`, line 11): sentence 1 "Werden ...", 2 "Wird der Standort ...", 3 "Unverzüglich ... innerhalb von fünf Werktagen ... zu beteiligen", 4 "Diese Behörden teilen ... zehn Werktagen ... mit", 5 "Die Genehmigungsbehörde teilt den spätesten nach Satz 6 mitgeteilten Zeitpunkt dem Antragsteller mit", 6 "Im Fall der Ergänzung ... die Sätze 4 und 5".
Sentence 5 refers to "Satz 6", and sentence 6 applies sentences 4 and 5 again to a supplemented application, so read plainly sentence 5 refers to a sentence that itself applies sentence 5; the sentence by which the authorities communicate the time of receipt is sentence 4.
That is an apparent error in the printed text, probably meaning sentence 4 or sentences 4 and 6; § 16b(7) refers to "Absatz 5 Satz 5 oder 6" for the notified time, which can be read to fit the printed order (sentence 5, or sentence 6 for a supplemented application) and can as well be read as pointing at sentences 4 and 5 of an earlier numbering.
What could be established: the printed order and every reference.
What could not: whether the numbering differed in an earlier text (none is deposited), or which sentence the legislature meant by "Satz 6" in sentence 5.
The encoding does not depend on it: the time notified is an input of `the three months of section 16b(7) end on`.

**F30. The date tested against 1 January 2028 in § 10(7) sentence 2.**
(a) The day the decision is served, because the sentence is about service ("zuzustellen") and dates the duty with "ab dem"; taken.
(b) The date of the decision, so a decision dated before 2028 is served on paper even if served in 2028.
A decision dated Thursday 30 December 2027 and served on Monday 3 January 2028 gives a duty of electronic service under (a) and none under (b).
The function takes a date, so a caller who holds (b) passes the date of the decision; both are asserted in `bis-tests.l4`, section L.
An independent reader named both and took (a) as its primary (D10).

**F31. Whose receipt starts the ten working days of § 16b(5) sentence 4.**
(a) The receipt of the complete documents, with the permitting authority's request, at the military or air-traffic authority itself, because the sentence says "nach Eingang" and speaks of "den jeweiligen Zeitpunkt des Eingangs"; taken.
(b) The receipt at the permitting authority.
If the permitting authority received the documents on Monday 2 March 2026 and the military authority on Friday 6 March, ten working days with the Saturday counting end on Wednesday 18 March under (a) and on Friday 13 March under (b).
The function takes a date, so a caller who holds (b) passes the permitting authority's receipt; both are asserted in `tests-independent-added.l4` (B15 and B10).
An independent reader named both and took (a) as its primary (B15).

## WHAT THE TIMELINE SHOWS THAT A TREE CANNOT

A tree of the permit procedure says "the authority has a month to check, then seven months to decide, and may extend".
It cannot say which day those months end on, because three things interlock: where each period's last day falls (a month that starts on the 31st, a Saturday, an Easter Monday), whether the next period starts that day or the next (an event or the beginning of a day), and whether anything the applicant does moves the start.
Each scenario below is asserted in `bis-tests.l4`, `bis-cases-seat.l4` or `bis-cases-seat-objector.l4`; the dates were re-derived with the independent calculator (see "What the tests found").

**1. One filing, from the filing to the overrun (K1, D1, X1; Case A).**
A wind turbine on a new site outside an acceleration area, filed Wednesday 28 January 2026.
- One month from 28 January ends on 28 February, a Saturday, so on Monday 2 March 2026 (BGB § 188(2); VwVfG § 31(3)); on 3 March the check period has ended.
- A plant within the Directive: the authority must confirm completeness, or ask for what is missing, within 45 days: day 45 is Saturday 14 March, so Monday 16 March (BImSchG § 10a(4) sentence 1 no. 2 for the confirmation, sentence 2 for the request for what is missing).
- The decision period starts with the beginning of Tuesday 3 March and runs seven months, to Friday 2 October 2026 (§ 7(1) sentence 4; BImSchG § 10(6a) sentence 1; BGB § 187(2), § 188(2)).
- On Saturday 3 October, with no extension, the period is overrun and the authority must tell its supervisory authority (BImSchG § 10(6a) sentence 5); the application does not count as granted or refused, because no text deposited says so.
- What is owed on the overrun: the only consequence the deposited texts attach is the authority's duty to tell its supervisory authority.
  A search of every deposited section for `Gebühr`, `Entschädigung`, `Zinsen`, `Schadensersatz`, `Erstattung`, `Untätigkeit` and `Ersatz` found no payment, interest, damages, fee reduction or fiction on an overrun (the only hits are `Ersatzmaßnahmen`, nature-conservation offsets).
  Whether the applicant can go to court over a late decision is outside the texts deposited (OQ5).
- If the authority told the applicant on Monday 21 September that it extends by three months for the difficulty of the review, the new period runs from Saturday 3 October to Saturday 2 January 2027, which moves to Monday 4 January 2027 (BImSchG § 10(6a) sentences 2 and 3; BGB § 190); a further extension is possible only on the applicant's application or consent, and two more months then end on Thursday 4 March 2027 (sentence 4).

**2. The same facts, differing only in the order of events (S5, S6, S7; Case C).**
Filed Tuesday 3 February 2026; the check period ends Tuesday 3 March.
- The authority asked on 24 February for one document, and the applicant sent it on Monday 2 March, before the check period ended: the decision period starts then and ends Friday 2 October 2026.
- Sent on Friday 6 March, after it: the period starts then and ends Tuesday 6 October 2026.
- No request: the period starts on Wednesday 4 March and its seventh month ends on Saturday 3 October, a holiday, so on Monday 5 October 2026.
- With three documents arriving on 2, 12 and 16 March, the period starts with the last arrival on the taken reading (end Friday 16 October) and with the first on the other (end Friday 2 October); with only two arrived it has not started on the first reading (F3).
- Provisions: 9. BImSchV § 7(1) sentences 3 and 4; BGB § 187(1) for an arrival, § 187(2) for the day after the check period.

**3. An acceleration area, the 30-day check and the special period (D7, X6, Case B).**
A repowering in an acceleration area, filed Monday 30 March 2026.
- The check period is 30 days with no two-week extension: it ends Wednesday 29 April 2026, the same day by which the authority must confirm completeness or ask for what is missing (BImSchG § 10a(4) sentence 1 nos. 1 and 2, and sentence 2).
- The decision period starts with Thursday 30 April and is six months: it ends Thursday 29 October 2026 (BImSchG § 10a(6); BGB § 188(2)); here the first counted day is not the 1st, so the two ways of counting a start (F2) agree.
- An extension is for "außergewöhnliche Umstände" only: three months, told on Monday 12 October, run from Friday 30 October to Friday 29 January 2027 (§ 10a(6) sentence 2); an extension for the difficulty of the review is not within the text on this period (F8).

**4. The month-end trap (D3, D4, X2; Case D).**
A project in the simplified procedure, filed Saturday 30 May 2026.
- The check ends Tuesday 30 June; the decision period starts on Wednesday 1 July, the 1st, and three months end on Wednesday 30 September 2026 (BGB § 188(2) second alternative: the day before 1 October).
- Extended by three months, told on 15 September: the new period starts with the beginning of 1 October and ends on Thursday 31 December 2026 (BGB § 190, § 188(2)); counting it as an event on 30 September would end it on Wednesday 30 December 2026 (F2).
- On Friday 1 January 2027 the period is overrun and the authority must tell its supervisory authority (BImSchG § 10(6a) sentence 5).
- For a formal procedure filed the same day, the same start gives Monday 1 February 2027: the seventh month ends on Sunday 31 January.

**5. Notice, objections, the hearing and the law that applies (Q1, P1, P2, P5, P8; Cases E and F).**
- The permitting authority asks the other authorities for their statements on Monday 9 March 2026; one month ends Thursday 9 April (BImSchG § 10(5) sentence 3; 9. BImSchV § 11).
- One authority is silent and the applicant applied: the law and facts of Thursday 9 April decide the application, species and habitat protection included for a wind turbine (§ 10(5) sentence 4); for military interests the encoding answers NOTHING.
- The notice is made on Monday 2 March and states Monday 9 March as the first day of display: the documents lie open until Wednesday 8 April, objections are possible until Wednesday 22 April, and a hearing can be held from Thursday 23 April (BImSchG § 10(3) sentences 2 and 8, (6); 9. BImSchV §§ 9, 12(1)); for a plant under the Industrial Emissions Directive objections run to Friday 8 May.
- An objection on 23 April is excluded; one on a private-law title goes to the ordinary courts, on time or late (§ 10(3) sentences 9 and 10).
- A statement of a consulted authority that arrives after 22 April (or, if a hearing was held, after the hearing) "soll" not be taken into account, unless the public interests raised were already known to the authority, should have been, or matter for the assessment (9. BImSchV § 20(1) sentence 2).
- The decision made public on Monday 18 May counts as served on third parties who made no objection on Monday 1 June (BImSchG § 10(8) sentences 3 and 10).

## Open questions for a German-law domain expert

- OQ1: first F11, the weekend and holiday end of every display period, on which two independent readers took the other reading from the encoding and which moves the objection period, the earliest day of a hearing and the deemed service; then the readings of F2, F3, F4, F6, F22, F26, F27, F29, F30 and F31, which decide the day a period ends in a handful of cases; and F5 and F25, which decide whether a duty to inform the supervisory authority exists for the check period and for a change permit.
- OQ2: § 25(1) of the Verordnung sends a procedure begun before an amendment to the amended Verordnung; whether the two amendments the site marks as not yet documentarily processed (Art. 1 G v. 13.10.2026 I Nr. 304 for the BImSchG, Art. 5 V v. 19.11.2026 I Nr. 352 for the Verordnung) are in force for a filing on a given day, and whether the BImSchG has a transitional provision of its own (none is deposited) (F18).
- OQ3: which Land's holiday calendar the authority applies, and whether the Land's VwVfG § 31 reads like the federal one (F1, F20).
- OQ4: BImSchG § 16b(5) sentences 3 and 4 count in "Werktage", and the texts deposited do not say whether a Saturday is one; the encoding takes it not to be and gives the other reading as an input (F29).
  § 16b(7) and (8), the only deemed approvals in these texts, are encoded, but the interplay with § 42a(3) VwVfG, which they apply and which is not deposited, has not been read.
  Also for the expert: the "Satz 6" inside § 16b(5) sentence 5 (F29), and the cross-reference of § 19(2) to § 10(7) "Satz 2 und 3" (F28).
- OQ5: whether a decision period that "has not started" because documents the authority asked for are outstanding can run for ever, and what remedy the applicant has; the texts deposited do not answer, and appeals and courts are outside this slice.
- OQ6: whether a period an authority names as a calendar date (A3) ends with the next working day when it falls on a weekend; the encoding applies VwVfG § 31(3) to it unless the authority pointed to the weekend rule when it named the day, and the text of § 31(3) does not say what the pointing must look like.

## Before this is worth relying on

- A domain expert reads each module against the German text (the pipeline's HG1), starting with F11, then `bis-periods.l4` and F2, F3, F4.
- `bis-tests.l4` and the cases were written by the encoder from the text; two independent authors have written a pass each (`tests-independent.l4`, 153 assertions, and `tests-independent-added.l4`, 135, described under "Independent testing"), and ten of their assertions fail on purpose because the text allows two readings.
  No domain expert has read either file against the German text.
- The Land statutes that carry the counting rules for the authorities that actually decide the applications are not deposited.
- Nothing here decides appeals, courts or fees, and nothing here is advice to an applicant.

