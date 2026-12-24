from _save import save,mkap
K=lambda n:'MDCU71|RoC|'+n
P={}
P[K('x19')]=dict(
interp='เด็กมี <b>hypercyanotic (tet) spell</b> ทำ <b>knee-chest และให้ O2 แล้วยังเขียว</b> — ถามขั้นต่อไปของการรักษาเฉียบพลัน ไม่ใช่ยาป้องกันระยะยาว',
why='Tet spell เกิดเมื่อ <b>RVOT ตีบมากขึ้นหรือ SVR ลด</b> เลือดดำจึงไหลขวาไปซ้ายเข้า aorta มากขึ้น O2 ต่ำและกรดในเลือดกระตุ้นศูนย์หายใจให้หอบ เลือดดำกลับหัวใจเพิ่ม แล้วยิ่งเขียว ท่า knee-chest <b>เพิ่ม SVR</b> ดันเลือดไปปอด ถ้าไม่พอให้ <b>morphine 0.1 mg/kg</b> IV, IM หรือ SC เพื่อสงบเด็กและลดการหอบที่ดึงเลือดดำกลับ จากนั้นให้น้ำ 10–20 mL/kg, NaHCO3 1 mEq/kg, phenylephrine หรือ beta-blocker IV ตามลำดับ · ตรงคีย์ในไฟล์ที่จด <b>"for sedation"</b> และลำดับ <b>"Knee-chest → O2 → Morphine → HCO3"</b>',
wrong=dict(
B='Propranolol กินลดการเกร็งของ RVOT แต่<b>ออกฤทธิ์ช้า ใช้กันซ้ำ</b> เด็กที่กำลังเขียวและหอบก็กินไม่ได้ — จะถูกถ้าเป็นทารก TOF 3 เดือนที่ <b>spell หยุดแล้ว</b> และกำลังรอผ่าตัด',
C='Digoxin <b>เพิ่มแรงบีบหัวใจ</b> ทำให้ RVOT ตีบมากขึ้น spell จึงแย่ลง — จะถูกถ้าเป็นทารก VSD ขนาดใหญ่ที่<b>หัวใจวาย</b> ได้ diuretic กับ ACE inhibitor แล้วยังหอบและโตช้า',
D='Furosemide <b>ลด preload</b> เลือดไปปอดยิ่งน้อย ขณะที่ spell ต้องการน้ำเพิ่ม — จะถูกถ้าเป็นทารก 2 เดือน VSD ขนาดใหญ่ หอบ ตับโต <b>เลือดคั่งในปอด</b> แต่ไม่เขียว',
E='Nitroprusside ขยายหลอดเลือดแดง <b>ทำให้ SVR ลด</b> เลือดขวาไปซ้ายยิ่งมากและอันตราย — จะถูกถ้าเป็นเด็กหลังผ่าตัด <b>coarctation</b> ความดันสูงวิกฤตที่คุมด้วย esmolol ไม่พอ'),
trap='จำได้ว่า propranolol ใช้ใน tet spell แล้วเลือกทันที — ช้อยเขียนชัดว่าเป็น<b>ยากินเพื่อป้องกันระยะยาว</b> ตอนกำลัง spell ให้ไล่ <b>ท่า → O2 → morphine → น้ำ/HCO3 → เพิ่ม SVR</b> และห้ามให้ยาที่ลด SVR',
summary=[
'กลไก: <b>RVOT ตีบ + SVR ต่ำ → right-to-left shunt เพิ่ม</b>; ขณะ spell เสียง ejection murmur จะเบาลงหรือหาย',
'พบบ่อยอายุ <b>2–4 เดือนถึง 2 ปี</b> มักเป็นตอนเช้า หลังร้อง กินนม เบ่งถ่าย หรือเมื่อขาดน้ำและมีไข้',
'ขั้นแรก: <b>จัดท่า knee-chest, ให้แม่อุ้มปลอบ, O2</b> และเลี่ยงหัตถการที่ทำให้ร้อง เช่น เจาะเลือดซ้ำ ๆ',
'Morphine <b>0.1 mg/kg</b> เฝ้าการหายใจ; ทางเลือกคือ ketamine 1–2 mg/kg IV ซึ่งช่วยเพิ่ม SVR ได้ด้วย',
'ไม่ดีขึ้น: <b>NSS 10–20 mL/kg → NaHCO3 1 mEq/kg → phenylephrine</b> และ propranolol หรือ esmolol IV',
'ดื้อทุกวิธี: <b>ใส่ท่อ ดมยาสลบ และผ่าตัด BT shunt หรือแก้ไข TOF ด่วน</b>; ECMO เป็นทางเลือกสุดท้าย',
'ป้องกัน: <b>propranolol กิน แก้ iron deficiency ไม่ให้ขาดน้ำ</b> และการเคยมี spell เป็นข้อบ่งชี้ให้ผ่าตัดเร็ว'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์ ต้นฉบับมี <b>Bicarbonate</b> ซึ่งเป็นขั้นหลัง morphine ตามลำดับที่จด เว็บจึงเปลี่ยนเป็น digoxin เพื่อเลี่ยงการถกเถียง ปัจจุบันหลายแห่งใช้ ketamine หรือ fentanyl แทน morphine ได้',
mnemonic='<b>"เข่าชิดอก → O2 → Morphine → น้ำ + HCO3 → Phenylephrine → Beta-block → ผ่า"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Tetralogy of Fallot); Park’s Pediatric Cardiology for Practitioners 7th ed. (Hypoxic spell)',
variants=[
'ทารก TOF เขียวหลังได้ morphine และน้ำแล้วยังไม่ดีขึ้น ต้องเพิ่ม SVR → <b>phenylephrine IV</b>',
'ทารก TOF 5 เดือน Hb 9 MCV 62 มี spell บ่อย นอกจากวางแผนผ่าตัดแล้ว → <b>ให้ธาตุเหล็กรักษา</b>',
'เด็ก TOF ที่ไม่ได้ผ่าตัด นั่งยองหลังวิ่ง อธิบายกลไกอย่างไร → <b>เพิ่ม SVR ลด right-to-left shunt</b>',
'ทารกแรกเกิดเขียว SpO2 65% ให้ O2 แล้วไม่ขึ้น ปอดใส → <b>เริ่ม prostaglandin E1 แล้วทำ echo</b>'])
P[K('x20')]=dict(
interp='เด็ก <b>acute hepatitis</b> มีผลเลือดห้าอย่าง — ถามค่าที่บอกว่า<b>ตับเสียหน้าที่รุนแรงที่สุด</b> ต้องแยกค่าที่บอกเซลล์บาดเจ็บออกจากค่าที่บอกการสังเคราะห์',
why='ตับสร้าง clotting factor เกือบทุกตัว โดย <b>factor VII มี half-life ราว 6 ชั่วโมง</b> PT/INR จึงยาวขึ้นใน 1 วันเมื่อตับเริ่มวาย ใน acute hepatitis <b>INR ≥2.0</b> ที่ไม่ดีขึ้นหลัง vitamin K หรือ ≥1.5 ร่วมกับ encephalopathy เข้าเกณฑ์ <b>pediatric acute liver failure</b> ส่วน albumin มี half-life ราว 2–3 สัปดาห์ จึงลดช้า · คีย์ในไฟล์ตอบ Albumin 3 เพราะจดว่า <b>"ดีจาก synthetic func."</b> และมอง PT 2.5 ว่า <b>"ไม่ prolong"</b> แต่เว็บตอบ C เพราะแปลเป็น <b>INR 2.5</b> ซึ่งยาวชัดและเปลี่ยนเร็วกว่า',
wrong=dict(
A='AST/ALT บอก<b>เซลล์ตับบาดเจ็บ ไม่ใช่หน้าที่ตับ</b> และค่าที่ลดลงอาจเกิดจากเซลล์ตายหมด — <b>ไม่มีสถานการณ์ใดที่ 300 รุนแรงกว่า INR 2.5</b> เพราะ hepatitis A ที่หายเองก็สูงหลักพันได้',
B='Albumin เป็นการสังเคราะห์จริง แต่ 3 g/dL <b>ต่ำเพียงเล็กน้อย</b>และลดจากการอักเสบได้ — จะถูกถ้าเป็นเด็ก<b>ตับแข็งเรื้อรัง ท้องมาน</b> INR 1.1 AST/ALT เกือบปกติ มี albumin เป็นค่าเดียวที่ผิดชัด',
D='Bilirubin 6 พบได้ใน<b>ตับอักเสบทั่วไปที่หายเอง</b> และสูงจาก hemolysis ได้ — จะถูกถ้าเป็นทารก <b>biliary atresia หลังผ่าตัด Kasai 3 เดือน</b> INR ปกติ ค่าที่ยังสูงนี้บอกว่าน้ำดีไม่ไหล',
E='ALP ในเด็กสูงจาก<b>กระดูกที่กำลังโต</b> 400 U/L จึงอาจปกติตามวัย — <b>ไม่มีสถานการณ์ใดที่ ALP บอกความรุนแรงของ hepatitis</b> เพราะไม่สะท้อนการสังเคราะห์ของตับ'),
trap='เห็น AST/ALT สูงแล้วคิดว่ารุนแรง หรือเลือก albumin เพราะจำว่าเป็น synthetic function — ให้คิดต่อว่าโรค<b>เฉียบพลันหรือเรื้อรัง</b>: <b>เฉียบพลันดู INR เรื้อรังดู albumin</b> และดูว่า 2.5 เป็น INR ไม่ใช่วินาที',
summary=[
'หน้าที่ตับ: <b>INR, albumin, glucose, ammonia</b> · การบาดเจ็บ: AST, ALT · น้ำดี: ALP, GGT, direct bilirubin',
'PALF: <b>INR ≥1.5 ร่วม encephalopathy หรือ ≥2.0 แม้ไม่มี</b> โดยไม่ดีขึ้นหลัง vitamin K และไม่มีโรคตับเรื้อรังมาก่อน',
'สัญญาณแย่: <b>INR สูงขึ้นขณะ AST/ALT ลดลง ตับเล็กลง bilirubin สูงขึ้น</b> = เซลล์ตับเหลือน้อยมาก',
'ให้ <b>vitamin K IV</b> แล้วตรวจ INR ซ้ำ: ดีขึ้น = ขาด vitamin K จากน้ำดีคั่ง; ไม่ดีขึ้น = ตับสร้างไม่ได้',
'ไม่ให้ FFP เพื่อแก้ตัวเลข เพราะ<b>บดบังการติดตาม INR</b> ให้เฉพาะเมื่อมีเลือดออกหรือก่อนทำหัตถการ',
'ต้องเฝ้า: <b>น้ำตาลต่ำ สมองบวม ติดเชื้อ ไตวาย</b>; เจาะ glucose บ่อยและเลี่ยงยากดประสาทที่บังอาการซึม',
'สาเหตุสำคัญ: <b>paracetamol, ไวรัส, Wilson disease, autoimmune, metabolic</b>; ติดต่อศูนย์ปลูกถ่ายตับเร็ว'],
opinion='เห็นด้วยกับคำตอบเว็บ C ไม่เห็นด้วยกับคีย์ที่ตอบ albumin <b>ความมั่นใจปานกลางถึงสูง</b> — ต้นฉบับเขียนแค่ "PT 2.5" ไม่มีหน่วย ถ้าอ่านเป็น <b>INR 2.5</b> ถือว่ารุนแรงชัด ส่วนคีย์มองว่าไม่ยาวจึงเลือก albumin ซึ่งเปลี่ยนช้าและต่ำเพียงเล็กน้อย',
mnemonic='<b>"เฉียบพลันดู INR (ชั่วโมง) · เรื้อรังดู Albumin (สัปดาห์) · AST/ALT บอกแค่เจ็บ"</b>',
guide='NASPGHAN Position Paper: Diagnosis and Management of Pediatric Acute Liver Failure (2022); Nelson Textbook of Pediatrics 22nd ed. (Fulminant Hepatic Failure)',
variants=[
'เด็ก hepatitis A วันที่ 7 ซึม สับสน INR 3 ALT ลดจาก 3,000 เหลือ 400 → <b>acute liver failure ย้าย ICU</b>',
'ทารกน้ำดีอุดตัน INR 2.4 ให้ vitamin K แล้วเหลือ 1.1 ใน 1 วัน → <b>ขาด vitamin K ไม่ใช่ตับวาย</b>',
'วัยรุ่นกิน paracetamol 15 g เมื่อ 10 ชั่วโมงก่อน ALT เริ่มสูง → <b>เริ่ม N-acetylcysteine ทันที</b>',
'เด็ก 12 ปีตับวาย hemolysis Coombs ลบ ALP ต่ำผิดปกติ → <b>Wilson disease ปรึกษาปลูกถ่ายตับ</b>'])
P[K('x21')]=dict(
interp='เด็ก 4 ปี <b>U:L ratio 1.4 (ปกติวัยนี้ราว 1.2) แขนขาสั้น mental age 4 ปี = สติปัญญาสมวัย</b> — ใช้สัดส่วนร่างกายกับพัฒนาการแยกโรคเตี้ยไม่สมส่วน',
why='U:L ratio แรกเกิดราว 1.7 แล้วลดเพราะขาโตเร็วกว่าลำตัว เหลือราว <b>1.3 ที่ 3 ปี 1.2 ที่ 4 ปี และ 1.0 ใกล้ 10 ปี</b> ค่า 1.4 จึง<b>สูงเกินวัย แปลว่าขาสั้น</b> Achondroplasia เกิดจาก <b>FGFR3</b> ทำงานเกิน ยับยั้ง chondrocyte ที่ growth plate กระดูกยาวจึงสั้นโดยเฉพาะต้นแขนและต้นขา ส่วนลำตัวยาวใกล้ปกติและ<b>สติปัญญาปกติ</b> · ตรงคีย์ในไฟล์ที่ไฮไลต์ Achondroplasia แต่ตีกรอบ rickets ด้วย และจด <b>"U/L↑ short limbs: ricket, achondroplasia, precocious puberty"</b> เว็บจึงตัดช้อย rickets ออก',
wrong=dict(
A='Marfan <b>ขายาวกว่าลำตัว</b> U:L จึงต่ำกว่าวัย ตรงข้ามกับโจทย์ — จะถูกถ้าเป็นเด็ก 10 ปีตัวสูง นิ้วยาว arm span มากกว่าความสูง <b>เลนส์ตาเคลื่อน U:L 0.8</b>',
C='Scoliosis ทำให้<b>ลำตัวสั้นลง</b> U:L จึงต่ำ ไม่ใช่สูง — จะถูกถ้าเป็นเด็กหญิง 12 ปีไหล่ไม่เท่ากัน ก้มตัวแล้วเห็น <b>rib hump</b> ลำตัวดูสั้นแต่ขายาวปกติ',
D='Down syndrome ตัวเตี้ยได้แต่<b>mental age ต่ำกว่าอายุจริง</b> และมีหน้าตาจำเพาะ — จะถูกถ้าเป็นเด็ก 4 ปีพูดได้คำเดียว <b>หน้าแบน ตาเฉียงขึ้น ลายมือเส้นเดียว</b> และมี AVSD',
E='Klinefelter (47,XXY) <b>ขายาว U:L ต่ำ</b> และมักรู้ตอนวัยรุ่น — จะถูกถ้าเป็นชาย 15 ปีตัวสูง ขายาว <b>อัณฑะเล็กแข็ง เต้านมโต</b> และมีปัญหาการอ่านหนังสือ'),
trap='จำว่าค่าปกติคือ 1 แล้วเห็น 1.4 จึงคิดว่าสูงทุกอายุ หรืออ่านกลับทิศ — ให้<b>เทียบกับอายุก่อน</b> แล้วจำว่า <b>U:L สูง = ขาสั้น, U:L ต่ำ = ขายาวหรือลำตัวสั้น</b> ส่วน mental age ใช้ตัด Down และ hypothyroidism',
summary=[
'U:L ตามวัย: <b>แรกเกิด 1.7 · 2 ปี 1.4 · 3 ปี 1.3 · 4 ปี 1.2 · ราว 10 ปี 1.0</b> · ผู้ใหญ่ราว 0.9–1.0',
'วัด: <b>lower segment = ขอบบน pubic symphysis ถึงพื้น</b>; upper segment = ความสูงลบ lower segment',
'U:L สูง: <b>achondroplasia, rickets, hypothyroidism ที่ไม่ได้รักษา, precocious puberty</b> ที่ growth plate ปิดเร็ว',
'U:L ต่ำ: <b>Marfan, Klinefelter, homocystinuria</b> จากขายาว · scoliosis, spondyloepiphyseal dysplasia จากลำตัวสั้น',
'Achondroplasia: <b>หน้าผากโหนก สันจมูกแบน trident hand ขาโก่ง lumbar lordosis</b> และรอบศีรษะโตกว่าวัย',
'พันธุกรรม: <b>FGFR3 แบบ AD ราว 80% เป็น mutation ใหม่</b> สัมพันธ์กับอายุพ่อมาก; พ่อหรือแม่เป็น เสี่ยงลูก 50%',
'เฝ้าระวัง: <b>foramen magnum stenosis, sleep apnea</b>, หูชั้นกลางอักเสบ และ spinal stenosis; vosoritide ช่วยเพิ่มความสูง'],
opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ตรงคีย์หลัก ต้นฉบับมีช้อย <b>rickets</b> ซึ่ง U:L สูงและสติปัญญาปกติได้เหมือนกัน ส่วน hypothyroid จะมีพัฒนาการช้าด้วย เว็บเปลี่ยนสองช้อยนี้และเติม short limbs จึงเหลือคำตอบเดียว',
mnemonic='<b>"U:L สูง = ขาสั้น (Achondro) · U:L ต่ำ = ขายาว (Marfan, Klinefelter)"</b>',
guide='AAP Clinical Report: Health Supervision for People With Achondroplasia (2020); Nelson Textbook of Pediatrics 22nd ed. (Disorders Involving Transmembrane Receptors)',
variants=[
'เด็ก 2 ปี U:L สูง ขาโก่ง ข้อมือบวม ALP สูง phosphate ต่ำ → <b>rickets ตรวจ 25-OH vitamin D และ PTH</b>',
'เด็ก 5 ปีเตี้ย U:L สูง ท้องผูก ผิวแห้ง เรียนช้า bone age ช้ามาก → <b>hypothyroidism ตรวจ TSH, FT4</b>',
'ทารก achondroplasia 6 เดือนหยุดหายใจขณะหลับ ขาเกร็ง → <b>MRI ดู foramen magnum stenosis</b>',
'ทารกแขนขาสั้นมาก อกเล็ก หายใจไม่ไหวตั้งแต่เกิด FGFR3 ผิดปกติ → <b>thanatophoric dysplasia</b>'])
P[K('x22')]=dict(
interp='เด็กไข้ <b>ข้อเดียวปวดบวมแดงร้อน น้ำไขข้อ WBC 50,000 PMN 75%</b> = <b>acute bacterial (septic) arthritis</b> จนกว่าจะพิสูจน์ว่าไม่ใช่ — ถามยาที่ให้ร่วมกับการระบายข้อ',
why='หนองในข้อปล่อยเอนไซม์และเพิ่มความดัน <b>ทำลาย cartilage ได้ในไม่กี่วัน</b> จึงต้องระบายพร้อมให้ <b>IV antibiotic</b> ทันทีหลังเก็บ blood culture และน้ำไขข้อ เชื้อหลักทุกวัยคือ <b>S. aureus</b> จึงเริ่ม cloxacillin หรือ cefazolin ส่วนเด็ก 6 เดือน–4 ปีคิดถึง <b>Kingella kingae</b> ด้วย ค่า WBC ≥50,000 และ PMN เด่นชวนให้คิดถึงแบคทีเรีย แม้ <b>JIA มีค่าซ้อนกันได้</b> แต่ผลเสียของการรอมากกว่า จึงรักษาไปก่อน · ตรงคีย์ในไฟล์ซึ่งจด <b>"bac. arthritis"</b> และขีด IV antibiotic แต่ใส่เครื่องหมาย ? ไว้',
wrong=dict(
B='ยากินใช้<b>ต่อจาก IV</b> เมื่ออาการและ CRP ดีขึ้นแล้ว ไม่ใช่เริ่มต้นขณะไข้และข้อยังมีหนอง — จะถูกถ้าเป็นเด็ก septic arthritis ที่ระบายและได้ IV มา 4 วัน <b>ไข้ลง CRP ลดชัด กินยาได้ดี</b>',
C='ฉีด steroid เข้าข้อที่ติดเชื้อทำให้<b>เชื้อลุกลาม</b> — จะถูกถ้าเป็นเด็กหญิง 3 ปีเข่าบวม 2 เดือน<b>ไม่มีไข้ ตัดการติดเชื้อแล้ว</b> เป็น oligoarticular JIA ที่ไม่ดีขึ้นหลังได้ NSAID',
D='NSAID ลดปวดแต่<b>ไม่ฆ่าเชื้อ</b>และบังอาการได้ — จะถูกถ้าเป็นเด็กชาย 5 ปีปวดสะโพกหลังเป็นหวัด <b>ไม่มีไข้ เดินกะเผลกได้</b> CRP ปกติ เป็น transient synovitis',
E='Methotrexate กดภูมิและ<b>ออกฤทธิ์ช้าเป็นสัปดาห์</b> อันตรายขณะติดเชื้อ — จะถูกถ้าเป็นเด็ก 10 ปี<b>ข้ออักเสบสมมาตร 6 ข้อขึ้นไป นาน 3 เดือน</b> เป็น polyarticular JIA ที่ตัดการติดเชื้อแล้ว'),
trap='ลังเลเพราะ PMN 75% ไม่ถึง 90% แล้วคิดถึง JIA จึงเลือก NSAID หรือ steroid — ในเด็ก<b>ไข้กับข้อเดียวบวมร้อน</b> ให้ถือว่า <b>ติดเชื้อไว้ก่อน</b> และ Gram stain ลบไม่ตัดโรค เพราะเพาะเชื้อไม่ขึ้นได้บ่อย',
summary=[
'น้ำไขข้อ: <b>ปกติ WBC &lt;200 · อักเสบ 2,000–50,000 · ติดเชื้อมัก &gt;50,000 PMN &gt;75–90%</b> แต่ค่าซ้อนกันได้',
'เชื้อ: <b>S. aureus ทุกวัย · Kingella 6 เดือน–4 ปี · GBS และ gram-negative ในแรกเกิด · gonococcus ในวัยรุ่น</b>',
'ยาเริ่มต้น: <b>cloxacillin หรือ cefazolin</b>; เสี่ยง MRSA หรือช็อกใช้ vancomycin; วัยรุ่นสงสัยหนองในใช้ ceftriaxone',
'สะโพก Kocher: <b>ไข้ &gt;38.5 °C ลงน้ำหนักไม่ได้ ESR &gt;40 WBC &gt;12,000</b> ยิ่งครบยิ่งน่าเป็น septic hip',
'<b>Septic hip เป็นภาวะเร่งด่วน</b> ต้องผ่าตัดระบาย เพราะความดันในข้อทำให้หัว femur ขาดเลือดตายได้',
'เปลี่ยนเป็นยากินเมื่อ <b>ไข้ลงและ CRP ลดลง</b>; รวมทั้งหมดราว 2–3 สัปดาห์ถ้าตอบสนองเร็วและไม่มี osteomyelitis',
'ข้อไม่ดีขึ้นใน 48–72 ชั่วโมง → <b>MRI หา osteomyelitis หรือฝีข้างเคียง</b> และทบทวนการระบายกับเชื้อ'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์ แม้คีย์ใส่ ? เพราะค่าอยู่<b>คาบเส้นกับ JIA</b> เว็บเติมไข้ ข้อเดียว และการระบายหนอง ทำให้เข้ากับ septic arthritis ชัด และตรงหลัก PIDS/IDSA 2023',
mnemonic='<b>"ไข้ + ข้อเดียวร้อน = เจาะ ระบาย IV ก่อน · JIA ไว้ทีหลัง"</b>',
guide='PIDS/IDSA Guideline: Diagnosis and Management of Acute Bacterial Arthritis in Pediatrics (2023); Nelson Textbook of Pediatrics 22nd ed. (Septic Arthritis)',
variants=[
'เด็ก 2 ปีไข้ต่ำ เข่าบวม เพาะเชื้อธรรมดาไม่ขึ้น ไปสถานรับเลี้ยงเด็ก → <b>Kingella kingae ส่ง PCR</b>',
'ทารก 3 สัปดาห์ไม่ขยับขาซ้าย ร้องเมื่อเปลี่ยนผ้าอ้อม US สะโพกมีน้ำ → <b>ผ่าระบาย septic hip ด่วน</b>',
'วัยรุ่นมีเพศสัมพันธ์ เข่าบวม ตุ่มหนองที่มือ เอ็นอักเสบ → <b>disseminated gonococcal ให้ ceftriaxone</b>',
'เด็ก 8 ปีปวดข้อใหญ่ย้ายที่หลังเจ็บคอ 3 สัปดาห์ มี murmur ใหม่ → <b>rheumatic fever ทำ echo</b>'])
P[K('x23')]=dict(
interp='เด็กไข้ 2 สัปดาห์ ปวด 2 ข้อ ผื่นขึ้นลงตามไข้ ดูเหมือน <b>systemic JIA</b> แต่ <b>เกล็ดเลือดต่ำ</b>ซึ่งไม่เข้ากัน — ถามสิ่งที่ต้องทำก่อนเริ่มรักษา',
why='Systemic JIA อักเสบรุนแรงจาก IL-1/IL-6 จึงควรมี <b>WBC และ platelet สูง</b> ถ้า platelet ต่ำต้องคิดถึง <b>acute leukemia</b> ที่ blast แทนที่ไขกระดูกและทำให้ปวดกระดูกหรือข้อ อีกเหตุคือ <b>macrophage activation syndrome (MAS)</b> การตรวจ bone marrow ช่วยแยกทั้งสองอย่าง และต้องทำ<b>ก่อนให้ steroid</b> เพราะ steroid ฆ่า lymphoblast บางส่วน ทำให้วินิจฉัยช้าและแบ่งความเสี่ยงผิด · ตรงคีย์ในไฟล์ที่ขีด Bone marrow จด <b>"ddx tumor"</b> และเขียนข้าง thrombocytopenia ว่า <b>"มันควร thrombocytosis"</b>',
wrong=dict(
B='Steroid ใช้รักษา systemic JIA ได้ แต่<b>ให้ก่อนตัด leukemia จะบังโรค</b> — จะถูกถ้าเป็นเด็กที่ยืนยัน systemic JIA และ<b>ไขกระดูกไม่มี blast</b> แล้วทรุดด้วย ferritin 12,000 fibrinogen ต่ำ (MAS)',
C='NSAID บังอาการ และนัดห่าง 1 เดือนทำให้<b>มะเร็งวินิจฉัยช้า</b> ทั้งยังเสี่ยงเลือดออกเมื่อเกล็ดเลือดต่ำ — จะถูกถ้าเป็นเด็ก 3 ปีเข่าบวมข้อเดียว 2 เดือน <b>ไม่มีไข้ CBC และ film ปกติ</b>',
D='การให้เกล็ดเลือดแก้เฉพาะตัวเลข <b>ไม่ได้หาสาเหตุ</b> และโจทย์ไม่มีเลือดออก — จะถูกถ้าเป็นเด็ก leukemia <b>platelet 8,000</b> หรือกำลังมีเลือดออกมาก ต้องป้องกันเลือดออกในสมอง',
E='Methotrexate กดไขกระดูกและ<b>เป็นยารักษา leukemia ด้วย</b> จึงบังโรคได้ — จะถูกถ้าเป็นเด็ก 11 ปี<b>ข้ออักเสบสมมาตรหลายข้อ 4 เดือน</b> RF บวก platelet สูง เป็น polyarticular JIA'),
trap='เห็น<b>ไข้ ผื่นมา ๆ หาย ๆ และปวดข้อ</b>ครบสามอย่างแล้วเริ่ม steroid ทันที — ต้องอ่าน CBC ด้วย: JIA ที่อักเสบควรมีเกล็ดเลือดสูง ถ้า<b>ต่ำหรือแค่ปกติทั้งที่ ESR สูงมาก</b> ให้หา leukemia ก่อน',
summary=[
'Systemic JIA: <b>ไข้ ≥2 สัปดาห์ขึ้นวันละ 1–2 ยอด + ผื่น salmon-pink มาตามไข้ + ข้ออักเสบ</b> ± ต่อมน้ำเหลืองและม้ามโต',
'แลปที่ควรเป็น: <b>WBC สูง platelet สูง ESR/CRP สูง ferritin สูง</b> ซีดจากการอักเสบ; RF และ ANA มักลบ',
'ชวนคิด leukemia: <b>cytopenia, blast, LDH หรือ uric acid สูง ปวดกลางคืน ปวดกระดูกเกินที่ตรวจพบ</b>',
'<b>Film เลือดปกติไม่ตัด leukemia</b> เพราะ ALL บางรายมีข้อปวดนำโดยยังไม่พบ blast ในเลือด จึงต้องดูไขกระดูก',
'MAS: <b>ไข้ไม่ลง ferritin สูงมาก platelet, fibrinogen และ ESR ลด</b> ตับอักเสบ TG สูง; ให้ steroid ขนาดสูง ± anakinra',
'รักษา systemic JIA ปัจจุบัน: <b>IL-1 หรือ IL-6 inhibitor ตั้งแต่ต้น</b> เพื่อลดการใช้ steroid ระยะยาวและผลข้างเคียง',
'ALL: ปวดกระดูกหรือข้อพบราว <b>1 ใน 4 ขึ้นไป</b>; วินิจฉัยได้เมื่อพบ lymphoblast ในไขกระดูก ≥20–25%'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์ที่จดว่าต้องแยก tumor ในทางปฏิบัติควรส่ง <b>peripheral blood smear, LDH, uric acid, ferritin</b> ไปพร้อมกัน เว็บเติมคำว่า before treatment ให้ชัดว่าถามขั้นก่อนให้ยา',
mnemonic='<b>"JIA เกล็ดเลือดต้องสูง · ต่ำ = Leukemia หรือ MAS → เจาะไขกระดูกก่อน steroid"</b>',
guide='EULAR/PReS Recommendations for Still’s Disease (2024); Nelson Textbook of Pediatrics 22nd ed. (Juvenile Idiopathic Arthritis; The Leukemias)',
variants=[
'เด็กไข้ทุกเย็น 3 สัปดาห์ ผื่นชมพูตามไข้ platelet 720,000 ตัดการติดเชื้อและมะเร็งแล้ว → <b>systemic JIA</b>',
'เด็ก systemic JIA ไข้สูงไม่ลง ESR ลดลงทันที platelet 90,000 ferritin 15,000 → <b>MAS ให้ steroid ขนาดสูง</b>',
'เด็ก 5 ปีปวดขาจนตื่นกลางคืน ซีด film พบ blast ก่อนเริ่มยา → <b>เฝ้า tumor lysis และย้ายศูนย์มะเร็ง</b>',
'เด็กได้ prednisolone จากคลินิก 1 สัปดาห์ ข้อหายปวด แต่ยังซีด → <b>คิดถึง leukemia ที่ถูกบัง เจาะไขกระดูก</b>'])
save(P,'data_ped','zq71C2_03')
