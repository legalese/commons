# Rel. 33-10884 (86 FR 3496) and the 2020 temporary relief: what changed, when, and where it is encoded

Written 2026-12-22 by the encoder of `regcf-2021.l4`.
Status: **reviewed by an AI model, not by a lawyer.**
A second Claude session, which wrote its own expected answers from the law before it opened the encoding, checked the encoding, and the figures and references in this map, against its own reading in five reports; its fifth found nothing that blocks (`NOTES.md` section 5 says what it checked and what it did not).
Not checked: the release and the eCFR were read through a page-reading tool that returns summaries and short quotes, not the pages, so no quotation has been compared with a page word for word and the page numbers here may be one off; and no lawyer has read any of it.
A second reader should check each row against the Federal Register and the eCFR.

## How to read this table

- **Sources.**
  The eCFR text of 17 CFR Part 227 as of 2021-01-01 and as of 2021-06-01 (eCFR versioner API, one request per section range).
  The Federal Register document 2020-24749 (86 FR 3496-3605, published 2021-01-14, effective 2021-03-15; the API lists no corrections for it).
  Its "Text of Rule Amendments": Part 227 instructions 1-14 at 86 FR 3590-3593, and 17 CFR 270.3a-9 at 86 FR 3602-3603 (Part 270 instruction 44).
  FR Doc. 2022-21290 (87 FR 58957, Sept. 29, 2022), the CFR correction that adds Rule 201(z).
  The eCFR effective-date notes to 227.100, 227.201 and 227.301 for the 2020 relief (85 FR 27131-27132 and 85 FR 54490).
- **How the text reached me.**
  Every page was read through a page-reading tool that returns a summary with short exact quotes (about 125 characters at most), not the page itself.
  A row's wording is therefore the tool's paraphrase unless it is in quotation marks.
  Quotation marks mark a fragment the tool returned as an exact quote; nothing longer than a short passage of regulatory text is quoted here or in the modules.
  No explanatory prose of the release is reproduced; the release's explanatory pages are given as locators only (the blind review of 2026-12-22 found two quotations of it in the first round, now removed).
- **Ranges of dates.**
  A range written "A to B" for the dates on which text is in force is the amending instruction's own wording, and B is the first day on which the text is NOT in force (F-SUNSET-ENDPOINT); where this folder means the last rule date it says "through" (the first relief's text is in force through 2021-08-31, the extended relief's through 2023-02-28).
  A window for initiating an offering includes both of its end days (F-BETWEEN-ENDPOINTS): the first window is 2020-05-04 to 2021-02-28 (to 2020-08-31 until the extension took effect on 2020-08-31), the second 2021-03-01 to 2022-08-28.
- **Effective dates.**
  The release has two.
  2021-01-14 for the temporary-relief provisions (DATES paragraph; instructions 2, 4, 5, 10, 11, 12).
  2021-03-15 for everything else.
- **Page numbers.**
  The page given for an instruction is the one the module's `@ref` carries, taken from the page markers (`[[Page n]]`) in the text the tool returned; where an instruction runs across a marker both pages are given.
  A page one off is possible for instructions that sit near a marker.
  Instruction 1 is the authority citation for Part 227 (86 FR 3590) and amends no section.
- **Where eCFR and the Federal Register disagree, the Federal Register's amending instruction governs.**
  The disagreements are listed in the last section.
- `encoded in` gives a definition in `regcf-2021.l4` with its line number at the time of writing, or the existing module.

## A. The temporary relief (effective 2021-01-14)

