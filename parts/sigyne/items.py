import re,json
from parse import LN
Qh=re.compile(r'^(\d+)\. (SI130-G\d+-\d+) · rotate (.*)$')
Q={};A={};cur=None;grp=''
tx=lambda l:''.join(s for s,c,f in l[4])
last=None
for l in LN:
    t=re.sub(r'\s+',' ',tx(l)).strip(); pg=l[0]
    if re.match(r'^(G\d+|Answer key — G\d+) ',t) and any(f.endswith('Bold') and c==0x8a3b5c for s,c,f in l[4]):
        grp=t; cur=None; continue
    if cur is None and pg>1 and t in('Menopause',): continue
    m=Qh.match(t)
    if m:
        n=int(m[1]); cur=Q[n]=dict(n=n,code=m[2],head=t.replace(' → answer','').replace('→',''),rot=re.findall(r'(\d{3}-\d{3}) #(\d+)',t),page=pg,y0=l[1],lines=[],grp=grp); mode='q'; cur['y1']=l[2];continue
    m=re.match(r'^(\d+)\. ([A-E])\. (.*?) ?← back$',t)
    if m:
        n=int(m[1]); cur=A[n]=dict(n=n,ans=m[2],anst=m[3],page=pg,y0=l[1],y1=l[2],lines=[]); mode='a'; continue
    if cur is None: 
        if pg>1: print('SKIP',pg,t)
        continue
    if pg!=cur['page']: print('CROSS',cur['n'],mode,pg,t[:60]); cur.setdefault('p2',[pg,l[1],l[2]]); cur['p2'][2]=l[2]
    else: cur['y1']=l[2]
    if t=='answer' : continue
    cur['lines'].append((t,l[4][-1][1],[(s,c,f) for s,c,f in l[4]]))
TH='[\u0e00-\u0e7f]'
J=lambda a:re.sub('('+TH+')\x00(?='+TH+')',r'\1',re.sub(r'(\w)-\x00(?=\w)',r'\1-','\x00'.join(a))).replace('\x00',' ').strip()
out=[]
for n in range(1,161):
    q,a=Q[n],A[n]; stem=[];opts=[]
    for t,_,_ in q['lines']:
        m=re.match(r'^([A-E])\. (.*)',t)
        if m and 'ABCDE'[len(opts)]==m[1]: opts.append([m[2]])
        elif opts: opts[-1].append(t)
        else: stem.append(t)
    ex=[];wn=[];wr=[];tp=[];nt=[];mode='ex'
    for t,c,sp in a['lines']:
        if t.startswith('Why not the others:'): mode='wn'; t=t[len('Why not the others:'):].strip()
        elif t.startswith('Topic:'): mode='tp'; t=t[6:].strip()
        elif c==0x9a5b00: mode='wr'
        elif c==0x666666: mode='nt'
        dict(ex=ex,wn=wn,wr=wr,tp=tp,nt=nt)[mode].append(t)
    r=dict(n=n,code=q['code'],head=q['head'],rot=q['rot'],qp=q['page'],qy=[q['y0'],q['y1']],q2=q.get('p2'),stem=J(stem),opts=[J(o) for o in opts],ans='ABCDE'.index(a['ans']),anst=a['anst'],ap=a['page'],ay=[a['y0'],a['y1']],a2=a.get('p2'),ex=J(ex),wn=J(wn),warn=J(wr),topic=J(tp),nt=J(nt),grp=q['grp'])
    if len(opts)!=5: print('OPTS',n,len(opts))
    if r['opts'][r['ans']]!=r['anst']: print('ANSMISMATCH',n,r['opts'][r['ans']],'|',r['anst'])
    if not(r['ex'] and r['wn'] and r['topic'] and r['nt']): print('MISSING',n,{k:bool(r[k]) for k in('ex','wn','topic','nt')})
    out.append(r)
json.dump(out,open('items.json','w'),ensure_ascii=False,indent=0)
print(len(out),sum(len(set(x[0] for x in r['rot'])) for r in out),'warn',sum(bool(r['warn']) for r in out))
for r in out:
    f=[]
    if '(' in r['stem'] or '—' in r['stem']: f.append('S:'+r['stem'])
    o=[('*' if i==r['ans'] else '')+x for i,x in enumerate(r['opts'])]
    c=r['opts'][r['ans']]; mx=max(len(x) for i,x in enumerate(r['opts']) if i!=r['ans'])
    if any(re.search(r'[()]| / | — |;|e\.g\.',x) for x in r['opts']) or (len(c)>mx*1.35 and len(c)-mx>8): f.append('O:'+' | '.join(o))
    if f: print(r['n'],*f,sep='  ')
