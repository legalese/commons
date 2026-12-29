# NOTES: Title 4 of the United States Code, all 47 sections, row `legalese-sonnet-5.6-title4`

**This row is not finished, and a further reader would probably find more faults in it.**
Four readers in two rounds, two each time, looked for people whom the rules would tell something wrong, and both rounds found faults at about the same rate (section 5).
No lawyer has read it.
**It publishes no question:** three attempts at plain-language questions failed (section 2).
**It needs an unstable build of `l4`:** the newest release, build 126 of 28 December 2026, gives an error on 33 of its 128 files (section 8).
What is still open is listed in section 6.
Every reading and every design choice here is Claude's, taken on 28 December 2026 or, for the older parts, on 17 and 18 December 2026: assumed, not ruled, and waiting for review by Meng.

## 1. Which row to use

**A person with one question about one section is better served today by reading the section.**
A model that only read the statute matched the reference on 243 of 246 questions; these rules matched it on 197, and most of the rest had no rule to ask or got no answer (section 8).
That was before the law files were mended a last time (section 5), and the questions have not been put again since.
The rules are for somebody who wants to ask many cases, to see why an answer comes out as it does, or to check the statute itself.

Of the two rows, a newcomer should use this one.
The older row, `legalese-sonnet-5.5-t4-selected`, covers 14 of the 47 sections, three of them only in part, and stays as it was for anybody who already uses it.
Its known faults are listed at the head of its own `NOTES.md`; they are mended here.

## 2. Seats

The law files (`t4-*.l4`) say what the law says, from nobody's seat, and publish no question.
**There is no seat file in this row, and that is an exception to the encoding guide.**
Plain-language questions over the law files were written three times on 28 December 2026, and every time readers found that they tell people something wrong.
They were tried and are not published.

| Attempt                                                                                         | Questions | What fresh readers found                                                             | What two judges upheld                                                         |
| ----------------------------------------------------------------------------------------------- | --------- | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| 1. Eight seat files, one for each kind of person                                                | 125       | 41 faults; after one mending four other readers found 59, in 83 of the 125 questions | not put to judges as a whole                                                   |
| 2. Twelve of the 125, drawn by lot, in the old wording and in a new one that leaves nothing out | 12        | 18 faults in the old wording, 20 in the new                                          | 17 of the 18 and all 20; people met about two and a half times as many prompts |
| 3. Five questions written anew, each over its lines in `limits.csv`                             | 5         | 70 faults                                                                            | 69; in 25 of them both judges say that an ordinary person gets a wrong answer  |

The five of the third attempt, with the wrong answers on which both judges agree: whether a flag may stay out at night or in the rain (2), whether it must be at half-staff after a death (5), whether the State that a retired person left may tax the pension (7), whether a State may tax what somebody earns on federal land (4), and whether a State or city may tax a mobile phone bill (7).
In the third attempt 23 false claims were mixed in, and both judges turned down all of them.
A question was to be published only if no upheld finding shows an ordinary person who gets a wrong answer; that bar is assumed and not ruled.

For the next author: of the 14 wrong answers on night, half-staff and pension, 9 came from a list of choices whose words were narrower or wider than the statute's, or where two choices were true for the same person.
"A company pension", for example, lost a driver with a union pension.
That is one reader's count, and nobody has checked it.

## 3. How it was made

1. Six agents (Claude Sonnet 5.6) each wrote some of the 36 sections that had no encoding, once and without tools, and then mended them with the compiler and a check on quotations and numbers. The other 11 sections come from the older row.
2. Two readers (Claude Opus 5.6) who had not written the rules looked for faults. Their findings were put as neutral questions to two judges who saw only the statute and the notes that a question quoted. The faults were mended.
3. Two new readers, who did not see the first list, looked again. Their findings went to two new judges and were mended where both judges upheld them.
4. Two agents who had not seen the rules listed, from the statute and all its notes, every place where something else changes the answer of a section. The joined list is [`limits.csv`](limits.csv). The rules were tested against it and mended once more.
5. Then the mending stopped.

