from _save import save,mkap
K=lambda n:'MDCU67|RoD|'+n
P={}
P[K('R5')]=dict(
interp='เด็ก 5 ปีท้องเสียหนัก <b>ให้น้ำพอแล้วปัสสาวะยังน้อย FENa 3.5% และพบ muddy brown granular cast</b> = ไตเสียที่ท่อไตแล้ว ไม่ใช่แค่ขาดน้ำ — ถามการวินิจฉัย',
why='ขาดน้ำนานทำให้เลือดไปไตน้อย ช่วงแรกท่อไตยังดีจึงเก็บ Na ได้ (<b>FENa &lt;1%</b>) และดีขึ้นเมื่อได้น้ำ แต่เมื่อขาดเลือดนาน เซลล์ท่อไตที่ใช้พลังงานมากตาย ดูด Na กลับไม่ได้ <b>FENa จึง &gt;2%</b> ปัสสาวะไม่เข้มข้น (sp.gr. ราว 1.010) เซลล์ที่หลุดรวมกับโปรตีนเป็น<b>muddy brown cast</b> และอุดท่อไตจนปัสสาวะน้อยต่อแม้ให้น้ำพอ ค่า BUN/Cr = 25 ดูเหมือน prerenal แต่น้ำหนักน้อยกว่า FENa และ cast · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์ A <b>"acute tubular necrosis"</b> เว็บลด RBC จาก 20–30 เป็น 5–10 และเติม cast',
wrong=dict(
B='AGN มี <b>RBC cast, dysmorphic RBC, บวมและความดันสูง</b> และ FENa มักต่ำเพราะท่อไตยังดี — จะถูกถ้าเป็นเด็ก 7 ปีหลังเจ็บคอ 2 สัปดาห์ หน้าบวม <b>ปัสสาวะสีโคล่า BP 140/95 C3 ต่ำ</b>',
C='Prerenal คือระยะก่อนท่อไตเสีย <b>FENa &lt;1% urine osm &gt;500 และปัสสาวะออกหลังได้น้ำ</b> — จะถูกถ้าเป็นเด็กท้องเสีย 2 วัน BUN 40 Cr 0.9 <b>FENa 0.4%</b> ปัสสาวะออกดีหลังได้ NSS bolus',
D='Nephrotic syndrome ต้องมี<b>protein 3–4+ albumin ต่ำ บวม</b> แต่เด็กคนนี้โปรตีนแค่ 1+ — จะถูกถ้าเป็นเด็ก 4 ปีหนังตาบวมตอนเช้า <b>protein 4+ albumin 1.8 cholesterol สูง</b> Cr ปกติ',
E='PUV เป็นการอุดกั้นที่เจอ<b>ตั้งแต่ก่อนคลอดหรือวัยทารก</b> ปัสสาวะไม่พุ่ง กระเพาะปัสสาวะโต — จะถูกถ้าเป็นทารกชาย 2 สัปดาห์<b>ปัสสาวะเป็นหยด</b> US พบไตบวมน้ำสองข้างและกระเพาะปัสสาวะผนังหนา'),
trap='เห็นท้องเสียและขาดน้ำแล้วตอบ prerenal ทันที — ตัวตัดสินคือ<b>หลังให้น้ำพอแล้วปัสสาวะออกหรือไม่</b> ร่วมกับ FENa และตะกอน และระวังว่า <b>FENa แปลไม่ได้ถ้าได้ diuretic มาก่อน</b> ให้ใช้ FEurea แทน',
summary=[
'FENa = (U-Na × P-Cr)/(P-Na × U-Cr) × 100: <b>&lt;1% prerenal · &gt;2% ATN</b> ส่วนทารกแรกเกิดใช้เกณฑ์สูงกว่านี้',
'ตัวช่วยอื่น: <b>prerenal urine Na &lt;20, osm &gt;500, sp.gr. &gt;1.020 · ATN urine Na &gt;40, osm &lt;350, sp.gr. ราว 1.010</b>',
'ตะกอน: <b>hyaline cast = prerenal · muddy brown = ATN · RBC cast = GN · WBC cast = pyelonephritis หรือ AIN</b>',
'สาเหตุ ATN: <b>ขาดเลือดนาน, sepsis, aminoglycoside, amphotericin, สารทึบรังสี, myoglobin หรือ hemoglobin</b>',
'น้ำใน ATN ที่ปริมาตรพอแล้ว: <b>insensible loss (ราว 400 mL/m²/วัน) + ปัสสาวะ + ที่เสียทางอื่น</b> ห้ามเติมน้ำจนเกิน',
'ข้อบ่งชี้ dialysis: <b>K สูงดื้อยา, acidosis รุนแรง, น้ำเกินดื้อ diuretic, uremic encephalopathy/pericarditis</b>',
'ช่วงฟื้นมี <b>polyuria</b> เสีย Na, K และน้ำมาก ต้องตรวจเกลือแร่ถี่และเติมให้ทัน ส่วนใหญ่ไตฟื้นใน 1–3 สัปดาห์'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — FENa 3.5% ในคนขาดน้ำบอกว่าท่อไตเสีย ต้นฉบับมี RBC 20–30/HPF ซึ่งชวนคิดถึง AGN แต่ไม่มีบวมหรือความดันสูง เว็บจึงลด RBC และเติม <b>muddy brown cast</b> ให้ชัด',
mnemonic='<b>"Prerenal: FENa &lt;1 ให้น้ำแล้วฉี่ · ATN: FENa >2 โคลนน้ำตาล ให้น้ำแล้วไม่ฉี่"</b>',
guide='KDIGO Clinical Practice Guideline for Acute Kidney Injury (2012); Nelson Textbook of Pediatrics 22nd ed. (Acute kidney injury)',
variants=[
'เด็ก ATN ปัสสาวะน้อย K 7.0 QRS กว้าง ให้อะไรก่อน → <b>IV calcium gluconate</b> แล้วจึงให้ยาไล่ K เข้าเซลล์',
'เด็กได้ furosemide แล้ว FENa 3% แต่ FEurea 25% และยังขาดน้ำ → <b>ยังเข้ากับ prerenal ให้น้ำทดแทน</b>',
'เด็กได้ gentamicin 8 วัน Cr ขึ้นช้า ๆ ปัสสาวะยังออกดี → <b>nonoliguric ATN จาก aminoglycoside หยุดยา</b>',
'เด็กถูกรถทับขา ปัสสาวะสีน้ำตาล dipstick blood 3+ แต่ไม่พบ RBC → <b>rhabdomyolysis ให้น้ำมากและตรวจ CK</b>'])
P[K('R6')]=dict(
interp='เด็กชาย 4 ปี<b>บวมเฉียบพลัน ปัสสาวะสีน้ำล้างเนื้อ BP 130/90 และมีรอยแผล impetigo ที่ขา</b> = PSGN หลังติดเชื้อผิวหนัง — ถาม<b>การตรวจที่ช่วยยืนยัน</b>',
why='PSGN คือ immune complex จาก nephritogenic GAS ไปติดที่ glomerulus เกิด<b>3–6 สัปดาห์หลังติดเชื้อผิวหนัง</b> (1–2 สัปดาห์หลังคออักเสบ) การยืนยันต้องมีสองส่วน คือ <b>C3 ต่ำ</b> จาก complement ถูกใช้ทาง alternative pathway และ<b>หลักฐานการติดเชื้อ GAS</b> ซึ่งหลังติดเชื้อผิวหนัง ASO มักไม่ขึ้นเพราะไขมันที่ผิวจับ streptolysin O ไว้ จึงเลือก <b>anti-DNase B</b> แทน ควรส่ง UA ดู RBC cast, BUN, Cr และเกลือแร่พร้อมกัน · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์ A <b>"C3, antiDNAse B"</b> ต้นฉบับมีช้อยเดียว เว็บแต่ง B–E',
wrong=dict(
B='ANCA และ anti-GBM ใช้หา <b>vasculitis และ Goodpasture</b> ซึ่ง C3 ปกติและไตทรุดเร็ว — จะถูกถ้าเป็นวัยรุ่น 15 ปี<b>ไอเป็นเลือด</b> ปัสสาวะแดง Cr ขึ้นจาก 0.8 เป็น 4 ในสองสัปดาห์',
C='ไวรัสตับอักเสบทำให้ <b>membranous หรือ MPGN</b> ซึ่งเด่นที่โปรตีนรั่ว ตรวจแค่นี้ไม่ยืนยัน PSGN — จะถูกถ้าเป็นเด็ก 8 ปี<b>แม่เป็นพาหะ HBV</b> protein 4+ albumin ต่ำ ตับโต สงสัย membranous',
D='IgA ในเลือด<b>สูงได้แค่บางรายของ IgA nephropathy</b> และ IgE เกี่ยวกับภูมิแพ้ — <b>ไม่มีสถานการณ์ใดที่ชุดนี้ยืนยัน acute GN</b> เพราะ IgA nephropathy ต้องดู IgA จากชิ้นเนื้อไต',
E='Biopsy ไม่จำเป็นเมื่ออาการตรงแบบเพราะ<b>PSGN หายเองได้</b> — จะถูกถ้าเป็นเด็ก GN ที่ <b>Cr เพิ่มเท่าตัวในไม่กี่วัน</b> ปัสสาวะไม่ออก สงสัย crescentic GN ซึ่งต้องรีบได้ pulse steroid'),
trap='จำว่า PSGN ต้องส่ง <b>ASO</b> แล้วตัดช้อยที่เขียน anti-DNase B ทิ้ง — ให้ดูแหล่งติดเชื้อก่อน: <b>คอ = ASO ขึ้นดี · ผิวหนัง = anti-DNase B</b> และ ASO ปกติในเด็กที่มีแผลไม่ได้ตัด PSGN',
summary=[
'C3 ใน PSGN <b>ต่ำราว 90% และกลับปกติภายใน 6–8 สัปดาห์</b> ส่วน C4 มักปกติ จึงช่วยแยกจาก lupus ซึ่งต่ำทั้งคู่',
'GN ที่ C3 ต่ำ: <b>PSGN, lupus nephritis, C3 glomerulopathy/MPGN, IE, shunt nephritis</b>; C3 ปกติ: IgAN, HSP, ANCA',
'ความดันสูงใน PSGN เกิดจาก<b>เก็บเกลือและน้ำ</b> รักษาด้วยจำกัดน้ำ เกลือ และ <b>furosemide 1 mg/kg</b> เป็นหลัก',
'อันตรายช่วงแรก: <b>hypertensive encephalopathy, หัวใจวายหรือปอดบวมน้ำ, K สูง</b> จึงควรรับไว้วัด BP ถี่',
'Antibiotic ให้เพื่อ<b>กำจัดเชื้อและลดการแพร่</b> แต่ไม่เปลี่ยนการดำเนินโรคของไต และไม่ต้องให้ prophylaxis ระยะยาว',
'หายตามลำดับ: <b>gross hematuria 1–2 สัปดาห์ · C3 6–8 สัปดาห์ · microscopic hematuria ได้ถึง 1–2 ปี</b>',
'Biopsy เมื่อ <b>ไตทรุดเร็ว, มี nephrotic syndrome, C3 ต่ำเกิน 8–12 สัปดาห์</b> หรืออาการเข้ากับโรคทั่วร่างกาย'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — C3 ร่วมกับ anti-DNase B ตอบทั้งกลไกและหลักฐานการติดเชื้อผิวหนัง ต้นฉบับมี<b>ช้อย A ช้อยเดียว</b> ช้อยอื่นเว็บแต่งเอง จึงไม่รู้ว่าข้อสอบจริงมีตัวหลอกเช่น C3 คู่ ASO หรือไม่',
mnemonic='<b>"Skin → DNase · Throat → ASO · C3 ต่ำแล้วกลับใน 8 สัปดาห์"</b>',
guide='KDIGO Glomerular Diseases Guideline (2021); Nelson Textbook of Pediatrics 22nd ed. (Acute postinfectious glomerulonephritis)',
variants=[
'เด็ก PSGN ปวดศีรษะ ตามัว ชัก BP 170/110 → <b>hypertensive emergency ให้ยาลดความดันทาง IV</b>',
'เด็กเจ็บคอ 2 วันแล้วปัสสาวะแดงทันที C3 ปกติ เคยเป็นแบบนี้เมื่อปีก่อน → <b>IgA nephropathy</b>',
'เด็กหลังเป็น PSGN 3 เดือน C3 ยังต่ำและโปรตีนยังรั่ว → <b>renal biopsy หา C3 glomerulopathy</b>',
'เด็กหญิง 13 ปี GN ผื่นแก้ม ปวดข้อ C3 และ C4 ต่ำทั้งคู่ → <b>lupus nephritis ส่ง ANA, anti-dsDNA</b>'])
P[K('R7')]=dict(
interp='เด็กท้องเสีย อาเจียน กินไม่ได้ 3 วัน <b>ตาโหล capillary refill 4 วินาที BUN 60 Cr 2.8 แต่ US ไตและตะกอนปัสสาวะปกติ</b> = prerenal AKI — ถามสาเหตุของไตวายครั้งนี้',
why='แบ่ง AKI เป็น <b>prerenal, intrinsic, postrenal</b> แล้วตัดทีละกลุ่ม US ปกติไม่มีทางเดินปัสสาวะขยาย จึงไม่เข้ากับ postrenal ตะกอนสะอาดไม่มี cast จึงไม่สนับสนุน GN หรือ ATN เหลือเลือดไปเลี้ยงไตไม่พอจาก<b>เสียน้ำและกินไม่ได้</b> ซึ่งตาโหลและ capillary refill ช้ายืนยัน เมื่อปริมาตรลด ADH และ angiotensin ทำให้ไตดูด Na น้ำ และ urea กลับมาก <b>BUN จึงขึ้นมากกว่า Cr (60/2.8 = 21)</b> รักษาด้วย<b>เติมสารน้ำ isotonic ทันที</b> แล้วดูปัสสาวะ · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์ A <b>"severe dehydration"</b>',
wrong=dict(
B='Postrenal ต้องมี<b>ไตบวมน้ำหรือกระเพาะปัสสาวะโป่ง</b>ใน US ซึ่งไม่พบ — จะถูกถ้าเป็นเด็กชาย 1 เดือน<b>ปัสสาวะไม่พุ่ง</b> คลำกระเพาะปัสสาวะได้ US พบ hydronephrosis สองข้าง (posterior urethral valves)',
C='AGN มี<b>บวม ความดันสูง และ RBC cast</b> น้ำเกินไม่ใช่ขาดน้ำ และตะกอนต้องผิดปกติ — จะถูกถ้าเป็นเด็ก 8 ปีมีแผลหนองที่ขาเดือนก่อน <b>หน้าบวม ปัสสาวะสีชา BP 140/90</b>',
D='Renal dysplasia เป็นความผิดปกติ<b>แต่กำเนิด</b> US เห็นไตเล็ก สะท้อนเสียงสูง หรือมีถุงน้ำ — จะถูกถ้าเป็นเด็ก 3 ปีตัวเตี้ย ซีด Cr สูงมานาน <b>US พบไตเล็กทั้งสองข้าง</b>',
E='HUS มี <b>hemolytic anemia + platelet ต่ำ + AKI</b> และปัสสาวะมักมี RBC ไม่ใช่ตะกอนปกติ — จะถูกถ้าเป็นเด็ก 3 ปี<b>ถ่ายเป็นเลือด</b>นำมา 6 วัน ซีด platelet 40,000 smear มี schistocyte'),
trap='เห็น Cr สูงถึง 2.8 แล้วคิดว่าต้องเป็นโรคที่เนื้อไต — <b>ค่า Cr บอกความรุนแรง ไม่ได้บอกตำแหน่ง</b> ให้ดูปริมาตรน้ำ US และตะกอน แต่ต้อง<b>ติดตามหลังให้น้ำ</b> เพราะขาดเลือดนานกลายเป็น ATN ได้',
summary=[
'KDIGO AKI: <b>Cr เพิ่ม ≥0.3 ใน 48 ชม. หรือ ≥1.5 เท่าใน 7 วัน หรือปัสสาวะ &lt;0.5 mL/kg/ชม. นาน 6 ชม.</b>',
'Prerenal: <b>FENa &lt;1%, urine osm &gt;500, sp.gr. &gt;1.020</b> ตะกอนปกติหรือมีแค่ hyaline cast; BUN/Cr มักเกิน 20',
'ขาดน้ำรุนแรง: <b>น้ำหนักลด ≥10% ในทารก, ซึม, ตาโหล, capillary refill &gt;3 วินาที</b>, ชีพจรเบาเร็ว, ปัสสาวะน้อย',
'ช็อก: <b>isotonic crystalloid 10–20 mL/kg</b> ประเมินซ้ำทุกครั้งหลังให้ ฟังปอดและคลำตับเพื่อระวังน้ำเกิน',
'WHO แผน C รวม 100 mL/kg: <b>&lt;1 ปี 30 ใน 1 ชม. + 70 ใน 5 ชม. · ≥1 ปี 30 ใน 30 นาที + 70 ใน 2.5 ชม.</b>',
'ระหว่างฟื้น: <b>งด NSAID, ACE inhibitor, aminoglycoside</b> และยังไม่ใส่ K ในน้ำเกลือจนกว่าปัสสาวะจะออก',
'เด็กเล็กกล้ามเนื้อน้อย <b>Cr ปกติราว 0.2–0.5 mg/dL</b> ค่า 0.8 จึงอาจเป็น AKI แล้วแม้แลปไม่ขึ้นว่าผิดปกติ'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ต้นฉบับมีแค่ประวัติกับ BUN/Cr เว็บเติมอาการขาดน้ำ US และตะกอนปกติจึงตัดกลุ่มอื่นได้ Cr 2.8 สูงมากจนควรเฝ้าดู <b>ATN</b> แต่ต้นเหตุยังเป็นขาดน้ำอยู่ดี',
mnemonic='<b>"ก่อนไต = น้ำ (dehydration) · ที่ไต = ตะกอน · หลังไต = US บวม"</b>',
guide='KDIGO Clinical Practice Guideline for Acute Kidney Injury (2012); Nelson Textbook of Pediatrics 22nd ed. (Acute kidney injury; Dehydration)',
variants=[
'เด็กขาดน้ำ Cr 2.8 หลังได้น้ำ 24 ชั่วโมงปัสสาวะ 2 mL/kg/ชม. Cr เหลือ 1.0 → <b>ยืนยัน prerenal AKI</b>',
'เด็ก NS บวมมากหลังได้ furosemide ขนาดสูง มือเท้าเย็น Cr สูง → <b>prerenal จากปริมาตรในหลอดเลือดต่ำ</b>',
'เด็กท้องเสีย ไข้สูง แม่ให้ ibuprofen ทุก 6 ชม. Cr ขึ้น 3 เท่า → <b>หยุด NSAID และให้น้ำทดแทน</b>',
'เด็กหัวใจวาย ตับโต ปอดบวมน้ำ Cr ขึ้น FENa 0.5% → <b>prerenal จาก cardiac output ต่ำ ห้าม bolus น้ำมาก</b>'])
P[K('R8')]=dict(
interp='เด็กโรคปอดเรื้อรังมีปอดอักเสบ <b>euvolemic Na 120 serum osm 245 urine osm 300 urine Na 50 ไตปกติ</b> = เลือดเจือจางแต่ปัสสาวะไม่ยอมจาง — ถามสาเหตุของ hyponatremia',
why='ไล่ตามลำดับ: <b>serum osm 245 ต่ำจริง</b> ตัดค่าลวง → <b>urine osm 300</b> ทั้งที่ควร &lt;100 แปลว่า ADH ยังออกฤทธิ์ ตัดดื่มน้ำมาก → <b>euvolemic และ urine Na 50</b> ตัดขาดน้ำ เพราะคนขาดน้ำไตจะเก็บ Na ปอดอักเสบกระตุ้นให้หลั่ง ADH โดยไม่ขึ้นกับ osm น้ำที่เก็บเกินทำให้ Na เจือจาง ปริมาตรที่เพิ่มเล็กน้อยกด aldosterone และเพิ่ม natriuretic peptide <b>Na จึงออกทางปัสสาวะและไม่บวม</b> ต้องตัดไทรอยด์และ cortisol ต่ำก่อนสรุป · ตรงคีย์ในไฟล์ทั้งสองชุดที่ไฮไลต์ A <b>"SIADH"</b> เว็บเติม euvolemic กับ urine Na',
wrong=dict(
B='Pseudohyponatremia เกิดจากไขมันหรือโปรตีนในเลือดสูงมาก <b>serum osm ที่วัดได้จะปกติ</b> — จะถูกถ้าเป็นเด็ก NS ไม่มีอาการ <b>triglyceride 3,000 Na 126 แต่ serum osm 288</b>',
C='Dehydration กระตุ้น ADH ได้ แต่ไตจะ<b>เก็บ Na จน urine Na &lt;20–30</b> และ BUN มักสูง — จะถูกถ้าเป็นเด็กท้องเสีย 3 วันดื่มแต่น้ำเปล่า <b>ตาโหล ชีพจรเร็ว Na 124 urine Na 8</b>',
D='Reset osmostat ตั้งจุดสมดุลใหม่ต่ำกว่าปกติ <b>Na ต่ำเล็กน้อยคงที่ ไม่มีอาการ และยังขับปัสสาวะจางได้</b> — จะถูกถ้าเป็นเด็กพิการทางสมอง Na 128–130 มาหลายเดือน <b>ดื่มน้ำแล้ว urine osm ลงเหลือ 70</b>',
E='Primary polydipsia ดื่มน้ำเกินที่ไตขับไหว ADH ถูกกด <b>urine osm จึง &lt;100</b> และปัสสาวะมาก — จะถูกถ้าเป็นวัยรุ่นโรคจิตเวช<b>ดื่มน้ำวันละ 12 ลิตร</b> ชัก Na 118 urine osm 60'),
trap='เห็นปอดอักเสบแล้วตอบ SIADH โดยไม่ดูแลปก็ถูกข้อนี้ แต่พลาดข้ออื่น — ให้เช็กสามค่า <b>serum osm ต่ำ, urine osm &gt;100, urine Na &gt;30</b> พร้อม<b>ตรวจปริมาตรน้ำ</b> และ urine osm 300 ถือว่าสูงเกินเหมาะสมแล้ว',
summary=[
'Hyponatremia: <b>serum osm → urine osm → ปริมาตรน้ำ → urine Na</b> ไล่ตามนี้จะแยกได้เกือบทุกสาเหตุโดยไม่ต้องเดา',
'SIADH ต้องครบ: <b>serum osm &lt;275 · urine osm &gt;100 · urine Na &gt;30 · euvolemic</b> และไทรอยด์ adrenal ไตปกติ',
'มีอาการรุนแรง (ชัก ซึม): <b>3% NaCl 3–5 mL/kg</b> ซ้ำได้จนอาการหยุด มักพอเมื่อ Na เพิ่มราว 5 mEq/L',
'ไม่มีอาการรุนแรง: <b>จำกัดน้ำและรักษาปอดอักเสบ</b> ห้ามให้ hypotonic fluid เพราะน้ำอิสระจะทำให้ Na ลดลงอีก',
'NSS ใน SIADH อาจทำให้ <b>Na ลดลงได้</b> เพราะไตขับเกลือออกแต่เก็บน้ำไว้ โดยเฉพาะเมื่อ urine osm สูงกว่า NSS (308)',
'แก้ Na <b>ไม่เกิน 8–10 mEq/L ใน 24 ชม.</b> กัน osmotic demyelination และตรวจ Na ทุก 2–4 ชม. ช่วงให้ 3% NaCl',
'กลไกเสริมในโรคปอด: <b>hypoxia, hypercapnia และแรงดันบวกจากเครื่องช่วยหายใจ</b> กระตุ้น ADH ได้ จึงติดตาม Na เสมอ'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ค่า osm คู่นี้เหมือน MDCU69 RoC และแนวเดียวกับ MDCU76 RoB ที่ตอบ SIADH ต้นฉบับไม่บอกปริมาตรน้ำกับ urine Na จึงตัด dehydration ไม่ขาด เว็บเติมสองค่านี้และ<b>ช้อย E</b>',
mnemonic='<b>"SIADH = เลือดจาง ฉี่ข้น เกลือออก ตัวไม่บวมไม่แห้ง"</b>',
guide='European Clinical Practice Guideline on Hyponatraemia (2014); AAP Clinical Practice Guideline: Maintenance IV Fluids in Children (2018); Nelson Textbook of Pediatrics 22nd ed. (Hyponatremia)',
variants=[
'เด็กปอดอักเสบ Na 131 ไม่มีอาการ กินไม่ได้ ควรให้น้ำเกลือชนิดใด → <b>isotonic fluid ใน dextrose</b> และตรวจ Na ซ้ำ',
'เด็ก DKA glucose 700 Na 126 serum osm 310 → <b>hypertonic hyponatremia จากน้ำตาลสูง</b> Na จะขึ้นเมื่อแก้น้ำตาล',
'เด็ก Na 118 เรื้อรัง ได้ 3% NaCl จน Na 135 ใน 12 ชม. ต่อมาพูดไม่ชัด แขนขาอ่อนแรง → <b>osmotic demyelination</b>',
'เด็ก Na 122 euvolemic urine osm 320 อ่อนเพลีย น้ำตาลต่ำ BP ต่ำ → <b>ตรวจ cortisol ก่อนสรุป SIADH</b>'])
save(P,'data_ped','zq67D6_03')
