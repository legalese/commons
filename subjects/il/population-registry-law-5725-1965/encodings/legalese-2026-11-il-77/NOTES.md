# Row il-77: Population Registry Law, 5725-1965, a targeted record of two references

**Seat file added on 25 December 2026.** `pr77-seat.l4` is an adapter for a reader who relies on a registry copy or certificate (item I1): 6 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `pr77-cases-seat.l4` repeats 27 assertions of the original cases through the seat file. Not asked (60 rules whose inputs or answer a form cannot take): `KT 10534`, `SH 1030`, `SH 1766`, `SH 2029`, `SH 2029 section 8 inserts paragraph (11 alef)`, `SH 2042`, `SH 2042 section 1 marks and adds after in section 6`, `SH 2173`, `SH 2173 section 1(1) prints a definition in place of the one named`, `SH 2173 section 2 marks subsection 3(dalet) void`, `SH 2173 section 5 inserts a chapter whose first section is 28 alef`, `SH 2333`, `SH 2333 section 2 inserts paragraph (11 bet)`, `SH 2980`, `SH 2980 section 10(2) inserts paragraph (11 gimel)`, `every label from a to b is a label the printed list has there`, `item I1: section 3 points at (9) to (13) of section 2, and three paragraphs were inserted between those labels`, `item I2: section 6(gimel)(2) points at subsection 3(dalet) of the Genetic Information Law, and SH 2173 prints the word for void against that subsection`, `label (10)`, `label (11 alef)`, `label (11 bet)`, `label (11 gimel)`, `label (11)`, `label (12)`, `label (13)`, `label (9)`, `paragraph (2) of subsection 6(gimel) as printed in SH 2042`, `paragraph (2) of subsection 6(gimel) of the Law`, `section 1 of the Interpretation Law as printed in SH 1030`, `section 2 of the Genetic Information Law, the definition of the term`, `section 2(alef) of the Law`, `section 25 of the Interpretation Law as printed in SH 1030`, `section 28 alef as printed in SH 2173`, `section 28(alef) of the Genetic Information Law`, `section 3 as printed in 1965`, `section 6 of the Law`, `subsection 3(dalet) as printed in SH 1766`, `subsection 3(dalet) of the Genetic Information Law`, `the 1965 issue`, `the commencement of SH 2029 section 9`, `the commencement of SH 2042 section 3`, `the commencement of SH 2173 section 8`, `the commencement of SH 2333 section 4`, `the commencement of SH 2980 section 19(1)`, `the commencement of paragraph (11 gimel)`, `the definition of the term as printed in SH 1766`, `the first label comes before the second in the list`, `the instructions deposited here on the Law`, `the instructions deposited here that touch section 3 of the Genetic Information Law`, `the instructions on section 2(alef) in the order of their issue dates`, `the instructions whose commencement is established`, `the labels after one insertion`, `the labels after the instructions whose commencement is established`, `the labels from a to b`, `the labels the 1965 page prints from (9) to (13)`, `the opening line of section 2(alef) as printed in 1965`, `the order of KT 10534`, `the place is in the text as the instructions in the list left it`, `the pointers in paragraph 6(gimel)(2)`, `the range pointer in section 3`.

Status on 2026-11-10: draft, version 0.1.0, target compiler main.
No domain expert has read this against the source.
Every claim below was checked against a deposited page image or the deposited excerpt named beside it; where it was not, it says so.
This row does not encode the Law.

## 1. What this row is

