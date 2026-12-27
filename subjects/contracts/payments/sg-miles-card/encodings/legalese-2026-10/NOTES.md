# NOTES — sg-miles-card, row `legalese-2026-10`

**Split into law modules and seat files on 25 December 2026.** `cards-law.l4` now holds the rules, with no `@export`; `cards.l4` keeps the 1 question with their names, inputs, `@desc` and answer types, each a one-line call to the law modules. The exported rules are named `the law on: …` in the law modules. Assertion results are unchanged.

Written 2026-10-21 by one model agent in one session.
Revised 2026-10-22 by a second session, which added one document and changed the Standard Chartered Smart modules (section 8).
Revised 2026-12-05 by a third session, which brought the row up to new editions of five documents (section 9).
Nothing here has been reviewed by a person (`encoding.json` says `draft`, with `not_reviewed`).
The sentences below say what was checked and how; where a statement could not be checked it says so.

## Seat

The cardholder: the person who holds the cards and asks what a purchase earns.

## 0. What this row is

A second encoding row of the subject, beside `legalese` (2026-09-21), which is left as it was.
The earlier row has fourteen modules over ten documents.
This row has twenty-two files over 30 documents, and adds the Standard Chartered Smart, Trust Freedom, UOB Preferred Visa, UOB Visa Signature, UOB PRVI Miles, UOB Lady's Savings Account Rewards and Citi PremierMiles terms that the earlier row did not hold.

