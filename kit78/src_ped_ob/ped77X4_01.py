from _save import save,mkap
K=lambda n:'MDCU77|RoX|'+n
P={}
P[K('34')]=dict(
interp='ทารกชาย 6 เดือนไข้ 39 °C ปัสสาวะมี WBC 50–100/HPF และเพาะเชื้อขึ้น E. coli = <b>febrile UTI ครั้งแรก</b> ความดันและการตรวจร่างกายปกติ — ถาม<b>ภาพถ่ายทางเดินปัสสาวะตัวแรก</b>ที่ควรส่ง',
why='เด็กเล็กที่มี febrile UTI อาจมีความผิดปกติแต่กำเนิดของไตหรือทางเดินปัสสาวะซ่อนอยู่ เช่น hydronephrosis, ureterocele หรือ posterior urethral valve (PUV) การตรวจแรกคือ <b>ultrasound ไตและกระเพาะปัสสาวะ</b> เพราะไม่มีรังสี ไม่ต้องใส่สาย และเห็นทั้งขนาดไต การอุดกั้น กับฝี AAP 2026 ให้ทำ<b>หลัง febrile UTI ครั้งแรก</b> ส่วน VCUG เก็บไว้เมื่อ <b>ultrasound ผิดปกติหรือไข้ UTI ซ้ำ</b> เพราะ reflux เกรดต่ำมักหายเอง ข้อนี้เชื้อเป็น E. coli ซึ่งพบบ่อยสุด และไม่มีลักษณะเสี่ยงอื่น จึงยังไม่ต้องทำคู่กัน · ไฟล์ไม่มีคีย์ทางการ รอยในไฟล์<b>วง A</b> และขีดเส้นใต้คำว่า "investigation"',
wrong=dict(
B='VCUG เห็น reflux และท่อปัสสาวะชัดที่สุด แต่<b>ต้องสวนปัสสาวะและได้รังสี</b> จึงไม่ใช่ตัวแรก — จะถูกถ้าเป็นทารกชายหลัง febrile UTI ที่ ultrasound พบ <b>hydronephrosis สองข้างและผนังกระเพาะปัสสาวะหนา</b> (สงสัย PUV)',
C='DMSA ใช้ดู<b>แผลเป็นที่เนื้อไต</b> ช่วงติดเชื้อใหม่จะแยกแผลเป็นถาวรกับการอักเสบไม่ได้ — จะถูกถ้าเป็นเด็ก 5 ปีเคย pyelonephritis หลายครั้ง ตอนนี้<b>หายมาแล้ว 6 เดือน</b> ความดันเริ่มสูง ต้องการหา renal scar',
D='CT urogram ได้<b>รังสีสูงและต้องฉีด contrast</b> ไม่ใช้ตรวจ UTI ทั่วไปในทารก — จะถูกถ้าเป็นวัยรุ่น 14 ปีตกจากที่สูง ปวดเอว ปัสสาวะเป็นเลือดสด สงสัย<b>ไตและท่อไตฉีกขาด</b> สัญญาณชีพคงที่',
E='ทำทั้งสองอย่างตั้งแต่แรกเป็น<b>แนวเดิม</b> ทำให้เด็กส่วนใหญ่ถูกสวนปัสสาวะโดยไม่จำเป็น — จะถูกถ้าเป็นทารกชาย 8 เดือน <b>febrile UTI ครั้งที่สอง</b> และยังไม่เคยตรวจภาพทางเดินปัสสาวะมาก่อน'),
trap='เห็นว่าเป็น<b>เด็กชายอายุน้อย</b>แล้วสั่ง ultrasound คู่กับ VCUG ทันที — ให้ถามสามเรื่องก่อน: <b>เป็นซ้ำไหม เชื้อแปลกไหม ultrasound ผิดปกติไหม</b> ถ้าไม่มีทั้งสามข้อ เริ่มที่ ultrasound อย่างเดียว',
summary=[
'Febrile UTI ครั้งแรกในเด็กเล็ก: ส่ง <b>ultrasound ไตและกระเพาะปัสสาวะ</b> ทุกราย แล้วค่อยตัดสินเรื่อง VCUG จากผล',
'ข้อบ่งชี้ VCUG: <b>ultrasound มี hydronephrosis หรือแผลเป็น, febrile UTI ซ้ำ</b> หรือสงสัยทางออกอุดกั้น',
'เวลาทำ ultrasound: ทำ<b>ภายใน 48 ชั่วโมงแรก</b>ถ้าป่วยหนักหรือไข้ไม่ลง นอกนั้นทำหลังอาการดีขึ้นได้',
'เกณฑ์เพาะเชื้อจากการสวนปัสสาวะ: <b>≥10,000 CFU/mL</b> ตาม AAP 2026 (เดิม 50,000) ร่วมกับมี pyuria',
'E. coli เป็นเชื้อราว <b>80–90%</b> ของ UTI เด็ก เชื้ออื่น เช่น Klebsiella ทำให้ระวังโครงสร้างผิดปกติมากขึ้น',
'รักษา febrile UTI <b>5–7 วัน</b> กินได้ถ้าดูดีและไม่อาเจียน ฉีดเมื่ออายุน้อยมาก ดูป่วย หรือกินยาไม่ได้',
'หลังหาย: แนะนำแม่ให้<b>พามาตรวจปัสสาวะเมื่อไข้ซ้ำภายใน 48 ชั่วโมง</b> และดูแลท้องผูกเพื่อลดการเป็นซ้ำ'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรง AAP 2026 และตรงรอยวงในไฟล์ (ไฟล์ไม่มีคีย์ทางการ) ต่างจาก MDCU77 RoD ที่เชื้อเป็น <b>Klebsiella</b> ซึ่งคีย์ชุดนั้นให้ทำ ultrasound คู่ VCUG',
mnemonic='<b>"UTI ไข้ครั้งแรก = U/S ก่อน · ซ้ำ แปลก หรือภาพผิด = เพิ่ม VCUG"</b>',
guide='AAP Clinical Practice Guideline: Urinary Tract Infection in Infants and Young Children (2026); Nelson Textbook of Pediatrics 22nd ed. (Urinary tract infections)',
variants=[
'ทารกชาย 1 เดือนปัสสาวะไม่พุ่ง คลำได้กระเพาะปัสสาวะ hydronephrosis สองข้าง → <b>VCUG หา PUV</b>',
'เด็กหญิง 3 ปีปัสสาวะแสบ ไม่มีไข้ เป็นครั้งแรก เชื้อ E. coli → <b>รักษา cystitis 3–5 วัน ไม่ต้องตรวจภาพ</b>',
'ทารก febrile UTI ได้ยาตรงเชื้อ 72 ชั่วโมงแต่ยังไข้สูง → <b>ultrasound ด่วนหาฝีหรือการอุดกั้น</b>',
'ทารก 8 เดือนไข้ UA จากถุงเก็บปัสสาวะพบ WBC มาก → <b>สวนปัสสาวะส่งเพาะเชื้อก่อนให้ยา</b>'])
P[K('35')]=dict(
interp='เด็ก 2 ปีอาเจียนท้องเสีย <b>ปากแห้ง skin turgor ลดลง BUN 35 Cr 1.2</b> (BUN:Cr ราว 29) = ขาดน้ำจน <b>prerenal AKI</b> ร่วมกับ metabolic acidosis — ถามผลปัสสาวะที่น่าจะพบ',
why='เมื่อปริมาตรเลือดลด ไตที่ท่อไตยังดีจะ<b>เก็บทั้งโซเดียมและน้ำ</b> angiotensin II กับ aldosterone เพิ่มการดูด Na กลับ ส่วน ADH เพิ่มการดูดน้ำ ปัสสาวะจึงน้อยและเข้มข้น คือ <b>urine Na &lt;20 mmol/L, FENa ≤1%, osmolality &gt;500 mOsm/kg, sp gr &gt;1.020</b> BUN ถูกดูดกลับตามน้ำจึงสูงกว่าสัดส่วนของ Cr (BUN:Cr &gt;20) CO2 15 กับ Cl 115 มาจากเสีย bicarbonate ทางอุจจาระ ไตปกติจึงขับกรดเพิ่ม ปัสสาวะเป็นกรด ช้อยที่เข้ากับไตแบบนี้มีแค่ E · ไฟล์ไม่มีคีย์ทางการ รอยในไฟล์<b>ไฮไลต์ E</b> พร้อมจด <b>"Pre renal"</b> และกากบาทที่ B',
wrong=dict(
A='เลือดเป็นกรดจากท้องเสีย ไตปกติต้องขับ H+ จน <b>urine pH ต่ำ มักไม่เกิน 5.5</b> — จะถูกถ้าเป็นเด็ก 2 ปีโตช้า K 2.6 CO2 13 ultrasound พบ nephrocalcinosis คือ <b>distal RTA</b> ที่ปัสสาวะเป็นด่างตลอด',
B='Urine Na 60 แปลว่า<b>ท่อไตเก็บโซเดียมไม่ได้</b> ขัดกับการขาดน้ำที่ไตยังดี — จะถูกถ้าเป็นเด็กช็อกนานหลายชั่วโมง ให้น้ำพอแล้วปัสสาวะยังน้อย Cr ขึ้นต่อ พบ <b>muddy brown cast</b> (ATN)',
C='Sp gr 1.010 คือ <b>isosthenuria</b> ปัสสาวะเข้มข้นเท่าพลาสมา เพราะไตปรับความเข้มข้นไม่ได้ — จะถูกถ้าเป็นเด็ก 6 ปี renal dysplasia สองข้าง <b>ปัสสาวะมาก ตัวเล็ก Cr สูงเรื้อรัง</b>',
D='Osmolality 150 คือปัสสาวะเจือจาง ตรงข้ามกับผลของ ADH ขณะขาดน้ำ — จะถูกถ้าเป็นเด็กหลังผ่าตัด craniopharyngioma ปัสสาวะ <b>8 mL/kg/ชม. และ Na 156</b> จาก central diabetes insipidus'),
trap='จำว่า prerenal ต้อง FENa <b>"น้อยกว่า 1%"</b> แล้วตัด E ทิ้งเพราะเขียน 1% พอดี หรือเห็น Cr สูงแล้วคิดว่าเป็น ATN — ให้ดูว่าช้อยไหนแสดง<b>ไตที่ยังเก็บเกลือและน้ำได้</b> อีกสี่ค่าขัดกับข้อนี้ทั้งหมด',
summary=[
'Prerenal: <b>urine Na &lt;20, FENa &lt;1%, Uosm &gt;500, sp gr &gt;1.020</b> และตะกอนสะอาดหรือมีแค่ hyaline cast',
'ATN: <b>urine Na &gt;40, FENa &gt;2%, Uosm &lt;350, sp gr ราว 1.010</b> ร่วมกับ muddy brown granular cast',
'สูตร FENa = <b>(UNa × PCr) ÷ (PNa × UCr) × 100</b> ต้องเก็บเลือดกับปัสสาวะในช่วงเวลาเดียวกัน',
'ถ้าเพิ่งได้ furosemide ค่า FENa จะสูงลวง ให้ใช้ <b>FEurea &lt;35%</b> ช่วยบอก prerenal แทน',
'ท้องเสียทำให้เกิด <b>hyperchloremic metabolic acidosis</b> และ K ต่ำ เพราะเสีย HCO3 กับ K ทางอุจจาระ',
'Cr ปกติของเด็ก 2 ปีอยู่ราว <b>0.2–0.4 mg/dL</b> ค่า 1.2 จึงเป็น AKI ชัดเจน ห้ามเทียบกับค่าผู้ใหญ่',
'รักษาด้วยการ<b>คืนปริมาตรก่อน</b>: ORS ถ้ากินได้ หรือ isotonic IV ถ้าช็อก แล้วเติม K เมื่อปัสสาวะออกดี'],
opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ตรงกับรอยไฮไลต์และคำว่า "Pre renal" (ไฟล์ไม่มีคีย์ทางการ) และตรง MDCU77 RoA ค่า 1% <b>อยู่ตรงเส้นตัดพอดี</b> แต่อีกสี่ช้อยเป็นไตที่ทำงานตรงข้าม',
mnemonic='<b>"ขาดน้ำ ไตขี้เหนียว: Na น้อย FENa ≤1 · ท่อไตตาย ไตรั่ว: Na มาก FENa เกิน 2"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Acute kidney injury; Deficit therapy); KDIGO Clinical Practice Guideline for Acute Kidney Injury (2012)',
variants=[
'เด็กท้องเสีย ปัสสาวะน้อย ได้ NSS 20 mL/kg แล้วปัสสาวะออกและ Cr ลดใน 1 วัน → <b>prerenal AKI</b>',
'เด็กได้ gentamicin 8 วัน Cr ขึ้น ปัสสาวะยังออกดี FENa 4% → <b>ATN จาก aminoglycoside</b>',
'เด็กท้องเสียมูกเลือด 5 วัน ซีด เกล็ดเลือดต่ำ Cr 2 → <b>HUS ให้ดู schistocyte ใน smear</b>',
'ทารก 5 สัปดาห์อาเจียนพุ่ง Cl 85 HCO3 34 → <b>pyloric stenosis แก้น้ำและเกลือก่อนผ่าตัด</b>'])
P[K('36')]=dict(
interp='เด็ก 3 ปีบวมทั้งตัว <b>protein 4+ albumin 2 cholesterol 450</b> แต่ความดันและ creatinine ปกติ = nephrotic syndrome ที่น่าจะเป็น <b>minimal change disease (MCD)</b> — ถามพยาธิกำเนิด',
why='Nephrotic syndrome อายุ 1–10 ปีเป็น MCD ราว 80–90% แนวคิดหลักคือ <b>T cell ทำงานผิดปกติ</b> หลั่ง cytokine หรือสารที่ไปรบกวน podocyte ทำให้ foot process แบนรวมกัน ประจุลบของตัวกรองลด albumin จึงรั่ว โดย<b>ไม่มี immune complex สะสม</b> หลักฐานสนับสนุนคือมักกำเริบหลังติดเชื้อไวรัส พบร่วมกับ Hodgkin lymphoma และตอบสนองต่อ <b>steroid กับ calcineurin inhibitor</b> ปัจจุบันพบว่า B cell และ anti-nephrin antibody มีส่วนด้วย จึงใช้ rituximab ได้ผลในบางราย · ไฟล์ไม่มีคีย์ทางการ รอยในไฟล์<b>วง A</b> พร้อมจด <b>"MCD → T cell"</b>',
wrong=dict(
B='ยีน nephrin (NPHS1) เสียทำให้ slit diaphragm ผิดตั้งแต่ในครรภ์ แสดงอาการ<b>ก่อนอายุ 3 เดือน</b> และไม่ตอบสนองต่อ steroid — จะถูกถ้าเป็นทารก <b>3 สัปดาห์</b>บวม คลอดก่อนกำหนด รกใหญ่ albumin 1',
C='Mesangial immune deposit คือ <b>IgA nephropathy</b> ซึ่งเด่นที่ปัสสาวะเป็นเลือด — จะถูกถ้าเป็นเด็กชาย 12 ปีเจ็บคอ <b>1–2 วันแล้วปัสสาวะสีน้ำล้างเนื้อ</b> เป็นซ้ำหลายครั้ง C3 ปกติ',
D='Circulating permeability factor เป็นกลไกเด่นของ <b>primary FSGS</b> แม้มีการเสนอใน MCD ด้วย — จะถูกถ้าเป็นวัยรุ่น FSGS ดื้อ steroid ปลูกถ่ายไตแล้ว<b>โปรตีนรั่วกลับมาใน 2 วัน</b>',
E='Immune deposit ที่ GBM คือ <b>membranous nephropathy</b> พบน้อยในเด็กเล็ก — จะถูกถ้าเป็นวัยรุ่น 14 ปีบวม protein 4+ <b>HBsAg บวก</b> ชิ้นเนื้อเห็น subepithelial deposit และ GBM หนา'),
trap='A กับ D ดูถูกทั้งคู่ เพราะ T cell ใน MCD ก็เชื่อว่า<b>หลั่ง factor</b> ออกมา — จับคู่แบบข้อสอบ: <b>MCD คู่กับ T cell, FSGS คู่กับ circulating permeability factor</b> แล้วใช้อายุกับตะกอนปัสสาวะที่สะอาดชี้ MCD',
summary=[
'Nephrotic syndrome: <b>UPCR ≥2 mg/mg หรือ dipstick ≥3+, albumin ≤3 g/dL และบวม</b> มักมี cholesterol สูง',
'พยาธิวิทยา MCD: <b>light microscopy ปกติ IF ลบ</b> ส่วน EM เห็น podocyte foot process effacement ทั่ว',
'จับคู่: <b>MCD = T cell · FSGS = permeability factor · membranous = immune complex ใต้ podocyte</b>',
'ลักษณะที่ต้องคิดถึงโรคอื่น: <b>อายุ &lt;1 หรือ &gt;12 ปี, gross hematuria, C3 ต่ำ, ความดันสูง, Cr สูง</b>',
'เริ่ม prednisolone <b>60 mg/m²/วัน 4–6 สัปดาห์</b> แล้ว 40 mg/m² วันเว้นวันอีก 4–6 สัปดาห์ โดยไม่ต้องเจาะไต',
'ภาวะแทรกซ้อน: <b>peritonitis จาก pneumococcus, ลิ่มเลือด, ช็อกจากปริมาตรเลือดต่ำ</b> และ AKI',
'พยากรณ์โรคดูจาก<b>การตอบสนองต่อ steroid</b> มากกว่าชิ้นเนื้อ ส่วนใหญ่ตอบสนองแต่กลับเป็นซ้ำได้บ่อย'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลาง</b> — ตรงรอยวงและคำว่า "MCD → T cell" (ไฟล์ไม่มีคีย์ทางการ) แต่ <b>D มีน้ำหนักจริง</b> เพราะ MCD ก็เชื่อว่ามีสารในเลือดร่วม และงานใหม่ชี้ B cell กับ anti-nephrin',
mnemonic='<b>"Minimal = T cell · FSGS = Factor · Membranous = iMmune complex"</b>',
guide='KDIGO Guideline for the Management of Nephrotic Syndrome in Children (2025); IPNA Guidelines for Steroid-Sensitive Nephrotic Syndrome (2022); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก nephrotic ปวดท้อง ไข้ ท้องแข็ง น้ำในท้อง PMN 600 → <b>SBP ให้ ceftriaxone ทันที</b>',
'เด็ก nephrotic ปัสสาวะเป็นเลือดสดทันที ปวดเอว ไตโตข้างเดียว → <b>renal vein thrombosis</b>',
'เด็ก 4 ปีได้ prednisolone เต็มขนาดครบ 6 สัปดาห์ protein ยัง 4+ → <b>steroid-resistant ส่งเจาะไตและตรวจยีน</b>',
'วัยรุ่น Hodgkin lymphoma บวม protein 4+ ตะกอนสะอาด → <b>MCD ทุติยภูมิ รักษา lymphoma</b>'])
P[K('37')]=dict(
interp='เด็ก 7 ปีปัสสาวะเป็นเลือดสด <b>BP 140/100 หน้าบวม เสียงปอดขวาล่างลด BUN 60 Cr 2.5</b> = acute glomerulonephritis ที่มี AKI และ<b>น้ำเกินจนมีน้ำในเยื่อหุ้มปอด</b> — ถามการรักษาแรก',
why='Glomerulus อักเสบทำให้ GFR ลด แต่ท่อไตยังดูดเกลือกลับ <b>น้ำและเกลือจึงคั่ง</b> เกิดความดันสูง บวม และ pleural effusion Na 130 เป็นผลจากน้ำเกิน ไม่ใช่ขาดเกลือ การรักษาแรกคือ <b>furosemide IV 1 mg/kg</b> ซึ่งแก้ได้ทั้งปริมาตร ความดัน และช่วยขับ K พร้อมจำกัดน้ำกับเกลือ ถ้าความดันยังสูงเพิ่ม calcium channel blocker ถ้าไม่ตอบสนองหรือกรดกับ K แย่ลงให้เตรียม <b>dialysis</b> · ไฟล์ไม่มีคีย์ทางการ รอยแก้ในไฟล์ชี้ <b>E (มีจุดแดง) และวง A</b> แต่เว็บตอบ C เพราะ albumin ดึงน้ำเข้าหลอดเลือดเพิ่ม และไม่มีข้อมูลว่า albumin ต่ำ',
wrong=dict(
A='Pulse methylprednisolone ใช้เมื่อไตอักเสบ<b>ลุกลามเร็วแบบ crescentic</b> ไม่ใช่แก้น้ำเกินเฉียบพลัน — จะถูกถ้าเป็นเด็ก 11 ปีควบคุมน้ำและความดันได้แล้ว Cr ขึ้นจาก 1 เป็น 5 ใน 1 สัปดาห์ ชิ้นเนื้อมี <b>crescent 60%</b>',
B='Albumin เพิ่ม oncotic pressure แล้ว<b>ดึงน้ำเข้าหลอดเลือด</b> ความดันจะยิ่งสูงและเสี่ยงน้ำท่วมปอด — จะถูกถ้าเป็นเด็ก nephrotic albumin 1.2 <b>มือเย็น ชีพจรเบา Hct 50%</b> จากปริมาตรเลือดต่ำ',
D='7.5% NaHCO3 มี<b>โซเดียมเข้มข้นมาก</b> ทำให้น้ำเกินหนักขึ้นและ ionized Ca ลดจนชักได้ — จะถูกถ้าเป็นเด็ก 3 ปีกิน amitriptyline ของยาย ซึม ชีพจรเร็ว <b>QRS 140 ms</b>',
E='สูตรนี้ใช้ใน <b>nephrotic ที่ albumin ต่ำมาก</b> ไม่ใช่ nephritic ที่หลอดเลือดเต็มอยู่แล้ว — จะถูกถ้าเป็นเด็ก 4 ปี MCD albumin 1.3 บวมทั้งตัวจนหายใจลำบาก <b>ความดันปกติ ปัสสาวะไม่มีเลือด</b>'),
trap='เห็น <b>CO2 10</b> แล้วรีบให้ bicarbonate หรือเห็นบวมแล้วให้ albumin คู่ furosemide แบบ nephrotic — ถามก่อนว่า<b>หลอดเลือดเต็มหรือพร่อง</b> ความดันสูงกับน้ำในปอดแปลว่าเต็ม จึงต้องเอาน้ำออกอย่างเดียว',
summary=[
'Acute GN ที่มีความดันสูงหรือน้ำเกิน: <b>furosemide IV 1 mg/kg + จำกัดเกลือและน้ำ</b> เป็นขั้นแรก',
'จำกัดน้ำเท่ากับ <b>insensible loss (ราว 400 mL/m²/วัน) + ปัสสาวะที่ออก</b> และชั่งน้ำหนักทุกวัน',
'ความดันยังสูงหลังขับน้ำ: เพิ่ม <b>nifedipine หรือ amlodipine</b>; ถ้าปวดหัว ชัก ตามัว ใช้ nicardipine IV',
'เลี่ยง <b>ACEI/ARB ช่วง AKI</b> เพราะ K ขึ้นและ GFR ลดลงได้อีก โดยเฉพาะเมื่อ K 5.5 อยู่แล้ว',
'ข้อบ่งชี้ dialysis: <b>น้ำเกิน K สูง หรือกรดรุนแรงที่ไม่ตอบสนองต่อยา, uremic pericarditis หรือซึมชัก</b>',
'NaHCO3 เก็บไว้ใช้เมื่อ <b>กรดรุนแรงมาก (pH ราว &lt;7.1–7.2) หรือ K สูงอันตราย</b> และต้องระวังน้ำเกินเสมอ',
'ส่งตรวจหาสาเหตุ: <b>C3, ASO, anti-DNase B, ANA, ANCA</b>; Cr ขึ้นเร็วให้รีบปรึกษาเพื่อเจาะไต'],
opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ทางการ รอยแก้ในไฟล์ชี้ E และ A แต่ภาพนี้คือ<b>น้ำเกิน</b> การให้ albumin อันตราย คำตอบตรงกับ MDCU78 RoB และ MDCU77 RoD ซึ่งเว็บก็เลือกต่างจากคีย์',
mnemonic='<b>"Nephritic = น้ำล้น → Lasix เดี่ยว · Nephrotic บวมหนัก albumin ต่ำมาก → albumin + Lasix"</b>',
guide='KDIGO Clinical Practice Guideline for Glomerular Diseases (2021); AAP Clinical Practice Guideline for High Blood Pressure in Children (2017); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก APSGN BP 160/110 ชัก MRI มี posterior edema → <b>PRES ให้ nicardipine IV ลดความดันช้า ๆ</b>',
'เด็ก AKI K 7.2 ECG มี QRS กว้าง → <b>calcium gluconate IV ก่อน แล้วจึงดัน K เข้าเซลล์</b>',
'เด็ก APSGN ได้ furosemide ซ้ำแล้วไม่มีปัสสาวะ หอบ SpO2 86% → <b>dialysis ด่วน</b>',
'เด็ก APSGN หายบวม ความดันปกติ 10 สัปดาห์ต่อมา C3 ยังต่ำ → <b>สงสัย C3 glomerulopathy ส่งเจาะไต</b>'])
save(P,'data_ped','zq77X4_01')
