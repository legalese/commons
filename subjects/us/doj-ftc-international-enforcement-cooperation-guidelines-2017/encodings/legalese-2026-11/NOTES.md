# DOJ/FTC Antitrust Guidelines for International Enforcement and Cooperation (2017): notes for a reviewer

**Seat file added on 25 December 2026.** `intl-seat.l4` is an adapter for a business or person engaged in international activities, with counsel, asking what the agencies say they will do with its conduct; for chapter 5, also the person who produced information to the agencies. No seat layer is written (deferred): 49 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `intl-cases-seat.l4` repeats 349 assertions of the original cases through the seat file. Not asked (4 rules whose inputs or answer a form cannot take): `3.2: the effects exception`, `3.2: what the text says of a private damages claim`, `3: what the agencies do`, `n.80: the showing of a substantial and intended effect`.

**AGENCY ENFORCEMENT POLICY, NOT LAW.**
These guidelines say how the Department of Justice and the Federal Trade Commission will exercise their enforcement discretion in matters with an international dimension.
They do not say what a court must hold, and nothing in this encoding does either.
Every result names what the agencies (or the Department, or the FSIA, or a statute as the 2017 text summarises it) say, with the sentence's own modal; none says lawful, unlawful, illegal or violates.

## 1. Status and what was checked

Status: `draft`, version 0.1.0, written 2026-11-26 by one encoder working alone from the brief.
No domain expert has read it.
On 2026-11-26 a fresh agent wrote an independent test pass (section 13) and another made an adversarial review of the finished row (section 14); what each found, and what was done with it, is in those sections.
Before the first commit, when no test had been written, a reviewer model read the rule modules and asked for five changes and one check; all were made, and section 12 lists them.

What was checked, and how:

- The source is `../../registers/source-bundle/2017-international-enforcement-cooperation-guidelines.txt`, a `pdftotext` extraction of the 55-page PDF (text sha256 `de4b5c64…`, recomputed 2026-11-26 and equal to the `.meta.json`; PDF sha256 `5c9949b1…`, from the `.meta.json`).
  It was read in full, the 176 footnotes included.
- Quotations were checked by a script against that text, not against the PDF (the meta file warns that the extraction is not the authentic text).
  The script took every double-quoted span of six characters or more in the modules' comments, normalised quotation marks and spaces, and searched it in the flattened text; a span not found whole was matched in pieces of two words or more, in order, across the footnotes of a page break.
  For each quotation it also checked that the page it was found on is among the `[pdf page N]` pages cited in the same comment block.
  The last run over the modules (`intl-*.l4`), on 2026-11-26 after the review fixes, checked 242 quotations with 0 problems; thirteen of them matched only in pieces, across a page break or a footnote marker, and each was read by hand.
  The runs before it led to the corrections listed at the end of section 12.
  The same script was run over this file, one line at a time, so that each line's `[pdf page N]` cites were checked against its quotations: every span it did not find is one of this encoding's own labels ("NOTHING probes"), a phrase of the brief, or a quotation from another document named beside it (the DOJ index page, the 2023 Merger Guidelines, the subject's `SOURCE-LICENSE.md`, and the second commit's subject in section 12); the one page it flags is slip 2 of section 7, where "Improvements" is quoted from the pages the line names, not from the page of the slip.
  Rerun after sections 13 and 14 were added: the further spans it did not find are the coordinator's words, the independent test file's comments, commit subjects, result and field names of this encoding, and the reading words "unless" and "no foreign commerce" in the fork register; the further page it flags is the F27 row, where "unless" is that reading word, not a quotation.
  The page ranges in the coverage tables have no `[pdf page N]` marker: those of the sections and Examples were computed by a second script from the headings and page markers of the source, and those of the list items by searching each item's opening words.
  The scripts are in the session's scratch folder, not in this row.
- `check.sh` was run with both builds; its output is in section 8.
- `check.sh` was shown able to fail, in a scratch copy of this folder on 2026-11-26: with `intl-tests.l4` expected at 40 instead of 39 it printed `<- differs from expected` and exited 1; with `L4=/nonexistent/l4` it exited 2; with the unstable build given as `L4_MAIN` it exited 2.
  `intl-tests-red.l4` holds six wrong assertions, and both builds fail all six.
