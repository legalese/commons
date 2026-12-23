# Source licence: Law 36/2024/QH15 on Road Traffic Order and Safety

**Terms: not established by us.**

The source is a Law of the National Assembly of Vietnam, a normative legal document published in the Government gazette (Công báo).
Legal normative documents are generally outside copyright in Vietnam, but this file does not rely on that and has not verified the provision, so no grant is written here.

What this repository does about it: the gazette PDFs are **not held** here; their addresses and sha256 are below (ruling of 2026-10-01). The encodings quote the provisions they encode one `-- src:N |` line at a time.

The encodings are Apache-2.0.

## Hosting

- `law36-2024-qh15`: congbaocdn.chinhphu.vn, the Government gazette (Công báo) issue 979+980 of 24 August 2024: Law 36/2024/QH15 on Road Traffic Order and Safety from Điều 24 to the end (Điều 89), 61 pages with a text layer. Điều 1 to 23 are in issue 977+978 (the second document). The server wants a Referer. <https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2024/6/42555/51422-1-2024979-98036-2024-qh15.pdf>, sha256 `55ba152f3abe925d9a75418c3e61bc0122824db41a0d2352053dbff2c6264f8c`.
- `law36-2024-qh15-977-978`: congbaocdn.chinhphu.vn, the Government gazette (Công báo) issue 977+978 of 24 August 2024: the first part of Law 36/2024/QH15, Điều 1 to 23 (including Điều 2 on definitions and Điều 9 on prohibited acts). The other file, issue 979+980, continues from Điều 24. The server wants a Referer. <https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2024/6/42555/51486-1-2024977-97836-2024-qh15.pdf>, sha256 `e83b092fd1e93a63d3082424bd63e7ad99afcf39ba3729f6d82ce19fe8b33690`.

To check a quotation, download the PDF, compare its sha256, and run `pdftotext -layout` (poppler) on it: `src:N` is line N of what that prints. Another version of poppler can move the lines.
