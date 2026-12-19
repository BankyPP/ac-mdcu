# สร้าง Round I/O L33.1 BPH management → data_subspe/io.js (แทนที่ doc L33.1 เดิมถ้ามี) · python3 parts/io_L33.1/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L33.1')
from io_gl import load,save
from refs import RF
D='parts/io_L33.1/'; UPD='2026-12-19'
PAGES=[
('L33.1-1','Prostate gland (ตำแหน่ง · zones · หน้าที่) · BPH อุบัติการณ์ · DHT/5α-reductase type 1–2 · อุดกั้นแบบคงที่ (static) vs เคลื่อนที่ (dynamic)'),
('L33.1-2','LUTS (storage vs voiding) · IPSS 7 ข้อ + QoL · frequency vs polyuria (frequency-volume chart) · intermittency · urgency ≠ incontinence · nocturia · Case 1'),
('L33.1-3','ภาวะแทรกซ้อนของ BPH (residual urine → UTI · นิ่ว · ไตวาย · hematuria) · การวินิจฉัย (ประวัติ · DRE · uroflowmetry · TRUS)'),
('L33.1-4','การรักษา: watchful waiting · α-blocker · 5-ARI · combination · phytotherapy · TURP'),
('L33.1-5','Case 2–4 (อาการ × ขนาดต่อม) · MTOPS · dutasteride vs finasteride · CombAT'),
('L33.1-6','Prevention (สิ่งแวดล้อม · อาหาร phytoestrogen/antioxidant · metabolic · lifestyle) · สรุปรวมบท'),
]
LEG=('<span><span class="imp">ตัวแดง</span> = ไฮไลต์ชมพู/ม่วงบนสไลด์</span>'
 '<span><span class="hw">ตัวเอียงม่วง</span> = ลายมือในไฟล์ (ครีม/ขาว เป็นหลัก · น้ำเงินเข้มบางหน้า) · กรอบ/วงกลม/ขีดเส้นใต้สีครีม = เน้นด้วยมือ</span>'
 '<span>ไม่พบดาว/สามเหลี่ยม/วงกลมเขียวที่พิมพ์มากับสไลด์ และไม่มีกากบาทคณะ → ทุกหน้าถือเป็น "สำคัญ" · p56 มีลายมือ × และ ↓ มุมซ้ายบน (ไม่มีคำอธิบาย) · สไลด์มุก/คั่น p2 p21 p27 p31 p34 p40 p43 · p63 = p13 · p67 = p14 · p75 = p58</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/รูป/เคสไม่เฉลย → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip x">✏ แก้</span> = แก้ข้อมูลที่ผิด · <span class="chip d">! ต่าง</span> = สไลด์/ลายมือต่างจาก guideline ล่าสุด (เขียนทั้งสองแบบ) · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = EAU Non-neurogenic Male LUTS 2026 · AUA LUTS/BPH 2026</span>'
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
doc={'code':'L33.1','kind':'L','title':'URO · Benign Prostatic Hyperplasia',
 'src':'L33.1 BPH Management — นพ.จุลินทร์ โอภานุรักษ์ (Division of Urology, Department of Surgery, King Chulalongkorn Memorial Hospital) · L33.1_BPH_jodx78.pdf · 96 หน้า + ไฮไลต์ + ลายมือ · ทำ Round I/O ครบทั้งไฟล์ 19 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L33.1']
codes=[x['code'] for x in d['docs']]
def key(c):
    m=re.match(r'([A-Z]+)(\d+)(?:\.(\d+))?',c); o='LRTN'.find(m.group(1)) if m else 9
    return (o if o>=0 else 9,int(m.group(2)) if m else 0,int(m.group(3) or 0) if m else 0)
i=next((k for k,x in enumerate(d['docs']) if key(x['code'])>key('L33.1')),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']],'at',i)
