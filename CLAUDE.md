# CLAUDE.md — `legalese/commons`

Notes for a coding assistant working in this repository.
It holds **law**: sources, and L4 encodings of them.
The tools — the L4 language, the `l4` binary, the pipeline — live in [`legalese/l4-ide`](https://github.com/legalese/l4-ide).

## Before you encode anything

**Read [`docs/ENCODING-GUIDE.md`](docs/ENCODING-GUIDE.md)** after this file: seats, seat layers, the stable-`l4` rules, priorities, the requirement ledgers, sources and commits, in one place.

**Use the `encoding-a-subject` skill** for any request to "encode" something.
It lives in this repository, at [`.claude/skills/encoding-a-subject/`](.claude/skills/encoding-a-subject/SKILL.md), so a session started in a Commons checkout has it.
It is the workflow for encoding a whole Act, regulation or contract and filing it here: the brief, a coverage table, nouns before rules, tests taken from the source, a self-check, an independent test pass, and this repository's layout.

**Load `writing-l4-rules`, the skill for the language,** from the L4 plugin in `legalese/l4-ide`:

```
/plugin marketplace add legalese/l4-ide
/plugin install l4-computational-law@legalese
```

**Check with the newest main release of `l4`.** That is the `l4` in the current L4 VS Code extension (its **L4: Install L4 CLI** command puts it on your `PATH`); the skill's `assets/fetch-main-l4.sh` downloads it too.
`l4 --version` names the build, with `main` in the brackets; a build that does not say `main` is a pre-release, and an encoding that only a pre-release accepts cannot be deployed.
Leave `JL4_LIBRARY_PATH` unset.

## Whose seat, and the other design choices (ruled 2026-10-18)

These rules live in [`docs/ENCODING-GUIDE.md`](docs/ENCODING-GUIDE.md): section 2 says whose seat an encoding is written from, and section 4 gives the other design defaults.

## Longer encodings stay, and get a seat layer (ruled 2026-10-21)

These rules live in [`docs/ENCODING-GUIDE.md`](docs/ENCODING-GUIDE.md): section 3 covers seat layers, and section 2 covers more than one seat.

## Where things go

The layout is ruled in [`docs/directory-conventions.md`](docs/directory-conventions.md) (rulings of 2026-08-05; the ISO spelling ruled again 2026-09-26).

In short: `subjects/<jurisdiction>/<slug>/` for the law, with `<jurisdiction>` an ISO 3166 code in lowercase (`sg`, `il`, `us/ca`); `subjects/contracts/<genre>/<slug>/` for contract forms; and each encoding as its own row at `encodings/<row>/`, with an `encoding.json`, a `NOTES.md` and a `SOURCE-LICENSE.md` beside the `.l4`.
The skill's [`references/commons-deposit.md`](.claude/skills/encoding-a-subject/references/commons-deposit.md) walks through it.

Before creating a subject, check whether the law already has one: a second encoding of a law is a new row beside the others, and rows are equal.

**Where to commit.** Members of the `legalese` GitHub organisation commit straight to `main` (ruled 2026-09-26).
**Contributions from outside Legalese are welcome**, by the standard GitHub route: fork this repository, commit to a branch of your fork, and open a pull request against `main`.

## Worked examples to read first

- `subjects/il/hvac-work-licensing-2025/encodings/legalese/` — a Law and its fee regulations in three vintages, with a scope statement, a fork register, a table of every fee in each vintage, and a test file that is meant to fail and says how many times.
- `subjects/sg/child-support/` — a subject whose primary source is an announcement rather than a statute, and says so.

## The requirement ledger

Singapore's encoding priority comes from the requirement ledger, `subjects/sg/requirements.jsonl`.
It is described in [`docs/ledger/LEDGER.md`](docs/ledger/LEDGER.md), and
[`docs/ledger/NOTE-TO-ENCODER.md`](docs/ledger/NOTE-TO-ENCODER.md) says how to take work from it.
`python docs/ledger/check-ledger.py` validates it and prints the open queue.

## Only law lives here

Commons holds the law and its encodings. Tools, consoles, pipelines and simulations are kept in a
separate repository; nothing under `subjects/` depends on them.
The one exception is the `encoding-a-subject` skill in `.claude/skills/`, which says how an encoding is made for this repository.

## When the encoding exists

The pipeline that takes a finished encoding further is internal ([`PIPELINE.md`](PIPELINE.md)), and you do not need it to produce a good encoding.
The two human gates are described in [`docs/ENCODING-GUIDE.md`](docs/ENCODING-GUIDE.md), section 9.
