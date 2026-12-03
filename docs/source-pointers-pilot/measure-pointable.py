#!/usr/bin/env python3
"""How much of commons is source text that could be pointed at rather than vendored?  Offline; reads the tree only.
  python3 -I measure-pointable.py [REPO_ROOT]

A deposited source (one subjects/**/registers/source-bundle/<id>.meta.json and its <id>.txt) is POINTABLE when all three hold:
  PUBLIC    its meta file gives an https landing URL on an official host (anyone can read the origin without an account);
  STABLE    a public git repository holds the same text at a commit that can be pinned (the table MIRRORS below, probed with
            `gh api repos/lexifina/<name>` on 2026-12-03; 'scope' says how far that was checked);
  LICENSED  the subject's SOURCE-LICENSE.md states an open basis (Creative Commons, Open Government Licence, public domain, no copyright in the law /
            not protected by copyright) and none of 'all rights reserved' or 'not an open licence'.
Everything else must stay vendored.  The three conditions are counted apart and together.
Limits, stated where the numbers are: STABLE is an upper bound except for Germany, where the text was compared line by line
(docs/source-pointers-pilot/de-bgb-1896); a mirror that carries a different version or a different edition of the text does
not satisfy STABLE, and Singapore is the case found: the mirror holds the Gazette's Revised Editions to 2022, the deposits are
the Statutes Online current versions of 2026."""
import collections, glob, json, os, re, sys, urllib.parse

ROOT = os.path.realpath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

# host -> (mirror repo or None, scope).  scope:
#   MEASURED          text compared line by line with the deposit (Germany; the 32 BGB sections of the pilot, the rest of the host is the same kind)
#   PARTIAL-OR-OTHER  README read: the mirror exists but holds part of the titles or another rendering (a provision per file, an HTML or RTF
#                     consolidation) than the deposit's document text, so a match is unmeasured and may need a new view
#   UNREAD            a repo of that country exists; its README was not read
#   VERSION-MISMATCH  README read: it does not hold what the deposit holds (Singapore: Gazette Revised Editions to 2022; the deposits are SSO 2026)
#   NO-MIRROR
MIRRORS = {
    "www.gesetze-im-internet.de": ("lexifina/germany-law", "MEASURED"),
    "sso.agc.gov.sg": ("lexifina/singapore-law", "VERSION-MISMATCH"),
    "assets.egazette.gov.sg": ("lexifina/singapore-law", "UNREAD"),
    "www.legislation.gov.uk": ("lexifina/united-kingdom-law", "PARTIAL-OR-OTHER"),
    "www.legislation.govt.nz": ("lexifina/new-zealand-law", "PARTIAL-OR-OTHER"),
    "www.legislation.gov.au": ("lexifina/australia-law", "PARTIAL-OR-OTHER"),
    "www.legislation.wa.gov.au": ("lexifina/australia-western-australia-law", "PARTIAL-OR-OTHER"),
    "www.legislation.sa.gov.au": ("lexifina/australia-south-australia-law", "PARTIAL-OR-OTHER"),
    "www.legislation.vic.gov.au": ("lexifina/australia-victoria-law", "UNREAD"),
    "legislation.nsw.gov.au": ("lexifina/australia-new-south-wales-law", "PARTIAL-OR-OTHER"),
    "www.legislation.tas.gov.au": ("lexifina/australia-tasmania-law", "UNREAD"),
    "www.legislation.act.gov.au": ("lexifina/australia-australian-capital-territory-law", "UNREAD"),
    "legislation.nt.gov.au": ("lexifina/australia-northern-territory-law", "UNREAD"),
    "www.gov.za": ("lexifina/south-africa-law", "UNREAD"),
    "laws-lois.justice.gc.ca": ("lexifina/canada-law", "UNREAD"),
    "www.irishstatutebook.ie": ("lexifina/ireland-law", "UNREAD"),
    "www.elegislation.gov.hk": ("lexifina/hong-kong-law", "UNREAD"),
}
OPEN = re.compile(r"Creative Commons|CC BY|CC-BY|Open Government Licen[cs]e|public domain|not protected by copyright|keinen urheberrechtlichen Schutz|UrhG|no copyright in|no copyright subsists")
CLOSED = re.compile(r"not an open licen[cs]e|all rights reserved|All rights reserved")