**Row name.** `legalese-2026-10` is the name this run gave it. Assumed, not ruled.
**Base.** `origin/main` of this repository at `6f3153f94`. Both predecessor pull requests (the sources-by-link change and its l4-ide counterpart) were already merged, so nothing here sits on an unmerged branch.
**Seat.** The cardholder: the person who holds the cards and asks what a purchase earns.
**Target compiler.** On 2026-10-21 the modules were checked on `unstable` only.
`l4 --version` printed `dev`; the binary was `~/.cabal/bin/l4`, built 2026-10-20 19:20, and the l4-ide checkout it was assumed to come from was `origin/unstable` at `d52683bc4` (the binary's provenance was not verified).
The default target for this repository is `main`.
On 2026-10-22 `check.sh` was run with that default: every module had the same four counts on the `main` build as on the `unstable` binary (`fetch-main-l4.sh` fetched build 99, `1.6.99 (main, 6cc2c91, 2026-10-21)`).
The `unstable` binary that day was `~/.cabal/bin/l4`, a symlink into the cabal store dated 2026-10-21 23:01 (local time), with `l4 --version` printing `dev`; its date differs from that of the build named for 2026-10-21, and its provenance was not verified.

## 1. The documents

30 documents, each pinned in `registers/source-bundle.json` by URL and sha256, none vendored.
`source/fetch.sh` re-fetches all 30 and refuses any digest mismatch; run 2026-10-21 (28 documents) and again 2026-10-22 (29, after the PDF was added) it reported `ok` for every one and exited 0.
On 2026-12-05 it reported five of the 29 changed (section 9); after the re-pinning, with the earlier Trust page added, it reported `ok` for all 30.
Six are held by the digest of the clause text between two marker lines, because a page's bytes can change from one request to the next: the Standard Chartered Smart promotion terms (web page) and retail exclusions, two Trust Bank pages, the HeyMax article, and a web archive capture of an earlier Trust page.
The Standard Chartered Smart promotion terms are held twice, as that web page and as a PDF headed 'Version 13 November 2025'.
They differ in the EV-charging footnote and in one row of the cl.7 table (fork `F-sc-ev`; `registers/source-bundle.json` says where).

Roles in the bundle: 19 `current` issuer terms, 7 `guidance` (FAQs, and the HeyMax article), 3 `historical` (the PAssion terms of 2025, the Standard Chartered Smart terms of August 2024, and the Trust Freedom Miles page of 21 October 2026), 1 `instrument` (the DBS Rewards Programme terms).
Five documents fetched during the work are not in the bundle: the Citi ThankYou Rewards terms (16 December), the HSBC Everyday+ Rewards Programme terms, the PRVI foreign-currency campaign terms (expired 30 June 2026), the Trust credit cards landing page, and a second copy of the Standard Chartered Smart promotion terms marked INTERNAL.
The Version 13 November 2025 PDF of those terms was added to the bundle on 2026-10-22; whether it is the copy marked INTERNAL in that list was not established, and both Standard Chartered PDFs held carry an INTERNAL header.
The working session left them out as not needed for an earn rule; that judgment was not re-checked in this write-up, so treat them as candidates if a gap shows.

**Added at the owner's instruction:** `heymax-trust-welcome-bonus-tnc` (help.heymax.ai).
It is not an issuer document, and its own cl.7.2 says Trust Bank's terms govern eligibility and Qualified spend.
No other non-issuer source is held: no blog and no card-maximiser page.

**Finding.** Citi PremierMiles earn terms *are* held: the Cardmember's Agreement, Program Terms and Conditions cl.3.1, gives 1.2 Citi Miles per S$1 locally and 2.2 overseas.
The earlier row held no PremierMiles terms; the agreement does state them.

## 2. The modules

| file | document set | what it encodes |
| --- | --- | --- |
| `cards-domain.l4`, `earn-kernel.l4`, `fixtures.l4` | none | the shared ontology (22 cards, purchases, holders, months, the `Earn answer` record), rounding and bracketing helpers, test fixtures |
| `dbs-yuu.l4` | DBS yuu Card terms | Base 1 / 0.5, cl.7(a) and (b) Bonus, the S$800 and four-merchant floor, the 28,800-point cap, Appendix 1 carve-outs |
| `dbs-rewards.l4`, `dbs-womans.l4` | DBS Rewards Programme, Woman's Card | exclusions; online Bonus, 9X/7X, S$1,000 cap |
| `posb-passion.l4` | PAssion terms of 29 April 2026 | 3X Base, Tier 1 and Tier 2 bonus, caps, Participating Stores, promotion to 31 December 2026 |
| `citi-exclusions.l4`, `citi-10x.l4`, `citi-visa-wind-down.l4`, `citi-premiermiles.l4` | Citi exclusion list, 10X terms and FAQ, Visa FAQ, PremierMiles agreement | exclusions; two limbs of the bonus; the Visa wind-down; the flat rate |
| `hsbc-revolution.l4` | Revolution terms of 1 April 2026 and FAQ | whitelist, contactless-or-online gate, 9 bonus points, 9,000 cap |
| `uob-ladys.l4`, `uob-ladys-savings.l4` | Lady's Cards terms, Lady's Savings Account Rewards | two elected categories, 9X Bonus UNI$, the savings uplift |
| `uob-preferred-visa.l4`, `uob-visa-signature.l4`, `uob-prvi.l4` | UOB Ver 3.0, Ver 2.1, Ver 3.6 | the pots, hurdles, local and overseas rates, travel partner rates |
| `sc-exclusions.l4`, `sc-smart.l4` | Standard Chartered exclusions and Smart promotion (web page and PDF) | the 0.5% / 8% / 10% tiers by statement-month spend; the EV-charging window to 31 December 2026; the exclusions, including recurring payments |
| `trust-freedom-miles.l4`, `trust-spend-and-get.l4` | Trust page, redemption terms, Spend & Get, HeyMax | 1.3 Trust Miles per S$1 awarded per S$5; the welcome-bonus tiers as lumps on crossing |
| `cards.l4` | none | the composer: one call asks all twelve programmes what a purchase earns |

Every module's header names its document, the clauses it reads, and its numbered forks.
Every answer is a floor, a ceiling, the conditions it depends on, the pot it draws on, and the clause it rests on.
Miles are `NOTHING` where no held document converts the unit (HSBC points, Citi ThankYou points, Standard Chartered points); that is not zero miles.

## 3. Forks

31, in `registers/fork-register.json`; it validates against `registers/external-modifications.json` and `registers/source-bundle.json` with the pipeline's register validator, run 2026-10-21, again 2026-10-22 and again 2026-12-05 after each revision (all three: ok each time).
27 were written after the modules, from the module headers, by the agent that wrote the modules; `F-sc-recurring` was added, and `F-sc-ev` revised, on 2026-10-22; three more were added on 2026-12-05.
Most are floor/ceiling forks: the module returns both ends and names `A reading of the text is open (see the fork register)` rather than taking a reading.
The ones that matter most for a reader:

- `F-yuu-stack`: cl.7(a) and cl.7(b) add (10.08 mpd) or the second replaces the first (7.56).
- `F-uob-per-five`: UNI$ "per S$5" in whole blocks or pro rata.
- `F-singtel-base`, `F-bill-payments`: whether a Singtel or other bill paid straight on the card is a "bill payment".
- `F-trust-tier-additivity`: **a flagged conflict, not a choice.** The Trust product page held on 21 October printed three Max Miles figures joined by OR (20,000; 50,000; 100,000, which sum to 170,000) without saying whether they accumulate. HeyMax cl.3.1 prints codes of 20,000, a further 30,000 and a further 50,000, capped at 100,000. Each tier is encoded as a lump on crossing: the HeyMax code is the floor and the page's figure the ceiling, and a purchase that crosses only the first tier carries no conflict because both say 20,000.
- `F-trust-sprint-exclusions`, `F-trust-ongoing-exclusions`: HeyMax lists 32 excluded MCCs for the welcome bonus and says the list "also applies to Trust Freedom Card ongoing rewards"; the issuer's page names no exclusion (it now speaks of "every eligible dollar", section 9). Floor 0 at a listed code, ceiling the full earn.
- `F-citi-visa-date`, `F-pm-visa`: held text against a secondary source's later report (`registers/external-modifications.json`).
- `F-sc-ev`: **two held Standard Chartered documents disagree, and the module takes one.**
  The PDF headed 'Version 13 November 2025' says the EV-charging bonus is applicable to 31 December 2026; the web page says 31 December 2025.
  `sc-smart.l4` takes the PDF.
  This is not a floor/ceiling fork: the other reading stays live in the register and is a one-constant change.
  Assumed, not ruled (section 6).
- `F-sc-recurring`: the exclusions page excludes recurring payments (charges under a standing instruction), while the Smart promotion names Netflix and Spotify as Bonus Merchants.
  Not resolved: a subscription charge at a named Bonus Merchant is bracketed, floor nothing, ceiling the Bonus Merchant answer.
- `F-yuu-merchant-data`: new cl.9 of the yuu terms says a Participating Merchant qualifies for the bonus on merchant identification information DBS receives from Minden.
  The module reads it as how DBS recognises a merchant and who bears bad information, and answers as before.
  The other reading would leave no yuu Bonus certain anywhere.
- `F-yuu-posting-month`: whether a purchase dated in one month and posted in the next counts toward the first month's S$800.
  Both are returned: the floor gives such a purchase the cl.7(a) tier alone, the ceiling treats it as the transaction month's.
- `F-womans-cap-straddle`: how the per-transaction bonus of a purchase that crosses the Woman's S$1,000 cap is calculated.
  Both readings are returned: the floor shares the whole transaction's bonus in proportion to the dollars inside the cap, rounded down; the ceiling applies the formula to those dollars.
  They differ only on some crossing purchases.

## 4. Checks

`L4=$HOME/.local/bin/l4 L4_TARGET=unstable ./check.sh`, run 2026-10-21: exit 0, 22 files, 821 assertions satisfied, 0 failed, 0 refused, 0 other errors.
Run 2026-10-22 on `origin/main` at `aaaf0d704` before any edit, with the binary named in section 0: 821 satisfied on `unstable`, the same per-module counts as 2026-10-21, and 821 on the `main` build too.
Run 2026-10-22 after the revision, `L4=$(which l4) ./check.sh` with the default target: exit 0, 22 files, 860 assertions satisfied, 0 failed, 0 refused, 0 other errors, every module `same` on the `main` build.
The same revision on `L4_TARGET=unstable` gave the same 860.
The 39 added assertions are in `sc-smart.l4` (35 to 49) and `sc-exclusions.l4` (47 to 72); no other module's count moved.
The two edited modules give no linter warning before or after.
A prose-only edit pass followed an earlier run of the same script on the same binary and target; the per-module counts before and after were identical.
The linter reports "AND and OR operators appear at the same indentation level" as a warning in several modules; none was fixed in this run.
The run of 2026-12-05 is in section 9.

## 5. Not done

- **The pipeline's phases p3 to p9 were not run against this row.** The pipeline reads a sidecar whose paths point at the earlier row, and running it here would have needed an uncommitted local sidecar variant. So: no goldens, no `registers/roadmap.json`, no `COMPLETION.md`, no report, and no gate; `encoding.json` says `hg1` is not signed.
- The `main` compiler comparison was not done on 2026-10-21; it was done on 2026-10-22 (section 0, section 4).
- The lowering of the encoding into app data.
- Allocation: which purchase to put on which card so that the caps fill. The composer returns answers; it does not choose.
- The linter warnings (§4).
- The `Trust Freedom` card's own terms and the "Trust / NTUC Link credit card product terms" are not held, so every Trust answer says the unheld terms may exclude the spend.

## 6. Assumed, not ruled

Each of these is a choice this run made that a reader could reasonably make differently.

1. The row name `legalese-2026-10`.
2. The shared kernel module, `earn-kernel.l4`, and its helpers (the floor/ceiling `Earn answer`, the brackets).
3. A merchant category code that is not known is bracketed between an excluded and an ordinary code, not guessed.
4. A merchant indicator that is not known is bracketed, not guessed.
5. In every floor/ceiling fork the floor is the reading that pays less.
6. HeyMax's MCC list is treated as a bracket for Trust (floor 0), not as a fact about Trust's own terms.
7. The Trust fixtures use 22 September 2026 as the approval date, inside HeyMax's stated window (21 September to 31 October 2026); the earlier fixture date was outside it.
8. `F-sc-ev`: the Standard Chartered PDF (Version 13 November 2025) governs over the undated web page where they disagree about the end of the EV-charging bonus.
   The reason is that the PDF states a version date and the page states none, and the page still prints a row that the PDF has dropped.
   That the page is the older text is inferred.
9. `F-sc-recurring`: the floor for a subscription charge at a named Bonus Merchant is nothing (the recurring-payment sentence applies), and the ceiling is the Bonus Merchant answer.
10. ATM transactions are read as cash advances.
    `SingPost-SAM` is left out of the AXS and SAM exclusion because the page does not name it (`sc-exclusions.l4`).
11. The Woman's Card terms of 5 November 2026 are applied to a purchase of any date; they state no effective day, and the row has no rule-version axis.
12. `F-womans-cap-straddle` is answered as a floor and a ceiling.
    For a purchase crossing S$1,000 the floor is the whole transaction's bonus shared in proportion to the dollars inside the cap, rounded down, and the ceiling is the formula on those dollars.
13. `F-yuu-merchant-data`: the yuu Bonus answers are unchanged by the new cl.9.
    The reading taken is the one that pays more, and it is not returned as a floor and a ceiling.
    The other reading would leave no yuu Bonus certain at any merchant.
    The answers do not carry this open reading: no floor is lowered for it and no condition in `depends on` comes from it, so a reader of an answer cannot tell that it is open.
14. `F-yuu-posting-month` is answered as a floor and a ceiling, for the purchase asked about only; the month's other spend and merchants are the caller's figures, reckoned by transaction date.
    The floor of a purchase that posts late is the cl.7(a) tier alone, even where the month's other spend already reaches S$800.
    The floor of a purchase not yet posted assumes it posts inside its transaction month, so that floor can fall once it posts.
    S$20 at foodpanda dated 31 October, on an October at S$790 with three merchants, is answered 540 yuu Points certain while unposted and 200 certain if it posts on 2 November; no condition in the answer names the assumption.
    The 28,800-point cap is dated by transaction date, although cl.7 names no date basis for it.
15. The Max Miles figures of the Trust page of 21 October stay as the ceiling of `F-trust-tier-additivity` although the page no longer carries them.

## 7. For a successor

- L4 gotchas met: parenthesise a genitive argument (`f (x's y)`); `NOT` reaches to the end of a line; each mixfix function needs a unique leading phrase and its calls must stay on one line; a non-last `LIST OF` parameter goes on its own line; `l4 run`'s exit status is unreliable, so count `assertion satisfied` and `assertion failed`.
- Fixtures must carry every fact a rule reads: PRVI's overseas rule reads the payment gateway, and an in-person tap abroad with the default Singapore gateway was answered at the local rate until the fixture carried an overseas gateway.
- Before relying on a cap's date basis, read the document: Visa Signature, Preferred Visa and Citi state a period and no date basis.

## 8. Revision of 2026-10-22

A second session revised the row to check Standard Chartered's EV-charging bonus against the issuer's own documents.
What it did:

- Held a second rendering of the Smart promotion terms: the PDF headed 'Version 13 November 2025' (`sc-smart-promo-tnc-2025-11`), found through the link in a MileLion article.
  It differs from the web page in the EV-charging footnote (to 31 December 2026 against 31 December 2025; credited within 4 months against 3) and in one row of the cl.7 table that the page still prints and the PDF has dropped.
  Nothing else differs, compared sentence by sentence and by word counts.
- Revised fork `F-sc-ev`: `sc-smart.l4` now takes the PDF, so an EV charge posted to 31 December 2026 is a Bonus Merchant Transaction.
  The web page's reading stays live in the register.
  Assumed, not ruled (section 6, item 8).
- Read `sc-exclusions.l4` against the exclusions page text.
  It asserted that an AXS statement line is not excluded, while the page excludes "AXS, SAM or ATM transactions made using your Card"; that assertion is reversed and SAM added.
  Insurance premiums and betting payments, which the page excludes, were not encoded and now are, through two new `Item` constructors in `cards-domain.l4`.
  All thirty-five listed MCCs are now asserted.
- Added fork `F-sc-recurring`, found on that reading: the page excludes recurring payments, and the Smart promotion names streaming subscriptions as Bonus Merchants.
  It is bracketed, not resolved.
- Corrected the web page's clause count in `registers/source-bundle.json` from 1-18 to 1-21 (the page's numbered lists run to 21, as the PDF's do).

What it did not do:

- It did not check a statement line against either reading of `F-sc-ev`.
  SC credits the EV bonus within 3 months (the page) or 4 months (the PDF) of the transaction, so a charge posted in 2026 would show the bonus on a statement within that time if the PDF governs and would not if the page does.
  That would settle the fork.
- It did not touch the earlier row, `../legalese`, which holds no Standard Chartered terms.
- The fraud, rolled-over-amount and tax-refund classes and the closing catch-all of the exclusions page are not encoded (`sc-exclusions.l4` header).
- `registers/source-bundle.json` note (3) still says four web pages where `source/fetch.sh` says five; not changed here.
  Corrected on 2026-12-05.

## 9. Revision of 2026-12-05

A third session brought the row up to what its publishers served on 5 December 2026.
`source/fetch.sh` had reported new digests for four PDFs, and a Trust Bank page that no longer carried its end marker line.
Each new edition was compared with a copy of the superseded one fetched earlier, whose digest equalled the superseded pin (for the Trust page, the digest of its extracted text).
The PDFs were compared word by word on their `pdftotext` renderings, over the whole document.
The yuu PDF embeds no image; the PRVI and Woman's PDFs embed the same images in both editions; one logo image in the Citi FAQ differs in its bytes and not to the eye.
The row is revised in place, as on 22 October: `docs/directory-conventions.md` section 5 puts a row's own revision in `encoding.json`'s version (now 0.2.0) and keeps dates out of paths.

| document | editions | what changed | effect here |
| --- | --- | --- | --- |
| DBS yuu terms | 7 August to 30 October 2026 | a new cl.9 on merchant identification information from Minden; the old cl.9 is numbered 10 and later numbers did not move, so two consecutive clauses are numbered 10 | the new text changes no answer; `F-yuu-merchant-data`; two functions renamed from `cl.9` to `cl.10` |
| DBS Woman's Card terms | 27 July to 5 November 2026 | Base and Bonus DBS Points are calculated for each transaction, and the Online bonus is then accumulated under the S$1,000 cap; cl.19(b) to (d) and cl.23(b) to (d) re-lettered; the code and description tables and the exclusions read the same | the Online bonus is rounded per purchase (Base and Overseas already were); a purchase crossing the cap is bracketed (`F-womans-cap-straddle`); sixteen assertions |
| UOB PRVI Miles terms | Ver 3.4 (31 July) to Ver 3.6 (6 November 2026) | the Expedia "any other eligible products/services" row names "Activities" and no longer "Activities, Cars"; airport-lounge access terms changed; page breaks moved. The cl.1(ii) exclusions, the rates, cl.1(xi) and (xii), cl.4 and the Agoda perk read the same | no answer changes: neither the activities row nor the lounge terms are encoded |
| Citi Visa discontinuation FAQ | June to November 2026 | the version line, and in Q2 the fee refund is credited to the "Citi Visa Card account" where it said "Citi Mastercard". Q4 reads the same and there is still no date | no answer changes |
| Trust Freedom Miles page | as held 21 October to as served 5 December 2026 | the welcome offer is gone; new sentences "Earn miles on every eligible dollar, with no cap." and "Earn 1.3 miles per S$1 with no cap" | no answer changes; two assertions; new marker lines |

**The earlier Trust page.** `trust-spend-and-get.l4` takes its ceiling for the second and third tiers from figures that only the earlier page printed.
That page is now held as `trust-freedom-miles-page-2026-10-21`, role `historical`, fetched from a web archive capture of 31 October 2026.
The text extracted from the capture has the same digest as the page retrieved directly on 21 October.

**The yuu dating question.** `dbs-yuu.l4` dates both the S$800 and the 28,800-point cap by transaction date (`the yuu pot's date basis`).
The second cl.10 dates Eligible Spend that way, cl.13 counts only posted transactions, and cl.7(b)(i) asks each calendar month for Eligible Spend "charged and posted".
cl.15 says DBS is not responsible for a delay in posting "which may result in Cardmembers being ineligible for the Base or Bonus Rewards".
Whether posting must also fall in the month was not recorded until now, although the 7 August edition had the same words; it is `F-yuu-posting-month`.
Until this revision a purchase that posted in a later month than its transaction date was answered like any other; its floor is now the cl.7(a) tier alone, even where the month's other spend already reaches S$800.
The floor of a purchase not yet posted (`Authorised but not posted`) assumes it posts inside its transaction month: it can carry the cl.7(b) rate, and falls to the cl.7(a) tier if the purchase then posts in a later month.

**Checks, 2026-12-05.** `source/fetch.sh`: `ok` for all 30, exit 0.
`L4=$HOME/.local/bin/l4 ./check.sh` with the default target: exit 0, 22 files, 889 assertions satisfied, 0 failed, 0 refused, 0 other errors, every module `same` on the `main` build (1.6.113, `96cbcca`, 2026-12-03).
That `l4` prints `dev` for `--version`; it is a link into the cabal store dated 2026-12-04, and its provenance was not verified.
`L4_TARGET=unstable ./check.sh` with the `l4` of the prerelease `unstable-20261204-2a1e22b` (`legalese/prereleases`, `l4-ide` commit `2a1e22b`, digest matched against its `SHA256SUMS`): exit 0, 889 satisfied, the same counts on every module.
The twenty-nine added assertions are in `dbs-womans.l4` (38 to 54), `dbs-yuu.l4` (73 to 84) and `trust-freedom-miles.l4` (24 to 26); no other module's count moved, and no assertion held before this revision had its expected value changed.
All 38 earlier Woman's assertions hold under both the old and the new rounding, so they could not show the change.
Nine of the sixteen new ones fail with the old month-total formula put back for both readings, and four fail if the floor is made to use the ceiling's formula.
The three registers validate.

**Not done.**

- No Ver 3.5 of the PRVI terms was seen.
- No search for further changes was run, and `external-modifications.json` keeps its `swept` date; only the wording of `EM-CITI-VISA-DATE` was brought up to date.
  The search records that rest on one of the five documents since replaced (`SRCH-citi`, `SRCH-yuu`, `SRCH-womans`, `SRCH-uob`, `SRCH-trust`) now say so.
- The other documents matched their digests, which shows unchanged bytes and not currency (`registers/source-bundle.json`, note 2).
- No web archive copy of the four superseded PDFs was looked for.
- No statement or points award was checked against any reading.
- The earlier row, `../legalese`, was not touched. It pins the DBS yuu and Woman's terms at digests that those URLs no longer served on 5 December, so its `source/fetch.sh` can be expected to report both; it was not run.
