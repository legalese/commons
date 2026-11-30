# NOTES: BGB contract formation (§§ 145 to 157), encoding `legalese-sonnet-5.5-formation`

**Status, read on 2026-11-30: draft.**
One Sonnet 5.5 agent worked alone from a brief, on 2026-11-30.
No domain expert has read this encoding against the text.
The tests in `vf-tests.l4`, `vf-tests-sections.l4` and the three case files have expected values written by the encoder from the text and the calendar; the head comment of `vf-tests.l4` says its values were worked out by hand before the module was first run.
No independent test author and no reviewer has yet read this row: the independent pass the skill recommends has not been made, and nothing below claims one.
Every reading marked "taken by Claude 2026-11-30" below is the encoder's, and none is a legal ruling.
The file `encoding.json` says the same in its `not_reviewed` field.

## 1. Scope, seats and target

**Scope.**
Sections 145 to 157 of the Bürgerliches Gesetzbuch, as printed on gesetze-im-internet.de and read on 2026-11-30: the binding force of an offer (§ 145), the end of an offer (§ 146), the time for accepting it between persons present and absent (§ 147), a time the offeror sets (§ 148), an acceptance that arrives late (§ 149), a late or changed acceptance as a new offer (§ 150), acceptance without a declaration to the offeror (§ 151), the notarised contract (§ 152), the offeror's death or incapacity (§ 153), the open point and the hidden disagreement (§§ 154, 155), the auction (§ 156) and the reading of contracts (§ 157, inert).
Section 186, which makes §§ 187 to 193 apply to a time set in a legal act, is deposited as the hinge to the counting rules.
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
The state is the one at the end of the day; no time of day is modelled (fork F24).
**The readings to rule on first.**
A German-law reader should rule on these before any other:
fork F10, from which day there is a contract where the offeror delays the notice that an answer was late (the day the acceptance arrived, or the day the notice became overdue);
fork F6, whether a time for the answer runs to its arrival or to its dispatch;
fork F5, whether § 193 moves a last day that falls on a rest day, and for which kind of last day;
fork F11, how long the new offer of § 150 is open;
fork F1, what "sofort" means.
The register is in section 5.
**Prefix and slug.**
The module prefix is `vf` (Formation).
The subject is `bgb-1896`, the sibling row's; this row is a second row of it and the subject's own `subject.json` and `SOURCE-LICENSE.md` name only §§ 187 to 218 (the proposed text for both is in the handback, not in this row).

## 2. Sources

One file per section in `../../registers/source-bundle/`: `bgb-145.txt` to `bgb-157.txt` and `bgb-186.txt`, each with a `.meta.json` (14 sections).
Each section file was taken from the site's per-norm page on 2026-11-30, converted to one line per paragraph, and compared with the text of the same section in the XML the site offers for the whole Code; the comparison found no difference (recorded in each `.meta.json`, field `verified_how`, with the `text_sha256`).
The XML zip fetched again on 2026-11-30 has the sha256 the sibling row recorded on 2026-11-29 for its fetch (`8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3`, and `2989f06f25f0a109e4ae7f9fe7a1583722bff852b00d2fd3277aa9c2a6f00c0b` for the unpacked `BJNR001950896.xml`), and says it was built on 2026-11-20 22:00, so the Stand line of `bgb-stand.txt` (read only here) holds for these sections too: "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226".
The per-norm pages carry no Stand line of their own, so what the encoding reads is the site's reading version on 2026-11-30, not the Reichsgesetzblatt or the Bundesgesetzblatt.
None of the 14 files has a footnote: in the XML each of the 14 norms has a `fussnoten` element and all 14 are empty.
In the XML the sections next to the slice are § 144 and § 158, so no lettered section sits between § 145 and § 157.
The counting of periods and the move off a rest day use §§ 187 to 193, which the sibling row deposited in the same shared bundle (`bgb-187.txt` to `bgb-193.txt`); the encoding quotes § 193 from there in fork F5.
Nothing but the 14 section pages, the site's XML for the Code, `robots.txt`, the imprint and § 5 UrhG was fetched; the 18 requests (robots.txt, the 14 section pages, the XML zip, the imprint and § 5 UrhG) were 20 seconds or more apart by the modification times of the saved files, which show gaps of 21 seconds or more (`fetch.log` lists 15 of the 18; § 186 was fetched about four minutes after the others), with the commons source-fetcher User-Agent.
Three sections that the slice cross-refers to, § 121 (the definition of "unverzüglich" for rescission), § 128 (notarial authentication of an offer and then an acceptance) and § 130 (when a declaration to an absent person takes effect), were read in the XML of the whole Code to see what they say; they are not deposited and nothing is encoded from them (coverage table).
The German is the only authoritative language; every English phrase in the modules is a gloss.

## 3. How the encoding is built

