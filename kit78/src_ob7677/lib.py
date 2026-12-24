# ข้อสอบเก่า OB-GYN 76/77 MCQ: B(...) = โจทย์ (→ parts/ob7677/<name>.json) · E(...) = เฉลย (→ parts/explain/data_obgyn/zq<name>.json)
import json,os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
NK='ไม่มีเฉลยในไฟล์ (เฉลยโดย Claude)'
RC=lambda x:NK+' — ผู้จดใส่คำตอบไว้: '+x
class S:
  def __init__(s,name,st,ro,file,kfile):s.n,s.st,s.ro,s.f,s.k=name,st,ro,file,kfile;s.b=[];s.e={}
  def B(s,orig,page,tp,tg,stem,gray,opts,ans,key,notes,page2='-',**kw):
    assert len(opts)==5 and 0<=ans<5 and 1<=len(tg)<=4
    s.b.append(dict(set=s.st,ro=s.ro,file=s.f,kfile=s.k,page=page,page2=page2,orig=orig,stem=stem,gray=gray,opts=opts,ans=ans,key=key,notes=notes,tp=tp,tg=tg,**kw));s.c=orig
  def E(s,**kw):s.e[f'{s.st}|{s.ro}|{s.c}']=kw
  def save(s):
    json.dump(s.b,open(R+f'parts/ob7677/{s.n}.json','w'),ensure_ascii=False,indent=1)
    z=R+f'parts/explain/data_obgyn/zq{s.n}.json';json.dump(s.e,open(z,'w'),ensure_ascii=False,indent=1)
    import subprocess,re
    d={f"{q['set']}|{q['ro']}|{q['orig']}":{**q,**s.e.get(f"{q['set']}|{q['ro']}|{q['orig']}",{})} for q in s.b}
    t=f'/tmp/dump_{s.n}.json';json.dump(d,open(t,'w'),ensure_ascii=False)
    print(s.n,'โจทย์',len(s.b),'เฉลย',len(s.e));P=lambda x:re.sub('<[^>]+>','',x).replace('&lt;','<').replace('&gt;','>')
    if len(s.b)!=len(s.e):print('❌ จำนวนโจทย์ ≠ เฉลย')
    TG=set(re.findall(r'^- \*\*(.+?)\*\*',open(R+'data_obgyn/TAGS_VOCAB.md').read(),re.M));TP=set(re.findall(r':"([^"]+)"',open(R+'data_obgyn/topics.js').read()))
    CAP=dict(interp=(120,185),why=(350,520),trap=(130,200),opinion=(130,230))
    for k,q in d.items():
      e=[]
      if q['tp'] not in TP:e.append('tp ไม่อยู่ในรายการ '+q['tp'])
      e+=['tg '+t for t in q['tg'] if t not in TG]
      if len(set(q['opts']))<5:e.append('ช้อยซ้ำ')
      L=[len(P(o)) for o in q['opts']];o=[x for i,x in enumerate(L) if i!=q['ans']]
      if L[q['ans']]>max(o)*1.35 and L[q['ans']]-max(o)>8:e.append('ช้อยถูกยาวโดดเด่น')
      for f,(a,b) in CAP.items():
        n=len(P(q.get(f,'')))
        if not a<=n<=b:e.append(f'{f} {n} (เป้า {a}-{b})')
      for c,w in q.get('wrong',{}).items():
        if not 110<=len(P(w))<=205:e.append(f'wrong {c} {len(P(w))} (เป้า 110-205)')
      for c,w in q.get('wrong',{}).items():
        if not re.search(r'จะถูก|จะเป็นคำตอบ|ไม่มีสถานการณ์|^ข้อความถูก',P(w)):e.append(f'wrong {c}: ข้อ NOT/EXCEPT ต้องขึ้นต้นด้วย "ข้อความถูก: "')
      n=sum(len(P(x)) for x in q.get('summary',[]))
      if not 550<=n<=740:e.append(f'summary {n} (เป้า 550-740)')
      n=sum(len(P(x)) for x in q.get('variants',[]))
      if not 300<=n<=400:e.append(f'variants {n} (เป้า 300-400)')
      tx=P(json.dumps({f:q.get(f) for f in('interp','why','wrong','trap','summary','opinion','variants','mnemonic')},ensure_ascii=False))
      m=re.findall(r'.{6}(?:[ก-๙][A-Za-z]|[A-Za-z][ก-๙]).{6}',tx)
      if m:e.append('ไทยติดอังกฤษ '+str(m[:4]))
      for im in (q.get('kimg') or [])+(q.get('img') or []):
        if not any(os.path.exists(R+f'img/{im}.{x}') for x in('jpg','png')):e.append('ไม่มีรูป '+im)
      if e:print(k,'·',' · '.join(e))
    print(subprocess.run(['bash','kit78/chk.sh',t,z],cwd=R,capture_output=True,text=True).stdout.strip())

def crop(pdf,page,name,y0=0,y1=1,x0=0,x1=1,dpi=130):
  """ตัดรูปจาก /tmp/o/<pdf>.pdf → img/<name>.jpg · y0,y1,x0,x1 = สัดส่วน 0–1 ของหน้า"""
  import subprocess;from PIL import Image
  subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(page),'-l',str(page),'-png','-singlefile',f'/tmp/o/{pdf}.pdf',f'/tmp/cr_{name}'],check=True)
  im=Image.open(f'/tmp/cr_{name}.png').convert('RGB');w,h=im.size
  im.crop((int(w*x0),int(h*y0),int(w*x1),int(h*y1))).save(R+f'img/{name}.jpg',quality=80);os.remove(f'/tmp/cr_{name}.png')
