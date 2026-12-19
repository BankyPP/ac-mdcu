#!/usr/bin/env python3
"""python3 tools/unit_plan_ord.py [--write] → for every Subspe Unit chapter that has parts/PLAN_<L>.json, the slide/topic order of its questions
from the plan (points in plan order = slide order; a question asked under several points goes with the first) → "slideOrd":[n,…] in data_subspe/unit_<L>.js
(user 19 Dec 2026: Unit questions numbered U1, U2, … in slide order). Questions in no point keep their place right after the question before them.
Chapters without a plan (and Gen Sx, which is not touched) are ordered on the site from q.src (uSlideOrd in site/app.js). Re-run with --write after
a chapter's questions or plan change."""
import json,glob,os,re,sys,subprocess
W='--write' in sys.argv
for pf in sorted(glob.glob('parts/PLAN_*.json')):
    L=os.path.basename(pf)[5:-5];df=f'data_subspe/unit_{L}.js'
    if not os.path.exists(df):print(L,'no data file');continue
    pts=list(json.load(open(pf,encoding='utf-8'))['points'].values())
    ns=json.loads(subprocess.check_output(['node','-e','const W={UNIT:[]};new Function("W",require("fs").readFileSync(process.argv[1],"utf8"))(W);console.log(JSON.stringify(W.UNIT[0].QB.map((q,i)=>q.n||i+1)))',df]))
    first={}
    for i,p in enumerate(pts):
        for n in p.get('asked',[]):first.setdefault(n,i)
    key={};last=-1
    for n in ns:
        if n in first:last=first[n]
        key[n]=first.get(n,last)
    order=sorted(ns,key=lambda n:(key[n],ns.index(n)))
    miss=[n for n in ns if n not in first]
    print(L,len(ns),'questions · not in plan:',miss or 0,'· moved',sum(1 for a,b in zip(order,ns) if a!=b))
    if W:
        s=open(df,encoding='utf-8').read()
        s=re.sub(r'"slideOrd": \[[^\]]*\], ','',s)
        assert s.count('W.UNIT.push({')==1,df
        s=s.replace('W.UNIT.push({','W.UNIT.push({"slideOrd": '+json.dumps(order)+', ',1)
        open(df,'w',encoding='utf-8').write(s)
