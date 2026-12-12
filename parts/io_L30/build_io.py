# สร้าง Round I/O L30 Urolithiasis → data_subspe/io.js (แทนที่ doc L30 เดิมถ้ามี) · python3 parts/io_L30/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L30')
from io_gl import load,save
from refs import RF
D='parts/io_L30/'; UPD='2026-12-12'
PAGES=[
('L30-1','Description · Epidemiology (เหนือ–อีสาน · 30–59 ปี) · Genetics (cystinuria · RTA) · Pathophysiology (supersaturation · inhibitor) · ชนิดนิ่ว (CaOx ~90% · uric ~10% · struvite · cystine · CaP)'),
('L30-2','Causes: calcium (hyperparathyroidism · sarcoidosis · idiopathic) · uric acid (gout · myeloproliferative · dehydration · radiolucent · IVP filling defect) · struvite (urease · Proteus · E. coli ไม่มี) · cystine · lower tract (foreign body · BOO)'),
('L30-3','Signs & symptoms: renal colic · 3 จุดแคบ ureter + ปวดร้าว · bladder stone (ฉี่สะดุด) · History (นิ่วซ้ำ · UTI) · PE (non-specific) · Lab (UA · CBC · Cr)'),
('L30-4','Imaging: ① NCCT first line · ② IVP · ③ Ultrasound · ④ Retrograde pyelography · สิ่งแปลกปลอม (นาฬิกา · ปรอท) · Staghorn'),
('L30-5','Differential diagnosis: flank/abdominal pain (AAA · ischemia · appendicitis · pyelonephritis) · hematuria · filling defect (TCC · RCC · benign) · Complication (sepsis · renal dysfunction)'),
('L30-6','Treatment: general measures (< 4–5 mm หลุด · > 1 cm ไม่หลุด) · indication for intervention · Medical (NSAIDs · not antispasmodic · fluid ไม่ช่วย · MET · 4–6 wk)'),
('L30-7','Surgical: drainage (stent/PCN) · นิ่วไต (SWL < 2 cm · PCNL > 2 cm) · นิ่วท่อไต (SWL · URS) · นิ่วกระเพาะปัสสาวะ · ESWL · PCNL · URS'),
('L30-8','Patient education (urine ใส · 2.5 L) · Follow up (Ca 6–12 เดือน · struvite ทุกเดือน) · สรุปรวมบท · ตัวเลขที่ต้องจำ · จุดต่าง/แก้ · guideline ล่าสุด'),
]
LEG=('<span><span class="imp">ตัวแดง</span> = ไฮไลต์เหลือง/ม่วงบนสไลด์ (ทับกันเป็นสีน้ำตาลทอง)</span>'
 '<span><span class="hw">ตัวเอียงม่วง</span> = ลายมือในไฟล์ (น้ำเงิน ไทย+อังกฤษ · หน้าพื้นดำเป็นลายมือเหลือง) · ★ = ดาวแดงวาดมือ (p6, p33)</span>'
 '<span>ไม่พบดาว/สามเหลี่ยม/วงกลมเขียวที่พิมพ์มากับสไลด์ และไม่มีกากบาท → ทุกหน้าถือเป็น "สำคัญ" · p36–p43 = ภาพหน้าจอสไลด์ที่ฉาย</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/รูป → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip x">✏ แก้</span> = แก้ข้อมูลที่ผิด · <span class="chip d">! ต่าง</span> = สไลด์/ลายมือต่างจาก guideline ล่าสุด (เขียนทั้งสองแบบ) · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = เนื้อหาจาก guideline ฉบับล่าสุด (EAU 2026 · AUA 2026)</span>'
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
    p={'id':pid,'title':title,'topics':['Urology'],'rev':1,'upd':UPD,'html':h}
    if refs: p['refs']=refs
    return p
doc={'code':'L30','kind':'L','title':'Urolithiasis',
 'src':'L30 Urolithiasis — ผศ.นพ.สุพจน์ รัชชานนท์ (Urology) · L30_Urolithiasis_jodx78.pdf · 45 หน้า สไลด์ละหน้า (ไฮไลต์เหลือง/ม่วง + ลายมือน้ำเงิน/เหลือง + ดาวแดงวาดมือ) · เบลอป้าย/ลายมือบนฟิล์ม p22, p24 · ทำ Round I/O ครบทั้งไฟล์ 12 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L30']
i=next((k for k,x in enumerate(d['docs']) if x['code']=='R01'),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']])
