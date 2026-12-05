# Protection from Harassment Act 2014: eight key provisions as yes or no decisions (`ladders-sonnet-5.5`)

Status: draft, not read by a lawyer.
It describes what the Act says and takes no view on whether the Act is good policy.
Every reading choice below is marked "decided by Claude 2026-12-01, pending Meng's review", except fork F-PHA-14, which is dated 2026-12-04; its reading of the harms was ruled by Meng 2026-12-04 (card PHA14, option A), and its reading that the facts describe one act and one victim is pending.

Findings: 1 (`findings.json`): F1, Illustration (b) to section 3 gives as its reason a test (no reason to believe the letter would be seen by Y) that section 3 does not state (kind `example-vs-text`, status open).
The one declared expected-failed assertion is line 33 of `pha-s3-illustration-tests.l4`; no other assertion in the row fails.

## Seat

The repository's `CLAUDE.md` rules (2026-10-18) that every encoding is written from the seat of the individual to whom the law is applied, and gives officials no seat.
This row draws key provisions for illustration as ladder diagrams, and 3 of its 8 drawn decisions (`s11a`, `s12-2`, `s15a`) are put from the side of the court, a Minister, the Authority, the Commissioner, a Tribunal or an officer, which the seat rule gives no seat.
The other decisions are put from the side of the person the Act applies to.
No seat layer is written for the official-side decisions.
That departs from the ruling for those decisions: decided by Claude 2026-12-01, pending Meng's review.

## What this folder holds

- Eight decisions, each a rule that answers TRUE or FALSE and is meant to be drawn as a ladder diagram.
  First batch: `pha-s3.l4`, `pha-s12-2.l4` and `pha-s11a.l4`.
  Second batch: `pha-s7.l4`, `pha-s4.l4`, `pha-s10.l4`, `pha-s5-1a.l4` and `pha-s15a.l4`.
- Tests for each, written from the Act's own words and Illustrations: `pha-s3-tests.l4`, `pha-s3-illustration-tests.l4`, `pha-s12-2-tests.l4`, `pha-s11a-tests.l4`, `pha-s7-tests.l4`, `pha-s4-tests.l4`, `pha-s10-tests.l4`, `pha-s5-1a-tests.l4` and `pha-s15a-tests.l4`.
- `check.sh`, `fetch-main-l4.sh` and `srcrefs.py`, copied from the Broadcasting Act row (`../../../broadcasting-act-1994/encodings/legalese-sonnet-5.5/`).
  `cmp` printed no difference for `fetch-main-l4.sh` and `srcrefs.py` on 2026-12-01.
  `check.sh` differs from that row's copy by one line, the `expected_failed` entry for `pha-s3-illustration-tests.l4` (`diff` on 2026-12-01 printed that one added line, 121).
- `encoding.json` and `SOURCE-LICENSE.md`.
- `ladder/` (the picture build: `decisions.json`, `build.sh`, `make-recipe.py`, `recipe.md`, `recipe.pinned.json`; a build also writes two logs there, which are not committed) and `page/` (the built page, its manifest and receipts); see the section 'Page' below.
- The naive row beside this one (`../naive-2026-10/`) was not edited, and no module was copied from it.
  Read: its `encoding.json`; `pha-offences.l4` lines 1 to 140 (the quality definitions, section 3 and the start of section 4); `pha-cases.l4` lines 70 to 98 (the Illustrations to section 3); `pha-civil.l4` lines 150 to 275 (section 11A, and section 12 up to subsection (2E)).
  Not read: the rest of those files, its other modules and its `NOTES.md`.
  For the five decisions of the second batch no file of the naive row was opened.

The deposited text is `../../registers/source-bundle/PHA2014.txt`, the informal consolidation "version in force from 17/8/2026" (line 16 of the deposit).
Every quotation in the `.l4` files is a line of that file, copied by `srcrefs.py quote` with its line number, and re-checked by `srcrefs.py check`.

## Scope: which key provisions, and why each

| key | provision | question | why it was chosen |
|---|---|---|---|
| `s3` | section 3(1), (2), (3) | Is the conduct an offence under section 3? | It is the first offence in Part 2, and sections 8, 8A, 8B, 11 and 12 name it (deposit lines 1041, 1091, 1158, 1312 and 1381). A reader learns that the intent is to cause the harm, that publishing identity information is a limb of its own, and that the harm may fall on someone other than the person aimed at. |
| `s12-2` | section 12(1), (2), (2A), (9) | May a court make a protection order against the respondent under section 12(2)? | It is the main forward-looking civil remedy. A reader learns that a conviction or a finding of hurt is enough for the first limb, that the court also looks ahead, and that for section 3 only the person the respondent intended to harm may apply. |
| `s11A` | section 11A(1) | May the court award enhanced damages under section 11A? | It is the Act's civil remedy for online conduct. A reader learns that the victim must first ask in writing and that the respondent has an excuse route. |
| `s7` | section 7(1), (2), (4), (6), (7), (8), (10) | Is the conduct an offence of unlawful stalking under section 7? | It is the Act's longest offence provision (1,136 words in the coverage table) and the one with the most structure. A reader learns that one occasion can be a course of conduct, that the fault element has an objective alternative, and that the defences are a list of four. |
| `s4` | section 4(1), (1A), (2), (3) | Is the conduct an offence under section 4? | Subsection (1) states no intent of the accused. A reader learns that the person harmed need not be the person aimed at, and that there is a purpose-based exception for sexual or indecent material. |
| `s10-1` | section 10(1), (1A), (4); (3) is read and is not a condition | Is failing to comply with an order an offence under section 10(1)? | It is how the Act's orders are backed by an offence. A reader learns which orders are covered, that the referral to counselling or mediation is not, and that one non-compliance is not both an offence and a contempt. |
| `s5-1A` | section 5(1A), (2), (3)(b) | Is publishing identity information an offence under section 5(1A)? | It is the Act's offence about publishing personal details in connection with violence, and the only one in section 5 with a "knowing or having reasonable cause to believe" route. A reader learns that publishing an address or a photograph can be an offence without any threatening words. |
| `s15A` | section 15A(1), (2), (4)(b), with section 2(1) and (2) and section 21(1)(c) | May the court make a stop publication order against the respondent under section 15A? | It is the first of the Division 2 orders about false statements of fact. A reader learns that the order does not depend on the respondent knowing the statement is false, and that providers of four kinds of service are carved out of "publish". |

The key list as a whole is eight keys: the three above and `s7`, `s4`, `s10-1`, `s5-1A` and `s15A`, which the second batch added.
Six other key provisions were considered and are not in the first eight: `s5-1`, `s6-1`, `s6-1A`, `s8A`, `s15E` and `s16D-2`.
In the coverage table below they read `deferred: key provision considered, not in the first eight` (section 5 holds `s5-1`, section 6 holds `s6-1` and `s6-1A`).
Nothing in them was encoded.
Also considered, and left out with the reason in the coverage table: sections 8, 8B, 8C, 11, 13, 13B, 15B to 15D, 16A to 16BAA, 16BB and 17, and the orders under section 12(2E) to (2G) and section 13(1B) to (1D).

## What each decision says, in the Act's order

**`Is the conduct an offence under section 3?`** (`pha-s3.l4`, one record input holding twenty-five yes or no facts)

- The accused intended to cause harassment, alarm, distress or humiliation to another person (the target person), each its own fact; AND
- one of three kinds of conduct: (a) words or behaviour used (two facts) AND one of five qualities (five facts); OR (b) a communication of one of five qualities (five facts); OR (c) identity information published, of the target person or of a related person (two facts); AND
- as a result, the target person or some other person (two facts) AND one of the four harms (four facts); AND NOT
- the accused proves that the conduct was reasonable (section 3(3)).

**`May the court make a protection order against the respondent under section 12(2)?`** (`pha-s12-2.l4`, seven inputs)

- The applicant is the victim (for section 3, only the person to whom the respondent intended to cause harassment, alarm, distress or humiliation: section 12(9)); AND
- it is just and equitable in the circumstances; AND
- the respondent has contravened section 3, 4, 5, 6 or 7 in respect of the victim, OR has been convicted of that offence or a Schedule offence, OR has voluntarily caused hurt to the victim (section 12(2)(a) and (2A)); AND
- the respondent is likely to continue that contravention, OR is likely to commit another (section 12(2)(b)).

**`May the court award enhanced damages under section 11A?`** (`pha-s11a.l4`, six inputs)

- The claim is in civil proceedings for a statutory tort under section 11 against a respondent alleged to have contravened section 3, 4, 5 or 7 in respect of the victim; AND
- the conduct comprises wholly or partly of online activity; AND
- the court thinks it just and equitable to award enhanced damages; AND
- the victim made a reasonable written request to the respondent to address the online activity; AND
- the respondent failed to address it within a reasonable time, AND NOT had a reasonable excuse.

