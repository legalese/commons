# Retail Leases Act 1994 (NSW) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `retail-leases-nsw.l4` | `retail-leases-nsw-law.l4` | 16 |

- **The 16 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 54 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the tenant (lessee) and the landlord (lessor). Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding; the first of this subject.

## Edition

The NSW Legislation version in force on 19 February 2024 (nsw_legislation:2024-02-19/act-1994-046, scraped 13 September 2024), from the Open Australian Legal Corpus through the Hugging Face dataset viewer API, deposited on 21 December 2026 at ../../registers/source-bundle/act-1994-046.txt with its .meta.json. NOT the current official text: legislation.nsw.gov.au refuses automated access. The Retail Leases Amendment (Review) Act 2026 (No 73 of 2026, assented 26 November 2026) amends the Act from days to be proclaimed; it does not reach leases entered into before then. Check the official site before relying on it.

## Seats

- `retail-leases-nsw.l4`: SEATS: (1) the tenant (lessee): "Does the Act cover my lease? Can I walk away for a bad disclosure statement? When can I ask for market rent to be fixed before my option? What must the landlord tell me before the lease ends? Has my assignment been consented to?"; (2) the landlord (lessor): "By when must I disclose, register, lodge the bond, return the bank guarantee, or tell the tenant what happens at the end? How much notice for relocation or demolition? Is this rent review clause valid? May I charge this?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `retail-leases-nsw-cases.l4` 54 of 54: **54 of 54 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `retail-leases-nsw-cases.l4` | 54 | 54 | 0 | 0 |

Total: 54 of 54 satisfied.

## Scope

- `retail-leases-nsw.l4`: PROVISIONS COVERED: s 3 (business day); s 5(a), (b), s 6(1)(b), s 6A(1), (2) (application); s 11(1)-(3), s 11A(1) (disclosure statements; termination); s 14(1), (3), (4), s 45(1) (key-money and lease preparation expenses); s 16(1), (3) (registration); s 16BA(1)-(3) (bank guarantees); s 16C(2) (lodging security bonds); s 18(2)-(4) (rent review); s 32(1)(a), (2) (early market rent determination); s 34A(b), (d) (relocation); s 35(1)(b), (c), (2) (demolition); s 39(1), s 41(g), (h) (assignment); s 44(1)-(6) (lessor's intentions at end of lease). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 throughout: "n months" before or after a day is the same day that many months on or back, month-end clamped; "within 6 months after" ends on that day.
- F2 s 11(1) "at least 7 days before": given on or before the 7th day before entry; s 35(1)(c): the lessee's notice may be given from the same day six months before the notified date and, being "not less than 7 days", by the 7th day before it.
- Finding 1 (source): the text is the version in force on 19 February 2024 from the Open Australian Legal Corpus; legislation.nsw.gov.au refuses automated access (HTTP 403). Other amendments between February 2024 and November 2026 were not checked.
- Finding 2 (2026 Act): the Retail Leases Amendment (Review) Act 2026 (No 73 of 2026, assented 26 November 2026) commences on proclamation (none found by 21 December 2026). It replaces s 11 (disclosure, with a waiver of the 7 days if both parties take legal advice), adds s 14(4A), changes ss 5(d), 15(2), 16(2), 20, 28 and 34A(c1), and omits s 44(5) so that leases with options also get the end-of-lease notice. Its amendments do not apply to a lease entered into, or a disclosure statement given, before they commence.
- Finding 3: s 6(1)(b) counts the tenant's options in the 25-year limit, and s 16(3) counts them in the 3-year registration test.
- Finding 4: s 41(h) deems consent to an assignment if the landlord is silent for 28 days after the tenant has complied (as in WA, unlike Queensland).
- Not modelled: s 3 definitions of retail shop and retail shopping centre (inputs); Schedule 1 and 1A; ss 10, 12, 12A (compensation and undisclosed contributions); Part 2A beyond ss 16BA and 16C; ss 17, 19A-31A, 32A (turnover rent, outgoings, valuers); ss 33, 34, 36, 37; s 41A (assignor protection); s 44A; Parts 6-11 (trading hours, unconscionable conduct, mediation, the Tribunal); the Regulation.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

