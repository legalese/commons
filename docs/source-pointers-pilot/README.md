# Source pointers: a pilot on one German subject

**Status (2026-12-03): PROPOSED, NOT LANDED.** A draft on the branch `commons-encode/source-pointers`, for review.
Nothing in `subjects/` is edited: the pilot only reads `subjects/de/bgb-1896/`.
The convention is section 4.8 of `docs/directory-conventions.md`; the schema is `docs/source-pointer.schema.json`; the tool is `docs/source-pointers.py`.

## What it does

`de-bgb-1896/pointers/` holds 32 pointer files, one for each BGB section the subject deposits (sections 187 to 218).
Each pins the section's file in the public repository `lexifina/germany-law` to commit `5577a22be350e9f304003db9ef2c3f6aa9eaa328`, with its git blob id and the sha256 of the text it yields.
`de-bgb-1896/run-pilot.sh` runs the whole chain: check the pointers offline; fetch (a depth-1 treeless fetch into a cache outside the repository); materialise the 32 texts; compare them with the vendored deposit; run the existing `srcrefs.py check --strict` over the encoding's modules against the pointed text and against the vendored text; and run a positive control.

## Result (run 2026-12-03)

| step | result |
| --- | --- |
| pointers checked offline | 32 checked, 0 findings |
| pinned blob ids against git | 32 of 32 equal |
| materialised texts against their `text_sha256` | 32 of 32 equal |
| materialised against the vendored deposit | 29 identical; 3 footnote-only (`bgb-187`, `bgb-188`, `bgb-204`); 0 other |
| `srcrefs.py check --strict`, vendored deposit (control) | 162 quotation lines, 58 runs, 93 locators, 0 problems |
| `srcrefs.py check --strict`, pointed text | 162 quotation lines, 58 runs, 93 locators, 0 problems |
| one word changed on a quoted line of the pointed text | caught (`vj-law-fristen.l4:130 ... quotation is not a slice of those lines`) |

The tool's own tests: `python3 -I docs/test-source-pointers.py`, 21 tests, which include refusing a pointer with no commit, with a short or upper-case commit, with a branch name, and with a `ref` alone; and four deliberate breaks of the tool (a loosened commit pattern, a skipped blob check, a skipped hash check, a skipped cache-location check) each turn a test red.

## Limits (read these before the result)

1. **Three of the 32 sections differ from the deposit, because the mirror omits footnotes the deposit keeps.**
   Sections 187, 188 and 204 carry a `Fußnote` block in the vendored text (a cross-reference to other law); the mirror's README says footnotes are left out.
   The operative lines are identical, so every quotation of the encoding still resolves and line numbers are unchanged, because the footnote block comes last.
   A pointer therefore pins what the mirror holds, not what the deposit holds, and a quotation of a footnote would fail at once; a reader who never quotes one would not see that it is missing.
2. **The view is a transformation I wrote** (`lexifina-md/1`, in `source-pointers.py`): the mirror's file is a Markdown heading, blank lines and list markers on their own line, and the deposit is one line per paragraph under a title line.
   It reproduces 29 of 32 byte for byte and the other 3 up to the footnote block.
   It is fitted to this one subject and has not been tried on any other part of the mirror.
3. **One subject, one mirror, one commit.** The pilot says nothing about the other mirrors; `measure-pointable.py` counts what could in principle be pointed at, and states which parts are measured.
4. **The mirror is an aid, not the official instrument.** It derives from Gesetze im Internet, which is itself the reading version; the Bundesgesetzblatt is the authoritative text. The pointers say `authoritative: false`.
5. **Cost.** The first attempt pulled 6.8 GB because a probe (`git cat-file -e` on a commit the cache did not yet hold) made git fetch the whole history lazily; the tool now records fetched commits in a file instead. A run from an empty cache then took 66 seconds and about 177 MB of tree objects for this one repository at one commit (0.9 seconds with the cache filled; the machine and its connection are one laptop's).
6. **The licence basis is copied from the mirror's own notes** (no copyright in statutes, UrhG section 5(1); CC0 for the repository's own work) and was not checked further.

## How to run it

```
COMMONS_SOURCE_CACHE=/a/volume/with/2GB/free/cache WORK=/a/volume/work sh docs/source-pointers-pilot/de-bgb-1896/run-pilot.sh
```
Needs network and git; writes only into those two folders.
`make-pointers.py <commit>` regenerates the pointers from the vendored deposit's titles and landing URLs (read-only) and the fetched commit.
Delete the cache when done.
