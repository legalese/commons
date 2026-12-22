# NOTES — Turkish Civil Code (Law No. 4721 / TMK) — Inheritance & Reserved Shares

## About this review (2026-12-22)

The contributor `mfurkanakinci` made this encoding.
It was reviewed for Commons on 2026-12-22 with the help of Claude, an AI model, and **nobody has reviewed the encoding or the review as a whole**: every reading of Turkish law in the fork register, the decisions and the changes below is a question for a lawyer, not a ruling.
The fixes sit on top of the contributor's own commit as separate commits, so that their commit and authorship stay.
Where the text does not settle a reading, the contributor's reading stays the default and the other reading is recorded in the fork register; the section "Changes made on review" lists each change with its old and new answer.
The deposited statute text is the contributor's, exactly as fetched; nothing under `../../registers/` was changed.

## Method

- **Sources.** The contributor deposited an extract of nine articles of Law No. 4721 from Mevzuat Bilgi Sistemi (`../../registers/source-bundle/tr-4721-tr.txt`, 71 lines, retrieved 2026-12-20) and a companion file with Articles 505 and 506 as first enacted and Articles 1 to 3 of Law No. 5650 (`tr-4721-historical-tr.txt`, 35 lines).
  Line numbers (`src:N`) in this file and in the L4 are lines of the first file; `src:tr-4721-historical-tr:N` is a line of the second.
  The deposit has no paragraph numbers; the paragraph numbers used here follow the layout of the lines and, where there is one, the deposit's own cross-reference (the amendment notes at lines 50 and 60).