| module | what it holds | assertions |
| --- | --- | --- |
| `vf-nouns.l4` | the nouns: how a statement was made, the kinds of answer, the time the offeror set, the offer, an answer, the notice of lateness, other events, the exchange, the states of an exchange, how an offer ended, the course of an exchange, the state of a bid | 0 |
| `vj-nouns.l4`, `vj-law-fristen.l4` | copied byte for byte from the sibling row (section 10): the counting of days and the move off a rest day, §§ 187 to 193 | 0 |
| `vf-law-offer.l4` | §§ 145 to 149: bound unless excluded, the last day for an answer (§§ 147, 148 with § 193 by § 186), whether an answer reached the offeror in time, the duty to tell of a late answer and the saving of § 149 sentence 2 | 0 |
| `vf-law-reply.l4` | §§ 150 to 153: a late or changed answer as a new offer, acceptance without a declaration, the notarised contract, the offeror's death or incapacity | 0 |
| `vf-law-agreement.l4` | §§ 154 to 156: an open point, notarisation agreed, a hidden disagreement, the auction; § 157 (a heading and its text, no function) | 0 |
| `vf-law-exchange.l4` | §§ 145 to 150 and 153 put together: how the first offer ended, the new offer, how it ended, and the state of the exchange on a day | 0 |
| `vf-seat-facts.l4` | builds the law layer's records from plain facts, so that the two seats cannot disagree about the law | 0 |
| `vf-seat-offeree.l4` | the offeree's 16 questions, each `@export` with an `@desc` on every input | 0 |
| `vf-seat-offeror.l4` | the offeror's 8 questions, the same | 0 |
| `vf-builders.l4` | plain facts to records, for the tests and the cases | 0 |
| `vf-tests.l4` | 50 scenarios, each with the day-by-day state worked out by hand in the comment above it | 290 |
| `vf-tests-sections.l4` | one group per rule of §§ 145 to 156, both sides of every edge | 124 |
| `vf-cases-seat.l4` | cases asked through the offeree's seat, and the questions of §§ 151 to 156 | 95 |
| `vf-cases-seat-offeror.l4` | the same facts asked through the offeror's seat | 59 |
| `vf-cases-mirror.l4` | the key questions of both seats in one module, same facts, same expected answer | 54 |

