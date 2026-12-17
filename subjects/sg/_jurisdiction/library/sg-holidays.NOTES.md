# Singapore public holidays: the dated list behind `sg-holidays`

Status: **draft, 2026-12-02, revised 2026-12-04.** The module and its tests are written; the gate counts are below. Wiring to the calendar library of legalese/l4-ide#744 is proposed, not landed.

## Source, licence, window

The legal source is the Holidays Act 1998 (in this repository at `subjects/sg/holidays-act-1998/`): the Schedule names the days, and section 5 lets the President declare others.
Section 4(2) adds a day, and the Sunday stays a holiday: "Subject to the provisions of this Act, if any day specified in the Schedule falls on a Sunday, the day next following not being itself a public holiday is declared a public holiday in Singapore."
The dates of the lunar days are given each year in a Government Gazette notice, "Public Holidays in YYYY":

| Year | Official source | Retrieved | sha256 of what was retrieved |
|---|---|---|---|
| 2025 | Government Gazette No. 2493, first published 5 August 2024 | 2026-12-02 | `4a6c0dd2e0e88156cdeffa7fe0044fb70ce13d8877d9a6983255047574d79113` |
| 2026 | Government Gazette No. 2258, first published 16 June 2025 | 2026-12-02 | `c7fff9ceec082604da8691814d4202fe56460f7ce9c769a1154dfb39978903e7` |
| 2027 | Government Gazette No. 3467, first published 18 June 2026 | 2026-12-02 | `efa5f78937c421dc436e413738b606c094e49ecb8d9fd21e26584e17c6135c2e` |

The notices are identified here by their Gazette numbers; the e-Gazette is at https://www.egazette.gov.sg.

**Licence: no open licence found; the Gazette dates rest on a revocable permission.** The e-Gazette Terms of Use (https://www.egazette.gov.sg/terms-of-use, read 2026-12-02, sha256 `00d317435cfecbed447a66de7fd6f4e483be350eb299e9fe7009c9e65daff72d`) grant, in clause 11, a permission to reproduce e-Gazettes in any print or electronic material, on conditions: a statement that they are subject to Singapore Government copyright and reproduced with its permission, a statement that readers may check the website for the latest, the producer's responsibility for accuracy, no suggestion of affiliation, and no abusive or intrusive automated extraction; the Government may revoke or change the permission at any time without notice (the clause that follows clause 11), so what this licence line rests on can be withdrawn. The module header and `sg-holidays.PROVENANCE.json` carry that attribution.
Dates are facts; the repository holds dates and the notice number only, no notice text and no PDF.
Open for Meng: whether that is enough.

Cross-check only, never the source: the Ministry of Manpower page titled "Public holidays" (last updated 19 June 2026; its terms of use reserve all rights and bar commercial reuse of the Contents without written permission) and its three calendar files `public-holidays-sg-2025.ics`, `-2026.ics`, `-2027.ics`.
Retrieved 2026-12-02; sha256 of the page `81aef8d79fe3f9f792bd3fe90dc5582b12940cda68da6107b5199f06b84cfdd7`; of the three files `bd4b1d0063b1ad51f342c5425bf86e64ac89b3eca686f7da36249f56d28e5211`, `4c68f01ade31f7485aa130f68cea4b9ff48a52836b7b2c5ba323ba7ca8f9aa28`, `ed187d9992167d53afdf69883437772bae3fca67a4b88421f716f89de8ab71c1`.
No page text and no file copy is held here.
Result of the comparison: the 34 dates on the MOM files are exactly the 33 dates of the three yearly Gazette notices plus the polling day, whose Gazette notices are above.

First and last day covered: 2025-01-01 to 2027-12-31.

## How the files were fetched

On 2026-12-02, between 09:57 and 10:15 UTC, by `curl` with the User-Agent `legal-research-client`: five Government Gazette PDFs (Nos. 1444, 1445, 2258, 2493 and 3467) from the e-Gazette site, its terms of use page twice and its home page once, one request after another with no delay set between them.
The same day, the writ and the notice of election were fetched from the Elections Department site.
The requests did not present themselves as a browser, and nothing was done to get past any control.

No link to a Gazette PDF is given in these notes or in `sg-holidays.PROVENANCE.json`, because the e-Gazette Terms of Use allow a link to the site only where the whole page, with the site's banner and logo, is displayed (decided by Claude 2026-12-04, pending Meng's review).
Nor is the Ministry of Manpower linked: its terms of use ask for its permission before a link to an inner page, and for written notice before a link to the home page.

