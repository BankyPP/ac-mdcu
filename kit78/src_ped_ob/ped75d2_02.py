from _save import save,mkap
P={}
K=lambda n:f'MDCU75|RoD|{n}'
P[K(25)]=dict(
interp="ทารกชาย 2 สัปดาห์<b>เหลืองมาตลอด 2 สัปดาห์</b> smear พบ <b>bite cell, ghost cell และ basket cell</b> = เม็ดเลือดแดงแตกจาก <b>oxidative injury</b> — ถามโรคต้นเหตุจากรูปเม็ดเลือด",
why="G6PD เป็นเอนไซม์ที่สร้าง <b>NADPH</b> เพื่อคง glutathione ไว้ต้าน oxidant เมื่อขาด Hb จะเสียสภาพเป็น Heinz body เกาะผนังเซลล์ ม้ามแทะออกเหลือรอยแหว่งเป็น <b>bite cell</b> ส่วนเซลล์ที่ Hb หดไปข้างเดียวเห็นเป็น <b>basket (blister) cell</b> และเซลล์ที่ Hb รั่วจนซีดคือ <b>ghost cell</b> โรคเป็น <b>X-linked จึงพบในเด็กชาย</b>และพบบ่อยในไทย ทารกเหลืองมากเพราะเม็ดเลือดแตกร่วมกับตับ conjugate ได้น้อย เสี่ยง kernicterus · ไฟล์ไม่มีคีย์ จดไว้ว่า <b>\"bite cell, ghost cell, basket cell\"</b> กับช้อย G6PD และ AIHA",
wrong=dict(
B="AIHA เกิดจาก antibody เกาะเม็ดเลือด ม้ามกินผนังจนเป็น <b>spherocyte และ DAT บวก</b> ไม่เกิด bite cell — จะถูกถ้าเป็นเด็ก 4 ปี ซีดเหลืองเร็วหลังติดไวรัส smear มี <b>spherocyte และ direct Coombs บวก</b>",
C="Hereditary spherocytosis ขาดโปรตีนผนังเซลล์ smear เป็น <b>spherocyte และ MCHC สูง</b> — จะถูกถ้าเป็นทารกเหลืองใน 24 ชั่วโมงแรก <b>DAT ลบ มี spherocyte มาก พ่อเคยตัดม้าม</b>",
D="Alpha-thalassemia smear เป็น <b>เซลล์เล็กซีด target cell และ Hb Bart's</b> ไม่มีรอยแหว่ง — จะถูกถ้าเป็นทารกซีด <b>MCV 80 (ต่ำสำหรับแรกเกิด) และ Hb typing พบ Hb Bart's 25%</b> คือ HbH disease",
E="ABO incompatibility เหลืองใน <b>24–72 ชั่วโมงแรก</b>และ smear มี spherocyte — จะถูกถ้าเป็นทารก 1 วัน <b>แม่หมู่ O ลูกหมู่ A</b> เหลืองเร็ว DAT บวกอ่อน reticulocyte สูง"),
trap="เห็นทารกเหลืองจาก hemolysis แล้วคิดถึง <b>ABO incompatibility</b> ซึ่งพบบ่อย หรือสับสน basket cell กับ target cell — ยึดรูปเซลล์: <b>bite/blister/ghost = oxidative = G6PD</b> · <b>spherocyte = HS หรือ antibody</b>",
summary=["Bite, blister (basket) และ ghost cell = <b>oxidative hemolysis</b>; ย้อม supravital เห็น <b>Heinz body</b>",
"G6PD ในทารก: เหลืองมักเด่น <b>วันที่ 2–4</b> และมักซีดไม่มาก เพราะปัญหาหลักคือตับ conjugate ได้ไม่พอ",
"ตัวกระตุ้น: <b>ติดเชื้อ ลูกเหม็น (naphthalene) ถั่วปากอ้าผ่านน้ำนมแม่ sulfonamide, dapsone</b>",
"G6PD ช่วง hemolysis หรือ reticulocyte สูงอาจ<b>ปกติลวง</b> ให้ตรวจซ้ำใน 2–3 เดือน",
"AAP 2022 ถือ G6PD deficiency เป็น <b>neurotoxicity risk factor</b> จึงใช้เส้นส่องไฟที่ต่ำกว่า",
"เหลือง <b>≥2 สัปดาห์</b> ทุกราย: ตรวจ <b>direct bilirubin</b> ดูสีอุจจาระ และ TSH เพื่อไม่พลาด biliary atresia",
"คำแนะนำ: <b>พกบัตรรายการยาห้าม</b> paracetamol ขนาดปกติใช้ได้ และตรวจพี่น้องชายกับญาติฝ่ายแม่"],
opinion="ไฟล์ไม่มีคีย์ เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — bite cell กับ basket cell เป็นลักษณะของ oxidative hemolysis และช้อยคู่แข่งในไฟล์คือ AIHA ซึ่งต้องเป็น spherocyte ในชีวิตจริงต้อง<b>ตรวจ direct bilirubin ร่วมด้วย</b>เพราะเหลืองครบ 2 สัปดาห์",
variants=["ทารกชาย 4 วันเหลือง 22 mg/dL หลังแม่ใช้ลูกเหม็นในตู้ผ้า DAT ลบ → <b>ส่ง G6PD และส่องไฟ</b>",
"ทารก 3 สัปดาห์เหลือง อุจจาระซีด direct bilirubin 5 → <b>ultrasound หา biliary atresia</b>",
"เด็กขาด G6PD ต้องป้องกัน PCP ห้ามใช้ยาใด → <b>dapsone และระวัง co-trimoxazole</b>",
"ทารกชายขาด G6PD พี่สาวเสี่ยงอย่างไร → <b>อาจเป็น carrier และมีอาการได้จาก lyonization</b>"],
mnemonic="<b>\"Bite–Basket–Ghost = G6PD (Glutathione หมด)\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Glucose-6-phosphate dehydrogenase deficiency); AAP Clinical Practice Guideline: Hyperbilirubinemia in the Newborn ≥35 Weeks (2022)")

