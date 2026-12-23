# Notes — Turkish Law on National Holiday and General Public Holidays (Law No. 2429)

The encoding was written by the contributor `mfurkanakinci` (their commit `f0c2a46bd`, unchanged).
Commons' review of 2026-12-22 added the commits listed under "Changes made on review (2026-12-22)" on top of it.
That review was made with the help of Claude, an AI model, and nobody has reviewed the encoding or these notes as a whole.
A reading of Turkish law in this file is a question for a Turkish lawyer, not a ruling.

## Scope

This encoding answers two questions of a worker, a citizen or a business, from `../../registers/source-bundle/tr-2429-tr.txt` (Law No. 2429, *Ulusal Bayram ve Genel Tatiller Hakkında Kanun*, accepted 1981-03-17, Official Gazette 1981-03-19) and `../../registers/source-bundle/tr-2429-historical-tr.txt`.
What a calendar date is under Articles 1 and 2: the National Holiday of 29 October, with its eve from 13:00 on 28 October (Article 1); the official holidays of Article 2(A); the Ramazan and Kurban Bayramı days and eves of Article 2(B), whose dates the caller supplies, and the answer that names both days where a Bayram falls on a day that Articles 1 and 2 also name; the general holidays of Article 2(C), with 1 May from Law No. 5892 (2009-04-27) and 15 July from Law No. 6752 (2016-10-29); the Saturday after a Friday holiday (Article 2(D), second sentence); Sunday as the weekly rest day (Article 3(A)); and an ordinary Saturday, on which the weekly rest begins at 13:00 at the latest (Article 3(A), second sentence).
The fourth sentence of Article 2(D) ("29 Ekim günü özel işyerlerinin kapanması zorunludur") appears only as the name of the answer for 29 October.
What the weekly rest rule is on a date: Sunday (Article 3(A)), with Article 3(C) for an essential food or clothing shop given as a note on that answer and Law No. 7033's repeal of Law No. 394 (2017-07-01) as its date.
Not encoded: the first and third sentences of Article 2(D) (which offices close, the saving of the special laws of bodies that must work continuously); the second sentence of Article 1 (State ceremonies); the check of a given rest period against the 35 hours of Article 3(A); Article 3(B) (the weekly rest provisions of other laws are saved; the Sunday and Saturday answers of the date question name it and do not apply it); the dates of Ramazan and Kurban Bayramı, which are inputs.
The coverage table has the row for each paragraph.
The deposit holds only the articles it holds, and nothing outside it has been read for this encoding.

## Seat

Primary seat: `tr-2429-seat.l4` (worker, citizen, or business checking a calendar date).
Month, day and weekday are derived from the input `DATE` via `daydate`.
No further seat layer.

## Source text

Deposited in `../../registers/source-bundle/tr-2429-tr.txt` (Mevzuat Bilgi Sistemi consolidated extract of Articles 1, 2 and 3), exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.
Companion historical provisions are in `../../registers/source-bundle/tr-2429-historical-tr.txt`: Law No. 5892 (line 1: accepted 22/4/2009, Official Gazette 27/4/2009; Articles 1 and 2 at lines 2-5), Law No. 6752 (line 7: Official Gazette 29/10/2016; Articles 2 and 3 at lines 8-11) and Law No. 7033 (line 13: Official Gazette 1/7/2017; Article 1 at line 14 and Article 89 at lines 16-19).
The text of Articles 2 and 3 before these amendments is not deposited, and neither is the Law's own commencement.

## Temporal vintages modelled

1. **Law No. 5892 (`2009-04-27`)**: added 1 May (*Emek ve Dayanışma Günü*) to Article 2(C) as a general public holiday. Its Article 2 says it enters into force on publication (historical line 5). Before 27 April 2009, 1 May is not a holiday of Article 2.
2. **Law No. 6752 (`2016-10-29`)**: added 15 July (*Demokrasi ve Milli Birlik Günü*) to Article 2(C). Its Article 3(1) says it enters into force on publication (historical line 11). Before 29 October 2016, 15 July is not a holiday of Article 2.
3. **Law No. 7033 (`2017-07-01`)**: Article 1 repealed Law No. 394 (*Hafta Tatili Kanunu*); Article 89(b) says its articles other than those listed in (a) enter into force on publication (historical lines 14 and 16-19). Used only for the note on Article 3(C).

## Modelling notes

- **Republic Day (Article 1; Article 2(D), last sentence):** the sole National Holiday (*Ulusal Bayram*) is 29 October; it starts on 28 October at 13:00, so the answer for 29 October carries 1.5 days and the answer for 28 October the start hour 13. Private workplaces must close on 29 October, which is the name of that answer; where the caller gives a Bayram's day or eve for 29 October, the answer names the Bayram too (fork F4).
- **Hijri lunar religious holidays (Article 2(B)):** Ramazan Bayramı (3.5 days from 13:00 on the eve) and Kurban Bayramı (4.5 days from 13:00 on the eve) follow the lunar calendar announced annually by the Presidency of Religious Affairs; the caller gives the status of the date (eve, full day, or none). See fork F3.
- **The Saturday after a Friday holiday (Article 2(D), second sentence):** for a Saturday, the rule classifies the Friday before it with the same rule as any other date. If that Friday is a day Articles 1-2 name by date (1 January, 23 April, 19 May, 30 August, 29 October, and 1 May and 15 July from their Laws), the Saturday is a holiday whatever the third input says; this arm comes before the eve arms, because the whole Saturday ("tamamı", line 27) is a holiday. A Bayram that ended on a Friday cannot be found from the date, so the caller says so with the third input (TRUE), and the answer says that it rests on the caller's word; for a Saturday this arm too comes before the eve arms, including 28 October, for the same reason.
- **An ordinary Saturday (Article 3(A), second sentence):** a Saturday that no other arm answers is not "a regular working day": Article 3(A) says the weekly rest, of at least 35 hours, "Cumartesi günü en geç saat 13.00'ten itibaren başlar" (lines 34-35). The date question takes a date and no hour, so the answer states the rule for both sides of 13:00: not a public holiday under Articles 1-2, the weekly rest begins at 13:00 at the latest, so it is under way from 13:00 and may begin earlier. The words of 3(A) name no class of persons or workplaces to which it is limited. Article 3(B) saves the weekly rest provisions of Laws No. 394, 657, 926 and 1475 and of other laws (lines 37-39), none of which is deposited, so the answers say that the saving is not applied and the fact cannot be asked for (open question Q5).
- **Weekly rest (Article 3):** every answer says Sunday, with 35 hours at least starting no later than 13:00 on Saturday. For an essential food or clothing shop the answer adds the Article 3(C) note.