## 4. The list of limits

`limits.csv` has one line for each of 286 limits: the section that is limited, what limits it, the lines, the words that do it, a story, a question, the answer of the section read alone, the answer of the whole, the test that covers it, and what the rules answered before the last mending.
Anybody can check it against the statute without reading L4.
Line numbers are those of `registers/source-bundle/usc04.txt`; with an `n`, of `usc04-2024-with-all-notes.txt` there; with a `t`, of `usc01-chap1.txt`.

The two agents worked apart.
125 limits are in both lists, 146 only in the first and 15 only in the second, so a third agent would probably find more.

Before the last mending the rules answered 165 of the 286 rightly and 90 wrongly, refused or said that they left the point out for 19, and had no rule for 12.
A judge who saw only the statute and its notes looked at 30 of the 90, drawn by lot and mixed with 10 right answers, upheld 29 of the 30 as faults and passed the 10.
Of the 29, 18 can mislead somebody today, and 6 of those are about money or a legal duty; most of the others are about the manners of the flag.
85 of the 90 are mended, some only by words in the question.

## 5. What the readers found

|                                                                                                                       | First round | Second round |
| --------------------------------------------------------------------------------------------------------------------- | ----------- | ------------ |
| Questions put to two judges                                                                                           | 23          | 25           |
| Both judges contradict a plain answer of the rules                                                                    | 12          | 11           |
| Both contradict it in part (two rules disagree, or one of two readings offered is wrong, or an open point is settled) | 5           | 5            |
| The rule refuses, and both judges have an answer                                                                      | 1           | 3            |
| The rules are upheld, or the judges differ                                                                            | 5           | 6            |

The second round looked at the rules after the first mending, and none of its findings repeats one of the first round.
The questions were chosen from the findings by the one who led the work, so the table shows that there were faults and not how many there are.

### What the questions showed about the law files

Many of the faults found in the first two attempts at questions (section 2) lay in the law files, where no way of asking can reach them.

So three readers sorted everything found, and every name in the law files was set beside the words of the statute by program.
**98 faults lay in the law files:** 27 open points that the rule does not call open, 20 answers of yes or no that say more than the rule works out, 17 lost limits, 13 facts that the rule needs and does not ask, 9 words of the statute replaced by near ones, 6 missing cases, 5 facts taken as of the wrong day, and 1 other.
Two judges who saw only the statute and the rules upheld 22 of 24 drawn by lot, and turned down false claims mixed in with them.
97 are mended; their tests are marked `law-<id>` in `limits-s*.l4`.
One was taken back, because both judges found the rule right (the support activity in the Capitol that a committee has designated).
On another, that section 73 is asked for one office at a time, the judges differed; it stays, because the text speaks of "any or all the public offices".
Of about 3,900 old test cases that gave an answer, two refuse since the mending: draping and carrying a flag by a person who is bound by regulations of an executive department.

A reader of the whole change then found 15 faults in it, seven of them places where the mending had made a rule worse.
Ten are mended with a test that failed first (marked `whole-<n>`) and five in words only; in four of them a part was left:

- pay for service as a Member of Congress is not told apart from other federal pay, because section 113 says "any compensation paid by the United States to such Member";
- a body that is no civilian, such as a city hall, is still refused on half-staff;
- a private flag under a Governor's proclamation is still refused;
- the gain or loss from an offense under section 3 is still asked for in a question whose answer it never changes.

The rules of section 6 refuse a body outside section 5 before they look at the facts, also where the answer might be no for anybody; nobody has looked into that.

**No fresh reader has seen these last mends.**
Every round of reading so far has found faults, so one more would probably find some too.

## 6. What is open

**Known and not mended.** Five limits, because the rule was judged right or the text leaves no better answer: 3-2, 6-17, 6-19, 6-21 and 7-29 in `limits.csv`.
Twelve limits have no rule at all; their line in `limits.csv` says so.

