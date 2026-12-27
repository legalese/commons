# NOTES: BGB contract formation (§§ 145 to 157), encoding `legalese-sonnet-5.5-formation`

**Status, read on 2026-11-30, with fix rounds up to 2026-12-05: draft.**
One Sonnet 5.5 agent worked alone from a brief, on 2026-11-30.
No domain expert has read this encoding against the text.
The tests in `vf-tests.l4`, `vf-tests-sections.l4` and the three case files have expected values written by the encoder from the text and the calendar; the head comments of `vf-tests.l4` and `vf-tests-sections.l4` say that the values were worked out by hand before the first run, except the ones they name as revised: seven revised after a run in the first fix round (section 14), one in the third (section 17 item 2), and in the fourth some revised because a reading changed and four revised after a screening run (section 18).
An independent test author wrote `tests-independent.l4` (370 assertions) from the German text, and an independent reviewer read the first version of this row; section 14 records what they found and what was changed, and section 15 answers the review item by item.
Neither is a domain expert, and the independent pass found 13 failing assertions in the first version, of which one is left failing on purpose and declared (section 14).
Every reading marked "taken by Claude", with its date, below is the encoder's, and none is a legal ruling.
The file `encoding.json` says the same in its `not_reviewed` field.

## 1. Scope, seats and target

**Scope.**
Sections 145 to 157 of the Bürgerliches Gesetzbuch, as printed on gesetze-im-internet.de and read on 2026-11-30: the binding force of an offer (§ 145), the end of an offer (§ 146), the time for accepting it between persons present and absent (§ 147), a time the offeror sets (§ 148), an acceptance that arrives late (§ 149), a late or changed acceptance as a new offer (§ 150), acceptance without a declaration to the offeror (§ 151), the notarised contract (§ 152), the offeror's death or incapacity (§ 153), the open point and the hidden disagreement (§§ 154, 155), the auction (§ 156) and the reading of contracts (§ 157, inert).
Section 186, which makes §§ 187 to 193 apply to a time set in a legal act, is deposited as the hinge to the counting rules, and § 130, which says when a declaration made to a person absent takes effect, as the basis for the days of arrival.
**Seats.**
Two, each a person to whom the law is applied.
The offeree (`vf-seat-offeree.l4`, 16 questions) asks "can I still accept, is there a contract, am I bound by my own late answer".
The offeror (`vf-seat-offeror.l4`, 8 questions) asks "am I still bound, is there a contract, must I tell the other side their answer was late, can I accept their new offer".
Both seats call the same law layer on the same plain facts, so they cannot disagree about the law; `vf-cases-mirror.l4` asks the key questions of both in one module.
No official has a seat.
A notary appears only as a date the person gives (the day the acceptance was notarised, § 152).
**Target.**
The main compiler, build 98 or later; `check.sh` runs every module on two builds and compares the counts (section 7).
**What the encoding answers.**
Given the facts of one exchange (an offer, the answer to it, the offeror's notice that the answer was late, the offeror's answer to a new offer, and the events that can end an offer), it says on each day whether the offer is open, whether the offeror is bound by it, whether a contract exists and since when, and whether an answer counts as a new offer that the other side can still accept.
The state is the one at the end of the day; no time of day is modelled (fork F24), with one exception: an offer made to a person present counts as open on the day of the exchange (fork F28), which the seats' descriptions say.
**The readings to rule on first.**
A German-law reader should rule on these before any other:
fork F10, from which day there is a contract where the offeror delays the notice that an answer was late (the day the acceptance arrived, or the day the notice became overdue);
fork F6, whether a time for the answer runs to its arrival or to its dispatch;
fork F5, whether § 193 moves a last day that falls on a rest day, and for which kind of last day;
fork F11, how long the new offer of § 150 is open;
fork F1, what "sofort" means;
fork F28, whether an offer made to a person present is open on the day it was made.
The register is in section 5.
**Prefix and slug.**
The module prefix is `vf` (Formation).
The subject is `bgb-1896`, the sibling row's; this row is a second row of it and the subject's own `subject.json` and `SOURCE-LICENSE.md` name only §§ 187 to 218 (the proposed text for both is in the handback, not in this row).

## 2. Sources

One file per section in `../../registers/source-bundle/`: `bgb-145.txt` to `bgb-157.txt`, `bgb-186.txt` and `bgb-130.txt`, each with a `.meta.json` (15 sections; § 130 was deposited in the fix round).
Each section file was taken from the site's per-norm page on 2026-11-30, converted to one line per paragraph, and compared with the text of the same section in the XML the site offers for the whole Code; the comparison found no difference (recorded in each `.meta.json`, field `verified_how`, with the `text_sha256`).
The XML zip fetched again on 2026-11-30 has the sha256 the sibling row recorded on 2026-11-29 for its fetch (`8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3`, and `2989f06f25f0a109e4ae7f9fe7a1583722bff852b00d2fd3277aa9c2a6f00c0b` for the unpacked `BJNR001950896.xml`), and says it was built on 2026-11-20 22:00, so the Stand line of `bgb-stand.txt` (read only here) holds for these sections too: "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226".
The per-norm pages carry no Stand line of their own, so what the encoding reads is the site's reading version on 2026-11-30, not the Reichsgesetzblatt or the Bundesgesetzblatt.
None of the 15 files has a footnote: in the XML each of the 15 norms has a `fussnoten` element and all 15 are empty.
In the XML the sections next to the slice are § 144 and § 158, so no lettered section sits between § 145 and § 157.
The counting of periods and the move off a rest day use §§ 187 to 193, which the sibling row deposited in the same shared bundle (`bgb-187.txt` to `bgb-193.txt`); the encoding quotes § 193 from there in fork F5.
The first fetch took nothing but the 14 section pages of §§ 145 to 157 and 186, the site's XML for the Code, `robots.txt`, the imprint and § 5 UrhG: 18 requests, 20 seconds or more apart by the modification times of the saved files, which show gaps of 21 seconds or more (§ 186 was fetched about four minutes after the others), with the commons source-fetcher User-Agent.
In the fix round § 130 was fetched the same way: `robots.txt` (allows all), the § 130 page and the XML zip again, 22 and 23 seconds apart; the zip has the sha256 it had before (`8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3`), the text of § 130 equals the XML's text of that section ignoring white space, and its `text_sha256` is in `bgb-130.meta.json`.
Two sections that the slice cross-refers to, § 121 (the definition of "unverzüglich" for rescission) and § 128 (notarial authentication of an offer and then an acceptance), were read in the XML of the whole Code to see what they say; they are not deposited and nothing is encoded from them (coverage table).
§ 130 (Wirksamwerden der Willenserklärung gegenüber Abwesenden) was first treated the same way and was deposited when the independent review showed that forks F6, F10 and the § 153 functions rest on it; its subsections are in the coverage table.
The German is the only authoritative language; every English phrase in the modules is a gloss.

## 3. How the encoding is built

| module | what it holds | assertions |
| --- | --- | --- |
| `vf-nouns.l4` | the nouns: how a statement was made, the kinds of answer, the time the offeror set, the offer, an answer, the notice of lateness, other events, the exchange, the states of an exchange, how an offer ended, the course of an exchange, the state of a bid | 0 |
| `vj-nouns.l4`, `vj-law-fristen.l4` | copied byte for byte from the sibling row (section 10): the counting of days and the move off a rest day, §§ 187 to 193 | 0 |
| `vf-law-offer.l4` | §§ 145 to 149: bound unless excluded, the last day for an answer (§§ 147, 148 with § 193 by § 186), whether an answer reached the offeror in time, the duty to tell of a late answer and the saving of § 149 sentence 2 | 0 |
| `vf-law-reply.l4` | §§ 150 to 153: a late or changed answer as a new offer, acceptance without a declaration, the notarised contract, the offeror's death or incapacity | 0 |
| `vf-law-agreement.l4` | §§ 154 to 156: an open point, a Beurkundung agreed, a hidden disagreement, the auction; § 157 (a heading and its text, no function) | 0 |
| `vf-law-exchange.l4` | §§ 145 to 150 and 153 put together: how the first offer ended, the new offer, how it ended, and the state of the exchange on a day | 0 |
| `vf-seat-facts.l4` | builds the law layer's records from plain facts, so that the two seats cannot disagree about the law | 0 |
| `vf-seat-offeree.l4` | the offeree's 16 questions, each `@export` with an `@desc` on every input | 0 |
| `vf-seat-offeror.l4` | the offeror's 8 questions, the same | 0 |
| `vf-builders.l4` | plain facts to records, for the tests and the cases | 0 |
| `vf-tests.l4` | 98 scenarios, each with the day-by-day state worked out by hand in the comment above it | 680 |
| `vf-tests-sections.l4` | one group per rule of §§ 145 to 156, both sides of every edge | 145 |
| `vf-cases-seat.l4` | cases asked through the offeree's seat, and the questions of §§ 151 to 156 | 142 |
| `vf-cases-seat-offeror.l4` | the same facts asked through the offeror's seat | 100 |
| `vf-cases-mirror.l4` | the key questions of both seats in one module, same facts, same expected answer | 54 |
| `tests-independent.l4` | an independent author's assertions through the offeree's seat only, 1 left failing on purpose (section 14) | 370 |

The law is split along the statute's own structure; the seats call it and restate nothing.
**Which definitions carry a `@ref`.**
Counted by a script that looks for an `@ref` line between a definition and the blank line above it: 58 of this row's 70 law definitions carry one, and none of the 29 seat definitions does, because the seats restate no provision (the sibling row has the same shape: 57 of its 127 law definitions and 0 of its 34 seat definitions).
The 12 law definitions without one are helpers: `a day is given and falls on or before` (`vf-law-agreement.l4`), `a day is given and falls on` (`vf-law-agreement.l4`), `the day of the ending` (`vf-law-exchange.l4`), `the ending is a rejection` (`vf-law-exchange.l4`), `the ending is a withdrawal` (`vf-law-exchange.l4`), `the ending is the running out of its time` (`vf-law-exchange.l4`), `the ending in the other order of a tie` (`vf-law-exchange.l4`), `the state in the other order of a tie on` (`vf-law-exchange.l4`), `no in a tie only where the other order says no too` (`vf-law-exchange.l4`), `the offeree can accept in the state` (`vf-law-exchange.l4`), `the first offeror can accept the new offer in the state` (`vf-law-exchange.l4`), `a contract exists in the state` (`vf-law-exchange.l4`). Three of the tie helpers of `vf-law-exchange.l4` (`the ending in the other order of a tie`, `the state in the other order of a tie on` and `no in a tie only where the other order says no too`) carry the tie rule of fork F14, which no sentence of the Code states and which the comment above them sets out; `the offeree can accept in the state`, `the first offeror can accept the new offer in the state` and `a contract exists in the state` say what a question answers in one state and are read only by the questions, which carry the `@ref`.
`srcrefs.py check --strict` checks the `@ref`s that exist and cannot find a missing one.
`vf-tests.l4`, `vf-cases-seat.l4`, `vf-cases-seat-offeror.l4` and `vf-cases-mirror.l4` were generated from one table each (the scripts are not deposited) and edited by hand in the fix round; the generated lines are plain `#ASSERT` lines.
**The computation.**
The facts of an exchange are one `Exchange` record.
`how the first offer ended` works out, once, how the first offer ended: by an answer that is in time (an acceptance: a contract; an acceptance with changes: a new offer; a rejection: refused), by its time running out, by the offeror's withdrawal of an offer that did not bind, or by the offeror's death or incapacity where a different will is to be assumed.
Where the answer is a late acceptance or an acceptance with changes, a new offer is made on the day the answer reached the offeror, and `how the new offer ended` works out how that ended in the same way.
`the course of the exchange` holds the three results; every question reads it, so a question costs one pass over the facts, and in a tie of two events of one day (fork F14) it works out the first offer's end again and a second course for the other order (this was done after the first version of the cases module did not finish on build 98 within the 300 seconds `check.sh` allows; section 8).
**The time.**
The last day on which an answer can reach the offeror is, for a time the offeror set, that time moved by § 193 (the holidays are an input list); for an offer made to a person absent with no time set, the day the offer reached the offeree plus the days an input gives (§ 147(2)); for an offer made to a person present with no time set, the day of the exchange, where "in time" is the person's yes or no (the answer came while the exchange went on, § 147(1)).
**Dates and numbers.**
Dates are `Date day month year`.
Whole calendar days; the last day is in time; no time of day (fork F24).
A question the text does not answer returns `NOTHING` in a `MAYBE` and is asserted: a state that depends on two events on one day whose order is not known, the answer of an offer that had ended before the answer arrived, a section that is not engaged, a date the encoding needs and was not given.
A flat negative in the text, or a condition the text closes ("wenn", "sofern", "solange", "nur"), answers `JUST FALSE`.
**Inputs the seats ask.**
Both seats take the same 23 plain facts in the same order for every question that needs the whole exchange (section 6); the questions of §§ 151 to 156 take their own few.

## 4. Coverage table

Every provision in scope has a row, by sentence where a section has two, with its disposition: **encoded**, **inert** (named, and its content is not needed), **out-of-scope** (with a reason) or **deferred** (in scope and not built, with the reason).
"Law" is the module and function; "tests" is the file and group; "seats" says whether either seat asks it.

