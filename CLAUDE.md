# CLAUDE.md — `legalese/commons`

Notes for a coding assistant working in this repository.
It holds **law**: sources, and L4 encodings of them.
The tools — the L4 language, the `l4` binary, the pipeline — live in [`legalese/l4-ide`](https://github.com/legalese/l4-ide).

## Before you encode anything

**Read [`docs/ENCODING-GUIDE.md`](docs/ENCODING-GUIDE.md)** after this file: seats, seat layers, the stable-`l4` rules, priorities, the requirement ledgers, sources and commits, in one place.

**Load the L4 skills.** They do not live in this repository, so a session started here has neither unless the L4 plugin is installed:

```
/plugin marketplace add legalese/l4-plugin
/plugin install l4-computational-law@legalese
```

It carries two skills:

- **`encoding-a-subject`** — the workflow for encoding a whole Act, regulation or contract and filing it here: the brief, a coverage table, nouns before rules, tests taken from the source, a self-check, an independent test pass, and this repository's layout.
  **Start here for any request to "encode" something.**
- **`writing-l4-rules`** — the language itself.

If `/skills` does not list `encoding-a-subject`, the installed plugin predates it; read it at [`skills/encoding-a-subject/`](https://github.com/legalese/l4-ide/tree/unstable/skills/encoding-a-subject) in l4-ide.

**Get a current `l4`.** The plugin's `scripts/install-l4.sh` installs the release it was built against; otherwise take the newest archive from [`legalese/prereleases`](https://github.com/legalese/prereleases/releases).
`l4 --version` says which build you have, for example `unstable-20261209-17d951a (unstable, 17d951a, 2026-12-09)`.
A binary that answers ``Invalid option `--version'`` is from before mid-October 2026, so replace it.
A binary older than the skills rejects constructs the skills tell you exist, and the error reads like your mistake.
Leave `JL4_LIBRARY_PATH` unset.

## Whose seat, and the other design choices (ruled 2026-10-18)

These rules live in [`docs/ENCODING-GUIDE.md`](docs/ENCODING-GUIDE.md): section 2 says whose seat an encoding is written from, and section 4 gives the other design defaults.

## Longer encodings stay, and get a seat layer (ruled 2026-10-21)

These rules live in [`docs/ENCODING-GUIDE.md`](docs/ENCODING-GUIDE.md): section 3 covers seat layers, and section 2 covers more than one seat.

## Where things go

The layout is ruled in [`docs/directory-conventions.md`](docs/directory-conventions.md) (rulings of 2026-08-05; the ISO spelling ruled again 2026-09-26).

In short: `subjects/<jurisdiction>/<slug>/` for the law, with `<jurisdiction>` an ISO 3166 code in lowercase (`sg`, `il`, `us/ca`); `subjects/contracts/<genre>/<slug>/` for contract forms; and each encoding as its own row at `encodings/<row>/`, with an `encoding.json`, a `NOTES.md` and a `SOURCE-LICENSE.md` beside the `.l4`.
The `encoding-a-subject` skill's `references/commons-deposit.md` walks through it.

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

## When the encoding exists

The pipeline that takes a finished encoding further is internal ([`PIPELINE.md`](PIPELINE.md)), and you do not need it to produce a good encoding.
The two human gates are described in [`docs/ENCODING-GUIDE.md`](docs/ENCODING-GUIDE.md), section 9.
