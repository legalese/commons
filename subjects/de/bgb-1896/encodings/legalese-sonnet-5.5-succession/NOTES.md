# NOTES: BGB statutory succession (§§ 1924 to 1936), encoding `legalese-sonnet-5.5-succession`

**Status, read on 2026-11-30: draft.**
One Sonnet 5.5 agent worked alone from a brief, on 2026-11-30.
No domain expert has read this encoding against the text.
No independent test author and no adversarial reviewer has been through it yet (section 9): the expected values in `er-tests.l4` and `er-cases-seat.l4` are the encoder's own, worked out by hand from the German text before each run.
Every reading marked "taken by Claude 2026-11-30" below is the encoder's, and none is a legal ruling.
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
| `er-tests.l4` | tests of the law layer, with the hand calculation in the comment above each group | 301 |
| `er-cases-seat.l4` | cases asked through the seat | 39 |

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
A person who stands in two lines (a full sibling under both parents, a grandchild of two children) holds one `Share` for each (§ 1927), and the spouse who is also a relative holds one more (§ 1934); `the total of the shares of` adds them by name.
**Dates:** none are counted.

## 4. Coverage table

Every provision in scope has a row, with its disposition: **encoded**, **inert** (named, and its content is not needed), **out-of-scope** (with its reason) or **deferred** (in scope and not built, with the reason).
"Law" is the module and function; "tests" is the label of the group of assertions in `er-tests.l4` (`K` and the like are in `er-cases-seat.l4`); "seat" says which question asks it.

