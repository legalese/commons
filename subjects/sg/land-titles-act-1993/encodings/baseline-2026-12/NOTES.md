# Land Titles Act 1993: survivorship (baseline, December 2026)

Written for REQ-0011, and extended for REQ-0294 (a Muslim couple): does a flat held by a married couple as joint tenants pass to the survivor outside the will?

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
- A Muslim owner: see the section on REQ-0294 below.

## Checks

With `l4-ide-build-122` (`check.sh`): see `encoding.json`. The workbench replay of e088 was not run.

## A Muslim owner (24 December 2026, REQ-0294)

**Answer for h074:** the mother takes the whole flat by survivorship; no half share goes to faraid.

| Source | What it gives | Deposited? |
|---|---|---|
| Land Titles Act 1993 s 114(2) | the interest determines on death | yes |
| Administration of Muslim Law Act 1966 ss 111, 112 | estate and will rules; nothing on joint tenancy | yes, in that subject |
| Shafeeg bin Salim Talib v Fatimah bte Abud bin Talib [2010] SGCA 11, [43]-[45], [69], [71] | survivorship applies; the property is not in the estate; the statute prevails over personal law | no: read at https://www.elitigation.sg/gd/s/2010_SGCA_11 on 24 December 2026, paraphrased |
| MUIS Fatwa Committee, joint tenancy, 2019 (replaces 2008) | the surviving joint tenant owns the whole; no further document needed. Not law | no: read at https://www.muis.gov.sg/resources/khutbah-and-religious-advice/fatwa/joint-tenancy-2019--english/ (last updated 21 February 2025) on 24 December 2026 |

- **Earlier religious positions**, both replaced: 1997 (the survivor holds the other half as trustee for the heirs) and
  2008 (half, unless a hibah ruqba or nuzriah was made). A family that relied on them may have divided a flat.
- **Malay intestates, s 112(3)** (division of jointly acquired property). Taken: it does not reach a registered joint
  tenancy, because the Court said at [44] that s 112 does not determine rights in land. The Court did not decide s 112(3)
  for a Malay: at [75] it held only that the section did not apply to that deceased. A domain expert should confirm.
- **Not covered:** joint bank accounts and other personal property (left open at [70]); the faraid shares (REQ-0281); a
  Muslim's will over a share held in common.
