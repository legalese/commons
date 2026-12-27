# Art. 4 Międzynarodowego Paktu Praw Obywatelskich i Politycznych (ICCPR art. 4, as published in Poland) in L4

Draft, 2026-12-18, after a fix round and a language round.
No international lawyer and no Polish speaker has read it.
An adversarial review and an independent test pass were run on the first version, both by models; this version answers them, and neither has re-read it.
The names are Polish, in the words of the Dz.U. text; the English glosses are the encoder's own and have no legal standing.
The Polish text is an official translation of an authentic English text; the forks say where the two differ in a way that could change an answer.
37 forks.
On 2026-12-21 (UTC) three real notifications from the UN depositary were added as cases, in a case file of their own, `pakt-testy-onz.l4` ("Cases from the UN depositary"); no rule, preset, default or seat layer changed.

## Scope

Article 4 of the Covenant, paragraphs 1, 2 and 3, in full, from the Polish text of Dz.U. 1977 nr 38 poz. 167.
Paragraph 3 (the duty to notify) is the centre.
Paragraphs 1 and 2 are in because the duty of paragraph 3 attaches to a State "korzystające z prawa do zawieszenia stosowania zobowiązań" and speaks of "jakie postanowienia Paktu zostały zawieszone".
The articles paragraph 2 names (6, 7, 8 ust. 1 i 2, 11, 15, 16, 18) are identifiers only; their content is out of scope.
Out of scope, with a line each in the coverage table: every other article, the Optional Protocols, the Polish Constitution's emergency provisions, and the measures' substance.
Whether an emergency exists, whether a step is "strictly" what the situation requires and whether a step is consistent with other obligations are facts taken as input, never decided here.

## Seats

Settled under the commons ENCODING-GUIDE "Whose seat".
There are two seats, each with a seat layer in the guide's form:

- **the person** within a State Party's jurisdiction whose right a step of the State limits (`pakt-seat-osoba.l4`, case file `pakt-seat-osoba-testy.l4`);
- **the State Party** that derogates and owes the duties of ust. 3, asking in the first person (`pakt-seat-panstwo.l4`, case file `pakt-seat-panstwo-testy.l4`).

The guide said, in its rule of 2026-10-21, "Never a seat for an official or the government".
Meng ruled on 2026-12-18 that a government may be a seat (commons 1cc7f519c, ENCODING-GUIDE section 2: "a regulator, a court, the police, a department, a minister, or a State under a treaty may have a seat layer like any other party"); the brief of the first version asked for the State's seat, the fix round withdrew it on the strength of the old sentence, and it is restored here beside the person's, which stays first and is the required one.
The guide's two conditions for a second seat layer are met: each layer keeps its own names (the two layers define none in common, and both modules import into one file without a clash), and both draw on the same longer modules, so the seats cannot disagree about the law; `pakt-seat-panstwo-testy.l4` asserts that the State's question about a step and the person's question about the conditions give the same answer on the same facts under every text, and the same for the notice.
No seat is written for the Secretary-General, the Human Rights Committee or a court: the text puts no duty on them that a question of this encoding is about.

Each seat layer is one module: plain inputs a seat can state (a yes or no, a number, a date, a choice from a list), the records built inside (`pakt-fakty.l4`, the builders both layers share, no `@export`), the readings fixed to `wykładnia domyślna` and `wykładnia dalsza domyślna`, `@export` and `@desc` on every input.
The longer modules (`pakt-pojecia.l4`, `pakt-ust1.l4`, `pakt-ust2.l4`, `pakt-ust3.l4`, `pakt-pytania.l4`, `pakt-brzmienie.l4`) take records and the switches; they carry no `@export`.
One input is added to the questions the two texts answer differently: `czytanie`, the text to read by (the default readings, the Polish text, or the English text), which picks `wykładnia dalsza domyślna`, `wykładnia dalsza według tekstu polskiego` or `wykładnia dalsza według tekstu angielskiego` (language round).
On the five departures that change a computed answer the default readings are the English text, so `czytaj według wykładni domyślnej` and `czytaj według tekstu angielskiego` give the same answers; the choice is offered so that a person can ask the same question under each text.
The `czytanie` `@desc` names what the choice does not switch: the wording of the emergency (D2, D3), the time of the proclamation (D4, not modelled), the reasons in a notice (D18), and the switches that are not departures of the two texts (forks 16, 19, 33), which stay at their defaults; and it says that D22 is switched together with D21 but changes no answer of these questions.
The questions on art. 4(2) and on the first sentence of ust. 3 do not depend on the text (no departure changes an answer there that the encoding computes) and have no such input.
The questions put to the person are put "z perspektywy osoby"; the State's, in the first person.

| seat | question (as exported) | answer | rule it calls |
| ---- | ---------------------- | ------ | ------------- |
| person | Czy moje prawo może zostać zawieszone? (`czy moje prawo może zostać zawieszone`) | `MAYBE BOOLEAN`: `JUST FALSE` for the eight provisions art. 4(2) names, `NOTHING` for every other, never `TRUE` | `czy to prawo może zostać zawieszone` (`pakt-pytania.l4`), `postanowienie jest wymienione w art. 4 ust. 2` (`pakt-ust2.l4`) |
| person | Czy zawieszenie mojego prawa jest nieważne? (`czy zawieszenie mojego prawa jest nieważne`) | `MAYBE BOOLEAN`: `JUST TRUE` for the eight, `NOTHING` for every other, never `FALSE` (fork 11) | `zawieszenie tego postanowienia jest nieważne` (`pakt-ust2.l4`) |
| person | Czy państwo dotrzymało warunków zawieszenia, których art. 4 od niego wymaga? (`czy państwo dotrzymało warunków zawieszenia`) | `BOOLEAN`; `REFUSE` where art. 4 does not reach the step (D6), emergency or not; `czytanie` (D6, D9, D11) | `państwo spełniło warunki zawieszenia według wykładni` (`pakt-pytania.l4`), from `art. 4 ust. 1 zezwala na krok` (`pakt-ust1.l4`) and `krok zawiesza postanowienie z art. 4 ust. 2` (`pakt-ust2.l4`) |
| person | Czy państwo poinformowało pozostałe Państwa Strony tak, jak art. 4 ust. 3 każe? (`czy państwo poinformowało pozostałe państwa`) | `BOOLEAN`; `REFUSE` while the window is open and where "natychmiast" needs a judgement nobody has made (fork 1) | `zawiadomienie zostało przekazane należycie według wykładni` (`pakt-ust3.l4`), which reads the same window as the duty rule |
| State | Czy mogę podjąć ten krok zawieszający? (`czy mogę podjąć ten krok`) | `BOOLEAN`; `REFUSE` where art. 4 does not reach the step, emergency or not; `czytanie` (D6, D9, D11) | `państwo może podjąć krok zawieszający` (`pakt-pytania.l4`) |
| State | Kiedy zaczyna się mój obowiązek zawiadomienia? (`kiedy zaczyna się mój obowiązek zawiadomienia`) | `DATE`: the later of the day of the first step and the day the Covenant binds the State (fork 3) | `początek obowiązku zawiadomienia` (`pakt-ust3.l4`) |
| State | Czy mój obowiązek zawiadomienia już powstał? (`czy mój obowiązek zawiadomienia już powstał`) | `BOOLEAN`, as of a day | `obowiązek zawiadomienia już powstał według wykładni` (`pakt-ust3.l4`) |
| State | Do kiedy moje zawiadomienie jest w terminie przy każdym odczytaniu «natychmiast»? (`do kiedy moje zawiadomienie jest w terminie`) | `DATE`: the day the duty starts, as the text gives no number | `ostatni dzień w terminie przy każdym odczytaniu według wykładni` (`pakt-pytania.l4`), from the window (`pakt-ust3.l4`) |
| State | Czy moje zawiadomienie jest kompletne? (`czy moje zawiadomienie jest kompletne`) | `BOOLEAN` | `zawiadomienie jest kompletne` and its leaves (`pakt-ust3.l4`) |
| State | Czy dopełniłem obowiązku zawiadomienia? (`czy dopełniłem obowiązku zawiadomienia`) | `BOOLEAN`; `REFUSE` as for the person's fourth question | `zawiadomienie zostało przekazane należycie według wykładni` (`pakt-ust3.l4`) |
| State | Czy przedłużenie zawieszenia wymaga ode mnie dalszego zawiadomienia? (`czy przedłużenie wymaga dalszego zawiadomienia`) | `BOOLEAN`; always `REFUSE` under the default: the text is silent (fork 5) | `przedłużenie zawieszenia wymaga dalszego zawiadomienia` (`pakt-ust3.l4`) |
| State | Czy muszę zawiadomić o zakończeniu zawieszenia? (`czy muszę zawiadomić o zakończeniu`) | `BOOLEAN`, from the first step, the binding day and the two end days; `REFUSE` if the derogation ended before the duty began (fork 3), as the duty rule does | `drugi obowiązek jest należny według wykładni` (`pakt-pytania.l4`), which calls the guard the duty rule uses |
| State | Do kiedy muszę zawiadomić o zakończeniu zawieszenia? (`do kiedy muszę zawiadomić o zakończeniu`) | `MAYBE DATE`: the end day under the English text, `NOTHING` under the Polish (no day is fixed); `REFUSE` if the derogation ended before the duty began (fork 3); `czytanie` (D21) | `ostatni dzień na zawiadomienie o zakończeniu według wykładni` (`pakt-pytania.l4`) |
| State | Czy moje zawiadomienie o zakończeniu jest kompletne? (`czy moje zawiadomienie o zakończeniu jest kompletne`) | `BOOLEAN`; `czytanie` (D21): a stated date must be the day the derogation ceases or the day of the State's act that ends it (the Polish text: the former, and a date must be stated) | `zawiadomienie o zakończeniu jest kompletne według wykładni` (`pakt-ust3.l4`) |

The duties themselves, as regulative rules with deadlines, are `zawiadomienie o zawieszeniu według wykładni` and `zawiadomienie o zakończeniu zawieszenia według wykładni` (`pakt-ust3.l4`); the seat layers cannot export a rule of that type, so each asks the question about it that a person or a State can state (a day, a yes or no).
The State's questions call the same rules as the person's, so the two seats cannot disagree about the law.
Art. 4 itself says nothing about persons: the person is the one art. 2(1) protects ("wszystkim osobom, które znajdują się na jego terytorium i podlegają jego jurysdykcji"), and the encoding does not test that a person is within a State's jurisdiction (fork 26).
Fields no rule reads under the default reading have a fixed placeholder inside the builders, each with a comment: the step's "violates a norm outside ust. 2" (fork 8, switch off), the State's name and the roster ("państwo, o które pytam", one other State), the notice's two flags for General Comment No. 29's fuller content (fork 4, switch off), and art. 9 as the provision of a derogation record in the State's questions that do not read the provision.

## Target

`l4-ide-build-121`, the first `main` release on which every trace ends as on `unstable`.
Written on `unstable` and run with unstable-20261217-dc89348 (`l4 --version`: `unstable-20261217-dc89348 (unstable, dc89348, 2026-12-17)`), `JL4_LIBRARY_PATH` unset.
Since 2026-12-20 every module and test also reads on `main` build 119 (`1.7.119 (main, 48f25ea, 2026-12-20)`).

What changed so that `main` reads it (no rule, test or expected outcome changed):

- Record copies (`r BUT WITH f IS v`) are written out in full: the changed fields, then `-- reszta jak w r`, then every other field copied from `r`. The two presets in `pakt-brzmienie.l4` are the default with their `brzmienie:` fields changed.
- A fixed last day (`BEFORE d`) is counted as `WITHIN (d MINUS start)`. When the duty begins a rule, `start` is the rule's new last input `dzień powstania obowiązku`, the day the duty arises, and each trace passes its own start day. When the duty follows an act, `start` is that act's day; after a missed deadline (`LEST`), it is the missed day.
- A window that opens on a day (`AFTER`) is a guard on the day of the notice. Both notices now carry the day they are made: `dzień poinformowania` and `dzień zawiadomienia o zakończeniu`.
- Trace times are day numbers: `AT (DATE_SERIAL (Date 3 3 2025))`.

**Measured on 2026-12-20.**
On `unstable`, all 810 directives give the same result as before the change, also with every trace run on to 1 January 2100, so that each open deadline lapses and the breach names the day.
On `main` build 119, `check.sh` gives the same counts as `unstable` for every module, and 11 traces end differently, 7 in `pakt-testy.l4` and 4 in `tests-independent.l4`: each is a notice given after the timely window, where `unstable` refuses (fork 1) or, with an assessment, is fulfilled, and `main` leaves the duty open.
All of them pass through a `LEST` that starts a new duty. Build 119 starts that duty when the missed deadline is noticed, not on the missed day, and the event that reveals the lapse does not count toward the new duty. That was a difference in `main`, not in the encoding.
From build 121 `main` starts that duty on the missed day, as `unstable` does, and these traces end the same on both.

The host's `~/.local/share/jl4/libraries` holds older copies of `prelude` and `daydate`, so every run prints an "Import Resolution" warning; the embedded library is the one chosen.

## Two languages

The register of every place the Polish and the English depart, with the departures that change an answer forked in L4, is the next section.
This one holds the conventions only.

- Names are Polish only; L4 has no alias for a field or a constructor.
  Types and rules answer to an English `AKA` name.
  A type's `AKA` is not a constructor alias either: with only ``DECLARE Krok AKA Step``, a record built as ``Środek WITH …`` is an unknown identifier (measured).
- The central noun is the text's word `Krok`, «kroki mające na celu zawieszenie stosowania zobowiązań» (art. 4 ust. 1, twice); the first version said `Środek`, the English "measure" translated back, which the Dz.U. text does not use in art. 4.
- Every rule and question has a Polish and an English sentence (`@nlg:pl`, `@nlg:en`), one wording per question in each language; the seat questions have `@export` and a `@desc` on each input.
- The quotation of the Polish wording sits in a comment beside each rule, with the authentic English text beside it, marked `[EN, authentic]`.
- Art. 53(1) of the Covenant makes the Chinese, English, French, Russian and Spanish texts equally authentic (checked by eye on s. 18/18 of the PDF), so the Polish is a translation.
  The Chinese, French, Russian and Spanish texts were read at art. 4 ust. 3 only, for D21 and D22 (2026-12-18, Sources); elsewhere they were not read, so "the authentic texts agree with the English" is not claimed, and at every other departure below the English text is compared with the Polish only.
- Departures from the Polish-only rule, each because of a file that may not be edited:
  `tests-independent.l4` builds the first version's `Środek` record field by field (six fields, one discrimination, `ma na celu zawieszenie stosowania zobowiązań`, `narusza normę nieuchylną spoza art. 4 ust. 2`) and calls `państwo może podjąć środek zawieszający` and `państwo spełniło warunki zawieszenia`.
  `pakt-pojecia.l4` therefore keeps `Środek`, in a section of its own, and `pakt-pytania.l4` keeps `krok ze środka` (the adapter to `Krok`) and the two legacy functions, each calling the function on `Krok`.
  «Normę nieuchylną» is not a Dz.U. word; it survives only in that legacy record, and `Krok` says «postanowienie, którego stosowania nie można zawiesić, a którego art. 4 ust. 2 nie wymienia».
  The same file builds `Wykładnia` (eight fields), `Sytuacja`, `Zawieszenie`, `Zawiadomienie` and `Zawiadomienie o zakończeniu` field by field, and the language rejects a record built with a field left out, so none of those records gained a field; the language round's new fields sit in `Wykładnia dalsza` and `Krok`.
  The field `dzień pierwszego środka` of `Zawieszenie` keeps «środek» for the same reason: the independent file builds the record, and the word is not the text's (the first-step day is the day of the first `Krok`).
  All of it goes when the independent test file is written again against this version.

## Polish and English: where the texts depart

Meng asked (2026-12-18) for an analysis of how the Polish and the English depart, and for a fork wherever the departure changes an answer.
Each row is one phrase of art. 4 ust. 1 to 3, the Polish of Dz.U. 1977 nr 38 poz. 167 (`pakt-pl.checked.txt`) beside the authentic English (UNTS vol. 999, p. 174: `https://treaties.un.org/doc/Publication/UNTS/Volume%20999/volume-999-I-14668-English.pdf`), with a literal English back-translation of the Polish that is ours, no authority.
The register after the alignment says, for each departure, whether it changes an answer, shows the scenario, and names its fork and field.

**22 departures, 9 of which change an answer, and 5 of those forked.**
Of the 9: 5 change an answer the encoding computes, and each is a field of type `Brzmienie` in `Wykładnia dalsza` with a Polish and an English preset (D6, D9, D11, D21, D22); 1 changes an answer the encoding does not model in this version, because it needs dates the situation record does not carry (D4, fork 31); 3 change only what the person who supplies an input fact must judge, and no function of the encoding differs (D2, D3, D18: forks 24 and 18).
The other 13 change no answer (D1, D5, D7, D8, D10, D12, D13, D14, D15, D16, D17, D19, D20).
The final review moved three of the first count's 12 out of it: D7 and D14 (the translation's «zawieszenie» is its word for "derogation", partial included, so the two texts do not differ on whether a partial step counts) and D19 (both texts presuppose a first communication); each stays as a switch outside the presets (forks 33 and 19), because the other reading is a reading a lawyer might want.
It moved D11 into the forked ones.
No departure was found that needed a new fork: each is covered by one of the 37 forks, and forks 10, 12, 28, 30, 31, 33 and 36 now say which D they are.

