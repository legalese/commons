# us/regcf — `legalese` row

**Split into law modules and seat files on 25 December 2026.** `regcf-wizard-law.l4` now holds the rules, with no `@export`; `regcf-wizard.l4` keeps the 6 questions with their names, inputs, `@desc` and answer types, each a one-line call to the law modules. The exported rules are named `the law on: …` in the law modules. Assertion results are unchanged.

Free prose for humans. **No script reads this file.**
Facts about the regulation are in `../../subject.json`, and facts about this encoding are in `encoding.json`.

## Seat

**The company raising money through Regulation Crowdfunding.** The rules decide whether it can raise, how much, what it must file and report, plus investor limits and resale. Another seat would be reasonable too. The author recorded no seat; this one was worked out from the rules on 23 December 2026.

## 0. Where this row came from, and what did not come with it

Deposited on 2026-09-23 from `legalese/l4-ide`, byte-identical to `jl4/examples/legal/regcf/` at l4-ide `7df7a3ca6`: `regcf.l4`, `regcf-wizard.l4`, their eight goldens under `tests/`, and `fork-register.json`, which is now `registers/fork-register.json`.
The encoding's history, from its first commit on 2026-07-25 onward, is in l4-ide.
From this deposit on, a change to the encoding is made **here**. l4-ide's copy becomes its vendored mirror, `jl4/examples/canon/us/regcf/`, in the change that bumps its `etc/canon-pin.json` to a commit containing this row, and after that a change reaches l4-ide only through a pin bump.

Three things stayed in l4-ide, at `jl4/examples/legal/regcf/`, and have no copy here:

- **`README.md`** — the corpus's design record: scope boundary, where the mirrored wiki page is wrong or stale, known gaps, run evidence. It is the fullest account of this encoding and should be read before this file. It stayed because l4-ide's pipeline explainer cites it by line, and a copy here would drift from it unchecked.
- **`PROJECTIONS.md`** — the DMN and BPMN projections of `regcf.l4`, whose goldens are l4-ide's exporter regression tests (`jl4/examples/dmn/expected/regcf-corpus.*`, `jl4/examples/bpmn/expected/regcf-*`).
- **`figures/`** — ladder figures generated from `regcf.l4` by l4-ide's `ts-shared/ladder-svg`, which checks them against the corpus in its own test suite.

The pipeline sidecar for this subject is l4-ide `etc/go/subjects/regcf/`, including the explainer.

## 1. What it encodes

Read `encoding.json`'s `scope`.
The short version: the eight requirement groups a single wiki page presents, and nothing beyond them, with a rule-version axis back to commencement.

## 2. The wiki page it mirrors

`regcf.l4:14` names the page it is scoped to, the Lexipedia page `reg_cf_exemptions`, and `regcf.l4:19-26` follows that page's eight group headings.
The module quotes none of the page's prose.
The page is CC BY-SA 4.0 and is attributed where it is actually discussed, in the README that stayed in l4-ide.

## 3. Paths inside these files are l4-ide paths

Comments in the modules and fields in `registers/` name paths in `legalese/l4-ide` (`jl4/examples/...`), because that is where they were written and where the pipeline that reads them runs.
They are left as deposited.

## 4. Not reviewed

No HG1 grant or waiver was found for this encoding.

## 5. The 2021 amendments and the temporary relief (added 2026-12-22)

`regcf-2021.l4` and `regcf-2021-tests.l4` extend `regcf.l4`.
They import it and change nothing in it, in `regcf-wizard.l4` or in the eight goldens of those two modules under `tests/`.
Their own eight goldens, four for each, were made on 2026-12-24 by l4-ide's test harness on its `unstable` branch, where all 748 assertions of `regcf-2021-tests.l4` hold.
Read `registers/2021-amendments-map.md` for the table of what changed (section, paragraph, effective date, release instruction, Federal Register page, the definition that encodes it) and `registers/2021-forks.md` for the readings taken.

**Status, 2026-12-22: tested and reviewed by AI models; no lawyer has read it.**

- **What was reviewed, and by whom.**
  The encoder, a Claude session, wrote `regcf-2021.l4`, its tests, the map and the fork register.
  A second Claude session, the blind reviewer, wrote its own expected answers from the law before it opened the extension, then read it, ran probes and its own independent test files against it, and reported five times, each after a round of changes by the encoder.
  Its fifth report found nothing that blocks: its grid of 9,744 combinations (the whole transaction at 14 rule dates and 8 initiation dates, with the prominent statement made or missing) agreed 9,744 of 9,744 with the answers it computed itself, on both unstable builds, and the figures and line references in `encoding.json`, this file, the map and the register agreed.
  Its independent test files are not in this folder.
  In its first report it says that it had no page reader of its own: a helper agent read most pages for it and wrote the file of quotations, and it did not audit that agent's transcript.
