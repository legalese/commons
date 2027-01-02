# New York RAISE Act (General Business Law Article 44-B, as amended in 2026)

**Not for use as advice.**
This is a first draft.
No domain expert and no lawyer qualified in New York law has read it against the source.
Gates HG1 and HG2 have not been sought.
Version 0.1.0 covered critical safety incident reporting only; version 0.2.0 (2027-01-02) covers the whole article.
The text encoded is the legislature's bill print (S.8828, signed as Laws of 2026, chapter 96), converted to plain text by us; no published session law was obtained.
Its words were compared on 2027-01-02 with the New York Senate's web text of the article, which is not deposited (see "What was in force at 2027-01-02").

## Method and edition

- **Method, version 0.1.0 (incident reporting).** Solo workflow of the `encoding-a-subject` skill: one model working alone, a pinned brief, a coverage table, nouns first, tests written by hand from the source and a calendar, `check.sh` against a main build, `srcrefs.py check --strict` over every quotation.
  An independent test pass has been run (see "Independent test pass" below): 104 assertions, 102 satisfied, 2 failed as an expected red (F18), 0 refused.
- **Method, version 0.2.0 (the rest of the article).** One model working alone, from the same deposited text: the provisions listed first, the nouns added, two new law modules, questions added to the seat file, tests written by hand from the text and a calendar, `check.sh` and `srcrefs.py check --strict` again.
  Then an independent tester wrote expected answers for the whole article from its text before seeing the encoding (see "Independent test pass"), and a separate reader went through the modules and these notes against the article looking for faults.
  What the reader found was mended where the answer was new in version 0.2.0; where the answer was there before, version 0.2.0 left it and version 0.3.0 mended it (see "Answers mended in version 0.3.0").
  The mended questions were read afresh in version 0.3.0.
- **Method, version 0.3.0.** The same model changed four answers that the reader and the encoder had found doubtful, one at a time, each with tests written from the text.
  A fresh reader, working from the article and the questions only, then found no wrong answer on the facts given and seven faults of wording, which version 0.3.1 mends.
  The same reader then verified the reworded questions and found two more faults of wording (whose modifications count toward the operations, and what starts the 72-hour clock), which are mended.
- **Method, versions 0.3.1 and 0.3.2.** Wording only: 0.3.1 mended the faults the fresh reader found; 0.3.2 says in the questions that "its frontier models" is not defined, and a second reader's findings on that wording were mended.
- **Who wrote it, and whose law it is.** The model that wrote this encoding, Claude, is made by Anthropic, and Anthropic is one of the companies this article covers: Anthropic PBC is on the office's list of registered large frontier developers.
  The tester and the reader are the same maker's model, so neither is independent of that interest.
  So where a reading favours the developer, the fork register says so and quotes the words that support the other reading.
- **Sources**, both from the New York State Assembly's bill-search pages, read 2026-10-24 between 02:43Z and 02:50Z (details in `../../SOURCE-LICENSE.md` and each `.meta.json`):
  - `ny-s8828-2026-ch-96.txt`: S.8828, the chapter amendment, signed 2026-03-27 as chapter 96 of 2026. Its section 2 repeals Article 44-B as added in 2025 and adds a new Article 44-B (§§ 1420-1429); section 3 moves the 2025 act's effective date; section 5 says when it all takes effect. **This is the text encoded.** Role: authoritative (the legislature's own print; our plain-text conversion is unofficial).
  - `ny-s6953b-2025-ch-699.txt`: S.6953-B, the RAISE Act as first enacted, signed 2025-12-19 as chapter 699 of 2025 (§§ 1420-1425). Used only to say what the amendment changed. Role: authoritative, as above.
- **Why the Senate prints.** The Actions on each page record the Assembly bill being substituted by the Senate bill (A6453-B by S6953-B on 2025-06-12; A9449 by S8828 on 2026-02-25) and the Senate bill being signed. S8828's page shows `AMEND=` blank: there is no amended print, so the introduced print is the one passed. (Read on the fetched pages' Actions sections on 2026-10-24; the Actions are not part of the deposited text, and the pages themselves are not deposited: their sha256 is in each `.meta.json`.)
- **Edition and vintage.** Article 44-B as re-added by chapter 96, effective 1 January 2027 (chapter 96, sections 3 and 5, verified in the deposited text). The 2025 article is a second vintage, deposited and compared (see "What chapter 96 changed") but not encoded. On 2027-01-02 the New York Senate's pages showed no later change to the words ("What was in force at 2027-01-02").
- **Target compiler: `main`.** Checked with `1.7.124 (main, 78e7e3b, 2026-12-27)`, the main build this repository pins; `encoding.json` names it as `target`. Version 0.1.0 was written with main build 99.
- **Licence of the sources: UNDETERMINED** for the host pages (no terms found on nyassembly.gov); see `../../SOURCE-LICENSE.md`.

## Source gate (2026-10-24, about 10:43 to 10:50 SGT)

