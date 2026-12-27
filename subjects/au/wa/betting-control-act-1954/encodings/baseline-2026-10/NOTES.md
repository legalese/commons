# Betting Control Act 1954 (WA) — baseline encoding

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `bca-gambler.l4` | `bca-gambler-law.l4` | 17 |
| `bca-qa.l4` | `bca-qa-law.l4` | 25 |

- **The 42 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 170 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

## Method

**Method: baseline.** Written straight from the deposited text with the
`writing-l4-rules` skill, from the seat of the individual to whom the law is
applied, with the design defaults ruled on 2026-10-18. No REFUSE. No pipeline, no
coverage table, no independent test pass, no human gate. Not for public use as
advice.

There was no earlier encoding of this Act.

## Edition

The compilation incorporating amendments to the Gambling Legislation Amendment
Act 2024 (No. 53 of 2024), as deposited at
`../../registers/source-bundle/mrdoc_48877.txt` (retrieved 7 September 2026).

The deposit's uncommenced provisions table lists most of the TAB (Disposal) Act
2019 (No. 21 of 2019) as "To be proclaimed". Part 1A (wagering licences, inserted
by s 47 of that Act) is in force; s 23 still names RWWA.

No regulations are deposited, so the following are asked as facts:

- the Betting Control Regulations' rules on telephone and internet betting with a
  bookmaker (s 12(3b));
- the prescribed prohibited events or contingencies (s 4(1));
- whether betting on an event is permitted by another State's or Territory's law
  (s 27A(1));
- social gambling and permitted gaming (borrowed from the Gaming and Wagering
  Commission Act 1987, s 23(1)(e)).

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `bca-cases-gambler.l4` 39 of 39, `bca-qa-cases.l4` 131 of 131: **170 of 170 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

One module (`bca-gambler.l4`, 17 exported questions) and one case file
(`bca-cases-gambler.l4`). 39 assertions satisfied, 0 errors, 0 warnings, with
the stable `l4` from VS Code extension 1.6.98 (`runcases.py`: written 39,
satisfied 39, errors 0).

## Seat

**The gambler**: the individual in WA who bets on races and other events, by app,
at the TAB, with a bookmaker or with friends, and the child who wants to. Most of
the Act addresses operators: the wagering licensee, bookmakers, RWWA, racing clubs,
licensed premises. But it also lays offences directly on "a person" who bets
(ss 23, 24, 27A) and on a child (s 22), which the Interactive Gambling Act 2001
does not. The encoding asks what the Act makes of my bet, what I can be fined,
what an operator may not do to me, and what a court can order against bookmakers
betting with me.

The 2026-10-18 defaults:

- **The Act alone, plus the instruments that set its numbers.** Followed.
  - The fines are in the Act.
  - No regulations are deposited; what they would decide is asked as a fact (see
    Edition).
- **The actors the text names.** Followed: RWWA (the TAB), the wagering licensee,
  a bookmaker (licensed under the Act), an "authorised person" under s 27A, the
  Magistrates Court, the stewards and the Commission.
  - Two operators the text does not name are added because the gambler meets them:
    - "an unlicensed bookmaker" (the s 24(1)(b) description);
    - "a friend or workmate, privately" (for s 23(1)(e)).
- **A judgment the law hands to someone else is answered conditionally.**
  Followed:
  - the Magistrates Court's satisfaction under s 25(1) and its opinion that I
    have not reformed (s 25(2));
  - "apparently" under 18 or drunk (s 21);
  - whether the bookmaker takes the bet as the Act allows.
- **The Act's own definitions worked out; borrowed terms asked as facts.**
  - Worked out: "interstate or offshore bet", "authorised person" and
    "permitted event or contingency" (all s 27A(1)).
  - "Bookmaker" (s 4(1)) is the choice of operator.
  - Asked as facts: social gambling and permitted gaming (Gaming and Wagering
    Commission Act 1987), metropolitan region (Planning and Development Act 2005).
