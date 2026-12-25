# Row il-78: Public Tenders Law, 5752-1992, and the preference regulations, a targeted record of two references

**Seat file added on 25 December 2026.** `td78-seat.l4` is an adapter for the body that publishes a tender under the Law and the preference regulations; the row records references and asks that body no question: 11 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `td78-cases-seat.l4` repeats 26 assertions of the original cases through the seat file. Not asked (56 rules whose inputs or answer a form cannot take): `I1`, `I2`, `KT 10718`, `KT 10771`, `KT 10771 read for limb (b)`, `KT 5653`, `KT 6586`, `KT 6586 item 1`, `KT 6586 item 3`, `KT 6586 item 4`, `KT 6586 item 5`, `KT 6586 item 6`, `KT 6586 read for limb (b)`, `KT 7027`, `KT 7027 read for limb (b)`, `KT 7543`, `KT 7543 read for limb (b)`, `SH 2495`, `SH 2827`, `SH 3443`, `a section of the law prints a quoted paragraph headed by`, `regulation 18 as printed in KT 5653`, `regulation 5(bet) as printed in KT 5653`, `section 1 of the 2015 law`, `section 1 of the 2020 law`, `section 1 of the 2025 law`, `section 1 of the order`, `section 2 of the 2015 law`, `section 2 of the 2020 law`, `section 2 of the 2025 law`, `section 2 of the order`, `the 2015 law as printed in SH 2495`, `the 2020 law as printed in SH 2827`, `the 2025 law as printed in SH 3443`, `the footnotes of KT 6586 under the amending regulations`, `the heading line of chapter Gimel in the consolidation, CONSOLIDATION-ONLY`, `the heading of chapter Dalet on printed page 567`, `the heading of chapter Gimel on printed page 564`, `the instruments read for limb (b) of I1`, `the law prints a numbered section`, `the lines of regulation 18 in the consolidation, CONSOLIDATION-ONLY`, `the lines of regulation 5 in the consolidation, CONSOLIDATION-ONLY`, `the number of numbered sections the law prints`, `the order of 2023 as printed in KT 10718`, `the order prints a numbered section`, `the place the token names is the place of the print typed beside it`, `the printed pages the header box lists for the 2015 law, the 2020 law, the 2025 law and the order, CONSOLIDATION-ONLY`, `the printed pages the header box lists for the regulations, CONSOLIDATION-ONLY`, `the printed pages the regulations' consolidation lists as the extension of the temporary provision, CONSOLIDATION-ONLY`, `the provision lies outside the chapter the item repeals`, `the provision the reference names lies outside the chapter the item repeals`, `the quoted paragraph of section 2 of the 2020 law`, `the reference in regulation 18 to 5(bet)`, `the section's quoted paragraph contains`, `the title line of the consolidation, CONSOLIDATION-ONLY`, `the title of the preference regulations as KT 5653 printed it`.

Status on 2026-11-10: draft, version 0.1.0, target compiler main.
No domain expert has read this against the source.
Every claim below was checked against a deposited page image or the deposited excerpt named beside it; where it was not, it says so.
This row does not encode the Law.

## 1. What this row is

The row records two items of the Public Tenders Law, 5752-1992 ("the Law"), as typed values and tests them.
The items are labelled I1 and I2.
Each item has two limbs: limb (a), the target is repealed, missing or says something else, read from an official instrument; limb (b), the citing words still read so in the latest instrument read.
English titles of instruments are working translations, not enacted titles.
"The preference regulations" are the regulations whose title KT 5653 prints on page 562.

Item I1 is regulation 18 of the preference regulations, as Kovetz HaTakanot 5653 (KT 5653, issue date 15.1.1995) printed it on page 567.
Regulation 18 prints the provisions 4(א), 5(ב), 7(ד) ו־9(א) in its list.
Item 3 of the amending regulations of 2007 (KT 6586, issue date 10.5.2007, printed page 830) prints that chapter ג׳ of the principal regulations is repealed.
Item 5 of the same amending regulations deletes the words 7(ד) ו־9(א) from regulation 18, and names neither 5(ב) nor 4(א).
Regulation 5(ב) is printed on page 564 of KT 5653, under the heading "פרק ג׳: חובת שיתוף פעולה עסקי" that is printed on that page.
None of the pages read prints regulation 18 as a whole after item 5 of KT 6586.
The consolidation of the regulations (UNOFFICIAL, so CONSOLIDATION-ONLY) prints 4(א) and 5(ב) in regulation 18, "(בוטל)" at the heading of the chapter and "(בוטלה)" at regulation 5.
The red assertion of I1 says that the provision regulation 18 names as 5(ב) lies outside the chapter that item 3 repeals.
It fails, because the 1995 print puts regulation 5(ב) under the heading of that chapter.

