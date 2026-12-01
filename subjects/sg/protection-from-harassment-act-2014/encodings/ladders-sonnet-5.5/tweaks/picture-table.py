#!/usr/bin/python3 -I
"""picture-table.py TWEAKS_DIR : prints, for every pair, the size and the hashes of the drawn pictures from the pages' manifests (DETERMINISTIC),
and says whether the main decision's drawing (ladder JSON and light SVG) is the same before and after."""
import glob, json, os, sys
tw = sys.argv[1]
for t in ['t1', 't2', 't3', 't4', 't5', 't6']:
    rows = {}
    for s in ('before', 'after'):
        m = json.load(open(glob.glob(os.path.join(tw, t, s, 'page', '*.manifest.json'))[0]))
        rows[s] = m['decisions']
        for d in m['decisions']:
            print('%s %-6s %-9s %-10s ladder %s  light svg %s' % (t, s, d['id'], d['size'], d['ladder_json_sha256'][:12], d['light_svg_sha256'][:12]))
    b = [d for d in rows['before'] if d['id'] == 's12-2'][0]; a = [d for d in rows['after'] if d['id'] == 's12-2'][0]
    print('%s main decision: ladder JSON %s, light SVG %s' % (t, 'same' if a['ladder_json_sha256'] == b['ladder_json_sha256'] else 'different', 'same' if a['light_svg_sha256'] == b['light_svg_sha256'] else 'different'))
