# 18 U.S.C. § 1030 (computer fraud and abuse): punishment under (b) and (c), and the civil action under (g)

Status: draft, 2026-12-17.
No domain expert has read this encoding against the source.
It was written by Claude Sonnet 5.5 from the deposited text alone, as an independent reading: no other formalisation of the section was consulted.
A second session, which had not seen this encoding, wrote `s1030-test-independent.l4` from the text before opening it (commit "independent tests for the 18 U.S.C. 1030 encoding"); a third, an adversarial reviewer, read the encoding against the text (findings R1 to R10, all answered below).
The independent file found one defect (S13), and the review found a second class of them (F15, S15); both are fixed.
A later reading of the section's notes added a refusal in the claimant's seat for acts before (g) was added (F16, S17).

## What is encoded, and what is not

Section 1030 makes certain conduct involving computers a federal crime in (a), punishes attempts and conspiracies the same way in (b), sets the maximum punishment for each offence in (c), defines its terms in (e), and lets a person who suffers damage or loss sue the violator in (g).
This encoding answers two questions.
The first is the accused's: if I am convicted of this offence, what is the most I can be imprisoned for, and which paragraph of (c) sets it?
The second is the claimant's: may I bring a civil action under (g), for which damages, and by when?

Encoded: (b); every subparagraph of (c), (1) to (4), including (c)(4)(A) to (G) and the six harm factors (I) to (VI) of (c)(4)(A)(i); the definitions of (e)(8) damage, (e)(10) conviction, (e)(11) loss and (e)(12) person; all five sentences of (g); and the one rule of (a) that has a comparator, the carve-out of (a)(4) for a use of the computer worth not more than $5,000 in any 1-year period.
Not encoded, each with its reason in the coverage table: the elements of every offence in (a); (d) investigative authority; (e)(1), (2), (4) to (7), (9), (13) and (14); (f) lawfully authorized activity; (h) reporting to Congress; (i) and (j) forfeiture, which is a separate penalty regime.
Source: `registers/source-bundle/usc18.txt`, OLRC release point Public Law 119-121 (as at 2026-10-09), lines 5196 to 5303, deposited text, authoritative.
**That section-text deposit omits notes**, editorial and statutory, which are where application dates live.
The notes under § 1030 that this encoding relies on are copied from the USLM XML at release point Public Law 119-142 into `registers/source-bundle/usc18-notes.txt`; § 1030's text is the same at both release points (compared character by character, blanks and the text file's own markers apart).
**Read** (2026-12-17): all the notes under § 1030 at that release point (references in text, amendments, the 2002 effective date, transfer of functions, reports to Congress).
No note of any other section was read for this encoding.

The fine is "a fine under this title" in every paragraph of (c).
Its amount is set by another section, 18 U.S.C. § 3571, which is not encoded: the answer says so and does not compute it.

## Seats

Two seats, from the brief.
1. The accused, the individual the law is applied to first (commons rule of 2026-10-18): `s1030-seat.l4`, one export, `what is the most I can be imprisoned for`.
2. The person who suffered damage or loss: `s1030-seat-victim.l4`, three exports, `may I bring a civil action under (g)`, `which relief may I get under (g)` and `by when must I begin my action under (g)`.

Neither seat is an official's: the court, the prosecutor and the investigating agencies of (d) appear only as what they mean for these two people.

## What is left to a court

This encoding answers the punishment and the civil action, and stops where the text hands a question to a court: whether access was "without authorization" or "exceeds authorized access" (the question the Supreme Court decided in *Van Buren v. United States*, 2021), whether a state of mind was met ("intentionally", "recklessly", "knowingly"), whether a cost was "reasonable", whether damage or loss was "by reason of a violation", whether there was a violation at all, which act is "the act complained of", when damage was discovered, and whether a computer is "protected".
Each is a field the caller fills in as a fact as found, never a thing the encoding decides.
The identity of the offence, which paragraph of (a) was violated, is the same kind of input: the elements of each offence are not modelled.

## Target and toolchain

