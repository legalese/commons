# Land Titles Act 1993: survivorship (baseline, December 2026)

Written for REQ-0011: does a flat held by a married couple as joint tenants pass to the survivor outside the will?

## Seat

The surviving co-owner.

## What is encoded

Land Titles Act 1993 ss 53(1), (5), (6) and 114(1), (2), read with Wills Act 1838 s 3(1).

| Provision | Disposition |
|---|---|
| s 53(1) | encoded (joint unless described as tenants-in-common) |
| s 53(2)-(4) | out of scope: shares of tenants-in-common and making a joint tenancy, not asked here |
| s 53(5), (6) | encoded (severance by a served and registered declaration) |
| s 53(7), (8) | out of scope: trusts and producing the title |
| s 114(1), (2) | encoded |
| s 114(3), (4) | out of scope: defeasance, estate duty |
| Wills Act s 3(1) | encoded as an inference (see below) |

## What the answer is

For e088 the surviving wife takes the flat by survivorship; it is not part of the estate, and the will does not pass it.

## Fork register

1. **Does death itself vest the land, or only the Registrar's entry?** Taken: the death. s 114(1) speaks of the proprietor
   "who has become entitled to that land consequent upon that death", and the entries "indicate" what has happened. The
   other reading is that nothing moves until registration.
2. **Can the will reach the interest?** Taken: no. Wills Act s 3(1) reaches what the testator is "entitled to ... at the
   time of his death", and s 114(2) says the interest "has determined". This joins two provisions; neither says it in terms.
3. **HDB flats.** Housing and Development Act 1959 s 59(1) requires the Board's consent to register "the transmission on the
   death of the owner" or a transfer by personal representatives. Taken: survivorship is neither, so the consent is not an
   input. The other reading is that the surviving joint owner's notification is a transmission needing consent. A person who
   knows HDB practice should confirm this.

## Open questions

- Whether the lives' flat lease is registered under this Act (assumed).
- The ledger classed this as case law. No decision was read; the answer here rests on the statutes.
- A Muslim's estate is left to REQ-0294.

## Checks

With `l4-ide-build-122` (`check.sh`): see `encoding.json`. The workbench replay of e088 was not run.