## Coverage table

One row per paragraph of each deposited article; line numbers are those of the deposited file named.
A "paragraph" is the deposit's own paragraph, or its sentence where one paragraph holds several rules (Article 1, Article 2(D) and Article 3(A)).
Dispositions: `encoded`, `inert` (quoted, nothing asked), `out-of-scope` (with the reason), `deferred` (not done, and a later pass should).
The deposit holds only the articles it holds; the table has a row for each paragraph of those and of the historical extracts, and for nothing else.

`tr-2429-tr.txt`:

| Provision | Lines | Disposition | Where, or why not |
|---|---|---|---|
| Art. 1, sentence 1: "1923 yılında Cumhuriyetin ilan edildiği 29 Ekim günü Ulusal Bayramdır." | 6 | encoded | `tr-2429-rules.l4`, the 29 October arms: `National Holiday (Republic Day, private workplaces must close)` 1.5 and, where the caller gives a Bayram's day or eve, `... that is also a day of a Bayram (Articles 1 and 2(B))` (fork F4) |
| Art. 1, sentence 2: State ceremonies only on this day | 7 | out-of-scope | It says when ceremonies in the State's name are held, inside and outside Türkiye; it does not classify a day as a holiday, and no question of the seat asks about ceremonies. |
| Art. 1, sentence 3: the Bayram starts on 28 October at 13:00 and goes on on 29 October | 7-8 | encoded | the 28 October arm: `National Holiday eve half-day (starts 13:00 on 28 October)` 13; 29 October as above |
| Art. 2, first paragraph: the official and religious holidays, New Year's Day, 1 May and 15 July are general holidays | 12-13 | encoded | the list of days in the arms below; the digits "1 2" at the end of line 13 are footnote numbers (see "Deposit artefacts") |
| Art. 2(A), heading: the official holidays | 14 | inert | A heading to 2(A)1-3. |
| Art. 2(A)1: 23 April | 15-16 | encoded | `Official public holiday (Article 2(A))` |
| Art. 2(A)2: 19 May | 17 | encoded | the same |
| Art. 2(A)3: 30 August | 18 | encoded | the same |
| Art. 2(B), heading: the religious holidays | 19 | inert | A heading to 2(B)1-2. |
| Art. 2(B)1: Ramazan Bayramı, 3.5 days from 13:00 on the eve | 20 | encoded | as inputs: `Ramazan Bayramı eve ...` and `... full day ...` statuses; durations in the answers (fork F3); where the date is also a day named in Articles 1 and 2, the answers of fork F4 |
| Art. 2(B)2: Kurban Bayramı, 4.5 days from 13:00 on the eve | 21 | encoded | the same, for Kurban (forks F3 and F4) |
| Art. 2(C): 1 January, 1 May (from Law No. 5892) and 15 July (from Law No. 6752), as changed by Law No. 6752 Art. 2 | 22-23 | encoded | `General public holiday (Article 2(C))`; the two vintage dates |
| Art. 2(D), sentence 1: on those days official offices and bodies are closed | 24-25 | deferred | Not encoded: the date question says the day is a holiday, not which offices close. Nothing in the deposit stops it being encoded. |
| Art. 2(D), sentence 2: when a holiday ends on Friday evening, the whole following Saturday is a holiday | 26-27 | encoded | `the date preceding`, `a day named in Articles 1-2 ends on the evening of`, and the two Saturday answers (decisions R2 and R3; forks F1 and F3; F2 and F5 are withdrawn) |
| Art. 2(D), sentence 3: the special laws of bodies that must work continuously are saved | 28-29 | out-of-scope | A saving clause that names no body and no law; the special laws it saves are not deposited, so the encoding cannot say which bodies are saved or what their laws provide. The question's description says the saving is not applied. |
| Art. 2(D), sentence 4: private workplaces must close on 29 October | 30 | encoded | Only as the name of the 29 October answer. No input says whether a workplace is private, and nothing says who must close on another day (fork F1). |
| Art. 3(A), sentence 1: the weekly rest is Sunday | 34 | encoded | `Sunday weekly rest day (Article 3(A)), subject to the weekly rest provisions of other laws that Article 3(B) saves; ...` in the date question and `weekly rest is Sunday (...)` in the weekly rest question |
| Art. 3(A), sentence 2, start: the weekly rest begins on Saturday at 13:00 at the latest | 34-35 | encoded | the answer for an ordinary Saturday (`Saturday: not a public holiday under Articles 1-2; the weekly rest ... begins at 13:00 at the latest ...`) and the words of the weekly rest answers; no input takes an hour, so both sides of 13:00 get the one answer (open question Q5) |
| Art. 3(A), sentence 2, length: at least 35 hours | 34-35 | deferred | The words are in the answers, but no input takes a rest period, so the encoding cannot say that a rest of 34 hours, or one starting at 14:00 on Saturday, falls short. |
| Art. 3(B): the weekly rest provisions of Laws No. 394, 657, 926 and 1475 and of other laws are saved | 37-39 | out-of-scope | A saving clause for other laws' rules, none of which is deposited, so the encoding cannot say where they displace Article 3(A). The answer is the rule of this Law only, and the question's description says so. |
| Art. 3(C): the Saturday provisions of the Weekly Rest Law (No. 394) do not apply to shops where essential needs such as food, drink and clothing are bought | 40-42 | encoded | As a note on the Sunday answer for a shop: `essential food or clothing shop: Article 3(C) lifts only the Saturday provisions of Law No. 394, ...` and, from 2017-07-01, the "obsolete" note (decision R4; open question Q7) |

`tr-2429-historical-tr.txt`:

