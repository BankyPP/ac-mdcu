# python3 kit78/bold.py <แพตช์.json> …  → ตรวจตัวหนา + เพดานความยาว (ผู้ใช้อนุมัติต้นแบบ 23 ธ.ค. 2026: kit78/EXAMPLES_APPROVED_23DEC.json) — ต้องได้ BOLD OK
# ทุกช่องต้องมี <b> (interp why trap opinion · ทุกช้อยผิด · ทุก bullet ของ summary/variants) · หนาเป็นวลีครบความหมาย ไม่หนาทั้งประโยค
import json,re,sys
T=lambda s:re.sub('<[^>]+>','',s).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&')
CAP={'interp':200,'why':600,'trap':230,'opinion':260};n=0
for p in sys.argv[1:]:
  for k,v in json.load(open(p)).items():
    e=[]
    for f in ('interp','why','trap','opinion'):
      if f in v:
        if '<b>' not in v[f]:e.append(f+' ไม่มีตัวหนา')
        if len(T(v[f]))>CAP[f]:e.append(f'{f} ยาว {len(T(v[f]))}>{CAP[f]}')
    for c,w in (v.get('wrong') or {}).items():
      if '<b>' not in w:e.append(f'wrong {c} ไม่มีตัวหนา')
      if len(T(w))>230:e.append(f'wrong {c} ยาว {len(T(w))}>230')
    for f,m in (('summary',950),('variants',420)):
      if f in v:
        for i,x in enumerate(v[f]):
          if '<b>' not in x:e.append(f'{f}[{i}] ไม่มีตัวหนา')
        if sum(len(T(x)) for x in v[f])>m:e.append(f'{f} ยาว {sum(len(T(x)) for x in v[f])}>{m}')
    if e:n+=1;print(k,' · '.join(e))
print('BOLD OK' if not n else f'ไม่ผ่าน {n} ข้อ')
sys.exit(1 if n else 0)