Clause 11 of the e-Gazette Terms of Use (the page as saved that day, sha256 `00d317435cfecbed447a66de7fd6f4e483be350eb299e9fe7009c9e65daff72d`) lays two further conditions on a reproducer who, directly or through an affiliate or agent, takes e-Gazettes by program.
One concerns manner: the taking may not abuse, intrude or deceive.
The other concerns effect: the site must run as well as before and suffer no injury, and its security may be neither broken nor sidestepped.
On these facts both are read as met (decided by Claude 2026-12-04, pending Meng's review).

## What is computed and what is tabulated

Computed: New Year's Day (1 January), Good Friday (Easter), Labour Day (1 May), National Day (9 August), Christmas Day (25 December), and the Monday after any Schedule day on a Sunday (Act s 4(2)), checked against each Gazette year.
Tabulated: Chinese New Year (two days), Hari Raya Puasa, Hari Raya Haji, Vesak Day, Deepavali, whose dates the Gazette gives each year.

**Rows that rest on the Gazette notices:** all 33 dates they list, and the four Mondays after a Schedule day on a Sunday (2026-06-01, 2026-08-10, 2026-11-09, 2027-02-08) under Holidays Act s 4(2).

**The polling day** (2025-05-03) rests on two Gazette notices, so **no row rests on the MOM page alone**:

| Date | What | Legal basis | Source of the date |
|---|---|---|---|
| 2025-05-03 | Polling day, general election | Parliamentary Elections Act 1954 s 35 (in this repository) | Government Gazette Nos. 1444 and 1445, Notices of Contested Election first published 23 April 2025, under ss 34A(6) and 34(6) respectively, each naming 3 May 2025 as the day of the poll in Singapore (sha256 `b2b0c81291425010bed6e7bc0330ff5c8209adfcdcdd28c978a7232842895c2c` and `cfd0209b62a548b24510328ebd260e6f33f7b2c6610a606be10d5a5dd934c7e4`, retrieved 2026-12-02; https://www.egazette.gov.sg) |

The Writ (No. 1333) and the Notice of Election (No. 1334), first published 15 April 2025, do not themselves state polling day: the Writ leaves the date to the notices of contested election required by ss 34(6)(d) and 34A(6)(d), which are Nos. 1444 and 1445 and the notices for the other contested divisions.

## Forks (decided by Claude 2026-12-02, pending Meng's review)

1. **The Sunday rule is for everyone** (reading A: section 4(2) as printed, with the footnote in the 2026 and 2027 notices, which marks the Monday after as a holiday without limiting it to anyone; reading B: the MOM page's wording, which makes the Monday a holiday for a person whose rest day is that Sunday, a rule for employees only). Taken A; the MOM calendar files list the Sunday only, not the Monday.
2. **Polling day is a public holiday** by Parliamentary Elections Act s 35, so it is in the table; by-elections and presidential elections are not in the window.
3. **Window**: 2025-01-01 to 2027-12-31, what the three notices cover. Earlier years need earlier notices; later years wait for the 2028 notice (about June 2027).
4. Outside the window the calendar refuses, naming the table and its last day, 2027-12-31; so does every list of one year, although its computed days could be given (decided by Claude 2026-12-04, pending Meng's review).

## The module, its tests and how an encoding uses it

- `sg-holidays.l4`: no place argument. `is a Singapore public holiday` is a predicate over DATE; `is a Singapore business day` is a calendar over DATE (TRUE means a business day); `is provisionally a Singapore business day` counts weekends only beyond the table; `the Singapore public holidays` year and `the Singapore public holidays over the whole table` are LISTs OF DATE. Outside 2025-01-01 to 2027-12-31 the predicate, the business-day calendar and every list of one year `REFUSE`, naming the table and its last day. A list cannot refuse a day once it is made: a list of one year or of the whole table holds its own days and says nothing about any other, so a calendar built from it treats every other weekday as a business day, including one outside the years the list was made for. Handing a list to a calendar library is proposed, not landed: the draft legalese/l4-ide#744 (head 38b3f3e, read 2026-12-04) has `weekdays except the dates` for a LIST OF DATE, and no released library defines it.
- `sg-holidays-tests.l4` (generated by `sg-holidays-tests.gen.py` from `sg-holidays.dates.tsv`): 40 assertions, 3 of them the whole Gazette list for each year and 1 the whole-table list against all 38 dated days; the expected dates and counts come from the dated list, not from what the module computes. Mutation check (2026-12-04): fourteen changes to the module (the Sunday rule off, the section 4(2) clash rule, Good Friday, the polling day, a typo in one lunar date, each window edge moved by one day either way, each of the three refusals of a year outside the window removed, a year dropped from the whole-table list, and a year repeated there in place of another) each turn at least one assertion red; the clash rule needed a test on the helper itself, because no year in the window has the clash.
- `sg-holidays.PROVENANCE.json` is read by `docs/check-library-copies.py`, which compares its first and last day with the two window definitions in the module.
- Gate: `check.sh` of the `encoding-a-subject` skill, run on this folder with the shelf `l4` unstable-20261126-1be4053 and with main 1.6.112: 0 errors, 40 satisfied, 0 failed, 0 refused on both. **Target: `main` build 109 or newer** (`REFUSE` and `YMD`). An encoding that imports it holds a byte-for-byte copy and records, in its `encoding.json`, `"copied_modules": {"sg-holidays.l4": {"original": "subjects/sg/_jurisdiction/library/sg-holidays.l4", "sha256": "<its sha256>"}}`.
- Not done: wiring to the calendar library and roll functions of legalese/l4-ide#744 (proposed, not landed; as drafted its calendars are functions over day numbers).

## Cross-check the module passes

The module's holiday days for 2025 to 2027 equal `sg-holidays.dates.tsv` (all kinds) and the MOM calendar files plus the four Mondays that section 4(2) adds (2026-06-01, 2026-08-10, 2026-11-09 and 2027-02-08).
