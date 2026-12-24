# สร้าง Round I/O L99.07 Cerebrovascular Disease → data_subspe/io.js (แทนที่ doc L99.07 เดิมถ้ามี) · python3 parts/io_L99.07/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L99.07')
from io_gl import load,save
from refs import RF
D='parts/io_L99.07/'; UPD='2026-12-10'
PAGES=[
('L99.07-1','Hemorrhagic stroke: ICH · SAH · IVH · สัดส่วน · case fatality · สาเหตุ (HYPERTENSION · AVM · aneurysm · tumor · coagulopathy · CAA · cavernoma · dAVF · post-infarct transformation)'),
('L99.07-2','Clinical presentation (sudden deficit · ICP↑ · seizure–AVM · headache–SAH) · อาการตามตำแหน่ง (basal ganglia · thalamus · cerebellum · brainstem) · initial assessment · routine labs'),
('L99.07-3','Imaging: CT ไม่ฉีดสี (gold standard acute) · CT contrast · CTA · MRI/MRA · DSA · วิวัฒนาการเลือดบน CT · ❌ MRI signal · ข้อบ่งชี้ cerebral angiography'),
('L99.07-4','ICH: ตำแหน่ง (lobar · basal ganglia · thalamus · cerebellum · pons) · หลอดเลือด perforating · long-term mortality · risk factors · hypertensive hemorrhage (lipohyalinosis · Charcot–Bouchard)'),
('L99.07-5','AVM (presentation · treatment · ICH ในเด็ก) · Cerebral amyloid angiopathy · Cavernoma'),
('L99.07-6','Sympathomimetics · Medications/coagulopathy · Tumors (primary · metastasis) · Dural AV fistula · Hemorrhagic infarct'),
('L99.07-7','Progression of hematoma (growth ใน 6 ชม.แรก) · ICH volume ABC/2 · ICH score · angiographic yield · secondary injury (herniation · hydrocephalus · edema 4–5 วัน)'),
('L99.07-8','Treatment ICH: stroke unit · general measures (fluid · glucose · AED · steroid · temperature) · reversal of anticoagulant/antiplatelet · DVT prevention · ICP · blood pressure (AHA 2007 vs 2022 · INTERACT)'),
('L99.07-9','Surgical treatment ICH: STICH · craniotomy (cerebellar &gt; 3 cm · lobar ≤ 1 cm) · minimally invasive · decompressive craniectomy · recurrent ICH (annual risk)'),
('L99.07-10','Subarachnoid hemorrhage: outcome · etiology (ruptured aneurysm) · risk factors · presentation · CT · LP/xanthochromia · traumatic tap vs true SAH · flowchart · clipping vs coiling · medical treatment'),
('L99.07-11','Intraventricular hemorrhage: primary vs secondary · treatment (EVD · intraventricular fibrinolytic · shunt)'),
('L99.07-12','สรุปรวมบท L99.07 · ตัวเลขที่ต้องจำ · จุดต่าง/แก้/เสริม · guideline ล่าสุด'),
]
LEG=('<span><span class="imp">ตัวแดง</span> = ไฮไลต์/ตัวแดงบนสไลด์ (เหลือง/ม่วง/น้ำตาล)</span>'
 '<span><span class="hw">ตัวเอียงม่วง</span> = ลายมือในไฟล์ (ปากกาน้ำเงิน ไทย+อังกฤษ)</span>'
 '<span>★ = ดาวแดงวาดมือในไฟล์ (p6, p8, p16, p20, p28, p62) → ถือเป็นจุดเน้น · ❌ = กากบาทแดงหน้า p12 (ตาราง MRI signal ของ ICH) + ลายมือ "(ไม่ท่อง)" → ไม่ออก · ไม่พบดาว/สามเหลี่ยม/วงกลมเขียวที่พิมพ์มากับสไลด์ของคณะ → หน้าอื่นทุกหน้าถือเป็น "สำคัญ"</span>'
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
doc={'code':'L99.07','kind':'L','title':'Cerebrovascular Disease',
 'src':'L99.07 Cerebrovascular Disease (hemorrhagic stroke: ICH · SAH · IVH) — นพ.ปกฤษณ์ จิตตภิรมย์ศักดิ์ หน่วยประสาทศัลยศาสตร์ รพ.จุฬาลงกรณ์ · L27_Cerebrovascular_Disease_jodx78.pdf · 68 หน้า สไลด์ละหน้า (ไฮไลต์เหลือง/ม่วง/น้ำตาล + ลายมือปากกาน้ำเงิน + ดาวแดงวาดมือ) · เบลอแถบชื่อบนฟิล์ม p50, p52 · ทำ Round I/O ครบทั้งไฟล์ 10 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L99.07']
# วางต่อจาก L25 (ลำดับแสดงผลใช้ codeCmp อยู่แล้ว)
i=next((k for k,x in enumerate(d['docs']) if x['code']=='L26'),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']])