Item I2 is the order of 2023 (KT 10718, issue date 13.7.2023, printed page 2104).
Its opening words print "בתוקף סמכותי לפי סעיף 3 לחוק חובת המכרזים (תיקון מס׳ 24 – הוראת שעה) (תיקון), התש״ף–2020 (להלן – החוק)".
Its section 1 prints "התקופה הקבועה בסעיף 1 לחוק" and the date "י״ט בתמוז התשפ״ה (15 ביולי 2025)".
The 2020 law (Sefer HaChukim 2827, SH 2827, issue date 15.7.2020, printed page 228) prints two numbered sections, 1 and 2.
Its section 2 has the margin note "הוספת סעיף 3" and prints a quoted paragraph headed by the numeral 3 inside the quotation marks.
The red assertion of I2 says that the instrument the order's opening words define as "החוק" has a numbered section 3.
It fails, because the print of SH 2827 has numbered sections 1 and 2.
The 2015 law (SH 2495, issue date 15.7.2015, printed page 197) and the 2025 law (SH 3443, issue date 15.7.2025, printed page 748) are typed by their own two numbered sections each.

Beside each item the row keeps controls: tests that find the string, the number or the heading where it is, so that a failing test is a result about the pages and not a test that cannot succeed.
The row asks no question of anyone, because it records references.

## 2. Seat

The seat is the body that publishes a tender under the Law and the preference regulations.
The row asks that body no question: it records references, there is no input to ask for, and no `@export`.

## 3. Source, and how each quotation was made

Two Hebrew Wikisource consolidations are used as aids.
Both are unofficial, so every statement about present words that rests only on either of them is labelled CONSOLIDATION-ONLY.

- The consolidation of the Law: revision 2971149, last edited 2025-12-30T06:31:31Z; the whole page is 38318 bytes and its sha256 is 85b0f11caa4dc87737accedfe60d72ef3b22b51deced7e7586f2f0fc79dfdec6.
  One whole line of it is deposited, `../../registers/source-bundle/public-tenders-law-5752-1992.he.wiki.excerpt.txt` (sha256 859641923538fd10e51a54cb84ac2124a03e2d9f5316f7d15bdaeca59aa7be4e): the header box.
- The consolidation of the preference regulations: the revision id is not recorded, and neither are the time it was fetched and the page name; the page's own title line is the first line deposited.
  The whole page is 30611 bytes and its sha256 is b69b37d951247ee737b5d0e9f5d7392a5138f1acc52673ddbeb1ba7d1c84e5ff; the file time of the pinned copy is 2026-11-10T12:18:11Z.
  Eight whole lines of it are deposited, `../../registers/source-bundle/regs1995-preference.he.wiki.excerpt.txt` (sha256 5e54bf83a30a03ee3a59b393c7182ce78abf96618f16d75421dd6bb05ffab792): the title line, the two header-box lines, the heading line of the chapter, the heading line and text line of regulation 5, and the heading line and text line of regulation 18.
  Its revision id is not recorded; nothing in this row says which revision it is.

Each excerpt's header gives the whole page's size and sha256 and the line numbers copied.
The consolidations are cited here by regulation or section; the `src:regs:N` markers in the cross-references module carry the line number in the whole page only because the header lists the lines.
The Law's excerpt is deposited and is read by `tools/srcquote.py` and `tools/hebcheck.py`, but no line of it is quoted in a module; the four page numbers typed from its header box (197, 228, 748 and 2104) are each also printed on a deposited page, in a footer or a footnote.

