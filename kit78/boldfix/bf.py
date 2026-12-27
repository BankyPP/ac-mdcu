#!/usr/bin/env python3
"""เติม/แก้ตัวหนาในเฉลย MCQ ข้อสอบเก่า โดยไม่แตะเนื้อหาแม้ตัวอักษรเดียว (ผู้ใช้สั่ง 26 ธ.ค. 2026 "เช็คและแก้เรื่องตัว bold ในเฉลย ทวทว")
  python3 bf.py split <dump.json> <workdir> <จำนวนข้อต่อชุด> [prefix set …]  → <workdir>/bNN.view.txt + bNN.keys.json
  python3 bf.py chk   <dump.json> <workdir>/bNN.spec.txt …                   → ตรวจ spec (subagent ใช้)
  python3 bf.py apply <dump.json> <slug> <workdir>/bNN.spec.txt …            → เขียนกลับลง parts/explain/<slug>/ (ตัวหลักใช้)
  python3 bf.py scan  <dump.json> [prefix …]                                  → นับบรรทัดที่ตัวหนายังไม่ผ่าน
วิธีเลือกวลี: BRIEF_BOLD.md"""
import json,re,sys,os,glob,html,math
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COMB='ะัาำิีึืฺุู็่้๊๋์ํ๎ๅ'
TAG=re.compile(r'<(/?)(b|strong|i|u|br|sup|sub|small|span|em)\b[^>]*>',re.I)
def parse(raw):
  """→ units[(ตัวอักษรที่เห็น, raw)] (raw ของแท็กอื่นเกาะเป็นตัวว่าง), ช่วงตัวหนาเดิม"""
  u=[];b=[];op=None;i=0
  while i<len(raw):
    m=TAG.match(raw,i)
    if m:
      if m[2].lower() in('b','strong'):
        if not m[1]:op=len(u) if op is None else op
        elif op is not None:
          if len(u)>op:b.append([op,len(u)])
          op=None
      else:u.append(('\n' if m[2].lower()=='br' else '',m[0]))
      i=m.end();continue
    m=re.compile(r'&(#\d+|#x[0-9a-fA-F]+|[a-zA-Z]+);').match(raw,i)
    if m:
      c=html.unescape(m[0]);u.append(('' if c in'\u200b\u200c\u200d\u2060' else ' ' if c=='\xa0' else c,m[0]));i=m.end();continue
    c=raw[i];u.append(('' if c in'\u200b\u200c\u200d\u2060' else c,c));i+=1
  if op is not None and len(u)>op:b.append([op,len(u)])
  mb=[]
  for x in b:
    if mb and ''.join(c for c,_ in u[mb[-1][1]:x[0]])=='':mb[-1][1]=x[1]
    else:mb.append(x)
  return u,mb
def plain(u):
  s='';mp=[]
  for k,(c,_) in enumerate(u):
    for ch in c:s+=ch;mp.append(k)
  return s,mp
def bolds(raw):
  u,b=parse(raw);s,mp=plain(u);out=[]
  for x,y in b:
    p=[j for j,k in enumerate(mp) if x<=k<y]
    if p:out.append((p[0],p[-1]+1))
  return s,out
def render(raw,spans):
  u,_=parse(raw);s,mp=plain(u);st={mp[a] for a,_ in spans};en={mp[z-1] for _,z in spans};r=''
  for k,(_,x) in enumerate(u):
    if k in st:r+='<b>'
    r+=x
    if k in en:r+='</b>'
  return r
