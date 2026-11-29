# NOTES -- 9. BImSchV and BImSchG, the time limits of the permit procedure (wind turbines as the worked case), L4 encoding by agent `bis` (Sonnet 5.5, solo)

**Status of this file, 2026-11-29: working draft.**
This version holds the scope, the coverage table, the hand-calculated dates and the list of forks.
It was written before any assertion was run.
The `check.sh` output, the fork register in full and the timeline section are added when the modules are checked.

## What is encoded

The time limits of the permit procedure for a plant that needs a BImSchG permit, and what attaches to each: who must do what by when, what starts a period, what extends it, and what follows an overrun.
The worked case is a wind turbine, which is a plant within Directive (EU) 2018/2001 and so brings BImSchG § 10a into play.
The texts are the reading versions of gesetze-im-internet.de read on 2026-11-29: the 9. BImSchV, BImSchG §§ 8a, 10, 10a, 12, 16, 16b and 19, BGB §§ 187 to 193, and VwVfG § 31 (an addition to the slice's list, because it is the text that applies the BGB's counting rules to administrative procedure).
Each text is deposited one file per section in `../../registers/source-bundle/` with the site's Stand lines in its `.meta.json`.
The target compiler is `main`, build 98 or later.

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
Every rule carries an `@ref` with source locators; the quotations are slices of the deposited files, copied by a script from the file and the line, and `srcrefs.py` checks them.

## Coverage table