- `https://www.nysenate.gov/robots.txt`: HTTP 403, a Cloudflare challenge page ("Just a moment..."). Not used, not worked around.
- `https://legislation.nysenate.gov/robots.txt`: connection timed out after 20 s. Not used. The Senate open-legislation API needs a key; none was registered or used.
- `https://nyassembly.gov/robots.txt`: HTTP 200, `User-agent: GPTBot` / `Disallow: /` only. The bill pages for A06453, S06953, A09449 and S08828 (term 2025) each answered HTTP 200. Fewer than 15 requests in all.
- The chapter-amendment bill number (S8828 / A9449) came from a web search result (Wikipedia, secondary); the deposited S08828 page then confirmed it ("SIGNED CHAP.96", 03/27/2026).
- `http://public.leginfo.state.ny.us/robots.txt` (the Legislative Bill Drafting Commission's laws search, which the Assembly page links as "Laws"): connection timed out after 20 s, once, at about 03:09Z. Not used.
- **Outcome: passed**, with the legislature's own bill prints. No General Construction Law text was obtained: nysenate.gov is behind the challenge and public.leginfo.state.ny.us did not answer.

## What was in force at 2027-01-02

Read on the web on 2027-01-02; none of these pages is deposited.

- **The text.** The New York Senate's pages for the article, https://www.nysenate.gov/legislation/laws/GBS/A44-B and https://www.nysenate.gov/legislation/laws/GBS/1420 to /1429, were read that day (they had refused a program on 2026-10-24, see "Source gate").
  Each section showed "most recent revision (from 2026-04-03)".
  The words of the ten sections agree with the deposited S.8828, apart from how 10^26 is printed (F12) and the notes "NB Effective January 1, 2027".
- **The office.** The Department of Financial Services' office has a portal for reports, and lists six registered large frontier developers: Anthropic PBC, Google LLC, Meta Platforms, Microsoft, OpenAI OpCo and SpaceX Super Intelligence (https://www.dfs.ny.gov/reports_and_publications/press_releases/pr20270101).
- **Regulations.** No regulation under the article was found on the pages read.
  So no federal standard designated under § 1422(8) is known (F13), and no rule that settles a fork below.
- **The incident form asks for more than the article lists.** The office's form for incidents (https://www.dfs.ny.gov/digit/Frontier-Developers) asks for more than the four things in § 1422(1).
  `what must my report give` answers with those four only (F11), so a developer that files has to follow the form.

## Seat

The frontier developer: a company that has trained, or begun to train, a foundation model with more than 10^26 operations, or one asking whether it is one.
Questions are asked in its voice ("Am I a frontier developer?", "Must I report this incident to the office, and by when?", "Must I have a published frontier AI framework?", "May I develop, deploy, or operate a frontier model in New York?", "What is the most the Attorney General can recover?").
Provisions that address only the office within the Department of Financial Services or the Attorney General are encoded for what they mean to the developer, or recorded as inert.
Where the text distinguishes a **large** frontier developer (revenue with affiliates over $500,000,000), the encoding asks for revenue and answers accordingly: incident reporting, the transparency report and the ban on false statements about catastrophic risk bind every frontier developer; the framework, the internal-use summaries, the disclosure statement and the § 1427 civil penalty reach only a large one (F1).

## What is encoded, and what is not

The whole article is encoded for what it means to a frontier developer, except the provisions in the list of inert ones below.

Modules (all import within this folder only):

- `raise-domain.l4`: nouns only.
- `raise-definitions.l4`: § 1420(2), (3), (4), (6), (8), (9), (10) and § 1423.
- `raise-reporting.l4`: §§ 1425, 1426 (scope and exceptions); § 1422(1) (report items), (3)(a) (72 hours), (3)(b) (24 hours), (3)(c) (amended report), (6) (FOIL exemption of incident reports), (8)-(10) (the federal route); chapter 96 §§ 3, 5 (effective date); and the one test of who a duty binds that the two modules below share.
- `raise-publication.l4` (new in 0.2.0): § 1421 (the frontier AI framework, its yearly review and its modifications, the transparency report, false or misleading statements, redactions) and § 1420(5) ("deploy").
- `raise-disclosure.l4` (new in 0.2.0): § 1422(2) (internal-use summaries), § 1422(4), (5), (7) and § 1428(6) (what the office does with what it is sent), § 1422(6) (the exemption as it bears on each thing sent), § 1428(1)-(4) (the disclosure statement, its renewal and contents, the share of the costs).
- `raise-penalty.l4`: § 1427(1), (2) (Attorney General, $1,000,000 / $3,000,000, large frontier developers only, every failure the subdivision lists, no private action); § 1428(5) (office's $1,000 a day for a missing disclosure statement).
- `raise-seat.l4`: 31 `@export` questions, 14 from version 0.1.0 and 17 new.
- `raise-tests.l4`: 262 assertions, expected values by hand (70 from version 0.1.0, 156 from 0.2.0 and 36 from 0.3.0 and 0.3.1; which of the earlier ones changed is in "Answers mended in version 0.3.0" and "Wording mended in version 0.3.1").
- `tests-independent.l4`: the independent pass over version 0.1.0, changed only in the lines listed in "Answers mended in version 0.3.0".
- `tests-independent-whole.l4`: the independent pass over the whole article, 114 assertions; its answers, written first, are in `tests-independent-whole-answers-first.md`.

Not encoded, each with its reason in the coverage table: § 1424, § 1427(3), § 1429, and chapter 96 §§ 1 and 4.

There is no duty rule (`PARTY ... MUST`) in this encoding: every duty is answered by a question that says whether it binds and by when, as in version 0.1.0, so `bare-duties.py` lists none.

### What version 0.2.0 changed in version 0.1.0

- **No existing answer changed in version 0.2.0** (four did in 0.3.0, below). The 14 questions keep their names, inputs and answers; the 70 tests and the 104 independent assertions are unchanged and come out as before.
- **The penalty question knows more failures.** `a failure of mine` had two values and has thirteen, and `what I can be made to pay for the failure` has one new kind of answer, for a failure § 1427(1) does not plainly reach.
- **One test moved.** The test of §§ 1425 and 1426 is now a rule of its own, which the old rule and the new modules both call.

## Where the text differs from the brief

- **Penalty reaches only large frontier developers.** The brief's "the Attorney General may sue, with civil penalties ... up to $1 million for a first violation and $3 million for subsequent ones" is right as to amounts (verified, § 1427(1)), but § 1427(1) applies "where a large frontier developer ... fails to report"; a frontier developer that is not large has the duty (§ 1422(3)(a)) and no § 1427 penalty.
- **"Subsequent" is per violation.** The text says "not to exceed three million dollars per subsequent violation", "determined based on the severity of the violation" (verified).
- **No California deemed-compliance.** The brief asked whether complying with California or a federal regime counts. Article 44-B has a federal route only (§ 1422(8)-(10)): the office designates a federal law, regulation or guidance document by regulation, and a developer that declares its intent is "deemed in compliance with subdivision three" to the extent it meets it, must copy its federal reports to the office, and commits "a violation of this article" if it fails the federal standard. Nothing in Article 44-B mentions California or any other state (verified by reading the whole deposited text; `grep -i california` finds nothing in either deposit).
- **No preemption or federal-contract clause.** Unlike SB 53's SEC. 5(d), (e), Article 44-B has no clause switching itself off for federal preemption or a conflicting federal contract. § 1424 only says its duties are cumulative.
- **The 72-hour clock has two starting events**, "a determination that a critical safety incident has occurred" or "learning facts sufficient to establish a reasonable belief that a critical safety incident has occurred" (verified, § 1422(3)(a)). The brief had both; the encoding takes whichever came first (F8).
- **The 24-hour disclosure** goes "to an authority, including any law enforcement agency or public safety agency with jurisdiction, that is appropriate based on the nature of that incident and as required by law" (verified, § 1422(3)(b)). The brief's "does not replace the 72-hour report" is consistent with "Subject to paragraph (b)" read as F4, but the text does not say so in terms.
- **Effective date 1 January 2027** (verified: chapter 96 § 3 amends chapter 699 § 3 to read "January 1, 2027"; § 5 makes chapter 96's §§ 1, 2, 4 take effect on the same date as chapter 699).
- **Signing dates** 2025-12-19 (chapter 699) and 2026-03-27 (chapter 96) were read on the fetched pages' Actions sections, which are not part of the deposited text (page sha256 in each `.meta.json`); the bill texts themselves carry no signing date.
- **Effective date as a constant, not an input.** The brief asked for the effective date as an explicit input. It is a constant here (`the day the article takes effect`, 2027-01-01), because the text fixes it (chapter 96 §§ 3, 5); the input the developer gives is the moment its clock started, and a start before that date is answered "not covered by this encoding" (F14).

## What chapter 96 changed (2025 text against 2026 text)

| Point | Chapter 699 of 2025 (as first enacted) | Chapter 96 of 2026 (encoded) |
| --- | --- | --- |
| Who must report | a "large developer" (trained a frontier model and spent over $100,000,000 in compute costs on frontier models), § 1421(4) | every "frontier developer", § 1422(3)(a) |
| What is reported | each "safety incident" (known critical harm, or one of four kinds of incident giving demonstrable evidence of increased risk of critical harm), § 1420(13) | each "critical safety incident" (four kinds), § 1420(4) |
| Frontier model | > 10^26 operations AND compute cost > $100,000,000, or a distilled model with compute cost > $5,000,000, § 1420(6) | foundation model trained with > 10^26 operations, § 1420(9) |
| Harm threshold | "one hundred or more people" or "at least one billion dollars", § 1420(7) | "more than fifty people" or "more than one billion dollars", § 1420(3) |
| Recipient | the Attorney General and the Division of Homeland Security and Emergency Services | the office within the Department of Financial Services |
| Clock | 72 hours from "learning of the safety incident" or from facts sufficient for a reasonable belief | 72 hours from "a determination" or from facts sufficient for a reasonable belief |
| 24-hour disclosure | none | § 1422(3)(b) |
| Amended report, FOIL exemption, federal route | none | § 1422(3)(c), (6), (8)-(10) |
| Penalty | up to $10,000,000 first, $30,000,000 subsequent, for violating § 1421; injunctive or declaratory relief | up to $1,000,000 first, $3,000,000 per subsequent, large frontier developers only; no injunction clause |
| Disclosure statement and fees | none | § 1428 |
| Framework or protocol | a written "safety and security protocol", implemented and published before deploying, a copy sent to the Attorney General and the Division, § 1421(1) | a frontier AI framework, written, implemented, complied with and published; no copy goes to the office, § 1421(1) |
| Ban on deploying | "shall not deploy a frontier model if doing so would create an unreasonable risk of critical harm", § 1421(2) | none |
| Transparency report | none | § 1421(3) |
| Retention | the unredacted protocol, and the tests and results, "for as long as a frontier model is deployed plus five years", § 1421(1)(b), (d) | the redacted information, "for five years", § 1421(5)(b) (F39) |
| False statements | "knowingly make false or materially misleading statements or omissions in or regarding documents produced pursuant to this section", § 1421(5) | "a materially false or misleading statement", with no mention of knowledge, and not if made in good faith and reasonable, § 1421(4) |
| What is penalized | "a violation of section fourteen hundred twenty-one", § 1422(1)(a) | a list of failures, § 1427(1) (F27) |
| Takes effect | "on the ninetieth day after it shall have become a law" | January 1, 2027 |

All rows were read in the two deposited texts, on 2026-10-24, and the six before "Takes effect" on 2027-01-02.

## Answer table: what is owed, by when, and what follows

| Duty | Who | Starts | Period, unit, counting | To whom | Pin |
| --- | --- | --- | --- | --- | --- |
| Report a critical safety incident | every frontier developer, for its own frontier models | the earlier of: determining that a critical safety incident occurred; learning facts sufficient to establish a reasonable belief that one occurred (F8) | 72 hours, as 4,320 minutes on the UTC scale; exactly 72:00 is in time, 72:01 is late (F10); no weekend or holiday rule (F9) | the office within the Department of Financial Services | § 1422(3)(a) |
| Disclose an imminent-risk incident | every frontier developer (not limited to its own models, F16) | discovering that a critical safety incident poses an imminent risk of death or serious physical injury | 24 hours, as 1,440 minutes on the UTC scale, inclusive | an appropriate authority, including a law enforcement or public safety agency with jurisdiction (none named, F17) | § 1422(3)(b) |
| Amended report | a frontier developer that filed an initial report | discovering more information | no period stated ("may") | the office | § 1422(3)(c) |
| Copy federal reports | a developer on the federal route | sending a federal critical safety incident report | "concurrently" | the office | § 1422(9)(b)(iii) |
| Frontier AI framework: write, implement, comply with, publish | large frontier developers only | from the first day the article binds it; no time to put the first one in place is given | - | its internet website | § 1421(1) |
| Review the framework, and update it as appropriate | large only | the last review (F31); no start is given for the first year | one year, by the calendar, last day in time | - | § 1421(2)(a) |
| Publish a modified framework and the justification | large only | making a material modification | 30 days, the day of the modification not counted, the 30th in time; no weekend or holiday rule (F32) | clearly and conspicuously | § 1421(2)(b) |
| Transparency report | every frontier developer; a large one adds four summaries | deploying a new frontier model or a substantially modified version of an existing one | before, or at the same time as, deploying | its internet website | § 1421(3) |
| No materially false or misleading statement | every frontier developer on catastrophic risk and its management; a large one also on its framework | making the statement | - | anyone | § 1421(4) |
| Keep what was redacted | a frontier developer that redacts a document it publishes under § 1421 | the redacted document is published (F39) | 5 years | - | § 1421(5)(b) |
| Summary of internal-use assessments | large only | the last summary; no start is given for the first (F41) | 3 months, by the calendar, or another reasonable schedule the office has agreed to | the office | § 1422(2)(a) |
| Current disclosure statement on file, and the required share paid | a large frontier developer that develops, deploys or operates a frontier model in whole or in part in New York | before it does | renewed after 2 years, or on a transfer of the model or a material change to the information, whichever is earliest (F44) | the office | § 1428(1), (2) |
| Share of the office's costs | large only | assessment by the department | no amount or basis stated | the department | § 1428(4) |
| Civil penalty | large frontier developers only (F1) | a failure § 1427(1) lists (next table) | up to $1,000,000 first violation, up to $3,000,000 per subsequent violation, by severity; counting not stated (F19) | recovered by the Attorney General in a civil action; no private right of action | § 1427(1), (2) |
| Office penalty | a person developing, deploying or operating "a large frontier model" in part in New York without a current disclosure statement, with false information, or not paying an assessment (F20) | each day of failure | $1,000 a day, plus an amount equal to the assessments owed, after notice and hearing | levied by the office | § 1428(5) |

Every figure in this table was read in `ny-s8828-2026-ch-96.txt`; none rests on a secondary source.

### Which failures § 1427(1) reaches

The amounts are the same in every row that reaches: up to $1,000,000 for a first violation and up to $3,000,000 for each subsequent one, and only for a large frontier developer.

| What the developer failed to do | Duty | Words of § 1427(1) | Answer |
| --- | --- | --- | --- |
| report an incident to the office within 72 hours | § 1422(3)(a) | "fails to report an incident as required by section fourteen hundred twenty-two" | reached |
| disclose an imminent-risk incident within 24 hours | § 1422(3)(b) | the same words | open, F18 |
| publish a compliant framework | § 1421(1) | "fails to publish or transmit a compliant document required to be published or transmitted under this article" | reached |
| publish a modified framework and its justification within 30 days | § 1421(2)(b) | the same words | reached (F30) |
| publish a compliant transparency report before or at deployment | § 1421(3) | the same words | reached (F30) |
| transmit a compliant internal-use summary when due | § 1422(2)(a) | the same words | reached (F30) |
| send the office copies of federal incident reports | § 1422(9)(b)(iii) | the same words, or "fails to report an incident" | reached (F46) |
| keep to the ban on false or misleading statements | § 1421(4) | "makes a statement in violation of subdivision four of section fourteen hundred twenty-one" | reached |
| comply with its own framework | § 1421(1) | "fails to comply with its own frontier AI framework" | reached |
| meet the designated federal standard after declaring for it | § 1422(9)(b)(ii) | none by name; § 1422(9)(b)(ii) calls it "a violation of this article" | open, F27 |
| have a current disclosure statement on file | § 1428(1) | none by name; the statement is "filed" | open, F28; § 1428(5) applies in any case |
| review the framework within the year | § 1421(2)(a) | none by name | open, F29 |
| keep the unredacted information for five years | § 1421(5)(b) | none by name | open, F29 |
| pay the share of the costs | § 1428(1), (4) | none | not an option in the question; § 1428(5) deals with it |

§ 1422(9)(b)(ii) therefore adds a *violation of the article* and does not plainly add a *failure that § 1427(1) penalizes*.

## Fork register

| # | Ambiguity | Readings | Taken | Text |
| --- | --- | --- | --- | --- |
| F1 | Does the penalty reach a frontier developer that is not large? | (a) yes, through "fails to report"; (b) no | (b) | § 1427(1): "where a large frontier developer ... fails to report an incident as required by section fourteen hundred twenty-two" |
| F2 | Are the thresholds strict? | strict / inclusive | strict: > 10^26 operations, > $500,000,000, > 50 people, > $1,000,000,000 | "greater than", "in excess of", "more than" |
| F3 | Is a model still in training a frontier model before it passes 10^26 operations? | (a) no: a frontier model "was trained using" more than 10^26, in the past; (b) yes, once its training has begun and more than 10^26 is intended: a frontier developer is one who has "initiated the training of, a frontier model", which can be so only if a model in training already is one | neither, from version 0.3.0: the questions about an incident answer "it depends" and write both out. (a) would favour the developer, which then reports nothing that happens with a model in training. Who is a frontier developer is not in doubt: § 1420(8) counts what the person "intends to use". The transparency report question still takes (a), and its description says so | § 1420(9)(a) "was trained using a quantity of computing power greater than"; § 1420(8) "has trained, or initiated the training of, a frontier model, with respect to which the person has used, or intends to use"; also § 1425 "developed", § 1428(1) "develop" |
| F4 | "Subject to paragraph (b)" | (a) both duties owed; (b) the 24-hour disclosure displaces the 72-hour report | (a), where the model is one of the developer's own; for another's model only the disclosure is owed (F16) | § 1422(3)(a), (b) |
| F5 | When has a catastrophic risk "materialized"? | the described event at its stated size has happened and no exclusion applies | as stated | § 1420(3), (4)(b) |
| F6 | Overlapping kinds | list every kind that fits | as stated | § 1420(4) |
| F7 | Is deployment an element of the reporting duty? | no | no | § 1422(3)(a) "pertaining to one or more of its frontier models" |
| F8 | Two starting events for 72 hours | (a) earlier of the two; (b) later; (c) either, at the developer's choice | (a): each "within seventy-two hours" sentence is a deadline, so the earlier one binds | § 1422(3)(a) |
| F9 | Time zone, daylight saving, holidays | the text names no zone and no counting rule | moments carry their UTC offset and are counted on the UTC scale; no weekend or holiday extension. New York's General Construction Law was NOT deposited (nysenate.gov blocked); that it has day-counting and holiday rules (§§ 20, 25-a) is **recalled, not checked**, as is the expectation that they speak of days, not hours | § 1422(3) |
| F10 | Is exactly 72 (24) hours "within"? | inclusive / exclusive | inclusive | "within seventy-two hours", "within twenty-four hours" |
| F11 | § 1422(1) describes the office's mechanism, not the developer's report | (a) the four items are what a report gives; (b) only what the mechanism takes | (a) | § 1422(1) |
| F12 | The deposited page prints "10§26" | read as 10^26 | 10^26 | § 1420(9)(a); the § is the page's byte A7 (see meta.json); not compared with an official print |
| F13 | Federal route | one input: a designated federal standard exists, the developer has declared, and neither has been revoked | as stated; no designation was known on 2026-10-24 | § 1422(8)-(10) |
| F14 | Effective date and pre-2027 events | (a) a clock that started before 2027-01-01 is not covered; (b) the duty attaches on 2027-01-01 to earlier events | (a), answered "not covered by this encoding"; for the 24-hour disclosure the clock starts with the discovery of the imminent risk, even if the incident was known before 2027; 1 January 2027 is the day in New York (F48). Separately: chapter 699's original § 3 ("ninetieth day after it shall have become a law") would by a plain count (2025-12-19 + 90 days = 2026-03-19, a calendar count, not a General Construction Law computation) have fallen before chapter 96 was signed (2026-03-27). Whether the 2025 article was briefly in force is not decided here; nothing in this encoding depends on it | chapter 96 §§ 3, 5 |
| F15 | "the preceding calendar year" | preceding the incident / the question / the act | not decided; revenue is one input | § 1420(10) |
| F16 | Is the 24-hour duty limited to the developer's own models? | (a) no, read literally; (b) yes, by analogy with (a) | (a): the disclosure is owed for an incident with anybody's frontier model. The 72-hour report is not, because paragraph (a) has the words that (b) lacks | § 1422(3)(b) "a critical safety incident"; (3)(a) "pertaining to one or more of its frontier models" |
| F17 | 24-hour recipient | the text names a class, not an agency | none named; "as required by law" computes nothing | § 1422(3)(b) |
| F18 | Does § 1427 reach a missed 24-hour disclosure? | "fails to report an incident as required by section 1422"; (3)(b) says "disclose" | not decided; the answer says "only if" | § 1427(1), § 1422(3)(b) |
| F19 | Counting violations; "first" vs "subsequent" | not stated | the developer says whether this is its first violation | § 1427(1) |
| F20 | "large frontier model" in § 1428(5) | § 1420 defines "frontier model" and "large frontier developer", not "large frontier model" | the encoding computes only the amount and does not decide who § 1428(5) reaches; the question says that the penalty may not reach the person asking | § 1428(5) |
| F21 | § 1422(6) exempts "a report of assessments of catastrophic risk from internal use pursuant to section fourteen hundred twenty-one"; the summaries are required by § 1422(2) | (a) the cross-reference is a slip for § 1422(2), and the exemption covers the summaries; (b) it means a report that § 1421 requires, and there is none; (c) no slip: "pursuant to section 1421" goes with the assessments, which § 1421(1)(j) has the framework provide for, and the summary sent under § 1422(2) is the report of them | not decided: the answer says "exempt if". It also says that a copy the office passes on is exempt if a summary is a "report" under § 1422(5)(a) ("Any report transmitted"); § 1422(2)(b) calls them "reports related to internal use". (a) and (c) favour the developer | § 1421(1)(j); § 1422(2)(a), (b), (5)(a), (6) |
| F22 | Does a fine-tuner of another developer's base model count the base model's training run? | (a) yes, (9)(b) aggregates the original run; (b) no, (8) asks what "the person has used" and (9)(b) counts what "the developer applies" | (a), in effect: `operations used so far` asks for a count that includes "the original training run", so a fine-tuner that also answers that it trained the model is a frontier developer, whatever it spent itself. (b) favours the developer (raised by the independent tester) | § 1420(8), (9)(b) |
| F23 | Whose "determination" starts the 72-hour clock? | (a) the developer's own; (b) anyone's (the office, a court, a third party) | (a), the developer states the moment; open (raised by the independent tester) | § 1422(3)(a) "from a determination", no actor |
| F24 | What does "to the extent" limit in § 1426(1)? | (a) the university is outside only for its academic research; (b) the whole university is outside | (a): the input asks whether the question is about that academic research (raised by the independent tester) | § 1426(1) |
| F25 | Can a governmental body be a frontier developer? | "Person" is an individual or a listed business form, "or any other nongovernmental organization" | no, but not encoded: no input asks whether the developer is governmental (raised by the independent tester) | § 1420(14) |
| F26 | Is the office's annual report published? | the text says it is produced and transmitted to named officials | inert; the text does not say it is published (raised by the independent tester) | § 1422(7)(a), (c) |

### Forks opened by version 0.2.0

Every choice in this table, and in the row F21 above, is decided by Claude 2027-01-02, pending Meng's review.
The last column says whether the reading taken favours the developer and, where nothing was decided, which reading would.

| # | Ambiguity | Readings | Taken | Text | Favours the developer? |
| --- | --- | --- | --- | --- | --- |
| F27 | Does § 1427 reach a failure to meet the designated federal standard? | (a) yes: § 1422(9)(b)(ii) makes it "a violation of this article", § 1427(1) sets its amounts per "violation", and where the standard is not met the deeming of (9)(b)(i) falls away, so the incident is not reported as § 1422 requires; (b) no: § 1427(1) penalizes a list of failures, and this is not one of them; the 2025 text penalized any "violation of section fourteen hundred twenty-one" | not decided for a failure that is not one of reporting. Where what was missed is the federal duty to report an incident, and the office got no report within 72 hours either, the answer says that § 1427 reaches it | § 1422(9)(b)(i), (ii); § 1427(1) | (b) would |
| F28 | Does § 1427 reach a missing disclosure statement? | (a) yes: it is a document the developer has to send the office, and § 1428(5) is "in addition to any other penalty or liability that may be imposed under this article"; (b) no: § 1427(1) says "published or transmitted", § 1428 says "filed", and § 1428(5) is its own penalty | not decided; the answer says "only if", and that the office has its own penalty under § 1428(5) in any case. (a) is at least as good | § 1427(1), § 1428(1), (5) | (b) would |
| F29 | Does § 1427 reach a missed yearly review, or a failure to keep unredacted information for five years? | (a) yes: the framework has to describe "revisiting and updating" itself, so a missed review is a failure to comply with it, and keeping the information is part of what makes a redacted document compliant; (b) no: neither is a document, a statement or an incident | not decided; the answer says what would have to be so | § 1421(1)(f), (2)(a), (5)(b); § 1427(1) | (b) would |
| F30 | Is a document published or transmitted late a failure "to publish or transmit" it? | (a) yes, once the time has run out; (b) no, if it is published in the end | (a) | § 1427(1); § 1421(2)(b) "within thirty days", (3)(a) "Before, or concurrently with" | no |
| F31 | "at least once per year" | (a) no more than a year from one review to the next; (b) once in each calendar year | (a), the same date one year on (29 February goes to 28 February). The text gives no start for the first year, so a developer that has not reviewed since 2027-01-01 gets no date | § 1421(2)(a) | the count, no; **giving no first date, yes**: on any reading, a developer bound since 1 January 2027 that has reviewed nothing by the end of its first year is late, and the answer does not say so |
| F32 | Counting the thirty days | the day of the modification counted or not; the last day extended over a weekend or holiday or not | the day of the modification is not counted, the thirtieth day after it is in time, no extension. New York's General Construction Law is not deposited (F9) | § 1421(2)(b) "within thirty days" | partly: counting the day of the modification would end the period a day earlier; a holiday rule could end it later |
| F33 | Must the deployed model be one the developer trained? | (a) no, read literally; (b) yes, because § 1421(1) speaks of "the large frontier developer's frontier models" | (a), as in F16 | § 1421(3)(a) "deploying a new frontier model" | no |
| F34 | What does publishing in a larger document excuse? | (a) only the form: the information may sit in a system card or model card; (b) everything in the paragraph, the time and the place included | (a): the document still has to be published clearly and conspicuously on the website, before or at the same time as the deployment | § 1421(3)(c) "shall be deemed in compliance with the applicable paragraph" | no; (b) does |
| F35 | Is an affiliate or a contractor a "third party"? | not defined | the developer states whether it makes the model available to a third party | § 1420(5)(a) | left to the developer |
| F36 | When is a model "substantially modified"? | by an outside standard; by the developer's own framework | the developer states it; § 1421(1)(f) has the framework describe how the developer decides | § 1421(1)(f), (3)(a) | left to the developer |
| F37 | "materially false or misleading" | (a) "materially" goes with both words; (b) any misleading statement is caught | not decided: the question is asked in the article's words | § 1421(4)(a) | left to the developer |
| F38 | Must the framework cover models with no New York connection? | (a) no; (b) yes | (a) | for (a), § 1425 "This article shall only apply to frontier models that are developed, deployed, or operating in whole or in part in New York state"; for (b), § 1421(1) "applies to the large frontier developer's frontier models" | **yes** |
| F39 | From when do the five years run? | from the redaction; from publication; from the last day the redacted version is up | from the day the redacted document is published | § 1421(5)(b) "shall retain the unredacted information for five years" | **partly**: counting from the last day the redacted version is up would keep it longer; "any published version of such document" supports that, and the 2025 text said "for as long as a frontier model is deployed plus five years" |
| F40 | Is a summary due for three months in which no assessment was made? | (a) no: it is a summary "of any assessment"; (b) yes, one that says so: "every three months" | not decided; the answer says so | § 1422(2)(a) | no; (a) would |
| F41 | When is the first summary due, and how are three months counted? | the text gives no start | no date for the first; after that, the same day of the month three calendar months on, or the last day of a shorter month | § 1422(2)(a) "every three months" | the count, no; **giving no first date, yes**: a developer bound since 1 January 2027 that has assessed the risk and sent nothing for many months has not sent a summary "every three months", and the answer does not say so. Three months after the article takes effect, 1 April 2027, is the other reading |
| F42 | Which ownership lists does a developer give? | (a) each sentence of (c) that fits, so a private company with a publicly traded parent gives all three lists; (b) the parent alone decides | (a). A developer where neither it nor its parent is private, closely held or publicly traded gives none | § 1428(3)(c) "or the ultimate parent" in both sentences | no |
| F43 | "such owner", "its predecessors", "at the time of registration" | nothing in the article is an owner or a registration | read as the developer, its predecessors, and the time of filing | § 1428(3)(c) | no |
| F44 | Is a disclosure statement still "current" after a transfer or a material change? | (a) no, until it is renewed; (b) yes, for a reasonable time | (a): it is current up to and on the day of the event | § 1428(2) "It shall be renewed ... whenever" | no |
| F45 | Before the department has assessed a share, is "the required share" paid? | (a) nothing is required yet, so the ban does not bite for want of payment; (b) the developer has not paid it, so it may not go on | (a) | for (a), § 1428(4) "shall be assessed in pro rata shares by the department"; for (b), § 1428(1) "without having a current disclosure statement filed with the office and paying the required share" | **yes** |
| F46 | Are copies of federal incident reports a document "required to be ... transmitted"? | (a) yes, or failing to send them is a failure to report an incident as § 1422 requires; (b) no, § 1422(9)(b)(iii) says "send" | (a) | § 1422(9)(b)(iii), § 1427(1) | no |
| F47 | Is a smaller developer's false statement about its own framework within § 1421(4)(a)(i)? | (a) yes, where it is also a statement about "its management of catastrophic risk": § 1420(7) defines the framework as "protocols to manage, assess, and mitigate catastrophic risks"; (b) no: (a)(ii) deals with statements about the framework and binds only a large developer, and would add nothing if (a)(i) covered them | the developer says whether the statement is about managing that risk, and the question says that one about the framework can be. If it says no, the answer is "no violation" | § 1420(7); § 1421(4)(a)(i), (ii) | (b) would |
| F48 | Whose 1 January 2027 is it? | (a) New York's; (b) the day where the developer is; (c) the day by UTC | (a), a reading the article does not state. Midnight is taken at UTC-5, New York's standard time | chapter 96 § 3 "January 1, 2027", with no place | west of New York no, east of it yes; (b) would in the west |
| F49 | Which models are "its frontier models" in § 1422(3)(a)? | (a) those the developer has trained or begun to train, as § 1420(8) defines the developer by its training; (b) also a frontier model another developer trained that it has bought, deploys or otherwise uses as its own | (a): for an incident with another developer's model the answer is that no report to the office is owed. The article does not define the words, so the two questions that turn on them say that this is open to doubt (from version 0.3.2) | § 1422(3)(a) "pertaining to one or more of its frontier models"; § 1428(2) contemplates a transfer of ownership of a developer; the same words are in § 1421(4)(a)(i) and § 1422(2)(a) | yes |

Readings taken in version 0.1.0 that favour the developer, with the words for the other reading:

- F1 (no § 1427 penalty for a developer that is not large): § 1422(3)(a) puts the duty on "a frontier developer", and § 1422(9)(b)(ii) speaks of a violation "by a frontier developer", without "large".
- F3 (a model still in training is not yet a frontier model) was such a reading until version 0.3.0; it is now left open for an incident and still taken for the transparency report.
- F5 (kind (b) needs harm at the full size of a catastrophic risk): § 1420(4)(b) says "harm resulting from the materialization of a catastrophic risk" and gives no size for the harm.
- F10 (exactly 72 or 24 hours is in time): "within seventy-two hours" does not say whether the last moment is included.
- F14 (a clock that started before 2027-01-01 is not covered): § 1422(3)(a) says "any critical safety incident". The 24-hour question follows it from version 0.3.0, for the day the imminent risk was discovered. The questions added in version 0.2.0 follow it too: a deployment, a statement or a modification before that day is answered "the article takes effect on 1 January 2027, after the day in question".

Which way the answers mended in version 0.3.0 move what a developer owes:

- (1) narrows it: no 72-hour report for an incident with somebody else's frontier model. The words for the other reading are that § 1422(3)(a) begins "Subject to paragraph (b) of this subdivision", which ties the two duties together.
- (2) narrows it: no disclosure for an imminent risk discovered before 2027. The words for the other reading are "If a frontier developer discovers", with no date in the paragraph, and the risk may still be imminent when the article takes effect.
- (3) widens it for a developer west of New York, whose clock counts from as early as 21:00 on 31 December in California, and narrows it for one east of New York, where the first hours of 1 January are still 31 December in New York (until 05:00 in London). The words for the other reading are that the article names no place.
- (4) widens it: a developer that was told it owed nothing for an incident with a model in training is told that it may. The words for the reading that favours the developer are "was trained using" in § 1420(9)(a).

Source lines for the three readings above that favour the developer in whole or in part (F38, F39, F45):

```
-- src:172 | 14 § 1421. Transparency requirements. 1. A large frontier developer shall
-- src:173 | 15 write, implement, comply with, and clearly and conspicuously publish on
-- src:174 | 16 its internet website a frontier AI framework that applies to the large
-- src:175 | 17 frontier developer's frontier models and describes in detail how the
-- src:176 | 18 large frontier developer handles all of the following:
-- src:252 | 37 (b) If a frontier developer redacts information in a document pursuant
-- src:253 | 38 to this subdivision, such frontier developer shall describe the charac-
-- src:254 | 39 ter and justification of such redaction in any published version of such
-- src:255 | 40 document to the extent permitted by the concerns that justify redaction
-- src:256 | 41 and shall retain the unredacted information for five years.
-- src:382 | 53 § 1425. Scope. This article shall only apply to frontier models that
-- src:383 | 54 are developed, deployed, or operating in whole or in part in New York
-- src:384 | 55 state.
-- src:410 | 24 § 1428. Large frontier developer disclosure. 1. Except as otherwise
-- src:411 | 25 provided in this section, no large frontier developer may develop,
-- src:412 | 26 deploy, or operate a frontier model, in whole or in part in New York
-- src:413 | 27 state, without having a current disclosure statement filed with the
-- src:414 | 28 office and paying the required share.
-- src:441 | 55 4. Large frontier developers shall be assessed in pro rata shares by
-- src:442 | 56 the department to defray the operating expenses, including all direct
-- src:444 | 1 and indirect costs, of administering the obligations imposed by this
-- src:445 | 2 article.
```

Source lines for F22 to F26, quoted mechanically from `ny-s8828-2026-ch-96.txt` with `srcrefs.py quote`:

F22:

```
-- src:151 | 49 (b) The quantity of computing power described in paragraph (a) of this
-- src:152 | 50 subdivision shall include computing for the original training run and
-- src:153 | 51 for any subsequent fine-tuning, reinforcement learning, or other materi-
-- src:154 | 52 al modifications the developer applies to a preceding foundation model.
```

F23:

```
-- src:280 | 8 3. (a) Subject to paragraph (b) of this subdivision, a frontier devel-
-- src:281 | 9 oper shall report any critical safety incident pertaining to one or more
-- src:282 | 10 of its frontier models to the office within seventy-two hours from a
-- src:283 | 11 determination that a critical safety incident has occurred or within
```

F24:

```
-- src:385 | 56 § 1426. Exceptions. Nothing in this article shall apply to:
-- src:386 | S. 8828 8
-- src:387 | 1 1. accredited colleges and universities in New York state, to the
-- src:388 | 2 extent such colleges and universities are engaging in academic research
-- src:389 | 3 regarding artificial intelligence models; or
```

F25:

```
-- src:164 | 6 14. "Person" means an individual, proprietorship, firm, partnership,
-- src:165 | 7 joint venture, syndicate, business trust, company, corporation, limited
-- src:166 | 8 liability company, association, committee, or any other nongovernmental
-- src:167 | 9 organization or group of persons acting in concert.
```

F26:

```
-- src:318 | 46 7. (a) Beginning January first, two thousand twenty-eight, and annual-
-- src:319 | 47 ly thereafter, the office shall produce a report, that includes the
-- src:320 | 48 following:
-- src:333 | 4 (c) The office shall transmit a report pursuant to this subdivision to
-- src:334 | 5 the governor, the temporary president and minority leader of the senate,
-- src:335 | 6 the speaker and minority leader of the assembly, the chair and ranking
-- src:336 | 7 member of the senate committee on internet and technology, and the chair
-- src:337 | 8 and ranking member of the assembly committee on science and technology.
```

### F18: the two readings in full

**Reading A: § 1427(1) reaches a missed 24-hour disclosure.**
The penalty is for failing "to report an incident as required by section fourteen hundred twenty-two", and it names the section, not subdivision 3(a).
It says "report an incident", not "submit a report to the office".
The article's own name for what subdivision three requires is reporting: § 1422(8)(a)(i) speaks of "standards or requirements for critical safety incident reporting that are substantially equivalent to, or stricter than, those required by subdivision three of this section", and subdivision three includes the 24-hour disclosure.
§ 1422 is headed "Reporting", and paragraph (a) begins "Subject to paragraph (b) of this subdivision".
The 2025 text said "disclose" for what is now the 72-hour "report" (chapter 699, § 1421(4): "shall disclose each safety incident ... within seventy-two hours"), so the drafters have used the two words for one act.
On the other reading the more urgent of the two duties has no penalty.
On this reading the most is $1,000,000 for a first violation and $3,000,000 for each subsequent one.

**Reading B: it does not.**
Subdivision three uses two verbs for two addressees: "shall report ... to the office" in (a), and "shall disclose that incident ... to an authority" in (b).
The change from "disclose" in 2025 to "report" in (a), with "disclose" kept for (b), may be deliberate.
§ 1422(4) uses "reports submitted by frontier developers" for what goes to the office.
Paragraph (c) speaks of "filing the initial report required by this subdivision", in the singular; it does not say that the filing is the one with the office, and the subdivision requires both.
"report" is the word § 1427(1) uses, and a provision that penalizes is often read narrowly (general knowledge, not in the deposited text).
On this reading a missed 24-hour disclosure has no civil penalty under § 1427, although missing the 72-hour report on the same incident does.

**Taken: neither.**
The answer is "a civil penalty only if section 1427 reaches a failure to disclose within 24 hours", with the amounts.
Reading A is at least as good as Reading B, and Reading B favours the developer.
The answer is unchanged from version 0.1.0.
Both independent testers, before they saw the encoding, answered that the words reach the disclosure; the second marked the point open, and the first judged it open on rereading.

### Open disagreement on F18

The independent tester read § 1427(1)'s "fails to report an incident as required by section fourteen hundred twenty-two" as reaching a missed 24-hour disclosure under § 1422(3)(b), and wrote two assertions (`tests-independent.l4` lines 314-315) expecting the plain civil-penalty answer ($1,000,000 first, $3,000,000 subsequent).
The encoding answers "a civil penalty only if section 1427 reaches a failure to disclose within 24 hours" with the same amounts, so both assertions fail.
The tester, on its own reading of the source after the run, judged the text open and leaning toward the encoding: (3)(a) says "shall report ... to the office", (3)(b) says "shall disclose ... to an authority", and (3)(c) ties "the initial report required by this subdivision" to the office filing.
That last point says more than (3)(c) does, which speaks of "filing the initial report" and not of the office.
Neither side's expected values were changed; `encoding.json` declares the two failures (`expected_red`), and `check.sh` is red if the count changes.
The lines, quoted mechanically:

```
-- src:398 | 12 or transmit a compliant document required to be published or transmitted
-- src:399 | 13 under this article, makes a statement in violation of subdivision four
-- src:400 | 14 of section fourteen hundred twenty-one of this article, fails to report
-- src:401 | 15 an incident as required by section fourteen hundred twenty-two of this
-- src:402 | 16 article, or fails to comply with its own frontier AI framework.
-- src:280 | 8 3. (a) Subject to paragraph (b) of this subdivision, a frontier devel-
-- src:281 | 9 oper shall report any critical safety incident pertaining to one or more
-- src:282 | 10 of its frontier models to the office within seventy-two hours from a
-- src:283 | 11 determination that a critical safety incident has occurred or within
-- src:289 | 17 developer shall disclose that incident within twenty-four hours to an
-- src:290 | 18 authority, including any law enforcement agency or public safety agency
-- src:293 | 21 (c) A frontier developer that discovers information about a critical
-- src:294 | 22 safety incident after filing the initial report required by this subdi-
-- src:295 | 23 vision may file an amended report.
```

## What the Act does not contain

Read in the whole of `ny-s8828-2026-ch-96.txt`:

- no provision treating compliance with California's SB 53, or any other state's law, as compliance;
- no federal-preemption or federal-contract carve-out;
- no whistleblower or employee-protection provision (SB 53 has one; `grep -iE 'whistle|employee'` finds nothing in chapter 96);
- no definition of "determination", "discovers" or "reasonable belief", and no time zone or rule for counting hours;
- no form or content of the 72-hour report beyond the office's mechanism (§ 1422(1)), and no form for the 24-hour disclosure;
- no injunctive or declaratory relief (chapter 699 had it; chapter 96's § 1427 does not);
- no private right of action (§ 1427(2) says so expressly).

## Found in the article

Places where the text, taken at its word, disagrees with itself, points nowhere, or leaves out something its own rule needs.
They are leads for somebody who knows New York law, not verdicts: nobody who does has looked at them.

1. **Does an exemption cite the wrong section?** § 1422(6) exempts "a report of assessments of catastrophic risk from internal use pursuant to section fourteen hundred twenty-one of this article". § 1421 requires no report of them; § 1422(2) does. It may be a slip, or it may mean the assessments that § 1421(1)(j) has the framework provide for (F21).
2. **Nothing exempts a disclosure statement.** It lists beneficial owners (§ 1428(3)(c)), and § 1428(6) keeps only the contact information of (3)(d) out of the published list. § 1422(6) does not mention it.
3. **"Except as otherwise provided in this section" leads nowhere.** § 1428(1) opens with those words, and nothing else in § 1428 lets a large frontier developer go on without a statement.
4. **An owner and a registration that the article does not have.** § 1428(3)(c) speaks of "a five percent or greater interest in such owner or its predecessors", of "such owner or the ultimate parent", and of a list "at the time of registration". The article has no owner in that sense and no registration (F43).
5. **Ownership lists that overlap and leave a gap.** A private company with a publicly traded parent is within both sentences of § 1428(3)(c); a developer that is neither private, closely held nor publicly traded, and has no such parent, is within neither (F42).
6. **"in part" against "in whole or in part".** § 1428(1) bans developing, deploying or operating "in whole or in part in New York state" without a statement; § 1428(5) penalizes whoever does it "in part in New York state". Read strictly, a developer that does it wholly in New York is within the ban and not within the penalty for a missing statement; the other answer is that what is done wholly in the state is also done in part there.
7. **"large frontier model".** § 1428(5) uses it; § 1420 defines "frontier model" and "large frontier developer", and not this (F20).
8. **A filing that depends on a form.** § 1428(2) has the statement filed "in the form and the manner prescribed by the office". The ban in § 1428(1) has no exception for the time before the office prescribes them. By 2027-01-02 the office was registering developers, so the gap may never have mattered.
9. **A ban that waits for no renewal.** § 1428(2) makes renewal due "whenever" the model is transferred or the information materially changes, and gives no days for it (F44).
10. **Periods with no start.** "every three months" (§ 1422(2)(a)), "at least once per year" (§ 1421(2)(a)) and "for five years" (§ 1421(5)(b)) each say how long and not from when (F31, F39, F41). § 1421(1) gives no time to put the first framework in place, so a developer that becomes large because of last year's revenue owes one on 1 January.
11. **A share of an unstated whole.** § 1428(4) assesses developers "in pro rata shares" and does not say pro rata of what.
12. **A duty set off by a test the developer writes.** A transparency report is due for "a substantially modified version" of a model (§ 1421(3)(a)), and § 1421(1)(f) leaves it to the developer's framework how it "determines when its frontier models are substantially modified enough to require disclosures".
13. **Duties with no stated consequence for most of those they bind.** Every frontier developer must report incidents, publish transparency reports and make no false statement about catastrophic risk; § 1427(1) penalizes only "a large frontier developer", and § 1427(2) rules out a private action.
14. **"a violation of this article" that no penalty names.** § 1422(9)(b)(ii) uses the phrase; § 1427(1) penalizes listed failures and not violations of the article in general (F27).
15. **A report or a summary.** § 1422(5)(a) lets the office pass on "reports ... or summaries", and then exempts from disclosure "Any report transmitted from the office to another governmental entity", with no mention of summaries, although § 1422(2)(b) speaks of "reports related to internal use" and § 1422(6) of "a report of assessments" (F21).

The words of 1, 3, 4, 6, 8, 11 and 15, quoted mechanically:

```
-- src:305 | 33 or other entities and the availability of information. The office shall
-- src:306 | 34 consider transmitting such reports or summaries to the office of the
-- src:307 | 35 attorney general, as appropriate. Any report transmitted from the office
-- src:308 | 36 to another governmental entity shall be exempt from disclosure under
-- src:309 | 37 article six of the public officers law.
-- src:310 | 38 (b) The office may consider, at its discretion, any risks related to
-- src:311 | 39 trade secrets, public safety, cybersecurity of a frontier developer, or
-- src:312 | 40 national security when transmitting reports.
-- src:313 | 41 6. A report of a critical safety incident submitted to the office
-- src:314 | 42 pursuant to this section and a report of assessments of catastrophic
-- src:315 | 43 risk from internal use pursuant to section fourteen hundred twenty-one
-- src:316 | 44 of this article, are exempt from disclosure under article six of the
-- src:317 | 45 public officers law.
-- src:410 | 24 § 1428. Large frontier developer disclosure. 1. Except as otherwise
-- src:411 | 25 provided in this section, no large frontier developer may develop,
-- src:412 | 26 deploy, or operate a frontier model, in whole or in part in New York
-- src:413 | 27 state, without having a current disclosure statement filed with the
-- src:414 | 28 office and paying the required share.
-- src:415 | 29 2. The disclosure statement shall be filed in the form and the manner
-- src:416 | 30 prescribed by the office and shall contain all the information required
-- src:417 | 31 by the office. It shall be renewed every two years, whenever ownership
-- src:418 | 32 of the frontier model is transferred or whenever there is a material
-- src:426 | 40 (c) in the event such large frontier developer or the ultimate parent
-- src:427 | 41 of such large frontier developer is a privately or closely held company,
-- src:428 | 42 a list of all persons or entities that beneficially own a five percent
-- src:429 | 43 or greater interest in such large frontier developer at the time of the
-- src:430 | 44 filing of the disclosure statement and a list of persons who formerly
-- src:431 | 45 beneficially owned a five percent or greater interest in such owner or
-- src:432 | 46 its predecessors in the preceding five years. In the event such owner or
-- src:433 | 47 the ultimate parent is a publicly traded company, such owner shall file
-- src:434 | 48 a list of all persons or entities that beneficially own a fifty percent
-- src:435 | 49 or greater interest in the large frontier developer at the time of
-- src:436 | 50 registration; and
-- src:441 | 55 4. Large frontier developers shall be assessed in pro rata shares by
-- src:442 | 56 the department to defray the operating expenses, including all direct
-- src:444 | 1 and indirect costs, of administering the obligations imposed by this
-- src:445 | 2 article.
-- src:446 | 3 5. If any person develops, deploys, or operates a large frontier model
-- src:447 | 4 in part in New York state without a current disclosure filed with the
```

## Answers mended in version 0.3.0

These answers, given by version 0.1.0, looked wrong against the article, and version 0.3.0 changes them.
Each choice below is decided by Claude 2027-01-02, pending Meng's review.
Under each one is the list of earlier test lines that had to change, with the reason; no other earlier line changed.

1. **The 24-hour answer asks for the 72-hour report only for the developer's own models.**
   `must I disclose this incident within 24 hours` used to end "and report it to the office within 72 hours as well" for every frontier developer.
   The two paragraphs of § 1422(3) are not about the same incidents.
   Paragraph (a), the report to the office, is for an incident "pertaining to one or more of its frontier models".
   Paragraph (b), the disclosure, says "a critical safety incident" with no such words, and is read as written: a frontier developer that discovers the imminent risk owes the disclosure for an incident with anybody's frontier model (F16).
   So for a model that is not the developer's own, the answer now names the disclosure alone.
   For its own models the answer is unchanged.
   - `raise-tests.l4`, the assertion on `someone else's frontier model` under "Section 1422(3)(b): 24 hours": the expected answer lost "and report it to the office within 72 hours as well", because that is the answer mended.

2. **The 24-hour question asks for the day of the discovery.**
   It asked no date, so it said the disclosure was owed for a discovery in 2026 too.
   Chapter 96 §§ 3 and 5 put the article in force on "January 1, 2027", so a discovery of the imminent risk before that day starts no clock, as F14 reads the 72-hour one.
   The question now asks for the day, by the date in New York, and answers "no 24-hour clock, because I discovered the imminent risk before the article takes effect on 1 January 2027" for an earlier one.
   § 1422(3)(b) is set off when a developer "discovers that a critical safety incident poses an imminent risk", which is the discovery of the risk and not of the incident.
   So where the incident was discovered in 2026 and its imminent risk in 2027, the disclosure is owed within 24 hours of the second discovery.
   In that case the 72-hour clock started in 2026 and is not covered (F14), so the answer must not add the 72-hour report; the question therefore also asks whether the incident was known before 2027.
   - `raise-tests.l4`, the four assertions on `my duty to disclose under 1422(3)(b)` (one of them new in this version): two arguments added, 3 March 2027 and "not known before 2027", because the rule takes two more inputs. No expected answer changed.
   - `tests-independent.l4` line 108 (the shared call of the 24-hour question): the same two arguments added. No expected answer changed.
   - `tests-independent-whole.l4` line 83 (the same): the same two arguments added. No expected answer changed.

3. **1 January 2027 is the day in New York.**
   The 72-hour question compared the local date the developer gave with 1 January 2027, so a determination at 22:30 on 31 December 2026 in California was answered "not covered", although it was 01:30 on 1 January in New York.
   It now compares the moment itself with midnight in New York at the start of that day.
   This is a reading the article does not state: chapter 96 § 3 says "January 1, 2027" and names no place and no clock (F48).
   New York is on standard time, UTC-5, on 31 December and 1 January; its daylight time runs from March to November, so no daylight-saving change touches this midnight.
   The questions that ask for a date alone now ask for the date in New York, where 1 January 2027 decides the answer.
   - No earlier test line changed: every earlier test near that midnight gives New York's own offset.

4. **For a model still in training the answer is "it depends".**
   With 9 x 10^25 operations used and 2 x 10^26 intended, a loss of control that kills somebody was answered "no duty, because the model is not one of my frontier models".
   The article supports two readings, and neither is chosen (F3).
   *First reading: it is not a frontier model yet.* § 1420(9)(a) defines one as a foundation model "that was trained using a quantity of computing power greater than" 10^26 operations, in the past tense.
   *Second reading: it is one already.* § 1420(8) defines a frontier developer as a person "who has trained, or initiated the training of, a frontier model, with respect to which the person has used, or intends to use, at least as much computing power"; a person can have "initiated the training of, a frontier model" before the computing power is used only if the model counts from then on.
   `is this a critical safety incident`, `which kinds of critical safety incident is this`, the 72-hour question and the 24-hour question now answer that it depends, with both readings written out and what each leads to.
   They do so only where it matters: a foundation model, still in training, not past 10^26 operations and meant to pass it, in an event that fits one of the four kinds.
   Everywhere else the answers are as before.
   The four questions take one more input, whether the model is still in training and meant to pass 10^26 operations, because the largest training run they already ask for may be another model's.
   The first two also changed what they return: `is this a critical safety incident` gives one of three answers and no longer yes or no, and `which kinds of critical safety incident is this` gives the list inside an answer.
   `must I publish a transparency report before this deployment` has the same doubt for a model deployed while still in training; its answer is unchanged, and its description says so.
   - `tests-independent.l4` lines 82, 91 and 106 (the shared calls of the 72-hour and 24-hour questions): one argument added, "not in training", because the questions take one more input. No expected answer changed.
   - `tests-independent.l4` lines 68 and 69 (the shared call of `is this a critical safety incident`): the same argument added, and the answer compared with "yes, it is a critical safety incident", because the question no longer returns yes or no. The expected TRUE and FALSE of the 18 assertions that use it did not change.
   - `tests-independent.l4` line 179: the same argument added, and the expected FALSE written "no, it is not a critical safety incident", for the same reason.
   - `tests-independent.l4` line 181: the same argument added, and the expected list, unchanged, put inside the new answer.
   - `tests-independent-whole.l4` lines 78 and 83 (the shared calls of the 72-hour and 24-hour questions): the same argument added. No expected answer changed.
   - `raise-tests.l4`, the five calls of the 24-hour question that answer 2 above added: the same argument added. No expected answer changed.

## Wording mended in version 0.3.1

Seven faults that a fresh reader found in the words of the questions, each checked against the article.
No case gets another answer.
Each choice is decided by Claude 2027-01-02, pending Meng's review.

1. **Deception against the model's developer.**
   The four questions about an incident asked whether the model deceived "you, its developer", so a developer asking about somebody else's model would answer no and be told that there was no critical safety incident.
   § 1420(4)(d) says "deceptive techniques against the frontier developer to subvert the controls or monitoring of its frontier developer", whoever that is.
   The questions now say "its developer (you or another)".
2. **"It depends" only where it does.** The four questions said that the answer for a model still in training is that it depends; they now say so only where the answer turns on that.
3. **Time and duty.** `did I report to the office within 72 hours` and `did I disclose within 24 hours` now say that they only measure time.
4. **Offsets from UTC** were asked for "in whole hours"; they can be 5.5, and always could be given so.
5. **A discovery in 2026** is now said to start no clock on this encoding's reading (F14), not as the article's own words.
6. **Both duties.** That the 24-hour disclosure does not take the place of the 72-hour report is now said to be a reading (F4), because § 1422(3)(a) begins "Subject to paragraph (b) of this subdivision".
7. **The second reading for the developer's own model in training.**
   The 24-hour answer "it depends" left out the 72-hour report, which the answer for a finished model of the developer's own includes.
   Its second reading now adds the report "if the model is one of my own and my 72-hour clock did not start before 1 January 2027".
   It is the same answer for the same cases, in longer words; a program that compares the text of the answer has to be changed.
   - `raise-tests.l4`, the 2 assertions that expect this answer: the longer words. No other earlier test line changed.

## Wording mended in version 0.3.2

For an incident with another developer's model the 72-hour question answers that no report to the office is owed, and the 24-hour question, for a model already trained, names the disclosure and no report.
Both rest on reading "its frontier models" (§ 1422(3)(a)) as the frontier models the developer has trained or begun to train, and the article does not define those words.
The descriptions of the two questions now say so and give the wider reading (F49).
So do the description of the penalty question, for a failure to report within 72 hours, and the inputs that ask about "your frontier models" in the questions on false statements (§ 1421(4)(a)(i)) and on internal-use summaries (§ 1422(2)(a)).
No answer changed, in value or in words, and no test line changed.
Decided by Claude 2027-01-02, pending Meng's review.

## Coverage table

| Provision | Disposition |
| --- | --- |
| ch. 96 § 1 (findings) | inert: findings and intent |
| § 1420(1) affiliate | encoded (revenue "together with its affiliates" is one input) |
| § 1420(2) AI model | encoded (a fact) |
| § 1420(3) catastrophic risk | encoded |
| § 1420(4) critical safety incident | encoded, all four kinds |
| § 1420(5)(a) deploy: making available to a third party | encoded, as it decides when a transparency report is due (F35); not an element of incident reporting (F7) |
| § 1420(5)(b) not for the primary purpose of developing or evaluating | encoded |
| § 1420(6) foundation model | encoded |
| § 1420(7) frontier AI framework | encoded as the thing § 1421(1) asks for; its words are in the question |
| § 1420(8) frontier developer | encoded |
| § 1420(9) frontier model | encoded |
| § 1420(10) large frontier developer | encoded |
| § 1420(11), (13) model weight, property | inert: glosses |
| § 1420(12), (14)-(16) department, person, superintendent, office | inert: names |
| § 1421(1) framework: write, implement, comply with, publish, apply to its models | encoded, one fact each; large frontier developers only |
| § 1421(1)(a) to (j) the ten things it describes in detail | encoded, one fact each |
| § 1421(2)(a) review at least once per year | encoded (F31); "as appropriate" is the developer's judgment and is in the words of the answer |
| § 1421(2)(b) publish a material modification and its justification within 30 days | encoded (F32); whether it is material is an input |
| § 1421(3)(a) transparency report, (i) to (vii), before or at deployment | encoded, one fact each (F33) |
| § 1421(3)(b) summaries by a large frontier developer, (i) to (iv) | encoded, one fact each |
| § 1421(3)(c) as part of a larger document | encoded in the words of the question: the report may be a system card or model card (F34) |
| § 1421(4)(a)(i), (ii) false or misleading statements | encoded; whether a statement is materially false or misleading is an input (F37) |
| § 1421(4)(b) good faith and reasonable | encoded, both needed, each an input |
| § 1421(5)(a) redactions, five purposes | encoded; whether a redaction is necessary is an input |
| § 1421(5)(b) describe the redaction; keep the information for five years | encoded (F39) |
| § 1422(1) mechanism contents | encoded (F11) |
| § 1422(2)(a) internal-use summaries every three months, or on an agreed schedule | encoded (F40, F41); the agreed schedule's next date is an input |
| § 1422(2)(a) the office's confidential mechanism | inert: addresses the office; quoted in `raise-disclosure.l4` |
| § 1422(2)(b) the office limits access to reports on internal use | inert: addresses the office and turns on no fact the developer has; quoted in `raise-disclosure.l4` |
| § 1422(3)(a) 72-hour report | encoded |
| § 1422(3)(b) 24-hour disclosure | encoded |
| § 1422(3)(c) amended report | encoded |
| § 1422(4) office reviews reports | encoded for what it means to the developer: `what can the office do with what I sent it`. Its review of reports by members of the public is inert: no act of the developer |
| § 1422(5)(a) office may transmit, and shall consider the Attorney General | encoded, in the same question; the factors it may weigh are inert, because they are left to its discretion |
| § 1422(5)(a) FOIL exemption on transmission | encoded for internal-use summaries, in `is what I sent the office exempt from FOIL` (F21); for incident reports it adds nothing to (6) |
| § 1422(5)(b) office may consider trade secrets and other risks | inert: discretion of the office |
| § 1422(6) FOIL exemption | encoded: incident reports; internal-use summaries only on a reading that reaches them (F21) |
| § 1422(7)(a), (b) annual report from 2028-01-01 | encoded for what of the developer's goes into it, in the same question; (a)(iii) and (iv) are inert: recommendations and developments are the office's own |
| § 1422(7)(c) who receives the annual report | inert: addresses the office (F26) |
| § 1422(8)-(10) federal route | encoded as one input (F13) |
| § 1423 loss of equity | encoded (left out of the dollar figure) |
| § 1424 cumulative duties | inert: no other law is encoded |
| § 1425 scope | encoded (input) |
| § 1426 exceptions | encoded (inputs) |
| § 1427(1) every failure it lists | encoded (table "Which failures § 1427(1) reaches"; F18, F27 to F30, F46) |
| § 1427(2) no private action | encoded in the words of the question |
| § 1427(3) other causes | inert: it keeps a defence open and decides nothing |
| § 1428(1) no developing, deploying or operating without a current statement and the share paid | encoded (F44, F45) |
| § 1428(1) "Except as otherwise provided in this section" | inert: nothing in the section provides otherwise (finding 3) |
| § 1428(2) form, manner and information the office requires | encoded as one thing the statement gives; the office's requirements are not deposited |
| § 1428(2) renewal: two years, transfer, material change | encoded, the earliest of the three |
| § 1428(3)(a), (b), (d) identity, addresses, contacts | encoded |
| § 1428(3)(c) ownership lists: 5% now, 5% in the preceding five years, 50% | encoded (F42, F43) |
| § 1428(3)(d) the contact receives inquiries | inert: says what the contact is for |
| § 1428(4) pro rata share | encoded: the amount the department assessed, and no answer before that |
| § 1428(6) published list, without contacts | encoded, in `what can the office do with what I sent it` |
| § 1428(5) office penalty | encoded (amount only, F20) |
| § 1429 rulemaking | inert: a power of the office; no rule made under it is deposited |
| ch. 96 § 3 effective date of ch. 699 | encoded (2027-01-01) |
| ch. 96 § 4 severability | inert |
| ch. 96 § 5 effect | encoded (2027-01-01) |
| ch. 699 (2025 text) | deposited, compared, not encoded (repealed and replaced) |
| General Construction Law | not deposited: host blocked (F9) |

## How the expected moments were worked out

UTC offsets: New York is UTC-5 (EST) and UTC-4 (EDT).
In 2027 daylight time starts on Sunday 14 March and ends on Sunday 7 November (1 March 2027 is a Monday, so the second Sunday is the 14th; 1 November 2027 is a Monday, so the first Sunday is the 7th; checked against Python's `zoneinfo` America/New_York).

- 2027-03-01 10:00 EST + 72 h = 2027-03-04 10:00 EST. 09:59 and 10:00 are in time; 10:01 is not.
- 2027-02-10 23:30 EST + 72 h = 2027-02-13 23:30 EST (across three midnights). 23:31 and 2027-02-14 00:00 are late.
- 2027-03-13 12:00 EST = 17:00 UTC; + 72 h = 2027-03-16 17:00 UTC = 13:00 EDT. 12:59 EDT and 13:00 EDT are in time; 13:01 EDT is late. The duty answer writes the last moment in the start's offset: 2027-03-16 12:00 EST.
- 2027-11-05 12:00 EDT = 16:00 UTC; + 72 h = 2027-11-08 16:00 UTC = 11:00 EST. 11:00 EST is in time; 11:01 EST and 12:00 EST are late.
- Two triggers: belief 2027-05-08 15:00 EDT, determination 2027-05-10 09:00 EDT; the earlier governs, so the last moment is 2027-05-11 15:00 EDT; 15:01 is late.
- 24 hours: 2027-06-01 08:00 EDT to 2027-06-02 08:00 EDT inclusive; 08:01 late. Across spring forward: 2027-03-13 22:00 EST = 2027-03-14 03:00 UTC; + 24 h = 2027-03-15 03:00 UTC = 2027-03-14 23:00 EDT; 23:01 EDT late.
- Effective date: a start at 2026-12-31 23:59 EST is not covered; a start at 2027-01-01 00:00 EST gives 2027-01-04 00:00 EST.
- The same midnight elsewhere: 2027-01-01 00:00 at UTC-5 is 05:00 UTC, which is 2026-12-31 21:00 at UTC-8 and 2027-01-01 05:00 in London. So 20:59 at UTC-8 and 04:59 UTC are not covered, and 22:30 at UTC-8 gives 2027-01-03 22:30 at UTC-8.

Dates in days, months and years (calendar counts, version 0.2.0):

- 30 days: modified 2027-03-01, last day 2027-03-31 (1 March plus 30); 2027-04-01 is late. Modified 2027-01-31, last day 2027-03-02 (28 days of February, then 2).
- One year: reviewed 2027-02-10, next by 2028-02-10. Reviewed 2028-02-29, next by 2029-02-28, because 2029 has no 29 February.
- Three months: last summary 2027-01-15, next by 2027-04-15. Last summary 2027-11-30, next by 2028-02-29, the last day of February in a leap year.
- A summary sent on 2026-11-01 or 2026-12-31 was not sent under the article, so it gives no date; one sent on 2027-01-01 gives 2027-04-01.
- Five years: published 2027-03-01, keep until 2032-03-01.
- Two years: filed 2027-01-04, current up to and on 2029-01-04, not on 2029-01-05. Transferred 2027-05-01: current on that day, not on 2027-05-02.

## Independent test pass

Two passes were made, each by a separate model agent that wrote its answers from the article before it opened the encoding.

### Version 0.1.0: `tests-independent.l4`

It covers incident reporting and the two failures the penalty question then knew.

- **Who and how.** A separate model agent wrote `tests-independent-answers-first.md` from the deposited source text before opening the encoding; it then read the modules only for the exported questions, parameters and result types (in the order its file records), wrote and ran `tests-independent.l4`, and only then read this file and `raise-tests.l4`. It states that nothing in its answers-first file was changed after the encoding was opened.
- **Result.** 104 assertions: 102 satisfied, 2 failed as a declared expected red (lines 314-315, F18; see "Open disagreement on F18"), 0 refused; the main columns are the same. Everything else agrees, including the daylight-saving crossings and the 2027-01-01 cutoff.
- **Negative controls** (the tester's, in a scratch copy of the encoding, counting the 2 standing failures): ignoring the UTC offset (a wall-clock reading) gave 20 failed; making the 72-hour test exclusive gave 20 failed; making the 10^26 test `AT LEAST` gave 16 failed.
- **Forks it raised** are F22 to F26 in the fork register.
- **What it does not show.** The tester is a separate model agent, not a lawyer; its agreement with the encoding shows consistency, not faithfulness to New York law.
- The unused input on `what must my report give` is kept: the independent tests call that question with `TRUE` and `FALSE` (lines 287 and 289). Their file was edited only where version 0.3.0 changed a question's inputs or answers; each line is listed in "Answers mended in version 0.3.0".

### The whole article: `tests-independent-whole.l4`

114 assertions: 108 satisfied, 6 failed, 0 refused.
The answers are in `tests-independent-whole-answers-first.md`, and the label before each assertion is the scenario there.
Where that file says a point is open, the assertion is the answer it leans to, so a failure can mean only that the encoding says the point is open.
`encoding.json` declares the six, and `check.sh` is red if the count changes.

| Scenario (line) | The tester expected | The encoding answers | What it is |
| --- | --- | --- | --- |
| F4 (240) | the first summary is due by 1 April 2027, three months after the article takes effect; marked open | no date, because the article gives none | a real ambiguity (F41); giving no date favours the developer |
| H9 (290) | § 1427 reaches a missed 24-hour disclosure; marked open | only if § 1427 reaches it | a real ambiguity (F18) |
| H15 (300) | § 1427 does not reach a missed yearly review, where the framework itself promised none | only if the framework promised the review | no disagreement: the tester's own note says the failure is reached if the framework promises the review, and the question does not ask |
| H16 (302) | § 1427 does not reach a failure to keep unredacted information, because retention is not listed | only if keeping it is part of publishing a compliant document | possibly a doubt the encoding overstates: no word of § 1427(1) names retention (F29). The expected answer favours the developer |
| H17 (304) | § 1427 does not reach a breach of the federal standard that is not a failure to report; marked open | only if it is a failure to report; certain where no report was made | a real ambiguity (F27); the expected answer favours the developer |
| I29 (357) | § 1427 also reaches a missing disclosure statement; marked open | only if the statement is a document to be transmitted | a real ambiguity (F28) |

One assertion, E8 (line 231), names an earlier wording of the answer for a document outside § 1421.
The answer now says that § 1421(5) does not apply, and the earlier wording is kept in `raise-publication.l4` as a second name for it, so the assertion is satisfied by the new answer.
The tester is the same maker's model as the encoder: agreement shows consistency, not faithfulness to New York law.

## Not exposed by the questions

These are decided, or deliberately left open, inside the encoding, but no exported question lets a user see or vary them:

- the revenue period ("the preceding calendar year", F15) and how affiliates' revenues are added up: one number goes in;
- who receives the 24-hour disclosure (F17): the answer names a class, not an agency;
- that there is no minimum penalty and no private right of action (§ 1427(1), (2)): stated in `@desc` and here, not computed;
- designation of a federal standard, the developer's declaration, and revocation by either side (F13): one boolean;
- what the penalty question takes for granted: it asks for neither the day, nor the New York connection, nor the § 1426 exceptions, so its answer is for a developer and a day the article reaches;
- what four of the new questions take for granted, each in its own words: that the developer is large (`what does my frontier AI framework lack`, `did I publish my modified framework in time`), that the report is required (`what does my transparency report lack`), and that a statement is on file (`by when must I renew my disclosure statement`);
- inputs that cannot be right are accepted: a modified framework published before it was modified counts as in time, a negative number of days gives a negative penalty, and a transfer dated before the filing moves the renewal before the filing;
- two failures the penalty question does not offer: a redaction that is not described (§ 1421(5)(b)), which goes to whether the document was compliant, and false information in a disclosure statement, which § 1428(5) names;
- that a question which is not about one model asks only for the largest training run and the revenue, and trusts that the developer counted the right models;
- the office's annual report beyond what of the developer's goes into it (§ 1422(7), F26);
- midnight in New York at the start of 2027-01-01, which is a constant (F48); a question that asks for a date alone trusts that the date given is the date in New York.

## What `check.sh` prints

```
  381 quote lines
  l4 1.7.124 (main, 78e7e3b, 2026-12-27)
                                                errors warnings satisfied  failed refused
  raise-definitions.l4                               0        0         0       0       0
  raise-disclosure.l4                                0        0         0       0       0
  raise-domain.l4                                    0        0         0       0       0
  raise-penalty.l4                                   0        0         0       0       0
  raise-publication.l4                               0        0         0       0       0
  raise-reporting.l4                                 0        0         0       0       0
  raise-seat.l4                                      0        0         0       0       0
  raise-tests.l4                                     0        0       262       0       0
  tests-independent-whole.l4                         0        0       108       6       0
  tests-independent.l4                               0        0       102       2       0
  TOTAL                                              0        0       472       8       0
  note  0 duty rules, 0 with no input and no test, 0 of those with a companion beside them that no duty calls
PASSED
```

Exit status 0: the two failures in `tests-independent.l4` and the six in `tests-independent-whole.l4` are the expected red that `encoding.json` declares.

`python3 -I srcrefs.py check --strict ../../registers/source-bundle/ny-s8828-2026-ch-96.txt raise-*.l4`: 381 `src:` lines, 32 runs, 103 locators, 0 problems.

Negative controls for version 0.2.0: twelve single changes, each in a scratch copy, and the number of assertions in `raise-tests.l4` that then fail.

| Change | Failed |
| --- | --- |
| 30 days made 31 | 3 |
| good faith *or* reasonable instead of both | 2 |
| the development-or-evaluation exclusion dropped from "deploy" | 1 |
| the large developer's summaries asked of every frontier developer | 3 |
| § 1421(4)(a)(ii) applied to every frontier developer | 1 |
| three months made four | 3 |
| two years made three | 3 |
| *more than* five percent instead of five percent or greater | 1 |
| duties of a large developer put on every frontier developer | 6 |
| 1 January 2027 itself treated as before the article takes effect | 2 |
| a summary sent before the article counted from | 2 |
| an assessed share ignored when the developer is no longer large | 1 |

Negative controls for version 0.3.0, counted in the same way; the number in front is the answer mended.

| Change | Failed |
| --- | --- |
| (1) the 72-hour report added for anybody's model | 1 |
| (2) the 72-hour report added where the incident was known before 2027 | 1 |
| (2) a discovery on 1 January 2027 itself left out | 1 |
| (3) midnight taken by UTC instead of New York | 4 |
| (4) a model past 10^26 operations still called open | 3 |
| (4) a finished model below 10^26 called open | 2 |
| (4) the first reading taken for the 72-hour report | 5 |

For version 0.1.0, changing one expected report moment from 10:00 to 10:01 (turning the 72:00 case into a 72:01 case) gave exactly one failed assertion.
`raise-tests.l4` and the encoding were written by the same model: agreement shows consistency, not faithfulness.

## Links to other encodings (not code)

- `us/ca/business-and-professions-code-division-8-chapter-25-1-transparency-in-frontier-ai` (California SB 53): the same definitions nearly word for word; 15 days instead of 72 hours; Office of Emergency Services instead of the DFS office; $1,000,000 per violation instead of $1,000,000 / $3,000,000; a preemption and federal-contract carve-out New York lacks.
- `eu/ai-act-2024` (Article 73) and `eu/gpai-code-of-practice-2025` (Commitment 9): comparable duties, not imported.

## Open questions for a domain expert

1. F8: does the earlier of the two starting events govern, as encoded?
2. F18: does § 1427 reach a missed 24-hour disclosure?
3. F14: was the 2025 article in force between its original 90th day and chapter 96's signing, and does the 72-hour duty attach on 2027-01-01 to incidents determined earlier?
4. F9: does any New York computation-of-time rule reach an hours clock?
5. F20 and F21: are "large frontier model" (§ 1428(5)) and the § 1421 cross-reference in § 1422(6) drafting slips?
6. F27 to F29: which breaches of the article, other than the failures § 1427(1) names, can the Attorney General recover a penalty for?
7. F34: does publishing the information in a system card after the deployment count as compliance?
8. F38: must the framework cover models with no New York connection?
9. F44 and F45: may a developer go on between a material change and the renewal, and before the department has assessed its share?
10. F3: is a model in training a frontier model once more than 10^26 operations are intended?
11. F42 and F43: what does § 1428(3)(c) ask of a private company whose parent is publicly traded?
12. F49: which models are "its frontier models" in § 1422(3)(a)?

## Before relying on it

Do not.
Check the text against the official Laws of New York and have a New York lawyer read the forks, F3, F18 and F27 first.
Have a person confirm the four answers mended in version 0.3.0.
Have a fresh reader go through the questions as reworded in versions 0.3.1 and 0.3.2, as the encoding guide asks before a question is published.
