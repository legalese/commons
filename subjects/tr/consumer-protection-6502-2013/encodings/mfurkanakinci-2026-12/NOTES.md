# Notes — Turkish Law on the Protection of the Consumer (Law No. 6502 / TKHK)

Commons' review of this encoding was made with the help of Claude, an AI model, and nobody has reviewed it as a whole.
Every reading of Turkish law in this file is a question for a Turkish lawyer, not a ruling.
The encoding is a draft (`encoding.json`: `status` is `draft`; the review gates HG1 and HG2 are not sought) and is not legal advice.
On 2026-12-22 Commons made fixes on top of the contributor's commit, each as its own commit; "Changes made on review" below lists them.
Later corrections are under "Corrected after the contributor's second comment", the readings that the same comment bears on are under "Readings after the contributor's second comment", and points that need more work are under "Open work pointed out by the contributor".

## What is encoded, and what is not

Operative encoding of Law No. 6502, from two seats, of these provisions:

- Art. 10(1)-(2): the six-month presumption and the known-defect bar.
- Art. 11(1)-(3) and (5): the four elective rights, who they lie against, and when each is open.
- Art. 11(4): the general limits of 30 and 60 business days only.
- Art. 12(1)-(3): the limitation period.
- Art. 18(1), the first sentence of 18(2), and 18(3)-(4): withdrawal from an instalment sale.
- Art. 47(4)-(6): written form for off-premises contracts, the 14-day withdrawal period and its extension.
- Art. 48(3)-(4): the delivery limit for distance contracts (the promised period; for a sale of goods that is not made to order, never more than 30 days), the 14-day withdrawal period and its extension.
- Art. 56(2)-(3): the two-year minimum warranty and the switch of remedy after a repair.

Not encoded: Art. 8 (a defect is an input and is not decided: 8(1) is only quoted, 8(2)-(3) are not used), Arts. 10(3), 11(6), 47(1)-(3) and (7), 48(1)-(2) and (5)-(7), 56(1) and (4), the parts of other paragraphs that the coverage table names, the regulations the articles refer to (not deposited), and the withdrawal period for direct sales (Art. 47/A, whose text is not in the deposit).
The earlier scope line listed Art. 8(1) as encoded; it is not.

## Seats

- Consumer seat: `tr-6502-seat.l4`, the exported question `check consumer rights under Law 6502` (defect presumption, elective rights, limitation, withdrawal).
- Seller and provider seat: `tr-6502-seat-seller.l4`, the exported question `check seller compliance under Law 6502` (distance delivery limit, warranty, written form of an off-premises contract).

