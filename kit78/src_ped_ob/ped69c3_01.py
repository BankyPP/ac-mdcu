from _save import save,mkap
K=lambda n:'MDCU69|RoC|'+n
P={}
P[K('23')]=dict(
interp='ทารกอายุต่ำกว่า 1 ปี <b>หายใจเข้ามีเสียงดัง เป็นมากเมื่อนอนหงาย</b> แต่กินได้ โตดี SpO2 ปกติ = <b>laryngomalacia ชนิดไม่รุนแรง</b> — ถามว่าต้องรักษาหรือเฝ้าดู',
why='Laryngomalacia เป็นสาเหตุที่พบบ่อยที่สุดของ stridor เรื้อรังในทารก เนื้อเยื่อเหนือสายเสียงอ่อนจึง<b>ถูกดูดยุบเข้าหากันตอนหายใจเข้า</b> เสียงดังขึ้นเมื่อนอนหงาย ร้อง หรือดูดนม และเบาลงเมื่อคว่ำ เริ่มใน 2 สัปดาห์แรก ดังสุดราว 4–8 เดือน แล้ว<b>หายเองใน 12–24 เดือน</b> ตัวตัดสินการรักษาคือ<b>ผลกระทบต่อการกิน น้ำหนัก และออกซิเจน</b> ไม่ใช่ความดังของเสียง เมื่อทั้งสามอย่างปกติจึงอธิบายพ่อแม่และนัดติดตามน้ำหนัก · ตรงคีย์ในไฟล์ตอบ A พร้อมจดว่า <b>"Laryngomalacia หายได้เองตอนขวบครึ่ง"</b>',
wrong=dict(
B='ออกซิเจนใช้เมื่อมี <b>hypoxemia</b> และไม่ได้แก้เนื้อเยื่อที่ยุบ ในไฟล์จดไว้ว่า "ไม่มี sat drop" — จะถูกถ้าเป็นทารก 5 เดือน bronchiolitis ไอ หอบ มี wheeze และ <b>SpO2 86% ใน room air</b>',
C='การใส่ท่อใช้เมื่อ<b>ทางเดินหายใจกำลังจะอุดหรือหายใจล้มเหลว</b> — จะถูกถ้าเป็นทารก 9 เดือน croup รุนแรง พ่น epinephrine ซ้ำแล้ว<b>ยังซึม เขียว เสียงลมเข้าปอดเบามาก</b>',
D='Antibiotic ไม่มีบทบาท เพราะต้นเหตุคือโครงสร้างอ่อน <b>ไม่ใช่การติดเชื้อ</b> — จะถูกถ้าเป็นทารก 10 เดือน<b>ไข้สูง คอแข็ง น้ำลายไหล</b> film คอพบเนื้อเยื่อหน้ากระดูกคอหนา (retropharyngeal abscess)',
E='Epinephrine พ่นทำให้หลอดเลือดหดและ<b>ลดเยื่อบุบวม</b> จึงไม่ช่วยเนื้อเยื่อที่ยุบตามแรงดูด — จะถูกถ้าเป็นเด็ก 11 เดือนไข้ต่ำ <b>ไอก้อง stridor ขณะพัก</b> มา 1 วัน (croup)'),
trap='ได้ยิน stridor แล้วรีบให้ยาหรือส่องกล้องทุกราย — ให้ถาม 4 อย่างก่อน: <b>กินได้ไหม น้ำหนักขึ้นไหม เคยเขียวหรือหยุดหายใจไหม เสียงร้องแหบไหม</b> ถ้าปกติหมดเฝ้าดูได้ และ<b>อย่าแนะนำให้นอนคว่ำตอนหลับ</b> เพราะเสี่ยง SIDS',
summary=[
'เลือกวิธีดูแล laryngomalacia จาก<b>การกิน น้ำหนัก และการหายใจ</b>: ปกติหมด → ให้ความมั่นใจและนัดติดตามการเติบโต',
'ลักษณะ: <b>inspiratory stridor เริ่มใน 2 สัปดาห์แรก</b> ดังเมื่อหงาย ร้อง หรือมีหวัด ดีเมื่อคว่ำ และเสียงร้องใสปกติ',
'ต้องส่องกล้องเมื่อ<b>เสียงแหบ biphasic stridor น้ำหนักไม่ขึ้น เขียว apnea</b> retraction มาก หรือเคยใส่ท่อช่วยหายใจ',
'กล้องแบบอ่อนขณะตื่นเห็น <b>epiglottis รูป omega, aryepiglottic fold สั้น</b> และ arytenoid ยุบเข้าตอนหายใจเข้า',
'<b>GERD พบร่วมบ่อย</b> ปรับท่าและวิธีป้อนนมก่อน ให้ยาลดกรดเฉพาะเมื่อมีอาการ reflux หรือกินนมลำบาก',
'รายรุนแรงราว 5–20% ที่โตช้า apnea หรือมี cor pulmonale ทำ <b>supraglottoplasty</b> ซึ่งได้ผลดีในเด็กส่วนใหญ่',
'บอกพ่อแม่ให้กลับมาทันทีเมื่อ<b>อกบุ๋มมาก หยุดหายใจ เขียว หรือดูดนมไม่ได้</b> และระวังช่วงเป็นหวัดเพราะเสียงจะดังขึ้น'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ต้นฉบับมีแค่เสียงหายใจดังและเป็นมากเมื่อหงาย เว็บเติมว่า<b>กิน โต และ SpO2 ปกติ</b> จึงยืนยันได้ว่าเป็นชนิดเบา ถ้าน้ำหนักไม่ขึ้นหรือมีเขียวต้องส่ง ENT ไม่ใช่เฝ้าดู',
mnemonic='<b>"หงายดัง คว่ำเบา กินได้โตดี → รอขวบครึ่งถึงสองขวบ"</b>',
guide='International Pediatric ORL Group (IPOG): Laryngomalacia consensus recommendations (2016); Nelson Textbook of Pediatrics 22nd ed. (Congenital anomalies of the larynx)',
variants=[
'ทารก 4 เดือน stridor ตั้งแต่เกิด น้ำหนักต่ำกว่า P3 อกบุ๋มลึกและเขียวขณะดูดนม → <b>ส่องกล้องและพิจารณา supraglottoplasty</b>',
'ทารก 2 เดือน stridor สองช่วง แย่ลงใน 3 สัปดาห์ มี hemangioma ที่คาง → <b>subglottic hemangioma ให้ propranolol</b>',
'ทารกหลังผ่าตัด PDA ร้องเสียงแหบและสำลักนม → <b>left vocal cord paralysis</b> ส่องดูการขยับของสายเสียง',
'ทารก 6 เดือนหายใจออกมีเสียงวี้ดตั้งแต่เกิด พ่น salbutamol ไม่ดีขึ้น แต่โตดี → <b>tracheomalacia</b>'])
P[K('24')]=dict(
interp='เด็ก 1 ปีปอดอักเสบ <b>euvolemic</b> Na 120 serum osm 245 แต่ <b>urine osm 300</b> = hypotonic hyponatremia ที่ปัสสาวะไม่ยอมเจือจาง — ถามสาเหตุจากค่า osmolality และสถานะน้ำ',
why='คำนวณ osm = 2(120) + น้ำตาลและ BUN ปกติอีกราว 8–10 ได้ <b>ประมาณ 249 ใกล้ค่าที่วัด 245</b> แปลว่าเลือดเจือจางจริง ไม่ใช่ค่าลวง ไตปกติควรขับปัสสาวะจาง &lt;100 แต่กลับได้ 300 แสดงว่า <b>ADH ยังหลั่ง</b>ทั้งที่ไม่ขาดน้ำ ปอดอักเสบเป็นตัวกระตุ้น ADH ที่พบบ่อย จึงเข้ากับ <b>SIADH</b> จุดที่ไม่พอดีคือ <b>HCO3 16 ต่ำกว่าที่พบใน SIADH ทั่วไป</b> ซึ่งมักปกติ อาจมาจาก lactic acidosis ของการติดเชื้อ แต่ K 3.5 ไม่สูงจึงไม่ชี้ adrenal · ตรงคีย์ในไฟล์ตอบ A พร้อมจดว่า <b>"E\'lyte imbalance จาก Pneumonia นึกถึง SIADH"</b>',
wrong=dict(
B='Adrenal insufficiency ให้ Na ต่ำและ HCO3 ต่ำได้ แต่ถ้าขาด aldosterone จะมี <b>K สูงและขาดน้ำ</b> — จะถูกถ้าเป็นเด็ก 1 ปีผิวคล้ำ อาเจียน ความดันต่ำ <b>Na 120 K 6.8 น้ำตาล 45</b>',
C='Pseudohyponatremia เกิดเมื่อไขมันหรือโปรตีนในเลือดสูงมาก โดย <b>serum osm ที่วัดได้ยังปกติ</b> — จะถูกถ้าเป็นเด็ก nephrotic syndrome ซีรัมขุ่น <b>triglyceride 3,000 mg/dL, Na 124 แต่ osm 286</b>',
D='Reset osmostat ตั้งระดับ Na ไว้ต่ำแต่<b>ยังขับปัสสาวะจางได้</b>เมื่อได้น้ำมาก — จะถูกถ้าเป็นเด็กสมองพิการ <b>Na คงที่ 128 มานานหลายเดือน</b> ให้น้ำแล้ว urine osm ลงเหลือ 80',
E='Dehydration ทำให้ ADH หลั่งได้เช่นกัน แต่ต้องมี<b>หลักฐานขาดน้ำ</b> ซึ่งขัดกับ euvolemic — จะถูกถ้าเป็นเด็กท้องเสีย 3 วัน ตาโหล ชีพจรเร็ว ได้แต่น้ำเปล่า <b>Na 124 urine Na &lt;20</b>'),
trap='เห็น urine osm 300 แล้วคิดว่า "ไม่เข้มจึงไม่ใช่ SIADH" — เกณฑ์คือ <b>&gt;100 ขณะที่ serum osm ต่ำกว่า 275</b> ไม่ต้องเข้มจัด และอย่าสรุป SIADH ก่อนดู<b>ปริมาตรน้ำ K cortisol และ thyroid</b>',
summary=[
'เกณฑ์ SIADH: <b>serum osm &lt;275, urine osm &gt;100, urine Na &gt;30, euvolemic</b> และไต ต่อมหมวกไต ไทรอยด์ปกติ',
'ลำดับคิดเมื่อ Na ต่ำ: <b>serum osm → urine osm → ปริมาตรน้ำ → urine Na</b> แล้วจึงตั้งชื่อโรค ห้ามข้ามขั้น',
'สูตร: <b>calculated osm = 2Na + glucose/18 + BUN/2.8</b>; osmolal gap ปกติไม่เกินราว 10 mOsm/kg ถ้ากว้างคิดถึงสารพิษ',
'HCO3 และ K ใน SIADH <b>มักอยู่ในเกณฑ์ปกติ</b>; ถ้า HCO3 ต่ำชัดให้หา lactate, ท้องเสีย, RTA หรือ adrenal insufficiency',
'สาเหตุในเด็ก: <b>ปอดอักเสบ bronchiolitis meningitis</b> หลังผ่าตัด ความปวด และยา vincristine, carbamazepine',
'รักษา: อาการเบาให้<b>จำกัดน้ำและรักษาปอดอักเสบ</b>; ชักหรือซึมให้ 3% NaCl 3–5 mL/kg โดยไม่รอหาสาเหตุ',
'แก้ Na ไม่เกิน <b>8–10 mEq/L ใน 24 ชม.</b> กัน osmotic demyelination และป้องกันด้วย isotonic maintenance fluid'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจปานกลางถึงสูง</b> — ปอดอักเสบกับ osm คู่นี้ชี้ SIADH แต่<b>ไม่มี urine Na และ HCO3 16 ไม่ใช่ลักษณะปกติของโรค</b> คำว่า euvolemic เว็บเติมเพื่อแยกจากขาดน้ำ ในผู้ป่วยจริงควรตรวจ cortisol ด้วย',
mnemonic='<b>"เลือดจาง ฉี่ไม่จาง น้ำไม่ขาด = SIADH"</b>',
guide='European Clinical Practice Guideline on hyponatraemia (2014); AAP Maintenance IV Fluids in Children (2018); Nelson Textbook of Pediatrics 22nd ed. (Hyponatremia, SIADH)',
variants=[
'เด็กปอดอักเสบ Na 116 กำลังชักเกร็งกระตุก ต้องให้อะไรทันที → <b>3% NaCl 3–5 mL/kg IV</b> พร้อมดูแล airway',
'เด็กหลังผ่าตัดสมอง ปัสสาวะมาก ชีพจรเร็ว Na 122 urine Na 150 → <b>cerebral salt wasting ให้ NSS และเกลือ</b>',
'เด็ก DKA น้ำตาล 700 Na 126 serum osm 305 → <b>hyperglycemia ดึงน้ำออกจากเซลล์</b> Na จะขึ้นเมื่อน้ำตาลลง',
'ทารก 3 เดือนชงนมจางมาก ชัก Na 118 urine osm 60 → <b>water intoxication</b> ADH ถูกกดตามปกติ'])
P[K('25')]=dict(
interp='ทารก BPD ได้ furosemide <b>pH 7.48 HCO3 33 PaCO2 45</b> ร่วมกับ K และ Cl ต่ำ = <b>metabolic alkalosis จากยาขับปัสสาวะ</b> — ถามว่า PaCO2 ชดเชยพอดีหรือมีโรคการหายใจซ้อน',
why='ดูทีละขั้น: pH 7.48 เป็นด่าง HCO3 33 สูงไปทางเดียวกัน ตัวต้นเหตุจึงเป็น <b>metabolic alkalosis</b> จากนั้นเช็กการชดเชยด้วย <b>expected PaCO2 = 0.7 × HCO3 + 20 ± 2</b> ได้ 0.7 × 33 + 20 = 43 หรือช่วง <b>41–45</b> ค่าจริง 45 อยู่ขอบบนพอดี จึงเป็นการชดเชยด้วยการหายใจช้าลง ไม่ใช่โรคที่สอง กลไกคือ furosemide ยับยั้ง NKCC2 ทำให้เสีย Na, K, Cl เลือดพร่อง aldosterone สูง ไตจึงขับ H และ K เพิ่ม พร้อมเก็บ HCO3 เพราะ <b>ขาด Cl</b> · ตรงคีย์ในไฟล์ตอบ A พร้อมคำนวณและจดว่า <b>"ยังอยู่ในช่วง compensate"</b>',
wrong=dict(
B='Respiratory alkalosis ต้องมี <b>PaCO2 ต่ำเป็นตัวต้นเหตุ</b> และ HCO3 ปกติหรือลดลง — จะถูกถ้าเป็นวัยรุ่น hyperventilation มือจีบชา <b>pH 7.55 PaCO2 25 HCO3 21</b>',
C='ต้องมี PaCO2 <b>สูงเกินช่วงชดเชย</b> คือมากกว่า 45 เมื่อ HCO3 33 — จะถูกถ้าเป็นทารก BPD ที่ปอดแย่ลงและได้ furosemide ขนาดสูง <b>HCO3 40 PaCO2 62 pH 7.43</b> (คาดไว้ราว 48)',
D='ต้องมี PaCO2 <b>ต่ำกว่าช่วงชดเชย</b> คือน้อยกว่า 41 และ pH จะสูงมาก — จะถูกถ้าเป็นทารกอาเจียนจาก pyloric stenosis แล้วมี sepsis หอบเร็ว <b>HCO3 33 PaCO2 32 pH 7.64</b>',
E='Metabolic acidosis ต้องมี <b>HCO3 ต่ำ</b> ซึ่งตรงข้ามกับ 33 — จะถูกถ้าเป็นเด็กกิน aspirin เกินขนาด หอบลึก หูอื้อ <b>pH 7.40 HCO3 12 PaCO2 20</b> ต่ำกว่าที่ Winter คาดไว้ 26'),
trap='เห็นคำว่า BPD และ PaCO2 45 แล้วรีบตอบว่ามี respiratory acidosis ซ้อน — ให้<b>คำนวณ expected PaCO2 ก่อนทุกครั้ง</b> และจำว่า chronic CO2 retention เป็นตัวต้นเหตุจะมี <b>pH ค่อนไปทางกรด</b> ไม่ใช่ 7.48',
summary=[
'Metabolic alkalosis: <b>expected PaCO2 = 0.7 × HCO3 + 20 ± 2</b>; สูงกว่า = มี respiratory acidosis ซ้อน ต่ำกว่า = respiratory alkalosis',
'Metabolic acidosis ใช้ <b>Winter: PaCO2 = 1.5 × HCO3 + 8 ± 2</b> อย่าสลับกับสูตรของ alkalosis ในห้องสอบ',
'Loop และ thiazide diuretic ให้ภาพ <b>Na ต่ำ K ต่ำ Cl ต่ำ HCO3 สูง</b> ใช้นานยังเสี่ยงนิ่วแคลเซียมและหูเสื่อม',
'Urine Cl แยกกลุ่ม: <b>&lt;20 mEq/L</b> อาเจียนหรือหยุดยาขับปัสสาวะแล้ว; <b>&gt;20</b> กำลังได้ยา, Bartter, hyperaldosteronism',
'แก้ชนิดขาด Cl ด้วย <b>KCl ± NaCl และลดขนาดยาขับปัสสาวะ</b> เพราะไตจะขับ HCO3 ได้เมื่อมี Cl มาแลก',
'ใน BPD ภาวะเป็นด่าง<b>กดศูนย์หายใจ</b> ทำให้ PaCO2 สูงขึ้นและหย่าออกซิเจนยาก จึงควรแก้ ไม่ปล่อยไว้',
'ตรวจผล gas ด้วย <b>pH = 6.1 + log(HCO3 ÷ 0.03 PaCO2)</b>: 33 กับ 45 ได้ราว 7.49 แสดงว่าค่าชุดนี้ไปด้วยกันได้'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ต้นฉบับจด <b>pH 7.5(?)</b> เว็บปรับเป็น 7.48 ให้เข้ากับ HCO3 และ PaCO2 พร้อมเติมประวัติ furosemide PaCO2 45 อยู่ขอบบน ในผู้ป่วย BPD จริงจึงควรเทียบกับ gas เดิม',
mnemonic='<b>"ด่างคูณ 0.7 บวก 20 · กรดคูณ 1.5 บวก 8"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Acid–base balance; Bronchopulmonary dysplasia); Harrison\'s Principles of Internal Medicine 21st ed. 2022 (Acidosis and alkalosis)',
variants=[
'ทารก 5 สัปดาห์อาเจียนพุ่ง pH 7.52 Cl 85 HCO3 36 urine Cl 8 → <b>pyloric stenosis แก้น้ำและ Cl ก่อนผ่าตัด</b>',
'เด็กโตช้า ความดันปกติ K 2.6 HCO3 34 urine Cl 70 ไม่เคยได้ยา → <b>Bartter หรือ Gitelman syndrome</b>',
'ทารก BPD ไม่ได้ยาขับปัสสาวะ pH 7.35 PaCO2 62 HCO3 34 → <b>chronic respiratory acidosis ที่ไตชดเชยแล้ว</b>',
'เด็กท้องเสีย HCO3 10 PaCO2 23 → Winter คาด 23 จึงเป็น <b>metabolic acidosis ที่ชดเชยเหมาะสม</b>'])
save(P,'data_ped','zq69C3_01')
