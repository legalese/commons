# NOTES: BGB statutory succession (§§ 1924 to 1936), encoding `legalese-sonnet-5.5-succession`

**Status, read on 2026-12-05: draft.**
One Sonnet 5.5 agent worked alone from a brief, on 2026-11-30, and made three rounds of fixes after others had read the row (2026-11-30, 2026-12-02 and 2026-12-05).
No domain expert has read this encoding against the text.
An independent test author (`tests-independent.l4`) and an independent reviewer have each been through it, and independent delta reviews have read the first and the second round of fixes; section 9 says what they found and what was changed or declared, and no independent pass has been made over the third round or over the change to the Voraus made after it.
The expected values in `er-tests.l4` and `er-cases-seat.l4` are the encoder's own, worked out by hand from the German text before each run.
Every reading marked "taken by Claude" below, dated 2026-11-30 (fork F19: 2026-12-02; forks F20 and F21: 2026-12-05), was taken by a Claude agent, and none is a legal ruling.
The file `encoding.json` says the same in its `not_reviewed` field.

## 1. Scope, seats and target

**Scope.**
The statutory intestate succession of the Bürgerliches Gesetzbuch, sections 1924 to 1936, as printed on gesetze-im-internet.de and read on 2026-11-30: the first order (descendants, to any depth), the second order (parents and their descendants), the third order (grandparents and their descendants), the fourth order and further (ancestors, then the nearest in degree), the rule that a nearer order excludes a further one, the several shares of one person, the surviving spouse's share, the Voraus, the exclusion of the spouse, the spouse who is also a relative, the increase of a share, and the State as heir.
The aim is to give the family facts a witness could state and get back who inherits and in what share, as exact fractions that add up to 1.
**Out.**
Testamentary succession, forced shares, the estate's liabilities, the Land-law and EU-law layers, and the sections on renunciation, disqualification and renunciation by contract: the person states their effect (fork F3).
§ 1371 and §§ 1363 and following are not encoded; the property regime is an input and the encoding says whether § 1371 may bear on a share (fork F5).
**Seat.**
One: an heir, or a lawyer acting for the family, who asks who inherits and in what share when there is no will (`er-seat.l4`, 7 questions).
Neither a court nor an official has a seat.
The facts the seat asks for are records, not one answer at a time, because a family tree cannot be asked one fact at a time: the family of the decedent, the survivor, and where the decedent lived.
**Target.**
The main compiler, build 98 or later; `check.sh` runs every module on two builds and compares the counts (section 7).
**The three readings to rule on first.**
A German-law reader should rule on three places before any other.
Fork F5: the shares here are those of §§ 1924 to 1936 alone; for a surviving spouse in the community of accrued gains (taken to be the regime of a couple who made no other agreement; that is the encoder's understanding and is not in the deposit), § 1371, which § 1931(3) leaves untouched, may bear on them, and its text is not deposited, so the encoding does not say how.
Fork F1: a surviving registered partner: the deposited text of §§ 1931 and 1933 names only the "Ehegatte", and the encoding answers NOTHING; a twin function gives the answer if the partner takes the spouse's place.
Fork F2: § 1931(1) sentence 2, how much of the other half goes to the spouse where grandparents and descendants of grandparents take together; the encoding gives the spouse 1/2 plus the descendants' parts of the other half (5/8 in the worked case) and the other reading gives 3/4.
**Prefix and slug.**
The module prefix is `er` (Erbfolge).
The row is a new row of the existing subject `bgb-1896`, beside the limitation row; the subject's `subject.json`, its `SOURCE-LICENSE.md`, the `NOTICE` and the README are not touched (the proposed text is in the handback).

## 2. Sources

One file per section in `registers/source-bundle/` of the subject: `bgb-1924.txt` to `bgb-1936.txt` with a `.meta.json` each, added in this row; the sibling rows' files and `bgb-stand.txt` are not touched.
Each section file was taken from the site's per-norm page on 2026-11-30, converted to one line per paragraph, and compared with the text of the same section in the XML the site offers for the whole Code; the comparison found no difference (the check is recorded in each `.meta.json`, field `verified_how`).
The XML zip fetched on 2026-11-30 has the sha256 `8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3`, the same as the one the limitation row recorded on 2026-11-29, so `bgb-stand.txt` ("zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226") applies unchanged.
The per-norm pages carry no Stand line of their own, so what the encoding reads is the site's reading version, not the Reichsgesetzblatt or the Bundesgesetzblatt.
None of the 13 sections has a footnote in the XML.
**Lettered and repealed entries in the range.**
The XML has none: it holds §§ 1922 to 1937 as single entries, and so does the site's page of the whole Code (fetched on 2026-11-30, sha256 `b8451ffcc47c3191b558e04050f5b5f2fd38610f2b427c8d1080c7c634027b53`, not deposited).
The only trace is in the XML's document numbers, which rise by one from § 1922 (BJNE1869) to § 1934 (BJNE1881) and then jump to § 1935 (BJNE1887): five numbers are missing between them, and the site does not say what they were.
An independent reviewer's recollection, not checked against any deposited text, is that the five numbers belong to §§ 1934a to 1934e, repealed in 1998; that is a lead for a reader with the history of the Code to check, and no row was added for it.
Nothing was added to the coverage table from memory (section 4).
The terms of use are as the limitation row recorded them on 2026-11-29 (`SOURCE-LICENSE.md`; § 5(1) UrhG puts statutes outside copyright); they were not read again on 2026-11-30.
Nothing but the 13 section pages, the XML of the whole Code, the site's page of the whole Code, and `robots.txt` was fetched; no commentary, no case law and no other site was read.
The German is the only authoritative language; every English phrase in the modules is a gloss.
**Copied modules: none.**
This slice counts no period, so none of the limitation row's period modules was copied.

## 3. How the encoding is built

| module | what it holds | assertions |
| --- | --- | --- |
| `er-nouns.l4` | the nouns: a person in a line with his standing at the death, the family of the decedent in five lists, the survivor and the facts of § 1933, where the decedent lived, the case, the share and the Voraus | 0 |
| `er-law-lines.l4` | §§ 1924 to 1927: who takes through a person, the shares of the descendants to any depth, the stems of one order, the first three orders, the separate shares of one heir | 0 |
| `er-law-remote.l4` | §§ 1928 to 1930: the fourth order and further (living ancestors, then nearest degree), whether anyone takes in an order, which order inherits | 0 |
| `er-law-spouse.l4` | §§ 1931 to 1934: when the survivor takes as a spouse (§ 1933), the spouse's part, the shares beside a spouse, the Voraus | 0 |
| `er-law-estate.l4` | §§ 1935 and 1936 and the whole estate: the State, the shares of the estate, § 1371 flag, the increase of a share | 0 |
| `er-fixtures.l4` | builders for the families, survivors and cases the tests and cases use; no rule | 0 |
| `er-seat.l4` | the heir's seat: 7 questions, each `@export` with an `@desc` on every input | 0 |
| `er-tests.l4` | tests of the law layer, with the hand calculation in the comment above each group | 370 |
| `er-cases-seat.l4` | cases asked through the seat | 54 |
| `tests-independent.l4` | the independent author's 540 assertions, not edited by the encoder (section 9); 15 fail by design | 525 satisfied, 15 failed (expected) |

The law is split along the statute's own structure; the seat calls it and restates nothing.
**The computation.**
A person is a record with a name, a standing at the death and his children, who are persons again, so the tree has no depth limit.
`someone takes through` says whether anyone takes through a person: he does if he is living, or if his line steps in and anyone below him takes.
`the shares through` hands a portion down: a living person takes it, a person whose line steps in passes it to his children through whom someone takes, divided equally, and so on at every level (§ 1924(3) and (4)); a person who fell away with his line passes it to nobody.
The first order divides the estate among the decedent's children in that way; the second order divides it among the parents' stems (§ 1925); the third order divides it between the two pairs of grandparents through which someone takes and then among the stems of each pair (§ 1926).
From the fourth order the text stops dividing by stems: living ancestors take alone in equal parts, and failing them the nearest in degree among their descendants take equal parts (§§ 1928, 1929).
The first order in which anyone takes is the only one that does (§ 1930).
A surviving spouse who is not excluded by § 1933 takes first: a quarter beside the first order (or equal parts with one or two children where the regime was separation of property), a half beside the second order, a half and the descendants' parts of the other half beside the third, and the whole estate otherwise (§ 1931).
**Shares are exact.**
A share is a NUMBER, which in L4 is an exact rational: `1 DIVIDED BY 3` is one third, and `(1 DIVIDED BY 3) TIMES 3 EQUALS 1` holds.
Runs print a share as a decimal (`0.3333333333333333`), but the value is exact: `#ASSERT (1 DIVIDED BY 3) EQUALS 0.3333333333333333` fails (probed on build 98 and the development build, 2026-11-30).
Every complete answer adds up to exactly 1, and the tests assert it for each scenario.
**One share per line, and a total by name.**
A person who stands in two lines (a full sibling under both parents, a grandchild of two children) holds one `Share` for each (§ 1927), and the spouse who is also a relative of the first or second order holds one more (§ 1934; in the third order, what falls to him as a descendant of grandparents is part of his one share as the spouse, fork F19); `the total of the shares of` adds them by name.
**Dates:** none are counted.

## 4. Coverage table

Every provision in scope has a row, with its disposition: **encoded**, **inert** (named, and its content is not needed), **out-of-scope** (with its reason) or **deferred** (in scope and not built, with the reason).
"Law" is the module and function; "tests" is the label of the group of assertions in `er-tests.l4` (`K` and the like are in `er-cases-seat.l4`); "seat" says which question asks it.

| § | heading | disposition | law, and what it says | tests | seat |
| --- | --- | --- | --- | --- | --- |
| 1924(1) | Gesetzliche Erben erster Ordnung: the descendants | encoded | lines: `the shares of the first order` | A1 to A16 | share, who inherits |
| 1924(2) | a living descendant excludes the descendants through him | encoded | lines: `someone takes through` (a living person is a head; his own children are not reached) | A17 (a living child with a child of his own); independent A03 | through every share |
| 1924(3) | a dead descendant's descendants step in, by stems, to any depth | encoded | lines: `the shares of the descendants of`, `the shares through`; a person who fell away is the person's to state (fork F3) | A1, A10 to A13, A15 | through every share |
| 1924(4) | the children take equal parts | encoded | lines: the division by `count` of the children through whom someone takes; a child through whom nobody takes is not counted | A1, A9, A15 | through every share |
| 1925(1) | zweite Ordnung: the parents and their descendants | encoded | lines: `the shares of the second order` | B1 to B12 | through every share |
| 1925(2) | both parents living: they take alone, equal parts | encoded | lines: `the shares among stems` | B1, B7 | through every share |
| 1925(3) | one parent dead: his descendants step in; none: the other takes alone | encoded | lines: `the shares among stems` (fork F11 for both parents dead and one line empty) | B2, B4, B5, B8, B12 | through every share |
| 1925(4) | the adoption cases of § 1756 | deferred | in the range and not built: the sentence cannot be applied without § 1756, which is not deposited; the person leaves such a relative out of the lists or gives him the standing `Fell away with his line` (fork F13); done when § 1756 is deposited and the adoption facts become inputs; the independent author could not write its scenario N01 for want of an input | none | not asked |
| 1926(1) | dritte Ordnung: the grandparents and their descendants | encoded | lines: `the shares of the third order` | C1 to C10 | through every share |
| 1926(2) | all grandparents living: they take alone, equal parts | encoded | lines: the pairs and the stems of each pair | C1, C7 | through every share |
| 1926(3) | one of a pair dead: his descendants step in; none: the other of the pair, or his descendants | encoded | lines: `the shares among stems` over a pair; also beside a spouse, where the part of a grandparent without descendants goes to the other of the pair (fork F20) | C2, C3, C8, C10 | through every share |
| 1926(4) | a pair gone without descendants: the other grandparents or their descendants take alone | encoded | lines: a pair through which nobody takes drops out | C4, C5, C6 | through every share |
| 1926(5) | descendants who step in take by the first-order rules | encoded | the same recursion | C2, C5 | through every share |
| 1927 | one person in several stems: a share from each, each a separate share | encoded | lines: one `Share` per stem; `the separate shares of`, `the total of the shares of` (forks F15, F18) | A14, B3, E9 | separate shares |
| 1928(1) | vierte Ordnung: the great-grandparents and their descendants | encoded | remote: `Remote ancestor` with 3 generations above the decedent | D1 to D6 | through every share |
| 1928(2) | living great-grandparents take alone, equal parts, whatever their line | encoded | remote: `the shares of a remote order` | D1 | through every share |
| 1928(3) | none living: the nearest in degree among their descendants; equally near, equal parts | encoded | remote: `the relatives at a degree below`, `the shares of a remote order` (fork F7) | D2 to D6 | through every share |
| 1929(1) | fifth and further orders: remoter ancestors and their descendants | encoded | remote: the same record with more generations above | D7, D8, D9 | through every share |
| 1929(2) | § 1928(2) and (3) apply | encoded | remote: one rule for every order from the fourth | D7 to D9 | through every share |
| 1930 | a nearer order excludes a further one | encoded | remote: `the first order with an heir`, `some relative takes in order` (fork F6) | B6, B10, D8, D10, D11 | through every share |
| 1931(1) sentence 1 | the spouse takes a quarter beside the first order, a half beside the second order or grandparents | encoded | spouse: `the spouse's part next to the first order`, `the shares with a surviving spouse` (fork F21) | A2, A3, B7, B8, C7, E22 | share, who inherits |
| 1931(1) sentence 2 | descendants of grandparents beside grandparents: the spouse also takes their part of the other half | encoded | spouse: `the shares with a surviving spouse`, third order; where the spouse is himself a descendant of grandparents, his own part is part of his share as the spouse (forks F2, F19) | C8, C10, E11, E12, E21 | share, who inherits |
| 1931(2) | no relatives of the first or second order and no grandparents: the spouse takes the whole estate | encoded | spouse: the third order with no grandparent living, and every further order, also where the spouse is himself a relative of the third order or beyond (fork F19); not where he is the only relative of the second order (fork F21) | C9, E1, E2, E13 to E18; E22 for the second order | share, who inherits |
| 1931(3) | § 1371 stays untouched | out-of-scope | § 1371 is not deposited and was not read; the encoding gives the shares of §§ 1924 to 1936 and says through `section 1371 may change the shares` whether § 1371 can change them (fork F5) | I, J | can § 1371 change the shares |
| 1931(4) | separation of property and one or two children: spouse and each child equal parts; § 1924(3) applies | encoded | spouse: `the number of children through whom someone takes`, `the spouse's part next to the first order` (fork F4) | A3 to A8, A16 | share, who inherits |
| 1931 (partner) | the surviving registered partner | deferred | the deposited text of §§ 1931 and 1933 names only the "Ehegatte"; the partner's share is in a text not deposited; every question that needs a share answers NOTHING, and a twin function reads the partner as a spouse (fork F1); the question whether the State inherits is answered from § 1936's own words, which name the Lebenspartner; done when the text that gives the partner his rights is deposited and the twin becomes the main answer | I1, H9 to H12 | six questions answer NOTHING; the State question is answered |
| 1932(1) | the Voraus: the household things and the wedding gifts beside the second order or grandparents; the household things as needed beside the first order | encoded | spouse: `the Voraus of the survivor`; the kind of Voraus only, not the things; "diese Gegenstände" is read as the household things alone (fork F17); none where the survivor takes the whole estate, also as the only relative of the second order (fork F21) | F, E10, E20, E22 | Voraus |
| 1932(2) | the rules on legacies apply to the Voraus | out-of-scope | § 1932(2) sends the Voraus to the rules on legacies (Vermächtnisse), which belong to testamentary succession, which the slice file puts out and which are not in the deposit; applying them would need rules on who may demand the thing, from whom and when, and none of that can be stated as a fact about a family tree; the encoding says what kind of Voraus the survivor has and leaves the claim itself to the rules the sentence names | none | not asked |
| 1933 sentences 1 and 2 | the spouse's right and the Voraus are excluded: divorce conditions met and the decedent applied or agreed; or the decedent could apply to annul the marriage and had | encoded | spouse: `section 1933 excludes the survivor` | E3 to E8, E10 | through every share |
| 1933 sentence 3 | the excluded spouse is entitled to maintenance under §§ 1569 to 1586b | out-of-scope | the sentence gives the excluded spouse a right to maintenance "nach Maßgabe" of §§ 1569 to 1586b, sections of family law that are not deposited; it states no share and no amount, and the slice file asks for the heirs and their shares; the encoding therefore says only that the spouse is excluded and takes no Voraus, not what the spouse may claim instead; the independent author's X09 and X10 asked for it and could not be written, which is deliberate scope and not a gap in the shares | none | not asked |
| 1934 | a spouse who is also a relative takes as a relative too; the relative's share is a separate share | encoded | lines, spouse and estate: one `Share` for each capacity in the first and second order and where the spouse is excluded by § 1933 (fork F14); in the third order the spouse's own part is part of his share as the spouse by § 1931(1) sentence 2 and (2) (fork F19) | E9, E20, E22 (second order), E10 (excluded as the spouse), E11 to E15 and E21 (third order, where § 1934 adds nothing, fork F19), E16 to E18 (further orders), E19 (a cousin spouse beside the second order); independent H01 | separate shares |
| 1935 | an increase of a share through another heir's falling away counts as a separate share | encoded | estate: `the increase in the share of`, by running the rules twice (fork F8) | G1 to G8 | increase of my share |
| 1935 (effect) | the separate share for legacies, charges and equalisation | out-of-scope | testamentary law and the duty of equalisation (Ausgleichungspflicht) that § 1935 names, outside the slice; the encoding gives the increase and no more | none | not asked |
| 1936 sentence 1 | no relative, spouse or partner present: the Land of the last domicile, or of the habitual residence, inherits | encoded | estate: `the State that inherits`, `the State's share`, `the State inherits under section 1936` (which also answers where a registered partner survives) (forks F1, F9, F10) | H1 to H20 | does the State inherit |
| 1936 sentence 2 | otherwise the Federation | encoded | estate: `the State that inherits` | H3 to H5 | does the State inherit |
| lettered or repealed entries | none in the site's text between § 1924 and § 1936 | inert | the XML and the site's page of the whole Code have none; five document numbers are missing between § 1934 and § 1935, and the site does not say what they were; nothing is listed from memory | none | not asked |
| 1922, 1923 | Gesamtrechtsnachfolge; Erbfähigkeit (including a child conceived and not yet born) | out-of-scope | outside the range; whether a person was "alive at the death", an unborn child included, is the person's to state in the standing | none | not asked |
| 1937 and following | testamentary succession | out-of-scope | outside the range | none | not asked |
| forced shares, liabilities, Land and EU law | Pflichtteil, the estate's liabilities, the Land-law and EU-law layers | out-of-scope | the slice file puts them out | none | not asked |
| renunciation, disqualification, renunciation by contract | what makes a person fall away and what it does to his descendants | out-of-scope | sections outside the range (§ 2346 and the like) are not deposited; the person states the standing (fork F3) | A10, A11 | through every share |
| §§ 1363 and following, § 1371 | the matrimonial property regimes and the equalisation of accrued gains | out-of-scope | the regime is an input (`Property regime`); no rule of the regimes is encoded (fork F5) | I, J | can § 1371 change the shares |
| footnotes | the site's footnotes to §§ 1924 to 1936 | out-of-scope | none of the 13 sections has a footnote in the XML | none | not asked |
| transitional law | which text of §§ 1924 to 1936 governs a death before the present text | out-of-scope | the encoding applies the text of the site's reading version of 2026-11-30 to every death; rules on which text governs an earlier death, if there are any, are not in the deposit | none | all |

**Counts by disposition:** encoded 29, inert 1, out-of-scope 11, deferred 2 (43 rows).
The two deferred rows are the surviving registered partner, for whom the encoding answers NOTHING until the text that gives the partner his rights is deposited (fork F1), and § 1925(4), which needs § 1756 (fork F13); each row says what would finish it.
Under-coverage inside the encoded rows: the Voraus is a kind and not a list of things; § 1935 gives the increase and not its legal effect.

## 5. Fork register

The register is `registers/fork-register.json` (21 entries, validated against the `fork-register` schema, section 7); this section is generated from it, so the two cannot differ.
Every taken reading below is **taken by Claude 2026-11-30 (fork F19: retaken 2026-12-02; forks F20 and F21: 2026-12-05), no domain expert has reviewed it**.
"Hand calculation, not run" marks a figure for another reading that the code has no switch for, so no test runs it; where a reading is a constructor of an input (forks F3, F13) or a twin function (fork F1), the entry says so and a test runs it.
The code comments cite the fork numbers.
Each heading is the question the fork settles, one plain line.


### F1: Does a surviving registered partner take under §§ 1931 and 1933?

Provisions: BGB § 1931(1); BGB § 1933; BGB § 1936.
Where: `er-law-estate.l4`, `the shares of the estate`.
The text: "Der überlebende Ehegatte des Erblassers ist neben Verwandten der ersten Ordnung zu einem Viertel, neben Verwandten der zweiten Ordnung oder neben Großeltern zur Hälfte der Erbschaft als gesetzlicher Erbe berufen."

- **noAnswer** (taken): The deposited text of §§ 1931 and 1933 names only the Ehegatte. § 1936 names the Lebenspartner only to keep the State out. The rule that puts a registered partner in the spouse's place is in a text that is not deposited and was not read, so the encoding answers NOTHING for a case with a surviving registered partner.
- **readAsSpouse** (live): The surviving registered partner takes the spouse's share under § 1931 and the Voraus under § 1932, and is excluded in the cases of § 1933. The slice's scope names the registered partner in §§ 1931 and 1933, and § 1936 puts the partner beside the spouse. Run by the twin function `the shares of the estate with a registered partner read as a spouse`.

Taken: **noAnswer**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text that gives the partner his rights is not in the deposit, and the rule for a question the text does not answer is NOTHING. Case for readAsSpouse: the scope of this slice names the registered partner in §§ 1931 and 1933, § 1936 treats the partner as one of the persons whose presence keeps the State out, and an encoding that answers NOTHING for every surviving registered partner is useless to the people it would help; a reviewer who has the text of the statute that governs registered partnerships can move the twin to the main answer in one line (`the shares of the estate`). The twin is tested (I1) and the main answer is the NOTHING.
Divergence: observable; status: resolved.
Witness: er-tests.l4 I1 (NOTHING, and the twin gives Sam 1/4, Ann 3/4); er-cases-seat.l4 K partner (six questions answer NOTHING); tests-independent.l4 L01, L02, L03 (expected failures, 5 assertions).
Note: Hand calculation for the twin: a child and a registered partner read as a spouse: the partner a quarter, the child three quarters; the twin runs it.
Note: The question whether the State inherits is not left to NOTHING: § 1936 names the Lebenspartner itself, so `the State inherits under section 1936` answers JUST FALSE where a relative takes or a registered partner is present, and JUST TRUE where the partner renounced and no relative takes (as for a spouse, fork F9). JUST FALSE for a bare partner presumes that the registered-partnership statute, which is not deposited, gives the partner a right to inherit (fork F9 says how); JUST TRUE for a renounced partner rests on F9. It answers NOTHING where the person gives the partner any one fact of the kind § 1933 asks about, because the deposited text does not say whether a partner's right can be excluded that way. Tests er-tests.l4 H9 to H12 and er-cases-seat.l4; the independent author's T05 and L03 (State) pass.
Note: A partner who states exactly one of the four facts of the kind § 1933 asks about gets NOTHING on the State question (er-tests.l4 H17 to H20). The contrary point: on the pattern of § 1933 each of its two cases needs two of the facts, so one alone could exclude nobody and the answer would be JUST FALSE; that pattern is the spouse's rule, and no deposited section extends it, or says anything else, about excluding a partner.
Note: The independent author expected the partner to take the spouse's shares (L01 to L03) from the statute on registered partnerships, which is not deposited; its five assertions that need a share for the partner fail on purpose.

### F2: In § 1931(1) sentence 2, is what descendants of grandparents would get counted in the other half, or in the whole estate?

Provisions: BGB § 1931(1) sentence 2; BGB § 1926(3); BGB § 1926(4).
Where: `er-law-spouse.l4`, `the shares with a surviving spouse`.
The text: "Treffen mit Großeltern Abkömmlinge von Großeltern zusammen, so erhält der Ehegatte auch von der anderen Hälfte den Anteil, der nach § 1926 den Abkömmlingen zufallen würde."

- **ofTheOtherHalf** (taken): The other half is divided as § 1926 divides an estate, and the parts that fall to descendants of grandparents go to the spouse: the spouse's whole share is a half plus those parts, and the grandparents in person take the rest of the other half. With Gus dead and survived by Uma and Una, and the other three grandparents living, the spouse takes 5/8 and each living grandparent 1/8.
- **ofTheWholeEstate** (arguable): § 1926 is applied to the whole estate to find the descendants' share (1/4 in the same case); the spouse takes that share in addition to the half, 3/4, and the three living grandparents share what is left, 1/4, equally.

Taken: **ofTheOtherHalf**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The sentence says the spouse takes the part "von der anderen Hälfte", so the share is a part of the half and is figured on the half. Case for ofTheWholeEstate: "den Anteil, der nach § 1926 den Abkömmlingen zufallen würde" points at the share § 1926 would give, and § 1926 divides an estate, not a half of one; read that way the descendants' share is the larger and the grandparents' shares shrink. A reviewer who prefers it changes the 1/2 in `the shares with a surviving spouse` for the third order to a computation on the whole.
Divergence: observable; status: resolved.
Witness: er-tests.l4 C8 (5/8 and 1/8, 1/8, 1/8); er-tests.l4 C10 (no descendants: 1/2, 1/4, 1/8, 1/8).
Note: Hand calculation, not run: the code has no switch for ofTheWholeEstate. In C8 the descendants' stem, Gus's, is one quarter of the whole estate under § 1926; the spouse then holds 1/2 + 1/4 = 3/4, and Gwen, Gil and Gina share 1/4: 1/12 each. The shares add up to 3/4 + 3/12 = 1.

### F3: What does a person's falling away do to his own descendants?

Provisions: BGB § 1924(3); BGB § 1924(2).
Where: `er-nouns.l4`, `Standing at the death`.
The text: "An die Stelle eines zur Zeit des Erbfalls nicht mehr lebenden Abkömmlings treten die durch ihn mit dem Erblasser verwandten Abkömmlinge (Erbfolge nach Stämmen)."

- **personStatesTheEffect** (taken): The text says only "nicht mehr lebend". What renunciation, disqualification or a renunciation by contract do to the person's descendants is in sections outside the deposit, and may not be the same for each, so the person states the effect with the standing: `Fell away and his line steps in` or `Fell away with his line`.
- **alwaysStepIn** (arguable): Every person who falls away counts as having died before the death, and his descendants step into his place.
- **neverStepIn** (arguable): A person who falls away takes nothing and nobody takes through him.

Taken: **personStatesTheEffect**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The sections that say what falling away does (§ 2346 and the sections on renunciation and disqualification) are outside the slice, and the slice file says to take the effect of a renunciation as an input. Both other readings stay available as the two standings, so the encoding does not choose between them. Case for alwaysStepIn: § 1924(3) is stated for a descendant who is "nicht mehr lebend", and a reader may take every person who falls away to be in that position for the purpose of the rule, so that his descendants always step in; no deposited section says so, which is why the encoding leaves the choice to the person.
Divergence: observable; status: resolved.
Witness: er-tests.l4 A10 (steps in: Ann 1/2, Rae1 1/4, Rae2 1/4); er-tests.l4 A11 (line cut off: Ann 1); er-tests.l4 D6.
Note: Both readings run: they are two constructors of the input.

### F4: In § 1931(4), does a dead child whose descendants take count as one of the "one or two children"?

Provisions: BGB § 1931(4); BGB § 1924(3).
Where: `er-law-spouse.l4`, `the number of children through whom someone takes`.
The text: "Bestand beim Erbfall Gütertrennung und sind als gesetzliche Erben neben dem überlebenden Ehegatten ein oder zwei Kinder des Erblassers berufen, so erben der überlebende Ehegatte und jedes Kind zu gleichen Teilen; § 1924 Abs. 3 gilt auch in diesem Falle."

- **countStems** (taken): The children counted are the decedent's children through whom someone takes: a living child, or a dead one whose descendants take his place. The spouse and each such stem take equal parts, and a dead child's part is divided among his descendants by § 1924.
- **countLivingChildren** (arguable): Only living children are counted. Where the only children are dead and their descendants take, no child is "berufen", subsection (4) does not apply, and the spouse takes the quarter of subsection (1).

Taken: **countStems**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The closing words, "§ 1924 Abs. 3 gilt auch in diesem Falle", say that substitution applies in this case, which only matters if a dead child can be one of the children counted. Case for countLivingChildren: "Kinder" in subsection (4) is the word § 1924(4) uses for the living children, while the descendants stepping in are "Abkömmlinge" in § 1924(3), so a grandchild is not a Kind who is berufen.
Divergence: observable; status: resolved.
Witness: er-tests.l4 A3 to A8 (one, two, three stems; A6: one dead child with two living children: spouse 1/2).
Note: Hand calculation, not run: A6 under countLivingChildren: no living child, so the quarter: Sam 1/4, Bea 3/8, Bo 3/8.

### F5: Are the shares those of §§ 1924 to 1936 alone, or after § 1371?

Provisions: BGB § 1931(3); BGB § 1931(1); BGB § 1371.
Where: `er-law-spouse.l4`, `the spouse's part next to the first order`.
The text: "Die Vorschrift des § 1371 bleibt unberührt."

- **sharesBeforeSection1371** (taken): The encoding gives the shares that §§ 1924 to 1936 give, and says through `section 1371 may change the shares` and the seat question on § 1371 whether § 1371 can change them (a surviving spouse, and the community of accrued gains). They add up to exactly 1.
- **sharesAfterSection1371** (arguable): The shares are those after § 1371 has been applied to a spouse in the community of accrued gains. The text of § 1371 is not deposited and is not encoded, so the encoding cannot give these numbers.

Taken: **sharesBeforeSection1371**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The slice file says to take the property regime as an input and not to encode §§ 1363 and the following, and § 1371 is not deposited. Subsection (3) says § 1371 "bleibt unberührt", that is, it applies in addition to § 1931, so the shares of § 1931 are well defined without it. Case for sharesAfterSection1371: the community of accrued gains is the regime of a couple who made no other agreement, so (on the encoder's understanding, which the deposit does not bear out) for most spouses the shares this encoding gives are not the final shares, and an answer that is wrong for the commonest regime is of little use; the cost of the reading taken is that the seat answers need the second question beside them. This is the most consequential fork in the row.
Divergence: observable; status: resolved.
Witness: er-tests.l4 I (the flag, and sums of 1 under each regime J); er-cases-seat.l4 (the § 1371 question); tests-independent.l4 Z01 to Z06 (expected failures).
Note: No figure is given for the other reading: the text of § 1371 is not deposited.
Note: The independent author expected the quarter that, from recall, § 1371(1) adds for a spouse in the community of accrued gains (Z01 to Z06, 6 assertions); § 1371 is not deposited, so those assertions fail on purpose.

### F6: Does a relative who cannot take count as present, for the order of precedence and for the spouse's share?

Provisions: BGB § 1930; BGB § 1931(1); BGB § 1931(2).
Where: `er-law-remote.l4`, `some relative takes in order`.
The text: "Ein Verwandter ist nicht zur Erbfolge berufen, solange ein Verwandter einer vorhergehenden Ordnung vorhanden ist."

- **onlyThoseWhoCanTake** (taken): A relative is "vorhanden" only if he takes, or someone takes through him: a person who fell away with his line, and one through whom nobody takes, does not exclude a more remote order nor count for the size of the spouse's share.
- **allLivingRelatives** (arguable): Every relative who was alive at the death is "vorhanden", even one who renounced. A sole child who renounced, with no descendants, still keeps the parents out and the spouse at a quarter, and nobody takes the rest.

Taken: **onlyThoseWhoCanTake**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: A rule that left an estate with no heir because a child renounced cannot be what § 1930 means, and the person states through the standing whether a relative is treated as dead. Case for allLivingRelatives: the word is "vorhanden", which asks whether the relative exists, not whether he accepts; a reading by which renunciation changes who counts as present makes § 1930 depend on later acts.
Divergence: observable; status: resolved.
Witness: er-tests.l4 B10, B11 (a child who fell away with his line, parents living); er-tests.l4 D11 (no relative can take).
Note: Hand calculation, not run: B10 under allLivingRelatives: the first order is occupied by Ann, who takes nothing; the parents are excluded; nobody takes, and the text gives no answer.

### F7: How is the degree of relationship counted in § 1928(3)?

Provisions: BGB § 1928(3); BGB § 1929(2).
Where: `er-law-remote.l4`, `the relatives at a degree below`.
The text: "Leben zur Zeit des Erbfalls Urgroßeltern nicht mehr, so erbt von ihren Abkömmlingen derjenige, welcher mit dem Erblasser dem Grade nach am nächsten verwandt ist; mehrere gleich nahe Verwandte erben zu gleichen Teilen."

- **birthsUpAndDown** (taken): The degree is the number of births that connect the two: the generations from the decedent up to the ancestor, plus the generations from the ancestor down to the relative. A relative who descends from two ancestors has the nearer degree.
- **depthBelowTheAncestor** (live): Only the generations below the ancestor are counted.

Taken: **birthsUpAndDown**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The definition of the degree is in a section that is not deposited. The two readings compare the same candidates in every case this encoding can express, because every candidate in one order lies under an ancestor of the same generation, so adding that generation to each degree changes no comparison. A reviewer should still read the count in `the relatives at a degree below`.
Divergence: extensionally-equivalent; status: resolved.
Witness: none.
Note: Tests that exercise the count: er-tests.l4 D2 to D6.
Note: The two readings differ only if candidates under ancestors of different generations were compared, which the encoding does not do: one order at a time.

### F8: Does § 1935 apply where the person who dropped out died before the decedent?

Provisions: BGB § 1935.
Where: `er-law-estate.l4`, `the increase in the share of`.
The text: "Fällt ein gesetzlicher Erbe vor oder nach dem Erbfall weg und erhöht sich infolgedessen der Erbteil eines anderen gesetzlichen Erben, so gilt der Teil, um welchen sich der Erbteil erhöht, in Ansehung der Vermächtnisse und Auflagen, mit denen dieser Erbe oder der wegfallende Erbe beschwert ist, sowie in Ansehung der Ausgleichungspflicht als besonderer Erbteil."

- **notIfPredeceased** (taken): A person who died before the death was never an heir, so he does not fall away: only a person who fell away, whether before the death or after it, is put back in the "before" run. The increase of an heir is what he holds now less what he would hold with those persons back, if that is more than nothing and he would hold something even so.
- **alsoIfPredeceased** (arguable): A relative who died before the death also "fällt ... weg", "vor oder nach dem Erbfall", so a sibling's share is partly an increase whenever another sibling died earlier without descendants.

Taken: **notIfPredeceased**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Under the other reading almost every share in a family where someone died young would count as partly an increase, which makes the separate share of § 1935 swallow the ordinary case. The encoding measures the increase per heir, on his total; a person who takes only by stepping into the place of one who fell away has no increase. Case for alsoIfPredeceased, which the independent author took (I01, I02): the words "Fällt ein gesetzlicher Erbe vor oder nach dem Erbfall weg" are plain, a person who died before the death has certainly "fallen away" before it, and § 1935 speaks of a "gesetzlicher Erbe" who falls away, which a relative called by §§ 1924 to 1930 is whether or not he lived to the death; on that reading the child who died young without descendants (I01) leaves the two other children an increase of 1/6 each, and the mother who died without descendants (I02) leaves the father an increase of 1/2. The two readings cannot both be right; the three assertions stay failing as expected failures. The author's post-freeze P2 asserts the same increase for a child who disclaims, which the encoding treats as falling away and which passes.
Divergence: observable; status: resolved.
Witness: er-tests.l4 G1 (1/6 each), G3 (died before: none), G5 to G7; tests-independent.l4 I01, I02 (expected failures, 3 assertions).
Note: Hand calculation, not run: G3 under alsoIfPredeceased: Cy restored, before 1/3 each, now 1/2 each: the increase would be 1/6 for Ann and for Bob.

### F9: In § 1936, is a spouse or relative who cannot take "vorhanden"?

Provisions: BGB § 1936; BGB § 1933.
Where: `er-law-estate.l4`, `the shares of the estate for a spouse or nobody`.
The text: "Ist zur Zeit des Erbfalls kein Verwandter, Ehegatte oder Lebenspartner des Erblassers vorhanden, erbt das Land, in dem der Erblasser zur Zeit des Erbfalls seinen letzten Wohnsitz oder, wenn ein solcher nicht feststellbar ist, seinen gewöhnlichen Aufenthalt hatte."

- **ableToTake** (taken): "vorhanden" means able to take: the State inherits whenever nobody takes under §§ 1924 to 1934, including where the only spouse is excluded by § 1933 or fell away and the only relatives fell away with their lines.
- **aliveAtTheDeath** (arguable): "vorhanden" means alive at the death, whether or not he can take. Where the only survivor is a spouse excluded by § 1933, a spouse is present, the State does not inherit, and the text deposited names no other heir.

Taken: **ableToTake**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The State is the heir of last resort, and a reading that leaves an estate with no heir is not one the text invites. This is the same reading as in fork F6. Case for aliveAtTheDeath: the section lists persons by their status (Verwandter, Ehegatte, Lebenspartner), not by whether they inherit, and the spouse excluded by § 1933 is still the Ehegatte.
Divergence: observable; status: resolved.
Witness: er-tests.l4 H7 (all relatives fell away with their lines: the State inherits); er-tests.l4 H8 (the only survivor is excluded by § 1933: the State inherits).
Note: Hand calculation, not run: H8 under aliveAtTheDeath: no heir; the encoding would have to answer NOTHING.
Note: A surviving registered partner (fork F1): JUST FALSE for a partner present with none of the facts of § 1933 is what § 1936's words give under aliveAtTheDeath outright; under ableToTake, the reading taken, it presumes that the registered-partnership statute, which is not deposited (only § 1936 is), gives the partner a right to inherit. JUST TRUE for a partner who renounced and with no relative rests on ableToTake, so on this fork. Any one of the four facts of the § 1933 kind alone gives NOTHING, because the deposited text does not say whether a partner's right can be excluded in that way. er-tests.l4 H17 to H20 set one fact each (H12 and a seat case set two); the contrary point for a single fact is in fork F1.

### F10: If the last domicile is known but is not in a German Land, is it "nicht feststellbar"?

Provisions: BGB § 1936.
Where: `er-law-estate.l4`, `the State that inherits`.
The text: "Im Übrigen erbt der Bund."

- **knownDomicileDecides** (taken): A domicile that is established but lies outside every German Land is a domicile that can be established, so the habitual residence is not looked at, and "Im Übrigen" the Federation inherits.
- **outsideLandCountsAsNone** (arguable): A domicile outside every Land counts as none, so the Land of the habitual residence inherits, if there is one.

Taken: **knownDomicileDecides**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: "nicht feststellbar" is about proof, not place. Case for outsideLandCountsAsNone: the Land inherits "in dem der Erblasser ... seinen letzten Wohnsitz hatte", and a domicile in no Land gives no Land, so the sentence on the habitual residence is the natural next step.
Divergence: observable; status: resolved.
Witness: er-tests.l4 H3 (domicile outside any Land, residence in Hessen: the Federation).
Note: Hand calculation, not run: H3 under outsideLandCountsAsNone: "the Land Hessen" instead of "the Federation".

### F11: Where both parents are dead and only one has descendants, who takes the second order?

Provisions: BGB § 1925(2); BGB § 1925(3); BGB § 1926(4).
Where: `er-law-lines.l4`, `the shares among stems`.
The text: "Lebt zur Zeit des Erbfalls der Vater oder die Mutter nicht mehr, so treten an die Stelle des Verstorbenen dessen Abkömmlinge nach den für die Beerbung in der ersten Ordnung geltenden Vorschriften."

- **stemsThatTakeShare** (taken): The stems through which someone takes share the order equally. Where both parents are dead and only one has descendants, they take the whole of the order, as § 1926(4) says in terms for grandparents.
- **emptyStemLapses** (arguable): A parent who is dead without descendants leaves his half to nobody: the other parent's descendants take only their own half, and the other half is a gap the text does not fill.

Taken: **stemsThatTakeShare**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text answers, by cross-reference. § 1925(3) sentence 1 puts the descendants of a dead parent in his place "nach den für die Beerbung in der ersten Ordnung geltenden Vorschriften", and under the first-order rules a stem in which nobody takes is not counted (§ 1924(3), (4); test A9), so the stems that exist share the order; § 1930 keeps the order occupied while a descendant of either parent takes; and sentence 2 gives the whole to the surviving parent where the dead one has no descendants, which is the same idea. § 1926(4) says it in terms for grandparents. Case for emptyStemLapses: the cross-reference is an argument and not a quotation: § 1925(3) speaks only of one parent living, and a reader who wants the text to say it in terms for the second order may find that it does not; on that reading the answer would be NOTHING, with the other parent's descendants entitled to no more than their own half.
Divergence: observable; status: resolved.
Witness: er-tests.l4 B12 (Fay dead with a child Sue, Mia dead without descendants: Sue 1).
Note: Hand calculation, not run: B12 under emptyStemLapses: Sue 1/2 and half the estate with no taker.

### F12: Within a line, is the share divided by stems at each level, or equally among descendants of the same degree?

Provisions: BGB § 1924(3); BGB § 1924(4).
Where: `er-law-lines.l4`, `the shares of the descendants of`.
The text: "An die Stelle eines zur Zeit des Erbfalls nicht mehr lebenden Abkömmlings treten die durch ihn mit dem Erblasser verwandten Abkömmlinge (Erbfolge nach Stämmen)."

- **perStirpes** (taken): Each dead descendant's part passes to his own descendants, who divide it equally among themselves, at every level. The text names the stems in the same sentence.
- **perCapita** (rejected): All living descendants of a dead child divide his part equally, whatever their degree.

Taken: **perStirpes**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The words "Erbfolge nach Stämmen" in § 1924(3) decide it, so this is listed so that a reviewer can see that the text, not the encoder, takes the reading. Case for perCapita: § 1924(4) says only that "Kinder" take equal parts, and nothing says a grandchild's share depends on how many of his cousins' parents died, which is the usual argument against stems; the text answers it with the parenthesis.
Divergence: observable; status: resolved.
Witness: er-tests.l4 A1 (Bea 1/6, Bia and Bix 1/12 each).
Note: Hand calculation, not run: A1 under perCapita: Ben's third divided equally among Bea, Bia and Bix, 1/9 each.

### F13: How is § 1925(4), the adoption cases of § 1756, handled?

Provisions: BGB § 1925(4); BGB § 1756.
Where: `er-law-lines.l4`, `the shares of the second order`.
The text: "In den Fällen des § 1756 sind das angenommene Kind und die Abkömmlinge der leiblichen Eltern oder des anderen Elternteils des Kindes im Verhältnis zueinander nicht Erben der zweiten Ordnung."

- **personLeavesThemOut** (taken): § 1756 is not deposited, so the encoding cannot say which adoptions are meant. The person states the effect: a relative who is not an heir of the second order in relation to the decedent is left out of the lists, or is given the standing `Fell away with his line`.
- **encodeSection1756** (arguable): The adoption facts (who was adopted by whom, and whether the adoptive parent is a relative or the spouse of a parent) are inputs, and the encoding applies § 1756 and § 1925(4).

Taken: **personLeavesThemOut**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The sentence is in the range and is not built, so its coverage row is deferred; the slice file does not mention adoption. It cannot be applied without § 1756, which is not deposited, so the person states the effect. Case for encodeSection1756: subsection (4) is in the slice, so a row that leaves it to the caller leaves a provision of the range unencoded, and the independent author could not write its scenario N01 because the encoding has no input for it; the row is done when § 1756 is deposited and the adoption facts become inputs.
Divergence: unassessed; status: resolved.
Witness: none.
Note: No test: nothing in the encoding applies the sentence.
Note: The independent author could not write N01 (adoption in a case of § 1756): the encoding has no input for it.

### F14: Does § 1933 take away a spouse's share as a relative (§ 1934)?

Provisions: BGB § 1933; BGB § 1934.
Where: `er-law-estate.l4`, `the shares of the estate for a spouse or nobody`.
The text: "Das Erbrecht des überlebenden Ehegatten sowie das Recht auf den Voraus ist ausgeschlossen, wenn zur Zeit des Todes des Erblassers die Voraussetzungen für die Scheidung der Ehe gegeben waren und der Erblasser die Scheidung beantragt oder ihr zugestimmt hatte."

- **onlyTheSpousesRight** (taken): § 1933 excludes "das Erbrecht des überlebenden Ehegatten" and the Voraus. A survivor who is also a relative still takes as a relative, because § 1934 says he "erbt zugleich als Verwandter" and gives that share a character of its own.
- **allRights** (arguable): A spouse excluded by § 1933 takes nothing at all, as a relative or otherwise.

Taken: **onlyTheSpousesRight**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The exclusion names one right, and § 1934 makes the relative's share separate. Case for allRights: a marriage that was ending in divorce is the reason for the exclusion, and the reason does not fit giving the same person a half-sibling's share.
Divergence: observable; status: resolved.
Witness: er-tests.l4 E9 (the spouse as a relative: 3/4); er-tests.l4 E10 (excluded by § 1933: Sam still 1/2 as a relative).
Note: Hand calculation, not run: E10 under allRights: Sam nothing, Hal 1.

### F15: Is a person who stands in two places in the family tree one person with two shares?

Provisions: BGB § 1927; BGB § 1934.
Where: `er-nouns.l4`, `Person`.
The text: "Wer in der ersten, der zweiten oder der dritten Ordnung verschiedenen Stämmen angehört, erhält den in jedem dieser Stämme ihm zufallenden Anteil. Jeder Anteil gilt als besonderer Erbteil."

- **sameNameSamePerson** (taken): A person is recognised by his name: the same name in two lists is one person, who holds one share for each stem (§ 1927) and one more for the survivor's capacity as the spouse (§ 1934); the total is the sum of the separate shares.
- **eachPlaceIsAPerson** (rejected): Each appearance in the tree is a different person.

Taken: **sameNameSamePerson**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text speaks of one person who belongs to several stems, so identity cannot be by position. The caller carries the burden of one name per person; a misspelt name makes one person into two and the total into two shares, which the encoding cannot see.
Divergence: observable; status: resolved.
Witness: er-tests.l4 A14, B3, E9 (separate shares counted).
Note: A name used for two different people would merge them: the encoding does not check names.

### F16: What is a "Großelternpaar"?

Provisions: BGB § 1926(3); BGB § 1926(4).
Where: `er-nouns.l4`, `Family of the decedent`.
The text: "Lebt zur Zeit des Erbfalls von einem Großelternpaar der Großvater oder die Großmutter nicht mehr, so treten an die Stelle des Verstorbenen dessen Abkömmlinge."

- **theTwoSides** (taken): A pair of grandparents is the parents of one of the decedent's parents, so there are two pairs, one for each side. The caller lists them.
- **pairsByMarriage** (arguable): A pair is two grandparents who were married to each other, so one side can hold more than one pair where a grandparent married again.

Taken: **theTwoSides**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text does not define the pair. The two-sides reading is the one that makes the third order divide in halves in the plain case. Case for pairsByMarriage: "Paar" suggests a couple, and a half-brother of the decedent's parent descends from one grandparent only.
Divergence: unassessed; status: resolved.
Witness: none.
Note: Tests that use the two sides: er-tests.l4 C1 to C10.
Note: Each list holds at most two persons; the encoding does not check it.

### F17: Does "diese Gegenstände" in § 1932(1) sentence 2 include the wedding gifts?

Provisions: BGB § 1932(1) sentence 1; BGB § 1932(1) sentence 2.
Where: `er-law-spouse.l4`, `the Voraus of the survivor`.
The text: "Ist der überlebende Ehegatte neben Verwandten der ersten Ordnung gesetzlicher Erbe, so gebühren ihm diese Gegenstände, soweit er sie zur Führung eines angemessenen Haushalts benötigt."

- **householdThingsOnly** (taken): "diese Gegenstände" takes up the noun of sentence 1, the Gegenstände that belong to the household (as far as they are not Zubehör eines Grundstücks), and the Hochzeitsgeschenke are a separate noun joined by "und": next to the first order the survivor can claim only household things, and only as he needs them for an appropriate household. The constructor is named for the household things alone.
- **householdThingsAndWeddingGifts** (arguable): "diese Gegenstände" means everything sentence 1 gives as the Voraus, so the wedding gifts too, as far as the survivor needs them for an appropriate household.

Taken: **householdThingsOnly**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The pronoun "diese" points back to a noun, and the noun the sentence has is Gegenstände. Case for householdThingsAndWeddingGifts: a wedding gift is also a Gegenstand (a thing), sentence 1 lists both kinds as the Voraus, and "diese Gegenstände" is the shortest way to refer to all of it; read so, the first-order Voraus has two kinds of thing as needed and the constructor `the household things the survivor needs for an appropriate household` would need a companion.
Divergence: observable; status: resolved.
Witness: er-tests.l4 F1 (E4 case); er-tests.l4 A2 (the Voraus beside children).
Note: Hand calculation, not run: the code has no constructor for the other reading; the answer would name the wedding gifts as needed as well.

### F18: Does each parent, and each grandparent, head a stem of his own, so that a person who descends from both holds two separate shares (§ 1927)?

Provisions: BGB § 1927; BGB § 1925(3); BGB § 1926(3); BGB § 1928(2).
Where: `er-law-lines.l4`, `the shares among stems`.
The text: "Wer in der ersten, der zweiten oder der dritten Ordnung verschiedenen Stämmen angehört, erhält den in jedem dieser Stämme ihm zufallenden Anteil. Jeder Anteil gilt als besonderer Erbteil."

- **eachAncestorHeadsAStem** (taken): In the second and third order each parent and each grandparent heads a stem, because the sections give each of them an equal part and put his descendants in his place. A full brother, who descends from both parents, belongs to two stems and holds two separate shares; an uncle who descends from both members of a pair of grandparents likewise.
- **onePerPair** (arguable): A person who descends from both members of a pair holds one separate share, the sum of the two parts; "Stämme" are the lines of the decedent's ancestors, and § 1928(2) speaks of "Linien", not of persons.

Taken: **eachAncestorHeadsAStem**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: The text does not say whether each parent heads a stem; the encoding takes them to because the sections divide each order by persons (the parents take equal parts, a dead parent's descendants take his place) and the first order's stems are headed by a person. The totals do not depend on the choice: only the count of separate shares (the seat's question on separate shares) and anything that attaches to a separate share outside this slice do. Case for onePerPair: the word "Stämme" in § 1927 is used for lines, § 1928(2) calls the lines "Linien", and the plain case of a full sibling, who has two parents, is not usually thought of as having two inheritances.
Divergence: observable; status: resolved.
Witness: er-tests.l4 B3 (Sid holds two separate shares); er-tests.l4 A14; er-cases-seat.l4 K parents (Sid: 2); tests-independent.l4 C05 (an uncle through both grandparents of a pair: 1/4 and 1/4, which passes).
Note: Hand calculation, not run: B3 under onePerPair: Sid holds one share of 5/12, Sue one of 5/12 and Hal one of 1/6; the totals are the same.

### F19: Beside grandparents, how many separate shares does a spouse hold who is also a descendant of grandparents, and does his own kinship share stay apart from his share as the spouse?

Provisions: BGB § 1934; BGB § 1931(1) sentence 2; BGB § 1931(2); BGB § 1927.
Where: `er-law-spouse.l4`, `the shares with a surviving spouse`.
The text: "Gehört der überlebende Ehegatte zu den erbberechtigten Verwandten, so erbt er zugleich als Verwandter. Der Erbteil, der ihm auf Grund der Verwandtschaft zufällt, gilt als besonderer Erbteil."

- **foldedIntoTheSpousesShare** (taken): § 1931(1) sentence 2 gives "der Ehegatte", from the other half, "den Anteil, der nach § 1926 den Abkömmlingen zufallen würde"; the survivor's own part as a descendant of grandparents is such a part, so it is part of his share as the spouse, in one share. § 1934 applies where the spouse belongs to the "erbberechtigten Verwandten", and beside a spouse a descendant of grandparents inherits as a relative neither under sentence 2 nor under § 1931(2), which gives the spouse "die ganze Erbschaft" where no grandparent lives. § 1931(1) sentence 2 speaks only of grandparents and their descendants and has no counterpart for the second order, where the kinship share is therefore a separate share (E9, E20, E22).
- **ownShareStaysSeparatePerStem** (live): What falls to the survivor on the ground of his kinship stays apart from his share as the spouse, as in the second order, one separate share for each stem he belongs to (§ 1927); only what falls to other descendants of grandparents is added to his share as the spouse. The total is the same.
- **oneKinshipShare** (live): § 1934 sentence 2 speaks of "Der Erbteil" in the singular: what falls to the survivor on the ground of kinship is ONE separate share, the sum of his parts from each stem, beside his share as the spouse. For the survivor of the independent test H01 (a cousin through both grandparents of a pair): 1/2 as the spouse and one share of 1/4 as a relative.

Taken: **foldedIntoTheSpousesShare**, taken by Claude 2026-12-02, no domain expert has reviewed it.
Why: The first draft of this encoding (2026-11-30) folded the survivor's own part into his share as the spouse. A later round changed it to ownShareStaysSeparatePerStem, on the premise that the third order should match the second, where E9 keeps the kinship share apart. An independent review of that change showed that the premise fails and that the change broke § 1931(2): § 1931(1) sentence 2 has no counterpart for the second order, so § 1934 has work to do there, while in the third order sentence 2 gives the spouse what would fall to descendants, which includes his own part (E12: a stranger's part goes to the spouse, an identical part of the survivor would not); and with no grandparent living the per-stem code gave the survivor 1/2 as the spouse and two shares of 1/4 as a relative where § 1931(2) says "die ganze Erbschaft" (a spouse who is a relative of the fourth order already gets one share of 1). The reading is taken again on 2026-12-02, after the independent delta review, and restores the folded code; tests E11 to E21 and the seat cases work it out. The independent author's H01 expects one share of 1/4 beside the spouse's 1/2; the encoding gives one share of 3/4 as the spouse, so the count of the parts (line 1001) stays an expected failure and the shares and the total pass. Case for ownShareStaysSeparatePerStem: § 1934 sentence 2 says that the share that falls to the spouse on the ground of kinship is a separate share, § 1926(3) puts the descendants of a dead grandparent in his place beside living grandparents, so the survivor is among the relatives who may inherit, and § 1927 gives a separate share for each stem (the independent C05, an uncle through both grandparents of a pair, 1/4 and 1/4, and the author's correction P1 of its D01 counts the same way); on that reading § 1934 would otherwise be idle in the third order. Case for oneKinshipShare: the singular of sentence 2 is the plain words of the text, and § 1927 speaks of persons in different stems and does not mention the spouse. The three readings give the same total (3/4 for the survivor of E11) and a different number of separate shares: one, two, or one beside the spouse's share.
Divergence: observable; status: resolved.
Witness: er-tests.l4 E11, E12, E13 to E18 (Sam holds one share, as the spouse), E19 (a cousin spouse beside the mother: one share of 1/2), E20 (a second-order control: two shares), E21; er-cases-seat.l4 K cousin alone, K cousin beside a grandparent; tests-independent.l4 H01 (the shares and the total pass; the count of the separate parts, line 1001, is an expected failure).
Note: Under ownShareStaysSeparatePerStem (run as mutation 5, NOTES.md section 7, and worked out by hand): E11 gives Sam 1/2 as the spouse and 1/8 and 1/8 as a relative, three shares; E13 gives him 1/2 as the spouse and 1/4 and 1/4, three shares, where § 1931(2) says the whole estate. Under oneKinshipShare (hand calculation, not run) E11 gives him 1/2 as the spouse and one share of 1/4.
Note: The per-stem code of the previous round, put back as a mutation (NOTES.md section 7, mutation 5), turns 12 assertions of er-tests.l4 (E11 to E15 and E21) and 3 of er-cases-seat.l4 red, and none of tests-independent.l4 beyond its 15 expected failures; the shares still sum to 1, so only the spouse's share and the counts move.

### F20: Beside a spouse, does the part of a grandparent who died without descendants go to the other grandparent of the pair, or to the spouse?

Provisions: BGB § 1926(3) sentence 2; BGB § 1931(1) sentence 2.
Where: `er-law-lines.l4`, `the shares of the third order`.
The text: "Sind Abkömmlinge nicht vorhanden, so fällt der Anteil des Verstorbenen dem anderen Teil des Großelternpaars und, wenn dieser nicht mehr lebt, dessen Abkömmlingen zu."

- **toTheOtherOfThePair** (taken): The part goes to the other grandparent of the pair, who takes it in person, also beside a spouse. § 1926(3) sentence 2 says so in terms, and § 1931(1) sentence 2 gives the spouse only the share that under § 1926 "den Abkömmlingen zufallen würde": where the dead grandparent left no descendants, nothing of his part would fall to any.
- **toTheSpouse** (arguable): The part goes to the spouse. Beside a spouse only a grandparent's own share is left to grandparents, and what stands in for a dead grandparent goes to the spouse: with a descendant of the dead grandparent the spouse takes it by sentence 2, and it would be odd that the spouse takes less, and the surviving grandparent more, only because the dead grandparent left no descendant.

Taken: **toTheOtherOfThePair**, taken by Claude 2026-12-05, no domain expert has reviewed it.
Why: The code has applied this since the first draft; the independent review of the second round pointed out that no fork recorded it. The words of § 1926(3) sentence 2 send the part to the other of the pair, and § 1931(1) sentence 2 is tied to descendants, who are absent here. Case for toTheSpouse: the two cases beside each other give an odd result under the taken reading. With one grandparent of a pair dead leaving descendants, the spouse takes 1/2 and also that grandparent's 1/8, and the other of the pair takes 1/8 (C8: Sam 5/8, Gwen 1/8); with that grandparent dead without descendants the spouse takes 1/2 only and the other of the pair takes 1/4 (C10: Sam 1/2, Gwen 1/4). A reader who takes sentence 2 to express that nobody beside the spouse gains from a grandparent's death would give the spouse the 1/8 in both. How far that reading reaches, for instance to the quarter of a pair extinct without descendants under § 1926(4), is itself open.
Divergence: observable; status: resolved.
Witness: er-tests.l4 C10 (Gus dead without descendants beside a spouse: Sam 1/2, Gwen 1/4, Gil 1/8, Gina 1/8); tests-independent.l4 G10 (the same shape, which passes).
Note: Hand calculation, not run: C10 under toTheSpouse: Sam 5/8, Gwen 1/8, Gil 1/8, Gina 1/8.

### F21: Where the surviving spouse is the only relative of the second order, does he count as such a relative, and is there then a Voraus?

Provisions: BGB § 1931(1) sentence 1; BGB § 1931(2); BGB § 1932(1) sentence 1; BGB § 1934.
Where: `er-law-spouse.l4`, `the Voraus of the survivor`.
The text: "Sind weder Verwandte der ersten oder der zweiten Ordnung noch Großeltern vorhanden, so erhält der überlebende Ehegatte die ganze Erbschaft."

- **countsForTheSharesNotForTheVoraus** (taken): For the shares the survivor is a relative of the second order who is "vorhanden": § 1931(2) makes no exception for him, and § 1934 lets him inherit as a relative, so he takes a half as the spouse and the other half as a relative, in two shares. For the Voraus he is not "neben Verwandten": § 1932(1) sentence 1 gives it to a spouse who inherits beside relatives, and nobody stands beside himself or herself. He is the sole heir and nothing is set apart.
- **countsForSharesAndVoraus** (live): The same two shares, and the Voraus as beside the second order, the household things and the wedding gifts, although no one else is an heir: the words "neben Verwandten der zweiten Ordnung" in § 1932(1) are read as they are for the shares, with the survivor himself as the relative.
- **onlyOtherRelativesCount** (arguable): § 1931 and § 1932 mean other relatives throughout: nobody stands beside himself. The survivor takes the whole estate as the spouse under § 1931(2), in one share, and no Voraus is set apart.

Taken: **countsForTheSharesNotForTheVoraus**, taken by Claude 2026-12-05, no domain expert has reviewed it.
Why: The shares: § 1931(2) is stated by the absence of relatives and grandparents, and § 1934 expressly lets the spouse be one of the relatives. The Voraus: Claude decided on 2026-12-05, taken, not ruled, that the survivor here is the sole heir with nothing set apart, because § 1932(1) sentence 1 gives the Voraus to a spouse inheriting "neben" relatives and nobody stands beside himself or herself; that also agrees with the encoding's rule that nothing is set apart where the survivor takes the whole estate. Until that decision the encoding answered countsForSharesAndVoraus. Case for countsForSharesAndVoraus: the taken reading lets the survivor be the relative of the second order when it divides the estate and not when it asks about the Voraus, and a reader who wants the same words to mean the same in both sections would give the household things and the wedding gifts. Case for onlyOtherRelativesCount: it reads "neben" the same way in both sections, at the price of § 1934, and gives one share of 1.
Divergence: observable; status: resolved.
Witness: er-tests.l4 E22 (two shares of 1/2; no Voraus, sole heir), E20 (a control: a spouse beside another relative of the second order keeps the Voraus); er-cases-seat.l4 K only nephew (two shares; no Voraus).
Note: Hand calculation, not run: E22 under onlyOtherRelativesCount: one share of 1 as the spouse, and no Voraus.
Note: The answer under countsForSharesAndVoraus is what the code gives with its new line of `the Voraus of the survivor` removed (run as mutation 9, NOTES.md section 7): the Voraus assertions of E22 and of the seat case fail.

## 6. Answer table

The surviving spouse's share, and who takes the rest, by situation.
Each row is asserted in `er-tests.l4` under the label shown, with the expected value worked out by hand before the run.
The shares are those of §§ 1924 to 1936 alone (fork F5); "the rest" is divided by the rules of section 3.

| situation | the spouse takes | the rest goes to | provision | tests |
| --- | --- | --- | --- | --- |
| no survivor | nothing | the first order in which anyone takes, whole | §§ 1924 to 1930 | A1, B1 to B6, C1 to C6, D |
| spouse, relatives of the first order: three or more child stems in any regime, or any number in a regime other than separation of property | 1/4 | the child stems, 3/4 between them, by stems | § 1931(1) | A2, A3, A7, A8 |
| spouse, separation of property, one child stem | 1/2 | the child stem | § 1931(4) | A5, A6 |
| spouse, separation of property, two child stems | 1/3 | the two stems, 1/3 each | § 1931(4) | A4 |
| spouse, separation of property, three child stems | 1/4 | the three stems, 1/4 each | § 1931(1), (4) | A7 |
| spouse, relatives of the second order | 1/2 | the parents' stems, the other half | § 1931(1) | B7, B8, B9, B11 |
| spouse, grandparents, no descendants of grandparents | 1/2 | the grandparents, the other half, by § 1926; the part of a grandparent dead without descendants goes to the other of the pair (fork F20) | § 1931(1), § 1926(3) | C7, C10 |
| spouse, grandparents and descendants of grandparents | 1/2 plus the descendants' parts of the other half (5/8 in C8) | the grandparents in person (1/8 each in C8) | § 1931(1) sentence 2 (fork F2) | C8 |
| spouse, no relative of the first or second order, no grandparent living (also where the spouse is himself a relative of the third order or beyond) | the whole estate, in one share as the spouse | nobody | § 1931(2) | C9, E1, E2, E13 to E18 |
| spouse excluded by § 1933, or fallen away (the survivor states it, fork F3) | nothing as the spouse | as with no survivor | § 1933 | E3 to E8, G5 |
| spouse who is also a descendant of grandparents, beside grandparents in person | 1/2 plus what falls to every descendant of grandparents, his own part included, in one share as the spouse | the grandparents in person | § 1931(1) sentence 2, § 1934 (forks F2, F19) | E11, E12, E21 |
| spouse who is also a relative of the second order | 1/2 as the spouse, and what falls to him as a relative in a separate share | the other relatives of the second order; where there are none, the spouse takes the other half too, as a relative (fork F21) | § 1931(1), § 1934 | E9, E20, E22 |
| no relative takes, no spouse takes | nothing | the State: the Land, or the Federation | § 1936 | H1 to H8 |
| a registered partner survives | no share, the text that gives it is not deposited (fork F1) | for the State question only: the State does not inherit while the partner is present or a relative takes; it does if the partner renounced and no relative takes; no answer where the partner states any of the facts of the kind § 1933 asks about | § 1936 | H9 to H20 |

The Voraus (§ 1932(1)) is a kind, not an amount: the household things and the wedding gifts beside the second order or grandparents in person; the household things as needed beside the first order; none where the spouse takes the whole estate, also as the only relative of the second order (fork F21), or is not an heir (tests F1 to F9, E10, E20, E22).

## 7. Checks run

On 2026-12-05 the integration run on the merged tree, which holds the bytes of this row as deposited, ran `check.sh` twice with one saved copy of the development build (sha256 `730474515ef363f14524baab6b2715f85200e62cd8b3d46878409f6e8e7c51d3`), against main 1.6.113 and against 1.6.98: 10 modules, 949 satisfied, 15 failed (the declared ones), 0 refused, every module the same on main, exit status 0 both times.
It is later than the record runs quoted below, after which only the label saying who took one decision was reworded in comments, notes and the register.

The two `check.sh` runs below, the timings and the mutation checks were made on 2026-12-05, after the third round of fixes and the change to the Voraus that followed it, in the worktree, with `JL4_LIBRARY_PATH` unset; no `.l4` file and not `check.sh` changed between those runs and the commit.
`srcrefs.py`, the register validator and the scan of added lines were run on 2026-12-05 too, before the commit.
The `l4` of both runs is a copy of the installed development build taken at the start of the record run, because the installed file can be replaced during a run; its sha256 is 730474515ef363f14524baab6b2715f85200e62cd8b3d46878409f6e8e7c51d3 (`encoding.json`, `L4_BIN`).
It is the same file as the record runs of 2026-12-04 and of the third round earlier on 2026-12-05 (sha256 730474515e...), and not that of the two earlier ones (2026-11-30, sha256 247377a6...; 2026-12-02, sha256 5b63638c...); I did not build it.
The two runs went through the shared run lock, one heavy run at a time.

**Run 1: the installed development build against build 113.** `L4=<development build> L4_MAIN_BUILD=113 ./check.sh` (no `L4_MAIN`). The build was already in the cache and was the newest there; the proxy variables were pointed at a dead address, so that no request could leave the machine (the brief allows fetching only from the statute site). The exit status of `check.sh` was 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.113 (main, 96cbcca, 2026-12-03)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
er-cases-seat.l4                               0        54       0        0         0 |      0        54       0        0  same
er-fixtures.l4                                 0         0       0        0         0 |      0         0       0        0  same
er-law-estate.l4                               0         0       0        0         0 |      0         0       0        0  same
er-law-lines.l4                                0         0       0        0         0 |      0         0       0        0  same
er-law-remote.l4                               0         0       0        0         0 |      0         0       0        0  same
er-law-spouse.l4                               0         0       0        0         0 |      0         0       0        0  same
er-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
er-seat.l4                                     0         0       0        0         0 |      0         0       0        0  same
er-tests.l4                                    0       370       0        0         0 |      0       370       0        0  same
tests-independent.l4                          15       525      15        0        15 |     15       525      15        0  same
TOTAL (10 modules)                            15       949      15        0           |     15       949      15        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 1, verbatim:

```
(empty)
```

**Run 2: the installed development build against build 98.** `L4=<development build> L4_MAIN_BUILD=98 ./check.sh` (no `L4_MAIN`; build 98 was already in the cache, so nothing was fetched); exit status 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
er-cases-seat.l4                               0        54       0        0         0 |      0        54       0        0  same
er-fixtures.l4                                 0         0       0        0         0 |      0         0       0        0  same
er-law-estate.l4                               0         0       0        0         0 |      0         0       0        0  same
er-law-lines.l4                                0         0       0        0         0 |      0         0       0        0  same
er-law-remote.l4                               0         0       0        0         0 |      0         0       0        0  same
er-law-spouse.l4                               0         0       0        0         0 |      0         0       0        0  same
er-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
er-seat.l4                                     0         0       0        0         0 |      0         0       0        0  same
er-tests.l4                                    0       370       0        0         0 |      0       370       0        0  same
tests-independent.l4                          15       525      15        0        15 |     15       525      15        0  same
TOTAL (10 modules)                            15       949      15        0           |     15       949      15        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 2, verbatim:

```
(empty)
```

Read: both runs exit 0. Every module but one has 0 errors, 0 failed and 0 refused on both builds, and the main column equals the left one.
The exception is `tests-independent.l4`: it has 15 failed assertions (counted as 15 errors), which is the number `check.sh` expects for that file (the column "expected"), so the run is green with the failures counted and named (section 9).
The counts are the same on the development build, build 98 and build 113 (949 satisfied in all: 370 in `er-tests.l4`, 54 in `er-cases-seat.l4` and 525 in `tests-independent.l4`, which also has 15 failed by design).
The expected-failure table of `check.sh` equals the failures that occur, by count; the 15 are named, with the assertion lines, in section 9.
The diagnostics were read, not the exit codes: `check.sh` counts error diagnostics and assertion lines, and it does not see a different `#TRACE` outcome (this encoding has no `#TRACE`).
Equal counts do not prove that the same assertions passed on each side; they do show that no module is rejected by build 98 or by build 113.
**Time on build 98.**
On build 98, `er-tests.l4` took 6 seconds and `tests-independent.l4` took 15 seconds on this machine (measured by timing the run on 2026-12-05 just before the record run, on a shared machine with a load average of about 3), against `check.sh`'s limit of 300 seconds per module on the main build.
Earlier, with 268 and then 301 assertions, `er-tests.l4` took 33 and 54 seconds. A module that grows several times this size would need splitting.
**Other checks:**
- `python3 -I srcrefs.py check --strict` over the deposited source and every module: 0 problems (every `-- src:` line is a verbatim line of the deposited file, every `@ref` is covered by the quotation above it; 82 quote lines, 51 runs, 61 locators).
- `register-validate.mjs fork-register registers/fork-register.json` with `L4_GO_SCHEMA_DIR` set to the schema directory of the private pipeline repository: ok, 17 rules checked, 2 skipped (`cross-refs-resolve` and `peer-subjects-agree`, which need files this subject does not have).
- Every quotation in the register was compared with the deposited section text by a script before the file was written: all found.
- Mutation checks, run on copies in the scratch directory and not kept (2026-12-05, with the installed development `l4` of the record run, on copies of the final modules; the copies were not kept): each count is the number of assertions that fail, each counted once; the 15 expected failures of `tests-independent.l4` fail with no mutation at all, so its figures include them. (1) The spouse's quarter next to the first order changed to a fifth: 34 of `er-tests.l4`, 5 of `er-cases-seat.l4`, 57 of `tests-independent.l4` fail. (2) The second order made to read the decedent's children instead of his parents (the first-order rule run on the second order): 56, 8 and 85 fail. (3) A living child who has children treated as dead, so that his children take (§ 1924(2) ignored): 7, 1 and 65 fail; on the code of the first draft no assertion of the encoder's failed on this, and A17 was added after the first independent review found the gap. (4) The third order labelled as order 2 in the share's basis: 0 of `er-tests.l4`, 1 of `er-cases-seat.l4` (the whole `Share` record of the third order), 0 more of `tests-independent.l4`; on the first draft nothing failed on this. (5) The per-stem third-order branch of the first fix round spliced into the current module (the survivor's own kinship share kept apart under § 1931(1) sentence 2 and (2)): 12 of `er-tests.l4` (E11 to E15 and E21) and 3 of `er-cases-seat.l4` fail, and nothing of `tests-independent.l4` beyond its 15; the sums of the shares stay 1, so only the spouse's share and the counts move. (6) Sentence 2 dropped: in the third-order branch of `the shares with a surviving spouse`, ``((1 DIVIDED BY 2) PLUS (`the sum of the shares` `the descendants' shares`))`` replaced by ``((1 DIVIDED BY 2) PLUS 0)``, so the descendants' parts go to nobody and the shares sum to less than 1: 17, 2 and 32 fail. (7) Sentence 2 not applied: the result of that branch replaced by ``append (LIST (`the spouse's share of` `the survivor` (1 DIVIDED BY 2))) `the other half` ``, so the spouse takes 1/2 and the descendants keep their parts: 21, 3 and 31 fail. (8) The third-order branch of the first draft, which is the code now in the row, spliced in from commit 750f5121c: 0 fail beyond the baseline. (9) The line of `the Voraus of the survivor` that answers sole heir where the survivor takes the whole estate removed, which is the answer before the change of 2026-12-05: 1 of `er-tests.l4` (the Voraus of E22), 1 of `er-cases-seat.l4` (the Voraus of K only nephew) and nothing of `tests-independent.l4` beyond its 15. The harness can fail, and the tests added after the independent reviews (a living child with a child; the basis label of each order; the spouse who is a cousin) each turn at least one assertion red under mutations 3 to 5.
- A scan of every line added since the base of the branch, committed or not, with `git diff c70407275af17f838626c7147b4dd49d82693b45` (the working tree against the base) and the untracked files, for the words and kinds of statement that the brief says must not be committed: none found in the more than 7,000 lines scanned. The brief points to a do-not-name scan in `docs/`; no definition of one is in `docs/` or anywhere else at `origin/main` of this worktree (grepped for `do-not-name` on 2026-11-30), so the scan is a grep for those words and kinds of statement. The helper script I first used (kept in scratch, not committed) read only the uncommitted lines, so after a commit it scanned nothing and still printed its closing line; it now diffs against the base and prints how many lines it scanned.

**Not run:** a read of the encoding by a domain expert; any check against a German commentary or a court decision; an independent pass over the third round of fixes or the change to the Voraus after it; deployment of the seat to Legalese Cloud (section 12); the `#TRACE` comparison (none is needed here).

## 8. What the tests found

Every expected value was written down in the comment above its group before the run, and nothing was edited afterwards.
The first full run of `er-tests.l4` (268 assertions at that point) and of `er-cases-seat.l4` (39) satisfied every assertion, on the development build and on build 98; the 33 assertions added later (E10, B10 to B12, A15, A16) also satisfied on their first run.
A first run with nothing failing is weak evidence on its own, so two mutations were made on copies (section 7) and both made assertions fail.
What the work did find, before the tests ran:
- **The tree needs a status for a person who falls away, not a flag.** The text says only "nicht mehr lebend"; what renunciation does to a person's descendants is in sections outside the deposit. The first design had a Boolean `excluded`. It was replaced by four standings, two of which say what happens to the line (fork F3).
- **A surviving registered partner is not in the text deposited.** The slice file names the partner in §§ 1931 and 1933; the deposited sections say only "Ehegatte", and "Lebenspartner" appears only in § 1936. The first design treated the partner as a spouse. It now answers NOTHING, with the spouse reading as a twin (fork F1).
- **§ 1931(1) sentence 2 and § 1931(2) are one sum.** Worked by hand for C9 (no grandparent living, only descendants of grandparents): every part of the other half is a descendant's part, so the spouse takes the whole, which is § 1931(2). The encoding therefore has no separate case for "no grandparent living" in the third order. This holds also where the spouse is himself one of the descendants (E13 to E15: one share of 1 as the spouse); the code of the first fix round, which kept his own part apart, broke it and was replaced (fork F19).
- **§ 1931(4) counts stems.** The sentence ends "§ 1924 Abs. 3 gilt auch in diesem Falle". The tests run one, two and three stems (A5, A4, A7) and one dead child with two living children (A6).
- **On build 98, a lambda or `GIVEN` name that equals a top-level name is an error** (`There are multiple definitions for the identifier c`), found in a probe before any module was written. Every lambda variable in the modules has a name no fixture uses.
- **Layout and binding.** `f r's foo` reads as `(f r)'s foo`, so every genitive after an argument is bracketed; a `GIVEN` of two list-typed inputs on one line separated by a comma does not parse (the comma continues the list type), so those are one per line; a function application continued on a new line must be indented past the start of the expression.
The scenarios of the next section were each computed by the encoding and checked against the hand calculation; none of the hand calculations was wrong.
One mistake of the encoder's was in a probe file, not in a test: a sum of six fractions written out by hand came to 13/12, and `#ASSERT … EQUALS 1` failed, as it should (probe, not kept).
What the independent test author and the independent reviewer found, and the encoder had not (section 9):
- **The State question over-refused for a registered partner**: § 1936 names the Lebenspartner, so its own words answer whether the State inherits; the encoding answered NOTHING for every question when a partner survived. Fixed (fork F1).
- **The spouse who is himself a cousin**: the first draft folded his own part into his share as the spouse; the first fix round kept it apart per stem; the delta review showed that the second was wrong under § 1931(2) and that its premise (match the second order) fails, because § 1931(1) sentence 2, which sends the descendants' parts to the spouse, speaks of grandparents only; the first reading is taken again (fork F19; section 9).
- **No test shut out the children of a living child** (review finding 3): turning the first order so that a living child with children counted as dead left every assertion green. A17 and the author's A03 now do.
- **The basis and line of a share were hardly asserted** (review nit): labelling the third order as "order 2" survived every assertion. Whole `Share` records are now asserted for the first to fifth orders, the spouse and the State in `er-cases-seat.l4`, and the same mislabel turns them red.
- **Three readings that had no fork**: whether "diese Gegenstände" includes the wedding gifts (F17), whether each parent and grandparent heads a stem (F18), and the separate share of a spouse who is a cousin (F19).
- **A wrong sentence**: F13 and a coverage row said the slice file puts adoption outside; it does not mention adoption, and § 1925(4) is in the range, so the row is `deferred`.


## 9. Independent testing

**The independent test author.**
A separate author wrote `tests-independent.l4` on 2026-11-30 (commit 6167acf55): 540 assertions. Its own header says it was written from the German text of the deposited sections, with every expected value fixed by hand before the encoding was opened, and that only the names of the functions, records and constructors were read.
By its commit message, 235 scenarios: the first 155 hand-worked, with expected values frozen and hashed before the encoding was opened, and the last 80 random families checked against a short reference program that applies the same reading.
The frozen file and its hash are not in the repository, so that order of events cannot be checked from here; I take it from the commit message and the file's header.
The section headed "Post-freeze assertions" (from line 1096) and the 80 random families in it were written after the encoding was opened, by the file's own heading, so they are weaker evidence of independence than the first 155 scenarios; none of them fails.
By its header the file tags each scenario `B` (decided by the text of §§ 1924 to 1936), `R` (rests on a rule outside that text, recalled, not in the bundle) or `RS` (the text can be read another way).
**Result.**
At 6167acf55 the file gave 523 satisfied and 17 failed, 0 refused.
After the three rounds of fixes it gives 525 satisfied and 15 failed, 0 refused, the same on the development build, build 98 and build 113; all failures are in the frozen part (lines 777 to 1081).
The file was not edited; its failing lines are the 15 declared in `check.sh` (`expected_failed`) and in `encoding.json` (`expected_red`), by fork:

| failures | the author's assertions (line) | what it was | what was done |
| --- | --- | --- | --- |
| 6 | Z01 to Z06 (777, 785, 793, 801, 809, 817) | the quarter that § 1371(1) adds for a spouse in the community of accrued gains, expected from recall; § 1371 is not deposited | declared expected, fork F5; the author tagged the section `[R]` |
| 5 | L01 (1067, 1069), L02 (1074, 1076), L03 (1081) | the registered partner's shares, expected from the statute on registered partnerships, which is not deposited | declared expected, fork F1; the encoding answers NOTHING for a share of a partner |
| 1 | H01 (1001) | a spouse who is a cousin through both grandparents of a pair: the author counts the kinship part as one separate share of 1/4 beside the spouse's 1/2 | declared expected, fork F19. The encoding gives the shares and the total the author expects (Sp 3/4, OpaM 1/8, OmaM 1/8) and counts the separate parts differently: one share of 3/4 as the spouse, because § 1931(1) sentence 2 gives "der Ehegatte" what § 1926 would give to descendants, his own part included. The first fix round had split his part per stem (1/2, 1/8, 1/8); the delta review below showed that wrong, and the first reading is taken again. Neither the author's count nor the per-stem count is the encoding's |
| 3 | I01 (1015, 1016), I02 (1021) | § 1935: a relative who died before the death counted as one who "fällt weg" | declared expected, fork F8; the fork now makes the best case for the author's reading |
| 2 | T05 (974), L03 (1083) | whether the State inherits when a registered partner survives | **the encoding was wrong and is fixed**: § 1936's own words answer it (fork F1); both assertions now pass |

**Unwritable by the author, and which of them are gaps.**
- B12, C17 (an order called when no relative of any order is named): deliberate; the encoding answers NOTHING for the order and the State inherits, so there is nothing to call.
- G13, G15 (order called when the spouse alone takes): deliberate design, not a gap in the shares; `the first order with an heir` names the order of relatives under § 1930 and ignores the spouse, and the spouse's effect is in the shares. A caller who wants "the spouse takes all" reads the shares.
- X09, X10 (the excluded spouse's maintenance, § 1933 sentence 3): deliberate scope, with its coverage row (out-of-scope, reason in section 4).
- N01 (adoption, § 1925(4)): a gap; the coverage row is `deferred`.

**The independent review.**
A reviewer who had written neither the encoding nor the tests read the row at 750f5121c, read-only.
It confirmed the check counts, the 13 text hashes, the exactness of the fractions and several hand calculations, and gave eight findings and some smaller points, each answered below (finding 6 by an argument and not by a change of answer):

| finding | what was done |
| --- | --- |
| 1. F13 and the coverage row said the slice file puts adoption outside; it does not mention adoption | rationale corrected; § 1925(4) is `deferred`; the counts changed (section 4) |
| 2. § 1932(1) sentence 2: "diese Gegenstände" and the wedding gifts | fork F17; the constructor keeps its name (the independent file uses it), and the seat's description says what it covers |
| 3. no test shut out the children of a living child | A17 added; the independent A03 does it too |
| 4. § 1927 "Stämme": no fork for the full sibling's two shares | fork F18 |
| 5. F3's case clause cited a "case the deposit mentions" that it does not | clause replaced by the argument from § 1924(3) alone |
| 6. F11 conceded that any answer is the encoder's, against the rule that silence is NOTHING | F11 now argues that the text answers, by § 1925(3) sentence 1's reference to the first-order rules, § 1930 and § 1926(4); the other reading stays in the fork with its case. The reviewer offered NOTHING with a twin as the other choice; I kept the answer because the first-order rules do say that a stem with nobody in it is not counted |
| 7. test expectations taken from § 1371's name, and one that restates the code | comments say so beside the assertions |
| 8. the argument against a tree overstated | section 10 restated: what the published format has no place for is the fraction per heir; a tree could ask more questions |
| nits | H3's fork number corrected (F10); Ann4 is five levels down; the answer-table row cites § 1933 and not § 1935 for a spouse who fell away; the reasons of the coverage rows for § 1932(2) and § 1933 sentence 3 lengthened; whole `Share` records asserted for each order; the second mutation is described exactly (section 7); the five missing document numbers are recorded as an unverified lead in section 2 |

**What was not changed, and why.**
The independent author's reading of § 1935 (I01, I02) and of the quarter under § 1371 (Z01 to Z06) is not taken: the first is a close call recorded in F8, the second rests on a text that is not deposited.
The registered partner's shares stay NOTHING for the same reason.

**The independent delta review of the first round (6167acf55 to ab0fa9800).**
A reviewer read the changes of the first fix round and ran `check.sh` on another machine: both runs exit 0, with the 15 failing lines of the table above and each declared reason matching.
It confirmed the State question (§ 1936) over 20 patterns and that the nine findings of the first review were done, and it gave one error and some smaller points, all answered:

| finding | what was done |
| --- | --- |
| 1. wrong, introduced by the first round: the per-stem code also kept the spouse's own kinship shares under § 1931(2), where the text gives the spouse "die ganze Erbschaft" (a cousin with no grandparent living got 1/2 as the spouse and two parts of 1/4 as a relative; a spouse who is a relative of the fourth order got one share of 1) | the folded code is back; tests E13 to E18 work § 1931(2) out by hand (E13 the spouse a cousin and nobody else; E14 the same with an aunt or uncle of the decedent beside him; E15 the spouse a double cousin; E16 and E17 the spouse a relative of the fourth order, alone and beside a great-grandparent; E18 an unrelated relative of the fifth order), as do the seat cases K cousin alone (and K cousin beside a grandparent for sentence 2); the comment that said so was false for the per-stem code and is true again |
| 2. the first round's premise, that the third order should match the second, fails: § 1931(1) sentence 2 has no counterpart for the second order, § 1934 needs a spouse among the "erbberechtigten Verwandten", and beside a spouse a descendant of grandparents inherits as a relative under neither sentence 2 nor § 1931(2); E12 gave the stranger's part to the spouse and the survivor's identical part not | fork F19 retaken, with the best case for the per-stem reading and for the author's one share (the per-stem code, put back as a mutation, turns 12 assertions of E11 to E15 and E21 red and 3 seat cases; section 7); H01 stays a declared failure with the reason changed in `check.sh`, `encoding.json` and the register |
| 3. the State question answers right; JUST FALSE for a bare partner presumes a right that the undeposited statute gives; one fact of the kind § 1933 asks about already gives NOTHING | said in forks F1 and F9 |
| 4. one expected value changed in the first round | see below |
| 5. the helper that scanned for the words not to commit read only uncommitted lines | section 7 says so and what was run |
| nits | the `expected_failed` description in section 13; `H9 to H17` is `H9 to H16`; "fall weg" in English; the citation of E9 in the answer table |

**The one expected value that was changed after a run.**
`er-cases-seat.l4` had `does the State inherit` for the family of nobody and a surviving registered partner expecting NOTHING, and the first round changed it to JUST FALSE.
The change was made after a run, not before it.
The order, as my session transcript of 2026-11-30 shows it: I wrote the new State function, whose comment sets out from § 1936 that a present partner keeps the State out; I then ran the two test modules and saw this assertion fail, because it still expected NOTHING; only after that did I write the tests H9 to H16 and change the value to JUST FALSE.
The new value was not read off the output: it is what the comment written before that run gives, and what the independent T05, written from the text, expects.
H9 to H16 were written after that run and before their own first run, which satisfied them.
A single commit cannot show this order, so it is stated here.
By the delta reviewer's count, the 36 values the first round added come from the text, except H11 (fork F9) and the spouse's parts and counts of E11 and E12 (forks F18 and F19), which depend on a reading.
The expected values of E11 and E12 were changed again in the second round, with the code, for the retaken reading; the hand calculations of E11 to E21 were written into their comments before the new block was first run, and that run satisfied every assertion.

**The independent review of the second round (ab0fa9800 to 0b4b6d704).**
A reviewer read the second round, read-only, worked shapes out by hand from the text before probing them, ran 71 assertions of its own and four mutants on copies, found no definite share the text does not give and no answer that fails to sum to 1, re-derived every expected value changed or added in that round, and called the row safe to deposit as part of a draft.
By its own list it did not run the whole of `check.sh`, build 113, `srcrefs.py` or the register validator.
Its minor points, answered in the third round:

| point | what was done |
| --- | --- |
| the witness range of coverage row 1934 counted cases of other orders as third-order cases | corrected |
| the comment on E20 said "§ 1925 has no sentence 2", which is false (§ 1925(3) has a second sentence) | the point meant is that § 1931(1) sentence 2 has no counterpart for the second order; corrected in the comment, in fork F19 and here |
| the figures of mutation (6), "sentence 2 not applied", could not be reproduced from its description: the reviewer's mutant gave 21, 3 and 31 | the two are different mutants and both are now run and stated with their code (section 7, mutations 6 and 7); the second reproduces the reviewer's figures |
| a grandparent dead without descendants beside a spouse: the code gives the part to the other of the pair, and no fork recorded it | fork F20; the reading the code has is taken, on the words of § 1926(3) sentence 2; witnesses C10 and the independent G10 |
| a spouse who is the only relative of the second order: another reading gives him the whole estate in one share | fork F21, with the Voraus consequence, which was the more doubtful part and was changed afterwards (below); E22 asserts the shape |
| a partner who states one fact of the kind § 1933 asks about | H17 to H20 assert the four single facts; the contrary point is in fork F1 |
| section 12 used a half-sibling as the spouse in an example, and whether such a marriage can exist is not in the deposit | that bullet is gone, replaced by the assertions of E22 (a niece or nephew); the comment at E9 now says that E9 and E10, which use the half-sibling shape, exercise the computation only |

**The expected values of the third round.**
H17 to H20 and the share figures of E22 are not blind: on 2026-12-05, before the third round, their expected values were written down in a scratch probe before it ran, the probe showed them, and only then were the assertions added to the row.
The Voraus value of E22 was written after reading the function that gives it.
No expected value of an existing assertion was changed.
All ten new assertions were satisfied on their first run in the row.
Nobody independent has read the third round.

**The change to the Voraus after the third round.**
On 2026-12-05 Claude decided, taken and not ruled, that a spouse who takes the whole estate has no Voraus, also where the spouse is the only relative of the second order, because § 1932(1) sentence 1 gives the Voraus to a spouse inheriting "neben" relatives and nobody stands beside himself or herself (fork F21; the earlier answer is kept there as the other reading).
One expected value changed: the Voraus of E22, from the household things and the wedding gifts to none, the survivor being the sole heir.
The new value was written from that decision and not from the output: I put it, two assertions of the seat case K only nephew and a control on E20 into the row and ran both modules against the unchanged code, where the two assertions for no Voraus failed and the other two held; only then did I add the one line to `the Voraus of the survivor`.
The shares did not change.
Nobody independent has read this change.

## 10. WHAT L4 SHOWS HERE THAT A TREE CANNOT

The brief compares with decision trees of Boolean criteria whose nodes come out true, false or undefined (the format RUML 1.0.0 of Rulemapping).
I did not read that format's specification and I did not run any tool that reads it, so what follows says only what these scenarios need and what a node of that kind, as the brief describes it, gives: one of three values.
The published format, as the brief describes it, does not give a place for a number per person, for a list of heirs whose length depends on the family, or for one rule that is applied to each descendant to a depth the family decides.
Each scenario below is computed by the encoding and asserted in `er-tests.l4` or `er-cases-seat.l4`, with the expected value worked out by hand before the run; "depth" says how deep the tests go, which is not the same as how deep the rule goes.

### Scenario 1: three generations, a predeceased child, grandchildren (A1)

Facts: the decedent had three children, Ann, Ben and Cy; no spouse.
Ben died before the decedent and left Bea (living) and Bo (dead).
Bo left Bia and Bix (living) and Bud (dead, no children).

| person | path from the decedent | the computation | share |
| --- | --- | --- | --- |
| Ann | child | 1 divided among three child stems (§ 1924(4)) | 1/3 |
| Cy | child | the same | 1/3 |
| Bea | Ben's child | Ben's 1/3 divided between Bea and Bo's stem (§ 1924(3)) | 1/6 |
| Bia | Bo's child | Bo's 1/6 divided between Bia and Bix; Bud has nobody and is not counted | 1/12 |
| Bix | Bo's child | the same | 1/12 |

The shares add up to exactly 1: 4/12 + 4/12 + 2/12 + 1/12 + 1/12 = 12/12 (A1).
What the scenario needs is a fraction per heir that depends on the shape of the whole tree: from the same two facts (a child died before the decedent; there are grandchildren) Bea takes 1/6 and Bia 1/12; the published format, as the brief describes it, gives a node a true, false or undefined value and so gives no place for that fraction.
The depth is three generations below the decedent in this scenario; A13 goes five levels (a chain of four substitutions: the great-great-great-grandchild Ann4, five levels below the decedent, takes 1/2) and A15 goes four generations with sixteen people and nine heirs (sum 1 over 72).
The rule is one recursion with no bound, but no test goes deeper than the five levels of A13.

### Scenario 2: the same family, with and without a spouse (A1, A2)

With a surviving spouse Sam in the community of accrued gains the same family gives: Sam 1/4 (§ 1931(1)); Ann 1/4, Cy 1/4, Bea 1/8, Bia 1/16, Bix 1/16 (A2).
Bia's share moves from 1/12 to 1/16 on one Boolean fact about somebody else (a spouse survives), and the shares still add up to 1: 4/16 + 4/16 + 4/16 + 2/16 + 1/16 + 1/16.
Under § 1371 (not encoded; fork F5) the spouse's share may change again, so these are the shares of §§ 1924 to 1936 alone.

### Scenario 3: the spouse's share depends on how many stems there are (§ 1931(4); A4 to A7)

Regime: separation of property; a spouse survives; the same two Boolean facts in every row.

| the decedent's children | stems through whom someone takes | the spouse takes | test |
| --- | --- | --- | --- |
| Ann | 1 | 1/2 | A5 |
| Ann, and Ben dead with Bea and Bo living | 2 | 1/3 | A4 |
| Ben dead with Bea and Bo living, no other child | 1 | 1/2, and Bea and Bo 1/4 each | A6 |
| Ann, Cy and Dee | 3 | 1/4 | A7 |

A tree could ask more questions ("one or two child stems?") and so separate these four rows; what it has no place for, as the brief describes the format, is the share itself, 1/2, 1/3 or 1/4 and the fractions of the stems that follow from it.

### Scenario 4: one person in two stems (§ 1927; A14, B3)

Fay and Mia, the parents, are dead; Sid and Sue are children of both, Hal of Mia only.
Fay's half goes to Sid and Sue (1/4 each); Mia's half to Sid, Sue and Hal (1/6 each).
Sid holds two separate shares and takes 1/4 + 1/6 = 5/12; Hal takes 1/6; the three add up with Sue's 5/12 to 12/12 (B3).
A tree could ask "a child of both parents?" and so tell Sid from Hal; what it has no place for is the fraction per person (Sid 5/12, Hal 1/6) and a count of separate shares that depends on how many stems the person stands in.

### Scenario 5: a spouse next to grandparents and descendants of grandparents (§ 1931(1) sentence 2; C8)

Gus is dead and survived by Uma and Una; Gwen, Gil and Gina are living; Sam survives.
The other half is divided as § 1926 divides it: Gus's stem would take 1/8 (Uma and Una 1/16 each), and Gwen, Gil and Gina 1/8 each.
What falls to the descendants goes to Sam, so Sam takes 1/2 + 1/8 = 5/8 and Gwen, Gil and Gina 1/8 each: 5/8 + 3/8 = 1.
The other reading of the sentence (fork F2) gives Sam 3/4 and the grandparents 1/12 each (hand calculation, not run).

## 11. Open questions for a German-law expert

Each is a place where the text did not settle the matter and the encoder took a reading; the fork number says where the readings are set out.

1. Is the registered partner within §§ 1931 to 1934, and what is the partner's share (fork F1)? The encoding answers NOTHING until the text is deposited.
2. What does § 1371 do to the shares, for a spouse in the community of accrued gains (fork F5)?
3. In § 1931(1) sentence 2, is "den Anteil, der nach § 1926 den Abkömmlingen zufallen würde" the descendants' part of the other half, or their share of the whole estate (fork F2)?
4. What does falling away (renunciation, disqualification, renunciation by contract) do to a person's descendants, and does it differ by cause (fork F3)?
5. In § 1931(4), is a dead child whose descendants take one of the "one or two children" (fork F4)?
6. Does a relative who cannot take count as present for § 1930 and § 1931 (fork F6), and for § 1936 (fork F9)?
7. Is the degree of § 1928(3) counted in births, and are the two ways of counting the same here (fork F7)?
8. Does § 1935 reach a relative who died before the death (fork F8)?
9. Where is a domicile that is known but outside every Land, for § 1936 (fork F10)?
10. Where both parents are dead and only one has descendants, do those descendants take the whole of the second order (fork F11)?
11. How should § 1925(4) and § 1756 be applied (fork F13), and what is a "Großelternpaar" (fork F16)?
12. Does § 1933 take away a spouse's share as a relative under § 1934 (fork F14)?
13. Does "diese Gegenstände" in § 1932(1) sentence 2 include the wedding gifts (fork F17)?
14. Does each parent and each grandparent head a stem, so that a full brother holds two separate shares (fork F18)?
15. Beside grandparents, is what falls to a spouse who is a descendant of grandparents part of his share as the spouse, one share per stem as a relative, or one separate share as a relative (fork F19)?
16. Beside a spouse, does the part of a grandparent who died without descendants go to the other grandparent of the pair (§ 1926(3) sentence 2) or to the spouse (fork F20)?
17. Where the spouse is the only relative of the second order, does § 1931(2) give him the whole estate as the spouse, and is there then any Voraus (fork F21)?

## 12. What was not done, and what was not checked

- One independent test pass, one independent review and independent delta reviews of the first and second rounds of fixes have been through the row (section 9); nobody independent has read the third round of fixes or the change to the Voraus after it; no domain expert has read the encoding.
- **Deployment.** The seat's inputs are records, and the family is a recursive record: a person whose children are persons. `l4 check` and `l4 run` accept it. Whether `jl4-service` or Legalese Cloud can build a form or an API schema from a recursive input was not tried, and is not claimed. A deployment that cannot would need the family flattened into a list of persons with the name of each one's parent.
- **Loud failures, which teach.** A syntax or type error stops a module. A registered partner makes the questions that need a share for the partner answer NOTHING; the question on the State does not.
- **Silent failures, which return a number with exit 0.** The encoding does not check any of these: a name used for two different people merges them, and a person spelt two ways becomes two (fork F15); a `parents` list with more than two persons, or a pair of grandparents with more than two; the decedent himself listed in a list; a `Remote ancestor` with fewer than 3 generations above the decedent, which no rule reads; children listed under the wrong parent; a standing that does not fit the facts (a person given as `Living` who died). The shares of such a family still add up to 1. The count of separate shares and the increase of a share are only as good as the names.
- **Shares before § 1371.** For a surviving spouse in the community of accrued gains (taken to be the regime of a couple who made no other agreement; the encoder's understanding, not in the deposit), the shares may not be final, and a caller who reads only the share question gets numbers that § 1371 can change. The seat has a separate question that says so. This is the most consequential silent limit of the row.
- The Voraus is a kind, not an amount; the things themselves, and § 1932(2), are not encoded.
- The effect of a share that counts as separate under § 1935 (legacies, charges, equalisation) is not encoded.
- No German commentary, case law or other source was read beyond the 13 deposited sections; the forks are the encoder's readings of the text alone.
- The texts are the site's reading versions on 2026-11-30 and may change with the next amending law; nothing says which text applies to a death before today's text.

## 13. Files

| file | what it is |
| --- | --- |
| `er-nouns.l4, er-law-lines.l4, er-law-remote.l4, er-law-spouse.l4, er-law-estate.l4, er-fixtures.l4, er-seat.l4, er-tests.l4, er-cases-seat.l4` | the nine modules of section 3 (`tests-independent.l4` is the tenth, listed below) |
| `tests-independent.l4` | the independent author's 540 assertions (section 9), not edited by the encoder; 15 fail by design |
| `check.sh, fetch-main-l4.sh, srcrefs.py` | copied from the limitation row of this subject (themselves from the `encoding-a-subject` skill's assets); `check.sh` has its `expected_failed` table set to 15 for `tests-independent.l4` and 0 for every other module, with the failing lines named in a comment (section 9); `srcrefs.py` checks the quotation lines |
| `encoding.json` | status `draft`, the `not_reviewed` note, the checks and the counts |
| `registers/fork-register.json` | the fork register of section 5 |
| `SOURCE-LICENSE.md` | the terms of the sources this row deposits |
| `../../registers/source-bundle/` | the sections of the subject; this row adds `bgb-1924` to `bgb-1936`, each with its `.meta.json` |

