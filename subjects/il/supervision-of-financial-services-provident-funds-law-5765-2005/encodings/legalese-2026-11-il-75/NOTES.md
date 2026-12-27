# Row il-75: Supervision of Financial Services (Provident Funds) Law, 5765-2005, a targeted record of two references

**Seat file added on 25 December 2026.** `pf75-seat.l4` is an adapter for a reader of the Law's printed text: 8 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `pf75-cases-seat.l4` repeats 20 assertions of the original cases through the seat file. Not asked (41 rules whose inputs or answer a form cannot take): `KT 10016`, `SH 2507`, `SH 2932`, `every citation of the section names a letter the section prints`, `item 13A as printed in SH 2507`, `item 13A of Part B of the First Schedule`, `item I1: item 13A cites section 24A(bet)(8), and section 24A prints an end date in subsection (he)`, `item I2: the definition cites section 34Vav(dalet), and section 34Vav prints the subsections Alef, Bet and Gimel`, `paragraph 24A(bet)(8)`, `paragraph 24B(alef)(11)`, `section 11 of SH 2507`, `section 23 of SH 2507`, `section 24A`, `section 31 of SH 2932`, `section 34Bet`, `section 34Vav`, `section 34Vav as printed in SH 2932`, `section 34Zayin`, `section 4 of SH 2932`, `subsection (gimel) of section 34Vav as printed in SH 2932`, `subsection (he) of section 24A as printed in SH 2507`, `subsection 34Vav(gimel)`, `the citation of 34Vav(dalet) in the definition`, `the citation of 34Vav(gimel) in the order`, `the commencement names the place`, `the commencement of SH 2932 as printed in its section 31`, `the commencement of section 24A and of item 13A as worded in sections 11 and 23 of SH 2507`, `the date printed in subsection (gimel) of section 34Vav`, `the date printed in the definition`, `the date printed in the order`, `the date printed under the order`, `the definition of the determining date as printed in SH 2932`, `the end date printed in 24A(he)`, `the end dates printed in the Law, as deposited here`, `the first pointer of item 13A`, `the heading of section 24A as printed in SH 2507`, `the insertion point of item 13A`, `the qualification section 31 of SH 2932 prints`, `the second pointer of item 13A`, `the section prints a subsection that ends it on a stated date`, `the section the pointer names prints no subsection that ends it on a stated date`.

Status on 2026-11-11: draft, version 0.1.0, target compiler main.
No domain expert has read this against the source.
Every claim below was checked against a deposited page image or the deposited excerpt named beside it, or against a page that was viewed and is not deposited; where it was not, it says so.
This row does not encode the Law.

## 1. What this row is

The row records two items of the Law as typed values and tests them, I1 first and then I2.
Item I1 is item 13א of Part B of the First Schedule, inserted by section 23 of the instrument printed in Sefer HaChukim (SH) 2507 (issue date 5.11.2015).
Its words cite "24א(ב)(8)" and "24ב(א)(11)".
Section 24א, inserted by section 11 of the same instrument, prints a subsection (ה) that reads "הוראות סעיף זה יעמדו בתוקפן עד ט״ו בניסן התשע״ח (31 במרס 2018)."
Section 27(ב) of the same instrument prints a commencement date, 1 April 2016, for section 24א and for the Schedule item as worded in sections 11 and 23.
Item I2 is the definition of "המועד הקובע", inserted by section 4 of the instrument printed in SH 2932 (issue date 15.11.2021).
Its words end with a pointer to "34ו(ד)".
Section 34ו, printed in the same issue on pages 56 and 57, prints the subsection labels (א), (ב) and (ג), and the section printed after it on page 57 is numbered 34ז.
Section 31 of SH 2932 prints "תחילתו של חוק זה ביום כ״ח בטבת התשפ״ב (1 בינואר 2022), אלא אם כן נקבע בו אחרת."
Beside each item the row keeps controls: tests that find what they look for where it is, so that the two failing assertions record what the pages print and are not tests that cannot succeed.
Each item is read in two limbs.
Limb (a) is what an official instrument prints at the place the citing words name: a text, a different text, or no such place.
Limb (b) is whether the citing words still read so in the latest official instrument read.
The row says what the pages print.
It states nothing about what an end date, a missing subsection letter, a commencement or an order does to the Law or to anyone, and nothing about how a court would read any of it.
Subsection letters and the letters after a section number are written in Latin letters in identifiers: Alef is the first letter, Bet the second, Gimel the third, Dalet the fourth, He the fifth, Vav the sixth, Zayin the seventh.
English titles of instruments are working translations; the Hebrew titles are on the `ext:` lines.

