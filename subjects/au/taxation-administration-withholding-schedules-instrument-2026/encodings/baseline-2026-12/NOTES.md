# Withholding with and without a tax file number — baseline encoding

**Method: baseline** (REQ-0065, 24 December 2026). No independent test pass and no human gate. Not for use as advice.

## What is encoded

Two instruments: Schedule 1 of the Taxation Administration (Withholding Schedules) Instrument 2026 (F2026L00716), scales 2 and 4 and the weekly, fortnightly and monthly steps; and
s 4(1) of the Taxation Administration: Withholding Variation to Nil for Low Income Minors Legislative Instrument 2022 (F2022L01145), deposited as its own subject.

Not encoded: scales 1, 3, 5 and 6; tax offsets and Medicare levy adjustments; study and training support loans; 53 or 27
pay years; quarterly and twice-monthly pay; allowances; Schedules 2 to 15; the ABN limb of the variation (s 4(2)).

## Seat

**The worker (the payee).** The employer is the one with the duty to withhold; an employer's seat is not written.

## Finding: the 47% rate is not the answer for a low-paid minor

The ledger entry asks for the no-tax-file-number rate. A worker under 18 with no declaration in effect, paid no more than
$350 a week ($700 a fortnight, $1,517 a month), has nothing withheld (F2022L01145 s 4(1)). Asserted. Above the limit, 47%
of the whole pay is withheld (resident). Asserted. With a number quoted and the threshold claimed, a week under $362 has
nothing withheld. Asserted.

## Forks

| Question | Taken | The other reading |
|---|---|---|
| Fortnightly pay with no number: halve first, as for the scales? | No: the rate is applied to the earnings of the pay ("For scale 4 no coefficients are necessary") | Work out a weekly amount and double it; the result can differ by a dollar |
| Which pay is compared with the $350 limit? | The amount to be received, cents included | Whole dollars only, as scale 4 does |
| Number quoted but no declaration in effect | No scale 2, since the threshold is claimed in the declaration; answered "not encoded" (or nil for a low-paid minor) | - |

## Not covered

- Payments before 1 July 2026. c020 is dated 14 March 2018; the variation in force then appears to have been F2012L00884,
  which F2022L01145 repeals, and it was not read. The 2018 schedules were not read.
- Who may claim an exemption from quoting a tax file number is asked, not worked out.
- The workbench replay named in REQ-0065's `closes_when` was not run.

## Checks

With `l4-ide-build-122` (`check.sh` passed): `whw-cases.l4` 36 of 36, **0 failed, 0 refused, 0 errors, 0 warnings.**
