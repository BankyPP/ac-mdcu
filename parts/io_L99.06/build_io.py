# สร้าง Round I/O L99.06 UTI + STD → data_subspe/io.js (แทนที่ doc L99.06 เดิมถ้ามี) · python3 parts/io_L99.06/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L99.06')
from io_gl import load,save
from refs import RF
D='parts/io_L99.06/'; UPD='2026-12-12'
PAGES=[
('L99.06-1','Definition (UTI · bacteriuria · pyuria) · Complicated vs uncomplicated + factors · Route of infection (ascending) · Urinary pathogen (E. coli · CAUTI) · Evaluation'),
('L99.06-2','Investigation: urine collection (midstream · cath · SPA) · dipstick (LE · nitrite · rule out) · UA (pyuria > 50) · Urine culture (10² · 10⁵) · Imaging (US · CT/MRI · VCUG)'),
('L99.06-3','Bladder infection: uncomplicated cystitis (risk · clinical · nitrofurantoin · TMP-SMX · fosfomycin) · Emphysematous cystitis (gas in wall · beaded necklace · Foley)'),
('L99.06-4','Kidney infection: APN (triad · lab · OPD vs admit · 72 ชม.) · Emphysematous pyelonephritis (DM · mottled/crescent gas · PCD) · Infected hydronephrosis vs pyonephrosis · DJ stent / PCN'),
('L99.06-5','Renal abscess (CT · < 5 cm ATB · > 5 cm PCD) · Perinephric abscess (Gerota · ไข้ > 4 วัน) · XGP (triad · nephrectomy) · Fournier gangrene (debridement) · Bacteriuria in pregnancy'),
('L99.06-6','STD: Gonococcal urethritis (GN diplococci · NAAT · ceftriaxone · partner 60 วัน) · NGU (Chlamydia · M. genitalium) · Epididymitis (อายุ 35 · torsion · ยา 10 วัน)'),
('L99.06-7','Genital HSV (sacral ganglion · acyclovir · suppressive) · Syphilis (stages · darkfield · VDRL/TT · reverse algorithm · BPG · neurosyphilis · F/U) · สรุปรวมบท · ตัวเลข · จุดต่าง · guideline ล่าสุด'),
]
LEG=('<span><span class="imp">ตัวแดง</span> = ไฮไลต์บนสไลด์ (น้ำตาลทอง · ม่วง · ชมพู/เทาบางหน้า)</span>'
 '<span><span class="hw">ตัวเอียงม่วง</span> = ลายมือในไฟล์ (น้ำเงิน ไทย+อังกฤษ) · ★ = ดาว/ดาวแดงวาดมือ (p26, p30, p43, p45)</span>'
 '<span>ไม่พบดาว/สามเหลี่ยม/วงกลมเขียวที่พิมพ์มากับสไลด์ และไม่มีกากบาท → ทุกหน้าถือเป็น "สำคัญ" · p19, p25, p42 = หน้าคั่นหัวข้อ · p58–p59 = ภาพปิดท้าย (ไม่เกี่ยวเนื้อหา)</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/รูป → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip x">✏ แก้</span> = แก้ข้อมูลที่ผิด · <span class="chip d">! ต่าง</span> = สไลด์/ลายมือต่างจาก guideline ล่าสุด (เขียนทั้งสองแบบ) · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = เนื้อหาจาก guideline ฉบับล่าสุด (EAU 2026 · IDSA 2025 · CDC 2021)</span>'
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
doc={'code':'L99.06','kind':'L','title':'UTI + STD',
 'src':'L99.06 Urinary tract infection + STD — นพ.เพียว โพธิ์พันธ์ (Urology) · L31_UTI-STD_78.pdf · 59 หน้า สไลด์ละหน้า (ไฮไลต์น้ำตาลทอง/ม่วง/ชมพู + ลายมือน้ำเงิน + ดาวแดงวาดมือ) · ฟิล์มเป็นภาพจาก Wikipedia/MedPix/Radiopaedia ไม่มีข้อมูลผู้ป่วย · ทำ Round I/O ครบทั้งไฟล์ 12 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L99.06']
i=next((k for k,x in enumerate(d['docs']) if x['code']=='R01'),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']])
