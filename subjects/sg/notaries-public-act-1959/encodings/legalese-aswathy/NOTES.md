# Notaries Public Act 1959 (Singapore) — encoding notes

**Seat file added on 25 December 2026.** `npa-seat.l4` is an adapter for the advocate and solicitor who is or wants to be a notary public: 7 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `npa-cases-seat.l4` repeats 28 assertions of the original cases through the seat file. Not asked (8 rules whose inputs or answer a form cannot take): `a notary public: , by the appointments , on`, `s 1 — short title`, `s 7 is contravened by , by the appointments , on , having , within powers:`, `s 7 — maximum fine`, `s 7 — the court`, `the appointment has effect on`, `the s 3(1) decision on for months, the Council consulted:`, `the s 4 answer for`.

Read this first. `BRIEF.md` is the specification; `../source/PROVENANCE.md` says where the text came from.

## Seat

**The advocate and solicitor who is or wants to be a notary public.** The rules decide whether they qualify and when their appointment must or may be revoked. The author recorded no seat; this one was worked out from the rules on 23 December 2026.

## 1. What is encoded

**The whole Act, ss 1–8**, as printed by SSO, current version as at 05 Oct 2026 (2020 Revised Edition).
The Act was last amended by Act 20 of 2007, in force 1 June 2007, and s 7 carries its marker "[20/2007]". Earlier texts were not supplied, so **every rule that is about a day refuses for a day before 1 June 2007** rather than let today's text answer for it.

Not in the source, so not encoded: the powers and functions "ordinarily exercised by notaries public in England" (s 4(1)), and the Notaries Public Rules made under s 8 (which prescribe further powers under s 4(3)(c), and fees). Where an answer turns on them the encoding refuses, naming why.

## 2. Coverage table

| s | heading | disposition |
| --- | --- | --- |
| long title, 1 | | inert |
| 2 | Interpretation | encoded: "notary public" (fork F3); "Senate" is an office, not a rule |
| 3 | Appointment of notaries public | encoded: (1)–(4) the appointment decision with each refusal reason; (5) temporary appointment; (6) and (1) when an appointment has effect; (7) Gazette publication is an input |
| 4 | Privileges of notaries public | encoded: (2) and (3)(a)–(b); (1) and (3)(c) refuse (not in the source) |
| 5 | Misconduct of notaries public | encoded (a mandatory revocation) |
| 6 | Revocation on request | encoded (a power) |
| 7 | Penalty for unauthorised exercise | encoded: the offence, the $10,000 ceiling, the court |
| 8 | Rules | encoded: (1) who makes them; (2) when they come into force |

## 3. Fork register

| id | provision | the question | reading taken | why |
| --- | --- | --- | --- | --- |
| F1 | s 3(5) "a period exceeding one month" | how is a month counted? | a calendar month: leaving 1 March and returning 1 April is one month, not more | The Act does not say, and a calendar month is the ordinary meaning. |
| F2 | s 3(1), (6) "a period not exceeding 12 months" | when does a 12-month appointment end? | the day before the same date 12 months on (1 Jan 2026 → 31 Dec 2026); an appointment stated for longer is read as running for 12 months | The period is of months, reckoned by the calendar. A longer stated period is beyond the power, and the encoding does not let it run on. |
| F3 | s 2 "notary public" | s 2 excludes only a person whose appointment "has been revoked under section 5". Does a revocation under s 6 (on request) end the status? | yes | s 6 "revoke[s] the appointment" in the same words; a revoked appointment that still made someone a notary would make s 6 do nothing. |

Smaller readings:
- **s 3(5)** does not repeat the 7-year requirement of s 3(2): a temporary appointee must be practising, nothing more. But **s 3(3)** ("any appointment under this section") does apply: the Council must be consulted for a temporary appointment too. That limb was missing from the first version and was added after the independent test pass found it.
- **The s 3(1) decision takes no date**, so the 1 June 2007 gate does not reach it. It states what the current text requires.
- **Gazette publication (s 3(7))** is recorded on an appointment and read by no rule, because the Act attaches no consequence to its absence.
- **s 4(2)** gives way to s 4(3) ("Except for the purposes of … subsection (3)"). So an affidavit proving due execution may be sworn before a notary even when it is for use in Singapore.
- **s 7**: the two ways of acting "otherwise than in accordance with the provisions of this Act" encoded are not being a notary public that day, and acting beyond s 4. Other departures from the Act, such as breaching the s 8 rules, are folded into the `within the s 4 powers` input.

## 4. Tests

`npa-tests.l4`, 51 assertions: s 3(2) at 6 and 7 years; each s 3 refusal reason; the 12-month limit; the temporary appointment at exactly one month and just over, and without the Council's consultation; when an appointment has effect, including revocation under s 5 and s 6 and lapse on the absent notary's return or death; s 2; each limb of s 4, including (2) giving way to (3) and the refusal where English practice decides; each limb of s 5; s 6; the s 7 offence in four situations and the 2007 date gate; and s 8.
`tests-independent.l4` (59 assertions) and `INDEPENDENT-TEST-REPORT.md` are the independent pass. A separate session wrote its expectations from the source before reading the encoding (`independent-expectations.md`). All 59 passed, and its notes found one gap, the s 3(3) consultation for temporary appointments, which was then fixed.

## 5. Checks

See `encoding.json` → `checks`.

## Returned to Commons 2026-10-21

This encoding was moved to `legalese/solutions` (Litigate.4/sg) on 19 October 2026, when Commons kept only baseline encodings, and was brought back on 21 October 2026, beside the baseline encoding of the same Act. Its folder is now its own row under `encodings/`.

What was changed so that the stable l4 accepts it:

- **REFUSE rewritten as NOTHING** (npa-act.l4). The date gate ("no source is encoded for a date before 1 June 2007 …") is now a plain test, `the law is encoded for`, and the four rules about a day, `the Senate may temporarily appoint`, `the appointment … has effect on`, `a notary public:` and `s 7 is contravened by`, give a MAYBE BOOLEAN: NOTHING for a day before 1 June 2007, JUST the answer otherwise. (`a notary public:` now gives NOTHING for such a day even when no appointment names the person; before, it refused only when one did.)
- **s 4**: `Oath power` (npa-types.l4) gained an answer, `not covered: this turns on the powers of notaries public in England (s 4(1)) or on rules under s 4(3)(c) and s 8, which this encoding does not have`, returned where `the s 4 answer for` refused; the test helper `permitted` gives FALSE for it.
- **#ASSERT REFUSED** (4 in npa-tests.l4, 4 in tests-independent.l4) became `#ASSERT (…) EQUALS NOTHING` or `EQUALS` the new s 4 answer; the other assertions on the four rules compare with `JUST TRUE` / `JUST FALSE`.
- **YMD**: a one-line shim was added to npa-types.l4. **NOT**: the s 7 rule's NOT was parenthesised.
- Nothing else was changed. BRIEF.md and the scope in encoding.json still say REFUSE: read it as the NOTHING above.

Checks, with the stable l4 of VS Code extension legalese.l4-vscode 1.6.98 (JL4_LIBRARY_PATH unset), `l4 run` on every .l4:

| file | assertions written | satisfied | errors |
|---|---|---|---|
| npa-tests.l4 | 51 | 51 | 0 |
| tests-independent.l4 | 59 | 59 | 0 |

Total: 110 of 110 assertions satisfied, 0 DiagnosticSeverity_Error. Every other module (npa-types.l4, npa-act.l4) gives 0 errors.
