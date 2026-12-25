# Row il-46: three groups of citations around the National Health Insurance Law, 5754-1994

**Seat file added on 25 December 2026.** `il46-seat.l4` is an adapter for the insured person and the person who pays the contributions for them; the row asks no question from the seat because it records references: 6 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `il46-cases-seat.l4` repeats 19 assertions of the original cases through the seat file. Not asked (11 rules whose inputs or answer a form cannot take): `change: the Law's definition of the National Insurance Law moved from the 1968 version to the 1995 version`, `date pair: the instruction gives 14 Adar 5761 and 1 March 2001 for one day`, `date pair: the instruction replaces 13 Adar 5759 and 1 March 1999, which name one day`, `reference: reg 1 of the Special Provisions Regulations to NII chapter ג׳, the injury allowance`, `reference: reg 1(4)(ב) of the Exemption Regulations to NII chapter ו2, the disability pension`, `reference: reg 1(א) of the Reduced Rates Regulations to s 1 of the 1999 Order, the reduced amount`, `reference: s 1 of the 1999 Order to NII Schedule י״א, the quarter`, `reference: s 14(ב)(2)(א) to NII chapter ה׳, the injury allowance`, `reference: s 14(ב)(2)(ג) to NII chapter ג׳, the maternity benefits`, `reference: s 14(ו1) to NII s 341, the reduced amount determined under that section`, `reference: s 14(ז) to NII s 351(ז1), a person determined to be missing`.

Status: draft.
Target compiler: main.
No domain expert has read this against the source.
This row is not an encoding of the Law.
It records eight citations as typed values, each as two descriptions: what the citing words say they point at, and what the target is.
Four of the eight are defects, kept in an expected-red file; four are sound controls.
It also records one change of version (section 6), and a fifth defect that is not a citation, P4, with its control: a day given twice in one amending instruction (section 6).

## 1. Scope

The row covers three groups, P1 to P3, and one control group.
P1: the definition of the term for the reduced amount in reg 1(א) of the Reduced Rates Regulations, 5755-1995 (as amended in 2001) cites s 1 of the National Insurance (Reduced Rates of Insurance Contributions) Order, 5759-1999.
Only the clause that defines the term is quoted; no other part of reg 1(א) is.
P2: s 14(ו1) of the Law refers to the reduced amount determined under s 341 of the National Insurance Law.
Only those words of s 14(ו1) are quoted; no figure of the subsection is.
P3: reg 1 of the Special Provisions Regulations and reg 1(4)(ב) of the Exemption Regulations, both 5755-1995, cite chapters of the National Insurance Law by letter.
P4: Amendment 15 to the Law (SH 1798 p. 433), s 1(1), replaces a Hebrew and Gregorian date pair in s 58(א), paragraph (1) of the definition of an absence year; the Hebrew date and the Gregorian date of the new pair name different days.
Only s 1(1) of that page is quoted.
The controls are citations made by s 14 of the Law and by s 1 of the Order, whose targets are as the citing words say, and the pair that the same instruction replaces, which names one day.
The row quotes nothing else of the three regulations, nothing else of s 14 and nothing else of s 58.
A statement that a regulation was or was not amended after the instrument read is, for the three regulations, not established here: their own consolidations are not deposited.

## 2. Seat

The persons to whom the Law and the regulations are applied are an insured person and the person who pays the contributions for them.
The row asks no question from either seat, because it records references and does not state a rule.

## 3. Sources and their standing

