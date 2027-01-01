---
name: encoding-a-subject
description: Encodes a whole body of law — an Act, a set of regulations, a fee schedule, a standard-form contract — into L4 from its source text, and deposits the result in legalese/commons. Covers the work around the L4 itself — gathering the sources, writing the brief, a coverage table so nothing is silently skipped, nouns before rules, tests taken from the source, a self-check that reads diagnostics rather than exit codes, an independent test pass, NOTES.md, and the Commons layout. Use when the user asks to encode, formalise or translate an entire statute, regulation or contract into L4, to "do an encoding" of something for Commons, to bring an older encoding up to date, or to write a brief for one. For L4 syntax and drafting idioms it hands off to `writing-l4-rules`.
---

# Encoding a body of law in L4

This skill is the workflow for producing a complete, reviewable L4 encoding of one body of law and filing it in this repository, [`legalese/commons`](https://github.com/legalese/commons).
The rules an encoding must meet are in the [encoding guide](../../../ENCODING-GUIDE.md); this skill is how to do the work so that it meets them.
Where the two disagree, follow the guide.

For the language itself, use `writing-l4-rules`, from the L4 plugin in `legalese/l4-ide`:

```
/plugin marketplace add legalese/l4-ide
/plugin install l4-computational-law@legalese
```

It teaches the syntax and points to the L4 documentation for the rest.
Everything here that says "encode" means "encode the way that skill says".

A copy of this skill is also kept in `legalese/l4-ide`, at `skills/encoding-a-subject/`, and on 29 December 2026 the two differ.
Only this copy has the check against the build that this repository pins, `newest-unstable.sh`, the schemas, `tests/run-tests.sh` with its fixtures, `references/splitting-lists.md`, the split of an encoding into law modules and one seat file for each seat (step 5), and the rule that every change goes through a pull request (step 10).
Only the l4-ide copy has step 2a ("Read for trouble first"), the extra things a brief must get right (step 2), the finer coverage rows (step 3), several rules of step 5 (one rule for one duty, lasting duties, what the text takes for granted, where the text is silent), three kinds of test in step 6, the third session that settles disagreements (step 8), and `srcrefs.py` and `fetch-main-l4.sh` under `assets/`.
Each copy has its own `check.sh`, and the two check different things.
For an encoding that goes into Commons, the encoding guide decides where a copy disagrees with it.

## How to work

Work as one session, from a brief that pins everything, with the strongest model you have at high effort, and finish with an independent test pass (step 8).
Most of the quality comes from the brief.

## Whose seat

An encoding answers the questions that a person asks about the law that applies to them, and that person's position is a **seat**.
The law itself is encoded from nobody's seat; each seat is a file on top of it (step 5).
There is always the seat of the individual the law is applied to (the tenant, under a tenancy law), and there may be others beside it, for other parties the law puts duties on (the landlord).
So a request to encode an Act "from the seat of the landlord" asks for that seat, and the tenant's is still required.
Settle the seats before you write the brief, and name them there.
Which seats a law needs, how their questions are put and where to record them are in the guide, under [Whose seat](../../../ENCODING-GUIDE.md#2-whose-seat); for the seat files, and for bringing an older encoding up to date, read [Law modules and seat files](../../../ENCODING-GUIDE.md#3-law-modules-and-seat-files).
Before a seat's questions are published, read [Before a question is published](../../../ENCODING-GUIDE.md#before-a-question-is-published): a question can mislead people although every test holds.

## The workflow

### 0. Before you start

- **Check with the main release of `l4` that this repository pins.** Commons wants encodings that the `l4-ide-build-*` release of [`legalese/l4-ide`](https://github.com/legalese/l4-ide/releases) named in [`.github/check-encoding/pinned-builds`](../../../.github/check-encoding/pinned-builds) reads; CI checks with that build, and the file changes only in a pull request of its own.
  Usually it is the `l4` in the current L4 VS Code extension; choose **Install L4 CLI** from its L4 menu to put it on your `PATH`.
  [`check.sh`](check.sh) (step 7) says when yours is not the pinned one, and where to get that build.
  Its release name, such as `l4-ide-build-121`, is the encoding's `target` in `encoding.json`.
  An encoding whose `target` is `unstable` is checked with the unstable build that the same file names, from [`legalese/prereleases`](https://github.com/legalese/prereleases/releases) (CI fetches it; on your machine, point `L4_UNSTABLE` at one and leave the main release in `L4`), and the log of `check.sh` says which build did the checking.
  That check is as strict as one for a main target: no error, no warning that `expected_warnings` does not declare, and as many failed and refused assertions as `expected_red` says.
  When the main release reads the encoding the same way as the unstable one, the log says so in a note and the target can name that main build, and a note is all it is: it never makes the check fail.
- **Look things up rather than guess.** Read the L4 documentation for any construct you are unsure of before you write it.
  An `l4` older than the pinned release can reject a construct the documentation describes, with a parse error that reads like your mistake: update it.
- **Leave `JL4_LIBRARY_PATH` unset.** The standard library is compiled into the binary and always matches it; pointing the variable elsewhere produces a cascade of `could not find a definition` errors.
- **Work in a checkout of this repository**, or of your fork of it if you are not in the Legalese GitHub organisation (step 10), and read the [encoding guide](../../../ENCODING-GUIDE.md) first.
- **Turn on the commit hook**, once in each clone: `git config core.hooksPath .githooks`. It refuses a commit that puts a script in `subjects/`.
- **Keep your scripts out of the repository.** If you write one to convert a source or to generate L4, commit what it made, and say how in `NOTES.md` or in the source's `.meta.json`. To check an encoding there is one script, [`check.sh`](check.sh), which also runs the skill's [`bare-duties.py`](bare-duties.py) (step 7): run it from here, and never copy either or write another.

### 1. Gather the sources, with provenance

Put every source file in one `inputs/` directory and record, for each: where it came from (URL), when you fetched it, its sha256, and whether it is **authoritative** or an **aid** (an unofficial consolidation, a translation, a commentary).

- **Fetch the instrument it is made under, too.** A regulation is made under an Act; a statutory instrument under a parent Act.
  You cannot tell whether a word in the subject is compelled or chosen without reading the text above it.
  For example, SEC Regulation Crowdfunding computes an investment limit from "the greater of" income or net worth, while the statute it implements says only "income or net worth … as applicable".
  Read alone, "greater of" looks like a command; read with the statute, it is a policy choice the regulator made and can reverse.
- **Look for the versions that matter.** A draft and the text as made; the text before and after an amendment. Each is a **vintage**, and each is in scope as its own answer.
- **Record the in-force date** the text is stated at — the consolidation banner, or the gazette date.
- **Quote from the fetched text, mechanically.** Every string you later put in the encoding should be copied from these files, never reconstructed from memory.
- **Link the text; do not deposit it.** `inputs/` is your working directory and stays out of the repository; in Commons the subject's `registers/source-bundle/` gets the record of each source, with the sha256 of its converted text and how to get it again. The guide's [Sources](../../../ENCODING-GUIDE.md#8-sources) section says what goes in the record, how to fetch, and which licences allow a quotation.

### 2. Write the brief

Copy [`assets/brief-template.md`](assets/brief-template.md) and fill in every ⟨…⟩.
[`references/example-brief.md`](references/example-brief.md) is a filled-in one.

The brief pins **scope** (which provisions, by number), **deliverables**, and **the rules that matter**.
Write it even when you are the encoder: it is what a reviewer reads to learn what you were trying to do, and what the independent test author in step 8 works from.
If you find yourself wanting to tell the encoder something that is not in the brief, put it in the brief.

### 3. Enumerate before you encode

Before writing a line of L4, list **every provision in scope** in a coverage table in `NOTES.md`: its number as the source writes it, its heading, and a disposition — `encoded`, `inert` (quoted but not operative, e.g. a purpose clause), `out-of-scope` (with a reason of real length), or `deferred`.
Everything starts `deferred`; move each row as you land it.

`l4 check` proves a module is valid L4, not that it is complete: a module that encodes Chapter 1 and stops passes exactly as cleanly as one that encodes the whole Act, and so does every test you wrote for Chapter 1.
The table is what shows under-coverage, and an encoding with rows still `deferred` says so out loud.

### 3a. List the limits before you write the rules

For each section, list every place where a person who read only that section, or only one sentence of it, would get a wrong or incomplete answer because other words change it.
This step calls each such place a limit; it does not mean a cap on a sum or on time.
The other words can be another section, another sentence of the same section, a note (the first day from which the section applies, or a law that is printed only there), or a definition, in another section or in an Act that defines words for every Act.
Make the list from the statute and all its notes, by somebody who has not seen the rules.
For each limit write a short story, a yes-or-no question, the answer of the section read alone, and the right answer: yes, no, "open" where the words can be read both ways, or "conflict" where the text gives two answers and no order between them.
Have two agents do it apart, and join the two lists.
That is more than this skill asks for elsewhere.
On Title 4 of the United States Code the joined list had 286 limits: the first list held 271 of them, the second 140, and 125 were on both.
When the rules exist, put every story to them as a test (step 6).
On Title 4 the list was made after the rules, and used to test and mend them; that it also helps to have it before the first rule is a judgment, not measured.
Where the list says that the text is open or contradicts itself, the rule asks the person or refuses, as step 5 says for a case the sources do not answer.
If you take one of the readings instead, enter the choice in the fork register (step 9) and tell the person that the answer rests on it.
A test of such a story expects that refusal, or one answer for each reading.
The list finds what tests miss: rules that had passed every test still answered 90 of the 286 stories wrongly.
It does not replace a reader who tries to break the rules: it held only 18 of the 41 faults that readers had reported on Title 4.
Keep the list beside `NOTES.md` and link it there.
The Title 4 row keeps its list as [`limits.csv`](../../../subjects/us/title-4-united-states-code-flag-and-seal-seat-of-government-and-the-states/encodings/legalese-sonnet-5.6-title4/limits.csv) and describes it in [section 4 of its `NOTES.md`](../../../subjects/us/title-4-united-states-code-flag-and-seal-seat-of-government-and-the-states/encodings/legalese-sonnet-5.6-title4/NOTES.md#4-the-list-of-limits).
Skip it only for a text without notes in which no provision changes the answer of another, such as one fee table; there a reader is enough (a judgment, not measured).

<!-- Evidence for step 3a, 29 December 2026.
One body of law (Title 4 of the United States Code, with all its notes); every agent a Claude model.
Recounted from the joined list: 286 limits, 125 on both lists, 146 on the first only, 15 on the second only.
Recounted from the last column of the row's `limits.csv`, the answers of the rules before they were mended against the list: 165 right, 90 wrong, 19 refused or said that they leave the point out, 12 with no rule.
Not recounted: "18 of the 41", the encoder's own count, where 41 is 17 faults that judges upheld and 24 that two later readers reported.
The "41 faults" in section 2 of the row's `NOTES.md` are another count, of the first questions.
The rules of Title 4 were written, and mended after a round of readers, before the list was made, so nobody has yet written a law's rules with the list in hand, and nothing here compares the two ways.
Five questions for people were later written over the list, and judges still upheld 69 faults in them. -->

### 4. Nouns first: one shared domain module

Read the whole source, then write **one module of nouns only**: the entities, their fields, the enumerations — `DECLARE` and nothing else. No rules, no `#EVAL`.
Every other module imports it.

The membership test: **could a witness of ordinary competence testify to this fact, or does answering it require reading the Act?** Only the first kind belongs here.
"The will was signed at the foot or end" is a fact a witness can testify to; whether that makes the will valid is a rule, and belongs with the section that says so.

A list the source uses in two places (the harm intended and the harm caused) is one type here, with one `BOOLEAN` field for each alternative.

Do this first: two chapters written separately each invent their own record for the same person or thing, and the difference only surfaces when the modules have to compose, by which time one of them has to be rewritten.

### 5. Encode the rules against those nouns

Now encode, a section or a unit at a time, moving each coverage row as you go.
How to write each construct is the job of `writing-l4-rules` and the L4 documentation it points to.
The rules that decide whether a reviewer can trust the result:

- **In the law's own words and language.** Stay as close to the source as L4 allows, and reword nothing to suit a question.
- **Isomorphic.** Someone holding the source beside your module can check it provision by provision.
  One source provision → one recognisable place in the L4, with the source's numbering and an `@ref` citation on every rule.
  If you keep the source as a text file, quote it and put source locators on the `@ref`, so that `check.sh` can check the quotation and the citation against the file: [`references/source-locators.md`](references/source-locators.md).
- **One leaf for each alternative the source lists**, including a list inside one phrase ("threatening, abusive or insulting words or behaviour"), in inert style, with the facts in a record so that a leaf reads as a path (`accused's intent's alarm`).
  This is the resolution to encode at; [`references/splitting-lists.md`](references/splitting-lists.md) says how, and what it changes.
  A name that still contains " or " needs a reason: the source defines the span, or it is a doublet that names one thing.
- **Vintages are inputs, never merged.** Where the law exists in two versions, take the vintage (the date the rules are read at) as an explicit `GIVEN` input, and give each vintage its own tests.
  A vintage that is silent on something answers with silence — never with a number borrowed from another vintage.
- **Say so where the sources do not answer** — never `FALSE`, `0` or a plausible default.
  Use the form the guide's [section 5](../../../ENCODING-GUIDE.md#5-writing-l4-that-the-stable-binary-accepts) asks for; `MAYBE` / `NOTHING` where the source itself names an absent case.
  Do not invent your own three-valued logic (`Established` / `Rejected` / `Unresolved` enums threaded through every rule): the language already has these, and a home-made version is one more thing a reviewer must learn before they can read a single rule.
- **Inputs as `GIVEN`**, threading a record where there are many facts. Do not use `ASSUME` for inputs.
- **`BRANCH IF … IF … OTHERWISE`, not chains of `ELSE IF`.**
- **Several modules, not one.** A 2,000-line single file cannot be reviewed section by section. Split along the source's own structure: the domain module, then one module per Part or topic, then the tests.
- **Another law's encoding is copied in, never referenced.**
  When a provision depends on another law that has its own encoding (an Interpretation Act's rules for counting time are the usual case), copy that encoding's module into your encoding folder and `IMPORT` it by name.
  Do not reach into the other encoding's folder, by a relative path or through `JL4_LIBRARY_PATH`: it is maintained on its own schedule, so when it changes your answers change with it, unreviewed, and when it moves your encoding stops loading.
  The rules for the copy:
  - **Byte for byte.** Never edit a copied module, not even to add a comment, so that anyone can check it against its source with one `diff`. If it needs a fix, fix it in its own encoding first, then copy it again.
  - **Its imports come too.** Copy every module it imports, other than the libraries that ship with `l4` (`prelude`, `daydate` and the rest).
  - **It must check with the pinned main release.** If it does not, do not copy it: take its effect as a named input, and say so in the fork register.
  - **If it does not answer your question, do not bend it.** Write what you need in your own module, and say in the fork register why the copy was not enough.
  - **Record where it came from** in `NOTES.md` (step 9): the source folder, the commit you copied it at, and its `sha256`. List it in `encoding.json`'s `modules` like any other module.
  - **Refresh it on purpose.** A newer version of the source is not picked up by itself. Copying it again is a change to your encoding: re-run `check.sh`, and record the new commit and `sha256` in `NOTES.md`.
- **A seat file for each seat.** It is an adapter: it takes the facts as that person would state them, asks the law modules, and passes on their answer. The questions and their `@export`s are here, and no law is. [#184](https://github.com/legalese/commons/pull/184) is an example.

### 6. Tests: from the source, never from the code

Write a tests module whose expected values come **from the source**: worked examples the source or the regulator prints, scenarios on both sides of every threshold and every date edge, one per route through each schedule, and — for a law with vintages — the same scenario asserted against each vintage.

- **Each leaf is tested for the difference it makes.** In an "or" list, each member alone gives yes and none gives no; in an "and" list, all give yes and each one missing gives no; the answers swap under a negation. Where two lists share a type, keep the member of the same name false in the other list. The full recipe is in [`references/splitting-lists.md`](references/splitting-lists.md).
- **A failing assertion is a finding.** Never edit an expected value until it matches what the code computed. If the source and the encoding disagree, one of them is wrong, and which one is the interesting question.
- **Some tests are meant to fail.** When you transcribe a table of expectations that the law as enacted does not meet (a draft's test cases run against the final text), keep those in their own file, say how many are expected to fail, and count them. That file doubles as proof your harness can fail.
- **Test count is not a quality measure.** More assertions do not make an encoding more faithful; tests that cover every route and edge do.

### 7. The self-check loop — read the diagnostics

Run [`check.sh`](check.sh) on the encoding's folder after every unit you land:

```bash
.claude/skills/encoding-a-subject/check.sh subjects/<jurisdiction>/<slug>/encodings/<name>
```

It checks that the files the guide asks for are there, that `encoding.json` and `subject.json` have their fields, that every quotation is in the text (a linked source's quotations are compared only where you give it your copy, with `check.sh --texts DIR`, and otherwise its last line says how many were not compared), and that every `.l4` file runs with the pinned main release.
For each file it prints the errors, the warnings, and the assertions satisfied, failed and refused. It ends with `PASSED`, or with the number of things to fix.
On your machine it judges the whole folder.
CI (`check-encoding`) judges the change: when a folder fails, it runs `check.sh` again on the folder as it was before your pull request, with the same builds, and goes red only for a warning or an error that your change adds, or another failure line the earlier run did not print.
What was failing already is printed in the log and is not counted, so a pull request is not stopped by a fault in the history of a folder it touches.
One fault is never history: when your pull request changes a `.l4` file of the row, a `target` that names another main build than the pinned one fails (`unstable` does not), and the log gives the line to write, because the row has just been checked with that build.
A new folder is judged as `check.sh` judges it, in full.

- **Report the numbers it prints, never "it's green".** `l4 run` on its own exits 0 when an assertion refuses to answer.
- **Fix what it reports in the encoding,** never by changing `check.sh`. If it is wrong, or does not check something that this law needs, tell the person you work for.
- **A test that is meant to fail is declared** in `expected_red` in `encoding.json`: the file, how many assertions fail or refuse, and why ([the fields](../../../ENCODING-GUIDE.md#the-fields-in-encodingjson)).
- **A warning that is meant to stay is declared** in `expected_warnings` in `encoding.json`: the file, how many warnings the table counts for it, and why, counted exactly under the build that checks it, so that a new warning or a fixed one is noticed ([the fields](../../../ENCODING-GUIDE.md#the-fields-in-encodingjson)).
- **It does not compare `#TRACE` output, or tell whether the encoding is right.** That is what step 8 and the human review are for.

**The duty check.**
A duty, ban or permission that takes no input and tests nothing is owed in every case, whatever the facts.
If the text puts a condition on it, the condition has to be in the rule: a rule that states a clause and a function of the same lines that answers for the clause are one encoding, so the rule calls the function.
The usual fault is a function beside the duty, over the same `@ref`, that only the tests call.
In the Supreme Court of Judicature Act row, 20 of its 33 duty rules took no input and tested nothing; eight now call their function (legalese/commons#277), and twelve are listed in its `NOTES.md` by kind.
Run [`bare-duties.py`](bare-duties.py) on the folder:

```bash
.claude/skills/encoding-a-subject/bare-duties.py subjects/<jurisdiction>/<slug>/encodings/<name>
```

It reads the parse that `l4 ast` prints, and lists each rule that imposes a duty, ban or permission, takes no input and tests nothing.
Under each that has a function beside it, it lists who does what, and the functions of the same module on the same lines that no duty calls, with their inputs.
Its last line counts the duty rules, those that take no input and test nothing, and those with such a function beside them; `check.sh` prints that line as a note.
It exits 0 whatever it finds: it is not a gate, and `check.sh` never fails for it.
Its silence is not an all-clear.
It does not see a duty that takes an input and tests nothing, such as one whose only input is the company's name, or a function in another module; the header of the script lists the rest.
`--joined` lists the other way round each duty that takes inputs and calls a function of the same lines.

For each rule it lists, either join the condition to the duty or say in `NOTES.md` why it is not joined (step 9).
First read what the function answers, with its inputs beside the party's act, which the listing prints, and join only when it answers that the duty applies or that it is lifted.

**It answers that the duty applies.**
Copy the function's `GIVEN` lines above the rule, and call the function on the answer that means the duty applies:

```l4
GIVEN `the matter is an appeal` IS A BOOLEAN
`joined prohibition` MEANS
    IF `bar on filing` `the matter is an appeal` EQUALS JUST TRUE
    THEN
        PARTY `the clerk`
        SHANT `file`
        HENCE FULFILLED
        LEST BREACH BY `the clerk` BECAUSE "filed"
    ELSE FULFILLED
```

That answer is `JUST TRUE` where the function says "the bar applies", and `JUST FALSE` where it says "the party may do the act" and the rule is the ban on it.

**It answers that the duty is lifted** (an exemption): write `IF` the function `EQUALS JUST TRUE THEN FULFILLED ELSE` the duty.
Such a function usually answers `JUST TRUE` or `NOTHING`, and its `NOTHING` is "the exemption does not reach the case", so the duty stands there; written the first way round, the duty vanishes for every party the exemption does not name.

Give each `#TRACE` of the rule the inputs for which the duty applies, after the rule's name, and add a `#TRACE` for which it does not: it ends `FULFILLED`, with nothing owed (for a lifted duty, the exempt case).
Every other caller of the rule passes the inputs too, a `HENCE` or `LEST` that names it as well as a `#TRACE`.
`l4 lts --contract NAME` takes only a rule that takes no input, so a joined duty leaves that list and shows in the `#TRACE`s.

Do not join these, and say in `NOTES.md` which kind each is:

- **The function answers whether the duty was kept**, or kept in time ("the person met the duty to answer"; "the notice was given within the period").
  Joined, a person who did nothing is told `FULFILLED`.
  A clock is of this kind when the time is all the text puts on the duty: a function that answers a date or an in-time verdict.
  A deadline on the duty is no reason to leave its condition off: "within 30 days after receiving the application, issue a certificate if he or she is satisfied" is joined to the function that holds "is satisfied".
- **An input of the function is the act, or a request for the act, and not a condition on it.**
  In the Supreme Court of Judicature Act row, the function beside s 44 takes "it is asked to reverse or substantially vary the decision ... on account of an error", and the court's act, reversing, is not the same as being asked to: joined, the ban would fail to arise when the court acts on its own motion.
- **The function mixes the condition with whether the duty was kept**, so that no function holds the condition alone.
- **No function holds the condition.**
  In a new encoding write it, as an input of the duty or as a function the duty calls; the note is for an older row that is not being changed.
- **A `NOTHING` that means a fact is missing, or that the text points outside itself, and not that the text does not reach the case.**
  `ELSE FULFILLED` says "nothing is owed", and for that arm the truth is "cannot tell".
  Read each `NOTHING` arm of the function; if any is of that kind, the duty refuses there: `CONSIDER` the function, the duty on the answer that means it applies, `FULFILLED` on the other, `WHEN NOTHING THEN REFUSE "<what is missing>"`. `main` reads `REFUSE` from build 109.
  Test whether the duty reaches the case before the missing fact: a case the duty does not reach is `FULFILLED`, not a refusal.
  The function's `NOTHING` cannot tell the two kinds apart: where its arms are of both, test the missing fact itself, which then has to be an input of the duty, and where there is none, leave the duty as it is and say so in `NOTES.md`.
  A refusal refuses the whole `#TRACE`: where several duties are joined with `RAND`, one missing fact refuses all of them, and `check.sh` does not count a refused `#TRACE`, so read the traces' output.

Three cautions on joining:

- **The inputs are read once, on the day the trace starts.**
  A condition that becomes true during the trace ("where an application is pending, no second application", the first application being made on day 1) is not true on day 0, and the joined ban answers `FULFILLED` for the second application where the bare rule answered `BREACHED`.
  Where the text makes the duty begin with an event inside the trace, start it in that event's `HENCE`.
- **Two functions beside one duty**, one for "applies" and one for "is lifted", are joined together: `IF applies EQUALS JUST TRUE AND NOT (lifted EQUALS JUST TRUE) THEN` the duty `ELSE FULFILLED`.
  Once the duty calls the first, it takes an input and the script stops listing it, so it will not remind you of the second.
- **A permission that holds "only if"** needs a ban on the act without the condition as well: joined alone, a party who lacks the condition and acts is `FULFILLED`.

Meng approved adding this check on 2026-12-28; the wording is decided by Claude 2026-12-28, pending Meng's review.

### 8. The independent test pass

Start a **fresh session** — one that has not seen your encoding — give it the brief and the sources, and have it decide what the answers should be **before** it opens the encoding. Only then does it read the encoding for names and write `tests-independent.l4` asserting those answers.
Every assertion it leaves failing is a disagreement between two readings of the source, and each one is worth your time.
Prompts for this, and for an optional adversarial reviewer, are in [`references/second-pass.md`](references/second-pass.md).

Before you deposit a seat file, have a fresh reader go through its questions as the guide says under [Before a question is published](../../../ENCODING-GUIDE.md#before-a-question-is-published), and name in `NOTES.md` any question you left out.

### 9. Write NOTES.md

A reviewer reads this first. It carries:

1. **What is encoded and what is not**, in a paragraph — the scope, stated as provisions.
   With it, **every seat** the encoding is written from, under a `## Seat` or `## Seats` heading.
2. **The coverage table** from step 3, with no row left `deferred` (or with the reason if some are).
3. **The fork register**: every ambiguity you met — the readings you saw, the one you took, and why, with the text that licenses each reading.
   Make the best case for each reading, not only for the one you took: people working with an agent tend to take the reading the agent argues for, and the register is where a reviewer sees the other reading and can choose it.
   A fork resolved by a court or the regulator says who settled it. "No ambiguities found" is a claim a reviewer will not believe; if you found none, say where you looked.
   Splitting a list opens forks that a long name hides: whether a list used twice must match (the harm caused being one of those intended), whether separate lists may be satisfied by different acts, and whether a noun is implied by its qualities. Register each.
4. **An answer table** where the subject has one — the fee for each service in each vintage, the threshold for each grade — with the provision cited per cell.
5. **What `check.sh` prints**, and which assertions are meant to fail or refuse, and why.
6. **Open questions** for a domain expert.
7. **Copied modules**, if any (step 5): for each module copied from another encoding, the folder it came from, the commit it was copied at, and its `sha256`.
8. **Duties that take no input**, from `bare-duties.py` (step 7): for each rule it lists, how it was settled, either joined to its condition or why not (the text puts no condition on it; the function answers whether the duty was kept, or a clock runs from an event, or the duty is to be done before one; one of the function's inputs is the act; no function holds the condition; a missing fact the duty cannot refuse on).
   A new encoding lists each one, or says the script lists none.
   `check.sh` prints the count and never fails for it; a new encoding settles every rule the script lists, and the reviewer reads that list.

### 10. Deposit it in Commons

What a contribution must look like is in the [encoding guide](../../../ENCODING-GUIDE.md); [`references/commons-deposit.md`](references/commons-deposit.md) has the commands.
In short: `subjects/<jurisdiction>/<slug>/` for the law, with the records of its sources in `registers/source-bundle/`, and `encodings/<name>/` for your encoding of it.
Send it as a pull request: from a branch if you are a member of the Legalese GitHub organisation, and from a fork if you are not.

### 11. Hand it over

Mark the encoding `draft` in `encoding.json`, set its `target` to the release you checked it with (such as `l4-ide-build-121`), and say, in its `not_reviewed` note, that no domain expert has read it against the source yet.
The review that turns `draft` into `reviewed` is a human who knows the law reading the modules section by section against the source — the guide calls it HG1 — and nothing automated substitutes for it.

## The failures seen most often

Each of these is a way for an encoding to look finished and not be:

| failure                                                      | what prevents it                                         |
| ------------------------------------------------------------ | -------------------------------------------------------- |
| a fifth of the Act encoded, every check green                | the coverage table (step 3)                              |
| the same person declared three ways in three chapters        | nouns first (step 4)                                     |
| one 2,000-line module nobody can review against the source   | split along the source's structure (step 5)              |
| a home-made `Unresolved` value instead of `REFUSE` / `MAYBE` | step 5                                                   |
| a number from the amended text answering for the original    | vintages as inputs (step 5)                              |
| a list of alternatives hidden inside one name                | one leaf for each alternative (step 5)                   |
| tests that restate the code, so they cannot fail             | tests from the source; the independent pass (steps 6, 8) |
| an expected value edited until the test passed               | a failing assertion is a finding (step 6)                |
| "all green" over a run with failed or refused assertions     | `check.sh`, not the exit code (step 7)                   |
| a duty owed in every case, its condition in a function       | `bare-duties.py` (step 7)                                |
| valid-looking syntax rejected by an old binary               | the pinned main release (step 0)                         |
| an encoding the pinned main release cannot read              | `check.sh` (step 7)                                      |
