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

A `registers/source-bundle/<ID>.meta.json` written by the harvester records `text_sha256`, the sha256 of the text file as `pdftotext` wrote it (`tools/fetch-sso-corpus.py` at `9630815a7` hashes `txt_p.read_bytes()` straight after the extraction).
At `3feb7403b` (checked 2026-12-26), 679 Singapore records hold one and have their text file beside them.
In 175 of them the hash is that of the committed file.
In 502 it matches only when every line ending of the committed file is written CRLF: the committed files have LF line endings, and the recorded hash is of the same text with CRLF.
Nearly all of the 502 (500) were committed by one author in two commits, `6234f5412` and `61808e435`.
`pdftotext` writes the end of line its `-eol` option names, and its default depends on the platform the harvester ran on; that platform is not recorded, so this is the likely cause and not a measured one.
The text itself is unchanged by it.
The hashes are machine-written and are left as they are.

To check one, hash the committed file, and if that differs hash it with every LF written CRLF (`perl -pe 's/\n/\r\n/' <file> | shasum -a 256`).
A match on the second means only the line endings differ.
A hash that matches neither is worth a look at the file's history.
Three records are of this kind: `CPFA1953-S61-2018` and `PTA1960-S691-2013` (Singapore subsidiary legislation extracted by hand with `pypdf`, text and record added in one commit) and `irs-rev-proc-2025-32` under `subjects/us/internal-revenue-code-of-1986/`.
Counting the committed text with CRLF line endings, each record's character count (`char_count`, or `text_chars` for the IRS one) is 4, 4 and 12 characters less than the committed text holds.
So each record was made from a text that differed from the committed one by a few characters as well as in its line endings; why is not recorded, and the PDFs are not in the repository to extract again.
