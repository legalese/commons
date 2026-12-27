# Row il-79: Arbitration Law, 5728-1968, a targeted record of two references

**Seat file added on 25 December 2026.** `ab79-seat.l4` is an adapter for a party to a proceeding in which the court or a registrar makes a decision under the Law, who wants to appeal it: 8 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `ab79-cases-seat.l4` repeats 27 assertions of the original cases through the seat file. Not asked (55 rules whose inputs or answer a form cannot take): `Dinei Medinat Yisrael, New Version 19`, `SH 1110 section 3`, `SH 2169 section 3`, `SH 2169 section 4`, `SH 2253 section 6, the heading line`, `SH 2760 section 1`, `SH 2760 section 2`, `SH 2760 section 3`, `SH 400 section 5, the heading line`, `Sefer HaChukim 1030`, `Sefer HaChukim 1110`, `Sefer HaChukim 1123`, `Sefer HaChukim 2169`, `Sefer HaChukim 2253`, `Sefer HaChukim 233`, `Sefer HaChukim 2760`, `Sefer HaChukim 400`, `Sefer HaChukim 535`, `footnote 2 of the page, as SH 535 prints it`, `footnote 3 of the page, as SH 535 prints it`, `item I1: section 38 of the Law cites section 19(b) of the Courts Law and section 8(b) and (d) of the Registrars Ordinance`, `item I2: SH 2760 prints three sections and none names section 38`, `section 1 of the Interpretation Law as SH 1030 prints it`, `section 12 of the Registrars Ordinance [New Version] as NV 19 prints it`, `section 19 of the Courts Law as SH 233 prints it`, `section 25 of the Interpretation Law as SH 1030 prints it`, `section 38 of the Law as SH 535 prints it`, `section 41 of the Courts Law [Consolidated Version] as SH 1123 prints it`, `section 52 of the Courts Law [Consolidated Version] as SH 1123 prints it`, `section 8 as SH 400 section 5 prints it`, `section 96 of the Courts Law [Consolidated Version] as SH 1123 prints it`, `some instruction in the list names the section of the law`, `the Arbitration Law as SH 2760 section 1 names it`, `the Courts Law [Consolidated Version] as SH 2760 section 2 names it`, `the citation of the Courts Law in section 38`, `the citation of the Registrars Ordinance in section 38`, `the comparison table of NV 19 printed page 439`, `the comparison table of SH 1123 under the sub-heading for the 1957 Law`, `the comparison table of SH 1123 under the sub-heading for the 1971 new version`, `the definition line of the consolidation (CONSOLIDATION-ONLY)`, `the definition of the court as SH 2760 section 1 prints it`, `the definition of the court in section 1 as SH 535 prints it`, `the instructions SH 2760 prints`, `the lettered subsection of the section has the words in it`, `the letters of the lettered subsections of the section`, `the new number of the first table is a previous number of the second`, `the new number the table prints beside the previous number`, `the number appears under the column`, `the section prints a lettered subsection`, `the sentence of the asterisk note of NV 19 that names the Ordinance`, `the table types a row with the previous number and the new number`, `the tags the consolidation prints on the heading line of section 1 (CONSOLIDATION-ONLY)`, `the tags the consolidation prints on the heading line of section 38 (CONSOLIDATION-ONLY)`, `the text line of section 38 in the consolidation (CONSOLIDATION-ONLY)`, `the title of the Law as the first page of SH 535 prints it`.

Status on 2026-11-11: draft, version 0.1.0, target compiler main.
No domain expert has read this against the source.
Every claim below was checked against a deposited page image or the deposited excerpt named beside it; where it was not, it says so.
This row does not encode the Law.
The English title "Arbitration Law, 5728-1968" is a working translation; it is not an enacted title.
The Hebrew title is the one the first page of Sefer HaChukim (SH) 535 prints, and the later amending instruments spell the year with the letter ה.

## 1. What this row is

The row records two items of the Law (the Arbitration Law, 5728-1968, "the Law") as typed values and tests them.
Each item has two limbs.
Limb (a): the target is repealed, missing or says something else, read from an official instrument.
Limb (b): the citing words still read so in the latest official instrument read.

I1: section 38 of the Law, as SH 535 prints it on printed page 189 (issue dated 9.8.1968), cites "section 19(b)" of the Courts Law, 5717-1957, and "section 8(b) and (d)" of the Registrars Ordinance, 1936, by name and number.
The row types the citing words, the two footnotes of the page, and what later official pages print beside those two numbers:
the 1957 print of section 19 (SH 233, issue dated 1.8.1957, printed page 151) with its subsections (a) and (b);
the section 8 that SH 400 (issue dated 18.7.1963, printed page 123) prints in its section 5, with its subsections (a) to (d);
the Courts Law [Consolidated Version], 5744-1984 (SH 1123, issue dated 31.8.1984): section 41 with the bracketed reference printed beside it, section 96 with the bracketed reference printed beside it, and the comparison table of printed page 218;
the Registrars Ordinance [New Version], 5731-1971 (Dinei Medinat Yisrael, New Version 19, whose footer prints no issue date): section 12 and the comparison table of printed page 439;
and the instruction of section 3 of SH 1110 (issue dated 8.3.1984) on four sections of the Courts Law, 5717-1957.
Three tests that fail on purpose ask where a number sits in a printed table.

