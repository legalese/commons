# Encoding brief: the time limits of the permit procedure for a plant needing a BImSchG permit (9. BImSchV and BImSchG), in L4

This is the brief the encoder worked to, written before any L4, from the template of the `encoding-a-subject` skill.
Where the first reading of the sources corrected it, NOTES.md says so.

## The subject

**Neunte Verordnung zur Durchführung des Bundes-Immissionsschutzgesetzes (Verordnung über das Genehmigungsverfahren - 9. BImSchV)**, made 18 February 1977 (BGBl. I S. 274), re-published 29 May 1992 (BGBl. I S. 1001), and the **Bundes-Immissionsschutzgesetz (BImSchG)** sections it applies.
The 9. BImSchV is made under § 10(10) BImSchG, so the Act is a source too.
It runs the permit procedure for a plant that needs a BImSchG permit; the worked case is a wind turbine.

| text | source | where |
| --- | --- | --- |
| 9. BImSchV: the front matter and 21 section files (§§ 2, 2b, 3, 4e, 6 to 15 without §§ 10a and 11a, 16 and 17 together, 18 to 20, 21a, 24, 25) | gesetze-im-internet.de reading version, read 2026-11-29 | `registers/source-bundle/bimschv9-*.txt` |
| BImSchG §§ 8a, 10, 10a, 12, 16, 16b, 19 | same | `registers/source-bundle/bimschg-*.txt` |
| BGB §§ 187 to 193 (counting of periods) | same | `registers/source-bundle/bgb-*.txt` |
| VwVfG § 31 (applies those BGB rules to administrative periods) | same, an addition to the slice's list | `registers/source-bundle/vwvfg-31.txt` |

All four are the site's reading versions, so none is authoritative; the gazette is.
Two Hinweis lines say that amendments of 13 October 2026 and 19 November 2026 are in the printed text but not yet processed documentarily; the encoding applies the text as printed.

## Scope, pinned

In: every time limit of the permit procedure, and every duty or consequence that attaches to one, in 9. BImSchV §§ 7, 9(2), 11, 12, 14(2), 18(5), 20 and BImSchG §§ 10, 10a(4) and (6), 16(3), 19, with the counting rules of BGB §§ 187 to 190 and 193 as VwVfG § 31 applies them.
The coverage table of NOTES.md governs where it differs from this list: reading the sources in full added BImSchG §§ 8a(1) sentence 2, 12(2a), 16(2), 16b(7) and (8) and 9. BImSchV §§ 21a, 24 and 25, and the review round of 2026-11-29 added the 48 months of § 16b(2) and the working days of § 16b(5).
Out, each with its reason in the coverage table of NOTES.md: the technical permit requirements (§§ 5, 6 BImSchG), emission limits, the content of the documents, appeals and courts, fees.

## Seat

The applicant, the person or company applying for the permit.
Officials get no seat.
A second seat is added only where cheap: a member of the public who wishes to object.

## Deliverables

1. `.l4` modules: one of nouns (`bis-nouns.l4`), one of period arithmetic (`bis-periods.l4`), law modules split along the statute's structure, a seat for the applicant with `@export` and `@desc` on every question, a seat for an objector, a tests module whose expected values were derived by hand from the text before the law modules existed, and one cases module per seat.
2. `NOTES.md`: scope and seat, the coverage table, the fork register, an answer table, the `check.sh` output of both runs, open questions for a German-law expert, and the section "WHAT THE TIMELINE SHOWS THAT A TREE CANNOT".
3. `registers/fork-register.json`, validated.
4. `check.sh`, `fetch-main-l4.sh`, `srcrefs.py`, `encoding.json`, `SOURCE-LICENSE.md`.

## Rules that matter

- Target compiler: `main`, build 98 or later; `check.sh` is run with the encoder's `l4` and with `L4_MAIN_BUILD=98`.
- Dates are `Date day month year`; there is no `YMD`; every `NOT` is bracketed; one `#ASSERT` per line.
- Where the text does not answer, the function returns `NOTHING` in a `MAYBE`, and the tests assert it. There is no `REFUSE`.
- A period in months or weeks is counted by the BGB rules, which the encoding writes out in `bis-periods.l4` with the BGB text quoted; holidays are an input, because they differ by Land.
- Expected values come from the text and from hand calculation; a failing assertion is a finding and no expected value is edited to match the output.
- Every reading the text leaves open is a line in the fork register with the readings, the one taken and the text for each.
