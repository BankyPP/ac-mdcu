#!/usr/bin/env python3
"""python3 kit78/pk_case.py /tmp/sc.json @a-b  → ดูข้อสำหรับเขียนเคส + คำถามข้อย่อยเต็ม (kit78/BRIEF_STEM.md)"""
import json,re,sys
d=json.load(open(sys.argv[1]));K=list(d);FULL='--full' in sys.argv
if sys.argv[2][0]=='@':a,b=map(int,sys.argv[2][1:].split('-'))
else:a=b=K.index(sys.argv[2]);FULL=1   # ใส่ KEY = ดูข้อเดียวแบบเต็ม
def T(s):return re.sub(r'\s+',' ',str(s or '')).strip()
def P(p):return p if isinstance(p,str) else f"{p.get('label','')}[{' / '.join(p.get('any',[]))}] need {p.get('need',1)}"
bare=re.compile(r'\b(answer|all|and)\b|–',re.I)
for i in range(a,min(b,len(K)-1)+1):
    k=K[i];q=d[k];S=[s for p in q['parts'] for s in p['subs']]
    print(f"\n@{i} KEY {k} | {q.get('topic')}{' มีอาจารย์' if q.get('ex') else ''}{' หัตถการ' if q.get('proc') else ''} | {'รูป '+','.join([q['img']] if isinstance(q['img'],str) else q['img']) if q.get('img') else 'ไม่มีรูป'}")
    for f,n in(('stem','โจทย์เดิม'),('gray','ไฟล์'),('imgNote','ใต้รูป'),('imgFull','คำอ่านรูป'),('imgAlt','คำบรรยายแทนรูป(โชว์ใต้โจทย์)'),('sp','บท sp'),('interp','interp')):
        if q.get(f):print(f'  {n}: {T(q[f])[:9999 if FULL or f=='stem' else 420 if f in('sp','gray','imgAlt') else 260]}')
    if FULL:print('  notes:',T(q.get('notes')))
    nq=len(re.findall(r'(?:^|<br>)\s*(?:SA )?(?:\d+(?:\.\d+)?|[A-Ea-e])[.)]\s',q['stem']))
    pt=[(n,p) for n,p in enumerate(q['parts'],1) for _ in p['subs']]
    if len(q['parts'])>1:print(f"  ⚑ เคสทีละ Part ({len(q['parts'])} Part) — เคสข้างบนโชว์ตั้งแต่ Part 1 ห้ามมีข้อมูลใหม่ของ Part หลัง")
    elif q.get('topic') is None:print('  ⚑ '+('short answer' if q.get('sa') else 'MEQ Part เดียว'))
    for j,s in enumerate(S,1):
        n,p=pt[j-1]
        if len(q['parts'])>1 and s is p['subs'][0]:print(f"  ── Part {n} · ข้อมูลใหม่ (ระบบโชว์เอง): {T(p.get('info')) or '-'}{' · รูปของ Part '+str(p['img']) if p.get('img') else ''}")
        if q.get('topic') is None and s.get('gray'):print(f"  [{j}] ไฟล์ถาม: {T(s['gray'])[:300]}")
        full=FULL or nq>len(S) or re.search(r'answer',s['q'],re.I) or len(s.get('points') or [])>1 and not q.get('proc') and q.get('topic') not in('hx','pe','proc') and re.search(r'\band\b|,|\+|–|/',s['q'])
        print(f"  [{j}] q: {T(s['q'])} | {s.get('marks')} คะแนน | pts: "+' ; '.join(f'{n}={P(p)[:9999 if full else 60]}' for n,p in enumerate(s.get('points') or [])))
        print('      ans'+(' (เต็ม)' if full else '')+':',T(s['ans']) if full else T(re.sub('<[^>]+>','',s['ans']))[:110])
