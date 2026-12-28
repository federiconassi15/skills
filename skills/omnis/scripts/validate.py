#!/usr/bin/env python3
"""Check catalog, module links, legacy inventory and deterministic routing fixtures."""
import json,re,sys
from pathlib import Path
from collections import Counter
from catalog import ROOT,MODULES,load,search
from route import route,RECIPES

def main():
    full=load();curated=load(curated=True)
    assert len(full)==len({r['id'] for r in full})==len({r['url'] for r in full})==678
    assert len(curated)==len({r['id'] for r in curated})==200
    assert {r['id'] for r in curated}<={r['id'] for r in full}
    assert all(r['integration_status']=='reference-index-only' and r['functional_test']=='not run' for r in full+curated)
    assert all((ROOT/'modules'/f'{m}.md').is_file() for m in MODULES)
    assert all(set(r['modules'])<=set(MODULES) and r['primary'] in r['modules'] for r in RECIPES)
    assert len(list((ROOT/'references/legacy').glob('*.md')))==30
    assert not (ROOT/'references/legacy/kinetic.md').exists()
    assert len(list(ROOT.rglob('SKILL.md')))==1
    assert re.search(r'^name: omnis$',(ROOT/'SKILL.md').read_text(),re.M)
    bad=[]
    for fixture in json.loads((ROOT/'tests/benchmarks.json').read_text()):
        got=route(fixture['prompt']);expected=fixture['expected_route']
        if got['route']!=expected:bad.append([fixture['prompt'],expected,got['route']])
    assert not bad,bad
    assert any('three.js' in r['name'].lower() for r in search(full,'three.js')[:10])
    assert route('unrelated receipt bookkeeping')['route']=='unclassified'
    print(json.dumps({'status':'PASS','catalog':len(full),'shortlist':len(curated),'modules':len(MODULES),'routes':len(RECIPES),'legacy':30,'routing_fixtures':13,'category_counts':dict(Counter(r['module'] for r in full)),'limits':'Routing and structural tests only; no external packages or creative benchmark projects executed.'},indent=2))
if __name__=='__main__':main()