The official instruments are Sefer HaChukim (SH, the Knesset's PDFs) and Kovetz HaTakanot (KT, from olaw.org.il, a private archive of the Reshumot issues).
Their pages are in `registers/source-bundle/`, each with a page image; the Hebrew typed from an instrument was read from its page image.
The SH pages have a text layer, and `tools/pdfcheck.py` checks every Hebrew word of an `ext:[SH ...]` line against it.
The KT pages are images only, so the Hebrew typed from a KT page is not machine-checked.
Three Hebrew Wikisource consolidations are deposited. None is official, and a reading that rests only on one is labelled CONSOLIDATION-ONLY (on its `ext:` line, in the value of the limb, and in section 7).

| consolidation | revision | sha256 |
| --- | --- | --- |
| National Health Insurance Law, 5754-1994 (page last edited 2026-09-09) | 3081417 | 3cc1bf4c098b23c4efb0e6a3e10e282874a7b42bee0986395003c47aecba52b2 |
| National Insurance Law [Consolidated Version], 5755-1995 (page last edited 2026-09-27T13:00:41Z) | 3085079 | 78bf47ee29a300d51c5c7646cf85992d7de78aa1380bd8460a4a18265f552a97 |
| National Insurance (Reduced Rates of Insurance Contributions) Order, 5759-1999 | 2925120 | f91c3b20909bdd67e3c6135554449a0f9f393e4db732470ece542c2a72f0f007 |

The retrieval URL and date of each are in `registers/source-bundle/SOURCES.json`.
The first consolidation was already in the subject; the other two are new deposits, and no existing file was changed.

| instrument | page | date | what was read from the page image |
| --- | --- | --- | --- |
| KT 5652 | 557 | 12 January 1995 (11 Shevat 5755) | reg 1(4)(ב) of the Exemption Regulations; the date of signature, 1 Shevat 5755 = 2 January 1995 |
| KT 5652 | 558 | 12 January 1995 | the clause of reg 1 of the Special Provisions Regulations that carries the chapter letter; nothing else on the page is quoted or discussed, and only a crop of those lines is deposited |
| KT 6143 | 276 | 31 December 2001 (16 Tevet 5762) | s 1: the instruction to reg 1(א) and the words it inserts |
| KT 5968 | 713 | 28 April 1999 (12 Iyar 5759) | s 1 of the Order as made; read, not typed |
| KT 6047 | 778 | 30 July 2000 (27 Tammuz 5760) | inserts one word in s 1 of the Order; read, not typed |
| SH 3177 | 606 | 17 March 2024 | the words of the new s 14(ו1) quoted in P2 |
| SH 3348 | 180 | 14 January 2025 | s 1(2) replaces a figure in s 14(ו1); read, not typed |
| SH 3384 | 396 | 27 March 2025 (27 Adar 5785) | s 19, items (2) and (3) |
| SH 3501 | 313 | 1 March 2026 | s 2 inserts a subsection for a limited period after s 14(ז1) and does not name (ו1); read, not typed |
| SH 3530 | 604 | 24 May 2026 (8 Sivan 5786) | ss 12, 13(2) and 14(א)(1) |
| SH 1607 | 22 | 7 January 1997 (28 Tevet 5757) | s 12(1), item (א) |
| SH 1798 | 433 | 19 July 2001 (28 Tammuz 5761) | s 1(1): the instruction that replaces the date pair in s 58 of the Law; nothing else on the page is quoted |

Only the pages read are deposited: each official PDF in `registers/source-bundle/` is a one-page extract named with its printed page, and the whole issue or Act is not kept in the subject.
`SOURCES.json` gives, for each extract, the URL, retrieval date, size and sha256 of the whole file as downloaded, the PDF page of the whole file that was extracted, and the extract's own size and sha256.
The rest of each deposited page is outside the scope of the row and is not quoted; for example, the instruction on the date pair in SH 1798 is at the top of its page.
The Kovetz HaTakanot PDFs have no text layer, so their pages could not be searched; one page of each is deposited: KT 5652 p. 557, KT 5968 p. 713, KT 6047 p. 778 and KT 6143 p. 276.
For KT 5652 p. 558 no PDF page is deposited: the page also carries text that is outside the scope of the row, so only a cropped image of the lines read, the opening of reg 1 of the Special Provisions Regulations, is deposited (`official/kt5652-5755-p558-special-reg1-crop300.png`).

Every Hebrew and Gregorian date pair was run through the calendar routine, which reproduced 30 Kislev 5785 = 31 December 2024 first.

## 4. Files

| file | what it holds |
| --- | --- |
| `il46-nouns.l4` | the kinds of thing a citation points at, the places a reading comes from, and the two records |
| `il46-cross-references.l4` | the eight citations, the change of version and the two date pairs as typed values, each beside the words that support it |
| `il46-tests-xrefs.l4` | 48 assertions that pass: the controls, where each limb was read, what each description says, the 1968 numbering, the change of version, the date pairs |
| `il46-tests-xrefs-red.l4` | 6 assertions that fail, about the four defective citations and the date pair (section 8) |
| `check.sh`, `fetch-main-l4.sh`, `tools/` | the self-check; the tools are copied from row il-43 and adapted only in the list of deposits |

## 5. Coverage

| part of the Law or of the regulations | status | reason |
| --- | --- | --- |
| reg 1(א), Reduced Rates Regulations, the defined-term clause | encoded (P1) | one citation |
| s 14(ו1), the words naming s 341 | encoded (P2) | one citation |
| reg 1, Special Provisions Regulations; reg 1(4)(ב), Exemption Regulations | encoded (P3) | two citations |
| s 58(א), paragraph (1) of the definition of an absence year, the date pair inserted by SH 1798 p. 433 | encoded (P4) | one date pair |
| four controls in s 14 and in s 1 of the Order, and the replaced date pair | encoded | each is a sound citation or pair beside a defect |
| every other provision of the Law and of the regulations | not encoded | the row records citations and does not encode the Law |

## 6. What the row records for each citation

Limb (a) asks whether the target is as the citing words say.
Limb (b) asks whether the citing words still read so in the latest official text of the citing provision.
A limb says whether it was read from the official instrument, from the consolidation only, from a mixture, or from the latest official instrument read with a later change not ruled out.
There is no REFUSE; a question the sources do not answer is NOTHING from a MAYBE.

| id | citing words say | target is | printed under that name | limb (a) | limb (b) | official page read |
| --- | --- | --- | --- | --- | --- | --- |
| P1 | the meaning of the term for the reduced amount | a provision that fixes a sum by the average wage of the first month of a quarter | no | official | latest read | KT 6143 p. 276; KT 5968 p. 713; KT 6047 p. 778 |
| P2 | the provision that fixes the reduced amount | a power to fix a sum by order, with the threshold defined elsewhere | no | mixed | latest read | SH 3177 p. 606; SH 3384 p. 396 |
| P3a | the injury chapter | the maternity chapter | yes | consolidation only | latest read | KT 5652 p. 558 |
| P3b | the disability chapter | no chapter by that name | no | consolidation only | latest read | KT 5652 p. 557 |
| C1 | the injury chapter | the injury chapter | yes | consolidation only | consolidation only | none |
| C2 | the maternity chapter | the maternity chapter | yes | consolidation only | consolidation only | none |
| C3 | the definition of a quarter in the schedule | the same | yes | consolidation only | latest read | KT 5968 p. 713; KT 6047 p. 778 |
| C4 | no contributions for the time a person is determined to be missing | the same | yes | official | official | SH 3530 p. 604 |

P1.
The clause says that the term means what it means in s 1 of the Order.
The Order's s 1 does not contain the term, on the page images and in the consolidation; none of the three deposited consolidations contains the term at all (search result: 0 occurrences in each).

```
-- ext:[KT 6143 p.276, read from the page image] | "סכום מופחת" – כמשמעותו בסעיף 1 לצו הביטוח הלאומי (שיעורים מופחתים של דמי ביטוח), התשנ"ט–1999
```

P2.
The words are הסכום המופחת שנקבע לפי סעיף 341 לחוק הביטוח הלאומי.
SH 3384 p. 396, s 19(2) adds to s 334(א) the definition of "מדרגת גבייה מופחתת", and s 19(3) puts that term into s 341 in place of words not quoted here.
What s 341 prints today is the consolidation only.

P3.
The two regulations say chapter ג׳ and chapter ו2.
The consolidation prints chapter ג׳ as the maternity chapter and has no chapter ו2.
The chapter letters match the 1968 numbering: the concordance table in the consolidation gives old ג׳ as new ה׳ and old ו׳2 as new ט׳.
SH 1607 p. 22, s 12(1), item (א), changed the Law's definition of the National Insurance Law from the 1968 version to the 1995 version; it was published on 7 January 1997, after the regulations (12 January 1995).
That the letters went stale for this reason is an inference, not something the texts say.

P4.
One instruction gives a day twice.
SH 1798 p. 433, s 1(1), replaces in s 58 of the Law, in subsection (א), paragraph (1) of the definition of an absence year (שנת היעדרות), a Hebrew and Gregorian date pair by another.

```
-- ext:[SH 1798 p.433, read from the page image] | (1) בסעיף קטן (א)(1), במקום "י"ג באדר התשנ"ט (1 במרס 1999)" יבוא "י"ד באדר התשס"א (1 במרס 2001)";
```

The old pair names one day: 13 Adar 5759 is 1 March 1999.
The new pair does not: 14 Adar 5761 is 9 March 2001, and 1 March 2001 is 6 Adar 5761, eight days earlier.
Both conversions were made with the calendar routine, which reproduced 30 Kislev 5785 = 31 December 2024 first.
The definition excludes, from the count of days, any period before that date (paragraph (1)), and an absence year is 12 consecutive months.
Those are the definition's own words, read from the consolidation (revision 3081417): תקופה של 12 חודשים רצופים, and תקופה שקדמה ליום י״ד באדר התשס״א.
They are CONSOLIDATION-ONLY for the present wording; the page image shows the instruction replacing the date only.
So on the definition's own words, a twelve-month period that starts on or after 9 March 2001 does not touch the 8 days in doubt (1 to 8 March 2001), and the last period that could include any of them ended on 7 March 2002.
This is arithmetic from the definition, not a reading of any later provision; no later instrument was read for s 58(א).
The header of s 58 in the consolidation lists three entries later than 5761, תשס״ג־2, תשס״ה־5 and תשס״ח־6; none of them was read.
The row does not say what the rule did to anyone; it records the pair.
It is not a live defect.

| id | Hebrew date names | Gregorian date names | same day | consolidation prints the pair | official page read |
| --- | --- | --- | --- | --- | --- |
| P4 | 9 March 2001 | 1 March 2001 | no | yes | SH 1798 p. 433 |
| C5 | 1 March 1999 | 1 March 1999 | yes | no | SH 1798 p. 433 |

## 7. Fork register

Each item gives both readings, and the Hebrew that licenses each.
The row does not choose between them.
Where a reading rests only on a consolidation, it is CONSOLIDATION-ONLY.

F1 (P1).
Reading A: the citation is read as written, so the term means what s 1 of the Order says, and s 1 does not say it.
Licensed by the clause (quoted in section 6) and by the absence of the term from the Order.
Reading B: a court reads around it, and takes the term to be the sum that s 1 fixes.
Licensed by the Order's own words, CONSOLIDATION-ONLY (the Order's consolidation, line 15): סכום השכר או ההכנסה שאינם עולים על מחצית השכר הממוצע, and by the heading of s 1, שיעור מופחת של דמי ביטוח.