The row records two items of the Law as typed values and tests them.
Item I1 is section 3 (its margin note is "המרשם ראיה לכאורה"), whose words point at the particulars listed in paragraphs (1) to (4) and (9) to (13) of section 2.
The row types the second group, written "(9) עד (13)", as a range with two end labels, as the Law was enacted (the issue of 1.8.1965, printed page 270).
Three later instructions insert paragraphs of subsection 2(א) between those labels: SH 2029 (issue date 6.9.2005) inserts (11א), SH 2333 (issue date 23.1.2012) inserts (11ב), and SH 2980 (issue date 27.6.2022) inserts (11ג).
The red assertion for I1 is about (11א) and (11ב).
The instruction that inserts (11ג) is typed with its commencement as not established from a page, and it is left out of the assertion.
Item I2 is paragraph (2) of subsection (ג) of section 6, written by SH 2042 (issue date 26.12.2005).
Its words name "סעיף 3(ד)" of the Genetic Information Law, 5761-2000, and use the term "בדיקה גנטית להורות".
SH 2173 (issue date 30.7.2008) prints the word "בטל" against subsection (ד) of section 3 of that law, and prints in its section 1(1) a definition of "בדיקה גנטית לקשרי משפחה" in place of the definition of the term "בדיקה גנטית להורות".
Beside each item the row keeps controls: a test that finds the range, the label, the pointer or the subsection where it is, and the places where the instructions did their work.
Each item has two limbs: limb (a), the target is repealed, missing or says something else, read from an official instrument; limb (b), the citing words still read so in the latest official instrument read.
Subsection letters and the letters of paragraph labels are written in Latin letters in identifiers: (א) is Alef, (ב) Bet, (ג) Gimel, (ד) Dalet.
The Law is "the Law" in the modules and below; English titles of instruments are working translations.
The commencements are typed as the pages print them, a calendar date where a page prints one and a period where it prints a period; no calendar date is computed from any period.

## 2. Seat

The seat is a reader who relies on a registry copy or certificate (item I1), and the person who gives the notice under section 6 (item I2; the heading of section 6 in the consolidation is "הודעה על לידה בישראל", CONSOLIDATION-ONLY).
The row asks that individual no question, because it records references: there is no input to ask for and no `@export`.

## 3. Source, and how each quotation was made

The working text is the Hebrew Wikisource consolidation of the Law, revision 2966278, last edited 2025-12-04T08:30:37Z.
Only an excerpt of it is deposited, `../../registers/source-bundle/population-registry-law-5725-1965.he.wiki.excerpt.txt`: 14 whole lines of the page, with a header that gives the revision id, its timestamp, the whole page's size and sha256, and the line numbers copied.
The whole page is 65123 bytes and its sha256 is fed124c011d1fbbba2746e06591b36c7fe230759cdb3c6cd53b6afe5409038ca; the sha256 of the excerpt is in `SOURCES.json` there.
The consolidation is unofficial, so every statement about the Law's present words that rests only on it is labelled CONSOLIDATION-ONLY, and the row cites it by section.
The `src:N` markers in the modules carry the line number in the whole page only because the excerpt's header lists the lines.

The official instruments are eight issues of Sefer HaChukim (SH) from the Knesset's site and one issue of Kovetz HaTakanot (KT), deposited as 17 cropped images in `../../registers/source-bundle/pages/`; no full page is deposited and the whole files are not in the bundle.
`SOURCES.json` there gives the URL, retrieval time, sha256 and size of each whole file (11 files; the sha256 and size of each whole file and of each deposit recomputed on 2026-11-10 with `shasum -a 256` and `stat -f %z`; 30 entries, 0 mismatches).
No PDF is deposited, because every page read also carries text outside the items: a signature block, footnotes, other sections, or another law.
The issue of 1.8.1965 is cited by its date and printed page: issue number 466 on the best reading of the footer; the last digit is not certain in the scan.
KT 10534 is from olaw.org.il, an archive of the printed issue that is not an official site; it is the address the consolidation's header box prints for the order (CONSOLIDATION-ONLY as to the address), and the row does not rest on it for the red assertion.

