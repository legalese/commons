# Row il-71: Severance Pay Law, 5723-1963, a targeted record of two references

**Seat file added on 25 December 2026.** `sv71-seat.l4` is an adapter for the employee whose resignation subsection 11(ג) or 11(ה) treats as dismissal: 10 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `sv71-cases-seat.l4` repeats 27 assertions of the original cases through the seat file. Not asked (53 rules whose inputs or answer a form cannot take): `SH 1919`, `SH 1919 section 18 deletes words of subsection 11(he)`, `SH 1919 section 18 replaces the opening of subsection 11(he)`, `SH 2024`, `SH 2024 section 61 item (13)(a) on the Income Tax Ordinance`, `SH 2024 section 61 item (9) on the Income Tax Ordinance`, `SH 2024 section 67 replaces the phrase P in section 21`, `SH 2024 section 84 on the Retirement Age Law`, `SH 2190`, `SH 2190 section 1 replaces subsection 11(gimel)`, `SH 2338`, `SH 2338 section 1 inserts paragraph (4) of 11(gimel)`, `SH 2442`, `SH 2442 section 24 inserts paragraph (5) of 11(gimel)`, `SH 2459`, `SH 2459 pair (4)`, `SH 2459 replaces words in the laws of its Schedule`, `SH 2632`, `SH 2632 section 90(1) replaces paragraph (2) of 11(gimel)`, `SH 2632 section 90(2) deletes paragraph (3) of 11(gimel)`, `SH 3363`, `SH 3363 section 9 inserts subsection 11(vav)`, `SH 404`, `SH 856`, `SH 856 section 1 inserts subsection 11(he)`, `item I1: paragraph (4) of 11(gimel) points at a definition referred to in paragraph (2)`, `item I2: subsection 11(he) says the phrase P, which the 2005 law replaced in section 21 of the same Law`, `no words the general replacement names occur inside the phrase`, `paragraph (2) as printed in SH 2190`, `paragraph (2) as printed in SH 2632`, `paragraph (4) as printed in SH 2338`, `paragraph 11(gimel)(2)`, `paragraph 11(gimel)(3)`, `paragraph 11(gimel)(4)`, `section 21`, `section 21 as printed in SH 404`, `some instruction in the list names the place`, `subsection (he) as printed in SH 856`, `subsection 11(gimel)`, `subsection 11(he)`, `subsection 11(vav)`, `the commencement of SH 2024 section 67`, `the commencement of SH 2338 section 1`, `the commencement of SH 2632 section 90`, `the instructions deposited here that replace or delete words at section 21 or subsection 11(he)`, `the instructions on section 11 issued after SH 2338`, `the phrase P`, `the phrase written in the text is replaced at that place by a later instruction`, `the places where an instrument deposited here wrote the phrase P into the Law`, `the pointer in paragraph (4) to paragraph (2)`, `the pointer in paragraph (4), tried against paragraph (2) as SH 2190 printed it`, `the two pointers inside paragraph (4)`, `what paragraph (2) of section 47 subsection Alef of the Income Tax Ordinance said before SH 2024 deleted it`.

Status on 2026-11-10: draft, version 0.1.0, target compiler main.
No domain expert has read this against the source.
Every claim below was checked against a deposited page image or the deposited excerpt named beside it; where it was not, it says so.
This row does not encode the Law.

## 1. What this row is

The row records two items of the Law as typed values and tests them.
Item I1 is paragraph (4) of subsection (ג) of section 11, inserted by Amendment 27 (SH 2338, issue date 27.2.2012).
Its words refer to "the definition ילד referred to in paragraph (2)", and paragraph (2) was replaced by section 90 of the Civil Service Law (SH 2632, issue date 5.4.2017) with words that do not contain ילד.
Item I2 is subsection (ה) of section 11, inserted by Amendment 10 (SH 856, issue date 25.3.1977).
It says "כמשמעותה בסעיף 47 לפקודת מס הכנסה" for a provident fund, and section 67 of the Supervision of Financial Services (Provident Funds) Law (SH 2024, issue date 10.8.2005) replaces exactly those words in section 21 of the same Law, and no instruction on any page deposited here replaces them at subsection 11(ה).
Beside each item the row keeps controls: a test that finds the word or phrase where it is, and the place where the same instruction did its work.
Each item has two limbs: limb (a), the target is repealed, missing or says something else, read from an official instrument; limb (b), the citing words still read so in the latest official instrument read.
Subsection letters are written in Latin letters in identifiers: (ג) is Gimel, (ד) Dalet, (ה) He, (ו) Vav, (א) Alef.
The phrase "כמשמעותה בסעיף 47 לפקודת מס הכנסה" is called P in the modules and below.
English titles of instruments are working translations.

