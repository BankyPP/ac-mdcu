# สร้าง Round I/O L33 PLASTIC · Cancer of Oral Cavity → data_subspe/io.js (แทนที่ doc L33 เดิมถ้ามี) · python3 parts/io_L33/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L33')
from io_gl import load,save
from refs import RF
D='parts/io_L33/'; UPD='2026-12-19'
PAGES=[
('L33-1','เคสนำ (ชาย 63 ปี painless ulcerative mass ลิ้นซ้าย) · ขอบเขต oral cavity · risk factors · field cancerization/second primary · potentially malignant disorders (leukoplakia · erythroplakia · oral submucous fibrosis)'),
('L33-2','อาการ · การตรวจช่องปาก · bimanual palpation · clinical evaluation · tissue biopsy · imaging · AJCC 8th staging (DOI · ENE)'),
('L33-3','Tumor behavior · treatment · หลักผ่าตัด (R0 · margin) · wide excision + neck dissection (RND/MRND · therapeutic/elective) · radiotherapy · chemotherapy · marginal mandibulectomy · free flap reconstruction'),
('L33-4','มะเร็งตามตำแหน่ง: lip · alveolar ridge · tongue · floor of mouth · buccal mucosa · retromolar trigone · hard palate (vs torus palatinus) · take home message · สรุปรวมบท'),
]
LEG=('<span><span class="imp">ตัวแดง</span> = ไฮไลต์แดงบนสไลด์ (ป้ายส้ม/เหลืองในภาพ = ป้ายเดิมของสไลด์)</span>'
 '<span><span class="hw">ตัวเอียงม่วง</span> = ลายมือในไฟล์ (ขาวเป็นหลัก · น้ำเงินที่ p41) · เส้นแดงแนวตั้ง p6 = ลากด้วยมือ</span>'
 '<span><b>ไม่มีสัญลักษณ์คณะ</b> → ทุกหน้าที่เป็นเนื้อหาถือเป็น "สำคัญ" · p2 = เคสนำ · p28–p34 = ภาพผ่าตัด/flap ไม่มีตัวพิมพ์ · p43 Thank You</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/รูป → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip x">✏ แก้</span> = แก้ข้อมูลที่ผิด · <span class="chip d">! ต่าง</span> = สไลด์/ลายมือต่างจาก guideline ล่าสุด · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = NCCN Head and Neck Cancers v3.2026 · AJCC 8th oral cavity (ยังไม่มี V9) · EHNS–ESMO–ESTRO SCCHN 2020 · WHO OPMD 2020/2021 · ADA Oral Cancer 2026</span>'
 '<span><span class="cr">p21</span> = หน้า PDF (part1 = p1–22 · part2 = p23–43 ใช้เลขต่อเนื่อง)</span>')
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
    p={'id':pid,'title':title,'topics':['Plastic & Reconstructive surgery'],'rev':1,'upd':UPD,'html':h}
    if refs: p['refs']=refs
    return p
doc={'code':'L33','kind':'L','title':'PLASTIC · Cancer of Oral Cavity',
 'src':'L33 Cancer of Oral Cavity — Pasu Promniyom, MD (Division of Plastic and Reconstructive Surgery, King Chulalongkorn Memorial Hospital) · L37_Intraoral_cancer_78_part1_p1-22.pdf + part2_p23-43.pdf · 43 หน้า + ไฮไลต์แดง + ลายมือขาว · ทำ Round I/O ครบทั้งไฟล์ 19 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L33']
def key(c):
    m=re.match(r'([A-Z]+)(\d+)(?:\.(\d+))?',c); o='LRTN'.find(m.group(1)) if m else 9
    return (o if o>=0 else 9,int(m.group(2)) if m else 0,int(m.group(3) or 0) if m else 0)
i=next((k for k,x in enumerate(d['docs']) if key(x['code'])>key('L33')),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']],'at',i)