| deposit | instrument | printed page (PDF page) | bands on it |
| --- | --- | --- | --- |
| `sh1965-p270-title-s2-s3.png` | the Law as enacted, 1.8.1965 | 270 (1) | the title; section 2 with its margin note down to the end of its opening line (a white rectangle covers the line of paragraph (1), which the row does not read); paragraphs (9) to (13); section 3 with its margin note; the footer line |
| `sh2029-p998-title-s8-s9.png` | SH 2029, 6.9.2005, the Address Update Law | 998 (2) | the title; section 8 with its margin note, the instruction and paragraph (11א); section 9 with its margin note; the footer line |
| `sh2333-p142-title-s2.png` | SH 2333, 23.1.2012, the Additional Mailing Address for a Minor (Legislative Amendments) Law | 142 (1) | the title; section 2 with its margin note, the instruction and paragraph (11ב); the footer line |
| `sh2333-p143-s4.png` | SH 2333 | 143 (2) | section 4 with its margin note; the footer line |
| `sh2980-p870-title.png` | SH 2980, 27.6.2022, the 2022 digital-communication law | 870 (2) | the two title lines; the footer line |
| `sh2980-p881-s10.png` | SH 2980 | 881 (13) | the opening of section 10 with its margin note, down to the line of its paragraph (1); the footer line |
| `sh2980-p882-s10-2.png` | SH 2980 | 882 (14) | paragraph (2) of section 10 and the line with (11ג); the footer line |
| `sh2980-p889-s19-1.png` | SH 2980 | 889 (21) | section 19 with its margin note, down to the end of paragraph (1); the footer line |
| `kt10534-p962-order.png` | KT 10534, 26.1.2023, an order under section 19(1) of the 2022 law | 962 (2) | the title, the opening words, section 1 with its margin note and the date line; the footer line |
| `sh2042-p106-title-s1-g2.png` | SH 2042, 26.12.2005, Population Registry Law (Amendment 9) | 106 (1) | the title with the instruction line of section 1 and its margin note; paragraph (2) of subsection (ג); the footer line |
| `sh2042-p107-s3.png` | SH 2042 | 107 (2) | section 3 with its margin note; the footer line |
| `sh2173-p736-title-s1-s2-s28a.png` | SH 2173, 30.7.2008, the Genetic Information Law (Amendment 3) | 736 (1) | the title; section 1 through paragraph (1) with the definition it prints; section 2; the opening of section 5 with its chapter heading and section 28א; the footer line |
| `sh2173-p742-s8.png` | SH 2173 | 742 (7) | section 8 with its margin note; the footer line |
| `sh1766-p62-title-def.png` | SH 1766, 25.12.2000, the Genetic Information Law as enacted | 62 (1) | the title; the one line of the definition; the footer line |
| `sh1766-p63-s3.png` | SH 1766 | 63 (2) | section 3, subsections (א) to (ד), with its margin note; the footer line |
| `sh1030-p302-s1.png` | SH 1030, 15.6.1981, the Interpretation Law | 302 (1) | the title, the chapter heading and section 1 with its margin note; the footer line |
| `sh1030-p305-s25.png` | SH 1030 | 305 (4) | section 25 with its margin note; the footer line |

The printed page is the PDF page plus an offset that differs by issue: 269 for the 1965 issue, 996 for SH 2029, 141 for SH 2333, 868 for SH 2980, 960 for KT 10534, 105 for SH 2042, 735 for SH 2173, 61 for SH 1766 and 301 for SH 1030.
Each offset was checked by rendering the page: the footer of each crop prints the printed page number, and it equals the PDF page plus the offset in every case.
Every crop was cut from a 300 dpi render of the PDF page, at the white space between lines, and viewed with the image viewer after it was composed; what each band holds is in the table above.
No crop holds a footnote block, a signature block, a file-reference line, or the download stamp that SH 2980 carries at the top of each PDF page.

