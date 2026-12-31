# ข้อซ้ำข้ามชุดของ MEQ/OSCE: จัดกลุ่มด้วยคำตอบ (ans) ที่เหมือนกัน · python3 kit78/dst.py <dump_st.json> [เริ่ม] → แสดงข้อที่มีต้นฉบับในไฟล์เติมแล้ว (dup) และข้อที่ต้องเขียนเอง (own)
# gen(ไฟล์ออก,[ลำดับ…],{ลำดับ:{o,m,v,s,y,src}}) คัด y+s จากต้นฉบับที่เขียนแล้ว แล้วเติม o/m/v ของข้อนั้นเอง
import json,re,sys,glob,os
H=re.compile('<[^>]+>');T0=lambda s:re.sub(r'\s+',' ',H.sub('',s if isinstance(s,str) else json.dumps(s or '',ensure_ascii=False))).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
A=json.load(open(os.environ.get('ST','/home/claude/st.json')));K=list(A);S=lambda x:sum(len(T0(i)) for i in x)
core=lambda q:S([q['interp'],q['why'],q['trap']]+q['wrong']+q['summary'])
def subs(q):
  return [z for p in q.get('parts') or [] for z in (p.get('qs') or p.get('subs') or [p])]
def sig(q):
  w=set()
  for z in subs(q):w|=set(re.findall(r'[A-Za-z][A-Za-z\-]{3,}',T0(z.get('ans') or '').lower()))
  return w
SG=[sig(A[k]) for k in K]
def fills():
  D={}
  for f in sorted(glob.glob(os.environ.get('SD','/tmp/s')+'/*.txt')):
    for k,v in eval('{'+open(f).read()+'}').items():D[int(k)]=v
  return D
def cands(i,D):
  r=[]
  for j in D:
    if j==i or not SG[i] or not SG[j]:continue
    u=len(SG[i]&SG[j])/len(SG[i]|SG[j])
    if u>=.55:r.append((round(u,2),j))
  return sorted(r,reverse=True)[:4]
def need(q):
  o,m,v=len(T0(q['opinion'])),len(T0(q['mnemonic'])),S(q['variants']);return 200-o,60-m,340-v
def gen(out,ids,ov):
  D=fills();L=[]
  for i in ids:
    q=A[K[i]];e=ov.get(i,{});c=[e['src']] if 'src' in e else [j for _,j in cands(i,D) if D[j].get('y')];a={}
    if 'Y' in e and 'S' in e:c=[]
    if not c and not('Y' in e and 'S' in e):print('ไม่มีต้นฉบับ',i);continue
    d=D[c[0]] if c else {};a['y']=(e['Y'] if 'Y' in e else d['y']+' '+e.get('y','')).strip();a['s']=(e['S'] if 'S' in e else list(d.get('s',[])))+e.get('s',[])
    for o1,n1 in e.get('rep',[]):
      if o1 not in a['y']+''.join(a['s']):print(f'@{i} ไม่พบ',o1)
      a['y']=a['y'].replace(o1,n1);a['s']=[z.replace(o1,n1) for z in a['s']]
    if 'm+' in e:e['m']=(q['mnemonic'] if isinstance(q['mnemonic'],str) else ''.join(q['mnemonic']))+e['m+']
    t=core(q)+S([a['y']]+a['s'])
    if t<2350:print(f'@{i} ยังขาด {2350-t} (src {c[:1]})')
    if t>3040:print(f'@{i} เกิน {t}')
    for f in('o','m','v','x'):
      if f in e:a[f]=e[f]
    no,nm,nv=need(q)
    if no>0 and len(T0(a.get('o','')))<no+3:print(f'@{i} O ขาด {no}')
    if nm>0 and len(T0(a.get('m','')))<62:print(f'@{i} M ขาด')
    if nv>0 and S(a.get('v',{}).values())<nv+3:print(f'@{i} V ขาด {nv}')
    L.append(repr(str(i))+':'+json.dumps(a,ensure_ascii=False)+',')
  open(out,'w').write('\n'.join(L)+'\n');print(len(L),'ข้อ')
if __name__=='__main__':
  D=fills();a=int(sys.argv[2]) if len(sys.argv)>2 else 0;own=[]
  for i in range(a,len(K)):
    if i in D:continue
    c=cands(i,D)
    if c:print(f'@{i} {K[i][4:]} ← {c} ขาด {2341-core(A[K[i]])}')
    else:own.append(i)
  # ในกลุ่มที่ยังไม่มีต้นฉบับ หาตัวซ้ำกันเอง
  g=[];
  for i in own:
    for h in g:
      if SG[i] and SG[h[0]] and len(SG[i]&SG[h[0]])/len(SG[i]|SG[h[0]])>=.55:h.append(i);break
    else:g.append([i])
  print('own กลุ่ม',len(g),g)