| § | provision | disposition | law, and what it says | tests | seats |
| --- | --- | --- | --- | --- | --- |
| 145 | Wer einem anderen die Schließung eines Vertrags anträgt, ist an den Antrag gebunden | encoded | offer: `the offeror is bound by the offer unless the binding was excluded`; exchange: `the offeror is bound by the offer on` | vf-tests-sections § 145; vf-tests A1, A2, A9 | both |
| 145 | es sei denn, dass er die Gebundenheit ausgeschlossen hat | encoded | the input `the offeror excluded being bound`; a withdrawal of an offer that did not bind, exchange: `the day the offer was withdrawn` (fork F13); for an offer that binds and was made to a person absent, the day is read only as far as § 130(1) sentence 2 may apply, `the withdrawal of an offer that binds may have reached the offeree before it or with it` (fork F32) | vf-tests A9 to A9h, A16a to A16n | both (the day of withdrawal is an input) |
| 146 | the offer ends when it is rejected to the offeror | encoded | exchange: `how the first offer ends by the answer and the time alone` (a rejection in time is `it was refused`) | vf-tests A8, A8b | both |
| 146 | the offer ends when it is not accepted in time under §§ 147 to 149 | encoded | exchange: `its time ran out after`; offer: `the answer reached the offeror in time` | vf-tests A2, A3 | both |
| 147(1) sentence 1 | an offer made to a person present can be accepted only at once | encoded | offer: `the answer reached the offeror in time` (for an offer to a person present with no time set the person states whether the answer came while the exchange went on, fork F1; the day of the exchange counts as open, fork F28; a withdrawal, or a death with a different will, on that day ties with the end of the exchange, fork F14); exchange: `the last day on which the offer counts as open` | vf-tests C1 to C5b, P1 to P7; vf-tests-sections § 146 with §§ 147 and 148 | both |
| 147(1) sentence 2 | the same for an offer made by telephone or another technical means from person to person | encoded | the input `how the offer was made` (fork F2) | vf-tests C1 to C6 | both |
| 147(2) | an offer made to a person absent can be accepted until the moment the offeror may expect the answer under regular circumstances | encoded | offer: `the last day on which an answer can reach the offeror` (an input period in days, forks F3, F24) | vf-tests A1, A2, A3; vf-tests-sections §§ 147 and 148 | both |
| 148 | where the offeror set a time, the acceptance can be made only within it | encoded | offer: `the last day on which an answer can reach the offeror` (a last day, or a number of days from the day the offer reached, then § 193; forks F4, F5, F6, F7) | vf-tests B1 to B6, C6 | both |
| 149 sentence 1 | a late acceptance sent so that regular carriage would have brought it in time, which the offeror had to recognise: the offeror must tell the offeree without delay | encoded | offer: `the offeror had to tell the offeree that the answer was late`, `the notice of lateness was prompt` (forks F8, F9; no duty where the notice went out before the answer arrived, no answer where it is dated that day, forks F14 and F31); exchange: `the offeror has to tell the offeree that the answer was late`, `the last day on which the notice of lateness is still prompt` (answered only where the duty exists) | vf-tests A4a to A6, A4g to A4i; vf-tests-sections § 149 | offeror; offeree sees it through the contract |
| 149 sentence 2 | if the offeror delays the notice, the acceptance counts as not late | encoded | offer: `the late acceptance counts as not late`, `the answer counts as in time` (fork F10) | vf-tests A4b, A4c, A4e | both |
| 150(1) | a late acceptance counts as a new offer | encoded | reply: `the answer is a new offer because the acceptance was late`; exchange: `the day the new offer was made` (forks F11, F12) | vf-tests A3 to A3f, A4a, A5, A6, C3 to C5b | both |
| 150(2) | an acceptance with changes counts as a rejection together with a new offer | encoded | reply: `the answer is a rejection together with a new offer because it changes the offer` | vf-tests A7, A7b | both |
| 151 sentence 1 | the contract is made by the acceptance without a declaration to the offeror, where custom does not expect one or the offeror gave it up | encoded | reply: `the day a contract is made by an acceptance without a declaration`, `a contract made by an acceptance without a declaration exists on` (fork F17) | vf-tests-sections § 151 | offeree |
| 151 sentence 2 | the time the offer ends is the offeror's will, from the offer or the circumstances | encoded | the input `the last day the offer stayed open on the offeror's will` (fork F16) | vf-tests-sections § 151 | offeree |
| 152 sentence 1 | a notarised contract, the sides not present together: the contract is made on the notarisation of the acceptance, unless otherwise provided | encoded | reply: `a notarised contract is made on` (fork F18) | vf-tests-sections § 152 | offeree |
| 152 sentence 2 | § 151 sentence 2 applies | encoded | the same input and function (fork F18) | vf-tests-sections § 152 | offeree |
| 153 | the offeror's death or incapacity before the acceptance does not prevent the contract, unless a different will is to be assumed | encoded | reply: `the offeror's death or incapacity before the acceptance leaves the contract open`; exchange: `the day the offeror's death or incapacity ended the offer` (forks F15; on the day of an answer or of an offer made to a person present, F14) | vf-tests A10 to A10i, A9m, P6; vf-tests-sections § 153 | offeree (the question); both (through the timeline) |
| 154(1) sentence 1 | until the parties agree on every point on which a party declared an agreement should be made, the contract is in doubt not made | encoded | agreement: `the contract is presumed not made because a point is open` (fork F19) | vf-tests-sections § 154(1) | offeree |
| 154(1) sentence 2 | an understanding on a single point does not bind, even if recorded | encoded | agreement: `an understanding on a single point binds` | vf-tests-sections § 154(1) | offeree |
| 154(2) | where a Beurkundung was agreed, the contract is in doubt not made until it has happened | encoded | agreement: `the contract is presumed not made until the Beurkundung has taken place` (the person says whether a Beurkundung was agreed and has taken place, fork F25) | vf-tests-sections § 154(2) | offeree |
| 155 | a hidden disagreement: what was agreed applies, if the contract would have been made without a term on the point | encoded | agreement: `what was agreed applies despite a hidden disagreement` (fork F20) | vf-tests-sections § 155 | offeree |
| 156 sentence 1 | at an auction the contract is made by the knock-down | encoded | agreement: `the state of a bid on` | vf-tests-sections § 156 | offeree |
| 156 sentence 2 | a bid lapses on a higher bid or a closing without a knock-down | encoded | agreement: `the state of a bid on` (forks F21, F29) | vf-tests-sections § 156 | offeree |
| 157 | contracts are read as good faith and custom require | inert | no function: a standard for the reader, whose results enter as the facts the person states (fork F22) | none | not asked |
| 186 | §§ 187 to 193 apply to the Frist- und Terminsbestimmungen in laws, court orders and legal acts | encoded | the hinge: offer: `the last day on which an answer can reach the offeror` counts a time the offeror set and the days of § 147(2) by the copied `vj-law-fristen.l4` | vf-tests B3, B3c; vf-tests-sections §§ 147 and 148 | through the dates |
| 187 to 193 | counting of periods and the move off a rest day | out-of-scope | deposited and encoded by the sibling row; this row copies `vj-nouns.l4` and `vj-law-fristen.l4` and calls `the last day of a period of days`, `after an event on`, `the day that counts under section 193`; §§ 189 to 192 and the age of a person are in the copy and are not called | the copy's tests are the sibling row's | not asked |
| 121 | unverzüglich defined (ohne schuldhaftes Zögern), for rescission | out-of-scope | not deposited; read in the XML, not encoded; "unverzüglich" in § 149 is an input period (fork F9) | none | not asked |
| 128 | notarial authentication of the offer and then the acceptance | out-of-scope | not deposited; § 152 refers to it for the notarisation of the acceptance, which is a date the person gives | vf-tests-sections § 152 | offeree (the date) |
| 130(1) sentence 1 | a declaration made to a person absent takes effect when it reaches them | encoded | the arrival days are inputs (`the offer reached the offeree on`, `the answer reached the other side on`); the section carries forks F6, F10 and F27 and is cited at the definitions that read them (nouns: `Offer`, `Answer`; offer: `the answer reached the offeror in time`; exchange: `the day the contract was made on the course`) | vf-tests A3, A4a to A4f, B1b | both (through the days) |
| 130(1) sentence 2 | the declaration does not take effect if a revocation reaches the other side before or at the same time | out-of-scope | not modelled: the encoding starts on the day the offer reached the offeree and takes each answer's arrival as a day the person gives. Where the withdrawal day of a binding offer to a person absent is on or before that day, every question that asks for it gives no answer (fork F32); to a person present the sentence is not applied; it is also a pointer for fork F14 | vf-tests A16a to A16n; seat cases M and N | both, as no answer |
| 130(2) | a notarised or certified declaration also takes effect when a certified copy reaches the addressee | out-of-scope | bears on § 152's notarised contract, where the day of the notarisation is a date the person gives; the encoding does not model how a notarised acceptance reaches the offeror | none | not asked |
| 130(3) | the declarant's death or incapacity after the declaration does not affect its effectiveness | inert | a pointer: the rule § 153 builds on is cited at the § 153 functions, which model a death after the offer reached the offeree; no definition computes § 130(3) ("nach der Abgabe") | vf-tests A10 to A10f; vf-tests-sections § 153 | offeree (through § 153) |
| 130(4) | the rules apply also to a declaration to an authority | out-of-scope | no authority takes part in an offer and its acceptance between two parties | none | not asked |
| 193 | the holidays at the place of the declaration | out-of-scope | which days are public holidays at a place (the Länder differ) is an input list; no calendar of holidays is built in | vf-tests B2, B2b, B5; vf-tests-sections §§ 147 and 148 | both (the list) |
| 130, 145 to 157, 186 | footnotes of the deposited sections | out-of-scope | none of the 15 section files has a footnote; the `fussnoten` element of each of the 15 norms in the XML is empty | none | not asked |
| 147(2), 148 | the time of day at which an answer must arrive (Zeitpunkt; an offeror's deadline fixed at an hour) | deferred | in scope and not built: days are whole calendar days and the state is read at the end of a day (fork F24); an hour named by the offeror, and the order of two events on one day (fork F14), are the cost | none | not asked |
| 153 | the offeree's death or incapacity | out-of-scope | the section names the offeror's death or incapacity only; nothing in §§ 145 to 157 says what the offeree's does | none | not asked |
| 145 | the offeror's revocation of an offer before it reaches the offeree | out-of-scope | governed by § 130(1) sentence 2 (deposited in the fix round); not modelled, and where a withdrawal day of a binding offer to a person absent is on or before the day the offer reached, the questions give no answer (fork F32) | see the row of § 130(1) sentence 2 | see that row |
| transitional law | which text of §§ 145 to 157 governs an offer made before the present text | out-of-scope | the encoding applies today's text to every date; the deposited material does not say when these sections took their present wording | none | both |
| 145 to 157 | other law on how contracts are made (§§ 158 to 163 conditions and terms, the rules on declarations of intent, rescission, withdrawal rights of consumers, electronic commerce) | out-of-scope | outside the slice; the encoding takes the facts it needs as inputs | none | not asked |

**Counts by disposition:** encoded 25, inert 2, out-of-scope 12, deferred 1 (40 rows).
**What the dispositions leave out.**
The encoding has no function for an offeree's death or incapacity (§ 153 names the offeror's only).
How far the exchange is followed after a new offer (one round, and what is not modelled for the new offer) is fork F23's, and only there.
A time set inside the late answer itself (the new offer "stands until the 20th") is not modelled.

## 5. Fork register

The register is `registers/fork-register.json` (32 entries, validated against the `fork-register` schema, section 7); this section is generated from it, so the two cannot differ.
Every taken reading below is **taken by Claude (on 2026-11-30, except F30 on 2026-12-02 and F14, F31 and F32 on 2026-12-05), no domain expert has reviewed it**.
"Hand calculation, not run" marks a figure for another reading that the code has no switch for, so no test runs it.
Each heading is the question the fork settles, one plain line; it is the first note of the entry in the register (the schema has no title field), and `Where` names the definition the fork sits at.
The brief for this slice listed telephone and video calls as "present" among the likely forks; the text of § 147(1) sentence 2 itself settles the telephone and covers a video call, so the fork (F2) is the live exchange of typed messages and the like.

### F1: What does "sofort" mean for an offer made to a person present?

Provisions: BGB § 147(1).
Where: `vf-nouns.l4`, `Answer`.
The text: "(1) Der einem Anwesenden gemachte Antrag kann nur sofort angenommen werden. Dies gilt auch von einem mittels Fernsprechers oder einer sonstigen technischen Einrichtung von Person zu Person gemachten Antrag."

- **sameExchange** (taken): "Sofort" means while the exchange in which the offer was made goes on: an answer in the same conversation, or the same meeting, is at once; an answer after the call has ended, even a minute later, is not.
- **aShortPauseInTheExchange** (live): "Sofort" is shorter than the exchange: only an answer that follows the offer with no pause to think, even inside a conversation that goes on, is at once.
- **withoutCulpableDelay** (live): "Sofort" allows the time a reasonable person needs to answer, even a little after the call ended, as the Code's other word for haste, "unverzüglich", does elsewhere.

Taken: **sameExchange**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text says only "sofort". The Code uses a second word, "unverzüglich", in § 149 sentence 1 (and in § 121 of the same Code, which is not deposited), so "sofort" is not read as "unverzüglich": the third reading is the one the choice of two words argues against. Between the first two the text gives no measure, and the encoding needs one the person can state: whether the answer came while the exchange went on is a fact (`the answer came while the exchange of the statement it answers was going on`, a yes or no the person gives), so any of the three readings can be applied by the person who states it, and the law layer then gives "in time" exactly when the person says yes. No time of day is modelled (fork F24).
Divergence: observable; status: open.
Witness: vf-tests.l4 C1 (an answer in the call: contract on 3 March), C3 (the same acceptance by e-mail that evening: not at once, a new offer from 3 March), C5 and C5b (a late acceptance by a later call, answered or not in that call).
Witness: vf-tests-sections.l4, the group of § 146 with §§ 147 and 148 (answers to a telephone offer: during the exchange or after it).
Note: The yes or no is the person's: the encoding does not decide where the exchange ended. A person who holds the second reading answers no for an answer that came a little way into the call, and a person who holds the third answers yes for a call-back a minute later.
Note: Hand calculation, not run: under withoutCulpableDelay the e-mail of C3 might be at once; the encoding would then give a contract on 3 March, the day of the e-mail, instead of a new offer; the code has no switch, because the fact is the person's.
Delegated to: `Answer`'s `the answer came while the exchange of the statement it answers was going on`.

### F2: Which technical means make an offer one made to a person present?

Provisions: BGB § 147(1) sentence 2; BGB § 147(2).
Where: `vf-nouns.l4`, `How a statement was made`.
The text: "(1) Der einem Anwesenden gemachte Antrag kann nur sofort angenommen werden. Dies gilt auch von einem mittels Fernsprechers oder einer sonstigen technischen Einrichtung von Person zu Person gemachten Antrag."

- **bothTakePartAtOnce** (taken): An offer is made to a person present when it is made face to face or by telephone or another technical means from person to person, with both sides taking part at the same time: a video call counts, and so does a live exchange of typed messages where both are at their screens; a message left for later reading does not.
- **onlyVoiceAndLikeDevices** (live): Only a telephone, a video call and a device like them is "von Person zu Person": a live exchange of typed messages is an offer to a person absent.

Taken: **bothTakePartAtOnce**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text names the telephone and "eine sonstige technische Einrichtung von Person zu Person"; it does not name a video call or a live chat. A video call is a device from person to person by any reading; a live exchange of typed messages is the doubtful case. The encoding leaves it to the person: the question's description says what the two choices mean (both sides taking part at the same time) and the person chooses.
Divergence: observable; status: open.
Witness: vf-tests.l4 C1 to C6 (a telephone offer), A1 to A10 (a letter offer).
Note: The brief expected this to be a fork on the telephone and video calls; the text itself settles the telephone (sentence 2 names it) and covers a video call by "sonstige technische Einrichtung von Person zu Person"; what remains open is the live exchange of typed messages and the voice message.
Note: A voice message or an e-mail read later is an offer to a person absent on every reading.
Delegated to: `Offer`'s `how the offer was made`.

### F3: How long is "unter regelmäßigen Umständen", and is the expected day itself in time?

Provisions: BGB § 147(2); BGB § 186; BGB § 187(1); BGB § 188(1).
Where: `vf-nouns.l4`, `Offer`.
The text: "(2) Der einem Abwesenden gemachte Antrag kann nur bis zu dem Zeitpunkt angenommen werden, in welchem der Antragende den Eingang der Antwort unter regelmäßigen Umständen erwarten darf."

- **anInputPeriodInDays** (taken): "Unter regelmäßigen Umständen" is a standard the text does not measure: the person gives the number of days after the offer reached the offeree by which the offeror could expect the answer to reach them; the encoding counts them by § 187(1) and § 188(1) and treats the last of them as the last day on which the answer is in time.
- **theDayBeforeTheExpectedDay** (live): The answer must reach the offeror before the moment the offeror may expect it: an answer arriving on the expected day is already too late.
- **theExpectedMomentIsATimeOfDay** (live): The text speaks of a Zeitpunkt, a moment: an answer arriving on the expected day after the moment is late, so the time of day decides on that day.

Taken: **anInputPeriodInDays**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text leaves the standard open, and three decisions are the encoder's. (1) The period is an input in days (`days after the offer reached the offeree within which the offeror may expect an answer`), because the person can state a figure and the Code gives none. (2) The figure is turned into a day by §§ 187(1) and 188(1) as arithmetic, not as law that § 186 imposes: § 186 reaches the Frist- und Terminsbestimmungen of statutes and legal acts, the § 147(2) day is a moment the Code's own standard fixes, and §§ 187(1) and 188(1) are the Code's only way of counting days after an event, so the encoding borrows them to say which calendar day a figure of days leads to; the same view of the day is why § 193, which moves a day by a rule of law and not by counting, is not extended to it (fork F5: counting is borrowed, moving is not, and the reason for each is the one that fork gives). (3) The expected day itself is in time: "bis zu dem Zeitpunkt" is read as up to the end of that day, because no time of day is modelled (fork F24).
Divergence: observable; status: open.
Witness: vf-tests.l4 A1 (the acceptance reaches on the expected day, 9 March: in time), A2 (no answer: open through 9 March, lapsed from 10 March), A3 (one day after the expected day: late).
Witness: vf-tests-sections.l4, the group of §§ 147 and 148 (2 March + 7 = 9 March; 25 February + 7 = 4 March; 28 December 2026 + 7 = 4 January 2027).
Note: Hand calculation, not run: under theDayBeforeTheExpectedDay the acceptance of A1, reaching on 9 March, would be late and would be a new offer from 9 March; the code has no switch for it.
Note: The standard varies with the means and the parties (a letter between businesses, an e-mail between consumers); the person's figure carries all of that.
Note: The review asked that F3 and F5 be consistent, and they are in this sense: neither extends § 186 to the § 147(2) day as a rule of law. F3 borrows the arithmetic of §§ 187(1) and 188(1) to turn the person's figure of days into a calendar day, and F5 does not move that day by § 193. A reader who holds that § 186 reaches the § 147(2) day applies § 193 as well, which is F5's movedForEveryLastDay reading.
Delegated to: `Offer`'s `days after the offer reached the offeree within which the offeror may expect an answer`.

### F4: From which event does a number of days the offeror set begin to run?

Provisions: BGB § 148; BGB § 187(1); BGB § 188(1).
Where: `vf-law-offer.l4`, `the last day on which an answer can reach the offeror`.
The text: "Hat der Antragende für die Annahme des Antrags eine Frist bestimmt, so kann die Annahme nur innerhalb der Frist erfolgen."

- **fromTheDayTheOfferReachedTheOfferee** (taken): A number of days the offeror set ("binding for 14 days") is counted from the day the offer reached the offeree: that is the event the offeree can state, and § 187(1) leaves that day out.
- **fromTheDayWrittenOnTheOffer** (live): The days run from the date the offeror wrote on the offer or sent it: the offeror's own act is the event the words "binding for 14 days" most naturally point to.

Taken: **fromTheDayTheOfferReachedTheOfferee**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: § 148 does not say from what event a period the offeror set runs; § 187(1) needs an event. The offeree's seat asks the person for facts the person can state, and the day the offer reached them is one; the offeror's seat counts from the day the offer reached the other side. A person who holds the other reading gives the last day as a date instead (the input `the last day the offeror set for my answer`).
Divergence: observable; status: open.
Witness: vf-tests.l4 B3, B3b, B3c (14 days from 2 March: 16 March; 10 days from 4 March: Saturday 14 March, moved to Monday 16 March).
Witness: vf-tests-sections.l4, the group of §§ 147 and 148 (a number of days set: 2 March + 14 = 16 March, 4 March + 10 = 14 March then 16 March, 2 March + 5 = 7 March then 9 March, 2 March + 3 = 5 March).
Note: Hand calculation, not run: for an offer dated Friday 27 February that reached the offeree on Monday 2 March, 14 days from the date on the offer end on 13 March (27 + 14 = 41, less 28 days of February); from the day it reached, on 16 March: three days apart.

### F5: Does § 193 move the last day for the answer, and which last day?

Provisions: BGB § 148; BGB § 186; BGB § 193; BGB § 147(2).
Where: `vf-law-offer.l4`, `the last day on which an answer can reach the offeror`.
The text: "Ist an einem bestimmten Tage oder innerhalb einer Frist eine Willenserklärung abzugeben oder eine Leistung zu bewirken und fällt der bestimmte Tag oder der letzte Tag der Frist auf einen Sonntag, einen am Erklärungs- oder Leistungsort staatlich anerkannten allgemeinen Feiertag oder einen Sonnabend, so tritt an die Stelle eines solchen Tages der nächste Werktag."

- **movedForATimeTheOfferorSetButNotForTheExpectedDay** (taken): § 193 applies to a day or a period the offeror set (an acceptance is a Willenserklärung to be made on that day or within that period) and to nothing else: the day computed from § 147(2) is a Zeitpunkt of the Code's own standard, fixed by the person's figure of days, and is not moved.
- **neverMoved** (live): § 193 does not apply to an acceptance, because the acceptance must reach the offeror, and § 193 speaks of a declaration "abzugeben", not one to reach (fork F6): the last day stays on a Saturday.
- **movedForEveryLastDay** (live): § 193 moves the day of § 147(2) too: § 186 brings §§ 187 to 193 together to every Frist- und Terminsbestimmung in a law or legal act, so the day that counts is moved wherever it falls on a rest day, and the encoding's borrowing of §§ 187(1) and 188(1) for the same day (fork F3) is then not by analogy but by § 186, the same footing as § 193.

Taken: **movedForATimeTheOfferorSetButNotForTheExpectedDay**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Three arguments for withholding § 193 from the § 147(2) day, and one tension. (1) The text of § 193 fits an acceptance within a period the offeror set: a declaration (Willenserklärung) to be made on a day or within a period, § 186 putting acts of this kind under §§ 187 to 193; there is no such declaration due "an einem bestimmten Tage" under § 147(2), only the moment the Code lets the offeror expect an answer. (2) The person's figure for "unter regelmäßigen Umständen" already reflects the rest days: the post does not carry on a Sunday, and a person who gives 7 days for a letter has thought of the weekend, so moving the day again past a Saturday or Sunday would count the rest days twice. (3) § 193 is a rule that moves a day by law, while §§ 187(1) and 188(1) are borrowed only to turn a figure of days into a calendar day (fork F3). The tension: § 193 says the declaration is to be made ("abzugeben") on the day, while fork F6 reads the time as running to arrival; the neverMoved reading states that tension as its own best case. The public holidays are an input (they differ by Land): the encoding moves a day only past the Saturdays, Sundays and the holidays the person gives, and which place's holidays count is fork F26.
Divergence: observable; status: open.
Witness: vf-tests.l4 B1, B1b (Saturday 14 March set: the last day is Monday 16 March), B2 and B2b (Friday 1 May 2026 a holiday: Monday 4 May; with no holiday given: 1 May), B4 (a Sunday), B5 (a Saturday followed by a holiday Monday: Tuesday 17 March), B6 (a weekday: no move).
Witness: vf-tests-sections.l4, the group of §§ 147 and 148 (Easter: Sunday 5 April with Good Friday and Easter Monday given: Tuesday 7 April; 7 February 2026 + 7 = Saturday 14 February, not moved).
Witness: vf-cases-seat.l4, cases F, F2, F3.
Note: Hand calculation, not run: under neverMoved the answer of B1 reaching Monday 16 March would be late (the last day stays Saturday 14 March); under movedForEveryLastDay the day of A-cases that falls on a Saturday or Sunday would move too: 7 February 2026 + 7 = Saturday 14 February would become Monday 16 February.
Note: The day is moved by the copied module vj-law-fristen.l4 (`the day that counts under section 193`), which treats the Saturday and Sunday as rest days and takes the public holidays as an input; its own forks are the sibling row's, not recorded here.
Note: Which place's holidays count under § 193 ("am Erklärungs- oder Leistungsort") is fork F26; whether § 193 applies at all to the § 147(2) day is this fork; the two forks are independent.

### F6: Does a time for the answer run to its arrival or to its dispatch?

Provisions: BGB § 146; BGB § 148; BGB § 149.
Where: `vf-law-offer.l4`, `the answer reached the offeror in time`.
The text: "Hat der Antragende für die Annahme des Antrags eine Frist bestimmt, so kann die Annahme nur innerhalb der Frist erfolgen."

- **theAnswerMustReachTheOfferor** (taken): The time the offeror set, and the time of § 147(2), run to the arrival of the answer ("Eingang"): an acceptance is a declaration to a person absent, which takes effect when it reaches them (§ 130(1) sentence 1), and § 146 asks that it be accepted "diesem gegenüber ... rechtzeitig".
- **theAnswerMustBeSent** (live): The time set runs to the dispatch of the answer: "die Annahme kann nur innerhalb der Frist erfolgen" asks only that the acceptance be made within it, as § 193 asks only that a declaration be made.

Taken: **theAnswerMustReachTheOfferor**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: § 130(1) sentence 1 says a declaration made to a person absent takes effect in the moment it reaches them, and an acceptance not yet effective is no acceptance in time. § 149 treats an acceptance that arrives late as late, whatever the day it was sent, and gives the offeror a duty only where regular carriage would have brought it in time: that section would have nothing to do if the time ran to dispatch. § 147(2) speaks of the "Eingang der Antwort". For a time the offeror set (§ 148) the text says only "erfolgen", and § 193 speaks of a declaration to be made ("abzugeben"), which is the best case for the other reading.
Divergence: observable; status: open.
Witness: vf-tests.l4 A3 and B1b (an acceptance sent in time and reaching late is late).
Note: Hand calculation, not run: under theAnswerMustBeSent the acceptance of B1b, sent on Friday 13 March against a last day of Monday 16 March, would be in time although it reached the offeror on Tuesday 17 March; § 130(1) sentence 1 and § 149 both measure the acceptance at arrival, so the contract would still be dated from 17 March, after a last day it was said to meet. The code has no switch for this reading.

### F7: Does a time the offeror set override "nur sofort" for an offer made to a person present?

Provisions: BGB § 147(1); BGB § 148.
Where: `vf-law-offer.l4`, `the last day on which an answer can reach the offeror`.
The text: "(1) Der einem Anwesenden gemachte Antrag kann nur sofort angenommen werden. Dies gilt auch von einem mittels Fernsprechers oder einer sonstigen technischen Einrichtung von Person zu Person gemachten Antrag."

- **theTimeSetGoverns** (taken): Where the offeror set a time, it governs an offer made to a person present as well: the offeror has said how long the offer stays open, and § 148 says the acceptance can be made only within that time.
- **presentOffersAreAlwaysAtOnce** (live): An offer made to a person present can be accepted only at once, whatever the offeror then said about a time: § 147(1) has no exception.

Taken: **theTimeSetGoverns**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: § 147 is headed Annahmefrist and sets what holds where the offeror has said nothing; § 148 is the offeror's own say. Where an offeror says "I hold this open until Friday" in a conversation, reading § 147(1) as overriding it would make the sentence meaningless. The text does not say which section yields; the encoding lets the time set govern.
Divergence: observable; status: open.
Witness: vf-tests.l4 C6 (a telephone offer with Friday 20 March set, a letter of acceptance reaching Wednesday 18 March: in time, contract on 18 March).
Witness: vf-tests-sections.l4, the group of §§ 147 and 148 (a telephone offer with Saturday 14 March set: Monday 16 March).
Note: Hand calculation, not run: under presentOffersAreAlwaysAtOnce the letter of C6 would be late and a new offer from 18 March through 25 March.

### F8: Who decides that the offeror had to recognise the delay, and does § 149 reach a changed acceptance?

Provisions: BGB § 149 sentence 1.
Where: `vf-law-offer.l4`, `the offeror had to tell the offeree that the answer was late`.
The text: "Ist eine dem Antragenden verspätet zugegangene Annahmeerklärung dergestalt abgesendet worden, dass sie bei regelmäßiger Beförderung ihm rechtzeitig zugegangen sein würde, und musste der Antragende dies erkennen, so hat er die Verspätung dem Annehmenden unverzüglich nach dem Empfang der Erklärung anzuzeigen, sofern es nicht schon vorher geschehen ist. Verzögert er die Absendung der Anzeige, so gilt die Annahme als nicht verspätet."

- **aFactTheOfferorCouldTellAndAnAcceptanceWithoutChanges** (taken): "Musste der Antragende dies erkennen" is a yes or no the person states (could the offeror tell, from the answer, its envelope or its postmark, that it was sent in time); the section covers an acceptance with a sending day, not one with changes (§ 150(2) calls that a rejection and a new offer); the day it was sent is read.
- **anAcceptanceWithChangesToo** (live): An answer with changes also falls under § 149, because it too is a declaration sent late: the offeror must tell the offeree, and sentence 2 treats it as not late.

Taken: **aFactTheOfferorCouldTellAndAnAcceptanceWithoutChanges**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: "Musste erkennen" is a standard of what the offeror was bound to see; the person states the result. § 150(2) names an acceptance with changes a rejection together with a new offer, so it is not an "Annahme" in the sense of § 149; the encoding applies § 149 to an acceptance only. Where the person gives no day the answer was sent, the encoding uses the day it arrived (the question's description asks for the day) and § 149 then does not apply, because regular carriage cannot be shown to have been in time.
Divergence: observable; status: open.
Witness: vf-tests.l4 A4a to A4f, A5 (not recognisable), A6 (sent one day too late for regular carriage).
Witness: vf-tests-sections.l4, the group of § 149 sentence 1 (each condition failing on its own).
Note: Hand calculation, not run: under anAcceptanceWithChangesToo the changed answer of A7b, reaching late, would be treated as not late if the notice were delayed; it would still be a rejection with a new offer (§ 150(2)).
Delegated to: `Notice of lateness`'s `the offeror had to recognise that the answer was sent in time`.

### F9: How soon must the offeror's notice go out to be "unverzüglich"?

Provisions: BGB § 149 sentence 1; BGB § 149 sentence 2.
Where: `vf-nouns.l4`, `Notice of lateness`.
The text: "Ist eine dem Antragenden verspätet zugegangene Annahmeerklärung dergestalt abgesendet worden, dass sie bei regelmäßiger Beförderung ihm rechtzeitig zugegangen sein würde, und musste der Antragende dies erkennen, so hat er die Verspätung dem Annehmenden unverzüglich nach dem Empfang der Erklärung anzuzeigen, sofern es nicht schon vorher geschehen ist. Verzögert er die Absendung der Anzeige, so gilt die Annahme als nicht verspätet."

- **anInputPeriodInDays** (taken): "Unverzüglich nach dem Empfang" is an input period: the number of days after the answer reached the offeror within which a notice still counts as prompt; a notice sent on or before the last of them is prompt, one sent later delays the notice, and one sent before the answer arrived is prompt ("sofern es nicht schon vorher geschehen ist").
- **aJudgmentOfTheOfferorsConduct** (live): Whether the notice was prompt is a yes or no the person states: the Code's standard of haste is not a number of days.

Taken: **anInputPeriodInDays**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text gives no number. The brief asks for such standards to be inputs with a fork, and a period of days lets the encoding show the edge: the notice of A4d, sent on the last prompt day, and of A4e, sent a day later, give different answers. The person's figure carries the standard; the Code defines "unverzüglich" in § 121(1) for rescission ("ohne schuldhaftes Zögern"), a section that is not deposited and is not encoded here.
Divergence: observable; status: open.
Witness: vf-tests.l4 A4a (notice 12 March: prompt), A4d (13 March, the last prompt day: prompt), A4e (14 March: delayed), A4f (9 March, before the answer arrived: prompt).
Witness: vf-tests-sections.l4, the group of § 149: was the notice prompt?.
Witness: vf-tests.l4 A4f and A4g, vf-tests-sections.l4 § 149 sentence 1 (a notice sent on 9 March, before the answer reached the offeror on 10 March: no duty and no deadline; sent on 10 March, the day it reached: no answer), vf-cases-seat-offeror.l4 cases C3 and L.
Note: Hand calculation, not run: with 2 days in place of 3 the notice of A4d, sent 13 March, would be a day late: the acceptance would count as not late and the contract would be made on 10 March.
Note: The notice deadline (`the last day on which the notice of lateness is still prompt`) is answered only where § 149 sentence 1 puts the duty on the offeror; elsewhere the text sets none and the answer is NOTHING (found by the independent review: the first version answered a date for an acceptance in time and for a rejection).
Note: § 149 sentence 1 ends "sofern es nicht schon vorher geschehen ist": a notice that went out before the answer reached the offeror needs no second one, so there is no duty and no deadline (found by the second review; the first version answered yes and a date). A notice dated the day the answer reached the offeror may have gone out before the receipt ("vorher") or after it: with no time of day, the duty and the deadline get no answer (forks F14 and F31). The first three fix rounds read it as after the receipt.
Note: How early a notice may be and still count as already given ("schon vorher") is a separate fork, F31: the text sets no lower bound, and the row takes any day before the receipt, so a notice dated before the acceptance was even sent also removes the duty.
Delegated to: `Notice of lateness`'s `days after receipt within which a notice still counts as prompt`.

### F10: From which day is there a contract when the offeror delays the notice?

Provisions: BGB § 149 sentence 2; BGB § 146.
Where: `vf-law-offer.l4`, `the late acceptance counts as not late`.
The text: "Verzögert er die Absendung der Anzeige, so gilt die Annahme als nicht verspätet."

- **theContractIsMadeWhenTheAcceptanceArrived** (taken): The acceptance "gilt als nicht verspätet": it counts as having been in time, so the contract is made on the day it arrived, even though the offeror's delay only shows later.
- **theContractIsMadeWhenTheNoticeBecomesLate** (live): The fiction is set off by the offeror's delay in sending the notice, so the contract is made only on the day the notice became overdue: until then the late acceptance is a new offer the offeror can still accept.

Taken: **theContractIsMadeWhenTheAcceptanceArrived**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The effect of a fiction is that what it covers is treated as it would be if the fiction's condition held from the start: an acceptance that counts as not late is an acceptance in time, and an acceptance in time makes the contract when it arrives (§ 146, §§ 147 to 149). The state of the exchange is computed from the facts as they stand, the day of the notice included, so the state on 10 March says "contract" although on 10 March itself nobody could yet know the notice would be delayed. The alternative would put the day of the contract at the day the notice became overdue. An acceptance takes effect when it reaches the offeror (§ 130(1) sentence 1), so the contract dates from the arrival day on the reading that the fiction makes the acceptance one in time.
Divergence: observable; status: open.
Witness: vf-tests.l4 A4b, A4c, A4e (the contract from the day the acceptance arrived, 10 March), against A4a, A4d, A4f (a prompt notice: a new offer, no contract).
Witness: vf-cases-seat.l4 case D, vf-cases-mirror.l4 (both seats agree).
Note: Hand calculation, not run: under theContractIsMadeWhenTheNoticeBecomesLate the contract of A4b would be made on 14 March, the day after the last prompt day, 13 March (10 + 3 = 13); from 10 March through 13 March the exchange would be a new offer open to the offeror, who could accept it and make the contract himself.
Note: A consequence the review asked to be said: for an acceptance sent in time for regular carriage but arriving after the last day (sent 6 March, arriving 12 March, last day 9 March, no notice), the state is `the offer is open to the offeree` on 10 and 11 March, because the contract is dated from the arrival day, 12 March. `can I still accept the offer on a day` therefore answers yes on those days. It is no invitation to send a fresh acceptance: the acceptance is already on its way and is the one that makes the contract. The seat's @desc says so.

### F11: How long is the new offer of § 150 open, and is it open for immediate acceptance only?

Provisions: BGB § 150(1); BGB § 150(2); BGB § 147; BGB § 145.
Where: `vf-law-exchange.l4`, `the last day on which the new offer counts as open`.
The text: "(1) Die verspätete Annahme eines Antrags gilt als neuer Antrag."

- **anOfferLikeAnyOther** (taken): The new offer is an offer like any other: made to a person present or absent as the late answer was given, open for the time § 147 gives (an input period for a person absent), binding on the person who made it (§ 145) as the answer did not exclude being bound.
- **openForImmediateAcceptanceOnly** (live): The new offer is open only for immediate acceptance: it is a late reply, and the first offeror has already shown by their time that they wanted an answer by then; they may take it or leave it at once.

Taken: **anOfferLikeAnyOther**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The section says the late acceptance "gilt als neuer Antrag" and nothing about how long it stays open: so the same sections that govern an offer govern it. Whether it is open "nur sofort" depends on whether it was made to a person present (a late call: yes, by § 147(1)) or absent (a letter: until the day the first offeror could be expected to answer). The encoding takes the way the late answer was given as the way the new offer was made, and an input period (`days after the new offer reached the first offeror within which an answer may be expected`) for the person absent.
Divergence: observable; status: open.
Witness: vf-tests.l4 A3, A3b, A3c, A3d, A3e (a late letter: open 7 days; accepted in time, one day too late, on the last day, refused), C3 and C4 (a telephone offer accepted by e-mail or letter), C5 and C5b (a late acceptance by call: open only during the call).
Witness: vf-cases-seat.l4 cases C, C2, G, H; vf-cases-mirror.l4.
Note: Hand calculation, not run: under openForImmediateAcceptanceOnly the new offer of A3, made on 13 March by letter, would have lapsed at the end of 13 March, and the acceptance of A3b on 19 March would not make a contract.
Note: A time set in the late answer itself ("this offer stands until the 20th") is not modelled: the new offer has the input period only.

### F12: Is an answer that reaches an offer already withdrawn, or lapsed with the offeror's death, a new offer?

Provisions: BGB § 150(1); BGB § 146; BGB § 145; BGB § 153.
Where: `vf-law-exchange.l4`, `the day the new offer was made given the end of the first offer`.
The text: "(1) Die verspätete Annahme eines Antrags gilt als neuer Antrag."

- **nothingWhenTheOfferHadAlreadyEnded** (taken): Where the first offer ended by the offeror's withdrawal, or by the offeror's death or incapacity, before the answer arrived, the text does not say whether that answer is a new offer: NOTHING.
- **alwaysANewOffer** (live): An answer that comes to an offer that has ended is a "verspätete Annahme" like any other and makes a new offer.

Taken: **nothingWhenTheOfferHadAlreadyEnded**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: § 150(1) speaks of a late acceptance of an offer; an offer that was withdrawn or lapsed with the offeror's death is not an offer that can be accepted late. § 146 says the offer "erlischt" in the cases it names, withdrawal not among them (that comes from § 145). The encoding does not extend § 150(1) to these cases.
Divergence: observable; status: open.
Witness: vf-tests.l4 A9b (withdrawn before the acceptance arrived: no contract), A10 (the offeror's death with a different will: no contract); vf-cases-seat.l4 case J2 (does the answer count as a new offer: no answer).
Note: Hand calculation, not run: under alwaysANewOffer the acceptance of A9b, reaching on 9 March, would be a new offer from 9 March through 16 March.
Note: F12 is about an acceptance that arrives after the offer ended. A rejection is never a new offer, because § 150 speaks of an Annahme: `the answer counts as a new offer` is JUST FALSE for a rejection whatever happened to the first offer (case A9l, and A9i for the tie). The second fix round's NOTHING for a rejection in A9i applied this doubt to a case where it cannot arise, and was changed (NOTES section 17 item 2).
Note: The row's answers after an offer ended by withdrawal, or by death with a different will, are no on the contract, also where the first offeror then accepts an answer as if it were a new offer: `the answer counts as a new offer` has no answer there, and under alwaysANewOffer there would be a contract. The ties of fork F14 take the row's answers for the order in which the event came first.

### F13: What is an offer whose binding the offeror excluded, and how does the offeror get out of it?

Provisions: BGB § 145.
Where: `vf-law-exchange.l4`, `the day the offer was withdrawn`.
The text: "Wer einem anderen die Schließung eines Vertrags anträgt, ist an den Antrag gebunden, es sei denn, dass er die Gebundenheit ausgeschlossen hat."

- **anOfferThatCanBeWithdrawnUntilTheAnswerArrives** (taken): An offer whose binding was excluded is still an offer: the offeror is not bound, and may withdraw it until the acceptance arrives; an acceptance in time with no earlier withdrawal makes the contract.
- **anInvitationToMakeOffers** (live): A statement that excludes being bound is not an offer but an invitation to make offers: the "acceptance" is itself an offer, and a contract needs the first speaker's acceptance of it.
- **nothingBecauseTheTextIsSilent** (live): § 145 says only that the offeror is not bound where they excluded being bound; how an offeror who is not bound gets out of the offer (a revocation) lies outside §§ 145 to 157, so the text does not say whether a timely acceptance of such an offer forms a contract: NOTHING. The independent test author took this reading for case I3 and, after reading fork F13, leaned to the taken reading.

Taken: **anOfferThatCanBeWithdrawnUntilTheAnswerArrives**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The sentence presupposes an offer ("Antrag") even where the offeror "die Gebundenheit ausgeschlossen hat": the exception takes away the binding, not the offer. The text is silent on how an offeror who is not bound gets out: the encoding reads a withdrawal that came before the answer (an input day) as ending the offer, a withdrawal of an offer that binds as having no effect (but gives no answer where the offer was made to a person absent and the withdrawal is dated on or before the day it reached them, fork F32), and a withdrawal on the day the answer arrived as unknown, because no time of day is modelled (fork F14).
Divergence: observable; status: open.
Witness: vf-tests.l4 A9 (not bound, accepted in time: contract), A9b, A9c, A9d, A9e, A9f (withdrawals before, on and after the day of the acceptance; a withdrawal of an offer that binds).
Witness: vf-cases-seat.l4 case I; vf-tests-sections.l4 § 145.
Witness: tests-independent.l4 I3 (expected NOTHING, the encoding answers JUST TRUE): the one assertion of that file declared as an expected failure in check.sh and encoding.json.
Note: Hand calculation, not run: under anInvitationToMakeOffers the acceptance of A9, reaching on 9 March, would be a new offer from 9 March, and there would be no contract until the offeror accepted it.
Note: The tester's reading nothingBecauseTheTextIsSilent has no twin function; the assertion is left failing on purpose and declared.
Note: § 130(1) sentence 2 (a withdrawal reaching a person absent before the offer or together with it keeps the offer from taking effect, binding or not) is not modelled. For an offer that binds and was made to a person absent, a withdrawal dated on or before the day the offer reached gets no answer from any question that asks for the day (fork F32); on an offer made to a person present a withdrawal of a binding one is given no effect (§ 145), whatever its day. A withdrawal of an offer that does not bind, dated on or before that day, is read like a withdrawal of any other day, with the ties of fork F14 on the day itself: the contract questions then say no only where no order gives a contract, but the state can read withdrawn where the sentence would say that no offer took effect.

### F14: Which comes first when two things happen on one day?

Provisions: BGB § 145; BGB § 146; BGB § 147(1); BGB § 149 sentence 1; BGB § 153.
Where: `vf-law-exchange.l4`, `how the first offer ended given the answer and the time`.
The text: "Das Zustandekommen des Vertrags wird nicht dadurch gehindert, dass der Antragende vor der Annahme stirbt oder geschäftsunfähig wird, es sei denn, dass ein anderer Wille des Antragenden anzunehmen ist."

- **definiteOnlyWhereEveryOrderAgrees** (taken): Where two events fall on one day and neither the text nor the facts give their order, a question is answered only where every order gives the same answer; otherwise there is no answer.
- **theAnswerBeatsADeathOfItsDay** (live): A death or incapacity on the day the answer arrives comes after it, because § 153 speaks of one "vor der Annahme" and a day is not before itself: an acceptance of that day makes the contract. Every version of this row before the fourth fix round took this.
- **theOfferorFirstOnTheSameDay** (live): On one day the withdrawal, or the death or incapacity, takes effect first: the offeror's side beats the answer.
- **theAnswerFirstOnTheSameDay** (live): On one day the answer takes effect first: an acceptance makes the contract.

Taken: **definiteOnlyWhereEveryOrderAgrees**, taken by Claude 2026-12-05, no domain expert has reviewed it.
Why: No time of day is modelled (fork F24), so two things on one day have no order, and the deposited sections give none: § 153 speaks of a death "vor der Annahme" without saying how a death and an acceptance of one day are ordered; §§ 145 and 146 say nothing of the order of a withdrawal and an answer; § 147(1) ends an offer made to a person present with the exchange, so an event of that day may fall before that end or after it. A definite answer the days do not support is what this reading avoids. Its cost is that a person who knows the order cannot tell the encoding, which takes days only, and gets no answer.
Divergence: observable; status: open.
Witness: vf-tests.l4 A9c, A9i, A9j, A9k, A9m (with the control A9m2), A9n, A9o, A10c, A10g, A10h, A10i, P1 to P7 (with the controls P1c to P4c and P6c).
Witness: vf-cases-seat.l4 cases I2, I3, K and L; vf-cases-seat-offeror.l4 cases K and L.
Note: Which pairs tie: a withdrawal, or a death or incapacity with a different will of the offeror, against (a) the answer to the offer arriving that day; (b) the end of the exchange in which an offer made to a person present with no time set could be accepted, whether no answer came, or one came by a later call or message that day or on a later day; and (c) each other. Where the offer's time is a calendar day and no answer arrived on that day, there is no tie: the offer lasts to the end of that day, so the event came first. A death or incapacity without a different will ties with nothing (§ 153, first clause). The notice of lateness and the receipt of the late answer on one day are fork F31.
Note: How a question is answered in a tie. In the order where the withdrawal or the death came first, the offer simply ended: it cannot be accepted, it binds nobody, there is no contract and no new offer is open (the row's answers after an offer ended that way, forks F12 and F15). In the other order the course is the one the answer and the time give. So a question answers no exactly where the other order answers no too, and has no answer otherwise. The state from that day has no answer, and neither does `the answer counts as a new offer` unless the answer is a rejection, which § 150 never makes a new offer. A withdrawal and a rejection of one day keep a state of their own, `the offer was withdrawn or refused`, because the offer is over by one or the other whichever came first.
Note: On the day of an offer made to a person present, where no answer reached the offeror that day, the order in which the event came after the exchange leaves the offer open that day (fork F28), so `can the offeree still accept` has no answer that day, and neither has `is the offeror bound` for an offer that binds. Where an answer reached the offeror that day, during the exchange or after it, `can the offeree still accept` answers no, and `is the offeror bound` answers no unless one of the orders makes a contract. From the next day the answers are no, unless one of the orders makes a contract. All of this stops at the one round the row follows: after an answer with changes to the new offer, a tie can leave these two without an answer (fork F23). A withdrawal here is one of an offer that does not bind: one of an offer that binds is not read on an offer made to a person present (§ 145; fork F32 is about offers to a person absent), so it makes no tie.
Note: Limits. The row does not reason that a person who accepted a new offer in a later call was then alive: with a death of that day it asks both orders even so, and may give no answer where the facts allow one order only. In the order where the event came first the row does not follow a new offer made by an answer to the ended offer (fork F12); the row's no there is its own reading, not a statement of the text.
Note: What the earlier versions answered definitely and the fourth fix round stopped: a death on the day of an acceptance read as after it; a death and a rejection of one day read as refused; a withdrawal and a death of one day read as withdrawn; a withdrawal on the day of an offer made to a person present read as ending it before any later answer, so that the row said no contract and not bound where the offeror had accepted the new offer in a later call; and, after a withdrawal and a changed acceptance of one day, no answer for the contract after the first offeror rejected the new offer or accepted it late, where every order gives no.
Note: § 130(1) (deposited in the first fix round): sentence 1 says a declaration to a person absent takes effect when it reaches them, and sentence 2 says it does not take effect if a revocation reaches the other side before or at the same time. Sentence 2 governs the revocation of a declaration that has not yet taken effect, so it is a pointer for the tie of a withdrawal and an answer on one day and not a rule for it: the offer was already effective when it reached the offeree. The encoding does not apply it.
Note: A rejection and an acceptance on one day cannot be stated: the exchange takes one answer per round (fork F23), so the row answers nothing for it.

### F15: What follows where a different will of the offeror is to be assumed?

Provisions: BGB § 153.
Where: `vf-law-reply.l4`, `the offeror's death or incapacity before the acceptance leaves the contract open`.
The text: "Das Zustandekommen des Vertrags wird nicht dadurch gehindert, dass der Antragende vor der Annahme stirbt oder geschäftsunfähig wird, es sei denn, dass ein anderer Wille des Antragenden anzunehmen ist."

