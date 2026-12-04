# Protection from Online Falsehoods and Manipulation Act 2019: eight key provisions as yes or no decisions (`ladders-sonnet-5.5`)

Status: draft, not read by a lawyer.
It describes what the Act says and takes no view on whether the Act is good policy.
Every reading choice below is marked "decided by Claude 2026-12-01, pending Meng's review".

The row was written in two runs on 2026-12-01 and revised in a third pass the same day.
The first run encoded sections 10, 15 and 38 (forks F-POFMA-01 to F-POFMA-07).
The second run added sections 7, 9, 17(4) and (5), 32 and 40 (forks F-POFMA-08 to F-POFMA-16); the three first-run modules and their tests were not changed (`shasum` of the six files before and after is identical).
A third pass on 2026-12-01 answered a written review of the row.
It changed the questions of `s7`, `s9` and `s17` (the decision names), added 40 assertions (78 to 118) and forks F-POFMA-17 to F-POFMA-21, rewrote fork F-POFMA-13, and changed comments in the modules and tests, the captions and quotation ranges of the page, and this file.
It changed no `IF` formula and no assertion that was there before.

Findings: none.
No `findings.json` is written: none of the eight provisions carries an Illustration or worked example that disagrees with its words, and no assertion fails.
The deposit prints Examples under four definitions in section 2 (headings at lines 232, 274, 338 and 349), and the words "Illustration" and "Example" inside section 24 (lines 1371, 1381 and 1406; lines 1356 to 1422), which is not encoded.
Inside the encoded provisions the only Examples are the two after section 32(12)(b) (lines 1873 to 1880).
They say what the Minister may treat as communicated on an online location, which goes to what the first supplied count of `s32` includes; they add no condition, are not tested, and do not disagree with section 32(1).
Section 32(12)(c) (lines 1882 to 1885) follows the Examples and is an operative paragraph, not an Example: where the statements mentioned in subsection (1) are duplicated on another online location, each mirrored location is to be regarded as part of the original online location (fork F-POFMA-17); one assertion of `s32` takes it.
The Examples under the definitions in section 2 sit on terms that are inside supplied facts (for example "computing resource service" and "internet intermediary service" in the exception facts of sections 7(4) and 9(4)); none of them is a test of a decision.

## Seat

The repository's `CLAUDE.md` rules (2026-10-18) that every encoding is written from the seat of the individual to whom the law is applied, and gives officials no seat.
This row draws key provisions for illustration as ladder diagrams, and 4 of its 8 drawn decisions (`s10`, `s17`, `s32`, `s40`) are put from the side of the court, a Minister, the Authority, the Commissioner, a Tribunal or an officer, which the seat rule gives no seat.
The other decisions are put from the side of the person the Act applies to.
No seat layer is written for the official-side decisions.
That departs from the ruling for those decisions: decided by Claude 2026-12-01, pending Meng's review.

## What this folder holds

- Eight decisions, each a rule that answers TRUE or FALSE and is meant to be drawn as a ladder diagram: `pofma-s7.l4`, `pofma-s9.l4`, `pofma-s10.l4`, `pofma-s15.l4`, `pofma-s17.l4`, `pofma-s32.l4`, `pofma-s38.l4` and `pofma-s40.l4`.
- Tests for each, written from the Act's own words: `pofma-s7-tests.l4` (23 assertions), `pofma-s9-tests.l4` (18), `pofma-s10-tests.l4` (12), `pofma-s15-tests.l4` (11), `pofma-s17-tests.l4` (9), `pofma-s32-tests.l4` (15), `pofma-s38-tests.l4` (15) and `pofma-s40-tests.l4` (15): 118 assertions.
- `check.sh`, `fetch-main-l4.sh` and `srcrefs.py`, copied byte for byte from the Broadcasting Act row (`../../../broadcasting-act-1994/encodings/legalese-sonnet-5.5/`); `cmp` printed no difference on 2026-12-01.
- `encoding.json` and `SOURCE-LICENSE.md`.
- `ladder/` and `page/`, the picture build.
  `ladder/decisions.json` holds the captions, provision lines and quotation ranges of the page and is written by hand (a model step); `ladder/build.sh` and `ladder/make-recipe.py` are scripts, and `build.sh` writes the logs `ladder/list-output.txt` and `ladder/build-output.txt` (not committed), `ladder/recipe.pinned.json`, a scratch folder `ladder/stage/` (which `ladder/.gitignore` leaves out) and the finished page `page/pofma.html` with its manifest and receipts.
  `ladder/recipe.md` records the steps.
- The naive row beside this one (`../naive-2026-10/`) was not edited, and no module was copied from it.
  Read: its `NOTES.md` lines 1 to 60; `pofma-falsehoods.l4` lines 180 to 215 (section 10 and section 15) and lines 255 to 290 (section 32(1), section 38 and the start of section 57).
  Not read: the rest of those files, its other module and its `encoding.json`.
  The second run read, in `pofma-falsehoods.l4`, lines 70 to 125 (sections 7, 8 and 9) and lines 218 to 275 (sections 17 and 32 and the start of section 38), and the header comment of that file.

The deposited text is `../../registers/source-bundle/POFMA2019.txt`, the 2020 Revised Edition as rendered from Singapore Statutes Online (retrieved 2026-10-01; its metadata says "Current version as at 01 Oct 2026").
Every quotation in the `.l4` files is a line of that file, copied by `srcrefs.py quote` with its line number, and re-checked by `srcrefs.py check`.
The quotations in this file are copied the same way (fenced blocks, left column the line number), or are phrases that the build of this file checked against the deposit.

## Scope: which key provisions, and why each

