# Source license

The deposited texts this row adds to the subject are four sections of the Bürgerliches Gesetzbuch (BGB), German statutory text.
They sit in the subject's shared bundle, `../../registers/source-bundle/`:

- `bgb-247`: § 247 Basiszinssatz (the base rate);
- `bgb-286`: § 286 Verzug des Schuldners (default of the debtor);
- `bgb-287`: § 287 Verantwortlichkeit während des Verzugs (responsibility during default);
- `bgb-288`: § 288 Verzugszinsen und sonstiger Verzugsschaden (default interest and other loss caused by default);

each (official-site) from `https://www.gesetze-im-internet.de/bgb/__<n>.html`, where `<n>` is the section number, fetched on 2026-11-30.
The row also reads `bgb-stand.txt`, the site's metadata for the whole Code (Ausfertigungsdatum, Fundstelle, Neufassung and Stand), which the limitation row deposited on 2026-11-29 from `https://www.gesetze-im-internet.de/bgb/xml.zip`; this row did not change it.
On 2026-11-30 the same zip was fetched again and has the same two digests as on 2026-11-29 (the zip: `8d7bf2577c58cd0e4fd6a574c7f99c789e440e5c0740ff430f8f55f4d0c2acb3`; the unpacked `BJNR001950896.xml`: `2989f06f25f0a109e4ae7f9fe7a1583722bff852b00d2fd3277aa9c2a6f00c0b`), so the Stand line in `bgb-stand.txt` is the Stand of the sections this row deposited.

No commentary, no case law and no text from any other site was read or deposited.
Besides the four section pages and the zip, the pages fetched on 2026-11-30 were `robots.txt`, the imprint and § 5 UrhG.

## Terms

- **Basis**: § 5 of the Urheberrechtsgesetz (UrhG), "Amtliche Werke". Fetched again from https://www.gesetze-im-internet.de/urhg/__5.html on 2026-11-30.
  § 5(1): "Gesetze, Verordnungen, amtliche Erlasse und Bekanntmachungen sowie Entscheidungen und amtlich verfaßte Leitsätze zu Entscheidungen genießen keinen urheberrechtlichen Schutz."
  § 5(2) extends this to "andere amtliche Werke, die im amtlichen Interesse zur allgemeinen Kenntnisnahme veröffentlicht worden sind", with the restriction that the rules on the ban on alteration and on naming the source in § 62(1) to (3) and § 63(1) and (2) apply accordingly.
  The sections of the Code fall under § 5(1).
- **The site's own terms**: https://www.gesetze-im-internet.de/impressum.html was fetched again on 2026-11-30.
  It names the publisher (the Federal Republic of Germany, represented by the Federal Minister of Justice and Consumer Protection), the editors (Bundesamt für Justiz) and the technical provider (juris GmbH), says the service gives no legal advice, and disclaims any guarantee of completeness, correctness, currency and permanent availability.
  It states no licence or reuse conditions.
  So the texts from that site are the site's reading versions, and the Reichsgesetzblatt (the law of 1896) and the Bundesgesetzblatt (the amendments, and the Neubekanntmachung of 2002) are where the law was promulgated.
- **Terms checked**: 2026-11-30.
- **Robots**: `robots.txt` allows every path (`User-agent: *`, `Disallow:` empty), read on 2026-11-30; every request was at least 20 seconds after the one before.
- **Attribution**: Bundesamt für Justiz and juris GmbH, gesetze-im-internet.de, for the consolidated texts. Neither made or checked anything in this subject.
- **The Stand**: the per-norm pages state no Stand line. The one the site states for the whole Code is in `bgb-stand.txt`: "Neugefasst durch Bek. v. 2.1.2002 I 42, 2909; 2003, 738;" and "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226". It is not a statement about any single section.

## Language

German is the only authoritative language. English in the encoding is a gloss.

## Consequence for this row

Text may be deposited and quoted.
The encoding quotes the German verbatim in `-- src:ID:N | …` lines, and `srcrefs.py` checks each quotation against the deposited file.
