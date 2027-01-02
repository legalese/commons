# Road traffic: speeding composition sums, as announced (baseline, December 2026)

Written for REQ-0273: a motorcyclist is caught 25 km/h over the limit on an expressway. What is the composition sum, how
many demerit points, and when is the licence suspended? **The sums are an administrative announcement, not law.**

## Seat

The motorist.

## Source

MHA, "Enhanced Penalties for Speeding Offences", 28 May 2025: https://www.mha.gov.sg/media-room/newsroom/enhanced-penalties-for-speeding-offences/ . Not deposited.

## What is encoded

| In the announcement | Disposition |
|---|---|
| Table of demerit points and composition sums, light and heavy vehicles, before and from 1 January 2026 | encoded |
| Commencement (1 January 2026; old figures to 31 December 2025) | encoded |
| Background on road safety | inert |

## Answer

**$300 and 8 points.** Suspension is in the `naive-2026-10` row (`rta-demerit-points.l4`): possible at 24 points within 24
months, or 12 within 12 months after an earlier suspension. The points agree with that row's deposited rules in every band
from 2026.

## Readings and limits

- A motorcycle is taken to be a light vehicle; the announcement does not define the classes.
- j084 is in 2049; the figures from 2026 are applied, as published today.
- Composition is offered, not owed as of right; the figures say nothing about a court's sentence.
- Additional penalties in particular zones are not in the announcement and are not encoded.
- The Police Force's own penalties page was not used: its terms bar gathering content by automated means.

The workbench replay was not run.