### The alignment

| D | Polish (Dz.U.) | literal back-translation (ours) | English (authentic) |
| - | -------------- | ------------------------------- | ------------------- |
| D1 | «W przypadku gdy» | "in the case when" | "In time of" |
| D2 | «wyjątkowe niebezpieczeństwo publiczne» | "exceptional public danger" | "public emergency" |
| D3 | «zagraża istnieniu narodu» | "threatens the existence of the nation" | "which threatens the life of the nation" |
| D4 | «i zostało ono urzędowo ogłoszone» | "and it was officially proclaimed" | "and the existence of which is officially proclaimed" |
| | «Państwa Strony niniejszego Paktu mogą podjąć» | "the States Parties of the present Covenant may take" | "the States Parties to the present Covenant may take" |
| D5 | «kroki» | "steps" | "measures" |
| D6 | «mające na celu zawieszenie» | "having as their aim the suspension" | "derogating from" |
| D7 | «zawieszenie stosowania zobowiązań» | "suspension of the application of obligations" | "derogating from their obligations" |
| D8 | «wynikających z niniejszego Paktu» | "arising from the present Covenant" | "under the present Covenant" |
| D9 | «w zakresie ściśle odpowiadającym wymogom sytuacji» | "to an extent strictly corresponding to the requirements of the situation" | "to the extent strictly required by the exigencies of the situation" |
| D10 | «pod warunkiem, że kroki te nie są sprzeczne z innymi ich zobowiązaniami wynikającymi z prawa międzynarodowego» | "on condition that these steps are not contrary to their other obligations arising from international law" | "provided that such measures are not inconsistent with their other obligations under international law" |
| D11 | «i nie pociągają za sobą dyskryminacji wyłącznie z powodu» | "and do not draw after them discrimination solely on the ground of" | "and do not involve discrimination solely on the ground of" |
| D12 | «rasy, koloru skóry, płci, języka, religii lub pochodzenia społecznego» | "race, skin colour, sex, language, religion or social origin" | "race, colour, sex, language, religion or social origin" |
| D13 | «Powyższe postanowienie nie upoważnia do zawieszenia stosowania postanowień artykułów 6, 7, 8 (ustępy 1 i 2), 11, 15, 16 i 18.» | "The above provision does not authorise the suspension of the application of the provisions of articles 6, 7, 8 (paragraphs 1 and 2), 11, 15, 16 and 18." | "No derogation from articles 6, 7, 8 (paragraphs 1 and 2), 11, 15, 16 and 18 may be made under this provision." |
| D14 | «Każde z Państw Stron niniejszego Paktu, korzystające z prawa do zawieszenia stosowania zobowiązań» | "Each of the States Parties of the present Covenant, availing itself of the right to suspend the application of obligations" | "Any State Party to the present Covenant availing itself of the right of derogation" |
| D15 | «poinformuje natychmiast» | "will inform immediately" | "shall immediately inform" |
| D16 | «pozostałe Państwa Strony niniejszego Paktu, za pośrednictwem Sekretarza Generalnego Organizacji Narodów Zjednoczonych» | "the remaining States Parties of the present Covenant, by the mediation of the Secretary-General of the United Nations Organisation" | "the other States Parties to the present Covenant, through the intermediary of the Secretary-General of the United Nations" |
| D17 | «jakie postanowienia Paktu zostały zawieszone» | "which provisions of the Covenant have been suspended" | "of the provisions from which it has derogated" |
| D18 | «oraz jakie były tego powody» | "and what the reasons for this were" | "and of the reasons by which it was actuated" |
| D19 | «Następnie Państwo to zawiadomi» | "Then this State will notify" | "A further communication shall be made" |
| D20 | «tą samą drogą» | "by the same way" | "through the same intermediary" |
| D21 | «o terminie» | "of the date" | "on the date" |
| D22 | «w którym zawieszenie przestaje obowiązywać» | "on which the suspension ceases to be in force" | "on which it terminates such derogation" |

The Polish and the English lists of grounds (D12) and of articles (D13) were compared item by item: the same six grounds in the same order, the same eight provisions.

### The register

Each entry gives the kind of departure, whether it changes an answer and a scenario with the answer under each text, the fork and the field, and the existing fork it merges with.
"Answer" means an answer the encoding computes unless it says otherwise.

**D1. «W przypadku gdy» against "In time of": a case against a time.**
Changes no answer.
Scenario: a step taken after the emergency has ended.
Both texts condition the step on the emergency existing when the step is taken ("in time of", and the present tense of «zagraża»), so both say no.
Whether a step must end when the emergency ends, neither text says (fork 32).
No fork.

**D2. «wyjątkowe niebezpieczeństwo publiczne» against "public emergency": a danger against a state of affairs.**
Changes what the person who supplies the fact must judge, not the answer the encoding computes from it.
Scenario: credible information of an attack that has not yet come; "danger" fits it more readily than "emergency".
The encoding takes the whole condition as one fact (`wyjątkowe niebezpieczeństwo publiczne zagraża istnieniu narodu`), so the two texts feed the same function; the seat questions put both wordings in the `@desc`.
The Polish «wyjątkowe» (exceptional) has no counterpart in "public emergency", and no answer turns on it either.
No field: a field would only rename the input; fork 24 (an input, never decided).

**D3. «zagraża istnieniu narodu» against "threatens the life of the nation": existence against life.**
Changes what the person who supplies the fact must judge, not the answer computed from it.
Scenario: an emergency that cripples institutions but not the nation's survival; "life" can reach it, "existence" less readily.
Same fact as D2; no field; fork 24.

**D4. «i zostało ono urzędowo ogłoszone» against "and the existence of which is officially proclaimed": a past proclamation of the danger against a present proclamation of its existence.**
Changes an answer, which the encoding does not model in this version.
Scenario: an emergency proclaimed on 1 March and revoked on 10 March, and a step on 15 March.
The English present tense ("is proclaimed") fails the step; the Polish «zostało ogłoszone» (was proclaimed) can be read to pass it.
`Sytuacja` has no dates and cannot gain a field (`tests-independent.l4` builds it field by field); the encoding's own pattern, a day carried in `Wykładnia dalsza` as for the invocation day of fork 29, could carry the proclamation and the revocation, and was not built in this version.
Registered, not forked: fork 31.

**D5. «kroki» against "measures": a word.**
Changes no answer.
Scenario: a statute, an order, an administrative practice: each counts as a step and as a measure.
No fork.

**D6. «mające na celu zawieszenie» against "derogating from": an aim against an effect.**
Changes an answer, computed.
Scenario: a curfew imposed for public order that in effect curtails art. 12 and is not aimed at suspending the Covenant (`krok bez celu`).
English: a derogating measure, art. 4(1)'s conditions apply (`TRUE` when they are met).
Polish: not a step having the suspension as its aim, so outside art. 4 (`REFUSE`, never `FALSE`).
The reverse step (aimed at suspending, no effect) is the opposite.
Field `brzmienie: kroki mające na celu zawieszenie`; merged with fork 12 (it was a boolean `cel zawieszenia jest warunkiem kroku`, converted).

**D7. «zawieszenie stosowania zobowiązań» against "derogating from their obligations": a total suspension against any derogation. Weighed, not a departure that changes an answer.**
Taken at its best, the literal Polish: «zawieszenie stosowania» is the setting aside of the application of an obligation, so a step that only narrows an obligation (a restriction of assembly to registered gatherings, `krok częściowy`) is not a suspension, and on the Polish text art. 4 does not reach it (`REFUSE`), where the English "derogating from" does.
The other reading, with its evidence, all in `pakt-pl.checked.txt` (checked by eye) and the UNTS text: the Polish translation's word for "derogation" is «zawieszenie» throughout.
Art. 5 ust. 2 renders "There shall be no restriction upon or derogation from any of the fundamental human rights" as «nie może być ograniczone ani zawieszone» («ograniczone» for "restriction", «zawieszone» for "derogation"); art. 4 ust. 1 itself says «zawieszenie stosowania zobowiązań w zakresie ściśle odpowiadającym wymogom sytuacji», a suspension to a stated extent, which contemplates a partial one; and poz. 168 (s. 388) prints the United Kingdom's partial derogations («W takim zakresie, w jakim którykolwiek z tych środków jest sprzeczny z postanowieniami …») as «informację o zawieszeniu zgodnie z artykułem 4 ustęp 3».
Weighed together, the Polish text uses «zawieszenie» as the term of art for a derogation, partial included, so the two texts do not differ on this and no answer changes.
The consequence of the literal reading, stated: under it most derogations States actually notify, among them the United Kingdom's in poz. 168, would be outside art. 4 (`REFUSE`).
The literal reading stays as a switch outside the presets, `zawieszenie stosowania zobowiązań oznacza tylko zawieszenie w całości`, off by default (fork 33), with a step fact `zawiesza stosowanie zobowiązań w całości, a nie tylko je ogranicza`; the seat layers do not offer it.

**D8. «wynikających z niniejszego Paktu» against "under the present Covenant": a participle against a preposition.**
Changes no answer.
Scenario: any obligation of the Covenant: both texts mean the same set.
No fork.

**D9. «ściśle odpowiadającym wymogom» against "strictly required by the exigencies": correspondence against necessity.**
Changes an answer, computed, on one reading of the Polish.
The reading that gives a difference: «odpowiadającym» as proportion, a measure that matches the situation, where a less restrictive one would have sufficed (`krok odpowiadający, nie konieczny`): English not strictly required, so art. 4(1) does not allow it (`FALSE`); Polish it corresponds, so it is allowed (`TRUE`).
The reading that gives none: «wymogi sytuacji» are what the situation requires, so «ściśle odpowiadającym wymogom sytuacji» is "strictly corresponding to what the situation requires", as strict as "strictly required", and on it the scenario above fails under both texts and the two facts coincide.
The encoding keeps the first reading as the Polish value because it is the reading under which the texts differ, and says so; whoever supplies the facts decides which one the step has.
Field `brzmienie: ściśle odpowiadającym wymogom sytuacji`, over two facts of the step, `jest w zakresie ściśle odpowiadającym wymogom sytuacji` and `jest ściśle wymagany przez wymogi sytuacji`; fork 10 (the judgement stays an input, and which judgement is asked is now the field).

**D10. «nie są sprzeczne z innymi ich zobowiązaniami wynikającymi z prawa międzynarodowego» against "are not inconsistent with their other obligations under international law": a word.**
Changes no answer.
Scenario: a step that breaches another treaty: both texts exclude it; a step that merely sits uneasily with one is not "sprzeczny" or "inconsistent" in either.
No fork (fork 25 is an input).

**D11. «nie pociągają za sobą dyskryminacji» against "do not involve discrimination": entailing against involving.**
Changes an answer, computed (modelled in the final fixes; the first count had it registered and not modelled).
Scenario: a measure drawn on a neutral criterion (a security profile) that itself distinguishes by none of the six grounds, whose burden falls mainly on one group set apart by race (`krok z ciężarem na grupę`).
«Pociągać za sobą» (to draw after it) reaches a consequence, so the Polish catches the step (not allowed, `FALSE`); "involve" suggests the discrimination is part of the measure, so the English does not (allowed, `TRUE`).
A step that itself distinguishes on race is caught under both.
Field `brzmienie: nie pociągają za sobą dyskryminacji` and the step fact `skutkiem obciąża głównie grupę wyróżnioną z powodu podstawy z ust. 1`; fork 36.
Whether "solely" excludes a step drawn on an unlisted ground whose burden falls on a listed group is the same fork; the Polish value reads it as caught.

**D12. The six grounds.**
Changes no answer: same six, same order (compared).
No fork (fork 6, 7 are not departures).

