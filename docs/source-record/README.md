# One source record for each source

**Status: the record shape of section 1 is proposed, not landed.**
Written 2026-12-29 (UTC); sections 7 to 9 added 2026-12-30, sections 11 to 13 on 2027-01-02.
Section 11 describes the rule for new encodings, which link to their source; no subject under `subjects/` has such a record yet.
No record has been changed to the new shape, and no file under `subjects/` is written in it.
Sections 7 to 9 describe scripts that run on today's records; they write two keys into `encoding.json` files, `source_records` and `text_checked_as_at`, and one page.
What this folder adds is this document, a schema for the new shape with two invented examples, a report that reads today's records and prints what each is missing, and the tests of that report.
The tables of key names at the top of [`report.py`](report.py) are the definition of the mapping from today's keys to the record described here; the table in section 2 is for reading, and where the two differ the script is right.

You are asked two things.
First, whether new deposits should describe their source with the record in section 1.
Second, whether the report in section 4 should stay in the repository.
The choices listed in section 6 were made without asking, and every one of them is open to change.

The report prints; it does not judge.
A failing test turns the check red, because a failing test is a bug in the check and not in the data.
The report step itself is allowed to fail: if the script stops, its step is marked, a warning is printed, and the check stays green.
If the step reaches its 3-minute limit, GitHub stops it and marks it, and the script prints no warning; that case has not been tried on GitHub.
The tests import the script, so a bug in it that a test catches also turns the check red.
A pull request that changes only a record also runs the tests.

## Why

Many deposited texts have a small file beside them, `<stem>.meta.json`, that says where the text came from and when (the stem is the file name without its extension).
Those files were written over time, by different hands, for different registers.
The same fact sits under many different key names, and some facts are only in prose.
A reader who wants to ask every deposit the same question (which edition is this, when did we read it, can its words be checked against what the register published) cannot do it by looking for one key.
This proposal names one record shape for those answers, and the report shows how far today's files already give them.

## 1. The record

The names and rules in this section were decided by Claude 2026-12-29, pending Meng's review (section 6 lists them).

One JSON object for each source document, stored or linked, at subject level (in `registers/source-bundle/` or `source/`), as `<stem>.meta.json`.
The schema is [`source-record.schema.json`](source-record.schema.json) (JSON Schema, draft 2020-12), and two invented records are in [`examples/`](examples/): one complete, one that gives reasons for what is absent.
The record answers six questions: who published the text and where (`name`); which edition it is (`edition`); when the law takes effect (`in_force`); when we read it, and when we last confirmed it was still the latest (`read_on`, `checked_on`); what the words are (`words`); and what shows that our words are the publisher's (`proof`).
The day a question asks about is in no record.
A field may be absent only with a reason written in `<field>_absent_reason`; a field that is absent with no reason is a gap.