## 2. Seat

The seat is the employee whose resignation subsection 11(ג) or 11(ה) treats as dismissal, in the places where those subsections apply.
The row asks that individual no question, because it records references: there is no input to ask for and no `@export`.

## 3. Source, and how each quotation was made

The working text is the Hebrew Wikisource consolidation of the Law, revision 3008085, last edited 2026-04-26T21:00:58Z.
Only an excerpt of it is deposited, `../../registers/source-bundle/severance-pay-law-5723-1963.he.wiki.excerpt.txt`: 7 whole lines of the page, with a header that gives the revision id, its timestamp, the whole page's size and sha256, and the line numbers copied.
The whole page is 49942 bytes and its sha256 is 979ed62b50ffa43795d96d3a42a1bf8520e401cd2a43f979e5711d9e21b7e863; the sha256 of the excerpt is in `SOURCES.json` there.
The consolidation is unofficial, so every statement about the Law's present words that rests only on it is labelled CONSOLIDATION-ONLY.
The consolidation is cited here by section; the `src:N` markers in the modules carry the line number in the whole page only because the excerpt's header lists the lines.

The official instruments are nine issues of Sefer HaChukim (SH) from the Knesset's site, deposited as 19 cropped images in `../../registers/source-bundle/pages/`; no full page is deposited and the whole files are not in the bundle.
`SOURCES.json` there gives the URL, retrieval time, sha256 and size of each whole file (the sha256 and size of each of the 20 whole files and of each deposit recomputed on 2026-11-10 with `shasum -a 256` and `stat -f %z`; no mismatch).
No PDF is deposited, because every deposited page also carries text outside the items.

| deposit | instrument | printed page (PDF page) | bands on it |
| --- | --- | --- | --- |
| `sh404-p136-title.png` | SH 404, 16.8.1963, the Law as made | 136 (1) | the title; the footer line |
| `sh404-p138-s21.png` | SH 404 | 138 (3) | section 21 with its margin note; the footer line |
| `sh856-p153-s11h.png` | SH 856, 25.3.1977, Amendment 10 | 153 (1) | the title, section 1 with its margin note and subsection (ה); the footer line, which is far below on the page |
| `sh1919-p51-s18.png` | SH 1919, 18.1.2004, the Retirement Age Law | 51 (6) | section 18 with its margin note; the footer line |
| `sh2024-p889-title.png` | SH 2024, 10.8.2005, the Provident Funds Law | 889 (1) | the title; the footer line |
| `sh2024-p910-ch8-s61.png` | SH 2024 | 910 (22) | the chapter heading and the first line of section 61; the footer line |
| `sh2024-p912-s61-items9-13.png` | SH 2024 | 912 (24) | item (9); item (13) with its sub-item (א); the footer line |
| `sh2024-p913-s67.png` | SH 2024 | 913 (25) | section 67; the footer line |
| `sh2024-p916-s84-s85-s86.png` | SH 2024 | 916 (28) | sections 84 and 85 down to paragraph (4) of subsection (ג); section 86 (א) and (ב); the footer line |
| `sh2190-p88-s11g.png` | SH 2190, 16.11.2008, the Civil Service Law (Legislative Amendments) | 88 (1) | the title and section 1 down to the end of paragraph (2); the footer line |
| `sh2338-p177-s11g4.png` | SH 2338, 27.2.2012, Amendment 27 | 177 (1) | the title, section 1 and paragraph (4); the footer line |
| `sh2459-p600-s1.png` | SH 2459, 15.7.2014, the Law for the Replacement of the Term "employer" | 600 (2) | the title, section 1 and pairs (1) to (4); the footer line |
| `sh2459-p603-sched-item14.png` | SH 2459 | 603 (5) | the Schedule heading; item 14; the footer line |
| `sh2632-p632-title.png` | SH 2632, 5.4.2017, the Civil Service Law | 632 (2) | the title; the footer line |
| `sh2632-p665-s90.png` | SH 2632 | 665 (35) | the chapter heading; section 90 with its margin note; the footer line |
| `sh2632-p669-s107.png` | SH 2632 | 669 (39) | section 107 (א) and (ב) with its margin note; the footer line |
| `sh3363-p264-title.png` | SH 3363, 30.1.2025, the Families of Soldiers Who Fell in Battle (Compensation and Rehabilitation) Law (Amendment 46) | 264 (2) | the title; the footer line |
| `sh3363-p267-s9.png` | SH 3363 | 267 (5) | section 9 (margin note, instruction and the first lines of the subsection it inserts); the footer line |
| `sh3363-p268-s9-end.png` | SH 3363 | 268 (6) | the first two lines of the page; the footer line |

