# Quiz (แท็บที่ 5) ของ CTA OB-GYN MDCU — ผู้ใช้สั่ง 2 ม.ค. 2027 · B(...) = โจทย์ · E(...) = เฉลย → parts/cta_quiz/<cta>_<ชุด>.json · ประกอบด้วย parts/asm_cta.py
# แผน = parts/cta_quiz/plan/<cta>.json {"id","title","short","src","parts":[[key,ชื่อ]],"points":[{"id","r":"แถวใน CTA","t":"ประเด็น"}]} · ต้นฉบับ CTA อ่านจาก /home/claude/cta.json (Project doc obgyn/cta/OB-GYN-CTA-MDCU.procs.json · เก็บเฉพาะบัญชีผู้ใช้ ไม่ใส่ทั้งไฟล์ใน repo)
import json,os,re,subprocess,sys
R='/home/claude/ac-mdcu/'
if not os.path.abspath(__file__).startswith(R):R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
SRC=os.environ.get('CTA_SRC','/home/claude/cta.json')
P=lambda x:re.sub('<[^>]+>','',x).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&')
F=('interp','why','wrong','trap','summary','opinion','variants','mnemonic','guide')
class U:
  def __init__(s,cta,part):
    s.t,s.p=cta,part;s.q=[];s.plan=json.load(open(R+f'parts/cta_quiz/plan/{cta}.json'));s.pt={x['id'] for x in s.plan['points']}
    s.rows={r['id'][-4:]:re.sub(r'\s+',' ',P(re.sub('<br>',' ',r['c']))) for r in next(p for p in json.load(open(SRC)) if p['id']==cta)['rows']}
  def B(s,n,pts,tags,stem,opts,ans,quotes,pt='',out='',**kw):
    """pts = ประเด็นในแผนที่ข้อนี้ถามตรง · quotes = [(แถว,'ข้อความในไฟล์คำต่อคำ')] ตรวจกับต้นฉบับ · out = ความรู้เกินไฟล์ที่ใช้เพิ่ม"""
    assert len(opts)==5 and 0<=ans<5 and pts and not set(pts)-s.pt,(n,set(pts)-s.pt)
    for r,t in quotes:
      for y in t.split(' … '):assert re.sub(r'\s+',' ',y) in s.rows[r],(n,r,y)
    notes=f'<b>ไฟล์ {s.plan["src"]}</b><br>'+'<br>'.join('"'+t.replace('<','&lt;')+'"' for r,t in quotes)+(f'<br><b>เกินไฟล์:</b> {out}' if out else '')
    s.q.append(dict(n=n,pts=pts,pt=pt or (s.plan['parts'][0][0] if s.plan.get('parts') else ''),out=1 if out else 0,stem=stem,opts=opts,ans=ans,tags=tags,notes=notes,src=s.plan['src']+(' · เกินไฟล์บางส่วน' if out else ''),**kw))
  def E(s,**kw):s.q[-1].update(kw)
  def A(s,n,why='',sum=(),wrong=None,trap='',var=None,op=''):
    """เติมความรู้ให้ข้อที่ยังสั้น: why แทรกก่อนคำจากไฟล์ · sum ต่อท้าย · wrong แทรกก่อน ' — จะถูก/ไม่มีสถานการณ์' · trap ต่อท้าย · var แทนทั้งชุด"""
    q=next(x for x in s.q if x['n']==n)
    if why:i=q['why'].rindex(' · ไฟล์' if ' · ไฟล์' in q['why'] else ' · ');q['why']=q['why'][:i]+' '+why+q['why'][i:]
    q['summary']=list(q['summary'])+list(sum)
    for k,t in (wrong or {}).items():i=q['wrong'][k].rindex(' — ');q['wrong'][k]=q['wrong'][k][:i]+' '+t+q['wrong'][k][i:]
    if trap:q['trap']+=' '+trap
    if var:q['variants']=var
    if op:q['opinion']+=' '+op
  def V(s,n,**t):
    """เติมคำในโจทย์แบบใหม่ก่อน ' → ' (ขึ้นต้นด้วย = แปลว่าแทนทั้งคำถาม) : u.V(5,a='…',c='…')"""
    q=next(x for x in s.q if x['n']==n);v=list(q['variants'])
    for k,x in t.items():i='abcd'.index(k);v[i]=(x[1:] if x[0]=='=' else v[i].split(' → ')[0]+' '+x)+' → '+v[i].split(' → ',1)[1]
    q['variants']=v
  def save(s):
    fx=lambda v:re.sub(r'([A-Za-z])(</b>)([ก-๙])',r'\1\2 \3',re.sub(r'([ก-๙])(<b>)([A-Za-z])',r'\1 \2\3',v)) if isinstance(v,str) else [fx(x) for x in v] if isinstance(v,list) else {k:fx(x) for k,x in v.items()} if isinstance(v,dict) else v
    for q in s.q:
      for k in F:
        if k in q:q[k]=fx(q[k])
    f=R+f'parts/cta_quiz/{s.t}_{s.p}.json';s.q.sort(key=lambda q:q['n']);json.dump(s.q,open(f,'w'),ensure_ascii=False,indent=1)
    TG=set(re.findall(r'^- \*\*(.+?)\*\*',open(R+'data_obgyn/TAGS_VOCAB.md').read(),re.M))
    d={f"{s.t}|U|{q['n']}":q for q in s.q};t=f'/tmp/dump_{s.t}{s.p}.json';json.dump(d,open(t,'w'),ensure_ascii=False)
    z=f'/tmp/patch_data_obgyn_{s.t}{s.p}.json';json.dump({k:{f:q[f] for f in F if f in q} for k,q in d.items()},open(z,'w'),ensure_ascii=False)
    print(f'{s.t} ชุด {s.p} · {len(s.q)} ข้อ');cnt=[0]*5
    for k,q in d.items():
      e=[];cnt[q['ans']]+=1;e+=['❌ tag '+x for x in q['tags'] if x not in TG]
      if len(set(q['opts']))<5:e.append('❌ ช้อยซ้ำ')
      if re.search('[ก-๙]',q['stem']+' '.join(q['opts'])):e.append('❌ โจทย์/ช้อยต้องเป็นอังกฤษ')
      if any(re.search(r'[()]|e\.g\.| — ',o) for o in q['opts']):e.append('❌ ช้อยมีวงเล็บ')
      if re.search(r'lectur|slide|handout|the file|the notes?\b|as taught|checklist|according to the (?:class|notes)',q['stem'],re.I):e.append('❌ โจทย์อ้างแหล่ง')
      L=[len(o) for o in q['opts']];o=[x for i,x in enumerate(L) if i!=q['ans']]
      if L[q['ans']]>max(o)*1.3 and L[q['ans']]-max(o)>6:e.append('❌ ช้อยถูกยาวโดดเด่น')
      m=re.findall(r'.{6}(?:[ก-๙][A-Za-z]|[A-Za-z][ก-๙]).{6}',P(json.dumps({f:q.get(f) for f in F if f!='guide'},ensure_ascii=False)))
      if m:e.append('ไทยติดอังกฤษ '+str(m[:4]))
      if e:print(k,'·',' · '.join(e))
    print('คำตอบกระจาย A–E',cnt)
    print(subprocess.run(['bash','kit78/chk.sh',t,z],cwd=R,capture_output=True,text=True).stdout.strip())
