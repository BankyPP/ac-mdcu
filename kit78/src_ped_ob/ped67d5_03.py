from _save import save,mkap
K=lambda n:'MDCU67|RoD|'+n
P={}
P[K('Ca1')]=dict(
interp='เด็กชาย 1 ปีไม่มีอาการ มี <b>continuous murmur 3/6 ที่ขอบอกซ้ายด้านบน (LUPSB)</b> = เสียงที่ดังข้าม S2 จาก systole ไป diastole — ถามโรคจากชนิดและตำแหน่งเสียง',
why='เสียงจะต่อเนื่องได้ต้องมี<b>ความดันต่างกันทั้งสองช่วงของหัวใจ</b> ductus arteriosus เชื่อม descending aorta กับ pulmonary artery และ aorta ดันสูงกว่าทั้ง systole และ diastole เลือดจึงไหลไม่หยุด เสียงดังสุดใกล้ S2 ที่<b>ใต้ไหปลาร้าซ้ายหรือ LUPSB</b> ปกติท่อนี้หดปิดใน 1–3 วันและกลายเป็น ligamentum arteriosum ใน 2–3 สัปดาห์ อายุ 1 ปียังได้ยินจึงแทบไม่ปิดเอง รูเล็กมักไม่มีอาการเพราะเลือดที่รั่วไม่มากพอจะทำให้หัวใจซ้ายโต ยืนยันด้วย <b>echo</b> แล้วพิจารณา<b>ปิดผ่านสายสวน</b> · ตรงคีย์ในไฟล์ที่ไฮไลต์ A <b>"PDA"</b>',
wrong=dict(
B='VSD รั่วจาก LV ไป RV เฉพาะตอนบีบตัว จึงเป็น <b>pansystolic ที่ LLSB</b> — จะถูกถ้าเป็นเด็ก 1 ปีสบายดี <b>เสียงหยาบ 4/6 ที่ LLSB คลำได้ thrill</b> และเงียบในช่วง diastole',
C='ASD รั่วด้วยความดันต่ำจนไม่มีเสียงที่รู ได้ยินแค่ <b>SEM เบาที่ LUSB กับ S2 แยกกว้างคงที่</b> — จะถูกถ้าเป็นเด็ก 4 ปีไม่มีอาการ <b>S2 ไม่เปลี่ยนตามการหายใจ</b> ECG มี rSR ใน V1',
D='AS เป็น <b>systolic ejection murmur ที่ RUSB</b> มี click และร้าวไปคอ — จะถูกถ้าเป็นเด็กชาย 11 ปี <b>เจ็บอกเวลาวิ่ง</b> ชีพจรเบาขึ้นช้า ECG เห็น LVH และ echo พบลิ้น bicuspid',
E='PS อยู่ตำแหน่งเดียวกันแต่<b>ดังเฉพาะ systole</b> มี ejection click และ P2 เบา — จะถูกถ้าเป็นเด็กหน้าแบบ Noonan ตัวเตี้ย มี <b>SEM ที่ LUSB ร้าวไปหลัง</b> ช่วง diastole เงียบ'),
trap='อ่านแค่ตำแหน่ง <b>LUPSB</b> แล้วเลือก PS หรือ ASD — คำที่ตัดสินคือ <b>continuous</b> และอีกตัวที่หลอกได้คือ venous hum ซึ่งมักดังข้างขวาและ<b>หายเมื่อนอนราบหรือกดคอ</b>',
summary=[
'Continuous murmur: <b>PDA, venous hum, coronary AV fistula, AVM, BT shunt</b> แยกด้วยตำแหน่งและท่าทาง',
'To-and-fro ไม่ใช่ continuous: <b>มีช่วงเงียบคั่น</b> เช่น AS+AR; ส่วน PDA ดังต่อเนื่องข้าม S2 ไม่มีช่วงหยุด',
'ขนาด: <b>เล็ก = มีแต่เสียง · ปานกลาง/ใหญ่ = bounding pulse, pulse pressure กว้าง, โตช้า, LV โต</b>',
'CXR/ECG: เล็กมักปกติ; ใหญ่เห็น<b>หัวใจซ้ายโต หลอดเลือดปอดเพิ่ม และ LVH</b>; echo ยืนยันทั้งขนาดและทิศทาง',
'ข้อบ่งชี้ปิด: <b>มีอาการ หัวใจซ้ายโต เคยติดเชื้อ หรือได้ยินเสียงชัด</b>; PDA ที่ไม่มีเสียง (silent) เฝ้าดูได้',
'ห้ามปิดเมื่อกลายเป็น <b>Eisenmenger</b> คือเลือดย้อนขวาไปซ้าย เขียวและนิ้วปุ้มที่เท้ามากกว่ามือ',
'IE prophylaxis: PDA ที่ยังไม่ปิด<b>ไม่ต้องให้</b>; หลังปิดด้วยอุปกรณ์ให้ 6 เดือน และให้ต่อถ้ายังมีรูรั่วข้างอุปกรณ์'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ใน 5 ช้อยมี PDA ข้อเดียวที่ให้เสียงต่อเนื่อง และตรงกับ MDCU68 RoC เว็บแปลเป็นอังกฤษเท่านั้น ของจริงให้<b>ฟังซ้ำท่านอน</b>เพื่อตัด venous hum ก่อนส่ง echo',
mnemonic='<b>"ดังไม่หยุดใต้ไหปลาร้าซ้าย = PDA · ดังไม่หยุดข้างขวา นอนแล้วหาย = venous hum"</b>',
guide="Park's Pediatric Cardiology for Practitioners 7th ed. (2021); Nelson Textbook of Pediatrics 22nd ed. (Patent Ductus Arteriosus)",
variants=[
'เด็ก 4 ปีเสียงต่อเนื่องใต้ไหปลาร้าขวา หมุนคอแล้วเปลี่ยน นอนแล้วหาย → <b>venous hum ให้ความมั่นใจ</b>',
'ทารก 27 สัปดาห์ วันที่ 4 ใช้เครื่องมากขึ้น pulse แรง LA โต → <b>hemodynamically significant PDA</b>',
'ทารกเขียวหลังผ่าตัด BT shunt แล้วเสียงต่อเนื่องหายไป → <b>shunt อุดตัน ต้องประเมินฉุกเฉิน</b>',
'ทารกหูหนวก ต้อกระจก เสียงต่อเนื่องที่อกซ้ายบน → <b>congenital rubella syndrome</b> ตรวจ rubella IgM'])
P[K('Ca2')]=dict(
interp='เด็กที่<b>รู้อยู่แล้วว่าเป็น tetralogy of Fallot</b> ร้องไห้แล้วเขียวจัด = เลือดดำลัดเข้า aorta เพิ่มขึ้นเฉียบพลัน — ถามชื่อเรียกของเหตุการณ์นี้',
why='เด็ก TOF มี VSD ใหญ่ ความดันสอง ventricle จึงเท่ากัน เลือดดำจะไปทางไหนขึ้นกับว่า<b>ทางออกปอดกับหลอดเลือดกาย ฝั่งใดต้านน้อยกว่า</b> ตอนร้องไห้ catecholamine หลั่ง infundibulum หดแน่น หัวใจเต้นเร็ว และหายใจแรงดึงเลือดดำกลับมาก เลือดจึง<b>ข้าม VSD ออก aorta แทนไปปอด</b> SpO2 ตกและเกิดกรด ซึ่งกระตุ้นให้หอบลึกและเขียวต่อเป็นวงจร เรียกว่า <b>hypercyanotic, hypoxic หรือ tet spell</b> เริ่มช่วยด้วยท่าเข่าชิดอกซึ่งเพิ่ม SVR ดันเลือดกลับไปทางปอด · ตรงคีย์ในไฟล์ที่ไฮไลต์ A <b>"hypercyanotic spells"</b>',
wrong=dict(
B='Breath-holding spell ก็เกิดหลังร้องไห้และเขียวได้ แต่เป็นในเด็ก<b>หัวใจปกติ</b>และหายเองไม่ถึงนาที — จะถูกถ้าเป็นเด็ก 14 เดือนแข็งแรง <b>ถูกแย่งของเล่น ร้องแล้วเงียบ เขียว ตัวอ่อน</b> แล้วฟื้นเอง',
C='Hypovolemic shock ผิวจะ<b>ซีดเย็น ชีพจรเบา</b> จากเสียน้ำหรือเลือด ไม่ใช่เขียวทันทีหลังร้อง — จะถูกถ้าเป็นเด็ก 1 ปี<b>ถ่ายเป็นน้ำ 15 ครั้ง ตาโหล</b> capillary refill 5 วินาที HR 190',
D='คำนี้หมายถึง<b>เกร็งกระตุกสั้น ๆ จากเลือดไปสมองลดลงขณะเป็นลม</b> โดยไม่ได้เริ่มจากอาการเขียว — จะถูกถ้าเป็นวัยรุ่นยืนเข้าแถวนาน หน้ามืด ซีด ล้ม <b>กระตุกไม่กี่วินาทีแล้วรู้ตัวเร็ว</b>',
E='Heart failure พบน้อยใน TOF เพราะ<b>เลือดไปปอดน้อย</b> และอาการค่อยเป็นค่อยไป — จะถูกถ้าเป็นทารก 2 เดือน <b>VSD ขนาดใหญ่</b> ดูดนมนาน เหงื่อออก หอบ ตับโต น้ำหนักไม่ขึ้น'),
trap='จำว่า <b>ร้องแล้วเขียว = breath-holding</b> — สิ่งที่ต้องดูก่อนคือโรคเดิม <b>มี TOF ให้คิดเป็น spell และรักษาทันที</b> เพราะถ้าเข้าใจผิดว่าเป็นการกลั้นหายใจแล้วรอดู เด็กอาจชักหรือเสียชีวิต',
summary=[
'ลักษณะ spell: <b>เขียวจัด หอบลึก กระสับกระส่าย แล้วซึม</b> และ ejection murmur เบาลงเพราะเลือดไม่ผ่าน RVOT',
'แยกกับ breath-holding: <b>spell หายใจเร็วลึก ยาวหลายนาทีขึ้นไป · breath-holding หยุดหายใจ ไม่ถึงนาที</b>',
'ลำดับช่วย: <b>ปลอบ + knee-chest + O2 → morphine 0.1 mg/kg → สารน้ำ 10–20 mL/kg → beta-blocker IV → phenylephrine</b>',
'หลักยา: <b>เพิ่ม SVR</b> (phenylephrine) <b>คลาย infundibulum</b> (propranolol, esmolol) และลดความกระวนกระวาย',
'ห้ามหรือเลี่ยง: <b>digoxin, vasodilator, ยาขับปัสสาวะ</b> และการแทงเส้นซ้ำ ๆ ที่ทำให้ร้องมากขึ้น',
'ป้องกัน: <b>รักษาภาวะขาดเหล็ก เลี่ยงขาดน้ำ</b> ให้ propranolol กินระหว่างรอ และส่งผ่าตัดเมื่อเคยมี spell แล้ว',
'เด็กโตที่ไม่ได้ผ่าตัดจะ<b>นั่งยอง (squatting)</b> เองหลังเดินเหนื่อย เป็นกลไกเพิ่ม SVR แบบเดียวกับ knee-chest'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — มีโรคเดิมเป็น TOF และเขียวหลังร้องคือภาพตรงตัว สอดคล้องกับ MDCU67 RoA และ MDCU70 RoB ที่ตอบเหมือนกัน ช้อย E <b>เว็บเติมเอง</b>และไม่กระทบคำตอบ',
mnemonic='<b>"TOF ร้องแล้วเขียว = Tet spell → เข่าชิดอกก่อนเข็ม"</b>',
guide="Nelson Textbook of Pediatrics 22nd ed. (Tetralogy of Fallot); Park's Pediatric Cardiology for Practitioners 7th ed. (2021)",
variants=[
'เด็ก TOF กำลังเขียวและหอบลึก แม่อุ้มอยู่ ยังไม่มีเส้น → <b>งอเข่าชิดอกบนตักแม่ ให้ O2</b> ก่อนแทงเส้น',
'เด็ก 16 เดือนกลั้นหายใจบ่อย Hb 8.5 MCV 62 → <b>ให้ธาตุเหล็ก 3–6 mg/kg/วัน</b> ช่วยลดจำนวนครั้งได้',
'เด็กหญิงหมดสติทุกครั้งที่ตกใจหรือว่ายน้ำ QTc 500 ms → <b>long QT syndrome</b> ไม่ใช่กลั้นหายใจ',
'เด็ก TOF หลัง spell แขนขาขวาอ่อนแรงทันที Hct 68% → <b>stroke จากเลือดข้นหรือลิ่มเลือด</b>'])
P[K('Ca3')]=dict(
interp='เด็กมี <b>systolic ejection murmur ที่ LUSB</b> ถามว่าสิ่งตรวจพบใดสนับสนุน <b>valvular pulmonary stenosis ที่ตีบมีนัยสำคัญ</b> — ต้องรู้ว่าแต่ละช้อยเป็นของโรคใด',
why='ลิ้น pulmonary ที่ตีบทำให้เลือดพุ่งแรงเข้า main pulmonary artery จนเกิดกระแสวน ยิ่งตีบมากเสียงยิ่งดังและ<b>คลำได้เป็น thrill</b> จุดหลักคือ LUSB และ<b>บางรายส่งขึ้นไปถึง suprasternal notch</b> เพราะหลอดเลือดปอดส่วนต้นอยู่ใกล้ อาการอื่นที่ชี้ลิ้นคือ ejection click ที่เบาลงตอนหายใจเข้า, S2 แยกกว้างแต่ยังขยับ และ <b>P2 เบา</b> ช้อยอื่นขัดกับโรคนี้ชัดกว่า อย่างไรก็ตาม thrill ที่คอนึกถึง AS ก่อน และพบใน PDA หรือ coarctation ได้ · ตรงคีย์ในไฟล์ที่ไฮไลต์ C พร้อมจด <b>"AS, PS, PDA"</b>',
wrong=dict(
A='Bounding pulse เกิดจาก<b>เลือดรั่วออกจาก aorta ช่วง diastole</b> ส่วน PS ชีพจรปกติหรือเบา — จะถูกถ้าเป็นเด็ก <b>PDA ขนาดปานกลาง</b> ที่มี continuous murmur ใต้ไหปลาร้าซ้ายและ BP 95/35',
B='P2 ดังแปลว่า<b>ความดันในปอดสูง</b> แต่ PS ความดันหลังลิ้นต่ำ P2 จึงเบาและช้า — จะถูกถ้าเป็นเด็ก VSD ใหญ่ไม่ได้ผ่าตัดจน<b>pulmonary hypertension</b> คลำได้ RV heave และ S2 กระแทก',
D='PS มี S2 แยกกว้างจริงแต่<b>ยังขยับตามการหายใจ</b> คำว่า fixed เป็นของ ASD — จะถูกถ้าเป็นเด็กหญิง 5 ปี <b>secundum ASD</b> มี SEM เบาที่ LUSB และ rumble กลาง diastole ที่ LLSB',
E='ร้าวไป carotid คือทิศทางเลือดของ <b>aortic stenosis</b> ส่วน PS ร้าวไปหลังและรักแร้ — จะถูกถ้าเป็นเด็กชาย 13 ปี<b>หน้ามืดตอนเตะบอล</b> SEM ดังที่ RUSB มี click ที่ apex'),
trap='จำว่า <b>suprasternal thrill = AS เท่านั้น</b> แล้วไปเลือก fixed split S2 — PS ก็มี thrill ตรงนั้นได้ และคำว่า <b>fixed</b> ตัดช้อย D เพราะ S2 ของ PS กว้างแต่ยังเปลี่ยนตามการหายใจ',
summary=[
'ฟัง PS: <b>SEM ที่ LUSB ร้าวไปหลัง + click แปรตามหายใจ + S2 กว้างไม่คงที่ + P2 เบา</b>',
'ตำแหน่ง thrill: <b>PS = LUSB · AS = RUSB และ suprasternal notch · VSD = LLSB · PDA = ใต้ไหปลาร้าซ้าย</b>',
'เสียงระดับ <b>4/6 ขึ้นไปคือคลำ thrill ได้</b> ถ้ามี thrill จะไม่ใช่ innocent murmur ต้องส่ง echo',
'S2: <b>fixed split = ASD · กว้างขยับได้ = PS, RBBB · เดี่ยว = TOF, pulmonary atresia · P2 ดัง = PH</b>',
'ความรุนแรงตาม peak gradient: <b>&lt;30 น้อย · 30–60 ปานกลาง · &gt;60 mmHg มาก</b> เสียงยิ่งยาวและพีคช้ายิ่งตีบ',
'รักษา: <b>balloon valvuloplasty</b> เมื่อมีอาการหรือตีบปานกลางขึ้นไปตาม gradient; ตีบน้อยนัดติดตามด้วย echo',
'ตีบรุนแรงดู <b>RV heave, RVH ใน ECG, main PA โป่งใน CXR</b>; ถ้าเขียวแปลว่ามีเลือดลัดผ่าน PFO หรือ ASD'],
opinion='เห็นด้วยกับคีย์ C <b>ความมั่นใจปานกลาง</b> — thrill ที่ suprasternal notch จำเพาะกับ AS มากกว่า แต่พบใน PS ได้ ต้นฉบับมีช้อย "radiate to both scapular" ซึ่ง<b>PS ร้าวไปหลังได้จริง</b> จึงถูกได้สองข้อ เว็บเปลี่ยนเป็น fixed split S2',
mnemonic='<b>"PS: Click เปลี่ยนตามหายใจ · P2 Soft · เสียงไปหลัง — AS: เสียงไปคอ"</b>',
guide="Park's Pediatric Cardiology for Practitioners 7th ed. (2021); Nelson Textbook of Pediatrics 22nd ed. (Pulmonary valve stenosis)",
variants=[
'เด็ก 8 ปี SEM ที่ RUSB มี suprasternal thrill และ click คงที่ที่ apex → <b>valvular aortic stenosis</b>',
'ทารก 6 สัปดาห์สบายดี SEM เบาได้ยินรักแร้และหลังสองข้าง → <b>physiologic peripheral PS หายใน 6 เดือน</b>',
'เด็ก valvular PS gradient 70 mmHg มี RVH ไม่มีอาการ → <b>balloon pulmonary valvuloplasty</b>',
'ทารกแรกเกิดเขียวเมื่อ ductus ปิด RV ส่งเลือดไม่ออก → <b>critical PS เริ่ม prostaglandin E1</b>'])
save(P,'data_ped','zq67D5_03')