F2 (P2).
Reading A: the words are read as written, so the amount is one determined under s 341, and s 341 as printed is a power to fix a sum by order; no order under s 341 was read for this row.
Reading B: a court reads s 14(ו1) together with s 341's last clause and s 334(א), and takes the amount to be the threshold.
Licensed by the consolidation of the National Insurance Law, CONSOLIDATION-ONLY: מדרגת הגבייה המופחתת in s 341, and מדרגת גבייה מופחתת in s 334(א).

F3 (P3).
Reading A: the letters are read in the 1995 consolidation, so chapter ג׳ is the maternity chapter and there is no chapter ו2, and neither citation points at what its words describe.
Licensed by the chapter headings, CONSOLIDATION-ONLY: פרק ג׳ and פרק ט׳.
Reading B: a court reads the letters in the 1968 numbering, as the concordance table shows, and each citation points at what its words describe.
Licensed by the concordance rows, CONSOLIDATION-ONLY: פרק ג׳ against פרק ה׳, and פרק ו׳2 against פרק ט׳.
Whether a rule of interpretation about replaced provisions would also give Reading B is not examined here.

F4 (P4).
Reading A: the Hebrew date is right, so the day is 9 March 2001.
Licensed by the Hebrew date י״ד באדר התשס״א, which the instruction gives and the consolidation prints.
Reading B: the Gregorian date is right, so the day is 1 March 2001.
Licensed by the Gregorian date in the same words, 1 במרס 2001, which the consolidation also prints.
The row does not choose between them.

