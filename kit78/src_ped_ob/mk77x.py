import re,json,html
t=open('/mnt/user-data/uploads/55135167-Pediatrics_MCQ_past_exam.md').read()
Q=re.split(r'\n## Q(\d+)\s+_\(exam p\.(\d+)\)_\n',t)[1:]
if len(Q)//3!=100:
    print('hdr',len(Q)//3)
A="A E D C C C E C A C A D A A B A D A C B E C E D C B C E D E B E C A E A C E C B D E C D C E D B C A C E E C E D D B B B C D A D A E E D C E A B B A E E A C D D C E C A A A D D B E B A E E B B E E C D".split()
assert len(A)==100,len(A)
T={}
def tg(s,*r):
    for a in r:
        for n in (range(a[0],a[1]+1) if isinstance(a,tuple) else [a]):T.setdefault(n,[]).append(s)
tg("Dermatology",(1,5),40,71)
tg("Adolescent & Behavioral",6,11,12,32);tg("Child protection & Social pediatrics",7,8,13)
tg("Endocrinology",9,59,93,95,96,97,98,99,58);tg("Growth & Development",10,12,30,96,99,9)
tg("Hematology",(15,16),(18,21));tg("Oncology",14,17,53);tg("Nutrition",22,23);tg("Neurology",(24,29),49)
tg("Immunization",31);tg("Nephrology",(33,38));tg("Fluid & Electrolytes",35,37,39);tg("GI & Hepatology",39,(86,92),19)
tg("Infectious disease",34,(40,47),49,50,70,71,74);tg("Rheumatology",51,54);tg("Allergy & Immunology",52);tg("Cardiology",54,78,(80,85))
tg("Genetics",(55,58));tg("Neonatology",(59,69));tg("Respiratory",41,45,48,(70,79));tg("Emergency & Critical care",76,79,93,94,98);tg("Toxicology",100)
NOFIG="⚠ ข้อนี้มีรูปในข้อสอบจริง ไฟล์ให้มาเป็นคำบรรยายรูป ยังไม่มีรูปต้นฉบับ"
F={3:"⚠ ช้อยไม่มี oral propranolol ซึ่งเป็นยาหลักในปัจจุบัน — ความมั่นใจปานกลาง",9:"⚠ ข้อ C เป็นข้อความที่ใกล้เคียงความจริงเช่นกัน — เลือก A ตามรอยแก้ในไฟล์",12:"⚠ รอยแก้ในไฟล์ชี้ข้อ A แต่เว็บตอบ D ตรงกับคีย์ MDCU73 RoD",36:"⚠ ข้อ D (circulating permeability factor) เป็นกลไกปลายทางที่ใกล้เคียงกันมาก",37:"⚠ รอยแก้ในไฟล์ชี้ข้อ E แต่เว็บตอบ C เหมือน MDCU78 RoB",39:"⚠ ไฟล์มีรอยทั้งข้อ C และ D — เว็บตอบ C (4 ชั่วโมง) ตาม WHO",50:"⚠ ภาวะแทรกซ้อนที่พบบ่อยที่สุดจริงคือติดเชื้อแบคทีเรียที่ผิวหนัง ซึ่งไม่มีในช้อย · MDCU73 RoD คีย์ตอบ encephalitis (เด็กโตกว่า)",60:"⚠ ไฟล์มีรอยข้อ D และ E แต่เว็บตอบ B ตรงกับคีย์ MDCU76 RoA — ความมั่นใจปานกลางถึงต่ำ",61:"⚠ ข้อ D มีเหตุผลรองรับถ้ามุ่งไปที่ก้อนและปัสสาวะน้อย — ความมั่นใจปานกลาง",66:"⚠ ปัจจุบันแนะนำให้เริ่มนมแม่ภายใน 1 ชั่วโมง — ความมั่นใจปานกลาง",73:"⚠ ไฟล์มีรอยข้อ A และ D แต่เว็บตอบ B ตรงกับคีย์ MDCU77 RoD",76:"⚠ ไฟล์วงข้อ B แต่เว็บตอบ E — ความมั่นใจปานกลาง",78:"⚠ รอยในไฟล์ชี้ข้อ B และ E แต่เว็บตอบ C — ความมั่นใจปานกลางถึงต่ำ",14:"⚠ ไฟล์วงข้อ E แต่เว็บตอบ A — ต้องดูรูปสไลด์จริงยืนยัน"}
SN={2:"คล้าย MDCU72 RoB ข้อ 4",3:"คล้าย MDCU75 RoD ข้อ 9",5:"คล้าย MDCU73 RoD ข้อ 9",9:"คล้าย MDCU73 RoB ข้อ 28",10:"ซ้ำ MDCU77 RoD ข้อ 20.3",12:"ซ้ำ MDCU73 RoD ข้อ 60",13:"ซ้ำ MDCU70 RoA ข้อ x7",18:"คล้าย MDCU72 RoC ข้อ x2",19:"คล้าย MDCU76 RoD ข้อ 2",25:"คล้าย MDCU77 RoD ข้อ 5.2",26:"คล้าย MDCU72 RoC ข้อ x3",28:"คล้าย MDCU77 RoD ข้อ 5.1",29:"ซ้ำ MDCU73 RoA ข้อ 2",33:"ซ้ำ MDCU77 RoD ข้อ 6.2",34:"ซ้ำ MDCU77 RoD ข้อ 6.3",36:"คล้าย MDCU71 RoX ข้อ 2",37:"คล้าย MDCU78 RoB ข้อ 46",39:"คล้าย MDCU77 RoD ข้อ 21.5",42:"คล้าย MDCU77 RoD ข้อ 8.4",43:"ซ้ำ MDCU77 RoD ข้อ 8.5",44:"ซ้ำ MDCU77 RoD ข้อ 8.6",46:"คล้าย MDCU73 RoC ข้อ 2",47:"คล้าย MDCU73 RoD ข้อ 56",49:"ซ้ำ MDCU73 RoD ข้อ 1",50:"คล้าย MDCU72 RoA ข้อ 6",52:"ซ้ำ MDCU77 RoD ข้อ 18.2",54:"คล้าย MDCU77 RoD ข้อ 1.1",56:"คล้าย MDCU74 RoA ข้อ 2",58:"ซ้ำ MDCU77 RoD ข้อ 20.4",60:"คล้าย MDCU76 RoA ข้อ 39",61:"คล้าย MDCU73 RoD ข้อ 48",63:"ซ้ำ MDCU77 RoA ข้อ 51",64:"ซ้ำ MDCU77 RoD ข้อ 7.5",66:"คล้าย MDCU65 RoB ข้อ x1",67:"คล้าย MDCU70 RoB ข้อ 96",68:"ซ้ำ MDCU77 RoD ข้อ 7.6",69:"คล้าย MDCU77 RoD ข้อ 7.7",71:"คล้าย MDCU73 RoD ข้อ 7",72:"ซ้ำ MDCU77 RoD ข้อ 2.2",73:"ซ้ำ MDCU77 RoD ข้อ 2.3",75:"คล้าย MDCU75 RoD ข้อ 2",77:"ซ้ำ MDCU77 RoD ข้อ 2.4",79:"คล้าย MDCU73 RoD ข้อ 58",80:"ซ้ำ MDCU77 RoD ข้อ 16.3",81:"ซ้ำ MDCU77 RoD ข้อ 16.4",84:"ซ้ำ MDCU77 RoD ข้อ 16.5",87:"ซ้ำ MDCU72 RoB ข้อ II.2",89:"ซ้ำ MDCU77 RoD ข้อ 11.4",90:"ซ้ำ MDCU77 RoD ข้อ 11.5",91:"คล้าย MDCU73 RoD ข้อ 54",92:"ซ้ำ MDCU72 RoB ข้อ II.10",93:"คล้าย MDCU77 RoD ข้อ 20.5",94:"ซ้ำ MDCU77 RoD ข้อ 20.6",95:"ซ้ำ MDCU77 RoA ข้อ 80",97:"ซ้ำ MDCU77 RoD ข้อ 12.4"}
IMG={1:('qp77d_13-5', '⚠ รูปตัวอย่าง ไม่ใช่รูปในข้อสอบ — ขุยเหลืองมันที่หนังศีรษะทารก (รูปจากไฟล์ recall MDCU77 RoD ข้อ 13.5)'),
2:('pdqp73d_71', '⚠ รูปตัวอย่าง ไม่ใช่รูปในข้อสอบ — ผมร่วงเป็นหย่อมกลางศีรษะ มีเส้นผมสั้นเหลืออยู่ (รูปจากไฟล์ recall MDCU73 RoD ข้อ 71)'),
3:('qp73b_32', '⚠ รูปตัวอย่าง ไม่ใช่รูปในข้อสอบ — ก้อนแดงใต้เปลือกตาล่าง (รูปจากไฟล์ recall MDCU73 RoB ข้อ 32) ขนาดและแผลอาจต่างจากรูปในข้อสอบ'),
42:('qp77d_8-4', '⚠ รูปตัวอย่าง ไม่ใช่รูปในข้อสอบ — ผื่น maculopapular สีชมพูที่ลำตัว (รูปจากไฟล์ recall MDCU77 RoD ข้อ 8.4)'),
50:('pdqp72b_37', '⚠ รูปตัวอย่าง ไม่ใช่รูปในข้อสอบ — ตุ่มแดงและตุ่มน้ำกระจาย (รูปจากไฟล์ MDCU72 RoB ข้อ 37)'),
17:("qp73b_30","⚠ รูปตัวอย่าง ไม่ใช่รูปในข้อสอบ — bone marrow aspirate ที่มี blast จำนวนมาก (รูปจากไฟล์ recall MDCU73 RoB ข้อ 30)"),
56:("qp77x_56","⚠ รูปตัวอย่าง ไม่ใช่รูปในข้อสอบ — กำมือนิ้วซ้อนกัน และ rocker-bottom foot (รูปจากไฟล์ R01)"),
96:("qp77x_96","⚠ กราฟวาดใหม่จากตัวเลขในไฟล์ ไม่ใช่รูปในข้อสอบ — จุดแดง = ส่วนสูงโดยประมาณ, MPH ราว 157 cm · ไม่มีจุดน้ำหนักเพราะไฟล์ไม่ได้ให้ตัวเลข · ใช้แผ่นกราฟของ Thai Society for Pediatric Endocrinology ซึ่งเส้น percentile อาจต่างจากแผ่นในข้อสอบเล็กน้อย")}
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
out=[]
for i in range(100):
    n,p,b=int(Q[3*i]),int(Q[3*i+1]),Q[3*i+2]
    assert n==i+1
    b=re.sub(r'\n---\s*$','',b.strip());body,_,note=b.partition('> NOTES (iPad, user-written):')
    ops=re.findall(r'^- ([A-E])\. (.+)$',body,re.M);assert [o[0] for o in ops]==list('ABCDE'),n
    st=body
    for o in ops: st=st.replace(f'- {o[0]}. {o[1]}','')
    cl=lambda s:re.sub(r'\*','',re.sub(r'\s+',' ',s)).strip()
    fig=re.findall(r'\[FIGURE\] (.+)',st)
    st=re.sub(r'\[FIGURE\] (.+)',lambda m:' [Figure: '+m[1].strip()+'] ',st).replace('2^+','2+')
    st=esc(cl(st)).replace('[Figure:','<i>[Figure:').replace('] ',']</i> ',1) if fig else esc(cl(st))
    if fig and '</i>' not in st: st+='</i>'
    note=esc(cl(note.replace('\n> ',' ').replace("user's","").replace('> ','')))
    a=A[i];fl=' · '.join(x for x in(F.get(n),NOFIG if fig else '')if x)
    q=dict(set="MDCU77",ro="RoX",orig=str(n),file="AC77X",page=p,tg=T[n],stem=st,gray=f"{n}. {st} "+' '.join(f'{x}. {esc(cl(y))}' for x,y in ops),opts=[cl(y) for _,y in ops],ans='ABCDE'.index(a),key="ไม่มีคีย์ทางการในไฟล์ (เฉลยโดย Claude)",flag=fl,seen=SN.get(n,''),
     notes=f"<b>ตัวพิมพ์ในไฟล์ (หน้า {p} ของข้อสอบ):</b> ตามข้อความในไฟล์<br><b>ลายมือ/ไฮไลต์:</b> {note or 'ไม่มี'}<br><b>ที่ปรับในเว็บ:</b> "+("ใส่คำบรรยายรูปแทนรูปต้นฉบับ" if fig else "ไม่ได้ปรับ ใช้ถ้อยคำตามไฟล์"),
     interp="-",why="-",wrong={x:"-" for x in 'ABCDE' if x!=a},trap="",summary=["-"],mnemonic="",opinion="",guide="",variants=["-"])
    if n in IMG:
        q['img'],q['imgNote']=IMG[n];q['flag']=q['flag'].replace(NOFIG,'⚠ '+IMG[n][1].split(' — ')[0][2:])
        q['notes']=q['notes'].replace('ใส่คำบรรยายรูปแทนรูปต้นฉบับ','ใส่'+('กราฟที่วาดใหม่จากตัวเลข' if n==96 else 'รูปตัวอย่างของภาวะเดียวกัน')+'แทนรูปต้นฉบับ')
        if n==96:q['stem']='The growth chart of a boy is shown. Which of the following is the most appropriate explanation for his condition?'
    out.append(q)
open('data_ped/data_b54.js','w').write('(function(){\n/* Pediatrics MDCU77 RoX — ข้อสอบ AC พิมพ์ครบ 100 ข้อ (ไฟล์ .md ถอดจาก AC_MCQ.pdf) ไม่มีคีย์ทางการ · สร้างโดย kit78/src_ped_ob/mk77x.py · เฉลยเต็ม parts/explain/data_ped/zq77X_*.json */\nQB.push(\n'+',\n'.join(json.dumps(q,ensure_ascii=False) for q in out)+'\n);})();\n')
print('ok',sum(1 for q in out if 'Figure' in q['stem']))