Modules: `tr-6502-domain.l4` (types), `tr-6502-rules.l4` (one function per rule), the two seats, `tr-6502-tests.l4` (the contributor's 31 assertions) and `tr-6502-tests-review.l4` (150 assertions added by Commons, with expected values taken from the words of the articles).

## Source text

Deposited in `../../registers/source-bundle/tr-6502-tr.txt`: the consolidated text of Articles 8, 10, 11, 12, 18, 47, 48 and 56 from the Mevzuat Bilgi Sistemi, recorded in `tr-6502-tr.meta.json` as retrieved 2026-12-20 (the file's sha256, 15928 bytes and 204 lines match that record; checked 2026-12-22).
Turkish is the only authoritative language, and only the text promulgated in the Official Gazette binds.
Exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.
One vintage only: earlier versions of the articles are not deposited and none is encoded.

Artefacts in the deposit, which stays exactly as fetched:

- Line 127 holds a footnote marker, `(…)9`, in Art. 47(7); the footnote text is not in the deposit.
- Line 118 is blank in the middle of a sentence of Art. 47(5), and line 162 is blank between Art. 48(5) and (6).
- Lines 144, 156 and 163 carry amendment notes ("Değişik cümle:24/3/2022-7392/7 md.", "Değişik:…", "Ek:…"): the only amendment notes in the deposit name Law No. 7392, article 7, at Art. 48(3), (5) and (6).
  The deposit does not record the amendment history of the other articles.

## Coverage table

One row per paragraph of every deposited article (37 paragraphs in 8 articles), plus one row for a provision that is not deposited.
Line numbers are those of the deposit.
`encoded` means a rule or an input of this encoding answers on it; where only some sentences are encoded the row says which.

| Row | Lines | What the paragraph says | Disposition | Where, or why not |
|---|---|---|---|---|
| 8(1) | 6-8 | A defective good is one that does not conform, at delivery, to the agreed sample or model, or lacks the qualities it objectively should have. | inert | Quoted in `tr-6502-rules.l4` (src:6-8) above the Art. 10 rule and named in its `@ref`, but no rule applies it: nothing here decides whether a good is defective. Every question starts from a defect already found (`defect appearance date`, `chosen remedy`), so the user decides that outside this encoding. |
| 8(2) | 9-13 | Further cases treated as defective: a good that lacks features stated on its packaging, label, instructions, web portal or advertising, departs from what the seller stated or from its technical regulation, or has material, legal or economic shortcomings that reduce the benefits the consumer reasonably expected. | out-of-scope | Same reason as 8(1), and not quoted in the code: the encoding takes the defect as given and does not test the good against any list of defects. |
| 8(3) | 14-18 | Delivery after the agreed time, and assembly done wrongly by the seller or because of faulty instructions, count as non-conforming performance. | out-of-scope | Not applied. The only delivery-time rule is Art. 48(3), for distance sales of goods; late delivery or bad assembly in any other sale is not asked. |
| 10(1) | 22-24 | A defect that appears within six months of delivery is presumed to have existed at delivery, and the seller must prove otherwise, unless that is incompatible with the good or the defect. | encoded | `Article 10: assess defect burden of proof`: six calendar months by `add months`, the proviso as the input `presumption compatible`. |
| 10(2) | 25-27 | No breach where the consumer knew, or was expected to know, of the defect when the contract was made; the elective rights are kept for other defects. | encoded | First sentence: the same function answers `no breach of contract`, and the consumer seat then refuses the remedy. Second sentence: carried by the Art. 11 rules, with no rule of its own. |
| 10(3) | 28-34 | A defective good put on sale must carry a label describing the defect, or the invoice or receipt must show it; goods that do not conform to their technical regulation cannot be put on the market. | out-of-scope | A duty of the producer, importer and seller when the good is offered, not a right of the consumer once a defect has appeared; no question is built on it and no input records whether a label was given. Art. 12(2) reserves it; see row 12(2). |
| 11(1) | 38-45 | After a defect is found the consumer may choose rescission, price reduction, free repair (if it needs no excessive expense) or replacement (if possible); the seller must perform the chosen right. | encoded | `Article 11: assess elective remedy` and `Article 11: elective rights open against the seller`. Repair and replacement were each closed too widely before Commons' changes; see "Changes made on review". |
| 11(2) | 46-49 | Repair and replacement may also be demanded from the producer or importer; seller, producer and importer are jointly liable; the producer or importer is not liable if it proves the defect arose after it put the good on the market. | encoded | Sentences 1 and 3 are encoded. Rescission and price reduction are treated as lying against the seller only: fork F3. Sentence 2 (joint liability) is out-of-scope: no input or answer says who owes what to whom beyond "enforceable against respondent". |
| 11(3) | 50-54 | Where repair or replacement would bring disproportionate difficulties for the seller, the consumer may use rescission or price reduction; the value of the good, the importance of the defect and whether the other rights would be a problem for the consumer are considered. | encoded | Sentence 1: the input `disproportionate difficulty` (forks F2 and F4: who the respondent is, and whether a disproportionate repair also closes replacement). Sentence 2 is out-of-scope: the factors are not asked, the user decides whether the difficulty is disproportionate. |
| 11(4) | 55-61 | A chosen repair or replacement must be done within 30 business days (60 for residential and holiday immovables) of the demand; but a request for free repair ("ücretsiz onarım") of a good on the list that goes with the regulation made under Art. 58 is done within the maximum repair time that the regulation sets; otherwise the consumer may use the other rights. | encoded | The 30 and 60 business-day limits and the consequence of exceeding them: the answer lists the other rights of Art. 11(1) that the same facts leave open. Goods on the regulation's list are out-of-scope: the regulation is not deposited, so a repair of such a good is answered with 30 days (open question Q5). The words give the regulation's time to the repair request only (line 59, "tüketicinin ücretsiz onarım talebi"), so a replacement of a listed good keeps the 30 days. The business days elapsed are an input, counted by the user. |
| 11(5) | 62-64 | On rescission or price reduction the whole price paid, or the amount of the reduction, is refunded at once. | encoded | As the text of the two answers ("seller must refund ... immediately"); "derhâl" (at once) is not timed or computed. |
| 11(6) | 65-68 | The costs of using the elective rights are borne by the party that performs the chosen right; the consumer may also claim damages under Law No. 6098. | out-of-scope | No input or answer concerns costs or damages: the encoding answers which right is open and in time, not who pays or how much. |
| 12(1) | 72 | Unless a longer period is fixed by law or by the contract, liability for a defective good is subject to a limitation period of two years from delivery, even if the defect appears later; five years for a residential or holiday immovable. | encoded | `Article 12: check limitation on one reading of Article 12(2)`. A longer period fixed by a contract is the input `contractual liability years`; a longer period fixed by another law has no input of its own (none is encoded). |
| 12(2) | 73 | Subject to Art. 10(3), the seller's liability in a second-hand sale cannot be less than one year (three for a residential or holiday immovable). | encoded | Fork F1: two readings, both answered, and the longer is the one applied (since 2026-12-22). The reservation of Art. 10(3) ("saklı olmak üzere") is not applied: no input says whether a defect label was given (open question Q7). |
| 12(3) | 74 | The limitation rules do not apply where the defect was concealed by gross fault or fraud. | encoded | The input `concealed by fraud or gross fault`. |
| 18(1) | 78-79 | Seven days to withdraw, without reason or penalty, from an instalment sale. | encoded | `Articles 18, 47, 48: assess right of withdrawal`, channel `installment sale (Article 18)`. |
| 18(2) | 80-82 | A notice of withdrawal sent to the seller or provider within the period suffices; the seller or provider must prove the consumer was informed of the right. | encoded | Sentence 1 only: the rule compares the date the notice was sent with the end of the period (lines 80-81 are quoted in the rule, whose `@ref` names 18(1)-(4); the same sentence stands in 47(5) and 48(4) and is treated the same way). Sentence 2 is out-of-scope: the instalment channel has no input about information, and for the other two channels information is an input, not a burden. |
| 18(3) | 83-86 | If the seller delivered the good within the period the consumer may use it only as an ordinary inspection requires, or lose the right; likewise where a service began with the consumer's consent before the period ended. | encoded | The two bars `used beyond ordinary inspection` and `service started with consent`. |
| 18(4) | 87-88 | No withdrawal in financial leasing where the consumer found the seller. | encoded | The input `consumer-found financial leasing`. |
| 47(1) | 92-100 | Defines off-premises contracts in three situations, (a) to (c). | out-of-scope | The user chooses the channel (`contract channel`); no rule decides whether a contract is an off-premises one or asks which of the three situations it fits. |
| 47(2) | 101-102 | Such contracts are made by sellers or providers authorised by the Ministry. | out-of-scope | No input records whether the seller is authorised, and no answer depends on it. |
| 47(3) | 103-106 | Before the consumer is bound the seller must inform them clearly on the points set by regulation; the seller proves it. | out-of-scope | The regulation is not deposited and the burden of proof is not modelled. The only information input is whether the consumer was informed of the right of withdrawal (Arts. 47(5)-(6)). |
| 47(4) | 107-113 | An off-premises contract is not valid unless made in writing, and the seller cannot later invoke that invalidity against the consumer; the seller must have the consumer write the date by hand and sign, give a copy and supply the good or service; the seller proves delivery of the copy and the supply. | encoded | `Article 47(4): assess off-premises written form` (seller seat): sentences 1 and 2, and the first part of sentence 3. The one input, `off-premises contract properly written`, covers the writing, the date written in the consumer's own hand and the signature (the seller seat's description of the input). It does not cover giving the consumer a copy or supplying the good or service (lines 110-111): no input records either, and no answer depends on them. The input also joins the writing to the handwritten date and the signature, while the words tie validity to the writing alone (line 107, "yazılı olarak kurulmadıkça geçerli olmaz"): a written contract without the handwritten date is entered as FALSE and answered `formally invalid, but seller cannot invoke invalidity against consumer` (the contributor's rule, unchanged). Sentence 4 (the burden of proof) is out-of-scope: no input records who proves what. |
| 47(5) | 114-122 | Fourteen days to withdraw, without reason or penalty; a notice sent in time suffices; during the period nothing may be demanded from the consumer; the seller proves the consumer was informed; the consumer is not liable for changes from ordinary use. | encoded | Sentences 1 and 2: 14 days, the notice date compared with the end. Sentences 3 to 5 are out-of-scope: no separate input records a demand for payment (a seller that makes one may be a seller that has breached the duties of the article, which the input `seller breached Art 47` takes for 47(6)), who proves what, or use of the good. |
| 47(6) | 123-126 | If the seller breaches the duties of the article or does not inform the consumer properly, the 14 days do not bind; in any case the period ends one year after the end of the withdrawal period. | encoded | `extended one year end` in the withdrawal rule, by `add years`; the inputs `properly informed of withdrawal` and `seller breached Art 47`. |
| 47(7) | 127-129 | A regulation sets the mandatory content of the contract, the contracts outside scope, the parties' rights and duties, withdrawal, information, delivery and other procedure. | out-of-scope | The regulation is not deposited. A contract that the regulation excludes from withdrawal is the input `regulatory withdrawal exception`; no exclusion is listed. The footnote marker at line 127 is an artefact of the deposit. |
| 48(1) | 133-137 | Defines a distance contract. | out-of-scope | The user chooses the channel; no rule decides whether a contract is a distance contract. |
| 48(2) | 138-142 | Before the consumer accepts the contract they must be informed clearly on the points set by regulation, including that ordering obliges them to pay; the seller proves it. | out-of-scope | Same reason as 47(3). |
| 48(3) | 143-147 | The seller performs within the promised period, counted from when the order reaches it; in sales of goods, other than goods made to the consumer's wishes, that period can never exceed 30 days; if it is not met the consumer may terminate. | encoded | `Article 48(3): check distance sale delivery deadline` (seller seat). The 30-day limit covers sales of goods ("mal satışlarında") other than goods made to the consumer's wishes or needs (lines 145-146). The first input of the seller seat says what the contract is for: a sale of goods (the 30 days apply unless the goods are made to order, the input `custom-made good`), services only (the promised period alone, no ceiling; with no promise, `no promised period and no ceiling: ...`), or goods and services in one contract (the promised period alone where a promise of 1 to 30 days, or goods made to order, means the ceiling cannot change the answer; otherwise the words do not say: `depends: ...`, open question Q9). |
| 48(4) | 148-155 | Fourteen days to withdraw, without reason or penalty; a notice sent in time suffices; the seller proves the consumer was informed; if the consumer is not properly informed the 14 days do not bind and the period ends one year after it; the consumer is not liable for changes from ordinary use. | encoded | Sentences 1, 2, 4 and 5: the same rule as 47(5)-(6). Sentences 3 and 6 are out-of-scope: who proves what and the consumer's liability for use are not modelled. |
| 48(5) | 156-161 | Intermediary service providers must keep a system open through which consumers can send and follow their requests. | out-of-scope | A duty of intermediaries; there is no seat for them. |
| 48(6) | 163-184 | Intermediary service providers are liable in the cases (a) to (f); in (a) and (d) jointly with the seller or provider ("müteselsilen", lines 166 and 178). | out-of-scope | A liability of intermediaries; there is no seat for them. Already stated as out of scope by the contributor. |
| 48(7) | 185-188 | A regulation sets the contracts outside scope, the rights and duties of the parties and the intermediary, withdrawal, information, delivery and other procedure. | out-of-scope | The regulation is not deposited; see 47(7). |
| 56(1) | 192-194 | Producers and importers must issue a warranty certificate with the content set by regulation; the seller must complete it and give it to the consumer. | out-of-scope | No input records whether a certificate was issued or given. |
| 56(2) | 195-197 | The warranty period is at least two years from delivery; for some goods the Ministry may set the warranty terms in another unit of measure. | encoded | Sentence 1: `warranty years` checked against 2. The start from delivery is not applied (no date is asked), and sentence 2 is out-of-scope: a good with warranty terms in another unit is not handled. |
| 56(3) | 198-202 | A consumer who chose repair may use the other Art. 11 rights if the good breaks down again within the warranty period, the maximum repair time is exceeded or repair proves impossible; the seller cannot refuse; if the demand is not met seller, producer and importer are jointly liable. | encoded | `Article 56: check warranty minimum and remedy switch right` (seller seat), sentences 1 and 2. Sentence 3 (joint liability) is out-of-scope, as at 11(2). |
| 56(4) | 203-204 | A regulation sets which goods must be sold with a warranty certificate and other procedure. | out-of-scope | The regulation is not deposited. |
| 47/A | not deposited | It has been reported, not from any deposited text, that this article gives a consumer who buys through a direct-selling system a withdrawal period of 30 days. | out-of-scope | The text of the article is not in the deposit, so the report is not checked here and nothing is quoted. The consumer seat has no direct-selling channel. A consumer who bought through a direct-selling system and enters `off-premises contract (Article 47)` is answered with the 14 days of Art. 47(5); if the report is right, that is not their period (open question Q8). |

## Fork register

A fork is a question on which the words of the deposited articles allow more than one reading.
Neither reading below is settled here.
Each fork says which reading the answers apply.
Where that is the reading of the contributor's first commit, it is the default because the contributor encoded it, not because it is thought right.
For F1 the default changed on 2026-12-22; see that fork.
No case law or commentary has been read for any of them.

### F1. The limitation period of a second-hand sale where the contract sets no term (Art. 12(1)-(2))

The words (deposit lines 72-73):

- Art. 12(1): "Kanunlarda veya taraflar arasındaki sözleşmede daha uzun bir süre belirlenmediği takdirde, ayıplı maldan sorumluluk, ayıp daha sonra ortaya çıkmış olsa bile, malın tüketiciye teslim tarihinden itibaren iki yıllık zamanaşımına tabidir. Bu süre konut veya tatil amaçlı taşınmaz mallarda taşınmazın teslim tarihinden itibaren beş yıldır."
- Art. 12(2): "Bu Kanunun 10 uncu maddesinin üçüncü fıkrası saklı olmak üzere ikinci el satışlarda satıcının ayıplı maldan sorumluluğu bir yıldan, konut veya tatil amaçlı taşınmaz mallarda ise üç yıldan az olamaz."

Reading A, the shorter reading (the reading of the contributor's first commit, applied until 2026-12-22, and now the other reading): Art. 12(2) is the period for a second-hand sale where the contract sets none: one year, three for a residential or holiday immovable; a contract may lengthen it.
The case for it, from the words: 12(2) is written about second-hand sales alone and states figures (one and three years) that differ from those of 12(1) (two and five), and 12(1) itself yields to a longer period fixed "taraflar arasındaki sözleşmede".
The contributor gave no reason in the notes; this case is ours.

Reading B, the longer reading, the default since 2026-12-22 (decided by Claude 2026-12-22, pending Meng's review, on the contributor's advice): Art. 12(1) gives two years (five) for every sale, second-hand included, unless a longer period is fixed; Art. 12(2) is the least that a contract may shorten that period to in a second-hand sale: one year (three).
The case for it, from the words: 12(1) says "ayıplı maldan sorumluluk" without an exception for second-hand sales, and 12(2) is worded as a floor ("az olamaz", cannot be less than), which fits a rule that the period may be shortened but not below the floor.
The contributor's advice, in their comment on pull request #123 (2026-12-22): they say that this reading has strong doctrinal support, citing Ahmet Türkmen, p. 3404 nn. 42-43; Atamer/Baş, p. 60; and the Ministry of Justice Specialized Mediation in Consumer Law manual, pp. 38-39 (as they write the citations).
They say that a shorter reading also exists in the commentary, citing Gümüş (2014), p. 126, and Aydoğdu (2015), p. 189, and they ask that it stay recorded as the alternative; it is reading A here and in the answer.
We have not read these works; they are recorded as the contributor gives them.
The figures they give match the deposited words (two years and five in Art. 12(1), one year and three in Art. 12(2); deposit lines 72-73).
A Turkish consumer lawyer should confirm which reading holds.

Where they differ: only for a second-hand sale where the contract sets no term (the input `contractual liability years` is 0).
A used car, 18 months after delivery, with no term in the contract is time-barred on A (period 1) and in time on B (period 2).
Where they agree, the answer is plain: a contract term (both readings give the longer of the term and the one-year or three-year least), fraud or gross fault (Art. 12(3)), an invalid input, and every new sale.
What the answer says: `answer depends on how Article 12(2) is read for a second-hand sale (two readings; neither is settled here)`, holding the reading applied (B, the longer), its answer, the other reading (A, the shorter) and its answer.
Until 2026-12-22 the reading applied was A and B came second; the order is now the other way round and nothing else about the answer's shape changed.
The answer names the readings by what they say, the longer reading (B: two years, five for a residential or holiday immovable) and the shorter reading (A: one year, three), not by who proposed them.
The consumer seat then refuses the remedy only where the claim is barred on B, which is then barred on A too; a claim barred on A alone is answered like any claim in time, and the limitation status beside it names both readings (decision D5).
Shape: an answer constructor, not an extra input (decision D3).
Tests: `tr-6502-tests-review.l4`, section "the period of a second-hand sale where the contract sets no term (two readings)"; one contributor's test changed (see "Changes made on review" and "Readings after the contributor's second comment").

### F2. Disproportion is measured for the seller, but the input closes repair and replacement against everyone (Art. 11(3), 11(2))

Art. 11(3) (lines 50-52): repair or replacement that would bring "satıcı için orantısız güçlükleri" (disproportionate difficulties for the seller) leaves the consumer with rescission or price reduction.
Art. 11(2) (lines 46-49): repair and replacement "üretici veya ithalatçıya karşı da kullanılabilir" (may also be used against the producer or importer), and seller, producer and importer are jointly liable ("müteselsilen sorumludur") for fulfilling them.

Reading taken (the contributor's): the one input `disproportionate difficulty` closes repair and replacement whoever the respondent is.
The case for it, from the words (ours): 11(2) makes the three jointly liable for the same rights, so a right that cannot be asked of the seller is not asked of the others either.
Other reading: the article names the seller's difficulty only, so the seller's difficulty does not close a claim against the producer or importer, and the article says nothing about their own difficulty.
The answer does not name this fork: no answer changed. Recorded only.

### F3. Rescission and price reduction against the producer or importer (Art. 11(2))

Art. 11(1) puts the duty to perform the chosen right on the seller ("Satıcı, tüketicinin tercih ettiği bu talebi yerine getirmekle yükümlüdür"); Art. 11(2) adds the producer and importer for "ücretsiz onarım veya malın ayıpsız misli ile değiştirilmesi" (free repair or replacement) only.
Reading taken: rescission and price reduction lie against the seller only, and the answers say `not actionable against respondent` for the producer or importer.
The article does not say "only"; the exclusion rests on the article naming two rights and not the other two.
Other reading: that the silence does not exclude them. Nothing in the article says either way.
It is recorded because two answers rest on it. No answer changed.

### F4. Does a disproportionate repair also close replacement, and the reverse? (Art. 11(3))

The words (deposit lines 50-54):

- Art. 11(3): "Ücretsiz onarım veya malın ayıpsız misli ile değiştirilmesinin satıcı için orantısız güçlükleri beraberinde getirecek olması hâlinde tüketici, sözleşmeden dönme veya ayıp oranında bedelden indirim haklarından birini kullanabilir. Orantısızlığın tayininde malın ayıpsız değeri, ayıbın önemi ve diğer seçimlik haklara başvurmanın tüketici açısından sorun teşkil edip etmeyeceği gibi hususlar dikkate alınır."

Reading A, the default (the contributor's rule, kept): "repair or replacement" is one condition.
If either would bring disproportionate difficulties for the seller, repair and replacement are both closed and the consumer has rescission or price reduction.
The case for it, from the words (ours): "veya" joins the two remedies in the one condition of the sentence, and what the sentence then gives the consumer is "sözleşmeden dönme veya ayıp oranında bedelden indirim haklarından birini" (one of rescission or price reduction), with no word about the other remedy.

Reading B: each of repair and replacement is tested alone.
A repair that is disproportionate for the seller is closed; a replacement that is possible and not itself disproportionate stays open, and the other way round.
The case for it, from the words (ours): Art. 11(1)(c) and (ç) condition the two remedies separately ("Aşırı bir masraf gerektirmediği takdirde", "İmkân varsa"), and the second sentence of 11(3) weighs whether "diğer seçimlik haklara başvurmanın" (resorting to the other elective rights) would be a problem for the consumer, which assumes that the other rights may be resorted to.
No case law or commentary has been read.

Where they differ: one of the two is disproportionate and the other is possible and proportionate.
A consumer whose repair alone is disproportionate is told on A that replacement is closed too, and on B that it is open.
Where they agree: neither is disproportionate; both are; or the other remedy is already closed by Art. 11(1)(c) (repair would need excessive expense) or (ç) (no replacement is possible), so that reading B has nothing left to keep open.
Only reading A is encoded: the one input `disproportionate difficulty` covers "repair or replacement" and does not say which, and reading B needs to know which (decision D6).
What the answer says: the reason of `remedy unavailable; consumer may switch to rescission or price reduction` ends with the reading applied (the constant `Article 11(3): the reading the answer applies`), and the description of the seat's input says that TRUE closes both.
Tests: the 8 rows with disproportion in section 1 of `tr-6502-tests-review.l4` and the 4 in its second table are derived on reading A only; one contributor's test changed (see "Changes made on review").

The contributor's view (their comment on pull request #123, 2026-12-22): they prefer reading B, citing the parliamentary drafting rationale of Art. 11 ("TBMM Bill Rationale, p. 16", as they write it).
They say that where a single screw of a washing machine is defective, replacing the entire machine may be disproportionate while free repair remains appropriate, and they suggest two inputs, one for repair and one for replacement (see "Open work pointed out by the contributor").
A check of their citations on 2026-12-22 read the rationale of Art. 11 as printed on a secondary page (app.e-uyar.com, `gerekce/index/35d8664d-6840-4f53-b55c-d3d40ec162da`, the third paragraph), which gives no page number, so "p. 16" is unchecked.
As that check reports it, the same paragraph gives two examples: in one, replacement of the machine is disproportionate and repair is proper; in the other, the part is better replaced than repaired.
In each, one remedy is closed and the other stays open, which appears to support reading B.
We have not read the parliamentary document, so the default is unchanged for now.
Whether the rationale means that each remedy is tested alone is open question Q11.
No answer changed: the default stays reading A (decision D6).

## Answer table

Which elective rights stay open against the seller (Art. 11(1)(a)-(ç) and 11(3)); the function `Article 11: elective rights open against the seller`.
A right that is not on the list is closed, and the answer for a chosen right that is closed carries this list.
The last row is reading A of fork F4 (disproportion closes repair and replacement together); on reading B the list would depend on which of the two is disproportionate.

| Repair needs excessive expense | A replacement is possible | Disproportion for the seller | Open against the seller |
|---|---|---|---|
| no | yes | no | rescission, price reduction, repair, replacement |
| no | no | no | rescission, price reduction, repair |
| yes | yes | no | rescission, price reduction, replacement |
| yes | no | no | rescission, price reduction |
| any | any | yes | rescission, price reduction (Art. 11(3), reading A of fork F4) |

Periods and limits:

| Rule | Period | Source |
|---|---|---|
| Repair or replacement must be done within | 30 business days (60 for a residential or holiday immovable) of the demand | 11(4) |
| Limitation of a claim for a defect, new sale, no longer period | 2 years from delivery (5 for a residential or holiday immovable) | 12(1) |
| Limitation, second-hand sale, no contract term | 2 years (5) on reading B, which the answer applies; 1 year (3) on reading A, the other reading | 12(1)-(2), F1 |
| Limitation, second-hand sale, a contract term | the longer of the term and 1 year (3) | 12(1)-(2) |
| Withdrawal, instalment sale | 7 days | 18(1) |
| Withdrawal, off-premises or distance contract | 14 days; if the consumer was not properly informed (off-premises: or the seller breached its duties), until one year after the 14 days end | 47(5)-(6), 48(4) |
| Delivery, distance sale of goods | the promised period, never more than 30 days (goods not made to the consumer's wishes) | 48(3) |
| Delivery, distance sale of goods made to the consumer's wishes, or a contract for services only | the promised period alone, however long | 48(3) |
| Delivery, a contract for goods and services together, with a promise of 1 to 30 days or with goods made to the consumer's wishes | the promised period alone: the ceiling cannot change the answer | 48(3), Q9 |
| Delivery, a contract for goods and services together, with no promise or a promise over 30 days, goods not made to order | not decided by the words: the answer is `depends` | 48(3), Q9 |
| Warranty | at least 2 years | 56(2) |

## Modelling notes

1. **Uninformed withdrawal, one-year extension (Arts. 47(6) and 48(4)):** computed with calendar arithmetic from `daydate`, `add years (Date (Day start PLUS 14)) 1`, so that a span crossing 29 February is one day longer. The contributor's test covers the 380-day case.
2. **Art. 11(4):** only the general limits of 30 and 60 business days are encoded. The regulation under Art. 58 is not deposited; the contributor's earlier example of a figure in it ("20 business days for many consumer electronics") had no deposited source and has been removed.
3. **Art. 11(2) respondent asymmetry:** see fork F3.
4. **Art. 10(1):** the six months are `add months` on the delivery date, compared with the date the defect appeared, and the compatibility proviso is an input.
5. **Inputs the user must count or decide:** the business days elapsed since the demand, the years since delivery, the date the withdrawal period starts (the deposited articles do not say what starts it), and whether the difficulty is disproportionate.

## Decisions made on review

Each reads: decided by Claude 2026-12-22, pending Meng's review.

- **D1.** A chosen right that is closed by Art. 11(1)(c) or (ç) alone is answered by a new answer, `chosen remedy unavailable; the other elective rights remain open (Art. 11(1))`, which carries a list of the rights still open against the seller; the old answer, `remedy unavailable; consumer may switch to rescission or price reduction`, is kept for disproportion (Art. 11(3)) only. The list is about the seller whoever the respondent is, because all four rights lie against the seller.
- **D2.** The reason of the answer for disproportion (Art. 11(3)) says which conditions apply: for repair, disproportionate difficulty alone, or excessive expense (Art. 11(1)(c)) as well; for replacement, disproportionate difficulty alone, or the impossibility of a replacement (Art. 11(1)(ç)) as well. It says "repair or replacement entails disproportionate difficulty" because the input does not say which of the two does (fork F4). This changed one contributor's test, the replacement with disproportion, whose expected reason had read "replacement is impossible or entails disproportionate difficulty" although a replacement was possible.
- **D3.** The two readings of F1 are carried by an answer constructor, not by an extra input, because an extra input would change every positional call of the consumer seat and of the contributor's tests. The Penal Code 5237 encoding (#124) uses the same shape for its readings.
- **D4.** The answer names both readings wherever the two periods differ, including where both say "within time" (for example six months after delivery), because the period the answer states differs.
- **D5.** Where the limitation answer names two readings, the consumer seat's remedy answer says `not actionable against respondent` only where the claim is barred on the reading applied (the longer reading since 2026-12-22; before, the shorter), and then it is barred on both readings; where it is in time on the reading applied it passes the remedy through, even if the other reading would bar it, and the limitation status says what each reading gives. This keeps the contributor's rule that a time-barred claim does not get "seller must refund". The words from "since 2026-12-22" were decided by Claude 2026-12-22, pending Meng's review.
- **D6.** Fork F4 is answered on reading A and the reading is stated in the reason of the answer, not by a second answer: reading B needs to know which of repair and replacement is disproportionate, and the one input does not say. Splitting it into two inputs would change every positional call of the consumer seat and of the contributor's tests (as in D3).

## Checks

Commands, run in this folder, once with each build named below as `L4` and the main release as `L4_MAIN` (always set, so that nothing is downloaded):

```
L4=<unstable l4> L4_MAIN=<main l4 1.7.119> L4_MAIN_TIMEOUT=0 bash ./check.sh
L4=<build of the next unstable> L4_MAIN=<main l4 1.7.119> L4_MAIN_TIMEOUT=0 bash ./check.sh
python3 -I <commons>/.claude/skills/encoding-a-subject/assets/srcrefs.py check --strict --refs ../../registers/source-bundle/tr-6502-tr.txt *.l4
```

Measured 2026-12-22, and again after the change of F1 (181 satisfied, where 171 were before it):

| Build | `l4 --version` | Result |
|---|---|---|
| main | `1.7.119 (main, 48f25ea, 2026-12-20)` | 6 modules; 0 errors; 181 satisfied (31 + 150); 0 failed; 0 refused; 0 warnings |
| unstable | `dev` (the file is dated 18 December) | the same counts; `check.sh` exit 0, every main column `same` |
| build of the next unstable | `dev` (the file is dated 22 December) | the same counts; `check.sh` exit 0, every main column `same` |

`srcrefs.py check --strict`: 84 src: lines, 8 runs, 9 locators, 0 problems.
At the start the contributor's claim was 5 modules, 31 assertions, 69 src: lines, 7 runs, 7 locators; it was reproduced on all three builds at the start.
The answers to 14 of the new questions were printed with `#EVAL` on the three builds and compared: identical.
The 8 answers with disproportion (4 for repair, 4 for replacement) and the two readings of Art. 12(2) were also printed and compared the same way: identical.
For the change of F1, 22 questions were printed with `#EVAL` on this folder as it was on main and as it is now, on the unstable build, and the three builds printed the same for the folder as it is now.
The 14 that changed all concern a second-hand sale with no contract term: in 7 the remedy answer changed from a refusal to the answer the rules give for the remedy asked, and in 7 only the order of the two readings changed.
The other 8 are identical; they include a new sale, a contract term, fraud, an invalid input and the answers for Art. 11(3).
The contributor's `checks.command` ran one binary twice (`L4=l4 L4_MAIN=l4`), which is not a comparison with the main release; `encoding.json` now says what was run.
No assertion is expected to fail.

## Open questions

For a Turkish consumer lawyer, or for whoever deposits the missing texts.

- **Q1 (F1).** In a second-hand sale where the contract sets no term, is the period one year (three) or two years (five)? The answers apply two years (five), on the contributor's advice, and name one year (three) as the other reading.
- **Q2 (F2).** Does the seller's disproportionate difficulty close a claim for repair or replacement against the producer or importer?
- **Q3 (F3).** Can rescission or price reduction be claimed from the producer or importer?
- **Q4.** What starts the seven and fourteen days of withdrawal? Arts. 18(1), 47(5) and 48(4) say "içinde" (within) with no starting event, and the encoding takes the start date as an input. It also counts the day of the start as day zero: a notice sent seven days after the start is in time (the contributor's instalment-sale assertion: start 1 May 2025, notice 8 May 2025, permitted). A notice dated before the start date is answered as a notice in time (decided by Claude 2026-12-22, pending Meng's review; see "Corrected after the contributor's second comment").
- **Q5.** Which goods are on the list of the regulation under Art. 58, and what are their maximum repair times? The regulation is not deposited.
- **Q6.** Art. 8: should the encoding decide whether a good is defective, or is the defect rightly an input?
- **Q7.** Art. 12(2) is subject to Art. 10(3) ("saklı olmak üzere"). What follows for a good sold with a label describing its defect? No input says so.
- **Q8.** Art. 47/A (direct sales): a report, not from a deposited text, gives them a 30-day withdrawal period; the text is not in the deposit. Should it be deposited and a channel added?
- **Q9.** Art. 48(3) gives its 30-day ceiling to "mal satışlarında" (sales of goods) other than goods made to the consumer's wishes. Does it reach a contract for goods and services together? The seller seat asks what the contract is for. For such a contract it answers from the promised period alone where the ceiling could not change the answer (a promise of 1 to 30 days, or goods made to order), and answers `depends: ...` where it could (no promise, or a promise over 30 days, and goods not made to order). It applies the ceiling to a sale of goods only, and not to services.
  Answered by the contributor in their comment on pull request #158 (2026-12-22): neither the Law nor the Regulation settles whether the ceiling reaches such a contract, and they would keep `depends` where the ceiling could change the result.
  The answers keep `depends`; see "Their reply on pull request #158 (2026-12-22)".
- **Q10.** The answer text for an excluded contract names "Distance Contracts Regulation withdrawal exemption (e.g. custom-made or perishable goods)". Art. 48(7) says only that a regulation sets the contracts outside scope; the examples are not in the deposit.
- **Q11 (F4).** Where only the repair (or only the replacement) would bring disproportionate difficulties for the seller, does Art. 11(3) close the other remedy as well? The contributor prefers that each remedy be tested alone, citing the drafting rationale of Art. 11, whose two examples, as a check reports them from a secondary page, each close one remedy and leave the other open (see fork F4); as reported, the examples point the way the contributor prefers. Does the rationale, read in the parliamentary document, mean that each remedy is tested alone? The answers still apply the reading that closes both together.
- **Q12.** An overdue repair or replacement (Art. 11(4)): the answer now lists the rights of Art. 11(1) that the same facts leave open, and not any other right (decided by Claude 2026-12-22, pending Meng's review; see "Corrected after the contributor's second comment"). The words give the consumer "diğer seçimlik haklarını" (the other elective rights) without naming them, and Art. 11(1)(c) and (ç) open repair and replacement only on their conditions. The seller's seat answer for Art. 56(3) is not changed (see "Open work pointed out by the contributor").

## Changes made on review (2026-12-22)

Commits on top of the contributor's commit, oldest first, each its own commit; each subject begins `tr/consumer-protection-6502-2013: `.

1. `when only repair or only replacement is unavailable, do not close the other (Article 11(1)(c), (ç), (3))`.
   Old answer: free repair where repair needs excessive expense, or replacement where none is possible, gave `remedy unavailable; consumer may switch to rescission or price reduction`, which closes the other of the two as well.
   New answer: `chosen remedy unavailable; the other elective rights remain open (Art. 11(1))` with the rights still open (a phone that costs too much to repair, with a replacement available, is now told that replacement is open). Disproportion keeps the old answer. Adds `tr-6502-tests-review.l4`.
2. `name the two readings of Article 12(2) in the answer for a second-hand sale whose contract sets no term`.
   Old answer: a used car 18 months after delivery, no contract term: `time-barred under Article 12` with period 1.
   New answer: both readings, A (period 1, time-barred) and B (period 2, within the period); the consumer seat's remedy answer says so.
   One contributor's test changed: second-hand residential immovable, three years, no contract term, from `within limitation period` 3 to the new answer, which holds `within limitation period` 3 and, for reading B, `within limitation period` 5.
3. `notes and encoding.json: coverage table, fork register, scope line, checks and the changes list`.
   Old: no coverage table or fork register; the scope listed Art. 8(1) as encoded; `checks.command` ran one binary twice; the notes gave an unsourced figure for goods on the Art. 58 list and mentioned consumer arbitration board ceilings and an article of a regulation, which no deposited text states.
   New: as above; the unsourced mentions are removed.

4. `state Article 11(3) as a fork and say in the answer which reading it applies`.
   Old: the rule's comment, the test comments and the notes stated as settled that a disproportionate repair or replacement leaves rescission and price reduction and no other right.
   New: fork F4 with the words for each reading, decision D6 and open question Q11; the reason of the disproportion answer ends with the reading applied (`Article 11(3): the reading the answer applies`); the description of the seat's input says that TRUE closes both.
   One contributor's test changed: the replacement test with disproportion in `tr-6502-tests.l4`, whose expected reason now ends with that sentence.
5. `notes: Article 48(6), intermediaries are jointly liable in two of the six cases`.
   Old: the coverage row said that intermediaries are liable in the cases (a) to (f) jointly with the seller or provider.
   New: jointly only in (a) and (d), where the words say "müteselsilen" (lines 166 and 178); the other five cases, (b), (c), (ç), (e) and (f), have no such word, and the list ends with one "sorumludur" (line 184). The row stays out-of-scope.
   Correction, 2026-12-22: the title above is the subject of that commit and is kept word for word, but it miscounts.
   Art. 48(6) has seven subclauses, (a), (b), (c), (ç), (d), (e) and (f) (lines 165-182), so the liability is joint in two of the seven, and the line above names the other five.
6. `notes: Article 47(4), say what the one input covers`.
   Old: the coverage row said that sentences 1 to 3 are encoded, the seller's duties being one input.
   New: the input covers the writing, the handwritten date and the signature; it does not cover giving a copy or supplying the good or service (lines 110-111); it joins the writing to the date and signature, which the words do not (line 107).
7. `name Article 18(2) in the withdrawal rule's reference and quote its first sentence`.
   Old: the coverage row said `encoded` for 18(2), and the rule's `@ref` named only 18(1), (3) and (4), with no quotation of lines 80-82.
   New: lines 80-81 (the first sentence) are quoted in the rule and its `@ref` reads Arts. 18(1)-(4); the srcrefs count goes from 82 to 84 src: lines (8 runs, 9 locators, 0 problems, both with and without `--strict`). Sentence 2 of 18(2) stays out-of-scope.
8. `notes: Article 11(4), the regulation's maximum repair time covers repair only`.
   Old: the coverage row said that a repair or replacement of a listed good follows the regulation's time.
   New: the words give the regulation's time to "ücretsiz onarım talebi" (line 59) alone; a replacement of a listed good keeps the 30 days. No rule changed: the encoding already applies 30 and 60 days to both.
9. `notes: Article 47(5), no separate input for a demand for payment`.
   Old: the coverage row said that no input records a demand for payment.
   New: no separate input does; the input `seller breached Art 47`, which takes 47(6), is where a seller's breach of the duties of the article is entered.
10. `name the two readings of Article 12(2) in the answer by what they say`.
    Old: the answer for a second-hand sale named the readings after the people who proposed them, and the consumer seat's refusal said "the default reading" and "the other reading"; none of that tells a consumer what the periods are.
    New: "one-year reading: ..." and "two-year reading: ...", each stating what it says about Article 12(1) and (2); the seat's refusal says "the one-year reading" and "the two-year reading". The tests name the two constants, not their text; the one assertion that holds the seat's refusal changed with it (1 failed before the change, 46 passed).
11. `say which condition applies in the answer that closes repair or replacement on Article 11(3)`.
    Old: with disproportion alone, a consumer who chose free repair read "excessive expense or disproportionate difficulty", and one who chose a replacement that was possible read "replacement is impossible or entails disproportionate difficulty".
    New: the reason names the conditions that apply (disproportion alone, or with excessive expense for repair, or with impossibility for replacement) and ends with the reading applied (fork F4). The 8 expected reasons in `tr-6502-tests-review.l4` and the contributor's test of a replacement with disproportion were changed first (8 failed and 1 failed on main before the change). Decision D2 is rewritten.
12. `notes: open question Q12, an overdue repair or replacement says any other right`.
    Old: nothing recorded that the deadline answer (the contributor's rule) says "any other elective right" where 11(1)(c) or (ç) closes the other remedy.
    New: open question Q12 says so for both arms. No rule changed.

13. `notes: checks, with the new answers printed on the three builds`.
    Old: the Checks section did not say that the answers with disproportion and the two readings of Art. 12(2) had been printed and compared on the three builds.
    New: it says so, and that they are identical. No rule, test or count changed.
14. `tests: correct the comment on the contributor's replacement test with disproportion`.
    Old: the comment above that assertion in `tr-6502-tests.l4` said that the first part of the reason is unchanged, which stopped being true with entry 11.
    New: it says that the constructor is unchanged, that the reason names only the condition that applies and ends with the reading of Article 11(3) applied. Comment only.
15. `name the two readings of Article 12(2) as the shorter and the longer reading`.
    Old: "one-year reading" and "two-year reading" (entry 10), which is wrong for a residential or holiday immovable, where the periods are three and five years.
    New: "shorter reading" and "longer reading" in the two constants and in the consumer seat's refusal. The assertion that holds the refusal changed first (1 failed, 46 passed on main before the change). The limitation status beside the refusal gives the figures.
16. `comments: describe the readings and examples by what they say`.
    Old: some comment lines in the .l4 files named who proposed a reading or when a test was added.
    New: they say what the reading or the example is. Comment lines only: with every `--` comment line deleted, each of the six .l4 files is identical before and after.
17. `notes: fork F4, name the case where the readings agree because the other remedy is already closed`.
    Old: F4 said the readings agree where neither remedy is disproportionate or both are.
    New: it also names the case where the other remedy is already closed by Art. 11(1)(c) or (ç). No rule, test or count changed.
18. `notes: say what each reading and point is, not who raised it`.
    Old: the notes labelled some readings and changes by who raised them or by when they were made.
    New: they say what the reading or the point is; the coverage row and open question for direct sales (47/A) say that the report does not come from a deposited text. Nothing in a rule, a test or an assertion count changed.

## Corrected after the contributor's second comment

On 2026-12-22 the contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), commented on this encoding.
Commons has not checked that account, and does not claim that the contributor approves these files.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.
The points of that comment that rest on the deposited words alone, or that show a slip of ours, are corrected here, one entry each.
The points that need more work are listed under "Open work pointed out by the contributor"; the others are not applied here.

### The thirty-day ceiling of Art. 48(3) was applied to every contract except one for goods made to order

- Before: every distance contract except one for goods made to the consumer's wishes (the input `custom-made good`) was held to its promised period, or to 30 days if the promise was longer or absent.
  A contract for goods made to the consumer's wishes was held to its promised period alone, and to no limit if there was no promise.
  A contract for services with a promised 40 days, 35 days after the order, was answered `governing delivery deadline exceeded; consumer may terminate (Art. 48(3))` OF 30, 5.
- Now: a sale of goods that are not made to order is held to the promised period or 30 days, whichever is shorter (as before); a sale of goods made to the consumer's wishes, and a contract for services only, are held to the promised period alone.
  The same contract for services is now answered `within governing delivery deadline (Art. 48(3))` OF 40, 5, and exceeded only from day 41.
  A contract for services with no promised period is answered `no promised period and no ceiling: a contract for services has nothing to measure delivery against (Art. 48(3))`.
  A contract for goods and services together is answered from its promised period alone where the ceiling could not change the answer: a promise of 1 to 30 days (the limit is the promise on either reading), or goods made to the consumer's wishes (the ceiling does not reach them on either reading).
  Where the two readings can part, that is with no promise or a promise over 30 days and goods not made to order, it is answered `depends: Article 48(3) does not say whether its 30-day ceiling reaches a contract for goods and services together`.
  That includes a promise of 40 days with delivery on day 30 or day 41, where the outcome is the same on both readings but the limit and the days late are not.
- The words that decide it (deposit lines 145-146): "mal satışlarında bu süre her hâlükârda otuz günü geçemez" (in sales of goods that period never exceeds thirty days), after "Tüketicinin isteği veya kişisel ihtiyaçları doğrultusunda hazırlanan mallara ilişkin sözleşmeler haricinde" (apart from contracts for goods made to the consumer's wishes or needs).
  Lines 143-144 give the period for every distance contract: the promised one ("taahhüt edilen süre içinde").
  The words say nothing of whether the ceiling reaches a contract for goods and services together; they do bind that contract to its promised period, which is why a promise of 1 to 30 days answers it.
- Who wrote it: the rule, the input and the answers for this article were in the contributor's first commit (`3dbb212a3`), which applied the ceiling to every contract except one for goods made to order.
  Commons' review recorded the question as open question Q9 and left the rule as it was.
- Pointed out by the contributor: yes, in the comment of 2026-12-22 ("the 30-day performance ceiling in Art. 48(3) applies specifically to sales of goods"), after Q9 had asked the same.
- The exception for goods made to order was already encoded (the input `custom-made good`) and is kept; it is now read for a sale of goods and for a contract for goods and services together, and ignored for services only, because the exception in the words is about goods.

Signature change of the exported question `check seller compliance under Law 6502`: the first input is new, `what the contract is for` (a `Distance contract subject`: `sale of goods`, `services only` or `goods and services in one contract`); the question now takes 10 inputs, not 9.
A caller that still passes 9 inputs gets a compiler error (code `check/wrong-argument-count`: the question expects 10 and was given 9; the wording differs between builds), not a wrong answer.
A caller that sends named inputs through `l4 batch` and leaves out `what the contract is for` gets `Missing required field 'what the contract is for' in JSON object` and exit status 1, also an error and not a wrong answer.
Files changed with it: `tr-6502-domain.l4` (the type, the field `what the distance contract is for` of `Distance delivery facts`, two answers), `tr-6502-rules.l4` (`Article 48(3): check distance sale delivery deadline`), `tr-6502-seat-seller.l4` (the new input and its description, and the descriptions of `custom-made good` and `promised delivery days`), `tr-6502-tests.l4` (the three calls of the rule and the two calls of the question in the contributor's tests, each with `sale of goods` added; no expected value changed), `tr-6502-tests-review.l4` (47 assertions added), this file and `encoding.json`.
The row for this encoding in `subjects/README.md` names no input, and `encoding.json` names none; neither needed a change.

Choices of ours, assumed, not ruled:

- The wording of the input, of its three values and of the two new answers.
- Placing the new input first, ahead of `custom-made good`.
- Asking for the subject as three values and not as a yes or no, so that a mixed contract is not forced to be goods or services.
- For services with no promised period, an answer that says there is nothing to measure, and not a figure.
- Leaving the case of goods with no promised period as it was (held to 30 days), since the corrected point is about services.
- For a contract for goods and services together, answering from the promised period alone where a promise of 1 to 30 days or goods made to order mean the ceiling cannot change the answer, and `depends` elsewhere, including where the outcome is the same but the limit and the days late differ (a promise of 40 days, delivery on day 30 or day 41).
- Reading `custom-made good`, for a contract for goods and services together, as saying that the goods in it are made to order.
  The words do not say whether the exception for such goods reaches a contract that also has services; the promise alone answers on either reading (if the ceiling reaches such a contract the exception removes it, and if it does not there is none), and with no promise the answer is the one for made-to-order goods, `exempt from 30-day cap (...)`.

### An overdue repair or replacement said "any other elective right" (open question Q12)

- Before: where the repair or replacement that was chosen was not made within the maximum period of Art. 11(4), the answer was `deadline exceeded; consumer is free to switch to any other elective right (Art. 11(4))` OF 30, with no list.
  A consumer whose repair was overdue was told the same where no replacement was possible, and one whose replacement was overdue where repair would need excessive expense.
- Now: the answer is `deadline exceeded; consumer is free to switch to the other elective rights that remain open (Art. 11(4))` OF 30, followed by the list of the rights of Art. 11(1) that the same facts leave open against the seller, without the one that was chosen.
  After an overdue repair the list is rescission and price reduction, and replacement if one is possible.
  After an overdue replacement the list is rescission and price reduction, and repair if it would not need excessive expense.
  A remedy that Art. 11(1)(c) or (ç) closes is answered as before.
- The words that decide it (deposit lines 60-61): "Aksi hâlde tüketici diğer seçimlik haklarını kullanmakta serbesttir" (otherwise the consumer is free to use the other elective rights), read with the conditions of lines 41-43: repair "Aşırı bir masraf gerektirmediği takdirde" (if it needs no excessive expense) and replacement "İmkân varsa" (if it is possible).
- Who wrote it: the answer and both arms of the rule were in the contributor's first commit (`3dbb212a3`).
  Commons' review recorded the question as open question Q12 (commit `8792c9d2d`) and left the rule as it was.
- Pointed out by the contributor: yes, in the comment of 2026-12-22 (only "remedies that remain feasible should be listed as open"), after Q12 had asked the same.
- The seller's seat has the same wording for an exceeded repair period in Art. 56(3) and is not changed; see "Open work pointed out by the contributor".
- No exported question changed its inputs.
  The answer type `Remedy answer` has a renamed answer with a second field, which the consumer's seat passes on in `remedy status`.
  The only callers that name the answer are two assertions of the contributor's tests (`tr-6502-tests.l4`, the overdue repairs of a movable and of an immovable), which now name the new answer and the list; no other file in the repository names it.
- Files changed: `tr-6502-domain.l4` (the answer), `tr-6502-rules.l4` (two helpers, `Article 11(4): elective rights open after an overdue repair` and `... after an overdue replacement`, and the two deadline arms), `tr-6502-tests.l4` (two assertions), `tr-6502-tests-review.l4` (19 assertions added), this file and `encoding.json`.

Choices of ours, decided by Claude 2026-12-22, pending Meng's review:

- The new name of the answer, "the other elective rights that remain open", for "any other elective right", and the name of the new field, which follows the sibling answer `chosen remedy unavailable; the other elective rights remain open (Art. 11(1))`.
- The list leaves out the remedy that was chosen.
- The list holds what is open against the seller, as for the sibling answer, though the demand may have been made to the manufacturer or importer.

### A withdrawal notice dated before the start date was refused as invalid

- Before: where the notice date was earlier than the withdrawal period start date that the caller enters, the answer was `invalid chronology: notice date precedes period start`, for an instalment sale, an off-premises contract and a distance contract alike.
  With the start 1 May 2025 and the notice 28 April 2025, a consumer who had been informed got that answer, and not a permission or an expiry.
- Now: such a notice is answered like any other notice that is not after the end of the period: `withdrawal permitted without reason or penalty`, naming the last day counted from the start date (7 days for an instalment sale, 14 days for an off-premises or distance contract, and one year after the 14 days where the consumer was not informed, or, for an off-premises contract, the seller breached the duties of Art. 47).
  The arms that follow the date test are unchanged and still apply to such a notice: the extension to one year after the 14 days, the exemption of Art. 47(7) or 48(7), and the three bars of an instalment sale (a good used beyond ordinary inspection and a service begun with the consumer's consent, Art. 18(3), and financial leasing where the consumer found the seller, Art. 18(4)).
  The exemption and the three bars are still answered `withdrawal barred by statutory exception`.
  The answer `invalid chronology: notice date precedes period start` no longer exists.
- What the words say: Arts. 18(1), 47(5) and 48(4) give seven or fourteen days "içinde" (within), with no starting event and no rule on a notice sent earlier, and a notice sent within the period suffices (lines 78-81, 114-116, 148-150).
  No deposited word refuses a notice sent before the period starts, or calls it late.
  The contributor cites Art. 9(2) of the Distance Contracts Regulation for withdrawal between the conclusion of the contract and delivery; that regulation is not deposited here.
- Who wrote it: the guard and the answer were in the contributor's first commit (`3dbb212a3`).
  Commons' review did not change them, and no assertion in either test file held the refusal.
- Pointed out by the contributor: yes, in the comment of 2026-12-22 (that "withdrawal before delivery is rejected as invalid").
  The rule has no delivery date; it compared the notice date with the start date that the caller enters.
- The answer for the period was decided by Claude 2026-12-22, pending Meng's review: the notice is in time, and the last day named is still the end of the period counted from the start date, as for a notice sent on that date.
  The cost is that a start date entered later than the notice by mistake is no longer caught; the caller counts the start date (open question Q4).
- No input and no exported question changed.
  The answer type `Withdrawal answer` lost its first answer; no test, seat rule or other file in the repository named it, and the seat passes `withdrawal status` on unchanged.
- Files changed: `tr-6502-rules.l4` (the guard, and the indentation of the arms under it), `tr-6502-domain.l4` (the answer), `tr-6502-seat.l4` (the description of `withdrawal notice date`), `tr-6502-tests-review.l4` (27 assertions added, 9 of them for the arms that follow the date test), this file and `encoding.json`.

Choices of ours, decided by Claude 2026-12-22, pending Meng's review:

- That a notice dated before the start date is in time, and the last day it names.
- Removing the answer `invalid chronology: notice date precedes period start`, and not keeping it unused.
- The sentence added to the description of `withdrawal notice date`.

### The subclauses of Art. 48(6) were counted as six

- Before: the entry of the list of changes numbered 5 was titled "two of the six cases", which is the subject of the commit that made the change (`331f1a0a2`).
  The body of the entry named five other cases besides (a) and (d), so the entry did not agree with itself.
- Now: the entry keeps the subject as it was written and says next to it that Art. 48(6) has seven subclauses, so the liability is joint in two of seven.
- The words that decide it: the deposit has seven lines in lines 165-182 that begin with a letter and a bracket, (a), (b), (c), (ç), (d), (e) and (f), where ç follows c in the Turkish alphabet.
- Who wrote it: Commons' review, in that commit.
  The coverage row for Art. 48(6), which says "(a) to (f)", is Commons' too (commits `391d3dc61` and `331f1a0a2`); it is right in the Turkish alphabet, where ç follows c, and gave no count.
- Pointed out by the contributor: yes, in the comment of 2026-12-22 (Art. 48(6) "lists seven subclauses (including Turkish ç)").
- Only this file changed; no rule, test or count changed.

## Readings after the contributor's second comment

The contributor's comment of 2026-12-22 on pull request #123 also bears on two forks of the register.
The contributor commented on the points listed here; nobody has reviewed the encoding as a whole, and it is not legal advice.
For F1 the reading the answers apply changed; for F4 only the register and the open question changed.

### The longer reading of Art. 12(2) is now the one applied to a second-hand sale with no contract term (fork F1)

- Before: where the contract of a second-hand sale set no term, the answer named two readings and applied the shorter, one year (three for a residential or holiday immovable), with the longer, two years (five), beside it.
  A used movable good 18 months after delivery was answered `answer depends on how Article 12(2) is read for a second-hand sale (two readings; neither is settled here)` with the shorter reading barred (period 1) and the longer in time (period 2), and the consumer seat refused the remedy: `not actionable against respondent` OF "defective-good claim is time-barred under Article 12 on the shorter reading of Article 12(2) for a second-hand sale; on the longer reading it is not (see the limitation status)".
- Now: the answer has the same shape and applies the longer reading, with the shorter beside it.
  The same good is answered with the longer reading in time (period 2) and the shorter barred (period 1), and the consumer seat passes the remedy through, here `remedy enforceable against respondent` OF "seller must refund the full price paid immediately (Article 11(5))" for a demand for rescission.
  The seat refuses only where the claim is barred on the longer reading, and then it is barred on both: `not actionable against respondent` OF "defective-good claim is time-barred under Article 12 on both readings of Article 12(2) for a second-hand sale".
  The limitation status in the same summary still names both readings, the one applied first, and what each gives.
  Examples for a second-hand movable good with no term: half a year, a year, 18 months and two years after delivery are in time on the longer reading, and two and a half years is barred on both.
  For a residential or holiday immovable, five years after delivery is in time on the longer reading and barred on the shorter, and six years is barred on both.
- The words: deposit lines 72-73 (fork F1); the words allow both readings, so the choice is the one made on the contributor's advice and is not forced by them.
- Who wrote it: the contributor's first commit (`3dbb212a3`) took the one-year and three-year figures as the period of a second-hand sale and had no other reading.
  Commons' review added the longer reading and the answer that names both, with the shorter reading as the one applied (commit `766280d75`).
- Pointed out by the contributor: yes, in their comment on pull request #123, 2026-12-22 (point 3: to make the longer reading the default and keep the shorter recorded as the alternative).
- Their other point on the same article, that limitation is a defence the respondent must raise (Art. 161 of the Code of Obligations), is not part of this change; see "Open work pointed out by the contributor".
- Callers: no input and no exported question changed its inputs, and the answer type and its constructor are unchanged.
  A caller that reads the fields `reading applied` or `answer on the reading applied` and expects the shorter reading now gets the longer one, and one that matches the two answers by their order sees them swapped; neither gets an error.
  No file of the repository outside this folder names the answer (a search on 2026-12-22 found none); inside it, the rules and the consumer seat build and match it, and the two test files name it.
  A caller of the exported question that read `remedy status` as a refusal for a claim between the shorter and the longer period now gets the remedy.
- Files changed: `tr-6502-rules.l4` (the two constants swapped their texts and the two calls of the check on one reading swapped their flags), `tr-6502-seat.l4` (the refusal, and the descriptions of two inputs), `tr-6502-tests.l4` (one assertion and its comment), `tr-6502-tests-review.l4` (nine assertions swapped, one changed, ten added), this file and `encoding.json`.
  The assertions were changed first and failed on the previous rules (19 in `tr-6502-tests-review.l4` and 1 in `tr-6502-tests.l4`); the counts are now 181 (31 and 150).

Choices of ours, decided by Claude 2026-12-22, pending Meng's review:

- Passing through a claim that is barred on the shorter reading alone, without a note in the remedy answer itself; the note is the limitation status beside it.
- Keeping the names of the two constants (`reading applied by default`, `the other reading`), of the answer and of its fields, so that no caller changes its call.
- Dropping the refusal for a claim "barred on the reading applied only", which cannot arise now that the reading applied is the longer period.
- Keeping the labels A and B of the register as they were, so that A is the shorter reading and B the longer.

### The contributor's view on Art. 11(3) and the drafting rationale (fork F4)

- Before: fork F4 recorded both readings and applied reading A (disproportion of repair or replacement closes both), with no source from the contributor.
- Now: the register records the contributor's view, that each remedy be tested alone (reading B), with the source they give and what a check reports of the rationale as printed on a secondary page; open question Q11 asks whether the rationale, read in the parliamentary document, means that each remedy is tested alone.
  No answer, input, rule or test changed, and the default stays reading A (decision D6).
- What is recorded is the contributor's view and their source ("TBMM Bill Rationale, p. 16", as they write it); we have not read the parliamentary document, and "p. 16" is unchecked.
- Who wrote it: Commons' review made F4 a fork and recorded reading A as the default (commit `39dc4a82b`); the rule that closes both was in the contributor's first commit.
- Pointed out by the contributor: yes, in their comment on pull request #123, 2026-12-22 (point 2).
- Only this file changed for F4.

### Their reply on pull request #168 (2026-12-22)

They say they are happy with the change to fork F1 in this pull request.
We have not read the sources they give, and nothing in the rules or the tests changed for this reply: this entry records what they say.

- **Fork F1 and Q1 (Art. 12(2)).**
  They would apply two years for movable goods and five years for residential or holiday immovables where a second-hand consumer sale sets no limitation period, so Reading B as the default and Reading A as the alternative, as in this pull request.
  Their reasoning: Art. 12(1) supplies the general period, including for second-hand sales; Art. 12(2) lets the parties shorten it by agreement to not less than one and three years ("az olamaz"); and Art. 7(1) of Directive 1999/44/EC let Member States allow the parties to a second-hand sale to agree a shorter period of not less than one year, and did not shorten the period by itself.
  Sources they give: Ahmet Türkmen, pp. 3404-3405, especially nn. 41-43 (https://dergipark.org.tr/tr/download/article-file/756170#page=16), where footnote 43 records the competing interpretation; Baki İlkay Engin, Sorumluluk Hukuku Sempozyumu (2022), pp. 93-116, especially pp. 109 and 111-113 (https://avesis.istanbul.edu.tr/yayin/bb40f135-0321-414b-9c69-fe2fefe0a318/sorumluluk-hukuku-sempozyumu/document.pdf#page=18), which names the authors of the opposing view at p. 111, n. 36; and the Ministry of Justice, Tüketici Hukukunda Uzman Arabuluculuk (2021), chapter 3, printed pp. 38-39 (https://adb.adalet.gov.tr/Resimler/SayfaDokuman/1832021210432T%C3%BCketici.pdf#page=56), which does not discuss a contract that is silent.
  They qualify their earlier citation of Atamer and Baş (https://www.ius.uzh.ch/dam/jcr:ef136309-543b-43b9-9fae-73dbf1c5a14a/Atamer_Bas.pdf): the final paragraph of p. 60 on contractual shortening concerns the Directive, and their account of Turkish law at p. 28, n. 21 and p. 60 uses the shorter period, so they rely primarily on Türkmen and Engin for Reading B.
  Their example, which the consumer seat is consistent with: a claim about a second-hand movable good made 18 months after delivery, with no agreed limitation period, passes the limitation check on Reading B, and the answer still shows the different result on Reading A.
  Whether the respondent has raised the limitation defence stays open, as recorded.
- **Fork F4 and Q11 (Art. 11(3)).**
  They favour Reading B: each remedy is assessed separately, so a disproportionate repair does not by itself exclude replacement, and a disproportionate replacement does not by itself exclude repair, subject in each case to the other statutory conditions.
  The official source is TBMM, 24th Legislative Term, 3rd Legislative Year, Bill No. 1/787, Sıra Sayısı 490, pp. 18-19 (https://cdn.tbmm.gov.tr/KKBSPublicFile/D24/Y3/T1/DosyaKomisyonRaporunuVerdi/39d9de20-a44a-4c98-8e04-df863c3d37ba.pdf#page=18); they say this corrects the page reference of their earlier comment.
  They say the explanation of the third paragraph of Art. 11 begins on p. 18 (a consumer may not insist on repair where repair would be much more expensive than replacement) and gives two examples on p. 19: where the threads of a purchased screw are defective, replacing the screw is more appropriate than repairing it; where one screw of a washing machine is defective, a demand for another machine would meet the defence of disproportionality, and the appropriate solution is to replace the screw, which in substance repairs the machine.
  They read the examples as working in opposite directions, one remedy remaining available in each while the other is disproportionate, and say that Atamer and Baş, p. 39, illustrate the same distinction with a defective screw and a computer with a defective key.
  For services, they say the rationale of Art. 15(2) (p. 20 of the same document) is more explicit, and that the same page says Art. 15 was drafted in parallel with Art. 11; they treat it as supporting material only.
  They understand the single-input constraint recorded in D6 and would keep the change to two separate inputs as follow-up work; when those inputs are introduced, the lists of remaining remedies under Art. 11(4) should take them into account.
  Not changed here: the default of F4 stays reading A (decision D6) and Q11 stays open; the inputs are a follow-up, not part of this pull request.

### Their reply on pull request #158 (2026-12-22)

This records the contributor's comment on pull request #158, which concerns the thirty-day ceiling of Art. 48(3).
They say they agree with the distinction between sales of goods and contracts for services only, and that they see no correction needed to it.
We have not read the sources they give, and nothing in the rules or the tests changed for this reply: this entry records what they say.

- **Q9 (Art. 48(3) and a contract for goods and services together).**
  They say that neither the Law nor the Regulation expressly settles whether the ceiling reaches such a contract.
  They would keep the answer `depends` where the ceiling could change the result: no promised period, or a promise over 30 days, and goods not made to the consumer's wishes.
  They agree with the three outcomes the answers now give: for a promise of 1 to 30 days the promise governs on either reading; where the goods fall within the exception for goods made to order the ceiling does not change the result; the other mixed contracts stay `depends`.
  Q9 is marked as answered by them, and the answer is kept as `depends`.
- **Contracts for services only.**
  They read Art. 48(3) as requiring performance within the promised period and as attaching the mandatory 30-day ceiling to "mal satışlarında" (sales of goods), subject to the exception for goods prepared to the consumer's wishes or personal needs.
  They say that Art. 16(1) of the Distance Contracts Regulation follows the same approach (https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.20237.htm).
  For leaving a contract for services only outside the ceiling they also cite Özge Uzun Kazmacı, p. 2810 (https://dergipark.org.tr/tr/download/article-file/373445#page=20), and Mehmet Doğar, p. 424, n. 35 (https://doi.org/10.51120/neuhfd.2022.50).
  The Regulation is not deposited.
- **Mixed contracts in the Regulation.**
  They say that Art. 9(5) of the Regulation applies the rules on withdrawal for goods to a contract that combines delivery of goods and performance of services, that its wording concerns withdrawal, and that Art. 16 has no equivalent provision for the performance deadline.
- **Comparison with Directive 2011/83/EU.**
  They say that Art. 2(5) of the Directive (https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011L0083) expressly includes mixed contracts in its definition of a sales contract, and that section 1.4 of the Commission's guidance (https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A52021XC1229%2804%29#page=9) classifies such contracts by their main purpose.
  They say that the Turkish provisions do not reproduce that general definition, and that the delivery rule of Art. 18(1) of the Directive also differs, because the parties may agree another delivery time.
- **Their view on mixed contracts.**
  They say there is a good argument for applying the Turkish ceiling to the delivery of ordinary goods where the transaction is in substance a sale with an ancillary service.
  They would be more cautious where the transaction is primarily for a service and goods are supplied incidentally, and they say that a contract containing both elements is not enough by itself to decide the point.
  The encoding asks for the three values (a sale of goods, services only, or goods and services in one contract) and has no input for the main purpose of the contract.
  Where the ceiling could change the answer, it answers `depends`.
  Nothing changed for this view, and they say that they agree with the implementation given the current inputs.
- **Art. 90 of the Code of Obligations (Law No. 6098) and a contract with no promised period.**
  They say that the absence of a deadline under Art. 48(3) does not mean that performance is never due, and that this holds for contracts with no promised period, those for services only included.
  Their reason is Art. 90: an obligation falls due immediately unless the parties have agreed on a time or one follows from the nature of the legal relationship.
  For a contract for services only with no promised period, the answer still reads `no promised period and no ceiling: a contract for services has nothing to measure delivery against (Art. 48(3))`.
  We did not change that wording.
  Their Art. 90 point bears on it: the wording speaks of the ceiling of Art. 48(3) and says nothing of Art. 90.
  We ask nothing new of them on it; this entry records it.
  Nothing else in the answers for a missing promise changed, including the 30 days for a sale of goods.

## Open work pointed out by the contributor

These points come from the comment of 2026-12-22 by the contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), except where a point says that it is Commons' own.
None of them is built.
Most of the sources they name are not in the deposit; the points are listed so that the work is not lost.

- Two inputs for disproportion: the contributor suggests asking separately whether repair and whether replacement would bring disproportionate difficulty, and it would change the inputs of the exported question `check consumer rights under Law 6502`.
- Limitation as a defence: the contributor points out that the respondent must raise limitation (Art. 161 of the Code of Obligations, not deposited here), so the seat should say that a defence is available and not that the claim is barred; the seat's refusal and the answer names still say "time-barred".
- Liability after a failed repair: the contributor points out that, after a failed repair or an exceeded repair period, the importer or producer can also be jointly liable (Art. 56(3), which is deposited, and a warranty regulation and three court decisions, which are not); the seller's question does not ask who the claim is against.
- A fresh 14 days after late information: the contributor points out that where prior information is omitted and supplied later, a new 14-day period runs from then; the encoding has no input for the date the information was given, and it applies the one-year limit of the deposited words only.
- The seller's seat after an exceeded repair period (Commons' own observation, from the contributor's point about Art. 11(4)): Art. 56(3) uses the same words for the other elective rights, and the seller's answer `consumer may switch to any other Art. 11 elective right; seller cannot refuse (Art. 56(3))` (`tr-6502-rules.l4`, line 375, and `tr-6502-domain.l4`, line 156, when this was written) still says "any other" and lists nothing, because the exported question `check seller compliance under Law 6502` has no input for whether a replacement is possible or whether repair would need excessive expense; not built, decided by Claude 2026-12-22, pending Meng's review.
- Direct sales: the contributor points out that Art. 47/A(5) gives a consumer who buys through a direct-selling system 30 days to withdraw; Art. 47/A is not deposited, open question Q8 already reports the figure, and the encoding has no channel for it.

## Before trusting this encoding

- Nobody has reviewed this encoding or the review as a whole (HG1 not sought).
- The regulations the articles refer to (after-sales services, distance contracts, off-premises contracts) are not deposited; the exemptions and lists they set are inputs, not encoded.
- The business days, the years since delivery and the date the withdrawal period starts are counted by the caller.
