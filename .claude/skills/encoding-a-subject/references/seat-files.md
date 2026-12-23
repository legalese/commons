# Seat files: an example

One invented provision, encoded once and asked from two seats.

> **4.** (1) The landlord may require the tenant to leave if the landlord has given notice in writing of at least 28 days.

**The law module, `ta-notice.l4`:** the law's words, nobody's side, no `@export`.

```l4
DECLARE Notice HAS
    `in writing` IS A BOOLEAN
    `length in days` IS A NUMBER

@ref s 4(1)
GIVEN notice IS A Notice
GIVETH A BOOLEAN
DECIDE `the landlord may require the tenant to leave` IF
        notice's `in writing`
    AND notice's `length in days` AT LEAST 28
```

**The tenant's seat file, `ta-seat.l4`:** plain inputs in, the law's rule called, its answer out.

```l4
IMPORT `ta-notice`

§ `Being asked to leave`

@export Can my landlord make me leave (s 4(1))?
GIVEN `I was told in writing` IS A BOOLEAN @desc Did your landlord give you the notice in writing?
      `days I was given` IS A NUMBER @desc How many days' notice did your landlord give you?
GIVETH A BOOLEAN
DECIDE `Can my landlord make me leave` IF
    `the landlord may require the tenant to leave` `my notice`
    WHERE
        `my notice` MEANS Notice WITH
            `in writing` IS `I was told in writing`
            `length in days` IS `days I was given`
```

**The landlord's seat file, `ta-seat-landlord.l4`:** the same rule, asked from the other side.

```l4
IMPORT `ta-notice`

§ `Asking a tenant to leave`

@export As the landlord, can I make my tenant leave (s 4(1))?
GIVEN `I gave notice in writing` IS A BOOLEAN @desc Did you give your tenant the notice in writing?
      `days I gave` IS A NUMBER @desc How many days' notice did you give your tenant?
GIVETH A BOOLEAN
DECIDE `As the landlord, can I make my tenant leave` IF
    `the landlord may require the tenant to leave` `the notice I gave`
    WHERE
        `the notice I gave` MEANS Notice WITH
            `in writing` IS `I gave notice in writing`
            `length in days` IS `days I gave`
```

The 28 days are in the law module only. When the law changes, one line changes, and both seats follow.

**The cases, `ta-cases-seat-landlord.l4`:** the same facts from both seats.

```l4
IMPORT `ta-seat`
IMPORT `ta-seat-landlord`

-- MIRROR. s 4(1): 28 days in writing is enough, asked from both seats.
#ASSERT (`As the landlord, can I make my tenant leave` TRUE 28) AND (`Can my landlord make me leave` TRUE 28)
-- MIRROR. 27 days is not.
#ASSERT (NOT (`As the landlord, can I make my tenant leave` TRUE 27)) AND (NOT (`Can my landlord make me leave` TRUE 27))
#ASSERT NOT (`Can my landlord make me leave` FALSE 28)
```

## When it does not fit this neatly

- **The question combines several provisions** ("How much will I be paid?"). Call each rule and combine the results only the way the law does. If the law says how they combine, that is a rule: put it in a law module.
- **The rule is a duty** (`PARTY … MUST …`). A duty cannot be exported yet. Give its condition, deadline or amount a name in the law module, use that name in the duty, and let the seat ask for it: "Must I …?", "By when must I …?".
- **The law's record has a field that this rule never reads.** Fill it with a fixed value, with a comment saying so.
- **The law is not in English.** Names, questions and every `@desc` are in the law's language, and the file starts with `@lang`, such as `@lang de`:

  ```l4
  @export Kann mein Vermieter verlangen, dass ich ausziehe (§ 4 Abs. 1)?
  GIVEN `ich wurde schriftlich benachrichtigt` IS A BOOLEAN @desc Hat dein Vermieter dir schriftlich gekündigt?
        `Tage, die ich bekam` IS A NUMBER @desc Wie viele Tage vorher hat dein Vermieter dir gekündigt?
  ```
- **The person cannot know a fact** (what the Commissioner decided). Ask it as a condition: "Is the Commissioner satisfied that …?".

A full-size example is `subjects/sg/employment-act-1968/encodings/naive-2026-10/`, with an employee's and an employer's seat file over ten law modules.