**D13. «nie upoważnia do zawieszenia» against "No derogation … may be made under this provision": withholding authority against a prohibition.**
Changes no answer.
Scenario: a derogation from art. 7 in a proclaimed emergency.
Both texts say art. 4 gives no authority for it, and art. 7 stays in force; neither says "void" (that is the encoding's word, fork 11) or says whether the State also breaches art. 4(2) as such.
No fork.

**D14. «korzystające z prawa do zawieszenia stosowania zobowiązań» against "availing itself of the right of derogation": the right to suspend against the right to derogate (and «Każde» against "Any").**
Changes no answer once D7 is weighed: «zawieszenie» is the translation's word for "derogation", so a State whose steps are partial avails itself of the right under both texts and owes the notice.
(On the literal reading of D7, a State whose only steps are partial would owe none under the Polish text; the `Zawieszenie` record the duty reads lists provisions, not steps, so the switch of fork 33 does not reach the duty's trigger, which fork 15 takes as given.)
«Każde» against "Any" changes nothing.
No fork beyond fork 33.

**D15. «poinformuje natychmiast» against "shall immediately inform": a future tense against "shall".**
Changes no answer.
Scenario: a State that does not inform: both texts put a duty on it (Polish treaty drafting states duties in the future indicative; it is not a prediction).
«Natychmiast» and "immediately" are the same word, and what they mean is fork 1, which both texts leave open.
No fork.

**D16. «za pośrednictwem Sekretarza Generalnego» against "through the intermediary of the Secretary-General", and «pozostałe Państwa Strony» against "the other States Parties": a word.**
Changes no answer.
Scenario: a notice through the Secretary-General to every other State Party: complete under both.
No fork.

**D17. «jakie postanowienia Paktu zostały zawieszone» against "of the provisions from which it has derogated": a passive against an active.**
Changes no answer.
Scenario: a notice naming the provisions the State suspended: complete under both; a provision suspended and not named: incomplete under both.
No fork (fork 14 is not a departure).

**D18. «jakie były tego powody» against "the reasons by which it was actuated": reasons against motives.**
Changes what the person who judges must decide, not the answer computed from it.
Scenario: a notice that gives the State's stated justification but not what actually moved it; "actuated" asks for the motives, «powody» for the grounds.
The encoding checks only that a reason is stated and never judges it, under either text, so no function differs; a field would need a judgement of whether stated reasons are the real ones, which no text asks the encoding to make.
No field; fork 18.

**D19. «Następnie Państwo to zawiadomi» against "A further communication shall be made": a sequence against an addition. Not a departure that changes an answer.**
"Further" is additional to the first communication and presupposes it exactly as «Następnie» ("then, subsequently") does; the register had read the English as "owed whether or not the first notice was given" and the Polish as conditional on it, which is the encoder's reading of each, not a difference between the texts.
Whether a State that never gave the first notice owes the second is a real question that both texts raise equally (fork 19).
Taken: owed either way, because the second sentence puts the duty on the State that derogated, and the one that failed the first duty would otherwise be relieved of the second; the other reading, that «następnie» and "further" make the second a condition on the first, is the switch `drugie zawiadomienie zależy od pierwszego`, off by default and in neither preset; the legacy timing (P) of `Wykładnia` always reads it so.
The Polish names the actor («Państwo to zawiadomi») where the English is agentless ("shall be made"); no answer turns on it.

**D20. «tą samą drogą» against "through the same intermediary": a route against a person.**
Changes no answer.
Scenario: a communication sent through the Secretary-General: both pass; one sent directly to the States: both fail, since the first sentence fixes the route as the Secretary-General.
No fork.

**D21. «o terminie» against "on the date": what the communication says against when it is made.**
Changes an answer, computed. This is Meng's example.
Scenario: the first notice was given on 1 March; the derogation ends on 30 June; on 7 July the State sends a communication through the Secretary-General to every State Party, stating 30 June.
Polish («zawiadomi … o terminie», read as what is said): the duty is to report the end date, the window opens at the first notice and does not close, and a report that states the date, made a week after it, is performance (`FULFILLED`); one that states no date is not performance (the duty stands).
English ("on the date", read as when): the duty is to communicate on 30 June, and the same report a week later is a breach (`BREACHED`, due 30 June); a communication on 30 June that states no date is performance.
The date a communication states, when it states one, must be a true one: the day the derogation ceases, or (under the English text, where the date is not content) the day of the State's act that ends it; the Polish text names the day it ceases and no other.
The other four authentic texts split two and two (UNTS vol. 999, read by eye, Sources).
The French «Une nouvelle communication sera faite par la même entremise, à la date à laquelle ils ont mis fin à ces dérogations» (p. 189) and the Spanish «Se hará una nueva comunicación por el mismo conducto en la fecha en que haya dado por terminada tal suspensión» (p. 242) read like the English: the communication is made on the date.
The Russian «Также должно быть сделано сообщение через того же посредника о той дате, когда оно прекращает такое отступление» (p. 226; "a communication must also be made through the same intermediary about that date when it terminates such derogation") and the Chinese 「其終止減免履行之日期，亦應另行移文秘書長轉知」 (p. 204; "the date of its ending the derogation shall also be separately communicated through the Secretary-General") read like the Polish: the date is what the communication says, in the construction each uses in the sentence before for the provisions and the reasons («о положениях … и о причинах»; 「將其減免履行之條款，及減免履行之理由…轉知」), and neither says when it is made.
Field `brzmienie: o terminie`, which picks the timing (after the first notice with no end, against the one day) and whether the end date must be stated; the legacy `czas zawiadomienia o zakończeniu` of `Wykładnia` (fixed by the independent test file) keeps its other two values; forks 2 and 28 (the boolean `musi wskazywać dzień` was converted).

**D22. «w którym zawieszenie przestaje obowiązywać» against "on which it terminates such derogation": the day it ceases against the State's act.**
Changes an answer, computed, in the time window only.
Scenario: the State decides on 15 June to end the derogation from 30 June, and sends the communication on 30 June.
English: the end is the day of the State's act, 15 June, so the window of the one-day timing is 15 June and a communication on 30 June is late (`BREACHED`, due 15 June).
Polish: the end is the day it ceases to have effect, 30 June, so the window is keyed to 30 June (`FULFILLED`).
D22 moves the window of the one-day timing and of the legacy timing (G) only; it does not move the content a communication may state (both days are true, D21), and under the Polish value of D21 the window is open-ended, so a seat question that moves both fields together does not show it; the paired cases move D22 alone.
All four other authentic texts make the end the State's act, as the English does: the French «ils ont mis fin à ces dérogations» ("they have put an end to these derogations"), the Spanish «haya dado por terminada tal suspensión» ("[it] has brought that suspension to an end"), the Russian «когда оно прекращает такое отступление» ("when it [the State] terminates such derogation") and the Chinese 「其終止減免履行」 ("its ending the derogation"), so the Polish is the only one of the six texts in which the derogation ceases of itself.
Field `brzmienie: przestaje obowiązywać`; fork 30 (the enumeration `Dzień zakończenia zawieszenia` was converted).

### Which preset the default equals, and the one rule

`wykładnia dalsza domyślna` equals `wykładnia dalsza według tekstu angielskiego` on all five `brzmienie:` fields (asserted in `pakt-testy.l4`), and differs from the Polish preset on all five.
The default is not a mixture, and its rule is one and is stated here and in `pakt-pojecia.l4` the same way: wherever the two texts depart, the default is the authentic English text and the Polish text is a switch, because art. 53 ust. 1 makes the English authentic and the Polish a translation.
It is not "the reading the Polish text needs nothing added to carry", which would pick the Polish value on every field, and it does not rest on the Polish being "the odd one out".
The other four authentic texts were read at D21 and D22 only: on D22 all five authentic texts read like the English and the Polish stands alone; on D21 the French and the Spanish read like the English and the Russian and the Chinese like the Polish; at D6, D9 and D11 they were not read, and the default was not changed.
The Russian and Chinese texts thus take the Polish value of `brzmienie: o terminie` and the English value of `brzmienie: przestaje obowiązywać`, which neither preset gives; a reader who wants it copies `wykładnia dalsza domyślna` with `brzmienie: o terminie` set to `według tekstu polskiego`, as the presets in `pakt-brzmienie.l4` are made (checked with `l4 run` on a dev build: the two fields read Polish and English), and no preset for it was added.
Where the two texts do not differ but a reader could still read one way or the other (forks 5, 6, 13, 16, 19, 29, 33 and the others), the default is the reading the text needs nothing added to carry, and the other reading is a switch outside the `brzmienie:` fields and outside the presets.
Both presets leave `Wykładnia` at `wykładnia domyślna`, because no departure needs one of its eight fields (the Polish «o terminie» forces the Polish timing in `czas zawiadomienia o zakończeniu według brzmienia`, `pakt-ust3.l4`).

Meng's example, with the same events under the two presets (`pakt-testy.l4`, "D21"): the report of 7 July that states 30 June is `FULFILLED` under `wykładnia dalsza według tekstu polskiego` and `BREACHED`, due 30 June, under `wykładnia dalsza według tekstu angielskiego`.

## Sources

All fetched with the User-Agent `legalese-commons-source-fetcher/1.0 (+https://github.com/legalese/commons)`; `https://api.sejm.gov.pl/robots.txt` says `User-agent: *  Allow: /` (2026-12-17).
The host's clock is UTC+8; the fetches were made on 2026-12-17 between 22:00 and 22:10 UTC, which is 2026-12-18 on the host.

| role | what | where | status |
| ---- | ---- | ----- | ------ |
| authoritative for Poland | the Covenant, Dz.U. 1977 nr 38 poz. 167, type T | `https://api.sejm.gov.pl/eli/acts/DU/1977/167/text/T/D19770167L.pdf`, sha256 `44c65bd6…3294f`, 18 pages | deposited: `registers/source-bundle/pakt-pl.pdf`, OCR text `pakt-pl.txt`, `pakt-pl.checked.txt`, `pakt-pl.meta.json` |
| to check | government statement of 23 April 1977, Dz.U. 1977 nr 38 poz. 168 | `https://api.sejm.gov.pl/eli/acts/DU/1977/168/text/O/D19770168.pdf`, sha256 `83d1d312…a5f4`, 4 pages (it also carries the start of poz. 169 and 170) | deposited, with OCR text, checked transcription and meta |
| extra | the Dz.U. page that announces poz. 167: the Council of State's instrument of ratification, 3 March 1977 | `https://api.sejm.gov.pl/eli/acts/DU/1977/167/text/O/D19770167.pdf`, sha256 `b2125c16…83773`, 1 page | deposited, with OCR text, a checked transcription of the two sentences quoted, and meta |
| extra | ELI records of DU/1977/167 and DU/1977/168 | `https://api.sejm.gov.pl/eli/acts/DU/1977/167` and `/168` | read, not deposited (the fields are in the `.meta.json` files) |
| extra | Act of 4 February 1994 on copyright, art. 4, for `SOURCE-LICENSE.md` | `https://api.sejm.gov.pl/eli/acts/DU/1994/83/text.html`, sha256 `ebfe7e25…9237a` | read, not deposited |
| aid (authentic language) | the English text of the Covenant | UN Treaty Series vol. 999, I-14668, `https://treaties.un.org/doc/Publication/UNTS/Volume%20999/volume-999-I-14668-English.pdf`, sha256 `65294d97…07ab5`; art. 4 is on p. 174 (checked by eye) | aid, not deposited; quoted: art. 4, and art. 18 para. 3 (p. 178, from the PDF's text layer, not checked by eye) in "Cases from the UN depositary" |
| aid (authentic languages) | the Chinese, French, Russian and Spanish texts of art. 4 ust. 3, fetched 2026-12-18 at 08:47 UTC | UN Treaty Series vol. 999, I-14668: `https://treaties.un.org/doc/Publication/UNTS/Volume%20999/volume-999-I-14668-French.pdf`, sha256 `fc1ccd23…54e9e`, art. 4 ust. 3 on p. 189; `https://treaties.un.org/doc/Publication/UNTS/Volume%20999/volume-999-I-14668-Other.pdf` (Chinese, Russian, Spanish), sha256 `23998228…b0e5e`, on pp. 204, 226 and 242; and the depositary's certified true copy, `https://treaties.un.org/doc/Treaties/1976/03/19760323%2006-17%20AM/Ch_IV_04.pdf`, sha256 `086b88e8…3d519`, 172 pages, at PDF pages 33–34 (French), 63 (Chinese), 89 (Russian) and 111 (Spanish). In each language the paragraph was read by eye on the page images of both, which agree word for word, by a model (Claude Opus 5.5, not the one that wrote the encoding) and separately by a second instance of the same model that was given the images and the two questions but not the first reading's answers, and agreed with it on all eight; no native reader of any of the four languages has checked either reading | aid, not deposited; quoted: the second sentence of art. 4 ust. 3, and phrases of the first |
| aid (interpretation) | General Comment No. 29, CCPR/C/21/Rev.1/Add.11, 31 August 2001 | `https://digitallibrary.un.org/record/451555/files/CCPR_C_21_Rev.1_Add.11-EN.pdf`, sha256 `2d6805d6…b7578`, 8 pages (the record number was guessed; the document's own first page names the General Comment) | aid, not deposited; short passages quoted with paragraph numbers |
| tool | `pol.traineddata` | `https://github.com/tesseract-ocr/tessdata_fast` | downloaded to the scratch folder, not deposited |
| aid (case) | UN depositary notification C.N.378.2018.TREATIES-IV.4, Türkiye, notification under art. 4(3) (original English), fetched 2026-12-21 at 21:27 UTC | `https://treaties.un.org/doc/Publication/CN/2018/CN.378.2018-Eng.pdf`, sha256 `79e36916…97112`, 2 pages | aid, not deposited; short passages quoted ("Cases from the UN depositary", `pakt-testy-onz.l4`) |
| aid (case) | UN depositary notification C.N.151.2021.TREATIES-IV.4, Togo, notification under art. 4(3) (original French), fetched 2026-12-21 at 21:35 UTC; the UN's English translation, fetched at 21:27 UTC, was read beside it | `https://treaties.un.org/doc/Publication/CN/2021/CN.151.2021-Frn.pdf`, sha256 `7cde060b…b2f87`, 2 pages; the translation `…/CN.151.2021-Eng.pdf`, sha256 `13749794…c5072` | aid, not deposited; short passages of the French quoted |
| aid (case) | UN depositary notification C.N.243.2020.TREATIES-IV.4, Ethiopia, notification under art. 4(3) (original English: the letter of 5 May 2020 and the note verbale of 9 June 2020), fetched 2026-12-21 at 21:27 UTC | `https://treaties.un.org/doc/Publication/CN/2020/CN.243.2020-Eng.pdf`, sha256 `46f6154d…58467`, 2 pages | aid, not deposited; short passages quoted |
| aid (case) | the status of the Covenant in the UN Treaty Collection (MTDSG chapter IV.4): the dates of ratification or accession of Türkiye (23 September 2003), Togo (24 May 1984, accession) and Ethiopia (11 June 1993, accession), and the entries for the three notifications | `https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=IV-4&chapter=4&clang=_en`, fetched 2026-12-21 at 21:30 UTC, sha256 `7a0535ae…7d4b0` (the page changes as the status does) | read, not deposited |

Refused or empty, recorded as the brief asks:

- `https://www.ohchr.org/en/instruments-mechanisms/instruments/international-covenant-civil-and-political-rights`, `https://www.ohchr.org/sites/default/files/ccpr.pdf` and `https://www.ohchr.org/sites/default/files/Documents/Issues/HRIndicators/GeneralComment29.pdf`: HTTP 403, a Cloudflare challenge page ("Just a moment…"), on 2026-12-17 at about 22:05 UTC. Taken as a no.
- `https://www.refworld.org/legal/general/hrc/2001/en/32492`: HTTP 403, the same.
- `https://www.un.org/en/ga/search/view_doc.asp?symbol=A/RES/2200(XXI)`: HTTP 403.
- `https://docs.un.org/en/CCPR/C/21/Rev.1/Add.11`: HTTP 200, but a "Document Viewer" page that loads the document by script and carries no text. Taken as a no.
- `https://hrlibrary.umn.edu/gencomm/hrcom29.html`: HTTP 200, but the body is a PHP error stub with no text. Taken as a no.
- `https://tbinternet.ohchr.org/Treaties/CCPR/Shared%20Documents/1_Global/INT_CCPR_GEC_6911_E.pdf`: HTTP 404 (a guessed address).
- The English text therefore comes from the UN Treaty Series on `treaties.un.org`, not from the OHCHR page the brief names.
  `https://treaties.un.org/doc/Treaties/1976/03/19760323%2006-17%20AM/Ch_IV_04.pdf` (the depositary's certified copy, 172 pages) was also fetched and not used; it was fetched again on 2026-12-18 and used for the four other authentic texts of art. 4 ust. 3 (the row above).
- No other formalisation of the ICCPR was looked for, read or cited while the encoding was written (2026-12-17 to 2026-12-20).

For the cases from the UN depositary (2026-12-21):

- The three notifications were pointed out by Łukasz Szoszkiewicz, who works on a Lean formalisation of the Covenant, in a public reply on X read here on 2026-12-20 (UTC).
  Before this work, on 2026-12-20, the session that then did it compared his register's copies of the three notifications with what he said of them; this work read only the depositary's originals, and his formalisation was not read.
- `https://treaties.un.org/robots.txt` said `User-agent: *` and `Crawl-delay: 2`, with no `Disallow` (2026-12-21); the six requests to it (robots.txt, four PDFs, the status page) were at least three seconds apart.

**The PDF's text layer is garbled** (a broken font encoding).
The text was therefore read by OCR: `pdftoppm -r 300`, then `tesseract 5.5.3 -l pol --psm 4` (poz. 167) or `--psm 3` (poz. 168, two columns), with `pol.traineddata` from `tessdata_fast`.
The raw OCR is deposited unaltered.
Passages checked by eye against the page images, each listed in the `.meta.json` and corrected in a `.checked.txt` beside the raw text:

- poz. 167: the title and publication line (s. 1/18); art. 2 ust. 1 (s. 2/18); art. 4 ust. 1, 2 and 3 in full (s. 2/18 and 3/18); art. 5 ust. 2 (s. 3/18); art. 53 ust. 1 (s. 18/18).
- poz. 168: Poland's deposit and entry into force (s. 386); Chile's note and the Secretary-General's note of 5 October 1976 (s. 386); the United Kingdom's ratification date (s. 387); the United Kingdom's information under art. 4 ust. 3 (s. 388); the paragraph on art. 49 (s. 389).
- The page that announces poz. 167: the sentence that accepts the Covenant "zarówno w całości, jak i każde z postanowień w nim zawartych" and the date line "Dano w Warszawie dnia 3 marca 1977 roku".
- The OCR errors found in art. 4: in ust. 2, "(ustępy 112)" for "(ustępy 1 i 2)" and "16118" for "16 i 18".
- The fix round corrected one transcription in place, because nothing was committed yet: s. 389 said "od dnia złożenia", and the page image reads «od daty złożenia» (the review's finding S8).
  All the other checked passages of poz. 168 were then compared word by word with zoomed crops of the images (Poland's deposit and entry into force, Chile's note including "25 ustęp b)", the United Kingdom's ratification date and its information in full) and are exact.
  Every other passage of the OCR text is unchecked OCR and nothing in this encoding rests on it.
- poz. 168 holds no reservation or declaration by Poland: Poland's own statement is the deposit of 18 March 1977 and entry into force on 18 June 1977.
  The Council of State's instrument (poz. 167, 3 March 1977) accepts the Covenant "zarówno w całości, jak i każde z postanowień w nim zawartych" with no reservation.
  So no Polish reservation or declaration touches art. 4.
- The statement of poz. 168 gives no date for the United Kingdom's information under art. 4 ust. 3 («przedstawił również», s. 388), nor the day the Covenant bound the United Kingdom; the fixtures take 20 May 1976 for the information (its place after the ratification, s. 387) and 20 August 1976 for the binding (three months after the deposit, art. 49 ust. 2), and say so (finding 5 below is conditional on that).

## Method

One session, one model (Claude Sonnet 5.5), with the `encoding-a-subject` and `writing-l4-rules` skills, from the brief.
Order for the first version: sources and OCR; the coverage table; nouns (`pakt-pojecia.l4`); one module for each paragraph (`pakt-ust1.l4`, `pakt-ust2.l4`, `pakt-ust3.l4`); the questions (`pakt-pytania.l4`); tests (`pakt-testy.l4`).
The scenarios and expected outcomes of that version were written before the first run, from the text and a calendar; the first run satisfied all 163 assertions written by then and all 42 traces matched the outcome written above them; one assertion was added afterwards, and no expected value was edited.
Then two independent passes, both by models, which this version answers: an adversarial review (3 MUST, 12 SHOULD, 10 NIT, 10 readings the fork register lacked) and an independent test pass (`tests-independent.l4`, 171 assertions and 55 traces, whose expected answers were written before its author opened the encoding).
The fix round took the review's findings in the order of the brief: the seat first, then M1 to M3, "natychmiast", S2 to S11, the nits, the missing readings.
Each finding fixed has a case in `pakt-testy.l4` or in a seat case file that fails without the fix (Checks, negative controls).
The language round then aligned the two texts phrase by phrase, found 22 departures, and made each that changes a computed answer a `Brzmienie` field with two presets and a section of paired cases, written from the register before running; the State seat was restored at the same time, with the language choice added to its questions and to the person's question on the conditions.
Three assertions of the first version failed in the first run of the new encoding because the brief flipped the default they asserted: the aim leaf (fork 12), the communication that names no date (fork 28), and the notice on the first day of the duty under fork 13, which was `REFUSED` and is now `TRUE` (fork 1).
Each was edited after that run, with a comment beside it, and none to match an answer the brief did not call for.
A final review (by a model, 2 MUST, 6 SHOULD, 13 NIT) then read this version, and the final fixes (this version) answered it: the day a termination notice may state (M1), the scope of art. 4 checked before the emergency (M2), the lower bound of an early notice (S1), the State's question on the second duty (S2), D19 and D7 reclassified (S3, S4), one statement of the default rule (S5), D11 modelled and the `czytanie` description (S6), and the nits it named; each has a case that fails without the fix; the expectations the fixes moved (the 28 February notices, the D7 and D19 presets, the day a termination notice states, the State's second-duty question) were rewritten before the run, each with a comment.
The expectation I wrote for the Polish preset in the D19 case (breached) was wrong, because the Polish «o terminie» window of D21 never closes; I corrected it after the run, with a comment.
Two more changes are not changes of expectation: the art. 7 steps now use a derogation record that names art. 7 (the review's N5, so the answer is about the right record), and the equality of `krok ze środka` with `krok poprawny` compares them without the one empty entry of discriminations that `Środek` carries.
The expected outcomes of the traces whose default changed (a notice a day late, one before the start, Chile, the United Kingdom, the second communication under the Comment's reading) and of the new cases were written from the brief and the text before running, and the void question's expectations (fork 11) were changed before the first run.
The cases from the UN depositary (2026-12-21) were written by one session (Claude Opus 5.5) in a case file of their own, with every expected outcome written above its directive, from the register and a calendar, before the first run; on the first run all 76 assertions and all 21 traces matched what was written.
The edits after that run, before the review, changed comments only (hash abbreviations, the fetch time, apostrophes as the originals print them).
A blind review by a second model (Claude Opus 5.5, without the advisor) then wrote its own expected answers from the notifications, the register and the rules before it read the case file; none disagreed with a value the file asserts or traces (its agreement on Türkiye's letter and on the day counts was not blind, as it says), and its findings (1 MUST, 9 SHOULD, 13 NIT) were answered: the further Ethiopian cases (the letter of 5 May naming no provision; the visitation rights as a derogated provision), Togo's decree day under the Polish preset, fork 15 on a record of art. 18 alone, the art. 18(3) wording on both readings, the credit, and the wording of the comments.
The 11 assertions added after the review had their expectations written above them before they were run; all 87 pass.

## Edition

The Polish text of the Covenant as published in Dz.U. 1977 nr 38 poz. 167 (type T text from the Sejm ELI API; ELI status `obowiązujący`, in force for Poland since 1977-06-18; the record's `changeDate` is 2014-12-31).
The English text is that of UNTS vol. 999, which registers it ex officio on 23 March 1976.
General Comment No. 29 is of 24 July 2001 and replaced General Comment No. 5.

## Coverage

Every paragraph, sentence and list member of art. 4, in the order of the text; the dispositions as landed.

| art. | what the text says | disposition |
| ---- | ------------------ | ----------- |
| 4(1) | "wyjątkowe niebezpieczeństwo publiczne zagraża istnieniu narodu" | encoded: `Sytuacja` field, `sytuacja uprawnia do zawieszenia` (`pakt-ust1.l4`); an input (fork 24) |
| 4(1) | "i zostało ono urzędowo ogłoszone" | encoded: the second `Sytuacja` field, a separate condition; an input (forks 23, 31) |
| 4(1) | "Państwa Strony … mogą podjąć kroki mające na celu zawieszenie stosowania zobowiązań" | encoded: `Krok` fields `jest krokiem mającym na celu zawieszenie stosowania zobowiązań`, `w skutku zawiesza stosowanie zobowiązań` and `zawiesza stosowanie zobowiązań w całości, a nie tylko je ogranicza`; `krok jest krokiem zawieszającym`, `art. 4 ust. 1 zezwala na krok`, which checks the step's scope before the emergency (D6, D7, D11; forks 12, 33, 36) |
| 4(1) | "w zakresie ściśle odpowiadającym wymogom sytuacji" | encoded: `Krok` fields `jest w zakresie ściśle odpowiadającym wymogom sytuacji` and `jest ściśle wymagany przez wymogi sytuacji`, inputs, one chosen by the text (D9; fork 10; fork 32 for the moment it is judged) |
| 4(1) | "pod warunkiem, że kroki te nie są sprzeczne z innymi ich zobowiązaniami wynikającymi z prawa międzynarodowego" | encoded: `Krok` field, an input (fork 25) |
| 4(1) | "nie pociągają za sobą dyskryminacji wyłącznie z powodu" … "rasy" | encoded: leaf `rasa` of `Podstawy dyskryminacji`; one entry of the step's list for each distinct discrimination (forks 6, 36) |
| 4(1) | … "koloru skóry" | encoded: leaf `kolor skóry` |
| 4(1) | … "płci" | encoded: leaf `płeć` |
| 4(1) | … "języka" | encoded: leaf `język` |
| 4(1) | … "religii" | encoded: leaf `religia` |
| 4(1) | … "pochodzenia społecznego" | encoded: leaf `pochodzenie społeczne`; a seventh field holds a ground the paragraph does not list (fork 7) |
| 4(2) | "Powyższe postanowienie nie upoważnia do zawieszenia stosowania postanowień artykułów" … "6" | encoded: `postanowienie jest artykułem 6` |
| 4(2) | … "7" | encoded: `postanowienie jest artykułem 7` |
| 4(2) | … "8 (ustępy 1 i 2)": ustęp 1 | encoded: `postanowienie jest artykułem 8 ustęp 1` |
| 4(2) | … "8 (ustępy 1 i 2)": ustęp 2 | encoded: `postanowienie jest artykułem 8 ustęp 2` |
| 4(2) | … "11" | encoded: `postanowienie jest artykułem 11` |
| 4(2) | … "15" | encoded: `postanowienie jest artykułem 15` |
| 4(2) | … "16" | encoded: `postanowienie jest artykułem 16` |
| 4(2) | … "18" | encoded: `postanowienie jest artykułem 18`; the eight together: `postanowienie jest wymienione w art. 4 ust. 2`, `zawieszenie tego postanowienia jest nieważne` (`MAYBE BOOLEAN`, fork 11) |
| 4(3) | "Każde z Państw Stron …, korzystające z prawa do zawieszenia stosowania zobowiązań" (who) | encoded: `Zawieszenie` record, `początek obowiązku według wykładni`, `obowiązek zawiadomienia już powstał według wykładni` (forks 3, 15, 29) |
| 4(3) | "poinformuje natychmiast" | encoded as a duty whose window is `okno obowiązku zawiadomienia`: timely on the day the duty starts under every reading, later only as judged immediate, or a breach after the last day when the reading gives a number of days: `zawiadomienie o zawieszeniu według wykładni`, `ocena natychmiastowości zawiadomienia` (forks 1, 16, 21, 22, 27) |
| 4(3) | "pozostałe Państwa Strony niniejszego Paktu" (whom) | encoded: `adresatami są wszystkie pozostałe Państwa Strony` (forks 17, 37) |
| 4(3) | "za pośrednictwem Sekretarza Generalnego Organizacji Narodów Zjednoczonych" (through whom) | encoded: `pośrednikiem jest Sekretarz Generalny` |
| 4(3) | "jakie postanowienia Paktu zostały zawieszone" (content: provisions) | encoded: `wskazano wszystkie zawieszone postanowienia`, with `nazwane postanowienie obejmuje zawieszone` (forks 9, 14) |
| 4(3) | "oraz jakie były tego powody" (content: reasons) | encoded: `podano powody` (fork 18) |
| 4(3) | "Następnie Państwo to zawiadomi" (a further communication follows) | encoded: `zawiadomienie o zakończeniu zawieszenia według wykładni`, three timings (D21; forks 2, 19, 34) |
| 4(3) | "tą samą drogą" (the same route) | encoded: the intermediary and addressee check of `zawiadomienie o zakończeniu jest kompletne według wykładni` (fork 17) |
| 4(3) | "o terminie, w którym zawieszenie przestaje obowiązywać" (the date it ceases) | encoded: the end date, the window of the second duty and its content (D21, D22; forks 2, 20, 28, 30) |
| 1, 2, 3, 5 | Part I and II: self-determination, the duty to respect and ensure, equal rights of men and women, no destruction of rights | out-of-scope: art. 2(1) is quoted only for the longer list of grounds (fork 7), and art. 5(2) is quoted only beside the consistency fork (fork 25); neither is encoded |
| 6, 7, 8 (ust. 1, 2), 11, 15, 16, 18 | the content of the rights art. 4(2) names | out-of-scope: identifiers only, as the brief pins; art. 18 ust. 3 is quoted in English (UNTS vol. 999, p. 178) in "Cases from the UN depositary", to show why naming it may be a limitation and not a derogation, and is not encoded |
| 8 ust. 3, 9, 10, 12-14, 17, 19-27 | the content of the other substantive rights | out-of-scope: a provision is an article and a paragraph number here; nothing about what it says |
| 28-45 | Part IV: the Human Rights Committee | out-of-scope: the Committee's powers are not encoded; its General Comment is an aid |
| 46-53 | Part V and VI: interpretation, ratification, entry into force | out-of-scope except art. 49 (s. 389 of poz. 168: when the Covenant binds a State, used for fork 3) and art. 53 (the authentic texts) |
| Optional Protocols | the First (communications) and the Second (abolition of the death penalty) | out-of-scope: art. 6(2) of the Second Optional Protocol makes its own art. 1 non-derogable; an aid only, not encoded |
| Constitution of 1997, arts. 228-234 | Poland's own states of emergency | out-of-scope: a domestic parallel, mentioned only; not read |
| the steps | whether an emergency exists, what a step does | out-of-scope: facts taken as input |

No row is left `deferred`.

## Forks

37 forks.
A switch is a field of `Wykładnia` or of `Wykładnia dalsza` (`pakt-pojecia.l4`), which every rule that depends on it takes as an input.
`Wykładnia` has eight fields, left as the first version had them because `tests-independent.l4` builds that record field by field and the language rejects a record built with a field left out.
`Wykładnia dalsza` holds twelve: five of type `Brzmienie` (`według tekstu polskiego` or `według tekstu angielskiego`), one for each departure of the two texts that changes an answer the encoding computes (D6, D9, D11, D21, D22: forks 12, 10, 36, 2 and 28, 30); four switches that are not departures of the two texts (the literal reading of «zawieszenie» of fork 33, the dependency of the second communication on the first of fork 19, the third reading of fork 16, and who avails itself of the right of fork 29); and three inputs, the day a State invoked art. 4 (fork 29) and the judgements of fork 1, one for each notice.
Every one is in its default position in `wykładnia domyślna` and `wykładnia dalsza domyślna` (`pakt-pojecia.l4`); the default is the English preset on the five `brzmienie:` fields, by one rule (the register, "Which preset the default equals"), and `wykładnia dalsza według tekstu polskiego` and `wykładnia dalsza według tekstu angielskiego` are the two presets (`pakt-brzmienie.l4`).
The other forks are fixed readings, or inputs where the text leaves a judgment to someone else.
For each: the readings, the text that licenses each, the one taken and why, and whether it is a switch.
"Decided by Claude 2026-12-18, pending review by an international lawyer" applies to every default.
Forks 28 to 37 are new in the fix round; the first version's forks 1, 2, 9, 11, 12, 15, 16, 17 and 22 changed in it, forks 2, 10, 12, 19, 28, 30 and 33 changed again in the language round, which converted three booleans and an enumeration of the fix round into `Brzmienie` fields and found no departure that needed a new fork (the register of departures is above the sources), and forks 1, 16, 19, 28, 30, 31, 33 and 36 changed a third time in the final fixes.

1. **"Natychmiast" / "immediately" (ust. 3, first sentence): how long is it, and what then breaches?**
   Readings: (a) the text gives no number and the word is a standard: the duty is performed by a notice that is immediate, which someone judges; (b) the same day; (c) some number of days a reader supplies.
   Text: «poinformuje natychmiast»; [EN, authentic] "shall immediately inform".
   General Comment No. 29 para. 17 repeats "immediately" and "immediate notification" without a number.
   Taken, as the default: (a), with the judgement an input like "strictly" (fork 10): `ocena, czy zawiadomienie było natychmiastowe`, a `MAYBE BOOLEAN` of `Wykładnia dalsza`, `NOTHING` while nobody has judged.
   The first version had no place for the word and answered `FULFILLED` for a complete notice five years late (the review's S1).
   What the default says: a complete notice on the day the duty starts is timely under every reading (the same day cannot be late on any cut-off); a complete notice on a later day performs the duty only if it is judged immediate, does not perform it if it is judged not immediate (the duty stands), and with no judgement the answer is `REFUSE` naming this fork, never `FULFILLED` and never `FALSE` (the trace reports a refusal).
   Switch: `granica w dniach na zawiadomienie`, a `MAYBE NUMBER`: `JUST 0` is (b), `JUST k` is (c); with a limit the last day is the start plus k, and a late or missing notification is a breach naming the State.
   What stays open, and is registered as open and not decided: with no number and no judgement a State that never notifies breaches nothing; the duty stands, and so does the answer to the person's fourth question (`REFUSE`), because a late notice may still be judged immediate.
   That includes a notice 148 days, or a year, late: the encoding refuses to call it "not immediate" without a number or a judgement, where the independent test author thinks it late under every reading (Independent pass).
   Whoever judges can supply `JUST FALSE`, and then the late notice does not perform and the duty stands; the same facts with `JUST TRUE` perform it (cases in `pakt-testy.l4`).
   The same stance applies to the second communication under the `niezwłocznie po zakończeniu` timing (fork 2), with a judgement of its own, `ocena, czy zawiadomienie o zakończeniu było natychmiastowe`: a judgement about the first notice does not accept a termination notice five years late (the final review's N2).
   A notice dated after the day it is asked about does not exist yet and counts as none (the final review's N3).
2. **When is the further communication made (ust. 3, second sentence)?**
   Readings: (E) on the date the derogation ends; (P) after the first notice, with no time stated; (G) immediately after the end.
   Text: [EN, authentic] "A further communication shall be made, through the same intermediary, on the date on which it terminates such derogation": the date fixes when the communication is made.
   Polish: «Następnie Państwo to zawiadomi tą samą drogą o terminie, w którym zawieszenie przestaje obowiązywać»: "o terminie" says what the communication is about, and "następnie" only that it follows the first; no time is stated, and "termin" can also mean a time limit.
   General Comment No. 29 para. 17: "The requirement of immediate notification applies equally in relation to the termination of derogation."
   Taken: (E), because the English is authentic (art. 53) and the Polish is a translation, and because the brief asks for a deadline that can be tested.
   (E) and (P) are the two texts and are now the field `brzmienie: o terminie` (D21): the English reads "on the date" as when, the Polish «o terminie» as what; (G) is the Comment's, not a text, and stays the value `niezwłocznie po zakończeniu` of the legacy `czas zawiadomienia o zakończeniu` in `Wykładnia`.
   `czas zawiadomienia o zakończeniu według brzmienia` (`pakt-ust3.l4`) combines the two: the legacy value, unless it is the default `w dniu zakończenia` and the Polish text is chosen, in which case it is (P).
   (E): the window is the one day, an earlier notice is a nullity reported by `l4 run`, a later one is a breach; (P): the window opens on the day of the first notice, no earlier than the day the duty starts, and never closes; (G): from the day of the end, within the fork 1 limit if there is one, and with no limit a later notice performs only as judged immediate.
   This fork is the timing alone; the content is fork 28, the dependency on the first notice fork 19, and which date ends the derogation fork 30.
3. **From when does the duty run?**
   Readings: (a) from the day of the first step; (b) from the later of that day and the day the Covenant binds the State.
   Text: "korzystające z prawa do zawieszenia stosowania zobowiązań" / "availing itself of the right of derogation": a State can avail itself of a right under the Covenant only while the Covenant binds it.
   Source: poz. 168, s. 386: Chile's state of emergency began on 11 March 1976, the Covenant came into force for Chile on 23 March 1976; the United Kingdom ratified on 20 May 1976 and, by art. 49 (s. 389), was bound three months later.
   Taken: (b), `początek obowiązku zawiadomienia`.
   The second duty obeys it too: its window opens no earlier than the day the first duty starts, and a derogation that ends before then has no second duty, which `l4 run` reports as a refusal naming this fork (the review's S3; the first version put Chile in breach on 20 March 1976, three days before the Covenant bound it).
   Not a switch.
   Under (a) Chile's duty would run from 11 March, 12 days earlier.
4. **What must the notification contain?**
   Readings: (a) the provisions and the reasons, as the text says; (b) also "full information about the measures taken and a clear explanation of the reasons for them, with full documentation attached regarding their law".
   Text: «jakie postanowienia Paktu zostały zawieszone oraz jakie były tego powody»; General Comment No. 29 para. 17: "the notification by States parties should include full information about the measures taken and a clear explanation of the reasons for them, with full documentation attached regarding their law".
   The Comment says "should" and gives the reason that "many of the notifications received in the past" were of "summary character".
   Taken: (a).
   Switch: `wymagana treść zawiadomienia`: `także opis środków i dokumentacja` adds two flags (`opisano środki`, `załączono dokumentację prawną`); on this reading the Chile and United Kingdom notices published in poz. 168 are incomplete.
5. **Does extending a derogation need a further notification?**
   Readings: (a) the text is silent; (b) yes; (c) no.
   Text: none on duration.
   General Comment No. 29 para. 17: "Additional notifications are required if the State party subsequently takes further measures under article 4, for instance by extending the duration of a state of emergency."
   A derogation from a further provision is a new derogation and the first sentence applies to it as written (a new `Zawieszenie` record); only the duration is in question.
   Taken: (a): `przedłużenie zawieszenia wymaga dalszego zawiadomienia` answers `REFUSE`, not `FALSE`.
   Switch: `dalsze środki`: `wymagają dalszego zawiadomienia` (b), `nie wymagają dalszego zawiadomienia` (c); the rule `zawiadomienie przy przedłużeniu zawieszenia` then runs the first duty from the day of the extension, or owes nothing.
   Forks 34 and 35 are the two cases of extension the Polish text and the Comment single out.
6. **"Wyłącznie" / "solely": mixed grounds.**
   Readings: (a) the discrimination must rest on one of the six grounds and on no other beside it; (b) one listed ground is enough, whatever else is also present.
   Text: «dyskryminacji wyłącznie z powodu rasy, koloru skóry, płci, języka, religii lub pochodzenia społecznego»; [EN, authentic] "discrimination solely on the ground of race, colour, sex, language, religion or social origin".
   Taken: (a), the literal reading; on it a discrimination that rests on race and on political opinion at once is not caught by the proviso.
   A step has a list of discriminations, one entry for each distinct discrimination, and the proviso is read for each entry on its own: a step that discriminates solely on race against one group and on political opinion against another is caught (the review's S5; the first version had one record for the whole step and let it through).
   Switch: `wystarcza jedna z wymienionych podstaw dyskryminacji`.
   Fork 36 is the other reading of "solely".
7. **Only the six grounds.**
   Art. 2(1) lists more than art. 4(1): beside the six it names "poglądy polityczne lub inne, pochodzenie narodowe lub społeczne, sytuacja majątkowa, urodzenie lub jakiekolwiek inne okoliczności"; art. 4(1) lists six.
   Taken: a ground outside the six, alone, is not caught by the proviso (`podstawa niewymieniona w art. 4 ust. 1` is its own field, tested alone: not caught).
   General Comment No. 29 para. 8 says that "there are elements or dimensions of the right to non-discrimination that cannot be derogated from in any circumstances", which is read in fork 8.
   Not a switch.
8. **Are there non-derogable norms beyond ust. 2?**
   Readings: (a) ust. 2 is the list; (b) it is not complete.
   Text: ust. 2 lists eight; General Comment No. 29 para. 13: "In those provisions of the Covenant that are not listed in article 4, paragraph 2, there are elements that in the Committee's opinion cannot be made subject to lawful derogation under article 4"; para. 11: some provisions "were included in the list of non-derogable provisions because it can never become necessary to derogate from these rights", so the list and the category of peremptory norms are "related to, but not identical with" each other.
   Taken: (a) as the default; one fact on the step, `narusza postanowienie, którego stosowania nie można zawiesić, a którego art. 4 ust. 2 nie wymienia`, carries (b).
   Switch: `normy nieuchylne spoza ust. 2 wyłączają dopuszczalność`.
   The person's question `czy moje prawo może zostać zawieszone` answers `NOTHING`, never `TRUE`, for an unlisted provision.
9. **A provision named without a paragraph.**
   `Postanowienie Paktu` has an article and an optional paragraph; with none named, art. 8 is taken to include paragraphs 1 and 2 (so it is caught); art. 8 ust. 3 alone is not.
   For a notification, a named provision covers a suspended one when the articles are equal and the named paragraph is none or the same: a notice that names art. 10 covers a derogation from art. 10 ust. 2, and a notice that names only ust. 2 and 3 does not cover a derogation from the whole of art. 10 (the review's M2; the first version compared whole records and put a State in breach for naming too much).
   The other reading, at its best: an article named without a paragraph tells the other States nothing about which paragraph was suspended, and the paragraph is what matters (art. 8 ust. 3 is not listed in art. 4(2) and art. 8 ust. 1 is), so a notice naming the whole article does not say which provisions were suspended and is not complete.
   The encoding does not take it, because the text asks for the provisions suspended, over-inclusive naming is no defect (fork 14), and the real notices of poz. 168 name provisions at both grains.
   Not a switch.
10. **"W zakresie ściśle odpowiadającym wymogom sytuacji" / "strictly required by the exigencies".**
    A judgment, taken as an input (`jest w zakresie ściśle odpowiadającym wymogom sytuacji`); never computed.
    The Polish says "corresponding to" and the English "required by", which are not the same test: the English is necessity, the Polish could be read as matching in either direction.
    General Comment No. 29 para. 4 says the requirement "relates to the duration, geographical coverage and material scope" of the emergency and its steps, and para. 5 asks for "careful justification" of each step.
    This is D9, and the departure changes an answer: the encoding now asks for two facts of the step, `jest w zakresie ściśle odpowiadającym wymogom sytuacji` (the Polish «odpowiadającym») and `jest ściśle wymagany przez wymogi sytuacji` (the English "required": no lesser step would do), each still an input, and the field `brzmienie: ściśle odpowiadającym wymogom sytuacji` picks which one counts; the default is the English.
    Whoever supplies the facts still judges them; the encoding never does.
    A switch (D9).
11. **A derogation from a para. 2 article: "void", "unauthorised" or both.**
    Polish: «Powyższe postanowienie nie upoważnia do zawieszenia»: ust. 1 does not authorise it.
    English: "No derogation … may be made under this provision."
    Taken: void in the sense that ust. 1 does not reach it, so the obligation stays in force (`zawieszenie tego postanowienia jest nieważne`); that is the brief's word, and the text itself says "does not authorise" or "may [not] be made", not "void".
    The answer is `JUST TRUE` for the eight and `NOTHING` for every other provision, because for the others ust. 2 is silent and ust. 1 decides on the facts of the step, which this question does not take (the review's M1; the first version answered `FALSE` for every other provision, even where no emergency existed).
    A `BOOLEAN` function of the first version's signature, `czy zawieszenie jest nieważne`, is kept for the independent test file; it answers `TRUE` for the eight and `REFUSE` for every other provision.
    Whether the State is also in breach of art. 4(2) as such, and what follows for the person, the text does not say.
    Not a switch.
12. **"Kroki mające na celu": a step's aim or its effect.**
    Polish: steps whose aim is the suspension of the application of obligations.
    English: "measures derogating from".
    This is D6.
    Taken, as the default: the English, the authentic text (the one rule for every departure, register, "Which preset the default equals"): a step is a derogating step if in effect it suspends the application of obligations (`w skutku zawiesza stosowanie zobowiązań`); the aim is not a condition.
    Switch: the field `brzmienie: kroki mające na celu zawieszenie`: with `według tekstu polskiego`, the aim (`jest krokiem mającym na celu zawieszenie stosowania zobowiązań`) is the condition (the fix round had a boolean `cel zawieszenia jest warunkiem kroku`; the language round converted it).
    A step that is not a derogating step under the chosen reading is outside art. 4, and the questions answer `REFUSE` with that reason, never `FALSE`: art. 4 does not apply to it (a limitation the right's own clause allows, or a plain violation of that article, are for other provisions).
    The first version took the Polish aim as the default with no switch, against its own rule for differences between the two texts (the review's M3).
13. **Is notification a condition of the derogation's lawfulness?**
    Readings: (a) no: ust. 1 states the conditions of the permission and ust. 3 a separate duty; (b) yes: a State that does not notify (completely and immediately) has not met the conditions it can be held to.
    Text: ust. 1 says "pod warunkiem, że" and lists two conditions, neither of them notice; ust. 3 imposes a duty on the State "korzystające z prawa".
    General Comment No. 29 para. 17: "The duty of the Committee to monitor the law and practice of a State party for compliance with article 4 does not depend on whether that State party has submitted a notification."
    Taken: (a).
    Switch: `należyte zawiadomienie jest warunkiem dopuszczalności zawieszenia`; it is read only by `państwo spełniło warunki zawieszenia według wykładni`, on the same window as the duty rule, and under it, with no limit in days and no judgement, a notice after the first day of the duty gets `REFUSE` (fork 1).
14. **Which provisions must the notification name?**
    «jakie postanowienia Paktu zostały zawieszone»: all of those suspended, not any of them (`wskazano wszystkie zawieszone postanowienia`); naming extra ones the State did not suspend is no defect; the coverage rule is fork 9.
    The United Kingdom's information (s. 388) names the provisions conditionally, "W takim zakresie, w jakim którykolwiek z tych środków jest sprzeczny z postanowieniami artykułów 9, 10 ustępy 2 i 3, …"; it is read as naming them.
    Another reading would say a notice that names a provision only to the extent a step conflicts with it does not say which provisions were in fact suspended.
    Not a switch.
15. **Does a derogation that art. 4 does not allow still trigger the duty to notify?**
    Taken: yes: the duty attaches to a State that avails itself of the right, and a State that derogates from art. 7 has purported to (trace 11 and `obowiązek zawiadomienia już powstał według wykładni`).
    The other reading, at its best: art. 4(2) says no derogation "may be made under this provision", so a State that purports to derogate from art. 7 is not availing itself of "the right of derogation" at all, because it has none for that provision; the notice duty is a duty of a State that has the right, and an act outside art. 4 is not within the scope of a notification duty written inside it.
    The reading taken answers that the duty and the permission are different things, the first attaching to the purported use, and that the other reading would let a State escape the duty by derogating invalidly.
    Not a switch.
16. **May a notification before the duty starts discharge it?**
    Readings: (a) no: before the day the State avails itself of the right (fork 3) the act is a nullity, which `l4 run` reports; (b) yes, from the first step on; (c) yes, whenever it was given, even before any step.
    Source: the United Kingdom's information came with its instrument of ratification, three months before the Covenant bound it (the dates are assumed, Sources).
    Text: ust. 3 says when the duty arises and that the State "shall immediately inform … of the provisions from which it has derogated and of the reasons by which it was actuated" («jakie postanowienia Paktu zostały zawieszone»): the content clause is in the perfect and the past, so a notice reports a derogation that has been made.
    A notice after the first step and before the Covenant binds the State reports one that has been made (the United Kingdom's, s. 388: «niniejszym zawiesza», measures already in force); a notice before any step reports none.
    Taken: (b).
    The first version took (a) and called it "the literal reading"; the nullity came from how the rule was drafted with `AFTER`, not from a word of art. 4 (the review's S7), so the word is dropped and the default flipped; the fix round then went to (c), which the final review (S1) showed reached far beyond the evidence: a complete notice dated 1 January 2020 discharged a duty whose first step was on 1 March 2026.
    Switches: `zawiadomienie przed początkiem obowiązku też go wypełnia` (`TRUE`, the default, is (b): the window opens on the first step; `FALSE` is (a): it opens on the day the duty starts) and, for (c), `zawiadomienie przed pierwszym krokiem też liczy` (`FALSE` by default; `TRUE` removes the lower bound).
    On (a) and (b) a notice before the window opens is a nullity and the duty stands, and the person's answer is `REFUSE` until the last day; after it, `FALSE` when the reading gives a number of days (the duty rule is `standing` and then `breached`) and still `REFUSE` when it does not (a late notice may yet be judged immediate).
    The duty rule and the person's answer read one function, `okno obowiązku zawiadomienia`, and so cannot disagree on any of the three.
17. **Whom must a notification address.**
    Reading taken: every other State Party on the roster, named in the notification; a notice to some of them is incomplete.
    The other reading: the notice is a communication to the Secretary-General for onward transmission, and the Secretary-General's circulation informs the others.
    For the further communication the text names no addressee at all («tą samą drogą», "through the same intermediary"); the same addressees and the same intermediary are required.
    The roster is an input (`pozostałe Państwa Strony`); the encoding does not know who the States Parties are (fork 37).
    Not a switch.
    (The first version's fork 17 also held the question which act counts as informing; that is fork 22.)
18. **"Powody" / "the reasons by which it was actuated": what counts?** (D18)
    Taken: a notification gives reasons if its list of reasons holds a reason that is not an empty string; their content is not judged.
    The English "reasons by which it was actuated" is the State's own motives; the Polish «jakie były tego powody» is neutral.
    General Comment No. 29 para. 17 wants "a clear explanation".
    Not a switch (the fork-4 switch adds a flag, not a judgment).
19. **Does the further communication depend on the first?**
    Not a departure of the two texts (D19): "A further communication shall be made" is additional to the first communication, and «Następnie Państwo to zawiadomi» ("then") follows it; both presuppose a first.
    Whether a State that never gave the first notice owes the second is a real question that both texts raise equally.
    Readings: (a) owed either way; (b) a condition on the first: with no first notice, nothing is due.
    Taken: (a), on its own ground: the second sentence puts the duty on the State that derogated, and a State that failed the first duty would otherwise be relieved of the second, an incentive no text suggests.
    Switch, outside the two presets: `drugie zawiadomienie zależy od pierwszego`, off by default; the legacy timing (P) of `Wykładnia` always reads it as (b).
    Tested: a derogation that ends with no first notice and no communication is `BREACHED` under the default and under the English preset, `STANDING` under the Polish preset (the Polish «o terminie» window of D21 never closes), and `FULFILLED` under the switch; and a second notice with no first, under the default, is `FULFILLED` on the day.
20. **Partial termination.**
    One `Zawieszenie` has one end.
    A derogation that ends for some provisions and continues for others is not modelled; whether a communication is due for each part, the text does not say.
    One would encode a partial end as a second record for the provisions that ended.
21. **Calendar days; whose clock.**
    All times are calendar days (`DATE`), with no time of day and no time zone.
    "Immediately" at the grain of a day cannot tell the same hour from the next morning, and a day in New York (the Secretary-General's seat) is not always a day at the State's own capital.
    Not a switch.
22. **Which act is "informing the other States Parties"?**
    Readings: (a) the State's own communication to the Secretary-General; (b) the Secretary-General's circulation of it.
    Source: poz. 168, s. 386: Chile's note is dated Santiago 18.VIII.1976, and the Secretary-General's note informing the States Parties is dated 5 October 1976, 196 days after 23 March 1976 against 148 for Chile's own.
    Taken: (a): the trace is stamped with the State's own act (`PARTY … DOES`).
    Under (b), with a limit of 148 days, Chile would be late (a trace shows the breach).
    Not a switch.
23. **"Urzędowo ogłoszone": must the proclamation be valid under domestic law?**
    General Comment No. 29 para. 2: "When proclaiming a state of emergency with consequences that could entail derogation from any provision of the Covenant, States must act within their constitutional and other provisions of law that govern such proclamation".
    The text says only "urzędowo ogłoszone".
    Taken: the fact is an input (`zostało ono urzędowo ogłoszone`); whether a proclamation defective under domestic law counts is not decided.
24. **"Zagraża istnieniu narodu" / "threatens the life of the nation".** (D2, D3)
    An input, never decided.
    The Polish says the existence of the nation, the English the life of it, and the Polish "wyjątkowe niebezpieczeństwo publiczne" is an exceptional public danger where the English has a public emergency.
    General Comment No. 29 para. 3: "Not every disturbance or catastrophe qualifies as a public emergency which threatens the life of the nation".
    Not a switch.
25. **"Nie są sprzeczne z innymi ich zobowiązaniami z prawa międzynarodowego".**
    An input.
    General Comment No. 29 para. 10 says that, though it does not review a State's conduct under other treaties, the Committee "has the competence to take a State party's other international obligations into account when it considers whether the Covenant allows the State party to derogate"; the encoding asks only for the fact.
    A related provision, art. 5 ust. 2, is not encoded: «Żadne z podstawowych praw człowieka uznanych lub istniejących w którymkolwiek z Państw Stron niniejszego Paktu na podstawie ustaw, konwencji, zarządzeń lub zwyczaju nie może być ograniczone ani zawieszone pod pretekstem, że niniejszy Pakt nie uznaje takich praw lub że uznaje je w węższym zakresie» (checked by eye); General Comment No. 29 para. 9 says the consistency requirement "is reflected also in article 5, paragraph 2".
    Not a switch.
26. **The person's standing.**
    Art. 2(1) protects those in a State's territory and subject to its jurisdiction; art. 4 mentions no person.
    The person's questions are about a step and a provision; whether a person is within a State's jurisdiction is not tested.
    Not a switch.
27. **Does an incomplete notification discharge the duty?**
    Taken: no.
    The duty is to inform of the provisions and of the reasons, one duty with two objects; a notice that names the provisions and gives no reasons is not performance (the event does not match), and the duty stays standing or lapses (traces 4, 4b, 9).
    The other reading: a partial notice performs the duty in part and leaves the rest owed.
    Not a switch.
28. **What must the further communication carry?** (new; D21)
    Readings: (a) only that it is made, through the same intermediary, to the other States Parties, on the day (the English text states a time, not a content); (b) also the date the derogation ends (the Polish «o terminie» makes the date the object).
    Taken: (a) as the default; a date that is stated must still be the right one, because a wrong date misinforms.
    Switch: the same field as fork 2, `brzmienie: o terminie`: with the Polish text, a communication that names no date is incomplete (`zawiadomienie o zakończeniu musi wskazywać dzień`).
    A date that is stated must be a true one: the day the derogation ceases, which the Polish text names, or, under the English text, where the date is not content, also the day of the State's act that ends it; no other (the final review's M1: the first fix required the day of the State's act, so a notice sent on that day stating the day the derogation ceases was called incomplete and the State in breach).
    The first version required the date under the English timing as well, a hybrid neither text states (the review's S2); the fix round made it a boolean of its own, and the language round folded it into D21, because «o terminie» says both what and (by saying nothing about when) the timing.
    Changes an answer: yes, the completeness of a communication with no date.
29. **Who "avails itself of the right": a State that invokes art. 4, or any State whose steps in fact derogate?** (new)
    Readings: (a) objective: the duty arises when a State takes steps that derogate (General Comment No. 29 para. 17: "the obligation of immediate international notification whenever a State party takes measures derogating from its obligations"); (b) subjective: the duty arises when the State invokes art. 4, so a State that never invokes it has no duty, and Chile's note of 18 August 1976, its invocation, is immediate by definition.
    Taken: (a), as the default.
    Switch: `kto korzysta z prawa do zawieszenia` with the input `dzień, w którym państwo powołało się na art. 4`: under (b) the duty starts on the day of invoking, no earlier than the day the Covenant binds the State, and until the State invokes it, nothing is owed.
    Changes an answer: yes, Chile's under every limit: on the invocation day, 18 August, its note is timely, and a State that never invoked owes nothing.
30. **Which date ends the derogation: the State's act or the day it ceases to have effect?** (new; D22)
    Readings: (a) the State's act of terminating it ([EN] "on the date on which it terminates such derogation"); (b) the day it ceases to have effect (the Polish «terminie, w którym zawieszenie przestaje obowiązywać», with no actor).
    A decision on 15 June to end the derogation from 30 June gives two dates.
    Taken: (a), as the default, with the English as the authentic text.
    Switch: the field `brzmienie: przestaje obowiązywać` (it was an enumeration of the fix round); with the Polish text the window of the one-day timing is 30 June in the example.
    It moves the time window only, not what a communication may state (fork 28, D21).
    Changes an answer: yes, the window of the second duty.
31. **When and how the emergency must be proclaimed.** (new, registered, not modelled in this version; D4)
    General Comment No. 29 para. 2: "Before a State moves to invoke article 4, … the State party must have officially proclaimed a state of emergency."
    `Sytuacja` has no dates and cannot gain a field, so a proclamation after the steps counts; the invocation day of fork 29 shows a way to carry dates in `Wykładnia dalsza`, not built here; whether the notice under art. 4(3) can itself be the proclamation (the United Kingdom's information declares «Sytuacja ta stanowi wyjątkowe niebezpieczeństwo publiczne w rozumieniu artykułu 4 ustęp 1», s. 388, and cites no domestic proclamation) is not decided.
    Changes an answer: yes, the person's question about the conditions for a step taken before a proclamation.
32. **Do the conditions of ust. 1 hold at the moment a step is taken, or for as long as it lasts?** (new, registered, not modelled)
    `Sytuacja` and `Krok` are timeless; General Comment No. 29 paras. 2 and 4 speak of "exceptional and temporary" measures and of "duration".
    A step that outlasts the emergency, and whether the end of the emergency obliges the State to terminate the derogation and so triggers the second communication, are not addressed.
    Changes an answer: yes, the answer to the conditions question for a step judged strictly required at its start and not at its end.
33. **"Zawieszenie stosowania" (suspension of application) against "derogating from" (a partial step).** (new; D7 and D14, weighed)
    Readings: (a) any derogation, partial included, is a «zawieszenie stosowania»; (b) only a total suspension is, so a step that narrows an obligation (such as the United Kingdom's «W takim zakresie, w jakim którykolwiek z tych środków jest sprzeczny z postanowieniami …») is outside art. 4.
    Evidence for (a), all in the Polish text and the Dz.U. publication: art. 5 ust. 2 renders "restriction upon or derogation from" as «ograniczone ani zawieszone», so «zawieszenie» is the word for "derogation"; art. 4 ust. 1 says «zawieszenie … w zakresie ściśle odpowiadającym», a suspension to a stated extent; poz. 168 prints the United Kingdom's partial derogations as «informację o zawieszeniu zgodnie z artykułem 4 ustęp 3».
    Evidence for (b): the literal sense of the noun, and the English "derogating from" being as wide as (a) does not show that the Polish is.
    Weighed (the final review's S4): the texts do not differ here, so this is not a departure and it changes no answer between the texts; it is a switch of its own, outside the presets.
    Taken: (a).
    Switch: `zawieszenie stosowania zobowiązań oznacza tylko zawieszenie w całości`, off by default, with the step fact `zawiesza stosowanie zobowiązań w całości, a nie tylko je ogranicza`; on it a partial step is `REFUSE`d.
    The consequence of (b), stated: most derogations States actually notify, including the United Kingdom's in poz. 168, would be outside art. 4; the seat layers do not offer the switch.
    The duty's trigger (the same words in ust. 3, D14) takes the derogation record as given and does not read the switch (the `Zawieszenie` record lists provisions, not steps; fork 15).
34. **Extension under the Polish second sentence.** (new, registered, not modelled)
    Fork 5 says the text is silent on extension; but if a notice stated a date on which the derogation would end, an extension changes «termin, w którym zawieszenie przestaje obowiązywać», and the Polish second sentence can be read to require notice of the new date.
    The Polish text is not silent on that case; the English is (a communication on the date on which it terminates).
    Changes an answer: yes, the extension question under the Polish reading would be `TRUE` for an extension that moves a stated end date; the encoding answers `REFUSE` (fork 5) and does not take the date stated in the first notice.
35. **New steps under provisions already notified.** (new, registered, not modelled)
    General Comment No. 29 para. 17 asks for additional notifications whenever the State "subsequently takes further measures under article 4"; the encoding handles a new provision (a new record) and a longer duration (fork 5), not a new step (say, a new detention power) under a provision already notified.
    Changes an answer: yes, whether a further notice is due for such a step.
36. **"Solely" and indirect discrimination.** (new; D11, modelled in the final fixes)
    Fork 6 reads "solely" as "no other ground beside it".
    D11 is the other question: whether a step that itself distinguishes by none of the six grounds, but whose burden falls mainly on a group set apart by one, "entails" (Polish «pociągają za sobą», to draw after it: a consequence) or "involves" (English: is part of) discrimination.
    Taken, as the default: the English, a step involves only what it itself distinguishes, so such a step is allowed.
    Switch: the field `brzmienie: nie pociągają za sobą dyskryminacji`, with the step fact `skutkiem obciąża głównie grupę wyróżnioną z powodu podstawy z ust. 1`; with the Polish text such a step is not allowed.
    A step drawn on an unlisted ground whose burden falls on no listed group is allowed under both (fork 7).
    Changes an answer: yes, computed.
37. **The roster's date.** (new, registered, not modelled)
    «pozostałe Państwa Strony» at the date of the step, of the notice, or of the Secretary-General's circulation; States became parties throughout 1976 (poz. 168 lists ratifications to 8 March 1977), and `pozostałe Państwa Strony` is one list on the derogation.
    Changes an answer: yes, whether a State that became a party between the step and the notice must have been named.

## What the Covenant turns out to say

1. **"Immediately" is not a time.**
   With no number and no judgement, a State that never notifies is never in breach by lapse, and a notice a year late is neither performance nor breach: the answer is `REFUSE`, naming fork 1.
   The duty is performed on the day it starts under every reading, and a later notice depends entirely on the judgement or the number a reader supplies (traces 2, 4b and the judgement traces).
   The same events give different answers under limits of 0, 7, 147 and 148 days.
   This is the point on which the independent test author disagrees with the encoding.
2. **The Polish and the English fix different things in the second sentence.**
   The English fixes when, the date the derogation ends; the Polish fixes what, the date, and when only by "następnie".
   The same notice, on the same facts, gives different answers (answer table B): a notice the day before the end is a nullity under (E) and under (G), and discharges under (P); a notice the day after the end is a breach under (E), and a notice on 15 July, a fortnight after, discharges under (P) and, with no limit, is refused under (G) until someone judges it.
3. **The Covenant's own published notices pass the text's test and fail the Committee's.**
   Chile's note of 18.VIII.1976 and the United Kingdom's information, both printed in Dz.U. poz. 168, name provisions and give reasons, so they are complete under art. 4(3) as written (asserted for both); under General Comment No. 29's "full information about the measures taken … with full documentation attached" they are not (asserted for both).
4. **A State can be bound after its first step.**
   Chile's state of emergency began on 11 March 1976, twelve days before the Covenant bound it (23 March 1976); its note is dated the 148th day after the Covenant bound it (asserted by calendar), and whether that is "immediately" depends entirely on fork 1: refused by default, breached under a limit of 147, not under 148 (traces), and timely on the day of invoking under fork 29's subjective reading.
5. **A notice given with the instrument of ratification precedes the duty, if the information was given with it.**
   The statement prints no date for the United Kingdom's information; if it was given on or before 19 August 1976, with the instrument of ratification (20 May 1976, s. 387-388), it precedes the day the Covenant bound the United Kingdom (20 August 1976 by art. 49, assumed from the three months).
   Whether such an early notice discharges the duty is fork 16: by default it does, and with the switch off it is a nullity and the duty stands.
6. **Art. 4(2) names eight and says nothing about the rest.**
   "Can this right be derogated from?" has no `TRUE` in the text: for the eight the answer is `JUST FALSE`; for any other provision the answer is `NOTHING`, because art. 4(1) decides on the facts of the step (asserted).
   "Is a derogation from this right void?" has no `FALSE` in the text: `JUST TRUE` for the eight and `NOTHING` for the rest (asserted).
7. **Art. 4(1) leaves out several of art. 2(1)'s grounds, and "solely" narrows it again.**
   Discrimination on political opinion, national origin, property, birth or other status, alone, is not caught by the proviso; discrimination on race and political opinion together, in one discrimination, is not "solely" on a listed ground; two separate discriminations, one solely on race, are caught (asserted all three ways).
8. **Art. 4 says nothing about what happens when para. 3 is broken.**
   Whether a State that does not notify has still derogated lawfully is the switch of fork 13, off by default; the answer to the conditions question differs by that switch only (asserted).
9. **The text does not say whether an extension needs a notice.**
   The answer is `REFUSE` until a reading is chosen (asserted by `#ASSERT REFUSED`).
10. **A step that is not a derogation is outside art. 4, and the answer is "no answer".**
    `krok jest krokiem zawieszającym` answers `REFUSE`, not `FALSE`, for a step that suspends nothing in effect (or, under the Polish switch, is not aimed at suspending): art. 4 does not say such a step is unlawful.
    The scope is checked before the emergency, so the same step answers `REFUSE` also when there is no emergency at all (the final review's M2; the fix round had it `FALSE` there).

## Answer tables

Table A: the first notice. State A derogates on Sunday 1 March 2026 and sends a complete notice on the day shown.
A cell is what `l4 run` reported for the trace; a dash is a case not run.
"Judged yes" and "judged no" are the input of fork 1.

| notice | default (no number, no judgement) | judged yes | judged no | limit 0 | limit 3 | limit 7 |
| ------ | --------------------------------- | ---------- | --------- | ------- | ------- | ------- |
| 1 March (same day) | fulfilled | — | fulfilled | fulfilled | — | — |
| 2 March (a day late) | refused (fork 1) | fulfilled | standing | breached, due 1 March | — | — |
| 8 March | — | — | — | — | — | fulfilled |
| 9 March | — | — | — | — | — | breached, due 8 March |
| 5 March | — | — | — | — | breached, due 4 March | — |
| never (waited to 1 September, or to 2 March) | standing, not a breach | standing | — | breached, due 1 March | — | — |
| naming the provisions, no reasons | standing | — | — | breached | — | — |
| naming the provisions, no reasons, then a complete notice on 6 March | refused | — | — | — | — | — |
| 28 February (before the first step, 1 March) | nullity, standing (fork 16: the window opens on the first step); fulfilled only with the third reading | — | — | — | — | — |
| 1 March, with the Covenant binding the State only from 10 April (after the first step, before the duty starts) | fulfilled (fork 16 default); nullity, standing, with the fork 16 switch off | — | — | — | fulfilled; with the switch off, standing | — |
| 1 January 2020 (long before any step) | nullity, standing; fulfilled only with the third reading (`zawiadomienie przed pierwszym krokiem też liczy`) | — | — | — | — | — |

Table B: the further communication. The derogation ends on Tuesday 30 June 2026; the first notice was on 1 March.

| notice | (E) on the date (default) | (P) after the first notice | (G) after the end, no limit | (G) after the end, limit 0 |
| ------ | ------------------------- | -------------------------- | --------------------------- | --------------------------- |
| 29 June | nullity, standing | fulfilled | nullity, standing | — |
| 30 June | fulfilled | — | — | fulfilled |
| 1 July | breached, due 30 June | — | — | breached, due 30 June |
| 15 July | — | fulfilled | refused (fork 1) | — |
| never (waited to 1 July) | breached, due 30 June | — | — | — |
| stating 29 June as the end date | not performance, then breached | — | — | — |
| stating no date (30 June) | fulfilled (fork 28) | — | — | — |

Table B2: which date ends the derogation (fork 30). The State decides on 15 June to end the derogation from 30 June.

| notice | the State's act ends it (default) | the day it ceases ends it |
| ------ | --------------------------------- | ------------------------- |
| 15 June | fulfilled | nullity, standing |
| 30 June | breached, due 15 June | fulfilled |

Table C: the two published cases of poz. 168.

| case | default | with a limit | switch |
| ---- | ------- | ------------ | ------ |
| Chile, note of 18 August 1976; duty from 23 March 1976 | refused (148 days, nobody has judged it; fork 1) | limit 148: fulfilled; limit 147: breached, due 17 August | note of 5 October (the Secretary-General's): breached under limit 148 (fork 22); invoked on 18 August (fork 29): fulfilled |
| Chile, a notice on 11 March 1976 | fulfilled (fork 16 default) | — | with the fork 16 switch off: nullity, standing |
| United Kingdom, information on 20 May 1976 (the day is assumed); duty from 20 August 1976 (assumed) | fulfilled | — | with the fork 16 switch off: nullity, standing |

Table D: the five departures that change a computed answer (the register above), and the two switches that are not departures: the same facts, the answer under each reading, as `l4 run` reported them in `pakt-testy.l4` ("RUNDA JĘZYKOWA" and "PRZEGLĄD KOŃCOWY").
"Default" is the English text.

| D | facts | English text (the default) | Polish text |
| - | ----- | -------------------------- | ----------- |
| D6 | a step with the effect of derogating and not the aim | a derogating step; art. 4(1) allows it if its conditions are met | outside art. 4 (`REFUSE`) |
| D6 | a step with the aim and no effect | outside art. 4 (`REFUSE`) | a derogating step |
| D6 (M2) | the same steps with no emergency at all | outside art. 4 (`REFUSE`), never `FALSE` | likewise, for the step without the aim |
| D9 | a step proportionate to the emergency where a lesser step would have done | not allowed (not strictly required) | allowed (corresponds) |
| D9 | a step that is necessary and does not correspond | allowed | not allowed |
| D11 | a step that distinguishes by none of the six grounds, whose burden falls mainly on a group set apart by race | allowed (the step does not itself involve discrimination) | not allowed (it entails it) |
| D21 | first notice on 1 March; the end on 30 June; on 7 July a communication stating 30 June | breached, due 30 June | fulfilled |
| D21 | the same, made on 30 June without stating a date | fulfilled | not performance; the duty stands |
| D21 | the same, made on 29 June stating 30 June | nullity, the duty stands | fulfilled |
| D22 | decision on 15 June to end the derogation from 30 June; a communication on 30 June stating 30 June | breached, due 15 June (too late for the window, which is the State's act) | fulfilled |
| D22 (M1) | the same decision; a communication on 15 June stating 30 June (true under both) | fulfilled | fulfilled |

Not departures, switches outside the presets, off by default: fork 33 (a step that only narrows an obligation is `REFUSE`d when «zawieszenie» is read literally, a derogating step otherwise); fork 19 (a derogation that ends with no first notice is breached, due 30 June, by default, and fulfilled when the second duty depends on the first).

## Cases from the UN depositary

Three notifications under art. 4(3) that the Secretary-General circulated as depositary, run through the encoding in `pakt-testy-onz.l4` (2026-12-21, UTC).
Łukasz Szoszkiewicz pointed to them in a public reply on X (`https://x.com/lszoszk/status/2134685772900979168`, read here on 2026-12-20, UTC), in this encoding's own numbering: Türkiye as "a case in the register" for D21 and D22; Ethiopia and Togo, which "name art. 18 in a derogation note", for open question 10; Togo's dates and its extension for open question 7; and the register's dates generally for what "immediately" means in State practice (open question 1).
Each was read from the depositary's original on `treaties.un.org` (Sources); Togo's original is French, and the English quoted for Türkiye and Ethiopia is their original.
No default changed, and no rule module, preset or seat layer was edited.
These facts the notifications leave open are run as separate cases, not chosen: which act of Türkiye's ended its derogation; whether Togo's first step was on 16 March or 8 April 2020, and its extension on 16 June or 3 July 2020; which of Ethiopia's two communications is the notice, whether its letter of 5 May names any provision, and whether the visitation rights it names are a derogated provision.
The others are assumed, and labelled where the case file uses them: Türkiye's first step on the day the emergency was declared, Ethiopia's on the day its emergency took effect, the addressees and the route through the Secretary-General (fork 17), Togo's list under «notamment» as complete, and Togo's notification of 17 May 2021 rather than its note of 9 October 2020.
The emergencies and the judgements of each step (forks 10, 24, 25) are assumed for the test, as everywhere in this encoding: nothing here says whether any State's measures were allowed.
In the first case for each State the derogation record lists the provisions its own notification names, so that the notification "names every provision derogated from" is true by construction and is not reported as a result; the two further Ethiopian cases are the ones where it can fail.
The day the Covenant bound each State is its ratification or accession (the status page) plus three months (art. 49 ust. 2); each falls years before the first step, so any earlier day gives the same answers.

### Türkiye, C.N.378.2018

The letter of 8 August 2018 recalls the first letter of 21 July 2016 (a state of emergency declared on 20 July 2016; arts. 2/3, 9, 10, 12, 13, 14, 17, 19, 21, 22, 25, 26 and 27) and the extensions that followed, the last for three months from 19 April 2018 by Decision no. 1182, and then says: "I hereby communicate that the State of Emergency in Turkey has ended as of 19 July 2018, at the end of the period set by the Decision no. 1182. Accordingly, the above-mentioned derogation has been terminated."
The depositary records the action as effected on 8 August 2018, 20 days after 19 July.
The letter states 19 July 2018, and the cases take that day as the day the derogation ceased, so its content is complete under every wording by construction (D21: the Polish requires that day to be stated); a stated day that is not the right one is a case of `pakt-testy.l4`.
What the English text needs is the day of the State's act that terminates the derogation (D22), and the letter names no act apart from the end of the period its own decision had set.
Two cases: (a) the act and the cessation fall on one day, 19 July, because the derogation ended when the period the State had set ran out; (b) the letter of 8 August is itself the act.
Decision no. 1182 extended the emergency and did not end it, so it is not taken as the act; the letter does not date it.
The first letter (dated 21 July 2016, a day after the declaration; the status page records the notification as received on 2 August 2016, C.N.580.2016) is not run: C.N.378.2018 gives its provisions and not its reasons.

| wording | (a) the act on 19 July | (b) the act is the letter of 8 August |
| ------- | ---------------------- | -------------------------------------- |
| the English text (the default, and the English preset) | breached, due 19 July 2018 | fulfilled |
| the Polish preset | fulfilled | fulfilled |
| D21 Polish alone (the Russian and Chinese texts: D21 like the Polish, D22 like the English) | fulfilled | fulfilled |
| D22 Polish alone | breached, due 19 July 2018 | breached, due 19 July 2018 |

Under the Polish «o terminie» the window opens with the first notice (21 July 2016) and never closes, so neither the act nor D22 matters.
Under the English "on the date" everything turns on the day D22 selects: the letter is on time only if it is itself the terminating act.
Under General Comment No. 29's "immediately" for the termination (the (G) timing of fork 2, case (a)), 20 days need a judgement or a number (open question 1): with neither, the answer is a refusal naming fork 1; judged immediate, fulfilled; with a limit of 20 days, fulfilled; with 19, breached, due 7 August 2018.

### Togo, C.N.151.2021

The note of 17 May 2021 (original French) says that the Head of State declared a three-month health emergency «à compter du 16 mars 2020» by decree no. 2020-024/PR of 8 April 2020; that after it expired on 15 June 2020 it was extended for 45 days «à compter du 16 juin 2020» by ordonnance no. 2020-003 of 3 July 2020; that the measures were «susceptibles d’impacter» rights of the Covenant, «notamment la liberté de circulation (article 12), la liberté de culte (article 18), le droit à la liberté de la personne (article 9) et le droit de réunion pacifique (article 21)»; and that the government used exceptional powers «à titre dérogatoire et temporaire».
It refers to a note verbale of 9 October 2020 that sent the documents on the measures; the depositary registers the notification under art. 4(3) as of 17 May 2021, and the cases take that day (the earlier note was not read).

| question | answer |
| -------- | ------ |
| the day the duty starts | 16 March 2020 (or 8 April 2020, the day of the decree) |
| days from it to 17 May 2021 | 427 (or 404) |
| was the duty performed "immediately", by default | refused: no number and no judgement (fork 1), under both presets and from either day |
| the same with a limit of 7 days | no; the trace is breached, due 23 March 2020 |
| the same, judged not immediate; judged immediate | no; yes (the encoding does not judge 427 days by itself) |
| is art. 18 on the list of art. 4(2); is a derogation from it void; can the person's right be derogated from | yes; `JUST TRUE`; `JUST FALSE` (art. 12, in the same note: `NOTHING` to both questions) |
| may the State take a step that suspends art. 18 (the emergency and the judgements assumed) | no, under both presets: art. 4(1) would allow it and art. 4(2) excludes it |
| may the State take a step that only limits art. 18 within its para. 3 | refused under both presets: not a derogating step, so outside art. 4 |
| does the duty to notify arise when the derogation includes art. 18 | yes (fork 15) |
| does the extension need a further notification | refused by default (fork 5); yes under General Comment No. 29 para. 17; no under the opposite switch |
| under General Comment No. 29, with a limit of 7 days from the extension | breached, due 10 July 2020 (from the ordonnance of 3 July), or due 23 June 2020 (counted from 16 June; that is ten days before the ordonnance); with no limit, refused (fork 1); under the opposite switch, fulfilled |

The void answer assumes that what Togo did about art. 18 was a derogation.
The note says the measures were liable to affect «la liberté de culte», and art. 18 ust. 3 itself allows limits on manifesting one's religion ("Freedom to manifest one's religion or beliefs may be subject only to such limitations as are prescribed by law and are necessary to protect public safety, order, health, or morals or the fundamental rights and freedoms of others", UNTS vol. 999, p. 178; the content of art. 18 is otherwise out of scope), so the same measure can be read as a limitation art. 18 permits, which art. 4 does not reach; the two steps give both answers, and which one fits Togo's measures the note does not say.
An extension that runs from a day before the act that makes it (16 June, against the ordonnance of 3 July) means that, under any limit shorter than 17 days counted from 16 June, the further notice was late before the ordonnance that made the extension.

### Ethiopia, C.N.243.2020

Two communications, both recorded by the depositary as notifications under art. 4(3).
The letter of 5 May 2020: a nationwide state of emergency "effective from 8 April 2020 for a duration of five months"; measures that "may involve a partial derogation" from the Covenant, "in particular the right to freedom of movement, the right to peaceful assembly, the freedom to manifest one’s religion or beliefs, as well as the visitation rights of accused and convicted persons"; the implementation of regulations "does not totally abrogate rights, rather puts certain limitations on the enjoyment of these rights"; the proclamations and the regulation attached.
The note verbale of 9 June 2020, which the depositary prints as "the following additional required information" on "the specific articles of the Covenant that are being subject to derogation of rights", names "Article 12", "Article 21" and "Article 18 (3)", and still no article for the visitation rights; the depositary records the action as effected on 9 June 2020.
In the first case the derogation record takes the three provisions of the note of 9 June and leaves out the visitation rights, which have no article in either communication, and the letter of 5 May, which named the rights in words, is written as naming the whole articles 12, 21 and 18.
Two further cases: the letter of 5 May naming no provision, and a record in which the visitation rights are a derogated provision that neither communication names (art. 10 as a stand-in; any article they do not name gives the same answer).

| question | answer |
| -------- | ------ |
| is art. 18 ust. 3 on the list of art. 4(2) | yes: art. 4(2) names art. 18 without a paragraph, which covers all of it |
| is a derogation from it void; can the right be derogated from | `JUST TRUE`; `JUST FALSE` |
| may the State take a step that suspends art. 18 ust. 3 | no, under both presets |
| may the State take a step that limits within art. 18 ust. 3 | refused under both presets: outside art. 4 |
| a step on art. 12 that derogates in part (the letter's "partial derogation") | a derogating step by default; refused on the literal reading of «zawieszenie stosowania» (fork 33) |
| the day the duty starts; days from it to 5 May and to 9 June | 8 April 2020; 27; 62 |
| was the duty performed "immediately", by default | refused for both communications (fork 1) |
| the same with a limit of 30 days | in the first case, yes for the letter of 5 May and no for the note of 9 June; if the letter names no provision, or if the visitation rights are a derogated provision, no for both |

Art. 18 ust. 3 is the clause that allows limits on manifesting one's religion, so a derogation "from art. 18(3)" can be read as a limitation within it, which art. 4 does not reach, or as a suspension of art. 18, which art. 4(2) excludes; Ethiopia's own words point both ways ("may involve a partial derogation", and "certain limitations on the enjoyment of these rights in the interest of public health and public safety").
On the literal reading of fork 33, a derogation its own author calls partial would be outside art. 4; that reading stays off by default.

### On `main`

The cases were run with `unstable-20261218-cd9a20f` (`l4 --version`: `unstable-20261218-cd9a20f (unstable, cd9a20f, 2026-12-18)`), `JL4_LIBRARY_PATH` unset.
On `main` build 119 the 87 assertions of `pakt-testy-onz.l4` give the same results as on `unstable`.
Of its 21 traces, 4 end differently, each a late notice that passes through a `LEST` that starts a duty (Türkiye under (G) with no number, with and without a judgement; Togo's first duty and its extension with no number): `unstable` refuses (fork 1) or, with the judgement, fulfils, and `main` leaves the duty open, the difference "Target" describes, which is gone from build 121.
The 8 breached traces name the same party and reason on both; `main` prints them without the day of the breach.

## Failures of the encoding itself: loud and silent

Loud, and teach: a `REFUSE` (every refusal names its fork); a notice before the window opens (the trace prints "before the window opened"); a type error in any module (no assertion of that module is evaluated).
Silent, answer a plain value with exit code 0, and worth the attention:

- A State that never notifies, with no number and no judgement: the trace is `standing`, not breached.
  It is a result, not an error, and `l4 run` exits 0.
- The legacy wrappers for `tests-independent.l4` (`zawiadomienie o zawieszeniu`, `ostatni dzień na zawiadomienie o zawieszeniu`, `zawiadomienie zostało przekazane należycie`, `państwo może podjąć środek zawieszający`, `państwo spełniło warunki zawieszenia`, `czy zawieszenie jest nieważne`) fix `wykładnia dalsza domyślna`; a caller that wants a switch of `Wykładnia dalsza` must call the function with `według wykładni` in its name.
- The seat layers fix `Wykładnia` and every switch of `Wykładnia dalsza` that is not one of the five `brzmienie:` fields to the defaults, and a seat picks a `brzmienie:` text only through `czytanie`; the questions that have no `czytanie` (on art. 4(2) and on the first sentence of ust. 3) cannot be asked "under the Polish text", because no departure changes their answer, and nothing says so in the answer.
- Under the default the five departures read the English text, so a reader who runs the encoding without choosing a text gets the English answer on each; the Polish answer needs the preset or `czytanie`.
- A departure registered and not modelled (D4, fork 31) gives the same answer under every text, which is wrong for one of the two; the register says which.
- A notice dated before the first step, or after the day asked about, counts as none and the answer is `REFUSE` or `FALSE` by the window; a reader who expects an early notice to count must choose the third reading of fork 16.
- `check.sh` counts assertions and not `#TRACE`s: a regression in a regulative rule moves traces and no count (the negative controls below measure the traces).
- `check.sh` has an `expected_refused` table (the commons copy of the Canada Labour Code encoding has it too) which lets `tests-independent.l4` refuse ten assertions on purpose and no other module refuse any (Checks).

## Checks

`check.sh` (target `unstable`; the brief says run it as `L4=L4_BIN L4_TARGET=unstable ./check.sh`), pasted, run after the last edit of any `.l4` file at about 00:35 UTC on 2026-12-18 (08:35 on the host's clock, UTC+8), exit status 0:

```
check.sh: the target is unstable, so the main check was skipped.
module                                    errors satisfied  failed  refused  exp.fail   exp.ref
pakt-brzmienie.l4                              0         0       0        0         0         0
pakt-fakty.l4                                  0         0       0        0         0         0
pakt-pojecia.l4                                0         0       0        0         0         0
pakt-pytania.l4                                0         0       0        0         0         0
pakt-seat-osoba-testy.l4                       0        87       0        0         0         0
pakt-seat-osoba.l4                             0         0       0        0         0         0
pakt-seat-panstwo-testy.l4                     0       102       0        0         0         0
pakt-seat-panstwo.l4                           0         0       0        0         0         0
pakt-testy.l4                                  0       306       0        0         0         0
pakt-ust1.l4                                   0         0       0        0         0         0
pakt-ust2.l4                                   0         0       0        0         0         0
pakt-ust3.l4                                   0         0       0        0         0         0
tests-independent.l4                           2       157       2       12         2        12
TOTAL (13 modules)                             2       652       2       12
(a failed assertion is also an error; any other error, or a failed or refused count that differs from the expected one, makes the run red)
checked_with: recorded 1 row(s) in encoding.json: writer unstable-20261217-dc89348 (unstable, dc89348, 2026-12-17), clean=true
```

13 modules; 2 error diagnostics, both of them the two expected failed assertions of `tests-independent.l4`; 652 assertions satisfied (306 in `pakt-testy.l4`, 87 in `pakt-seat-osoba-testy.l4`, 102 in `pakt-seat-panstwo-testy.l4`, 157 in `tests-independent.l4`); 2 failed, both expected; 12 refused, all twelve expected (`tests-independent.l4`).
`checked_at` in `encoding.json` is the UTC date: the runs of the earlier rounds were late evening UTC on 2026-12-17 and read 2026-12-17 there while the host's clock, eight hours ahead, said 2026-12-18; this run is early on 2026-12-18 by both clocks.
`#ASSERT REFUSED` counts as satisfied when the expression refuses.
`pakt-testy.l4` also holds 89 `#TRACE`s that `check.sh` does not count; each has its expected outcome written above it, and all 89 outcomes match it.
I checked that by comparing each trace's outcome with the run of the language round's version (80 traces): 75 of them kept their text, 74 with the same outcome and one with a new outcome, the notice of 28 February before the first step (fork 16: it was `FULFILLED` and is now `STANDING` with a note, the expectation rewritten above it before the run); 5 were rewritten (the three S4 traces moved to a fixture whose Covenant binds from 10 April, and the two D19 traces rewritten for the fork 19 switch, one with a corrected expectation); the 14 new ones (M1, N2, S1, fork 16 case 5c, fork 19, S4) were read one by one against the expectation written above them.
`tests-independent.l4` has 55 `#TRACE`s, 48 matching the outcome its author wrote above them and 7 not (Independent pass).

**`expected_refused`.**
This `check.sh` is the copy that `subjects/ca/canada-labour-code/encodings/solo-2026-12/check.sh` carries, which has an `expected_refused` table beside `expected_failed` (default 0 for both) and an `exp.ref` column; a refused count that differs from the expected one makes the run red, as a failed count does.
Only the two tables were edited: `tests-independent.l4` expects 2 failed and 12 refused, and no other module expects any.
(The first version's copy was the rent-support encoding's, which has no `expected_refused`: it made every refused assertion red, and the fix round added the table by hand before the commons copy was named as the precedent.)
The twelve refuse on purpose: the text gives "natychmiast" no number and nobody has judged the notice, so the encoding refuses, naming fork 1, as the fix brief requires; the `BOOLEAN` void question refuses where art. 4(2) is silent (fork 11); and two refuse because the notice they feed in is dated before the first step, which no longer discharges the duty (fork 16, the final review's S1).
They are registered one by one below (Independent pass).
`fetch-main-l4.sh` is the same copy as before, unchanged.

Negative controls: each is one deliberate fault in a scratch copy of the modules, and the numbers are the assertions that changed result and the traces whose outcome (fulfilled, breached, standing, refused) changed in `pakt-testy.l4`, then the assertions that changed in `pakt-seat-osoba-testy.l4` and in `pakt-seat-panstwo-testy.l4` (`l4 run`, unstable-20261217-dc89348).
Every fix of the fix round, of the language round and of the final fixes is here, and every one moves at least one assertion or trace.
The final fixes' controls are the last thirteen rows; the M1 row marked "pre-fix" restores the fix round's rule (a stated day must be the day the chosen D22 reading selects), the M2 row restores the order situation first, the S1 rows restore the fix round's window and remove the lower bound, the S2 row removes the fork 3 guard from the State's question, and the N2 and N3 rows restore one judgement for both notices and a notice dated after the day of judging counting.

| fault | assertions, traces (`pakt-testy.l4`) | person's case file | State's case file |
| ----- | ------------------------------------ | ------------------ | ----------------- |
| M1: the void question answers `JUST FALSE` for an unlisted provision | 7, 0 | 3 | 0 |
| M2: a named provision covers a suspended one only if the paragraphs are equal | 4, 1 | 0 | 0 |
| S1: no judgement answers `TRUE` | 4, 3 | 1 | 1 |
| S1: the late-notice branch of the duty removed (default window) | 0, 11 | 0 | 0 |
| S1: the day timely under every reading is the day before the start | 2, 15 | 2 | 6 |
| S3: no refusal for a second duty that precedes the first | 0, 2 | 0 | 0 |
| S4: the window never leaves the judgement to an assessor | 8, 11 | 7 | 2 |
| S4: the person's answer ignores the fork 16 opening | 4, 0 | 1 | 0 |
| S5: a step is caught only if all its discriminations rest on listed grounds | 24, 0 | 0 | 0 |
| S7: the fork 16 default is `FALSE` | 1, 4 | 1 | 0 |
| N3: an empty string counts as a reason | 1, 0 | 0 | 0 |
| N5: the step is not tied to the derogation record | 1, 0 | 0 | 0 |
| fork 29: the subjective switch ignored | 3, 0 | 0 | 0 |
| D6: the aim and effect field ignored (always the effect) | 8, 0 | 3 | 4 |
| D9: the correspondence and necessity field ignored (always necessity) | 3, 0 | 2 | 1 |
| D21: the timing of the field «o terminie» ignored | 0, 5 | 0 | 1 |
| D21: the content of the field «o terminie» ignored | 4, 1 | 0 | 2 |
| D22: the day field ignored (always the State's act) | 2, 3 | 0 | 0 |
| seat: the text to read by, Polish, mapped to the English preset | 0, 0 | 6 | 9 |
| seat: the art. 4(2) leaf replaced by `JUST FALSE` | 0, 0 | 11 | 0 |
| seat: the judgement `tak` mapped to `FALSE` | 0, 0 | 1 | 1 |
| art. 4(2) without art. 16 | 1, 0 | 2 | 0 |
| `religia` removed from the grounds | 1, 0 | 1 | 0 |
| the emergency's two conditions joined by `OR` | 4, 0 | 2 | 2 |
| the start as the earlier of two days | 23, 21 | 2 | 14 |
| the limit one day longer | 6, 8 | 0 | 0 |
| intermediary unchecked | 1, 1 | 1 | 1 |
| "solely" ignored | 3, 0 | 1 | 0 |
| M1, pre-fix: a stated day must be the one D22 selects | 4, 2 | 0 | 2 |
| M1: the State's act day not accepted under the English text | 2, 0 | 0 | 2 |
| M1: the Polish text must state the State's act day, not the day it ceases | 6, 5 | 0 | 4 |
| M2, pre-fix: the situation is checked before the step's scope | 5, 0 | 3 | 5 |
| S1: the window opens on the day the duty starts, not on the first step | 1, 4 | 1 | 0 |
| S1: a notice before any step counts under the default | 4, 7 | 1 | 0 |
| S1: the third reading (a notice before any step counts) ignored | 1, 1 | 0 | 0 |
| S2: the State's second-duty question without the fork 3 guard | 1, 0 | 0 | 2 |
| N2: one judgement for both notices | 0, 1 | 0 | 0 |
| N3: a notice dated after the day of judging counts | 2, 0 | 1 | 0 |
| D11: the Polish value ignored (the burden on a group never counts) | 2, 0 | 1 | 1 |
| fork 33: the literal reading of «zawieszenie» ignored | 3, 0 | 0 | 0 |
| fork 19: the second duty's dependence on the first ignored | 2, 1 | 0 | 0 |

The language round's controls for D7 and D19 (a field ignored) are gone with the fields: D7 and D19 are now the fork 33 and fork 19 rows, which are switches outside the presets.

The pairs of the language round are written so that each fails if its field is ignored: with the field ignored, one text's answer replaces the other's, and the assertion or trace written for the other text moves.
The first version's controls for faults inside the regulative rules (a guard removed, `AFTER` removed, `BEFORE` one day later, the (G) limit one day longer, the extension day not moved) were measured against the first version's rules and not repeated against the rewritten ones; the traces that move above (the start day, the limit, the window, the D19, D21 and D22 fields) are the regulative rules' coverage now.

Things that are not checked by any of this: the OCR outside the passages checked by eye; the English text beyond art. 4; the Chinese, French, Russian and Spanish texts beyond art. 4 ust. 3; the first-version controls named above.

### On `main` build 119, 2026-12-20

`L4=<unstable dev build> L4_TARGET=main L4_MAIN=<main build 119> ./check.sh`, after the port to `main` (see "Target"):

```
main build: 1.7.119 (main, 48f25ea, 2026-12-20)
TOTAL (13 modules)                             2       652       2       12                     |      2       652       2       12
checked_with: recorded 1 row(s) in encoding.json: main-check 1.7.119 (main, 48f25ea, 2026-12-20), clean=true
```

### With the cases from the UN depositary, 2026-12-21

`L4=<unstable-20261218-cd9a20f> L4_TARGET=main L4_MAIN_BUILD=119 ./check.sh`, run after the last edit of any `.l4` file (UTC 2026-12-21), exit status 0:

```
target: main. Each module is run with your l4 and with the main build below; the main columns must match.
main build: 1.7.119 (main, 48f25ea, 2026-12-20)
module                                    errors satisfied  failed  refused  exp.fail   exp.ref | errors satisfied  failed  refused  main
pakt-brzmienie.l4                              0         0       0        0         0         0 |      0         0       0        0  same
pakt-fakty.l4                                  0         0       0        0         0         0 |      0         0       0        0  same
pakt-pojecia.l4                                0         0       0        0         0         0 |      0         0       0        0  same
pakt-pytania.l4                                0         0       0        0         0         0 |      0         0       0        0  same
pakt-seat-osoba-testy.l4                       0        87       0        0         0         0 |      0        87       0        0  same
pakt-seat-osoba.l4                             0         0       0        0         0         0 |      0         0       0        0  same
pakt-seat-panstwo-testy.l4                     0       102       0        0         0         0 |      0       102       0        0  same
pakt-seat-panstwo.l4                           0         0       0        0         0         0 |      0         0       0        0  same
pakt-testy-onz.l4                              0        87       0        0         0         0 |      0        87       0        0  same
pakt-testy.l4                                  0       306       0        0         0         0 |      0       306       0        0  same
pakt-ust1.l4                                   0         0       0        0         0         0 |      0         0       0        0  same
pakt-ust2.l4                                   0         0       0        0         0         0 |      0         0       0        0  same
pakt-ust3.l4                                   0         0       0        0         0         0 |      0         0       0        0  same
tests-independent.l4                           2       157       2       12         2        12 |      2       157       2       12  same
TOTAL (14 modules)                             2       739       2       12                     |      2       739       2       12
(a failed assertion is also an error; any other error, or a failed or refused count that differs from the expected one, makes the run red)
(target main: every module has the same four counts on the main build. That rules out a module main rejects and a difference an assertion shows; it does not see a different TRACE outcome, or any difference no assertion exercises)
checked_with: recorded 2 row(s) in encoding.json: writer unstable-20261218-cd9a20f (unstable, cd9a20f, 2026-12-18), clean=true; main-check 1.7.119 (main, 48f25ea, 2026-12-20), clean=true
```

14 modules; the counts of the 13 earlier modules are those of 2026-12-18 and 2026-12-20, and `pakt-testy-onz.l4` adds 87 assertions, all satisfied on both builds.
`pakt-testy-onz.l4` also holds 21 `#TRACE`s that `check.sh` does not count; each has its expected outcome written above it, and all 21 match it on `unstable` (on `main`, see "Cases from the UN depositary").

## Independent pass

`tests-independent.l4` (171 assertions, 55 traces; sha256 `62c69374…a7699`) was written by a separate model session that wrote 90 expected answers from the brief and the sources before it opened the encoding, then read the encoding for names.
It was not edited in the fix round, and no expected value of it was changed.
Against the first version it had 160 assertions satisfied, 4 failed (lines 375, 379, 580, 761) and 7 refused (343, 361, 366, 370, 641, 693, 697), and of its 55 traces 49 matched and 6 did not (416, 421, 449, 548, 559, 706).
Against the fix round's version it had 159 satisfied, 2 failed (169, 577) and 10 refused (266, 267, 268, 361, 366, 370, 373, 641, 693, 697); of the 55 traces 49 matched and the same six did not.
Against this version it has 157 satisfied, 2 failed (169, 577) and 12 refused (266, 267, 268, 361, 366, 370, 373, 375, 379, 641, 693, 697); of the 55 traces 48 match and seven do not (416, 421, 449, 458, 548, 559, 706).
The difference from the fix round is three expectations (375, 379 and trace 458): they asserted that a notice dated the day before the first step discharges the duty, which the fix round's default allowed and the final review's S1 narrowed; see the table below.
`check.sh` expects exactly that: `expected_failed` 2, `expected_refused` 12 (Checks).
The file's line 5 cites a scratch file of its author's session, `expected.md` (the answers written before it read the encoding), which is not deposited, and the file cannot be edited, so that citation leads nowhere in this folder.
A refusal is a different answer from the test author's `FALSE`, not a wrong one; each is classed below as an encoding error (fixed, and how), a test-author error (why, citing the text) or a genuine ambiguity (the fork).
None is classed a test-author error: the file asserts what the first version, or a reading the text leaves open, said.

Encoding errors, fixed; their assertions now pass:

| lines | scenario | what was wrong | how it was fixed |
| ----- | -------- | -------------- | ---------------- |
| 343 | S49: a complete notice on the day the duty starts, no number | the encoding had no place for "natychmiast" and refused for every date, the same day included | the review's S1: the day the duty starts is timely under every reading, so `TRUE` |
| 375, 379, 761 | S58 ADV-A, S75 GATE-B with S58 ADV-A, S87 BIND-B: the person's answer for a notice before the duty starts, under the fork 16 switch | the person's helper had its own copy of the timing and ignored the switch the duty rule honoured | the review's S4: one function, `okno obowiązku zawiadomienia`, read by the duty rule and by the person's answer; the helper now takes the switch from the reading (761 passes now; 375 and 379 changed again in the final fixes, see the ambiguities below) |
| 580 | S67, English wording: a communication that names no end date is complete | `zawiadomienie o zakończeniu jest kompletne` took no reading and applied the Polish content requirement under the English timing | the review's S2 and fork 28: the content requirement is a switch, off by default; this makes 577, its Polish twin, fail by construction |

Genuine ambiguities, each registered, whose assertions or traces still differ:

| lines | scenario | the file expects | the encoding answers | fork, and why it stays |
| ----- | -------- | ---------------- | -------------------- | ---------------------- |
| 169 | S06b: a step whose aim is not suspension is not a derogation | `FALSE` (the aim is a condition) | `TRUE` | 12: the file asserts the first version's default, the Polish aim; the English text, authentic, is the default now (D6) and the aim is the Polish value of the field `brzmienie: kroki mające na celu zawieszenie`, and under the switch the answer is `REFUSE` (art. 4 does not reach the step), not `FALSE`, so the assertion would still fail |
| 577 | S67, Polish wording: a communication that names no end date is incomplete | `FALSE` (complete) | `TRUE` (complete) | 28: one function takes no reading in the file's signature; the file asserts both the Polish (577) and the English (580) answer, and the author notes that only one can hold; the English is the default, the Polish is the value of the field `brzmienie: o terminie` (D21), which also moves the timing |
| 266, 267, 268 | S35: `NOT (czy zawieszenie jest nieważne …)` for art. 8 ust. 3, art. 9, art. 19 | `FALSE` (`BOOLEAN`) | `REFUSE` | 11: the file asserts the first version's `FALSE` for the provisions art. 4(2) does not name; the text is silent there, ust. 1 decides on the facts, and the review's M1 requires `NOTHING` (the `MAYBE` function) and `REFUSE` (the legacy `BOOLEAN` one) |
| 361, 366, 370, 693, 697 | S52 (148 days late), S53 (a year late), S56 (never notified, a year on), S81 (Chile's note, 148 days; the Secretary-General's note, 196 days), no number | `FALSE` (late under every reading) | `REFUSE` | 1: no number, no judgement; the encoding refuses to call a late notice "not immediate" without one, as the fix brief requires; with a number the file and the encoding agree everywhere, and a judgement of `JUST FALSE` makes the answer `FALSE`, which the frozen file cannot supply |
| 375, 379, trace 458 | S58 ADV-A, S75 GATE-B with S58 ADV-A: a complete notice dated 28 February, the day before the first step (1 March), with the fork 16 switch `TRUE` | `TRUE` and `FULFILLED` (an advance notice discharges the duty) | `REFUSE` until the last day (375, 379), `STANDING` with the note "before the window opened" (458) | 16 and the final review's S1: the window now opens on the first step, so a notice before any step does not count (it would report a derogation not yet made); the file's reading is the third, `zawiadomienie przed pierwszym krokiem też liczy`, off by default; with it the same notice, put through `zawiadomienie zostało przekazane należycie według wykładni` and the duty rule on the same facts, is `TRUE` and `FULFILLED` (run for this table; the file's own signatures cannot carry the switch) |
| 641 | S75 GATE-B: a derogation never notified, a year on, notification made a condition, no number | `FALSE` (conditions not met) | `REFUSE` | 1 and 13: the same |
| 373 | S58 ADV-B: a complete notice the day before the duty starts, the day it is given, 3 days, fork 16 switch off | `FALSE` | `REFUSE` | 16 and the review's S4: until the last day (4 March) the duty rule is `standing`, not breached, and a valid notice can still come; the answer is `FALSE` only after the last day (asserted in `pakt-testy.l4`) |
| traces 416, 421, 706 | S52, S53, S81: a late complete notice, no number | `BREACH` | refused | 1 |
| trace 449 | S56: never notified, waited a year, no number | `BREACH` | standing | 1 |
| traces 548, 559 | S65, S66: the second communication a year late, and never given, under `niezwłocznie`, no number | `BREACH` | refused (548), standing (559) | 1 (the same stance for the second communication) |

The test author's own verdict on the extremes is that the encoding is wrong at them, and that "148 days, a year and never are late under every reading".
That may be right as a matter of State practice; the Covenant's text gives no number, the encoding does not invent one, and the brief for the fix round is explicit that the answer is `REFUSE` naming fork 1, never `FULFILLED`.
So the disagreement stays registered, with the one thing that would resolve it: someone who judges the notice (the input of fork 1), or a number (the switch).
The file's `Wykładnia` has no field for the judgement, and the wrappers that keep its signatures fix `wykładnia dalsza domyślna`, so these twelve cannot be answered from that file until it is regenerated against this version.

## Open questions for an international lawyer

1. Is "immediately" in art. 4(3) a number of days in State practice, or a standard?
   Is a State that never notifies in breach of art. 4(3), and from when?
   Who judges whether a given notice was immediate, and does 148 days, or a year, need any judgement at all?
   Real cases: Togo's notification, 427 days after the day its emergency ran from; Ethiopia's two communications, 27 and 62 days; Türkiye's further communication, 20 days after the end (Cases from the UN depositary).
2. What does the further communication carry, and when is it made: the English "on the date on which it terminates" or the Polish "o terminie"?
   Which date ends the derogation: the State's act or the day it ceases?
   A real case: Türkiye's letter of 8 August 2018 on an emergency that "has ended as of 19 July 2018" is on time under the Polish text, and under the English only if the letter is itself the terminating act (Cases from the UN depositary).
   Which of the five authentic texts governs when they differ, now that they differ here: on «o terminie» (D21) the French and the Spanish read like the English and the Russian and the Chinese like the Polish, while on the day that ends a derogation (D22) all five read like the English (register)?
3. Does a notification have to precede or follow the steps, and does a notice given with an instrument of ratification (the United Kingdom, 20 May 1976, if that was the day) count?
4. Is a notification a condition of a derogation's lawfulness, or an independent duty?
5. Does a State "avail itself of the right" by invoking art. 4 or by taking steps that derogate?
6. How far does General Comment No. 29 bind in what it says about the notification's contents (para. 17 "should") and about non-derogable elements beyond para. 2 (paras. 11 to 16)?
7. Does an extension of a state of emergency need a further notification?
   Does a partial end?
   A real case: Togo's extension, made by an order of 3 July 2020 and running from 16 June, notified on 17 May 2021 (Cases from the UN depositary).
8. Does the Polish "kroki mające na celu" (steps whose aim is the suspension) narrow art. 4(1) against the English "measures derogating"?
   Does «zawieszenie stosowania zobowiązań» cover a step that only narrows an obligation, as art. 5 ust. 2 and poz. 168 suggest (fork 33)?
9. Does a step that discriminates on a listed ground and on another ground at once escape the proviso, and is "solely" about the grounds drawn or about the burden?
10. Is a derogation from a provision art. 4(2) names void, or only unlawful?
    And when a notification names art. 18, as Togo's does («la liberté de culte (article 18)») and Ethiopia's does ("Article 18 (3)"), is that a derogation from it at all, or a limitation art. 18 ust. 3 itself allows (Cases from the UN depositary)?
11. At D6, D9 and D11, do the Chinese, French, Russian and Spanish texts side with the English or with the Polish (at D21 and D22 they were read: register), and does State practice settle any of the five departures that change a computed answer?
    Is "life of the nation" against «istnieniu narodu» (D3) a real difference?

## Not done

- No human review; neither of the two earlier model passes nor the final review has read this version.
- The Chinese, French, Russian and Spanish authentic texts were read at art. 4 ust. 3 only, by two models; no native reader of any of them has checked the reading.
- The OCR outside the passages named under Sources was not checked.
- Whether an emergency exists, whether a step is strictly required and whether it is consistent with other obligations are never decided.
- Partial termination (fork 20) and the person's jurisdiction (fork 26) are not modelled; neither are forks 31, 34, 35 and 37, which are registered with the answer each would change (fork 36, D11, is modelled now).
- The roster of States Parties is a fixture (`Państwo B`, `Państwo C`), not the list of 1976.
- Art. 25 "ustęp b)" (Chile) is the whole of art. 25 in the fixture; the lettered point cannot be written in `Postanowienie Paktu`.
- The Secretary-General's own duties (to circulate) are not encoded; the text puts none on him and no seat is written for him.
- `tests-independent.l4` was not regenerated; its remaining disagreements (2 failed, 12 refused, 7 traces) are registered one by one (Independent pass).
- The cases from the UN depositary rest on three notifications read by a model, Togo's in French; no human, and no French reader, has checked the readings.
  The independent test pass and the reviews of the earlier rounds did not see them; one blind review by a model did, and its findings are answered (Method).
- The register of departures compares the Polish with the English; the other four authentic texts were compared at D21 and D22 only.
  One departure that changes an answer is registered and not modelled in this version (D4, fork 31: `Sytuacja` cannot gain a field, and the proclamation and revocation days were not carried in `Wykładnia dalsza`), and three change only what the person supplying an input fact must judge (D2, D3, D18).
  The five forked departures were chosen by whether a function of the encoding can return different values for the same facts under the two texts; a different test would give a different count.
- The seat layers' identifiers for the State are masculine singular («moje», «podjąłem») where the State is feminine in Polish and the text speaks of it impersonally («Państwo»); the review's N5 suggested impersonal wording, which was not done for the identifiers because renaming them touches every module, the case files and NOTES for a stylistic gain, and the `@desc` and `@nlg` texts are the part a reader sees.
- The identifier `ostatni dzień w terminie przy każdym odczytaniu` keeps «odczytaniu» (the review's N5 prefers «rozumieniu», and the free text now says that); it is a field name that the case files and NOTES cite.

