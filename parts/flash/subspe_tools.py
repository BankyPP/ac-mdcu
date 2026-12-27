"""Flashcard Subspe Sx 2 ชุด (เครื่องมือ + ไหมเย็บ) จาก 3 ไฟล์: R04 OSCE + MEQ (2) · R03 Surgical Tools, Suture · R03 Surgical instruments (ผู้ใช้สั่ง 27 ธ.ค. 2026 19:10)
python3 parts/flash/subspe_tools.py → เขียนบล็อก FLASH.push(...) ท้าย site/flash_data.js
บรรทัด I: ชื่อหลัก | ชื่ออื่น ; | รูป (r=r04_q, f=fsi_, n=fs2_) | กลุ่ม | ตระกูล (ห้ามเป็นช้อยหลอกกันในข้อถามการใช้) | ใช้ทำอะไร ; | จุดสังเกต
บรรทัด S: ชื่อการค้า | ชื่อการค้าอื่น | generic | ns | filament | absorb | รูป | ใช้ทำอะไร ;"""
import json,os,re
G=['Clamps','Tissue forceps','Scissors · Blade','Retractors','Needle · Staple · Energy','Laparoscopic','Tubes · Drains','Scopes','Wound care','Ostomy care']
I='''
Mosquito clamp | Halsted mosquito clamp ; Mosquito hemostat | f:mosquito n:mosquito n:mosq4 | 0 | hemo | หนีบหลอดเลือดเล็กเพื่อห้ามเลือด | เล็กสุดในกลุ่ม
Crile hemostat | Crile clamp | f:crile | 0 | hemo | หนีบหลอดเลือดเล็ก–กลางเพื่อห้ามเลือด | ร่องขวางตลอดปาก
Arterial clamp | Kelly clamp ; Kelly hemostat | n:kelly4 n:arterial f:kelly | 0 | hemo | หนีบหลอดเลือดขนาดกลาง–ใหญ่เพื่อห้ามเลือด | ร่องขวางครึ่งปาก
Rochester hemostat | Rochester-Péan clamp | f:rochester | 0 | hemo | หนีบหลอดเลือดใหญ่ที่เลือดออก | ใหญ่กว่า Kelly ร่องตลอดปาก
Tonsil clamp | Schnidt clamp | f:tonsil n:tonsil | 0 | hemo | หนีบหลอดเลือดเล็กที่อยู่ลึก ; ผ่าตัดทอนซิล | ก้านยาว ปลายโค้งเล็กน้อย
Right angle clamp | Mixter clamp | f:mixter n:rightangle | 0 | hemo | เลาะรอบหลอดเลือดหรือท่อที่อยู่ลึก ; คล้องไหมไปผูก | ปลายงอฉาก
Towel clamp | Backhaus towel clamp | f:towel n:towel | 0 | | หนีบยึดผ้า sterile ตอนปูผ้า | ปลายแหลมโค้งเข้าหากัน
Allis tissue forceps | Allis clamp | r:allis n:allis f:allis | 1 | tis | จับ breast tissue, lipoma, fascia | ปลายมีฟันเล็กเรียงแถว = traumatic
Babcock clamp | Babcock forceps ; Intestinal tissue forceps | r:babcock n:babcock f:babcock | 1 | tis | จับ bowel, appendix, fallopian tube โดยไม่ช้ำ | ปลายเป็นห่วง ไม่มีฟัน = atraumatic
Kocher clamp | Ochsner clamp | r:kocher n:kocher f:kocher | 1 | tis | จับ fascia หรือเนื้อเหนียวให้แน่น ; หนีบเนื้อที่จะตัดออก | ฟันแหลมที่ปลาย = traumatic
Sponge holder | Sponge forceps ; Sponge-holding forceps | r:sponge n:sponge f:sponge | 1 | | จับ gauze หรือสำลี paint ผิวหนังก่อนผ่าตัด ; ซับเลือดและน้ำในท้อง | ปลายเป็นวงกลม
Tooth forceps | Toothed tissue forceps | r:tooth n:tooth f:tissue | 1 | fcp | จับ skin และ fascia (เนื้อเหนียวหนา) | ปลายมีเขี้ยว
Non-tooth forceps | Non-toothed tissue forceps ; Plain forceps | n:nontooth | 1 | fcp | จับเนื้อบอบบาง เช่น fat, muscle ; หยิบสำลีและ gauze | ปลายทู่ ไม่มีเขี้ยว
Adson forceps | Adson tissue forceps | r:adson f:adson | 1 | fcp | จับขอบผิวหนังงานละเอียด เช่น ใบหน้า | ด้ามกว้าง ปลายเรียว
DeBakey forceps | DeBakey vascular forceps | n:debakey | 1 | fcp | จับหลอดเลือดโดยไม่ช้ำ | ปลายยาว ร่องละเอียด = atraumatic
Needle holder | Needle driver | r:needle n:needleh | 1 | | จับเข็มตอนเย็บแผล (จับที่ 2/3 จากปลายเข็ม) | ปากสั้นหนา
Mayo scissors (straight) | Suture scissors | r:mayo n:mayo_s f:mayo | 2 | sci | ตัดไหม | ปลายตรง ปากหนา ยาวพอ ๆ กับด้าม
Mayo scissors (curved) | Curved Mayo scissors | r:mayocv n:mayo_c | 2 | sci | ตัดเนื้อหนาเหนียว เช่น fascia, tendon, muscle | ปลายโค้ง ปากหนา
Metzenbaum scissors | Metz | r:metz n:metz f:metzenbaum | 2 | sci | ตัดและเลาะเนื้อบอบบาง เช่น bowel, vessel, adhesion | ปากบาง สั้นกว่าด้ามมาก
Blade No. 10 | #10 blade | f:blade10 | 2 | bld | กรีดผิวหนังแผลยาว เช่น laparotomy | คมโค้งใหญ่
Blade No. 11 | #11 blade | f:blade11 | 2 | bld | แทงเจาะหรือกรีดจุดแม่นยำ เช่น I&D | ปลายแหลม คมตรง
Blade No. 15 | #15 blade | f:blade15 | 2 | bld | กรีดแผลเล็กละเอียด เช่น ใบหน้า | เหมือน 10 แต่เล็กกว่า
Volkmann curette | Bone curette | r:volkmann | 2 | | ขูด fibrous tissue และ debris ออกจากกระดูก | ปลายรูปช้อน
Senn retractor | Senn | r:senn n:senn | 3 | ret | ถ่างแผลขนาดเล็ก | ปลายหนึ่งเป็นส้อม อีกปลายแบน
Army-Navy retractor | US Army retractor | r:armynavy n:army f:armynavy | 3 | ret | ถ่างแผลตื้นใน minor procedure | สองปลายแบน งอฉาก
Richardson retractor | Richardson | r:richardson n:richardson f:richardson | 3 | ret | ถ่างผนังหน้าท้อง | ใบงอฉาก มีด้ามจับ
Deaver retractor | Deaver | r:deaver n:deaver f:deaver | 3 | ret | รั้งอวัยวะลึกในช่องท้อง เช่น ตับตอน open cholecystectomy | ใบโค้งใหญ่คล้ายเคียว
Malleable retractor | Abdominal spatula ; Ribbon retractor | n:mall1 f:malleable | 3 | | รองกันลำไส้ตอนเย็บปิดหน้าท้อง | แผ่นแบน ดัดได้
Balfour retractor | Balfour self-retaining retractor | n:balfour f:balfour | 3 | ret | เปิดช่องท้องค้างไว้ ไม่ต้องมีคนดึง | มีใบกลางและแขนสองข้าง
Thompson retractor | Thompson self-retaining retractor | n:thompson f:thompson | 3 | ret | เปิดแผลผ่าตัดใหญ่ค้างไว้ (ไฟล์: เปิดช่องอก) | ยึดกับเตียงผ่าตัด
Tapered needle | Taper point needle ; Round needle | f:taper | 4 | ndl | เย็บเนื้อนุ่ม เช่น bowel | หน้าตัดกลม
Cutting needle | Conventional cutting needle | f:cutting | 4 | ndl | เย็บเนื้อเหนียว เช่น skin | หน้าตัดสามเหลี่ยม คมด้านในโค้ง
Skin stapler | Skin staple | n:staple | 4 | clo | เย็บปิดผิวหนังด้วยลวด เช่น แผลผ่าตัดช่องท้อง | รูปในไฟล์คือตอนถอดลวด
Leukostrip | Steri-Strip ; Wound closure strip | n:strip | 4 | clo | ปิดแผลสะอาดที่ไม่ตึง เช่น breast, thyroid |
Linear stapler | TA stapler | f:linstapler | 4 | stp | เย็บปิดลำไส้เป็นแนวตรง ไม่ตัด | ไม่มีใบมีด
Linear cutter | GIA stapler ; Linear cutting stapler | f:lincutter | 4 | stp | ตัดพร้อมเย็บปิดสองขอบ ใช้ตัดต่อลำไส้ | มีใบมีด
Hemoclip | Surgical clip ; Ligating clip | n:hemoclip f:clips | 4 | hemo | หนีบปิดหลอดเลือดหรือท่อเล็กแทนการผูก |
Electrocautery | Electrosurgical unit ; Bovie | n:cautery f:bovie | 4 | en | ตัดเนื้อและจี้ห้ามเลือดด้วยไฟฟ้า | ปุ่มเหลือง = cut · ฟ้า = coag
Harmonic scalpel | Ultrasonic scalpel | f:harmonic | 4 | en | ตัดพร้อมห้ามเลือดด้วยแรงสั่น ultrasonic |
Poole suction tube | Poole suction tip | f:poole | 4 | suc | ดูดน้ำปริมาณมากในช่องท้อง | มีรูรอบท่อ
Yankauer suction tube | Yankauer suction tip | f:yankauer | 4 | suc | ดูดเลือดหรือน้ำตื้น ๆ และในช่องปาก | ปลายโค้ง รูที่ปลาย
Vascular graft | Prosthetic graft ; Dacron graft | n:graft | 4 | | ต่อหรือแทนหลอดเลือด เช่น bypass, aneurysm repair | ท่อลูกฟูก
Prolene mesh | Polypropylene mesh ; Hernia mesh | | 4 | | ซ่อมไส้เลื่อนแบบ hernioplasty | ? ตาข่ายสังเคราะห์ไม่ละลาย ใช้เสริมผนังหน้าท้อง
Veress needle | Veress | n:veress | 5 | gas | แทงเข้าช่องท้องแล้วใส่ gas ก่อนลง trocar | ปลายมีสปริง
Trocar | Laparoscopic port ; Cannula | r:trocar n:trocar f:trocar | 5 | | เป็นช่องสอดเครื่องมือ laparoscopic ; ใส่ gas และนำชิ้นเนื้อออก |
Insufflator | CO2 insufflator | f:insufflator | 5 | gas | เป่า CO2 เข้าช่องท้องให้มีที่ทำงาน | จอบอกความดัน
Light source | Laparoscopic light source | f:lightsource | 5 | cam | ส่งแสงผ่านสาย fiber optic เข้ากล้อง |
Laparoscopic camera | Camera head | n:lapcam | 5 | cam | รับภาพจาก lens ขึ้นจอ ปรับ focus และ white balance | ชิ้นที่ลูกศรชี้
Laparoscope | Telescope ; Lens | n:laplens | 5 | cam | มองในช่องท้อง เลือกมุมได้ เช่น 0° และ 30° | แท่งยาวที่ลูกศรชี้
Laparoscopic instruments | Laparoscopic grasper, scissors, dissector | n:lapinst f:lapinst | 5 | | จับ ตัด รั้ง จี้ ผ่าน trocar | ด้ามยาว
Endostapler | Endo GIA ; Endoscopic stapler | f:endostapler | 5 | stp | ตัดพร้อมเย็บในการผ่าตัดผ่านกล้อง |
Nasogastric tube | NG tube ; Levin tube ; Salem sump tube | r:ngtube n:ng | 6 | | Decompression ใน gut obstruction ; Feeding ; ประเมิน UGIB ; Gastric lavage |
Chest tube | Intercostal drain (ICD) ; Thoracostomy tube | r:chest | 6 | drn | ระบาย pneumothorax, hemothorax, pleural effusion, empyema |
Jackson-Pratt drain | JP drain | n:jp | 6 | drn | ระบายและเฝ้า anastomotic leak หลังผ่าตัดช่องท้อง | Closed system กระเปาะบีบ
Redivac drain | Closed suction drain | n:redi2 n:redi1 | 6 | drn | ระบายหลัง MRM และ thyroidectomy กัน seroma, hematoma | Closed system ขวดสุญญากาศ
Penrose drain | Open drain | n:penrose | 6 | drn | ระบายหนอง เช่น anorectal abscess, ไส้ติ่งแตก | Open system ท่อยางแบน
One-way urinary catheter | Straight catheter ; Nelaton catheter | | 6 | fol | สวนปัสสาวะแล้วเอาออก (intermittent catheterization) | ? สายสวนปัสสาวะที่มีช่องเดียว ไม่มีลูกโป่ง
Two-way Foley catheter | 2-way Foley ; Indwelling urinary catheter | r:foley2 n:foley2 | 6 | fol | Acute urinary retention ; Monitor urine output ; เก็บปัสสาวะ | 2 ช่อง: ปัสสาวะ + ลูกโป่ง
Three-way Foley catheter | 3-way Foley ; Irrigation catheter | r:foley3 n:foley3 | 6 | fol | Continuous bladder irrigation ในปัสสาวะเป็นเลือดมีลิ่ม เช่น หลัง TURP | 3 ช่อง: เพิ่มช่องน้ำล้าง
Double J stent | DJ stent ; Ureteral stent | n:djj | 6 | | ระบายปัสสาวะจากไตลง bladder เมื่อ ureter อุดตัน | ปลายม้วนสองข้าง
PICC line | Peripherally inserted central catheter | r:picc n:picc | 6 | | ให้ TPN ; ให้ chemotherapy | ใส่ที่แขน ปลายอยู่ที่ SVC
Proctoscope | Anoscope | r:procto n:procto n:procto2 | 7 | scp | ดู hemorrhoid, anal fissure ; หา fistula tract ; Biopsy |
Rigid sigmoidoscope | Rigid proctosigmoidoscope | r:sigscope n:sigscope | 7 | scp | ดู rectum และ sigmoid ; Detorsion ใน sigmoid volvulus | มีลูกยางเป่าลม
Colonoscope | Flexible colonoscope | n:colono | 7 | scp | คัดกรอง CA colon ; Biopsy และ polypectomy ; หาสาเหตุ LGIB |
DuoDERM | Hydrocolloid dressing | n:duoderm | 8 | drs | แผลตื้น exudate น้อย–ปานกลาง เช่น แผลกดทับ stage 2 |
Tegaderm | Transparent film dressing | n:tegaderm | 8 | drs | ปิดแผลแห้งหรือสาย IV กันน้ำ เห็นแผลได้ |
Bactigras | Chlorhexidine tulle gras ; Paraffin gauze dressing | n:bactigras | 8 | drs | ปิดแผลถลอก, burn, skin graft ไม่ติดแผล กันเชื้อ |
Foam dressing | Polyurethane foam dressing | n:foam | 8 | drs | แผล exudate ปานกลาง–มาก และรองกันกดทับ |
Fixomull stretch | Adhesive non-woven fabric | n:fixomull | 8 | tap | ติดยึดผ้าปิดแผลเป็นบริเวณกว้าง ยืดตามข้อได้ |
Ioban | Iodophor-impregnated incise drape | n:ioban | 8 | | ปิดผิวหนังก่อนลงมีด ลดเชื้อที่แผลผ่าตัด |
Transpore | Transparent porous plastic tape | n:transpore | 8 | tap | ติดยึด gauze หรือสาย ฉีกง่าย |
Conforming bandage | Stretch gauze bandage | n:bandage | 8 | tap | พันยึดผ้าปิดแผลที่แขนขาหรือข้อ |
Terramycin | Oxytetracycline + polymyxin B ointment | n:terramycin | 8 | | ขี้ผึ้งปฏิชีวนะ ทาตาหรือแผลใกล้ตา |
Innotape | Silicone tape | n:innotape | 8 | tap | ติดยึดบนผิวบอบบาง ลอกไม่เจ็บ |
Ostomy bag | Colostomy bag ; Colostomy pouch | r:ostbag n:bag1 n:bag2 | 9 | ost | รองรับอุจจาระจาก stoma เช่น หลัง APR หรือ Hartmann | 1 ชิ้น = แป้นติดถุง · 2 ชิ้น = แยกกัน
Ostomy baseplate | Ostomy wafer ; Flange | r:ostbase | 9 | ost | แป้นติดผิวรอบ stoma ยึดถุงและกันผิวหนังเปื่อย |
Skin barrier powder | Stoma powder | n:powder n:powder2 | 9 | ost | โรยรอบ stoma ดูดความชื้น ผิวแฉะ |
Skin barrier paste | Stoma paste | n:paste n:paste2 | 9 | ost | อุดร่องรอบ stoma ให้ผิวเรียบ กันรั่ว |
Skin barrier film | No-sting barrier film ; Cavilon | n:film | 9 | ost | เคลือบผิวรอบ stoma กันระคายจากอุจจาระและกาว |
'''
S='''
Ethilon | Dafilon | Polyamide (nylon) | synthetic | monofilament | non-absorbable | n:nylon r:nylon | เย็บ skin ; ตรึง Redivac drain ; Hernia mesh darning
Prolene | | Polypropylene | synthetic | monofilament | non-absorbable | n:prolene r:prolene | ต่อหลอดเลือด (vascular anastomosis) ; เย็บ hernia mesh
PDS | PDS II ; PDS Plus | Polydioxanone | synthetic | monofilament | absorbable | n:pds r:pds | เย็บ abdominal sheath (fascia) ; ต่อ bowel
Vicryl | Coated Vicryl ; Vicryl Plus | Polyglactin 910 | synthetic | multifilament | absorbable | n:vicryl r:vicryl | เย็บ subcutaneous, muscle, sheath ; ต่อ bowel
Silk | Perma-Hand ; Thysilk | Silk | natural | multifilament | non-absorbable | n:silk r:silk | ผูกหลอดเลือดที่จะตัดทิ้ง ; ตรึง chest drain ; Mark specimen
Chromic catgut | Progut ; Chromic gut | Chromic catgut | natural | multifilament | absorbable | n:catgut r:catgut | เย็บ perineum ; เย็บ peritoneum ; Hemorrhoid
Plain catgut | Plain gut | Plain catgut | natural | multifilament | absorbable | n:plaingut | เย็บ mucosa หรือเนื้อที่หายเร็ว
Monocryl | | Poliglecaprone 25 | synthetic | monofilament | absorbable | | Subcuticular skin closure
Maxon | | Polyglyconate | synthetic | monofilament | absorbable | | Fascial closure
Polysorb | | Lactomer (glycolide + lactide) | synthetic | multifilament | absorbable | | Internal anastomosis ; ชั้น subcutaneous
Surgipro | | Polypropylene | synthetic | monofilament | non-absorbable | | ต่อหลอดเลือด ; Skin closure
Monosof | | Polyamide (nylon) | synthetic | monofilament | non-absorbable | | Skin closure
'''
P=dict(r='r04_q',f='fsi_',n='fs2_')
sp=lambda x:[y.strip() for y in x.split(';') if y.strip()]
def img(t):
    o=[P[x[0]]+x[2:] for x in t.split()]
    for k in o:assert os.path.exists(f'img/{k}.jpg'),k
    return o
