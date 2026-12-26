# Row il-74: Labour Courts Law, 5729-1969, a targeted record of one cross-reference

**Seat file added on 25 December 2026.** `lb74-seat.l4` is an adapter for the person aggrieved by a decision of the National Insurance Institute on their functional status, the person to whom paragraph (a) of section 230B is written; the row asks that person no question, because it records a reference: 13 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `lb74-cases-seat.l4` repeats 35 assertions of the original cases through the seat file. Not asked (30 rules whose inputs or answer a form cannot take): `National Insurance Law section 123`, `National Insurance Law section 213`, `National Insurance Law section 222(d)`, `National Insurance Law section 230B`, `National Insurance Law section 9`, `SH 2350 as an instrument that prints words of the Third Schedule`, `SH 2387 as an instrument that prints words of the Third Schedule`, `SH 2647 as an instrument that prints words of the Third Schedule`, `Sefer HaChukim 2036`, `Sefer HaChukim 2232`, `Sefer HaChukim 2350`, `Sefer HaChukim 2387`, `Sefer HaChukim 2647`, `both limbs hold`, `item I1: item 1(e) of the Third Schedule names section 230B of the National Insurance Law`, `limb (b) holds`, `no instrument in the list is later than the citing instrument and names the item`, `the citing words of item I1`, `the commencement day that section 18(a) of SH 2350 prints as a calendar date`, `the day 60 days after the day SH 2350 was published, as the row computed it`, `the earliest day the 60 days can reach, as the row computed it`, `the first period printed for section 230B`, `the last day of the period if the months are counted from the day after the start day, as the row computed it`, `the last day of the period if the start day is day 1 of the months, as the row computed it`, `the latest day the 60 days can reach, as the row computed it`, `the number of days after publication that section 18(a) of SH 2350 prints for the commencement`, `the period SH 2232 prints for section 230B`, `the sections that items (a) to (d) of item 1 of the Third Schedule name`, `the title of the National Insurance Law as SH 2036 section 1 prints it`, `the title of the National Insurance Law as item 1 of the Third Schedule prints it`.

Status on 2026-11-11: draft, version 0.1.0, target compiler main.
No domain expert has read this against the source.
Every claim below was checked against a deposited page image or the deposited excerpt named beside it; where it was not, it says so.
This row does not encode the Law.
The English title "Labour Courts Law, 5729-1969" is a working translation of the Hebrew title the amending instruments print; it is not an enacted title.

## 1. What this row is

The row records one item of the Law (the Labour Courts Law, 5729-1969, "the Law") as typed values and tests it.
The item is labelled I1: item 1, paragraph (e), of the Third Schedule of the Law.
Its words, as Sefer HaChukim (SH) 2350 prints them on printed page 309, are a decision of a committee for appeals on functional status, under section 230B of the National Insurance Law [Consolidated Version], 5755-1995.
SH 2036 (issue dated 28.11.2005) added section 230B and prints, in its section 2, the period the section covers, in words: decisions given from the commencement day (the end of ten months from publication) to the end of three years from the commencement day.
SH 2232 (issue dated 3.3.2010) adds to the end of that section 2 a period that starts on a printed day, 29 September 2009 (printed with its Hebrew date, 11 Tishrei 5770), and runs to the end of 30 months from that day.
That is the last period the instruments read print for section 230B, and its end day is not printed.
By computation the end is 28.3.2012 if the start day is day 1 of the 30 months, and 29.3.2012 if the months are counted from the day after the start day; the row types both and chooses neither.
SH 2350 prints the item in its section 16, and its issue is dated 1.4.2012, which is 4 days after 28.3.2012 and 3 days after 29.3.2012 (computations).
Section 18(a) of SH 2350 prints "60 days from its publication" and no calendar date; 1.4.2012 plus 60 days is 31.5.2012 by computation, the publication day not counted (30.5.2012 and 1.6.2012 are the same count with the publication day counted, and with one day more).
The pages print the period of section 230B in terms of decisions of the Institute given in the period, and item 1(e) in terms of decisions of the committee; the row compares dates only and does not compare those two kinds of decision.
The row types each instrument as Printed, and every date it takes from a footer as an issue date; it does not say what follows from the dates, and it says nothing about any other status of an instrument or a provision.
Each item has two limbs.
Limb (a): the target is repealed, missing or says something else, read from an official instrument; here, the last period the instruments read print for the cited section ends, by computation, before the day the citing instrument was published.
Limb (b): the citing words still read so in the latest official instrument read; here, no later instrument read that prints words of the Third Schedule names item 1.