- **What was not checked.**
  The law reached both sessions through a page-reading tool that returns summaries and short quotes, not the pages (5.3): no quotation has been compared with a page word for word, page numbers may be one off, and the release's explanatory prose was read in truncated windows.
  No lawyer has read any of it; every fork is an assumption, not a ruling.
  The rows of the map and each fork should be checked against the Federal Register and the eCFR by a second reader.
- **Which `l4` reads it.** The unstable prerelease of 2026-12-18 and the next unstable; not `main` (5.4).

### 5.1 What it answers

Asked under rules effective 2021-01-01 the module gives the old law, and asked under rules effective 2021-06-01 the new.
The release has two effective dates: 2021-01-14 for the temporary-relief provisions and 2021-03-15 for everything else.
A rule date before a provision's first effective date gets the old law where the old text answers, and a stated refusal where it does not.
A rule date before Regulation Crowdfunding began (2016-05-16) is a refusal in every definition of the module but fourteen, as in `regcf.l4` (its ruling R2, line 135).
A definition that reads facts evaluates that guard first, so that an earlier conjunct cannot decide the answer and skip the refusal: twelve definitions were given the guard as their first operand, and tests section K1 asserts that each refuses on 2015-01-01 and on 2016-05-15 and answers on 2016-05-16.
Fourteen definitions do not refuse, and tests section K2 pins that each answers on 2015-01-01.
Nine are constants: `the original COVID-19 temporary rules`, `the first relief window was extended`, `the 2021 temporary relief amendments`, `the first relief sunset`, `the extended relief sunset`, `the extended relief opens for offerings initiated on`, `the extended relief closes for offerings initiated after`, `the temporary relief band floor` and `the temporary relief band ceiling`.
Five are lookups that read only the kind of event, a person's role, or both: `the basis has a look-back`, `the basis requires the event to be in effect at the test time`, `the basis is met by a look-back limb or by an in-effect limb`, `the look-back in years` and `the role is a 20 percent holder`.
What each takes, read from its definition on 2026-12-22: the first three take a bare `Rule503Basis`, the kind of event; `the role is a 20 percent holder` takes a bare `Rule503Role`, a person's role; `the look-back in years` takes the whole `Rule503Case` but reads two of its fields, the basis of the event and, for a conviction under (a)(1), the role of the person, and reads none of its dates or flags.
A person's role is a fact about the person, so two of the five do read one.
No date, amount, flag, offering, communication or transaction is read by any of the fourteen; the nine constants read nothing.
Each is called only from definitions that refuse a rule date before 2016-05-16: that was checked by listing every call site of each (2026-12-22), a scan and not a test.
`the number of days within which the Commission must act on a request for a waiver under Rule 503(b)(2)` refuses on every date, for another reason.
The refusal here is a `REFUSE`, and not `regcf.l4`'s unresolved assumed term, because the module is `unstable`-only and `#ASSERT REFUSED` sees a `REFUSE` and does not see an unresolved assumed term.
The new text of Rule 201(z) is taken from the Federal Register (86 FR 3591, instruction 6), because the eCFR did not print it until a 2022 correction (87 FR 58957).

Encoded:

- Testing the waters, Rule 206 (new 2021-03-15), as a test of a communication and as regulative forms.
- Advertising, Rule 204: the (a)(1) and (b)(1) wording, new (d) for concurrent offerings, and the six-item (e).
- Rule 201(z), the written-communications item (new 2021-03-15), and its three lives as a paragraph letter.
- Co-issuers (Rule 201 lead-in, Rule 203(a)(1)), crowdfunding vehicles (Rule 100(d), 17 CFR 270.3a-9 with its nine paragraphs and the (b)(2) definition, Rule 100(b)(3)).
  A vehicle's own purchase carries no investment limit; the limit is tested on the person who invests through it (F-100D-VEHICLE-INVESTORS).
  A vehicle that fails the (b)(2) definition is not within the safe harbour and 100(b)(3) still excludes it (F-3A9-DEFINITION).
