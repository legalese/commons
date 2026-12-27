# Ustawa o petycjach (Petitions Act 2014, Poland) in L4

**Split into law modules and seat files on 25 December 2026.** `pet-biegi-law.l4`, `pet-kpa-law.l4`, `pet-tresc-law.l4`, `pet-wymogi-law.l4` now hold the rules, with no `@export`; `pet-biegi.l4`, `pet-kpa.l4`, `pet-tresc.l4`, `pet-wymogi.l4` keep the 21 questions with their names, inputs, `@desc` and answer types, each a one-line call to the law modules. The exported rules are named `the law on: …` in the law modules. Assertion results are unchanged.

Draft, 2026-12-17.
A second pass the same day encoded the provisions first deferred (arts. 5(3), 6(2), 8, 11(3-4), 12(2), the forms in 13(1), the contents in 14, the warning in 7(2)) and, as a switchable reading, arts. 36 and 37 KPA.
No lawyer and no Polish speaker has read it.
The names are Polish, in the Act's words; the English glosses are the encoder's own and have no legal standing.

## Scope

Articles 1 to 17 of the consolidated text (Dz.U. 2018 poz. 870), counted under art. 57 of the Code of Administrative Procedure (KPA), which art. 15 of the Act applies.
The decision rules cover who may file, what a petition must contain, what each defect leads to, the last day of each period, and what the information the Act requires must contain.
The procedure modules (`pet-postepowanie.l4`, `pet-informacje.l4`, `pet-kpa.l4`) state the body's duties as obligations with deadlines, or with none where the Act gives none.
Arts. 36 and 37 KPA, reached through art. 15, are a switchable reading, off by default (fork 22).

## Seat

The petitioner (podmiot wnoszący petycję).
The body's duties are encoded as obligations; there is no separate seat layer for the body.

## Target

`unstable`, the compiler the encoding was written and checked with.
Since 2026-12-20 it also reads on `main` build 119 (`1.7.119 (main, 48f25ea, 2026-12-20)`), except `pet-z1-model.l4`: that model is for `l4 explore`, which only `unstable` has, and it keeps `WITHIN 30 OF 0`.

What changed so that `main` reads it (no rule, test or expected outcome changed):

- Record copies (`r BUT WITH f IS v`) are written out in full: the changed fields, then `-- reszta jak w r`, then every other field copied from `r`.
- A fixed last day (`BEFORE d`) is counted as `WITHIN (d MINUS start)`. When the duty begins a rule, `start` is the rule's new last input `dzień powstania obowiązku`, the day the duty arises, and each trace passes its own start day. When the duty follows an act, `start` is that act's day; after a missed deadline (`LEST`), it is the missed day.
- The summons window (`AFTER`, fork 25) is a guard on the day the summons is made. The summons now carries that day, `wezwano`, beside the day it is served.
- Asking the third party to confirm consent (art. 5(3)) is `DO`, not `MAY`: `main` ignores a `LEST` after `MAY`, so a request not made in time would have closed the whole procedure.
- The art. 8(2) update compares its data in a `PROVIDED` guard: on `main` an input named in an action matches any data.
- Trace times are day numbers: `AT (DATE_SERIAL (Date 3 3 2025))`.

**Measured on 2026-12-20.**
On `unstable`, all 560 directives give the same result as before the change, also with every trace run on to 1 January 2100, so that each open deadline lapses and the breach names the day.
On `main` build 119, `check.sh` gives the same counts as `unstable` for every module but `pet-z1-model.l4`, and 9 traces in `pet-testy-2.l4` end differently: 8 of `rozpatrzenie petycji według wykładni` under the KPA reading, and 1 of `wezwanie i uzupełnienie`.
All of them pass through a `LEST` that starts a new duty. `main` starts that duty when the missed deadline is noticed, not on the missed day, and the event that reveals the lapse does not count toward the new duty. That is a difference in `main`, not in the encoding.

## Two languages

- Names are Polish only; L4 has no alias for a field or a constructor. A few types and question rules also answer to an English `AKA` name.
- Each of the 21 `@export` question rules and each of the 19 procedure rules has a Polish and an English sentence (`@nlg:pl`, `@nlg:en`).
- English glosses of the nouns and quoted provisions are in comments.
- There is no Polish rendering of a whole rule: `l4 render --lang pl` still prints L4's connecting words ("provides that", "must", "failing that") in English, because L4 has word tables for English and Hebrew only.
  `--lang en` gives an English document with the Polish terms inside it.

## Coverage