strip=lambda r:re.sub(r'</?(?:b|strong)>','',r)
UNIT=re.compile(r'^\s?(?:%|ชม|ชั่วโมง|นาที|วินาที|วัน|สัปดาห์|เดือน|ปี|mg|mcg|g\b|kg|mL|ml\b|L\b|cm|mm|mEq|mmol|mmHg|Gy|U\b|IU|ng|HU|kcal|ข้อ|ครั้ง|เท่า)')
TAIL=re.compile(r'(?:และ|หรือ|ที่|เพราะ|ของ|ใน|กับ|เมื่อ|ถ้า|แต่|ซึ่ง|โดย|จาก|ให้|เป็น|ต้อง|จะ|คือ|เช่น|ยัง|\b(?:the|of|and|or|with|in|to|a|for|by|is))$')
HEAD=re.compile(r'^(?:และ|หรือ|ซึ่ง|แต่|เพราะ(?!ช่อง)|ดังนั้น|จึง|ก็|\b(?:and|or|of|the)\b)')
ONLY=set('ไม่ ไม่ใช่ มี ถ้า ต้อง ห้าม ผิด ถูก เฉพาะ ก่อน หลัง ทันที เสมอ ดังนั้น เท่านั้น อีกราย ราย ผู้ป่วย โรค การ ใช้ ทำ always only never all most first'.split())
try:
  from pythainlp.tokenize import word_tokenize
  def cuts(s):
    c={0};n=0
    for w in word_tokenize(s,engine='newmm'):n+=len(w);c.add(n);[c.add(n-len(w)+len(x)) for x in('เป็น','การ','ความ','ไม่','ผู้') if w.startswith(x)]
    return c
