# Depositing an encoding in Commons

What a contribution must look like is in the [encoding guide](../../../../ENCODING-GUIDE.md).
It is the one home for those rules, so this page does not repeat them; where the two disagree, follow the guide.

| for                                                                       | read, in the guide                                                                                                                                                         |
| ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| where a subject and an encoding go, and which files each holds            | [The folder tree](../../../../ENCODING-GUIDE.md#the-folder-tree)                                                                                                      |
| the fields of `subject.json` and `encoding.json`                          | [`subject.json`](../../../../ENCODING-GUIDE.md#the-fields-in-subjectjson), [`encoding.json`](../../../../ENCODING-GUIDE.md#the-fields-in-encodingjson)           |
| what `NOTES.md` says, and how to commit                                   | [Files, notes and commits](../../../../ENCODING-GUIDE.md#9-files-notes-and-commits)                                                                                   |
| whose seat the encoding is written from                                   | [Whose seat](../../../../ENCODING-GUIDE.md#2-whose-seat)                                                                                                              |
| the record of each linked source, in `registers/source-bundle/`, and its licence | [Sources](../../../../ENCODING-GUIDE.md#8-sources)                                                                                                             |
| contributing from outside Legalese                                        | [Fork and pull request](../../../../ENCODING-GUIDE.md#contributing-from-outside-legalese-fork-and-pull-request)                                                       |

Three things the guide does not say:

- A subject's folder may also hold a `README.md`: the law in a paragraph, for a human.
- A subdivision's folder is named by the suffix of its ISO 3166-2 code, as in `uk/sct` ([directory conventions, section 2.2](../../../../docs/directory-conventions.md#22-codes-precisely)).
- A regulation's folder may take an established nickname, such as `regcf` ([section 2.3](../../../../docs/directory-conventions.md#23-leaf-slugs-for-enacted-law)).

For a `NOTES.md` and an `encoding.json` laid out as the guide asks, read `subjects/jp/ai-promotion-act-2025/encodings/solo-2026-10/`.

## Recording the check

`NOTES.md` carries the output of [`check.sh`](../check.sh).
Put the same result in the `checks` field of `encoding.json`, and the release you checked with, such as `l4-ide-build-121`, in its `target` field.
A pull request runs `check.sh` again on each encoding it changes. Nothing re-runs your tests after the merge, so those numbers are a record of one run.

## Comparing the quotations with a linked source

CI has no copy of a linked source's text, so it says how many quote lines it did not compare.
Compare them yourself, with your copy of each converted text named `<sha256>.txt` in a folder outside the repository, and write down that you did:

```bash
.claude/skills/encoding-a-subject/check.sh --texts <folder> subjects/<jurisdiction>/<slug>/encodings/<name>
python3 -I docs/source-record/record_comparison.py subjects/<jurisdiction>/<slug>/encodings/<name> --texts <folder> --write
```

Do the second again after any change to a quote line.

## The commands

Before you push, check the source's licence, because the words you quote are public once they are in Commons or a fork of it.
The guide's [Sources](../../../../ENCODING-GUIDE.md#8-sources) section says which terms are fine and which need a decision first.
If you cannot find out what the terms are, ask Michael before you quote it ([The folder tree](../../../../ENCODING-GUIDE.md#the-folder-tree)).

These go in the same commit as the encoding:

- for a new subject, its row in `subjects/README.md` and its attribution in `NOTICE`;
- if the encoding closes an entry in a requirement ledger, that ledger ([guide, section 7](../../../../ENCODING-GUIDE.md#7-the-requirement-ledgers-and-running-scenarios)): remove the `# ` from the ledger line below.

Turn on the commit hook once in each clone, with `git config core.hooksPath .githooks`. It refuses scripts in `subjects/`.

`main` takes changes only through a pull request.
Change only `subjects/` and `NOTICE` in it, or it is closed automatically; for anything else, file an issue.

Members of the `legalese` GitHub organisation push a branch:

```bash
git -C <commons> switch main && git -C <commons> pull --ff-only
git -C <commons> switch -c <jurisdiction>-<slug>
git -C <commons> add subjects/<jurisdiction>/<slug> subjects/README.md NOTICE
# git -C <commons> add subjects/<jurisdiction>/requirements.jsonl
git -C <commons> commit -m "<jurisdiction>/<slug>: <what this encodes, in a line>"
git -C <commons> push -u origin HEAD
(cd <commons> && gh pr create --base main \
  --title "<jurisdiction>/<slug>: <what this encodes, in a line>" \
  --body "<the l4 build you checked with, and what you did not cover>")
```

Everyone else is welcome through a fork.
Keep `.claude` in the sparse checkout: this skill lives there.

```bash
gh repo fork legalese/commons --clone -- --filter=blob:none --sparse
cd commons
git sparse-checkout add .claude .githooks docs subjects/<jurisdiction>/<slug>
git config core.hooksPath .githooks
git switch -c <jurisdiction>-<slug>
# write your files, then:
git add subjects/<jurisdiction>/<slug> subjects/README.md NOTICE
# git add subjects/<jurisdiction>/requirements.jsonl
git commit -m "<jurisdiction>/<slug>: <what this encodes, in a line>"
git push -u origin HEAD
gh pr create --repo legalese/commons --base main \
  --title "<jurisdiction>/<slug>: <what this encodes, in a line>" \
  --body "<the l4 build you checked with, and what you did not cover>"
```
