# python3 parts/r04/fxview.py MEQ [จากข้อ] — ดูข้อความที่เติมจาก *_fx.py ในบริบทจริง (【】= ส่วนที่เติม)
import sys,re,glob;sys.path.insert(0,'parts/r04')
from common import Bank
tab=sys.argv[1];lo=int(sys.argv[2]) if len(sys.argv)>2 else 0;B=Bank(tab)
for f in sorted(glob.glob(f'parts/r04/{tab.lower()}_q*.py')):exec(open(f).read(),{'Q':B})
g={};exec(open(f'parts/r04/{tab.lower()}_fx.py').read(),g);T=lambda x:re.sub('<[^>]+>','',x)
for n,d in sorted(g['FX'].items()):
    if n<lo or n not in B.Q:continue
    q=B.Q[n];o=[]
    for k,t in d.items():
        if k in('s+','v+'):continue
        if k[0]=='~':
            w=[w for w in q['wrong'].values() if T(w).startswith(k[1:].rstrip('>'))][0];i=len(w) if k[-1]=='>' else w.find(' — ');o.append(T(w[:i])[-38:]+' 【'+T(t)+'】 '+T(w[i:])[:16])
        elif k[0] in'vs' and k[1:].isdigit():o.append(T(q['variants' if k[0]=='v' else 'summary'][int(k[1:])])[-45:]+' 【'+T(t)+'】')
        elif k=='why':o.append('why '+t)
        else:o.append(T(q[k])[-45:]+' 【'+T(t)+'】')
    print(n,'\n   '+'\n   '.join(o))
