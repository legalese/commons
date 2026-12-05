# Source license

The texts this encoding rests on are German statutory texts: sections 305, 305a, 305b, 305c, 306, 306a, 307, 308, 309 and 310 of the Bürgerliches Gesetzbuch (the Code), and one file of the site's metadata for the Code.
They are deposited and quoted in `../../registers/source-bundle/`, which this row shares with the other rows of the subject (the limitation row deposited `bgb-187` to `bgb-218` and `bgb-stand`; this row added the ten files below and changed none of the others):

- `bgb-305`, `bgb-305a`, `bgb-305b`, `bgb-305c`, `bgb-306`, `bgb-306a`, `bgb-307`, `bgb-308`, `bgb-309`, `bgb-310`: Bürgerliches Gesetzbuch (BGB), one file per section (official-site), each from `https://www.gesetze-im-internet.de/bgb/__<n>.html`, where `<n>` is the section number as the site spells it (`305a` for § 305a);
- `bgb-stand`: the site's metadata for the whole Code: Ausfertigungsdatum, Fundstelle, Neufassung and Stand (official-site), taken from `https://www.gesetze-im-internet.de/bgb/xml.zip` and deposited by the limitation row; this row read it and did not change it.

No commentary, no case law and no text from any other site was read or deposited.

## Terms

- **Basis**: § 5 of the Urheberrechtsgesetz (UrhG), "Amtliche Werke". Fetched again from https://www.gesetze-im-internet.de/urhg/__5.html on 2026-11-30; the text is the one the limitation row quotes.
  § 5(1): "Gesetze, Verordnungen, amtliche Erlasse und Bekanntmachungen sowie Entscheidungen und amtlich verfaßte Leitsätze zu Entscheidungen genießen keinen urheberrechtlichen Schutz."
  § 5(2) extends this to "andere amtliche Werke, die im amtlichen Interesse zur allgemeinen Kenntnisnahme veröffentlicht worden sind", with the restriction that the rules on the ban on alteration and on naming the source in § 62(1) to (3) and § 63(1) and (2) apply accordingly.
  The sections of the Code fall under § 5(1). The metadata file holds the date of the law, its gazette citations and the site's Stand line, which are facts about the law; it is deposited unaltered and the source is named.
- **The site's own terms**: https://www.gesetze-im-internet.de/impressum.html was fetched again on 2026-11-30. It names the publisher (the Federal Republic of Germany, represented by the Federal Ministry of Justice), the editors (Bundesamt für Justiz) and the technical provider (juris GmbH), says the service gives no legal advice, and disclaims any guarantee of completeness, correctness, currency and permanent availability. It states no licence or reuse conditions.
  So the texts from that site are the site's reading versions, and the Reichsgesetzblatt (the law of 1896) and the Bundesgesetzblatt (the amendments, and the Neubekanntmachung of 2002) are where the law was promulgated.
- **Terms checked**: 2026-11-30.
- **Attribution**: Bundesamt für Justiz and juris GmbH, gesetze-im-internet.de, for the consolidated texts and the metadata. Neither made or checked anything in this encoding.
- **The Stand**: the per-norm pages state no Stand line. The one the site states for the whole Code is in `bgb-stand.txt`: "Neugefasst durch Bek. v. 2.1.2002 I 42, 2909; 2003, 738;" and "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226". It is not a statement about any single section.
  The XML of the whole Code was fetched again on 2026-11-30 (for the ten sections of this row): the zip has sha256 `8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3` and the unpacked file `BJNR001950896.xml` has sha256 `2989f06f25f0a109e4ae7f9fe7a1583722bff852b00d2fd3277aa9c2a6f00c0b`, the same two hashes as the limitation row recorded on 2026-11-29, so the Stand line is the same.
- **robots.txt**: fetched on 2026-11-30; it allows all (`User-agent: *`, `Disallow:` empty). The requests were at least 20 seconds apart, with the User-Agent `legalese-commons-source-fetcher/1.0 (+https://github.com/legalese/commons)`.

## Language

German is the only authoritative language. English in the encoding is a gloss.

## Consequence for this encoding

Text may be deposited and quoted. This encoding quotes the German verbatim in `-- src:ID:N | …` lines, and `srcrefs.py` checks each quotation against the deposited file.