Quotation lines in the modules are of two kinds.
A `src:N` line is expanded by `tools/srcquote.py` from the excerpt; `python3 -I tools/srcquote.py --check <excerpt> *.l4` exits 0.
An `ext:[tag]` line quotes the Hebrew read from a deposited image; the tag names the instrument and the printed page, for example `sh2042-p106`.
`python3 -I tools/hebcheck.py <excerpt> *.l4 NOTES.md` exits 0: every run of Hebrew outside a quotation line is in the excerpt or on an `ext:` line of the row.
The tool therefore checks that a typed string equals a stretch of a quotation line; it does not check the quotation line against the page.
The quotation lines were compared with the deposited crops by eye.
They were also compared by script in two ways.
First, 78 `ext:` lines were looked up word by word (words of two letters or more) in the text layer of the PDF page they quote; for 67 lines every word was found.
The other 11 lines were compared by eye only: nine footer lines, whose words the text layers either lack or read differently, the word "מרשם" in the title of the 1965 page, whose text layer is OCR of an old printed page, and the word "לאותו" in section 4 of SH 2333, which that text layer splits.
The text layers of the 1965 issue, SH 1766 and SH 1030 are OCR of old printed pages; the image decided wherever the two differed, and the comparison covers only the words that layer has.
Digits, paragraph labels and punctuation were compared by eye only.
Second, 64 of the 78 `ext:` lines occur verbatim in a second, independent typing of the same page text; that comparison shows that two typings agree and is not a comparison with the page.
Of the other 14 lines, 11 are the footer lines above, and three differ in form from the second typing and were compared by eye: the line of subsection (ד) of section 3 in SH 1766, the opening line of section 1 in SH 2173, and section 1 of SH 1030, which is typed with the space before the semicolon that the page prints.

## 4. Files

| file | what it holds |
| --- | --- |
| `pr77-nouns.l4` | the instrument, the place in a law, the paragraph label, the instruction, the printed text, the printed period, the commencement as read, the two kinds of pointer, the order that fixes a limit, the item, and the questions asked of them (the order of labels after insertions, the place as the instructions left it) |
| `pr77-cross-references.l4` | the nine instruments, the places, the labels, the instructions, printed texts and commencements of both items, and the two items, each beside its quotation lines |
| `pr77-tests-controls.l4` | 31 assertions that pass: the range, the label order, the pointer words, the subsection where it is, and the instruments in their order |
| `pr77-tests-readings.l4` | 105 assertions that pass: issue dates, series and issue numbers, what each instruction names and does, the commencements as printed, both limbs and how each was read |
| `pr77-tests-red.l4` | 2 assertions that fail on purpose, one per item, declared in `check.sh` and `encoding.json` |

## 5. Coverage

| provision | status |
| --- | --- |
| section 3 of the Law, the words "(9) עד (13)" | encoded as item I1 |
| section 2(א) of the Law, the labels (9) to (13) as the 1965 page prints them, and the labels (11א), (11ב) and (11ג) as the three instructions print them | encoded as the target of item I1 |
| section 2(א) of the Law, paragraphs (1) to (8) and subsections after (א) | out of scope: the 1965 page prints paragraphs (1) to (8) above the deposited band and subsection (ב) below it, and the row types no label, word or provision of them; the red assertion and the controls use only the labels from (9) to (13) |
| section 6 of the Law, paragraph (2) of subsection (ג) | encoded as item I2 |
| section 3 of the Genetic Information Law as enacted (subsection (ד)) and the definition of the term in its section 2 | encoded as the target of item I2 |
| the instructions of SH 2173 on that law: sections 1(1) and 2, and the first section of the chapter that section 5 inserts (28א) | typed as printed; the words of 28א are typed and the row does not rest on them |
| sections 1 and 25 of the Interpretation Law | typed as the page prints them; no value derives a rule from them |
| the instructions and commencements of SH 2029, SH 2333, SH 2042, SH 2173 and SH 2980 on the places above, and the order KT 10534 | typed as printed |
| the rest of the Law | out of scope: this row records two references and does not encode the Law; the Law's other sections are not read for it, and an encoding of them would need its own coverage table, a seat layer with questions, and tests written from the whole text; this row asks no question |
| the instruments the consolidation tags on sections 2, 3 and 6 beyond those typed | logged in section 7 as read; the row types no value for what they print |

## 6. Answer tables

"Official" means read from a deposited page image of Sefer HaChukim or Kovetz HaTakanot; "CO" means CONSOLIDATION-ONLY.
Pages are printed pages.