**Open readings on which two judges differed.** The rule asks the user or refuses, or the question should go to a lawyer:

- whether section 111(b) keeps the State of work from taxing pay at a dam on the Columbia River;
- whether section 3 is "an Act of Congress applicable exclusively in the District of Columbia", which decides whether a court may go above the fine of $100;
- whether section 4 asks a man who is present and silent during the Pledge to take off his cap;
- whether section 123(c) keeps a customer from invoking section 117(b);
- whether a State flag may fly to the right of the flag of the United States in a group (section 7(e) against 7(f));
- whether section 6(c) reaches a flag that is shown indoors;
- whether section 8(j) lets anybody but the persons that it names wear a flag patch;
- what the note on airports takes away from a State that taxes aircraft fuel.

**Open points from that last reading.** The rule refuses, or asks the user to take a side:

- whether an oath taken for an earlier term of the same office serves for a later one (section 101);
- whether a notice under section 121 still binds after the customer's use has come back to the address and the customer has given it again;
- whether a contract with no fixed end has a "remaining term" (section 122(b));
- whether section 116(c), which speaks of taxing situs, also takes prepaid and air-ground service out of section 123(b) and (c);
- whether a person or body that is no civilian, such as a city hall, is told anything by section 7(m) about its own flag;
- whether a Governor's proclamation binds a flag that is not at a Federal installation;
- on what day a person must be a Member of Congress for section 113(a): the questions take the day the pay was paid or the amount received, and the text names none. Pay for service as a Member that is paid after the person has left is the hard case.

**For a lawyer to look at first.**

- Section 115 is read as keeping every State but the State of residence from taxing pay earned at Fort Campbell. The sentence has no "only"; its heading says "Limitation on State authority".
- Section 141 is read as covering only papers on Territories from which States were formed, also for "additional papers of like character".
- An affirmation counts as the oath of section 101, by 1 U.S.C. 1.
- A State's tax on fuel that a tribe sells on its reservation gets a refusal, because a court of appeals has decided the question and the text does not.
- The Memorial Day rule and the thirty days for a former President conflict after noon, and the rules refuse.
- Only some of the questions on the flag ask whether the thing is "the flag" as section 5 defines it, and whether the person is bound by the regulations of a department.
- Proclamation 3044 is applied to the question whether half-staff is required for a death, and not to the question on its last day.
- The question on income tax under sections 106 to 110 answers yes to a tax that falls harder on federal pay; the words point to section 111, whose question answers no.

**From the questions that were taken out, also for a lawyer.**

- Whether a State taxes federal pay unequally "because of the source of the pay" (section 111(a)) is asked of the taxpayer, who may not know it.
- The eight kinds of pension plan in section 114(b)(1) are asked as one yes or no, and so are the three facts that make a serving carrier in section 120.
- An address that the customer supplied and that lies outside the licensed service area, or in another jurisdiction than the true one, gets no answer (sections 117(b), 122(a) and 124(8)(B)).
- Section 121(a)(2)(B) does not say whether the provider's chance to show that it is right comes before the notice; the user chooses.
- The oath of section 101 is tested by comparing the words; a finding that another form still counts is an input.
- Whether an order of the President reaches a private person's flag is asked of that person, and "neither" gets a refusal.

**Known weak points of the law files.**

- `t4-s104.l4` asks about a civil airport in two places, and nothing refuses answers that contradict each other.
- `t4-federal-areas.l4` takes "a tax to which section 104 applies" as an input, though `t4-s104.l4` works it out from facts.
- The question on the greatest punishment under section 3 gives $100 and thirty days also for a day before 30 July 1947, on the reading that keeps the figure of the text.
- `t4-s005.l4` and `t4-flag-stars.l4` both work out sections 1 and 2.
- The printing questions on section 145 name their dates only in the words of the question.

