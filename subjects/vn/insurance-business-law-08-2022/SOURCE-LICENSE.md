# Source licence: Law 08/2022/QH15 on Insurance Business and Law 139/2025/QH15

**Terms: not established by us.**

The sources are two Laws of the National Assembly of Vietnam, normative legal documents published in the Government gazette (Công báo).
Legal normative documents are generally outside copyright in Vietnam, but this file does not rely on that and has not verified the provision, so no grant is written here.

What this repository does about it: the gazette PDFs are **not held** here; their addresses and sha256 are below (ruling of 2026-10-01). The encodings quote the provisions they encode one `-- src:N |` line at a time.

The encodings are Apache-2.0.

## Hosting

- `law08-2022-qh15`: congbaocdn.chinhphu.vn, the Government gazette (Công báo) issue 575+576 of 17 July 2022: Law 08/2022/QH15 on Insurance Business from the title to Điều 130. The server wants a Referer. <https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2022/6/37510/41181-1-2022575-57608-2022-qh15.pdf>, sha256 `1790a7788738008ffd2574f1248aedcfd485e5966647b9f29be07335b17194c4`.
- `law08-2022-qh15-577-578`: congbaocdn.chinhphu.vn, the Government gazette (Công báo) issue 577+578 of 17 July 2022: Điều 131 to Điều 157 and the signature. The server wants a Referer. <https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2022/6/37510/41184-1-2022577-57808-2022-qh15.pdf>, sha256 `f2310ab382393a9b4845a9bf09880d80b1e845e5261c07743181fc8c6a4ed58c`.
- `law139-2025-qh15`: congbaocdn.chinhphu.vn, the Government gazette (Công báo) issue 39 of 22 January 2026: Law 139/2025/QH15 amending the Law on Insurance Business. The server wants a Referer. <https://congbaocdn.chinhphu.vn/180507251028987904/2026/1/24/139signed-1769242926123406231234.pdf>, sha256 `81c81bf4f77ed68f0fbaa4967c6573aa6ff81831960a742de14e8933287ad665`.

To check a quotation, download the PDF, compare its sha256, and run `pdftotext -layout` (poppler) on it: `src:N` is line N of what that prints. Another version of poppler can move the lines.