| item | the citing words say | the target says | does the target exist | limb (a) | limb (b) | page read |
| --- | --- | --- | --- | --- | --- | --- |
| I1, section 3 | "(1) עד (4) ו־(9) עד (13) לסעיף 2": a range from the label (9) to the label (13) of section 2 | the 1965 page prints the labels (9), (10), (11), (12), (13) from (9) to (13); the instruction of SH 2029 (issue date 6.9.2005) inserts (11א) after (11) and prints the commencement 1.2.2006; the instruction of SH 2333 (issue date 23.1.2012) inserts (11ב) after (11א) and prints a commencement of "ארבעה חודשים וחצי מיום פרסומו"; the instruction of SH 2980 (issue date 27.6.2022) inserts (11ג) after (11ב) and its commencement is not established from a page | both end labels exist; between them lie (11א) and (11ב) in the order the instructions print, and (11ג) by its instruction | holds, official (SH 2029 p. 998, SH 2333 pp. 142 and 143; the instruction of SH 2980 p. 882) | holds, on the instruments read: the citing words are as the 1965 page printed them, and no instrument read carries an instruction naming section 3; CO as to completeness | the 1965 page p. 270; SH 2029 p. 998; SH 2333 pp. 142, 143; SH 2980 pp. 870, 881, 882, 889; KT 10534 p. 962 |
| I2, section 6(ג)(2) | "סעיף 3(ד) לחוק מידע גנטי, התשס״א–2000" and the term "בדיקה גנטית להורות" | SH 1766 (issue date 25.12.2000) prints subsection (ד) of section 3 and the definition of the term; SH 2173 (issue date 30.7.2008) prints "בטל" against subsection (ד) of section 3, and in its section 1(1) prints a definition in place of the definition of the term | subsection (ד): printed in 2000; the instruction of SH 2173 prints "בטל" against it | holds, official (SH 2173 p. 736; the target as written on SH 1766 pp. 62 and 63) | holds, on the instruments read: the citing words are those of SH 2042, and no later instrument read carries an instruction naming section 6; CO as to completeness | SH 2042 pp. 106, 107; SH 1766 pp. 62, 63; SH 2173 pp. 736, 742; SH 1030 pp. 302, 305 |

| control | what it shows | status | read |
| --- | --- | --- | --- |
| I1: the labels from (9) to (13) in 1965 | the 1965 page prints exactly (9), (10), (11), (12), (13) there, and the test of the red assertion is true of that list | passes | the 1965 page p. 270 |
| I1: the order of the labels | (11) comes before (11א) before (11ב) before (12), as the instructions name them | passes | SH 2029 p. 998; SH 2333 p. 142 |
| I1: the two issues | the issue that wrote section 3 and the issue that inserted (11א) are two different issues, the second later | passes | footers of pp. 270 and 998 |
| I1: the words of section 3 | they contain "(9) עד (13)", and the range pointer's words are among them | passes | the 1965 page p. 270 |
| I1: the insertion test | it puts (11א) where the instruction says and leaves the list as it was for an instruction that inserts nothing | passes | SH 2029 p. 998; SH 2042 p. 106 |
| I1: the established-commencement test | it keeps an instruction whose commencement is printed and leaves out (11ג), whose commencement is not established from a page | passes | SH 2029 p. 998; SH 2980 pp. 882, 889 |
| I2: subsection (ד) in 2000 | the place test finds the subsection in the text of SH 1766 when no instruction is in the way, and when the instruction is one of another kind at another place | passes | SH 1766 p. 63; SH 2173 p. 736 |
| I2: the pointers | the citing words of SH 2042 contain "סעיף 3(ד)", the full pointer and the term | passes | SH 2042 p. 106 |
| I2: the order in time | SH 1766 (25.12.2000) is earlier than SH 2042 (26.12.2005), which is earlier than SH 2173 (30.7.2008) | passes | footers |
| I2: the term | the term is in the definition of SH 1766, and SH 2173 section 1(1) names it as the definition it replaces | passes | SH 1766 p. 62; SH 2173 p. 736 |

