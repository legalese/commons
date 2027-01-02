# Encoding guide for Claude sessions

21 October 2026. For any session that helps encode law in `legalese/commons`.
Read it after [`AGENTS.md`](AGENTS.md), which says what this repository is.
This guide is the one home for the rules on encoding and contributing, and `AGENTS.md` does not repeat them.
Older briefs and notes cite these rules as `CLAUDE.md` (now `AGENTS.md`) or `docs/ENCODING-GUIDE.md` (now this file), by the dates given here.

---

## 1. Before you start

1. **Load the L4 skills.**
   - **`encoding-a-subject`** is the workflow for encoding an Act, a regulation or a contract and filing it here. Start with it for any request to "encode" something. It comes with this repository, in [`.claude/skills/encoding-a-subject/`](.claude/skills/encoding-a-subject/SKILL.md), so a session started in a Commons checkout has it.
   - **`writing-l4-rules`** is the language. It comes from the L4 plugin in `legalese/l4-ide`:

     ```
     /plugin marketplace add legalese/l4-ide
     /plugin install l4-computational-law@legalese
     ```
2. **Check with the main release of `l4` that this repository pins.** [`.github/check-encoding/pinned-builds`](.github/check-encoding/pinned-builds) names it, and it is the build that CI checks with; it changes only in a pull request of its own, after the whole repository has been run with the newer build. Usually it is the release in the current L4 VS Code extension, whose **L4: Install L4 CLI** command puts it on your `PATH`; when a newer release is out, `check.sh` says which build to use and where to get it. The skill's [`check.sh`](.claude/skills/encoding-a-subject/check.sh) checks an encoding with it. `l4 --version` names the build, with `main` in the brackets; a build that does not say `main` is a pre-release. Legalese Cloud runs main releases, so an encoding that only a pre-release `l4` accepts cannot be deployed or used on the website. Write the release's name in `encoding.json` as `target`, such as `"target": "l4-ide-build-121"` for `1.7.121 (main, …)`. Leave `JL4_LIBRARY_PATH` unset.
3. **Find out what already exists.** Before you write anything for an Act, look in `subjects/<jurisdiction>/<slug>/encodings/`. A second encoding of a law sits beside the others as an equal; it never replaces one.
4. **Take your work from the priorities and the ledger** (sections 6 and 7), not from whatever looks interesting.

## 2. Whose seat

An encoding answers the questions that people ask about the law that applies to them. The position of the person who asks is a **seat**.

**The law itself is encoded from no seat (ruled 2026-12-23).** Each seat is a file on top of it (section 3), and the rules below are about those files.

This is the rule of 2026-10-18:

**Every encoding answers from the seat of the individual to whom the law is applied** — the employee, the vehicle owner, the accused, the heir, the applicant — never the regulator, the court, the insurer or the department.
Decisions are phrased as that person would ask them ("Must I …?", "Am I …?", "What can I be made to pay?"), and the facts are ones that person could state.
In the individual's seat, where a provision addresses only an official, encode what it means for the individual: what may be done to them, what they must be given, by when.
Record the seat in the encoding's NOTES.md.

That individual may also be, for example, the tenant, the driver or the pensioner, and may ask "Am I entitled to …?", "How much … do I get?" or "What is the most I can be fined?".

**More than one seat (ruled 2026-10-21).** The individual's seat comes first and is required. Further seats are welcome for any other party the text puts duties or liabilities on — the employer, the landlord, the seller, the business. Every seat that is named has its own file (`<prefix>-seat-<party>.l4`), drawing on the same law modules so the seats cannot disagree about the law.
That includes an official or a public body (ruled 2026-12-18): a regulator, a court, the police, a department, a minister, or a State under a treaty may have a seat file like any other party.
The first example is `subjects/sg/employment-act-1968/encodings/naive-2026-10/` (employee and employer).

The "never" in the rule of 2026-10-18 limits only the first, required seat: each party it names may have a further seat (rulings of 2026-10-21 and 2026-12-18).

Typical cases of a further seat:
- the employer, under employment law;
- the landlord, under tenancy law;
- the seller or business, under consumer law;
- the insurer's customer and the insurer, under insurance contracts law.

A small business owner or a company is fine.

Record every seat in the encoding's `NOTES.md` (a `## Seat` or `## Seats` section) and in `encoding.json` (`"seat"`, or `"seats": [...]`).
Name it in the law's own language, such as `"seat": "najemca (the tenant)"`.

## 3. Law modules and seat files

An encoding has two layers (ruled 2026-12-23):

- **Law modules** say what the law says, as close to its own words as L4 allows, in its own language, and from nobody's seat.
- **A seat file for each seat** (`<prefix>-seat.l4` for the individual, `<prefix>-seat-<party>.l4` for another party) is an adapter: it asks the law modules and passes on their answer. It has the `@export`s. The law modules have none, because the exports of an imported file are published too.

