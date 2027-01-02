# The Israeli Companies Law, 5759-1999 (חוק החברות, התשנ״ט–1999): the encoding `legalese-sonnet-5.5`

Status: draft.
No domain expert has read this encoding against the text. The text is the raw MediaWiki source of an unofficial Hebrew Wikisource consolidation, not the official text of Sefer HaChukim, and has not been checked against the official text. The tests' expected values were written by the encoders from the text, not by an independent author.

## Seat

A person who founds, directs or holds shares in a company under the Companies Law (a founder, a director or officer, a shareholder including a minority shareholder), asking what the Law lets them do, what it requires of them, what they may require of the company, and what can be done to them.

## What this folder is

It encodes the whole text of the Israeli Companies Law, 5759-1999 (חוק החברות, התשנ״ט–1999) that is deposited in `../../registers/source-bundle/`.
The text was too long for one agent, so it was cut into 6 pieces along its own divisions (Parts, chapters and Schedules), and each piece is a set of whole line ranges of the source file.
A keel agent (`ic-g0`) ran first and wrote the shared vocabulary, `ic-core*.l4`, and the provisions of the opening Part (the title block, the table of contents and the definitions).
Then 6 piece agents ran in parallel, each over its own lines, each with a read-only copy of the keel's modules.
Every file name starts with the agent's prefix, so the folder is flat and a module imports another by its name.
Each agent's brief is kept verbatim as `BRIEF-<agent>.md`; the paths in it are the run's own and do not exist here.

## The pieces

