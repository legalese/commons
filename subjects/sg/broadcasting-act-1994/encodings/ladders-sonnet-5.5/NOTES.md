# Broadcasting Act 1994 (Singapore): key provisions drawn as ladder diagrams

Row `ladders-sonnet-5.5` of the subject `sg/broadcasting-act-1994`.
Status: **draft**.
Not reviewed: no lawyer and no domain expert has read this encoding against the text.
It describes what the Act says and takes no view on whether the rules are wise or right.
Written on 2026-12-01 by Claude Sonnet 5.5 (`claude-sonnet-5-5`), in two runs on the same day: the first encoded three keys (sections 8, 12 and 48) and the second added five (sections 20, 45E, 45H, 30 and 31), each from the key-provision list and coverage table of an earlier pass that read the same deposited text.
A third pass on the same day fixed the points that an independent review raised; "Changes after the independent review" below lists what changed.
Every reading that the text leaves open is recorded below as "reading A / reading B" and is "decided by Claude 2026-12-01, pending Meng's review".
The older rows of this subject (`legalese-sonnet-5.5`, `naive-2026-10`, `unstable-multitemporal-2026-11`) were read and are not edited.
Nothing here is imported from them: the eight decision modules import nothing at all, and each test module imports only its own decision module.

The key-provision list, the coverage list and the in-force note named below were drawn up before the encoding; they are not kept in this folder, and what this file takes from them is stated where it is used.

## Seat

The repository's `CLAUDE.md` rules (2026-10-18) that every encoding is written from the seat of the individual to whom the law is applied, and gives officials no seat.
This row draws key provisions for illustration as ladder diagrams, and 2 of its 9 drawn decisions (`s12`, `s45h`) are put from the side of the court, a Minister, the Authority, the Commissioner, a Tribunal or an officer, which the seat rule gives no seat.
The other decisions are put from the side of the person the Act applies to.
No seat layer is written for the official-side decisions.
That departs from the ruling for those decisions: decided by Claude 2026-12-01, pending Meng's review.

## Scope: eight of fourteen key provisions

A ladder diagram draws one yes/no decision as a circuit of plain-language conditions joined by AND, OR and NOT.
So each key provision is one rule declared `GIVETH A BOOLEAN`, and every input is a plain yes/no fact.
The older row answers `MAYBE BOOLEAN` (a third answer, "the deposited text does not say"), and a rule that can give that answer is not drawn.
Eight of the key-provision list's fourteen key provisions are encoded: three in the first run (sections 8, 12 and 48) and five in the second (sections 20, 45E, 45H, 30 and 31).

| key | module | tests | the question, in the Act's words | why it is a key provision |
| --- | --- | --- | --- | --- |
| s 8(1) | `ba-s8.l4` | `ba-s8-tests.l4` | Does the person contravene section 8(1) by providing a licensable broadcasting service in or from Singapore without a broadcasting licence? | it fixes who must hold a broadcasting licence, and it shows AND, OR and NOT in one sentence |
| s 48 | `ba-s48.l4` | `ba-s48-tests.l4` | Is the person guilty of an offence under section 48(3) by contravening section 48(1) or (2)? | the Act's offence about decoders and encrypted programmes: two parallel limbs under one penalty |
| s 12(1) | `ba-s12.l4` | `ba-s12-tests.l4` | May the Authority cancel or suspend the licence, or require the payment of a fine, under section 12(1)? | the Authority's power against a licensee: four grounds a reader can tick one by one |
| s 20(1) | `ba-s20.l4` | `ba-s20-tests.l4` | Is the person’s dealing with broadcasting apparatus a contravention of section 20(1)? | the Act's licence rule for broadcasting apparatus: three kinds of dealing, and four things that take a dealing out of the rule |
| s 45E(1) | `ba-s45e.l4` | `ba-s45e-tests.l4` | Does the provider commit the offence in section 45E(1) of not stopping egregious content? | the Act's offence for content on online communication services: six elements as the section lists them, one of which is a direction given and not complied with |
| s 45G | `ba-s45e.l4` (a second decision in the same module) | `ba-s45e-tests.l4` | Does the person charged have the defence in section 45G to a prosecution for an offence against section 45E(1)? | the defence to the section 45E offence, which the person charged must prove; drawn on its own (fork F-LB-10) |
| s 45H(1) | `ba-s45h.l4` | `ba-s45h-tests.l4` | May the Authority give the provider a section 45H direction about egregious content? | the Authority's step on which the section 45E offence depends, with the limits the Act puts on a direction |
| s 30(2) | `ba-s30.l4` | `ba-s30-tests.l4` | Is the conduct an offence under section 30(2) (supporting a proscribed foreign broadcasting service)? | the Act's offence about a proscribed foreign broadcasting service: two gates and a list of seven acts |
| s 31(5) | `ba-s31.l4` | `ba-s31-tests.l4` | Is the person guilty of an offence under section 31(5) in relation to a declared foreign broadcasting service? | the Act's offence of rebroadcasting a declared foreign broadcasting service without approval, or breaking a condition of an approval |

Each key decision is named as a plain question in sentence case, and TRUE is the answer yes.
The key-provision list ranked the fourteen; the eight encoded are its ranks 1 to 7 and 10.
Its ranks 8 and 9 (s 45N and s 3) are deferred, and s 31 (rank 10) is encoded; the key-provision list's demonstration list ends "The fourth and fifth, if the page has room: s45E ... and s31 (4 leaves, the smallest)".
The first run encoded section 48 in place of section 20, which the second run then added.
The other six proposed keys read `deferred: key provision considered, not in the first eight` in the coverage table: s 3, s 16, s 36, s 44, s 45N and s 56.
Also considered, and not encoded: s 3 (the Minister's directions to the Authority or a licensee), s 16 (broadcasting a programme the Authority has prohibited), s 36 (control of a broadcasting company by a 12% or indirect controller), s 44 (a company owned or controlled by a foreign source), s 45N (regulatory action against a provider of a regulated online communication service) and s 56 (an officer's liability for an offence committed by a body corporate).
No helper rule is used: each key is one decision in its own module, and its test module imports it.
The one extra decision is the defence in section 45G, which is a decision of its own in `ba-s45e.l4` and is called by no other rule, so the eight modules hold nine decisions and `l4-ladder list` shows nine.

## What each decision's inputs are

Every input is a `BOOLEAN` named in the Act's words, and every one is a fact the reader supplies.

**`ba-s8.l4`** has seven inputs: the service is specified in the Second Schedule; the service is a delivery system that would count only because facilities or expertise are provided; the service is, or has ever been, an online communication service; the person provides the service in or from Singapore; the person holds a licence under section 8 for the provision of the service; the person holds a licence under section 9 (a class licence) that covers the service; an order of the Minister under section 60(b) exempts the person from section 8(1).
Its shape is: Schedule AND NOT delivery-system AND NOT online-communication-service AND in-or-from-Singapore AND NOT (section 8 licence OR section 9 licence) AND NOT exemption.
Three dependencies sit outside section 8 and are taken as ONE plain input each: the Second Schedule's list of twenty kinds of service (input 1, not drawn one by one), whether a class licence determined under section 9 covers the service (input 6, because a class licence is set by Gazette notification and not by this Act), and whether an exemption order applies (input 7, because it is a Gazette order).

**`ba-s12.l4`** has nine inputs, each worded as the Authority being satisfied of the ground: a condition of the licence; a relevant Code of Practice; a provision of the Act or the regulations; a direction of the Minister or the Authority; liquidation; assignment to, or composition with, creditors; the public interest; the security of Singapore; and, as the one input that is not the Authority's satisfaction, that the liquidation was for the purpose of amalgamation or reconstruction.
Its shape is a flat OR of eight branches, one of which is (liquidation AND NOT amalgamation-or-reconstruction).
The Authority's satisfaction, the public interest and the security of Singapore are judgments the section leaves to the Authority: each is a supplied fact.
The second input's "Code of Practice" has the meaning section 12(3) gives for the section, which includes a code issued under two other Acts (see "Cases the text does not decide").
What the Authority does next (cancel, suspend, fine, or either and a fine), the written notice, the absence of compensation and the appeal in section 12(2) are not part of the yes/no.

**`ba-s48.l4`** has six inputs: the person does one of the nine acts section 48(1) lists with the decoder (one input, worded as the subsection lists them); the decoder is an unauthorised decoder; the person knows it is; the person wilfully receives or rebroadcasts an encrypted programme; the programme has been decoded; the decoding was with the authorisation of the lawful provider.
Its shape is (acts AND unauthorised-decoder AND knows) OR (wilful-reception AND decoded AND NOT authorised-by-the-lawful-provider).
The meanings in section 48(5) of "decoder", "lawful provider" and "unauthorised decoder" are quoted in the module and are not drawn: "unauthorised decoder" is one input and "the lawful provider" sits inside the wording of one.
Knowledge and wilfulness are mental states, supplied as facts.

