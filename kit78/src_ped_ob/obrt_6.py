import sys; sys.path.insert(0,'/tmp/shipw/kit78'); from rt import *; load('/tmp/all_ob_new.json')
import re
def b(k,s):
  # แทรกก่อนประโยคท้ายที่บอกว่าไฟล์/คีย์เขียนอะไร
  w=A[k]['why'];m=[x.start() for x in re.finditer(r' · (?=คีย์|ตรงคีย์|ไฟล์|ต่างจากคีย์|ตรงกับที่ผู้จด)',w)]
  if len(m)!=1:raise SystemExit(f'{k}: จุดแทรก {len(m)}')
  P.setdefault(k,{})['why']=w[:m[0]]+' '+s+w[m[0]:]
MHT='RTCOG GY 64-022: Menopausal Hormone Therapy (2564 · มีฉบับ GY 68-037 และ GY 69-040 แล้ว ยังไม่ได้เปิดอ่าน)'
GSM='RTCOG GY 67-032: Management of Genitourinary Syndrome of Menopause (2567)'
PCO='RTCOG GY 67-034: Management of Polycystic Ovary Syndrome (2567 · ปรับปรุง เม.ย. 2568)'
INF='RTCOG GY 65-023: Infertility Management (2565)'
EMC='RTCOG GY 67-036: Management of Endometrial Cancer (2567)'
AUB='RTCOG GY 65-025: The Approach to Abnormal Uterine Bleeding (2565)'
P114='ACOG Practice Bulletin No. 114: Management of Endometriosis (2010)'
P174='ACOG Practice Bulletin No. 174: Evaluation and Management of Adnexal Masses (2016)'
# วัยหมดระดู / GSM
k='MDCU78|RoB|51';g(k,MHT);b(k,'<b>RTCOG GY 64-022</b> ก็ให้ฮอร์โมนเมื่ออาการ<b>ปานกลางถึงรุนแรง</b>หรือกระทบคุณภาพชีวิต')
k='YUZU||27.5';g(k,MHT);b(k,'<b>RTCOG GY 64-022</b> ก็ให้ฮอร์โมนเมื่ออาการ<b>ปานกลางถึงรุนแรง</b>หรือกระทบคุณภาพชีวิต')
k='MDCU78|RoD|Menopause 1';g(k,MHT);b(k,'<b>RTCOG GY 64-022</b> จัดประวัติมะเร็งเต้านมเป็น<b>ข้อห้ามเด็ดขาด</b> ส่วนความดันสูงเป็นข้อควรระวังเมื่อคุมไม่ดี')
k='MDCU78|RoD|Menopause 3';g(k,MHT);b(k,'<b>RTCOG GY 64-022</b> ก็ให้ฮอร์โมนใน VMS ปานกลางถึงรุนแรง (Grade A) และให้เติม progestogen เมื่อมีมดลูก')
k='YUZU||27.2';g(k,MHT);b(k,'<b>RTCOG GY 64-022</b> ให้ใช้เมื่อ VMS หรือ GSM ปานกลางถึงรุนแรง และนับการป้องกันกระดูกบางเป็นข้อบ่งชี้ด้วย')
k='YUZU||44.1';g(k,MHT);b(k,'<b>RTCOG GY 64-022</b> ก็นับการขาด estrogen <b>ก่อนอายุ 45 ปี</b>เป็นข้อบ่งชี้')
k='YUZU||27.1';g(k,GSM);b(k,'<b>RTCOG GY 67-032</b> จัดอาการเจ็บเวลามีเพศสัมพันธ์ไว้ในกลุ่ม GSM เช่นกัน')
k='MDCU78|RoC|Gyn POP & UI 2';g(k,GSM)
r(k,'opinion','— แนวทาง GSM 2025 ของ AUA/SUFU/AUGS รองรับ','— RTCOG GY 67-032 และ AUA/SUFU/AUGS 2025 รองรับ')
# เยื่อบุ
k='MDCU78|RoC|Gyn Endometrium 1';g(k,AUB);g(k,EMC);b(k,'<b>RTCOG GY 67-036</b> ก็ให้เก็บชิ้นเนื้อเมื่อมีเลือดออกและเยื่อบุ &gt;4 mm โดยใช้ endometrial sampling แทนการขูดเป็นหลัก')
k='YUZU||37.1';g(k,EMC);b(k,'<b>RTCOG GY 67-036</b> ถือ 3–5 mm เป็นเส้นแบ่งในคนไม่มีเลือดออก แต่<b>ไม่แนะนำชิ้นเนื้อเพื่อคัดกรองคนทั่วไป</b> และว่าเกิน 11 mm เสี่ยงราว 2.6 เท่า')
r(k,'opinion','และ SOGC No. 451 (2024) แต่','และ SOGC No. 451 (2024) ส่วน RTCOG ใช้เส้นแบ่ง<b>ต่างกัน</b> (3–5 mm) แต่ไม่ได้สั่งขูด ')
k='MDCU78|RoD|Endometrial cancer 3';g(k,EMC);b(k,'<b>RTCOG GY 67-036</b> ก็ให้ทำ sentinel node แทนการเลาะเมื่อไม่พบต่อมโต')
# PCOS / มีบุตรยาก
k='MDCU78|RoB|19';g(k,INF);g(k,PCO);b(k,'<b>RTCOG GY 65-023</b> ให้ letrozole เป็นตัวแรกใน PCOS เช่นกัน')
r(k,'opinion','จึงควรอธิบายผู้ป่วยก่อน','จึงควรอธิบายผู้ป่วยก่อน ส่วน RTCOG GY 67-034 จัด clomiphene เป็นขั้นแรกคู่กัน')
k='MDCU78|RoC|Gyn Infertility 1';g(k,INF);g(k,PCO);b(k,'<b>RTCOG GY 67-034</b> ต่างกันเล็กน้อย คือจัด letrozole และ clomiphene เป็นขั้นแรกทั้งคู่ แต่ระบุว่า letrozole ได้ผลดีกว่า')
k='YUZU||8.2';g(k,PCO);b(k,'<b>RTCOG GY 67-034</b> ใช้เกณฑ์ 2 ใน 3 ข้อที่มี hyperandrogenism และพบ testosterone 50–150 ng/dL ได้ใน PCOS')
k='MDCU78|RoB|42';g(k,INF);b(k,'<b>RTCOG GY 65-023</b> ก็ให้ตรวจ TVS และประเมินท่อนำไข่ด้วย HSG')
k='MDCU78|RoC|Gyn Infertility 2';g(k,P114);g(k,P174);g(k,INF)
b(k,'<b>ACOG PB 174</b> ให้ผ่าเมื่อก้อนใหญ่หรือมีอาการ ส่วนก้อนที่ไม่มีอาการไม่ต้องผ่าเพื่อรักษามีบุตรยาก')
r(k,'opinion','หลายศูนย์เลือก <b>IVF ก่อนเพื่อรักษา ovarian reserve</b> ซึ่งไม่มีในช้อย','RTCOG GY 65-023 <b>ต่างกัน</b> คือให้ <b>IVF ในโรครุนแรง</b> โดยไม่กล่าวถึงการลอกถุง แต่ไม่มี IVF ในช้อย')
k='MDCU78|RoD|Gyn Infertility 1';g(k,INF);b(k,'<b>RTCOG GY 65-023</b> ให้ IVF/ICSI เมื่ออสุจิผิดปกติรุนแรงหรือ endometriosis รุนแรง และใช้ IUI เมื่ออสุจิผิดปกติเพียงเล็กน้อย')
k='MDCU78|RoD|Gyn Infertility 2';g(k,INF);b(k,'<b>RTCOG GY 65-023</b> ก็ให้ IVF เมื่อ endometriosis รุนแรง (stage III–IV)')
k='MDCU78|RoB|4';g(k,INF);b(k,'<b>RTCOG GY 65-023</b> นับ &lt;5 ล้าน/mL เป็นรุนแรงและให้ IVF/ICSI ส่วน IUI ใช้เมื่อผิดปกติเล็กน้อย')
k='YUZU||9.6';g(k,P114);g(k,INF);b(k,'<b>ACOG PB 114</b> ก็ให้ลอกถุงแทนการเจาะระบาย เพราะระบายแล้วเป็นซ้ำสูง')
r(k,'opinion','และเทียบกับ IVF ก่อน','และเทียบกับ IVF ก่อน RTCOG GY 65-023 <b>ต่างกัน</b> คือให้ IVF ในโรครุนแรง')
k='YUZU||32.3';g(k,INF);b(k,'<b>RTCOG GY 65-023</b> ในรายไข่สำรองน้อยก็ให้ทำ IVF ก่อน ไม่สำเร็จจึงใช้ไข่บริจาค')
r(k,'opinion','— ESHRE/ASRM 2024 ถือว่า','— RTCOG ให้ลอง IVF ก่อน <b>ต่างกัน</b>กับ ESHRE/ASRM 2024 ที่ถือว่า')
# R3ONLY ที่ได้แหล่ง ACOG (เปิดอ่านต้นฉบับหรือบทสรุปแล้ว)
k='MDCU78|RoC|Gyn Dysmenorrhea 1';g(k,P114);g(k,P174);b(k,'<b>ACOG PB 174</b> ก็ให้ผ่าเมื่อก้อนใหญ่ มีอาการ หรือโตขึ้น')
for k in ('YUZU||39.8','YUZU||39.16'):g(k,P114);g(k,P174);b(k,'<b>ACOG PB 174</b> ก็ให้ผ่าเมื่อก้อนใหญ่ มีอาการ โตขึ้น หรือสงสัยมะเร็ง โดยเก็บเนื้อรังไข่ไว้มากที่สุด')
k='MDCU78|RoC|Gyn Dysmenorrhea 2';g(k,P114);b(k,'<b>ACOG PB 114</b> ก็ให้ add-back เพื่อลดการเสียมวลกระดูก')
k='MDCU78|RoB|21';g(k,P174);b(k,'<b>ACOG PB 174</b> ให้สงสัยโรคนี้เมื่อพบก้อนตันร่วมกับเลือดออกหลังหมดประจำเดือน')
k='MDCU78|RoD|GTD 2';g(k,P174);b(k,'<b>ACOG PB 174</b> ก็ระบุว่า germ cell tumor เป็นมะเร็งรังไข่ที่พบบ่อยสุดในเด็กและวัยรุ่น')
k='YUZU||39.2';g(k,P174);b(k,'<b>ACOG PB 174</b> ถือว่า simple cyst ไม่เกิน 10 cm มักไม่ร้ายและติดตามด้วยภาพได้')
k='MDCU79|RoB|Gyn PID 1';g(k,P174);b(k,'<b>ACOG PB 174</b> ก็ให้ antibiotic เป็นการรักษาแรก')
k='YUZU||33.3';g(k,P174);b(k,'<b>ACOG PB 174</b> ก็ให้ antibiotic เป็นการรักษาแรกของ TOA')
k='YUZU||27.6';g(k,'ACOG Committee Opinion No. 605: Primary Ovarian Insufficiency in Adolescents and Young Women (2014)');b(k,'<b>ACOG CO 605</b> ก็นิยามว่าประจำเดือนหยุดก่อนอายุ 40 ปี')
k='YUZU||30.10';g(k,'ACOG Practice Bulletin No. 155: Urinary Incontinence in Women (2015)');r(k,'opinion','ตรง AUA/SUFU OAB 2024','ตรง ACOG PB 155 และ AUA/SUFU OAB 2024')
k='YUZU||7.4';g(k,'ACOG Committee Opinion No. 740: Gynecologic Care for Adolescents and Young Women With Eating Disorders (2018)');b(k,'<b>ACOG CO 740</b> ก็ระบุว่าโรคการกินผิดปกติทำให้ขาดประจำเดือนได้')
k='MDCU79|RoB|Puerperium 1';g(k,'ACOG Committee Opinion No. 820: Breastfeeding Challenges (2021)');b(k,'<b>ACOG CO 820</b> ต่างกันเล็กน้อย คือให้ dicloxacillin ก่อน และใช้ cephalexin เมื่อแพ้ penicillin')
k='YUZU||11.2';g(k,'ACOG Committee Opinion No. 751: Labor and Delivery Management of Women With Human Immunodeficiency Virus Infection (2018)')
r(k,'opinion','ส่วน DHHS ใช้','ส่วน DHHS <b>ต่างกัน</b> คือใช้');r(k,'opinion','แม้ให้ไม่ครบก่อนคลอด','แม้ให้ไม่ครบก่อนคลอด และ ACOG CO 751 ใช้ทาง IV เมื่อ VL สูงหรือไม่ทราบ')
save('data_obgyn','zqZ_06')
c=lambda t:len(re.sub(r'<[^>]+>','',t).replace('&lt;','<').replace('&gt;','>'))
for k,v in P.items():
  if c(v.get('why',''))>600 or c(v.get('opinion',''))>260:print('ยาวเกิน',k,c(v.get('why','')),c(v.get('opinion','')))
