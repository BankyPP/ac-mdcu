from _save import save,mkap
P={}
K=lambda n:f'MDCU78|RoB|{n}'
P[K(61)]=dict(
interp="ทารก 4 เดือน<b>ซึม อาเจียน ไม่มีประวัติบาดเจ็บ จอตามีเลือดออกหลายชั้นลามถึงขอบ</b> = สงสัย <b>abusive head trauma (shaken baby)</b> — ถามสิ่งที่น่าจะพบร่วม",
why="ทารกศีรษะใหญ่ คออ่อน และ subarachnoid space กว้าง เมื่อถูกเขย่าสมองเคลื่อนไม่พร้อมกะโหลก <b>bridging vein ฉีกขาด</b>เกิด <b>subdural hemorrhage</b> บาง ๆ หลายตำแหน่ง โดยเฉพาะ interhemispheric ร่วมกับ diffuse axonal/hypoxic injury ขณะที่ vitreous ดึงจอตาเกิดเลือดออกหลายชั้น Triad คือ <b>subdural + retinal hemorrhage + encephalopathy</b> ต้อง CT ทันที MRI ตาม และ skeletal survey หา <b>posterior rib fracture</b> · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"Subdural hemorrhage\"</b> คู่กับ \"shaken baby syndrome\"",
wrong=dict(
B="Epidural เกิดจาก<b>แรงกระแทกตรงจุด</b> กะโหลกแตกผ่าน middle meningeal artery ไม่ใช่การเขย่า — จะถูกถ้าเป็นเด็ก 7 ปี<b>ตกต้นไม้ สลบแล้วตื่น แล้วซึมลง</b> CT เห็นรูปเลนส์นูน",
C="Tonsillar herniation จากก้อนพบใน <b>posterior fossa tumor</b> ไม่อธิบายเลือดออกจอตาหลายชั้น — จะถูกถ้าเป็นเด็ก 6 ปี <b>ปวดหัวตอนเช้า อาเจียน เดินเซ 1 เดือน</b> papilledema",
D="IVH เกิดจาก <b>germinal matrix ใน preterm</b> ช่วง 3–4 วันแรก — จะถูกถ้าเป็นทารก <b>27 สัปดาห์ อายุ 2 วัน</b> ซีดลงฉับพลัน กระหม่อมโป่ง หยุดหายใจ",
E="Cephalohematoma เกิดจาก<b>การคลอด</b> เห็นตั้งแต่วันแรก ๆ และหายใน 2–3 เดือน ไม่ทำให้ซึม — จะถูกถ้าเป็นทารกอายุ 2 วันหลัง vacuum <b>ก้อนนุ่มไม่ข้าม suture</b> ดูดนมดี"),
trap="สับสน <b>subdural กับ epidural</b> เพราะเป็นเลือดออกนอกสมองเหมือนกัน — จับคู่กลไก: <b>เขย่า = bridging vein = subdural</b> · <b>กระแทกจุดเดียว = หลอดเลือดแดง = epidural</b>",
summary=["AHT: <b>subdural + retinal hemorrhage + encephalopathy</b> โดยประวัติไม่เข้ากับความรุนแรง พบบ่อยสุดอายุ &lt;1 ปี",
"อาการอาจเบา: <b>อาเจียนไม่มีไข้ ร้องกวน ซึม ชัก หยุดหายใจ</b> จึงถูกวินิจฉัยเป็นไข้หวัดลงกระเพาะได้",
"จอตา: <b>เลือดออกมาก หลายชั้น ลามถึง ora serrata หรือ retinoschisis</b> จำเพาะต่อ AHT สูง",
"ตรวจ: <b>CT สมองไม่ฉีดสี → MRI brain/spine · skeletal survey · จักษุ · PT/aPTT/platelet</b>",
"Subdural: <b>รูปเคียวข้าม suture</b>; Epidural: <b>รูปเลนส์ไม่ข้าม suture</b>",
"ดูแล ABC คุม ICP และ<b>รับไว้ในโรงพยาบาลเพื่อความปลอดภัย</b> แจ้งทีมคุ้มครองเด็ก ตรวจพี่น้องด้วย",
"ป้องกัน: สอนพ่อแม่เรื่อง <b>ร้องกวนช่วง 6–8 สัปดาห์</b> วางลูกในที่ปลอดภัยแล้วเดินออกมา"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และจดช้อยเดียว แต่เป็นคู่คลาสสิก ก่อนสรุปต้องแยก <b>glutaric aciduria type 1 และโรคเลือดออกง่าย</b> ซึ่งทำให้ subdural ได้โดยไม่ถูกทำร้าย",
variants=["ทารก 5 เดือน subdural ศีรษะโต ท่าบิดเกร็ง frontotemporal atrophy → <b>glutaric aciduria type 1</b>",
"ทารก AHT สงสัยกระดูกหัก skeletal survey แรกปกติ → <b>ทำซ้ำใน 2 สัปดาห์</b>",
"ทารก 5 สัปดาห์ subdural PT 60 วินาที เกล็ดเลือดปกติ → <b>late vitamin K deficiency bleeding</b>",
"เด็ก 8 ปีรถชน pupil ขวาโต ซึมเร็ว CT รูปเลนส์ → <b>epidural hematoma ผ่าตัดด่วน</b>"],
mnemonic="<b>\"Shaken = Subdural + Retina + Rib\"</b>",
guide="AAP Policy Statement (2020) และ Technical Report (2025): Abusive Head Trauma in Infants and Children; Nelson Textbook of Pediatrics 22nd ed.")

P[K(62)]=dict(
interp="ทารกครบกำหนด<b>เขียวทันทีหลังเกิด อกถังเบียร์ ท้องแฟบ เสียงหัวใจย้ายไปขวา แม่น้ำคร่ำมาก</b> = <b>left congenital diaphragmatic hernia</b> — ถามการวินิจฉัย",
why="Pleuroperitoneal canal (Bochdalek) ปิดไม่สมบูรณ์ ราว 85% อยู่<b>ด้านซ้าย</b> ลำไส้จึงขึ้นไปในอก ท้องแฟบ ดัน mediastinum ไปขวา และทำให้<b>ปอดเจริญไม่เต็มที่พร้อม pulmonary hypertension</b> จึงเขียวตั้งแต่แรก การกลืนน้ำคร่ำติดขัดทำให้ polyhydramnios การดูแลคือ<b>ใส่ท่อช่วยหายใจทันที ห้ามบีบ bag-mask</b> ใส่สาย OG ดูดลม คุม PPHN แล้วผ่าตัดเมื่อคงที่ · ตรงคีย์ในไฟล์ตอบ B โดยโจทย์เดิมจดว่า <b>\"barrel shaped thorax\"</b> และ polyhydramnios",
wrong=dict(
A="Intestinal obstruction ให้ polyhydramnios ได้ แต่<b>ท้องอืดและอาเจียนเขียว</b> ไม่เขียวทันที — จะถูกถ้าเป็นทารก Down อายุ 1 วัน <b>อาเจียนเขียว double bubble</b> หายใจปกติ",
C="Tension pneumothorax ดัน mediastinum และอกโป่งเหมือนกัน แต่<b>ท้องไม่แฟบและไม่มี polyhydramnios</b> — จะถูกถ้าเป็นทารก MAS ใส่เครื่องช่วยหายใจแล้ว<b>แย่ลงฉับพลัน transillumination บวก</b>",
D="Asphyxia จาก cord prolapse ทำให้ Apgar ต่ำ แต่<b>ไม่ย้ายเสียงหัวใจหรือทำให้ท้องแฟบ</b> — จะถูกถ้าเป็นทารก cord pH 6.9 <b>ซึม ตัวอ่อน ชักใน 12 ชั่วโมง</b> ภาพปอดปกติ",
E="TTN พบหลังผ่าคลอดได้ แต่<b>หอบเบาและดีขึ้นใน 24–72 ชั่วโมง</b> หัวใจอยู่ที่เดิม — จะถูกถ้าเป็นทารกผ่าคลอดก่อนเจ็บครรภ์ <b>RR 80 ใช้ O2 น้อย</b> มีน้ำใน fissure"),
trap="มี <b>cord prolapse + Apgar ต่ำ</b>จึงเลือก asphyxia หรืออกโป่งจึงเลือก pneumothorax — คำใบ้ที่ CDH มีอย่างเดียวคือ <b>ท้องแฟบ + หัวใจย้ายข้าง + polyhydramnios</b> และเป็น<b>ตั้งแต่นาทีแรก</b>",
summary=["CDH: <b>หอบเขียวแรกเกิด ท้องแฟบ เสียงปอดลดข้างหนึ่ง ได้ยินเสียงลำไส้ในอก</b>",
"X-ray: <b>ห่วงลำไส้มีลมในอกซ้าย mediastinum ไปขวา ปลายสาย OG อยู่ในอก</b>",
"ขั้นแรก: <b>intubate ทันที ห้าม PPV ด้วย mask + OG tube ดูดต่อเนื่อง</b>",
"ใช้แรงดันต่ำ (<b>PIP ≤25 cmH2O</b>) ยอมให้ PaCO2 45–65 และเป้า preductal SpO2 85–95%",
"PPHN: <b>pre/post-ductal SpO2 ต่าง ≥10%</b> → iNO, milrinone, ECMO",
"ผ่าตัดเมื่อ<b>คงที่แล้ว ไม่ใช่ฉุกเฉิน</b>; พยากรณ์ขึ้นกับ lung-to-head ratio และตับอยู่ในอก",
"Morgagni: <b>ด้านหน้าขวา พบทีหลัง</b> มักไม่มีอาการ; eventration = กะบังลมยกจากกล้ามเนื้อบาง"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — ต้นฉบับมี barrel chest + polyhydramnios + เขียวทันที ส่วน <b>scaphoid abdomen และเสียงหัวใจด้านขวา</b>เว็บเติมให้คำตอบเหลือข้อเดียว",
variants=["ทารกที่ทราบว่าเป็น CDH ก่อนคลอด คลอดแล้วหายใจไม่ดี → <b>ใส่ท่อทันที ไม่บีบ mask</b>",
"ทารกน้ำลายฟูมปาก สำลักเมื่อให้นม ใส่ OG ไม่ลง → <b>esophageal atresia with TEF</b>",
"ทารกแรกเกิดท้องแฟบ มีลำไส้ออกนอกสะดือมีถุงหุ้ม → <b>omphalocele หาโรคร่วม</b>",
"เด็ก 2 ปีไอ X-ray เห็นลำไส้หลัง sternum ขวา → <b>Morgagni hernia</b>"],
mnemonic="<b>\"ท้องแฟบ อกป่อง หัวใจหนี = CDH → Tube ไม่ใช่ Mask\"</b>",
guide="CDH EURO Consortium Consensus (2015 update); AAP/AHA Textbook of Neonatal Resuscitation 8th ed. (2021); Nelson Textbook of Pediatrics 22nd ed.")

P[K(63)]=dict(
interp="ทารก 6 เดือน TOF ยังไม่ผ่าตัด<b>เขียวจัดหลังร้องนาน หายใจเร็วลึก และ murmur เบาลง</b> = <b>hypercyanotic (tet) spell</b> — ถามสิ่งที่ทำก่อน",
why="การร้องเพิ่ม catecholamine ทำให้ <b>infundibulum หดเกร็ง</b> เลือดไปปอดน้อยลง และ SVR ที่ลดทำให้ <b>right-to-left shunt เพิ่ม</b> จึงเขียวและ murmur ของ pulmonary stenosis เบาลง ความเป็นกรดกระตุ้นให้หายใจเร็วเป็นวงจร ขั้นแรกคือ<b>ให้สงบในอ้อมแขนแม่ + knee-chest</b> ซึ่ง<b>เพิ่ม SVR และลดเลือดดำที่กลับ</b> ให้ O2 แล้วจึง morphine, NSS bolus, propranolol/esmolol และ phenylephrine · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"Calm down\"</b> คู่กับ \"TOF ทำไร\"",
wrong=dict(
B="Dopamine เพิ่มแรงบีบ ทำให้ <b>infundibulum ตีบมากขึ้น</b> จึงแย่ลง — จะถูกถ้าเป็นทารก <b>myocarditis หัวใจบีบอ่อน ความดันต่ำ</b> หลังได้สารน้ำแล้ว",
C="Digoxin เพิ่มแรงบีบเช่นกันและ<b>ห้ามใน tet spell</b> — จะถูกถ้าเป็นทารก <b>VSD ขนาดใหญ่ หัวใจวาย</b> เลี้ยงไม่โตแม้ได้ furosemide แล้ว",
D="Furosemide ลดปริมาตรเลือด ทำให้ <b>preload และเลือดไปปอดลดลงอีก</b> — จะถูกถ้าเป็นทารก AVSD <b>หอบ ตับโต ปอดบวมน้ำ</b> จาก left-to-right shunt",
E="Isoproterenol เป็น β-agonist <b>ลด SVR และเพิ่มการหดเกร็ง</b> จึงทำให้ shunt มากขึ้น — จะถูกถ้าเป็นทารก <b>complete heart block ชีพจร 40</b> ระหว่างรอ pacemaker"),
trap="เห็นเขียวจัดแล้วอยากให้ยากระตุ้นหัวใจ — ใน TOF ปัญหาคือ <b>RVOT ตีบแบบ dynamic</b> ยาที่<b>เพิ่มแรงบีบหรือลด SVR ห้ามทั้งหมด</b> หลักคือ <b>เพิ่ม SVR ลดการหดเกร็ง และทำให้สงบ</b>",
summary=["Tet spell: <b>อายุ 2–4 เดือนขึ้นไป มักตอนเช้าหรือหลังร้อง เขียวจัด หอบลึก murmur เบาลง</b>",
"ขั้น 1: <b>สงบ + knee-chest + O2</b> และเลี่ยงการเจาะเลือดหรือหัตถการที่ทำให้ร้อง",
"ขั้น 2: <b>morphine 0.1 mg/kg IM/IV (หรือ ketamine/intranasal fentanyl) + NSS 10–20 mL/kg</b>",
"ขั้น 3: <b>propranolol/esmolol IV</b> ลดการหดเกร็ง และ <b>phenylephrine</b> เพิ่ม SVR",
"แก้<b>กรดด้วย NaHCO3 1–2 mEq/kg</b>; ไม่ดีขึ้น → ดมยา ECMO หรือผ่าตัด BT shunt ด่วน",
"TOF: <b>VSD, overriding aorta, RVOT obstruction, RVH</b>; X-ray boot-shaped heart",
"ระยะยาว: <b>propranolol กินป้องกัน แก้ซีด (iron) และผ่าตัดแก้ราว 3–6 เดือน</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และจดสั้นมากว่า <b>\"Calm down\"</b> แต่เป็นขั้นแรกของทุกตำรา ช้อยอื่นที่เว็บแต่งล้วนทำให้ spell แย่ลง",
variants=["ทารก tet spell ทำ knee-chest และ O2 แล้วยังเขียว → <b>morphine + NSS bolus</b>",
"ทารก tet spell ได้ morphine, NSS, esmolol แล้วไม่ดีขึ้น → <b>phenylephrine IV</b>",
"เด็ก TOF 2 ปี ไข้ ปวดหัว แขนขวาอ่อนแรง → <b>brain abscess ทำ CT contrast</b>",
"เด็ก TOF Hb 11 MCV 65 spell บ่อยขึ้น → <b>ให้ธาตุเหล็ก (relative anemia)</b>"],
mnemonic="<b>\"กอด พับเข่า O2 → Morphine → น้ำ → β-block → Phenyl\"</b>",
guide="Park's Pediatric Cardiology for Practitioners 7th ed. (2021); Nelson Textbook of Pediatrics 22nd ed. (Tetralogy of Fallot)")

P[K(64)]=dict(
interp="เด็กหญิง 6 ปี asthma กำเริบปานกลาง <b>ดีขึ้นแล้วหลัง SABA 3 ครั้งและ prednisolone 1 ครั้ง SpO2 97%</b> กำลังกลับบ้าน — ถามยาที่<b>ต้องให้ต่อ</b>",
why="SABA แก้หลอดลมหดตัวชั่วคราว แต่<b>การอักเสบยังอยู่หลายวัน</b> ถ้าหยุด steroid จะกลับมาหอบซ้ำ จึงต้องให้ <b>prednisolone 1–2 mg/kg/วัน (สูงสุด 40 mg) ต่อจนครบ 3–5 วัน</b> ไม่ต้องลดขนาดทีละน้อย ลดการกลับมาห้องฉุกเฉินได้ชัด ร่วมกับ<b>เริ่มหรือเพิ่ม ICS-containing controller</b> SABA เมื่อมีอาการ ตรวจเทคนิค ให้ action plan และนัดใน 1–2 วันทำการ · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"Oral prednisolone\"</b> คู่กับ \"พ่นยาแล้วดีขึ้นทำไรต่อ\"",
wrong=dict(
B="หยุดยาทั้งหมดทำให้<b>กำเริบซ้ำใน 24–72 ชั่วโมง</b>เพราะเยื่อบุยังบวม — <b>ไม่มีสถานการณ์ใดที่หยุดยาทั้งหมดหลัง moderate exacerbation</b> เพราะการอักเสบยังไม่หาย",
C="Montelukast เดี่ยว<b>คุมการอักเสบไม่พอ</b>หลังกำเริบ และมีคำเตือนด้านพฤติกรรม — จะถูกถ้าเป็นเด็ก asthma <b>ไม่มีกำเริบ</b> ที่ใช้ยาสูดไม่ได้เลยและครอบครัวรับทราบความเสี่ยง",
D="Asthma กำเริบส่วนใหญ่มาจาก<b>ไวรัส</b> จึงไม่ให้ antibiotic เป็นประจำ — จะถูกถ้าเป็นเด็ก 6 ปี <b>ไข้ 39 °C crackles เฉพาะที่ ภาพรังสี lobar consolidation</b>",
E="Theophylline <b>ช่วงปลอดภัยแคบ</b> คลื่นไส้ ชัก และได้ผลน้อยกว่า ICS — <b>ไม่มีสถานการณ์ใดที่ theophylline เป็นยากลับบ้านแทน steroid</b> เพราะ GINA ไม่แนะนำในเด็ก"),
trap="เด็กดีขึ้นจนปกติแล้วจึงคิดว่า<b>จบการรักษา</b> — <b>อาการดี = หลอดลมคลาย แต่ไม่ได้แปลว่าหายอักเสบ</b> ต้องครบ <b>steroid 3–5 วัน + controller</b> เสมอ",
summary=["กลับบ้านได้เมื่อ <b>หายใจสบาย SpO2 ≥94–95% room air ดีต่อเนื่อง ≥1 ชั่วโมง</b> หลัง SABA ครั้งสุดท้าย",
"Steroid: <b>prednisolone 1–2 mg/kg/วัน 3–5 วัน</b> หรือ dexamethasone 0.3–0.6 mg/kg 1–2 วัน",
"Controller: <b>เริ่มหรือเพิ่ม ICS ก่อนกลับ</b> ไม่ปล่อยกลับด้วย SABA อย่างเดียว",
"เด็ก 6–11 ปี: <b>low-dose ICS หรือ low-dose ICS-formoterol (MART)</b> ตามขั้นของ GINA",
"สอน: <b>เทคนิคพ่น spacer · written action plan · เลี่ยงควันและสิ่งกระตุ้น</b>",
"นัด <b>1–2 วันทำการ</b> แล้วอีกครั้งใน 1–2 เดือน เพื่อปรับยา",
"เสี่ยงตาย: <b>เคยใส่ท่อ ใช้ SABA &gt;1 หลอด/เดือน ไม่ใช้ ICS แพ้อาหารร่วม</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และมีช้อยเดียว แต่ GINA 2026 ให้ steroid ครบ 3–5 วัน ถ้ามีช้อย <b>\"prednisolone + ICS\"</b> ต้องเลือกข้อนั้น เพราะช้อยนี้ยังขาด controller",
variants=["เด็กอาเจียนยา prednisolone ทุกครั้งก่อนกลับบ้าน → <b>dexamethasone ครั้งเดียว IM หรือกิน</b>",
"เด็ก 7 ปีหอบเดือนละ 3 ครั้ง ใช้แต่ SABA → <b>เริ่ม ICS-containing controller</b>",
"เด็กหลังรักษา 2 ชั่วโมงยัง SpO2 90% → <b>รับไว้ในโรงพยาบาล</b>",
"เด็กมีกำเริบ 3 ครั้งใน 1 ปีแม้ใช้ low-dose ICS ถูกวิธี → <b>step up เช่น MART</b>"],
mnemonic="<b>\"ดีแล้วอย่าเพิ่งหยุด: Pred 3–5 วัน + ICS + นัด\"</b>",
guide="GINA Global Strategy for Asthma Management and Prevention 2026; Nelson Textbook of Pediatrics 22nd ed. (Childhood asthma)")

P[K(65)]=dict(
interp="ถามชนิดของปากแหว่งเพดานโหว่ที่<b>มีปัญหาการกินและการพูดมากที่สุด</b> — ต้องรู้ว่า<b>ส่วนใดทำหน้าที่อะไร</b>: ริมฝีปากช่วยปิดรอบหัวนม เพดานช่วยสร้างแรงดูดและกั้นเสียงขึ้นจมูก",
why="การดูดต้องมี<b>แรงดันลบในปาก</b> ซึ่งเพดานที่โหว่ทำให้รั่วเข้าจมูก ทารกจึงดูดไม่ขึ้น กลืนลม และเหนื่อย ส่วนการพูดต้องใช้ <b>velopharyngeal closure</b> ถ้าเพดานอ่อนไม่ปิดจะเสียงขึ้นจมูก <b>Bilateral complete cleft lip and palate</b> ขาดทั้งริมฝีปาก เหงือก เพดานแข็งและอ่อน<b>ทั้งสองข้าง</b> premaxilla ยื่น จึงกระทบมากสุดและต้องผ่าตัดหลายครั้ง · ไฟล์ไม่มีคีย์และช้อยว่าง ผู้จดเขียนเพียงว่า <b>\"Cleft lip ถาม severity เหมือน ac\"</b>",
wrong=dict(
B="Unilateral incomplete cleft lip เป็น<b>รอยบากบางส่วนของริมฝีปาก</b> ดูดนมแม่ได้เกือบปกติ — จะถูกถ้าถามชนิดที่<b>เบาที่สุด</b>: ทารกมีรอยบากริมฝีปากซ้าย ฐานจมูกยังต่อกัน",
C="Complete cleft lip ที่เพดานปกติมีปัญหา<b>รูปลักษณ์และจมูกบิด</b> แต่ยังสร้างแรงดูดได้ — จะถูกถ้าเป็นทารกที่<b>ดูดนมแม่ได้ดี</b> แต่รอยแยกยาวถึงรูจมูกข้างเดียว",
D="Isolated soft palate cleft กระทบการพูดและหู แต่<b>ริมฝีปากกับเหงือกปกติ</b>จึงเบากว่า — จะถูกถ้าเป็นทารก <b>คางเล็ก ลิ้นตก หายใจลำบาก</b> (Pierre Robin sequence)",
E="Bifid uvula มักไม่มีอาการแต่เป็น<b>ตัวบอก submucous cleft</b> — จะถูกถ้าเป็นเด็ก 4 ปี<b>เสียงขึ้นจมูก</b> เพดานดูปกติแต่คลำได้รอยบากที่ขอบหลัง"),
trap="มองจากภายนอกแล้วคิดว่า<b>ริมฝีปากแหว่งคือตัวรุนแรง</b> — หน้าที่สำคัญอยู่ที่<b>เพดาน</b> จึงเรียง: ริมฝีปากไม่ครบ &lt; ริมฝีปากครบ &lt; เพดานอ่อน &lt; <b>ปาก + เพดานสองข้างแบบสมบูรณ์</b>",
summary=["เรียงความรุนแรง: <b>incomplete lip → complete lip → cleft palate → unilateral CLP → bilateral complete CLP</b>",
"การให้นม: <b>นั่งหัวสูง 45° ขวดบีบได้หรือจุกพิเศษ ให้ไม่เกิน 30 นาที เรอบ่อย</b>",
"หู: เพดานโหว่เสี่ยง <b>otitis media with effusion</b> เกือบทุกราย → ตรวจการได้ยิน ± ใส่ท่อ",
"ผ่าตัด: <b>ริมฝีปาก ~3 เดือน · เพดาน 9–12 เดือน</b> · bone graft เหงือก 7–11 ปี",
"กฎ 10 ก่อนผ่าริมฝีปาก: <b>10 สัปดาห์ 10 ปอนด์ Hb 10 g/dL</b>",
"โรคร่วม: เพดานโหว่เดี่ยวพบ syndrome บ่อยกว่า เช่น <b>22q11, Stickler, Van der Woude (lip pits)</b>",
"ป้องกัน: <b>folic acid ก่อนตั้งครรภ์</b> เลี่ยงบุหรี่ แอลกอฮอล์ valproate, topiramate, isotretinoin"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลาง</b> — ไฟล์ไม่มีทั้งคีย์และช้อย ข้อนี้จึงแต่งจากคำว่า <b>\"severity\"</b> ข้อสอบจริงอาจเป็นรูปให้เรียงความรุนแรง แต่หลักการเดียวกัน",
variants=["ทารก cleft lip/palate น้ำหนักไม่ขึ้นที่ 2 สัปดาห์ → <b>ปรับท่าและขวดชนิดบีบได้</b>",
"ทารกคางเล็ก เพดานโหว่รูปตัว U นอนหงายแล้วเขียว → <b>จัดนอนคว่ำ (Pierre Robin)</b>",
"พ่อและลูกมีหลุมที่ริมฝีปากล่าง ลูกปากแหว่ง → <b>Van der Woude syndrome (IRF6)</b>",
"ทารกเพดานโหว่ Ca ต่ำ TOF → <b>22q11.2 deletion ส่ง FISH/microarray</b>"],
mnemonic="<b>\"ปากไว้ปิด เพดานไว้ดูดกับพูด — โหว่สองข้างครบ = หนักสุด\"</b>",
guide="ACPA Parameters for Evaluation and Treatment of Patients with Cleft Lip/Palate (2018); Nelson Textbook of Pediatrics 22nd ed. (Cleft lip and palate)")

P[K(66)]=dict(
interp="เด็กชาย 2 ปี<b>ไข้ 6 วัน ตาแดงไม่มีขี้ตา ปากแดงแตก strawberry tongue ผื่น มือเท้าบวม ต่อมคอโต 2 cm</b> = <b>complete Kawasaki disease (ครบ 5/5)</b> — ถามการรักษา",
why="Kawasaki เป็น vasculitis ของ<b>หลอดเลือดขนาดกลาง</b> อันตรายที่สุดคือ <b>coronary artery aneurysm ราว 25% ถ้าไม่รักษา</b> ลดเหลือราว 4% เมื่อได้ <b>IVIG 2 g/kg หยดเดียวใน 10–12 ชั่วโมง ภายใน 10 วันของไข้</b> ให้คู่ <b>aspirin 30–50 (หรือ 80–100) mg/kg/วัน</b> จนไข้ลง 48–72 ชั่วโมง แล้วลดเป็น <b>3–5 mg/kg/วัน</b> 6–8 สัปดาห์ ทำ echo แต่ไม่รอผลก่อนเริ่มยา · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"Ig\"</b> คู่กับ \"Kawasaki เหมือน ac\"",
wrong=dict(
B="Steroid เดี่ยว<b>ไม่แทน IVIG</b> ใช้เสริมในรายเสี่ยงสูง — จะถูกถ้าเปลี่ยนเป็น<b>ให้ร่วมกับ IVIG</b> ในทารก 4 เดือนที่ coronary Z-score 3 ตั้งแต่แรกรับ",
C="Infliximab ใช้เสริมหรือเป็น<b>ทางเลือกเมื่อดื้อ IVIG</b> ไม่ใช่ยาแรกเดี่ยว ๆ — จะถูกถ้าเป็นเด็กที่<b>ไข้กลับหลังได้ IVIG ครบ 36 ชั่วโมง</b>",
D="Ceftriaxone รักษาแบคทีเรีย ไม่มีผลต่อ vasculitis — จะถูกถ้าเป็นเด็ก 2 ปีไข้สูง <b>ความดันต่ำ มี petechiae ลามเร็ว</b> สงสัย meningococcemia",
E="Supportive อย่างเดียว<b>ปล่อยให้เสี่ยง coronary aneurysm</b> — จะถูกถ้าเป็นเด็ก 2 ปีไข้ 4 วัน ตาแดง<b>มีขี้ตา คอเป็นหนอง</b> ตรวจพบ adenovirus"),
trap="เห็นไข้ผื่นตาแดงแล้วคิดว่าเป็น<b>ไวรัสรักษาตามอาการ</b> หรือ steroid เพราะเป็น vasculitis — <b>ไข้ ≥5 วัน + 4 ใน 5 ข้อ</b> = IVIG + aspirin และ<b>นับวันไข้ให้ทัน 10 วัน</b>",
summary=["เกณฑ์: <b>ไข้ ≥5 วัน + ≥4/5: ตาแดงไม่มีขี้ตา · ปาก/ลิ้น · ผื่น · มือเท้า · ต่อมคอ ≥1.5 cm</b>",
"Incomplete: ไข้ ≥5 วัน + 2–3 ข้อ → <b>CRP ≥3 หรือ ESR ≥40 → lab เสริม/echo</b>; ระวังทารก &lt;6 เดือน",
"รักษา: <b>IVIG 2 g/kg ครั้งเดียว + aspirin</b> แล้ว low-dose จน echo 6–8 สัปดาห์ปกติ",
"เสี่ยงสูง (<b>≤6 เดือน หรือ Z-score ≥2.5</b>): เพิ่ม steroid หรือ infliximab ตั้งแต่แรก (AHA 2024)",
"ดื้อ IVIG: <b>ไข้ ≥36 ชั่วโมงหลังหยดครบ</b> → IVIG ซ้ำ, infliximab หรือ steroid",
"Echo: <b>แรกวินิจฉัย · 1–2 สัปดาห์ · 4–6 สัปดาห์</b>; giant aneurysm Z ≥10 ต้องให้ anticoagulant",
"หลัง IVIG: <b>เลื่อน MMR/varicella 11 เดือน</b> และฉีด influenza vaccine ระหว่างกิน aspirin (Reye)"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และจดแค่ \"Ig\" แต่เป็นมาตรฐานทุกแนวทาง AHA 2024 ยอมรับว่า <b>aspirin ขนาดต่ำ–ปานกลางอาจได้ผลเท่าขนาดสูง</b>",
variants=["ทารก 5 เดือนไข้ 8 วัน CRP 12 ไม่มีอาการอื่น → <b>echocardiogram หา incomplete Kawasaki</b>",
"เด็ก Kawasaki ได้ IVIG แล้ว 40 ชั่วโมงยังไข้ 39 °C → <b>IVIG ครั้งที่สองหรือ infliximab</b>",
"เด็ก Kawasaki เริ่มผิวลอกปลายนิ้วสัปดาห์ที่ 2 → <b>ระยะ subacute เฝ้า aneurysm</b>",
"เด็กไข้ ผื่น ช็อก LV บีบอ่อน 4 สัปดาห์หลัง COVID-19 → <b>MIS-C</b>"],
mnemonic="<b>\"CRASH and Burn\"</b> = Conjunctivitis, Rash, Adenopathy, Strawberry tongue, Hands/feet + Burn (ไข้ ≥5 วัน)",
guide="AHA Scientific Statement: Update on Diagnosis and Management of Kawasaki Disease (2024); Nelson Textbook of Pediatrics 22nd ed.")

P[K(67)]=dict(
interp="เด็ก 3 ปี<b>เคยใส่ umbilical vein catheter อาเจียนเป็นเลือด ม้ามโต เกล็ดเลือด 80,000 แต่ตับไม่โตและ PT ปกติ</b> = <b>variceal bleeding จาก portal vein thrombosis</b> — ถามขั้นต่อไปหลังให้สารน้ำและเลือด",
why="สายสะดือทำให้ <b>portal vein อุดตัน</b> เกิด extrahepatic portal hypertension มี cavernous transformation ม้ามโตกักเกล็ดเลือด และ esophageal varices โดย<b>ตับยังทำงานดี</b> เมื่อช็อกได้รับการแก้แล้ว ต้อง<b>ลดความดัน portal ทันที</b>ด้วย <b>octreotide 1–2 mcg/kg bolus แล้ว 1–2 mcg/kg/ชม.</b> ซึ่งลด splanchnic flow ให้ก่อนและระหว่างรอ <b>EGD band ligation ภายใน 12–24 ชั่วโมง</b> พร้อม ceftriaxone · ตรงคีย์ในไฟล์ตอบ D ช้อยเดิมจดว่า <b>\"Octreotide\"</b> ในคำถาม \"หลัง fluid resuscitation ทำอะไรต่อ\"",
wrong=dict(
A="เกล็ดเลือด 80,000 <b>เกิน 50,000 ซึ่งพอสำหรับห้ามเลือดและส่องกล้อง</b> และให้ไปก็ถูกม้ามกัก — จะถูกถ้าเป็นเด็ก leukemia เกล็ดเลือด <b>8,000 เลือดกำเดาไม่หยุด</b>",
B="FFP ใช้เมื่อ<b>ปัจจัยแข็งตัวขาดจริง</b> แต่ PT 14 aPTT ปกติ ปริมาตรที่เพิ่มยังดันความดัน portal — จะถูกถ้าเป็นเด็กตับวาย <b>PT 45 เลือดออกหลายที่</b>",
C="Vitamin K ช่วยใน <b>cholestasis หรือขาดวิตามิน</b> ซึ่ง PT ต้องยาว — จะถูกถ้าเป็นเด็ก biliary atresia ตัวเหลือง <b>PT 28</b> และมีเลือดออก",
E="EGD เป็นการรักษาหลักแต่ทำหลัง<b>สัญญาณชีพคงที่และเริ่มยาลดความดัน portal</b> แล้ว — จะถูกถ้าเป็นเด็กคนเดิมที่<b>ได้ octreotide แล้ว 6 ชั่วโมง สัญญาณชีพคงที่</b>"),
trap="รู้ว่าเป็น varices แล้วเลือก <b>EGD</b> ทันที หรือเห็นเกล็ดเลือดต่ำแล้วเลือก platelet — ลำดับคือ <b>ABC → octreotide → antibiotic → EGD</b> และเกล็ดเลือด <b>&gt;50,000 ไม่ต้องเติม</b>",
summary=["EHPVO: <b>ม้ามโต + variceal bleeding + ตับปกติ</b> จากสายสะดือ omphalitis sepsis หรือ thrombophilia",
"Doppler ultrasound: <b>portal vein ไม่เห็น flow มี cavernous transformation</b>",
"ลำดับ: <b>ABC, IV 2 เส้น → PRC เป้า Hb 7–9 → octreotide → ceftriaxone → EGD ≤12–24 ชม.</b>",
"อย่าให้เลือดหรือน้ำเกิน เพราะ<b>ความดัน portal เพิ่มทำให้เลือดออกซ้ำ</b>",
"ห้ามเลือดไม่อยู่: <b>Sengstaken-Blakemore ชั่วคราว → shunt (TIPS หรือศัลยกรรม)</b>",
"รักษาหายขาดใน EHPVO: <b>meso-Rex bypass</b>; ป้องกันซ้ำด้วย EVL ± β-blocker",
"ห้าม <b>aspirin/NSAID</b> และกีฬาปะทะเมื่อม้ามโต"],
opinion="เห็นด้วยกับคีย์ D <b>ความมั่นใจสูง</b> — โจทย์บอกชัดว่า resuscitate แล้ว ขั้นถัดไปจึงเป็น vasoactive drug ตาม Baveno VII ซึ่งให้<b>เริ่มทันทีที่สงสัย ก่อนส่องกล้อง</b>",
variants=["เด็กคนเดิมคงที่หลัง octreotide 8 ชั่วโมง → <b>EGD ทำ band ligation</b>",
"เด็ก 5 ปีม้ามโตไม่มีอาการ เกล็ดเลือด 70,000 ตับปกติ → <b>Doppler ultrasound portal vein</b>",
"เด็กเลือดออก varices ซ้ำหลัง EVL หลายครั้ง portal vein อุด → <b>meso-Rex bypass</b>",
"เด็ก 8 ปีกิน ibuprofen 5 วัน อาเจียนเป็นเลือด ม้ามไม่โต → <b>PPI IV และ EGD (peptic ulcer)</b>"],
mnemonic="<b>\"สายสะดือ → Portal ตัน → ม้ามโต ตับดี → Octreotide ก่อนส่อง\"</b>",
guide="Baveno VII Consensus (2022) และข้อเสนอฉบับเด็ก; Nelson Textbook of Pediatrics 22nd ed. (Portal hypertension and varices)")
ap=mkap(P,K)
ap(62,'summary',0,' ส่วนใหญ่ด้านซ้าย');ap(62,'summary',1,' เห็นลมในกระเพาะน้อย');ap(62,'summary',2,' แล้วจึงถ่ายภาพ');ap(62,'variants',0,' และใส่ OG tube');ap(62,'variants',3,' นัดผ่าตัดซ่อม')
ap(63,'summary',1,'มากขึ้น');ap(63,'summary',6,' ตามอาการ');ap(63,'variants',0,' และอย่าทำให้ร้อง');ap(63,'variants',2,' และปรึกษาศัลยแพทย์')
ap(64,'trap',0,' ก่อนกลับบ้าน');ap(64,'summary',3,' และใช้ทุกวัน');ap(64,'summary',4,' ให้ครบก่อนกลับ');ap(64,'summary',5,'ตามการคุมอาการ');ap(64,'variants',1,' และทบทวนเทคนิค')
ap(65,'variants',0,' และชั่งน้ำหนักทุกสัปดาห์')
ap(67,'summary',1,' แทนเส้นเลือดเดิม');ap(67,'summary',3,' จึงไม่ต้องให้ถึงค่าปกติ');ap(67,'summary',5,' ในเด็กที่เหมาะสม');ap(67,'summary',6,' เพราะเสี่ยงเลือดออกและม้ามแตก')
save(P,'data_ped','zq78B_11')