- **theExceptionEndsTheOffer** (taken): Where a different will of the offeror is to be assumed, the offer lapses when the offeror dies or loses capacity, and an acceptance that arrives after that makes no contract: JUST FALSE for "the contract is left open".
- **theSectionIsSilent** (live): The exception only takes the rule away: it does not say the contract is prevented, so the answer is NOTHING where a different will is to be assumed.

Taken: **theExceptionEndsTheOffer**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: "Es sei denn" is an exception to the sentence that the contract is not prevented: where it is met, the contract is prevented. The guide leaves an "unless" once it is met to the encoder and a fork line (docs/ENCODING-GUIDE.md, the decision of 2026-11-05 on questions with no convention). A different will is a fact the person states ("anzunehmen ist"), not a threshold.
Divergence: observable; status: open.
Witness: vf-tests.l4 A10, A10b, A10c, A10d, A10e, A10f; vf-tests-sections.l4 § 153; vf-cases-seat.l4 cases J and J2.
Note: Hand calculation, not run: under theSectionIsSilent the state of A10 from 5 March would be NOTHING instead of lapsed.
Note: Where the death or incapacity falls on the day of the answer, or on the day of an offer made to a person present with no time set, which answers can be given is fork F14.

### F16: When does an offer end where the acceptance needs no declaration to the offeror?

