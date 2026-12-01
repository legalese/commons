#!/usr/bin/python3 -I
"""make-recipe.py DECISIONS.json STAGE_DIR : DETERMINISTIC step. Writes STAGE_DIR/recipe.json for the l4-ladder kit from the
model-written DECISIONS.json (titles, captions, which lines of the Act to quote) and the files already staged in STAGE_DIR.
Quotations are sliced from the staged source text by line range here, never typed.  sha256 fields are left for `l4-ladder pin`."""
import json, os, re, sys
dec_path, stage = sys.argv[1], sys.argv[2]
d = json.load(open(dec_path, encoding='utf-8'))
src = d['source_text']
lines = open(os.path.join(stage, src), encoding='utf-8').read().split('\n')
def sliced(a, b):
    t = ' '.join(re.sub(r'\s+', ' ', x).strip() for x in lines[a - 1:b])
    t = re.sub(r'\s+', ' ', t).strip()
    assert t, f'empty quotation at lines {a}-{b}'
    return t
decisions = []
for x in d['decisions']:
    q = [{'text': sliced(a, b), 'lines': [a, b]} for a, b in x['quote_lines']]
    dd = {'id': x['id'], 'name': x['name'], 'file': x['file'], 'caption': x['caption'], 'quotes': q}
    if x.get('provision'): dd['provision'] = x['provision']
    decisions.append(dd)
recipe = {
    'schema': 'l4-ladder-recipe/1', 'id': d['id'], 'title': d['title'], 'language': 'en',
    'act': d['act'], 'intro': d['intro'],
    'source': {'file': src, 'sha256': ''},
    'attribution': {'license_file': 'SOURCE-LICENSE.md', 'sha256': '',
                    'sections': ['Required attribution (cl.13(a))', 'Other conditions of the grant', 'Status of the text (cl.8)']},
    'encoding': {'files': [{'path': f, 'sha256': ''} for f in sorted(d['encoding_files'])]},
    'tools': {'l4': {'tag': '', 'sha256': ''}, 'jl4_lsp': {'tag': '', 'sha256': ''}, 'renderer_commit': ''},
    'expandCalls': bool(d.get('expandCalls', False)),
    'decisions': decisions,
    'checks': {'do_not_name': 'skip', 'l4_warnings': 'refuse'},
    'template_sha256': '',
}
if d.get('leaf_wrap'):
    recipe['leaf_wrap'] = d['leaf_wrap']
if d.get('findings_file'):
    recipe['findings'] = {'file': d['findings_file'], 'sha256': ''}
json.dump(recipe, open(os.path.join(stage, 'recipe.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
open(os.path.join(stage, 'recipe.json'), 'a').write('\n')
print('recipe.json:', len(decisions), 'decisions,', sum(len(x['quotes']) for x in decisions), 'quotations')
