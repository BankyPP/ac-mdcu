# python3 kit78/bold.py <แพตช์.json> …  → ตรวจตัวหนา — ต้องได้ BOLD OK (ความยาวรวมตรวจที่ gate78.py / tools/style_gate.js ตั้งแต่ 29 ธ.ค. 2026)
# ทุกช่องต้องมี <b> (interp why trap opinion · ทุกช้อยผิด · ทุก bullet ของ summary/variants) · หนาเป็นวลีครบความหมาย ไม่หนาทั้งประโยค
import json,re,sys
T=lambda s:re.sub('<[^>]+>','',s).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&')
n=0
for p in sys.argv[1:]:
  for k,v in json.load(open(p)).items():
    e=[]
    for f in ('interp','why','trap','opinion'):
      if f in v:
        if '<b>' not in v[f]:e.append(f+' ไม่มีตัวหนา')
    for c,w in (v.get('wrong') or {}).items():
      if '<b>' not in w:e.append(f'wrong {c} ไม่มีตัวหนา')
    for f in ('summary','variants'):
      if f in v:
        for i,x in enumerate(v[f]):
          if '<b>' not in x:e.append(f'{f}[{i}] ไม่มีตัวหนา')
    if e:n+=1;print(k,' · '.join(e))
print('BOLD OK' if not n else f'ไม่ผ่าน {n} ข้อ')
sys.exit(1 if n else 0)
