"""python3 tools/short_dump.py <slug> → /tmp/sh_<slug>.json รายการข้อ + พิมพ์ช่วงที่ขอ: python3 tools/short_dump.py <slug> a-b (ใช้เขียน parts/station_short/<slug>/*.txt)"""
import json,glob,re,sys,subprocess
s=sys.argv[1];d=s.replace('si_','si/',1);dump=f'/tmp/_sc_{s}.json'
import os
if not os.path.exists(dump) or len(sys.argv)<3:subprocess.run(['node','tools/station_case_dump.js',d,dump],check=True,stdout=subprocess.DEVNULL)
A=json.load(open(dump));P={}
for f in sorted(glob.glob(f'parts/station_case/{s}/*.json')):P.update(json.load(open(f)))
sys.path.insert(0,'kit78')
from case_keep import keep
P={k:keep(A[k],v) for k,v in P.items()}
yr=lambda k:-int((re.search(r'\d+',k.split('|')[0]) or [0])[0]) if re.search(r'\d+',k.split('|')[0]) else -999
K=sorted(P,key=lambda k:(yr(k),))
json.dump([[k,P[k]['c']] for k in K],open(f'/tmp/sh_{s}.json','w'),ensure_ascii=False)
if len(sys.argv)>2:
    a,b=map(int,sys.argv[2].split('-'));t=lambda x:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',x or '')).strip()
    for i in range(a,min(b,len(K))):
        k=K[i];q=A[k];old=[x for p in (q.get('parts') or [{'subs':q.get('subs') or []}]) for x in p.get('subs') or []];ans=[]
        n=0
        for x in P[k]['s']:
            if isinstance(x,str):o=old[n]['ans'] if n<len(old) else '';n+=1
            else:o=x[4];n=max(n,x[1])
            m=re.search(r'<b>(.*?)</b>',o or '');ans.append(t(m[1] if m else o)[:38])
        c=re.sub(r'(The examiner is observing\.|(?:The|A|An) [\w –-]{3,45} (?:is|are) shown\.)','~',P[k]['c'])
        print(f"{i}{'*' if q.get('img') or P[k].get('img') or q.get('imgAlt') else ''} {t(c)} » {' / '.join(ans[:4])}")
