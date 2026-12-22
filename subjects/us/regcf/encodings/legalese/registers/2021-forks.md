# Interpretive forks in `regcf-2021.l4`

Written 2026-12-22.
Status: **reviewed by an AI model, not by a lawyer.**
A second Claude session, which wrote its own expected answers from the law before it opened the encoding, checked the encoding against its own reading in five reports; its fifth found nothing that blocks (`NOTES.md` section 5 says what it checked and what it did not).
Not checked: the release and the eCFR were read through a page-reading tool that returns summaries and short quotes, not the pages, so no quotation has been compared with a page word for word and the page numbers here may be one off; and no lawyer has read any of it.
A second reader should check each fork against the Federal Register and the eCFR.
This file is separate from `fork-register.json`, which registers forks in `regcf.l4` and is left as deposited.
Each entry names where in the module the reading is taken, the reading taken, the other readings, and the text that licenses each.
**No text decides any of these entries.**
Where a reading was taken for a reason other than the text, the entry says so.
COMPLETENESS IS UNFALSIFIABLE: nothing enumerates the ambiguities in a body of text, so this list is not a claim that there are no others.

Quotations are fragments the page-reading tool returned as exact quotes.
The law was read through a tool that paraphrases and returns short exact quotes; no one has compared a quoted fragment with a page, word for word.
Nothing is quoted from the release's explanatory prose; it is cited by locator only (page, footnote).
Line numbers are those of `regcf-2021.l4` on 2026-12-22, after the fifth round.
Twenty-six forks; F-RELIEF-STATEMENT was changed in the fifth round (see its entry); the six added in the second round are F-100B7-LAPSED-FIRST-RELIEF, F-3A9-DEFINITION, F-RELIEF-BAND-AMOUNT, F-PREFILING-SOLICITATION, F-VEHICLE-OFFERING-COUNT and F-303G-RELIEF-INDEPENDENT, and the one added in the fourth round is F-301DE-IN-WHOLE.

## F-RELIEF-CLOCKS — a rule date and an initiation date are two inputs

- **Site.** `the first relief permits following (t)(1) instead of (t)(2)` (l. 297) and `Rule 201(bb) permits following (t)(1) instead of (t)(2)` (l. 317).
- **Taken.** The relief is available when it is in force on the rule date AND the offering was initiated inside its window, and the second is a fact carried in `TemporaryReliefFacts`, not the rule date.
- **Other.** One clock: ask only about the rule date and read "initiated between" as the same date.
- **Licensing text.** (aa): offerings "initiated between May 4, 2020" and Feb 28, 2021 (fragment as returned); (bb): "Between March 1, 2021, and August 28, 2022"; the FR instructions date the TEXT separately ("to March 1, 2023").
  The two dates differ by six months, so one clock cannot satisfy both.
- **Why taken.** The text dates the paragraph and the offering separately.
  This is the least contestable entry here.
- **Consequence.** `regcf.l4` uses one clock, ending on rule date 2022-08-28; see map D6 and tests section B1.

## F-SUNSET-ENDPOINT — "to September 1, 2021" and "to March 1, 2023"

- **Site.** `the first relief sunset` (l. 101), `the extended relief sunset` (l. 106).
- **Taken.** The first day on which the text is NOT in force.
- **Other.** Inclusive: the text is in force on 2021-09-01 and on 2023-03-01, one day longer.
- **Licensing text.** Taken: the instructions read "Effective January 14, 2021, to September 1, 2021" (and "until"), and 86 FR 3496's DATES paragraph.
  Other: the eCFR effective-date notes say "through" Sept. 1, 2021 and Mar. 1, 2023; and, per the blind reviewer's addendum (2026-12-22, A2, her helper's reading of 85 FR 54483, not repeated by me), that release's own DATES paragraph says "through September 1, 2021" (twice).
