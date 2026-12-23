# Source licence: Decree 67/2023/NĐ-CP, Decree 220/2026/NĐ-CP, and the earlier Decree 03/2021/NĐ-CP and Circular 04/2021/TT-BTC

**Terms: not established by us.**

The sources are a decree of the Government of Vietnam and its amending decree, normative legal documents published in the Government gazette (Công báo); and, since 2026-10-13, the decree it replaced, Decree 03/2021, also from the gazette, with the Ministry of Finance's Circular 04/2021, from the Government's document portal.
Legal normative documents are generally outside copyright in Vietnam, but this file does not rely on that and has not verified the provision, so no grant is written here.

What this repository does about it: the PDFs are **not held** here; their addresses and sha256 are below (ruling of 2026-10-01). The encodings quote the provisions they encode one `-- src:N |` line at a time.

The encodings are Apache-2.0.

## Hosting

- `nd67-congbao-1017-1018`: congbaocdn.chinhphu.vn, the Government gazette (Công báo) issue 1017+1018, 20 September 2023: the decree's body and Phụ lục I-III. The server wants a Referer. <https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2023/9/40096/46430-1-20231017-101867-2023-nd-cp.pdf>, sha256 `19a1de3a974866c90498f3478597798a08892ed6f73d4c461c3f1ef5f41253c8`.
- `nd67-congbao-1019-1020`: congbaocdn.chinhphu.vn, the Government gazette (Công báo) issue 1019+1020: the decree's remaining annexes (Phụ lục III continued to X, including Phụ lục VI). The server wants a Referer. <https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2023/9/40096/46433-1-20231019-102067-2023-nd-cp.pdf>, sha256 `456cbc7d4cbf8a0eeb3db989ac2edadd0ac9bb3a1fcd024ef4359dcd73b79d59`.
- `nd220-2026-congbao-367`: congbaocdn.chinhphu.vn, the Government gazette (Công báo) no. 367, 3 July 2026: Decree 220/2026/NĐ-CP, which amends Decree 67/2023. The server wants a Referer. <https://congbaocdn.chinhphu.vn/180507251028987904/2026/7/3/469840-1782964220_v1_1783040868_signed.pdf>, sha256 `ab0e75cdd5de3b3bc0e0ebc6d3fb03b87b9a4eebfe2658b57b0b16b3c11f3a52`.
- `nd03-congbao-125-126`: congbaocdn.chinhphu.vn, the Government gazette (Công báo) issue 125+126, 28 January 2021: Decree 03/2021/NĐ-CP, which Decree 67/2023 replaced and whose rules its Article 76(1) continues for earlier contracts. The server wants a Referer. <https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2021/1/33026/34365-1-2021125-12603-2021-nd-cp.pdf>, sha256 `a5523188760d9a3d0d5b5d583d4648736bfc6c45c02c79e03df35220a5d047a7`.
- `tt04-2021-btc`: datafiles.chinhphu.vn, the Government's document portal: Circular 04/2021/TT-BTC, the limits and premiums under Decree 03/2021. A scan with no text layer, read by OCR. <https://datafiles.chinhphu.vn/cpp/files/vbpq/2021/03/04-btc.pdf>, sha256 `e3d32a114944614e624ec36f06c2c787b5f55fd0b3468d24af51aba1b6dccf17`.

To check a quotation, download the PDF, compare its sha256, and run `pdftotext -layout` (poppler) on it: `src:N` is line N of what that prints. Another version of poppler can move the lines.
The Circular was read at 200 dpi with tesseract 5 (`-l vie --psm 4`) and the `tessdata_best` model for Vietnamese (<https://github.com/tesseract-ocr/tessdata_best/raw/main/vie.traineddata>, sha256 `b6b49293d95d0b6dbd8780174627e82c75be957b6f4ed9862155540d6b00bb45`).