## 2. Seat

The seat is a reader of the Law's printed text: the individual who reads item 13א, section 24א, the definition and section 34ו as the instruments print them.
This row asks that individual no question, because it records references: there is no input to ask for and no `@export`.

## 3. Source, and how each quotation was made

The working text is the Hebrew Wikisource consolidation of the Law, revision 3027431, last edited 2026-07-27T07:30:17Z.
It is an unofficial aid, so every statement about the Law's present words that rests only on it is labelled CONSOLIDATION-ONLY.
Only an excerpt of it is deposited, `../../registers/source-bundle/provident-funds-law-5765-2005.he.wiki.excerpt.txt`: 14 whole lines of the page, with a header that gives the revision id, its timestamp, the whole page's size and sha256, and the numbers of the lines copied.
The whole page is 262267 bytes and its sha256 is 7ed2cb45d94371f68dd3b1640b12bede3ae2bc5de574b219bd20f1dcf24d99c7; the excerpt is 3408 bytes and its sha256 is 5fcaab69b2f1e2c5fffb3fc25d376b48b1ba7f4512793914d0cd774ed5965952.
The consolidation is cited here by section.
The excerpt copies whole lines, so the line of the definition and one line after subsection (ג) of section 34ו each carry an editors' bracketed note of the consolidation; no module, test or table of this row types or relies on those notes.

The official instruments are two issues of Sefer HaChukim from the Knesset's site, SH 2507 and SH 2932, and one printed issue of Kovetz HaTakanot (KT), KT 10016, as archived on olaw.org.il, an archive not run by the State, so an aid for that one issue.
They are deposited as 12 cropped images in `../../registers/source-bundle/pages/`; no PDF and no full page is deposited, and the whole files are not in the bundle.
`../../registers/source-bundle/SOURCES.json` gives the URL, retrieval time, sha256 and size of each of the 17 whole official files and of the whole consolidation page, and the sha256 and size of each of the 13 deposited files (the excerpt and the 12 crops).
All 31 entries were recomputed on 2026-11-11 with `shasum -a 256` and `stat -f %z`: the 13 deposited files agree with their entries (0 differ), and each of the 18 whole files was found, by sha256 and size, in the local copy it was listed from (0 differ).

| deposit | instrument | printed page (PDF page) | bands on it |
| --- | --- | --- | --- |
| `sh2507-p14-title.png` | SH 2507, 5.11.2015 | 14 (2) | the title of the instrument; the footer line |
| `sh2507-p17-s11-24a.png` | SH 2507 | 17 (5) | section 11 with its margin note; the heading of the inserted section 24א and the first lines of its subsection (א); the footer line |
| `sh2507-p22-s24a-he.png` | SH 2507 | 22 (10) | subsection (ה) of section 24א, two lines; the footer line |
| `sh2507-p26-s23-item13a.png` | SH 2507 | 26 (14) | section 23 with its margin note, down to the end of item 13א; the footer line |
| `sh2507-p27-s27b.png` | SH 2507 | 27 (15) | subsection (ב) of section 27, two lines; the footer line |
| `sh2932-p20-title.png` | SH 2932, 15.11.2021 | 20 (2) | the title of the instrument; the footer line |
| `sh2932-p51-s4-34b.png` | SH 2932 | 51 (33) | the clause of section 4 that names the Law; the line of paragraph (2) and the subchapter heading; the heading of section 34ב with its margin note; the footer line |
| `sh2932-p52-def.png` | SH 2932 | 52 (34) | the definition of "המועד הקובע", two lines; the footer line |
| `sh2932-p56-s34vav.png` | SH 2932 | 56 (38) | the heading of section 34ו and the first lines of its subsection (א); the footer line |
| `sh2932-p57-s34vav-rest.png` | SH 2932 | 57 (39) | the end of subsection (א), subsection (ב) with its two paragraphs, subsection (ג); a narrow strip at the right of the next line, holding only the number 34ז and its margin note; the footer line |
| `sh2932-p76-s31.png` | SH 2932 | 76 (58) | the chapter heading and section 31; the footer line |
| `kt10016-p2148-order.png` | KT 10016, 23.2.2022 | 2148 (2) | the title, the empowering words and section 1 with its margin note; the date line printed under the order; footnote 1; the footer line |

