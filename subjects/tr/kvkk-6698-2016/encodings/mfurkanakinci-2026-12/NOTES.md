# NOTES — Turkish Personal Data Protection Law (KVKK, Law No. 6698)

**Status.**
Draft, not legal advice.
The encoding was written by the contributor, `mfurkanakinci`.
Commons reviewed it on 2026-12-22 with the help of Claude, an AI model, and made the changes listed under "Changes made on review (2026-12-22)" below, as separate commits on top of the contributor's own commit.
No Turkish lawyer has read the encoding or the review, so every reading of Turkish law in this file is a question for one.
A ruling that Claude made on review reads "decided by Claude 2026-12-22, pending Meng's review".

## Scope

The encoding answers, over the deposited text of Law No. 6698 (`../../registers/source-bundle/tr-6698-tr.txt`) and the historical deposit (`../../registers/source-bundle/tr-6698-historical-tr.txt`):

1. whether a consent is valid explicit consent (Art. 3(1)(a));
2. whether processing of general personal data has a legal basis (Art. 5(1)-(2));
3. whether processing of special-category personal data has a legal basis, and the Board's security measures are taken (Art. 6(1), (3), (4)), under the original text before 2024-06-01 and as amended by Law No. 7499 Art. 33 from that day;
4. whether the person may complain to the Board (Art. 13(2), first sentence, for its 30 days only; Art. 13(3), first sentence, for the one fact that a refusal is part of the answer; Art. 14(1)-(2));
5. from the controller's seat, whether a controller may add an explicit-consent clause when an Art. 5(2) ground already applies (Fork F2).

The questions of 2 and 3 test the legal basis (for Art. 6, also the security measures of 6(4)) and no other requirement of the Law.

Deposited but not encoded: the definitions of Art. 3(1) other than (a), Art. 11, Art. 13(1), the rest of Art. 13(3), the fee sentence of Art. 13(2), Art. 14(3), and the commencement of articles of Law No. 7499 other than its Art. 33.
The coverage table says why for each.
Neither deposited nor encoded: cross-border transfers (Art. 9), erasure and destruction (Art. 7), VERBİS registration (Art. 16) and administrative fines (Art. 18).

## Seats

1. **Data subject (*ilgili kişi*), the required seat (`tr-6698-seat.l4`):** explicit consent validity, lawfulness of processing general data, lawfulness of processing special-category data by date, and eligibility to complain to the Board.
2. **Data controller (*veri sorumlusu*), a further seat (`tr-6698-seat-controller.l4`):** whether an explicit-consent clause is permissible when an Art. 5(2) ground applies (Fork F2), exposing all seven Art. 5(2) grounds.

Defaults of the guide (section 4) that were looked at on review: the Board's security measures under 6(4) are an input (`board security measures taken`), not a guess, which is the guide's default for a judgment the law hands to someone else; the elements of consent are asked as facts.
The other defaults were not checked one by one, and no departure from them was looked for.

## Method

The contributor's method is recorded only in `encoding.json` (`not_reviewed`: "Draft encoding prepared from Mevzuat Bilgi Sistemi extract"), and in the `-- src:N |` quotations of the deposit in the modules' comments.
The review ran every module on three `l4` builds, read each rule against the words of the deposited article, asked the complaint rule questions with facts of the reviewers' own, and made each correction as a test first (its expected value taken from the article's words, never from the code) and then the fix.
No independent test pass in the sense of step 8 of the encoding skill was run on the contributor's work, and none on review: the tests added on review were written by the session that made the fixes, from the review's findings.

## Edition encoded

Consolidated text of Law No. 6698 (accepted 2016-03-24, Official Gazette No. 29677 of 2016-04-07) as deposited from the Mevzuat Bilgi Sistemi, with the original text of Art. 6 and Law No. 7499 (accepted 2024-03-02, Official Gazette No. 32487 of 2024-03-12) Arts. 33 and 40 in the historical deposit.
The two deposits' `.meta.json` files say where and when each was fetched.
One article has two vintages: Art. 6, before and from 2024-06-01 (see Amendment A1).
No other article is encoded in two vintages.

## Coverage table

One row per paragraph of every deposited article; line numbers are those of the deposit file named above each block.
`encoded` means a rule or input reads it; `inert` means the text is a heading, an office or a repealed paragraph that does nothing in a rule; `out-of-scope` carries its reason.
No row is `deferred`.

### `tr-6698-tr.txt`

