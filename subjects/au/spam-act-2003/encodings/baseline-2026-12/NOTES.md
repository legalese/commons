# Spam Act 2003 (Cth) — baseline-2026-12

**Status: draft 0.1.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 22 December 2026 straight from the deposited text, from the seat of the business sending commercial electronic messages. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

A seat layer for the sender. The consumer-seat encoding baseline-2026-10 (consent, designated messages, unsubscribe timing) is left as it is.

## Edition

Compilation No. 10, in force from 10 March 2016 (C2016C00614), ../../registers/source-bundle/C2004A01214.txt (already in the repository), still the latest on 22 December 2026.

## Seats

- `spam-sender.l4`: SEATS: the business sending marketing emails or texts (its marketing team and counsel): "May we send this? Does it say who we are and offer a working unsubscribe? How long must the contact details and unsubscribe address keep working? What is the maximum penalty?".

## Checks

Checker: l4 1.6.99 (main build 6cc2c91 of 21 Oct 2026, from the VS Code extension legalese.l4-vscode-1.6.99). `l4 run` exits 0 even when an assertion fails, so the diagnostics are what was read. The newer main build 119 was not installed.

| Cases file | #ASSERT | Satisfied | Errors | Warnings |
|---|---|---|---|---|
| `spam-sender-cases.l4` | 16 | 16 | 0 | 0 |

Total: 16 of 16 satisfied.

## Scope

- `spam-sender.l4`: PROVISIONS COVERED: s 16(1)-(4) (unsolicited commercial electronic messages; consent; unknown Australian link; mistake); s 17(1) (sender information valid for 30 days); s 18(1), (3) (functional unsubscribe facility for 30 days; contract displacement); s 25(2)-(6) (maximum civil penalties, by prior record, body corporate or not, and provision). Consent (Schedule 2) and designated messages (Schedule 1) are inputs here; baseline-2026-10 works them out. Out, with reasons, in NOTES.md.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 ss 17(1)(d), 18(1)(e) "at least 30 days after the message is sent": through the 30th day after sending.
- Finding 1: s 17 (sender information) applies to designated messages too; only s 18 (unsubscribe) is limited to non-designated messages, and it yields to a contract with the account-holder (s 18(3)).
- Finding 2: penalty ceilings in s 25 double for s 16 (sending without consent) against the other provisions, rise fivefold with a prior record, and the per-day cap is 20 times the single ceiling.
- Not modelled: consent and designated messages (inputs; worked out in baseline-2026-10); s 16(6), (9), s 17(5), s 18(6) as separate questions; Part 3 address-harvesting; ss 24(2) penalty factors, 26-32 (injunctions, compensation), Part 6 infringement notices and enforceable undertakings; the Spam Regulations 2021 conditions.

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.
