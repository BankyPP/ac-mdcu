# สร้าง Round I/O L38 Craniofacial anomalies + cleft → data_subspe/io.js (แทนที่ doc L38 เดิมถ้ามี) · python3 parts/io_L38/build_io.py (จาก root repo)
import sys,re,json,os
sys.path.insert(0,'tools'); sys.path.insert(0,'parts/io_L38')
from io_gl import load,save
from refs import RF
D='parts/io_L38/'; UPD='2026-12-19'
PAGES=[
('L38-1','Cleft lip and palate (primary vs secondary palate · 1 ใน 700 · CL±P vs isolated CP · lip anatomy · describe side/extent · spectrum · functional problems · intact lip hides cleft palate · feeding · treatment timeline · follow-up · team care)'),
('L38-2','Craniosynostosis (Virchow · sagittal/metopic/unicoronal · positional vs lambdoid · refer now · syndromic 15–20% · big five Apert/Crouzon/Pfeiffer/Saethre–Chotzen/Muenke · functional problems · staged care)'),
('L38-3','Pierre Robin sequence (triad · airway step 1–3 · cleft palate after airway safe) · Treacher Collins (TCOF1 · neural crest · features · staged care) · referral · three decisions · สรุปรวมบท'),
]
LEG=('<span>สไลด์ชุดนี้ <b>ไม่มีไฮไลต์และไม่มีลายมือ</b> (สไลด์ทำใหม่) · ไม่พบดาว/สามเหลี่ยม/วงกลมเขียวหรือกากบาท → ทุกหน้าถือเป็น "สำคัญ" · ตัวหนา = คำสำคัญบนสไลด์</span>'
 '<span><span class="chip e">เสริม</span> = เพิ่มจาก guideline/ตำรา · <span class="chip g">📖 อธิบาย</span> = สไลด์มีแค่หัวข้อ/รูป/คำถาม → อธิบายว่าคืออะไร ต้องรู้อะไรเพิ่ม</span>'
 '<span><span class="chip x">✏ แก้</span> = แก้ข้อมูลที่ผิด · <span class="chip d">! ต่าง</span> = สไลด์ต่างจาก guideline ล่าสุด · <span class="chip s">ซ้ำ</span> = ตรงกัน · <span class="chip gl">📘 Guideline</span> = ACPA Parameters of Care 2024 · Craniosynostosis guideline 2020 (ERN CRANIO) · Robin sequence consensus 2016 · CNS positional plagiocephaly 2016 · GeneReviews TCS</span>'
 '<span><span class="cr">p21</span> = หน้า PDF · เบลอตาเด็กในรูปหน้า 6 และ 13</span>')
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
doc={'code':'L38','kind':'L','title':'PLASTIC · Craniofacial Anomalies and Cleft Lip and Palate',
 'src':'L38 Craniofacial Anomalies and Cleft Lip and Palate — Chutima Jirapinyo, MD (Princess Sirindhorn Craniofacial Center · Division of Plastic and Reconstructive Surgery) · L38_Craniofacial_Anomalies_and_Cleft_Lip_and_Palate.pdf · 36 หน้า ไม่มีลายมือ · ทำ Round I/O ครบทั้งไฟล์ 19 ธ.ค. 2026 (code term → มี Unit round)',
 'upd':UPD,'legend':LEG,'pages':[page(pid,t,i+1) for i,(pid,t) in enumerate(PAGES)]}
head,d=load('data_subspe/io.js')
d['docs']=[x for x in d['docs'] if x['code']!='L38']
codes=[x['code'] for x in d['docs']]
def key(c):
    m=re.match(r'([A-Z]+)(\d+)(?:\.(\d+))?',c); o='LRTN'.find(m.group(1)) if m else 9
    return (o if o>=0 else 9,int(m.group(2)) if m else 0,int(m.group(3) or 0) if m else 0)
i=next((k for k,x in enumerate(d['docs']) if key(x['code'])>key('L38')),len(d['docs']))
d['docs'].insert(i,doc)
save('data_subspe/io.js',head,d)
print('pages',len(doc['pages']),'html',sum(len(p['html']) for p in doc['pages']),'refs',[len(p.get('refs',[])) for p in doc['pages']],'at',i)
