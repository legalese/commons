# Legislation Act 2003 (Cth), sections 12 to 54: an L4 encoding

**Do not rely on this encoding yet.**
An independent read on 27 December 2026 found 27 faults in which a published question (a function marked `@export`) answered wrongly, or did not answer, on some input.
They were in sections 12, 14, 15DA, 15G, 15H, 15L, 15P, 15Q, 15R, 15ZA, 42, 44, 46, 48, 48A, 48C, 50, 51 and 53.
Five AI agents, none of them the author, each read one part of sections 12 to 54 of the Act and then the encoding's rules for it, and three others checked each reported fault, running it on an input of their own where there was something to run.
Sections 1 to 11, which hold the definitions, were not part of this read.
The same read found 16 more faults in rules that no published question called, in sections 15DA, 15S, 15T, 15V, 15Z, 17, 39, 42, 48A, 48C, 48D and 51A, and 28 mistakes in this encoding's notes, comments and tables.

The same day these faults were mended in this folder, answered in these notes or recorded as open, in three passes.
Another AI agent checked the first pass and another check followed the second; each found a wrong answer that the pass had introduced, and the next pass mended it.
The third pass had no check of its own before the second read.
The published questions whose inputs or wording changed are listed under "Changes to the published questions on 27 December 2026", next.

Three more AI agents, none of whom had taken part in the first read, then read the mended rules, each one part, for 7,925 of the 13,797 words of sections 12 to 54, and three others checked what they reported.
They had these notes, which described the first read's faults, but not the first read's reports.
Those words are in sections 12, 14, 15DA, 15G, 15H, 15L, 15P, 15Q, 15R, 15S, 15T, 15V, 15Z, 15ZA, 17, 39, 42, 44, 46, 48, 48A, 48C, 48D, 50 (only its first 86 words), 51, 51A and 53.
They reported 33 faults and none was rejected: 14 at a published question, 9 in rules that no published question calls, and 10 mistakes in the notes, comments and tables.
The 14 answered wrongly, or did not answer, on some input when they were read, and now refuse, as the next paragraph says.
The 9 and the 10 are not mended, and the 9 rules (in sections 15S, 15T, 15V, 39, 51 and 51A) still give the wrong answer to anyone who calls them directly.
Twelve of the 14 were already wrong before the mend, and the first read had reported 3 of those; the mend introduced the other two, and parts of three of the twelve (four whole faults, if they are counted by the mistake and not by the wrong answer).
One read therefore finds only part of what is there: of the 35 faults at published questions now known to have been in the rules before the mend, in the lines both reads covered, the first read had reported 26, and faults that neither read found are not in that count.

Thirteen published questions now refuse to answer, with the words "this question is being corrected; see NOTES.md", where the second read found their answer to be wrong: three refuse on every input but one kind (`By when must I lodge the compilation` and `Did I lodge the compilation in time`, unless the rules say section 15R does not apply, and `On what day is my amending instrument repealed`, unless the instrument has been repealed earlier), and ten refuse on the kind of input where a wrong answer was found, and so on many inputs where the answer was right (`When does my instrument commence`, `Must I lodge a compilation`, `Can the Counsel require me to lodge a compilation`, `Does my compilation include everything it must`, `Is my instrument subject to disallowance`, `Is a notice of motion to disallow in time`, `Is my instrument disallowed`, `Is the same instrument barred while a notice is pending`, `Is the same instrument barred after disallowance` and `Is my provision repealed automatically as an amending provision`).
`Must I lodge a compilation`, `Can the Counsel require me to lodge a compilation` and `Is my instrument subject to disallowance` no longer say yes to anyone, and `Is a notice of motion to disallow in time` no longer says no.
A refusal is not a mend, and it takes right answers away with the wrong ones.
The other 34 published questions answer as they did before the refusals and can still answer wrongly.
The 5,872 words of sections 12 to 54 that the second read did not cover have been read once only.
Statements 14, 15, 19, 20 and 25 below end "Asserted.", but their refused parts are now tested at the seat only by a refusal; the rules behind them are tested in the layer-1 test files.
Some comments in the four `lga-tests-mend-*.l4` files still describe the answer a question gave before it refused.
Until a second independent reader has read the rest and the mended rules again, treat every answer from this encoding as a draft that may be wrong.

**Unread:** no person is recorded as having read this encoding against the Act: its author was one AI agent working alone, and the readers, checkers and reviewers described above were AI agents.

Status: draft.
No domain expert has read this encoding against the text.
Compiler target: `main` (the stable build); written with 1.6.98 and compared with 1.6.110 by `check.sh` on 2026-11-11; the mended folder was checked with 1.7.124 (main, 78e7e3b, 2026-12-27), target `l4-ide-build-124`, on 2026-12-27, without the comparison (with 1.7.123 the counts were the same).
This file states the current reading of the encoding; it is not a log.

## Changes to the published questions on 27 December 2026

A published question is a function marked `@export` in `lga-seat.l4`.
Each question in the table has a signature that differs from the one it had before 27 December 2026, so a caller that passes its inputs by name or in order as before gets a type error or a different answer.
The claim numbers (C1-F1 and so on) are those of the independent read's claims, which are not in this folder.
The numbers R1 to R9 are those of the independent review of the mended rules, and G1 to G3 those of the second review, which is not in this folder either.
Where a question gained inputs, they are named in the order they now come.

