# สร้าง Round I/O L30 COLO · Colorectal Cancer → data_subspe/io.js (แทนที่ doc L30 เดิมถ้ามี) · python3 parts/io_L30/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L30')
from io_gl import load,save
from refs import RF
D='parts/io_L30/'; UPD='2026-12-19'
PAGES=[
('L30-1','เคสนำ (ชาย 60 ปี ถ่ายเป็นเลือด + mass 7 cm fixed) · อุบัติการณ์ · risk factors (FAP · Lynch/HNPCC · epigenetic · lifestyle) · carcinogenesis 3 pathways'),
('L30-2','อาการ · DRE · colonoscopy · pedunculated/sessile polyp · ESD · investigation (CEA · CT · MRI) · AJCC 8th TNM + stage + prognosis'),
('L30-3','การรักษามะเร็งลำไส้ใหญ่ (colon): หลักผ่าตัด · CME + central ligation · embryological plane · extended right colectomy/sigmoidectomy · en bloc · open vs laparoscopic'),
('L30-4','มะเร็งไส้ตรง (rectum): LAR · coloanal (ISR) · APR · TME (Heald) · surgical options ตามตำแหน่ง · proximal/distal/lateral (CRM) margin'),
('L30-5','Multimodality: ESMO algorithm · dMMR + PD-1 blockade (NEJM 2022) · TNT · เคส EMVI+/threatened CRM → CCRT → TME · robotic LAR (ROLARR · COLRAR · REAL) · ต้นทุน'),
('L30-6','Follow-up · mode of recurrence · treatment of metastasis (hepatectomy · RFA · ovarian/peritoneal) · awareness/screening · สรุปรวมบท'),
]
LEG=('<span><span class="imp">ตัวแดง</span> = ขีดเส้นแดงทับ / ไฮไลต์ชมพูบนสไลด์</span>'
 '<span><span class="hw">ตัวเอียงม่วง</span> = ลายมือในไฟล์ (น้ำเงินเข้ม + ขาว) · วงรี/ลูกศร/ขีดเส้นใต้ = เน้นด้วยมือ</span>'
 '<span><b>ไม่มีสัญลักษณ์คณะ</b> (ดาว/สามเหลี่ยม) → ทุกหน้าที่เป็นเนื้อหาถือเป็น "สำคัญ" · หน้ารูปล้วน/หน้าคั่น: p4 p12 p13 p18 p26 p56 p78 p90 · p2 = เคสนำ · p64–68 = เคส MRI → CCRT → TME</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/รูป → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip x">✏ แก้</span> = แก้ข้อมูลที่ผิด · <span class="chip d">! ต่าง</span> = สไลด์/ลายมือต่างจาก guideline ล่าสุด · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = NCCN Colon v3.2026 · NCCN Rectal v2.2026 · NCCN Genetic/Familial v1.2026 · ESMO Rectal 2025 · ESMO Colon 2020 + Express Update 2026 · ASCRS Colon 2022 / Rectal 2020 + 2023 · AJCC 8th (V9 colon/rectum ปี 2027) · USPSTF 2021 · ACS 2026</span>'
 '<span><span class="cr">p21</span> = หน้า PDF</span>')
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
    p={'id':pid,'title':title,'topics':['Colorectal & Anorectal'],'rev':1,'upd':UPD,'html':h}
    if refs: p['refs']=refs
    return p
doc={'code':'L30','kind':'L','title':'COLO · Colorectal Cancer',
 'src':'L30 Colorectal Cancer — Chucheep Sahakitrungruang, MD (Professor of Surgery, Chulalongkorn University) · L34_Colorectal_cancer_78.pdf · 90 หน้า + ขีดเส้นแดง + ลายมือน้ำเงิน/ขาว · ทำ Round I/O ครบทั้งไฟล์ 19 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L30']
def key(c):
    m=re.match(r'([A-Z]+)(\d+)(?:\.(\d+))?',c); o='LRTN'.find(m.group(1)) if m else 9
    return (o if o>=0 else 9,int(m.group(2)) if m else 0,int(m.group(3) or 0) if m else 0)
i=next((k for k,x in enumerate(d['docs']) if key(x['code'])>key('L30')),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']],'at',i)