Every provision of the texts in scope, by number and heading, with its disposition.
`encoded` means a function answers it; `inert` means the provision is quoted or its effect is an input, and no function turns on it; `out-of-scope` carries its reason; `deferred` carries its reason.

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
| § 7(1) sentence 1 | Prüfung der Vollständigkeit | encoded | `the completeness check period before any extension ends on` |
| § 7(1) sentence 2 | the once-only extension by two weeks | encoded | `the two week extension of the check counts`, `the completeness check period ends on` |
| § 7(1) sentence 3 | request to supplement | encoded | the trigger of the second limb of sentence 4; the applicant's period is an input |
| § 7(1) sentence 4 | start of the Genehmigungsfrist | encoded | `the arrival that starts the decision period after a request`, `when the decision period starts` |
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
| § 20(1a) | zusammenfassende Darstellung | encoded | sentence 3 only: `the summary presentation is to be drawn up if possible by`; the rest is the content of the assessment |
| § 20(1b) | Bewertung der Umweltauswirkungen | out-of-scope | content of the assessment |
| § 20(2) sentence 1 | Ablehnung | inert | refusal when the requirements are not met |
| § 20(2) sentence 2 | supplement period of at most three months | encoded | `the application should be refused for want of the documents`, `the period set stays within the three months the text expects` |
| § 20(3), (4) | refusal, other ending of the procedure | inert | duties to notify; no period |
| § 21 | Inhalt des Genehmigungsbescheids | out-of-scope | content of the permit; its only periods are monitoring intervals that are permit conditions |
| § 21a | Öffentliche Bekanntmachung des Bescheids | inert | refers to BImSchG § 10(8), which is encoded |
| §§ 22, 23, 23a | Teilgenehmigung, Vorbescheid, Raumverträglichkeitsprüfung | out-of-scope | other kinds of decision; BImSchG § 10(9) applies § 10(1) to (8) to a Vorbescheid, so the same functions compute its periods (fork F17) |
| § 24 | Vereinfachtes Verfahren | encoded | in the simplified procedure the participation functions do not apply (module comment); `the months of the decision period` |
| § 24a | Zulassung vorzeitigen Beginns | inert | the period is BImSchG § 8a(1) sentence 2, which is encoded |
| §§ 24b, 24c | Verbundene Prüfverfahren; Interessenkonflikte | out-of-scope | no period |
| § 25 | Übergangsvorschrift | inert | a procedure begun before an amendment is finished under the amended Verordnung: which text applies to a pending application is an open question (Q2) |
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
| § 10(3) sentence 2 | display for one month | encoded | `the last day of display` |
| § 10(3) sentences 3 to 7 | how the documents are made available | out-of-scope | no period |
| § 10(3) sentence 8 | objections until two weeks after the display (one month for an IED plant) | encoded | `the objection period ends on` |
| § 10(3) sentences 9 and 10 | preclusion; objections on private-law titles | encoded | `what becomes of the objection` |
| § 10(3a), (4) | recognised associations; content of the notice | out-of-scope | no period |
| § 10(5) sentences 1 and 2 | consulting authorities; passing statements on | inert | "unverzüglich" with no date |
| § 10(5) sentence 3 | one month; deemed wish not to comment | encoded | `the consultation period ends on` |
| § 10(5) sentence 4 | law and facts at the end of the consultation period | encoded | `the law and facts of this date decide the application`, `that date also governs the interest` |
| § 10(5) sentences 5 to 7 | an expert opinion or the authority's own statement instead | inert | the date of sentence 4 governs them (sentence 6); military interests: fork F13 |
| § 10(5) sentence 8 | the authority tells its supervisory authority of every overrun | encoded | `the authority must tell its supervisory authority of an overrun of` |
| § 10(5) sentences 9 and 10 | consent that a consulted authority means to withhold | encoded | the input `the authority means to withhold a consent the law requires` of `the statement of a consulted authority is left out of account` |
| § 10(5) sentence 11 | coordination of other permits | out-of-scope | no period |
| § 10(6) | hearing on the applicant's application; online consultation of at least a week | encoded | `the earliest day of a hearing`, `the online consultation period is at least a week` |
| § 10(6a) | decision period: seven months, three in the simplified procedure, one extension, further extension, overrun | encoded | `the months of the decision period`, `the first extension counts`, `the further extension counts`, `the decision period ends on`, `the decision period has been overrun by` |
| § 10(7) | service of the decision | encoded | sentence 2 only: from 1 January 2028 electronically (`the decision must be served on the applicant electronically`) |
| § 10(8) | public notice instead of service | encoded | sentences 3 and 10: `the decision counts as served on third parties who made no objection on` |
| § 10(8a) | publication of IED documents | out-of-scope | no period to compute |
| § 10(9) | the same for a Vorbescheid | inert | fork F17 |
| § 10(10), (11) | powers to make regulations | out-of-scope | machinery |
| § 10a(1) | Sonderregelungen: scope | encoded | the input `plant within Directive 2018/2001` |
| § 10a(2), (3) | single point of contact; procedure manual | out-of-scope | no period |
| § 10a(4) | § 7 of the Verordnung with changes: 30 days, no extension, confirmation within 30 or 45 days | encoded | `the thirty day check period of section 10a(4) applies`, `the authority must confirm completeness, or ask for the missing documents, by`, `the first request for documents came in time`, `when the decision period starts` |
| § 10a(5) | electronic procedure from 21 November 2025 | inert | a rule of form, not a period |
| § 10a(6) | six months (three, simplified) for repowering, plants below 150 kW and storage in an acceleration area; extension in exceptional circumstances | encoded | `the special period of section 10a(6) applies`, `the months of the decision period`, `the first extension counts` |
| § 12(2a) | reservation of later conditions where an authority does not respond in time | encoded | `the permit may be granted with a reservation of later conditions because of a late response` |
| § 12 (rest) | Nebenbestimmungen | out-of-scope | content of the permit |
| § 16(1), (4), (5) | when a change needs a permit | out-of-scope | substantive; the application is taken as one that needs a permit |
| § 16(2) | no public notice for a change at the applicant's request | inert | an input (`public notice and display are waived`) |
| § 16(3) | six months for a substantial change, three in the case of (2); § 10(6a) sentences 2 to 4 apply | encoded | `the months of the decision period` (fork F7) |
| § 16b(1) to (4), (9) | Repowering: what is examined, distance, consent of the operator | out-of-scope | substantive |
| § 16b(5) to (8) | type change before construction; output increase: authorities for military and air traffic within five working days, reply within ten, a permit deemed amended after three months or six weeks | deferred | contains the only deemed approvals in the texts deposited (fork F10); it governs an amendment of a permit already granted, a different procedure from the one this slice times; reason for deferral recorded in "Open questions" (Q4) |
| § 19(1) | Vereinfachtes Verfahren | encoded | `the kind of procedure` |
| § 19(2) | provisions that fall away in the simplified procedure | encoded | module comment of `bis-law-participation.l4` and `the kind of procedure` |
| § 19(3), (4) | applicant's request for the formal procedure; safety distance | encoded | `the kind of procedure` |
| § 23b | störfallrechtliches Genehmigungsverfahren | out-of-scope | a permit for plants that need none under § 4; a separate procedure |
| §§ 1 to 7a, 9, 11, 13 to 15, 17, 18, 20 to 67 | the rest of the Act | out-of-scope | technical requirements, emission limits, other procedures, appeals, fees |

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
| VwVfG § 31(2) | a period an authority sets starts the day after notification | inert | agrees with the event type of start used for the consultation period |
| VwVfG § 31(3) | end on a weekend or holiday moves to the next working day | encoded | `the next working day on or after`; sentence 2 in `the period the authority set ends on` |
| VwVfG § 31(4), (5) | a service period; a date set by the authority | inert | considered for the display period (fork F11) |
| VwVfG § 31(6) | periods in hours | out-of-scope | no period is in hours |
| VwVfG § 31(7) | extending a period the authority set, also retroactively | inert | considered for an extension told after the period ended (fork F9) |