The printed page is the PDF page plus an offset that differs by issue: 135 for SH 404, 45 for SH 1919, 888 for SH 2024, 598 for SH 2459, 630 for SH 2632 and 262 for SH 3363 (for SH 856, SH 2190 and SH 2338 the page read is PDF page 1).
Each offset was checked by rendering the page: the footer of each crop prints the printed page number, and it equals the PDF page plus the offset in every case.
Every crop was viewed with the image viewer after it was composed, and what each band holds is in the table above.
No crop holds a footnote block.
The band of SH 2459 printed page 603 also prints a bracketed number at the left margin of item 14 and a footnote number, which the row does not read.

Quotation lines in the modules are of two kinds.
A `src:N` line is expanded by `tools/srcquote.py` from the excerpt; `python3 -I tools/srcquote.py --check <excerpt> *.l4` exits 0.
An `ext:[shNNN-pPPP]` line quotes the Hebrew read from the deposited image of issue NNN, printed page PPP.
`python3 -I tools/hebcheck.py <excerpt> *.l4 NOTES.md` exits 0: every run of Hebrew outside a quotation line is in the excerpt or on an `ext:` line of the row.
That is one change from the il-67 copy of the tool: the `ext:` lines are added to the text a run is looked up in, because a typed string that carries words printed only on an official page is not in the excerpt, and the `ext:` line above it is the quotation it was copied from.
The tool therefore checks that a typed string equals a stretch of a quotation line; it does not check the quotation line against the page.
The quotation lines were compared with the deposited crops by eye.
They were also compared by script with a second typing of the same page text: 48 of the 59 `ext:` lines occur in it.
The other 11 were compared by eye only: pairs (2) and (3) of SH 2459, which were read from the image because the text layer of that page does not find the words the image shows, and the nine footer lines, of which only the Hebrew date and the Gregorian date match the second typing (and the Hebrew dates were converted, section 6).
Three of the 48 lines are of two words or fewer (the Schedule heading and two margin notes), so their match by script is weak and they too were compared by eye.
No text layer of any page was used to check a line of this row.
Where a term is printed between quotation marks, the `ext:` line types the Hebrew gershayim; the consolidation prints a different pair of marks (fork F3).

## 4. Files

| file | what it holds |
| --- | --- |
| `sv71-nouns.l4` | the instrument, the place in the Law, the instruction, the printed text, the pointer between paragraphs, the general replacement, the commencement as read, the item, and the questions asked of them |
| `sv71-cross-references.l4` | the ten instruments, the places, the instructions and printed texts of both items, the commencements, the two items, each beside its quotation lines |
| `sv71-tests-controls.l4` | 18 assertions that pass: the word and phrase tests finding what is there, the replaced paragraph that still exists, the section where the same instruction did its work |
| `sv71-tests-readings.l4` | 91 assertions that pass: issue dates, order, what each instruction names and does, the words each printed text holds, the commencements, both limbs and how each was read |
| `sv71-tests-red.l4` | 2 assertions that fail on purpose, one per item, declared in `check.sh` and `encoding.json` |

## 5. Coverage