| § | heading | disposition | law, and what it says | tests | seat |
| --- | --- | --- | --- | --- | --- |
| 1924(1) | Gesetzliche Erben erster Ordnung: the descendants | encoded | lines: `the shares of the first order` | A1 to A16 | share, who inherits |
| 1924(2) | a living descendant excludes the descendants through him | encoded | lines: `someone takes through` (a living person is a head; his own children are not reached) | A1, A9, A10 | through every share |
| 1924(3) | a dead descendant's descendants step in, by stems, to any depth | encoded | lines: `the shares of the descendants of`, `the shares through`; a person who fell away is the person's to state (fork F3) | A1, A10 to A13, A15 | through every share |
| 1924(4) | the children take equal parts | encoded | lines: the division by `count` of the children through whom someone takes; a child through whom nobody takes is not counted | A1, A9, A15 | through every share |
| 1925(1) | zweite Ordnung: the parents and their descendants | encoded | lines: `the shares of the second order` | B1 to B12 | through every share |
| 1925(2) | both parents living: they take alone, equal parts | encoded | lines: `the shares among stems` | B1, B7 | through every share |
| 1925(3) | one parent dead: his descendants step in; none: the other takes alone | encoded | lines: `the shares among stems` (fork F11 for both parents dead and one line empty) | B2, B4, B5, B8, B12 | through every share |
| 1925(4) | the adoption cases of § 1756 | out-of-scope | needs § 1756, which is not deposited; the person leaves such a relative out of the lists or gives him the standing `Fell away with his line` (fork F13) | none | not asked |
| 1926(1) | dritte Ordnung: the grandparents and their descendants | encoded | lines: `the shares of the third order` | C1 to C10 | through every share |
| 1926(2) | all grandparents living: they take alone, equal parts | encoded | lines: the pairs and the stems of each pair | C1, C7 | through every share |
| 1926(3) | one of a pair dead: his descendants step in; none: the other of the pair, or his descendants | encoded | lines: `the shares among stems` over a pair | C2, C3, C8, C10 | through every share |
| 1926(4) | a pair gone without descendants: the other grandparents or their descendants take alone | encoded | lines: a pair through which nobody takes drops out | C4, C5, C6 | through every share |
| 1926(5) | descendants who step in take by the first-order rules | encoded | the same recursion | C2, C5 | through every share |
| 1927 | one person in several stems: a share from each, each a separate share | encoded | lines: one `Share` per stem; `the separate shares of`, `the total of the shares of` (fork F15) | A14, B3, E9 | separate shares |
| 1928(1) | vierte Ordnung: the great-grandparents and their descendants | encoded | remote: `Remote ancestor` with 3 generations above the decedent | D1 to D6 | through every share |
| 1928(2) | living great-grandparents take alone, equal parts, whatever their line | encoded | remote: `the shares of a remote order` | D1 | through every share |
| 1928(3) | none living: the nearest in degree among their descendants; equally near, equal parts | encoded | remote: `the relatives at a degree below`, `the shares of a remote order` (fork F7) | D2 to D6 | through every share |
| 1929(1) | fifth and further orders: remoter ancestors and their descendants | encoded | remote: the same record with more generations above | D7, D8, D9 | through every share |
| 1929(2) | § 1928(2) and (3) apply | encoded | remote: one rule for every order from the fourth | D7 to D9 | through every share |
| 1930 | a nearer order excludes a further one | encoded | remote: `the first order with an heir`, `some relative takes in order` (fork F6) | B6, B10, D8, D10, D11 | through every share |
| 1931(1) sentence 1 | the spouse takes a quarter beside the first order, a half beside the second order or grandparents | encoded | spouse: `the spouse's part next to the first order`, `the shares with a surviving spouse` | A2, A3, B7, B8, C7 | share, who inherits |
| 1931(1) sentence 2 | descendants of grandparents beside grandparents: the spouse also takes their part of the other half | encoded | spouse: `the shares with a surviving spouse`, third order (fork F2) | C8, C10 | share, who inherits |
| 1931(2) | no relatives of the first or second order and no grandparents: the spouse takes the whole estate | encoded | spouse: the third order with no grandparent living, and every further order | C9, E1, E2 | share, who inherits |
| 1931(3) | § 1371 stays untouched | out-of-scope | § 1371 is not deposited and was not read; the encoding gives the shares of §§ 1924 to 1936 and says through `section 1371 may change the shares` whether § 1371 can change them (fork F5) | I, J | can § 1371 change the shares |
| 1931(4) | separation of property and one or two children: spouse and each child equal parts; § 1924(3) applies | encoded | spouse: `the number of children through whom someone takes`, `the spouse's part next to the first order` (fork F4) | A3 to A8, A16 | share, who inherits |
| 1931 (partner) | the surviving registered partner | deferred | the deposited text of §§ 1931 and 1933 names only the "Ehegatte"; the partner's share is in a text not deposited; every question answers NOTHING, and a twin function reads the partner as a spouse (fork F1); done when the text that gives the partner his rights is deposited and the twin becomes the main answer | I1 | every question answers NOTHING |
| 1932(1) | the Voraus: the household things and the wedding gifts beside the second order or grandparents; the household things as needed beside the first order | encoded | spouse: `the Voraus of the survivor`; the kind of Voraus only, not the things | F, E10 | Voraus |
| 1932(2) | the rules on legacies apply to the Voraus | out-of-scope | testamentary law, outside the slice | none | not asked |
| 1933 sentences 1 and 2 | the spouse's right and the Voraus are excluded: divorce conditions met and the decedent applied or agreed; or the decedent could apply to annul the marriage and had | encoded | spouse: `section 1933 excludes the survivor` | E3 to E8, E10 | through every share |
| 1933 sentence 3 | the excluded spouse is entitled to maintenance under §§ 1569 to 1586b | out-of-scope | maintenance law, outside the slice and not deposited | none | not asked |
| 1934 | a spouse who is also a relative takes as a relative too; the relative's share is a separate share | encoded | lines and estate: one `Share` for each capacity (fork F14 for the spouse excluded by § 1933) | E9, E10 | separate shares |
| 1935 | an increase of a share through another heir's falling away counts as a separate share | encoded | estate: `the increase in the share of`, by running the rules twice (fork F8) | G1 to G8 | increase of my share |
| 1935 (effect) | the separate share for legacies, charges and equalisation | out-of-scope | testamentary law and the duty of equalisation (Ausgleichungspflicht) that § 1935 names, outside the slice; the encoding gives the increase and no more | none | not asked |
| 1936 sentence 1 | no relative, spouse or partner present: the Land of the last domicile, or of the habitual residence, inherits | encoded | estate: `the State that inherits`, `the State's share` (forks F9, F10) | H1 to H8 | does the State inherit |
| 1936 sentence 2 | otherwise the Federation | encoded | estate: `the State that inherits` | H3 to H5 | does the State inherit |
| lettered or repealed entries | none in the site's text between § 1924 and § 1936 | inert | the XML and the site's page of the whole Code have none; five document numbers are missing between § 1934 and § 1935, and the site does not say what they were; nothing is listed from memory | none | not asked |
| 1922, 1923 | Gesamtrechtsnachfolge; Erbfähigkeit (including a child conceived and not yet born) | out-of-scope | outside the range; whether a person was "alive at the death", an unborn child included, is the person's to state in the standing | none | not asked |
| 1937 and following | testamentary succession | out-of-scope | outside the range | none | not asked |
| forced shares, liabilities, Land and EU law | Pflichtteil, the estate's liabilities, the Land-law and EU-law layers | out-of-scope | the slice file puts them out | none | not asked |
| renunciation, disqualification, renunciation by contract | what makes a person fall away and what it does to his descendants | out-of-scope | sections outside the range (§ 2346 and the like) are not deposited; the person states the standing (fork F3) | A10, A11 | through every share |
| §§ 1363 and following, § 1371 | the matrimonial property regimes and the equalisation of accrued gains | out-of-scope | the regime is an input (`Property regime`); no rule of the regimes is encoded (fork F5) | I, J | can § 1371 change the shares |
| footnotes | the site's footnotes to §§ 1924 to 1936 | out-of-scope | none of the 13 sections has a footnote in the XML | none | not asked |
| transitional law | which text of §§ 1924 to 1936 governs a death before the present text | out-of-scope | the encoding applies the text of the site's reading version of 2026-11-30 to every death; rules on which text governs an earlier death, if there are any, are not in the deposit | none | all |