- **One case is the text's natural unit.** Followed: one bet.
  - Simplification: limb (c) of "interstate or offshore bet" ("with a person who
    is outside the State") is read as the operator being licensed outside WA
    (interstate or offshore). The encoder's reading.
- **The Act's own terms, each with a plain gloss.** Followed in comments and
  `@desc` lines.
- **Operative sections in; machinery out.** Followed. Out:
  - licensing (Parts 1A and 2, except as glosses);
  - levies and totalisator finance (Part 3);
  - race fields;
  - operators' and premises' duties;
  - search, evidence and discipline;
  - the Commission, regulations and transitional Part 6.

## The lives

- **jake k080** (1 September 2045, aged 39): Lotto on Saturdays, the casino on
  paydays, then betting apps. *Is this betting lawful?* The scenario does not say
  which apps or events; the encoder takes three.
  - The TAB app on a race at Ascot: lawful. Asserted.
  - An app licensed in the Northern Territory on an AFL match in Melbourne:
    `uncertain`. It is no offence under s 27A, but ss 23(1) and 24(1)(b), read
    literally, reach it (see finding 2). Asserted.
  - An offshore site the Commission has not exempted, which he knows is
    unlicensed: an offence under s 27A(2), with a fine of up to $10,000. Asserted.

  Lotto (Lotteries Commission Act 1990) and the casino (Casino Control Act 1984)
  fall under other Acts. The online-supply side (which apps may lawfully be offered
  to him at all) is the Interactive Gambling Act 2001 baseline's.
  - His daughter Ruby (12) betting on the TAB app, or asking him to put a bet on,
    is the encoder's illustration: she commits an offence (s 22, up to $2,000),
    and he does if he places it (s 22A, up to $10,000). Asserted.

## Why this scope

The plan entry cites "Part 2 — other licences, approvals and permits". Part 2 is
bookmakers' licensing, which reaches the gambler only through the definition of
"bookmaker" (a licence holder) and the racecourse rules in s 12. The question the
event asks, "which gambling is lawful", is answered in Part 4: ss 22, 23, 24 and
27A. So those are the core, with Part 2 used for the definition and s 12. Part 4's
other provisions that fall on the individual are in, as are what an operator may
not do to them (ss 10J(2), 21), the s 25 order and s 32 disputes.

## What the Act turns out to say

1. **The gambler can commit offences under this Act, unlike under the
   Interactive Gambling Act.**
   - Betting in WA outside the permitted channels: s 23(1), up to $100,000.
   - Betting with an unlicensed bookmaker: s 24(1)(b), up to $100,000.
   - Betting with a licensed bookmaker otherwise than in accordance with the Act:
     s 24(1)(c), up to $100,000.
   - Making an interstate or offshore bet with an operator one knows is not
     authorised, or on an event that is not permitted: s 27A(2), (2A), up to
     $10,000 each.

   This is consistent with the Interactive Gambling Act baseline, whose finding 1
   is that the player commits no offence under *that* Act. Asserted.
2. **Interstate betting apps are not clearly lawful on the text.**
   - s 4(1) "bookmaker" requires "a current bookmaker's licence", and a "licence"
     is one "issued under this Act". So an app licensed only in another State is
     not a "bookmaker".
   - s 23(1)(d) excuses only the totalisator, a fixed odds bet with RWWA and a
     bookmaker.
   - s 24(1)(b) reaches betting with a person carrying on business as a bookmaker
     without a current bookmaker's licence.
   - Yet s 27A treats a person licensed in another State as an "authorised
     person", and makes an interstate bet an offence only when the operator is not
     authorised or the event is not permitted. That implies the rest are not
     offences.

   The encoding does not guess which reading a court would take. Such bets come out
   `uncertain`, with the literal reading's $100,000 as the most they expose one to.
   A bet with an interstate app on an event *in* WA is not an "interstate or
   offshore bet" at all (s 27A(1)(a)), so s 27A gives it no shelter. Asserted.
3. **A fixed odds bet with a wagering licensee is not named in s 23(1)(d).**
   - s 23(1)(d)(ii) names "a fixed odds bet with RWWA", but Part 1A (in force)
     licenses a wagering licensee to conduct fixed odds betting.
   - Most of the TAB (Disposal) Act 2019 is uncommenced. Presumably it would
     extend s 23 (an inference; the uncommenced text is not deposited).
   - A wagering licensee's totalisator bet is lawful under s 23(1)(d)(i).

   Asserted (`uncertain` for fixed odds, lawful for the totalisator).
4. **"Offshore bet" in s 27A(2) is undefined.** The defined term is "interstate
   or offshore bet". The encoding reads (2) as using the defined term; read
   narrowly, (2) would reach only bets placed outside Australia. Asserted on the
   encoder's reading.
5. **Children are offenders, and so is the adult who helps.**
   - A person under 18 who bets with a racecourse totalisator, a licensed
     bookmaker or RWWA, or asks someone to place or collect a bet, commits an
     offence: s 22, up to $2,000.
   - An adult who knowingly places a bet or collects winnings for someone
     apparently under 18 commits one too: s 22A, up to $10,000.
   - s 22 does not name the wagering licensee, nor interstate or offshore
     operators. A child's bet with them is not a s 22 offence (an inference from
     silence; not asserted).

   Asserted for the TAB and the s 22A fine.