The printed page is the PDF page plus 12 for SH 2507 and plus 18 for SH 2932; printed page 2148 of KT 10016 is PDF page 2.
Each offset was checked by rendering the page, and the footer of each crop prints the printed page number, which equals the PDF page plus the offset in every case.
Every crop was cut afresh from a 300 dpi render of its PDF page, and each of the 12 was viewed with the image viewer after it was composed.
No crop holds a signature block, the name or title of a person who signed, or a file number.
The rectangles of every band are in the note of the crop's entry in `SOURCES.json`.

Quotation lines in the modules are of two kinds.
A `src:N` line is expanded mechanically from the excerpt by `tools/srcquote.py`, and `python3 -I tools/srcquote.py --check <excerpt> *.l4` exits 0.
An `ext:[tag]` line quotes the Hebrew read from the deposited image of the page its tag names (`shNNNN-pPPPP`, or `kt10016-p2148`).
Two `ext:` lines are tagged CONSOLIDATION-ONLY: the consolidation's definition, copied from its line without the editors' bracketed note, and the label and tag of its item 13א.
`python3 -I tools/hebcheck.py <excerpt> *.l4 NOTES.md` exits 0: every run of Hebrew outside a quotation line is in the excerpt or on an `ext:` line of the row.
That tool checks that a typed string equals a stretch of a quotation line; it does not check the quotation line against the page.
The 45 `ext:` lines and the 7 `src:` lines of `pf75-cross-references.l4` were compared with the images by eye.
SH 2507, SH 2932 and KT 10016 have text layers.
Of the 45 `ext:` lines, 43 name a page of one of them; every word of each of those 43 was looked for among the words of that page's text layer, accepting either direction of the layer's letters, and 41 matched on every word.
The other two are footer lines, of SH 2932 printed page 20 and of KT 10016 printed page 2148, whose footer is not in the text layer; they were compared by eye only.
The two `ext:` lines tagged CONSOLIDATION-ONLY have no page; the definition's line was compared with the excerpt's line, with the editors' note removed, and agrees.
The word-by-word comparison finds a word that a page does not carry; it does not check word order or spacing, so the images decide.

## 4. Files

| file | what it holds |
| --- | --- |
| `pf75-nouns.l4` | the instrument, the place in the Law, the printed text, the provision of an instrument, the pointer, the end date, the commencement as printed, the citation of a subsection, the section as printed, the printed date, the item, and the questions asked of them |
| `pf75-cross-references.l4` | the three instruments, the places, the printed texts, pointers, dates and commencements of both items, each beside its quotation lines, and the two items |
| `pf75-tests-controls.l4` | 17 assertions that pass: the tests finding what is there, for both items |
| `pf75-tests-readings.l4` | 82 assertions that pass: issue dates, order, pages, places, dates and their Hebrew forms as printed, commencements, subsection letters, both limbs and how each was read |
| `pf75-tests-red.l4` | 2 assertions that fail on purpose, one per item, declared in `check.sh` and `encoding.json` |

## 5. Coverage

| provision | status |
| --- | --- |
| item 13א of Part B of the First Schedule: its words, its insertion point, its two pointers | encoded as item I1 |
| section 24א: its heading as printed, its subsection (ה) and the end date it prints | encoded as the target of I1 |
| sections 11, 23 and 27(ב) of SH 2507: the insertion of section 24א and of item 13א, and the one commencement printed for both | typed as the provisions of the instrument that print them; the commencement is typed as printed |
| paragraph (8) of subsection (ב) of section 24א | printed on page 21 of SH 2507, viewed with page 20 and not deposited; the row types no word of it |
| the rest of section 24א, and section 24ב | out of scope: the row types no word of section 24ב and none of section 24א beyond its heading and its subsection (ה); the first lines of subsection (א) are on the deposited band of page 17 and are not typed |
| the definition of "המועד הקובע", its date and its pointer | encoded as item I2 |
| section 34ו: the labels (א), (ב), (ג), the words of (ג) with its date, and the section printed after it | encoded as the target of I2; the words of (א) and (ב) are on the deposited bands and the row types no word of them |
| section 31 of SH 2932: its commencement | typed as printed |
| the order printed in KT 10016: the power it names, the date it prints, the date printed under it | encoded as a control of I2, and only as a control |
| the rest of the Law | out of scope: this row records two references and does not encode the Law; its other sections set out who may manage a provident fund, what a fund must hold, what a member is owed and what the supervisor may require, and encoding them would need facts a seat would have to give, a seat layer with questions, a coverage table of its own and tests written from the whole text, none of which a record of two references has |
| the instruments listed in section 7 | read for what they carry on the four places the items read; the row types none of their words |