| Provision | Lines | Opening words | Disposition | Where it is used, or why not |
|---|---|---|---|---|
| Title and dates | 1-2 | Kişisel Verilerin Korunması Kanunu (6698 sayılı Kanun) | inert | Title, number and dates; the enactment and Official Gazette dates are in the header of `tr-6698-domain.l4` (its line 4) only, no other module states them, and no rule uses them. |
| Art. 3 heading | 4 | Tanımlar | inert | Heading. |
| Art. 3(1) opening and closing words | 6, 18 | Bu Kanunun uygulanmasında; … ifade eder. | inert | Introduce the list of defined terms; no rule reads them. |
| Art. 3(1)(a) | 7 | Açık rıza | encoded | `Article 3(1)(a): is explicit consent valid`: three conjunctive leaves (specific subject, prior information, free will). |
| Art. 3(1)(b) | 8 | Anonim hâle getirme | out-of-scope | No question asks whether data has been anonymised: the encoding takes the data as personal data and does not ask what makes it cease to be. |
| Art. 3(1)(c) | 9 | Başkan | inert | Names the President of the Authority; no rule reads it. |
| Art. 3(1)(ç) | 10 | İlgili kişi | out-of-scope | Whether a person is a data subject is not tested: the data subject's seat takes the user as the data subject. |
| Art. 3(1)(d) | 11 | Kişisel veri | out-of-scope | Whether information is personal data is not tested: every question presupposes that it is. |
| Art. 3(1)(e) | 12 | Kişisel verilerin işlenmesi | out-of-scope | Whether an operation is "processing", including the limb for non-automatic means that are part of a data filing system, is not tested: every question presupposes that it is. |
| Art. 3(1)(f) | 13 | Kurul | inert | Names the Board; the Board appears in 6(4) as the source of the security measures (an input) and in Art. 14, and no rule reads the definition. |
| Art. 3(1)(g) | 14 | Kurum | inert | Names the Authority; no rule reads it. |
| Art. 3(1)(ğ) | 15 | Veri işleyen | out-of-scope | No question concerns a data processor acting on a controller's behalf. |
| Art. 3(1)(h) | 16 | Veri kayıt sistemi | out-of-scope | Whether a record system is a data filing system is not tested (see 3(1)(e)). |
| Art. 3(1)(ı) | 17 | Veri sorumlusu | out-of-scope | Whether a person is a controller is not tested: the controller's seat takes the user as the controller. |
| Art. 5 heading | 20 | Kişisel verilerin işlenme şartları | inert | Heading. |
| Art. 5(1) | 22 | Kişisel veriler ilgili kişinin açık rızası olmaksızın işlenemez. | encoded | Processing needs valid explicit consent unless a ground of 5(2) applies: the consent leaf of `Article 5: assess general personal data processing`, tried after the seven grounds. |
| Art. 5(2) opening words | 23-24 | Aşağıdaki şartlardan birinin varlığı hâlinde … | encoded | Any one ground suffices; when several hold the answer names the first in the order of the text. |
| Art. 5(2)(a) | 25 | Kanunlarda açıkça öngörülmesi. | encoded | One leaf, `expressly provided for by laws (Art. 5(2)(a))`. |
| Art. 5(2)(b) | 26-28 | Fiili imkânsızlık nedeniyle … | encoded | One leaf, life or bodily integrity under impossibility. |
| Art. 5(2)(c) | 29-30 | Bir sözleşmenin kurulması veya ifasıyla … | encoded | One leaf, contract necessity. |
| Art. 5(2)(ç) | 31 | Veri sorumlusunun hukuki yükümlülüğünü … | encoded | One leaf, controller's legal obligation. |
| Art. 5(2)(d) | 32 | İlgili kişinin kendisi tarafından alenileştirilmiş olması. | encoded | One leaf, made public by the data subject. |
| Art. 5(2)(e) | 33 | Bir hakkın tesisi, kullanılması veya korunması … | encoded | One leaf, establishment, exercise or protection of a right. |
| Art. 5(2)(f) | 34-35 | İlgili kişinin temel hak ve özgürlüklerine … | encoded | One leaf, legitimate interest without harming fundamental rights; the balancing is the user's answer, not computed. |
| Art. 6 heading | 37 | Özel nitelikli kişisel verilerin işlenme şartları | inert | Heading. |
| Art. 6(1) | 39-42 | Kişilerin ırkı, etnik kökeni … | encoded | As one input of two values, `data kind` (health or sexual life; any other special category), because the original 6(3) treats the two differently; whether data falls in the list is not tested. The label of the second value paraphrases the list and does not mention "sect or other beliefs" (mezhebi veya diğer inançları) or "security measures" (güvenlik tedbirleri); the value is chosen by the user, so no answer depends on the label. |
| Art. 6(2) | 43 | (Mülga:2/3/2024-7499/33 md.) | inert | Repealed from 2024-06-01 by Law No. 7499 Art. 33; its original text is in the historical deposit (line 3) and is encoded there (see below). |
| Art. 6(3) opening and closing words | 44-45, 65 | Özel nitelikli kişisel verilerin işlenmesi yasaktır. Ancak … halinde mümkündür. | encoded | Processing is forbidden unless one of (a)-(g) holds: `post7499Answer`, for processing dates from 2024-06-01. |
| Art. 6(3)(a) | 46 | İlgili kişinin açık rızasının olması, | encoded | The consent leaf of Art. 3(1)(a). |
| Art. 6(3)(b) | 47 | Kanunlarda açıkça öngörülmesi, | encoded | One leaf (see Fork F3 for the earlier period). |
| Art. 6(3)(c) | 48-50 | Fiili imkânsızlık nedeniyle … | encoded | One leaf, life or bodily integrity under impossibility. |
| Art. 6(3)(ç) | 51-52 | İlgili kişinin alenileştirdiği kişisel verilere ilişkin … | encoded | One leaf, made public by the data subject and in line with the intent to make it public. |
| Art. 6(3)(d) | 53 | Bir hakkın tesisi, kullanılması veya korunması için zorunlu olması, | encoded | One leaf. |
| Art. 6(3)(e) | 54-57 | Sır saklama yükümlülüğü altında bulunan kişiler … | encoded | One leaf, public health and health services by persons under a duty of secrecy or authorised bodies. |
| Art. 6(3)(f) | 58-59 | İstihdam, iş sağlığı ve güvenliği … | encoded | One leaf, employment, occupational safety, social security, social services and assistance. |
| Art. 6(3)(g) | 60-64 | Siyasi, felsefi, dini veya sendikal amaçlarla kurulan … | encoded | One leaf, with its conditions (law and purposes, limited to the field of activity, not disclosed to third persons, current or former members or regular contacts) asked as one fact. |
| Art. 6(4) | 66-67 | Özel nitelikli kişisel verilerin işlenmesinde, ayrıca Kurul tarafından belirlenen … | encoded | The security gate, tried first for both periods; the Board's measures are one yes-or-no input. |
| Art. 11 heading | 69 | İlgili kişinin hakları | inert | Heading. |
| Art. 11(1), (a)-(ğ) | 71-87 | Herkes, veri sorumlusuna başvurarak kendisiyle ilgili … | out-of-scope | The nine rights (to learn whether data is processed, to ask for information, to learn the purpose, to know the recipients, to ask for correction, to ask for erasure, to have third parties told, to object to an automated result, to claim compensation) are what an application under Art. 13 asks for. The encoding takes "applied to the controller" as one yes-or-no input and does not ask or answer what was requested, so none of the nine is encoded, and none of their conditions is. |
| Art. 13 heading | 89 | Başvuru, Şikâyet ve Veri Sorumluları Sicili | inert | Heading. |
| Art. 13(1) | 91-92 | İlgili kişi … taleplerini yazılı olarak veya Kurulun belirleyeceği diğer yöntemlerle veri sorumlusuna iletir. | out-of-scope | The encoding asks whether an application was made, not whether it met the form of 13(1) (in writing, or by a method the Board sets); the Board's methods are not in the deposit. |
| Art. 13(2), first sentence | 93-94 | Veri sorumlusu başvuruda yer alan talepleri … en geç otuz gün içinde ücretsiz olarak sonuçlandırır. | encoded | Only the 30 days are used: the input `controller responded within 30 days` and, when the controller has not answered, "controller still within its 30-day statutory response period" up to day 30. "En kısa sürede" (as soon as possible, by the nature of the request) and "ücretsiz" (free of charge) are not tested. |
| Art. 13(2), second sentence | 94-95 | Ancak, işlemin ayrıca bir maliyeti gerektirmesi hâlinde … | out-of-scope | The fee that may be charged under the Board's tariff is not asked, and the tariff is not in the deposit. |
| Art. 13(3), first sentence | 96-97 | Veri sorumlusu talebi kabul eder veya gerekçesini açıklayarak reddeder ve cevabını … bildirir. | encoded | Only that a refusal is part of the answer is used: with no answer (`controller responded` FALSE), `response unsatisfactory or rejected` cannot be TRUE. That `controller responded within 30 days` cannot be TRUE with no answer either follows from that input's own wording ("If the controller answered, ..."), not from Art. 13(3). The Art. 14 rule refuses both combinations. The form of the notification (in writing, or electronically) is not tested. |
| Art. 13(3), the rest | 97-99 | … Başvuruda yer alan talebin kabul edilmesi hâlinde veri sorumlusunca gereği yerine getirilir. Başvurunun veri sorumlusunun hatasından kaynaklanması hâlinde alınan ücret ilgiliye iade edilir. | out-of-scope | The performance of an accepted request and the refund of a fee are not asked. |
| Art. 14 heading | 101 | Kurula şikâyet | inert | Heading. |
| Art. 14(1) | 103-106 | Başvurunun reddedilmesi, verilen cevabın yetersiz bulunması veya süresinde başvuruya cevap verilmemesi hâllerinde … | encoded | `Article 14: can data subject file a complaint with the KVKK Board`: the three grounds (refusal, insufficient answer, no answer in time), 30 days from learning of the answer and in any case 60 days from the application. |
| Art. 14(2) | 107 | 13 üncü madde uyarınca başvuru yolu tüketilmeden … | encoded | Read as: an application was made and either the controller answered or the 30 days have run (see Open question 5). |
| Art. 14(3) | 108 | Kişilik hakları ihlal edilenlerin, genel hükümlere göre tazminat hakkı saklıdır. | out-of-scope | A reservation of the right to compensation under the general provisions, which are not deposited; no question asks about compensation. |

