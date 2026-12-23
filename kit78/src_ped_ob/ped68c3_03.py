from _save import save,mkap
K=lambda n:'MDCU68|RoC|'+n
P={}
P[K('x3')]=dict(
interp='เด็กมี <b>continuous murmur ที่ left upper sternal border</b> = patent ductus arteriosus (PDA) — ถามสิ่งตรวจพบที่ควรมีร่วมกัน ต้องคิดจากทิศทางการไหลของเลือดตลอด cardiac cycle',
why='Ductus ที่ยังเปิดเชื่อม aorta กับ pulmonary artery ความดันใน aorta สูงกว่า<b>ทั้ง systole และ diastole</b> เลือดจึงไหลตลอดเวลา เกิด machinery murmur ใต้กระดูกไหปลาร้าซ้าย เลือดที่รั่วออกจาก aorta ช่วง diastole ทำให้ <b>diastolic pressure ต่ำ</b> ส่วน stroke volume ที่เพิ่มทำให้ systolic สูง ผลคือ <b>wide pulse pressure และ bounding pulse</b> เลือดที่กลับจากปอดมากทำให้ LA กับ LV โต PDA ขนาดเล็กมากอาจได้ยินแต่ murmur โดยชีพจรปกติ · ตรงคีย์ในไฟล์ที่ไฮไลต์ A และจดว่า <b>"PDA"</b> พร้อมเติมคำว่า <b>"bounding pulse"</b>',
wrong=dict(
B='Relative tricuspid stenosis คือเลือดผ่านลิ้น tricuspid มากกว่าปกติ พบใน <b>ASD</b> ส่วน PDA เพิ่มเลือดผ่าน<b>ลิ้น mitral</b> — จะถูกถ้าเป็นเด็ก 5 ปี S2 แยกกว้างคงที่ มี<b>mid-diastolic rumble ที่ LLSB</b>',
C='MVP ให้ <b>mid-systolic click ± late systolic murmur ที่ apex</b> ไม่ใช่เสียงต่อเนื่อง — จะถูกถ้าเป็นวัยรุ่นหญิงสูงผอม นิ้วยาว <b>คลิกเลื่อนเข้าหา S1 เมื่อลุกยืน</b> สงสัย Marfan syndrome',
D='S2 แยกกว้างคงที่เกิดจาก <b>RV รับเลือดมากตลอดการหายใจ</b> ใน ASD — จะถูกถ้าเป็นเด็ก 6 ปีไม่มีอาการ มี <b>systolic ejection murmur ที่ LUSB</b> และ ECG แบบ rSR ที่ V1',
E='Femoral pulse เบาคือ <b>coarctation of aorta</b> ส่วน PDA ชีพจรแรงทั้งแขนขา — จะถูกถ้าเป็นเด็กชาย 8 ปีปวดหัว <b>BP แขน 150/90 ขา 95/60</b> และได้ยิน murmur ที่หลังด้านซ้าย'),
trap='LUSB เป็นตำแหน่งของทั้ง PDA, ASD และ PS จึงเผลอเลือก <b>fixed split S2</b> — ให้ใช้<b>จังหวะของเสียง</b>แยก: continuous = PDA ส่วน systolic ejection = ASD หรือ PS',
summary=[
'PDA: <b>continuous machinery murmur ที่ LUSB/ใต้ไหปลาร้าซ้าย + wide pulse pressure + bounding pulse</b>',
'Wide pulse pressure พบใน <b>PDA, aortic regurgitation, AVM, thyrotoxicosis และไข้</b> จากเลือดไหลออกเร็ว',
'PDA ใหญ่: <b>หัวใจวายช่วง 4–8 สัปดาห์</b> โตช้า เหงื่อออกขณะดูดนม CXR หัวใจโตและ vascularity เพิ่ม',
'ทารกก่อนกำหนด: <b>ใช้เครื่องช่วยหายใจมากขึ้น ชีพจรเต้นแรงถึงฝ่ามือ</b> murmur อาจเป็นแค่ systolic',
'ยาปิด (เฉพาะก่อนกำหนด): <b>ibuprofen, indomethacin หรือ paracetamol</b>; ในทารกครบกำหนดยาไม่ได้ผล',
'ครบกำหนดหรือเด็กโต: <b>ปิดด้วย device/coil ผ่านสายสวน</b> เมื่อมี murmur ชัดหรือหัวใจซ้ายโต แม้ไม่มีอาการ',
'PDA ร่วม rubella: <b>ต้อกระจก หูหนวก PDA</b>; ปล่อยจนเป็น Eisenmenger จะ<b>เขียวเฉพาะเท้า</b>และห้ามปิด'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — continuous murmur ที่ LUSB ในเด็กคือ PDA จนกว่าจะพิสูจน์เป็นอื่น และช้อยอื่นเป็นของ ASD, MVP หรือ coarctation ทั้งหมด ช้อย D กับ E <b>เว็บเติมเอง</b>เพื่อให้ครบห้าช้อย โดยไม่กระทบคำตอบ',
mnemonic='<b>"PDA = เสียงต่อเนื่อง · ชีพจรกระแทก · diastolic ตก pulse pressure กว้าง"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Patent Ductus Arteriosus); Park\'s Pediatric Cardiology for Practitioners',
variants=[
'เด็ก 4 ปีมี continuous murmur ใต้ไหปลาร้าขวา หายเมื่อนอนหรือกดคอ → <b>venous hum ไม่ต้องรักษา</b>',
'ทารก 27 สัปดาห์อายุ 5 วัน ต้องการ O2 มากขึ้น ชีพจรแรง BP 48/18 ตรวจอะไร → <b>echocardiogram</b>',
'ทารกแรกเกิดเขียวจาก pulmonary atresia ductus กำลังปิด ให้ยาอะไร → <b>prostaglandin E1</b>',
'วัยรุ่น PDA ไม่ได้รักษา นิ้วเท้าเขียวปุ้มแต่นิ้วมือปกติ คืออะไร → <b>Eisenmenger (differential cyanosis)</b>'])
P[K('x4')]=dict(
interp='เด็กท้องผูกแบบ functional และ<b>คลำก้อนอุจจาระได้ที่ท้อง</b> = fecal impaction — ถาม<b>ยากินสำหรับล้างก้อน (disimpaction)</b> ไม่ใช่ยาคุมระยะยาว',
why='ก้อนใหญ่ที่ค้างทำให้ rectum ยืดและดูดน้ำกลับจนแข็งขึ้นอีก ยาขนาดคุมโรคจึงดันก้อนไม่ออก ต้องใช้<b>ยาขนาดสูงช่วงสั้น</b>ก่อน แนวทาง ESPGHAN/NASPGHAN ให้ <b>PEG 1–1.5 g/kg/วัน นาน 3–6 วัน</b> เป็นตัวแรก เพราะอุ้มน้ำไว้ในลำไส้ ก้อนนิ่มลงโดยแทบไม่ดูดซึม และได้ผลใกล้กับการสวน Mineral oil เคลือบก้อนให้ลื่นและเป็นทางเลือกเดิม แต่<b>สำลักแล้วเกิด lipoid pneumonia</b> จากนั้นต่อ maintenance อย่างน้อย 2 เดือน · คีย์ในไฟล์ไม่ตรงกัน ชุดหนึ่งวง C พร้อมจด <b>"PEG ใช้ disimpact"</b> อีกชุดไฮไลต์ B (MOM) เว็บเลือก C และเติม PEG ในช้อย',
wrong=dict(
A='Glycerin เหน็บช่วยกระตุ้นปลาย rectum เท่านั้น <b>ไม่ใช่ยากินและไม่ถึงก้อนที่อยู่สูง</b> — จะถูกถ้าเป็นทารก 5 เดือนอุจจาระแข็งค้างที่ปากทวารเป็นครั้งคราว <b>ท้องนิ่ม คลำก้อนไม่ได้</b>',
B='MOM เป็น osmotic laxative ที่ใช้ได้จริง แต่<b>ขนาดต่ำแบบ maintenance ไม่พอจะล้างก้อน</b> — จะถูกถ้าเป็นเด็ก 4 ปีที่<b>ล้างก้อนหมดแล้ว</b> ไตปกติ ไม่มี PEG และต้องการยากันกลับซ้ำ',
D='Senna กระตุ้นลำไส้บีบตัว ใช้เป็น<b>ยาเสริมรายวันระยะสั้น</b> — ไม่มีสถานการณ์ใดที่ขนาดต่ำสัปดาห์ละครั้งจะล้างก้อนได้ เพราะ<b>ออกฤทธิ์แค่ราว 6–12 ชั่วโมง</b>และไม่ทำให้ก้อนนิ่ม',
E='Loperamide <b>ลดการบีบตัวของลำไส้</b> ก้อนจึงยิ่งค้างและเสี่ยงลำไส้อุดตัน — จะถูกถ้าเป็นวัยรุ่น 16 ปี <b>IBS ชนิดท้องเสีย</b> ไม่มีไข้หรือถ่ายเป็นเลือด และต้องการยาคุมอาการก่อนเดินทาง'),
trap='จำว่า <b>MOM รักษาท้องผูกเด็ก</b>แล้วตอบ B — ให้แยกระยะก่อน: <b>มีก้อน = ล้างด้วยขนาดสูง 3–6 วัน</b> ไม่มีก้อนแล้ว = ขนาดคุมทุกวัน ถ้าข้ามขั้นแรกจะได้อุจจาระเหลวเล็ดรอบก้อน',
summary=[
'Impaction = <b>คลำก้อนแข็งที่ท้องน้อย หรือ rectum เต็ม</b> หรือ overflow incontinence ต้องล้างก่อนเสมอ',
'ล้างก้อน: <b>PEG 1–1.5 g/kg/วัน 3–6 วัน</b>; ไม่มี PEG หรือกินไม่ได้ ใช้การสวนวันละครั้ง 3–6 วัน',
'Maintenance: <b>PEG 0.4–0.8 g/kg/วัน ≥2 เดือน</b> และไม่มีอาการ ≥1 เดือนจึงค่อยลด; ทางเลือกแรกคือ lactulose',
'Mineral oil: <b>ห้ามในทารก &lt;1 ปี เด็กกลืนลำบาก GERD หรือพัฒนาการช้า</b> เพราะเสี่ยง lipoid pneumonia',
'MOM มี magnesium: <b>เลี่ยงในไตวายและทารกเล็ก</b> เพราะเสี่ยง hypermagnesemia ทำให้ซึมและหายใจช้า',
'หลีกเลี่ยง <b>phosphate enema ในเด็ก &lt;2 ปีหรือโรคไต</b> เสี่ยง P สูง Ca ต่ำ และชักจนเสียชีวิตได้',
'ร่วมกับยา: <b>นั่งส้วม 5–10 นาทีหลังอาหาร มีที่วางเท้า จดบันทึก</b> และไม่ดุเมื่อเด็กเปื้อนกางเกง'],
opinion='เห็นด้วยกับ C <b>ความมั่นใจสูง</b>เฉพาะส่วน PEG — คีย์สองชุดต่างกัน (C กับ B) แต่แนวทางปัจจุบันให้ PEG เป็นยาแรก ช้อยเดิมเขียนแค่ <b>mineral oil</b> ซึ่งวันนี้เป็นทางเลือกรอง ส่วน MOM ขนาดสูงก็เคยใช้ล้างก้อนได้ เว็บจึงระบุขนาดต่ำ',
mnemonic='<b>"มีก้อน = PEG สูง 3–6 วัน · หมดก้อน = PEG ต่ำ ≥2 เดือน"</b>',
guide='ESPGHAN/NASPGHAN Functional Constipation Guideline (2014 และฉบับปรับปรุง 2026); Rome IV criteria (2016); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก CP สำลักบ่อย ท้องผูกมีก้อน ยาใดห้ามให้ทางปาก → <b>mineral oil เพราะเสี่ยง lipoid pneumonia</b>',
'ทารก 3 สัปดาห์ถ่ายขี้เทาวันที่ 3 ท้องอืด สวนแล้วอุจจาระพุ่ง → <b>rectal biopsy หา Hirschsprung</b>',
'เด็ก 6 ปีกำลังลดยา PEG แล้วกลับมาถ่ายแข็ง ไม่มีก้อน ทำอะไร → <b>กลับไปใช้ขนาดเดิมที่ได้ผล</b>',
'เด็กท้องผูก ขาอ่อนแรง ปัสสาวะราด มีกระจุกผมกลางหลัง ตรวจอะไร → <b>MRI spine หา tethered cord</b>'])
P[K('x5')]=dict(
interp='เด็กถ่ายออกมาเป็น<b>พยาธิตัวกลมขนาดใหญ่ Ascaris lumbricoides</b> (พยาธิไส้เดือน) — ถามยาถ่ายพยาธิที่ใช้ได้ ต้องแยกยาของ nematode ออกจากยาของใบไม้ ตัวตืด protozoa และ filaria',
why='<b>Pyrantel pamoate</b> กระตุ้น nicotinic receptor ที่กล้ามเนื้อพยาธิค้างไว้ ทำให้เป็น<b>อัมพาตแบบเกร็ง</b> เกาะผนังลำไส้ไม่ได้แล้วถูกบีบออกมากับอุจจาระ ยาแทบไม่ดูดซึม ให้ <b>11 mg/kg ครั้งเดียว สูงสุด 1 g</b> ปัจจุบันยาแรกคือ <b>albendazole 400 mg ครั้งเดียว</b> หรือ mebendazole ซึ่งยับยั้ง tubulin จนพยาธิขาด glucose ช้อยที่เหลือในเว็บไม่ใช่ยาของพยาธิไส้เดือน · ตรงคีย์ในไฟล์ที่ไฮไลต์ D พร้อมจดว่า <b>"ทำให้พยาธิไม่เกาะผนังลำไส้"</b> ช้อยเดิม piperazine, ivermectin และ mebendazole รักษาได้ทั้งหมด เว็บจึงเปลี่ยนช้อย',
wrong=dict(
A='Praziquantel ทำให้ Ca เข้าเซลล์<b>พยาธิใบไม้และตัวตืด</b> ไม่ได้ผลต่อพยาธิตัวกลม — จะถูกถ้าเป็นชายอีสาน 45 ปีกินปลาดิบ แน่นชายโครงขวา อุจจาระพบไข่ <b>Opisthorchis viverrini</b>',
B='Metronidazole ใช้กับ <b>protozoa และ anaerobe</b> — จะถูกถ้าเป็นเด็ก 4 ปีในสถานรับเลี้ยง ถ่ายเหลวมันเหม็น ท้องอืด 3 สัปดาห์ ตรวจอุจจาระพบ <b>Giardia cyst</b>',
C='Diethylcarbamazine ใช้กับ<b>พยาธิเท้าช้างในเลือดและน้ำเหลือง</b> ไม่ใช่ยาหลักของพยาธิลำไส้ — จะถูกถ้าเป็นวัยรุ่นชายแดนตะวันตก ขาบวมเรื้อรัง เจาะเลือดกลางคืนพบ <b>microfilaria ของ Wuchereria</b>',
E='Nitazoxanide เป็นยา protozoa ที่มีฤทธิ์ต่อพยาธิบ้าง — ไม่มีสถานการณ์ใดที่ต้อง<b>รอให้หลังผ่าตัดจึงเริ่มยา</b> เพราะ ascariasis ส่วนใหญ่<b>รักษาด้วยยากินครั้งเดียว</b> ผ่าตัดเฉพาะเมื่ออุดตันไม่ดีขึ้นหรือลำไส้ขาดเลือด'),
trap='เห็นคำว่าพยาธิแล้วหยิบ <b>praziquantel</b> — ให้แบ่งตามรูปร่างก่อน: <b>ตัวกลม = -bendazole/pyrantel/ivermectin</b> ตัวแบน (ใบไม้ ตัวตืด) = praziquantel แล้วจึงเลือกยา',
summary=[
'Ascaris: <b>albendazole 400 mg ครั้งเดียว</b> หรือ mebendazole 100 mg เช้าเย็น 3 วัน (หรือ 500 mg ครั้งเดียว)',
'ทางเลือก: <b>pyrantel 11 mg/kg ครั้งเดียว (สูงสุด 1 g)</b> หรือ ivermectin 150–200 mcg/kg ครั้งเดียว',
'วงจร: <b>กินไข่ → ตัวอ่อนผ่านปอด → กลืนลง → โตในลำไส้เล็ก</b> ใช้เวลาราว 2–3 เดือนจึงพบไข่ในอุจจาระ',
'ช่วงผ่านปอด: <b>Löffler syndrome ไอ หอบ eosinophil สูง ฝ้าปอดย้ายที่</b> ตรวจอุจจาระช่วงนี้มักยังไม่พบไข่',
'ภาวะแทรกซ้อน: <b>ลำไส้เล็กอุดตันที่ ileum, พยาธิเข้าท่อน้ำดี, ตับอ่อนอักเสบ, ไส้ติ่งอักเสบ</b> และขาดสารอาหาร',
'อุดตันบางส่วน: <b>งดอาหาร ใส่ NG ให้น้ำเกลือก่อน</b> แล้วจึงให้ยา; เลี่ยง pyrantel ช่วงอุดตันเพราะพยาธิเกร็งเป็นก้อน',
'คู่ยา: <b>Strongyloides = ivermectin · แส้ม้า = albendazole/mebendazole 3 วัน · ตืด/ใบไม้ = praziquantel</b>'],
opinion='เห็นด้วยกับคีย์ D <b>ความมั่นใจสูง</b>ตามช้อยในเว็บ — แต่ยาแรกปัจจุบันตาม CDC คือ <b>albendazole หรือ mebendazole</b> ช้อยเดิมมี mebendazole ซึ่งผู้จดเขียนว่า second-line จึงไม่ตรงกับแนวทางวันนี้ หากข้อสอบมี albendazole ให้เลือกก่อน',
mnemonic='<b>"ตัวกลม = bendazole/pyrantel · ตัวแบน = praziquantel · pyrantel = พยาธิเกร็งหลุด"</b>',
guide='CDC Clinical Care of Ascariasis; AAP Red Book 2024–2027 (Ascaris lumbricoides Infections; Drugs for Parasitic Infections); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็กชนบท 5 ปีปวดท้อง อาเจียนมีพยาธิ ท้องอืด film เห็นเงาพยาธิเป็นก้อน → <b>งดอาหาร NG และให้น้ำเกลือ</b>',
'ผู้ป่วยจะได้ prednisolone ขนาดสูง eosinophil 18% เคยเดินเท้าเปล่า ให้ยาอะไรก่อน → <b>ivermectin</b>',
'เด็กถ่ายมูกเลือด ซีด rectal prolapse อุจจาระพบไข่รูปถังมีจุกสองปลาย → <b>Trichuris ให้ albendazole 3 วัน</b>',
'เด็กมีปล้องพยาธิแบนหลุดมากับอุจจาระหลังกินเนื้อดิบ ให้ยาอะไร → <b>praziquantel</b> รักษา Taenia'])
save(P,'data_ped','zq68C3_03')
