# Split every list inside a phrase — one leaf for each alternative

Encode at this resolution: every list the source writes is split into one leaf per alternative, including a list of adjectives, nouns, mental states or harms inside a single phrase.
Split the lists in inert style, put the facts in a record, and let a leaf read as a path (`accused's intent's alarm`).
How to write inert strings (`...`, `..`) and the other syntax used here is in the L4 documentation that the `writing-l4-rules` skill points to.

The source, a by-law invented for this page:

> A person must not, with intent to cause another person alarm or distress, —
> (a) use threatening, abusive or insulting words or behaviour; or
> (b) send any threatening, abusive or insulting message,
> and as a result cause any person alarm or distress.

The coarse form, which checks, passes its tests and hides every list:

```l4
GIVEN `intended to cause alarm or distress`                       IS A BOOLEAN
      `used threatening, abusive or insulting words or behaviour` IS A BOOLEAN
      `sent a threatening, abusive or insulting message`          IS A BOOLEAN
      `caused alarm or distress`                                  IS A BOOLEAN
GIVETH A BOOLEAN
DECIDE `offence, coarse` IF
        `intended to cause alarm or distress`
    AND (    `used threatening, abusive or insulting words or behaviour`
         OR  `sent a threatening, abusive or insulting message` )
    AND `caused alarm or distress`
```

The split form:

