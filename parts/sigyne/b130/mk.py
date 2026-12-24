# เติมตัวหนาเฉลย SI130 (zq00–08) โดยไม่แก้เนื้อหา: python3 mk.py split 4 → in_N.txt · mk.py chk N · mk.py apply
import json,glob,re,sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/';R=H+'../../../'
FS=sorted(glob.glob(R+'parts/explain/si_data_obgyn/zq0*.json'))
def segs(v):
    for f in('interp','why','trap','opinion','mnemonic'):
        if v.get(f): yield f,v[f]
    for c,w in v['wrong'].items(): yield 'w'+c,w
    for f in('summary','variants'):
        for i,x in enumerate(v[f]): yield f[0]+str(i),x
def put(v,s,x):
    if s[0]=='w' and len(s)==2: v['wrong'][s[1]]=x
    elif s[1:].isdigit(): v[{'s':'summary','v':'variants'}[s[0]]][int(s[1:])]=x
    else: v[s]=x
A={}
for f in FS:
    for k,v in json.load(open(f)).items(): A[k]=v
todo={k:[(s,x) for s,x in segs(v) if '<b>' not in x] for k,v in A.items()};todo={k:t for k,t in todo.items() if t}
c=sys.argv[1]
if c=='split':
    n=int(sys.argv[2]);ks=list(todo)
    for i in range(n):
        open(H+f'in_{i+1}.txt','w').write('\n'.join(f'### {k}\n'+'\n'.join(f'{s}: {x}' for s,x in todo[k]) for k in ks[i*len(ks)//n:(i+1)*len(ks)//n]))
    print(len(ks),sum(map(len,todo.values())))
else:
    fs=[H+f'out_{sys.argv[2]}.json'] if c=='chk' else sorted(glob.glob(H+'out_*.json'));O={}
    for f in fs: O.update(json.load(open(f)))
    bad=0;n=0
    ks=[l[4:].strip() for l in open(H+f'in_{sys.argv[2]}.txt') if l.startswith('### ')] if c=='chk' else list(todo)
    for k in ks:
        for s,x in todo.get(k,[]):
            ps=O.get(k,{}).get(s);ps=[ps] if isinstance(ps,str) else ps
            if not ps: print('ขาด',k,s);bad+=1;continue
            y=x
            for p in ps:
                if y.count(p)<1 or '<' in p or '>' in p: print('ไม่พบวลี',k,s,p);bad+=1
                y=y.replace(p,f'<b>{p}</b>',1)
            if sum(map(len,ps))>0.6*len(re.sub('<.*?>','',x)) and len(x)>60 and s!='mnemonic': print('หนาเกิน 60%',k,s);bad+=1
            assert re.sub('</?b>','',y)==re.sub('</?b>','',x)
            put(A[k],s,y);n+=1
    print('OK' if not bad else f'ต้องแก้ {bad}',n)
    if c=='apply' and not bad:
        for f in FS: d=json.load(open(f));json.dump({k:A[k] for k in d},open(f,'w'),ensure_ascii=False,indent=1)
