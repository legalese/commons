# Row il-72: Annual Leave Law, 5711-1951, a targeted record of two cross-references

**Seat file added on 25 December 2026.** `an72-seat.l4` is an adapter for the individual to whom the Law applies, an employee or an employer; the row records references and asks no question: 5 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `an72-cases-seat.l4` repeats 16 assertions of the original cases through the seat file. Not asked (45 rules whose inputs or answer a form cannot take): `Evidence section 2`, `Evidence section 3`, `Evidence section 4`, `Factories section 39`, `Factories section 40`, `Interpretation Law section 1 as printed`, `Interpretation Law section 25 as printed`, `Labour Department section 10`, `Labour Department section 10 (1)`, `Labour Department section 4 (2)`, `Labour Department section 5 (d)`, `SH 1305 touches the Interpretation Law`, `SH 1335 touches the Interpretation Law`, `SH 1481 touches the Interpretation Law`, `SH 164 section 41 repeals`, `SH 444 section 12 repeals`, `Trial on Indictment section 56`, `footnote 1 of SH 164 page 208`, `footnote 1 of SH 81 page 238`, `footnote 2 of SH 81 page 238`, `footnote 5 of SH 444 page 53`, `footnote 6 of SH 444 page 53`, `item I1: section 27(c) names sections 2, 3 and 4 of the Criminal Procedure Ordinance (Evidence)`, `item I2: section 27(a) names section 10 (1) of the Labour Department Ordinance, 1943`, `no provision the citing words name is repealed by a listed instruction`, `pointer in section 27(a): section 10 (1)`, `pointer in section 27(c): section 2`, `pointer in section 27(c): sections 3 and 4`, `some listed instruction repeals a provision that reaches the cited provision`, `the cited provision is among the printed provisions`, `the commencement of the Interpretation Law as its section 32 prints it`, `the commencement of the Law as its section 39 prints it`, `the day the repeal took effect`, `the instructions deposited here`, `the issue date of SH 81`, `the issue date the Gazette supplement prints`, `the later instruments that touch the Interpretation Law`, `the provisions printed in the Gazette text`, `the provisions the citing words name`, `the provisions the citing words name that a listed instruction repeals`, `the section number the consolidation prints in subsection (a)`, `the section number the page prints in subsection (a)`, `the section numbers of the listed provisions`, `the status of the cited provision`, `the supplement page that prints section 10 with a subsection (1)`.

Status on 2026-11-10: draft, version 0.1.0, target compiler main.
No domain expert has read this against the source.
Every claim below was checked against a deposited page image or the deposited excerpt named beside it; where it was not, it says so.
This row does not encode the Law.

## 1. What this row is

The row records two citations in section 27 of the Annual Leave Law, 5711-1951 (the Law), as typed values and tests them.
Item I1 is subsection (c) of section 27, which names section 2 of the Criminal Procedure Ordinance (Evidence) and, as "that same Ordinance", sections 3 and 4.
Section 12(2) of the law that amends the Criminal Law Ordinance (No. 24), issue date 21.1.1965, names section 4 of that Ordinance in a list of repeals.
Item I2 is subsection (a) of section 27, which points at section 10 (1) of the Labour Department Ordinance, 1943.
Section 41(1) of the Labour Inspection (Organization) Law, issue date 3.9.1954, names section 10 of that Ordinance in a list of repeals.
Beside each item the row keeps the sound references nearby: the other provisions the same instruction names, and which of them the citing words do not name.
Each item has two limbs: limb (a), the target is repealed, missing or says something else, read from an official instrument; limb (b), the citing words still read so in the latest official instrument.
The row says what the pages print.
It does not say what a repealed section provided, what replaced it, whether a reference was valid when made, how a citation should now read, whether section 25 of the Interpretation Law reaches either citation, or what a court would do.
The English titles are working translations, not enacted titles.
Numbers and letters of sections are typed in Latin letters (subsection (d) is dalet; "and-" is the prefix vav with maqaf); the Hebrew is on the quotation lines.

## 2. Seat

The seat is the individual to whom the Law applies, an employee or an employer.
The row asks that individual no question, because it records references: there is no input to ask for and no `@export`.

## 3. Source, and how each quotation was made

