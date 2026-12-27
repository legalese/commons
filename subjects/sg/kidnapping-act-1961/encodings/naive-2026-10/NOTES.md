# Kidnapping Act 1961 — naive encoding

**Seat file added on 25 December 2026.** `ka-seat.l4` is an adapter for the person who knows of or pays for a kidnapping: 6 questions with an `@export`, taking plain inputs, that build the law modules' records and pass on their answer. The law modules are unchanged. The wording of the questions and inputs is generated from the names of the rules and fields and has not been reworded by hand or reviewed. `ka-cases-seat.l4` repeats 23 assertions of the original cases through the seat file.

**Method: naive.** Straight from the deposited text with the `writing-l4-rules`
skill and nothing else. No pipeline, no coverage table, no independent test
pass, no human gate.

**Edition:** 2020 Revised Edition, informal consolidation. The deposit's arrangement
of sections runs one ahead of the body from s 7; the encoding follows the body.

**Checks:** one case file, 23 assertions satisfied, 0 errors, 0 warnings.

## Seat

**The person who knows of or pays for a kidnapping.** The rules decide whether paying ransom or staying silent is an offence and whether assets can be frozen. The author recorded no seat; this one was worked out from the rules on 23 December 2026.

## Why this Act

**14 of the 527 Singapore Acts** deposited here cite it. It is short, so this row takes
it whole. The Public Prosecutor's investigative powers (ss 7, 8, 10) are summarised,
not modelled.

## What the Act turns out to say

### 1. Paying a ransom is a crime

s 5(2): whoever "pays or provides funds for the payment of any ransom" commits an
offence punishable by up to 7 years and a fine. That includes the victim's family and
anyone who lends them the money. s 12 then says a witness who paid is not, for that
reason alone, unworthy of credit. The Act criminalises the family and relies on its
evidence. Asserted.

### 2. Knowing and staying silent is a crime, and the excuse is yours to prove

s 9(1): anyone aware of a kidnapping, or of an intention to commit one, must inform the
police "forthwith". A reasonable excuse is a defence, but "the burden of proving which
shall lie upon the person so aware". The maximum is $1,000 or 12 months. Asserted.

### 3. The penalty ladder

- **s 3:** kidnapping for ransom is punishable by death or life imprisonment, with
  caning if not sentenced to death.
- **s 4:** receiving ransom knowingly carries up to 10 years and caning.
- **s 5(1):** negotiating to obtain ransom carries up to 10 years and caning.
- **s 5(2):** paying or funding ransom carries up to 7 years and a fine.

Asserted.

### 4. Smaller things worth recording

- **s 6:** the Public Prosecutor may freeze a bank account for up to one month (encoded
  as 31 days). A bank manager who ignores the order faces $3,000 or 3 years.
- **s 13:** unexplained wealth may corroborate testimony that the accused received a
  ransom, including wealth held by others on the accused's behalf.
- **s 14:** an informer's identity is protected unless the informer knowingly lied or
  justice requires disclosure.

## What would need doing before this is worth anything

- The Penal Code definitions of abduction, wrongful restraint and wrongful confinement
  (ss 339, 340, 362) are taken as inputs.
- Whether the Public Prosecutor in practice prosecutes paying families under s 5(2) is a
  question for prosecutorial records and case law, neither of which was searched.