- Rule 503(a) and (b): tested at the filing and at the sale from 2021-03-15, the 20-percent holder tested at the filing only, the promoter coverage, (b)(3) advice before filing or sale, (b)(2) waiver and (b)(4) reasonable care as inputs.
- Rule 504, "qualified purchaser" for section 18(b)(3) of the Securities Act (new 2021-03-15).
  What section 18(b)(3) does with the term (the preemption of State registration) is not encoded.
- The temporary relief for certified financial statements: Rules 201(z) (2020), 201(aa) and 201(bb), 100(b)(7), 301(d) and 301(e), with the offering window and the rule-version window kept apart, so that `financial statements required, with the temporary relief` answers where `financial statements required` refuses.
  Rule 100(b)(7) refuses, naming both readings, for an issuer that seeks the first relief on the expedited basis for an offering initiated in its window, from 2021-09-01 to 2023-02-28, because the text of (b)(7) names a paragraph, (aa), that has lapsed (F-100B7-LAPSED-FIRST-RELIEF).
  The $107,000 to $250,000 band is measured on the maximum the issuer will accept, not on the target (F-RELIEF-BAND-AMOUNT).
- The first relief's other half, Rule 303(g)(1)(ii): an intermediary in a transaction initiated in the first window by an issuer conducting an expedited COVID-19 offering is not required to comply with the 21-day period of 303(a)(2).
  Two dates, and they differ: the first window closes for initiation on 2021-02-28 (on 2020-08-31 until the extension took effect on 2020-08-31), and the text of (g) is in force as a rule date from 2020-05-04 through 2021-08-31, with 2021-09-01 the first day it is not (F-SUNSET-ENDPOINT).
  `the 21-day public availability requirement is met, with Rule 303(g)`, `intermediary obligations are met, with Rule 303(g)` and `the transaction qualifies for the section 4(a)(6) exemption, with the temporary relief` carry it (fork F-303G-RELIEF-INDEPENDENT); from 2021-09-01 the first of these refuses for a transaction initiated in the window (F-RELIEF-LAPSE).
- The whole transaction under Rule 100(a) with the relief, `the transaction qualifies for the section 4(a)(6) exemption, with the temporary relief`, tests: eligibility with (b)(7), the offering limit, the investor's limit, the intermediary's duties with the 21-day relief, disclosure with the relief, and the reasonable basis that 301(d) and (e) ask for (`the intermediary has the Rule 301(d) or (e) reasonable basis where required`; fork F-301DE-IN-WHOLE, assumed, not ruled; tests section L).
  It also tests the prominent statement of 201(aa)(1)(iii) and (bb), as a conjunct: Rule 100(a)(4) makes the issuer's compliance with section 4A(b) and the related requirements a condition of the exemption, with Rules 202, 203(a)(3) and 203(b) the only exceptions (`regcf.l4`, the comment at lines 874-879), and Rule 201 is not one of them.
  The fork F-RELIEF-STATEMENT keeps the narrower question, whether certified statements suffice, which `financial statements required, with the temporary relief` still answers without reading the statement (assumed, not ruled; tests section L7).
  The statement is a duty and not a condition of the relief itself, and a condition of the exemption.
- Offering and investor limits: **checked, agree with my reading of the text on both sides of 2021-03-15, nothing changed** (tests section A).

### 5.2 What is not encoded, and why

- Rule 100(e), integration, refers to 17 CFR 230.152.
  The module refuses on every date, saying so.
- The release's other Parts: 229, 230 (including 230.241, which Rule 201(z) cross-refers to), 239 (the Form C items), 240 (including the new 12g5-1(a)(9) that counts a crowdfunding vehicle as one record holder), 249, 274.
  Found in the headings; their text was not read.
- 227.303(g) and 227.304(e): the 2021 change is a cross-reference only (instructions 11 and 12), but the paragraphs carry the first relief's other duties for expedited offerings initiated in the first window.
  The window closes for initiation on 2021-02-28 (2020-08-31 until the extension took effect on 2020-08-31), and the text of both paragraphs is in force as a rule date from 2020-05-04 through 2021-08-31, with 2021-09-01 the first day it is not; the window dates of 303(g)(1) are those of its lead-in as the eCFR returned it, and 304(e)'s are the independent reviewer's reading, not the encoder's.
  Encoded: the relief of 303(g)(1)(ii) from the 21-day period of 303(a)(2), dated (5.1).
  Not encoded: 303(g)(1)(i), the prominent posting of the (aa)(1) information; 303(g)(1)(iii), posting before any sale and accepting commitments only if the issuer has provided the (t) or (aa)(3) information; 303(g)(2), the funding portal's 21-day limit on directing funds; and 304(e), the 48-hour cancellation and early closing in place of 304(a) and (b).
  The words of (g) and (a)(2) come from the eCFR on 2021-01-01 and 2021-06-01 through the page reader; the release prints only the two cross-reference changes.
