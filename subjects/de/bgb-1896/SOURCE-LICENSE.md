# Source license

The deposited texts for this subject are German statutory texts (sections of the Bürgerliches Gesetzbuch listed below) and one file of the site's metadata for the Code.
They are deposited and quoted in `registers/source-bundle/`:

- `bgb-187` to `bgb-218`: §§ 187 to 218, read 2026-11-29;
- `bgb-130`, `bgb-145` to `bgb-157` and `bgb-186`: §§ 130, 145 to 157 and 186, read 2026-11-30;
- `bgb-247` and `bgb-286` to `bgb-288`: § 247 and §§ 286 to 288, read 2026-11-30;
- `bgb-305`, `bgb-305a` to `bgb-305c`, `bgb-306`, `bgb-306a` and `bgb-307` to `bgb-310`: §§ 305 to 310, read 2026-11-30;
- `bgb-355`, `bgb-356`, `bgb-356a` to `bgb-356e`, `bgb-357`, `bgb-357a` to `bgb-357e` and `bgb-358` to `bgb-361`: §§ 355 to 361, read 2026-11-30;
- `bgb-1924` to `bgb-1936`: §§ 1924 to 1936, read 2026-11-30;
  each is one file per section of the Bürgerliches Gesetzbuch (official-site) from `https://www.gesetze-im-internet.de/bgb/__<n>.html`, where `<n>` is the section number, and each file's `.meta.json` records its own fetch;
- `bgb-stand`: the site's metadata for the whole Code: Ausfertigungsdatum, Fundstelle, Neufassung and Stand (official-site), taken from `https://www.gesetze-im-internet.de/bgb/xml.zip`.

No commentary and no case law was read or deposited. One row (withdrawal) quotes a short phrase of Article 10(1) of Directive 2011/83/EU, read in the Legal Data Hunter database (source EU/EUR-Lex, document 32011L0083) and not in the Official Journal, in its fork register as support for a reading it did not take; that text is not deposited.

## Terms

- **Basis**: § 5 of the Urheberrechtsgesetz (UrhG), "Amtliche Werke". Fetched from https://www.gesetze-im-internet.de/urhg/__5.html on 2026-11-29.
  § 5(1): "Gesetze, Verordnungen, amtliche Erlasse und Bekanntmachungen sowie Entscheidungen und amtlich verfaßte Leitsätze zu Entscheidungen genießen keinen urheberrechtlichen Schutz."
  § 5(2) extends this to "andere amtliche Werke, die im amtlichen Interesse zur allgemeinen Kenntnisnahme veröffentlicht worden sind", with the restriction that the rules on the ban on alteration and on naming the source in § 62(1) to (3) and § 63(1) and (2) apply accordingly.
  The sections of the Code fall under § 5(1). The metadata file holds the date of the law, its gazette citations and the site's Stand line, which are facts about the law; they are deposited unaltered and the source is named.
- **The site's own terms**: https://www.gesetze-im-internet.de/impressum.html was fetched on 2026-11-29. It names the publisher (the Federal Republic of Germany, represented by the Federal Ministry of Justice), the editors (Bundesamt für Justiz) and the technical provider (juris GmbH), says the service gives no legal advice, and disclaims any guarantee of completeness, correctness, currency and permanent availability. It states no licence or reuse conditions.
  So the texts from that site are the site's reading versions, and the Reichsgesetzblatt (the law of 1896) and the Bundesgesetzblatt (the amendments, and the Neubekanntmachung of 2002) are where the law was promulgated.
- **Terms checked**: 2026-11-29 (the imprint and § 5 UrhG).
- **Attribution**: Bundesamt für Justiz and juris GmbH, gesetze-im-internet.de, for the consolidated texts and the metadata. Neither made or checked anything in this subject.
- **The Stand**: the per-norm pages state no Stand line. The one the site states for the whole Code is in `bgb-stand.txt` (read from the XML the site offers on 2026-11-29): "Neugefasst durch Bek. v. 2.1.2002 I 42, 2909; 2003, 738;" and "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226". It is not a statement about any single section.

## Language

German is the only authoritative language. English in the encoding is a gloss.

## Consequence for this subject

Text may be deposited and quoted. An encoding built here quotes the German verbatim in `-- src:ID:N | …` lines, and `srcrefs.py` checks each quotation against the deposited file.