**Counts by disposition:** encoded 29, inert 1, out-of-scope 12, deferred 1 (43 rows).
The one deferred row is the surviving registered partner: the encoding answers NOTHING for it until the text that gives the partner his rights is deposited (fork F1).
Under-coverage inside the encoded rows: the Voraus is a kind and not a list of things; § 1935 gives the increase and not its legal effect; § 1925(4) is the person's to state (fork F13).

## 5. Fork register

The register is `registers/fork-register.json` (16 entries, validated against the `fork-register` schema, section 7); this section is generated from it, so the two cannot differ.
Every taken reading below is **taken by Claude 2026-11-30, no domain expert has reviewed it**.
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
Witness: er-tests.l4 I1 (NOTHING, and the twin gives Sam 1/4, Ann 3/4); er-cases-seat.l4 K partner (seven questions answer NOTHING).
Note: Hand calculation for the twin: a child and a registered partner read as a spouse: the partner a quarter, the child three quarters; the twin runs it.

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
Why: The sections that say what falling away does (§ 2346 and the sections on renunciation and disqualification) are outside the slice, and the slice file says to take the effect of a renunciation as an input. Both other readings stay available as the two standings, so the encoding does not choose between them. Case for alwaysStepIn: the person who falls away is, in the one case the deposit mentions, treated as not living at the death, and § 1924(3) lets descendants step in for exactly such a person.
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
Witness: er-tests.l4 I (the flag, and sums of 1 under each regime J); er-cases-seat.l4 (the § 1371 question).
Note: No figure is given for the other reading: the text of § 1371 is not deposited.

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

- **notIfPredeceased** (taken): A person who died before the death was never an heir, so he does not "wegfallen": only a person who fell away, whether before the death or after it, is put back in the "before" run. The increase of an heir is what he holds now less what he would hold with those persons back, if that is more than nothing and he would hold something even so.
- **alsoIfPredeceased** (arguable): A relative who died before the death also "fällt weg" "vor dem Erbfall", so a sibling's share is partly an increase whenever another sibling died earlier without descendants.

Taken: **notIfPredeceased**, taken by Claude 2026-11-30, no domain expert has reviewed it.
Why: Under the other reading almost every share in a family where someone died young would count as partly an increase, which makes the separate share of § 1935 swallow the ordinary case. Case for alsoIfPredeceased: the words "vor ... dem Erbfall wegfällt" are plain, and a person who died before the death has certainly fallen away. The encoding measures the increase per heir, on his total; a person who takes only by stepping into the place of one who fell away has no increase.
Divergence: observable; status: resolved.
Witness: er-tests.l4 G1 (1/6 each), G3 (died before: none), G5 to G7.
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
Why: Sentence 2 of § 1925(3) gives the whole to the surviving parent where the dead one has no descendants; the same idea has to hold when the survivor is also dead and has descendants. Case for emptyStemLapses: § 1925(3) speaks only of one parent living, and says nothing of a dead parent without descendants when the other is dead too, so any answer is the encoder's.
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
Why: The slice file puts adoption outside; the sentence cannot be applied without § 1756. Case for encodeSection1756: subsection (4) is in the slice, so a row that leaves it to the caller leaves a provision of the range unencoded; the coverage table says so.
Divergence: unassessed; status: resolved.
Witness: none.
Note: No test: nothing in the encoding applies the sentence.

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
| spouse, grandparents, no descendants of grandparents | 1/2 | the grandparents, the other half, by § 1926 | § 1931(1) | C7, C10 |
| spouse, grandparents and descendants of grandparents | 1/2 plus the descendants' parts of the other half (5/8 in C8) | the grandparents in person (1/8 each in C8) | § 1931(1) sentence 2 (fork F2) | C8 |
| spouse, no relative of the first or second order, no grandparent living | the whole estate | nobody | § 1931(2) | C9, E1, E2 |
| spouse excluded by § 1933, or fallen away | nothing as the spouse | as with no survivor | §§ 1933, 1935 | E3 to E8, G5 |
| no relative takes, no spouse takes | nothing | the State: the Land, or the Federation | § 1936 | H1 to H8 |