- Target compiler: `main`, build 109 or later (decided by Claude 2026-12-16, pending Meng's review, as the common brief says).
  The rule modules use nothing `references/dialects.md` marks as rejected on `main`: no section `GIVEN`, every `NOT` bracketed, one `#ASSERT` to a line.
  They also use no `BUT WITH`: it is not in `dialects.md`, but `main` builds 98, 109 and 116 all stopped at it with `unexpected WITH` when I tried it on 2026-12-17, so the fixtures restate a record with `OF` instead.
  `REFUSE` and `#ASSERT REFUSED ... BECAUSE` are used (the two seat modules, the (g) module and their tests), which build 109 is the first `main` build to read.
- Proofs target `unstable`: they use a section `GIVEN` for their free inputs, which `main` does not read.
  `l4 prove` was first run with `unstable-20261218-06ddf83 (unstable, 06ddf83, 2026-12-18)` and re-run on 2026-12-23 with an `l4` built from `unstable` at c25b9c9da5 (the commit of the prerelease `unstable-20261223-c25b9c9`; its `l4 --version` prints `dev`), z3 `4.16.0` both times.
- `JL4_LIBRARY_PATH` unset throughout, and an empty `XDG_DATA_HOME` for the proofs.
- Dates are `DATE`, built with `DATE_FROM_DMY day month year` where a literal is written (in the tests, and the one date of F16 in the (g) module).
  Dates are compared with `AT MOST`, `LESS THAN` and `AT LEAST` and moved only by `add years` from `daydate`: no day numbers, no subtracting dates, no adding days (the lead's instruction of 2026-12-17).
  The date the 2 years end is therefore the second anniversary, and whether the anniversary itself is in time is the reading F4, so the "by when" answer is the date and that Boolean.
- Money is dollars as a `NUMBER`, each field named in dollars; each of the three $5,000 comparators is tested at $4,999.99, $5,000 and $5,000.01.
- Copied modules: none.
  `daydate` and `prelude` ship with `l4`.

## The modules

| module | what it holds |
| --- | --- |
| `s1030-nouns.l4` | `DECLARE` and nothing else: the offence, the form of the charge, the paragraphs of (c), the maximum term, the facts of each harm, the charge, the civil claim, the readings |
| `s1030-e-definitions.l4` | (e)(8) damage, (e)(10) conviction, (e)(11) loss, (e)(12) person |
| `s1030-harm-factors.l4` | the six harm factors of (c)(4)(A)(i), and the two gates that use them: (c)(4)(A) and (B), and (g) |
| `s1030-a-offences.l4` | the carve-out of (a)(4) |
| `s1030-c-penalties.l4` | (b) and (c): one Boolean for each subparagraph, then one resolver |
| `s1030-g-civil-action.l4` | (g), with the dates kept apart, in the time-limit functions |
| `s1030-seat.l4`, `s1030-seat-victim.l4` | the two seats, with `@export` and `@desc` |
| `s1030-fixtures.l4` | named facts and builders for the tests; no directives |
| `s1030-test-*.l4` | seven test files of mine, generated by `generator/gentests.py`, and the independent file `s1030-test-independent.l4` (see below) |
| `proofs/` | `s1030-proofs.l4` (`prove.sh`, which ran it, is no longer in the repository: see Proofs) |

Every function in the rule modules is total and refuses nothing, except the accused's seat module's three `REFUSE`s: a charge for which (c) gives no maximum answers `no penalty is set`, with the reason, so that `l4 prove` can reason about it (the build the proofs were first run with, `unstable-20261218-06ddf83`, could not see through a `REFUSE`; on `unstable` at c25b9c9da5 `l4 prove` reads one as a point at which a claim is not decided, and a claim that reaches one is not proved), and the accused's seat turns that answer into a `REFUSE` with the reason in words.

## Coverage table

83 rows, one for each numbered provision of § 1030 as the source numbers it (the five sentences of (g) are five rows): 46 encoded, 2 inert, 35 out-of-scope, 0 deferred.
No row is deferred.

| provision | lines | what it says | disposition | where, or why not |
| --- | --- | --- | --- | --- |
| (a) lead-in and closing words | 5197, 5216 | Whoever ... shall be punished as provided in subsection (c) | encoded | `Offence under (a)` and `penalty for the charge` (nouns, c-penalties) |
| (a)(1) | 5198 | national-defence information | out-of-scope | Elements of the offence are for a court (left to a court). The paragraph's identity is the input constructor `(a)(1)`, which (c)(1) keys on. |
| (a)(2) | 5199 | intentionally accesses ... and thereby obtains | out-of-scope | Elements for a court. Identity is the input `(a)(2)`, which (c)(2) keys on. |
| (a)(2)(A) | 5200 | financial record, card issuer, consumer reporting agency | out-of-scope | An element of (a)(2). (c) does not tell (A), (B) and (C) apart, so they are not separate inputs. |
| (a)(2)(B) | 5201 | information from a department or agency of the United States | out-of-scope | As (a)(2)(A). |
| (a)(2)(C) | 5202 | information from any protected computer | out-of-scope | As (a)(2)(A). |
| (a)(3) | 5203 | nonpublic computer of a department or agency | out-of-scope | Elements for a court. Identity is the input `(a)(3)`. |
| (a)(4), the offence | 5204 | knowingly and with intent to defraud, accesses a protected computer | out-of-scope | Elements for a court. Identity is the input `(a)(4)`. |
| (a)(4), the carve-out | 5204 | unless the object of the fraud and the thing obtained consists only of the use of the computer and the value of such use is not more than $5,000 in any 1-year period | encoded | `the use-of-computer carve-out of (a)(4) applies` (s1030-a-offences). Comparator: AT MOST 5000, on the busiest 1-year period or the whole course of conduct (F10). |
| (a)(5)(A) | 5206 | knowingly causes the transmission of a program ... intentionally causes damage | out-of-scope | Elements for a court. Identity is the input `(a)(5)(A)`, which (c)(4) tells apart. |
| (a)(5)(B) | 5207 | intentionally accesses ... recklessly causes damage | out-of-scope | Elements for a court. Identity is the input `(a)(5)(B)`. |
| (a)(5)(C) | 5208 | intentionally accesses ... causes damage and loss | out-of-scope | Elements for a court. Identity is the input `(a)(5)(C)`. |
| (a)(6) | 5209 | traffics in any password | out-of-scope | Elements for a court. Identity is the input `(a)(6)`. |
| (a)(6)(A) | 5210 | trafficking affects interstate or foreign commerce | out-of-scope | An element of (a)(6). |
| (a)(6)(B) | 5211 | computer used by or for the Government | out-of-scope | An element of (a)(6). |
| (a)(7) | 5212 | intent to extort | out-of-scope | Elements for a court. Identity is the input `(a)(7)`. |
| (a)(7)(A) | 5213 | threat to cause damage to a protected computer | out-of-scope | An element of (a)(7). |
| (a)(7)(B) | 5214 | threat to obtain information from a protected computer | out-of-scope | An element of (a)(7). |
| (a)(7)(C) | 5215 | demand or request for money in relation to damage | out-of-scope | An element of (a)(7). |
| (b) | 5217 | attempts and conspiracies | encoded | `Form of the charge`, `the charge reaches (c)` (c-penalties). A conspiracy reaches (c) only on a reading (fork F2). |
| (c) lead-in | 5218 | The punishment for an offense under subsection (a) or (b) | encoded | `the penalty for the charge` |
| (c)(1)(A) | 5220 | (a)(1), not after a conviction: 10 years | encoded | `(c)(1)(A) applies` |
| (c)(1)(B) | 5221 | (a)(1), after a conviction: 20 years | encoded | `(c)(1)(B) applies` |
| (c)(2)(A) | 5223 | (a)(2), (a)(3), (a)(6), not after a conviction: 1 year, except as provided in (B) | encoded | `(c)(2)(A) applies` |
| (c)(2)(B) | 5224 | (a)(2): 5 years, if (i), (ii) or (iii) | encoded | `(c)(2)(B) applies` |
| (c)(2)(B)(i) | 5225 | commercial advantage or private financial gain | encoded | `(c)(2)(B)(i): ...` |
| (c)(2)(B)(ii) | 5226 | in furtherance of a criminal or tortious act in violation of the Constitution or laws | encoded | `(c)(2)(B)(ii): ...` |
| (c)(2)(B)(iii) | 5227 | the value of the information obtained exceeds $5,000 | encoded | `(c)(2)(B)(iii): ...`. Comparator: GREATER THAN 5000. |
| (c)(2)(C) | 5228 | (a)(2), (a)(3), (a)(6), after a conviction: 10 years | encoded | `(c)(2)(C) applies` |
| (c)(3)(A) | 5230 | (a)(4), (a)(7), not after a conviction: 5 years | encoded | `(c)(3)(A) applies` |
| (c)(3)(B) | 5231 | (a)(4), (a)(7), after a conviction: 10 years | encoded | `(c)(3)(B) applies` |
| (c)(4)(A) | 5233 | (a)(5)(B) with a harm: 5 years, except as provided in (E) and (F) | encoded | `(c)(4)(A) applies` |
| (c)(4)(A)(i) | 5234 | an offence under (a)(5)(B), not after a conviction, if it caused (or would have caused) a harm | encoded | `(c)(4)(A) applies`; `the offence caused a harm provided in subclauses (I) through (VI)` |
| (c)(4)(A)(i)(I) | 5235 | loss aggregating at least $5,000 | encoded | `factor (I): ...`. Comparator: AT LEAST 5000; related-course loss counts for a proceeding brought by the United States only. |
| (c)(4)(A)(i)(II) | 5236 | modification or impairment of medical examination, diagnosis, treatment or care | encoded | `factor (II): ...` |
| (c)(4)(A)(i)(III) | 5237 | physical injury to any person | encoded | `factor (III): ...`; serious bodily injury and death caused count as physical injury (F15), through `the harm the offence caused, counting serious bodily injury and death as physical injury` |
| (c)(4)(A)(i)(IV) | 5238 | a threat to public health or safety | encoded | `factor (IV): ...` |
| (c)(4)(A)(i)(V) | 5239 | damage affecting a computer used by or for a Government entity | encoded | `factor (V): ...` |
| (c)(4)(A)(i)(VI) | 5240 | damage affecting 10 or more protected computers | encoded | `factor (VI): ...`. Comparator: AT LEAST 10. |
| (c)(4)(A)(ii) | 5241 | an attempt to commit an offence punishable under (A) | encoded | the same predicate; the harm is read as if completed |
| (c)(4)(B) | 5242 | (a)(5)(A) with a harm: 10 years, except as provided in (E) and (F) | encoded | `(c)(4)(B) applies` |
| (c)(4)(B)(i) | 5243 | an offence under (a)(5)(A), not after a conviction, if it caused a harm in (I) to (VI) | encoded | `(c)(4)(B) applies` |
| (c)(4)(B)(ii) | 5244 | an attempt to commit an offence punishable under (B) | encoded | the same predicate |
| (c)(4)(C) | 5245 | (a)(5)(A) or (B), after a conviction: 20 years, except as provided in (E) and (F) | encoded | `(c)(4)(C) applies` |
| (c)(4)(C)(i) | 5246 | an offence or an attempt under (a)(5)(A) or (B) after a conviction | encoded | `(c)(4)(C) applies` |
| (c)(4)(C)(ii) | 5247 | an attempt to commit an offence punishable under (C) | encoded | the same predicate (finding S6: redundant after (C)(i)) |
| (c)(4)(D) | 5248 | (a)(5)(C), after a conviction: 10 years | encoded | `(c)(4)(D) applies` |
| (c)(4)(D)(i) | 5249 | an offence or an attempt under (a)(5)(C) after a conviction | encoded | `(c)(4)(D) applies` |
| (c)(4)(D)(ii) | 5250 | an attempt to commit an offence punishable under (D) | encoded | the same predicate (finding S6) |
| (c)(4)(E) | 5251 | serious bodily injury from (a)(5)(A) conduct: 20 years | encoded | `(c)(4)(E) applies` |
| (c)(4)(F) | 5252 | death from (a)(5)(A) conduct: any term of years or life | encoded | `(c)(4)(F) applies` |
| (c)(4)(G) | 5253 | any other offence under (a)(5): 1 year | encoded | `(c)(4)(G) applies` |
| (c)(4)(G)(i) | 5254 | any other offence under subsection (a)(5) | encoded | `(c)(4)(G) applies` |
| (c)(4)(G)(ii) | 5255 | an attempt to commit an offence punishable under (G) | encoded | the same predicate |
| (d)(1) | 5257 | the United States Secret Service may investigate | out-of-scope | Machinery: investigative authority. |
| (d)(2) | 5258 | the FBI has primary authority for (a)(1) cases | out-of-scope | Machinery: investigative authority. |
| (d)(3) | 5259 | authority exercised under an agreement of the Treasury and the Attorney General | out-of-scope | Machinery: investigative authority. |
| (e) lead-in | 5260 | As used in this section | inert | Introduces the definitions. |
| (e)(1) | 5261 | computer | out-of-scope | An element of (a); no rule in scope uses the word as such. |
| (e)(2) | 5262-5269 | protected computer | out-of-scope | Whether a computer is protected is a fact as found. (c)(4)(A)(i)(VI) takes the count of protected computers as an input (judgment call: open question O1). |
| (e)(3) | 5270 | State | inert | An open list ("includes"). The fact that meets it is an input: `a violation of a law of a State`. |
| (e)(4) | 5271-5280 | financial institution | out-of-scope | Used by (a)(2)(A), (e)(2)(A), (e)(5) and (e)(12), none a rule in scope; (e)(12) lists "financial institution" as a kind of claimant, an input value. |
| (e)(5) | 5281 | financial record | out-of-scope | An element of (a)(2)(A). |
| (e)(6) | 5282 | exceeds authorized access | out-of-scope | Left to a court (Van Buren v. United States, 2021). |
| (e)(7) | 5283 | department of the United States | out-of-scope | An element of (a)(3). |
| (e)(8) | 5284 | damage | encoded | `the impairment is damage within (e)(8)` (s1030-e-definitions) |
| (e)(9) | 5285 | government entity | out-of-scope | Used by no rule in scope. It differs in spelling from (e)(12)'s "governmental entity" (finding S5). |
| (e)(10) | 5286 | conviction | encoded | `the earlier conviction is a conviction for the purposes of (c)`; whether it reaches the phrase of (c) is F9 |
| (e)(11) | 5287 | loss | encoded | `the loss within (e)(11), in dollars` |
| (e)(12) | 5288 | person | encoded | `the claimant is a person within (e)(12)` |
| (e)(13) | 5289 | Federal election | out-of-scope | An element of (e)(2)(C). |
| (e)(14) | 5290 | voting system | out-of-scope | An element of (e)(2)(C). |
| (f) | 5291 | lawfully authorized investigative, protective or intelligence activity | out-of-scope | It negates a violation, so it enters through two inputs that already exist: the offence charged (the accused) and `the claimant suffered it by reason of a violation of this section` ((g)). No rule in scope needs a separate input. |
| (g), first sentence | 5292 | any person who suffers damage or loss by reason of a violation may maintain a civil action | encoded | `the claimant is a person who suffers damage or loss by reason of a violation of this section` |
| (g), second sentence | 5292 | only if the conduct involves 1 of the factors (I) to (V) | encoded | `the conduct involves 1 of the factors for a civil action` |
| (g), third sentence | 5292 | damages for a violation involving only (I) are limited to economic damages | encoded | `damages are limited to economic damages` |
| (g), fourth sentence | 5292 | begun within 2 years of the act or of the discovery of the damage | encoded | `the date on which the 2 years end`, `the action is begun in time`; the discovery limb is F6a |
| (g), fifth sentence | 5292 | no action for the negligent design or manufacture of hardware, software or firmware | encoded | `the action is for the negligent design or manufacture of computer hardware, software or firmware` |
| (h) | 5293 | the Attorney General and the Secretary of the Treasury shall report to Congress | out-of-scope | Reporting to Congress: machinery. |
| (i)(1) | 5295-5297 | forfeiture of property used in, or derived from, the violation | out-of-scope | Criminal forfeiture is a separate penalty regime, not the maximum term of imprisonment this encoding answers. |
| (i)(2) | 5298 | forfeiture governed by 21 U.S.C. 853 | out-of-scope | Forfeiture, as (i)(1). |
| (j)(1) | 5300 | personal property used in a violation is subject to forfeiture | out-of-scope | Forfeiture, as (i). |
| (j)(2) | 5301 | property derived from proceeds is subject to forfeiture | out-of-scope | Forfeiture, as (i). |

## Answer table: the most imprisonment each paragraph of (c) allows

Each cell is read from the text at the line given; none is computed from the encoding.
Every paragraph also gives "a fine under this title".

| paragraph | offence | condition | most imprisonment | text |
| --- | --- | --- | --- | --- |
| (c)(1)(A) | (a)(1) | not after a conviction | 10 years | 5220 |
| (c)(1)(B) | (a)(1) | after a conviction | 20 years | 5221 |
| (c)(2)(A) | (a)(2), (a)(3), (a)(6) | not after a conviction, except as provided in (B) | 1 year | 5223 |
| (c)(2)(B) | (a)(2) | (i) commercial advantage or private financial gain, (ii) in furtherance of a criminal or tortious act, or (iii) value of the information exceeds $5,000 | 5 years | 5224 to 5227 |
| (c)(2)(C) | (a)(2), (a)(3), (a)(6) | after a conviction | 10 years | 5228 |
| (c)(3)(A) | (a)(4), (a)(7) | not after a conviction | 5 years | 5230 |
| (c)(3)(B) | (a)(4), (a)(7) | after a conviction | 10 years | 5231 |
| (c)(4)(A) | (a)(5)(B) | not after a conviction, and a harm (I) to (VI); except as provided in (E) and (F) | 5 years | 5233 to 5241 |
| (c)(4)(B) | (a)(5)(A) | not after a conviction, and a harm (I) to (VI); except as provided in (E) and (F) | 10 years | 5242 to 5244 |
| (c)(4)(C) | (a)(5)(A) or (B) | after a conviction; except as provided in (E) and (F) | 20 years | 5245 to 5247 |
| (c)(4)(D) | (a)(5)(C) | after a conviction | 10 years | 5248 to 5250 |
| (c)(4)(E) | (a)(5)(A) | the offender attempts to cause, or knowingly or recklessly causes, serious bodily injury | 20 years | 5251 |
| (c)(4)(F) | (a)(5)(A) | the offender attempts to cause, or knowingly or recklessly causes, death | any term of years or life | 5252 |
| (c)(4)(G) | any other offence under (a)(5) | none | 1 year | 5253 to 5255 |

Attempts are in every row except (E) and (F), in the text of the row.

## Fork register

A fork is a place where the text supports more than one reading.
Every reading taken by default is decided by Claude 2026-12-17, pending Meng's review.
F1a, F1b, F2, F3, F4, F5, F6a, F7, F9 and F10 are inputs, because the text leaves them open and each changes an answer: they are the fields of `Readings of (c)` (six) and `Readings of (g)` (four), the seat exports take them as inputs, and every value of each is tested.
The rest are resolved in the code, with the other reading named.

**F1a. Where (c)(2)(B) and (c)(2)(C) both apply, which governs?**
Input `where (c)(2)(B) and (c)(2)(C) both apply`, three values.
An (a)(2) offence after a conviction that is also committed for gain is in both, at 5 and 10 years.
(B) has no "does not occur after a conviction", and (C) has no "except as provided in", so the text does not order them.
The greater governs (10 years, under (C)): each paragraph authorises imprisonment up to its own maximum.
The lesser governs (5 years, under (B)): the reading that resolves doubt in the accused's favour, and it makes an aggravating fact lower the maximum: an (a)(2) offence after a conviction is 10 years, and the same offence committed for gain is 5.
(B) is an exception to (A) alone, so (C) governs a repeat offence: "(A) ... except as provided in subparagraph (B)" carves (B) out of (A), and (A) is "which does not occur after a conviction", so (B) reaches only an offence that does not occur after one; the answer is 10 years without any rule about greater and lesser, and (B) still governs a first offence.
No authority was consulted for any of the three.
Tested at all three values in `s1030-test-c4`, `s1030-test-seat` and the proofs.

**F1b. Where (c)(4)(E) and (c)(4)(F) both apply, which governs?**
Input `where (c)(4)(E) and (c)(4)(F) both apply`, two values.
Serious bodily injury and death together are in both, at 20 years and life, and neither says "except as provided in" the other.
The greater governs (life), or the lesser governs (20 years), which again makes an aggravating fact lower the maximum: death alone is life, and death with serious bodily injury is 20.
The two pairs are separate inputs, so a reader can take one reading for (B) and (C) and another for (E) and (F); the test files try each combination of the two.
Where the two set the same term, the one met first in the order of the text governs; the proofs show this does not arise between paragraphs of different offences.

**F2. Is a conspiracy punished as the offence it was a conspiracy to commit?**
Input `a conspiracy is punished as the offence it was a conspiracy to commit`.
(b) says a conspiracy "shall be punished as provided in subsection (c)".
No subparagraph of (c) names a conspiracy (lines 5218 to 5255, by grep); twelve of them name an attempt.
TRUE: a conspiracy takes the paragraph its offence takes.
FALSE: no paragraph reaches it, the core answers `no penalty is set` and the accused's seat `REFUSE`s with that reason.
Tested at both values.

**F3. Is an attempt or a conspiracy "conduct in violation of subsection (a)(5)(A)" for (c)(4)(E) and (F)?**
Input `an attempt or conspiracy under (b) is conduct in violation of (a)(5)(A) for (c)(4)(E) and (F)`.
(E) and (F) say "from conduct in violation of subsection (a)(5)(A)" and, unlike (C)(i) and (D)(i), do not say "or an attempt".
An attempt is an offence under (b), not under (a)(5)(A).
TRUE: it is, so (E) and (F) reach attempts and, on F2's reading, conspiracies.
FALSE: only the offence itself is.
Tested at both values.

**F4. Is the second anniversary "within 2 years" of the act or the discovery?**
Input `the second anniversary of the date is still within 2 years of it`.
The text says "within 2 years of" and does not say whether the anniversary itself counts.
TRUE: an action begun on the second anniversary is in time.
FALSE: it is not, so the action must be begun before it.
The brief names the day before, the day of and the day after as the three test points; both values are tested at all three, from the act and from the discovery, and for an act on 29 February and on 28 February (S14).
`add years` takes a 29 February to 28 February two years later (daydate's clamp, chosen by the library and the brief); the other reading, 1 March, is not offered.

**F5. Is damage described in (VI) as well as (I) "only conduct described in (I)"?**
Input `conduct described in (VI) as well as (I) is not only conduct described in (I)`.
(g) limits damages to economic damages for "a violation involving only conduct described in subsection (c)(4)(A)(i)(I)".
TRUE (the literal reading): conduct that is also described by (VI) is other conduct, so the limit does not apply.
FALSE (the purposive reading): (g)'s gate stops at (V), so (VI) is not a factor for (g) at all and does not lift the limit.
Tested at both values.

**F6. "within 2 years of the date of the act complained of or the date of the discovery of the damage": either, or the earlier?**
Taken: either, so the 2 years end on the later of the two second anniversaries.
The other reading, the earlier of the two, would make the discovery limb idle, because the damage cannot be discovered before the act that caused it.
Where there is no date of discovery to count only the act counts; the input is a `MAYBE DATE`.
The date of the act, and what discovery is, are for a court.

**F6a. Whose damage is discovered, and may a claimant who suffered only loss count from it?**
Input `a claimant who suffered loss and no damage may count from the discovery of the damage`.
The text says "the discovery of the damage", not the claimant's damage, and a claimant who suffered loss and no damage (e)(8) has none of their own to discover.
TRUE: the discovery date counts whoever the damage was done to, so a loss-only claimant who gives a date of discovery may count from it.
FALSE: it counts only for a claimant who suffered damage within (e)(8); a loss-only claimant has the act alone.
Tested at both values with an individual who suffered $10,000 of loss and no damage, an act on 1 January 2020, an action begun on 1 June 2024 and damage discovered on 1 January 2023: in time on TRUE, out of time on FALSE.
The "by when" answer follows the same reading.

**F7. Does the related-course loss of (c)(4)(A)(i)(I) count in a civil action by the United States?**
Input `a civil action by the United States is a proceeding brought by the United States for (I)`.
(I) counts the related-course loss "for purposes of an investigation, prosecution, or other proceeding brought by the United States only".
For the accused's seat, which is a prosecution, it always counts.
For (g), the United States is a "governmental entity", and so a "person", under (e)(12), and can sue.
TRUE: its civil action is such a proceeding, so the related-course loss counts when the claimant is `the United States`, and for nobody else.
FALSE: a civil action is not such a proceeding, and the related-course loss never counts in (g).
Tested at both values: a loss of $0 with a related-course loss of $5,000 meets (I) for the United States on TRUE only, and never for an individual or for another governmental entity; $4,999.99 with $0.01, likewise.

**F8. Lists accept every combination.**
"criminal or tortious act in violation of the Constitution or laws of the United States or of any State" is two lists, two kinds of act and three sources of law, so any act with any source meets (c)(2)(B)(ii), and neither list alone does.
Read as "[the Constitution or laws] of [the United States or of any State]" it would be four sources, and a State constitution has no leaf; no answer changes, because the leaves are alternatives.
The same for (II) (four effects, four things, and at least one individual), (V) (two ways the computer is used, three purposes), (e)(8) (two attributes, four objects) and (g)'s exclusion (two acts, three things).
The other reading is pairing (a particular act with a particular source); the text does not suggest it.

**F9. Is a State conviction under (e)(10) "a conviction for another offense under this section"?**
Input `a State conviction that (e)(10) counts is a conviction for another offense under this section`.
(c) asks for "a conviction for another offense under this section" (lines 5220 to 5255).
(e)(10) widens "conviction" to a State conviction for a crime punishable by more than 1 year, an element of which is unauthorized access, or exceeding authorized access, to a computer; but a State crime is not an "offense under this section".
TRUE: the widening reaches the phrase, which gives (e)(10) work to do in (c) (the reading I take).
FALSE: only a conviction for an offence under § 1030 counts, and (e)(10) is idle for (c).
A life term counts as more than 1 year; a conviction under another federal statute is not "for another offense under this section" and does not count.
"Another" is read as a fact about the earlier conviction, which the caller supplies; whether the conviction is final, and whether it precedes the offence, are for the court (`the offence occurs after that conviction`).
Tested at both values.

**F10. "the value of such use is not more than $5,000 in any 1-year period" in (a)(4).**
Input `in any 1-year period, for (a)(4), is the 1-year period of greatest use and not the whole course of conduct`.
The `Use of the computer` record holds both figures, named for neither reading: `value of the use in the 1-year period of greatest use` and `value of the use over the whole course of conduct`.
TRUE: the carve-out compares the busiest 1-year period, so it holds only if no 1-year period exceeds $5,000.
FALSE: it compares the total over the whole course of conduct.
Tested at both values, and at $4,999.99, $5,000 and $5,000.01 on each figure.
An (a)(4) offence inside the carve-out has no maximum: the core says `no penalty is set` and the seat `REFUSE`s.

**F11. "loss to 1 or more persons during any 1-year period" in (I).**
Taken: one aggregate, in dollars, over all persons, for the 1-year period with the most loss, with the related-course loss taken to fall in the same period.
The aggregate is the caller's, in the `harm caused` record's loss field, and it includes the claimant's own loss.
The claimant is one of the persons, so (g) counts the greater of that field and the claimant's own (e)(11) loss (the sum of seven cost components): a claimant who has stated only their own costs has them counted, and one who has stated an aggregate that already includes them is not counted twice.
The first draft did not count the claimant's own costs at all (they only showed standing), so a claimant with $5,000 of own costs and the aggregate field left at 0 was refused without a word; the independent test author's failing assertion found it (S13), and the encoding was changed (decided by Claude 2026-12-17, pending Meng's review).
The other readings are that the sum is counted (which double counts an aggregate that includes the claimant), and that the claimant's own loss is never counted (the first draft).
The text does not tie the 1-year period of the aggregate to the time over which the claimant's own costs accrued; a claimant whose costs accrued over several years is counted at the whole, which can overstate the loss in any one year.

**F12. Harm is read as if completed, for attempts and for conspiracies.**
(c)(4)(A)(i) and (B)(i) say "(or, in the case of an attempted offense, would, if completed, have caused)".
The harm fields describe the harm the offence caused or would have caused, so an attempt and the offence itself use the same predicate.
The text names attempts only; a conspiracy (on F2 = TRUE) gets the same would-have-caused reading, which is a further reading, not the text's.

**F13. "any other offense under subsection (a)(5)" in (c)(4)(G).**
Taken: an offence under (a)(5)(A), (B) or (C) that none of (A) to (F) reaches.
So an (a)(5)(C) offence not after a conviction is a (c)(4)(G) offence of 1 year whatever harm it caused: (a)(5)(C) is in none of the harm-factor paragraphs.

**F14. The defendant of (g) and the meaning of "economic damages".**
"against the violator" and "economic damages" are not defined in the section; neither is modelled.
The relief answer says "economic damages only", and does not say what they are.

**F15. Is serious bodily injury or death that the offender causes "physical injury to any person"?**
Taken: yes (decided by Claude 2026-12-17, pending Meng's review): serious bodily injury or death that the offender knowingly or recklessly causes is physical injury, so factor (III) holds for an (a)(5)(B) offence that caused it, and for an (a)(5)(A) offence it adds (III) to what (E) or (F) already say.
The charge holds the two facts in two records (`harm caused`'s `physical injury to any person`, and `bodily harm`), and the encoding joins them (`the harm the offence caused, counting serious bodily injury and death as physical injury`), so a caller who states one need not state the other.
An offender who only "attempts to cause" it has caused no injury, and (III) does not hold for that alone; an attempted offence is read as if completed through the harm fields (F12).
The first draft did not join them, so an (a)(5)(B) offence that knowingly caused a death, with the (III) field left FALSE, was a 1-year offence; an adversarial review found it, and three of the independent test author's expectations, which kept the two apart, are now expected failures (S15).
The other reading keeps the two records apart and asks the caller to set both.

**F16. May an action be brought under (g) for an act done before (g) was added?**
(g) was added by Pub. L. 103-322, § 290001(d), enacted on 13 September 1994, and no note states an application date of its own (usc18-notes lines 21 and 101; the source credit at line 5302).
Taken: the claimant's questions refuse an act done before that day where the answer would turn on the point, saying that this encoding does not say whether (g) reaches it (decided by Claude 2026-12-17, pending Meng's review).
The answer turns on it where the action is begun in time and the other conditions of (g) are met; `may I` and `which relief` answer no where either fails, because that is the answer under both readings, and `by when`, which has no date of action to test, refuses for every act before that day.
The other readings answer: that (g) reaches it (which would make an act in 1990, discovered and sued in 2025, actionable, as the encoding answered before the notes were read), or that it does not (ordinary non-retroactivity, which would be a "no").
An act on 13 September 1994 or later is answered.

## What the Act turns out to say (findings)

Each of these was found by reading the text, and where a check could show it, by a test or a proof.

**S1. Six footnotes in the deposited text.**
The text carries footnotes the Office of the Law Revision Counsel added: after "section 1602(n)" in (a)(2)(A), "See References in Text note below" (line 5200); in (a)(5)(C), "So in original. The period probably should be a semicolon." (5208); in (a)(6)(B), "So in original. Probably should be followed by 'or'." (5211); in (c)(3)(B), "So in original. The comma probably should not appear." (5231); in (g), "So in original. Probably should be 'subclause'." (5292); in (j)(2), "So in original. Probably should be followed by a period." (5301).
Line 5280 also carries a stray "25(a) 1" in (e)(4)(I), a footnote marker with no footnote text.
None changes an answer here.
Five of the six say "So in original", which the Office's note uses for a glitch in the enacted wording; the sixth points to a References in Text note.
This encoding corrected none of them.

**S2. (c)(2)(B) and (c)(2)(C) overlap, and the text does not say which governs (proof obligation 4, refuted).**
(B) has no "does not occur after a conviction"; (C) has no "except as provided in".
An (a)(2) offence after a conviction that is also committed for gain is in both, at 5 and 10 years.
A third reading removes the overlap: (B) is an exception to (A) alone, so (C) governs a repeat offence.
See fork F1a.

**S3. (c)(4)(E) and (c)(4)(F) overlap (refuted).**
Serious bodily injury and death together are in both, at 20 years and life.
Neither says "except as provided in" the other.
See F1b.

**S4. The exception in (c)(4)(A) can never bite (proved).**
(A) says "except as provided in subparagraphs (E) and (F)", and (E) and (F) are about conduct in violation of (a)(5)(A), while (A) is about (a)(5)(B) offences.
The proof shows (A) applies in exactly the same cases with the exception written and with it left out.
It is written in the code anyway, because the text says it.
The exceptions in (B) and (C), which are about (a)(5)(A) offences, do bite.

**S5. (e)(9) says "government entity" and (e)(12) says "governmental entity".**
(e)(9) defines "government entity"; (e)(12), in listing what a "person" is, says "governmental entity", which no paragraph defines.
No rule in scope uses (e)(9).
This encoding reads (e)(12)'s word as ordinary English, so that the United States and a State are both within it.

**S6. (c)(4)(C)(ii) and (D)(ii) are redundant.**
(C)(i) and (D)(i) already say "an offense or an attempt to commit an offense", so "an attempt to commit an offense punishable under this subparagraph" in (ii) adds nothing.
Both are encoded as the same predicate.

**S7. No paragraph of (c) names a conspiracy (F2).**
(b) sends a conspiracy to (c), and (c) lists attempts twelve times and conspiracy never.

**S8. A (c)(4)(B) offence with no civil action (proof obligation 2).**
(g)'s gate lists (I) to (V) and stops: factor (VI), damage affecting 10 or more protected computers, makes an (a)(5)(A) offence a 10-year offence under (c)(4)(B) and does not let the victim sue.
The proof of "every (c)(4)(B) case gives a civil action" is refuted, and the pinned case (only (VI)) is proved.
The mutation below shows what catches someone adding (VI) to the gate.

**S9. Factor (I) is not the same factor in (c) and in (g).**
Its parenthesis adds the related-course loss "for purposes of an investigation, prosecution, or other proceeding brought by the United States only", so the aggregate for a prosecution can reach $5,000 where the aggregate for a private plaintiff does not.
(g) borrows the factor by name, and its claimant can be the United States ((e)(12)), so the factor takes a flag.

**S10. (a)(5)(C), whatever the harm, is a 1-year offence unless after a conviction.**
No harm-factor paragraph reaches (a)(5)(C): not (c)(4)(A), which is (a)(5)(B), nor (B), which is (a)(5)(A).
An (a)(5)(C) offence causing $1,000,000 of loss, with no earlier conviction, is a (c)(4)(G) offence.
(g) does not care which paragraph of (a) was violated, so the same victim can sue.

**S11. (a)(3) and (a)(6) never reach 5 years without a conviction.**
(c)(2)(B) is for (a)(2) alone, so an (a)(3) or (a)(6) offence that is committed for gain is still a 1-year offence unless after a conviction, when it is 10.

**S12. A flat table has no way to say "no offence".**
The vendor's table of the proofs returns 0 years where (c) sets nothing, which it cannot tell from a 0-year maximum.
The statute-faithful function answers `no penalty is set`, with the reason.

**S13. The independent test pass disagreed once (F11).**
`s1030-test-independent.l4` has 613 assertions, written from the text before the encoding was opened; 612 passed on the first run and 1 failed: a claimant whose own costs are $5,000, with the aggregate-loss field left at 0, was refused under (g), where the independent reading counts the claimant's own loss in "loss to 1 or more persons ... aggregating at least $5,000".
It was a defect in the first draft, not a fork of the text: the claimant's own costs were asked for and then not counted.
The encoding now counts the greater of the aggregate and the claimant's own loss (F11); that assertion passes.

**S14. `add years` gives an act on 29 February a day less.**
`add years` takes 29 February 2024 to 28 February 2026, so an act on 29 February and an act on 28 February both have the 2 years end on 28 February 2026.
On either value of F4 the 29 February act's period is a day shorter than any other day's: begun on 28 February 2026, it is in time on F4 = TRUE and out of time on FALSE, as for a 28 February act, and begun on 1 March 2026 it is out of time on both.
The clamp came with `add years`, which the brief names; the 1 March reading is not offered.
Tested for both days at both values of F4 in `s1030-test-g`.

**S15. Three of the independent author's expectations are overturned by F15.**
The independent file keeps `physical injury to any person` and the offender's state of mind toward serious bodily injury or death apart, and expects an (a)(5)(B) offence with no factor and a knowingly caused serious bodily injury, or a recklessly caused death, to be a (c)(4)(G) offence of 1 year (lines 515 and 517), and an attempt at (a)(5)(A) with a knowingly caused serious bodily injury, with F3 = FALSE and no factor, to be (c)(4)(G) too (line 407).
On F15 a serious bodily injury or a death that the offender causes is physical injury, so the answers are (c)(4)(A), 5 years, and (c)(4)(B), 10 years.
The three expectations are kept as they were written, the file is the independent author's, and `check.sh` expects exactly three failures from it (`expected_failed` in `check.sh`, `expected_red` in `encoding.json`).
If the reading F15 is wrong, those three pass and the tests of mine that say the opposite (in `s1030-test-c4`, from `generator/gentests.py`) fail.

**S16. Whose edits to the independent file.**
Nothing in it was changed except the shape of calls, since the encoding's inputs changed: every `Use of the computer` has a fourth field (the value written again, so both readings of F10 give the answer the author expected); the three `Readings of (c)` and the four `Readings of (g)` it builds are written in the new shapes with the answers of the old ones (greater governs for both pairs, State convictions count, the busiest 1-year period, a civil action by the United States counts the related loss, a loss-only claimant may count from the discovery); and the four `by when must I begin my action under (g)` calls take a claim as a fourth input.
No expected value was changed.

**S17. The section-text deposit omits notes, and an act before 1994 was answered.**
Before this revision `may I bring a civil action under (g)` answered TRUE for an act on 1 June 1990 discovered and sued in 2025 (F16).
The claimant's three questions now refuse it.
An action for an act that old that is out of time, or that fails another condition of (g), is still answered no.
**Not covered:** (g) was also changed by Pub. L. 104-294 (1996), Pub. L. 107-56 (2001, which brought in the factor gate and the design and manufacture exclusion) and Pub. L. 110-326 (2008); an act done between 13 September 1994 and one of those changes is answered under the present text, with nothing to say so.
The accused's seat takes no date at all.

## Tests

The test files are generated: `generator/gentests.py` writes `s1030-test-*.l4`, and running it again reproduces them byte for byte (checked 2026-12-17).
The expected values are the tables in that file, typed by hand from the text, with the source lines quoted above each group of assertions; none was copied from the encoding's output, and no assertion was edited to agree with the code.
Two things in the c4 file are rules written in Python, not tables: which harm factors are met for a prosecution and for a private claimant, and which paragraph follows.
They are the same reading of the text as the encoding's, typed a second time by the same reader, so they are not an independent check.
Seven files of mine, 965 assertions, none expected to fail:

| file | assertions | what it covers |
| --- | --- | --- |
| `s1030-test-comparators.l4` | 47 | the three $5,000 comparators of § 1030, each at $4,999.99, $5,000 and $5,000.01: (a)(4), (c)(2)(B)(iii), (c)(4)(A)(i)(I) (the last also through (c)(4)(B) and (g)); (a)(4)'s "1-year period" at both values of F10 |
| `s1030-test-a2.l4` | 39 | an (a)(2) first offence at $5,000 and $5,000.01 with no purpose; (c)(2)(B)(i), (ii) and (iii) alone, each leaf of each list alone; (a)(3) and (a)(6) never reach (B) |
| `s1030-test-prior.l4` | 64 | the prior-conviction branch of (c)(1), (c)(2)(C), (c)(3)(B), (c)(4)(C) and (D); a State conviction at 0.5, 1, 1.5 and 2 years and life, with and without an element, and a conviction that does not precede the offence; a State conviction at both values of F9; (b) attempts and conspiracies at both values of F2 |
| `s1030-test-c4.l4` | 577 | each harm factor alone, for (c)(4)(A), (c)(4)(B), (c)(4)(G) and (g)'s gate; each leaf of (II) and (V); (VI) at 9, 10 and 11; none of the factors; (E) and (F) with each state of mind alone; serious bodily injury and death caused or attempted, as factor (III) (F15); every value of F1a and F1b, and each of their combinations; F3 at both values |
| `s1030-test-g.l4` | 166 | who may sue; the gate, with (VI) alone; the economic-damages limit at both values of F5; the exclusion for negligent design; the 2-year limit from the act and from the discovery, the day before, the day of and the day after, at both values of F4; a 29 February act and a 28 February act, at both values of F4 (S14); the claimant's own loss is counted with the aggregate (F11); both values of F6a with the reviewer's probe case; both values of F7; an act the day before, the day of and the day after (g) was added, and one in 1990, in time, out of time and failing a condition (F16) |
| `s1030-test-definitions.l4` | 35 | (e)(8) each pair; (e)(11) each component and their sum; (e)(10) at 0.5, 1, 1.01 and 2 years and life, and at both values of F9 |
| `s1030-test-seat.l4` | 37 | the two seats' exports, including the `REFUSE`s with their messages (the third of the accused's, a charge no paragraph reaches, cannot arise: the last proof of obligation 4), and the claimant's three questions on each side of the date of F16 |
| `s1030-test-independent.l4` | 613 | not mine: written by a second session from the text, before it opened the encoding, and self-contained (it imports none of my fixtures); 610 pass and 3 are expected failures (S15); the call-shape edits are S16 |

The scenario list of the brief is covered as follows.
- The three $5,000 comparators at the three values: `s1030-test-comparators`.
- An (a)(2) first offence at $5,000 and $5,000.01, then (i), (ii), (iii) alone: `s1030-test-a2`.
- An (a)(5)(A) offence with only factor (VI): the criminal maximum 10 years under (c)(4)(B), and no civil action under (g): `s1030-test-c4` and `s1030-test-g`.
- Each harm factor alone for (c)(4)(A), (c)(4)(B) and (g), and none: `s1030-test-c4`.
- The prior-conviction branches: `s1030-test-prior`.
- (c)(4)(E) and (F): `s1030-test-c4`.
- (g)'s 2-year limit and economic-damages limit: `s1030-test-g`.

The independent test pass of the encoding-a-subject skill was run by a second session, which wrote `s1030-test-independent.l4` (613 assertions) from the text before reading the encoding; I read only its header, its commit message and the rows around the failing assertion.
My own 965 assertions, and the proofs, come from the same reader as the code.

## Checks

`srcrefs.py check --refs`, and `--strict`, against `../../registers/source-bundle/usc18.txt`, over every module:

```
$ python3 -I srcrefs.py check --refs ../../registers/source-bundle/usc18.txt s1030-*.l4
$ python3 -I srcrefs.py check --strict ../../registers/source-bundle/usc18.txt s1030-*.l4
srcrefs check: 268 src: lines, 161 runs, 84 locators, 0 problems
srcrefs check: 268 src: lines, 161 runs, 84 locators, 0 problems
```

`check.sh`, with `L4_MAIN_BUILD=109`:

```
$ L4_MAIN_BUILD=109 ./check.sh
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.109 (main, 4c887e0, 2026-11-04)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
s1030-a-offences.l4                            0         0       0        0         0 |      0         0       0        0  same
s1030-c-penalties.l4                           0         0       0        0         0 |      0         0       0        0  same
s1030-e-definitions.l4                         0         0       0        0         0 |      0         0       0        0  same
s1030-fixtures.l4                              0         0       0        0         0 |      0         0       0        0  same
s1030-g-civil-action.l4                        0         0       0        0         0 |      0         0       0        0  same
s1030-harm-factors.l4                          0         0       0        0         0 |      0         0       0        0  same
s1030-nouns.l4                                 0         0       0        0         0 |      0         0       0        0  same
s1030-seat-victim.l4                           0         0       0        0         0 |      0         0       0        0  same
s1030-seat.l4                                  0         0       0        0         0 |      0         0       0        0  same
s1030-test-a2.l4                               0        39       0        0         0 |      0        39       0        0  same
s1030-test-c4.l4                               0       577       0        0         0 |      0       577       0        0  same
s1030-test-comparators.l4                      0        47       0        0         0 |      0        47       0        0  same
s1030-test-definitions.l4                      0        35       0        0         0 |      0        35       0        0  same
s1030-test-g.l4                                0       166       0        0         0 |      0       166       0        0  same
s1030-test-independent.l4                      3       610       3        0         3 |      3       610       3        0  same
s1030-test-prior.l4                            0        64       0        0         0 |      0        64       0        0  same
s1030-test-seat.l4                             0        37       0        0         0 |      0        37       0        0  same
TOTAL (17 modules)                             3      1575       3        0           |      3      1575       3        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261218-06ddf83 (unstable, 06ddf83, 2026-12-18), clean=true; main-check 1.6.109 (main, 4c887e0, 2026-11-04), clean=true
```

`check.sh`, with the default newest main build:

```
$ ./check.sh
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.117 (main, d5d1d05, 2026-12-17)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
s1030-a-offences.l4                            0         0       0        0         0 |      0         0       0        0  same
s1030-c-penalties.l4                           0         0       0        0         0 |      0         0       0        0  same
s1030-e-definitions.l4                         0         0       0        0         0 |      0         0       0        0  same
s1030-fixtures.l4                              0         0       0        0         0 |      0         0       0        0  same
s1030-g-civil-action.l4                        0         0       0        0         0 |      0         0       0        0  same
s1030-harm-factors.l4                          0         0       0        0         0 |      0         0       0        0  same
s1030-nouns.l4                                 0         0       0        0         0 |      0         0       0        0  same
s1030-seat-victim.l4                           0         0       0        0         0 |      0         0       0        0  same
s1030-seat.l4                                  0         0       0        0         0 |      0         0       0        0  same
s1030-test-a2.l4                               0        39       0        0         0 |      0        39       0        0  same
s1030-test-c4.l4                               0       577       0        0         0 |      0       577       0        0  same
s1030-test-comparators.l4                      0        47       0        0         0 |      0        47       0        0  same
s1030-test-definitions.l4                      0        35       0        0         0 |      0        35       0        0  same
s1030-test-g.l4                                0       166       0        0         0 |      0       166       0        0  same
s1030-test-independent.l4                      3       610       3        0         3 |      3       610       3        0  same
s1030-test-prior.l4                            0        64       0        0         0 |      0        64       0        0  same
s1030-test-seat.l4                             0        37       0        0         0 |      0        37       0        0  same
TOTAL (17 modules)                             3      1575       3        0           |      3      1575       3        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261218-06ddf83 (unstable, 06ddf83, 2026-12-18), clean=true; main-check 1.7.117 (main, d5d1d05, 2026-12-17), clean=true
```

1,575 of 1,578 assertions are satisfied; the 3 that fail are the independent file's expected failures (S15), which `check.sh` expects, so the run is clean; none refuses; every module reads the same on both `main` builds.
There is no regulative rule and no `#TRACE` in this encoding, so the check's blind spot for traces does not apply.

## Proofs

`l4 prove` on `proofs/s1030-proofs.l4` and the modules copied into a fresh temporary directory (what `prove.sh` did; it is no longer in the repository).
The table is as run on 2026-12-23 with an `l4` built from `unstable` at c25b9c9da5 (the commit of the prerelease `unstable-20261223-c25b9c9`; its `l4 --version` prints `dev`) and z3 4.16.0; the first run, with `unstable-20261218-06ddf83 (unstable, 06ddf83, 2026-12-18)`, gave the same verdict at every line but 326.
Free inputs are a section `GIVEN` of the proofs file: z3 chooses a charge, readings and claim.
The solver may choose a negative dollar amount; where it matters (obligation 2's first assertion) the counterexample says so.

| obligation | line | what it says | verdict | `l4 prove` adds |
| --- | --- | --- | --- | --- |
| 1 | 305 | (a)(2), not after a conviction, neither (i) nor (ii), the charge reaches (c), value exactly $5,000: `a penalty under (c)(2)(A)`, 1 year | **proved** | the spot check reached no point where the premises hold (none of the 64 sample points met them); z3 found an input that does, and the evaluator agreed there, so the claim was checked at one point where the premises hold |
| 1 | 306 | the same at any value AT MOST $5,000: 1 year | **proved** | the evaluator agreed at 64 sample points, 4 of them where the premises hold |
| 1 | 307 | the same at any value GREATER THAN $5,000: `a penalty under (c)(2)(B)`, 5 years | **proved** | the spot check reached no point where the premises hold (none of the 64 sample points met them); z3 found an input that does, and the evaluator agreed there, so the claim was checked at one point where the premises hold |
| 2 | 312 | "every (c)(4)(B) 10-year case gives a civil action under (g)": the counterexample is an (a)(5)(A) charge (a conspiracy) whose only harm is factor (VI), with 11,504 protected computers and a loss under $5,000 that the solver reached with negative amounts; the next but one row pins a natural one | **refuted** |  |
| 2 | 314 | the same case pinned: an (a)(5)(A) offence, not after a conviction, no serious bodily injury or death, with factor (VI), and (g)'s gate closed, is a (c)(4)(B) case (true by construction, see above) | **proved** | the spot check reached no point where the premises hold (none of the 64 sample points met them); z3 found an input that does, and the evaluator agreed there, so the claim was checked at one point where the premises hold |
| 2 | 317 | the first assertion again, restricted to the offence itself (not a conspiracy) and to losses that are not negative, the claimant's own included: refuted, with factor (VI) as the only harm; the counterexample is an (a)(5)(A) offence with an aggregate loss of $130, a related-course loss of $4,870, the claimant's own costs of $4,392 (an educational institution) and 32,612 protected computers | **refuted** |  |
| 3 | 322 | the date-free conditions of (g) imply at least one of the factors (I) to (VI) (true by construction) | **proved** | the evaluator agreed at 64 sample points, 5 of them where the premises hold |
| 3 | 324 | the stronger form: they imply at least one of (I) to (V) (true by construction; the one the mutation breaks) | **proved** | the evaluator agreed at 64 sample points, 5 of them where the premises hold |
| 3 | 326 | the whole of (g), with the time limit, for an act done on or after 13 September 1994: the date of discovery is a `MAYBE DATE`, and the function that gives the relief has a `REFUSE` arm for an act done before that date, which the solver would choose (an act in 1600); `l4 prove` reads that arm as a point at which the claim is not decided, so without the premise on the act the assertion is `unknown` (refused there, not refuted), and with it, proved; the time limit itself is also tested (`s1030-test-g`) | **proved** | the evaluator agreed at 64 sample points, 36 of them where the premises hold; on `unstable-20261218-06ddf83` the line was **unknown** (out of fragment: the parametric type `MAYBE`), and stayed unknown in scratch copies with either the `MAYBE` or the `REFUSE` removed |
| 4 | 331 | no charge falls under two paragraphs of (c) with different maximum terms: refuted; the counterexample is an (a)(2) offence after a State conviction, with information worth $5,001, which is (c)(2)(B)(iii) and (C) together | **refuted** |  |
| 4 | 333 | the only overlaps with different terms are (c)(2)(B) with (c)(2)(C), and (c)(4)(E) with (c)(4)(F) | **proved** | the evaluator agreed at 64 sample points, 1 of them where the premises hold |
| 4 | 335 | (c)(2)(B) and (c)(2)(C) never both apply: refuted; the same kind of counterexample, an (a)(2) offence after a State conviction with information worth $5,001 | **refuted** |  |
| 4 | 336 | (c)(4)(E) and (c)(4)(F) never both apply: refuted, with serious bodily injury and death, each only attempted, together | **refuted** |  |
| 4 | 338 | on the third reading of F1a, (c)(2)(B) and (c)(2)(C) never both apply (the overlap goes) | **proved** | the evaluator agreed at 64 sample points, 1 of them where the premises hold |
| 4 | 340 | (c)(2)(A) and (c)(2)(B) never both apply (the text's "except as provided in (B)"; true by construction) | **proved** | the evaluator agreed at 64 sample points |
| 4 | 341 | (c)(4)(A) never applies with (E) or (F) ("except as provided in (E) and (F)"; true by construction) | **proved** | the evaluator agreed at 64 sample points |
| 4 | 342 | the same for (c)(4)(B) (true by construction) | **proved** | the evaluator agreed at 64 sample points |
| 4 | 343 | the same for (c)(4)(C) (true by construction) | **proved** | the evaluator agreed at 64 sample points |
| 4 | 344 | (c)(4)(G), "any other offense", never applies with (A) to (F) (true by construction) | **proved** | the evaluator agreed at 64 sample points |
| 4 | 346 | (c)(4)(A) applies in exactly the same cases with its "except as provided in (E) and (F)" and without it (finding S4) | **proved** | the evaluator agreed at 64 sample points |
| 4 | 348 | every charge that reaches (c), other than an (a)(4) charge inside the carve-out, falls under at least one paragraph | **proved** | the evaluator agreed at 64 sample points, 53 of them where the premises hold |
| 5 | 353 | the flat table, which calls no function of the encoding, equals the statute-faithful function on every input (a penalty of none read as 0 years) | **proved** | the evaluator agreed at 64 sample points |
| 5 | 355 | the table with `AT LEAST 5000` for "exceeds $5,000" is not equal: refuted; the counterexample is an (a)(2) offence not after a conviction, information worth exactly $5000, no purpose: the faithful function gives 1 year under (c)(2)(A), the wrong table gives 5 | **refuted** |  |
| 5 | 357 | the same, restricted to an (a)(2) offence not after a conviction with neither (i) nor (ii): refuted at exactly $5000, as above | **refuted** |  |

The last lines `l4 prove` printed:
```
coverage: 24 #ASSERT: 0 decided by evaluation, not re-proved; 24 obligations: 17 proved, 7 refuted, 0 unknown
solver: Z3 version 4.16.0 - 64 bit
```

The comment at line 11 of `s1030-g-civil-action.l4` that says `l4 prove` does not read the `MAYBE DATE` is as it was written for the first build, and is left as it is, because the `checked_with` rows in `encoding.json` record a hash of the modules.

### Which proofs are true by construction

- Rows 340 to 344 of the table (the "except as provided in" pairs) are true by construction: each `... applies` predicate is written with the exception in it, so these restate the definitions.
  They are not a check of the text's ordering; they make the ordering visible, and row 346 (finding S4) is the one in the group that has content.
- Rows 322 and 324 (obligation 3) are true by construction: the gate is an OR of (I) to (V).
  Only 324 catches the mutation of obligation 6, and neither says anything about the text.
- Row 314 (obligation 2, pinned): its helper requires factor (VI) and no serious bodily injury or death, and does not exclude (I) to (V); the assertion adds that (g)'s gate is closed, and that conjunct plays no part in proving the conclusion.
  The content of obligation 2 is the solver's counterexample in rows 312 and 317, which shows that a (c)(4)(B) case with no civil action exists.
  The helper is named for what it requires (`... with factor (VI)`), not "harm only by factor (VI)".

### Obligation 5: the flat table, and the comparator bug

`a vendor's table of maximum terms` is a table of the kind a compliance vendor might write: one row for each offence, the maximum term in the cell, and the decisions behind the cells (is there a prior conviction, is the information aggravated, is there a harm) worked out in place.
**It calls no function of the encoding.**
Every comparator it uses is written again in it from the text: (a)(4)'s `AT MOST 5000` on either figure of the use, factor (I)'s `AT LEAST 5000` on the two losses added, (VI)'s `AT LEAST 10`, (II)'s `AT LEAST 1`, (e)(10)'s `GREATER THAN 1`, and (c)(2)(B)(iii)'s `GREATER THAN 5000`; so are the lists of (c)(2)(B)(i) and (ii), of (II), (IV) and (V), the join of serious bodily injury and death to physical injury (F15), and the three readings that decide (B) and (C), (E) and (F), conspiracies and attempts.
It reads only the encoding's records and constructors.
The first draft of the table called four of the encoding's own predicates, and so could not see a mistake in them (found by the adversarial review, R2).
`l4 prove` proves the table equal, on every input, to `the penalty for the charge`, with a penalty of none read as nought years (which is itself the flaw S12).
What this checks, independently of the encoding's own predicates: the comparators, the lists and the offence-by-offence dispatch, as read a second time by the same reader; it does not check that either reading is the text's, and the table is as much mine as the encoding.
The copy `a vendor's table of maximum terms, with one comparator wrong` has `AT LEAST 5000` where (c)(2)(B)(iii) says "exceeds $5,000".
`l4 prove` refutes the equality, and prints a counterexample whose information is worth exactly $5000; the assertion restricted to an (a)(2) first offence with neither (i) nor (ii) is refuted too, at exactly $5000 (rows 355 and 357 of the table above say what each counterexample is).
Two mutations of the encoding itself, made in scratch copies outside the deposit, test that the equality now sees mistakes in the leaves (the reviewer's mutants).
The `l4 prove` verdicts given for the mutations here and under obligation 6 are from `unstable-20261218-06ddf83` and were not repeated on the newer build, on which the deposit prints `17 proved, 7 refuted, 0 unknown`; the `check.sh` failure counts are from 2026-12-17 and were not repeated:
- factor (I) changed from `AT LEAST 5000` to `GREATER THAN 5000`: the equality is refuted (`3 obligations: 0 proved, 3 refuted, 0 unknown`), with a counterexample whose aggregate loss is exactly $5,000 (a loss of -16,652 and a related-course loss of 21,652, on an (a)(5)(B) offence): the encoding says no factor, the table says (I).
- (e)(10) changed from `years GREATER THAN 1` to `years AT LEAST 1`: the equality is refuted (`3 obligations: 0 proved, 3 refuted, 0 unknown`), with a State conviction punishable by exactly 1 year: the table says "not more than 1 year", the mutant says more.
Run on the unmutated proofs file's obligation-5 assertions alone, with the same helpers; the test files catch the same mutations (`check.sh` on the mutant: 74 new failures for the first, in `s1030-test-c4` 18, `s1030-test-comparators` 6, `s1030-test-g` 24, `s1030-test-independent` 23 and `s1030-test-seat` 3; 3 new failures for the second, in `s1030-test-definitions` 1, `s1030-test-prior` 1 and `s1030-test-independent` 1).

### Obligation 6: the mutation

Done in a scratch copy outside the deposit: factor (VI) added to `the conduct involves 1 of the factors in subclauses (I) to (V)`, the gate of (g).
- **`check.sh` (unstable): 15 assertions fail beyond the 3 expected ones** (18 failures of 1,555 in all), in four files: `s1030-test-c4` (2: the (g) gate with (VI) alone at 10 and 11 protected computers), `s1030-test-g` (4: the gate and the relief, at 10 and 11), `s1030-test-seat` (1: `may I bring a civil action under (g)` with 10 protected computers), and `s1030-test-independent` (8, with its 3 expected ones).
  At 9 protected computers nothing fails.
- **`l4 prove`: the assertion "the conditions of (g) other than the time limit are met IMPLIES the harm is one of (I) to (V)" is refuted**, with a counterexample whose only factor is (VI): 10 protected computers, a related-course loss of 2, and an aggregate loss of -10,450 (the solver chose a negative amount; the claimant is a financial institution).
  The assertion with (I) to (VI), which obligation 3 states literally, stays proved, so by itself it cannot catch the mutation; the (I) to (V) form is the one that does.
  The pinned obligation-2 assertion (a (VI)-only (c)(4)(B) case with no civil action) is no longer a proof of anything: `l4 prove` reports it `proved (vacuous: no input satisfies the premises ...)`, because no input meets its premises any more.
  The last lines `l4 prove` printed for the mutant: `coverage: 24 #ASSERT: 0 decided by evaluation, not re-proved; 24 obligations: 15 proved (1 vacuous), 8 refuted, 1 unknown`, against `24 obligations: 16 proved, 7 refuted, 1 unknown` for the deposit on that build.
- The mutation was made in a scratch copy and kept out of the deposit; the check was run on the tree as then committed (1,555 assertions).

## Departures from the commons guide

- **`REFUSE`.** The guide's section 5 says to write for the stable binary and not to use `REFUSE`; the common brief for this encoding sets the target at `main` build 109 or later, the first build that reads it, and asks for honest abstention.
  Three `REFUSE`s are in the accused's seat, each with its reason in words (a conspiracy no paragraph names, an (a)(4) charge inside the carve-out, and a charge no paragraph reaches, which the proofs show cannot arise).
  The claimant's seat refuses in one case, an act done before (g) was added, where the answer would turn on it (F16).
- **Records on the seats.** Section 3 of the guide asks for plain inputs, one for each fact the person can state; the seats take records (see O2).
- **Tests beside the modules.** See O3.

## Open questions

- **O1. (e)(2) "protected computer" is not encoded.** (c)(4)(A)(i)(VI) takes the count of protected computers as a number; whether each computer is protected is a fact as found.
  The definition has three limbs, about twenty leaves, and no rule in scope branches on them.
  A reviewer who wants it can add a function over the count's inputs.
- **O2. The seat layers take records, not plain inputs.** The commons guide asks for one plain input for each fact the person can state; the accused's facts run to some fifty (the charge, with its nested harms), so the seat takes the charge as one record and the readings as another.
  Whether the website's Interact form can take them is not known.
- **O3. Tests sit beside the modules, not in `tests/`**, because `IMPORT` finds only modules in the importing file's own folder.
- **O4. Which value of each reading should the seat present?** The seat exports take all ten readings as inputs and present none; the fixtures use the readings I take (F1a and F1b the greater governs, F2 to F5 TRUE, F6a TRUE, F7 TRUE, F9 TRUE, F10 TRUE).
- **O5. The independent test pass is one session's reading.** It agreed with the encoding on 612 of 613 assertions at first; its one disagreement was a defect, now fixed (S13), and three of its expectations are overturned by a reading I took afterwards (S15), for the reviewer to rule on; two readers are not a domain expert.
- **O6. The fine is not computed (18 U.S.C. § 3571).**
- **O7. No expert has reviewed this encoding.**