| field | what it contains | may be absent when |
|---|---|---|
| `name` | `register`; `id` (the publisher's own) with `id_scheme` (`urn:nir`, `eli`, `celex` or `register-own`); `url` | the register gives no id: `id_absent_reason` says so, and the `url` stands |
| `edition` | `from` (the first day, inclusive); `to` (the day after the register's last day, and `null` only if the register shows the text as current); `current_to` (the date the publisher says the text is current to); `words` (the publisher's statement of currency, verbatim); `label` (its version id); `law_ends` (an explicit repeal or expiry: `kind`, `words`, and `on`, the last day the law is in force); `known_changes_not_in_text` | the register publishes no edition dates, or makes no statement: `edition_absent_reason`, or the reason for the one date, says so |
| `in_force` | `on` (the day the law takes effect), `words` (the publisher's statement, verbatim) and `exceptions`, one for each provision that takes effect on another day (`provision`, `on`, `words`) | the text states no day: `in_force_absent_reason`, or `on_absent_reason` inside it |
| `read_on`, `checked_on` | `read_on` is the day we fetched the text. `checked_on` is the last day we looked and confirmed that this edition was still the register's latest; it is `read_on` unless a later check is recorded, and it may be later than `current_to`, which is what the publisher vouches for. An entry that lists a text without depositing it has `listing_read_on` instead of `read_on` | `read_on`: never for a deposited text; a listing may have `listing_read_on` or `read_on_absent_reason`. `checked_on` may be left out of a stored text's record, and then it means `read_on`; a linked source's record writes it or `checked_on_absent_reason` |
| `words` | `text_file`, `sha256` (a fingerprint of the file's exact bytes: change one character and it changes) of the committed bytes, `chars`; for a linked source, section 11 | there are no words at all: `words_absent_reason` says why |
| `proof` | `inputs[]`, one for each download, each with `url`, `edition` and `download_sha256` (or the url and time of an archive copy); `converter` (name, version, `converter_sha256`) | the text is a hand copy, came by an archive route, or was made by a script that was not kept: `proof_absent_reason` says which. No converter (the download is the text, or the converter is lost): `converter_absent_reason` inside `proof` says which |

`proof` shows that our words are the publisher's words.
It does not show that the text is the law.
The schema checks the shape of a record, the rule about reasons, and that a read date is missing only where no text is deposited.
It does not check that `from` comes before `to`, that the named text file exists, or that `sha256` is the hash of that file.
The test checks the two examples against the schema with a small checker of its own, written for the keywords the schema uses.

`read_on` is the day we read the register.
It is not the date at which a law is read, which is the date a question is about.
The two are different, and a record carries only the first.
How `checked_on` is computed is in section 7; no reply to a question shows it yet.

## 2. Today's keys and the record

The names and rules in this section were decided by Claude 2026-12-29, pending Meng's review (section 6 lists them).

This table shows the main keys in use today, not all of them: `report.py` reads more, and a key that none of its tables lists is not read.
The report also reads the names of section 1 (`name.id`, `edition.from`, `words.sha256` and the rest), so the two examples in `examples/` map to the states they should; a test checks that.
Where this table and the tables in `report.py` differ, the script is right.

| field | keys in use today |
|---|---|
| `name.id` | the publisher's own: `law_id`, `act_id`, `sso_id`, `hkel_identifier`, `eli`, `act_no`, `base_celex`, `celex`, `mrdoc_id`; register-style or our own short lowercase name: `source_id`, `id`, `number`, `citation` |
| `name.url`, `register` | `landing_url`, `url`, `text_url`, `pdf_url`, `xml_url`; the register is taken from the host of the url |
| `edition.from` | `applicable_from`, `effective_date`, `in_force_from`, `consolidation_from`, `currency_start`, `compilation_date`, `version_date`, `listed_version`, `covers.from`; "comes into operation on D" in `in_force`; the date that ends a New Zealand `version_id`; `as_at` where the record's `version_kind` calls it a version identifier, version date or version label (New South Wales, South Australia) |
| `edition.to` | `in_force_to`, `covers.to`, and "from D to D" in a Jersey `version`: each end date is the register's last day, so one day is added. The record's own `edition.to` is read as given |
| `edition.current_to` | `as_at`, `in_force_as_at`, `as_in_force_at`, `currency_date`, `current_to`, `current_version.point_in_time`, a date in `in_force` or `version_as_at`. A date that follows the word "read" in `version_as_at` ("read 2026-10-20") is the day we read the page and is not counted |
| a date of another kind | `current_version.publication_date`, `commenced`: a publication, registration or commencement date. It is not an edition date; the report counts it apart |
| `edition.words`, `label` | `in_force` where it says more than yes or no, `version_as_at`, `currency`, `doc_status`; for the label, `version`, `version_id`, `compilation_number`, `historical_versions` |
| `read_on` | `retrieved_date`, `retrieved_at_utc`, `retrieved_at`, `retrieved`, `deposited_date`; `listing_read_on` from `indexed_date` where no text is deposited. Where a text is deposited and `indexed_date` is the only date, the report counts a read date "from `indexed_date`" of its own kind |
| `checked_on` | `check_YYYY_MM_DD` and `recheck_YYYY_MM_DD`, which carry the date in the key name, and `checked_on`. The report counts a check only if its date is after `read_on`, and takes the latest; that is the report's rule and not a rule of the record |
| `words` | `text_sha256`, `sha256_text`, `text.sha256` |
| `proof` | `download_sha256`, `pdf_sha256`, `html_sha256`, `download.sha256`, `downloads[].sha256`, `download_sha256_combined`, `hand_saved_YYYY_MM_DD.sha256`; in a bundle, `assembled.sha256` (for the words) and `documents[].integrity.sha256` |
| `proof.converter` | `converter`, `conversion`, `text.conversion`, `text.converter`, `converter_sha256` |
| reasons | A reason explains only its own field. `covers_absent_reason` and `edition_absent_reason` explain the edition; `words_absent_reason` and `text_sha256_absent_reason` the words; `proof_absent_reason` and `integrity.sha256_absent_reason` the proof; `converter_absent_reason` the converter. The keys that say why no text is deposited (`text_not_deposited_reason`, `text_held_back`) explain none of these |

The existing files should not be rewritten in bulk.
The report reads the old keys through the tables in `report.py`, and a new deposit would write the new keys.
A record in the new shape could be turned into another format, a URN or an ELI for example, when someone needs one; nothing does that today.

## 3. How `@ref` and the encoding pipeline's source bundle find a record

The choices in this section were decided by Claude 2026-12-29, pending Meng's review (section 6 lists them).

- **An `@ref` need not name its record today.**
  The `ID` in `src:ID:N-M` is optional, and many `.l4` files cite with a bare `src:N`; the report counts both kinds.
  A quote line that gives an `ID` names its text.
  For a bare `src:N`, the comment in `check.sh` of the `encoding-a-subject` skill says that which text a file quotes "is found by looking: the one that its quotes fit best".
  Some record stems begin with a digit, and the `ID` grammar in `check.sh` needs a letter first, so an `ID` cannot name those records.
- **An encoding names its records** in a `source_records` array in its `encoding.json`, where they could be derived: the record's path, and the words hash and where every quoted line was found in the text, the day that text was read (section 8).
- **The place stays in the words.**
  The provision an `@ref` cites is still found by its words and line numbers.
  A text file would be kept for each edition, as some Jersey subjects do (for example `interpretation-1954`: one text and one record for each edition, with the date, or `current`, in the stem), so that a new edition is a new file and the line numbers under existing `@ref`s do not move.
- **A source bundle's `documents[]` entry would gain `record`,** the path from the repository root to its `.meta.json`, in place of `local_path`, which in at least one bundle names a path that is not in this repository.
  Its `url`, `retrieved`, `covers` and `integrity` would be checked equal to the record and not typed twice.
  Our encoding pipeline's schema for a bundle would say whether `covers.to` is an inclusive end date.
  The report already lifts a bundle's `in_force` statement onto the document it names, or onto each `current` document, and a text assembled from several documents would list them in `proof.inputs[]`.
- **How a checked-on date is computed is in section 7; showing it in a reply to a question is proposed, not landed.**

## 4. What the report does

Run it from the root of a checkout:

```
python3 -I docs/source-record/report.py --root . --out some-folder
python3 -I docs/source-record/test_report.py
python3 -I docs/source-record/test_linked.py
python3 -I docs/source-record/test_editions.py
```

It reads every `*.meta.json` file and every `source-bundle.json` file in the tree (one record for each `documents[]` entry), maps each through the tables in `report.py`, and prints three markdown tables by register: time (edition, read date, later check), the same for the subjects that have an L4 encoding, and name, words hash and proof.
It also lists the files it could not read (the first 50; `summary.json` has all of them), the other lists of sources it counts and does not map, and a few other counts.
With `--out` it writes `records.tsv` (one row for each record) and `summary.json`.
It prints how long it took.
It makes no network request and writes nothing into the tree.
It exits 0 whatever it finds in the data.
A file that is not valid JSON, is not a JSON object, has no `documents[]` entries or cannot be mapped is counted once, as a file, and listed.
A non-zero exit means a bug in the script.

Each field of a record is in one of five states: `ok` (a machine-readable value was found; a hash must be 64 hexadecimal digits, in either case and with or without a `sha256:` prefix, as today's records write them; the schema of the proposed record takes lowercase digits and no prefix), `words` (only prose was found; for a date, the date was read out of the prose), `reason` (absent, and the record gives a reason for that field), `na` (does not apply: words and proof for a text that is not deposited) or `gap` (absent with no reason of its own).
The edition has its own summary state: `date` (a from-date, or an as-of date before the day we read the text), `read date only` (the only date is the day we read the text, or a day after it), `other date` (only a date of another kind), `words only`, `label only`, `reason` or `none`.
The read date has its own states: fetched, `indexed_date` only with the text deposited, listing only (`indexed_date` and no text), or none.
A read date that is absent with its `read_on_absent_reason` is counted as none, because the report has no column for it; no record in the tree has one.

The first line of the report names the commit and says how many records it read.
In a pull request run the commit it names is GitHub's temporary merge commit, not the last commit of the branch.
As an example only, taken at Commons commit `aace2b920ac61805739b2a089e4d111de5782d57`, it read:

> 6131 records: 6021 `.meta.json` files and 110 documents of 13 `source-bundle.json` files; 0 files could not be read as records; 5 other manifests are counted and not mapped.

Those numbers describe that commit and will have moved; run the report for the tree you have.

The workflow [`source-record-report.yml`](../../.github/workflows/source-record-report.yml) runs the report first, with a time limit of its own, and then the tests, on a pull request that changes this folder, a `*.meta.json` file under `subjects/`, a `source-bundle.json` or `encoding.json` file under `subjects/`, the generated page or the workflow, and when started by hand (the last step is described in section 9).
The report step is allowed to fail without failing the job, and warns if it does.
The tests fail the job if they fail.

## 5. Known limits of the report

The report counts what is in the files.
It makes no claim that a record is right.
These are the ways it can say something that is not so, or leave something out.
The ones that return an answer without any sign that it may be wrong are first.
Each silent limit says what it would cost to remove it.

**Silent: the report gives a number and nothing marks it as doubtful**

- **It does not check any hash.**
  A record can name a `sha256` that is not the hash of its text file and still count as `ok`.
  `check.sh` reads the record of a linked source, and tests its words hash against a copy of the text it is given (section 11).
  It does not test a stored text's record against the file beside it.
  *Cost to remove:* hashing every text file is a few seconds' work, but one decision comes first.
  At Commons commit `aace2b920ac61805739b2a089e4d111de5782d57`, 3365 of the 3867 records that name a `text_sha256` and have a text file match the committed bytes, and the other 502 (all Singapore) match only when the text is read with Windows line endings.
  A plain comparison would report those 502 as wrong until they are re-hashed or the rule for `words.sha256` ("the committed bytes") is relaxed.
- **A key is read by its name alone, and a key that no table lists is not read.**
  A record can use a key for something other than what the mapping assumes.
  Known cases: `as_at` is treated as a version date when the record's `version_kind` says so, and otherwise as the date the text is current to; `historical_versions` is a list of version dates filed as a label, and its last date may be the start of the current edition.
  A date of the wrong kind still counts as a date.
  A hash or converter under a key the tables do not list is not seen, and its field counts as a gap: examples are `members[].sha256`, `joined_text_sha256` and `extractor`.
  *Cost to remove:* one line in a table for each key, once someone who knows the register says what the key means; the report cannot tell.
  For `historical_versions`, one look at a register's own list of versions for one law, which this report cannot do because it contacts no register.
- **Only the first date in a piece of text is read.**
  A date written with slashes is read only when the order is certain: month first with a day above 12 (`10/19/2026`) or day first with a day above 12 (`19/10/2026`).
  A form whose day and month are both 12 or under (`3/4/2026`) is refused and counts as no date.
  Dates written with dots are read day first.
  The fields are dates, so the time of day and the time zone are dropped.
  *Cost to remove:* a rule for each key saying which date in a sentence means what, and for each register which of day and month comes first.
  The report refuses a from-date in a sentence only for the phrases it lists ("no", "not", "not yet", "to be appointed" and its kin, and "Made on" for an as-of date); another form of words that gives a date of something else is still read as a from-date.
- **An end date in today's keys is read as the register's last day, and one day is added.**
  That is what the data looks like where it can be checked: a document ending on a day and the next starting on the day after.
  Where a register meant the day after, `to` is a day late for it.
  Neither is the end of a law: a later edition may exist that we do not have.
  *Cost to remove:* a check, register by register, that the first day of the next edition is the day after this one's end date.
- **The end of a law is not looked for.**
  No deposit has a field for it yet, and the report does not search the prose for a repeal.
  *Cost to remove:* the field in section 1, filled in for each record by someone who reads the law.
- **A name that looks like our own slug is told apart from a register's id only by its shape.**
  A value of lowercase letters and digits joined by at least one hyphen is counted as "our slug only".
  Any other value in one of the weaker name keys is counted as "register-style id, origin unsure".
  The report cannot tell the register's own id from one we made up.
  *Cost to remove:* a list of the id shapes of each register.
- **A text file of the same stem beside a record counts as deposited when the record does not say.**
  The extensions looked for are `.txt`, `.xml`, `.html` and `.pdf`.
  A record that says `text_deposited` is false is believed.
  A publisher's PDF that is kept out of the repository is not in a checkout, so it is not seen.
  *Cost to remove:* none for the PDFs, which are kept out on purpose; for the rest, a rule that a record must say whether its text is deposited.
- **A read date from `indexed_date` alone is of unknown kind.**
  Where the text is deposited, the report counts it apart; it cannot tell whether that was the day the text was fetched.
  *Cost to remove:* reading each deposit's own note (for example `verified_how`) or fetching again.
- **"Encoded" means that the subject has an `.l4` file anywhere in its folder.**
  It does not show that the encoding quotes this record.
  The report's count of encodings that quote a deposited text is made from `-- src:` lines, and the counts of `@ref` locators from `@ref` lines that contain `src:`.
  *Cost to remove:* reading the `source_records` of section 8 in the report, which it does not do yet.

**Loud: the report says so**

- A file that is not valid JSON, is not a JSON object, cannot be read, has no `documents[]` entries or cannot be mapped is counted in the first line and listed by name, once, with the number of documents where one bundle fails the same way for several.
- The other lists of sources (`sources.json`, `*-manifest.json`, `*.source.json`, `*.versions.json`) are listed and not mapped.
- The folder `docs/source-record/` is skipped, because its fixtures and examples are not deposits.

## 6. Choices pending review

Each choice below was decided by Claude 2026-12-29, pending Meng's review.
Nothing here is a ruling.

- The folder `docs/source-record/` and the names of the files in it.
- The names and nesting of the record's fields (`name`, `edition`, `read_on`, `checked_on`, `words`, `proof`, the `_absent_reason` suffix), and that a record stays one file, `<stem>.meta.json`, at subject level beside its text.
- The four values of `id_scheme` (`urn:nir`, `eli`, `celex`, `register-own`).
- That the schema refuses a key it does not know inside `name`, `edition`, `words` and `proof`, but allows other keys at the top of a record.
- That a read date may be missing only where no text is deposited, and that a missing converter needs `converter_absent_reason`.
- The interval: `from` is the first day and `to` is the day after the last; `law_ends.on` is the last day the law is in force.
- That `checked_on` is `read_on` unless a later check is recorded, and may be later than `current_to`; and, in the report only, that only a check dated after `read_on` counts and the latest is kept.
- That `law_ends` and `known_changes_not_in_text` are fields of their own, and that a text assembled from several downloads lists each in `proof.inputs[]` with its own edition.
- That an encoding names its records in its `encoding.json`, that a bundle's `documents[]` entry would carry `record` in place of `local_path`, and that a text file would be kept for each edition.
- In the report: that every end date in today's keys (`in_force_to`, `covers.to`, a Jersey-style label) is the register's last day, so `to` is one day later; that `as_at` is a from-date where `version_kind` says it is a version identifier, version date or version label; that a date after the word "read" in `version_as_at` is not a date the register vouches for; that a slash date is read when its order is certain; that the date at the end of a New Zealand version id is a from-date, counted as `words` and not `ok`; that a text file of the same stem beside a record counts as the deposited text when the record does not say; that `indexed_date` with a deposited text is a read date of its own kind; that `current_version.publication_date` and `commenced` are dates of another kind; that a reason explains only its own field; that a hash must be 64 hexadecimal digits, in either case and with or without a `sha256:` prefix, and may sit in the nested keys listed in section 2; and the date rules in `DATE_RX`.
- In the report: that an as-of date on or after the day we read the text is not an edition date but "read date only", because a register cannot have vouched on that day for a day that had not come, and its clock may be a day ahead of ours.
- In the report: that a bare date in `version` is a from-date where `version_kind` says it is a version identifier, version date or version label, and an as-of date where it names a point in time; that "a day to be appointed" (and "to be fixed", "to be proclaimed", "not yet") gives no from-date; that a statement that begins "Made on D" gives no as-of date; that 9999-12-31 as an end date means no end; and that a proof by archive copy counts as a proof.
- Every other key-to-field choice in the tables of `report.py`: which key comes first when a record has several, which words count as our verdict and not the publisher's, how a bundle's `in_force` and words hash are lifted onto its documents, and a bare `sha256` read as the words hash or the proof hash.

Each choice below was decided by Claude 2026-12-30, pending Meng's review.
The cost says what a different choice would change.

- An `indexed_date` alone is not a read date, so such a source has no reach.
  Cost: some sources are reported unknown that a reader of the file would date.
- `current_to` is the date `report.py` maps to "as of", except from `version` and `in_force`, which hold the day a version took effect or a commencement, and from `as_at` or `as_in_force_at` only as section 7 says.
  Cost: a currency statement held only in the two keys left out is missed.
- The limits of 60 days and 2025, and form 3 and not form 2 for a day they catch.
  Cost: a true statement of currency older than that is not said.
- A source whose quoted lines were found but which has no recorded check has no reach.
  Cost: D is unknown where the day the text was read might have been shown.
- The three forms: form 1 is as ruled; the wording of forms 2 and 3, "Earliest" and the thousands separator, and the rules that choose between the forms, are assumed, not ruled.
  Cost: form 2 says only when a text was retrieved, not that the encoding matches it.
- "Retrieved" is said for whatever day of reading a record gives, under any of the keys `report.py` reads.
  Cost: a record whose day is a reading of a copy already held says "retrieved".
- Form 2 does not count a record kept under another encoding's folder.
  Cost: an encoding that did use a sibling's copy shows no day from it.
- Form 2 leaves out a record that deposits no text, and is not given when a record that deposits one has no day of reading.
  Cost: form 3 for an encoding where only some of its records are dated.
- The day of a change is the author's date in UTC, and any change of content counts, a respelling or a comment included.
  Cost: a later cosmetic edit can move an encoding from form 3 to form 2 although it was written before the text was read.
- Only encodings whose L4 quotes a deposited text have `source_records` and `text_checked_as_at` written into `encoding.json`; for the rest the page derives them when it is made.
  Cost: a reader of those `encoding.json` files sees no field, and one change stays small enough for the check of encodings to run.
- "We have not established from what date it applied." is added after the timestamp, and keeps the age in the first sentence when D is more than 30 days old.
  Cost: two sentences on such a reply.
- "More than 30 days" means 31 or more; a day of asking before D counts as not older.

- The key in `encoding.json` is `source_records`, not `sources`: some encodings already have a key `sources` of their own, in other shapes, and they are left as they are.
  Cost: a second key with a near name.
- `matches_text_read_on` needs the record's words hash to be the hash of the committed bytes, so a record with no hash gets none.
  Cost: D is unknown where the quoted words are found and the record states no hash.
- A quoted file with no record beside it (a plain-text copy of a wiki page, for one) gives the encoding no `source_records` at all.
  Cost: nothing is shown for it, where a list without that file would have shown a D that left it out.
- `matches_text_read_on` follows the record's `read_on` each time `derive_sources.py` runs.
  Cost: it says which reading the quotations match, and nothing about when that was found out.

The choices about linked sources (section 11) were each decided by Claude 2027-01-02, pending Meng's review.
The cost says what a different choice would change.

- A new edition of a law whose older text is stored is linked too.
  Cost of storing it: subjects would keep mixing the two by habit, and the rule would have to say when a text is "new".
- A linked record is told apart by `words.text_file_absent_reason`, not by `subject.json`.
  Cost of the flag: a subject with an old stored text and a new linked one could not be expressed.
- `in_force` is required (or its reason) in every record of the new shape, and `checked_on` or its reason only in a linked one.
  Cost of requiring `checked_on` everywhere: the default "`read_on`" would go, and each old record moved to the new shape would need the line.
- The converted text at hand is named by its sha256 or by the record's stem.
  Cost of another naming: encoders' folders would need renaming.
- The count of quote lines not compared is on the last line for a linked source even when it is 0, and for an older subject with no text only when it is not 0.
  Cost of always printing it: every encoding's last line would change.
- A recorded comparison that no longer covers the quote lines is a note in `check.sh`, not a failure.
  Cost of failing: a pull request that edits a quotation would be red until its author, who may not have the text, compares again.
- The comparison records the day in UTC and no name of who ran it.
  Cost of a name: a field that nothing can verify.
- `record_comparison.py` refuses when any quote line was not compared.
  Cost of recording a part: "text checked as at" would speak for lines nobody looked at.
- The New York Senate converter keeps the publisher's note lines and puts one empty line between sections.
  Cost of another layout: every recorded words hash and line number made with this one would change, so a change is a new converter version.
- The converter for the Open Law Book on Hebrew Wikisource puts the notes of the page's editors after the text, each with the number of the line it belongs to, except a note that only restores letters or signs, which stays in its place; it leaves out the box with the history of publication and amendments, but not the notes in it.
  A note can say that a provision is temporary, so leaving notes out loses law; left where they stand they could be taken for words of the law.
  Cost of leaving the box out: the record does not show which amendments the page lists.
  (Decided by Claude 2027-01-02, pending Meng's review.)

## 7. How far a text has been checked

The names and rules in this section were decided by Claude 2026-12-30, pending Meng's review (section 6 lists them), except the wording of the reply, which is Meng's ruling of 2026-12-29 where the list below says so.

[`checked_as_at.py`](checked_as_at.py) computes this from a record and an encoding, and its tests are [`test_checked_as_at.py`](test_checked_as_at.py).
It writes nothing into a record.

- `checked_on` is `read_on` unless a later dated check is recorded, read with the tables of `report.py`.
- `matches_text_read_on` is the record's day of reading, kept only where every line the encoding quotes was found in the deposited text.
  It is not a day on which anyone compared them.
- The *reach* of a source is the earliest of its `checked_on`, its `current_to` (where it has one) and `matches_text_read_on`.
- D, "text checked as at", is the earliest reach among the sources of an encoding.
- A source with no reach makes D unknown, and the source is named.
  No date is invented.

A reply takes one of three forms, and all of their words are in `WORDING` in the script.
The wording of forms 2 and 3, and the rules that choose between the forms, are assumed, not ruled.

1. D is known: `Text checked as at {D}.`
   This is an encoding whose quoted lines were all found in the deposited text; this does not check the rules written from them.
2. Not form 1, and the counted records have a day of reading that is not later than the day the encoding's L4 last changed in content: `Source text retrieved on {D}.`
   Where the counted records have different days, it is `Earliest source text retrieved on {D}.`
   The day is the earliest among the records the encoding rests on, or among all of the subject's records where none is singled out.
   A record kept under another encoding's folder is not counted.
3. Otherwise: `We have not established when this text was checked.`

In forms 1 and 2, when the day of asking is more than 30 days after the day named, the sentence ends `, {n} days ago.`, with `{n}` written with a thousands separator.

A day of form 1 that is not a day of reading in the record that gives it is not said, and the reply takes form 3 and not form 2, when:

- it is before 2025, or more than 60 days before the day the encoding's L4 was first committed, or that day is unknown;
- or the record gives it as the date of a version or a commencement.

`text_checked_as_at` then lists the record under `unknown_for` and has the day under `looks_like_edition`.
[`test_checked_dates.py`](test_checked_dates.py) reads the real tree with its own lists of keys, and fails on any date of form 1 or 2 that these rules should have caught.
This is stricter than it need be for some registers: a publisher's statement of currency that is more than 60 days older than the encoding gives form 3.

After any form:

- For a past date for which we hold a text but have not established from when it applied, it adds `We have not established from what date it applied.`
- For a date for which we hold no text, it adds `We hold no text for {Q}.`, and, where the encoding's dated rule cites an amending instrument, `This answer follows the encoding's dated rule, citing {instrument}; that text was not checked here.`

The day of the last change is the author's date, in UTC, of the newest commit that added or altered a `.l4` file under the encoding's folder ([`l4_history.py`](l4_history.py)).
A rename that leaves the content as it was is not a change.
With an uncommitted `.l4` file, or no history, form 2 is not given.

Nothing calls the function yet: no service and no page of a reply carries the sentence (proposed, not landed).

Failures that give no sign, to read before relying on a D:

- **`current_to` is read through the tables of `report.py`, except that a bare `version` date and a date in the prose of `in_force` are left out.**
  `as_at` and `as_in_force_at` count only where the record says, in words the script knows, that the date is how current the text is, or where it is also a day of reading; a date read from a cover does not count.
  A record that says it in other words loses its statement, and D is then later than it should be.
  A record that uses those words for a date a version took effect keeps it, and only the rules above can catch it.
  A publisher's statement of currency that sits only in `in_force` or `version` is not seen, and D is then later than it should be.
- A source that was checked again moves D only as far as `matches_text_read_on`.
- D speaks for the records listed, and an encoding may rest on a text that is not listed.
- `--check` does not run `derive_sources.py`, so after an edit to a quoted line in the L4 `matches_text_read_on` and form 1 stand for a stored text, and the check stays green.
  For a linked source they do not: the recorded comparison is void once a quote line changes (section 11).

## 8. Where `source_records` comes from

[`derive_sources.py`](derive_sources.py) writes it from the tree, and nothing in it is typed by hand.

```
python3 -I docs/source-record/derive_sources.py          # says what it would do
python3 -I docs/source-record/derive_sources.py --write  # writes it
```

An encoding whose `.l4` files quote deposited text with `-- src:` lines rests on the records of the quoted files.
`matches_text_read_on` is the record's `read_on`, only when every quoted line is found in the committed file and the record's words hash is the hash of the committed bytes.
An encoding with no quote lines, in a subject with exactly one record, rests on that record with no `matches_text_read_on`, because no line of it was looked for in the text; this one is derived when the page is made and is not written.
Every other encoding has no `source_records`.
The script's output lists every record whose hash matches the file only with Windows line endings.

It is not run by any check, so an encoding added later has no `source_records` until someone runs it (silent).

## 9. The generated page and field

[`checked_page.py`](checked_page.py) writes `text_checked_as_at` into each `encoding.json` that has `source_records`, and writes [`subjects/CHECKED-AS-AT.md`](../../subjects/CHECKED-AS-AT.md), one line for each encoding.

```
python3 -I docs/source-record/checked_page.py --write
python3 -I docs/source-record/checked_page.py --check
```

The output depends on the files and on the git history of the `.l4` files, so it says no age in days.
It needs the whole history: both forms stop in a shallow clone, and the workflow checks out with `fetch-depth: 0`.
Commit a changed `.l4` file before `--write`, or its encoding is taken to have no day of change (the script says so).
Where `subjects/CHECKED-AS-AT.md` does not exist, `--check` says so and passes, so that the code can be merged before the page; a page that is deleted passes too (silent).
The workflow runs on a pull request and on a push to `main` that changes an `encoding.json`, a record, an `.l4` file, the page or this folder.
What turns it red:

- On either, a failing test, including `test_checked_dates.py`, which reads the real tree: a pull request that adds a date of the kind section 7 describes turns red.
- On a push to `main`, a page or generated field that is not what the records give.
- On a pull request, the same only warns, because a merge of someone else's pull request can put the page out of date.
  `--check` exits 3 for this, so a script that fails for another reason still turns the pull request red.

So after such a merge `main` is red until someone runs `--write` and commits the result, and two pull requests open at once that both change the page can conflict in it.
`--check` does not re-run `derive_sources.py`, so an edited quoted line leaves form 1 standing (silent).
Both forms stop with an error where tracked files under `subjects/` are not on disk, as in a sparse checkout, because the page would otherwise leave them out without saying so.
The workflow is not a required check on `main`.

Further choices decided by Claude 2026-12-30, pending Meng's review:

- A line names only the first source that leaves D unknown.
  Cost: the others are seen only in `encoding.json`.
- The sibling and edition columns are filled only where a subject has more than one encoding, and an edition statement is cut at 200 characters.
  Cost: a single encoding's editions are read from its `encoding.json`.
- Addresses in an edition statement are replaced by `(url)`.
  Cost: the page's words differ from the file's.

## 10. L4 edits that record nothing

[`unrecorded_changes.py`](unrecorded_changes.py) lists the encodings whose `.l4` files differ from a base commit with neither a new `version` nor a new entry in `changes`.
It never fails, and the workflow prints its list on a pull request.

```
python3 -I docs/source-record/unrecorded_changes.py --base origin/main
```

It does not see a `changes` entry that was edited in place of added, or whether an entry says anything true (silent).
When the two commits cannot be compared it says so and lists nothing.

## 11. A linked source

The rule is Meng's, of 2027-01-01T19:25:58Z: every new encoding links to its source and leaves the text out; texts already here stay; and the change is made together with richer source-version and effective-date metadata.
Everything else in this section was decided by Claude 2027-01-02, pending Meng's review.

It extends Meng's convention of 2026-10-01, that an openly published document is cited by its URL and `sha256` and fetched from its publisher ([encoding guide, section 8](../../ENCODING-GUIDE.md#8-sources)).
Three subjects that already followed it had a script beside the encoding that fetched each document, refused other bytes and converted it; those scripts left `subjects/` with the others on 2026-12-23 and are in the git history.
`fetch_again.py` and the converters take their form from them: every input named with its recorded digest, a check that what came back is the expected thing before it is used, and the text written beside the download.
The one difference is what is compared: the words, because a web page's bytes change between visits.

**The record.**
`words` has no `text_file`, and `text_file_absent_reason` says why (for example "linked, not stored: policy of 2027-01-02").
`words.sha256` and `words.chars` are required, and are those of the converted text as UTF-8 with LF line ends.
`sha256` is of its bytes, and `chars` counts its characters (Unicode code points), not its bytes.
[`examples/example-linked.json`](examples/example-linked.json) is a whole linked record, invented.
`words_absent_reason` keeps its old meaning: there are no words at all.
`proof` is required: `inputs[]`, each with `url`, `edition` (which edition that download shows, in words or as a day), `download_sha256` and `read_on`, and an `archive` address only where a capture already exists (never ask an archive to make one).
A web page's download hash changes between visits; the words hash is the one that lasts.
`proof.converter` names a script under [`converters/`](converters/), with its `version` and `converter_sha256`.
Where no converter can be kept, `converter_absent_reason` says why, and "Text checked as at" (form 1 of section 7) is then not available.

**A converter** is one Python file, named with small letters, digits and `_` and ending `.py`, using the standard library only and making no network request.
It has `VERSION`, a string, and `convert(downloads) -> str`: `downloads` is a list of the bodies as `bytes`, in the order of `proof.inputs[]`, and the result is the text with LF line ends.
It raises where a download is not of the shape it expects, so that a changed page is not converted into different words.
`converter_sha256` is the sha256 of that file.

**The record's file** is `<stem>.meta.json`, and the stem starts with a letter, because a quote line names it.
No text or download with that stem, and no `<words sha256>.txt`, is in the subject's folder: `check.sh` fails one that is.

**Check a record** before you commit it:

```
python3 -I docs/source-record/check_records.py subjects/<...>/<stem>.meta.json
```

Without a file it checks every record under `subjects/`, as CI does.
`copy_kept: true` says that a copy of the downloads and the text is kept outside the repository; the record does not say where.

**A text pinned in a public git repository** may be an input instead of a download: `repository`, `commit` (40 hexadecimal digits), `path`, `blob` (the git blob id) and `pins`, which reads "the mirror's words, not the publisher's".
A pin shows what the mirror holds, and a mirror can leave things out: the pilot of [pull request 113](https://github.com/legalese/commons/pull/113), which is not merged, found that 3 of its 32 mirror texts lack footnotes that the deposit keeps.
A commit date is not an edition date.
Nothing fetches a pin yet.

**Quotations.**
[`check.sh`](../../.claude/skills/encoding-a-subject/check.sh) compares a linked source's quote lines with the copy you give it, `--texts DIR` or `SOURCE_TEXT_DIR`, named `<sha256>.txt` or `<record stem>.txt`.
Each quote line is compared; or NOT COMPARED, because the text is not there, which passes and is counted on the last line; or wrong, which fails: it does not match, or the text there does not have the record's sha256.
CI has no copy, so in CI they are NOT COMPARED.

**The recorded comparison.**
[`record_comparison.py`](record_comparison.py) runs that comparison and, when every quote line was compared and found, writes `encoder_comparison` into `encoding.json`: the day, a sha256 of the quote lines and the words sha256 of each text.
It is the encoder's own comparison, and CI has not repeated it.
It also keeps the path and sha256 of each stored text that the quote lines were compared with.
"Text checked as at D" may rest on it, with the sentence as Meng ruled it on 2026-12-29, and the generated page says once that for a linked source the comparison is the encoder's own.
It is void once a quote line changes; once a record it names gives another words hash, names no converter or is no longer linked; once a stored text it used has other bytes or is gone; or once the subject of any of these is no longer quoted.

**Fetching again.**

```
python3 -I docs/source-record/fetch_again.py subjects/<...>/<stem>.meta.json
```

For each record it says "same words", "different words, look for a new edition", or "could not check" with why.
It also says how many downloads have other bytes than recorded, which is information and not a verdict.
`--save DIR` writes the converted text as `DIR/<stem>.txt` and each download as `DIR/<stem>-<last part of its address>` (numbered where two would have one name), so that a later edition replaces the same files; give `check.sh --texts DIR` that folder.
Words that are not the record's are written as `DIR/<their sha256>.txt`, and their downloads with that hash in the name, so that the copy the record describes stays.
With `--compare FOLDER` it repeats the comparison when the words are the same.
It reads robots.txt first, makes one request for each input, retries nothing, passes no challenge, asks a host nothing more after it has refused, follows no redirect to another host, waits 20 seconds and makes at most 20 requests at the Federal Register of Legislation, and makes no request to a host on a register hold.

**Failures that give no sign.**

- A record's hashes are typed in by whoever makes it: nothing in CI fetches the source, so a wrong words hash shows only when someone compares or fetches again.
- `encoder_comparison` is a file in the repository like any other, so one written by hand is not told apart from one the script wrote.
- Where an encoding quotes a linked source that is not there and also a stored text, a quotation that names no text and is in no file at hand is counted as not compared, not failed, because it cannot be told which text it is from.
- A challenge page is known by Cloudflare's marks only: another vendor's, sent with status 200, reaches the converter, which is expected to refuse it.
- `fetch_again.py` compares words only: a change of the law that the converter leaves out, such as a note outside the section text, reads as "same words".
- A new converter lies outside `subjects/`, where [`encoding-pr.yml`](../../.github/workflows/encoding-pr.yml) lets only a maintainer's pull request through.

## 12. The list of editions

Everything in this section was decided by Claude 2027-01-02, pending Meng's review.

Where the register publishes its list of editions, the record pins it in `edition_list`.
No record under `subjects/` has one yet, so the field is untried on a real record: a first list waits for a person to save a register's page of dated versions, or for a register that serves automated reading.
It is optional, and unlike the fields of section 1 it may be absent with no reason.
[`examples/example-edition-list.json`](examples/example-edition-list.json) is a whole record with one, invented.

- `url` is the address of the list, and `read_on` is the day we read it.
- `editions` has one entry for each edition, oldest first: `from`, the first day of the edition, and `url`, its address.
- `to` is needed only where the register shows that an edition ended and the next did not begin that day; it is the day after the last day, as in `edition.to`.
- Where the law was repealed or expired, the last edition has a `to`.
  An entry of the register that only marks the repeal is not an edition.
- Editions the register lists that had not begun on `read_on` are entries like any other.
- An edition announced with no day cannot be entered.

`check_records.py` refuses a list that:

- is out of order, has two editions from one day or one address twice, or has overlapping editions;
- has no `read_on`, or one that has not come yet;
- does not contain the record's own `edition.from`;
- ends the record's own edition on another day than `edition.to`;
- was read no later than the record's `read_on` or `checked_on`, and gives another edition, or none, for the later of those two days, where `edition.to` is `null`, which says that the record's edition was then the current one;
- has no `to` on its last edition, or one later than the day after `law_ends.on`, where the record says that the law ends.

So a record that gives no `edition.from` cannot have a list, and neither can a register that publishes two editions from the same day.

**The rule.**
The edition for a day is the listed one with the latest `from` that is not after the day, unless its `to` is on or before the day; then, or where none has begun, no edition covers that day.
For a day after `read_on` the answer is "not known".

```
python3 -I docs/source-record/editions.py subjects/<...>/<stem>.meta.json 2026-12-01
```

| exit status | answer |
|---|---|
| 0 | an edition |
| 4 | no edition covers that day |
| 3 | not known: the day is after `read_on` |
| 2 | no answer: a record with no list or a wrong one, or a day not written as a date |

Status 1 is never an answer, because Python gives it when a script stops on an error.
`edition_on` in [`editions.py`](editions.py) is the same rule as a function.

**What an answer does not say.**

- "No edition covers that day" is about the list: before its first entry, the law may have existed in a form the register does not list.
- With "not known" the command also prints what the list showed for that day when it was read, including an edition then listed to begin later (`listed_then` in the function).
  You may say "on `read_on` the register listed this edition for that day".
  You may not say that it is the edition for that day, because the register may since have added, moved or ended one.

**Failures that give no sign.**

- A register can add an edition that begins before `read_on`, and the answer for a day already covered is then wrong until the list is read again.
- A register can be behind the law: `edition.current_to` is the day the publisher vouches for, and the rule does not look at it.
- The list is typed in by whoever makes the record, and nothing fetches it to compare: a missed edition gives the one before it, and so does a missed `to`.
- The address of the record's own edition in the list is not compared with the addresses in `proof`, and an address that always shows the newest text is not told apart from an edition's own.
- `check_records.py` reads `*.meta.json` files, so a list in an entry of a `source-bundle.json` is not checked.
- The function trusts the list it is given; check the record first, as the command does.
- An edition's day is not the day a provision takes effect, which is `in_force`. The report of section 13 compares the dated arms of an encoding with the days of this list; no record has a list yet.

## 13. Dated arms

Everything in this section was decided by Claude 2027-01-02, pending Meng's review.

A dated arm is a branch whose result depends on the rules' effective date.
[`dated_arms.py`](dated_arms.py) lists the arms and says, for each, which edition or commencement it rests on, or why that cannot be said.
It is a report and not a gate: it writes nothing into the tree and exits 0 whatever it finds.
It opens with a count of what the arms that are not tied lack, and for which days, so that a reader can see what to fill first.
`source_records` and "text checked as at D" are unchanged by it.

```
python3 -I docs/source-record/dated_arms.py                    # a summary and one table for each file
python3 -I docs/source-record/dated_arms.py --tsv arms.tsv     # also one line for each arm
```

**What counts as an arm.**
It is one comparison of `RULES EFFECTIVE DATE`, or of a name that only stands for it, with a day.
The comparison may be written in words or symbols, and a ditto mark (`^`) is read as the token above it, so `IF ^ ...` is an arm of its own.
Where a function of one input compares the rules date with the day it is given, each call is an arm and the function is not.
A test or probe, arithmetic on the date and a stored date are listed as reads that are not arms.

**The records looked at** are those of the file's subject, and of the subjects that the encoding's `encoding.json` names in `quoted_subjects` or `source_records`: every `*.meta.json` and every document of a `source-bundle.json`.

| result | what it means |
|---|---|
| tied | the L4 written at the day names the record, or the instrument number in the record's title or citation, and the record gives the same day as a commencement (of the whole or of one provision), as an edition, as the first day a bundle's document covers, or in its list of editions |
| same day only | a record has that day and the L4 does not name it. The two dates may have nothing to do with each other |
| not tied | no record; no record with that day; the record named gives another day or none; or the day is not written as a date |

"The L4 written at the day" is the definition of the day, the line of the comparison, and the comments and annotations above each.
Where a statement holds several arms, what is written above the whole statement is not counted for any one of them; a comment directly above the arm's own line is.
A day defined in two ways, and a sum such as the day plus 30, are "not a day" here, and the arm is not tied.
To tie an arm, name the record there, as a `-- src:<record stem>:N` line or `@ref` does.

**Failures that give no sign.**
The L4 is read as text with comments, annotations and strings removed; nothing is parsed or type-checked.

- A date that reaches a branch any other way is not listed as an arm: kept in a variable or a record field, passed to a function, subtracted from, or compared by a function of several inputs. The read itself is listed, with the reason.
- A read or a call in a folder where no `.l4` file has the words `RULES EFFECTIVE DATE` is not seen at all, even if the file imports one that does.
- A branch on a test that an arm defines (`IF` *the rules in force are those of V2*) is not listed where it is used, and the report says only how many files do that.
- A day that a rule computes, and a day held in a table of versions, is "not tied" although a reader can see which day it is.
- A branch on `TODAY`, on the valid time, or on a date given as an input is not a dated arm here.
- A tie shows that the L4 names the record and that the days agree. It does not show that the law says this provision changed that day.
- A comment or annotation may name an instrument for another reason, and if that instrument's record happens to give the same day the arm is tied to it.
- "First day covered" is the encoder's statement in the bundle that the text applies from that day; it is not checked against the text.
- A record's list of old version days (`historical_versions`) is not read.
- A record's `in_force` sentence is read only for "come into operation (or force) on D", and not at all where it names another instrument.
- A record whose title names another instrument's number first is taken to have that number.

The tests are [`test_dated_arms.py`](test_dated_arms.py).