| # | section | paragraph | what changed | effective | release instr. | FR page | encoded in |
|---|---------|-----------|--------------|-----------|----------------|---------|------------|
| A1 | 227.100 | (b)(7) | Revised. The issuer is excluded if it seeks to rely on 227.201(aa) for an offering initiated between May 4, 2020 and Feb 28, 2021, or on 227.201(bb) for one initiated between Mar 1, 2021 and Aug 28, 2022, and (i) was organized and had operations less than six months before the commencement of the offering, or (ii) sold securities in reliance on section 4(a)(6) and has not complied with section 4A(b) and the related requirements. Before 2021-01-14 only the first window (named (z)) and a shorter run (to 2021-09-01). | 2021-01-14 to 2023-03-01 (FR "to"; eCFR note "through") | 2 (the Federal Register prints the amended section as "§ 227.201"; the paragraph amended is 227.100(b)(7)) | 86 FR 3590 | `(b)(7) — seeks to rely on the temporary relief and was recently organized or has not complied with section 4A(b)` (l. 495) and its parts (l. 423-487); `issuer is eligible, including Rule 100(b)(7)` (l. 515) |
| A2 | 227.201 | (z) to (aa); new (z) reserved | The 2020 relief paragraph (z) is redesignated (aa); (z) is "[Reserved]" from 2021-01-14 to 2021-03-14. Read as a renumbering with no other change to (aa)(1)-(3) (fork F-Z-RENUMBER). | 2021-01-14 to 2021-09-01 | 4 | 86 FR 3590-3591 | `the first temporary relief is in force` (l. 187); `the first relief permits following (t)(1) instead of (t)(2)` (l. 297) |
| A3 | 227.201 | (bb), new | "Between March 1, 2021, and August 28, 2022" an issuer may comply with (t)(1) instead of (t)(2) for an offering that, with other 12-month sales, is more than $107,000 and not more than $250,000, when reviewed or audited statements are unavailable at filing. No COVID-19 condition. The issuer must state prominently that certified information is provided; the whole transaction reads that as a condition of the exemption (F-RELIEF-STATEMENT), `financial statements required, with the temporary relief` does not. No 48-hour cancellation or omission features. | 2021-01-14 to 2023-03-01 | 5 | 86 FR 3591 | `Rule 201(bb) permits following (t)(1) instead of (t)(2)` (l. 317); `financial statements required, with the temporary relief` (l. 351); `the issuer's reliance on the temporary relief carries the prominent statement` (l. 369); `the permission to follow (t)(1) under Rule 201(bb)` (l. 382) |
| A4 | 227.301 | (e), new | An intermediary must have a reasonable basis for believing that an issuer that previously sold under 4(a)(6), seeking to initiate an offering between Mar 1, 2021 and Aug 28, 2022 and relying on 227.201(bb), complied with section 4A(b). | 2021-01-14 to 2023-03-01 | 10 | 86 FR 3592 | `Rule 301(e) applies` (l. 542); `the intermediary has the Rule 301(d) or (e) reasonable basis where required` (l. 552), which `the transaction qualifies for the section 4(a)(6) exemption, with the temporary relief` (l. 678) also tests as its own conjunct since the fourth round (F-301DE-IN-WHOLE) |
| A5 | 227.303 | (g) | Cross-reference "(z)" changed to "(aa)". No new duty found. | 2021-01-14 to 2021-09-01 | 11 | 86 FR 3592 | The cross-reference change alone changes no answer. The relief of 303(g)(1)(ii) from the 21-day period of 303(a)(2) is encoded dated (second round): `Rule 303(g)(1)(ii) relieves the intermediary of the 21-day period` (l. 601), `the 21-day public availability requirement is met, with Rule 303(g)` (l. 615), `intermediary obligations are met, with Rule 303(g)` (l. 624), `the transaction qualifies for the section 4(a)(6) exemption, with the temporary relief` (l. 678); (g)(1)(i), (iii) and (g)(2) are not (section C) |
| A6 | 227.304 | (e) | The same cross-reference change. | 2021-01-14 to 2021-09-01 | 12 | 86 FR 3592 (as recorded) | not encoded, as A5 (the relief of 304(e) is in section C) |
| A7 | 227.301 | (d) | Unchanged (offerings initiated May 4, 2020 to Feb 28, 2021, expedited COVID-19 basis). | - | - | - | `Rule 301(d) applies` (l. 529); also read by the conjunct of the whole transaction (see A4) |
| A8 | 227.100(b)(7), 227.201(z), 227.301(d) | | The 2020 relief itself: added effective 2020-05-04; its first window's closing date moved from Aug 31, 2020 to Feb 28, 2021 effective 2020-08-31. | 2020-05-04; 2020-08-31 | (earlier releases: 85 FR 27131-27132; 85 FR 54490) | as stated | `the original COVID-19 temporary rules` (l. 80); `the first relief window was extended` (l. 86); `the last day on which an offering may be initiated under the first relief` (l. 215). Only the eCFR effective-date notes were read for these two, not the 2020 releases. |