## 6. Answer tables

"Official" means read from a deposited page image of an official instrument; "CONSOLIDATION-ONLY" means resting on the consolidation alone.
Pages are printed pages.
In the module, "limb (a) holds" and "limb (b) holds" mean that the observation named in the item's title is what the pages read print; they say nothing about effect.

| item | the citing words say | the target says | does the target exist | limb (a) | limb (b) | page read |
| --- | --- | --- | --- | --- | --- | --- |
| I1, item 13א | two pointers, "24א(ב)(8)" and "24ב(א)(11)", in the words of item 13א as inserted by section 23 of SH 2507 | section 24א, as inserted by section 11 of the same instrument, prints a subsection (ה) that reads "הוראות סעיף זה יעמדו בתוקפן עד ט״ו בניסן התשע״ח (31 במרס 2018)." | section 24א: yes; subsection (ב) of it, with a paragraph (8): yes (printed page 21, viewed, not deposited) | official: the section the first pointer names prints a subsection with an end date, 31 March 2018 (SH 2507 p. 22); the consolidation prints the same words in (ה) (CONSOLIDATION-ONLY) | on the pages viewed: the citing words are as SH 2507 printed them, and none of the later instruments in section 7 carries an instruction on item 13א or on section 24א; the consolidation gives section 24א and item 13א one tag each, naming the year 5776 (CONSOLIDATION-ONLY) | SH 2507 pp. 14, 17, 22, 26, 27 (deposited); pp. 20, 21 (viewed) |
| I2, the definition | a pointer, "34ו(ד)", in the definition of "המועד הקובע", which also prints "(1 ביולי 2022)" | section 34ו, printed on pages 56 and 57 of SH 2932, prints the labels (א), (ב) and (ג); the section printed after it on page 57 is numbered 34ז; no label (ד) is among those printed | section 34ו: yes; subsection (ד) of it: not among the labels printed | official (SH 2932 pp. 56 and 57); the consolidation prints the same pointer in the definition (CONSOLIDATION-ONLY) | on the pages viewed: the citing words are as SH 2932 printed them, and none of the three later instruments in section 7 carries an instruction on section 34ב or section 34ו; the consolidation gives section 34ב and section 34ו one tag each, naming the year 5782 (CONSOLIDATION-ONLY) | SH 2932 pp. 20, 51, 52, 56, 57, 76 (deposited); KT 10016 p. 2148 (deposited) |

The consolidation's heading of section 34ו and its text of subsection (ג) agree with the words the page prints; that is CONSOLIDATION-ONLY and the images decide.
The tags read as follows, in English: the heading lines of section 24א and item 13א end "[amendment: 5776]", and those of section 34ב, section 34ו and section 34ז end "[amendment: 5782]" (CONSOLIDATION-ONLY).

| control | what it shows | status | read |
| --- | --- | --- | --- |
| I1: subsection (ה) | the end-date test finds the date 2018-03-31 in the words that print it, and the question the red assertion asks, put to the list holding that subsection, finds the subsection | passes | SH 2507 p. 22 |
| I1: item 13א | its words contain both pointers, as strings, and each pointer is among the words of the text that holds it | passes | SH 2507 p. 26 |
| I1: the commencement | one provision, section 27(ב), names section 24א and the Schedule item, with one date, 2016-04-01 | passes | SH 2507 p. 27 |
| I1: the two dates | the end date printed in (ה) is later than that commencement date | passes | SH 2507 pp. 22, 27 |
| I1: the issue | item 13א and subsection (ה) were printed in the same issue, SH 2507 | passes | footers of pp. 22 and 26 |
| I2: the order | the test finds the letter Gimel where it is cited: the order cites 34ו(ג), and the labels printed for section 34ו include (ג) | passes | KT 10016 p. 2148; SH 2932 p. 57 |
| I2: the issue | section 34ו is printed in the same issue as the definition | passes | SH 2932 pp. 52, 56, 57 |
| I2: subsection (ג) | its words contain "המועד הקובע" | passes | SH 2932 p. 57 |
| I2: the two dates | the date printed in the definition, 2022-07-01, is earlier than the date printed in the order, 2022-10-01 | passes | SH 2932 p. 52; KT 10016 p. 2148 |

