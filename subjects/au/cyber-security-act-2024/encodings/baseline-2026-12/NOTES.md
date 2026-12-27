# Cyber Security Act 2024 (Cth) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `csa-cyber-clock.l4` | `csa-cyber-clock-law.l4` | 1 |
| `csa-ransomware.l4` | `csa-ransomware-law.l4` | 4 |

- **The 5 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 28 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the business that made a ransomware payment, and any entity running the cyber-incident clock across the three regimes. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. Earlier encodings of this subject, if any, are left as they are.

## Edition

The Act as made (No. 98, 2024; C2024A00098), ../../registers/source-bundle/C2024A00098.txt (already in the repository); the Cyber Security (Ransomware Payment Reporting) Rules 2025 as made (F2025L00278), deposited on 20 December 2026 at ../../registers/source-bundle/F2025L00278.txt with its .meta.json. The commencement date of Part 3 is not in the deposit and was not checked.

## Seats

- `csa-ransomware.l4`: SEAT: the business that paid a ransom, or learned that one was paid for it: "Must I report the payment?", "Within how many hours?", "What must the report say?", "Can it be used against me?".
- `csa-cyber-clock.l4`: SEAT: a business hit by a cyber attack, in its first days. It joins three encodings without restating any rule: csa-ransomware.l4 (this folder), and two modules copied byte for byte from their own encodings (NOTES.md, "Copied modules"): soci-incident.l4 from ../../../security-of-critical-infrastructure-act-2018/encodings/baseline-2026-12/ and pa-ndb-entity.l4 from ../../../privacy-act-1988/encodings/baseline-2026-12/.

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `csa-cases.l4` 28 of 28: **28 of 28 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `csa-cases.l4` | 28 | 28 | 0 | 0 |

Total: 28 of 28 satisfied.

## Scope

- `csa-ransomware.l4`: PROVISIONS COVERED: Act ss 8 (entity, designated Commonwealth body), 9 (as an input), 26(1)-(5), 27(1), (2), (5), 28(1), 29(2), 32(2) (as glosses on the last question). Rules ss 6(1), 7 (as a checklist). Out, with reasons, in NOTES.md.
- `csa-cyber-clock.l4`: joins csa-ransomware.l4 and the copied soci-incident.l4 and pa-ndb-entity.l4 into one timeline of reporting deadlines after a cyber incident; it adds no rule of its own.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- CSA finding: Rules s 6(2) part-year formula is an embedded equation: input. Turnover must EXCEED $3m (exactly $3m: no).
- CSA: Part 3 commencement date not in deposit; not checked.
- CSA: entity "responsible entity for CI asset to which Part 2B does not apply" is not an RBE at all (s 26(2)(a)(iii), (b)) -- finding: such an entity owes no ransomware report whatever its turnover.

## Copied modules

IMPORT does not reach across folders, so these modules are byte-for-byte copies. Change the source first, then copy it again and update the hash.

| Copy | Source | sha256 |
|---|---|---|
| `soci-incident.l4` | `../../../security-of-critical-infrastructure-act-2018/encodings/baseline-2026-12/soci-incident.l4` | `074c24dfce3226128541ad4a09b1906afcb68a0fb6f902065248a3a5a2d3eae9` |
| `pa-ndb-entity.l4` | `../../../privacy-act-1988/encodings/baseline-2026-12/pa-ndb-entity.l4` | `e4fae8bc4180611a923f5a53b7a678b2c3f6534aecabb299865fcc3ad4d99578` |

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