- The footnote table of section 6 was generated by a script from a list of the 176 footnotes found in the source (each footnote's first line and its page), and recounted: 176 rows, no number missing or repeated, every page as the source has it.
  The dispositions were assigned by reading the footnotes; 31 were read in full, and the full text of every footnote first classed `authority` was then searched for "supra", "infra", the agencies' names and modal verbs, which moved n.133 (a cross-reference) and n.173 (a sentence on grand jury powers) out of `authority`.
  The recount checks numbers and pages, not dispositions.

**Whether the guideline is in force** (what was read at source, and what was only reported):

| fact | how it is known |
| --- | --- |
| The 2017 International Guidelines are listed among the DOJ's current guidelines. | Read at source by the parent session on 2026-11-25: `https://www.justice.gov/atr/guidelines-and-policy-statements-0`, page "Updated November 17, 2025" (the `in_force_check` field of the `.meta.json`). Not re-read by this encoder, who fetched nothing. |
| They "replace the 1995 Antitrust Enforcement Guidelines for International Operations". | Read at source: 1 [pdf page 4], lines 74-77 of the extraction. The 1995 text was not read. |
| Other DOJ and FTC guidelines "are not qualified, modified, or otherwise amended" by their issue. | Read at source: 1 [pdf pages 6-7]. |
| Documents the text cites that have since been replaced or withdrawn. | Section 11. |

**"No independent rights or obligations."**
The coordinator's common brief for this batch (`BRIEF-COMMON.md`, item 6) says the guideline creates "no independent rights or obligations".
Those words are **not in this text**: a search of the extraction for "independent rights" finds nothing.
This text's own disclaimers are these, and the header comment of `intl-nouns.l4` carries the first two:

- 1 [pdf page 7]: the guidelines "are not intended to, do not, and may not be relied upon to create any rights, substantive or procedural, enforceable at law by any party in any matter, civil or criminal".
- 1 [pdf page 6]: "No set of guidelines could possibly indicate how the Agencies will assess the particular facts of every case"; n.5: the outcome "depends on the specific facts and circumstances of the case".
- 1 [pdf page 6]: users "should rely on qualified counsel", and those wanting more specific statements of enforcement intentions should use the Department's Business Review procedure or the Commission's Advisory Opinion procedure (n.7, n.8).

The result types carry the disclaimer by being named for what a sentence of the text says (`What section 4.2.2 says of foreign sovereign compulsion`), never for a legal status of the conduct.
This row has no copy of `SOURCE-LICENSE.md` beside its modules: the subject-level file is the pointer, as in the IP row, whose NOTES record that the coordinator said no row copy is needed.
That subject-level file has a slip of its own (section 7).

## 2. Seat

The text says whom it is written for: "updated guidance to businesses engaged in international activities" (1 [pdf page 4]), who "should rely on qualified counsel" (1 [pdf page 6]).
So the seat is a business or person engaged in international activities, with counsel, asking what the agencies say they will do with its conduct; for chapter 5, also the person who produced information to the agencies, asking what the agencies say they will do with it.
It is never an official: no result tells the agencies what to do, and every result reports what the agencies say of themselves.
There is no separate seat layer (no `@export` functions written for the seat); as in the IP row, that is deferred.

## 3. Target and builds

Target compiler: `main` (the stable `l4`), build 1.6.112 cached by `fetch-main-l4.sh`, whose `--version` prints `1.6.112 (main, e4f4bf3, 2026-11-18)`.
The encoding is also checked with the unstable build `unstable-20261125-82a76fe (unstable, 82a76fe, 2026-11-25)`.
Run it as `L4=<unstable l4> L4_MAIN=<main l4> ./check.sh`; with no `L4_MAIN`, `fetch-main-l4.sh` fetches the newest main build.
The main run has `JL4_LIBRARY_PATH` unset.
Both builds print a warning about two differing copies of `prelude` (the embedded one is chosen over one in the XDG data folder); it is a fact of this machine, not of the modules, and `check.sh` does not count it.

The main dialect was kept throughout: no `REFUSE`, no `TYPICALLY`, no sets, no section `GIVEN`, every `NOT` bracketed, `WHEN JUST x` rather than `JUST _`, every `#ASSERT` on one line, and records built with named fields (`WITH`) in the tests.

## 4. Scope

**Encoded** (every result keeps its sentence's modal and speaker):

- Chapter 2, only the statements that are tests the text itself states (fork F28): the two determinations after which the agencies "apply the same substantive rules to all cases" (2); the scope of the guidelines within Section 5 of the FTC Act (2.2, "only"); what the agency may seek against a transaction that would violate Section 7 (2.3); what the agencies may seek against a transaction outside the HSR Act (2.4); the NCRPA's limit to actual damages for a notified venture and its joint-production condition (2.7); the Webb-Pomerene exemption's limits (2.8); the four standards for an export trade certificate of review, what fraud and scope do to it, and the limits on certified conduct (2.9); trade-dispute settlements and officials' encouragement (2.12).
- Chapter 3: how the FTAIA bears on each statute (3); whether the conduct involves import commerce and the four kinds of commerce (3.1, 3.2; F1, F2); what the FTAIA does with each kind; the three findings (direct, substantial, reasonably foreseeable) and "gives rise to", which depends on the claim (F3); the effects exception with Section 6a's export-only limit (F19); what the agencies do (3 and n.82, F4); the private damages sentences (F24); n.80's earlier test and the agencies' view; n.93's two readings of "direct", reported (F13); n.100's leniency restitution; U.S. government financing and purchasing (3.3, F6).
- Section 4.1: a report of the comity considerations present, never a weighing (F9); when no conflict of law exists, with n.144 on blocking statutes (F7); a foreign authority's action "will not preclude" the agencies'.
- Section 4.2: the FSIA's definition of a foreign state, commercial activity by nature, the three limbs of the commercial activity exception, the shield and its qualifier, state-owned enterprises (4.2.1; F10, F26); the formal representation of compulsion, the statements against the defense, and the bottom line (4.2.2; F11, F12); act of state (4.2.3); petitioning of sovereigns (4.2.4; F14).
- Chapter 5, the sentences that say what the agencies or the Department may, will, will not or cannot do (F16): cooperation by the state of the investigations (5, n.138); compelled production, blocking statutes and Second Requests (5.1.1; F15); sharing by kind of information, with waivers, understandings of confidentiality and the IAEAA's exclusion of HSR materials (5.1.4 with 2.6 and 5.1.3; F17, F18); what refusing a waiver does; privileged information and information received under a waiver; remedies that reach outside the United States, and cooperation on remedies when several authorities investigate the same matter (5.1.5); a request from Congress (n.151); grand jury secrecy and leniency confidentiality (5.2, F27); a leniency applicant's required production (5.2).

**Reported, never weighed**: the comity considerations of 4.1; the statements against the defense of 4.2.2; the limits of 2.8 and 2.9; the standards of 2.9 not shown.

**Inputs, never computed**: every finding the text leaves to the agencies or a court.
The FTAIA findings are three-valued (`MAYBE BOOLEAN`: not yet determined, found to hold, found not to hold; F8).
Whether the conduct is "commercial", whether a statute applies, whether a measure is a command, whether petitioning is a sham, whether a remedy is needed or consistent with comity, and the rest are booleans or enums the caller supplies, each named as the finding it is (lesson 5 of the brief).

**Answers NOTHING** where the text states no outcome.
Every NOTHING branch in the rule modules has a boundary test that reaches it (section 8, "NOTHING probes").
There are no numeric inputs, so the brief's case of an impossible input (a share outside 0 to 100) does not arise; inputs that contradict each other are read in a stated order (F29).

**Not encoded**: the statutes' prohibitions and penalties as such (2.1, 2.3, 2.5, 2.10, 2.11; penalties in 2.1 and 2.4); dated figures (HSR thresholds, n.32; the 2016 penalty limit, n.38; ACPERA's sunset, n.41); foreign law (n.55, n.172); statutes the text only mentions (n.30, n.59); chapter 1; 5.1.2; the descriptive parts of 5, 5.1.3 and 5.2; Example H; Annex 1.
Section 6 gives each its reason.

## 5. Modules

| module | what it holds | assertions |
| --- | --- | --- |
| `intl-nouns.l4` | Types only: every record and enum the rules read, in the text's order. | 0 |
| `intl-statutes.l4` | Chapter 2: 2, 2.2, 2.3, 2.4, 2.7, 2.8, 2.9, 2.12. | 0 |
| `intl-foreign-commerce.l4` | Chapter 3: 3, 3.1, 3.2, n.80, n.82, n.93, n.100, 3.3. | 0 |
| `intl-comity.l4` | Section 4.1, with n.144. | 0 |
| `intl-foreign-government.l4` | Sections 4.2.1 to 4.2.4. | 0 |
| `intl-cooperation.l4` | Chapter 5, with 2.6's HSR exclusion and n.151. | 0 |
| `intl-tests.l4` | Illustrative Examples A to G as fixtures. | 39 |
| `intl-tests-boundaries.l4` | Both sides of every distinction, every branch, a discriminating case per fork where there is one, and a flip of every field no rule reads. | 250 |
| `intl-tests-red.l4` | Six positive controls, each wrong on purpose. | 6, all failing |
| `tests-independent.l4` | The independent test pass (section 13), written by a fresh agent from the text. | 160: 159 satisfied, 1 failing on purpose (line 299) |

The exported names are the rule names in each module, each prefixed by its section (`3.2: the effects exception`, `4.2.2: foreign sovereign compulsion`); a later independent test file can be written against them.

## 6. Coverage

Dispositions: `encoded` (a rule reads it), `inert` (framing, description or practice that states no test; the reason is given), `out of scope` (with a reason), `dated` (a figure, date or list the text gives as of 2017, not encoded as current), `authority` (for footnotes: a citation for a body sentence, with no rule of its own; the body sentence's disposition governs), `cross-reference` (for footnotes: a pointer to another section).

### Sections, subsections and list items

| part | pdf pages | disposition | where, and why |
| --- | --- | --- | --- |
| 1 Introduction | 4-7 | inert | Purpose, audience, the 1995 replacement, the disclaimers (section 1). States no test. |
| 2 preamble | 7 | encoded | `2: the substantive rules the agencies apply`. Nationality is read by no rule. |
| 2.1 Sherman Act | 7-8 | inert | A summary of sections 1, 2 and 6a and their penalties; the penalties are not encoded (n.15). Section 6a is chapter 3's. |
| 2.2 FTC Act | 8-9 | encoded | `2.2: the guidelines pertain to the Commission's authority under` ("only"). The rest of 2.2 describes the Act. |
| 2.3 Clayton Act | 9-10 | encoded in part | `2.3: a transaction that would violate Section 7` (added on the adversarial review, section 14). The rest is a summary of the Act, Section 7 on mergers and acquisitions above all. |
| 2.4 HSR Act | 10-12 | encoded in part | `2.4: what the agencies may seek against a transaction` (F25). The waiting periods and penalties are left out: the text says the Act and Rules "should be consulted directly" [pdf page 12], and the thresholds and penalty limits are dated (n.32, n.38). |
| 2.5 ACPERA | 12-13 | inert, dated | Its damages limit is a test, but n.41 says the provision was "currently set to expire ... on June 22, 2020"; encoding it would encode a dated statement as current, and the text cannot say what happened after (open question 2). |
| 2.6 IAEAA | 13 | encoded in part | The HSR exclusion is in `5.1.4: sharing the information with the foreign authority`, where 5.1.3 repeats it. The 1999 agreement with Australia is dated (n.48). |
| 2.7 NCRPA | 14-15 | encoded | `2.7: damages against a notified venture` (F20). |
| 2.7, the two conditions (1) and (2) for joint production ventures | 14-15 | encoded | Two fields of `Notified venture under the NCRPA (2.7)`. |
| 2.8 Webb-Pomerene Act | 15 | encoded | `2.8: the limits of the exemption that the association meets`, `2.8: the Webb-Pomerene exemption` (F21). |
| 2.9 ETC Act | 15-17 | encoded | `2.9: conduct under a certificate`, `2.9: the limits that remain on the certified conduct` (F22). Title II (banking) is out of scope (n.59); the Commerce Department's guidance is inert (n.69). |
| 2.9, the four standards 1 to 4 | 16 | encoded | `2.9: the standards the applicant has not shown`, one field each. |
| 2.10 Wilson Tariff Act | 18 | inert | A summary of the statute; no test the guidelines state. |
| 2.11 Trade Act Section 301 | 18 | inert | A summary of the statute; no test the guidelines state. |
| 2.12 Tariff Act | 18-19 | encoded | `2.12: a trade-dispute settlement` (F23), `2.12: officials' involvement in the measures`. |
| 3 preamble, and Section 6a as quoted | 19-21 | encoded | `3: how the FTAIA bears on`, `3: what the agencies do` (F4), `n.80: the showing of a substantial and intended effect` (F13); Section 6a's limbs are the enum `Commerce an effect is on (3.2)` and its last sentence is in `3.2: the effects exception`. |
| 3.1 Import commerce | 22-23 | encoded | `3.1: the challenged conduct itself involves U.S. import commerce` (F1), `3: the commerce the conduct involves` (F2), `3: what the FTAIA does with the conduct`. The four facts 3.1 says do not decide it are fields no rule reads. |
| 3.2 Non-import foreign commerce | 24-29 | encoded | `3.2: the effect is direct, substantial, and reasonably foreseeable` (F5, F8), `3.2: the effect gives rise to the claim` (F3), `3.2: the effect meets the effects exception for the claim`, `3.2: the effects exception` (F19), `3.2: what the text says of a private damages claim` (F24), `n.93: what the text says of a reading of direct`, `n.100: restitution to a victim`. Example C's guidance on the findings (that sale through integrators does not make an effect indirect, that substantiality "is not a question of proportion", the relative size of the component) is about how a finding is made, and is inert: the findings are inputs. |
| n.100, the three kinds of commerce (i) to (iii) | 29 | encoded | One field of `Victim of an offense reported under the leniency policy (n.100)` names all three. |
| 3.3 U.S. government financing or purchasing | 29-30 | encoded | `3.3: U.S. government interests` (F6), `3.3: what the agencies may do`, `3.3: whether the case may qualify for redress`. |
| 3.3, the three forms the involvement "could include", and the two that do not suffice | 30 | encoded | The enum `U.S. government involvement in a transaction (3.3)`. |
| 4 heading | 30 | inert | A heading with no text of its own. |
| 4.1 Comity | 30-32 | encoded | `4.1: the comity considerations that are present` (F9), `4.1: whether a conflict of law exists` (F7), `4.1: what a foreign authority's investigation or action does, if there is one`. That a decision to proceed "represents a determination that the importance of antitrust enforcement outweighs any relevant foreign policy concerns" [pdf page 31] is the agencies' own determination, and is not computed. |
| 4.1, the five factors of the list | 31 | encoded | Five of the seven values of `Comity consideration (4.1)`; the other two are the paragraph's first consideration and the "Second" discussion's. |
| 4.2 preamble | 32 | inert | Introduces the four doctrines; n.109 is quoted in the module header. |
| 4.2.1 Foreign sovereign immunity | 33-35 | encoded | `4.2.1: the entity is a foreign state under the FSIA` (F10), `4.2.1: the activity is commercial`, `4.2.1: the commercial activity exception applies`, `4.2.1: foreign sovereign immunity` (F26), `4.2.1: the commercial activities of a state-owned enterprise`. |
| 4.2.1, exceptions a to f | 33 | encoded in part | Exception b (commercial activity) is encoded; a and c to f are listed without their conditions, so they are reported in the qualifier of the shield result (`subject to its other enumerated exceptions`), not tested. |
| 4.2.1, the three limbs of the commercial activity exception | 34 | encoded | Three fields of `Action against a foreign state (4.2.1)`; limb 1 carries n.115's "substantial contact". |
| n.112, the three elements of an agency or instrumentality | 33 | encoded | Four fields of `Entity before the FSIA (4.2.1)` (element 2 has two alternatives). |
| 4.2.2 Foreign sovereign compulsion | 35-37 | encoded | `4.2.2: how the agencies regard the representation`, `4.2.2: the statements against the defense that the facts engage`, `4.2.2: foreign sovereign compulsion` (F11, F12). |
| 4.2.2, the three criteria (First, Second, Third) | 36-37 | encoded | Fields of `Facts of foreign sovereign compulsion (4.2.2)`, and values of `Statement against the defense of foreign sovereign compulsion (4.2.2)`. |
| 4.2.3 Act of state | 38-39 | encoded | `4.2.3: act of state`. |
| 4.2.3, the three conditions (1) to (3) | 39 | encoded | Three fields of `Facts of an act of state (4.2.3)`. |
| 4.2.4 Petitioning of sovereigns | 39 | encoded | `4.2.4: petitioning of sovereigns` (F14). |
| 5 preamble | 40-41 | encoded in part | `5: cooperation with the foreign authority`, with n.138. The rest describes the value and practice of cooperation (inert, F16). |
| 5.1 heading paragraph | 41 | inert | Describes the agencies' investigations. |
| 5.1.1 Investigative tools | 41-43 | encoded in part | `5.1.1: whether the agencies may compel production` (F15), `5.1.1: what the mere existence of a blocking statute does`, `5.1.1: what compliance with a Second Request requires`. Voluntary requests "When practical and consistent with enforcement objectives" [pdf page 41], and "may seek to work with the foreign authority involved as appropriate" when compulsory measures for information located abroad "are warranted" [pdf page 43], are not encoded: each is a permission whose only condition is the agencies' own judgment, which no input can state (F16). The considerations before compulsory measures are used describe practice (inert). |
| 5.1.2 Confidentiality | 43-45 | encoded in part | `n.151: an information request from Congress` (added on the adversarial review, section 14). The rest is a summary of the confidentiality statutes and FOIA; its bearing is 5.1.4's "confidentiality obligations generally prohibit", which cites it (n.162). |
| 5.1.3 Legal bases for cooperation | 45-46 | encoded in part | The IAEAA route and its HSR exclusion are in `5.1.4: sharing the information with the foreign authority`. That cooperation needs no formal arrangement is a description (inert). |
| 5.1.4 Types of information and waivers | 47-48 | encoded | `5.1.4: sharing the information with the foreign authority` (F17, F18), `5.1.4: what refusing a waiver does to the investigation`, `5.1.4: what the agencies say of information from a foreign authority`. What a waiver contains and what it enables are descriptions (inert). |
| 5.1.5 Remedies | 50-51 | encoded | `5.1.5: a remedy that includes conduct or assets outside the United States`, and `5.1.5: several authorities investigating the same transaction or conduct` (its "may cooperate", added on the adversarial review, section 14). The rest describes cooperation on remedies (inert). |
| 5.2 Criminal investigations | 52-54 | encoded in part | `5.2: sharing criminal investigation information` (F27), `5.2: a leniency applicant's materials`. MLATs, coordinated dawn raids, Red Notices and extradition are descriptions of practice (inert). |
| Annex 1 Defined terms | 55 | inert | A list of abbreviations. The FTAIA's name there is "Improvements" (section 7). |

Counts (44 rows, recounted by script): encoded 26, encoded in part 7 (the row names the part left inert and why), inert 10, inert and dated 1.
No part is `out of scope` or `deferred`; the foreign law and the statutes the text only mentions are footnotes, counted below.

### The Illustrative Examples

| Example | pdf pages | disposition | fixtures |
| --- | --- | --- | --- |
| A price fixing of Widget X | 23 | encoded | Import commerce; the small-portion variant; what the FTAIA does; what the agencies do; n.80. |
| B shipping services | 23-24 | encoded | Closely connected services; the second limb alone; the supplied "likely" effect meets the effects exception. |
| C price-fixed components | 25-27 | encoded | Wholly foreign; NOTHING before the findings; met with all three; not met with proximate cause found not to hold; n.80 both ways. |
| D a foreign output cut | 27-28 | encoded | Wholly foreign; the supplied "appears" effect on interstate commerce meets the exception for both sovereign claims. |
| E production cutbacks | 37 | encoded | Gamma acknowledged; Alpha and Beta not, with the three statements their facts engage. |
| F a complaint to a foreign ministry | 39-40 | encoded | "Will not challenge"; the counterfactual for a U.S. entity. |
| G a merger reviewed in six jurisdictions | 49-50 | encoded | HSR-filed confidential information: provided to Alpha, Beta and Gamma under their waivers (the understanding constructed); for Delta and Epsilon, with no waiver, confidential information generally prohibited while public and agency non-public information may be shared; cooperation in parallel investigations and after Delta and Epsilon close theirs. |
| H a negotiated divestiture | 51-52 | inert | Describes a negotiated remedy; it states no outcome the body turns into a rule. |

Counts: encoded 7, inert 1.

### The footnotes

Every footnote appears exactly once.

| footnote | pdf page | disposition | what it is, and where |
|---|---|---|---|
| n.1 | 4 | authority | chapter 1 quotation (Supreme Court) |
| n.2 | 4 | authority | chapter 1 quotation (Supreme Court) |
| n.3 | 4 | cross-reference | to 3.1 and 3.2, on "commerce with foreign nations" |
| n.4 | 5 | authority | chapter 1 (ICN guidance) |
| n.5 | 6 | inert | the outcome depends on the facts; recorded in every module header |
| n.6 | 6 | inert | advice to users on private and state enforcement |
| n.7 | 6 | authority | business review and advisory opinion rules (chapter 1) |
| n.8 | 6 | authority | business review and advisory opinion rules (chapter 1) |
| n.9 | 7 | cross-reference | to chapters 3 and 4, from the rule of chapter 2 |
| n.10 | 7 | cross-reference | to chapters 3 and 4, from the rule of chapter 2 |
| n.11 | 7 | authority | 2.1 Sherman Act sections (2.1 inert) |
| n.12 | 7 | authority | 2.1 Sherman Act sections (2.1 inert) |
| n.13 | 7 | authority | 2.1 Sherman Act sections (2.1 inert) |
| n.14 | 7 | cross-reference | Section 6a; to 2.9, 3.1, 3.2 |
| n.15 | 8 | inert | criminal fines, probation and sentencing (penalties are not encoded) |
| n.16 | 8 | authority | 2.1 and 2.2 statute sections |
| n.17 | 8 | authority | 2.1 and 2.2 statute sections |
| n.18 | 8 | authority | 2.1 and 2.2 statute sections |
| n.19 | 8 | authority | 2.1 and 2.2 statute sections |
| n.20 | 9 | authority | 2.2; cites the FTC 2015 Section 5 statement (not checked: section 11) |
| n.21 | 9 | authority | 2.2 statute sections |
| n.22 | 9 | authority | 2.2 statute sections |
| n.23 | 9 | inert | 2.3: the Clayton Act definitions of commerce and person |
| n.24 | 9 | inert | 2.3: the asset acquisition clause |
| n.25 | 9 | dated | 2.3: the 2010 Horizontal Merger Guidelines (since replaced: section 11) |
| n.26 | 10 | authority | 2.3 statute sections |
| n.27 | 10 | authority | 2.3 statute sections |
| n.28 | 10 | authority | 2.3 statute sections |
| n.29 | 10 | authority | 2.3 case |
| n.30 | 10 | out of scope | Robinson-Patman Act, a statute the text only mentions |
| n.31 | 11 | inert | 2.4: Section 7 reaches beyond HSR; allocation between the agencies |
| n.32 | 11 | dated | 2.4: annually adjusted HSR thresholds |
| n.33 | 11 | authority | 2.4 statute and rule sections |
| n.34 | 11 | authority | 2.4 statute and rule sections |
| n.35 | 11 | authority | 2.4 statute and rule sections |
| n.36 | 11 | authority | 2.4 statute and rule sections |
| n.37 | 12 | authority | 2.4 statute and rule sections |
| n.38 | 12 | dated | 2.4: the 2016 civil penalty figure |
| n.39 | 12 | authority | 2.4 statute and rule sections |
| n.40 | 12 | authority | 2.4 statute and rule sections |
| n.41 | 12 | dated | 2.5: ACPERA sunset date (22 June 2020) |
| n.42 | 12 | authority | 2.5 leniency policy and ACPERA (n.100 cites n.42) |
| n.43 | 12 | authority | 2.5 leniency policy and ACPERA (n.100 cites n.42) |
| n.44 | 13 | authority | 2.6 IAEAA |
| n.45 | 13 | inert | 2.6: generalised legal assistance treaties (to 5.1.3, 5.2) |
| n.46 | 13 | inert | 2.6: what IAEAA agreements must contain |
| n.47 | 13 | authority | 2.6: 15 U.S.C. 6204(1), for the encoded HSR exclusion |
| n.48 | 13 | dated | 2.6: the 1999 agreement with Australia |
| n.49 | 14 | authority | 2.7 NCRPA sections |
| n.50 | 14 | authority | 2.7 NCRPA sections |
| n.51 | 14 | authority | 2.7; cites the 2017 IP, 2000 Collaborations, 1996 Health Care texts (section 11) |
| n.52 | 15 | authority | 2.7: 15 U.S.C. 4306(2), the encoded joint-production condition |
| n.53 | 15 | authority | 2.8 Webb-Pomerene sections |
| n.54 | 15 | authority | 2.8 Webb-Pomerene sections |
| n.55 | 15 | out of scope | 2.8: European decisions (foreign law) |
| n.56 | 15 | inert | 2.8: where filings are published |
| n.57 | 15 | authority | 2.9 ETC Act |
| n.58 | 16 | authority | 2.9 ETC Act |
| n.59 | 16 | out of scope | 2.9: Title II banking provisions, "not discussed further" |
| n.60 | 16 | authority | 2.9 ETC Act Title III |
| n.61 | 16 | cross-reference | 2.9: Section 6a; to chapter 3 |
| n.62 | 16 | authority | 2.9 sections and report, for the encoded certificate rules |
| n.63 | 16 | authority | 2.9 sections and report, for the encoded certificate rules |
| n.64 | 17 | authority | 2.9 sections and report, for the encoded certificate rules |
| n.65 | 17 | authority | 2.9 sections and report, for the encoded certificate rules |
| n.66 | 17 | authority | 2.9 sections and report, for the encoded certificate rules |
| n.67 | 17 | authority | 2.9 sections and report, for the encoded certificate rules |
| n.68 | 17 | authority | 2.9 sections and report, for the encoded certificate rules |
| n.69 | 17 | inert | 2.9: Commerce Department guidance on certificates |
| n.70 | 18 | authority | 2.10 Wilson Tariff Act (2.10 inert) |
| n.71 | 18 | authority | 2.10 Wilson Tariff Act (2.10 inert) |
| n.72 | 18 | authority | 2.11 Trade Act Section 301 (2.11 inert) |
| n.73 | 18 | authority | 2.11 Trade Act Section 301 (2.11 inert) |
| n.74 | 18 | authority | 2.12 Tariff Act and trade laws |
| n.75 | 19 | authority | 2.12 Tariff Act and trade laws |
| n.76 | 19 | authority | 2.12: 1986 letter on a suspension agreement |
| n.77 | 19 | authority | 2.12: Socony-Vacuum, for the encoded officials sentence |
| n.78 | 20 | authority | chapter 3: Hartford Fire; Section 6a and 5(a)(3) |
| n.79 | 20 | authority | chapter 3: Hartford Fire; Section 6a and 5(a)(3) |
| n.80 | 20 | encoded | the earlier test and the agencies' view: `n.80: the showing of a substantial and intended effect` |
| n.81 | 21 | authority | Section 6a |
| n.82 | 21 | encoded | merits or jurisdiction: in the not-proceed result of `3: what the agencies do` |
| n.83 | 22 | authority | 3.1: Commerce Clause and Sherman Act section 1 |
| n.84 | 22 | cross-reference | to 3.2 |
| n.85 | 22 | authority | 3.1 cases (Minn-Chem, Hsiung, Carpet Group) |
| n.86 | 22 | authority | 3.1 cases (Minn-Chem, Hsiung, Carpet Group) |
| n.87 | 22 | authority | 3.1 cases (Minn-Chem, Hsiung, Carpet Group) |
| n.88 | 23 | authority | 3.1 cases (Minn-Chem, Hsiung, Carpet Group) |
| n.89 | 24 | cross-reference | Example B, to 3.2 |
| n.90 | 24 | authority | 3.2: Empagran, Animal Science |
| n.91 | 24 | authority | 3.2: Empagran, Animal Science |
| n.92 | 24 | authority | 3.2: Empagran, Animal Science |
| n.93 | 24 | encoded | the reading of "direct": `n.93: what the text says of a reading of direct` |
| n.94 | 25 | authority | 3.2: substantiality, foreseeability cases |
| n.95 | 25 | authority | 3.2: substantiality, foreseeability cases |
| n.96 | 27 | authority | Example C: Hsiung |
| n.97 | 28 | authority | Example D: House report on spillover effects |
| n.98 | 28 | authority | 3.2: gives rise to (Empagran, Lotes) |
| n.99 | 28 | authority | 3.2: gives rise to (Empagran, Lotes) |
| n.100 | 29 | encoded | leniency restitution: `n.100: restitution to a victim` |
| n.101 | 29 | authority | 3.2: Empagran, Motorola Mobility |
| n.102 | 29 | authority | 3.3: Anderson, Concentrated Phosphate |
| n.103 | 30 | authority | 4.1: Hilton v. Guyot |
| n.104 | 30 | inert | 4.1: the agencies follow OECD and ICN recommendations on comity |
| n.105 | 31 | authority | 4.1 cases |
| n.106 | 31 | authority | 4.1 cases |
| n.107 | 31 | cross-reference | 4.1, to chapter 5 |
| n.108 | 32 | authority | 4.1: Hartford Fire, on conflict |
| n.109 | 32 | inert | 4.2: investigation may still be needed (quoted in the module header) |
| n.110 | 33 | authority | 4.2.1: FSIA, Amerada Hess |
| n.111 | 33 | authority | 4.2.1: FSIA, Amerada Hess |
| n.112 | 33 | encoded | FSIA definition of foreign state: `4.2.1: the entity is a foreign state under the FSIA` |
| n.113 | 33 | authority | 4.2.1 FSIA sections |
| n.114 | 33 | authority | 4.2.1 FSIA sections |
| n.115 | 34 | encoded | substantial contact, in limb 1 of the commercial activity exception |
| n.116 | 34 | authority | 4.2.1: FSIA sections, Dunhill, Weltover |
| n.117 | 34 | authority | 4.2.1: FSIA sections, Dunhill, Weltover |
| n.118 | 34 | authority | 4.2.1: FSIA sections, Dunhill, Weltover |
| n.119 | 34 | authority | 4.2.1: FSIA sections, Dunhill, Weltover |
| n.120 | 35 | authority | 4.2.1: OBB Personenverkehr (misspelt in the text: section 7) |
| n.121 | 35 | inert | 4.2.2: cases; compulsion is distinct from the state action doctrine |
| n.122 | 35 | authority | 4.2.2: Hartford Fire |
| n.123 | 36 | encoded | discretionary conduct: in `4.2.2: the statements against the defense that the facts engage` |
| n.124 | 36 | encoded | unsupported or ambiguous statements: `4.2.2: how the agencies regard the representation` |
| n.125 | 37 | authority | 4.2.2: Linseman |
| n.126 | 37 | cross-reference | 4.2.2, to 4.2.1 |
| n.127 | 37 | encoded | comity in every compulsion case: in the not-satisfied result of `4.2.2: foreign sovereign compulsion` |
| n.128 | 38 | authority | 4.2.3 cases |
| n.129 | 38 | authority | 4.2.3 cases |
| n.130 | 38 | authority | 4.2.3 cases |
| n.131 | 38 | authority | 4.2.3 cases |
| n.132 | 38 | authority | 4.2.3 cases |
| n.133 | 39 | cross-reference | 4.2.3: Dunhill, and cf. 4.2.1 |
| n.134 | 39 | authority | 4.2.4: Noerr-Pennington cases |
| n.135 | 39 | authority | 4.2.4: Noerr-Pennington cases |
| n.136 | 39 | authority | 4.2.4: Noerr-Pennington cases |
| n.137 | 39 | authority | 4.2.4: Noerr-Pennington cases |
| n.138 | 41 | encoded | cooperation after either authority has closed its investigation: a value of `State of the investigations (5)`, read by `5: cooperation with the foreign authority` |
| n.139 | 41 | inert | 5: no joint investigations (practice) |
| n.140 | 42 | authority | 5.1.1: CID and subpoena authority, and the HSR Act in merger investigations |
| n.141 | 42 | authority | 5.1.1: CID and subpoena authority |
| n.142 | 42 | authority | 5.1.1: CID and subpoena authority |
| n.143 | 42 | cross-reference | 5.1.1, to the HSR Act ("Section 2.2.4", a slip for 2.4: section 7) |
| n.144 | 42 | encoded | blocking statutes and comity: `4.1: whether a conflict of law exists` |
| n.145 | 43 | authority | 5.1.1: Criminal Resource Manual |
| n.146 | 43 | authority | 5.1.2 confidentiality statutes (5.1.2 inert) |
| n.147 | 43 | authority | 5.1.2 confidentiality statutes (5.1.2 inert) |
| n.148 | 44 | authority | 5.1.2 confidentiality statutes (5.1.2 inert) |
| n.149 | 44 | authority | 5.1.2 confidentiality statutes (5.1.2 inert) |
| n.150 | 44 | inert | 5.1.2: privacy, requests from Congress, protective orders |
| n.151 | 44 | encoded | 5.1.2: requests from Congress, `n.151: an information request from Congress`; privacy and protective orders are inert |
| n.152 | 44 | inert | 5.1.2: privacy, requests from Congress, protective orders |
| n.153 | 44 | authority | 5.1.2 FOIA |
| n.154 | 45 | authority | 5.1.2 FOIA |
| n.155 | 45 | authority | 5.1.2 FOIA |
| n.156 | 45 | dated | 5.1.3: the cooperation agreements in force in 2016 |
| n.157 | 45 | authority | 5.1.3 best-practice documents |
| n.158 | 46 | cross-reference | 5.1.3, to 2.6 and 5.2 |
| n.159 | 46 | authority | 5.1.3: 15 U.S.C. 6204(1), for the encoded HSR exclusion |
| n.160 | 47 | inert | examples of publicly available information; quoted in the noun comment of `Kind of information (5.1.4, 5.2)`, read by no rule |
| n.161 | 47 | authority | 5.1.4: FOIA exemption 5 |
| n.162 | 47 | cross-reference | 5.1.4, to 5.1.2 |
| n.163 | 47 | authority | 5.1.4 model waiver documents |
| n.164 | 47 | authority | 5.1.4 model waiver documents |
| n.165 | 48 | authority | 5.1.4 model waiver documents |
| n.166 | 50 | authority | 5.1.5 remedy cases |
| n.167 | 50 | authority | 5.1.5 remedy cases |
| n.168 | 50 | cross-reference | 5.1.5, to 4.1 |
| n.169 | 51 | inert | 5.1.5: waivers can enhance discussions |
| n.170 | 51 | authority | 5.1.5 best practices, OECD submission |
| n.171 | 51 | authority | 5.1.5 best practices, OECD submission |
| n.172 | 52 | out of scope | 5.2: the MLAT with Germany |
| n.173 | 53 | inert | 5.2: grand jury powers are not unlimited; a subpoena does not override a valid privilege (cases); not encoded |
| n.174 | 53 | authority | 5.2: Rule 6(e), leniency page |
| n.175 | 53 | authority | 5.2: Rule 6(e), leniency page |
| n.176 | 54 | inert | 5.2: extradition depends on a treaty |

Counts: authority 120, cross-reference 14, dated 6, encoded 11, inert 21, out of scope 4; total 176.

## 7. Where the Examples and the body differ, and slips in the text

**The Examples and the body:**

- Examples A and B [pdf pages 23-24] say the conduct "is prohibited by Section 1 of the Sherman Act".
  No result says that: the guidelines cannot make conduct unlawful, and the encoding returns only the 3.1 classification and what the FTAIA does with it.
- Example B's effect "likely" meets the exception, and Example D's "appears to be" direct, substantial and reasonably foreseeable: both are supplied as findings (`JUST TRUE`), not computed.
- Example C says the agencies "would collect and analyze evidence to determine" the three findings: the fixture before the findings answers NOTHING.
- Example E [pdf page 37] says the agencies "would not find that foreign sovereign compulsion precludes prosecution" for Alpha and Beta; the result instead states the other side of the body's sentence, that the agencies "will refrain from bringing an enforcement action based on considerations of foreign sovereign compulsion only when certain criteria are satisfied" [pdf page 36], as `will not refrain`, with n.127's comity rider, which is attached to the Example's Alpha and Beta sentence.
  For Gamma the body has no sentence for the criteria met, so the result keeps Example E's "would acknowledge a defense of sovereign compulsion" (F11).
- Example F [pdf page 40] says the agencies "would not institute enforcement action" (and, for the U.S. counterfactual, "would not take action"); the results keep the body's "will not challenge" and "falls outside the scope of the Sherman Act" [pdf page 39].
- Example G does not state that the agencies reached an understanding of confidentiality with Alpha, Beta and Gamma; the fixture constructs it, since 5.1.4 makes it the condition of providing information under a waiver.

**Slips in the text** (none changes a result):

1. n.143 [pdf page 42] cites "Section 2.2.4, supra" for the HSR Act, which is section 2.4.
2. 2.9 [pdf page 16] names the FTAIA "Foreign Trade Antitrust Improvement Act"; the other three mentions, at pdf pages 7 and 9 and in Annex 1 at pdf page 55, say "Improvements".
3. Example H [pdf page 51] has "divesture" for "divestiture".
4. n.120 [pdf page 35] has "Personenverkher" for Personenverkehr.
5. Outside the text: the subject-level `SOURCE-LICENSE.md` opens "The text of the **Merger Guidelines (2023)**", a slip carried from the 2023 subject.
   It is outside this row and is reported to the parent, not fixed here.
6. Outside the text: the common brief's "no independent rights or obligations" is not this text's wording (section 1).

## 8. Checks

`check.sh` with both builds, 2026-11-26, verbatim:

```
your l4:    unstable-20261125-82a76fe (unstable, 82a76fe, 2026-11-25)
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                      err  sat fail  ref  expected |  err  sat fail  ref  main
intl-comity.l4                0    0    0    0       0/0 |    0    0    0    0  same
intl-cooperation.l4           0    0    0    0       0/0 |    0    0    0    0  same
intl-foreign-commerce.l4      0    0    0    0       0/0 |    0    0    0    0  same
intl-foreign-government.l4    0    0    0    0       0/0 |    0    0    0    0  same
intl-nouns.l4                 0    0    0    0       0/0 |    0    0    0    0  same
intl-statutes.l4              0    0    0    0       0/0 |    0    0    0    0  same
intl-tests-boundaries.l4      0  250    0    0     250/0 |    0  250    0    0  same
intl-tests-red.l4             6    0    6    0       0/6 |    6    0    6    0  same
intl-tests.l4                 0   39    0    0      39/0 |    0   39    0    0  same
tests-independent.l4          1  159    1    0     159/1 |    1  159    1    0  same
TOTAL (10 modules): satisfied unstable 448, main 448; failed (positive controls and expected failures) unstable 7, main 7
(a failed assertion is also an error; the expected column is satisfied/failed)
check.sh: all passed
```

So: 448 assertions satisfied on each build (`intl-tests.l4` 39, `intl-tests-boundaries.l4` 250, `tests-independent.l4` 159), the 6 positive controls of `intl-tests-red.l4` failing on each, the one expected failure of `tests-independent.l4` (line 299, section 13) failing on each, no other error, and the four counts equal on both builds for every module.
The rule modules hold no assertions.

**NOTHING probes.** Every sentence of this file that says a function answers NOTHING was probed by a boundary test that asserts it: the undetermined findings and the open effects (`§§ 3.2 The three requirements and gives rise to`, `§§ 3.2 The effects exception`); a private claim, domestic conduct, an open exception and an export-only effect in `3: what the agencies do`; the private damages cases neither sentence covers, and an import effect failing or open under the effects exception (`§§ 3.2 A private damages claim`); an exclusion with a substantial portion, and redress without the test (`§§ 3.3`); a neutral foreign law under which compliance is impossible (`§§ 4.1 Comity`); a transaction that would not violate Section 7; a single authority under 5.1.5; transactions inside the HSR Act; not filing alone under 2.8; a complying settlement; a non-civil case under the FSIA; the third-country case of 4.2.2; a failed act-of-state condition; a U.S. sham; no request from Congress; a covering waiver with no understanding; a waiver never asked for; a leniency request not made or privileged.
No NOTHING branch in the rule modules is without one.

**Fields no rule reads**, and the tests that set them both ways with the same answer:

- the parties' nationality (2): "U.S." and "Country Alpha", `§§ 2 The same substantive rules`;
- price agreements in a settlement (2.12): with and without, `§§ 2.12 Tariff Act`;
- the participants' own importing and acting as importers (3.1): flipped together, `foreign conduct by participants who also import` against `wholly foreign conduct`, both wholly foreign commerce;
- direction at import commerce (3.1): TRUE in `foreign conduct selling into the United States, directed at it` and FALSE in Example A, both import commerce, though the two fixtures differ in other fields too, so this is not a single-field flip;
- a small import share (3.1): Example A and its small-portion variant, in `intl-tests.l4`;
- a public purpose (4.2.1), `§§ 4.2.1 Foreign sovereign immunity`;
- lawful, approved or encouraged conduct and a strong foreign policy (4.2.2): set TRUE together in `compelled conduct that is also lawful and favoured abroad`;
- approval by the foreign government (4.2.3), `§§ 4.2.3 Act of state`;
- the intent or effect of petitioning (4.2.4): TRUE in Example F, FALSE in the boundary helper;
- the location of documents (5.1.1) and of a leniency applicant's materials (5.2), each in its section.

## 9. Fork register

Every fork is assumed, not ruled.
Twenty-two forks carry their number in a comment beside their fixture in `intl-tests-boundaries.l4` (F1 to F3, F6 to F10, F12 to F15, F17 to F19, F21 to F27), and F1 and F11 also in `intl-tests.l4`; F29 also carries its number there since the review fixes (`§§ 3.3`, `§§ 4.1 Comity`); the table says where a fork's fixture is unmarked, and which forks, or which parts of them, no fixture tells apart from the alternative.
F29 was written after the tests; the fixtures for its two contradictions answered NOTHING were marked when the review changed them.
F30 was written on the independent test pass; no fixture carries its number.

| fork | question | reading taken | alternative | text |
| --- | --- | --- | --- | --- |
| F1 | When does the challenged conduct "itself involve" import commerce? | When the challenged conduct restrains the participants' sales of goods or services in or for delivery to the United States (Example A, n.88), or concerns services closely connected to importation (Example B), or the agencies so find for any other case. The participants' importing, acting as importers, direction and share decide nothing. The field was renamed on the adversarial review (section 14): it had named the participants' sales without tying them to the conduct, so a cartel fixing only non-U.S. prices could set it TRUE. | Take the Examples' patterns as a closed list; or take import involvement as a bare input. | 3.1 [pdf pages 22-23]; Examples A, B. |
| F2 | Conduct that involves import and export commerce. | Import commerce wins; non-import commerce is export or wholly foreign. | Export commerce wins; or both kinds at once. | 3.1 [pdf page 22]; 3.2 [pdf page 24]: non-import commerce "means U.S. export commerce and wholly foreign commerce". |
| F3 | What does "gives rise to" require? | For the agencies' equitable action and the Department's criminal action, the qualifying effect itself; for damages (private, and the United States under Section 4A), an adverse effect that proximately caused the injury. | One test for every claim. | 3.2 [pdf pages 28-29]. |
| F4 | What does `3: what the agencies do` take as a circumstance of a sufficient connection? | Import commerce, or non-import commerce with the effects exception met; the determination stays the agencies' (`if the agencies so determine`, in the result); a private claim and domestic conduct are NOTHING; 3.3 is separate. Fixture unmarked, in `§§ 3 What the agencies do`. | Fold 3.3 in; or answer for private plaintiffs too. | 3 [pdf pages 19-20]; n.82 [pdf page 21]. |
| F5 | What is the input for "direct"? | The proximate-cause finding, the text's reading. No discriminating fixture: the alternative is an input the encoding does not have. | An "immediate consequence" input; or both. | 3.2 [pdf page 24]; n.93 [pdf pages 24-25]. |
| F6 | 3.3: the forms the involvement "could include", and the redress sentence. | An exclusion gives its passive, and the substantial portion the agencies' "consider"; both at once is contradictory input (F29); the three forms alone, without the substantial portion, are NOTHING. The redress sentence is read with the same paragraph's test (one paragraph in the PDF's layout, pages 29-30): it answers only when U.S. government interests are sufficiently affected. | The exclusions first, even against a substantial portion (the reading before the review); the forms as sufficient; redress on purchase and taxpayers alone. | 3.3 [pdf pages 29-30]. |
| F7 | 4.1: when does a conflict of law exist? | Compliance with both, then n.144's blocking statute; a neutral law with compliance possible is no conflict; a neutral law with compliance impossible is contradictory input, NOTHING (F29); otherwise `a conflict of law exists`, so "no conflict of law exists if a person subject to the laws of two sovereigns can comply with both" is read with its converse. The result is a MAYBE since the review. | Read "if" as sufficient only: NOTHING when compliance with both is impossible. | 4.1 [pdf pages 31-32]; n.144 [pdf page 42]. |
| F8 | Are the FTAIA findings two-valued? | Three-valued (`MAYBE BOOLEAN`): any finding found not to hold decides no; all three found to hold decide yes; otherwise NOTHING. | Booleans, which would make an effect not yet assessed a no (the red file's second control). | 3.2 [pdf page 24]: "a question of fact"; Example C [pdf page 26]. |
| F9 | 4.1: what is done with the factors? | A report of the considerations present, in the text's order, with the paragraph's first consideration and the "Second" discussion's added; no weighing. | A weighing; or the five listed factors only. | 4.1 [pdf pages 30-32]: "Among other things"; "The relative weight ... depends on the facts and circumstances of each case". |
| F10 | n.112: is the definition of a foreign state closed? | The definition of an agency or instrumentality is closed ("to mean"): an entity that is not the state or a political subdivision and misses one of the three elements is FALSE; an individual official is FALSE (n.112: the Act "does not ... apply"); a state-owned enterprise is the third kind of entity, majority-owned by the foreign state itself (Dole Food, in n.112). Changed from NOTHING on the independent test pass (section 13). | NOTHING, reading "to include" as open (the reading before the independent pass). | n.112 [pdf page 33]; 4.2.1 [pdf page 35]. |
| F11 | 4.2.2: what is said when every criterion is met? | Example E's "would acknowledge a defense of sovereign compulsion"; the body's "only when" says nothing on that side. | NOTHING. | 4.2.2 [pdf page 36]; Example E [pdf page 37]. |
| F12 | 4.2.2: compelled conduct neither entirely within the foreign territory nor in the United States. | NOTHING when that is the only statement engaged, since the criterion holds "generally". The independent author's answer agrees (`tests-independent.l4` line 749). Kept on the adversarial review, which read "generally applies only when" (pdf page 36) as a hedged no (section 14). | The criteria not met; or a "generally" no. | 4.2.2 [pdf pages 36-37]. |
| F13 | How are the courts' differing readings represented? | As reported values: n.80's "likely yield the same results" with the agencies' view encoded; n.82's merits-or-jurisdiction split named in the not-proceed result; n.93's readings returned by a reporting function. None is an input that changes a result. No discriminating fixture. | An input selecting a court's reading. | n.80 [pdf page 20]; n.82 [pdf page 21]; n.93 [pdf pages 24-25]. |
| F14 | 4.2.4: what is "genuine", and what of a U.S. sham? | Genuine is not a sham; for a governmental entity in the United States the text states only the genuine case, so a sham or a case where the doctrine would not apply is NOTHING. | A U.S. sham is "will not exercise this discretion" too. | 4.2.4 [pdf page 39]; n.136, n.137. |
| F15 | 5.1.1: "may compel ... when". | Read like "if": a failed condition is outside the power the sentence states, and the result names the condition, without saying no other power exists. Changed from NOTHING on the independent test pass (section 13). | A sufficient condition only: NOTHING (the reading before the independent pass). | 5.1.1 [pdf page 42]. |
| F16 | What counts as a rule in chapter 5? | A sentence saying what the agencies or the Department may, will, will not or cannot do, or what a person's required cooperation includes, under a condition an input can state; n.151's "must notify the submitter" is encoded on that test. So are 5.1.5's "may cooperate" when multiple authorities investigate the same matter (p50-51) and n.151's notice, both encoded on the adversarial review. A permission whose only condition is the agencies' own judgment ("When practical and consistent with enforcement objectives", p41; "may seek to work with the foreign authority involved as appropriate" when compulsory measures "are warranted", p43) is not encoded, and neither are sentences on what cooperation "can" do, practice "often" or "generally" followed, and the value of waivers. 5's "may consult" is encoded because its condition (the state of the investigations) is an input. No discriminating fixture. | Encode the judgment-only permissions and the practice descriptions as outcomes. | 5 [pdf pages 40-54]. |
| F17 | Waiver states. | Four: granted for this matter and designating the foreign authority; granted otherwise; declined; never asked for or granted. A refusal is not a waiver never asked for. | Two states (waived or not). | 5.1.4 [pdf pages 47-48]. |
| F18 | 5.1.4: a covering waiver, no understanding of confidentiality, no IAEAA route. | NOTHING: the waiver lifts the general prohibition, and the text says the agencies "will provide information ... when they have reached an understanding". | The general prohibition; or "will provide". | 5.1.4 [pdf page 48]. |
| F19 | 3.2: the effects exception over several effects. | One qualifying effect is enough; the export-only outcome needs every other effect found to fail, not merely undetermined; no effect named is the exception not met, since an empty list is the caller's finding that there is no effect (an effect still to be determined is entered with its findings open). In `3: what the agencies do`, an export-only result is NOTHING, since the text does not say when the agencies' own claim is for injury to export business (changed on the adversarial review, section 14). Kept on that review, which read Example C (p26) as treating whether any effect exists as a question: the independent author froze the same answers (`tests-independent.l4` lines 349 and 365). | NOTHING for an empty list; or the export-only outcome while another effect is open; or "will not proceed" for an export-only government claim (the reading before the review). | 3.2 [pdf page 24]; Section 6a's last sentence [pdf page 21]; Example C [pdf page 26]. |
| F20 | 2.7: the order of the NCRPA conditions. | Notice, then the scope of the notification, then the joint-production condition. No discriminating fixture: `§§ 2.7 NCRPA` fails one condition at a time. | Another order. | 2.7 [pdf pages 14-15]. |
| F21 | 2.8: what each limit does. | "Applies only" and "does not apply" are the text's no; "must file" states no consequence, so not filing alone is NOTHING; an association meeting no limit is within the exemption `as the 2017 text describes it` (the result's words). | Not filing puts the association outside. | 2.8 [pdf page 15]. |
| F22 | 2.9: fraud, and conduct outside the certificate. | Fraud is read first ("void from the outset"); a person not named, an activity not specified, or one not complying is outside the scope. The marked fixtures test fraud with every scope limb met and each scope limb alone; none has fraud and a failed scope limb together, so the order itself is not told apart. | Scope before fraud. | 2.9 [pdf pages 16-17]. |
| F23 | 2.12: a settlement that complies and stays within the authorized measures. | NOTHING: only "certain" such settlements are immune, and the text does not say which. The independent author reads the next sentence ("however") as the complement and answers implied immunity: a genuine ambiguity, so `tests-independent.l4` line 299 fails on purpose (section 13). | Immune. | 2.12 [pdf page 19]. |
| F24 | 3.2: the private damages sentences. | "May recover" for an injury arising from an effect on U.S. import commerce, and, for conduct that does not itself involve import commerce, only when that effect meets the effects exception for the claim (one paragraph with the "gives rise to" requirement in the PDF's layout, page 28; changed on the adversarial review, section 14); "cannot recover" for a foreign injury no effect on U.S. commerce is found to have caused; otherwise NOTHING, the United States' 4A claim included. | Each sentence on its own terms (the reading before the review); or both read through the effects exception (the reading before the first review, section 12). | 3.2 [pdf page 28]. |
| F25 | 2.4: which transactions the sentence speaks of. | Those not subject to the HSR Act's requirements; for one that is, NOTHING. A transaction that would violate Section 7 is answered by 2.3's own sentence, encoded on the adversarial review (section 14), which read 2.4's second clause as general. | Every transaction (the reading before the first review, section 12). | 2.4 [pdf page 11]; 2.3 [pdf page 9]. |
| F26 | 4.2.1: what is said beyond civil cases and foreign states, and who must show what. | A non-civil case and an entity outside the definition are NOTHING. The text states no burden on a defendant (the only "must show" in the text is the certificate applicant's, 2.9 [pdf page 16]), so none is encoded. | Invent a burden. | 4.2.1 [pdf pages 33-35]. |
| F27 | 5.2: a grand jury matter with an applicable exception. | "Absent an applicable exception" read like "unless": with one, the prohibition does not bar the Department's disclosure; which exceptions exist the text does not say. Changed from NOTHING on the independent test pass (section 13). | NOTHING (the reading before the independent pass). | 5.2 [pdf page 53]. |
| F28 | What counts as a test in chapter 2, and what of a dated one? | A sentence with a condition and an outcome the text itself states: eight parts (2, 2.2, 2.4, 2.7, 2.8, 2.9, 2.12, and 2.6's HSR exclusion, read in 5.1.4). The statutes' prohibitions are not tests the guidelines state, so 2.1, 2.3, 2.10 and 2.11 are inert. 2.5's ACPERA damages limit is a test, but n.41 says the provision was "currently set to expire ... on June 22, 2020", so it is left out rather than encoded as current (lesson 12 of the brief). No discriminating fixture. | Encode the statutes' prohibitions as summarised; and take ACPERA's limit as an input labelled as the 2017 text's, the brief's other route for a dated rule. | 2 [pdf pages 7-19]; 2.5 and n.41 [pdf page 12]. |
| F29 | Inputs that contradict each other. | Where the text does not rank two sentences, contradictory facts are an impossible input and answer NOTHING (the coordinator's ruling, 2026-11-26, also the Phase 1 rule): an exclusion with a substantial portion (3.3) and a neutral foreign law under which compliance is impossible (4.1), fixtures in `§§ 3.3` and `§§ 4.1 Comity`. The other orderings the register listed are not contradictions of fact: an entity's kind is one value and the instrumentality fields are read only for another entity (4.2.1); a void certificate and conduct outside its scope can both hold (2.9, fraud first, F22); a representation can lack detail and be ambiguous at once (4.2.2); the grand jury rule turns on who discloses, whatever the waiver (5.2). One contradiction still has a definite answer, not landed: `3: the commerce the conduct involves` reads "no foreign commerce" before the import facts, and its type has no NOTHING; `3: what the agencies do` answers NOTHING for such input (`tests-independent.l4` line 760), `3: what the FTAIA does with the conduct` gives the same answer under either reading, but `n.80: the showing of a substantial and intended effect` can differ. Making the classification a MAYBE would make it true. | A stated order everywhere (the reading before the ruling). | As cited. |
| F30 | Plain BOOLEAN inputs that a caller may not know. | Each is a finding the caller must make; an unknown cannot be entered, and FALSE means found false. Since the independent test pass, FALSE gives a definite answer for: notice under the NCRPA (2.7: the limit is not available); each FSIA element and the third-country field (n.112: not a foreign state); possession, custody or control, and privilege (5.1.1: outside the stated power, naming the condition); an applicable grand jury exception (5.2). The 3.3 findings (substantial portion, taxpayers) and the 4.1 facts are BOOLEAN too. | Make these inputs MAYBE BOOLEAN, with NOTHING for an unknown one. | As cited. |

## 10. Open questions for a domain expert

1. Is the guideline still in force after 2026-11-25? Only the parent session's read of the DOJ index is known (section 1).
2. ACPERA (2.5): n.41 says the provision was "currently set to expire, absent further extension by Congress, on June 22, 2020". What happened then is not in the text, and nothing was fetched.
3. n.20 cites the FTC's 2015 Statement of Enforcement Principles on "unfair methods of competition"; its status was not checked.
4. n.51 cites the 2000 Collaborations guidelines (reported withdrawn) and the 1996 Health Care Statements (not checked). Does either change how 2.7 is read?
5. 4.2.1 states no burden. Do the agencies expect the party asserting immunity to show the entity is a foreign state (F26)?
6. 4.2.2: what do the agencies do with compelled conduct in a third country (F12)?
7. 4.1: does "no conflict of law exists if a person subject to the laws of two sovereigns can comply with both" mean a conflict exists whenever compliance with both is impossible (F7)?
8. 3.1: what other conduct must "itself involve import commerce" beyond the Examples' patterns (F1)?
9. 5.1.4: with a covering waiver and no understanding of confidentiality, will the agencies provide the information (F18)?
10. Section 6a's export-only limit: what is "injury to export business in the United States" for the Department's criminal action? `3.2: the effects exception` takes it as a flag on the claim; `3: what the agencies do` answers NOTHING when only the export effect is met (F19).
11. 2.12: which complying settlements are the "certain settlements" granted implied immunity (F23)?
12. The dated figures (HSR thresholds, the 2016 penalty limit) are left out; a later row could take them as inputs labelled as the 2017 text's figures, the brief's second route, if a user needs them.

## 11. Withdrawn and superseded documents

| document | status | how it is known |
| --- | --- | --- |
| 1995 Antitrust Enforcement Guidelines for International Operations | Replaced by these guidelines. | **Read at source**: 1 [pdf page 4]. The 1995 text was not read. |
| 2010 Horizontal Merger Guidelines (n.25) | The 2023 Merger Guidelines say that edition "consolidates, revises, and replaces the various versions of Merger Guidelines previously issued by the Agencies". | **Read at source** in this repository: `subjects/us/doj-ftc-merger-guidelines-2023/registers/source-bundle/2023-merger-guidelines.txt`, line 147, [pdf page 5 of 51], checked 2026-11-26. |
| 2017 IP Licensing Guidelines (n.51) | In force. | **Reported**: the parent session's read of the DOJ index on 2026-11-25, recorded in the IP row's NOTES. |
| 2000 Antitrust Guidelines for Collaborations Among Competitors (n.51) | Withdrawn on 11 December 2024. | **Reported only**: the parent session's search summary of an FTC press release, as the IP row's NOTES record it. Not read. |
| 1996 Statements of Antitrust Enforcement Policy in Health Care (n.51) | Unknown. | **Not checked.** |
| 2015 FTC Statement of Enforcement Principles on unfair methods of competition (n.20) | Unknown. | **Not checked.** |
| The cooperation agreements of n.156 and the IAEAA agreement with Australia (n.48) | As listed in 2016 and 1999. | **Not checked**; dated (section 6). |

## 12. What review changed, and renames

Before the first commit, when no test had been written, a reviewer model read the rule modules and asked for five changes and one check (item 5).
All were made before that commit, so the history does not show them.
The second commit's subject ("tests, and narrower readings in 2.4, 2.8 and 3.2") names some of them, but that commit itself changed only the test files and `check.sh`.

1. `3.2: the effects exception` returned the export-only outcome while another effect was still undetermined; it now needs every other effect found to fail (F19), and the empty list has its own test.
2. The damages function read both private damages sentences through the effects exception and answered the United States' 4A claim with "may recover"; it now reads each sentence on its own terms, for private plaintiffs only (F24).
   It was renamed `3.2: what the text says of a damages claim` to `3.2: what the text says of a private damages claim`, with its type, and the record `Claim (3.2)` gained `the claimant's injury is a foreign injury`.
3. The first result of `3: what the agencies do` asserted that "a sufficient connection exists"; it is now `a circumstance chapter 3 describes as a sufficient connection: if the agencies so determine, ...`, leaving the determination with the agencies (F4).
4. 2.8 put an association that only failed to file outside the exemption; it is now NOTHING (F21). 2.4 answered for every transaction and said "whether or not" it was subject to the HSR Act; it now answers only for one that is not (F25), and its result was renamed to say so.
5. n.127 was checked: it attaches to the Alpha and Beta sentence of Example E, the side whose result carries it.
6. n.93's split gained a reporting function, `n.93: what the text says of a reading of direct` (F13).

The quotation sweep then led to these corrections, in the third commit, which changed no name: n.127 is quoted to the end of its sentence; a quotation mark in 2.9 was moved to where the text has it; page citations were added to the headers of `intl-foreign-government.l4`, `intl-cooperation.l4` and `intl-tests.l4`; and four phrases that were the encoding's own words lost their quotation marks.
The same commit added 10 lines to `intl-tests-boundaries.l4`, a fixture and an assertion for a private act the foreign government did not approve, which flips the 4.2.3 approval field (236 assertions, from 235), and changed `check.sh` to match.

Until the review fixes of section 14, no name changed after the tests were written.
Those fixes renamed the F1 field, the three 2.9 results, the 2.12 result and the FSIA commercial-activity result, and made the 4.1 result a MAYBE; `tests-independent.l4` was patched to match in its own commit (section 13).

## 13. Independent test pass

A fresh agent wrote `tests-independent.l4` on 2026-11-26.
It wrote its expected answers from the source text alone into a sheet, `answers.md`, before it opened anything under `encodings/`, and froze it: the file header records sha256 `1d2a3c6f…` of the sheet at 2026-11-25T18:15Z, and the sheet in the session's scratch folder still has that hash (re-computed 2026-11-26).
It then read the six modules and wrote 160 assertions against the exported names; the header says which were written after the freeze (marked "post-freeze"), and line 745 is marked as written after an `#EVAL`.
The file was committed exactly as left, so every later change to it is a diff.

**Counts.** As left, on both builds: 151 satisfied, 9 failed.
After the fixes: 159 satisfied, 1 failed (line 299), on both builds (section 8).

**The nine failures**, each classed against the text (paragraph facts read in the PDF's layout, `pdftotext -layout` of the local PDF, as the deposited text has no paragraph breaks):

| line | rule | class | why |
| --- | --- | --- | --- |
| 221 | 2.7, no notice | encoding error | The limit is stated "if participants provide notice" (pdf page 14); an "if" is read as stating its other side. Now: not available without notice. |
| 299 | 2.12, a complying settlement within the measures | genuine ambiguity, left failing | "certain settlements ... entered under specific procedures ... are granted implied immunity" (pdf page 19): the author reads the "however" sentence after it as the complement and answers immunity; the encoding reads "certain" as an unnamed subset (F23). No sentence says that some complying settlement within the measures is not immune, so neither reading is an error. The coordinator suggested "likely test-author error"; that would need text contradicting the author, and there is none. |
| 489, 492 | n.112, an entity missing an element | encoding error | The definition of an agency or instrumentality is "to mean any entity" with three elements, and Dole Food's "so long as" (pdf page 33); a closed definition answers FALSE outside it (F10). |
| 632, 635 | 5.1.1, a failed condition | encoding error | "may compel ... when" (pdf page 42) read like "if" (F15). The result names the failed condition and does not say no other power exists. |
| 710 | 5.2, an applicable exception | encoding error | "absent an applicable exception" (pdf page 53) read like "unless" (F27). |
| 738 | 3.3, an exclusion with a substantial portion | encoding error | The coordinator's ruling: where the text does not rank two sentences, contradictory facts answer NOTHING. Both sentences are one paragraph (pdf pages 29-30), unranked (F29). |
| 745 | 4.1, neutral law with compliance impossible | encoding error | The same ruling; the neutral-law sentence defines neutrality by "it remains possible for the parties in question to comply" (pdf page 31). The result had no NOTHING, so it is now a MAYBE (F7, F29). Line 745 was written after an `#EVAL`, so it is not independent evidence. |

No failure was classed as a test-author error, so no expectation in the file was changed.

**The signature patch** (its own commit, "tests-independent.l4 signature patch"; word diff at `indep-word-diff.txt` in the session's scratch folder `intl-fix/`).
Changed lines: 83, 95, 108, 123, 137, 151, 164, 277-279, 294-295, 299, 436-439, 474, 476, 745, 760.
What changed: the F1 field's name (83 to 164, 760); the 2.9 result names (277-279); the 2.12 result name (294, 295, and inside the `NOT` of 299, so 299 still fails for the same reason); the FSIA commercial-activity result (474, 476); and `JUST` before each 4.1 value (436-439, and inside the `NOT`s of 745), since that result is now a MAYBE.
No input value and no expected value changed, and no `CONSIDER` wrapper was needed.
The F1 field now names the sales the challenged conduct restrains, a narrower meaning, so the eight fixtures were read against their own comments: each value still says what the author meant.
The plainest case is I2 (comment at lines 117-119), where the participants are importers and the author set the field FALSE because, in the author's comment, the challenged conduct "does not itself involve import commerce", which is the narrower reading.

**Expected failure.** Line 299 stays failing on purpose; `check.sh` expects 159 satisfied and 1 failed for this file, and `encoding.json` lists it under `expected_failed`.

**Plain BOOLEAN unknowns.** The inputs behind lines 221, 489, 492, 632, 635 and 710 are plain BOOLEANs, so a caller who does not know cannot say so; F30 records what FALSE now does for each.

## 14. Adversarial review

A second fresh agent read the finished row to refute it, on 2026-11-26.
The coordinator checked its two highest findings against the PDF's layout and confirmed both.
Its eight findings, and what was done:

1. **3.2 private damages said "may recover" when the effects exception's own test failed** (high).
   Fixed: the example is in the same paragraph as the "gives rise to" requirement (PDF layout, page 28), so for conduct that does not itself involve import commerce "may recover" also needs the effect to meet the exception for the claim; open is NOTHING (F24). New tests: an import effect failing all three requirements, and one not yet found substantial.
2. **3.3 redress ignored the exclusions** (medium).
   Fixed: the redress sentence, the involvement, the test and both exclusions are one paragraph (PDF layout, pages 29-30), so redress needs U.S. government interests sufficiently affected (F6). The comment that said "the next paragraph's test" and the boundary test asserting "may qualify" without a substantial portion were corrected.
3. **An empty effects list, and an export-only government claim.**
   The empty list is kept as the exception not met: an empty list is the caller's finding that there is no effect, and the independent author froze the same answers (F19).
   The export-only case is changed: `3: what the agencies do` now answers NOTHING, since the text does not say when the agencies' own claim is for injury to export business; `3.2: the effects exception` is unchanged (F19, open question 10).
4. **Three forks the text might answer** (low).
   F12 kept: "generally" leaves the case open, and the independent author froze NOTHING (line 749).
   F25 kept for 2.4, whose sentence is about transactions outside the HSR Act; the case it raised is answered by 2.3's own sentence (pdf page 9), now encoded as `2.3: a transaction that would violate Section 7`.
   F9 kept: the agencies weigh the factors in every case, but the function reports the factors present and never weighs, so no factor present is an empty report.
5. **Results stating a legal status with no speaker** (low).
   Fixed: the 2.9 results now begin "as the 2017 text summarises the ETC Act", the 2.12 result "as the 2017 text states", and the commercial-activity result "the FSIA provides that" (the text's own words, pdf page 33).
6. **F16 applied unevenly** (low).
   n.151's "must notify the submitter" and 5.1.5's "may cooperate" when multiple authorities investigate the same matter are now encoded, since each has a condition an input can state.
   "When practical and consistent with enforcement objectives" (p41) and "may seek to work with the foreign authority involved as appropriate" (p43) are not encoded: their only condition is the agencies' judgment. The coverage reason "state no outcome" was replaced (section 6, F16).
7. **The F1 field was true of a cartel fixing only non-U.S. prices** (low).
   Fixed: renamed `the challenged conduct restrains the participants' sales of goods or services in or for delivery to the United States`.
8. **Cosmetics.**
   `encoding.json`'s F4 no longer presents "if the agencies so determine" as the text's words (the text says "If the Agencies determine", pdf page 19).
   Section 12 now records the third commit's 10 added boundary-test lines.

The fixes are in the commits "fixes from the independent test pass and the adversarial review" and "an export-only effect is NOTHING for the agencies' own claim", and in the commit that carries this section.

## Seat

A business or person engaged in international activities, with counsel, asking what the agencies say they will do with its conduct; for chapter 5, also the person who produced information to the agencies. No seat layer is written (deferred) (`intl-seat.l4`).
