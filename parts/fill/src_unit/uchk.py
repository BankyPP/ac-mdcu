# python3 uchk.py L22 parts/fill/l22_r02.json   (รันจาก /home/claude/ac-mdcu) — ตรวจเฉพาะข้อในไฟล์นั้น · ต้องได้ OK
import json,re,sys
L=sys.argv[1];l=L.lower();R='/home/claude/ac-mdcu/'
O={q['n']:q for q in json.load(open(R+f'parts/{L}_orig.json'))['QB']}
T=lambda x:re.sub(r'<[^>]+>','',x if isinstance(x,str) else ' '.join(x))
BAD=('นอกสไลด์','ถ้าโจทย์','คนนี้','ผู้ป่วยรายนี้','คนไข้รายนี้','รายเดียวกัน','จะถูกถ้าถาม','จะถูกถ้าคำถาม','ในบทนี้','นักศึกษา')
G=dict(interp=40,why=40,wrong=40,trap=40,summary=120,opinion=40,variants=160)   # 29 ธ.ค. 2026: แต่ละช่องยาวเท่าไรก็ได้ · รวม 5 ช่องต้อง 2,341–3,052 ตรวจที่ tools/style_gate.js (kit78/LENGTH_RULE.md)
err=[]
for f in sys.argv[2:]:
  for k,q in json.load(open(f)).items():
    n=int(k);o=O[n];e=lambda m:err.append(f'{n}: {m}')
    if q['ans']!=o['ans']:e('ans เปลี่ยน')
    a=q['ans'];Lx=[len(x) for x in q['opts']]
    if len(q['opts'])!=5:e('opts ต้อง 5')
    elif Lx[a]>=max(Lx[i] for i in range(5) if i!=a):e(f'ช้อยถูกยาวสุด/เท่า {Lx}')
    if any(re.search(r'[()/]|e\.g\.',x) for x in q['opts']):e('ช้อยมีวงเล็บ / หรือ e.g.')
    if re.search(r'\b(lectures?|slides?|class|students?|tutor\w*|handout)\b',q['stem']+' '.join(q['opts']),re.I):e('stem/opts พูดถึง lecture/slide/class/student')
    if set(q['wrong'])!=set('ABCDE')-{'ABCDE'[a]}:e('wrong keys')
    nb={x:v for x,v in q.items() if x!='notes'} if L in ('L23','L24','L27') else q
    blob=json.dumps(nb,ensure_ascii=False)
    for b in BAD:
      if b in blob:e('คำต้องห้าม '+b)
    if re.search(r'ดูข้อ \d|\(ข้อ \d|ข้อ \d+ ',blob.replace(q['notes'],'')):e('อ้างเลขข้อ')
    for x in ('mnemonic','guide','opinion','interp','why','trap'):
      if not q.get(x):e('ขาด '+x)
    for c,w in q['wrong'].items():
      if 'จะถูกถ้า' not in w and 'ไม่มีสถานการณ์ใด' not in w and 'ข้อความถูก' not in w:e(f'wrong {c} ไม่มี จะถูกถ้า/ไม่มีสถานการณ์ใด/ข้อความถูก')
      if len(T(w))<G['wrong']:e(f'wrong {c} สั้น {len(T(w))}<{G["wrong"]}')
    for im in q['kimg']:
      p=im.split('_p')[1];lab='ชีทหน้า' if f"{l.replace('.','')}s_" in im else 'สไลด์หน้า'
      if f'{lab} {p} ' not in q['notes']:e('notes ไม่มีหน้า '+im)
      if L=='L22' and im.startswith('l22_p') and p in('51','52','53'):e('หน้า 51–53 ❌ คณะ')
    if 'ลายมือ' not in q['notes'] or 'สัญลักษณ์คณะ' not in q['notes']:e('notes ไม่บอกลายมือ/สัญลักษณ์คณะ')
    if not q['why'].rstrip().endswith('</b>'):e('why ต้องจบด้วยคำบนสไลด์/ชีทตัวหนา')
    for p in re.findall(r'สไลด์หน้า (\d+)',q['why']+q['opinion']):
      if f"{l.replace('.','')}_p{p}" not in q['kimg']:e('why/opinion อ้างสไลด์หน้า '+p+' ที่ไม่อยู่ใน kimg')
    for p in re.findall(r'ชีท(?: อ\.\S+)?หน้า (\d+)',q['why']+q['opinion']):
      if f"{l.replace('.','')}s_p{p}" not in q['kimg']:e('why/opinion อ้างชีทหน้า '+p+' ที่ไม่อยู่ใน kimg')
    if len(q['summary'])<3:e('summary ต้อง ≥3 bullet')
    if not(3<=len(q['variants'])<=4):e('variants ต้อง 3–4')
    for fl in ('interp','why','trap','opinion'):
      if len(T(q[fl]))<G[fl]:e(f'{fl} สั้น {len(T(q[fl]))}<{G[fl]}')
    for fl in ('summary','variants'):
      s=sum(len(T(x)) for x in q[fl])
      if s<G[fl]:e(f'{fl} รวมสั้น {s}<{G[fl]}')
    # ความยาว + ตัวหนาทุกช่องตาม kit78/EXAMPLE_MAIN.json (26 ธ.ค. 2026) — ด่านเดียวกับ build: tools/style_gate.js
    import subprocess
    r=subprocess.run(['node','-e',"const {check}=require('./tools/style_gate.js');console.log(check(JSON.parse(require('fs').readFileSync(0,'utf8')),'unit').map(x=>x.f+': '+x.m).join(' · '))"],input=json.dumps(q),capture_output=True,text=True,cwd=R)
    if r.returncode or r.stdout.strip():e('style '+(r.stdout.strip() or r.stderr[-300:]))
print('\n'.join(err) if err else 'OK',len(err))
