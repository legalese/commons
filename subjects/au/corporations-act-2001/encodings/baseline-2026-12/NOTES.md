# Corporations Act 2001 (Cth) — baseline-2026-12

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-21 December 2026 straight from the deposited text, from the seat of the director, the company, the liquidator, a creditor or counterparty, the acquirer of shares, and the financial services licensee or product issuer (each module names its seats). Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A new encoding. Earlier encodings of this subject, if any, are left as they are.

## Edition

Compilation No. 151, compilation date 4 December 2026 (C2026C00553), deposited on 20 December 2026 at ../../registers/source-bundle/C2026C00553.txt beside the older deposit C2004A00818.txt (C2026C00432), which is unchanged. Nine Symbol-font arrows in the ss 632 and 634 diagrams were mapped to → (see the .meta.json). Regulation 5.3B.03 is read from ../../../corporations-regulations-2001/registers/source-bundle/F2001B00274.txt.

## Seats

- `ca-insolvency-director.l4`: SEATS: (1) a director, before a debt is incurred: "If the company takes this on, do I contravene s 588G(2)? Am I in the safe harbour? Is a defence open to me?"; (2) the company's board: "May we appoint an administrator, or a small business restructuring practitioner? When must the administrator's creditors' meeting be held?".
- `ca-insolvency-counterparty.l4`: SEATS: (1) a creditor who was paid before the winding up: "Can the liquidator claw this back? By when must the liquidator sue? Have I a defence?"; (2) a counterparty to a contract: "The company has gone into administration (or receivership, or a rescue scheme). Can I terminate?"; (3) a creditor who also owes the company: "What can I prove for after set-off?".
- `ca-takeovers.l4`: SEAT: a person buying voting shares, or running a takeover bid: "Does this purchase break the 20% rule, or is it excepted? Must I give a substantial holding notice, and by when? When does my offer period end now that I have passed 50%?".
- `ca-breach-reporting.l4`: SEAT: the compliance officer of an Australian financial services licensee: "Is this a reportable situation? Must we report it, by when? Must we report another licensee's adviser? Must we make a target market determination, and tell ASIC about a dealing outside it?".

## Checks

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `ca-insolvency-director-cases.l4` | 44 | 44 | 0 | 0 |
| `ca-insolvency-counterparty-cases.l4` | 55 | 55 | 0 | 0 |
| `ca-takeovers-cases.l4` | 30 | 30 | 0 | 0 |
| `ca-breach-reporting-cases.l4` | 29 | 29 | 0 | 0 |

Total: 158 of 158 satisfied.

## Scope

