# Notes — Turkish Law on National Holiday and General Public Holidays (Law No. 2429)

## Source text

Deposited in `../../registers/source-bundle/tr-2429-tr.txt` (Mevzuat Bilgi Sistemi consolidated extract of Articles 1, 2, and 3). Exempt from copyright under Article 31 of Law No. 5846 (FSEK); see `SOURCE-LICENSE.md`.

## Temporal vintages modelled

1. **Law No. 5892 (`2009-04-27`)** — Added 1 May (*Emek ve Dayanışma Günü*) to Article 2(C) as a general public holiday. Before 27 April 2009, 1 May was not a statutory public holiday under Law No. 2429.
2. **Law No. 6752 (`2016-10-29`)** — Added 15 July (*Demokrasi ve Milli Birlik Günü*) to Article 2(C) as a general public holiday. Before 29 October 2016, 15 July was not a statutory public holiday.

## Modelling notes

- **Republic Day (29 October, Art. 1 & Art. 2 final paragraph):** The sole National Holiday (*Ulusal Bayram*); begins on 28 October at 13:00 (1.5 days total), and private workplaces are legally required to close on 29 October.
- **Hijri lunar religious holidays (Art. 2(B)):** Ramazan Bayramı (3.5 days starting 13:00 on eve) and Kurban Bayramı (4.5 days starting 13:00 on eve) follow the lunar Hijri calendar announced annually by the Presidency of Religious Affairs; the caller provides boolean flags for those dates.
- **Saturday bridge rule (Art. 2(D)):** When a statutory holiday ends on Friday evening, the entire following Saturday is also a holiday.
- **Weekly rest (Art. 3(A) & (C)):** Sunday weekly rest of at least 35 hours starting no later than Saturday 13:00, with the Article 3(C) exemption for essential food/clothing retail shops.
- **Cross-statute note:** Statutory public holidays under Law No. 2429 feed directly into wage calculation under Labour Law No. 4857 Article 47 (double pay for work on national and general public holidays).

## Seat

Primary seat: `tr-2429-seat.l4` (worker, citizen, or business checking a calendar date). Month, day, and Saturday weekday are derived directly from the input `DATE` via `daydate`.

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-2429-historical-tr.txt` (Law No. 5892 adding 1 May effective `2009-04-27`, Law No. 6752 adding 15 July effective `2016-10-29`, and Law No. 7033 Art. 1 repealing Law No. 394 effective `2017-07-01`).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **4 modules; 0 errors; 17 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-2429-tr.txt *.l4: 21 src: lines, 2 runs, 2 locators, 0 problems`.

## Before trusting this encoding

- **Source-extract note:** Line 4 of `tr-2429-tr.txt` preserves a Düstur publication footnote artifact merged into the Article 1 heading from the Mevzuat text extraction; the deposited file was preserved verbatim.
- **Enacting body:** Law No. 2429 was enacted on `1981-03-17` by the National Security Council (*Milli Güvenlik Konseyi*) and subsequently amended by the TBMM.
- **Before trusting this encoding:** Independent Turkish legal review (HG1) and official annual Presidency of Religious Affairs Hijri holiday calendars for Ramazan and Kurban Bayramı are required.