The working text is the Hebrew Wikisource consolidation of the Law, revision 3037796, last edited 2026-08-03T07:30:19Z.
Only an excerpt of it is deposited, `../../registers/source-bundle/annual-leave-law-5711-1951.he.wiki.excerpt.txt`: 3 whole lines of the page (the heading line of section 27, subsection (a) and subsection (c)), with a header that gives the revision id, its timestamp, the whole page's size and sha256, and the line numbers copied (176, 177 and 180).
The whole page is 39365 bytes and its sha256 is fd23af5a7e6d7120df346df39245bbc7b54ac68286a1ad795f52fe83d8c5493f; the sha256 of the excerpt is in `SOURCES.json` there.
The consolidation is unofficial, so every statement about the Law's present words that rests only on it is labelled CONSOLIDATION-ONLY.
The consolidation's subsection (a) line prints section 4(1) where the page prints section 10 (1), and differs from the page in no other word; its link targets (to a section of the 1954 Law and to sections of the Ordinance) are the editors' and are not carried by the row.
The heading line of section 27 carries no amendment tag in the consolidation (CONSOLIDATION-ONLY).

The official instruments are four issues of Sefer HaChukim (SH) and one supplement of the Palestine Gazette, from the Knesset's site.
Only the lines the row reads are deposited, as thirteen cropped images in `../../registers/source-bundle/pages/`; no full page is deposited, and the whole files are not in the bundle.
`SOURCES.json` there gives the URL, retrieval time, sha256 and size of each whole file (recomputed with `shasum -a 256` and `stat -f %z` on 2026-11-10) and of each deposit.
No PDF is deposited, so there is no PDF to scan with `pdfscan.py` and no `pdftotext` to run over a deposit.

| deposit | instrument | printed page (PDF page of the whole file) | what is on it |
| --- | --- | --- | --- |
| `sh81-p238-s27.png` | SH 81, issue date 11.7.1951, the Law as made | 238 (5) | one band with section 27 whole (subsections (a), (b), (c)) and its margin note; one band with footnotes 1 and 2 and the footer line |
| `sh81-p234-title.png` | SH 81 | 234 (1) | the Law's number in the issue, its title as printed, the heading of the first chapter; the footer line |
| `sh81-p240-s39.png` | SH 81 | 240 (7) | section 39 with its margin note; the footer line |
| `sh444-p53-s12.png` | SH 444, issue date 21.1.1965, the law that amends the Criminal Law Ordinance (No. 24) | 53 (3) | section 12 with its margin note and both items, and the signature block that follows; footnotes 5 and 6; the footer line |
| `sh444-p51-title.png` | SH 444 | 51 (1) | the title of the amending law; the footer line |
| `sh164-p208-s41.png` | SH 164, issue date 3.9.1954, the Labour Inspection (Organization) Law | 208 (7) | section 41 with its margin note and both items; footnote 1; the footer line |
| `sh164-p202-title.png` | SH 164 | 202 (1) | the Law's number in the issue, its title as printed, the heading of the first chapter; the footer line |
| `sh164-p209-s42-43.png` | SH 164 | 209 (8) | sections 42 and 43 and the signature block that follows; the footer line |
| `pg1250s1-p3-s10.png` | Palestine Gazette no. 1250, Supplement no. 1, 15.2.1943, the Labour Department Ordinance | supplement page 3 (3) | the header line of the page; the margin note and the opening words of section 10(1) |
| `pg1250s1-p1-title.png` | Palestine Gazette no. 1250, Supplement no. 1 | supplement page 1 (1) | the heading of the supplement; the Ordinance's title and number and its section 1 |
| `sh1030-p305-s25.png` | SH 1030, issue date 15.6.1981, the Interpretation Law | 305 (4) | section 25 with its margin note; the footer line |
| `sh1030-p302-s1.png` | SH 1030 | 302 (1) | the title, the heading of the first chapter, section 1 with its margin note; the footer line |
| `sh1030-p306-s31-32.png` | SH 1030 | 306 (5) | sections 31 and 32 with their margin notes; the footer line |

