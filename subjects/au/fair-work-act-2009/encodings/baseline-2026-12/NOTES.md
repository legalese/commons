# Fair Work Act 2009 (Cth) — baseline-2026-12

**Status: draft 0.2.0. Not reviewed by a lawyer. Not for public use as advice.**

## Method

BASELINE. Written by Claude (Opus 5.5) on 22 December 2026 straight from the deposited text, from the seat of the employer: the buyer or incoming contractor, the seller, and an employer facing a stoppage. Expected values in the cases were written by hand from the text before the files were run. No pipeline, no independent test pass, no human gate. The design defaults ruled on 18 October 2026 apply: seat of the person the law is applied to, fixed defaults, no REFUSE. Matters the text leaves to judgment or to other instruments are inputs, named as such in each question's `@desc`.

**Split on 23 December 2026** by Claude (Opus 5.6) into a law module and a seat file for each seat. Before, the employers' questions were written straight into the law, and the employee had none.

- The law module now uses the Act's own words, with the lines of the Act quoted beside each rule. It has no `@export`.
- The five questions that were there keep their names, inputs and possible answers. Their 24 cases pass unchanged, and 309 combinations of inputs, among them every combination of the choices, give the same answers as before. One `@desc` is reworded (finding 4).
- The date three months on comes from `add months` in `daydate`, no longer from a calculation written out here.
- New: the employee's seat file, s 122(4) and s 312(2)(b).

The employee-seat encodings baseline-2026-10, baseline-2026-11 and naive-2026-10 are left as they are.

## Edition

Compilation No. 73, in force from 7 July 2026 (C2026C00355), ../../registers/source-bundle/C2009A00028.txt (already in the repository), still the latest on 22 December 2026.

## Seats

1. **The employee**, `fwa-transfer-standdown-seat.l4`: "Does my agreement or award come with me? Do I lose my redundancy pay? Can I be stood down without pay?"
2. **The new employer** (the buyer or incoming contractor), `fwa-transfer-standdown-seat-new-employer.l4`: "Is this a transfer of business? Do the old employer's agreement and award come with the employees?"
3. **The old employer** (the seller; s 122 calls it "the first employer"), `fwa-transfer-standdown-seat-old-employer.l4`: "Do I owe redundancy pay to employees the buyer takes on, or who refuse the buyer's offer?"
4. **An employer facing a stoppage**, `fwa-transfer-standdown-seat-employer.l4`: "May I stand employees down without pay?"

## Checks

`check.sh`, with l4 1.7.121 (main, dff75dc, 2026-12-22):

| Cases file | what it tests | satisfied | failed | refused |
|---|---|---|---|---|
| `fwa-transfer-standdown-cases.l4` | the law module: each alternative on its own | 56 | 0 | 0 |
| `fwa-transfer-standdown-cases-seat.l4` | the employee's questions, and the same facts from the employers' seats | 36 | 0 | 0 |
| `fwa-employer-transfer-standdown-cases.l4` | the employers' questions, as before the split | 24 | 0 | 0 |

Total: 116 of 116 satisfied, no errors or warnings.

## Scope

- `fwa-transfer-standdown.l4`: s 311(1)-(6) (transfer of business; connection by assets, outsourcing, insourcing, associated entity); ss 312, 313(1) (transferable instruments follow the transferring employees, subject to an FWC order under s 318); s 22(5), (8) with s 122(1)-(4) (service carried over; redundancy pay); ss 524, 525 (stand down). What is out is listed below.

## Forks, findings and what is not modelled

Forks (F) are readings of words that could be read more than one way; the encoding follows the one named. Findings are points about the text a reader should know.

- F1 s 311(1)(b) "within 3 months after the termination": on or before the same day three months on, month-end clamped, and after the day of termination.
- Finding 1: only an approved enterprise agreement, a workplace determination or a named employer award transfers (s 312); an industry or occupational modern award does not travel under Part 2-8.
- Finding 2: a seller does not owe redundancy pay where service carries over (associated entities, or a non-associated buyer that recognises service), nor where the employee refuses a comparable offer that recognises service; the FWC may still order some in the second case (s 122(4)).
- Finding 3: s 524(2) takes the stand down out of s 524 where an enterprise agreement or contract provides for it; the instrument then governs.
- Finding 4: under s 122(1) the employee's service counts with the buyer unless the buyer "decides not to recognise" it. The seller's question asked whether the buyer "recognised" the service, so a seller whose buyer had said nothing would answer no and be told, wrongly, that redundancy pay is owed. The law module now has the Act's words, and the question's `@desc` says to answer yes unless the buyer has decided against it. For a refused offer it stays the other way round: s 122(3)(a)(ii) asks for an offer that recognises the service.
- Finding 5: a modern enterprise award that covers a class of employers also transfers, unless it is for enterprises under one franchise (s 312(2)(b)). The new employer's question has no choice for it, because its choices are kept as they were; the employee's question has.
- Taken as facts: whether each connection in s 311(3) to (6) is there, with its arrangement, its assets and its associated entities.
- Not modelled: s 22(7) transfer of employment test (an input); ss 313(2), 314-320 (non-transferring employees, FWC orders); s 22(6) double counting; ss 119-121, 123 (redundancy pay amounts and exclusions); s 526 disputes; Part 6-3A (state public sector transfers); modern awards (waiting on hand-saved FWC files).

## Before reliance

- A lawyer to read each fork and finding against the text, and the cases against the outcomes they expect.
- Check the edition is still current, and look for amendments since.
- Fill in the inputs the encoding leaves open (named in each `@desc`) from the facts and the other instruments.
- An independent test pass by someone who did not write the encoding.