| art.    | subject                             | disposition                                                                                                                                                     |
| ------- | ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1       | scope of the Act                    | inert                                                                                                                                                           |
| 2(1)    | who may file, to whom               | encoded; for a social body the petition must relate to its delegated tasks                                                                                      |
| 2(2)    | whose interest                      | encoded as a type; consent is tested under art. 5                                                                                                               |
| 2(3)    | subject matter (open list)          | inert, represented by one input "it contains a demand"                                                                                                          |
| 3       | content, not form, makes a petition | encoded                                                                                                                                                         |
| 4(1)    | form                                | encoded                                                                                                                                                         |
| 4(2)    | contents, points 1 to 4             | encoded; for a group the per-member limbs are what points 1 and 2 require                                                                                       |
| 4(3)    | consent to publish personal data    | input only (one flag for the petitioner's and the third party's data); read by art. 8(1), fork 16                                                               |
| 4(4-5)  | signature, email                    | encoded; the optional qualified signature is inert                                                                                                              |
| 5(1-2)  | third-party petitions               | encoded                                                                                                                                                         |
| 5(3)    | asking the third party to confirm   | encoded: the power and its gate, the 30 days to ask, the 14 days to confirm, the form of the confirmation, the warning, and what follows; forks 11 to 13 and 23 |
| 6(1)    | forwarding                          | encoded: deadline, and notice on the day of forwarding; "niezwłocznie" is not computed                                                                          |
| 6(2)    | petition on several matters         | encoded: the addressee considers its own part (art. 10(1) term) and forwards the rest within the art. 6(1) term, notifying the same day; fork 14                |
| 7(1)    | defects: left unconsidered          | encoded                                                                                                                                                         |
| 7(2)    | defects: summons                    | encoded; the warning (pouczenie) is a payload of the summons and its absence is a switch, fork 11                                                               |
| 8(1)    | publication on the website          | encoded: a duty with no deadline, and a check of the contents (scan, filing date, name only with consent); forks 15, 16, 21                                     |
| 8(2)    | updates on the website              | encoded: one update duty for each item of progress data, no deadline; the list is open; forks 15, 21                                                            |
| 9       | which organ considers               | encoded                                                                                                                                                         |
| 10      | time for consideration              | encoded; no deadline for a petition not supplemented in time; "without undue delay" is not computed                                                             |
| 11(1-2) | multiple petitions                  | encoded: the month, the waiting period, the restarted term                                                                                                      |
| 11(3)   | announcement replaces the summons   | encoded: what a defective component petition leads to, the announcement, the 14 days, the lapse; forks 17 and 18                                                |
| 11(4)   | announcement replaces the notice    | encoded: after considering a multiple petition the duty is the announcement, which the art. 13(1) notice does not discharge; fork 18                            |
| 12(1)   | repeat petitions                    | encoded, on facts and evidence unknown to the body                                                                                                              |
| 12(2)   | informing the petitioner            | encoded: a duty with no deadline that arises once the power in 12(1) is used; the information must carry both elements; fork 19                                 |
| 13(1)   | notice of the outcome with reasons  | encoded as a duty with no deadline; the notice must be written or electronic; fork 20                                                                           |
| 13(2)   | no complaint against the outcome    | encoded                                                                                                                                                         |
| 14      | annual summary by 30 June           | encoded: deadline, duty and the minimum contents (number, subject, outcome); fork 21                                                                            |
| 15      | KPA applies where the Act is silent | used for art. 57, for art. 64 § 2 (switch) and for arts. 36 and 37 (switch, fork 22)                                                                            |
| 16      | omitted (pominięty)                 | out of scope: not in the consolidated text                                                                                                                      |
| 17      | commencement                        | encoded as a date                                                                                                                                               |
| KPA 36  | notice of delay                     | encoded as a switchable reading, off by default: § 1 and § 2 as one duty with no deadline (the excerpt has no art. 35); fork 22                                 |
| KPA 37  | ponaglenie                          | encoded as a switchable reading, off by default: § 1, § 3, § 3a, § 4 and § 5; § 2, §§ 6 and 7 and the second sentence of § 8 are not modelled; fork 22          |

## Forks

Two (forks 1 and 2) are switches in the `Wykładnia` record, two more (forks 11 and 22) are switches in a second record, `Wykładnia dalsza`; the rest are fixed readings.
`Wykładnia dalsza` is a separate record because `tests-independent.l4` builds `Wykładnia`, `Petycja` and `Bieg petycji` field by field and may not be edited, and the language rejects a record built with a field left out.
Both switches of `Wykładnia dalsza` are FALSE in `wykładnia dalsza domyślna` (`pet-postepowanie.l4`), the Act's text read by itself; the rule modules define no default `Wykładnia`, so each caller sets forks 1 and 2.

1. **Start of the 30 days to summon (art. 7(2)).**
   The text counts from filing.
   A purposive reading counts from receipt by the competent body.
   Art. 10(2) cuts both ways: for a forwarded petition it moves the consideration term to "od dnia otrzymania petycji przez właściwy podmiot", which by analogy supports counting the summons term from receipt too, and a contrario supports the text, since the legislator moved the one term and not the other; it also shows that the Act treats filing and receipt as different days.
   Switch: `termin na wezwanie liczony od otrzymania przez podmiot właściwy`.
   A summons made before receipt does not count (fork 25).
2. **Missing signature or email (art. 4(4) and (5)).**
   Art. 7 names no consequence.
   KPA art. 64 § 2, applied through art. 15, would require a summons of at least seven days.
   Switch: `do braków, o których art. 7 milczy, stosuje się art. 64 § 2 KPA`.
3. **Both kinds of defect.** Art. 7(1) is unconditional, so it is taken to prevail over 7(2).
4. **Forwarded and then supplemented.** Art. 10(2) names both start days; the later one, supplementation, is taken.
5. **Extension (art. 10(3)).** Counted from the day the basic term actually lapses (after any weekend roll-over), and applied to a restarted term too.
   The Act gives a ceiling and does not say who fixes the length, so the rule returns the latest possible day.
6. **Weekends and holidays (art. 57 § 4 KPA).**
   Applied to closing days for doing an act.
   Not applied to the month in which further petitions count (art. 11(1)) or to the two-month cap on the waiting period (art. 11(2)): neither is a time for a party to do an act, and rolling the second would break "not longer than 2 months".
7. **Does "rozpatrzenie" include telling the petitioner?**
   Art. 13(1) sets no time of its own.
   Encoded as two acts, the second with no deadline.
   The same reading is taken for the art. 11(4) announcement of how a multiple petition was disposed of, which replaces the art. 13(1) notice: no deadline.
   The other reading, that the notice (and the announcement) must come within the art. 10 term, was taken by the second independent test author (traces TR13.4 and TR11.11 in `tests-independent-2.l4`, which differ from the encoding for that reason); there is no switch for it.
8. **KPA art. 36 and 37 after a lapse** (notice of delay, ponaglenie): encoded as a switchable reading, off by default; see fork 22.
9. **"Równocześnie" (art. 6(1)).** Read as: on the day of forwarding, after it.
10. **A group's address (art. 4(2)(2)).**
    Read as: for a group, the residence or seat of each member replaces that of "the petitioner", which as a group has none; one correspondence address is still needed.
    The other reading asks for a group residence as well.
    Point 1 is read the same way.
11. **A missing warning (pouczenie) in the request of art. 5(3) or the summons of art. 7(2).**
    Reading (a): the consequence ("nie będzie rozpatrzona") follows from the lapse whether or not the warning was given.
    The Act states the consequence as the content of the warning and attaches it to the lapse; it nowhere makes it depend on the warning having been given.
    Reading (b): the consequence follows only if the warning was given.
    KPA art. 64 § 2, applied through art. 15, writes the same warning into its own summons ("z pouczeniem, że nieusunięcie tych braków spowoduje pozostawienie podania bez rozpoznania"), which is some reason to read the Act's warning the same way; no source in the bundle says how it is read.
    Reading (c): a request or summons without the warning is not one, so for art. 7(2) the duty to summon in 30 days is unmet.
    Taken: (a), by default, because it needs nothing the text does not say.
    Switch: `skutek braku uzupełnienia lub potwierdzenia zależy od pouczenia` (`Wykładnia dalsza`) takes (b), for 5(3) and 7(2) together: a lapse without the warning then leaves the duty to consider in place.
    (c) is not a switch: it would be a `PROVIDED` guard on the flag in the act, one line, and it would make the summons event disappear from the trace.
    (b) is the reading more favourable to the petitioner; the seat of this encoding is the petitioner, and the seat did not decide the default.
    Art. 11(3) asks for no warning at all (fork 17).
