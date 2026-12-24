# สร้าง Round I/O L99.25 Urinary incontinence → data_subspe/io.js (แทนที่ doc L99.25 เดิมถ้ามี) · python3 parts/io_L99.25/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L99.25')
from io_gl import load,save
from refs import RF
D='parts/io_L99.25/'; UPD='2026-12-23'
PAGES=[
('L99.25-1','Definition · 4 ชนิดของ UI (stress/urgency/mixed/overflow) + continuous, transient DIAPPERS · History taking + ยา · Physical examination (stress test, DRE, S2–S4)'),
('L99.25-2','Stress UI (Q-tip, urodynamics, PFMT, mid-urethral sling, Burch) · Urgency UI & OAB (bladder training, antimuscarinic vs β3-agonist, Botox, neuromodulation)'),
('L99.25-3','Overflow UI (mimic SUI/UUI · คลำ bladder · catheterization · หาสาเหตุ) · Key takeaways · สรุปรวมบท'),
]
LEG=('<span>สไลด์ชุดนี้ <b>ไม่มีไฮไลต์และไม่มีลายมือ</b> · ไม่พบดาว/สามเหลี่ยม/วงกลมเขียวหรือกากบาท → ทุกหน้าถือเป็น "สำคัญ" · ตัวหนา = คำสำคัญ</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/ชื่อ → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip d">! ต่าง</span> = สไลด์ต่างจาก guideline ล่าสุด · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = EAU Female LUTS 2026 · AUA/SUFU OAB 2024 · AUA/SUFU SUI 2023 · AUA/GURS/SUFU IPT 2024</span>'
 '<span><span class="cr">p6</span> = หน้า PDF</span>')
def page(pid,title,n):
    h=open(D+f'p{n}.html',encoding='utf-8').read()
    refs=[];idx={}
    def rep(m):
        k=m.group(1)
        if k not in idx:
            t,u=RF[k]; r={'t':t}
            if u: r['u']=u
            refs.append(r); idx[k]=len(refs)
        return '{{R:%d}}'%idx[k]
    h=re.sub(r'\[\[([A-Z0-9]+)\]\]',rep,h)
    assert '[[' not in h
    for k in re.findall(r'\{\{IMG:([^}]+)\}\}',h): assert os.path.exists(f'img/{k}.jpg'),k
    p={'id':pid,'title':title,'topics':['Urology'],'rev':1,'upd':UPD,'html':h}
    if refs: p['refs']=refs
    return p
doc={'code':'L99.25','kind':'L','title':'URO · Urinary Incontinence',
 'src':'L99.25 Urinary Incontinence (A Simplified Overview) — Pea Pobpan, MD · L99.25_Urinary_Incontinence.pdf · 10 หน้า ไม่มีลายมือ · ทำ Round I/O ครบทั้งไฟล์ 23 ธ.ค. 2026 (code labor → มีไฟล์สรุป ไม่มีโจทย์ Unit)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L99.25']
codes=[x['code'] for x in d['docs']]
def key(c):
    m=re.match(r'([A-Z]+)(\d+)(?:\.(\d+))?',c); o='LRTN'.find(m.group(1)) if m else 9
    return (o if o>=0 else 9,int(m.group(2)) if m else 0,int(m.group(3) or 0) if m else 0)
i=next((k for k,x in enumerate(d['docs']) if key(x['code'])>key('L99.25')),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']],'at',i)
