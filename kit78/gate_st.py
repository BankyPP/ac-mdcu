# python3 kit78/gate_st.py <dump_st.json> parts/station_explain/<slug>/*.json  → ต้อง OK 0
# กล่อง "สรุปข้อ" ท้าย MEQ/OSCE ยาวและลึกเท่า MCQ (kit78/EXAMPLE_MAIN.json) — ผู้ใช้สั่ง 26 ธ.ค. 2026 · ตัวอย่าง kit78/EXAMPLE_ST.json
import json,re,sys
A=json.load(open(sys.argv[1]));E=[];seen={}
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s)).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
LIM={'interp':(120,200),'why':(350,600),'trap':(130,230),'opinion':(120,260),'summary':(550,950),'variants':(300,420)}
NEED=set(LIM)|{'wrong','mnemonic','guide'}
BAN=re.compile(r'นอกสไลด์|ถ้าโจทย์|จะถูกถ้า\s*คำถาม|ผู้ป่วยรายนี้|คนไข้รายนี้|ดูข้อ\s*\d')
bl=lambda x:len(T(''.join(re.findall(r'<b>(.*?)</b>',x,re.S))))
for p in sys.argv[2:]:
  for k,v in json.load(open(p)).items():
    e=lambda m:E.append(f'{p.split("/")[-1]} {k}: {m}')
    if k not in A:e('ไม่มี key นี้');continue
    if k in seen:e('ซ้ำกับ '+seen[k])
    seen[k]=p.split('/')[-1]
    if set(v)!=NEED:e(f'ช่องต้องครบพอดี ขาด {sorted(NEED-set(v))} เกิน {sorted(set(v)-NEED)}');continue
    for f,(a,b) in LIM.items():
      if f=='opinion' and 'ไม่เห็นด้วย' in v[f]:b=450   # ต้องเก็บจุดที่ขัดกับไฟล์ไว้ครบ
      L=v[f] if isinstance(v[f],list) else [v[f]];n=sum(len(T(x)) for x in L)
      if not a<=n<=b:e(f'{f} ยาว {n} ({a}–{b})')
      for i,x in enumerate(L):
        if '<b>' not in x:e(f'{f}[{i}] ไม่มีตัวหนา')
        elif not isinstance(v[f],list) and bl(x)>.9*len(T(x)):e(f'{f} หนาทั้งช่อง')
    if not isinstance(v['wrong'],list) or not 3<=len(v['wrong'])<=5:e('wrong ต้องเป็น list 3–5 ข้อ')
    else:
      for i,x in enumerate(v['wrong']):
        n=len(T(x))
        if not 110<=n<=240:e(f'wrong[{i}] ยาว {n} (110–240)')
        if '<b>' not in x:e(f'wrong[{i}] ไม่มีตัวหนา')
        if not re.search('จะถูก|ไม่มีสถานการณ์|ที่ถูกคือ|ต้องทำ',T(x)):e(f'wrong[{i}] ต้องมี "จะถูกถ้าเป็น…" / "ไม่มีสถานการณ์ใด…" (สถานีลงมือทำใช้ "ที่ถูกคือ…" ได้)')
    if not 5<=len(v['summary'])<=7:e('summary 5–7 bullet')
    if len(v['variants'])!=4 or any('→' not in x for x in v['variants']):e('variants ต้อง 4 ข้อ มี →')
    if not 12<=len(T(v['mnemonic']))<=200 or '<b>' not in v['mnemonic']:e('mnemonic 12–200 มีตัวหนา')
    if len(T(v['guide']))<15 or not re.search(r'\d{4}|\ded?\b|\dth|\dst|\dnd|\drd',v['guide']):e('guide ต้องมีชื่อแหล่ง + ปี/ฉบับ')
    s=json.dumps(v,ensure_ascii=False);b=BAN.findall(s)
    if b:e(f'คำต้องห้าม {sorted(set(b))}')
    if re.search(r'<(?!/?(b|i|u|br|sup|sub)\b)',s):e('ใช้ &lt; แทน <')
    if s.count('<b>')!=s.count('</b>'):e('แท็ก b ไม่ครบคู่')
print('\n'.join(E[:60]) if E else 'OK',len(E));sys.exit(1 if E else 0)
