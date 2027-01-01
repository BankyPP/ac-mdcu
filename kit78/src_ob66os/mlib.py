# ข้อสอบเก่า OB-GYN 79/75 MEQ + OSCE (1 ม.ค. 2027): เขียนครั้งเดียว → ข้อมูล + เฉลยท้ายข้อ + เคส + เคสสั้น · ตรวจทุกด่านให้ใน s.save()
import json,os,re,subprocess,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src_ob7579'))
from lib import R,NK,RC,P as TX,ESC,crop
def P(t,*re_):return dict(t=t,re=list(re_))
def CR(p):p=dict(p);p['crit']=1;return p                      # ห้ามขาด
def G(label,need,*opts):return dict(label=label,need=need,opts=list(opts))   # เลือกตอบ need จากรายการ
def H(label,w):return dict(h=label,w=w)                         # หัวหมวด checklist (OSCE) + % (รวม 100)
def sub(q,marks,ans,exp,rubric,pts,gray='',tags=None,key=NK,ctx='',qx='',**kw):
  """ข้อย่อย 1 ข้อ: q = คำถามเต็มประโยคภาษาอังกฤษ ถามเรื่องเดียว · MEQ ต้องมี gray ctx qx · rubric ต้องมีคำ ได้ / บางส่วน / ไม่ได้"""
  po,kws,cr,sec=[],[],[],[]
  for p in pts:
    if 'h' in p:sec.append([p['h'],len(po),p['w']]);continue
    if p.get('crit'):cr.append(len(po))
    if 'opts' in p:po.append(dict(label=p['label'],any=[x['t'] for x in p['opts']],need=p['need']));kws.append([x['re'] for x in p['opts']])
    else:po.append(p['t']);kws.append(p['re'])
  s=dict(gray=gray,tags=tags,q=q,marks=marks,ctx=ctx,qx=qx,rubric=rubric,key=key,ans=ans,exp=exp,points=po,kw=kws,**kw)
  if cr:s['crit']=cr
  if sec:s['secs']=sec
  return {k:v for k,v in s.items() if v not in('',None)}
