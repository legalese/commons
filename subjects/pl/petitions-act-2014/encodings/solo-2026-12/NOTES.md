# Ustawa o petycjach (Petitions Act 2014, Poland) in L4

Draft, 2026-12-17.
No lawyer and no Polish speaker has read it.
The names are Polish, in the Act's words; the English glosses are the encoder's own and have no legal standing.

## Scope

Articles 1 to 17 of the consolidated text (Dz.U. 2018 poz. 870), counted under art. 57 of the Code of Administrative Procedure (KPA), which art. 15 of the Act applies.
The decision rules cover who may file, what a petition must contain, what each defect leads to, and the last day of each period.
The procedure module states the body's duties as obligations with deadlines.

## Seat

The petitioner (podmiot wnoszący petycję).
The body's duties are encoded as obligations; there is no separate seat layer for the body.

## Target

`unstable`, not the Commons default `main`.
The procedure and tests use date-stamped `#TRACE`, `BEFORE` deadlines and `BUT WITH`, which `main` `1.7.116 (main, e6f53e1, 2026-12-14)` does not read.
`pet-pojecia.l4`, `pet-terminy.l4`, `pet-wymogi.l4` and `pet-biegi.l4` pass `l4 check` on that build (run on 2026-12-17 on the final files); `pet-postepowanie.l4` and `pet-testy.l4` do not.

## Two languages

- Names are Polish only; L4 has no alias for a field or a constructor. A few types and question rules also answer to an English `AKA` name.
- Each of the eight `@export` question rules and each of the five procedure rules has a Polish and an English sentence (`@nlg:pl`, `@nlg:en`).
- English glosses of the nouns and quoted provisions are in comments.
- There is no Polish rendering of a whole rule: `l4 render --lang pl` still prints L4's connecting words ("provides that", "must", "failing that") in English, because L4 has word tables for English and Hebrew only.
  `--lang en` gives an English document with the Polish terms inside it.

## Coverage

| art.    | subject                                  | disposition                                                                                                   |
| ------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| 1       | scope of the Act                         | inert                                                                                                         |
| 2(1)    | who may file, to whom                    | encoded; for a social body the petition must relate to its delegated tasks                                    |
| 2(2)    | whose interest                           | encoded as a type; consent is tested under art. 5                                                             |
| 2(3)    | subject matter (open list)               | inert, represented by one input "it contains a demand"                                                        |
| 3       | content, not form, makes a petition      | encoded                                                                                                       |
| 4(1)    | form                                     | encoded                                                                                                       |
| 4(2)    | contents, points 1 to 4                  | encoded; for a group the per-member limbs are what points 1 and 2 require                                     |
| 4(3)    | consent to publish personal data         | input only; used by art. 8, which is deferred                                                                 |
| 4(4-5)  | signature, email                         | encoded; the optional qualified signature is inert                                                            |
| 5(1-2)  | third-party petitions                    | encoded                                                                                                       |
| 5(3)    | asking the third party to confirm        | deferred in part: last day only; the power, the 14-day confirmation and the required warning are not modelled |
| 6       | forwarding                               | encoded: deadline, and notice on the day of forwarding; the "consider your own part" limb of 6(2) is deferred |
| 7       | defects                                  | encoded; the warning (pouczenie) the summons must carry is not modelled                                       |
| 8       | publication on the website               | deferred                                                                                                      |
| 9       | which organ considers                    | encoded                                                                                                       |
| 10      | time for consideration                   | encoded; no deadline for a petition not supplemented in time; "without undue delay" is not computed           |
| 11(1-2) | multiple petitions                       | encoded: the month, the waiting period, the restarted term                                                    |
| 11(3-4) | announcements in place of summons/notice | deferred                                                                                                      |
| 12(1)   | repeat petitions                         | encoded, on facts and evidence unknown to the body                                                            |
| 12(2)   | informing the petitioner                 | deferred                                                                                                      |
| 13(1)   | notice of the outcome with reasons       | encoded as a duty with no deadline; the permitted forms of notice are not modelled                            |
| 13(2)   | no complaint against the outcome         | encoded                                                                                                       |
| 14      | annual summary by 30 June                | encoded: deadline and duty; the summary's contents are not modelled                                           |
| 15      | KPA applies where the Act is silent      | used for art. 57 and, as a switchable reading, art. 64 § 2                                                    |
| 16      | omitted (pominięty)                      | out of scope: not in the consolidated text                                                                    |
| 17      | commencement                             | encoded as a date                                                                                             |

## Forks

Two are switches in the `Wykładnia` record; the rest are fixed readings.

1. **Start of the 30 days to summon (art. 7(2)).**
   The text counts from filing.
   A purposive reading counts from receipt by the competent body.
   Switch: `termin na wezwanie liczony od otrzymania przez podmiot właściwy`.
