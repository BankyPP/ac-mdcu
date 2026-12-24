# สร้าง Round I/O L29.2 Prostate cancer → data_subspe/io.js (แทนที่ doc L29.2 เดิมถ้ามี) · python3 parts/io_L29.2/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L29.2')
from io_gl import load,save
from refs import RF
D='parts/io_L29.2/'; UPD='2026-12-19'
PAGES=[
('L29.2-1','สไลด์มุกเปิดคาบ (p2–3) · สถิติ · อุบัติการณ์ตามเชื้อชาติ/ภูมิภาค · ไทย/รพ.จุฬาฯ · risk factors (อายุ · ครอบครัว · เชื้อชาติ · อาหาร)'),
('L29.2-2','การคัดกรอง: ACS · ESMO · ACP · shared decision · Thailand Urological Association · general practice (DRE · PSA · TRUS-biopsy)'),
('L29.2-3','การวินิจฉัย: presentation · DRE · serum PSA · TRUS · histology (Gleason/ISUP) · zones · biopsy scheme · repeat/stop biopsy · PI-RADS'),
('L29.2-4','การรักษาตามระยะ (localized · locally advanced · metastatic) · lead-time bias · RP/RT/brachytherapy · hormonal therapy · palliative/CRPC · สรุปรวมบท'),
]
LEG=('<span><span class="imp">ตัวแดง</span> = ไฮไลต์ม่วง (ตัวกลายเป็นชมพู) / ชมพูบนสไลด์</span>'
 '<span><span class="hw">ตัวเอียงม่วง</span> = ลายมือในไฟล์ (ครีม/ขาว เป็นหลัก · น้ำเงินเข้ม p7 p12 p40) · กรอบ/วงกลม/ขีดเส้นใต้สีครีม = เน้นด้วยมือ</span>'
 '<span><b>p2–p3 = สไลด์มุก</b> (แบบทดสอบจิตวิทยา + เฉลย) ไม่ใช่เนื้อหา ไม่ต้องเน้น · p44 การ์ตูนให้กำลังใจ · p19 หน้าคั่น · ไม่พบดาว/สามเหลี่ยม/วงกลมเขียวหรือกากบาทคณะ → ทุกหน้าที่เป็นเนื้อหาถือเป็น "สำคัญ"</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/รูป → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip x">✏ แก้</span> = แก้ข้อมูลที่ผิด · <span class="chip d">! ต่าง</span> = สไลด์/ลายมือต่างจาก guideline ล่าสุด (สไลด์ชุดนี้ใช้ข้อมูลปี 2000–2005 จึงต่างหลายจุด) · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = EAU Prostate Cancer 2026 · NCCN v5.2026 · AUA/ASTRO 2026 · AUA/SUO Early Detection 2026 · ACS Screening 2026</span>'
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
    p={'id':pid,'title':title,'topics':['Urology'],'rev':1,'upd':UPD,'html':h}
    if refs: p['refs']=refs
    return p
doc={'code':'L29.2','kind':'L','title':'URO · Prostate Cancer',
 'src':'L29.2 Prostate Cancer — Julin Opanuraks, M.D. (King Chulalongkorn Memorial Hospital) · L33.2_Prostate_cancer_jodx78.pdf · 49 หน้า + ไฮไลต์ + ลายมือ · ทำ Round I/O ครบทั้งไฟล์ 19 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L29.2']
codes=[x['code'] for x in d['docs']]
def key(c):
    m=re.match(r'([A-Z]+)(\d+)(?:\.(\d+))?',c); o='LRTN'.find(m.group(1)) if m else 9
    return (o if o>=0 else 9,int(m.group(2)) if m else 0,int(m.group(3) or 0) if m else 0)
i=next((k for k,x in enumerate(d['docs']) if key(x['code'])>key('L29.2')),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']],'at',i)