The law is split along the statute's own structure; the seats call it and restate nothing.
**Which definitions carry a `@ref`.**
Counted by a script that looks for an `@ref` line between a definition and the blank line above it: 40 of this row's 51 law definitions carry one, and none of the 29 seat definitions does, because the seats restate no provision (the sibling row has the same shape: 57 of its 127 law definitions and none of its 34 seat definitions).
The 11 law definitions without one are helpers or composites: `a day is given and falls on or before` in `vf-law-agreement.l4`, and in `vf-law-exchange.l4` `the day of the ending`, `how the first offer ended`, `the day the new offer was made`, `the way the new offer was made`, `how the new offer ended`, `the state of the exchange on the course`, `the state of the exchange on`, `the day the contract was made`, `the day the contract was made on the course` and `the last day the offer stays open`.
The core of the state machine, `the state of the exchange on the course`, is one of them: its provisions are those of the definitions it calls (§§ 145, 146, 150, 153), and a reader finds the `@ref`s there and not on it.
`srcrefs.py check --strict` checks the `@ref`s that exist and cannot find a missing one; putting a `@ref` on each of the 11 is not done.
`vf-tests.l4`, `vf-cases-seat.l4`, `vf-cases-seat-offeror.l4` and `vf-cases-mirror.l4` were generated from one table each (the scripts are not deposited); the generated lines are plain `#ASSERT` lines.
**The computation.**
The facts of an exchange are one `Exchange` record.
`how the first offer ended` works out, once, how the first offer ended: by an answer that is in time (an acceptance: a contract; an acceptance with changes: a new offer; a rejection: refused), by its time running out, by the offeror's withdrawal of an offer that did not bind, or by the offeror's death or incapacity where a different will is to be assumed.
Where the answer is a late acceptance or an acceptance with changes, a new offer is made on the day the answer reached the offeror, and `how the new offer ended` works out how that ended in the same way.
`the course of the exchange` holds the three results; every question reads it, so a question costs one pass over the facts (this was done after the first version of the cases module did not finish on build 98 within the 300 seconds `check.sh` allows; section 8).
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
| 145 | es sei denn, dass er die Gebundenheit ausgeschlossen hat | encoded | the input `the offeror excluded being bound`; a withdrawal of an offer that did not bind, exchange: `the day the offer was withdrawn` (fork F13) | vf-tests A9 to A9f | both (the day of withdrawal is an input) |
| 146 | the offer ends when it is rejected to the offeror | encoded | exchange: `how the first offer ends by the answer and the time alone` (a rejection in time is `it was refused`) | vf-tests A8, A8b | both |
| 146 | the offer ends when it is not accepted in time under §§ 147 to 149 | encoded | exchange: `its time ran out after`; offer: `the answer reached the offeror in time` | vf-tests A2, A3 | both |
| 147(1) sentence 1 | an offer made to a person present can be accepted only at once | encoded | offer: `the answer reached the offeror in time` (for an offer to a person present with no time set the person states whether the answer came while the exchange went on, fork F1); exchange: `the last day on which the offer is open at the end of the day` | vf-tests C1 to C5b; vf-tests-sections § 146 with §§ 147 and 148 | both |
| 147(1) sentence 2 | the same for an offer made by telephone or another technical means from person to person | encoded | the input `how the offer was made` (fork F2) | vf-tests C1 to C6 | both |
| 147(2) | an offer made to a person absent can be accepted until the moment the offeror may expect the answer under regular circumstances | encoded | offer: `the last day on which an answer can reach the offeror` (an input period in days, forks F3, F24) | vf-tests A1, A2, A3; vf-tests-sections §§ 147 and 148 | both |
| 148 | where the offeror set a time, the acceptance can be made only within it | encoded | offer: `the last day on which an answer can reach the offeror` (a last day, or a number of days from the day the offer reached, then § 193; forks F4, F5, F6, F7) | vf-tests B1 to B6, C6 | both |
| 149 sentence 1 | a late acceptance sent so that regular carriage would have brought it in time, which the offeror had to recognise: the offeror must tell the offeree without delay | encoded | offer: `the offeror had to tell the offeree that the answer was late`, `the notice of lateness was prompt` (forks F8, F9); exchange: `the offeror has to tell the offeree that the answer was late`, `the last day on which the notice of lateness is still prompt` | vf-tests A4a to A6; vf-tests-sections § 149 | offeror; offeree sees it through the contract |
| 149 sentence 2 | if the offeror delays the notice, the acceptance counts as not late | encoded | offer: `the late acceptance counts as not late`, `the answer counts as in time` (fork F10) | vf-tests A4b, A4c, A4e | both |
| 150(1) | a late acceptance counts as a new offer | encoded | reply: `the answer is a new offer because the acceptance was late`; exchange: `the day the new offer was made` (forks F11, F12) | vf-tests A3 to A3e, A4a, A5, A6, C3 to C5b | both |
| 150(2) | an acceptance with changes counts as a rejection together with a new offer | encoded | reply: `the answer is a rejection together with a new offer because it changes the offer` | vf-tests A7, A7b | both |
| 151 sentence 1 | the contract is made by the acceptance without a declaration to the offeror, where custom does not expect one or the offeror gave it up | encoded | reply: `the day a contract is made by an acceptance without a declaration`, `a contract made by an acceptance without a declaration exists on` (fork F17) | vf-tests-sections § 151 | offeree |
| 151 sentence 2 | the time the offer ends is the offeror's will, from the offer or the circumstances | encoded | the input `the last day the offer stayed open on the offeror's will` (fork F16) | vf-tests-sections § 151 | offeree |
| 152 sentence 1 | a notarised contract, the sides not present together: the contract is made on the notarisation of the acceptance, unless otherwise provided | encoded | reply: `a notarised contract is made on` (fork F18) | vf-tests-sections § 152 | offeree |
| 152 sentence 2 | § 151 sentence 2 applies | encoded | the same input and function (fork F18) | vf-tests-sections § 152 | offeree |
| 153 | the offeror's death or incapacity before the acceptance does not prevent the contract, unless a different will is to be assumed | encoded | reply: `the offeror's death or incapacity before the acceptance leaves the contract open`; exchange: `the day the offeror's death or incapacity ended the offer` (fork F15) | vf-tests A10 to A10f; vf-tests-sections § 153 | offeree (the question); both (through the timeline) |
| 154(1) sentence 1 | until the parties agree on every point on which a party declared an agreement should be made, the contract is in doubt not made | encoded | agreement: `the contract is presumed not made because a point is open` (fork F19) | vf-tests-sections § 154(1) | offeree |
| 154(1) sentence 2 | an understanding on a single point does not bind, even if recorded | encoded | agreement: `an understanding on a single point binds` | vf-tests-sections § 154(1) | offeree |
| 154(2) | where notarisation was agreed, the contract is in doubt not made until it has happened | encoded | agreement: `the contract is presumed not made until it is notarised` | vf-tests-sections § 154(2) | offeree |
| 155 | a hidden disagreement: what was agreed applies, if the contract would have been made without a term on the point | encoded | agreement: `what was agreed applies despite a hidden disagreement` (fork F20) | vf-tests-sections § 155 | offeree |
| 156 sentence 1 | at an auction the contract is made by the knock-down | encoded | agreement: `the state of a bid on` | vf-tests-sections § 156 | offeree |
| 156 sentence 2 | a bid lapses on a higher bid or a closing without a knock-down | encoded | agreement: `the state of a bid on` (fork F21) | vf-tests-sections § 156 | offeree |
| 157 | contracts are read as good faith and custom require | inert | no function: a standard for the reader, whose results enter as the facts the person states (fork F22) | none | not asked |
| 186 | §§ 187 to 193 apply to the Frist- und Terminsbestimmungen in laws, court orders and legal acts | encoded | the hinge: offer: `the last day on which an answer can reach the offeror` counts a time the offeror set and the days of § 147(2) by the copied `vj-law-fristen.l4` | vf-tests B3, B3c; vf-tests-sections §§ 147 and 148 | through the dates |
| 187 to 193 | counting of periods and the move off a rest day | out-of-scope | deposited and encoded by the sibling row; this row copies `vj-nouns.l4` and `vj-law-fristen.l4` and calls `the last day of a period of days`, `after an event on`, `the day that counts under section 193`; §§ 189 to 192 and the age of a person are in the copy and are not called | the copy's tests are the sibling row's | not asked |
| 121 | unverzüglich defined (ohne schuldhaftes Zögern), for rescission | out-of-scope | not deposited; read in the XML, not encoded; "unverzüglich" in § 149 is an input period (fork F9) | none | not asked |
| 128 | notarial authentication of the offer and then the acceptance | out-of-scope | not deposited; § 152 refers to it for the notarisation of the acceptance, which is a date the person gives | vf-tests-sections § 152 | offeree (the date) |
| 130 | when a declaration to an absent person takes effect (on arrival); a revocation arriving before or at the same time; death or incapacity after the declaration | out-of-scope | not deposited, read in the XML; "Eingang" and "zugegangen" in §§ 147, 149 are the days the person gives for the day the offer reached the offeree and the day the answer reached the offeror; § 130(1) sentence 2 is a pointer for fork F14, and § 130(3) is the rule § 153 builds on, neither encoded | none | not asked |
| 193 | the holidays at the place of the declaration | out-of-scope | which days are public holidays at a place (the Länder differ) is an input list; no calendar of holidays is built in | vf-tests B2, B2b, B5; vf-tests-sections §§ 147 and 148 | both (the list) |
| 145 to 157, 186 | footnotes of the deposited sections | out-of-scope | none of the 14 section files has a footnote; the `fussnoten` element of each of the 14 norms in the XML is empty | none | not asked |
| 147(2), 148 | the time of day at which an answer must arrive (Zeitpunkt; an offeror's deadline fixed at an hour) | deferred | in scope and not built: days are whole calendar days and the state is read at the end of a day (fork F24); an hour named by the offeror, and the order of two events on one day (fork F14), are the cost | none | not asked |
| 153 | the offeree's death or incapacity | out-of-scope | the section names the offeror's death or incapacity only; nothing in §§ 145 to 157 says what the offeree's does | none | not asked |
| 145 | the offeror's revocation of an offer before it reaches the offeree | out-of-scope | governed by § 130(1) sentence 2, which is not deposited; the encoding starts on the day the offer reached the offeree | none | not asked |
| transitional law | which text of §§ 145 to 157 governs an offer made before the present text | out-of-scope | the encoding applies today's text to every date; the deposited material does not say when these sections took their present wording | none | both |
| 145 to 157 | other law on how contracts are made (§§ 158 to 163 conditions and terms, the rules on declarations of intent, rescission, withdrawal rights of consumers, electronic commerce) | out-of-scope | outside the slice; the encoding takes the facts it needs as inputs | none | not asked |

**Counts by disposition:** encoded 24, inert 1, out-of-scope 10, deferred 1 (36 rows).
**What the dispositions leave out.**
The encoding has no function for an offeree's death or incapacity (§ 153 names the offeror's only).
It does not apply § 149 to the new offer of § 150, nor § 145, § 153 or a withdrawal to the new offer's maker (fork F23).
A time set inside the late answer itself (the new offer "stands until the 20th") is not modelled.
The offeror's answer to the new offer is followed one step: an answer with changes to the new offer would make a further new offer, and the state from that day is `NOTHING` in the code; no assertion exercises that branch.

## 5. Fork register

The register is `registers/fork-register.json` (24 entries, validated against the `fork-register` schema, section 7); this section is generated from it, so the two cannot differ.
Every taken reading below is **taken by Claude 2026-11-30, no domain expert has reviewed it**.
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
Why: Brief and text agree that the standard is left open. Three decisions are the encoder's. (1) The period is an input in days (`days after the offer reached the offeree within which the offeror may expect an answer`), because the person can state a figure and the Code gives none. (2) It is counted by §§ 187(1) and 188(1), which § 186 makes apply to the "Frist- und Terminsbestimmungen" of a statute; § 147(2) names a Zeitpunkt, not a Frist, so this is the use of the counting rules by analogy, and § 193 is not applied to it (fork F5). (3) The expected day itself is in time: "bis zu dem Zeitpunkt" is read as up to the end of that day, because no time of day is modelled (fork F24).
Divergence: observable; status: open.
Witness: vf-tests.l4 A1 (the acceptance reaches on the expected day, 9 March: in time), A2 (no answer: open through 9 March, lapsed from 10 March), A3 (one day after the expected day: late).
Witness: vf-tests-sections.l4, the group of §§ 147 and 148 (2 March + 7 = 9 March; 25 February + 7 = 4 March; 28 December 2026 + 7 = 4 January 2027).
Note: Hand calculation, not run: under theDayBeforeTheExpectedDay the acceptance of A1, reaching on 9 March, would be late and would be a new offer from 9 March; the code has no switch for it.
Note: The standard varies with the means and the parties (a letter between businesses, an e-mail between consumers); the person's figure carries all of that.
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

- **movedForATimeTheOfferorSetButNotForTheExpectedDay** (taken): § 193 applies to a day or a period the offeror set (an acceptance is a declaration to be made on that day or within that period) and to nothing else: the day computed from § 147(2) is a Zeitpunkt of the Code's own standard and is not moved.
- **neverMoved** (live): § 193 does not apply to an acceptance, because the acceptance must reach the offeror, and § 193 speaks of a declaration "abzugeben", not one to reach (fork F6): the last day stays on a Saturday.
- **movedForEveryLastDay** (live): § 193 moves the day of § 147(2) too: it is a last day for an answer to be made.

Taken: **movedForATimeTheOfferorSetButNotForTheExpectedDay**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text of § 193 fits an acceptance within a period the offeror set: a declaration (Willenserklärung) to be made on a day or within a period, § 186 putting acts of this kind under §§ 187 to 193. It does not fit the day of § 147(2) so well: there is no declaration due "an einem bestimmten Tage", only the moment the Code lets the offeror expect an answer. The public holidays are an input (the brief says they differ by Land): the encoding moves a day only past the Saturdays, Sundays and the holidays the person gives.
Divergence: observable; status: open.
Witness: vf-tests.l4 B1, B1b (Saturday 14 March set: the last day is Monday 16 March), B2 and B2b (Friday 1 May 2026 a holiday: Monday 4 May; with no holiday given: 1 May), B4 (a Sunday), B5 (a Saturday followed by a holiday Monday: Tuesday 17 March), B6 (a weekday: no move).
Witness: vf-tests-sections.l4, the group of §§ 147 and 148 (Easter: Sunday 5 April with Good Friday and Easter Monday given: Tuesday 7 April; 7 February 2026 + 7 = Saturday 14 February, not moved).
Witness: vf-cases-seat.l4, cases F, F2, F3.
Note: Hand calculation, not run: under neverMoved the answer of B1 reaching Monday 16 March would be late (the last day stays Saturday 14 March); under movedForEveryLastDay the day of A-cases that falls on a Saturday or Sunday would move too: 7 February 2026 + 7 = Saturday 14 February would become Monday 16 February.
Note: The day is moved by the copied module vj-law-fristen.l4 (`the day that counts under section 193`), which treats the Saturday and Sunday as rest days and takes the public holidays as an input; its own forks are the sibling row's, not recorded here.

### F6: Does a time for the answer run to its arrival or to its dispatch?

Provisions: BGB § 146; BGB § 148; BGB § 149.
Where: `vf-law-offer.l4`, `the answer reached the offeror in time`.
The text: "Hat der Antragende für die Annahme des Antrags eine Frist bestimmt, so kann die Annahme nur innerhalb der Frist erfolgen."

- **theAnswerMustReachTheOfferor** (taken): The time the offeror set, and the time of § 147(2), run to the arrival of the answer ("Eingang"): an acceptance is a declaration to the offeror, and § 146 asks that it be accepted "diesem gegenüber ... rechtzeitig".
- **theAnswerMustBeSent** (live): The time set runs to the dispatch of the answer: "die Annahme kann nur innerhalb der Frist erfolgen" asks only that the acceptance be made within it, as § 193 asks only that a declaration be made.

Taken: **theAnswerMustReachTheOfferor**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: § 149 treats an acceptance that arrives late as late, whatever the day it was sent, and gives the offeror a duty only where regular carriage would have brought it in time: that section would have nothing to do if the time ran to dispatch. § 147(2) speaks of the "Eingang der Antwort". For a time the offeror set (§ 148) the text says only "erfolgen".
Divergence: observable; status: open.
Witness: vf-tests.l4 A3 and B1b (an acceptance sent in time and reaching late is late).
Note: Hand calculation, not run: under theAnswerMustBeSent the acceptance of B1b, sent on Friday 13 March against a last day of Monday 16 March, would be in time; the code has no switch, and the section would then give no day on which the contract is made.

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
Note: Hand calculation, not run: with 2 days in place of 3 the notice of A4d, sent 13 March, would be a day late: the acceptance would count as not late and the contract would be made on 10 March.
Delegated to: `Notice of lateness`'s `days after receipt within which a notice still counts as prompt`.

### F10: From which day is there a contract when the offeror delays the notice?

Provisions: BGB § 149 sentence 2; BGB § 146.
Where: `vf-law-offer.l4`, `the late acceptance counts as not late`.
The text: "Verzögert er die Absendung der Anzeige, so gilt die Annahme als nicht verspätet."

- **theContractIsMadeWhenTheAcceptanceArrived** (taken): The acceptance "gilt als nicht verspätet": it counts as having been in time, so the contract is made on the day it arrived, even though the offeror's delay only shows later.
- **theContractIsMadeWhenTheNoticeBecomesLate** (live): The fiction is set off by the offeror's delay in sending the notice, so the contract is made only on the day the notice became overdue: until then the late acceptance is a new offer the offeror can still accept.

Taken: **theContractIsMadeWhenTheAcceptanceArrived**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The effect of a fiction is that what it covers is treated as it would be if the fiction's condition held from the start: an acceptance that counts as not late is an acceptance in time, and an acceptance in time makes the contract when it arrives (§ 146, §§ 147 to 149). The state of the exchange is computed from the facts as they stand, the day of the notice included, so the state on 10 March says "contract" although on 10 March itself nobody could yet know the notice would be delayed. The alternative would put the day of the contract at the day the notice became overdue.
Divergence: observable; status: open.
Witness: vf-tests.l4 A4b, A4c, A4e (the contract from the day the acceptance arrived, 10 March), against A4a, A4d, A4f (a prompt notice: a new offer, no contract).
Witness: vf-cases-seat.l4 case D, vf-cases-mirror.l4 (both seats agree).
Note: Hand calculation, not run: under theContractIsMadeWhenTheNoticeBecomesLate the contract of A4b would be made on 14 March, the day after the last prompt day, 13 March (10 + 3 = 13); from 10 March through 13 March the exchange would be a new offer open to the offeror, who could accept it and make the contract himself.

### F11: How long is the new offer of § 150 open, and is it open for immediate acceptance only?

Provisions: BGB § 150(1); BGB § 150(2); BGB § 147; BGB § 145.
Where: `vf-law-exchange.l4`, `the last day on which the new offer is open at the end of the day`.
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

### F13: What is an offer whose binding the offeror excluded, and how does the offeror get out of it?

Provisions: BGB § 145.
Where: `vf-law-exchange.l4`, `the day the offer was withdrawn`.
The text: "Wer einem anderen die Schließung eines Vertrags anträgt, ist an den Antrag gebunden, es sei denn, dass er die Gebundenheit ausgeschlossen hat."

- **anOfferThatCanBeWithdrawnUntilTheAnswerArrives** (taken): An offer whose binding was excluded is still an offer: the offeror is not bound, and may withdraw it until the acceptance arrives; an acceptance in time with no earlier withdrawal makes the contract.
- **anInvitationToMakeOffers** (live): A statement that excludes being bound is not an offer but an invitation to make offers: the "acceptance" is itself an offer, and a contract needs the first speaker's acceptance of it.

Taken: **anOfferThatCanBeWithdrawnUntilTheAnswerArrives**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The sentence presupposes an offer ("Antrag") even where the offeror "die Gebundenheit ausgeschlossen hat": the exception takes away the binding, not the offer. The text is silent on how an offeror who is not bound gets out: the encoding reads a withdrawal that came before the answer (an input day) as ending the offer, a withdrawal of an offer that binds as having no effect, and a withdrawal on the day the answer arrived as unknown, because no time of day is modelled (fork F14).
Divergence: observable; status: open.
Witness: vf-tests.l4 A9 (not bound, accepted in time: contract), A9b, A9c, A9d, A9e, A9f (withdrawals before, on and after the day of the acceptance; a withdrawal of an offer that binds).
Witness: vf-cases-seat.l4 case I; vf-tests-sections.l4 § 145.
Note: Hand calculation, not run: under anInvitationToMakeOffers the acceptance of A9, reaching on 9 March, would be a new offer from 9 March, and there would be no contract until the offeror accepted it.

### F14: Which comes first when two things happen on one day?

Provisions: BGB § 145; BGB § 153.
Where: `vf-law-exchange.l4`, `how the first offer ended given the answer and the time`.
The text: "Das Zustandekommen des Vertrags wird nicht dadurch gehindert, dass der Antragende vor der Annahme stirbt oder geschäftsunfähig wird, es sei denn, dass ein anderer Wille des Antragenden anzunehmen ist."

- **sameDayWithdrawalIsUnknownDeathYields** (taken): Where a withdrawal and an acceptance come on the same day the order is unknown (NOTHING from that day); where the offeror's death or incapacity comes on the day the acceptance arrives, the acceptance came first: "vor der Annahme" is read strictly.
- **theOfferorFirstOnTheSameDay** (live): On the same day the withdrawal (or death) takes effect first: the offeror's declaration beats the acceptance.
- **theAnswerFirstOnTheSameDay** (live): On the same day the acceptance takes effect first and the contract is made.

Taken: **sameDayWithdrawalIsUnknownDeathYields**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: No time of day is modelled (fork F24), so two things on one day have no order. The text of § 153 says "vor der Annahme", which makes a death on the day of the acceptance not before it; for a withdrawal the text of § 145 says nothing. Where the answer is NOTHING the state from that day is NOTHING and a person who knows the order gives a different day.
Divergence: observable; status: open.
Witness: vf-tests.l4 A9c (withdrawal and acceptance on 9 March: NOTHING from 9 March), A10c (death on the day of the acceptance, a different will to be assumed: contract).
Note: The one-day tie is rare; the NOTHING is the encoding saying that it cannot tell, rather than a rule of law.
Note: § 130(1) sentence 2 (read in the XML of the Code, not deposited) says a declaration to an absent person does not take effect if a revocation reaches the other side before or at the same time; it governs the revocation of a declaration that has not yet taken effect, so it is a pointer for the tie and not a rule for it, and the encoding does not apply it.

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

### F19: What rebuts "im Zweifel" in § 154?

Provisions: BGB § 154(1); BGB § 154(2); BGB § 152.
Where: `vf-law-agreement.l4`, `the contract is presumed not made because a point is open`.
The text: "(1) Solange nicht die Parteien sich über alle Punkte eines Vertrags geeinigt haben, über die nach der Erklärung auch nur einer Partei eine Vereinbarung getroffen werden soll, ist im Zweifel der Vertrag nicht geschlossen. Die Verständigung über einzelne Punkte ist auch dann nicht bindend, wenn eine Aufzeichnung stattgefunden hat."

- **theRebuttalIsAFact** (taken): "Im Zweifel" makes a presumption: it holds unless the person states that it appears the parties meant to be bound despite a point still open (§ 154(1)), or without the notarisation (§ 154(2)); the function answers TRUE only where the presumption holds, FALSE where it is rebutted or where every point is agreed.
- **noRebuttalModelled** (live): The presumption cannot be rebutted by an input: the question is answered from the open points alone.

Taken: **theRebuttalIsAFact**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: "Im Zweifel" is the Code's sign of a rule of interpretation that gives way to a contrary intention; whether there is a contrary intention is for whoever applies the text, so it enters as a fact. Sentence 2 ("auch dann nicht bindend, wenn eine Aufzeichnung stattgefunden hat") is read as a flat negative: where the presumption holds, an understanding on one point does not bind, whether or not it was recorded; the function has no input for a record, because a record changes nothing. The function does not say when the contract IS made (that is §§ 145 to 153).
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 154(1) (all four combinations of the two inputs) and § 154(2) (four of the eight combinations of the three); vf-cases-seat.l4 (the sections 151 to 156 group).
Note: Hand calculation, not run: under noRebuttalModelled the "meant to be bound" input would not exist and a contract with an open point would always be presumed unmade.
Delegated to: the inputs `it appears that we meant to be bound despite a point still open` and `it appears that we meant to be bound without the notarisation`.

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

### F21: Which comes first, the lapse of a bid or the knock-down?

Provisions: BGB § 156.
Where: `vf-law-agreement.l4`, `the state of a bid on`.
The text: "Bei einer Versteigerung kommt der Vertrag erst durch den Zuschlag zustande. Ein Gebot erlischt, wenn ein Übergebot abgegeben oder die Versteigerung ohne Erteilung des Zuschlags geschlossen wird."

- **aBidLapsesOnTheFirstEvent** (taken): A bid lapses on the day a higher bid is made or the auction closes without a knock-down; a knock-down to a bid after either is not possible (NOTHING); a knock-down on the same day as a higher bid is taken as given to this bid.
- **aKnockDownAnywhere** (live): A knock-down makes the contract whenever it is given, whatever happened to the bid before.

Taken: **aBidLapsesOnTheFirstEvent**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Sentence 2 says when a bid lapses, and the knock-down of sentence 1 can only go to a bid that has not lapsed. No time of day is modelled, so a higher bid and a knock-down on one day are taken in the order the person's facts imply (the knock-down to this bid).
Divergence: observable; status: open.
Witness: vf-tests-sections.l4 § 156 (no event; a higher bid; a closing without a knock-down; a knock-down; a knock-down after either of them: NOTHING).
Note: A higher bid and a knock-down on the same day: the code gives the knock-down to this bid (the higher bid must fall strictly before the knock-down to make it impossible); no assertion exercises that day.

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
Note: An answer with changes to the new offer gives NOTHING from the day it arrived (`the state of the new offer on the course`, vf-law-exchange.l4); no assertion exercises that branch.
Note: § 149 and the withdrawal and death of the second offer's maker are not modelled for the new offer.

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
| offeree | `is the contract presumed not made until it is notarised` | yes or no | 3 |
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

Both runs were made on 2026-11-30 in the worktree, on the modules of this row, with `JL4_LIBRARY_PATH` unset in the calling shell; none of the `.l4` files, `check.sh`, `fetch-main-l4.sh` or `srcrefs.py` was changed after the runs began, and the commit that adds this file changes none of them, one after the other, on a machine shared with other sessions' builds: the one-minute load average was 79 when run 2 began and 54 when run 1 began, and 25 to 200 at other times that day.
Run 2 took 17 minutes 2 seconds (08:52:00 to 09:09:02 UTC) and run 1 took 1 minute 28 seconds (09:09:02 to 09:10:30 UTC); the difference is the main build, not the development build: see section 8. No module needed a raised `L4_MAIN_TIMEOUT`; the 300-second default held for every module.

**Run 1: the development build against the newest cached main build.** `L4=l4 ./check.sh`, with neither `L4_MAIN` nor `L4_MAIN_BUILD` set, and a dead proxy set for the release lookup so that no request left the machine.
The exit status of `check.sh` was 0.
Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
vf-builders.l4                                 0         0       0        0         0 |      0         0       0        0  same
vf-cases-mirror.l4                             0        54       0        0         0 |      0        54       0        0  same
vf-cases-seat-offeror.l4                       0        59       0        0         0 |      0        59       0        0  same
vf-cases-seat.l4                               0        95       0        0         0 |      0        95       0        0  same
vf-law-agreement.l4                            0         0       0        0         0 |      0         0       0        0  same
vf-law-exchange.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-law-offer.l4                                0         0       0        0         0 |      0         0       0        0  same
vf-law-reply.l4                                0         0       0        0         0 |      0         0       0        0  same
vf-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vf-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vf-seat-offeree.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-seat-offeror.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-tests-sections.l4                           0       124       0        0         0 |      0       124       0        0  same
vf-tests.l4                                    0       290       0        0         0 |      0       290       0        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
TOTAL (16 modules)                             0       622       0        0           |      0       622       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 1, verbatim:

```
fetch-main-l4: warning: could not look up the newest release (network failure?); using the newest build already cached, l4-ide-build-112. It may not be the newest main build.
```

**Run 2: the development build against build 98.** `L4=l4 L4_MAIN_BUILD=98 ./check.sh` (no `L4_MAIN`; build 98 was already in the cache, so nothing was fetched); exit status 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
vf-builders.l4                                 0         0       0        0         0 |      0         0       0        0  same
vf-cases-mirror.l4                             0        54       0        0         0 |      0        54       0        0  same
vf-cases-seat-offeror.l4                       0        59       0        0         0 |      0        59       0        0  same
vf-cases-seat.l4                               0        95       0        0         0 |      0        95       0        0  same
vf-law-agreement.l4                            0         0       0        0         0 |      0         0       0        0  same
vf-law-exchange.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-law-offer.l4                                0         0       0        0         0 |      0         0       0        0  same
vf-law-reply.l4                                0         0       0        0         0 |      0         0       0        0  same
vf-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
vf-seat-facts.l4                               0         0       0        0         0 |      0         0       0        0  same
vf-seat-offeree.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-seat-offeror.l4                             0         0       0        0         0 |      0         0       0        0  same
vf-tests-sections.l4                           0       124       0        0         0 |      0       124       0        0  same
vf-tests.l4                                    0       290       0        0         0 |      0       290       0        0  same
vj-law-fristen.l4                              0         0       0        0         0 |      0         0       0        0  same
vj-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
TOTAL (16 modules)                             0       622       0        0           |      0       622       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 2, verbatim:

```
(empty)
```


Read: both runs exit 0 and print `TOTAL (16 modules)` with 0 errors, 622 satisfied, 0 failed and 0 refused on the development build and the same four counts on the main build, and every module is `same`; the 622 are the five test modules (290 + 124 + 95 + 59 + 54), and the other eleven modules hold no assertions and only had to type-check on both builds.
The diagnostics were read, not the exit codes: `check.sh` counts error diagnostics and assertion lines, and it does not see a different `#TRACE` outcome (this encoding has no `#TRACE` and no regulative rule).
Equal counts do not prove that the same assertions passed on each side; they do show that no module is rejected by build 98 or by the newest cached main build, and that each module finished in the time `check.sh` allows.
**Other checks:**
- `python3 -I srcrefs.py check --strict` over the deposited source and every nouns and law module of this row and the two copied modules (`vf-nouns.l4`, `vf-law-offer.l4`, `vf-law-reply.l4`, `vf-law-exchange.l4`, `vf-law-agreement.l4`, `vj-nouns.l4`, `vj-law-fristen.l4`): 156 src: lines, 74 runs, 110 locators, 0 problems (every `-- src:` line is a verbatim line of the deposited file, every `@ref` is covered by the quotation above it).
- `register-validate.mjs fork-register registers/fork-register.json` with `L4_GO_SCHEMA_DIR` set to the schema directory of `legalese/l4-pipeline` (`spec/schemas`): ok, 17 rules checked, 2 skipped (`cross-refs-resolve` and `peer-subjects-agree`, which need files this subject does not have).
- Every quotation in the register was compared with the deposited section texts (this row's bundle and the sibling's) by a script: 24 of 24 found.
- `shasum -a 256` of each of the 14 new `.txt` files equals the `text_sha256` of its `.meta.json`.
- A search of the modules for `YMD`, `REFUSE`, `#TRACE` and any `NOT` not followed by an opening bracket found nothing outside comments.
- A negative control of the test harness (section 8): one expected state of `vf-tests.l4` flipped in a scratch copy gave 1 failed and 289 satisfied assertions, and exit status 1.
**Not run:** a read of the encoding by a domain expert; an independent test pass; any check against a German commentary or a court decision; any run of the RUML tool or of any decision-tree tool.