I2: SH 2760 (issue dated 28.11.2018) prints, in its section 1, a definition to come in place of the definition of "the court" in section 1 of the Law; it prints three sections, and none names section 38.
The row types the 1968 definition, the three sections of SH 2760, section 38, and the appeal provisions the Courts Law [Consolidated Version] prints for a court of each kind: section 41(b) and section 52(b), with the instructions SH 2169 (issue dated 27.7.2008) and SH 2253 (issue dated 27.7.2010) print on sections 41 and 52.
One test that fails on purpose asks whether an instruction of SH 2760 names section 38.

The row says what the pages print.
It types each table as the rows the deposited bands print, each row as the number printed under the heading for the previous section and the number printed under the heading for the new section, and it says nothing about what a table means.
It types the marks "[ב/19]", "[ר/12]" and "[ב/29]" as printed, and says nothing about what their letters stand for.
It quotes "בטלים" from SH 1110 section 3 for the four sections that section names, and the note of the New Version, "נוסח חדש זה בא במקום פקודת הרשמים, 1936", for the Ordinance; it says nothing of that kind in its own voice.
Every date it types from a footer is an issue date, and no page deposited prints a day of effect.
It types sections 1 and 25 of the Interpretation Law, 5741-1981, as SH 1030 prints them (issue dated 15.6.1981); the row does not say whether any of these provisions bears on the citing words.
It does not say how section 38 reads or should read, which appeal lies from a decision of a magistrates' court under the Law, or what a court would do.