12. **Start of the 14 days of art. 5(3).**
    Counted from the day the request is delivered to the third party, as art. 7(2)'s 14 days are counted from the day the summons is delivered (art. 57 § 1 KPA: that day is not counted; art. 57 § 4: a closing day rolls on).
    The Act gives no start; other readings are the day of sending or the day the third party reads it.
    The 30 days to make the request are tested against the day of the act (the event's own time); the 14 days run from the delivery day in the act's payload; a trace normally sets the two equal.
13. **Does a confirmation under art. 5(3) restart the term of art. 10?**
    Art. 10(2) names art. 6 and art. 7(2) as the events that move the start; art. 5(3) is not among them.
    Taken: no, the term counts from filing (or receipt, or supplementation, as before), so a confirmation on 16 April does not move the three months.
    The purposive reading is that a petition which cannot be considered until consent is confirmed should not run its term meanwhile.
    There is no switch: `początek terminu na rozpatrzenie` is called with one argument by `tests-independent.l4`, which may not be edited, so a reading argument cannot be added to it.
    A caller who wants the other answer can supply the confirmation day as `dzień uzupełnienia lub wyjaśnienia` of the `Bieg petycji`, which is the field art. 10(2) counts from.
    Tested by a `#TRACE` (filed on 3 March and confirmed on 16 April: the three months from filing, which end on 3 June, still bind); the assertion that `ostatni dzień na rozpatrzenie` is 3 June cannot fail by itself, since `Bieg petycji` has no confirmation field.
14. **Art. 6(2): who considers the addressee's own part, and by when.**
    The Act's subject is "adresat petycji", so `adresat petycji` considers its own part and gives the art. 13(1) notice for it; `podmiot właściwy` stays the body that receives the forwarded rest.
    The term for the own part is art. 10(1), from filing: art. 10(2) moves the start for the body that receives a forwarded petition, and the addressee receives nothing.
    The forwarding keeps fork 9: the notice is on the same day, after the forwarding.
    The Act does not say what the notice says about which part went where; not modelled.
    The KPA switch (fork 22) is not read for the own part: its lapse is the "MILCZY" breach.
15. **Art. 8: who is the duty-holder, and what "niezwłocznie" is.**
    Paragraph 1 is impersonal ("zamieszcza się") and paragraph 2 passive ("jest niezwłocznie aktualizowana"); the Act says whose website it is: "podmiotu rozpatrującego petycję lub urzędu go obsługującego".
    Encoded as one actor with that name, apart from `podmiot właściwy`, because the Act names the office beside the body here and in art. 4(3).
    Art. 13(1) says "podmiot rozpatrujący petycję" alone and the existing encoding reads it as `podmiot właściwy`; that reading is unchanged.
    "Niezwłocznie" has no number, so neither duty has a deadline, and without a deadline there is no lapse and no `LEST` (as in fork 7).
    When the publishing duty starts is not stated either; the rule starts when the trace starts.
    The update duty (art. 8(2)) is one duty for each item of progress data: opinions sought, expected term, outcome, and any other (the list is open, "w szczególności").
16. **Art. 8(1): the name, "only with consent".**
    The text requires the name "w przypadku wyrażenia zgody, o której mowa w art. 4 ust. 3" and is silent on publishing it without consent.
    Reading (a), taken: the information has the name exactly when there is consent, so a name without consent is a defect; art. 4(3) frames consent as what permits the disclosure.
    Reading (b): the name is required with consent and optional without, since the Act does not forbid it; this is closer to the words.
    (a) is how the brief for this pass puts it; the text by itself supports only the "required with consent" half.
    One flag (`zgoda na ujawnienie danych osobowych`) stands for the consent of the petitioner and of the third party alike, as art. 4(3) lets one petition carry either; not separated.
17. **Art. 11(3): what the announcement does not carry over from art. 7(2).**
    The announcement "zastępuje wezwanie, o którym mowa w art. 7 ust. 2", but 11(3) itself gives only the 14 days and the consequence; it has neither the 30-day limit on making it nor the warning.
    Taken: neither is carried over, so announcing has no deadline, no warning is checked, and the 14 days count from the day of announcement (the only event).
    The other reading is that "replaces" brings the whole of art. 7(2)'s summons with it, 30 days included.
    The consequence ("pozostawia się bez rozpatrzenia") is the text's: no duty to consider arises, `LEST FULFILLED`, as in art. 7(2).
    Only the art. 7(2) outcome is replaced; art. 7(1) and the missing signature or email keep their outcomes.
18. **Art. 11(2), (3), (4) and art. 10(2): what moves the multiple petition's term.**
    The term runs from the end of the waiting period (art. 11(2)) and nothing else moves it: not the announcement, and not the supplementing of a component petition.
    The argument for a restart is that the announcement "replaces" the art. 7(2) summons, which art. 10(2) names.
    Not taken because art. 11(2) already fixes the start for the multiple petition, and a restart for each component would give one multiple petition several terms.
    Tested by a `#TRACE` (announced on 8 May, supplemented on 22 May after the waiting period ended on 10 May: still due on 11 August, not three months from 22 May).
    Art. 11(4): after considering a multiple petition the duty is the announcement; a notice under art. 13(1) does not discharge it.
    `wezwanie ogłoszone w petycji wielokrotnej` follows one component petition: `FULFILLED` after a lapse means nothing more is owed about that component, not that the multiple petition has been considered.
    The multiple petition is still owed to the other components, by a separate instance of `rozpatrzenie petycji wielokrotnej`, which a trace of one component does not run.
19. **Art. 12(2): when the duty to inform arises.**
    "W przypadku, o którym mowa w ust. 1" is read as the case where the body has used its power in 12(1) and left the petition unconsidered, so the duty follows the act and not merely the conditions.
    If the conditions of 12(1) do not hold there is no power and the rule owes nothing.
    Without a deadline ("niezwłocznie"), as in fork 15.
    The information must carry both elements (that the petition is left unconsidered, and how the earlier one was disposed of); the encoding checks that each is present, not what it says.
20. **The two forms: art. 4(1), art. 5(2) and (3), art. 13(1).**
    The Act uses the same words ("w formie pisemnej albo za pomocą środków komunikacji elektronicznej") in all three, and art. 5(3) imports art. 5(2)'s form for the confirmation.
    One predicate, `forma pisemna lub elektroniczna`, and one type, `Forma wniesienia`, serve all three, though the type's name speaks of filing.
    An event in another form (oral) is not accepted as the confirmation or the notice, so it discharges nothing.
    `spełnia art. 4 ust. 1` states the same two forms for filing and was left as it was.
21. **"W szczególności" in arts. 8(2) and 14.**
    The lists are read as minimums: extra content is no defect.
    Contents are presence flags for each element the text names; the encoding does not check that a number is right or that a subject is the right subject.
22. **Arts. 36 and 37 KPA through art. 15.**
    Whether they apply to a petition is a question of doctrine this encoding does not settle.
    Both the word "odpowiednio" in art. 15 and the word "strona" in art. 36 and 37 (is the petitioner one?) are open.
    Switch: `do zwłoki w rozpatrzeniu stosuje się art. 36 i 37 KPA` (`Wykładnia dalsza`), FALSE by default.
    Off: after the art. 10 term lapses, the state is the breach with "USTAWA O PETYCJACH MILCZY".
    On: the state is `zwłoka w rozpatrzeniu petycji` (`pet-kpa.l4`), three duties in parallel.
    One is the body's notice of delay (art. 36 § 1, no deadline).
    One is the petitioner's power to file a ponaglenie (art. 37), then the 7 days of § 4 (forward, if there is a higher organ) and § 5 (consider).
    One is the body's duty to go on and consider the petition, with no deadline: art. 36 § 1 has the notice name a new term, and art. 37 § 6 pkt 2 lit. a and § 8 take the duty to dispose of the matter to survive a finding of inaction; the excerpt sets it no time of its own (under art. 37 § 6 pkt 2 lit. a a higher organ names one in a decision on a ponaglenie that finds inaction; where there is no higher organ, § 8 excludes § 6 and the body "niezwłocznie załatwia sprawę"; the encoding models neither), so it is untimed like art. 13(1).
    Without that third duty the delay state would end `FULFILLED` with the petition never considered.
    The lapse of the 7 days has no consequence in the excerpt, so those breaches carry "KPA MILCZY (w wycinku art. 36, 37, 57, 64, 65 i 227)", the counterpart of "USTAWA O PETYCJACH MILCZY", the encoding's marker for K-1 candidates in the Act.
    Same events, two readings, two traces in `pet-testy-2.l4` ("K-1: te same zdarzenia pod dwiema wykładniami"): breach on one, a state that is still open on the other.
    The open state has no end of its own: the right to a ponaglenie is not limited in time in the excerpt, so once the body has given the notice, considered and notified, the state is still "in progress" with only that right left, unless a ponaglenie is filed and dealt with.
    Whether there is a higher organ (art. 37 § 3) is a fact, kept in `Wykładnia dalsza` so that one record is passed through the rules.
    Art. 36 § 2 (delay for causes independent of the organ) is the same duty as § 1; the Act's own extension for such causes is art. 10(3), so § 2 adds no rule.
    Art. 37 § 3a (a ponaglenie filed before the term lapses is left unconsidered) and the new-term limb of § 1(1) (inaction also means missing a term named under art. 36 § 1) are in the question rule `ponaglenie zostanie rozpoznane`.
    The procedure rule `ponaglenie` passes `NOTHING` for the new term and `FALSE` for undue length: it starts after the art. 10 lapse, and the parallel notice is not visible to it.
    So the rule accepts a ponaglenie filed before a new term that the notice named, where the question rule says it would not be considered; the traces avoid that combination.
    In the encoding the new term does not bind the body: no deadline is put on the continued consideration.
23. **Art. 5(3): is the duty to consider suspended while the addressee asks and waits?**
    Taken: no.
    Art. 10(1) runs from filing, art. 10(2) does not name art. 5(3) (fork 13), and nothing in art. 5(3) suspends the duty; a body that considers on 20 March, inside the 30 days, has considered.
    The rule is therefore a `ROR` of two sides: ordinary consideration, alive from the start, and the art. 5(3) path.
    The only outcome of the art. 5(3) path that ends the matter is a request that is not confirmed; it ends `FULFILLED`, whichever side got there first.
    Every other outcome of the path (never asked, asked and confirmed, no warning with the fork 11 switch on) closes the path with a bare `BREACH` whose reason says it is a closed branch: under `ROR` a lost side is a breach, and `ROR` breaches only when every side is lost.
    Those reasons name nobody and are not breaches of anything; the breach a trace reports is the lapse of the consideration term.
    An earlier draft started the consideration only after the window or the confirmation; a consideration on 20 March then counted for nothing and the body was in breach on 4 June (the first of the two added traces shows the difference: `FULFILLED` now, `BREACHED` under that draft).
    Known limit: if the body has considered but not yet given the art. 13(1) notice and the request then goes unconfirmed, the state is `FULFILLED` and the notice owed under art. 13(1) is dropped with it (a trace marked "ZNANE OGRANICZENIE" records it).
24. **Is leaving a petition unconsidered a "sposób załatwienia" of which art. 13(1) requires notice?**
    Taken: no.
    Where the petition is not considered (art. 5(3) not confirmed, art. 7(2) not supplemented, art. 11(3) not supplemented), the procedures end `FULFILLED` with no notice owed; art. 7(2) and 5(3) put the consequence in the warning already given, and for a repeat petition art. 12(2) sets its own duty to inform.
    The other reading: leaving a petition unconsidered is itself a way of disposing of it, so the art. 13(1) notice with reasons is owed on every route.
    Raised by the second independent test author (traces TR12.7 and TR7.12 in `tests-independent-2.l4` differ from the encoding for that reason); not registered before that pass, and there is no switch for it.
25. **Can the competent body summon about a forwarded petition before it has received it?**
    Taken: no; a summons made before `dzień otrzymania przez podmiot właściwy` is not an art. 7(2) summons: the summons in `wezwanie i uzupełnienie` counts only if made on that day or later (for a petition filed with the competent body directly, the day of filing, so nothing changes).
    Art. 7(2) makes the summons the competent body's act about the petition's defects, which it cannot see before it has the petition; what counts is the day of the act, not the day the summons is served.
    A summons made earlier counts for nothing: the duty stays owed, the deadline is untouched, and the body may summon again.
    The other reading: the Act names no earliest day, and a body may know a petition's content before formal receipt (from a copy the petitioner sent it, or an electronic forwarding ahead of the paper); under it any summons before the deadline counts, and the Z1 trap disappears from the encoding, because the body can always summon in time.
    It is for art. 7(2) only: the art. 11(3) announcement, which replaces the summons for a multiple petition, takes no `Bieg petycji` and is not changed.
    Raised by the adversarial review of [Z1 found by search](#z1-found-by-search) on 2026-12-17: until then `przekazanie i wezwanie` ran the forwarding and the summons side by side, a summons on 10 March for a petition received on 4 April ended `FULFILLED`, and so the encoding, unlike the Z1 model, never left the competent body without a way to comply.
    A first fix tested the day of service, and a second review showed that it still accepted a summons sent before receipt and served after it; the guard now tests the act's own day, `wezwano`, which the summons carries beside the day it is served.
    Under the literal reading the time to summon ends on 2 April, before the petition reaches the competent body on 4 April, so no summons can be in time (`z1-trace-lit` in `pet-pokaz.l4`).
    Decided by Claude 2026-12-17, pending review by a Polish lawyer; there is no switch for it.
    Three traces in `pet-testy.l4` (after the Z1 traces) hold it; no earlier trace's standing and no assertion changed.

## What the Act turns out to say

1. **A summons period can end before the competent body has the petition.**
   Art. 6(1) allows 30 days to forward, and art. 7(2) allows the competent body 30 days from the same day to summon.
   This is finding Z1 of Nomystria's analysis of this Act (`analizy/DU_2014_1195.md`), not ours.
   What is added here is a run: forwarded on day 29, received and summoned on day 32, the literal reading reports a breach and the purposive reading does not; `l4 run` also notes that, under the literal reading, the summons window closes on 2 April before it opens on 4 April (fork 25).
   And a search, with no event date chosen by hand ([Z1 found by search](#z1-found-by-search)): under the model's literal reading the petition reaches the competent body too late on every day from 31 to the end of the search, the first after forwarding on day 30, the last of the 30 days art. 6(1) allows at most, and a one-day delivery.
2. **Art. 13(1) has no deadline.** See fork 7.
3. **Several timed duties have no consequence stated in the Petitions Act** (art. 6, 10, 11(2), 14; art. 7(2) for the body's own duty to summon).
   These are candidates for Nomystria's K-1 test, not failures of it: K-1 also counts general law, and this encoding does not decide what KPA supplies.
   Where the Act does state the consequence (art. 5(3), 7(2) for the petitioner, 11(3)) the duty ends in `FULFILLED` with no breach and no "MILCZY" wording.
4. **Art. 11(3) replaces the art. 7(2) summons but carries neither its 30-day limit nor its warning.**
   Read from the text of art. 11(3) and art. 7(2); fork 17.
5. **Art. 10(2) names only art. 6 and art. 7(2).**
   A confirmation under art. 5(3) and an announcement under art. 11(3) therefore restart nothing in this encoding; forks 13 and 18.
6. **Art. 6(2) sets no term for considering the addressee's own part.**
   Art. 10(1) is what gives one; fork 14.

## Z1 found by search

`pet-z1-model.l4` puts art. 6(1) and art. 7(2) into a contract small enough for `l4 explore` to search every day of it, in the two readings of art. 7(2) (fork 1): literal (`Z1 literalnie`: the summons period ends on day 30 from filing) and purposive (`Z1 celowościowo`: 30 days from the day the competent body received the petition).
Receipt is an act of `doręczyciel` (the post, a courier or an electronic system, no party to the Act), with no deadline, because the Act sets none.
Days are counted from filing (day 0, because every trace and search starts `AT 0`); the model leaves out art. 57 § 4 KPA, the art. 6(1) notice and art. 6(2), assumes a petition with a defect art. 7(2) covers, and ends with the addressee's breach if the forwarding is late, so it says nothing about the competent body after a late forwarding.
It imports nothing: it is a separate abstraction that shares its names with the encoding, not the modules the 383 assertions test.
In the model the competent body can summon only after receipt; the adversarial review of this section found that the encoding then let it summon before (`przekazanie i wezwanie` runs the forwarding and the summons side by side, and a summons on 10 March for a petition received on 4 April ended `FULFILLED`), so that the encoding never left it without a way to comply.
The encoding now agrees with the model on that point, and on the calendar `l4 run` reports the empty window for `z1-trace-lit` itself (fork 25).
Its two `#TRACE`s replay the Z1 run of `pet-pokaz.l4` in day numbers (forwarded on day 29, received and summoned on day 32): the literal reading ends `BREACHED` at 32, on the day the summons duty is entered, and the purposive one `FULFILLED`.
On the calendar `z1-trace-lit` is a breach too, stamped 2 April 2025 (day 30), because there the duty runs from filing; `z1-trace-cel` discharges the competent body's duty and leaves the petitioner's 14 days running.

No event date is chosen by hand; the search horizon is:

```
l4 explore pet-z1-model.l4 --grid 1 --until 75 --json > z1-graph.json
python3 -I check-z1-model.py z1-graph.json
```

`l4 explore` builds the graph by running the rules: from every position it tries every act the rules offer, on every day up to day 75 (`--grid 1`: the clock is part of a position), and the passing of every deadline.
On unstable-20261217-57c6410 (2026-12-17) it built 185 states and 3607 transitions for the literal reading and 230 and 3981 for the purposive one, and unstable-20261217-dc89348, which has the fix for legalese/l4-ide#1085, prints the same `--json` as a build without it, byte for byte.
The explorer's own property flags (`--always`, `--reachable`) take ledger cells as inputs, and this model keeps no ledger; the property below is also about the moves out of a position, not about one position, so the explorer could carry it only through a recorded fact such as "the summons duty was entered after its deadline".
So the question is put to the graph `--json` prints, by `check-z1-model.py`.
A **trap** there is a position that is not breached, in which the competent body owes the summons, and from which every move, the summons itself included, ends in a breach that names the competent body.
What the script printed:

```
Z1 literalnie, from 0: 185 states, 3607 transitions; time on a grid of 1 (the clock is in the state), clock bounded at 75
  traps: 45
  the petition reaches the competent body on day 31..75 in them
  deliveries lead into them from forwarding on every day of 0..30: 31 days, 1395 moves
  the shortest delay is 1 day(s): forwarded on day 30, received on day 31
  (trap s64 is the position on day 31; the explorer's text output shows its first path, forwarded on day 0)
  as a trace that `l4 run` replays:
    #TRACE `Z1 literalnie` AT 0 WITH
        PARTY `adresat petycji` DOES `przesłać petycję do podmiotu właściwego` AT 30
        PARTY doręczyciel DOES `doręczyć petycję podmiotowi właściwemu` AT 31
Z1 celowościowo, from 0: 230 states, 3981 transitions; time on a grid of 1 (the clock is in the state), clock bounded at 75
  traps: 0
finding Z1: under the literal reading a delivery of 1 day(s), after a forwarding within the 30 days of art. 6(1), leads into a trap; the purposive reading has none
```

The 45 traps are one position at 45 clocks: the number is the number of days from 31 to the horizon, so it moves with `--until`, and nothing else does; the review measured horizons from 30 (no trap) to 300, and from 31 on the forwarding days (0 to 30) and the shortest delay (1 day) never changed.
`l4 run` on that trace, with a summons on day 31 added, ends `BREACHED` at 31 and notes that the summons duty "was entered at 31, after its own deadline of 30, so it could never be met in time"; forwarded and received on day 30, with a summons that day, it ends `FULFILLED`.
The review replayed all 1891 (forwarding day, delivery day) pairs of the graph with `l4 run`, with a summons on the delivery day, and every one ended as the graph says.
So under the literal reading a delivery of one day (by post, for example), after a forwarding on the last of the 30 days art. 6(1) allows at most, leaves the competent body no way to summon within the art. 7(2) term; what follows from a late summons is the Act's silence (What the Act turns out to say, item 3), not something this model decides.
An electronic forwarding received the same day leaves the competent body that day.
Art. 6(1) also says "niezwłocznie", which this encoding does not compute (Not done), so whether a forwarding on day 30 was lawful in a given case is not decided here; a trap is reached from every forwarding day, the later the forwarding the shorter the delivery it takes.
The script exits 0 only when the literal reading has a trap that a delivery of at most one day reaches (an assumption, `MAX_DELAY` in the script) and the purposive reading has none; with art. 6(1) cut to 0 days the shortest delay is 31 days and it exits 1.

What the result depends on, loud first:

- **One move is untried in both readings (exit 2).** The coverage line says `UNTRIED 1: time runs out on `doręczyć petycję podmiotowi właściwemu` (no WITHIN: the obligation has no deadline to tick past)`.
  Delivery has no deadline, so there is no lapse to try; delivery itself was tried on every day up to 75.
  Because `l4 explore` ranks its exit status 2 above 3, this entry would also hide a search cut off by `--max-states`; the script therefore reads the coverage itself and exits 3 when the frontier was not exhausted, an act was refused or anything else was left untried (with `--max-states 70` it exits 3).
- **With neither `--grid` nor `--until`, the explorer finds a trap on this model only from unstable-20261217-dc89348 on, and on some models it misses such positions.** `l4 explore pet-z1-model.l4`, with no `--until` and no `--grid`, builds 7 states and 11 transitions for the literal reading, one of them a trap (state 4: forwarded on day 0, received on day 31; it stands for every day of receipt from 31 on, because without `--grid` the clock is not part of a position), and 6 states and 8 transitions for the purposive reading, with none, and exits 2 only for the delivery entry above.
  The script, given that graph's `--json`, counts the one trap and exits 3, because the graph was not built with `--grid`.
  Delivery has no deadline of its own, and from unstable-20261217-dc89348 on, in a position that holds no deadline, the default time scheme also tries an act one instant past the last instant it would otherwise try (`explore.md`, "What the explorer tries": "and, when the position holds no deadline at all and there is no `--until`, one whole instant past the last of them").
  Here that is delivery on day 31, one day past the tie with the summons deadline, and the literal reading's coverage line says `instants: 4 acts tried at 13 instants (1 tie, 4 gaps)`.
  Builds without legalese/l4-ide#1091 (prereleases before unstable-20261217-dc89348, `unstable-20261217-57c6410` among them) do not try that instant: they build 6 states for each reading, find no trap, and no line says so (legalese/l4-ide#1085).
  With `--grid 1` and no `--until`, builds with and without the fix find the trap reached by forwarding on day 30 and receipt on day 31 (98 states for the literal reading), and the script exits 3, because the explorer reports deliveries past one day after forwarding (and, in one state, the summons) as untried (`at the grid points past one step after its window opens`).
  That instant does not reach every such position: legalese/l4-ide#1088 gives two shapes of contract, a cure anchored to the deadline that lapsed and a recurring duty beside the delivery, in which neither the default run nor `--chains` finds them, while `--grid 1` with a horizon finds 15 and 60 (`explore.md`, "Silent: not on the coverage line either").
  On those two contracts the default run's coverage line has an untried entry for ties through chains of acts, which suggests `--chains`; `--chains` clears that entry without finding the positions, and then no line names the miss (measured on unstable-20261217-dc89348).
  This model has neither shape, but the finding rests on `--grid 1` with a horizon past the last deadline, which also gives the forwarding days and the shortest delay that a run without `--grid` merges.
- **The exported models mark breaches, and NuSMV confirms the script's traps.** `--emit` writes `.aut` (mCRL2), `.pnml` (TAPAAL), `.smv` (NuSMV), `.tla` with `.cfg` (TLC) and `.dot` files for both readings.
  From unstable-20261217-dc89348 on, each model file says which states are in breach and whom the breach names (`explore.md`, "Handing the graph to other tools"); builds without legalese/l4-ide#1091 mark no state, and the `.cfg` names no breach in either.
  `breached`, `breached_by_podmiot_w_a_ciwy` (the competent body) and `breached_by_adresat_petycji` (the wrong addressee) are `DEFINE`s in `.smv`, operators in `.tla` and places in `.pnml`; `.aut` has self-loops labelled `breached` and ``breached by `podmiot właściwy` `` (L4's spelling, not the identifier), and `.dot` has the same words in its node labels.
  The `.pnml`, `.smv` and `.tla` headers say `INCOMPLETE` because of the delivery entry above.
  `l4 explore pet-z1-model.l4 --grid 1 --until 75 --emit DIR` writes `DIR/pet_z1_model_1.smv` (literal) and `pet_z1_model_2.smv` (purposive); in both, the edges and the states in breach are those of the `--json` the script reads, under the same numbers.
  With these two lines appended to the literal reading's file, `NuSMV pet_z1_model_1.smv` (2.7.0) finds both true: the states that are not in breach and from which every step leads into breach are exactly the script's 45 traps (the explorer's states 64 to 108), whether or not the breach must name the competent body.
  The set 64..108 is the script's, so NuSMV confirms it rather than finding it.

  ```
  SPEC AG ((!breached & AX breached_by_podmiot_w_a_ciwy) <-> s in 64..108)
  SPEC AG ((!breached & AX breached) <-> s in 64..108)
  ```

  For the purposive reading `SPEC EF (!breached & AX breached)`, and the same with `breached_by_podmiot_w_a_ciwy`, are false: there is no such state.
  On the files the run without flags writes, the same holds with state 4 alone for the literal reading.
  `NuSMV -ctt` reports each transition relation total, so no `AX` holds for want of a successor.
  Every state is reachable from state 0, and the only self-loops are the explorer's `terminal` ones, on states already breached or fulfilled.
  These answers are about the graph explored up to day 75, as the script's are, and they check the script's reading of the graph, not the graph.
  mCRL2, TAPAAL and TLC were not run.
- **Fault controls.** With the literal reading's summons period counted from receipt the script finds no trap in either reading; with the purposive reading's counted from filing it finds 45 in each; with art. 6(1) cut to 0 days the shortest delay is 31 days; it exits 1 all three times.
- **Not run on `main`.** `main` 1.7.117 rejects the model at `WITHIN 30 OF 0` (`parse/unexpected-OF`); `l4 explore` and the encoding's target are `unstable`.
- **Not in the gate.** `check.sh` runs the model's two traces but neither the search nor the NuSMV check; run the two commands above, and the `--emit` and NuSMV steps, by hand.

## Checks

```
check.sh (L4_TARGET=unstable), l4 unstable-20261217-dc89348, the same counts as on unstable-20261217-57c6410 (the first-pass files also passed on unstable-20261216-c9fac6b)
module                                    errors satisfied  failed  refused  expected
pet-biegi.l4                                   0         0       0        0         0
pet-informacje.l4                              0         0       0        0         0
pet-kpa.l4                                     0         0       0        0         0
pet-pojecia.l4                                 0         0       0        0         0
pet-pokaz.l4                                   0         0       0        0         0
pet-postepowanie.l4                            0         0       0        0         0
pet-terminy.l4                                 0         0       0        0         0
pet-testy-2.l4                                 0        91       0        0         0
pet-testy.l4                                   0        61       0        0         0
pet-tresc.l4                                   0         0       0        0         0
pet-wymogi.l4                                  0         0       0        0         0
pet-z1-model.l4                                0         0       0        0         0
tests-independent-2.l4                         0       162       0        0         0
tests-independent.l4                           0        69       0        0         0
TOTAL (14 modules)                             0       383       0        0
14 modules; 0 errors; 383 assertions satisfied (pet-testy.l4 61, pet-testy-2.l4 91, tests-independent.l4 69, tests-independent-2.l4 162), 0 failed, 0 refused
```

Negative controls, each a deliberate fault in a scratch copy, failures in `pet-testy.l4` and `tests-independent.l4` (first pass):
basic term 4 months instead of 3 (11 and 11), holidays ignored (1 and 4), art. 7(1) treated as 7(2) (4 and 7).

Negative controls for the second pass, in the question rules, counted by `check.sh` ("failed" column) in each scratch copy; all failures are in `pet-testy-2.l4` and none in the other two files:
art. 5(3) 14 days made 15 (6), art. 5(3) holidays ignored (4), art. 5(3) form of the confirmation ignored (1), art. 8(1) name no longer tied to consent (2), art. 11(3) 14 days made 30 (6), art. 11(3) summons not replaced (5), art. 12(2) only one element required (1), art. 14 only the number required (2), art. 36 § 1 new term not required (1), art. 37 § 3a last day counted as after the term (3), art. 37 § 4 seven days made fourteen (5).

`#TRACE` outcomes are not assertions and `check.sh` does not count them, so a fault inside a regulative rule fails no assertion.
Read the traces with `l4 lts pet-testy.l4`, `l4 lts pet-testy-2.l4` and `l4 lts tests-independent-2.l4`.
`pet-pokaz.l4` holds no assertions: it is the source of every example on the explainer page, each under a `-- key:` line.
`pet-z1-model.l4` holds none either; its result is the search above ([Z1 found by search](#z1-found-by-search)), which `check.sh` does not run.
Each of the 61 traces in `pet-testy-2.l4` has an "oczekiwane" line above it, written from the text; for the 5(3) and KPA traces the line was rewritten after an adversarial review found two defects (forks 22 and 23), and all 61 standings and "Owed now" lists were then read against their lines and agree.
Faults inside the regulative rules, each in a scratch copy, counted as the number of traces whose standing changed (no assertion moves): art. 5(3) unused permission ending `FULFILLED` 3; the art. 5(3) consideration side replaced by `FULFILLED` 6; the earlier art. 5(3) structure without the `ROR` 1 (the trace of a consideration inside the window); art. 6(2) notice `WITHIN 1` 1; art. 7(2) warning ignored under the switch 1; the KPA switch inverted 19; the continued consideration dropped from the KPA delay state 6; art. 11(3) lapse a breach 2; art. 11(4) notice discharging the announcement 2; art. 8(1) guard removed 1; art. 12(2) duty without the power 1; art. 13(1) form guard removed 1; art. 14 content guard removed 1; the art. 7(2) `AFTER` the day of receipt removed (fork 25) 3.
Five of the seven old traces in `pet-testy.l4` had their events or arguments extended (the four that run a summons carry the new summons field and take `wykładnia dalsza domyślna`; the annual summary carries its contents); the standings of all seven (breach, in progress, fulfilled), their "Owed now" lines and their deadlines were compared before and after with `l4 lts` and did not change.
Two things about what L4 prints, neither a property of the Act:

- a breach is stamped with the last day of the period, so "AT 2025-09-03" means that day passed without the act (in `pet-z1-model.l4`, where a duty can be entered after its deadline, the breach is stamped on the day it is entered);
- `l4 lts` sometimes prints a deadline's formula where a date is expected (for example the purposive Z1 trace), and says it could not try some cases; `l4 run` prints the date.

### On `main` build 119, 2026-12-20

`L4=<unstable dev build> L4_TARGET=main L4_MAIN=<main build 119> ./check.sh`, after the port to `main` (see "Target"):

```
main build: 1.7.119 (main, 48f25ea, 2026-12-20)
pet-z1-model.l4                                0         0       0        0         0 |      1         0       0        0  reads differently on main
    main says: parse 56:23-56:23: unexpected OF
TOTAL (14 modules)                             0       383       0        0           |      1       383       0        0
checked_with: recorded 1 row(s) in encoding.json: main-check 1.7.119 (main, 48f25ea, 2026-12-20), clean=false
```

## Independent pass

A second agent (Claude Opus, a fresh context) wrote its expected answers from the Act and the KPA excerpt before opening any code, then wrote `tests-independent.l4`.
It shares a model family with the encoder, so its agreement is weaker evidence than a human reader's.

First run: 69 assertions, 4 failed. All four were upheld and fixed; the first is dictated by the text, the other three are readings the reviewer argued and the encoder adopted:

- art. 11(1) had no lower bound, so any earlier petition counted as a "further" one;
- art. 4(2)(2) asked a group for a residence of its own, beside each member's;
- art. 11(1) and 11(2) rolled past weekends (now fork 6).

It also found, and the fixes now cover: "unknown to the body" missing from art. 12(1); the delegated-tasks link missing from art. 2(1); no same-day notice under art. 6(1); a consideration deadline computed for a petition supplemented too late; a condition missing from the art. 10(3) input; `Strona` used for public bodies, which in Polish administrative law they never are; `Sprawa` used for two things; and several points of Polish wording.

Edits made to `tests-independent.l4` after it was written: renamed identifiers, one new field in its fixture petition, and the holiday list dropped from calls to two functions that no longer take it.
No expected value was changed.
The second pass did not touch it.

Second round, for the provisions added in the second pass (arts. 5(3), 6(2), 7(2) warning, 8, 11(3)-(4), 12(2), 13(1) forms, 14 contents, KPA 36 and 37): a third agent (Claude Sonnet, a fresh context, no advisor) wrote its expected answers from the Act and the KPA excerpt alone, with dates from its own calculator, without seeing the encoding of those provisions, which was being written at the same time; only then did it read the modules for names and write `tests-independent-2.l4`.
Result: 162 assertions, all satisfied; 92 traces, of which 87 have the standing it expected and 5 differ.
The five differences, none fixed in code:

- TR13.4 and TR11.11: it reads the art. 13(1) notice and the art. 11(4) announcement as due within the art. 10 term; the encoding gives them no deadline (fork 7, now stated for art. 11(4) as well).
- TR12.7 and TR7.12: it reads leaving a petition unconsidered as a "sposób załatwienia" needing an art. 13(1) notice; the encoding owes none (fork 24, registered after this pass).
- TRK1.12 (KPA switch on): a ponaglenie filed before the new term named in a notice of delay is accepted by the procedure rule and refused by the question rule; it agrees with the question rule. This is the known limit in fork 22, not fixed: the rule cannot see the parallel notice.

It also notes that `l4 lts` prints the closed art. 5(3) branch as "the contract is in breach (no party is named)" while the standing is "in progress" (fork 23 explains it).
`check.sh` counts the assertions; the traces are read with `l4 lts tests-independent-2.l4`.

## Not done

- No human review.
- No `@export` questions beyond those marked; no deployment.
- The rent-support Act (DU/2018/1540), Nomystria's test statute for its classifier, is encoded separately, in `subjects/pl/rent-support-act-2018/`.
- The five traces of the second independent round that differ (Independent pass) are registered readings or a known limit, not fixed.
- "Niezwłocznie" is not computed anywhere (arts. 6, 8, 12(2)): the Act gives no number, and the duties with only that word have no deadline.
- Contents of the Act's information are presence flags (scan, date, name; the two elements of art. 12(2); number, subject and outcome): the encoding does not read what they say.
- Arts. 36 and 37 KPA: art. 37 § 2 (the ponaglenie states reasons) and the content of the decision on the ponaglenie (§ 6), changing it (§ 7) and the further steps of § 8 are not modelled; the procedure ends at the act of considering the ponaglenie, and the body's continued duty to consider has no deadline.
  The excerpt has no art. 35, so when art. 36 § 1 first bites is read as the lapse of the art. 10 term.
  The art. 36 notice does not bind the body to the new term, and the procedure rule `ponaglenie` does not read it (fork 22).
- Art. 6(2): the KPA switch is not read for the addressee's own part, and the notice of forwarding does not say which part went to whom.
- Art. 11(3): the rule follows one component petition (fork 18).
- Traces are read, not counted: a fault inside a regulative rule changes a trace's standing and no assertion; see Checks.
- Art. 11(2): the multiple petition's term has no art. 10(3) extension (existing; the Act's ust. 3 speaks of the ust. 1 term).
- Art. 4(3): one consent flag for the petitioner's and the third party's data.
- The day a summons is served is not checked against the day it was made: an input can serve it before it was sent.
- `Bieg petycji` has one receipt day; a rule combining art. 6(2) with the summons would need one for each competent body.