2. **Missing signature or email (art. 4(4) and (5)).**
   Art. 7 names no consequence.
   KPA art. 64 § 2, applied through art. 15, would require a summons of at least seven days.
   Switch: `do braków, o których art. 7 milczy, stosuje się art. 64 § 2 KPA`.
3. **Both kinds of defect.** Art. 7(1) is unconditional, so it is taken to prevail over 7(2).
4. **Forwarded and then supplemented.** Art. 10(2) names both start days; the later one, supplementation, is taken.
5. **Extension (art. 10(3)).** Counted from the day the basic term actually lapses (after any weekend roll-over), and applied to a restarted term too.
   The Act gives a ceiling and does not say who fixes the length, so the rule returns the latest possible day.
6. **Weekends and holidays (art. 57 § 4 KPA).**
   Applied to closing days for doing an act.
   Not applied to the month in which further petitions count (art. 11(1)) or to the two-month cap on the waiting period (art. 11(2)): neither is a time for a party to do an act, and rolling the second would break "not longer than 2 months".
7. **Does "rozpatrzenie" include telling the petitioner?**
   Art. 13(1) sets no time of its own.
   Encoded as two acts, the second with no deadline.
8. **KPA art. 36 and 37 after a lapse** (notice of delay, ponaglenie) are not encoded.
9. **"Równocześnie" (art. 6(1)).** Read as: on the day of forwarding, after it.
10. **A group's address (art. 4(2)(2)).**
    Read as: for a group, the residence or seat of each member replaces that of "the petitioner", which as a group has none; one correspondence address is still needed.
    The other reading asks for a group residence as well.
    Point 1 is read the same way.

## What the Act turns out to say

1. **A summons period can end before the competent body has the petition.**
   Art. 6(1) allows 30 days to forward, and art. 7(2) allows the competent body 30 days from the same day to summon.
   This is finding Z1 of Nomystria's analysis of this Act (`analizy/DU_2014_1195.md`), not ours.
   What is added here is a run: forwarded on day 29, received and summoned on day 32, the literal reading reports a breach and the purposive reading does not.
2. **Art. 13(1) has no deadline.** See fork 7.
3. **Several timed duties have no consequence stated in the Petitions Act** (art. 6, 7(2), 10, 14).
   These are candidates for Nomystria's K-1 test, not failures of it: K-1 also counts general law, and this encoding does not decide what KPA supplies.

## Checks

```
check.sh (L4_TARGET=unstable), l4 unstable-20261217-57c6410 (and unstable-20261216-c9fac6b before it)
7 modules; 0 errors; 130 assertions satisfied (pet-testy.l4 61, tests-independent.l4 69), 0 failed, 0 refused
```

Negative controls, each a deliberate fault in a scratch copy, failures in pet-testy.l4 and tests-independent.l4:
basic term 4 months instead of 3 (11 and 11), holidays ignored (1 and 4), art. 7(1) treated as 7(2) (4 and 7).

`#TRACE` outcomes are not assertions and `check.sh` does not count them; read them with `l4 lts pet-testy.l4`.
Two things about what L4 prints, neither a property of the Act:

- a breach is stamped with the last day of the period, so "AT 2025-09-03" means that day passed without the act;
- `l4 lts` sometimes prints a deadline's formula where a date is expected (for example the purposive Z1 trace), and says it could not try some cases; `l4 run` prints the date.

## Independent pass

A second agent (Claude Opus, a fresh context) wrote its expected answers from the Act and the KPA excerpt before opening any code, then wrote `tests-independent.l4`.
It shares a model family with the encoder, so its agreement is weaker evidence than a human reader's.

First run: 69 assertions, 4 failed. All four were upheld and fixed; the first is dictated by the text, the other three are readings the reviewer argued and the encoder adopted:

- art. 11(1) had no lower bound, so any earlier petition counted as a "further" one;
- art. 4(2)(2) asked a group for a residence of its own, beside each member's;
- art. 11(1) and 11(2) rolled past weekends (now fork 6).

It also found, and the fixes now cover: "unknown to the body" missing from art. 12(1); the delegated-tasks link missing from art. 2(1); no same-day notice under art. 6(1); a consideration deadline computed for a petition supplemented too late; a condition missing from the art. 10(3) input; `Strona` used for public bodies, which in Polish administrative law they never are; `Sprawa` used for two things; and several points of Polish wording.

Edits made to `tests-independent.l4` after it was written: renamed identifiers, one new field in its fixture petition, and the holiday list dropped from calls to two functions that no longer take it.
No expected value was changed.

## Not done

- No human review.
- No `@export` questions beyond those marked; no deployment.
- The rent-support Act (DU/2018/1540), Nomystria's test statute for its classifier, is not encoded.
