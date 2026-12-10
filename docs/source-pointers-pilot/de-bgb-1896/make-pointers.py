#!/usr/bin/env python3
"""Writes pointers/bgb-187..218.pointer.json for the pilot.  Needs network (fetches the pinned commit into the cache).
  COMMONS_SOURCE_CACHE=<folder outside the repo> python3 -I make-pointers.py <commit>
The titles and landing URLs are read from the vendored deposit (subjects/de/bgb-1896/registers/source-bundle/), read-only.
Nothing in subjects/ is written."""
import importlib.util, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.realpath(os.path.join(HERE, "..", "..", ".."))
spec = importlib.util.spec_from_file_location("sp", os.path.join(ROOT, "docs", "source-pointers.py"))
sp = importlib.util.module_from_spec(spec); spec.loader.exec_module(sp)
import hashlib
commit = sys.argv[1]
assert sp.HEX40.fullmatch(commit), "give the full 40-hex commit"
BUN = os.path.join(ROOT, "subjects", "de", "bgb-1896", "registers", "source-bundle")
cache = sp.cache_dir(None)
d = sp.repo_cache(cache, "lexifina/germany-law")
sp.ensure_commit(d, commit)
os.makedirs(os.path.join(HERE, "pointers"), exist_ok=True)
for n in range(187, 219):
    sid = f"bgb-{n}"
    meta = json.load(open(os.path.join(BUN, sid + ".meta.json"), encoding="utf-8"))
    title = open(os.path.join(BUN, sid + ".txt"), encoding="utf-8").read().split("\n")[0]
    path = f"bund/gesetze/bgb/{n:04d}.md"
    blob = sp.git(d, "rev-parse", f"{commit}:{path}").stdout.decode().strip()
    raw = sp.git(d, "cat-file", "blob", blob).stdout.decode("utf-8")
    text = sp.view_lexifina_md_1(raw, title)
    doc = {
        "schema": sp.SCHEMA, "source_id": sid, "title": title,
        "source": {"host": "github", "repo": "lexifina/germany-law", "commit": commit, "ref": "main", "path": path, "blob": blob},
        "view": "lexifina-md/1",
        "text_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "retrieved": "2026-12-03",
        "authoritative": False,
        "licence": {
            "statement": "The statute's text is not protected by copyright; the repository's own work is released under CC0 1.0.",
            "basis": "UrhG § 5(1) (Gesetze und Verordnungen genießen keinen urheberrechtlichen Schutz); lexifina/germany-law LICENSE, section 'Lexifina's own work': CC0 1.0 Universal",
            "url": "https://github.com/lexifina/germany-law/blob/main/LICENSE",
        },
        "origin": {
            "landing_url": meta["landing_url"],
            "kind": "official-site-via-mirror",
            "note": "The mirror's file is built from Gesetze im Internet (via the QuantLaw archive); it leaves out footnotes, which the vendored deposit keeps. The official text is the Bundesgesetzblatt; Gesetze im Internet is the reading version.",
        },
    }
    assert not sp.validate(doc, sid), sp.validate(doc, sid)
    with open(os.path.join(HERE, "pointers", sid + ".pointer.json"), "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2); f.write("\n")
print("wrote 32 pointers at", commit)