**Not in the scope.** The Internal Revenue Code and ERISA sections that section 114 cites, the Internet Tax Freedom Act and Executive Order 10834's attachments are inputs.
The Freedom to Display the American Flag Act and the law on motor vehicles of Members of Congress, both printed as notes, have no rule.
Rules of titles other than 1 and 4 that change a word of Title 4 were not looked for, except where a reader named one.

## 7. What the text turns out to say

These were met on the way; each is a defect or a gap in the statute and not in the rules.

- **Section 7(c) and (g):** no other nation's flag may be displayed "equal" to that of the United States, and flags of nations are to fly from staffs "of the same height". A hotel that flies two nations' flags breaks one of the two.
- **Section 7(e) and (f):** the flag stands "at the center" of a group, and no State flag may stand to its right.
- **Section 7(m):** on Memorial Day the flag is at half-staff "until noon only", and for thirty days after the death of a former President it "shall" be at half-staff.
- **Section 119(b) and (c):** a provider must take up the changes only "for each State that issues notice", so a notice by a designated database provider starts no deadline; and a late notice starts one that has already passed.
- **Section 120(a) and (b):** the protection is given where nobody "provides an electronic database", and lasts until six months after one is provided.
- **Section 121:** a body that is not a State needs the consent of the other jurisdictions "within the State", which means nothing for the District of Columbia. The section has a subsection (a) and no (b).
- **Section 123(b) and (c):** charges that the provider can tell apart may not be taxed, but the customer may not say so unless the provider chooses to help.
- **Section 125:** the sections fall from the entry of a judgment, but only once it can no longer be appealed.
- **Section 145:** 420 copies, for up to eight bodies in each of fifty States and the Territories and Possessions; the last ones named may go without.
- **Section 142** lifts the Classification Act of 1949, which has been repealed.

## 8. Checks

- Every file type-checks and all 4,298 assertions hold with the prereleases `unstable-20261228-989d3ef`, which is the one that CI uses, and `unstable-20261228-d477316`, the newest on 29 December 2026. `check.sh` passes with both on Linux, run that day on the files as deposited.
- **The released versions do not read the whole row.** Builds 124 and 126 of `main`, run over every file on 29 December 2026, read the same 95 of the 128 files and give an error on the other 33. Nineteen of the 33 change one field of a record with `BUT WITH`, which `main` does not read yet; thirteen import one of those; and `tests-s101.l4` uses one name twice, which `main` calls ambiguous. Five of the 33 are law files: `t4-federal-areas.l4`, `t4-s119.l4`, `t4-s122.l4`, and, through them, `t4-retirement-income.l4` and `t4-mobile-sourcing.l4`. Every assertion in the 95 holds there too.
- `bare-duties.py` lists nothing: the row has no duty rule (`MUST`, `MAY` or `SHANT`). A duty in the statute is a function that answers whether somebody must do the act.
- `tests-s*.l4` and the five older `tests-*.l4` test the law files, `t4-test-independent.l4` was written by another session before it had read the older rules, `limits-s*.l4` holds a test for 274 of the 286 limits.
- 250 questions, written by two agents from the statute alone, were answered by two others apart; the 246 on which those two agreed were put to the rules by agents who saw only the names and inputs of the questions. The rules matched 190 before the mending and 197 after it. After the last joining of definitions the same calls were put to the files of this row, and all 250 answers were the same. After it 4 answers count as wrong: in one of them (an affirmation under section 101) the rules are probably right and the reference is not, one is the right date in another format, and in two the caller asked the rule in one way only. The other 45 had no rule to ask or got no answer. A model that only read the statute matched 243.
- The proofs of the older row have not been run again on these rules.

## 9. Departures from the guide

- There is no seat file and no published question (section 2).
- The law files take records and, in some places, lists; no question with plain inputs is published over them.
- Several files on sections 116 to 126 each declare their own record of a tax and of a court judgment, so the same facts are written in more than one way. One shared file would mend that.
- No priorities or requirement ledger.

## 10. Before anybody relies on this

A lawyer reads the rules against the statute, beginning with the list in section 6.
Somebody who has not seen this file makes a third list of limits.
The proofs are run again.