The official instruments are the pages of six issues, read from the whole PDF files of nine issues.
The Kovetz HaTakanot files (KT 5653, 6586, 7027, 7543, 10718 and 10771) come from olaw.org.il, an archive of the printed issues that is not an official site: aid, archive of the printed issue, not an official site.
The Sefer HaChukim files (SH 2495, 2827 and 3443) come from fs.knesset.gov.il, the Knesset's site, which is official.
KT 5653 is a scan with no text layer: every word of it was read from the images.
`SOURCES.json` gives the URL, retrieval time, sha256 and size of each of the nine whole files (the sha256 and size of each whole file and of each deposit recomputed on 2026-11-10 with `shasum -a 256` and `stat -f %z`; no mismatch).
No PDF is deposited, because every page also carries lines the row does not read, such as a block of signatures or a neighbouring law.
Eight cropped PNG images are deposited in `../../registers/source-bundle/pages/`, each cut from a 300 dpi render of the PDF page and viewed after it was composed; no full page is deposited.

| deposit | instrument | printed page (PDF page) | bands on it (grey bars between) |
| --- | --- | --- | --- |
| `kt5653-p562-title.png` | KT 5653, 15.1.1995, the preference regulations as made | 562 (2) | the title; the footer line |
| `kt5653-p564-ch-c-reg5.png` | KT 5653 | 564 (4) | the heading of chapter ג׳ through the end of regulation 5(ב); the footer line |
| `kt5653-p567-reg18-ch-d.png` | KT 5653 | 567 (7) | the heading "פרק ד׳: תחולה"; regulation 18 with its margin note; the footer line |
| `kt6586-p830-amendment.png` | KT 6586, 10.5.2007, the amending regulations of 2007 | 830 (6) | the title, the enacting words and items 1 to 6; the signature date line alone; the footnote block; the footer line |
| `sh2495-p197-law2015.png` | SH 2495, 15.7.2015, the 2015 law | 197 (3) | the title and sections 1 and 2; the footnote block; the footer line |
| `sh2827-p228-law2020.png` | SH 2827, 15.7.2020, the 2020 law | 228 (2) | the title and sections 1 and 2 with the quoted paragraph; the footnote block; the footer line |
| `kt10718-p2104-order.png` | KT 10718, 13.7.2023, the order of 2023 | 2104 (2) | the title through the signature date line; footnote 1; the footer line |
| `sh3443-p748-law2025.png` | SH 3443, 15.7.2025, the 2025 law | 748 (2) | the title and sections 1 and 2; the footnote block; the footer line |

The printed page is the PDF page plus an offset that differs by issue: 560 for KT 5653, 824 for KT 6586, 194 for SH 2495, 226 for SH 2827, 2102 for KT 10718 and 746 for SH 3443.
Each offset was checked by rendering the page and viewing it: the footer of each crop prints the printed page number, and it equals the PDF page plus the offset in every case.

The signature blocks are not deposited.
No crop carries the name of any person who signed or the signer's title, and no file of this row names one.
The row reads two signature dates only, the line under item 6 of KT 6586 and the line under section 2 of KT 10718, and each is cut as a band of its own.
The pages of KT 6586, KT 10718, SH 2495, SH 2827 and SH 3443 that print a block of names and titles are cut in separate bands, and the block is not kept; each crop was viewed to confirm that no name shows.
SH 2495, SH 2827 and SH 3443 carry no signature date the row reads, so no signature line is on their crops.

Pages that were viewed and are not deposited: KT 5653 printed pages 565 and 566 (at 80 dpi, to see which regulations and headings they carry), and KT 7027 printed pages 1302 to 1305, KT 7543 printed pages 1818 and 1819 and KT 10771 printed pages 2474 to 2476 (at about 90 dpi, for limb (b) of I1).
Regulations 8 to 12 are printed on pages 565 and 566, and neither page prints a chapter heading; the heading "פרק ד׳: תחולה" is printed at the top of page 567.

