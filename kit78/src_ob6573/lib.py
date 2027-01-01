# ข้อสอบเก่า OB-GYN MDCU65–73 MCQ จากไฟล์ "02.7 MCQs by Year Key" (เริ่ม 1 ม.ค. 2027): B(...) = โจทย์ (→ parts/ob6573/<name>.json) · E(...) = เฉลย (→ parts/explain/data_obgyn/zq<name>.json)
import json,os,re,subprocess
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
NK='ไม่มีเฉลยในไฟล์ (เฉลยโดย Claude)'
RC=lambda x:NK+' — ผู้จดใส่คำตอบไว้: '+x
P=lambda x:re.sub('<[^>]+>','',x).replace('&lt;','<').replace('&gt;','>')
ESC=lambda s:re.sub(r'<(?!/?(?:b|i|u|br|sup|sub)\b)','&lt;',s)
class S:
  def __init__(s,name,st,ro,file,kfile):s.n,s.st,s.ro,s.f,s.k=name,st,ro,file,kfile;s.b=[];s.e={}
  def B(s,orig,page,tp,tg,stem,gray,opts,ans,key,notes,page2='-',**kw):
    """notes = ส่วนหลังโจทย์พิมพ์ (ระบบเติม <b>โจทย์ที่พิมพ์ในไฟล์ (หน้า N):</b> + gray ให้เอง): '<b>คีย์:</b> … <br><b>ลายมือ/ไฮไลต์:</b> … <br><b>สไลด์ที่แปะ:</b> … <br><b>ที่ปรับในเว็บ:</b> …'"""
    assert len(opts)==5 and 0<=ans<5 and 1<=len(tg)<=4,orig
    nt=f'<b>โจทย์ที่พิมพ์ในไฟล์ (หน้า {page}):</b> {ESC(gray)}<br>{notes}'
    s.b.append(dict(set=s.st,ro=s.ro,file=s.f,kfile=s.k,page=page,page2=page2,orig=orig,stem=stem,gray=gray,opts=opts,ans=ans,key=key,notes=nt,tp=tp,tg=tg,**kw));s.c=orig
  def E(s,**kw):s.e[f'{s.st}|{s.ro}|{s.c}']=kw
  def save(s):
    json.dump(s.b,open(R+f'parts/ob6573/{s.n}.json','w'),ensure_ascii=False,indent=1)
    z=R+f'parts/explain/data_obgyn/zq{s.n}.json';json.dump(s.e,open(z,'w'),ensure_ascii=False,indent=1)
    K=lambda q:f"{q['set']}|{q['ro']}|{q['orig']}";d={K(q):{**q,**s.e.get(K(q),{})} for q in s.b}
    t=f'/tmp/dump_{s.n}.json';json.dump(d,open(t,'w'),ensure_ascii=False)
    print(s.n,'โจทย์',len(s.b),'เฉลย',len(s.e))
    if len(d)!=len(s.b):print('❌ orig ซ้ำ')
    if len(s.b)!=len(s.e):print('❌ จำนวนโจทย์ ≠ เฉลย')
    TG=set(re.findall(r'^- \*\*(.+?)\*\*',open(R+'data_obgyn/TAGS_VOCAB.md').read(),re.M));TP=set(re.findall(r':"([^"]+)"',open(R+'data_obgyn/topics.js').read()))
    for k,q in d.items():
      e=[]
      if q['tp'] not in TP:e.append('❌ tp ไม่อยู่ในรายการ '+q['tp'])
      e+=['❌ tg '+t for t in q['tg'] if t not in TG]
      if len(set(q['opts']))<5:e.append('❌ ช้อยซ้ำ')
      if re.search('[ก-๙]',q['stem']+' '.join(q['opts'])):e.append('❌ โจทย์/ช้อยต้องเป็นอังกฤษ')
      L=[len(P(o)) for o in q['opts']];o=[x for i,x in enumerate(L) if i!=q['ans']]
      if L[q['ans']]>max(o)*1.35 and L[q['ans']]-max(o)>8:e.append('ช้อยถูกยาวโดดเด่น (แก้ได้เฉพาะช้อยที่เว็บเติมเอง)')
      if not re.fullmatch(r'P\d{3}-\d{2}',q['orig']):e.append('❌ orig ต้องเป็น P<หน้า 3 หลัก>-<ลำดับ 2 หลัก>')
      if not q.get('kimg'):e.append('❌ ไม่มี kimg (ครอปจากไฟล์ทุกข้อ)')
      if 'ที่ปรับในเว็บ' not in q['notes']:e.append('❌ notes ไม่มี "ที่ปรับในเว็บ:"')
      tx=P(json.dumps({f:q.get(f) for f in('interp','why','wrong','trap','summary','opinion','variants','mnemonic')},ensure_ascii=False))
      m=re.findall(r'.{6}(?:[ก-๙][A-Za-z]|[A-Za-z][ก-๙]).{6}',tx)
      if m:e.append('ไทยติดอังกฤษ '+str(m[:4]))
      for im in (q.get('kimg') or [])+([q['img']] if isinstance(q.get('img'),str) else q.get('img') or []):
        if not any(os.path.exists(R+f'img/{im}.{x}') for x in('jpg','png')):e.append('❌ ไม่มีรูป '+im)
      if e:print(k,'·',' · '.join(e))
    print(subprocess.run(['bash','kit78/chk.sh',t,z,'-v'] if 0 else ['bash','kit78/chk.sh',t,z],cwd=R,capture_output=True,text=True).stdout.strip())

def crop(pdf,page,name,y0=0,y1=1,x0=0,x1=1,dpi=150):
  """ตัดรูปจาก /tmp/o/<pdf>.pdf → img/<name>.jpg · y0,y1,x0,x1 = สัดส่วน 0–1 ของหน้า"""
  from PIL import Image
  subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(page),'-l',str(page),'-png','-singlefile',f'/tmp/o/{pdf}.pdf',f'/tmp/cr_{name}'],check=True)
  im=Image.open(f'/tmp/cr_{name}.png').convert('RGB');w,h=im.size
  im.crop((int(w*x0),int(h*y0),int(w*x1),int(h*y1))).save(R+f'img/{name}.jpg',quality=82);os.remove(f'/tmp/cr_{name}.png')

def M(page,k,*rects,pdf='M27'):
  """ครอปภาพหน้าไฟล์ของข้อ → คืนรายชื่อ kimg · rects = (y0,y1) หรือ (y0,y1,x0,x1) หรือ (page2,y0,y1,x0,x1) · M(3,1,(.08,.38,0,.5))"""
  o=[]
  for i,r in enumerate(rects):
    pg=page
    if r[0]>=1:pg,r=int(r[0]),r[1:]
    y0,y1,x0,x1=(list(r)+[0,1])[:4] if len(r)==2 else r
    n=f"kob27_{page:03d}_{k:02d}"+'bcdefgh'[i-1]*(i>0);crop(pdf,pg,n,y0,y1,x0,x1,140);o.append(n)
  return o
