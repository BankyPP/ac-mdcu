from _save import save,mkap
K=lambda n:'MDCU67|RoD|'+n
P={}
P[K('R1')]=dict(
interp='เด็ก nephrotic syndrome (NS) ได้ prednisolone ระหว่างนอนโรงพยาบาล<b>ขาบวม ปวด และกดเจ็บที่น่องข้างเดียว</b> = ลิ่มเลือดในหลอดเลือดดำขา — ถามสาเหตุที่น่าจะเป็นที่สุด',
why='NS ทำให้<b>เลือดแข็งตัวง่าย</b> เพราะไตรั่ว antithrombin และ protein S ตับเร่งสร้าง fibrinogen กับ factor V, VIII และเลือดข้นเมื่อน้ำออกนอกหลอดเลือด ยิ่งนอนนิ่ง ได้ steroid ใช้ diuretic มาก หรือมีสายสวน ความเสี่ยงยิ่งเพิ่ม อาการบวมจากโรคเองจะ<b>เท่ากันสองข้างและไม่เจ็บ</b> ขาข้างเดียวที่ปวดบวมจึงต้องคิดถึง DVT ก่อน ยืนยันด้วย <b>compression duplex ultrasound</b> ส่วน Homan\'s sign ทั้งไวและจำเพาะต่ำ ใช้ตัดหรือยืนยันไม่ได้ · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์ A <b>"Deep vein thrombosis"</b> พร้อมจดว่า sign นี้เลิกใช้แล้ว',
wrong=dict(
B='Septic arthritis เจ็บ<b>ที่ข้อและขยับข้อไม่ได้</b> มีไข้ ไม่ใช่กดเจ็บที่น่อง — จะถูกถ้าเป็นเด็ก NS กำลังกำเริบ <b>ไข้ 39 °C เข่าขวาบวมร้อน งอเหยียดไม่ได้</b> เจาะข้อได้ WBC 80,000',
C='Steroid myopathy ทำให้<b>กล้ามเนื้อต้นขาและสะโพกอ่อนแรงสองข้างโดยไม่ปวด</b> และไม่บวม — จะถูกถ้าเป็นเด็กได้ prednisolone ขนาดสูงหลายเดือน <b>ลุกจากพื้นและขึ้นบันไดลำบาก</b> CK ปกติ',
D='Osteosarcoma ปวด<b>เรื้อรังรอบเข่า ปวดกลางคืน คลำก้อนแข็งได้</b> ไม่เกิดเร็วในไม่กี่วัน — จะถูกถ้าเป็นวัยรุ่น 14 ปี ปวดเหนือเข่า 2 เดือน X-ray เห็น <b>sunburst และ Codman triangle</b>',
E='Growing pains ปวด<b>สองข้างตอนเย็นหรือกลางคืน เช้าหาย</b> ตรวจขาปกติ ไม่บวม — จะถูกถ้าเป็นเด็ก 5 ปีแข็งแรง ปวดน่องสองข้างก่อนนอนเป็นบางคืน <b>นวดแล้วหาย วิ่งเล่นได้ปกติ</b>'),
trap='เด็ก NS บวมอยู่แล้วจึงคิดว่าขาบวมเป็นเรื่องธรรมดา หรือโทษผลข้างเคียงของ steroid — <b>บวมไม่เท่ากันและเจ็บ</b> คือสัญญาณลิ่มเลือด และ <b>Homan\'s sign ลบไม่ช่วยตัด DVT</b> ต้องส่ง duplex',
summary=[
'กลไกเลือดแข็งใน NS: <b>เสีย antithrombin + fibrinogen สูง + เลือดข้น + เกล็ดเลือดมากและเกาะกลุ่มง่าย</b>',
'เสี่ยงสูงขึ้นเมื่อ <b>albumin &lt;2 g/dL, อายุ ≥12 ปี, membranous nephropathy, มีสายสวน, ติดเชื้อ</b> หรือขาดน้ำ',
'ตำแหน่งอื่น: <b>renal vein</b> (ปวดเอว ปัสสาวะเป็นเลือด ไตโต), <b>cerebral sinus</b> (ปวดศีรษะ ซึม ชัก), ปอด',
'D-dimer <b>แปลผลยากใน NS</b> เพราะสูงได้จากตัวโรค เมื่ออาการชวนสงสัยให้ทำ duplex เลยโดยไม่ต้องรอผล',
'รักษา: <b>enoxaparin 1 mg/kg SC ทุก 12 ชม.</b> ปรับตาม anti-Xa 0.5–1.0 U/mL; heparin อาจดื้อเพราะ antithrombin ต่ำ',
'ระยะยา: <b>อย่างน้อย 3 เดือน</b> และมักให้ต่อจน NS สงบ เพราะช่วงที่ albumin ยังต่ำมีโอกาสเกิดลิ่มเลือดซ้ำได้',
'ป้องกัน: <b>ให้ขยับตัว เลี่ยงขาดน้ำ เลี่ยง diuretic เกิน และเลี่ยงเจาะ femoral vein</b>; ไม่ให้ยากันเลือดแข็งทุกราย'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — NS เป็นเหตุเสี่ยงชัดและอาการอยู่ข้างเดียว ต้นฉบับใช้ Homan\'s sign positive ซึ่งไม่แม่น เว็บจึงเปลี่ยนเป็น<b>ขาบวมและกดเจ็บที่น่อง</b> โดยคำตอบไม่เปลี่ยน',
mnemonic='<b>"NS: รั่ว Albumin = บวมสองข้าง · รั่ว Antithrombin = บวมข้างเดียว (DVT)"</b>',
guide='ASH Guidelines: Treatment of Pediatric Venous Thromboembolism (2018); KDIGO Glomerular Diseases Guideline (2021); Nelson Textbook of Pediatrics 22nd ed. (Nephrotic syndrome)',
variants=[
'เด็ก NS ปวดเอวซ้าย ปัสสาวะเป็นเลือด ไตซ้ายโตจาก US → <b>renal vein thrombosis ทำ Doppler</b>',
'เด็ก NS ท้องเสียแล้วปวดศีรษะ อาเจียน ชัก CT ไม่เห็นเลือดออก → <b>MR venography หา cerebral sinus thrombosis</b>',
'เด็ก NS เป็น DVT อยู่ หายใจเร็ว เจ็บอก SpO2 88% ปอดใส → <b>pulmonary embolism ทำ CT angiography</b>',
'เด็ก NS เป็น DVT ได้ heparin ขนาดสูงแต่ aPTT ไม่ขึ้น → <b>antithrombin ต่ำ</b> ตรวจระดับและติดตาม anti-Xa'])
P[K('R2')]=dict(
interp='เด็กหญิงโตช้า <b>ความดันปกติ K 2.8 HCO3 32 urine Cl สูง และ urine Ca 8 mg/kg/วัน</b> = hypokalemic metabolic alkalosis จากไตเสียเกลือ พร้อม <b>hypercalciuria</b> — ถามโรค',
why='ไล่สามขั้น: (1) <b>urine Cl สูง</b> ตัดอาเจียนออก (2) <b>ความดันปกติ</b> ตัด Liddle และ aldosterone เกิน เหลือ Bartter กับ Gitelman (3) <b>urine Ca</b> Bartter เสียการดูด NaCl ที่ thick ascending limb แรงขับที่ดูด Ca ตรงนี้หายไป Ca จึงรั่ว (ปกติ &lt;4 mg/kg/วัน) ส่วน Gitelman เสียที่ distal tubule ทำให้ <b>urine Ca ต่ำ Mg ต่ำ</b> เมื่อเสียเกลือ renin และ aldosterone จะสูง จึงขับ K และ H ออกอีก · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์ B <b>"Barter\'s syndrome"</b> ต้นฉบับให้ urine Ca 5 mg/kg/วัน ซึ่งเกินปกติเช่นกัน',
wrong=dict(
A='Gitelman เสีย NaCl cotransporter ที่ distal tubule เลือดคล้ายกัน แต่<b>urine Ca ต่ำและ Mg ในเลือดต่ำ</b> — จะถูกถ้าเป็นวัยรุ่น 15 ปีเป็นตะคริว ชามือ <b>K 2.7 Mg 1.1 urine Ca ต่ำ</b> ความดันปกติ',
C='Gastric outlet obstruction ทำให้ alkalosis จากเสียกรด แต่ไตเก็บ Cl ไว้ <b>urine Cl จึงต่ำ (&lt;20 mEq/L)</b> — จะถูกถ้าเป็นทารก 5 สัปดาห์ <b>อาเจียนพุ่งไม่มีน้ำดี</b> คลำก้อนรูปมะกอก K 3.0 Cl 85',
D='Liddle มี ENaC ทำงานเกิน ได้ K ต่ำและ alkalosis แต่<b>ความดันสูง renin และ aldosterone ต่ำ</b> — จะถูกถ้าเป็นเด็ก 12 ปี <b>BP 150/95</b> พ่อเป็นความดันสูงตั้งแต่หนุ่ม ดีขึ้นด้วย amiloride',
E='Distal RTA มี K ต่ำและ hypercalciuria ได้ แต่เป็น <b>metabolic acidosis: HCO3 ต่ำ Cl สูง</b> ตรงข้ามกัน — จะถูกถ้าเป็นเด็ก 2 ปีโตช้า <b>HCO3 14 Cl 115 urine pH 7</b> US พบ nephrocalcinosis'),
trap='เห็น K ต่ำกับ HCO3 สูงแล้วตอบ Bartter โดยไม่ดูปัสสาวะ — ต้องผ่าน <b>urine Cl</b> (ตัดอาเจียน) <b>ความดัน</b> (ตัด Liddle) และ <b>urine Ca</b> (ตัด Gitelman) ครบสามด่านจึงสรุปได้ รวมทั้งถามการใช้ diuretic',
summary=[
'Alkalosis: <b>urine Cl &lt;20 = อาเจียน/ดูดน้ำย่อย แก้ด้วย NSS · urine Cl >20–40 = ไตเสียเกลือหรือ mineralocorticoid เกิน</b>',
'Bartter เหมือนได้ <b>furosemide</b> (Ca ในปัสสาวะสูง) · Gitelman เหมือนได้ <b>thiazide</b> (Ca ในปัสสาวะต่ำ Mg ในเลือดต่ำ)',
'ยีน Bartter: <b>I NKCC2 · II ROMK · III CLC-Kb · IV barttin</b> (หูหนวกร่วม) ส่วนใหญ่ถ่ายทอดแบบ autosomal recessive',
'ชนิดก่อนคลอด: <b>polyhydramnios คลอดก่อนกำหนด ปัสสาวะมาก ขาดน้ำ</b> และ nephrocalcinosis ใน type I และ II',
'Bartter type III อาจมี <b>urine Ca ปกติ</b>จนคล้าย Gitelman ดังนั้นตรวจยีนช่วยยืนยันเมื่อผลเลือดปัสสาวะไม่ชัด',
'รักษา: <b>ให้ NaCl และ KCl เพียงพอ + NSAID เช่น indomethacin</b> ลด prostaglandin E2 เฝ้าไตและกระเพาะ',
'Gitelman รักษาด้วย <b>Mg และ K เสริม กินเค็มได้ตามต้องการ</b> ค่า Mg ต่ำที่ไม่แก้จะทำให้ K ขึ้นยาก'],
opinion='เห็นด้วยกับคีย์ B <b>ความมั่นใจสูงตามค่าในเว็บ</b> — ต้นฉบับ K 3.5, HCO3 30 ผิดปกติน้อยและไม่มี urine Cl จึงตัดอาเจียนไม่ขาด เว็บปรับ K, HCO3, urine Ca และเติม<b>ความดันกับ urine Cl</b> ให้ชัดขึ้น',
mnemonic='<b>"Bartter = Furosemide (Ca รั่ว) · Gitelman = Thiazide (Ca เก็บ Mg หาย)"</b>',
guide='ERKNet Consensus on Diagnosis and Management of Bartter Syndrome (Kidney Int 2021); Nelson Textbook of Pediatrics 22nd ed. (Bartter and Gitelman syndromes)',
variants=[
'ทารกคลอด 30 สัปดาห์ แม่น้ำคร่ำมาก ปัสสาวะมาก K 2.6 HCO3 31 urine Ca สูง → <b>antenatal Bartter syndrome</b>',
'วัยรุ่นหญิงผอม K 2.6 HCO3 34 urine Cl 8 ฟันกร่อน ต่อมน้ำลายโต → <b>แอบอาเจียน (bulimia nervosa)</b>',
'ทารก K ต่ำ alkalosis urine Cl สูง และไม่ผ่านการตรวจการได้ยิน → <b>Bartter type IV จาก barttin</b>',
'ทารก cystic fibrosis หน้าร้อน ซึม Na 125 K 2.7 HCO3 35 urine Cl ต่ำ → <b>pseudo-Bartter ให้ NaCl ทดแทน</b>'])
P[K('R3')]=dict(
interp='เด็กชายโตช้า <b>HCO3 16 Cl 110 (anion gap 10) urine pH 5.2 และมี glucosuria ทั้งที่น้ำตาลเลือดปกติ</b> = normal gap acidosis จาก proximal tubule — ถามโรค',
why='Anion gap = 136 − (110 + 16) = <b>10 ปกติ</b> จึงเป็น hyperchloremic acidosis เหลือเสีย HCO3 ทางลำไส้หรือ RTA และไม่มีท้องเสีย proximal tubule ดูดกลับ HCO3 ส่วนใหญ่ เมื่อเสียหน้าที่ HCO3 จะรั่วจนเลือดลงมาถึง<b>ระดับที่ท่อไตดูดไหว (ราว 15–18)</b> แล้ว distal tubule ที่ยังดีทำให้ <b>urine pH &lt;5.5</b> และขับ NH4 ได้ urine AG จึงเป็นลบ น้ำตาลที่รั่วร่วมด้วยชี้ <b>Fanconi syndrome</b> · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์ C <b>"proximal RTA"</b> แต่ต้นฉบับให้ Cl 95 ซึ่งได้ gap 25 ไม่เข้ากับ RTA เว็บจึงแก้เป็น 110',
wrong=dict(
A='Bartter ทำให้โตช้าและ K ต่ำเหมือนกัน แต่เป็น <b>metabolic alkalosis</b> HCO3 สูง — จะถูกถ้าเป็นเด็กชายโตช้า ปัสสาวะมาก <b>K 2.7 HCO3 32 urine Cl สูง urine Ca สูง</b> ความดันปกติ',
B='Distal RTA ขับ H ไม่ได้ <b>urine pH จึงค้าง &gt;5.5 และ urine AG เป็นบวก</b> ไม่มีน้ำตาลรั่ว — จะถูกถ้าเป็นเด็ก 2 ปีโตช้า <b>HCO3 12 urine pH 7.0</b> US พบ nephrocalcinosis',
D='DKA มี glucosuria แต่<b>น้ำตาลเลือดสูงและ anion gap กว้าง</b>จาก ketone — จะถูกถ้าเป็นเด็ก 8 ปีดื่มน้ำมาก น้ำหนักลด หายใจหอบลึก <b>glucose 450 HCO3 9 ketone บวก</b>',
E='Lactic acidosis เป็น <b>high anion gap</b> จากเลือดไปเลี้ยงไม่พอหรือโรค metabolic — จะถูกถ้าเป็นเด็ก sepsis ความดันต่ำ มือเท้าเย็น <b>HCO3 12 Cl 98 lactate 8</b> gap 26'),
trap='เห็นอาเจียนแล้วคิดว่าต้อง alkalosis หรือเห็น glucosuria แล้วตอบ DKA — เริ่มจาก<b>คำนวณ anion gap</b> เสมอ แล้วใช้ <b>urine pH</b> แยก RTA: กรดได้ (&lt;5.5) = proximal, กรดไม่ได้ = distal',
summary=[
'Normal gap acidosis: <b>urine AG (Na + K − Cl) ลบ = ท้องเสียหรือ proximal RTA · บวก = distal หรือ type 4 RTA</b>',
'เทียบ RTA: <b>type 1 K ต่ำ pH >5.5 มีนิ่ว · type 2 K ต่ำ pH &lt;5.5 เมื่อคงที่ · type 4 K สูง</b> จาก aldosterone บกพร่อง',
'Proximal RTA ช่วงเริ่มให้ bicarbonate <b>urine pH จะสูงขึ้นชั่วคราว</b> และ FEHCO3 >15% ใช้ยืนยันโรคได้',
'Fanconi: <b>glucosuria + phosphaturia + aminoaciduria + HCO3 รั่ว</b> จึงเกิด rickets และโตช้า ต้องตรวจ phosphate',
'สาเหตุ Fanconi ในเด็ก: <b>cystinosis (พบบ่อยสุดในกลุ่มพันธุกรรม), Lowe, tyrosinemia, Wilson, ifosfamide, tenofovir</b>',
'รักษา proximal: ด่างขนาดสูง <b>5–20 mEq/kg/วัน</b> เพราะรั่วตลอด ต้องให้ K เสริม; distal ใช้น้อยกว่ามาก',
'<b>Cystinosis</b>: โตช้า rickets กลัวแสงจากผลึกที่กระจกตา ตรวจ WBC cystine และรักษาด้วย cysteamine'],
opinion='เห็นด้วยกับคีย์ C <b>ความมั่นใจสูงตามค่าในเว็บ</b> — ตัวเลขต้นฉบับ (Cl 95) ให้ anion gap 25 ซึ่งไม่ใช่ RTA และไม่มี urine pH แยก proximal กับ distal เว็บแก้ Cl, K และเติม<b>urine pH กับ glucosuria</b> จึงเหลือคำตอบเดียว',
mnemonic='<b>"Proximal = Pee กรดได้ (pH &lt;5.5) + น้ำตาลรั่ว · Distal = กรดไม่ได้ + นิ่ว"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Renal tubular acidosis); Comprehensive Pediatric Nephrology (Renal tubular acidosis)',
variants=[
'เด็ก 18 เดือนโตช้า ขาโก่ง กลัวแสง ตรวจตาเห็นผลึกที่กระจกตา → <b>cystinosis ให้ cysteamine</b>',
'เด็กอุดกั้นทางเดินปัสสาวะ K 6.2 HCO3 16 anion gap ปกติ → <b>type 4 RTA จากดื้อ aldosterone</b>',
'เด็กท้องเสีย 4 วัน HCO3 14 gap ปกติ urine AG −30 ไม่มี glucosuria → <b>เสีย HCO3 ทางลำไส้</b>',
'เด็กได้ ifosfamide แล้วขาอ่อนแรง phosphate ต่ำ น้ำตาลในปัสสาวะ 3+ → <b>Fanconi syndrome จากยา</b>'])
P[K('R4')]=dict(
interp='ทารก 7 เดือน<b>ไข้ 39 °C อาเจียน ปัสสาวะจากการสวนมี WBC 20–30/HPF</b> ตรวจอื่นปกติ = febrile UTI ที่<b>กินยาไม่ได้</b> — ถาม antibiotic เริ่มต้นระหว่างรอผลเพาะเชื้อ',
why='ไข้สูงในทารกที่มี pyuria ให้ถือว่า<b>ติดเชื้อถึงเนื้อไต</b> เชื้อหลักคือ <b>E. coli</b> ตามด้วย Klebsiella และ Proteus จึงต้องใช้ยาที่คลุม gram ลบและเข้าเนื้อไตดี ปกติยากินได้ผลเท่ายาฉีด แต่ทารกที่อาเจียนได้ยาไม่ครบ จึงเริ่ม<b>ยาฉีด cephalosporin รุ่น 3</b> เช่น cefotaxime ราว 150 mg/kg/วัน แบ่งทุก 6–8 ชม. ต้องเก็บ<b>urine culture จากการสวนก่อนให้ยา</b> เมื่อไข้ลงและกินได้จึงเปลี่ยนเป็นยากินตามผลความไว การรักษาช้าเพิ่มโอกาสเกิดแผลเป็นที่ไต · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์ A <b>"cefotaxime"</b>',
wrong=dict(
B='Ciprofloxacin คลุม gram ลบได้ แต่ในเด็ก<b>เก็บไว้ใช้เมื่อเชื้อดื้อและไม่มียากินอื่น</b> อีกทั้งเด็กอาเจียนอยู่ — จะถูกถ้าเป็นเด็ก 9 ปี UTI จาก <b>Pseudomonas ที่ไวต่อ ciprofloxacin</b> กินยาได้ดี',
C='Meropenem คลุมกว้างเกินไปสำหรับ UTI จากชุมชนครั้งแรก ใช้พร่ำเพรื่อทำให้<b>เชื้อดื้อ carbapenem</b> — จะถูกถ้าเป็นทารกเคย UTI จาก <b>ESBL E. coli</b> เพิ่งออกจากโรงพยาบาล กลับมาไข้สูงและช็อก',
D='Co-trimoxazole กินไม่ได้ผลแน่นอนเพราะ<b>E. coli ดื้อสูงและเด็กอาเจียน</b> — จะถูกถ้าเป็นเด็ก 5 ปีปัสสาวะแสบ ไม่มีไข้ กินได้ เพาะเชื้อพบ E. coli ที่<b>ไวต่อ co-trimoxazole</b>',
E='Cloxacillin ใช้กับ <b>S. aureus ชนิด MSSA</b> ไม่คลุม E. coli เลย — จะถูกถ้าเป็นเด็ก 7 เดือนมี<b>ฝีและผิวหนังอักเสบที่ก้น</b> เพาะเชื้อขึ้น MSSA และมีไข้จนต้องให้ยาฉีด'),
trap='จำว่ายากินดีเท่ายาฉีดแล้วเลือกยากินทันที หรือเห็นไข้สูงแล้วกระโดดไป meropenem — ให้ดู<b>กินได้หรือไม่ ป่วยหนักแค่ไหน และเสี่ยงเชื้อดื้อหรือไม่</b> ทารกอาเจียนจากชุมชน = cephalosporin รุ่น 3 ฉีด',
summary=[
'ทารกไข้ไม่มีแหล่งชัด: <b>ตรวจปัสสาวะเสมอ</b> โดยเฉพาะเด็กหญิง &lt;1 ปี และเด็กชายไม่ขลิบ &lt;1 ปี ที่ไข้ ≥39 °C',
'เก็บปัสสาวะ: <b>สวนหรือเจาะเหนือหัวหน่าว</b> ถุงเก็บใช้ได้แค่คัดกรอง เพราะปนเปื้อนมากจนผลเพาะเชื้อเชื่อไม่ได้',
'วินิจฉัย: <b>pyuria (WBC ≥5/HPF หรือ leukocyte esterase บวก) + เชื้อ ≥10,000 CFU/mL</b> จากการสวน (AAP 2026)',
'Nitrite <b>จำเพาะสูงแต่ไวต่ำในทารก</b> เพราะปัสสาวะค้างในกระเพาะไม่นาน ผลลบจึงใช้ตัด UTI ออกไม่ได้',
'Febrile UTI รวม <b>5–7 วัน</b> เมื่อตอบสนองดี; ไข้ไม่ลงใน 48 ชม. ให้ทบทวนผลความไวและทำ US หา abscess',
'<b>Ultrasound ไตหลัง febrile UTI ครั้งแรก</b> ส่วน VCUG ทำเมื่อ US ผิดปกติหรือเป็นซ้ำ เพื่อหา vesicoureteral reflux',
'อายุ &lt;1 เดือนมีไข้: <b>ampicillin + gentamicin หรือ cefotaxime</b> เลี่ยง ceftriaxone ในทารกตัวเหลืองหรือได้ calcium IV'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ต้นฉบับไม่ได้บอกว่าอาเจียนหรือเก็บปัสสาวะอย่างไร เว็บเติมเพื่อให้มีเหตุผลใช้<b>ยาฉีด</b> ถ้าทารกดูดีและกินได้ ยากินเช่น cefixime ก็เหมาะ ตรงกับ MDCU67 RoB ที่ถามเรื่องเดียวกัน',
mnemonic='<b>"Febrile UTI: กินได้ = ยากิน · อาเจียน/toxic/เล็กมาก = Cef รุ่น 3 ฉีด"</b>',
guide='AAP Clinical Practice Guideline: Urinary Tract Infection (2026); Nelson Textbook of Pediatrics 22nd ed. (Urinary tract infections)',
variants=[
'ทารก 10 เดือน febrile UTI ดูดี ดูดนมได้ ไม่อาเจียน → <b>cephalosporin ชนิดกิน</b> และนัดติดตามใน 48 ชั่วโมง',
'ทารก 7 เดือนไข้ลงหลัง cefotaxime 2 วัน เชื้อไวต่อ cephalexin → <b>เปลี่ยนเป็นยากินจนครบระยะรักษา</b>',
'ทารก 8 เดือน febrile UTI ครั้งแรก US พบกรวยไตและท่อไตโตสองข้าง ตรวจต่อ → <b>VCUG หา reflux และ PUV</b>',
'เด็กชาย 7 เดือนไม่มีไข้ ปัสสาวะจากถุงเก็บขึ้นเชื้อสามชนิด WBC ปกติ → <b>ปนเปื้อน ไม่ต้องรักษา</b>'])
save(P,'data_ped','zq67D6_02')