Quotation lines in the modules are of two kinds.
A `src:regs:N` line is expanded by `tools/srcquote.py` from the excerpt tagged regs (the excerpt of the Law is tagged law and is read but not quoted); `python3 -I tools/srcquote.py --check regs=<regulations excerpt> law=<Law excerpt> td78-cross-references.l4` exits 0.
An `ext:[xxNNN-pPPP]` line quotes the Hebrew read from the deposited image of issue NNN, printed page PPP.
`python3 -I tools/hebcheck.py <both excerpts> *.l4 NOTES.md` exits 0: every run of Hebrew outside a quotation line is in an excerpt or on an `ext:` line of the row.
The tool checks that a typed string equals a stretch of a quotation line; it does not check the quotation line against the page.
The quotation lines were compared with the deposited crops by eye.
Where the 1995 print and a later spelling could differ (fork F5), the typed string is the one read from the image.
Five issues have a text layer (KT 6586, SH 2495, SH 2827, KT 10718, SH 3443); their 53 `ext:` lines were also compared by script with the text layer of the page: for each line, every Hebrew word of at least two letters is a word of the page's text layer (digits, punctuation and word order are not compared, and the text layer prints the words of a line in a different order).
50 of the 53 lines match in full; the other three are the footer lines of SH 2827, KT 10718 and SH 3443, whose text layers garble the words of the issue name, and those three were compared by eye only.
KT 5653 has no text layer: its 8 `ext:` lines were compared with the images by eye only.
The 8 `src:regs:N` lines are expanded from the regulations' excerpt by `srcquote.py`.
Where a term is printed between quotation marks, the `ext:` line types the Hebrew gershayim; the consolidation prints a different pair of marks.
Superscript footnote marks printed in the words are not typed.

## 4. Files

| file | what it holds |
| --- | --- |
| `td78-nouns.l4` | the instrument, the place in the regulations, the chapter heading, the regulation as printed, the item of an instrument, the reference by number, the quoted paragraph, the section, the law and the order as printed, the later instrument read, the line of the consolidation, the item of the row, and the questions asked of them |
| `td78-cross-references.l4` | the nine instruments, the places, the regulations and items of I1, the laws and the order of I2, the consolidation's lines, the two items, each beside its quotation lines |
| `td78-tests-controls.l4` | 110 assertions that pass: the controls of both items and the readings that pin what the pages print |
| `td78-tests-red.l4` | 2 assertions that fail on purpose, one per item, declared in `check.sh` and `encoding.json` |

## 5. Coverage

| provision | status |
| --- | --- |
| regulation 18 of the preference regulations as printed in KT 5653, its margin note, its words and its list of provisions as tokens | encoded as item I1 |
| regulation 5(ב) as printed in KT 5653 (margin note of regulation 5, the words of (ב)) and the headings of chapters ג׳ and ד׳ | encoded as the target of I1 and its controls |
| items 1, 3, 4, 5 and 6 of KT 6586 | encoded as printed: item 3 (chapter ג׳), item 5 (regulation 18) and item 4 (regulation 15) with their margin notes; item 1 only as the words it deletes from the name; item 6 as the application clause |
| item 2 of KT 6586 | on the deposited band; not typed |
| the commencement of the amending regulations of 2007 | typed as NOTHING: the page prints an application clause and no calendar date |
| KT 7027, KT 7543 and KT 10771 | read for limb (b) of I1; typed as printing no instruction on regulation 18, regulation 5 or chapter ג׳ |
| the order of 2023 (KT 10718): opening words, sections 1 and 2, signature date, footnote 1 | encoded as item I2 |
| the 2020 law (SH 2827): title, sections 1 and 2, the quoted paragraph, footnotes | encoded as the target of I2 |
| the 2015 law (SH 2495) and the 2025 law (SH 3443): titles, sections 1 and 2, footnotes | encoded as the instruments of the family, for limb (b) of I2 and as controls |
| the rest of the Law | out of scope: this row records two references and does not encode the Law; the Law's other provisions state rules about who must publish a tender, how a tender is run and what follows from it, whose application would need facts the seat would have to give, and this row asks no question; an encoding of the Law would need its own coverage table, a seat layer with questions, and tests written from the whole text |
| the rest of the preference regulations | out of scope: the definitions, the other chapters and the other regulations of the principal regulations are not typed; the row reads two regulations and the instructions of the amending instruments that name them or their chapter, and encoding the rest would need its own coverage table and tests |
| the lines of the consolidations other than those deposited | out of scope: only the lines named in section 3 are deposited, and the row's claims about the consolidations rest on those |

## 6. Answer tables

"Official" means read from a deposited page image of Sefer HaChukim; "archive" means read from a deposited page image of Kovetz HaTakanot from the archive that is not an official site; "CO" means CONSOLIDATION-ONLY.
Pages are printed pages.

