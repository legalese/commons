# Source license

The deposited texts for this row are German statutory texts: sections 145 to 157 of the Bürgerliches Gesetzbuch (contract formation), section 186 (the scope of the rules on counting periods) and section 130 (when a declaration to a person absent takes effect).
They are deposited and quoted in `../../registers/source-bundle/`:

- `bgb-130`, `bgb-145` to `bgb-157` and `bgb-186`: Bürgerliches Gesetzbuch (BGB), one file per section (official-site), each from `https://www.gesetze-im-internet.de/bgb/__<n>.html`, where `<n>` is the section number.

The encoding also quotes sections 187 to 193 of the same Code and reads the metadata file `bgb-stand`; both were deposited by the sibling row of this subject (`../legalese-sonnet-5.5/`) under the same terms and were not fetched again for this row.
No commentary, no case law and no text from any other site was read or deposited.

## Terms

- **Basis**: § 5 of the Urheberrechtsgesetz (UrhG), "Amtliche Werke". Fetched from https://www.gesetze-im-internet.de/urhg/__5.html on 2026-11-30.
  § 5(1): "Gesetze, Verordnungen, amtliche Erlasse und Bekanntmachungen sowie Entscheidungen und amtlich verfaßte Leitsätze zu Entscheidungen genießen keinen urheberrechtlichen Schutz."
  § 5(2) extends this to "andere amtliche Werke, die im amtlichen Interesse zur allgemeinen Kenntnisnahme veröffentlicht worden sind", with the restriction that the rules on the ban on alteration and on naming the source in § 62(1) to (3) and § 63(1) and (2) apply accordingly.
  The sections of the Code fall under § 5(1).
- **The site's own terms**: https://www.gesetze-im-internet.de/impressum.html was fetched on 2026-11-30. It names the publisher and operator (the Federal Republic of Germany, represented by the Federal Minister of Justice and for Consumer Protection), the editors (Bundesamt für Justiz) and the technical provider (juris GmbH), says the service gives no legal advice, and disclaims any guarantee of completeness, correctness, currency and permanent availability. It states no licence or reuse conditions.
  So the texts from that site are the site's reading versions, and the Reichsgesetzblatt (the law of 1896) and the Bundesgesetzblatt (the amendments, and the Neubekanntmachung of 2002) are where the law was promulgated.
- **Terms checked**: 2026-11-30.
- **Attribution**: Bundesamt für Justiz and juris GmbH, gesetze-im-internet.de, for the consolidated texts. Neither made or checked anything in this row.
- **The Stand**: the per-norm pages state no Stand line. The one the site states for the whole Code is in `../../registers/source-bundle/bgb-stand.txt`: "Neugefasst durch Bek. v. 2.1.2002 I 42, 2909; 2003, 738;" and "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226". It is not a statement about any single section. The XML of the whole Code that the 15 sections of this row were compared with has the same sha256 as the one the Stand file was taken from.

## Language

German is the only authoritative language. English in the encoding is a gloss.

## Consequence for this row

Text may be deposited and quoted. The encoding quotes the German verbatim in `-- src:ID:N | …` lines, and `srcrefs.py` checks each quotation against the deposited file.