## 8. What the tests found

On the development build every assertion of `vf-tests.l4` (290), `vf-tests-sections.l4` (124) and the three case files (208) is satisfied, and the same counts hold on builds 98 and 112 (section 7).
The expected values were written by the encoder from the German text and the calendar, the weekdays from a date calculation made outside the encoding; the working for each scenario is in the comment above it.
No independent author wrote any of them: a reader who had the statute and not this code may find a reading that none of them tests.
**A check that the harness can fail.**
One expected state of `vf-tests.l4` (case A1, 9 March, `a contract has been made on the offer`) was changed in a scratch copy to `the offer is open to the offeree`; `l4 run` on the copy reported 1 assertion failed and 289 satisfied, and exited with status 1.
That shows the harness can fail; it says nothing about whether the encoding is right.
**What running the modules turned up, and what was done:**
- The first cases module, which imported both seats, did not finish on build 98 within the 300 seconds `check.sh` allows, while other sessions' builds loaded the machine.
  Two changes were made together: the course of the exchange is now computed once and passed to the questions (section 3), and the cases were split into three modules.
  Because they were made together and the load varied, I cannot say which of the two mattered.
  In the final runs build 112 took 1 minute 28 seconds for the 16 modules and build 98 took 17 minutes 2 seconds; I did not find out why build 98 is so much slower on this encoding, and the time is not a finding about the law.
