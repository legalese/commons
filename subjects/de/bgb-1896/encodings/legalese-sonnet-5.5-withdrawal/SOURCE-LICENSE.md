# Source license

The deposited texts this row adds to the subject are German statutory texts: sections 355 to 361 of the Bürgerliches Gesetzbuch, 17 sections in all (355, 356, 356a to 356e, 357, 357a to 357e, 358, 359, 360, 361).
They are deposited and quoted in `../../registers/source-bundle/`:

- `bgb-355` to `bgb-361` with the lettered sections: Bürgerliches Gesetzbuch (BGB), one file per section (official-site), each from `https://www.gesetze-im-internet.de/bgb/__<n>.html`, where `<n>` is the section number, fetched on 2026-11-30.

The site's metadata for the whole Code (Ausfertigungsdatum, Fundstelle, Neufassung, Stand) is in the existing `bgb-stand.txt`, which this row did not change.
The text of each section was compared with the text of the same section in the site's XML of the whole Code (`https://www.gesetze-im-internet.de/bgb/xml.zip`); the hashes are in each `.meta.json`.
No commentary, no case law and no text from any other site was read or deposited.

## Terms

- **Basis**: § 5 of the Urheberrechtsgesetz (UrhG), "Amtliche Werke".
  The text of § 5 and of the site's imprint was fetched and read for the sibling row on 2026-11-29 and is quoted in `../legalese-sonnet-5.5/SOURCE-LICENSE.md`; this row did not fetch them again.
  § 5(1): "Gesetze, Verordnungen, amtliche Erlasse und Bekanntmachungen sowie Entscheidungen und amtlich verfaßte Leitsätze zu Entscheidungen genießen keinen urheberrechtlichen Schutz."
  The sections of the Code fall under § 5(1).
- **The site's own terms**: the imprint at `https://www.gesetze-im-internet.de/impressum.html`, read for the sibling row, names the publisher (the Federal Republic of Germany, represented by the Federal Ministry of Justice), the editors (Bundesamt für Justiz) and the technical provider (juris GmbH), says the service gives no legal advice, and disclaims any guarantee of completeness, correctness, currency and permanent availability.
  It states no licence or reuse conditions.
  So the texts from that site are the site's reading versions, and the Reichsgesetzblatt (the law of 1896) and the Bundesgesetzblatt (the amendments, and the Neubekanntmachung of 2002) are where the law was promulgated.
- **Fetching**: `robots.txt` was read on 2026-11-30 and allows all; each page was requested with a User-Agent that names the commons source fetcher, and no two requests were less than 20 seconds apart.
- **Terms checked**: the terms were last read on 2026-11-29 (for the sibling row); this row relies on that reading and did not read them again.
- **Attribution**: Bundesamt für Justiz and juris GmbH, gesetze-im-internet.de, for the consolidated texts. Neither made or checked anything in this encoding.
- **The Stand**: the per-norm pages state no Stand line. The one the site states for the whole Code is in `bgb-stand.txt`: "Neugefasst durch Bek. v. 2.1.2002 I 42, 2909; 2003, 738;" and "zuletzt geändert durch Art. 6 G v. 23.7.2026 I Nr. 226". It is not a statement about any single section.

## Language

German is the only authoritative language. English in the encoding is a gloss.

## Consequence for this row

Text may be deposited and quoted. The encoding quotes the German verbatim in `-- src:ID:N | …` lines, and `srcrefs.py` checks each quotation against the deposited file.
