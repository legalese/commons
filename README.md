# L4 Commons

**Making the world's laws and contracts understandable by AI.**

Every entry here is a body of law (a statute, a regulation, a contract form) encoded in
[L4](https://github.com/legalese/l4-ide), the language for law, together with what a reader
can check it against: section-by-section citations back to the source, scenario
tests, a fork register recording every place the text can reasonably be read two ways, and,
once someone qualified has checked it, a signed human review.
None of these proves that an encoding is right.

From the _canons of construction_ to the construction of canon: where the interpretive
tradition leaves construction implicit in a reader's judgement, an entry here carries its
construction on its face — which reading was taken at each ambiguous site, on what argument
or authority, and what turns on the difference.

**Status (27 December 2026):** 1,244 subjects with L4 encodings, 1,425 encodings in all, across 18 jurisdictions.
All are drafts (two are marked experimental), and none is marked reviewed.
About four in five were written by one AI agent working alone, which also wrote the tests, with no independent check on record.
When independent readers checked three of these against their Acts, they found 22, 27 and 50 faults that can make the answer to a question wrong.
Treat an encoding as a first draft until its notes say who has checked it.
Most are scoped first passes, covering the provisions behind the most common questions about an Act rather than the whole Act; each row's `NOTES.md` says what it covers and what it leaves out.
This repository was called `canon` until October 2026; old links redirect here.

## Contributor's guide: add your country's law

1. Fork this repository and open your copy in [Claude Code](https://claude.com/claude-code); [ENCODING-GUIDE.md](ENCODING-GUIDE.md), section 9, gives the commands.
2. Load the two L4 skills: `encoding-a-subject` comes with the repository, and `writing-l4-rules` comes from the L4 plugin; section 1 of the guide says how.
3. Point it at a law and ask for the whole job, for example:
   _"Encode the Interpretation Act of Malaysia for the L4 Commons, solo, with the `encoding-a-subject` skill, and finish with a pull request to legalese/commons."_
4. That is one session doing the whole job: it gathers the official text, writes a brief, encodes the law section by section with citations, tests it with the newest main release of `l4`, has an independent pass write tests from the source alone, writes `NOTES.md`, and opens a pull request from your fork.

What we care about most in a contribution is **the forks**.
Wherever the text can reasonably be read two ways (an "and" that might be an "or", an exception that might attach at either level, a deadline that might count calendar or working days), do not quietly pick one:

- record the fork in `NOTES.md`: the readings, the one you took, and the text that licenses each;
- write a **discriminating example** for it: a concrete scenario whose answer differs under each reading, kept as a test, so that anyone can see exactly what turns on the choice.

A fork with a discriminating example is a question a lawyer can often answer in minutes, and those answers are what turn a `draft` into a `reviewed` encoding.
Your contribution is welcome as a draft; say in `NOTES.md` what you did not cover.

## Layout: one class, many instances

Each body of law has its own folder, `subjects/<jurisdiction>/<slug>/`, and its encodings sit side by side under `encodings/` inside it.
[ENCODING-GUIDE.md](ENCODING-GUIDE.md), section 9, gives the folder tree, what to write in each file, and how to send a contribution.

The layout is a **class/instance** design: the generic "⟨body of law⟩: go" template (the
subject-sidecar shape) is the class; each encoding job is an instance expected to veer, and
its divergences are recorded in its own `NOTES.md` — never by forking the template.

How the tree **above** these leaves is organised — jurisdictions and their subdivisions,
commercial-contract genres, and leaves that index an encoding hosted in someone else's
repository instead of vendoring it here — is set out in
[docs/directory-conventions.md](docs/directory-conventions.md).

## Status vocabulary

Every subject declares exactly one of:

| status                   | meaning                                                                        |
| ------------------------ | ------------------------------------------------------------------------------ |
| `draft`                  | the encoding exists; no claim of fidelity is made                              |
| `adversarially-reviewed` | machine gates passed; independent adversarial review completed                 |
| `reviewed`               | a named domain expert has signed HG1: the encoding is isomorphic to its source |

## Versioning: two axes, deliberately separate

The **encoding version** (semver, `version` in each encoding's `encoding.json`) numbers the encoding itself — it
increments when the L4 changes.

The **law-time axis** is separate: an encoding is written for the editions of the law that it says it covers, and for no others.
Where it covers more than one, its rules carry dated arms, each giving the rule from a stated date, or a table of versions.
`l4` does not enforce that limit: an encoding with no dated arms gives its one answer whatever date you have in mind, without a warning, and one with dated arms may do the same for a date before its first arm, unless its author made it refuse.
Most encodings here are checked with a `main` build of `l4`; there, a rule that depends on the edition takes the date as an ordinary input.
One checked with an `unstable` build can instead read `RULES EFFECTIVE DATE`, and be asked about a date with `EVAL UNDER RULES EFFECTIVE AT`; `main` has neither.
A small amendment is a new dated arm in the same encoding; a restructured Act, or a full consolidated encoding of a new edition, may be a sibling encoding, which must say which one it continues.

## Gates: human sign-off you can verify yourself

Review here is not a badge; it is a **detached SSH signature over a content digest** of the
reviewed files. Each subject's `gates/` directory carries the signed payload, the signature,
and the `allowed_signers` entry. To verify one:

```
ssh-keygen -Y verify -f gates/allowed_signers -I <signer> -n l4-go-gate \
  -s gates/HG1.payload.sig < gates/HG1.payload.txt
```

A signature binds to content — edit the encoding and the grant visibly no longer verifies.
Waivers, where used, are equally on the record: a waiver is a verdict with a reason attached,
never an absence. Agents can verify signatures; they cannot make them.

## Licensing

- **Everything authored here** — encodings, cases, schemas, harnesses, reports — is licensed
  under [Apache-2.0](LICENSE).
- **A new encoding links to its source and leaves the text out**; texts deposited earlier stay ([ENCODING-GUIDE.md](ENCODING-GUIDE.md), section 8).
- **Quoted legal text carries its own terms**, recorded per subject in `SOURCE-LICENSE.md`
  and attributed in [NOTICE](NOTICE). United States federal material is in the public domain
  (17 U.S.C. § 105 and the edicts-of-government doctrine); United Kingdom legislation is
  quoted under the [Open Government Licence v3](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)
  with attribution.
- **Prose artifacts** (conversion reports, commentary, comparison notes) may additionally be
  offered under CC-BY-4.0 where a subject's `SOURCE-LICENSE.md` says so, so they can flow
  into attribution-share-alike wikis without ShareAlike reaching the encodings.

## Tooling

This repository holds law; the tools live in [legalese/l4-ide](https://github.com/legalese/l4-ide), except the encoding skill in [`.claude/skills/encoding-a-subject/`](.claude/skills/encoding-a-subject/SKILL.md).
[ENCODING-GUIDE.md](ENCODING-GUIDE.md) says which skills to load and which `l4` to check an encoding with.