The commencements are typed as the pages print them.
SH 2029 section 9 prints a calendar date, 1.2.2006, which is not the issue date 6.9.2005; the readings module tests that they differ.
SH 2333 section 4 prints "ארבעה חודשים וחצי מיום פרסומו", typed as the period 4.5 months, and section 2 of that law is not among the provisions that section 4 excepts.
SH 2042 section 3 prints "30 ימים מיום פרסומו", typed as the period 30 days.
SH 2173 section 8 prints "ארבעה חודשים מיום פרסומו", typed as the period 4 months.
SH 2980 section 19(1) prints "שבעה חודשים מיום פרסומו" or an earlier notice in Reshumot, and an extension by order of at most six months, typed as printed; the page does not say which paragraph of section 19 governs section 10, and the row makes no claim about that.
KT 10534 prints a later limit, 27.6.2023, or an earlier notice; it is typed as a limit and not as a commencement date, and it names no section of the Law.
No calendar date is computed from any period: to do so the row would have to choose how months and days are counted.
The commencement of paragraph (11ג) is typed as not established from a page, with no date and no period; the pages read print a period, an earlier notice and an extendable day, and none of them prints that the day has arrived.
The Gregorian date and the Hebrew date in each footer, and the Hebrew dates in the body of SH 2029 section 9 and of KT 10534, were run through the Hebrew calendar converter after its control (30 Kislev 5785 is 2024-12-31): 3 Av 5725 is 1.8.1965, 2 Elul 5765 is 6.9.2005, 3 Shvat 5766 is 1.2.2006, 28 Tevet 5772 is 23.1.2012, 28 Sivan 5782 is 27.6.2022, 4 Shvat 5783 is 26.1.2023, 3 Shvat 5783 is 25.1.2023, 8 Tammuz 5783 is 27.6.2023, 25 Kislev 5766 is 26.12.2005, 27 Tammuz 5768 is 30.7.2008, 28 Kislev 5761 is 25.12.2000, 13 Sivan 5741 is 15.6.1981; the footers of the two issues read only for the log, 7 Nisan 5770 and 3 Nisan 5776, are 22.3.2010 and 11.4.2016; 14 pairs, 0 mismatches.
The pairs were read from the `ext:` lines by script (20 lines: 17 footer lines and three dates in bodies), and the negative control, 27 Kislev 5761 against 25.12.2000, fails: the converter gives 24.12.2000.

## 7. The instruments read, and what each prints on the Law

The consolidation's heading line of section 2 carries five tags, the heading of section 3 none, and the heading of section 6 one; they are in the deposited excerpt.
A tag names the Hebrew year and, after a dash, the ordinal of the instrument among those the consolidation's header box lists for that year; no ordinal means the first.
Matching a tag to an issue is CONSOLIDATION-ONLY, and so is the completeness of the tag lists: an instrument that touched section 2, 3 or 6 and is not tagged is not excluded by anything this row reads.
Each instrument below was fetched from the address that the consolidation's header box prints for it (CONSOLIDATION-ONLY as to the address); the instruction on the Law was read from the page image for every instrument that has a deposit.

| tag | instrument, issue date, printed page | what the page prints on the Law | image deposited |
| --- | --- | --- | --- |
| תשס״ה (section 2) | SH 2029, 6.9.2005, p. 998; the Address Update Law, 5765-2005; its section 8 | after paragraph (11) of subsection 2(א) insert (11א); its section 9 prints the commencement "ג׳ בשבט התשס״ו (1 בפברואר 2006)" | yes |
| תש״ע־2 (section 2) | SH 2235, 22.3.2010, p. 434; its section 16 | three instructions on the Law: one inserts a subsection after subsection (א) of section 2 and its words name one paragraph of subsection (א), none from (9) to (13); the other two name sections other than section 3 and section 6 | no (the page was viewed at 130 dpi) |
| תשע״ב (section 2) | SH 2333, 23.1.2012, pp. 142 and 143; the Additional Mailing Address for a Minor (Legislative Amendments) Law, 5772-2012; its section 2 | after paragraph (11א) of subsection 2(א) insert (11ב); its section 4 prints the commencement "ארבעה חודשים וחצי מיום פרסומו" | yes |
| תשפ״ב (section 2) | SH 2980, 27.6.2022, pp. 870, 881, 882, 889; its section 10(2) | after paragraph (11ב) of subsection 2(א) insert (11ג); section 10 has seven paragraphs, and the other six name sections other than section 3 and section 6 (read from the deposited bands of pp. 881 and 882 and from the text layer of PDF pages 14 and 15) | yes |
| ק״ת תשפ״ג (section 2) | KT 10534, 26.1.2023, p. 962; an order under section 19(1) of the 2022 law | defers the "יום התחילה לעניין יחיד" of section 19(1) to 27.6.2023 or an earlier notice; it names no section of the Law | yes (from the archive, not an official site) |
| תשס״ו (section 6) | SH 2042, 26.12.2005, pp. 106 and 107; the Population Registry Law (Amendment 9), 5766-2005; its section 1 | amends section 6: the existing text is marked (א) and subsection (ג) is added, with paragraph (2) as typed; its section 3 prints the commencement "30 ימים מיום פרסומו" | yes |

