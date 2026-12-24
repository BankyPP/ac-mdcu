# python3 parts/sigyne/y5/chkmeq.py meq_*.json
import json,sys,re,os
T=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s if isinstance(s,str) else ' '.join(s or []))).replace('&lt;','<').replace('&gt;','>').strip()
IM={x[:-4] for x in os.listdir('si/img')};E=[];n=m=0;seen=set()
BAN=re.compile(r'นอกสไลด์|ถ้าโจทย์|จะถูกถ้า\s*คำถาม|ผู้ป่วยรายนี้|คนไข้รายนี้|ข้อ\s*\d')
LIM=dict(interp=(120,220),trap=(150,420),summary=(600,1050),opinion=(150,480),variants=(320,560),mnemonic=(15,220))
for p in sys.argv[1:]:
  for c in json.load(open(p)):
    n+=1;k=f"{c.get('ro')}|{c.get('orig')}";e=lambda x:E.append(k+': '+x)
    if k in seen:e('ซ้ำ')
    seen.add(k);sa=c.get('sa')
    if set(c)-set('set ro file sec sa page orig title stem gray tags parts interp approach trap summary opinion mnemonic variants guide notes img kimg'.split()):e('ช่องไม่รู้จัก '+str(set(c)))
    if c.get('set')!='SI133' or c.get('file')!='GYN133R' or c.get('sec')!=('Long answer (SEQ)' if sa else 'Case (MEQ)'):e('set/file/sec ผิด')
    for f in 'page orig stem gray tags parts guide notes'.split()+([] if sa else ['title','approach']):
      if not c.get(f):e('ขาด '+f)
    for f,(a,b) in LIM.items():
      v=c.get(f) or '';l=len(T(v)) if isinstance(v,str) else sum(len(T(x)) for x in v)
      if not a<=l<=b:e(f'{f} ยาว {l} ({a}–{b})')
      for x in ([v] if isinstance(v,str) else v):
        if '<b>' not in x:e(f'{f} ไม่มีตัวหนา: {T(x)[:30]}')
        if BAN.search(x):e(f'{f} คำต้องห้าม {BAN.search(x)[0]}')
    if len(c.get('summary') or [])not in(6,7):e('summary 6–7')
    if len(c.get('variants') or [])!=4 or any('→' not in x for x in c['variants']):e('variants 4 มี →')
    for pi,q in enumerate(c['parts']):
      if pi and not q.get('info'):e(f'part {pi+1} ไม่มี info')
      for si,s in enumerate(q['subs']):
        m+=1;w=f'P{pi+1}.{si+1} '
        for f in 'gray q tags marks ctx qx rubric key kimg ans exp points kw'.split():
          if not s.get(f):e(w+'ขาด '+f)
        l=len(T(s.get('exp','')))
        if not 380<=l<=1500:e(w+f'exp ยาว {l}')
        if '<b>ที่ไฟล์เขียน:</b>' not in s.get('exp',''):e(w+'exp ไม่จบด้วย ที่ไฟล์เขียน:')
        if BAN.search(s.get('exp','')):e(w+'exp คำต้องห้าม '+BAN.search(s['exp'])[0])
        if not all(x in s.get('rubric','') for x in('ได้','บางส่วน','ไม่ได้')):e(w+'rubric')
        for x in s.get('kimg',[]):
          if x not in IM:e(w+'ไม่มีรูป '+x)
        P,K=s.get('points',[]),s.get('kw',[])
        if len(P)!=len(K):e(w+f'kw {len(K)} ≠ points {len(P)}')
        for a,b in zip(P,K):
          if isinstance(a,str):
            if not isinstance(b,list) or not all(isinstance(x,str) for x in b):e(w+'kw ของ string ต้อง [regex]')
          elif len(b)!=len(a['any']) or not all(isinstance(x,list) for x in b):e(w+'kw ของ any ต้อง [[…]] เท่าจำนวน any')
          for r in re.findall(r'"((?:[^"\\]|\\.)*)"',json.dumps(b,ensure_ascii=False)):
            try:re.compile(json.loads('"'+r+'"'))
            except Exception:e(w+'regex '+r)
    j=json.dumps(c,ensure_ascii=False)
    if '`' in j:e('backtick')
    if re.search(r'<(?!/?(b|i|u|p|br|ul|ol|li|sup|sub|small|table|tr|td|th|div|span)\b)',j):e('< ที่ไม่ใช่แท็ก')
print('\n'.join(E) if E else 'OK',len(E),'· ข้อ',n,'ข้อย่อย',m);sys.exit(1 if E else 0)
