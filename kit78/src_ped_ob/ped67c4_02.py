from _save import save,mkap
K=lambda n:'MDCU67|RoC|'+n
P={}
P[K('x2')]=dict(
interp='เด็กถ่ายเหลว ขาดน้ำ โตช้า มี<b>กรดแบบ anion gap ปกติ และ urine anion gap ติดลบ</b> = ไตยังขับกรดได้ดี — ถามว่าด่างหายไปทางใด ต้องแยก<b>ลำไส้กับไต</b>',
why='กรดที่ <b>serum AG ปกติ</b> แปลว่า HCO3 หายไปโดยมี Cl เข้ามาแทน ต้นเหตุมีสองกลุ่มคือลำไส้กับไต ตัวแยกคือ <b>urine AG = Na + K − Cl</b> ซึ่งใช้ประมาณ NH4+ ในปัสสาวะ เมื่อไตดี เลือดเป็นกรดจะเร่งสร้าง NH4+ ขับออกคู่กับ Cl ค่าจึง<b>ติดลบ</b> รายนี้ไตจึงทำหน้าที่ครบ และด่างรั่วไปกับน้ำจากลำไส้ซึ่งมี HCO3 มาก อาการถ่ายเหลวกับขาดน้ำก็ชี้ไปทางเดียวกัน ส่วน<b>โตช้า</b>อธิบายได้จากท้องเสียซ้ำหรือดูดซึมไม่ดี · ตรงคีย์ในไฟล์ที่ไฮไลต์ D <b>"GI HCO3 loss"</b> ต้นฉบับให้ <b>"Urine Chloride 40, urine gap negative"</b>',
wrong=dict(
A='Starvation ketosis มี β-hydroxybutyrate สะสม จึงเป็นกรดแบบ <b>AG สูง</b> ไม่ใช่ AG ปกติ — จะถูกถ้าเป็นเด็ก 3 ปีผอม <b>อาเจียนและไม่กินมา 2 วัน</b> ไม่ถ่ายเหลว glucose 48 urine ketone 4+ และ AG 20',
B='Proximal RTA ดูด HCO3 กลับไม่พอ urine AG ติดลบได้ แต่<b>ไม่มีท้องเสีย</b>และมักเสียสารอื่นทางไตด้วย — จะถูกถ้าเป็นเด็ก 18 เดือนโตช้า ถ่ายปกติ ขาโก่ง <b>phosphate ต่ำ น้ำตาลรั่วในปัสสาวะ</b> จาก cystinosis',
C='Distal RTA หลั่ง H+ ไม่ได้ NH4+ ในปัสสาวะจึงน้อย <b>urine AG เป็นบวกและ urine pH &gt;5.5</b> — จะถูกถ้าเป็นเด็ก 2 ปีโตช้า ไม่ถ่ายเหลว K 2.4 <b>urine AG +30</b> และมี nephrocalcinosis',
E='Lactic acidosis เกิดเมื่อเนื้อเยื่อขาดออกซิเจน และเป็นกรดแบบ <b>AG สูง</b> — จะถูกถ้าเป็นเด็ก 2 ปีถ่ายเหลวจน<b>ช็อก มือเท้าเย็น capillary refill 5 วินาที</b> lactate 8 mmol/L และ AG 24'),
trap='เห็น<b>โตช้ากับเลือดเป็นกรด</b>แล้วเลือก RTA ทันที — ดู urine AG ก่อน: บวกคิดถึง distal RTA ถ้าลบเหลือ<b>ลำไส้กับ proximal RTA</b> แล้วใช้ประวัติ<b>ถ่ายเหลว</b>ตัดสิน',
summary=[
'ขั้นที่ 1 serum AG = Na − (Cl + HCO3): <b>สูง = มีกรดเพิ่ม · ปกติ = เสียด่างหรือไตขับกรดไม่ได้</b>',
'ขั้นที่ 2 urine AG = Na + K − Cl: <b>ลบ = ลำไส้ (จำว่า neGUTive) · บวก = distal หรือ type 4 RTA</b>',
'Urine AG เชื่อไม่ได้เมื่อ <b>urine Na &lt;20–25 mEq/L หรือมีกรดอินทรีย์</b>ในปัสสาวะ ให้ใช้ urine osmolal gap แทน',
'เสียด่างทางลำไส้ยังพบใน <b>fistula ของตับอ่อนหรือน้ำดี, ileostomy</b> และการต่อท่อไตเข้ากับลำไส้ใหญ่',
'แยก RTA ด้วย K: <b>type 1 และ 2 K ต่ำ · type 4 K สูง</b> และ proximal RTA มี FEHCO3 &gt;15% เมื่อให้ด่าง',
'รักษา some dehydration: <b>ORS 75 mL/kg ใน 4 ชั่วโมง</b> ร่วมกับ zinc 10–14 วัน และให้กินนมหรืออาหารต่อ',
'แก้กรดด้วย<b>การคืนน้ำและเลือดไปเลี้ยงไต</b> เป็นหลัก ให้ NaHCO3 เฉพาะรายรุนแรง และเฝ้า K ที่จะลดลงตามมา'],
opinion='เห็นด้วยกับคีย์ D <b>ความมั่นใจสูง</b> — ข้อเดียวกับ MDCU68 RoA ที่ตอบ gastrointestinal loss เว็บเติมว่า <b>serum AG ปกติ</b>เพื่อตัด ketosis และ lactic acidosis ออก ส่วน proximal RTA ตัดด้วยประวัติ ไม่ใช่ด้วย urine AG',
mnemonic='<b>"neGUTive urine AG = GUT · Positive = Pipe (ท่อไต distal) เสีย"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Acid-base balance; Renal tubular acidosis); WHO Guideline on management of pneumonia and diarrhoea in children up to 10 years of age (2024)',
variants=[
'เด็กมี ileostomy หลังผ่าตัด NEC น้ำออกมาก HCO3 13 AG 10 → <b>เสีย HCO3 และ Na ทาง stoma ให้ทดแทน</b>',
'เด็กโตช้า AG ปกติ urine pH 7.0 urine AG บวก K ต่ำ ให้ยาอะไร → <b>potassium citrate (distal RTA)</b>',
'เด็กถ่ายเหลว 5 วัน Na 160 ซึม กระตุกง่าย → <b>แก้ช็อกก่อน แล้วลด Na ช้า ๆ ไม่เกินราว 10–12 mEq/L/วัน</b>',
'เด็กกินน้ำยาล้างกระจกรถ ซึม AG 28 osmolal gap สูง → <b>พิษ methanol หรือ ethylene glycol ให้ fomepizole</b>'])
P[K('x3')]=dict(
interp='ทารกหัวใจวาย มี <b>continuous murmur 3/6 ที่ LUSB และ left-to-right shunt</b> = PDA ขนาดมีผลต่อการไหลเวียน — ถามอาการแสดงร่วมที่เกิดจาก<b>เลือดรั่วออกจาก aorta</b>',
why='หลังเกิด ความดันใน aorta สูงกว่า pulmonary artery ตลอดรอบการเต้น เลือดจึงผ่าน ductus ได้<b>ทั้ง systole และ diastole</b> เป็นเสียงต่อเนื่อง เลือดที่ไหลหนีไปปอดช่วง diastole ทำให้ <b>diastolic BP ต่ำ</b> ส่วน LV ที่รับเลือดกลับจากปอดมากบีบแรงขึ้น systolic จึงสูงหรือคงเดิม ผลคือ <b>wide pulse pressure และ bounding pulse</b> LA กับ LV ที่ทำงานเกินนำไปสู่หัวใจวายเมื่อ pulmonary vascular resistance ลดลงใน 4–8 สัปดาห์ · ตรงคีย์ในไฟล์ที่ไฮไลต์ B และจดข้างข้อว่า <b>"PDA"</b> ส่วนข้อ a จดกำกับว่า <b>"ASD"</b>',
wrong=dict(
A='Fixed split S2 เป็นของ <b>ASD</b> เพราะ RV รับเลือดมากเท่ากันทั้งหายใจเข้าและออก murmur เป็น systolic ejection — จะถูกถ้าเป็นเด็ก 5 ปีโตดี ไม่มีอาการ <b>systolic ejection murmur 2/6 ที่ LUSB</b> และ RV โต',
C='Suprasternal thrill เด่นที่สุดใน <b>valvar aortic stenosis</b> และพบใน PDA ได้บ้าง แต่ไม่ใช่ผลสม่ำเสมอของการรั่ว — จะถูกถ้าเป็นเด็ก 8 ปีเหนื่อยเวลาวิ่ง <b>systolic ejection murmur ที่ RUSB ร้าวไปคอ</b> มี ejection click',
D='Radiofemoral delay เกิดจาก <b>coarctation of aorta</b> ที่ทำให้เลือดลงขาช้าและเบา ตรงข้ามกับ PDA ที่ชีพจรแรงทุกตำแหน่ง — จะถูกถ้าเป็นเด็ก 9 ปี <b>BP แขน 145/85 ขา 95/60</b> และ CXR เห็น rib notching',
E='Pulsus paradoxus คือ systolic BP ลด &gt;10 mmHg ตอนหายใจเข้า พบใน <b>cardiac tamponade หรือหืดรุนแรง</b> — จะถูกถ้าเป็นเด็ก 7 ปีหลังผ่าตัดหัวใจ หอบ <b>คอโป่ง เสียงหัวใจเบา</b> ความดันต่ำ'),
trap='จำตำแหน่ง <b>LUSB</b> แล้วโยงไป ASD จึงเลือก fixed split S2 — ให้ดู<b>จังหวะของเสียงก่อนตำแหน่ง</b>: continuous = PDA ส่วน ASD เป็น systolic ejection และแทบไม่ทำให้ทารกหัวใจวาย',
summary=[
'PDA ใหญ่: <b>continuous murmur ใต้ไหปลาร้าซ้าย + bounding pulse + pulse pressure กว้าง</b> และ LA/LV โตใน echo',
'Pulse pressure = systolic − diastolic; ถือว่ากว้างเมื่อ<b>เกินครึ่งหนึ่งของ systolic</b> โดยประมาณ เช่น 90/35 mmHg',
'เหตุอื่นที่ pulse pressure กว้าง: <b>aortic regurgitation, AVM, truncus arteriosus, thyrotoxicosis</b> และไข้สูง',
'L-to-R shunt ที่หัวใจวายในทารก: <b>VSD, PDA, AVSD</b> มักเริ่ม 4–8 สัปดาห์เมื่อแรงต้านหลอดเลือดปอดลดลง',
'รักษาหัวใจวายก่อนปิด: <b>furosemide 1 mg/kg/ครั้ง ± ACE inhibitor</b> และนมพลังงานสูง 120–150 kcal/kg/วัน',
'ทารกครบกำหนดที่ PDA มีอาการ: <b>ปิดด้วย device ผ่านสายสวน</b> หรือผูก ductus; indomethacin ใช้ได้ผลเฉพาะก่อนกำหนด',
'ปล่อยไว้นาน: <b>pulmonary hypertension จน shunt กลับทาง</b> ส่วน diastolic ของ murmur หายก่อน และเท้าเขียวกว่ามือ'],
opinion='เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — ตรงกับ MDCU68 RoC เรื่อง PDA ข้อสังเกตคือ <b>suprasternal thrill พบใน PDA ได้บ้าง</b> แต่จำเพาะกับ aortic stenosis มากกว่า จึงไม่ใช่คำตอบที่ดีที่สุด เว็บเติมตำแหน่งเสียงและช้อย D, E',
mnemonic='<b>"PDA: เลือดรั่วตอน Diastole → Diastolic ตก → pulse pressure กว้าง ชีพจรเด้ง"</b>',
guide="Nelson Textbook of Pediatrics 22nd ed. (Patent Ductus Arteriosus); Park's Pediatric Cardiology for Practitioners",
variants=[
'ทารก 6 สัปดาห์หอบ โตช้า <b>pansystolic murmur ที่ LLSB</b> ชีพจรปกติ → VSD ขนาดใหญ่ ทำ echo ยืนยัน',
'ทารก 2 สัปดาห์หัวใจวาย ชีพจรแรง ได้ยินเสียงฟู่ที่กระหม่อม → <b>vein of Galen malformation ทำ US สมอง</b>',
'เด็ก 10 ปีเคยเป็นไข้รูมาติก BP 120/40 <b>early diastolic murmur ที่ LLSB</b> → aortic regurgitation',
'ทารกแม่เป็นหัดเยอรมันช่วงไตรมาสแรก ตาขุ่น ไม่หันหาเสียง → <b>echo หา PDA และ pulmonary artery stenosis</b>'])
P[K('x4')]=dict(
interp='ทารก biliary atresia ที่<b>หลัง Kasai แล้วน้ำดียังคั่ง</b> มี <b>PT และ aPTT ยาวทั้งคู่ แต่ CBC ปกติ</b> — ถามเหตุของการแข็งตัวผิดปกติ โดยโยงน้ำดีกับการดูดซึมไขมัน',
why='น้ำดีไม่ลงลำไส้ทำให้ไขมันไม่ถูกทำเป็น micelle วิตามินละลายไขมัน <b>A, D, E, K</b> จึงดูดซึมไม่ได้ Vitamin K เป็น cofactor ของ γ-carboxylation ของ <b>factor II, VII, IX, X</b> เมื่อขาด factor VII ซึ่งมีครึ่งชีวิตสั้นที่สุดลดก่อน <b>PT จึงยาวก่อน</b> แล้ว aPTT ยาวตาม ส่วนเกล็ดเลือดไม่เกี่ยวกับ vitamin K CBC จึงปกติ ให้ <b>vitamin K ทางหลอดเลือด</b>แล้วดู PT ซ้ำ ถ้าดีขึ้นใน 6–24 ชั่วโมงยืนยันว่าขาดจริง ถ้าไม่ดีขึ้นคิดถึงตับวาย · ตรงคีย์ในไฟล์ที่ไฮไลต์ A จดว่า <b>"Fat malabsorption, Vit K ไม่ดูดซึม"</b>',
wrong=dict(
B='Hemophilia A ขาด factor VIII ซึ่งอยู่ใน intrinsic pathway จึงยาวเฉพาะ <b>aPTT โดย PT ปกติ</b> — จะถูกถ้าเป็นทารกชาย 10 เดือนเริ่มคลาน <b>เข่าบวมมีเลือดในข้อ</b> น้าชายเลือดออกง่าย aPTT 90 วินาที PT ปกติ',
C='ITP เกล็ดเลือดต่ำจากแอนติบอดี <b>CBC ต้องผิดปกติ แต่ PT/aPTT ปกติ</b> — จะถูกถ้าเป็นเด็ก 3 ปีดูสบายดี มี petechiae ทั่วตัวหลังเป็นหวัด 2 สัปดาห์ <b>platelet 8,000/µL</b> Hb และ WBC ปกติ',
D='vWD เสียการเกาะของเกล็ดเลือด aPTT อาจยาวเล็กน้อยเพราะ factor VIII ลด แต่ <b>PT ปกติเสมอ</b> — จะถูกถ้าเป็นเด็กหญิง 12 ปี<b>เลือดกำเดาบ่อย ประจำเดือนมามาก</b> แม่เป็นเหมือนกัน และ VWF activity ต่ำ',
E='Vitamin C ละลายน้ำ ไม่ต้องใช้น้ำดี และเมื่อขาดเลือดออกจาก<b>ผนังหลอดเลือดเปราะ PT/aPTT จึงปกติ</b> — จะถูกถ้าเป็นเด็ก 3 ปีกินแต่นม UHT <b>เหงือกบวมเลือดออก ปวดขาจนไม่เดิน</b>'),
trap='เห็นเลือดออกง่ายแล้วเลือก <b>hemophilia</b> หรือสรุปว่าตับวายทันที — ดูแลปก่อน: <b>ยาวทั้ง PT และ aPTT + platelet ปกติ + น้ำดีคั่ง</b> คือขาด vitamin K จนกว่าจะพิสูจน์ด้วยการให้ยา',
summary=[
'แปลผล: <b>PT ยาวอย่างเดียว = factor VII หรือขาด vitamin K ระยะแรก · aPTT อย่างเดียว = VIII, IX, XI</b>',
'ยาวทั้งคู่: <b>ขาด vitamin K, ตับวาย, DIC, warfarin</b> แล้วใช้ platelet, fibrinogen และ factor V แยกต่อ',
'แยกตับวาย: <b>factor V ปกติเมื่อขาด vitamin K แต่ต่ำในตับวาย</b> เพราะตับสร้างเองโดยไม่ใช้ vitamin K',
'DIC: <b>platelet และ fibrinogen ต่ำ D-dimer สูง</b> มักป่วยหนัก จึงไม่เข้ากับทารกที่ CBC ปกติรายนี้',
'หลัง Kasai ให้ <b>วิตามิน A, D, E, K เสริม + นมที่มี MCT สูง + ursodeoxycholic acid</b> และตรวจระดับเป็นระยะ',
'Kasai ได้ผลดีที่สุดเมื่อทำ<b>ก่อนอายุราว 60 วัน</b> ถ้า bilirubin ไม่ลงต่ำกว่า 2 mg/dL ใน 3 เดือน เสี่ยงต้องปลูกถ่ายตับ',
'เลือดออกรุนแรงจากขาด vitamin K: <b>vitamin K IV ช้า ๆ ร่วมกับ FFP 10–15 mL/kg</b> เลี่ยงฉีดเข้ากล้ามขณะ PT ยาวมาก'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — น้ำดีคั่งกับ PT/aPTT ยาวโดยเกล็ดเลือดปกติตรงกลไกพอดี เว็บเติมว่า<b>ยังมี cholestasis หลังผ่าตัด</b>ให้เหตุชัด และแต่งช้อย B–E ในผู้ป่วยจริงต้องตรวจหาตับวายควบคู่ไปด้วย',
mnemonic='<b>"ไม่มีน้ำดี → ไม่มี ADEK → ขาด 2, 7, 9, 10 → PT นำ aPTT ตาม"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Cholestasis; Vitamin K deficiency); NASPGHAN/ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (2017)',
variants=[
'ทารก 5 สัปดาห์กินนมแม่ล้วน ไม่ได้ vitamin K แรกเกิด ซึม กระหม่อมโป่ง → <b>late VKDB มีเลือดออกในสมอง</b>',
'ทารกหลัง Kasai 2 เดือน ไข้ 39 °C เหลืองขึ้น อุจจาระซีดลง → <b>ascending cholangitis ให้ antibiotic IV</b>',
'ทารก biliary atresia ให้ vitamin K IV แล้ว INR ยัง 3.0 ซึม → <b>ตับวาย ประเมินปลูกถ่ายตับ</b>',
'เด็กหลัง Kasai 4 ปี ม้ามโต platelet 60,000 อาเจียนเป็นเลือด → <b>esophageal varices จาก portal hypertension</b>'])
P[K('x5')]=dict(
interp='เด็ก 7 ปีเป็นปอดบวม และ smear พบ<b>เม็ดเลือดแดงเกาะเป็นกลุ่ม (agglutination)</b> = มี <b>cold agglutinin</b> — ถามการส่งตรวจที่ยืนยันเชื้อซึ่งสร้าง antibody ชนิดนี้',
why='เด็กวัยเรียนเป็นช่วงที่ <b>Mycoplasma pneumoniae</b> ก่อปอดบวมบ่อย เชื้อทำให้ร่างกายสร้าง <b>IgM ต่อ I antigen</b> บนผิวเม็ดเลือดแดง IgM มีแขนจับหลายข้าง จึงยึดเซลล์เข้าหากันเป็นก้อนเมื่อเลือดเย็นลงในหลอด นี่คือ <b>agglutination</b> ต่างจาก <b>rouleaux</b> ที่เซลล์ซ้อนเรียงเหมือนเหรียญเพราะ fibrinogen หรือ globulin สูง และพบได้ในการอักเสบทั่วไป ส่ง <b>Mycoplasma IgM</b> หรือ PCR แล้วให้ macrolide เมื่ออาการเข้าได้ · ตรงคีย์ในไฟล์ที่ไฮไลต์ A โจทย์เดิมเขียน <b>"rouleaux formation"</b> เว็บแก้เป็น agglutination ให้ตรงกลไก',
wrong=dict(
B='ASO บอกว่าเพิ่งติด <b>group A streptococcus</b> ที่คอหรือผิวหนังมาไม่กี่สัปดาห์ ไม่ใช้หาเหตุปอดบวม — จะถูกถ้าเป็นเด็ก 7 ปี<b>ปัสสาวะสีน้ำล้างเนื้อ ตาบวม BP สูง</b> หลังเจ็บคอ 2 สัปดาห์ และ C3 ต่ำ',
C='Dengue NS1 ใช้ช่วง<b>ไข้ 1–5 วันแรก</b> dengue ไม่ทำให้เม็ดเลือดแดงเกาะกลุ่มหรือปอดบวมเป็นอาการเด่น — จะถูกถ้าเป็นเด็ก 7 ปีไข้สูงลอย 2 วัน หน้าแดง ปวดเมื่อย ไม่ไอ <b>tourniquet test บวก WBC 3,000</b>',
D='Cryptococcal antigen ใช้ในผู้ที่<b>ภูมิต้านทานจากเซลล์ต่ำ</b> พบน้อยมากในเด็กแข็งแรง — จะถูกถ้าเป็นวัยรุ่น 15 ปีติดเชื้อ HIV <b>CD4 40</b> ปวดหัวและอาเจียนมา 2 สัปดาห์ คอแข็งเล็กน้อย',
E='RSV เป็นเหตุหลักของ<b>bronchiolitis ในเด็กต่ำกว่า 2 ปี</b> และไม่กระตุ้น cold agglutinin — จะถูกถ้าเป็นทารก 4 เดือนน้ำมูก 3 วัน แล้ว<b>หอบ มี wheeze กับ crepitation ทั้งสองข้าง</b> ในฤดูฝน'),
trap='จำว่า<b>เม็ดเลือดแดงติดกัน = rouleaux = Mycoplasma</b> — สองภาพนี้คนละกลไก: ก้อนไม่เป็นระเบียบที่<b>หายเมื่ออุ่น</b>คือ cold agglutinin ส่วนเรียงเหมือนเหรียญที่<b>คลายเมื่อเติม NSS</b> คือ rouleaux',
summary=[
'Cold agglutinin พบใน <b>Mycoplasma (anti-I) และ EBV (anti-i)</b> แต่ไม่จำเพาะพอจะใช้วินิจฉัยเดี่ยว ๆ',
'เบาะแสจากเครื่อง CBC: <b>RBC ต่ำลวง MCV และ MCHC สูงลวง</b> อุ่นหลอดที่ 37 °C แล้วตรวจใหม่จะกลับเป็นปกติ',
'Rouleaux พบเมื่อ <b>ESR สูง: การติดเชื้อ การอักเสบ Kawasaki, myeloma</b> จึงไม่ชี้ไปที่เชื้อใดเชื้อหนึ่ง',
'ภาพโรค Mycoplasma: <b>อายุ ≥5 ปี ไข้ต่ำ ไอแห้งนาน ปวดหัว</b> และภาพรังสีดูแย่กว่าอาการ (walking pneumonia)',
'IgM ขึ้นราว<b>ปลายสัปดาห์แรก</b>และค้างได้หลายเดือน; PCR ไวกว่าในช่วงต้น แต่บวกได้ในเด็กที่เป็นพาหะ',
'ยาหลัก: <b>azithromycin 10 mg/kg วันแรก แล้ว 5 mg/kg วันที่ 2–5</b>; ไม่มีผนังเซลล์ β-lactam จึงไม่ได้ผล',
'ถ้าซีดหรือเหลืองร่วม: ส่ง <b>DAT (บวก C3), reticulocyte, LDH</b> ให้ความอบอุ่น และอุ่นเลือดก่อนให้ถ้าจำเป็น'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> หลังเว็บแก้โจทย์เป็น agglutination — ตรงกับ MDCU68 RoC ถ้าเป็น <b>rouleaux จริงตามต้นฉบับ จะไม่จำเพาะต่อ Mycoplasma</b> แต่อายุ 7 ปีกับปอดบวมก็ยังชี้เชื้อนี้ ช้อย B–E เว็บแต่งเอง',
mnemonic='<b>"ก้อน + เย็น = Cold agglutinin = Mycoplasma · เหรียญเรียง = Rouleaux = โปรตีนสูง"</b>',
guide='AAP Red Book 2024–2027 (Mycoplasma pneumoniae and Other Mycoplasma Species Infections); Nelson Textbook of Pediatrics 22nd ed. (Mycoplasma pneumoniae)',
variants=[
'เด็ก 8 ปีปอดบวม ได้ amoxicillin 3 วันไม่ดีขึ้น ยังเดินเล่นได้ ไอแห้งมาก → <b>เพิ่มหรือเปลี่ยนเป็น azithromycin</b>',
'เด็กไข้ 6 วัน ตาแดง ปากแดง smear เรียงเหมือนเหรียญ ESR 90 → <b>rouleaux จากการอักเสบของ Kawasaki</b>',
'เด็ก 9 ปีหลัง Mycoplasma 1 สัปดาห์ เดินเซ ซึม ชัก → <b>encephalitis ทำ MRI และตรวจ CSF</b>',
'เครื่องรายงาน MCHC 42 ในเด็กปอดบวมที่ไม่ซีด ทำอะไรก่อน → <b>อุ่นเลือดที่ 37 °C แล้วนับ CBC ซ้ำ</b>'])
save(P,'data_ped','zq67C4_02')