- A withdrawal and an acceptance on the same day made the whole timeline `NOTHING`, including the days before; the state now has its own ending and is `NOTHING` only from that day (test A9c).
- An unused constructor of `How an offer ended` was removed.
- `srcrefs.py check --strict` rejected `@ref` lines with no quotation line in the same block; the quotation lines were added.
- Two forms did not parse: a `CONSIDER ... WHEN ...` written on one line, and a list literal written `LIST (Date 3 4 2026, Date 6 4 2026)`; helper functions and `LIST (Date 3 4 2026), (Date 6 4 2026)` replaced them.
**What reading the text against the brief found:**
- the brief expected the telephone to be a likely fork on "present"; the text of § 147(1) sentence 2 names it (fork F2);
- § 152 has a second sentence (§ 151 sentence 2 applies), and § 153 says "vor der Annahme"; both are in the code (forks F14, F18).
**What was not found, because no independent author has yet looked:** a reading of the text this encoder did not see.
The register records the readings the encoder did see, with the best case for each one not taken.

## 9. WHAT L4 SHOWS HERE THAT A TREE CANNOT

A decision tree for an offer asks "was the acceptance in time?", "could the offeror tell?", "was the notice prompt?" and returns a verdict.
A tree that asks only that has one branch for several fact patterns that give different days here, because the answer turns on a day counted from another day, on the order of two events, or on an event that comes after the day asked about.
The brief's comparison is with decision trees of Boolean criteria whose nodes come out true, false or undefined, the format RUML 1.0.0 of Rulemapping.
I did not run a tool of that format and did not read its specification, so what is said below about a tree is about a tree of Boolean nodes in general; "the published format does not give a place for it" is the brief's wording for such a gap when no tool was tested, and it is not a finding of this row.
The states in the tables were computed by running `l4` (a development build, and builds 98 and 112 through `check.sh`) on the law layer or a seat; each is asserted in `vf-tests.l4`, `vf-cases-seat.l4`, `vf-cases-seat-offeror.l4` or `vf-cases-mirror.l4`, with the expected value worked out by hand from the text and the calendar.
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
Accepted during the call: a contract on 3 March (C1).
Accepted by e-mail that evening, after the call: not at once, so late, so a new offer to a person absent from 3 March through 3 + 7 = Tuesday 10 March (C3); the offeror's acceptance reaching Friday 6 March makes the contract on 6 March (case G, asked from both seats and agreeing).
Accepted by a call-back on Wednesday 4 March: a new offer to a person present, which the first offeror can accept only at once: accepted during that call, the contract is made on 4 March (C5); not answered in that call, it lapsed from 4 March (C5b).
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
The offeror dies on Thursday 5 March, a different will to be assumed: the offer lapsed on 5 March and the acceptance of 9 March makes no contract (A10); the same death on 9 March, the day the acceptance arrived, leaves the contract standing, since the death is not "vor der Annahme" (A10c); without a different will, the contract is made on 9 March whatever the death (A10b).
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
`check.sh` was copied from the sibling row with its table of expected failures emptied (this row has none); `fetch-main-l4.sh` and `srcrefs.py` are byte for byte the sibling's (`71dcc742fd85f0edefe657f4d154744be6376478429ecd6e534196d38679c4d3` for `srcrefs.py`, `a57bc127cc15ff0e8e56d2793a9b156ac70cff0c3a9104b93ecd9f7138af34a9` for `fetch-main-l4.sh`).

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

