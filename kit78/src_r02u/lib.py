# Unit round แท็บ MEQ ของ OB-GYN จากไฟล์ R02 (1 หัวข้อ = 1 เคส) · B(...) = โจทย์ · E(...) = เฉลย → parts/r02u/<หัวข้อ>_<a|b|…>.json · ประกอบด้วย parts/asm_r02u.py
import json,os,re,subprocess
R='/home/claude/ac-mdcu/'
if not os.path.abspath(__file__).startswith(R):R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
P=lambda x:re.sub('<[^>]+>','',x).replace('&lt;','<').replace('&gt;','>')
PDF={'A':'/mnt/user-data/uploads/R02_01_2_MEQs_Case_by_PG_EXE.pdf','B':'/mnt/user-data/uploads/R02_Key_ไฟล_ดำ_MEQ__2024_vers_.pdf'}
class U:
  def __init__(s,topic,part):
    s.t,s.p=topic,part;s.q=[];s.pl={r['n']:r for r in json.load(open(R+f'parts/r02u/plan/{topic}.json'))['rows']}
  def B(s,n,tags,stem,opts,ans,notes,kimg,**kw):
    """n = เลขข้อในแผน · notes = '<b>ไฟล์ A หน้า 7:</b> คัดข้อความ … <br><b>ไฟล์ B หน้า 10:</b> …' (ข้อนอกไฟล์: ต่อท้าย <br><b>เกินไฟล์:</b> …) · kimg = ['r02a07','r02b10'] หรือ C(...) · รูปโจทย์ img='ชื่อ' + imgNote"""
    assert n in s.pl,f'ไม่มีข้อ {n} ในแผน';assert len(opts)==5 and 0<=ans<5 and 1<=len(tags)<=4,n
    r=s.pl[n];s.q.append(dict(n=n,stem=stem,opts=opts,ans=ans,tags=tags,notes=notes,kimg=kimg,src=f"R02 เคส {s.t} · ไฟล์ {r['pg']}"+(' · เกินไฟล์บางส่วน' if r.get('out') else ''),**kw))
  def E(s,**kw):s.q[-1].update(kw)
  def save(s):
    f=R+f'parts/r02u/{s.t}_{s.p}.json';s.q.sort(key=lambda q:q['n']);json.dump(s.q,open(f,'w'),ensure_ascii=False,indent=1)
    TG=set(re.findall(r'^- \*\*(.+?)\*\*',open(R+'data_obgyn/TAGS_VOCAB.md').read(),re.M))
    K=lambda q:f"R02.{s.t}|U|{q['n']}";d={K(q):q for q in s.q};F=('interp','why','wrong','trap','summary','opinion','variants','mnemonic','guide')
    t=f'/tmp/dump_u{s.t}{s.p}.json';json.dump(d,open(t,'w'),ensure_ascii=False);z=f'/tmp/patch_data_obgyn_u{s.t}{s.p}.json';json.dump({k:{f:q[f] for f in F if f in q} for k,q in d.items()},open(z,'w'),ensure_ascii=False)
    print(f'หัวข้อ {s.t} ชุด {s.p} · {len(s.q)} ข้อ');cnt=[0]*5
    for k,q in d.items():
      e=[];cnt[q['ans']]+=1
      e+=['❌ tag '+x for x in q['tags'] if x not in TG]
      if len(set(q['opts']))<5:e.append('❌ ช้อยซ้ำ')
      if re.search('[ก-๙]',q['stem']+' '.join(q['opts'])):e.append('❌ โจทย์/ช้อยต้องเป็นอังกฤษ')
      if any(re.search(r'[()/]|e\.g\.| — ',o) and not re.search(r'\d\s*/\s*\d|mg/|g/|/h|/min|/dL|/kg|mL/|C/S|BP',o) for o in q['opts']):e.append('ช้อยมีวงเล็บหรือ /')
      if re.search(r'lectur|slide|handout|the file|the notes?\b|as taught|according to the (?:class|notes)',q['stem'],re.I):e.append('❌ โจทย์อ้างแหล่ง')
      L=[len(o) for o in q['opts']];o=[x for i,x in enumerate(L) if i!=q['ans']]
      if L[q['ans']]>max(o)*1.3 and L[q['ans']]-max(o)>6:e.append('❌ ช้อยถูกยาวโดดเด่น')
      tx=P(json.dumps({f:q.get(f) for f in F if f!='guide'},ensure_ascii=False));m=re.findall(r'.{6}(?:[ก-๙][A-Za-z]|[A-Za-z][ก-๙]).{6}',tx)
      if m:e.append('ไทยติดอังกฤษ '+str(m[:4]))
      if not q['kimg']:e.append('❌ ไม่มี kimg')
      if len(P(q['notes']))<30:e.append('❌ notes สั้น')
      for im in q['kimg']+([q['img']] if isinstance(q.get('img'),str) else q.get('img') or []):
        if not any(os.path.exists(R+f'img/{im}.{x}') for x in('jpg','png')):e.append('❌ ไม่มีรูป '+im)
      if e:print(k,'·',' · '.join(e))
    print('คำตอบกระจาย A–E',cnt)
    S=[q['stem'] for q in s.q];dup=[q['n'] for q in s.q if S.count(q['stem'])>1]
    if dup:print('❌ โจทย์ซ้ำ',dup)
    print(subprocess.run(['bash','kit78/chk.sh',t,z],cwd=R,capture_output=True,text=True).stdout.strip())
def C(f,page,name,y0=0,y1=1,x0=0,x1=1,dpi=130):
  """ครอปส่วนของหน้าไฟล์ f ('A'|'B') → img/r02u_<name>.jpg คืน [ชื่อ] · สัดส่วน 0–1"""
  from PIL import Image
  t=f'/tmp/cr_{name}';subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(page),'-l',str(page),'-png','-singlefile',PDF[f],t],check=True)
  im=Image.open(t+'.png').convert('RGB');w,h=im.size;n='r02u_'+name;im.crop((int(w*x0),int(h*y0),int(w*x1),int(h*y1))).save(R+f'img/{n}.jpg',quality=80);os.remove(t+'.png');return [n]
