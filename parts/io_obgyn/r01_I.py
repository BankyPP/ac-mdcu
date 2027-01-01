import sys;sys.path.insert(0,'/home/claude/ac-mdcu/parts/io_obgyn')
from lib import *
F="R01 — OSCE OB-GYN Synopsis (204 หน้า) Part 4: Investigation หน้า 89–103 และ 129–142"
ANC="RTCOG Clinical Practice Guideline OB 66-029: การฝากครรภ์ (พ.ศ. 2566)"
USG="RTCOG Clinical Practice Guideline OB 66-030: การตรวจอัลตราซาวด์ทางสูติศาสตร์ (พ.ศ. 2566)"
OBE="RTCOG Clinical Practice Guideline OB 67-038: โรคอ้วนกับการตั้งครรภ์ (พ.ศ. 2567)"
HTN="RTCOG Clinical Practice Guideline OB 63-021: ความดันโลหิตสูงในสตรีตั้งครรภ์ (พ.ศ. 2563 · มีฉบับใหม่ OB 69-046)"
FHR="RTCOG Clinical Practice Guideline OB 63-025: Intrapartum fetal monitoring (พ.ศ. 2563)"
ANT="RTCOG Clinical Practice Guideline OB 64-026: Antepartum fetal surveillance (พ.ศ. 2564)"
C8="ACOG Clinical Practice Guideline 8: First and Second Stage Labor Management (2024)"
C10="ACOG Clinical Practice Guideline 10: Intrapartum Fetal Heart Rate Monitoring (2025)"
P=[]
P.append(page("R01-I1","ANC record (1): หา risk จากใบฝากครรภ์ครั้งแรกและใบติดตาม (p89–93)",["Antenatal care & prenatal diagnosis","History taking"],
intro('สถานีนี้ให้ใบฝากครรภ์มาแล้วให้<b>หาความเสี่ยงของผู้ป่วย</b> ไม่ใช่แค่บอกว่าค่าไหนผิดปกติ เป็นข้อที่ต้องกวาดตาเร็วที่สุดในกลุ่มแปลผล เพราะมีทั้งใบครั้งแรก ใบติดตาม และใบ ultrasound วิธีที่ไม่พลาดคืออ่านจากบนลงล่างแล้วเปลี่ยนทุกช่องที่มีเครื่องหมายเป็นคำวินิจฉัย {{R:1}}')
+box('Part 4 มีอะไรบ้าง','p89–90','<p>p89 เป็นหน้าคั่น · p90 เป็นสารบัญ: <b>ANC record · labor record · NST/EFM</b> · STD · mole · hematoma with shock · PCOS · CA cervix เลือดออกจนช็อก · ectopic</p>'
+ex('ทุกข้อใช้โครงเดียวกัน คือ <b>บรรยายสิ่งที่เห็น → วินิจฉัยเป็นประโยค → จัดการเป็นลำดับ</b> STD และตกขาวอยู่คนละหน้าของรหัส R01'))
+box('ประโยคคำตอบ','p91','<p>ขึ้นต้นด้วย <b>GxPy GA … weeks with …</b> เสมอ แล้วไล่ risk ทีละข้อ</p>'
+'<p>ตัวอย่างฝึก (สมมติ): "G2P1 GA 30 weeks by LMP with <b>advanced maternal age</b>, previous cesarean section, short stature, excessive weight gain, Rh negative"</p>'
+ex('เขียน GA แล้วต้องบอกว่า<b>นับจากอะไร</b> (LMP หรือ ultrasound) เพราะถ้า LMP ไม่แน่นอน ความเสี่ยงข้อต่อไปคือ uncertain date'))
+box('ครึ่งบนของใบแรก: ประวัติ','p91–92',tb(['ช่องในใบ','เห็นแล้วเขียนว่า'],
['<b>อายุ</b>','&lt; 20 ปี = <b>teenage pregnancy</b> · ≥ 35 ปี <b>นับถึงวัน EDC</b> = advanced maternal age'],
['<b>ประวัติครอบครัว (FH)</b>','FH of twins, DM, HT · ปัญญาอ่อน (คิดถึง Down syndrome) · พิการแต่กำเนิด · โรคหัวใจ โรคเลือด ภูมิแพ้'],
['<b>โรคประจำตัว (U/D)</b>','ติ๊กความดัน = <b>chronic HT</b> · ติ๊กเบาหวาน = <b>overt DM</b> · หัวใจ ไทรอยด์ วัณโรค หอบหืด โรคเลือด migraine · เคยเป็นหัดเยอรมัน'],
['สุรา บุหรี่ ยา/สารเสพติด','alcohol consumption · smoking · <b>drug abuse</b> เช่น amphetamine, cocaine'],
['ผ่าตัดเดิม','<b>previous C/S</b> · เคยผ่าตัดอะไรให้เขียน history of …'],
['แพ้ยา','เช่น <b>penicillin allergy</b>'],
['แต่งงานกี่ปี','แต่งนานแล้วเพิ่งท้อง = สงสัย <b>primary infertility</b>'],
['ตารางครรภ์เดิม','<b>stillbirth / neonatal death / abortion</b> · preterm · ตกเลือดหลังคลอด · เคยลูก macrosomia'],
['คุมกำเนิดก่อนท้อง','ลายมือจดว่า "3 mo." น่าจะหมายถึงเพิ่งหยุดฮอร์โมนไม่ถึง 3 เดือน ทำให้ <b>LMP เชื่อไม่ได้</b>'])
+fig('obr01_anc_form1','ใบฝากครรภ์ครั้งแรก ครึ่งบน: สีแดงคือคำที่ต้องเขียนเมื่อช่องนั้นมีข้อมูล')
+ex('เบาหวานและความดันที่ติ๊กในช่อง "ประวัติการเจ็บป่วย" เป็นโรค<b>ก่อนตั้งครรภ์</b> จึงเขียน overt DM และ chronic HT ไม่ใช่ GDM หรือ gestational HT · penicillin allergy สำคัญเพราะเป็นยาหลักของ syphilis และการป้องกัน GBS')
+df('ไฟล์ p91 พิมพ์ AMA ว่า &gt; 35 ปี แต่ลายมือ p92 ใช้ ≥ 35 · ใช้ <b>≥ 35 ปี ณ วัน EDC</b>'))
+box('ครึ่งล่าง: ตรวจร่างกายและ lab','p91–92',tb(['ช่องในใบ','เห็นแล้วเขียนว่า'],
['LMP / รู้สึกลูกดิ้นครั้งแรก','จำไม่ได้ รอบไม่สม่ำเสมอ = <b>uncertain date</b>'],
['อาการระหว่างท้อง','คลื่นไส้อาเจียน ท้องผูก เวียนศีรษะ <b>ปวดศีรษะ ตามัว บวม</b> ตกขาว เลือดออก เส้นเลือดขอด ริดสีดวง'],
['<b>ความสูง</b>','&lt; 140 cm = <b>short stature</b>'],
['น้ำหนัก','BMI ก่อนท้องผิดปกติ · poor / static / excessive weight gain (เกณฑ์อยู่หน้าถัดไป)'],
['ความดัน','≥ 140/90 mmHg = hypertension'],
['ฟัน ไทรอยด์ หัวใจ','dental caries · thyroid enlargement · murmur'],
['เต้านมและ<b>หัวนม</b>','breast mass · <b>inverted / short nipple, retraction</b>'],
['ตับ ม้าม','hepatomegaly · splenomegaly'],
['หน้าท้อง','ยอดมดลูก<b>มากหรือน้อยกว่าอายุครรภ์</b> = size–date discrepancy · <b>transverse lie, scapula presentation (RScA)</b>'],
['เลือด','<b>Rh negative</b> · anemia · MCV/DCIP ผิดปกติ · VDRL reactive, HBsAg positive, <b>HIV infection</b> (มีหรือไม่มีอาการ)'],
['ปัสสาวะ','proteinuria · glucosuria'])
+fig('obr01_anc_form2','ใบฝากครรภ์ครั้งแรก ครึ่งล่าง: ตรวจร่างกาย ผลเลือด และช่องวินิจฉัย')
+ex('<b>หัวนมบอดเป็น risk ต่อการให้นม</b> แก้ได้ตั้งแต่ฝากครรภ์จึงได้คะแนน · ตับม้ามโตร่วมกับซีดให้คิดถึง thalassemia · ความสูงน้อยเสี่ยงเชิงกรานแคบและ CPD')
+df('มุมล่างของใบเขียน GDM A1 = FBS &lt; 105, A2 = FBS &gt; 105 และตัวเลข 190, 165, 145 ซึ่งเป็น<b>เกณฑ์เก่า (NDDG)</b> · ปัจจุบัน 100 g OGTT ใช้ <b>95/180/155/140 ผิด ≥ 2 ค่า</b> และแบ่งว่า <b>A1 = คุมด้วยอาหาร, A2 = ต้องใช้ยา</b> · ดู R03 เพิ่ม')
+gl('RTCOG OB 66-029 (2566)','<p>ควรฝากครรภ์ก่อน 10–12 สัปดาห์ · ตรวจ CBC, MCV + DCIP/HbE, ABO/Rh, ปัสสาวะ, syphilis, HBsAg, HIV แล้ว<b>ซ้ำ Hb, syphilis, HIV ที่ 28–32 สัปดาห์</b> ใบที่ไม่มีผลชุดหลังทั้งที่ GA เกินแล้วจึงเป็นช่องโหว่ที่ควรพูดถึง {{R:2}}</p>'))
+box('ใบที่สอง: การตรวจครั้งต่อไป','p91, 93',tb(['คอลัมน์','มองหา'],
['<b>วันที่ตรวจ / วันนัด</b>','ไม่มาตามนัด ช่วงห่างผิดปกติ = <b>loss of follow-up</b>'],
['<b>น้ำหนัก</b>','คงที่ เพิ่มเร็ว หรือ<b>ลดลงในนัดล่าสุด</b>'],
['<b>ปัสสาวะ (albumin, sugar)</b>','โปรตีนเริ่มบวก น้ำตาลบวกซ้ำ'],
['<b>BP</b>','ค่าที่ขยับขึ้นทีละนัด โดยเฉพาะหลัง 20 สัปดาห์'],
['ความผิดปกติ','ปวดศีรษะ ตามัว ตกขาว บวม ตะคริว เลือดออก อาการทางปัสสาวะและทางเดินอาหาร'],
['<b>เด็กดิ้น</b>','<b>decreased fetal movement</b>'],
['ยอดมดลูก ส่วนนำ เสียงหัวใจ','size–date discrepancy · ท่าขวางหรือท่าก้นที่ค้างจนใกล้คลอด'])
+ex('อ่านเป็น<b>แนวโน้มตามแนวตั้ง</b> ไม่ใช่ทีละแถว น้ำหนักขึ้นเร็ว + BP ค่อย ๆ สูง + albumin เริ่มบวก คือ preeclampsia ที่กำลังก่อตัว แม้ยังไม่มีแถวใดถึงเกณฑ์ชัด')
+df('ไฟล์เขียน mild/severe preeclampsia · คำปัจจุบันคือ preeclampsia <b>without / with severe features</b> วินิจฉัยเมื่อ BP ≥ 140/90 สองครั้งห่าง 4 ชม. + proteinuria หรืออวัยวะเสียหน้าที่ {{R:3}}'))
+fin(['โจทย์ถาม <b>risk</b> ไม่ใช่ abnormal finding อย่างเดียว','ประโยคแรก: <b>GxPy GA … weeks with …</b>','กวาดตา: อายุ → FH → U/D → สารเสพติด ผ่าตัด แพ้ยา → ครรภ์เดิม → LMP → ร่างกาย → lab','ช่องที่คนมักข้าม: <b>หัวนม · ความสูง · แพ้ยา · แต่งงานกี่ปี · วันนัด</b>','ใบติดตามดู 4 แนวโน้ม: น้ำหนัก BP ปัสสาวะ ลูกดิ้น'],'ไล่ใบแรก <b>“อายุ–บ้าน–โรค–เสพ–ผ่า–แพ้–ลูกเดิม–LMP–ตัว–เลือด”</b>'),
[F,ANC,HTN]))
P.append(page("R01-I2","ANC record (2): น้ำหนักที่ควรเพิ่ม และใบรายงาน ultrasound รก น้ำคร่ำ สายสะดือ (p91, 94–95)",["Antenatal care & prenatal diagnosis","Spot diagnosis","Fetal surveillance & FGR"],
intro('ชุดฝากครรภ์มักแนบ<b>ใบ ultrasound</b> มาเป็นแผ่นสุดท้าย และเป็นที่ซ่อน risk หนักที่สุด เช่น placenta previa หรือทารกตัวเล็ก หน้านี้รวมเกณฑ์ตัวเลขที่ต้องใช้ตัดสิน คือน้ำหนัก น้ำคร่ำ และตำแหน่งรก {{R:1}}')
+box('น้ำหนักที่ควรเพิ่มตลอดการตั้งครรภ์','p91–92',tb(['BMI ก่อนท้อง','กลุ่ม','ไฟล์จด (kg)','RTCOG 2567 (kg)'],
['&lt; 18.5','underweight','13–18','<b>12.5–18</b>'],['18.5–24.9','normal','11–16','<b>11.5–16</b>'],['25–29.9','overweight','7–11','<b>7–11.5</b>'],['≥ 30','obesity','5–9','<b>5–9</b>'])
+'<p>ลายมือเพิ่ม: <b>poor weight gain</b> ประมาณ &lt; 7 kg · <b>excessive</b> เมื่อเกิน 0.5 kg/สัปดาห์ หรือรวมเกิน 20 kg</p>'
+df('ตัวเลขลายมือเป็นทางลัดของคนน้ำหนักปกติ · ตอบให้แม่นต้อง<b>เทียบกับ BMI ก่อนท้องและ GA ขณะนั้น</b> เช่น คนอ้วนเพิ่ม 7 kg ถือว่าพอดี ไม่ใช่ poor gain {{R:2}}')
+df('บนใบ p92 จด overweight = 23–24.9 ซึ่งเป็นเกณฑ์คนเอเชียทั่วไป แต่ตาราง p91 ใช้ 25–30 · <b>ตารางน้ำหนักในครรภ์ใช้ 25</b>')
+ex('น้ำหนักเพิ่มน้อยเสี่ยงทารกโตช้าและคลอดก่อนกำหนด เพิ่มมากเสี่ยง GDM ความดันสูง macrosomia และผ่าคลอด · น้ำหนัก<b>ลดในนัดล่าสุด</b>ใกล้ครบกำหนดให้นึกถึงน้ำคร่ำลดหรือทารกไม่โตด้วย'))
+box('อ่านใบ ultrasound ทีละบรรทัด','p94–95',tb(['บรรทัดในใบ','ดูอะไร','Risk ที่ต้องเขียน'],
['GA clinical / US','ต่างกันกี่วัน','<b>date–size discrepancy</b> · uncertain date'],
['GS, CRL, BPD, HC, AC, FL','ค่าใดเล็กกว่าเพื่อน โดยเฉพาะ <b>AC</b>','สงสัย FGR'],
['<b>Placental site</b>','previa, low-lying','<b>placenta previa</b> (ตัวอย่างในไฟล์เป็น posterior totalis)'],
['Placental grading','0–III','บอกไว้ประกอบ ไม่ใช้ตัดสินเดี่ยว ๆ'],
['<b>Amniotic fluid</b>','AFI, DVP','<b>oligo- / polyhydramnios</b>'],
['<b>Presentation</b>','cephalic, breech, transverse','malpresentation เมื่อใกล้ครบกำหนด'],
['<b>Estimated fetal weight</b>','percentile','<b>IUGR (FGR)</b> หรือ macrosomia'],
['Singleton / multiple','จำนวนทารก','twin, triplet'],
['<b>Cord</b>','จำนวนเส้นเลือด','2 vessels = <b>single umbilical artery</b>'],
['Anatomy','สมอง หน้า กระดูกสันหลัง หัวใจ 4 ห้อง LVOT/RVOT ผนังท้อง ไต แขนขา','ความผิดปกติที่ระบุ'])
+'<p>ใบ anomaly scan ใน p95 มีค่าเพิ่มอีก 6 อย่าง: OFD · posterior ventricle · transcerebellar diameter · cisterna magna · <b>nuchal fold</b> · humerus length แล้วปิดท้ายด้วย <b>Maternal diagnosis</b> ซึ่งเขียนรูปแบบเดียวกับคำตอบสอบ คือ G… GA … with AMA, with primary infertility</p>'
+ex('สายสะดือปกติมี 3 เส้น (<b>artery 2 + vein 1</b>) พบ artery เส้นเดียวให้หาความผิดปกติอื่นของหัวใจและไต ถ้าพบเดี่ยว ๆ โอกาสโครโมโซมผิดปกติไม่สูง แต่ยังต้องติดตามการเจริญเติบโต')
+ex('ค่าปกติของสมองส่วนหลังและ nuchal fold ดู R05 เพิ่ม: <b>ventricle และ cisterna magna &lt; 10 mm · nuchal fold &lt; 6 mm</b>'))
+box('ตัวเลขน้ำคร่ำและขนาดทารก','p94',tb(['','น้อย','มาก'],['<b>AFI</b> (รวม 4 ช่อง)','≤ 5 cm','≥ 24 cm'],['<b>DVP</b> (แอ่งลึกสุด)','≤ 2 cm','≥ 8 cm'])
+gl('RTCOG OB 66-030 (2566)','<p>ใช้เกณฑ์น้ำคร่ำชุดเดียวกับที่ไฟล์จด · <b>FGR</b> เมื่อ AC หรือ EFW &lt; P10 · low-lying เมื่อขอบรกห่าง internal os ≤ 2 cm ในไตรมาส 3 · เปลี่ยน EDC ตาม US ได้เมื่อต่างเกินเกณฑ์ตามอายุครรภ์ (ดูตาราง R05) {{R:3}}</p>')
+ex('สาเหตุที่ต้องคิดต่อ: <b>oligo</b> = น้ำเดิน ไตทารกผิดปกติ FGR เกินกำหนด · <b>poly</b> = เบาหวาน กลืนไม่ได้ (esophageal/duodenal atresia, สมอง) แฝด TTTS · ครึ่งหนึ่งไม่พบสาเหตุ')
+df('ไฟล์ใช้คำว่า IUGR · คำปัจจุบันคือ <b>fetal growth restriction (FGR)</b> เขียนคู่กันได้'))
+box('เจอ placenta previa แล้วพูดต่อ','p94',ul('<b>ห้าม PV</b> จนกว่าจะรู้ตำแหน่งรก','ถามเลือดออกไม่เจ็บ และ<b>ประวัติผ่าคลอด</b> (เสี่ยง placenta accreta)','งดเพศสัมพันธ์และงานหนัก มาทันทีเมื่อเลือดออก','ตรวจตำแหน่งซ้ำด้วย TVS ในไตรมาส 3','totalis คลอดทาง<b>ผ่าตัดคลอด</b> จองเลือดไว้')
+ex('<b>TVS ปลอดภัยและแม่นกว่า TAS</b> ในการวัดระยะจากรกถึงปาก os เพราะหัวตรวจไม่ผ่านเข้าปากมดลูก · previa + เคยผ่าคลอด 1, 2, 3 ครั้ง มี accreta ราว 3, 11, 40% {{R:4}}')
+df('ใบในไฟล์แยก totalis/marginalis ตามแบบเก่า · ปัจจุบันเรียกแค่ <b>placenta previa</b> (ปิดถึง os) กับ <b>low-lying placenta</b> ถ้าข้อสอบให้ใบแบบเก่าให้ลอกคำในใบมาได้เลย'))
+fin(['BMI ปกติเพิ่ม <b>11.5–16 kg</b> · อ้วน 5–9 kg','AFI <b>5 / 24</b> · DVP <b>2 / 8</b>','ใบ US อ่าน 7 จุด: รก น้ำคร่ำ ท่า น้ำหนัก จำนวน สายสะดือ anatomy','Cord 2 vessels = <b>single umbilical artery</b>','previa: ห้าม PV + ถามผ่าคลอดเดิม','สรุปท้ายใบด้วย GxPy GA with …'],'น้ำคร่ำ <b>“5–24, 2–8”</b> · ใบ US <b>“รก–น้ำ–ท่า–หนัก–แฝด–สาย”</b>'),
[F,OBE,USG,"RTCOG Clinical Practice Guideline OB 67-037: Placenta accreta spectrum (พ.ศ. 2567)"]))
P.append(page("R01-I3","Labor record: อ่าน partograph หาความผิดปกติของการคลอด (p96–97)",["EFM & labor record","Normal & abnormal labor"],
intro('ให้ labor curve มาแล้วถามว่าผิดปกติอย่างไรและจะทำอะไร คะแนนอยู่ที่<b>ชื่อความผิดปกติ + ช่วงเวลาที่เกิด</b> แล้วจัดการเป็นขั้นด้วย <b>3P</b> ไฟล์จดว่าข้อสอบเคยเฉลยสาเหตุเป็น hypotonic uterine contraction และ persistent occiput posterior {{R:1}}')
+box('ประโยควินิจฉัย: ต้องมีเวลา','p96','<p><b>GxPy GA … weeks in labor with …</b> ตามด้วยช่วงเวลา เพราะเวลาเปลี่ยนความหมายของกราฟ</p>'
+ul('with <b>protracted active phase of dilatation</b> at 13.00–15.00 น.','with <b>secondary arrest of dilatation</b> at 17.00–19.00 น.','with prolonged second stage')
+ex('กราฟเดียวมีได้หลายความผิดปกติต่อกัน เช่น เปิดช้าก่อนแล้วจึงหยุด ให้เขียนทุกช่วง · แกนนอนเป็นเวลา จึงต้อง<b>หาความชันเอง</b>: cm ที่เปิดเพิ่ม ÷ จำนวนชั่วโมง'))
+box('เกณฑ์ Friedman ที่ข้อสอบใช้','p96–97',tb(['ความผิดปกติ','ครรภ์แรก','ครรภ์หลัง','รักษา'],
['<b>Prolonged latent phase</b>','&gt; 20 ชม. (เฉลี่ย 9 · บน 18.5)','&gt; 14 ชม. (เฉลี่ย 6 · บน 13.5)','<b>พักและยาแก้ปวด</b> · oxytocin หรือ C/S เมื่อมีข้อบ่งชี้'],
['<b>Protracted active phase</b>','&lt; 1.2 cm/ชม.','&lt; 1.5 cm/ชม.','เฝ้าและประคับประคอง · C/S ถ้า CPD'],
['<b>Protracted descent</b>','&lt; 1 cm/ชม.','&lt; 2 cm/ชม.','เฝ้าและประคับประคอง · C/S ถ้า CPD'],
['Prolonged deceleration phase','&gt; 3 ชม.','&gt; 1 ชม.','oxytocin ถ้าไม่ CPD'],
['<b>Secondary arrest of dilatation</b>','&gt; 2 ชม.','&gt; 2 ชม.','C/S ถ้า CPD'],
['<b>Arrest of descent</b>','&gt; 1 ชม.','&gt; 1 ชม.','C/S ถ้า CPD'],
['Failure of descent','ไม่ลงเลยใน deceleration phase หรือระยะที่สอง','เหมือนกัน','C/S ถ้า CPD'],
['<b>Prolonged second stage</b>','&gt; 2 ชม. (เฉลี่ย 50 นาที)','&gt; 1 ชม. (เฉลี่ย 20 นาที)','epidural บวกได้อีก 1 ชม. · หัตถการช่วยคลอด · CPD หรือ FHR ไม่ดี = C/S'])
+'<p>ลายมือขีดฆ่า prolonged deceleration phase และ failure of descent เพื่อตัดออกจากสิ่งที่ต้องท่อง และกำกับว่า <b>protracted descent วินิจฉัยหลังเปิด 8 cm</b></p>'
+ex('ศีรษะเริ่มลงเร็วจริงเมื่อปากมดลูกเปิดราว 8 cm ขึ้นไป (deceleration phase ต่อระยะที่สอง) ก่อนหน้านั้นศีรษะยังสูงอยู่ถือว่าปกติ จึงห้ามเรียก protracted descent เร็วเกินไป')
+gl('ACOG CPG 8 (2024)','<p><b>Active phase เริ่มที่ 6 cm</b> · prolonged latent &gt; 16 ชม. · <b>arrest of dilation</b> = ≥ 6 cm ถุงน้ำแตกแล้ว ไม่คืบ 4 ชม. ทั้งที่หดดี หรือ 6 ชม. ที่ให้ oxytocin แล้วยังหดไม่พอ · prolonged second stage = <b>เบ่ง &gt; 3 ชม. ครรภ์แรก, &gt; 2 ชม. ครรภ์หลัง</b> {{R:2}}</p>')
+df('ตารางในไฟล์เป็น Friedman เดิม ถ้าโจทย์ให้หาชื่อความผิดปกติหรือใช้คำว่า protracted/secondary arrest ให้<b>ตอบตามตารางนี้</b> แต่ถ้าถามว่าผ่าคลอดได้หรือยัง ให้ใช้เกณฑ์ 6 cm / 4–6 ชม. เพื่อไม่ผ่าเร็วเกินไป'))
+box('หาสาเหตุ','p96',tb(['ช่วง','สาเหตุที่จดไว้'],
['ก่อนเปิดหมด','<b>hypotonic uterine contraction</b> · CPD · asynclitism · ท่าหรือส่วนนำผิดปกติ · ให้ยาสงบเร็วไป · เจาะน้ำคร่ำเร็วไป'],
['<b>ระยะที่สอง</b>','epidural analgesia · ยาสงบมาก · แม่หมดแรง · <b>occiput posterior persistent (OPP)</b>'])
+ex('อ่านช่อง contraction ในใบเสมอ หดดีคือ <b>ทุก 2–3 นาที นาน 40–60 วินาที</b> (หรือ ≥ 200 Montevideo units) ถ้าหดทุก 5 นาที นาน 25 วินาที สาเหตุคือแรงบีบ ถ้าหดดีแล้วยังไม่คืบจึงคิดถึง CPD และท่า'))
+box('จัดการเป็นขั้น','p96–97',ol('<b>ประเมิน 3P</b>: power (แรงหดตัว) · passage (เชิงกราน) · passenger (ขนาด ท่า ส่วนนำ station)','ดูให้ครบก่อนสั่งยา: <b>FHS เป็นอย่างไร · ถุงน้ำคร่ำแตกหรือเจาะหรือยัง</b> · สีน้ำคร่ำ','<b>ไม่มี CPD</b>: ประคับประคอง ให้น้ำ แก้ปวด ปัสสาวะให้ว่าง → <b>augmentation</b> (เจาะน้ำคร่ำ + oxytocin) → บันทึก V/S, FHS, contraction','เปิดหมด <b>station ≥ +2 และ FHR ดี</b> → ใช้หัตถการช่วยคลอด (vacuum/forceps)','<b>มี CPD หรือ FHR ไม่ดี</b> → C/S','ดู EFM คู่กัน: <b>category II ให้ทำ intrauterine resuscitation</b> ก่อน')
+'<p>พูดว่า: "ขั้นแรกขอประเมิน 3P ค่ะ มดลูกหดทุก 5 นาที นาน 30 วินาที เชิงกรานตรวจแล้วกว้างพอ ทารกท่าศีรษะ น้ำหนักประมาณ 3,000 กรัม จึงคิดว่าเกิดจาก<b>แรงหดตัวไม่พอ</b> จะเจาะถุงน้ำและให้ oxytocin พร้อมติด EFM ค่ะ"</p>'
+ex('<b>OPP</b>: คลำ posterior fontanelle อยู่ด้านหลัง แม่ปวดหลังมาก ส่วนใหญ่หมุนเองได้ ถ้าค้างในระยะที่สองลองหมุนด้วยมือ แล้วเลือกหัตถการเมื่อเข้าเงื่อนไข ไม่ใช่ผ่าทันที')
+df('ตารางเขียนรักษา prolonged latent phase ว่า bed rest · ความหมายคือ <b>therapeutic rest</b> (พัก + ยาแก้ปวด) ไม่ได้บังคับนอนนิ่ง และ<b>ห้ามผ่าคลอดเพราะ latent phase นาน</b>อย่างเดียวถ้าแม่ลูกปกติ'))
+fin(['ประโยค: GxPy GA … in labor with <b>ชื่อความผิดปกติ at เวลา</b>','Friedman: latent <b>20/14</b> · dilate <b>1.2/1.5</b> · descent <b>1/2</b> · arrest dilate 2 ชม. · arrest descent 1 ชม. · second stage <b>2/1</b>','จัดการเริ่มที่ <b>3P</b> แล้วตอบเป็น step','ไม่ CPD = augment · +2 FHR ดี = หัตถการ · CPD หรือ FHR แย่ = C/S','ต้องพูดถึง <b>FHS และถุงน้ำคร่ำ</b>','คำเฉลยที่เคยออก: hypotonic contraction และ OPP'],'<b>“ช้า = protracted · นิ่ง = arrest”</b> ตัวเลข 20–14, 1.2–1.5, 1–2, 2–1'),
[F,C8]))
P.append(page("R01-I4","อ่าน EFM/NST (1): 9 ขั้นตอน · deceleration · sinusoidal (p98–99, 103)",["EFM & labor record","Fetal surveillance & FGR"],
intro('กระดาษ tracing ให้คะแนนตามลำดับการอ่าน จึงต้องพูดครบทุกหัวข้อแม้จะปกติ จำชื่อก่อน: <b>NST = ก่อนเจ็บครรภ์ (antepartum) · EFM = ระหว่างเจ็บครรภ์ (intrapartum)</b> แล้วไล่ baseline → variability → acceleration → deceleration → สรุป {{R:1}}')
+box('ลำดับการอ่าน 9 ขั้น','p98–99',tb(['ขั้น','พูดอะไร'],
['0','ชื่อผู้ป่วย และ <b>GA</b>'],
['1','เป็นการตรวจอะไร: <b>NST หรือ EFM</b>'],
['2','คุณภาพกระดาษ: good / poor'],
['3','ความเร็วกระดาษ: <b>1 หรือ 3 cm/นาที</b>'],
['4','<b>Baseline</b>: ปกติ 110–160 ครั้ง/นาที · ลายมือเตือนให้เขียนเป็นช่วง<b>กว้างไม่เกิน 10</b> เช่น 140–150'],
['5','<b>Variability</b>: absent (เส้นเรียบ) · minimal · moderate · marked · sinusoidal'],
['6','Periodic change และ<b>การหดตัวของมดลูก</b>: frequency, duration, intensity'],
['7','<b>Acceleration</b>: กี่ครั้งในกี่นาที'],
['8','<b>Deceleration</b>: ชนิดไหน กี่ครั้งในกี่นาที'],
['9','<b>สรุป</b>: GxPy GA … weeks with NST/EFM … due to … · NST ตอบ reactive/nonreactive · EFM ตอบ category'])
+ex('ความเร็วกระดาษเปลี่ยนหน้าตากราฟ: ที่ 3 cm/นาที 10 นาทียาว 30 cm แต่ที่ 1 cm/นาทีเหลือ 10 cm ถ้าไม่ดูจะนับ contraction และระยะเวลา deceleration ผิดทั้งหมด')
+df('การเขียน baseline เป็นช่วงเป็นธรรมเนียมในข้อสอบ · นิยามมาตรฐานคือ<b>ค่าเฉลี่ยปัดเป็นทีละ 5 ครั้ง/นาที</b> ในช่วง 10 นาที ไม่รวม accel/decel จึงตอบ "baseline ประมาณ 145" ได้เช่นกัน'))
+box('Variability','p98',tb(['ระดับ','แอมพลิจูด (ครั้ง/นาที)','คิดถึง'],['<b>Absent</b>','มองไม่เห็น เส้นเรียบ','ทารกเป็นกรดจนกว่าจะพิสูจน์'],['<b>Minimal</b>','≤ 5','หลับ ยาแก้ปวด <b>MgSO₄</b> ก่อนกำหนด ขาดออกซิเจน'],['<b>Moderate</b>','<b>6–25</b>','<b>ปกติ บอกว่าไม่เป็นกรดขณะนั้น</b>'],['Marked','&gt; 25','ระยะแรกของการขาดออกซิเจน หรือการเคลื่อนไหวมาก'])
+'<p>สาเหตุที่ variability ลดที่พบบ่อยสุดในไฟล์คือ<b>ยาระงับปวด</b> และ 5–10 นาทีหลังให้ MgSO₄ · short-term/long-term variability เลิกแยกแล้ว</p>'
+df('ไฟล์เขียน moderate เป็น "6–25 ครั้ง/นาที" เหมือนนับจำนวนลูกคลื่น · จริง ๆ คือ<b>ความสูงของการแกว่ง</b> (amplitude) และคำว่า mild ใช้ <b>minimal</b> แทน')
+ex('variability เกิดจาก sympathetic กับ parasympathetic ดึงกันตลอดเวลา สมองทารกที่ได้ออกซิเจนพอจึงทำให้เส้นหยัก เป็นเหตุให้ variability เป็น<b>ตัวทำนายที่สำคัญที่สุด</b>บนกระดาษ'))
+box('Deceleration 3 ชนิด','p98–99',tb(['','Early','Late','Variable'],
['รูปร่าง','ค่อย ๆ ลง สมมาตร','ค่อย ๆ ลง สมมาตร','<b>ลงฉับพลัน</b> รูป V, U, W'],
['เริ่มลง → ต่ำสุด','<b>≥ 30 วินาที</b>','<b>≥ 30 วินาที</b>','<b>&lt; 30 วินาที</b>'],
['เทียบกับ contraction','ต่ำสุด<b>ตรงกับ</b>ยอด','ต่ำสุด<b>หลัง</b>ยอด','ไม่แน่นอน ไม่สัมพันธ์ก็ได้'],
['สาเหตุ','<b>ศีรษะถูกกด</b>','<b>uteroplacental insufficiency</b>','<b>สายสะดือถูกกด</b>'],
['ความหมาย','physiologic · มักไม่ต่ำกว่า 110','ต้องหาสาเหตุและแก้ไข','เปลี่ยนท่า ดูว่าเป็นซ้ำไหม'])
+'<p>ทุกชนิดนาน <b>&lt; 2 นาที</b> ถ้า 2–10 นาทีเรียก prolonged deceleration เกิน 10 นาทีถือว่าเปลี่ยน baseline</p>'
+'<p><b>Shoulder</b>: ช่วงแรกสายสะดือถูกกดเบา ๆ เส้นเลือดดำซึ่งผนังบางตีบก่อน เลือดกลับน้อยลง sympathetic จึงทำให้หัวใจเร็วขึ้นชั่วคราว พอ artery ถูกกดด้วยอัตราจึงตกลงทันที · <b>Overshoot</b>: ตอนคลายตัว sympathetic ทำงานเกินก่อนกลับสู่ปกติ</p>'
+df('ไฟล์เขียน "nadir &gt; 30 วินาที แต่ &lt; 120" · ที่ถูกคือ<b>เวลาจากเริ่มลงถึงจุดต่ำสุด ≥ 30 วินาที</b> และทั้งครั้งนานไม่ถึง 2 นาที')
+df('ไฟล์ว่าไม่มี shoulder = เริ่มรุนแรง · ระบบปัจจุบันไม่ใช้ shoulder จัดความรุนแรง ให้ดู<b>เป็นซ้ำ (≥ 50% ของ contraction) ไหม และ variability เหลือเท่าไร</b> {{R:2}}'))
+box('Sinusoidal pattern','p103',fig('obr01_sinusoidal','Sinusoidal pattern: คลื่นเรียบสม่ำเสมอราว 3 รอบ/นาที ที่ความเร็วกระดาษ 3 cm/นาที')
+ul('Baseline 120–160 · amplitude <b>5–15 ครั้ง/นาที</b>','ความถี่ 2–5 รอบ/นาที','เส้นเรียบระหว่างคลื่น <b>ไม่มี acceleration</b>')
+'<p><b>สาเหตุ</b>: ทารกซีดรุนแรงจาก <b>Rh isoimmunization</b> · <b>feto-maternal hemorrhage</b> · TTTS · vasa previa ที่เลือดออก · ขาดออกซิเจนรุนแรง</p>'
+df('ตามนิยามปัจจุบันใช้ <b>3–5 รอบ/นาที ต่อเนื่อง ≥ 20 นาที</b> · ไฟล์จด 2–5 รอบ')
+ex('แกนร่วมคือ<b>ทารกซีดหรือเป็นกรดรุนแรง</b> จนสมองคุมจังหวะหัวใจไม่ได้ จัดเป็น <b>category III</b> ทันที · แยกจาก pseudosinusoidal หลังให้ opioid หรือทารกดูดนิ้ว ซึ่งเป็นช่วงสั้นและก่อนหลังกราฟปกติ · ในไทยให้คิดถึง <b>Hb Bart hydrops</b> ด้วย'))
+gl('RTCOG OB 63-025 (2563)','<p>นิยาม variability: minimal ≤ 5, moderate 6–25, marked &gt; 25 · prolonged 2–10 นาที · <b>tachysystole &gt; 5 ครั้งใน 10 นาที</b> {{R:2}}</p>')
+fin(['พูดครบ 9 ขั้นแม้ทุกอย่างปกติ','<b>Early = ศีรษะ · late = รก · variable = สายสะดือ</b>','แยกด้วยเวลาถึงจุดต่ำสุด: 30 วินาที','<b>Moderate 6–25</b> = ทารกไม่เป็นกรดขณะนั้น','ลดหลัง MgSO₄ = minimal variability จากยา','คลื่นเรียบสม่ำเสมอ = sinusoidal = ทารกซีด = <b>category III</b>'],'<b>VEAL CHOP</b>: Variable–Cord · Early–Head · Accel–Okay · Late–Placenta'),
[F,FHR]))
P.append(page("R01-I5","อ่าน EFM/NST (2): reactive NST · FAST · category I–III และการจัดการ (p98, 100–102)",["EFM & labor record","Fetal surveillance & FGR"],
intro('หลังอ่านครบแล้วต้อง<b>สรุปเป็นคำเดียว</b>และบอกว่าจะทำอะไรต่อ NST ตอบ reactive หรือ nonreactive ส่วน EFM ตอบ category จุดที่คนพลาดคือเห็น late deceleration แล้วรีบตอบ category III ทั้งที่ยังมี variability {{R:1}}')
+box('NST: แปลผล','p100',tb(['ผล','เกณฑ์ในไฟล์','ทำต่อ'],
['<b>Reactive</b>','baseline 110–160 · เพิ่ม <b>≥ 15 ครั้ง/นาที นาน ≥ 15 วินาที ≥ 2 ครั้งใน 20 นาที</b>','ปกติ ตรวจซ้ำตามข้อบ่งชี้'],
['<b>Nonreactive</b>','ไม่เข้าเกณฑ์ใน <b>40 นาที</b> (เผื่อรอบการหลับของทารก)','FAST หรือ <b>BPP / CST</b>'],
['Suspicious','มี accel แต่ไม่ถึง 15×15 หรือน้อยกว่า 2 ครั้งใน 20 นาที','ซ้ำใน 24–48 ชม. หรือใช้วิธีอื่น'],
['Uninterpretable','กระดาษคุณภาพไม่ดี','ซ้ำใน 24 ชม. หรือใช้วิธีอื่นโดยเร็ว'],
['<b>FHR deceleration</b>','ต่ำกว่า 90 หรือลดเกิน 40 จาก baseline นานเกิน 50 วินาที','คิดถึง FGR, fetal distress, <b>oligohydramnios</b>'])
+ex('NST ดูว่าหัวใจ<b>เร่งขึ้นเมื่อทารกขยับ</b> ซึ่งต้องใช้สมองที่ไม่ขาดออกซิเจน reactive จึงเชื่อถือได้สูง แต่ nonreactive ส่วนใหญ่เป็นเพราะทารกหลับ ห้ามผ่าคลอดจากผลนี้อย่างเดียว')
+df('Suspicious ไม่มีในเกณฑ์ปัจจุบัน ถ้าไม่ครบใน 40 นาทีเรียก <b>nonreactive</b> แล้วตรวจต่อ<b>ในวันเดียวกัน</b> ไม่รอ 24–48 ชม. {{R:2}}'))
+box('FAST และ GA ต่ำกว่า 32 สัปดาห์','p101','<p><b>FAST (fetal acoustic stimulation test)</b>: NST แล้วทารกไม่ขยับ ให้กระตุ้นด้วยเสียงที่หน้าท้องแม่ 1–2 วินาที ซ้ำได้ไม่เกิน 3 ครั้ง {{R:3}}</p>'
+tb(['','เกณฑ์'],['Reactive FAST','หลังกระตุ้น เพิ่ม ≥ 15 ครั้ง/นาที นาน ≥ 15 วินาที'],['Nonreactive FAST','ไม่เพิ่มตามเกณฑ์ → BPP หรือ CST'],['<b>GA &lt; 32 สัปดาห์</b>','เพิ่ม <b>≥ 10 ครั้ง/นาที นาน ≥ 10 วินาที ≥ 2 ครั้งใน 20 นาที</b>'])
+ex('ก่อน 32 สัปดาห์ระบบประสาทส่วนกลางยังไม่สมบูรณ์ accel จึงเตี้ยและสั้น ต้อง<b>บอก GA ก่อนแปลผล</b>เสมอ ไม่เช่นนั้นจะอ่าน nonreactive ผิด · FAST ช่วยลดผล nonreactive ลวงจากทารกหลับ')
+gl('RTCOG OB 64-026 (2564)','<p>NST มักเริ่มที่ 32 สัปดาห์ · nonreactive → BPP/CST · <b>BPP 8–10 ปกติ · 6 ตรวจซ้ำใน 24 ชม. · 4 ตรวจซ้ำในวันเดียวกัน · 0–2 คลอด</b> · modified BPP = NST + DVP &gt; 2 cm {{R:2}}</p>'))
+box('Three-tiered system','p98, 102',tb(['Category','ต้องมี'],
['<b>I ปกติ</b><br>ครบทุกข้อ','baseline 110–160 · <b>moderate variability</b> · ไม่มี late หรือ variable deceleration · มี early decel หรือ accel หรือไม่ก็ได้'],
['<b>II ก้ำกึ่ง</b><br>ทุกอย่างที่ไม่ใช่ I หรือ III',ul('bradycardia ที่ยังมี variability · tachycardia','minimal หรือ marked variability · absent แต่ไม่มี decel ซ้ำ','กระตุ้นแล้วไม่มี accel','<b>recurrent variable</b> + minimal/moderate variability','<b>recurrent late</b> + moderate variability','prolonged deceleration 2–10 นาที','variable แบบคืนช้า มี overshoot หรือ shoulder')],
['<b>III ผิดปกติ</b>',ul('<b>Absent variability</b> ร่วมกับข้อใดข้อหนึ่ง: recurrent late · recurrent variable · bradycardia','<b>Sinusoidal pattern</b>')])
+'<p>ลายมือย้ำ 2 ข้อที่ออกจริง: <b>early deceleration = category I</b> · <b>minimal variability + recurrent late = category II</b></p>'
+ex('ถามตัวเองคำเดียว: <b>variability หายไปหมดหรือยัง</b> ถ้ายังเห็นหยักแม้เล็กน้อยก็ยังไม่ใช่ III (ยกเว้น sinusoidal) ตารางไม่ได้เขียน minimal + late ไว้ตรง ๆ แต่ category II คือที่รวมของทุกอย่างที่เหลือ'))
+box('จัดการตาม category','p96, 102',tb(['Category','ทำอะไร'],
['I','คลอดต่อ เฝ้าตามปกติ'],
['<b>II</b>','<b>Intrauterine resuscitation (IUR)</b> → หาสาเหตุ → ประเมินซ้ำ · มี accel หรือ moderate variability เฝ้าต่อได้ · ไม่ดีขึ้นพิจารณาคลอด'],
['<b>III</b>','IUR พร้อม<b>เตรียมคลอดทันที</b> แก้ไม่ดีขึ้นให้คลอดทางที่เร็วที่สุด'])
+'<p><b>IUR พูดเป็นขั้น</b></p>'+ol('<b>ตะแคงซ้าย</b>หรือเปลี่ยนท่า','<b>หยุด oxytocin</b>','IV fluid bolus วัด BP แก้ความดันต่ำ','<b>PV</b>: สายสะดือย้อยไหม เปิดเท่าไร เลือดออกไหม','มดลูกบีบถี่เกิน: terbutaline 0.25 mg SC','recurrent variable: พิจารณา <b>amnioinfusion</b>','แจ้งทีมสูติ วิสัญญี กุมาร')
+gl('ขัดกันเรื่องออกซิเจน','<p>RTCOG OB 63-025 (2563) ยังรวม <b>O₂</b> ไว้ใน IUR {{R:4}} · ACOG CPG 10 (2025) <b>ไม่แนะนำให้เป็นประจำ</b>ถ้าแม่ไม่ขาดออกซิเจน {{R:5}} ตอบสอบไทยเขียนได้ แต่ให้อยู่ท้ายรายการ</p>')
+ex('ตัวอย่างคำตอบเต็ม: "EFM คุณภาพดี 3 cm/นาที baseline 150 <b>minimal variability</b> ไม่มี acceleration มี late deceleration ทุกครั้งที่หดตัว หดทุก 2 นาที สรุป G1P0 GA 39 weeks in labor with <b>EFM category II</b> สงสัยมดลูกบีบถี่จาก oxytocin จะหยุด oxytocin ตะแคงซ้าย ให้น้ำ และประเมินซ้ำ"'))
+fin(['NST: <b>15 × 15 × 2 ครั้ง ใน 20 นาที</b> · &lt; 32 สัปดาห์ใช้ <b>10 × 10</b>','Nonreactive ต้องรอครบ 40 นาที แล้วทำ FAST หรือ BPP','Category I ต้อง<b>ครบทุกข้อ</b>','Category III = <b>absent + late/variable/bradycardia</b> หรือ sinusoidal','Minimal + recurrent late = <b>II ไม่ใช่ III</b>','Category II = IUR: ตะแคง หยุดยา ให้น้ำ PV'],'IUR <b>“ตะแคง–หยุด–น้ำ–PV–คลายมดลูก”</b>'),
[F,ANT,"ACOG Practice Bulletin 229: Antepartum Fetal Surveillance (2021)",FHR,C10]))
GTD="EOTTD–ESGO–GCIG–ISSTD Practice Guidelines: Gestational Trophoblastic Disease (J Clin Oncol 2025)"
FGTD="FIGO: Diagnosis and Management of Gestational Trophoblastic Disease (2025 update)"
P.append(page("R01-I6","โครงบรรยาย ultrasound นรีเวช + Molar pregnancy (p129–131)",["Spot diagnosis","Gestational trophoblastic disease","Uterine & endometrial disease"],
intro('โจทย์ ultrasound ของไฟล์นี้ถามสามอย่างเสมอ: <b>บรรยายภาพ → วินิจฉัย → จัดการ</b> หน้านี้เริ่มจากโครงบรรยายที่ใช้ได้กับทุกภาพนรีเวช แล้วต่อด้วย molar pregnancy ซึ่ง<b>เคยออก 2 ครั้ง (R4/56, R1/55)</b> โดยให้ภาพ US มาแล้วถามวินิจฉัยและการรักษา {{R:1}}')
+box('บรรยาย US นรีเวช 3 ส่วน','p129',tb(['ลำดับ','พูดอะไร'],
['<b>1 ชนิดการตรวจ</b>','TVS, TRS หรือทางหน้าท้อง · โจทย์มักให้ประวัติมาด้วย'],
['<b>2 มดลูก</b>','<b>anteverted / retroverted</b> (ดูว่าโค้งเข้าหาหรือออกจากกระเพาะปัสสาวะ ส่วนใหญ่ A/V) · ขนาด กว้าง × ยาว × สูง · <b>endometrial thickness</b>'],
['<b>3 รังไข่</b>','ข้างขวา/ซ้าย ขนาด · ก้อน: <b>hyper / hypo / mixed echoic</b> ขนาด · มี <b>solid part, septation</b> ไหม'])
+tb(['โรค','คำบรรยายพร้อมใช้'],
['<b>Myoma</b>','mixed echoic mass at anterior/posterior wall, size … × … cm'],
['<b>Adenomyosis</b>','<b>globular-shaped uterus</b>, inhomogeneous myometrium, size …'],
['<b>Mole</b>','<b>multiple vesicular lesion</b> เต็มโพรงมดลูก (snowstorm)'])
+ex('myoma มี<b>ขอบเขตชัด</b> (pseudocapsule) ส่วน adenomyosis <b>ขอบไม่ชัด</b> ผนังหน้าและหลังหนาไม่เท่ากัน จึงห้ามเรียก adenomyosis ว่าก้อนขอบชัด')
+df('ลายมือจดว่าวัยหมดประจำเดือนเยื่อบุ &gt; 4 mm = หนา · ใช้กับหญิงที่<b>มีเลือดออก</b>และเป็นเกณฑ์ให้เก็บชิ้นเนื้อ ไม่ใช่เกณฑ์คัดกรองคนไม่มีอาการ'))
+box('Molar pregnancy: ภาพและวินิจฉัย','p129, 131',fig('obr01_mole','Molar pregnancy: โพรงมดลูกเต็มด้วยถุงน้ำเล็กจำนวนมาก ไม่เห็นทารก')
+'<p><b>บรรยาย</b>: มดลูกโต โพรงมีจุดถุงน้ำเล็กกระจายทั่ว ไม่เห็น gestational sac หรือ embryo · รังไข่สองข้างโตมีถุงน้ำหลายช่อง</p>'
+'<p><b>วินิจฉัย</b>: GxPy GA … weeks with <b>molar pregnancy with bilateral theca lutein cysts</b> — อย่าลืมส่วนหลัง เพราะภาพในข้อสอบให้มาคู่กัน</p>'
+ex('ถุงน้ำคือ chorionic villi ที่บวมน้ำ · trophoblast ที่มากเกินสร้าง <b>β-hCG สูงมาก</b> จึงกระตุ้นรังไข่เป็น theca lutein cyst กระตุ้น TSH receptor จน <b>hyperthyroid</b> และทำให้แพ้ท้องรุนแรงกับ preeclampsia ก่อน 20 สัปดาห์ อาการทั้งหมดจึงมาจากสาเหตุเดียว'))
+box('ก่อนผ่าตัด','p129–131',ol('<b>Admit</b> · ซักประวัติ ตรวจร่างกาย ตรวจภายใน หาความผิดปกติและภาวะแทรกซ้อน','<b>Lab</b>: CBC, UA, BUN/Cr, LFT, uric acid, FBS · <b>β-hCG</b> · <b>thyroid function (T3/T4, FT4, TSH)</b> · PT/PTT','<b>Blood group, Rh</b> ผู้ป่วยและสามี · anti-HIV ± HBsAg, VDRL','<b>CXR</b> · ultrasound ก่อนและหลังทำ','<b>แก้ภาวะแทรกซ้อนก่อน</b>: ซีด ความดันสูง hyperthyroidism')
+ex('CXR ใช้เป็นฐานเทียบเพราะ GTN <b>ไปปอดบ่อยที่สุด</b> · ไทรอยด์เป็นพิษที่ไม่ได้คุมเสี่ยง thyroid storm ตอนดมยา · <b>Rh ลบต้องได้ anti-D</b>'))
+box('Suction curettage: คำสั่ง','p130–131',tb(['ช่วง','คำสั่งในไฟล์'],
['<b>Pre-op</b>','NPO · NSS enema · 5% D/N/2 1,000 mL IV 120 mL/ชม. · <b>PRC 4 unit ไปห้องผ่าตัด</b> · ampicillin 1 g หรือ <b>cefazolin 1 g IV</b>'],
['<b>ผ่าตัด</b>','set OR for <b>suction curettage</b> · <b>ชิ้นเนื้อส่งพยาธิวิทยา</b> · มีบุตรพอแล้วตัดมดลูก (TAH) ได้'],
['<b>Post-op</b>','ตื่นดีกินอาหารปกติ · บันทึก V/S · ดูเลือดทางช่องคลอดและการหดตัวของมดลูก · <b>oxytocin 20 unit ใน 5% D/N/2 1,000 mL IV 120 mL/ชม.</b> · serial Hct · <b>β-hCG ภายใน 24 ชม.</b>'])
+ex('ใช้เครื่องดูดเพราะมดลูกโตและนุ่ม ขูดด้วยเหล็กเสี่ยงทะลุ · เริ่ม oxytocin <b>หลังปากมดลูกเปิดและเริ่มดูดแล้ว</b> ถ้าให้ก่อนอาจดัน trophoblast เข้ากระแสเลือด · <b>ไม่ผ่า theca lutein cyst</b> เพราะยุบเองเมื่อ hCG ลด')
+df('ตัดมดลูกลดโอกาสลุกลามเฉพาะที่ แต่<b>ไม่กันการแพร่กระจาย</b> ยังต้องตรวจ hCG ต่อครบ · suction เป็นวิธีมาตรฐาน {{R:2}}'))
+box('ติดตามและคุมกำเนิด','p130–131',ul('ซักประวัติ ตรวจร่างกาย PV ทุก 2 สัปดาห์','<b>β-hCG ทุกสัปดาห์จนปกติ 3 ครั้งติดกัน = remission</b>','หลัง remission: ทุก 1 เดือน × 6 เดือน แล้วทุก 2 เดือน × 6 เดือน (รวม 1 ปี)','CXR ซ้ำเมื่อสงสัย malignant GTD','คุมกำเนิด: <b>ถุงยางจน remission แล้วยาเม็ด ± ถุงยางต่อจนครบ 1 ปี</b>')
+'<p><b>สัญญาณว่าขูดไม่หมดหรือเป็น GTN</b>: เลือดยังออกและมดลูกไม่เล็กลง · <b>β-hCG ไม่ลด เพิ่มขึ้น หรือคงที่ 3 สัปดาห์</b> · มีอาการของการแพร่กระจาย เช่น ไอเป็นเลือด ปวดศีรษะ</p>'
+gl('FIGO 2025 · EOTTD–ESGO 2025','<p>หลัง hCG ปกติ <b>ติดตามสั้นลง</b>: complete mole รายเดือน 3 เดือน (FIGO) ถึง 6 เดือน (EOTTD–ESGO) · partial mole ยืนยันปกติอีกครั้งราว 1 เดือนต่อมา {{R:2}} {{R:3}} · วินิจฉัย GTN เมื่อ hCG <b>คงที่ 4 ค่าใน 3 สัปดาห์</b> หรือเพิ่ม ≥ 10% 3 ค่าใน 2 สัปดาห์ หรือพบ choriocarcinoma</p>')
+df('ไฟล์ให้ติดตาม 1 ปี ตอบตามไฟล์ได้ในข้อสอบ แล้วเสริมว่าแนวใหม่ 3–6 เดือน · ไฟล์ห้ามยาเม็ดก่อน remission แต่ปัจจุบัน<b>ใช้ยาเม็ดได้ทันทีหลังดูด</b> ที่ต้องรอ hCG ปกติคือ<b>ห่วง</b>'))
+fin(['ภาพถุงน้ำเล็กเต็มโพรง = <b>mole</b> เติม <b>bilateral theca lutein cysts</b>','Lab ที่ห้ามลืม: <b>β-hCG · TFT · CXR · blood group Rh</b>','รักษา: แก้ภาวะแทรกซ้อน → <b>suction curettage</b> → ส่งชิ้นเนื้อ','hCG ทุกสัปดาห์จนปกติ 3 ครั้ง แล้วรายเดือน','<b>คุมกำเนิดตลอดช่วงติดตาม</b>','hCG คงที่หรือเพิ่ม = GTN'],'<b>“ตรวจ–แก้–ดูด–ส่ง–ตาม–คุม”</b>'),
[F,GTD,FGTD]))
P.append(page("R01-I7","Ectopic pregnancy: อ่านภาพ · tubal pregnancy ที่ช็อก · abdominal pregnancy (p132–133)",["Early pregnancy loss & ectopic pregnancy","Spot diagnosis"],
intro('<b>เคยออก R2/57</b>: หญิง 28 ปี ไม่เคยตั้งครรภ์ LMP 8 สัปดาห์ก่อน เลือดออกกะปริดกะปรอย 2 วัน <b>BP 80/50 ชีพจร 110</b> พร้อมภาพ US ที่ label มดลูกและปีกมดลูกไว้ ให้บรรยาย วินิจฉัย และจัดการ คะแนนหายเมื่อเขียนแค่ "ectopic" โดยไม่บอกตำแหน่งและข้าง {{R:1}}')
+box('บรรยายภาพ','p133',fig('obr01_tubal_ectopic','ซ้าย: โพรงมดลูกว่าง · ขวา: ถุงครรภ์อยู่ระหว่างมดลูก (UT) กับรังไข่ซ้าย (L OV)')
+ul('<b>No gestational sac in uterus</b> (empty uterus)','<b>Gestational sac in left adnexa</b> อยู่นอกรังไข่','พูดถึง<b>น้ำใน cul-de-sac</b> เสมอ มีหรือไม่มี')
+ex('ภาพขวาเป็น <b>tubal ring</b> วงขาวหนารอบถุงดำ แยกจากรังไข่ได้ ต่างจาก corpus luteum ที่อยู่<b>ในเนื้อรังไข่</b> · เห็น yolk sac หรือ embryo ในก้อนยืนยันแน่นอน ส่วนถุงกลางโพรงที่ไม่มีขอบสองชั้นเป็น pseudosac'))
+box('วินิจฉัยให้ได้คะแนนเต็ม','p133','<p><b>G1P0 GA 8 weeks with left tubal pregnancy with impending shock</b></p>'
+df('ไฟล์ใช้ "impending shock" · BP 80/50 ชีพจร 110 ได้ shock index ราว 1.4 ซึ่งเข้าเกณฑ์ <b>hypovolemic shock จาก ruptured ectopic</b> แล้ว เขียนว่า "ruptured left tubal pregnancy with hypovolemic shock" ชัดกว่า')
+ex('หญิงสาวท่อนำไข่แตกอาจชีพจรไม่เร็วมาก และเลือดในช่องท้อง<b>ไม่ออกทางช่องคลอด</b> เลือดกะปริดกะปรอยจึงไม่สัมพันธ์กับความรุนแรง'))
+box('จัดการ: เรียงตามความเร่งด่วน','p132–133',ol('<b>Admit · เรียกทีม · O₂ · เปิดเส้นใหญ่ให้น้ำเร็ว</b> · NPO · foley · บันทึก V/S, I/O, อาการทางหน้าท้อง','<b>Hct ทันทีและซ้ำ</b> · CBC, UA, BUN/Cr, electrolyte · anti-HIV, HBsAg, VDRL · blood group <b>Rh</b>','<b>PRC 2–4 unit</b> ให้เมื่อมีข้อบ่งชี้ Hct ตกมากตามเลือดทันที','<b>อธิบายและขอความยินยอม</b>: ท้องอยู่ผิดที่ ไม่สามารถอยู่ต่อได้ ต้องผ่าตัด','<b>Set OR emergency: exploratory laparotomy with left salpingectomy</b> · cefazolin 1 g IV · เตรียมผิวท้องน้อยและฝีเย็บ','<b>ส่งชิ้นเนื้อ</b>พยาธิวิทยา')
+'<p>พูดกับผู้ป่วย: "ผล ultrasound พบว่าตั้งครรภ์ที่<b>ท่อนำไข่ข้างซ้าย</b>และน่าจะมีเลือดออกในท้อง ต้องผ่าตัดด่วนเพื่อหยุดเลือด ครรภ์นี้เก็บไว้ไม่ได้ แต่<b>อีกข้างยังมีโอกาสตั้งครรภ์ได้</b>ค่ะ"</p>'
+ex('ให้น้ำหรือเลือด<b>พร้อมไปกับ</b>การเข้าห้องผ่าตัด ไม่ใช่รอให้ความดันปกติก่อน เพราะแหล่งเลือดยังไม่ถูกห้าม · ต้องมี <b>UPT หรือ β-hCG</b> ในคำตอบด้วยแม้ไฟล์ไม่ได้เขียน')
+gl('ACOG PB 193 (2018)','<p><b>V/S ไม่คงที่หรือสงสัยแตก = ผ่าตัด</b> · คงที่ ไม่แตก ติดตามได้ จึงพิจารณา methotrexate · ผ่าผ่านกล้องเป็นวิธีที่นิยมเมื่อผู้ป่วยคงที่ {{R:2}}</p>'))
+box('หลังผ่าตัดและกลับบ้าน','p132–133',ul('นอนราบ 6 ชม. (หลังระงับความรู้สึกทางไขสันหลัง) · foley · ดูเลือดที่แผลและช่องคลอด','<b>Family counseling</b>: แนะนำคุมกำเนิด และบอกโอกาสเกิดซ้ำ <b>10%</b> (ตัวพิมพ์ 10–14%)','ครรภ์หน้าต้อง<b>มาตรวจทันทีที่ขาดประจำเดือน</b>ทำ TVS ยืนยันว่าอยู่ในมดลูก','นัดดูแผลและฟังผลชิ้นเนื้อ','Rh ลบให้ <b>anti-D</b>')
+df('ไฟล์ใส่ <b>oxytocin</b> ในคำสั่งหลังผ่า แต่ salpingectomy ไม่ได้ทำกับโพรงมดลูก จึง<b>ไม่มีข้อบ่งชี้</b> ไม่ต้องเขียน'))
+box('วินิจฉัยแยกโรคและคำถามที่คนไข้มักถาม','p132–133',tb(['โรค','จุดแยก'],['<b>Ruptured corpus luteum cyst</b>','UPT ลบ หรือก้อนอยู่ในเนื้อรังไข่ · ช็อกได้เหมือนกัน'],['Threatened / incomplete abortion','เห็นถุงครรภ์หรือชิ้นเนื้อในโพรง ปากมดลูกเปิดใน incomplete'],['Ovarian torsion','ปวดบิดทันที อาเจียน UPT ลบ'],['PID / appendicitis','ไข้ ตกขาว หรือปวดย้ายมาท้องน้อยขวา'])
+ul('<b>"ย้ายเด็กเข้ามดลูกได้ไหม"</b> — ทำไม่ได้ ไม่มีวิธีใดย้ายได้ และถ้าปล่อยไว้ท่อจะแตกเสียเลือดถึงชีวิต','<b>"ตัดท่อข้างเดียวแล้วมีลูกได้ไหม"</b> — ได้ ถ้าอีกข้างปกติ','<b>"เกิดเพราะอะไร"</b> — ท่อนำไข่เคยอักเสบ (PID, chlamydia) เคยผ่าตัดท่อ เคยท้องนอกมดลูก สูบบุหรี่ หลายคนไม่พบสาเหตุ','<b>"ควรเว้นนานเท่าไร"</b> — คุมกำเนิดจนร่างกายและจิตใจพร้อม แล้วมาตรวจตั้งแต่ประจำเดือนขาด'))
+box('Abdominal pregnancy','p132',fig('obr01_abd_ectopic','Abdominal pregnancy: มดลูก (UTERUS) ว่าง และศีรษะทารก (FETAL HEAD) อยู่นอกมดลูก')
+'<p><b>บรรยาย</b>: ไม่เห็นครรภ์ในมดลูก · เห็น<b>ทารกและการเต้นของหัวใจนอกมดลูก</b> · ไม่เห็นน้ำใน cul-de-sac</p>'
+'<p>ไฟล์บอกว่าใช้ภาพนี้แทนเพราะหาภาพ tubal ไม่ได้ และให้จัดการแบบเดียวกัน คือรับไว้ เฝ้า V/S จองเลือด และผ่าตัด</p>'
+ex('ต่างจาก tubal ตรงที่<b>รก</b>: มักเกาะลำไส้ เยื่อบุช่องท้อง หรือเส้นเลือดใหญ่ ถ้าเลาะแล้วเลือดออกไม่หยุด โดยทั่วไปจึงผูกสายสะดือและ<b>ทิ้งรกไว้</b>เมื่อเลาะไม่ปลอดภัย และต้องผ่าโดยทีมใหญ่ ไม่ใช่ salpingectomy')
+ex('สังเกตภาพท้องแก่ที่ US เห็นผนังมดลูกแยกจากทารก คลำส่วนเด็กง่ายผิดปกติ หรือชักนำคลอดไม่สำเร็จ ให้นึกถึงภาวะนี้'))
+fin(['บรรยาย: <b>empty uterus + gestational sac in left adnexa</b> ± free fluid','วินิจฉัยต้องมี <b>ข้าง + tubal + ช็อก</b>','V/S ไม่ดี = ผ่าตัดเลย <b>ไม่ใช้ MTX ไม่รอ hCG ซ้ำ</b>','Set OR: explore lap + left salpingectomy + ส่งชิ้นเนื้อ','คุมกำเนิด · เสี่ยงซ้ำ ~10% · ครรภ์หน้ามาตรวจเร็ว','abdominal pregnancy: ระวังรก'],'<b>“ว่าง–ถุงข้าง–ช็อก–ผ่า–ส่ง–ซ้ำสิบ”</b>'),
[F,"ACOG Practice Bulletin 193: Tubal Ectopic Pregnancy (2018)"]))
P.append(page("R01-I8","PCOS: ภาพ US · Rotterdam · ตรวจและรักษาตามเป้าหมาย (p134–135)",["Spot diagnosis","Puberty, amenorrhea & menopause","Infertility"],
intro('ให้ภาพรังไข่ที่มี follicle เล็กเรียงเป็นวงแล้วถามเกณฑ์วินิจฉัย สิ่งที่ต้องซักตรวจ และการรักษา จำว่า<b>ภาพอย่างเดียววินิจฉัย PCOS ไม่ได้</b> ต้องครบ 2 ใน 3 ข้อของ Rotterdam และตัดโรคอื่นออกก่อน {{R:1}}')
+box('ภาพและเกณฑ์วินิจฉัย','p134',fig('obr01_pcos','รังไข่ซ้ายมีถุงน้ำเล็กหลายใบเรียงที่ขอบ (polycystic ovarian morphology)')
+'<p><b>บรรยาย</b>: TVS รังไข่ซ้ายขนาดราว 3.7 × 2.2 cm มี <b>follicle เล็กหลายใบเรียงตามขอบ</b> (string of pearls) ไม่มี solid part</p>'
+tb(['Rotterdam: ต้องได้ 2 ใน 3','รายละเอียด'],['<b>1 Oligo/anovulation</b>','รอบห่างกว่า 35 วันหรือปีละน้อยกว่า 8 ครั้ง'],['<b>2 Hyperandrogenism</b>','สิว ผิวมัน <b>ขนดก</b> หรือผลเลือด androgen สูง'],['<b>3 Polycystic ovaries</b>','ไฟล์จด &gt; 12 ใบต่อข้าง'])
+gl('RTCOG GY 67-034 (2567)','<p>Rotterdam 2 ใน 3 หลังตัดโรคอื่น · เกณฑ์ภาพปัจจุบันคือ <b>follicle &gt; 20 ใบต่อข้าง หรือปริมาตร &gt; 10 mL</b> · <b>วัยรุ่นภายใน 8 ปีหลังมีประจำเดือนครั้งแรกไม่ใช้ ultrasound</b> ต้องมีทั้งข้อ 1 และ 2 {{R:2}}</p>')
+df('เลข <b>12 ใบ</b>เป็นของปี 2003 เครื่องรุ่นใหม่เห็น follicle ละเอียดขึ้น ใช้ 12 จะวินิจฉัยเกิน · ถ้าช้อยมีแต่ 12 ให้เลือกตามนั้น')
+ex('ต้องตัด <b>thyroid, prolactin สูง, non-classic CAH (17-OHP)</b> และตั้งครรภ์ก่อน · ขนดกเร็ว เสียงห้าว clitoris โต = เนื้องอกสร้าง androgen ไม่ใช่ PCOS'))
+box('ซักและตรวจ 5 เรื่อง','p134',tb(['เรื่อง','ถามหรือตรวจ'],
['<b>1 ประจำเดือน</b>','รอบ ระยะ ปริมาณ ขาดนานสุดกี่เดือน เลือดออกกะปริดกะปรอย'],
['<b>2 ลักษณะเพศชาย</b>','สิว ผมบาง ขนที่หน้า อก ท้องน้อย เริ่มเมื่อไร เร็วไหม'],
['<b>3 มีบุตรยาก</b>','แต่งงานกี่ปี มีเพศสัมพันธ์บ่อยแค่ไหน คุมกำเนิดไหม เคยมีบุตรไหม'],
['<b>4 อ้วน</b>','BMI รอบเอว <b>acanthosis nigricans</b> ที่คอ รักแร้'],
['<b>5 Metabolic syndrome</b>','ความดัน เบาหวาน ไขมัน ครอบครัว นอนกรน'])
+ex('acanthosis nigricans เป็นร่องรอยของ <b>insulin resistance</b> ซึ่งเป็นตัวขับโรค: อินซูลินสูงกระตุ้น theca cell ให้สร้าง androgen และลด SHBG ที่ตับ androgen อิสระจึงยิ่งมากขึ้น'))
+box('ตรวจทางห้องปฏิบัติการ','p135',tb(['ไฟล์จด','ใช้อย่างไรในปัจจุบัน'],
['LH, estrogen, inhibin B สูง · FSH ต่ำ','อธิบายกลไกได้ แต่ <b>ไม่ใช้เป็นเกณฑ์วินิจฉัย</b>'],
['FBS, OGTT','<b>75 g OGTT</b> ทุกราย'],
['Lipid profile','ตรวจเมื่อวินิจฉัย'],
['<b>Endometrial sampling</b>','เมื่อเลือดออกผิดปกติ'])
+ex('LH สูงกว่า FSH ทำให้ follicle หลายใบเริ่มโตแต่<b>ไม่มีใบใดได้ FSH พอจนตกไข่</b> จึงค้างเรียงเป็นวง ไม่มี corpus luteum ไม่มี progesterone เยื่อบุจึงโดน estrogen อย่างเดียวจนหนา'))
+box('รักษาตามเป้าหมาย','p135',tb(['เป้าหมาย','ทำอย่างไร'],
['<b>ทุกราย: ไม่ใช้ยา</b>','ลดน้ำหนัก ออกกำลังกาย ลดได้ 5–10% ประจำเดือนและการตกไข่ดีขึ้น'],
['<b>ป้องกัน endometrial hyperplasia</b>','ยาเม็ดคุมกำเนิด หรือ <b>cyclic progestin</b> · มี spotting ต้องเก็บเยื่อบุ'],
['<b>ลด androgen</b>','ยาเม็ดที่มี antiandrogen เช่น cyproterone acetate · spironolactone'],
['เบาหวาน ไขมัน หัวใจ','metformin · statin เมื่อมีข้อบ่งชี้'],
['<b>อยากมีบุตร</b>','ชักนำไข่ตก · ไฟล์ให้ clomiphene citrate · ovarian drilling/diathermy'])
+gl('RTCOG GY 67-034 (2567) · International PCOS Guideline (2023)','<p><b>COC เป็นยาแรก</b>สำหรับประจำเดือนและขนดกในคนที่ยังไม่อยากมีบุตร · <b>letrozole เป็นยาแรกของการชักนำไข่ตก</b> {{R:2}} {{R:3}}</p>')
+df('ไฟล์ใช้ <b>clomiphene</b> เป็นตัวแรก ปัจจุบันเปลี่ยนเป็น letrozole เพราะอัตราคลอดมีชีพสูงกว่า · ไฟล์จัด ovarian drilling เป็นการรักษาไม่ใช้ยาขั้นต้น ที่ถูกเป็น<b>ทางเลือกลำดับหลัง</b>เมื่อยาไม่ได้ผล')
+df('ไฟล์ให้ทำ F/C ทุกครั้งที่มี spotting · ปัจจุบันเริ่มด้วย <b>endometrial biopsy แบบผู้ป่วยนอก</b> ในคนเสี่ยง (อ้วน PCOS unopposed estrogen) แม้อายุ &lt; 45 ปี {{R:4}}')
+ex('spironolactone ต้องใช้<b>คู่กับการคุมกำเนิด</b>เพราะทารกเพศชายเสี่ยงพัฒนาเป็นหญิง · COC ห้ามใช้ในคนเสี่ยงลิ่มเลือดหรือ migraine with aura จึงต้องถามก่อนสั่ง'))
+box('พูดกับผู้ป่วย','สรุปจาก p134–135','<p>"โรคนี้เกิดจากฮอร์โมนไม่สมดุลทำให้<b>ไข่ไม่ตก</b> ถุงที่เห็นไม่ใช่เนื้องอก ไม่ต้องผ่าออก เรื่องสำคัญคือลดน้ำหนัก ทำให้ประจำเดือนมาอย่างน้อยทุก 1–3 เดือนเพื่อกันเยื่อบุหนาเป็นมะเร็ง และตรวจเบาหวานเป็นระยะ ถ้าอยากมีลูก<b>มียาช่วยให้ไข่ตกและส่วนใหญ่ตั้งครรภ์ได้</b>ค่ะ"</p>')
+fin(['<b>Rotterdam 2 ใน 3</b> + ตัดไทรอยด์ prolactin CAH','ภาพ: เดิม 12 ใบ · ใหม่ <b>20 ใบหรือ &gt; 10 mL</b>','ตรวจ: <b>acanthosis nigricans · OGTT · lipid · BP</b>','รักษา: ลดน้ำหนักทุกราย → COC / cyclic progestin','อยากมีบุตร: <b>letrozole</b> (ไฟล์ clomiphene)','เลือดผิดปกติ = เก็บเยื่อบุ'],'<b>“ไข่ไม่ตก–ขนดก–ถุงเยอะ” เอา 2 ใน 3</b>'),
[F,"RTCOG Clinical Practice Guideline GY 67-034: Polycystic ovary syndrome (พ.ศ. 2567)","International Evidence-based Guideline for the Assessment and Management of PCOS (2023)","RTCOG Clinical Practice Guideline GY 65-025: การดูแลภาวะเลือดออกผิดปกติจากโพรงมดลูก (พ.ศ. 2565)"]))
P.append(page("R01-I9","ถุงน้ำรังไข่ในคนอยากมีบุตร: functional cyst vs endometriotic cyst (p136–137)",["Ovarian & adnexal mass","Dysmenorrhea, endometriosis & pelvic pain","Spot diagnosis"],
intro('โจทย์สองข้อนี้ใช้ประวัติเดียวกัน คือหญิง 30 ปี แต่งงาน 3 เดือน ไม่คุมกำเนิด มาเตรียมตัวก่อนมีบุตร ต่างกันแค่ภาพ: <b>ดำสนิท = functional cyst เฝ้าได้ · เทาเนียนแบบ ground glass = endometriotic cyst</b> เคยออก R4/57 และ R3/57, R3/58 {{R:1}}')
+box('บรรยายคู่กันให้เห็นความต่าง','p136–137',tb(['หัวข้อ','Functional cyst (R4/57)','Endometriotic cyst (R3/57, R3/58)'],
['มดลูก','normal uterus','normal uterus'],
['ข้างและขนาด','<b>right</b> ovarian cyst','<b>right</b> ovarian cyst 8 cm'],
['จำนวนช่อง','uniloculated','uniloculated'],
['<b>เนื้อใน</b>','<b>anechoic</b>','<b>ground-glass appearance</b>'],
['ผนังและขอบ','thin-walled, well-circumscribed','thin-walled, well-circumscribed'],
['ด้านหลังก้อน','<b>posterior acoustic enhancement</b>','มีได้'],
['สิ่งที่ต้องพูดว่าไม่มี','no solid part, no papillary projection','no solid part, no papillary projection'],
['<b>วินิจฉัย</b>','Functional cyst of <b>right</b> ovary','<b>Right</b> endometriotic cyst'])
+fig('obr01_follicular','Follicular cyst: ดำสนิท ผนังบาง และมีแถบสว่างหลังก้อน (ลูกศร)')
+fig('obr01_endometrioma','Endometriotic cyst: เนื้อในเทาสม่ำเสมอทั้งถุงแบบ ground glass')
+'<p>ไฟล์เตือน 2 ข้อ: <b>ต้องระบุข้าง</b> และตอบแค่ "right ovarian cyst" ได้คะแนนครึ่งเดียว</p>'
+df('ลายมือเรียก endometriotic cyst ว่า hyperechoic · คำที่แม่นกว่าคือ <b>homogeneous low-level internal echoes</b> ก้อนที่ขาวจัดจริงให้นึกถึง dermoid')
+ex('เลือดเก่าในถุงทำให้สะท้อนเสียงอ่อนเท่ากันทั้งก้อนจึงดูเหมือนกระจกฝ้า ส่วนน้ำใสไม่สะท้อนเลยจึงดำ และเสียงผ่านไปแรงกว่าเนื้อข้าง ๆ จึงเกิดแถบสว่างด้านหลัง · hemorrhagic cyst เป็น<b>ลายตาข่าย</b>และหายเองใน 6–8 สัปดาห์'))
+box('Functional cyst: จัดการ','p136',tb(['กลุ่ม','ทำอะไร'],
['<b>ไม่มีอาการ และ &lt; 6 cm</b>','<b>Reassure</b> หายเองใน 2–3 เดือน · <b>นัด US ซ้ำ 3 เดือน</b> · ± ยาเม็ดเพื่อกัน follicle ใบใหม่โต'],
['<b>มีอาการ · ไม่ยุบ · &gt; 6 cm</b>','laparoscopic cystectomy'])
+'<p>Investigation เพิ่ม: <b>ไม่ต้อง</b></p>'
+df('ผู้ป่วยรายนี้<b>อยากมีบุตร</b>จึงไม่ควรให้ยาเม็ดคุมกำเนิด และยาเม็ดไม่ได้ทำให้ถุงเดิมยุบเร็วขึ้น · LMP 3 สัปดาห์ก่อนและไม่คุมกำเนิด ควรเติม <b>UPT</b> เพราะอาจเป็น corpus luteum ของครรภ์อ่อน')
+gl('ACOG PB 174 (2016)','<p>simple cyst ขนาด <b>≤ 10 cm</b> โอกาสเป็นมะเร็งต่ำมาก เฝ้าด้วย US ได้แม้หลังหมดประจำเดือน จึงไม่ต้องผ่าเพราะเกิน 6 cm อย่างเดียว {{R:2}} เส้น 6 cm ในไฟล์เป็นเกณฑ์สอบของภาค</p>')
+ex('นัด US ช่วง<b>หลังหมดประจำเดือนใหม่ ๆ</b> เพื่อไม่ให้สับสนกับ follicle ใบใหม่ · เตือนเรื่องปวดทันที อาเจียน = บิดหรือแตก ให้มาทันที · อย่าลืมโจทย์มาเตรียมมีบุตร: <b>folic acid 0.4 mg ตรวจ thalassemia ทั้งคู่</b>'))
+box('Endometriotic cyst: วางแผนรักษา','p137',ol('<b>Counseling</b>: อธิบายโรคและทางเลือก รายนี้<b>อยากมีบุตร</b>จึงเลือกผ่าตัดแบบเก็บรังไข่','<b>Conservative surgery</b>: enucleation หรือ <b>cystectomy</b> เปิดหน้าท้องหรือผ่านกล้องก็ได้','<b>เตรียมก่อนผ่า</b>: ซักตรวจเพิ่ม <b>ประเมินฝ่ายชาย</b> · CBC, UA, BUN/Cr, CXR','<b>นัดผ่า</b>: laparoscopic enucleation of right endometriotic cyst + ตรวจท่อนำไข่ + lysis adhesion · NPO หลังเที่ยงคืน เตรียมผิว NSS enema cefazolin 1 g','<b>ส่งชิ้นเนื้อ</b> และดูแลหลังผ่าตัด','<b>แนะนำให้ตั้งครรภ์ใน 6–12 เดือน</b> (ไฟล์ R3/57: ภายใน 6 เดือน) ไม่สำเร็จพิจารณา ART','นัดดูแผลและฟังผลชิ้นเนื้อ')
+df('คีย์ R3/57 พิมพ์ว่า "ดูว่ามี tubal <b>pregnancy</b> หรือไม่" น่าจะหมายถึง tubal <b>patency</b> คือท่อนำไข่ตันไหม · ลายมือเขียน hysterosalpingography ในห้องผ่าตัด ซึ่งระหว่างส่องกล้องใช้ <b>chromopertubation</b> (ฉีดสี) ส่วน HSG ทำแยกก่อนผ่า')
+df('ไฟล์ให้ฮอร์โมนก่อนผ่า · <b>ESHRE 2022 ไม่แนะนำ</b>เพราะผลผ่าตัดไม่ดีขึ้น และทำให้เสียเวลามีบุตร {{R:3}} ถ้าโจทย์ถามตามไฟล์เขียนได้ว่าเป็นทางเลือก')
+ex('ก่อนผ่าควรดู <b>ovarian reserve (AMH, antral follicle count)</b> เพราะการเลาะถุงเอาเนื้อรังไข่ดีออกไปด้วย AMH มักลดลง · เลาะทั้งเปลือกดีกว่าเจาะดูดหรือจี้ เพราะเป็นซ้ำน้อยกว่า · เวลาทอง 6–12 เดือนมาจากโรคยังไม่กลับและพังผืดเพิ่งเลาะ')
+ex('แต่งงานแค่ 3 เดือนยัง<b>ไม่ใช่ infertility</b> (ต้อง 12 เดือน หรือ 6 เดือนเมื่ออายุ ≥ 35) ข้อบ่งชี้ผ่ารายนี้คือ<b>ก้อน 8 cm</b> และต้องการผลชิ้นเนื้อ ไม่ใช่มีบุตรยาก'))
+fin(['<b>Anechoic = functional · ground glass = endometriotic</b>','เขียน<b>ข้าง ขนาด ช่อง เนื้อใน ผนัง + no solid, no papillary</b>','Functional &lt; 6 cm ไม่มีอาการ: reassure + US 3 เดือน','Endometriotic + อยากมีบุตร: <b>laparoscopic cystectomy</b> + ดูท่อ + เลาะพังผืด + ส่งชิ้นเนื้อ','หลังผ่า: ตั้งครรภ์ใน <b>6–12 เดือน</b> แล้ว ART','ตรวจฝ่ายชายก่อนผ่าเสมอ'],'<b>“ดำ = เฝ้า · ฝ้า = ผ่า (เก็บรังไข่)”</b>'),
[F,"ACOG Practice Bulletin 174: Evaluation and Management of Adnexal Masses (2016)","ESHRE Guideline: Endometriosis (2022)"]))
P.append(page("R01-I10","Perineal wound hematoma with shock หลังคลอด (p138–140)",["Puerperium & postpartum hemorrhage","Spot diagnosis","Procedure"],
intro('เป็นข้อที่ไฟล์จดว่า<b>ออก 4 ครั้ง (R2/59, R1/58, R3/56, R1/55)</b>: ให้ภาพแผลฝีเย็บบวมโป่ง บางปีบอก BP ตก หัวใจเร็ว แล้วให้เขียนการจัดการ แกนคำตอบคือ <b>กู้ช็อกไปพร้อมกับเปิดแผลเอาก้อนเลือดออกและห้ามเลือด</b> ผู้ทำไฟล์จดว่าตอบตามโพยเดิมได้ราว 50–60 คะแนน จึงรวมรายการจากทุกฉบับไว้ให้ครบ {{R:1}}')
+box('ภาพและวินิจฉัย','p140',fig('obr01_hematoma','ก้อนเลือดที่แผลฝีเย็บ: บวมตึงเป็นมันสีม่วงแดง ดันปากช่องคลอดให้เบี้ยว')
+'<p><b>บรรยาย</b>: ก้อนนูนตึงสีม่วงแดงข้างปากช่องคลอด ผิวเป็นมัน บอก<b>ข้างและขนาด</b>จากภาพจริง มีเลือดซึมหรือไม่</p><p><b>วินิจฉัย</b>: <b>Perineal (episiotomy) wound hematoma with hypovolemic shock</b></p>'
+tb(['โจทย์ปี','ให้อะไร'],['R2/59','ภาพแผลฝีเย็บบวม เริ่มตั้งแต่ก่อนผ่า มี clot evacuation ห้ามเลือด วาง Penrose drain'],['R1/58','ภาพ + BP ตก tachycardia ให้เขียนการดูแล'],['R3/56, R1/55','คลอดปกติ ตัดฝีเย็บ right mediolateral 3 วันต่อมามีก้อน'])
+ex('แขนงของ <b>pudendal artery</b> ฉีกแล้วเลือดเซาะในเนื้อเยื่อหลวมข้างช่องคลอด ซึ่งจุได้มากโดยแทบไม่มีเลือดออกให้เห็น จึงช็อกทั้งที่<b>มดลูกแข็งดีและเลือดทางช่องคลอดน้อย</b> เบาะแสแรกคือปวดฝีเย็บหรือถ่วงทวารหนักมากผิดปกติ'))
+box('ซักประวัติ','p138',ul('GxPy GA … คลอดเมื่อไร ติดขัดช่วงไหน <b>คลอดยากไหม</b>','ใช้ syntocinon กระตุ้นไหม','ใช้<b>หัตถการช่วยคลอด</b> (vacuum, forceps) ไหม','<b>น้ำหนักทารก</b>','แผลเป็นอย่างไร เย็บง่ายหรือยาก','โรคเลือด <b>ยาละลายลิ่มเลือด</b> แพ้ยา')
+ex('ทุกข้อคือปัจจัยเสี่ยงของเส้นเลือดฉีก ยกเว้นข้อสุดท้ายที่หาเหตุเลือดไม่แข็งตัว · ถ้ามาวันที่ 3 ให้ถาม<b>ไข้และหนอง</b>เพิ่มเพราะก้อนเลือดติดเชื้อได้'))
+box('ตรวจร่างกาย','p138',ol('ระดับความรู้สึกตัว · <b>V/S</b> คงที่ไหม','ซีดไหม · หัวใจ ปอด','หน้าท้อง: <b>มดลูกหดตัวดีไหม</b> ท้องอืด กดเจ็บ (เลือดเซาะขึ้นหลังช่องท้อง)','<b>PV ด้วย speculum</b>: ขนาด ตำแหน่ง รอยฉีกขาดที่ช่องคลอดและปากมดลูก','เติม <b>PR</b> ดูว่าก้อนลามถึงไหนและหูรูดขาดไหม')
+ex('ก้อนเหนือ levator ani มองจากข้างนอกไม่เห็น ผู้ป่วยช็อกแต่ฝีเย็บปกติต้อง PV/PR และทำ US/CT เมื่อ V/S คงที่'))
+box('จัดการขั้น 1: กู้ชีพและเตรียมผ่า','p138–140',ol('<b>Admit · เรียกทีม</b> (สูติ วิสัญญี พยาบาล ธนาคารเลือด) · แจ้งผู้ป่วยและญาติ','<b>Airway, O₂</b> · NPO · เปิดเส้นใหญ่ 2 เส้น <b>RLS loading</b> · foley · บันทึก V/S, I/O','<b>Hct stat</b> · CBC, BUN/Cr, electrolyte, <b>PT, PTT, INR</b>','<b>จอง PRC 2 unit และเตรียมไปห้องผ่าตัดอีก 2 unit</b> ให้เมื่อมีข้อบ่งชี้ หรือให้เลยถ้าช็อก','<b>Set OR emergency under GA</b> · ขอความยินยอม')
+ex('Hct ที่เจาะทันที<b>ยังไม่ลด</b>เพราะเลือดออกทั้งเม็ดเลือดและน้ำเท่ากัน จึงตัดสินให้เลือดจาก V/S ไม่ใช่จาก Hct ค่าแรก')
+gl('RTCOG OB 63-020 (2563 · มีฉบับใหม่ OB 68-041)','<p>PPH = เสียเลือด ≥ 1,000 mL หรือมีอาการ hypovolemia ใน 24 ชม. · <b>tranexamic acid 1 g IV ใน 10 นาที ภายใน 3 ชม.หลังคลอด</b> ซ้ำได้ที่ 30 นาที · เสียมากให้ PRC : FFP : platelet = 1:1:1 {{R:2}} รายที่มาวันที่ 3 อยู่นอกช่วงเวลานี้</p>'))
+box('จัดการขั้น 2: ผ่าตัด','p139–140',ol('<b>Stitch off</b>: ตัดไหมเปิดแผล','<b>Evacuation of hematoma</b> เอาลิ่มเลือดออกหมด ล้างแผล','หาจุด active bleeding → <b>ผูกหรือเย็บซ่อมเส้นเลือด</b> · หาไม่เจอให้เย็บปิดช่องว่างเป็นชั้นและ <b>packing</b>','วาง <b>Penrose drain</b>','เย็บแผล · ไม่แน่ใจเรื่องติดเชื้อเปิดไว้ก่อนแล้ว<b>เย็บปิดเมื่อแผลดี</b>','<b>Foley ค้างไว้</b> · cold pack')
+ex('ต้องเปิดเอาก้อนออกเพราะแรงดันทำให้ผิวหนังขาดเลือดตาย และเส้นเลือดที่ฉีกหดเข้าไปในเนื้อ · Foley จำเป็นเพราะก้อนและ pack กดท่อปัสสาวะ · เลือดไม่หยุดหลังเย็บและ pack ให้นึกถึง <b>uterine/pudendal artery embolization</b>')
+df('ตัวพิมพ์ p139 ไม่แน่ใจเรื่อง drain · คีย์ R2/59 และลายมือ p140 ระบุ <b>Penrose drain</b> ให้เขียน · ก้อน<b>เล็ก ไม่โต V/S ปกติ</b>ใช้ประคบเย็น แก้ปวด และเฝ้าได้ ไม่ต้องผ่าทุกราย'))
+box('หลังผ่าตัด','p139–140',ul('<b>IV antibiotic</b> · ยาแก้ปวด · <b>ยาระบาย</b>','บันทึก V/S, I/O · ดูเลือดทางช่องคลอด · <b>serial Hct</b>','ดูขนาดก้อนซ้ำและบันทึกจำนวน pack ที่ต้องเอาออก','นัดดูแผล')
+ex('ยาระบายกันเบ่งถ่ายแล้วแผลแยก · คำสั่งที่มักลืมคือ <b>จำนวนผ้าก๊อซใน vagina และเวลาเอาออก</b> (ทั่วไป 12–24 ชม.)'))
+fin(['วินิจฉัย: <b>perineal wound hematoma with shock</b>','กู้ชีพ: ทีม O₂ NPO <b>RLS Foley Hct coag PRC</b>','ผ่า: <b>stitch off → evacuate clot → stop bleeding → pack/drain → Foley</b>','หลังผ่า: ATB · แก้ปวด · <b>ยาระบาย</b> · serial Hct','ช็อกแต่มดลูกแข็งและเลือดออกน้อย = หา hematoma','PV + PR ทุกราย'],'<b>“กู้–เปิด–ควัก–หยุด–อัด–ใส่ท่อ”</b>'),
[F,"RTCOG Clinical Practice Guideline OB 63-020: Postpartum hemorrhage (พ.ศ. 2563 · มีฉบับใหม่ OB 68-041)"]))
P.append(page("R01-I11","CA cervix: biopsy → clinical staging → investigation + เลือดออกจนช็อก (p141–142)",["Cervical neoplasia & screening","Spot diagnosis"],
intro('<b>ออกซ้ำ 5 ครั้ง (R1/59, R2/58, R1/57, R1/56, R2/55)</b> ด้วยโจทย์แทบเหมือนเดิม: หญิง 40 ปี บุตร 3 คน เลือดออกทางช่องคลอด 2 เดือน เห็นก้อน cauliflower ที่ปากมดลูก ตรวจทวารหนักพบ <b>parametrium หนาสองข้าง ข้างขวาชิด pelvic side wall</b> ถามสามข้อที่ตอบได้ตายตัว {{R:1}}')
+box('คำตอบ 3 ข้อ','p142',fig('obr01_ca_cervix','ก้อน cauliflower ผิวขรุขระ เปื่อยยุ่ย และเลือดออกที่ปากมดลูก')
+tb(['ถาม','ตอบ'],
['ขั้นต่อไปที่สำคัญ<b>อย่างเดียว</b>เพื่อวินิจฉัย','<b>Punch biopsy</b>'],
['ผลเป็น malignancy จงให้ clinical diagnosis','<b>Cervical carcinoma stage IIIB at least</b>'],
['Investigation เพิ่มเติม (R1/59 ให้ <b>70 คะแนน</b>)','CBC, UA, BUN/Cr, <b>electrolyte</b>, LFT · CXR · IVP · cystoscopy · proctoscopy'])
+ex('เห็นก้อนชัดแล้ว<b>ห้ามตอบ Pap smear</b> เพราะเป็นการคัดกรอง ผิวก้อนเน่าและเลือดทำให้ผลลบลวงได้ · ตัดชิ้นเนื้อที่<b>ขอบก้อน</b> ไม่ใช่กลางก้อนที่ตายแล้ว เตรียม Monsel และผ้าก๊อซห้ามเลือด')
+ex('ทำไม IIIB: ก้อนลาม<b>ถึงผนังเชิงกราน</b>ไม่มีช่องว่างให้สอดนิ้ว · ใส่ "at least" เพราะยังไม่รู้ผล LN กระเพาะปัสสาวะ ลำไส้ และที่ไกล · parametrium หนาแต่ยังไม่ถึงผนัง = IIB · การประเมินนี้ได้จาก <b>rectovaginal exam</b> ไม่ใช่ speculum')
+gl('FIGO 2018','<p>ใช้ <b>ภาพถ่ายและพยาธิวิทยาร่วมจัดระยะได้</b> นิยมใช้ MRI ดู parametrium, CT หรือ PET/CT ดูต่อมน้ำเหลืองและแพร่กระจาย · cystoscopy/proctoscopy ทำเมื่อสงสัยลาม {{R:2}}</p>')
+df('IVP และ barium enema ในไฟล์เป็นชุดตรวจเก่า ปัจจุบันใช้ <b>CT หรือ MRI ดู hydronephrosis</b> แทน · ตอบสอบให้เขียนชุดในไฟล์ครบแล้วเติม CT/MRI'))
+box('ระยะและการรักษา','p141',tb(['ระยะ','ลายมือในไฟล์ (FIGO เดิม)','FIGO 2018','รักษา'],
['<b>IA1</b>','ลึก ≤ 3 mm กว้าง ≤ 7','ลึก ≤ 3 mm ไม่ดูความกว้าง','LEEP, cone, simple hysterectomy'],
['<b>IA2</b>','ลึก 3–5 mm กว้าง ≤ 7','ลึก &gt; 3–5 mm','radical hysterectomy + bilateral pelvic LN'],
['<b>IB</b>','IB1 ≤ 4 · IB2 &gt; 4 cm','<b>IB1 ≤ 2 · IB2 &gt; 2–4 · IB3 &gt; 4 cm</b>','IB1–2: RH + LN หรือ RT · IB3: CCRT'],
['<b>IIA</b>','ช่องคลอดส่วนบน 2/3 ไม่ถึง parametrium','แบ่ง A1/A2 ที่ 4 cm','ไฟล์: RT · A1 ผ่าตัดได้'],
['<b>IIB</b>','parametrium','เหมือนเดิม','<b>RT</b> → ปัจจุบัน CCRT'],
['<b>IIIA</b>','ช่องคลอดส่วนล่าง 1/3','เหมือนเดิม','CCRT'],
['<b>IIIB</b>','<b>ผนังเชิงกราน hydronephrosis ไตไม่ทำงาน</b>','เหมือนเดิม','CCRT'],
['<b>IIIC</b>','–','<b>LN บวก</b>: C1 pelvic · C2 para-aortic','CCRT (ขยายลำแสง)'],
['<b>IVA / IVB</b>','กระเพาะปัสสาวะ ลำไส้ตรง / แพร่ไกล','เหมือนเดิม','CCRT / ยาทั้งระบบ'])
+df('ลายมือใช้ <b>FIGO 2009</b> ข้อสอบปีใหม่ต้องใช้ 2018 จุดที่เปลี่ยนคำตอบคือ<b>ก้อน 2–4 cm เป็น IB2 ไม่ใช่ IB1</b> และมีระยะ IIIC · ก้อน 2 cm พอดี ประกาศฉบับแรกนับ IB2 ฉบับแก้ไขนับ IB1 · ดูตารางสรุปใน R02-9 {{R:2}}')
+ex('เส้นแบ่งที่สำคัญสุดคือ <b>IIB</b>: ตั้งแต่ parametrium ขึ้นไปผ่าแล้วขอบไม่หมด จึงให้ <b>concurrent chemoradiation</b> (cisplatin รายสัปดาห์ + ฉายแสง + ใส่แร่) · creatinine ต้องรู้ก่อนเพราะ hydronephrosis ทำให้ไตวายและให้ cisplatin ไม่ได้'))
+box('มาด้วยเลือดออกมาก','p141','<p>ไฟล์จดว่าเป็นข้อในโพยเก่าและยังไม่แน่ใจว่าเคยออกจริง รายการที่ให้ไว้จัดลำดับใหม่ได้ดังนี้</p>'
+tb(['กลุ่ม','คำสั่ง'],
['<b>กู้ชีพ</b>','IV loading แล้ว 120 mL/ชม. · NPO เว้นยา · <b>PRC 4 unit</b> · Hct stat แล้วซ้ำทุก 4 ชม.'],
['<b>หยุดเลือด</b>','<b>Vaginal packing</b> และเฝ้าเลือดออก · bed rest'],
['เฝ้า','V/S ทุก 30 นาทีจนคงที่ <b>แจ้งเมื่อ BP &lt; 90/60</b> · foley <b>ปัสสาวะ &gt; 30 mL/ชม.</b>'],
['Lab','CBC, UA, electrolyte, BS, BUN/Cr, LFT, PT/PTT/INR · anti-HIV, VDRL, HBsAg · CXR, EKG'],
['ยา','D2 1×3 หลังอาหาร · D5 ก่อนนอน · FBC 1×2 · paracetamol 2 เม็ดเมื่อปวด ทุก 4–6 ชม. (D2/D5 น่าจะหมายถึง diazepam 2 และ 5 mg · FBC คือยาบำรุงเลือดที่มีธาตุเหล็ก)'],
['<b>จัดระยะเมื่อคงที่</b>','PV under GA · punch biopsy · cystoscopy, proctosigmoidoscopy · IVP, barium enema · LN biopsy · ปรึกษา tumor clinic'])
+df('ไฟล์ให้นอน Fowler position · ผู้ป่วย<b>ช็อกควรนอนราบ</b>ก่อน คงที่แล้วจึงยกหัวเตียง · Pap smear, colposcopy และ Schiller test ไม่จำเป็นเมื่อเห็นก้อนแล้ว')
+ex('ห้าม<b>ขูดหรือตัดมดลูกฉุกเฉิน</b>เพื่อหยุดเลือด เพราะเนื้อมะเร็งเปื่อยเย็บไม่อยู่ · pack แล้วไม่หยุดไปต่อที่ <b>ฉายแสงห้ามเลือด</b>หรือ embolization ของ internal iliac/uterine artery · ใส่ Foley คู่กับ packing เสมอและจดเวลาเอา pack ออก ภายใน 24 ชม.'))
+box('ติดตามหลังรักษา','p142',tb(['ช่วง','นัด'],['0–2 ปี','<b>ทุก 3 เดือน</b>'],['2–5 ปี','<b>ทุก 6 เดือน</b>'],['5–10 ปี','<b>ปีละครั้ง</b>'])+'<p>ทุกครั้ง: ซักประวัติ ตรวจร่างกาย PV และ Pap smear</p>'
+ex('ถี่ใน 2 ปีแรกเพราะส่วนใหญ่กลับเป็นซ้ำช่วงนี้ · อาการที่ต้องถาม: เลือดหรือน้ำออก <b>ปวดร้าวลงขา ขาบวมข้างเดียว</b> ปัสสาวะน้อย ซึ่งรวมกันบอกว่าโรคกลับที่ผนังเชิงกราน · cytology หลังฉายแสงแปลยาก จึงเน้นอาการและการตรวจภายใน'))
+fin(['เห็นก้อน = <b>punch biopsy</b> ไม่ใช่ Pap','Parametrium ถึง pelvic side wall = <b>stage IIIB at least</b>','Investigation: CBC UA BUN/Cr <b>electrolyte</b> LFT CXR IVP cystoscopy proctoscopy + CT/MRI','<b>IIB ขึ้นไป = CCRT</b>','เลือดออกมาก: ให้น้ำ เลือด <b>vaginal packing + Foley</b> → ฉายแสงห้ามเลือด','ติดตาม 3–6–12 เดือน ที่ 2–5–10 ปี'],'ระยะ: <b>II = เลยปากมดลูก · III = ถึงผนัง/ล่าง/ไต/LN · IV = อวัยวะข้าง/ไกล</b>'),
[F,"FIGO 2018 Staging of Cervical Cancer: Revised FIGO staging for carcinoma of the cervix uteri (Int J Gynaecol Obstet 2019)"]))
save('/home/claude/ac-mdcu/parts/io_obgyn/r01/I.json',P)