The issue date of an instrument and its commencement are different values, and the readings module tests that they differ.
Section 27(ב) of SH 2507 prints 1 April 2016 (22 Adar II 5776) for section 24א and for the Schedule item as worded in sections 11 and 23; the issue date is 5 November 2015.
Section 31 of SH 2932 prints 1 January 2022 (28 Tevet 5782), followed by the words "אלא אם כן נקבע בו אחרת"; the issue date is 15 November 2021.
No other commencement provision for section 4 of SH 2932 is typed.
The issue date of KT 10016 is 23 February 2022; the date printed under the order is 21 February 2022; the date the order prints for the determining date is 1 October 2022.
Each Gregorian date and its Hebrew date were run through the Hebrew calendar converter after its control (30 Kislev 5785 is 2024-12-31): the footers of SH 2507 (23 Cheshvan 5776 is 5.11.2015), SH 2932 (11 Kislev 5782 is 15.11.2021) and KT 10016 (22 Adar I 5782 is 23.2.2022), subsection 24א(ה) (15 Nisan 5778 is 31.3.2018), section 27(ב) (22 Adar II 5776 is 1.4.2016), the definition (2 Tammuz 5782 is 1.7.2022), subsection 34ו(ג) (27 Adar I 5782 is 28.2.2022), section 31 (28 Tevet 5782 is 1.1.2022), the order (6 Tishri 5783 is 1.10.2022) and the date under it (20 Adar I 5782 is 21.2.2022): 10 pairs, 0 differ.

## 7. Limb (b): the later instruments

The consolidation's header box lists 35 entries; its first entry naming the year 5776 is Amendment 13 and Temporary Provision at Sefer HaChukim 5776 page 14, which is SH 2507, and its last entry is at Sefer HaChukim 5786 page 912, SH 3569, issue date 22.7.2026 (CONSOLIDATION-ONLY).
The first column of the table is a running label in date order, continuing from the number the header box gives SH 2507; it labels the rows of this table and was not read from the pages.
Every row is a view: the pages named were rendered at 100 dpi and viewed, and the instruction or instructions on the Law were read on them.
The issue date in each row is the Gregorian date the footer prints.
The header box, the completeness of its list of instruments and the tags are CONSOLIDATION-ONLY.

| label | issue, issue date | printed pages viewed (PDF pages) | what the pages carry on the Law | instruction on 24א or on item 13א of Part B? | instruction on 34ב or 34ו? |
| --- | --- | --- | --- | --- | --- |
| 14 | SH 2510, 30.11.2015 | 61 (25) | one instruction, on a section other than 24א | no | not yet printed |
| 15 | SH 2554, 7.6.2016 | 885, 886 (2, 3) | instructions on sections other than 24א, and one on the First Schedule at a place other than item 13א | no | not yet printed |
| 16 | SH 2555, 16.6.2016 | 896 (2) | one instruction, on a section other than 24א | no | not yet printed |
| 17 | SH 2582, 21.8.2016 | 1259 to 1263 (7 to 11) | instructions on sections other than 24א; none on the First Schedule | no | not yet printed |
| 18 | SH 2592, 29.12.2016 | 222, 223 (8, 9) | instructions on sections other than 24א | no | not yet printed |
| 19 | SH 2592, 29.12.2016 | 313, 314 (99, 100) | instructions on sections other than 24א | no | not yet printed |
| 20 | SH 2597, 16.1.2017 | 336 (2) | instructions on sections other than 24א; the only paragraph numbered (13א) on the page is in a section of the Law, not in the First Schedule | no | not yet printed |
| 21 | SH 2730, 8.7.2018 | 730, 731 (2, 3) | one instruction, on a section other than 24א | no | not yet printed |
| 22 | SH 2741, 25.7.2018 | 881 (5) | one instruction on a section other than 24א, and one on the First Schedule at a place other than item 13א | no | not yet printed |
| 23 | SH 2759, 28.11.2018 | 63 (7) | one instruction, on a section other than 24א | no | not yet printed |
| 24 | SH 2767, 27.12.2018 | 99, 100 (3, 4) | one instruction, inserting a section after a section other than 24א | no | not yet printed |
| 25 | SH 2835, 29.7.2020 | 321, 322 (25, 26) | one instruction on a section other than 24א, in a temporary provision | no | not yet printed |
| 26 | SH 2932, 15.11.2021 | 51, 52, 56, 57 (33, 34, 38, 39), deposited | the instrument I2 rests on: its section 4 inserts after section 34 a subchapter whose section 34ב holds the definition and whose section 34ו is printed on pages 56 and 57 | none on the pages viewed | this is the instrument whose section 34ב and section 34ו are read |
| 27 | SH 2978, 22.6.2022 | 864, 865 (2, 3) | one instruction inserting a section after a section other than 24א, and one on the First Schedule at a place other than item 13א | no | no |
| 28 | SH 3046, 6.6.2023 | 350 (172) | one instruction, on a section that is none of the four places the items read | no | no |
| 29 | SH 3569, 22.7.2026 | 912 (10) | one instruction on the First Schedule at a place other than item 13א | no | no on the page viewed; the next page was not viewed |

