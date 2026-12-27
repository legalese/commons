# Row il-70: Purchase Tax (Goods and Services) Law, 5712-1952, a targeted record of two cross-references

**Seat file added on 25 December 2026.** `pc70-seat.l4` is an adapter for the dealer or importer to whom the list of Customs Ordinance provisions (I1) or of Value Added Tax Law provisions (I2) is applied for the purchase tax; the row asks that individual no question, because it records references: 9 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `pc70-cases-seat.l4` repeats 19 assertions of the original cases through the seat file. Not asked (23 rules whose inputs or answer a form cannot take): `Customs Ordinance section 128`, `Customs Ordinance section 170`, `Customs Ordinance section 171`, `Customs Ordinance section 239A`, `Customs Ordinance section 239B`, `Purchase Tax Law section 29C`, `Purchase Tax Law section 29D`, `Value Added Tax Law section 144A`, `how many provisions the row checked in the list are repealed`, `item I1: section 29C cites sections 128, 170 and 171 of the Customs Ordinance`, `item I1: the replay step of the 1995 instruction`, `item I2: replay step 1, the 1987 instruction`, `item I2: replay step 2, the 2002 instruction`, `item I2: replay step 3, the 2014 instruction`, `item I2: section 29D cites section 144A of the Value Added Tax Law`, `no provision the row checked in the list is repealed`, `the 1986 list of section 29C as SH 1195 prints it`, `the 1986 list of section 29D as SH 1195 prints it`, `the 1987 instruction on section 29D`, `the 1995 instruction on section 29C`, `the 2002 instruction on section 29D`, `the 2014 instruction on section 29D`, `the tokens of the list of section 29D as first printed`.

Status on 2026-11-10: draft, version 0.1.0, target compiler main.
No domain expert has read this against the source.
Every claim below was checked against a deposited page image or the deposited excerpt named beside it; where it was not, it says so.
This row does not encode the Law.
The English title is a working translation of the Hebrew title the amending instruments print.

## 1. What this row is

The row records two items of the Law (the Purchase Tax (Goods and Services) Law, 5712-1952, "the Law") as typed values and tests them.
Item I1 is section 29C, which lists sections of the Customs Ordinance (sections 128, 170 and 171 among them).
SH 1195 (24.8.1986) added section 29C, and item 23 of SH 1533 (19.7.1995) replaces the last words of its list; the list still names sections 128, 170 and 171.
SH 1533 repeals section 128 in item 17 of the Customs Ordinance (Amendment No. 12) Law, and sections 170 and 171 in item 21(2) of the Customs Agents (Amendment) Law, both printed in the same issue.
Item I2 is section 29D, which lists section 144A of the Value Added Tax Law (and other sections).
SH 1195 added section 29D too; SH 1497 (28.12.1994) repeals section 144A in paragraph (15) of item 11; instructions of 1987, 2002 and 2014 edit the list of section 29D, and none of them removes section 144A.
Each item has two limbs: limb (a), the target is repealed, missing or says something else, read from an official instrument; limb (b), the citing words still read so in the latest official instrument read.
Section letters are written in Latin letters for the Hebrew letters the Law uses (29C is 29 gimel; 144A is 144 alef; 239B is 239 bet; (b) and (c) are the bracketed bet and gimel).
In the typed lists, `and-` stands for the prefix vav with maqaf and `to` for the word between two numbers that means "up to" (section 3 says how this was checked).

## 2. Seat

The seat is the dealer or importer to whom the list of Customs Ordinance provisions (I1) or of Value Added Tax Law provisions (I2) is applied for the purchase tax.
The row asks that individual no question, because it records references: there is no input to ask for and no `@export`.

## 3. Source, and how each quotation was made

