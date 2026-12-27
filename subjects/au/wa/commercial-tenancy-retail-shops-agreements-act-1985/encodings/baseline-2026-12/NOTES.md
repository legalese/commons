# Commercial Tenancy (Retail Shops) Agreements Act 1985 (WA) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `retail-shops-wa.l4` | `retail-shops-wa-law.l4` | 17 |

- **The 17 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 53 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 21 December 2026 straight from the deposited text, from the seat of the tenant (a small retailer) and the landlord. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding; the first of this subject.

## Edition

The WA Legislation consolidation 04-g0-00 (currency start 30 June 2021), deposited on 7 September 2026 at ../../registers/source-bundle/mrdoc_43944.txt. The official landing page still showed it as the current version on 21 December 2026.

## Seats

- `retail-shops-wa.l4`: SEATS: (1) the tenant (a small retailer): "Does the Act cover my lease? Can I walk away because I was not given the disclosure statement or tenant guide? Do I get a five-year term, and by when must I exercise the option? What must the landlord tell me before my lease ends?"; (2) the landlord: "By when must I answer, notify, or give statements? Which of my costs can I recover?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `retail-shops-wa-cases.l4` 53 of 53: **53 of 53 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `retail-shops-wa-cases.l4` | 53 | 53 | 0 | 0 |

Total: 53 of 53 satisfied.

## Scope

- `retail-shops-wa.l4`: PROVISIONS COVERED: s 3(1) (retail shop, retail shop lease, retail shopping centre), s 3(4) (when a lease is entered into); s 6 (disclosure statement); s 6A (tenant guide); s 7(2)(b) (turnover statements); s 10(2) (deemed consent to assignment); s 11(2)(b), (3B), (3C)(a) (rent review timing); s 12(1), (1a)(a) (operating expenses timing); s 13(1), (2), (2A), (3)(a), (7b) (the five-year option); s 13B (statement of renewal intentions); s 13C (notice of the option date); s 14A(1) (relocation clauses); s 14B (landlord's legal costs). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 ss 6, 6A: "at least 7 days before the entering into" means given on or before the 7th day before the day of entry; "within 6 months after" ends on the same day six months later (month-end clamped), "within 60 days after" on the 60th day; the lease "terminates upon the expiry of a period of 14 days after the notice" is read as the 14th day after the notice being its last day.
- F2 ss 11(3B), (3C), 12: the landlord fails at the end of the 14th day, so the valuer's 7 days run from then (21 days after the request); "one month after" and "3 months after" are the same day that many months on, month-end clamped (so a period ending 28 February gives 28 May, not 31 May).
- F3 s 13: a term from day S to last day E is "more than 6 months" if E + 1 falls after the same day six months after S, and "less than 5 years" if E + 1 falls before the same day five years after S (so a lease of exactly five years, counting any option, gets no statutory option); the s 13(2)(a) total uses the same test from the start of earlier occupation; "not less than 30 days before the expiry" leaves 30 clear days, so the last day to exercise is 30 days before the term's last day; "not later than 5 years after the day of commencement" is the same day five years on.
- F4 s 13B(3): the "period of noncompliance" is the number of days from the end of the landlord's 30 days to the day it complies; the term is extended by that many days.
- F5 s 13C: a notice given more than 12 months before the option date is not given "as required"; the landlord must notify again, so no new date can be fixed until it does.
- Finding 1: s 13(1) lets the renewed term run to a day "not later than 5 years after the day of commencement", which read literally is one day longer than a five-year term from the same start (1 Jan 2027 → 1 Jan 2032, not 31 Dec 2031).
- Finding 2: the s 6 right to terminate for a late or missing disclosure statement is not subject to the s 6(3) excuse, which covers only an incomplete or misleading statement.
- Finding 3: in a retail shopping centre any business counts as a retail shop (a gym, a medical practice); outside a centre only a retail business (selling goods by retail, or a prescribed specified business) does. The 1000 square metre cut-off applies to the lettable area as the regulations define it.
- Finding 4 (source): the deposit (retrieved 7 September 2026) is the consolidation 04-g0-00, in force from 30 June 2021; the official landing page still showed it as current on 21 December 2026.
- Not modelled: ss 7(1), 8, 9 (turnover rent, keymoney and goodwill provisions void); s 11(1), (2)(a), (c), (2a), (3), (3a), (5), (8) (rent review bases, market rent and valuers); s 11A; s 12 beyond the two time limits (what operating expenses are recoverable, apportionment, audit, sinking and marketing funds ss 12A, 12B); ss 12C, 12D (opening hours, tenants' associations); s 13(3a), (3b), (4)-(10), s 13A (Tribunal extensions, head leases, landlord's termination, assignment); s 14 (compensation for disruption in a centre); s 14A(2) terms themselves; s 14C; s 15 (contracting out); Part IIA (unconscionable and misleading conduct); Part III (SAT, Small Business Commissioner); the regulations (prescribed forms, specified businesses, exemptions).

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

