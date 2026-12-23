# python3 kit78/gate_sa.py /tmp/sa.json parts/meqaudit/patch_sa_*.json → ต้อง OK 0 (short answer MEQ ระดับเดียวกับ Subspe 78 เท่าที่ช่องมี)
import json,re,sys
A=json.load(open(sys.argv[1]));E=[];seen={}
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s if isinstance(s,str) else ' '.join(s or []))).replace('&lt;','<').replace('&gt;','>').replace('&amp;','&').strip()
BAN=re.compile(r'นอกสไลด์|ถ้าโจทย์|จะถูกถ้า\s*คำถาม|ผู้ป่วยรายนี้|คนไข้รายนี้|ข้อ\s*\d')
LIM={'interp':(120,220),'trap':(130,260),'summary':(550,950),'opinion':(120,280),'variants':(300,460),'mnemonic':(15,200)}
for p in sys.argv[2:]:
  for k,v in json.load(open(p)).items():
    e=lambda m:E.append(f'{p.split("/")[-1]} {k}: {m}')
    if k in seen:e('ซ้ำกับ '+seen[k])
    seen[k]=p
    if '#' in k:
      c=k.rsplit('#',1)[0]
      if c not in A or not any(s['key']==k for s in A[c]['subs']):e('key ผิด')
      if set(v)-{'exp','ans','flag'}:e(f'ช่องไม่อนุญาต {set(v)-{"exp","ans","flag"}}')
      if 'exp' in v:
        n=len(T(v['exp']))
        if n<380 or n>1500:e(f'exp ยาว {n} (380–1500)')
        if '<b>' not in v['exp']:e('exp ไม่มีตัวหนา')
    else:
      if k not in A:e('key ผิด');continue
      if set(v)!=set(LIM):e(f'ต้องมีช่อง {sorted(LIM)} พอดี (มี {sorted(v)})')
      for f,(a,b) in LIM.items():
        if f in v:
          n=sum(len(T(x)) for x in v[f]) if isinstance(v[f],list) else len(T(v[f]))
          if not a<=n<=b:e(f'{f} ยาว {n} ({a}–{b})')
          for x in (v[f] if isinstance(v[f],list) else [v[f]]):
            if '<b>' not in x:e(f'{f} ไม่มีตัวหนา: {x[:30]}')
      if len(v.get('summary',[])) not in (5,6,7):e('summary ต้อง 5–7 bullet')
      if len(v.get('variants',[]))!=4 or any('→' not in x for x in v.get('variants',[])):e('variants ต้อง 4 ข้อ มี →')
    b=BAN.findall(json.dumps(v,ensure_ascii=False))
    if b:e(f'คำต้องห้าม {sorted(set(b))}')
    if re.search(r'<(?!/?(b|i|u|p|br|ul|ol|li|sup|sub|small|table|tr|td|th|div|span)\b)',json.dumps(v,ensure_ascii=False)):e('มี < ที่ไม่ใช่แท็ก ใช้ &lt;')
print('\n'.join(E) if E else 'OK',len(E));sys.exit(1 if E else 0)
