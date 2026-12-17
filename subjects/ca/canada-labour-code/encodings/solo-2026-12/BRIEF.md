# Encoding brief: Canada Labour Code, individual termination and severance pay, in L4

You are producing an L4 encoding of the Canada Labour Code's rules on individual termination of employment and severance pay, and the regulations they rely on, from their sources.
This brief is the whole specification.
Read it fully before opening any source.

## The subject

**Canada Labour Code** (R.S.C., 1985, c. L-2), Part III (Standard Hours, Wages, Vacations and Holidays), Division X (Individual Terminations of Employment) and Division XI (Severance Pay); and the **Canada Labour Standards Regulations** (C.R.C., c. 986), made under the Code, in so far as Divisions X and XI rely on them.

Division X says when an employer who terminates an employee's employment must give written notice or wages in lieu of notice, how many weeks, when a written statement of the employee's benefits and pay must be given, what happens when a lay-off counts as a termination, and what the employer may not do during the notice period.
Division XI says when and how much severance pay is owed.
Both divisions leave some matters to regulations (ss 233 and 236): which lay-offs are not terminations, which absences do not interrupt continuity of employment, and what "regular hours of work" means; Regulations ss 29 to 32 make those rules, and they are sources too.
Part III covers only federally regulated employment; that is a matter of application outside the scope below.

**Seats** (whose questions the encoding answers): the **employee** whose employment ends or who is laid off ("am I owed notice, pay in lieu, a statement, severance, and by when?"), and the **employer** ("what must I give, to whom, by when, and what may I not do meanwhile?").

| vintage | source | where |
| --- | --- | --- |
| IN FORCE | the Code and the Regulations as consolidated in the deposited text | `INPUTS_DIR/R.S.C.-1985-c.-L-2.txt`, `INPUTS_DIR/C.R.C.-c.-986.txt` |
| NOT YET IN FORCE | amendments printed in the Code's "AMENDMENTS NOT IN FORCE" block that change a provision in scope: 2018, c. 27, s. 484 (a new s 229.1) and 2018, c. 27, s. 457(2) (a new s 189(1.5)) | the same Code file, after its `AMENDMENTS NOT IN FORCE` heading |

The deposited texts are conversions of the Justice Canada consolidations; they are not official versions, and the "current to" dates in their `.meta.json` files say what they show.
The "RELATED PROVISIONS" and "AMENDMENTS NOT IN FORCE" blocks at the end of the Code file are not the law in force: read them only for the vintage named above, and say in `NOTES.md` if you find another amendment in them that touches the scope.
The French version is equally authoritative and is not deposited; say so in `NOTES.md`, and do not reconstruct it.

