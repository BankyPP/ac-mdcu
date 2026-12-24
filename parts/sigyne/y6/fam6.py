# ตระกูลข้อใหม่ (124–127, 134) เทียบข้อที่มีเฉลยแล้ว → families6.json · main ที่มีเฉลยแล้ว = มีตัวหนาครบมาก่อน
import json,re,difflib,collections,glob
A=json.load(open('/tmp/all_gy.json'));EX={}
for f in glob.glob('parts/explain/si_data_obgyn/zq*.json'): EX.update(json.load(open(f)))
N=lambda s:re.sub(r'[^a-z0-9ก-๙]+',' ',re.sub(r'\([^)]*\)','',s.lower())).strip()
def bold(e): return all('<b>' in v for v in list(e['wrong'].values())+e['summary']+e['variants']+[e['interp'],e['why'],e['trap']])
Y=lambda k:k[2:5]
old=[k for k in A if k in EX];new=[k for k in A if k not in EX]
old.sort(key=lambda k:(not bold(EX[k]),{'133':0,'132':1,'131':2,'129':3,'128':4,'130':5}.get(Y(k),6)))
new.sort(key=lambda k:{'134':0,'127':1,'126':2,'125':3,'124':4}[Y(k)])
fam=[];num=lambda s:sorted(re.findall(r'\d+(?:\.\d+)?',s))
for k in old+new:
    q=A[k];a=N(q['opts'][q['ans']]);O={N(o) for o in q['opts']};best=None
    for f in fam:
        m=A[f['main']]
        if N(m['opts'][m['ans']])!=a: continue
        c=len(O&{N(o) for o in m['opts']});s=difflib.SequenceMatcher(None,N(m['stem']),N(q['stem'])).ratio()
        if (c>=4 and s>=.72) or (c>=3 and s>=.85) or (c>=2 and s>=.93):
            if best is None or (s,c)>best[0]: best=((s,c),f)
    if best: best[1]['sib'].append(dict(key=k,new=[o for o in q['opts'] if N(o) not in {N(x) for x in A[best[1]['main']]['opts']}],sim=round(best[0][0],2)))
    else: fam.append(dict(main=k,sib=[]))
F=[]
for f in fam:
    f['sib']=[s for s in f['sib'] if s['key'] not in EX];f['old']=f['main'] in EX;f['bold']=f['old'] and bold(EX[f['main']])
    if not f['old'] or f['sib']: F.append(f)
json.dump(F,open('parts/sigyne/y6/families6.json','w'),ensure_ascii=False,indent=0)
ns=[s for f in F for s in f['sib']]
print('new',len(new),'new mains',sum(not f['old'] for f in F),'old mains',sum(f['old'] for f in F),'(bold',sum(f['bold'] for f in F),') sibs',len(ns),'exact sib',sum(s['sim']>=.999 and not s['new'] for s in ns))
print(collections.Counter(Y(f['main']) for f in F if not f['old']))