| provision | status |
| --- | --- |
| section 11, paragraph (4) of subsection (ג), the words citing "the definition ילד referred to in paragraph (2)" | encoded as item I1 |
| section 11, subsection (ה), the words P | encoded as item I2 |
| section 21, the words P as made and as replaced by section 67 of SH 2024 | encoded as the control of I2 |
| paragraphs (2) and (3) of subsection (ג) of section 11 | read for what the instructions do to them (replaced, deleted) and for the words printed in 2008 and 2017 for paragraph (2) |
| the instructions of SH 2442 and SH 3363 on section 11, and the general replacement of SH 2459 | typed as the instructions that came after SH 2338 (limb (b) of I1) and after SH 856 (limb (b) of I2); the words of the paragraph SH 2442 adds and of the subsection SH 3363 adds are not typed |
| the three instructions SH 2024 prints about the Income Tax Ordinance and the Retirement Age Law | typed as printed; no value says what the words they delete said |
| the rest of the Law | out of scope: this row records two references and does not encode the Law; the other sections state rules (who is an employee, how much is owed, by when, with what set-off) whose application would need facts the seat would have to give, and this row asks no question; an encoding of the Law would need its own coverage table, a seat layer with questions, and tests written from the whole text |
| the rest of section 11 and the instruments that touch it in ways the two items do not read | out of scope: section 7 lists which instruments carry an instruction on section 11 and what each does to it, and the row types nothing more of them |

## 6. Answer tables

"Official" means read from a deposited page image of Sefer HaChukim; "CO" means CONSOLIDATION-ONLY.
Pages are printed pages.

| item | the citing words say | the target says | does the target exist | limb (a) | limb (b) | page read |
| --- | --- | --- | --- | --- | --- | --- |
| I1, paragraph (4) of 11(ג) | "the definition ילד referred to in paragraph (2)": two pointers, "פסקה (4) להגדרה ״ילד״" and "האמורה בפסקה (2)" | paragraph (2) as SH 2190 printed it (16.11.2008) contains ילד; paragraph (2) as SH 2632 printed it (section 90, issue date 5.4.2017) does not, names the Civil Service Law of 2017, and the same section deletes paragraph (3) | a paragraph (2) exists after SH 2632; it does not contain ילד | holds, official (SH 2632 p. 665; paragraph (2) of 2008 on SH 2190 p. 88) | holds, on the instruments read: the citing words are as SH 2338 printed them; no instruction after it changes paragraph (4) | SH 2338 p. 177; SH 2190 p. 88; SH 2632 pp. 632, 665 and 669 |
| I2, subsection 11(ה) | "כמשמעותה בסעיף 47 לפקודת מס הכנסה" for a provident fund | section 67 of SH 2024 replaces the same words in section 21 with "כהגדרתה בחוק הפיקוח על שירותים פיננסיים (קופות גמל), התשס״ה–2005"; item (9) of its section 61 deletes paragraph (2) of section 47(א) of the Ordinance, and the page prints no words for it | the replacement of section 21: yes; a replacement at 11(ה): no instrument deposited here | holds for what the pages print, official; NOT established for what the deleted paragraph said | holds, on the instruments read: SH 1919, SH 2459 and SH 3363 carry instructions on words of (ה) or on a place beside it, and none names P | SH 856 p. 153; SH 404 p. 138; SH 2024 pp. 889, 910, 912, 913, 916; SH 1919 p. 51; SH 2459 pp. 600, 603; SH 3363 pp. 264, 267, 268 |

| control | what it shows | status | read |
| --- | --- | --- | --- |
| I1: paragraph (2) of 2008 | the word test finds ילד where it is | passes | SH 2190 p. 88 |
| I1: the words of (4) | they contain the first pointer and the second, as strings | passes | SH 2338 p. 177 |
| I1: paragraph (2) after SH 2632 | replaced, not deleted, in contrast with paragraph (3) | passes | SH 2632 p. 665 |
| I1: the two instruments | SH 2338 and SH 2632 are two different issues | passes | footers of p. 177 and p. 665 |
| I2: section 21 | written 1963 (SH 404), replaced at that place by section 67 of SH 2024 | passes | SH 404 p. 138; SH 2024 p. 913 |
| I2: the replaced string | the words section 67 replaces equal P letter for letter; P occurs in the 1977 print of (ה) and in the 1963 print of section 21 | passes | SH 2024 p. 913; SH 856 p. 153; SH 404 p. 138 |
| I2: section 84 of SH 2024 | the same replacement string is used in the Retirement Age Law | passes | SH 2024 p. 916 |

