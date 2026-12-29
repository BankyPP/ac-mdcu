# python3 kit78/gate78.py /tmp/all_<DIR>.json parts/explain/<DIR>/zqNN.json [...]   → ต้องได้ OK 0 ก่อน ship
# ตรวจแพตช์ใหม่ตามมาตรฐาน Subspe 78 (kit/มาตรฐานเฉลย-แบบ78-GenSx.md) — ด่านเดียวกับ tools/explain_quality.js DEPTH78 ที่ build บังคับ
# กฎความยาว 29 ธ.ค. 2026: รวม interp+why+wrong+trap+summary ต้องอยู่ในช่วงของ tools/len_rule.json (แต่ละช่องเท่าไรก็ได้) · อ่าน kit78/LENGTH_RULE.md
import json,os,re,sys
RU=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tools/len_rule.json')))
A=json.load(open(sys.argv[1]))
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s if isinstance(s,str) else ' '.join(s or []))).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
BAN=re.compile(r'นอกสไลด์|ถ้าโจทย์|จะถูกถ้า\s*คำถาม|ผู้ป่วยรายนี้|คนไข้รายนี้|ดูข้อ\s*\d')
OKF={'interp','why','wrong','trap','summary','opinion','variants','mnemonic','guide','notes','kimg','src'}
L='ABCDEFGH';err=[];rep=[]
for p in [x for x in sys.argv[2:] if x!='-v']:
  for k,v in json.load(open(p)).items():
    e=lambda m:err.append(f'{p.split("/")[-1]} {k}: {m}')
    if k not in A:e('ไม่มีข้อนี้ในวอร์ด (key ผิด)');continue
    if set(v)-OKF:e(f'ฟิลด์ไม่รู้จัก {set(v)-OKF}')
    q=dict(A[k]);w=dict(q.get('wrong') or {});w.update(v.get('wrong') or {});q.update(v);q['wrong']=w
    need={L[i] for i in range(len(q.get('opts') or []))}-{L[q['ans']]} if q.get('opts') else set()
    if need and set(w)!=need:e(f'wrong ต้องมีช้อย {sorted(need)} พอดี (มี {sorted(w)})')
    for f in ('interp','why','trap','opinion','mnemonic','guide'):
      if not T(q.get(f)):e('ขาด '+f)
    S=lambda x:sum(len(T(i)) for i in x)
    sm=q.get('summary') or [];vr=q.get('variants') or [];c5=len(T(q.get('interp')))+len(T(q.get('why')))+len(T(q.get('trap')))+S(w.values())+S(sm);lo,hi=RU['core']
    if c5<lo:e(f'รวม 5 ช่อง {c5} ขาดอีก {lo-c5} (ต้อง {lo}–{hi}) — เติมความรู้ที่ยังขาด ไม่ใช่เติมคำ')
    if c5>hi:e(f'รวม 5 ช่อง {c5} เกิน {c5-hi} (ต้อง {lo}–{hi}) — ตัดส่วนที่ซ้ำ')
    for f in ('interp','why','trap'):
      if T(q.get(f)) and len(T(q.get(f)))<RU['floor']:e(f+' ว่าง/สั้นมาก')
    for c,t in w.items():
      if len(T(t))<RU['floor']:e(f'wrong {c} ว่าง/สั้นมาก')
      if not re.search('จะถูก|ไม่มีสถานการณ์|ข้อความถูก',T(t)):e(f'wrong {c} ไม่มี "จะถูกถ้า…" / "ไม่มีสถานการณ์ใด…" / "ข้อความถูก:"')
    if len(sm)<RU['summary_min_bullets']:e(f'summary {len(sm)} bullet')
    for f,n in (('mnemonic',len(T(q.get('mnemonic')))),('opinion',len(T(q.get('opinion')))),('variants',S(vr))):
      if n<RU[f][0] or n>(450 if f=='opinion' and 'ไม่เห็นด้วย' in T(q.get('opinion')) else RU[f][1]):e(f'{f} {n} (ต้อง {RU[f][0]}–{RU[f][1]})')
    if len(vr)!=RU['variants_n']:e(f'variants {len(vr)} ข้อ (ต้อง {RU["variants_n"]})')
    # เตือนการยืดคำ: วลีเดียวกัน ≥ 28 ตัวอักษรโผล่ตั้งแต่ 3 ช่องขึ้นไป
    P=[T(q.get('interp')),T(q.get('why')),T(q.get('trap')),*map(T,w.values()),*map(T,sm)];seen=set()
    for i,x in enumerate(P):
      for j in range(0,len(x)-28,7):
        g=x[j:j+28]
        if sum(g in y for y in P)>=3 and not any(g[:14] in z for z in seen):seen.add(g)
    if seen:rep.append(f'{k}: '+' | '.join(sorted(seen)[:3]))
    if '-v' in sys.argv:print(f'{k}: รวม 5 ช่อง {c5} · ช่วยจำ {len(T(q.get("mnemonic")))} · ความเห็น {len(T(q.get("opinion")))} · โจทย์แบบใหม่ {S(vr)}')
    if 'why' in v and not re.search('ไฟล์|คีย์|สไลด์|ชีท|ลายมือ',v['why']):e('why ต้องจบด้วยสิ่งที่ไฟล์/คีย์เขียน')
    if re.search('คีย์.*(ไม่ตรง|ต่าง)|Claude ตอบ',T(q.get('key'))+T(q.get('notes'))) and 'คีย์' not in T(q.get('opinion'))+T(q.get('trap')):e('คำตอบเว็บ ≠ คีย์ แต่ opinion/trap ไม่บอกคีย์')
    b=BAN.findall(json.dumps({f:v.get(f) for f in OKF-{'notes','kimg','src'}},ensure_ascii=False))
    if b:e(f'คำต้องห้าม {sorted(set(b))}')
if any('data_obgyn' in p for p in sys.argv[2:]):
  D={k:v for p in sys.argv[2:] if p!='-v' for k,v in json.load(open(p)).items() if 'guide' in v}
  n=[k for k,v in D.items() if not re.search('RTCOG|ACOG|Williams',v['guide'])]
  if n:print(f'⚠ เตือน (ไม่บล็อก): {len(n)} ข้อไม่มี RTCOG/ACOG/Williams ใน guide — อ่าน kit78/REFS_OBGYN.md แล้วเช็กว่าไม่มีแหล่งลำดับ 1 จริง:',' · '.join(n[:15]))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nocase import nocase,web
nc=[k for p in sys.argv[2:] if p!='-v' for k in json.load(open(p)) if k in A and nocase(web(A[k]))]
if nc:print(f'⚠ เตือน (ไม่บล็อก) โจทย์ไม่มีผู้ป่วย {len(nc)} ข้อ → ถ้าถามเป็นเคสได้ให้ทำตาม kit78/CASE_RULE.md ถ้าไม่ได้ให้คงคำถามเดิม: '+' · '.join(nc[:12]))
if rep:print('⚠ เตือน (ไม่บล็อก) วลีเดิมซ้ำ ≥3 ช่อง ตัดออกแล้วใส่ความรู้ใหม่แทน:\n  '+'\n  '.join(rep))
print('\n'.join(err) if err else 'OK',len(err))
sys.exit(1 if err else 0)