The working text is the Hebrew Wikisource consolidation of the Law, revision 3083115, last edited 2026-09-15T07:30:27Z.
Only an excerpt of it is deposited, `../../registers/source-bundle/purchase-tax-goods-and-services-law-5712-1952.he.wiki.excerpt.txt`: 4 whole lines of the page (the heading line and text line of section 29C, and the heading line and text line of section 29D), with a header that gives the revision id, its timestamp, the whole page's size and sha256, and the line numbers copied.
The whole page is 109381 bytes and its sha256 is e74b12edc2c14409953e549101d20fc5bc7857ab4cd24a0e995d31b6dd2b8094 (recomputed with `shasum -a 256` and `stat -f %z` on 2026-11-10); the sha256 of the excerpt is bb9f93ffd31826ebf6d4215279771222d70d75012056dc9634dd6aee237ccd37, 2931 bytes, and it is in `SOURCES.json` there.
The consolidation is unofficial, so every statement about the Law's present words that rests only on it is labelled CONSOLIDATION-ONLY.
The headings of its sections 29C and 29D name the years of the amending instruments (two for 29C, four for 29D); that tag list is CONSOLIDATION-ONLY, and it is the only evidence this row has for the absence of an instrument later than the ones read.

The official instruments are six issues of Sefer HaChukim (SH) from the Knesset's site, seven files because SH 1533 prints two of the instruments this row reads.
Only the lines the row reads are deposited, as fourteen cropped images in `../../registers/source-bundle/pages/`; no full page is deposited, and the whole files are not in the bundle.
`SOURCES.json` there gives the URL, retrieval time, sha256 and size of each whole file and of each deposit, recomputed on 2026-11-10 (23 entries, 0 differ).

| deposit | instrument | printed page (PDF page of the whole file) | what is on it |
| --- | --- | --- | --- |
| `sh1195-p274-item44-law.png` | SH 1195, 24.8.1986 | 274 (11) | the first line of item 44, which carries the Law's title as the instrument prints it; the footer line |
| `sh1195-p275-ss29g-29d.png` | SH 1195 | 275 (12) | the instruction "(3)" that puts the new sections after section 29B; sections 29C and 29D whole, with their margin notes; the footer line |
| `sh1223-p158-title.png` | SH 1223, 13.8.1987 | 158 (1) | the title lines of the instrument whose item 7 is on the next page; the footer line |
| `sh1223-p159-item7-1.png` | SH 1223 | 159 (2) | the opening lines of item 7 with its margin note, and paragraph (1) of item 7; the footer line |
| `sh1497-p66-title.png` | SH 1497, 28.12.1994 | 66 (1) | the title lines; the footer line |
| `sh1497-p69-chapter-d-item11.png` | SH 1497 | 69 (4) | the heading of the chapter that holds item 11, the first line of item 11 with its margin note, and the first line of its paragraph (1); the footer line |
| `sh1497-p71-item15-144a.png` | SH 1497 | 71 (6) | paragraph (15) of item 11; the footer line |
| `sh1497-p72-end-of-item11.png` | SH 1497 | 72 (7) | paragraph (16), the last of item 11; the footer line |
| `sh1533-p353-title-customs12.png` | SH 1533, 19.7.1995, Customs Ordinance (Amendment No. 12) Law | 353 (1 of 3) | the title and the first line of item 1; the footer line |
| `sh1533-p355-items17-22-23.png` | SH 1533, same instrument | 355 (3 of 3) | item 17; items 22 and 23 whole; the footer line |
| `sh1533-p356-title-agents.png` | SH 1533, Customs Agents (Amendment) Law | 356 (1 of 5) | the title; the footer line |
| `sh1533-p360-item21.png` | SH 1533, same instrument | 360 (5 of 5) | item 21, both paragraphs; the footer line |
| `sh1854-p465-item26.png` | SH 1854, 27.6.2002 | 465 (6) | item 26; the footer line |
| `sh2458-p592-item6-2.png` | SH 2458, 15.7.2014 | 592 (3) | the first line of item 6, and paragraph (2); the footer line |