- The "except as allowed by 227.206" limb of 227.203(a)(1) as a Form C filing sequence.
- Rule 503(b)(2): the text names no procedure, official or period, so the module takes the waiver as an input and refuses the question how long the Commission has.
- Rule 204(e) does not feed Rule 204(b): `goes beyond the information permitted by paragraph (b)` is a flag the caller supplies, so a notice that states the planned use of proceeds changes no answer by itself on 2021-03-15 (not derived; said in a comment in the module).
- Whether sales to a vehicle and by it count twice toward the 12-month offering limit: the module is silent (F-VEHICLE-OFFERING-COUNT).
- The 30-day period in Rule 201(z): the module takes whether the communication falls in it as a yes or no, not a count of days.
- The 2022 inflation release's effect on the $107,000 and $250,000 bounds of Rules 201(aa)(3) and 201(bb): not checked.
- The text of the 2020 releases (85 FR 27116, 85 FR 54490): only the eCFR effective-date notes were read.
- A word-by-word comparison of 2020 paragraph (z) with 2021 paragraph (aa): read as a renumbering (fork F-Z-RENUMBER).

### 5.3 How the law was read, and what that does and does not support

Every page reached the encoder, and the independent reviewer, through a page-reading tool that **paraphrases**: it returns a summary with short exact quotes, not the page.
**No one has compared the regulatory words quoted in the modules and registers with a page, word for word.**
A mechanical check compared each quoted fragment with the tool's own saved returns, and so shows that a fragment is what the tool returned, not that the tool returned what the page says.
So: a long name in the modules is the encoder's wording; a quotation in a comment is a fragment the tool returned as exact, joined across at most the tool's limit; and where the tool only paraphrased, the paragraph is carried as a plain name.
The field names of `CrowdfundingVehicle` are paraphrase and say so.
Page numbers (Federal Register pages, footnotes, eCFR sections) come from the same tool and may be one off.
The tool remarked that the eCFR pages carried an unfilled date placeholder, so which version a page is rests on the date in the URL requested (the eCFR versioner API, `2021-01-01` and `2021-06-01`).
None of the release's explanatory prose is reproduced in the repository: it is cited by locator only (page, footnote).
The release's pages on vehicles and the investment limit (86 FR 3542 n.478, 3547; the band at 3539-3540) were read through the same tool, in windows that were truncated at both ends, and the economic-analysis pages were not read by the encoder.
Windows covering the whole release found no passage on whether the people behind a vehicle are limited; some pages were read once by a small reader model.
A second reader should check each quoted fragment, and each row of the map, against the pages.

### 5.4 Checks, 2026-12-22

`python3 -I l4count.py` over this folder, one `l4` process at a time, on four builds: the unstable prerelease of 2026-12-18, an unmerged build of the next unstable, `main` 1.7.119, and the `l4` binary I hold for build 121 (it reports `dev`; I did not compare it with the published asset).

| file | unstable | next unstable (unmerged) | main 1.7.119 and the build 121 binary |
|------|----------|--------------------------|----------------------------------------|
| `regcf-2021-tests.l4` | 748 satisfied, 0 failed, 0 refused, 0 errors | 748 satisfied, 0 failed, 0 refused, 0 errors | does not read: 714 errors |
| `regcf-2021.l4` | 0 assertions (checks, 2 warnings) | 0 assertions (checks, 2 warnings) | does not read: 39 errors |
| `regcf.l4` | 83 satisfied | 83 satisfied | does not read: 21 errors |
| `regcf-wizard.l4` | 29 satisfied, 2 warnings | 29 satisfied, **7** warnings | does not read: 23 errors |

748 + 83 + 29 is 860 assertions in all, and `encoding.json` says 860.

**This row needs `unstable`, as `encoding.json`'s `target` says.**
Neither `main` 1.7.119 nor the build 121 binary knows the rule-effective-time constructs `EVAL UNDER RULES EFFECTIVE AT` and `RULES EFFECTIVE DATE`: every one of the 797 errors is an unknown identifier for one of the two.
That includes `regcf.l4` and `regcf-wizard.l4` as deposited, which use the same constructs (18 and 19 such errors), so the 2021 extension did not make the row unreadable on `main`; it was never readable there.
`check.sh`'s comparison with a `main` build therefore does not apply to this row.