## 8. Expected red

`il46-tests-xrefs-red.l4` holds six assertions, and all six fail.
Four state that a defective citation points at what its words say (P1, P2, P3a, P3b).
One states that the chapter named by the Exemption Regulations stands in the consolidation under that name (P3b).
One states that the Hebrew date and the Gregorian date given for one day in the instruction name the same day (P4).
The count, 6, is declared in `check.sh` (function `expected_failed`) and in `encoding.json`.
A failing assertion counts as an error, so the red file reports 6 errors, 0 satisfied, 6 failed.
No assertion was edited to make it pass.

## 9. Check numbers

Command, from this folder: `L4=~/.local/bin/l4 ./check.sh`.
Main build: 1.6.109 (main, 4c887e0, 2026-11-04).

| module | errors | satisfied | failed | refused | main columns |
| --- | --- | --- | --- | --- | --- |
| il46-cross-references.l4 | 0 | 0 | 0 | 0 | same |
| il46-nouns.l4 | 0 | 0 | 0 | 0 | same |
| il46-tests-xrefs-red.l4 | 6 | 0 | 6 | 0 | same |
| il46-tests-xrefs.l4 | 0 | 48 | 0 | 0 | same |

`tools/hebcheck-all.sh *.l4 NOTES.md` exits 0: every Hebrew run outside a quotation line occurs verbatim in the deposited consolidations.
`python3 -I tools/pdfcheck.py *.l4` checks 11 SH quotation lines against the text layers with 0 problems.
The KT lines are not machine-checked.

## 10. Open questions

Whether any later instrument changed the three regulations after the pages read; their own consolidations are not deposited.
Whether an order under s 341 was made after 2025; none was read.
Whether any of the three later amendments of s 58 listed in the consolidation changed the definition of an absence year; none was read.
The official pages for the controls C1 and C2 and for the National Insurance Law targets were not read; those limbs are the consolidations only.

## Seat

The insured person and the person who pays the contributions for them; the row asks no question from the seat because it records references (`il46-seat.l4`).