**`ba-s20.l4`** has nine inputs: the thing is broadcasting apparatus; the person installs it in any place, or on board any ship, aircraft or vehicle registered in Singapore; the person imports, offers for sale, sells or has in possession with a view to sale; the person operates or has it on premises in Singapore owned or occupied by the person; broadcasting services are received on or by it; the person acts under and in accordance with a licence granted under section 20; the person works it in the course of duty as a member of the Singapore Armed Forces, the Singapore Police Force, the Vigilante Corps or the Singapore Civil Defence Force; the Authority has exempted the person, or the apparatus or its class, from section 20(1); an order of the Minister under section 60(b) exempts the person from section 20(1).
Its shape is apparatus AND (install OR sale OR (operate-or-have-on-premises AND services-received)) AND NOT (licence OR duty OR Authority-exemption OR Ministerial-order).
Three inputs depend on something outside the wording of section 20 and are taken as ONE plain input each: "broadcasting apparatus" (the section 2(1) definition and the First Schedule's list, which the Minister may amend by notification under section 65(1)), whether the Authority has exempted the person or the apparatus under section 20(4) (an act of record that is not read here), and whether an order under section 60(b) exempts the person (a Gazette order).
The penalty in section 47 and the terms of a licence in section 20(2) are not part of the yes/no.

**`ba-s45e.l4`** has two decisions.
The first, the offence in section 45E(1), has six inputs, one for each of paragraphs (a), (b), (c), (d)(i), (d)(ii) and (e): the person provides an online communication service with a Singapore end-user link; the service provides or can be used to access content on it; the content is egregious content; the person knows, or ought reasonably to know, that the service provides or can be used to access that content; the person knows, or ought reasonably to know, that the content is egregious content; the person fails in the person's duty under section 45J to comply with a section 45H direction given to the person in relation to that content.
Its shape is a flat AND of the six.
The second, the defence in section 45G, has two inputs, each worded as what the person charged proves on a balance of probabilities: that it was not reasonably practicable to do more than what was in fact done to satisfy the duty in section 45J, and that there was no better practicable means than was in fact used.
Its shape is the two joined by AND.
"Egregious content" is ONE plain input: section 45D(1) lists eight kinds joined by "or" (the last being content prescribed by Part 10A regulations) and several of them turn on a judgment; the section is quoted in the module and is not drawn.
"Ought reasonably to know" is a judgment left to the court and is a supplied fact.
That a section 45H direction was given and that the duty in section 45J was failed are one input (the sixth).
The sixth input repeats the words of paragraph (e), and how paragraph (e) and the section 45G defence fit together is fork F-LB-15.
The first input is read with section 45T(4), section 45R(3) and section 2D (see "Cases the text does not decide").
The penalty in section 45E(2) is not part of the yes/no, and section 45E(3) (it is immaterial where the service is provided from) needs no input.

**`ba-s45h.l4`** has five inputs: the Authority is satisfied that egregious content is being provided on an online communication service with a Singapore end-user link; the Authority is satisfied that Singapore end-users of the service can access the egregious content; a requirement in section 45H(1)(c)(ii) requires the doing of any thing with respect to the provision of an online communication service to the whole or part of any area in Singapore; a requirement in section 45H(1)(c) relates to user-generated content that is communication between 2 or more end-users of a private or domestic nature; the egregious content is identified by the Authority in the direction, so far as is reasonably practicable, in a way that is sufficient to enable the provider to comply.
Its shape is satisfaction (a) AND satisfaction (b) AND NOT area limit AND NOT private-communication limit AND identified.
The Authority's satisfaction is a judgment left to it and is a supplied fact.
The last three inputs are conditions on the direction and not on the Authority's satisfaction, so the decision answers whether the Authority may give this direction (fork F-LB-12).
The decision answers for one proposed direction: a FALSE says that this direction, as framed, may not be given, and does not say that the Authority may give the provider no direction.
The first two inputs are answered without persons whom section 45R(3) disregards as Singapore end-users.
The area limit binds a requirement in paragraph (c)(ii) only, and its input says so.
What the direction may require (paragraphs (c) and (d)) is not a leaf, and neither is the meaning of "account" in subsection (5).

**`ba-s30.l4`** has nine inputs: the service is a foreign broadcasting service proscribed by an order made under section 29; the person does the act in Singapore; and one input for each of the seven acts in paragraphs (a) to (g).
Its shape is proscribed AND in-Singapore AND (a OR b OR c OR d OR e OR f OR g).
Whether the service is proscribed is ONE plain input: it turns on an order of the Minister (a Gazette instrument) and on the section 29(4) meaning of "foreign broadcasting service".
Section 30(5), which deems a person who exposes decoding equipment for supply or has it in possession for supply to offer to supply it, is folded into the input for paragraph (f), whose wording carries it.
Paragraph (e) is one input worded as the paragraph is (fork F-LB-14).
The penalty in section 30(3) and the forfeiture in section 30(4) are not part of the yes/no.

**`ba-s31.l4`** has five inputs: the foreign broadcasting service has been declared by the Minister, by order in the Gazette, to be a foreign broadcasting service engaging in the domestic politics of Singapore; the person includes the declared service for rebroadcast in Singapore; the person includes the declared service on a relevant licensable broadcasting service; the person has the prior approval of the Minister; the person fails to comply with a condition imposed under section 31(3)(a).
Its shape is (declared AND included AND on-a-relevant-service AND NOT approval) OR condition-not-complied-with.
The key-provision list counted four leaves; this module has five, because the key-provision list's leaf "includes it for rebroadcast in Singapore on a relevant licensable broadcasting service" is two inputs here, so that the Third Schedule dependency is a box of its own.
Input 3 is tied to the person's own act of including: a person who includes the service on a service that is not a relevant licensable broadcasting service answers input 3 FALSE, whatever another person carries on a listed service.
Two dependencies are taken as ONE plain input each: the declaration (an order in the Gazette, subsection (1)) and "relevant licensable broadcasting service", which subsection (6) defines by the two columns of the Third Schedule (a Schedule the Minister may amend by notification under section 65(1)).
"Foreign broadcasting service" here is the subsection (6) definition, which differs from the one in sections 29(4) and 30; it is quoted and not drawn.
The fine in subsection (5) is not part of the yes/no.

## The text, and what is known about whether it is in force

The only source is `../../registers/source-bundle/BA1994.txt` (4,774 lines), a plain-text rendering of Singapore Statutes Online.
It is not the official text and nothing here is verified against the official text; `../../SOURCE-LICENSE.md` records the terms.
Every quotation in the `.l4` files is a line copied out of that file by script and re-checked by `srcrefs.py`.
Neither tool can say whether the converter dropped or changed a word.

Re-checked on 2026-12-01 by reading the deposited file:

- Line 15 reads "Informal Consolidation – version in force from 25/9/2024".
- Line 237 reads "[1 October 1994]".
- Line 4429 reads "[S 738/2024 wef 25/09/2024]".
- Lines 6 to 7 say the cover edition incorporates amendments up to and including 1 December 2021 and comes into operation on 31 December 2021.
- The only `wef` notes between lines 1030 and 1240 (sections 8 to 12) and lines 3660 and 3740 (sections 46 to 48A) are at lines 1094, 1104: "[Act 4 of 2008 wef 01/04/2024]" on section 8(5) and "[Act 4 of 2008 wef 01/04/2024]" on section 8(6).
  So no amendment note sits on section 8(1), section 12 or section 48 as deposited.
- For the five keys added in the second run, searched for `wef` and re-read on 2026-12-01: no note sits between lines 1423 and 1452 (section 20), or between lines 1652 and 1810 (sections 29 to 31).
  In Part 10A, "[Act 38 of 2022 wef 01/02/2023]" stands at lines 2885, 2948, 3015, 3032, 3105 and 3129, each directly after the last subsection of sections 45D, 45E, 45F, 45G, 45H and 45I in that order, so the deposit marks sections 45D to 45I as having effect from 1 February 2023.
  The deposit's own lines say nothing about the text of those sections before that date, and this row encodes the text as deposited.
- Legislative History item 28 (lines 4718-4727) records Act 38 of 2022, the Online Safety (Miscellaneous Amendments) Act 2022, with "Commencement : 1 February 2023", which agrees with the `wef 01/02/2023` notes in Part 10A.
  The in-force note drawn up before the encoding has no entry specific to sections 20, 30, 31, 45E, 45G or 45H beyond that item.
- Line 468, directly after the definition of "licensable broadcasting service", reads "[Act 38 of 2022 wef 01/02/2023]".
  This row encodes the definition as deposited and does not model the text before that note.
- The deposit's `wef` dates, counted by a search of the file: 14 on 13/01/2022; 1 on 01/04/2022; 1 on 01/11/2022; 51 on 01/02/2023; 2 on 01/04/2024; 1 on 25/09/2024.

Taken from the in-force note (drawn up before the encoding and not kept in this folder) and **not re-checked here**:

- The metadata file records "Current version as at 01 Oct 2026" and 24 historical version dates, the last 20240401; neither file says whether that list leaves out the current version.
- Legislative History items 24 to 30 record the 2020 Revised Edition (operation 31 December 2021) and later items to G.N. S 738/2024 (25 September 2024).
- The deposit marks no provision as not yet in operation (a search for the usual phrases found no line).
- Lawplain's record for the Act lists 94 sections, the same as the deposit, and carries no consolidation date.
- A Singapore Statutes Online fetch was attempted once on 2026-12-01 and gave no readable result, so whether a later version exists is **not checked**.
- The period from 5 November 2026 to 1 December 2026 is covered by no source consulted; an Act (13 of 2026) and two Bills (9/2026 and 20/2026) that name the Broadcasting Act were recorded by another session and none was found to amend a provision of it.
- The key-provision list did not equate Bill 9/2026 with any enacted law.

The text encoded is therefore the informal consolidation in force from 25 September 2024, and whether it is still the text in force on 2026-12-01 is not known.

## Fork register

A fork is a place where the text allows two readings.
Each entry gives the readings (two, or three in F-LB-08), the one this row took, or says that the formula does not choose (F-LB-15), and where.
Ids `F-LB-01` to `F-LB-18` belong to this row (`F-LB-01` to `F-LB-05` from the first run, `F-LB-06` to `F-LB-14` from the second, `F-LB-15` to `F-LB-18` from the review pass); the older row's `F-BA-01` to `F-BA-13` are a separate register and are not repeated.
Every choice below is decided by Claude 2026-12-01, pending Meng's review.

**F-LB-01. Section 48(2), "without the authorisation of the lawful provider" (`BA1994.txt:3694-3697`).**
The text: "any encrypted programme which has been decoded without the authorisation of the lawful provider of a broadcasting service who had broadcast the programme".
Reading A: the words qualify "decoded", so what must be unauthorised is the decoding.
Reading B: the words qualify the reception or rebroadcast, so what must be unauthorised is the person's reception or rebroadcast.
Taken: A, as the key-provision list offered it; input 6 of `ba-s48.l4` asks whether the decoding was with the lawful provider's authorisation and is drawn under NOT.
Under B that input would ask about the reception or rebroadcast instead; the two readings can give different answers for a person who receives a programme that someone else decoded without authorisation but who has the provider's leave to receive it.

**F-LB-02. Section 48(1) and (4), knowledge and its presumption (`BA1994.txt:3686-3689`, `3705-3709`).**
The text of (1): "any decoder which the person knows is an unauthorised decoder"; of (4): where it is proved that a person has done one of the listed acts with an unauthorised decoder, "it is presumed, unless there is evidence to the contrary, that the person knew that the decoder was an unauthorised decoder".
Reading A: input 3 ("the person knows the decoder is an unauthorised decoder") is a fact the reader states, and the presumption is not drawn.
Reading B: input 3 is TRUE once the act with an unauthorised decoder is proved, unless there is evidence to the contrary.
Taken: A, as the key-provision list offered it.
Under B the person who answers inputs 1 and 2 TRUE and has no contrary evidence would have input 3 set for them.

**F-LB-03. Section 8(1) and section 60(b), an exemption by order (`BA1994.txt:4053-4054`, `4062-4064`).**
The text of section 60(b): the Minister may, by order in the Gazette, exempt "any person or class of persons from all or any of the provisions of this Act or any subsidiary legislation made under this Act".
Reading A: an order exempting the person from section 8(1) is one more exception to the contravention, drawn as NOT input 7.
Reading B: it is left out of the picture and treated as a separate question about whether the person is bound.
Taken: A, because deposited orders do exempt from section 8: the Exemption Order 1996 "from sections 8 and 9" and the Educational Institutions Order "from section 8" (read in `../legalese-sonnet-5.5/sgba-i-exempt-1996.l4:12` and `sgba-i-exempt-educ.l4:29`; those modules quote the instruments, which were not re-read here).
The key-provision list drew the same limb for section 20 as reading A; it did not list one for section 8, so input 7 is this encoder's addition to the key-provision list's six leaves.
The second run draws the same limb in `ba-s20.l4` (F-LB-09).
Section 60(b) reaches "all or any of the provisions", so it could be drawn in the pictures of sections 12, 30, 31, 45E, 45G, 45H and 48 too; this encoder did not search for orders that exempt from those sections and did not draw it there (see Open questions).

**F-LB-04. The Second Schedule's closing sentence (`BA1994.txt:4384-4386`).**
The text: "For the purposes of this Schedule, a delivery system is not to be deemed to be a licensable broadcasting service by reason only that facilities or expertise are provided for the delivery of any broadcasting service."
Reading A: it is an exception to a service being specified in the Schedule, drawn as NOT input 2.
Reading B: it is a clarification that adds nothing beyond the twenty listed kinds, and input 2 is not needed.
Taken: A, because the key-provision list listed it as a leaf.
The readings differ only where the reader answers input 1 TRUE and input 2 TRUE.

**F-LB-05. Section 12(1)(b), where the Authority's satisfaction attaches (`BA1994.txt:1205-1207`).**
The text: "a broadcasting licensee has gone into compulsory or voluntary liquidation other than for the purpose of amalgamation or reconstruction", all after "If the Authority is satisfied that".
Reading A: the Authority's satisfaction attaches to the liquidation (input 5), and the purpose is a plain fact (input 6) drawn under NOT, so that the picture shows the exception.
Reading B: the whole phrase is one satisfied-that fact (one input), and the picture has no NOT.
Taken: A, as the key-provision list offered it.
Input 6 is the one input of section 12 that is not worded as the Authority's satisfaction; a reader answering for the Authority answers it as the Authority is satisfied of it.

**F-LB-06. Section 2(1) "broadcasting apparatus" and the First Schedule (`BA1994.txt:277-279`).**
The text: "any apparatus capable of or designed or constructed for the reception of any broadcasting service and specified in the First Schedule".
Reading A: "specified in the First Schedule" qualifies the whole phrase, so a thing is broadcasting apparatus only if it is capable of, or designed or constructed for, reception and is also specified in the First Schedule.
Reading B: it qualifies only "designed or constructed for", so an apparatus capable of reception is broadcasting apparatus whether or not it is listed.
Taken: A, as the key-provision list offered it (the older row's F-BA-01 takes A too); input 1 of `ba-s20.l4`, "the thing is broadcasting apparatus", is TRUE only when both are so.
The readings differ for a receiver that can receive a broadcasting service but is not in the First Schedule, which lists one item (the television receive-only satellite receiving system, `BA1994.txt:4347`).

**F-LB-07. Section 20(1)(c), the premises phrase (`BA1994.txt:1434-1436`).**
The text: "operate or have on any premises in Singapore owned or occupied by the person broadcasting apparatus on or by which broadcasting services are received".
Reading A: "on any premises in Singapore owned or occupied by the person" qualifies both "operate" and "have".
Reading B: it qualifies only "have", so operating the apparatus anywhere is also within paragraph (c).
Taken: A, as the key-provision list offered it (the older row's F-BA-03 takes A as its default); input 4 of `ba-s20.l4` reads "the person operates or has the apparatus on premises in Singapore owned or occupied by the person".
Under B the input would split in two and the picture would show "operates" in parallel with "has, on premises".

**F-LB-08. Section 20(3), "works a broadcasting apparatus" (`BA1994.txt:1445-1449`).**
The text: "Subsection (1) is not to be construed as requiring any person who works a broadcasting apparatus in the course of the person's duty as a member of the Singapore Armed Forces, the Singapore Police Force, the Vigilante Corps or the Singapore Civil Defence Force to obtain a licence under this Act."
Reading A: the exception covers the whole of subsection (1), so it takes out installing and selling as well as operating, for a person who works the apparatus in the course of duty.
Reading B: "works" means operating, so it takes out only the operating limb of paragraph (c).
Reading C: the exception covers the whole of subsection (1), but only for a dealing that is itself done in the course of duty.
Taken: A, as the key-provision list offered it; input 7 sits in the NOT group over the three acts and is a fact about the person, so as drawn it takes out every dealing by a person who works the apparatus in the course of duty, including a sale or an installation that is not itself done in the course of duty.
The readings A and B differ for a member of one of the four services who installs or sells apparatus in the course of duty; A and C differ for a dealing outside the course of duty, for example a private sale while on leave.
`ba-s20-tests.l4` asserts that case as reading A and says so; the words of subsection (3) do not decide between A and C.

**F-LB-09. Section 20(1) and section 60(b), an exemption by order (`BA1994.txt:4053-4054`, `4062-4064`).**
The same question as F-LB-03, for section 20.
Reading A: an order exempting the person from section 20(1) is one more exception, drawn as NOT input 9.
Reading B: it is left out of the picture.
Taken: A, as the key-provision list offered it and as `ba-s8.l4` does; the order is one plain input and is not read.
No order that exempts from section 20 was seen: the six exemption orders that the older row models (`../legalese-sonnet-5.5/sgba-i-exempt-*.l4`) exempt from sections 8 and 9, from section 8, from Part X, from section 33 (two orders) and from section 43, and `grep -n "section 20"` over those six modules finds no line.

**F-LB-10. Section 45E(1) and section 45G, where the defence goes (`BA1994.txt:2892-2912`, `3022-3030`).**
The text of section 45G: "In a prosecution of the person for an offence against section 45E(1) or 45F(1), it is a defence for the person charged to prove, on a balance of probabilities, that" (a) it was not reasonably practicable to do more than what was in fact done to satisfy the duty in section 45J and (b) there was no better practicable means than was in fact used.
Reading A: the defence is an exception inside the offence decision, drawn as AND NOT (a AND b), so the answer to "commits the offence" is FALSE once the defence is proved.
Reading B: the offence decision is the elements of section 45E(1) and the defence is a decision of its own, because it is in another section and the person charged must prove it.
Taken: B, as two decisions in `ba-s45e.l4`; the key-provision list's question for the offence is worded to the elements, and its shape for reading A adds two leaves.
Under A the first decision would answer FALSE for a person who has the defence, which is a different yes/no from "commits the offence in section 45E(1)".
Neither decision calls the other.

**F-LB-11. Section 45E(1)(d) and (4), knowledge and its presumption (`BA1994.txt:2902-2907`, `2928-2946`).**
The text of (4): where a section 45H direction is given about a service and it is proved in the prosecution that the service provides or can be used to access the content specified in the direction at the time the direction was given, "it must be presumed until the contrary is proved, that the person knew" both things in paragraph (d).
Reading A: inputs 4 and 5 of the offence decision are facts the reader states ("knows, or ought reasonably to know"), and the presumption is not drawn.
Reading B: inputs 4 and 5 are TRUE once a section 45H direction was given and access was proved, unless the contrary is proved.
Taken: A, as the key-provision list offered it and as F-LB-02 does for section 48.
Under B the person for whom a direction was given and access was proved would have inputs 4 and 5 set for them.

**F-LB-12. Section 45H, what the question asks (`BA1994.txt:3036-3046`, `3077-3094`).**
The text: if the Authority is satisfied of (a) and (b), "the Authority may give the provider of the online communication service a written direction"; subsection (2)(b) says a requirement "must not require the doing of any thing with respect to the provision of an online communication service to the whole or part of any area in Singapore", subsection (3) that a requirement "must not relate to any user-generated content that is communication between 2 or more end-users that is of a private or domestic nature", and subsection (4) that the content "must be, so far as is reasonably practicable, identified".
Reading A: the question is whether the Authority may give THIS direction, so the three limits are conditions of giving it and are drawn as inputs 3 to 5.
Reading B: the question is only whether the Authority's two satisfactions are met, and the limits are constraints on what a direction says that stay outside the picture.
Taken: A, as the key-provision list offered it.
The scope of subsection (2)(b) is part of the wording of input 3: it binds a requirement in paragraph (1)(c)(ii) only, so it is FALSE for a direction under paragraph (c)(i) alone.
As drawn, a FALSE answers for the one proposed direction: it says that this direction, as framed, may not be given, and it does not say that the Authority may give the provider no direction (subsection (1) says nothing about a direction framed differently).
The decision keeps its name, because scenario cards and answers made for it are keyed on it; the caption on the page and the module's `@desc` say that the answer is for one proposed direction.

**F-LB-13. Section 45H(1)(c), the closing words (`BA1994.txt:3064-3071`).**
The consolidation prints "(ii) so as to stop or reduce the communication, provision or access, or further communication, provision or access, by Singapore end-users of egregious content on the online communication service" with the letter (ii) a second time, after paragraph (c)(ii)(A) and (B).
Reading A: the words end paragraph (c)(ii) only.
Reading B: they end the whole of paragraph (c), so disabling access under (c)(i) must also be so as to stop or reduce the same communication and access.
The older row's F-BA-07 takes A.
Taken: not drawn.
What a direction may require, in paragraphs (c) and (d), is not a leaf of `ba-s45h.l4` (the key-provision list's shape), so the two readings give the same picture and the same answers; the fork is recorded because the quotation in the module includes the words.

**F-LB-14. Section 30(2)(e), one act or two (`BA1994.txt:1704-1708`).**
The text: "publishing the times or other details of any programmes which are to be transmitted as part of a proscribed service or (otherwise than by publishing such details) publishing advertising matter calculated to promote a proscribed service, whether directly or indirectly".
Reading A: paragraph (e) is one act with two forms, one input.
Reading B: it is two acts (publishing programme details; publishing advertising matter), two inputs.
Taken: A, as the key-provision list offered it and as the older row does.
The two readings give the same answer for every set of facts, since the paragraph's "or" joins them inside an OR; they differ only in the number of boxes (eight acts in the picture under B, ten leaves in all).

**F-LB-15. Section 45E(1)(e), section 45J and section 45G, how the element and the defence fit together (`BA1994.txt:2909-2912`, `3135-3136`, `3026-3030`).**
The text: element (e) is that "the person fails in the person’s duty under section 45J to comply with a section 45H direction"; section 45J(1) gives the duty as "to take all reasonably practicable steps to comply with the direction"; section 45G(a) makes it a defence for the person charged to prove that "it was not reasonably practicable to do more than what was in fact done to satisfy the duty in section 45J".
Reading A: element (e) is met only where the person did not take all reasonably practicable steps, which the prosecution proves, and the defence then asks the person charged to prove the same practicability.
Reading B: element (e) is met where the direction is not complied with, and practicability is left to the section 45G defence, which the person charged proves on a balance of probabilities.
Taken: the formula is the same under both and does not choose; input 6 of the offence decision is worded as paragraph (e) is and is a supplied fact, so a reader who takes A answers it TRUE only after finding that the person did not take all reasonably practicable steps, and a reader who takes B answers it TRUE for a direction not complied with and then uses the defence decision.
The tests treat input 6 as independent of the two inputs of the defence, and no assertion depends on which reading is taken.

**F-LB-16. Section 48(2), how far "wilfully" reaches (`BA1994.txt:3694-3697`).**
The text: "A person must not wilfully receive or rebroadcast any encrypted programme which has been decoded without the authorisation of the lawful provider of a broadcasting service who had broadcast the programme."
Reading A: "wilfully" qualifies "receive or rebroadcast" only, so a person who deliberately watches a programme is within subsection (2) whatever the person knows about how it was decoded.
Reading B: "wilfully" also requires that the person knows, or is aware, that the programme was decoded without the lawful provider's authorisation.
Taken: A; input 4 asks whether the person wilfully receives or rebroadcasts, and no input asks what the person knows about the decoding.
Under B a reader would answer input 4 FALSE for a person who deliberately watches without knowing how the programme was decoded (under A, TRUE), or a further input would ask about the knowledge.

**F-LB-17. Section 20(1)(c), whether "are received" requires reception (`BA1994.txt:1434-1436`).**
The text: "operate or have on any premises in Singapore owned or occupied by the person broadcasting apparatus on or by which broadcasting services are received".
Reading A: the closing words state a fact about reception happening, so paragraph (c) is met only where broadcasting services are in fact received on or by the apparatus.
Reading B: the closing words describe the kind of apparatus (apparatus on or by which broadcasting services are received), so having an unconnected television receive-only satellite receiving system on the person's premises is within paragraph (c).
Taken: A; input 5 of `ba-s20.l4` asks whether broadcasting services are received on or by the apparatus, and `ba-s20-tests.l4` asserts that paragraph (c) needs it.
Under B input 5 would not be a condition of paragraph (c).

**F-LB-18. Section 20(1)(a), the reach of "in any place" (`BA1994.txt:1427-1428`).**
The text: "install any broadcasting apparatus in any place, or on board any ship, aircraft or vehicle registered in Singapore".
Reading A: "in any place" is any place, in Singapore or outside it, and "registered in Singapore" attaches to ships, aircraft and vehicles only.
Reading B: the paragraph reaches installation at a place in Singapore and on a Singapore-registered ship, aircraft or vehicle, as paragraph (c) says "premises in Singapore".
Taken: A, as the words are printed; input 2 is answered TRUE for an installation at a place outside Singapore, and `ba-s20-tests.l4` says so in the comment on that case.
Under B input 2 would be FALSE for such an installation.

## Cases the text does not decide, and the input each is folded into

A plain `BOOLEAN` decision cannot say "the Act does not say".
It answers FALSE only where the text itself says no; the cases below are folded into an input, and each fold is decided by Claude 2026-12-01, pending Meng's review.

- **Section 8, the time of the conduct.** The deposited Second Schedule and the deposited definition are the 25 September 2024 text. A reader asking about conduct at another time answers input 1 for that time and input 3 ("is, or has ever been") over all time; this row does not model earlier or later texts.
- **Section 8, a class licence.** A class licence is determined by notification and is not granted to a named person; input 6 asks whether such a licence covers the person's service, and the notification is not read.
- **Section 8, a licence for another service.** Section 2(1) defines a broadcasting licence as a licence granted under section 8 or 9 "for the provision of a licensable broadcasting service" (`BA1994.txt:286-288`), and does not say which service. Input 5 is read as asking about a licence for the service in question: a person who holds a section 8 licence for one service and provides another service without a licence for it answers input 5 FALSE. On the other reading any broadcasting licence will do, that person answers input 5 TRUE, and the decision answers FALSE.
- **Section 8, a licence of another kind.** A licence under another provision (for example an apparatus licence under section 20) is not a licence granted under section 8 or 9, so it makes inputs 5 and 6 FALSE.
- **Section 12, an apparatus licensee.** Section 21 applies section 12 to apparatus licences with the necessary modifications; this decision is written for a broadcasting licence and does not draw section 21.
- **Section 12, the licensee in ground (d).** Grounds (a) to (c) name "a broadcasting licensee" and ground (d) does not; the decision does not add a leaf for it.
- **Section 12, the meaning of Code of Practice.** Section 2(1) defines a Code of Practice as one "issued under this Act" (`BA1994.txt:319-320`); section 12(3) says that in section 12 it includes a code of practice issued by the Authority under section 61 of the Info-communications Media Development Authority Act 2016 and one issued under section 17 of the Media Development Authority of Singapore Act before that Act was repealed (`BA1994.txt:1234-1244`).
  Input 2 of `ba-s12.l4` is answered with the section 12(3) meaning.
- **Section 48, the defined terms.** "Decoder", "lawful provider" and "unauthorised decoder" (section 48(5)) are folded into inputs 2 and 6 and are quoted in the module; the nine acts are folded into input 1; "encrypted programme" is folded into inputs 4 and 5.
- **Section 48, both limbs.** A person who is within both limbs answers TRUE; either limb is enough, as section 48(3) says.
- **Section 20, a licence of another kind.** Section 20(1) excepts a dealing "under and in accordance with a licence granted under this section"; a broadcasting licence under section 8 is not one, so it leaves input 6 FALSE.
- **Section 20, a licence whose terms are not kept.** Input 6 asks whether the person acts "under and in accordance with" the licence; a dealing outside the licence's terms is folded into FALSE.
- **Section 20, the Schedule over time.** The First Schedule as deposited has one item; a reader asking about conduct at another time answers input 1 for that time, as for section 8.
- **Section 45E, the Singapore end-user link.** Section 45T(4) says an online communication service has a Singapore end-user link "if, and only if, all or any of the end-users of that service are Singapore end-users" (`BA1994.txt:3654-3656`); the definition is not drawn and is folded into input 1.
- **Section 45E and section 45H, persons disregarded as Singapore end-users.** Section 45R(3) says that for sections 45E(1), 45F(1), 45H and 45I a person "is to be disregarded as a Singapore end-user" who accesses content in one of four circumstances: it is necessary for enforcing this Act or any other written law; it is necessary for monitoring compliance with, or investigating a contravention of, this Act or any other written law; it is solely for the purposes of proceedings in a Singapore court or tribunal; or it is both necessary and solely for research and reasonable in the circumstances (`BA1994.txt:3541-3567`).
  Input 1 of `ba-s45e.l4` and inputs 1 and 2 of `ba-s45h.l4` are answered without such persons: a service whose only end-users in Singapore are such persons has no Singapore end-user link, and a satisfaction that Singapore end-users can access the content does not count them.
  The four circumstances are not drawn.
- **Section 45E, who is the provider.** Section 2D(1) says that the provider of an online communication service is "the entity that has control over" the matters its paragraphs list, and section 2D(5) says that a person that provides an internet access service through which the content may be accessed is not treated as having that control (`BA1994.txt:825-826`, `867-871`).
  Input 1 of `ba-s45e.l4`, "the person provides an online communication service", is answered with the section 2D meaning; section 2D is not drawn.
- **Section 45E, where the service is provided from.** Section 45E(3) says it is immaterial, so no input asks it.
- **Section 45E, a person within paragraph (e) by a direction given to another.** Paragraph (e) says "a section 45H direction given to the person"; a direction given to someone else leaves input 6 FALSE.
- **Section 45G, the other offence.** Section 45G covers section 45F(1) as well; this row draws it for section 45E(1) only, and section 45F is not encoded.
- **Section 45H, the form of the direction.** That the direction is written, the period it specifies and any extension (paragraph (d)) are not drawn; nor is the Authority's view of what is appropriate under paragraph (c).
- **Section 30, a person who does an act partly in Singapore.** Input 2 asks whether the person does the act in Singapore; the text says "in Singapore" and no more.
- **Section 30, the order's currency.** Input 1 is about the service now proscribed by an order made under section 29; an order that was made and revoked is not read.
- **Section 31, a revoked approval.** Section 31(3)(c) lets the Minister revoke an approval "at any time without giving any reason"; input 4 is TRUE while the approval stands and FALSE once it is revoked, so a person who includes the service after revocation answers FALSE to input 4.
- **Section 31, input 3 and the person's own act.** Subsection (2) ties "on any relevant licensable broadcasting service" to the person's own inclusion, and input 3 is worded to match: a person who includes the service on a service that is not a relevant licensable broadcasting service answers input 3 FALSE, even where another person carries it on a listed service.
- **Section 31, a condition of an approval.** The conditions that subsection (4) mentions (a limit on the number of persons able to receive the service, a suspension) are folded into input 5, which asks only whether a condition imposed under subsection (3)(a) is not complied with.
- **Section 31, input 5 alone.** The words of subsection (5) join the two limbs with "or", so a person who fails to comply with a condition answers TRUE whatever else is present; the test module has the case with an approval held, because a condition exists only on an approval (subsection (3)(a)).

## What the pictures look like

The sizes in the table are the `decisions[].size` values of `page/ba.manifest.json`, the manifest of the committed `page/ba.html`; it records `l4-ladder 0.2.1` and renderer commit `cc6019c99351ab147c2e889d12b853e3da916af1`.
The label of a box is broken onto at most three lines (the manifest records `leaf_wrap` with `max_text_width` 280 and `max_lines` 3), and a long label still makes a wide box: the widest box is 953 px, the act of section 30(2) about decoding equipment.
The text of every box in each light SVG of the page was compared by script with the inputs of the modules: in all nine the boxes are exactly the inputs.

| decision | picture size | what it shows |
| --- | --- | --- |
| section 8(1) | 2530 x 380 | one row of six steps in series, holding seven boxes: three single boxes each under NOT, and one NOT group that contains two licences in parallel |
| section 12(1) | 973 x 918 | eight branches in parallel; the liquidation branch is two boxes in series, the second under NOT |
| section 48 | 1280 x 348 | two rows in parallel, one per limb, three boxes each; the last box of the second row is under NOT |
| section 20(1) | 1914 x 589 | one row: the apparatus box, then a block of three parallel branches (install; sell; operate-or-have then services-received in series), then a NOT block of four parallel boxes |
| section 45E(1) | 2552 x 219 | one row of six boxes in series |
| section 45G | 1214 x 219 | one row of two boxes in series |
| section 45H(1) | 2741 x 243 | one row of five boxes in series; the third and fourth are under NOT |
| section 30(2) | 1777 x 828 | two boxes in series, then seven parallel branches, one per act |
| section 31(5) | 1815 x 328 | two parallel rows: four boxes in series with the last under NOT, over the one box for the condition |

The widest pictures are those of sections 45H(1), 45E(1) and 8(1), each of which sets its steps in one row; the labels are the Act's own words and were not shortened.
The pinned recipe (`ladder/recipe.pinned.json`) records the option `expandCalls` as false; drawing with it set to true was not tried.
The stamp in the manifest, `2026-12-01T00:00:00Z`, is a value handed to the build and not a clock reading: the page has been rebuilt since the build described below.

### How the pictures were first drawn (2026-12-01)

What follows was done or measured on 2026-12-01 with the renderer of that time, which kept each label on one line; the sizes here are not those of the committed page.
The pictures of sections 8, 12 and 48 are from the first run and the other six from the second, and they were drawn one language server at a time; the second run drew each decision from its final decision text (a later regeneration changed only comment lines in `ba-s45e.l4`), and checked each picture's boxes against its module in the ladder JSON, and the labels in the SVG text for sections 20, 31 and 45H: every box read as the condition the module names, and each NOT sat where the module puts it.
After the review pass, `ladder/build.sh` built the page `page/ba.html` for all nine decisions from the final modules and `ladder/decisions.json` (stamp `2026-12-01T00:00:00Z`, kit `l4-ladder 0.2.1`, renderer commit `5854b575c1ffcadf2025e93bc21cc0cb398d6465`), with `l4` and `jl4-lsp` tag `unstable-20261126-1be4053`, an unstable build from the kit zip, while the modules target `main`; the widths in that page were, in pixels, 5133 for section 8(1), 1788 for 12(1), 2291 for 48, 3615 for 20(1), 5712 for 45E(1), 2876 for 45G, 6583 for 45H(1), 4168 for 30(2) and 3876 for 31(5), and against the drawings made before the review pass only sections 8 and 31 had changed (5109 to 5133 and 3814 to 3876, because their reworded labels are longer).
In the second run the section 45H decision first carried a sixth input for paragraphs (c) and (d) and drew 8301 x 204; that input was dropped (fork F-LB-13), and the picture then drew 6583 x 204.
A call to a rule that takes inputs was drawn as one box whose label is the rule's name, then `OF`, then every argument.
A first version of section 48 called two helper rules (nine acts; unauthorised decoder); its main picture was then 8002 x 269 and the helper for the nine acts drew 645 x 704, so those helpers were dropped and their subject matter is now one input each.

## What `check.sh` prints

`check.sh`, `fetch-main-l4.sh` and `srcrefs.py` are byte for byte the copies in `../legalese-sonnet-5.5/`.
The target is `main`.
`l4 run` is the dev build `l4 (the dev build; --version prints dev)`, whose `--version` prints `dev`.
Run on 2026-12-01 under the one-language-server lock.

| main build compared with | modules | errors | satisfied | failed | refused | main columns |
| --- | --- | --- | --- | --- | --- | --- |
| `1.6.98 (main, 7689b0d, 2026-10-19)` (`L4_MAIN_BUILD=98`) | 16 | 0 | 106 | 0 | 0 | same on every module |
| `1.6.112 (main, e4f4bf3, 2026-11-18)` (newest main cached) | 16 | 0 | 106 | 0 | 0 | same on every module |

Per module, on both builds: `ba-s8-tests.l4` 15 satisfied, `ba-s12-tests.l4` 14, `ba-s48-tests.l4` 13, `ba-s20-tests.l4` 20, `ba-s45e-tests.l4` 13, `ba-s45h-tests.l4` 8, `ba-s30-tests.l4` 13, `ba-s31-tests.l4` 10, and the eight decision modules 0 assertions and 0 errors.
The runs after the review pass read the same on both builds: 106 satisfied across 16 modules (107 before the review pass: three assertions were removed and two added, see "Changes after the independent review").
`python3 -I srcrefs.py check --refs` and `check --strict` over `ba-*.l4` both print `537 src: lines, 75 runs, 45 locators, 0 problems`.
`l4 check` on each decision module prints `Check succeeded.` with no warning.
`l4-ladder list` on each decision module lists its decisions (nine decisions in all: one per module, and two in `ba-s45e.l4`), and `draw` wrote a picture for each.
A sanity check that the tests can fail: with a connective flipped in a scratch copy of `ba-s8.l4` and of `ba-s48.l4`, the tests reported 2 and 5 failed assertions respectively; the copy was deleted.
The same check for the second run's modules, one connective flipped or one NOT dropped in a scratch copy (`ba-s20.l4`: the AND in the operate-or-have limb made an OR gate; `ba-s45e.l4`: the second AND made an OR; `ba-s45h.l4`: the NOT on the area limit dropped; `ba-s30.l4`: the AND on "in Singapore" made an OR; `ba-s31.l4`: the NOT on the approval dropped), counted lines reading "assertion failed" in the tests' output: 4, 12, 4, 8 and 4; the copies were deleted; these mutation counts were measured before the review pass and were not repeated.
What `check.sh` does not see: it counts error diagnostics and assertion lines, so it does not see a different `#TRACE`, and this row has none.

## Target compiler

The target is `main`, build 98 or later, as the brief says.
The modules use only `GIVEN ... IS A BOOLEAN`, `DECIDE ... IF`, `AND`, `OR`, `NOT` and `@ref` and `@desc` annotations, which `references/dialects.md` lists as read by `main`.
A section `GIVEN` is not used; each rule has its own `GIVEN`.
Every `NOT` is bracketed, because `main` reads `NOT a AND b` on one line as `NOT (a AND b)`.
The wrapping brackets in `ba-s48.l4` exist so that the linter's `and-or-same-indentation` warning does not fire; they change no meaning.
In `ba-s20.l4` the exceptions group is written `( NOT ( ... ) )` with a space; measured on 2026-12-01 in a scratch file, the same shape written `(NOT ( ... ))` gave two warnings of that code, one on the bracket of that group and one on the bracket of the group before it, at the same column, and the spaced form gave none.
The spaced form is the same expression.

## Tests

Each test module imports its decision module and gives the decision one `TRUE` or `FALSE` per input, in the order its header lists.
The expected value of each case is written from the Act's text, quoted above the assertions it governs.
Every input has a case in which it alone flips the answer from a starting case where its flip can matter: the exception inputs (section 8 inputs 2, 3, 5, 6 and 7; section 12 input 6; section 48 input 6) flip from a case in which the conditions they qualify are TRUE.
The Act prints no Illustrations in these provisions, and a search of the deposit for "illustration" finds no line, so no test module records one and `findings.json` is not written.
The second run's tests follow the same plan: `ba-s20-tests.l4` has one case for each of the three acts, one for each input that blocks the answer (licence, duty, the Authority's exemption, the order) and each condition of paragraph (c); `ba-s45e-tests.l4` takes the all-TRUE case and flips each of the six inputs alone, and gives the defence its two limbs; `ba-s45h-tests.l4` flips each of the five inputs; `ba-s30-tests.l4` takes each of the seven acts alone and the two gates; `ba-s31-tests.l4` takes the declaration, the inclusion, the relevant service and the approval, and the condition limb with an approval held.
Every expected value is written from the Act's text and quoted above its assertions; no assertion failed on any run, and no expected value was edited to make one pass.
One assertion is a reading taken and not a decision of the Act's words: `ba-s20-tests.l4` with inputs 1, 3, 7 (fork F-LB-08), whose comment says so.
The positional vectors were laid out by a script from the case tables, so that the order of the inputs is not typed by hand.
Each test module ends with a block of scenario cards, which is documentation: a card's inputs repeat an assertion above, so a card cannot fail on its own, and the block quotes the Act's words that decide it, or says that a card is a reading.
The review pass added two assertions, `ba-s20-tests.l4` (inputs 1, 3, 7, fork F-LB-08 reading A as drawn) and `ba-s31-tests.l4` (input 1 alone).

## Changes after the independent review (2026-12-01)

An independent reviewer read the encoding, the tests and the page against the deposited text and raised 26 points; this section says what changed.
Every change is decided by Claude 2026-12-01, pending Meng's review.
No formula changed: the reviewer found no connective swapped and no exception on the wrong limb.

- Two inputs were reworded, with their place and meaning in the formula unchanged: input 5 of `ba-s8.l4` now ends "under section 8 for the provision of the service", and input 3 of `ba-s31.l4` now reads "the person includes the declared foreign broadcasting service on a relevant licensable broadcasting service".
- Forks `F-LB-15` to `F-LB-18` were added, `F-LB-08` gained a third reading, and `F-LB-03`, `F-LB-09` and `F-LB-12` were completed.
- Folds were added in "Cases the text does not decide": section 45R(3), section 2D, section 12(3), a section 8 licence for another service, and the tie between inputs 2 and 3 of section 31.
- Tests: two assertions were removed because their inputs repeated another assertion and so could not fail on their own (`ba-s45e-tests.l4`, section 45E(3); `ba-s30-tests.l4`, section 30(5)); a third, `ba-s31-tests.l4` with inputs 1, 2, 3 and 5, was removed because a condition exists only on an approval (subsection (3)(a)), so the Act gives no situation of that shape; two were added (`ba-s20-tests.l4`, inputs 1, 3, 7; `ba-s31-tests.l4`, input 1 alone); one was changed (the condition limb of section 31 now holds an approval); and each test module ends with a block of scenario cards (documentation).
- Page: quotation ranges were added to the pictures of sections 20, 30, 31 and 45H (33 quotations, was 26), the captions name the points that can be read two ways, and the page's title says nine provisions.
- Not changed: the name of the section 45H decision (see `F-LB-12`).
- Not changed: the opening sentence of the page, "These are the key provisions of ...", which comes from the kit's page template that this row does not edit; the page's title and introduction say nine provisions.

## Open questions

1. Rulings on F-LB-01 to F-LB-05.
2. Whether an exemption order under section 60(b) belongs in the pictures of sections 12, 30, 31, 45E, 45G, 45H and 48 as it does in sections 8 and 20 (F-LB-03, F-LB-09); no search was made for orders that exempt from those sections.
3. Whether the informal consolidation in force from 25 September 2024 is still the text in force; the one Singapore Statutes Online attempt gave no readable result.
4. Whether to shorten the section 8 labels so the picture is narrower (2530 px on the committed page, with each label on at most three lines); the labels are the Act's words and were not shortened.
5. Whether helper rules can be drawn readably with the kit's `expandCalls` option, which was not tried.
6. Whether section 12 should be drawn for an apparatus licensee through section 21.
7. Rulings on F-LB-06 to F-LB-18.
8. Whether the section 45G defence belongs inside the section 45E decision as an exception (F-LB-10), which would make it one picture of eight boxes.
9. Whether what a section 45H direction may require (paragraphs (c) and (d)) should be a leaf of `ba-s45h.l4` (F-LB-12, F-LB-13); it was left out, as the key-provision list's shape leaves it out.
10. Whether the width of the pictures for sections 45E (2552 px) and 45H (2741 px) is acceptable, with each label on at most three lines; the labels are the Act's own words and were not shortened.
11. Whether a decision for section 45D (egregious content) or for the Third Schedule's pairs belongs in the row as a helper; each is one plain input in this run.
12. Whether section 45F (the twin of section 45E for internet access providers) and section 45I (the blocking direction) should be encoded; they are `deferred` in the coverage table.
13. Whether "operation of day-to-day running" in section 30(2)(a) is the official wording; `ba-s30.l4` keeps it as the deposit prints it (`BA1994.txt:1689-1691`); the four deposited editions print the same words (`BA1994.20030731.txt:919`, `BA1994.20120831.txt:915`, `BA1994.20211231.txt:891`, `BA1994.txt:1690`).
14. Whether the page should carry the readings that these notes record, or a link to the notes: the page template has no slot for either, so each caption names the points in plain words.

## Whole-Act coverage table

One row for every provision in the deposited text, from the coverage list drawn up before the encoding, whose rows keep the key-provision list's dispositions.
Only the eight encoded keys, and section 45G (encoded as a second decision of `ba-s45e.l4`), change; the six other proposed keys read `deferred: key provision considered, not in the first eight`.
The reasons of the rows that are now encoded (20, 30, 31, 45E, 45G and 45H) say so.
Thirteen reasons carry an added bracketed note about this row (rows 2, 2D, 9, 12, 21, 29, 45D, 45J, 45R, 45T, 60, the First Schedule and the Third Schedule).
Counts: 100 rows; 9 encoded; 6 deferred as key provisions considered and not in the first eight; 74 deferred; 11 inert.

| ref | part | heading | line | words | disposition | reason |
| --- | --- | --- | --- | --- | --- | --- |
| Long title | Front matter | Long title | 230 | 32 | inert | long title: a statement of purpose (regulate dealing in, operation of and ownership in broadcasting services and apparatus, and online communication services); not operative ; existing coverage: marked not operative (1 inert1, 1 inert2) |
| 1 | Pt 1 Preliminary | Short title | 241 | 8 | inert | short title ; existing coverage: 1 encoded, 1 inert1 in sgba-p1-other |
| 2 | Pt 1 Preliminary | Interpretation | 247 | 1642 | inert | interpretation section: 39 defined terms in (1) and the private-or-domestic factors in (4) and (5); the definitions of licensable broadcasting service and broadcasting apparatus are helpers inside keys s8 and s20 ; existing coverage: 55 encoded, 1 fork, 1 inert1 in sgba-p1-other, sgba-p1-defs; fork register F-BA-01 (In ba-s8.l4 the definition of licensable broadcasting service is three plain inputs, not a helper; in ba-s20.l4 broadcasting apparatus is one plain input, not a helper.) |
| 2A | Pt 1 Preliminary | Meanings of “online communication service” and associated terms | 636 | 632 | deferred | scope test for what is an online communication service (an electronic service with a point in Singapore, not one of the excluded services in (3)(a) to (g), and specified in the Fourth Schedule); a helper for the Part 10A keys, not a rule of conduct ; existing coverage: 18 encoded, 1 inert1 in sgba-p1-online |
| 2B | Pt 1 Preliminary | Amendment of Fourth Schedule | 770 | 39 | deferred | power of the Minister to revoke, replace or add to the Fourth Schedule by Gazette order, with presentation to Parliament ; existing coverage: 2 encoded, 1 inert1 in sgba-p1-online |
| 2C | Pt 1 Preliminary | Transitional arrangements for former licensable broadcasting service | 780 | 195 | deferred | transitional rule that applies on any future conversion date and so is still operative: from that date a licensable broadcasting service that is added to the Fourth Schedule is governed as an online communication service, saving pending s 12(1) proceedings and appeals ; existing coverage: 8 encoded, 1 inert1 in sgba-p1-online |
| 2D | Pt 1 Preliminary | Meaning of “provider” of online communication service | 823 | 333 | deferred | who is the provider of an online communication service (control over users, operations or content; machine-generated services; individuals; internet access providers excluded); a helper for the Part 10A keys ; existing coverage: 12 encoded, 1 inert1 in sgba-p1-online (In ba-s45e.l4 who is the provider of an online communication service is folded into input 1, with the exclusion in subsection (5).) |
| 3 | Pt 2 Provisions relating to authority | Directions by Minister | 883 | 534 | deferred: key provision considered, not in the first eight | key s3: Minister's directions to the Authority or a licensee after consultation, on a thinks-fit limb or a requisite-or-expedient limb with listed occasions ; existing coverage: 18 encoded, 1 inert1 in sgba-p2-authority |
| 4 | Pt 2 Provisions relating to authority | Exclusion of liability of Authority for act or default of licensees | 976 | 40 | deferred | exclusion of the Authority's liability for a licensee's act or default; one sentence, no test ; existing coverage: 1 encoded, 1 inert1 in sgba-p2-authority |
| 5 | Pt 3 Licensing scheme | Power of Authority to grant licences | 985 | 41 | deferred | power of the Authority to grant broadcasting licences and broadcasting apparatus licences in categories it determines; no test ; existing coverage: 4 encoded, 1 inert1 in sgba-p4-services |
| 6 | Pt 3 Licensing scheme | Codes of Practice | 996 | 112 | deferred | power to issue and review Codes of Practice, inconsistent code provisions yield to regulations, and the Authority may exempt a licensee from a code ; existing coverage: 7 encoded, 1 inert1 in sgba-p4-services |
| 7 | Pt 3 Licensing scheme | Restriction on transfer of licences | 1018 | 41 | deferred | a licence must not be transferred without the Authority's prior written consent and a purported transfer is void; single condition, two readings recorded in the existing register (F-BA-02) ; existing coverage: 1 encoded, 1 fork, 1 inert1 in sgba-p4-services; fork register F-BA-02 |
| 8 | Pt 4 Broadcasting services | Licensing of broadcasting services | 1031 | 445 | encoded | key provision, encoded in ba-s8.l4 with tests in ba-s8-tests.l4 |
| 9 | Pt 4 Broadcasting services | Class licences | 1106 | 127 | deferred | power to determine class licences by Gazette notification and to attach any conditions; its coverage question is one limb inside key s8 ; existing coverage: 6 encoded, 1 inert1 in sgba-p4-services (In ba-s8.l4 the coverage question is one plain input.) |
| 10 | Pt 4 Broadcasting services | Modification of broadcasting licence conditions | 1129 | 321 | deferred | procedure to modify licence conditions: notice, at least 28 days for representations, written direction, 14-day appeal to the Minister; a timeline and not a single yes/no test ; existing coverage: 12 encoded, 1 inert1 in sgba-p4-services |
| 11 | Pt 4 Broadcasting services | Modification of class licence conditions | 1190 | 28 | deferred | power to modify or add class licence conditions by Gazette notification ; existing coverage: 3 encoded, 1 inert1 in sgba-p4-services |
| 12 | Pt 4 Broadcasting services | Suspension or cancellation of broadcasting licence, etc. | 1195 | 281 | encoded | key provision, encoded in ba-s12.l4 with tests in ba-s12-tests.l4 (In ba-s12.l4 "Code of Practice" in input 2 has the meaning that subsection (3) gives for the section.) |
| 13 | Pt 4 Broadcasting services | Compliance with Codes of Practice, etc. | 1248 | 64 | deferred | duties of a licensee to comply with Codes of Practice and broadcast standards and not to transmit otherwise than in accordance with them; no conditions of its own ; existing coverage: 4 encoded, 1 inert1 in sgba-p4-services |
| 14 | Pt 4 Broadcasting services | Free-to-air broadcasting services | 1263 | 44 | deferred | a free-to-air licensee must broadcast in the language and for the daily hours its licence specifies ; existing coverage: 2 encoded, 1 inert1 in sgba-p4-services |
| 15 | Pt 4 Broadcasting services | Submission of broadcasting material to Authority | 1272 | 118 | deferred | licensee must supply scripts and material on demand and in the form the Authority determines; the Authority may require pre-recording where it is satisfied a programme may be against the public interest or order, national harmony or decency ; existing coverage: 5 encoded, 1 inert1 in sgba-p4-services |
| 16 | Pt 4 Broadcasting services | Directions of Authority | 1297 | 146 | deferred: key provision considered, not in the first eight | key s16: offence of broadcasting a programme prohibited by a written direction of the Authority under s 16(1); the power in (1) is its companion ; existing coverage: 3 encoded, 1 inert1 in sgba-p4-services |
| 17 | Pt 4 Broadcasting services | Public service broadcasting services | 1316 | 79 | deferred | licensee must include programmes provided by the Authority or the Government as its licence conditions require (schools, news, arts, drama and sports) ; existing coverage: 5 encoded, 1 inert1 in sgba-p4-services |
| 18 | Pt 4 Broadcasting services | General requirements in respect of public service programmes | 1336 | 103 | deferred | public service programmes are broadcast without charge or with a subsidy; licensee makes apparatus available to the Authority on request ; existing coverage: 2 encoded, 1 inert1 in sgba-p4-services |
| 19 | Pt 4 Broadcasting services | “Must carry” provision | 1351 | 364 | deferred | must-carry direction: the Authority may require a licensee to carry another provider's service, with notice, 28 days for representations and a 14-day appeal to the Minister; a procedure like s 10 ; existing coverage: 15 encoded, 1 inert1 in sgba-p4-services |
| 20 | Pt 5 Broadcasting apparatus | Licensing of broadcasting apparatus | 1423 | 185 | encoded | key provision, encoded in ba-s20.l4 with tests in ba-s20-tests.l4 |
| 21 | Pt 5 Broadcasting apparatus | Application of certain provisions of Act to broadcasting apparatus licences | 1454 | 19 | deferred | applies ss 10, 12 and 16 to apparatus licences and apparatus licensees with the necessary modifications; a cross-reference ; existing coverage: 1 encoded, 1 inert1 in sgba-p5-apparatus (ba-s12.l4 draws section 12 for a broadcasting licence only.) |
| 22 | Pt 6 Frequency planning | Frequency planning criteria | 1468 | 82 | deferred | six matters the Authority must have regard to in frequency planning; no test ; existing coverage: 7 encoded, 1 inert1 in sgba-p6-p7 |
| 23 | Pt 6 Frequency planning | [Repealed] | 1491 | 7 | inert | repealed by Act 22 of 2016 ; existing coverage: 1 repealed |
| 24 | Pt 6 Frequency planning | Separate licence for use of frequency not required | 1493 | 101 | deferred | a licensee whose broadcasting licence includes the right to use a frequency needs no other licence under this Act or the Telecommunications Act 1999 for that use; a short two-limb exemption ; existing coverage: 1 encoded, 1 inert1 in sgba-p6-p7 |
| 25 | Pt 7 Broadcasting conditions | Transmission area requirements | 1512 | 92 | deferred | licensee must broadcast so that its services are received to the Authority's satisfaction in all or specified parts of Singapore; free-to-air notice if the Authority directs ; existing coverage: 2 encoded, 1 inert1 in sgba-p6-p7 |
| 26 | Pt 7 Broadcasting conditions | Sharing of facilities | 1526 | 205 | deferred | power to direct licensees to coordinate and cooperate in sharing apparatus, facilities, installations and plant ; existing coverage: 3 encoded, 1 inert1 in sgba-p6-p7 |
| 27 | Pt 7 Broadcasting conditions | Inspection and testing of broadcasting apparatus | 1555 | 204 | deferred | power to inspect and test an apparatus licensee's apparatus; directors and employees must assist and answer truthfully ; existing coverage: 5 encoded, 1 inert1 in sgba-p6-p7 |
| 28 | Pt 7 Broadcasting conditions | Provision of building space, etc., by developer or owner of building or land | 1583 | 410 | deferred | direction to a developer or owner to provide building space, access and apparatus where the Authority considers it necessary and is of the opinion apparatus must be installed there; fine up to $10,000; a two-limb AND with a judgment in each limb ; existing coverage: 12 encoded, 1 inert1 in sgba-p6-p7 |
| 29 | Pt 8 Foreign broadcasting services | Orders proscribing unacceptable foreign broadcasting services | 1652 | 164 | deferred | Minister's power to proscribe a foreign broadcasting service by order, after notification by the Authority, which must be satisfied of the matters in (3); an administrative route to the s 30 offence ; existing coverage: 4 encoded, 1 inert1 in sgba-p8-p9-foreign (In ba-s30.l4 an order under this section is one plain input.) |
| 30 | Pt 8 Foreign broadcasting services | Offence of supporting proscribed foreign broadcasting services | 1676 | 315 | encoded | key provision, encoded in ba-s30.l4 with tests in ba-s30-tests.l4 |
| 31 | Pt 9 Declared foreign broadcasting services | Declared foreign broadcasting services | 1735 | 375 | encoded | key provision, encoded in ba-s31.l4 with tests in ba-s31-tests.l4 |
| 32 | Pt 10 Ownership and control of broadcasting companies | Application of this Part to broadcasting company | 1813 | 176 | deferred | application of Part 10 to broadcasting companies and the meanings of broadcasting company and relevant licence (free-to-air, or subscription reaching 50,000 dwelling-houses or more, not a class licence); a helper for key s36 ; existing coverage: 5 encoded, 1 inert1 in sgba-p10-ownership |
| 33 | Pt 10 Ownership and control of broadcasting companies | Special features of broadcasting company | 1860 | 408 | deferred | Authority's approval for appointing a chief executive, director or chairperson of a broadcasting company, and a citizenship requirement for the chief executive and one-half of directors unless the Authority approves; fine up to $50,000 ; existing coverage: 11 encoded, 1 inert1 in sgba-p10-ownership |
| 34 | Pt 10 Ownership and control of broadcasting companies | Application and interpretation of this section and sections 35 to 42 | 1927 | 200 | inert | application and interpretation of ss 35 to 42: applies to all individuals and bodies wherever resident or incorporated, and defines arrangement, share, substantial shareholder and voting share ; existing coverage: 3 encoded, 1 inert1 in sgba-p10-ownership |
| 35 | Pt 10 Ownership and control of broadcasting companies | Control of substantial shareholdings in broadcasting companies | 1966 | 505 | deferred | Minister's approval to become a substantial shareholder or to enter a more-than-5% voting concert arrangement, with 2002 transitional limbs; sibling of key s36 ; existing coverage: 13 encoded, 1 inert1 in sgba-p10-ownership |
| 36 | Pt 10 Ownership and control of broadcasting companies | Control of shareholdings and voting power in broadcasting companies | 2039 | 942 | deferred: key provision considered, not in the first eight | key s36: Minister's approval needed before becoming a 12% controller or an indirect controller of a broadcasting company ; existing coverage: 25 encoded, 1 inert1 in sgba-p10-ownership |
| 37 | Pt 10 Ownership and control of broadcasting companies | Approval of applications | 2212 | 271 | deferred | Minister may approve an application if satisfied of three things (fit and proper person; prudent conduct and compliance; national interest); a short AND of three judgments, then conditions and consequences of refusal ; existing coverage: 12 encoded, 1 inert1 in sgba-p10-ownership |
| 38 | Pt 10 Ownership and control of broadcasting companies | [Repealed] | 2266 | 9 | inert | repealed by Act 31 of 2022 wef 01/11/2022 ; existing coverage: 1 repealed |
| 39 | Pt 10 Ownership and control of broadcasting companies | Objection to existing control of broadcasting company | 2268 | 397 | deferred | Minister may serve a notice of objection on any of six grounds (a flat OR of judgments), with a notice-and-representations procedure ; existing coverage: 13 encoded, 1 inert1 in sgba-p10-ownership |
| 40 | Pt 10 Ownership and control of broadcasting companies | Power to make directions | 2332 | 336 | deferred | Minister's directions to transfer, dispose of or restrict shares after a contravention or a notice of objection, with a freeze on voting rights, issues and payments ; existing coverage: 10 encoded, 1 inert1 in sgba-p10-ownership |
| 41 | Pt 10 Ownership and control of broadcasting companies | Offences, penalties and defences | 2388 | 493 | deferred | offences and penalties for breaches of ss 35, 36, 37(4), 39(5), 40(2) and approval conditions, with two defences (unaware and notified within 14 days; associate's increase) and no defence of lack of intent ; existing coverage: 10 encoded, 1 inert1 in sgba-p10-ownership |
| 42 | Pt 10 Ownership and control of broadcasting companies | Power to obtain information | 2455 | 385 | deferred | Authority's power to require information about shareholders and interests; offence of non-compliance or a knowingly or recklessly false statement ; existing coverage: 9 encoded, 1 inert1 in sgba-p10-ownership |
| 43 | Pt 10 Ownership and control of broadcasting companies | Funds from foreign source for purposes of certain broadcasting service | 2514 | 686 | deferred | prior consent of the Authority to receive funds from a foreign source for a broadcasting company's service, a 7-day reporting duty for unsolicited funds and a share-dealing exception; turns on the inclusive definition of foreign source (F-BA-06) ; existing coverage: 13 encoded, 1 fork, 1 inert1 in sgba-p10-ownership; fork register F-BA-06 |
| 44 | Pt 10 Ownership and control of broadcasting companies | Broadcasting company owned by foreign source | 2620 | 513 | deferred: key provision considered, not in the first eight | key s44: a company must not be granted or hold a relevant licence if the Minister is satisfied of foreign ownership or control, unless the Minister approves ; existing coverage: 14 encoded, 1 inert1 in sgba-p10-ownership |
| 45 | Pt 10 Ownership and control of broadcasting companies | Appeal under this Part | 2710 | 31 | deferred | appeal to the Minister, whose decision is final, against the Authority's refusal of an approval or consent under Part 10 ; existing coverage: 1 encoded, 1 inert1 in sgba-p10-ownership |
| 45A | Pt 10A Online communication service regulation / Div 1 Scope and key concepts | Purpose | 2726 | 86 | inert | purpose of Part 10A (a safe online environment, protection of children, public interest); no operative test ; existing coverage: marked not operative (5 inert1) |
| 45B | Pt 10A Online communication service regulation / Div 1 Scope and key concepts | Application | 2745 | 82 | deferred | application of Part 10A to content provided on an online communication service and accessible by a Singapore end-user, with a carve-out for content published before commencement ; existing coverage: 1 encoded, 1 inert1 in sgba-p10a-d1-d2 |
| 45C | Pt 10A Online communication service regulation / Div 1 Scope and key concepts | When content is provided or communicated on online communication service | 2758 | 67 | deferred | two one-line definitions: content is provided if an end-user can access it, and communicated if an end-user makes it accessible to others ; existing coverage: 2 encoded, 1 inert1 in sgba-p10a-d1-d2 |
| 45D | Pt 10A Online communication service regulation / Div 1 Scope and key concepts | Meaning of “egregious content” | 2775 | 571 | deferred | meaning of egregious content: eight categories joined by OR (a to h, with nested (e)(i) and (ii)); a helper box inside keys s45E and s45H ; existing coverage: 17 encoded, 1 inert1 in sgba-p10a-d1-d2 (In ba-s45e.l4 egregious content is one plain input, not a helper; ba-s45h.l4 uses the words only inside its inputs.) |
| 45E | Pt 10A Online communication service regulation / Div 2 Offences involving egregious content | Offence of not stopping egregious content on online communication service | 2889 | 313 | encoded | key provision, encoded in ba-s45e.l4 with tests in ba-s45e-tests.l4 |
| 45F | Pt 10A Online communication service regulation / Div 2 Offences involving egregious content | Offence of not stopping access to online communication service | 2950 | 365 | deferred | twin of s 45E for an internet access service provider that fails a section 45I blocking direction; same shape, penalty of $20,000 a day up to $500,000 ; existing coverage: 13 encoded, 1 inert1 in sgba-p10a-d1-d2 |
| 45G | Pt 10A Online communication service regulation / Div 2 Offences involving egregious content | Defence | 3020 | 74 | encoded | defence to ss 45E(1) and 45F(1), encoded for s 45E(1) as a second decision of ba-s45e.l4 with tests in ba-s45e-tests.l4 (fork F-LB-10); s 45F(1) is not encoded |
| 45H | Pt 10A Online communication service regulation / Div 2 Offences involving egregious content | Section 45H direction | 3034 | 341 | encoded | key provision, encoded in ba-s45h.l4 with tests in ba-s45h-tests.l4 |
| 45I | Pt 10A Online communication service regulation / Div 2 Offences involving egregious content | Section 45I blocking direction | 3107 | 94 | deferred | Authority may direct an internet access provider to stop access to a service whose provider failed a section 45H direction; two conditions joined by AND ; existing coverage: 4 encoded, 1 inert1 in sgba-p10a-d1-d2 |
| 45J | Pt 10A Online communication service regulation / Div 2 Offences involving egregious content | Duty to comply | 3131 | 107 | deferred | duty to take all reasonably practicable steps to comply with a section 45H direction or section 45I blocking direction, and immunity for acts done with reasonable care and in good faith ; existing coverage: 2 encoded, 1 inert1 in sgba-p10a-d1-d2 (In ba-s45e.l4 failing the duty to comply with a section 45H direction is one plain input.) |
| 45K | Pt 10A Online communication service regulation / Div 3 Regulated online communication services | Regulated online communication service | 3149 | 219 | deferred | Authority may designate an online communication service as a regulated one after taking two matters into account and being satisfied; notice and revocation ; existing coverage: 6 encoded, 1 inert1 in sgba-p10a-d3 |
| 45L | Pt 10A Online communication service regulation / Div 3 Regulated online communication services | Online Code of Practice for regulated online communication service | 3187 | 733 | deferred | Authority's power to issue, amend or revoke online Codes of Practice under Minister's rules, and what a code may provide ; existing coverage: 17 encoded, 1 inert1 in sgba-p10a-d3 |
| 45M | Pt 10A Online communication service regulation / Div 3 Regulated online communication services | Duty of regulated online communication service provider | 3316 | 262 | deferred | duty of a provider of a regulated service to take all reasonably practicable steps to comply with the online Code, with the burden on the provider; a precondition inside key s45N ; existing coverage: 9 encoded, 1 inert1 in sgba-p10a-d3 |
| 45N | Pt 10A Online communication service regulation / Div 3 Regulated online communication services | Regulatory action | 3361 | 195 | deferred: key provision considered, not in the first eight | key s45N: the Authority's power to order a financial penalty or direct remedial steps against a provider that has failed its duty under the online Code ; existing coverage: 5 encoded, 1 inert1 in sgba-p10a-d3 |
| 45O | Pt 10A Online communication service regulation / Div 3 Regulated online communication services | Procedure for regulatory action under section 45N | 3390 | 204 | deferred | notice, representations (at least 14 days), decision and effect for action under s 45N(1); drawn as a box inside key s45N ; existing coverage: 7 encoded, 1 inert1 in sgba-p10a-d3 |
| 45P | Pt 10A Online communication service regulation / Div 4 Administrative and general provisions | Regulations | 3430 | 62 | deferred | power to make Part 10A regulations with the Minister's approval ; existing coverage: 2 encoded, 1 inert1 in sgba-p10a-d4 |
| 45Q | Pt 10A Online communication service regulation / Div 4 Administrative and general provisions | Incorporation by reference | 3443 | 489 | deferred | incorporation of external material by reference into Part 10A subsidiary legislation and online codes, with certification and Gazette notice ; existing coverage: 16 encoded, 1 inert1 in sgba-p10a-d4 |
| 45R | Pt 10A Online communication service regulation / Div 4 Administrative and general provisions | Interface with other laws and civil liability | 3524 | 246 | deferred | Electronic Transactions Act limit on liability applies except to ss 45E, 45F and 45N; no civil right of action from ss 45J or 45M; four cases in which an accessing person is disregarded as a Singapore end-user ; existing coverage: 9 encoded, 1 inert1 in sgba-p10a-d4 (In ba-s45e.l4 and ba-s45h.l4 the four circumstances of subsection (3) are folded into the Singapore end-user inputs and are not drawn.) |
| 45S | Pt 10A Online communication service regulation / Div 4 Administrative and general provisions | Modification of section 50 | 3571 | 79 | deferred | raises the fine to $1 million for a regulated provider's s 50 offences and extends the s 50(1) power to documents held outside Singapore ; existing coverage: 2 encoded, 1 inert1 in sgba-p10a-d4 |
| 45T | Pt 10A Online communication service regulation / Div 4 Administrative and general provisions | Interpretation of this Part | 3585 | 384 | inert | interpretation of Part 10A (advocate, child under 18, harm, social media service, user-generated content, continuing obligation, Singapore end-user link) ; existing coverage: 10 encoded, 1 inert1 in sgba-p10a-d4 (In ba-s45e.l4 subsection (4), the Singapore end-user link, is folded into input 1.) |
| 46 | Pt 11 Offences and penalties | Offences relating to licensable broadcasting services | 3664 | 68 | deferred | penalty table for contravening s 8(1): fine up to $200,000 or 3 years or both and $10,000 a day continuing; the test is s 8(1), key s8 ; existing coverage: 1 encoded, 1 inert1 in sgba-p11-offences |
| 47 | Pt 11 Offences and penalties | Offences relating to installation, sale, import or possession of broadcasting apparatus | 3673 | 62 | deferred | penalty for contravening s 20(1)(a), (b) or (c): fine up to $40,000 or 3 years or both and forfeiture of apparatus; the test is s 20(1), key s20 ; existing coverage: 1 encoded, 1 inert1 in sgba-p11-offences |
| 48 | Pt 11 Offences and penalties | Offences relating to unauthorised decoders and unauthorised reception of encrypted programmes | 3683 | 296 | encoded | key provision, encoded in ba-s48.l4 with tests in ba-s48-tests.l4 |
| 48A | Pt 11 Offences and penalties | Civil action in relation to unauthorised decoders and decoded programmes | 3737 | 227 | deferred | civil action by the lawful provider or copyright owner for loss from an unauthorised decoder or a decoded programme, within 6 years (F-BA-04); a civil three-limb AND, not an offence ; existing coverage: 7 encoded, 1 fork, 1 inert1 in sgba-p11-offences; fork register F-BA-04 |
| 49 | Pt 11 Offences and penalties | Offence of hindering employee or agent of Authority | 3776 | 45 | deferred | offence of obstructing or hindering an employee or agent of the Authority; fine up to $5,000 ; existing coverage: 1 encoded, 1 inert1 in sgba-p11-offences |
| 50 | Pt 11 Offences and penalties | Power of Authority to requisition information | 3786 | 222 | deferred | Authority's power to require documents and information by notice, and offences of non-compliance, destroying documents or a false statement ; existing coverage: 6 encoded, 1 inert1 in sgba-p11-offences |
| 51 | Pt 11 Offences and penalties | Power of police officer and other authorised persons against unlicensed broadcasting service or apparatus | 3819 | 229 | deferred | entry, inspection and seizure by a police officer or authorised employee on reasonable grounds to believe one of three things, and forfeiture if unclaimed within 2 months; an enforcement power ; existing coverage: 8 encoded, 1 inert1 in sgba-p11-offences |
| 52 | Pt 11 Offences and penalties | Power of arrest and search | 3860 | 150 | deferred | Authority officers' power of arrest without warrant and search; ss 30, 46, 47 and 48 offences are arrestable ; existing coverage: 5 encoded, 1 inert1 in sgba-p11-offences |
| 53 | Pt 11 Offences and penalties | No entitlement to costs or damages | 3890 | 80 | deferred | no costs or damages for a seizure unless made without reasonable or probable cause ; existing coverage: 1 encoded, 1 inert1 in sgba-p11-offences |
| 54 | Pt 11 Offences and penalties | Offence against other laws | 3900 | 66 | deferred | saving: other laws and higher penalties still apply, but no person is punished twice for the same offence ; existing coverage: 3 encoded, 1 inert1 in sgba-p11-offences |
| 55 | Pt 11 Offences and penalties | Conduct of proceedings by officers | 3914 | 42 | deferred | proceedings may be conducted by an Authority or Government officer with the Public Prosecutor's authorisation ; existing coverage: 1 encoded, 1 inert1 in sgba-p11-offences |
| 56 | Pt 11 Offences and penalties | Corporate offenders and unincorporated associations | 3926 | 457 | deferred: key provision considered, not in the first eight | key s56: an officer, partner or association officer is guilty with the body when the offence was committed with their consent or connivance or is attributable to their neglect ; existing coverage: 9 encoded, 1 inert1 in sgba-p11-offences |
| 57 | Pt 11 Offences and penalties | Composition of offences | 3990 | 53 | deferred | composition of offences prescribed as compoundable, for up to $1,000 ; existing coverage: 2 encoded, 1 inert1 in sgba-p11-offences |
| 58 | Pt 11 Offences and penalties | Jurisdiction of court | 4000 | 44 | deferred | District Court and Magistrate's Court jurisdiction to try any offence under the Act and impose the full penalty ; existing coverage: 1 encoded, 1 inert1 in sgba-p11-offences |
| 59 | Pt 12 Miscellaneous provisions | Appeal to Minister | 4014 | 218 | deferred | appeal to the Minister against the Authority's decisions, codes or directions; decision complied with pending appeal; Minister's decision final ; existing coverage: 7 encoded, 1 inert1 in sgba-p12-misc |
| 60 | Pt 12 Miscellaneous provisions | Exemption | 4051 | 66 | deferred | Minister's power by Gazette order to exempt any person or class from any provision of the Act and shares from ss 35 or 36; one exception limb inside key s20 ; existing coverage: 3 encoded, 1 inert1 in sgba-p12-misc (In ba-s8.l4 an exemption order under section 60(b) is one plain input.) (In ba-s20.l4 an order under section 60(b) is one plain input, as in ba-s8.l4.) |
| 61 | Pt 12 Miscellaneous provisions | Equipment of licensee not subject to distress, etc. | 4066 | 70 | deferred | a licensee's equipment is not subject to distress or insolvency process without the Minister's written approval; not for class licensees ; existing coverage: 2 encoded, 1 inert1 in sgba-p12-misc |
| 62 | Pt 12 Miscellaneous provisions | International dealings of Authority | 4079 | 88 | deferred | Authority's power to enter arrangements with foreign broadcasting authorities and international agencies for three purposes ; existing coverage: 4 encoded, 1 inert1 in sgba-p12-misc |
| 63 | Pt 12 Miscellaneous provisions | Government’s right to determine international relations | 4096 | 68 | deferred | the Government's right to determine international relations, and the duty of the Authority and licensees to comply with international agreements on broadcasting ; existing coverage: 2 encoded, 1 inert1 in sgba-p12-misc |
| 64 | Pt 12 Miscellaneous provisions | Service of documents | 4110 | 984 | deferred | service of documents on individuals, partnerships, bodies corporate and associations by hand, post, fax, email or electronic notice, and when service takes effect; administrative ; existing coverage: 32 encoded, 1 inert1 in sgba-p12-misc |
| 64A | Pt 12 Miscellaneous provisions | Financial penalties, etc., payable to Consolidated Fund | 4274 | 45 | deferred | fines under s 12(1) and financial penalties under s 45N(1) are recoverable as simple contract debts and paid into the Consolidated Fund ; existing coverage: 3 encoded, 1 inert1 in sgba-p12-misc |
| 65 | Pt 12 Miscellaneous provisions | Amendment of First, Second and Third Schedules | 4287 | 43 | deferred | Minister's power to amend the First, Second or Third Schedule by Gazette notification ; existing coverage: 2 encoded, 1 inert1 in sgba-p12-misc |
| 66 | Pt 12 Miscellaneous provisions | Regulations | 4296 | 43 | deferred | power of the Authority, with the Minister's approval, to make regulations ; existing coverage: 3 encoded, 1 inert1 in sgba-p12-misc |
| 67 | Pt 12 Miscellaneous provisions | [Repealed] | 4309 | 7 | inert | repealed by Act 22 of 2016 ; existing coverage: 1 repealed |
| 68 | Pt 12 Miscellaneous provisions | Transitional and saving provisions | 4311 | 224 | inert | transitional and saving provisions tied to events before 1 January 2003 (acts, documents and licences of the predecessor authority); historical, unlike s 2C ; existing coverage: 5 encoded, 1 inert1 in sgba-p12-misc |
| First Schedule | Schedules | Broadcasting apparatus (Sections 2(1) and 65(1)) | 4342 | 57 | deferred | list of broadcasting apparatus: one item, the television receive-only satellite receiving system, with its definition; data used by key s20 ; existing coverage: 2 encoded, 1 inert1 in sgba-sched (In ba-s20.l4 the list is part of one plain input.) |
| Second Schedule | Schedules | Licensable broadcasting services (Sections 2(1) and 65(1)) | 4359 | 135 | deferred | list of twenty licensable broadcasting services and the sentence that a delivery system is not licensable by reason only of providing facilities or expertise; data used by key s8 ; existing coverage: 21 encoded, 1 inert1 in sgba-sched |
| Third Schedule | Schedules | Relevant licensable broadcasting service (Sections 31(6) and 65(1)) | 4391 | 32 | deferred | table of relevant licensable broadcasting services and the providers specified for them; used by s 31(6) in key s31 ; existing coverage: 2 encoded in sgba-sched (In ba-s31.l4 the table is part of one plain input.) |
| Fourth Schedule | Schedules | Online communication services (Sections 2A(1), 2B(1), 2C and 2D(1) and (4)) | 4404 | 98 | deferred | online communication services (social media service, app distribution service) and the definitions of app and app distribution service; used by s 2A ; existing coverage: 5 encoded, 3 inert1 in sgba-p1-online |
| Legislative History | Back matter | Legislative History, abbreviations and Comparative Table | 4432 | 1223 | inert | not part of the Act (its own words, line 4436): legislative history, abbreviations and the comparative table of 2012 and 2020 section numbers ; existing coverage: marked not operative (1 inert1) |