| item | the citing words say | the target says | does the target exist | limb (a) | limb (b) | page read |
| --- | --- | --- | --- | --- | --- | --- |
| I1, regulation 18 | the list "4(א), 5(ב), 7(ד) ו־9(א)" of provisions, in the words "הסכומים הנקובים בתקנות" (the amounts named in the regulations), with the margin note "עדכון" | regulation 5(ב) as printed in 1995 is printed under the heading "פרק ג׳: חובת שיתוף פעולה עסקי"; item 3 of KT 6586 prints "פרק ג׳ לתקנות העיקריות – בטל." | yes: regulation 5(ב) is in the 1995 print; the chapter it is printed under is the chapter item 3 prints as repealed | holds, archive (KT 5653 p. 564; KT 6586 p. 830 item 3) | holds, on the instruments read: item 5 of KT 6586 is the latest instruction on regulation 18 read; it deletes "7(ד) ו־9(א)" and does not name 5(ב); KT 7027, KT 7543 and KT 10771 print no instruction on regulation 18, regulation 5 or chapter ג׳ | KT 5653 pp. 562, 564, 567; KT 6586 p. 830; KT 7027 pp. 1302 to 1305, KT 7543 pp. 1818 and 1819, KT 10771 pp. 2474 to 2476 (these three viewed, not deposited) |
| I2, the order of 2023 | the power cited as "סעיף 3" of the law the opening words define as "החוק", and "בסעיף 1 לחוק" in its section 1 | SH 2827 prints numbered sections 1 and 2; "סעיף 3" is printed in the margin note of section 2 and the numeral 3 at the head of the quoted paragraph inside the quotation marks | no for a numbered section 3; yes for numbered sections 1 and 2, in SH 2827 | holds, official (SH 2827 p. 228), with the order's opening words read from archive page 2104 | holds, on the instruments read: SH 3443 prints an instruction on section 1 of the 2015 law and its own start, and none on the order or on the 2020 law; the order's words are as KT 10718 printed them | KT 10718 p. 2104; SH 2827 p. 228; SH 2495 p. 197; SH 3443 p. 748 |

| control | what it shows | status | read |
| --- | --- | --- | --- |
| I1: "5(ב)" in regulation 18 | the string test finds the reference where it is: the words of the 1995 print and its list of provisions hold it | passes | KT 5653 p. 567 |
| I1: "7(ד)" and "9(א)" | the strings are in the 1995 print of regulation 18 and are the words item 5 deletes | passes | KT 5653 p. 567; KT 6586 p. 830 |
| I1: what item 5 names | item 5 names "7(ד)" and "9(א)" and does not name "5(ב)" or "4(א)" | passes | KT 6586 p. 830 |
| I1: regulation 5(ב) | it exists in the 1995 print, and the place the token names is the place of that print | passes | KT 5653 p. 564 |
| I1: item 3 and item 5 | two different items of one instrument | passes | KT 6586 p. 830 |
| I1: the predicate "outside" | regulation 18, printed under the heading of chapter ד׳, lies outside the chapter item 3 repeals: the test can answer true | passes | KT 5653 p. 567; KT 6586 p. 830 |
| I1: the title | the 1995 title contains the words item 1 deletes; the consolidation's title line (CO) does not | passes | KT 5653 p. 562; KT 6586 p. 830 |
| I2: the numeral 3 | the 2020 law's section 2 prints a quoted paragraph headed by 3, and its words contain "להאריך בשנתיים נוספות את התקופה הקבועה בסעיף 1" | passes | SH 2827 p. 228 |
| I2: the period words | section 1 of the 2015 law contains "חמש שנים" | passes | SH 2495 p. 197 |
| I2: the 2015 law's sections | it prints numbered sections 1 and 2, and no numbered section 3 | passes | SH 2495 p. 197 |
| I2: footnote 1 of the order | it names both page 197 of the 2015 print and page 228 of the 2020 print | passes | KT 10718 p. 2104 |
| I2: two issues | the order and the 2020 law are KT 10718 and SH 2827 | passes | footers of p. 2104 and p. 228 |
| I2: the defined term | the title the order's opening words print before "(להלן – החוק)" is the title of the 2020 law as SH 2827 prints it | passes | KT 10718 p. 2104; SH 2827 p. 228 |
| I2: the words "סעיף 3" | the test finds them in the margin note of section 2 of the 2020 law, and finds them in no section of the 2025 law | passes | SH 2827 p. 228; SH 3443 p. 748 |