| agent | covers | source lines | modules | assertions | seat questions | coverage rows: encoded / fork / inert / repealed |
| --- | --- | --- | --- | --- | --- | --- |
| `ic-g0` (keel) | the title block and table of contents (lines 1-154, one `inert` row) and Part 1, interpretation (section 1, definitions) | 1-262 of companies-law-5759-1999.he.wiki.txt | 11 | 256 | 0 | 74 / 8 / 23 / 2 |
| `ic1` | Part 2 (formation of the company: incorporation, articles, the Registrar of Companies) and Part 3 chapters 1 to 3 (the organs of the company; the general meeting; the board of directors) | 263-947 of companies-law-5759-1999.he.wiki.txt | 24 | 1829 | 268 | 224 / 20 / 60 / 4 |
| `ic2` | Part 3 chapter 4 (the general manager), Part 4 (administration: registered office and digital address, registers of shareholders, reporting, internal auditor, external auditor, financial statements), Part 5 (the shareholder: shares, rights and duties, the derivative action) and Part 6 chapter 1 (appointment and term of directors) | 948-1684 of companies-law-5759-1999.he.wiki.txt | 37 | 2504 | 363 | 241 / 15 / 51 / 28 |
| `ic3` | Part 6 chapters 2 to 5 (other office-holders, duties of office-holders, rights of a director, compensation policy, transactions with interested parties) and Part 7 (the company's capital: securities, capital maintenance and distributions) | 1685-2080 of companies-law-5759-1999.he.wiki.txt | 32 | 1385 | 131 | 56 / 12 / 31 / 2 |
| `ic4` | Part 8 (acquisition of companies: merger, special tender offer, forced sale of shares), Part 8A (dissolution: by a court, voluntary, fast-track, miscellaneous) and the opening of Part 9 (changing types of corporation) | 2081-2515 of companies-law-5759-1999.he.wiki.txt | 17 | 1433 | 163 | 146 / 15 / 29 / 0 |
| `ic5` | Part 9 chapter 1A (the public-benefit company), the longest single chapter of the Law | 2516-2955 of companies-law-5759-1999.he.wiki.txt | 27 | 1550 | 211 | 150 / 26 / 24 / 1 |
| `ic6` | Part 9 chapters 2 to 6 (foreign company, compromise or arrangement, striking off a company, remedies, financial sanction and defaulting-company registration, public companies and debenture companies, regulations), Part 10 (cancellation, transitional provisions, application and commencement), the Schedules and the signature block | 2956-3556 of companies-law-5759-1999.he.wiki.txt | 33 | 1568 | 180 | 158 / 20 / 50 / 29 |
| **whole** | | | **181** | **10525** | **1316** | **1049 / 116 / 268 / 66** |

Each agent's files are `NOTES-<agent>.md` (fixed headings, the coverage table and the fork register among them) and `PROGRESS-<agent>.md`.
A coverage row names a provision, its source lines, a disposition (encoded, fork, inert, or repealed or blank in the text), and where in the modules it is encoded.
An inert row gives its reason; titles and headings are inert because they state no rule, and a heading has a row of its own, so the inert count is large where the text has many headings.

## Target

The encoding's target is the `main` compiler at build 124, `l4` 1.7.124 (main, 78e7e3b, 2026-12-27); the pieces were first written with `l4` 1.6.98 (main, 7689b0d, 2026-10-19).
Where a piece needed something the stable build does not accept, its `NOTES-<agent>.md` says so under `What the stable binary does not accept`.

## What was checked

The output of `./check.sh` in this folder, run on 2027-01-02 with `L4` set to main build 124, is in `encoding.json` under `checks`.
Its total: 195 modules (181 of the pieces and 14 of the procedure layer), 10,582 assertions satisfied, none failed or refused; exit status 0.
`srcrefs.py check --refs`, which verifies every quoted `-- src:N |` line and every `@ref` locator against the text in `../../registers/source-bundle/`, found no problem.
`srcrefs.py check --strict` also compares the width of each quoted run with its locators and reports findings: 135.
They have not been reviewed one by one.

## What is not claimed

- No domain expert has read any row against the official text, and the source is not an official text: it is the raw MediaWiki source of the Hebrew Wikisource page (see `encoding.json`, `edition`), an unofficial consolidation.
  Israel publishes no free official consolidated text; the official version is the original publication in Reshumot together with every amending Act, and nothing here was compared with it.
- The pieces are not wired to each other.
  They were written at the same time, so a provision in one piece that depends on a provision in another takes it as a plain input named for the fact, commented `-- out of range: ...`.
  Each `NOTES-<agent>.md` lists these under `Cross-references out of my ranges`, and what it needs from the keel under `Needs from the core`.
- There are several seat modules, one or two per piece, not one per seat as the Guide's section 3 describes; the questions in each call that piece's layer-1 rules only.
- Provisions are marked inert for four reasons: the Guide's machinery list, an amendment of another instrument, an amendment the source itself shows as not in force, and a pure citation or title.
  The last three are additions made for this run; they were assumed, not ruled.
- `check.sh` does not compare `#TRACE` outcomes; its own header says so.
  The folder was checked on the `main` build only; it was not run on an `unstable` build.
- 12 top-level names are defined in more than one module: 12 in test modules, as fixtures that share a name.
  `check.sh` checks each module on its own, so it does not see this.
  A module that imports two of them and uses the name gets `There are multiple definitions for the identifier` (measured on a two-module control with the stable `l4`); a module that only imports them does not.
  None is in a core module or a layer-1 module.
- Identifiers are in Hebrew, and the Hebrew of each `@export` and `@desc` is followed by ` / ` and a plain English gloss (assumed here, not ruled; the Penal Law 5737-1977 encoding in `il/penal-law-1977` does the same); `NOTES-*.md`, `PROGRESS-*.md` and comments are in English; quoted source lines are in the source's Hebrew, with its MediaWiki markup.
- The seat layer of `ic2` (`ic2-seat.l4` and `ic2-cases-seat.l4`) was written mostly by four forks of the `ic2` agent, against the brief's "no subagents"; `NOTES-ic2.md` says so under `Before this is worth relying on`, with the review that was done and its limit.
- The source file has two sections headed `351ו`, at lines 3135 and 3140, with the same words (the deposit's meta file records the duplicate as not investigated); `ic6` took them as one provision that the Wikisource page repeats and gave each copy its own coverage rows (fork F-ic6-9 in `NOTES-ic6.md`).
- Some agents kept files of their own outside their deposit (scripts, templates, probes or check outputs), and none of them is in this repository: `ic1` (ic1-work in the run's scratchpad); `ic2` (ic2-tools in the run's scratchpad); `ic3` (work/ beside its deposit; cases-run.out in the run's scratchpad; checksh3.out in the run's scratchpad); `ic4` (inputs/_work; fixsec.py in the run's scratchpad; seatq.txt in the run's scratchpad); `ic5` (inputs/work); `ic6` (inputs/work).
  The list comes from the agents' sandboxes and from the paths their tool calls name; a path is a mention, not proof that anything was read or written there.
  Where an agent's `NOTES-<agent>.md` or `PROGRESS-<agent>.md` mentions such a file, the path is the run's own and does not exist here.

## Procedure layer (DEONTIC), added beside the Boolean encoding

This section lists the modules that were added to lay the Act's procedures out as regulative rules (`DEONTIC`, with traces).
They are additive: no existing module was edited, and no existing assertion count moved.
Each unit is a module, a test module and a notes file (`notes/procedure-<unit>.md`) that says what it encodes, its timeline unit and counting rule, its forks and what it leaves out.
Every `#TRACE` in the test modules has a `-- EXPECT` line decided from the text before the trace was run, and each was checked against it on two builds: the unstable prerelease `unstable-20261125-a50cbd0` and the stable line, main build 112.
The exceptions are the traces added on 2027-01-02: the two of `ic-proc-own-shares`, which were run on main build 124 only, and the eleven of `ic-proc-merger`, which were run on main build 124 and on the unstable build `unstable-20261229-3e958e4`.
`check.sh` counts assertions and never reads a `#TRACE` outcome, so it cannot see the differences below; they were found by running each trace on both builds.
The two builds differ on traces in four known ways: a `MAY` that lapses, a `LEST` continuation's clock, two parties in breach at once, and the first event after a wait device lapses.
Where a unit's traces read differently on main, its test module ends with a `READS-DIFFERENTLY-ON-MAIN` block listing them, and the count is in the table.
Those differences are from main 112. From `l4-ide-build-121`, `main` gives the class in the `-- EXPECT` line for every trace.
Convention for every unit (assumed, not ruled): BREACH is kept only for a duty or a prohibition that the text lays on a named party; a power that lapses unused, a condition that is not met, a vote that fails and a route that has closed end FULFILLED, with the reason in a comment beside the branch and in the unit's notes under `### Closed routes (not breaches)`.
The counting fork F1 that three units borrow is in `NOTES-ic4.md`, scoped there to the Part 8 sections, and the notes of the derivative-claim and merger units cite it there.

| unit (module) | provisions | traces | read differently on main 112 |
| --- | --- | --- | --- |
| `ic-proc-register-access` | ss 124-129 | 26 | 0 |
| `ic-proc-derivative-claim` | ss 194-198 | 68 | 6 |
| `ic-proc-forced-sale` | ss 336-341 | 44 | 7 |
| `ic-proc-merger` | ss 316-327 | 53 (11 of them added on 2027-01-02 and not run on main 112) | 0 |
| `ic-proc-own-shares` | ss 301-311; s 312 not encoded (own-share purchase is a distribution by the s 1 definition, src:209) | 46 | 0 |
| `ic-proc-foreign-company` | ss 346-349א | 50 | 0 |
| `ic-proc-interested-transactions` | ss 269-272, 278, 280, 283 | 46 | 0 |

### Observations on the existing modules (nothing was changed)

- This encoding had no `DEONTIC` anywhere before this layer.
- `ic6-foreign-company.l4:74-81`, the Boolean for s 346(ג), tests changes in the documents, directors and the particulars of the persons named in s 346(ב)(3) and (4) only.
  Section 346(ד) (src:2967) also makes the foreign company notify the Registrar of changes in the further documents the Minister may require; that limb is not encoded in the Boolean (its comment says the power is taken into s 346(ב)).
  It matters only if the Minister has set further documents, and none are in the bundle.
  `ic-proc-foreign-company` has its own helper for it.
- Reduction of issued capital has no route in the Law (no hits for הפחתת הון, הקטנת הון or הפחתה); ss 286-287 only increase registered capital and cancel unallotted registered capital.

### Changes after the independent review of the procedure layer

Each line below is a change that altered an answer; the unit's notes say more under `### Changes after the independent review`.
- `ic-proc-foreign-company`, s 348: the annual report now has a clock ("אחת לשנה", src:2974), assumed from the registration day and then from each report, and a missed report is a BREACH BY the company; four traces changed class and four were added (the 5,000-day trace no longer ends open).
- `ic-proc-foreign-company`, ss 346(א) and 349: keeping the place of business unregistered is now a BREACH BY the company (and by a participating office-holder or agent) with the fine named in the reason, where it was a duty to pay the fine; seven traces changed class.
- `ic-proc-interested-transactions`, ss 270-272: the approvals rule no longer ends FULFILLED for routes it does not encode (272(ג) and (ג1), 273, 274, 275, the articles' route); it stays open on a permission named for the route (RESIDUAL), two traces changed class and two were added.
- `ic-proc-interested-transactions`, s 269(א): for a board meeting already past, no meeting clock applies and the without-delay input decides; one trace changed class (BREACH to FULFILLED) and one was added.
- `ic-proc-forced-sale`, s 341(א): the offeror's window opens when the two months end, so day 0 is that day and the traces were re-timed; no class changed. The 341(ג) reading, which opens the duty at the ruling when the court rules early, was not changed, because the clock cannot wait out the rest of the month after an early ruling.
- `ic-proc-own-shares`, s 302(ב): the six months are measured back from the distribution date, so statements to 30 June are in time for a distribution on 31 December; and s 303: the court's decision follows the notice to creditors; three assertions were added and no trace changed class.
- `ic-proc-register-access`, s 126(א): the entitlement to inspect is derived from section 129 for the two registers of 124(7); one trace was added.
- `ic-proc-derivative-claim` and `ic-proc-merger`: no answer changed; the counting forks F1 and F6 are cited from `NOTES-ic4.md`, and the derivative-claim unit has a new fork that delivery is receipt.
- `encoding.json`: the check table is from the run named under `## What was checked`.

## Sections 320(א1) and 323: the thirty days where no approval is needed

Section 323 lets a merger be carried out once thirty days have passed from the general meeting's decision "in each of the merging companies", and fifty from the delivery of the proposals to the Registrar.
Section 320(א1) says that no general meeting's approval is needed in a target company that the absorbing company controls and wholly owns, nor in an absorbing company that meets its conditions.
The text does not say what becomes of the thirty days in such a company, whether its meeting took no decision or voted all the same.
Ruled by Meng 2027-01-02: the thirty days do not apply to that company, whether or not its meeting voted and whichever way, and the merger is carried out once everything else is met.
The question `האם המיזוג בוצע` answers yes or no on that reading.
On the other reading, to the letter, the merger cannot be carried out before that company has a decision to approve and thirty days from it.
Each reading can be asked for by name in `סעיף 323 - המיזוג מבוצע` (`ic4-part8-merger.l4`) and in the registrar's steps (`ic-proc-merger.l4`).
The question also asks whether the meeting decided to approve, so that a vote against the merger, in a company whose approval is needed, is not counted as a decision that lets it through, and whether a delay or prevention under section 319 or 322 stands, in which case the merger is not carried out.
Fork F18 in `NOTES-ic4.md` gives the words, the arguments, what was looked at and does not settle it, and the cases.

## The days of section 323 are days that have ended

Section 323 asks that thirty and fifty days "have passed" (`וחלפו`).
The inputs count whole days that have ended, without the day of the decision or the delivery and without today, and the rule tests for at least 30 and at least 50 (decided by Claude 2027-01-02, pending Meng's review).
A program that has the dates passes the difference between today and the day of the event, less one.
The questions on the three-day limits (sections 317, 318 and 322) want the plain difference between the two dates, not less one.
The Interpretation Law's rule on a period whose last day is a day of rest is not applied, so where the thirtieth or the fiftieth day is a day of rest the answer may say "carried out" a day or more too soon; the question says that it does not allow for this.
Fork F6 in `NOTES-ic4.md` has the readings, that rule, and what it would do to the example dates.

## What a caller of the section 323 rules written for version 0.1.0 must change

- `האם המיזוג בוצע` takes five more yes/no inputs (whether a delay or prevention stands, and for each company whether its general meeting decided to approve and whether its approval is needed), and answers yes or no, as it did.
- `סעיף 323 - המיזוג מבוצע` and `סעיפים 322 ו־323 - ביצוע המיזוג בידי הרשם` take the reading first, and a list of decisions in place of the list of days.
- `סעיף 317(ב) - הודעה לרשם על החלטת האסיפה הכללית` (`ic-proc-merger.l4`) takes no input: the notice is owed of any decision the meeting takes, also where its approval was not needed.
- The numbers of days are counted as above; a call in L4 that gives the numbers by position must be checked by hand.

Where both general meetings had to approve and did, and no delay or prevention stands, the same numbers give the answer version 0.1.0 gave.

## Version 0.7.0: the corrections ruled on 2027-01-02, and what a caller must change

Version 0.7.0 corrects sections 182(a), 190, 197, 198א, 204, 255, 267א, 268, 270, 272(ד), 275, 278(ג), 301, 302, 306, 307(2), 309(ג), 310, 311 and 345ז.
The reasons are in the fork registers and the coverage tables of `NOTES-ic2.md` and `NOTES-ic3.md`.

- The questions under sections 197, 204, 301(א), 301(ב), 310(א) and 311 no longer answer yes or no: each has a type of its own, and all but the one under 301(א) have a value that says the Law does not decide and what each reading gives.
- `האם עליי להשיב את שקיבלתי` takes the place of `האם עליי להשיב לחברה את שקיבלתי` (section 310(א)), and `למי עליי להשיב את שקיבלתי` says to whom (section 309(ג)).
- `האם הדירקטוריון רשאי להחליט על הסכום` (section 307(2)) is new.
- Several questions under these sections take more inputs, or inputs with new names; a call in L4 that gives the inputs by position must be checked by hand.

The counts in the tables above are those of version 0.7.0; the run of version 0.6.0 is kept in `encoding.json`, under `checks`, `version_0_6_0`.
