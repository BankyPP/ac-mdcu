# python3 parts/asm_r02u.py  → รวม parts/r02u/<หัวข้อ>_*.json ที่ครบตามแผน เป็น data_obgyn/unit_R02.<NN>-MEQ.js (แท็บ MEQ เท่านั้น) · หัวข้อที่ยังไม่ครบไม่ขึ้น
import json,glob,os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
pad=lambda t:re.sub(r'^(\d+)',lambda m:m.group(1).zfill(2),t);tot=0;bad=0
for pf in sorted(glob.glob(R+'parts/r02u/plan/*.json'),key=lambda p:pad(os.path.basename(p))):
  t=os.path.basename(pf)[:-5];p=json.load(open(pf));want=[r['n'] for r in p['rows']]
  Q=sorted([q for f in sorted(glob.glob(R+f'parts/r02u/{t}_*.json')) for q in json.load(open(f))],key=lambda q:q['n']);got=[q['n'] for q in Q]
  if got!=want:
    if got:print('⏳',t,f'{len(set(got))}/{len(want)}','ซ้ำ' if len(got)!=len(set(got)) else '')
    continue
  st={}
  for q in Q:
    if q['stem'] in st:print('❌ โจทย์ซ้ำ',t,q['n'],st[q['stem']]);bad+=1
    st[q['stem']]=q['n']
  no={'11':'เคส 11, 28'}.get(t,'เคส '+t);u=dict(id=f'R02.{pad(t)}-MEQ',tab='MEQ',only='MEQ',title=f"{no} · {p['title']}",short='R02 '+t,topic='MEQ',src=f"ไฟล์ดำ MEQ {no}",slideOrd=want,QB=Q)
  open(R+f'data_obgyn/unit_R02.{pad(t)}-MEQ.js','w').write('/* Unit round แบบเลือกตอบของแท็บ MEQ จากไฟล์ R02 (1 หัวข้อ = 1 เคส) · ห้ามแก้ไฟล์นี้ตรง ๆ → kit78/src_r02u/*.py → python3 parts/asm_r02u.py */\nW.UNIT.push('+json.dumps(u,ensure_ascii=False)+');\n');tot+=len(Q);print('✅',t,p['title'],len(Q))
print('รวม',tot,'ข้อ')