Dates.
An issue date is the date the footer prints; a signature date is the line under the last item or section; neither is a commencement date.
KT 5653 has the issue date 15.1.1995 and KT 6586 has the issue date 10.5.2007 and the signature date 13.4.2007.
The page of KT 6586 prints an application clause (item 6) and no calendar date for the start of the amending regulations, so that start is typed as NOTHING.
KT 10718 has the issue date 13.7.2023, the signature date 12.7.2023, the start date its section 2 prints (16.7.2023) and the end date its section 1 prints (15.7.2025).
SH 3443 has the issue date 15.7.2025 and the start date its section 2 prints (16.7.2025).
SH 2495 and SH 2827 print no commencement section, so their start dates are typed as NOTHING.
Each date is tested against its own page only; no test relates one printed date to another.
The Gregorian date and the Hebrew date in each footer, signature line and dated section were run through the Hebrew calendar converter after its control (30 Kislev 5785 is 2024-12-31); 17 pairs, 0 mismatches:
KT 5653 footer (pp. 562, 564 and 567) 14 Shevat 5755 is 15.1.1995; KT 6586 footer 22 Iyar 5767 is 10.5.2007 and its signature line 25 Nisan 5767 is 13.4.2007;
SH 2495 footer 28 Tammuz 5775 is 15.7.2015, its footnote 27 Tammuz 5775 is 14.7.2015 and 13 Tammuz 5775 is 30.6.2015;
SH 2827 footer 23 Tammuz 5780 is 15.7.2020, its footnote 22 Tammuz 5780 is 14.7.2020 and 21 Tammuz 5780 is 13.7.2020;
KT 10718 footer 24 Tammuz 5783 is 13.7.2023, its signature line 23 Tammuz 5783 is 12.7.2023, its section 2 27 Tammuz 5783 is 16.7.2023 and its section 1 19 Tammuz 5785 is 15.7.2025;
SH 3443 footer 19 Tammuz 5785 is 15.7.2025, its section 2 20 Tammuz 5785 is 16.7.2025, its footnote 19 Tammuz 5785 is 15.7.2025 and 18 Tammuz 5785 is 14.7.2025.

## 7. Limb (b): the later instruments

The instruments read for limb (b) are those the consolidations' header boxes list for the regulations and for the 2015 law, the 2020 law, the 2025 law and the order (CONSOLIDATION-ONLY as to the lists); each instrument listed was read from its page images.
An instrument that touches regulation 18, regulation 5, chapter ג׳, the 2015 law, the 2020 law or the order and is not listed there is not excluded by anything read here.

I1: the instruments that carry the preference regulations.

| instrument, issue date, printed pages | what the pages print on regulation 18, regulation 5 or chapter ג׳ | image deposited |
| --- | --- | --- |
| KT 5653, 15.1.1995, pp. 562 to 567 | regulation 18 and regulation 5(ב) as quoted in section 6 | yes (pp. 562, 564, 567) |
| KT 6586, 10.5.2007, p. 830 | items 3, 4 and 5 as quoted in section 6; item 1 deletes words from the name; item 2 is on the band and not typed; item 6 is the application clause | yes |
| KT 7027, 29.8.2011, pp. 1302 to 1305 | section 1 prints instructions on other regulations of the principal regulations; sections 2 and 3 (start and application) are on p. 1305; no instruction on regulation 18, regulation 5 or chapter ג׳ | no |
| KT 7543, 16.8.2015, pp. 1818 and 1819 | one section of instructions on other regulations of the principal regulations, then sections on start, duration and application; no instruction on regulation 18, regulation 5 or chapter ג׳ | no |
| KT 10771, 28.8.2023, pp. 2474 to 2476 | two instruments, each with instructions on other regulations of the principal regulations and sections on start and application; no instruction on regulation 18, regulation 5 or chapter ג׳ | no |

The latest instrument read that carries an instruction on regulation 18 is KT 6586 (issue date 10.5.2007).
The consolidation (CO) tags regulation 18, regulation 5 and the chapter with one tag each, "תיקון: תשס״ז".

I2: the instruments of the family of the 2015 law.