## B. Everything else (effective 2021-03-15)

| # | section | paragraph | what changed | release instr. | FR page | encoded in |
|---|---------|-----------|--------------|----------------|---------|------------|
| B1 | 227.100 | (a)(1) | Offering limit $1,070,000 to $5,000,000. | 3 | 86 FR 3590 | existing `offering maximum in a 12-month period` in `regcf.l4`; **checked, agrees, nothing changed** (tests section A) |
| B2 | 227.100 | (a)(2) | Lead-in adds "Where the purchaser is not an accredited investor". (i) and (ii) "lesser" becomes "greater". $2,200, $107,000 unchanged. | 3 | 86 FR 3590 | existing `investment limit` and `investor is within the investment limit` in `regcf.l4`; **checked, agrees, nothing changed** (tests section A) |
| B3 | 227.100 | (d) | "A crowdfunding vehicle (as defined in § 270.3a-9 of this chapter) is not considered an investor for the purposes of this part." | 3 | 86 FR 3590 | `the purchaser is an investor for the purposes of this part` (l. 893): FALSE for a vehicle from 2021-03-15; `purchaser is within the investment limit` (l. 927): tests the person who invests through the vehicle (fork F-100D-VEHICLE-INVESTORS) |
| B4 | 227.100 | (e), new | Integration: "see § 230.152 of this chapter". | 3 | 86 FR 3590 | `offers and sales should be integrated` (l. 936), a stated refusal on every date |
| B5 | 227.201 | lead-in | Adds "any co-issuer jointly offering or selling securities" to those who must file the Form C information. | 6 | 86 FR 3591 | `the co-issuer duties of Rules 201 and 203(a)(1) are met` (l. 961) |
| B6 | 227.201 | (z), new | Any written communication or broadcast script provided in accordance with 227.206 or, if within 30 days of the initial filing of the offering statement, 230.241, is an item the Form C must include. The eCFR omitted it until the 2022 correction (see D1). | 6 | 86 FR 3591 | `the Rule 201(z) item is required` (l. 758); `the Form C satisfies Rule 201(z)` (l. 767) |
| B7 | 227.203 | (a)(1) | "Except as allowed by § 227.206"; a co-issuer jointly offering must also file; an issuer that offers both with a co-issuer and separately must file a separate Form C for the separate offering; "Every Form C must include the information required by § 227.201." | 7 | 86 FR 3591-3592 | `the co-issuer duties of Rules 201 and 203(a)(1) are met` (l. 961); the "except as allowed by 227.206" limb is not encoded as a Form C filing rule (see C) |
| B8 | 227.204 | (a)(1) | "notices" becomes "oral or written communications that meet the requirements of paragraph (b) of this section or of § 227.206". | 8 | 86 FR 3592 | `advertising restriction, dated` (l. 854) |
| B9 | 227.204 | (b)(1) | "a link directing" becomes "information (including a link in any written communications) directing". | 8 | 86 FR 3592 | `the communication directs the potential investor to the intermediary's platform` (l. 830); `communication complies with Rule 204(b), dated` (l. 841) |
| B10 | 227.204 | (d), new | Concurrent offerings: not deemed to have exceeded the (b) limits if the other offering's disclosure document discloses the Regulation Crowdfunding terms and satisfies all the other requirements of the section; if that document is on EDGAR the (b)(1) link may not be a live hyperlink. | 8 | 86 FR 3592 | `Rule 204(d) deems the issuer not to have exceeded the paragraph (b) limits` (l. 813) |
| B11 | 227.204 | (e) (the earlier unnumbered Instruction) | "Terms of the offering": four items become six (adds planned use of proceeds; the issuer's progress toward meeting its funding target). | 8 | 86 FR 3592 | `is within the definition of terms of the offering, dated` (l. 873) |
| B12 | 227.206 | new section | Testing the waters: before the offering statement is filed an issuer may communicate orally or in writing; deemed an offer for antifraud purposes; no solicitation or acceptance of money or commitment until filing; (b)(1)-(3) three statements; (c) a means to indicate interest and collection of name, address, telephone, email. Did not exist on 2021-01-01 (the eCFR API returned 404). | 9 | 86 FR 3592 | `communication complies with Rule 206` (l. 709); `no solicitation of money before the offering statement is filed` (l. 724); `the permission to test the waters before the offering statement is filed` (l. 732) |
| B13 | 227.503 | (a)(1)-(8) | "or such sale" added to the look-backs and test times, so the events are tested at the filing and at the sale. A promoter is covered if connected "at the time of filing, any offer after filing, or such sale" (was "at the time of such sale"). New Instruction to paragraph (a): a 20-percent beneficial owner is tested only as of the filing. (a)(6) has no time window. | 13 | 86 FR 3592-3593 | `the person is covered by Rule 503(a)` (l. 1153); `the event is tested at the time of the sale` (l. 1169); `the event disqualifies the person as of the filing` (l. 1176) and `... as of the sale` (l. 1188); `the person is disqualified under Rule 503(a)` (l. 1227) |
| B14 | 227.503 | (b)(3) | Written advice of the court or regulator must come before the filing "or such sale". | 13 | 86 FR 3593 | `Rule 503(b)(3) applies` (l. 1203) |
| B15 | 227.503 | (b)(1), (b)(2), (b)(4), (c), (d) | No change found. (b)(2): Commission waiver "Upon a showing of good cause and without prejudice to any other action by the Commission", with no procedure, official or period stated at either date. | - | - | `Rule 503(a) does not apply under paragraph (b)` (l. 1217); `the number of days within which the Commission must act on a request for a waiver under Rule 503(b)(2)` (l. 1242), a stated refusal |
| B16 | 227.504 | new section | "Qualified purchaser" for Securities Act section 18(b)(3): "any person to whom securities are offered or sold pursuant to an offering under §§ 227.100 through 227.504 (Regulation Crowdfunding)". Did not exist on 2021-01-01 (404). | 14 | 86 FR 3593 | `the person is a qualified purchaser for purposes of section 18(b)(3)` (l. 1258) |
| B17 | 17 CFR 270.3a-9 | new section | A crowdfunding vehicle is deemed not to be an investment company if it meets nine conditions ((a)(1)-(9)); (b)(2) defines the vehicle as an issuer formed by or on behalf of a crowdfunding issuer to conduct an offering under 4(a)(6) as a co-issuer with it, which offering the crowdfunding issuer controls. No dollar limit and no link to 227.100(a)(2) on the page. | 44 (Part 270) | 86 FR 3602-3603 | `the vehicle meets Rule 3a-9(a)` (l. 1003), which now also requires the (b)(2) definition (fork F-3A9-DEFINITION); `the vehicle is excluded by Rule 100(b)(3)` (l. 1022) |
| B18 | 227.302, 227.202, 227.205, 227.305, 227.400-404 | | No change found in what was read. | - | - | - |

## C. Changed by the release and not encoded

Each of these was found and not encoded; the reason is the same unless stated.
They are outside Part 227 or turn on text this encoding does not carry.

- 17 CFR 230.152 (integration), 230.241 (the testing-the-waters cross-reference in B6), 230.148, and the other Part 230 amendments.
  Rule 100(e) refuses and says why (B4).
- The Form C item changes (Part 239), Parts 229, 240 (including Rule 12g-6 and the new 12g5-1(a)(9), which counts a crowdfunding vehicle as a single record holder), 249 and 274.
  Found in the preamble and the headings; their text was not read.
- 227.201(aa)(1)(iv) (the 48-hour cancellation right), 227.303(g) and 227.304(e): read only as cross-references to the relief.
  The blind reviewer's addendum (2026-12-22, A3, from a second reading by another agent) says 303(g) and 304(e) are real relief for expedited offerings initiated in the first window (her one range, 2020-05-04 to 2021-08-31, runs together two dates: initiation 2020-05-04 to 2021-02-28, 2020-08-31 until the extension took effect, and rule dates 2020-05-04 through 2021-08-31, with 2021-09-01 the first day the text is not in force): in 303(g)(1)(ii) the intermediary "shall not be required to comply with paragraph (a)(2)" (the 21-day rule), and 304(e), in lieu of (a) and (b), gives the 48-hour cancellation and early closing (a paraphrase).
  `regcf.l4`'s 21-day test carries no date, so for such an offering at a rule date in that window it answers FALSE where the relief applied.
  Fixed in this module for 303(g)(1)(ii) only (second round; rows A5 and fork F-303G-RELIEF-INDEPENDENT).
  Not encoded: 303(g)(1)(i) and (iii), 303(g)(2), 304(e).
- 227.503(c) and (d): read as unchanged; not encoded.
- The "except as allowed by § 227.206" limb of 227.203(a)(1) as a Form C filing rule: the pre-filing communication is encoded (B12), the Form C filing sequence is not.

## D. Where the sources disagree, or print something odd

| # | what | taken as | why |
|---|------|----------|-----|
| D1 | The eCFR did not print new 227.201(z) until a CFR correction (FR Doc. 2022-21290, 87 FR 58957, Sept. 29, 2022: "In Title 17 ... revised as of April 1, 2022, amend § 227.201 by adding paragraph (z)"). The correction gives no effective date and no release number. | In force from 2021-03-15 on the amending instruction (86 FR 3591, instruction 6). | The instruction governs; the correction repairs the codification, and its own metadata does not date the paragraph. See F-201Z-CFR-OMISSION. |
| D2 | Instruction 2 is printed as amending "§ 227.201", but the paragraph it amends is 227.100(b)(7). | 227.100(b)(7). | Its content (the six-month and 4A(b) limbs) is 227.100(b)(7) in the eCFR on 2021-06-01. Confirmed by the blind reviewer's addendum (A4): the instruction line says "§ 227.201 by revising paragraph (b)(7)" while the heading under it is "§ 227.100 Crowdfunding exemption and requirements" and the text is that of 227.100(b)(7). |
| D3 | End of the relief: the FR instructions say "to September 1, 2021" and "to March 1, 2023" (and "until"); the eCFR notes say "through Sept. 1, 2021" and "through Mar. 1, 2023". | The first day on which the text is no longer in force: 2021-09-01 and 2023-03-01. | The FR governs. See F-SUNSET-ENDPOINT. If "through" were inclusive the text would run one day longer. |
| D4 | The eCFR notes to 227.201(bb), 227.100(b)(7) and 227.301(e) say through Mar. 1, 2023, while (bb)'s own window ends Aug 28, 2022. | Both: the text is in force through 2023-02-28; offerings may be initiated through 2022-08-28 (two clocks). | See F-RELIEF-CLOCKS. |
| D5 | The 227.100 amendment-history line shows "86 FR 3590, Jan. 14, 2020" and "86 FR 3590, Jan. 14, 2021"; the 227.304 note shows "May 7, 2019" where May 7, 2020 is meant; 227.301(e) prints "77d1(b)"; "86 FR 3590 3591" without a comma. | Typographic slips in the eCFR notes; not relied on. | The dates used come from the FR instructions and the DATES paragraph. |
| D6 | The existing `regcf.l4` window `the rule date is inside the COVID-19 temporary rules window` ends on RULE date 2022-08-28. That is the last day an offering may be initiated under (bb); the text of (bb) runs through 2023-02-28. | `regcf.l4` is unchanged; `regcf-2021.l4` gives the answer the text gives. | A finding about `regcf.l4`; asserted in the tests, section B1. |
| D7 | The text of 227.201(aa) is printed twice in the release: under instruction 4 and again in full under instruction 6, whose steps a to e revise the introductory text, edit the ends of (x) and (y), move the Instruction and add (z), and mention no step for (aa). Instruction 6's changes to (x) and (y) are punctuation only (the reviewer's reading, not repeated by me). | (aa) 2021-01-14 to 2021-09-01 from instruction 4; the second printing directs nothing; new (z) from 2021-03-15. | Blind reviewer's addendum A1; the dates in A2 and A3 above are unchanged. See F-Z-RENUMBER. |
