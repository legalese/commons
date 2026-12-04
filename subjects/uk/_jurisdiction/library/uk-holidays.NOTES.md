# UK bank holidays: the dated list behind `uk-holidays`

Status: **draft, 2026-12-02, revised 2026-12-04.** The module and its tests are written; the gate counts are below. Wiring to the calendar library of legalese/l4-ide#744 is proposed, not landed.
This folder holds the sources, the rules, the dated list, the module and its tests.

## Source, licence, window

| | |
|---|---|
| Official source | GOV.UK, "UK bank holidays": https://www.gov.uk/bank-holidays.json (the page https://www.gov.uk/bank-holidays) |
| Licence | Open Government Licence v3.0, stated in the page footer ("All content is available under the Open Government Licence v3.0, except where otherwise stated"): https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ |
| Attribution | Contains public sector information licensed under the Open Government Licence v3.0. (in the module header, the tests header and `uk-holidays.PROVENANCE.json`, with the source URL and the retrieval date) |
| Retrieved | 2026-12-02 |
| sha256 of what was retrieved | `d699abfad684b428392302cd9f3fd32f3550ff11ede9e6870954e5ea9046dd2c` (20,070 bytes) |
| Divisions | `england-and-wales`, `scotland`, `northern-ireland` (the keys of the GOV.UK file and of `uk-holidays.dates.tsv`; the module's argument is `Division`: `England and Wales`, `Scotland`, `Northern Ireland`) |
| First and last day covered | 2021-01-01 to 2029-12-31 (the source lists events from 2021-01-01 to 2029-12-26; 26 December and its substitutes are the last bank holidays of a year) |

The retrieved file is not copied here; its path, retrieval date and sha256 are the record.
`uk-holidays.dates.tsv` holds dates and short labels of our own only, no GOV.UK text, and the 27 whole-list assertions of `uk-holidays-tests.l4` embed dates only: they are the cross-check against the official list.

## What is computed and what is tabulated

The statutory days are computed from the rules below, for each year of the window; the module refuses a year outside it.
Only days that a proclamation added or removed are tabulated.
Written from the pattern of the official list and checked against it for every year 2021 to 2029 and every division: the rules reproduce 240 of the 253 listed dates, and the other 13 are the proclaimed days below.
The rules have **not** yet been read against the text of the Banking and Financial Dealings Act 1971 (not in the commons deposit); the official list is the check.

| Division | Computed days |
|---|---|
| all three | New Year's Day (1 January); Good Friday; early May (first Monday in May); spring (last Monday in May); Christmas Day (25 December); Boxing Day (26 December); a day that falls on a Saturday or Sunday moves to the next weekday not already a holiday |
| England and Wales, Northern Ireland | Easter Monday |
| England and Wales, Northern Ireland | summer: last Monday in August |
| Scotland | 2 January; summer: first Monday in August; St Andrew's Day (30 November) |
| Northern Ireland | 17 March; 12 July |

Easter by the anonymous Gregorian algorithm (as in `jl4/examples/ok/closing-the-loop/feiertage.l4` of legalese/l4-ide, branch `unstable`).

Proclaimed (tabulated), from the official list:

| Date | Divisions | What |
|---|---|---|
| 2022-05-30 | all three | **removed**: the spring holiday that the 2022 proclamation moved |
| 2022-06-02 | all three | the spring holiday, moved here |
| 2022-06-03 | all three | Platinum Jubilee |
| 2022-09-19 | all three | day of the State funeral |
| 2023-05-08 | all three | coronation |
| 2026-06-15 | Scotland | World Cup |

**Open**: no proclamation is cited.
Each should be cited once its text has been read; until then the GOV.UK list is the only source for these six rows.

## Forks (decided by Claude 2026-12-02, pending Meng's review)

1. **Window** (reading A: 2021-01-01 to 2029-12-31, as the source lists; reading B: also earlier years from older GOV.UK lists). Taken A, because it is what the one official source covers; 2012 to 2020 can be added with their own retrieval record.
2. **Outside the window the calendar refuses**, naming the table and its last day, 2029-12-31. The provisional calendar, which counts weekends only beyond the table, is a separate name.
3. **A proclaimed day not yet listed** (a future jubilee) is not in the table until GOV.UK lists it; correcting the table is a new retrieval and a new sha256.
4. **A year outside the window refuses in the lists of one year too** (`the UK bank holidays`, `the statutory UK bank holidays`), although the rules could compute its statutory days (decided by Claude 2026-12-04, pending Meng's review). The whole-table list takes no year, and a list cannot refuse a day it is asked about.

## The module, its tests and how an encoding uses it

- `uk-holidays.l4`: `Division` (England and Wales, Scotland, Northern Ireland) is the place argument. `is a UK bank holiday` is a predicate over DATE; `is a UK business day` is a calendar over DATE (TRUE means a business day); `is provisionally a UK business day` counts weekends only beyond the table; `the UK bank holidays` division year, `the statutory UK bank holidays` division year and `the UK bank holidays over the whole table` division are LISTs OF DATE. Outside 2021-01-01 to 2029-12-31 the predicate, the business-day calendar and the two lists of one year `REFUSE`, naming the table and its last day. The whole-table list cannot refuse a day: it holds no day outside the window, so a calendar built from it treats a weekday out there as a business day. Handing it to a calendar library is proposed, not landed: the draft legalese/l4-ide#744 (head 38b3f3e, read 2026-12-04) has `weekdays except the dates` for a LIST OF DATE, and no released library defines it.
- `uk-holidays-tests.l4` (generated by `uk-holidays-tests.gen.py` from `uk-holidays.dates.tsv`): 55 assertions, 27 of them the whole GOV.UK list for each division and year and 3 the number of days in each division's whole-table list (75, 85, 93); the expected dates and counts come from the official list, not from what the module computes. Mutation check (2026-12-04): twelve changes to the module (Boxing Day move, Easter Monday, spring Monday, a proclaimed day dropped, the removed day kept, each window edge moved by one day either way, the provisional calendar, a year dropped from the whole-table list, the refusal of a year outside the window removed) each turn at least one assertion red. The whole-table assertions count days only.
- `uk-holidays.PROVENANCE.json` is read by `docs/check-library-copies.py`, which compares its first and last day with the two window definitions in the module.
- Gate: `check.sh` of the `encoding-a-subject` skill, run on this folder with the shelf `l4` unstable-20261126-1be4053 and with main 1.6.112: 0 errors, 55 satisfied, 0 failed, 0 refused on both. **Target: `main` build 109 or newer** (the module uses `REFUSE` and `YMD`; build 98 reads neither). The unit of reuse is the file: an encoding that imports it holds a byte-for-byte copy and records, in its `encoding.json`, `"copied_modules": {"uk-holidays.l4": {"original": "subjects/uk/_jurisdiction/library/uk-holidays.l4", "sha256": "<its sha256>"}}`; the check fails when the copy and the original differ.
- Not done: wiring to the calendar library and roll functions of legalese/l4-ide#744 (proposed, not landed; as drafted its calendars are functions over day numbers); the module defines its own business-day calendar over DATE for now.

## Cross-check the module passes

For each division and each year in the window, the module's holiday days equal `uk-holidays.dates.tsv` (kinds `computed` and `proclaimed`, minus `removed`) and the GOV.UK file listed above.