| instrument, issue date, printed page | what the page prints about the order's citing words, the 2020 law's sections 1 and 2 or the 2015 law's sections | image deposited |
| --- | --- | --- |
| SH 2495, 15.7.2015, p. 197 | sections 1 and 2 of the 2015 law; no section numbered 3 and no commencement section | yes |
| SH 2827, 15.7.2020, p. 228 | sections 1 and 2 of the 2020 law; no other numbered section and no commencement section | yes |
| KT 10718, 13.7.2023, p. 2104 | the order, as quoted in section 1 of these notes | yes |
| SH 3443, 15.7.2025, p. 748 | "חוק חובת המכרזים (תיקון מס׳ 24 – הוראת שעה) (תיקון מס׳ 2), התשפ״ה–2025": section 1 with the margin note "תיקון סעיף 1" names "בסעיף 1" of the 2015 law; section 2 with the margin note "תחילה" prints the start date 16.7.2025; footnote 1 lists page 197, page 228 and, of Kovetz HaTakanot, page 2104 | yes |

The words of the two numbered sections of the 2025 law name section 1 of the 2015 law and contain no "סעיף 3" (tested).
SH 3443 prints no instruction on the order, on the 2020 law or on a section 3.
The order's own end date as printed and the start date printed for SH 3443 are each typed with their source; the row describes no relation between them.
Each page's words are typed as printed.

## 8. Fork register

This register records how the row types the words; it is not a statement of what any provision means.

- F1, what the token "5(ב)" is typed as naming.
  Taken: regulation 5, subsection (ב) of the same regulations as KT 5653 printed them, typed as the place `regulation 5, subsection (bet)`; regulation 18 names no other instrument.
  Not taken: a regulation 5 of any other instrument.
  The Hebrew: "הסכומים הנקובים בתקנות 4(א), 5(ב), 7(ד) ו־9(א)".
- F2, what "lies outside the chapter" is typed as.
  Taken: the heading the provision is printed under, on its own printed page, is not the heading of the chapter item 3 repeals; the assertion is about the printed position.
  Not taken: any assertion about whether regulation 5(ב) or the chapter is in force, or about what regulation 18 reads after item 5.
  The Hebrew: "פרק ג׳ לתקנות העיקריות – בטל." and "בתקנה 18 לתקנות העיקריות, ״7(ד) ו־9(א)״ – יימחקו.".
- F3, how membership of a chapter is typed.
  Taken: the heading above the provision on the same printed page, with the heading's printed page; regulation 5(ב) is under the heading of chapter ג׳ on page 564, and the next chapter heading read is the heading of chapter ד׳ on page 567, with regulations 8 to 12 on the two pages between.
  Not taken: a list of the regulations of the chapter; no page prints one.
  The Hebrew: "פרק ג׳: חובת שיתוף פעולה עסקי" and "פרק ד׳: תחולה".
- F4, the commencement of the amending regulations of 2007.
  Taken: NOTHING, with the issue date 10.5.2007 and the signature date 13.4.2007 typed as such; item 6 is typed as the application clause its words print.
  Not taken: a date computed from the application clause.
  The Hebrew: "תקנות אלה יחולו על מכרז שפורסם ביום תחילתן או לאחריו.".
- F5, the spelling in the 1995 print.
  Taken: the words of KT 5653 are typed as read from the image; in regulation 5(ב) the word after "הוראה בדבר" was read at 500 percent enlargement with two yods, and the typed string follows that reading.
  Not taken: a modern spelling.
  The Hebrew: "הוראה בדבר מחוייבות של ספק חוץ".
- F6, the quotation marks.
  Taken: the Hebrew gershayim, where the page prints marks around a term; the consolidation prints a different pair of marks.
  Not taken: the consolidation's pair, which would make a string differ from its page.
  The Hebrew: "המילים ״וחובת שיתוף פעולה עסקי״ – יימחקו".
- F7, what "החוק" in the order's opening words is bound to.
  Taken: the law whose title the opening words print before "(להלן – החוק)"; the typed binding is tested by comparing that title with the title of the 2020 law as SH 2827 prints it, string against string.
  Not taken: any statement about what the term was meant to refer to.
  The Hebrew: "(להלן – החוק)".