## The hand-calculated dates

Rules used, each from the quoted text.
A period that starts with an event during a day does not count that day (BGB § 187(1)); a period of months then ends on the day of the last month numbered like the event day, or on that month's last day if it has none (§ 188(2) first alternative, (3)).
A period that starts with the beginning of a day counts that day (§ 187(2)); a period of months then ends on the day before the day of the last month numbered like the first counted day, or on that month's last day if there is none (§ 188(2) second alternative, (3)); when the first counted day is the 1st, that is the last day of the month before.
A period of days ends on its last day (§ 188(1)); a period of weeks is counted like days, seven to the week.
An extension is counted from the end of the old period (§ 190).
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

BGB § 188(3) and the beginning of a day: where the first counted day is the 1st of a month, the period of months ends on the last day of the month before the last month.
So a start on Wed 1 Jul 2026 with 6 months ends on Thu 31 Dec 2026, where counting from the end of the previous period (Tue 30 Jun) as an event would give Wed 30 Dec 2026.
The tests assert the first and show the second as the other reading.

## The forks found so far

Each is entered in the fork register with its readings, the one taken and the text for each.
The register is completed when the tests have run.

- F1: whether the BGB's counting rules govern these periods (VwVfG § 31(1)), and which Land's VwVfG applies.
- F2: for each period, whether it starts with an event or with the beginning of a day.
- F3: "mit Eingang der von der Behörde erstmalig nachgeforderten Unterlagen" (§ 7(1) sentence 4).
- F4: whether an extension runs from the end of the old period before or after the move to a working day.
- F5: which overruns the duty to tell the supervisory authority covers.
- F6: whether the start rule of § 7(1) sentence 4 reaches the periods of § 10a(6) and § 16(3).
- F7: "im Falle des Absatzes 2" in § 16(3).
- F8: the grounds for an extension of the six-month period of § 10a(6).
- F9: an extension without a stated ground, or told after the period ended.
- F10: deemed approval and deemed refusal.
- F11: whether the display period moves to a working day.
- F12: "soll" in § 20(1) sentence 2 and § 20(2) sentence 2.
- F13: the fixed date of § 10(5) sentence 4, and military interests.
- F14: the one-week gap of § 9(2).
- F15: "spätestens mit der Bestätigung der Vollständigkeit" (§ 10a(4)).
- F16: whether a justified exceptional case for the two-week extension is a fact the applicant can state.
- F17: § 10(9): the same periods for a Vorbescheid.
- F18: the amendments the site's Hinweis lines say are in the text.

## Open questions for a German-law expert

- Q1: the readings of F3, F4 and F6 above.
- Q2: whether § 25 of the Verordnung makes a pending application subject to the text as amended on 2026-11-24 (the XML's date) or to the earlier text.
- Q3: which Länder's holiday calendars the authority applies, and whether the Land's VwVfG § 31 reads like the federal one.
- Q4: § 16b(5) to (8) BImSchG are not encoded; they hold the only deemed approvals in these texts and belong to a follow-up slice.