Quotations from the pages and from the consolidation, as the modules carry them (the lines are in the format of the modules' quotation lines, which `tools/hebcheck.py` skips):

```text
-- ext:[sh2350-p309] | (ה) החלטה של ועדה לעררים לעניין מצב תפקודי לפי סעיף 230ב לחוק הביטוח הלאומי;
-- ext:[sh2232-p407] | 1. בחוק הביטוח הלאומי (תיקון מס׳ 83 – הוראת שעה), התשס״ו–2005, בסעיף 2, בסופו יבוא ״וכן בתקופה שמיום י״א בתשרי התש״ע (29 בספטמבר 2009) עד תום 30 חודשים מאותו יום״.
-- ext:[sh2036-p24] | 2. תחילתו של חוק זה בתום עשרה חודשים מיום פרסומו (להלן – יום התחילה), והוא יחול על החלטות המוסד, כאמור בסעיף 230ב(א) לחוק העיקרי כנוסחו בסעיף 1 לחוק זה, שניתנו בתקופה שמיום התחילה עד תום שלוש שנים מיום התחילה.
-- ext:[sh2350-p311] | (א) תחילתו של חוק זה 60 ימים מיום פרסומו (בסעיף זה – יום התחילה).
```

## 2. Seat

The seat is the person aggrieved by a decision of the National Insurance Institute on their functional status, the person to whom paragraph (a) of section 230B is written.
The row asks that person no question, because it records a reference: there is no input to ask for and no `@export`.

## 3. Source, and how each quotation was made

The working text is the Hebrew Wikisource consolidation of the Law, revision 2968379, last edited 2025-12-16T05:30:36Z (UNOFFICIAL aid).
Only an excerpt of it is deposited, `../../registers/source-bundle/labour-courts-law-5729-1969.he.wiki.excerpt.txt`: 5 whole lines of the page (the heading line of the Third Schedule with its tag, the schedule's scope note, the anchor line of item 1, the opening words of item 1, and paragraph (e) of item 1), with a header that gives the revision id, its timestamp, the whole page's size and sha256, and the line numbers copied.
The whole page is 92425 bytes and its sha256 is 8d11305eeb1c75b0e5e485095127f3bde27d82c503c1a71a27b0328c02b92226 (recomputed with `shasum -a 256` and `stat -f %z` on 2026-11-11); the excerpt is 1322 bytes and its sha256 is 1d8e043ee6f84a0f4baa24e636c87f501d4574c5f9ff773925f0f996ba94ed44, and it is in `SOURCES.json` there.
The consolidation is unofficial, so every statement about the Law's present words that rests only on it is labelled CONSOLIDATION-ONLY.
The consolidation's tags on the Third Schedule (its heading line carries one tag, and the excerpt's other lines carry none) are CONSOLIDATION-ONLY.

The official instruments are five issues of Sefer HaChukim from the Knesset's site, five files.
Only the lines the row reads are deposited, as eight cropped images in `../../registers/source-bundle/pages/`; no full page is deposited, and the whole files are not in the bundle.
`SOURCES.json` there gives the URL, retrieval time, sha256 and size of each whole file and of each deposit, recomputed on 2026-11-11 (15 entries, 0 differ).
No PDF is deposited, so the PDF scan has nothing to scan.

| deposit | instrument | printed page (PDF page of the whole file) | what is on it |
| --- | --- | --- | --- |
| `sh2036-p24-ss1-2.png` | SH 2036, 28.11.2005 | 24 (1 of 1) | the title; section 1 with its margin note; the opening of section 230B with its margin note and its paragraph (a); paragraph (e); section 2 with its margin note; the footer line |
| `sh2232-p407-s1.png` | SH 2232, 3.3.2010 | 407 (1 of 1) | the title; section 1 with its margin note; the footer line |
| `sh2350-p303-title.png` | SH 2350, 1.4.2012 | 303 (1 of 9) | the title line; the footer line |
| `sh2350-p308-sched3-i1.png` | SH 2350 | 308 (6 of 9) | section 16 with its margin note; the heading and scope note of the Third Schedule; item 1 with its paragraphs (a) to (d); the footnote that gives the citation of the National Insurance Law's text; the footer line |
| `sh2350-p309-i1e.png` | SH 2350 | 309 (7 of 9) | the two lines of paragraph (e) of item 1; the footer line |
| `sh2350-p311-s18.png` | SH 2350 | 311 (9 of 9) | paragraph (a) of section 18 with its margin note; the footer line |
| `sh2387-p34-s8.png` | SH 2387, 15.11.2012 | 34 (1 of 1) | the title; section 8 with its margin note; the footer line |
| `sh2647-p1011-s10.png` | SH 2647, 3.7.2017 | 1011 (4 of 4) | section 10 with its margin note; the footer line |

The page offsets were checked by the footer of each crop, which prints the issue number, the date and the printed page number.
Each crop was cut afresh from a 300 dpi render of its PDF page, in whole text rows found by a row projection of the render, and was viewed with the Read tool after it was composed.
The crops are 300 dpi renders (SH 2387 is A4: 2481 x 3509 pixels; the others are 2008 x 2835).
The deposited crop of SH 2350 printed page 311 ends above the first line of the next paragraph of the section.
The deposited crop of SH 2647 holds section 10 and the footer only, so the title of the amending Law is not on it, and the typed description of that instrument says so.
What was viewed and is not deposited: one partial view of SH 2036 printed page 24 (from the title down to the signature block), and nothing else outside the bands of the crops.
The whole-page look at about 100 dpi was not done for any page; page identity rests on the footer of each crop.
Not viewed for this row: PDF pages 2 to 5 and 8 of SH 2350 (printed pages 304 to 307 and 310) and PDF pages 1 to 3 of SH 2647.

Quotation lines in the modules are of three kinds.
A `src:N` line is expanded by `tools/srcquote.py` from the excerpt, and N is the line number in the whole page, which the excerpt's header lists; `python3 -I tools/srcquote.py --check <excerpt> *.l4` exits 0.
An `ext:[shNNNN-pPPP]` line quotes the Hebrew read from the deposited image of issue NNNN, printed page PPP, and may be skipped by `tools/hebcheck.py` only because it is a quotation line.
A `tr:[tag] | LATIN` line gives the Latin form of words quoted on the lines above it, and `tools/translit.py` checks it: the Latin must occur in the transliteration of the quoted Hebrew (by the rules in that file: the letters A to D after a digit, the letters (a) to (e) in brackets), and must occur as a string literal in the code; `python3 -I tools/translit.py *.l4` exits 0 (4 tr lines checked, 0 problems).
`translit.py` was copied from row il-70 with one change: the letter he, alone in brackets, is written (e), because paragraph (e) is the paragraph the item is.
Hebrew is typed in code in two strings only, the citing words and the title of the National Insurance Law, and only because the same words are in the deposited excerpt; `python3 -I tools/hebcheck.py <excerpt> *.l4 NOTES.md` exits 0.
This file carries Hebrew only on the quotation lines above.

The Hebrew of every `ext:` line was read from the deposited image, and then compared with the text layer of the PDF page as a bag of words (the word order of these layers is reversed or scrambled, so only the words and the numbers could be compared).
36 `ext:` lines were compared; 33 matched word for word and number for number.
The three that did not match fully, each for a reason seen in the layer: the footer of SH 2647 (the layer holds the footer line with its letters reversed, so it was read from the image only), the number 1995 in section 1 of SH 2036 (the layer glues the footnote number to it, as 11995), and the word for "as to" in paragraph (e) on printed page 309 (the layer glues it to the next word, as one token; the double-yod spelling is in the glued token).
The footer of SH 2036 and the footers of the other issues matched the layer, except that of SH 2647.
Words of one or no letter (the labels (a) to (e) and the single letters after a number) were not compared.

Hebrew calendar: each Hebrew date printed beside a Gregorian date on a footer, and the one printed in the period of SH 2232, was compared with a Hebrew-calendar routine on 2026-11-11, after the control 30 Kislev 5785 = 31.12.2024 passed: 26 Cheshvan 5766 = 28.11.2005 (SH 2036); 11 Tishrei 5770 = 29.9.2009 (SH 2232, the period); 17 Adar 5770 = 3.3.2010 (SH 2232); 9 Nisan 5772 = 1.4.2012 (SH 2350); 1 Kislev 5773 = 15.11.2012 (SH 2387); 9 Tammuz 5777 = 3.7.2017 (SH 2647).
All six pairs agree with the Gregorian date the page prints.
The day, month and year of each Hebrew date were converted by hand from the Hebrew letters and words the page prints (the letters of the year on the footer of SH 2036 give 5766, and so on) before the routine was run, so the comparison checks the page's own pair of dates and does not check that conversion.

## 4. Files

| file | what it holds |
| --- | --- |
| `lb74-nouns.l4` | an instrument as its footer prints it, a provision, the two forms of the period of section 230B, a day the row computed, the citing words, an instrument that prints words of the Third Schedule, the item, and the questions asked of them (the last day of a period under each counting convention, the comparison with a day, both limbs) |
| `lb74-cross-references.l4` | the instruments, section 230B and the sections items (a) to (d) name, the two periods, the computed days, the citing words, and item I1, each beside its quotation lines |
| `lb74-tests-controls.l4` | 32 assertions that pass: the amendment names the section whose period the first instrument prints, the two titles of the National Insurance Law are equal, the cited section is the section added, the sections items (a) to (d) name (each NotChecked), the instruments are typed Printed and dated in order |
| `lb74-tests-readings.l4` | 74 assertions that pass: dates, printed periods, the computed days and the questions that give them, the days between, each comparison negated under each convention, two positive controls, both limbs, and how each limb was read |
| `lb74-tests-red.l4` | 4 assertions that fail on purpose, declared in `check.sh` and `encoding.json` |
| `tools/` | `hebcheck.py` and `srcquote.py` copied unchanged from row il-70, and `translit.py` copied from row il-70 with the one change above |

## 5. Coverage

| provision | status |
| --- | --- |
| item 1, paragraph (e), of the Third Schedule of the Law (names section 230B of the National Insurance Law) | encoded as item I1 |
| section 230B of the National Insurance Law, the target of I1 | read for its addition by SH 2036 section 1, and for its paragraphs (a) and (e); its paragraphs (b) to (d) are not read |
| the first and the last period printed for section 230B (SH 2036 section 2; SH 2232 section 1) | encoded: the first as words (a delay and a length), the last as a start day and a number of months; the commencement section of SH 2232 is not read |
| paragraph (a) of section 18 of SH 2350, the commencement of the amending Law | read for the printed 60 days only; encoded as a number, and as three computed days |
| items 1(a) to (d) of the Third Schedule | read for the sections they name (9, 123, 213 and 222(d)); the sections themselves are not read and are typed NotChecked |
| the other items of the Third Schedule | out of scope; the instruments that print item (8) (SH 2387, SH 2647) are read only for the item they name, so that limb (b) can say which items the later instruments name |
| the rest of the Law | out of scope: this row records one reference and does not encode the Law; its operative provisions would need their own coverage table, a seat layer with questions put to the individual, and tests written from the whole text, none of which this row has |

## 6. Answer table

"Official" means read from a deposited page image of Sefer HaChukim; "CO" means CONSOLIDATION-ONLY.
Pages are printed pages.

| item | the citing words say | the target says | does the target exist | limb (a) | limb (b) | page read |
| --- | --- | --- | --- | --- | --- | --- |
| I1, item 1(e) of the Third Schedule | a decision of a committee for appeals on functional status, under section 230B of the National Insurance Law (SH 2350 p. 309) | section 230B was added by SH 2036 section 1 as a temporary provision; the first period is in the words of SH 2036 section 2; the last period printed is 29.9.2009 plus 30 months (SH 2232 section 1), whose last day is 28.3.2012 or 29.3.2012 by computation | section 230B: yes, added by SH 2036 (no instrument read repeals or replaces it) | holds under both conventions, official: the last day is 4 or 3 days before the 1.4.2012 issue date of SH 2350, and 64 or 63 days before 31.5.2012 (computed from the printed 60 days) | holds on the instruments read: SH 2387 and SH 2647 print words of the Third Schedule and name item (8) only; that no other instrument does rests on the consolidation's tag list (CO) | SH 2036 p. 24; SH 2232 p. 407; SH 2350 pp. 303, 308, 309, 311; SH 2387 p. 34; SH 2647 p. 1011 |

Dates in the table that no page prints (28.3.2012, 29.3.2012, 31.5.2012, 30.5.2012, 1.6.2012) are computations from printed values, and the modules type them in `A day the row computed`, never as printed dates.
Dates the footers print are typed as issue dates, never as days of effect.
The day section 18(a) of SH 2350 counts the commencement to, as a calendar date printed by that page, is NOTHING.

## 7. Limb (b): the instruments that print words of the Third Schedule

Three instruments carry words of the Third Schedule: SH 2350 (1.4.2012), whose section 16 adds the schedule with its item 1; SH 2387 (15.11.2012), whose section 8 adds an item (8) at the end of the schedule; and SH 2647 (3.7.2017), whose section 10 replaces words in item (8).
These are the three instruments the consolidation's heading line of the Third Schedule and its item (8) are tagged with (CONSOLIDATION-ONLY); each was read from its deposited page image.
The rest of the consolidation's header names no instrument that changes the Third Schedule (the header's list of changes to the schedules was read in the pinned copy on 2026-11-11 and names no order on the Third Schedule), and its item 1 carries no tag (the excerpt's lines for item 1 carry none); all three statements are CONSOLIDATION-ONLY, and the header is not deposited.
So the latest instrument read that prints words of the Third Schedule is SH 2647 (3.7.2017), and the words of item 1(e) are as SH 2350 printed page 309 prints them.
The absence of a later instrument that touches the Third Schedule, or section 2 of the 2005 law, is not something a page shows.
The row types the last period printed in the instruments read; no instrument after the 2010 one was read, and a consolidation's tag list for section 230B, if one is relied on, is CONSOLIDATION-ONLY.
No instrument that the consolidation does not tag on the Third Schedule was read.

## 8. Fork register

- F1, the counting of the 30 months.
  The words print a start day and "to the end of 30 months from that day" and do not say whether the start day is day 1 of the months.
  Taken: both readings typed, the last day 28.3.2012 (start day is day 1) and 29.3.2012 (months counted from the next day), and each red assertion stated under each.
  Rejected: choosing one, which the pages do not do.
  The Hebrew that licenses F1 is the `ext:` line tagged `sh2232-p407` in `lb74-cross-references.l4`.
- F2, the month word of the footer of SH 2036.
  The footer prints the month word with one vav, and so does the text layer of the page; the row types what the page prints.
  Taken: the page's spelling, on the `ext:` line tagged `sh2036-p24` that begins with the words for "Book of Laws".
  Rejected: the two-vav spelling, which is not on the page.
  The date is the same either way (the Hebrew-calendar comparison is of the day and the month, 26 Cheshvan).
- F3, one yod or two in the word for "as to".
  SH 2036 prints it with one yod in paragraph (a) of section 230B and in its margin note; SH 2350 prints it with two yods in item 1(e), and so does the consolidation.
  Taken: each `ext:` line follows its own page, and the row compares dates only, not these words.
  Rejected: making the spellings agree, which would change what a page prints.
  The Hebrew that licenses F3 is the `ext:` lines tagged `sh2036-p24` (the line that begins with the number of the section and its letter) and `sh2350-p309`.
- F4, the last period printed.
  Taken: the period printed by SH 2232 section 1, as the last of the two periods read (its issue is dated after the issue of SH 2036); the module says "the last period printed" and the notes say "in the instruments read".
  Rejected: saying no later instrument extends the period, which a page cannot show (section 7).
- F5, the 60 days.
  Taken: the page prints a number of days and no calendar date, so the calendar date is NOTHING; 31.5.2012 is typed as a computation (publication day not counted), with 30.5.2012 and 1.6.2012 typed as computations of the same count with the publication day counted and with one day more.
  Rejected: typing 31.5.2012 as a printed date, or choosing among the three.
  The Hebrew that licenses F5 is the `ext:` line tagged `sh2350-p311`.
- F6, the first period.
  Taken: the words only (a delay of ten months from publication and a length of three years from the commencement day), no calendar date, and no end computed, because the assertions do not need one.
  Rejected: computing an end for it, which would need a reading of "the end of ten months from publication" that the pages do not give.
- F7, the glyphs.
  The eye cannot tell the gershayim sign from an ASCII quotation mark, or the long dash from a hyphen; the text layers compared (SH 2036 and SH 2232) use the ASCII forms, and the consolidation uses the Hebrew gershayim and the long dash.
  Taken: the typed strings (the citing words and the title of the National Insurance Law) follow the consolidation's code points, and the equality tests compare typed strings.
  Rejected: claiming that the pages' own code points were compared; only the words and numbers were (section 3).
- F8, what is typed as the citing words.
  Taken: the words of paragraph (e) between its label and its closing semicolon, with the label "(e)" in its own field.
  Rejected: typing the label and the semicolon into the string.
- F9, quotation marks and footnote numbers.
  The pages print quotation marks around the inserted texts and footnote numbers after some titles; the `ext:` lines leave both out.
- F10, "temporary provision".
  The margin notes of SH 2036 print a two-word heading for the new section; the typed descriptions render it "temporary provision" (a working translation).
- F11, the title of SH 2647.
  The deposited crop does not hold it, so no Hebrew is quoted for it and the typed description says so.
- F12, the Law's Hebrew title.
  The form in `subject.json` is the one printed in SH 2387 section 8 and SH 2647 section 10 (deposited crops) and by the consolidation; the title page of the 1969 original was not read.
- F13, the number of red assertions.
  Taken: four (R1 and R2, each under each of the two conventions), so that "false under both conventions" is four typed facts and not narration.
  Rejected: two assertions, each ranging over both conventions, which would show one failure where there are two.

## 9. Expected red

Four assertions in `lb74-tests-red.l4` fail on purpose, and `check.sh` and `encoding.json` declare four.
R1, first convention: the last period printed ends on or after 1.4.2012, the issue date of SH 2350, when the start day is day 1 of the months; the last day is 28.3.2012, which is 4 days before.
R1, second convention: the same comparison when the months are counted from the day after the start day; the last day is 29.3.2012, which is 3 days before.
R2, first convention: the last period printed ends on or after 31.5.2012, the day the commencement counts to (computed from the printed 60 days); the last day is 28.3.2012, which is 64 days before.
R2, second convention: the same comparison; the last day is 29.3.2012, which is 63 days before.
Each is false, because the printed start day and the printed number of months give a last day before the day it is compared with, and the readings module pins each comparison negated.
If a later instrument is read that prints a longer period for section 230B, the assertions it changes turn green and the declared count must go down with it.

## 10. Check numbers

Run as `L4=~/.local/bin/l4 L4_MAIN=~/.cache/l4-main/109/l4 ./check.sh`; main is build 1.6.109 (4c887e0, 2026-11-04).
Both binaries give the same four counts for every file.

| file | errors | satisfied | failed | refused | declared failed |
| --- | --- | --- | --- | --- | --- |
| `lb74-nouns.l4` | 0 | 0 | 0 | 0 | 0 |
| `lb74-cross-references.l4` | 0 | 0 | 0 | 0 | 0 |
| `lb74-tests-controls.l4` | 0 | 32 | 0 | 0 | 0 |
| `lb74-tests-readings.l4` | 0 | 74 | 0 | 0 | 0 |
| `lb74-tests-red.l4` | 4 | 0 | 4 | 0 | 4 |

The four errors are the four declared failed assertions.
The check does not see a different trace outcome, or any difference no assertion exercises; there are no traces here.
The number of `#ASSERT` lines in each test file (32, 74, 4) equals the satisfied or failed count, so no assertion was swallowed.
Mutation controls, on scratch copies run with the main build: giving the period 31 months instead of 30 turned the two R1 assertions green (the red module then shows 2 failed, 2 satisfied) and made 18 assertions of the readings module fail; dating the issue of SH 2350 on 28.3.2012 instead of 1.4.2012 turned the two R1 assertions green and made 11 assertions of the readings module fail; making SH 2387 name item 1 instead of item (8) made 4 assertions of the readings module fail (limb (b) and its neighbours); so these tests can fail, and the red ones can turn.
The two probes in the readings module (a period made up for the purpose, and a later instrument made to name item 1) are labelled as read from no page; they show that the comparison and limb (b) can say yes.
Sweeps over the whole subject folder on 2026-11-11: the exclusion pattern the row was given printed no hit (with a positive control: a two-line input holding the words of the band of SH 2232 and a near-miss printed a hit on the near-miss line only); no PDF is deposited, so the text-layer leg over deposited PDFs and the PDF scan have nothing to read; a sweep for the words the row is not to carry printed no hit.
The text-layer leg over each crop's band rectangle in the whole PDF pages printed no hit for any of the 20 bands, and the eye check of each crop (all 8 viewed) found none of the excluded words; the eye check decides for the alternatives that carry Hebrew punctuation.

## 11. What was not done, and open questions

- No instrument after SH 2232 that touches section 2 of the 2005 law was read, and none after SH 2647 that touches the Third Schedule; the pages named in section 3 as not viewed were not viewed.
- Paragraphs (b) to (d) of section 230B, and sections 9, 123, 213 and 222(d), were not read; the row types the four sections NotChecked.
- No day of effect is typed for any provision or instrument; the pages read print none for the commencement of SH 2350 and the row types the issue dates only.
- The whole-page look at about 100 dpi of each page was not done; page identity rests on the footer of each crop.
- The row says nothing about which counting convention the Law's readers use for the 30 months (fork F1).
- Open for a domain expert: how the period is read in practice, what the references of the Third Schedule are applied to, and whether a later instrument extends the period; this row does not say.

## Seat

The person aggrieved by a decision of the National Insurance Institute on their functional status, the person to whom paragraph (a) of section 230B is written; the row asks that person no question, because it records a reference (`lb74-seat.l4`).
