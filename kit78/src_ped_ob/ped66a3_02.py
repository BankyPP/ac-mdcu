from _save import save,mkap
K=lambda n:'MDCU66|RoA|'+n
P={}
P[K('P2.21')]=dict(
interp='เด็ก 10 ปีไข้เฉียบพลันและชัก <b>CSF WBC 300 โปรตีน 90 น้ำตาล 10 เทียบเลือด 100</b> = น่าจะเป็น <b>bacterial meningitis</b> — ถามยาหลัก (backbone) ของการรักษาก่อนรู้เชื้อตามวัย',
why='อัตราน้ำตาล CSF ต่อเลือดคือ 10/100 = <b>0.1 (ปกติราว 0.6)</b> ชี้ไปทางแบคทีเรียแม้ WBC 300 ยังไม่สูงมาก ในเด็กเกิน 1 เดือนเชื้อหลักคือ <b>S. pneumoniae, N. meningitidis และ Hib</b> ยาแกนจึงต้องฆ่าได้ทั้งสามและผ่านเข้า CSF ได้พอ คือ <b>cefotaxime 200–300 mg/kg/วัน</b> หรือ ceftriaxone 100 mg/kg/วัน ในทางปฏิบัติให้ <b>vancomycin 60 mg/kg/วัน ร่วม</b> เผื่อ pneumococcus ดื้อ cephalosporin แต่ vancomycin เดี่ยวไม่คลุมแกรมลบ จึงไม่ใช่ยาแกน · ตรงคีย์ในไฟล์ที่ไฮไลต์ B <b>"Cefotaxime"</b> โดยช้อย C เดิมเป็น vancomycin',
wrong=dict(
A='Ampicillin เดี่ยวไม่พอ เพราะ <b>Hib และ pneumococcus จำนวนมากดื้อ</b> แต่ยังเป็นยาหลักของ Listeria — จะถูกถ้าเป็นเด็ก 10 ปีหลังปลูกถ่ายไต ไข้ คอแข็ง และ<b>เพาะ CSF ขึ้น Listeria monocytogenes</b>',
C='Gentamicin <b>ผ่านเข้า CSF ได้น้อย</b>และไม่คลุม pneumococcus จึงเป็นได้แค่ยาเสริม — จะถูกถ้าเป็นเด็ก 5 ปีกรวยไตอักเสบที่<b>แพ้ cephalosporin แบบ anaphylaxis</b> และ E. coli ไวต่อ gentamicin',
D='Amoxicillin กินได้<b>ระดับยาใน CSF ต่ำเกินไป</b> และห้ามใช้ยากินเริ่มรักษา meningitis — จะถูกถ้าเป็นเด็ก 4 ปีไข้ ปวดหู <b>แก้วหูแดงโป่ง</b> ตื่นดี คอไม่แข็ง เป็น acute otitis media',
E='Cloxacillin คลุมแค่ <b>MSSA และ streptococcus บางส่วน</b> ไม่คลุมแกรมลบที่ทำให้เกิด meningitis — จะถูกถ้าเป็นเด็ก 10 ปีไข้ ปวดเหนือเข่า กดเจ็บเฉพาะจุด <b>เพาะเลือดขึ้น MSSA</b> จาก osteomyelitis'),
trap='เห็น <b>WBC แค่ 300</b> แล้วคิดว่าเป็น viral meningitis หรือเลือก vancomycin เพราะจำว่าต้องใช้ — ให้ดู<b>น้ำตาลใน CSF เทียบเลือด</b>ก่อน แล้วจำว่า vancomycin เป็นยาที่<b>เพิ่มเข้าไป</b> ไม่ใช่ยาที่ใช้แทน cephalosporin',
summary=[
'CSF แบคทีเรีย: <b>WBC มักเกิน 1,000 PMN เด่น น้ำตาล &lt;40 หรืออัตราส่วน &lt;0.4 โปรตีน &gt;100</b> แต่ระยะต้นค่าอาจก้ำกึ่ง',
'ยาเริ่มต้นตามวัย: <b>&lt;1 เดือน ampicillin + cefotaxime · &gt;1 เดือน cefotaxime/ceftriaxone + vancomycin</b>',
'แก้ traumatic tap คร่าว ๆ: <b>หัก WBC 1 ตัวต่อ RBC 500–1,000 ตัว</b> RBC 100 ของข้อนี้จึงแทบไม่มีผลต่อการแปลผล',
'ห้าม LP ก่อนเมื่อ<b>ช็อก หายใจไม่คงที่ focal deficit หรือความดันในกะโหลกสูง</b> ให้เพาะเลือดแล้วเริ่มยาเลย',
'Dexamethasone ได้ประโยชน์ชัดใน <b>Hib เรื่องลดหูหนวก</b> ต้องให้ก่อนหรือพร้อมยาปฏิชีวนะ dose แรก',
'ระยะเวลาให้ยา: <b>meningococcus 5–7 วัน · Hib 7–10 วัน · pneumococcus 10–14 วัน</b> ถ้าไม่มีภาวะแทรกซ้อน',
'ผู้สัมผัสใกล้ชิดของ meningococcus: <b>rifampin 2 วัน หรือ ceftriaxone IM ครั้งเดียว</b>; ตรวจการได้ยินผู้ป่วยก่อนกลับ'],
opinion='เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> สำหรับคำว่ายาแกน — แต่ผู้ป่วยจริงต้องให้ <b>vancomycin ร่วมจนรู้ผลเพาะเชื้อ</b> (IDSA 2004, Red Book) ต้นฉบับมีช้อย vancomycin เดี่ยว เว็บเปลี่ยนเป็น gentamicin กันสับสน',
mnemonic='<b>"เกิน 1 เดือน = Cef + Vanc · ต่ำกว่า 1 เดือน = Ampi + Cef"</b>',
guide='IDSA Practice Guidelines for the Management of Bacterial Meningitis (2004); AAP Red Book 2024–2027; Nelson Textbook of Pediatrics 22nd ed. (Central Nervous System Infections)',
variants=[
'ทารก 10 วันไข้ ซึม CSF เป็นแบคทีเรีย ยาชุดแรกที่เหมาะสมที่สุด → <b>ampicillin + cefotaxime</b>',
'เด็ก 6 ปีไข้ ซึม CSF WBC 80 lymphocyte เด่น น้ำตาล 60 ชักซีกเดียว → <b>เพิ่ม acyclovir IV และส่ง HSV PCR</b>',
'เด็ก 4 ปีไข้ 3 สัปดาห์ ซึม CN VI palsy CSF น้ำตาลต่ำ lymphocyte เด่น → <b>TB meningitis</b>',
'เด็กใส่ VP shunt ไข้ ปวดหัว shunt ทำงานไม่ดี ยาเริ่มต้น → <b>vancomycin + ceftazidime หรือ cefepime</b>'])
P[K('P2.30')]=dict(
interp='เด็กปอดอักเสบ <b>Na 120, serum osm 256 แต่ urine osm 300 และ urine Na 60 โดย euvolemic</b> = น้ำเกินจาก ADH ที่ไม่ควรหลั่ง — ถามสาเหตุของ hyponatremia จากค่าปัสสาวะและปริมาตรน้ำ',
why='เมื่อ serum osm ต่ำถึง 256 ร่างกายปกติจะหยุดหลั่ง ADH จนปัสสาวะจางกว่า 100 แต่ที่วัดได้คือ <b>300 แปลว่าไตยังเก็บน้ำอยู่</b> ในปอดอักเสบ ADH หลั่งโดยไม่ขึ้นกับ osmolality ปริมาตรเลือดจึงเพิ่มเล็กน้อย ไตตอบสนองด้วยการขับ Na ทิ้ง ทำให้ <b>urine Na สูงเกิน 30 และไม่บวม</b> BUN 5 ที่ต่ำก็เข้ากับน้ำเจือจาง ก่อนสรุปต้องตัด <b>hypothyroidism, adrenal insufficiency และยาขับปัสสาวะ</b> ออก · ตรงคีย์ในไฟล์ที่ไฮไลต์ E <b>"SIADH"</b> เว็บเติม euvolemic กับ urine Na และแก้ BUN/Cr ให้ชัดขึ้น',
wrong=dict(
A='Dehydration กระตุ้น ADH เช่นกัน แต่ไตจะ<b>เก็บ Na จน urine Na ต่ำกว่า 20–30</b> และ BUN สูง — จะถูกถ้าเป็นเด็กไข้ อาเจียน กินแต่น้ำเปล่า <b>ปากแห้ง ชีพจรเร็ว Na 122 urine Na 10 BUN 28</b>',
B='Pseudohyponatremia วัด Na ได้ต่ำเพราะ<b>ไขมันหรือโปรตีนสูงมาก โดย serum osm ปกติ</b> แต่ข้อนี้ 256 ต่ำจริง — จะถูกถ้าเป็นเด็ก ALL ได้ L-asparaginase ที่มี <b>triglyceride 4,000 mg/dL Na 125 osm 287</b>',
C='Adrenal crisis มี urine Na สูงเหมือนกัน แต่จะ<b>ขาดน้ำ ความดันต่ำ K สูง น้ำตาลต่ำ</b> ขณะที่ K 3.5 ปกติ — จะถูกถ้าเป็นทารกชาย 2 สัปดาห์ช็อก ผิวคล้ำ <b>Na 118 K 7.2 น้ำตาล 35</b> จาก CAH',
D='Nephrotic syndrome เก็บทั้งน้ำและ Na จึง<b>บวมชัดและ urine Na ต่ำ</b> — จะถูกถ้าเป็นเด็ก 4 ปีหนังตาบวม ท้องมาน <b>albumin 1.5 urine protein 4+ Na 128 urine Na 8</b>'),
trap='เห็นเด็กไม่ยอมกินแล้วตอบ <b>dehydration</b> — ให้ใช้ <b>urine Na</b> ตัดสิน ถ้าขาดน้ำไตต้องหวงเกลือ และอย่าเข้าใจว่า urine osm 300 ต่ำ เพราะต้องเทียบกับที่ควรเป็นคือ<b>ต่ำกว่า 100</b> เมื่อเลือดจางขนาดนี้',
summary=[
'ถามเรียงสี่ข้อ: <b>osm ต่ำจริงไหม → urine osm &gt;100 ไหม → ปริมาตรน้ำเป็นอย่างไร → urine Na สูงหรือต่ำ</b>',
'เกณฑ์ SIADH: <b>serum osm &lt;275 · urine osm &gt;100 · urine Na &gt;30 · euvolemic</b> โดยไต ไทรอยด์ และ adrenal ปกติ',
'สาเหตุในเด็ก: <b>ปอดอักเสบ, meningitis, หลังผ่าตัด, ปวดหรือคลื่นไส้</b> และยาเช่น vincristine กับ carbamazepine',
'รักษา: <b>แก้โรคต้นเหตุและจำกัดน้ำ</b> เหลือราวครึ่งถึงสองในสามของ maintenance แล้วติดตาม Na เป็นระยะ',
'ชักหรือซึมจาก Na ต่ำ: <b>3% NaCl 3–5 mL/kg ใน 10–20 นาที</b> ให้ซ้ำได้ หยุดเมื่ออาการดีหรือ Na ขึ้นราว 5 mEq/L',
'ขึ้นช้าไว้ปลอดภัยกว่า: <b>ไม่เกิน 8–10 mEq/L ใน 24 ชั่วโมง</b> เพื่อไม่ให้เกิด osmotic demyelination syndrome',
'ป้องกันในเด็กนอนโรงพยาบาล: ใช้ <b>isotonic maintenance fluid ที่มี dextrose และ KCl</b> ตาม AAP 2018'],
opinion='เห็นด้วยกับคีย์ E <b>ความมั่นใจสูงตามค่าในเว็บ</b> ตรงแนว MDCU67 RoD — ต้นฉบับให้ <b>BUN/Cr 15/0.6 กับ HCO3 16</b> และไม่มี urine Na ทั้งยังไม่ยอมกิน จึงตัดขาดน้ำไม่ขาด เว็บปรับค่าเหล่านี้แล้ว',
mnemonic='<b>"SIADH = เลือดจาง ฉี่ข้น เกลือออก ไม่บวม ไม่แห้ง"</b>',
guide='AAP Clinical Practice Guideline: Maintenance Intravenous Fluids in Children (2018); European Clinical Practice Guideline on Hyponatraemia (2014); Nelson Textbook of Pediatrics 22nd ed. (Hyponatremia)',
variants=[
'เด็กปอดอักเสบ SIADH Na 116 กำลังชัก สิ่งที่ให้ทันทีหลังดูแลทางหายใจ → <b>3% NaCl IV bolus</b>',
'เด็กหลังผ่าตัดสมอง Na 124 urine Na 150 ปัสสาวะมาก ความดันต่ำ → <b>cerebral salt wasting ให้ NaCl ชดเชย</b>',
'เด็ก SIADH ไม่มีอาการ Na 127 ได้ 5%D/N/3 อยู่ ควรแก้อย่างไร → <b>หยุด hypotonic fluid และจำกัดน้ำ</b>',
'เด็ก DKA glucose 700 Na 126 serum osm 300 เหตุที่ Na ต่ำ → <b>น้ำตาลดึงน้ำออกจากเซลล์</b> ไม่ใช่ SIADH'])
P[K('P2.32')]=dict(
interp='เด็ก 3 ปีเลี้ยงไม่โต ปัสสาวะมาก อยากน้ำ <b>K 2.5 HCO3 30 urine Cl 60 และ urine Ca สูง</b> = ไตเสียเกลือแบบได้ loop diuretic — ถามโรค โดยต้องแยกจากกลุ่มที่<b>อาเจียนเสียกรด</b>',
why='มี alkalosis ร่วมกับอาเจียนจึงชวนคิดถึงกระเพาะอุดตัน ตัวแยกคือ <b>urine Cl</b> ถ้าเสีย Cl ทางอาเจียน ไตจะเก็บไว้จนต่ำกว่า 20 แต่ข้อนี้ 60 แปลว่า<b>เสียที่ไตเอง</b> ใน Bartter การดูด NaCl ที่ thick ascending limb เสีย ทำให้ไตสร้างความเข้มข้นไม่ได้ จึงมี <b>SG 1.004 ปัสสาวะมาก และกระหายน้ำ</b> Ca ที่ควรถูกดูดกลับตรงนี้ก็รั่วตาม ปริมาตรที่ลดไปกระตุ้น renin–aldosterone จน<b>ขับ K และ H มากขึ้น</b> เกิด K ต่ำกับ alkalosis · ตรงคีย์ในไฟล์ที่ไฮไลต์ A <b>"Barter\'s"</b> เว็บเติม polyuria และช้อย E',
wrong=dict(
B='Duodenal web อุดบางส่วน ทำให้อาเจียนเรื้อรังได้ แต่ Cl ที่เสียมาจากทางเดินอาหาร <b>urine Cl จึงต่ำ</b> — จะถูกถ้าเป็นเด็ก 1 ปี<b>อาเจียนมีน้ำดีหลังเริ่มอาหารข้น</b> film เห็น double bubble และมีลมในลำไส้ส่วนปลาย',
C='HPS ให้ hypochloremic alkalosis เหมือนกัน แต่เป็นใน<b>ทารก 3–6 สัปดาห์</b> และ urine Cl ต่ำ — จะถูกถ้าเป็นทารกชาย 4 สัปดาห์<b>อาเจียนพุ่งไม่มีน้ำดี หิวตลอด</b> US เห็นกล้ามเนื้อ pylorus หนา 5 mm',
D='Gastric outlet obstruction เสียกรดทางอาเจียน ไตจึงหวง Cl และ<b>ปัสสาวะเข้มข้น</b> ไม่ใช่ SG 1.004 — จะถูกถ้าเป็นเด็ก 8 ปีเคย<b>กลืนน้ำยากัดกร่อน</b> อาเจียนอาหารค้างมื้อก่อน urine Cl 8',
E='Proximal RTA เสีย HCO3 ที่ท่อไตส่วนต้น เลือดจึงเป็น <b>acidosis แบบ Cl สูง</b> ตรงข้ามกับ HCO3 30 — จะถูกถ้าเป็นเด็ก 2 ปีโตช้า ขาโก่งจาก Fanconi syndrome <b>HCO3 15 Cl 114 พบ glycosuria</b>'),
trap='เห็น<b>อาเจียน + K ต่ำ + Cl ต่ำ + HCO3 สูง</b>แล้วตอบ pyloric stenosis — ให้ดูอายุและ <b>urine Cl</b> ก่อน คนที่เสียกรดทางอาเจียนจะมี urine Cl ต่ำกว่า 20 และปัสสาวะเข้มข้น ไม่ใช่ปัสสาวะมากจนกระหายน้ำ',
summary=[
'Metabolic alkalosis แยกด้วย <b>urine Cl: &lt;20 เสียนอกไต แก้ได้ด้วย NSS · &gt;20–40 เสียที่ไตหรือฮอร์โมนเกิน</b>',
'Urine Cl สูงแล้วดู<b>ความดัน: ปกติ = Bartter, Gitelman, กำลังได้ diuretic · สูง = aldosterone เกินหรือ Liddle</b>',
'Bartter กับ Gitelman: <b>Ca ในปัสสาวะสูง เริ่มวัยทารกหรือเด็กเล็ก</b> เทียบกับ Ca ต่ำ Mg ในเลือดต่ำ เริ่มวัยรุ่น',
'เบาะแสก่อนคลอด: <b>polyhydramnios และคลอดก่อนกำหนด</b> เพราะทารกปัสสาวะมากตั้งแต่ในครรภ์ หลังเกิดจึงขาดน้ำเร็ว',
'ทำ <b>ultrasound ไตหา nephrocalcinosis</b> เพราะ Ca ในปัสสาวะสูงเรื้อรังทำให้ไตเสื่อมได้ในระยะยาว',
'รักษา: <b>เกลือ น้ำ และ KCl ทดแทน + NSAID (indomethacin)</b> ติดตามการโต creatinine และเลือดออกทางเดินอาหาร',
'<b>Pseudo-Bartter</b>: cystic fibrosis เสียเกลือทางเหงื่อ หรือแอบใช้ยาขับปัสสาวะ เลือดเหมือนกันแต่ไตไม่ผิดปกติ'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — urine Cl 60 กับ urine Ca สูงแยกจากช้อยกลุ่มอุดตันได้เด็ดขาด และสอดคล้องกับ MDCU67 RoD ในชีวิตจริงควรถาม<b>การได้ furosemide</b> เพราะให้ผลเลือดและปัสสาวะเหมือนกัน',
mnemonic='<b>"Bartter = ลาซิกซ์ในตัว (Ca รั่ว) · Gitelman = ไทอะไซด์ในตัว (Ca เก็บ Mg หาย)"</b>',
guide='ERKNet Consensus on Diagnosis and Management of Bartter Syndrome (Kidney Int 2021); Nelson Textbook of Pediatrics 22nd ed. (Bartter and Gitelman syndromes)',
variants=[
'ทารกชาย 5 สัปดาห์อาเจียนพุ่ง K 2.9 Cl 82 HCO3 36 สิ่งแรกก่อนผ่าตัด → <b>แก้น้ำและเกลือแร่ด้วย NSS + KCl</b>',
'วัยรุ่น 16 ปีเป็นตะคริวบ่อย K 2.8 Mg 1.2 ความดันปกติ urine Ca ต่ำ → <b>Gitelman syndrome</b>',
'ทารก 6 เดือนโตช้า ปอดอักเสบซ้ำ Na 125 K 2.6 HCO3 35 urine Cl 6 → <b>ตรวจ sweat chloride หา CF</b>',
'เด็ก 10 ปี BP 150/95 K 2.7 HCO3 32 renin ต่ำ aldosterone สูง → <b>primary aldosteronism</b>'])
P[K('P2.35')]=dict(
interp='ทารก GA 37 สัปดาห์<b>หนักเพียง 1,500 g</b> = SGA รุนแรง มี apnea และเขียว ช่วยหายใจแล้วดีขึ้น — ถามการตรวจแรก ต้องนึกถึงสาเหตุที่<b>พบบ่อย รู้ผลเร็ว และแก้ได้ทันที</b>',
why='น้ำหนักเฉลี่ยที่ 37 สัปดาห์อยู่ราว 2,800–2,900 g ทารก 1,500 g จึง<b>ต่ำกว่า P3 มาก</b> ตับมี glycogen น้อยและไขมันสะสมน้อย เมื่อขาดกลูโคสจากรกจึงเกิด <b>hypoglycemia</b> ได้ในชั่วโมงแรก สมองที่ขาดพลังงานกดศูนย์หายใจ เกิด <b>apnea เขียว ซึม หรือชัก</b> เมื่อดูแลทางหายใจแล้ว การเจาะน้ำตาลข้างเตียงใช้เวลาไม่ถึงนาทีและรักษาได้เลย ถ้า <b>&lt;40 mg/dL พร้อมอาการ</b> ให้ D10W 2 mL/kg IV แล้วตรวจ sepsis และสาเหตุอื่นต่อ · ตรงคีย์ในไฟล์ที่ไฮไลต์ A <b>"blood sugar"</b> เว็บเติมว่าช่วยหายใจแล้ว',
wrong=dict(
B='Blood gas บอกการแลกเปลี่ยนก๊าซ แต่ถ้าส่งอย่างเดียวจะ<b>พลาดน้ำตาลต่ำที่ทำร้ายสมอง</b> — จะถูกถ้าเป็นทารกที่ใส่เครื่องช่วยหายใจอยู่ น้ำตาล 75 แล้ว<b>อกขยับน้อยลง SpO2 ตก</b> ต้องดู PaCO2 เพื่อปรับเครื่อง',
C='Thyroid function ไม่ใช่การตรวจเร่งด่วน และ TSH <b>สูงตามธรรมชาติใน 24–48 ชั่วโมงแรก</b> — จะถูกถ้าเป็นทารก 3 สัปดาห์<b>เหลืองนาน ท้องผูก ลิ้นโต สะดือจุ่น</b> ร้องเสียงแหบ',
D='Karyotype ช่วยหาสาเหตุ SGA ได้แต่<b>ใช้เวลาหลายวัน</b>และไม่เปลี่ยนการรักษานาทีนี้ — จะถูกถ้าเป็นทารก SGA ที่อาการคงที่ น้ำตาลปกติ มี<b>ท้ายทอยนูน นิ้วซ้อน และ VSD</b>',
E='Bilirubin สูงมากทำให้ apnea ได้จาก kernicterus แต่<b>ไม่ใช่ปัญหาแรกในทารกที่ไม่เหลือง</b> — จะถูกถ้าเป็นทารกอายุ 18 ชั่วโมง<b>เหลืองถึงหน้าท้อง</b> แม่หมู่ O ลูกหมู่ A ดูดนมได้ดี'),
trap='เห็น apnea กับเขียวแล้วเลือก <b>blood gas</b> เพราะคิดว่าเป็นปัญหาปอด — ให้เทียบน้ำหนักกับ GA ก่อน 1,500 g ที่ 37 สัปดาห์คือ<b>ตัวเล็กผิดปกติ ไม่ใช่แค่คลอดก่อนกำหนด</b> คำใบ้นี้พาไปหาน้ำตาลเสมอ',
summary=[
'Apnea ในทารกใกล้ครบกำหนด<b>ผิดปกติเสมอ</b> หา hypoglycemia, sepsis, ชัก, เลือดออกในสมอง และยาที่แม่ได้',
'ลำดับ: <b>ช่วยหายใจ → glucose ข้างเตียง → ให้ความอบอุ่น</b> แล้วส่ง CBC, hemoculture, electrolyte, Ca และ gas',
'น้ำตาล &lt;40 พร้อมอาการ: <b>D10W 2 mL/kg IV แล้ว GIR 5–8 mg/kg/นาที</b> ตรวจซ้ำใน 15–30 นาทีหลังให้',
'SGA ที่ไม่มีอาการก็ต้องคัดกรอง: <b>กินนมใน 1 ชั่วโมงแรก แล้วเจาะน้ำตาลหลังกิน 30 นาที</b> ติดตามครบ 24 ชั่วโมง',
'Symmetric SGA (หัวเล็กด้วย) คิดถึง<b>โครโมโซมหรือติดเชื้อในครรภ์</b>; asymmetric คิดถึงรกเสื่อมหรือแม่ความดันสูง',
'ปัญหาที่มากับ SGA: <b>ตัวเย็น เลือดข้น Ca ต่ำ asphyxia</b> และ pulmonary hypertension จึงไม่ควรดูแค่น้ำตาล',
'Apnea of prematurity พบใน <b>GA &lt;34–35 สัปดาห์เป็นหลัก</b> จึงไม่ใช่คำอธิบายแรกของทารก 37 สัปดาห์'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ตรงหลักเดียวกับ MDCU67 RoC ที่เป็นทารก SGA เช่นกัน ต้นฉบับถามว่า <b>"ทำอะไรเป็นอย่างแรก"</b> ซึ่งในคนไข้จริงต้องช่วยหายใจก่อน เว็บจึงเติมประโยคนี้ให้ถามเฉพาะการตรวจ',
mnemonic='<b>"ตัวเล็ก + หยุดหายใจ = บีบ bag แล้วเจาะ DTX"</b>',
guide='AAP Clinical Report: Postnatal Glucose Homeostasis in Late-Preterm and Term Infants (2011); Cloherty and Stark\'s Manual of Neonatal Care 9th ed. 2023',
variants=[
'ทารก SGA ซึม น้ำตาล 22 mg/dL กำลังเปิดเส้นได้แล้ว ขั้นต่อไป → <b>D10W 2 mL/kg IV แล้วหยดต่อเนื่อง</b>',
'ทารก GA 29 สัปดาห์อายุ 3 วันหยุดหายใจเป็นพัก น้ำตาลและ septic workup ปกติ → <b>caffeine citrate</b>',
'ทารกครบกำหนด แม่ได้ meperidine 2 ชั่วโมงก่อนคลอด หายใจแผ่ว → <b>ช่วยหายใจด้วยแรงดันบวกก่อน</b>',
'ทารก SGA อายุ 6 ชั่วโมงผิวแดงคล้ำ สั่น น้ำตาล 68 แล้ว ควรตรวจอะไรต่อ → <b>venous hematocrit</b>'])
save(P,'data_ped','zq66A3_02')
