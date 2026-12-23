import re,json,sys,os
Y=sys.argv[1]; os.chdir(Y); sys.path.insert(0,'..')
import importlib; P=importlib.import_module('parse'); LN=P.LN
Qh=re.compile(r'^(\d+)\. (SI'+Y+r'F?-G\d+-\d+) · rotate (.*)$')
Q={};A={};cur=None;grp='';sec='q'
tx=lambda l:''.join(s for s,c,f in l[4])
pend=None
for l in LN:
    t=re.sub(r'\s+',' ',tx(l)).strip(); pg=l[0]
    if re.match(r'^(G\d+|Answer key — G\d+)\b',t) and any('Bold' in f and c==0x8a3b5c for s,c,f in l[4]):
        grp=t; cur=None; pend=None; sec='a' if t.startswith('Answer') else 'q'; continue
    m=Qh.match(t)
    if m:
        n=int(m[1]); cur=Q[n]=dict(n=n,code=m[2],head=t.replace('→ answer','').replace('→','').strip(),page=pg,y0=l[1],y1=l[2],lines=[],grp=grp,hd=('answer' not in t)); mode='q'; continue
    if sec=='a' and pend is None:
        m=re.match(r'^(\d+)\. ([A-E])\. (.*)$',t)
        if m and int(m[1])==len(A)+1:
            n=int(m[1]); cur=A[n]=dict(n=n,ans=m[2],anst=m[3],page=pg,y0=l[1],y1=l[2],lines=[]); mode='a'
            if '←' in t: cur['anst']=re.sub(r' ?← ?(back)?$','',m[3])
            else: pend=cur
            continue
    if cur is None:
        if pg>1: print('SKIP',pg,t[:90])
        continue
    if pg!=cur['page']: cur.setdefault('p2',[pg,l[1],l[2]]); cur['p2'][2]=l[2]
    else: cur['y1']=max(cur['y1'],l[2])
    if pend is not None:
        cur['anst']+=' '+re.sub(r' ?← back$','',t)
        if '←' in t: pend=None
        continue
    if mode=='q' and cur.get('hd'):
        cur['head']+=' '+t.replace('→ answer','').strip()
        if 'answer' in t: cur['hd']=False
        continue
    if t=='answer': continue
    cur['lines'].append((t,l[4][-1][1],[(s,c,f) for s,c,f in l[4]]))
TH='[\u0e00-\u0e7f]'
J=lambda a:re.sub('('+TH+')\x00(?='+TH+')',r'\1',re.sub(r'(\w)-\x00(?=\w)',r'\1-','\x00'.join(a))).replace('\x00',' ').strip()
out=[]
print('Q',len(Q),'A',len(A),'missing',set(Q)^set(A))
for n in sorted(Q):
    q,a=Q[n],A[n]; stem=[];opts=[]
    for t,_,_ in q['lines']:
        m=re.match(r'^([A-F])\. (.*)',t)
        if m and 'ABCDEF'[len(opts)]==m[1]: opts.append([m[2]])
        elif opts: opts[-1].append(t)
        else: stem.append(t)
    ex=[];wn=[];wr=[];tp=[];nt=[];mode='ex'
    for t,c,sp in a['lines']:
        if t.startswith('Why not the others:'): mode='wn'; t=t[19:].strip()
        elif t.startswith('Topic:'): mode='tp'; t=t[6:].strip()
        elif c==0x9a5b00: mode='wr'
        elif c==0x666666: mode='nt'
        dict(ex=ex,wn=wn,wr=wr,tp=tp,nt=nt)[mode].append(t)
    r=dict(n=n,code=q['code'],head=q['head'],qp=q['page'],qy=[q['y0'],q['y1']],q2=q.get('p2'),stem=J(stem),opts=[J(o) for o in opts],ans='ABCDEF'.index(a['ans']),anst=J([a['anst']]),ap=a['page'],ay=[a['y0'],a['y1']],a2=a.get('p2'),ex=J(ex),wn=J(wn),warn=J(wr),topic=J(tp),nt=J(nt),grp=q['grp'])
    if len(opts)!=5: print('OPTS',n,len(opts),r['opts'])
    if r['ans']>=len(opts) or r['opts'][r['ans']]!=r['anst']: print('ANSMISMATCH',n,r['opts'][r['ans']] if r['ans']<len(opts) else None,'|',r['anst'])
    miss=[k for k in('ex','wn','topic') if not r[k]]
    if miss: print('MISSING',n,miss)
    out.append(r)
json.dump(out,open('items.json','w'),ensure_ascii=False,indent=0)
print(Y,len(out),'warn',sum(bool(r['warn']) for r in out),'nt',sum(bool(r['nt']) for r in out),'q2',sum(bool(r['q2']) for r in out),'a2',sum(bool(r['a2']) for r in out))
import collections
print(collections.Counter(re.sub(r'\d+','N',re.sub(r'\d{3}(-\d{3})?','R',re.split('Repeat|≈',r['head'])[0].split('rotate')[1])).strip() for r in out).most_common(40))