| Provision | Lines | Disposition | Where, or why not |
|---|---|---|---|
| Law No. 5892, heading: accepted 22/4/2009, Official Gazette 27/4/2009 | 1 | encoded | the date `Law 5892 May Day effective date`, with Article 2 below (`@ref` on that date's definition, `src:tr-2429-historical-tr:1-5`) |
| Law No. 5892 Art. 1: adds "ve 1 Mayıs günü"; Article 2(C) reads "1 Ocak günü yılbaşı tatili, 1 Mayıs günü Emek ve Dayanışma Günü tatilidir." | 2-3 | encoded | the 1 May arm, read from that date (`@ref` on that date's definition, `src:tr-2429-historical-tr:1-5`) |
| Law No. 5892 Art. 2: in force on publication | 5 | encoded | the same date (`@ref` on that date's definition, `src:tr-2429-historical-tr:1-5`) |
| Law No. 6752, heading: accepted 25/10/2016, Official Gazette 29/10/2016 | 7 | encoded | the date `Law 6752 July 15 effective date`, with Article 3 below (`@ref` on that date's definition, `src:tr-2429-historical-tr:7-11`) |
| Law No. 6752 Art. 2: adds 15 July; replaces Article 2(C) | 8-9 | encoded | the 15 July arm, read from that date (`@ref` on that date's definition, `src:tr-2429-historical-tr:7-11`) |
| Law No. 6752 Art. 3(1): in force on publication | 11 | encoded | the same date (`@ref` on that date's definition, `src:tr-2429-historical-tr:7-11`) |
| Law No. 7033, heading: accepted 18/6/2017, Official Gazette 1/7/2017 | 13 | encoded | the date `Law 7033 repeal of Law 394 effective date`, with Articles 1 and 89 (`@ref` on that date's definition, `src:tr-2429-historical-tr:13-14`) |
| Law No. 7033 Art. 1: Law No. 394 is repealed | 14 | encoded | the note on Article 3(C) for a shop (`@ref` on that date's definition, `src:tr-2429-historical-tr:13-14`) |
| Law No. 7033 Art. 89, opening words and (a): the articles listed there (18 and 36, with the Higher Education Law) enter into force on 1/1/2018 | 16-17 | out-of-scope | They concern other articles of Law No. 7033 and another law, not Law No. 2429 or Law No. 394. |
| Law No. 7033 Art. 89(b): the other articles enter into force on publication | 18-19 | encoded | Article 1 is not listed in (a), so it is in force from 1 July 2017: the same date (`@ref` on that date's definition, `src:tr-2429-historical-tr:18-19`) |

## Fork register

Each entry gives the reading taken, the other, and the words that license each.
No reading is supported by a deposited court decision or regulator's text; every one is a question for a Turkish lawyer.
F4 is named in the answers where its two readings differ; no other fork is named in an answer, and F1 and F3 change nothing that an answer says.
F5 is withdrawn: the words settle it.
The contributor gave a view on F1, F3 and F4 in their comment on pull request #126, 2026-12-22.
An entry that says "on the contributor's advice" rests on that advice; we have read none of the decisions or calendars it cites.

- **F1. Whom the bridge Saturday binds.**
  Taken (decided by Claude 2026-12-22, pending Meng's review): reading B, offices only, on the contributor's advice, citing Yargıtay 9. HD, 23.10.2003, E. 2003/17723, K. 2003/17653; decisions not read by us.
  The contributor says that a bridge Saturday is not an additional *genel tatil* for private-sector holiday pay, and that mandatory closure of private workplaces applies only to 29 October (Article 2(D), fourth sentence).
  The answers say only that the Saturday is a holiday of the Act ("Saturday bridge holiday ..."); none says that private workplaces must close on it or that they need not, and the answer for 29 October carries "private workplaces must close" in its name.
  No answer text changed: the deposited words name private workplaces only for 29 October (line 30) and say nothing of them for the Saturday of lines 26-27, so an answer that said that private workplaces need not close would say more than the deposit.
  Reading A, a holiday for everyone: "Cuma günü akşamı sona erdiğinde müteakip Cumartesi gününün tamamı tatil yapılır" (lines 26-27) has no subject, says "tamamı" (the whole of it) and speaks of the days "belirtilen" in the Law, which are all of Articles 1 and 2.
  Reading B, offices only: the paragraph divides its duties by sentence; the first makes "resmi daire ve kuruluşlar" close (lines 24-25) and the last says "29 Ekim günü özel işyerlerinin kapanması zorunludur" (line 30), naming private workplaces for 29 October alone.
  Question for the contributor: does any decision say whether a private workplace must close on the bridge Saturday?
- **F2. Whether the Saturday rule reaches the Bayram days: considered on 2026-12-22 and not kept as a fork.**
  The shorter list of the second sentence of 2(D) ("Ulusal Bayram ve genel tatil günleri", line 26) against the longer list of lines 24-25 could be read to leave out the religious holidays, but lines 12-13 say that the religious holidays are "genel tatil günleridir", so the Saturday rule reaches them; the same argument would also have removed 23 April, 19 May and 30 August.
- **F3. How the 3.5 and 4.5 days are counted.**
  Taken: the caller gives the status of each date (eve from 13:00, then full days), so the encoding does not count; it takes the day the caller marks as the Bayram's last as the day that ends on the evening, and the third input is TRUE for the Saturday after a Friday that is that day.
  The words: "Arefe günü saat 13.00'ten itibaren 3,5 gündür" (line 20) and "... 4,5 gündür" (line 21).
  The other reading counts the hours from 13:00 on the eve: 3.5 days is 84 hours and 4.5 days is 108, so a holiday starting on an afternoon ends in the early hours of a later day, not on an evening, and "Friday evening" would hardly ever be its end.
  The effect on the answer is the Saturday after a Bayram only.
  The encoding already took this reading; the contributor's comment supports it, citing official holiday calendars, none named; calendars not read by us.
  The contributor says that the 84/108-hour reading is not used in Turkish practice and that the calendars apply a half-day eve from 13:00 followed by 3 or 4 full calendar days.
  No answer changed.
  Question for the contributor: which calendar shows that?
- **F4. Which answer where two named days meet.**
  The deposit states no priority between two named days that fall on one date (lines 4-42, read and searched for "öncelik", "üstün" and "önce" on 2026-12-22).
  Taken (decided by Claude 2026-12-22, pending Meng's review): both days are named, and the answer says which reading it applied, on the contributor's advice below.
  A Bayram's full day on 23 April, 19 May, 30 August, 1 January, 1 May (from 27 April 2009), 15 July (from 29 October 2016) or 28 October answers `Religious public holiday full day (Article 2(B))` with the other day named in its overlapping fixed holiday note, followed by "both days are named: Articles 1 and 2 make each of them a holiday and state no priority between them (reading applied: both designations apply; the other reading names only one of the days)".
  A Bayram's full day or eve on 29 October answers `National Holiday (Republic Day, private workplaces must close) that is also a day of a Bayram (Articles 1 and 2(B))`: 1.5 days, the Bayram's name and length, whether the date is its eve or a full day, and the same note.
  A Bayram's eve on 23 April, 19 May, 30 August, 1 January, 1 May or 15 July answers `Religious public holiday eve half-day from 13:00 (Article 2(B)) on a day that Articles 1-2 also name`: the Bayram's name and length, the other day followed by "; a holiday for the whole day, as Article 2 gives no starting hour for it", and the same note; on a Sunday the note adds that the day is the weekly rest day, as the other Sunday eves do (R5).
  Lines 15-18 and 22-23 name those days with no starting hour, and only the eve of a Bayram starts at 13:00 (lines 20-21), so the phrase says what the answer's name does not.
  A Bayram's eve on 28 October answers the same, with the eve of Republic Day, from 13:00, as the other day and without that phrase, because that day itself starts at 13:00 (line 8).
  A Bayram's day or eve on a named day gets an answer that names both days, except in three cases.
  The third input TRUE on a date that is not a Saturday is the invalid claim (R2).
  Saturday 28 October given as a Bayram eve, with the third input TRUE, is the Saturday bridge holiday on the caller's word, which names neither day.
  1 May before 27 April 2009 and 15 July before 29 October 2016 name no second day, as Article 2 did not yet name them.
  Evaluated on 2026-12-22 for the eight dates, the nine years 2017 to 2025, the four Bayram statuses and both values of the third input: of 576 answers, 324 name both days, 248 are the invalid claim and 4 are the Saturday bridge answer on the caller's word.
  The answer on a date that no other day names, and the answer for 29 October with no Bayram, are unchanged: `tr-2429-tests.l4` line 12 still asserts the National Holiday with its one field, and line 28, the only contributor assertion that changes, asserts the new note for a Bayram's full day on 28 October.
  The other reading names one day only.
  It was this encoding's reading until 2026-12-22, and `tr-2429-tests.l4` line 28 asserted it for 28 October.
  Under it, a Bayram's full day governed on 28 October (its note said "overlaps 28 October Republic Day eve (full religious holiday day governs)") and on the six fixed days above (its note was empty); a Bayram's eve was answered as the 28 October eve or as the fixed day; and 29 October was the National Holiday without naming a Bayram.
  Evaluated on 2026-12-22 on main with the status `Kurban Bayramı full day` for 23 April, 19 May, 30 August, 1 January, 1 May and 15 July 2024: each answer was `Religious public holiday full day (Article 2(B))` for Kurban Bayramı, 4.5, with the empty note.
  No input or answer carries the other reading (decided by Claude 2026-12-22, pending Meng's review: an input for it would change the exported signature).
  The words: Article 1, "Bayram 28 Ekim günü saat 13.00'ten itibaren başlar ve 29 Ekim günü devam eder" (lines 7-8), and Article 2(B) (lines 20-21), with lines 12-13, which make each of the listed days a general holiday.
  On the contributor's advice, no source cited; calendars and decisions not read by us: real overlaps occur (23 April 2023 overlapped Ramazan Bayramı), the statute states no priority, a single label is "purely a modeling choice", and both designations legally co-exist.
  Question for the contributor: where two designations fall on one day, is that day counted as one holiday or as two?
- **F5. A Saturday that is a Bayram eve and also follows a Friday holiday end: settled by the words on 2026-12-22, no longer a fork.**
  Line 27, "müteakip Cumartesi gününün tamamı tatil yapılır" (the whole of the following Saturday is made a holiday), makes the whole Saturday a holiday, so the answer is the Saturday bridge holiday and not the eve's half day from 13:00.
  The contributor's order gave the eve answer; the arm for a Saturday after a named Friday now comes before the eve arms.
  An earlier version of this file said that naming F5 in the answers would change the contributor's own tests.
  That was not so: with the arm moved, all 17 of the contributor's assertions passed unchanged at that commit (the note that line 28 expects changed later, under F4).
  Whether any real year has such a Saturday has not been checked; the tests give the eve as the caller's input on a hypothetical date.

## Decisions made on review

Each is decided by Claude 2026-12-22, pending Meng's review.

- **R1. A Sunday that Articles 1-2 name keeps the holiday answer, with the third input FALSE.**
  The Sunday answer ("Sunday weekly rest day (Article 3(A)), subject to the weekly rest provisions of other laws that Article 3(B) saves; not a public holiday under Articles 1-2") is for the Sundays that no other arm answers.
  The answer for 1 January 2023, a Sunday, with the third input FALSE, is still New Year's Day; it does not add that Sunday is the weekly rest day.
  With the third input TRUE a Sunday that Articles 1-2 name is the invalid claim (R2).
  The eves are the exception (R5); a Bayram's full day on such a Sunday is answered under F4 and does not add it either.
- **R2. The third input keeps its name and its place, and now means one thing.**
  "Say TRUE only if the preceding Friday was the last day of a Ramazan Bayramı or Kurban Bayramı holiday."
  A Saturday after a Friday that Articles 1-2 name by date is answered from the date, whatever the input says.
  TRUE on a Saturday that the date does not settle gives the new answer `Saturday bridge holiday on the caller's word that a Ramazan or Kurban Bayramı holiday ended on the preceding Friday (Article 2(D))`, which says that it rests on the caller's word.
  TRUE on a date that is not a Saturday is still "invalid bridge claim: date is not a Saturday (Article 2(D))", as the contributor's test at `tr-2429-tests.l4` line 33 says; that includes a Sunday, and a day that Articles 1-2 name: it is answered as an invalid claim before any holiday arm, and its holiday answer is for the input FALSE.
  An extra input, for the Friday's own Bayram status, would have changed every call and every test.
- **R3. The Friday is classified without a Bayram status.**
  `a day named in Articles 1-2 ends on the evening of` classifies the Friday with `not a religious holiday` and no input, and asks whether the answer is the National Holiday, an official holiday or a general holiday.
  It calls the classification again only for a Saturday, and a Friday is not one, so the calls end.
  A Friday that is 28 October ends nothing: the holiday goes on into 29 October.
- **R4. Every weekly rest answer begins with the Sunday words.**
  For an essential food or clothing shop the answer continues, after a semicolon, with the note on Article 3(C): before 1 July 2017 that it lifts only the Saturday provisions of Law No. 394, then in force; from 1 July 2017 that its reference to Law No. 394 is obsolete.
  The second note keeps the contributor's words.
- **R5. A half-day eve that falls on a Sunday says so.**
  Sunday 28 October 2018 with no Bayram given, and a Sunday that the caller gives as a Bayram eve on a date that no other day names, get their own answers: the eve's words followed by "that falls on a Sunday, the weekly rest day (Article 3(A)), subject to the weekly rest provisions of other laws that Article 3(B) saves", with the same fields.
  Where a Sunday that is a Bayram eve is also a day that Articles 1-2 name (28 October, or 23 April, 19 May, 30 August, 1 January, 1 May or 15 July), the answer is F4's, with both days named, and the Sunday sentence is added at the end of its note, after the words on the reading applied.
  Line 34 makes Sunday the weekly rest day, and an eve answer that says only "from 13:00" reads as if the morning were working time.
  A Sunday that Articles 1-2 name for the whole day (1 January 2023), with no Bayram given, is still R1's case, and so is a Bayram's full day on it.
  The eve answers on a weekday are the contributor's own, except on a day that Articles 1-2 name, where they are F4's.

## Answer table

The date question, by the first arm that applies (the order is the code's):

| Date | Answer | Provision |
|---|---|---|
| any date that is not a Saturday, with the third input TRUE | invalid bridge claim | Art. 2(D) sentence 2 |
| 29 October, with a Bayram's full day or eve given | National Holiday that is also a day of a Bayram (1.5 days; the Bayram, its length, full day or eve; both days named, reading stated) | Art. 1; 2(B); 2(D) sentence 4 |
| 29 October | National Holiday (1.5 days; private workplaces must close) | Art. 1; 2(D) sentence 4 |
| a day the caller gives as a full day of Ramazan or Kurban Bayramı | Bayram full day (3.5 or 4.5 days); on 23 April, 19 May, 30 August, 1 January, 1 May, 15 July or 28 October it names that day too and states the reading | Art. 2(B); 1; 2(A), (C) |
| a day the caller gives as the eve of a Bayram, on 23 April, 19 May, 30 August, 1 January, 1 May or 15 July | Bayram eve that names that day too, as a holiday for the whole day, and states the reading (on a Sunday, also the weekly rest day sentence) | Art. 2(B); 2(A), (C); 3(A), (B) |
| 23 April, 19 May, 30 August | official public holiday | Art. 2(A) |
| 1 January; 1 May from 27 April 2009; 15 July from 29 October 2016 | general public holiday | Art. 2(C), Laws No. 5892 and 6752 |
| a Saturday whose Friday is 29 October, 23 April, 19 May, 30 August, 1 January, or 1 May or 15 July from their Laws, even if the caller gives the Saturday as a Bayram eve | Saturday bridge holiday | Art. 2(D) sentence 2 |
| a Saturday, with the third input TRUE and no such Friday, even on 28 October or if the caller gives the Saturday as a Bayram eve | Saturday bridge holiday on the caller's word | Art. 2(D) sentence 2 |
| 28 October, with a Bayram's eve given | Bayram eve that names the eve of Republic Day too and states the reading (on a Sunday, also the weekly rest day sentence) | Art. 2(B); 1; 3(A), (B) |
| 28 October | National Holiday eve, from 13:00 (on a Sunday, also "that falls on a Sunday, the weekly rest day, subject to the laws that Article 3(B) saves") | Art. 1; 3(A), (B) |
| a day the caller gives as the eve of a Bayram | eve, from 13:00 (on a Sunday, also "that falls on a Sunday, the weekly rest day, subject to the laws that Article 3(B) saves") | Art. 2(B); 3(A), (B) |
| a Sunday | Sunday weekly rest day, subject to the laws that Article 3(B) saves; not a public holiday under Articles 1-2 | Art. 3(A), (B) |
| a Saturday | Saturday: not a public holiday under Articles 1-2; the weekly rest begins at 13:00 at the latest, so it is under way from 13:00 and may begin earlier; subject to the laws that Article 3(B) saves | Art. 3(A), (B) |
| any other date, a weekday from Monday to Friday | "regular working day (not a statutory holiday under Articles 1-2)" | |

The weekly rest question:

| Workplace | Date | Answer | Provision |
|---|---|---|---|
| any, not an essential food or clothing shop | any | weekly rest is Sunday (at least 35 hours, starting no later than Saturday 13:00) | Art. 3(A) |
| essential food or clothing shop | before 1 July 2017 | the same, and Article 3(C) lifts only the Saturday provisions of Law No. 394, then in force | Art. 3(A), (C) |
| essential food or clothing shop | from 1 July 2017 | the same, and the Article 3(C) reference to Law No. 394 is obsolete | Art. 3(A), (C); Law No. 7033 Art. 1 |

## Checks

Run on 2026-12-22, from this folder, with a limit of 15 minutes and 4 GB of memory on each run.
The contributor's `checks.command`, `L4=l4 L4_MAIN=l4 ./check.sh`, runs one binary twice, so its "identical on main" compared a binary with itself.
What was compared on review: `check.sh` with an unstable build as `L4` (`l4 --version` prints `dev`; the file is dated 18 December 2026) against main `1.7.119 (main, 48f25ea, 2026-12-20)` as `L4_MAIN`; and `check.sh` with an unmerged build of the next unstable as `L4` (`--version` prints `dev`) against the same main build.
Both runs: **5 modules; 0 errors; 96 assertions satisfied (17 in `tr-2429-tests.l4`, 79 in `tr-2429-tests-review.l4`), 0 failed, 0 refused; every main column the same; check.sh exit 0.**
The three commits on the third input and the comment on the eves, after the 60 assertions of the earlier figure (17 and 43), added 9, and the five tests that came after them added 5 more (74: 17 and 57); the figure before those was 57 (17 and 40), and before that 46 (17 and 29).
The tests for a Bayram that meets another named day, written before the rules that answer them, then added 14 to `tr-2429-tests-review.l4` and changed the expected note of one of the contributor's 17; 13 of the 88 failed before those rules (12 of the new ones and the contributor's), and the two guards passed.
Eight assertions were then added for the answer to a Bayram's eve on a named day, which now says that the day is a holiday for the whole day: seven of them failed before the rule that says so (the two eves on 23 April that were already there, and new eves on 19 May, 30 August, 1 January, 1 May and 15 July), and the one for a full Bayram day on 23 April 2023 and the two for 15 July 2016 passed.
Run against main's rules, with this folder's domain and tests, 19 of the 96 assertions fail (the contributor's line 28 and 18 of the 22 of fork F4), and the other 4 of the 22 are guards.
No assertion is expected to fail.
The counts do not see a different `#TRACE` outcome (there are no traces), and they compare counts, not which assertion passes.
The calls of the first 29 assertions then in `tr-2429-tests-review.l4` were also evaluated with `#EVAL` on all three builds, and the 29 answers were identical.
That comparison was not repeated for the 50 assertions added after them (28 of earlier commits and the 22 of fork F4); each of them is satisfied on all three builds, which says that each build returns the expected answer.
- Source references: `srcrefs.py check --strict --refs ../../registers/source-bundle/tr-2429-tr.txt *.l4`: 46 src: lines, 7 runs, 15 locators, 0 problems (the script is the copy in `.claude/skills/encoding-a-subject/assets/`; the quotations from `tr-2429-historical-tr.txt` use the `src:tr-2429-historical-tr:N` form).

## Open questions for a Turkish lawyer

- **Q1.** F1: does the whole Saturday after a Friday holiday bind private workplaces, or only the offices of the first sentence?
  The contributor says only the offices, citing Yargıtay 9. HD, 23.10.2003, E. 2003/17723, K. 2003/17653; decision not read by us.
- **Q2.** Withdrawn: the words settle F2 (see the fork register).
- **Q3.** F3: how are the 3.5 and 4.5 days counted, and so on which evening does a Bayram end?
  The contributor says that the calendars count a half-day eve from 13:00 and then 3 or 4 full calendar days; no calendar named.
- **Q4.** Article 2(D), third sentence: which bodies are "mahiyetleri itibariyle sürekli görev yapması gereken kuruluşlar", and what do their special laws provide? None of them is deposited.
- **Q5.** Article 3(A) has the weekly rest start on Saturday "en geç saat 13.00'ten itibaren" (at the latest from 13:00), and Article 3(B) saves the weekly rest provisions of Laws No. 394, 657, 926 and 1475 and of other laws (lines 37-39). The answer for an ordinary Saturday says that the rest begins at 13:00 at the latest and that the saving is not applied. Which persons or workplaces do the saved laws govern, and does 3(A) give them a different Saturday? Their texts are not deposited, so the encoding cannot ask for that fact as an input.
  The contributor's comment on pull request #126, 2026-12-22, also covers the weekly rest provisions of Laws No. 4857 and 657; neither is deposited and we have read neither, so it is not restated here and nothing is built on it.
- **Q6.** The deposited Article 2(A)1 and 2(D) carry the note "(Değişik: 20/4/1983 - 2818/1 md.)" (lines 15 and 24), and the Law was accepted on 1981-03-17 (line 2). The text before the amendments is not deposited, and the encoding answers every date by the present text, so a date before the Law or before 20 April 1983, 1 January 1970 for one, is answered as if it applied. Is a lower date needed?
  The contributor says that dates before 1981 are outside the Law's temporal scope and that the current wording of 23 April comes from the amendment of 20 April 1983, which lines 15 and 24 note.
  What a date before the Law, or before that amendment, should be answered is open work; nothing is built.
- **Q7.** Article 3(C) says "Yemek, içmek, giyinmek gibi zaruri ihtiyaçların giderilmesi için alışveriş yapılan dükkan ve mağazalar" ("gibi": such as). The input reads the class as "essential food, drink, or clothing retail shop". Does the class reach other shops where an essential need is met?
- **Q8.** How the Labour Law (No. 4857) and other laws treat work on these days for employees is not in the deposit and not checked.
  The contributor's comment on pull request #126, 2026-12-22, also covers the Labour Law's treatment of work on a full holiday; that law is not deposited and it is not restated here.
- **Q9.** Withdrawn: the words settle F5 (see the fork register).

## Deposit artefacts

Recorded, not edited: a deposit stays exactly as fetched.
- `tr-2429-tr.txt` line 4 reads "MADDE 1 — Yayımlandığı Düstur : Tertip: 5 Cilt: 20 Sayfa: 227".
  What follows "MADDE 1 —" is a publication reference to the Düstur (series 5, volume 20, page 227), where the article's own heading would be; the text of Article 1 begins at line 6.
  The contributor's notes recorded this line as an extraction artefact too.
- `tr-2429-tr.txt` line 13 ends "genel tatil günleridir.1 2": the digits appear to be footnote numbers 1 and 2 run into the text, and the footnotes themselves are not deposited.
  The encoding's quotation of line 13 keeps them, as the file has them.
- The historical file's metadata is named `tr-2429-historical-tr.txt.meta.json`, where the guide's form is `<source-id>.meta.json`, that is `tr-2429-historical-tr.meta.json`.
- Both deposits' recorded sha256, byte and line counts match the files (checked 2026-12-22 with `sha256sum`, `wc -c` and `wc -l`).

## Changes made on review (2026-12-22)

Each change is one commit on top of the contributor's commit, and its subject here has the prefix `tr/national-holidays-2429-1981: ` left off.
The old answer is what the contributor's encoding returned, the new is what it returns now.

1. `answer an ordinary Sunday as the weekly rest day, not as a regular working day (Article 3(A))`.
   Old: Sunday 8 November 2026: "regular working day (not a statutory holiday under Articles 1-2)".
   New: "Sunday weekly rest day (Article 3(A)); not a public holiday under Articles 1-2".
   A Sunday that Articles 1-2 name, or that the caller gives as a Bayram day, is answered as before (R1).
2. `find the Saturday after a Friday holiday from the date, not from the caller (Article 2(D))`.
   Old: Saturday 2 January 2027 (after 1 January) and Saturday 31 August 2024 (after 30 August), with the third input FALSE: "regular working day"; Saturday 7 November 2026 with the input TRUE: "Saturday bridge holiday following a Friday holiday end", although Friday 6 November is no day named in Articles 1-2.
   New: the first two are "Saturday bridge holiday following a Friday holiday end" whatever the input; the third is "Saturday bridge holiday on the caller's word that a Ramazan or Kurban Bayramı holiday ended on the preceding Friday (Article 2(D))" (this commit's wording; item 5 below adds the reading).
   Saturday after Friday 1 May 1992 or 15 July 2016 (before the two Laws): not a bridge holiday.
   The contributor's tests are unchanged.
3. `say that Sunday is still the weekly rest day for an essential food or clothing shop (Article 3(A) and (C))`.
   Old: a shop on 30 June 2017: "exempt retail shop for essential food/clothing needs under Article 3(C) (pre-2017-07-01, while Law No. 394 was in force)"; on 1 July 2017: "Article 3(C) reference to Law No. 394 Saturday rule is obsolete since 2017-07-01 (...)".
   New: both begin "weekly rest is Sunday (at least 35 hours starting no later than Saturday 13:00)" and continue with the Article 3(C) note (R4).
   Two of the contributor's tests (`tr-2429-tests.l4`, the Article 3 section, shop cases) asserted the old constructors and now assert the new ones; the dates and inputs are unchanged.
4. This `NOTES.md`, `encoding.json` (scope, `cases`, `checks`), and the descriptions in `tr-2429-seat.l4` of what the two questions do not answer.
   The earlier note that Labour Law No. 4857 Article 47 gives double pay for work on these days is removed: that law is not deposited and the claim was not checked (open question Q8).
5. `name the reading of Article 2(D) in the answer for a Bayram that ended on a Friday (fork F2)`.
   Old (item 2's wording): "Saturday bridge holiday on the caller's word that a Ramazan or Kurban Bayramı holiday ended on the preceding Friday (Article 2(D))".
   New: the same words, then "; reading F2: the Saturday rule reaches the Bayram days, and on the other reading this Saturday is not a holiday under it".
   Two of the review's own tests changed their expected constructor; no contributor test is touched; the verdicts of all other answers are unchanged.
6. `say in two test comments that the Bayram dates are the caller's word, not a checked calendar`, and this item of the list.
   Comments only; no answer and no assertion changes.
7. `answer an ordinary Saturday with the weekly rest rule, not as a regular working day (Article 3(A))`.
   Old: Saturday 7 November 2026, 2 March 2024 and 31 October 2020, third input FALSE: "regular working day (not a statutory holiday under Articles 1-2)".
   New: "Saturday: not a public holiday under Articles 1-2; the weekly rest of at least 35 hours begins at 13:00 at the latest, so it is under way from 13:00 and may begin earlier (Article 3(A)), subject to the weekly rest provisions of other laws that Article 3(B) saves".
   The Sunday answer gets the same Article 3(B) clause.
   No test on either side of 13:00 itself: the question takes no hour, so one answer covers both.
   This item, the scope sentence, the coverage rows, R1, the answer table and open question Q5 are this commit's `NOTES.md` changes.
8. `drop the warning that the Saturday after a Bayram might not be a holiday (Article 2(D))`.
   Old: item 5's wording, "...; reading F2: the Saturday rule reaches the Bayram days, and on the other reading this Saturday is not a holiday under it".
   New: "Saturday bridge holiday on the caller's word that a Ramazan or Kurban Bayramı holiday ended on the preceding Friday (Article 2(D))", the wording of item 2.
   The verdict is unchanged.
   Fork F2 and open question Q2 are withdrawn in this commit's `NOTES.md` changes (the fork register keeps one entry saying what was considered).
9. `a Bayram eve that is the Saturday after a Friday holiday is a whole-day holiday (Article 2(D))`.
   Old: Saturday 2 January 2027 with the second input (the religious status) "Kurban Bayramı eve" or "Ramazan Bayramı eve": "Religious public holiday eve half-day from 13:00 (Article 2(B))".
   New: "Saturday bridge holiday following a Friday holiday end (Article 2(D))".
   Fork F5 and open question Q9 are withdrawn, and the statement that naming F5 would change the contributor's tests is corrected, in this commit's `NOTES.md` changes.
10. `NOTES.md` only: fork F4 now lists the fixed days that a Bayram's full day outranks (23 April, 19 May, 30 August, 1 January, 1 May, 15 July), with the answers evaluated on main.
    No answer changes.
11. `say that a half-day eve on a Sunday falls on the weekly rest day (Article 3(A))`.
    Old: Sunday 28 October 2018: "National Holiday eve half-day (starts 13:00 on 28 October)", and a Sunday given as a Bayram eve (11 September 2016 as a Kurban Bayramı eve): the Bayram eve half-day from 13:00.
    New: the same words followed by "that falls on a Sunday, the weekly rest day (Article 3(A))", with the same fields.
    Decision R5 is this commit's `NOTES.md` change, with the answer table.
12. `give the three amendment dates and the Article 3 wording a quotation and an @ref with a src: locator`.
    The nine historical coverage rows that said "encoded" had no `@ref`; each now cites its lines through the `@ref` on the date's definition (the coverage table says which locator).
    The locator `src:6-30` of the Articles 1-2 rule, which ran over lines 24-25 and 28-29 that the table does not call encoded, is now `6-23`, `26-27` and `30`, plus `34-35` and `37-39` for Article 3(A) second sentence and the Article 3(B) saving that the answers name; the Article 3 rule's `34-42` is `34-35` and `40-42`.
    Comments and `@ref`s only; no answer changes.
13. `Saturday 28 October after a Bayram that the caller says ended on Friday is a whole-day holiday (Article 2(D))`.
    Old: Saturday 28 October 2023, third input TRUE: "National Holiday eve half-day (starts 13:00 on 28 October)".
    New: "Saturday bridge holiday on the caller's word that a Ramazan or Kurban Bayramı holiday ended on the preceding Friday (Article 2(D))", by line 27 ("tamamı").
    The arm for a Saturday with the third input TRUE now comes before the 28 October and Bayram-eve arms.
    When this commit was made, the arm after them answered "invalid bridge claim" for a date that is not a Saturday; the change described under "Pointed out by the contributor" moved that check to the first arm and removed the later one.
    A Saturday that is given as a Bayram eve and with the third input TRUE is answered the same way.
    Whether any real year has such a Saturday is not checked.
14. `the Sunday-eve answers carry the Article 3(B) clause, as the Sunday answer does`.
    The two Sunday-eve answers of item 11 now end "..., the weekly rest day (Article 3(A)), subject to the weekly rest provisions of other laws that Article 3(B) saves".
15. `NOTES.md only`: item 9 says "second input", not "third"; the answer table, decision R5, the Saturday note and the checks follow items 13 and 14.

## Pointed out by the contributor

- **The third input on a date that is not a Saturday.**
  The description of the third input in `tr-2429-seat.l4` says that TRUE on a date that is not a Saturday is answered as an invalid claim, and decision R2 above says the same.
  The rule in `tr-2429-rules.l4` did not do that for a day that Articles 1-2 name: Sunday 29 October 2023 with the input TRUE was answered with the National Holiday, and Sunday 1 January 2023 with New Year's Day.
  The contributor (a faculty member in IT law at Boğaziçi University, by their own account in their comment on pull request #119) pointed this out in a comment on pull request #126 on 2026-12-22.
  We changed the rule and not the description: for any date that is not a Saturday, the input TRUE is now answered as an invalid claim before any holiday arm, and nine assertions in `tr-2429-tests-review.l4` (six that failed before the change, three that guard the answers that stay and that repeat assertions elsewhere in the folder) record it.
  Five more assertions in the same section, which passed when they were added, give the input TRUE on a Friday, on a Bayram eve and on a Kurban full day that are not Saturdays, and on two Saturdays that Articles 1-2 name (1 January 2022 and 29 October 2022).
- **Fork F1: whom the bridge Saturday binds.**
  Their comment on pull request #126, 2026-12-22, cites Yargıtay 9. HD, 23.10.2003, E. 2003/17723, K. 2003/17653 for reading B (offices only) and says that mandatory closure of private workplaces applies only to 29 October.
  We took reading B in the fork register and changed no answer, test or description; decision not read by us (F1, Q1).
- **Fork F3: 3.5 and 4.5 days against 84 and 108 hours.**
  Their comment on pull request #126, 2026-12-22, says that the 84/108-hour reading is not used in practice and that the official calendars apply a half-day eve from 13:00 and then 3 or 4 full calendar days.
  The reading the encoding takes was already that one; we recorded it in F3 and Q3 and changed nothing else.
- **Fork F4: two named days on one date.**
  Their comment on pull request #126, 2026-12-22, says that real overlaps occur (23 April 2023 overlapped Ramazan Bayramı), that the statute states no priority between named holidays and that both designations legally co-exist.
  We changed the default from the one-day reading to both days named: the answers for a Bayram on 23 April, 19 May, 30 August, 1 January, 1 May, 15 July, 28 October and 29 October name both days and say which reading they applied, except where the third input is TRUE (F4), and 22 assertions in `tr-2429-tests-review.l4` cover it: 18 record the change and 4 are guards that passed before it.
  One contributor assertion changed, `tr-2429-tests.l4` line 28 (a Bayram's full day on 28 October: its note); line 12, the answer for 29 October with no Bayram, did not.
  The one-day reading stays in F4, carried by no input or answer.
- **Dates before 1981 and before 1983.**
  Their comment on pull request #126, 2026-12-22, point 6(b): recorded under Q6; nothing changed.
- **The weekly rest and holiday pay under other laws.**
  Their comment on pull request #126, 2026-12-22, points 1 and 5: recorded under Q5 and Q8 without restating what they say of those laws, which are not deposited and which we have not read; nothing changed.

The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.

**Their reply on pull request #173 (2026-12-22).**
They agree with the readings taken in F1, F3 and F4, say that no answer needs to change, and have no objection to the pull request being merged; they also found no issue with the correction merged in pull request #156 (the invalid bridge claim moved to the first branch).
We have not read the decisions, calendars or handbook they give, and nothing in the rules or the tests changed for this reply: this entry records what they say.
F4 (two designations on one day): they read it as one holiday day with both designations kept, because Articles 1 and 2 of Law No. 2429 give neither designation priority and no extra or substitute holiday when two coincide.
They say the public holiday calendars of the Presidency of Religious Affairs are consistent with that: 23 April 2023 (the third day of Ramazan Bayramı and National Sovereignty and Children's Day, two rows for the same Sunday and no extra holiday on Monday 24 April; https://vakithesaplama.diyanet.gov.tr/icerik.php?icerik=155), 19 May 2027 (the fourth day of Kurban Bayramı and 19 May; https://vakithesaplama.diyanet.gov.tr/icerik.php?icerik=159) and 1 May 2022 (Labour and Solidarity Day and the eve of Ramazan Bayramı in one entry of one day; https://vakithesaplama.diyanet.gov.tr/resmitatiller.php?yil=2022).
Their rule for the holiday time on a date: two full-day designations, one full day; a full-day designation and a Bayram eve, one full day; a full Bayram day and 28 October, one full day; a Bayram eve and 28 October, one half-day from 13:00 (taking it that the Saturday bridge rule does not apply).
Each designation keeps its own effects, so a Bayram on 29 October does not displace the closure of private workplaces in Article 2(D); and the length of a named holiday (1.5, 3.5 and 4.5 days) is kept apart from the holiday time on a date, and is not added where two overlap.
They would not infer two additional daily wages under Article 47 of Law No. 4857 from two designations; that is a separate employment-law question outside this deposit.
F1 (the Saturday after a Friday holiday): 9th Civil Chamber, 23 October 2003, E. 2003/17723, K. 2003/17653 (https://yargi.calismatoplum.org/genel-tatil-gunu-olan-cuma-gununden-sonraki-cumartesinin-tatil-gunu-sayilmamasi/ and https://yargi.calismatoplum.org/pdf/yargitay-kararlari-4965-0bc8412a.pdf, pp. 153-154).
They say the Court explained the purpose of the bridge provision of Article 2(D) by the working practice when the Law was published, when work continued until 13:00 on Saturdays, and that the provision brought that period within the holiday.
They say the Court held, on the pay claim before it, that the following Saturday could not be accepted as a general holiday; that the case concerned remuneration under a collective agreement and the former Labour Law No. 1475; and that it did not decide whether a private workplace must close.
They say the same of the General Assembly of Civil Chambers, 16 May 2019, E. 2015/3352, K. 2019/569 (https://mevzuat.adalet.gov.tr/ictihat/520427300), which concerned absence from work on and around 19 May.
They say it supports the wider distinction between the general closure rule for 29 October and the possibility of operating on 28 October and the other general holidays, and that it discusses Article 44 of Labour Law No. 4857; they say it did not concern a bridge Saturday.
So neither decision settles whether a private workplace must close on the bridge Saturday, and their conclusion, Reading B, rests on the wording and structure of Article 2(D): the first sentence addresses public offices and institutions, the fourth requires private workplaces to close on 29 October, and the third keeps the special legislation for bodies that must operate continuously.
F3 (how the 3.5 and 4.5 days are counted): the calendars give Ramazan Bayramı as a half-day eve on 20 April 2023 and three full days, 21 to 23 April, and Kurban Bayramı as an eve on 27 June 2023 and four full days, 28 June to 1 July (https://vakithesaplama.diyanet.gov.tr/icerik.php?icerik=155).
In 2024 Ramazan Bayramı began on the afternoon of Tuesday 9 April and its third and last full day was Friday 12 April, so Saturday 13 April is a date for which the caller supplies TRUE as the third input (https://vakithesaplama.diyanet.gov.tr/icerik.php?icerik=156).
The Ministry of Labour and Social Security handbook "Dinlenme Hakkı ve Süreleri" (June 2026, pp. 3-4; https://www.csgb.gov.tr/Media/jqap5ja0/dinlenme-hakk%C4%B1-ve-s%C3%BCreleri_05_07_2026.pdf) gives the same durations and the 13:00 start, and treats the eves of the Bayrams and 28 October as half-days for holiday pay.
They say that counting 84 or 108 elapsed hours from 13:00 would give an end different from the one in the calendars, which supports the calendar-day reading.

## Before trusting this encoding

- **Source-extract note:** line 4 of `tr-2429-tr.txt` and the end of line 13 are extraction artefacts (see "Deposit artefacts"); the deposited file was preserved as fetched.
- **Enacting body:** Law No. 2429 was enacted on `1981-03-17` by the National Security Council (*Milli Güvenlik Konseyi*) and subsequently amended by the TBMM.
- **Before trusting this encoding:** independent Turkish legal review (HG1) and the annual Hijri holiday calendars of the Presidency of Religious Affairs for Ramazan and Kurban Bayramı are required.
- **Nobody has reviewed this encoding or Commons' review of it as a whole** (HG1 not sought).