Besides the views, the text layer of each of the 14 further issues listed in `SOURCES.json` was searched for the tokens "24א", "13א", "34ב" and "34ו", each in both digit orders, with the layer's spaces and parentheses kept, so a token split by them is not found.
That search is a pointer and not a reading.
Every hit on a page that has the word for a provident fund was read in its context on the text layer: each was a paragraph or a subsection of another law, or a subsection of a section of this Law other than the four places.
Hits on other pages were not read.
The instruments that carry an instruction on the Law and are not the ones listed above, if there are any, are not excluded by anything read here.
The consolidation gives each of section 24א and item 13א one tag, naming the year 5776, and each of section 34ב and section 34ו one tag, naming the year 5782 (CONSOLIDATION-ONLY).
The latest instrument read that carries an instruction on the Law is SH 3569 (issue date 22.7.2026).

## 8. Fork register

This register records how the row types the words; it is not a statement of what any provision means.

- F1, which date the row types as the commencement of item 13א and section 24א.
  Taken: the date section 27(ב) prints, 1 April 2016, typed as one commencement that names both places; the Hebrew is "תחילתם של סעיף 24א ושל התוספת הראשונה לחוק העיקרי, כנוסחם בסעיפים 11 ו־23 לחוק זה, ביום כ״ב באדר ב׳ התשע״ו (1 באפריל 2016)."
  Not taken: the issue date of SH 2507, 5 November 2015, as a commencement; it is typed as the issue date.
- F2, which pointer of item 13א is the first.
  Taken: the pointer that comes first in the words, "24א(ב)(8)", typed as the place paragraph (8) of subsection (ב) of section 24א.
  Not taken: the second pointer, "24ב(א)(11)", as the subject of the red assertion; it is typed as printed and no test asks anything of section 24ב.
- F3, what "ends the section on a stated date" means in the red assertion of I1.
  Taken: a subsection of the section whose words state an end date and print the date, typed with the section it ends, the date and the Hebrew form of the date; the list holds one such subsection, (ה), because the row reads and types only that one.
  Not taken: counting any other date printed in the section as an end date.
- F4, what the `ext:` lines leave out.
  Taken: the footnote number printed beside the empowering words of the order, and the opening and closing marks that enclose an inserted text; the marks round a defined term are typed as printed.
  Not taken: copying the superscript number or the enclosing marks.
- F5, the quotation marks and the closing punctuation.
  Taken: the `ext:` lines type the marks as the page prints them, the Hebrew gershayim; the CONSOLIDATION-ONLY quotation of the definition keeps the consolidation's marks, which are a different pair, and the consolidation's line for item 13א ends with a semicolon where the page ends with a full stop.
  Not taken: making one set agree with the other; this is a typographic difference only.
- F6, how the pointer of the definition is typed.
  Taken: the pointer "34ו(ד)" as a citation that names section 34ו and the letter Dalet; the consolidation prints the same pointer (CONSOLIDATION-ONLY).
  Not taken: typing it as a place in the Law with a subsection, since no such place is among those printed.
- F7, what "section 34ו prints" means for the letters.
  Taken: the labels read from the page images: (א) on page 56, (ב) and (ג) on page 57; the row types the labels, not the words of (א) or (ב); and the section printed after (ג) on page 57 is typed as the section numbered 34ז, read from a strip that holds only its number and its margin note.
  Not taken: a letter that no page read prints.