**Older encodings** are brought up to this one at a time, in place; [#184](https://github.com/legalese/commons/pull/184) is an example.
Questions that exist keep their names, inputs and answers, because deployments use them, and their cases still pass unchanged.
Never delete or replace an encoding to add a seat (ruled 2026-10-21).

A seat file:
- takes **plain inputs**, one per fact the person can state (yes/no, a number, a date, a choice from a list), each with a `@desc` worded from that seat:
  - employee: "How many complete months have you worked for this employer?"
  - employer: "How many complete months has this employee worked for you?"

  It builds the law modules' records internally from those inputs. A record field that no rule reads gets a fixed placeholder, with a comment saying so.
- keeps its own names: two seat files in one folder must never define the same name;
- uses the Act's own figures where the law lets a minister substitute one. The person cannot state "the s 29 proportion". Say in NOTES.md that a substitution would change the answers.
- groups its questions under `§` headings in the encoding's natural order. The website uses them for grouping and order. Where a group only arises in a situation the person may not be in (dismissal, maternity, being stopped by police), say so in the heading's comment, so the form can ask "Has this happened to you?" before showing the group.

Each seat file gets its own case file. Where an Act has two seats, include **mirror cases**: the same facts asked from both seats, with answers that agree.

### Before a question is published

A question can mislead people although every test holds.
In a trial on Title 4 of the United States Code, two fresh readers found a fault that both of two judges upheld, at least in part, in 10 of 12 questions, drawn by lot from 125 that two readers had already read and their authors had mended.
Rule 1 was ruled on 2026-12-29.
Rules 2 to 6 are advice from the same work on Title 4 and are not ruled; rules 4 and 5 rest on the trial.
The Title 4 row publishes no seat file, because three attempts at its questions failed, which is an exception to this guide; [section 2 of its `NOTES.md`](subjects/us/title-4-united-states-code-flag-and-seal-seat-of-government-and-the-states/encodings/legalese-sonnet-5.6-title4/NOTES.md#2-seats) tells the story, with the numbers.
The bar named there is looser than rule 1; it was assumed, not ruled.

1. **Publish a question, that is, give it an `@export` in a seat file, only when a fresh reader has found nothing in it.**
   The reader did not write it, invents people with real-life facts, answers the inputs honestly for each of them, and compares what each is told with the statute and its notes.
2. **Start with the few questions that people really ask.**
   Give one reader about twelve at a time: in the trial each reader took twelve in a session.
3. **If a question has failed a fresh reader twice, leave it out and name it in `NOTES.md`.**
   That is: a fresh reader found a fault, you mended it, and another fresh reader found one again.
4. **Look in the law file as well.**
   Set the words of each field and case beside the statute's.
   In the trial a rule that looked for other affected taxing jurisdictions "within it", meaning the city, where the statute says "within the State", let nearly every city skip the consent of its neighbours.
5. **Do not ask more to be safe.**
   In the trial twelve questions were written again so that every input of the rule became a prompt, with the statute's own words first in every prompt and every fact asked as of a named day.
   Faults upheld by both judges, at least in part, were 20 against 17 for the old wording, and the same 36 invented people met about two and a half times as many prompts (418 against 161, both upper bounds).
   Twelve questions are too few to tell 17 from 20, but asking more did not make the faults go away.
6. **Tell the person what the question takes for granted, in its own words.**
   They never see a comment in the code.

<!-- Evidence, December 2026.
Title 4 of the United States Code, eight seats, 125 questions; one body of law, and every writer, reader and judge a Claude model.
The trial drew 12 of the 125 by lot; two writers who had seen neither the old questions nor any report wrote them again.
Two fresh readers each read six old and six new questions, and two blind judges decided on every finding.
The judges upheld 37 of the 38 findings (17 of 18 on the old wording, 20 of 20 on the new); no false findings were mixed in to test them, so they may have been lenient.
Prompts were counted with a tool that asks in the order in which the rule reads its inputs, so 418 and 161 are upper bounds.
"Nearly every city" is the trial's own reading of its rule.
The counts of findings were recounted from the judges' files on 29 December 2026, and the prompt totals added up again from the trial's stored run; the rest is as the trial's write-up has it. -->

The worked example of two seats over one encoding is `subjects/sg/employment-act-1968/encodings/naive-2026-10/`.

## 4. The other design defaults

These are the rules of 2026-10-18:

**Every other design choice takes the recommended default**, the one Legalese Studio's Design stage would recommend:

- the Act alone, with the instruments that set its numbers or dates brought in;
- the actors the text names;
- a judgment the law hands to someone else answered conditionally ("X, if the officer is satisfied that …"), never guessed;
- the Act's own definitions worked out from facts, borrowed terms asked as facts;
- one case is the text's natural unit (one employment, one vehicle, one act);
- the Act's own terms, each with a plain gloss;
- the operative sections in scope; the machinery (boards, powers to make regulations, commencement) out.

These rulings exist so that any row here can be taken into Legalese Studio and run through Resolve, Refine and Test with the owner confirming the design rather than remaking it.

In practice:

- **Scope:** the Act alone, plus the instruments that set its numbers or dates. Use them if you can read them (link them too); otherwise make the number an input and say so.
- **Judgments left to someone else:** answer them conditionally, as an input ("…, if the Commissioner is satisfied that …"). Never guess them.
- **Terms:** use the Act's own words, each with a plain gloss in a comment.

### Short words, and references

After encoding a section, go through it a second time for the words below and for nothing else.
For each one you find, name the line of L4 that carries it, or write down in `NOTES.md` why none does.
A reviewer does the same, after writing down their own reading of the section.
Decided by Claude 2027-01-02, pending Meng's review.

| the words | in Hebrew | what to check |
| --- | --- | --- |
| only | בלבד | nothing else is asked |
| provided that | ובלבד ש | the further condition stands beside the first and does not replace it |
| after, and thereafter | לאחר ש, ולאחר מכן | something must have been done first, or in an order |
| who hold, who has | המחזיקים ב, שיש לו | the rule is about those persons only |
| did not know and ought not to have known | לא ידע ולא היה עליו לדעת | there are two things, and a presumption may cover both |
| unless | זולת אם, אלא אם כן | who must prove it, and what happens when nobody does |
| except | למעט | what is taken out |
| including | לרבות | it may widen the word before it, and a neighbouring provision may leave it out |
| notwithstanding | על אף | this rule goes first, so the other rule must ask about it |
| as mentioned in, under section, the provisions of … apply | כאמור ב, לפי סעיף, הוראות … יחולו | a reference: call that rule, or ask for its answer by name |
| from, within, until | מיום, החל ב, בתוך, עד | which day counts, and whether the last day is in |
| he, that same one | הוא, אותו | who is meant: the last person named, or the one the sentence is about |

### Two rules about sums

Decided by Claude 2027-01-02, pending Meng's review.
The examples are invented.

- **A sum starts from the right.**
  One rule decides whether anything is owed, and the sum calls it.
  Where "is a late fee owed?" says no, "how much is the late fee?" may not give a figure.
- **0 only where nothing is due from anybody.**
  Where the law steps back because somebody else owes the money (a collective agreement, a fund, an insurer, another employer), the sum refuses, and its words say where to look.
  If a scheme says the employer does not pay for days that a sickness fund pays, the employer's sum does not answer 0: a program that reads only the number would tell a sick worker that they get nothing.

### Test with the facts as a person has them

Decided by Claude 2027-01-02, pending Meng's review.

- **Test every question with the facts as a person has them, and not as the rule wants them.**
  Take a payslip, a letter of dismissal, a sick note or a calendar, enter what stands there, and compare the answer with the text of the law.
- **A question asks what the paper says, and a rule turns that into what the law needs.**
  Where the two can differ and the person gave only one, the question refuses and asks for the other.
- **Every case from outside that failed becomes a test in the encoding**, in the person's words, so that a later change cannot bring the fault back.

An encoding can pass all its own tests and still fail here, because its own tests enter the facts the way the rules expect them.
Two examples:

- A question asked for the last day worked.
  A mother who resigned after a birth, to care for her child, entered the day before the birth and was told that she had worked less than a year.
  The law counts to the day the job ended.
- A question asked for the percentage paid into the fund.
  The payslip prints two, for pension and for severance, and the law adds them.

## 5. Writing L4 that the stable binary accepts

- **`REFUSE`, and `#ASSERT REFUSED` with its `BECAUSE`, need `main` build 109 or later.** Build 109 (legalese/l4-ide tag `l4-ide-build-109`, 4 November 2026) is the first stable build whose lexer has `REFUSE` and `REFUSED`; build 108 has neither (`LEST BREACH … BECAUSE` is older and accepted by every build).
  An encoding that uses them says in `NOTES.md` that it needs build 109 or later. Its `target` still names the release it was checked with, such as `l4-ide-build-121`.
  An encoding that must run on an earlier build returns an explicit "not covered" value instead, either a constructor or `NOTHING`, and asserts it.
- **Parenthesise every `NOT`.** `NOT a AND b` parses as `NOT (a AND b)`.
- **A label after `NOT` goes in one bracket with what it labels:** `` NOT ("(3)" ... x's `…`) ``, never `NOT "(3)" ... x`. On `unstable` since legalese/l4-ide's SET-OPERATORS-SPEC §18.4.2 (ruled 2026-12-20), `NOT` binds tightly, so without the bracket it negates the label alone, and the checker refuses the spelling (`check/not-label-needs-bracket`). The bracketed form means the same on every build. Every labelled `NOT` in this repository was bracketed on 2026-12-20 (aae615a8d).
- **Keep each `#ASSERT` on one line.** A continuation line is rejected.
- **Bracket arithmetic that crosses a line break.** `x DIVIDED BY w` at the end of a line, followed by `TIMES 100` on the next, divides by `w × 100`. Chained `MINUS` is left-associative.
- **`IMPORT` finds only modules in the importing file's own folder** (and the libraries). One encoding cannot import another from a different subject, and a file in a `cases/` subfolder cannot reach the modules above it. A name defined in two imported modules cannot be used at all. Cross-encoding links go in `docs/au-baseline-links.md` style registers, not code, until the language allows them.
- **Dates: write `Date day month year`, and never define a `YMD` of your own.** `Date` (from `IMPORT daydate`) is in every build. Unstable builds have had a year-first `YMD` in daydate since 29 July 2026, and it reached the stable line on 4 November 2026 (legalese/l4-ide#768, merged into `main`; the tagged extension builds from 109 on have it in `daydate.l4`); a file that imports daydate and also defines `YMD` then fails with "There are multiple definitions for the identifier YMD", and so does every file that imports it. Earlier encodings followed this guide's old advice to add a `YMD` shim; on 29 October 2026 the shim was renamed `YearMonthDay` in the 50 files that define it and the 809 others that call it, so that the collision no longer stops them (checked on 29 October 2026 over those files and every file that imports them: no file that checked before fails after, on stable 1.6.98, on unstable-20261028-5e95b5a, or with the daydate of #768). Keep `YearMonthDay` where an encoding already uses it, and do not start a new encoding with it. `Date` and the shim roll an impossible date forward (`Date 29 2 2023` is 1 March 2023); daydate's `YMD` refuses it. The stable line has had `YMD` since 4 November 2026, so the shims are now to be deleted and `YearMonthDay` renamed back; that has not been done (checked 6 December 2026 on `main`: 50 files still define it).
  Renaming back is not behaviour-neutral for an impossible date, whether written out or built from a variable: `YMD` refuses it, where a shim built on `Date` rolls it forward and one built on `DATE_FROM_DMY` reports an error. **Smaller gaps:** `WAIT UNTIL` is spelled `WAITUNTIL`. `TYPICALLY` on a record field is not accepted.
- **`@export` and `@desc` on every question** in a seat file. Legalese Cloud publishes those, and the website's Interact form asks them.
- **Expected values are hand-written from the text,** never copied from the encoding's own output.
- **Checks before committing:** `l4 run` on every file shows no `DiagnosticSeverity_Error` or `_Warning`, and every case file has assertions written equal to assertions satisfied. A test that fails on purpose is allowed only where NOTES.md records it as a finding, as the HVAC worked example does.

### Rulings on negatives and legal effects (ruled 2026-11-04)

These rulings set this corpus's drafting conventions, which each row follows and flags; L4 itself takes no position on them.
The rule of 2026-10-29 for what `JUST FALSE` and `NOTHING` mean is the convention the rows written since then follow (applied in legalese/commons#30 and #37); it was assumed, not ruled as a whole, and the rulings below settle parts of it.
In short, a function answers `JUST FALSE` only where the text itself says no to the case in its own words: a "means" definition, a condition the text introduces with "if", "only if", "as long as" or "unless" (and plain variants such as "while", "until" and "except"), a list the text closes with "only", a flat negative ("does not", "shall not", "may not").
Everywhere else it answers `NOTHING`: where the text lists without closing the list, says "includes", leaves a term undefined, is silent, points outside the sources, or limits a grant or prohibition in its own wording and the case falls outside the limit.
The wording is copied from section 2 of `docs/design-question-false-or-nothing.md`, which also states the two readings left open for a lawyer.
Each ruling is recorded again, word for word, in the `NOTES.md` of each row that carries that rule's `NOTHING-kind` tags: in its fork register where it has one, and in a section of its own where it has none.

- **E1** (bench `commons-negation-1030`; should a legal effect be one definition gathered from every section that gives it?): option B, as guidance for gathering a legal effect's routes by hand only, with no pilot run; option A (gathering by bare name) is withdrawn as a direction for the language, not deferred; option C (per-section answers) applies everywhere else; the Magna Carta pilot in the printed recommendation (chapters 2, 3, 4, 5, 37, 43, 46 and 53, with a blind second reader) is not to be run. Meng's lean, verbatim: "B but generally uncomfortable with this much magic because it takes the language from unopinionated to opinionated in ways that are hard to teach an l4 novice." Meng's note, verbatim: "Fundamentally I feel like we are trying to make the language do work that the human l4 drafter should do. Too much magic. Can’t we just decline to be this opinionated and say the programmer needs to do this thinking?" Marked 2026-11-03T23:19:02.812Z, ruled 2026-11-04. Bench: https://claude.ai/artifact/49q6k2H5xtuJqy5ttkwZ23
- **N2** (bench `commons-negation-1030`; does a flat negative count as the text's no?): option A as printed: flat negatives count as a no, and where the text names the bearer the prohibition (`SHANT`) is derived from that answer; the Hohfeld kinds stay in each row's "Jural relations" table; option C's wording (the kind typed in the person-facing answer) comes only after a lawyer confirms the typing, decided together with the S/E choice for how "not covered" is said. Meng's lean, verbatim: "Why are we even trying to do this work? Some of these rules are metatextual and require more homoiconicity than we currently have in L4." Meng's note: none written. Marked 2026-11-03T23:22:49.971Z, ruled 2026-11-04. Bench: https://claude.ai/artifact/49q6k2H5xtuJqy5ttkwZ23
- **Periods, "where" and scope limits** (a question raised on 2026-11-05 while checking an encoding of the Retirement and Re-employment Act 1993, not a bench): (a) a period the text fixes in its own words ("within one month", "begins from ... until the employee attains the age", "on the last day of employment"): outside the period the answer is `JUST FALSE`; (b) a "where ..." condition: when it fails the answer is `JUST FALSE`; (c) a scope limit with no "only" (for example "below" the minimum age): outside the scope the answer is `NOTHING`. Meng's words, verbatim apart from the trigger word that ended the message: "i agree with your lean: no for a and b; nothing for c." Typed 2026-11-05T04:30:00.322Z, ruled 2026-11-05.
- **Delegated definitions, defences and "until" bars** (questions raised on 2026-11-05 while checking encodings of the Proceeds of Crime Act 2002, the Terrorism Act 2000 and the Singapore Sale of Goods Act 1979, not a bench): (a) a definition the text itself hands to a list ("Schedule 9 has effect for determining what is a business in the regulated sector"): when no head in the list holds, the answer is `JUST FALSE`; a bare list with no such hand-off still answers `NOTHING`; (b) "it is a defence ... to prove that X": when X is not proved, the answer is `JUST FALSE` for that provision's defence, worded "this section gives no defence on these facts" and never "no defence at all"; (c) "when", "upon" and "whenever" count as "where" under rule (b) of the periods ruling above; (d) "the property does not pass until X": encode the bar ("the property cannot yet pass": `JUST TRUE` before X, `JUST FALSE` after X) and never claim that the property has passed. Meng approved these four readings as put to him by the general-manager session, in the word NOTHINGBURGER; his note on (d), verbatim apart from the bracket and the trigger word that ended the message: "in the case of Q5 [the "until" bar] i hope we are using the deontic mechanisms to examine a trace." The note is a request about how (d) is modelled, not part of the ruling. Typed 2026-11-05T06:04:54.553Z, ruled 2026-11-05.
- **Questions with no convention: decide case by case (Meng, typed 2026-11-05T10:25:24Z).** Six questions the rulings above leave open are decided site by site, at encoding time, on the text's own words and the encoder's best judgment: an "unless" or "except" once it is met; a bare "must" not done; "listed in Schedule N"; a duty whose "if" or "where" is unmet; "(other than X)"; a missing event in the state ledger. Each such site gets one fork line (the provision, the function, the answer taken, the other reading) for the human reviewer to overrule, and the rulings above still govern whatever they cover. Meng's words, asked of the session "Encodings": "re Encoding Conventions I believe I had a short discussion with GM where I basically said I agreed with its \"lean\"s -- does that mean we can retire the bench card or should I go over it still? In short I feel like these decisions need to be made case-by-case at encoding time, and you should go with your gut most of the time; and if the encoding turns out to be wrong, well, that's where the human review comes in." The bench that carried the six questions ("Encoding Conventions", artifact Hpg2k9HqExJN5zdtBYiJ72, collection `encodings-conventions-1105`) was retired unmarked, so it holds no marks.
- **Functions named for a grant or a power (ruled by the coordinating session of the UK and Canada encodings on 2026-11-12; not confirmed by the maintainer).** A function named for a grant or a power ("the court may ...", "the registrar may ...") that answers `JUST FALSE` because an `if` gate failed reads as "may not": a grant turned into a bar. The ruling sets three limits:
  1. answer `NOTHING`, with one fork line each, only for a function named for a grant or a power ("may", "is permitted to", "has power to") whose `if` gate failed;
  2. keep `JUST FALSE` where the text closes the gate itself ("only if", "only where", "may not ... unless", a list closed with "only"), and for a bar, a duty or the provision's own question;
  3. do not change, but list in the row's fork register for the maintainer or a lawyer, a "may" function whose gate is "where", "when" or "upon" (ruling (b) of the periods ruling above says `JUST FALSE`, and the "In short" line on grants points the other way), and an "entitled"-named function (an entitlement is a claim, not a power, and this guide does not settle it). For the two Singapore encodings this limit is replaced, for the functions that stay Boolean after the protocol split (the pure gates), by the S1b ruling in the bullet that follows (a failed gate answers by background, not by the word “where”, “when” or “upon”); the functions that are protocol-shaped keep this limit until they are re-encoded.
  The ruling and the counts it produced are recorded in `subjects/uk/companies-act-2006/encodings/legalese-sonnet-5.5/NOTES.md`, section "The grant and power name test".
- **Failed gates of the pure "may" functions of the two Singapore encodings: the split follows the background, not the holder's name (card S1b of the bench "Singapore Split Sites", option C as modified on the card; accepted by Meng).** Conditions as printed on the card: (1) It governs only the functions that stay Boolean after the protocol split, the pure gates (58 on the card's line); the type (i) sites, an unmet element of an offence, are unchanged. (2) A failed gate answers `JUST FALSE` where the function is a public body's power, a relief from an express bar or duty, or a gate the text closes (“so long as”, “only if”); it answers `NOTHING` where it states a company's or person's liberty, standard or privilege with no bar to relieve. (3) At the card's reading that changes 16 answers: 6 `NOTHING` to `JUST FALSE` at public bodies, and 10 `JUST FALSE` to `NOTHING` at liberties (C024, C046, C084, C115, C135, C138, C154, C155, C157, C159), each a fork line with the other reading and each borderline, because a relief and a liberty are a judgment. The 10 liberties that already answered `NOTHING` stay. (4) Applied one commit per part, each “assumed, not ruled” until the card was marked, flipping the branch each site's tag marks. (5) The difference between an express bar and silence stays in the code's `FALSE-kind` and `NOTHING-kind` comments and in NOTES, which is the provenance channel, and not in the truth value. (6) Recorded in this guide, with limit 3 of the grant ruling above replaced for the Singapore rows, and in the `NOTES.md` of the parts that carry limit 3 (the card's own wording; this paragraph is that record). (7) The ruling reaches the two Singapore encodings only. The UK (164 listed sites) and Israel stay on the Guide as it stands until Meng rules; until then the differential compares Singapore under C with the UK under limit 3. The sites the 16 answers belong to: the public-body powers that went from `NOTHING` to `JUST FALSE` are s 173F (C045), s 32(4) (C106), s 139(6) (F018), s 139(10) (F019), s 282AA(1) (F057), s 281(1) (F062); the liberties that went from `JUST FALSE` to `NOTHING` are s 145(1), s 202A(2), s 21(7), s 130(2), s 173J(3), s 179(2), s 387A(1), s 387B(1), s 387D, s 390(1). Meng's note, verbatim: “Suggest that the changed encodings, and future rules encoded under this ruling, be marked with a greppable string like 2026S1bC to show where this rule took effect. Then in future we can revisit and review the consequences of this rule on encodings that haven’t been done today.” Marked 2026-11-21T12:17:37.989Z (accept, option C, not blind), ruled 2026-11-21, so the commits that applied it are ruled and no longer “assumed, not ruled”. Reading of the note (assumed, not ruled): each function this ruling changed, and each function encoded later under it in these two encodings, carries the string `2026S1bC` in its `FALSE-kind` or `NOTHING-kind` comment, and on its `FORK` line where it has one, so that `grep -rn 2026S1bC` lists where the rule took effect and a later review can find its consequences. Bench: https://claude.ai/artifact/SYSny5zjFYHHcMFeNYi5RX

## 6. Priorities

The current breadth-and-depth chart is at https://claude.ai/artifact/KSy93JyfrV1jbDdnRcijSt. Michael edits it, and it takes precedence over this table. Depth runs from one Act, through tax and benefits, the 20 categories, and everything the scenario lives hit (including regulations), to all Acts and relevant regulations, all Acts and regulations, and finally all Acts, regulations and relevant cases.

| Jurisdictions | Where it is now | Where it is going |
|---|---|---|
| Singapore | All Acts and relevant regulations | All Acts, regulations and relevant cases |
| Commonwealth of Australia, Western Australia, South Australia, New Zealand | Everything the three WA lives hit, including regulations (South Australia and New Zealand are behind) | All Acts, regulations and relevant cases |
| UK, US federal, California, Canada federal, British Columbia, Ireland | Sources sampled; little encoded | The 20 categories |
| The other Australian states and territories (not WA or SA), the US states and Canadian provinces, and the other English-language jurisdictions | Samples | Tax and benefits |
| Every other jurisdiction recognised by the UN | Mostly nothing | One Act |

**The 20 categories** are:
- pay and working time
- losing a job
- work injury and workplace safety
- pensions and retirement savings
- social security and benefits
- personal income tax
- consumer rights and purchases
- renting a home
- buying and owning a home
- insurance claims
- debt, credit and bankruptcy
- immigration, visas and work permits
- travel (customs, passports, passenger rights)
- births, identity and citizenship
- marriage, divorce and children
- wills, inheritance and incapacity
- health care and health insurance
- education
- driving and road traffic
- crime, police and courts

**"Tax and benefits"** means a connected sample on two topics, social security and benefits and personal income tax, chosen so that a member of the public gets useful answers.

Leave the existing Israel, Brazil and Vietnam encodings alone unless you are asked to work on them.

## 7. The requirement ledgers, and running scenarios

Each jurisdiction that runs scenarios keeps a **requirement ledger** beside its subjects. It is one JSON object per line, and it records every question the law could not yet answer:

| Ledger | Jurisdiction |
|---|---|
| `subjects/sg/requirements.jsonl` | Singapore |
| `subjects/au/requirements.jsonl` | Commonwealth of Australia |
| `subjects/au/wa/requirements.jsonl` | Western Australia |
| `subjects/nz/requirements.jsonl` | New Zealand (empty so far) |

A question goes in the ledger of the law that answers it. Refer across ledgers by folder prefix, as in `au/wa:REQ-0012`. The format, the nine kinds and the lifecycle are in [`docs/ledger/LEDGER.md`](docs/ledger/LEDGER.md). The working rules are in [`docs/ledger/NOTE-TO-ENCODER.md`](docs/ledger/NOTE-TO-ENCODER.md).

**Working the queue:**
1. Run `python docs/ledger/check-ledger.py <ledger>`. It validates the file and prints the open queue in order: priority 1 first (raised by a scenario), then 2, 3, 4; within a priority, the higher count first.
2. **Claim** the first open entry: set `status` to `claimed`, with `claimed_by` and `claimed_on`, and commit that change alone before starting, so no other session takes it.
3. For a priority-1 entry, the entry's `expected.assertion` is the encoding's first test, in the scenario's own facts.
4. **Close it in the same commit as the encoding:** set `status` to `satisfied`, with `resolution` (`on`, `subject`, the encoding folder, `commit`). An encoding without its ledger line closed, or a closed line without its encoding, is a defect.
5. If it cannot be done (not law, no source that can be read, the instrument doesn't exist), set `declined` with a reason. Never delete, renumber or reorder entries, and never move another entry's priority to put your own first.
6. When an Act leaves the answer to a regulation, an order or a case, **raise a new entry** for it (`raised.by: "encoder"`). Use priority 1 if a scenario needs it, otherwise 2.

**Running scenarios in a jurisdiction.** Michael runs the scenarios; their requirements come into these Commons ledgers, and an encoding session works them from here. The cradle-to-grave lives are kept in the private `legalese/workbench` repository under `scenarios/<jurisdiction>/` (for example `scenarios/sg/cradle-to-grave-simone/`, and `scenarios/au/wa/cradle-to-grave-{chloe,jake,daniel}/`). Each life has `SCENARIO.md`, `facts.json`, `GAPS.md` and `ABRIDGED.md`. Its author changes them; an encoding session does not. If you run a scenario against Commons:
- every question the law cannot answer becomes a **priority-1 entry** in the ledger of the law that should answer it, with the life's facts and the answer the life expected;
- an encoding written for a life includes at least one case per life event it answers, in that life's facts, naming the event id (for example `c074`) in a comment;
- where an encoding finds that a life cites the wrong section or states a wrong figure, say so in the encoding's NOTES.md, under a finding that ends "Asserted." where the case asserts it. Report it to the scenario's author, or, if you have access and are asked, record it in the life's corrections file. Never change an encoding to agree with a life the text contradicts.
- `python scenarios/check-status.py <life folder>` in the workbench compares a life's claimed status for each Act with the encodings that exist.

## 8. Sources

- **Link to the source and leave its text out** (Meng, 2027-01-01T19:25:58Z: every new encoding links to its source and leaves the text out, and texts already here stay).
  Read the text, and keep your copy outside the repository.
  In `subjects/<jurisdiction>/<slug>/registers/source-bundle/` put the record of it, `<source-id>.meta.json`, and in the subject's folder its `SOURCE-LICENSE.md`.
  Set `"text_deposited": false` in a new subject's `subject.json`.
- **The record of a linked source** is described in [`docs/source-record/`](docs/source-record/README.md), section 11.
  It gives the sha256 and length of the converted text, how to get it again (`proof`: every address, the hash of each download, the day it was read, and the converter), and the dates kept apart: the edition, the day the law takes effect, the day you read it and the day you last checked it.
  Where the register publishes its list of editions, pin it in `edition_list`: each edition's day and address, and the day you read the list (section 12 of that document).
- **A new edition of a law whose older text is stored here is linked too** (assumed, not ruled).
  The stored text stays as it is, and `text_deposited` stays as it was.
- **This extends an older convention** (Meng, 2026-10-01): an openly published document is cited by its authoritative URL and `sha256` and fetched from its publisher, not redistributed, and a public repository does not point into a private one.
  It is written in [the Singapore miles card's notes](subjects/contracts/payments/sg-miles-card/encodings/legalese/NOTES.md) (section 9), [the succession notes](subjects/sg/succession/encodings/cleanroom-2026-08/NOTES.md) and [the regression corpus specification](https://github.com/legalese/l4-ide/blob/unstable/specs/todo/CANON-REGRESSION-CORPUS-SPEC.md) of `legalese/l4-ide`.
- **Where else to look for a text, and for amendments** (Meng, 2027-01-02): the public country repositories of [`lexifina`](https://github.com/lexifina), for example [`lexifina/israel-law`](https://github.com/lexifina/israel-law).
  Go to them after the official source and beside Wikisource, never in place of the official one.
  Read a repository's licence before quoting from it, and any publisher's terms it repeats: the licence rule below applies to those too.
  Name in the record the repository, the commit and the date of the version you read.
  A commit date is not the date of a version: some texts there carry no other date, and some stop years before today, so where only the commit dates a text, say so.
  A text they copied from Wikisource is not a second witness to it.
- **Quote the words a rule rests on, not the whole Act.**
  A `-- src:` line copies them from your copy of the text.
  On the `@ref`, name the provision and the publisher's own anchor or address first; line numbers of a text the reader does not have come second.
- **US Code: read the statutory notes, which a deposit of section text leaves out.**
  The dates a provision applies from, and later laws that override it for some years or some people, are often in the notes and not in the section: the freeze on pay adjustments for 2011 to 2013 is in the notes under 5 U.S.C. § 5303, and §§ 116–126 of Title 4 reach only customer bills issued after 1 August 2002.
  For each section you encode, read all its notes in the release point XML (`https://uscode.house.gov/download/releasepoints/us/pl/<congress>/<law>/xml_uscNN@<congress>-<law>.zip`), not only the ones marked as effective dates; the pay freeze is filed as a miscellaneous note.
  A note that changes one section's answer can sit under another (an election that changes 5 U.S.C. § 8415(i) is in a note under § 3307), so follow the amending laws' numbers.
  Link the notes you rely on as a source of their own, with their own record, and say in `NOTES.md` which sections' notes you read.
- **Never alter a text that is already here.** A correction or a newer version is a new record, linked. A formula that was lost in conversion is transcribed into a `<source-id>.formulas.md` sidecar, citing the authorised rendering it came from.
- **A text with markup, such as a wiki page, is converted to plain text first,** and the converter goes in `docs/source-record/converters/`, by a change of its own. Quote the converted text. (A stored text with markup keeps the `<source-id>.plain.txt` beside it.) Links show their text, notes read `[note: …]`, and markup that has no text of its own stays, in `⟦ ⟧`.
- **When fetching:**
  - use the User-Agent `legalese-commons-source-fetcher/1.0 (+https://github.com/legalese/commons)`, and never put an email address in it;
  - obey robots.txt and each site's rate limits. The Federal Register of Legislation refuses after about 23 requests in a window, so send at most 20 per batch, at least 20 seconds apart;
  - treat a 403, a CAPTCHA, a bot challenge or a geo-block as a no. Never work around one; record it and move on;
  - put downloads in their own directory, and run any Python that reads them with `-I`.
- **Licences** are still read and recorded in `SOURCE-LICENSE.md`.
  A link needs no licence; a quotation does.
  - Open licences are fine.
  - Non-commercial terms are fine, because Commons counts as non-commercial.
  - "No modification" terms, "personal use only" terms, or anything that needs permission go to Michael before any of its words are quoted here.

## 9. Files, notes and commits

- **Where an encoding goes:** `subjects/<jurisdiction>/<slug>/encodings/<name>/` (for example `naive-2026-10`, `baseline-2026-10`, `legalese-aswathy`). It holds the `.l4` modules, the case files, `encoding.json` (with the seat, scope, edition and checks), `NOTES.md`, and a copy of `SOURCE-LICENSE.md`. The layout is ruled in [`docs/directory-conventions.md`](docs/directory-conventions.md).
- **NOTES.md says:**
  - the method;
  - the edition encoded;
  - the checks run;
  - the seat or seats, and each default followed or departed from;
  - what is in and out of scope;
  - numbered findings ("What the Act turns out to say");
  - what would need doing before the encoding is worth relying on.
- **One encoding per commit,** with its ledger line. The message starts `<jurisdiction>/<slug>: …` and ends with the co-author line your session's instructions give. `main` takes changes only through a pull request: members of the `legalese` organisation open it from a branch, others from a fork.
- **When talking to Michael,** name the encoding (for example "the Employment Act's employer seat"); don't call it a "row".

### The folder tree

A **subject** is one law, regulation or contract, and it has its own folder.
An **encoding** is one rendering of that subject in L4, and it has its own folder inside the subject's.
Several encodings of the same law can sit side by side.

```
subjects/<jurisdiction>/<slug>/          the subject
  subject.json                           facts about the law, true whoever encodes it
  SOURCE-LICENSE.md                      the terms the legal text carries
  registers/
    source-bundle/
      <source-id>.meta.json              the record of the source: where it is, which edition, its words' hash
      <source-id>.txt                    only in older subjects: the deposited text
  encodings/
    <name>/                              one encoding
      encoding.json                      facts about this encoding
      NOTES.md                           what it covers and what it found
      SOURCE-LICENSE.md                  a copy of the one above
      *.l4                               the rules, and the case files that test them
```

**No scripts in `subjects/`.** There is one script to check an encoding, the skill's [`check.sh`](.claude/skills/encoding-a-subject/check.sh), which also runs the skill's [`bare-duties.py`](.claude/skills/encoding-a-subject/bare-duties.py) to count duty rules that take no input. Run it on the encoding's folder; do not copy it or write another.
A script that converted a source or generated L4 stays out of the repository: commit what it made.
The commit hook refuses scripts; turn it on once in each clone with `git config core.hooksPath .githooks`.
Notes from before 23 December 2026 name scripts that stood in the encoding's own folder (`check.sh`, `srcrefs.py` and others). They are in the git history.

- `<jurisdiction>` is the lowercase two-letter ISO 3166 code for whoever made the law, such as `sg`, `uk` or `eu`.
  A state or province goes one level further down, as in `au/wa` or `us/ca`.
- A contract goes in `subjects/contracts/<genre>/<slug>/` instead, with a genre listed in [`subjects/contracts/GENRES.md`](subjects/contracts/GENRES.md).
- `<slug>` is a short lowercase name with hyphens, usually the title and the year, such as `criminal-damage-act-1971`.
- `<name>` says who made the encoding, and if it helps, when: for example `legalese-aswathy` or `baseline-2026-10`.
- If the subject's folder already exists, add your own folder under its `encodings/` and leave the other encodings as they are.

[`subjects/jp/ai-promotion-act-2025/`](subjects/jp/ai-promotion-act-2025/) is a small example with this layout. Two more worked examples are worth reading first:

- [`subjects/il/hvac-work-licensing-2025/encodings/legalese/`](subjects/il/hvac-work-licensing-2025/encodings/legalese/): a Law and its fee regulations in three vintages, with a scope statement, a fork register, a table of every fee in each vintage, and a test file that is meant to fail and says how many times.
- [`subjects/sg/child-support/`](subjects/sg/child-support/): a subject whose primary source is an announcement rather than a statute, and says so.
Some older folders are laid out differently, with the source texts in `source/`.
Use the tree above for anything new.
Some encodings carry more, such as `projections/` (emitted DMN, BPMN and the like), `report/` and `gates/` (the human review signatures).

`SOURCE-LICENSE.md` records the terms of the legal text, not of your L4.
If you cannot find out what those terms are, write that they are undetermined and say why.
Whether such text may be quoted in a pull request is not settled, so ask Michael before you quote it.
Never state a permission that you have not found.

### The fields in `subject.json`

You write this file only when you create a new subject.
This is a complete one:

```json
{
  "id": "criminal-damage-act-1971",
  "display_name": "Criminal Damage Act 1971",
  "jurisdiction": "UK",
  "citation": "Criminal Damage Act 1971",
  "source": {
    "provider": "legislation.gov.uk (The National Archives)",
    "source_id": "ukpga/1971/48",
    "url": "https://www.legislation.gov.uk/ukpga/1971/48",
    "retrieved_date": "2026-10-21"
  },
  "corpus_modules": [],
  "projections": [],
  "encoding_version": "0.0.0",
  "status": "draft",
  "text_deposited": false
}
```

| Field | What to write |
|---|---|
| `id` | the folder's name (the `<slug>`) |
| `display_name` | the title people know the law by |
| `jurisdiction` | the code that other subjects in the same folder use, so look at a neighbour's `subject.json`; it is usually the folder names in capitals (`sg/` is `SG`, `us/ca/` is `US-CA`), but Australian federal law, directly under `au/`, is `AU-CTH` |
| `citation` | how the law is formally cited |
| `source` | who publishes the text (`provider`), their identifier for it (`source_id`), its web address (`url`), and the day you fetched it (`retrieved_date`); add a `note` if there is something to know about the version |
| `corpus_modules`, `projections`, `encoding_version` | for a new subject, copy the values in the example |
| `status` | `draft` |

A new subject has `"text_deposited": false`, because its sources are linked ([section 8](#8-sources)); say in `SOURCE-LICENSE.md` how you read them and on what terms.
Where they help, you can add `extent` (where the law applies), `authority` (who made it, if the folder path does not say) and `title_native` (the title in its own language).

For a contract, leave out `jurisdiction` and `citation`, and add these two fields:

| Field | What to write |
|---|---|
| `form_kind` | `standard-form` for a published form that many parties use, or `bespoke` for a one-off agreement that is already public |
| `governing_law` | the law that the contract says governs it, such as `sg`; if that differs between versions of the form, say so |

[`subjects/contracts/GENRES.md`](subjects/contracts/GENRES.md) explains both, and [`subjects/contracts/payments/sg-miles-card/subject.json`](subjects/contracts/payments/sg-miles-card/subject.json) is an example.

### The fields in `encoding.json`

Every new encoding has one.

| Field | What to write |
|---|---|
| `id` | the name of the encoding's folder |
| `encoder` | who made it: a person, an organisation, or the model that wrote it |
| `display_name` | one line saying what is encoded |
| `status` | `draft`, until a domain expert has reviewed it |
| `version` | the encoding's version number, starting at `0.1.0` |
| `license` | `Apache-2.0` for your L4; you can add the terms of the quoted legal text |
| `maintainer` | who looks after it, such as `"legalese"`, or `"unassigned"` |
| `modules` | the list of the `.l4` files that hold your rules, in the order to read them |
| `cases` | the list of the `.l4` files that test those rules |
| `scope` | which provisions are encoded, and which are not |
| `edition_encoded` | which version of the legal text you encoded |
| `seat` or `seats` | whose seat the encoding is written from (section 2) |
| `checks` | what you ran to check it, and what came out |
| `target` | the main release it was checked with, by its release name, such as `l4-ide-build-121`; `unstable` means it is checked with the unstable build that `pinned-builds` names, and also run with the main release, to say whether main reads it alike. Unless it is `unstable`, a pull request that changes a `.l4` file of the row sets `target` to the build that `pinned-builds` names, because CI has just checked the row with that build, and `check-encoding` fails the pull request until it does; a pull request that changes only the row's notes, licence or provenance files leaves an older target as it was |
| `not_reviewed` | who has, and has not, read the encoding against the legal text |
| `expected_red` | only if some assertions are meant to fail or to refuse: for each file, how many, and why, as in `{"tests-red.l4": {"failed": 3, "why": "three readings the encoding rejects"}}`; for assertions that refuse to answer, `refused` |
| `expected_warnings` | only if some warnings are meant to stay: for each file, how many, and why, as in `{"regcf.l4": {"warnings": 2, "why": "two deliberate stops kept as ASSUME until legalese/l4-ide issue 1286 settles whether a rule that may refuse can stay a business knowledge model in the DMN export"}}`. An entry counts what the `warnings` column of `check.sh`'s table counts for that file, which is the warnings in that file itself: a warning that `l4` prints for an imported module is counted in that module's row, once, and not again in the files that import it. It is for warnings that are meant to stay, counted exactly, so that a new warning, or a fixed one, is noticed: a file whose count is not its entry's number fails, and so does an entry for a name that is not a `.l4` file of the folder. The count can differ from one unstable build to the next, so it is the count under the build that checks the encoding, and a newer unstable release that prints other warnings makes the folder fail until the numbers are changed |
| `quoted_subjects` | only if a file, such as a module copied from another encoding, quotes the text of another law: the folder of that law, as in `["subjects/sg/interpretation-act"]` |
| `encoder_comparison` | written by `docs/source-record/record_comparison.py`, never by hand: for a linked source, the day you compared your quote lines with your copy of the text, and the hashes of both. It is your own comparison, which CI does not repeat, and it is void once a quote line changes |
| `source_records` | written by a script, never by hand: the source records the encoding rests on, each with the words hash and, where every quoted line was found in the deposited text, `matches_text_read_on`, which is the record's day of reading and not a day of comparison ([`docs/source-record/`](docs/source-record/README.md)) |
| `text_checked_as_at` | generated from `source_records`: the date the text was checked as at, or the records that leave it unknown; it does not check the rules written from the text |
| `continues` | only for a sibling encoding that continues another: that encoding's folder name |
| `interface` | only with `continues`: `"compatible"`, or a list of what a caller of the other encoding would find broken |
| `changes` | one entry for each change to the L4: `version`, `date`, `kind` (`respelling`, `correction` or `breaking`), `what`, and where they help `l4_before`, `l4_after`, `evidence`, `who` and `pull_request` |

You will see other fields in existing files.
They are optional.

### Contributing from outside Legalese: fork and pull request

Contributions from outside Legalese are welcome.
You send them as a **pull request** from a **fork**, which is your own copy of the repository on GitHub.
You need a GitHub account, `git`, and GitHub's command-line tool [`gh`](https://cli.github.com/), signed in with `gh auth login`.

In the commands below, replace each part in angle brackets with your own, and leave the brackets out.

```bash
# 1. Fork the repository and download your copy.
#    The two options after "--" keep the download small.
#    Keep .claude in the sparse checkout below: the encoding skill lives there.
gh repo fork legalese/commons --clone -- --filter=blob:none --sparse
cd commons

# 2. Fetch the folders you will work in, and start a branch.
git sparse-checkout add .claude .githooks docs subjects/<jurisdiction>/<slug>
git config core.hooksPath .githooks
git switch -c <jurisdiction>-<slug>

# 3. Write your files, then commit them.
git add subjects/<jurisdiction>/<slug> subjects/README.md NOTICE
#    If your encoding closes an entry in a requirement ledger (section 7),
#    the ledger goes in the same commit, so remove the "# " from the next line.
# git add subjects/<jurisdiction>/requirements.jsonl
git commit -m "<jurisdiction>/<slug>: <what this encodes, in one line>"

# 4. Send the branch to your fork, and open the pull request.
git push -u origin HEAD
gh pr create --repo legalese/commons --base main \
  --title "<jurisdiction>/<slug>: <what this encodes, in one line>" \
  --body "<which l4 build you checked with, and what you did not cover>"
```

If you are adding a new subject, also add a row for it to the table in [`subjects/README.md`](subjects/README.md) and its attribution to [`NOTICE`](NOTICE), in the same commit.
In the pull request, say which `l4` build you checked with (`l4 --version` prints it) and what you did not cover.

**Change only `subjects/` and `NOTICE`.**
A pull request is closed automatically if it also changes other files, adds a script to `subjects/`, or changes a deposited text or removes an encoding that is already here.
A new converter is outside `subjects/`, so it goes in a pull request of its own first, or a maintainer reopens yours.
If you think one of those should change, [file an issue](https://github.com/legalese/commons/issues/new) instead.

**Check the source's licence before you quote it.**
A pull request is public as soon as you open it.
Section 8 says which terms are fine, and which need a decision from Michael before any words are quoted.
If you have no other way to reach him, [open an issue](https://github.com/legalese/commons/issues) that gives the source's web address and quotes its terms, and leave the words of the law out.

### Human review and findings

The pipeline that takes a finished encoding further is internal ([`PIPELINE.md`](PIPELINE.md)), and you do not need it to produce a good encoding.
The rules below were written for it, so they name some of its stages and scripts.
They are given in their original words.

#### The two human gates

An agent may verify a signature and may never make one.
The [README](README.md#gates-human-sign-off-you-can-verify-yourself) shows how to verify one.

**HG1 — fidelity.** After P5, a domain expert certifies that the inert-style L4 is isomorphic to the source: reviewable section by section against it.
Namespace `l4-go-gate`.
In the driver it blocks `p6-tests`, every projection leg and `p9-report`.
It **may** be waived with a recorded reason (`--waive HG1="…"`), because that work is often reviewed by other means.

**HG2 — anything outward-facing.** Meng agrees to a specific act other people will see: creating a corpus-of-law repository, publishing the conversion report, any lexipedia contact.
Namespace `l4-go-gate-hg2`, so an HG1 signature cannot be replayed as an HG2 one.
It blocks `p10-publish`.
**HG2 cannot be waived** — `go.sh run --waive HG2=…` exits 2, enforced by the driver rather than by documentation.

A waiver is a verdict with a reason attached, never an absence: it lands on the journal and prints in the report's Gates section.
Signatures and waivers both bind to content — edit any module of the encoding and the gate re-opens.

**Where the authoritative text is not in the language the encoders worked in**, HG1 needs care the shipped machinery does not supply: the payload names corpus files, not a translation chain.
The Israeli subjects are the live case — Hebrew governs, the consolidated text is unofficial, and an English working translation is an aid only.
An HG1 signer must have read the Hebrew, because certifying an encoding against a translation certifies the translation.
Put that in the subject's `NOTES.md`, where a subject's idiosyncrasies belong.

#### Legislative quality assurance

The corpus-side artifacts an LQA job produces — incident register, coverage register, conversion report — belong in the subject directory here.
The discipline is that **every finding is traceable to a provision and reproducible by machine**: an incident that cannot be demonstrated by an assertion or a worked scenario is an opinion, not a finding.
Findings that turn out to be sound drafting are kept and marked verified-no-defect, because knowing what was checked is part of the result.
In a register, that mark is the status `VERIFIED-NO-DEFECT`.

Releasing any of it — sending findings to a ministry, a regulator or a drafting office, or publishing them — is an HG2 act, and HG2 has no waiver route.

#### Who may assert a status

The progress tracker and review queue (kept outside Commons with the other tools) use Indexed → Source text → AI pass #1 → Human pass #1 → AI pass #2 → Human pass #2.
That is a **project-management** view, for deciding which of 700-odd Acts a human should look at next.
It is not P0-P10, it produces no receipts, and "Done" in a spreadsheet cell is not a status in the sense `status-vocabulary.md` means.
Keep the vocabularies apart: a pipeline status is a function of bytes on disk, written by `receipt.mjs`, and nothing else may assert one.

## 10. Using it: Legalese Cloud and the website

- **What gets deployed:** each of an encoding's seat files is deployed to Legalese Cloud, for example `sg-employment-act-1968-employee` (deployment names are at most 36 characters). The website's "Ask your questions" form for that Act then asks its questions.
- **What the form needs:**
  - clear `@export` questions and seat-worded `@desc` inputs;
  - the encoding's natural order;
  - `§` groups, with situations marked.

  It works out from the deployed rules which questions still matter, so writing rules whose structure follows the text (visible AND/OR, a fact asked only where the text needs it) makes it ask fewer, better questions.
- **Deploying is done by a person** with Legalese Cloud access. Changing a question's inputs is a breaking change, and the deployment must be updated under the same name.