class M:
  def __init__(s,name,kind,st,ro,file,kfile=''):s.n,s.kind,s.co=name,kind,dict(set=st,ro=ro,file=file,**({'kfile':kfile} if kfile else {}));s.q=[];s.x={};s.sh={};s.long=[]
  def Q(s,orig,page,title,stem,short,gray,notes,parts,interp,why,wrong,trap,summary,opinion,mnemonic,guide,variants,tags=None,approach='',sec='',sa=False,page2='',long=False,**kw):
    """parts = [[sub,…]] หรือ [[sub,…], ("new information (English)",[sub,…]), …] · wrong = list 3–5 · short = เคสสั้น ≤135 ตัวอักษร (long=True เมื่อไฟล์เขียนยาวเอง/ต้องมีแล็บ)"""
    c=dict(s.co,orig=orig,page=page,title=title,stem=stem,gray=gray,notes=f'<b>โจทย์ที่พิมพ์ในไฟล์ (หน้า {page}):</b> {ESC(gray)}<br>{notes}',interp=interp,trap=trap,summary=summary,opinion=opinion,mnemonic=mnemonic,variants=variants)
    if page2:c['page2']=page2
    if sa:c['sa']=True
    if s.kind=='meq':c.update(tags=tags,sec=sec);approach and c.update(approach=approach)
    else:c['sec']='OSCE'
    c.update(kw);c['parts']=[]
    for i,p in enumerate(parts):
      d={}
      if isinstance(p,tuple):d['info'],p=p[0],p[1];len(p) and None
      for u in p:
        u=dict(u)
        u.setdefault('tags',tags if s.kind=='meq' else [kw['topic']]);d.setdefault('subs',[]).append(u)
      c['parts'].append(d)
    s.q.append(c);k=('MEQ:' if s.kind=='meq' else '')+f"{c['set']}|{c['ro']}|{orig}"
    s.x[k]=dict(interp=interp,why=why,wrong=wrong,trap=trap,summary=summary,mnemonic=mnemonic,guide=guide,opinion=opinion,variants=variants);s.sh[k]=short
    if long:s.long.append(k)
  def save(s):
    J=lambda o,p:json.dump(o,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    J(dict(kind=s.kind,qb=s.q,short=s.sh,long=s.long),R+f'parts/ob66os/st/{s.n}.json')
    xp=R+f'parts/station_explain/data_obgyn/st_66os_{s.n}.json';J(s.x,xp)
    K=lambda q:('MEQ:' if s.kind=='meq' else '')+f"{q['set']}|{q['ro']}|{q['orig']}"
    D={K(q):q for q in s.q};dp=f'/tmp/dst_{s.n}.json';J(D,dp)
    C={k:dict(c='=',s=['=']*sum(len(p['subs']) for p in q['parts'])) for k,q in D.items()};cp=R+f'parts/station_case/data_obgyn/g4_{s.n}.json';J(C,cp)
    os.makedirs('/tmp/x/data_obgyn',exist_ok=True);f=f"/tmp/x/data_obgyn/{'meq' if s.kind=='meq' else 'osce'}_{s.n}.js"
    open(f,'w',encoding='utf-8').write('QB.push(\n'+',\n'.join(json.dumps(q,ensure_ascii=False) for q in s.q)+'\n);\n')
    run=lambda *a:subprocess.run(a,cwd=R,capture_output=True,text=True).stdout.strip()
    print(s.n,len(s.q),'ข้อ',sum(len(p['subs']) for q in s.q for p in q['parts']),'ข้อย่อย');bad=[]
    print('① โครงข้อมูล:',run('node','parts/check_meq.js',f) if s.kind=='meq' else run('node','kit78/gate_osce.js',f))
    print('② กล่องสรุปข้อ:',run('python3','kit78/gate_st.py',dp,xp))
    print('③ เคส/คำถาม:',run('python3','kit78/gate_case_stem.py',dp,cp))
    for k,q in D.items():
      e=[];h=s.sh[k];n=len(TX(h))
      if (n>135 and k not in s.long) or n<30:e.append(f'เคสสั้น {n} (30–135)')
      if re.search('[ก-๙?]',h):e.append('เคสสั้นมีไทย/คำถาม')
      if 'ที่ปรับในเว็บ' not in q['notes']:e.append('notes ไม่มี "ที่ปรับในเว็บ:"')
      c5=sum(len(TX(x)) for f0 in('interp','why','wrong','trap','summary') for x in (s.x[k][f0] if isinstance(s.x[k][f0],list) else [s.x[k][f0]]))
      if s.kind=='meq' and not q.get('sa') and '<b>' not in q.get('approach',''):e.append('เคส MEQ ต้องมี approach')
      for i,u in enumerate(u for p in q['parts'] for u in p['subs']):
        a=TX(u['ans']);lo=380 if s.kind=='meq' else 250
        if len(TX(u['exp']))<lo:e.append(f'ข้อย่อย {i+1} exp {len(TX(u["exp"]))} (≥{lo})')
        for f1 in('ans','exp'):
          if '<b>' not in u[f1]:e.append(f'ข้อย่อย {i+1} {f1} ไม่มีตัวหนา')
        for j,(pt,kk) in enumerate(zip(u['points'],u['kw'])):
          L=kk if isinstance(pt,dict) else [kk]
          hit=sum(any(re.search(r,a,re.I) for r in z) for z in L)
          if hit<(pt['need'] if isinstance(pt,dict) else 1):e.append(f'ข้อย่อย {i+1} point {j+1} regex จับ ans ไม่ได้: {str(pt)[:50]}')
      t=TX(json.dumps([q,s.x[k]],ensure_ascii=False))
      m=re.findall(r'.{5}(?:[ก-๙][A-Za-z]{2}|[A-Za-z]{2}[ก-๙]).{5}',TX(re.sub(r'<(br|/?li|/?ul|/?p)>',' ',json.dumps([s.x[k]]+[[u['ans'],u['exp']] for p in q['parts'] for u in p['subs']],ensure_ascii=False))))
      if m:e.append('ไทยติดอังกฤษ '+str(m[:4]))
      if e:bad.append(k+' · '+' · '.join(e))
    print('④ อื่น ๆ:','\n'.join(bad) if bad else 'OK')
