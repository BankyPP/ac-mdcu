import json,re,glob,os
A=json.load(open('/home/claude/si.json'))
def load(skip=None):
  D={}
  for f in sorted(glob.glob('/home/claude/ac-mdcu/kit78/src_len/SI*.py')):
    if skip and f.endswith("/"+skip+".py"):continue
    s=open(f).read();i=s.index('import json;');ns={};exec(s[:i],ns)
    for k,v in ns['P'].items():D[ns['K']+k]=v
  return D
import sys,collections
H=re.compile('<[^>]+>');n=lambda s:len(H.sub('',s).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&'))
def core(q):return n(q['interp'])+n(q['why'])+sum(n(x) for x in q['wrong'].values())+n(q['trap'])+sum(n(x) for x in q['summary'])
def srcs(D,k):
  # best done source by equal summary bullets
  c=collections.Counter();S=set(A[k]['summary'])
  for d in D:
    m=len(S&set(A[d]['summary']))
    if m>=5:c[d]=m*10+(A[d]['variants']==A[k]['variants'])*3+(A[d]['mnemonic']==A[k]['mnemonic'])*2+(A[d]['why'][:80]==A[k]['why'][:80])
  return c.most_common(1)[0][0] if c else None
def mk(D,k,d):
  a={f:x for f,x in D[d].items() if f in('y','s','t','i')};q=A[k]
  if q['mnemonic']==A[d]['mnemonic'] and 'm' in D[d]:a['m']=D[d]['m']
  if 'v' in D[d]:
    v={i:t for i,t in D[d]['v'].items() if q['variants'][int(i)]==A[d]['variants'][int(i)]}
    if v:a['v']=v
  add=sum(n(a.get(f,''))+1 for f in('y','t','i') if f in a)+sum(n(x) for x in a.get('s',[]))
  L=2341-core(q)-add
  need={}
  if L>0:need['core']=L
  if core(q)+add>3052:need['OVER']=core(q)+add-3052
  if n(q['opinion'])<200 and 'o' not in a:need['O']=200-n(q['opinion'])
  if n(a.get('m',q['mnemonic']))<60:need['M']=60-n(a.get('m',q['mnemonic']))
  vs=sum(n(x) for x in q['variants'])+sum(n(x)+1 for x in a.get('v',{}).values())
  if vs<340:need['V']=340-vs
  return a,need
if __name__=='__main__':
  D=load();pre=sys.argv[1];lim=int(sys.argv[2]) if len(sys.argv)>2 else 999;c=0
  for k in A:
    if k in D or not k.startswith(pre):continue
    d=srcs(D,k)
    if not d:continue
    a,need=mk(D,k,d);c+=1
    if c>lim:break
    q=A[k];t=' '.join(a.get(f,'') for f in('y','t'))+' '.join(a.get('s',[]))
    w='⚠'+','.join(re.findall('(?:ข้อ|ช้อย) [A-E]',H.sub('',t))) if re.search('(?:ข้อ|ช้อย) [A-E]',H.sub('',t)) else ''
    st=H.sub('',q['stem']);sd=H.sub('',A[d]['stem'])
    print(f"## {k} ← {d} need {need} {w}\nS: {st[:260]}"+('' if st[:60]==sd[:60] else f"\n  src: {sd[:130]}")+f"\nans {'ABCDE'[q['ans']]} {H.sub('',q['opts'][q['ans']])[:60]} | src {H.sub('',A[d]['opts'][A[d]['ans']])[:50]}"+(f"\nO…{H.sub('',q['opinion'])[-120:]}" if 'O' in need else '')+(f"\nM {H.sub('',q['mnemonic'])}" if 'M' in need else '')+(("\nV "+' ¦ '.join(f"{i} "+H.sub('',x)+(' +['+a['v'][str(i)]+']' if str(i) in a.get('v',{}) else '') for i,x in enumerate(q['variants']))) if 'V' in need else '')+(("\n➕ "+H.sub('',t)[:700]) if st[:60]!=sd[:60] or H.sub('',q['opts'][q['ans']])[:50]!=H.sub('',A[d]['opts'][A[d]['ans']])[:50] or 'core' in need else ''))
  print(c)
def gen(setname,pre,ov,only=None,skip=()):
  D=load(setname);out=[];cnt=0
  own=set(re.findall(r"^'([^']+)':\{",open(f'/tmp/p/{setname}_1.txt').read(),re.M)) if os.path.exists(f'/tmp/p/{setname}_1.txt') else set()  # ข้อที่เขียนเองห้ามทับ
  for k in A:
    if k in D or not k.startswith(pre):continue
    s=k[len(pre):]
    if s in own or s in skip or (only and s not in only):continue
    d=srcs(D,k)
    if not d:continue
    a,need=mk(D,k,d)
    for f in('x','R'):
      if f in D[d]:print('NOTE',k,'src has',f,str(D[d][f])[:300])
    for f,t in ov.get(s,{}).items():
      if f[0]=='v':a.setdefault('v',{});b=a['v'].get(f[1],'');a['v'][f[1]]=b if t in b else (b+' '+t).strip()
      elif f=='s':a['s']=a.get('s',[])+[t]
      elif f in('x','R'):a[f]=t
      elif f=='m':a['m']=t if '<b>' in t else a.get('m',A[k]['mnemonic'])+' '+t
      elif t not in a.get(f,''):a[f]=(a.get(f,'')+' '+t).strip()
    out.append(repr(s)+':'+json.dumps(a,ensure_ascii=False)+',');cnt+=1
  open(f'/tmp/p/{setname}_dup.txt','w').write('\n'.join(out));print(cnt,'dup')
