import json,glob,sys
F={f:json.load(open(f)) for f in sorted(glob.glob('parts/explain/si_data_obgyn/zq*.json'))}
def fix(x):
    k,f,s,o,n=x['key'],x['field'],x.get('sub'),x['old'],x['new']
    d=next(d for d in F.values() if k in d)[k]
    if s is None: assert d[f].count(o)==1,(k,f,o); d[f]=d[f].replace(o,n)
    else:
        if f!='wrong': s=int(s)
        assert d[f][s].count(o)==1,(k,f,s,o); d[f][s]=d[f][s].replace(o,n)
for p in sys.argv[1:]:
    X=json.load(open(p)); [fix(x) for x in X]; print(p,len(X))
for f,d in F.items(): json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
