from _save import save,mkap
K=lambda n:'MDCU65|RoA|'+n
P={}
P[K('x27')]=dict(
interp='เด็กหญิง 10 ปี <b>ผื่นที่แก้ม บวม และ UA protein 3+</b> = สงสัย SLE ที่มี lupus nephritis — ถามว่าควรส่งเลือดตัวไหนเป็น<b>ด่านคัดกรองแรก</b> ก่อนส่งตัวที่จำเพาะกว่า',
why='SLE สร้าง autoantibody ต่อส่วนประกอบในนิวเคลียส immune complex ไปเกาะที่ผิวหนังและ glomerulus จึงมีทั้ง<b>ผื่นที่แก้มและโปรตีนรั่วจนบวม</b> <b>ANA ไวราว 95–98%</b> ถ้าลบโอกาสเป็น SLE จะต่ำมาก จึงเหมาะเป็นตัวคัดกรอง เกณฑ์ EULAR/ACR 2019 ใช้ <b>ANA ≥1:80 เป็นด่านแรก</b> แล้วนับคะแนนให้ได้ ≥10 แต่ ANA ไม่จำเพาะ เด็กปกติก็บวกได้ เมื่อบวกจึงส่ง <b>anti-dsDNA, anti-Sm, C3, C4</b> และวัด UPCR ถ้าโปรตีนรั่วมากต้องทำ <b>renal biopsy</b> เพื่อแบ่ง class · ตรงคีย์ในไฟล์ที่ไฮไลต์ <b>"ANA"</b> จากสองช้อยคือ ANA กับ ASO',
wrong=dict(
B='ASO บอกว่า<b>เพิ่งติด group A streptococcus</b> ใช้หาสาเหตุของ PSGN ซึ่งไม่มีผื่นที่แก้ม — จะถูกถ้าเป็นเด็กชาย 7 ปี เจ็บคอ 2 สัปดาห์ก่อน ตอนนี้<b>บวม ความดันสูง ปัสสาวะสีน้ำล้างเนื้อ C3 ต่ำ</b>',
C='Rheumatoid factor ใช้<b>แบ่งชนิดและดูพยากรณ์ของ JIA</b> ไม่ใช่ตัวคัดกรอง และบวกในโรคอื่นได้ — จะถูกถ้าเป็นเด็กหญิง 13 ปี <b>ข้อนิ้วมือบวมสองข้างรวม 8 ข้อ</b> นาน 3 เดือน ข้อฝืดตอนเช้า',
D='HLA-B27 สัมพันธ์กับ <b>enthesitis-related arthritis</b> ซึ่งเด่นที่ข้อ ไม่ใช่ที่ไต — จะถูกถ้าเป็นเด็กชาย 12 ปี <b>เจ็บส้นเท้า ปวดหลังล่างตอนเช้า</b> ข้อเข่าบวมข้างเดียว และลุงเป็น ankylosing spondylitis',
E='ANCA ใช้เมื่อสงสัย <b>small vessel vasculitis</b> เช่น GPA ซึ่งเด่นที่จมูก ปอด และไต — จะถูกถ้าเป็นวัยรุ่น 15 ปี <b>ไซนัสอักเสบเรื้อรัง ไอเป็นเลือด creatinine ขึ้นเร็ว</b> และ UA มี RBC cast'),
trap='เห็น<b>บวมกับ protein ใน UA</b> แล้วคิดถึง PSGN จึงเลือก ASO — ให้มองหาอาการนอกไต ผื่นที่แก้มในเด็กหญิงใกล้วัยรุ่น <b>ชี้ SLE</b> ส่วน PSGN เด่นที่ hematuria และความดันสูงหลังติดเชื้อที่คอหรือผิวหนัง',
summary=[
'<b>ANA = คัดกรอง (ไวมาก) · anti-dsDNA และ anti-Sm = ยืนยัน (จำเพาะ)</b> ANA บวกอย่างเดียวยังวินิจฉัย SLE ไม่ได้',
'EULAR/ACR 2019: <b>ANA ≥1:80 + คะแนนรวม ≥10</b> โดย renal biopsy class III หรือ IV ได้ 10 คะแนนทันที',
'Malar rash ของ SLE: แดงที่แก้มและสันจมูก <b>เว้นร่องแก้ม (nasolabial fold)</b> แพ้แสง ต่างจาก seborrheic dermatitis',
'ติดตามความแรงของโรคด้วย <b>anti-dsDNA ที่สูงขึ้น และ C3, C4 ที่ต่ำลง</b> พร้อม UPCR และ urine sediment ทุกครั้งที่นัด',
'Renal biopsy เมื่อ <b>UPCR ≥0.5 mg/mg</b> มี active sediment หรือ GFR ลดโดยไม่มีสาเหตุอื่น เพราะ class กำหนดการรักษา',
'Class III/IV: <b>steroid + mycophenolate หรือ cyclophosphamide</b> และให้ hydroxychloroquine ทุกคนถ้าไม่มีข้อห้าม',
'C3 ต่ำใน PSGN <b>กลับปกติใน 6–8 สัปดาห์</b> ถ้าต่ำนานกว่า 12 สัปดาห์ให้คิดถึง SLE หรือ C3 glomerulopathy'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์ในไฟล์ และตรงกับเกณฑ์ EULAR/ACR 2019 ที่ใช้ ANA เป็นด่านแรก ในทางปฏิบัติมักส่ง <b>anti-dsDNA, C3, C4 ไปพร้อมกัน</b>เลย ช้อย C–E เว็บเติมจากโรคที่ต้องแยก',
mnemonic='<b>"ANA กรอง · dsDNA/Sm ยืนยัน · C3 C4 ตาม · biopsy แบ่ง class"</b>',
guide='EULAR/ACR Classification Criteria for SLE (2019); KDIGO Clinical Practice Guideline for Lupus Nephritis (2024); Nelson Textbook of Pediatrics 22nd ed. (Systemic Lupus Erythematosus)',
variants=[
'เด็กหญิง 13 ปี ANA 1:640 ผื่นแก้ม UPCR 2.5 creatinine เริ่มขึ้น → <b>renal biopsy เพื่อแบ่ง class ก่อนเลือกยา</b>',
'เด็กหญิง 9 ปีสบายดี ตรวจสุขภาพพบ ANA 1:80 โดย UA และ CBC ปกติ → <b>ไม่ใช่ SLE ไม่ต้องรักษา</b>',
'ทารกแรกเกิดหัวใจเต้น 55 ครั้ง/นาที แม่เป็น SLE → <b>neonatal lupus ส่ง anti-Ro/SSA และ anti-La ของแม่</b>',
'เด็กหญิง 12 ปีเป็น SLE ไข้ ซีด Coombs บวก plt 40,000 → <b>เม็ดเลือดถูกทำลายจาก SLE และต้องหาการติดเชื้อ</b>'])
P[K('x28')]=dict(
interp='เด็ก 1 ปี <b>continuous murmur ที่ left upper parasternal border</b> = patent ductus arteriosus (PDA) — ถามว่าตรวจร่างกายจะพบอะไรร่วมด้วยจาก<b>เลือดที่ไหลออกจาก aorta ตลอดเวลา</b>',
why='Ductus ที่ไม่ปิดต่อ aorta กับ pulmonary artery ความดันใน aorta สูงกว่า<b>ทั้ง systole และ diastole</b> เลือดจึงไหลลัดตลอดจังหวะ เกิดเสียงต่อเนื่องที่ใต้ไหปลาร้าซ้าย ช่วง diastole เลือดหนีจาก aorta ไปปอด <b>diastolic BP จึงต่ำและ pulse pressure กว้าง</b> คลำได้ชีพจรแรงกระแทก (bounding) แม้ที่ฝ่ามือ เลือดกลับหัวใจซ้ายมากทำให้ <b>LA และ LV โต</b> รูใหญ่จะเหนื่อยง่าย ดูดนมช้า น้ำหนักไม่ขึ้น ยืนยันด้วย <b>echocardiogram</b> · ตรงคีย์ในไฟล์ที่ไฮไลต์ <b>"Bounding pulse"</b> เว็บเปลี่ยนช้อย suprasternal thrill เพราะพบใน PDA ได้บ้าง',
wrong=dict(
A='Wide fixed split S2 เกิดเมื่อ<b>RV รับเลือดมากเท่ากันทั้งหายใจเข้าและออก</b> — จะถูกถ้าเป็นเด็ก 4 ปีสบายดี มี <b>systolic ejection murmur ที่ LUPSB</b> กับ mid-diastolic rumble ที่ LLPSB (ASD secundum)',
B='Radiofemoral delay คือชีพจรขา<b>มาช้ากว่าแขน</b> เพราะเลือดอ้อมทาง collateral — จะถูกถ้าเป็นเด็กชาย 11 ปี<b>ความดันแขนสูง ปวดน่องเวลาวิ่ง</b> ยังคลำ femoral ได้แต่มาช้า (coarctation)',
D='Ejection click เกิดจาก<b>ลิ้น semilunar ที่ตีบเปิดกระแทก</b> เสียงฟู่จะอยู่เฉพาะ systole — จะถูกถ้าเป็นเด็ก 5 ปีมี <b>systolic ejection murmur ที่ LUPSB</b> และ click ที่เบาลงเมื่อหายใจเข้า (valvular PS)',
E='Weak femoral pulse แปลว่า<b>เลือดไปขาน้อย</b> ตรงข้ามกับ PDA ที่แรงทุกแขนขา — จะถูกถ้าเป็นทารก 10 วัน <b>ซึม ตัวเย็น คลำ femoral แทบไม่ได้</b> หลัง ductus ปิด (critical coarctation)'),
trap='จำได้แค่ว่า<b>เสียงอยู่ที่ LUPSB</b> แล้วเลือก fixed split ของ ASD หรือ click ของ PS — คำตัดสินคือ <b>continuous</b> สองโรคนั้นเป็นเสียงช่วง systole ส่วนเสียงต่อเนื่องที่หายเมื่อนอนราบคือ venous hum',
summary=[
'<b>PDA: continuous machinery murmur ใต้ไหปลาร้าซ้าย + bounding pulse + pulse pressure กว้าง</b> และหัวใจซ้ายโต',
'แยก venous hum: ฟังชัดตอนนั่ง <b>หายเมื่อนอนราบ หันคอ หรือกดหลอดเลือดดำที่คอ</b> และชีพจรปกติ ไม่ต้องรักษา',
'Bounding pulse พบใน <b>PDA, AR, AV malformation, truncus arteriosus</b> และภาวะ high output เช่น thyrotoxicosis',
'พบบ่อยใน <b>ทารกคลอดก่อนกำหนด congenital rubella</b> และเด็กที่เกิดในพื้นที่สูง หญิงเป็นมากกว่าชายราว 2 เท่า',
'ในทารกครบกำหนด ductus ปิดหน้าที่ใน <b>ราว 10–15 ชั่วโมง</b> ถ้ายังเปิดหลัง 3 เดือน โอกาสปิดเองจะน้อยลงมาก',
'เด็กที่ได้ยินเสียงฟู่หรือหัวใจซ้ายโต: <b>ปิดด้วย device ผ่านสายสวน</b> เป็นวิธีหลัก ผ่าตัดเมื่อรูปร่างไม่เหมาะ',
'<b>Indomethacin, ibuprofen, paracetamol</b> ได้ผลเฉพาะทารกคลอดก่อนกำหนด ไม่ช่วยเด็กครบกำหนดหรืออายุ 1 ปี'],
opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ตรงคีย์ในไฟล์ และเป็นผลโดยตรงของเลือดที่ไหลออกจาก aorta ช่วง diastole ข้อสังเกตคือ <b>PDA รูเล็กชีพจรอาจปกติ</b> แต่ในช้อยทั้งหมดไม่มีข้ออื่นที่เข้ากับเสียงต่อเนื่อง',
mnemonic='<b>"PDA: เสียงต่อเนื่อง ชีพจรกระแทก · ASD: S2 แยกคงที่ · CoA: ชีพจรขาเบา"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Patent Ductus Arteriosus); Park\'s Pediatric Cardiology for Practitioners 7th ed. (2021)',
variants=[
'ทารก GA 27 สัปดาห์ อายุ 5 วัน ต้องเพิ่มเครื่องช่วยหายใจ ชีพจรแรง → <b>echo หา PDA ที่มีผลต่อการไหลเวียน</b>',
'เด็ก 4 ปีเสียงต่อเนื่องใต้ไหปลาร้าขวา หายไปเมื่อนอนราบ ชีพจรปกติ → <b>venous hum ให้ความมั่นใจผู้ปกครอง</b>',
'วัยรุ่น PDA ใหญ่ไม่ได้รักษา นิ้วเท้าเขียวปุ้มแต่นิ้วมือปกติ → <b>Eisenmenger ห้ามปิด ductus</b> ส่งต่อทีมหัวใจ',
'ทารก 3 เดือน ต้อกระจก หูหนวก และเสียงฟู่ต่อเนื่อง → <b>congenital rubella syndrome</b> ส่ง rubella IgM'])
P[K('x29')]=dict(
interp='ไข้สูง 5 วัน WBC ต่ำ เกล็ดเลือด 60,000 <b>Hct เพิ่มจาก 34 เป็น 42% มี petechiae และน้ำในช่องปอดขวา</b> — ถามการวินิจฉัยที่อธิบายทั้ง<b>เลือดออกและพลาสมารั่ว</b>',
why='หัวใจของ DHF คือ<b>พลาสมารั่วออกนอกหลอดเลือด</b> จาก NS1 และ cytokine ที่ทำให้ผนังหลอดเลือดฝอยรั่วชั่วคราว WHO 2011 ต้องครบ 4 ข้อ คือ <b>ไข้ 2–7 วัน · มีเลือดออก · plt ≤100,000 · หลักฐานพลาสมารั่ว</b> (Hct เพิ่ม ≥20% หรือมีน้ำในช่องปอดหรือช่องท้อง) โจทย์ Hct เพิ่ม (42−34)/34 = <b>ราว 24%</b> และมี pleural effusion จึงครบ petechiae ที่ขึ้นเองโดยไม่ช็อกจัดเป็น <b>grade II</b> วันที่ 5 คือช่วงไข้จะลง ต้องเฝ้าช็อก 24–48 ชั่วโมง · ตรงคีย์ในไฟล์ที่ไฮไลต์ <b>"Dengue hemorrhagic fever"</b> ต้นฉบับมีแค่ Hct 40% เว็บเติมหลักฐานรั่วให้ครบ',
wrong=dict(
A='Measles ทำให้ WBC ต่ำได้ แต่มี<b>ไอ น้ำมูก ตาแดง Koplik spots</b> และ Hct ไม่ขึ้น — จะถูกถ้าเป็นเด็ก 2 ปีไม่ได้ MMR ไข้ 4 วัน ตาแดง ไอมาก <b>ผื่นเริ่มที่ไรผมแล้วลามลง</b>',
B='Kawasaki มีไข้ ≥5 วันได้ แต่ <b>WBC และเกล็ดเลือดมักสูง</b> ในสัปดาห์ที่ 2 — จะถูกถ้าเป็นเด็ก 2 ปี<b>ตาแดงไม่มีขี้ตา ปากแดงแตก มือเท้าบวม ผื่น</b> คอโตข้างเดียว 2 cm',
D='Typhoid มีไข้สูงลอยและ WBC ต่ำได้ แต่มัก<b>เกิน 1 สัปดาห์ และไม่มีพลาสมารั่ว</b> — จะถูกถ้าเป็นเด็ก 9 ปีไข้ค่อย ๆ สูงขึ้น 10 วัน ปวดท้อง ม้ามโต <b>เพาะเลือดขึ้น Salmonella Typhi</b>',
E='EBV มี atypical lymphocyte <b>มากกว่า 10% และ WBC มักสูง</b> พร้อมคออักเสบ — จะถูกถ้าเป็นวัยรุ่น 15 ปีไข้ 8 วัน <b>ทอนซิลมีฝ้าขาว ต่อมหลังคอโต ม้ามโต</b> atypical lymphocyte 25%'),
trap='เห็น <b>atypical lymphocyte</b> แล้วเลือก infectious mononucleosis หรือเห็นไข้ 5 วันแล้วเลือก Kawasaki — ให้ดู<b>ทิศทางของ Hct กับเกล็ดเลือด</b>ก่อน Hct ขึ้นพร้อม plt ตกคือพลาสมารั่ว ซึ่งโรคอื่นในช้อยไม่มี',
summary=[
'DHF ครบ 4 ข้อ: <b>ไข้ 2–7 วัน + เลือดออก + plt ≤100,000 + พลาสมารั่ว</b> ถ้าไม่มีการรั่วเรียก dengue fever',
'หลักฐานรั่ว: <b>Hct เพิ่ม ≥20% จากค่าเดิม pleural effusion, ascites</b> หรือ albumin ต่ำ (US ไวกว่า X-ray)',
'Grade: <b>I tourniquet บวก · II เลือดออกเอง · III pulse pressure ≤20 หรือความดันต่ำ · IV วัด BP ไม่ได้</b>',
'เลือดเปลี่ยนตามลำดับ: <b>WBC ≤5,000 → plt ≤100,000 → Hct ขึ้น</b> เมื่อ WBC ต่ำ ไข้มักจะลงภายในราว 24 ชั่วโมง',
'ช่วงวิกฤต 24–48 ชม.: ให้ <b>isotonic crystalloid เท่าที่จำเป็น</b> รวมราว maintenance + 5% deficit แล้วปรับตาม Hct และปัสสาวะ',
'ยืนยัน: <b>NS1 หรือ PCR ในวันที่ 1–5</b> และ IgM หลังวันที่ 5; NS1 ลบไม่ตัดโรค โดยเฉพาะ secondary infection',
'ลดไข้ด้วย <b>paracetamol เท่านั้น</b> ห้าม aspirin, ibuprofen และไม่ให้เกล็ดเลือดเพื่อป้องกันเมื่อไม่มีเลือดออก'],
opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ตรงคีย์และครบเกณฑ์ WHO 2011 ถ้าใช้ WHO 2009 จะเรียก <b>dengue with warning signs</b> และเป็น severe เมื่อช็อก หายใจลำบากจากน้ำ เลือดออกหนัก หรืออวัยวะล้มเหลว',
mnemonic='<b>"ไข้ · เลือดออก · เกล็ดต่ำ · รั่ว ครบ 4 = DHF"</b>',
guide='WHO SEARO Comprehensive Guidelines for Prevention and Control of Dengue and DHF (2011); WHO Dengue Guidelines (2009); Nelson Textbook of Pediatrics 22nd ed. (Dengue)',
variants=[
'เด็กไข้ลงวันที่ 5 มือเท้าเย็น BP 90/75 Hct 48% → <b>DHF grade III ให้ isotonic crystalloid 10 mL/kg ใน 1 ชม.</b>',
'เด็กไข้ 3 วัน WBC 2,800 plt 120,000 Hct คงที่ กินได้ → <b>dengue fever นัดตรวจ CBC ทุกวันและบอก warning signs</b>',
'เด็ก DHF ได้น้ำแล้วยังช็อก Hct ลดจาก 46 เหลือ 32% → <b>เลือดออกภายใน ให้เลือดทดแทนโดยเร็ว</b>',
'เด็ก DHF ไข้ลง 48 ชม. อยากกินข้าว ปัสสาวะมาก Hct ลด → <b>ระยะฟื้นตัว หยุดน้ำเกลือเพื่อกันน้ำเกิน</b>'])
P[K('x30')]=dict(
interp='เด็กชาย<b>ส่วนสูง P3 น้ำหนัก P10 ตาบวม ผิวแห้ง ซึม</b> = ตัวเตี้ยเด่นกว่าผอม ร่วมกับอาการเผาผลาญช้า นึกถึง <b>acquired hypothyroidism</b> — ถามการตรวจที่ควรส่ง',
why='Thyroid hormone กระตุ้นทั้ง growth plate และการหลั่ง GH เมื่อขาด <b>ความสูงจะช้าลงก่อนและมากกว่าน้ำหนัก</b> เด็กจึงเตี้ยแต่ไม่ผอม ต่างจากขาดอาหารที่น้ำหนักตกก่อน สาร glycosaminoglycan สะสมใต้ผิวหนังดึงน้ำทำให้<b>หน้าและเปลือกตาบวม</b> ผิวแห้ง ท้องผูก ขี้หนาว เรียนช้าลง ส่ง <b>TSH + free T4</b>: TSH สูงกับ FT4 ต่ำคือ primary สาเหตุที่พบบ่อยสุดคือ <b>Hashimoto</b> จึงตรวจ anti-TPO ต่อ ถ้า FT4 ต่ำแต่ TSH ไม่สูงให้คิดถึง pituitary · ตรงคีย์ในไฟล์ที่ไฮไลต์ <b>"Thyroid function"</b> จากสองช้อยคือ Thyroid function กับ LH',
wrong=dict(
B='LH ใช้ประเมิน<b>แกน puberty</b> ไม่อธิบายตาบวมและผิวแห้ง — จะถูกถ้าเป็นเด็กชาย 7 ปี <b>อัณฑะโต 5 mL มีขนหัวหน่าว สูงเร็วขึ้น</b> 9 cm/ปี และ bone age ล้ำอายุ (central precocious puberty)',
C='17-OHP ใช้คัดกรอง <b>21-hydroxylase deficiency</b> ซึ่งเด็กจะโตเร็วในช่วงแรก ไม่ใช่เตี้ยและซึม — จะถูกถ้าเป็นทารกเพศกำกวม 10 วัน <b>อาเจียน Na 122 K 7.0</b> น้ำหนักลด',
D='Urine catecholamines ใช้หา <b>neuroblastoma หรือ pheochromocytoma</b> — จะถูกถ้าเป็นเด็ก 2 ปีมี<b>ก้อนในท้องข้ามแนวกลาง รอบตาช้ำ</b> ปวดกระดูก และซีด ตรวจ VMA กับ HVA',
E='Prolactin สูงจาก <b>prolactinoma หรือยาต้าน dopamine</b> และอาจสูงเล็กน้อยใน hypothyroid จึงไม่ใช่ตัวแรก — จะถูกถ้าเป็นวัยรุ่นหญิง 16 ปี <b>ประจำเดือนขาด 6 เดือนและมีน้ำนมไหล</b>'),
trap='เห็น<b>ตาบวม</b>แล้วคิดถึงแต่โรคไต หรือเห็นตัวเตี้ยแล้วส่งฮอร์โมนเพศ — ดูกราฟก่อน <b>สูงตกมากกว่าน้ำหนักแปลว่าเป็นโรคต่อมไร้ท่อ</b> แล้วผิวแห้งกับซึมจะพาไปที่ thyroid ในทางปฏิบัติส่ง UA คู่กันได้',
summary=[
'<b>เตี้ยแต่ไม่ผอม = ต่อมไร้ท่อ</b> (hypothyroid, GH deficiency, Cushing) · ผอมก่อนเตี้ย = ขาดอาหารหรือโรคเรื้อรัง',
'Primary: <b>TSH สูง FT4 ต่ำ</b> · subclinical: TSH สูง FT4 ปกติ · central: <b>FT4 ต่ำ TSH ต่ำหรือปกติ</b>',
'อาการในเด็ก: <b>โตช้า ท้องผูก ขี้หนาว ผิวแห้ง หน้าบวม DTR คลายช้า</b> ชีพจรช้า และ bone age ล่าช้า',
'สาเหตุ: <b>Hashimoto พบมากสุดหลัง 6 ปี</b> รองลงมาคือขาด iodine ยา amiodarone, lithium และการฉายแสงที่คอ',
'ต้องคัดกรองในเด็ก <b>Down syndrome, Turner syndrome, T1DM และ celiac disease</b> เพราะเป็นร่วมบ่อย',
'Levothyroxine ในวัยเรียนราว <b>2–5 mcg/kg/วัน</b> (ยิ่งเล็กยิ่งใช้มาก) กินตอนท้องว่าง แยกจากธาตุเหล็กและแคลเซียม',
'Congenital hypothyroid ต้องเริ่มยา <b>10–15 mcg/kg/วัน ภายใน 2 สัปดาห์แรก</b> เพื่อรักษา IQ จึงต้องคัดกรองทุกคน'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์ในไฟล์ และเป็นช้อยเดียวที่อธิบายได้ทั้งความเตี้ย ตาบวม ผิวแห้ง และซึม ไฟล์ไม่ได้ให้อายุ แต่<b>ไม่เปลี่ยนคำตอบ</b> ช้อย C–E เว็บเติมเอง',
mnemonic='<b>"เตี้ย บวม แห้ง ช้า ท้องผูก = TSH + FT4"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Hypothyroidism); AAP Clinical Report: Congenital Hypothyroidism — Screening and Management (2023)',
variants=[
'เด็กหญิง 12 ปีเตี้ย FT4 ต่ำ TSH ปกติ ปวดศีรษะ ลานสายตาแคบ → <b>MRI pituitary หา craniopharyngioma</b>',
'เด็กหญิงเตี้ย คอมีแผ่นหนัง (webbed neck) เต้านมไม่ขึ้นตอน 13 ปี → <b>karyotype หา Turner syndrome</b>',
'เด็ก Down syndrome 5 ปีสบายดี โตตามเกณฑ์ ไม่มีอาการ → <b>ตรวจ TSH ทุกปี</b> เพราะเสี่ยง hypothyroid ตลอดชีวิต',
'เด็กได้ levothyroxine 6 สัปดาห์ TSH ยังสูง กินยาพร้อมธาตุเหล็ก → <b>แยกเวลายาห่าง 4 ชั่วโมงก่อนเพิ่มขนาด</b>'])
save(P,'data_ped','zq65A3_01')