```l4
DECLARE Harm HAS
    alarm    IS A BOOLEAN
    distress IS A BOOLEAN

-- One type, because the by-law uses the same three qualities twice.
DECLARE Quality HAS
    threatening IS A BOOLEAN
    abusive     IS A BOOLEAN
    insulting   IS A BOOLEAN

DECLARE Accused HAS
    intent           IS A Harm
    conduct          IS A Quality
    words            IS A BOOLEAN
    behaviour        IS A BOOLEAN
    message          IS A Quality
    `sent a message` IS A BOOLEAN
    effect           IS A Harm

GIVEN accused IS AN Accused
GIVETH A BOOLEAN
DECIDE `offence under by-law 3` IF
            "A person must not, with intent to cause another person"
    ...     (    `accused's intent`'s alarm
             OR  `accused's intent`'s distress )
    ...     (       (       "(a) use"
                        ... (    `accused's conduct`'s threatening
                             ..  `accused's conduct`'s abusive
                             OR  `accused's conduct`'s insulting )
                        ... (    accused's words
                             OR  accused's behaviour ) )
             OR     (       "(b) send any"
                        ... (    `accused's message`'s threatening
                             ..  `accused's message`'s abusive
                             OR  `accused's message`'s insulting )
                        ... accused's `sent a message` ) )
    ...     "and as a result cause any person"
    AND     (    `accused's effect`'s alarm
             OR  `accused's effect`'s distress )
    WHERE
        -- Each of these only names a part of the record, so that a box in the diagram reads as the whole path.
        `accused's intent`  MEANS accused's intent
        `accused's conduct` MEANS accused's conduct
        `accused's message` MEANS accused's message
        `accused's effect`  MEANS accused's effect
```

## How to build it

1. **One leaf for each alternative the source lists**, unless the source defines the span. "alarm or distress" is two leaves, "threatening, abusive or insulting" is three, "words or behaviour" is two.
2. **A list of qualities in front of a list of things is two groups joined by `...`.** Three qualities and two things make five leaves, not six combinations and not one sentence. The source puts no "and" between the qualities and the things, so that `...` is not a last connective to be spelled.
3. **The source's punctuation picks the token.** Its commas become `..` (`...` in a list joined by "and"), and its final "or" or "and" is spelled `OR` or `AND`. Not every "and" is a conjunction: one that joins groups into a bigger group ("residents of New York and New Jersey") is a union, and a list introduced by "includes" stays open.
   **Put brackets round every list.** `AND` binds tighter than `OR`, so `p .. q OR r ... w OR x` means `p OR q OR (r AND w) OR x`, with no message.
4. **The words between the lists are inert strings**, copied from the source and joined with `...`. None of them repeats a leaf's words.
5. **When splitting makes the `GIVEN` list long, put the facts in a record** named for what they are about (`Accused`). A list the source uses twice gets one type (`Harm`, `Quality`).
6. **Let the genitive read as the source reads.** `'s` chains from the left, so `accused's intent's alarm` is the `alarm` of the accused's `intent`.
7. **Name the inner records in a `WHERE`**, as above, so that a box in a diagram reads as the whole path, without brackets.

## What splitting changes

None of these produces an error, so look for each one.

- **Separate lists accept every combination.** The split form says an accused who intends alarm and causes only distress commits the offence. The coarse form allowed the same without showing it. If the by-law can be read the other way, write that reading beside the one you take and register the fork:

  ```l4
  GIVEN accused IS AN Accused
  GIVETH A BOOLEAN
  `caused a harm that was intended` MEANS
          ( accused's intent's alarm    AND accused's effect's alarm )
      OR  ( accused's intent's distress AND accused's effect's distress )

  -- Intends alarm, uses abusive words, causes only distress: the two readings part here.
  `facts 1` MEANS
      Accused WITH
          intent           IS Harm WITH alarm IS TRUE, distress IS FALSE
          conduct          IS Quality WITH threatening IS FALSE, abusive IS TRUE, insulting IS FALSE
          words            IS TRUE
          behaviour        IS FALSE
          message          IS Quality WITH threatening IS FALSE, abusive IS FALSE, insulting IS FALSE
          `sent a message` IS FALSE
          effect           IS Harm WITH alarm IS FALSE, distress IS TRUE

  #ASSERT `offence under by-law 3` `facts 1`
  #ASSERT NOT `caused a harm that was intended` `facts 1`
  ```

- **Lists joined by `AND` can be satisfied from different events.** One abusive remark and another person's distress on another day would answer `TRUE`. Say in the `@desc` and the notes that the facts are read for one act and one victim, or model the act and the victim.
- **Which noun a quality reaches is a reading.** In "old men or women", does "old" reach the women? If both readings are open, write one and register the other.
- **A noun left only inside a list of qualities is assumed to exist.** `` `sent a message` `` is its own leaf for that reason. If you leave such a noun out, say on the field that a `TRUE` quality implies it, and register that.
- **Descriptions drift.** Reread every `@desc`, caption and finding after splitting: a sentence written for the coarse form often states the narrower reading ("caused that harm").

Two things `l4` does reject:

- **A negated list needs brackets.** Write `NOT (a OR b)`, and put every `NOT` in brackets.
- **A record literal in brackets on the line after the rule does not parse** (`unexpected (`). Give each case a name, as `facts 1` does, and assert on the name.

## Tests

Keep the coarse form's assertions, with the same quotations and expected answers, restated over the record.
For a list joined by "or", add for each member a case in which it is the only true member and the answer is `TRUE`, and one case in which no member is true and the answer is `FALSE`.
For a list joined by "and", all members true gives `TRUE`, and each member false on its own gives `FALSE`.
Under a `NOT` the expected answers swap.
Make each leaf that belongs to no list false on its own, expecting `FALSE`.
In every one of these cases, close the other routes to the same answer: while a list in paragraph (a) is under test, nothing in paragraph (b) may answer `TRUE`.
Where two lists share a type, keep the other list true only through a member of a different name, and the member of the same name false; otherwise a leaf that reads the wrong list passes.
If the coarse form still exists, also compare the two over every assignment of the facts, with the coarse inputs computed from the record, and check that a deliberately wrong comparison fails.

## Finding what is left to split

List the names that still hold a list, and give each a reason:

```
grep -o -h -E '`[^`]*`' module.l4 | sort -u | grep -i -E ' (or|and|nor) |and/or|, '
```

It reads names only, and it cannot see a list written with other words.
A span the source defines stays whole, and so does a doublet that names one thing ("null and void").
If you can describe a case in which one word applies and the other does not, split.
