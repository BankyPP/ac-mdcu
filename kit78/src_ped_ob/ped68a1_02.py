from _save import save,mkap
K=lambda n:'MDCU68|RoA|'+n
P={}
P[K('5')]=dict(
interp='เด็กชาย 6 ปีมีองคชาตโต ขนหัวหน่าว ตัวสูง และ<b>อัณฑะ 5 mL ทั้งสองข้าง</b> = central precocious puberty — ถามต้นเหตุที่ทำให้แกน HPG ทำงานก่อนวัย',
why='เด็กชายเข้าวัยหนุ่ม<b>ก่อน 9 ปี</b>ถือว่าเร็วผิดปกติ ตัวแยกคืออัณฑะ ปริมาตรส่วนใหญ่มาจาก seminiferous tubule ที่โตเมื่อได้ FSH/LH ดังนั้น<b>≥4 mL สองข้างแปลว่า gonadotropin ทำงานแล้ว</b> คือชนิด central รอยโรคบริเวณ hypothalamus หรือ suprasellar รบกวนตัวยับยั้ง GnRH จึงปล่อย GnRH ก่อนเวลา เด็กชายพบ<b>รอยโรคในสมองบ่อยกว่าเด็กหญิงมาก</b> ต้องทำ MRI brain ทุกราย ส่วน androgen จากที่อื่นจะกด LH/FSH อัณฑะจึงเล็ก · ตรงคีย์ในไฟล์ตอบ C จดว่า <b>"อันนี้ไข่โตได้"</b> และ "ตัดที่ 4 mL"',
wrong=dict(
A='เนื้องอกต่อมหมวกไตสร้าง androgen เอง <b>กด LH/FSH อัณฑะจึงเล็กกว่า 4 mL</b> — จะถูกถ้าเป็นเด็กชาย 4 ปีขนหัวหน่าวขึ้นเร็วใน 2 เดือน มีสิว ความดันสูง <b>อัณฑะ 2 mL DHEAS สูงมาก</b>',
B='Leydig cell tumor ทำให้<b>อัณฑะโตข้างเดียวหรือคลำได้ก้อน</b> อีกข้างเล็ก — จะถูกถ้าเป็นเด็กชาย 6 ปีองคชาตโต <b>อัณฑะขวา 7 mL แข็ง ซ้าย 2 mL</b> และ testosterone สูงแต่ LH ต่ำ',
D='CAH ทำให้ androgen จากต่อมหมวกไตสูงโดย<b>อัณฑะยังเล็กทั้งสองข้าง</b> — จะถูกถ้าเป็นเด็กชาย 5 ปีองคชาตโต ผิวคล้ำ <b>อัณฑะ 2 mL 17-OHP สูงมาก</b> พี่ชายเคยช็อกตอนแรกเกิด',
E='Androgen จากภายนอกทำให้มีลักษณะหนุ่มแต่<b>กดแกน HPG อัณฑะไม่โต</b> — จะถูกถ้าเป็นเด็กชาย 4 ปีขนหัวหน่าวขึ้น <b>พ่อทา testosterone gel</b> แล้วอุ้มลูกทุกวัน อัณฑะ 1–2 mL'),
trap='เห็นองคชาตโตกับขนหัวหน่าวแล้วคิดถึง <b>CAH</b> ทันที — ต้องอ่านขนาดอัณฑะก่อน: <b>เล็กสองข้าง = ต่อมหมวกไตหรือยา · โตข้างเดียว = เนื้องอกอัณฑะ · โตสองข้าง ≥4 mL = สมอง</b>',
summary=[
'เด็กชาย precocious puberty = <b>เริ่มก่อน 9 ปี</b> (หญิงก่อน 8 ปี) สัญญาณแรกในชายคืออัณฑะ ≥4 mL วัดด้วย orchidometer',
'แยกชนิด: <b>LH ขึ้น = central · LH ต่ำแต่ testosterone สูง = peripheral</b> ถ้าไม่ชัดให้ทำ GnRH stimulation test',
'สาเหตุ central: <b>hypothalamic hamartoma, glioma, germ cell tumor</b>, hydrocephalus, ฉายแสงสมอง หรือไม่พบเหตุ',
'ตรวจต่อ: <b>MRI brain/pituitary ในเด็กชายทุกราย</b> ร่วมกับ bone age, testosterone, ลานสายตา และฮอร์โมนต่อมใต้สมอง',
'รักษา: <b>แก้รอยโรคต้นเหตุ + GnRH agonist</b> (เช่น leuprolide) กดแกน HPG เพื่อรักษาความสูงตอนเป็นผู้ใหญ่',
'ถ้าไม่รักษา: <b>ตอนเด็กสูงกว่าเพื่อน แต่กระดูกปิดเร็ว</b> จึงเตี้ยเมื่อโต และมีปัญหาทางใจจากร่างกายที่โตก่อนวัย',
'โตสองข้างแต่ LH ต่ำ: <b>testotoxicosis (LHCGR), McCune-Albright, hCG-secreting tumor</b> อัณฑะมักโตไม่มาก'],
opinion='เห็นด้วยกับคีย์ C <b>ความมั่นใจสูง</b> — เป็นช้อยเดียวที่ทำให้<b>อัณฑะโตสองข้าง</b>ได้ ตัวเลข 5 mL เกินเกณฑ์ 4 mL ชัดเจน ในชีวิตจริงต้องยืนยันด้วย LH และ MRI ก่อน เพราะเด็กชายบางรายไม่พบรอยโรค เว็บแค่แปลโจทย์เป็นอังกฤษ',
mnemonic='<b>"ไข่โตคู่ = สมอง · โตเดี่ยว = ก้อนที่ไข่ · ไม่โต = หมวกไตหรือยา"</b>',
guide='Endocrine Society Guideline: Central Precocious Puberty (2026); Nelson Textbook of Pediatrics 22nd ed. (Disorders of pubertal development)',
variants=[
'เด็กชาย 3 ปีหัวเราะเป็นพัก ๆ โดยไม่มีเหตุ อัณฑะ 6 mL → <b>hypothalamic hamartoma (gelastic seizure)</b>',
'เด็กหญิง 5 ปีมีเลือดออกทางช่องคลอด มีปานสีกาแฟขอบหยักที่หลัง → <b>McCune-Albright syndrome</b>',
'เด็กชาย 7 ปีปวดหัว มองขึ้นไม่ได้ hCG ในเลือดสูง อัณฑะ 4 mL → <b>pineal germ cell tumor</b>',
'เด็กหญิง 7 ปีมีแค่ขนหัวหน่าวและกลิ่นตัว เต้านมไม่โต bone age ปกติ → <b>premature adrenarche</b>'])
P[K('6')]=dict(
interp='เด็ก 10 ปีไข้ ปวดหัว 2 วัน คอแข็งแต่รู้ตัวดี <b>CSF เซลล์มาก น้ำตาล 5 จากเลือด 100</b> = acute bacterial meningitis — ถามเชื้อที่น่าจะเป็นที่สุดตามอายุ',
why='สัดส่วนน้ำตาล CSF ต่อเลือดคือ <b>5/100 = 0.05 (ปกติ &gt;0.6)</b> ร่วมกับโปรตีนสูง ต่ำขนาดนี้ชี้แบคทีเรีย เพราะเชื้อกับ neutrophil ใช้น้ำตาลและการขนส่งเข้า CSF เสียไป ไวรัสไม่ทำให้ต่ำแบบนี้ เชื้อในเด็กเกิน 1 เดือนคือ <b>S. pneumoniae และ N. meningitidis</b> ในช้อยมีแค่ตัวแรก ซึ่งแพร่จากโพรงจมูกเข้าเลือดแล้วผ่านเยื่อหุ้มสมอง <b>Gram stain ลบไม่ตัดแบคทีเรีย</b> โดยเฉพาะเมื่อได้ยามาก่อน WBC ในเลือดปกติก็เช่นกัน · ตรงคีย์ในไฟล์ตอบ D จดว่า <b>"most common cause เด็กโต"</b> และช้อย E ว่า "ก็พอเป็นไปได้"',
wrong=dict(
A='Enterovirus เป็นเหตุหลักของ aseptic meningitis แต่<b>น้ำตาล CSF ปกติหรือต่ำเล็กน้อย</b> — จะถูกถ้าเป็นเด็ก 8 ปีปวดหัวช่วงหน้าฝน เพื่อนเป็นมือเท้าปาก <b>CSF WBC 120 lymphocyte เด่น น้ำตาล 60</b>',
B='Salmonella meningitis พบใน<b>ทารกและคนภูมิต่ำ</b> ไม่ใช่เด็กโตแข็งแรง — จะถูกถ้าเป็นทารก 3 เดือน<b>ถ่ายเป็นมูกเลือดนำมา</b> แล้วไข้ ซึม กระหม่อมโป่ง CSF ย้อมพบ gram-negative rod',
C='S. aureus เข้าสมองเมื่อมี<b>ทางเข้าพิเศษหรือ bacteremia</b> — จะถูกถ้าเป็นเด็ก 10 ปีเพิ่ง<b>ผ่าตัดสมองหรือใส่ VP shunt</b> 3 สัปดาห์ก่อน แล้วไข้ แผลแดง CSF ย้อมพบ gram-positive cocci in clusters',
E='Hib พบในเด็ก<b>ต่ำกว่า 5 ปีที่ไม่ได้วัคซีน</b>เป็นหลัก เด็ก 10 ปีเป็นได้แต่น้อย — จะถูกถ้าเป็นเด็ก 14 เดือน<b>ไม่เคยได้วัคซีนเลย</b> ไข้ ซึม ย้อมพบ gram-negative coccobacilli'),
trap='เห็น <b>no organism</b> กับเด็กยังรู้ตัวดีแล้วสรุปว่าเป็นไวรัส — ให้เชื่อ<b>น้ำตาล CSF ที่ต่ำมาก</b>มากกว่า เพราะ Gram stain พลาดได้บ่อย จากนั้นใช้อายุและวัคซีนเลือกเชื้อ',
summary=[
'เชื้อตามอายุ: <b>&lt;1 เดือน GBS, E. coli, Listeria · &gt;1 เดือน pneumococcus, meningococcus</b> · Hib เมื่อไม่ได้วัคซีน',
'CSF แบคทีเรีย: <b>WBC มักหลักร้อยถึงพัน PMN เด่น น้ำตาล &lt;40 mg/dL หรือสัดส่วน &lt;0.4 โปรตีนสูง</b>',
'น้ำตาลต่ำแต่ lymphocyte เด่นและอาการหลายสัปดาห์ → <b>TB หรือ fungal meningitis</b> ส่ง AFB, PCR และ cryptococcal Ag',
'เริ่มยาภายใน 1 ชั่วโมง: <b>ceftriaxone 100 mg/kg/วัน + vancomycin 60 mg/kg/วัน</b> ปรับตามผลความไวต่อยา',
'Gram stain ลบ: ส่ง <b>CSF culture, hemoculture และ multiplex PCR</b> ซึ่งยังพบเชื้อได้แม้ได้ยาปฏิชีวนะมาก่อน',
'Pneumococcus: รักษา <b>10–14 วัน</b> เสี่ยงหูหนวกสูงกว่าเชื้ออื่น จึงตรวจการได้ยินทุกรายก่อนกลับบ้าน',
'เป็นซ้ำหรือเป็นหลังศีรษะกระแทก: หา <b>CSF leak, ม้ามทำงานไม่ดี, complement deficiency</b> และให้วัคซีน PCV ให้ครบ'],
opinion='เห็นด้วยกับคีย์ D <b>ความมั่นใจสูง</b> — profile เป็นแบคทีเรียชัดและในช้อยไม่มี <b>N. meningitidis</b> ซึ่งพบในวัยนี้ได้เช่นกัน จึงเหลือ pneumococcus เป็นคำตอบเดียว Hib เป็นไปได้แต่น้อยกว่ามากในเด็ก 10 ปี เว็บแค่แปลโจทย์เป็นอังกฤษ',
mnemonic='<b>"น้ำตาลต่ำติดดิน = แบคทีเรีย · เกิน 1 เดือน = Pneumo กับ Meningo"</b>',
guide='IDSA Bacterial Meningitis Guideline (2004); AAP Red Book 2024–2027 (Pneumococcal infections); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'วัยรุ่น 16 ปีไข้ คอแข็ง มี purpura ที่ขา ความดันต่ำ → <b>N. meningitidis ให้ ceftriaxone ทันที</b>',
'ทารก 10 วันไข้ ซึม CSF พบ gram-positive cocci in chains → <b>GBS ให้ ampicillin + gentamicin</b>',
'เด็ก 8 ปีน้ำใสไหลจากจมูกหลังรถชน แล้วเป็น meningitis ซ้ำ → <b>หา CSF leak ที่ฐานกะโหลก</b>',
'เด็ก 5 ปีปวดหัว 3 สัปดาห์ ตาเข lymphocyte เด่น น้ำตาล 20 → <b>TB meningitis เริ่มยา + steroid</b>'])
P[K('7')]=dict(
interp='ทารกครบกำหนดอายุ <b>28 ชั่วโมง TSB 18, Hct 40%</b> แม่ O ลูก B ไม่มีอาการทางสมอง = เหลืองขึ้นเร็ว สงสัย <b>ABO hemolysis</b> — ถามสิ่งที่ต้องทำทันที',
why='TSB 18 ใน 28 ชั่วโมงแปลว่าขึ้น<b>เกิน 0.5 mg/dL/ชม.</b> ชี้ hemolysis และ Hct ค่อนข้างต่ำสำหรับแรกเกิด แม่หมู่ O มี IgG anti-B ผ่านรกไปทำลายเม็ดเลือดแดงลูก ค่านี้<b>สูงกว่าเส้นส่องไฟไปมาก</b> (ราว 13–14 หรือต่ำกว่าถ้าเป็น isoimmune) และเข้าใกล้เส้น exchange AAP 2022 ให้ทำ <b>escalation of care</b> เมื่อห่างเส้น exchange ไม่เกิน 2 mg/dL: ส่องไฟเข้มไม่หยุด เจาะซ้ำทุก 2 ชม. crossmatch และย้าย NICU แสงเปลี่ยน bilirubin เป็น isomer ที่ขับออกได้เอง · ตรงคีย์ในไฟล์ตอบ D จดว่า <b>"เหลืองเยอะเลย"</b> และ "ไม่ต้องหยุดนมแม่"',
wrong=dict(
A='IV fluid ใช้เสริมเมื่อขาดน้ำหรืออยู่ในช่วง escalation แต่<b>ไม่ได้กำจัด bilirubin เอง</b> และไม่ต้องงดนม — <b>ไม่มีสถานการณ์ใดที่ให้น้ำเกลืออย่างเดียวพอ</b> เพราะ TSB เกินเส้นแล้วต้องส่องไฟ',
B='ส่องไฟถูกหลัก แต่แสงมาตรฐานช้าเกินไป และการหยุดนมแม่ทำให้<b>ถ่ายน้อย ดูดกลับ bilirubin มากขึ้น</b> — <b>ไม่มีสถานการณ์ใดที่ต้องหยุดนมแม่เพื่อส่องไฟ</b> เพราะ AAP 2022 ให้กินนมต่อได้',
C='Exchange ใช้เมื่อ<b>TSB ถึงเส้น exchange หรือมีอาการ acute bilirubin encephalopathy</b> ซึ่งต้องงดนมชั่วคราวช่วงทำ — จะถูกถ้าเป็นทารก 3 วัน TSB 30 <b>ตัวแอ่น ร้องเสียงแหลม ไม่ดูดนม</b>',
E='Phenobarbital กระตุ้น UGT1A1 แต่<b>ใช้เวลาหลายวัน</b> และทำให้ซึมจนประเมินสมองยาก — จะถูกถ้าเป็นเด็ก 4 ปีเหลืองแบบ indirect เรื้อรัง TSB 12 ไม่มี hemolysis (<b>Crigler-Najjar type II</b>)'),
trap='เห็นคำว่า <b>exclusive breastfeeding</b> แล้วโทษนมแม่ — เหลืองจากนมแม่ไม่ขึ้นถึง 18 ใน 28 ชั่วโมง ให้มอง<b>อายุเป็นชั่วโมงกับหมู่เลือด</b> แล้วเร่งส่องไฟ ไม่ใช่กระโดดไป exchange โดยยังไม่เทียบเส้น',
summary=[
'Hemolysis น่าสงสัยเมื่อ: <b>เหลืองใน 24 ชม. แรก · ขึ้น ≥0.3 mg/dL/ชม. ใน 24 ชม.แรก หรือ ≥0.2 หลังจากนั้น</b>',
'เกณฑ์ AAP 2022 อ่านจาก<b>อายุเป็นชั่วโมง + อายุครรภ์ + neurotoxicity risk factor</b> ไม่ใช้เลขเดียวกับทุกคน',
'Risk factor: <b>GA &lt;38 สัปดาห์ · isoimmune/G6PD/hemolysis อื่น · albumin &lt;3 · sepsis</b> หรืออาการไม่คงที่ใน 24 ชม.',
'Intensive phototherapy: <b>แสง 460–490 nm ความเข้ม ≥30 µW/cm²/nm</b> ให้โดนผิวมากที่สุด ปิดตา และให้นมต่อ',
'ส่งด่วน: <b>TSB/direct, หมู่เลือด, DAT, CBC, smear, reticulocyte, albumin, G6PD</b> และ crossmatch เตรียมไว้',
'<b>IVIG 0.5–1 g/kg ใน 2 ชม.</b> พิจารณาเฉพาะ isoimmune (DAT บวก) ที่ TSB อยู่ในช่วง escalation of care',
'Exchange ใน ABO: ใช้<b>เม็ดเลือดแดงหมู่ O กับพลาสมา AB</b> ปริมาณ 2 เท่าของเลือดในตัว ราว 160 mL/kg'],
opinion='เห็นด้วยกับคีย์ D <b>ความมั่นใจปานกลางถึงสูง</b> — ส่องไฟเข้มทันทีถูกแน่ คีย์จดว่า <b>หลัง 24 ชม. exchange "ตัดที่ 20"</b> ซึ่งเป็นเลขแบบเก่า AAP 2022 ให้เทียบเส้นตามชั่วโมง ถ้า DAT บวกค่านี้อาจใกล้เส้นมาก เว็บจึงขยาย D และเปลี่ยนช้อย E',
mnemonic='<b>"เหลืองเร็ว = เม็ดเลือดแตก → ไฟเข้ม นมต่อ เจาะถี่ จองเลือด"</b>',
guide='AAP Clinical Practice Guideline: Management of Hyperbilirubinemia in the Newborn ≥35 Weeks (2022); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'ทารก 30 ชม. DAT บวก ส่องไฟเข้มแล้ว TSB ยังขึ้น ห่างเส้น exchange 1 → <b>พิจารณา IVIG และเตรียม exchange</b>',
'ทารก 4 วันน้ำหนักลด 12% ปัสสาวะน้อย TSB 19 → <b>suboptimal intake: ส่องไฟ เพิ่มการให้นม</b>',
'ทารกชาย 3 วันสัมผัสลูกเหม็น TSB 24 DAT ลบ และซีดลง → <b>G6PD deficiency ส่องไฟเข้มและเลี่ยงตัวกระตุ้น</b>',
'ทารก ABO hemolysis กลับบ้านแล้ว อายุ 4 สัปดาห์ดูซีด กินนมช้า → <b>ตรวจ Hct หา late anemia</b>'])
P[K('8')]=dict(
interp='เด็ก 10 ปีไข้สูง ปวดหัว ชัก Brudzinski บวก <b>CSF WBC 100 RBC 300 และรอยโรคที่ parietotemporal</b> = encephalitis ร่วมกับ meningitis — ถามเชื้อจากตำแหน่งในสมอง',
why='HSV-1 เข้าสมองทาง<b>เส้นประสาท olfactory หรือ trigeminal</b> จึงชอบทำลาย <b>temporal lobe และ inferior frontal lobe</b> มักเด่นข้างเดียว เนื้อสมองตายแบบมีเลือดออก CSF จึงพบ <b>RBC ร่วมกับ lymphocyte</b> โดยน้ำตาลมักปกติ อาการคือไข้ พฤติกรรมเปลี่ยน พูดผิดปกติ และชักเฉพาะที่ ไม่รักษาตายสูงถึงราว 70% จึง<b>เริ่ม acyclovir IV ทันทีที่สงสัย</b>ไม่รอผล HSV PCR ส่วน MRI ไวกว่า CT ในช่วง 2–3 วันแรก · ตรงคีย์ในไฟล์ตอบ B จดว่า <b>"Parietotemporal area"</b> และข้างช้อย A ว่า "เป็นแถว brainstem"',
wrong=dict(
A='Japanese encephalitis ชอบ <b>thalamus, basal ganglia และ brainstem</b> จึงมีอาการแข็งเกร็ง มือสั่น — จะถูกถ้าเป็นเด็กชนบทใกล้คอกหมูไม่ได้วัคซีน ไข้ ซึม หน้าตาย <b>MRI ผิดปกติที่ thalamus สองข้าง</b>',
C='Enterovirus มักเป็น aseptic meningitis ที่หายเอง ส่วน EV-A71 ชอบ<b>ก้านสมอง</b> — จะถูกถ้าเป็นเด็ก 2 ปีมีแผลในปากและตุ่มที่มือเท้า แล้ว<b>สะดุ้งบ่อย เดินเซ ชีพจรเร็ว</b>',
D='S. pneumoniae ทำให้ <b>CSF WBC หลักพัน PMN เด่น น้ำตาลต่ำ</b> และไม่ค่อยมีรอยโรคในเนื้อสมองช่วงแรก — จะถูกถ้าเป็นเด็ก 10 ปีไข้ คอแข็ง <b>WBC 2,500 PMN 90% น้ำตาล 10</b>',
E='Cryptococcus ทำให้<b>ปวดหัวเรื้อรังหลายสัปดาห์และความดันในสมองสูงมาก</b> ในคนภูมิต่ำ — จะถูกถ้าเป็นวัยรุ่น HIV <b>CD4 40 ปวดหัว 3 สัปดาห์</b> India ink บวก opening pressure 35'),
trap='เด็กไทยสมองอักเสบมักทำให้นึกถึง <b>JE</b> หรือเห็น Brudzinski บวกแล้วตอบแบคทีเรีย — ให้ใช้<b>ตำแหน่ง</b>ตัดสิน: temporal = HSV, thalamus = JE, ก้านสมอง = EV-A71 และเริ่ม acyclovir ก่อนเสมอ',
summary=[
'HSV encephalitis: <b>ไข้ + พฤติกรรมเปลี่ยนหรือซึม + focal seizure + รอยโรค temporal lobe</b> พบได้ตลอดปีและทุกวัย',
'CSF: <b>lymphocyte หลักสิบถึงหลักร้อย มี RBC โปรตีนสูง น้ำตาลมักปกติ</b> แต่ในวันแรก ๆ อาจปกติทั้งหมดได้',
'ยืนยัน: <b>HSV PCR ใน CSF</b> ถ้าลบแต่ยังสงสัยมาก ให้ตรวจซ้ำใน 3–7 วันและให้ acyclovir ต่อไประหว่างรอ',
'EEG พบ <b>periodic lateralizing discharges ที่ temporal</b> ช่วยหา nonconvulsive seizure ในเด็กที่ซึมไม่ฟื้น',
'รักษา: <b>acyclovir IV 10–15 mg/kg ทุก 8 ชม. นาน 14–21 วัน</b> ให้น้ำพอและติดตาม creatinine เพราะยาตกผลึกในไต',
'ระหว่างรอผล: ให้ <b>ceftriaxone + vancomycin คู่กับ acyclovir</b> เพราะแยกแบคทีเรียช่วงแรกได้ยาก',
'แย่ลงอีกหลังรักษาครบ (แขนขาขยับผิดปกติ พฤติกรรมเปลี่ยน): นึกถึง <b>anti-NMDAR encephalitis หลัง HSV</b>'],
opinion='เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — ตำแหน่ง parietotemporal คู่กับ RBC ใน CSF เป็นภาพคลาสสิก RBC อาจมาจาก <b>traumatic tap</b> ได้ จึงถือเป็นหลักฐานเสริม ไม่ใช่ตัวตัดสินเดี่ยว เว็บเติมช้อย E ซึ่งไม่เปลี่ยนคำตอบ',
mnemonic='<b>"HSV = Temporal + เลือด · JE = Thalamus · EV71 = ก้านสมอง"</b>',
guide='IDSA Encephalitis Guideline (2008); AAP Red Book 2024–2027 (Herpes simplex); Nelson Textbook of Pediatrics 22nd ed. (Encephalitis)',
variants=[
'ทารก 12 วันไข้ ชัก ตุ่มน้ำที่หนังศีรษะ ตับอักเสบ → <b>neonatal HSV ให้ acyclovir 20 mg/kg ทุก 8 ชม.</b>',
'เด็กได้ acyclovir วันที่ 3 creatinine ขึ้น ปัสสาวะน้อย → <b>crystal nephropathy ให้น้ำและปรับขนาดยา</b>',
'เด็ก 6 ปีซึม เดินเซ 10 วันหลังไข้หวัด MRI มีรอยขาวหลายจุดใน white matter → <b>ADEM ให้ steroid</b>',
'เด็กถูกหมากัด 2 เดือนก่อน กลัวน้ำ น้ำลายมาก สับสนเป็นพัก ๆ → <b>rabies encephalitis แยกห้องและประคับประคอง</b>'])
save(P,'data_ped','zq68A1_02')