P[K(26)]=dict(
interp="ทารก 3 เดือน<b>เหลืองแบบ cholestasis คัน หน้าสามเหลี่ยมหน้าผากกว้าง peripheral PS, butterfly vertebrae และ posterior embryotoxon</b> = <b>Alagille syndrome</b> — ถามพยาธิสภาพของตับ",
why="Alagille เป็น autosomal dominant จากยีน <b>JAG1 (ราว 90%) หรือ NOTCH2</b> สัญญาณ Notch กำหนดให้เซลล์ต้นกำเนิดในตับกลายเป็นเยื่อบุท่อน้ำดี เมื่อเสียไป<b>ท่อน้ำดีเล็กใน portal tract (interlobular) จึงมีน้อย</b> วัดเป็นอัตราส่วนท่อต่อ portal tract <0.5 (ปกติ 0.9–1.8) น้ำดีคั่ง จึงเหลือง คัน GGT และ cholesterol สูงจนเกิด xanthoma ยีนเดียวกันใช้สร้างหัวใจ กระดูก ตา และไต อาการจึงมาหลายระบบ · ไฟล์ไม่มีคีย์ จดว่า <b>\"บรรยาย Alagille syndrome มา ถาม pathophysiology\"</b> กับช้อย <b>\"lack of interlobular duct\"</b>",
wrong=dict(
B="ท่อน้ำดีในตับโป่งพอง (ectasia) เป็นลักษณะของ <b>Caroli disease</b> จาก ductal plate malformation ตรงข้ามกับการมีท่อน้อย — จะถูกถ้าเป็นเด็ก 10 ปี <b>ไข้หนาวสั่นเหลืองซ้ำ ท่อในตับโป่งเป็นถุง</b> ร่วมกับ polycystic kidney",
C="ท่อ<b>นอกตับ</b>อักเสบและตันจนเป็นพังผืดคือ <b>biliary atresia</b> มักไม่มีหน้าตาหรือกระดูกผิดปกติ — จะถูกถ้าเป็นทารก 6 สัปดาห์ <b>อุจจาระซีดขาว ถุงน้ำดีฝ่อ มี triangular cord sign</b>",
D="Common bile duct โป่งเป็นถุงคือ <b>choledochal cyst</b> — จะถูกถ้าเป็นเด็กหญิง 3 ปี <b>ปวดท้อง เหลือง คลำก้อนชายโครงขวา</b> ultrasound เห็นถุงน้ำต่อกับท่อน้ำดี",
E="Bile acid synthesis defect ขาดเอนไซม์สร้างกรดน้ำดี <b>GGT ปกติและไม่คัน</b> — จะถูกถ้าเป็นทารกเหลือง <b>GGT 40 serum bile acid ต่ำ</b> และดีขึ้นเมื่อได้ cholic acid"),
trap="จำได้ว่าเป็น Alagille แต่สลับกับ<b>ท่อนอกตับตัน</b>ของ biliary atresia หรือสับสนคำ inter กับ intra — จำว่า Alagille = <b>ท่อเล็กระหว่าง lobule หายไป (paucity)</b> ท่อใหญ่นอกตับยังเปิดอยู่",
summary=["Alagille 5 ระบบ: <b>cholestasis, peripheral PS, butterfly vertebrae, posterior embryotoxon, ใบหน้าเฉพาะ</b>",
"วินิจฉัยคลาสสิก: <b>bile duct paucity + ≥3 ใน 5 ลักษณะ</b>; ปัจจุบันยืนยันด้วยยีน JAG1/NOTCH2",
"HIDA อาจไม่เห็นน้ำดีลงลำไส้เหมือน biliary atresia จึงต้อง <b>แยกให้ได้ก่อนส่งผ่าตัด Kasai</b>",
"รักษาคัน: <b>ursodiol, cholestyramine, rifampin</b> และ <b>IBAT inhibitor (maralixibat, odevixibat)</b>",
"โภชนาการ: พลังงานสูง <b>MCT oil และวิตามิน A D E K</b> เพราะดูดซึมไขมันได้น้อย",
"ระวัง <b>เลือดออกในสมองและหลอดเลือดผิดปกติ (moyamoya)</b> เป็นสาเหตุตายสำคัญ ปวดหัวต้องรีบตรวจ",
"ปลูกถ่ายตับเมื่อ<b>คันทนไม่ได้ ตับวาย หรือ portal hypertension</b>; ต้องประเมินหัวใจและไตก่อน"],
opinion="ไฟล์ไม่มีคีย์ เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — พยาธิสภาพจำเพาะของ Alagille คือ interlobular bile duct paucity และช้อยในไฟล์ใช้คำเดียวกัน ทารกอายุน้อยอาจ<b>ยังเห็นจำนวนท่อปกติ</b>ในชิ้นเนื้อ จึงต้องอาศัยอาการนอกตับร่วม",
variants=["ทารกเหลือง ชิ้นเนื้อเห็น bile duct proliferation และ bile plug → <b>biliary atresia</b>",
"เด็ก Alagille ปวดหัวรุนแรงเฉียบพลันหลังล้มเบา ๆ → <b>CT สมองด่วน (เลือดออกในสมอง)</b>",
"พ่อมี posterior embryotoxon และ JAG1 variant ลูกคนต่อไปเสี่ยง → <b>50% แต่ความรุนแรงต่างกัน</b>",
"เด็ก Alagille คันจนนอนไม่ได้ แม้ได้ ursodiol → <b>เพิ่ม IBAT inhibitor</b>"],
mnemonic="<b>\"Alagille = ท่อหาย (paucity) · Atresia = ท่อตัน · Caroli = ท่อโป่ง\"</b>",
guide="NASPGHAN/ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (2017); Nelson Textbook of Pediatrics 22nd ed. (Alagille syndrome)")