The commencement of section 90 of SH 2632 as read is 1 April 2018 (16 Nisan 5778), from section 107(א) on printed page 669, because section 90 is in a chapter that section 107(ב) does not list.
That date and the issue date 5.4.2017 are two different values and the readings module tests that they differ.
SH 2338 prints no commencement section, so its commencement is NOTHING.
The commencement of section 67 of SH 2024 as printed (section 85(א), printed page 916) is "90 days from publication", typed as the number 90; the page prints no calendar date for it.
Computed, not printed: the issue date 10.8.2005 plus 90 days is 8.11.2005, typed through a function labelled as a computation.
The Gregorian date and the Hebrew date in each footer were run through the Hebrew calendar converter after its control (30 Kislev 5785 is 2024-12-31): SH 404 26 Av 5723 is 16.8.1963, SH 856 6 Nisan 5737 is 25.3.1977, SH 1919 24 Tevet 5764 is 18.1.2004, SH 2024 5 Av 5765 is 10.8.2005, SH 2190 18 Cheshvan 5769 is 16.11.2008, SH 2338 4 Adar 5772 is 27.2.2012, SH 2459 17 Tammuz 5774 is 15.7.2014, SH 2632 9 Nisan 5777 is 5.4.2017, SH 3363 1 Shevat 5785 is 30.1.2025, and in section 107(א) 16 Nisan 5778 is 1.4.2018 and 21 Elul 5778 is 1.9.2018; 11 pairs, 0 mismatches.

## 7. Limb (b): the later instruments

The heading line of section 11 in the consolidation carries 18 tags; each names a Hebrew year and, after a dash, the ordinal of the instrument among those the consolidation's header box lists for that year.
Matching a tag to an issue is CONSOLIDATION-ONLY, and so is the completeness of the tag list: an instrument that amended section 11 and is not tagged is not excluded by anything in this row.
The tags are in the deposited excerpt.
Section 21 carries two tags, תשס״ה and תשע״ד־2.

These instruments carry an instruction on section 11: SH 845, SH 851, SH 856, SH 1516, SH 1919, SH 2062, SH 2190, SH 2338, SH 2442, SH 2632 and SH 3363.
SH 2459 is a general word replacement and names no section of the Law.
The rest of the consolidation's tags on section 11 name instruments that carry none: SH 2512, SH 3070, SH 3228, SH 3433, SH 3458 and SH 3516.

| tag | instrument, issue date, printed page | what it does to section 11 | image deposited |
| --- | --- | --- | --- |
| תשל״ז־3 | SH 845, 25.2.1977, p. 87; the Discharged Soldiers (Reinstatement in Employment) Law, Amendment 7, its section 8 | adds subsection (ג) after (ב) | no |
| תשל״ז־4 | SH 851, 11.3.1977, p. 115; Amendment 9 of the Law | adds subsection (ד) after (ג) | no |
| תשל״ז־5 | SH 856, 25.3.1977, p. 153; Amendment 10 of the Law | adds subsection (ה) after (ד) | yes |
| תשנ״ה | SH 1516, 6.4.1995, p. 178; a Severance Pay Law amendment (the page's title prints Amendment 6, the consolidation's header lists Amendment 16; recorded, not corrected) | its section 2 adds a closing sentence to subsection (ג) | no |
| תשס״ד | SH 1919, 18.1.2004, p. 51; the Retirement Age Law, its section 18 | replaces the opening of (ה) and deletes two words in it | yes |
| תשס״ו | SH 2062, 24.7.2006, p. 386; the Voluntary National Service for Boys (Legislative Amendments) Law, its section 2 | changes words of the closing sentence of (ג); no instruction on (ה) | no |
| תשס״ט־2 | SH 2190, 16.11.2008, p. 88; the Civil Service Law (Legislative Amendments), its section 1 | replaces the whole of (ג) by a new (ג) with paragraphs (1), (2) and (3) | yes |
| תשע״ב | SH 2338, 27.2.2012, p. 177; Amendment 27 of the Law | inserts paragraph (4) after paragraph (3) of (ג) | yes |
| תשע״ד | SH 2442, 19.3.2014, p. 390; the National-Civil Service Law, its section 24 | adds paragraph (5) after paragraph (4) of (ג) | no |
| תשע״ד־2 | SH 2459, 15.7.2014, pp. 600 to 603; the Law for the Replacement of the Term "employer" | a general replacement of words "in every place" in the laws of its Schedule; item 14 names the Law and excepts one word in section 32; it names no section of the Law | yes, pp. 600 and 603 |
| תשע״ו | SH 2512, 30.11.2015; the Security Service Law (Amendment 21) | no instruction on the Law | no |
| תשע״ז | SH 2632, 5.4.2017, p. 665; the Civil Service Law, its section 90 | replaces paragraph (2) of (ג) and deletes paragraph (3) | yes |
| תשפ״ג | SH 3070, 31.7.2023, p. 562; the National-Civil Service Law (Amendment 4) | no instruction on the Law | no |
| תשפ״ד | SH 3228, 27.6.2024, p. 952; the National-Civil Service Law (Amendment 6) | no instruction on the Law | no |
| תשפ״ה | SH 3363, 30.1.2025, p. 267; the Families of Soldiers Who Fell in Battle (Compensation and Rehabilitation) Law (Amendment 46), its section 9 | inserts subsection (ו) after (ה) | yes |
| תשפ״ה־2 | SH 3433, 26.6.2025, p. 690; the National-Civil Service Law (Amendment 7) | no instruction on the Law | no |
| תשפ״ו | SH 3458, 18.11.2025, p. 18; the National-Civil Service Law (Amendment 8) | no instruction on the Law | no |
| תשפ״ו־2 | SH 3516, 31.3.2026, p. 470; the National-Civil Service Law (Amendment 9) | no instruction on the Law | no |