**`Is the conduct an offence of unlawful stalking under section 7?`** (`pha-s7.l4`, twelve inputs, nested in the Act's own groups)

- The course of conduct (section 7(10), in the Act's order): the accused's conduct was on one occasion AND (it is protracted OR the accused has a previous conviction under section 7 in respect of the same victim), OR it was on 2 or more occasions; AND
- the course of conduct involves acts or omissions associated with stalking (section 7(2)(a)); AND
- it causes harassment, alarm, distress or humiliation to the victim (section 7(2)(b)); AND
- the accused intends that, OR knows or ought reasonably to know that it is likely (section 7(2)(c) and (4)); AND NOT
- the accused proves one of the four defences of section 7(7): reasonable in all the circumstances; pursued under written law or rule of law or to comply with a condition or requirement under written law; lawfully done under a duty or power under written law to prevent or detect crime; done on behalf of the Government and necessary for national security, national defence or international relations.

**`Is the conduct an offence under section 4?`** (`pha-s4.l4`, nine inputs)

- One of four groups, two for paragraph (a) (words or behaviour) and two for paragraph (b) (a communication), each with the perception inside it (section 4(1)): the accused used threatening, abusive or insulting words or behaviour that were heard, seen or otherwise perceived by a person (the victim), OR the accused used sexual or indecent words or behaviour so perceived AND NOT they have a legitimate purpose related to science, medicine, education or art, OR the same two for a communication (section 4(1A) says "as the case may be"); AND
- the person who heard, saw or otherwise perceived it was likely to be caused harassment, alarm, distress or humiliation; AND NOT
- the accused proves that the accused had no reason to believe it would be perceived by the victim, OR that the accused's conduct was reasonable (section 4(3)).

**`Is failing to comply with an order an offence under section 10(1)?`** (`pha-s10.l4`, seven inputs)

- The order is one made under section 12(2) or (2E), OR one made under section 13(1) or (1B); AND
- the accused failed to comply with it; AND NOT
- the accused had a reasonable excuse, OR the provision is one mentioned in section 12(2B)(c) (or a requirement mentioned in section 12(3) relating to it), OR the non-compliance has been punished as a contempt of court (section 10(4)), OR the accused has proved that the accused did not have knowledge of the terms of the order at the time of the failure to comply (section 10(1A), reading A).

**`Is publishing identity information an offence under section 5(1A)?`** (`pha-s5-1a.l4`, six inputs)

- The accused published identity information of another person (the victim) or of a related person of the victim; AND
- either (a) with the intent to cause the victim to believe that unlawful violence will be used against the victim or any other person, OR with the intent to facilitate the use of unlawful violence against the victim or any other person; OR (b) knowing or having reasonable cause to believe that it is likely to cause that belief, OR likely to facilitate that violence; AND NOT
- the accused proves that the accused's conduct was reasonable (section 5(3)(b); the defence in section 5(3)(a) is limited by its words to subsection (1)(b)).

**`May the court make a stop publication order against the respondent under section 15A?`** (`pha-s15a.l4`, eight inputs)

- The applicant is the subject of the alleged false statement of fact; AND
- the respondent has made the relevant statement available as section 2(1) describes publishing, whether or not only by providing a service, AND NOT the respondent merely did an act for the purpose of, or incidental to, the provision of an internet intermediary service, a telecommunication service, a service of giving the public access to the internet or a computing resource service (section 15A(4)(b)); AND
- the relevant statement is a statement of fact; AND
- it is false OR misleading, wholly or in part (section 2(2)(b)); AND
- it is just and equitable in the circumstances to make the order; AND NOT
- the order would be made in respect of a class of persons prescribed under section 21(2) for an order under Division 2 of Part 3 (section 21(1)(c)).

### Inputs

Every input is a supplied yes or no fact, except that `s3` takes one record, `Accused`, whose parts are supplied yes or no facts (fork F-PHA-14).
Where the Act leaves a point to a judgment (threatening, abusive, insulting, sexual or indecent; reasonable; just and equitable; likely; reasonable time; reasonable excuse), the judgment is the input, named in the Act's words.
The meanings the Act gives to "communication", "identity information", "publish" and "related person" in section 2(1) are inside the inputs that use those words; section 2(1) is not encoded.

`pha-s3.l4` (one input, `accused`, of type `Accused`):

- `intent`, a `Harm`: `harassment`, `alarm`, `distress`, `humiliation`
- `conduct`, a `Quality`: `threatening`, `abusive`, `insulting`, `sexual`, `indecent`
- `words`; `behaviour`
- `communication`, a `Quality`
- `published identity of the target person`; `published identity of a related person`
- `affected the target person`; `affected some other person`
- `effect`, a `Harm`
- `proved the conduct reasonable`

`pha-s12-2.l4`:

1. the applicant is the victim of the alleged contravention of section 3, 4, 5, 6 or 7 (for section 3, only the person to whom the respondent intended to cause harassment, alarm, distress or humiliation)
2. it is just and equitable in the circumstances to make a protection order
3. the respondent has contravened section 3, 4, 5, 6 or 7 in respect of the victim
4. the respondent has been convicted of that offence, or any offence specified in the Schedule, in respect of the victim
5. the respondent has voluntarily caused hurt (within the meaning given by section 321 of the Penal Code 1871) to the victim
6. the respondent is likely to continue that contravention
7. the respondent is likely to commit another contravention of section 3, 4, 5, 6 or 7 in respect of the victim

`pha-s11a.l4`:

1. the claim is made in civil proceedings for a statutory tort under section 11 against an individual or entity alleged to have contravened section 3, 4, 5 or 7 in respect of the victim
2. the conduct that is the subject of the claim comprises wholly or partly of online activity
3. the court thinks it just and equitable in the circumstances to award enhanced damages
4. the victim made a reasonable written request to the respondent the effect of which is to ask the respondent to address the online activity that is the subject of the claim
5. the respondent failed to address the online activity within a reasonable time
6. the respondent had a reasonable excuse for failing to address the online activity

`pha-s7.l4`:

1. the accused's conduct was on one occasion
2. the conduct is protracted
3. the accused has a previous conviction under section 7 in respect of the same victim
4. the accused's conduct was on 2 or more occasions
5. the course of conduct involves acts or omissions associated with stalking
6. the course of conduct causes harassment, alarm, distress or humiliation to the victim
7. the accused intends to cause harassment, alarm, distress or humiliation to the victim
8. the accused knows or ought reasonably to know that the course of conduct is likely to cause harassment, alarm, distress or humiliation to the victim
9. the accused proves that the course of conduct was reasonable in all the circumstances
10. the accused proves that the course of conduct was pursued under any written law or rule of law or to comply with any condition or requirement imposed by any person under any written law
11. the accused proves that the course of conduct was lawfully done under a duty or power under any written law for the purpose of preventing or detecting crime
12. the accused proves that the course of conduct was done on behalf of the Government and was necessary for the purposes of national security, national defence or the conduct of international relations

`pha-s4.l4`:

1. the accused used threatening, abusive or insulting words or behaviour that were heard, seen or otherwise perceived by a person (the victim)
2. the accused used sexual or indecent words or behaviour that were heard, seen or otherwise perceived by a person (the victim)
3. the sexual or indecent words or behaviour have a legitimate purpose related to science, medicine, education or art
4. the accused made a threatening, abusive or insulting communication that was heard, seen or otherwise perceived by a person (the victim)
5. the accused made a sexual or indecent communication that was heard, seen or otherwise perceived by a person (the victim)
6. the sexual or indecent communication has a legitimate purpose related to science, medicine, education or art
7. the person who heard, saw or otherwise perceived it was likely to be caused harassment, alarm, distress or humiliation
8. the accused proves that the accused had no reason to believe that the words or behaviour used, or the communication made, by the accused would be heard, seen or otherwise perceived by the victim
9. the accused proves that the accused's conduct was reasonable

`pha-s10.l4`:

1. the order is one made under section 12(2) or (2E)
2. the order is one made under section 13(1) or (1B)
3. the accused failed to comply with the order
4. the accused had a reasonable excuse for failing to comply
5. the provision not complied with is a provision mentioned in section 12(2B)(c), or a requirement mentioned in section 12(3) relating to that provision
6. the non-compliance has been punished as a contempt of court
7. the accused has proved that the accused did not have knowledge of the terms of the order at the time of the failure to comply

`pha-s5-1a.l4`:

1. the accused published identity information of another person (the victim) or of a related person of the victim
2. the accused intended to cause the victim to believe that unlawful violence will be used against the victim or any other person
3. the accused intended to facilitate the use of unlawful violence against the victim or any other person
4. the accused knew, or had reasonable cause to believe, that the publication was likely to cause the victim to believe that unlawful violence will be used against the victim or any other person
5. the accused knew, or had reasonable cause to believe, that the publication was likely to facilitate the use of unlawful violence against the victim or any other person
6. the accused proves that the accused's conduct was reasonable

`pha-s15a.l4`:

1. the applicant is the subject of the alleged false statement of fact (the relevant statement)
2. the respondent has made the relevant statement available as section 2(1) describes publishing, whether or not only by providing a service
3. the respondent merely did an act for the purpose of, or incidental to, the provision of an internet intermediary service, a telecommunication service, a service of giving the public access to the internet or a computing resource service
4. the relevant statement is a statement of fact
5. the relevant statement is false, wholly or in part
6. the relevant statement is misleading, wholly or in part
7. it is just and equitable in the circumstances to make the stop publication order
8. the order would be made in respect of a class of persons prescribed under section 21(2) for an order under Division 2 of Part 3

## How this differs from the naive row

The naive row's section 3 has the same shape as `s3` here (intent AND a limb AND a result AND NOT the defence), with the five qualities as a record of five yes or no fields.
Since 2026-12-04 `s3` here also holds the five qualities in a record, used for paragraph (a) and again for paragraph (b), and the four harms in another, used for the intent and for the effect.
Its section 11A function (`pha-civil.l4`) calls a helper for the section 11 claim and has no input for "just and equitable"; `s11A` here has one input for the section 11 proceedings and one for "just and equitable" (section 11A(1): "if it thinks just and equitable").
Its section 12 function merges "likely to continue or to commit another contravention" into one input and handles section 12(9) in a helper for the section 3 case; `s12-2` here splits the two likelihoods into the two branches of section 12(2)(b), and carries section 12(9) in the first leaf's label.
Its section 12 function takes the section alleged as an enumerated input (`the section alleged` IS AN OffenceSection); `s12-2` names "section 3, 4, 5, 6 or 7" in its inputs.
These are differences of drawing and of the inputs, found by reading the files named above.
They were not run against each other.

For the five decisions of the second batch the naive row was not read, so no comparison is made.
Their formulas come from the Act's own words and the key-provision list (shape and forks), and the leaf counts are counted from the files in this folder: `s7` has 12 leaves, `s4` 9, `s10-1` 7, `s5-1A` 6 and `s15A` 8.
The key-provision list gave `s10-1` 5 leaves (6 with the knowledge fork) and `s15A` 7; this row has 7 and 8, because the two limbs of section 10(1) (a) and (b) are two leaves, as the Act writes them, and because of the section 21(1)(c) leaf (fork F-PHA-09).

## Fork register

Each fork is two readings of the text.
Each reading A below is the one the decision takes ("decided by Claude 2026-12-01, pending Meng's review", except F-PHA-14, dated 2026-12-04, whose reading of the harms was ruled by Meng 2026-12-04 (card PHA14, option A)).

### F-PHA-01: Illustration (b) to section 3 states a reason that section 3 does not (touches the formula by one leaf)

- The Act: Illustration (b) to section 3 reads as follows (deposit lines 463 to 465 and 472 to 473, sliced by script; lines 466 to 471 between them are page furniture and are left out; the left column is the line number).

```
463 |    (b) X writes a letter containing threatening words towards Y intending to send
464 | the letter to Y to cause him or her alarm. X decides not to send the letter and
465 | throws it away. Y finds the letter and is alarmed. X is not guilty of an offence
472 | under this section as he or she had no reason to believe that the letter would be
473 | seen by Y.
```

- Section 3(1) to (3) contain no condition about reason to believe that the words or communication would be seen by the target person.
  The same reason is written as a defence in section 4(3)(a) (lines 534-543), in section 5(3)(a) (lines 643-653) and in section 6(4)(a) (lines 751-760).
- Reading A (taken for the picture): subsections (1) to (3) are drawn as written; on the first sense of "make" below, and with Y's alarm caused "as a result", the Illustration is an example that the formula does not reproduce.
  The decision has twenty-five facts (seven before it was split on 2026-12-04, fork F-PHA-14).
- Reading B: add a leaf, "the accused had reason to believe the words or communication would be seen by the target person", as a condition.
  The decision would have twenty-six facts, and the Illustration would come out as it says.
- Effect on the tests: with the inputs of the Illustration's facts (intent true; writing the letter counted as making a threatening communication, the first sense of "make" below; Y's alarm counted as caused "as a result"; no defence proved), reading A answers TRUE and the Illustration's answer is FALSE.
  `pha-s3-illustration-tests.l4` holds that one assertion, with the Illustration's answer as the expected value and the Illustration's words quoted in its comment; under reading A it fails.
  The same input values are in `pha-s3-tests.l4` ("s 3(1)(b): a communication alone is enough") with the expected value TRUE: the two assertions cannot both hold for one decision.
  The one failure is declared as an expected failure in `encoding.json` (`expected_failed`: 1 for that module).
  Section 7A of the Interpretation Act says that an example or illustration is not to be taken as exhaustive and that, if it is inconsistent with the provision, the provision prevails. Whether the Illustration's answer is inconsistent with section 3(1) turns on points section 3(1) leaves open: what it is to "make" a communication (the two senses below), whether writing the words was to "use" them under section 3(1)(a), and whether Y's alarm was caused "as a result"; this note draws no conclusion on any of them.
  It is in its own module so that the one red assertion is named by `check.sh` and the other tests of section 3 stay green.
- The inputs of that test are one mapping of the Illustration's facts: X made a threatening communication by writing the letter.
- Two senses of "make" in section 3(1)(b), set side by side and not chosen between:
  - To bring into being.
    A written letter is words that can be perceived, which is how section 2(1) defines a communication (lines 186-189); that defines the thing and not what it is to make it, so it settles neither sense.
    X made one, so on the test's inputs reading A answers TRUE where the Illustration answers FALSE.
  - To send out, post or utter.
    X threw the letter away unsent and made no communication; if writing the words was not to "use" them under section 3(1)(a) either, reading A answers FALSE, which is the Illustration's answer.
    The text suggests that on this sense the communication need not reach the target person: in Illustration (c) to section 3, Y does not see the posts and X is guilty (lines 475-482), although the Illustration does not say which paragraph of section 3(1) the first post falls under.
    Section 4(1) also states making a communication and its being perceived as separate requirements (lines 498-508).
- Whether Y's alarm on finding a discarded letter is caused "as a result" is a separate question, which the words of section 3(1) leave open; if it is not, reading A answers FALSE on either sense of "make".
- What the Illustration adds is its reason, that X "had no reason to believe that the letter would be seen by Y".
  Section 3 does not state that test; sections 4(3)(a), 5(3)(a) and 6(4)(a) state it as a defence for the accused to prove.
  On the second sense of "make" (with no "use" of words) the drawn formula already gives the Illustration's answer whatever X had reason to believe, so a test on that sense would pass without testing the reason.

### F-PHA-02: "has contravened" and the defences (inside one input of `s12-2`)

- The Act: section 12(2)(a) asks whether the respondent "has contravened section 3, 4, 5, 6 or 7 in respect of the victim" (lines 1392-1393).
  The Part 2 defences are written for "proceedings for an offence" (for example lines 451-454, 534-543).
- Reading A (taken): "contravened" means the conduct the section prohibits or makes an offence (subsection (1), and subsection (1A) where the section has one, as sections 5 and 6 do: lines 608 and 706), so the Part 2 defences do not answer an application under section 12.
  Section 7 is the exception under reading A of F-PHA-05: its subsection (1) forbids "unlawfully" stalking (lines 803-804), and subsection (2) defines that "Subject to subsection (7)" (line 808), so for section 7 the four defences are part of the conduct and do answer an application under section 12.
  Under reading B of F-PHA-05 section 7 is no exception.
- Reading B: "contravened" means conduct for which there is no defence, so the defences do answer it for every section.
- It does not change the picture of section 12(2), because the contravention is one input.
  It changes what that input means, and what a later "section N is contravened" decision for sections 3 to 7 would contain.

### F-PHA-03: whether section 11A(1) needs a finding of contravention (touches the formula by one leaf)

- The Act: section 11A(1) applies "in any civil proceedings for a statutory tort under section 11 against any individual or entity alleged to have contravened section 3, 4, 5 or 7" (lines 1332-1334).
  Section 11(2) says that if the court is satisfied on the balance of probabilities that the respondent has contravened, the court may award damages (lines 1319-1323).
  Section 11A(2)(a) says enhanced damages are "in addition to any general and special damages that may be awarded" (lines 1352-1353).
- Reading A (taken): the first condition is the proceedings as section 11A(1) describes them, against a respondent alleged to have contravened.
  No finding is a condition of the words of section 11A(1).
- Reading B: add a leaf, "the court is satisfied on the balance of probabilities that the respondent has contravened that section as alleged by the victim" (section 11(2)).
- Under reading A, a case where proceedings are on foot and no finding has been made is folded into the first input, which is TRUE there.

### F-PHA-04: whether the victim's application is a condition of section 12(2) (touches the formula by one leaf)

- The Act: section 12(1) lets the victim "make an application to a court for a protection order" (lines 1380-1382).
  Section 12(2) says "A court may, if it is just and equitable ... make a protection order" and does not mention an application.
  Section 13(1) opens "Where, upon an application for a protection order under section 12(2)" (line 1615).
- Reading A (taken): the victim's application is the first condition of the court's power.
- Reading B: the power in section 12(2) has no condition about who applies, and the first leaf is dropped.
- Under reading A, a case where the court acts and the applicant is not the victim answers FALSE.
  The text of section 12(2) does not say that in terms; the case is folded into the first input.

### F-PHA-05: the defences of section 7(7) and the words "Subject to subsection (7)" (does not touch the offence formula)

- The Act: section 7(2) opens "Subject to subsection (7), an individual or entity (called in this section the accused) unlawfully stalks another person" (lines 808-810).
  Subsection (7) opens "In any proceedings for an offence under subsection (6), it is a defence for the accused to prove" (lines 973-974).
- Reading A (taken): the defences are part of what unlawful stalking is, so they answer a claim under section 11 as well as a prosecution.
- Reading B: the defences answer only a prosecution.
- Read with F-PHA-02, reading A of both gives different answers for section 7 and for sections 3 to 6 on an application under section 12: the defences answer it for section 7 and not for the others.
- The decision asks whether the conduct is an offence, so under both readings the four defences are a NOT group in `pha-s7.l4`.
  The fork changes what a later decision "the accused unlawfully stalks the victim" would contain.

### F-PHA-06: the acts listed in section 7(3) (touches the formula)

- The Act: section 7(2)(a) requires a course of conduct which "involves acts or omissions associated with stalking" (line 813).
  Section 7(3) opens "The following are examples of acts or omissions which, in particular circumstances, are ones associated with stalking" (lines 835-836) and lists eight, (a) to (f) with (ca) and (cb) (lines 838-880).
- Reading A (taken): the acts are examples and not a limb of the test, so the decision has one supplied fact, `the course of conduct involves acts or omissions associated with stalking`.
  The decision has twelve leaves.
- Reading B: draw the eight listed acts as an OR group in place of that one leaf.
  The decision would have nineteen leaves.
- The Illustrations to section 7(3) say of each act whether it is associated with stalking; they give that one input and not an answer, so `pha-s7-tests.l4` uses (a) and (g) with the other inputs supplied.

### F-PHA-07: the reach of the legitimate-purpose exception in section 4(1A) (touches the formula)

- The Act: section 4(1A) says an individual or entity "does not contravene subsection (1) where the sexual or indecent words or behaviour, or the sexual or indecent communication (as the case may be), has a legitimate purpose related to science, medicine, education or art" (lines 512-515).
- Reading A (taken): the exception removes only the sexual or indecent quality, so words that are also threatening, abusive or insulting remain a contravention.
  Formula: (threatening, abusive or insulting) OR ((sexual or indecent) AND NOT legitimate purpose).
- Reading B: where the words are sexual or indecent and have the purpose there is no contravention whatever else they are.
  Formula: quality AND NOT ((sexual or indecent) AND legitimate purpose).
- Under the two readings a case with all three of threatening, abusive or insulting, sexual or indecent, and a legitimate purpose answers TRUE (A) and FALSE (B).
  One assertion in `pha-s4-tests.l4` records the case under reading A and says so in its comment.

### F-PHA-08: the presumption of knowledge in section 10(1A) (touches the formula by one leaf)

- The Act: section 10(1A) says "an accused is presumed, until the contrary is proved, to have knowledge of the terms of an order made under this Act at and after the time when the order takes effect" (lines 1282-1285).
  Section 10(1) states no knowledge element and does not say who proves the contrary.
- Reading A (taken): a NOT leaf, `the accused has proved that the accused did not have knowledge of the terms of the order at the time of the failure to comply`.
  The decision has seven leaves.
- Reading B: no leaf, because the subsection is a rule about proof and subsection (1) states no knowledge element.
  The decision would have six leaves.
- The leaf names the accused as the one who proves (`the accused has proved that ...`), although the Act does not say by whom the contrary is proved (decided by Claude 2026-12-01, pending Meng's review).
- The leaf asks about the time of the failure to comply.
  The first wording, "at and after the time when the order took effect", could be read as asking only about the time the order took effect; the presumption is of knowledge "at and after" that time (lines 1283-1285), and the offence is a failure to comply at a time after it.
  A case where the accused did not know the terms when the order took effect, read them a week later and then failed to comply is one where the contrary is not proved for the time of the failure, so the presumption stands and the answer is TRUE (`pha-s10-tests.l4`; decided by Claude 2026-12-01, pending Meng's review).

### F-PHA-09: section 21(1)(c) as a condition of the stop publication order (touches the formula by one leaf)

- The Act: section 21(1) says "The following orders must not be made in respect of any class of persons, as prescribed under subsection (2)" (lines 3894-3895), and paragraph (c) lists "any order made under Division 2 of Part 3" (line 3912).
  Subsection (2) lets the Minister prescribe by order in the Gazette "the classes of persons, and the orders in respect of each class of persons so prescribed, to which subsection (1) applies" (lines 3916-3918).
- Reading A (taken): a last NOT leaf, `the order would be made in respect of a class of persons prescribed under section 21(2) for an order under Division 2 of Part 3`, because the text says the order "must not be made".
  The decision has eight leaves.
- Reading B: no leaf, because whether a class has been prescribed is outside the conditions of section 15A itself; this is the key-provision list's seven leaves.
- The classes prescribed were not checked, so the leaf is a supplied fact.
  Section 21(1)(a) for `s12-2` is a different case: it reaches only an order that provides what section 12(2B)(b) describes, so `s12-2` has no leaf for it (see the section on what the Act does not say).

### F-PHA-10: section 6 and "has contravened" (inside one input of `s12-2`; touches no formula)

- The Act: section 12(2)(a) reaches "section 3, 4, 5, 6 or 7" (line 1392).
  Section 6 has no "must not" subsection: subsection (1) ends "shall be guilty of an offence" (line 700) and so does subsection (1A) (line 727).
  Subsection (2) says "No offence is committed under this section unless the accused ... knows or ought reasonably to know that the victim was acting in the victim's capacity as a public servant or public service worker" (lines 736-740).
- Reading A (taken): a contravention of section 6 for section 12(2)(a) is the conduct of subsection (1) or (1A); the knowledge condition of subsection (2) is outside the supplied fact.
- Reading B: the contravention includes the knowledge condition, because without it no offence is committed.
- `s12-2` has one supplied input for the contravention, so the fork changes what that input means for section 6 and no formula (decided by Claude 2026-12-01, pending Meng's review).

### F-PHA-11: section 10(4) as a condition of the offence (touches the formula by one leaf)

- The Act: section 10(4) says "A person cannot be convicted of an offence under subsection (1) in respect of any non-compliance with an order which has been punished as a contempt of court" (lines 1297-1299).
  Subsection (1) makes the failure to comply the offence (lines 1262-1273).
- Reading A (taken): a NOT leaf, `the non-compliance has been punished as a contempt of court`, so the answer to "is it an offence under section 10(1)" is FALSE in that case.
  The decision has seven leaves.
- Reading B: no leaf, because subsection (4) bars a conviction and is not part of what the offence is; the answer in that case would be TRUE with the bar outside the decision.
  The decision would have six leaves.
- It is the same kind of choice as F-PHA-05: part of what the offence is, or a bar on conviction.
  `pha-s10-tests.l4` records reading A and says so in its comment (decided by Claude 2026-12-01, pending Meng's review).

### F-PHA-12: "that contravention" in section 12(2)(b) when the first limb is met under section 12(2A)(b) (touches no formula)

- The Act: section 12(2)(b) asks whether the respondent "is likely to continue that contravention or to commit another contravention of section 3, 4, 5, 6 or 7 in respect of the victim" (lines 1395-1397).
  Section 12(2A)(b) deems the first limb met where the court is satisfied that the respondent "has voluntarily caused hurt" to the victim (lines 1409-1412), which is not itself a contravention of sections 3 to 7.
- Reading A: "that contravention" refers to the contravention deemed under subsection (2A) for the purposes of paragraph (a), so the first likelihood can be met where the first limb rests on hurt alone.
- Reading B: where the first limb rests on hurt alone, "that contravention" has no referent, so only the likelihood of another contravention can be met.
- The decision takes neither reading in its shape: both likelihoods stay as the two leaves of one OR, each a supplied fact.
  The test for the hurt-only case supplies the likelihood of another contravention, so that its answer does not depend on the reading (decided by Claude 2026-12-01, pending Meng's review).

### F-PHA-13: Illustration (b) to section 5 and "related person" (inside the first input of `s5-1a`; touches no formula)

- The Act: section 5(1A) reaches identity information "of another person (called in this subsection the victim) or a related person of the victim" (lines 608-610), and the belief is caused in "the victim" (line 614).
  Illustration (b) to section 5 has X publish "A's home address" and says X is guilty if X intends the post "to cause Y to believe that violence will be used against A" (lines 663-667).
  It does not say that A is a related person of Y.
- Reading A (taken): A is a related person of Y for the purposes of the Illustration, because the Illustration gives guilt; the test supplies the first input as TRUE.
- Reading B: the Illustration does not fix who A is, so the first input would be TRUE only if A is a related person of Y, and the Illustration's answer would rest on a fact it does not give.
- The first input is a supplied fact, so the fork touches no formula (decided by Claude 2026-12-01, pending Meng's review).

### F-PHA-14: section 3 split into single facts, held in a record (the shape of `s3`)

- Why `s3` alone has this shape: it was asked for by Meng on 2026-12-04, with a box for each alternative the section lists and the facts held in a record; the other seven decisions keep one input for each limb.
- The Act: section 3(1) asks for intent "to cause harassment, alarm, distress or humiliation to another person", one of three kinds of conduct, "and as a result causing the target person or any other person (each called in this section the victim) harassment, alarm, distress or humiliation" (lines 425-440).
- Reading A (taken, decided by Claude 2026-12-04; ruled by Meng 2026-12-04 (card PHA14, option A)): any one of the harms intended together with any one of the harms caused is enough, whether or not they are the same harm.
  The seven-input form read it this way too, without showing it.
- Reading B: the harm caused must be a harm that was intended.
  The formula would pair each harm intended with the same harm caused, and six of the 44 assertions in `pha-s3-tests.l4` would change their answer (counted by script from the test file, 2026-12-04).
- The facts describe one act and one victim (decided by Claude 2026-12-04, pending Meng's review): where there are several acts or several victims, the decision is asked once for each.
  In paragraph (a) the five qualities and the two facts `words` and `behaviour` describe the same words or behaviour; in the closing words, who was affected and what harm describe the same victim.
- A quality that is TRUE under `communication` says that a communication with that quality was made; there is no separate fact "a communication was made".

## What the Act does not say, and where each case is folded (FALSE versus not covered)

Every folding choice in this section is decided by Claude 2026-12-01, pending Meng's review.
A plain yes or no decision cannot say "the Act does not say".
These are the cases the decisions do not answer by the text, and where each lands.

- **Section 17 (persons outside Singapore)** (from line 3535) sets when the court has jurisdiction for conduct or a victim outside Singapore.
  `s3` has no input for it.
  It answers the question of section 3(1) to (3) and says nothing on jurisdiction.
  Decided by Claude 2026-12-01, pending Meng's review.
- **Penalty and enhanced penalties** (section 3(2) after the words "shall be guilty of an offence", sections 8 to 8C) are not conditions of the offence and are not encoded.
- **Section 21(1)(a)** says a protection order under section 12(2) that provides anything under section 12(2B)(b), and an expedited protection order under section 13(1) that so provides, must not be made in respect of a class of persons prescribed under section 21(2) (lines 3894-3899).
  It reaches an order that contains that provision, not every protection order, and only for prescribed classes.
  `s12-2` has no input for it and is not made FALSE by it.
  The classes prescribed under section 21(2) were not checked; one order, S 751/2014, speaks of protection orders and expedited protection orders and was read only as one sentence in a search result (see the in-force statement).
- **The Schedule** (lines 3925-3937) is a list of offences; it is one input of `s12-2`, "the respondent has been convicted of that offence, or any offence specified in the Schedule, in respect of the victim".
- **Regulations under section 11A(3)** (a maximum for enhanced damages; the Limitation Act 1959) are not a condition of section 11A(1); no input.
  Whether such regulations exist: not checked beyond one search of a subsidiary-legislation corpus that found none.
- **The burden of the section 3(3) defence.** The Act says it is "a defence for the accused ... to prove" that the conduct was reasonable.
  The fact is `proved the conduct reasonable`; a case where the accused has not proved it is FALSE for that fact, which is the Act's own allocation.
- **Orders under section 12(2E), (2F) and (2G)** against third parties, internet intermediaries and administrators are not encoded (they follow from the section 12(2)(a) contravention but are separate powers).
- **Which version applies.** The decisions state the text of the deposit.
  They take no date as an input, and nothing in them selects an earlier text.
- **Section 7(8), the ministerial certificate.**
  The certificate is conclusive evidence that an act falls within section 7(7)(d).
  A case with such a certificate is folded into the input for paragraph (d), which is then TRUE.
  Decided by Claude 2026-12-01, pending Meng's review.
- **Section 7: conduct on neither one nor two or more occasions.**
  Section 7(10) gives one count, "on one occasion, if" (two cases) and "on 2 or more occasions in any other case"; the decision has two supplied facts for it, so an input set can make both TRUE or both FALSE, which the Act does not describe.
  Conduct on neither one occasion nor 2 or more is in neither paragraph of subsection (10), so the decision answers FALSE; three assertions in `pha-s7-tests.l4` say in their comments that the expected value follows from subsection (10) by exclusion, and that the facts are not a case the Act describes.
  An input set with "protracted" TRUE and "on one occasion" FALSE is of that kind (paragraph (a) of subsection (10) says "on one occasion, if").
  No assertion has both occasion inputs TRUE.
- **Section 4: one quality, perception and exception for each paragraph.**
  Paragraph (a) (words or behaviour) and paragraph (b) (a communication) each have their own supplied facts for the threatening, abusive or insulting quality and for the sexual or indecent quality, with "heard, seen or otherwise perceived by a person" inside each, and subsection (1A) has one supplied fact for the legitimate purpose of each (it says "as the case may be").
  A quality of one item and the perception of another item are not joined.
  One merge remains: the likelihood of harassment, alarm, distress or humiliation is one supplied fact about the person who perceived it, so a case where words and a communication are perceived by different persons, only one of whom is likely to be harmed, is folded into that one fact.
  The defence in section 4(3)(a) is stated by the Act for "the words or behaviour used, or the communication made" together, and is one supplied fact.
  The Explanation to section 4(1A) (art that a reasonable person would regard as art) is inside the input for each legitimate purpose.
  Decided by Claude 2026-12-01, pending Meng's review.
- **Section 10(4) as a NOT leaf.**
  The Act says a person "cannot be convicted" of the offence in respect of non-compliance already punished as a contempt of court; the decision answers FALSE to "is it an offence" in that case.
  Decided by Claude 2026-12-01, pending Meng's review.
- **Section 10: orders not named in subsection (1).**
  Subsection (1) names orders under section 12(2), 12(2E), 13(1) and 13(1B).
  An order under section 12(2F), 12(2G), 13(1C) or 13(1D) is not one of the four, so both order inputs are FALSE for it and the decision answers FALSE.
  Section 16D(4) (deposit lines 3301-3302, read 2026-12-01) says "Subject to section 10(3), disobedience or breach of an order made under this Part, if intentional, is a contempt of court"; the decision does not encode it.
  Subsection (3) says a person convicted under subsection (1) is not also punishable as a contempt; it is not a condition of the offence and is not a leaf.
- **Section 5(1A): the Illustrations.**
  Illustration (a) and Illustration (c) to section 5 say the accused is guilty and do not name the route or the accused's state of mind; the tests supply one route for each and say so.
  Illustration (b) publishes the home address of A while Y is the person who is made to believe; the Act does not say that A is a related person of Y (section 2(1), "related person"), and the test supplies the first input as TRUE (fork F-PHA-13).
  The defence in section 5(3)(a) is limited by its words to subsection (1)(b), so it is not drawn for subsection (1A).
- **Section 15A: publishing and its carve-out.**
  The first input says that the respondent made the statement available as section 2(1) describes publishing, whether or not only by providing a service, and the second input is the carve-out of subsection (4)(b); both may be TRUE together, and then the respondent has not published (`pha-s15a-tests.l4`).
  Decided by Claude 2026-12-01, pending Meng's review.
- **Section 15A: the standard of proof and the court's findings.**
  The Act says the court must be "satisfied on the balance of probabilities" of the publication and of the false statement of fact, and that it must be just and equitable to make the order.
  Each is a supplied yes or no input in the Act's words; the decision does not take a standard of proof.
- **Section 15A(2): knowledge.**
  The Act says an order may be made even if the respondent does not know or have reason to believe the statement is false, so the decision has no knowledge input.
- **Section 15A(3) and (5): what the order may require.**
  The contents of the order, and the meaning of a similar statement, are not conditions of the power and are not encoded.

## Imports and helpers: what was measured

The brief asked whether the picture tool draws a decision that calls a helper defined in a sibling module of the same folder (module B imports module A; `list` and `draw` on B).
Measured 2026-12-01 with the kit's `l4-ladder` (`--version` prints 0.2.1; the manifests it writes name the tool as `l4-ladder 0.0.1`) under its sandbox, with a two-file test in a scratch folder (A defines `section X is contravened`; B imports A and calls it):

- `list` on B printed "The file does not type-check, so nothing can be drawn" with `realpath: permission denied (Operation not permitted)`, so B was not drawn.
- The same message appeared for a module whose only `IMPORT` was `prelude`.
  Any `IMPORT` produced it; a module with no `IMPORT` listed and drew.
- `list` on A alone, and on a single module holding both rules, listed and drew.
  `l4 check` accepts B in the same folder, and the test modules here, which import their decision module, run under `l4 run`.
- A run without the sandbox (`--no-sandbox`) was not made.
  It is not known whether a folder outside `/Volumes` and `/Users` would draw.
  The sandbox profile in the kit's `lib/sandbox.mjs` denies reads under `/Volumes` and `/Users` except the work folder; whether that is the cause was not tested.
- A call to a helper draws as one box labelled `name OF input, input, ...` listing every input, so a helper with statute-length input names draws a box as wide as its arguments.

Where the Act itself calls another section, the decision takes a plain input named in the Act's words, and that input stands for the other section: in `s12-2`, "the respondent has contravened section 3, 4, 5, 6 or 7 in respect of the victim" stands for the formulas of sections 3 to 7, and in `s11A`, the first input stands for section 11 (the proceedings and the allegation).
None of the eight decisions calls a helper; a helper call would draw as one box labelled `name OF input, input, ...` (measured above).
So: the key modules import nothing (not even `prelude`; none is needed), each decision is self-contained in its module, and only the test modules import their decision.
The five decisions of the second batch follow the same rule, and `pha-s7.l4` nests its groups inside one formula instead of calling helpers.
The brief for the second batch says the kit's sandbox now allows `IMPORT`; that was not re-measured here, and no key module imports anything.
That the respondent "has contravened section 3, 4, 5, 6 or 7" is one plain supplied input in `s12-2`, and the section 11 proceedings are one plain supplied input in `s11A`.
`s3` is drawn flat, with no helper "section 3(1) is contravened", for the reason in the last bullet above; its formula is not repeated elsewhere.
Its `WHERE` block only names four parts of the record, so that a box reads as the whole path.

## What `check.sh` prints

The two blocks and the counts in this section are of the runs of 2026-12-04, after `s3` was split.

Run in this folder on 2026-12-04, after `s3` was split, with the installed dev `l4` (it prints `dev` for `--version`; sha256 730474515ef363f14524baab6b2715f85200e62cd8b3d46878409f6e8e7c51d3) as `L4`.
Exit status 0 on both runs.
The one failed assertion in the row is the declared one: `pha-s3-illustration-tests.l4` (fork F-PHA-01).
`check.sh` reads expected failures only from its own `expected_failed` function, and that function carries an entry for this module (the one line by which `check.sh` differs from the Broadcasting row's copy, `check.sh` line 121); `encoding.json` records the same expected failure under `expected_failed`.
Every other module has 0 errors, 0 failed and 0 refused, and every module has the same four counts on the main build as on the dev build.

`L4_MAIN_BUILD=98 ./check.sh`:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
pha-s10-tests.l4                               0        11       0        0         0 |      0        11       0        0  same
pha-s10.l4                                     0         0       0        0         0 |      0         0       0        0  same
pha-s11a-tests.l4                              0        11       0        0         0 |      0        11       0        0  same
pha-s11a.l4                                    0         0       0        0         0 |      0         0       0        0  same
pha-s12-2-tests.l4                             0        14       0        0         0 |      0        14       0        0  same
pha-s12-2.l4                                   0         0       0        0         0 |      0         0       0        0  same
pha-s15a-tests.l4                              0        14       0        0         0 |      0        14       0        0  same
pha-s15a.l4                                    0         0       0        0         0 |      0         0       0        0  same
pha-s3-illustration-tests.l4                   1         0       1        0         1 |      1         0       1        0  same
pha-s3-tests.l4                                0        44       0        0         0 |      0        44       0        0  same
pha-s3.l4                                      0         0       0        0         0 |      0         0       0        0  same
pha-s4-tests.l4                                0        25       0        0         0 |      0        25       0        0  same
pha-s4.l4                                      0         0       0        0         0 |      0         0       0        0  same
pha-s5-1a-tests.l4                             0        14       0        0         0 |      0        14       0        0  same
pha-s5-1a.l4                                   0         0       0        0         0 |      0         0       0        0  same
pha-s7-tests.l4                                0        23       0        0         0 |      0        23       0        0  same
pha-s7.l4                                      0         0       0        0         0 |      0         0       0        0  same
TOTAL (17 modules)                             1       156       1        0           |      1       156       1        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

`./check.sh` with no `L4_MAIN_BUILD` (the newest main build `fetch-main-l4.sh` returned; it was 1.6.113 on the run of 2026-12-04):

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.113 (main, 96cbcca, 2026-12-03)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
pha-s10-tests.l4                               0        11       0        0         0 |      0        11       0        0  same
pha-s10.l4                                     0         0       0        0         0 |      0         0       0        0  same
pha-s11a-tests.l4                              0        11       0        0         0 |      0        11       0        0  same
pha-s11a.l4                                    0         0       0        0         0 |      0         0       0        0  same
pha-s12-2-tests.l4                             0        14       0        0         0 |      0        14       0        0  same
pha-s12-2.l4                                   0         0       0        0         0 |      0         0       0        0  same
pha-s15a-tests.l4                              0        14       0        0         0 |      0        14       0        0  same
pha-s15a.l4                                    0         0       0        0         0 |      0         0       0        0  same
pha-s3-illustration-tests.l4                   1         0       1        0         1 |      1         0       1        0  same
pha-s3-tests.l4                                0        44       0        0         0 |      0        44       0        0  same
pha-s3.l4                                      0         0       0        0         0 |      0         0       0        0  same
pha-s4-tests.l4                                0        25       0        0         0 |      0        25       0        0  same
pha-s4.l4                                      0         0       0        0         0 |      0         0       0        0  same
pha-s5-1a-tests.l4                             0        14       0        0         0 |      0        14       0        0  same
pha-s5-1a.l4                                   0         0       0        0         0 |      0         0       0        0  same
pha-s7-tests.l4                                0        23       0        0         0 |      0        23       0        0  same
pha-s7.l4                                      0         0       0        0         0 |      0         0       0        0  same
TOTAL (17 modules)                             1       156       1        0           |      1       156       1        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Per module (errors, satisfied, failed, refused), the same on the dev build, main build 98 and main build 113: `pha-s3-tests.l4` 0, 44, 0, 0; `pha-s3-illustration-tests.l4` 1, 0, 1, 0; `pha-s12-2-tests.l4` 0, 14, 0, 0; `pha-s11a-tests.l4` 0, 11, 0, 0; `pha-s7-tests.l4` 0, 23, 0, 0; `pha-s4-tests.l4` 0, 25, 0, 0; `pha-s10-tests.l4` 0, 11, 0, 0; `pha-s5-1a-tests.l4` 0, 14, 0, 0; `pha-s15a-tests.l4` 0, 14, 0, 0; the eight decision modules 0, 0, 0, 0 (they hold no assertions).
That is 156 assertions satisfied and 1 failed in all (157 assertions; the count before the review was 108 and 1, and the section 3 tests grew from 19 to 44 on 2026-12-04).
The 156 are not 156 distinct cases: by the input values and the expected answer (counted by script from the test files), `pha-s3-tests.l4` has 44 assertions on 38 distinct rows, `pha-s12-2-tests.l4` 14 on 10, `pha-s11a-tests.l4` 11 on 9, `pha-s7-tests.l4` 23 on 16, `pha-s4-tests.l4` 25 on 16, `pha-s10-tests.l4` 11 on 8, `pha-s5-1a-tests.l4` 14 on 9 and `pha-s15a-tests.l4` 14 on 10; a repeated row carries a different quotation or comment (an Illustration, the words of a subsection, or a scenario card), except that in `pha-s3-tests.l4` the cases `facts 31`, `facts 37` and `facts 42` repeat the row and the quotation of `facts 4`, `facts 5` and `facts 7`.
The two section 12(9) tests exercise only the first leaf of `s12-2`, which carries the rule of subsection (9) in its label.
`check.sh` does not see a different `#TRACE` outcome; these modules have no `#TRACE`.

Of the 23 assertions added after the review, 18 come from scenario cards (each quotes the Act's words above it), and five do not: three variants of section 4 cases (a second perceiving person; the exception on the words and on the communication, one at a time), the publication leaf of `s5-1A` flipped alone, and the case in `s15A` where the publication input and the carve-out are both TRUE; the card that puts Illustration (b) to section 3 to a reader has the Illustration's facts, which are the one declared assertion in `pha-s3-illustration-tests.l4`, so no second assertion was added for it.
A blind reader answered 51 scenario cards from the Act's words alone: all 51 answers agreed with the decisions (review of 2026-12-01; the cards are not part of this folder).
The cards for section 3 were answered against its seven-input form and were not run again against the split form.
Two of the agreements do not isolate the leaf the card was written for: the card for fork F-PHA-08 (the reader's reason is an inference from the Act's silence on what follows once the presumption is rebutted, and it leans partly on "without reasonable excuse"), and a section 7 card that sets "on one occasion" for conduct over eleven nights (the reader's reason is either the protracted limb or the 2-or-more-occasions limb).
Neither agreement is independent support for the reading the decision takes.

A mutation check, run on copies in a scratch folder on 2026-12-01 after the review changes, with the dev `l4`: for each of the five decisions of the second batch, a copy with every `NOT` dropped from the formula, and a copy with the first `OR` of the formula turned into `AND`, each made its test module fail at least once (distinct failing assertions per mutant: `s7` 13 and 3, `s4` 15 and 8, `s10-1` 8 and 3, `s5-1A` 11 and 4, `s15A` 5 and 4).
The mutants were not kept.

`srcrefs.py` (2026-12-04, after `s3` was split):

```
python3 -I srcrefs.py check --refs ../../registers/source-bundle/PHA2014.txt pha-*.l4
srcrefs check: 919 src: lines, 165 runs, 55 locators, 0 problems
python3 -I srcrefs.py check --strict ../../registers/source-bundle/PHA2014.txt pha-*.l4
srcrefs check: 919 src: lines, 165 runs, 55 locators, 0 problems
```

## Pictures

This section records the first drawings of 2026-12-01.
The pictures in the page are drawn by a later renderer, which wraps long labels; their sizes are in the section "Page" below.

The eight decisions are named as plain questions in sentence case, in the wording of the key-provision list, because the page prints a decision's name as its card heading: `Is the conduct an offence under section 3?`, `May the court make a protection order against the respondent under section 12(2)?` and `May the court award enhanced damages under section 11A?`.
`l4-ladder list` and `draw` accepted the question mark (measured 2026-12-01).
Each `@desc` is one sentence whose subject is the same words as the decision's name, and the tests call the decisions by those names.

`l4-ladder list` printed exactly one decision for each decision module, and `draw` wrote the pictures (light and dark SVG, a small page, a manifest) with the dev `jl4-lsp`.
Sizes as drawn: `s3` 3521 x 311 px; `s12-2` 4496 x 311 px; `s11A` 6038 x 204 px.
The tool as it then was drew one row and did not wrap a label, so the width followed the length of the Act's words in the labels; the labels were trimmed only of words that are not part of a condition.
The text of every box was extracted from the light and the dark SVG of each picture (the two are identical) and compared with the decision's inputs: `s3` has seven boxes and a NOT mark, `s12-2` seven boxes, `s11A` six boxes and a NOT mark.
The right-hand parts of each picture were also looked at as images (`s3` and `s12-2` from 1500 px, `s11A` from 4040 px); the left-hand parts were checked by their extracted text only.
`s3` and `s12-2` draw the ORs as stacked fans, and the NOT leaf of `s3` and `s11A` draws as a box marked NOT before a small circle.

The five decisions of the second batch were drawn on 2026-12-01 with the kit's `l4-ladder` `list` and `draw` and the dev `jl4-lsp`; `list` printed exactly one decision for each decision module.
Sizes as first drawn: `s7` 5792 x 432 px; `s4` 5893 x 301 px; `s10-1` 2437 x 432 px; `s5-1A` 3326 x 376 px; `s15A` 6214 x 245 px.
After the review changes `s4` and `s15A` were redrawn by the page build; their sizes are in the next paragraph.
The text of every box was extracted from the light SVG of each picture and compared with the decision's inputs: `s7` has twelve boxes and a NOT mark, `s4` (as first drawn, before the review changes) nine boxes and two NOT marks, `s10-1` seven boxes and a NOT mark, `s5-1A` six boxes and a NOT mark, `s15A` eight boxes and two NOT marks.
`s7` (after its last change) and `s5-1A` were also looked at as images, scaled down to 2,400 px wide; the other three, and `s7` before its last change, were checked by their extracted text only.
`s7` draws "on one occasion" followed by a fan of "protracted" and "previous conviction", with "on 2 or more occasions" as the other branch beside them, then the acts and the harm in series, a fan of the two fault limbs, and the four defences in a box marked NOT.
`s5-1A` draws the two nested ORs of the Act as one fan of four boxes.
The first drawings were made in the encoder's scratch folder with the dev `jl4-lsp`, and are not part of this folder.
The page build in `ladder/` draws all eight again with the `jl4-lsp` its recipe pins and writes the pictures into `page/` (section "Page" below).
Sizes in the manifest of the build of 2026-12-01, before the labels were wrapped (`leaf_wrap`, 2026-12-02): `s3` 3521 x 311 px; `s4` 4984 x 424 px; `s5-1A` 3326 x 376 px; `s7` 5792 x 432 px; `s10-1` 2437 x 432 px; `s11A` 6038 x 204 px; `s12-2` 4496 x 311 px; `s15A` 6888 x 245 px.
Since 2026-12-04 `s3` is drawn from the split form, twenty-five boxes and a NOT mark (the sizes above for `s3` are of the seven-input form).
Sizes in the built page's manifest (`page/poha.manifest.json`, 2026-12-04): `s3` 3141 x 960 px; `s4` 2177 x 581 px; `s5-1A` 1601 x 533 px; `s7` 2624 x 589 px; `s10-1` 1340 x 550 px; `s11A` 2542 x 243 px; `s12-2` 1916 x 428 px; `s15A` 3063 x 284 px.
`s4` was split into one group for words or behaviour and one for a communication (finding 3 of the review): read from the page's outline, it has nine boxes and three NOT marks, and one fan of four branches (two for words or behaviour, two for a communication) before the box for the likelihood of harm.

## Page

`page/poha.html` is built by `ladder/build.sh` from `ladder/decisions.json` (the captions, the provision lines, the intro and the quotation line numbers), the eight decision modules, `pha-s3-illustration-tests.l4` (the module of finding F1) and `findings.json`.
The recipe (`ladder/recipe.pinned.json`) pins `l4` and `jl4-lsp` to the prerelease `unstable-20261126-1be4053`, which is not the target compiler of the encoding below: the tests and `check.sh` target `main`, and the pictures are drawn by the pinned prerelease build.
The build of 2026-12-05 wrote 52 receipts (`page/poha.receipts.json`) and none refused: 8 decisions drawn, 35 quotations on the page equal to the deposited text, `l4 check` clean on every encoding file, the one failing assertion declared in `findings.json`, and the quoted spans in captions found in the source.
Two receipts passed by skipping (the kit's file hashes, because the kit was run from the unpacked zip without being installed, which the receipt words as a source checkout; the do-not-name list, because the recipe says skip).
The build checks what the page contains and not what it looks like; the browser check was run on the page as built on 2026-12-05 at 390 and 1280 pixels, and every value of its verdict was true both times (the page's manifest records the last run).
`ladder/recipe.md` records the steps and the versions pinned.

## Target compiler

The target is `main`, build 98 or later, because the brief names it and `dialects.md` makes `main` the default.
`fetch-main-l4.sh` can fall back to a cached build without saying so (`dialects.md`); 1.6.113 is the build it printed on 2026-12-04.
`l4 --version` on the dev build prints `dev`; the two main builds run on 2026-12-04 are `1.6.98 (main, 7689b0d, 2026-10-19)` and `1.6.113 (main, 96cbcca, 2026-12-03)`.
The decision modules other than `pha-s3.l4` use only `GIVEN`, `GIVETH A BOOLEAN`, `DECIDE ...
IF`, `AND`, `OR`, `NOT`, `@ref` and `@desc`; the test modules add `IMPORT`, `WITH` and `#ASSERT`.
`pha-s3.l4` also uses `DECLARE ... HAS`, `'s`, `WHERE` with `MEANS`, quoted strings, `..` and `...`, and its test modules add `MEANS`.
Every `NOT` is either last in its chain or bracketed (`(NOT leaf)` in `pha-s15a.l4`), so `main` and `unstable` read it the same (`dialects.md`, the row on `NOT a AND b`).
A first draft of `pha-s7.l4` printed three `lint/and-or-same-indentation` warnings from `l4 check`, which `check.sh` does not count.
Moving the `OR` lines of the `NOT` group sideways by one column removed them; trying that group's operator column from 9 to 23, only column 13 (counting from 0) warned.
The five modules of the second batch print no lint warning and no error from `l4 check` with the dev `l4`.

## In-force statement

The deposit is the informal consolidation "version in force from 17/8/2026" of the 2020 Revised Edition (line 16).
Its cover says it "incorporates all amendments up to and including 1 December 2021 and comes into operation on 31 December 2021" (lines 7-8).
It carries amendments made by Act 23 of 2025 and Act 21 of 2025 over that edition.
The deposit marks the Act 23 of 2025 amendments "[Act 23 of 2025 wef 29/06/2026]" on 58 lines, and 59 lines contain "Act 23 of 2025" (the extra line is the entry in the Legislative History, line 4070).
It marks the Act 21 of 2025 amendments "[Act 21 of 2025 wef 17/08/2026]" on 2 lines, both in section 6(1A) (lines 714 and 729).
Re-checked on 2026-12-01 by `grep -c` on the deposit: those counts, and 0 lines containing "not yet", "yet to", "not in force", "not in operation", "future version" or "will come into".
So the deposit has no marker or sentence saying that a provision is not yet in operation.
That rests on the deposit alone.

Checked in the earlier read of the Act (2026-12-01):

- The retrieval record says the text was retrieved on 2026-10-01, "Current version as at 01 Oct 2026".
- The lawplain copy of the Act is older than the deposit and carries none of the 2025 amendments (49 sections; its latest `wef` date is 15/10/2024; no section 11A).
  It differs from the deposit in the 26 sections that carry a 2025 marker and agrees with the other 28 of the 54 sections, so it neither confirms nor contradicts the 2026 amendments.
- Section 1 of Act 23 of 2025 (lawplain copy) says it comes into operation on a date the Minister appoints by notification in the Gazette, and a notification may name different dates for different provisions of its Schedule.
  The deposit gives 29 June 2026 for section 109.
  Lines of the provisions encoded here that carry the marker: section 3 (lines 442 and 494), section 12 (lines 1437, 1481, 1530, 1543, 1581 and 1611), section 11A (line 1371), section 7 (lines 818, 825, 833, 865, 870, 918, 928 and 964), section 4 (lines 510, 526 and 578) and section 15A (lines 2299 and 2330).
  Sections 5 (lines 580-684) and 10 (lines 1260-1309) carry no marker.
  The section 7, 4, 5, 10 and 15A lines were re-checked on 2026-12-01 by an `awk` over those line ranges of the deposit for "Act 21 of 2025" and "Act 23 of 2025".
  Section 21 (lines 3892-3920), which `s15A` rests on, carries one marker, on line 3910, after paragraphs (ba) and (bb) and before paragraph (c); paragraph (c), the one `s15A` uses, has none (read from the lines quoted by `srcrefs.py quote`, 2026-12-01).

Plainly not checked:

- The Gazette notifications that commenced Act 23 of 2025 and Act 21 of 2025, and whether every item of the Schedule to Act 23 of 2025 commenced on 29 June 2026.
- Whether any amendment took effect between the retrieval date (2026-10-01) and 2026-12-01.
- The regulations and orders made under the Act (for example the classes under sections 6(6) and 21(2), prescribed respondents, regulations under section 11A(3)).
- Singapore Statutes Online itself.

## Open questions

1. Fork F-PHA-01: does the reason given by the Act's Illustration (b) (no reason to believe the letter would be seen by Y) add a condition to section 3(1) (reading B), or is it an example the formula need not reproduce (reading A)?
   The answer depends in part on what it is to "make" a communication in section 3(1)(b).
   Until that is ruled, `pha-s3-illustration-tests.l4` carries one declared expected failure, and `check.sh` carries the matching entry, so it exits 0.
2. Fork F-PHA-02: do the Part 2 defences answer an application under section 12, or a claim under section 11?
   Fork F-PHA-05 is the same question for the defences in section 7(7); under reading A of both the defences answer an application under section 12 for section 7 and not for sections 3 to 6.
   It decides the contents of any later "section N is contravened" decision.
3. Fork F-PHA-03 and F-PHA-04: the finding of contravention in section 11A, and the victim's application in section 12(2).
4. Forks F-PHA-06 to F-PHA-14: the listed acts in section 7(3) (twelve or nineteen leaves), the reach of the exception in section 4(1A), the presumption of knowledge in section 10(1A), the section 21(1)(c) leaf in `s15A`, section 6 and "has contravened", section 10(4) as a leaf, "that contravention" in section 12(2)(b), "related person" in Illustration (b) to section 5, whether the facts of section 3 are read for one act and one victim at a time, and whether the harm caused under section 3 must be one that was intended (the reading taken was ruled by Meng 2026-12-04 (card PHA14, option A); no lawyer has answered it).
5. Whether the picture tool can draw a decision that calls a helper in another module, outside its sandbox.
   The brief for the second batch says the sandbox now allows `IMPORT`; that was not re-measured, and no key module imports anything.
6. The pictures in the built page are 1,340 to 3,141 px wide; labels wrap at 280 px, onto at most 3 lines (`leaf_wrap`).
   Whether to shorten labels at the cost of the Act's words is a choice not taken here.
   The `s15A` leaf for "statement of fact" was shortened to those three words, with the meaning in section 2(2)(a) kept in a comment, and its leaves for "false" and "misleading" carry "wholly or in part" without the second qualifier ("whether on its own or in the context in which it appears"), which a comment records.
7. No lawyer has read the expected values, which are the encoder's, from the Act's words.
   A blind reader's answers to 51 scenario cards agreed with the decisions (see "What `check.sh` prints"), and the two weaker agreements are named there.
8. Which prescribed classes exist under section 21(2), and whether any regulation limits enhanced damages under section 11A(3).
9. Whether a ministerial certificate under section 7(8) is better drawn as a leaf of its own; it is folded into the input for section 7(7)(d).

## Whole-Act coverage

The table has one row for each of the 54 numbered sections and the Schedule, in the Act's order, from a whole-Act table made on 2026-12-01 by reading the deposit.
Eight rows are encoded now: sections 3, 4, 7, 10 and 15A as to the key provision named, and sections 5 (subsection (1A) only), 11A and 12 in part.
Four rows read `deferred: key provision considered, not in the first eight` (sections 6, 8A, 15E and 16D), and the row for section 5 is encoded in part with its subsection (1) deferred in the same words.
Together they hold the six deferred key provisions: `s5-1`, `s6-1`, `s6-1A`, `s8A`, `s15E` and `s16D-2`.
The rest keep their earlier disposition, `deferred` or `inert`.
Word counts are as that table gave them.

| ref | part | heading | deposit line | words | status | reason or coverage |
|---|---|---|---|---|---|---|
| s 1 | Pt 1: Preliminary | Short title | 145 | 10 | inert | short title |
| s 2 | Pt 1: Preliminary | Interpretation | 148 | 1066 | inert | definitions; encoded in part: section 2(2)(b) as the two leaves for false and misleading, and the meaning of publish as an input, in `s15A`; the other definitions are inside the supplied inputs that use them |
| s 3 | Pt 2: Offences | Intentionally causing harassment, alarm, distress or humiliation | 422 | 500 | encoded | key provision `s3`, subsections (1), (2) and (3); the penalty in (2) and the enhanced penalties are not encoded |
| s 4 | Pt 2: Offences | Harassment, alarm, distress or humiliation | 496 | 452 | encoded | key provision `s4`, subsections (1), (1A), (2) and (3); the penalty in (2) and the enhanced penalties are not encoded |
| s 5 | Pt 2: Offences | Fear, provocation or facilitation of violence | 580 | 604 | encoded in part | key provision `s5-1A`, subsections (1A), (2) and (3)(b); subsection (1) (key `s5-1`, threatening, abusive or insulting words or communication with intent or likelihood of unlawful violence) is deferred: key provision considered, not in the first eight |
| s 6 | Pt 2: Offences | Offences in relation to public servant or public service worker | 685 | 574 | deferred: key provision considered, not in the first eight | two keys, `s6-1` (subsection (1), words or communication towards a public servant or public service worker in relation to their duty) and `s6-1A` (subsection (1A), publishing their identity information); knowledge condition in (2), defences in (4) |
| s 7 | Pt 2: Offences | Unlawful stalking | 801 | 1136 | encoded | key provision `s7`, subsections (1), (2), (4), (6), (7), (8) and (10); the penalty in (6), the factors in (5) and the examples in (3) are not drawn as conditions |
| s 8 | Pt 2: Offences | Enhanced penalty for subsequent offence | 1034 | 278 | deferred | higher maximum fines and imprisonment on a subsequent conviction: a recidivism trigger followed by a table of five penalties, and section 10 repeat offences |
| s 8A | Pt 2: Offences | Enhanced penalty for offence against vulnerable person | 1084 | 313 | deferred: key provision considered, not in the first eight | key `s8A`: up to double the usual maximum punishment where the victim is a vulnerable person; knowledge condition and a victim-capability exception |
| s 8B | Pt 2: Offences | Enhanced penalty for offence against victim in intimate relationship with offender | 1152 | 422 | deferred | up to double the usual maximum punishment where the victim is or was in an intimate relationship with the offender; same shape as section 8A with a non-exhaustive list of factors |
| s 8C | Pt 2: Offences | Application of sections 8A and 8B | 1238 | 49 | deferred | where sections 8A and 8B both apply the punishment is enhanced under one only; a rule about two other rules, no test of its own |
| s 9 | Pt 2: Offences | Community order | 1251 | 50 | deferred | power of the court to make a community order on conviction; a power with no conditions |
| s 10 | Pt 2: Offences | Contravention of certain orders | 1260 | 202 | encoded | key provision `s10-1`, subsections (1), (1A) and (4); subsection (3) is read and is not a condition; the penalty in (1) is not encoded |
| s 11 | Pt 3 Div 1: Actions and orders relating to contraventions of Part 2 | Action for statutory tort | 1310 | 93 | deferred | statutory tort: the victim's civil claim for damages for a contravention of section 3, 4, 5 or 7; a list of four sections and a call to those sections, so thin as a drawing; it is one plain input of key 11A |
| s 11A | Pt 3 Div 1: Actions and orders relating to contraventions of Part 2 | Enhanced damages for statutory tort under section 11 | 1330 | 266 | encoded in part | key provision `s11A`, subsection (1); subsections (2) and (3) deferred |
| s 12 | Pt 3 Div 1: Actions and orders relating to contraventions of Part 2 | Protection order | 1378 | 1149 | encoded in part | key provision `s12-2`, subsections (1), (2), (2A) and (9); the rest of section 12 deferred |
| s 13 | Pt 3 Div 1: Actions and orders relating to contraventions of Part 2 | Expedited protection order | 1613 | 954 | deferred | expedited protection order: sibling of key 12(2) at the prima facie standard, adding imminence and substantial adverse effect; subsections (1B) to (1D) are third-party, intermediary and administrator versions |
| s 13A | Pt 3 Div 1: Actions and orders relating to contraventions of Part 2 | Referral for investigation by police when expedited protection order made | 1834 | 249 | deferred | court duty to consider and, if warranted, refer a matter to a police officer after an expedited order; court procedure |
| s 13B | Pt 3 Div 1: Actions and orders relating to contraventions of Part 2 | Mandatory treatment order where protection order made | 1892 | 1175 | deferred | mandatory treatment order: a long chain of court steps and medical-report certifications with no alternative or exception; procedural and clinical detail |
| s 14 | Pt 3 Div 1: Actions and orders relating to contraventions of Part 2 | No civil action for common law tort of harassment | 2164 | 52 | deferred | abolition of the common-law tort of harassment, with a saving for conduct before 15 November 2014; one condition |
| s 15 | Pt 3 Div 2: Orders relating to false statements | General provisions applicable to orders under sections 15A to 15E | 2177 | 293 | deferred | general provisions on how Division 2 orders take effect, who may vary them and their reach outside Singapore; no test of its own |
| s 15A | Pt 3 Div 2: Orders relating to false statements | Stop publication order | 2268 | 249 | encoded | key provision `s15A`, subsections (1), (2) and (4)(b), with section 2(1) and (2) and section 21(1)(c); the contents of the order in (3) and (5) are not encoded |
| s 15B | Pt 3 Div 2: Orders relating to false statements | Correction order | 2332 | 375 | deferred | correction order: same test as section 15A with a correction notice as the remedy; sibling of key 15A |
| s 15C | Pt 3 Div 2: Orders relating to false statements | Disabling order | 2419 | 206 | deferred | disabling order against an internet intermediary: section 15A test with an intermediary-service condition; sibling of key 15A |
| s 15CA | Pt 3 Div 2: Orders relating to false statements | Stop publication (administrator) order | 2470 | 190 | deferred | stop publication (administrator) order against an administrator of an online location; sibling of key 15A |
| s 15CB | Pt 3 Div 2: Orders relating to false statements | Correction (administrator) order | 2509 | 269 | deferred | correction (administrator) order against an administrator of an online location; sibling of key 15A |
| s 15D | Pt 3 Div 2: Orders relating to false statements | Targeted correction order | 2563 | 317 | deferred | targeted correction order against an internet intermediary; sibling of key 15A |
| s 15E | Pt 3 Div 2: Orders relating to false statements | General correction order | 2631 | 445 | deferred: key provision considered, not in the first eight | key `s15E`: general correction order: false statement of fact, serious harm to reputation, prescribed respondent |
| s 16 | Pt 3 Div 2: Orders relating to false statements | General provisions applicable to interim orders | 2720 | 389 | deferred | general provisions on interim orders (who may apply, when they take effect, no appeal); no test of its own |
| s 16A | Pt 3 Div 2: Orders relating to false statements | Interim stop publication order | 2821 | 121 | deferred | interim stop publication order: prima facie evidence, harm and expedited basis; sibling of key 15A |
| s 16AA | Pt 3 Div 2: Orders relating to false statements | Interim disabling order | 2849 | 140 | deferred | interim disabling order against an internet intermediary; sibling of key 15A |
| s 16AB | Pt 3 Div 2: Orders relating to false statements | Interim stop publication (administrator) order | 2885 | 146 | deferred | interim stop publication (administrator) order; sibling of key 15A |
| s 16B | Pt 3 Div 2: Orders relating to false statements | Interim notification order | 2920 | 282 | deferred | interim notification order pending a correction or stop publication application; sibling of key 15A |
| s 16BA | Pt 3 Div 2: Orders relating to false statements | Targeted interim notification order | 2988 | 290 | deferred | targeted interim notification order against an internet intermediary; sibling of key 15A |
| s 16BAA | Pt 3 Div 2: Orders relating to false statements | Interim notification (administrator) order | 3055 | 242 | deferred | interim notification (administrator) order; sibling of key 15A |
| s 16BB | Pt 3 Div 2: Orders relating to false statements | Publication of notices | 3106 | 375 | deferred | when a notice is easily perceived: four limbs with "or" only before the last, so a drawing would have to choose between all and any (see KEY-PROVISIONS.md) |
| s 16C | Pt 3 Div 3: General | Person who may appeal | 3182 | 176 | deferred | persons who may appeal, listed by kind of order; a list with no logic |
| s 16CA | Pt 3 Div 3: General | Costs | 3231 | 103 | deferred | who may be ordered to pay the costs of complying with a general correction order; a list of three payers |
| s 16CB | Pt 3 Div 3: General | Service of orders | 3255 | 36 | deferred | service of orders by means prescribed in Rules of Court; a cross-reference |
| s 16D | Pt 3 Div 3: General | Compliance with orders | 3263 | 187 | deferred: key provision considered, not in the first eight | key `s16D-2`: no liability for acts done in good faith to comply with an order, except for respondents of protection orders (subsections (2) and (3)); duty to comply and contempt in subsections (1) and (4) |
| s 16E | Pt 3A: Protection from Harassment Court | Protection from Harassment Court | 3310 | 61 | deferred | designation by the Presiding Judge of the State Courts of District Courts and District Judges as Protection from Harassment Courts; court administration, no test about conduct or relief |
| s 16F | Pt 3A: Protection from Harassment Court | Jurisdiction, powers and duties of Registrar | 3328 | 26 | deferred | the Registrar has the jurisdiction, powers and duties that Rules of Court prescribe; a delegation, no test in the Act |
| s 16G | Pt 3A: Protection from Harassment Court | Jurisdiction of Protection from Harassment Court | 3336 | 18 | deferred | the Protection from Harassment Court has all the civil and criminal jurisdiction of a District Court; a statement of status, not a test |
| s 16H | Pt 3A: Protection from Harassment Court | Application of other written laws to Protection from Harassment Court | 3343 | 94 | deferred | applies the State Courts Act 1970 and references to District Courts and Judges in other laws to the Protection from Harassment Court; court administration |
| s 16I | Pt 3A: Protection from Harassment Court | Commencement of Part 3 proceedings | 3367 | 304 | deferred | which court Part 3 proceedings begin in, with permission rules for other courts; court-selection procedure |
| s 16J | Pt 3A: Protection from Harassment Court | Transfer of Part 3 proceedings | 3440 | 439 | deferred | transfer of Part 3 proceedings between courts; procedural |
| s 17 | Pt 4: General | Application to person outside Singapore | 3533 | 1025 | deferred | jurisdiction over offences and orders where the accused or the victim is outside Singapore: separate cases for each section (see KEY-PROVISIONS.md) |
| s 18 | Pt 4: General | Power of arrest | 3707 | 85 | deferred | police power to arrest without warrant: one condition for each of two limbs |
| s 18A | Pt 4: General | Amendment of Schedule | 3729 | 12 | deferred | power of the Minister to amend the Schedule by order |
| s 19 | Pt 4: General | Rules of Court | 3736 | 594 | deferred | power to make Rules of Court on procedure, costs and the Protection from Harassment Court |
| s 19A | Pt 4: General | Family Justice Rules | 3844 | 95 | deferred | power to make Family Justice Rules |
| s 20 | Pt 4: General | Regulations | 3860 | 66 | deferred | power to make regulations, including for treatment under a mandatory treatment order |
| s 20A | Pt 4: General | Presentation to Parliament | 3877 | 43 | deferred | presentation of orders, rules and regulations to Parliament; administrative |
| s 21 | Pt 4: General | Exemptions | 3892 | 160 | deferred | orders that must not be made against prescribed classes of persons; the classes are whatever the Minister's order under subsection (2) says (see KEY-PROVISIONS.md); paragraph (1)(c) (any order under Division 2 of Part 3) is one supplied leaf of key `s15A` (fork F-PHA-09) |
| The Schedule | Schedule | Specified offences | 3925 | 41 | deferred | list of specified offences (Penal Code sections and one Private Security Industry Act offence) used by sections 12(2A) and 13(1A); a list with no logic |

## Files

- Decisions: `pha-s3.l4`, `pha-s12-2.l4`, `pha-s11a.l4`, `pha-s7.l4`, `pha-s4.l4`, `pha-s10.l4`, `pha-s5-1a.l4`, `pha-s15a.l4`.
- Tests: `pha-s3-tests.l4`, `pha-s3-illustration-tests.l4`, `pha-s12-2-tests.l4`, `pha-s11a-tests.l4`, `pha-s7-tests.l4`, `pha-s4-tests.l4`, `pha-s10-tests.l4`, `pha-s5-1a-tests.l4`, `pha-s15a-tests.l4`.
- Scripts and metadata: `check.sh`, `fetch-main-l4.sh`, `srcrefs.py`, `encoding.json`, `findings.json`, `SOURCE-LICENSE.md`.
- The picture build (`ladder/`) and the page (`page/`): after the review changes `ladder/decisions.json` was edited and `ladder/build.sh` was run again; no other file in `ladder/` or `page/` was edited by hand.
