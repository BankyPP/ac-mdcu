# สร้าง Round I/O L32 Common pediatric urologic problems → data_subspe/io.js (แทนที่ doc L32 เดิมถ้ามี) · python3 parts/io_L32/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L32')
from io_gl import load,save
from refs import RF
D='parts/io_L32/'; UPD='2026-12-12'
PAGES=[
('L32-1','Phimosis (นิยาม · physiologic vs pathologic · 4 ขวบ 90% · hygiene/รอ · steroid 4–8 wk · ballooning · circumcision · neonatal circumcision ข้อดี/ภาวะแทรกซ้อน) · Paraphimosis (emergency · manual reduction · dorsal slit)'),
('L32-2','Hypospadias (3 findings · anterior/middle/posterior 50/30/20 · ผลกระทบ · repair 6–12 เดือน · inner prepuce flap · ห้าม neonatal circumcision)'),
('L32-3','Disorder of sex development (presentation · micropenis · classification 46XX/46XY/sex chromosome/ovotesticular · evaluation · salt-wasting CAH · MDT gender assignment)'),
('L32-4','Vesicoureteral reflux (antireflux mechanism · primary vs secondary · US/VCUG/DMSA · grading I–V · renal scar · prophylaxis · spontaneous resolution · reimplantation)'),
('L32-5','Ureteropelvic junction obstruction (antenatal HN · presentation · US + diuretic renogram · intrinsic/crossing vessel/secondary VUR · conservative DRF > 40% · pyeloplasty) · สรุปรวมบท · ตัวเลข · จุดต่าง · guideline ล่าสุด'),
]
LEG=('<span><span class="imp">ตัวแดง</span> = ไฮไลต์ม่วงบนสไลด์</span>'
 '<span><span class="hw">ตัวเอียงม่วง</span> = ลายมือในไฟล์ (น้ำเงิน ไทย+อังกฤษ) · ★ = ดาววาดมือ (★ น้ำเงิน p21 · ★ แดง p42) · วงรีแดงวาดมือ p26</span>'
 '<span>ไม่พบดาว/สามเหลี่ยม/วงกลมเขียวที่พิมพ์มากับสไลด์ และไม่มีกากบาท → ทุกหน้าถือเป็น "สำคัญ" · p3, p15, p20, p28, p38, p54 = หน้าคั่นหัวข้อ · p43 = p42 และ p63 = p58 (เผยทีละส่วน)</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/รูป → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip x">✏ แก้</span> = แก้ข้อมูลที่ผิด · <span class="chip d">! ต่าง</span> = สไลด์/ลายมือต่างจาก guideline ล่าสุด (เขียนทั้งสองแบบ) · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = เนื้อหาจาก guideline ฉบับล่าสุด (EAU Paediatric Urology 2026 · AAP UTI 2026 · AUA VUR 2017)</span>'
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
doc={'code':'L32','kind':'L','title':'Common pediatric urologic problems',
 'src':'L32 Common pediatric urologic problems — พญ.ชนาธี บุณยรัตเวช (Urology) · L32_Ped_urology_78.pdf · 66 หน้า สไลด์ละหน้า (ไฮไลต์ม่วง + ลายมือน้ำเงิน + ดาว/วงแดงวาดมือ) · ฟิล์มไม่มีข้อมูลผู้ป่วย · ทำ Round I/O ครบทั้งไฟล์ 12 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L32']
i=next((k for k,x in enumerate(d['docs']) if x['code']=='R01'),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']])
