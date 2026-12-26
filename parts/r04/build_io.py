#!/usr/bin/env python3
"""python3 parts/r04/build_io.py (root repo) — Round I/O R04 (types MEQ+OSCE) → data_subspe/io.js (แทน doc R04 เดิม)"""
import sys,re,os
sys.path[:0]=['tools','parts/r04']
from io_gl import load,save
import io_1,io_2,io_3,io_4,io_5
from io_lib import PAGES
P=[p.d for p in PAGES];P=[P[-1]]+P[:-1];bad=[]
for p in P:
    h=p['html'];e=lambda m:bad.append(p['id']+': '+m)
    if re.search(r'\[\[|\[X\]|\[GL\]|\[!\]',h):e('marker ค้าง')
    for k in re.findall(r'\{\{IMG:([^}]+)\}\}',h):
        if not os.path.exists(f'img/{k}.jpg'):e('ไม่มีรูป '+k)
    for t in 'div ul ol li table tr td th span b p i h3 sub'.split():
        a=len(re.findall(rf'<{t}(?=[\s>])',h));b=len(re.findall(f'</{t}>',h))
        if a!=b:e(f'<{t}> {a}/{b}')
    if re.search(r'<(?![/a-zA-Z])',h):e('< ดิบ')
    if '<p></p>' in h:e('p ว่าง')
    if '🎯' not in h:e('ไม่มีกล่องตอบสอบ')
if bad:print('\n'.join(bad));sys.exit(1)
LEG=('<span>เนื้อหาปกติ = จากไฟล์ (ตัวพิมพ์)</span><span><span class="hw">ตัวเอียง</span> = ลายมือในไฟล์</span><span><span class="chip g">📖 อธิบาย</span> = อธิบายเพิ่มนอกไฟล์</span><span><span class="chip gl">📘 Guideline</span> = guideline ฉบับล่าสุด</span><span><span class="warn">! ต่าง</span> = ไฟล์ขัดกันเองหรือขัด guideline</span><span><span class="chip o">📝 recall</span> = ข้อสอบจริงที่จดไว้ในไฟล์</span><span>pN = หน้า PDF</span>')
D=dict(code='R04',kind='R',title='OSCE + MEQ (2)',types=['MEQ','OSCE'],src='ไฟล์ OSCE + MEQ (2) 79 หน้า (ตัวพิมพ์ + ภาพ + ลายมือ) · p5–30 หัตถการ ไหม เครื่องมือ ตรวจร่างกาย ซักประวัติ · p31–62 spot diagnosis + order · p63–79 film · รูป img/r04_*',upd='2026-12-27',legend=LEG,pages=P)
f='data_subspe/io.js';head,d=load(f)
if ' R04 OSCE + MEQ (2)' not in head:
    head=head.replace('   N โน้ตวอร์ด Subspe Sx','   R04 OSCE + MEQ (2) (types:["MEQ","OSCE"], 27 ธ.ค. 2026): R04-0 ภาพรวม+จุดต่าง · P1 · U1 · T1 · E1 · H1 · S1–S6 · O1 (order) · I1–I3 · ต้นฉบับ parts/r04/io_*.py → build_io.py\n   N โน้ตวอร์ด Subspe Sx',1)
old=[i for i,x in enumerate(d['docs']) if x['code']=='R04']
if old:
    pv={p['id']:p for p in d['docs'][old[0]]['pages']}
    for p in P:
        o=pv.get(p['id'])
        if o: p['rev']=o['rev']+(o['html']!=p['html'] or o['refs']!=p['refs'])
    d['docs'][old[0]]=D
else: d['docs'].insert(max(i for i,x in enumerate(d['docs']) if x['code']=='R03')+1,D)
save(f,head,d)
for p in P:print(p['id'],len(p['html']),'refs',len(p['refs']),'rev',p['rev'])