Status of the table: the rows with a deposited image were checked against the crop; the other rows are the record of the instruments the consolidation tags and what each carries, and are not shown by any deposit of this row.
Among the instruments the consolidation tags on section 11, the latest that carries an instruction on it is SH 3363 (issue date 30.1.2025).
UNVERIFIED in this row: that none of the 84 strings that SH 2459 replaces on printed pages 600 to 602, other than pairs (1) to (4) on the deposited band, occurs in paragraph (4) as SH 2338 printed it, in paragraph (2) as printed in 2008 or 2017, or in the words of subsection (ה); no mechanical comparison exists, because the text layer of those pages does not find words the image shows.
The pairs on the deposited band are typed, and the tests show that none of them occurs inside P.

## 8. Fork register

This register records how the row types the words; it is not a statement of what any provision means.

- F1, what the second pointer of paragraph (4) is typed as naming.
  Taken: paragraph (2) of the same subsection (ג), typed as the number 2 in the field `the paragraph the pointer names`; the words are "האמורה בפסקה (2)".
  Not taken: a paragraph (2) of a definition.
  The first pointer, "פסקה (4) להגדרה ״ילד״", is typed only as a string that the words of (4) contain; no instrument deposited here prints a definition ילד, and the row types nothing about one.
- F2, which text of paragraph (2) is "as the last instrument deposited here left it".
  Taken: the words SH 2632 printed (issue date 5.4.2017), because it is the latest instrument deposited here that names paragraph (2) and no later instrument typed here names it.
  Not taken: the consolidation's paragraph (2), which is unofficial; it carries the same words, apart from the link markup (CONSOLIDATION-ONLY).
- F3, the quotation marks around the term.
  Taken: the `ext:` lines type the marks as the Hebrew gershayim, and the tests look for ילד without marks, which is also what the consolidation's marks (a different pair) surround.
  Not taken: copying the consolidation's marks onto the page quotations, or the other way round.
  This is a typographic difference only.
- F4, an issue date and a commencement.
  Taken: the date a footer prints is typed as the issue date; a commencement is typed only where a page prints one (section 107(א) of SH 2632), as a number of days where the page prints days (section 85(א) of SH 2024), and as NOTHING where the page prints none (SH 2338).
  Not taken: reading an issue date as the day of effect.
- F5, the replaced words of section 84 of SH 2024.
  Its replaced words are "כמשמעותה בסעיף 47 בפקודת מס הכנסה", which differ from P by one word (בפקודת for לפקודת).
  Taken: the control compares the replacement strings of sections 67 and 84, which are equal, and not the replaced words, which are not.