The two warnings in every file are `lint/deprecated-assume` on the two `ASSUME`s in `regcf.l4`, seen through the import; the checks also print an import-resolution warning that the environment's installed `prelude` and `daydate` differ from the embedded ones.
The wizard's five extra warnings on the next unstable are `check/export-assume-reached` (an `@export` reaches an `ASSUME` declared in another file); they appear on the untouched folder as well (baseline run before any change: 29 satisfied, 7 warnings).
Seven `#TRACE`s are read by hand (the harness does not count them): the Rule 206 solicitation breaches at day 3 on 2021-03-15; the pre-filing prohibition stays pending (7 days left) when the other act is done; a Rule 206 communication escapes the advertising restriction on 2021-03-15 and does not on 2021-03-14; and the Rule 201(bb) permission reads FULFILLED at days 100, 453 and 454 alike, because a MAY is never breached.

**Tests were written before the changes they test.**
Where a change to the module followed from a finding, its assertions were written first and run against the module as it stood, and all of them pass after the change.
Section I (149 assertions): 61 failed and 8 errored against the earlier module (the errors are `regcf.l4`'s unresolved assumed term, reached at rule dates before 2016-05-16, which `#ASSERT REFUSED` does not see).
Section K (101): 28 failed.
Section L (34): of the 28 written first, 11 failed against the module as it stood, exactly the 11 that expect FALSE; with the conjunct it tests taken out, 13 of the 34 fail.
Section L7 (21): 6 failed, exactly the six that expect FALSE with the statement missing and the relief used.
Five test mistakes of the encoder's showed on first run; none was edited to fit the code, each was corrected from the text or from an independent calculation, and each is explained in a comment in the tests.

**Mutation checks**, on scratch copies, one change at a time, on the unstable build, each run against the final module and tests:

- fourteen single-token changes to the module (each relief sunset moved a day; the (bb) window's closing date moved a day; the Rule 503 look-back endpoint closed; the (b)(1) boundary closed; the six-month limb on each clock moved to five months; the relief band's floor and ceiling moved; the Rule 204(b)(1) written/oral branch swapped; and others): each failed between 1 and 13 assertions;
- seven mutations of the Rule 303(g) function: each failed between 2 and 13;
- fifteen mutations of the 301(d)/(e) conjunct and of the Rule 301 definitions: each failed between 1 and 45;
- seven mutations of the prominent-statement conjunct and its test (dropped, negated, made unconditional, never met, covering the first relief only, covering (bb) only, joining the two reliefs with AND): each failed between 3 and 38;
- twelve removals of the guards that refuse rule dates before 2016-05-16, one at a time: ten failed two or four assertions of section K1, and two survived, `(b)(7)(i)-(ii)` and `the event disqualifies the person as of the filing`; those two guards are redundant today, because the definition each calls first refuses, and they are kept so that the claim for those two does not rest on a callee.

**Not checked:**

- Rule 502 and insignificant deviations, which the module does not model either way.
- Whether another function of the module disagrees with another in the way the whole transaction once disagreed with its parts (the review found those by comparing the whole transaction with a part; nothing enumerates the other pairs).

### 5.5 Findings about `regcf.l4` (unchanged)

- Its 21-day test (`the 21-day public availability period has run`, from a constant of 21 days with no date) ignores Rule 303(g)(1)(ii): for an expedited offering initiated in the first window (initiated 2020-05-04 to 2021-02-28) at a rule date from 2020-05-04 through 2021-08-31, `intermediary obligations are met` and `the transaction qualifies for the section 4(a)(6) exemption` answer FALSE with 5 days of public availability where the relief let it go ahead (found by the independent review's probe; pinned in tests section J as a documented gap, with the dated functions of `regcf-2021.l4` as the answer).

- Its refusal window `the rule date is inside the COVID-19 temporary rules window` ends on RULE date 2022-08-28.
  That is the last day an OFFERING may be initiated under Rule 201(bb), not the last day the paragraph is in force (2023-02-28).
  For a rule date from 2022-08-29 to 2023-02-28 it answers the ordinary tier for an offering that Rule 201(bb) still lets follow Rule 201(t)(1).
  Asserted in `regcf-2021-tests.l4` section B1, with a comment that the existing answer is not a claim about the law.
- Its refusal at `financial statements required` is an unresolved assumed term, not a `REFUSE`; `#ASSERT REFUSED` does not see it.
- Its comments cite "Rule 201(z)/(bb)" for the 2020-2022 relief; from 2021-01-14 the 2020 paragraph is (aa).
- `notice complies with Rule 204(b)` and `definition — terms of the offering` quote the amended wording with no date; they are right from 2021-03-15 and wrong before.
  `regcf-2021.l4` restates them dated.

### 5.6 A trap for future authors (silent; documented L4 behaviour, not a defect)

A deontic's time limit is not evaluated when `EVAL UNDER RULES EFFECTIVE AT` pins the rules: the pin does not cover a regulative value.
This is documented in l4-ide's `doc/reference/builtins/README.md`, "The pin is deep" (neither a HENCE or LEST followup nor the obligation's own WITHIN deadline is evaluated at pin time; the page's advice is to pin the values a contract reads, not the contract).
It is not a discovery of this encoding.
It is silent: a `RULES EFFECTIVE DATE` read inside a `WITHIN` clause reads today's date, with exit code 0, result `FULFILLED`, and the only trace of it a note that the permission "was entered at 0, after its own deadline of -1577".
A reproducer from the independent review shows a worse form: a `MUST` with a 100-day limit under the pinned rules reports a false `BREACH` at day 50 (the deadline read as 5), exit 0, no note.
I re-ran it on 2026-12-22 on both builds and saw the same.
A workaround that works, also from that review and re-run by the encoder: pin the value inside the limit, `WITHIN (`EVAL UNDER RULES EFFECTIVE AT` d `days allowed`)`, which gave `FULFILLED`.
In this module every time limit is nonetheless a number the caller supplies, and the day count is a separate pure function asserted under the pin; so none of the module's answers rests on it.
Passing the day count as a function argument, or forcing it in a branch condition, did not help in the encoder's own probe.
A related limit: a `MAY ... WITHIN n` is `FULFILLED` whether or not it is used in time, so the lapse of the relief is carried by the boolean predicates, not by the regulative form.
A future author who puts a `RULES EFFECTIVE DATE` in a `WITHIN` limit gets a wrong answer without a warning; a lint in L4 would be worth an issue (not filed).

### 5.7 Open questions

- Whether an offering initiated inside a relief window keeps the relief after its text lapses (F-RELIEF-LAPSE); the module refuses.
- Whether Rule 100(b)(7)'s first alternative still binds an issuer after the paragraph it names, 201(aa), lapsed on 2021-09-01, while its own text runs through 2023-02-28 (F-100B7-LAPSED-FIRST-RELIEF); the module refuses and names both readings.
- Whether the band of the relief is measured on the target or the maximum offering amount (F-RELIEF-BAND-AMOUNT); the module takes the maximum.
- Whether a vehicle that fails the (b)(2) definition alone is excluded by 100(b)(3) (F-3A9-DEFINITION); the module says it is.
- The two-clock reading of the (b)(7)(i) six-month limb (F-100B7I-SIX-MONTHS) excludes more issuers than the literal conjunction.
- Whose limit applies to people investing through a crowdfunding vehicle (F-100D-VEHICLE-INVESTORS): taken as the people, by consequence and not by a sentence of the text; the release's pages that were read, through the page reader, speak only of the issuer's own transfer to the vehicle.
- Communications before the offering statement, before 2021-03-15 (F-PREFILING-SOLICITATION): the module refuses; the independent review expected "not permitted".
- What a reader relying on the eCFR in 2021 was to do about Rule 201(z) (F-201Z-CFR-OMISSION).
- Whether the reasonable basis of 301(d) and (e) is a condition of the whole transaction under Rule 100(a)(3) (F-301DE-IN-WHOLE): the module takes it as one, on the independent review's preference; assumed, not ruled.
- Whether the prominent statement of 201(aa)(1)(iii) and (bb) is a condition of the whole transaction under Rule 100(a)(4) (F-RELIEF-STATEMENT): the module takes it as one, and takes it as no condition of the relief; assumed, not ruled.
- The existing refusal window of `regcf.l4` (5.5, first bullet): should it move to 2023-03-01 or be replaced by the dated function here?
- Whether the relief of 303(g)(1)(ii) is conditional on the intermediary's own duties under (g)(1)(i) and (iii) (F-303G-RELIEF-INDEPENDENT); the module takes it as independent.
- The 21-day test of `regcf.l4` is undated and wrong for an expedited offering in the first window (5.5): `regcf-2021.l4` has the dated functions, and `regcf.l4` is left as deposited.