- **Why taken.** The Federal Register's amending instruction ("to", and "until" in instructions 11 and 12) governs where the sources differ; the reading taken still stands on the later release's "to" (the reviewer's note).
  A one-token flip each: `LESS THAN` to `AT MOST` in `the first temporary relief is in force`, `the extended temporary relief is in force` and `Rule 100(b)(7) is in force`.

## F-BETWEEN-ENDPOINTS — "between X and Y"

- **Site.** `the offering was initiated inside the first relief window` (l. 236), `... extended relief window` (l. 243).
- **Taken.** Both days are inside: 2020-05-04 to 2021-02-28 (and 2020-08-31 until the extension took effect), and 2021-03-01 to 2022-08-28.
- **Other.** Exclusive at one or both ends.
- **Licensing text.** "Between March 1, 2021, and August 28, 2022"; "initiated between May 4, 2020, and February 28, 2021" (fragments as returned).
  Neither says whether the named days are inside.
- **Why taken.** Ordinary legal usage of a date range stated by two dates; nothing in the text says otherwise.
  Tests at both ends of each window pin it.

## F-100B7I-SIX-MONTHS — "organized and had operations less than six months"

- **Site.** `(b)(7)(i) — was organized and had operations less than six months prior to the commencement of the offering` (l. 423).
- **Taken (B).** Either clock recent excludes: offering initiated less than six months after the date the issuer was organized, OR less than six months after the date it began operations.
- **Other (A).** Both clocks recent (literal conjunction of two limbs, each with "less than six months").
- **Other (C).** Operations only.
- **Licensing text.** "Was organized and had operations less than six months prior to the commencement of the offering" (the text); and the release's footnote 453 (86 FR 3540, locator only: its words are not reproduced here).
- **Why taken.** The footnote is the only gloss found; as the page reader paraphrased it, it treats each clock as a separate bar, which is reading B.
  The text alone does not decide between A and B: whether "less than six months" modifies both verbs is not settled by the grammar.
- **Consequence.** B excludes more issuers than A.
  A is a one-token change (`OR` to `AND` at l. 426) and C removes one line.
  The tests pin each clock alone at its six-month edge, so a flip fails a test.

## F-INITIATED-COMMENCEMENT — "commencement of the offering"

- **Site.** The same function, via `the date the offering was initiated` (field of `TemporaryReliefFacts`).
- **Taken.** The date the offering was initiated stands in for the commencement of the offering.
- **Other.** The commencement is a different date (for example the first day securities may be sold, or the filing date).
- **Licensing text.** "prior to the commencement of the offering" ((b)(7)(i)); "initiated" in the lead-in of (aa) and (bb).
  The text uses two words and defines neither.
- **Why taken.** Assumed, not ruled: no definition was found, and one field is simpler than two.
  It changes an answer only when the two dates fall on different sides of a six-month boundary.

## F-RELIEF-STATEMENT — the prominent statement

- **Site.** `the issuer's reliance on the temporary relief carries the prominent statement` (l. 369), read by `the transaction qualifies for the section 4(a)(6) exemption, with the temporary relief` (l. 678) and not by `financial statements required, with the temporary relief` (l. 351).
- **Taken.** Two answers to two questions.
  Whether certified statements suffice under the relief: the statement is a duty of the issuer who uses the relief and not a condition of the relief being available, so `financial statements required, with the temporary relief` does not read it.
  Whether the transaction qualifies for the exemption: the statement is a condition, because Rule 100(a)(4) makes the issuer's compliance with section 4A(b) and the related requirements a condition of the exemption, with Rules 202, 203(a)(3) and 203(b) the only exceptions (as `regcf.l4` reads it, in the comment at lines 874-879), and Rule 201 is not one of them; so the whole transaction reads the statement test, and answers FALSE for an issuer that uses the relief and does not make the statement (tests section L7).
  The fifth round changed the second answer: the fourth round's function answered TRUE with the statement missing, on the reasoning that it is a duty and not a condition, which holds for the first question and not for the second (the blind reviewer's fourth look; her third look's `g3.l4` had shown the pair).
- **Other.** (A) A condition of the relief as well: without the statement the relief is not available, so certified statements do not suffice.
  (B) Not a condition of the exemption either, the statement being left to the caller's flag `the Form C includes the information required by section 227.201`; then one call can carry two contradictory inputs, the flag TRUE and the statement FALSE, as with F-301DE-IN-WHOLE.
- **Licensing text.** The tool's paraphrase of (bb): the issuer must prominently state that certified financial information from its principal executive officer was provided; of (aa)(1): "must prominently provide" a list of items (a list-item fragment as returned).
  Nothing read says the relief depends on it; nothing read says what follows for the exemption if it is not made, except Rule 100(a)(4) as `regcf.l4` carries it.
- **Why taken.** For the relief: the words state a requirement of the issuer and do not say what follows if it is not met.
  For the exemption: Rule 100(a)(4), and consistency with F-301DE-IN-WHOLE, which makes the intermediary's duty a condition through the parallel words of 100(a)(3).
  Assumed, not ruled.
  Flip (A): add the statement fact to the arms of `financial statements required, with the temporary relief`.
  Flip (B): remove the conjunct from the whole transaction; tests section L7 then fails in six assertions.

## F-RELIEF-LAPSE — an offering initiated inside a window, a rule date after the text lapsed

- **Site.** `the relief has lapsed for an offering initiated inside its window` (l. 333) and the refusal arm of `financial statements required, with the temporary relief` (l. 351).
- **Taken.** Refuse.
- **Other.** The relief continues for an offering initiated inside the window (the text is "to" a date, but the offering began earlier); or it ends with the text.
- **Licensing text.** The FR instructions read "to September 1, 2021" and "to March 1, 2023".
  No page read says what happens to an offering already initiated when the text lapses.
- **Why taken.** Neither reading has a sentence behind it.
  Refusing is the stated choice where the sources do not answer.
- **Consequence.** A rule date from 2021-09-01 asking about an offering initiated in the first window, and one from 2023-03-01 asking about an offering initiated in the second, refuse.
  The same question reaches Rule 100(b)(7) through its first alternative, which names (aa): see F-100B7-LAPSED-FIRST-RELIEF.
  It reaches Rule 303(g)(1)(ii) too: `Rule 303(g)(1)(ii) relieves the intermediary of the 21-day period` refuses from 2021-09-01 for a transaction initiated in the first window on the expedited basis.
  `Rule 301(d) applies` does not refuse after the lapse; it answers FALSE, as in the first round, because it is a duty that ends with the text and not a relief.

## F-Z-RENUMBER — (z) becomes (aa)

- **Site.** `the first temporary relief is in force` (l. 187), comment above it.
- **Taken.** A renumbering and a change of cross-references; (aa)(1)-(3) read as (z)(1)-(3).
- **Other.** The 2021 revision of the paragraph changed more than the letter and the cross-references.
- **Licensing text.** Instruction 4: "Effective January 14, 2021, to September 1, 2021, amend § 227.201 by" redesignating (z) as (aa) (fragment as returned); per the blind reviewer's addendum (A1, A2; a second helper's reading, twice) its step a reads "Redesignating paragraph (z) as paragraph (aa) and revising it" and step b "Adding new reserved paragraph (z)".
  The text of (aa) is printed twice in the release, under instruction 4 and again in full under instruction 6; the reviewer reads the second printing as directing nothing (instruction 6's steps a to e do not mention (aa)), so the dates stand: (aa) 2021-01-14 to 2021-09-01, new (z) 2021-03-15.
  The 2020 text of (z) was not read in full by me: only the eCFR effective-date notes and the 2021 text of (aa).
- **Why taken.** The instruction is a redesignation (and, as its text reads, a revision); nothing indicates a change that matters.
  Not checked by me: a word-by-word comparison of (z) and (aa).
  The blind reviewer's addendum (2026-12-22, A2; a comparison by her helper that I have not repeated) found two wording changes besides letters and dates, "SEC's" to "Commission's" in (1)(i) and "of this section" added in (3), neither of which changes an answer.

## F-201Z-CFR-OMISSION — new (z) is missing from the eCFR until 2022

- **Site.** `the Rule 201(z) item is required` (l. 758), comment above the section.
- **Taken.** New (z), "Any written communication or broadcast script provided in accordance with § 227.206 or, if within 30 days of the initial filing of the offering statement, § 230.241", is in force from 2021-03-15 on the amending instruction (86 FR 3591, instruction 6).
- **Other.** In force only from the correction (Sept. 29, 2022), or from a date the correction does not give.
- **Licensing text.** Taken: the instruction; the correction's own text, "amend § 227.201 by adding paragraph (z)", "revised as of April 1, 2022", which repairs the codification and names no effective date.
  Other: the eCFR on 2021-06-01 does not print the paragraph.
- **Why taken.** An amending instruction takes effect on its date whether or not the codification caught up; the brief says the same.
- **Not checked.** Why the eCFR missed it; what a reader relying on the eCFR in 2021 was told.

## F-204-ORAL-NOTICE — a notice before 2021-03-15

- **Site.** `the communication directs the potential investor to the intermediary's platform` (l. 830).
- **Taken.** Until 2021-03-14 a link was needed in every "notice", oral or written: an oral communication with information but no link did not comply; from 2021-03-15 a written one needs the link and an oral one needs information.
- **Other.** Until 2021-03-14 an oral notice could comply without a link, or Rule 204 did not reach oral communications at all (so the answer is that they are not governed, rather than that they do not comply).
- **Licensing text.** Before: "a link directing the potential investor to the intermediary's platform" in (b)(1), and "notices" in (a)(1); after: "information (including a link in any written communications) directing" and "oral or written communications that meet the requirements".
  The old text does not say whether "notices" includes oral ones.
- **Why taken.** The old words require a link of every notice; the amendment's addition of "oral" to (a)(1) suggests, and does not prove, that oral notices were not covered before.
  The module does not model the second other reading (not governed).

## F-204D-EDGAR-LINK — the EDGAR sentence of 204(d)

- **Site.** `Rule 204(d) deems the issuer not to have exceeded the paragraph (b) limits` (l. 813).
- **Taken.** A condition of the deeming: if the other offering's document is on EDGAR, the deeming holds only when the (b)(1) link is not a live hyperlink.
- **Other.** A separate rule on the link that does not affect the deeming.
- **Licensing text.** "the link required by paragraph (b)(1) may not be a live hyperlink" (fragment), following the sentence that gives the deeming (paraphrased in the comment).
- **Why taken.** The sentence sits inside paragraph (d), which is about the deeming.
  Flip: remove the last `AND` clause.

## F-203A1-JOINT — "jointly"

- **Site.** `the co-issuer duties of Rules 201 and 203(a)(1) are met` (l. 961).
- **Taken.** A co-issuer "jointly offering or selling securities" is one named in the same offering as the issuer; the duty on it is to file and give its own Form C with the 201 information; the issuer that also offers separately files a separate Form C.
- **Other.** "Jointly" means one combined Form C, or means something about control.
- **Licensing text.** "and any co-issuer jointly offering or selling securities" (fragment as returned); "separately offering or selling securities on its own" (fragment); the rest of 203(a)(1) is the tool's paraphrase.
- **Why taken.** No definition of a co-issuer was found in Part 227.
  Before 2021-03-15 the module refuses where a co-issuer is present, because Part 227 did not mention one.

## F-206C-MEANS-OF-INDICATING-INTEREST — Rule 206(c)

- **Site.** Comment above `TestingTheWatersCommunication` (l. 699).
- **Taken.** (c) permits, and is not a condition of 206(a)-(b): a communication that includes a means to indicate interest and collects the listed contact details is not made non-compliant by doing so, and one without is not made non-compliant either.
- **Other.** A condition: the (c) means must meet some requirement for the communication to comply.
- **Licensing text.** The tool's paraphrase of (c): written communications "may include" the means and the issuer "may require" the listed details.
  "may" is a permission.
- **Why taken.** The words are permissive.
  Not checked word by word.

## F-100D-VEHICLE-INVESTORS — whose limit applies to money that comes through a vehicle

- **Site.** `purchaser is within the investment limit` (l. 927) and `the purchaser is an investor for the purposes of this part` (l. 893).
- **Taken.** The vehicle's own purchase from the issuer carries no investment limit: from 2021-03-15 100(d) says of a crowdfunding vehicle that it "is not considered an investor", so `the purchaser is an investor for the purposes of this part` is FALSE for it.
  The limit is tested on the person who invests through the vehicle, whatever amount is asked about, and in every case: `purchaser is within the investment limit` tests the `investor` profile (the person whose money it is) and the `purchaser` argument selects nothing.
- **Other (A).** No limit applies at all to money that comes through a vehicle, so that a person limited to $10,000 may invest $100,000 through one.
  The first round's code did this while this entry said it did not: for a vehicle it passed any amount, and its tests asserted that (blind review of 2026-12-22, finding 1; independent test S20b).
- **Other (B).** The limit is tested on the vehicle's own purchase from the issuer, as on any purchaser; the vehicle is not an investor, so this is the reading the second sentence of 100(d) excludes.
- **Licensing text.**
  100(a)(2) (as returned): where the purchaser is not an accredited investor, the aggregate amount of securities "sold to such an investor across all issuers" may not exceed the stated figures (fragment).
  100(d), first sentence (fragment): "investor means any investor or any potential investor, as the context requires"; second sentence: a crowdfunding vehicle "is not considered an investor for the purposes of this part".
  270.3a-9(a)(3), (a)(8) and (a)(9) (as the page reader paraphrased them, and as the module's field names carry them): the vehicle's securities are sold in offerings under Regulation Crowdfunding in which vehicle and issuer are co-issuers, and the vehicle gives "each investor" the rights the investor would have if he or she had invested directly, so the people who buy the vehicle's securities are called investors.
  The release, 86 FR 3542 n.478 and 3547 (locators only; read in part, through the page reader's paraphrase): the reason it gives for the second sentence of 100(d) concerns the issuer's own transfer to the vehicle.
  The part read does not say whether the people who invest in the vehicle are limited.
  **The text is silent on this: no sentence found, in Part 227, in 270.3a-9 or in the pages of the release that were read (a helper's reading of 86 FR 3538-3549 and 3573-3584 agrees, as reported to me), says whether the people who invest in a vehicle are themselves subject to the limits.**
  What licenses the reading taken is only the three points above and the consequence below.
- **Why taken.** By the consequence, not by a sentence of Part 227.
  If the vehicle is not an investor and nothing replaces it, the investment limit is avoided by interposing a vehicle.
  The vehicle's own purchase is not limited because 100(d) says the vehicle is not an investor, and the release's reason, as read, is that transfer.
  Assumed, not ruled.
- **Not checked by me.** The part of the release that may speak to the people behind a vehicle: I read two windows of the release text through the page reader, both truncated, and not the economic-analysis pages.
  The blind reviewer's second look reports that windows covering the whole release found no passage either way (some pages read once, by a small reader model), and points to 86 FR 3545 (locator only) for the combined offering of issuer and vehicle; I did not read that page myself.
- **Flip.** Reading A is one change: make `purchaser is within the investment limit` return TRUE when the purchaser is a vehicle (an `OR` before the investor test).
  Tests section I4 pin every date and amount; a flip fails them.

## F-503-LOOKBACK-ENDPOINT — "within N years before"

- **Site.** `the event falls within its look-back before` (l. 1136).
- **Taken.** The event is within N years before a test date if it is not after the test date and the test date is before the Nth anniversary of the event (the anniversary itself is outside), as `regcf.l4` reads Rule 501(a) (F-501A-ENDPOINT in the register).
- **Other.** The anniversary is inside.
- **Licensing text.** "within 10 years before the filing of the offering statement", "within five years" (fragments).
- **Why taken.** Consistency with the existing module's reading; no text decides.
  Tested at the anniversary, both sides.

## F-503-FILING-OR-SALE — tested at the filing, at the sale, or both

- **Site.** `the person is disqualified under Rule 503(a)` (l. 1227).
- **Taken.** From 2021-03-15 a person is disqualified if the event disqualifies as of the filing OR as of the sale, each test with its own look-back and in-effect requirement.
  So an event that arises between the filing and the sale disqualifies, and one that has lapsed by the sale still disqualifies if it held at the filing.
- **Other.** Only the later test counts (the sale replaces the filing); or both must hold.
- **Licensing text.** "within 10 years before the filing of the offering statement or such sale" and the parallel limbs (fragments); the new Instruction to paragraph (a) ("only as of the time of filing of the offering statement and not from the time of such sale", for the 20-percent holder).
- **Why taken.** The words "filing ... or such sale" are disjunctive.
  Not decided by the text: whether a disqualification that has lapsed by the sale, but held at the filing, leaves the issuer disqualified for that sale.
  The "such sale" refers back to the sale in the lead-in, which the module reads as each sale of the offering; a multi-sale offering is modelled as one sale date per case.

## F-503A6-NO-WINDOW — (a)(6) is stated without a time window

- **Site.** `the basis has a look-back` (l. 1077), `the basis requires the event to be in effect at the test time` (l. 1094).
- **Taken.** A suspension or expulsion disqualifies while it is in effect at the test point (the filing, and from 2021-03-15 the sale).
- **Other.** It disqualifies if it ever occurred; or only if in effect at the time of filing and no later.
- **Licensing text.** (a)(6) has no "within N years" clause (the tool reported none at either date).
- **Why taken.** The in-effect reading matches (a)(2), (a)(3)(i), (a)(4), (a)(5) and the second limbs of (a)(7) and (a)(8), each of which asks about the time of the filing (or of the filing or sale from 2021-03-15).
  Not checked against the full text of (a)(6) beyond the tool's report.

## F-503A78-TWO-LIMBS — (a)(7) and (a)(8)

- **Site.** `the basis is met by a look-back limb or by an in-effect limb` (l. 1108), used by `the event disqualifies the person as of the filing` and `... as of the sale`.
- **Taken.** Each paragraph has two limbs joined by "or", and either disqualifies: an order entered "within five years before" the test date (no in-effect requirement), or a pending investigation (7) or restraining order or preliminary injunction (8) in force at the test time.
- **Other.** Both together (the first version of this module, which the tests showed to be wrong for a refusal order inside the five years and no longer in effect); or only the first limb.
- **Licensing text.** (a)(7): "within five years before the filing of the information required by section 4A(b) of the Securities Act (15 U.S.C. 77d-1(b)) or such sale, was the subject of a refusal order, stop order, or order suspending the Regulation A exemption, or is, at the time of such filing or sale, the subject of an investigation or proceeding to determine whether a stop order or suspension order should be issued" (as returned); (a)(8): "entered within five years before the filing of the information required by section 4A(b) of the Securities Act (15 U.S.C. 77d-1(b)) or such sale, or is, at the time of such filing or sale, subject to a temporary restraining order or preliminary injunction".
- **Why taken.** The "or" is in the sentence.
  The limb about an investigation or restraining order has no date of its own in the model, so it is carried by the in-effect flag alone.

## F-503B1-STILL-IN-EFFECT — (b)(1) exempts an event before May 16, 2016 even if it still binds

- **Site.** `Rule 503(a) does not apply under paragraph (b)` (l. 1217).
- **Taken.** (b)(1) exempts any event that occurred or was issued before 2016-05-16, whether or not it is still in effect; this means a ten-year look-back cannot reach an event from before that date.
- **Other.** (b)(1) exempts only events that have lapsed or been spent.
- **Licensing text.** "any conviction, order, judgment, decree, suspension, expulsion or bar that occurred or was issued before May 16, 2016" (as the tool returned it; the paragraph's lead-in "Paragraph (a) of this section shall not apply:").
- **Why taken.** The words speak of when the event "occurred or was issued", not whether it still binds.
  A first version of the tests used 2011 events and every assertion about them failed, correctly under this reading.

## F-100B7-LAPSED-FIRST-RELIEF — Rule 100(b)(7) after 201(aa) has lapsed

- **Site.** `(b)(7) lead-in, first alternative — seeks to rely on the first relief for an offering initiated in its window` (l. 457), through `(b)(7) — seeks to rely on the temporary relief and was recently organized or has not complied with section 4A(b)` (l. 495), `issuer is excluded by Rule 100(b), including (b)(7)` (l. 506) and `issuer is eligible, including Rule 100(b)(7)` (l. 515).
- **Taken.** Refuse.
  For a rule date from 2021-09-01 to 2023-02-28, when the issuer seeks the relief, initiated its offering inside the first window on the expedited COVID-19 basis, and meets (b)(7)(i) or (ii), the module refuses and the refusal names both readings below.
  It does not refuse where the answer does not depend on the question: an issuer that Rule 100(b)(1)-(6) already excludes is excluded; one that is not recently organized and has complied with 4A(b), or does not seek the relief, or did not initiate in the window, or did not use the expedited basis, is eligible.
  From 2023-03-01 the text of (b)(7) is gone and nothing is excluded by it.
- **Other (A).** Still excluded: the text of (b)(7) is in force through 2023-02-28 and names (aa) for an offering initiated between 2020-05-04 and 2021-02-28, so it goes on binding such an issuer although (aa) lapsed on 2021-09-01.
- **Other (B).** Not excluded: nobody can "seek to rely" on a paragraph that has lapsed, so the first alternative has nothing to apply to from 2021-09-01.
  The first round took this one without registering it (blind review of 2026-12-22, finding 3; independent test S34b).
- **Licensing text.** (b)(7), as the page reader returned it: the issuer is excluded if it "seeks to rely on" 227.201(aa) for an offering initiated between May 4, 2020 and Feb 28, 2021, or on 227.201(bb) for one initiated between Mar 1, 2021 and Aug 28, 2022 (fragments); the amending instruction runs the text of (b)(7) "to March 1, 2023" (86 FR 3590) and that of (aa) "to September 1, 2021" (86 FR 3590-3591).
  The blind reviewer's addendum (A6) reports the same opening words twice from another reading.
  Neither text says what becomes of an exclusion that names a lapsed paragraph.
- **Why taken.** Neither reading has a sentence behind it, and they give opposite answers for an issuer that did what the text describes.
  Refusing is the stated choice where the sources do not answer, and the same one made for the financial statements of the same offering (F-RELIEF-LAPSE).
  The asymmetry at 2023-03-01 is principled: the module refuses only while the exclusion text exists and refers to a lapsed paragraph.
- **Flip.** The middle arm of `(b)(7) lead-in, first alternative` answers TRUE for (A) and FALSE for (B).
  Tests section I2 and the one changed assertion in section B2 pin both sides.

## F-3A9-DEFINITION — what makes an entity a "crowdfunding vehicle" under 270.3a-9

- **Site.** `the vehicle meets Rule 3a-9(a)` (l. 1003), which reads the first field of `CrowdfundingVehicle`; `the vehicle is excluded by Rule 100(b)(3)` (l. 1022).
- **Taken.** The definition in 3a-9(b)(2) is a condition of the safe harbour: an entity that was not formed by or on behalf of a crowdfunding issuer to conduct the offering as its co-issuer, controlled by it, is not a vehicle the safe harbour is written for, so (a) does not deem it not to be an investment company and Rule 100(b)(3) still excludes it if it would be one.
- **Other.** (b)(2) is only a label: any entity that meets (a)(1)-(9) is deemed not to be an investment company.
  The first round took this one: the field was recorded and nothing read it (blind review of 2026-12-22, finding 2; independent test S21b).
- **Licensing text.** (a) lead-in: "a crowdfunding vehicle will be deemed not to be an investment company if the vehicle:" (fragment); (b)(2): "Crowdfunding vehicle means an issuer formed by or on behalf of a crowdfunding issuer for the purpose of conducting an offering under section 4(a)(6) ... as a co-issuer with the crowdfunding issuer, which offering is controlled by the crowdfunding issuer" (fragment).
- **Why taken.** The lead-in is addressed to "a crowdfunding vehicle", a defined term, so an entity outside the definition is not one.
  Not decided by the text: whether a failure of the definition alone should also make the entity an issuer that 100(b)(3) reaches (the module says it does, if it would otherwise be an investment company).
- **Flip.** Remove the first conjunct of `the vehicle meets Rule 3a-9(a)`.
  Tests section I1 pin both sides.

## F-RELIEF-BAND-AMOUNT — "target offering amount" or the maximum, for the $107,000 to $250,000 band

- **Site.** `the offering is inside the relief band` (l. 259).
- **Taken.** The band is measured on the same aggregate as the tiers of Rule 201(t): the sales of the preceding 12 months plus the MAXIMUM offering amount the issuer will accept (Instruction 1 to paragraph (t)).
- **Other.** The band is measured on the TARGET offering amount, as its words say: an offering with a $200,000 target and a $300,000 maximum is inside the band on this reading and outside it on the module's.
- **Licensing text.** (bb), as returned (86 FR 3591, instruction 5): offerings that, with other amounts sold in the preceding 12 months, "have, in the aggregate, a target offering amount of more than $107,000, but not more than $250,000" (fragment).
  The fragment returned for (aa)(3) is "more than $107,000, but not more than $250,000" and does not include the words "a target offering amount".
  Instruction 1 to paragraph (t): "include the maximum offering amount that the issuer will accept in the calculation" (fragment).
  The release's discussion of the band, 86 FR 3539-3540 (locator only), as read through the page reader, does not say how the band's aggregate is computed, or whether an amount accepted over the target counts.
- **Why taken.** Assumed, not ruled.
  The tiers of 201(t) are themselves stated on the same phrase: the eCFR's (t) lead-in on 2021-06-01 reads (fragment as returned) "within the preceding 12-month period, have, in the aggregate, the following target offering amounts:", and Instruction 1 to (t) tells the reader to include the maximum the issuer will accept in that calculation.
  So "target offering amount" in the aggregate, in (t), already includes the maximum accepted, and the band's floor is the boundary between the (t)(1) and (t)(2) tiers; the module reads the band's identical phrase the same way.
  Instruction 1 is an instruction to paragraph (t), not to (bb) or (aa)(3), and no sentence read says it reaches them: the other reading is the plain one, and the release's own description of the band (86 FR 3539, as a helper quoted it to me) says "target offering amount" and not maximum.
- **Flip.** `the offering is inside the relief band` compares the sum of `aggregate amount sold in reliance on section 4(a)(6) during the preceding 12 months` and `target offering amount` in place of `aggregate offering amount` offering; tests section I5 pin target 200,000 with maximum 250,000 (inside on both readings) and maximum 300,000 (outside on the module's, inside on the other).

## F-PREFILING-SOLICITATION — communications before the offering statement, before 2021-03-15

- **Site.** `communication complies with Rule 206` (l. 709), its refusal arm; the permission and prohibition functions (l. 724, l. 732).
- **Taken.** Refuse for a rule date before 2021-03-15: 17 CFR 227.206 did not exist, and the text of Part 227 on those dates does not say in terms whether a communication made before the filing of the offering statement was permitted.
- **Other.** Not permitted: 203(a)(1) then had no 206 exception, and 204(a)(1) barred advertising terms of the offering other than through a notice meeting (b).
  The blind reviewer expected "not permitted" (independent test S11, written as REFUSED after she had seen the module refuse, so it passes only as a recorded disagreement).
- **Licensing text.** None in terms.
  The reviewer's reading rests on 203(a)(1), which then had no exception for a communication under 206, and on 204(a)(1), which then allowed terms of the offering only in a notice meeting (b); I did not re-read either for this question.
- **Why taken.** The refusal is the stated choice where the old text does not answer; the other reading is defensible and is a negative inference from the absence of a permission.
  Tests in section C pin the refusal.
- **Flip.** The `ELSE REFUSE` arm of `communication complies with Rule 206` answers FALSE.

## F-VEHICLE-OFFERING-COUNT — sales to a vehicle and by it, against the offering limit

- **Site.** Not modelled: no function in the module computes an issuer's 12-month total through a vehicle; `regcf.l4`'s `aggregate amount sold ... preceding 12 months` is supplied by the caller.
- **Taken.** The module is silent: a caller who has a vehicle in the offering supplies the figure it considers right.
- **Other.** (A) both the issuer's sale to the vehicle and the vehicle's onward sales count against the offering limit of 100(a)(1), so the money is counted twice; (B) only the onward sales, to the people who invest through the vehicle, count.
- **Licensing text.** None in Part 227.
  The release discusses the point at 86 FR 3542 n.478 and 3547 (locators only; none of its prose is reproduced here), and as read through the page reader it points to counting only the sales to the vehicle's own investors, which is reading (B).
  Read in part (truncated windows).
- **Why not modelled.** Offering totals are inputs in `regcf.l4` throughout; there is no vehicle in that module for a total to pass through.
  A caller supplying a total should supply the sales to the investors in the vehicle and not the sale to the vehicle as well, if reading (B) is right.

## F-303G-RELIEF-INDEPENDENT — is the 21-day relief of 303(g)(1)(ii) conditional on (g)(1)(i) and (iii)?

- **Site.** `Rule 303(g)(1)(ii) relieves the intermediary of the 21-day period` (l. 601), `the 21-day public availability requirement is met, with Rule 303(g)` (l. 615), `intermediary obligations are met, with Rule 303(g)` (l. 624), `the transaction qualifies for the section 4(a)(6) exemption, with the temporary relief` (l. 678).
- **Taken.** The relief from paragraph (a)(2) holds whenever the transaction was initiated in the first window by an issuer conducting an offering on the expedited COVID-19 basis, whether or not the intermediary also posted the (aa)(1) information prominently ((g)(1)(i)) or posted it before any sale ((g)(1)(iii)).
  Those two are separate duties of the intermediary, not encoded.
- **Other.** The relief is available only to an intermediary that does (i) and (iii).
- **Licensing text.** (g)(1)(i), (ii) and (iii), as the eCFR returned them on 2021-06-01 (fragments): "Shall prominently make publicly available on the intermediary's platform the issuer information required" "pursuant to 227.201(aa)(1);"; "Shall not be required to comply with paragraph (a)(2) of this section; and"; "Shall make the issuer information described in paragraph (g)(1)(i) of this section publicly available on the" "intermediary's platform before any securities are sold in the offering."
  Three parallel clauses under one lead-in, none conditioned on another in the words; (iii) conditions only the acceptance of commitments ("but only if" the issuer has provided the (t) or (aa)(3) information).
  The lead-in names the transaction ("initiated between May 4, 2020, and February 28, 2021") and the issuer ("conducting an offering on an expedited basis due to circumstances relating to COVID-19"), and nothing about the issuer "seeking to rely" on a paragraph.
- **Why taken.** The words are parallel, not nested.
  Assumed, not ruled.
- **Window and sunset.** The same as the first relief (F-SUNSET-ENDPOINT, F-RELIEF-CLOCKS): the transaction window is the first relief's window, and (g) was added effective 2020-05-04 and runs, on the eCFR's note, "through Sept. 1, 2021" (instruction 11 of the 2021 release, which only changes two cross-references, says "until September 1, 2021").
- **Not encoded.** (g)(1)(i) and (iii) as duties; (g)(2), the funding portal's 21-day limit on directing funds under 303(e)(3)(i); 304(e), the 48-hour cancellation and early closing in place of 304(a) and (b).
  The text of (g) and (a)(2) was read from the eCFR on 2021-01-01 and 2021-06-01 through the page reader; the release prints only the two cross-reference changes of instruction 11.
- **Flip.** Add (i) and (iii) as inputs and conjuncts of `Rule 303(g)(1)(ii) relieves the intermediary of the 21-day period`.
  Tests section J pin both edges of the window and of the text.

## F-301DE-IN-WHOLE — is the reasonable basis of 301(d) and (e) a condition of the whole transaction?

- **Site.** `the transaction qualifies for the section 4(a)(6) exemption, with the temporary relief` (l. 678), whose conjunct `the intermediary has the Rule 301(d) or (e) reasonable basis where required` (l. 552) is the test of 301(d) and (e).
- **Taken.** The whole-transaction function tests it, after the intermediary's duties, so that it answers FALSE for an issuer that previously sold, where 301(d) or 301(e) applies on the rule date and the initiation date, and the intermediary has no reasonable basis for believing that the issuer complied with section 4A(b).
- **Other.** The test is left to the caller's flag `the intermediary complies with section 4A(a) of the Securities Act and the related requirements in this part`, which `regcf.l4` reads in `(a)(3) — conducted through a single complying intermediary`.
  Then one call can carry two contradictory inputs: that flag TRUE and the reasonable-basis field FALSE, and the whole transaction answers TRUE while the module's own 301(d)/(e) test answers FALSE.
- **Licensing text.** 100(a)(3), as `regcf.l4` carries it: an intermediary that complies with section 4A(a) "and the related requirements in this part".
  301(d) and 301(e) are requirements in this part that apply to the intermediary; section B3 of the tests reads their text.
  The words do not say whether the caller's flag is meant to include them.
- **Why taken.** The function already receives both arguments the test needs (the offering, for the previous sale, and the relief facts, for the dates and the field), and a whole-transaction answer that disagrees with a test of the same module on the same facts says nothing about why.
  The blind reviewer's third look (2026-12-22) found the disagreement, at 2020-06-01 under (d) and 2021-06-01 under (e), and preferred the conjunct.
  Assumed, not ruled.
- **Flip.** Remove the conjunct and say in the function's comment and in NOTES section 5.2 that 301(d)/(e) is left to the caller's flag.
  Tests section L pins both dates and both edges of each window; its first-time-seller and not-expedited cases show that the conjunct changes nothing where 301(d) and (e) do not apply.
- **The statement, the other conjunct of this kind.** `the issuer's reliance on the temporary relief carries the prominent statement` is also a conjunct of the whole transaction, for the same reason (Rule 100(a)(4)); see F-RELIEF-STATEMENT and tests section L7.

## What is not a fork

Choices that are not interpretation, so not registered:

- Which build and which dialect: `unstable`, because `REFUSE` and `#ASSERT REFUSED` exist only there.
- How a rule date before 2016-05-16 is refused: with a `REFUSE` in every definition of this module but fourteen (`Regulation Crowdfunding is in force on the rule date`, read first; the fourteen that do not refuse are nine constants, which read nothing, and five lookups, which read only the kind of event, a person's role, or both: three take a bare Rule 503 basis, one a bare role, and `the look-back in years` the whole Rule 503 case, of which it reads the basis and, for a conviction under (a)(1), the role; they are listed in NOTES.md section 5.1), not with the unresolved assumed term that `regcf.l4` uses for its dated figures (ruling R2 of `regcf.l4`, line 135).
  A `REFUSE` is seen by `#ASSERT REFUSED` and the assumed term is not (it shows as `eval/stuck`), and this module is `unstable`-only.
  Both refuse; the difference is how a test can say so.
- Naming (`the first relief`, `the extended relief`).
- Restating the three tiers of 201(t) in the new module (the existing function refuses inside the window and its relief arm comes first).
  Agreement with the existing function outside the window is asserted.