Two instruments of the header box that carry no tag on section 2, 3 or 6 were also read, to see whether they name section 3 or section 6.
SH 2550, 11.4.2016, p. 832: one instruction on the Law, naming a section other than section 2, section 3 and section 6; the same issue's section 50, on pp. 832 and 833, carries instructions on the Genetic Information Law, and no paragraph of it names section 3 of that law or the term "בדיקה גנטית להורות" (viewed at 130 dpi; no image deposited).
The consolidation of the Genetic Information Law is not pinned in this row; used as a pointer only, it tags section 3 of that law with one instrument, SH 2173 (CONSOLIDATION-ONLY).
The text layers of the whole files of SH 2029, SH 2333 and SH 2042 were searched for the name of the Law: the instructions found are the ones typed (SH 2029 section 8, SH 2333 section 2, SH 2042 section 1).
No page of any instrument read carries an instruction on the Law that names section 3.
The only instrument the consolidation tags on section 6 is SH 2042; none of the later instruments read (SH 2029, SH 2333, SH 2980, SH 2550, SH 2235) carries an instruction naming section 6.

## 8. Fork register

This register records how the row types the words; it is not a statement of what any provision means.

- F1, which labels of subsection 2(א) are typed.
  Taken: the labels (9) to (13) as the deposited band prints them, and the three inserted labels as the instructions print them.
  Not taken: typing the labels (1) to (8), which the 1965 page prints above the band and the row does not deposit.
- F2, the instruction that inserts (11ג).
  Taken: typed as an instruction with the commencement "not established from a page", no date and no period, and left out of the order the red assertion tests.
  Not taken: typing (11ג) as in force, reading the period of section 19(1) as the commencement of section 10, or computing a day.
  Hebrew: "יום התחילה לעניין יחיד".
- F3, the commencement of (11ב), and the other periods.
  Taken: typed as the period the page prints (4.5 months for SH 2333, 30 days for SH 2042, 4 months for SH 2173), with no calendar date.
  Not taken: computing a calendar date from the issue date, because the row would have to choose how months and days are counted.
  Hebrew: "ארבעה חודשים וחצי מיום פרסומו", "30 ימים מיום פרסומו", "ארבעה חודשים מיום פרסומו".
- F4, what "between the labels" means in the red assertion for I1.
  Taken: the labels that lie from (9) to (13), both ends included, in the order in which the instructions put the inserted labels, among the instructions whose commencement is established from a page; the assertion says each of them is a label the 1965 page printed there.
  Not taken: counting (11ג).
  The outcome for the labels (11א) and (11ב) is the same under either count.
- F5, the word the page prints for subsection 3(ד).
  Taken: the instruction is typed with a kind called `Marked as void`, which is a working translation of the one word "בטל" and not a claim about legal effect; the word is typed as printed.
  Not taken: naming the kind with a verb that states an effect.
- F6, the definition SH 2173 section 1(1) prints.
  Taken: typed as the instruction prints it: the term it names ("בדיקה גנטית להורות") and the definition it puts ("בדיקה גנטית לקשרי משפחה" and its words).
  Not taken: comparing the two definitions, or typing any claim about the effect on the citing words.