The Voraus (§ 1932(1)) is a kind, not an amount: the household things and the wedding gifts beside the second order or grandparents in person; the household things as needed beside the first order; none where the spouse takes the whole estate or is not an heir (tests F1 to F9, E10).

## 7. Checks run

All run on 2026-11-30 in the worktree, with `JL4_LIBRARY_PATH` unset.

**Run 1: the installed development build against the newest cached main build.** `L4=<development build> ./check.sh`, with neither `L4_MAIN` nor `L4_MAIN_BUILD` set.
With neither set, `fetch-main-l4.sh` looks up the newest main release on GitHub; this run was made with a dead proxy set for that lookup so that no request left the machine (the brief allows fetching only from the statute site), and the script fell back, as it says it will, to the newest build already cached, build 112.
The standard error below says so; the exit status of `check.sh` was 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.112 (main, e4f4bf3, 2026-11-18)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
er-cases-seat.l4                               0        39       0        0         0 |      0        39       0        0  same
er-fixtures.l4                                 0         0       0        0         0 |      0         0       0        0  same
er-law-estate.l4                               0         0       0        0         0 |      0         0       0        0  same
er-law-lines.l4                                0         0       0        0         0 |      0         0       0        0  same
er-law-remote.l4                               0         0       0        0         0 |      0         0       0        0  same
er-law-spouse.l4                               0         0       0        0         0 |      0         0       0        0  same
er-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
er-seat.l4                                     0         0       0        0         0 |      0         0       0        0  same
er-tests.l4                                    0       301       0        0         0 |      0       301       0        0  same
TOTAL (9 modules)                              0       340       0        0           |      0       340       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 1, verbatim:

```
fetch-main-l4: warning: could not look up the newest release (network failure?); using the newest build already cached, l4-ide-build-112. It may not be the newest main build.
```