P[K(27)]=dict(
interp="เด็กหญิง 6 ปี<b>ไข้สูง 3 วัน ปวดหัว ซึม คอไม่แข็ง CSF ปกติ Hct กำลังขึ้น และเกล็ดเลือด 60,000</b> — ถามสาเหตุของอาการซึม ซึ่งต้องอธิบายได้ทั้ง<b>สมองและเลือด</b>",
why="ไข้สูงร่วมกับ <b>Hct ขึ้นและเกล็ดเลือด <100,000</b> คือ dengue ที่มี plasma leakage อาการซึมในโรคนี้ส่วนใหญ่เกิดจากผลทางระบบ ได้แก่ <b>เลือดไปสมองน้อยจากช็อก สมองบวม Na ต่ำ น้ำตาลต่ำ ตับวาย หรือเลือดออกในสมอง</b> ไม่ใช่ไวรัสอักเสบในเนื้อสมอง <b>CSF จึงมักปกติ</b> WHO 2009 จัดความรู้สึกตัวผิดปกติเป็น <b>severe dengue</b> ต้องรับไว้ใน ICU ตรวจ glucose, electrolyte, LFT, ammonia แล้วแก้ทีละสาเหตุ · ไฟล์ไม่มีคีย์ จดเพียง <b>\"high grade fever, CSF normal, stiff neck negative\"</b> กับช้อยสามตัว",
wrong=dict(
A="Parvovirus B19 ทำให้<b>แก้มแดงแล้วผื่นลายตาข่าย</b> ในเด็กแข็งแรง หรือหยุดสร้างเม็ดเลือดแดง ไม่ทำให้ Hct ขึ้น — จะถูกถ้าเป็นเด็ก HbH disease <b>ซีดลงเร็ว reticulocyte 0.1%</b> หลังไข้",
B="Viral encephalitis มีซึมหรือชักจริง แต่ CSF มักมี <b>lymphocytic pleocytosis และ protein สูงเล็กน้อย</b> ไม่มี Hct ขึ้น — จะถูกถ้าเป็นเด็ก 6 ปี ไข้ <b>พฤติกรรมเปลี่ยน ชักเฉพาะที่ CSF WBC 80</b>",
D="Bacterial meningitis ต้องมี CSF <b>WBC หลักร้อยถึงพันชนิด PMN น้ำตาลต่ำ protein สูง</b> CSF ปกติจึงแทบตัดได้ — จะถูกถ้าเป็นเด็ก 6 ปี ไข้ <b>คอแข็ง อาเจียน CSF WBC 2,000 glucose 15</b>",
E="Febrile delirium เป็นสับสนชั่วคราวขณะไข้สูงและ<b>ดีขึ้นเมื่อไข้ลง</b> อธิบาย Hct กับเกล็ดเลือดไม่ได้ — จะถูกถ้าเป็นเด็ก 4 ปีไข้หวัดใหญ่ <b>เพ้อ 10 นาทีตอนไข้ 40 °C แล้วคุยรู้เรื่อง</b> ผลเลือดปกติ"),
trap="เห็นไข้กับซึมแล้วคิดถึง<b>สมองอักเสบ</b>ทันที — ให้ใช้ CSF และ CBC พร้อมกัน: <b>CSF มีเซลล์ = ติดเชื้อในสมอง</b> · <b>CSF ปกติ + Hct ขึ้น + เกล็ดเลือดต่ำ = dengue encephalopathy</b>",
summary=["Dengue encephalopathy: ซึมจาก <b>ช็อก สมองบวม Na ต่ำ น้ำตาลต่ำ ตับวาย เลือดออก</b>; CSF มักปกติ",
"Dengue encephalitis: ไวรัสเข้าสมองโดยตรง พบ <b>dengue RNA/IgM ใน CSF</b> อาจมีเซลล์เพิ่ม เส้นแบ่งยังไม่ชัด",
"Severe dengue: <b>รั่วจนช็อก/หอบ, เลือดออกรุนแรง, อวัยวะเสียหาย (AST/ALT ≥1,000, ซึม, หัวใจ)</b>",
"ตรวจทันที: <b>glucose, Na, LFT, ammonia, PT, blood gas</b> และ CT เมื่อมีอาการเฉพาะที่หรือสงสัยเลือดออก",
"ให้สารน้ำ<b>พอดี ไม่มากเกิน</b> ใช้ isotonic crystalloid ยกหัว 30 องศา และรักษาทางเดินหายใจ",
"LP ในเกล็ดเลือดต่ำเสี่ยงเลือดออก: ให้ <b>ชั่งประโยชน์และแก้เกล็ดเลือดก่อน</b> พร้อมให้ยาคลุมถ้ารอ LP",
"ห้าม <b>aspirin และ NSAID</b>; paracetamol ไม่เกินขนาด เพราะตับอักเสบอยู่แล้ว"],
opinion="ไฟล์ไม่มีคีย์ เลือก C <b>ความมั่นใจปานกลางถึงสูง</b> — ต้นฉบับมีแค่ไข้สูง CSF ปกติ คอไม่แข็ง ซึ่ง encephalitis บางราย CSF ก็ปกติได้ เว็บเติม <b>Hct ขึ้นและเกล็ดเลือด 60,000</b> คำตอบจึงชัด",
variants=["เด็ก dengue วันที่ 5 ไข้ลง ซึม มือเท้าเย็น pulse pressure 15 → <b>dengue shock ให้ crystalloid ทันที</b>",
"เด็ก dengue ซึม ALT 4,000 INR 3 น้ำตาล 40 → <b>ให้ glucose และดูแลแบบ acute liver failure</b>",
"เด็ก dengue ปวดหัวมาก pupil ไม่เท่ากัน เกล็ดเลือด 12,000 → <b>CT สมองด่วนหาเลือดออก</b>",
"เด็กไข้ ชัก ซึม CSF WBC 120 lymphocyte เด่น → <b>เริ่ม acyclovir คลุม HSV</b>"],
mnemonic="<b>\"CSF ใส + Hct พุ่ง + เกล็ดเลือดตก = Dengue ทำสมองซึม\"</b>",
guide="WHO Dengue: Guidelines for Diagnosis, Treatment, Prevention and Control (2009); Nelson Textbook of Pediatrics 22nd ed. (Dengue fever)")

