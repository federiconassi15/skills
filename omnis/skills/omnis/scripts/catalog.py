#!/usr/bin/env python3
"""Search the supplied research snapshot; never downloads or executes anything."""
import argparse,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MODULES=['frontend','motion','cinematics','rendering','engineering','physics','games','procedural-art','audio','agent-interfaces','quality']
def load(module=None,curated=False):
    paths=[ROOT/'catalog/curated.jsonl'] if curated else [ROOT/'catalog'/f'{m}.jsonl' for m in ([module] if module else MODULES)]
    rows=[json.loads(line) for p in paths for line in p.read_text(encoding='utf-8').splitlines() if line.strip()]
    return [r for r in rows if not module or r.get('shortlist_for',r['module'])==module] if curated else rows

def search(rows,query):
    terms=re.findall(r'[\w.-]+',query.casefold())
    def score(r):
        name=r['name'].casefold();url=r['url'].casefold();meta=' '.join(str(r[k]).casefold() for k in ['module','type','reported_license','reported_integration'])
        return sum(5*(t in name)+3*(t in url)+1*(t in meta) for t in terms)
    return sorted((r for r in rows if not terms or score(r)>0),key=lambda r:(-score(r),r['id']))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--module',choices=MODULES);p.add_argument('--query',default='');p.add_argument('--curated',action='store_true');p.add_argument('--id');p.add_argument('--limit',type=int,default=10);a=p.parse_args()
    if not 1<=a.limit<=678:p.error('limit must be 1..678')
    rows=load(a.module,a.curated)
    if a.id: rows=[r for r in rows if r['id']==a.id]
    else:rows=search(rows,a.query)
    print(json.dumps({'matched':len(rows),'results':rows[:a.limit]},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
