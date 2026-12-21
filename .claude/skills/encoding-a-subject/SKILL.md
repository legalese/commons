---
name: encoding-a-subject
description: Encodes a whole body of law — an Act, a set of regulations, a fee schedule, a standard-form contract — into L4 from its source text, and deposits the result in legalese/commons. Covers the work around the L4 itself — gathering the sources, writing the brief, a coverage table so nothing is silently skipped, nouns before rules, tests taken from the source, a self-check that reads diagnostics rather than exit codes, an independent test pass, NOTES.md, and the Commons layout. Use when the user asks to encode, formalise or translate an entire statute, regulation or contract into L4, to "do an encoding" of something for Commons, or to write a brief for one. For L4 syntax and drafting idioms it hands off to `writing-l4-rules`.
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

## How to work

Work as one session, from a brief that pins everything, with the strongest model you have at high effort, and finish with an independent test pass (step 8).
Most of the quality comes from the brief.

## Whose seat

An encoding answers the questions that a person asks about the law that applies to them, and that person's position is a **seat**.
There is always the seat of the individual the law is applied to (the tenant, under a tenancy law), and there may be others beside it, for other parties the law puts duties on (the landlord).
So a request to encode an Act "from the seat of the landlord" asks for that seat, and the tenant's is still required.
Settle the seats before you write the brief, and name them there.
Which seats a law needs, how their questions are put and where to record them are in the guide, under [Whose seat](../../../ENCODING-GUIDE.md#2-whose-seat); to add a seat to a law that already has a longer encoding, read [Longer encodings and seat layers](../../../ENCODING-GUIDE.md#3-longer-encodings-and-seat-layers).

## The workflow

### 0. Before you start

- **Check with the newest main release of `l4`.** Commons wants encodings that the newest `l4-ide-build-*` release of [`legalese/l4-ide`](https://github.com/legalese/l4-ide/releases) reads.
  That is the `l4` in the current L4 VS Code extension; choose **Install L4 CLI** from its L4 menu to put it on your `PATH`.
  [`assets/fetch-main-l4.sh`](assets/fetch-main-l4.sh) fetches the same binary, and `check.sh` (step 7) runs every module with it.
  Its release name, such as `l4-ide-build-119`, is the encoding's `target` in `encoding.json`; `check.sh` prints it.
- **Look things up rather than guess.** Read the L4 documentation for any construct you are unsure of before you write it.
  An `l4` older than the newest release can reject a construct the documentation describes, with a parse error that reads like your mistake: update it.
- **Leave `JL4_LIBRARY_PATH` unset.** The standard library is compiled into the binary and always matches it; pointing the variable elsewhere produces a cascade of `could not find a definition` errors.
- **Work in a checkout of this repository**, or of your fork of it if you are not in the Legalese GitHub organisation (step 10), and read the [encoding guide](../../../ENCODING-GUIDE.md) first.

### 1. Gather the sources, with provenance

Put every source file in one `inputs/` directory and record, for each: where it came from (URL), when you fetched it, its sha256, and whether it is **authoritative** or an **aid** (an unofficial consolidation, a translation, a commentary).

- **Fetch the instrument it is made under, too.** A regulation is made under an Act; a statutory instrument under a parent Act.
  You cannot tell whether a word in the subject is compelled or chosen without reading the text above it.
  For example, SEC Regulation Crowdfunding computes an investment limit from "the greater of" income or net worth, while the statute it implements says only "income or net worth … as applicable".
  Read alone, "greater of" looks like a command; read with the statute, it is a policy choice the regulator made and can reverse.
- **Look for the versions that matter.** A draft and the text as made; the text before and after an amendment. Each is a **vintage**, and each is in scope as its own answer.
- **Record the in-force date** the text is stated at — the consolidation banner, or the gazette date.
- **Quote from the fetched text, mechanically.** Every string you later put in the encoding should be copied from these files, never reconstructed from memory.
- **Deposit the text.** `inputs/` is your working directory; in Commons the text of the law goes in the subject's `registers/source-bundle/`. The guide's [Sources](../../../ENCODING-GUIDE.md#8-sources) section says what goes beside it, how to fetch, and which licences allow a deposit.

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

- **Isomorphic.** Someone holding the source beside your module can check it provision by provision.
  One source provision → one recognisable place in the L4, with the source's numbering and an `@ref` citation on every rule.
  If you keep the source as a text file, quote it and put source locators on the `@ref`, so that a script can check the quotation and the citation against the file: [`references/source-locators.md`](references/source-locators.md).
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
  - **It must check with the newest main release.** If it does not, do not copy it: take its effect as a named input, and say so in the fork register.
  - **If it does not answer your question, do not bend it.** Write what you need in your own module, and say in the fork register why the copy was not enough.
  - **Record where it came from** in `NOTES.md` (step 9): the source folder, the commit you copied it at, and its `sha256`. List it in `encoding.json`'s `modules` like any other module.
  - **Refresh it on purpose.** A newer version of the source is not picked up by itself. Copying it again is a change to your encoding: re-run `check.sh`, and record the new commit and `sha256` in `NOTES.md`.

### 6. Tests: from the source, never from the code

Write a tests module whose expected values come **from the source**: worked examples the source or the regulator prints, scenarios on both sides of every threshold and every date edge, one per route through each schedule, and — for a law with vintages — the same scenario asserted against each vintage.

- **Each leaf is tested for the difference it makes.** In an "or" list, each member alone gives yes and none gives no; in an "and" list, all give yes and each one missing gives no; the answers swap under a negation. Where two lists share a type, keep the member of the same name false in the other list. The full recipe is in [`references/splitting-lists.md`](references/splitting-lists.md).
- **A failing assertion is a finding.** Never edit an expected value until it matches what the code computed. If the source and the encoding disagree, one of them is wrong, and which one is the interesting question.
- **Some tests are meant to fail.** When you transcribe a table of expectations that the law as enacted does not meet (a draft's test cases run against the final text), keep those in their own file, say how many are expected to fail, and count them. That file doubles as proof your harness can fail.
- **Test count is not a quality measure.** More assertions do not make an encoding more faithful; tests that cover every route and edge do.

### 7. The self-check loop — read the diagnostics

**Read the diagnostics, not only the exit code.**
`l4 run` exits 1 when an `#ASSERT` fails, but it exits 0 when one refuses, and no exit code says which assertion failed or how many ran.
The outcome is printed in one of three shapes, and only the first is on the `Message:` line itself:

- `Message:  assertion failed`, at `DiagnosticSeverity_Error`;
- `Message:`, then on the next line `assertion failed: expected a refusal, but the expression produced a value`, also at Error, from an `#ASSERT REFUSED` whose expression answered;
- `Message:`, then on the next line `assertion refused: …`, at **Warning**, from an `#ASSERT` whose expression refused. It is never an error, so a check that counts errors passes it.

Copy [`assets/check.sh`](assets/check.sh) into the encoding directory, with [`assets/fetch-main-l4.sh`](assets/fetch-main-l4.sh) beside it.
It runs every module and prints, per module, errors, assertions satisfied, failed and refused, reading the line after every `Message:` so that all three shapes are counted.
It exits non-zero on any error that is not an expected failed assertion, on any refused assertion, and when a module's failures differ from the count its `expected_failed` table gives (zero, unless you list a module that is meant to fail):

```bash
L4=/path/to/l4 ./check.sh
```

Run it after every unit you land. Report the numbers it prints, never "it's green".

**It also checks with the newest main release.**
`check.sh` runs every module with the newest main release as well as with your `l4`, and compares the four counts; `fetch-main-l4.sh` fetches that release and caches it.
A line that ends `reads differently on main` is a module the newest main release cannot read as it stands: look up what it rejects in the L4 documentation, and write that instead.
A module the main release does not finish within `L4_MAIN_TIMEOUT` seconds (300 unless you set it) is red as well.
Exit status 2 means the main step did not run (no main build for your platform, no network, no `fetch-main-l4.sh`), and that is not a pass.
Every module is run twice, with your environment (a module that fetches over the network or reads `ENV` does that twice), and the comparison is of counts, not of which assertion fails.
The check counts error diagnostics and assertion lines and nothing else, so it does not see a different `#TRACE` outcome: if the `l4` you write with is not the newest main release, run each file that has a `#TRACE` with both and compare the traces yourself.

### 8. The independent test pass

Start a **fresh session** — one that has not seen your encoding — give it the brief and the sources, and have it decide what the answers should be **before** it opens the encoding. Only then does it read the encoding for names and write `tests-independent.l4` asserting those answers.
Every assertion it leaves failing is a disagreement between two readings of the source, and each one is worth your time.
Prompts for this, and for an optional adversarial reviewer, are in [`references/second-pass.md`](references/second-pass.md).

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
5. **What `check.sh` prints**, main columns included, the `l4 --version` line and the release name of the main release it compared with, and which failing assertions are expected, and why.
6. **Open questions** for a domain expert.
7. **Copied modules**, if any (step 5): for each module copied from another encoding, the folder it came from, the commit it was copied at, and its `sha256`.

### 10. Deposit it in Commons

What a contribution must look like is in the [encoding guide](../../../ENCODING-GUIDE.md); [`references/commons-deposit.md`](references/commons-deposit.md) has the commands.
In short: `subjects/<jurisdiction>/<slug>/` for the law, with its text in `registers/source-bundle/`, and `encodings/<name>/` for your encoding of it.
Members of the Legalese GitHub organisation commit to `main`; anyone else is welcome through a fork and a pull request.

### 11. Hand it over

Mark the encoding `draft` in `encoding.json`, set its `target` to the release name `check.sh` printed (such as `l4-ide-build-119`), and say, in its `not_reviewed` note, that no domain expert has read it against the source yet.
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
| valid-looking syntax rejected by an old binary               | the newest main release (step 0)                         |
| an encoding the newest main release cannot read              | the main check in `check.sh` (step 7)                    |