**Run 2: the installed development build against build 98.** `L4=<development build> L4_MAIN_BUILD=98 ./check.sh` (no `L4_MAIN`; build 98 was already in the cache, so nothing was fetched); exit status 0. Output verbatim:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.6.98 (main, 7689b0d, 2026-10-19)
module                                    errors satisfied  failed  refused  expected | errors satisfied  failed  refused  main
er-cases-seat.l4                               0        39       0        0         0 |      0        39       0        0  same
er-fixtures.l4                                 0         0       0        0         0 |      0         0       0        0  same
er-law-estate.l4                               0         0       0        0         0 |      0         0       0        0  same
er-law-lines.l4                                0         0       0        0         0 |      0         0       0        0  same
er-law-remote.l4                               0         0       0        0         0 |      0         0       0        0  same
er-law-spouse.l4                               0         0       0        0         0 |      0         0       0        0  same
er-nouns.l4                                    0         0       0        0         0 |      0         0       0        0  same
er-seat.l4                                     0         0       0        0         0 |      0         0       0        0  same
er-tests.l4                                    0       301       0        0         0 |      0       301       0        0  same
TOTAL (9 modules)                              0       340       0        0           |      0       340       0        0
(a failed assertion is also an error; any other error, or any refused assertion, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
```

Standard error of run 2, verbatim:

```
(empty)
```

Read: both runs exit 0, every module has 0 errors, 0 failed and 0 refused on both builds, and the main column equals the left one.
No module is expected to fail; the `expected_failed` table of `check.sh` is empty and `encoding.json` has an empty `expected_red`.
The counts are the same on the development build, build 98 and build 112 (340 satisfied in all: 301 in `er-tests.l4` and 39 in `er-cases-seat.l4`).
The diagnostics were read, not the exit codes: `check.sh` counts error diagnostics and assertion lines, and it does not see a different `#TRACE` outcome (this encoding has no `#TRACE`).
Equal counts do not prove that the same assertions passed on each side; they do show that no module is rejected by build 98 or by build 112.
**Time on build 98.**
`er-tests.l4` takes 33 to 54 seconds on build 98 on this machine (the machine was shared; measured by `time` on 2026-11-30 with 268 and then 301 assertions) against `check.sh`'s limit of 300 seconds per module on the main build, and about 6 seconds on the development build.
A module that grows several times this size would need splitting.
**Other checks:**
- `python3 -I srcrefs.py check --strict` over the deposited source and every module: 0 problems (every `-- src:` line is a verbatim line of the deposited file, every `@ref` is covered by the quotation above it; 81 quote lines, 50 runs, 60 locators).
- `register-validate.mjs fork-register registers/fork-register.json` with `L4_GO_SCHEMA_DIR` set to the schema directory of the private pipeline repository: ok, 17 rules checked, 2 skipped (`cross-refs-resolve` and `peer-subjects-agree`, which need files this subject does not have).
- Every quotation in the register was compared with the deposited section text by a script before the file was written: all found.
- Mutation checks, run once on copies in the scratch directory and not kept: changing the spouse's quarter to a fifth made 34 of the 301 assertions of `er-tests.l4` fail; making the second order use the first order's rule made 30 fail (counted on the final files, 2026-11-30; each failure is printed twice by `l4 run`, once in each half of its output). The harness can fail.
- A scan of every added line for the words and kinds of statement that the brief says must not be committed: none found. The brief points to a do-not-name scan in `docs/`; no definition of one is in `docs/` or anywhere else at `origin/main` of this worktree (grepped for `do-not-name` on 2026-11-30), so the scan above is a grep for those words and kinds of statement.

**Not run:** a read of the encoding by a domain expert; any check against a German commentary or a court decision; the independent test pass and the adversarial review the brief describes (section 9); deployment of the seat to Legalese Cloud (section 12); the `#TRACE` comparison (none is needed here).

## 8. What the tests found

Every expected value was written down in the comment above its group before the run, and nothing was edited afterwards.
The first full run of `er-tests.l4` (268 assertions at that point) and of `er-cases-seat.l4` (39) satisfied every assertion, on the development build and on build 98; the 33 assertions added later (E10, B10 to B12, A15, A16) also satisfied on their first run.
A first run with nothing failing is weak evidence on its own, so two mutations were made on copies (section 7) and both made assertions fail.
What the work did find, before the tests ran:
- **The tree needs a status for a person who falls away, not a flag.** The text says only "nicht mehr lebend"; what renunciation does to a person's descendants is in sections outside the deposit. The first design had a Boolean `excluded`. It was replaced by four standings, two of which say what happens to the line (fork F3).
- **A surviving registered partner is not in the text deposited.** The slice file names the partner in §§ 1931 and 1933; the deposited sections say only "Ehegatte", and "Lebenspartner" appears only in § 1936. The first design treated the partner as a spouse. It now answers NOTHING, with the spouse reading as a twin (fork F1).
- **§ 1931(1) sentence 2 and § 1931(2) are one sum.** Worked by hand for C9 (no grandparent living, only descendants of grandparents): every part of the other half is a descendant's part, so the spouse takes the whole, which is § 1931(2). The encoding therefore has no separate case for "no grandparent living" in the third order.
- **§ 1931(4) counts stems.** The sentence ends "§ 1924 Abs. 3 gilt auch in diesem Falle". The tests run one, two and three stems (A5, A4, A7) and one dead child with two living children (A6).
- **On build 98, a lambda or `GIVEN` name that equals a top-level name is an error** (`There are multiple definitions for the identifier c`), found in a probe before any module was written. Every lambda variable in the modules has a name no fixture uses.
- **Layout and binding.** `f r's foo` reads as `(f r)'s foo`, so every genitive after an argument is bracketed; a `GIVEN` of two list-typed inputs on one line separated by a comma does not parse (the comma continues the list type), so those are one per line; a function application continued on a new line must be indented past the start of the expression.
The scenarios of the next section were each computed by the encoding and checked against the hand calculation; none of the hand calculations was wrong.
One mistake of the encoder's was in a probe file, not in a test: a sum of six fractions written out by hand came to 13/12, and `#ASSERT … EQUALS 1` failed, as it should (probe, not kept).

## 9. Independent testing

**Not done.**
The brief says an independent test author and an adversarial reviewer come after the encoder; neither has been through this row, so nothing in this section is a result.
What the author should be given: the brief and the 13 deposited sections, and none of the modules; the places where a text-only reader is likely to differ from this encoding are forks F1 to F6, F9 and F11.
When an independent file is added, list its expected failures in `check.sh` (`expected_failed`) and in `encoding.json` (`expected_red`), with the reason for each, as the limitation row does.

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
The same Boolean answers ("did a child die before the decedent?" yes; "are there grandchildren?" yes) lead to different numbers for different grandchildren: Bea 1/6, Bia 1/12.
The depth is three generations below the decedent in this scenario; A13 goes five levels (a chain of four substitutions: the great-great-grandchild Ann4 takes 1/2) and A15 goes four generations with sixteen people and nine heirs (sum 1 over 72).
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

A tree that asks "was the regime separation of property?" and "is there a child?" gives one answer to all four rows.

### Scenario 4: one person in two stems (§ 1927; A14, B3)

Fay and Mia, the parents, are dead; Sid and Sue are children of both, Hal of Mia only.
Fay's half goes to Sid and Sue (1/4 each); Mia's half to Sid, Sue and Hal (1/6 each).
Sid holds two separate shares and takes 1/4 + 1/6 = 5/12; Hal takes 1/6; the three add up with Sue's 5/12 to 12/12 (B3).
A Boolean "is this person a sibling?" gives Sid and Hal the same answer.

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

## 12. What was not done, and what was not checked

- No independent test pass, and no adversarial review (section 9); no domain expert has read the encoding.
- **Deployment.** The seat's inputs are records, and the family is a recursive record: a person whose children are persons. `l4 check` and `l4 run` accept it. Whether `jl4-service` or Legalese Cloud can build a form or an API schema from a recursive input was not tried, and is not claimed. A deployment that cannot would need the family flattened into a list of persons with the name of each one's parent.
- **Loud failures, which teach.** A syntax or type error stops a module. A registered partner makes every question answer NOTHING.
- **Silent failures, which return a number with exit 0.** The encoding does not check any of these: a name used for two different people merges them, and a person spelt two ways becomes two (fork F15); a `parents` list with more than two persons, or a pair of grandparents with more than two; the decedent himself listed in a list; a `Remote ancestor` with fewer than 3 generations above the decedent, which no rule reads; children listed under the wrong parent; a standing that does not fit the facts (a person given as `Living` who died). The shares of such a family still add up to 1. The count of separate shares and the increase of a share are only as good as the names.
- **Shares before § 1371.** For a surviving spouse in the community of accrued gains (taken to be the regime of a couple who made no other agreement; the encoder's understanding, not in the deposit), the shares may not be final, and a caller who reads only the share question gets numbers that § 1371 can change. The seat has a separate question that says so. This is the most consequential silent limit of the row.
- The Voraus is a kind, not an amount; the things themselves, and § 1932(2), are not encoded.
- The effect of a share that counts as separate under § 1935 (legacies, charges, equalisation) is not encoded.
- No German commentary, case law or other source was read beyond the 13 deposited sections; the forks are the encoder's readings of the text alone.
- The texts are the site's reading versions on 2026-11-30 and may change with the next amending law; nothing says which text applies to a death before today's text.

## 13. Files

| file | what it is |
| --- | --- |
| `er-nouns.l4, er-law-lines.l4, er-law-remote.l4, er-law-spouse.l4, er-law-estate.l4, er-fixtures.l4, er-seat.l4, er-tests.l4, er-cases-seat.l4` | the nine modules of section 3 |
| `check.sh, fetch-main-l4.sh, srcrefs.py` | copied from the limitation row of this subject (themselves from the `encoding-a-subject` skill's assets); `check.sh` has its `expected_failed` table emptied, because no module of this row is meant to fail; `srcrefs.py` checks the quotation lines |
| `encoding.json` | status `draft`, the `not_reviewed` note, the checks and the counts |
| `registers/fork-register.json` | the fork register of section 5 |
| `SOURCE-LICENSE.md` | the terms of the sources this row deposits |
| `../../registers/source-bundle/` | the sections of the subject; this row adds `bgb-1924` to `bgb-1936`, each with its `.meta.json` |