Provisions: BGB § 151 sentence 2; BGB § 152 sentence 2.
Where: `vf-law-reply.l4`, `the day a contract is made by an acceptance without a declaration`.
The text: "Der Vertrag kommt durch die Annahme des Antrags zustande, ohne dass die Annahme dem Antragenden gegenüber erklärt zu werden braucht, wenn eine solche Erklärung nach der Verkehrssitte nicht zu erwarten ist oder der Antragende auf sie verzichtet hat. Der Zeitpunkt, in welchem der Antrag erlischt, bestimmt sich nach dem aus dem Antrag oder den Umständen zu entnehmenden Willen des Antragenden."

- **theOfferorsWillIsAnInputDay** (taken): The time the offer ends is the offeror's will "aus dem Antrag oder den Umständen": the person states the last day the offer stayed open on that will; where it is not given, the answer is NOTHING.
- **aDefaultFromSection147** (live): Where the offeror's will does not show, § 147 and § 148 give the time: a letter offer ends on the expected day.

Taken: **theOfferorsWillIsAnInputDay**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Sentence 2 names the will as the measure and says no default. The encoding does not supply one from § 147, because the text sends the question to the offeror's will, not to the standard of § 147; the person, who knows the offer and the circumstances, states the day, and without it the answer is NOTHING (the same input serves § 152 sentence 2).
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 151 (an act on the last day: in time; one day later: not; no will given: NOTHING).
Note: Hand calculation, not run: under aDefaultFromSection147 a letter offer reaching 2 March, no will given, would end on 9 March and an act on 8 March would make a contract.
Delegated to: the input `the last day the offer stayed open on the offeror's will`.

### F17: Is the answer "no" or "no answer" where neither custom nor a waiver lets the act stand for a declaration?

Provisions: BGB § 151 sentence 1.
Where: `vf-law-reply.l4`, `a contract made by an acceptance without a declaration exists on`.
The text: "Der Vertrag kommt durch die Annahme des Antrags zustande, ohne dass die Annahme dem Antragenden gegenüber erklärt zu werden braucht, wenn eine solche Erklärung nach der Verkehrssitte nicht zu erwarten ist oder der Antragende auf sie verzichtet hat. Der Zeitpunkt, in welchem der Antrag erlischt, bestimmt sich nach dem aus dem Antrag oder den Umständen zu entnehmenden Willen des Antragenden."

- **falseWhenNeitherHolds** (taken): Where no declaration is to be expected by custom and the offeror did not give it up, § 151 does not make a contract by the act: JUST FALSE for "a contract made by an acceptance without a declaration exists"; the question whether another section makes one is not this one.
- **nothingWhenNeitherHolds** (live): The section is silent where neither holds: NOTHING.

Taken: **falseWhenNeitherHolds**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The condition is introduced by "wenn", which the guide reads as the text's own closing of a gate (docs/ENCODING-GUIDE.md, section 5, the ruling on conditions the text introduces with "if"). The question asked is narrow: does the contract come into being by this route.
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 151 (custom or waiver absent: JUST FALSE).

### F18: Does the offer's time bind a notarised acceptance?

Provisions: BGB § 152 sentence 2; BGB § 151 sentence 2.
Where: `vf-law-reply.l4`, `a notarised contract is made on`.
The text: "Wird ein Vertrag notariell beurkundet, ohne dass beide Teile gleichzeitig anwesend sind, so kommt der Vertrag mit der nach § 128 erfolgten Beurkundung der Annahme zustande, wenn nicht ein anderes bestimmt ist. Die Vorschrift des § 151 Satz 2 findet Anwendung."

- **theAcceptanceMustBeNotarisedByTheLastDay** (taken): Sentence 2 makes § 151 sentence 2 apply, so the offer ends at the time the offeror's will shows, and the acceptance must be notarised on or before that last day; after it, no contract is made by this route.
- **onlyTheNotarisationCounts** (live): Sentence 1 alone governs: the contract is made on the notarisation of the acceptance, whenever it comes.

Taken: **theAcceptanceMustBeNotarisedByTheLastDay**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Sentence 2 would have no work to do if the notarisation were free of the offer's time. The encoding applies it.
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 152 (notarisation on the last day: contract; on the day after: no contract).
Note: Hand calculation, not run: under onlyTheNotarisationCounts the notarisation on 16 March, after a last day of 15 March, would make the contract on 16 March.
Note: Where § 152 is not engaged (the contract is not notarised, both sides were present together, or something else is provided) the answer is NOTHING: the section says nothing of those facts.

### F19: What rebuts "im Zweifel" in § 154?

Provisions: BGB § 154(1); BGB § 154(2); BGB § 152.
Where: `vf-law-agreement.l4`, `the contract is presumed not made because a point is open`.
The text: "(1) Solange nicht die Parteien sich über alle Punkte eines Vertrags geeinigt haben, über die nach der Erklärung auch nur einer Partei eine Vereinbarung getroffen werden soll, ist im Zweifel der Vertrag nicht geschlossen. Die Verständigung über einzelne Punkte ist auch dann nicht bindend, wenn eine Aufzeichnung stattgefunden hat."

- **theRebuttalIsAFact** (taken): "Im Zweifel" makes a presumption: it holds unless the person states that it appears the parties meant to be bound despite a point still open (§ 154(1)), or without the Beurkundung (§ 154(2)); the function answers TRUE only where the presumption holds, FALSE where it is rebutted or where every point is agreed.
- **noRebuttalModelled** (live): The presumption cannot be rebutted by an input: the question is answered from the open points alone.

Taken: **theRebuttalIsAFact**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: "Im Zweifel" is the Code's sign of a rule of interpretation that gives way to a contrary intention; whether there is a contrary intention is for whoever applies the text, so it enters as a fact. Sentence 2 ("auch dann nicht bindend, wenn eine Aufzeichnung stattgefunden hat") is read as a flat negative: where the presumption holds, an understanding on one point does not bind, whether or not it was recorded; the function has no input for a record, because a record changes nothing. The function does not say when the contract IS made (that is §§ 145 to 153).
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 154(1) (all four combinations of the two inputs) and § 154(2) (four of the eight combinations of the three); vf-cases-seat.l4 (the sections 151 to 156 group).
Note: Hand calculation, not run: under noRebuttalModelled the "meant to be bound" input would not exist and a contract with an open point would always be presumed unmade.
Delegated to: the inputs `it appears that we meant to be bound despite a point still open` and `it appears that we meant to be bound without the Beurkundung`.

### F20: What does the encoding answer where the hidden disagreement is not one the contract would have survived?

Provisions: BGB § 155.
Where: `vf-law-agreement.l4`, `what was agreed applies despite a hidden disagreement`.
The text: "Haben sich die Parteien bei einem Vertrag, den sie als geschlossen ansehen, über einen Punkt, über den eine Vereinbarung getroffen werden sollte, in Wirklichkeit nicht geeinigt, so gilt das Vereinbarte, sofern anzunehmen ist, dass der Vertrag auch ohne eine Bestimmung über diesen Punkt geschlossen sein würde."

- **falseWhenTheGateFails** (taken): Where the parties regard the contract as made and in truth did not agree on a point, but it is not to be assumed that the contract would have been made without a term on that point, "das Vereinbarte gilt" does not hold: JUST FALSE for the question the section answers; what follows (is there a contract at all?) the section does not say.
- **nothingWhenTheGateFails** (live): The section says nothing where the gate fails: NOTHING.

Taken: **falseWhenTheGateFails**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: "Sofern" closes the condition, and the guide reads such a closed condition as the text's own no for the question the section asks (does what was agreed apply). The encoding does not infer that there is no contract then; no section deposited says so.
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 155 (all three conditions: JUST TRUE; the third failing: JUST FALSE; the section not engaged: NOTHING).

### F21: What is the state of a bid that a knock-down is given to after it has lapsed?

Provisions: BGB § 156.
Where: `vf-law-agreement.l4`, `the state of a bid on`.
The text: "Bei einer Versteigerung kommt der Vertrag erst durch den Zuschlag zustande. Ein Gebot erlischt, wenn ein Übergebot abgegeben oder die Versteigerung ohne Erteilung des Zuschlags geschlossen wird."

- **aLapsedBidStaysLapsed** (taken): § 156 sentence 2 says a bid lapses ("erlischt") when a higher bid is made or the auction is closed without a knock-down. Nothing in § 156 revives it, so a knock-down given to it afterwards makes no contract and the state of the bid stays lapsed from the day of the lapse: open before, lapsed from that day on.
- **nothingForAKnockDownToALapsedBid** (live): The facts are impossible (an auctioneer cannot knock down to a bid that no longer exists), so the text answers nothing for them: NOTHING for every day, or from the day of the knock-down. This was the first version of the encoding, and it gave NOTHING for every day, the days before the lapse included.