- F7, the typography of the old print.
  The 1965 print appears to set a small space between the numeral and the bracket in the last line of paragraph (13); it is typed "1(א)", as the consolidation has it.
  SH 1030 section 1 is typed with the space before the semicolon that the page prints.
  The Hebrew quotation marks around a term are typed as the Hebrew gershayim on the `ext:` lines.
- F8, the 1965 crop.
  A white rectangle covers the line of paragraph (1) in the section 2 band, because the second line of the margin note stands beside it; the margin note is whole and no other line is altered.
- F9, the instruments of SH 2235 and SH 2550.
  Taken: logged in section 7 by issue number, date, printed page and what each instruction names, with no value typed.
- F10, the English titles.
  They are working translations; the Hebrew titles are on the `ext:` lines.

The Interpretation Law's section 1 and section 25 and the words of section 28א of the Genetic Information Law are typed as the pages print them; the row does not say whether any of these provisions bears on the citing words.

## 9. Expected red

Two assertions in `pr77-tests-red.l4` fail on purpose, and `check.sh` and `encoding.json` declare two.
I1: every label that lies from (9) to (13) of subsection 2(א), after the instructions deposited here whose commencement is established from a page, is a label the 1965 page printed there; false, because (11א) and (11ב) lie between them, inserted by SH 2029 and SH 2333.
I2: subsection (ד) of section 3 of the Genetic Information Law, the subsection the citing words name, is in the text of that law as the last instrument deposited here that touches its section 3 (SH 2173) left it; false, because SH 2173 section 2 prints "בטל" against it.
If a later instrument changes either, its assertion turns green and the declared count must go down with it.

## 10. Check numbers

Run as `L4=~/.local/bin/l4 L4_MAIN=~/.cache/l4-main/109/l4 ./check.sh`; main is build 1.6.109 (4c887e0, 2026-11-04).
Both binaries give the same four counts for every file.

| file | diagnostics | satisfied | failed | refused | declared failed |
| --- | --- | --- | --- | --- | --- |
| `pr77-nouns.l4` | 0 | 0 | 0 | 0 | 0 |
| `pr77-cross-references.l4` | 0 | 0 | 0 | 0 | 0 |
| `pr77-tests-controls.l4` | 0 | 31 | 0 | 0 | 0 |
| `pr77-tests-readings.l4` | 0 | 105 | 0 | 0 | 0 |
| `pr77-tests-red.l4` | 2 | 0 | 2 | 0 | 2 |

A failed assertion is also counted as a diagnostic, so the two diagnostics of the red module are its two failed assertions.
The check does not see a different trace outcome, or any difference no assertion exercises; there are no traces here.
Mutation control: three deliberate faults, each in a temporary copy.
First, (11א) said to come after (12): four assertions failed in the controls module and two in the readings module, and both red assertions still failed.
Second, the commencement of (11ג) given as read from an official page image: one assertion failed in the controls module and six in the readings module, and both red assertions still failed.
Third, the commencements of (11א) and (11ב) typed as not established from a page and the instruction of SH 2173 section 2 left out of the list: both red assertions passed.
So these tests can fail and the red ones can turn.

## 11. What the row types, and what it leaves

- The row types the labels (9) to (13) and the instructions that insert paragraphs of subsection 2(א); it types no paragraph of section 2 outside that range other than the words of the three inserted paragraphs.
- The commencement of (11ג) is typed as not established from a page; the row types the period of section 19(1) and the limit of KT 10534 as printed.
- The row types the instruments SH 2235 and SH 2550 in the log only.
- The completeness of the consolidation's tag lists on sections 2, 3 and 6 is CONSOLIDATION-ONLY.
- The row types no value for the words of the Law outside the two items.
- Open for a domain expert: whether either reference is applied in practice as written, and how; this row does not say.

## Seat

A reader who relies on a registry copy or certificate (item I1) (`pr77-seat.l4`).
