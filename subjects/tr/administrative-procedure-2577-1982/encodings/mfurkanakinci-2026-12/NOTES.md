# Notes: Turkish Administrative Jurisdiction Procedures Law (Law No. 2577 / İYUK)

Status: draft, not for use as legal advice.
The encoding was written by the contributor `mfurkanakinci`.
Commons' review of 2026-12-22 added the changes listed under "Changes made on review" and the tests in `tr-2577-tests-review.l4`.
A follow-up of 2026-12-23 answers the contributor's comments on pull requests #171, #159 and #164, one entry for each comment, and has one entry for how the answers for a date before 2 August 2024 are worded ("Follow-up of 2026-12-23").
A second follow-up of 2026-12-23 answers the contributor's comment on pull request #179 ("Follow-up of 2026-12-23, second part: the contributor's comment on pull request #179").
The review and the follow-ups were made with the help of Claude (Sonnet 5.5), and nobody has reviewed the encoding or the reviews as a whole.
Every statement below about what the encoding answers was checked by running it on three builds of `l4` (see "Checks"); every statement about what the law says rests on the deposited text in `../../registers/source-bundle/`, except the statements about Law No. 7550 and about the annulment of the first sentence of Art. 45(6) (the Constitutional Court's decision, the footnote and the amendment table), which are not deposited (see "Law used but not deposited"), and the statements about what the annulment opens and about the earlier wording of Art. 45(5), which are the contributor's account of judgments that we have not read ("What we read, and what we did not, for the comment on pull request #171"), and the statements of the second follow-up, which rest on the contributor's account of judgments that we have not read either ("What we read, and what we did not, for the comment on pull request #179").
Where a choice is marked "decided by Claude 2026-12-22, pending Meng's review", no one with authority over this subject has ruled on it.

## Pointed out by the contributor

The contributor `mfurkanakinci`, a faculty member in IT law at Boğaziçi University by their own account (in their comment on pull request #119), wrote in a comment on pull request #127 that Law No. 7550 Art. 7 changed Additional Art. 1(2) of Law No. 2577 from 4 June 2025, so that the istinaf and cassation limits are fixed by the date the suit was filed.
The contributor wrote that an encoding which asks only for the date of the decision is therefore wrong for a suit filed after that day, and gave the example of a suit of 50,000 TRY filed in 2025 and decided in 2026, which is open to istinaf on the limit of the year it was filed and not on the limit of the year it was decided.
The encoding on main told people that the date of the decision fixes the limit; since Law No. 7550 Art. 7 (in force 4 June 2025) that is wrong for a suit filed on or after that date.
The contributor's original notes (commit `7ffc95a2a`, line 37) said that callers may supply the filing year's revalued istinaf, former Art. 46(1)(c) and temyiz thresholds.
Our review of 2026-12-22 changed that to the date of the decision, on the text deposited from Law No. 7524 and without the 2025 amendment (commit `c1aaafad2`).
The contributor pointed out Law No. 7550.
This is corrected here.
It now asks for both dates ("Which date fixes the monetary limit").
The contributor also pointed out, in the same comment (their point 3), that the Constitutional Court annulled the first sentence of Art. 45(6) from 26 June 2025 insofar as it barred cassation against a regional court decision that grants an istinaf appeal in whole or in part, and that the encoding, which did not model the period from then to 31 July 2026, answered a non-monetary decision of 1 April 2026 on removal and redecision `cassation barred (BIM decision is final)`.
That answer is corrected from the footnote and the amendment table of the official consolidated text, as a checker read them on 2026-12-22 (they are not in the deposit): the footnote and the table give no conditions for cassation, so the answer gave none ("The annulment of the first sentence of Art. 45(6)"); since 2026-12-23 it follows the contributor's comment on pull request #171 for the cases that comment decides, and gives none for the others.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.

## Corrected after the contributor's second comment

The contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), made further points in a second comment on pull request #127 on 2026-12-22.
This section lists the slips in the files of this folder that the comment pointed out, one entry each: what the text said, what it says now, who wrote the earlier text, and whether the contributor pointed it out.
Other points of that comment are not listed here.
Where an entry is a choice of ours, it is marked "decided by Claude 2026-12-22, pending Meng's review".

- A value equal to the cassation limit under Art. 46(2)(e) (the contributor's point 6(d)).
  Said: for a regional court decision after Law No. 7589 on which the court removed and redecided, a value equal to the cassation limit, with the Art. 45(1) limit left at 0, was answered `cassation: monetary limit needed`, as a value below the limit is.
  Says now: the Art. 45(1) limit is asked for only for a value below the cassation limit, because Art. 46(2)(e) says "altında kalan" (below) and a value equal to the limit is not below it; at the limit, cassation is open under Art. 46(2) when no other exclusion applies.
  Written by: Claude, in the change that made the encoding ask for a limit only for the period it fits (item 4 of "Changes made on review"); the contributor's own exclusion in `excluded under Art 46(2)(e)` was already strict.
  Pointed out by the contributor: yes.
  Six tests were added at the end of `tr-2577-tests-review.l4`; no earlier test changed.

- Days since the refusal of an Article 11 petition that was not expressly refused (the contributor's point 6(b)).
  Said: the encoding took the larger of the days entered and the days waited beyond the silence window (assumption A2) and accepted any pair, so 31 days of silence with 100 days since the refusal was answered `out of time after Article 11 rejection`, by 50 days, although 31 days of silence give at most one day since the refusal.
  Says now: for a petition that was not expressly refused, and that has been waited for at least the window, more days since the refusal than the days waited beyond the window are answered `invalid chronology: the days since the deemed refusal cannot exceed the days waited beyond the silence window` in `article 11 tolling`, and `no filing verdict` with the reason that the Article 11 facts are inconsistent in `first-instance filing`.
  Fewer days than the days waited beyond the window are still accepted, as before (A2 takes the larger), and where less than the window has been waited no refusal has been deemed, so the days since the refusal are not read.
  Written by: the contributor's code used only the days entered, and its own test of 35 days since the refusal after 30 days of silence enters such a pair; the rule of the larger number is Claude's (item 8 of "Changes made on review"), and it did not refuse the pairs that cannot happen.
  Pointed out by the contributor: yes.
  Eight earlier tests entered such a pair (30 days of silence and 40 days since the refusal, for example); their inputs changed to a possible pair (70 days of silence and 40 days since), and no expected value changed.
  One of the eight is the contributor's test of 35 days since the refusal, which now enters 65 days of silence; with 65 days of silence the days since the refusal are the 35 days beyond the window whatever number up to 35 is entered, so that test no longer shows separately that the number entered is used.
  A ninth test still enters such a pair: the contributor's test in `tr-2577-tests.l4` of 30 days of silence and 1 day since the refusal, for a petition made after the original period had expired; the answer `Article 11 petition filed after original deadline expired` settles it before the days since the refusal are read, so its answer is right and it was left as it was.
  Ten tests were added in the Article 11 section of `tr-2577-tests-review.l4`.
  The answer type `Article 11 tolling answer` has one more constructor: a caller that matches every constructor of it needs a new arm.

- A final reply given within the thirty days of an Article 10 application (the contributor's point 6(a)).
  Said: the encoding had no way to say that the authority replied within the thirty days, so 70 days after an application, with no reply flag set, it answered `implied rejection (zımni ret)` with the days of the suit period, although Art. 10(2) deems the request refused only "Otuz gün içinde bir cevap verilmezse" (if no reply is given within thirty days).
  Says now: the seat has a new input, `Art 10 final reply within window` (the ninth of the seat's inputs, after `Art 10 non-final reply`; the seat has 38 inputs now, and the input for the acceptance of the istinaf application is the 33rd of them), and `Article 10 silence facts` a new field, `final reply given within the silence window`.
  If it is TRUE, `article 10 silence` is `final reply given within the silence window: no refusal is deemed (Art. 10(2))`, and `first-instance filing` is `no filing verdict` with a reason that says that, where the reply is subject to challenge, the filing period begins on the day following the applicable event under Art. 7(2) (ordinarily the notification of the reply in an administrative dispute, Art. 7(2)(a); in a dispute over a tax, duty or charge, the event that Art. 7(2)(b) lists) and that the question does not collect the information needed to calculate that deadline; neither the reason nor the description of the input tells the user how to count a suit period from that event.
  The first wording of the reason named Art. 7(2)(a) only; it was corrected on 2026-12-23 ("Follow-up of 2026-12-23").
  Decided by Claude 2026-12-22, pending Meng's review: that the answer carries no number of days, because the encoding has no input for the date of the service of the reply; and that the flag is read first, after the check for negative numbers, so a non-final reply or a late reply entered as well is not read.
  Written by: the contributor's seat and rules, from their first commit; the gap was not in this file before.
  Pointed out by the contributor: yes.
  A caller that passes fewer inputs than the seat has gets an error from `l4` ("expects 35 inputs, but here it is given 33 inputs" at that change), not a wrong answer; a service deployed from the seat needs the two new parameters of that change, this one and `istinaf accepted in whole or in part`, and the three added on 2026-12-23 (`BIM removal and file sent back on a ground of Art. 45(5)`, `appealability not yet closed before 4 June 2025` and `regional court decision not yet final on 26 June 2025`); the first of the three was named `BIM removal and file sent back` when it was added the same day, and a caller that names inputs needs the new name.
  Every earlier test that builds the Article 10 facts or calls the seat enters the new input as FALSE; no expected value changed.
  The answer type `Article 10 silence answer` has one more constructor: a caller that matches every constructor of it needs a new arm.
  Fourteen tests were added in a new file, `tr-2577-tests-final-reply.l4`.

- Figures in the review tests that are not the limits of any year (the contributor's point 1, last sentence).
  Said: one comment, in the section on which monetary figure fits which date, said that the figures entered for later years are inputs of the tests and not the figures of those years; the sections after it, which enter figures for 2025 and 2026 of their own, said nothing, and 44,000 TL was both an input of the tests and the figure that the contributor gives as the official istinaf limit for 2025.
  Says now: each section of `tr-2577-tests-review.l4` that enters such figures says that they are illustrative inputs of the tests, not the limits of any year, and the helper that enters a cassation limit of 1,500,000 TL says so too; each section that uses 44,000 TL or 55,000 TL says that 44,000 is the figure the contributor gives for 2025 and 55,000 the one they give for 2026 (the figures that `tr-2577-tests-limit-date.l4` labels in the same way), which we have not checked against an official source, and where a section enters one of them for a date it does not belong to (44,000 for a date in 2026) it says so.
  Written by: Claude (the tests of items 4, 5, 10, 11 and 14 of "Changes made on review").
  Pointed out by the contributor: yes.
  Comments only: no test and no expected value changed.

- Day 182 in the test of the four-month cap (the contributor's point 6(e)).
  Said: the test of an application made on 1 March 2026 called day 182 the last day of the suit period and day 183 late, without saying that day 182 is 30 August 2026, a Sunday.
  Says now: a comment at that test says so, and says that Art. 8 is not deposited and not encoded, so a period the encoding calls out of time may be in time under it.
  Art. 8 and Art. 61 (the contributor names both, for holidays and the judicial recess) are not in the deposit; the encoding does not count a period that ends on a day off any differently, and this file already said so under "Before trusting this encoding".
  Written by: Claude (item 1 of "Changes made on review").
  Pointed out by the contributor: yes.
  A comment only: no code, no test and no expected value changed.

- Istinaf and cassation both shown as open for one decision (the contributor's point 6(c)).
  Said: nothing.
  The seat has no input for the tier of the decision appealed (first-instance court, regional administrative court, Council of State chamber) except the flag for a Council of State chamber's own decision, so for one decision of 1 September 2026 on a subject enumerated in Art. 46(1) it answered `istinaf admissible and timely within 30 days` in `regional appeal (istinaf)` and `cassation admissible under Art. 46(1) and timely within 30 days` in `Council of State cassation (temyiz)`.
  Art. 45(1) gives istinaf against the decisions of administrative and tax courts, and Art. 46(1) gives cassation against the final decisions of the Council of State chambers and the regional administrative courts' decisions in the listed cases; a decision of a regional administrative court is not appealed to istinaf.
  Says now: the seat's description of `court type` says that the seat does not ask which court gave the decision, that both answers can be shown as open for one decision, and that the reader should read only the answer that fits.
  The input for the tier of the decision is not built: it is open work (see "Open work pointed out by the contributor").
  Written by: the contributor's seat, from their first commit (its `court type` is the court of the filing period, Council of State or administrative court against tax court); item 9 of "Changes made on review" added the flag for a Council of State chamber's decision, which settles that tier only.
  Pointed out by the contributor: yes.
  A description only: no code, no test and no expected value changed.

## Open work pointed out by the contributor

These points of the contributor's second comment are not built.
Each is something they pointed out, credited to them here; none of the texts or decisions they cite is in the deposit, and we have not checked any of them.

- A transitional article of Law No. 7524, on regional court decisions given in the weeks before 2 August 2024, should be deposited (point 1).
  Not built: the transitional article is not deposited, so a decision on a money dispute given before 2 August 2024 is answered `not covered` where no limit was entered for its date; a limit that was entered is used, and the answer says that it is the caller's ("Which date fixes the monetary limit").
- The limits for 2025 and 2026 that the contributor gives as the official ones (point 1).
  Not built as constants: no rule holds a figure for those years, so the limits stay inputs and the answer still says that a limit is needed where none is entered; the tests in `tr-2577-tests-limit-date.l4` use the contributor's figures as inputs.
  The contributor says, in their comment on pull request #159, that they checked the figures against two communiqués under the Tax Procedure Law (Nos. 574 and 585, rates of 43.93% and 25.49%) and that they are correct.
  We have not read the communiqués; applying those two rates to the deposited base figures, with the parts under a thousand lira ignored (Additional Art. 1(1), deposited line 27), gives the figures in the tests (44,000; 388,000; 1,324,000 for 2025 and 55,000; 486,000; 1,661,000 for 2026).
- A new administrative act, independent of the refused petition, which the contributor says would change the example of fork F4 (point 2).
  Not built: no input says that the authority issued one.
- Two further Constitutional Court decisions that the contributor asks to be modelled with the Art. 45(6) point, for our Q5 (point 3).
  Not built here: they are not deposited and we have not checked them; the Art. 45(6) point itself is built ("The annulment of the first sentence of Art. 45(6)").
- The enacting body of Law No. 2577: the contributor says that it can be named and that the TBMM parliamentary archive shows it (point 5).
  Not built: this file stopped naming it because the deposit gives the date of adoption and the Gazette issue and not the body (item 7 of "Changes made on review"); we have not checked the archive.
- The contributor says that where an administrative act does not state a shorter special filing period the general period applies, and cites a decision of the Council of State for it (point 6, on our Q3, which asks a different question).
  Not built: no input says whether the act states a period; `special deadline days` is 0 where none is given.
- Days since the service of a final reply (the contributor's point 6(a), in their comment on pull request #127 of 2026-12-22, which raised the final reply): the filing period begins on the day following the applicable event under Art. 7(2) (ordinarily the notification of the reply in an administrative dispute; for taxes, duties and charges, the event that Art. 7(2)(b) lists), and the seat has no input for the date of that event.
  Not built: it needs a new input for that date; a final reply now gives `no filing verdict` with no number of days.
- An input for the tier of the decision appealed (first-instance court, regional administrative court, Council of State chamber), which would stop the seat showing both istinaf and cassation as open for one decision (point 6(c)).
  Not built: the seat's description of `court type` says that it does not ask.
- Public holidays and the judicial recess (Arts. 8 and 61), as a calendar boundary (point 6(e)).
  Not built: neither article is deposited; a comment at the test of the four-month cap says that day 182 is a Sunday.

## Scope

Encoded: the number of days of the suit period (Art. 7(1), Art. 20/A(2)(a)) and whether a suit filed so many days after the event is in time; the silence window, the final reply given within it, the non-final reply, the four-month waiting cap and the late reply of Art. 10(2), before and after Law No. 7331; the petition to the superior authority and its effect on the suit period (Art. 11(1)-(3)), not in the urgent procedure (Art. 20/A(2)(b)); one answer for the suit that takes an Article 10 application or an Article 11 petition into account; the 15-day direct cassation of Art. 20/A(2)(g); whether a decision of an administrative or tax court is open to istinaf (Art. 45(1), (8)) and a regional court decision to cassation (Art. 46(1), (2) and the former Art. 46(1)(c)) and whether the thirty days still run; and that a regional court decision that accepts the istinaf application, given under the earlier Art. 46 from 26 June 2025, or before it and still not final on that day (the contributor's view, in their comment on pull request #179), is no longer final under the first sentence of Art. 45(6), which is answered on the contributor's view where their comment on pull request #171 decides the case (a removal with the file sent back: final; a removal and redecision in a dispute with no money value: open; a money dispute at or below the former Art. 46(1)(c) limit: final, with the other reading beside it), and otherwise as depending on conditions that the sources we read do not give.
Five points where the words allow two readings are answered on both (F1, F2, F4, F5, F6); one (F3, a dispute with no money value) is answered on the contributor's reading, with the other reading recorded in this file; the seat's description of the input states the default as an assumption and points here.
The monetary limits of Articles 45 and 46 are inputs, except that the base figures of Law No. 7524 are used for a date from 2 August to 31 December 2024; the date that fixes the limit is the date of the decision for a decision given before 4 June 2025 whose appealability had been closed and the date the suit was filed for a suit filed on or after it, and a suit filed before that day that was not yet closed on it (decided on or after it, or decided before it with the question of appealability not yet closed) is answered on both readings, the filing-date reading being the one applied (see "Which date fixes the monetary limit").
Not encoded: how the count of days starts (Art. 7(2)-(4)), which acts bring the urgent procedure (Art. 20/A(1)), the court's own timetable (Art. 20/A(2)(c)-(f), (h)-(j)), the content of regional court decisions (Art. 45(2)-(7)), the subjects listed in Art. 46(1)(d)-(n) (one input), the seven-day cassation of Art. 45(2) (it depends on Art. 48, which is not deposited), the monetary limits for a date outside 2 August to 31 December 2024 (they are inputs, or the answer says that the limit is needed or that the period is not covered), the hearing question of Art. 17 (Additional Art. 1(2) fixes its limit by the date of the suit; Art. 17 is not deposited), the last sentence of Additional Art. 1(2) as Law No. 7524 Art. 54 wrote it (a later rise is not applied to a case looked at again after removal or reversal; whether Law No. 7550 kept it is not known to this encoding; the contributor's comment on pull request #159 says that Law No. 7550 removed it, and no answer depends on it), and Articles 8 and 27, which are not deposited.

## Source text

Deposited in `../../registers/source-bundle/tr-2577-tr.txt` (Mevzuat Bilgi Sistemi consolidated extract of Articles 7, 10, 11, 20/A, 45 and 46; 202 lines) and `tr-2577-historical-tr.txt` (84 lines).
Exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.

Artefacts of the extraction, left as deposited and not edited:

- Line 98 of `tr-2577-tr.txt` holds a stray consolidation fragment (`"şekilde değiştirilmiştir."`) inside Art. 45(1), between lines 96 and 99; the contributor disclosed it, and the `src:` comments quote lines 93-96 and 99-100 around it.
- Footnote numbers are fused to the text at the ends of lines 100 (`... başvurulamaz. 31`), 105 (`... başvurulabilir. 32`) and 149 (`... temyiz edilebilir:3435`).

## Law used but not deposited

Law No. 7550, Art. 7 and Art. 21 (Official Gazette of 4 June 2025, No. 32920 (Mükerrer)).
Art. 7 replaces paragraph 2 of Additional Art. 1 of Law No. 2577: for deciding which cases need a hearing under Art. 17 and which decisions may go to istinaf or cassation under Arts. 45 and 46, the monetary limit as at the date the suit was filed is the basis.
Art. 21 brings the law into force on its publication, 4 June 2025, and Art. 7 is its only change to Law No. 2577; it has no transitional article.
These were read on 2026-12-22 from the Official Gazette of 4 June 2025 (mükerrer issue, no. 32920) and from the consolidated text of Law No. 2577 on mevzuat.gov.tr, which marks paragraph 2 of Additional Art. 1 as replaced on 4 June 2025 by Art. 7 of Law No. 7550; they are not deposited, and the reading of Art. 7 is the contributor's, checked against those pages only.
The deposit has no text of Law No. 7550, so no `src:` line cites it, no Turkish text of it is in this repository, and the rules and tests cite it by number and article.
The change date, 4 June 2025, was taken from Art. 21 of Law No. 7550, and the day of publication is taken to be a day on which the new rule applies (decided by Claude 2026-12-22, pending Meng's review; the tests have a suit filed on 3 June and one on 4 June 2025, and a decision given on 3 June and one on 4 June 2025).

The annulment of the first sentence of Art. 45(6): the Constitutional Court's decision of 27/3/2025 (E. 2024/189, K. 2025/83), the footnote on Art. 45(6) and the amendment table of the official consolidated text of Law No. 2577 on mevzuat.gov.tr.
These are cited as a checker's reading of the official page https://www.mevzuat.gov.tr/mevzuatmetin/1.5.2577.htm of 2026-12-22; they are not deposited, the Turkish text of the footnote is quoted once, under "The annulment of the first sentence of Art. 45(6)", and the decision itself has not been read.
Also not deposited: the wording of Art. 45(5) in force before Law No. 7589 Art. 5 replaced it; the deposit has the replaced text, in force from 31 July 2026, and the historical file has Art. 5 of Law No. 7589 with the new text only (lines 44-58), not the text it replaced.
The contributor quotes the earlier wording in their comment on pull request #171 from the Constitutional Court's judgment (see "A removal with the file sent back (Art. 45(5))"); we have not read the judgment.
On 2026-12-23 lines 44-71 and 80-84 of the historical file were compared with the text of the Official Gazette page of 31 July 2026 (https://www.resmigazete.gov.tr/eskiler/2026/07/20260731-1.htm), ignoring spacing, markup and the Turkish letters, which came out garbled in the fetched text, and every line matched; Art. 5 of Law No. 7589 on that page has the same new text of Art. 45(3) and (5) as the deposit, and so does not give the earlier one.
On the same day the page of the Official Gazette of 4 June 2025 (https://www.resmigazete.gov.tr/eskiler/2025/06/20250604M1-1.htm) was read: it mentions Law No. 2577 once, in Art. 7 (paragraph 2 of Additional Art. 1, with the words that fix the limit by the date the suit was filed), its Art. 21 brings the law into force on publication, and it has no transitional article for Law No. 2577.

## Coverage of the deposited articles

One row per paragraph (or lettered item where the encoding treats it separately).
`encoded`: a rule answers it; `inert`: the text is repealed or states no rule for the claimant; `out-of-scope`: the encoding does not answer it, and the reason says why; `deferred`: it should be encoded and is not, and the reason says what is missing.
Line numbers are those of the files as deposited.

### Article 7: time for suit (lines 4-22)

| Provision | What it says | Disposition | Where, or why not |
|---|---|---|---|
| 7(1) | Sixty days (Council of State, administrative courts), thirty (tax courts), unless a special law says otherwise | encoded | `Articles 7 and 20/A: check lawsuit filing deadline`, `days of the suit period`; the special law's period is the input `special statutory deadline days` |
| 7(2)(a), (b) | The period starts the day after written notification (administrative disputes), or after the event listed for taxes, duties and similar charges | out-of-scope | The encoding starts from "days elapsed since service or trigger", which the caller counts; which event is the trigger is not tested |
| 7(3) | Notification by announcement: the period starts fifteen days after the last announcement | out-of-scope | Same: the caller supplies the count; the fifteen days are not added |
| 7(4) | Regulatory acts that must be announced: the period starts the day after announcement; suit may be against the act, the application, or both | out-of-scope | Same; the three kinds of suit are not distinguished |

### Article 10: silence of the authorities (lines 24-36)

| Provision | What it says | Disposition | Where, or why not |
|---|---|---|---|
| 10(1) | A person may apply to the authorities for an act or action that could be the subject of an administrative suit | inert | It gives a right to apply; the seat asks whether an application was made (`Art 10 application made`) and when |
| 10(2), sentences 1-2 | No reply in thirty days: the request is deemed refused; suit within the suit period from the end of the thirty days | encoded | `Article 10: assess administrative silence`; 60 days for an application before 14 July 2021 (Law No. 7331, Temp. Art. 10); the last day is fork F1; a final reply given within the thirty days deems no refusal and no days are counted (the input `Art 10 final reply within window`) |
| 10(2), sentences 3-5 | A reply within the thirty days that is not final may be treated as a refusal, or the final reply awaited; the suit period does not run meanwhile; the wait cannot pass four months from the application (six before 14 July 2021) | encoded | Same function; answers `non-final reply received: claimant may sue now or wait up to statutory cap` and `non-final reply: waiting cap over; the filing period counts from its end`; the count after the cap is assumption A1; the claimant who treats the reply as a refusal and sues at once is an open question (Q1) |
| 10(2), sentence 6 | If no suit was filed, or the suit was dismissed as out of time, and the authority replies after the thirty days: sixty days from service of the reply | encoded | Same function; answers `late reply reopens 60-day filing window` and `late reply: the 60 days from its service have passed`; the flag `prior merits judgment already entered` is the contributor's reading of the two cases the sentence names (Q2) |
| 10(3) | Repealed (4001, 1994) | inert | Nothing to encode |

### Article 11: petition to a superior authority (lines 38-48)

| Provision | What it says | Disposition | Where, or why not |
|---|---|---|---|
| 11(1) | Before suing, a person may ask the superior authority (or the authority that acted) to withdraw or change the act, within the suit period; the petition stops the running period | encoded | `Article 11: assess petition tolling and remaining deadline`; a petition made after the period has run out stops nothing (`Article 11 petition filed after original deadline expired`) |
| 11(2) | No reply in thirty days (sixty before Law No. 7331): deemed refused | encoded | Same function; the last day is the same choice as fork F1, not named in the answer; the silent days beyond the window count as days since the refusal, and more days than those, without an express refusal, are an invalid chronology (assumption A2); an express refusal that comes after the window is fork F4 |
| 11(3) | After the refusal the period starts again and the days already used count | encoded | Same function: `timely suit after Article 11 rejection (tolled period resumed)` with the days left, or `out of time after Article 11 rejection` with the days late; the days since the refusal are the days entered after an express refusal; without one they are the silent days beyond the window, and more days entered than those are an invalid chronology (assumption A2); an express refusal after the window is fork F4 |
| 11(4) | Repealed (4001, 1994) | inert | Nothing to encode |

### Article 20/A: urgent procedure (lines 50-88)

| Provision | What it says | Disposition | Where, or why not |
|---|---|---|---|
| 20/A(1), (a)-(f) | The six kinds of act to which the urgent procedure applies | out-of-scope | The caller states whether the suit is in the urgent procedure (`is urgent procedure under Article 20/A`); the list is not applied, so the encoding cannot tell that a suit is or is not one of them |
| 20/A(2)(a) | Suit period thirty days | encoded | `Articles 7 and 20/A: check lawsuit filing deadline`; it overrides a special law's period in the encoding, which is the contributor's choice (Q3) |
| 20/A(2)(b) | Article 11 does not apply | encoded | `Article 11 inapplicable in Article 20/A urgent procedure`; in the one answer for the suit, a petition stops nothing |
| 20/A(2)(c) | First examination within seven days, service of the petition | out-of-scope | A duty of the court; no question for the claimant |
| 20/A(2)(d) | Defence in fifteen days, extendable once by up to fifteen | out-of-scope | A period of the defendant |
| 20/A(2)(e) | No objection to decisions on stay of execution | out-of-scope | Stay of execution is outside the scope |
| 20/A(2)(f) | Decision within one month of the file being complete | out-of-scope | A duty of the court |
| 20/A(2)(g) | Cassation within fifteen days of service of the final decision | encoded | Article 46 function: `direct cassation to Council of State admissible and timely within 15 days` |
| 20/A(2)(h) | Cassation petitions examined within three days; Art. 48 applies by analogy | out-of-scope | A duty of the court; Art. 48 is not deposited |
| 20/A(2)(ı) | Fifteen days to answer a cassation petition | out-of-scope | A period of the other party |
| 20/A(2)(i) | How the Council of State decides | out-of-scope | Court procedure |
| 20/A(2)(j) | Cassation decided in two months, decision served in one | out-of-scope | A duty of the court |

### Article 45: istinaf (lines 90-142)

| Provision | What it says | Disposition | Where, or why not |
|---|---|---|---|
| 45(1), sentence 1 | Against decisions of administrative and tax courts, istinaf within thirty days of service, to the regional administrative court | encoded | `Article 45: check regional administrative appeal (istinaf)`; a decision of a Council of State chamber is answered `istinaf not open` (it goes to cassation, Art. 46(1)) |
| 45(1), sentence 2 | Tax suits, full-remedy suits and annulment suits against administrative acts whose subject does not exceed 31,000 TL are final | encoded | Same function; "does not exceed" is `AT MOST`; the limit is an input, and the base figure is used only for a date from 2 August to 31 December 2024 ("Which date fixes the monetary limit"); a dispute with no money value is answered on the contributor's reading (F3) |
| 45(2), sentences 1-2 | Istinaf follows the forms and procedures of cassation; files are sent to the regional court whatever the petition asks | out-of-scope | Court procedure |
| 45(2), sentence 3 | Seven days to apply for cassation against decisions the regional court gives under Art. 48(7) | deferred | Art. 48 is not deposited, so when it applies is not known; no answer carries the seven days |
| 45(3) | The regional court's three ways of dismissing the istinaf | out-of-scope | What the court decides, not whether the claimant may apply |
| 45(4) | If the decision is unlawful the regional court removes it and decides again | inert | Its event is the input `is BIM removal and redecision`, which the cassation answers read; it also counts as an acceptance of the istinaf application for the annulment of the first sentence of Art. 45(6) |
| 45(5), (a)-(g) | Seven cases in which the regional court removes the decision and sends the file back, finally | encoded (the finality); the cases are out-of-scope | The input `BIM removal and file sent back on a ground of Art. 45(5)` TRUE answers `cassation barred (BIM decision is final)` with a reason that names Art. 45(5), whatever Art. 46 says and whatever the value, and before any limit is asked for; for a decision given from 31 July 2026 the deposited words support it (lines 131-132); for an earlier one it rests on the contributor's account of the earlier wording, which is not deposited ("A removal with the file sent back (Art. 45(5))"); a remand on a ground that Art. 45(5) does not list takes FALSE on that input and TRUE on the acceptance input and is answered like any other acceptance (tested for three dates); the seven grounds are not tested one by one |
| 45(6), sentence 1 | Regional court decisions not open to cassation under Art. 46 are final | encoded | The finality is in the `cassation barred` answers, except for a decision that accepts the istinaf application and was given under the earlier Art. 46 from 26 June 2025, or before it and still not final on that day (the input `regional court decision not yet final on 26 June 2025`, the contributor's view), which the Constitutional Court's annulment of this sentence reaches; on the contributor's view it is open for a removal and redecision in a dispute with no money value, final with the other reading beside it (F6) for a money dispute at or below the former Art. 46(1)(c) limit, and `answer depends on whether cassation lies after the annulment of the first sentence of Art. 45(6)` for any other acceptance ("The annulment of the first sentence of Art. 45(6)") |
| 45(6), sentence 2 | These decisions go back to the first-instance court, which serves them within seven days | out-of-scope | The seven days are the court's |
| 45(7) | A judge who took part cannot sit on the istinaf | out-of-scope | Court composition |
| 45(8) | No istinaf in the urgent procedure | encoded | `istinaf barred in Article 20/A urgent procedure` |

### Article 46: cassation (lines 144-202)

| Provision | What it says | Disposition | Where, or why not |
|---|---|---|---|
| 46(1), chapeau | Council of State chamber final decisions and regional court decisions in the listed cases: cassation within thirty days of service | encoded | `Article 46: check Council of State cassation (temyiz)` |
| 46(1)(a) | Annulment suits against regulatory acts | encoded | One input, `is enumerated Art. 46(1) non-monetary subject` |
| 46(1)(b) | Over 920,000 TL: tax, full-remedy and administrative-act suits | encoded | Same function; "exceeds" is `GREATER THAN`; the limit is an input ("Which date fixes the monetary limit"); a dispute with no money value does not exceed it on any reading |
| 46(1)(c) | (Added by Law No. 7524, repealed by Law No. 7589) over 270,000 and not over 920,000, after removal and redecision by the regional court | encoded | The deposited consolidation shows only the repeal (line 155); the wording is in the historical file (Law No. 7524 Art. 53, line 24); used for decisions from 2 August 2024 up to the day before 31 July 2026, and on the day itself under fork F2 |
| 46(1)(d)-(n) | Twelve further subjects (dismissal, trade bans, appointments, plans, mining, exams and others) | encoded | The same one input as (a); the subjects are not told apart, and the caller says whether the dispute is one of them |
| 46(2), chapeau | After removal and redecision by the regional court, cassation within thirty days in cases outside paragraph (1), except (a)-(f) | encoded | Same function, for decisions after 31 July 2026 (fork F2 for the day itself) |
| 46(2)(a) | Single-judge cases | encoded | `excluded under Article 46(2)(a)` |
| 46(2)(b)-(d) | Laws 4081, 3091 and 6458 | encoded | One input, `falls under Art. 46(2)(b)-(d) or (f) exclusion` |
| 46(2)(e) | Value under the 920,000 TL limit, and the difference between the two decisions not over the Art. 45(1) limit | encoded | `excluded under Article 46(2)(e)`; "altında kalan" is `LESS THAN`, "geçmeyen" is `AT MOST`; both limits are inputs; a dispute with no money value is not excluded (F3) |
| 46(2)(f) | Only costs and fees | encoded | Same input as (b)-(d) |

### The amending laws in the historical file

| Provision | What it says | Disposition | Where, or why not |
|---|---|---|---|
| Law No. 7331 Art. 1 (line 2) | Art. 10(2): sixty becomes thirty, six months become four, the sixty-day period of the last sentence becomes thirty | encoded | The silence window and cap before and after 14 July 2021; the sixty days from the service of a late reply do not change |
| Law No. 7331 Art. 2 (line 4) | Art. 11(2): sixty becomes thirty | encoded | `Article 11` function |
| Law No. 7331 Art. 3 (line 6) | Art. 13(1): sixty becomes thirty | out-of-scope | Art. 13 is not deposited |
| Law No. 7331 Art. 5, Temp. Art. 10 (line 9) | Applications made to the authority before commencement keep the earlier periods | encoded | An application dated before `Law 7331 effective date` gets 60 days and six months; one made on that day gets the new periods |
| Law No. 7331 Art. 27 (lines 11-15) | Commencement: Arts. 1, 2, 5 on publication (14 July 2021) | encoded | `Law 7331 effective date`; the rest of the article concerns other articles |
| Law No. 7524 Art. 52 (lines 18-20) | Art. 45(1) 31,000 TL; seven days for cassation against Art. 48(7) decisions | encoded / deferred | The 31,000 TL as under 45(1); the seven days as under 45(2), sentence 3 |
| Law No. 7524 Art. 53 (lines 22-24) | Art. 46(1)(b) 920,000 TL; new (c) 270,000 to 920,000 | encoded | As under 46(1)(b), (c) |
| Law No. 7524 Art. 54, Add. Art. 1 (lines 26-28) | Limits rise every year by the revaluation rate from the start of the calendar year; for istinaf and cassation the limit is the one of the day the final decision was given; for the hearing of Art. 17 the one of the day the suit was filed; a later rise is not applied to a case looked at again after removal or reversal | encoded in part; paragraph 2 replaced from 4 June 2025 by Law No. 7550 Art. 7 | For a decision given before 4 June 2025 the date of the decision fixes the limit, and the figures that fit it ("Which date fixes the monetary limit"); the yearly figures themselves are not deposited, so they are inputs; not encoded: the Art. 17 limb (Art. 17 is not deposited) and the last sentence |
| Law No. 7550 Art. 7 and Art. 21 (not in the historical file; Gazette of 4 June 2025, No. 32920 (Mükerrer)) | Additional Art. 1(2): the limit as at the date the suit was filed is the basis for the hearing of Art. 17 and for istinaf and cassation; in force on publication; no transitional article | encoded | `Law 7550 effective date`; a suit filed on or after 4 June 2025 takes the limit of the date it was filed; a suit filed before that day and not yet closed on it is fork F5 ("Law used but not deposited") |
| Law No. 7524 Art. 60 (lines 30-41) | Commencement; Arts. 52-54 are in the "other provisions" paragraph, on publication (2 August 2024) | encoded | `Law 7524 effective date` |
| Law No. 7589 Art. 5 (lines 44-58) | Art. 45(3) and (5) as now worded | encoded in part | See 45(3), 45(5) above; the finality of a removal with the file sent back is encoded |
| Law No. 7589 Art. 6 (lines 60-67) | Art. 46(1) numbered, (c) repealed, new 46(2) | encoded | See 46(1)(c), 46(2) above |
| Law No. 7589 Temp. Art. 1(1), (2), (4)-(10) (lines 69, 70, 72-78) | Transitional rules for other laws (2004, 2576, 2659, 4721, 5237, 5271, 6098, 6100) | out-of-scope | They do not concern Law No. 2577 |
| Law No. 7589 Temp. Art. 1(3) (line 71) | The new Art. 46 applies to regional court decisions given after the day it came into force; earlier ones stay under the earlier provisions | encoded | The day itself is fork F2 |
| Law No. 7589 Art. 26 (lines 80-84) | Commencement: Art. 3 from 23 July 2026; Arts. 11, 12 and 22 three months after publication; the others on publication (31 July 2026) | encoded | `Law 7589 effective date`; Arts. 5 and 6 are in the "others" paragraph |

## Temporal vintages modelled

1. Law No. 7331 (published 14 July 2021), Arts. 10(2) and 11(2): the silence window from 60 to 30 days, the waiting cap after a non-final reply from 6 to 4 months, for applications made from that day on.
2. Law No. 7524 (published 2 August 2024), Arts. 45(1) and 46(1)(b), (c): 31,000 TL and 920,000 TL, and for 46(1)(c) 270,000 TL; line 151 of the deposit records that the Constitutional Court cancelled the earlier (b) (decision E.2023/36, K.2023/142, 26 July 2023).
3. Law No. 7589 (published 31 July 2026), Art. 46(2): cassation after removal and redecision by the regional court, outside paragraph (1), except the six exclusions; the former 46(1)(c) is repealed.
4. Law No. 7550 (published 4 June 2025, not deposited), Art. 7: the limit of the date the suit was filed fixes the istinaf and cassation limits; a decision given before that day whose appealability had been closed keeps the limit of the date of the decision, and a suit filed before it that was not yet closed on it is fork F5.

## Fork register

A fork is a point where the words allow two readings and the encoding keeps one.
The default is the contributor's reading; for F1, F2, F4, F5 and F6 the answer says which was applied and gives the other in words, so a reader who prefers the other reading sees where it would differ (for F5 each answer carries the limits of its own date); for F3 the answer applies the default, the entry below gives the other reading, and the seat's description of `dispute value TRY` states the default as an assumption and points to that entry.
Decided by Claude 2026-12-22, pending Meng's review: that each is a fork, and each default except F5's.
F5's default is the contributor's, in their comment on pull request #159, which the encoding follows from 2026-12-23 (decided by Claude 2026-12-23, pending Meng's review); F6's is also theirs.
Nobody has been asked about any of them.

### F1: the last day of the silence window (Art. 10(2), sentences 1-2; Art. 11(2))

- Words: "Otuz gün içinde bir cevap verilmezse istek reddedilmiş sayılır" (if no reply is given within thirty days, the request is deemed refused) and "otuz günün bittiği tarihten itibaren dava açma süresi içinde ... dava açabilirler" (from the date the thirty days end they may sue within the suit period).
- Default reading (the contributor's): the request is deemed refused on the thirtieth day itself (the sixtieth for an application before 14 July 2021), and the suit period counts from that day.
- Other reading: a reply on the thirtieth day is still given "within thirty days", so the request is deemed refused only when that day is over; on the thirtieth day the claimant is still waiting and no period runs.
- Where it differs: only on the thirtieth (sixtieth) day after the application. The answer is `filing deadline depends on how the last day of the silence window is read (Art. 10(2))`, with the days of the period, the days left on the default reading and both readings in words. Every other day has one answer.
- Not named in the answer, and the same choice: Art. 11(2) on its thirtieth day, and a late reply served exactly on the thirtieth day, which the encoding counts as a late reply (the other reading would call it a reply within the thirty days).

### F2: a decision given on 31 July 2026 (Law No. 7589 Temp. Art. 1(3))

- Words: the changes to Art. 46 apply to regional court decisions given "sonra" (after) the day the article came into force; those given "önce" (before) stay under the earlier provisions. The day itself is in neither sentence.
- The deposit does not say which article of Law No. 7589 holds Temp. Art. 1, and Art. 26 of that law gives Arts. 3, 11, 12 and 22 other commencement dates; the encoding takes the day it came into force to be the day of publication, 31 July 2026, which is right if the temporary article is in none of those four (Q7).
- Default reading (the contributor's): the new Art. 46 applies to a decision given on 31 July 2026.
- Other reading: the earlier provisions (former Art. 46(1)(b), (c) of Law No. 7524) apply to it.
- Where it differs: only for a decision given on that day, and only when the two readings answer differently (for example, a removal and redecision with a value of 500,000 TL and a difference of 31,000 TL is final on the new text and open under former 46(1)(c) on the old). The answer is `answer depends on how Temp. Art. 1(3) of Law No. 7589 treats a decision given on the day it came into force`, with both answers and both readings in words. Where both give the same answer, it is given plain.

### F3: a dispute with no money value (Art. 45(1); Art. 46(2)(e))

- Words: Art. 45(1) makes final the decisions in tax suits, full-remedy suits and annulment suits against administrative acts "konusu otuz bir bin Türk lirasını geçmeyen" (whose subject does not exceed 31,000 lira); Art. 46(2)(e) excludes a regional court decision whose "miktar veya değeri" (amount or value) remains "altında" (below) the cassation limit, where the difference from the first-instance decision does not exceed the Art. 45(1) limit. An annulment suit against an act may have no money value at all (the input `dispute value TRY` is 0), and the words do not say whether such a dispute is a subject that "does not exceed" a limit, or an amount below one.
- Default reading (the contributor's, whose NOTES said that a dispute with `dispute value TRY = 0` is "treated as not barred by the monetary istinaf floor"): such a dispute is neither; the monetary finality bar of Art. 45(1) does not apply to it, and Art. 46(2)(e) does not exclude it. Istinaf is open (or out of time) as for any other decision, and no figure is asked for in any year. This is what the encoding answers.
- Other reading: a dispute with no money value does not exceed any limit and is below any limit, so Art. 45(1) makes the first-instance judgment final, and Art. 46(2)(e) excludes a regional court's redecision where the difference does not exceed the istinaf limit. On this reading the answer would need the limits for the date of the decision, so it could be `monetary limit needed` or `not covered`. No answer shows it; the seat's description of `dispute value TRY` states the default as an assumption and points here, and does not give this reading.
- Why the other reading is not in each answer: Art. 46(1)(a) (annulment of regulatory acts), (d) (annulment of removal from a profession, public service or student status) and (f) (appointments, transfers and removals made by joint decree, and of department heads and more senior public officials) open cassation against regional court decisions in suits that commonly have no sum. Cassation of such a decision presupposes that istinaf was open to the decision; if every dispute with no money value were final at first instance, no regional court decision of that kind could exist. This is an inference from the structure of the deposited articles, not a quoted rule, and nobody has been asked.
- Not forked: Art. 46(1)(b) and the former Art. 46(1)(c) need a subject that exceeds a limit ("aşan"), which no reading gives a dispute with no amount; a dispute with a money value of any size is compared with the limit.
- As contributed, the encoding applied the default reading without naming it as a reading. Two of the contributor's seat tests enter a value of 0 for cassation; the answer is the same on both readings (a chamber decision, or an exclusion of Art. 46(2)(b)-(d), settles it first), so neither of them changed.

### F4: an express refusal of an Article 11 petition that comes after the silence window (Art. 11(2), (3))

- Words: "Otuz gün içinde bir cevap verilmezse istek reddedilmiş sayılır" (11(2): if no reply is given within thirty days, the request is deemed refused) and "İsteğin reddedilmesi veya reddedilmiş sayılması halinde dava açma süresi yeniden işlemeye başlar" (11(3): if the request is refused or deemed refused, the suit period starts again). The text does not say what a refusal that comes after the request was already deemed refused does. Art. 10(2) says in so many words that a reply given after the thirty days gives sixty days from its service (lines 33-35); Art. 11 has no such sentence.
- Default reading (the contributor's): the express refusal is a refusal ("reddedilmesi") and starts the period again from its own day; the days since it are the days entered, and the silence before it does not count.
- Other reading: the request was deemed refused when the window ended (11(2)) and the period started again then (11(3)); a later express refusal starts nothing, so the days since the refusal are the days of silence beyond the window plus the days since the express refusal.
- Where it differs: only for an express refusal that comes after the window (more than thirty days of waiting, or sixty for a petition before 14 July 2021). The answer is `answer depends on whether an express refusal after the silence window starts the period again (Art. 11(3))` in `article 11 tolling`, and `filing deadline depends on whether an express refusal after the silence window starts the suit period again (Art. 11(3))` in `first-instance filing`, each with both answers and both readings in words. Example: petition on day 10 of a 60-day period, express refusal after 100 days of waiting, none since: 50 days left on the default; 20 days late on the other. An express refusal inside the window or on its last day, and a petition left unanswered with no express refusal (assumption A2), have one answer.

### F5: a suit filed before 4 June 2025 whose appealability was still open on that day (Additional Art. 1(2), as Law No. 7550 Art. 7 wrote it)

- Words: Law No. 7524 Art. 54 (deposited, line 28) took the limit of the day the final decision was given; Law No. 7550 Art. 7 (not deposited; "Law used but not deposited") takes the limit as at the date the suit was filed, in force from 4 June 2025.
  The Official Gazette page of Law No. 7550 was read on 2026-12-23: Art. 7 replaces paragraph 2 of Additional Art. 1 with one sentence, Art. 21 brings the law into force on publication, and there is no transitional article for Law No. 2577.
  The contributor's comment on pull request #159 says the same of Art. 7 and Art. 21, and adds that the former last sentence of the paragraph, on later rises after a reversal or remand, "is gone as well".
  The page gives the new paragraph as that one sentence, so the former last sentence is not in it; nothing in the encoding applied that sentence, so no answer changes.
- What the words leave open: whether the new paragraph reaches a suit that was already filed before 4 June 2025 and was not yet closed on that day, or the earlier paragraph continues for it. A law with no transitional article can be read either way: as applying to every decision given after it came into force, or as leaving a suit filed earlier under the rule in force when it was filed.
- Default reading, the reading applied (the contributor's, in their comment on pull request #159): the date the suit was filed fixes the limit, and the limits entered for that date are used.
- Other reading: the date of the decision fixes the limit, and the limits entered for that date are used.
- The contributor's grounds, as theirs: the words have no transitional provision that keeps the rule of the decision date for suits already filed, and the Council of State has applied the filing-date rule.
  They name five decisions: the 10th Chamber (E. 2025/1552, K. 2025/3526, 8 September 2025: a claim of 28,000 TL filed in 2023, the limit of 2023 being 20,000 TL and that of 2024 31,000 TL, the regional court's refusal to examine the appeal under the limit of 2024 reversed), the 9th, 4th and 8th Chambers, and the 3rd Chamber (E. 2025/3113, K. 2026/561, 11 February 2026: a suit filed in 2023, with the former Art. 46(1)(c) band of that year read as over 171,000 TL and up to 581,000 TL).
  Their comment on pull request #179 adds the General Assembly of Tax Litigation Chambers (VDDK), E. 2025/24, K. 2026/4 (18 February 2026), which they say applied the filing-date reading to suits filed before 4 June 2025, including a regional court decision dated 14 May 2025 (Q8); we have not read it.
  As background they also give two Constitutional Court decisions, E. 2023/81, K. 2023/184 and E. 2025/39, K. 2025/35, and say what each shows: the first annulled the earlier rules because they did not say which date fixes the limit, and the second annulled the decision-date rule, and explains why raising a threshold while the value of a claim stays the same can restrict access to appellate review out of proportion.
  We have not read any of them: the two Constitutional Court decisions are Official Gazette PDFs, which we did not open, and the pages of the case-law site that we fetched showed only the title of the site ("What we read, and what we did not, for the comment on pull request #171" lists the same pages).
- Which suits: a suit filed before 4 June 2025 and decided on or after that day; and, as the contributor puts it, a suit decided before it where the question of appealability had not yet been closed on 4 June 2025, because the 10th Chamber decided a case in which the regional court had ruled while the decision-date rule was in force, and the 8th Chamber a cassation file of 2022; the decision-date limit holds only where that question had already been closed, and concluded proceedings are not reopened.
  The seat asks for it as an input (`appealability not yet closed before 4 June 2025`), read only for a decision given before 4 June 2025; it is required, and the existing test cases take FALSE, so the earlier answers keep their meaning (Q12).
- Where it differs: only for such a suit, and only when the two readings give different answers; where both give the same answer, it is given once. Example: a dispute of 40,000 TL filed on 1 December 2024 (the base figure of 31,000 TL fits that date) and decided on 4 June 2025, with 44,000 TL entered for the day of the decision, is open to istinaf on the reading applied and final on the other.
  The contributor's example: a claim of 28,000 TL filed in 2023, with 20,000 TL entered for 2023, decided on 1 September 2024 (an illustrative date: the judgment anonymises dates), the question not yet closed: open on the reading applied (28,000 is over 20,000), final on the other (28,000 is not over the base figure of 31,000, which fits that decision); a test of `tr-2577-tests-limit-date.l4` has it.
- The answer is `answer depends on whether Additional Art. 1(2), as Law No. 7550 Art. 7 wrote it, applies to a suit filed before 4 June 2025 whose appealability was still open on that day` (`cassation: answer depends on ...` for cassation), with `reading applied` and `other reading` in words and the answer on each; the seat asks for the limits of both dates. Where the two answers are the same, it is given plain.
- Where the judgment is final on both readings and the two limits differ, the answer is `first-instance judgment is final on both readings`, which gives the limit of the date the suit was filed and the limit of the date of the decision; this is one answer and does not say that the result depends (decided by Claude 2026-12-22, pending Meng's review: the form of that answer). The cassation answers carry no limit, so equal answers on the two readings are given once.

### F6: a money dispute at or below the former Art. 46(1)(c) limit, accepted by the regional court from 26 June 2025 (Art. 45(6), first sentence, annulled)

- Words: the first sentence of Art. 45(6) is annulled "as to the case of an istinaf application accepted in part or in full" from 26 June 2025; the footnote and the amendment table give no conditions for cassation after it ("The annulment of the first sentence of Art. 45(6)").
- The contributor's comment on pull request #171 reports a decision of the 4th Chamber of the Council of State (E. 2025/4237, K. 2025/5336, 16 October 2025), given by majority, that the annulment opens cassation for disputes without a specific monetary amount but leaves Art. 46(1)(b) and (c) in force for disputes with one, and that it refused to examine a cassation request concerning 90,000 TL although the regional court had accepted the istinaf application; one member of that chamber would have disregarded the monetary limit of Art. 46(1)(c) because of the annulment.
  We have not read that decision, or any other that the contributor cites: the page of it that we fetched showed only the title of the case-law site.
- Default reading (the contributor's account of the majority of that chamber): the annulment does not displace the monetary limits of Art. 46, so a decision in a dispute with a money value at or below the former Art. 46(1)(c) limit stays final.
- Other reading (a division between chambers, as the contributor reports it): the annulment opens cassation whatever the value.
  The contributor's comment on pull request #179 says that this is a division between chambers and not a single member's view: the 10th Chamber (E. 2024/6638, K. 2025/3412, 1 July 2025) and the 12th Chamber (E. 2025/2120, K. 2025/4388, 15 October 2025), both unanimously, opened cassation in disputes of TRY 20,000 and TRY 12,014.75.
  We have not read either decision.
- Marked less settled: the first reading rests on a majority decision of one chamber and the other on decisions of two other chambers, none of which we have read; the contributor asked for the marker, and in their comment on pull request #179 asked to keep both readings and the marker.
- Where it differs: for a decision given from 26 June 2025 to 30 July 2026 (and, on the earlier-text reading of F2, on 31 July 2026) that accepts the istinaf application, in a dispute with a money value at or below the former Art. 46(1)(c) limit that the caller entered; the answer is `answer depends on whether the annulment of the first sentence of Art. 45(6) displaces the monetary limits of Art. 46`, with `reading applied` (final) and `other reading` (open) in words.
  Where the value is 0, a removal and redecision gets `cassation open after the annulment of the first sentence of Art. 45(6)` (a dispute with no money value) and any other acceptance gets the earlier answer, that it depends on whether cassation lies after the annulment.
  Where no former Art. 46(1)(c) limit was entered and the value is above 0, an acceptance that does not decide the case again gets that earlier answer, because the question of whether the value is at or below a limit cannot be put, and a removal and redecision decided from 2 August 2024 under the earlier text gets `cassation: monetary limit needed`, which is asked for before the annulment is considered; a cassation limit that was not entered gets `monetary limit needed` for any acceptance in a money dispute.
  These are what the rules return, as `tr-2577-tests-annulment.l4` asserts for a value of 0, for a former limit of 0 and for a value of 500,000 TL with no limit entered.
- Decided by Claude 2026-12-23, pending Meng's review: that the encoding follows the contributor's view, since no reading of ours is available, and that each of its texts says that the view is theirs and that we have not read what it rests on.

## Assumptions that are not forks

An assumption is a choice for which no second reading was found in the deposited text; it is listed so that a reader can check it.
Decided by Claude 2026-12-22, pending Meng's review.

### A1: when the suit period counts after a non-final reply and the four-month cap (Art. 10(2), sentences 3-5)

- Words: while a non-final reply is awaited "dava açma süresi işlemez" (the suit period does not run), and the wait "başvuru tarihinden itibaren dört ayı geçemez" (cannot pass four months from the application).
- Reading applied: the suit period counts from the end of the four months (the same day of the month, four months after the application; six months before 14 July 2021), so the answer gives days left or days late from that day. The contributor's encoding answered only "filing period runs", for every day after the cap, which did not say when the period ended; the answer's name now says what is counted.
- Other reading: none was found in the deposited text; the text does not say from when the period counts if the cap is passed, and the deposit has no case law. If a Turkish lawyer reads the period as running from some other day (for example, from the non-final reply), the answer after the cap would change.
- The same counting, from the end of the thirty days, is applied to the plain silence and gives the answers of F1.
- Not checked: how `add months` treats an application on a day that does not exist four months later (the thirty-first, for example); it is the library's rule and no test here uses such a date.

### A2: the days since the refusal of an Article 11 petition that was not answered (Art. 11(2), (3))

- Words: "Otuz gün içinde bir cevap verilmezse istek reddedilmiş sayılır" (11(2)) and "İsteğin reddedilmesi veya reddedilmiş sayılması halinde dava açma süresi yeniden işlemeye başlar ve başvurma tarihine kadar geçmiş süre de hesaba katılır" (11(3)): the period starts again when the request is refused or deemed refused, and the days up to the petition count.
- Reading applied: for a petition that was not expressly refused, the days since the refusal are the days waited beyond the silence window (thirty days, or sixty for a petition before 14 July 2021); a caller who enters fewer is answered as if the larger number had been entered, and a caller who enters more is answered `invalid chronology`, so the number entered changes no count. A claimant who petitioned on day 10 of a 60-day period and heard nothing for 100 days had 50 days of the period left at the petition and has been refused for 70 days (100 days less the 30-day window), so is 20 days too late, whatever number up to 70 was entered as "days after rejection"; 71 or more is an invalid chronology. The contributor's encoding used only the number entered; with 0 entered it told the same claimant that 50 days were left.
- The days since the refusal cannot be more than the days waited beyond the window: a petition waited for 31 days with a 30-day window has been refused for one day at most. More is answered `invalid chronology` (see "Corrected after the contributor's second comment"), and the days since the refusal are not read where less than the window has been waited.
- Other reading: none was found for a petition that was not expressly refused. An express refusal that comes after the window is fork F4; one inside it uses the number entered.

## Which date fixes the monetary limit (Art. 45(1), Art. 46(1), (2); Additional Art. 1(2))

Decided by Claude 2026-12-22, pending Meng's review: that a suit filed on or after 4 June 2025 takes the limit of the date it was filed, so that is not a fork; that a decision given before 4 June 2025 takes the limit of the date of the decision (assumed, not ruled: the deposited Law No. 7524 Art. 54 words are the ground for this regime); and that a suit filed before 4 June 2025 and decided on or after it is fork F5.
Changed on 2026-12-23 after the contributor's comment on pull request #159 (decided by Claude 2026-12-23, pending Meng's review, that the encoding follows it): F5 has a default, the filing-date reading, with the decision-date reading as the other reading; a decision given before 4 June 2025 keeps the limit of the date of the decision only where the question of appealability had been closed by then, and is otherwise answered as F5 is (a new input, required; the existing test cases take FALSE); and a limit entered for a date before 2 August 2024 is used.
- Words, Law No. 7524 (deposited): Additional Art. 1(1), as deposited in Law No. 7524 Art. 54 (line 27): the limits "her yıl ... takvim yılı başından geçerli olmak üzere" (every year, from the start of the calendar year) rise by the revaluation rate, and parts of a limit not over a thousand lira are ignored. Additional Art. 1(2), same place (line 28): for the hearing of Art. 17 the date the suit was filed ("davanın açıldığı"); for istinaf and cassation "ilk derece mahkemesi veya bölge idare mahkemesince nihai kararın verildiği tarihteki parasal sınır esas alınır" (the limit on the day the first-instance or the regional court gave the final decision); and a later rise is not applied to a case looked at again after the regional court's removal or the Council of State's reversal.
- Words, Law No. 7550 (not deposited; "Law used but not deposited"): Art. 7 replaced paragraph 2 from 4 June 2025, so that the limit as at the date the suit was filed is the basis for the hearing and for istinaf and cassation. Art. 21 brought it into force on publication, and there is no transitional article.
- Change date: 4 June 2025, taken from Art. 21 of Law No. 7550.
- What the encoding does: the seat asks for the date of the decision, the date the suit was filed, and the limits for each date. The two dates, and for a decision given before 4 June 2025 the input for appealability, select the regime (a decision given before 4 June 2025 whose appealability was closed is in the first; otherwise the date the suit was filed decides between the second and the third), and the date that fixes the limit follows from it:

| Case | Date that fixes the limit | Answer |
|---|---|---|
| Decision given before 4 June 2025, with the question of appealability closed by then (assumed, not ruled) | The date of the decision (Law No. 7524 Art. 54) | The answer on the limits entered for the date of the decision |
| Suit filed on or after 4 June 2025 | The date the suit was filed (Law No. 7550 Art. 7) | The answer on the limits entered for the date the suit was filed |
| Suit filed before 4 June 2025 and decided on or after it, or decided before it with the question of appealability not yet closed (the contributor's comment on pull request #159) | Not settled by the words (F5); the date the suit was filed on the reading applied | Both answers, each with the limits of its own date, the filing-date answer first; plain where the two are the same, and one answer with both limits where the judgment is final on both |
| Suit filed after the date of the decision | None | `invalid chronology: the suit cannot have been filed after the decision` (`cassation: invalid chronology: ...`) |

- The limits are inputs, and the limits of the other date can be left at 0 where they are not used. A limit that is entered is used for any date, including a date before 2 August 2024 (decided by Claude 2026-12-23, pending Meng's review, on the contributor's comment on pull request #159, which asks for it; the text of Arts. 45 and 46 before Law No. 7524 is not deposited, so the encoding takes the structure of the later text for such a date, and the answer says that the figure is the one the caller entered and that the text then in force is not deposited, so it cannot be checked against the Law (decided by Claude 2026-12-23, pending Meng's review, in the entry on the wording of those answers)).
  A limit of 0 is replaced by the base figure of Law No. 7524 only for a date from 2 August to 31 December 2024; for any later date the answer is `monetary limit needed` (istinaf) or `cassation: monetary limit needed`, carrying the date that fixes the limit; for a date before 2 August 2024 the answer is `not covered` (`cassation: not covered`) only where no limit was entered (for cassation, no cassation limit; the later arms still ask for any other limit that the case needs, and say that a limit is needed).
- A limit in the set that is not used is not read: a negative figure there does not make the answer invalid, where main refused a negative limit for the date of the decision (assumed, not ruled: decided by Claude 2026-12-22, pending Meng's review; one test).
- No figure for 2025 or 2026 is in a rule. The tests in `tr-2577-tests-limit-date.l4` use the figures that the contributor gives in the comment as the official limits for 2025 and 2026; they have not been checked against an official source. Any other figure in that file, entered for a date it does not belong to or made up (for example 30,000 or 50,000), is an illustrative input of the test, and the other tests label their figures as inputs.
- A figure is demanded only where the answer rests on a comparison with money: not for the urgent procedure, a subject listed in Art. 46(1), a Council of State chamber decision, a case closed by 46(2)(a)-(d) or (f), or a dispute with no money value (F3).
- Not encoded: the hearing of Art. 17 (the limit of the date of the suit; Art. 17 is not deposited) and the last sentence of paragraph 2 as Law No. 7524 Art. 54 wrote it (a case looked at again after removal or reversal keeps the limit of the earlier decision; whether Law No. 7550 kept it is not known to this encoding; the contributor's comment on pull request #159 says that Law No. 7550 removed it, and no answer depends on it; the caller enters the dates and limits of the decision whose limit applies).
- Hold: Law No. 7550 is not deposited, and the deposit does not hold the consolidated text of Additional Art. 1 as Law No. 7550 changed it (the deposit is the consolidated articles in scope, retrieved 2026-12-20, and Additional Art. 1 is not among them). Whether Additional Art. 1(2) has been changed again since 4 June 2025 is not known to this encoding. A date after 31 December 2024 is answered `monetary limit needed` unless the caller enters the limit.
- Before this change the encoding told people that the date of the decision fixes the limit; since Law No. 7550 Art. 7 (in force 4 June 2025) that is wrong for a suit filed on or after that date ("Changes made on review", items 10 and 18).

## The annulment of the first sentence of Art. 45(6)

Source: footnote [33] on Art. 45(6) and the amendment table of the official consolidated text of Law No. 2577, https://www.mevzuat.gov.tr/mevzuatmetin/1.5.2577.htm (Mevzuat Bilgi Sistemi), read on 2026-12-22 at about 14:41Z by a checker who did not write the encoding; the page's `Last-Modified` header was 31 July 2026.
Neither is in the deposit, and they are cited here from that reading, as Law No. 7550 is.
The footnote reads, in full:

> Anayasa Mahkemesinin 27/3/2025 tarihli ve E.: 2024/189; K.: 2025/83 sayılı Kararı ile bu fıkranın birinci cümlesi "istinaf başvurusunun kısmen veya tümden kabulü hali" yönünden iptal edilmiştir.

Its mark [33] stands at the end of paragraph 6, after the second sentence (the one Law No. 7035 added); the footnote's own words say that the annulment is of "this paragraph's first sentence" ("bu fıkranın birinci cümlesi").
In English: the Constitutional Court's decision of 27/3/2025, E. 2024/189, K. 2025/83, annulled the first sentence of this paragraph "as to the case of an istinaf application accepted in part or in full".
The amendment table has the row "Anayasa Mahkemesinin 27/3/2025 tarihli ve E.: 2024/189; K.: 2025/83 sayılı Kararı | 45 | 26/6/2025" (the decision, the article, the date it took effect), and the next row, "7589 | 45, 46 | 31/7/2026"; the table names no paragraph.
The Constitutional Court's decision itself has not been read, and a reading will be made when a source for it is available.
The deposit has paragraph 6 without the footnote mark; its first sentence reads as the page prints it (lines 137-138 of `tr-2577-tr.txt`) and makes final a regional court decision that Art. 46 does not open to cassation.
Law No. 7589 Art. 5 changed paragraphs 3 and 5 of Art. 45 and not paragraph 6 (`tr-2577-historical-tr.txt` line 44); the page does not print how paragraphs 5 and 6 read before 31 July 2026.
The table row `7589 | 45, 46 | 31/7/2026` gives 31/7/2026 for Law No. 7589; the deposit gives the same day (Law No. 7589 was published on 31/7/2026, `tr-2577-historical-tr.txt` line 43, and its Art. 26(1)(c), from line 80, brings its articles other than Arts. 3, 11, 12 and 22, Arts. 5 and 6 among them, into force on publication), and Temp. Art. 1(3) of Law No. 7589 (deposited, `tr-2577-historical-tr.txt` line 71) applies the changes to Art. 46 to regional court decisions given after that day.
Neither the footnote nor the table says whether, or on what conditions, cassation lies against a decision that the annulled sentence no longer makes final.
The contributor cites decisions of the Council of State, the first of them of 22 April 2026, as having applied the annulment directly; we have not read them, and what the annulment opens, in the table below, rests on the contributor's account of them.

What the encoding does.
The rows marked (contributor) rest on the contributor's comment on pull request #171 of 2026-12-22, and the row on a decision given before 26 June 2025 and still not final on that day on their comment on pull request #179, which the encoding follows (decided by Claude 2026-12-23, pending Meng's review); the other rows were decided by Claude 2026-12-22, pending Meng's review.

| Regional court decision | Cassation answer |
|---|---|
| Given before 26 June 2025, with the input `regional court decision not yet final on 26 June 2025` FALSE, or not accepting the istinaf application | As before: final on the deposited sentence unless Art. 46 opens it |
| Given before 26 June 2025, accepting the istinaf application, with the input `regional court decision not yet final on 26 June 2025` TRUE | The answers of the rows below for a decision given from 26 June 2025 to 30 July 2026, the same answers with the same words (Art. 46's own grounds and a removal with the file sent back are read before them, as for a decision given from that day) (contributor, in their comment on pull request #179; we have not read the three decisions of the Council of State they cite) |
| Removes the judgment and sends the file back (Art. 45(5)), on any date | `cassation barred (BIM decision is final)`, with a reason that names Art. 45(5); read before Art. 46 and before any limit is asked for ("A removal with the file sent back (Art. 45(5))") (contributor) |
| Given from 26 June 2025 to 30 July 2026, removes the judgment and decides again, in a dispute with no money value | `cassation open after the annulment of the first sentence of Art. 45(6)`, with a text that says that it rests on the contributor's view, that the open cassation is limited to the accepted part in a mixed decision, that the sources we have read give no period after the annulment, and that the period Art. 46(1) gives, thirty days from service, is the one to look to though it is not settled that it applies (contributor) |
| The same, in a dispute with a money value at or below the former Art. 46(1)(c) limit entered (any acceptance, not only a removal and redecision) | `answer depends on whether the annulment of the first sentence of Art. 45(6) displaces the monetary limits of Art. 46`: final on the reading applied, open on the other, marked less settled (F6) (contributor) |
| The same, a removal and redecision in a dispute with a value over that limit | Open under the former Art. 46(1)(c), as before the annulment |
| The same, any other acceptance: the application accepted and the case neither decided again nor sent back on a ground that Art. 45(5) lists (a remand on another ground is one), in a dispute with no money value, or in a money dispute with no former limit entered (a removal and redecision with no former limit entered is answered that a limit is needed) | `answer depends on whether cassation lies after the annulment of the first sentence of Art. 45(6)`, with a text that says what it depends on |
| Given on 31 July 2026 | The two readings of fork F2: the new Art. 46(2) on one (it opens cassation for a decision that removes the judgment and decides again; for one that only accepts the appeal it opens none, so on that reading the answer is that the decision is final), and on the other the earlier Art. 46 with the annulment in effect, which is the answer in the rows above; a removal with the file sent back is final on both |
| Given from 1 August 2026 | The new Art. 46(2) governs; the annulment is not applied; a removal with the file sent back is final under the deposited Art. 45(5) |
| Does not accept the istinaf application | As before |

- Inputs: the seat has the input `istinaf accepted in whole or in part`, after `BIM removal and redecision`, named after the footnote's "kısmen veya tümden kabulü hali" (the case of acceptance in part or in full); its description asks a plain question about the regional court's decision that the user holds, whether it accepts the appeal against the first-instance judgment in part or in full, and says TRUE if the court removes the judgment and decides again, TRUE if it removes the judgment and sends the file back, TRUE if it accepts the appeal in some other way, and FALSE if it dismisses the appeal; the description names no law, and the law is here; a removal and redecision counts as an acceptance even where it is FALSE, because Art. 45(4) has the court remove the first-instance judgment "kabulü ile" (with the acceptance of the istinaf application), and so that no pair of inputs can contradict itself and silently give the older answer.
  The input `BIM removal and file sent back on a ground of Art. 45(5)` (the 34th of 38) follows it, and says that the answer to it settles the case when TRUE.
- The input `regional court decision not yet final on 26 June 2025` (the 22nd of 38, after `appealability not yet closed before 4 June 2025`; the field `the regional court decision had not yet become final on 26 June 2025` of `Appeal check facts`) is required, not optional: every case enters it, and the test cases written before it enter FALSE.
  It is read only for a decision given before 26 June 2025 that accepts the istinaf application (a removal and redecision is one), under the earlier Art. 46, and not for a decision given on or after that day; if it is TRUE, that decision is answered as one given on or after 26 June 2025 is.
  The only change in the rules is the condition of the annulment arm on the date of the decision (`Article 46: cassation answer for one reading of the commencement day`); the answers are the existing ones, and the texts of two of them, which said that the decision was given on or after 26 June 2025, say that it was given on or after that day or, on the caller's statement, before it.
- The date that decides is the date of the decision, except for an earlier decision that the caller says was still not final on 26 June 2025: the table gives the date the change took effect and, as we read it, says nothing about a decision given earlier and not yet final, and it is the contributor's view, in their comment on pull request #179, that the annulment reaches such a decision.
  A decision given before 26 June 2025 that the caller does not say was still not final on that day is answered as before.
  What makes a decision not yet final on that day is the caller's to say (Q13).
- The answers carry no number of days: the footnote gives no period for cassation after the annulment, and the sources we have read give none.
  The two that say cassation is open point to the thirty days of Art. 46(1) as the period to look to, as the contributor's comment on pull request #179 says is helpful, and say that whether it applies after the annulment is not settled (Q11).
- The arm comes after every arm that opens cassation (Art. 46(1), the former Art. 46(1)(c), Art. 20/A(2)(g)) or asks for a limit, because those answers do not rest on the annulled sentence; so a value of 270,001 TL after removal and redecision is still answered under the former Art. 46(1)(c), and 270,000 TL, with the former limit entered, is answered on the two readings of F6.
- A mixed decision (the application accepted in part, rejected in part) is open as to the accepted part only on the contributor's account of the Council of State's general assembly (below).
  The question does not ask which part the user means to appeal, so the answer says that cassation is limited to the accepted part and does not divide the decision (Q10).
- After the window: a decision given on or after 1 August 2026 that accepts the application without removal and redecision is answered as before (final); that is the edge of what is encoded, and not a statement of what the law says after that date, which the table, as we read it, does not end.
- 31 July 2026 on the earlier-text reading gives the answers above where it gave `cassation barred`; the 400,000 TL decision of 31 July 2026 with the limits of the decision date (a removal and redecision, in `tr-2577-tests-limit-date.l4`) has, on that reading, the answer of F6 (400,000 TL is not over the former limit of 486,000 TL).
- Not encoded: the conditions of cassation after the annulment beyond the three cases above, the reasoning of the decisions, the period for cassation after the annulment, and any later decision of the Constitutional Court or the Council of State on it.
- The tests are in `tr-2577-tests-annulment.l4` (93 assertions, from 63 at the start of the second part of the follow-up of 2026-12-23: both sides of 26 June 2025 and of 31 July 2026; a removal with the file sent back on every date, in a dispute of high value, an enumerated subject, with no limit entered, in the urgent procedure and with negative days; the three cases of the contributor's account at their edges; a decision given before 26 June 2025 and still not final on that day, with no money value, at the former Art. 46(1)(c) limit and on either side of it, with no limit entered, and through the seat; and a remand on a ground that Art. 45(5) does not list, on 1 April 2026, 25 June 2025 and 1 April 2025).

## A removal with the file sent back (Art. 45(5))

The contributor's comment on pull request #171 (2026-12-22) says that a removal with the file sent back stays final in every period: the Constitutional Court's decision annulled only the first sentence of Art. 45(6), and Art. 45(5), in the wording before Law No. 7589, had its own finality rule.
They quote the last sentence of that wording from the judgment: "Bölge idare mahkemesinin bu fıkra uyarınca verilen kararları kesindir."
They also say that paragraphs 18 and 19 of the judgment treat it as a rule apart from the provision under review.
The judgment, E. 2024/189, K. 2025/83, is a PDF that we did not open; all of this is the contributor's account, and their comment on pull request #179 adds that paragraph 19 of the judgment reproduces the former Art. 45(5) in full and confirms the sentence they quoted.
What we have read is the deposited Art. 45(5) (lines 131-132, from Law No. 7589 Art. 5, in force from 31 July 2026), which has the regional court remove the judgment and send the file back "kesin olarak" (finally):

> hallerinde, istinaf başvurusunun kabulü ile ilk derece mahkemesi kararının kaldırılmasına ve dosyanın kararı veren mahkemeye gönderilmesine kesin olarak karar verir.

So a remand on a listed ground is final in the words we have for a decision given from 31 July 2026, and for an earlier decision on the contributor's account of the earlier wording (Q9).
The paragraph lists seven grounds, (a) to (g), and its last sentence says that no remand can be ordered outside them: "Bu fıkrada sayılan haller dışında kararın kaldırılarak dosyanın kararı veren mahkemeye gönderilmesine karar verilemez."
The contributor's comment on pull request #179 (2026-12-23) says that finality attaches only to a remand ordered on a ground that Art. 45(5) lists, and that a remand on any other ground stays open to cassation.
They cite two decisions of the Council of State, the 12th Chamber (E. 2025/1048, K. 2025/3837) and the 2nd Chamber (E. 2025/3913, K. 2025/3976), which we have not read.
They say that the wording before Law No. 7589 listed three grounds (preliminary examination rulings, lack of jurisdiction or venue, a recused or disqualified judge) and named "ilgili mahkemeye" (the relevant court) as the court the file goes to, where the deposited wording names "kararı veren mahkemeye" (the court that gave the judgment), so the input should not restrict the court for earlier decisions.
The contributor asked for it to be an explicit input, read before the general grounds of Art. 46, because the input for the acceptance of the application does not tell a remand from another acceptance, and a remand of high value or of an enumerated subject would otherwise be answered as open.

What the encoding does (decided by Claude 2026-12-23, pending Meng's review, that it follows the contributor's account for the earlier decisions):

- The seat has the input `BIM removal and file sent back on a ground of Art. 45(5)`; `Appeal check facts` has the field `the regional court removed the first-instance judgment and sent the file back on a ground listed in Art. 45(5)`.
  It is TRUE for a regional court decision that removes the first-instance judgment and sends the file back on a ground that Art. 45(5) lists, whichever court the file is sent to, and FALSE for any other decision: a remand on another ground (which takes TRUE on the input for the acceptance of the application and is answered like any other acceptance) and a Council of State chamber's own decision.
  The input is the caller's statement; the encoding does not check the ground, and its description lists the seven grounds as deposited, in our English, and the three that the contributor says the earlier wording listed.
- The Council of State arm of `Article 46: check Council of State cassation (temyiz)` reads it after the check for negative numbers and for the urgent procedure and before the arms that ask for a limit or open cassation; if it is TRUE the answer is `cassation barred (BIM decision is final)` with a reason that names Art. 45(5).
  The urgent procedure keeps its direct cassation (Art. 20/A(2)(g)), which does not depend on a regional court decision.
- It is read on every date, so the answer is the same before and after 26 June 2025 and 31 July 2026, and on both readings of F2.
  Reading it on every date is the contributor's account; before 31 July 2026 it is not supported by a text we have read (Q9), and if the earlier wording did not make a remand final the change is one condition in one arm.
- If it is TRUE together with the input for a removal and redecision, which cannot both be, the remand is read first and the answer is barred.
- A remand on another ground, with the input FALSE and the acceptance TRUE, goes to the arms that any acceptance takes: for a decision of 1 April 2026 `depends` with no money value, both readings of F6 for 100,000 TL against the limits entered for 2026, and the open answers of Art. 46(1) for an enumerated subject or a value over the cassation limit; for one of 25 June 2025 that was final on 26 June 2025, `cassation barred (BIM decision is final)`, and `depends` if it was not.
  From 31 July 2026 the last sentence of the deposited paragraph does not allow such a remand, so the case arises for the earlier decisions on the contributor's account, or where a court ordered one against that sentence; no test enters a remand on another ground for a decision given from 31 July 2026.
- The reason names both texts, and says that for a decision before 31 July 2026 the earlier wording is the contributor's account and the judgment has not been read by us.

## What we read, and what we did not, for the comment on pull request #171

Read in full on 2026-12-23: the deposited Art. 45(5), (6) and 46 (lines 119-142 and 144-202 of `tr-2577-tr.txt`); the Official Gazette pages of Law No. 7589 (31 July 2026) and Law No. 7550 (4 June 2025), whose text was compared with the deposit as described under "Law used but not deposited".
Not read at all, and so cited only as the contributor's account: the Constitutional Court's judgment E. 2024/189, K. 2025/83 and the Council of State general assembly's decision E. 2025/27, K. 2026/7, which are PDFs and were not opened; the 8th Chamber's decision E. 2026/835, K. 2026/1274 (3 March 2026), the 4th Chamber's decision E. 2025/4237, K. 2025/5336 (16 October 2025), and the other decisions on the case-law site of the Ministry of Justice that the contributor's comments cite, whose pages returned only the title of the site and no text.
Nothing in the encoding is quoted from any of these except the one sentence of the earlier Art. 45(5) above, which is the contributor's quotation.

## Open questions

- Q1. A claimant who receives a non-final reply and treats it as a refusal ("isteminin reddi sayarak dava açabileceği gibi") and sues at once: the text does not say whether the suit period counts from the reply or from the end of the thirty days. The encoding gives `non-final reply received: claimant may sue now or wait up to statutory cap` and no number of days.
- Q2. Art. 10(2), sentence 6 names two cases for the sixty days from a late reply: no suit was filed, or the suit was dismissed as out of time. The encoding's flag is `prior merits judgment already entered`. A suit dismissed on another ground is neither case in the text and is not one the flag describes.
- Q3. Art. 20/A(2)(a) sets the urgent procedure's period at thirty days; the encoding lets it override a period that a special law sets. The text of Art. 7(1) gives way to a special law; whether Art. 20/A(2)(a) does is not settled by the deposit.
- Q4. Both an Article 10 application and an Article 11 petition: the order of events is not encoded, so the answer is `no filing verdict` with its reason, and not a number of days.
- Q5. No Constitutional Court decision is deposited for Art. 45 or 46. The annulment of the first sentence of Art. 45(6) is encoded from the footnote and table of the official consolidated text, as a checker read them on 2026-12-22 (they are not in the deposit; "The annulment of the first sentence of Art. 45(6)"), and, for what it opens, from the contributor's account of Council of State decisions that we have not read (F6, "A removal with the file sent back (Art. 45(5))"); no decision was read, and whether any other text has been cancelled or its application stayed is not known to this encoding.
- Q6. Additional Art. 1 is deposited only as Law No. 7524 Art. 54 wrote it; Law No. 7550 Art. 7, which replaced paragraph 2 from 4 June 2025, and the text in force today are not deposited, and whether anything has changed it since is not known (see "Which date fixes the monetary limit").
  The contributor's comment on pull request #179 answers the question we asked: they know of no later amendment to Additional Art. 1(2).
  It stays listed because that is the contributor's knowledge and we have not checked it: Law No. 7550 and the text in force are not deposited.
  The contributor's comment on pull request #159 says that Law No. 7550 removed the former last sentence of paragraph 2; the page of Law No. 7550 gives the new paragraph as one sentence, which does not include it, and no answer depends on it.
- Q7. Which article of Law No. 7589 holds its Temp. Art. 1, and so when Temp. Art. 1(3) came into force (see F2).
- Q8. Whether Additional Art. 1(2), as Law No. 7550 Art. 7 wrote it, reaches a suit filed before 4 June 2025 that was not yet closed on that day (see F5).
  The contributor answers it in their comment on pull request #159: it does, and the filing-date reading is the reading applied, with the other reading beside it.
  It stays listed because we have not read the decisions they cite.
  Their comment on pull request #179 adds stronger authority for the filing-date reading: the General Assembly of Tax Litigation Chambers (VDDK), E. 2025/24, K. 2026/4 (18 February 2026), which they say applied it to suits filed before 4 June 2025, including a regional court decision dated 14 May 2025; we have not read it either.
- Q12. For a decision given before 4 June 2025, what closes the question of appealability?
  Their comment on pull request #159 says the filing-date rule holds where the question was "not yet closed" and that concluded proceedings are not reopened, and nothing we have read says when such a question is closed.
  The encoding leaves it to the caller, through the input `appealability not yet closed before 4 June 2025`, and does not define it.
  The contributor's comment on pull request #179 answers it: keeping it a caller input is sound; on their reading of two decisions that we have not read (the 10th Chamber, E. 2025/1552, K. 2025/3526, and the 3rd Chamber, E. 2025/3113, K. 2026/561), the test is whether the question of appealability was still open on 4 June 2025, that is, an appeal was pending or could still be filed in time, including a challenge to an earlier refusal of appeal; once the judgment had become final, the proceeding stays closed.
  The input's description gives that reading as theirs; the encoding still does not define the entry.
- Q9. What Art. 45(5) said before Law No. 7589 Art. 5 replaced it, and whether it made a removal with the file sent back final.
  The contributor quotes the earlier wording from the Constitutional Court's judgment, and the encoding follows that account for decisions from 26 June 2025 to 30 July 2026; the deposit has only the new wording, and we have not read the judgment ("A removal with the file sent back (Art. 45(5))").
  The contributor's comment on pull request #179 says that paragraph 19 of the judgment (E. 2024/189, K. 2025/83) reproduces the former Art. 45(5) in full and confirms the sentence they quoted; we have not read the judgment, so this is still their account, and the earlier wording is not deposited.
- Q10. A mixed decision (the istinaf application accepted in part and rejected in part): the contributor's account of the Council of State's general assembly (E. 2025/27, K. 2026/7, not read by us) is that it is final as to the rejected part and open to cassation as to the accepted part.
  The seat does not ask which part the user means to appeal, so the answers say that cassation is limited to the accepted part and do not divide the decision.
- Q11. For how long cassation lies after the annulment: the footnote, the table and the contributor's account give no period, and the answers that say cassation is open carry no number of days.
  Whether the general thirty days of Art. 46 apply, and from which day, is not settled by anything we have read.
  The contributor's comment on pull request #179 answers a question we asked: pointing users to the 30-day period of Art. 46(1) on an "open" answer is helpful, so that it does not read as open indefinitely.
  The two answers that say cassation is open (`what the answer rests on for a dispute with no money value` and `what the answer rests on for the other reading of a money dispute`) now say that the period Art. 46(1) gives is thirty days from the service of the decision and is the one to look to, and that whether it applies after the annulment is not settled; they still give no number of days, and the question stays open.
- Q13. A question to the contributor (asked 2026-12-23, on their comment on pull request #179): what makes a regional court decision still not final on 26 June 2025, for the input `regional court decision not yet final on 26 June 2025`?
  The comment says that the annulment reaches decisions that had not become final by that day, and cites three decisions of the Council of State that we have not read; nothing we have read says when such a decision is final.
  The encoding leaves it to the caller, as it does for the input for 4 June 2025 (Q12), and does not define it.
  The two inputs are separate and neither reads the other; whether the contributor means them as one question for a decision given before 4 June 2025 is open.

## Seat

`tr-2577-seat.l4` (a citizen or taxpayer challenging an administrative act or court decision).
It asks, among others, whether an Article 10 application was made and when, whether a final reply was given within the thirty days, whether an Article 11 petition was made and when, and the date of the decision and the date the suit was filed, which between them fix the monetary limits (the date of the decision for a decision given before 4 June 2025, the date the suit was filed for a suit filed on or after it, and both readings for a suit filed before it that was not yet closed on that day), whether the question of appealability had not yet been closed before 4 June 2025, whether the regional court's decision had still not become final on 26 June 2025 (read for a decision given before that day that accepts the appeal, see "The annulment of the first sentence of Art. 45(6)"), and the limits for both dates, and whether the regional court's decision accepts the appeal against the first-instance judgment, in part or in full (a plain question about the decision in the user's hands, in which a decision that removes the judgment and decides again, or removes it and sends the file back, is one; read for the annulment of the first sentence of Art. 45(6), see "The annulment of the first sentence of Art. 45(6)"), and whether the court removed the judgment and sent the file back (Art. 45(5)), which settles the answer on cassation ("A removal with the file sent back (Art. 45(5))").
`first-instance filing` is the one answer on whether the suit is in time; `article 10 silence` and `article 11 tolling` give the detail.

## Changes made on review (2026-12-22)

The contributor's original notes (commit `7ffc95a2a`, line 37) said that the filing year's figures could be supplied: "Callers may supply the filing-year revalued istinaf, former Art. 46(1)(c), and temyiz thresholds"; its seat described the figures only as "Applicable annually revalued", and its code had no filing date.
Our review of 2026-12-22 changed that to the date of the decision (item 10, commit `c1aaafad2`), on the text deposited from Law No. 7524 and without the 2025 amendment.
The contributor pointed out Law No. 7550.
This is corrected here (item 18).

Each commit sits on top of the contributor's own commit `7ffc95a2a`, which is unchanged.
The tests of each commit were run before its change on main 1.7.119; the counts of new tests that failed and passed then are given with each.
Every subject below begins `tr/administrative-procedure-2577-1982: `.

1. `after the silence window, count the suit period from its end (Article 10(2))`.
   Old: after the thirty days (or sixty), and after a non-final reply with the cap over, the answer was "filing period runs" for ever (day 400 as on day 31); a late reply whose sixty days had passed said only that the window had expired.
   New: days left or days late counted from the end of the silence window or of the cap (assumption A1), and from the service of a late reply.
   26 new tests: 23 failed, 3 passed.
   Contributor's test changed: the one at line 22 of `tr-2577-tests.l4` (non-final reply, day 365, cap over) now expects `out of time` by 185 days instead of "filing period runs".
2. `say which reading is applied on the last day of the silence window (Article 10(2))`.
   Old: on day 30 the answer was "implied rejection triggered; filing period runs".
   New: the answer for that day names the two readings (fork F1).
   7 new tests: 4 failed, 3 passed.
   Contributor's test changed: line 19 of `tr-2577-tests.l4`, expected value only.
3. `give one answer on whether the suit is in time after an Article 10 application or an Article 11 petition (Articles 7, 10(2), 11)`.
   Old: `first-instance filing` counted from the service of the act only; for a claimant served 80 days ago who petitioned on day 10 and heard nothing for 30 days, `first-instance filing` said `out of time` by 20 days and `article 11 tolling` said `timely` with 10 days left; an Article 10 date and an Article 11 date shared one input.
   New: `first-instance filing` is one answer (timely, 10 days left, in that example); the seat has separate inputs and flags for the two; two applications give `no filing verdict`.
   (The inputs of that example, 30 days of silence and 40 days since the refusal, are now answered `invalid chronology`; the test enters 70 and 40; see "Corrected after the contributor's second comment".)
   33 new tests: 12 failed, 21 passed (the 21 include the answers that did not change).
   Contributor's tests changed: the two seat assertions (inputs only).
4. `use a monetary limit only for the period it fits, and say when none is given (Articles 45(1), 46(1)-(2), Additional Article 1)`.
   Old: a limit of 0 meant the base figure for a suit of any year, so a 2026 dispute of 50,000 TL with no limit entered was "open" against 31,000 TL, and a 2019 dispute of 25,000 TL was "final", without warning.
   New: a limit of 0 means the base figure only for the one period of 2 August to 31 December 2024; any other date says that the limit is needed, or that the period is not covered.
   That commit took the date of the suit as the date that fixes the limit; item 10 replaced it with the date of the decision, which is what the deposited words say, and item 18 asks for the date of the suit again, for a suit filed on or after 4 June 2025.
   36 new tests: 10 failed, 26 passed.
   Contributor's tests changed: the five `Appeal check facts` records and the two seat assertions got a filing date (removed again in item 10), and the records that relied on 0 for a 2026 date enter the base figure; no expected value changed.
5. `name both readings for a decision given on 31 July 2026 (Law No. 7589 Temporary Article 1(3), Article 46)`.
   Old: such a decision was under the new Art. 46(2), and a comment said "on or after 2026-07-31".
   New: fork F2.
   9 new tests: 3 failed, 6 passed.
   Contributor's tests changed: the three decided on 31 July 2026 expect the answer with both readings; the first of them is the answer the test expected before; the former 46(1)(c) limit is entered as 270,000 in those three.
6. `add tests for the last day and the day after of the filing, istinaf and cassation periods (Articles 7(1), 20/A(2), 45(1), 46)`.
   Tests only: 16 new tests, all of which passed on the code as it stood.
   They cover the sixty-day period at days 59 and 61, the tax court on day 30, the urgent procedure on day 31, the urgent procedure in a tax court on day 30, a period fixed by a special law at both edges, day 0, negative numbers, istinaf and cassation at days 30 and 31, and the direct cassation at days 15 and 16.
7. `complete NOTES.md and encoding.json: coverage table, fork register, scope line, counts and the changes made on review`.
   It added the coverage tables, the scope line, the fork register and the checks; it removed the statement that the National Security Council enacted the law (the deposit gives the date of adoption, 6 January 1982, and the Gazette issue of 20 January 1982, not the body that adopted it) and replaced the contributor's checks line, which names only the main build (1.7.119), with the counts of the three builds.
8. `count the silence after an Article 11 petition as days since the refusal (Article 11(2) and (3))`.
   Old: a petition made on day 10 of a 60-day period and left unanswered for 100 days, with 0 entered as the days after the rejection, was told that 50 days were left.
   New: that claimant is 20 days late (assumption A2).
   10 new tests: 7 failed, 3 passed.
   A second commit, `put the quotation of Article 11(2) and (3) above an assertion, as srcrefs asks`, moved the quotation of the two paragraphs in the test file; no answer changed.
9. `say that istinaf does not lie against a Council of State chamber decision (Article 45(1))`.
   Old: for a Council of State chamber decision the question about istinaf answered `istinaf admissible and timely` (or compared the value with the limit), although Art. 45(1) gives istinaf against decisions of administrative and tax courts and Art. 46(1) gives cassation against the chamber's decision.
   New: `istinaf not open`, naming Art. 46(1); no figure is asked for; the urgent-procedure answer and the invalid-number answer still come first.
   6 new tests: 3 failed, 3 passed.
10. `take the monetary limit of Articles 45 and 46 from the date of the final decision, as Additional Article 1(2) says`.
    Old: the date of the suit fixed the limit by default, and where the date of the decision fell in another period the answer was a wrapper with both readings.
    New: the date of the decision fixes the limit (since Law No. 7550 Art. 7, wrong for a suit filed on or after 4 June 2025; item 18 corrects it); the filing date is no longer an input; the wrapper and its two answer forms are gone; the answers that name a date name the date of the decision; an entered limit is used only for a decision given from 2 August 2024.
    8 new tests, and the four tests of the former wrapper removed: with the new tests added to the old rules, 8 failed and 143 passed (the whole file).
    Contributor's tests changed: the five records and two seat assertions lose the filing date again, and the comment above them is reworded; no expected value changed.
11. `answer on both readings for a dispute with no money value (Article 45(1) and Article 46(2)(e))`.
    Old: a dispute with a value of 0 was treated as not barred by the istinaf floor and not excluded by Art. 46(2)(e); the contributor's NOTES said so for the istinaf floor, and this file did not carry the statement until now.
    New: both answers for every such dispute; replaced by item 14.
    14 new tests: 7 failed, 7 passed; two earlier assertions that expected a plain answer for a value of 0 changed: one was removed, and one now has a value of 50,000 TL and a decision of 2024.
12. `rewrite NOTES.md and encoding.json to match the code after the monetary limit, the chamber decision, the Article 11 count and the dispute with no money value`: the scope, the coverage rows, the fork register (the old F3, the count after the four-month cap, became assumption A1), the assumptions, the section on the monetary limit, and the checks.
13. `answer on both readings when an express refusal of an Article 11 petition comes after the silence window (Article 11(2) and (3))`.
    Old: the same silence ending in an express refusal on day 100 of the wait was answered "50 days left", while the silence alone is 20 days late.
    New: fork F4: the contributor's reading and the other, both in `article 11 tolling` and `first-instance filing`.
    12 new tests, one of them replacing the test that asserted "50 days left": 7 failed, 5 passed (of the 12).
14. `answer a dispute with no money value on the contributor's reading only, as an assumption in NOTES and the seat (Article 45(1), Article 46(2)(e))`.
    Old: item 11.
    New: the contributor's reading alone, with the other reading and the inference about Art. 46(1)(a), (d) and (f) in F3 above, and the default stated as an assumption in the seat's description of `dispute value TRY`; the two answer forms are removed.
    16 new tests replace the 14 of item 11: 8 failed, 8 passed.
15. `remove wording about how the encoding was reviewed from the comments of the .l4 files`: comment lines only; the five files with every comment line deleted are identical before and after.
16. The commit that brought this file and `encoding.json` to the code after items 13 and 14: F3 and F4, the coverage rows, the list above, the counts.
17. `correct what a comment, NOTES and encoding.json say about the dispute with no money value`: the comment above the first test of a dispute with no money value said that it has two readings (it is answered on the contributor's reading only); NOTES and `encoding.json` said that the seat records the other reading (the seat's description of `dispute value TRY` states the default as an assumption and points to F3, and does not give the other reading); item 13 is corrected to "12 new tests, one of them replacing" the test of "50 days left" (the file went from 160 to 171 assertions in that commit). The comment line is the only change in the `.l4` files.

18. After the changes above had been merged: `add tests for the date that fixes the monetary limit of Articles 45 and 46 (Additional Article 1(2), Law No. 7550 Article 7)`, `ask for the filing date, and take the monetary limit of the date that Additional Article 1(2) fixes`, and `bring NOTES.md and encoding.json to the code that asks for the filing date (Additional Article 1(2), Law No. 7550 Article 7)`.
    Old: the date of the decision alone fixed the monetary limit (item 10), which is wrong since Law No. 7550 Art. 7 (in force 4 June 2025) for a suit filed on or after that date: a suit of 50,000 TRY filed in 2025 and decided in 2026 was answered on the limit entered for the day of the decision.
    New: the seat asks for the date of the decision, the date the suit was filed and the limits for both dates (33 inputs, from 29), and `Appeal check facts` has the same four new fields; the three regimes and `invalid chronology` are in "Which date fixes the monetary limit", and the suit that straddles 4 June 2025 is fork F5; the answers that said that no figure was given "for the date of the decision" say "for the date that fixes the limit"; the four `@desc` sentences of the seat that said the deposit did not show whether the rule had changed since Law No. 7524 say what the module does and that Law No. 7550 Art. 7 (not deposited) is the source of the filing-date rule.
    28 new tests, written first: against the earlier modules the file did not type-check (42 error diagnostics on unstable, 31 on main, because the new inputs and answers did not exist), so none of its assertions ran; against the new modules all 28 are satisfied.
    With the rule for a suit filed on or after 4 June 2025 changed in a copy outside the folder to use the limits of the date of the decision, 11 of the 28 failed.
    Contributor's tests changed: the five `Appeal check facts` records and the seat assertions take the suit to have been filed on the day of the decision, with the same limits for both days, and the comment above them says so; the helpers of `tr-2577-tests-review.l4` do the same, and the expected answers that name a missing figure say "the date that fixes the limit"; no other expected value changed.

19. `add tests for the edges of the filing-date regimes`, `add tests for a judgment that is final on both readings of Law No. 7550`, and `answer once, with both limits, when a judgment is final on both readings of Law No. 7550`, `test a judgment final on both readings with equal limits, and correct a comment`, and `say that the value exceeds neither limit in the answer final on both readings`.
    Old: a suit filed before 4 June 2025 and decided on or after it was answered "depends" even where the judgment is final on both readings, because the two answers were compared whole and each carried its own limit (30,000 TL against limits of 44,000 and 55,000 gave two final answers with different limits).
    New: `first-instance judgment is final on both readings`, with the limit of the date the suit was filed and the limit of the date of the decision, where both readings are final and the limits differ (F5).
    21 new tests: 16 of the edges of the regimes (an amount equal to the limit and one above it, for istinaf and for cassation; a negative limit in the unused set; both readings open and both barred; a decision given on 31 July 2026 with a suit filed earlier, including the answer that holds both readings of Law No. 7550 and each of them both readings of Temp. Art. 1(3); a filing date after a decision given before 4 June 2025; the seat's statement about the filing date; a judgment final on both readings with equal limits, which gives the plain answer), all satisfied on the code as it stood; and 5 of the answer final on both readings, which did not type-check before the change (8 error diagnostics on unstable and merged, 4 on main) and are satisfied after it.

## Follow-up of 2026-12-23: the contributor's comments on pull requests #171, #159 and #164

Each entry says what the encoding said, what it says now, and what was checked; the sections named in it hold the current reading.
The entries are in the order of the commits that made them.
Where a choice is marked "decided by Claude 2026-12-23, pending Meng's review", no one with authority over this subject has ruled on it.

### The comment on pull request #171: a removal with the file sent back stays final, and the annulment no longer answers "depends" for three cases

- Said: a regional court decision that accepts the istinaf application, given from 26 June 2025 to 30 July 2026, was answered `answer depends on whether cassation lies after the annulment of the first sentence of Art. 45(6)` in every case that no other arm of Art. 46 decided, a removal with the file sent back (Art. 45(5)) among them; and a removal with the file sent back in a dispute of high value, or of an enumerated subject, would have been answered as open to cassation once the `depends` answer was narrowed, because the encoding had no input that told a remand from another acceptance.
- Says now: a removal with the file sent back is final on every date (the new input `BIM removal and file sent back on a ground of Art. 45(5)`, read before Art. 46; "A removal with the file sent back (Art. 45(5))"); for a decision given from 26 June 2025 under the earlier Art. 46 the answer is open for a removal and redecision in a dispute with no money value, `answer depends on whether the annulment of the first sentence of Art. 45(6) displaces the monetary limits of Art. 46` (final on the reading applied, open on the other) for a money dispute at or below the former Art. 46(1)(c) limit entered (F6), and the earlier `depends` for any other acceptance.
- The contributor's account is followed, and its sources are theirs: we did not read any judgment ("What we read, and what we did not, for the comment on pull request #171").
- What stays open: a mixed decision (Q10), the period for cassation after the annulment (Q11), the earlier wording of Art. 45(5) (Q9), and 31 July 2026, which stays under the two readings of F2 for every case except the remand; the contributor's comment does not decide it.
- Tests, written first: with the earlier rules and the new inputs, 31 assertions of `tr-2577-tests-annulment.l4` and 1 of `tr-2577-tests-limit-date.l4` failed and the other 303 were satisfied on all three builds; the 32 are the 12 whose expected value changed (11 and 1) and 20 of the 31 new assertions; the other 11 new ones are controls that the earlier rules answer as they should (a remand with the flag FALSE, the edges of the former Art. 46(1)(c), the urgent procedure, negative days, a decision of 25 June 2025).
  Against the files as they stood before this change, the new tests did not type-check (57 error diagnostics in `tr-2577-tests-annulment.l4` on unstable, 41 on main, and some in each other test file), because the new input and answers did not exist.
- Existing tests touched: the new field is FALSE in the 10 `Appeal check facts` records and the new argument FALSE in the 14 seat calls (24 places in the five files of tests); 12 expected values changed, all of them answers of `answer depends on whether cassation lies after the annulment of the first sentence of Art. 45(6)` that the three cases above now decide: 11 in `tr-2577-tests-annulment.l4` and 1 in `tr-2577-tests-limit-date.l4`.
  The other assertions of the five files keep their expected values and their meaning.
- Checked: 335 assertions satisfied on unstable, on the unmerged build of the next unstable and on main 1.7.119 (304 before this change), 0 failed, 0 refused; `srcrefs.py check --strict`: 117 src: lines, 26 runs, 7 locators, 0 problems.

### The comment on pull request #159: the filing date fixes the limit for a suit filed before 4 June 2025 (fork F5), and a limit entered for an earlier date is used

- Said: fork F5 had no default, so a suit filed before 4 June 2025 and decided on or after it was answered "depends" with the two readings in neutral words; a decision given before 4 June 2025 always took the limit of the date of the decision; and a money dispute with a date before 2 August 2024 was answered `not covered` whatever figure was entered.
- Says now: F5 has a default, the filing-date reading, and the decision-date reading is the other reading, in the shape of F1, F2, F4 and F6 (`reading applied`, `other reading`); the answer is named `answer depends on whether Additional Art. 1(2), as Law No. 7550 Art. 7 wrote it, applies to a suit filed before 4 June 2025 whose appealability was still open on that day` (it was named "... and decided on or after it", and a decision before 4 June 2025 can now be in it too).
  A decision given before 4 June 2025 keeps the limit of the date of the decision unless the new input, `appealability not yet closed before 4 June 2025` (the 21st of 38, after the date the suit was filed, FALSE in every test written before it), is TRUE, in which case it is answered as F5 is.
  A limit entered for a date before 2 August 2024 is used, and the answer is `not covered` only where none was entered ("Which date fixes the monetary limit"; for cassation, none for the cassation limit); the answer's own wording on that figure is the last entry of this section.
- The contributor's account is followed, and its sources are theirs: we did not read the decisions they cite ("F5").
  Read: the Official Gazette page of Law No. 7550, Arts. 7 and 21 (2026-12-23), which agrees with what the contributor says of them.
  Not read: the 10th Chamber's decision and the four others, whose pages returned only the title of the case-law site, and the two Constitutional Court decisions, which are PDFs and were not opened.
- Also in the comment, taken into the notes and into no answer: that Law No. 7550 removed the former last sentence of Additional Art. 1(2), and two Constitutional Court decisions given as background (E. 2023/81, K. 2023/184 and E. 2025/39, K. 2025/35), which we did not open ("F5", "Which date fixes the monetary limit").
- What stays open: what closes the question of appealability (Q12, a question to the contributor), and whether Additional Art. 1(2) has been changed since 4 June 2025 (Q6).
- Tests, written first: against the files as they stood, the new tests did not type-check (36 error diagnostics in `tr-2577-tests-limit-date.l4` on unstable, 20 on main, and some in each other test file), because the new input and answer names did not exist; with the new input and the new names but the earlier rules, 12 assertions failed (11 in `tr-2577-tests-limit-date.l4`, 1 in `tr-2577-tests-review.l4`) and the other 344 were satisfied on all three builds.
  The 12 are the 2 whose expected value changed and 10 of the 21 new assertions; the other 11 new ones are controls that the earlier rules answer as they should (the input FALSE, a decision on or after 4 June 2025 that does not read it, a date before 2 August 2024 with no limit entered).
- Existing tests touched: the new field is FALSE in the 11 `Appeal check facts` records and the new argument FALSE in the 17 seat calls of the five files (24 of those 28 places are in tests that existed before the change made for the comment on pull request #171); 2 expected values changed, both answers of `not covered` for a date before 2 August 2024 where a limit had been entered (the suit filed on 1 July 2024 with 44,000 TL entered for it, in `tr-2577-tests-limit-date.l4`, and the decision of 30 July 2024 with 31,000 TL entered, in `tr-2577-tests-review.l4`); the 8 tests that name the F5 answer take its new name, and no other expected value changed.
- Checked: 356 assertions satisfied on unstable, on the unmerged build of the next unstable and on main 1.7.119 (335 before this change), 0 failed, 0 refused; `srcrefs.py check --strict`: 117 src: lines, 26 runs, 7 locators, 0 problems.

### The comment on pull request #164: the explanation of the final reply names Art. 7(2), not only Art. 7(2)(a)

- Said: the reason of `first-instance filing` for a final reply given within the silence window, the description of the seat input `Art 10 final reply within window` and the entries of this file for them said that the time to sue counts from the service of that reply (Art. 7(2)(a)), which is the rule for administrative disputes only.
- Says now: where the reply is subject to challenge, the filing period begins on the day following the applicable event under Art. 7(2): ordinarily the notification of the reply in an administrative dispute (Art. 7(2)(a)), and, in a dispute over a tax, duty, charge or similar financial burden, the event that Art. 7(2)(b) lists; the question does not collect the information needed to calculate that deadline.
  The deposited Art. 7(2) (lines 8-15 of `tr-2577-tr.txt`) supports it: (a) gives the date of written notification for administrative disputes, (b) gives for taxes, duties, charges and similar burdens the collection, the notification, the payment to the person entitled, the registration, or the day the decision reaches the administration where it is the administration that must sue, and "Tarihi izleyen günden başlar" (the period starts the day after that date) closes both.
  The wording follows the contributor's suggestion, with the pointers to paragraphs (a) and (b) added.
- Changed together: the constant `reason: a final reply was given within the silence window` and a comment beside the late-reply arm in `tr-2577-rules.l4`, the description of the input in `tr-2577-seat.l4`, and the entry of this file for the final reply and the open-work entry for the days since its service; nothing else in the folder said so (a search of the folder's files for "7(2)(a)", "service of that reply" and "notification").
- No answer changed: only the text of a reason, a description and comments, so no test was written for it.
  `check.sh` before and after, on unstable, on the unmerged build of the next unstable and on main 1.7.119: 356 assertions satisfied, 0 failed, 0 refused, every module the same on main; `srcrefs.py check --strict`: 117 src: lines, 26 runs, 7 locators, 0 problems.

### The answer says that a limit entered for a date before 2 August 2024 is the caller's

- Said (the entry for the comment on pull request #159, above): a limit entered for a date before 2 August 2024 is used, and the answer carries the figure only, so an answer for such a date looked as settled as one for a date from 2 August 2024, whose base figures are in the deposited Law No. 7524.
- Says now: every istinaf and cassation answer that rests on a limit the caller entered for a date before 2 August 2024 is wrapped in an answer whose own words say that the limit is the figure the caller entered and that the text of Arts. 45 and 46 then in force is not deposited, so the answer cannot be checked against the Law (decided by Claude 2026-12-23, pending Meng's review).
  The wrapper is a new constructor of each answer type, `answer rests on a limit entered for a date before 2 August 2024: ...` (istinaf; `cassation: answer rests on limits entered for a date before 2 August 2024: ...` for cassation), with the date whose limit was entered and the answer the figure gives.
  Chosen over a field added to the existing answers, which would have changed every answer, including those for later dates, and over a copy of each answer, which would have doubled them: the wrapper changes only the answers that need it, and a reader who wants the bare answer takes the one inside.
- Which answers: istinaf, a dispute with a money value for which a figure was entered, where the date that fixes the limit is before 2 August 2024: the finality answer, the open answer and the out-of-time answer.
  Cassation, the same dates and a money value: every answer that does not ask for a figure or say that the period is not covered, because each was reached by comparing the value with the figures entered, the temyiz limit and, where the case needs them, the former Art. 46(1)(c) and istinaf limits.
  Not wrapped: an answer for a date from 2 August 2024; a dispute with no money value; the answers that ask for a limit or say that the period is not covered; the removal with the file sent back, which uses no limit; the urgent procedure; an invalid input.
  Where the two readings of fork F5 give the same answer, it is given once, with the note of the reading applied, which is the one of the date the suit was filed.
  So when both dates are before 2 August 2024, a figure was entered for each and the two readings agree, the answer carries the note for the date the suit was filed only, although a figure was entered for the date of the decision too.
  That was checked by running it on 2026-12-23: the answer is the answer on the filing-date figure inside one note, with no second note.
  The note says that the answer cannot be checked against the Law, so the reader is told the same either way.
  Where the judgment is final on both readings, the answer that gives both limits carries the note for each date whose figure was entered for a date before 2 August 2024 (nested, the one of the filing date outside).
  The readings are compared without the note, so the note does not turn an agreement into a difference.
  Where a "depends" answer gives two readings (F2, F5), each answer inside carries its own note.
- Kept as they were (decided by Claude 2026-12-23, pending Meng's review): a removal with the file sent back is final on every date; a limit entered for a date before 2 August 2024 is used, the same for the cassation limits (the former Art. 46(1)(c), the temyiz limit and the istinaf limit that Art. 46(2)(e) uses).
- Tests, written first: against the code as it stood, the new tests did not type-check (33 error diagnostics in `tr-2577-tests-limit-date.l4` on unstable, 18 on main, 2 in `tr-2577-tests-annulment.l4` and 2 in `tr-2577-tests-review.l4` on unstable, 1 each on main), because the new answers did not exist; with the new answers declared but the wrapper switched off (so the answers are the earlier ones), 16 assertions failed (14 in `tr-2577-tests-limit-date.l4`, 1 in `tr-2577-tests-annulment.l4`, 1 in `tr-2577-tests-review.l4`) and the others were satisfied, on all three builds.
  The 16 are the 8 whose expected value changed (a limit entered for a date before 2 August 2024, istinaf and cassation, final, open and F5 readings) and 8 of the 15 new assertions (late istinaf and cassation, the readings that agree, the answer for both limits with one and with two notes, the two readings of F2, the seat's field, and the cassation case in the file for the removal with the file sent back).
  The other 7 new ones are controls that pass before and after: a dispute with no money value (istinaf and cassation), a date from 2 August 2024 (istinaf entered and base figure, cassation base figure), the same call without the note, and the removal with the file sent back for a date before 2 August 2024.
- Checked: 371 assertions satisfied on unstable, on the unmerged build of the next unstable and on main 1.7.119 (356 before this change), 0 failed, 0 refused; `srcrefs.py check --strict`: 117 src: lines, 26 runs, 7 locators, 0 problems.

## Follow-up of 2026-12-23, second part: the contributor's comment on pull request #179

The contributor's comment on pull request #179 asks for three changes, answers some of our open questions and makes small documentation points.
Each entry says what the encoding said, what it says now, and what was checked; the sections named in it hold the current reading.
The entries are in the order of the commits that made them.
Everything the contributor cites in that comment (decisions of the Constitutional Court and the Council of State, and of the General Assembly of Tax Litigation Chambers) is theirs: we have not read any of it, and every answer that rests on it says so.
Where a choice is marked "decided by Claude 2026-12-23, pending Meng's review", no one with authority over this subject has ruled on it.

### The comment on pull request #179, point 1: a regional court decision given before 26 June 2025 that was not yet final on that day

- Said: a regional court decision given before 26 June 2025 was answered under the deposited first sentence of Art. 45(6), so one that accepted the istinaf application and that Art. 46 did not open was `cassation barred (BIM decision is final)`, whether or not it had become final by 26 June 2025.
- The contributor says that the annulment of that sentence also reaches a regional court decision given before 26 June 2025 that had not become final by that day, and cites three decisions of the Council of State: the 10th Chamber (E. 2024/6638, K. 2025/3412, 1 July 2025, unanimous), the 12th Chamber (E. 2025/2120, K. 2025/4388, 15 October 2025, unanimous) and the 2nd Chamber (E. 2025/3829, K. 2025/3977, 29 September 2025, by majority).
  We have not read any of them.
  They ask for a separate input, parallel to the one for 4 June 2025, asking whether the decision was still not final on 26 June 2025.
- Says now: the seat has the input `regional court decision not yet final on 26 June 2025` (the 22nd of 38, after `appealability not yet closed before 4 June 2025`, which is the 21st), and `Appeal check facts` has the field `the regional court decision had not yet become final on 26 June 2025`.
  Like the input for 4 June 2025 it is a Boolean read only for decisions given before the day it names, and it is required, not optional: every case enters it.
  If it is TRUE, a regional court decision given before 26 June 2025 that accepts the istinaf application (a removal and redecision is one) and is under the earlier Art. 46 is answered as one given on or after 26 June 2025 is ("The annulment of the first sentence of Art. 45(6)"): open for a removal and redecision in a dispute with no money value, the two readings of F6 for a money dispute at or below the former Art. 46(1)(c) limit entered, and `answer depends on whether cassation lies after the annulment of the first sentence of Art. 45(6)` for any other acceptance.
  The grounds of Art. 46 that open cassation, the requests for a limit, the urgent procedure and a removal with the file sent back are read before that arm, as for a decision given on or after 26 June 2025, so they are not changed.
  If it is FALSE, or the decision does not accept the application, the answer is as before.
  It is not read for a decision given on or after 26 June 2025 or for one under the new Art. 46(2).
- Paths changed: one condition in `Article 46: cassation answer for one reading of the commencement day` (`tr-2577-rules.l4`), the date test of the annulment arm; no answer was added and no answer's shape changed, and the istinaf answer is untouched.
  The texts of two answers, `what the cassation answer depends on after the annulment of the first sentence of Art. 45(6)` and `what the answer rests on for a dispute with no money value`, said that the decision was given on or after 26 June 2025, and now say that it was given on or after that day or, on the caller's statement, before it; the tests name those texts and not their words, so none changed.
- Decided by Claude 2026-12-23, pending Meng's review: that the new input and the one for 4 June 2025 are separate and neither reads the other (Q13 asks whether they are one question for a decision given before 4 June 2025); that for a decision given on or after 26 June 2025 the new input is not read, so a TRUE entered there changes nothing; and that the answers for the earlier decisions are exactly those for a decision given from 26 June 2025, the F6 answer with both readings and the marker "less settled" included, because the comment asks for a parallel input and names no different answers.
  The comment's point 3 (its entry follows) says that the 10th and 12th Chamber decisions of its point 1 unanimously opened cassation in disputes of TRY 20,000 and TRY 12,014.75, which is what the other reading of F6 gives for a dispute of that size; the answer for a money dispute at or below the former limit gives both readings, and F6 keeps the marker "less settled".
- What stays open: what makes a decision still not final on that day (Q13), and the F6 reading itself, which is less settled.
- Tests, written first (the 23 new assertions are the section on decisions before 26 June 2025 in `tr-2577-tests-annulment.l4`, which had 63 assertions and had 86 after that change): against the files as they stood (the earlier domain, seat and rules), the new tests and the 30 changed places of the existing ones did not type-check, on all three builds (59 error diagnostics in the five test files on unstable, 35 on main 1.7.119 and on main 1.7.120), because the new field and input did not exist.
  With the new field and input declared and the earlier rules, 9 of the 23 new assertions failed and the other 77 (the 63 earlier ones and 14 new ones) were satisfied, on all three builds.
  The 9 are the cases that the new input changes: a removal and redecision with no money value decided on 25 June 2025 and on 1 January 2025 (expected: open); an acceptance that is not a removal and redecision, with no money value (expected: depends); a money dispute of 100,000 TL and one of 388,000 TL, the limit, decided again (expected: both readings of F6); an acceptance without redecision in a dispute of 100,000 TL, with and without the former limit entered (expected: both readings, and depends); and the seat's question with the input TRUE alone and with it TRUE beside the input for 4 June 2025 (expected: open).
  The 14 others are controls that the earlier rules answer as they should: the input FALSE on both days, the input TRUE for a decision given on 26 June 2025 and on 1 August 2026, a decision that dismisses the appeal, a removal with the file sent back, 388,001 TL (the former Art. 46(1)(c) opens it) and 1,324,001 TL (Art. 46(1)(b) opens it), a removal and redecision with no former limit entered (a limit is needed), a date before 2 August 2024 with no limit (not covered), and the seat's question with the input FALSE and with only the input for 4 June 2025 TRUE.
  The expected values are taken from the answers for a decision given on or after 26 June 2025 in the tests above them, from the deposited first sentence of Art. 45(6), and from the contributor's account; the arithmetic is in the comments (388,000 TL is the former limit for 2025 that the contributor gives, and 100,000 TL does not pass it).
- Existing tests touched: the new field is FALSE in the 12 `Appeal check facts` records and the new argument FALSE in the 18 seat calls of the five files (30 places); no expected value changed; the comments that number the seat's inputs now say 38 and give the new numbers.
- Checked after this change: 394 assertions satisfied on unstable, on main 1.7.119 and on main 1.7.120 (371 before it), 0 failed, 0 refused; `srcrefs.py check --strict`: 117 src: lines, 26 runs, 7 locators, 0 problems.

### The comment on pull request #179, point 2: the remand input covers a remand on a ground that Art. 45(5) lists

- Said: the input `BIM removal and file sent back` was TRUE for a regional court decision that "sends the file back to the court that gave it", and its description, the field's comment and the answer's reason said so.
- The contributor says that the earlier wording of Art. 45(5) named "ilgili mahkemeye" (the relevant court) where the deposited wording names "kararı veren mahkemeye" (the court that gave the judgment), so that restricting the input to the court that gave the judgment can misclassify an earlier remand sent to another court; and that finality attaches only to a remand on a listed ground, a remand on another ground staying open to cassation (two decisions of the Council of State that we have not read, named above under "A removal with the file sent back (Art. 45(5))").
  They ask that the input be phrased as whether the regional court ordered a remand on a ground listed in Art. 45(5), without restricting the destination court for earlier decisions, that any other remand take FALSE on it and TRUE on the acceptance input, and that a test cover that case.
- Says now: the seat's input is `BIM removal and file sent back on a ground of Art. 45(5)` (the 34th of 38) and the field is `the regional court removed the first-instance judgment and sent the file back on a ground listed in Art. 45(5)`.
  Its description lists the seven grounds of the deposited Art. 45(5) in our English, says what the earlier wording listed on the contributor's account, does not ask which court the file was sent to, and says that a remand on any other ground is FALSE here and TRUE on `istinaf accepted in whole or in part`.
  No rule changed: the arm of `Article 46: cassation answer for one reading of the commencement day` that reads the field is the same, and so are the answers.
  What changed is what the caller is told to enter, the names of the input and the field, the text of `reason: a removal with the file sent back is final under Art. 45(5)` (it no longer says "to the court that gave it" and says that the deposited wording lists seven grounds and names the court that gave the judgment) and the comments in the domain and the rules.
- Decided by Claude 2026-12-23, pending Meng's review: that the input is renamed and not only redescribed, because the old name read as any remand and the new meaning is a remand on a listed ground; reverting the name is a rename of two identifiers in the seat, the domain, the rules, four test files and this file.
  The input stays a statement by the caller: it does not check the ground.
- What was checked in the deposit: the deposited Art. 45(5) (`tr-2577-tr.txt` lines 119-136) and the same paragraph in Law No. 7589 Art. 5 as the historical file has it (`tr-2577-historical-tr.txt` lines 50-58) read the same once line breaks and one stray space before a comma are put aside (compared by program on 2026-12-23); the paragraph lists (a) to (g), names "kararı veren mahkemeye", says "kesin olarak", lets the court itself cure a lack under (f) and (g), and ends by saying that no remand can be ordered outside the listed cases.
  The English of the seven grounds in the seat's description is ours, made from those lines, and has not been reviewed.
- What was not checked: the wording before Law No. 7589 (not deposited, so "ilgili mahkemeye" and the three grounds are the contributor's account; they say that paragraph 19 of the Constitutional Court judgment reproduces the former Art. 45(5) in full, and we have not read it), the two Council of State decisions, and which decisions the replaced Art. 45(5) governs (in lines 44-71 of the historical file the transitional paragraph (3) names Art. 46 and not Art. 45(5); we did not look further).
- Tests, written first: the new assertions are the section on a remand on another ground at the end of `tr-2577-tests-annulment.l4` (7 assertions, 86 before, 93 now) and use the new names.
  Against the files as they stood, the four test files that name the field did not type-check, because the new field name did not exist (31 error diagnostics on unstable, 26 on main 1.7.119 and on main 1.7.120).
  With the earlier field name put back in the new tests, all 93 assertions were satisfied on the three builds: the behaviour asked for, TRUE on the acceptance input and FALSE on the remand input giving the answers of any other acceptance, was already what the rules did, so these tests did not fail on an answer.
  They pin it: 1 April 2026 with no money value (`depends`), 100,000 TL against the 2026 limits (both readings of F6, against final for a remand on a listed ground), 25 June 2025 final on 26 June 2025 (barred), a remand on a listed ground with the acceptance FALSE (final), and the seat's question for 1 April 2025 with the input TRUE (final, for Art. 45(5)) and FALSE (barred, for Art. 46).
  The expected values are those of the acceptance cases in the sections above them and the words of the deposited first sentence of Art. 45(6) and Art. 46; the figures 55,000, 486,000 and 1,661,000 are the contributor's limits for 2026 as the other tests use them.
- Existing tests touched: the field name only, in 13 places in four test files; no expected value changed.
- Checked after this change: 401 assertions satisfied on unstable, on main 1.7.119 and on main 1.7.120, 0 failed, 0 refused.

### The comment on pull request #179, point 3: the other reading of F6 is a division between chambers

- Said: the other reading of F6 was described as a dissent: "the view of the member of that chamber who dissented, as the contributor reports it" in the text `other reading for a money dispute after the annulment`, "the dissenting view reported by the contributor" in `what the answer rests on for the other reading of a money dispute`, and "the dissent" in the F6 section of this file and in comments of the rules and the tests.
- The contributor says that the other reading is a division between chambers and not a single member's dissent: the 10th and 12th Chamber decisions of their point 1 unanimously opened cassation in disputes of TRY 20,000 and TRY 12,014.75.
  They ask to keep both readings and the marker "less settled", and to describe the counter-reading as a chamber division.
  We have not read those decisions.
- Says now: both readings and the marker are kept, and no answer changed shape.
  The text of the other reading says that the contributor reports a division between chambers of the Council of State, names the 10th and 12th Chambers and the two amounts as theirs, and says that we have not read the decisions; the text of the reading applied says that the contributor reports the chambers to be divided; the F6 section above says the same in plain words, with the two decisions' numbers; the comments of the rules and the tests say "the other reading".
  No text or comment uses "dissent" now.
- Also corrected, in comments only: the two comments in the domain for the F6 answer and for the answer that it depends said that the F6 answer was for a decision that "decided the case again"; the rule gives it for any acceptance of the application (a removal and redecision is one) in a money dispute at or below the former Art. 46(1)(c) limit that the caller entered, and `tr-2577-tests-annulment.l4` tests it for an acceptance that does not decide again (an acceptance with a remand on another ground, 100,000 TL, 1 April 2026).
  The comments now say so.
- Tests: none added, and none could fail on this change, because no test compares the words of these answers (each names the constant); the counts of the eight files before and after the change are the same on all three builds (93, 14, 82, 190 and 22 satisfied in the five test files, nothing else).
- Decided by Claude 2026-12-23, pending Meng's review: the wording of the two texts; the contributor named no wording.

### The comment on pull request #179: answers to our questions and small points

- Q6, Q8, Q9, Q11 and Q12 were answered by the contributor; each entry of the list of open questions says what they answered and what stays open.
  Only Q11 changes an answer: the two answers that say cassation is open now point to the thirty days of Art. 46(1) (`what the answer rests on for a dispute with no money value`, `what the answer rests on for the other reading of a money dispute`).
  No test compares the words of those answers (each names the constant), so none of the 401 assertions changed; the counts before and after are the same on all three builds.
  Q12 is also put in the description of the input `appealability not yet closed before 4 June 2025`, as the contributor's reading.
  None of the answers rests on a decision that we have read.
- "By default" is now "required, and the existing test cases take FALSE" for the input for 4 June 2025 (the F5 section and the changes of 2026-12-23).
  The input for 26 June 2025 was described as required from the start.
- The acceptance input is the 33rd of 38 (the contributor's comment counts it as the 32nd, which is its place in the 37 inputs before the input for 26 June 2025 was added).
- The exact date of 1 September 2024 in the example of a claim of 28,000 TL is marked as illustrative in the F5 section and in the comment of the test, because the judgment anonymises dates.
- The sentence on a zero-value dispute and on a missing former Art. 46(1)(c) limit (F6) said that both gave the answer that it depends; the rules return `cassation open after the annulment of the first sentence of Art. 45(6)` for a removal and redecision with a value of 0, and `cassation: monetary limit needed` for a removal and redecision with a money value and no former limit entered (decided from 2 August 2024, under the earlier text), as the assertions of `tr-2577-tests-annulment.l4` show; the sentence now says so.
- The annulment file had 63 assertions at the start of the second part of the follow-up of 2026-12-23 and has 93.
- The domain comments on the F6 answers were corrected with point 3.

### What we read, and what we did not, for the comment on pull request #179

Read on 2026-12-23: the deposited Art. 45(3) to (6) and Art. 46 (`tr-2577-tr.txt` lines 108-142 and 144-202), the historical file's Art. 5 and Art. 6 of Law No. 7589 (lines 44-67), and the contributor's comment.
Not read at all, and so cited only as the contributor's account (no web page, PDF or judgment was opened for this follow-up): the Council of State decisions of points 1 to 3 above, the two of the answer to Q12, the General Assembly decision of the answer to Q8 and the paragraph 19 of the Constitutional Court judgment of the answer to Q9.

## Checks

- `check.sh` (the repository check) with main 1.7.119 (`48f25ea`, 2026-12-20), on 2026-12-23: 8 modules, 0 errors, 0 warnings, 401 assertions satisfied (93 in `tr-2577-tests-annulment.l4`, 14 in `tr-2577-tests-final-reply.l4`, 82 in `tr-2577-tests-limit-date.l4`, 190 in `tr-2577-tests-review.l4`, 22 in `tr-2577-tests.l4`), 0 failed, 0 refused; its two FAIL lines are about the build only (this is build 119 and the newest main release is a later one; `encoding.json` targets build 121), and it exits 1 for that reason alone.
- The same counts, file by file through `l4 run`, on unstable (the prerelease of 2026-12-18) and on main 1.7.120 (`aabd696`, 2026-12-22); the unmerged build of the next unstable, on which the earlier follow-up entries were measured, was not available for the second follow-up and was not run.
- The contributor's commit had 22 assertions satisfied and nothing else, on all three builds.
- The answers of the 173 assertions that `tr-2577-tests-review.l4` held then, taken from `#EVAL` versions of each, were identical on the three builds, the whole text of each result being compared; that was done before item 18 and has not been repeated since (the annulment changed no expected value of those 173).
- Each of the eight files, run alone through `l4 run` on unstable, main 1.7.119 and main 1.7.120: 0 errors, 0 failed, 0 refused, and 93, 14, 82, 190 and 22 satisfied in the five files of tests.
- `srcrefs.py check`, `check --refs` and `check --strict` on `../../registers/source-bundle/tr-2577-tr.txt` and `*.l4`: 117 src: lines, 26 runs, 7 locators, 0 problems.
- Not checked: Windows; `l4` builds other than the three above; the behaviour of `add months` on month-end dates; that the deposited text is the text in force today.

## Before trusting this encoding

- Independent Turkish administrative-law review (HG1) has not been sought; neither has HG2.
- The yearly limits of Additional Art. 1 are inputs; the official yearly figures are needed for any date other than 2 August to 31 December 2024 (the date of the decision or the date the suit was filed, whichever fixes the limit).
- The footnote on Art. 45(6), its amendment table and the Constitutional Court's decision are not deposited; the encoding cites them as a checker's reading of the official page of 2026-12-22, and the decision itself has not been read.
- What the annulment opens (a removal with the file sent back, a removal and redecision in a dispute with no money value, a money dispute at or below the former Art. 46(1)(c) limit) is the contributor's account of decisions of the Constitutional Court and the Council of State that we have not read; the answers say so, and one of them is marked less settled (F6); so is the statement that the annulment also reaches a decision given before 26 June 2025 that was still not final on that day (three decisions of the Council of State that the contributor cites in their comment on pull request #179).
- Law No. 7550 is not deposited, and the figures for 2025 and 2026 in `tr-2577-tests-limit-date.l4` are the contributor's; they say they checked them against two communiqués that we have not read, and the arithmetic from their two rates gives the same figures ("Open work pointed out by the contributor").
- The filing-date reading for a suit filed before 4 June 2025, and the treatment of a decision given before it whose appealability was not yet closed, are the contributor's account of decisions of the Council of State and, in their comment on pull request #179, of the General Assembly of Tax Litigation Chambers, none of which we have read (F5).
- Art. 8 (judicial recess, holidays, time limits ending on a day off) and Art. 27 (stay of execution) are not deposited and not encoded; a period the encoding calls out of time may be in time under Art. 8.
- The way the count of days starts (Art. 7(2)-(4)) is the caller's.