except ImportError:cuts=None
MIN={'i':2,'t':2,'o':1,'m':1}
def judge(code,s,sp):
  """→ (ต้องแก้, เตือน)"""
  e=[];w=[];L=len(s.strip())
  if not sp:return ['ไม่มีตัวหนา'],w
  f=code[0];tot=sum(z-a for a,z in sp)
  if f!='m':
    for a,z in sp:
      p=s[a:z];q=p.strip(' .,:;·—-"“”()')
      if '\n' in p:e.append(f'คร่อมบรรทัด "{p[:30]}"')
      if z<len(s) and s[z] in COMB:e.append(f'จบกลางคำ "{p}"')
      if p and p[0] in COMB:e.append(f'เริ่มกลางคำ "{p}"')
      A=lambda c:c.isascii() and c.isalnum()
      if (z<len(s) and A(p[-1]) and A(s[z])) or (a and A(p[0]) and A(s[a-1])):e.append(f'ตัดกลางคำอังกฤษ/ตัวเลข "{p}"')
      if z<len(s) and p[-1:].isdigit() and (UNIT.match(s[z:]) or re.match(r'[–.,-]\d',s[z:])):e.append(f'ขาดหน่วย "{p}|{s[z:z+8]}"')
      if a and p[0].isdigit() and re.search(r'(?:[<>≤≥=~]\s?|\d[–.,-])$',s[:a]):e.append(f'ขาดเครื่องหมาย/ต้นช่วงตัวเลข "{s[max(0,a-4):a]}|{p}"')
      for o,c in('()','[]','“”'):
        if p.count(o)!=p.count(c):e.append(f'วงเล็บ/คำพูดไม่ครบคู่ "{p[:40]}"')
      if p.count('"')%2:e.append(f'เครื่องหมายคำพูดไม่ครบคู่ "{p[:40]}"')
      if q in ONLY or (len(q)<2 and '"' not in p):e.append(f'คำลอย ๆ "{p}"')
      if TAIL.search(q) and not q.endswith(('เชื้อเป็น','Lp(a','จำเป็น','ไม่เป็น','ปัสสาวะเป็น','กับที่','อยู่กับที่','คงที่','พื้นที่','สถานที่','ตำแหน่งที่','เต็มที่','เฉพาะที่','ทุกเมื่อ','ภายใน','ด้านใน','ข้างใน','ทันที')):e.append(f'ครึ่งวลี (จบด้วยคำเชื่อม) "{p}"')
      if HEAD.search(q):e.append(f'ขึ้นต้นด้วยคำเชื่อม "{p}"')
      n=z-a
      if n>(110 if f=='y' or (f=='s' and L<150) else 80):e.append(f'ยาวเกิน {n} ตัว "{p[:30]}…"')
      if n<=3 and not re.fullmatch(r'[A-Z][A-Za-z0-9+-]{1,2}',q):w.append(f'สั้นมาก "{p}"')
      if cuts and (re.match('[ก-๙]',p[-1:] or ' ') or re.match('[ก-๙]',p[:1] or ' ')):
        c=cuts(s)
        if re.match('[ก-๙]',p[0]) and a not in c or re.match('[ก-๙]',p[-1]) and z not in c:w.append(f'อาจตัดกลางคำไทย "{s[max(0,a-6):a]}[{p}]{s[z:z+6]}"')
    if tot>(.9 if L<=40 else .8 if L<110 else .6)*L and not (f in'sv' and (L<=30 or L<=60 and any(re.match('ห้าม|เลี่ยง|หลีกเลี่ยง|ไม่|งด',s[x:]) for x,_ in sp))):   # bullet สั้นมาก ("5H5T", "ห้ามให้ thrombolytic") หนาทั้งบรรทัดได้
      e.append(f'หนา {round(100*tot/L)}% ของช่อง')
    if 0:e.append(f'หนา {round(100*tot/L)}% ของช่อง')
    need=1 if L<=140 or f in'vo' else 2
    if f=='y':need=max(2,min(6,L//130))
    if len(sp)<need and tot<.25*L:e.append(f'มี {len(sp)} จุด น้อยไป (ช่องยาว {L} ควร ≥{need})')
    cap=max(3,math.ceil(L/55))
    if len(sp)>cap:e.append(f'มี {len(sp)} จุด ถี่ไป (≤{cap})')
    if f in'yst' or f in'ABCDEFGH':
      g=[0]+[z for _,z in sp];h=[a for a,_ in sp]+[len(s)];mx=max(x-y for x,y in zip(h,g))
      if mx>(300 if f=='y' else 220):e.append(f'ช่วงว่างไม่มีตัวหนายาว {mx} ตัว')
  return e,w
def lines(q):
  """[(code, ที่อยู่ field, index, raw)]"""
  o=[]
  for c,f in(('i','interp'),('y','why')):
    if q.get(f):o.append((c,f,None,q[f]))
  for k in sorted(q.get('wrong') or {}):o.append((k,'wrong',k,q['wrong'][k]))
  if q.get('trap'):o.append(('t','trap',None,q['trap']))
  for c,f in(('s','summary'),('v','variants')):
    for n,x in enumerate(q.get(f) or []):
      if isinstance(x,str):o.append((f'{c}{n+1}',f,n,x))
  for c,f in(('o','opinion'),('m','mnemonic')):
    if q.get(f):o.append((c,f,None,q[f]))
  return o
def auto(code,raw):
  s,b=bolds(raw)
  if code[0]=='v' and not b and '→' in s:   # คำตอบหลังลูกศร (สองลูกศรท้าย = โรค → สิ่งที่ทำ)
    ar=[m.end() for m in re.finditer('→',s)][-2:];r=[]
    for n,a in enumerate(ar):
      z=s.index('→',a) if '→' in s[a:] else len(s)
      while a<z and s[a]==' ':a+=1
      m=re.search(r' \(| — | · |; |, แล้ว',s[a:z])
      if m and m.start()>2:z=a+m.start()
      z=a+len(s[a:z].rstrip(' .'))
      if 1<z-a<=60 and not [x for x in judge(code,s,[(a,z)])[0] if 'หนา ' not in x]:r.append((a,z))
      elif n==len(ar)-1:r=[]
    if r and not judge(code,s,r)[0]:return r,True
  if code=='m' and not b:return [(0,len(s))],True
  return b,False
def show(s,b):
  r='';p=0
  for a,z in b:r+=s[p:a]+'«'+s[a:z]+'»';p=z
  return (r+s[p:]).replace('\n',' ⏎ ')
P=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',str(x))))
def split(D,wd,n,pre):
  os.makedirs(wd,exist_ok=True);ks=[k for k in D if not pre or any(k.startswith(p) for p in pre)]
  for b in range(0,len(ks),n):
    nm=f'b{b//n+1:02d}';K=ks[b:b+n];json.dump(K,open(f'{wd}/{nm}.keys.json','w'),ensure_ascii=False);o=[]
    for j,k in enumerate(K,1):
      q=D[k];o.append(f'\n#{j} {k}\nQ: {P(q["stem"])[:420]}\n   '+' | '.join('ABCDEFGH'[i]+('*' if i==q['ans'] else '')+' '+P(x)[:70] for i,x in enumerate(q.get('opts') or [])))
      for c,f,i,raw in lines(q):
        s,_=bolds(raw);sp,_=auto(c,raw);e,_=judge(c,s,sp)
        o.append((('!' if not sp else '⚠') if e else ' ')+f'{c}: '+show(s,sp)+(f'   ⟦{"; ".join(e)}⟧' if e and sp else ''))
    open(f'{wd}/{nm}.view.txt','w').write('\n'.join(o)+'\n')
    print(nm,len(K),K[0],'…',K[-1],os.path.getsize(f'{wd}/{nm}.view.txt'))
def read(D,p):
  """spec → {key:{code:[วลี]}}"""
  K=json.load(open(p.replace('.spec.txt','.keys.json')));o={};er=[];cur=None
  for ln,l in enumerate(open(p),1):
    l=l.rstrip('\n')
    if not l.strip():continue
    m=re.match(r'#(\d+)\b',l)
    if m:cur=K[int(m[1])-1];o.setdefault(cur,{});continue
    m=re.match(r'\s*([iytomA-H]|[sv]\d+): ?(.*)$',l)
    if not m or cur is None:er.append(f'บรรทัด {ln} อ่านไม่ออก: {l[:60]}');continue
    o[cur][m[1]]=[x.strip() for x in m[2].split('¦') if x.strip()]
  return K,o,er
def resolve(D,K,o):
  """→ {key:{(field,idx):raw ใหม่}}, ข้อผิด, เตือน"""
  out={};E=[];W=[]
  for j,k in enumerate(K,1):
    q=D[k];sp=o.get(k,{});Ls=lines(q);cd={c for c,*_ in Ls}
    for c in sp:
      if c not in cd:E.append(f'#{j} ไม่มีช่อง {c}')
    for c,f,i,raw in Ls:
      s,_=bolds(raw);n=re.sub(r'\n',' ',s)
      if c in sp:
        b=[];pos=0
        for ph in sp[c]:
          ph=ph.replace('«','').replace('»','')
          a=n.find(ph,pos)
          if a<0:a=n.find(ph)
          if a<0 or not ph:E.append(f'#{j} {c}: ไม่พบวลีตรงตัว "{ph[:60]}"');continue
          b.append((a,a+len(ph)));pos=a+len(ph)
        b.sort()
        for x,y in zip(b,b[1:]):
          if y[0]<x[1]:E.append(f'#{j} {c}: วลีทับกัน')
        if any(y[0]<x[1] for x,y in zip(b,b[1:])):continue
      else:b,_=auto(c,raw)
      e,w=judge(c,s,b)
      E+=[f'#{j} {c}: {x}' for x in e];W+=[f'#{j} {c}: {x}' for x in w if c in sp]
      if b:
        r=render(raw,b)
        assert strip(r)==strip(raw),(k,c)
        if r!=raw:out.setdefault(k,{})[(f,i)]=r
  return out,E,W
def chk(D,ps):
  bad=0
  for p in ps:
    K,o,er=read(D,p);_,E,W=resolve(D,K,o);E=er+E;bad+=len(E)
    print(f'== {os.path.basename(p)}: ทำแล้ว {len(o)}/{len(K)} ข้อ · ต้องแก้ {len(E)} · เตือน {len(W)}')
    done=max([K.index(k)+1 for k in o] or [0])
    for x in [x for x in E if not re.match(r'#(\d+)',x) or int(re.match(r'#(\d+)',x)[1])<=done][:60]:print('  ✗',x)
    for x in W[:40]:print('  ?',x)
  print('SPEC OK' if not bad else f'เหลือ {bad} จุด (รวมข้อที่ยังไม่ทำ)');return bad
def apply(D,slug,ps):
  pd=f'{R}/parts/explain/{slug}';files=sorted(glob.glob(pd+'/*.json'));J={f:json.load(open(f)) for f in files};fmt={f:open(f).read() for f in files};own={}
  for f in files:
    for k,v in J[f].items():
      for x in v:own[(k,x)]=f
  LT=re.compile(r"<(?!/?(?:b|i|u|br|sup|sub|small)\b)");esc=lambda s:LT.sub('&lt;',s)
  allk={k for k,_ in own};oc={};form={}
  for k,q in D.items():
    b=f"{q['set']}|{q.get('ro') or ''}|{q['orig']}";bp=f"{b}@p{q.get('page')}";n=oc[bp]=oc.get(bp,0)+1
    form[k]=next((x for x in(f'{bp}#{n}',bp,b) if x in allk),k)
  NM=lambda x:html.unescape(strip(x))   # < กับ &lt; ถือว่าเหมือนกัน (27 ธ.ค. 2026: เคยเทียบไม่ตรงตอนรันซ้ำ แล้วตัวหนาบรรทัดอื่นในช่องหาย)
  new={};dirty=set();n1=n2=0
  for p in ps:
    K,o,er=read(D,p);out,E,_=resolve(D,K,o)
    if er+E:sys.exit(f'{p}: ยังไม่ผ่าน chk ({len(er+E)} จุด)')
    for k,ch in out.items():
      kk=form[k]
      for (f,i),r in ch.items():
        g=own.get((kk,f));cur=J[g][kk][f] if g else None
        tgt=cur if i is None else cur[i] if cur is not None else None
        if g and NM(tgt)==NM(D[k][f] if i is None else D[k][f][i]):
          if i is None:J[g][kk][f]=r
          else:J[g][kk][f][i]=r
          dirty.add(g);n1+=1
        else:
          v=new.setdefault(kk,{})
          if i is None:v[f]=r
          else:v.setdefault(f,json.loads(json.dumps(D[k][f])))[i]=r
          n2+=1
  for g in dirty:
    t=fmt[g];ind=None
    m=re.match(r'\{\n( *)"',t)
    if m:ind=len(m[1])
    sep=None if ind is not None or '": ' in t[:4000] else(',',':')
    open(g,'w').write(json.dumps(J[g],ensure_ascii=False,indent=ind,separators=sep)+('\n' if t.endswith('\n') else ''))
  if new:
    g=f'{pd}/zy_bold.json';old=json.load(open(g)) if os.path.exists(g) else {}
    for k,v in new.items():old.setdefault(k,{}).update(v)
    os.makedirs(pd,exist_ok=True);    open(g,'w').write(json.dumps(old,ensure_ascii=False,indent=0))
  print(f'แก้ในแพตช์เดิม {n1} ช่อง ({len(dirty)} ไฟล์) · ลง zy_bold.json {n2} ช่อง')
def scan(D,pre):
  n=b=0;kb=set()
  for k,q in D.items():
    if pre and not any(k.startswith(p) for p in pre):continue
    for c,f,i,raw in lines(q):
      s,sp=bolds(raw);n+=1;e,_=judge(c,s,sp)
      if e:b+=1;kb.add(k)
  print(f'บรรทัด {n} · ไม่ผ่าน {b} · ใน {len(kb)} ข้อ')
if __name__=='__main__':
  a=sys.argv;D=json.load(open(a[2]))
  if a[1]=='split':split(D,a[3],int(a[4]),a[5:])
  elif a[1]=='chk':sys.exit(1 if chk(D,a[3:]) else 0)
  elif a[1]=='apply':apply(D,a[3],a[4:])
  elif a[1]=='scan':scan(D,a[3:])