- F8, how the numeral 3 in SH 2827 is typed.
  Taken: the print has two numbered sections, 1 and 2; the numeral 3 is printed in two places that the row types, the margin note of section 2 ("הוספת סעיף 3") and the head of the quoted paragraph inside the quotation marks; the red counts the numbered sections of the print.
  Not taken: counting every occurrence of the digit 3 on the page, which also occurs in the dates and in a number printed in a footnote.
  The Hebrew: "הוספת סעיף 3" and "שר האוצר רשאי, בצו, באישור ועדת החוקה חוק ומשפט של הכנסת, להאריך בשנתיים נוספות את התקופה הקבועה בסעיף 1.".
- F9, the two dates of the family.
  Taken: the order's end date (15.7.2025, section 1 of KT 10718) and the start date of the 2025 law (16.7.2025, section 2 of SH 3443) are typed as printed, each with its source.
  Not taken: any test or statement relating the two dates.
  The Hebrew: "עד יום י״ט בתמוז התשפ״ה (15 ביולי 2025)" and "תחילתו של חוק זה ביום כ׳ בתמוז התשפ״ה (16 ביולי 2025)".
- F10, the instruments read for limb (b).
  Taken: those the consolidations' header boxes list (CONSOLIDATION-ONLY as to the lists), each read from page images.
  Not taken: a search of any issue the boxes do not list.

## 9. Expected red

Two assertions in `td78-tests-red.l4` fail on purpose, one per item.

- I1: `the provision the reference names lies outside the chapter the item repeals` applied to the reference in regulation 18 to 5(ב) and to item 3 of KT 6586.
  It is false: regulation 5(ב) is printed under the heading of chapter ג׳, the chapter item 3 repeals.
- I2: `the law prints a numbered section` applied to the number the order's opening words cite for the power (3) and to the law those words define as "החוק", the 2020 law.
  It is false: the 2020 law prints numbered sections 1 and 2 only.

The count, two, is declared in `check.sh` (`expected_failed`) and in `encoding.json` (`expected_red`).
If a later reading changes either result, its assertion turns green and the declared count goes down with it.
Both predicates can answer the other way: the control for I1 applies the same predicate to regulation 18, which is printed under another chapter's heading, and the controls for I2 apply the same predicate to numbers 1 and 2 of the same law.

## 10. Check numbers

Run on 2026-11-10 from this folder: `L4=$HOME/.local/bin/l4 L4_MAIN=$HOME/.cache/l4-main/109/l4 ./check.sh`.
The first binary is a development build (its `--version` prints `dev`); the main build is 1.6.109 (main, 4c887e0, 2026-11-04).

| module | errors | satisfied | failed | refused | expected failed | main: errors | main: satisfied | main: failed | main: refused | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `td78-cross-references.l4` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | same |
| `td78-nouns.l4` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | same |
| `td78-tests-controls.l4` | 0 | 110 | 0 | 0 | 0 | 0 | 110 | 0 | 0 | same |
| `td78-tests-red.l4` | 2 | 0 | 2 | 0 | 2 | 2 | 0 | 2 | 0 | same |
| total (4 modules) | 2 | 110 | 2 | 0 | | 2 | 110 | 2 | 0 | |

The two errors are the two declared failed assertions.
The number of `#ASSERT` lines is 110 in `td78-tests-controls.l4` and 2 in `td78-tests-red.l4`, and the counts above equal them.
`python3 -I tools/hebcheck.py <both excerpts> *.l4 NOTES.md` exits 0, and `python3 -I tools/srcquote.py --check regs=<excerpt> law=<excerpt> td78-cross-references.l4` exits 0.

## 11. What this row does not claim

No domain expert has read this against the source.
The Law's own 1992 print is not among the pages deposited; the Hebrew title of the Law is the form that the instruments deposited here print.
The pages of KT 7027, KT 7543 and KT 10771 were viewed as page images and are not deposited, so a reader of the bundle cannot see them; the statements about them in section 7 rest on that viewing.
KT 5653 has no text layer, so its words were compared with the images by eye only.
Every statement about the consolidations rests on the deposited lines and is CONSOLIDATION-ONLY.
The row states what the pages print; it does not state what any provision should read, whether any provision can be applied, or what a court would do.

## Seat

The body that publishes a tender under the Law and the preference regulations; the row records references and asks that body no question (`td78-seat.l4`).
