# จัดตระกูลข้อที่เหมือนกันข้ามปี → families.json : [{main, src130, sib:[{key,newopts}]}]
import json,re,difflib
A=json.load(open('/tmp/all_gy.json')); EX={}
import glob
for f in glob.glob('parts/explain/si_data_obgyn/zq0[0-8].json'): EX.update(json.load(open(f)))
N=lambda s:re.sub(r'[^a-z0-9ก-๙]+',' ',re.sub(r'\([^)]*\)','',s.lower())).strip()
K=[k for k in A]; Y=lambda k:k[2:5]
order={'130':0,'133':1,'132':2,'131':3,'129':4,'128':5}
K.sort(key=lambda k:order[Y(k)])
fam=[]
for k in K:
    q=A[k];a=N(q['opts'][q['ans']]);O={N(o) for o in q['opts']};best=None
    for f in fam:
        m=A[f['main']];mo={N(o) for o in m['opts']}
        if N(m['opts'][m['ans']])!=a: continue
        c=len(O&mo); s=difflib.SequenceMatcher(None,N(m['stem']),N(q['stem'])).ratio()
        if (c>=4 and s>=.72) or (c>=3 and s>=.85):
            if best is None or (c,s)>best[0]: best=((c,s),f)
    if best: best[1]['sib'].append(dict(key=k,new=[o for o in q['opts'] if N(o) not in {N(x) for x in A[best[1]['main']]['opts']}],sim=round(best[0][1],2)))
    else: fam.append(dict(main=k,sib=[]))
F=[f for f in fam if Y(f['main'])!='130' or f['sib']]
json.dump(F,open('parts/sigyne/y5/families.json','w'),ensure_ascii=False,indent=0)
n130=[f for f in F if Y(f['main'])=='130']
print('families',len(F),'from130',len(n130),'sib of 130',sum(len(f['sib']) for f in n130),'new mains',len(F)-len(n130),'their sibs',sum(len(f['sib']) for f in F if Y(f['main'])!='130'))
import collections; print(collections.Counter(Y(f['main']) for f in F))