P[K(28)]=dict(
interp="เด็กหญิง 3 ปี<b>เป็น febrile UTI ครั้งที่ 3 และ creatinine 0.8 mg/dL ซึ่งสูงเกินวัย</b> — ถามภาพที่ต้องส่งเพื่อหา<b>ทั้งความผิดปกติของไตและ vesicoureteral reflux</b>",
why="Febrile UTI ซ้ำบอกว่าอาจมี <b>VUR หรือทางเดินปัสสาวะอุดกั้น</b> ซึ่งทำให้เกิดแผลเป็นที่ไต creatinine 0.8 ในเด็ก 3 ปี (ปกติราว 0.2–0.5) คำนวณ eGFR แบบ Schwartz = 0.413 × 95 ÷ 0.8 ได้<b>ราว 50 mL/นาที/1.73 m²</b> จึงอาจเสียหายแล้ว <b>Ultrasound</b> เห็นขนาดไต hydronephrosis และกระเพาะปัสสาวะ แต่ตัด VUR ไม่ได้ จึงต้องทำ <b>VCUG</b> เพื่อเห็น reflux พร้อมระดับ AAP 2026 ก็ให้ทำ VCUG เมื่อมีไข้ซ้ำหรือ US ผิดปกติ · ไฟล์ไม่มีคีย์ จดว่า <b>\"BUN20 Cr0.8 ประวัติเป็น UTI\"</b> กับช้อย U/S + VCUG",
wrong=dict(
A="Ultrasound เป็นภาพแรกที่ถูกต้องและไม่มีรังสี แต่<b>ปกติได้แม้มี VUR</b> จึงไม่พอเมื่อเป็นซ้ำ — จะถูกถ้าเป็นเด็กหญิง 10 เดือน <b>febrile UTI ครั้งแรก เชื้อ E. coli ตอบสนองยาดี</b> ไตปกติ",
C="IVP ใช้รังสีและ <b>contrast ที่เสี่ยงต่อไตเมื่อ creatinine สูง</b> และไม่เห็น reflux ปัจจุบันถูกแทนที่แล้ว — <b>ไม่มีสถานการณ์ใดในเด็ก UTI ที่ยังเลือก IVP</b> เพราะมี ultrasound, MR urography และ DMSA ดีกว่า",
D="VCUG เห็น reflux แต่<b>ไม่เห็นเนื้อไตและ hydronephrosis</b> ซึ่งสำคัญเมื่อไตทำงานลด — จะถูกถ้าเป็นเด็กชาย 1 ปี <b>เพิ่งทำ ultrasound แล้วพบ hydronephrosis กับ ureter โป่ง</b>",
E="CT มีรังสีสูงและต้องใช้ contrast จึงสงวนไว้หา<b>ฝีหรืออุบัติเหตุ</b> — จะถูกถ้าเป็นเด็ก 8 ปี pyelonephritis <b>ไข้ไม่ลงหลังยา 4 วัน ultrasound เห็นก้อนไม่ชัด</b> สงสัย renal abscess"),
trap="จำ guideline ว่า UTI ส่ง<b>แค่ ultrasound</b> จึงเลือก A หรือมองข้าม creatinine 0.8 เพราะปกติในผู้ใหญ่ — นั่นใช้กับ<b>ครั้งแรก</b>เท่านั้น <b>ไข้ซ้ำหรือไตผิดปกติ = เพิ่ม VCUG</b>",
summary=["AAP 2026: <b>ultrasound หลัง febrile UTI ครั้งแรก</b>; VCUG เมื่อ US ผิดปกติหรือไข้ซ้ำ",
"VUR พบใน<b>ราว 30% ของเด็กที่มี febrile UTI</b>; grade I–III มักหายเอง ส่วน IV–V มีโอกาสผ่าตัดมากกว่า",
"VCUG ทำเมื่อ<b>รักษาจนปัสสาวะปลอดเชื้อ</b>; เห็นท่อปัสสาวะด้วยจึงจำเป็นในเด็กชายที่สงสัย posterior urethral valves",
"DMSA scan ดู <b>แผลเป็นที่ไต</b> ทำห่างจากติดเชื้อราว 4–6 เดือน ไม่ใช่การตรวจหา reflux",
"Creatinine ปกติเด็กเล็ก<b>ราว 0.2–0.5 mg/dL</b>; bedside Schwartz eGFR = <b>0.413 × สูง (cm) ÷ Cr</b>",
"รักษา <b>ท้องผูกและการกลั้นปัสสาวะ</b> ทุกราย เพราะเป็นเหตุของ UTI ซ้ำที่แก้ได้ และช่วยให้ VUR หายเร็วขึ้น",
"RIVUR trial: <b>co-trimoxazole prophylaxis ลด UTI ซ้ำราวครึ่งหนึ่ง</b> แต่ไม่ลดแผลเป็นที่ไต"],
opinion="ไฟล์ไม่มีคีย์ เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ต้นฉบับบอกเพียงว่าเคยเป็น UTI เว็บเติมว่า<b>เป็นไข้ซ้ำครั้งที่ 3</b> ซึ่งเข้าเกณฑ์ VCUG ทั้ง AAP 2011 และ 2026 ค่า Cr 0.8 ยังย้ำว่าต้องดูเนื้อไตด้วย ultrasound",
variants=["เด็กหญิง 2 ปี febrile UTI ครั้งแรก ultrasound ปกติ → <b>ยังไม่ต้อง VCUG ติดตามไข้</b>",
"ทารกชาย 1 เดือน UTI ปัสสาวะไม่พุ่ง US เห็น hydronephrosis สองข้าง → <b>VCUG หา posterior urethral valves</b>",
"เด็ก VUR grade IV ต้องการรู้ว่ามีแผลเป็นที่ไตไหม → <b>DMSA scan</b>",
"เด็กหญิง 6 ปี cystitis ซ้ำ ไม่มีไข้ กลั้นปัสสาวะ ท้องผูก → <b>รักษา bladder-bowel dysfunction ก่อน</b>"],
mnemonic="<b>\"ครั้งแรก = US · ซ้ำหรือ US ผิดปกติ = + VCUG · แผลเป็น = DMSA\"</b>",
guide="AAP Clinical Practice Guideline: Diagnosis and Management of UTI in Children 8 Days–5 Years (2026); RIVUR Trial (NEJM 2014); Nelson Textbook of Pediatrics 22nd ed.")
save(P,'data_ped','zq75D2_02')
