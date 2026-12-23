from _save import save,mkap
K=lambda n:'MDCU67|RoA|'+n
P={}
P[K('16')]=dict(
interp='เด็กแข็งแรงดี ฟังได้ <b>pansystolic murmur ที่ mid left parasternal border</b> โดย CXR และ ECG ปกติ = รูรั่วขนาดเล็กที่ผนังห้องล่าง — ถามการวินิจฉัยจากชนิดและตำแหน่งของเสียง',
why='เสียงที่ดังตลอด systole เกิดเมื่อสองห้องมี<b>ความดันต่างกันตั้งแต่ S1 จนถึง S2</b> LV มีความดันสูงกว่า RV ตลอดช่วงนี้ เลือดจึงพุ่งผ่าน VSD ได้เสียง pansystolic ดังสุดที่ <b>left sternal border ช่วงกลางถึงล่าง</b> ถ้ารูเล็ก เลือดลัดไปปอดน้อย หัวใจไม่ต้องทำงานเพิ่ม เด็กจึงโตดี <b>CXR และ ECG ปกติ</b> แม้เสียงดังชัด ส่วน PS, AS และ ASD ให้เสียงแบบ ejection ซึ่งเริ่มหลัง S1 และดังสุดกลาง systole ยืนยันตำแหน่งและขนาดรูด้วย echo แล้วนัดติดตามว่ารูเล็กลงหรือไม่ · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์ <b>D. VSD</b>',
wrong=dict(
A='PS ให้ <b>systolic ejection murmur ที่ LUSB</b> อาจมี click และ S2 แยกกว้าง ไม่ใช่เสียงเต็ม systole — จะถูกถ้าเป็นเด็ก 5 ปี มี ejection click ที่ LUSB <b>เบาลงตอนหายใจเข้า</b> เสียงร้าวไปหลัง',
B='AS ให้ <b>ejection murmur ที่ RUSB ร้าวไปคอ</b> และอาจคลำได้ thrill ที่ suprasternal notch — จะถูกถ้าเป็นเด็กชาย 10 ปี เจ็บอกเวลาวิ่ง มี click ที่ apex และเสียง<b>ร้าวไป carotid</b>',
C='ASD ให้ ejection murmur เบา ๆ ที่ LUSB จากเลือดผ่านลิ้น pulmonary มาก และ <b>S2 แยกกว้างคงที่</b> — จะถูกถ้าเป็นเด็ก 6 ปีสบายดี SEM ที่ LUSB ร่วมกับ <b>fixed split S2 และ rsR\' ใน V1</b>',
E='PDA ให้ <b>continuous murmur</b> ที่ LUSB หรือใต้ไหปลาร้าซ้าย เพราะ aorta ดันสูงกว่า PA ทั้ง systole และ diastole — จะถูกถ้าเป็นเด็ก 2 ปี เสียงต่อเนื่องใต้ไหปลาร้าซ้าย <b>ชีพจรแรง pulse pressure กว้าง</b>'),
trap='เห็น CXR กับ ECG ปกติแล้วคิดว่าไม่น่ามีโรคหัวใจ หรือคิดว่าเสียงดังแปลว่ารูใหญ่ — ให้ดู<b>ชนิดของเสียงก่อน</b>: pansystolic คือ VSD, MR หรือ TR และ<b>รูเล็กมักดังกว่ารูใหญ่</b>',
summary=[
'Pansystolic murmur มี 3 โรคหลัก: <b>VSD ที่ LSB ช่วงกลางถึงล่าง · MR ที่ apex ร้าวไปรักแร้ · TR ที่ LLSB ดังขึ้นตอนหายใจเข้า</b>',
'VSD เล็ก: <b>เสียงดัง S2 ปกติ โตดี CXR และ ECG ปกติ</b> ไม่มี diastolic rumble และไม่ต้องใช้ยาหัวใจวาย',
'VSD ใหญ่: หอบ ดูดนมนาน น้ำหนักไม่ขึ้นหลัง <b>4–8 สัปดาห์</b> มี rumble ที่ apex หัวใจโต และเส้นเลือดปอดเพิ่ม',
'การปิดเอง: รูเล็กโดยเฉพาะ <b>muscular VSD</b> ปิดเองได้มากในช่วง 2 ปีแรก ส่วน inlet และ outlet VSD มักไม่ปิด',
'<b>Outlet (subpulmonic) VSD</b> พบมากในคนเอเชีย ลิ้น aortic ยื่นลงมาในรูจนเกิด AR ได้ จึงต้องติดตาม echo',
'VSD ที่ยังไม่ปิดและไม่เขียว <b>ไม่ต้องให้ยาป้องกัน IE</b> ก่อนทำฟัน (AHA 2021) แต่ต้องดูแลฟันและเหงือกให้ดี',
'Innocent murmur ต่างไป: <b>สั้น นุ่ม ไม่เกิน 2/6 เปลี่ยนตามท่า</b> และ S2 ปกติ จึงไม่ดังเต็ม systole แบบข้อนี้'],
opinion='เห็นด้วยกับคีย์ D <b>ความมั่นใจสูง</b> — ในช้อยทั้งห้ามี VSD โรคเดียวที่ให้เสียง pansystolic และผลตรวจปกติเข้ากับรูเล็ก เว็บเพียงแปลโจทย์เป็นอังกฤษ ไม่ได้เติมข้อมูล',
mnemonic='<b>"Pan = VSD · Ejection + fixed split = ASD · Continuous = PDA"</b>',
guide="Park's Pediatric Cardiology for Practitioners 7th ed. (Ventricular septal defect); Nelson Textbook of Pediatrics 22nd ed.; AHA IE Prevention Statement (2021)",
variants=[
'ทารก 2 เดือน pansystolic murmur ที่ LLSB หอบ ตับโต น้ำหนักไม่ขึ้น → <b>VSD ใหญ่ ให้ furosemide และเพิ่มพลังงาน</b>',
'เด็กมี VSD เล็ก ไม่มีอาการ จะถอนฟัน ถามเรื่อง antibiotic ป้องกัน IE → <b>ไม่ต้องให้ ดูแลสุขภาพช่องปากต่อ</b>',
'เด็ก 8 ปีมี outlet VSD ต่อมาได้ยิน early diastolic murmur ที่ LSB → <b>aortic valve prolapse และ AR</b>',
'เด็ก 9 ปี ไข้ ปวดข้อย้ายที่ มี pansystolic murmur ที่ apex ร้าวไปรักแร้ → <b>MR จาก acute rheumatic fever</b>'])
P[K('17')]=dict(
interp='เด็กมี <b>systolic ejection murmur ที่ LUSB ร่วมกับ S2 แยกกว้างคงที่</b> CXR และ ECG เกือบปกติ = เลือดผ่านลิ้น pulmonary มากจาก shunt ที่ห้องบน — ถามว่าเป็นโรคใด',
why='ตำแหน่ง LUSB มีโรคที่ต้องแยกสองโรคคือ PS กับ ASD ตัวตัดสินคือ <b>S2</b> ใน ASD เลือดจาก LA ไหลเข้า RA ทำให้ RV รับเลือดมากและบีบเสร็จช้า P2 จึงมาช้าทุกจังหวะ และปริมาณเลือดเข้า RV แทบไม่ต่างกันระหว่างหายใจเข้ากับออก จึงได้ <b>wide fixed split</b> เสียง murmur มาจากเลือดมากผ่านลิ้นปกติ <b>ไม่ได้มาจากรูรั่ว</b> shunt ที่ยังไม่มากทำให้ CXR และ ECG เกือบปกติได้ ส่วน mild PS แยก S2 แต่ยังขยับตามการหายใจ · ตรงคีย์ในไฟล์ทั้งสองชุดตอบ C แม้โจทย์เดิมมีแค่ <b>"SEM grade III/VI LUBSB"</b>',
wrong=dict(
A='PS เสียงอยู่ที่ LUSB เหมือนกัน แต่ S2 ที่แยกกว้างยัง<b>ขยับตามการหายใจ</b> และมักมี click — จะถูกถ้าเป็นเด็ก 7 ปี SEM ที่ LUSB มี <b>ejection click P2 เบา</b> และ CXR เห็น main PA โป่ง',
B='AS ดังสุดที่ <b>RUSB ร้าวไปคอ</b> รายที่รุนแรง A2 ช้าจน S2 แคบหรือแยกกลับทาง — จะถูกถ้าเป็นเด็กชาย 12 ปี <b>หน้ามืดขณะเล่นกีฬา</b> มี thrill ที่ suprasternal notch',
D='VSD ให้ <b>pansystolic murmur ที่ LSB ช่วงกลางถึงล่าง</b> และรูเล็กมี S2 ปกติ — จะถูกถ้าเป็นเด็ก 3 ปีโตดี เสียงดังเต็ม systole ที่ LLSB <b>คลำได้ thrill</b> และ S2 ขยับปกติ',
E='PDA ให้ <b>เสียงต่อเนื่องคร่อม S2</b> ใต้ไหปลาร้าซ้าย ไม่ทำให้ S2 แยกคงที่ — จะถูกถ้าเป็นเด็ก 18 เดือน คลอดก่อนกำหนด มี <b>machinery murmur และ bounding pulse</b>'),
trap='เห็น SEM ที่ LUSB แล้วตอบ PS ทันที — ให้ฟัง S2 ต่อเสมอ: <b>แยกคงที่ = ASD · แยกแต่ขยับ + click = PS</b> และอย่าคาดว่า ASD ต้องมีหัวใจโต เพราะ shunt น้อยอาจตรวจปกติเกือบทั้งหมด',
summary=[
'SEM ที่ LUSB แยก 3 อย่าง: <b>fixed split = ASD · click + S2 ขยับ = PS · S2 ปกติ เสียง ≤2/6 = pulmonary flow murmur</b>',
'ASD ที่ shunt มากเพิ่ม <b>mid-diastolic rumble ที่ LLSB</b> จากเลือดผ่าน tricuspid มาก และคลำได้ RV heave',
'ECG ของ secundum ASD: <b>แกนขวา + rsR\' ใน V1</b> ส่วน primum ASD แกนซ้าย เพราะเป็นส่วนหนึ่งของ AV septal defect',
'CXR เมื่อ shunt มาก: <b>RA และ RV โต main PA เด่น เส้นเลือดปอดเพิ่ม</b> แต่รายที่ shunt น้อยดูปกติได้',
'รู secundum <b>&lt;5 mm มักปิดเอง &gt;8 mm มักไม่ปิด</b> จึงติดตาม echo ก่อนตัดสินใจในรายที่ยังไม่มีอาการ',
'ปิดรูเมื่อ <b>RV โตหรือ Qp:Qs ≥1.5</b> มักทำช่วงอายุ 3–5 ปี ใช้ device ได้ใน secundum ชนิดอื่นใช้ผ่าตัด',
'ถ้าไม่รักษาจนโต: เสี่ยง <b>atrial arrhythmia หัวใจขวาวาย paradoxical embolism</b> และความดันปอดสูงในบางราย'],
opinion='เห็นด้วยกับคีย์ C ตามโจทย์ที่เว็บเขียน <b>ความมั่นใจสูง</b> — ต้นฉบับไม่บอก S2 จึงแยก mild PS ไม่ได้ เว็บเติม <b>wide fixed split</b> และปรับเป็น near normal ให้เหลือคำตอบเดียว คีย์จดที่ช้อย A ว่า "prominent PA, RVH"',
mnemonic='<b>"LUSB: S2 นิ่ง = ASD · S2 ขยับ + click = PS"</b>',
guide="Park's Pediatric Cardiology for Practitioners 7th ed. (Atrial septal defect); Nelson Textbook of Pediatrics 22nd ed. (Atrial septal defect)",
variants=[
'เด็ก 4 ปี ASD secundum 12 mm RV โต Qp:Qs 2:1 ไม่มีอาการ → <b>วางแผนปิดรู มักใช้ device ทางสายสวน</b>',
'ทารก Down syndrome มี fixed split S2 และ ECG แกนซ้าย → <b>primum ASD หรือ AV septal defect</b>',
'เด็ก 6 ปี SEM 2/6 ที่ LUSB นุ่ม S2 ขยับปกติ ไม่มี click → <b>pulmonary flow murmur ให้ความมั่นใจ</b>',
'ทารก 1 เดือน SEM เบาที่ LUSB ได้ยินที่รักแร้และหลังสองข้าง → <b>peripheral pulmonary stenosis มักหายใน 6 เดือน</b>'])
P[K('18')]=dict(
interp='ทารกอายุ 2 วันเป็น <b>pulmonary atresia with VSD และเขียวมากขึ้น</b> = เลือดไปปอดกำลังลดลงเพราะ ductus เริ่มปิด — ถามการประคับประคองขั้นแรกก่อนผ่าตัด',
why='Pulmonary atresia ไม่มีทางออกจาก RV ไป PA เลย เลือดดำจึงข้าม VSD ออก aorta และไปปอดได้ทาง <b>ductus arteriosus หรือ MAPCAs</b> เท่านั้น อายุ 2 วันเป็นช่วงที่ ductus กำลังปิด เด็กจึงเขียวขึ้นเรื่อย ๆ <b>PGE1 หยดทางหลอดเลือดดำ 0.05–0.1 mcg/kg/นาที</b> เปิด ductus ให้เลือดไปปอดอีกครั้ง แล้วลดเหลือราว 0.01–0.05 เมื่อดีขึ้น ใช้ซื้อเวลาจนทำ systemic-to-pulmonary shunt หรือใส่ stent ที่ ductus · ตรงคีย์ในไฟล์ชุดที่ 1 ซึ่งวง B ส่วนอีกชุดไม่ได้ตอบ มีจดว่า <b>"ต้องดูว่าเด็กอายุเท่าไหร่, DA ปิดหรือยัง"</b>',
wrong=dict(
A='Knee-chest เพิ่ม SVR ให้เลือดผ่าน <b>RVOT ที่ตีบแต่ยังเปิด</b> ใน TOF มากขึ้น แต่ข้อนี้ RVOT ตันสนิท — จะถูกถ้าเป็นทารก 5 เดือนเป็น TOF <b>ร้องแล้วเขียวจัด หายใจลึกเร็ว</b> murmur เบาลง (hypoxic spell)',
C='ใส่ท่ออย่างเดียวเพิ่มออกซิเจนในถุงลม แต่<b>เลือดยังไปปอดไม่ได้</b> จึงไม่หายเขียว — จะถูกถ้าเป็นทารกโรคเดียวกันที่ <b>ได้ PGE1 และ SpO2 85% แล้ว</b> แต่หยุดหายใจซ้ำ ๆ จากผลข้างเคียงของยา',
D='Propranolol ลดการบีบเกร็งของ infundibulum ใช้<b>ป้องกัน hypoxic spell</b> ไม่ได้เปิด ductus — จะถูกถ้าเป็นทารก 3 เดือนเป็น TOF เคยมี spell <b>ขณะนี้อาการคงที่ รอผ่าตัด</b>',
E='Digoxin เพิ่มแรงบีบและชะลอ AV node ไม่เพิ่มเลือดไปปอด — จะถูกถ้าเป็นทารก HLHS <b>หลังผ่าตัด Norwood อาการคงที่ รอผ่าตัดขั้นที่สอง</b> ซึ่งหลายศูนย์ให้ยานี้เพื่อลดการเสียชีวิตระหว่างรอ'),
trap='จำว่า VSD กับทางออกขวาตีบแล้วเขียวต้องทำ <b>knee-chest</b> แบบ TOF — ใช้ได้เมื่อ RVOT ยังมีช่องเปิด ถ้าเป็น <b>atresia ในทารกแรกเกิด</b> ให้คิดถึง ductus ก่อน และเริ่ม PGE1 ทันที',
summary=[
'ทารกเขียวใน 2 สัปดาห์แรกที่สงสัย ductal-dependent: <b>เริ่ม PGE1 ทันที ไม่ต้องรอ echo ยืนยัน</b> แล้วส่งศูนย์หัวใจ',
'PGE1: <b>เริ่ม 0.05–0.1 แล้วลดเหลือ 0.01–0.05 mcg/kg/นาที</b> หยุดกะทันหันไม่ได้เพราะค่าครึ่งชีวิตสั้นมาก',
'ผลข้างเคียง PGE1: <b>apnea ไข้ ความดันต่ำ ผิวแดง</b> ต้องมี monitor อุปกรณ์ช่วยหายใจ และเส้นเลือดสำรอง',
'Pulmonary atresia with VSD: S2 เสียงเดียว อาจได้ยิน <b>continuous murmur จาก MAPCAs หรือ PDA</b> ที่หลังหรือใต้ไหปลาร้า',
'CXR: <b>boot-shaped heart เส้นเลือดปอดน้อย</b> และ aortic arch ขวาพบได้ราวหนึ่งในสี่ จัดเป็นปลายสุดของกลุ่ม TOF',
'ตรวจ <b>22q11.2 deletion และ calcium</b> ทุกราย เพราะพบร่วมบ่อย และใช้เลือดฉายรังสีจนกว่าจะตัดโรคนี้ได้',
'ขั้นต่อไป: <b>BT shunt หรือ ductal stent → ผ่าตัดปิด VSD กับต่อ RV–PA</b> โดยวางแผนตามขนาด PA และ MAPCAs'],
opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> ตามโจทย์ที่เว็บเติมอายุ 2 วัน — คีย์ชุดที่ 1 วง B อีกชุดไม่ตอบเพราะต้นฉบับไม่บอกอายุ ถ้าเป็นเด็กโตที่ ductus ปิดถาวรแล้ว PGE1 จะไม่ช่วย ช้อย D, E เว็บเติม',
mnemonic='<b>"ตัน (atresia) → เปิด duct ด้วย PGE1 · ตีบแล้ว spell (TOF) → knee-chest"</b>',
guide="Park's Pediatric Cardiology for Practitioners 7th ed. (Cyanotic CHD); Nelson Textbook of Pediatrics 22nd ed. (Pulmonary atresia with VSD); AHA/AAP PALS 2025",
variants=[
'ทารก 3 วันได้ PGE1 0.1 mcg/kg/นาที เขียวลดลงแล้วแต่เริ่มมี apnea → <b>ช่วยหายใจและลดขนาดยา ไม่หยุดยา</b>',
'ทารก 10 วันซีด ช็อก คลำชีพจรขาไม่ได้ ความดันแขนสูงกว่าขา → <b>PGE1 สำหรับ critical coarctation</b>',
'เด็ก 8 เดือน TOF เขียวจัด ทำ knee-chest และให้ O2 แล้วยังไม่ดี → <b>morphine, IV fluid แล้ว beta-blocker</b>',
'ทารก pulmonary atresia with VSD มีชักและ calcium ต่ำ → <b>22q11.2 deletion (DiGeorge)</b> ตรวจ T cell ด้วย'])
P[K('28')]=dict(
interp='เด็กหญิง 3 ปีมี <b>moon face และ striae สีม่วง</b> = Cushing syndrome ซึ่งในวัยนี้ต้องคิดถึง <b>adrenocortical tumor</b> — ถามสิ่งตรวจพบอื่นที่ไปด้วยกัน',
why='Cortisol เกินทำให้ไขมันย้ายไปหน้าและลำตัว และสลาย collagen จนผิวบางเห็นเป็น <b>striae สีม่วง</b> เด็กอายุต่ำกว่า 7 ปีที่ไม่ได้กิน steroid มักมีต้นเหตุที่ต่อมหมวกไต โดยเฉพาะ <b>adrenocortical tumor</b> ซึ่งหลั่ง androgen เช่น DHEA-S ออกมาพร้อมกัน จึงเกิด <b>hirsutism</b> สิว ขนหัวหน่าวก่อนวัย และ clitoris โต ขนอ่อนที่หน้าและหลังยังเพิ่มได้จาก cortisol เองด้วย ส่วนความสูง<b>ชะลอ</b> เพราะ GH, IGF-1 และการสร้างกระดูกถูกกด ควรวัดความดันทุกราย · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์คำตอบ <b>"hirsutism"</b>',
wrong=dict(
B='Cortisol เกินทำให้<b>โตช้า ตัวเตี้ยลงเทียบเพื่อน</b> จึงตรงข้ามกับช้อยนี้ — จะถูกถ้าเป็นเด็กหญิง 8 ปี <b>เลนส์ตาเคลื่อน นิ้วยาว อกบุ๋ม</b> พ่อเสียชีวิตจาก aortic dissection (Marfan syndrome)',
C='ตาโปนเด่นชัดเป็นลักษณะของ <b>Graves disease</b> ใน Cushing พบได้บ้างแต่ไม่ใช่ลักษณะที่ใช้วินิจฉัย — จะถูกถ้าเป็นเด็กหญิง 12 ปี <b>น้ำหนักลด ใจสั่น มือสั่น</b> TSH ต่ำมาก',
D='คอพอกเกิดจาก TSH กระตุ้น แอนติบอดี หรือขาดไอโอดีน ไม่เกี่ยวกับ cortisol — จะถูกถ้าเป็นเด็กหญิง 11 ปี <b>โตช้า ท้องผูก ขี้หนาว</b> anti-TPO บวก (Hashimoto thyroiditis)',
E='Webbed neck มาจากน้ำเหลืองคั่งในครรภ์ เป็นลักษณะของ <b>Turner syndrome</b> — จะถูกถ้าเป็นเด็กหญิง 3 ปีตัวเตี้ย <b>อกกว้าง ข้อศอก valgus</b> แรกเกิดหลังมือหลังเท้าบวม'),
trap='เห็นหน้ากลมแล้วคิดว่า<b>อ้วนธรรมดา</b> ซึ่งเด็กมักสูงกว่าเพื่อน — คู่ที่ชี้ Cushing คือ<b>น้ำหนักขึ้นแต่ความสูงชะลอ</b> และเมื่อมีขนดกหรือ virilization ร่วมในเด็กเล็กให้รีบหาก้อนที่ต่อมหมวกไต',
summary=[
'Cushing ในเด็ก: <b>น้ำหนักขึ้น + ความสูงชะลอ</b> ไวที่สุด ร่วมกับหน้ากลม striae ม่วง ความดันสูง และช้ำง่าย',
'สาเหตุตามอายุ: <b>&lt;7 ปี adrenal tumor · &gt;7 ปี pituitary adenoma</b> แต่โดยรวมพบบ่อยสุดคือได้ steroid จากภายนอก',
'ถามเรื่องยาทุกครั้ง: <b>steroid กิน พ่น ทา ยาลูกกลอน</b> ถ้าได้จากภายนอกมักไม่มี virilization เพราะ androgen ถูกกด',
'คัดกรอง: <b>24-h urine free cortisol, late-night salivary cortisol, 1-mg DST</b> ผิดปกติอย่างน้อย 2 อย่าง',
'แยกตำแหน่งด้วย ACTH: <b>ต่ำ → CT/MRI adrenal · ปกติหรือสูง → MRI pituitary</b> พร้อมตรวจ DHEA-S, testosterone',
'Adrenocortical carcinoma ในเด็กเล็ก: ตรวจ <b>TP53 (Li–Fraumeni)</b> และดูลักษณะ Beckwith–Wiedemann ร่วมด้วย',
'รักษา: <b>ผ่าตัดเอาก้อนออกทั้งก้อน</b> และให้ hydrocortisone ช่วงผ่าตัดจน HPA axis ฟื้น เพื่อกัน adrenal crisis'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — hirsutism เข้ากับ Cushing จากเนื้องอกต่อมหมวกไตในวัยนี้ สอดคล้องกับ MDCU73 RoB ที่ตอบขนหัวหน่าวก่อนวัย ต้นฉบับไม่มีช้อย เว็บแต่งช้อย B–E จากโรคต่อมไร้ท่ออื่น',
mnemonic='<b>"Cushing เด็กเล็ก = กลม เตี้ย ขนดก → หาก้อน adrenal"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Cushing syndrome; Adrenocortical tumors); Endocrine Society Guideline: Diagnosis of Cushing Syndrome (2008)',
variants=[
'เด็ก 2 ปีหน้ากลมหลังทา clobetasol ที่ผื่นผ้าอ้อมหลายเดือน cortisol ต่ำ → <b>exogenous Cushing ลดยาช้า ๆ</b>',
'เด็กชาย 12 ปีน้ำหนักขึ้น ความสูงหยุด ACTH สูงกว่าปกติเล็กน้อย → <b>Cushing disease ทำ MRI pituitary</b>',
'ทารก 6 เดือน Cushing มี café-au-lait ขอบหยักและกระดูกผิดรูป → <b>McCune–Albright syndrome</b>',
'เด็ก 3 ปีหลังตัดก้อน adrenal วันที่ 2 ซึม ความดันต่ำ น้ำตาลต่ำ → <b>adrenal crisis ให้ IV hydrocortisone</b>'])
save(P,'data_ped','zq67A2_01')
