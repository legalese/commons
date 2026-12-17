# Source license

The deposited texts this row reads are German statutory texts: sections 1924 to 1936 of the Bürgerliches Gesetzbuch (BGB).
They are deposited and quoted in `../../registers/source-bundle/`, beside the sections 187 to 218 that the limitation row of the same subject deposits:

- `bgb-1924` to `bgb-1936`: Bürgerliches Gesetzbuch (BGB), one file per section, §§ 1924 to 1936 (official-site), each from `https://www.gesetze-im-internet.de/bgb/__<n>.html`, where `<n>` is the section number, fetched on 2026-11-30;
- `bgb-stand`: the site's metadata for the whole Code (Ausfertigungsdatum, Fundstelle, Neufassung and Stand), deposited by the limitation row on 2026-11-29 from `https://www.gesetze-im-internet.de/bgb/xml.zip`; the zip fetched again on 2026-11-30 has the same sha256 (`8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3`), so the file applies unchanged and is not touched.

Also fetched and not deposited: `robots.txt`, and the site's page of the whole Code (`https://www.gesetze-im-internet.de/bgb/BJNR001950896.html`, sha256 `b8451ffcc47c3191b558e04050f5b5f2fd38610f2b427c8d1080c7c634027b53`), read to look for lettered or repealed entries between § 1922 and § 1937.
No commentary, no case law and no text from any other site was read or deposited.

## Terms

The terms are the ones the limitation row of this subject recorded; they were not read again for this row.

- **Basis**: § 5 of the Urheberrechtsgesetz (UrhG), "Amtliche Werke", as fetched from https://www.gesetze-im-internet.de/urhg/__5.html on 2026-11-29 (see the subject's `SOURCE-LICENSE.md`).
  § 5(1): "Gesetze, Verordnungen, amtliche Erlasse und Bekanntmachungen sowie Entscheidungen und amtlich verfaßte Leitsätze zu Entscheidungen genießen keinen urheberrechtlichen Schutz."
  The sections of the Code fall under § 5(1).
- **The site's own terms**: https://www.gesetze-im-internet.de/impressum.html, read on 2026-11-29 for the limitation row, names the publisher (the Federal Republic of Germany, represented by the Federal Ministry of Justice), the editors (Bundesamt für Justiz) and the technical provider (juris GmbH), says the service gives no legal advice, and disclaims any guarantee of completeness, correctness, currency and permanent availability.
  It states no licence or reuse conditions.
  So the texts from that site are the site's reading versions, and the Reichsgesetzblatt (the law of 1896) and the Bundesgesetzblatt (the amendments, and the Neubekanntmachung of 2002) are where the law was promulgated.
- **Terms checked**: 2026-11-29 (by the limitation row); not checked again on 2026-11-30.
- **Attribution**: Bundesamt für Justiz and juris GmbH, gesetze-im-internet.de, for the consolidated texts and the metadata. Neither made or checked anything in this row.
- **The Stand**: the per-norm pages state no Stand line. The one the site states for the whole Code is in `bgb-stand.txt`: "Neugefasst durch Bek. v. 2.1.2002 I 42, 2909; 2003, 738;" and "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226". It is not a statement about any single section.

## Language

German is the only authoritative language. English in the encoding is a gloss.

## Consequence for this row

Text may be deposited and quoted. The encoding quotes the German verbatim in `-- src:ID:N | …` lines, and `srcrefs.py` checks each quotation against the deposited file.