6. **WA has a court-ordered betting exclusion, s 25.**
   - The Magistrates Court, if satisfied that "by excessive betting" a person is
     likely to be impoverished so that they "or any member of the family ... is in
     want", may order that no bookmaker bet with them for up to one year.
   - The order is renewable while the person has not reformed.
   - RWWA, totalisator operators and bookmakers must honour it after notice
     (s 25(3)).
   - The Act does not say who may ask for the order.
   - The person named commits no offence by betting. Anyone who places a bet for
     them commits one: s 23(2), up to $20,000.

   This bears on jake k081, where Chloe "finds none in WA" (that event is not in
   this Act's plan entry). The Casino Control Act baseline is right that the
   casino Act has no family application, but this Act has a court order against
   betting. It does not reach the casino or online apps licensed elsewhere. Asserted
   for the one-year limit, renewal, the silence on applicants and the lack of an
   offence on the person named.
7. **Operators may not knowingly take bets from a person apparently under 18 or
   drunk** (s 21(1), (3)). The wagering licensee may not give credit (s 10J(2)).
   s 29 says the same for RWWA by reference to s 63 of the RWWA Act (not
   deposited). Asserted.
8. **Some offences carry no stated penalty.** Taking a child or liquor into a
   place where a totalisator is operating, and placing a TAB bet for a barred
   person (s 21(2)(b)-(d)), carry no penalty of their own. The s 30(1)(b) general
   maximum of $5,000 applies. Asserted for liquor.
9. **Disputes with a racecourse bookmaker go first to the stewards.** An appeal
   lies to the Commission within 3 days (metropolitan racecourse) or 7 days
   (elsewhere). The undisputed part of a bet must be paid (s 32(3)). Asserted.
10. **On conviction for betting contrary to the Act, money found on the offender
    and proved to be from that betting must be forfeited** (s 28(2)). Asserted.

## What would need doing before this is worth anything

- Deposit the regulations made under s 33 (not deposited; their title and year
  are not in the deposit). The Act points to them for the telephone and internet
  betting rules for bookmakers (s 12(3b)), the prohibited events (s 4(1)) and the
  prescribed Rules of Betting (s 30).
- Deposit the Gaming and Wagering Commission Act 1987, for social gambling and
  permitted gaming (s 23(1)(e)).
- Settle the interstate-app question in finding 2 with authority (case law or the
  regulator's published position). Until then the encoding's most common modern
  case comes out `uncertain`.
- Check the uncommenced TAB (Disposal) Act 2019 provisions, and whether a wagering
  licence has been granted, before relying on findings 3 and 7.
- An independent test pass and the two human gates.

## Q&A layer (seat and situations as parameters)

Added 6 November 2026, following the Graffiti Vandalism Act encoding's design (D2, D4, D8 and D8.1-D8.15 in `subjects/au/wa/graffiti-vandalism-act-2016/encodings/baseline-2026-10/NOTES.md`). The layer is `bca-qa.l4` (imports `prelude`, `bca-gambler`); its cases are `bca-qa-cases.l4`. The baseline's files are unchanged: the layer adds, and replaces nothing.

**Roles** (`DECLARE Role`, in the first person; every exported question takes `my role` first, `@desc Which of these describes you`, and answers `does not arise for you` for a role it is not about without reading any other input):

- `I bet, or want to bet, on races or other events`: the baseline's seat, the gambler and the child who wants to bet. All 17 baseline exports are asked, each calling the baseline function (17 questions).
- `I am a bookmaker licensed under the Act, or a bookmaker's licensed manager or employee`: s 12 (where and when on a racecourse), s 21(1) (a person apparently under 18 or drunk), s 25(3) (a court order naming a person) and s 32 (disputes) lay duties on the bookmaker and those acting for one (8).

RWWA, the wagering licensee, the Gaming and Wagering Commission, the stewards, the racing club, the Magistrates Court and the police are never a seat: what they may or must do appears as what it means for the person asking (the baseline's "what the operator may not do to me"). The person who places a bet for a child (s 22A) or keeps watch (s 26B) is the gambler's "Something I might do", as the baseline has it. The Act does not say who may apply for a s 25 order, so a family member is not a seat.

**Situation inputs** (all BOOLEAN, each straight after `my role`; FALSE gives `does not arise for you` without reading anything else; same name, type and `@desc` wherever taken):

| Input | Role | Does not arise when | Questions |
|---|---|---|---|
| `there is a dispute about a bet made with a bookmaker on a racecourse` | both | FALSE | the gambler's two of s 32(2), (3); the bookmaker's three of s 32(2), (3), (4)(a) |
| `a court has ordered under s 25 that no bookmaker bet with me` | the gambler | FALSE | renewal (s 25(2)); whether betting under the order is my offence (s 25(3)) |
| `I have been convicted of betting contrary to the Act` | the gambler | FALSE | forfeiture of the money (s 28(2)) |
| `I have been given notice of a s 25 order naming a person` | the bookmaker | FALSE | whether it stops me betting with this person; the $20 000 fine (s 25(3)) |

The other questions arise in every situation of their role and take none: what the Act makes of a bet and its fine, the s 27A definitions, the fines table, s 21, s 10J, whether a s 25 order can be made, its length and who may apply; for the bookmaker, s 12 and s 21.

**Decisions.**

- **Q1. One dispute input for both roles.** s 32 runs from "a question or dispute as to whether a bet alleged to have been made with a bookmaker on a racecourse was so made, or as to the amount payable"; the gambler and the bookmaker are parties to the same dispute, so the input has one neutral name and `@desc`. The baseline's `the amount I say is payable` is asked as `the amount claimed on the bet` for the same reason.
- **Q2. s 28(2)'s conviction is a situation.** The baseline's first input, `convicted of betting contrary to the Act`, is the situation `I have been convicted of betting contrary to the Act`; the baseline function is called with TRUE once it holds.
- **Q3. s 25(3) from the bookmaker's seat runs "after notice".** The situation is the notice of an order; within it, whether the order stops me is whether the person is the one named. A person not named is not stopped by the order, which says nothing of the rest of the Act.
- **Q4. s 12 is a helper here**, since the baseline asks it only as the gambler's single fact `the bookmaker takes it as the Act allows`. The bookmaker needs a permit (s 12(1)), the part set apart, a race day or an approved time (s 12(3)), and a steward present (s 12(3a)) unless the bet is by telephone or internet under the regulations (s 12(3b)). The s 4B sporting-event exception is not covered; the question text says so.
- **Q5. s 21(1) states no penalty, so s 30(1)(b)'s $5 000 applies.** The bookmaker's s 21 question calls the baseline's `May a bookmaker or the TAB take my bet`, so the two seats answer alike on the same facts (mirror cases).
- **Q6. Answer types** follow gva-seat.l4: `Yes or no`, `Amount`, `Days` (`within` HAS days), `Years` (`up to` HAS years) and `What the Act makes of it`, which maps the baseline's four values one by one, with no OTHERWISE, from "my"/"I" to "you".
- **Q7. Not tested by an ASSUMEd value:** the baseline reads `Who I bet with` and `Something I might do` through OTHERWISE, so a read of an ASSUMEd bet or thing before the role would not show in the cases (graffiti D8.8). The parameter script and the code show that each question reads the role, and then any situation, first.

- **Q8. The facts of a bet are asked as separate inputs, not as the baseline's `My bet` record** (fixed 6 November 2026, after verification). The six questions about a bet took `my bet`, of the baseline's `My bet`: an operator of 8 values and 10 yes/no fields, 8 192 combinations. The site's form drops a question for a role it is not about only after trying every combination of its open yes/no and choice inputs, and gives up past 1 024, so for the bookmaker all six stayed on the form, open, in every state (verification: 168 ground-truth issues). Each question now takes only the facts the baseline rule it calls reads, and the layer builds the baseline's record from them (`the bet for`) and calls the baseline's rules, which are not restated:

  | Input | Type | Baseline field(s) it stands for |
  |---|---|---|
  | `who I bet with, and how` | `Who I bet with, and how` (12 values) | `who I bet with`, with the one fact the baseline reads for that operator alone folded in: fixed odds for the wagering licensee (s 23(1)(d)), the bookmaker taking the bet as the Act allows (ss 12(3), (3b), 24(1)(c)), social gambling or permitted gaming with a friend (s 23(1)(e)), knowing an unexempted offshore operator is not authorised (s 27A(2); for every other operator outside WA the operator is authorised, so the knowledge is not read) |
  | `my age in years` | NUMBER | `my age in years` |
  | `I am in WA when I make the bet` | BOOLEAN | `I am in WA when I make it` |
  | `I make the bet by telephone or online` | BOOLEAN | `I make it by telephone or online` |
  | `the event is outside WA` | BOOLEAN | `the event is outside WA` |
  | `the Commission has approved bookmaking on the event under s 4B`, `betting on the event is permitted by the law of another State or Territory`, `the event is a prescribed prohibited event or contingency` | BOOLEAN | the same three fields |

  A fact a question's baseline rule does not read is passed as FALSE (the age as 18), and the helpers that map the layer's operator list every value with no OTHERWISE. The largest questions (the s 27A offence, what the Act makes of the bet, and its fine) have 768 combinations; the interstate question 48, the authorised-person question 12, the permitted-event question 8. The fixtures stay records: each is given to the layer in the separate inputs and the answer asserted equal to the baseline export's on the fixture's own record, which says "fixed odds" and "online" whatever the operator, so the cases show the folding changes no answer; seven new equality and hand-worked cases cover the operators whose folded fact the fixtures did not (the wagering licensee at fixed odds and on a totalisator, an unexempted offshore operator not known to be unauthorised, a prohibited event).

**Not covered for the bookmaker.** Licensing and its conditions (Part 2), advertising (s 21(1)(e)), the levies, the duties of RWWA staff and licensed premises, a bookmaker's own staff (s 12(4), (4a)), the s 4B sporting-event exception to s 12(3), the s 32(5) direction, discipline (s 32A), and the regulations (not deposited).

**Cases** (`bca-qa-cases.l4`, 131): 77 for the gambler (21 of them asking the baseline export on the same facts; 14 added with Q8); 19 for the bookmaker, with mirror cases of the gambler's s 21 and s 32 cases; 25 asking each of the 25 questions for the role it is not about, every other input ASSUMEd; 10 asking each question with a situation input with that situation FALSE, every later input ASSUMEd.

**Checks** (stable `l4` of VS Code extension 1.6.98, `JL4_LIBRARY_PATH` unset): `l4 run` gives 0 errors and 0 warnings for `bca-gambler.l4`, `bca-cases-gambler.l4` (39 of 39, unchanged), `bca-qa.l4` and `bca-qa-cases.l4` (131 of 131); `l4 check bca-qa.l4` succeeds. A parameter script (scratchpad `check_params.py`) lists the 25 exports with their inputs and confirms that `my role` is first everywhere, that each situation input is second wherever it appears, that every input name has one type and one `@desc` across the file, and that no input is DEONTIC or EVENT.

