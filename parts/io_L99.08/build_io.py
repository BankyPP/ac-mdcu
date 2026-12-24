# สร้าง Round I/O L99.08 Brain Tumors → data_subspe/io.js (แทนที่ doc L99.08 เดิมถ้ามี) · python3 parts/io_L99.08/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L99.08')
from io_gl import load,save
from refs import RF
D='parts/io_L99.08/'; UPD='2026-12-11'
PAGES=[
('L99.08-1','General concept · classification (primary: neuroepithelial · cranial nerve/meninges · germ cell · lymphoma · sellar · cyst/tumor-like · secondary: local extension · metastasis) · benign ก็ตายได้ · location สำคัญเท่า behavior'),
('L99.08-2','Clinical presentation: ICP สูง (morning headache · vomiting · papilledema) · deficit · seizure/neuralgia · hydrocephalus · หัวโต · herniation (uncal · tonsillar) · endocrine · papilledema vs optic atrophy'),
('L99.08-3','Investigation (MRI + Gd = gold standard) · stereotactic biopsy · surgery (curative · maximal safe resection · internal/external decompression · CSF shunt) · radiotherapy (SRS · SRT) · chemotherapy (temozolomide)'),
('L99.08-4','Glioma: astrocytoma · oligodendroglioma · ependymoma · glioblastoma · WHO 2021 (4 กลุ่ม) · pilocytic astrocytoma · malignant glioma (butterfly)'),
('L99.08-5','Ependymoma · Medulloblastoma · Pineal region tumors (germinoma · Parinaud syndrome)'),
('L99.08-6','Meningioma (arachnoid cap cell · convexity · parasagittal · skull base) · Acoustic tumor = vestibular schwannoma'),
('L99.08-7','Pituitary tumors (vision · endocrine · ICP) · Prolactinoma · Cushing disease (IPSS) · Acromegaly · Transsphenoidal surgery'),
('L99.08-8','Craniopharyngioma (Rathke pouch · cystic + calcified) · Metastasis (lung · breast · grey–white junction · edema · Sx vs RT/SRS)'),
('L99.08-9','สรุปรวมบท L99.08 · ก้อนไหนอยู่ไหน · ตัวเลขที่ต้องจำ · จุดต่าง/แก้/เสริม · guideline ล่าสุด'),
]
LEG=('<span><span class="imp">ตัวแดง</span> = ไฮไลต์ชมพู/กรอบเหลืองบนสไลด์</span>'
 '<span><span class="hw">ตัวเอียงม่วง</span> = ลายมือในไฟล์ (เหลือง/ขาว ไทย+อังกฤษ · น้ำเงินบางหน้า)</span>'
 '<span>ไม่พบดาว/สามเหลี่ยม/วงกลมเขียวของคณะ และไม่มีกากบาท → ทุกหน้าถือเป็น "สำคัญ" · p11 = ภาพถ่ายจอสไลด์ WHO 2021 ที่ฉายในห้อง · p26 = Thank you</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/รูป → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip x">✏ แก้</span> = แก้ข้อมูลที่ผิด · <span class="chip d">! ต่าง</span> = สไลด์/ลายมือต่างจาก guideline ล่าสุด (เขียนทั้งสองแบบ) · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = เนื้อหา guideline ท้ายกล่อง</span>'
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
    h=re.sub(r'\[\[([A-Z]+)\]\]',rep,h)
    assert '[[' not in h
    for k in re.findall(r'\{\{IMG:([^}]+)\}\}',h): assert os.path.exists(f'img/{k}.jpg'),k
    p={'id':pid,'title':title,'topics':['Neurosurgery'],'rev':1,'upd':UPD,'html':h}
    if refs: p['refs']=refs
    return p
doc={'code':'L99.08','kind':'L','title':'Brain Tumors',
 'src':'L99.08 Brain Tumors — นพ.รุ่งศักดิ์ ศิวานุวัฒน์ (Neurosurgery) · L26_Brain_Tumors_jodx78.pdf · 26 หน้า สไลด์ละหน้า (ไฮไลต์ชมพู + กรอบเหลือง + ลายมือเหลือง/ขาว/น้ำเงิน) · เบลอชื่อ/ข้อมูลผู้ป่วยบนฟิล์ม p8, p10, p15, p19, p25 · ทำ Round I/O ครบทั้งไฟล์ 11 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L99.08']
i=next((k for k,x in enumerate(d['docs']) if x['code']=='L99.07'),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']])