### `tr-6698-historical-tr.txt`

| Provision | Lines | Opening words | Disposition | Where it is used, or why not |
|---|---|---|---|---|
| Heading | 1 | 6698 sayılı Kanun İlk Metni (Kabul: 24/3/2016, RG: 7/4/2016-29677) | inert | Heading of the original text. |
| Original Art. 6(1) | 2 | MADDE 6- (1) Kişilerin ırkı … | encoded | The same words as 6(1) of the present text (compared word by word after squeezing whitespace); used through `data kind`. |
| Original Art. 6(2) | 3 | Özel nitelikli kişisel verilerin, ilgilinin açık rızası olmaksızın işlenmesi yasaktır. | encoded | Before 2024-06-01 consent suffices: `pre7499Answer` answers `lawful based on valid explicit consent` for a valid consent. |
| Original Art. 6(3) | 4 | Birinci fıkrada sayılan sağlık ve cinsel hayat dışındaki kişisel veriler … | encoded | `pre7499Answer`: other special categories without consent only where laws provide (Fork F3); health and sexual life only for the listed purposes by those under a duty of secrecy or authorised bodies. |
| Original Art. 6(4) | 5 | Özel nitelikli kişisel verilerin işlenmesinde, ayrıca Kurul tarafından belirlenen … | encoded | The same words as 6(4) of the present text; the security gate applies to both periods. |
| Stray heading | 6 | Kişisel verilerin silinmesi, yok edilmesi veya anonim hâle getirilmesi | inert | Deposit artefact (see "Deposit artefacts"): the heading of the next article of the Law. Nothing reads it. |
| Law No. 7499 heading | 8 | 7499 sayılı Kanun (Kabul: 2/3/2024, RG: 12/3/2024-32487) | inert | Heading. |
| Law No. 7499 Art. 33, first sentence | 9 | … 6 ncı maddesinin ikinci fıkrası yürürlükten kaldırılmış ve üçüncü fıkrası aşağıdaki şekilde değiştirilmiştir. | encoded | The repeal of 6(2) and the replacement of 6(3): the date boundary `Law 7499 Article 6 effective date`. |
| Law No. 7499 Art. 33, new 6(3) | 10-19 | Özel nitelikli kişisel verilerin işlenmesi yasaktır. Ancak … | encoded | The same words as 6(3) of the present text (compared word by word after squeezing whitespace); `post7499Answer`. |
| Law No. 7499 Art. 40, opening words and (a) | 21-22, 26 | Bu Kanunun; a) 1 inci, 2 nci , 3 üncü, … 33 üncü … maddeleri 1/6/2024 tarihinde, … yürürlüğe girer. | encoded | The articles it names are articles of Law No. 7499, not of Law No. 6698, so its "13 üncü" and "14 üncü" are not Arts. 13 and 14 of the Law. Art. 33 of Law No. 7499 comes into force on 2024-06-01, and only that is used. |
| Law No. 7499 Art. 40, (b), (c), (ç) | 23-25 | b) 37 nci maddesinin birinci, ikinci … | out-of-scope | Commencement of other articles of Law No. 7499, none of which is encoded. |