| question (the function's name) | what changed | claims |
|---|---|---|
| `May my instrument commence before it is registered` | one input added: `an Act says my instrument may not commence before it is registered` | C1-F5 |
| `Does my instrument stop applying to this person to the extent of that result` (was `Does my instrument stop applying to this person`) | renamed; one input added: `an Act says the instrument applies to the person despite section 12(2)` | C1-F5, C1-F20 |
| `Does section 14 allow my instrument to incorporate the matter` | the input `a contrary intention appears` is replaced by `a contrary intention appears against the permission` and `a contrary intention appears against the bar`; three inputs added: `the matter is a form my instrument provides for`, `the source instrument is disallowable`, `the source instrument was disallowable before 2005` | C1-F1, C1-F4, C1-F10 |
| `Must I lodge an explanatory statement` | one input added: `the statement has been prepared` | C1-F6 |
| `Will the First Parliamentary Counsel register what I lodged` | three inputs added: `the Counsel considers the document not likely to be useful`, `the Counsel considers registering it inappropriate`, `I withdrew the lodgement before it was registered`; for a document lodged otherwise than as a legislative instrument or notifiable instrument, lodged in accordance with section 15G and the rules, with no objection and no withdrawal, the answer is now `JUST TRUE` (it was `NOTHING`); where subsection (3) says the Counsel must not register (the lodgement was withdrawn, or a document lodged otherwise is one the Counsel considers not likely to be useful or inappropriate to register), the answer is now `JUST FALSE` whether or not it was lodged in accordance with section 15G and the rules (it was `NOTHING` where it was not; F38) | C1-F2, C1-F3, R3 |
| `Must I tell the Counsel about the event` | one input added: `section 15L(2) lists the event` | C2-F1 |
| `Must I lodge a compilation` | one input added: `the only reason is a retrospective commencement` | C2-F2 |
| `By when must I lodge the compilation` | answers `MAYBE DATE` (it answered `DATE`); four inputs added: `the Counsel allowed a longer period`, `the last day of the longer period`, `the rules say section 15R does not apply`, `the only reason is a retrospective commencement` | C2-F2, C2-F3, C2-F5 |
| `Did I lodge the compilation in time` | answers `MAYBE BOOLEAN` (it answered `BOOLEAN`); two inputs added: `the rules say section 15R does not apply`, `the only reason is a retrospective commencement` | C2-F2, C2-F3 |
| `Is my instrument disallowed` | four inputs added: `section 42 does not apply to my instrument`, `at the end of those 15 sitting days the notice had not been withdrawn and the motion had not been called on`, `at the end of those 15 sitting days the motion had been called on, moved and not disposed of`, `the House of Representatives was dissolved or expired, or the Parliament was prorogued, before those 15 sitting days ended` (the last; where it is true and section 42(3) applies, neither section 42(1) nor section 42(2) takes effect, F37) | C4-F1, C4-F2, R1, G2 |
| `Am I barred from making the same instrument again under section 46` | five inputs added; the inputs are now, in order: `the original instrument has been registered`, `the new instrument is the same in substance`, `the day the original was registered`, `it was laid before both Houses in accordance with section 38(1)`, `the day it was laid before both Houses`, `the last day on which section 38(1) could have been complied with`, `the day I would make the new instrument`, `both Houses approve by resolution`, `the Counsel rectified an error and section 15DA applies to it`, `the day of the rectification`, `it had been disallowed when the correct version was delivered to a House`; the day of laying is now asked only if the instrument was laid in accordance with section 38(1) | C1-F8, C4-F6 |
| `Is my amending instrument repealed automatically` | two inputs added: `it amends another instrument to make an application, saving or transitional provision` and `it has been repealed earlier by section 38(3) or 42(1) or (2)` (the last; where it is true the answer is `JUST FALSE`: section 48A repeals nothing) | C4-F4, R5 |
| `On what day is my amending instrument repealed` | three inputs added: `the last of its provisions that have not commenced are repealed, or cannot commence because of an event`, `the day of that repeal or event`, `it has been repealed earlier by section 38(3) or 42(1) or (2)` | C4-F5, C4-F9 |
| `Is my provision repealed automatically as an amending provision` | one input added: `the provision has been repealed earlier` | C5-F4 |
| `Is my commencement provision repealed automatically` | one input added: `the commencement provision has been repealed earlier` | C5-F4 |
| `On what day does my instrument sunset` | five inputs added: `it has been repealed earlier under Part 3`, `a certificate or declaration repeals it on another day`, `a resolution under section 53 continues it in force`, `Part 4 does not apply to it`, `the day it would have been repealed apart from the resolution` (the last; used only with a resolution); where a resolution continues the instrument it answers the day section 53(2)(a) gives from that day, and it answers `NOTHING` where section 50 gives no day and no resolution continues the instrument, and where a resolution continues the instrument and a certificate or declaration issued after the resolution displaces the next day (F22) | C5-F4, R4, G1 |
| `Is my instrument exempt from sunsetting` | one input renamed: `the enabling legislation authorises the body or scheme to make the instrument` is now `the enabling legislation authorises the instrument to be made by the body or for the purposes of the body or scheme` | C5-F15 |
| `May the Attorney-General defer the sunsetting` | one input added: `a substitute cannot be completed because of a dissolution, expiration or prorogation` | C5-F1 |
| `Will a resolution keep my instrument in force` | the input `it is mentioned in a certificate copy or a list laid before a House` is replaced by three: `it is mentioned in a copy of a section 51 certificate laid before a House`, `that copy was laid in accordance with section 38`, `it is mentioned in a list laid before a House under section 52` | C5-F7 |
| `Is this copy an authorised version` | one input added: `it is a copy of a registered law or explanatory statement` | C3-F3 |

The title or the `@desc` of an input changed, with its name and type unchanged, in four questions that are not in the table.
They are `When does my instrument commence` (the title now says "or a provision or part of it"; C1-F7), `Does my compilation include everything it must` (C2-F10), `Is a notice of motion to disallow in time` (the input now says to count from the first sitting day after the correct version was laid, where the Counsel rectified an error under section 15DA(3)(b); F40) and `Is the same instrument barred while a notice is pending` (the first input now says that section 47 does not limit section 46 or 48, section 47(4), and, where the Counsel rectified an error, to count the 15 sitting days from the laying of the correct version, section 15DA(3)(b); G3).
The title or an `@desc` also changed, besides the changes in the table, in nine questions of the table: `Does my instrument stop applying to this person to the extent of that result` (the input about commencing before registration now says to compare the times, so that commencing at the start of a day and being registered later that day is commencing before registration; C1-F9), `Does section 14 allow my instrument to incorporate the matter`, `Will the First Parliamentary Counsel register what I lodged`, `Must I tell the Counsel about the event` (the input `section 15L(2) lists the event` now gives the words of paragraphs (a) to (e), R7), `Is my instrument disallowed` (the input about notice in time now says to count the 15 sitting days from the laying of the correct version where section 15DA(3)(b) applies, G3; the input about the dissolution now says that a resolution passed on the old notice does not disallow it either, G2), `Am I barred from making the same instrument again under section 46` (the inputs about the day the original was laid and the last day for laying now say what to give after a rectification, R2 and R9), `Is my amending instrument repealed automatically`, `On what day is my amending instrument repealed` (the input about the last day of disallowance says to count from the laying of the correct version where section 15DA(3)(b) applies, G3) and `Is my provision repealed automatically as an amending provision` (the input about the instrument section 48A(1) describes now says that a provision of its own makes one but amending another instrument to make one does not; C5-F5).
`Must I lodge a compilation` and `Is this copy an authorised version` also have new `@desc` words: the first says that commencing at the start of a day and being registered later that day is retrospective (R6), the second sends the officer to section 15ZA(5) (F39).
The layer-1 rules these questions call changed their signatures too; the tests in the `lga-tests-*.l4` files call each one with its new inputs.
Before the refusals described in the notice, of the other 23 published questions, which have the same inputs, titles and `@desc` text as before, one answered differently: `Is the same instrument barred after disallowance` answered `JUST TRUE` and `JUST FALSE` on days where it had answered `NOTHING` (C4-F7), and answered `JUST FALSE` on 1 March 2026 for a disallowance on 31 August 2025 where the relevant House approves (R8).

## The text

The only text used is `C2004A01224.txt` in the subject's `registers/source-bundle/` folder: Federal Register compilation C2019C00084 (Compilation No. 39, in force from 24 February 2019) of the Legislation Act 2003 (Cth), Act No. 139 of 2003.
It is a plain-text rendering of the compilation produced by a converter script.
It is not the authorised text, and nothing here is verified against the official text.
Some spaces in it are non-breaking; the scripts read them as ordinary spaces, and every quoted line is copied from the file by `srcrefs.py`, so the quotes keep the file's own characters.
Every layer-1 rule carries an `@ref` with a `src:` locator (lines of that file) and the quoted text above it; `srcrefs.py check` and `check --strict` reported 0 problems over every `.l4` file when the encoding was written, and the quote check of `check.sh` read 726 quote lines with no problem on 2026-12-27, after the mend.

## Seat

The seat is an officer of a department or agency who makes or lodges a legislative instrument or a notifiable instrument.
The questions are about commencement, registration and tabling, disallowance, repeal and sunsetting, and what the Federal Register of Legislation must contain.
Seat layer: `lga-seat.l4` (47 questions, each with `@export` and `@desc`, grouped under `§` headings) and `lga-cases-seat.l4` (191 cases).
The seat layer calls the layer-1 rules and restates none; where a question combines two rules (s 14(1) and (2) with s 14(3) and (4), s 15H(3) with s 15H(1) and (2), s 54(1) with s 54(2), s 4 with ss 44(1) and (2), s 42(1) and s 42(2) with s 42(3) (each of them calls it), s 46(1) with s 46(2), s 48A(1) with s 48A(2), s 48C(1) with s 48C(2), s 48D(1) with s 48D(2), ss 50(1) and (2) with s 50(3) and, where a resolution continues the instrument, with s 53(2)(a)), the seat only chooses between their answers, feeds one into the other or, for the thirteen questions named in the notice, refuses.
Of the effects in section 15DA(3) only paragraph (c) reaches a seat question (the one on section 46); paragraphs (a), (b), (d), (e) and (f) are layer-1 rules that a test calls and no seat question does, and paragraph (d) is stated and used by no other rule.
Three exceptions that a layer-1 test calls and no rule or seat question calls are reached by the `@desc` of the seat question they qualify; the reasons differ (F39, F40).
Section 15DA(3)(b): the fact that decides it is the officer's own count of sitting days, which a rule could not take as a yes or no; the input of `Is a notice of motion to disallow in time` says to count from the laying of the correct version, and so do the inputs of `Is my instrument disallowed`, of the section 47 question and of the question on the last day of disallowance (G3).
Section 15ZA(5): a rule could take yes and no inputs for paragraphs (5)(c) to (e), and F39's other reading asks for three of them; the question does not, and answers under subsections (1) to (4) only, and the input `the copy says it is an authorised version` of `Is this copy an authorised version` says that paragraphs (5)(c) to (e) presume more.
Section 47(4): the first input of `Is the same instrument barred while a notice is pending` says that section 47 does not limit sections 46 and 48; `s 47(4)` is a flat negative that no answer depends on.
Section 42(3) is called by `s 42(1)` and by `s 42(2)`, and so by `Is my instrument disallowed`; section 48A(2) is called by `Is my amending instrument repealed automatically`; section 53(2)(a) is called by `On what day does my instrument sunset`.
Where a question needs a calendar of sitting days, which is not a plain input, it asks for the position of a day in the House's calendar (first sitting day counted as 1) or for a date the officer can read off the calendar.

## Layer 1: the modules

One module per Part, with the definitions and instrument kinds first.
Each rule is a function named for its provision (`s 15G(1): ...`), so that no name is defined twice across modules.
A rule answers `MAYBE BOOLEAN` (a few, where the text leaves nothing open, answer `BOOLEAN`) in the convention of the rulings of 2026-11-04 and 2026-11-05: `JUST TRUE` where the text says yes, `JUST FALSE` only where the text itself says no (a "means" definition, a condition introduced by "if", "where", "when" or "unless", a flat negative, a period it fixes), and `NOTHING` where the text does not say.
Dates, periods and counts are computed in `lga-time.l4`, which imports only the prelude and `daydate`; the other modules call it.
Everything the Act hands to the rules, the regulations or the Attorney-General's or the Counsel's judgment ("as soon as practicable", "considers", the formats the rules prescribe) is a plain input.

| module | sections | what it holds |
|---|---|---|
| `lga-nouns.l4` | various | the two Houses; the kinds of registered law |
| `lga-defs.l4` | 4, 5, 6, 8 to 11 | the definitions the in-scope text uses; legislative instrument and notifiable instrument |
| `lga-instruments.l4` | 12 to 14 | commencement; construction; incorporating other instruments |
| `lga-register.l4` | 15A to 15M | the Register; rectification; lodging and registering; explanatory statements; enforceability; notice of events |
| `lga-compilations.l4` | 15P to 15X | compilations; compilation events; editorial changes |
| `lga-authorised.l4` | 15Z to 15ZB | authorised versions; judicial notice |
| `lga-drafting.l4` | 16, 17, 19 | drafting standards; consultation |
| `lga-scrutiny.l4` | 38 to 48 | tabling; disallowance; reviving; not remaking |
| `lga-repeal.l4` | 48A to 48E | automatic repeal; repeal by regulations |
| `lga-sunset.l4` | 50 to 54 | sunsetting; certificates; lists; continuing by resolution; exemptions |
| `lga-time.l4` | 12 to 54 | every date, period and count the text states |
| `lga-provisions.l4`, `lga-xrefs.l4` | 4 to 54 | the provision index and the cross-references, written by script from the text |

Not encoded as rules, and recorded as `inert` in the coverage table: headings, the simplified outlines (ss 7, 15, 15N, 15Y, 15ZC, 36, 48AA, 48F), the purpose clauses (ss 37, 49), and the rule-making and regulation-making powers (ss 15E, 15M, 15U, 40).
Out of scope, one row each: the front matter and contents, sections 1 to 3AA, Chapter 4 and the endnotes.


## Jural relations

Each relation is stated once, in layer 1, by a `-- jural:` line above the rule that creates it; this table is generated from those lines.
Twenty rows (s 12(5), s 15D(3), s 15G(1), s 15G(2), s 15G(4), s 15H(1), s 15H(3), s 15V(1) and (2), s 15V(3) and (4), s 15V(5), s 15V(6) and (7), s 15ZB(1), s 15ZB(2), s 15ZB(3), s 41, s 42(1), s 46(1), s 47(1), s 47(2) and s 48(1) and (2)) were edited by hand on 27 December 2026 to follow `-- jural:` lines that were corrected (C1-F16, C3-F10, C4-F12), and the row for s 48E(1) was added by hand to follow the line written for it (C5-F12); the generator is outside the deposit and was not rerun.
Every row of this table, except the `none` row, equals the `-- jural:` line in the module that holds the rule.
The pair is the holder and the bearer: claim and duty, privilege and no-right, power and liability, immunity and disability.
Where the text does not name the holder or the bearer, the row says so in those words.

| provision | relation (holder \| bearer) | module |
|---|---|---|
| s 12(1A) | power of the rule-maker \| liability of anyone the instrument governs | instruments |
| s 12(2) | immunity of a person other than the Commonwealth or an authority of the Commonwealth \| disability of the rule-maker to bind that person to the extent of the result | instruments |
| s 12(5) | power of the rule-maker \| liability of anyone the instrument governs | instruments |
| s 13(3) | privilege of the person exercising the power \| no-right of anyone to require each matter to be named separately | instruments |
| s 14(1) | power of the rule-maker \| liability of anyone bound by the instrument | instruments |
| s 14(2) | immunity of anyone bound by the instrument \| disability of the rule-maker | instruments |
| s 15A(1) | claim of nobody the text names \| duty of the First Parliamentary Counsel | register |
| s 15A(2) | claim of nobody the text names \| duty of the First Parliamentary Counsel | register |
| s 15A(3) | privilege of the First Parliamentary Counsel \| no-right of users of the Register | register |
| s 15A(4) | privilege of the First Parliamentary Counsel \| no-right of users of the Register | register |
| s 15A(5) | power of the First Parliamentary Counsel \| liability of anyone affected by what is done | register |
| s 15C | claim of the public \| duty of the First Parliamentary Counsel | register |
| s 15D(1) | claim of nobody the text names \| duty of the First Parliamentary Counsel | register |
| s 15D(2) | claim of nobody the text names \| duty of the First Parliamentary Counsel | register |
| s 15D(3) | immunity of a person who relied on the Register (paragraph (a)) and of anyone with an obligation or liability incurred before the rectification (paragraph (b)) \| disability of the First Parliamentary Counsel | register |
| s 15DA(2) | claim of each House \| duty of the First Parliamentary Counsel | register |
| s 15F | claim of nobody the text names \| duty of the First Parliamentary Counsel | register |
| s 15G(1) | claim of nobody the text names \| duty of the rule-maker | register |
| s 15G(2) | claim of nobody the text names \| duty of the rule-maker | register |
| s 15G(3) | privilege of the rule-maker \| no-right of the First Parliamentary Counsel | register |
| s 15G(4) | claim of nobody the text names \| duty of the rule-maker | register |
| s 15G(5) | privilege of the rule-maker \| no-right of the First Parliamentary Counsel | register |
| s 15H(1) | claim of nobody the text names \| duty of the First Parliamentary Counsel | register |
| s 15H(2) | claim of the person lodging \| duty of the First Parliamentary Counsel | register |
| s 15H(3) | claim of nobody the text names \| duty of the First Parliamentary Counsel (not to register) | register |
| s 15H(4) | claim of the person lodging \| duty of the First Parliamentary Counsel | register |
| s 15J(4) | privilege of the rule-maker \| no-right of anyone to insist on one statement for each instrument | register |
| s 15K(1) | immunity of any person (including the Commonwealth) \| disability of anyone who would enforce an unregistered instrument | register |
| s 15L(1) and (2) | claim of the First Parliamentary Counsel \| duty of the responsible person | register |
| s 15P(1) and (2) | claim of nobody the text names \| duty of whoever prepares the registered compilation (the text does not say who) | compilations |
| s 15Q(4) | privilege of the rule-maker and the First Parliamentary Counsel \| no-right of anyone to require a compilation for a retrospective commencement | compilations |
| s 15R(1) and (2) | claim of the First Parliamentary Counsel \| duty of the rule-maker | compilations |
| s 15R(3) | claim of the First Parliamentary Counsel \| duty of the rule-maker | compilations |
| s 15S(1) | power of the First Parliamentary Counsel \| liability of the rule-maker | compilations |
| s 15S(2) | claim of the First Parliamentary Counsel \| duty of the rule-maker | compilations |
| s 15S(3) | claim of the First Parliamentary Counsel \| duty of the rule-maker | compilations |
| s 15T(1) | claim of nobody the text names \| duty of the First Parliamentary Counsel | compilations |
| s 15T(2) | claim of nobody the text names \| duty of the First Parliamentary Counsel | compilations |
| s 15T(3) | claim of nobody the text names \| duty of the First Parliamentary Counsel | compilations |
| s 15T(4) | privilege of the First Parliamentary Counsel \| no-right of users of the Register | compilations |
| s 15T(5) | claim of nobody the text names \| duty of the First Parliamentary Counsel | compilations |
| s 15T(6) | privilege of the First Parliamentary Counsel \| no-right of users of the Register | compilations |
| s 15T(7) | claim of nobody the text names \| duty of the First Parliamentary Counsel | compilations |
| s 15V(1) and (2) | power of the First Parliamentary Counsel \| liability of nobody the text names | compilations |
| s 15V(3) and (4) | power of the First Parliamentary Counsel \| liability of nobody the text names | compilations |
| s 15V(5) | power of the First Parliamentary Counsel \| liability of nobody the text names | compilations |
| s 15V(6) and (7) | immunity of nobody the text names \| disability of the First Parliamentary Counsel | compilations |
| s 15ZB(1) | immunity of nobody the text names from having to prove the matter \| disability of the court or tribunal to require proof | authorised |
| s 15ZB(2) | privilege of the court or tribunal \| no-right of nobody the text names to insist on a particular source | authorised |
| s 15ZB(3) | claim of nobody the text names \| duty of the court or tribunal | authorised |
| s 16(1) | claim of nobody the text names \| duty of the First Parliamentary Counsel | drafting |
| s 16(3) | claim of nobody the text names \| duty of the First Parliamentary Counsel | drafting |
| s 17(1) | claim of nobody the text names \| duty of the rule-maker | drafting |
| s 38(1) | claim of each House \| duty of the Office of Parliamentary Counsel | scrutiny |
| s 39(1) | claim of each House \| duty of the Office of Parliamentary Counsel | scrutiny |
| s 39(2) | claim of each House \| duty of the Office of Parliamentary Counsel | scrutiny |
| s 39(3) | claim of the House \| duty of the rule-maker | scrutiny |
| s 41 | power of a House \| liability of nobody the text names | scrutiny |
| s 42(1) | power of a House \| liability of the instrument or provision disallowed | scrutiny |
| s 46(1) | immunity of the Parliament's scrutiny of the original instrument \| disability of whoever would make the instrument (the text does not say who) | scrutiny |
| s 47(1) | immunity of the Parliament's scrutiny of the original instrument \| disability of whoever would make the instrument (the text does not say who) | scrutiny |
| s 47(2) | immunity of the Parliament's scrutiny of the original instrument \| disability of whoever would make the instrument (the text does not say who) | scrutiny |
| s 48(1) and (2) | immunity of the Parliament's scrutiny of the disallowed instrument \| disability of whoever would make the later instrument (the text does not say who) | scrutiny |
| s 48E(1) | power of the Governor-General, by regulation \| liability of the legislative instrument, notifiable instrument or provision to be repealed | repeal |
| s 48E(2) | claim of nobody the text names \| duty of the Attorney-General | repeal |
| s 51(1) | power of the Attorney-General \| liability of the legislative instrument (its sunsetting day moves) | sunset |
| s 51(5) | claim of the Parliament \| duty of whoever lodges the explanatory statement for the certificate (the text does not say who) | sunset |
| s 51A(1) | power of the Attorney-General \| liability of the instruments to be reviewed (their sunsetting day moves) | sunset |
| s 51A(4) | claim of the Parliament \| duty of whoever lodges the explanatory statement for the sunset-altering instrument (the text does not say who) | sunset |
| s 52(2) | claim of each House \| duty of the Attorney-General | sunset |
| s 52(3) | claim of the rule-maker \| duty of the Office of Parliamentary Counsel | sunset |
| s 52(4) | claim of the rule-maker \| duty of the Office of Parliamentary Counsel (limited to the earlier day) | sunset |
| none | each of these provisions defines a term, states a period or a date, applies an effect to an instrument or document by operation of the Act, or says what a power or the rules may cover; the encoding records no holder or bearer for them (ss 11(3), 17(2), 48(2) and 53(1) read as a permission or an effect on the instrument and are listed here without one) | 128 citations |

The citations in the `none` row: s 4 "commencement instrument", s 4 "compilation", s 4 "disallowable legislative instrument", s 4 "enabling legislation", s 4 "Federal Register of Legislation", s 4 "First Parliamentary Counsel", s 4 "instrument", s 4 "making", s 4 "Office of Parliamentary Counsel", s 4 "power delegated by the Parliament", s 4 "primary law", s 4 "register", s 4 "repeal", s 4 "rules", s 4 "text", s 5(1), s 5(2), s 6(1), s 6(2), s 6(3), s 6(3)(b), s 8(1), s 8(2), s 8(3), s 8(4), s 8(5), s 8(6), s 8(7), s 8(8), s 9(1) and (2), s 9(2), s 9(3), s 10(1), s 10(2), s 11(1), s 11(2), s 11(3), s 11(4), s 12(1), s 12(1)(b), s 12(4), s 13(1), s 13(1)(b), s 13(1)(c), s 13(2), s 13(4), s 13(5), s 14(3), s 14(4), s 15B, s 15D(4), s 15DA(1), s 15DA(3), s 15DA(3)(a), s 15DA(3)(b), s 15DA(3)(c), s 15DA(3)(d), s 15DA(3)(e), s 15DA(3)(f), s 15DA(4), s 15DA(5), s 15J(1), s 15J(2), s 15J(3), s 15K(2), s 15Q(1), s 15Q(2), s 15Q(3), s 15R(4), s 15W, s 15W(b), s 15X(2), s 15X(3), s 15X(4), s 15Z, s 15ZA(1), s 15ZA(1) to (4), s 15ZA(2), s 15ZA(3), s 15ZA(4), s 15ZA(5), s 15ZA(6), s 15ZB(4), s 15ZB(5), s 16(2), s 17(2), s 17(3), s 19, s 38(3), s 39(4), s 42(2), s 42(3), s 44(1), s 44(2), s 44(3), s 45(2) and (3), s 46(3), s 47(3), s 47(4), s 48(3), s 48(4), s 48A(1), s 48A(1A), s 48A(2), s 48A(3), s 48B(1), s 48B(2), s 48B(3), s 48C(1), s 48C(2), s 48C(3), s 48C(5), s 48D(1), s 48D(2), s 48D(3), s 50(1), s 50(2), s 50(3), s 51(3), s 51(4), s 51A(2), s 51A(3), s 53(1), s 53(2), s 53 Note, s 54(1), s 54(2), s 54(3).

## Coverage

The text file has 1646 non-blank lines; every one falls in exactly one row below (checked by a script kept outside the deposit when this file was written: 0 lines missing, 0 in two rows).
A row is a heading, a section, a subsection, a paragraph (with its subparagraphs), a defined term or a table row, or one of four out-of-scope blocks.
The dispositions are `encoded` (a rule cites the lines), `inert`, `fork` (a rule cites the lines and a fork in the register below is taken there), `repealed or blank in this text` and `out of scope`.
`repealed or blank in this text` has no rows: the text prints no repealed or blank unit in the scope.
An `inert` row is one of: not operative (a heading, a simplified outline, a purpose clause, the words that introduce the definitions, a description of what a section covers), or machinery (a rule-making or regulation-making power).
A row whose words only point to another definition ("see section 15J") is `encoded` through the rule that holds the definition, named in the fourth column.
On 27 December 2026 47 rows were edited by hand, counted by comparing this table with the one before the mend, row by row: 39 in the mend and the join, seven more in the second pass (s 15DA(3)(b), s 15H(3) (opening words), s 15ZA(5)(c), (d) and (e), and the opening words of s 42(2) and s 42(3)) and one more in the third (the opening words of s 42(1)).
The edits are to their rule names, dispositions and fork columns; three row names also changed, for the Note to s 15D(1), the Example to s 15L(1) and the Note to s 15Q(2).
The third pass also changed the disposition of four of the seven (s 15DA(3)(b) and s 15ZA(5)(c), (d) and (e)) from `encoded` to `fork`, because each carries a fork (F40, F39), as the definition above says a `fork` row does.
No row was added or removed and no line range changed, so the check that every line falls in exactly one row stands.

| disposition | rows |
|---|---|
| encoded | 331 |
| fork | 169 |
| inert | 132 |
| repealed or blank in this text | 0 |
| out of scope | 4 |
| total rows | 636 |

Rows by kind: 33 definition, 1 front matter, 94 heading, 3 out of scope, 297 paragraph, 21 section, 176 subsection, 11 table row.

| row | lines | disposition | rules that cite it, or why not | fork |
|---|---|---|---|---|
| Front matter and contents (title, about this compilation, contents,... | 1-23 | out of scope | Front matter and contents (lines 1 to 23) |  |
| Chapter 1 Part 1, sections 1 to 3AA (short title, commencement, obj... | 24-69 | out of scope | Chapter 1 Part 1, sections 1 to 3AA (lines 24 to 69) |  |
| s 4 heading: The Dictionary | 70 | inert | not operative |  |
| In this Act: | 71 | inert | not operative |  |
| definition of amend | 72 | encoded | signpost: the term is defined where it points, s 5(1) in lga-defs |  |
| definition of approved website | 73 | encoded | signpost: the term is defined where it points, s 15C in lga-register |  |
| definition of authorised version | 74 | encoded | signpost: the term is defined where it points, s 15ZA in lga-authorised |  |
| definition of commencement instrument (opening words) | 75 | encoded | defs: s 4 "commencement instrument" |  |
| definition of commencement instrument(a) | 76 | encoded | defs: s 4 "commencement instrument" |  |
| definition of commencement instrument(b) | 77-78 | encoded | defs: s 4 "commencement instrument" |  |
| definition of compilation (opening words) | 79 | encoded | defs: s 4 "compilation" |  |
| definition of compilation(a) | 80 | encoded | defs: s 4 "compilation" |  |
| definition of compilation(b) | 81 | encoded | defs: s 4 "compilation" |  |
| definition of compilation(c) | 82-83 | encoded | defs: s 4 "compilation" |  |
| definition of compilation date | 84 | encoded | signpost: the term is defined where it points, s 4 in lga-defs |  |
| definition of disallowable legislative instrument | 85-86 | encoded | scrutiny: s 4 "disallowable legislative instrument" |  |
| definition of discretionary compilation event | 87 | encoded | signpost: the term is defined where it points, s 15Q(2) in lga-compilations |  |
| definition of editorial change | 88 | encoded | signpost: the term is defined where it points, s 15X(2) in lga-compilations |  |
| definition of enabling legislation | 89 | encoded | defs: s 4 "enabling legislation" |  |
| definition of explanatory statement for a legislative instrument | 90 | encoded | signpost: the term is defined where it points, s 15J(1) in lga-register |  |
| definition of Federal Register of Legislation | 91 | encoded | defs: s 4 "Federal Register of Legislation" |  |
| definition of First Parliamentary Counsel | 92 | encoded | defs: s 4 "First Parliamentary Counsel" |  |
| definition of initial explanatory statement | 93 | encoded | signpost: the term is defined where it points, s 15J(1) in lga-register |  |
| definition of instrument | 94 | encoded | defs: s 4 "instrument" |  |
| definition of legislative instrument | 95-96 | encoded | signpost: the term is defined where it points, s 8 in lga-defs |  |
| definition of making | 97 | encoded | defs: s 4 "making" |  |
| definition of modify | 98 | encoded | signpost: the term is defined where it points, s 5(2) in lga-defs |  |
| definition of notifiable instrument | 99-100 | encoded | signpost: the term is defined where it points, s 11 in lga-defs |  |
| definition of Office of Parliamentary Counsel | 101 | encoded | defs: s 4 "Office of Parliamentary Counsel" |  |
| definition of power delegated by the Parliament (opening words) | 102 | encoded | defs: s 4 "power delegated by the Parliament" |  |
| definition of power delegated by the Parliament(a) | 103 | encoded | defs: s 4 "power delegated by the Parliament" |  |
| definition of power delegated by the Parliament(b) | 104-105 | encoded | defs: s 4 "power delegated by the Parliament" |  |
| definition of primary law | 106 | encoded | defs: s 4 "primary law" |  |
| definition of register | 107 | encoded | defs: s 4 "register" |  |
| definition of registered law or explanatory statement | 108 | encoded | signpost: the term is defined where it points, s 15Z in lga-authorised |  |
| definition of repeal | 109-110 | encoded | defs: s 4 "repeal" |  |
| definition of replacement explanatory statement | 111 | encoded | signpost: the term is defined where it points, s 15J(1) in lga-register |  |
| definition of required compilation event | 112 | encoded | signpost: the term is defined where it points, s 15Q(1) in lga-compilations |  |
| definition of responsible person | 113 | encoded | signpost: the term is defined where it points, s 6(2) in lga-defs |  |
| definition of rule-maker | 114 | encoded | signpost: the term is defined where it points, s 6(1) in lga-defs |  |
| definition of rules | 115-116 | encoded | defs: s 4 "rules" |  |
| definition of supplementary explanatory statement | 117 | encoded | signpost: the term is defined where it points, s 15J(1) in lga-register |  |
| definition of text | 118-119 | encoded | defs: s 4 "text" |  |
| s 5 heading: Definitions of amend and modify | 120 | inert | not operative |  |
| s 5(1) (opening words) | 121 | encoded | defs: s 5(1) |  |
| s 5(1)(a) | 122 | encoded | defs: s 5(1) |  |
| s 5(1)(b) | 123-128 | encoded | defs: s 5(1) |  |
| s 5(1)(c) | 129 | encoded | defs: s 5(1) |  |
| s 5(1)(d) | 130-132 | encoded | defs: s 5(1) |  |
| s 5(2) | 133 | encoded | defs: s 5(2) |  |
| s 6 heading: Definitions of rule-maker and responsible person | 134 | inert | not operative |  |
| s 6(1) (opening words) | 135-136 | encoded | defs: s 6(1) |  |
| s 6(1)(a) | 137 | encoded | defs: s 6(1) |  |
| s 6(1)(b) | 138 | encoded | defs: s 6(1) |  |
| s 6(1)(c) | 139 | encoded | defs: s 6(1) |  |
| s 6(2) (opening words) | 140-141 | encoded | defs: s 6(2) |  |
| s 6(2)(a) | 142 | encoded | defs: s 6(2) |  |
| s 6(2)(b) | 143 | encoded | defs: s 6(2) |  |
| s 6(3) (opening words) | 144 | encoded | defs: s 6(3); defs: s 6(3)(b) |  |
| s 6(3)(a) | 145 | encoded | defs: s 6(3); defs: s 6(3)(b) |  |
| s 6(3)(b) | 146 | encoded | defs: s 6(3); defs: s 6(3)(b) |  |
| Part 2 heading: Key concepts for legislative instruments and notifi... | 147 | inert | not operative |  |
| s 7 heading: Simplified outline of this Part | 148 | inert | not operative |  |
| s 7 | 149-164 | inert | not operative |  |
| s 8 heading: Definition of legislative instrument | 165 | inert | not operative |  |
| s 8(1) | 166-167 | encoded | defs: s 8(1) |  |
| s 8(2) (opening words) | 168-169 | encoded | defs: s 8(2) |  |
| s 8(2)(a) | 170 | encoded | defs: s 8(2) |  |
| s 8(2)(b) | 171-176 | encoded | defs: s 8(2) |  |
| s 8(3) | 177-180 | encoded | defs: s 8(3) |  |
| s 8(4) (opening words) | 181 | encoded | defs: s 8(4) |  |
| s 8(4)(a) | 182 | encoded | defs: s 8(4) |  |
| s 8(4)(b) | 183-185 | encoded | defs: s 8(4) |  |
| s 8(5) | 186-188 | encoded | defs: s 8(5) |  |
| s 8(6) (opening words) | 189-190 | fork | defs: s 8(6) | F17 |
| s 8(6)(a) | 191 | encoded | defs: s 8(6) |  |
| s 8(6)(b) | 192 | encoded | defs: s 8(6) |  |
| s 8(7) | 193 | fork | defs: s 8(7) | F17 |
| s 8(8) (opening words) | 194 | fork | defs: s 8(8) | F17 |
| s 8(8)(a) | 195 | encoded | defs: s 8(8) |  |
| s 8(8)(b) | 196 | encoded | defs: s 8(8) |  |
| s 8(8)(c) | 197 | encoded | defs: s 8(8) |  |
| s 8(8)(d) | 198 | encoded | defs: s 8(8) |  |
| s 8(8)(e) | 199-200 | encoded | defs: s 8(8) |  |
| s 9 heading: Inference of legislative character | 201 | inert | not operative |  |
| s 9(1) | 202-203 | encoded | defs: s 9(1) and (2) |  |
| s 9(2) | 204 | encoded | defs: s 9(2) |  |
| s 9(3) | 205-207 | encoded | defs: s 9(3) |  |
| s 10 heading: Instruments declared to be legislative instruments | 208 | inert | not operative |  |
| s 10(1) (opening words) | 209 | encoded | defs: s 10(1) |  |
| s 10(1)(a) | 210 | fork | defs: s 10(1) | F20 |
| s 10(1)(b) | 211 | encoded | defs: s 10(1) |  |
| s 10(1)(c) | 212 | encoded | defs: s 10(1) |  |
| s 10(1)(d) | 213-214 | encoded | defs: s 10(1) |  |
| s 10(2) (opening words) | 215 | encoded | defs: s 10(2) |  |
| s 10(2)(a) | 216 | encoded | defs: s 10(2) |  |
| s 10(2)(b) | 217 | encoded | defs: s 10(2) |  |
| s 11 heading: Definition of notifiable instrument | 218 | inert | not operative |  |
| s 11(1) (opening words) | 219-220 | encoded | defs: s 11(1) |  |
| s 11(1)(a) | 221 | encoded | defs: s 11(1) |  |
| s 11(1)(b) | 222-227 | encoded | defs: s 11(1) |  |
| s 11(2) (opening words) | 228 | encoded | defs: s 11(2) |  |
| s 11(2)(a) | 229 | encoded | defs: s 11(2) |  |
| s 11(2)(b) | 230 | fork | defs: s 11(2) | F20 |
| s 11(2)(c) | 231 | fork | defs: s 11(2) | F20 |
| s 11(2)(d) | 232-233 | fork | defs: s 11(2) | F20 |
| s 11(3) | 234-236 | encoded | defs: s 11(3) |  |
| s 11(4) | 237-238 | fork | defs: s 11(4) | F19 |
| s 12 heading: Commencement of legislative instruments and notifiabl... | 239 | inert | not operative |  |
| s 12(1) (opening words) | 240-241 | fork | instruments: s 12(1); time: s 12(1) | F07 |
| s 12(1)(a) | 242 | fork | instruments: s 12(1); time: s 12(1) | F07 |
| s 12(1)(b) | 243-244 | fork | instruments: s 12(1)(b) | F07 |
| s 12(1A) | 245-247 | fork | instruments: s 12(1A) | F19, F20 |
| s 12(2) (opening words) | 248-249 | fork | instruments: s 12(2) | F09, F14, F19 |
| s 12(2)(a) | 250 | fork | instruments: s 12(2) | F09 |
| s 12(2)(b) | 251 | fork | instruments: s 12(2) | F09 |
| s 12(4) | 252-253 | encoded | instruments: s 12(4) |  |
| s 12(5) | 254-255 | fork | instruments: s 12(5) | F20 |
| s 13 heading: Construction of legislative instruments and notifiabl... | 256 | inert | not operative |  |
| s 13(1) (opening words) | 257 | fork | instruments: s 13(1) | F19, F35 |
| s 13(1)(a) | 258 | fork | instruments: s 13(1) | F19, F35 |
| s 13(1)(b) | 259 | fork | instruments: s 13(1)(b) | F19, F35 |
| s 13(1)(c) | 260 | fork | instruments: s 13(1)(c) | F19, F35 |
| s 13(2) | 261 | fork | instruments: s 13(2) | F36 |
| s 13(3) (opening words) | 262, 265 | encoded | instruments: s 13(3) |  |
| s 13(3)(a) | 263 | encoded | instruments: s 13(3) |  |
| s 13(3)(b) | 264 | encoded | instruments: s 13(3) |  |
| s 13(4) | 266 | encoded | instruments: s 13(4) |  |
| s 13(5) | 267-268 | encoded | instruments: s 13(5) |  |
| s 14 heading: Prescribing matters by reference to other instruments | 269 | inert | not operative |  |
| s 14(1) (opening words) | 270 | fork | instruments: s 14(1) | F19 |
| s 14(1)(a) | 271-274 | fork | instruments: s 14(1) | F19 |
| s 14(1)(b) | 275-277 | fork | instruments: s 14(1) | F19 |
| s 14(2) | 278 | fork | instruments: s 14(2) | F09, F19, F31 |
| s 14(3) (opening words) | 279 | encoded | instruments: s 14(3) |  |
| s 14(3)(a) | 280 | encoded | instruments: s 14(3) |  |
| s 14(3)(b) | 281-282 | encoded | instruments: s 14(3) |  |
| s 14(4) | 283-285 | fork | instruments: s 14(4); s 14(1); s 14(2) | F30 |
| Chapter 2 heading: Registration of Acts, legislative instruments an... | 286 | inert | not operative |  |
| Part 1 heading: The Federal Register of Legislation | 287 | inert | not operative |  |
| Division 1 heading: Simplified outline of this Part | 288 | inert | not operative |  |
| s 15 heading: Simplified outline of this Part | 289 | inert | not operative |  |
| s 15 | 290-296 | inert | not operative |  |
| Division 2 heading: Federal Register of Legislation | 297 | inert | not operative |  |
| s 15A heading: Federal Register of Legislation—establishment and ma... | 298 | inert | not operative |  |
| s 15A(1) | 299-304 | encoded | register: s 15A(1) |  |
| s 15A(2) (opening words) | 305 | fork | register: s 15A(2) | F09 |
| s 15A(2)(a) | 306 | fork | register: s 15A(2) | F09 |
| s 15A(2)(b) | 307 | fork | register: s 15A(2) | F09 |
| s 15A(2)(c) | 308 | fork | register: s 15A(2) | F09 |
| s 15A(2)(d) | 309 | fork | register: s 15A(2) | F09 |
| s 15A(2)(e) | 310 | fork | register: s 15A(2) | F09 |
| s 15A(3) (opening words) | 311 | encoded | register: s 15A(3) |  |
| s 15A(3)(a) | 312 | fork | register: s 15A(3) | F20 |
| s 15A(3)(b) | 313 | fork | register: s 15A(3) | F20 |
| s 15A(3)(c) | 314 | encoded | register: s 15A(3) |  |
| s 15A(3)(d) | 315 | fork | register: s 15A(3) | F20 |
| s 15A(3)(e) | 316 | encoded | register: s 15A(3) |  |
| s 15A(4) | 317 | encoded | register: s 15A(4) |  |
| s 15A(5) | 318 | encoded | register: s 15A(5) |  |
| s 15B heading: Federal Register of Legislation—complete record of r... | 319 | inert | not operative |  |
| s 15B | 320-321 | encoded | register: s 15B |  |
| s 15C heading: Federal Register of Legislation—access to registered... | 322 | inert | not operative |  |
| s 15C | 323 | fork | register: s 15C | F09 |
| s 15D heading: Federal Register of Legislation—rectification of Reg... | 324 | inert | not operative |  |
| s 15D(1) (opening words) | 325 | fork | register: s 15D(1) | F09 |
| s 15D(1)(a) | 326 | fork | register: s 15D(1) | F09 |
| s 15D(1)(b) and the Note to s 15D(1) | 327-333 | fork | register: s 15D(1) | F09 |
| s 15D(2) | 334 | fork | register: s 15D(2) | F09 |
| s 15D(3) (opening words) | 335 | fork | register: s 15D(3) | F09 |
| s 15D(3)(a) | 336 | fork | register: s 15D(3) | F09 |
| s 15D(3)(b) | 337 | fork | register: s 15D(3)(b) | F09 |
| s 15D(4) | 338-340 | fork | register: s 15D(4) | F09 |
| s 15DA heading: Requirement for re-tabling and new disallowance per... | 341 | inert | not operative |  |
| s 15DA(1) (opening words) | 342 | encoded | register: s 15DA(1) |  |
| s 15DA(1)(a) | 343 | encoded | register: s 15DA(1) |  |
| s 15DA(1)(b) | 344 | encoded | register: s 15DA(1) |  |
| s 15DA(1)(c) | 345 | encoded | register: s 15DA(1) |  |
| s 15DA(2) | 346-348 | fork | register: s 15DA(2); time: s 15DA(2) | F03, F09 |
| s 15DA(3) (opening words) | 349-350 | encoded | register: s 15DA(3) |  |
| s 15DA(3)(a) | 351 | fork | register: s 15DA(3)(a) | F19 |
| s 15DA(3)(b) | 352 | fork | register: s 15DA(3)(b) | F40 |
| s 15DA(3)(c) | 353 | encoded | register: s 15DA(3)(c); time: s 15DA(3)(c) |  |
| s 15DA(3)(d) | 354 | encoded | register: s 15DA(3)(d) |  |
| s 15DA(3)(e) | 355-359 | fork | register: s 15DA(3)(e); time: s 15DA(3)(e) | F32 |
| s 15DA(3)(f) | 360 | encoded | register: s 15DA(3)(f) |  |
| s 15DA(4) | 361 | encoded | register: s 15DA(4) |  |
| s 15DA(5) | 362-363 | fork | register: s 15DA(5) | F19 |
| s 15E heading: Federal Register of Legislation—keeping the Register | 364 | inert | not operative |  |
| s 15E (opening words) | 365 | inert | machinery |  |
| s 15E(a) | 366 | inert | machinery |  |
| s 15E(b) | 367 | inert | machinery |  |
| s 15E(c) | 368 | inert | machinery |  |
| s 15E(d) | 369 | inert | machinery |  |
| s 15E(e) | 370 | inert | machinery |  |
| Division 3 heading: Registration on Federal Register of Legislation | 371 | inert | not operative |  |
| s 15F heading: Registration of Acts | 372 | inert | not operative |  |
| s 15F | 373 | fork | register: s 15F | F09 |
| s 15G heading: Lodgement of legislative instruments and notifiable ... | 374 | inert | not operative |  |
| s 15G(1) | 375-376 | fork | register: s 15G(1) | F09 |
| s 15G(2) | 377 | fork | register: s 15G(2) | F09 |
| s 15G(3) | 378-379 | fork | register: s 15G(3) | F20 |
| s 15G(4) (opening words) | 380-381 | fork | register: s 15G(4) | F09 |
| s 15G(4)(a) | 382 | fork | register: s 15G(4) | F09 |
| s 15G(4)(b) | 383-384 | fork | register: s 15G(4) | F09 |
| s 15G(5) | 385-386 | encoded | register: s 15G(5) |  |
| s 15H heading: Registration of legislative instruments and notifiab... | 387 | inert | not operative |  |
| s 15H(1) (opening words) | 388 | fork | register: s 15H(1) | F09, F19 |
| s 15H(1)(a) | 389 | fork | register: s 15H(1) | F09, F19 |
| s 15H(1)(b) | 390 | fork | register: s 15H(1) | F09, F19 |
| s 15H(2) | 391 | fork | register: s 15H(2) | F09, F19 |
| s 15H(3) (opening words) | 392 | fork | register: s 15H(3) | F09, F38 |
| s 15H(3)(a) | 393-395 | fork | register: s 15H(3) | F09 |
| s 15H(3)(b) | 396 | fork | register: s 15H(3) | F09 |
| s 15H(4) | 397 | fork | register: s 15H(4) | F09 |
| s 15J heading: Explanatory statements | 398 | inert | not operative |  |
| s 15J(1) (opening words) | 399-400 | encoded | register: s 15J(1) |  |
| s 15J(1)(a) | 401 | encoded | register: s 15J(1) |  |
| s 15J(1)(b) | 402-404 | encoded | register: s 15J(1) |  |
| s 15J(1)(c) | 405-407 | encoded | register: s 15J(1) |  |
| s 15J(2) (opening words) | 408-409 | encoded | register: s 15J(2) |  |
| s 15J(2)(a) | 410 | encoded | register: s 15J(2) |  |
| s 15J(2)(b) | 411 | encoded | register: s 15J(2) |  |
| s 15J(2)(c) | 412 | encoded | register: s 15J(2) |  |
| s 15J(2)(d) | 413 | encoded | register: s 15J(2) |  |
| s 15J(2)(e) | 414 | encoded | register: s 15J(2) |  |
| s 15J(2)(f) | 415 | encoded | register: s 15J(2) |  |
| s 15J(2)(g) | 416 | encoded | register: s 15J(2) |  |
| s 15J(3) (opening words) | 417-418 | encoded | register: s 15J(3) |  |
| s 15J(3)(a) | 419 | encoded | register: s 15J(3) |  |
| s 15J(3)(b) | 420 | encoded | register: s 15J(3) |  |
| s 15J(4) | 421-422 | encoded | register: s 15J(4) |  |
| s 15K heading: Registration—enforceability of legislative instruments | 423 | inert | not operative |  |
| s 15K(1) | 424 | fork | register: s 15K(1) | F09, F19 |
| s 15K(2) | 425 | encoded | register: s 15K(2) |  |
| s 15L heading: Events affecting the currency or accuracy of the Reg... | 426 | inert | not operative |  |
| s 15L(1) (opening words) | 427 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(1)(a) | 428 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(1)(b) | 429 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(1)(c) | 430 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(1)(d) | 431 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(1)(e) | 432-434 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(1)(f) and the Example to s 15L(1) | 435-436 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(2) (opening words) | 437 | fork | register: s 15L(1) and (2) | F09, F19 |
| s 15L(2)(a) | 438 | fork | register: s 15L(1) and (2) | F09, F19 |
| s 15L(2)(b) | 439 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(2)(c) | 440-442 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(2)(d) | 443-445 | fork | register: s 15L(1) and (2) | F09 |
| s 15L(2)(e) | 446 | fork | register: s 15L(1) and (2) | F09 |
| s 15M heading: Rules for lodgement and registration | 447 | inert | not operative |  |
| s 15M (opening words) | 448 | inert | machinery |  |
| s 15M(a) | 449-454 | inert | machinery |  |
| s 15M(b) | 455-459 | inert | machinery |  |
| s 15M(c) | 460 | inert | machinery |  |
| s 15M(d) | 461 | inert | machinery |  |
| s 15M(e) | 462 | inert | machinery |  |
| s 15M(f) | 463 | inert | machinery |  |
| s 15M(g) | 464 | inert | machinery |  |
| s 15M(h) | 465 | inert | machinery |  |
| Part 2 heading: Compilations | 466 | inert | not operative |  |
| Division 1 heading: Simplified outline of this Part | 467 | inert | not operative |  |
| s 15N heading: Simplified outline of this Part | 468 | inert | not operative |  |
| s 15N | 469-472 | inert | not operative |  |
| Division 2 heading: Registration of compilations | 473 | inert | not operative |  |
| s 15P heading: Registered compilations—information requirements | 474 | inert | not operative |  |
| s 15P(1) (opening words) | 475 | encoded | compilations: s 15P(1) and (2) |  |
| s 15P(1)(a) | 476 | encoded | compilations: s 15P(1) and (2) |  |
| s 15P(1)(b) | 477 | encoded | compilations: s 15P(1) and (2) |  |
| s 15P(1)(c) | 478 | encoded | compilations: s 15P(1) and (2) |  |
| s 15P(1)(d) | 479 | encoded | compilations: s 15P(1) and (2) |  |
| s 15P(1)(e) | 480 | encoded | compilations: s 15P(1) and (2) |  |
| s 15P(2) (opening words) | 481 | encoded | compilations: s 15P(1) and (2) |  |
| s 15P(2)(a) | 482 | encoded | compilations: s 15P(1) and (2) |  |
| s 15P(2)(b) | 483 | encoded | compilations: s 15P(1) and (2) |  |
| s 15Q heading: Definitions of required compilation event and discre... | 484 | inert | not operative |  |
| s 15Q(1) (opening words) | 485-486 | fork | compilations: s 15Q(1) | F12 |
| s 15Q(1)(a) | 487 | encoded | compilations: s 15Q(1) |  |
| s 15Q(1)(b) | 488-490 | encoded | compilations: s 15Q(1) |  |
| s 15Q(1)(c) | 491 | fork | compilations: s 15Q(1) | F20 |
| s 15Q(1)(d) | 492 | encoded | compilations: s 15Q(1) |  |
| s 15Q(2) (opening words) | 493 | fork | compilations: s 15Q(2) | F12 |
| s 15Q(2)(a) | 494 | encoded | compilations: s 15Q(2) |  |
| s 15Q(2)(b) | 495 | encoded | compilations: s 15Q(2) |  |
| s 15Q(2)(c) | 496 | encoded | compilations: s 15Q(2) |  |
| s 15Q(2)(d) | 497 | encoded | compilations: s 15Q(2) |  |
| s 15Q(2)(e) | 498 | encoded | compilations: s 15Q(2) |  |
| s 15Q(2)(f) | 499 | encoded | compilations: s 15Q(2) |  |
| s 15Q(2)(g) | 500 | encoded | compilations: s 15Q(2) |  |
| s 15Q(2)(h) and the Note to s 15Q(2) | 501-502 | encoded | compilations: s 15Q(2) |  |
| s 15Q(3) | 503-504 | encoded | compilations: s 15Q(3) |  |
| s 15Q(4) | 505 | encoded | compilations: s 15Q(4) |  |
| s 15R heading: Lodgement of compilations of instruments—required co... | 506 | inert | not operative |  |
| s 15R(1) | 507-508 | fork | compilations: s 15R(1) and (2) | F09, F19 |
| s 15R(2) | 509-510 | encoded | compilations: s 15R(2) |  |
| s 15R(3) | 511-512 | fork | compilations: s 15R(3); time: s 15R(3) | F01, F13, F33 |
| s 15R(4) | 513-515 | encoded | compilations: s 15R(4) |  |
| s 15S heading: Lodgement of compilations of instruments—discretiona... | 516 | inert | not operative |  |
| s 15S(1) | 517-518 | encoded | compilations: s 15S(1) |  |
| s 15S(2) | 519-520 | fork | compilations: s 15S(2) | F09 |
| s 15S(3) | 521-522 | fork | compilations: s 15S(3) | F09 |
| s 15T heading: Registration of compilations | 523 | inert | not operative |  |
| s 15T(1) | 524-525 | fork | compilations: s 15T(1) | F09, F19 |
| s 15T(2) (opening words) | 526-527 | fork | compilations: s 15T(2); compilations: s 15T(2)(a) and (b); time: s 15T(2)(a) | F01, F09, F19, F34 |
| s 15T(2)(a) | 528 | fork | compilations: s 15T(2); compilations: s 15T(2)(a) and (b); time: s 15T(2)(a) | F01, F09 |
| s 15T(2)(b) | 529 | fork | compilations: s 15T(2); compilations: s 15T(2)(a) and (b); time: s 15T(2)(a) | F09 |
| s 15T(3) | 530 | fork | compilations: s 15T(3) | F09, F19 |
| s 15T(4) | 531-532 | fork | compilations: s 15T(4) | F10 |
| s 15T(5) (opening words) | 533 | fork | compilations: s 15T(5) | F09 |
| s 15T(5)(a) | 534 | fork | compilations: s 15T(5); compilations: s 15T(5)(a) and (b) | F09 |
| s 15T(5)(b) | 535 | fork | compilations: s 15T(5); compilations: s 15T(5)(a) and (b) | F09 |
| s 15T(6) | 536-537 | encoded | compilations: s 15T(6) |  |
| s 15T(7) (opening words) | 538-539 | fork | compilations: s 15T(7) | F09 |
| s 15T(7)(a) | 540 | fork | compilations: s 15T(7) | F09 |
| s 15T(7)(b) | 541 | fork | compilations: s 15T(7) | F09 |
| s 15U heading: Compilations—rules | 542 | inert | not operative |  |
| s 15U (opening words) | 543 | inert | machinery |  |
| s 15U(a) | 544 | inert | machinery |  |
| s 15U(b) | 545 | inert | machinery |  |
| s 15U(c) | 546 | inert | machinery |  |
| s 15U(d) | 547-552 | inert | machinery |  |
| s 15U(e) | 553 | inert | machinery |  |
| s 15U(f) | 554 | inert | machinery |  |
| s 15U(g) | 555 | inert | machinery |  |
| s 15U(h) | 556 | inert | machinery |  |
| s 15U(i) | 557 | inert | machinery |  |
| Division 3 heading: Editorial changes and other changes | 558 | inert | not operative |  |
| s 15V heading: Power to make editorial changes and other changes | 559 | inert | not operative |  |
| s 15V(1) | 560-563 | encoded | compilations: s 15V(1) and (2) |  |
| s 15V(2) (opening words) | 564 | encoded | compilations: s 15V(1) and (2) |  |
| s 15V(2)(a) | 565 | encoded | compilations: s 15V(1) and (2) |  |
| s 15V(2)(b) | 566 | encoded | compilations: s 15V(1) and (2) |  |
| s 15V(3) | 567-568 | encoded | compilations: s 15V(3) and (4) |  |
| s 15V(4) | 569 | encoded | compilations: s 15V(3) and (4) |  |
| s 15V(5) (opening words) | 570-571 | encoded | compilations: s 15V(5) |  |
| s 15V(5)(a) | 572 | encoded | compilations: s 15V(5) |  |
| s 15V(5)(b) | 573 | encoded | compilations: s 15V(5) |  |
| s 15V(5)(c) | 574 | encoded | compilations: s 15V(5) |  |
| s 15V(5)(d) | 575-576 | encoded | compilations: s 15V(5) |  |
| s 15V(6) | 577-578 | fork | compilations: s 15V(6) and (7) | F09 |
| s 15V(7) | 579-580 | fork | compilations: s 15V(6) and (7) | F09 |
| s 15W heading: Editorial changes treated in the same way as amendme... | 581 | inert | not operative |  |
| s 15W (opening words) | 582 | encoded | compilations: s 15W |  |
| s 15W(a) | 583 | encoded | compilations: s 15W |  |
| s 15W(b) | 584 | encoded | compilations: s 15W(b) |  |
| s 15X heading: Definition of editorial change | 585 | inert | not operative |  |
| s 15X(1) | 586-587 | inert | not operative |  |
| s 15X(2) (opening words) | 588 | fork | compilations: s 15X(2) | F12 |
| s 15X(2)(a) | 589 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(b) | 590-592 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(c) | 593 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(d) | 594 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(e) | 595 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(f) | 596 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(g) | 597-598 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(h) | 599 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(i) | 600 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(j) | 601 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(k) | 602 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(l) | 603-609 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(m) | 610 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(n) | 611-612 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(o) | 613 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(p) | 614 | encoded | compilations: s 15X(2) |  |
| s 15X(2)(q) | 615 | encoded | compilations: s 15X(2) |  |
| s 15X(3) (opening words) | 616 | encoded | compilations: s 15X(3) |  |
| s 15X(3)(a) | 617 | encoded | compilations: s 15X(3) |  |
| s 15X(3)(b) | 618 | encoded | compilations: s 15X(3) |  |
| s 15X(3)(c) | 619 | encoded | compilations: s 15X(3) |  |
| s 15X(4) (opening words) | 620 | encoded | compilations: s 15X(4) |  |
| s 15X(4)(a) | 621 | encoded | compilations: s 15X(4) |  |
| s 15X(4)(b) | 622 | encoded | compilations: s 15X(4) |  |
| s 15X(4)(c) | 623 | encoded | compilations: s 15X(4) |  |
| s 15X(4)(d) | 624 | encoded | compilations: s 15X(4) |  |
| s 15X(4)(e) | 625 | encoded | compilations: s 15X(4) |  |
| s 15X(4)(f) | 626 | encoded | compilations: s 15X(4) |  |
| Part 3 heading: Authorised versions and judicial notice | 627 | inert | not operative |  |
| Division 1 heading: Introduction | 628 | inert | not operative |  |
| s 15Y heading: Simplified outline of this Part | 629 | inert | not operative |  |
| s 15Y | 630 | inert | not operative |  |
| s 15Z heading: Scope of this Part | 631 | inert | not operative |  |
| s 15Z (opening words) | 632 | encoded | authorised: s 15Z |  |
| s 15Z(a) | 633 | encoded | authorised: s 15Z |  |
| s 15Z(b) | 634 | encoded | authorised: s 15Z |  |
| s 15Z(c) | 635 | encoded | authorised: s 15Z |  |
| s 15Z(d) | 636 | encoded | authorised: s 15Z |  |
| Division 2 heading: Authorised versions and judicial notice | 637 | inert | not operative |  |
| s 15ZA heading: Authorised versions | 638 | inert | not operative |  |
| s 15ZA(1) (opening words) | 639-640 | fork | authorised: s 15ZA(1); authorised: s 15ZA(1) to (4) | F11 |
| s 15ZA(1)(a) | 641 | encoded | authorised: s 15ZA(1); authorised: s 15ZA(1) to (4) |  |
| s 15ZA(1)(b) | 642-645 | encoded | authorised: s 15ZA(1); authorised: s 15ZA(1) to (4) |  |
| s 15ZA(2) (opening words) | 646 | fork | authorised: s 15ZA(2); authorised: s 15ZA(1) to (4) | F11 |
| s 15ZA(2)(a) | 647 | encoded | authorised: s 15ZA(2); authorised: s 15ZA(1) to (4) |  |
| s 15ZA(2)(b) | 648-649 | encoded | authorised: s 15ZA(2); authorised: s 15ZA(1) to (4) |  |
| s 15ZA(3) | 650-651 | fork | authorised: s 15ZA(3) | F11 |
| s 15ZA(4) | 652 | fork | authorised: s 15ZA(4) | F11 |
| s 15ZA(5) (opening words) | 653-654 | fork | authorised: s 15ZA(5) | F19 |
| s 15ZA(5)(a) | 655 | encoded | authorised: s 15ZA(5) |  |
| s 15ZA(5)(b) | 656 | encoded | authorised: s 15ZA(5) |  |
| s 15ZA(5)(c) | 657-659 | fork | authorised: s 15ZA(5) | F39 |
| s 15ZA(5)(d) | 660 | fork | authorised: s 15ZA(5) | F39 |
| s 15ZA(5)(e) | 661 | fork | authorised: s 15ZA(5) | F39 |
| s 15ZA(5)(f) | 662 | encoded | authorised: s 15ZA(5) |  |
| s 15ZA(5)(g) | 663 | encoded | authorised: s 15ZA(5) |  |
| s 15ZA(5)(h) | 664 | encoded | authorised: s 15ZA(5) |  |
| s 15ZA(6) (opening words) | 665-666 | encoded | authorised: s 15ZA(6) |  |
| s 15ZA(6)(a) | 667 | encoded | authorised: s 15ZA(6) |  |
| s 15ZA(6)(b) | 668 | encoded | authorised: s 15ZA(6) |  |
| s 15ZA(6)(c) | 669 | encoded | authorised: s 15ZA(6) |  |
| s 15ZB heading: Judicial notice | 670 | inert | not operative |  |
| s 15ZB(1) (opening words) | 671 | fork | authorised: s 15ZB(1) | F09, F20 |
| s 15ZB(1)(a) | 672 | fork | authorised: s 15ZB(1) | F09 |
| s 15ZB(1)(b) | 673 | fork | authorised: s 15ZB(1) | F09 |
| s 15ZB(1)(c) | 674 | fork | authorised: s 15ZB(1) | F09 |
| s 15ZB(1)(d) | 675 | fork | authorised: s 15ZB(1) | F09 |
| s 15ZB(1)(e) | 676 | fork | authorised: s 15ZB(1) | F09 |
| s 15ZB(1)(f) | 677 | fork | authorised: s 15ZB(1) | F09 |
| s 15ZB(1)(g) | 678 | fork | authorised: s 15ZB(1) | F09 |
| s 15ZB(1)(h) | 679 | fork | authorised: s 15ZB(1) | F09 |
| s 15ZB(2) | 680 | encoded | authorised: s 15ZB(2) |  |
| s 15ZB(3) | 681 | fork | authorised: s 15ZB(3) | F09 |
| s 15ZB(4) | 682 | encoded | authorised: s 15ZB(4) |  |
| s 15ZB(5) | 683 | encoded | authorised: s 15ZB(5) |  |
| Chapter 3 heading: Legislative instruments and notifiable instruments | 684 | inert | not operative |  |
| Part 1 heading: Drafting standards and consultation | 685 | inert | not operative |  |
| s 15ZC heading: Simplified outline of this Part | 686 | inert | not operative |  |
| s 15ZC | 687-688 | inert | not operative |  |
| s 16 heading: Measures to achieve high drafting standards for legis... | 689 | inert | not operative |  |
| s 16(1) | 690 | encoded | drafting: s 16(1) |  |
| s 16(2) (opening words) | 691 | encoded | drafting: s 16(2) |  |
| s 16(2)(a) | 692 | encoded | drafting: s 16(2) |  |
| s 16(2)(b) | 693 | encoded | drafting: s 16(2) |  |
| s 16(2)(c) | 694 | encoded | drafting: s 16(2) |  |
| s 16(2)(d) | 695 | encoded | drafting: s 16(2) |  |
| s 16(2)(e) | 696 | encoded | drafting: s 16(2) |  |
| s 16(2)(f) | 697 | encoded | drafting: s 16(2) |  |
| s 16(3) (opening words) | 698 | encoded | drafting: s 16(3) |  |
| s 16(3)(a) | 699 | encoded | drafting: s 16(3) |  |
| s 16(3)(b) | 700 | encoded | drafting: s 16(3)(b) |  |
| s 16(3)(c) | 701 | encoded | drafting: s 16(3)(c) |  |
| s 17 heading: Rule-makers should consult before making legislative ... | 702 | inert | not operative |  |
| s 17(1) (opening words) | 703 | fork | drafting: s 17(1) | F09 |
| s 17(1)(a) | 704 | fork | drafting: s 17(1) | F09 |
| s 17(1)(b) | 705 | fork | drafting: s 17(1) | F09 |
| s 17(2) (opening words) | 706 | encoded | drafting: s 17(2) |  |
| s 17(2)(a) | 707 | encoded | drafting: s 17(2) |  |
| s 17(2)(b) | 708 | encoded | drafting: s 17(2) |  |
| s 17(3) | 709-710 | encoded | drafting: s 17(3) |  |
| s 19 heading: Consequence of failure to consult | 711 | inert | not operative |  |
| s 19 | 712 | encoded | drafting: s 19 |  |
| Part 2 heading: Parliamentary scrutiny of legislative instruments | 713 | inert | not operative |  |
| s 36 heading: Simplified outline of this Part | 714 | inert | not operative |  |
| s 36 | 715-716 | inert | not operative |  |
| s 37 heading: The purpose of the Part | 717 | inert | not operative |  |
| s 37 | 718-719 | inert | not operative |  |
| s 38 heading: Tabling of legislative instruments | 720 | inert | not operative |  |
| s 38(1) | 721 | fork | scrutiny: s 38(1); time: s 38(1) | F03, F09 |
| s 38(3) | 722 | fork | scrutiny: s 38(3) | F05, F06 |
| s 39 heading: Tabling of explanatory statements | 723 | inert | not operative |  |
| s 39(1) | 724 | fork | scrutiny: s 39(1) | F09 |
| s 39(2) (opening words) | 725 | fork | scrutiny: s 39(2) | F03, F09 |
| s 39(2)(a) | 726-728 | fork | scrutiny: s 39(2); scrutiny: s 39(2)(a)(ii) and (b) | F09 |
| s 39(2)(b) | 729 | fork | scrutiny: s 39(2); scrutiny: s 39(2)(a)(ii) and (b) | F09 |
| s 39(3) | 730 | fork | scrutiny: s 39(3) | F09 |
| s 39(4) (opening words) | 731 | encoded | scrutiny: s 39(4) |  |
| s 39(4)(a) | 732 | encoded | scrutiny: s 39(4) |  |
| s 39(4)(b) | 733-734 | encoded | scrutiny: s 39(4) |  |
| s 40 heading: Regulations may specify manner of delivery of certain... | 735 | inert | not operative |  |
| s 40 | 736 | inert | machinery |  |
| s 41 heading: Incorporated material may be required to be made avai... | 737 | inert | not operative |  |
| s 41 (opening words) | 738 | encoded | scrutiny: s 41 |  |
| s 41(a) | 739 | encoded | scrutiny: s 41 |  |
| s 41(b) | 740 | encoded | scrutiny: s 41 |  |
| s 42 heading: Disallowance of legislative instruments | 741 | inert | not operative |  |
| s 42(1) (opening words) | 742, 745 | fork | scrutiny: s 42(1); time: s 42(1); time: s 42(1)(b) | F04, F37 |
| s 42(1)(a) | 743 | encoded | scrutiny: s 42(1); time: s 42(1); time: s 42(1)(b) |  |
| s 42(1)(b) | 744 | encoded | scrutiny: s 42(1); time: s 42(1); time: s 42(1)(b) |  |
| s 42(2) (opening words) | 746, 751 | fork | scrutiny: s 42(2) | F04, F37 |
| s 42(2)(a) | 747 | encoded | scrutiny: s 42(2) |  |
| s 42(2)(b) | 748-750 | encoded | scrutiny: s 42(2) |  |
| s 42(3) (opening words) | 752, 758 | fork | scrutiny: s 42(3) | F04, F37 |
| s 42(3)(a) | 753 | encoded | scrutiny: s 42(3) |  |
| s 42(3)(b) | 754 | encoded | scrutiny: s 42(3) |  |
| s 42(3)(c) | 755-757 | encoded | scrutiny: s 42(3) |  |
| s 44 heading: Legislative instruments that are not subject to disal... | 759 | inert | not operative |  |
| s 44(1) (opening words) | 760, 763 | fork | scrutiny: s 44(1) | F19 |
| s 44(1)(a) | 761 | encoded | scrutiny: s 44(1) |  |
| s 44(1)(b) | 762 | encoded | scrutiny: s 44(1) |  |
| s 44(2) (opening words) | 764 | encoded | scrutiny: s 44(2) |  |
| s 44(2)(a) | 765 | encoded | scrutiny: s 44(2) |  |
| s 44(2)(b) | 766 | encoded | scrutiny: s 44(2) |  |
| s 44(3) | 767 | encoded | scrutiny: s 44(3) |  |
| s 45 heading: Reviving a legislative instrument, law or provision | 768 | inert | not operative |  |
| s 45(2) (opening words) | 769, 772 | encoded | scrutiny: s 45(2) and (3) |  |
| s 45(2)(a) | 770 | encoded | scrutiny: s 45(2) and (3) |  |
| s 45(2)(b) | 771 | encoded | scrutiny: s 45(2) and (3) |  |
| s 45(3) | 773 | encoded | scrutiny: s 45(2) and (3) |  |
| s 46 heading: Legislative instruments not to be remade while requir... | 774 | inert | not operative |  |
| s 46(1) | 775 | fork | scrutiny: s 46(1) | F09, F19 |
| s 46(2) (opening words) | 776 | fork | time: s 46(2) | F01 |
| s 46(2)(a) | 777 | encoded | time: s 46(2) |  |
| s 46(2)(b) | 778 | encoded | time: s 46(2) |  |
| s 46(2)(c) | 779 | fork | time: s 46(2) | F05 |
| s 46(3) | 780 | encoded | scrutiny: s 46(3) |  |
| s 47 heading: Legislative instruments not to be remade while subjec... | 781 | inert | not operative |  |
| s 47(1) (opening words) | 782 | fork | scrutiny: s 47(1) | F09, F19 |
| s 47(1)(a) | 783 | fork | scrutiny: s 47(1) | F09 |
| s 47(1)(b) | 784 | fork | scrutiny: s 47(1) | F09 |
| s 47(1)(c) | 785 | fork | scrutiny: s 47(1) | F09 |
| s 47(1)(d) | 786 | fork | scrutiny: s 47(1) | F09 |
| s 47(2) (opening words) | 787 | fork | scrutiny: s 47(2) | F09, F19 |
| s 47(2)(a) | 788 | fork | scrutiny: s 47(2) | F09 |
| s 47(2)(b) | 789-790 | fork | scrutiny: s 47(2) | F09 |
| s 47(2)(c) | 791 | fork | scrutiny: s 47(2) | F09 |
| s 47(2)(d) | 792 | fork | scrutiny: s 47(2) | F09 |
| s 47(2)(e) | 793 | fork | scrutiny: s 47(2) | F09 |
| s 47(2)(f) | 794 | fork | scrutiny: s 47(2) | F09 |
| s 47(3) | 795 | encoded | scrutiny: s 47(3) |  |
| s 47(4) | 796 | encoded | scrutiny: s 47(4) |  |
| s 48 heading: Remaking disallowed legislative instruments | 797 | inert | not operative |  |
| s 48(1) | 798 | fork | time: s 48(1) | F02, F19 |
| s 48(2) | 799 | fork | scrutiny: s 48(2) | F19 |
| s 48(3) | 800 | encoded | scrutiny: s 48(3) |  |
| s 48(4) | 801 | encoded | scrutiny: s 48(4) |  |
| Part 3 heading: Repeal of spent legislative instruments, notifiable... | 802 | inert | not operative |  |
| Division 1A heading: Simplified outline of this Part | 803 | inert | not operative |  |
| s 48AA heading: Simplified outline of this Part | 804 | inert | not operative |  |
| s 48AA | 805-806 | inert | not operative |  |
| Division 1 heading: Automatic repeal | 807 | inert | not operative |  |
| Subdivision A heading: Repeal of amending and repealing instruments | 808 | inert | not operative |  |
| s 48A heading: Automatic repeal of amending and repealing instruments | 809 | inert | not operative |  |
| s 48A(1) | 810 | encoded | repeal: s 48A(1) |  |
| s 48A(1A) | 811 | encoded | repeal: s 48A(1A) |  |
| s 48A(2) (opening words) | 812-813 | fork | repeal: s 48A(2); time: s 48A(2) | F08, F19 |
| s 48A(2)(aa) | 814 | encoded | repeal: s 48A(2); time: s 48A(2) |  |
| s 48A(2)(a) | 815-817 | encoded | repeal: s 48A(2); time: s 48A(2) |  |
| s 48A(2)(b) | 818 | encoded | repeal: s 48A(2); time: s 48A(2) |  |
| s 48A(3) | 819-820 | encoded | repeal: s 48A(3) |  |
| Subdivision B heading: Repeal of commencement instruments | 821 | inert | not operative |  |
| s 48B heading: Automatic repeal of commencement instruments | 822 | inert | not operative |  |
| s 48B(1) (opening words) | 823 | encoded | repeal: s 48B(1) |  |
| s 48B(1)(a) | 824 | encoded | repeal: s 48B(1) |  |
| s 48B(1)(b) | 825 | encoded | repeal: s 48B(1) |  |
| s 48B(2) (opening words) | 826-827 | fork | repeal: s 48B(2); time: s 48B(2) | F08 |
| s 48B(2)(a) | 828-832 | encoded | repeal: s 48B(2); time: s 48B(2) |  |
| s 48B(2)(b) | 833 | encoded | repeal: s 48B(2); time: s 48B(2) |  |
| s 48B(3) | 834-835 | encoded | repeal: s 48B(3) |  |
| Subdivision C heading: Repeal of amending or repealing provisions o... | 836 | inert | not operative |  |
| s 48C heading: Automatic repeal of amending and repealing provisions | 837 | inert | not operative |  |
| s 48C(1) (opening words) | 838 | encoded | repeal: s 48C(1) |  |
| s 48C(1)(a) | 839 | encoded | repeal: s 48C(1) |  |
| s 48C(1)(b) | 840-842 | encoded | repeal: s 48C(1) |  |
| s 48C(2) (opening words) | 843-844 | fork | repeal: s 48C(2); time: s 48C(2) | F08, F19 |
| s 48C(2)(aa) | 845 | encoded | repeal: s 48C(2); time: s 48C(2) |  |
| s 48C(2)(a) | 846-848 | fork | repeal: s 48C(2); time: s 48C(2) | F23 |
| s 48C(2)(b) | 849 | encoded | repeal: s 48C(2); time: s 48C(2) |  |
| s 48C(3) | 850-851 | encoded | repeal: s 48C(3) |  |
| s 48C(5) (opening words) | 852-853 | encoded | repeal: s 48C(5) |  |
| s 48C(5)(a) | 854 | encoded | repeal: s 48C(5) |  |
| s 48C(5)(b) | 855-856 | encoded | repeal: s 48C(5) |  |
| Subdivision D heading: Repeal of commencement provisions of instrum... | 857 | inert | not operative |  |
| s 48D heading: Automatic repeal of commencement provisions | 858 | inert | not operative |  |
| s 48D(1) (opening words) | 859 | fork | repeal: s 48D(1) | F20 |
| s 48D(1)(a) | 860 | encoded | repeal: s 48D(1) |  |
| s 48D(1)(b) | 861 | encoded | repeal: s 48D(1) |  |
| s 48D(1)(c) | 862 | encoded | repeal: s 48D(1) |  |
| s 48D(2) (opening words) | 863-864 | fork | repeal: s 48D(2); time: s 48D(2) | F08, F19 |
| s 48D(2)(aa) | 865 | encoded | repeal: s 48D(2); time: s 48D(2) |  |
| s 48D(2)(a) | 866-870 | fork | repeal: s 48D(2); time: s 48D(2) | F23 |
| s 48D(2)(b) | 871 | encoded | repeal: s 48D(2); time: s 48D(2) |  |
| s 48D(3) | 872-873 | encoded | repeal: s 48D(3) |  |
| Division 2 heading: Repeal by regulations | 874 | inert | not operative |  |
| s 48E heading: Regulations may repeal instruments or provisions no ... | 875 | inert | not operative |  |
| s 48E(1) | 876 | fork | repeal: s 48E(1) | F24 |
| s 48E(2) | 877 | fork | repeal: s 48E(2) | F09 |
| Part 4 heading: Sunsetting of legislative instruments | 878 | inert | not operative |  |
| s 48F heading: Simplified outline of this Part | 879 | inert | not operative |  |
| s 48F | 880-884 | inert | not operative |  |
| s 49 heading: The purpose of the Part | 885 | inert | not operative |  |
| s 49 | 886-887 | inert | not operative |  |
| s 50 heading: Sunsetting | 888 | inert | not operative |  |
| s 50(1) | 889 | fork | sunset: s 50(1); time: s 50(1) | F02, F19 |
| s 50(2) | 890-893 | fork | sunset: s 50(2); time: s 50(2) | F16 |
| s 50(2) table, item 1 | 894-896 | encoded | time: s 50(2) |  |
| s 50(2) table, item 2 | 897-899 | encoded | time: s 50(2) |  |
| s 50(2) table, item 3 | 900-902 | encoded | time: s 50(2) |  |
| s 50(2) table, item 4 | 903-905 | encoded | time: s 50(2) |  |
| s 50(2) table, item 5 | 906-908 | encoded | time: s 50(2) |  |
| s 50(2) table, item 6 | 909-911 | encoded | time: s 50(2) |  |
| s 50(2) table, item 7 | 912-914 | encoded | time: s 50(2) |  |
| s 50(2) table, item 8 | 915-917 | encoded | time: s 50(2) |  |
| s 50(2) table, item 9 | 918-920 | encoded | time: s 50(2) |  |
| s 50(2) table, item 10 | 921-923 | encoded | time: s 50(2) |  |
| s 50(2) table, item 11 | 924-926 | encoded | time: s 50(2) |  |
| s 50(3) | 927-929 | encoded | sunset: s 50(3) |  |
| s 51 heading: Attorney-General may defer sunsetting in certain circ... | 930 | inert | not operative |  |
| s 51(1) (opening words) | 931 | encoded | sunset: s 51(1); time: s 51(1)(b) to (d) |  |
| s 51(1)(a) | 932 | encoded | sunset: s 51(1); time: s 51(1)(b) to (d) |  |
| s 51(1)(b) | 933-937 | encoded | sunset: s 51(1); time: s 51(1)(b) to (d) |  |
| s 51(1)(c) | 938 | fork | time: s 51(1)(c) | F15 |
| s 51(1)(d) | 939 | fork | sunset: s 51(1)(d) | F19 |
| s 51(3) | 940 | encoded | sunset: s 51(3) |  |
| s 51(4) | 941 | encoded | sunset: s 51(4); time: s 51(4) |  |
| s 51(5) | 942 | fork | sunset: s 51(5) | F09 |
| s 51A heading: Attorney-General may align sunsetting of instruments... | 943 | inert | not operative |  |
| s 51A(1) (opening words) | 944 | encoded | sunset: s 51A(1) |  |
| s 51A(1)(a) | 945-947 | encoded | sunset: s 51A(1) |  |
| s 51A(1)(b) | 948 | encoded | sunset: s 51A(1) |  |
| s 51A(2) (opening words) | 949 | encoded | sunset: s 51A(2); time: s 51A(2) |  |
| s 51A(2)(a) | 950 | encoded | sunset: s 51A(2); time: s 51A(2) |  |
| s 51A(2)(b) | 951 | fork | sunset: s 51A(2); time: s 51A(2) | F15 |
| s 51A(2)(c) | 952 | fork | sunset: s 51A(2); time: s 51A(2) | F15 |
| s 51A(3) | 953 | encoded | sunset: s 51A(3) |  |
| s 51A(4) | 954 | fork | sunset: s 51A(4) | F09 |
| s 52 heading: Attorney-General must lay lists of instruments due fo... | 955 | inert | not operative |  |
| s 52(1) | 956-958 | fork | time: s 52(1) | F18 |
| s 52(2) | 959 | encoded | sunset: s 52(2) |  |
| s 52(3) | 960 | fork | sunset: s 52(3) | F09 |
| s 52(4) | 961 | fork | sunset: s 52(4) | F09 |
| s 53 heading: Resolution that instrument continue in force | 962 | inert | not operative |  |
| s 53(1) (opening words) | 963 | encoded | sunset: s 53(1) |  |
| s 53(1)(a) | 964-966 | encoded | sunset: s 53(1) |  |
| s 53(1)(b) | 967 | encoded | sunset: s 53(1) |  |
| s 53(2) (opening words) | 968 | encoded | sunset: s 53(2); time: s 53(2)(a) |  |
| s 53(2)(a) | 969 | encoded | sunset: s 53(2); time: s 53(2)(a) |  |
| s 53(2)(b) | 970-971 | encoded | sunset: s 53(2)(b); sunset: s 53 Note (both halves of the Note) |  |
| s 54 heading: Instruments to which this Part does not apply | 972 | inert | not operative |  |
| s 54(1) (opening words) | 973 | encoded | sunset: s 54(1) |  |
| s 54(1)(a) | 974 | encoded | sunset: s 54(1) |  |
| s 54(1)(b) | 975 | encoded | sunset: s 54(1) |  |
| s 54(2) (opening words) | 976 | encoded | sunset: s 54(2) |  |
| s 54(2)(a) | 977 | encoded | sunset: s 54(2) |  |
| s 54(2)(b) | 978 | encoded | sunset: s 54(2) |  |
| s 54(2)(c) | 979-984 | encoded | sunset: s 54(2) |  |
| s 54(3) | 985 | encoded | sunset: s 54(3) |  |
| Chapter 4 Miscellaneous, sections 55 to 62 | 986-1053 | out of scope | Chapter 4 Miscellaneous, sections 55 to 62 (lines 986 to 1053) |  |
| Endnotes (about the endnotes, abbreviation key, legislation history... | 1054-1646 | out of scope | Endnotes (line 1054 to the end) |  |

## Fork register

A fork is a place where the text can be read more than one way, or says nothing, and one answer was taken.
Each line gives the provision, the function, the answer taken and the other reading; every one is for the human reviewer to overrule.

| id | question | provisions | the words | answer taken | other reading | function |
|---|---|---|---|---|---|---|
| F01 | Counting "N days after" an event | s 15R(3) (line 512), s 15T(2) (527-529), s 46(2) (776) | "within 28 days after the event occurs"; "ending at the end of 7 days after" the day of laying. | The days after E are E+1 to E+N; the day E is not counted; "within" includes the last day E+N. | Count E as day 1, so that the last day is E+N-1. | lga-time: `the last day of a period of days after an event` |
| F02 | A month or year count whose target month has no such day | s 48(1) (798), s 50(1) (889) | "within 6 months after the day of disallowance"; "the first 1 April or 1 October falling on or after the tenth anniversary of registration". | The same day number in the later month or year; where there is none (6 months after 31 August; the tenth anniversary of 29 February) the function reads the period both ways (the last day of the month, and the first day of the next) and answers where the two readings agree: for a disallowance on 31 August 2025 s 48(1) answers every day except 1 March 2026 (the 6 months end on 28 February on one reading and on 1 March on the other), for which it answers NOTHING unless the relevant House has approved by resolution the making of the instrument, when it answers JUST FALSE (on either reading of the six months the instrument is not barred, section 48(2)); s 50(1) answers when reading the day back to the 28th and forward to 1 March give the same 1 April or 1 October (they do, for 29 February). | Clamp to the last day of the month (as the date library does), or roll forward to the 1st. | lga-time: `the day with the same day number a number of months after a day`, `s 50(1): the day a legislative instrument is repealed by sunsetting` |
| F03 | Counting "within N sitting days of that House after" an event | s 38(1) (721), s 39(2) (725-729), s 15DA(2) (347) | "within 6 sitting days of that House after the registration of the instrument". | The sitting days strictly after the day of the event; the first of them is day 1; the Nth is the last day; a sitting day on the event day itself is not counted. | Count the event day when it is a sitting day. | lga-time: `the nth sitting day after a day` |
| F04 | The 15 sitting days of section 42 | s 42(1) to (3) (742-758), s 47 (782-794) | "within 15 sitting days of that House beginning on the first sitting day after" the laying (or the notice). | The window begins on the first sitting day after the event and ends on the 15th sitting day counted from it (the same count as F03). | A window that begins on the event day. | lga-time: `s 42(1)(a): notice of a motion to disallow is given in time` |
| F05 | Whose "last day" when a copy is not laid before both Houses | s 38(3) (722), s 46(2)(c) (779) | "the last day for it to be so laid"; "the last day on which subsection 38(1) could have been complied with". | Section 38(1) gives each House its own last day; the later of the two is taken (which matches 46(2)(b), "the later of those days"). | The earlier of the two; or each House separately. | lga-scrutiny: `s 38(3): the first day on which the legislative instrument is no longer in force for not being laid` |
| F06 | When a repeal "immediately after" a last day takes effect | s 38(3) (722) | "repealed immediately after the last day for it to be so laid". | The instrument is in force on the last day, and the first day on which it is no longer in force is the day after the last day. | None that changes an answer: reading the repeal as taking effect at the end of the last day also leaves the instrument in force on the last day and out of force on the next day. The row keeps its id because the coverage row and statement 18 cite it; the fork that the coverage row for s 38(3) depends on is F05. | lga-scrutiny: `s 38(3): the first day on which the legislative instrument is no longer in force for not being laid` |
| F07 | Section 12(1): paragraph (b) and paragraph (a) | s 12(1) (241-243) | "commences: (a) at the start of the day after the day the instrument is registered; or (b) so far as the instrument provides otherwise-in accordance with such provision". | Where the instrument has its own commencement provision for a provision or part of itself, paragraph (b) governs that provision or part and (a) does not; the rest of the instrument commences under (a). The question is put one provision or part at a time. | Both paragraphs are alternatives that apply together; or (b) replaces (a) for the whole instrument as soon as it provides for any part of it. | lga-instruments: `s 12(1)(a): ...`, `s 12(1)(b): ...` |
| F08 | The time of an event for the repeals in ss 48A to 48D | s 48A(2) (813-818), s 48B(2) (827-833), s 48C(2) (844-849), s 48D(2) (864-871) | "on the day after the latest of the following events occurs"; "immediately after the latest of the following events occurs"; "the end of the last day on which the instrument ... may be disallowed". | A commencement or a registration is an event at the start of its day; the end of the last day of disallowance is an event at the end of that day. "Immediately after" an end-of-day event is the next day; immediately after a start-of-day event is that same day. For 48A and 48B the repeal is on the day after the latest event day. | Treat registration as an end-of-day event. | lga-time: `the day after the latest of the days on which events occur`, `the day on which a repeal immediately after the latest event happens`, `s 48A(2): the day on which the repeal by this section happens`, `s 48B(2): the day on which the repeal by this section happens` |
| F09 | A duty or prohibition whose "if", "where" or "when" is not met | every rule listed in the last section of this register | The text imposes a duty or prohibition on a stated case and says nothing about other cases. | The function answers NOTHING outside the stated case. (The ruling of 2026-11-05 leaves "a duty whose if or where is unmet" to the encoder; permissions, deemings and effects introduced by "if", "where", "when" or "unless" answer JUST FALSE by the ruling of 2026-11-04 and are not listed.) | JUST FALSE: no duty on those facts. | the rules listed below |
| F10 | Section 15T(4): "if a discretionary compilation event occurs" | s 15T(4) (532), s 15T(6) (537) | "If a discretionary compilation event occurs ..., the First Parliamentary Counsel may prepare and register a compilation"; and (6): "may ... even if neither a required compilation event nor a discretionary compilation event has occurred". | Without an event the answer to (4) is NOTHING, not JUST FALSE, because (6) says the same power exists without an event. | none open: JUST FALSE would contradict (6), which says the power exists "even if" no event has occurred; the ruling on "if" does not reach a provision the text elsewhere says holds without the condition. | lga-compilations: `s 15T(4): ...`, `s 15T(6): ...` |
| F11 | Section 15ZA(1) to (4): a copy that meets none of the routes | s 15ZA(1) to (4) (640-652) | "is an authorised version ... if" (four routes). | A copy that meets none of the four routes answers JUST FALSE (the ruling on "if"). | NOTHING, because each subsection states a sufficient condition only. | lga-authorised: `s 15ZA: the copy ... is an authorised version` |
| F12 | Lists introduced by "is a change ... that" and "occurs when" | s 15X(2) (588-615), s 15Q(1) and (2) (486-501) | "An editorial change ... is a change made by the First Parliamentary Counsel that: (a) ... (q)"; "A required compilation event occurs ... when: (a) ... (d)". | The list is read as the definition: a change or event that matches no paragraph answers JUST FALSE (a definition with "is", and "when" read as "where" by the ruling of 2026-11-05). | NOTHING, because the list is not closed with "only". | lga-compilations: `s 15X(2): ...`, `s 15Q(1): ...`, `s 15Q(2): ...` |
| F13 | Section 15R(3): a compilation lodged before or on the day of the event | s 15R(3) (512) | "within 28 days after the event occurs". | A compilation lodged on any day up to the last day of the 28 days is in time; no lower bound is applied. | Only days after the event count. | lga-compilations: `s 15R(3): the compilation is lodged in time` |
| F14 | Section 12(2): the Commonwealth and its authorities | s 12(2) (249) | "does not apply in relation to a person (other than the Commonwealth or an authority of the Commonwealth)". | For the Commonwealth or an authority the answer is NOTHING (outside the words of the subsection); for any other person it is JUST TRUE where rights are disadvantaged or liabilities imposed, and JUST FALSE where they are not or the instrument does not commence early. | JUST FALSE for the Commonwealth (the instrument applies to it in full). | lga-instruments: `s 12(2): ...` |
| F15 | Sections 51(1)(c) and 51A(2): only an upper limit on the day | s 51(1)(c) (938), s 51A(2)(b) and (c) (951-952) | "on or before the second anniversary of the sunsetting day"; "not more than 5 years after the earliest day". | Only the stated upper limit is applied; a 1 April or 1 October before the sunsetting day (or before the earliest day) passes. | An implied lower limit: the day must be after the sunsetting day (or the earliest day). | lga-time: `s 51(1)(c): ...`, `s 51A(2): ...`; lga-tests-time and lga-cases-seat assert it |
| F16 | Section 50(2): a year made of 2005 or later | s 50(2) (890-926) | The table ends at "2003 or 2004". | An instrument registered on 1 January 2005 and made in 2005 or later is outside every row; the answer is NOTHING. | Apply the last row (1 April 2020), or apply section 50(1). | lga-time: `s 50(2): ...` |
| F17 | Section 8: how the subsections combine | s 8(2) to (8) (168-199) | "(6) Despite subsections (4) and (5), an instrument is not a legislative instrument if ..."; "(7) However, subsection (6) does not apply to an instrument that is a legislative instrument under subsection (3) by registration"; "(8) Despite anything else in this section ...". | Subsection (8) first (not a legislative instrument); then (2) and (3) (a legislative instrument); then (6) displaces (4) and (5) only; so (2) and (3) are not displaced by (6). | Subsection (6) also displaces (2). | lga-defs: `s 8: the instrument is a legislative instrument` |
| F18 | Section 52(1): the "first possible day" | s 52(1) (956-958) | "the first possible day on which any legislative instrument will be repealed by this Part and each 1 April and 1 October occurring after that day". | The first possible day is an input (the text does not give it); it is itself a sunsetting day, and so is each later 1 April and 1 October. | A fixed first day computed from the table in section 50(2). | lga-time: `s 52(1): a day is a sunsetting day` |
| F19 | An "unless" or "except" once it is met | every site in the list after the F09 sites | The text states a rule and then "unless", "except" or "apart from" a condition. | Where the condition is met the function answers JUST FALSE for the rule (the rule does not apply); for s 15K(1) the text says nothing more and the function answers NOTHING; for s 50(1) the next subsection says what then holds (section 50(2) gives the day by the table), the sunset module's `s 50(1)` answers JUST FALSE (this subsection does not repeal the instrument) and the time module's `s 50(1)` gives no day (NOTHING). | NOTHING where the condition is met, because the text does not say what then holds. | the functions listed below |
| F20 | A case "other than" X, and a grant or immunity limited by its own wording | every site in the list after the F19 sites | The text states a rule for a case "other than" X, or for a case it limits in its own words (without "only"). | For the excluded case X, or outside the stated limit, the function answers NOTHING, except where a "means" list or a period fixed in the text decides it (JUST FALSE). | JUST FALSE for the excluded case. | the functions listed below |
| F21 | A bare "must" not done | every duty in the F09 list | The text says a person "must" do something and, in the same provision, states no consequence of not doing it. | The functions say whether the duty applies on the facts; none answers whether it was done, and none states a consequence the text does not state. | A modelling choice and not a reading of any provision: the duty could instead be modelled with a breach and a consequence, which the text does not state. | the rules listed in the F09 list |
| F22 | The seat's sunsetting day when section 50's day is displaced (assumed, not ruled) | s 50(3) (927-929), s 53(2)(a) (969) | "This section has effect subject to Part 3 (repeal of spent legislative instruments, notifiable instruments and provisions) and sections 51, 51A, 53 and 54." | Where the instrument has been repealed earlier under Part 3, a certificate or declaration repeals it on another day, or Part 4 does not apply to it, `On what day does my instrument sunset` answers NOTHING: the question asks for the day section 50 gives, and section 50 gives none; the `@desc` of the input for the certificate or declaration says that the day is the one in it, and those for Part 3 and Part 4 say that section 50 does not repeal it (on that day, or at all). Where a resolution under section 53 continues the instrument, the question takes the day on which section 50, 51 or 51A would have repealed it and answers the day section 53(2)(a) gives, counting from that day as if the instrument had been registered on it; with a resolution, a repeal earlier under Part 3 or Part 4 not applying still gives NOTHING, and so does a certificate or declaration issued after the resolution (lines 939 and 969: the instrument is then repealed on the day it specifies, and no input carries that day); a certificate issued before the resolution is already in the repeal day that the last input takes, and the `@desc` of the certificate input tells the officer to answer no for it. The two orders look the same to the question, and the `@desc` is what tells them apart. | Answer with the displacing provision's day for the other three cases too (the day in the certificate or declaration, the day of the earlier repeal), which takes more inputs; or answer a resolution's case with no day, as the question did before this pass. | lga-seat: `On what day does my instrument sunset`; lga-sunset: `s 50(3): section 50 repeals the legislative instrument on the day it gives`; lga-time: `s 53(2)(a): the next sunsetting day of an instrument continued by resolution` |
| F23 | The time of the event that prevents a provision from commencing (assumed, not ruled) | s 48C(2)(a)(ii) (848), s 48D(2)(a)(ii) to (iv) (868-870) | "if the provision cannot commence because of the occurrence of an event—the occurrence of that event"; "that repeal, or the occurrence of that event". | The text gives no time of day for the event or the repeal, so it is taken as the start of its day, as a commencement is (F08); the repeal by section 48C or 48D then happens that same day if it is the latest event. | The end of its day, so that the repeal happens the next day. | lga-time: `s 48C(2): the day on which the repeal by this section happens`, `s 48D(2): the day on which the repeal by this section happens` |
| F24 | Section 48E(1): the power to repeal an instrument by regulation (assumed, not ruled) | s 48E(1) (876) | "The regulations may repeal a legislative instrument or notifiable instrument or a provision of a legislative instrument or notifiable instrument." | Encoded as a power (`s 48E(1): the regulations may repeal the instrument or provision`): it says what may be done to an instrument, which is the seat's subject, as section 51A(1) does, and section 48E(2), which is encoded, hangs on it. The rule does not call subsection (2), a duty of the Attorney-General before the regulation is made, because the text does not say that a regulation made without it is ineffective (F21). | Inert machinery, as the brief lists "regulation-making and rule-making powers" and as ss 15E, 15M, 15U and 40 are recorded. | lga-repeal: `s 48E(1): the regulations may repeal the instrument or provision` |
| F25 | Lists introduced by "covers the following" and "applies in relation to each of the following" | s 15X(3) (616-619), s 15X(4) (620-626), s 15Z (632-636) | "This subsection covers the following laws: (a) ... (c)"; "This subsection covers the following errors: (a) ... (f)"; "This Part applies in relation to each of the following documents ... (a) ... (d)". | A law, error or document that matches no item answers NOTHING (the list is not closed with "only", and the opening words say what is covered, not what is not). | JUST FALSE, because the list is read as the whole of what is covered (as for F12). | lga-compilations: `s 15X(3): ...`, `s 15X(4): ...`; lga-authorised: `s 15Z: ...` |
| F26 | Section 15ZA(1) to (4): a copy of something that is not a registered law or explanatory statement | s 15ZA(1) to (4) (640-652) | "An electronic copy of a registered law or explanatory statement is an authorised version of the registered law or explanatory statement if"; "A printed copy of a registered law or explanatory statement is an authorised version ... if". | The rules for the four routes take whether the copy is of a registered law or explanatory statement; a copy of anything else answers NOTHING in the combined rule (the Act says nothing of it), and FALSE in each route. | JUST FALSE in the combined rule, as for a copy of a registered law that meets no route (F11). | lga-authorised: `s 15ZA: the copy ... is an authorised version`; lga-seat: `Is this copy an authorised version` |
| F27 | Section 17(1)(a) and (b): the two judgments about consultation | s 17(1) (703-705) | "any consultation that is: (a) considered by the rule-maker to be appropriate; and (b) reasonably practicable to undertake". | The two paragraphs describe the consultation the rule-maker must be satisfied has been undertaken; s 17(1) takes neither as an input and decides neither (it answers whether the duty applies before the instrument is made). Paragraph (a) gives its judgment to the rule-maker in so many words; paragraph (b) does not say whose judgment it is. | Paragraph (b) is the rule-maker's judgment too; an input for each, answering whether the consultation undertaken satisfies the duty. | lga-drafting: `s 17(1): ...` |
| F28 | Section 48A(2)(aa): the last day on which an instrument may be disallowed in a House | s 48A(2)(aa) (814), s 42(1) and (2) (742-751) | "the end of the last day on which the instrument or a provision of the instrument may be disallowed in a House of the Parliament". | The day is judged on what has happened in the House whose days are given: with no notice in time, the 15th sitting day after laying (nothing can disallow it after that); with notice, the last day of the 15 sitting days after it; where the notice was withdrawn or the motion disposed of, NOTHING (the text does not say when disallowance stops being possible). The officer gives the later of the two Houses' days. | The earlier of the two Houses' days; or, for a withdrawn notice, the day the notice was withdrawn. | lga-time: `the last day on which a legislative instrument may be disallowed in a House`; lga-seat: `On what day is my amending instrument repealed` |
| F29 | Section 48A(2)(a): whichever of (i) and (ii) is applicable | s 48A(2)(a) (815-817) | "whichever of the following is applicable: (i) the commencement of the instrument, or of the last of its provisions to commence; (ii) if the last of its provisions that have not commenced are repealed, or cannot commence because of the occurrence of an event—that repeal, or the occurrence of that event". | Where (ii) applies, the day of that repeal or event is the event of paragraph (a), in place of the commencement of paragraph (i). | The later of the days of (i) and (ii). | lga-time: `s 48A(2): the day on which the repeal by this section happens` |
| F30 | Section 14(4): the seat's answer for a form | s 14(4) (284), s 14(1) (270), s 14(2) (278) | "If a legislative instrument or notifiable instrument provides for a form to be used, this section does not apply in relation to the form." | Layer 1: where the matter is a form the instrument provides for, s 14(1) and s 14(2) answer JUST FALSE (the permission and the bar do not apply: F19). The seat question answers NOTHING, because a section that does not apply neither allows nor bars the matter. Assumed, not ruled. | The seat answers JUST FALSE (no permission under section 14), or JUST TRUE (not barred). | lga-instruments: `s 14(1): ...`, `s 14(2): ...`, `s 14(4): ...`; lga-seat: `Does section 14 allow my instrument to incorporate the matter` |
| F31 | Section 14(2): a contrary intention lifts the bar, and what then | s 14(1) (270-277), s 14(2) (278) | "Unless the contrary intention appears, the ... instrument may not make provision ... as in force or existing from time to time." | Where a contrary intention against the bar appears, matter from other writing as in force from time to time is outside (1)(b) and no longer barred by (2): the seat answers NOTHING (section 14 does not say it is allowed, and does not say it is not). Assumed, not ruled. | JUST TRUE: with the bar lifted, the instrument may do what the enabling legislation allows. | lga-seat: `Does section 14 allow my instrument to incorporate the matter` |
| F32 | Section 15DA(3)(e): the House of the notice and the House of the laying | s 15DA(3)(e) (355-359) | "(i) a notice of motion to disallow ... has been given in a House of the Parliament; ... at the time the correct version of the instrument is laid before a House ... that notice of motion is taken to have been given in that House on the sitting day of that House after the correct version ... is laid before that House". | The function is asked of one House at a time: the notice, its withdrawal and the motion are tested at the time the correct version is laid before that House, and the notice is the one given in that House. Assumed, not ruled. | The notice may have been given in either House, and is taken to have been given in the House before which the correct version is laid. | lga-register: `s 15DA(3)(e): ...` |
| F33 | Section 15R(3): the deadline where section 15R gives no duty | s 15R(3) (512), s 15R(4) (514), s 15Q(4) (505) | "The rule-maker must lodge for registration the compilation required by subsection (1) within 28 days after the event occurs, or a longer period allowed by the First Parliamentary Counsel." | Where section 15R does not apply (the rules prescribe so) or the only reason for the compilation is a retrospective commencement, subsection (1) requires no compilation and there is no deadline: the last day is NOTHING and "lodged in time" is NOTHING (JUST FALSE would say "late"). Assumed, not ruled. | The deadline is computed anyway and a late lodgement is answered "late". | lga-compilations: `s 15R(3): the last day by which the compilation must be lodged`, `s 15R(3): the compilation is lodged in time` |
| F34 | Section 15Q(4) and a compilation lodged anyway | s 15Q(4) (505), s 15T(2) (527-529) | "Despite any other provision of this Act, a compilation ... is not required to be prepared or lodged for registration to take account of a retrospective commencement ... However, such a compilation ... may be prepared and lodged for registration." | Where the only reason is a retrospective commencement and a compilation has been lodged, the Counsel's duty in s 15T(2) to register what is lodged stands (JUST TRUE); where none has been lodged there is nothing to register (JUST FALSE). Assumed, not ruled. | The duty to register falls away whether or not one was lodged (JUST FALSE). | lga-compilations: `s 15T(2): ...` |
| F35 | Section 13(1): no enabling power is conferred | s 13(1) (257-260), s 13(3) (262-265) | "If enabling legislation confers on a person the power to make a legislative instrument or notifiable instrument, then, unless the contrary intention appears: (a) the Acts Interpretation Act 1901 applies ...". | Where no power is conferred, s 13(1)(a), (b) and (c) answer NOTHING: the section is about an instrument made under a conferred power and says nothing of one made without. Assumed, not ruled. | JUST FALSE under the ruling on "if" (as s 13(3), which opens "If enabling legislation confers", answers). | lga-instruments: `s 13(1)(a)`, `(b)`, `(c)` |
| F36 | Section 13(2): an instrument within the power | s 13(2) (261) | "If the making of a legislative instrument or notifiable instrument would, apart from this subsection, be construed as being in excess of the power to make the instrument, it is to be taken to be a valid instrument to the extent to which it is not in excess of that power." | The function asks whether subsection (2) deems the instrument valid to that extent, and answers JUST FALSE where its condition is not met (the ruling of 2026-11-04, recorded under F09, for a deeming introduced by "if"): that is, subsection (2) does not deem it so; it does not say the instrument is invalid. Assumed, not ruled. | NOTHING for an instrument within the power: subsection (2) says nothing of it. | lga-instruments: `s 13(2): ...` |
| F37 | Sections 42(1) and 42(2) where the House is dissolved before the 15 sitting days end (assumed, not ruled) | s 42(1) (742-745), s 42(2) (746-751), s 42(3) (752-758) | "(3) If: (a) notice of a motion to disallow ... is given ...; and (b) before the end of 15 sitting days ... the House of Representatives is dissolved or expires, or the Parliament is prorogued; and (c) at the time of the dissolution, expiry or prorogation, as the case may be: (i) the notice has not been withdrawn and the motion has not been called on; or (ii) the motion has been called on, moved ... and has not been withdrawn or otherwise disposed of; the legislative instrument is taken, for the purposes of subsections (1) and (2), to have been laid before the first-mentioned House on the first sitting day ... after the dissolution, expiry or prorogation". | `s 42(1)` and `s 42(2)` each take an input for the dissolution and the facts of paragraph (3)(c), and each calls `s 42(3)` with them; where subsection (3) applies, neither takes effect, because the instrument is taken to have been laid after the notice was given, so that the notice is no longer one given within 15 sitting days after a copy was laid, and a new notice, and a new resolution, are needed (this inference from paragraph (a) is the fork). In that case the two facts of paragraph (b) of subsection (2) are read as the facts at the time of the dissolution, expiry or prorogation, which are the facts paragraph (3)(c) asks about, and the seat's `@desc` says so. The mend of 27 December 2026 first called `s 42(3)` from `s 42(2)` alone; the second review found that a resolution passed on the old notice still gave JUST TRUE under subsection (1), and the third pass gave `s 42(1)` the same three facts and the same call. | Two more inputs, one pair for the end of the 15 sitting days and one pair for the time of the dissolution. Reading subsection (3) as qualifying only subsection (1), or only subsection (2), is not offered as another reading: its words, "for the purposes of subsections (1) and (2)", exclude it. | lga-scrutiny: `s 42(1): the instrument or provision so disallowed is repealed immediately after the passing of that resolution`, `s 42(2): the instrument or provision is taken to have been disallowed and is repealed at that time`, `s 42(3): the instrument is taken to have been laid before the House on the first sitting day of that House after the dissolution, expiry or prorogation`; lga-seat: `Is my instrument disallowed` |
| F38 | Section 15H(3) where the lodgement was not in accordance with section 15G (assumed, not ruled) | s 15H(1) (388-390), s 15H(2) (391), s 15H(3) (392-396) | "(3) However, the First Parliamentary Counsel must not register an instrument or document if: ... (b) before the instrument or document is registered, the person lodging ... withdraws the lodgement." Subsections (1) and (2) carry the words "in accordance with section 15G and the rules"; subsection (3) does not. | `Will the First Parliamentary Counsel register what I lodged` asks `s 15H(3)` first and answers JUST FALSE where it says the Counsel must not register, whether or not the lodgement was in accordance; where it does not, it answers as `s 15H(1)` and `s 15H(2)` do (NOTHING where not in accordance). | Read "However" as qualifying subsections (1) and (2) only, so that a lodgement that was not in accordance is outside all three and the answer is NOTHING (the answer before this pass). | lga-seat: `Will the First Parliamentary Counsel register what I lodged`; lga-register: `s 15H(3): the First Parliamentary Counsel must not register the instrument or document` |
| F39 | Section 15ZA(5)(c) to (e): the presumption that a copy is an authorised version (assumed, not ruled) | s 15ZA(5) (654-664), s 15ZA(1) to (4) (640-652) | "It is presumed, unless the contrary is proved, that: ... (e) a printed copy ... is an authorised version under subsection (3) or (4) if the copy indicates (in any way) that it is an authorised version". | `Is this copy an authorised version` answers under subsections (1) to (4) and does not call `s 15ZA(5): the presumption holds`; the `@desc` of the input about the copy's own indication says that a copy that indicates in some other way than the prescribed one is not one under (1) to (4), that paragraphs (5)(c) to (e) presume that it is, unless the contrary is proved, and that the question does not decide that. | Take three more inputs (the website's indication in any way, the copy's indication in any way, the contrary proved), call `s 15ZA(5)`, and answer JUST TRUE for a copy that is presumed to be an authorised version. | lga-seat: `Is this copy an authorised version`; lga-authorised: `s 15ZA(5): the presumption holds` |
| F40 | Section 15DA(3)(b): the count of 15 sitting days after a correction (assumed, not ruled) | s 15DA(3)(b) (352), s 15DA(3)(a) (351), s 42(1)(a) (743) | "(b) the instrument becomes subject to disallowance under Part 2 of Chapter 3". | `Is a notice of motion to disallow in time` takes the officer's own count of sitting days and does not call `s 15DA(3)(b)`; the `@desc` of the input says to count from the first sitting day after the correct version was laid where the Counsel rectified an error under section 15DA, unless the instrument had been disallowed when the correct version was delivered (section 15DA(4)). | Take the facts of section 15DA as inputs, and two counts, and call `s 15DA(3)(b)`. | lga-seat: `Is a notice of motion to disallow in time`; lga-register: `s 15DA(3)(b): the instrument becomes subject to disallowance under Part 2 of Chapter 3` |

The three lists of sites below (F09, F19 and F20) were generated from the layer-1 modules and then edited by hand on 27 December 2026: F09 gained five rows (s 15D(3)(a) and (b), s 15D(4), s 16(3)(b) and (c)), lost the row for s 15D(3) as a whole and had six rows changed; F19 gained five rows and had four changed; F20 gained five rows.
The generator is outside the deposit and was not rerun.

The sites of F09 (a rule with a duty or a bar and an unmet case that answers NOTHING):

| provision | function | answer taken | other reading |
|---|---|---|---|
| s 15ZB(1) | s 15ZB(1): proof is not required about the matter | NOTHING outside the stated case | JUST FALSE: no bar (or the immunity does not apply) on those facts |
| s 15ZB(3) | s 15ZB(3): the court or tribunal must consider whether the source appears to be a reliable source of information | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15R(1) and (2) | s 15R(1): the rule-maker must prepare and lodge a compilation of the instrument for registration | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15S(2) | s 15S(2): the compilation date for the compilation | NOTHING outside the stated case (no notice given, or no discretionary compilation event) | the date of the discretionary compilation event even where no notice was given (the function returns a date or NOTHING, so JUST FALSE is not a value it can give) |
| s 15S(3) | s 15S(3): the compilation is lodged within the period | NOTHING outside the stated case (no notice given) | none open: for this function JUST FALSE would say that the compilation was lodged late, which the text does not say where no notice was given |
| s 15T(1) | s 15T(1): the First Parliamentary Counsel must prepare and register a compilation of the Act as soon as practicable afterwards | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15T(2) | s 15T(2): the First Parliamentary Counsel must register a compilation of the instrument | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15T(3) | s 15T(3): the First Parliamentary Counsel must prepare and register a compilation of the instrument as soon as practicable afterwards | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15T(5) | s 15T(5): the First Parliamentary Counsel must register a compilation of the instrument | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15T(7) | s 15T(7): the First Parliamentary Counsel must ensure that the registered compilation is no longer shown on the Register as a compilation currently in force | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15V(6) and (7) | s 15V(6): the First Parliamentary Counsel must not make the change | NOTHING outside the stated case | JUST FALSE: no bar (or the immunity does not apply) on those facts |
| s 16(3)(b) | s 16(3)(b): the First Parliamentary Counsel must cause steps to be taken to advise the rule-maker | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 16(3)(c) | s 16(3)(c): the First Parliamentary Counsel must cause steps to be taken to notify both Houses of the Parliament | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 17(1) | s 17(1): the rule-maker must be satisfied that the consultation the rule-maker considers appropriate, and that is reasonably practicable, has been undertaken | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 12(2) | s 12(2): the instrument or provision does not apply in relation to the person to the extent of that result | NOTHING only for the Commonwealth and its authorities, which the words of (2) do not reach (F14); JUST FALSE where the instrument does not commence before registration or none of the listed results follows | JUST FALSE for the Commonwealth as well (F14) |
| s 14(2) | s 14(2): the instrument may not make provision by applying, adopting or incorporating the matter as in force or existing from time to time | NOTHING outside the stated case | JUST FALSE: no bar (or the immunity does not apply) on those facts |
| s 15A(2) | s 15A(2): the Register must contain the document | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15C | s 15C: the First Parliamentary Counsel must ensure the material is available to the public on the approved website | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15D(1) | s 15D(1): the First Parliamentary Counsel must arrange for the error to be rectified as soon as possible | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15D(2) | s 15D(2): the First Parliamentary Counsel must include a statement of the rectification and a brief outline in the Register | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15D(3)(a) | s 15D(3)(a): the rectification affects the right or privilege | NOTHING outside the stated case (a right not acquired by reliance on the Register) | JUST TRUE: a right not acquired by reliance is affected (reading the paragraph as "only") |
| s 15D(3)(b) | s 15D(3)(b): the rectification imposes or increases the obligation or liability | NOTHING outside the stated case (an obligation or liability not incurred before the rectification) | JUST TRUE: an obligation or liability not incurred before the rectification is imposed or increased (reading the paragraph as "only") |
| s 15D(4) | s 15D(4): the rectification affects the time at which the instrument is taken to have been registered | NOTHING outside the stated case (a rectification that is not of an error under subsection (1)) | JUST TRUE: any other rectification affects the time (reading the subsection as "only") |
| s 15DA(2) | s 15DA(2): the First Parliamentary Counsel must arrange for the correct version to be delivered to each House to be laid | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15F | s 15F: the First Parliamentary Counsel must register the Act as soon as practicable after assent | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15G(1) | s 15G(1): the rule-maker must lodge the instrument for registration as a legislative instrument as soon as practicable after it is made | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15G(2) | s 15G(2): the rule-maker must lodge the instrument for registration as a notifiable instrument as soon as practicable after it is made | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15G(4) | s 15G(4): the rule-maker must lodge the explanatory statement for registration as soon as practicable | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15H(1) | s 15H(1): the First Parliamentary Counsel must register the instrument as lodged | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15H(2) | s 15H(2): the First Parliamentary Counsel must register the instrument or document accordingly | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15H(3) | s 15H(3): the First Parliamentary Counsel must not register the instrument or document | NOTHING outside the stated case | JUST FALSE: no bar (or the immunity does not apply) on those facts |
| s 15H(4) | s 15H(4): the First Parliamentary Counsel must give written notice to the person lodging | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 15K(1) | s 15K(1): the legislative instrument is enforceable by or against any person (including the Commonwealth) | NOTHING outside the stated case (registered) | see F19: JUST TRUE when registered (JUST FALSE for a registered instrument would say that it is not enforceable, which the text does not say) |
| s 15L(1) and (2) | s 15L: the responsible person must give notice to the First Parliamentary Counsel of the event | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 48E(2) | s 48E(2): before the Governor-General makes the regulation the Attorney-General must be satisfied that the instrument or provision is spent or is no longer required | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 38(1) | s 38(1): the Office of Parliamentary Counsel must arrange for a copy to be delivered to each House to be laid within 6 sitting days of that House after registration | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 39(1) | s 39(1): the Office of Parliamentary Counsel must arrange for a copy of the explanatory statement to be delivered to each House to be laid | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 39(2) | s 39(2)(a)(i): the delivery must be arranged at the same time as the instrument is delivered under section 38 | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 39(3) | s 39(3): the rule-maker must, as soon as possible, deliver to the House a written statement explaining the lateness of lodgement | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 46(1) | s 46(1): the same legislative instrument is not to be made during the period | NOTHING outside the stated case | JUST FALSE: no bar (or the immunity does not apply) on those facts |
| s 47(1) | s 47(1): a legislative instrument or provision the same in substance as the first-mentioned one must not be made | NOTHING outside the stated case | JUST FALSE: no bar (or the immunity does not apply) on those facts |
| s 47(2) | s 47(2): a legislative instrument or provision the same in substance as the first-mentioned one must not be made | NOTHING outside the stated case | JUST FALSE: no bar (or the immunity does not apply) on those facts |
| s 48(1) and (2) | s 48(1): the later legislative instrument or provision must not be made on that day | NOTHING outside the stated case | JUST FALSE: no bar (or the immunity does not apply) on those facts |
| s 51(5) | s 51(5): the explanatory statement must include a statement of the reasons for the issue of the certificate | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 51A(4) | s 51A(4): the explanatory statement must include a statement of the reasons for the making of the instrument | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 52(3) | s 52(3): the Office of Parliamentary Counsel must arrange for a copy of the list to be provided to the rule-maker responsible for the legislative instrument | NOTHING outside the stated case | JUST FALSE: no duty on those facts |
| s 52(4) | s 52(4): subsection (3) must be complied with in relation to the day | NOTHING outside the stated case | JUST FALSE: no duty on those facts |

47 sites.

The sites of F19 (an "unless" or "except" once it is met):

| provision | function | answer taken | other reading |
|---|---|---|---|
| s 11(4) | s 11(4): the requirement to publish or notify is taken to be satisfied | contrary intention appears: JUST FALSE | NOTHING |
| s 13(1) | s 13(1)(a), (b), (c) | contrary intention appears: JUST FALSE | NOTHING |
| s 14(1) | s 14(1): the instrument may make provision in relation to the matter by applying, adopting or incorporating it | a contrary intention against the permission appears, or the matter is a form the instrument provides for (s 14(4)): JUST FALSE | NOTHING |
| s 14(2) | s 14(2): the instrument may not make provision by applying, adopting or incorporating the matter as in force or existing from time to time | a contrary intention against the bar appears, or the matter is a form the instrument provides for (s 14(4)): JUST FALSE (the bar does not apply) | NOTHING |
| s 12(1A) and (2) | s 12(1A): ...; s 12(2): ... | an Act has a provision contrary to the subsection (s 12(4)): JUST FALSE | NOTHING |
| s 15H(1) and (2) | s 15H(1): ...; s 15H(2): ... | subsection (3) forbids the registration (the lodgement was withdrawn, or the document lodged otherwise is one the Counsel considers not useful or inappropriate to register): JUST FALSE | NOTHING |
| s 15L(1) and (2) | s 15L: the responsible person must give notice to the First Parliamentary Counsel of the event | the event is one that subsection (2) lists: JUST FALSE | NOTHING |
| s 15R(1), s 15T(1), s 15T(2) and s 15T(3) | s 15R(1): ...; s 15T(1): ...; s 15T(2): ...; s 15T(3): ... | the only reason is a retrospective commencement (s 15Q(4), "Despite any other provision"): JUST FALSE (s 15T(2): JUST TRUE if a compilation has been lodged, F34); s 15T(2) where s 15R does not apply because of s 15R(4) (s 15T(3), "However"): JUST FALSE; s 15R(1) where the rules say s 15R does not apply: JUST FALSE | NOTHING |
| s 15K(1) | s 15K(1): the legislative instrument is enforceable by or against any person (including the Commonwealth) | registered: NOTHING (the text does not say it is enforceable); not registered: JUST FALSE | JUST TRUE when registered |
| s 15DA(3)(a) | s 15DA(3)(a): the instrument is taken to have been delivered to and laid before the House under subsection 38(1) | the "except" case (the purpose is section 39(2)): JUST FALSE | NOTHING |
| s 15DA(5) | s 15DA(5): the laying before a House affects the time at which the instrument is taken to have been registered | the "except" case (the effect in paragraph (3)(c)): JUST TRUE; any other effect: JUST FALSE | NOTHING for the other effects |
| s 15ZA(5) | s 15ZA(5): the presumption holds | the contrary is proved: JUST FALSE | NOTHING |
| s 42(1) to (3) | s 42(1): ...; s 42(2): ...; s 42(3): ... | section 42 does not apply (section 44 or subsection 51(4)): JUST FALSE for (1) and (2) and (3); where (3) applies, (1) and (2) answer JUST FALSE, because each calls `s 42(3)` with the facts of the dissolution, expiry or prorogation (F37) | NOTHING |
| s 44(1) | s 44(1): section 42 does not apply in relation to the instrument | the instrument is a regulation, or an Act makes it disallowable: JUST FALSE | NOTHING |
| s 46(1) | s 46(1): the same legislative instrument is not to be made during the period | both Houses approve by resolution: JUST FALSE | NOTHING |
| s 47(1) and (2) | s 47(1): ...; s 47(2): a legislative instrument or provision the same in substance as the first-mentioned one must not be made | notice withdrawn, instrument taken to have been disallowed, motion disposed of, or s 42(3) has applied: JUST FALSE | NOTHING |
| s 48(1) and (2) | s 48(1): the later legislative instrument or provision must not be made on that day; s 48(2): the later instrument or provision may be made within that time | the relevant House approves: JUST FALSE for the bar in (1) and JUST TRUE for the permission in (2) | NOTHING |
| s 48A(2), s 48C(2), s 48D(2) | s 48A(2): the repeal by this section happens; s 48C(2): ...; s 48D(2): ... | repealed earlier by s 38(3) or 42(1) or (2): JUST FALSE | NOTHING |
| s 50(1) | s 50(1): the day a legislative instrument is repealed by sunsetting | registered on 1 January 2005: the sunset module's rule answers JUST FALSE and the time module's gives no day (NOTHING); section 50(2) governs | the day s 50(1) would give |
| s 51(1)(d) | s 51(1)(d): the instrument is repealed by section 51 on the specified day instead of the sunsetting day | repealed earlier: JUST FALSE | NOTHING |

20 sites.

The sites of F20 (a case "other than" X, or limited by the text's own words):

| provision | function | answer taken | other reading |
|---|---|---|---|
| s 10(1)(a) | s 10(1): section 10 declares the instrument to be a legislative instrument | a Proclamation that is a commencement instrument: NOTHING unless another paragraph holds | JUST FALSE |
| s 11(2)(b), (c), (d) | s 11(2): the instrument is one that subsection (2) lists as a notifiable instrument | a legislative instrument: those paragraphs do not hold; s 11 answers NOTHING when no paragraph holds | JUST FALSE |
| s 12(1A) and (5) | s 12(1A): ...; s 12(5): ... | an instrument that is neither a legislative instrument nor a notifiable instrument: NOTHING | JUST FALSE |
| s 15A(3)(a), (b), (d) | s 15A(3): the Register may contain the additional document | the excluded kind (registered under this Part): NOTHING | JUST FALSE |
| s 15G(3) | s 15G(3): the rule-maker may lodge the instrument for registration as a legislative instrument or notifiable instrument | a legislative instrument or notifiable instrument: NOTHING | JUST FALSE |
| s 15Q(1)(c) | s 15Q(1): a required compilation event occurs | a repeal under this Act: no paragraph holds, so JUST FALSE (F12) | NOTHING |
| s 15V(1) and (2) | s 15V(1) and (2): the First Parliamentary Counsel may make the editorial change | not in preparing a compilation, or the text is not part of the Act or instrument: NOTHING | JUST FALSE |
| s 15V(3) and (4) | s 15V(3) and (4): the First Parliamentary Counsel may make the presentational change | not in preparing a compilation, or the change is not to format, layout, printing style or another presentational aspect: NOTHING | JUST FALSE |
| s 15V(5) | s 15V(5): the First Parliamentary Counsel may include, omit or change the text | not in preparing a compilation, or text that is part of the Act or instrument: NOTHING | JUST FALSE |
| s 15ZB(1) | s 15ZB(1): proof is not required about the matter | not in proceedings in a court or tribunal: NOTHING | JUST FALSE |
| s 15ZB(4) | s 15ZB(4): the authorised version is a reliable source of information | a copy that is not an authorised version of a registered law or explanatory statement: NOTHING | JUST FALSE |
| s 41 | s 41: the House may require the document to be made available for inspection | a document that is not incorporated by reference, or a requirement not at a place acceptable to the House and a time it specifies: NOTHING | JUST FALSE |
| s 48D(1) | s 48D(1): this section repeals the commencement provision | a commencement instrument: NOTHING | JUST FALSE |

13 sites.

### Rulings that bind the answers

Copied word for word from the encoding brief, which copies them from the guide (rulings of 2026-11-04 and 2026-11-05):

> A function answers `JUST FALSE` only where the text itself says no to the case in its own words: a "means" definition, a condition the text introduces with "if", "only if", "as long as" or "unless", a list the text closes with "only", a flat negative.
> Everywhere else it answers `NOTHING`: where the text lists without closing the list, says "includes", leaves a term undefined, is silent, points outside the sources, or limits a grant or prohibition in its own wording and the case falls outside the limit.
> A period the text fixes in its own words: outside it, `JUST FALSE`. A "where ..." condition that fails: `JUST FALSE`. A scope limit with no "only": `NOTHING`.
> Questions the rulings do not settle are decided at each site on the text's own words, with one fork line in the fork register (the provision, the function, the answer taken, the other reading).

"When", "upon" and "whenever" count as "where" under the periods ruling (ruled 2026-11-05).
Applied here: a permission, deeming or effect introduced by "if", "where", "when" or "unless" answers `JUST FALSE` when the condition fails; a duty or a bar whose condition fails answers `NOTHING` (F09), because the six questions the rulings leave open include "a duty whose if or where is unmet".

## What the Act turns out to say

Each statement is the reading the encoding takes, in plain words; "Asserted." means a case in `lga-cases-seat.l4`, or an assertion in one of `lga-tests-mend-A.l4` to `lga-tests-mend-D.l4`, fixes it, and the case is named in the statement.
The independent review found no case in `lga-cases-seat.l4` for the parts that the mend of 27 December 2026 added to statements 2, 3, 4, 8, 11, 12, 14, 20, 22, 25, 26, 27, 29, 30 and 33; those parts are asserted in the four `lga-tests-mend-*.l4` files.

1. An instrument commences at the start of the day after the day it is registered, except so far as it provides otherwise: a provision or part for which the instrument has its own commencement provision commences as that provision says, and the rest of the instrument commences at the start of the day after registration (s 12(1), F07). Case: "When does my instrument commence", asked about one provision or part at a time. Asserted.
2. A legislative instrument or notifiable instrument may provide that it commences before it is registered (s 12(1A)), unless an Act has a provision contrary to that (s 12(4)); the text does not say the same of other instruments. Case: "May my instrument commence before it is registered". Asserted.
3. An instrument or provision that commences before registration does not apply to a person other than the Commonwealth or one of its authorities, to the extent that it would disadvantage the person's rights as at registration or impose liabilities for what was done or omitted before registration; the text does not say how it applies to the Commonwealth (s 12(2), F14); it applies after all where an Act has a provision contrary to section 12(2) (s 12(4)). Case: "Does my instrument stop applying to this person to the extent of that result". Asserted.
4. Matter from an Act, from a legislative instrument that is disallowable or was disallowable at any time before 1 January 2005 (s 14(3)), or from rules of court may be applied, adopted or incorporated; matter from any other instrument or writing may be incorporated as in force at, or before, commencement but not as in force from time to time; a contrary intention against the permission, or the absence of enabling legislation, removes the permission (s 14(1)); a contrary intention against the bar lifts the bar on matter as in force from time to time, and the section then says nothing either way (s 14(2), F31); where the matter is a form the instrument provides for, section 14 does not apply (s 14(4), F30). Case: "Does section 14 allow my instrument to incorporate the matter". Asserted, for rules of court in `lga-tests-mend-D.l4` (S6).
5. The rule-maker must lodge a legislative instrument, and a notifiable instrument, for registration as soon as practicable after it is made (s 15G(1) and (2)); the text does not say what follows where the instrument has not been made (F09). Cases: "Must I lodge my legislative instrument" and "Must I lodge my notifiable instrument". Asserted.
6. An initial or replacement explanatory statement meets section 15J(2) when all of these hold: it is approved, it explains the purpose and operation of the instrument, it describes any incorporated documents and how to obtain them, it describes the consultation under section 17 or explains why there was none, it contains a statement of compatibility where the instrument is disallowable, and it contains any other information the regulations prescribe. Case: "Does my explanatory statement meet the requirements". Asserted.
7. A supplementary explanatory statement meets section 15J(3) if it is approved and contains the information the regulations prescribe. Case: "Does my supplementary explanatory statement meet the requirements". Asserted.
8. The First Parliamentary Counsel must register what was lodged in accordance with section 15G and the rules: an instrument lodged as a legislative or notifiable instrument as such (s 15H(1)), and an instrument or document lodged otherwise accordingly (s 15H(2)); but must not register a document lodged otherwise than as an instrument that the Counsel considers not likely to be useful or otherwise inappropriate to register, or any instrument or document whose lodgement was withdrawn before registration (s 15H(3), which (1) and (2) each call); `Will the First Parliamentary Counsel register what I lodged` asks subsection (3) first, so that a withdrawal, or the Counsel's view of a document lodged otherwise, answers no even where the lodgement was not in accordance with section 15G and the rules (F38). A supplementary or replacement explanatory statement is lodged after it is prepared, and nothing is said to be due before then (s 15G(4)(b)). Cases: "Will the First Parliamentary Counsel register what I lodged", "Must the Counsel refuse to register" and "Must I lodge an explanatory statement". Asserted.
9. A legislative instrument is not enforceable by or against any person, including the Commonwealth, unless it is registered; the text does not say it is enforceable because it is registered (s 15K(1)). Case: "Can my legislative instrument be enforced". Asserted.
10. A failure to lodge an explanatory statement as section 15G(4) requires does not affect the validity or enforceability of the instrument (s 15K(2)). Case: "Does my failure to lodge an explanatory statement affect the validity or enforceability of my instrument". Asserted.
11. The responsible person must notify the First Parliamentary Counsel of an event that affects the commencement of a registered Act or instrument, except the occurrence of a day or time the Act or instrument specifies and the making of a commencement instrument (s 15L(2)(a)); the answer is also no for the other events section 15L(2) lists (a required compilation event, the disallowance of a disallowable instrument or of one that amends it, the repeal or amendment of an instrument by Part 3 or Part 4 of Chapter 3, another event the rules prescribe), and where one event fits a label of subsection (1) and one of subsection (2) the answer is no (s 15L). Case: "Must I tell the First Parliamentary Counsel about this event". Asserted.
12. Where the Counsel rectifies an error and so replaces a tabled version that has been laid before a House (the originally tabled version) with the correct version, the Counsel must arrange for the correct version to be delivered to each House (s 15DA(2)); and section 46 then applies as if the instrument had been registered at the time of the rectification, unless the instrument had been disallowed when the correct version was delivered (s 15DA(3)(c) and (4)). Cases: "Must the Counsel arrange for the correct version to be laid" and "Am I barred from making the same instrument again under section 46". Asserted.
13. A rectification of an error does not affect the time at which the instrument is taken to have been registered (s 15D(4)). Case: "Does a correction change the time of registration". Asserted.
14. A required compilation event obliges the rule-maker to prepare and lodge a compilation unless the rules say section 15R does not apply or the only reason for the compilation is the retrospective commencement of an amendment (s 15Q(4), "Despite any other provision", F19); the compilation must be lodged within 28 days after the event, or a longer period the Counsel allows, and where section 15R gives no duty to lodge there is no deadline (s 15R(1) to (4), F01, F13, F33). Cases: "Must I lodge a compilation", "By when must I lodge the compilation" and "Did I lodge the compilation in time". Asserted.
15. On a discretionary compilation event the Counsel may by written notice require the rule-maker to lodge a compilation within a stated period (s 15S(1)). Case: "Can the Counsel require me to lodge a compilation". Asserted.
16. A registered compilation must include the compilation date, a statement and outline of any editorial changes, details of amending laws, the amendment history and any further information the rules prescribe; the last three need not be included where the Counsel is satisfied they are available on an approved website and the compilation says in general terms how to reach them (s 15P). Case: "Does my compilation include everything it must". Asserted.
17. A copy of a registered legislative instrument must be laid before each House within 6 sitting days of that House after registration, the first sitting day after registration being day 1 (s 38(1), F03). Cases: "Must the Office of Parliamentary Counsel arrange for my instrument to be laid before each House" and "Was my instrument laid in time". Asserted.
18. A legislative instrument not laid in accordance with section 38 is repealed immediately after the last day for laying; the first day on which it is no longer in force is the day after the later of the two Houses' last days (s 38(3), F05, F06). Cases: "Is my instrument repealed for not being laid" and "From what day is my instrument no longer in force". Asserted.
19. A disallowable legislative instrument is a legislative instrument to which section 42 applies (s 4); section 42 does not apply where the enabling legislation (not the Corporations Act 2001) facilitates an intergovernmental body or scheme and authorises the instrument, unless the instrument is a regulation or an Act has the effect that it is disallowable (s 44(1)), or where an Act says so or a regulation prescribes it (s 44(2)). Case: "Is my instrument subject to disallowance". Asserted.
20. Notice of a motion to disallow is in time if given within 15 sitting days of the House after laying, and an instrument is disallowed when a resolution passes within 15 sitting days after notice (s 42(1), F04); it is taken to be disallowed when, at the end of those 15 sitting days, the notice has not been withdrawn and the motion has not been called on, or the motion has been called on, moved and not disposed of (s 42(2)), unless the House of Representatives is dissolved or expires, or the Parliament is prorogued, before those 15 sitting days end, with the notice neither withdrawn nor disposed of: the instrument is then taken to have been laid again on the first sitting day after that, the notice already given does not disallow it at the end of the old 15 sitting days, and a new notice is needed, and a resolution passed on the old notice does not disallow it under subsection (1) either (s 42(3), "for the purposes of subsections (1) and (2)", called from s 42(1) and from s 42(2); F37); section 42 does not apply, and nothing is disallowed under it, where section 44 or subsection 51(4) takes the instrument out of it. Cases: "Is a notice of motion to disallow in time" and "Is my instrument disallowed". Asserted.
21. A law repealed by an instrument that is itself repealed under section 38(3) or 42 revives, unless Part 4 would have repealed it before the date of revival (s 45). Case: "Does the repealed law revive". Asserted.
22. Where an original legislative instrument is registered, no instrument the same in substance may be made from the day of registration to the end of 7 days after the day it was laid before both Houses in accordance with section 38(1) (the later day if different), or, where it was not so laid, after the last day on which section 38(1) could have been complied with, unless both Houses approve by resolution (s 46(1) and (2), F01, F05). Case: "Am I barred from making the same instrument again under section 46". Asserted.
23. While a notice of a motion to disallow is pending, an instrument the same in substance must not be made unless the notice is withdrawn, the instrument is taken to have been disallowed, the motion is disposed of, or section 42(3) has applied (s 47(1)). Case: "Is the same instrument barred while a notice is pending". Asserted.
24. An instrument the same in substance as one disallowed must not be made within 6 months after the day of disallowance unless the House in which notice was given approves by resolution (s 48(1) and (2), F02); with that approval the answer is no on every day, including the day on which the two readings of the six months differ. Case: "Is the same instrument barred after disallowance". Asserted.
25. A legislative instrument or notifiable instrument whose only legal effect is to amend or repeal other instruments, and that makes no application, saving or transitional provision of its own (amending another instrument to make one is not enough, s 48A(1A)), is repealed by section 48A, on the day after the latest of the events the section lists, unless it has been repealed earlier by section 38(3) or 42(1) or (2); where the last of its uncommenced provisions are repealed or cannot commence, that day is the event of paragraph (a) in place of its commencement (s 48A(1), (1A) and (2), F08, F28, F29); `Is my amending instrument repealed automatically` answers no for an instrument that has been repealed earlier. Cases: "Is my amending instrument repealed automatically" and "On what day is my amending instrument repealed". Asserted.
26. A provision of an instrument is repealed by section 48C where the instrument is not one described in section 48A(1) and the only legal effect of the provision (alone or in conjunction with other provisions of the instrument) is either to amend or repeal one or more other instruments or to amend the instrument containing the provision, unless the provision was repealed earlier by subsection 38(3) or 42(1) or (2); a provision that provides solely for commencement is repealed by section 48D unless the instrument is a commencement instrument or the provision was repealed earlier (s 48C(1) and (2), s 48D(1) and (2)). Cases: "Is my provision repealed automatically as an amending provision" and "Is my commencement provision repealed automatically". Asserted.
27. A legislative instrument is repealed on the first 1 April or 1 October on or after the tenth anniversary of its registration; one registered on 1 January 2005 is repealed on the day the table in section 50(2) gives for the year it was made (s 50(1) and (2), F02, F16); section 50 has effect subject to Part 3 and sections 51, 51A, 53 and 54 (s 50(3)), so where the instrument has been repealed earlier under Part 3, a certificate or declaration repeals it on another day, or Part 4 does not apply to it, the seat gives no day (NOTHING; the day is then the one the displacing provision gives, F22); where a resolution under section 53 continues it, the next day is the one section 53(2)(a) gives, counting as if the instrument were registered on the day it would otherwise have been repealed (F22), except that a certificate or declaration issued after the resolution displaces that day and the seat gives no day (NOTHING; F22). Case: "On what day does my instrument sunset". Asserted.
28. Part 4 does not apply to an instrument whose enabling legislation (not being the Corporations Act 2001) facilitates the establishment or operation of an intergovernmental body or scheme involving the Commonwealth and one or more States or Territories and authorises the instrument to be made by the body or for the purposes of the body or scheme, to one an Act says it does not apply to, or to one prescribed by regulation or made as a regulation for a listed purpose (s 54). Case: "Is my instrument exempt from sunsetting". Asserted.
29. The Attorney-General may issue a certificate deferring sunsetting where one of the grounds in section 51(1)(b) holds (the instrument would be likely to cease to be in force within 24 months after the sunsetting day; a substitute instrument cannot be completed before the sunsetting day, either for reasons the rule-maker could not have foreseen and avoided or because the dissolution or expiration of the House of Representatives or the prorogation of the Parliament renders it inappropriate to make a replacement before a new government is formed; or the Attorney-General has approved Part 4 not applying), and the certificate may specify a 1 April or 1 October on or before the second anniversary of the sunsetting day (s 51(1), F15). Cases: "May the Attorney-General defer the sunsetting" and "Is the day in my certificate allowed". Asserted.
30. An instrument continues in force despite sections 50, 51 and 51A where a House passes a resolution that it should continue before the repeal day, the instrument being mentioned in a copy of a section 51 certificate that is laid before a House in accordance with section 38 (within 6 sitting days of that House after registration), or in a list laid before a House under section 52 (s 53(1)). Case: "Will a resolution keep my instrument in force". Asserted.
31. The Office of Parliamentary Counsel must provide the responsible rule-maker with a copy of a list laid under section 52(2) (s 52(3)); the first possible day of repeal, which section 52(1) uses, is not given in the text (F18). Case: "Will I be sent a copy of the list" asserts the first; the second is stated, not asserted.
32. The Register must contain the five kinds of document section 15A(2) lists and may contain additional documents the Counsel considers likely to be useful (s 15A(2) and (3)). Cases: "Must the Register contain the document" and "May the Register contain the additional document". Asserted.
33. An electronic copy of a registered law or explanatory statement is an authorised version where it is accessed at an approved website in the prescribed format and the website or the copy indicates, in the way the rules prescribe, that it is, or where it is in the prescribed format and the copy indicates that it is; a printed copy is an authorised version where it indicates, in the way the rules prescribe, that it is, or where it is produced directly from an authorised version; a copy that meets none of these routes is not (s 15ZA(1) to (4), F11); the Act says nothing of a copy of anything that is not a registered law or explanatory statement (F26). Case: "Is this copy an authorised version". Asserted.
34. In proceedings in a court or tribunal proof is not required of the matters section 15ZB(1) lists. Case: "Is proof of the matter not required in court". Asserted.

## Cross-references

`lga-provisions.l4` (the provision index) and `lga-xrefs.l4` (the cross-reference rows) are written by scripts kept outside the deposit; no row was typed by hand when they were written.
Rows of `lga-xrefs.l4` were corrected by hand on 27 December 2026; the script that writes the file was not changed or rerun, so a regeneration may write the old values again and has to be checked first.
Five labels were corrected.
The script gives a line that has no letter of its own to the last lettered line before it, so the Note at line 333 was labelled 15D(1)(b)(iv) (now 15D(1)), the closing words at line 359 were labelled 15DA(3)(e)(iii) (now 15DA(3)(e)), the Example at line 436 was labelled 15L(1)(f) (now 15L(1)), the Note at line 502 was labelled 15Q(2)(h) (now 15Q(2)), and the closing words at line 758 were labelled 42(3)(c)(ii) (now 42(3)); the targets were right and nothing reads the labels (C1-F17, C2-F11, C4-F14).
Eight pinpoints were corrected to carry their subsection where the text says "paragraph (c)" and the like of the citing subsection: the rows for lines 576, 626 (two), 645, 649, 656, 701 and 984 of the text now read (5)(c), (4)(a), (4)(e), (1)(a), (2)(a), (5)(a), (3)(b) and (2)(b) (C3-F13, C5-F14).
The words printed for the reference at line 579 are now "paragraph (2)(q) of that definition", the text's own words (C3-F11).
Two rows still have a pinpoint that is a paragraph letter alone where the text says a paragraph of the citing subsection: the rows for lines 199 (section 8(8)(e)) and 233 (section 11(2)(d)) of the text.
The script reads each in-scope line, finds every citation of a section, subsection, paragraph, Part, Division, Chapter or Subdivision (and "this Part"-style references), and looks the target up in the index it built from the text's own headings.
A reference to another Act is a row of its own kind and is not resolved.
Counts by kind: 163 section, 104 same section, 10 Part, 27 this container, and 17 references to other instruments; 304 rows in all.
4 of the rows point at a provision outside the scope; they are rows like any other with the scope shown as "out of scope".
Every row in the module resolves: its target is in the index and its pinpoint, where it has one, is present in the text; the module's tests assert that for each row and for the count.

## Time module

`lga-time.l4` imports only the prelude and `daydate`; `lga-tests-time.l4` asserts it (220 assertions, each answer worked out by hand from the text, with the boundary cases on both sides of every limit).
It holds every date, period and count the in-scope text states: days after an event (F01), months and years after a day (F02), counts of sitting days against a calendar given as an input (F03, F04), the period of s 46(2), the six months of s 48(1), the events of ss 48A to 48D (F08), the sunsetting day of s 50(1) and (2), and the days of ss 51, 51A, 52 and 53.
Every other module calls it and restates none of it.
A computation that does not close answers `NOTHING` and a test asserts that.

## What the stable binary does not accept

The encoding is written for the stable build (1.6.98) and compared with 1.6.110.
Where a skill page or the brief describes a construct the stable binary rejects, the binary governs.

**Stated in the brief or the dialects page, and not re-tested here:**

- No section-level `GIVEN`: every rule has its own `GIVEN`.
- `REFUSE`, and `#ASSERT REFUSED` with its `BECAUSE`: a case the text does not cover is `NOTHING` in a `MAYBE`, and a test asserts it.
  Since 27 December 2026 thirteen published questions use `REFUSE`, and `lga-cases-seat.l4` and the four `lga-tests-mend-*.l4` files have `#ASSERT REFUSED` lines for them (see the notice at the top).
  That needs main build 109 or later: build 1.6.98 cannot read this folder, and the lines of this file that name it describe how the encoding was written and checked before 27 December 2026.
- No opaque `DECLARE` (a type with no body), no `@lang` line, no sets, and no `TYPICALLY` on a record field.
- No `YMD`: dates are written `Date day month year`.
- Each `#ASSERT` must sit on one line.
- `IMPORT` finds only modules in the importing file's own folder; a name defined in two imported modules cannot be used at all, so every rule and constructor name here is unique across modules.

**Found while writing, each hit once (loud unless it says silent):**

- Silent: `NOT x IMPLIES y` parses as `NOT (x IMPLIES y)`; write `(NOT x) IMPLIES y`. A test caught it in `s 15J(2)`.
- Silent: `Date 29 2 2023` is read as 1 March 2023 (an impossible day rolls forward), while `add months` and `add years` clamp to the last day of the month (`add months (Date 31 8 2025) 6` is 28 February 2026); the time module checks that the day number survives before it answers.
- `NOT a AND b` must be bracketed.
- A `LIST` used as a function argument must be in brackets: `f (LIST a, b)`.
- A list of records written with a comma at the start of each line fails on indentation; write `LIST` and then bracketed items.
- `ELSE IF c THEN a ELSE CONSIDER ...` fails on indentation; put the `ELSE` on its own line and nest the `IF` or `CONSIDER` under it.
- Comparing two `DATE` values in a module that imports only `prelude` fails with "multiple definitions" for `__GEQ__` or `__LT__`; `IMPORT daydate` (directly, or through `lga-time`) makes the comparison resolve.
- `NOTHING EQUALS x` is a parse error; put the `MAYBE` on the left of `EQUALS`.
- Three names were defined in two modules and were renamed after a scan of every module (`any other document for section 15Z`, `any other error for section 15X(4)`, `an initial explanatory statement to be delivered under section 39`).


## What `check.sh` prints

From the encoding folder, with `L4` set to the 1.7.124 `main` build, on 2026-12-27, after the mend and with the thirteen questions refusing:

```
  726 quote lines
  l4 1.7.124 (main, 78e7e3b, 2026-12-27)
                                                errors warnings satisfied  failed refused
  lga-authorised.l4                                  0        0         0       0       0
  lga-cases-seat.l4                                  0        0       191       0       0
  lga-compilations.l4                                0        0         0       0       0
  lga-defs.l4                                        0        0         0       0       0
  lga-drafting.l4                                    0        0         0       0       0
  lga-instruments.l4                                 0        0         0       0       0
  lga-nouns.l4                                       0        0         0       0       0
  lga-provisions.l4                                  0        0       115       0       0
  lga-register.l4                                    0        0         0       0       0
  lga-repeal.l4                                      0        0         0       0       0
  lga-scrutiny.l4                                    0        0         0       0       0
  lga-seat.l4                                        0        0         0       0       0
  lga-sunset.l4                                      0        0         0       0       0
  lga-tests-authorised.l4                            0        0        98       0       0
  lga-tests-compilations.l4                          0        0       173       0       0
  lga-tests-defs.l4                                  0        0       147       0       0
  lga-tests-drafting.l4                              0        0        25       0       0
  lga-tests-instruments.l4                           0        0        90       0       0
  lga-tests-mend-A.l4                                0        0       119       0       0
  lga-tests-mend-B.l4                                0        0       106       0       0
  lga-tests-mend-C.l4                                0        0        48       0       0
  lga-tests-mend-D.l4                                0        0        65       0       0
  lga-tests-register.l4                              0        0       194       0       0
  lga-tests-repeal.l4                                0        0        56       0       0
  lga-tests-scrutiny.l4                              0        0       121       0       0
  lga-tests-sunset.l4                                0        0        82       0       0
  lga-tests-time.l4                                  0        0       220       0       0
  lga-time.l4                                        0        0         0       0       0
  lga-xrefs.l4                                       0        0       323       0       0
  TOTAL                                              0        0      2173       0       0
PASSED
```

The exit status was 0, and `check.sh` printed no problem line.
The first run, on 2026-11-11, with the 1.6.98 build as `L4` and the 1.6.110 build as `L4_MAIN`, found 25 modules, 0 errors, 1786 assertions satisfied, 0 failed and 0 refused, and every module had the same four counts on 1.6.110; that comparison was not re-run.
Since that run the mend added `lga-tests-mend-A.l4` (119 assertions), `lga-tests-mend-B.l4` (106), `lga-tests-mend-C.l4` (48) and `lga-tests-mend-D.l4` (65), and raised `lga-tests-repeal.l4` from 50 to 56, `lga-tests-scrutiny.l4` from 109 to 121 and `lga-tests-time.l4` from 204 to 220, and the refusals raised `lga-cases-seat.l4` from 176 to 191; the other files have the counts they had, which makes 387 more assertions and 2173 in all.

`python3 -I srcrefs.py check ../../registers/source-bundle/C2004A01224.txt lga-*.l4` and the same with `--strict` were run from the encoding folder when the encoding was written.
`srcrefs.py` is not in the folder and was not run after the mend, and `encoding.json` says so under `checks`.

## What needs doing before the encoding is worth relying on

- A domain expert has to read every rule against the authorised text: this encoding was written from a converter's plain-text rendering, by one agent working alone, and the mend of 27 December 2026 was made by three agents working from the independent read's claims; a second read has covered part of the mended rules (see the notice at the top).
- The forks above are the places where the text can be read two ways; each needs a ruling.
  The 40 numbered forks (F01 to F40) and the site lists under F09, F19 and F20 are the ones recorded, not a proof that no more exist: the mend added sites the lists had missed (F09: ss 15D(3)(a) and (b), 15D(4), 16(3)(b) and (c); F19: ss 12(1A) and (2), 15H(1) and (2), 15L(1) and (2), 15R(1), 15T(1) to (3), 42(1) to (3); F20: ss 15V(1) to (5), 15ZB(4), 41), and s 17(2), s 17(3) and s 15ZA(5)(c) to (e) also answer NOTHING outside their wording and are in no list.
  Readers on 27 December 2026 found eight readings that are not yet in the register: section 15A(5), "subject to this Act and the rules"; section 12(4), no contrary provision; section 14(1)(b), other writing as in force at a fixed time after commencement; section 14(1) and (2), where the contrary intention may appear; sections 15R(3) and 15T(2)(a), a last day that falls on a weekend (the Acts Interpretation Act 1901 is not among the sources); `s 15R(4): section 15R applies`, NOTHING where the rules do not exempt the instrument; section 48C(1)(b), "alone or in conjunction with other provisions of the instrument"; and section 52(1), "within 18 months before that sunsetting day".
- What the mend of 27 December 2026 left open:
  - The seat question `On what day is my amending instrument repealed` still takes the last day of disallowance as a date the officer types, counting the 15 sitting days from the calendar (from the laying of the correct version where section 15DA(3)(b) applies, as the input now says); the layer-1 rule `the last day on which a legislative instrument may be disallowed in a House` does that count for one House (F28, C4-F3).
  - Section 15Q(4) says a compilation need not be "prepared or lodged"; it does not say that one lodged anyway need not be registered, and F34 keeps the duty to register it (C2-F2).
  - Section 13(2) answers `JUST FALSE` where its condition is unmet, on the ruling of 2026-11-04; the other reading, `NOTHING`, is in F36 (C1-F12).
  - Where a certificate, a declaration, Part 3 or section 54 displaces section 50, the seat gives no day and the officer takes it from the displacing provision; only a section 53 resolution is answered with a day, and not even that where a certificate or declaration issued after the resolution displaces it (F22, C5-F4, G1).
  - `s 15V(1) and (2)` never asks whether the change is an editorial change within section 15X(2); it asks only whether the First Parliamentary Counsel considers it desirable.
  - After a rectification whose correct version has not yet been laid, `Am I barred from making the same instrument again under section 46` is right only if the officer gives, as the last day for laying, the last day for laying the correct version; the input says so, and the basis is section 15DA(3)(c) (line 353), "section 46 applies as if the instrument had been registered at the time of the rectification".
  - Twenty-seven exceptions are called by no rule and no seat question, only by tests, as the orphan script of 27 December 2026 listed them after the second pass (the script is not in this folder): `s 8(7)`, `s 13(1)(a)`, `s 13(1)(c)`, `s 13(2)`, `s 15A(5)`, `s 15DA(3)(b)`, `s 15DA(5)`, `s 15Q(3)`, `s 15ZA(5)`, `s 15ZB(3)`, `s 15ZB(4)`, `s 15ZB(5)`, `s 19`, `s 41`, `s 47(4)`, `s 48A(3)`, `s 48B(3)`, `s 48C(3)`, `s 48D(3)`, `s 51(4)` (its two functions, in `lga-sunset.l4` and `lga-time.l4`), `s 51A(3)`, `s 53(2)(b)`, the two notes to section 53, and the day rules of `s 48C(2)` and `s 48D(2)`.
    The F09, F19 and F20 rows and the comment above each function give what each answers; a sentence in the `@desc` of a seat question reaches the officer for `s 15DA(3)(b)`, `s 15ZA(5)` and `s 47(4)` (F39, F40), and the first input of `Is my instrument disallowed` also names section 51(4), telling the officer to answer yes where it takes the instrument out of section 42.
    `s 48(2)` is also called by nothing but a test: `s 48(1)` tests the House's approval itself and answers the same.
  - `s 52(4)` is an exception to `s 52(3)` that neither `s 52(3)` nor its seat question calls, and `s 48E(2)` is not called by `s 48E(1)`; a checker of the independent read ruled the first not a fault, and F24 and the comment above `s 48E(1)` say why the second is not called.
  - The `-- jural:` line of `s 15H(2)` names a holder, the person lodging, that the text does not name.
  - The seat question on section 44(1) names an input `the enabling legislation authorises the body or scheme to make the instrument`, shortened as the input of the section 54 question was before the mend (C5-F15).
  - Two rows of `lga-xrefs.l4` keep a pinpoint that is a paragraph letter alone (see Cross-references), and the script that writes that file has to change before it is run again.
- The rules, the regulations and other Acts the text hands things to are not among the sources: the formats and indications the rules prescribe, the information the regulations prescribe, the section 61A rules, the Acts Interpretation Act 1901 and the Parliamentary Counsel Act 1970 are plain inputs, never looked up.
- The sitting-day calendars are inputs; nothing here knows when the Houses sit. The seat asks for the position of a day in the calendar, which the officer must count correctly.
- The open-textured words ("as soon as practicable", "considers", "appropriate", "reasonably practicable", "spent or no longer required") are plain inputs and are not decided, except that section 17(1)(a) and (b) qualify the consultation the duty is about, so the rule for s 17(1) takes neither as an input and decides neither (F27).
- Section 52(1)'s "first possible day" is an input (F18).
- The seat questions have not been shown to an officer: the `@desc` wording has not been tested on a reader.
- A deploy to a service has not been tried.