subj_lic = {}
def licence_open(sd):
    if sd not in subj_lic:
        f = os.path.join(ROOT, sd, "SOURCE-LICENSE.md")
        t = open(f, encoding="utf-8", errors="replace").read() if os.path.exists(f) else ""
        subj_lic[sd] = bool(OPEN.search(t)) and not CLOSED.search(t)
    return subj_lic[sd]

PILOT = set(("subjects/de/bgb-1896", os.path.basename(x)[:-len(".pointer.json")]) for x in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "de-bgb-1896", "pointers", "*.pointer.json")))
rows = []
for f in glob.glob(os.path.join(ROOT, "subjects", "**", "registers", "source-bundle", "*.meta.json"), recursive=True):
    sd = os.path.relpath(f.split("/registers/source-bundle/")[0], ROOT)
    try: d = json.load(open(f, encoding="utf-8"))
    except ValueError: continue
    t = f[:-len(".meta.json")] + ".txt"
    size = os.path.getsize(t) if os.path.exists(t) else 0
    u = d.get("landing_url") or d.get("url") or d.get("source_url") or ""
    host = urllib.parse.urlparse(u).netloc.lower() if u.startswith("https://") else ""
    mirror, scope = MIRRORS.get(host, (None, "NO-MIRROR"))
    rows.append(dict(sid=os.path.basename(f)[:-len(".meta.json")], public=bool(host), stable=scope in ("MEASURED", "PARTIAL-OR-OTHER", "UNREAD"), scope=scope, licensed=licence_open(sd), size=size, host=host, subject=sd))

def tally(label, pred):
    n = sum(1 for r in rows if pred(r)); b = sum(r["size"] for r in rows if pred(r))
    print(f"{label:62} {n:6} sources  {b/1e6:8.1f} MB  {100*n/len(rows):5.1f}% of sources  {100*b/total_b:5.1f}% of bytes")

total_b = sum(r["size"] for r in rows)
print(f"commons main, {len(rows)} deposited sources, {total_b/1e6:.1f} MB of source text, {len({r['subject'] for r in rows})} subjects")
tally("PUBLIC (https landing URL on a named host)", lambda r: r["public"])
tally("LICENSED (open basis stated in the subject's SOURCE-LICENSE.md)", lambda r: r["licensed"])
tally("STABLE, upper bound (a mirror repo of that country exists)", lambda r: r["stable"])
tally("  of which the Germany official-site texts (same host, same kind)", lambda r: r["scope"] == "MEASURED")
tally("  of which the mirror's README says partial or another rendering", lambda r: r["scope"] == "PARTIAL-OR-OTHER")
tally("  of which README not read", lambda r: r["scope"] == "UNREAD")
tally("  mirror exists but holds another version (Singapore SSO): not STABLE", lambda r: r["scope"] == "VERSION-MISMATCH")
tally("POINTABLE, upper bound: PUBLIC and STABLE and LICENSED", lambda r: r["public"] and r["stable"] and r["licensed"])
tally("POINTABLE, MEASURED text-for-text: the 32 BGB sections of the pilot", lambda r: (r["subject"], r["sid"]) in PILOT)
tally("POINTABLE, same host and kind as the pilot, unmeasured, LICENSED", lambda r: r["scope"] == "MEASURED" and r["licensed"] and (r["subject"], r["sid"]) not in PILOT)
tally("MUST STAY VENDORED (not the upper bound above)", lambda r: not (r["public"] and r["stable"] and r["licensed"]))
print("\nBy host, the upper bound's largest parts (sources, MB), then why the rest is out:")
by = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
for r in rows:
    h = r["host"] or "(no https landing URL)"
    b = by[h]; b[0] += 1; b[1] += r["size"]
    if r["public"] and r["stable"] and r["licensed"]: b[2] += 1; b[3] += r["size"]
    if not r["licensed"]: b[4] += 1
print(f"{'host':44} {'sources':>7} {'MB':>7} | {'pointable':>9} {'MB':>7} | not open-licensed | mirror scope")
for h, b in sorted(by.items(), key=lambda kv: -kv[1][1])[:16]:
    print(f"{h:44} {b[0]:7} {b[1]/1e6:7.1f} | {b[2]:9} {b[3]/1e6:7.1f} | {b[4]:5}             | {MIRRORS.get(h, (None, 'NO-MIRROR'))[1]}")
