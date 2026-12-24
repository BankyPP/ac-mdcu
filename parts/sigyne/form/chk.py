# python3 parts/sigyne/form/chk.py m_*.json
import json,sys,re
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s if isinstance(s,str) else ' '.join(s or []))).replace('&lt;','<').replace('&gt;','>').strip()
M=json.load(open('parts/sigyne/form/meta.json'));E=[];n=m=0;seen=set()
BAN=re.compile(r'นอกสไลด์|ถ้าโจทย์|จะถูกถ้า\s*คำถาม|ผู้ป่วยรายนี้|คนไข้รายนี้|ข้อ\s*\d')
LIM=dict(interp=(120,220),trap=(130,260),summary=(550,850),opinion=(120,280),variants=(300,460),mnemonic=(15,200))
for p in sys.argv[1:]:
  for c in json.load(open(p)):
    n+=1;k=c.get('id');e=lambda x:E.append(f'{k}: {x}')
    if k in seen:e('ซ้ำ')
    seen.add(k)
    if k not in M:e('id ไม่อยู่ใน meta');continue
    d=set(c)^set('id tags title stem gray subs interp trap summary opinion mnemonic variants guide notes'.split())
    if d:e(f'ช่องเกิน/ขาด {d}')
    for f in 'tags title stem subs guide notes'.split():
      if not c.get(f):e('ขาด '+f)
    if not set(c['tags'])<={'gyn','onco','repro'}:e('tags')
    if 'ที่ปรับในเว็บ:' not in c['notes']:e('notes ไม่มี ที่ปรับในเว็บ:')
    for f,(a,b) in LIM.items():
      v=c.get(f) or '';l=len(T(v)) if isinstance(v,str) else sum(len(T(x)) for x in v)
      if not a<=l<=b:e(f'{f} ยาว {l} ({a}–{b})')
      for x in ([v] if isinstance(v,str) else v):
        if '<b>' not in x:e(f'{f} ไม่มีตัวหนา: {T(x)[:30]}')
        if BAN.search(x):e(f'{f} คำต้องห้าม {BAN.search(x)[0]}')
    if len(c['summary'])not in(6,7):e('summary 6–7')
    if len(c['variants'])!=4 or any('→' not in x for x in c['variants']):e('variants 4 มี →')
    if 'คีย์' not in c['opinion']:e('opinion ไม่เอ่ยคีย์')
    if [s.get('sid') for s in c['subs']]!=M[k]['subs']:e(f"subs ต้องเป็น {M[k]['subs']} ตามลำดับ")
    for s in c['subs']:
      m+=1;w=f"sub {s.get('sid')} "
      d=set(s)^set('sid gray q tags marks ctx qx rubric key ans exp points kw'.split())
      if d:e(w+f'ช่องเกิน/ขาด {d}');continue
      for f in s:
        if not s[f]:e(w+'ว่าง '+f)
      l=len(T(s['exp']))
      if not 350<=l<=1000:e(w+f'exp ยาว {l} (350–1000)')
      if '<b>' not in s['exp']:e(w+'exp ไม่มีตัวหนา')
      if 'ที่ไฟล์เขียน' in s['exp']:e(w+'ห้ามใส่ ที่ไฟล์เขียน')
      for f in('exp','ctx','qx','ans'):
        if BAN.search(s[f]):e(w+f+' คำต้องห้าม '+BAN.search(s[f])[0])
      if not all(x in s['rubric'] for x in('<b>ได้</b>','<b>บางส่วน</b>','<b>ไม่ได้</b>')):e(w+'rubric')
      P,K=s['points'],s['kw']
      if len(P)!=len(K):e(w+f'kw {len(K)} ≠ points {len(P)}')
      for a,b in zip(P,K):
        fl=[b] if isinstance(a,str) else b
        if not isinstance(a,str) and len(b)!=len(a['any']):e(w+'kw any จำนวนไม่เท่า')
        for g in fl:
          if not isinstance(g,list) or not all(isinstance(x,str) for x in g):e(w+'kw โครงผิด');continue
          for r in g:
            try:re.compile(r)
            except Exception:e(w+'regex '+r)
          at=T(s['ans']) if isinstance(a,str) else None
          if at and not any(re.search(r,at,re.I) for r in g if True):e(w+f'kw ไม่จับคำตอบของตัวเอง: {a}')
    j=json.dumps(c,ensure_ascii=False)
    if '`' in j:e('backtick')
    if re.search(r'<(?!/?(b|i|u|p|br|ul|ol|li|sup|sub|small|table|tr|td|th|div|span)\b)',j):e('< ที่ไม่ใช่แท็ก')
print('\n'.join(E) if E else 'OK',len(E),'· ชิ้น',n,'subs',m);sys.exit(1 if E else 0)