All inputs are under `INPUTS_DIR`. Read them there and nowhere else.
Do not read any other formalisation of the Canada Labour Code, in any language, in any repository or on the web, and do not use the web at all.
You may read other encodings in this commons checkout only for the one named under "Rules that matter" (the Interpretation Act's time module), and for the form of `encoding.json`, `NOTES.md` and `check.sh`.

## Scope — pinned, do not widen or narrow

- Code s 166: only the definitions the provisions below use.
- Code s 189: only as ss 234 and 237 apply it.
- Code Division X, ss 229.1 to 234; ss 233 (regulation-making power) may be `inert`.
- Code Division XI, ss 235 to 237; s 236 (regulation-making power) may be `inert`.
- Regulations ss 29, 30, 31 and 32.
- The not-yet-in-force vintages of s 229.1 and s 189(1.5), as an input saying which vintage applies.

Out of scope, each with a coverage row and its reason: Division IX (group termination), except as the provisions in scope refer to it (s 229.1's new paragraph (a) refers to s 212.1(1), which is not in the in-force text: register that); complaints and remedies (ss 240 to 246, 251.1 and following); whether Part III applies to an employer at all.

## Deliverables, all under `DEPOSIT`

1. `.l4` modules with ASCII filenames, in English. Put the shared nouns (the employee, the employer, the employment, the termination, the lay-off, the notice, the payment, the statement, and their fields and enumerations) in one module that the others import; then one module per Division and one for the Regulations.
2. **Both kinds of rule.**
   Decision functions for what can be computed (the applicable number of weeks, whether a lay-off is deemed a termination, the latest day for the statement, the severance amount, and so on), and **regulative rules** (`MUST` … `WITHIN` …, with what follows a breach) for the duties: s 230(1), s 230(2), s 230(2.2), s 231, s 232 and s 235(1).
   A reader must be able to run one scenario and see which duties were met and which were breached, including a scenario in which one duty in a section is met and another is breached.
   Read the regulative-rule pages of `writing-l4-rules` and check in `references/dialects.md` what `main` reads before writing them.
3. A tests module, or several, asserting for each scenario what the SOURCE says the answer is.
   The source prints no worked examples, so write scenarios on both sides of every threshold (each completed-service tier, each period in Regulations s 30, each date limit), one through each route of s 230(1) and of s 230(2.2), each paragraph of s 229.1 and of Regulations s 30 alone, and each vintage.
   Use real calendar dates (`IMPORT daydate`), not day numbers.
4. `NOTES.md`: what is encoded and what is not; the seats; a **coverage table** (every provision in scope, by subsection and paragraph, with its disposition); a **fork register** (every ambiguity you met, the readings you saw, the one you took and why, with the words that license each reading); every place where a provision makes an exception to another ("does not apply", "except", "unless … in which case", "subject to", "deemed", "for greater certainty", "whether or not"), with how you wrote it; an **answer table** of the applicable number of weeks and the severance amount by completed service; and the output of `check.sh`.
5. `check.sh`, with `fetch-main-l4.sh` beside it, copied from the `encoding-a-subject` skill's `assets/`, and `encoding.json` in the form other commons encodings use (`draft`, with a `not_reviewed` note saying no domain expert has read it).
6. Keep the source quotations checkable: quote the deposited text on `-- src:N | text` lines and put source locators on every `@ref`, as `references/source-locators.md` in the `encoding-a-subject` skill describes; copy `assets/srcrefs.py` beside `check.sh` and run its check.

## Rules that matter

- **Encode isomorphically.** A reader holding the source beside your module checks it subsection by subsection, with the source's numbering and an `@ref` on every rule.
- **One leaf for each alternative the source lists**, even inside one phrase, in inert style, with the facts in a record: see "Split every list inside a phrase" in `writing-l4-rules`' `references/drafting-patterns.md`. Test each leaf for the difference it makes.
- **Another law's encoding is copied in, never referenced.** The federal Interpretation Act's encoding, `subjects/ca/interpretation-act/encodings/legalese-sonnet-5.5/` in this checkout, has a time module (`ca-interpretation-time.l4`) for counting periods and days; read its `NOTES.md` on what it answers and what it refuses before deciding whether to use it. If you use a module, copy it and every module it imports into `DEPOSIT` byte for byte, `IMPORT` it by name, never edit it, and record its folder, the commit (`git -C <checkout> log -1 --format=%H -- <file>`) and its `sha256` in `NOTES.md`. If it does not answer your question or does not read on `main`, do not copy it: write what you need and say why in the fork register.
- **Each vintage is its own answer**, chosen by an input; a vintage that is silent answers with silence.
- **Where the sources do not answer, `NOTHING` in a `MAYBE`**: never `FALSE`, never `0`, never a plausible default. A gap is a finding, not a bug.
- **An assertion that fails is a finding.** Never edit an expected value to match what the code computed. Report it.
- **Read the diagnostics, not the exit code**, as the skill's step 7 says. Report the numbers `check.sh` prints.
- Money is in Canadian dollars; "week", "day", "month" and "year" mean what the sources and the Interpretation Act make them mean, and where they say nothing, that is a fork to register.

## Toolchain

**Target compiler: `main`, build 98 or later.**
This is the compiler that has to read the deposit, and it is not the compiler you run: running an `unstable` binary does not license `unstable` syntax.
Read `references/dialects.md` in the `writing-l4-rules` skill first, and use only what it says `main` reads; where this brief asks for something it lists as unavailable on `main`, use its "write instead" column, or leave it out and say which in `NOTES.md`.
Run `check.sh` with the newest main build and again with `L4_MAIN_BUILD=98` (and no `L4_MAIN`), and paste both outputs into `NOTES.md`.
The binary is `L4_BIN`, the `unstable` prerelease `unstable-20261216-53bcd91`.
Leave `JL4_LIBRARY_PATH` unset.
`L4_BIN check FILE` typechecks; `L4_BIN run FILE` also evaluates every `#EVAL` and `#ASSERT`.
The skills `writing-l4-rules` and `encoding-a-subject` are yours to read and use, and the commons `ENCODING-GUIDE.md` is the house layout.