Taken: **aLapsedBidStaysLapsed**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: A lapse is an event with a day, and a later event cannot undo it. The question asked is only the state of the bid, and for that the text does answer: it lapsed. Answering NOTHING for a knock-down to a lapsed bid hides what § 156 sentence 2 gives and, in the first version, also hid the days before the lapse. A knock-down given before a later higher bid makes the contract and the later bid changes nothing.
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 156 (a higher bid on 6 March and a knock-down on 8 March: open on 4 and 5 March, lapsed from 6 March; a closing on 7 March and a knock-down on 8 March: open on 6 March, lapsed from 7 March; a knock-down on 8 March before a higher bid on 10 March: the contract from 8 March).
Witness: tests-independent.l4 V5 and V6 (the independent author's expectations, now satisfied).
Note: Hand calculation, not run: under nothingForAKnockDownToALapsedBid the bid of tests V5 (higher bid on 6 April, knock-down on 10 April) would answer NOTHING from 10 April and, in the first version, on every day.

### F22: Is there a rule in § 157 to encode?

Provisions: BGB § 157.
Where: `vf-law-agreement.l4`, `§ 157 Auslegung von Verträgen`.
The text: "Verträge sind so auszulegen, wie Treu und Glauben mit Rücksicht auf die Verkehrssitte es erfordern."

- **aStandardWithoutAFunction** (taken): § 157 is a standard for whoever reads a contract; the encoding has no function for it. Its results enter as facts the person states (the time the offeror set, a custom or a waiver, the offeror's will, the point the parties meant to settle).
- **aFunctionForGoodFaith** (live): The encoding has a function that applies good faith and custom to a declaration.

Taken: **aStandardWithoutAFunction**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Nothing in § 157 has a fact to test: it names no condition and no consequence apart from the reading. A function would have to restate the standard or guess its result. The coverage table marks the row inert.
Divergence: unassessed; status: open.

### F23: How many rounds of offer and answer does the encoding follow?

Provisions: BGB § 150; BGB § 146.
Where: `vf-nouns.l4`, `Exchange`.
The text: "(1) Die verspätete Annahme eines Antrags gilt als neuer Antrag."

- **oneRoundAfterANewOffer** (taken): The encoding models the first offer, the answer to it and, where that answer is late or changed, the new offer and the first offeror's answer to it; an answer with changes to the new offer would make a further new offer, and the encoding stops there (the state is NOTHING).
- **everyRound** (live): The exchange runs on: every late or changed answer makes a new offer, so a negotiation by letters is a chain of offers.

Taken: **oneRoundAfterANewOffer**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: A chain of counter-offers is a state machine with no fixed depth; the person's facts for each round would multiply the questions. One further round shows every sentence of §§ 145 to 150 at work (the second offer is an offer like the first, and §§ 146 to 148 govern it).
Divergence: observable; status: open.
Witness: vf-tests.l4 A7 and A7b (an answer with changes to the first offer: a new offer from the day it arrived).
Note: One round after a new offer, and no more. An answer with changes to the new offer gives NOTHING from the day it arrived (`the state of the new offer on the course`, vf-law-exchange.l4); no assertion exercises that branch. § 149 and the withdrawal and death of the second offer's maker are not modelled for the new offer. This fork is the only place that says so.
Note: A consequence: two answers to one offer (a rejection and an acceptance on the same day, or one after the other) cannot be stated; the independent tester's rows P13, N9 and R1 to R4 were unwritable for this reason (NOTES section 14).

### F24: Does a time of day matter?

Provisions: BGB § 147(2); BGB § 148; BGB § 187(1); BGB § 188(1).
Where: `vf-law-offer.l4`, `the answer reached the offeror in time`.
The text: "(2) Der einem Abwesenden gemachte Antrag kann nur bis zu dem Zeitpunkt angenommen werden, in welchem der Antragende den Eingang der Antwort unter regelmäßigen Umständen erwarten darf."

- **wholeCalendarDays** (taken): Days are whole calendar days: an answer is in time if it reached the offeror on or before the last day, whatever the hour; the state is the one at the end of the day.
- **timeOfDayMatters** (live): Where the text speaks of a Zeitpunkt (§ 147(2)) or the offeror named an hour, the time of day on the last day decides.

Taken: **wholeCalendarDays**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: § 188 ends a period of days "mit dem Ablauf des letzten Tages", which is the end of the day, and the encoding's periods are of days. The one place the text turns on a moment, "sofort" in § 147(1), is a yes or no the person states (fork F1). The cost: an offeror who named an hour ("until 17:00 on Friday") is not modelled, and two events on one day have no order (fork F14).
Divergence: observable; status: open.
Witness: vf-tests.l4, every scenario (the state is read at the end of a day).
Note: Hand calculation, not run: an answer reaching at 17:30 on the last day against an hour of 17:00 named by the offeror would be late under timeOfDayMatters and in time here.
Note: Day granularity is what makes a present offer open on the day of the exchange (fork F28): the last day counts as in time for an offer made to a person present as for one made to a person absent, and the seat's last-day question and its can-accept question agree.

### F25: Does § 154(2) reach a recording that is not notarial?

Provisions: BGB § 154(2); BGB § 152; BGB § 128.
Where: `vf-law-agreement.l4`, `the contract is presumed not made until the Beurkundung has taken place`.
The text: "(2) Ist eine Beurkundung des beabsichtigten Vertrags verabredet worden, so ist im Zweifel der Vertrag nicht geschlossen, bis die Beurkundung erfolgt ist."

- **onlyANotarialRecording** (live): "Beurkundung" in § 154(2) is a notarial authentication, as it is in § 128 ("Notarielle Beurkundung") and § 152 ("notariell beurkundet"): the presumption holds only where a notarial recording was agreed.
- **anyAgreedRecording** (live): § 154(2) says only "Beurkundung", where § 128 and § 152 in the same slice say "notarielle" and "notariell": the text of the slice itself contrasts the two, so the section reaches any recording the parties agreed on and called a Beurkundung, a private written recording included.
- **thePersonSaysWhatCounts** (taken): The encoding asks whether a Beurkundung was agreed and has taken place, as a yes or no, and leaves to the person what counts as one; the seat's @desc says the text says only Beurkundung and that a notarial recording certainly counts.

Taken: **thePersonSaysWhatCounts**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The first version named the inputs "notarised" and so took the narrower reading without saying so (found by the independent review). The text does not settle the matter and the encoder has no source for the doctrine, so the choice is handed to the person who knows the recording agreed on: the logic is the same for either reading.
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 154(2) (four of the eight combinations of the three inputs).
Note: Hand calculation, not run: for a private written recording agreed on, a person who holds onlyANotarialRecording answers no to "a Beurkundung of the intended contract was agreed" and gets no presumption; a person who holds anyAgreedRecording answers yes.
Note: The law function and the exported question are both named for the Beurkundung (`is the contract presumed not made until the Beurkundung has taken place`). The first version's exported question said "notarised" and invited a user whose recording was not notarial to answer no to the first input and get no presumption; it was renamed in the third fix round, together with the six calls in the independent tests (a mechanical rename of the name only, in one commit).
Delegated to: the inputs `we agreed on a Beurkundung of the intended contract`, `the Beurkundung has taken place` and `it appears that we meant to be bound without the Beurkundung`.

### F26: Whose holidays count when § 193 moves a last day?

Provisions: BGB § 193; BGB § 148; BGB § 130(1).
Where: `vf-law-offer.l4`, `the last day on which an answer can reach the offeror`.
The text: "Ist an einem bestimmten Tage oder innerhalb einer Frist eine Willenserklärung abzugeben oder eine Leistung zu bewirken und fällt der bestimmte Tag oder der letzte Tag der Frist auf einen Sonntag, einen am Erklärungs- oder Leistungsort staatlich anerkannten allgemeinen Feiertag oder einen Sonnabend, so tritt an die Stelle eines solchen Tages der nächste Werktag."

- **thePlaceOfTheDeclaration** (taken): § 193 names "den Erklärungs- oder Leistungsort": the answer is a declaration made by the person answering, so the holidays that count are those of the place where they make it. The seats ask for the holidays "where I give my answer" (the offeree's seat) and "where the other side gives its answer" (the offeror's seat).
- **thePlaceWhereItArrives** (live): Fork F6 makes arrival decisive and § 130(1) sentence 1 makes the declaration effective where it reaches the offeror, so the holidays that count are those of the place where the answer has to arrive: a last day that is a holiday there is a day on which nobody takes delivery.

Taken: **thePlaceOfTheDeclaration**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text of § 193 says Erklärungsort for a declaration, and the answer is the person's declaration; the encoding follows the words. The tension with fork F6 (arrival decisive) is real and is recorded as the other reading's best case; the seats fix the sender's place with no input for the other, which the review found unregistered.
Divergence: observable; status: open.
Witness: vf-tests.l4 B2, B5 and vf-cases-seat.l4 F2 (the list of holidays is the one input; no assertion distinguishes the two places).
Note: Hand calculation, not run: with a last day set on Saturday 14 March 2026, Monday 16 March a holiday at the offeror's place only: the sender's list (empty) gives Monday 16 March, the receiver's list gives Tuesday 17 March; an acceptance arriving on 17 March is late under the first and in time under the second.

### F27: Can the offeree accept an offer on a day before it has reached them?

Provisions: BGB § 130(1); BGB § 146; BGB § 145.
Where: `vf-law-exchange.l4`, `the offeree can still accept the offer on`.
The text: "(1) Eine Willenserklärung, die einem anderen gegenüber abzugeben ist, wird, wenn sie in dessen Abwesenheit abgegeben wird, in dem Zeitpunkt wirksam, in welchem sie ihm zugeht."

- **nothingBeforeTheOfferReached** (taken): The row starts on the day an offer reached the offeree: that day is an input, and § 130(1) sentence 1 is cited for it. What an offer is, binds or allows before it has reached the offeree is not encoded, so "can I still accept" and "is the offeror bound" answer NOTHING before that day.
- **falseBeforeTheOfferReached** (live): § 130(1) sentence 1 says an offer made to a person absent takes effect "in dem Zeitpunkt ..., in welchem sie ihm zugeht", so before that day there is nothing to accept and nothing that binds: JUST FALSE for both questions. This is also the practical answer, the one a user asking early expects (no); the independent tester called it so. The row already answers `a contract exists on` JUST FALSE before arrival and cites § 130(1) sentence 1 at the arrival field, so FALSE would be consistent with them; the cost is that "is the offeror bound" would also answer no before arrival, which the independent tester's frozen row A17 expected as NOTHING.

Taken: **nothingBeforeTheOfferReached**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The scope of the row does not include the effect of a declaration before it arrives: the arrival day is an input, § 130(1) sentence 1 is cited for it, and nothing before it is modelled. `a contract exists on` answers JUST FALSE before arrival because no contract can exist before an offer has reached the offeree, which is a statement about the contract and not about the offer's effect. The independent tester's frozen row A17 reached NOTHING for "is the offeror bound" with the stated reason that sections 145 to 157 give no answer, which is not this row's reason (this row cites § 130(1) sentence 1, whose plain consequence is FALSE), and the tester's report (not deposited here) calls extending A17 from "bound" to "can accept" "my analogy" and says "No" is the practical answer. The first version answered no for can-accept and NOTHING for bound, and the two questions were asked of the same days; they now agree. This is a scope choice made against the plain reading of § 130(1) sentence 1, whose consequence is FALSE; a reader who prefers FALSE changes two functions.
Divergence: observable; status: open.
Witness: vf-tests.l4 questions group (exchange A2 on 1 March: NOTHING for can-accept and for bound).
Witness: tests-independent.l4 L1-0302-acc, L2-0302-acc, L2-0303-acc, L3-0302-acc, L3-0303-acc, L3-0304-acc (the independent author's NOTHING, satisfied).
Note: Hand calculation, not run: under falseBeforeTheOfferReached the answer on 1 March for an offer reaching the offeree on 2 March is JUST FALSE for can-accept and for bound, and the seat tells a person asking early that the offer cannot be accepted and does not bind.
Note: Rationale rewritten in the second fix round: the first rationale said the question lay outside §§ 145 to 157, which the row's own deposit of § 130 contradicted.

### F28: Is an offer made to a person present open on the day it was made?

Provisions: BGB § 147(1); BGB § 146.
Where: `vf-law-exchange.l4`, `the last day on which the offer counts as open`.
The text: "(1) Der einem Anwesenden gemachte Antrag kann nur sofort angenommen werden. Dies gilt auch von einem mittels Fernsprechers oder einer sonstigen technischen Einrichtung von Person zu Person gemachten Antrag."

- **theDayOfTheExchangeCountsAsOpen** (taken): No time of day is modelled (fork F24), so the day of the exchange counts as open for an offer made to a person present, as the last day does for an offer made to a person absent: the offer is open and binding on the day it was made and lapsed from the next day. The seat's last-day question and its can-accept question then agree. Cost: this breaks F24's state at the end of the day for this one case (at the end of the day of a telephone offer the offer is no longer open), and the seat says yes on a day on which an acceptance made after the call fails (it is late and makes a new offer, case C3); a rejection made after the call is read like one during it (case C7).
- **notOpenAtTheEndOfTheDay** (live): "Nur sofort" means that the offer cannot be open when the exchange has ended, and at the end of the day of the exchange it has ended: a present offer with no answer is lapsed on the day it was made, and "can I still accept" on that day is no. This keeps F24's end-of-day state and is the first version's reading; its cost is that the seat's last-day question answered that day while can-accept answered no, and that a user asking on the day of the call is told no during the call.
- **nothingOnTheDayOfTheExchange** (live): § 147(1) speaks of a moment ("sofort"), not of a day, and the row itself says whether an answer was "sofort" is not a matter of the day (`the answer reached the offeror in time`: the person's yes or no). On the day of the exchange the state of the offer, and so can-accept and bound, cannot be said at day granularity: NOTHING on that day and lapsed from the next. This keeps F24's end-of-day state for every other day and tells no user a yes that an evening acceptance would contradict; its cost is that the seat gives no answer on the one day a user is most likely to ask, and that the independent tester's four rows (P16a, P16b, P-0302-acc, P-0302-bnd) expected yes.

Taken: **theDayOfTheExchangeCountsAsOpen**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The first version read the state at the end of the day and so lapsed a present offer on the day of the exchange, while its own last-day question answered that day (found by the independent test author). The reading taken makes the two agree and gives a user asking on the day of the call the answer the independent author expected. It is a convention of day granularity, not something § 147(1) says: the text gives no answer for a whole day. The reading's costs are stated in its own description, the @export text of the seat questions says that yes on the day of the exchange means "during the exchange", and whether the answer came while the exchange went on stays a yes or no the person states (fork F1). The function that carries it is named `counts as open`, not `is open at the end of the day`, because at the end of that day it is not open.
Divergence: observable; status: open.
Witness: vf-tests.l4 C2, C4, C5, C5b, C7, C8 and the questions group (an offer to a person present is open and binding on 3 March, lapsed from 4 March; its last open day is 3 March).
Witness: tests-independent.l4 P16a, P16b, P-0302-acc, P-0302-bnd (the independent author's expectations, satisfied).
Note: Hand calculation, not run: under notOpenAtTheEndOfTheDay case C2 would read lapsed on 3 March and can-accept on 3 March would answer no, as the first version had it; under nothingOnTheDayOfTheExchange it would read no answer on 3 March. A late answer given on 3 March (case C3) is unaffected by all three.
Note: A new offer made to a person present follows the same rule: it is open on the day it was made and lapsed from the next day (case C5b); the seat questions about the new offer carry the same warning as the first offer's (an acceptance by a later call that day is late and gives no contract while the question says yes).
Note: A rejection that reaches the other side on or before the last open day ends the offer. For an offer with a calendar last day this is what the first version already gave. It changes an answer only for an offer made to a person present, on the day of the exchange, where an answer given after the call has ended is otherwise late: the rule rests on this fork's day convention, not on a rule of § 146, which ends a living offer, whereas an offer made to a person present that is not accepted at once has already lapsed when the call ends. Cases C7 and C8 guard it. Without it a present offer stayed open, with can-accept yes, on a day the offeree had already rejected it by a later call (found by a probe in the first fix round).
Note: An acceptance with changes after the call ends the first offer as `its time ran out`, a plain rejection after the call as `refused`, although § 150(2) says the first counts as a rejection; only the label differs, and the state on that day is `a new offer is open` either way.
Note: A withdrawal, or a death or incapacity with a different will, on the day of an offer made to a person present may have come during the exchange or after it. Where no answer reached the offeror that day, the order in which it came after leaves the offer open that day, so `can the offeree still accept` then has no answer, and neither has `is the offeror bound` for an offer that binds; where an answer reached the offeror that day, `can the offeree still accept` answers no, within the one round of fork F23 (fork F14). A withdrawal of an offer that binds is not read on an offer made to a person present (§ 145).

### F29: Which comes first when a higher bid or a closing falls on the day of the knock-down?

Provisions: BGB § 156.
Where: `vf-law-agreement.l4`, `the state of a bid on`.
The text: "Bei einer Versteigerung kommt der Vertrag erst durch den Zuschlag zustande. Ein Gebot erlischt, wenn ein Übergebot abgegeben oder die Versteigerung ohne Erteilung des Zuschlags geschlossen wird."

- **nothingOnTheSameDay** (taken): § 156 has no words that put a higher bid or a closing before or after a knock-down on one day, so the text does not fix the order and the answer is NOTHING from that day, as fork F14 answers where the text does not fix an order; before that day the bid is open.
- **theKnockDownWinsOnTheSameDay** (live): The contract is made by the knock-down at the moment it is given (§ 156 sentence 1), and a higher bid made later on the same day cannot undo it: the contract is made from that day. This was the first version's answer.
- **theLapseWinsOnTheSameDay** (live): A knock-down goes to the highest bid, so if a higher bid was made on that day this bid was no longer the highest and had lapsed when the knock-down came: the bid is lapsed from that day.

Taken: **nothingOnTheSameDay**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text gives no order for two events on one day, and no time of day is modelled (fork F24). The answer is NOTHING rather than a guess, as for fork F14; the independent review found that the first version's answer for a higher bid (the contract) was not the answer fork F14's reasoning gives.
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 156 (a higher bid or a closing on the very day of the knock-down: open the day before, NOTHING from that day).
Note: Hand calculation, not run: under theKnockDownWinsOnTheSameDay a higher bid on 8 March and a knock-down on 8 March would give the contract from 8 March; under theLapseWinsOnTheSameDay the bid would be lapsed from 8 March.

### F30: What does an answer that arrived before the offer reached the offeree mean?

Provisions: BGB § 130(1); BGB § 146; BGB § 150.
Where: `vf-law-exchange.l4`, `the answer to the offer arrived before the offer reached the offeree`.
The text: "(1) Eine Willenserklärung, die einem anderen gegenüber abzugeben ist, wird, wenn sie in dessen Abwesenheit abgegeben wird, in dem Zeitpunkt wirksam, in welchem sie ihm zugeht."

- **nothingForAnImpossibleOrder** (taken): An answer that reached the other side before the offer reached the offeree is a fact that does not fit: an offeree answers an offer they have received. The row answers NOTHING from the day the offer reached the offeree (and no offer before it), for the first offer and for the new offer, rather than dating a contract before the offer.
- **theAnswerStandsOnItsArrivalDay** (live): The offeree may have known the offer by another route before the formal arrival (a call before the letter); the answer then took effect on its own arrival day, and the arrival day the person gave for the offer was the later one. The row then trusts the inputs: a contract from the answer's arrival day, even though it is before the offer's.

Taken: **nothingForAnImpossibleOrder**, taken by Claude 2026-12-02, no domain expert has reviewed it.
Why: Found by the second review: the first version gave `the day the contract was made` = 1 March for an acceptance that reached on 1 March against an offer that reached on 2 March, while `a contract exists on` 1 March was no. The two answers disagreed; NOTHING is the only answer that agrees with both. The person who knew the offer earlier can give that earlier day as the day it reached them.
Divergence: observable; status: open.
Witness: vf-tests.l4 A14, A14b (an acceptance and a rejection that reached the offeror on 1 March against an offer that reached the offeree on 2 March) and A3g (an answer to the new offer that reached before the new offer was made).
Note: Hand calculation, not run: under theAnswerStandsOnItsArrivalDay case A14 would give a contract from 1 March for `the day the contract was made` and the state `a contract has been made on the offer` from 2 March.
Note: The guard tests arrival only. An answer sent before the offer reached the offeree but arriving after it (the offeree knew the offer by another route) is read as it is: the sent day is read only for § 149. `the offeror has to tell the offeree` reads the answer's days against the offer directly and does not use this guard: for the A14 facts (arrival on 1 March, within the time) it answers JUST FALSE, because the answer was not late, not NOTHING.
Note: Added on 2026-12-02, in the second fix round.

### F31: How early may the notice have been sent and still count as already given?

Provisions: BGB § 149 sentence 1.
Where: `vf-law-offer.l4`, `a notice of lateness was sent before the answer reached the offeror`.
The text: "Ist eine dem Antragenden verspätet zugegangene Annahmeerklärung dergestalt abgesendet worden, dass sie bei regelmäßiger Beförderung ihm rechtzeitig zugegangen sein würde, und musste der Antragende dies erkennen, so hat er die Verspätung dem Annehmenden unverzüglich nach dem Empfang der Erklärung anzuzeigen, sofern es nicht schon vorher geschehen ist. Verzögert er die Absendung der Anzeige, so gilt die Annahme als nicht verspätet."

- **anyNoticeBeforeTheReceipt** (taken): "Sofern es nicht schon vorher geschehen ist": a notice sent on any day before the day the answer reached the offeror counts as already given, whatever day it was sent; there is no lower bound. A notice dated the day of the receipt may be before it or after it, so the duty and the deadline get no answer (fork F14).
- **aNoticeOfTheReceiptDayIsAfterTheReceipt** (live): No lower bound, and a notice dated the day the answer reached the offeror is read as sent after the receipt: the duty exists, the notice is prompt, and the deadline is the receipt day plus the days that count as prompt. The row took this until the fourth fix round.
- **onlyANoticeAfterTheLastOpenDay** (live): "Die Verspätung anzuzeigen" presupposes a lateness to announce: a notice counts as already given only if it was sent after the offer's last open day and before the answer reached the offeror. An earlier notice (the 9 March notice of case A4f falls on the last open day itself, a notice dated 5 March falls before the acceptance was even sent) says nothing about this acceptance, and the duty stays.

Taken: **anyNoticeBeforeTheReceipt**, taken by Claude 2026-12-05, no domain expert has reviewed it.
Why: The text sets no lower bound, and the encoding takes the day the person gives for the notice as the day of a notice about this answer. The offeror seat's description of that input asks for "the day you sent the other side notice that their answer was late" and does not tell a person whose earlier notice was about something else to leave it out: that limit is the encoding's, not guidance the seat gives. The row does not decide when a notice becomes a notice "of the lateness", which needs a judgment on what the notice said. For a notice of the receipt day no time of day is modelled, so the duty and the deadline get no answer; § 149 sentence 2 saves the acceptance in neither order (no duty, or a duty met that day), so the contract, the new offer and the state are as they would be either way.
Divergence: observable; status: open.
Witness: vf-tests.l4 A4f, A4g, A4h and A4i, vf-tests-sections.l4 § 149 sentence 1, vf-cases-seat-offeror.l4 cases C3 and L.
Note: Hand calculation, not run: under onlyANoticeAfterTheLastOpenDay the 9 March notice of case A4f (the last open day) is not already given, so the duty stays: must-tell yes, deadline 13 March. The state then depends on a point the row does not decide: the row's promptness test is "sent on or before the receipt day plus the days that count as prompt" with no lower bound, so it would still call the 9 March notice prompt and the state (a new offer from 10 March) would not change; if a notice sent before the lateness is no notice at all, the acceptance counts as not late (§ 149 sentence 2) and there is a contract from 10 March, as in the shape of case A4e.
Note: Found by the third review.
Note: Hand calculation, not run: under aNoticeOfTheReceiptDayIsAfterTheReceipt case A4g gives must-tell yes and a deadline of 13 March.

### F32: What does a withdrawal day on or before the day a binding offer to a person absent reached them mean?

Provisions: BGB § 130(1) sentence 2; BGB § 145.
Where: `vf-law-exchange.l4`, `the withdrawal of an offer that binds may have reached the offeree before it or with it`.
The text: "Sie wird nicht wirksam, wenn dem anderen vorher oder gleichzeitig ein Widerruf zugeht."

- **noAnswerWhereSentenceTwoMayApply** (taken): For an offer that binds and was made to a person absent, a withdrawal day on or before the day the offer reached the offeree may be a withdrawal that reached them before the offer or with it, so that the offer never took effect: every question about the exchange that asks for the day gets no answer. § 130(1) sentence 2 is not modelled. For an offer made to a person present, of which the sentence does not speak, a withdrawal of a binding offer has no effect (§ 145).
- **theWithdrawalHasNoEffect** (live): A withdrawal of an offer that binds has no effect, whatever its day, to a person absent too: the row answers as if there were none. The row took this until 2026-12-05.
- **theSameNoAnswerForAPersonPresent** (live): The same no answer also where the offer was made to a person present, applying sentence 2 by analogy. The row took this for one commit on 2026-12-05, before it was narrowed to the sentence's words.
- **noOfferTookEffectWhereTheDayIsEarlier** (live): A day before the offer's reaching means the withdrawal reached first, so no offer took effect: no contract, nothing to accept and nothing binding, on every day; a withdrawal of the day itself gets no answer.

Taken: **noAnswerWhereSentenceTwoMayApply**, taken by Claude 2026-12-05, no domain expert has reviewed it.
Why: The days do not say whether a withdrawal of the day the offer reached came before it, with it or after it, and the day the person gives is the day of the withdrawal, which the input does not say is the day it reached. For an earlier day this is a choice of scope and not a tie of fork F14: if that day is the day the withdrawal reached, the text gives no contract in every order, and the row still answers nothing, because sentence 2 is not modelled. Sentence 2 speaks of a declaration to a person absent, so the row gives no answer only for an offer made to a person absent; for one made to a person present the withdrawal of a binding offer has no effect (§ 145), whatever its day. Whether the sentence reaches a person present by analogy is left to the live reading.
Divergence: observable; status: open.
Witness: vf-tests.l4 A16a to A16f and A16j (no answer), with the controls A16g to A16i (a withdrawal the day after), A16k (an offer that does not bind) and A16l to A16n (an offer made to a person present: no change).
Witness: vf-cases-seat.l4 and vf-cases-seat-offeror.l4, cases M (to a person absent) and N (to a person present).
Note: The two seat questions that give only the last day for accepting (one in each seat) take no withdrawal day and give a date, as does `the last day the offer stays open` of the law layer, which does not read it: a date cannot be left without an answer, and they are not changed.
Note: Hand calculation, not run: under theWithdrawalHasNoEffect case A16a gives a contract on 6 March; under noOfferTookEffectWhereTheDayIsEarlier case A16d gives no contract on every day.
Note: Found by a blind review of the fourth fix round.


## 6. Answer table

The 24 exported questions, 16 for the offeree and 8 for the offeror.
"Inputs" counts the plain facts each takes; the 23 common inputs are listed after the table.
A question that asks a day has the day as one more input (the 24th).

| seat | question | answers | inputs |
| --- | --- | --- | --- |
| offeree | `what is the last day I can accept the offer` | a date | 6 |
| offeree | `can I still accept the offer on a day` | yes, no, or no answer | 24 |
| offeree | `is the offeror still bound to me by the offer on a day` | yes, no, or no answer | 24 |
| offeree | `is there a contract on a day` | yes, no, or no answer | 24 |
| offeree | `from which day is there a contract` | a date, or no answer | 23 |
| offeree | `does my answer count as a new offer` | yes, no, or no answer | 23 |
| offeree | `am I bound by my new offer on a day` | yes, no, or no answer | 24 |
| offeree | `can the offeror still accept my new offer on a day` | yes, no, or no answer | 24 |
| offeree | `did I make a contract by acting without a declaration on a day` | yes, no, or no answer | 4 |
| offeree | `is a notarised contract made on a day` | yes, no, or no answer | 6 |
| offeree | `does the offeror's death or incapacity leave the contract open` | yes, no, or no answer | 2 |
| offeree | `is the contract presumed not made because a point is open` | yes or no | 2 |
| offeree | `does an understanding on a single point bind me` | yes, no, or no answer | 2 |
| offeree | `is the contract presumed not made until the Beurkundung has taken place` | yes or no | 3 |
| offeree | `do the agreed terms apply despite a hidden disagreement` | yes, no, or no answer | 3 |
| offeree | `what is the state of my bid on a day` | open, lapsed, the contract made by the knock-down, or no answer | 4 |
| offeror | `what is the last day the other side can accept my offer` | a date | 6 |
| offeror | `am I still bound by my offer on a day` | yes, no, or no answer | 24 |
| offeror | `is there a contract with the other side on a day` | yes, no, or no answer | 24 |
| offeror | `from which day is there a contract with the other side` | a date, or no answer | 23 |
| offeror | `must I tell the other side that their answer was late` | yes, no, or no answer | 23 |
| offeror | `by which day must my notice that the answer was late go out` | a date, or no answer | 23 |
| offeror | `does the other side's answer count as a new offer to me` | yes, no, or no answer | 23 |
| offeror | `can I still accept the new offer on a day` | yes, no, or no answer | 24 |

The 23 common inputs, in order, with their types and the names each seat gives them:

| # | offeree's input | offeror's input | type |
| --- | --- | --- | --- |
| 1 | how the offer reached me | how I made the offer | `How a statement was made` |
| 2 | the day the offer reached me | the day my offer reached the other side | DATE |
| 3 | the offeror said they were not bound | I excluded being bound | BOOLEAN |
| 4 | the last day the offeror set for my answer | the last day I set for the answer | MAYBE DATE |
| 5 | the number of days the offeror set for my answer | the number of days I set for the answer | MAYBE NUMBER |
| 6 | the days within which the offeror could expect my answer | the days within which I could expect the answer | NUMBER |
| 7 | the days my answer takes on regular carriage | the days an answer takes to reach me on regular carriage | NUMBER |
| 8 | the public holidays where I give my answer | the public holidays where the other side gives its answer | LIST OF DATE |
| 9 | the kind of my answer | the kind of the other side's answer | MAYBE `Kind of answer` |
| 10 | how I gave my answer | how the other side gave its answer | `How a statement was made` |
| 11 | the day I sent my answer | the day the other side sent its answer | MAYBE DATE |
| 12 | the day my answer reached the offeror | the day the other side's answer reached me | MAYBE DATE |
| 13 | I answered while the exchange of the offer was going on | the answer came while the exchange of my offer was going on | BOOLEAN |
| 14 | the offeror could tell my answer was sent in time | I had to recognise that the answer was sent in time | BOOLEAN |
| 15 | the day the offeror told me my answer was late | the day I sent notice that the answer was late | MAYBE DATE |
| 16 | the days after receipt that count as prompt | the days after receipt that count as prompt | NUMBER |
| 17 | the days within which an answer to my new offer may be expected | the days within which an answer to the new offer may be expected | NUMBER |
| 18 | the kind of the offeror's answer to my new offer | the kind of my answer to the new offer | MAYBE `Kind of answer` |
| 19 | the day the offeror's answer to my new offer reached me | the day my answer to the new offer reached the other side | MAYBE DATE |
| 20 | the offeror answered my new offer while the exchange of it was going on | I answered the new offer while the exchange of it was going on | BOOLEAN |
| 21 | the day the offeror withdrew the offer | the day I withdrew the offer | MAYBE DATE |
| 22 | the day the offeror died or lost capacity | the day I died or lost capacity | MAYBE DATE |
| 23 | the offeror meant the offer to lapse if they died or lost capacity | I meant the offer to lapse if I died or lost capacity | BOOLEAN |

The exact wording of each question and each input is the `@desc` in the seat module; this table does not repeat it.

## 7. Checks run

The record runs below were made after the fix for the blind review of the fourth fix round, in its narrowed form (NOTES section 19), one after the other, through a shared run lock that lets one heavy command run at a time, at low priority, with `JL4_LIBRARY_PATH` unset in the calling shell and `L4` set to one saved copy of the development build (sha256 `730474515ef363f14524baab6b2715f85200e62cd8b3d46878409f6e8e7c51d3`), which was deleted afterwards; none of the `.l4` files, `check.sh`, `fetch-main-l4.sh` or `srcrefs.py` was changed after the runs began: they were hashed before the first run and compared after the second, and are committed as run. They replace the record runs of the first form of that fix, of the fourth fix round and of the integration run of 2026-12-05 on the merged tree, which ran on earlier bytes of this row.
One-minute, five-minute and fifteen-minute load averages at the start: 3.90 5.99 5.87 for run 2, 3.29 5.03 5.53 for run 1.
Run 2 took 4 minutes 45 seconds (on 2026-12-05, 04:32:55 to 04:37:40 UTC) and run 1 took 38 seconds (on 2026-12-05, 04:37:40 to 04:38:18 UTC); the run lock reported no wait in either run, and the machine was loaded by other sessions; both runs set `L4_MAIN_TIMEOUT=900`, which no module needed, since the whole of the longer run took less than the 300-second default. The first record runs, before the fix rounds and with 16 modules, took 17 minutes 2 seconds and 1 minute 28 seconds on a loaded machine; the record runs of the first fix round (17 modules, 1059 satisfied), of the second (17 modules, 1105 satisfied), of the third (17 modules, 1137 satisfied), of the fourth (17 modules, 1299 satisfied) and of the first form of the fix of section 19 (17 modules, 1455 satisfied), and the integration run, are superseded by these.
Sentences in the messages of eight unpushed commits were later shown to be wrong or too wide. History is not rewritten; each sentence and what is true:
- `e03dcc110`, "each worked out by hand before the module was run" (for the seven revised expected values): not true. The reading changed, the old values were run and failed at exactly those seven lines, and the new values were then written. Five of them (C2, C4, C5 and C5b, twice) follow from fork F28's convention, not from the German text, which gives the old values; the two auction values follow from § 156 sentence 2.
- `e03dcc110`, "Seats: descriptions only ...; no question or signature changed": not true. The three input names of the § 154(2) question were changed (to say Beurkundung) as well as descriptions. No exported question's name changed.
- `e13568aa1`, a rejection "ends the offer, whether or not it came while the exchange went on ... (§ 146 asks no timeliness of a rejection)": too wide. The rule changes an answer only for an offer made to a person present on the day of the exchange, and it rests on fork F28's convention, not on a rule of § 146 (NOTES section 15 item 10, fork F28).
- `3444a9ec8`, "new values written from the text" for the seven revised values: for the five C values, from fork F28's convention (see the first item).
- `b79334fff`, "each expected value worked out by hand before the run": the method held, but one value so derived was wrong. `vf-tests.l4` A9i's `the answer counts as a new offer` was NOTHING (it carried fork F12's doubt, an answer after a withdrawal, over to a rejection) and is JUST FALSE since the third fix round (NOTES section 17 item 2). The same message's "No existing expected value changed" is true: that value was new in that commit.
- `f495b899b`, "F14 now says what each tie answers, names the exception of a late acceptance by a later call on the day of a telephone offer": too wide. The exception covered a changed acceptance as well, and the contract question answered no there although two of the orders give a contract; both are fixed in the fourth fix round (NOTES section 18 item 1).
- `c7eee5bb6`, "Every question about such an exchange that can be left without an answer now gives none" (a withdrawal of a binding offer dated on or before the day the offer reached): too wide. § 130(1) speaks of a declaration to a person absent, and the rule now covers only such offers; for an offer made to a person present the answers are those from before that commit (section 19).
- `fad36bdd7`, that the reason of fork F13 "now says that this holds for one dated after the day the offer reached (fork F32)": too narrow for an offer made to a person present, where a withdrawal of a binding offer has no effect whatever its day (§ 145).
- The message of the commit that added the fork register and the source license (`a02a9fc18`): see the next paragraph.
A commit of the first version, the one whose title lists the fork register, the source license, the course of the exchange computed once and the cases split in three, did not do the last two: its diff changed only `SOURCE-LICENSE.md`, `registers/fork-register.json` and two comment lines, and the restructure and the split had landed in the commit before it. History was not rewritten, because the independent test author's commits sit on top of it (section 15, item e).
The one failing assertion of `tests-independent.l4` is declared in `check.sh` (`tests-independent.l4) echo 1`) and in `encoding.json` (`expected_red`); `check.sh` compares counts, so the failing line was read from single-module runs on the development build and on builds 113 and 98: line 329, case I3.

**Run 1: the development build against the newest cached main build.** `L4=<saved copy> L4_MAIN_TIMEOUT=900 ./check.sh`, with neither `L4_MAIN` nor `L4_MAIN_BUILD` set, and a dead proxy set for the release lookup so that no request left the machine.
The exit status of `check.sh` was 0.
Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.113 (main, 96cbcca, 2026-12-03)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent.l4                           1       369       1        0         1 |      1       369       1        0  same
vf-builders.l4                                 0         0       0        0         0 |      0         0       0        0  same
vf-cases-mirror.l4                             0        54       0        0         0 |      0        54       0        0  same
vf-cases-seat-offeror.l4                       0       100       0        0         0 |      0       100       0        0  same
vf-cases-seat.l4                               0       142       0        0         0 |      0       142       0        0  same
vf-law-agreement.l4                            0         0       0        0         0 |      0         0       0        0  same
vf-law-exchange.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-law-offer.l4                                0         0       0        0         0 |      0         0       0        0  same
vf-law-reply.l4                                0         0       0        0         0 |      0         0       0        0  same
vf-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vf-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vf-seat-offeree.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-seat-offeror.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-tests-sections.l4                           0       145       0        0         0 |      0       145       0        0  same
vf-tests.l4                                    0       680       0        0         0 |      0       680       0        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
TOTAL (17 modules)                             1      1490       1        0           |      1      1490       1        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 1, verbatim:

```
fetch-main-l4: warning: could not look up the newest release (network failure?); using the newest build already cached, l4-ide-build-113. It may not be the newest main build.
```

**Run 2: the development build against build 98.** `L4=<saved copy> L4_MAIN_BUILD=98 L4_MAIN_TIMEOUT=900 ./check.sh` (no `L4_MAIN`; build 98 was already in the cache, so nothing was fetched); exit status 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
tests-independent.l4                           1       369       1        0         1 |      1       369       1        0  same
vf-builders.l4                                 0         0       0        0         0 |      0         0       0        0  same
vf-cases-mirror.l4                             0        54       0        0         0 |      0        54       0        0  same
vf-cases-seat-offeror.l4                       0       100       0        0         0 |      0       100       0        0  same
vf-cases-seat.l4                               0       142       0        0         0 |      0       142       0        0  same
vf-law-agreement.l4                            0         0       0        0         0 |      0         0       0        0  same
vf-law-exchange.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-law-offer.l4                                0         0       0        0         0 |      0         0       0        0  same
vf-law-reply.l4                                0         0       0        0         0 |      0         0       0        0  same
vf-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vf-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vf-seat-offeree.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-seat-offeror.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-tests-sections.l4                           0       145       0        0         0 |      0       145       0        0  same
vf-tests.l4                                    0       680       0        0         0 |      0       680       0        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
TOTAL (17 modules)                             1      1490       1        0           |      1      1490       1        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 2, verbatim:

```
(empty)
```


Read: both runs print `TOTAL (17 modules)` with 1 error(s), 1490 satisfied, 1 failed and 0 refused on the development build and the same four counts on the main build, and every module is `same`; the exit status is 0 (run 1) and 0 (run 2), because the one failed assertion, which is also the one error, is the declared expected failure of `tests-independent.l4` (section 14); the other 16 modules have no error and no failed assertion, and the 11 that hold no assertions only had to type-check on both builds.
The diagnostics were read, not the exit codes: `check.sh` counts error diagnostics and assertion lines, and it does not see a different `#TRACE` outcome (this encoding has no `#TRACE` and no regulative rule).
Equal counts do not prove that the same assertions passed on each side; they do show that no module is rejected by build 98 or by the newest cached main build, and that each module finished in the time `check.sh` allows.
**Other checks:**
- `python3 -I srcrefs.py check --strict` over the deposited source and every nouns and law module of this row and the two copied modules (`vf-nouns.l4`, `vf-law-offer.l4`, `vf-law-reply.l4`, `vf-law-exchange.l4`, `vf-law-agreement.l4`, `vj-nouns.l4`, `vj-law-fristen.l4`): 188 src: lines, 94 runs, 140 locators, 0 problems (every `-- src:` line is a verbatim line of the deposited file, every `@ref` is covered by the quotation above it).
- `register-validate.mjs fork-register registers/fork-register.json` with `L4_GO_SCHEMA_DIR` set to the schema directory of `legalese/l4-pipeline` (`spec/schemas`): ok, 17 rules checked, 2 skipped (`cross-refs-resolve` and `peer-subjects-agree`, which need files this subject does not have).
- Every quotation in the register was compared with the deposited section texts (this row's bundle and the sibling's) by a script: 32 of 32 found.
- `shasum -a 256` of each of the 15 new `.txt` files equals the `text_sha256` of its `.meta.json`.
- A search of the modules for `YMD`, `REFUSE`, `#TRACE` and any `NOT` not followed by an opening bracket found nothing outside comments in this row's own modules; the copied `vj-law-fristen.l4` has one `NOT` that is bracketed on the outside, `(NOT ...)`, and was left as copied.
- A negative control of the test harness (section 8): one expected state of `vf-tests.l4` flipped in a scratch copy of the first version of the file gave 1 failed and 289 satisfied assertions, and exit status 1.
- Four mutants of the law (the same-day tie of a bid, a second acceptance one day late, a withdrawal on the last open day, the notice-deadline gate removed), each applied alone to a scratch copy on the development build, make 3, 4, 3 and 6 assertions of `vf-tests.l4` and `vf-tests-sections.l4` fail (section 15, item 4). Four mutants of the second fix round (the withdrawal-and-rejection tie rule removed, the guard against an answer that arrived before the offer removed, the check for a notice sent before the receipt removed, the same guard for the new offer removed) make 6, 7, 3 and 3 fail (section 16). Four mutants of the third fix round (the can-accept tie rule removed, the bound-and-contract tie rule removed, the rule that a rejection is no new offer removed, the new-offer arrival check made always false), each applied alone to a scratch copy on the development build, make 6, 8, 2 and 4 assertions of `vf-tests.l4`, `vf-tests-sections.l4` and `vf-cases-seat.l4` fail (section 17).
- The development build of the fourth fix round and of the fix after it (section 19) is a newer binary than the one the earlier rounds used (`encoding.json` records its hash). The earlier rounds' mutants were not run again, and the tie rules that the third round's mutants removed were replaced in the fourth.
- Mutants of the fourth fix round, each applied alone to a scratch copy on that development build and run over `vf-tests.l4`, `vf-tests-sections.l4` and the three case files, with the number of assertions that fail: the tie on the day of a present offer removed, 33; every lapse on the day of an event made a tie, 3; a question in a tie always answered no, 40; never answered, 61; `can the offeree still accept` in a tie always no (the first form of the round), 3; `is the offeror bound` in a tie no unless the other order gives a contract (the first form), 1; `can the first offeror accept the new offer` in a tie never answered, 11; a withdrawal and a death of one day taken as the withdrawal, 2; a death of a day yielding to the answer, or to the end of the exchange, of that day, 17; the withdrawal-and-rejection state made unknown, 2; the notice of the receipt day read as after it in the duty question, 5; that notice giving no answer even where a condition fails, 1. `tests-independent.l4` gave 369 satisfied and 1 failed under each.
- Mutants of the fix for the blind review of the fourth round (section 19), in its narrowed form, each applied alone to a scratch copy on the same development build and run over the same five modules: the condition that the offer was made to a person absent dropped, 31; the condition that the offer binds dropped, 5; a withdrawal dated the day the offer reached left out of the guard, 49; the guard on how the first offer ended removed, 18; the guard on the state removed, 16; the guard on the duty to tell of lateness removed, 12. `tests-independent.l4` gave 369 satisfied and 1 failed under each. The mutants of the earlier rounds were not run again.
**Not run:** a read of the encoding by a domain expert; any check against a German commentary or a court decision; any run of the RUML tool or of any decision-tree tool.

## 8. What the tests found

On the development build every assertion of `vf-tests.l4` (680), `vf-tests-sections.l4` (145) and the three case files (296) is satisfied, and the same counts hold on build 98 and on the newest cached main build, 113 (section 7).
The expected values were written by the encoder from the German text and the calendar, the weekdays from a date calculation made outside the encoding; the working for each scenario is in the comment above it.
The encoder wrote every expected value of these five files; the independent author's are in `tests-independent.l4` (section 14).
**A check that the harness can fail.**
One expected state of `vf-tests.l4` (case A1, 9 March, `a contract has been made on the offer`) was changed in a scratch copy to `the offer is open to the offeree`; `l4 run` on the copy reported 1 assertion failed and 289 satisfied, and exited with status 1.
That shows the harness can fail; it says nothing about whether the encoding is right.
**What running the modules turned up, and what was done:**
- The first cases module, which imported both seats, did not finish on build 98 within the 300 seconds `check.sh` allows, while other sessions' builds loaded the machine.
  Two changes were made together: the course of the exchange is now computed once and passed to the questions (section 3), and the cases were split into three modules.
  Because they were made together and the load varied, I cannot say which of the two mattered.
  In the first record runs build 112 took 1 minute 28 seconds for the 16 modules and build 98 took 17 minutes 2 seconds. The independent reviewer measured the same modules on a quiet machine: 26 seconds with build 112 and 267 seconds with build 98, the slowest module `vf-cases-mirror.l4` at 73 seconds on 98 (1 second on 112); the slow modules are the two seat modules, which carry no directive, and the case modules that import them; the reviewer found that assertion count and the arity of a call are not the cause, and did not isolate the construct. "Build 98 re-checks shared imports along every import path" is a hypothesis, not a finding. The time is not a finding about the law.
The default `L4_MAIN_TIMEOUT` of 300 seconds does not trip on a quiet machine; at the load the machine had during the first record run (a load average of 80 to 100) modules ran several times slower, and a module that trips the limit should be run alone, with `L4_MAIN_TIMEOUT` raised, before it is treated as a finding.
- A withdrawal and an acceptance on the same day made the whole timeline `NOTHING`, including the days before; the ending of such a day now has a constructor of its own, and the state is `NOTHING` only from that day (test A9c).
- An unused constructor of `How an offer ended` was removed.
- `srcrefs.py check --strict` rejected `@ref` lines with no quotation line in the same block; the quotation lines were added.
- Two forms did not parse: a `CONSIDER ... WHEN ...` written on one line, and a list literal written `LIST (Date 3 4 2026, Date 6 4 2026)`; helper functions and `LIST (Date 3 4 2026), (Date 6 4 2026)` replaced them.
**What reading the text against the brief found:**
- the brief expected the telephone to be a likely fork on "present"; the text of § 147(1) sentence 2 names it (fork F2);
- § 152 has a second sentence (§ 151 sentence 2 applies), and § 153 says "vor der Annahme", which does not order two events of one day; both are in the code (forks F14, F18).
**What the independent test and review found afterwards:** section 14 and section 15.
The register records the readings seen, with the best case for each one not taken.

## 9. WHAT L4 SHOWS HERE THAT A TREE CANNOT

A decision tree for an offer asks "was the acceptance in time?", "could the offeror tell?", "was the notice prompt?" and returns a verdict.
A tree that asks only that has one branch for several fact patterns that give different days here, because the answer turns on a day counted from another day, on the order of two events, or on an event that comes after the day asked about.
The brief's comparison is with decision trees of Boolean criteria whose nodes come out true, false or undefined, the format RUML 1.0.0 of Rulemapping.
I did not run a tool of that format and did not read its specification, so what is said below about a tree is about a tree of Boolean nodes in general; "the published format does not give a place for it" is the brief's wording for such a gap when no tool was tested, and it is not a finding of this row.
The states in the tables were computed by running `l4` (a development build, and main builds through `check.sh`) on the law layer or a seat; each is asserted in `vf-tests.l4`, `vf-cases-seat.l4`, `vf-cases-seat-offeror.l4` or `vf-cases-mirror.l4`, with the expected value worked out by hand from the text and the calendar.
The weekdays were taken from a date script that does not use the encoding: 2 March 2026 was a Monday, 9 and 16 March Mondays, 14 March a Saturday.

### Scenario 1: one offer by letter, eight acceptances, and what each one leads to (the wall provisions § 149 and § 150(1))

Facts: an offer by letter reached the offeree on Monday 2 March 2026.
The offeror named no time.
The offeror may expect an answer 7 days later, Monday 9 March (§ 147(2), counted by § 187(1) and § 188(1), the input period being 7 days); a letter takes 3 days on regular carriage; a notice of lateness is prompt within 3 days after the answer reached the offeror.
The offeree posts an acceptance.

| the acceptance | what the encoding says, from the first day | tests |
| --- | --- | --- |
| sent Thursday 5 March, reaches Monday 9 March, the last day | open through 8 March; a contract from 9 March | A1 |
| sent Friday 6 March, reaches Tuesday 10 March, a day late; regular carriage would have brought it on 9 March; the offeror could tell from the postmark; the offeror's notice goes out Thursday 12 March | open through 9 March; from 10 March a new offer of the offeree, open to the offeror through Tuesday 17 March; lapsed from 18 March; no contract | A4a |
| the same, notice sent Friday 13 March, the last prompt day | the same as the row above | A4d |
| the same, notice sent Saturday 14 March, one day after the last prompt day | open through 9 March; a contract from 10 March, the day the acceptance arrived | A4e |
| the same, no notice ever, or notice sent Monday 16 March | a contract from 10 March | A4c, A4b |
| the same, notice sent Monday 9 March, before the acceptance arrived | a new offer from 10 March through 17 March | A4f |
| the same acceptance, but nothing on it showed that it was sent in time, and no notice sent | open through 9 March; a new offer from 10 March through 17 March; lapsed from 18 March | A5 |
| sent Saturday 7 March, reaches Wednesday 11 March | open through 9 March; lapsed 10 March; a new offer from 11 March through 18 March (regular carriage from 7 March would have brought it on 10 March, after the last day) | A6 |

A tree that asks "was the acceptance in time?" answers no for every row from the second down; the rows differ in whether there is a contract, from which day, and what is open to whom.
The row "notice sent 14 March" says that a contract exists on 10 March, a day on which nobody could yet know the notice would be late: § 149 sentence 2 says the acceptance "gilt als nicht verspätet", and the encoding computes the state from the facts as they stand, so the day asked about depends on an event four days later (fork F10).
The state on 10 March in the row "notice sent 12 March" is a new offer: the two rows differ only in the date of one letter, two days apart.
Taking each of the facts out in turn (the postmark, the notice, the day of sending) changes the outcome, and the arrival day alone does not decide it.

### Scenario 2: the new offer is an offer with its own clock (§ 150(1), § 147)

Facts as in scenario 1, row 2 (the acceptance reaching on 10 March, the notice sent on 12 March): the late acceptance is a new offer, made by the offeree on 10 March.
Open to the first offeror through 10 March + 7 = Tuesday 17 March.
The first offeror's acceptance reaching Thursday 12 March makes the contract on 12 March, on the new offer (A4a2, case C2).
The edge is asserted for a new offer made on 13 March (A3: a late acceptance sent Monday 9 March and reaching Friday 13 March), open through 13 March + 7 = Friday 20 March: an acceptance reaching on the last day is in time (A3d), one reaching Monday 23 March is not (A3c).
While it is open the offeree is bound by it (§ 145; case C asks `am I bound by my new offer on a day`).
A tree built on "was the acceptance in time?" has one offer and one verdict; here the roles flip, a second clock starts on 10 March, and "can I accept" and "am I bound" are asked of different people about different offers on the same day.

### Scenario 3: an offer made to a person present can be accepted only at once (§ 147(1))

An offer by telephone on Tuesday 3 March 2026, no time set.
Not answered: the offer is open on 3 March, because the day of the exchange counts as open (fork F28), and lapsed from 4 March (C2).
Accepted during the call: a contract on 3 March (C1).
Accepted by e-mail that evening, after the call: not at once, so late, so a new offer to a person absent from 3 March through 3 + 7 = Tuesday 10 March (C3); the offeror's acceptance reaching Friday 6 March makes the contract on 6 March (case G, asked from both seats and agreeing).
Accepted by a call-back on Wednesday 4 March: a new offer to a person present, which the first offeror can accept only at once: accepted during that call, the contract is made on 4 March (C5); not answered in that call, it is open on 4 March and lapsed from 5 March (C5b).
The "sofort" itself is a yes or no the person states (fork F1); what the timeline adds is what follows: the way the late answer was given decides how long the new offer lives.

### Scenario 4: a time the offeror set, a Saturday, and a holiday (§ 148, § 193 by § 186)

The offeror sets Saturday 14 March 2026 for the answer.
§ 193: a Saturday is not a working day, so the last day is Monday 16 March; an acceptance reaching on Monday 16 March is in time and makes the contract that day (B1, case F), and one reaching on Tuesday 17 March is late (B1b).
With Monday 16 March a public holiday at the place (an input), the last day is Tuesday 17 March (B5, case F2), and an acceptance reaching on 18 March is late, with a new offer from 18 March through 25 March (case F3).
A last day of Friday 1 May 2026 with 1 May a holiday moves to Monday 4 May, and does not move if the holiday is not given (B2, B2b).
A tree node "did the acceptance reach by the day the offeror named?" answers no on 16 March against 14 March; the encoding says yes, and what moved the day is a calendar rule plus a list of holidays that differ by Land.
Whether § 193 applies to a time the offeror set at all is fork F5, and whether the time runs to arrival or to dispatch is fork F6; the answers above are the readings taken.

### Scenario 5: the offer that ends before the answer, and the day order of two events (§ 145, § 153)

An offer that does not bind (§ 145), withdrawn on Friday 6 March, with the acceptance reaching Monday 9 March: no contract, and the offer was withdrawn from 6 March (A9b); withdrawn on Monday 9 March, the day the acceptance arrived: the state from 9 March is `NOTHING`, because no time of day is modelled and the text does not say which came first (A9c).
The offeror dies on Thursday 5 March, a different will to be assumed: the offer lapsed on 5 March and the acceptance of 9 March makes no contract (A10); the same death on 9 March, the day the acceptance arrived, gives no answer on whether there is a contract, because one order of the two gives one and the other does not (A10c, fork F14); without a different will, the contract is made on 9 March whatever the order (A10b, A10i). The same holds for an offer by telephone: withdrawn on the day it was made, and answered with changes by a call back that the offeror accepts, it may have lapsed with the first call before the withdrawal came, so whether there is a contract is again unknown (P1), while the same offer withdrawn with no answer makes none in either order (P5).
These are orderings: the same facts in a different order give a different contract here, and a tree whose nodes are the Booleans "died?", "withdrew?", "accepted?" would need the order as a further input.

## 10. Copied modules

The period counting of §§ 187 to 193 is the sibling row's, copied byte for byte and imported by name.
The brief named `vj-law-period.l4` and "whatever it imports"; the module that holds the counting is `vj-law-fristen.l4` (§§ 187 to 193), and `vj-law-period.l4` holds the lengths of limitation periods (§§ 194 to 202), which this slice does not use.
So the copy is the closure of the functions this row calls: `vj-law-fristen.l4` and what it imports other than the libraries, `vj-nouns.l4`.
`vj-law-period.l4` was not copied.

| module | source folder | commit | sha256 |
| --- | --- | --- | --- |
| `vj-nouns.l4` | `subjects/de/bgb-1896/encodings/legalese-sonnet-5.5/` | c70407275 (last changed in 1dfd1d980) | `bcaac4cce0b5929a11a9a74cbe6e0f248a29d5644bb12ad9b5f26232b17f21ab` |
| `vj-law-fristen.l4` | `subjects/de/bgb-1896/encodings/legalese-sonnet-5.5/` | c70407275 (last changed in 1dfd1d980) | `9b8a24433c7318153df723f3bbef0f612e51365614606cf2025cd7fb802b5044` |

`diff` against the source folder showed no difference at the time of copying.
`vj-nouns.l4` declares 21 types, of which this row's modules refer to two by name (`Start of a period` and `Part of a month`, through the counting); the other 19 belong to the limitation encoding and are in scope here unused. No name of this row's own types, constructors or fields is meant to collide with one of them, and every module of this row checks, which a collision would stop.
`check.sh` was copied from the sibling row with its table of expected failures replaced by this row's one entry (`tests-independent.l4`, 1); `fetch-main-l4.sh` and `srcrefs.py` are byte for byte the sibling's (`71dcc742fd85f0edefe657f4d154744be6376478429ecd6e534196d38679c4d3` for `srcrefs.py`, `a57bc127cc15ff0e8e56d2793a9b156ac70cff0c3a9104b93ecd9f7138af34a9` for `fetch-main-l4.sh`).

## 11. Open questions for a German-law expert

Each is a place where the text did not settle the matter and the encoder took a reading; the fork number says where the readings are set out.

1. From which day is there a contract where the offeror delays the notice of a late answer: the day the answer arrived, or the day the notice became overdue? (fork F10)
2. Does a time for the answer run to its arrival or to its dispatch? (fork F6)
3. Does § 193 move a last day the offeror set, and not the day of § 147(2)? Does it move a day to which the answer must reach? (fork F5)
4. How long is a new offer under § 150(1) open, and does it follow the way the late answer was given? (fork F11)
5. What does "sofort" mean for an offer made to a person present, and which technical means make an offer one to a person present? (forks F1, F2)
6. Does a time the offeror set override "nur sofort" for an offer to a person present? (fork F7)
7. How is "unter regelmäßigen Umständen" measured, and is the expected day itself in time? (fork F3)
8. From which event does a number of days the offeror set begin? (fork F4)
9. How soon must a notice under § 149 go out, and does the section reach an acceptance with changes? (forks F8, F9)
10. Is an offer whose binding was excluded still an offer that can be accepted until it is withdrawn? (fork F13)
11. Is an answer that reaches an offer already withdrawn, or lapsed by death, a new offer? (fork F12)
12. What follows where "ein anderer Wille des Antragenden anzunehmen ist" (§ 153)? (fork F15)
13. When does an offer end where an acceptance needs no declaration (§ 151 sentence 2, § 152 sentence 2)? (forks F16, F18)
14. What rebuts "im Zweifel" in § 154, and what does § 155 leave where the third condition fails? (forks F19, F20)
15. Does "Beurkundung" in § 154(2) mean only a notarial recording? (fork F25)
16. Whose holidays count when § 193 moves a last day: the place where the answer is given or the place where it arrives? (fork F26)
17. What is the answer to "can I accept" before an offer made to a person absent has reached me? (fork F27)
18. Is an offer made to a person present open on the day it was made? (fork F28)
19. What is the state of a bid that a knock-down is given to after it has lapsed, and what when a higher bid or a closing falls on the day of the knock-down? (forks F21, F29)
20. What does an answer that reached the other side before the offer reached the offeree mean? (fork F30)
21. How early may a notice of lateness have been sent and still count as "schon vorher geschehen", and what of one dated the day the late answer arrived? (fork F31)
22. Where an offer made to a person present is withdrawn, or its maker dies, on the day it was made, does the answer depend on whether this came during the exchange, and how is that to be shown? (forks F14, F28)
23. How are a withdrawal or a death and an answer of one day ordered where the facts give no time? (fork F14)
24. What does a withdrawal of a binding offer to a person absent mean where it is dated on or before the day the offer reached, and does § 130(1) sentence 2 reach an offer made to a person present by analogy? (fork F32)

## 12. What was not done, and what was not checked

- No domain expert has read this row against the text. The independent test author and reviewer are not domain experts, and the tester's 16 rows that could not be written and the surrogates are listed in section 14.
- No time of day is modelled: an offeror's deadline fixed at an hour is outside it (fork F24), and where two events fall on one day a question is answered only where every order gives the same answer (fork F14).
- Not modelled: a withdrawal that reaches the offeree before or with the offer (§ 130(1) sentence 2). Where the withdrawal day of a binding offer to a person absent is on or before the day the offer reached, every question that asks for the day gives no answer, and the seats say so (forks F13, F32).
- In a tie where the new offer is later answered with changes, the other order's state is unknown (fork F23), so `can the offeree still accept` the first offer has no answer from the day of that second answer, although every order gives no.
- In a tie the row asks both orders even where the facts rule one out: a person who accepted a new offer in a later call was alive then, and with a death of that day the row may give no answer where only one order is possible (fork F14).
- After an offer ended by withdrawal, or by death with a different will, the row answers that there is no contract even if the other side then accepts the answer as a new offer; whether that answer is a new offer it leaves open (fork F12).
- One round after a new offer is followed (fork F23).
- A time set inside the late answer that makes the new offer is not modelled (fork F11).
- The row cannot state a rejection and an acceptance on the same day, or two answers to one offer (one answer per round, fork F23); fork F14 says how every stateable tie is answered.
- Sections 121 and 128 are not deposited and not encoded; § 130(1) sentence 2, (2) and (4) are deposited and not encoded; the days an offer and an answer reached the other side are inputs.
- The public holidays of a place and year are an input; none is built in.
- The texts are the site's reading versions on 2026-11-30 and may change with the next amending law.
- The figure for the other reading in each fork is a hand calculation, not a run.
- The register has no cross-reference file or peer subject, so two of its rules were skipped by the validator.
- The proposed text for the subject's `display_name`, the `NOTICE` and the README row, and for the amended sentence of the subject's `SOURCE-LICENSE.md`, is in the handback of this encoding and not in this row; the integrator edits those files.
- The brief points to the repository's do-not-name scan in `docs/`; a search for its definition found none: `grep -rn "DO-NOT-NAME" docs/` returned nothing, and neither did `git grep -n "DO-NOT-NAME"` over the checked-out tree and over `origin/main` (the whole repository at the base commit).
  So the added lines were instead searched for the words the brief lists, for absolute paths of a user's machine, for the names of private persons and clients, and for any statement of contact with a third party: no hit.

## 13. Files

| file | what it is |
| --- | --- |
| `vf-*.l4`, `vj-nouns.l4`, `vj-law-fristen.l4`, `tests-independent.l4` | the seventeen modules of section 3 |
| `check.sh, fetch-main-l4.sh, srcrefs.py` | copied from the sibling row; `check.sh` runs every module on two builds, `srcrefs.py` checks the quotation lines |
| `encoding.json` | status `draft`, the `not_reviewed` note, the checks and the counts |
| `registers/fork-register.json` | the fork register of section 5 |
| `SOURCE-LICENSE.md` | the terms of the sources, for the sections of this row |
| `../../registers/source-bundle/` | the 15 sections of this row (`bgb-130`, `bgb-145` to `bgb-157`, `bgb-186`) with their `.meta.json`, beside the sibling row's `bgb-187` to `bgb-218` and `bgb-stand` |

## 14. Independent testing

A second author wrote `tests-independent.l4` (370 assertions) from the German text and six counting conventions, through the offeree's seat only, by thin wrappers that state no rule.
The author fixed 152 expected rows before opening any module of this row (their sha256 is `26b1cec84ca53317c9db5696fa0cc0571609aa3707fd589319495a87da04c1ae`) and 129 further day-by-day rows after reading the names and the seat descriptions and before any run (sha256 `3fc5f0fad21cd5860b648363a23dea54cd9ecc12a06be63f2ae4e31ff27e706a`); the two files are not in the row.
No expected value was changed after a run.
The open standards were fixed once in the file's header: 2 days for a prompt notice, 5 days for a new offer, and the carriage time added by hand to the days to expect an answer.
**Result on the first version of this row:** 357 satisfied, 13 failed, 0 refused, the same 13 on builds 98 and 112.
**Result now:** 369 satisfied, 1 failed, 0 refused; the one failure is line 329, case I3, read from the run's `Range` line.
`check.sh` compares counts, so it would pass a different single failure; the line was read from the run, and the declared expected failure is the one assertion and the reason below.
**What was found, by cause, and what was done:**
- **A, case I3 (1 assertion).** The offeror excluded being bound and a timely acceptance arrives. The author expected NOTHING (the text does not say how an unbound offeror gets out); the encoding says a contract (fork F13). The author, after reading F13, leans to the encoding. **Declared**, not changed: an expected failure in `check.sh` and in `encoding.json` (`expected_red`), with the reading added to F13 as `nothingBecauseTheTextIsSilent`. No twin function.
- **B, cases P16a, P16b, P-0302-acc and P-0302-bnd (4).** An offer made to a person present, asked on the day of the exchange: the author expected yes for can-accept and for bound; the first version said no, because it read the state at the end of the day, while its own last-day question answered that day. The author found the inconsistency; **changed** (fork F28): a day counts as open up to and including the last day, for an offer to a person present as for one to a person absent. This is a convention of day granularity and not something § 147(1) says; the end-of-day reading and a third reading (NOTHING on the day of the exchange) are the live alternatives with their best cases, and the cost of the taken reading (the seat says yes on a day when an acceptance after the call fails) is in F28 and in the seat's descriptions. Recomputed in `vf-tests.l4`: the cases C2, C4, C5 and C5b, five assertions (C2 on 3 March, C4 on 3 March, C5 on 3 March, C5b on 3 and 4 March). The order was: the reading changed (fork F28), the old expected values failed at exactly those five lines, and the new values were then written from fork F28's convention (an offer to a person present is open on the day of the exchange and lapsed from the next; a new offer to a person present likewise). Those five are values of a convention that the code was changed to produce: § 147(1) with the end-of-day state of fork F24 gives the old values. They were not written before the module was first run, and the comments in the file say so.
- **C, cases V5 and V6 (2).** A knock-down to a bid that had already lapsed (outbid, or the auction closed without a knock-down): the author expected the bid to stay lapsed, the first version said NOTHING for every day. **Changed** (fork F21, with the same-day tie as fork F29): the bid stays lapsed from the day of the lapse; two expected values of `vf-tests-sections.l4` were revised for it, in the same order (the reading changed, the old values failed at exactly those two lines, the new values were written from § 156 sentence 2), and the days before the lapse are now asserted.
- **D, cases L1-0302-acc, L2-0302-acc, L2-0303-acc, L3-0302-acc, L3-0303-acc and L3-0304-acc (6).** Can-accept before an offer made to a person absent has reached the offeree: the author expected NOTHING (as for "bound"), the first version said no. **Changed** (fork F27): NOTHING, with the other reading (no, because § 130(1) sentence 1 says the offer is not effective before it arrives) as the live alternative.
**Rows the author could not write (16).** For each, whether the gap is deliberate or a gap in the encoding:
- P8, B8, N3: the standard is an input (the answer "while the exchange went on", the days that count as prompt, the days a new offer stays open), so any value the author chose decided the answer. Deliberate: forks F1, F9, F11.
- P13, N9, R1 to R4: reject then accept, or accept then reject, in one exchange; a rejection said to a third party; the seat takes one answer per round. Deliberate for the model (fork F23, one answer per round); a gap for a person who changed their answer, who cannot say so.
- F32, F33: a Frist that starts at the beginning of a day (§ 187(2)). A gap: the copied counting module has it, the seats' time inputs do not.
- Z5, Z6: the date of "a different time provided" (§ 152): the input is a yes or no, and the section is then not engaged and answers NOTHING. Deliberate: fork F18.
- D7: the offeree dies and an heir accepts. Out-of-scope row of the coverage table; deliberate.
- H3: what a contract is where § 155's third condition fails: the seat asks no such question, and the section does not say. Deliberate: fork F20.
- T1: § 157, inert by design. Deliberate: fork F22.
- B9: a notice lost in the post has the same input as B1 and was folded into it.
**Surrogates.** F7 to F13: two weeks written as 14 days, one month from 30 January written as the last day 28 February (2026) or 29 February (2028); §§ 188(2) and 188(3) are not exercised through the seat, only § 193 and the day counting are. A gap: the seat's time inputs are a last day or a number of days, not weeks or months.
**Mapped.** H4 and H5 ("§ 155 applies = no") are written as NOTHING, the only way the seat's question can say the section is not engaged. Deliberate: fork F20.
**A change to the frozen file in the third fix round.** The exported question of § 154(2) was renamed from `is the contract presumed not made until it is notarised` to `is the contract presumed not made until the Beurkundung has taken place`, because the old name invited a user with a non-notarial recording to answer no and get no presumption (fork F25). The file is changed only by that name in its 6 assertion lines, in one commit with the row's rename (the file cannot compile apart from the row). Proof: the word diff of the file is `it is notarised` to `the Beurkundung has taken place` on those 6 lines; replacing the new name by the old in the three changed files gives the previous files byte for byte; no line moved; the file's result is the same before and after the rename (369 satisfied, 1 failed at line 329) on the development build.
**Not independently asserted.** The offeror's seat, and the question `can the offeror still accept my new offer on a day`: the encoder's mirror cases ask both seats with the encoder's own expected values, and no independent author did. A gap.
**Finding: carriage is not an input to § 147(2).** The seat counts § 147(2) from the day the offer reached the offeree and takes the whole expected-answer period as one number; the carriage figure is read only for § 149 (`vf-law-offer.l4`, `the offeror had to tell the offeree that the answer was late`). Deliberate (fork F3: the person's one figure for the whole period); a user who thinks in consideration time plus carriage adds them, as the author did.

## 15. The review of the first version, item by item

An independent reviewer read the first version of this row (before the fix round) and ran mutants of the law; what follows answers each numbered finding and each question put to the review.
Where a finding asks for a change, the change and the test that now guards it are named.
1. **Notice deadline answered where § 149 imposes no duty (wrong).** Fixed: `the last day on which the notice of lateness is still prompt` is answered only where the duty exists and is NOTHING elsewhere. Guarded by nine assertions in `vf-tests.l4` (questions group) and two in `vf-cases-seat-offeror.l4`; the reviewer's mutant that removed the gate is now caught.
2. **A knock-down after a lapse made every day NOTHING (wrong).** Fixed (fork F21): open before the lapse, lapsed from it; days before the lapse are asserted.
3. **F21's same-day tie answered the contract where F14 answers NOTHING (overstated).** Fixed (fork F29): NOTHING from the tie day, open before; asserted.
4. **Three surviving mutants (m3 same-day tie, m8 a second acceptance one day late, m9 a withdrawal on the last open day).** Each is now caught: cases A3f (one day after the new offer's last day, beside A3c), A9g (withdrawn on the last open day), A9h (withdrawn the day after) and the tie assertions; the four mutants were re-run on the development build against `vf-tests.l4` and `vf-tests-sections.l4`, and each fails at least three assertions.
5. **§ 154(2) "Beurkundung" read as notarisation with no fork (unsupported).** Registered as fork F25 with the best case for each reading; the inputs now use the text's word and leave to the person what counts.
6. **§ 130 not deposited (unsupported).** Deposited (15 sections); § 130(1) sentence 1 is cited at forks F6, F10, F26 and F27, at the nouns `Offer` and `Answer`, at `the answer reached the offeror in time` and at `the day the contract was made on the course`; § 130(3) at the § 153 functions; § 130(1) sentence 2 in fork F14. `the way the new offer was made` has its `@ref` to § 150. No computed day changed for this item.
7. **F5 against F3 (overstated).** Made consistent by saying why they differ: the counting of §§ 187(1) and 188(1) is borrowed as arithmetic to turn the person's figure into a day, and § 193 is a rule that moves a day by law and is not extended; the omitted argument (the person's figure already includes the rest days, so moving again would count them twice) and the tension with "abzugeben" are added to F5, and the alternative "both" is the movedForEveryLastDay reading.
8. **Whose holidays count under § 193 (unsupported).** Registered as fork F26; the seat descriptions say which place the encoding takes.
9. **Nits.** `vf-law-reply.l4` now cites fork F18 for § 152 not being engaged (and F18 says so); the load note of `encoding.json` no longer repeats a word; this file no longer names a log that is not in the row; the seat answer on days after the last day that § 149 sentence 2 saves is explained in fork F10 and in the seat's description, and the notice input says what leaving it out means; fork F23 is described once; the heading of case A3c is renamed "three days after its last day" and `vf-tests.l4` was re-run: no result changed (the heading names a section nothing refers to); the run times measured by the reviewer are in section 8.
(a) **Why build 98 is slow, and whether the timeout trips.** Recorded in section 8: a cause was not isolated; a hypothesis is not a finding; the 300-second limit does not trip on a quiet machine.
(b) **The unasserted branches and the definitions without `@ref`.** F21's same-day branch mattered and is fixed and asserted; F23's changed-answer branch matters little and stays unasserted. The two definitions the review named (`the day the contract was made on the course`, `the way the new offer was made`) and the hub `the state of the exchange on the course` now carry an `@ref`; section 3 gives the new count.
(c) **F10, F6, F5 judged from the German text.** The reviewer judged F10 and F6 the better readings and F5's rationale weak; F5's is rewritten (item 7), F6 and F10 now cite § 130(1) sentence 1, and F6's unclear note is rewritten.
(d) **Is § 130 needed for the days?** Not for the arithmetic: every day of arrival is an input. For the readings yes; deposited and cited (item 6).
(e) **The commit message of the commit that added the fork register and `SOURCE-LICENSE.md`, and the A3c heading.** That commit's message names the restructure of the course of the exchange and the three-way split of the case modules; its diff changed only `SOURCE-LICENSE.md`, `registers/fork-register.json` and two comment lines (`vf-law-agreement.l4`, `vf-law-offer.l4`). Both of those changes had landed in the commit before it, which added the law, seats, tests and cases. History was not rewritten, because the independent test author's commits sit on top of it; the correction is here and in the message of the commit that adds this section. The A3c heading was renamed and the run did not change.
10. **Found in the fix round, not by the review: a rejection on the day of the exchange.** The first repair of the present-offer day (fork F28) left an offer made to a person present open, and can-accept yes, on a day on which the offeree had already rejected it by a later call. A probe found it. The rule now is that a rejection reaching the other side on or before the last open day ends the offer. For an offer with a calendar last day this is what the first version already gave; the rule changes an answer only for an offer made to a person present, on the day of the exchange (and for the new offer of a late call), and rests on fork F28's convention, not on a rule of § 146. Cases C7 and C8 guard it.

## 16. The delta review of the fix round, item by item

A second independent review read the fix round (the commits after the independent tests) and left the numbered findings below.
1. **A withdrawal and a rejection on one day gave NOTHING for contract, can-accept and bound (wrong).** Fixed. The tie of a withdrawal and a rejection now ends the offer whichever came first (§ 145: no contract on a withdrawn offer; § 146: a rejection ends it): the state reads `the offer was withdrawn or refused` from that day, can-accept, bound and contract-exists answer no, and the day of a contract is nothing. Expected values were derived by hand before the run: `vf-tests.l4` A9i, `vf-cases-seat.l4` case I2. The tie of a withdrawal and an acceptance or an acceptance with changes keeps the state NOTHING (A9c, A9j) because the order decides whether there is a contract, a new offer or a withdrawn offer; this fix left every question NOTHING there too, and the next review showed that was wrong for the questions both orders answer the same way (section 17 item 1). A rejection and an acceptance on one day cannot be stated (one answer per round, fork F23), so the row answers nothing for it and no probe was possible; fork F14 says so.
2. **The cost of the day-of-the-exchange convention (fork F28) not stated (overstated).** Fork F28 now has a third reading (NOTHING on the day of the exchange) with its best case, says that the taken reading breaks F24's end-of-day state for this one case, and states the cost to the user: the seat says yes on a day when an acceptance after the call fails. The @export text of the offeree's can-accept and is-the-offeror-bound questions and of the offeror's am-I-bound question says that yes on the day of the exchange means "during the exchange". The functions that carry the convention are renamed `the last day on which the offer counts as open` and `the last day on which the new offer counts as open`, because at the end of that day the offer is not open.
3. **The rejection rule described more widely than it acts (overstated).** Corrected in fork F28, in the comment in `vf-law-exchange.l4` and in section 15 item 10: it changes an answer only for an offer made to a person present on the day of the exchange, and it rests on fork F28, not on a rule of § 146.
4. **F27's rationale argued against its own taken reading (overstated).** Rewritten. NOTHING before arrival stays as a scope choice (the arrival day is an input and § 130(1) sentence 1 is cited for it; the effect of an offer before it reaches the offeree is not encoded; the independent tester's frozen row A17 takes the same view), and FALSE (§ 130(1) sentence 1: not effective before arrival) is the live alternative with its best case. `a contract exists on` answers FALSE before arrival because no contract can exist before an offer has reached the offeree.
5. **"Written from the text" for the five C values (overstated).** Corrected in section 14: from fork F28's convention; § 147(1) gives the old values.
6. **"Fixed before the author opened the encoding" for all 370 values (overstated).** Corrected in `check.sh` and `encoding.json`: 241 assertions come from rows fixed from the German text before the author opened any module, and 129 from day-by-day rows fixed after the author read the names and the seat descriptions and before any run (section 14).
7. **§ 130(3) called encoded (overstated).** It is a pointer, now `inert` in the coverage table; the counts are 25 encoded, 2 inert, 12 out-of-scope, 1 deferred.
8. **A notice sent before the receipt (nit).** Fixed: no duty and no deadline where the notice went out before the answer reached the offeror (§ 149 sentence 1, "sofern es nicht schon vorher geschehen ist"); a notice sent on the day it reached was then read as after the receipt (changed in the fourth fix round, section 18 item 2). `vf-tests.l4` A4f, A4g, `vf-tests-sections.l4` § 149 sentence 1, `vf-cases-seat-offeror.l4` case C3; fork F9.
9. **Stale or garbled text (nit).** Corrected: the sentence on the copied `check.sh` (section 10), the status header, the F21 citation in `vf-tests-sections.l4` (now F29), the F3 note. The § 154(2) law function is renamed for the Beurkundung; the exported question keeps the name `is the contract presumed not made until it is notarised` because the independent tests call it by that name (fork F25 says so). The rejection branch cites § 130(1) sentence 1. The label difference between an acceptance with changes after the call (`its time ran out`) and a plain rejection (`refused`) is noted in fork F28; the state on that day is the same.
10. **An answer that arrived before the offer (nit).** Fixed: NOTHING from the day the offer reached the offeree, for the first offer and for the new offer (fork F30); `vf-tests.l4` A14, A14b, A3g.
11. **Messages of unpushed commits.** Not rewritten; section 7 lists each sentence and what is true.

The four mutants of the second fix round were each applied alone to a scratch copy on the development build, and each makes the number of assertions named in section 7 fail in `vf-tests.l4` and `vf-tests-sections.l4`; the scratch copies were deleted.

## 17. The review of the second fix round, item by item

A third independent review read the commits after `3444a9ec8` and left the numbered findings below.
1. **The acceptance ties answered NOTHING to questions that both orders answer the same way (wrong).** Fixed. A withdrawal and an acceptance with changes on one day (A9j, A9k): can-accept, bound and contract-exists answer no from that day (that round made bound and contract-exists NOTHING once any answer to the new offer reached the other side, which was too wide: only an acceptance in time makes the orders differ, section 18 item 4); a withdrawal and an acceptance in time (A9c): can-accept is no from that day, bound and contract-exists stay NOTHING (a contract exists in one order and not in the other). The state and the new-offer question stay NOTHING. Expected values were derived by hand before the run; section 16 item 1 and fork F14 were corrected, and F14 then named an exception for a late acceptance by a later call on the day of a telephone offer; the exception was too narrow and gave a wrong no, and both it and the tie rules of that round were replaced in the fourth fix round (section 18 item 1).
2. **A rejection counted as a possible new offer (wrong, narrow).** Fixed: `the answer counts as a new offer` is JUST FALSE for a rejection whatever happened to the first offer (§ 150 makes only an acceptance one). The one expected value that did not recompute was `vf-tests.l4` A9i's: it was NOTHING when it was added in the second fix round (worked out by hand before that run, but from fork F12's doubt, an answer after a withdrawal, applied to a rejection); it is now JUST FALSE, by hand from § 150. A9l asserts the rejection after a withdrawal.
3. **The fork F28 warning on three of the questions it governs (overstated).** All six seat questions that can say yes on a day of a present offer or a present new offer now carry it, and the wording "open at the end of that day" is replaced by "counts as open on that day". The two seat questions "does the answer count as a new offer" now say that a rejection is never a new offer whatever became of the offer before, and that the carve-out for an offer already withdrawn is for an acceptance (they had said both "no for a rejection" and "no answer if the offer had already been withdrawn").
4. **The § 154(2) name (unsupported).** The exported question is renamed to the text's word, in one commit with the frozen tester file's six calls (section 14, fork F25); its @export sentence no longer says "notarised".
5. **§ 149 "vorher" has no lower bound (unsupported).** Registered as fork F31 with the alternative (only a notice after the offer's last open day counts as already given).
6. **F27 partly done (overstated).** The practical answer (no) is restored as part of FALSE's case, and the rationale says that the independent tester's row A17 reached NOTHING for "bound" with the reason "no answer in sections 145 to 157", which is not this row's reason.
7. **Stale text (nit).** The coverage row for § 147(1), the comments that still said "open at the end of the day" and "counts as in time", and the C7 comment that still said § 146 asks no timeliness of a rejection are corrected.
8. **The F30 guard (nit).** Fork F30 now says that the guard tests arrival only and that `the offeror has to tell the offeree` is not guarded; it is dated 2026-12-02, the day it was added.
9. **"Decision B" without an antecedent (nit).** Replaced by the name of the convention (fork F28).

## 18. The review of the third fix round, item by item

A narrow review read the commits of the third fix round and left the findings below. Every reading in this section is **taken by Claude 2026-12-05, no domain expert has reviewed it**.
Where two things fall on one day and the text gives no order, a question now has a definite answer only where every order gives that answer, and otherwise none (fork F14).

1. **A withdrawal and a later-call answer to a telephone offer of one day said no contract and not bound (wrong).** Fixed, and wider than the review reported: the same held where the answer came by e-mail that evening or by letter on a later day, where no answer came, and for a death with a different will on that day. A withdrawal or such a death on the day of an offer made to a person present with no time set now ties with the end of the exchange (§ 147(1)). The state from that day is unknown, and each question is asked of both orders. Asserted: `vf-tests.l4` P1 to P7 with the controls P1c to P4c and P6c, and case K of both seats.
2. **A notice of lateness dated the day the late answer arrived gave a duty and a deadline (a definite answer the order decides).** Both questions now have no answer; the contract, the new offer and the state are as before, because § 149 sentence 2 saves the acceptance in neither order. The law function `the offeror had to tell the offeree that the answer was late` now answers yes, no or nothing; sentence 2 reads `the conditions of the duty to tell of lateness are met`, in which such a notice counts as after the receipt. Asserted: A4g, A4h (a condition fails: no), A4i, the sections rows of § 149 sentence 1, and case L of the offeror seat. The reading "after the receipt" is the live alternative in fork F31.
3. **A death with a different will on the day of the answer made the contract (a definite answer the order decides).** For an acceptance, the contract, the binding, the day of the contract and the new-offer question now have no answer there, and whether the offer can still be accepted is no; after a changed acceptance or a rejection of that day the contract and the binding are no (A10g, A10h). The claim that § 153's "vor der Annahme" settles a tie of one day is dropped; the earlier reading is the live alternative in fork F14. A death without a different will still gives the contract (§ 153, first clause; A10i).
Two pairs the review did not list follow the same rule: a withdrawal and a death of one day (the state was `withdrawn`; now unknown, A9m, with the control A9m2), and a death and a rejection of one day (the state was `refused`; now unknown, A10h).
4. **No answer where both orders give no (the first offeror rejects the new offer, or accepts it late, after a withdrawal and a changed acceptance).** Fixed by asking both orders: no (A9n, A9o). The three sentences that said more than was true (two in fork F14's earlier text and one in section 17 item 1) are replaced.
5. **A comment stated the row's no after a withdrawn offer as the text's (nit).** The comment of case A9k and fork F12 now say that it is the row's answer.
6. **An unreachable guard (nit).** It went with the tie helpers, which this round replaced; no mutation was needed to show it equivalent.

**Found on a second look at the round's own fix, before the record run.** The first form of the fix answered no for "can the offeree still accept" on the day of a present offer that no answer had reached the offeror that day, and no for "is the offeror bound" on a binding one, although the order in which the event came after the exchange answers yes under the day convention of fork F28. Both now have no answer there. Four values that had passed a first screening run were revised: P4 and P5 "can accept" on 3 March, and P6 "can accept" and "bound" on 3 March, each from no to nothing; the comments of the cases say so.

**Expected values changed in this round, and why.** None was changed to match a run's output.
- `vf-tests.l4` A10c: the state on 9, 20 and 31 March, from a contract to no answer (the reading changed, fork F14; changed before the round's code was run).
- `vf-tests.l4` A4g: must tell, from yes to no answer; the deadline, from 13 March to no answer (the reading changed; before the run).
- `vf-tests-sections.l4` § 149 sentence 1: the notice of 10 March, from yes to no answer (before the run). The other thirteen rows of that group changed their form only (`NOT (...)` or a bare assertion to `EQUALS JUST FALSE` or `EQUALS JUST TRUE`), because the function is now three-valued.
- P4, P5 and P6: the four values named above, after a screening run.
- No value in the seat case files that existed before this round, and none in `tests-independent.l4`, was changed.

The round's mutants are listed in section 7.

## 19. A blind review of the fourth fix round, and what changed after it

A second reviewer read the changes of the fourth fix round against the text without the first review. Two findings were acted on, **taken by Claude 2026-12-05, no domain expert has reviewed it**.

1. **Sentences wider than the code (the day of an offer made to a person present).** The register (forks F14 and F28), the seat's description of "can I still accept", a comment in `vf-law-exchange.l4` and section 18 said that "can the offeree still accept" has no answer on the day of such an offer when an event falls on it. That is so only where no answer reached the offeror that day; where one did, during the exchange or after it, the answer is no (short of the one-round limit of fork F23). They now say so. The code did not change for this.
2. **A withdrawal of a binding offer to a person absent, dated on or before the day the offer reached, was answered as if there were none (a definite answer where § 130(1) sentence 2 may apply).** Now every question about such an exchange that asks for the withdrawal day (seven in each seat) gives no answer, on every day, and so do the law layer's state and its questions that can be left without an answer (fork F32). The two questions that give only the last day for accepting, one in each seat, take no withdrawal day and give a date, so they are unchanged. A withdrawal dated the day after the offer reached has no effect, as before (§ 145); an offer that does not bind, and an offer made to a person present, are read as before. The first form of this change also covered offers made to a person present, which is wider than § 130(1), a rule about a declaration to a person absent; a later commit narrowed it, **taken by Claude 2026-12-05, no domain expert has reviewed it**. Asserted: `vf-tests.l4` A16a to A16k and case M of both seats; for offers made to a person present, A16l to A16n and case N of both seats. Each expected value was worked out by hand before the run; no expected value that existed before was changed. The earlier behaviour and the wider one are live readings of fork F32.
Generated exchanges were also answered by the law layer and both seats on the row as it was before this section and as it is now: 120 exchanges drawn at random, 72 aimed at the offer's day and the days around it and 96 made to a person present: 42,420 paired evaluations, of which 3,396 differ, all of them in the 29 exchanges with a binding offer to a person absent and a withdrawal day on or before the day the offer reached (14 dated that day, 15 earlier). On the changed row every evaluation for those 29 gives no answer, apart from the last day the offer stays open, which does not read the withdrawal day. All 157 exchanges made to a person present, 73 of them with a binding offer and a withdrawal day on or before the offer's day, answer as before, and so do the other exchanges.

Findings of that review not acted on, recorded here: where a tie meets an answer with changes to the new offer, "can the offeree still accept" has no answer although every order gives no (the one-round limit, fork F23); "can the first offeror accept the new offer" answers no in some ties on the row's own reading of fork F12; and where the facts allow one order only, a tie may still give no answer (section 12).

