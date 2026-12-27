# Personal Data Protection Act 2012 (Singapore): what is here

**Unread:** no one other than its author is recorded as having read the encoding here, `encodings/legalese`, against the Act.
Its own `NOTES.md` says "there is no human review" and "No claim of fidelity to the Act is made."

What is in this folder, at 2026-12-27:

- `encodings/legalese`: one module, `pdpa-dbno.l4` (17 assertions), a hybrid constitutive and regulative encoding of Part VIA of the Act, the notification of data breaches.
  Its `NOTES.md` calls it a rescue deposit of a file found untracked in an old clone, a transcription of an earlier spreadsheet encoding, and records the seat (the organisation that suffered the breach), which was worked out from the rules and not by the author.
- `subject.json`: the citation and the link to the Act on Singapore Statutes Online.
- No source text of the Act is deposited (there is no `registers/`), so a reader has no copy here to check the encoding against.

Why this note is here and not in the encoding's `NOTES.md`: a check of the encoding folder with the skill's `check.sh` on build 123 on 2026-12-27 reported four things to fix, so a change to its `NOTES.md` would fail the check until they are fixed.
They are that `encoding.json` has no `edition_encoded`, that the source in `subject.json` has no `retrieved_date`, that there is no source text in `registers/source-bundle/`, and that `target` is `l4-ide-build-121`.
A change to this file alone does not start the check.
