# python3 kit78/gate_case.py /tmp/case.json parts/meqaudit/patch_sa_c*.json → ต้อง OK 0 (MEQ แบบเคส)
import json,re,sys
A=json.load(open(sys.argv[1]));E=[];seen=set()
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s if isinstance(s,str) else ' '.join(s or []))).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
BAN=re.compile(r'นอกสไลด์|ถ้าโจทย์|จะถูกถ้า\s*คำถาม|ผู้ป่วยรายนี้|คนไข้รายนี้|ข้อ\s*\d')
LIM={'trap':(150,420),'summary':(600,1050),'opinion':(150,480),'variants':(320,560),'mnemonic':(15,220)}
for p in sys.argv[2:]:
  for k,v in json.load(open(p)).items():
    e=lambda m:E.append(f'{p.split("/")[-1]} {k}: {m}')
    if k in seen:e('ซ้ำ')
    seen.add(k)
    if '#' in k:
      if not any(s['key']==k for c in A.values() for s in c['subs']):e('key ผิด')
      if set(v)-{'exp'}:e('ข้อย่อยแก้ได้แค่ exp')
      n=len(T(v.get('exp','')))
      if n<380:e(f'exp ยาว {n} (≥380)')
    else:
      if k not in A:e('key ผิด');continue
      if set(v)-{'interp','approach'}!=set(LIM):e(f'ต้องมีช่อง {sorted(LIM)} (มี {sorted(v)})')
      for f,(a,b) in LIM.items():
        x=v.get(f,'');L=x if isinstance(x,list) else [x];n=sum(len(T(y)) for y in L)
        if not a<=n<=b:e(f'{f} ยาว {n} ({a}–{b})')
        if any('<b>' not in y for y in L):e(f'{f} มีบรรทัดไม่มีตัวหนา')
      if len(v.get('summary',[])) not in (6,7):e('summary 6–7 bullet')
      if len(v.get('variants',[]))!=4 or any('→' not in x for x in v.get('variants',[])):e('variants 4 ข้อ มี →')
    s=json.dumps(v,ensure_ascii=False);b=BAN.findall(s)
    if b:e(f'คำต้องห้าม {sorted(set(b))}')
    if re.search(r'<(?!/?(b|i|u|p|br|ul|ol|li|sup|sub|small|table|tr|td|th|div|span)\b)',s):e('ใช้ &lt; แทน <')
print('\n'.join(E) if E else 'OK',len(E));sys.exit(1 if E else 0)
