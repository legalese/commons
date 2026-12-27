# Retail Shop Leases Act 1994 (Qld) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `retail-leases-qld.l4` | `retail-leases-qld-law.l4` | 18 |

- **The 18 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 62 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 21 December 2026 straight from the deposited text, from the seat of the lessee (a small retailer) and the lessor. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding; the first of this subject. It asks many of the same questions as the WA retail shop leases encoding (baseline-2026-12), so the two states can be compared.

## Edition

The Queensland Legislation version in force from 1 August 2025, deposited on 22 September 2026 at ../../registers/source-bundle/act-1994-047.txt. The official site still showed it as the current version on 21 December 2026.

## Seats

- `retail-leases-qld.l4`: SEATS: (1) the lessee (a small retailer): "Does the Act cover my lease, and how much of it? Can I end the lease over the disclosure statement? Can the rent be reviewed again this year? When can I ask for the market rent before exercising my option? What must the lessor tell me, and by when, before my option date or the end of my lease? What happens if my business is relocated or the building demolished?"; (2) the lessor: "By when must I give the lease, the outgoings estimate and audited statement, and the option and renewal notices? Which of my costs can I recover?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `retail-leases-qld-cases.l4` 62 of 62: **62 of 62 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `retail-leases-qld-cases.l4` | 62 | 62 | 0 | 0 |

Total: 62 of 62 satisfied.

## Scope

- `retail-leases-qld.l4`: PROVISIONS COVERED: s 5A (retail shop lease), s 5B (retail shop), s 5D (retail shopping centre); s 11 (when a lease is entered into); ss 20A, 20C (short term leases, service stations); ss 21A, 21B, 21E, 21F (disclosure and termination); s 22 (lease document); s 27(2), (3), (8), (11) (one review a year; lease year); s 27A (early determination of market rent); ss 38A(2), 38B(2), 38C (outgoings estimate and audited statement); s 46 (option date notice); s 46AA (renewal notice and extension); ss 46D(3), 46E (relocation); ss 46I(3), 46J(2) (demolition); s 48 (the lessor's costs); s 50(1)(c) (no answer to a request to assign); s 50A (release of assignor). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 throughout: "1 month after", "3 months after", "at least 3 months before" and the like are the same day that many months on or back, month-end clamped; "within 7 days", "within 14 days", "within 30 days" and "21 days after" end on that numbered day. A lease from day s to last day e is "not more than" n months if e + 1 is on or before the same day n months after s (so a lease of exactly 6 months is a short term lease, and one of exactly 12 months is a lease "of not more than 1 year").
- F2 s 21B: "at least 7 days before" means given on or before the 7th day before entry; a statement given after entry never complies, even with a waiver notice.
- F3 s 46AA: a lessor's notice given before the notice period opens is not given "within the notice period"; the extension then runs from a later notice, not yet known. The extension is answered only when the notice is late and the lessee asked for it.
- Finding 1: s 27(2) allows one rent review in each year of the lease after the first; years run from the day of entry (s 11), not from the commencement date in the lease; a lease entered into on 29 February starts its later years on 28 February.
- Finding 2: unlike WA (s 10(2), consent deemed after 28 days), a Queensland lessor's silence for a month on a request to assign only creates a retail tenancy dispute (s 50(1)); consent is not deemed.
- Finding 3: an office or service tenancy in a centre is outside the Act if retail is 25% or less of the lettable area of its level (or single level building) when the lease is entered into (s 5A(3)); exactly 25% is outside.
- Finding 4: s 46 (notice of the option date, 2 to 6 months before) states no consequence; WA's s 13C extends the option, Queensland leaves a failure to dispute resolution.
- Finding 5 (source): the deposit (22 September 2026) is the version in force from 1 August 2025, still shown as current on 21 December 2026.
- Not modelled: s 5A(2)(b)-(g) and s 5C details (inputs; retail businesses are prescribed by regulation); ss 13, 14, 18-20B (former Act and transitional leases, government leases); ss 21C, 21D (sublease and franchise disclosure); ss 22A-22E (lessee, assignor and assignee disclosure, advice reports); s 24 and Division 2-3 (payments, turnover rent and confidentiality); ss 27(4)-(7), 28-36A (review bases, specialist retail valuers, ratchet clauses); s 38 apportionment and what outgoings are recoverable; ss 39-41 (key money, sinking funds, marketing); Division 7 (compensation); s 45; ss 46F-46G, 46K (relocation terms and compensation); ss 46A-46B (unconscionable conduct); ss 47, 49, 50(2), 50B; Parts 7-8 (trading hours, mediation and QCAT); the regulations.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