- **Structure (the contributor's).** A domain module of nouns, one rules module, one seat module for the heir, the spouse and the descendant that calls the rules, and a tests module whose header says that each expected value is derived by hand from the deposit.
  Each rule carries an `@ref` with a `src:` locator and the quoted lines, checked by `srcrefs.py`.
- **How the review worked.** Read every file against the deposit; ran every module on three builds of `l4`; for each point, wrote the test from the words of the articles first and kept the failing run; then made the smallest change, in its own commit.
  Tests added on review are in `tr-4721-tests-review.l4`.
  A contributor's test was edited only where its call had to change with a new signature, where its expected value had to name a reading, or where its comment said the wrong thing; each such edit is listed below.
- **Dialect.** The target is `main` (`encoding.json`): the files read the same on `main` 1.7.119 and on the unstable builds, and use no `REFUSE`.

## Scope

**Encoded** (each paragraph's disposition is in the coverage table):

- Articles 495(1), 496(1)-(3) and 497(1) as the family that survives: the input `blood relatives` names which class and which configuration of it; Article 497(2) as to who inherits, and 497(5) as to the spouse's share, where only descendants of the grandparents beyond their children are left.
- Article 495(2) and (3) for a claimant who is a child: the descendants' part divided equally by a head count (a child who died first and left descendants counts one).
- Article 496(1)-(3) for a claimant who is a parent, and for brothers and sisters before 10 May 2007 (their part of the second parentela's part, divided equally by a head count).
- Article 499 (the surviving spouse's share in each class, and everything to the spouse where none of the grandparents or their children is left: nobody else, or only cousins and more remote descendants of grandparents).
- Article 505(1)-(2) (what may be disposed of by will), Article 506 items 1, 2 and 4 and item 3 as first enacted with its repeal from 10 May 2007 (the two vintages), and Article 507(1) as the unit of every figure (fractions of the estate as at the day of death).
- Article 560(1), with the claimant's reserved share worked out from the claimant's relationship (added on review).

**Not encoded:**

- The individual shares of grandparents and of lines below them (Article 497(2)-(5)): the questions give the grandparents' class as a total, and a grandparent has no reserved share under Article 506.
- The individual shares of a descendant who takes the place of a dead child, and of nieces and nephews: they need the family tree, which the inputs do not give.
  The reduction question says so where the dispositions exceed the disposable part; where they do not, it answers "dispositions within disposable portion", because Article 560(1) then has nothing to reduce whatever the share is.
- Article 498 (children born outside marriage), Article 507(2) (what is deducted to reach the net estate: the questions take fractions of the net estate), Article 560(2) (how to read a disposition that mentions the heirs' shares).
- Other articles of the Code that the contributor's scope note or an answer names and that are not in the deposit: State escheat (Article 501), disinheritance (Article 510), the order of reduction among several dispositions (Article 570) and the time limits on a reduction claim (Article 571).
  Their text is not here and no row below is made for them.
  Only two of them appear in an answer: Article 501, in the two State-escheat answers, and Article 571, in the name of the answer that a reduction claim is available ("if still in time: the time limits of Article 571 are not applied").
  The contributor's scope note named Articles 510 and 570 as out of scope; no answer and no rule mentions them, so nothing in the encoding says that they are not applied.
- The law before 1 January 2002: the encoding answers "not covered".
- No money is computed: every figure is a fraction of the net estate.

## Seat

The primary seat is `tr-4721-seat.l4`: the heir, the surviving spouse or the descendant who asks what the shares are and whether a reduction action is open.

## Provision coverage table

One row for each paragraph of each article in the deposit, 27 rows in all: 20 for the nine articles of `tr-4721-tr.txt` and 7 for `tr-4721-historical-tr.txt`.
The deposit holds only the articles it holds; the Code has many more.
Dispositions: `encoded` (a rule, an option or an input carries it), `inert` (a heading, a title or a note with nothing to compute), `out-of-scope` (with the reason), `deferred` (operative and encodable from the deposit, not done).
Dispositions on this review's rows were decided by Claude 2026-12-22, pending Meng's review.
The first two lines of `tr-4721-tr.txt` (the title and the dates of acceptance and publication) and lines 1 and 3 of the historical file are titles and headings: `inert`.

### Art. 495 — A. Kan hısımları (lines 4-9)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 495(1) | 6 | encoded | The first parentela is the descendants: the option `first parentela (descendants survive)` of the input `blood relatives`. |
| 495(2) | 7 | encoded | Children inherit equally: a child claimant's statutory share is the descendants' part divided by the head count `children sharing the descendants' part equally` (added on review). |
| 495(3) | 8-9 | encoded in part; out-of-scope in part | Encoded as the meaning of the head count: a child who died first and left descendants counts one. Out-of-scope: the share of the descendants who take that child's place needs the family tree; a grandchild claimant gets "dispositions within disposable portion" where the dispositions are within the disposable part (nothing to reduce, whatever the share) and "claimant's reserved share not computed" where they exceed it. |

### Art. 496 — II. Ana ve baba (lines 11-17)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 496(1) | 13-14 | encoded | With no descendants the parents inherit, equally: the second parentela options with a living parent; a parent claimant's statutory share is a half (all, where nobody is left on the other side). |
| 496(2) | 15-16 | encoded in part; out-of-scope in part | The dead parent's place is taken by their descendants at every degree: the options with brothers, sisters, nieces and nephews; a brother or sister claimant's share is the line's part divided by a head count (before 10 May 2007). Out-of-scope: nieces and nephews and lower lines need the family tree. Fork F1 and limit F3. |
| 496(3) | 17 | encoded | Nobody on one side: everything goes to the other side: the option `one parent survives, no heirs on other side`. |

### Art. 497 — III. Büyük ana ve büyük baba (lines 19-32)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 497(1) | 21-22 | encoded in part; deferred in part | First sentence (who inherits: with no descendants, parents or their descendants, the grandparents): the option `third parentela (grandparents or their children survive)`, which carries the spouse's three-quarters (Article 499) and no reserved share for the grandparents (Article 506), and the option `third parentela: only descendants of grandparents beyond their children survive (cousins and below)` for a family with no grandparent and no child of a grandparent, in which, with no spouse, the relatives have the whole estate and, with a spouse, the spouse has it (Article 499, last words of item 3). Second sentence ("Bunlar, eşit olarak mirasçıdırlar", line 22: they inherit in equal parts): deferred, for the reason given at 497(2): the questions give the class as a total, so no grandparent's own share is computed. |
| 497(2) | 23-24 | encoded in part; deferred in part | A dead grandparent's place is taken by their descendants at every degree. Encoded as to who inherits: the option `third parentela: only descendants of grandparents beyond their children survive (cousins and below)` is the family in which only such descendants are left. Their individual shares are deferred: the questions give the third parentela as a total, and a grandparent or a cousin has no reserved share, so no answer needs them. |
| 497(3) | 25-26 | deferred | A grandparent on one side dies without descendants: the share goes to the same side. Same reason as 497(2). |
| 497(4) | 27-28 | deferred | Both on one side die without descendants: everything goes to the other side. Same reason as 497(2). |
| 497(5) | 29-32 | encoded in part; deferred in part | With a surviving spouse a dead grandparent's share goes to their child, else to the grandparent on that side, else to the other side. Encoded in its effect on the spouse's share only: by Article 499(3) the spouse has everything where no grandparent and no child of a grandparent survives (the option `third parentela: only descendants of grandparents beyond their children survive (cousins and below)`). The paragraph names no cousin; whether it also passes over a child who died leaving descendants, where a grandparent survives on that side, is open (open question 9) and changes no figure. The individual shares among the relatives are deferred, for the reason given at 497(2). |

### Art. 498 — IV. Evlilik dışı hısımlar (lines 34-37)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 498 | 36-37 | out-of-scope | Children born outside marriage inherit from the father's side like relatives within marriage. The questions take the surviving relatives as the person describes them (the option chosen), so no rule decides who counts as a relative. The contributor's note called this "inert". |

### Art. 499 — B. Sağ kalan eş (lines 39-46)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 499 (one paragraph: introduction and items 1-3) | 41-46 | encoded | The spouse's share by class: a quarter with descendants (item 1, line 43), a half with the parents' class (item 2, line 44; fork F2), three quarters with grandparents and their children (item 3, lines 45-46), everything where none of these exist (the last words of item 3): the families of the options `third parentela: only descendants of grandparents beyond their children survive (cousins and below)` and `no blood relatives in first three parentelae`. `Articles 495-499: surviving spouse statutory share`. |

### Art. 505 — A. Tasarruf edilebilir kısım (lines 48-53)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 505(1) | 50-52 | encoded | A person with descendants, parents or a spouse may dispose by will only of what lies outside the reserved shares. The amendment note at line 50 (Law 5650 Art. 1) is the second vintage: before 10 May 2007 the original text lists brothers and sisters too (historical lines 5-7). |
| 505(2) | 53 | encoded | With none of them, the whole estate is disposable (the disposable portion is 1 where no reserved share exists). |

### Art. 506 — II. Saklı pay (lines 55-61)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 506 (one paragraph: items 1-4) | 57-61 | encoded | Item 1: descendants, half of their statutory share. Item 2: each parent, a quarter of theirs. Item 3: repealed by Law 5650 (line 60); the first text gave each brother or sister an eighth (historical line 14), encoded as the vintage before 10 May 2007. Item 4: the spouse, the whole of the statutory share with descendants or the parents' class (fork F2), three quarters otherwise. The list is read as closed ("ibarettir", line 57): decision D2. |

### Art. 507 — III. Tasarruf edilebilir kısmın hesabı (lines 63-66)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 507(1) | 65 | encoded | The disposable part is worked out on the estate as it stood on the day of death: every figure is a fraction of the estate, and nothing is computed for later changes. |
| 507(2) | 66 | out-of-scope | Debts, funeral costs, the costs of sealing and inventory and three months' keep of dependants come off the estate. The questions take fractions of the net estate, so the person does this first; no deduction is computed. |

### Art. 560 — I. Koşulları (lines 68-71)

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| 560(1) | 70 | encoded | An heir who does not get the value of their reserved share may sue to reduce dispositions that exceed the disposable part: both conditions are tested (a shortfall for this claimant, and dispositions above the disposable part), and an answer that a claim is available gives both figures (decision D8). The claimant's reserved share is now worked out from who the claimant is. The time limits on the claim are not applied (decision D4). |
| 560(2) | 71 | out-of-scope | A rule in a disposition about the legal heirs' shares counts only as a rule of partition unless the disposition shows another wish. The encoding has no input for the text of a will, so it takes the dispositions as one fraction. |

### `tr-4721-historical-tr.txt` — the first text and Law No. 5650

| Provision | Lines | Disposition | Notes |
|---|---|---|---|
| Art. 505 as first enacted, paragraph 1 | 5-7 | encoded | The list of those who limit the testator includes brothers and sisters: before 10 May 2007 the free part is cut by their reserved share. The `@ref` of `Articles 495-507: compute inheritance and reserved shares under one reading of Article 506(3)` reaches these lines. |
| Art. 505 as first enacted, paragraph 2 | 8-9 | encoded | With none of them the whole estate is disposable (same as the present 505(2)). Same `@ref`. |
| Art. 506 as first enacted | 10-17 | encoded | Items 1, 2 and 4 are the present text; item 3 (line 14) gives each brother or sister an eighth of their statutory share: `reserved share of each brother or sister before Law 5650, as a fraction of their statutory share`. Fork F1 is about this line. |
| Heading of Art. 507 as first enacted | 18-20 | inert | A heading fragment ("III. Tasarruf edilebilir kısmın hesabı", "1. Borçların indirilmesi") with no operative words. |
| Law 5650 Art. 1 | 24-30 | encoded | Replaces the first paragraph of Article 505 (the brothers and sisters leave the list): the vintage from 10 May 2007. The `@ref` of `Law 5650 effective date` quotes lines 24-35. |
| Law 5650 Art. 2 | 31-33 | encoded | Removes item 3 of Article 506: the brothers' and sisters' eighth is repealed from the same day. Same `@ref`. |
| Law 5650 Art. 3 | 34-35 | encoded | "yayımı tarihinde yürürlüğe girer": it takes effect on its publication date; the Gazette date is 10 May 2007 (line 22). That is the date `Law 5650 effective date`, whose `@ref` is lines 24-35. The amendment notes in `tr-4721-tr.txt` (lines 50 and 60) give 4/5/2007, the date of acceptance, not the date of effect. |

## Reserved share of one claimant (answer table)

Fractions of the net estate.
The spouse's statutory share is in `Articles 495-499: surviving spouse statutory share`; the relatives' part is one minus it.

| Claimant | Statutory share | Reserved share | Articles |
|---|---|---|---|
| Surviving spouse | a quarter (descendants), a half (second parentela), three quarters (third parentela, with a grandparent or a child of a grandparent), all (nobody else, or only cousins and more remote descendants of grandparents) | all of it with descendants or the parents' class; three quarters of it otherwise | 499, 506 item 4 |
| A child (head count n) | the relatives' part divided by n | half of it | 495(2)-(3), 506 item 1 |
| A parent | half of the second parentela's part where the other side has heirs; all of it where nobody is on the other side | a quarter of it | 496, 506 item 2 |
| A brother or sister (head count n), death before 10 May 2007 | their part of the second parentela's part (all of it where both parents are dead; a half where one is alive; times the fraction f where the family has nieces or nephews too), divided by n | an eighth of it | 496(2), 506 item 3 as first enacted |
| A brother or sister, death on or after 10 May 2007 | the same as in the row above (Law 5650 repealed the reserved share only: its deposited Articles 1 to 3 amend Articles 505 and 506 and nothing else) | none: "no reduction action: brothers and sisters have no reserved share from 10 May 2007" | 496(2); 506 item 3 repealed |
| A niece or nephew who takes a dead brother's or sister's place | needs the family tree | none on the default reading; before 10 May 2007 the other reading gives an eighth, not computed (fork F1): on that reading the answer is "within disposable portion" where the dispositions are within the disposable part, and "not computed" above it | 496(2), 506 item 3 |
| A grandchild who takes a dead child's place | needs the family tree | a reserved share exists (a descendant), not computed: the answer is "within disposable portion" where the dispositions are within the disposable part, and "not computed" above it | 495(3), 506 item 1 |
| Any other relative (grandparent, uncle, aunt, cousin) | not needed | none named | 506 |

## Fork register

Fork F1 has two readings of the text, and the contributor's is the default.
Where they give different answers, the answer says which it applied and gives both (the constructors `answer depends on how Article 506(3) as first enacted reaches nieces and nephews` and its reduction twin).
F2 has no second reading that fits the text and F3 is a limit, so no answer names a reading for either.
No Turkish case law or commentary was read for any fork; the words quoted from the statute are the deposit's.
The sources that the contributor gives for fork F1 are listed under F1 as theirs, and we have not read them.

### F1. Did the old one-eighth of brothers and sisters pass to the children of a dead brother or sister? (Article 506(3) as first enacted; deaths before 10 May 2007)

- **Reading taken (the contributor's).** The one-eighth belongs to brothers and sisters only; a niece or nephew who takes a dead brother's or sister's place has no reserved share.
  Words that license it: "3. Kardeşlerden her biri için yasal miras payının sekizde biri," (historical line 14): it names brothers and sisters ("for each of the brothers and sisters").
- **Other reading.** The nieces and nephews who take a dead brother's or sister's place carry that brother's or sister's one-eighth with their share.
  Words that license it: "yerlerini, her derecede halefiyet yoluyla kendi altsoyları alır" (lines 15-16, Article 496(2)): the descendants take a dead person's place at every degree.
  That sentence is about a dead parent's place; whether "place" carries a reserved share is the question.
- **What differs.** Only deaths before 10 May 2007 in a family with nieces or nephews: the reserved share of the second parentela (and so the disposable part) is larger on the other reading; a spouse's or a parent's reduction claim can be open on one reading and closed on the other; a niece's own reserved share exists on one reading (not computed here) and not on the other.
  A claim that is open on both can still differ in its second figure, the dispositions above the disposable part: a brother in the contributor's mixed family (the surviving brothers and sisters hold half), death on 9 May 2007, dispositions 0.95, gets 0.0125 on the reading taken and 0.075 on the other, with the same shortfall.
  Every other answer is the same on both and is returned plain.
- **Best case for the reading not taken.** The text speaks of the legal share ("yasal miras payı") of "each" brother or sister; a niece who takes the place of a dead brother holds, by succession, what the brother would have held.
- **Best case for the reading taken.** The list in Article 506 is short and closed ("ibarettir"), and its third item names brothers and sisters and no one else.
- **The contributor's second comment (their comment on pull request #122, 2026-12-22).**
  The contributor says that the first reading is settled in Turkish law: representation under Article 496(2) applies to intestate succession only and never gave the children of a dead brother or sister a reserved share.
  They ask that fork F1 and its two-reading wrapper be removed.
  The sources they give, as they write them: the doctrine of Dural/Öz, İmre/Erman and Oğuzman; Yargıtay 2. HD, 19.11.2003, E. 2003/14757, K. 2003/15888; Yargıtay 1. HD, 29.11.2012, E. 2012/14681, K. 2012/14061; Yargıtay 1. HD, E. 2023/4557, K. 2023/7433; and, "see also", HGK, 09.04.1997, E. 1996/2-888, K. 1997/206.
  Decisions and doctrine not read by us.
  The HGK decision of 9 April 1997 predates the present Code (in force from 1 January 2002), so for this period the other three are the ones to read first.
  What we did: no answer changed, because our default is already the reading they state (a niece or nephew has no reserved share), and the other reading stays in this register and in the two-reading answers.
  We have kept F1 and its two-reading answers until one of these decisions has been read (decided by Claude 2026-12-22, pending Meng's review); the question for them is open question 1.
  Pointed out by the contributor: yes (their comment on pull request #122, 2026-12-22, point 1): their view and sources are recorded here, in the opening of this register, in the status below and in open question 1; no rule, input, answer or test changed.
- **Status.** The contributor's note stated the first reading as settled; it is recorded here as a reading.
  Their second comment states it as settled again, with the sources above; the status is unchanged until a decision that decides this point has been read.
  A Turkish lawyer should say which is right.

### F2. Does "ana ve baba zümresi" cover the brothers and sisters and their children where the parents are dead? (Articles 499(2) and 506 item 4)

- **Reading taken (the contributor's).** Yes: the parents' class is the whole second parentela, so a spouse with brothers and sisters only takes a half (Article 499(2)) and has a reserved share of the whole of it (Article 506 item 4).
  Words that license it: the heading "II. Ana ve baba" (line 11) over all of Article 496, and "yerlerini, her derecede halefiyet yoluyla kendi altsoyları alır" (lines 15-16).
- **Other reading.** The class is the parents alone.
  No other reading was found that fits the text: it would leave a spouse who inherits with brothers and sisters in none of the three classes of Article 499.
- **What differs.** Every second-parentela family with a spouse.

### F3. The head count assumes equal parts (a limit, not an ambiguity)

A child's share is the descendants' part divided by the number of children (Article 495(2): "eşit olarak").
A brother or sister's share is the line's part divided by the number of brothers and sisters.
That is right where they are all children of the same two parents, and where one parent is alive, because the brothers and sisters who inherit are then the dead parent's children (Article 496(2)) and nothing in Article 496 separates them from one another.
Where both parents are dead and the brothers and sisters do not all have the same two parents (full and half, or half-brothers and half-sisters on both sides), each parent's half is divided among that parent's descendants and their shares can differ; the encoding does not split them (the contributor's own note said the same).
The contributor's example: with no spouse and both parents dead, one full and one half brother or sister take 3/4 and 1/4 of their part, not 1/2 each.
On the same reading (an equal division inside a side), two half-brothers on the mother's side and one on the father's, with no full brother or sister, take 1/4, 1/4 and 1/2.
For such a family the answer that the reduction question gives a brother or sister before 10 May 2007 may not be right, in either direction.
On the contributor's split the full brother's reserved share is 3/32 = 0.09375 and the half brother's 1/32 = 0.03125, where a count of 2 gives each 1/16 = 0.0625.
With dispositions 0.9, a full brother who received 0.075 is told that he received at least his reserved share (on the split he is short by 0.01875), and a half brother who received 0.04 is told that a claim is available with a shortfall of 0.0225 (on the split he has more than his reserved share).
The dispositions above the disposable part are right, because the reserved shares of the brothers and sisters add up to the same eighth.
The `@desc` of `claimant` says so to the person who asks.
The shares by side are open work ("Open work pointed out by the contributor").

## Decisions made on review (decided by Claude 2026-12-22, pending Meng's review)

- **D1. The boundary of 1 January 2002.** A death before it is answered "not covered", for both questions, ahead of the State-escheat answer.
  The reasons the answer gives are only these: the deposited text is the Code as it stands, and the law before it is not encoded here.
  The deposit gives the Code's acceptance date (22 November 2001) and its Gazette date (8 December 2001, line 2) and no commencement date, so the boundary is set by this review and is not a quotation; no other law's article is cited.
- **D2. Article 506's list is read as closed.** A grandparent, an uncle, an aunt or a cousin gets "Article 506 names no reserved share for the claimant's relationship".
  Words: "Saklı pay aşağıdaki oranlardan ibarettir:" (line 57: the reserved share consists of the following rates).
- **D3. Claimants whose share needs the family tree** (a grandchild or lower descendant taking a dead child's place; a niece or nephew on the other reading of F1) get "not computed" and not a guess, but only where the dispositions exceed the disposable part.
  Where the dispositions are within it, Article 560(1) has nothing to reduce whatever the share, so the answer is "dispositions within disposable portion" with what is left.
- **D4. The time limits of Article 571.** The text of Article 571 is not in the deposit, so the answer that a claim is available says that the limits are not applied ("if still in time"), and no period is stated.
- **D5. Shape of the fork answers.** A constructor in each answer type holds the reading applied, its answer, the other reading and its answer; the plain answer is returned wherever the readings agree.
  The nested answers have not been run through `jl4-service` or the website form; how Legalese Cloud renders a recursive answer type is not known.
- **D6. A head count must be a whole number, at least 1.** A count below 1, or one that is not a whole number (1.5, 2.5), gets "invalid number sharing the claimant's line (must be a whole number, at least 1)"; the test is `n EQUALS FLOOR n`.
  The first version of this note checked only that the count was at least 1, because, it said, `MODULO` raises an error for a fraction, so that a whole-number test would stop with an error rather than answer; a fractional count then gave a fractional share.
  `MODULO` does raise an error for a fraction; `FLOOR` does not, and `1.5 EQUALS FLOOR 1.5` is FALSE and `2 EQUALS FLOOR 2` is TRUE on `main` 1.7.119 and on both unstable builds, so the test answers.
  The count is a number of persons (Articles 495(2) and 496 divide the part among persons); the deposit does not use the words "whole number".
  Decided by Claude 2026-12-22, pending Meng's review; item 3 of "Corrected after the contributor's second comment" gives the old and new answers.
- **D7. The statutory share of a brother or sister uses the contributor's fraction `f`** (the share of the line that the surviving brothers and sisters hold where nieces or nephews share it), and equal parts among the head count (F3).
- **D8. The reduction answer gives two figures.** The contributor's figure, the claimant's reserved share less what the claimant received, is kept and is called the shortfall.
  Article 560(1) lets an heir sue to reduce only the dispositions that exceed ("aşan", line 70) the disposable part, so the answer also gives the dispositions above the disposable part: the dispositions less the disposable part.
  The shortfall can be the larger: where the other heirs received more than their reserved shares, the dispositions above the disposable part can be smaller than one heir's shortfall.
  The encoding does not say how much the claimant recovers, nor how the excess is shared where several heirs are short, because the deposited words do not say; neither figure is that amount.
  Example: a spouse who is the only heir, dispositions 0.5, who received nothing, was told a shortfall of 0.75 while the dispositions above the disposable part are 0.25; in that test and in the sole parent's the heir now receives what the dispositions leave (1 minus them), so that the facts add up.

## Checks

- Compilers: `main` 1.7.119 (main, 48f25ea, 2026-12-20); an unstable prerelease build that prints `dev` (file dated 18 December 2026); an unmerged build of the next unstable that prints `dev`.
- Counts on all three builds, one run of `l4 run` per file: 5 files; 0 errors, 0 failed, 0 refused, 0 warnings; 98 assertions satisfied (21 in `tr-4721-tests.l4`, 77 in `tr-4721-tests-review.l4`).
  The contributor's pull request claimed 21 assertions and 4 modules; the first run of this review gave 21 on each build before any change.
- `check.sh` (unstable build against main 1.7.119, and the unmerged build of the next unstable against main 1.7.119, `L4_MAIN` set so nothing is fetched): exit 0; TOTAL 5 modules, 0 errors, 98 satisfied, 0 failed, 0 refused; every main column `same`.
- The answers to every assertion in `tr-4721-tests-review.l4` (77), printed with `#EVAL`, are identical on the three builds.
- `srcrefs.py check` and `check --strict` against `../../registers/source-bundle/tr-4721-tr.txt`: 77 `src:` lines, 10 runs, 10 locators, 0 problems.

## Changes made on review (2026-12-22)

Commit subjects all begin `tr/civil-code-4721-2001: `.

1. **`work out the claimant's reserved share from who the claimant is (Articles 506 and 560)`.**
   Old: the reduction question took `claimant individual reserved share fraction` from the person and checked only that it lay between 0 and 1.
   A brother in 2025 (spouse, one brother, both parents dead, will leaves 80%) who typed 0.0625 was told "reduction action (tenkis) available for claimant shortfall" 0.0625; a child with a surviving spouse who typed one half (dispositions 0.7, received 0.3) was told 0.2.
   New: the question takes `claimant` (spouse, child, parent, brother or sister, niece or nephew, grandchild, any other relative) and head counts, and the rules work the share out: the brother gets "no reduction action: brothers and sisters have no reserved share from 10 May 2007 (Article 506(3) repealed)", and on 9 May 2007 the shortfall 0.0625; the child's shortfall is 0.075.
   Also: the eighth, which the contributor wrote as `0.125` inside the rule (once), is now a named constant that both rules use; the contributor's four Article 560 tests have their fifth argument changed from a typed share to the claimant, their expected values unchanged; the comment above the third said "within disposable portion" though the assertion stops at the earlier answer, and is corrected.
2. **`say that the time limits of Article 571 are not applied where a reduction claim is available (Article 560)`.**
   Old: "reduction action (tenkis) available for claimant shortfall" for any death date.
   New: "reduction action (tenkis) available for claimant shortfall, if still in time: the time limits of Article 571 are not applied", and the question's text and the death-date @desc say so.
   The contributor's test of that answer has its expected name changed, its value unchanged.
3. **`answer "not covered" for a death before 1 January 2002 (both questions)`.**
   Old: a death on 1 June 1995 with a spouse and a child gave "computed estate shares" 0.25, 0.75, 0.25, 0.375, 0.625, 0.375.
   New: "not covered: the death was before 1 January 2002; ..." (and the reduction twin); 1 January 2002 is answered as before.
4. **`name the two readings of whether the old one-eighth of brothers and sisters passed to their children (Article 506(3) as first enacted)`.**
   Old: a death on 9 May 2007 with both parents dead and only nieces or nephews gave "computed estate shares" 0, 1, 0, 0, 0, 1.
   New: "answer depends on how Article 506(3) as first enacted reaches nieces and nephews": the same figures as the reading applied, and 0, 1, 0, 0.125, 0.125, 0.875 as the other reading.
   The contributor's four tests with nieces or nephews before 10 May 2007 in `tr-4721-tests.l4` (the children of a dead brother only, both parents dead; the mixed family, both parents dead; the mixed family with a spouse and a living parent; the children of a dead brother only, with a living parent; all on 9 May 2007) have their expected value inside the new constructor, the contributor's answer unchanged.
5. **`notes: coverage table, fork register, answer table, decisions, checks, open questions`.** Coverage table, fork register, answer table, decisions, checks, open questions; `encoding.json` scope, cases and counts.

### Later changes to the commits above

Each item is its own commit; commit subjects begin `tr/civil-code-4721-2001: `.

6. **`give the dispositions above the disposable part beside the claimant's shortfall in the reduction answer (Article 560(1))`.**
   Old: the answer that a claim is available gave one figure, the claimant's shortfall, which can be larger than the dispositions above the disposable part, the only part that Article 560(1) lets the reduction reach (a spouse who was the only heir, dispositions 0.5, received nothing: 0.75, where the excess is 0.25).
   New: a second field, `dispositions above the disposable part fraction`, beside the shortfall (decision D8); the contributor's formula for the shortfall is unchanged.
   The 16 review assertions and the contributor's one that expect an open claim carry both figures; two of them (the sole parent, the sole spouse) were given facts that add up (the heir receives what the dispositions leave), and two (a brother in the mixed family, 9 May 2007, dispositions 0.95) became two-reading answers because the second figure differs between the readings (fork F1).
7. **`answer "within disposable portion" for a grandchild or a niece or nephew where the dispositions do not exceed the disposable part (Article 560(1))`.**
   Old: a grandchild (death 2025, spouse and descendants, dispositions 0.3, within the disposable part 0.375) was told "claimant's reserved share not computed: it needs the family tree", though Article 560(1) reduces only dispositions above the disposable part and there are none; the same for a niece or nephew on the other reading of F1 (9 May 2007, dispositions 0.5 against 0.875).
   New: "no reduction action: dispositions within disposable portion" with what is left (0.075; on the other reading of F1 0.375); "not computed" is kept above the disposable part (decision D3).
   Seven new assertions: both sides of 0.375 and 0.5 for the grandchild, and the niece on the other reading at 0.5 and exactly 0.875; five of them failed on the old rules.
8. **`quote Law 5650 Arts. 1-3 and Article 505 as first enacted in an @ref, as the coverage table says`.**
   Old: the rows for Article 505 as first enacted (historical lines 5-9) and for Law 5650 Arts. 1 and 3 said `encoded`, but no `@ref` reached those lines: the three `@ref`s into the historical file reached only line 14, and Art. 2 of Law 5650 was named in one `@ref` without its lines.
   New: `Law 5650 effective date` has `@ref Law No. 5650 Arts. 1-3 (src:tr-4721-historical-tr:24-35)` with the twelve lines quoted, and the `@ref` of `Articles 495-507: compute inheritance and reserved shares under one reading of Article 506(3)` reaches `src:tr-4721-historical-tr:5-9`.
   `srcrefs.py check --strict` passes (64 `src:` lines, 9 runs, 10 locators); checked with two deliberate mutations (a changed letter in a quotation, and a range one line short) that both are reported.
9. **`name the contributor's tests by what they test, not by line numbers`.**
   Old: this note and seven comments in `tr-4721-tests-review.l4` cited the contributor's tests by the line numbers of the contributor's commit; the comment line added to the file on review moved the four fork tests to lines 22, 24, 26 and 29 and the third Article 560 test to 48.
   One comment said that a test "is the same shape" under a number that belongs to another test (one living parent with a spouse), where the same case is the test of brothers and sisters only with both parents dead.
   New: each is named by what it tests.
   Where this note cites lines of the deposit (`src:N`), they are lines of a file that does not change.
10. **`correct three statements in the notes (Articles 510 and 570, the eighth, Article 497(1)) and the fork register's opening`.**
   The scope note said that the answers say where Articles 501, 510, 570 and 571 are not applied: only Articles 501 and 571 appear in an answer, and the note now says so.
   Item 1 above said that the eighth was written twice in the contributor's rule: it was written once, inside the rule.
   The coverage row for 497(1) said `encoded`; its second sentence (equal parts among the grandparents) is not computed, so the row says `encoded in part; deferred in part`.
   The fork register's opening said that every fork's answer names its reading: only F1's does.
11. **`say in the question's text that neither figure of an open reduction claim is the amount recovered (Article 560(1))`.**
   Old: the text of the question said that an open claim gives the shortfall and the dispositions above the disposable part, and that the shortfall can be larger; it did not say what neither figure is.
   New: the text adds that neither figure is the amount that the claimant would recover, because the deposited words do not say how much that is or how the excess is shared among several heirs who are short (decision D8).
   The answer type has no field descriptions (the fields carry comments only), so the sentence is in the question's text alone; no rule, test or count changed.

## Corrected after the contributor's second comment

The contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), commented a second time on the pull request on 22 December 2026.
This section lists the answers that were corrected because of what the comment said and what the deposited words decide: what each answer was, what it is now, which words decide it, where the earlier behaviour came from, and whether the contributor pointed it out.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.
They pointed out the family of cousins only (their point 6); in part the case of a surviving spouse (item 2); that a head count should be a whole number (their point 4a, item 3); that Law 5650 repealed only the reserved share of brothers and sisters (their point 2, item 4); and that the head count of brothers and sisters assumes the same parents (their point 4b, item 6).
Item 5 was not pointed out by them; nothing here says that they have approved the corrections.
The corrections were decided by Claude 2026-12-22, pending Meng's review.
Commit subjects begin `tr/civil-code-4721-2001: `.

1. **`answer a family whose only relatives are cousins as a family with heirs`.**
   Old: there were two options for a family with no relative of the first two parentelae: `third parentela (grandparents or their children survive)` and `no blood relatives in first three parentelae`.
   A family in which only a cousin survives fits neither; with no spouse, the person who chose the second was told "out of scope: State inherits as statutory heir under Article 501".
   New: a third option, `third parentela: only descendants of grandparents beyond their children survive (cousins and below)`; with no spouse the relatives have the whole estate (0, 1, 0, 0, 0, 1), and the State answer is given only where the person says that no relative of any of the three parentelae survives.
   The words that decide it: Article 497, lines 21-24 of the deposit: the grandparents are the heirs, and a dead grandparent's descendants take that grandparent's place "her derecede", at every degree.
   Where the earlier behaviour came from: the option list of commit `11fd3ed68` had the two options, their labels and the State answer, and no option for a family of cousins only; its notes said that "cousin-only sub-lines require case-level genealogical decomposition"; open question 9, added in commit `5e1242aff`, recorded the gap.
   Pointed out by the contributor: yes (a family with no spouse and only cousins).
   A surviving spouse's share with the new option is the subject of the next item.
   The input `blood relatives` of both questions has one more allowed value; the number of inputs of each question is the same, and an input that was valid before gives the answer it gave before.

2. **`give the surviving spouse the whole estate where only cousins survive`.**
   Old: a spouse with a family of cousins only could choose no option that fitted; the nearest, `third parentela (grandparents or their children survive)`, gave the spouse three quarters and the relatives one quarter (reserved shares 0.5625 and 0, disposable part 0.4375).
   New: with `third parentela: only descendants of grandparents beyond their children survive (cousins and below)` the spouse has the whole estate and the relatives nothing (1, 0, 0.75, 0, 0.75, 0.25: the spouse's reserved share is three quarters, Article 506 item 4, as for a spouse who is the only heir).
   The words that decide it: Article 499 item 3, lines 45-46 of the deposit: three quarters with "büyük ana ve büyük babaları ve onların çocukları" (the grandparents and their children), and "bunlar da yoksa mirasın tamamı eşe kalır" (the whole estate is the spouse's where none of them exists).
   Article 497, lines 29-30, which says where a dead grandparent's share goes when a spouse survives (to that grandparent's child, and without one to the grandparent on that side), names no cousin; it is consistent with that, and the answer does not rest on it.
   A family in which a grandparent or a child of a grandparent survives is unchanged, whatever cousins also survive: three quarters to the spouse and the rest to the relatives (individual shares not computed).
   Where the earlier behaviour came from: the three quarters for the third parentela is in commit `11fd3ed68`; it is right for the family that option names (a grandparent or a child of a grandparent), and the option list had no option for a family without them.
   Pointed out by the contributor: in part; the comment says that cousins are excluded where a surviving spouse competes with them (Article 499(3)); the whole estate to the spouse is the deposited words' ("tamamı eşe").

3. **`refuse a head count that is not a whole number (Articles 495 and 496)`.**
   Old: the reduction question refused a head count below 1 and accepted a count of 1.5 or 2.5, giving a share of it: a child (spouse surviving, dispositions 0.7, received 0.1) with the count 1.5 was told a shortfall of 0.15 and with 2.5 a shortfall of 0.05, where the counts 1, 2 and 3 give 0.275, 0.0875 and 0.025; a brother or sister on 9 May 2007 (no spouse, both parents dead, dispositions 0.9, received nothing) with 1.5 was told 0.08333333333333333, and a brother or sister in 2025 with 1.5 was told that brothers and sisters have no reserved share.
   New: such a count gets "invalid number sharing the claimant's line (must be a whole number, at least 1)", as a count below 1 does, for a child and for a brother or sister, and for a brother or sister in 2025 as well, because the count is checked first, as a count of 0 is.
   For the same reason a fractional count typed for a claimant who is not among the relatives chosen (a child where only the second parentela survives) gets the refusal, where it got "the claimant's relationship does not occur among the surviving relatives chosen".
   The counts 1, 2 and 3 give the answers they gave before.
   The name of that answer ends "(must be a whole number, at least 1)" where it ended "(must be at least 1)": the answer type of the reduction question has the new name, the two assertions that quoted the old name quote the new one, and the inputs of both questions are unchanged.
   The words that decide it: none states that a count is a whole number; the encoding treats the count as a number of persons, which Articles 495(2) and 496 divide the part among (decision D6).
   Where the earlier behaviour came from: the check `n LESS THAN 1`, the message and the `@desc` of `claimant` are in commit `e94cfda77`; decision D6 in its first version (commit `5e1242aff`) gave as the reason against a whole-number test that `MODULO` raises an error for a fraction; `FLOOR` does not.
   The contributor's commit `11fd3ed68` has no head counts: it took the claimant's reserved share as an input.
   Pointed out by the contributor: yes (their point 4a: head counts should be positive integers, and 1.5 was accepted).

4. **`correct the statutory share of a brother or sister after 10 May 2007 in the notes and in a test comment`.**
   Old: the answer table gave "none" as the statutory share of a brother or sister for a death on or after 10 May 2007, and a comment in the review tests said that "since 10 May 2007 the sibling has none", in a sentence about reserved shares.
   New: the statutory share cell is the same as in the row for a death before that date, and the comment says that the sibling has no reserved share.
   The words that decide it: Law 5650 Article 2 removes item (3) of Article 506(1) and nothing else (historical lines 31-33), and the deposited Article 506 shows item 3 repealed (line 60); the deposited Law 5650 has no word about Article 496.
   No answer changes: the shares question gave the brothers and sisters the whole estate in 2025 where both parents were dead and only they survived (0, 1, 0, 0, 0, 1), and the reduction question's answer for a brother or sister is about the reserved share only.
   Where the earlier text came from: the table row is in commit `5e1242aff` and the comment in commit `e94cfda77`; the contributor's commit `11fd3ed68` has neither.
   Pointed out by the contributor: yes (their point 2: Law 5650 repealed only the reserved share, and the statutory share under Article 496 remains).

5. **`call the build in the checks the unmerged build of the next unstable in both lines`.**
   Old: the first line of the checks section named a build "an unmerged build of the next unstable that prints `dev`", and the line about `check.sh` named the same build "the merged build".
   New: the line about `check.sh` says "the unmerged build of the next unstable"; the first line is unchanged, so the two lines now name the same build in agreeing words ("an unmerged build" where it is introduced, "the unmerged build" where it is referred to).
   The subject of the commit says "in both lines"; one line changed.
   The field `l4_build` of `encoding.json` already says "an unmerged build of the next unstable"; no other file of the folder has the word "merged" in this sense.
   No answer, test or count changed.
   Where the earlier text came from: both lines are in commit `5e1242aff`; the contributor's commit `11fd3ed68` has neither.
   Pointed out by the contributor: no.

6. **`say in the text of the input claimant that the head count of brothers and sisters assumes the same parents and equal parts`.**
   Old: the `@desc` of `claimant` said, for brothers and sisters, "those who share their part of the estate", and did not say that the answer may not be right for a family of brothers and sisters who do not all have the same parents; fork F3 in these notes, and the comment on the constructor in the domain module ("no half-siblings with different parents"), said that the encoding does not split the halves.
   New: the `@desc` and that comment say that the count assumes equal parts; that this holds where one parent is alive (the brothers and sisters are then the dead parent's children) and where they all have the same two parents; and that where both parents are dead and they do not all have the same two parents, each parent's half is divided separately, the shares can differ, and the answer for a brother or sister before 10 May 2007, whether a claim is open and how much it is, may not be right for that family.
   Fork F3 gives the contributor's example and two inputs for which, on the contributor's split, the answer is wrong in opposite directions.
   The words that decide it: Article 496, lines 13-17 of the deposit: the parents inherit equally, a dead parent's place is taken by that parent's descendants at every degree, and where one side has no heir everything goes to the other.
   Where both parents are dead the two sides therefore divide separately, and a full brother and a half-brother by the father do not take 1/2 each, because the mother's half goes to the full brother alone.
   Where one parent is alive, only the dead parent's descendants take that parent's place, and nothing in Article 496 separates the dead parent's children from one another, so the count is as right as for brothers and sisters of the same two parents.
   That the half of one side is divided equally among its heirs is not written there: Article 496 has "eşit" for the parents (line 14), and Article 495 has it for the children (line 7); the 3/4 and 1/4 are the contributor's figures on that division.
   No answer changes; the shares by side are not computed and are listed as open work.
   Where the earlier text came from: fork F3 and open question 7 are in commit `5e1242aff`; the `@desc` and the comment are in commit `e94cfda77`; the contributor's commit `11fd3ed68` has no brother or sister as a claimant.
   Pointed out by the contributor: yes (their point 4b: under Article 496 the two halves divide separately; their example is the one in fork F3).

## Open work pointed out by the contributor

The contributor pointed out three matters that this encoding does not build; each is listed once, and nothing here says that they have approved this encoding.

- **Shares by side for brothers and sisters of different parents (their point 4b).** The contributor says that the maternal and paternal halves divide separately, and the question would need the number of brothers and sisters on each side and the claimant's side to give each claimant's own figure; it is not built (fork F3, open question 7).
- **The fixed reduction ratio and the order of reduction (their point 5).** The contributor says that the amount a claimant recovers needs a fixed reduction ratio and the statutory order of reduction, under Articles 508, 519, 561, 563, 564 and 570, none of which is in the deposit; it is not built, and the text of the reduction question says that the amount recovered is not computed.
- **The time limits of Article 571 (their point 5).** The contributor says that the claim lapses one year after the claimant learns of the infringement and ten years after the will is opened, and that the defence of reduction is not time-barred; Article 571 is not in the deposit, no period is applied (decision D4), and it is not built.

## Open questions for a Turkish lawyer

1. Fork F1: do the nieces and nephews who take a dead brother's or sister's place carry the old one-eighth?
   A question for the contributor: which of the decisions they list, if any, holds that the children of a dead brother or sister have no reserved share under Article 506(3) as first enacted, for a death from 1 January 2002 to 9 May 2007, and where can its text be read?
2. Fork F2: is "ana ve baba zümresi" the whole second parentela?
3. Decision D1: is the boundary of 1 January 2002 right, and what law governs a death before it? The deposit does not say.
4. Decision D4: the time limits on a reduction claim, which the encoding does not apply.
5. Does a death on 10 May 2007 itself fall under the new text? The law took effect "on its publication date" (historical lines 34-35); the encoding applies the new text from that day.
6. The shares of descendants who take a dead child's place, of nieces and nephews, and of grandparents' lines are not computed: how should an encoding ask for them (a family tree)?
7. Half-brothers and half-sisters with different parents (F3).
8. The encoding names Article 501 (the State inherits) in two answers; its text is not in the deposit, so that the State inherits where nobody else is left rests on the contributor's reading.
9. The third-parentela option says "grandparents or their children survive".
   A family in which only cousins survive is an option of its own ("Corrected after the contributor's second comment", items 1 and 2); the contributor's own note in commit `11fd3ed68` had said that "cousin-only sub-lines require case-level genealogical decomposition".
   One reading is left open, and it changes no figure that an answer gives: where a spouse survives, whether "çocuğu yoksa" in the last paragraph of Article 497 also passes over a child who died leaving descendants when a grandparent survives on that side; it would change only who among the relatives takes the relatives' part, which no answer computes (question 6).

## Noticed and left

- The option "one parent survives, no heirs on other side" (Article 496(3)) has no test of its own for the shares question; the reduction tests cover it for a parent claimant.
- The commit subject of the contributor's commit says "Arts. 495-499"; Article 498 is not encoded (the table says so). `subjects/README.md` carries the same range; it is outside this encoding's folder and was not touched.
- The deposited text has the amendment notes of Law 5650 inline (lines 50 and 60) with its date of acceptance (4/5/2007), not its date of effect; recorded in the coverage table, the deposit is unchanged.
