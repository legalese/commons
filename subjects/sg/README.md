# singapore/

Singapore Acts, one subject-id per body of law, following the subject-sidecar shape described
in [`subjects/README.md`](../README.md).

- `penal-code-1871` is encoded (v0.9.0, draft).
- Twenty subjects were laid out on 2026-09-22 for the Acts that govern twelve everyday topics
  -- payroll, leave, termination, pensions, government benefits, personal tax, insurance
  claims, utility billing, passenger compensation, consumer matters, customs and duties, and
  work permits. The mapping and the check of each Act against Singapore Statutes Online were made with the
  topic tools, which are kept outside Commons. They hold metadata only.

Source text is fetched by a harvester kept outside Commons (`fetch-sso-corpus.py`; its manifest is
[`docs/provenance/sso-acts-manifest.json`](../../docs/provenance/sso-acts-manifest.json)), which uses the same directory names and
`subject.json` shape, and which runs only in the 03:00 to 07:00 SGT window that SSO's Terms of
Use (cl.13(d)(i)) set for automated extraction.

## Checking a recorded text hash

The harvester (`tools/fetch-sso-corpus.py`, as committed at `9630815a7`; nothing records that this is the version that ran) writes into each `registers/source-bundle/<ID>.meta.json` a `text_sha256`, the sha256 of the bytes of the file `pdftotext` wrote.
503 records under `subjects/sg` carry the `retrieval_cost` key that the tool writes, and 502 of them hold a `text_sha256`.
Nearly all of the 502 (500, counting each file at its present path) were first added in two commits, `6234f5412` and `61808e435`, and they carry six different `retrieved_date` values, so they come from more than one run.
`PC1871`'s own record says its text was a manual SSO print, and 17 of the 503 carry `metadata_backfilled`; every one of these that holds a hash is in the group below as well.
All 502 match only the committed text with every line ending written CRLF; the committed files have LF line endings.
If the committed tool is what hashed them, the file `pdftotext` wrote had CRLF line endings, as it does with `-eol dos` (the tool passes no `-eol`); the platform or option that did so is not recorded.
The text itself is unchanged by it.
The other 177 Singapore records that hold a `text_sha256` have no `retrieval_cost` and were written by hand or by other tools: 175 match the committed file and 2 match neither.
(Counted 2026-12-26 at `3feb7403b`, over the records with their text file beside them.)
The hashes are machine-written and are left as they are.

To check one, hash the committed file, and if that differs hash it with every LF written CRLF (`perl -pe 's/\n/\r\n/' <file> | shasum -a 256`).
A match on the second means only the line endings differ.
A hash that matches neither is worth a look at the file's history.
Three records are of this kind: `CPFA1953-S61-2018` and `PTA1960-S691-2013` (Singapore subsidiary legislation extracted by hand with `pypdf`, text and record added in one commit) and `irs-rev-proc-2025-32` under `subjects/us/internal-revenue-code-of-1986/`.
Their recorded character counts (`char_count`, and `text_chars` for the IRS one) are 157, 199 and 1,169 more than the committed text holds, or 4, 4 and 12 fewer than it holds with CRLF line endings.
Why is not recorded, and the PDFs are not in the repository to extract again.
