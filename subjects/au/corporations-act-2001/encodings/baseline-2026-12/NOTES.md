# Corporations Act 2001 (Cth) — baseline-2026-12

**Brought up to date on 23 December 2026** (version 0.2.0; [#184](https://github.com/legalese/commons/pull/184) is the model). Each module that held questions is now two files, a **law module** with no `@export` and a **seat file** that holds the questions:

| seat file (the questions) | law module (the rules) | questions |
|---|---|---|
| `ca-breach-reporting.l4` | `ca-breach-reporting-law.l4` | 6 |
| `ca-insolvency-counterparty.l4` | `ca-insolvency-counterparty-law.l4` | 7 |
| `ca-insolvency-director.l4` | `ca-insolvency-director-law.l4` | 5 |
| `ca-meetings-capital.l4` | `ca-meetings-capital-law.l4` | 12 |
| `ca-mis.l4` | `ca-mis-law.l4` | 4 |
| `ca-scheme.l4` | `ca-scheme-law.l4` | 5 |
| `ca-statutory-demand.l4` | `ca-statutory-demand-law.l4` | 9 |
| `ca-takeovers.l4` | `ca-takeovers-law.l4` | 4 |

- **The 52 questions keep their names, inputs, `@desc`s and answers.** Checked on the seat files' text: every question's title, inputs and result type are the same as before the split. The 255 assertions in the old case files are unchanged and pass. Each seat question is a one-line call to the law module.
- **The law functions have new names** (written from no seat), so that no name is defined in two files.
- **Not done in this pass.** (1) The law modules' inputs and record fields still carry the wording of the seat they were first written for ("I", "my"): the cases call them by those names. (2) The rules were moved, not redrafted into the Act's own words. (3) No cases were added for the law modules asked directly. (4) `check.sh` passed with `l4-ide-build-122`, the newest main release, so `target` is now that build. (5) The `§` groups are as they were.

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 20-22 December 2026 straight from the deposited text, from the seat of the director, the company, the liquidator, a creditor or counterparty, the acquirer of shares, the financial services licensee or product issuer, the company's board and members, the creditor serving a statutory demand, and the promoter or responsible entity of a managed investment scheme (each module names its seats). Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

Four modules (insolvency x2, takeovers, breach reporting) were added on 20 December 2026; three (statutory demands, meetings and capital reductions, schemes of arrangement) on 21 December 2026; one (managed investment schemes) on 22 December 2026. Earlier encodings of this subject, if any, are left as they are.

## Edition

Compilation No. 151, compilation date 4 December 2026 (C2026C00553), deposited on 20 December 2026 at ../../registers/source-bundle/C2026C00553.txt beside the older deposit C2004A00818.txt (C2026C00432), which is unchanged. Nine Symbol-font arrows in the ss 632 and 634 diagrams were mapped to → (see the .meta.json). Regulations 5.3B.03 and 5.4.01AAA are read from ../../../corporations-regulations-2001/registers/source-bundle/F2001B00274.txt (F2026C00854, retrieved 21 October 2026; a newer compilation, F2026C01364 from 4 December 2026, was not deposited).

## Seats

- `ca-insolvency-director.l4`: SEATS: (1) a director, before a debt is incurred: "If the company takes this on, do I contravene s 588G(2)? Am I in the safe harbour? Is a defence open to me?"; (2) the company's board: "May we appoint an administrator, or a small business restructuring practitioner? When must the administrator's creditors' meeting be held?".
- `ca-insolvency-counterparty.l4`: SEATS: (1) a creditor who was paid before the winding up: "Can the liquidator claw this back? By when must the liquidator sue? Have I a defence?"; (2) a counterparty to a contract: "The company has gone into administration (or receivership, or a rescue scheme). Can I terminate?"; (3) a creditor who also owes the company: "What can I prove for after set-off?".
- `ca-takeovers.l4`: SEAT: a person buying voting shares, or running a takeover bid: "Does this purchase break the 20% rule, or is it excepted? Must I give a substantial holding notice, and by when? When does my offer period end now that I have passed 50%?".
- `ca-breach-reporting.l4`: SEAT: the compliance officer of an Australian financial services licensee: "Is this a reportable situation? Must we report it, by when? Must we report another licensee's adviser? Must we make a target market determination, and tell ASIC about a dealing outside it?".
- `ca-statutory-demand.l4`: SEATS: (1) the creditor: "Can I serve a statutory demand for this debt? When does the company fail to comply, and until when can I rely on that failure to presume insolvency?"; (2) the company: "By when must I apply to set the demand aside? Will the court set it aside? Can I raise this ground later?".
- `ca-meetings-capital.l4`: SEATS: (1) the company (its board and company secretary): "How much notice must we give, and can we shorten it? By when must the notice go out? By when must we hold the AGM, or a meeting members asked for? Is this capital reduction equal or selective, what approval does it need, and when can we make it?"; (2) members: "Can we requisition a meeting, call one ourselves, or put a resolution? When will it be considered? Did the special resolution pass?".
- `ca-scheme.l4`: SEATS: (1) the company proposing the scheme (its board and advisers): "By when must ASIC have notice of the first court hearing? Did each scheme meeting pass? Can the court approve it? When does the scheme take effect?"; (2) a member or creditor: "Is the scheme binding on my class?".
- `ca-mis.l4`: SEATS: (1) the promoter or operator of a pooled investment: "Is this a managed investment scheme? Must it be registered, and how do we count its members?"; (2) the responsible entity of a registered scheme: "Which of our statutory duties does this conduct breach?".

## Checks

On 23 December 2026, after the split, with `l4-ide-build-122` (`l4 run` on every file; no error or warning in any; `check.sh` passed): `ca-breach-reporting-cases.l4` 29 of 29, `ca-insolvency-counterparty-cases.l4` 55 of 55, `ca-insolvency-director-cases.l4` 44 of 44, `ca-meetings-capital-cases.l4` 37 of 37, `ca-mis-cases.l4` 16 of 16, `ca-scheme-cases.l4` 20 of 20, `ca-statutory-demand-cases.l4` 24 of 24, `ca-takeovers-cases.l4` 30 of 30: **255 of 255 satisfied, 0 failed, 0 refused.** Any check recorded below was made before the split.

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `ca-insolvency-director-cases.l4` | 44 | 44 | 0 | 0 |
| `ca-insolvency-counterparty-cases.l4` | 55 | 55 | 0 | 0 |
| `ca-takeovers-cases.l4` | 30 | 30 | 0 | 0 |
| `ca-breach-reporting-cases.l4` | 29 | 29 | 0 | 0 |
| `ca-statutory-demand-cases.l4` | 24 | 24 | 0 | 0 |
| `ca-meetings-capital-cases.l4` | 37 | 37 | 0 | 0 |
| `ca-scheme-cases.l4` | 20 | 20 | 0 | 0 |
| `ca-mis-cases.l4` | 16 | 16 | 0 | 0 |

Total: 255 of 255 satisfied.

## Scope

- `ca-insolvency-director.l4`: PROVISIONS COVERED: ss 95A, 455A(1)-(2) (solvency); s 588G(1), (1A), (2) (insolvent trading, civil); s 588GA(1), (4)-(6) (safe harbour); s 588GAAB(1), (3) (restructuring safe harbour); s 588H(2)-(5) (defences); s 436A (appointing an administrator); s 439A(1), (2), (5) (convening period); ss 453B, 453C with reg 5.3B.03 of the Corporations Regulations 2001 (appointing a restructuring practitioner). Out, with reasons, in NOTES.md.
- `ca-insolvency-counterparty.l4`: PROVISIONS COVERED: ss 588FA(1)-(3), 588FB(1), 588FC, 588FE(1)-(6A) but not (2A)-(2D) or (6B), 588FF(3), 588FG(2); the stays on ipso facto rights in ss 415D(1), (2), (4)-(6), 434J(1), (2), (4), (5), (7) and 451E(1), (2), (4), (5), (7); s 553C. Out, with reasons, in NOTES.md.
- `ca-takeovers.l4`: PROVISIONS COVERED: s 606(1) (the 20% prohibition); s 611 items 7 and 9 as modelled exceptions, the other items as one input; s 9 (substantial holding, paragraph (a), at 5%; business day); ss 671B(1)(a), (c), (d), 671BA(1), (2), 671BK(1)(a) (substantial holding notices, as in force from 4 December 2026); s 624(1), (2) (offer period). Out, with reasons, in NOTES.md.
- `ca-breach-reporting.l4`: PROVISIONS COVERED: ss 912D(1), (2), (4) (reportable situation; deemed significant breach); s 912DAA(1), (3), (5), (6) (report about yourself); s 912DAB(1), (3)-(5) (report about another licensee's adviser); s 994B(1)-(4) (target market determination required); s 994G (notice of a significant dealing outside the target market). Out, with reasons, in NOTES.md.
- `ca-statutory-demand.l4`: PROVISIONS COVERED: s 9 (statutory minimum, statutory period) with reg 5.4.01AAA of the Corporations Regulations 2001; s 459C(2)(a), (3) (presumption of insolvency, failure to comply with a statutory demand); s 459E(1), (3) (who may serve; affidavit); s 459F (when the company fails to comply); s 459G(2), (3) (time to apply to set aside); s 459H(1)-(5) (dispute or offsetting claim; substantiated amount); s 459J(2) (defects); s 459R(1) (6 months to determine a winding-up application); s 459S (grounds the company cannot later raise); s 105(1), (3) (counting days; a last day that is not a business day). Out, with reasons, in NOTES.md.
- `ca-meetings-capital.l4`: PROVISIONS COVERED: s 105 (counting days; business days); s 249D(1), (5), s 249E(1), (2), s 249F(1) (meetings members ask for or call); s 249H(1)-(4), s 249HA (amount of notice; shorter notice); s 249J(4) (when notice is taken to be given, a replaceable rule); s 249N(1)(a), (b), s 249O(1) (members' resolutions); s 250MA(b) (special resolution, 75%); s 250N(1), (2) (AGM); s 256B(1), (2) (when a reduction may be made; equal or selective); s 256C(1)-(3) (approval; lodging the resolution; waiting 14 days). Out, with reasons, in NOTES.md.
- `ca-scheme.l4`: PROVISIONS COVERED: s 105(2) (counting days before an event); s 411(2)(a) (14 days' notice of the hearing to ASIC); s 411(4) (the majorities; court approval); s 411(5) (several meetings counted as one); s 411(10) (when the approval order takes effect); s 411(13)(b) (reports available 7 days before the meeting); s 411(17) (Chapter 6 purpose; ASIC no-objection statement). Out, with reasons, in NOTES.md.
- `ca-mis.l4`: PROVISIONS COVERED: s 9 managed investment scheme, paras (a), (b) and the exclusions (c)-(ma) as one input; s 601ED(1), (2), (2A), (4), (5) (when registration is required; counting members); s 601FC(1)(a)-(m), (5) (duties of the responsible entity). Out, with reasons, in NOTES.md.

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

- F9 ss 459F, 459G, 459C(2)(a) with s 105: "within 21 days after service" ends on the 21st day after, "7 days after" disposal on the 7th day, each moved by s 105(3) to the next business day; the presumption of insolvency holds while the winding-up application is made no later than the same day three months after the failure.
- F10 s 249HA "despite section 249H": a listed company cannot use s 249H(2) shorter notice; and s 249J(4)(b) electronic notice: the latest day to send is the latest day whose next business day is no later than the day notice must be given (notice of n days is given on or before the day n days before the meeting, s 105(2)).
- F11 "more than 2 months after" (s 249O(1)) is a day after the same day two months on; "within 5 months after" (s 250N(2)) and "within 18 months after" (s 250N(1)) end on the same day that many months on, month-end clamped; s 256C(3): lodge by the 14th day after the resolution (moved by s 105(3)); the reduction may be made from the 14th day after lodgment.
- F12 s 411(4)(a)(i): the 75% by value is measured against the debts of the creditors present and voting, and the majority in number must itself hold that 75% (here: those voting for hold at least 75% of the debts voted).
- Finding 1 (demands): reg 5.4.01AAA sets the statutory minimum at $4,000 and the period at 21 days; the temporary $20,000 / 6 months ended for demands served from 1 August 2021. The Regulations used are the deposited F2026C00854; a newer compilation (F2026C01364, from 4 December 2026) was not deposited or compared.
- Finding 2 (demands): s 459H(1)-(3): where a genuine dispute or offsetting claim brings the substantiated amount below the statutory minimum the court must set the demand aside; otherwise it may vary it. Exactly $4,000 is not "less than" the minimum.
- Finding 3 (meetings): s 249H(3) applies only to a public company's director removal, while (4) (auditor removal) applies to any company.
- Finding 4 (capital): s 256B(1)(b) (creditor prejudice) does not apply to a cancellation for no consideration; s 256C(3) lodging and the 14-day wait apply only to a selective reduction.
- Finding 5 (schemes): s 411(10): the approval order has no effect until an office copy is lodged with ASIC, then takes effect on lodgment or an earlier day the court specifies.
- Not modelled (demands): s 459E(2) form; s 459J(1)(b) other reasons; s 459N; s 459P standing; s 459Q; s 459S leave as a judgment. (meetings): ss 249C-249CA, 249G, 249K-249M content of notice, 249R-249X conduct, proxies and voting; s 250R; directors' meetings. (capital): ss 256D-256E consequences; buy-backs (Part 2J.1 Division 2); s 254K redemption; Chapter 2E. (schemes): s 411(1A)-(1C), (6)-(9), (11)-(16); s 412 explanatory statement content; s 413-415; ASIC RG 60 and court practice notes; first and second court hearings as a procedure.

- F13 s 601ED(4): members are counted as sole holders, plus one per joint holding, plus each trustee holding that does not look through, plus each beneficiary looked through to.
- Finding 1: registration is triggered by any one of more than 20 members, a professional promoter, or an ASIC closely-related-schemes determination; s 601ED(2) then lifts it where no issue would have needed a Product Disclosure Statement (the wholesale route).
- Finding 2: the s 601FC(1) duties are standards (honesty, care, best interests, fairness), so each is an input; the encoding lists the paragraphs a set of facts breaches.
- Not modelled: s 601EB-601EE registration procedure; s 601FB, 601FD (officers' duties), 601FE-601FH; ss 601GA, 601GB, 601HA content of the constitution and compliance plan; Chapter 2E as applied by Part 5C.7; the AFS licence; s 1317E penalties.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

