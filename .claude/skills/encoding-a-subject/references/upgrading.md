# Bringing an older encoding up to date

Many encodings are older than the split into [law modules and seat files](../../../../ENCODING-GUIDE.md#3-law-modules-and-seat-files).
Bring them up to it one at a time, in their own folder, one encoding for each pull request.
A worked example is [pull request #184](https://github.com/legalese/commons/pull/184), on the Fair Work Act.

## What to do depends on what it has

| the encoding has                            | do                                                                                       |
| ------------------------------------------- | ---------------------------------------------------------------------------------------- |
| questions with `@export` in the law modules | put the law back into its own words, and move the questions to a seat file for each seat |
| law modules without any `@export`           | check the wording, then add the seat files                                               |
| seat files already                          | check that they hold no law, and that the law modules have no `@export`                  |
| English names for a law in another language | rename everything to the law's language, then add the seat files                         |

## The steps

1. **Run its cases** and write down the numbers `check.sh` prints. They are what you compare with at the end.
2. **Name the seats.** The individual the law is applied to comes first, also where the encoding left them out.
3. **Reword the law modules** beside the deposited text, provision by provision (step 5 of the skill). Take out every `@export`.
   Only the words and the shape change, not what the rules decide. If the text says something else than the encoding did, that is a finding: fix it, and say so in `NOTES.md`.
4. **Write a seat file for each seat** (step 6).
   A question that exists keeps its name, its inputs, their order and its possible answers, because deployments and the website use them.
5. **Keep the old cases.** They import the seat files now, and they must pass with not one expected value changed. That is the proof that nothing got lost.
   Then add cases for the new seats, from the text, and mirror cases between seats.
6. **Update `encoding.json`** (`modules`, `cases`, `seats`, `checks`, and a higher `version`) and `NOTES.md` (the seats, and what you changed).
7. **Run `check.sh`** and compare with step 1.
