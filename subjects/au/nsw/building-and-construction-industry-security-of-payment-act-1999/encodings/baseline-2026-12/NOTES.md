# Building and Construction Industry Security of Payment Act 1999 (NSW) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `sop-nsw.l4` | `sop-nsw-law.l4` | 11 |

- **The 11 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 37 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 21 December 2026 straight from the deposited text, from the seat of the claimant (head contractor, subcontractor or supplier) and the respondent. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding; the first of this subject. It asks the same questions as the WA and Queensland security of payment encodings (baseline-2026-12), so the three states can be compared.

## Edition

The NSW Legislation version in force on 20 August 2024 (nsw_legislation:2024-08-20/act-1999-046, scraped 13 September 2024), from the Open Australian Legal Corpus through the Hugging Face dataset viewer API, deposited on 21 December 2026 at ../../registers/source-bundle/act-1999-046.txt with its .meta.json. NOT the current official text: legislation.nsw.gov.au refuses automated access. Check the official site before relying on it.

## Seats

- `sop-nsw.l4`: SEATS: (1) the claimant (a head contractor, subcontractor or supplier): "When must I be paid? What can I do if I am not? By when must I give notice of intention to adjudicate, and apply? From when may I claim, and until when? When may I suspend work?"; (2) the respondent: "By when must I give a payment schedule? By when must I lodge my adjudication response, and pay what the adjudicator determines?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `sop-nsw-cases.l4` 37 of 37: **37 of 37 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `sop-nsw-cases.l4` | 37 | 37 | 0 | 0 |

Total: 37 of 37 satisfied.

## Scope

- `sop-nsw.l4`: PROVISIONS COVERED: s 4 (business day); s 7 (application; the carve-outs as inputs); s 11(1)-(1C), (8) (due date); s 12 (pay when paid, as a note); s 13(1A), (1B), (4) (when a payment claim may be served); s 14(4) (payment schedule); ss 15, 16 (what the claimant may do); s 17(1)-(3) (adjudication application, including the s 17(2) notice); s 20(1), (2A) (adjudication response); s 21(3) (time for determining); s 23 (paying the adjudicated amount); s 27(1) (suspension). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 11(1A), (1B), (8): a contract day earlier than 15 (head contractor) or 20 (subcontractor) business days applies; a later one has no effect and the statutory day applies. Under an exempt residential construction contract (s 11(1C)) the contract's day applies whatever it is; with no express provision, 10 business days.
- F2 s 13(4) "the period of 12 months after": the same day twelve months later, month-end clamped (29 Feb 2028 → 28 Feb 2029).
- F3 s 17(2)(a) "within the period of 20 business days immediately following the due date": by the 20th business day after it; s 17(3)(e) "within 10 business days after the end of the 5-day period": the period ends on the 5th business day after the respondent received the notice, the application may be made from the next day and by the 10th business day after that 5th day; s 27(1) "at least 2 business days have passed": suspension from the day after the 2nd business day.
- Finding 1: the NSW business day (s 4) excludes only weekends, public holidays and 27-31 December. Unlike WA (22 Dec-10 Jan) and Queensland (22-24 Dec, 27-31 Dec, 2-10 Jan), 21-24 December and early January count, so a claim served just before Christmas falls due in late January, about three weeks earlier than under the WA Act.
- Finding 2: with no payment schedule, the claimant cannot adjudicate straight away: it must serve a s 17(2) notice within 20 business days after the due date and give the respondent 5 business days to provide a schedule; then apply within 10 business days.
- Finding 3: the owner-occupier carve-out (s 7(2)(b)) is repealed. A contract connected with an owner-occupier construction contract is an "exempt residential construction contract": its due date is the contract's own day (no 15/20-day cap), or 10 business days.
- Finding 4: the adjudication response window is short: the later of 5 business days after receiving the application and 2 after notice of acceptance (s 20(1)), against 10 (WA) and 10/7 or 15/12 (Qld).
- Finding 5 (source): the text is the version in force on 20 August 2024 from the Open Australian Legal Corpus, read through the dataset viewer's older partial conversion; the official site refuses automated access. A web search on 21 Dec 2026 found no later amending Act (a 2025 reform package was reported abandoned), but one undated source says a passed, uncommenced amendment renames "business days" as "working days" without changing time limits. Neither is confirmed.
- Not modelled: s 12A retention money trust; ss 26A-26F retention by the principal contractor; s 11(3)-(7) lien over unfixed plant and materials; s 13(7)-(9) supporting statements (offences); s 17A withdrawal; ss 22, 24-26 determination content, certificates, judgment, new applications; s 31 service rules (the day of service is an input); Part 3A-5 enforcement and offences; interest under s 11(2).

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

