#!/usr/bin/env python3
"""Suggest a workflow; no external actions or installs."""
import argparse,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RECIPES=json.loads((ROOT/'router/recipes.json').read_text(encoding='utf-8'))

def matches(phrase,text):
    return re.search(r'(?<!\w)'+re.escape(phrase)+r'(?!\w)',text,re.I) is not None

def route(project):
    ranked=[]
    for i,r in enumerate(RECIPES):
        hits=[k for k in r['keywords'] if matches(k,project)]
        score=sum(2+len(k.split())**2 for k in hits)
        ranked.append((score,-i,r,hits))
    score,_,r,hits=max(ranked,key=lambda x:(x[0],x[1]))
    if score==0:
        return {'route':'unclassified','primary':None,'modules':['quality'],'matched':[], 'note':'Read the brief; select modules manually. No automatic creation.'}
    modules=list(r['modules'])
    # Separate deliverables need their own production track.
    extra={'cinematics':['film','video','mp4','trailer','1080p60'], 'frontend':['website','web app','dashboard','interactive site'], 'rendering':['3d','three.js','blender','photorealistic'], 'audio':['audio','sound','soundtrack','narration'], 'physics':['simulation','physics','mechanical']}
    for m,phrases in extra.items():
        if m not in modules and any(matches(x,project) for x in phrases): modules.append(m)
    if 'quality' not in modules: modules.append('quality')
    return {'route':r['name'],'primary':r['primary'],'modules':modules,'matched':hits,'acceptance':r['acceptance'],'note':'Heuristic route suggestion; confirm semantics, prune unnecessary modules, verify host tools.'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group();g.add_argument('--plan',action='store_true');g.add_argument('--run',action='store_true');g.add_argument('--list',action='store_true')
    p.add_argument('project',nargs='*');a=p.parse_args()
    if a.list: print(json.dumps(RECIPES,indent=2));return
    if not a.project:p.error('project text required')
    out=route(' '.join(a.project));out['mode']='run-requested' if a.run else 'plan';print(json.dumps(out,indent=2))
if __name__=='__main__':main()