For SH 81 the printed page is the PDF page plus 233, for SH 444 plus 50, for SH 164 plus 201, for SH 1030 plus 301, and for the Gazette supplement the supplement page is the PDF page; each was checked by rendering the page before cropping, and the footer of each crop prints the printed number (the Gazette page prints its number in its header line).
Every crop was viewed with the Read tool after it was composed, and what each band holds is in the table above.
The footer of the SH 164 page 209 deposit prints an ink blot over the middle digit of the issue number; its date, 3.9.1954, and the sequence of pages 208 and 209 identify the page.
Each Hebrew date a footer prints, with its Gregorian date, was run through the Hebrew-calendar routine after a control (30 Kislev 5785 is 2024-12-31): 7 Tammuz 5711 is 11.7.1951, 5 Elul 5714 is 3.9.1954, 18 Shvat 5725 is 21.1.1965, 13 Sivan 5741 is 15.6.1981, 1 Tishri 5712 is 1.10.1951 (section 39), and 3 Tishri 5742 is 1.10.1981 (section 32 of the Interpretation Law); all agree.

Quotation lines in the modules are of three kinds.
A `src:N` line is expanded by `tools/srcquote.py` from the excerpt, and N is the line number in the whole page, which the excerpt's header lists; `python3 -I tools/srcquote.py --check <excerpt> *.l4` exits 0.
An `ext:[tag]` line quotes the Hebrew read from the deposited image named by the tag (shNNN-pPPP is SH issue NNN, printed page PPP; pg1250s1-pN is page N of the Gazette supplement).
A `tr:[tag] | LATIN` line gives the Latin form of words quoted above it, and `python3 -I tools/translit.py *.l4` exits 0 (8 lines checked): the Latin must occur in the transliteration of the quoted Hebrew and as a string literal in the code.
Three of those lines bind a whole number or a pair of numbers only weakly (the single numbers 2, 4 and 56 occur in any line of the same tag); the others bind the words they quote ("3 and-4", "10 (1)", "4 (2), 5 (d) and-10", "39 and-40", and the aid's "4(1)" against line 177).
`python3 -I tools/hebcheck.py <excerpt> *.l4 NOTES.md` exits 0: every run of Hebrew outside a quotation line is in the excerpt, so the Hebrew in this file is on quotation lines only.
The Hebrew of the 41 `ext:` lines was also compared, by script, with an independently typed reading of the same pages: 39 lines match word for word, and the other two (section 39 of the Law and section 31 of the Interpretation Law) differ only by the section number printed before the words, which the crops show.

The text layers of these old printed pages hold their lines in reversed letter order and misread some letters, so the Hebrew of every `ext:` line was read from the image.
Compared with the text layer, as the numbers in the lines of each band: every section number, subsection number and footnote numeral typed in the modules occurs in the layer's lines at the position of its band (the number 1943 after section 27(a) is glued to its footnote mark in the layer); the layer also carries the two spellings of the Ordinance's title as the pages print them (the page of 1951 without a yod after the tsade, the page of 1965 with one).
Not the same: in section 27(a) the layer prints a bet where the image reads the kaf of the word for "as the powers of"; the image decides.
Not compared with any text layer: every footer line (a footer is in no text layer), the header line and the heading of the Gazette supplement, and every Hebrew letter outside the numbers (letters were not compared with the layer, which misreads some).

## 4. Files

| file | what it holds |
| --- | --- |
| `an72-nouns.l4` | an ordinance as the pages identify it, a reference to a provision as a (section, subsection or NOTHING) pair, a pointer, a citation, a repealing instruction, the places the footnotes name, the page facts of the Interpretation Law, and the questions asked of them |
| `an72-cross-references.l4` | the provisions the citing words name and the provisions the two instructions repeal, the two instructions, the two items, the footnotes, the Law's own dates and the Interpretation Law's page facts, each beside its quotation lines |
| `an72-tests-controls.l4` | 19 assertions that pass: the sound references kept beside the defects |
| `an72-tests-readings.l4` | 56 assertions that pass: the provisions each citation names, their statuses, the matching rule, the words of each pointer, both limbs and how each was read, the dates, the footnotes, the Interpretation Law's page facts |
| `an72-tests-red.l4` | 2 assertions that fail on purpose, one per item, declared in `check.sh` and `encoding.json` |
| `tools/` | `hebcheck.py` and `srcquote.py` copied unchanged from row il-67, and `translit.py` copied unchanged from row il-70 |

## 5. Coverage

| provision | status |
| --- | --- |
| section 27(c), the subsection that names section 2 and sections 3 and 4 of the Criminal Procedure Ordinance (Evidence) | encoded as item I1 |
| section 27(a), the subsection that points at section 10 (1) of the Labour Department Ordinance, 1943 | encoded as item I2 |
| sections 2, 3 and 4 of the Criminal Procedure Ordinance (Evidence) | typed as references; section 4 is read as named by SH 444 section 12(2); sections 2 and 3 are `NotChecked`: the repeal names neither and this row does not read them |
| sections 4 (2), 5 (d) and 10 of the Labour Department Ordinance, 1943, and sections 39 and 40 of the Factories Ordinance, 1946 | typed as references named by SH 164 section 41, each only as the pair (section, subsection or NOTHING) the page prints; section 10 with a subsection (1) is read as printed in the Gazette text |
| section 56 of the Criminal Procedure Ordinance (Trial on Indictment) | typed as a reference named by SH 444 section 12(1), as a control: section 27(c) does not name it |
| sections 1, 25, 31 and 32 of the Interpretation Law | page facts only: what they print and on which pages; no assertion evaluates section 25 |
| section 27(b) | out of scope: it is the subsection that (c) refers to for the protocol, and it is not a citation of another instrument; its two sentences are not typed |
| section 39 of the Law | read for the Law's own commencement only |
| the rest of the Law, and anything made under it | out of scope: this row records two references and does not encode the Law; no other section was read as a rule, and an encoding of the Law would need its own coverage table, a seat layer with questions for an employee or an employer, and tests written from the whole text |

## 6. Answer tables

"Official" means read from a deposited page image; "CO" means CONSOLIDATION-ONLY.
Pages are printed pages.

| item | the citing words say | the target says | does the target exist | limb (a) | limb (b) | page read |
| --- | --- | --- | --- | --- | --- | --- |
| I1, section 27(c) | section 2 of the Criminal Procedure Ordinance (Evidence), and "sections 3 and 4 of that Ordinance" | SH 444 section 12(2): "section 4 of the Criminal Procedure Ordinance (Evidence)" under the word for "repealed"; footnote 6 of SH 444 and footnote 2 of SH 81 name the same place in the Laws of Palestine (volume 1, chapter 34, page 439) | section 4: no, as the instruments read give it; sections 2 and 3: not checked | holds, official (SH 444 p. 53); the consolidation prints subsection (c) in the same words (CO) | holds on the instruments read: the citing words are as printed in 1951 on SH 81 p. 238, and no instruction in the table of section 7 names section 27 | SH 81 p. 238; SH 444 p. 53 |
| I2, section 27(a) | section 10 (1) of the Labour Department Ordinance, 1943 | SH 164 section 41(1): "sections 4 (2), 5 (d) and 10 of the Labour Department Ordinance, 1943" under the word for "repealed"; the Gazette prints a section 10 with a subsection (1) | section 10 (1): no, as the instruments read give it; it was printed in 1943 | holds, official (SH 164 p. 208; Gazette supplement p. 3); the consolidation prints "4(1)" in place of "10 (1)" (CO) | holds on the instruments read, as I1 | SH 81 p. 238; SH 164 p. 208; Gazette supplement p. 3 |

| control | what it shows | result |
| --- | --- | --- |
| I1: section 12(1) of SH 444 | repeals section 56 of an ordinance with a different title, which section 27(c) does not name | passes: the test tells the two ordinances apart |
| I1: sections 2 and 3 | not named by section 12 | passes: the test does not flag a section the instrument does not repeal |
| I1: footnotes | footnote 2 of SH 81 and footnote 6 of SH 444 name the same place; footnote 5 of SH 444 (volume 1, chapter 36, page 446) names another | passes |
| I2: section 10 with a subsection (1) | printed in the Gazette text of 1943 | passes: the cited provision existed when cited |
| I2: sections 4 (2) and 5 (d) | also named by section 41(1), not named by section 27(a) | passes: the test counts only what the citing words name |
| I2: section 41(2) | names sections of a different ordinance, the Factories Ordinance, 1946 | passes |
| both: dates | the issue date 11.7.1951 is earlier than 21.1.1965 and than 3.9.1954 | passes |

The row records the issue date each footer prints, as "issue date", and nothing about the day a repeal took effect: neither repealing instruction prints a commencement section on the pages deposited, so the commencement of each is typed NOTHING, and `the day the repeal took effect` answers NOTHING.
The Law's own commencement, typed from its section 39, is 1.10.1951.

## 7. The instruments that touch the Law

The table lists the Law as made and the 17 instruments that carry an instruction on it, one line each, with the sections the instruction names.
None of the 17 carries an instruction that names section 27.
The sections the instructions name are 1, 3, 4, 5, 6, 10, 14, 15, 30, 32 and 35, and the Schedule; the general replacement of 2014 names no section of the Law, and its Schedule item names section 37 only as an exception.
None of these instruments is deposited, so the statement that none names section 27 is a record of the table, not something this bundle lets a reader check; `limb (b) was read` says so.
The instrument list is the header box of the consolidation (CONSOLIDATION-ONLY); an instrument outside it that amended section 27 is not excluded by anything in this table.
The latest instrument in the list is SH 3554 (issue date 20.7.2026), which adds Schedule item 9.
Dates are the issue dates the footers print, not commencement dates.

| instrument | issue date | printed page | what its instruction on the Law names |
| --- | --- | --- | --- |
| SH 81, the Law as made | 11.7.1951 | 234 to 240 | section 27 on p. 238, quoted in items I1 and I2; section 39 on p. 240 |
| SH 231 | 18.7.1957 | 134 | section 35(a) |
| SH 461, Amendment 2 | 22.7.1965 | 214 | sections 3(a) and 15 |
| SH 504, Amendment 3 | 3.8.1967 | 100 | sections 3(a) and 10(c) |
| SH 553, the Labour Court Law | 27.3.1969 | 78 and 79 | its section 11 names section 14(b) of the Law; its Second Schedule lists the Law by name |
| SH 795, the Emergency Labour Service Law (Amendment 2) | 5.2.1976 | 96 | its section 7 names section 4(b) |
| SH 1319, the Labour Court Law (Amendment 18) | 14.6.1990 | 151 | its section 9 names section 30 |
| SH 1821, Amendment 7 | 7.1.2002 | 95 | section 6 |
| SH 1986, Amendment 8 | 3.3.2005 | 224 and 225 | section 1; its sections 2 and 3 are commencement and transitional (its section 3(b) names a section 27 of another law, not of this Law) |
| SH 2069, Amendment 9 | 7.11.2006 | 10 | section 32 |
| SH 2152, the Reserve Service Law | 16.4.2008 | 514 | its section 37 names sections 4(b)(1) and 5(a)(1) |
| SH 2240, Amendment 11 | 31.5.2010 | 510 | section 6; adds the Schedule; commencement |
| SH 2406, Amendment 12 | 6.8.2013 | 205 | adds Schedule item 1A |
| SH 2456, Amendment 13 | 18.6.2014 | 575 | adds Schedule item 8 |
| SH 2459, the Law for the Replacement of the Term for Employer | 15.7.2014 | 600 to 603 | a general replacement in the laws of its Schedule; Schedule item 4 names the Law, with an exception that names section 37; no section of the Law is named |
| SH 2531, Amendment 15 | 16.2.2016 | 574 | section 3(a); commencement and a temporary provision |
| SH 2569, the Women's Employment Law (Amendment 55) | 28.7.2016 | 1093 | its section 7 names section 5(a)(3) |
| SH 3554, Amendment 17 | 20.7.2026 | 820 | adds Schedule item 9 |

Amendment numbers are printed in the titles of SH 461 (2), SH 504 (3), SH 1821 (7), SH 1986 (8), SH 2069 (9), SH 2240 (11), SH 2406 (12), SH 2456 (13), SH 2531 (15) and SH 3554 (17), in a margin note of SH 2152 (10), and in the issue index of SH 2569 (16); the instruments of 1957, 1969, 1976 and 1990 and the replacement law print no number, and the numbers 1, 4, 5, 6 and 14 are not printed on any page named here.
That the two sets coincide is an observation, not a page fact.
The footnotes of SH 2531 p. 574 and SH 3554 p. 820 each name the page of the previous instrument in this list (SH 2459 p. 603 and SH 2569 p. 1093); the footnotes of the other instruments are not recorded here.

## 8. The Interpretation Law, section 25 and section 1: page facts only

Both items rest on the same rule, so it is stated once.
The row records that section 25 of the Interpretation Law (SH 1030, issue date 15.6.1981, printed page 305, margin note of the section on the crop) and section 1 (printed page 302) print the words on the quotation lines of `an72-cross-references.l4`, and that section 32 (printed page 306) prints 1 October 1981 as its commencement.
It does not say whether section 25 reaches either citation, and no assertion evaluates it: the two red assertions test the provisions the citing words name against the instruments deposited here.
Three later instruments touch the Interpretation Law, and each is named in a table that records the sections it names (CONSOLIDATION-ONLY for the list; none is deposited): SH 1305 (issue date 14.2.1990, page 90) names section 3; SH 1335 (issue date 21.12.1990, page 30) names section 3; SH 1481 (issue date 23.8.1994, page 358) names sections 1, 3 and 22, and its item for section 1 inserts words into that section, which the row does not carry.
None of the three names section 25, and the consolidation of the Interpretation Law carries no tag on its section 25 (CONSOLIDATION-ONLY).

## 9. Fork register

- F1, which sections section 27(c) names.
  Taken: sections 2, 3 and 4 of the Ordinance: section 2 by its number with the Ordinance's title, and sections 3 and 4 by their numbers with the words for "that same Ordinance" (the Ordinance named earlier in the sentence).
  Rejected: counting only sections 3 and 4, as the item's label does; under either reading one named section is repealed, section 4, so the failing count is the same.
  The Hebrew that licenses it:

```
-- ext:[sh81-p238] | (ג) דין פרוטוקול שנרשם בהתאם לסעיף קטן (ב) כדין הודעה שנרשמה בהתאם לסעיף 2 לפקודת הפרוצדורה הפלילית (עדות), והסעיפים 3 ו־4 לאותה פקודה חלים עליו.
```

- F2, how the Ordinance in I1 is identified.
  Taken: by a constructor (`Criminal Procedure Ordinance (Evidence)`) and by the footnote each page prints for it, volume 1, chapter 34, page 439, on both SH 81 p. 238 and SH 444 p. 53.
  Rejected: identifying it by the spelling of its title, because the page of 1951 and the page of 1965 spell the title differently; each is typed as its page prints it.

```
-- ext:[sh81-p238] | ... לפקודת הפרוצדורה הפלילית (עדות) ...
-- ext:[sh444-p53] | (2) סעיף 4 לפקודת הפרוצידורה הפלילית (עדות).
```

- F3, the numerals of the footnotes.
  Taken: alef with geresh is 1 (volume), lamed-dalet is 30 + 4 = 34 and lamed-vav is 30 + 6 = 36 (chapter), and the page numbers are digits; computed by a one-off script and not by a tool in this folder.
  Rejected: none.
- F4, how a repeal of a whole section meets a citation of a subsection.
  Taken: a repeal of the whole of section N reaches a citation of N (k); the repeals of 4 (2) and 5 (d) reach only those subsections; the two sides are typed as (section, subsection or NOTHING) pairs and compared on the section when the repealed subsection is NOTHING.
  Rejected: string equality of "10" and "10 (1)", which would not reach.
  Not exercised by either item: a repeal of one subsection against a citation of the whole section.
- F5, what "repealed by an instrument deposited here" means.
  Taken: a provision is repealed if an instruction deposited here names it in a list of repeals; the row says nothing of the day the repeal took effect.
  Rejected: reading the printed date of the issue as the day of effect.
- F6, the commencement of the two repealing instructions.
  Taken: NOTHING; the signatures follow section 12 on SH 444 p. 53 and section 43 on SH 164 p. 209, and no deposited page prints a commencement section.
  Pages 52 of SH 444 and 203 to 207 of SH 164 are not deposited, so the row reads no commencement from them; the answer NOTHING says only that no deposited page gives one.
  Rejected: typing the issue date as a day of effect.
- F7, the Law's own commencement.
  Taken: JUST 1.10.1951 from section 39 (the crop of SH 81 p. 240); the adoption dates printed in the footnotes of the title pages are not typed.
  Rejected: reading 11.7.1951 as the commencement.
- F8, the number in subsection (a).
  Taken: the page prints 10 (1) with a space before the bracket; the consolidation prints 4(1).
  The page decides; the difference is recorded as two typed strings and a test that they differ.
  Rejected: treating the aid's number as the citing words.

```
-- ext:[sh81-p238] | 27. (א) סמכויותיו של מפקח עבודה, ביחס לכל מקום שיש לו יסוד להניח כי עובד בו עובד, הן כסמכויותיו של מפקח לפי סעיף 10 (1) לפקודת מחלקת העבודה, 1943.
```

- F9, the two footnotes that name the Gazette.
  The footnote of SH 81 p. 238 names Gazette no. 1250, Supplement 1, page 1; the footnote of SH 164 p. 208 names the same Gazette number and supplement, page 2.
  The row types both pages and a test that the issue and supplement agree; it does not say which page is meant, and it types no claim about where the Ordinance's section 10 stands beyond the deposit: supplement page 1 prints the Ordinance's title and section 1, and supplement page 3 prints a section 10 with a subsection (1).
- F10, the 1954 Law's section 3.
  The page of SH 164 does not print a pointer from section 41(1) to any other section; the consolidation's link from the section 27(a) line to a section of the 1954 Law is the editors' (CONSOLIDATION-ONLY) and the row does not carry it.
- F11, whether any instrument outside the header list amended section 27.
  Not established: the list and the tag on the heading line are CONSOLIDATION-ONLY; the table of section 7 is the whole of what the row records about it.
- F12, the letters.
  The pages print a long dash in the titles and in section 41 of SH 164, and a space between 10 and the bracket in section 27(a); the `ext:` lines copy these as the pages print them.
  Subsection letters and numbers are typed as the Latin forms the `tr:` lines bind: the letter dalet in brackets is "(d)", and the prefix vav with maqaf before a number is "and-".
- F13, the word for the Ordinance in brackets in section 12(1).
  The working translation of the words in brackets after the Ordinance's name in SH 444 section 12(1) is "Trial on Indictment"; the Hebrew is on the quotation line in section 3 of `an72-cross-references.l4`.

## 10. Expected red

Two assertions in `an72-tests-red.l4` fail on purpose, and `check.sh` and `encoding.json` declare two.
I1: no section of the Criminal Procedure Ordinance (Evidence) that section 27(c) names is repealed by an instrument deposited here; false, because section 4 is named by SH 444 section 12(2).
I2: no provision of the Labour Department Ordinance that section 27(a) names is repealed by an instrument deposited here; false, because section 10 is named by SH 164 section 41(1) as a whole, which reaches 10 (1).
If a later instrument changes one of these, its assertion turns green and the declared count must go down with it.

## 11. Check numbers

Run as `L4=~/.local/bin/l4 L4_MAIN=~/.cache/l4-main/109/l4 ./check.sh`; main is build 1.6.109 (4c887e0, 2026-11-04).
Both binaries give the same four counts for every file.

| file | errors | satisfied | failed | refused | declared failed | main errors | main satisfied | main failed | main refused |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `an72-nouns.l4` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `an72-cross-references.l4` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `an72-tests-controls.l4` | 0 | 19 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| `an72-tests-readings.l4` | 0 | 56 | 0 | 0 | 0 | 0 | 56 | 0 | 0 |
| `an72-tests-red.l4` | 2 | 0 | 2 | 0 | 2 | 2 | 0 | 2 | 0 |

The two errors are the two declared failed assertions.
The check does not see a different trace outcome, or any difference no assertion exercises; there are no traces here.
Mutation control, on scratch copies run with the stable binary only: dropping section 4 from the list SH 444 section 12 repeals turned four readings assertions red and made the I1 red assertion pass; replacing it in that list with a section 4 of the other Criminal Procedure Ordinance (Trial on Indictment), leaving the citation as it was, turned three readings assertions red and made the I1 red assertion pass, so the test tells the two ordinances apart; giving section 10 of the Labour Department Ordinance the subsection "2" instead of the whole section turned four readings assertions red and made the I2 red assertion pass, so the subsection matching rule works in both directions; the controls module stayed at 19 satisfied in all three, because no control asserts the repealed provisions themselves.
So these tests can fail and the red ones can turn.

## 12. What was not done, and open questions

- The 17 instruments of section 7, the three later instruments of section 8 and the pages 52 of SH 444 and 203 to 207 of SH 164 are not deposited; what section 7 and section 8 say about them is a record of a table.
- The text of section 4 of the Criminal Procedure Ordinance (Evidence) before its repeal, and the rest of section 10 of the Labour Department Ordinance, are not read: the row does not say what they provided.
- Sections 2 and 3 of the Criminal Procedure Ordinance (Evidence) are not read; their status is `NotChecked`.
- Whether any instrument outside the header list of the Law, or outside the three listed for the Interpretation Law, touches section 27 or section 25 is not established.
- Open for a domain expert: whether either citation is applied in practice as written, and how; this row does not say.

## Seat

The individual to whom the Law applies, an employee or an employer; the row records references and asks no question (`an72-seat.l4`).