ic=[];sc=[]
for l in I.strip().split('\n'):
    a=[x.strip() for x in l.split('|')];assert len(a)==7,l
    c=dict(n=a[0],al=sp(a[1]),k=img(a[2]),g=int(a[3]),u=sp(a[5]))
    if a[4]:c['fam']=a[4]
    if a[6].startswith('?'):c['q']=a[6][1:].strip()
    elif a[6]:c['t']=a[6]
    assert c['k'] or c.get('q'),l;ic.append(c)
for l in S.strip().split('\n'):
    a=[x.strip() for x in l.split('|')];assert len(a)==8,l
    c=dict(n=a[0],al=sp(a[1]),k=img(a[6]),g=0 if a[6] else 1,u=sp(a[7]),md=a[2],rows=[['Trade',' · '.join([a[0]]+sp(a[1]))],['Generic',a[2]],['ที่มา',a[3]],['Filament',a[4]],['Absorb',a[5]]],ch=' · '.join(a[3:6]))
    if not c['k']:c['q']=a[0]
    sc.append(c)
sc.append(dict(n='Retention suture',al=['Tension suture'],k=img('n:retention'),g=2,u=['กันแผลหน้าท้องแยก (wound dehiscence)'],md='Retention suture',rows=[['วัสดุ','ไหม non-absorbable เบอร์ 1 ร้อยท่อรอง'],['เทคนิค','เย็บทะลุทุกชั้น ห่างกัน 10 cm ผูกหลวม ๆ']]))
assert len({c['n'] for c in ic})==len(ic)
D=[dict(id='ssinst2',title='Instruments: ชื่อ + ใช้ทำอะไร',inst='mdcu',wards=['subspe'],h1=['Instruments','ชื่อ + ใช้ทำอะไร'],sub=f'เครื่องมือและอุปกรณ์ {len(ic)} ชิ้น · รวมจาก 3 ไฟล์ (R04 OSCE + MEQ (2) · R03 Surgical Tools, Suture · R03 Surgical instruments)',
 ask='ชื่ออะไร (ทุกชื่อ) และใช้ทำอะไร?',front='รูป',back='ชื่อ + ใช้',mlabel='จับคู่รูปกับชื่อ',qz=[dict(f='n',ask='ชิ้นนี้ชื่ออะไร?'),dict(f='u',ask='ชิ้นนี้ใช้ทำอะไร?')],qask='',groups=[dict(name=g,short=g) for g in G],cards=ic),
 dict(id='sssuture',title='Suture materials',inst='mdcu',wards=['subspe'],h1=['Suture','คุณสมบัติ + ใช้ทำอะไร'],sub=f'ไหมเย็บ {len(sc)-1} ชนิด + Retention suture · Trade, generic, natural/synthetic, filament, absorb, ใช้ทำอะไร',
 ask='Trade · Generic · Natural/Synthetic · Filament · Absorb · ใช้ทำอะไร?',front='ไหม',back='เฉลย',mlabel='จับคู่ไหมกับชื่อ generic',qz=[dict(f='c',ask='คุณสมบัติของไหมนี้คือข้อใด?'),dict(f='m',ask='ชื่อ generic คือข้อใด?')],qask='',groups=[dict(name=g,short=g) for g in('มีรูปในไฟล์','ชื่อการค้าอื่นในไฟล์','เทคนิค')],cards=sc)]
p='site/flash_data.js';s=open(p,encoding='utf-8').read();M='/* >>> parts/flash/subspe_tools.py */'
s=s.split(M)[0].rstrip('\n')+'\n'+M+'\nFLASH.push('+',\n'.join(json.dumps(d,ensure_ascii=False) for d in D)+');\n'
open(p,'w',encoding='utf-8').write(s);print(len(ic),'instruments',len(sc),'sutures','·'.join(f'{g}:{sum(c["g"]==i for c in ic)}' for i,g in enumerate(G)))
