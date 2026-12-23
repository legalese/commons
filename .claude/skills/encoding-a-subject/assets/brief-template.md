# Encoding brief: ⟨short name of the law⟩, in L4

<!--
Fill in every ⟨…⟩. Delete these comments before you hand the brief to anyone.
The brief is the whole specification: an encoder who reads only this file and the
sources should be able to produce the deliverables without asking you anything.
If you find yourself wanting to say something to the encoder that is not in here,
it belongs in here.
-->

You are producing an L4 encoding of ⟨the law⟩ from its sources.
This brief is the whole specification.
Read it fully before opening any source.

## The subject

**⟨Official title, in the authoritative language⟩** — ⟨English title, citation, gazette reference⟩.

⟨One paragraph: what this law does, who it applies to, and which instrument it is made under.
If it is subsidiary legislation, name the parent Act and the empowering section, and say that the parent is a source too.⟩

**Seats** (whose questions the encoding answers): ⟨the individual the law is applied to, always, e.g. the tenant; then any other party that needs a seat, e.g. the landlord; each named with the law's own word, in the law's language⟩.

<!--
If the law exists in more than one version that matters (a draft and the text as made,
the text before and after an amendment, two consolidations), list each one as a VINTAGE.
Every vintage is in scope, and each is its own answer. Delete the table if there is only one.
-->

| vintage           | source                      | where           |
| ----------------- | --------------------------- | --------------- |
| ⟨e.g. AS MADE⟩    | ⟨gazette issue, date⟩       | `inputs/⟨file⟩` |
| ⟨e.g. AS AMENDED⟩ | ⟨amending instrument, date⟩ | `inputs/⟨file⟩` |

⟨Say which text is authoritative, and which files are unofficial aids (consolidations, translations).
If a source is incomplete — a screenshot, an extract — say what it does not show, and say: what it does not show, you do not know.⟩

All inputs are under `INPUTS_DIR`. Read them there and nowhere else.

## Scope — pinned, do not widen or narrow

⟨List the provisions in scope by number: "ss. 2, 3, 6 and the Second Schedule, 7, 8, 9" — or "every section of Part 3" — or "the whole Act".
Name anything deliberately left out, and why.⟩

## Deliverables, all under `DEPOSIT`

1. `.l4` modules with ASCII filenames. Decompose as you see fit, but put the shared nouns (the entities, their fields, the enumerations) in one module that the others import.
   All names are in the language of the law. ⟨If that is not English: each file starts with `@lang ⟨he⟩`.⟩
   They say what the law says, in its own words, and have no `@export`.
2. **A seat file for each seat** named above: `⟨prefix⟩-seat.l4` for the individual, `⟨prefix⟩-seat-⟨party⟩.l4` for each other party, with that person's questions as `@export`s. ⟨List the questions each seat must be able to ask.⟩
   Each has its own case file.
3. A tests module that asserts, for each scenario, what the SOURCE says the answer is.
   ⟨Name any scenario set the tests must cover: worked examples printed in the source, a regulator's published examples, a table of cases.⟩
4. `NOTES.md`: what is encoded, what is not, a **coverage table** (every provision in scope, with its disposition), a **fork register** (every ambiguity you met, the readings you saw, the one you took and why), and ⟨any answer table the reader will want — e.g. the fee for each service in each vintage, with the regulation cited per cell⟩.
5. `encoding.json` and `SOURCE-LICENSE.md`, as section 9 of the Commons encoding guide describes them.
6. The output of the `encoding-a-subject` skill's `check.sh`, run on `DEPOSIT` and pasted into `NOTES.md`.

No scripts: do not copy `check.sh` into `DEPOSIT`, do not write another, and keep any script you use to make a file out of the repository.

## Rules that matter

- **Encode isomorphically.** A reader holding the source beside your module checks it line by line.
  Cite the section or regulation on every rule with an `@ref` line.
  ⟨If the source is kept as a plain-text file, add: "Quote it on `-- src:N | text` lines and put source locators on the `@ref`, as `references/source-locators.md` in the `encoding-a-subject` skill describes; `check.sh` checks them."⟩
- **Keep the law's own words.** Rules and facts are named with the words of the source, with its actor, verb, negatives and exceptions. Nothing is reworded to suit a question.
- **A seat file is an adapter.** It takes the person's facts, calls the law modules and returns their answer. It holds no rule, number or date of its own: see `references/seat-files.md` in the `encoding-a-subject` skill.
- **One leaf for each alternative the source lists**, even inside one phrase (a span the source defines stays whole), in inert style, with the facts in a record: see `references/splitting-lists.md` in the `encoding-a-subject` skill.
  Test each leaf for the difference it makes, and register the readings the split exposes.
- **Another law's encoding is copied in, never referenced.** Where a provision depends on another law that has its own encoding ⟨name it, e.g. "the Interpretation Act's rules for counting time, in `⟨its folder⟩`"⟩, copy that module into `DEPOSIT` byte for byte and `IMPORT` it by name; never import it from the other folder by path or through `JL4_LIBRARY_PATH`. Never edit the copy. Record its source folder, commit and `sha256` in `NOTES.md`. If it does not check with the newest main release, or does not answer your question, do not copy it: take its effect as a named input, or write your own, and say why in the fork register.
- **Each vintage is its own answer, not one merged answer.** Where the law has vintages, the vintage is an input. Where a vintage is silent, the answer is that it is silent — never a number borrowed from another vintage.
- **Where the sources do not answer, say so** in the form section 5 of the Commons encoding guide asks for — never `FALSE`, never `0`, never a plausible default. A gap is a finding, not a bug.
- **An assertion that fails is a finding.** Never edit an expected value to match what the code computed. Report it.
- **Read the diagnostics, not the exit code.** `l4 run` exits 0 when an `#ASSERT` refuses, and no exit code says which assertion failed. A failure says `assertion failed` (at Error severity, on the `Message:` line or the line after it); a refusal says `assertion refused` (at Warning, on the line after `Message:`). Never report green for a run whose output you did not read.
- ⟨Anything subject-specific: date arithmetic needs `IMPORT daydate`; money is in ⟨currency⟩; "day" means ⟨calendar/business⟩ day per s. ⟨n⟩ …⟩

## Toolchain

The binary is `L4_BIN`: the newest main release of `l4` (an `l4-ide-build-*` release of `legalese/l4-ide`, or the `l4` in the current L4 VS Code extension).
Write only what it reads. Its release name, such as `l4-ide-build-121`, goes in `encoding.json` as `target`.
Leave `JL4_LIBRARY_PATH` unset: the standard library is compiled into the binary and always matches it.
`L4_BIN check FILE` typechecks; `L4_BIN run FILE` also evaluates every `#EVAL` and `#ASSERT`.
The L4 authoring skill `writing-l4-rules` is yours to read and use; look up any construct you are unsure of in the L4 documentation it points to.