- F6, the opening that SH 1919 replaces.
  The instruction names the opening by the words it ends in, "שהגיע ל־65", and deletes the words "לעובדת או".
  Taken: the row types the words the instruction names, and tests that none of them is inside P; it types no claim about how much text the opening is.
- F7, what "replaces P at that place" means in the red assertion for I2.
  Taken: an instruction of the kind `Replace words`, naming the place where the text was written, with P among the words it names, issued after the instrument that wrote P.
  Not taken: counting a general replacement, or an instruction that replaces other words at the same place; neither names P.
  The outcome is the same under the broader count: SH 1919 and SH 2459 do not name P.
- F8, the instructions of SH 2442 and SH 3363.
  Taken: each is typed with the place it names and no words; SH 2442 is typed with the flag that no image of it is deposited.
- F9, the Income Tax Ordinance instructions of SH 2024.
  Taken: item (9) is typed as the instruction the page prints (delete paragraph (2) of section 47(א)), with the flag that the page prints no words for what it deletes, and a value `not checked` for what paragraph (2) said.
  Not taken: any value for what the deleted paragraph said.
- F10, the English titles.
  They are working translations; the Hebrew titles are on the `ext:` lines.

## 9. Expected red

Two assertions in `sv71-tests-red.l4` fail on purpose, and `check.sh` and `encoding.json` declare two.
I1: the paragraph that the pointer in (4) names, as the last instrument deposited here left it, contains the term the pointer puts in marks; false, because the words SH 2632 printed for paragraph (2) do not contain ילד.
I2: every place where an instrument deposited here wrote P into the Law is followed by an instruction deposited here that replaces P at that place; false, because section 21 is (section 67 of SH 2024) and subsection 11(ה) is not.
If a later instrument changes either, its assertion turns green and the declared count must go down with it.

## 10. Check numbers

Run as `L4=~/.local/bin/l4 L4_MAIN=~/.cache/l4-main/109/l4 ./check.sh`; main is build 1.6.109 (4c887e0, 2026-11-04).
Both binaries give the same four counts for every file.

| file | errors | satisfied | failed | refused | declared failed |
| --- | --- | --- | --- | --- | --- |
| `sv71-nouns.l4` | 0 | 0 | 0 | 0 | 0 |
| `sv71-cross-references.l4` | 0 | 0 | 0 | 0 | 0 |
| `sv71-tests-controls.l4` | 0 | 18 | 0 | 0 | 0 |
| `sv71-tests-readings.l4` | 0 | 91 | 0 | 0 | 0 |
| `sv71-tests-red.l4` | 2 | 0 | 2 | 0 | 2 |

The two errors are the two declared failed assertions.
The check does not see a different trace outcome, or any difference no assertion exercises; there are no traces here.
Mutation control: three deliberate faults in a scratch copy (the word ילד added to paragraph (2) as SH 2632 printed it, the words P given to the instruction of SH 1919 as the words it names, the word ילד removed from paragraph (2) as SH 2190 printed it) made two assertions fail in the controls module, three in the readings module, and made both red assertions pass; so these tests can fail and the red ones can turn.

## 11. What was not done, and open questions

- What paragraph (2) of section 47(א) of the Income Tax Ordinance said before SH 2024 deleted it is not printed on any page deposited here; the row types `not checked`, and limb (a) of I2 is not established for it.
- Whether any provision of SH 2024 on a page not deposited here bears on references in other laws to section 47 of the Ordinance is not established either way, and the row types no value for it.
  Whether section 85 or section 86 of SH 2024, which are on the deposited band, bears on subsection 11(ה) is not for this row.
- The Interpretation Law was not checked, and no page of the National Insurance Law was read.
- The completeness of the consolidation's tag list on section 11 is CONSOLIDATION-ONLY.
- The 84 strings of SH 2459 other than pairs (1) to (4) are not compared (section 7).
- SH 2442 is typed without a deposited image.
- The day the 2005 replacement took effect is not printed; 8.11.2005 is computed from the issue date and from the number of days the page prints.
- Open for a domain expert: whether either reference is applied in practice as written, and how; this row does not say.

## Seat

The employee whose resignation subsection 11(ג) or 11(ה) treats as dismissal (`sv71-seat.l4`).
