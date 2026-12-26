#!/usr/bin/env python3
"""python3 kit78/gate_case_stem.py <dump> <แพตช์.json …> [--range a-b]  → ตรวจ parts/station_case (kit78/BRIEF_STEM.md) · ❌ = ต้องแก้ · ⚠ = อ่านแล้วตัดสินเอง"""
import json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from case_keep import keep
A=json.load(open(sys.argv[1]));F=[x for x in sys.argv[2:] if x.endswith('.json')];K=list(A)
P={};bad=[];warn=[]
for f in F:
    for k,v in json.load(open(f)).items():
        if k in P:bad.append(f'{k}: ซ้ำสองไฟล์')
        P[k]=v
if '--range' in sys.argv:
    a,b=map(int,sys.argv[sys.argv.index('--range')+1].split('-'));m=[k for k in K[a:b+1] if k not in P]
    if m:bad.append(f'ขาด {len(m)} ข้อ: '+', '.join(m[:8]))
if '--all' in sys.argv:
    m=[k for k in K if k not in P]
    if m:bad.append(f'ขาด {len(m)} ข้อ: '+', '.join(m[:20]))
st=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',str(s or ''))).replace('&lt;','<').replace('&gt;','>').strip()
TH=re.compile('[\u0e00-\u0e7f]')
AGE=re.compile(r'\d+[- ](?:year|month|week|day|hour|minute)s?[- ]old|newborn|neonate|\bterm (?:male|female|baby|infant)|gestation',re.I)
tok=lambda s:{t for t in re.split(r'[^0-9A-Za-z\u0e00-\u0e7f%.≥≤]+',st(s).lower()) if len(t)>=3}
for k,v in P.items():
    if k not in A:bad.append(f'{k}: ไม่มี key นี้');continue
    q=A[k];v=keep(q,v);S=[s for p in q['parts'] for s in p['subs']];c=st(v.get('c'));E=lambda m:bad.append(f'{k}: {m}');W=lambda m:warn.append(f'{k}: {m}')
    if TH.search(c):E('เคสมีภาษาไทย')
    if not 60<=len(c)<=1100:E(f'เคสยาว {len(c)} (60–1100)')
    if '?' in c:E('เคสมีเครื่องหมายคำถาม — คำถามต้องอยู่ใน s')
    if re.search(r'<br>\s*\d+(\.\d+)?[.)]\s',v.get('c','')):E('เคสยังมีรายการคำถามเป็นข้อ ๆ')
    if not AGE.search(c) and not v.get('nc'):E('เคสไม่มีอายุผู้ป่วย (ข้อที่ไม่ใช่เคสจริง ๆ ใส่ "nc":"เหตุผล")')
    if len(q['parts'])>1:   # เคสทีละ Part: เคสข้างบนห้ามบอกข้อมูลใหม่ (info) ของ Part ถัดไป
        inf=' '.join(st(p.get('info')) for p in q['parts'][1:]);o0=st(q['stem'])
        w=[t for t in tok(inf) if (re.search(r'\d',t) or len(t)>=6) and t in tok(c) and t not in tok(o0)]
        if len(w)>=2:W('เคสอาจบอกข้อมูลของ Part ถัดไปล่วงหน้า: '+' '.join(w[:10]))
    if v.get('img',q.get('img')) and not re.search(r'shown|picture|image|photograph|radiograph|film|below|provided|displayed',c+' '.join(st(x if isinstance(x,str) else x[0]) for x in v['s']),re.I):E('ข้อมีรูป แต่โจทย์ไม่บอกว่ามีรูป')
    for i,t in (v.get('info') or {}).items():
        if not i.isdigit() or not 2<=int(i)<=len(q['parts']) or not q['parts'][int(i)-1].get('info'):E(f'info: ไม่มีข้อมูลใหม่ใน Part {i}')
        elif TH.search(st(t)):E(f'info {i} มีภาษาไทย')
    used=[];nx=0;ch={}
    for x in v['s']:
        t=x if isinstance(x,str) else x[0];p=st(t)
        if isinstance(x,str):nx+=1;fr=nx
        else:
            fr=x[1];nx=max(nx,fr)
            if len(x)!=5:E('ข้อย่อยที่แยกต้องเป็น [คำถาม, from, คะแนน, [pts], ans]');continue
            ch.setdefault(fr,[]).append(x)
        used.append(fr)
        if TH.search(p):E(f'คำถามมีภาษาไทย: {p[:50]}')
        if len(p)<25 or len(p.split())<4:E(f'คำถามสั้นไป: {p}')
        if not re.search(r'[.?)]$',p):E(f'คำถามไม่จบประโยค: {p[-40:]}')
        if re.match(r'^(SA )?\d+(\.\d+)?[.) ]',p):E(f'อย่าใส่เลขข้อ ระบบใส่เอง: {p[:30]}')
    if used!=sorted(used) or set(used)!=set(range(1,len(S)+1)):E(f'ข้อย่อยเดิมมี {len(S)} แต่ใช้ {used}');continue
    for i in ch:
        if used.count(i)!=len(ch[i]):E(f'ข้อย่อย {i} ปนแบบเต็มกับแบบแยก')
        s=S[i-1];n=len(s.get('points') or [])
        if len(ch[i])<2 and len(S)>=1:W(f'ข้อย่อย {i} ใช้แบบแยกแต่มีลูกเดียว (คำตอบถูกเขียนใหม่)')
        if abs(sum(x[2] for x in ch[i])-s['marks'])>.01 and not(s['marks']<len(ch[i]) and all(x[2]==1 for x in ch[i])):E(f"คะแนนรวม {sum(x[2] for x in ch[i])} ≠ เดิม {s['marks']}")
        ps=[p for x in ch[i] for p in x[3]]
        for p in ps:
            if isinstance(p,int):
                if not 0<=p<n:E(f'ไม่มี point {p}')
            elif not(isinstance(p,list) and len(p)==2 and isinstance(p[0],str) and isinstance(p[1],list) and p[1]):E('point ใหม่ต้องเป็น ["ข้อความ",["คำสำคัญ",…]]')
        if any(not x[3] for x in ch[i]):E('ข้อย่อยที่แยกต้องมี point อย่างน้อย 1')
        ms=[p for p in range(n) if p not in ps]
        if ms and not v.get('dp'):E(f'point เดิมหาย {ms} (ถ้าแทนด้วย point ใหม่ที่ละเอียดกว่า ใส่ "dp":1)')
        o=tok(s['ans']);nw=set().union(*(tok(x[4]) for x in ch[i]));lo=[t for t in o if t not in nw]
        if o and len(lo)/len(o)>.15:E(f'คำตอบเดิมหาย {len(lo)}/{len(o)}: '+' '.join(lo[:14]))
        for x in ch[i]:
            if '<b>' not in x[4]:E('คำตอบที่แยกไม่มีตัวหนา')
            if x[4].count('<b>')!=x[4].count('</b>'):E('แท็ก <b> ไม่ครบคู่')
    for f,l in (v.get('rx') or {}).items():
        for o,_ in l:
            if o not in str(q.get(f) or ''):E(f'rx.{f}: หาไม่เจอ "{o[:40]}"')
    old=st(re.sub(r'(?:^|<br>)\s*(SA )?\d+(\.\d+)?[.)]?\s','<br>',q.get('stem') or ''));al=c+' '+' '.join(st(x if isinstance(x,str) else x[0]) for x in v['s'])
    mn=[n for n in re.findall(r'\d+(?:\.\d+)?',old) if n not in al]
    if mn:W(f'ตัวเลขในโจทย์เดิมหายไป: {mn[:8]}')
    if re.search(r'ไม่มีประวัติ|ไม่ให้ประวัติ|ไม่บอกอายุ|ไม่มีเคส|ไม่ให้อายุ|ไม่มีข้อมูลผู้ป่วย',str(q.get('interp'))+str(q.get('trap'))) and not v.get('rx'):W('interp/trap บอกว่าโจทย์ไม่มีประวัติ → ใส่ rx แก้ให้ตรงเคสใหม่')
    for s in S:
        for j in (s.get('crit') or [])[:1]:
            kw=(s.get('kw') or [[]]*9)[j] if j<len(s.get('kw') or []) else []
            for w in kw:
                if isinstance(w,str) and len(w)>4 and not TH.search(w):
                    try:
                        if re.search(w,c,re.I) and not re.search(w,old,re.I):W(f'เคสอาจบอกคำตอบ: "{w}"');break
                    except re.error:pass
print('\n'.join('❌ '+x for x in bad[:80]));print('\n'.join('⚠ '+x for x in warn[:80]))
print(f'ตรวจ {len(P)} ข้อ · ❌ {len(bad)} · ⚠ {len(warn)}');sys.exit(1 if bad else 0)