## Fork register

### Amendment A1 — Article 6, Law No. 7499 Art. 33 (the contributor's "Fork F1")

This is not a fork: the deposited text fixes the date.

- **Text:** Law No. 7499 Art. 33 repealed Art. 6(2) and replaced Art. 6(3) (`tr-6698-historical-tr.txt:9-19`; `src:43-65`), and its Art. 40(a) puts Art. 33 into force on 1/6/2024 (`tr-6698-historical-tr.txt:22`).
- **Effect:** before 2024-06-01 the original text applies; from that day, 6(3)(a)-(g) apply to every special category (see the answer table).
  Tested on 2024-05-31 and 2024-06-01 in `tr-6698-tests.l4` and `tr-6698-tests-review.l4`.

### Fork F2 — Obtaining explicit consent when a statutory basis under Art. 5(2) already applies

- **Reading A (`strict Board practice: consent clause invalid when statutory basis applies`):** a controller that asks for explicit consent when an Art. 5(2) ground already governs misleads the person, so a bundled consent clause is invalid.
  The contributor attributes this to "established KVKK Board jurisprudence"; **no decision is identified in the deposit.**
  No text of the deposit says it.
- **Reading B (`textual reading: valid explicit consent suffices alongside statutory basis`):** Art. 5(1) says personal data "açık rızası olmaksızın işlenemez" (cannot be processed without explicit consent), and the opening words of 5(2) say that where a ground exists processing is possible "ilgili kişinin açık rızası aranmaksızın" (without seeking the person's explicit consent) (`src:22-24`); neither says that asking for consent is forbidden.
- **Taken:** the encoding takes no reading: `reading` is an input of the controller's question, and both are tested.
  Discriminating tests: `tr-6698-tests.l4` asserts `FALSE` under Reading A and `TRUE` under Reading B when Art. 5(2)(c) contract necessity holds alongside valid consent.
- **Open:** which decision or decisions of the Board lie behind Reading A (Open question 1).
- **The contributor calls this fork settled (decided by Claude 2026-12-22, pending Meng's review; nothing in the encoding changed):** the contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), wrote in their comment on pull request #120 on 2026-12-22 that Board Principle Decision No. 2026/347 (18 February 2026), building on Decisions 2020/335, 2019/81 and 2019/165, 2020/173 and 2020/404, directs controllers not to solicit explicit consent when another statutory processing ground applies, so that Reading A is settled Board practice.
  Decisions not read by us.
  `reading` stays an input of the controller's question and both readings stay tested.

### Fork F3 — Before 1 June 2024, "provided by law" with or without the word "expressly" (added on review)

- **Texts:** the present Art. 6(3)(b) reads "Kanunlarda açıkça öngörülmesi" (`src:47`); the original Art. 6(3) reads, for data other than health and sexual life, "kanunlarda öngörülen hâllerde" (`tr-6698-historical-tr.txt:4`), without "açıkça".
  For health and sexual life the original has no "provided by law" ground at all, only the public-health and secrecy purposes (`tr-6698-historical-tr.txt:4`).
- **Reading A (taken; the contributor's):** one input, `provided by law`, asks the present, "expressly" question for both periods.
  Both texts speak of what laws provide for ("öngörülmesi", "öngörülen"), and one input treats them as one question.
  A case that a law provides for without saying so expressly, with no valid consent, is answered `unlawful: valid legal basis missing on the question as asked`, with a note, for a date before 2024-06-01.
- **Reading B (not taken):** the original has no "açıkça", the present text has it, so the two periods ask different questions and the earlier one is the looser.
  On that reading the same case is lawful before 2024-06-01 and the input is answered TRUE for any case a law provides for.
- **Where the readings give different answers:** only for non-health special-category data, before 2024-06-01, when a law provides for the processing without saying so expressly.
- **How the encoding shows it (shape decided by Claude 2026-12-22, pending Meng's review; assumed, not ruled):** there is no reading selector; adding an input would change the signature of the question.
  The `@desc` of `provided by law` in `tr-6698-seat.l4` states the default and what to answer on Reading B.
  A new answer, `unlawful: valid legal basis missing on the question as asked`, carries a note and is given only where the readings can differ: data other than health and sexual life, before 2024-06-01, no ground and no valid consent.
  The note says that "provided by law" was asked as "expressly" (açıkça), that the original text lacks that word, and that a case a law provides for without saying so expressly may be lawful on the other reading.
  Every other answer is as it was, `unlawful: valid legal basis missing` included, and so are all the others of the encoding.
  The lawful answer for this ground reads "Pre-2024 Article 6(3): provided for by laws", which is true on either reading.
  The first version of this fork put a long note on the lawful answer instead, where the readings agree, and left the answer where they differ bare; the review of that version found the note on the wrong answer, and the second round moved it.
  Both readings are tested in `tr-6698-tests-review.l4`.
- **Reading B stays recorded, on the contributor's advice, citing the Constitutional Court judgment *Ramazan Şahin* and Board decision 2019/165; decisions not read by us (decided by Claude 2026-12-22, pending Meng's review):** the contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), advised in their comment on pull request #120 on 2026-12-22 that Reading B is largely theoretical in Turkish law.
  They say that the judgment and the decision already required an explicit statutory basis before 2024, and they cite the Authority's guide on special-category data (pp. 37-38), which they say notes that Law No. 7499 added "açıkça" to harmonize Art. 6(3) with Art. 5(2)(a).
  The judgment, the decision and the guide were not read by us; a public check found two listings that disagree on the judgment's application number and Gazette date.
  Reading A is the default, as it was: one input asks the "expressly" question for both periods, which is the reading they describe, so their advice changed no answer, input or description.
- **Not decided here:** which reading Turkish law takes.
- **Beside F3, a second difference between the two texts, about necessity (decided by Claude 2026-12-22, pending Meng's review; assumed, not ruled):** the present Art. 6(3)(e) allows the processing "amacıyla gerekli olması" (when it is necessary for the purpose; `src:56-57`), and the original Art. 6(3) says that health and sexual-life data "ancak ... amacıyla ... işlenebilir" (may be processed only for the purpose), without "gerekli" (`tr-6698-historical-tr.txt:4`).
  The encoding asks one input, `public health secrecy`, for both periods and does not ask the question twice.
  Its `@desc` now says that from 2024-06-01 the processing must also be necessary for the purpose, and that the original text has no such word; an answer to that input for a later date is the user's reading of necessity.
  Whether the original text means the same (a purpose that is not necessary would not be "for" it) is not decided here; it is Open question 8.

### Fork F4 — "Within 30 days": from the controller's sending, or from the answer's arrival (added on review)

- **Texts:** Art. 13(2) puts the duty on the controller, who "en geç otuz gün içinde … sonuçlandırır" (concludes the requests within thirty days at the latest) (`src:93-94`).
  Art. 13(3) has the controller "cevabını ilgili kişiye yazılı olarak veya elektronik ortamda bildirir" (notify its answer to the person in writing or electronically) (`src:96-97`).
  Art. 14(1) counts the person's 30 days "veri sorumlusunun cevabını öğrendiği tarihten itibaren" (from the day they learned of the answer) (`src:104-105`).
- **Reading A (taken; the contributor's):** the input `controller responded within 30 days` asks whether the answer *arrived* within the 30-day limit (the contributor's `@desc`: "did the answer arrive within the statutory 30-day limit under Article 13(2)?"); the day it arrived can be earlier than the day the person learned of it.
  Words for it: the notification of 13(3).
- **Reading B (not taken):** the 30 days run to the day the controller *sent* (concluded) its answer, which can be earlier than the day it arrived.
  Words for it: "sonuçlandırır" in 13(2), a duty of the controller.
- **Where the readings give different answers:** a satisfactory answer sent on day 28 that arrives on day 33, the person asking on day 40 (7 days after learning of it).
  Reading A: the input is FALSE and the answer is `eligible to file complaint with KVKK Board` (`TRUE 40 TRUE FALSE 7 FALSE`).
  Reading B: the input is TRUE and the answer is `not eligible` ("controller fulfilled request satisfactorily within 30 days") (`TRUE 40 TRUE TRUE 7 FALSE`).
  For an answer that refused the application or was found insufficient the answer is `eligible` on both readings.
- **How the encoding shows it (decided by Claude 2026-12-22, pending Meng's review; assumed, not ruled):** through the `@desc` of the input only, which states the default and that the day of arrival can precede the day of learning; the `eligible` answer carries no text, so it does not say that Reading B would give `not eligible`.
  Both readings are tested in `tr-6698-tests-review.l4`.
- **History:** the first commit of the review changed the `@desc` from "arrive" to "send its answer" and recorded that as a reading of ours; the second round restores the contributor's wording as the default, because the first change replaced the contributor's reading without a ruling.
  The chronology fix does not depend on either reading: an answer can arrive on day 28 and be read on day 33, and the expected values of its tests did not change.
- **Not decided here:** which reading Turkish law takes.

### Readings taken on review (decided by Claude 2026-12-22, pending Meng's review)

- **R2. Days are counted as elapsed days from the application (day 0), and day 30 and day 60 are inside the period,** the contributor's reading, asserted at 30/31 and 60/61 days.
  The deposit has no rule for counting a period; see Open question 4.
- **R3. A controller's answer that is late but satisfactory is still a ground to complain,** the contributor's reading, asserted at `tr-6698-tests.l4:61` (`TRUE 40 TRUE FALSE 1 FALSE` is `eligible to file complaint with KVKK Board`).
  Words for it: Art. 14(1) lists "süresinde başvuruya cevap verilmemesi" (the request not being answered in time) as a ground of its own, beside the refusal and the answer found insufficient (`src:103-104`), and says nothing of the answer's content.
  The other view: a late answer that gives the person everything they asked leaves nothing to complain of, and the ground is meant for a request that was never answered.
  The contributor's note records a Board decision `2019/9` for the first view (see "Before trusting this encoding"); that decision is not in the deposit and was not looked for.
  The encoding keeps the contributor's answer; it does not follow the other view, which would make a late answer a ground only if `response unsatisfactory or rejected` is also TRUE.
  Open question 9.

## Answer table: which grounds allow processing special-category data without consent

As the encoding answers, with the security measures of 6(4) taken.
"Yes" and "no" are the encoding's answers for each ground alone; the source of each column is in its second row.

| Ground | Health or sexual life, before 2024-06-01 | Other special category, before 2024-06-01 | Every special category, from 2024-06-01 |
|---|---|---|---|
| Source of the cell | original 6(3), `tr-6698-historical-tr.txt:4` | original 6(3), `tr-6698-historical-tr.txt:4` | Law No. 7499 Art. 33 (`tr-6698-historical-tr.txt:10-19`), `src:44-65` |
| Explicit consent | yes (original 6(2), `tr-6698-historical-tr.txt:3`) | yes (original 6(2)) | yes, 6(3)(a) |
| Provided by law | no | yes (Fork F3) | yes, 6(3)(b) |
| Vital interest | no | no | yes, 6(3)(c) |
| Made public by the person | no | no | yes, 6(3)(ç) |
| Establishment, exercise or protection of a right | no | no | yes, 6(3)(d) |
| Public health and health services by persons under secrecy or authorised bodies | yes | not used for this kind | yes, 6(3)(e) |
| Employment, safety, social security, social services and assistance | no | no | yes, 6(3)(f) |
| Non-profit body for political, philosophical, religious or union purposes | no | no | yes, 6(3)(g) |

Every cell of the third column is asserted.
In the first column the made-public, right-protection and non-profit cells are not asserted; in the second column the vital-interest and employment cells are not asserted, and the public-health cell is not used (the encoding does not read that input for this kind).
The unasserted cells are what the code does, read from the code, and they follow the original 6(3).
Where the security measures are not taken the answer is `unlawful: Board adequate security measures required under Article 6(4)` in every column, whatever ground holds.

## What the Law turns out to say (numbered findings)

1. **Art. 6(1) and 6(4) are the same words before and after the reform.** The reform changed only 6(2), repealed, and 6(3), replaced (compared word by word, after squeezing whitespace, across the two deposits).
2. **The reform widened the grounds for health and sexual-life data most.** Before 2024-06-01 the original 6(3) allowed those data without consent only for public health, preventive medicine, diagnosis, treatment, care and health planning and financing, by persons under a duty of secrecy or authorised bodies; from 2024-06-01 the same grounds as for every other special category apply, including provision by law (`tr-6698-historical-tr.txt:4`; `src:44-65`).
3. **Art. 14(1) has two clocks.** The person has 30 days from the day they learned of the controller's answer and, "her hâlde" (in any case), 60 days from the application, so a person who learns of the answer after day 30 has fewer than 30 days left (one who learns on day 31 has 29) (`src:103-106`).
4. **Art. 14(1) names three grounds for a complaint:** refusal of the application, an answer found insufficient, and no answer in time (`src:103-104`).
5. **The deposited text does not say whether a controller may ask for consent where an Art. 5(2) ground already applies,** which is why Fork F2 is open (`src:22-24`).

## Checks

Run on 2026-12-22, `check.sh` unchanged, on the six modules of this folder; the counts below are those of the tree that holds this file.
`check.sh` was run twice, each time against the main release `1.7.119 (main, 48f25ea, 2026-12-20)` supplied by `L4_MAIN`; `fetch-main-l4.sh` was not run, so nothing was downloaded.

| Run | Your build | Modules | Errors | Satisfied | Failed | Refused | Same on main | Exit |
|---|---|---|---|---|---|---|---|---|
| 1 | the unstable prerelease of 2026-12-18 (`--version` prints `dev`) | 6 | 0 | 87 (38 in `tr-6698-tests.l4`, 49 in `tr-6698-tests-review.l4`) | 0 | 0 | yes, all six | 0 |
| 2 | an unmerged build of the next unstable (`--version` prints `dev`) | 6 | 0 | 87 (38 and 49) | 0 | 0 | yes, all six | 0 |

No module is expected to fail (`expected_red` is absent), and none does.
The contributor's own recorded run was `L4=l4 L4_MAIN=l4 ./check.sh`, which sets the two to the same name, and its `l4_build` and `main_build` fields hold the same version string, so "identical on main" in that record does not show a comparison of two different builds; which binaries `l4` pointed to was not checked.
The assertions of `tr-6698-tests-review.l4` are satisfied at the same lines on all three builds (the two above and the main release).
There is no `#TRACE` in any module, so the trace difference that `check.sh` cannot see does not arise here.

Source references: `python3 -I srcrefs.py check --refs ../../registers/source-bundle/tr-6698-tr.txt *.l4` and the same with `--strict`: 101 `src:` lines, 14 runs, 8 locators, 0 problems (`srcrefs.py` was run from the encoding skill's `assets/`; it is not in this folder).
The `src:ID:N` form is used for quotations of the historical deposit.
Each row marked `encoded` for the historical deposit (original Art. 6(1)-(4), Law No. 7499 Art. 33 and Art. 40(1)(a)) has an `@ref` in `tr-6698-rules.l4` whose locator names its lines (`src:tr-6698-historical-tr:2-5`, `:9`, `:10-19`, `:21-26`).

Before the review the contributor recorded 5 modules and 38 assertions; the count is now 6 modules and 87 assertions.
The 49 assertions of `tr-6698-tests-review.l4` are: 10 on the complaint rule, 24 on Arts. 5 and 6, 5 for Fork F3, 1 for Fork F4, 9 on inputs that contradict each other when the controller has not answered.

## Changes made on review (2026-12-22)

Each change is a commit on top of the contributor's own commit, which is unchanged.
Items 1 to 5 are the first round; items 6 to 12 are the second round, after an independent review of the first.

1. **`tr/kvkk-6698-2016: a complaint in time is no longer refused as "invalid chronology" (Art. 14(1))`.**
   Old: a person who applied on day 0, whose refusal arrived on day 28, who read it on day 33 and who asks on day 40 (`TRUE 40 TRUE TRUE 7 TRUE`) was answered `invalid chronology: contradictory application, response, or timeliness dates`; so were four more cases of that kind (asking on day 60 and day 61, an answer that arrived on day 30 and was read on day 31, and a satisfactory answer read late).
   New: `eligible to file complaint with KVKK Board` (7 days after learning, 40 after the application); the same person asking on day 61 is `not eligible` (60-day limit); a satisfactory answer read late is `not eligible` ("controller fulfilled request satisfactorily within 30 days").
   The contradiction that stays: an answer learned of on day 30 or earlier cannot have arrived after day 30.
   This commit also changed the `@desc` of `controller responded within 30 days` from the contributor's "did the answer arrive" to "did it send its answer"; the second round restores the contributor's wording (Fork F4).
2. **`tr/kvkk-6698-2016: the two lawfulness questions say they test only the legal basis of Articles 5 and 6`.**
   Old: the questions said "lawful" and "unlawful: valid legal basis missing" without saying what was not tested.
   New: the description of each `@export` says what it tests; no answer changed.
3. **`tr/kvkk-6698-2016: tests for valid consent with security measures, the grounds added to Art. 6(3) in 2024, and health data "provided by law" before the reform`.**
   Tests only: 24 assertions; no answer changed.
4. **`tr/kvkk-6698-2016: record "provided by law" before 1 June 2024 as a fork, and have the answer name the reading it applies (Art. 6(3), Fork F3)`.**
   Old: the lawful answer for the ground, before 2024-06-01, for data other than health and sexual life, read "Pre-2024 Article 6(3): expressly provided for by laws", which attributes "expressly" to a text that lacks it.
   New: the answer names the reading it applied and the other one (the text is in `tr-6698-rules.l4`).
   One of the contributor's assertions, `tr-6698-tests.l4` line 48, is edited minimally: only its expected text changes to the new answer text.
   Superseded by item 7 below: the note moved to the answer where the readings differ.
5. **`tr/kvkk-6698-2016: complete NOTES.md and encoding.json: coverage by paragraph, fork register, one Checks section, changes made on review`.**
   NOTES.md: coverage rows for every paragraph of the deposited articles; Fork F1 recast as Amendment A1; Fork F2 says that no decision is identified; Fork F3 and the readings taken on review; one `Checks` section instead of two; the answer table, the numbered findings, the method, the open questions.
   `encoding.json`: the `scope` line says only what is encoded; `checks` says what was run; `not_reviewed` says that Claude helped with the review.
   `versions_encoded` and `target` are as they were.

### Second round

An independent review of the first round's five commits found no regression and the chronology fix correct, and found eight things to repair.
Seven are answered by the commits below, each on top of the first round's, and none rewrites it.
The eighth concerns the wording of one commit message and is not dealt with in these commits.
Counts below are for each commit as a whole, read on all three builds.

6. **`tr/kvkk-6698-2016: restore the contributor's "arrive" wording for the 30 days of Art. 13(2), and record sending against arrival as a fork (Fork F4)`.**
   Old: the first round's first commit had changed the `@desc` of `controller responded within 30 days` from the contributor's "did the answer arrive within the statutory 30-day limit" to "did it send its answer", and NOTES recorded that as a reading ("R1") of ours.
   New: the contributor's wording is restored with the sentence that the day an answer arrived can be earlier than the day the person learned of it, and "R1" is Fork F4 with both readings and the case where they differ (an answer sent on day 28 that arrives on day 33).
   The expected values of the chronology tests did not change; one assertion is added, which passes at once.
7. **`tr/kvkk-6698-2016: put the Fork F3 note on the answer where the readings differ, and keep the lawful answer true on either reading`.**
   Old: the lawful answer for "provided by law" before 2024-06-01 carried a long note about the reading ("This answer applies the present text's word 'açıkça' ... a reader who applies it as written may also count a case ..."), which is false on the reading that does not apply "expressly", where the same answer is simply lawful; and `unlawful: valid legal basis missing`, the answer given to a user who answered the question as asked, carried nothing.
   New: the lawful answer reads "Pre-2024 Article 6(3): provided for by laws".
   A new answer, `unlawful: valid legal basis missing on the question as asked` (with a `note`), is given only for data other than health and sexual life, before 2024-06-01, with no ground and no valid consent; its note says that the question asked "expressly", that the original text lacks that word, and that a case a law provides for without saying so expressly may be lawful on the other reading.
   Every other answer is as it was.
   The expected text of `tr-6698-tests.l4` line 48 changes again (only the expected text); four review assertions, which expected the bare `unlawful`, expect the new answer, and the one for the other reading expects the shorter lawful text.
   Three assertions are added: a consent missing an element (it takes the new answer), and the same facts from 2024-06-01 and health data before 2024-06-01 (which keep `unlawful: valid legal basis missing`).
   Run before the rules changed, six review assertions and line 48 of the contributor's tests failed, each for the old answer.
8. **`tr/kvkk-6698-2016: say in both lawfulness questions what "unlawful" means and that the Law's application is not tested`.**
   The description of each `@export` adds what "unlawful" means and that whether the Law applies to the processing at all is not tested; no article that is not deposited is named; no answer changed.
9. **`tr/kvkk-6698-2016: add @refs for the historical deposit, so that each encoded row has one`.**
   Quotations and `@ref`s for the original Art. 6(1)-(4), Law No. 7499 Art. 33 and Art. 40(1)(a), in `tr-6698-rules.l4`; no answer changed.
10. **`tr/kvkk-6698-2016: record that the original Art. 6(3) says nothing of necessity for health data, where 6(3)(e) now does, and say so in the question`.**
    The `@desc` of `public health secrecy` and a note beside Fork F3; no answer changed; Open question 8.
11. **`tr/kvkk-6698-2016: add a register line for a controller's answer that is late but satisfactory (reading R3)`.**
    NOTES.md only; the answer stays the contributor's; Open question 9.
12. **`tr/kvkk-6698-2016: correct the coverage row for the title and dates, which said the dates are quoted in the module headers`.**
    NOTES.md only.

## Pointed out by the contributor

- **Inputs that contradict each other were not refused when the controller had not answered.**
  The Art. 14 rule in `tr-6698-rules.l4` took `controller responded` FALSE together with `controller responded within 30 days` TRUE, or together with `response unsatisfactory or rejected` TRUE, and ignored the second input: the answer was the same as with that input FALSE (for example `TRUE 40 FALSE TRUE 0 FALSE` gave `eligible to file complaint with KVKK Board`).
  The contributor, a faculty member in IT law at Boğaziçi University, by their own account, pointed this out in a comment on pull request #120 on 2026-12-22.
  Changed: the rule now answers `invalid chronology: contradictory application, response, or timeliness dates` for those two combinations, after the question whether the person applied to the controller first (a person who has not applied is told so first) and before the 60-day limit (so that such an input asked on day 61, which was answered `not eligible` for exceeding the 60 days, is now `invalid chronology`, as the other contradictions are); the descriptions of the two inputs in `tr-6698-seat.l4` say to answer FALSE when the controller has not answered; nine assertions in `tr-6698-tests-review.l4` (section "Article 13(3)") cover the six refused inputs (two of them on day 61) and the three that stay as they were.
  The place of the check, after the question about the application and before the 60-day limit, is decided by Claude 2026-12-22, pending Meng's review (assumed, not ruled).
  The ground is Art. 13(3) (`src:96-97`): a refusal is part of the controller's answer, so there is no refusal without an answer.
  That an answer never given cannot have arrived in time follows from the input's own wording ("If the controller answered, ..."), not from Art. 13(3).
  The check takes Reading A of Fork F4, in which the 30 days run to the day the answer arrives; on Reading B a person whose answer was sent in time but has not yet reached them might otherwise enter `controller responded within 30 days` TRUE with `controller responded` FALSE, and the description now tells them to answer FALSE.
  Not changed, and why (decided by Claude 2026-12-22, pending Meng's review; assumed, not ruled): both flags FALSE with no answer is the ordinary input of a person who has had no answer, so "satisfactory" with no answer is not refused; and fractions of a day, which the same comment lists, are still accepted, because the input descriptions say "calendar days elapsed" and the deposit has no rule for counting a period (Open question 4), so a fraction is an elapsed time that the rule compares as it compares whole days (reading R2).
- **Fork F3: the contributor's advice on the reading before 1 June 2024.**
  The contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), advised in their comment on pull request #120, 2026-12-22, that Reading B is largely theoretical in Turkish law, citing the Constitutional Court judgment *Ramazan Şahin*, Board decision 2019/165 and the Authority's guide on special-category data.
  Our default already is the reading they describe, so their advice changed no answer, input or description.
  Recorded: a register line in Fork F3 that gives their advice and its sources and says that we have not read them, and a question in Open question 2.
- **Fork F2: the contributor calls it settled.**
  The contributor, a faculty member in IT law at Boğaziçi University, by their own account (in their comment on pull request #119), wrote in their comment on pull request #120, 2026-12-22, that Board Principle Decision No. 2026/347 and five earlier decisions settle Reading A (the numbers are in the register line of Fork F2).
  Recorded: one register line in Fork F2 that says so and that we have not read any of the decisions; no rule, input, answer or test changed.

## Open questions

For a Turkish data-protection lawyer.

1. Which decision or decisions of the Board lie behind Reading A of Fork F2, and where can each be read? The deposit names none.
2. Does "kanunlarda öngörülen hâllerde" in the original Art. 6(3) mean the same as "kanunlarda açıkça öngörülmesi" in the present 6(3)(b) (Fork F3)? The contributor advises that Reading B is largely theoretical, citing a Constitutional Court judgment (*Ramazan Şahin*) and Board decision 2019/165; we have not read them.
   Where can each be read, and what are the judgment's application number and Gazette date, which public listings give differently?
3. Do the 30 days of Art. 13(2) run to the day the controller sends its answer, or to the day it reaches the person, or otherwise (Fork F4)?
4. How is a period counted: is the day of the application, or of learning, counted, and is the last day inside the period (reading R2)? The deposit has no counting rule.
5. Is a person's Art. 13 application route "exhausted" (Art. 14(2)) as soon as the controller answers or 30 days have run, as the encoding reads it, or by something else?
6. Dates before the Law: the Art. 6 rule answers for any processing date before 2024-06-01 under the original text, including a date before the Law was enacted (2016-03-24 per the deposit's header); the encoding does not say that such a date is outside the Law's time.
   A note only; the Law's own commencement is not in the deposit.
7. Whether a note on the answer `unlawful: valid legal basis missing on the question as asked` is the right way to show the other reading of Fork F3 to a user (decided by Claude 2026-12-22, pending Meng's review).
8. Does the original Art. 6(3), which allows health and sexual-life data "ancak ... amacıyla ... işlenebilir" without the word "gerekli", ask for the same necessity as the present 6(3)(e) ("amacıyla gerekli olması"), the question beside Fork F3?
9. Is a controller's answer that is late but satisfactory a ground to complain under Art. 14(1) ("süresinde başvuruya cevap verilmemesi"), as the encoding reads it (reading R3)?

## Before trusting this encoding

The contributor's two notes follow as written; the notes added on review follow them.

- **Late controller response (Art. 14(1)):** Consistent with KVKK Board Decision `2019/9`, a controller response delivered after the 30-day Article 13(2) deadline remains an independent ground for a Board complaint within the 30/60-day windows even if substantively adequate.
- **Before trusting this encoding:** Independent Turkish data-protection review (HG1), cross-border transfers (Art. 9 and its 1 September 2024 transition), data-subject rights (Art. 11), and Art. 28 full/partial exemptions are out of scope and would need encoding before reliance.

Added on review:

- Board Decision 2019/9 is not deposited and was not checked on review.
- The contributor's second note names articles that are not deposited, so the deposit cannot check what it says of them, and none of it was checked on review.
- The encoding has had no review by a Turkish lawyer (HG1 not sought), and neither has Commons' review.

## Deposit artefacts

Recorded, not edited: a deposit stays as fetched.

- `tr-6698-historical-tr.txt` line 6, "Kişisel verilerin silinmesi, yok edilmesi veya anonim hâle getirilmesi", is the heading of the next article of the Law, copied after Art. 6(4) by mistake.