| key | provision | question | why it was chosen |
|---|---|---|---|
| `s10` | section 10(1) and (2) | May a Minister instruct the Competent Authority to issue a Part 3 Direction under section 10? | It is the one section that states when a Part 3 Direction may be started. Sections 13, 15, 17 and 19 and section 32(1)(a) name Part 3 Directions, and sections 11 and 12 set out its two kinds (section 2(1): a Correction Direction or a Stop Communication Direction). A reader learns that two conditions are needed (a false statement of fact that has been or is being communicated in Singapore, and the Minister's opinion that issuing the Direction is in the public interest) and that the statement need not still be on line. |
| `s15` | section 15(1) and (2) | Is failing to comply with a Part 3 Direction an offence under section 15? | It is the offence that gives a Part 3 Direction its force. A reader learns that the Direction must be both issued and served, that "without reasonable excuse" is the one exception, and that section 15(2) lists two matters that are not a defence. |
| `s38` | section 38(1) to (4) | Is spending or applying property an offence under section 38? | It is the offence that reaches a person who spends money or other property in support of communication on a declared online location, and its exception for paid content sits in a separate subsection, (2). A reader learns that knowing and having reason to believe are alternatives, and that the exception covers two kinds of person who give consideration for paid content. |
| `s7` | section 7(1), (2) and (4) | Is the act an offence under section 7? | It is the first prohibition in the Act, and section 25(7) (line 1454) and section 60(1) (line 3344) refer to it. A reader learns that two beliefs are needed, one about falsity and one about likely effect, that the effects form a closed list of six, and that acts for the purpose of or incidental to four kinds of service are outside it. |
| `s9` | section 9(1) and (4) | Is soliciting, receiving or agreeing to receive a benefit for a service an offence under section 9? | It reaches a person who is paid to provide a service that is used to communicate false statements of fact. A reader learns that the listed effects are not a condition (section 9(3) only raises the penalty), that the service must in fact be so used, and that the same four services as in section 7(4) are outside it. |
| `s17` | section 17(4) and (5) | May the General Division of the High Court set aside a Part 3 Direction under section 17(5)? | It states, as a closed list, what an appeal against a Part 3 Direction can turn on. A reader sees which facts count and that the Minister's opinion in section 10(1)(b) is not among them. The gate to the court (section 17(1) to (3)) is a separate key provision, `s17-appeal`, not encoded. |
| `s32` | section 32(1), (2) and (12)(a) | May the Minister declare an online location as a declared online location under section 32(1)? | It sets the threshold for a Declaration, and sections 33 to 38 concern declared online locations. The test is a number, so the two supplied facts are numbers and the picture shows "AT LEAST 3". |
| `s40` | section 40(1) and (2) | May a Minister instruct the Competent Authority to issue an Account Restriction Direction under section 40? | It is the section of Part 6 that states when a Direction against an online account may be started. A reader sees two nested alternatives, a false statement or coordinated inauthentic behaviour, and a determination that the account is inauthentic or controlled by a bot, inside one list of conditions. |

Five other key provisions were considered and are not in the first eight: `s36`, `s8`, `s58`, `s17-appeal` and `s29`.
Each reads `deferred: key provision considered, not in the first eight` in the coverage table below, and nothing in them was encoded.
Also considered: `s36` (receiving a benefit for operating a declared online location, with an exclusion and a defence the accused proves), `s8` (making or altering a bot), `s58` (liability of officers of a corporation for a Part 2 offence), `s17-appeal` (when an appeal against a Part 3 Direction is open, section 17(1) to (3)) and `s29` (grounds to set aside a Part 4 Direction, which differ by kind of appellant).
`s17-grounds` is encoded as `s17`; `s17-appeal` is the other half of section 17.

## What each decision says, in the Act's order

**`May a Minister instruct the Competent Authority to issue a Part 3 Direction under section 10?`** (`pofma-s10.l4`, four inputs)

- The statement is a false statement of fact; AND
- the statement has been communicated in Singapore, OR is being communicated in Singapore; AND
- the Minister is of the opinion that it is in the public interest to issue the Direction.

**`Is failing to comply with a Part 3 Direction an offence under section 15?`** (`pofma-s15.l4`, four inputs)

- A Part 3 Direction is issued to the person; AND
- the Direction is served; AND
- the person fails to comply with the Direction; AND NOT
- the person has a reasonable excuse for failing to comply.

**`Is spending or applying property an offence under section 38?`** (`pofma-s38.l4`, six inputs)

- The person expends or applies any property; AND
- the person knows, OR has reason to believe, that the expenditure or application supports, helps or promotes the communication of false statements of fact in Singapore on a declared online location; AND NOT
- (the person is a service provider OR a digital advertising intermediary) AND the person gives any consideration for the purpose of communicating any paid content in Singapore on the declared online location (section 38(2)).

**`Is the act an offence under section 7?`** (`pofma-s7.l4`, twelve inputs)

- The person does an act, in or outside Singapore, in order to communicate a statement in Singapore; AND
- the person knows or has reason to believe that the statement is a false statement of fact; AND
- the person knows or has reason to believe that the communication of the statement in Singapore is likely to have at least one of six effects: be prejudicial to the security of Singapore or any part of Singapore; be prejudicial to public health, public safety, public tranquillity or public finances; be prejudicial to the friendly relations of Singapore with other countries; influence the outcome of an election or a referendum; incite feelings of enmity, hatred or ill-will between different groups of persons; or diminish public confidence in the performance of any duty or function of, or in the exercise of any power by, the Government, an Organ of State, a statutory board, or a part of the Government, an Organ of State or a statutory board (six supplied facts, one for each, joined by OR); AND NOT
- the act is for the purpose of, or incidental to, the provision of an internet intermediary service, a telecommunication service, a service of giving the public access to the internet, or a computing resource service (section 7(4); four supplied facts joined by OR).

**`Is soliciting, receiving or agreeing to receive a benefit for a service an offence under section 9?`** (`pofma-s9.l4`, ten inputs)

- The person solicits, OR receives, OR agrees to receive any financial or other material benefit; AND
- the benefit is an inducement or reward for providing any service; AND
- the person knows that the service is or will be used in the communication of one or more false statements of fact in Singapore; AND
- the service is in fact used in such communication; AND NOT
- the act is carried out for the purpose of, or is incidental to, the provision of one of the four services of section 9(4) (four supplied facts joined by OR).

**`May the General Division of the High Court set aside a Part 3 Direction under section 17(5)?`** (`pofma-s17.l4`, four inputs)

- The person did not communicate in Singapore the subject statement; OR
- the subject statement is not a statement of fact; OR
- the subject statement is a true statement of fact; OR
- it is not technically possible to comply with the Direction.

**`May the Minister declare an online location as a declared online location under section 32(1)?`** (`pofma-s32.l4`, two inputs, both numbers)

- The number of different statements that are the subject of one or more active Part 3 Directions or Part 4 Directions, or both, and have been or are being communicated in Singapore on the online location is at least 3; AND
- the number of those statements that had first been communicated in Singapore on the online location within 6 months before the date the Declaration is made is at least 3.

**`May a Minister instruct the Competent Authority to issue an Account Restriction Direction under section 40?`** (`pofma-s40.l4`, six inputs)

- The specified online account is created with the prescribed internet intermediary; AND
- a false statement of fact has been communicated in Singapore using it, OR coordinated inauthentic behaviour has been carried out using it; AND
- the Minister has determined that it is an inauthentic online account, OR has determined that it is controlled by a bot; AND
- the Minister is of the opinion that it is in the public interest to issue the Account Restriction Direction.

### Inputs

Every input is a supplied yes or no fact, except the two numbers of `s32`.
Where the Act leaves a point to a judgment (a false statement of fact; the Minister's opinion; reasonable excuse; reason to believe; supports, helps or promotes), the judgment is the input, named in the Act's words.
The meanings the Act gives in section 2 ("statement of fact" and "false" in section 2(2); "declared online location", "service provider" and "digital advertising intermediary" in section 2(1)) and in section 3 ("communicated in Singapore") are inside the inputs that use those words; those sections are not encoded.

`pofma-s10.l4`:

1. the statement is a false statement of fact (the Act calls it "the subject statement" in section 10(1)(a))
2. the statement has been communicated in Singapore
3. the statement is being communicated in Singapore
4. the Minister is of the opinion that it is in the public interest to issue the Direction

`pofma-s15.l4`:

1. a Part 3 Direction is issued to the person
2. the Part 3 Direction is served
3. the person fails to comply with the Part 3 Direction
4. the person has a reasonable excuse for failing to comply

`pofma-s38.l4`:

1. the person expends or applies any property (section 38(4): money and all other property)
2. the person knows that the expenditure or application supports, helps or promotes the communication of false statements of fact in Singapore on a declared online location
3. the person has reason to believe that the expenditure or application supports, helps or promotes the communication of false statements of fact in Singapore on a declared online location
4. the person is a service provider
5. the person is a digital advertising intermediary
6. the person gives any consideration for the purpose of communicating any paid content in Singapore on the declared online location

`pofma-s7.l4`:

1. the person does an act, in or outside Singapore, in order to communicate a statement in Singapore
2. the person knows or has reason to believe that the statement is a false statement of fact
3. the person knows or has reason to believe that the communication of the statement in Singapore is likely to be prejudicial to the security of Singapore or any part of Singapore
4. the person knows or has reason to believe that the communication of the statement in Singapore is likely to be prejudicial to public health, public safety, public tranquillity or public finances
5. the person knows or has reason to believe that the communication of the statement in Singapore is likely to be prejudicial to the friendly relations of Singapore with other countries
6. the person knows or has reason to believe that the communication of the statement in Singapore is likely to influence the outcome of an election to the office of President, a general election of Members of Parliament, a by-election of a Member of Parliament, or a referendum
7. the person knows or has reason to believe that the communication of the statement in Singapore is likely to incite feelings of enmity, hatred or ill-will between different groups of persons
8. the person knows or has reason to believe that the communication of the statement in Singapore is likely to diminish public confidence in the performance of any duty or function of, or in the exercise of any power by, the Government, an Organ of State, a statutory board, or a part of the Government, an Organ of State or a statutory board
9. the act is for the purpose of, or incidental to, the provision of an internet intermediary service
10. the act is for the purpose of, or incidental to, the provision of a telecommunication service
11. the act is for the purpose of, or incidental to, the provision of a service of giving the public access to the internet
12. the act is for the purpose of, or incidental to, the provision of a computing resource service

`pofma-s9.l4`:

1. the person solicits any financial or other material benefit
2. the person receives any financial or other material benefit
3. the person agrees to receive any financial or other material benefit
4. the benefit is an inducement or reward for providing any service
5. the person knows that the service is or will be used in the communication of one or more false statements of fact in Singapore
6. the service is in fact used in the communication of one or more false statements of fact in Singapore
7. the act is carried out for the purpose of, or is incidental to, the provision of an internet intermediary service
8. the act is carried out for the purpose of, or is incidental to, the provision of a telecommunication service
9. the act is carried out for the purpose of, or is incidental to, the provision of a service of giving the public access to the internet
10. the act is carried out for the purpose of, or is incidental to, the provision of a computing resource service

`pofma-s17.l4`:

1. the person did not communicate in Singapore the subject statement
2. the subject statement is not a statement of fact
3. the subject statement is a true statement of fact
4. it is not technically possible to comply with the Direction

`pofma-s32.l4`:

1. the number of different statements that are the subject of one or more active Part 3 Directions or Part 4 Directions, or both, and have been or are being communicated in Singapore on the online location
2. the number of those statements that had first been communicated in Singapore on the online location within 6 months before the date the Declaration is made

`pofma-s40.l4`:

1. the specified online account is created with the prescribed internet intermediary
2. a false statement of fact has been communicated in Singapore using the specified online account
3. coordinated inauthentic behaviour has been carried out using the specified online account
4. the Minister has determined that the specified online account is an inauthentic online account
5. the Minister has determined that the specified online account is controlled by a bot
6. the Minister is of the opinion that it is in the public interest to issue the Account Restriction Direction

`pofma-s32.l4` takes two numbers, not yes or no facts, because the Act's test is a number ("3 or more", "at least 3"); the comparison with 3 is written in the decision, and the supplied number is a count the person supplying the facts has made.
The second count is a count of statements among the first count's statements, so it is never larger than the first; the decision does not enforce that, and one assertion supplies a second count larger than the first to show that condition (a) is read on its own.
That assertion's expected value records the drawing, the two conditions joined by AND, and not a case the Act describes: on facts the Act describes, condition (b) implies condition (a), so no facts the Act describes make condition (a) decide the answer.

Matters the decisions do not turn on, and so have no input (each is in a comment in the module):

- Section 10(2) says an instruction may be given even if the subject statement has been amended or has ceased to be communicated in Singapore.
  A statement that has ceased to be communicated is one that has been communicated and is not being communicated, so input 2 of `s10` is true and input 3 false; one assertion records it.
- "whether in or outside Singapore" in sections 15(1) and 38(1) says where the failure, or the expenditure, may happen.
- The penalties (sections 15(1)(a) and (b), 38(3)(a) and (b)) and the protections for acts done with reasonable care and in good faith (sections 15(3) and 39(2)).
- The penalties in sections 7(2) and (3) and 9(2), (3) and (5) to (7).
  Section 7(3) (a higher penalty where an inauthentic online account or a bot is used to accelerate the communication) and section 9(3) (a higher penalty where the communication is likely to have one of six listed effects) raise the penalty and do not change whether the offence is made out.
- "whether in or outside Singapore" in section 9(1): it says where the person may be.
- Section 17(1) to (3), the gate to the court (the Direction issued to the person, an earlier application to the Minister under section 19 that was refused in whole or in part, and the period prescribed by Rules of Court); section 17(6) (the Direction remains in effect despite the appeal) and section 17(7) (a stay).
- What a Declaration must contain, how it expires and how it is suspended, varied or cancelled (section 32(3), (4) and (8) to (10)); section 32(12)(b) and its Examples (what the Minister may treat as communicated on an online location), which decide what the first count of `s32` includes; section 32(12)(c) (a mirrored location is regarded as part of the original online location), which decides what both counts include.
- The duration, factors, content and cost of an Account Restriction Direction (section 40(3) to (8)); the factors in section 40(4) are what the Minister must have regard to in making the determination, and the last of them is open ("any other factor that the Minister considers relevant").

## How this differs from the naive row

Read as named above; the two were not run against each other.

- Section 10.
  The naive function `a Part 3 Direction may be issued to the person` (`pofma-falsehoods.l4`, from line 188) joins section 10(1) with a recipient test, "the person made it available online to Singapore end-users", and a carve-out, "merely providing an intermediary or carriage service", which come from sections 11 and 12.
  Two of its inputs, "the person knew it was false" and "it has since been taken down", are declared and not used in its body.
  `s10` here holds only the two conditions of section 10(1), with "has been" and "is being" as two inputs, and takes sections 11 and 12 as not part of the question.
- Section 15.
  The naive function `the s 15 offence is committed` has one input for "issued and served"; `s15` here has two, so a Direction that is issued and not served is its own case.
  Its inputs "has applied to vary or appealed" and "a contract forbids compliance" are declared and not used in its body; here the section 15(2) matters are in fork F-POFMA-03 and not in the formula.
- Section 38.
  The naive function `the s 38 offence is committed` has one input for knowing or having reason to believe and one for the whole exception; `s38` here has two inputs for the first and three for the second (service provider, digital advertising intermediary, consideration).

Sections 7, 9, 17 and 32, read in the second run (line numbers are those of `pofma-falsehoods.l4`):

- Section 7.
  `the s 7 offence is committed` (line 89) has four inputs: one for acting to communicate in Singapore, one for "knew or had reason to believe it false", one value of an enumeration `Harm` that `it is a listed harm` answers FALSE for only when it is `no listed harm`, and one, `merely providing an intermediary or carriage service`, for all four services of section 7(4).
  `s7` here has twelve inputs: a belief for each of the six effects, and a fact for each of the four services.
- Section 9.
  `the s 9 offence is committed` (line 111) has four inputs: one for taking or agreeing to take a benefit for a service, one for knowing, one for the service in fact so used, and one for the section 9(4) carve-out as a whole.
  `s9` here has ten: three for the verbs, one for the inducement or reward, and four for the services.
- Section 17(5).
  `the court may set aside on that ground` (line 233) takes one value of an enumeration of seven grounds, answers FALSE for the three that are not in the Act's list (the Minister's opinion, the appellant's knowledge, a contract) and TRUE for the other four.
  `s17` here has four facts, one for each listed ground (ground (b) as two), and no input for a ground the Act does not list.
- Section 32(1).
  `the location may be declared` (line 262) has two NUMBER inputs, each `AT LEAST 3`: the same shape as `s32` here.
  Its second input is named "of them first posted in the last 6 months".

Section 40 is not encoded in the naive row: its header comment (line 16) lists Part 6 account restriction directions among what is not encoded.
No module was copied from it.

## Fork register

Each fork is two readings of the text.
Each reading A below is the one the decision takes ("decided by Claude 2026-12-01, pending Meng's review").
A fork that "touches the formula" would add or remove a leaf if reading B were taken.

### F-POFMA-01: "if all of the following conditions are satisfied" in section 10(1) (touches the formula by none)

- The Act:

```
789 | Conditions for issue of Part 3 Directions
791 | 10.—(1) Any Minister may instruct the Competent Authority to
792 | issue a Part 3 Direction if all of the following conditions are satisfied:
794 | (a) a false statement of fact (called in this Part the subject
795 | statement) has been or is being communicated in
796 | Singapore;
798 | (b) the Minister is of the opinion that it is in the public interest
799 | to issue the Direction.
```

- Reading A (taken): the two conditions are all that section 10 requires of an instruction, so the decision answers TRUE when both hold and FALSE when either does not.
  The section's heading, "Conditions for issue of Part 3 Directions", supports it.
- Reading B: "if" says when the power is available and does not say that it is unavailable otherwise, so a case where a condition fails is not answered by the text of section 10.
  Whether another provision gives a Minister power to instruct in such a case: not checked (the rest of the Act was not read for it).
- Effect: none on the picture.
  It would change what a FALSE answer means (reading A: the Act says no; reading B: section 10 does not say yes).
- The same words are read the same way in `s32` ("The Minister may declare an online location as a declared online location if all of the following conditions are satisfied", section 32(1), lines 1726 and 1727) and in `s40` ("If the conditions in subsection (2) are satisfied, any Minister may instruct the Competent Authority", section 40(1), lines 2253 and 2254): reading A, decided by Claude 2026-12-01, pending Meng's review.

### F-POFMA-02: what "served" means in section 15(1) (touches the formula by none; it fixes the meaning of one input)

- The Act:

```
973 | 14. A Part 3 Direction may be served by such means (including
974 | electronic means) as may be prescribed —
976 | (a) on the person to whom it is issued; or
978 | (b) on a person in Singapore that the person to whom it is
979 | issued has appointed to accept service on the person’s
980 | behalf.
991 | 15.—(1) A person to whom a Part 3 Direction is issued and served
992 | and who, without reasonable excuse, fails to comply with the
```

- Reading A (taken): "served" in section 15(1) has the meaning that section 14 gives, so service on a person in Singapore whom the person to whom the Direction is issued has appointed to accept service is service.
  Input 2 of `s15` is then true in that case.
- Reading B: "served" in section 15(1) means served on the person to whom the Direction is issued, and section 14(b) is a rule about how a Direction may be served, not a definition for section 15.
  Input 2 would be false where only the appointed person was served.
- Effect: the meaning of one input.
  The means of service are prescribed (section 14) and the regulations were not read here.

### F-POFMA-03: the matters in section 15(2) and "reasonable excuse" (touches the formula by none; it fixes the meaning of one input)

- The Act:

```
991 | 15.—(1) A person to whom a Part 3 Direction is issued and served
992 | and who, without reasonable excuse, fails to comply with the
993 | Direction whether in or outside Singapore, shall be guilty of an
994 | offence and shall be liable on conviction —
1002 | (2) It is not a defence to a charge under subsection (1) that —
1004 | (a) the person is subject to a duty under any written law, any
1005 | rule of law, any contract or any rule of professional
1006 | conduct, that prevents the person from complying with any
1007 | part of a Part 3 Direction or restricts the person in such
1008 | compliance; or
1010 | (b) the person has applied under section 19 to vary or cancel
1011 | the Part 3 Direction or has appealed to the General
1012 | Division of the High Court against the Direction.
```

  For contrast, the Part 4 equivalent lists what the court weighs in deciding whether there is a reasonable excuse (section 27(5)):

```
1519 | (5) In determining whether a person charged with an offence under
1520 | subsection (1) has a reasonable excuse for failing to comply with a
1521 | Part 4 Direction or Remedial Order, the court must consider —
```

  Section 15 has no such list.
- Reading A (taken): the matters in section 15(2) can never supply a reasonable excuse.
  Input 4 of `s15` is false where one of them is the only matter relied on.
- Reading B: they are not stand-alone defences, but a court may weigh them among the circumstances in deciding whether there was a reasonable excuse, so input 4 could be true on facts that include one of them.
- Effect on the tests: the two assertions that quote section 15(2)(a) and (b) have the same input values as the first assertion (input 4 false) and record reading A; they do not exercise the fork, because no input of the decision is named for a section 15(2) matter.

### F-POFMA-04: failing to comply with part of a Direction (touches the formula by none; it fixes the meaning of one input)

- The Act: section 15(1) says "fails to comply with the Direction" (lines 992 to 993); section 15(2)(a) speaks of a duty that prevents the person "from complying with any part of a Part 3 Direction":

```
992 | and who, without reasonable excuse, fails to comply with the
993 | Direction whether in or outside Singapore, shall be guilty of an
1004 | (a) the person is subject to a duty under any written law, any
1005 | rule of law, any contract or any rule of professional
1006 | conduct, that prevents the person from complying with any
1007 | part of a Part 3 Direction or restricts the person in such
```

- Reading A (taken): a failure to comply with any part of the Direction is a failure to comply with the Direction, so input 3 of `s15` is true.
- Reading B: only a failure to comply with the Direction as a whole is a failure to comply with it, so input 3 is false where the person complied with part.
- Effect: the meaning of one input.

### F-POFMA-05: which false statements of fact section 38(1) means (touches the formula by none; it fixes the meaning of two inputs)

- The Act:

```
2200 | 38.—(1) A person must not, whether in or outside Singapore,
2201 | expend or apply any property knowing or having reason to believe
2202 | that the expenditure or application supports, helps or promotes the
2203 | communication of false statements of fact in Singapore on a declared
2204 | online location.
1726 | 32.—(1) The Minister may declare an online location as a declared
1727 | online location if all of the following conditions are satisfied:
1729 | (a) 3 or more different statements that are the subject of one or
1730 | more active Part 3 Directions or Part 4 Directions, or both,
1731 | have been or are being communicated in Singapore on the
1732 | online location;
```

- Reading A (taken): "false statements of fact in Singapore on a declared online location" means any false statement of fact communicated in Singapore on that location.
  Inputs 2 and 3 of `s38` are about that.
- Reading B: only the statements that were the subject of the Directions behind the Declaration (section 32(1)(a)) count, so inputs 2 and 3 would be about those statements.
- Effect: the meaning of two inputs.

### F-POFMA-06: whether "supports, helps or promotes" is a condition apart from the person's knowledge (touches the formula by one leaf)

- The Act: section 38(1), quoted under F-POFMA-05, reads "knowing or having reason to believe that the expenditure or application supports, helps or promotes the communication of false statements of fact in Singapore on a declared online location" (lines 2201 to 2204).
- Reading A (taken): the person's knowledge, or reason to believe, carries the whole of that clause.
  There is no separate condition that the expenditure or application in fact does so.
- Reading B: add a leaf, "the expenditure or application in fact supports, helps or promotes the communication of false statements of fact in Singapore on a declared online location", beside the knowledge leaves.
  The decision would have seven leaves.
  "Knowing" is a state that needs the fact to be true; "having reason to believe" is not, and the text does not say whether the fact must also be true then.
- Effect on the tests: none of the ten assertions of `s38` has the knowledge or reason-to-believe input true with the fact false, because there is no input for the fact.

### F-POFMA-07: what section 38(2) takes out (touches the formula by none)

- The Act:

```
2206 | (2) Subsection (1) does not apply to a service provider or a digital
2207 | advertising intermediary which gives any consideration for the
2208 | purpose of communicating any paid content in Singapore on the
2209 | declared online location.
```

- Reading A (taken): subsection (1) does not apply at all to a service provider or a digital advertising intermediary that gives that consideration, so the decision answers FALSE for such a person even if the person also expends or applies other property in support.
- Reading B: subsection (2) takes out only the expenditure or application that is the consideration for paid content, so a separate expenditure by the same person is still within subsection (1).
- Effect: the decision has no input that separates the two expenditures, so reading B would need one.
  The assertions on section 38(2) (cases six to ten) do not exercise the fork: in each of them the only expenditure is the one that is the consideration, so they hold under both readings.

### F-POFMA-08: who provides the service in sections 7(4) and 9(4) (touches the formula by none; it fixes the meaning of eight inputs)

- The Act:

```
606 | (4) Subsection (1) does not apply to the doing of any act for the
607 | purpose of, or that is incidental to, the provision of —
609 | (a) an internet intermediary service;
611 | (b) a telecommunication service;
613 | (c) a service of giving the public access to the internet; or
615 | (d) a computing resource service.
740 | (4) Subsection (1) does not apply to any act carried out for the
741 | purpose of, or that is incidental to, the provision of —
```

- For contrast, section 11(5)(b) uses a different form:

```
856 | (b) a person does not communicate a statement in Singapore
857 | merely by doing any act for the purpose of, or that is
858 | incidental to, the provision of —
```

- Reading A (taken): section 7(4) and section 9(4) take out acts done in providing one of the four services, by those who provide it.
  The four exception inputs of `s7` and of `s9` are true only where the person who does the act is the person who provides the service.
- Reading B: the subsections take out any person's act that is for the purpose of, or incidental to, the provision of such a service, whoever does it.
  The four inputs would be true whenever the act has that purpose or is incidental to such provision.
- Effect: the meaning of eight inputs; the formula is the same.
  The assertions on the exceptions (cases 11 to 15 of `s7`, cases 8 to 11 of `s9`) supply the service facts as true and do not say who does the act, so they hold under both readings.

### F-POFMA-09: whether the statement must in fact be false in section 7(1)(a) (touches the formula by one leaf)

- The Act:

```
541 | 7.—(1) A person must not do any act in or outside Singapore in
542 | order to communicate in Singapore a statement knowing or having
543 | reason to believe that —
545 | (a) it is a false statement of fact; and
```

- Reading A (taken): the Act states the person's belief, "knowing or having reason to believe that it is a false statement of fact", and the decision has that belief and no separate condition that the statement is in fact false.
  This is the reading taken for section 38(1) in F-POFMA-06.
- Reading B: add a leaf, "the statement is in fact a false statement of fact", beside the belief leaf.
  "Knowing" is a state that needs the fact to be true; "having reason to believe" is not, and the text does not say whether the fact must also be true then.
  The decision would have thirteen leaves.
- Effect on the tests: none of the fifteen assertions of `s7` has the belief true with the fact false, because there is no input for the fact.

### F-POFMA-10: "knowing or having reason to believe" as one fact or two, in section 7(1) (touches the formula by seven leaves; a choice of drawing)

- The Act: section 7(1), quoted under F-POFMA-09, joins "knowing or having reason to believe" once, before the two limbs (a) and (b).
- Reading A (taken): each belief is one supplied fact, "the person knows or has reason to believe that ...".
  There are seven beliefs in `s7` (one about falsity, six about the listed effects), so seven such facts.
- Reading B: each belief is two facts joined by OR, "the person knows that ..." and "the person has reason to believe that ...", as `s38` draws the same words (inputs 2 and 3 there).
  The decision would have nineteen leaves in place of twelve, and the column of effects would have twelve boxes.
- Effect: the formula changes by seven leaves, and the two modules draw the same words differently: `s38` was written in the first run with two facts, and `s7` has one because twelve boxes for the six effects would not read as the list in the Act.
  A later pass may align them in either direction.

### F-POFMA-11: what the belief is about in section 7(1)(b) (touches the formula by five leaves)

- The Act: section 7(1)(b), quoted under F-POFMA-09 and followed by the six effects at lines 550 to 571.
- Reading A (taken): the belief is read for each of the six effects, so there are six facts of the form "the person knows or has reason to believe that the communication of the statement in Singapore is likely to ...", and the condition holds if any of them is true.
- Reading B: the belief is one belief about the whole list, "the person knows or has reason to believe that the communication of the statement in Singapore is likely to have at least one of the six listed effects", and the six effects are the content of that belief and not separate facts.
  The decision would have seven leaves, three before the exception and four in it.
- Effect: the two differ where a person believes that some listed effect is likely without believing of any single one that it is likely.
  Under reading B the assertions on the effects (cases 1 to 8 of `s7`) would be replaced by two, one for the belief held and one for it not held.

### F-POFMA-12: what "a true statement of fact" means in section 17(5)(b) (touches the formula by none; it fixes the meaning of one input)

- The Act:

```
427 | (a) a statement of fact is a statement which a reasonable person
428 | seeing, hearing or otherwise perceiving it would consider
429 | to be a representation of fact; and
431 | (b) a statement is false if it is false or misleading, whether
432 | wholly or in part, and whether on its own or in the context
433 | in which it appears.
1097 | (b) the subject statement is not a statement of fact, or is a true
1098 | statement of fact;
```

- The deposit has no definition of "true".
- Reading A (taken): "a true statement of fact" means a statement of fact that is not false within section 2(2)(b), so a statement that is misleading in part is not "true".
- Reading B: "true" has its everyday meaning, so a statement can be neither "false" in the section 2(2)(b) sense nor "true" in ground (b).
- Effect: the meaning of input 3 of `s17`; the two assertions that supply it as true (cases 3 and 6) hold under both readings, because the input is supplied and not derived.

### F-POFMA-13: what "active" means in section 32(1)(a) (touches the formula by none; it fixes the meaning of one input)

- The Act:

```
1726 | 32.—(1) The Minister may declare an online location as a declared
1727 | online location if all of the following conditions are satisfied:
1729 | (a) 3 or more different statements that are the subject of one or
1730 | more active Part 3 Directions or Part 4 Directions, or both,
1731 | have been or are being communicated in Singapore on the
1732 | online location;
1849 | (12) For the purposes of subsection (1) —
1851 | (a) “active”, in relation to a Part 3 Direction or Part 4
1852 | Direction, means that the Part 3 Direction or Part 4
1853 | Direction (as the case may be) has not been set aside at the
1854 | time the Declaration mentioned in subsection (1) is made;
```

- The Act lists the ways a Part 3 Direction stops as three separate things, and a Declaration expires on cancellation or on being set aside:

```
965 | (5) A Part 3 Direction remains in effect until the date it expires (if
966 | any), or it is set aside under section 17 or cancelled under section 19.
1104 | (6) A Part 3 Direction that is the subject of an appeal under
1105 | subsection (1) remains in effect despite the appeal, and only ceases to
1106 | have effect if it is set aside by the General Division of the High Court
1107 | or the appellate court on appeal from the General Division of the High
1108 | Court, or if it expires or is cancelled under section 19.
1773 | (4) A Declaration expires —
1775 | (a) on the date and at the time (if any) stated in, or worked out
1776 | in accordance with, the Declaration; or
1778 | (b) on the date it is cancelled or set aside,
```

- Reading A (taken): a Part 3 Direction or Part 4 Direction is "active" unless it has been set aside at the time the Declaration is made, as section 32(12)(a) says.
  A Direction that has expired or been cancelled, and has not been set aside, is active.
  The definition names setting aside and no other way a Direction stops, and the Act keeps expiry, setting aside and cancellation apart where it lists them (lines 965 to 966 and 1104 to 1108).
- Reading B: "active" also requires that the Direction has not expired or been cancelled, the everyday sense of the word.
- Effect: the meaning of the first count of `s32`.
  Three assertions of `s32` take reading A: a Direction that has been set aside is not counted (first count 2, answer false), and a Direction that was cancelled and one that expired, with none set aside, are counted (first count 3, answer true).
  Under reading B the last two would have a first count of 2 and the answer false.

### F-POFMA-14: whether condition (c) of section 40(2) is the Minister's determination or the fact (touches the formula by none; it fixes the meaning of two inputs)

- The Act:

```
2287 | (c) the Minister in subsection (1) has determined that the
2288 | specified online account is an inauthentic online account or
2289 | is controlled by a bot; and
```

- Section 44 lists the grounds of an appeal against an Account Restriction Direction by the prescribed internet intermediary in subsection (5) and by the holder of the account in subsection (6); the list in (6) has a ground that the list in (5) has not:

```
2491 | (5) The General Division of the High Court may only set aside an
2492 | Account Restriction Direction on any of the following grounds on an
2493 | appeal by the prescribed internet intermediary:
2511 | (6) The General Division of the High Court may only set aside an
2512 | Account Restriction Direction on any of the following grounds on an
2513 | appeal by the holder of, or the person having control over, the
2514 | specified online account:
2535 | (c) the account is not an inauthentic online account or
2536 | controlled by a bot, as the case may be.
```

- Reading A (taken): condition (c) is satisfied by the Minister's determination, as its words say ("has determined"), so inputs 4 and 5 of `s40` are about what the Minister has determined.
- Reading B: the account must in fact be an inauthentic online account or be controlled by a bot, because those terms are defined by facts in section 2(1); the inputs would be about the account.
- Effect: the meaning of two inputs; the formula and the assertions are the same.

### F-POFMA-15: one determination or two in section 40(2)(c) (touches the formula by one leaf; a choice of drawing)

- The Act: section 40(2)(c), quoted under F-POFMA-14, speaks of one determination "that the specified online account is an inauthentic online account or is controlled by a bot".
- Reading A (taken): the determination is drawn as two facts joined by OR, one for each kind of finding.
- Reading B: one fact, "the Minister has determined that the specified online account is an inauthentic online account or is controlled by a bot".
  The decision would have five leaves.
- Effect: the two differ where the Minister determined that the account is one or the other without saying which.

### F-POFMA-16: which act section 9(4) means (touches the formula by none; it fixes the meaning of four inputs)

- The Act:

```
686 | 9.—(1) A person who, whether in or outside Singapore, solicits,
687 | receives or agrees to receive any financial or other material benefit as
688 | an inducement or reward for providing any service, knowing that the
740 | (4) Subsection (1) does not apply to any act carried out for the
741 | purpose of, or that is incidental to, the provision of —
```

- Reading A (taken): "any act" is the act that the offence in section 9(1) describes, the soliciting, receiving or agreeing to receive the benefit; the four inputs of `s9` are true where that act is carried out for the purpose of, or is incidental to, the provision of one of the four services.
- Reading B: "any act" is any act, including the act of providing the service itself, so the four inputs are true where the person provides one of the four services.
- Effect: the meaning of four inputs; the formula is the same.
  The picture has no box that names the act (in `s7` the first box does), so the four boxes say "the act" in the words of the Act, and this fork says which act.
  This is a different question from F-POFMA-08, which is about who provides the service.

### F-POFMA-17: what section 32(12)(c) counts (touches the formula by none; it fixes the meaning of both counts of `s32`)

- The Act:

```
1849 | (12) For the purposes of subsection (1) —
1882 | (c) where the statements mentioned in subsection (1) are
1883 | duplicated on another online location (called in this
1884 | paragraph the mirrored location), each mirrored location
1885 | is to be regarded as part of the original online location.
```

- Reading A (taken): each mirrored location is part of the original online location, so any statement communicated on a mirrored location counts as communicated on the original online location, in the first count and in the second, including a statement that appears only on the mirrored location.
- Reading B: the rule treats a copy on the mirrored location as on the original, so a statement communicated only on the mirrored location, with no counterpart on the original, is not communicated on the original online location.
- Effect: the meaning of both counts; the formula is the same.
  One assertion of `s32` (two statements on a forum and a third on a site that duplicates the forum's statements, first count 3) takes reading A; under reading B its first count would be 2 and the answer false.

### F-POFMA-18: whether the ground must be one the person relies on in section 17(5) (touches the formula by four leaves)

- The Act:

```
1084 | (5) The General Division of the High Court may only set aside a
1085 | Part 3 Direction on any of the following grounds on an appeal:
1094 | (a) the person did not communicate in Singapore the subject
1095 | statement;
1097 | (b) the subject statement is not a statement of fact, or is a true
1098 | statement of fact;
1100 | (c) it is not technically possible to comply with the Direction.
```

- Reading A (taken): the decision answers TRUE when any listed ground is established, whether or not the person who appeals relies on it.
  The text limits the court to the listed grounds ("may only set aside") and does not say that the ground must be one the person raises.
- Reading B: the court may set aside only on a listed ground that the person who appeals relies on, so each ground would be joined by AND to a fact that the person relies on it, four more leaves.
- Effect: one assertion of `s17` (the person relies only on the ground that compliance is not technically possible, which is not established, and the statement is true) takes reading A; under reading B the answer would be false.
  This is why the question of `s17` no longer says "on the ground relied on".

### F-POFMA-19: several specified online accounts in section 40(2) (touches the formula by none; it fixes the meaning of five inputs)

- The Act:

```
2273 | (a) the specified online account or accounts (called in this Part
2274 | the specified online account) is or are created with the
2275 | prescribed internet intermediary;
2277 | (b) either —
2279 | (i) a false statement of fact (called in this Part the
2280 | subject statement) has been communicated in
2281 | Singapore using the specified online account; or
2287 | (c) the Minister in subsection (1) has determined that the
2288 | specified online account is an inauthentic online account or
2289 | is controlled by a bot; and
```

- Reading A (taken): where several accounts are specified, each condition is read of each of them, so inputs 1 to 5 of `s40` are true only where they are true of every specified account.
- Reading B: the specified accounts are taken together, so a false statement communicated using any one of them, and a determination about any one of them, satisfy conditions (b) and (c) for all.
- Effect: the meaning of five inputs; the decision is drawn for one account and the formula is the same.
  One assertion of `s40` (three accounts specified, a false statement communicated using one and the determination concerning another) takes reading A; under reading B the answer would be true.

### F-POFMA-20: which Directions make a statement count in section 32(1)(a) (touches the formula by none; it fixes the meaning of the first count)

- The Act:

```
1729 | (a) 3 or more different statements that are the subject of one or
1730 | more active Part 3 Directions or Part 4 Directions, or both,
1731 | have been or are being communicated in Singapore on the
1732 | online location;
942 | 13.—(1) A Part 3 Direction may be issued to a person whether the
943 | person is in or outside Singapore.
945 | (2) A Part 3 Direction may require the person to whom it is issued to
946 | do an act in or outside Singapore.
948 | (3) A Part 3 Direction must identify the subject statement in
949 | sufficient detail.
```

- Section 13(1) to (3) do not mention an online location; a Part 3 Direction must identify the subject statement.
- Reading A (taken): a statement counts in the first count if any active Part 3 Direction or Part 4 Direction has it as its subject and it has been or is being communicated in Singapore on the online location, wherever the recipient of that Direction communicated it.
- Reading B: only a Direction about the statement's communication on that online location makes the statement count.
- Effect: the meaning of the first count; the counts are supplied, so no assertion separates the two readings.

### F-POFMA-21: when the location must be declared in section 38(1) (touches the formula by none; it fixes the meaning of two inputs)

- The Act:

```
253 | “declared online location” means an online location that is the
254 | subject of a Declaration that is in effect;
2200 | 38.—(1) A person must not, whether in or outside Singapore,
2201 | expend or apply any property knowing or having reason to believe
2202 | that the expenditure or application supports, helps or promotes the
2203 | communication of false statements of fact in Singapore on a declared
2204 | online location.
```

- Reading A (taken): the online location must be the subject of a Declaration that is in effect when the property is expended or applied; spending after the Declaration has expired is outside the text of the offence.
- Reading B: it is enough that the communication the expenditure supports takes place on the location while a Declaration is in effect (for example a payment made in advance, before the Declaration is in effect, for a period that runs into it).
- Effect: the meaning of inputs 2 and 3 of `s38`; the formula is the same.
  One assertion of `s38` (a Declaration that has expired) takes reading A.

## What the Act does not say, and where each case is folded (FALSE versus not covered)

Every folding choice in this section is decided by Claude 2026-12-01, pending Meng's review.
A plain yes or no decision cannot say "the Act does not say".
These are the cases the decisions do not answer by the text, and where each lands.

- **A Direction that has been set aside, cancelled or expired (section 15).**
  Section 15 does not say whether failing to comply after that is an offence.
  Section 13(5) says when a Part 3 Direction remains in effect:

```
965 | (5) A Part 3 Direction remains in effect until the date it expires (if
966 | any), or it is set aside under section 17 or cancelled under section 19.
```

  The case is folded into input 3 of `s15`, "the person fails to comply with the Part 3 Direction".
- **To whom a Direction may be issued (section 10).**
  Section 10 says when an instruction may be given and not to whom the Direction goes.
  Sections 11(1) and 12(1) say that each kind of Direction is one issued to a person who communicated the subject statement in Singapore:

```
807 | 11.—(1) A Correction Direction is one issued to a person who
808 | communicated the subject statement in Singapore, requiring the
809 | person to communicate in Singapore in the specified form and
871 | 12.—(1) A Stop Communication Direction is one issued to a person
872 | who communicated the subject statement in Singapore, requiring the
873 | person to stop communicating in Singapore the subject statement by
```

  Sections 11(5)(b) and 12(7)(c) say that a person does not communicate a statement in Singapore merely by doing an act for the purpose of, or incidental to, providing an internet intermediary service, a telecommunication service, a service of giving the public access to the internet, or a computing resource service (lines 856 to 867 and 922 to 938).
  `s10` has no input for these recipient rules.
- **The election period (sections 10, 52).**
  Section 52(2) reads "any Minister" in section 10 as the alternate authority during an election period:

```
2963 | (2) For the purposes of sections 10, 19, 20, 24(4), 31, 40 and 46, a
2964 | reference to any Minister during an election period is a reference to
2965 | the alternate authority appointed by the respective Minister.
```

  The decision keeps the words "Minister" and the question does not change.
- **The meaning of "in the public interest" (section 4).**
  Section 4 opens with the words that follow, and then gives a list of six interests, so the list does not decide a negative answer:

```
462 | 4. For the purposes of this Act and without limiting the generality of
463 | the expression, it is in the public interest to do anything if the doing of
464 | that thing is necessary or expedient —
```

  Input 4 of `s10` is the Minister's opinion, as section 10(1)(b) puts it, and section 4 is not evaluated.
- **The Part 3 Direction itself (section 2(1)).**
  The Act says what the term means:

```
368 | “Part 3 Direction” means a Correction Direction or a Stop
369 | Communication Direction;
```

  Input 1 of `s15` stands for either kind; the content of each (sections 11 and 12) is not encoded.
- **Section 16 (access blocking order after non-compliance).**
  It applies where a person fails to comply with a Part 3 Direction (section 16(1)(a), line 1026) and is a separate power; it is deferred in the coverage table.
- **Sections 36, 37 and 39 (section 38).**
  Section 39(1) says it is not a defence to a charge under section 36, 37 or 38 that the accused is subject to a duty under a written law, rule of law, contract or rule of professional conduct that prevents compliance, and section 39(2) protects acts done with reasonable care and in good faith to comply:

```
2233 | 39.—(1) It is not a defence to a charge under section 36, 37 or 38
2234 | that the accused is subject to any duty under any written law, any rule
2235 | of law, any contract or any rule of professional conduct, that prevents
2236 | the person from complying with that section or restricts the person in
2237 | such compliance.
```

  Neither is a condition of the decision.
  Section 37 deals with paid content by the same two kinds of person and is deferred.
- **Regulations.**
  The means of service of a Part 3 Direction are "prescribed" (section 14).
  The regulations made under the Act were not read here, and no input of these decisions turns on them.
- **Which version applies.**
  The decisions state the text of the deposit.
  They take no date as an input, and nothing in them selects an earlier text.

- **Sections 7 and 9: the person who provides the service.**
  Sections 7(4) and 9(4) do not say who provides the service; see F-POFMA-08.
- **Section 7: a statement believed false that is in fact true.**
  The text states the belief and does not say what follows if the statement is true; see F-POFMA-09.
  The case is folded into input 2 of `s7`.
- **Section 9: reason to believe.**
  Section 9(1) says "knowing" and not "knowing or having reason to believe", so a person who has reason to believe and does not know is outside the text of the offence; input 5 of `s9` is the knowledge alone.
- **Section 17: a ground that is established.**
  Section 17(5) says the court "may only" set a Direction aside on a listed ground, so a ground is necessary; the text of section 17(4) says the court "may either confirm the Part 3 Direction or set it aside", and does not say what decides between them once a ground is established.
  The decision answers whether a ground is established; TRUE means the Act permits setting aside, and FALSE is where the text says no.
- **Section 17: whether an appeal is open.**
  The decision takes the appeal as given; sections 17(1) to (3) are not encoded (proposed as `s17-appeal`).
- **Sections 32 and 40: "if" and "only if".**
  The same words as section 10(1); F-POFMA-01 applies, and reading A is taken: a case in which a condition fails is FALSE.
- **Section 32: a second count larger than the first.**
  The Act describes no such case, since the second count is of statements among the first.
  The decision answers by condition (a) read on its own, and one assertion records it.
- **Section 32: the date of the Declaration.**
  The second count is of statements first communicated "within 6 months before the date the Declaration is made"; the decision takes no date as an input, and the count is supplied as at that date.
- **Section 40: the Minister's factors.**
  Section 40(4) says what the Minister must have regard to in determining that an account is inauthentic or controlled by a bot, and does not make any of them a condition; the determination is the supplied fact (F-POFMA-14).
- **Section 40: the prescribed internet intermediary.**
  The intermediaries are prescribed (section 62) and the regulations were not read here; input 1 of `s40` stands for "created with the prescribed internet intermediary".
- **The election period (sections 32, 40).**
  Section 52(1) names section 32(1) and section 52(2) names section 40; each reads a reference to the Minister as a reference to the alternate authority during an election period.
  The decisions keep the word "Minister" and the question does not change.

## Imports and helpers

The key modules import nothing, and none calls a helper.
Where the Act calls another provision, the decision takes a plain input named in the Act's words, and that input stands for the other provision.
Only the test modules `IMPORT` their decision module (`l4 run` reads them).
`l4-ladder list` and `draw` read the eight key modules (measured 2026-12-01, below).

## What `check.sh` prints

Run in this folder on 2026-12-01 after the third pass (118 assertions in eight test modules), with the installed dev `l4` (it prints `dev` for `--version`; sha256 98a002e75e503444a6bcaf5680474b0cc66ef007b995c253c5b4aa1915a294e1, the same file as before the third pass) as `L4`.
The first run (three modules) used a dev build with sha256 247377a643a185ea8fb1dee4de9b0266621fc6df622f182a3f1e957338d66b69; the installed file now has a different sha256 (cause not looked into), and the six first-run files were run again with the current one below.
Exit status 0 on both runs (the build 98 run and the newest-main run below).
Every module has 0 errors, 0 failed and 0 refused, and every module has the same four counts on the main build.
No assertion is declared as an expected failure.

`L4=<dev l4> L4_MAIN_BUILD=98 ./check.sh` (main build 98; its sha256 is 82ea44addf093ea4dd84c4e4416184920857ca9c762c5b31feed20541c20263e):

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
pofma-s10-tests.l4                             0        12       0        0         0 |      0        12       0        0  same
pofma-s10.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s15-tests.l4                             0        11       0        0         0 |      0        11       0        0  same
pofma-s15.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s17-tests.l4                             0         9       0        0         0 |      0         9       0        0  same
pofma-s17.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s32-tests.l4                             0        15       0        0         0 |      0        15       0        0  same
pofma-s32.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s38-tests.l4                             0        15       0        0         0 |      0        15       0        0  same
pofma-s38.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s40-tests.l4                             0        15       0        0         0 |      0        15       0        0  same
pofma-s40.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s7-tests.l4                              0        23       0        0         0 |      0        23       0        0  same
pofma-s7.l4                                    0         0       0        0         0 |      0         0       0        0  same
pofma-s9-tests.l4                              0        18       0        0         0 |      0        18       0        0  same
pofma-s9.l4                                    0         0       0        0         0 |      0         0       0        0  same
TOTAL (16 modules)                             0       118       0        0           |      0       118       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

`L4=<dev l4> ./check.sh` (the newest main build that `fetch-main-l4.sh` printed on 2026-12-01; its sha256 is cfdcaff3a333b084a2d7a9dc930892eea1c155cd2d20552146dede0c1cce8527):

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
pofma-s10-tests.l4                             0        12       0        0         0 |      0        12       0        0  same
pofma-s10.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s15-tests.l4                             0        11       0        0         0 |      0        11       0        0  same
pofma-s15.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s17-tests.l4                             0         9       0        0         0 |      0         9       0        0  same
pofma-s17.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s32-tests.l4                             0        15       0        0         0 |      0        15       0        0  same
pofma-s32.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s38-tests.l4                             0        15       0        0         0 |      0        15       0        0  same
pofma-s38.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s40-tests.l4                             0        15       0        0         0 |      0        15       0        0  same
pofma-s40.l4                                   0         0       0        0         0 |      0         0       0        0  same
pofma-s7-tests.l4                              0        23       0        0         0 |      0        23       0        0  same
pofma-s7.l4                                    0         0       0        0         0 |      0         0       0        0  same
pofma-s9-tests.l4                              0        18       0        0         0 |      0        18       0        0  same
pofma-s9.l4                                    0         0       0        0         0 |      0         0       0        0  same
TOTAL (16 modules)                             0       118       0        0           |      0       118       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

`srcrefs.py` (2026-12-01, after the third pass):

```
python3 -I srcrefs.py check --refs ../../registers/source-bundle/POFMA2019.txt pofma-*.l4
srcrefs check: 701 src: lines, 126 runs, 8 locators, 0 problems
python3 -I srcrefs.py check --strict ../../registers/source-bundle/POFMA2019.txt pofma-*.l4
srcrefs check: 701 src: lines, 126 runs, 8 locators, 0 problems
```

`l4 check` with the dev `l4` printed `Check succeeded.` and nothing else for each of the eight decision modules (2026-12-01, again after the third pass), so no lint warning is on any of them; the kit's build refuses l4 warnings, and `check.sh` does not count them.

The quotation lines in the fenced blocks of this file (`N | text`) were compared with the raw line N of the deposit by script after the third pass: 182 lines, 0 mismatches.

Do the tests test anything.
Five one-token changes were made one at a time to a scratch copy of the decisions, and `check.sh` was run on each (target unstable, dev `l4`):

| change | module | assertions failed |
|---|---|---|
| the OR of "has been" and "is being" becomes AND | `pofma-s10.l4` | 4 |
| the NOT before the reasonable-excuse input is removed | `pofma-s15.l4` | 4 |
| the NOT before the section 38(2) exception is removed | `pofma-s38.l4` | 8 |
| the OR of "knows" and "has reason to believe" becomes AND | `pofma-s38.l4` | 5 |
| the AND between the two kinds of person and the consideration becomes OR | `pofma-s38.l4` | 3 |

Every change turned assertions red in the tests of the changed module and in no other module.
The scratch copy is not kept.

Second run, the same method on a scratch copy of each module, run against that module's own tests only (dev `l4`, 2026-12-01):

| change | module | assertions failed |
|---|---|---|
| the NOT before the section 7(4) exception is removed | `pofma-s7.l4` | 12 of 15 |
| the OR before the sixth listed effect becomes AND | `pofma-s7.l4` | 2 of 15 |
| the OR before "agrees to receive" becomes AND | `pofma-s9.l4` | 2 of 12 |
| the NOT before the section 9(4) exception is removed | `pofma-s9.l4` | 8 of 12 |
| the OR before the technical-possibility ground becomes AND | `pofma-s17.l4` | 3 of 6 |
| the threshold of the first count becomes 2 (AT LEAST 3 to AT LEAST 2) | `pofma-s32.l4` | 1 of 9 |
| the threshold of the second count becomes 2 | `pofma-s32.l4` | 1 of 9 |
| the OR before coordinated inauthentic behaviour becomes AND | `pofma-s40.l4` | 4 of 10 |
| the OR before the bot determination becomes AND | `pofma-s40.l4` | 4 of 10 |

Every one of the nine changes turned at least one assertion red.
The first count's threshold of `s32` is caught only by the assertion that supplies a second count larger than the first (2 and 3), because on facts the Act describes the second condition implies the first.
The scratch copies are not kept.
The counts of failed assertions in both tables were measured before the third pass and were not measured again; the denominators are the test counts of that time.

## Pictures

The decisions are named as plain questions in sentence case, in the wording of the key-provision list, because the page prints a decision's name as its card heading.

### The pictures on the committed page

The sizes here are the `decisions[].size` values of `page/pofma.manifest.json`: `s7` 2384 x 743 px, `s9` 2174 x 589 px, `s10` 1063 x 284 px, `s15` 1339 x 223 px, `s17` 559 x 455 px, `s32` 1331 x 219 px, `s38` 1898 x 324 px and `s40` 1611 x 324 px.
The label of a box is broken onto at most three lines (the manifest records `leaf_wrap` with `max_text_width` 280 and `max_lines` 3), and a long label still makes a wide box: the widest box is 937 px, the sixth listed effect of `s7`, 339 characters on three lines.
The text of every box in each light SVG of the page was compared by script with the inputs of the modules: in all eight the boxes are exactly the inputs, each of the two boxes of `s32` with "AT LEAST 3" after its input.
`s7` draws as: the act, the belief about falsity, six stacked beliefs, and a dotted NOT frame around four stacked services.
`s9` draws as: three stacked verbs, the inducement or reward, the knowing, the use in fact, and a dotted NOT frame around four stacked services.
`s10` has four boxes (the two "communicated" boxes stacked as an OR), `s15` four boxes with a NOT mark over the last, and `s38` six boxes, with a dotted NOT frame around "(service provider OR digital advertising intermediary) AND consideration".
`s17` draws as four stacked boxes in one OR; the tool merges the inner OR of ground (b) with the outer OR, so the grouping of "(b) is not a statement of fact, or is a true statement of fact" is not shown.
`s32` draws as two boxes in a row, each ending in "AT LEAST 3", so the thresholds read from the picture.
`s40` draws as the account, two stacked alternatives, two stacked determinations and the opinion, in a row.

### The first drawings (2026-12-01)

What follows was done or measured on 2026-12-01 with the renderer of that time, which kept each label on one line; none of the sizes below is that of a picture on the committed page.
`l4-ladder list` printed exactly one decision for each key module, and `draw` wrote the pictures (light and dark SVG, a small page, a manifest) with the dev `jl4-lsp` (measured 2026-12-01).
Sizes as drawn: `s10` 1832 x 245 px; `s15` 1927 x 204 px; `s38` 3787 x 301 px.
The width followed the length of the Act's words in the labels.
Of those three, `s38` was the widest because inputs 2 and 3 carry the whole of "supports, helps or promotes the communication of false statements of fact in Singapore on a declared online location"; they cannot be shortened without dropping words of the Act, and fork F-POFMA-06 reading B would add a leaf and not shorten them.
The text of every box was extracted from the light SVG of each picture and compared with the inputs, and each light SVG was rendered to an image and looked at (`s10` and `s15` whole; `s38` right half, from 1887 px; its left half, which holds inputs 1 to 3, by extracted text only).

Second run (2026-12-01, the dev `jl4-lsp`, run under the machine's one-language-server lock): `l4-ladder list` printed exactly one decision for each of the five new modules, and `draw` wrote each picture.
Sizes as drawn: `s7` 5669 x 508 px; `s9` 4557 x 432 px; `s17` 810 x 376 px; `s32` 3291 x 180 px; `s40` 3524 x 245 px.
The text of every box in each light SVG was extracted and compared with the inputs of the module (for `s32` with the input and the words "AT LEAST 3"): in each of the five, the boxes were exactly the inputs, and `s7` and `s9` carried a NOT mark.
Each light SVG was rendered to an image and looked at (the wide ones scaled to 2,800 px, so their small text was read from the extracted text and not from the image).
`s7` was the widest by far: the column of six effects was as wide as its longest label, the sixth effect, 339 characters, and the act, the belief about falsity, the column of effects and the NOT frame stood in a row.
The six effects are one stacked OR, so they added height and not length, and the width came from the labels of the Act.
A first form of `s32` that put each comparison in a helper rule was drawn too, and read "OF n" at the end of each box; it was dropped.

Third pass (2026-12-01): the three renamed questions (`s7`, `s9`, `s17`) are headings and changed no picture; the sizes were read again from the page as then rebuilt: `s7` 5669 x 508 px, `s9` 4557 x 432 px, `s10` 1832 x 245 px, `s15` 1927 x 204 px, `s17` 810 x 376 px, `s32` 3291 x 180 px, `s38` 3787 x 301 px and `s40` 3524 x 245 px (the same sizes as in the earlier runs).
`ladder/build.sh` listed all eight decisions and built the page with no refusal.

## Target compiler

The target is `main`, build 98 or later, because the brief names it and `dialects.md` (`skills/writing-l4-rules/references/dialects.md` in the l4-ide checkout) makes `main` the default.
`l4 --version` on the dev build prints `dev`; the two main builds run are `1.6.98 (main, 7689b0d, 2026-10-19)` and `1.6.112 (main, e4f4bf3, 2026-11-18)`.
The decision modules use only `GIVEN`, `GIVETH A BOOLEAN`, `DECIDE ... IF`, `AND`, `OR`, `NOT`, `@ref` and `@desc`; `pofma-s32.l4` also has two `NUMBER` inputs and `AT LEAST`; the test modules add `IMPORT`, `WITH` and `#ASSERT`.
Every `NOT` is either a single input that ends its chain (`s15`) or is followed by a bracket (`s38`, `s7` and `s9`), so `main` and `unstable` read it the same (`dialects.md`, the row on `NOT a AND b`).

## In-force statement

The deposit is the 2020 Revised Edition:

```
5 | 2020 REVISED EDITION
7 | This revised edition incorporates all amendments up to and
8 | including 1 December 2021 and comes into operation on 31 December 2021.
```

Its metadata says retrieved 2026-10-01, "Current version as at 01 Oct 2026", and lists two historical versions, 2 October 2019 and 2 January 2021 (`POFMA2019.meta.json`; not checked against Singapore Statutes Online).
The Act is dated 2 October 2019 under its long title; its Legislative History, which says "It is not part of the Act.", gives the commencement of Act 18 of 2019 and of the amending Act 40 of 2019:

```
195 | [2 October 2019]
3399 | Commencement : 2 October 2019
3415 | Commencement : 2 January 2021 (section 28(1) read
3416 | with item 128 of the Schedule)
```

Re-checked on 2026-12-01 by script on the deposit:

- 37 lines carry the annotation `[40/2019]`, in sections 2, 15, 17, 27, 29, 35, 42 and 44.
  Of the eight provisions encoded here, sections 15 and 17 carry it: line 1014, after section 15(2), and lines 1062, 1070, 1076, 1082, 1102, 1110, 1117 and 1124, after section 17(1) to (8) (the encoded subsections (4) and (5) are followed by lines 1082 and 1102).
  The deposit does not say which words of sections 15 and 17 were amended; the annotation follows the provision it marks.
  Sections 7, 9, 10, 32, 38 and 40 carry no annotation: no annotation line falls within lines 539 to 752, 789 to 803, 1724 to 1886, 2197 to 2229 or 2251 to 2337 (checked by script on 2026-12-01).
- 0 lines of the deposit contain "not yet", "yet to", "not in force", "not in operation", "future version" or "will come into".
  So the deposit has no marker or sentence saying that a provision is not yet in operation.
  That rests on the deposit alone.

Checked in an earlier read of the Act (2026-12-01 Singapore time), not repeated by this encoder:

- The deposit shows the whole Act in operation from 2 October 2019, with one later date, 2 January 2021, for the amendments made by Act 40 of 2019 to eight sections.
  It shows no Part-by-Part or section-by-section staging, and no commencement table.
- A current text of the Act held in the lawplain corpus agreed with the deposit in all 62 sections after typographic normalisation (16,659 words); the Schedule was not compared.
  Agreement shows the two copies agree; it does not show the text is current at Singapore Statutes Online today.
- Singapore Statutes Online was not reachable then: a direct request was answered with a bot challenge and no content.
  This encoder did not try it.
- Two instruments are named only by number and title: S 662/2019, the Protection from Online Falsehoods and Manipulation Regulations 2019, and S 663/2019, an Order under section 61.
  The regulations were amended after the revised edition's date, so a later encoding that fixes a prescribed input needs them as at the date it is meant to speak.

Plainly not checked:

- Whether any amendment took effect between the deposit's retrieval date (2026-10-01) and 2026-12-01.
- The regulations and orders made under the Act, including the means of service under section 14.
- Singapore Statutes Online itself.

## Open questions

1. Forks F-POFMA-01 to F-POFMA-21: each is decided by Claude 2026-12-01, pending Meng's review.
   F-POFMA-06, F-POFMA-09, F-POFMA-10, F-POFMA-11, F-POFMA-15 and F-POFMA-18 would change the number of leaves under reading B; the others change what an input means, or what a FALSE answer means.
2. Section 10 and the election period: whether a later page should show "the Minister" or "the alternate authority" in the picture (section 52(2)).
   The decision keeps the Minister and carries the substitution in a comment.
3. Whether the other key provisions should use the same wording for "false statement of fact" and "communicated in Singapore" as `s10` does, so that a later helper can be shared.
4. The pictures on the committed page are 559 to 2,384 px wide, with each label on at most three lines.
   Whether to shorten the two long section 38 labels, and the six long section 7 labels (the longest is 339 characters), at the cost of the Act's words is a choice not taken here.
   A helper rule for the six effects would draw as one box with its arguments in the label; it was not tried for `s7`.
5. The independent test pass has not been run; the expected values here are the encoder's, from the Act's words.
6. The regulations under the Act, including the means of service (section 14) and the list of prescribed internet intermediaries (section 40), were not read.
7. `s7` and `s38` draw "knowing or having reason to believe" differently (F-POFMA-10): whether to align them.
8. `s17` is the closed list of grounds only; whether a later pass should add the gate to the court as a second decision (`s17-appeal`, deferred) and show the two as one picture.
9. `s32` takes two numbers; whether a boolean form (two yes or no facts, as the key-provision list proposed) reads better to the intended audience.

## Whole-Act coverage

The table has one row for each of the 62 numbered sections and the Schedule, in the Act's order, from a whole-Act table made on 2026-12-01 by reading the deposit.
Eight rows are encoded now (sections 7, 9, 10, 15, 17, 32, 38 and 40; section 17 is encoded in part, subsections (4) and (5)); four rows (sections 8, 29, 36 and 58) and the first half of section 17 (`s17-appeal`) read `deferred: key provision considered, not in the first eight`; the rest keep their earlier disposition, `deferred` or `inert`.
Word counts and deposit line numbers are as that table gave them; the build of this file checked that the heading of each row is on the line given or within the three lines after it (the Schedule's heading follows its title), and that there are 63 rows.

| ref | part | heading | deposit line | words | status | reason or coverage |
|---|---|---|---|---|---|---|
| s 1 | Pt 1 Preliminary | Short title | 201 | 13 | inert | short title |
| s 2 | Pt 1 Preliminary | General interpretation | 206 | 1042 | inert | definitions and interpretation; the s 2(2) tests for a statement of fact and a false statement are used as helpers by the key provisions |
| s 3 | Pt 1 Preliminary | Meaning of “communicate” | 443 | 101 | inert | interpretation: meaning of "communicated in Singapore" (a channel test: internet; MMS or SMS in Part 2 only); used as a helper by ss 7, 10 and 20 |
| s 4 | Pt 1 Preliminary | Meaning of “in the public interest” | 460 | 175 | inert | interpretation: meaning of "in the public interest", a non-exhaustive list of six interests ("without limiting the generality"), so the text does not decide a negative answer; not a plain yes/no |
| s 5 | Pt 1 Preliminary | Purpose of Act | 496 | 100 | inert | purpose of the Act |
| s 6 | Pt 1 Preliminary | Appointment of Competent Authority | 516 | 57 | deferred | Minister may appoint a statutory board or office-holder as Competent Authority; administrative appointment |
| s 7 | Pt 2 Prohibition of Communication of False... | Communication of false statements of fact in Singapore | 539 | 375 | encoded | key provision `s7`: section 7(1), the offence sentence in (2) and the exception in (4), in `pofma-s7.l4` and `pofma-s7-tests.l4`; the penalties in (2) and (3) are not encoded; what it covers: offence of communicating a false statement of fact with knowledge or reason to believe it is false and likely to cause a listed harm; proposed s7 |
| s 8 | Pt 2 Prohibition of Communication of False... | Making or altering bots for communication of false statements of fact in Singapore | 617 | 311 | deferred: key provision considered, not in the first eight | offence of making or altering a bot with intent to communicate, or enable communication of, a false statement of fact; proposed s8 |
| s 9 | Pt 2 Prohibition of Communication of False... | Providing services for communication of false statements of fact in Singapore | 683 | 568 | encoded | key provision `s9`: section 9(1) and (4), in `pofma-s9.l4` and `pofma-s9-tests.l4`; the penalties in (2) and (3) and the orders in (5) to (7) are not encoded; what it covers: offence of taking a benefit for a service known to be used to communicate false statements, if the service is in fact used; proposed s9 |
| s 10 | Pt 3 Directions Dealing with Communication in... | Conditions for issue of Part 3 Directions | 789 | 95 | encoded | key provision `s10`: section 10(1) and (2), in `pofma-s10.l4` and `pofma-s10-tests.l4`; the content of the Directions (sections 11 and 12), to whom one may be issued, and the election-period substitution (section 52(2)) are not conditions of the decision |
| s 11 | Pt 3 Directions Dealing with Communication in... | Correction Direction | 805 | 324 | deferred | content of a Correction Direction (form, place and manner of the correction notice); the recipient test in (1), (4), (5)(b) is noted under s10 |
| s 12 | Pt 3 Directions Dealing with Communication in... | Stop Communication Direction | 869 | 332 | deferred | content of a Stop Communication Direction (stop, similar statements, Gazette notice); the recipient test in (1), (4), (7)(c) is noted under s10 |
| s 13 | Pt 3 Directions Dealing with Communication in... | Provisions applicable to all Part 3 Directions | 940 | 169 | deferred | reach, identification, form, duration and cost of Part 3 Directions; procedural |
| s 14 | Pt 3 Directions Dealing with Communication in... | Service of Part 3 Directions | 971 | 52 | deferred | service of Part 3 Directions by prescribed means; procedural |
| s 15 | Pt 3 Directions Dealing with Communication in... | Non-compliance with Part 3 Direction an offence | 989 | 230 | encoded | key provision `s15`: section 15(1) and (2), in `pofma-s15.l4` and `pofma-s15-tests.l4`; the penalties in (1)(a) and (b) and the protection in (3) are not encoded |
| s 16 | Pt 3 Directions Dealing with Communication in... | Access blocking order | 1022 | 214 | deferred | access blocking order after non-compliance with a Part 3 Direction: three conditions, then the Minister may direct IMDA; one of a family of access-blocking provisions (ss 16, 28, 33, 43, 54), shape repeats |
| s 17 | Pt 3 Directions Dealing with Communication in... | Appeals to General Division of High Court | 1057 | 386 | encoded (`s17`, subsections (4) and (5)); deferred: key provision considered, not in the first eight (`s17-appeal`, subsections (1) to (3)) | key provision `s17-grounds`: section 17(4) and (5), in `pofma-s17.l4` and `pofma-s17-tests.l4`; subsections (1) to (3) (the gate to the court, `s17-appeal`) and (6) to (9) are not encoded; what the row covers: appeal against a Part 3 Direction: who may appeal and the precondition in (1)-(3), the court's power in (4), and the closed list of grounds in (5); proposed s17-appeal and s17-grounds |
| s 18 | Pt 3 Directions Dealing with Communication in... | Other causes of action not affected | 1131 | 74 | deferred | saving provision: a Part 3 Direction does not affect other actions or prosecution; no test |
| s 19 | Pt 3 Directions Dealing with Communication in... | Variation or cancellation of Part 3 Direction | 1145 | 173 | deferred | Minister may vary or cancel a Part 3 Direction on own initiative or on application; the application route is the precondition read by s17-appeal |
| s 20 | Pt 4 Directions to Internet Intermediaries and... | Conditions for issue of Part 4 Directions | 1177 | 108 | deferred | conditions for issue of Part 4 Directions: the same two conditions as s 10 applied to subject material; parallel to key s10 |
| s 21 | Pt 4 Directions to Internet Intermediaries and... | Targeted Correction Direction | 1201 | 338 | deferred | content of a Targeted Correction Direction to an internet intermediary; extra requirements for prescribed intermediaries |
| s 22 | Pt 4 Directions to Internet Intermediaries and... | Disabling Direction | 1257 | 215 | deferred | content of a Disabling Direction to an internet intermediary; Gazette notice |
| s 23 | Pt 4 Directions to Internet Intermediaries and... | General Correction Direction | 1300 | 294 | deferred | General Correction Direction: list of five kinds of recipient and the act each must do; a list with no test |
| s 24 | Pt 4 Directions to Internet Intermediaries and... | Correction notices must be easily perceived | 1356 | 382 | deferred | "easily perceived" test for correction notices (four limbs and a prescribed-measures shortcut); Part 4 only and every limb is a judgment; considered, left out |
| s 25 | Pt 4 Directions to Internet Intermediaries and... | Provisions applicable to all Part 4 Directions and Remedial Orders | 1423 | 226 | deferred | reach, identification, duration and cost of Part 4 Directions; civil action to recover compliance costs from the author in (6)-(7) |
| s 26 | Pt 4 Directions to Internet Intermediaries and... | Service of Part 4 Directions and Remedial Orders | 1459 | 61 | deferred | service of Part 4 Directions and Remedial Orders by prescribed means; procedural |
| s 27 | Pt 4 Directions to Internet Intermediaries and... | Non-compliance with Part 4 Direction or Remedial Order an offence | 1470 | 375 | deferred | offence of failing without reasonable excuse to comply with a Part 4 Direction; same shape as s 15 plus factors the court must consider and a continuing-offence fine |
| s 28 | Pt 4 Directions to Internet Intermediaries and... | Access blocking order | 1531 | 219 | deferred | access blocking order after an internet intermediary fails to comply with a Part 4 Direction; same shape as s 16 |
| s 29 | Pt 4 Directions to Internet Intermediaries and... | Appeals to General Division of High Court | 1567 | 496 | deferred: key provision considered, not in the first eight | appeal against a Part 4 Direction: closed lists of grounds that differ by kind of appellant and kind of Direction; proposed s29 |
| s 30 | Pt 4 Directions to Internet Intermediaries and... | Other causes of action not affected | 1664 | 77 | deferred | saving provision for Part 4; no test |
| s 31 | Pt 4 Directions to Internet Intermediaries and... | Variation or cancellation of Part 4 Direction or Remedial Order | 1674 | 243 | deferred | Minister may vary or cancel a Part 4 Direction or Remedial Order on own initiative or on application |
| s 32 | Pt 5 Declaration of Online Locations | Declared online locations | 1724 | 855 | encoded | key provision `s32`: section 32(1), (2) and (12)(a), in `pofma-s32.l4` and `pofma-s32-tests.l4`; what a Declaration must contain, its expiry, and its suspension, variation or cancellation (sections 32(3), (4), (8) to (10)) are not encoded; what it covers: Minister may declare an online location: threshold of three different statements under active Directions, three of them first communicated within six months; proposed s32 |
| s 33 | Pt 5 Declaration of Online Locations | Access blocking order | 1887 | 298 | deferred | access blocking order for a declared online location: two applicability limbs (paid content after prescribed period; unmet notice requirement) plus Minister satisfied; family of access-blocking provisions |
| s 34 | Pt 5 Declaration of Online Locations | Order to internet intermediary to disable access to declared online location | 1936 | 358 | deferred | order to an internet intermediary to disable access to a declared online location: two limbs sharing two further conditions; offence for non-compliance; family of access-blocking provisions |
| s 35 | Pt 5 Declaration of Online Locations | Appeals to General Division of High Court | 1994 | 304 | deferred | appeal against a Declaration: precondition and a single ground (s 32(1)(a) or (b) not satisfied); parallel to s17-appeal |
| s 36 | Pt 5 Declaration of Online Locations | Deriving benefit from operating declared online location | 2055 | 408 | deferred: key provision considered, not in the first eight | offence of soliciting, receiving or agreeing to receive a benefit for operating a declared online location, with exception in (7) and defence in (3); proposed s36 |
| s 37 | Pt 5 Declaration of Online Locations | Certain persons must not communicate in Singapore paid content on declared online locations, etc. | 2126 | 495 | deferred | duties of service providers and advertising intermediaries to take reasonable steps about paid content on declared online locations, with offence and defence; turns on a prescribed period and prescribed steps in regulations |
| s 38 | Pt 5 Declaration of Online Locations | Prohibition on providing financial support to declared online locations | 2197 | 160 | encoded | key provision `s38`: section 38(1) to (4), in `pofma-s38.l4` and `pofma-s38-tests.l4`; the penalties in (3)(a) and (b) are not encoded; section 39 is deferred |
| s 39 | Pt 5 Declaration of Online Locations | Sections 36, 37 and 38 have effect despite other laws, etc. | 2231 | 112 | deferred | ss 36-38 apply despite contract or other duty; protection for acts done in good faith; no test |
| s 40 | Pt 6 Directions to Counteract Inauthentic Online... | Account Restriction Direction | 2251 | 402 | encoded | key provision `s40`: section 40(1) and (2), in `pofma-s40.l4` and `pofma-s40-tests.l4`; the duration, factors and content of the Direction (section 40(3) to (8)) are not encoded; what it covers: conditions for an Account Restriction Direction (account with prescribed intermediary; false statement or coordinated inauthentic behaviour; determination of inauthentic account or bot; public interest opinion); proposed s40 |
| s 41 | Pt 6 Directions to Counteract Inauthentic Online... | Service of Account Restriction Directions | 2339 | 52 | deferred | service of Account Restriction Directions by prescribed means; procedural |
| s 42 | Pt 6 Directions to Counteract Inauthentic Online... | Non-compliance with Account Restriction Direction an offence | 2351 | 336 | deferred | offence of failing without reasonable excuse to comply with an Account Restriction Direction; same shape as s 15 plus factors the court must consider |
| s 43 | Pt 6 Directions to Counteract Inauthentic Online... | Access blocking order | 2408 | 255 | deferred | access blocking order after an intermediary fails to comply with an Account Restriction Direction; same family as s 16 |
| s 44 | Pt 6 Directions to Counteract Inauthentic Online... | Appeals to General Division of High Court | 2453 | 566 | deferred | appeal against an Account Restriction Direction: closed lists of grounds by appellant; parallel to s29 |
| s 45 | Pt 6 Directions to Counteract Inauthentic Online... | Other causes of action not affected | 2573 | 74 | deferred | saving provision for Account Restriction Directions; no test |
| s 46 | Pt 6 Directions to Counteract Inauthentic Online... | Variation or cancellation of Account Restriction Direction | 2582 | 164 | deferred | Minister may vary or cancel an Account Restriction Direction on own initiative or on application |
| s 47 | Pt 7 Other Measures | Prescribed digital advertising intermediary or internet intermediary to disable access in Singapore to certain paid content | 2623 | 252 | deferred | duty and offence for prescribed advertising or internet intermediaries not to facilitate paid content promoting a location with a Part 3 or Part 4 Direction; turns on prescribed steps in regulations |
| s 48 | Pt 7 Other Measures | Codes of practice | 2665 | 855 | deferred | Competent Authority may issue codes of practice; lists what a code may require; no test |
| s 49 | Pt 7 Other Measures | Appeals to Minister | 2827 | 286 | deferred | appeal to the Minister by an intermediary against a code, within 14 days; procedural |
| s 50 | Pt 7 Other Measures | Notice requiring compliance | 2878 | 254 | deferred | notice requiring compliance with a code, and offence of failing to comply with the notice |
| s 51 | Pt 7 Other Measures | Code of practice and section 50 notice have effect despite other laws, etc. | 2923 | 146 | deferred | codes and notices apply despite confidentiality or contract duties; protection for acts done in good faith; no test |
| s 52 | Pt 8 Alternate Authority for Election Period and... | Alternate authority for election period | 2952 | 243 | deferred | during a general-election period, references to the Minister in listed sections are read as the alternate authority; mapping provision |
| s 53 | Pt 8 Alternate Authority for Election Period and... | Alternate authority for other periods | 2993 | 77 | deferred | alternate authority for other specified periods; applies s 52 with changes |
| s 54 | Pt 9 Miscellaneous | Direction to appoint representative to accept service and access blocking order | 3019 | 414 | deferred | Minister may direct a prescribed-size service to appoint a local representative and may order access blocking on non-compliance; criteria are in regulations |
| s 55 | Pt 9 Miscellaneous | Appointment of authorised officers | 3083 | 160 | deferred | appointment of authorised officers; administrative |
| s 56 | Pt 9 Miscellaneous | Powers of enforcement | 3117 | 49 | deferred | Minister may authorise officers to use listed Criminal Procedure Code police powers |
| s 57 | Pt 9 Miscellaneous | Composition of offences | 3125 | 94 | deferred | compounding of prescribed offences for up to half the maximum fine; which offences are compoundable is in regulations |
| s 58 | Pt 9 Miscellaneous | Offences by corporations | 3140 | 478 | deferred: key provision considered, not in the first eight | personal liability of an officer or manager where a corporation commits a Part 2 offence; proposed s58 |
| s 59 | Pt 9 Miscellaneous | Offences by unincorporated associations or partnerships | 3236 | 528 | deferred | same shape as s 58 for unincorporated associations and partnerships |
| s 60 | Pt 9 Miscellaneous | Jurisdiction of courts | 3342 | 81 | deferred | offences committed outside Singapore may be dealt with as if inside; District and Magistrate's Courts may try offences under the Act |
| s 61 | Pt 9 Miscellaneous | General exemption | 3353 | 22 | deferred | Minister may exempt any person or class from any provision by Gazette order; power |
| s 62 | Pt 9 Miscellaneous | Regulations | 3358 | 21 | deferred | power to make regulations |
| Schedule | Schedule | Applicable Provisions of Criminal Procedure Code 2010 | 3367 | 37 | deferred | list of seven Criminal Procedure Code 2010 provisions that s 56 makes applicable; a list with no logic |

## Files

- Decisions: `pofma-s7.l4`, `pofma-s9.l4`, `pofma-s10.l4`, `pofma-s15.l4`, `pofma-s17.l4`, `pofma-s32.l4`, `pofma-s38.l4`, `pofma-s40.l4`.
- Tests: `pofma-s7-tests.l4`, `pofma-s9-tests.l4`, `pofma-s10-tests.l4`, `pofma-s15-tests.l4`, `pofma-s17-tests.l4`, `pofma-s32-tests.l4`, `pofma-s38-tests.l4`, `pofma-s40-tests.l4`.
- Scripts and metadata: `check.sh`, `fetch-main-l4.sh`, `srcrefs.py`, `encoding.json`, `SOURCE-LICENSE.md`.
- The picture build: `ladder/` (`decisions.json`, `hand-fixes.md`, `build.sh`, `make-recipe.py`, `make-recipe-md.py`, `recipe.md`, `recipe.pinned.json`) and `page/` (`pofma.html`, its manifest and its receipts).
  `ladder/build.sh` makes `page/` from the eight key modules, `ladder/decisions.json` and the deposited text.