Quotations from the pages and from the consolidation, as the modules carry them (the lines are in the format of the modules' quotation lines, which `tools/hebcheck.py` skips):

```text
-- ext:[sh535-p189] | 38. החלטה של בית המשפט לפי חוק זה ניתנת לערעור ברשות לפי סעיף 19(ב) לחוק בתי המשפט, תשי״ז–1957; החלטה של רשם לפי חוק זה ניתנת לערעור לפי סעיף 8(ב) ו־(ד) לפקודת הרשמים, 1936.
-- ext:[sh233-p151] | (ב) החלטה אחרת של בית משפט מחוזי בענין אזרחי, ופסק דין של בית משפט מחוזי בערעור, ניתנים לערעור לפני בית המשפט העליון, אם נתקבלה רשות לכך בגוף ההחלטה או פסק הדין או מאת נשיא בית המשפט העליון או שופט אחר של בית המשפט העליון שנשיאו קבע לכך, או מאת בית המשפט העליון.
-- ext:[sh1123-p205] | [ב/19]
-- ext:[sh1123-p214] | [ר/12]
-- ext:[sh1110-p82] | 3. בחוק בתי המשפט, התשי״ז–1957, סעיפים 1, 6, 7 ו־33 — בטלים.
-- ext:[nv19-p436] | נוסח חדש זה בא במקום פקודת הרשמים, 1936: ע״ר 1936, תוס׳ 1 מס׳ 623, עמ׳ 233; ע״ר 1943, תוס׳ 1 מס׳ 1301, עמ׳ 28; ע״ר 1946, תוס׳ 1 מס׳ 1536, עמ׳ 226; ס״ח תשט״ז, עמ׳ 195, תשי״ז, עמ׳ 23; ס״ח 233, תשי״ז, עמ׳ 155; ס״ח 400, תשכ״ג, עמ׳ 122.
-- ext:[sh2760-p68] | 1. בחוק הבוררות, התשכ״ח–1968, בסעיף 1, במקום ההגדרה ״בית המשפט״ יבוא: ״״בית המשפט״ – בית המשפט המוסמך לדון, לפי כל דין, בעניין שהוסכם למסרו לבוררות.״
-- ext:[sh2760-p68] | 3. חוק זה יחול על תובענה שנפתחה ביום פרסומו ואילך.
-- src:228 | החלטה של בית המשפט לפי חוק זה ניתנת לערעור ברשות לפי סעיף 19(ב) לחוק בתי המשפט, תשי״ז–1957; החלטה של רשם לפי חוק זה ניתנת לערעור לפי סעיף 8(ב) ו־(ד) לפקודת הרשמים, 1936.
```

## 2. Seat

The seat is a party to a proceeding in which the court makes a decision under the Law, or in which a registrar does, who wants to appeal it.
The row asks that person no question, because it records references: there is no input to ask for and no `@export`.

## 3. Source, and how each quotation was made

The working text is the Hebrew Wikisource consolidation of the Law, revision 2883836, last edited 2024-09-23T13:20:09Z (UNOFFICIAL aid).
Only an excerpt of it is deposited, `../../registers/source-bundle/arbitration-law-5728-1968.he.wiki.excerpt.txt`: 4 whole lines of the page (lines 27 and 33, 227 and 228: the heading line of section 1 with its tag list, the definition line of "the court", the heading line of section 38 and its text line), with a header that gives the revision id, its timestamp, the whole page's size and sha256, and the line numbers copied.
The whole page is 43998 bytes and its sha256 is caa3e2ed0e1d7156e1f2bfb8448fcde018e4ec68790bbdf04be8c8c26a6aeefa (recomputed with `shasum -a 256` and `stat -f %z` on 2026-11-11); the excerpt is 1228 bytes and its sha256 is 6f9e43b1e336fb5d4aac10147d459c90194aec5b367c6251f0ed6d4910c2f253, and it is in `SOURCES.json` there.
The consolidation is unofficial, so every statement about the Law's present words that rests only on it is labelled CONSOLIDATION-ONLY.
CONSOLIDATION-ONLY: the tag list of the heading line of section 1 (the tags "תשל״ד" and "תשע״ט"); the absence of a tag on the heading line of section 38; the list of four instruments in the consolidation's header box (section 7); the claim that the list is complete; and the claim that section 38 still has the words of the 1968 print.
The text line of section 38 in the consolidation carries two links that the page of SH 535 does not print; the links are the consolidation's, not the page's.
The typed text of section 38 as the page prints it, and the text line of the consolidation, are the same string (the control C8 in `ab79-tests-controls.l4` tests that); that is a comparison of two texts, and it rests on the consolidation for one of them.

The official instruments are thirteen files from the Knesset's site (ten with crops deposited, three read and not deposited); the file of each and its URL, retrieval time, sha256 and size are in `SOURCES.json` (37 entries: the 13 PDFs and the whole Wikisource page, which are not in the bundle and are recorded as fetched; and the 23 deposited files, which were recomputed on 2026-11-11 with `shasum -a 256` and `stat -f %z`: 0 differ).
Only the lines the row reads are deposited, as 22 cropped images in `../../registers/source-bundle/pages/`; no full page is deposited and the whole files are not in the bundle.
No PDF is deposited, so the PDF scan has nothing to scan.

| deposit | instrument | printed page (PDF page of the whole file) | what is on it |
| --- | --- | --- | --- |
| `sh535-p184-s1.png` | SH 535, 9.8.1968 | 184 (1 of 8) | the title; the first line of section 1 with its margin note; the definition line of "the court"; the footer line |
| `sh535-p189-s38.png` | SH 535 | 189 (6 of 8) | section 38 with its margin note; footnotes 2 and 3; the footer line (footnote 1 belongs to another section and is not on it) |
| `sh233-p148-title.png` | SH 233, 1.8.1957 | 148 (1 of 8) | the title of the Courts Law; the footer line |
| `sh233-p151-s19.png` | SH 233 | 151 (4 of 8) | section 19 with its margin note; the footer line |
| `sh400-p122-title.png` | SH 400, 18.7.1963 | 122 (1 of 3) | the title; the footer line |
| `sh400-p123-s5.png` | SH 400 | 123 (2 of 3) | section 5 with its margin note, down to the end of the section 8 it prints; the footer line |
| `nv19-p436-title-note.png` | New Version 19 | 436 (1 of 5) | the title; the four lines of the asterisk note; the footer line, which prints no date |
| `nv19-p437-s12.png` | New Version 19 | 437 (2 of 5) | section 12 with its margin note; the footer line |
| `nv19-p439-table.png` | New Version 19 | 439 (4 of 5) | the title of the table; the right-hand table with its two column headings and its 14 rows; the footer line |
| `sh1110-p82-s3.png` | SH 1110, 8.3.1984 | 82 (1 of 2) | the title; section 3 with its margin note; the footer line |
| `sh1123-p198-title.png` | SH 1123, 31.8.1984 | 198 (1 of 21) | the title; the footer line |
| `sh1123-p205-s41.png` | SH 1123 | 205 (8 of 21) | section 41 with its margin note and its bracketed reference; the footer line |
| `sh1123-p206-s52.png` | SH 1123 | 206 (9 of 21) | section 52 with its margin note and its bracketed reference; the footer line |
| `sh1123-p214-s96.png` | SH 1123 | 214 (17 of 21) | section 96 with its margin note and its bracketed reference; the footer line |
| `sh1123-p218-table.png` | SH 1123 | 218 (21 of 21) | six narrow bands: the title of the table; the sub-heading for the 1957 Law with its column headings; the last row of that block in the right-hand column (12 and 34); the middle column's headings and its rows 13 and 35 to 21 and 43; the sub-heading for the 1971 new version with its column headings and its rows down to 12 and 96; the footer line |
| `sh2169-p668-title.png` | SH 2169, 27.7.2008 | 668 (1 of 3) | the title of this law; the footer line |
| `sh2169-p669-s3-s4.png` | SH 2169 | 669 (2 of 3) | sections 3 and 4 with their margin notes; the footer line |
| `sh2253-p612-title.png` | SH 2253, 27.7.2010 | 612 (2 of 12) | the title |
| `sh2253-p616-s6.png` | SH 2253 | 616 (6 of 12) | the heading line of section 6 with its margin note; the footer line |
| `sh2760-p68-s1-3.png` | SH 2760, 28.11.2018 | 68 (2 of 2) | the title; sections 1 to 3 with their margin notes; the footer line; the crop ends above the signature block |
| `sh1030-p302-s1.png` | SH 1030, 15.6.1981 | 302 (1 of 5) | the title; section 1 with its margin note; the footer line |
| `sh1030-p305-s25.png` | SH 1030 | 305 (4 of 5) | section 25 with its margin note; the footer line |

The page offsets are checked by the footer of each crop, which prints the issue number, the date and the printed page number (the New Version prints its number and the printed page, and no date); the PDF page of each is in the table.
Each crop was cut afresh from a 300 dpi render of its PDF page, in whole text rows found by a row projection of the render, and was viewed with the Read tool after it was composed.
Every crop was looked at for the lines of another law, for a footnote that belongs to another section, and for a signer's name: none is on any crop.
Page identity rests on the footer line of each crop.
The first line of SH 1123 printed page 198 is the first line of the file: the Knesset's PDF begins at that page and has no cover page.
SH 2760 PDF page 1 (the index page of the issue) and SH 2707 PDF page 1 (the end of another law) were not viewed.

Quotation lines in the modules are of three kinds.
A `src:N` line is expanded by `tools/srcquote.py` from the excerpt, and N is the line number in the whole page, which the excerpt's header lists; `python3 -I tools/srcquote.py --check <excerpt> *.l4` exits 0.
An `ext:[tag]` line quotes the Hebrew read from the deposited image of the page the tag names (instrument and printed page), and may be skipped by `tools/hebcheck.py` only because it is a quotation line.
A `tr:[tag] | LATIN` line gives the Latin form of words quoted on the lines above it, and `tools/translit.py` checks it: the Latin must occur in the transliteration of the quoted Hebrew (the letters alef to dalet after a digit are A to D, the letters alef to he in brackets are (a) to (e), and a letter in brackets followed by a digit is a letter and the digit, so the bracket bet 1 is (b1)), and must occur as a string literal in the code; `python3 -I tools/translit.py *.l4` exits 0 (29 tr lines checked, 0 problems).
`translit.py` was copied from row il-74 with one rule added, for the bracket letter and digit.
Hebrew is typed in code only where the same words are on a quotation line; `python3 -I tools/hebcheck.py <excerpt> *.l4 NOTES.md` exits 0.
The Hebrew of the `ext:` lines was copied mechanically from the written reading of the pages, except the lines of the two table sub-headings, the cells of the tables, the first line of section 1 of the Law and the margin note of section 19, which were typed from the images; each was compared with the image on the crop, and the code strings were checked against the `ext:` lines by `tools/hebcheck.py`.

The Hebrew of every `ext:` line was read from the deposited image, and then compared with the text layer of the PDF page as a bag of words (word order in these layers is reversed or scrambled, so only the words were compared).
1086 words of two or more letters on the `ext:` lines of the 22 pages were compared; 1065 were found in the layers.
The 21 not found are by page: SH 535 printed page 184, two (words of the footer line); printed page 189, one (the layer glues a word to the year); SH 1123 printed page 198, two (footer); printed page 218, one (one word; the layer of that page has no usable section numbers); SH 233 printed page 148, two (footer); printed page 151, two (words of the lettered subsections); SH 400 printed page 122, two (footer); New Version 19 printed page 436, four (footer and note); SH 1110 printed page 82, three (footer and a word of the title glued to the year); SH 1030 printed page 302, two (footer).
Not compared with a text layer: words of one letter, numbers, the labels (a) to (d), the bracketed marks, the cells of the tables (the layers of printed pages 218 and 439 hold no usable section numbers), and the footer lines of the pages named above.
The text layers of the 1957, 1963, 1968, 1971, 1974 and 1984 prints are partly wrong, and the image decides.

Hebrew calendar: each Hebrew date printed beside a Gregorian date on a footer was compared with a Hebrew-calendar routine (`hebcal.py`, not deposited) on 2026-11-11, after the control 30 Kislev 5785 = 31.12.2024 passed: 4 Av 5717 = 1.8.1957 (SH 233); 26 Tammuz 5723 = 18.7.1963 (SH 400); 15 Av 5728 = 9.8.1968 (SH 535); 13 Sivan 5741 = 15.6.1981 (SH 1030); 4 Adar II 5744 = 8.3.1984 (SH 1110); 3 Elul 5744 = 31.8.1984 (SH 1123); 24 Tammuz 5768 = 27.7.2008 (SH 2169); 16 Av 5770 = 27.7.2010 (SH 2253); 20 Kislev 5779 = 28.11.2018 (SH 2760).
All nine pairs agree with the Gregorian date the page prints; the footers of the three instruments not deposited agree too (SH 737, 20 Tammuz 5734 = 10.7.1974; SH 2186, 14 Cheshvan 5769 = 12.11.2008; SH 2707, 26 Adar 5778 = 13.3.2018).
The day, month and year of each Hebrew date were converted by hand from the Hebrew letters and words the page prints before the routine was run, so the comparison checks the page's own pair of dates and does not check that conversion.

## 4. Files

| file | what it holds |
| --- | --- |
| `ab79-nouns.l4` | an instrument as its footer prints it, a section as printed, a definition as printed, an instruction, a citation of an enactment, a comparison table as typed and its rows, the item, and the questions asked of them (the letters of the subsections, the words of a subsection, a number under a heading, the pair on a row, the chain of two tables, an instruction that names a section) |
| `ab79-cross-references.l4` | the ten instruments, section 38 and its two footnotes, the two citations, the sections and tables each beside its quotation lines, the instructions, the definitions, the consolidation's lines, and items I1 and I2 |
| `ab79-tests-controls.l4` | 164 assertions that pass |
| `ab79-tests-red.l4` | 4 assertions that fail on purpose, declared in `check.sh` and `encoding.json` |
| `tools/` | `hebcheck.py` and `srcquote.py` copied unchanged from row il-71, and `translit.py` copied from row il-74 with one rule added |

## 5. Coverage

| provision | status |
| --- | --- |
| section 38 of the Law (the citing words of I1; the sibling provision of I2) | encoded: typed as printed in SH 535, with its two footnotes |
| the definition of "the court" in section 1 of the Law, as SH 535 prints it and as SH 2760 section 1 prints a definition in place of it | encoded (I2) |
| the three sections of SH 2760 | encoded as three instructions: on section 1 of the Law, on a section of the Courts Law, and the words under the margin note for application |
| section 19 of the Courts Law, 5717-1957, as SH 233 prints it | encoded (I1) |
| sections 41, 52 and 96 of the Courts Law [Consolidated Version] as SH 1123 prints them, the comparison table of printed page 218 | encoded: the sections as printed, the table as the rows the bands print (10 rows under the sub-heading for the 1957 Law, 13 under the sub-heading for the 1971 new version) |
| section 3 of SH 1110 | encoded as an instruction that names sections 1, 6, 7 and 33 of the Courts Law, 5717-1957 |
| section 8 of the Registrars Ordinance as SH 400 section 5 prints it; section 12 and the table of printed page 439 of the New Version | encoded (I1) |
| the instructions of SH 2169 sections 3 and 4 and of SH 2253 section 6 on the Courts Law | encoded as instructions with the numbers they name and the words the bands print |
| sections 1 and 25 of the Interpretation Law | typed as printed; no bearing is said |
| the other definitions of section 1 and sections 2 to 37 and 39 onwards of the Law | out of scope: this row records two references of the Law and does not encode it; its operative provisions would need their own coverage table, a seat layer with questions put to the party, and tests written from the whole text, none of which this row has |
| the rest of the Courts Law, 5717-1957, the Courts Law [Consolidated Version] and the Registrars Ordinance | out of scope for the same reason: only the sections the items cite or are compared with are typed, and the rows of each table that the deposited bands do not print are not typed |
| SH 737, SH 2186 and SH 2707 | read and not typed (section 7) |

## 6. Answer table

"Official" means read from a deposited page image of an official instrument; "CO" means CONSOLIDATION-ONLY.
Pages are printed pages.

| item | the citing words say | the target says | does the target exist | limb (a) | limb (b) | page read |
| --- | --- | --- | --- | --- | --- | --- |
| I1, section 38 of the Law | an appeal "ברשות" lies from a decision of the court under the Law, by "סעיף 19(ב)" of the Courts Law, 5717-1957; a decision of a registrar under the Law is appealable by "סעיף 8(ב) ו־(ד)" of the Registrars Ordinance, 1936 (SH 535 p. 189) | the 1957 print has a section 19 with subsections (a) and (b) (SH 233 p. 151); the Ordinance's section 8 as SH 400 section 5 prints it has subsections (a) to (d) (SH 400 p. 123); SH 1123 prints sections 41 and 96 with the bracketed references "[ב/19]" and "[ר/12]" and prints, in its table of p. 218, 19 under the heading for the previous section with 41 under the heading for the new section (sub-heading for the 1957 Law) and 12 with 96 (sub-heading for the 1971 new version); the New Version prints 8 with 12 in its table of p. 439; SH 1110 section 3 prints "בטלים" for sections 1, 6, 7 and 33 of the 1957 Law | the 1957 section 19 and the 1963 section 8: they are printed on the pages named; no page read prints a sentence that the Consolidated Version came in place of the 1957 Law, and no page read prints that section 19 of the 1957 Law ended (section 11) | the numbers 19 and 8 are printed under the heading for the previous section in the three tables, and the tables print 41, 12 and 96 beside them; the red tests ask where the numbers sit (section 9); official | no instrument in the consolidation's header box carries an instruction on section 38 (read: SH 737, SH 2186, SH 2707 and SH 2760, section 7); the completeness of the list is CO; the consolidation's section 38 has the same words as the 1968 print (CO) | SH 535 pp. 184 and 189; SH 233 pp. 148 and 151; SH 400 pp. 122 and 123; SH 1110 p. 82; SH 1123 pp. 198, 205, 206, 214 and 218; New Version 19 pp. 436, 437 and 439; SH 1030 pp. 302 and 305; SH 2169 pp. 668 and 669; SH 2253 pp. 612 and 616 |
| I2, the definition of "the court" and section 38 | section 38 uses the words "בית המשפט" (SH 535 p. 189); section 1 prints the definition "בית המשפט", "חוץ מן האמור בסעיפים 5 ו־6" (SH 535 p. 184) | SH 2760 section 1 prints a definition of the same term in place of it; its section 2 names section 79B(c) of the Courts Law [Consolidated Version] and the words it deletes; its section 3 prints words under the margin note for application; none of its three sections names section 38 (SH 2760 p. 68); SH 1123 prints section 52(b) for a magistrates' court and section 41(b) for a district court (pp. 206 and 205); SH 2169 and SH 2253 print instructions on sections 41 and 52 | the instruments are printed on the pages named | the red test asks whether an instruction of SH 2760 names section 38; it does not; official | the words of section 38 are those of the 1968 print and no instrument in the header box carries an instruction on it (section 7); the completeness of the list is CO | SH 535 pp. 184 and 189; SH 2760 p. 68; SH 1123 pp. 205 and 206; SH 2169 p. 669; SH 2253 p. 616 |

## 7. Limb (b): the instruments read, one line each

The consolidation's header box lists four instruments for the Law (CONSOLIDATION-ONLY; the header box is not deposited), and the heading line of section 1 prints the tags "תשל״ד" and "תשע״ט" (CONSOLIDATION-ONLY).
The heading line of section 38 prints no tag (CONSOLIDATION-ONLY).
Each of the four was read from its page image for one question: does any of its sections name section 38 or the definition of "the court".

- SH 737, issue dated 10.7.1974, printed page 93 (a page of 6 numbered sections): 6 numbered sections read; none of its sections names section 38 or the definition. The consolidation's heading line of section 1 carries the tag "תשל״ד" (CO). Not deposited.
- SH 2186 (Amendment 2), issue dated 12.11.2008, printed pages 22 and 23: 7 numbered sections read; none of its sections names section 38 or the definition. Listed in the header box (CO); neither the heading line of section 1 nor that of section 38 carries a tag for it. Not deposited.
- SH 2707 (Amendment 3), issue dated 13.3.2018, printed page 294: 2 numbered sections read (the page opens with the end of another law, which is not read); none of its sections names section 38 or the definition. Listed in the header box (CO); no tag on section 1 or 38. Not deposited.
- SH 2760 (Amendment 4), issue dated 28.11.2018, printed page 68: 3 numbered sections read; section 1 prints a definition in place of the definition of "the court"; none of its sections names section 38. The heading line of section 1 carries the tag "תשע״ט" (CO). Deposited as a crop.

So the latest instrument in the header box is SH 2760, and it is the only one of the four that carries an instruction on the definition of "the court"; none of the four carries an instruction on section 38.
Footnote 1 of SH 2760 printed page 68 is not on the crop.
SH 2253 (issue dated 27.7.2010): printed page 612, section 3, whose margin note names section 41 of the principal Law, names that section and prints "במקום סעיף קטן (ג) יבוא", and was read and is not typed (the title of the instrument on that page is deposited); printed page 616, section 6, is typed and deposited.
The other pages of SH 2253 (printed pages 614, 615 and 618 to 623) were not viewed, so a second instruction there on section 41, 52 or 96 would not have been seen.
SH 1110: printed page 82 is read through the deposited band of section 3, which names sections 1, 6, 7 and 33; printed page 83 was read and is not deposited and not typed.
The row reads no instrument newer than the consolidation's header box and none that the box does not list; the box's list and the completeness of the tags are CONSOLIDATION-ONLY.

## 8. Fork register

- F1, the rows each table types.
  The comparison table of SH 1123 printed page 218 prints one block for each of four earlier laws, in three columns; the block for the 1957 Law runs from the right-hand column through the middle column and into the left-hand one.
  Taken: the rows the deposited bands print: for the 1957 Law the last row of the block in the right-hand column (12 and 34) and the rows 13 and 35 to 21 and 43 of the middle column (10 rows); for the 1971 new version the whole block (13 rows); for the New Version the 14 rows of printed page 439.
  Each red test is scoped to the rows typed from its table.
  Rejected: typing rows no deposited band prints, and saying that a number is nowhere in a whole printed block.
  The Hebrew that licenses F1 is the `ext:` lines tagged `sh1123-p218` and `nv19-p439`.
- F2, the year in the sub-headings of the table.
  The sub-heading for the 1957 Law prints the year with the letter ה ("התשי״ז"), where the citing words of section 38 print it without ("תשי״ז") and SH 1110 section 3 prints it with; the last letter before the dash of the sub-heading for the 1971 new version is blotted on the page and is typed as it reads in the context.
  Taken: each string follows its own page; the two spellings are never compared for equality.
  Rejected: making the spellings agree.
  The Hebrew that licenses F2 is the `ext:` lines tagged `sh1123-p218`, `sh535-p189` and `sh1110-p82`.
- F3, the glyphs.
  The eye cannot tell the gershayim sign from an ASCII quotation mark, or the long dash from the en dash; the text layers compared use other forms again.
  Taken: the typed strings follow the code points of the consolidation (the en dash, the Hebrew gershayim) and of the quotations of the written reading; the page prints a long dash in the year of the Courts Law in section 38 and elsewhere.
  Rejected: claiming that the pages' own code points were compared; only the words and numbers were (section 3).
- F4, footnote marks and quotation marks.
  The pages print footnote numbers after some words and quotation marks around inserted texts; the `ext:` lines leave both out, and so do the typed strings.
- F5, the bracketed marks.
  Typed as printed, in logical order: a bracket, the letter, a slash, the number, a bracket.
  The row says nothing about what the letters stand for.
- F6, the issue date of the New Version.
  The footer of the New Version prints its number and the printed page and no date.
  Taken: NOTHING for `the issue date its footer prints`.
  The first sentence of the asterisk note prints a day; the row types nothing from that day, and types the sentence of the note that names the Ordinance.
  Rejected: typing a day for the New Version.
- F7, issue dates.
  Every date typed from a footer is the date of the issue and is never typed as a day of effect; no commencement section of any instrument is read for this row.
- F8, the words of SH 2169 section 3.
  Section 3 prints, for section 41, the same two instructions that section 4 prints for section 52; the words differ in the section number only (checked on the crop, as the next lines say).
  Taken: the typed line of section 3 and its margin note are made from those of section 4 by replacing the number 52 with 41, mechanically.
  Checked on the crop on 2026-11-11: the two sections are the same word for word, heading line, subsections (1) and (2) and margin note, apart from the numbers 41 and 52.
  Rejected: typing section 3 separately from the image, which would add a second copy of the same words to compare.
- F9, "the principal Law".
  The instructions of SH 2169 and SH 2253 name "לחוק העיקרי" and no section of the Courts Law by its own title; the printed titles of those instruments name the Courts Law.
  Taken: the words as printed; no more is said about which law the words name.
- F10, the lettered subsections.
  Typed without the label and with the final full stop; the letter is in its own field, in Latin.
  The section 8 that SH 400 section 5 prints sits between quotation marks on the page, and the page prints a margin note beside it that the row does not type.
- F11, the words of the tests.
  The tests that look for a phrase in a subsection use phrases that are on the `ext:` lines; a phrase found does not say what the provision means.
- F12, the Interpretation Law.
  Sections 1 and 25 are typed as printed and nothing is asserted about them beyond their numbers, pages, dates and a word each.
- F13, who names a section.
  An instruction "names" a section when its typed list of sections holds the number; the list holds the numbers the printed words give (SH 2760 section 2 names 79B(c) of the Courts Law, SH 1110 section 3 names 1, 6, 7 and 33).
  The question for I2 is asked of the three instructions of SH 2760 under the title SH 2760 section 1 prints for the Law.
- F14, the number of red tests.
  Taken: four, one for each of the three tables and one for I2, each stating a comparison the printed values do not satisfy.
  Rejected: a fourth test for I1 that asks whether some deposited instrument carries an instruction on section 38; that question is the red test of I2.

## 9. Expected red

Four assertions in `ab79-tests-red.l4` fail on purpose, and `check.sh` and `encoding.json` declare four.
R1 (I1): 19 appears under the heading for the new section in the rows typed from the table of SH 1123 under the sub-heading for the 1957 Law; it appears under the heading for the previous section, with 41 beside it.
R2 (I1): 8 appears under the heading for the new section in the table of the New Version; it appears under the heading for the previous section, with 12 beside it.
R3 (I1): 12 appears under the heading for the new section in the rows typed from the table of SH 1123 under the sub-heading for the 1971 new version; it appears under the heading for the previous section, with 96 beside it.
R4 (I2): some instruction of SH 2760 names section 38 of the Law; SH 2760 prints three sections, and none names section 38.
The row does not say what the position of a number in a table means.
If a later instrument is read that prints another position, the assertion it changes turns green and the declared count must go down with it.

## 10. Check numbers

Run as `L4=~/.local/bin/l4 L4_MAIN=~/.cache/l4-main/109/l4 ./check.sh`; main is build 1.6.109 (4c887e0, 2026-11-04).
Both binaries give the same four counts for every file.

| file | errors | satisfied | failed | refused | declared failed |
| --- | --- | --- | --- | --- | --- |
| `ab79-nouns.l4` | 0 | 0 | 0 | 0 | 0 |
| `ab79-cross-references.l4` | 0 | 0 | 0 | 0 | 0 |
| `ab79-tests-controls.l4` | 0 | 164 | 0 | 0 | 0 |
| `ab79-tests-red.l4` | 4 | 0 | 4 | 0 | 4 |

The four errors are the four declared failed assertions.
The check does not see a different trace outcome, or any difference no assertion exercises; there are no traces here.
The number of `#ASSERT` lines in each test file (164, 4) equals the satisfied or failed count, so no assertion was swallowed.
Mutation controls, re-run on 2026-11-11 with the main build on scratch copies of the cross-references module (the other three modules unchanged), each with one change, and each module run with `l4 run` and its assertions counted:
swapping the two numbers of the row 19 and 41 in the table typed for the 1957 Law turned R1 green (the red module then shows 3 failed and 1 satisfied) and made 4 assertions of the controls module fail;
swapping the two numbers of the row 8 and 12 in the table of the New Version turned R2 green (3 failed in the red module) and made 5 of the controls fail;
swapping the two numbers of the row 12 and 96 in the table typed for the 1971 new version turned R3 green (3 failed in the red module) and made 5 of the controls fail;
typing the third instruction of SH 2760 as naming the Law and section 38 turned R4 green (3 failed in the red module) and made 1 of the controls fail.
So each red test can turn green, and a controls test fails when the typed value changes.
`hebcheck.py` over the excerpt, the four modules and this file exits 0; `srcquote.py --check` exits 0; `translit.py` exits 0.

## 11. What the row reads, and what it does not

The row reads, from images, the printed pages named in sections 3 and 7, and from the consolidation the four lines of its excerpt.
Read and not deposited: SH 737 printed page 93, SH 2186 printed pages 22 and 23, SH 2707 printed page 294, SH 1110 printed page 83, SH 2253 printed page 612 beyond its title.
The row types section 8 of the Ordinance only as SH 400 section 5 prints it.
Not viewed: SH 2253 printed pages 614, 615 and 618 to 623; the three instruments the consolidation tags on section 96 of the Courts Law (their issue numbers were not read); SH 233 printed page 155, where the 1957 Law amends the Ordinance; the commencement of SH 1123 and of the 1971 new version; the first page of the Law's own commencement; and any instrument newer than the consolidation's header box.
No page read prints a sentence that the Consolidated Version came in place of the 1957 Law, the Judges Law, the Small Claims Law or the 1971 Ordinance; this was looked for on the pages of SH 1123 viewed (PDF pages 1, 8, 9, 17, 20 and 21), and the other pages of that issue were searched by text layer only, which is unreliable; the Knesset's PDF has no cover or index page, where such a note may sit.
The only instruction on the 1957 Law that the pages read print is SH 1110 section 3, for four sections; no page read prints that section 19 ended.
The New Version's note is the only sentence of its kind that is deposited for the Registrars Ordinance.
Open for a domain expert: how the references of section 38 are applied now, what the printed tables are used for, and whether a later instrument touches section 38 or section 1 of the Law; this row does not say.

## Seat

A party to a proceeding in which the court or a registrar makes a decision under the Law, who wants to appeal it (`ab79-seat.l4`).