## 12. What was not done, and what was not checked

- No independent test author and no reviewer has read this row; no domain expert has read it against the text.
- No time of day is modelled: an offeror's deadline fixed at an hour, and two events on one day, are outside it (fork F24).
- Only one round after a new offer is followed; § 149, a withdrawal and a death are not applied to the new offer (fork F23).
- A time set inside the late answer that makes the new offer is not modelled (fork F11).
- Sections 121, 128 and 130 are not deposited and not encoded; the days an offer and an answer reached the other side are inputs.
- The public holidays of a place and year are an input; none is built in.
- The texts are the site's reading versions on 2026-11-30 and may change with the next amending law.
- The figure for the other reading in each fork is a hand calculation, not a run.
- The heading of case A3c in `vf-tests.l4` says "one day too late"; the acceptance reaches on 23 March against a last day of 20 March, three days later. The expected values are right and the heading is not; it was left unedited so that the modules stay as the runs of section 7 saw them.
- The register has no cross-reference file or peer subject, so two of its rules were skipped by the validator.
- The proposed text for the subject's `display_name`, the `NOTICE` and the README row, and for the amended sentence of the subject's `SOURCE-LICENSE.md`, is in the handback of this encoding and not in this row; the integrator edits those files.
- The brief points to the repository's do-not-name scan in `docs/`; a search for its definition found none: `grep -rn "DO-NOT-NAME" docs/` returned nothing, and neither did `git grep -n "DO-NOT-NAME"` over the checked-out tree and over `origin/main` (the whole repository at the base commit).
  So the added lines were instead searched for the words the brief lists, for absolute paths of a user's machine, for the names of private persons and clients, and for any statement of contact with a third party: no hit.

## 13. Files

| file | what it is |
| --- | --- |
| `vf-*.l4`, `vj-nouns.l4`, `vj-law-fristen.l4` | the sixteen modules of section 3 |
| `check.sh, fetch-main-l4.sh, srcrefs.py` | copied from the sibling row; `check.sh` runs every module on two builds, `srcrefs.py` checks the quotation lines |
| `encoding.json` | status `draft`, the `not_reviewed` note, the checks and the counts |
| `registers/fork-register.json` | the fork register of section 5 |
| `SOURCE-LICENSE.md` | the terms of the sources, for the sections of this row |
| `../../registers/source-bundle/` | the 14 sections of this row (`bgb-145` to `bgb-157`, `bgb-186`) with their `.meta.json`, beside the sibling row's `bgb-187` to `bgb-218` and `bgb-stand` |