- F8, the order.
  Taken: typed as a control only: the power it names (letter Gimel of section 34ו), the date it prints for the determining date, the date printed under it, and the issue date of its issue.
  Not taken: any statement about the order beyond what its page prints.
- F9, the Hebrew form of a date.
  Taken: the Hebrew form is typed without the word for day that the page prints before it ("יום" in the definition, "ביום" in section 27(ב) and section 31, "ליום" in the order), and the date itself is typed as the Gregorian date the page prints in brackets.
  Not taken: typing the word for day as part of the date.
- F10, the English titles.
  They are working translations; the Hebrew titles are on the `ext:` lines.

## 9. Expected red

Two assertions in `pf75-tests-red.l4` fail on purpose, and `check.sh` and `encoding.json` declare two.
I1: the section the first pointer of item 13א names, section 24א, prints no subsection that ends the section on a stated date; false, because subsection (ה), printed on page 22 of SH 2507, prints 31 March 2018.
I2: every subsection letter of section 34ו that the definition of "המועד הקובע" cites is a letter that section 34ו, as deposited here, prints; false, because the definition cites the letter Dalet and section 34ו prints the labels Alef, Bet and Gimel.
Each assertion is false against the pages deposited here; the declared count is the number of assertions in that module.

## 10. Check numbers

Run as `L4=~/.local/bin/l4 L4_MAIN=~/.cache/l4-main/109/l4 ./check.sh`; main is build 1.6.109 (4c887e0, 2026-11-04).
The first column of each side counts diagnostics of the highest severity, and a failed assertion counts as one.
Both binaries give the same four counts for every file.

| file | diagnostics | satisfied | failed | refused | declared failed | main: diagnostics, satisfied, failed, refused |
| --- | --- | --- | --- | --- | --- | --- |
| `pf75-nouns.l4` | 0 | 0 | 0 | 0 | 0 | 0, 0, 0, 0 (same) |
| `pf75-cross-references.l4` | 0 | 0 | 0 | 0 | 0 | 0, 0, 0, 0 (same) |
| `pf75-tests-controls.l4` | 0 | 17 | 0 | 0 | 0 | 0, 17, 0, 0 (same) |
| `pf75-tests-readings.l4` | 0 | 82 | 0 | 0 | 0 | 0, 82, 0, 0 (same) |
| `pf75-tests-red.l4` | 2 | 0 | 2 | 0 | 2 | 2, 0, 2, 0 (same) |
| total, 5 files | 2 | 99 | 2 | 0 | 2 | 2, 99, 2, 0 |

The two diagnostics in the last module are the two declared failed assertions.
The check does not see a different trace outcome, or any difference no assertion exercises.
Mutation control: two deliberate faults in a scratch copy (the letter Dalet added to the letters section 34Vav prints, and the list of end dates emptied) made both red assertions pass and made one assertion of the controls module fail (16 satisfied, 1 failed), so the controls can fail and the red assertions can turn.
`python3 -I tools/hebcheck.py <excerpt> *.l4 NOTES.md` exits 0, and `python3 -I tools/srcquote.py --check <excerpt> *.l4` exits 0.

## 11. What the row types and what it leaves

- The row types the words of item 13א, of subsection (ה) of section 24א, of the heading of section 24א, of the definition, of subsection (ג) of section 34ו, and of the provisions that print the dates and the commencements; it types no word of paragraph (8) of subsection (ב) of section 24א, of the other subsections of section 24א, or of subsections (א) and (ב) of section 34ו.
- The pages of SH 2507 viewed are printed pages 14, 17, 20, 21, 22, 26 and 27; those of SH 2932 are printed pages 20, 51, 52, 56, 57 and 76; that of KT 10016 is printed page 2148.
- The pages read and not deposited are printed pages 20 and 21 of SH 2507 and the pages named in section 7.
- The row reads one order, KT 10016, and types it as a control.
- The completeness of the consolidation's header box and tags is CONSOLIDATION-ONLY.
- The other pages of the three issues, among them printed pages 53 to 55 of SH 2932, and the cover pages, were not viewed.
- The row makes no statement about how either reference is applied.

## Seat

A reader of the Law's printed text (`pf75-seat.l4`).
