# pm.py: เติม MCQ แบบสั้น (Ped 31 ธ.ค. 2026) — อ้างข้อด้วยลำดับใน prefix (เริ่ม 0)
# อ่าน:  python3 kit78/pm.py /home/claude/ped.json 'MDCU78|RoA|' 0 8
# เขียน: import pm; pm.gen('/home/claude/ped.json','data_ped','78A_01','MDCU78|RoA|',{0:dict(y='…<b>…</b>…',s='…<b>…</b>…',o='…',m='ต่อท้ายช่วยจำ',v={1:'เหตุผล'}),…})
#   s เป็น str หรือ list · m ต่อท้ายของเดิม (ขึ้น ' · ' ให้เอง) · v ให้เติมช้อยเดียวเป็นเหตุผลที่อ่านได้ความ ห้ามคำสั้น ๆ แบบ "ทันที"
import json,re,sys,subprocess,os
RT='/home/claude/ac-mdcu'
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s)).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
n=lambda s:len(re.sub('<[^>]+>','',s).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&'))
def need(q):
  c=n(q['interp'])+n(q['why'])+sum(n(x) for x in q['wrong'].values())+n(q['trap'])+sum(n(x) for x in q['summary'])
  return 2341-c,200-n(q['opinion']),60-n(q['mnemonic']),340-sum(n(x) for x in q['variants'])
def show(D,pre,a,b):
  A=json.load(open(D));K=[k for k in A if k.startswith(pre)]
  for i in range(a,min(a+b,len(K))):
    q=A[K[i]];C,O,M,V=need(q);print(f"\n@{i} {K[i].split('|')[-1]} C{C}"+(f' O{O}' if O>0 else '')+(f' M{M}' if M>0 else '')+(f' V{V}' if V>0 else '')+(' img' if q.get('img') else ''))
    print('S:',T(q['stem'])[:300],'|',' / '.join(('*' if j==q['ans'] else '')+'ABCDEFGH'[j]+' '+T(o)[:55] for j,o in enumerate(q['opts'])))
    print('Y:',T(q['why'])[:330]);print('s:',' / '.join(T(x)[:62] for x in q['summary']))
    print('W:',' ¦ '.join(str(j)+' '+T(x)[:95] for j,x in q['wrong'].items()))
    if O>0:print('O:','…'+T(q['opinion'])[-70:])
    if M>0:print('M:',T(q['mnemonic']))
    if V>0:print('V:',' ¦ '.join(f'{j}:'+T(x)[-75:] for j,x in sorted(enumerate(q['variants']),key=lambda z:len(T(z[1])))[:2]))
def gen(D,slug,st,pre,O):
  A=json.load(open(D));K=[k for k in A if k.startswith(pre)];P={}
  for i,e in O.items():
    k=K[i];q=A[k];C,Q,M,V=need(q);r={}
    if 'y' in e:r['y']=e['y']
    if 's' in e:r['s']=[e['s']] if isinstance(e['s'],str) else e['s']
    if e.get('o'):r['o']=e['o']
    if e.get('m'):r['m']=q['mnemonic'].rstrip()+' · '+e['m']
    if e.get('v'):r['v']={str(a):b for a,b in e['v'].items()}
    for f in('x','R','t','w','i'):
      if f in e:r[f]=e[f]
    P[k]=r;ad=n(e.get('y',''))+1+sum(n(x) for x in r.get('s',[]))+n(e.get('t',''))
    m=[]
    if ad<C:m.append(f'core ขาด {C-ad}')
    if ad-C>680:m.append('ยาวเกิน')
    if Q>0 and n(e.get('o',''))+1<Q:m.append(f"o ขาด {Q-n(e.get('o',''))-1}")
    if M>0 and n(e.get('m',''))+3<M:m.append(f"m ขาด {M-n(e.get('m',''))-3}")
    if V>0 and sum(n(x)+1 for x in e.get('v',{}).values())<V:m.append(f"v ขาด {V-sum(n(x)+1 for x in e.get('v',{}).values())}")
    if any(n(x)<12 for x in e.get('v',{}).values()) and V>14:m.append('v สั้น/ลอย')
    if m:print(f'@{i}',' · '.join(m))
  from numword import P as NW
  for k,r in P.items():
    s=T(json.dumps(r,ensure_ascii=False));o=T(json.dumps(A[k],ensure_ascii=False))
    x=[d for d in re.findall(r'(?<![A-Za-z\d.])\d+(?:[.,]\d+)?',re.sub(r'(?<=: ).{0,0}','',T(json.dumps({a:b for a,b in r.items() if a not in('m','v','x')},ensure_ascii=False)))) if d not in re.findall(r'\d+(?:[.,]\d+)?',o)]
    x+=[s[max(0,z.start()-15):z.end()+8] for z in NW.finditer(s)]
    if x:print('เลข',f'@{K.index(k)}',x)
  L=[f"K=''",'P='+json.dumps(P,ensure_ascii=False,indent=0),"import json;json.dump(P,open('/tmp/add.json','w'),ensure_ascii=False)",'']
  open(f'{RT}/kit78/src_len/{st}.py','w').write('\n'.join(L))
  print(len(P),subprocess.run(['bash','kit78/runl.sh',D,slug,st],cwd=RT,capture_output=True,text=True).stdout[-1500:])
if __name__=='__main__':show(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