The two instruments of SH 1533 are the Customs Ordinance (Amendment No. 12) Law and the Customs Agents (Amendment) Law; these English names are working translations of their printed titles.
The printed page is the PDF page plus 263 for SH 1195, 157 for SH 1223, 65 for SH 1497, 352 for the Customs Ordinance (Amendment No. 12) Law, 355 for the Customs Agents (Amendment) Law, 459 for SH 1854 and 589 for SH 2458.
Each was checked by rendering the page, and the footer of each crop prints the printed page number and the issue number and date.
Every crop was viewed with the Read tool after it was composed; what each band holds is in the table above.
The crops are 300 dpi renders; the first line of item 7 of SH 1223 was read again at 500 dpi, and the instruction lines of SH 1854 item 26, SH 2458 item 6(2) and SH 1223 item 7(1) at 400 dpi.

Titles of the instruments, as printed (the lines are in the format of the modules' quotation lines, which `tools/hebcheck.py` skips):

```text
-- ext:[sh1223-p158] | חוק לתיקון פקודת מס הכנסה (מס' 75 – השכרת דירה למגורים), התשמ״ז–1987
-- ext:[sh1497-p66] | חוק יישום ההסכם בדבר רצועת עזה ואזור יריחו (הסדרים כלכליים והוראות שונות) (תיקוני חקיקה), התשנ״ה–1994
-- ext:[sh1533-p353] | חוק לתיקון פקודת המכס (מס' 12), התשנ״ה–1995
-- ext:[sh1533-p356] | חוק סוכני המכס (תיקון), התשנ״ה–1995
```

Quotation lines in the modules are of three kinds.
A `src:N` line is expanded by `tools/srcquote.py` from the excerpt, and N is the line number in the whole page, which the excerpt's header lists; `python3 -I tools/srcquote.py --check <excerpt> *.l4` exits 0.
An `ext:[shNNNN-pPPP]` line quotes the Hebrew read from the deposited image of issue NNNN, printed page PPP, and may be skipped by `tools/hebcheck.py` only because it is a quotation line.
A `tr:[tag] | LATIN` line gives the Latin form of words quoted on the lines above it, and `tools/translit.py` checks it: the Latin must occur in the transliteration of the quoted Hebrew (by the four rules in that file: `and-`, `to`, the letters A to D after a digit, the letters (a) to (d) in brackets), and must occur as a string literal in the code; `python3 -I tools/translit.py *.l4` exits 0.
`python3 -I tools/hebcheck.py <excerpt> *.l4 NOTES.md` exits 0: every run of Hebrew outside a quotation line is in the excerpt, and this file carries Hebrew only on the quotation lines above.
No consolidation other than the Law's is quoted, so `tools/extquote.py` of row il-45 is not used here.

The Hebrew of every `ext:` line was read from the deposited image, and then compared with the text layer of the PDF page as a bag of words (the word order of these layers is partly reversed or scrambled, so only the words and numbers could be compared).
Found in the layer: the words and numbers of every line, except the following.
The footer lines are in no text layer, so every footer was read from the image only.
The first line of item 26 of SH 1854 has a garbled layer (digits and words out of place); it was read from the image at 400 dpi.
Some tokens the layer glues or splits (231C, 144A, 162B, 128 and other numbers of the list in section 29C, whose layer order is scrambled) were found by reading the layer's lines by eye, and agree.
In section 29C and in section 29D the page prints a space between the number and the bracketed letter (39 (b), 105 (c)); the typed strings and the `ext:` lines follow the page, and the consolidation's lines have no space (fork F8).
The commas inside the two pairs of quotation marks of SH 2458 item 6(2) are on the image at 400 dpi and in the text layer (fork F3).

What was read and is not deposited: item 22 of the Customs Agents (Amendment) Law (printed page 360, at 300 dpi); all 19 pages of SH 1497, all 3 pages of the Customs Ordinance (Amendment No. 12) Law and all 5 pages of the Customs Agents (Amendment) Law, each at about 100 dpi, for the structure of the instrument and for an item headed with the word for commencement; printed pages 274 and 275 of SH 1195 and 159 of SH 1223 and 465 of SH 1854 and 592 of SH 2458 at about 100 dpi, beyond the deposited bands.
Not viewed: printed page 160 of SH 1223, printed pages 460 to 464 and 466 of SH 1854, and printed pages 590, 591 and 593 of SH 2458.

## 4. Files

| file | what it holds |
| --- | --- |
| `pc70-nouns.l4` | the status of a provision as the instruments read give it, a provision, an instruction of an amending instrument, a step of the literal replay, a citation of a list, and the questions asked of them |
| `pc70-cross-references.l4` | the provisions the row checked and their statuses, the instructions, the replay steps, and the two items, each beside its quotation lines |
| `pc70-tests-controls.l4` | 30 assertions that pass: the sections added beside the cited ones, the numbers not read (each typed NotChecked), and the sections the later instructions edit |
| `pc70-tests-readings.l4` | 82 assertions that pass: statuses, issue dates, the instructions, the literal replay and its tokens, both limbs and how each was read |
| `pc70-tests-red.l4` | 4 assertions that fail on purpose (three for I1, one for I2), declared in `check.sh` and `encoding.json` |
| `tools/` | `hebcheck.py` and `srcquote.py` copied unchanged from row il-67, and `translit.py`, written for this row |

## 5. Coverage

| provision | status |
| --- | --- |
| section 29C of the Law, the list of Customs Ordinance sections | encoded as item I1 |
| section 29D of the Law, the list of Value Added Tax Law sections | encoded as item I2 |
| sections 128, 170 and 171 of the Customs Ordinance, as targets of I1 | read for their status only, as the instruments read give it: all three repealed |
| sections 239A and 239B of the Customs Ordinance, the controls of I1 | read for their status only: added by item 22 of SH 1533 |
| section 144A of the Value Added Tax Law, the target of I2 | read for its status only: repealed |
| the other numbers of the two lists (seventeen for I1; 1A, 102A, 106 and 112A for I2) | not read: typed as numbers the row did not read, because this row reads the sections it checks and no others |
| the other sentences of sections 29C and 29D, and the instruments' other items | out of scope: the row records the lists and the instructions that edit them, and the other words state what applies and with what changes, which would need facts the seat would have to give |
| the rest of the Law, and anything made under it | out of scope: this row records two references and does not encode the Law; no other section was read for this row beyond what locating the two items required, and an encoding of the Law would need its own coverage table, a seat layer with questions, and tests written from the whole text |

## 6. Answer tables

"Official" means read from a deposited page image of Sefer HaChukim; "CO" means CONSOLIDATION-ONLY.
Pages are printed pages.

| item | the citing words say | the target says | does the target exist | limb (a) | limb (b) | page read |
| --- | --- | --- | --- | --- | --- | --- |
| I1, section 29C | a list of Customs Ordinance section numbers that includes 128, 170 and 171 (SH 1195 p. 275, as edited by SH 1533 p. 355 item 23) | 128: SH 1533 item 17 (in translation: section 128 of the Ordinance is repealed); 170 and 171: SH 1533 item 21(2) of the Customs Agents (Amendment) Law (in translation: sections 170 and 171 are repealed); each ends in the printed word for repealed | 128: no; 170: no; 171: no, in the instruments read | holds, official | holds on the instruments read; later instruments are CO (section 8) | SH 1195 pp. 274, 275; SH 1533 pp. 353, 355, 356, 360 |
| I2, section 29D | a list of Value Added Tax Law section numbers that includes 144A (SH 1195 p. 275, as edited by SH 1223 p. 159, SH 1854 p. 465 and SH 2458 p. 592) | 144A: SH 1497 paragraph (15) of item 11 (in translation: section 144A is repealed); it ends in the printed word for repealed | 144A: no, in the instruments read | holds, official | holds on the instruments read; later instruments are CO (section 8) | SH 1195 pp. 274, 275; SH 1223 pp. 158, 159; SH 1497 pp. 66, 69, 71, 72; SH 1854 p. 465; SH 2458 p. 592 |

| provision | status | the instruction that gives it | issue date printed | the day it began, as the pages read print it |
| --- | --- | --- | --- | --- |
| Customs Ordinance 128 | repealed | SH 1533 item 17 | 19.7.1995 | NOTHING |
| Customs Ordinance 170 | repealed | SH 1533 item 21(2) of the Customs Agents (Amendment) Law | 19.7.1995 | NOTHING |
| Customs Ordinance 171 | repealed | same | 19.7.1995 | NOTHING |
| Customs Ordinance 239A, 239B (controls) | added | SH 1533 item 22 | 19.7.1995 | NOTHING |
| Value Added Tax Law 144A | repealed | SH 1497 paragraph (15) of item 11 | 28.12.1994 | NOTHING |
| Law 29C, 29D (the sections the later instructions edit) | added | SH 1195 item 44(3) | 24.8.1986 | NOTHING |

The "issue date printed" is the date the footer of the issue prints and never a day of effect.
No page read prints a day of effect for any of these, so `the day the repeal of the provision began, as the pages read print it` answers NOTHING.
What the pages read print about commencement, instrument by instrument:

- SH 1533, Customs Ordinance (Amendment No. 12) Law: no item headed with the word for commencement was found on printed pages 353 to 355, which hold the whole instrument; item 23 is followed by the signatures.
- SH 1533, Customs Agents (Amendment) Law: item 22 is the only item headed with the words for commencement and transition; it gives a delay to some provisions of the Customs Agents Law and a transitional rule, does not name item 21, and refers to "the commencement of this Law" without printing a day on the pages read.
- SH 1497: item 11 opens on printed page 69 under the heading of a chapter and ends with paragraph (16) at the top of printed page 72 (deposited); the line that follows paragraph (16) on that page is the heading of the next chapter of the issue (read from the page, not deposited); no commencement item follows item 11 inside that chapter.
  Other chapters of the issue end with items headed with the word for commencement; none of those items belongs to the chapter that holds item 11, and no commencement item of a general kind was seen on the 19 pages viewed at about 100 dpi.
- SH 1854 and SH 2458 (instructions on section 29D): the row types the issue date only; item 27 of SH 1854 (printed page 465, headed with the words for commencement and application) opens with a rule for the instrument as a whole except provisions listed in its paragraph (b), which is on printed page 466, not viewed, and printed page 593 of SH 2458 was not viewed.

## 7. The literal replay

The replay applies each instruction literally to the words of the list: the quoted words are looked for, nothing is added or removed but the quoted words, and no separator is supplied.
The modules use `CONCAT` and equality of strings only; the builtins listed in the skill's reference include no search of one string in another, so whether quoted words are in a text is typed (`the quoted words are in the text before the step`) and read, and where they are, the test joins the three parts and compares.

I1.
The list as SH 1195 prints it ends `..., 198, 204 and-231C`; the 1995 instruction replaces `and-231C` with `231C, 239A and-239B`; the literal result ends `..., 198, 204 231C, 239A and-239B`.
The literal result has a space and no comma between 204 and 231C; the consolidation's tail has a comma there (`204, 231C, 239A and-239B`, CO).
The numbers (tokens) of the list: twenty before, twenty-two after; 128, 170 and 171 are in both.

I2.
The list as SH 1195 prints it is `1A, 105 (c) and-144A`.
The 1987 instruction replaces the whole of it with `1A and-144A`; literal result `1A and-144A`.
The 2002 instruction inserts `106 and-112A` after `1A`; literal result `1A106 and-112A and-144A`.
The 2014 instruction, as the page prints it, inserts `102A,` after `1A,`, with a comma inside each pair of quotation marks; the literal text after the 2002 instruction contains no comma, so the quoted words `1A,` are not in it, and applied literally the instruction changes nothing: the literal result after the three later instructions is `1A106 and-112A and-144A`.
With punctuation ignored (the tokens), the instructions give `1A, 144A` after 1987, `1A, 106, 112A, 144A` after 2002 and `1A, 102A, 106, 112A, 144A` after 2014, which are the numbers the consolidation prints (`1A, 102A, 106, 112A and-144A`, CO).
144A is in the list in every one of these readings: no instruction read removes it.
The row does not say how a reader supplies separators or what the Law's text now is; it records what each instruction prints and what the literal application gives.

## 8. Limb (b): the later instruments

I1: the latest instrument read that touches the list of section 29C is SH 1533 (19.7.1995), item 23; its words keep 128, 170 and 171 in the list, and item 17 and item 21(2) of the two instruments printed in the same issue repeal them.
I2: the latest instrument read that touches the list of section 29D is SH 2458 (15.7.2014), paragraph (2) of item 6; the lines read of the 2002 and 2014 instructions do not name 144A, and the 1987 instruction (which precedes the repeal) names it twice, in the words replaced and in the words that come in.
That no instrument later than these touches either section rests on the consolidation's tag lists (two years for 29C, four for 29D), which is CO; no instrument after 1995 (for 29C) or 2014 (for 29D) was read, and the whole of the Law's amending instruments were not read.
So limb (b) of each item is "holds, on the instruments read", and `limb (b) was read` says so (`official page images, with the absence of a later instrument resting on the consolidation's tag list (CONSOLIDATION-ONLY)`).

## 9. Fork register

- F1, what paragraph (1) of item 7 of SH 1223 edits.
  The opening line of item 7 as printed names section 49 of the Value Added Tax (Amendment No. 6) Law (the 1986 instrument, SH 1195); paragraph (1) then names section 44 and "the new section 29D"; paragraph (2) begins with section 49 again.
  Taken: the instruction quotes the words of the list of section 29D as SH 1195 prints it and names the new section 29D, so the row applies it to that list, as an instruction on section 44 of the 1986 instrument (the item of SH 1195 that added 29D); the consolidation's heading of section 29D also carries the 1987 year (CO), which agrees but is not the basis.
  Rejected: leaving the instruction out of the replay, which would make the replay stop at the 1986 words; and reading the opening line as naming the Law, which the page does not do.
  The page's opening line is typed as printed on its `ext:` line and not resolved; the Hebrew that licenses F1 is on the `ext:` lines tagged `sh1223-p159` (and `sh1195-p275` for the words of the list) in `pc70-cross-references.l4`.
- F2, literal replay.
  Taken: quoted words looked for as they are, no separator supplied (section 7).
  Rejected: supplying commas and the word for "and" as a reader would, which would make every step apply and give the consolidation's text, and would be a reading of the instruments the row does not make.
  The Hebrew that licenses F2 is on the `ext:` lines tagged `sh1223-p159`, `sh1854-p465` and `sh2458-p592`, and the consolidation's text on `src:437` and `src:440`.
- F3, the commas inside the quotation marks of SH 2458 paragraph (2) of item 6.
  Taken: the page's words, `1A,` as the words after which the insertion goes and `102A,` as the words inserted.
  Rejected: dropping the commas, which would make the instruction apply literally and would not be what the page prints.
  The Hebrew that licenses F3 is the `ext:` line tagged `sh2458-p592` that begins with the paragraph number (2).
- F4, ranges in the lists.
  Taken: a range (81 to 89, 140 to 145, 162 to 162B) is one token, not expanded, and typed as a number the row did not read.
  Rejected: expanding the ranges into every section they cover, which the row has no reading for; no range covers 128, 170 or 171.
- F5, a number the row did not read.
  Taken: it is a provision with the status NotChecked, which a test can see and which is not "added" and not "repealed"; the numbers of the two lists that the row did not read are typed so (seventeen for I1, four for I2).
  Rejected: typing those numbers as present, which would claim a reading the row did not make, and leaving them out of the record, which would hide that the lists name them.
- F6, the shape of the failing assertions.
  Taken: one per cited section that an instrument read repeals (three for I1, one for I2), as the form "no section named in the list is repealed by an instrument deposited here" asks for each section.
  Rejected: one failing assertion per item, which would fail twice instead of four times.
- F7, the day a repeal began.
  Taken: NOTHING, and the date the footer prints is typed as the issue date only.
  Rejected: reading the issue date as the day of effect.
- F8, the space in `39 (b)` and `105 (c)`.
  The page prints a space between the number and the bracket; the consolidation prints none.
  Taken: the page's.
- F9, the spelling of the Law's title.
  SH 1195, SH 1533 and SH 1854 print the second word of the Law's title with one yod before its last letter and SH 2458 prints it with two; the `ext:` lines follow each page.
- F10, Latin letters.
  Taken: the rules of `tools/translit.py`; the Hebrew stays on the quotation lines.
  Rejected: Hebrew strings in the code, which `tools/hebcheck.py` could not check against the excerpt for words that are not in it.

## 10. Expected red

Four assertions in `pc70-tests-red.l4` fail on purpose, and `check.sh` and `encoding.json` declare four.
Each says that a section named in the list is not repealed by an instrument deposited here: section 128, section 170 and section 171 of the Customs Ordinance for I1 (three), and section 144A of the Value Added Tax Law for I2 (one).
Each is false, because an instrument deposited here repeals the section and the list still names it.
If a later instrument changes one of these, its assertion turns green and the declared count must go down with it.

## 11. Check numbers

Run as `L4=~/.local/bin/l4 L4_MAIN=~/.cache/l4-main/109/l4 ./check.sh`; main is build 1.6.109 (4c887e0, 2026-11-04).
Both binaries give the same four counts for every file.

| file | errors | satisfied | failed | refused | declared failed |
| --- | --- | --- | --- | --- | --- |
| `pc70-nouns.l4` | 0 | 0 | 0 | 0 | 0 |
| `pc70-cross-references.l4` | 0 | 0 | 0 | 0 | 0 |
| `pc70-tests-controls.l4` | 0 | 30 | 0 | 0 | 0 |
| `pc70-tests-readings.l4` | 0 | 82 | 0 | 0 | 0 |
| `pc70-tests-red.l4` | 4 | 0 | 4 | 0 | 4 |

The four errors are the four declared failed assertions.
The check does not see a different trace outcome, or any difference no assertion exercises; there are no traces here.
The number of `#ASSERT` lines in each test file (30, 82, 4) equals the satisfied or failed count, so no assertion was swallowed.
Mutation control, on scratch copies of the modules run with the main build: giving section 128 the status Added turned one red assertion green and made two assertions of the readings module fail; marking the 2014 replay step's quoted words as found made one assertion of the readings module fail; giving section 144A the status NotChecked and changing the 2002 anchor to `1A,` turned one red assertion green and made six assertions of the readings module fail; giving section 239A the status Repealed and dropping `1A` from the I2 numbers not read made four assertions of the controls module and two of the readings module fail; adding 128 to the I1 numbers not read made two assertions of the controls module fail; so these tests can fail and the red ones can turn.

## 12. What was not done, and open questions

- No instrument later than SH 1533 (for I1) and SH 2458 (for I2) was read, and the pages named in section 3 as not viewed were not viewed.
- The numbers of the two lists other than 128, 170, 171, 239A, 239B and 144A were not read.
- Whether item 26 of SH 1854 and paragraph (2) of item 6 of SH 2458 fall within the commencement rules of their instruments was not read; the row types their issue dates only.
- No day of effect is typed for any repeal; no commencement item for item 21(2), item 17 or paragraph (15) of item 11 was found on the pages read, as section 6 says.
- Whether item 7 of SH 1223 is printed as intended in its opening line is not for the row to say (fork F1); the row records the printed words.
- Open for a domain expert: how a reader supplies separators in the lists, what the Law's text of each list now is, and how each citation is applied in practice; this row does not say.

## Seat

The dealer or importer to whom the list of Customs Ordinance provisions (I1) or of Value Added Tax Law provisions (I2) is applied for the purchase tax; the row asks that individual no question, because it records references (`pc70-seat.l4`).