- `ca-insolvency-director.l4`: PROVISIONS COVERED: ss 95A, 455A(1)-(2) (solvency); s 588G(1), (1A), (2) (insolvent trading, civil); s 588GA(1), (4)-(6) (safe harbour); s 588GAAB(1), (3) (restructuring safe harbour); s 588H(2)-(5) (defences); s 436A (appointing an administrator); s 439A(1), (2), (5) (convening period); ss 453B, 453C with reg 5.3B.03 of the Corporations Regulations 2001 (appointing a restructuring practitioner). Out, with reasons, in NOTES.md.
- `ca-insolvency-counterparty.l4`: PROVISIONS COVERED: ss 588FA(1)-(3), 588FB(1), 588FC, 588FE(1)-(6A) but not (2A)-(2D) or (6B), 588FF(3), 588FG(2); the stays on ipso facto rights in ss 415D(1), (2), (4)-(6), 434J(1), (2), (4), (5), (7) and 451E(1), (2), (4), (5), (7); s 553C. Out, with reasons, in NOTES.md.
- `ca-takeovers.l4`: PROVISIONS COVERED: s 606(1) (the 20% prohibition); s 611 items 7 and 9 as modelled exceptions, the other items as one input; s 9 (substantial holding, paragraph (a), at 5%; business day); ss 671B(1)(a), (c), (d), 671BA(1), (2), 671BK(1)(a) (substantial holding notices, as in force from 4 December 2026); s 624(1), (2) (offer period). Out, with reasons, in NOTES.md.
- `ca-breach-reporting.l4`: PROVISIONS COVERED: ss 912D(1), (2), (4) (reportable situation; deemed significant breach); s 912DAA(1), (3), (5), (6) (report about yourself); s 912DAB(1), (3)-(5) (report about another licensee's adviser); s 994B(1)-(4) (target market determination required); s 994G (notice of a significant dealing outside the target market). Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 439A(5)(a) "less than 25 business days before Good Friday": fewer than 25 business days fall after that day and before Good Friday (tested at the edge, 18/19 Feb 2027).
- F2 s 439A(2) "within 5 business days before, or within 5 business days after": window from the 5th business day before the end of the convening period to the 5th after.
- F3 "during the n months ending on the relation-back day": after the same day n months earlier (month-end clamped), up to and including the relation-back day.
- F4 s 588FF(3) "3 years after" / "12 months after": the same day 36/12 months later (clamped).
- Finding 1: s 9 business day (place concerned) has no Christmas-break exclusion, unlike CCA s 51ABK; a December administration still runs through the holidays.
- Finding 2: s 588FA(3) running account — the payment is a preference only if the whole relationship, treated as one transaction, is.
- Finding 3: the stays (ss 415D, 434J, 451E) reach only contracts covered by the 2017 amending Act's application rule; that rule is not in the compilation, so it is an input. Not checked.
- Finding 4: s 588FE(3), (4), (5) periods all END on the relation-back day; a transaction after it is caught only by (2) (insolvent transaction) or (6)/(6A).
- Finding 5: s 415D has no written-consent exception (434J(7), 451E(7) do).
- Finding 6: reg 5.3B.03: liabilities "must not exceed $1 million" — exactly $1m is eligible; prescribed periods 7 years.
- Not modelled: 588FE(2A)-(2D), (6B); 588E presumptions; 588FGA; s 91 relation-back day table (input); 513A-C (input); court extensions/orders lifting stays; secured creditor carve-outs (ss 441A-441D, 451H-451K); 588G(3) offence; 588GAB/GAC creditor-defeating dispositions; 588M compensation.

- F5 s 671BA(1)(b) "next trading day ... after the person becomes aware": the first listed trading day strictly after the day of awareness.
- F6 s 624(2) "within the last 7 days of the offer period": the end day and the 6 days before it.
- F7 s 912D(1)(d): an investigation's "no breach" result is reportable only if the investigation reached (c), i.e. ran more than 30 days.
- F8 ss 912DAA(3), 912DAB(3),(5) "within 30 days after": the 30th day after the day of knowledge.
- Finding 1 (takeovers): s 9 "substantial holding" para (a) still counts votes in which the person has relevant interests (5%), while ss 671BB/671BK from 4 Dec 2026 work on the s 671BL "holding percentage", which also counts deemed economic interests. The trigger test and the movement test may not use the same figure; not resolved here (treated as one input). Needs a human read of Part 6C.1A.
- Finding 2 (takeovers): item 9 creep needs 19% "throughout the 6 months" — modelled as the lowest point in the period; and the 3 points are measured against the voting power 6 months before, not the current figure.
- Finding 3 (breach): s 912D(4)(a) thresholds differ: 3 months' possible imprisonment for dishonesty offences, 12 months otherwise.
- Finding 4 (breach): s 994G is "as soon as practicable, and in any case within 10 business days" — the encoding gives only the outer limit.
- Not modelled: s 606(2), (4); the 611 items other than 7 and 9 (one input); "someone else's voting power"; 671B(1)(b); derivative percentages 671BK(1)(b),(c); s 633 timetable; s 411 schemes (procedural; left out); 912D(3) core obligation mapping (folded into the answer); 994C-994F reviews and records.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.
