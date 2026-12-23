from _save import save,mkap
P={}
K=lambda n:f'MDCU76|RoB|{n}'
P[K(63)]=dict(
interp="เด็ก 2 ปี<b>ปอดอักเสบและสงสัยความดันในกะโหลกสูง ปัสสาวะน้อย euvolemic Na 125 plasma osm 270 urine osm 400</b> — ถามสาเหตุ hyponatremia ต้องใช้ <b>volume status</b> แยก SIADH กับ CSW",
why="Plasma osm 270 คือเจือจางจริง ไตควรหยุดหลั่ง ADH และขับปัสสาวะจาง (<100) แต่ <b>urine osm 400 แปลว่า ADH ยังทำงานไม่เหมาะสม</b> ปอดอักเสบและโรคสมองกระตุ้น ADH ได้ทั้งคู่ น้ำถูกเก็บจึง<b>ปัสสาวะน้อย ปริมาตรปกติ</b> และ Na เจือจาง = SIADH ส่วน cerebral salt wasting ไตเสียเกลือพร้อมน้ำ ปัสสาวะมากและ<b>ขาดน้ำ</b> ก่อนสรุปต้องตัดไทรอยด์ต่ำ adrenal insufficiency และยาขับปัสสาวะ · ตรงคีย์ในไฟล์ตอบ A (ใส่ ?) โดยจดแยกว่า <b>\"SIADH = ↓urine output euvolemia; CSW = ≈/↑ urine output hypovolemia\"</b>",
wrong=dict(
B="CSW มี Na ต่ำและ urine osm สูงเหมือนกัน แต่<b>ปัสสาวะมาก ขาดน้ำ น้ำหนักลด</b> — จะถูกถ้าเป็นเด็ก 5 ปีหลังผ่าตัดเนื้องอกสมอง 4 วัน <b>ปัสสาวะ 6 mL/กก./ชม. ชีพจรเร็ว ความดันต่ำ</b> urine Na 150",
C="Diabetes insipidus ขาดฤทธิ์ ADH จึง<b>ปัสสาวะมากและจาง Na สูง</b> ตรงข้ามทุกค่า — <b>ไม่มีสถานการณ์ใดที่ DI เองทำให้ Na 125</b> เพราะเสียแต่น้ำ ยกเว้นได้ desmopressin เกิน",
D="ดื่มน้ำมากทำให้ Na ต่ำได้ แต่ ADH ถูกกด <b>urine osm ต้อง <100</b> และปัสสาวะมาก — จะถูกถ้าเป็นทารก 4 เดือน<b>แม่ชงนมจางและป้อนน้ำเปล่า ชัก Na 118 urine osm 70</b>",
E="Adrenal insufficiency ให้ urine osm สูงได้ แต่มักมี <b>K สูง น้ำตาลต่ำ ความดันต่ำ ขาดน้ำ</b> — จะถูกถ้าเป็นทารกชาย 2 สัปดาห์ <b>อาเจียน ช็อก Na 120 K 7.2</b> ผิวคล้ำ = salt-wasting CAH"),
trap="เห็น<b>โรคสมอง + Na ต่ำ</b> แล้วตอบ CSW — ผลเลือดและปัสสาวะสองโรคแทบเหมือนกัน (urine osm และ urine Na สูงทั้งคู่) ตัวตัดสินคือ<b>ปริมาตรและปัสสาวะ: น้อย + euvolemic = SIADH · มาก + แห้ง = CSW</b>",
summary=["SIADH: <b>plasma osm <275 · urine osm >100 · urine Na >30 · euvolemic</b> · thyroid/adrenal/ไตปกติ",
"SIADH เทียบ CSW: <b>น้ำเกินเล็กน้อย จำกัดน้ำ</b> เทียบ <b>ขาดน้ำ ให้ NSS/เกลือคืน</b> รักษาตรงข้ามกัน",
"ตัวช่วยแยก: uric acid ต่ำทั้งคู่ แต่<b>หลังแก้ Na แล้ว SIADH กลับมาปกติ CSW ยังต่ำ</b>",
"สาเหตุ SIADH เด็ก: <b>ปอดอักเสบ, bronchiolitis, meningitis, หลังผ่าตัด, vincristine, carbamazepine</b>",
"ชักหรือซึมจาก Na ต่ำ: <b>3% NaCl 3–5 mL/กก.</b> เป้าเพิ่ม ~5 mEq/L แรกจนหยุดชัก",
"เพิ่ม Na <b>ไม่เกิน 8–10 mEq/L ใน 24 ชม.</b> ป้องกัน osmotic demyelination",
"ความดันในกะโหลกสูง: <b>ห้ามจำกัดน้ำจนความดันตก</b> และห้าม hypotonic fluid; ใช้ isotonic หรือ 3% NaCl"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจปานกลางถึงสูง</b> — ต้นฉบับมีแค่ปอดอักเสบ ICP สูง และ osm สองค่า ซึ่งแยก CSW ไม่ได้ (คีย์จึงใส่ ?) เว็บเติม<b>ปัสสาวะน้อยและ euvolemic</b> ทำให้เป็น SIADH ชัดเจน",
variants=["เด็ก meningitis Na 128 euvolemic ไม่มีอาการ → <b>isotonic fluid จำกัดน้ำเล็กน้อย ตรวจ Na ซ้ำ</b>",
"เด็กเดียวกันชัก Na 116 → <b>3% NaCl bolus ทันที</b>",
"เด็กหลังผ่าตัด craniopharyngioma ปัสสาวะ 8 mL/กก./ชม. Na 158 urine osm 90 → <b>central DI</b>",
"เด็ก ALL ได้ vincristine แล้ว Na 122 urine osm 500 → <b>SIADH จาก vincristine</b>"],
mnemonic="<b>\"SIADH = เก็บน้ำ (ฉี่น้อย ไม่แห้ง) · CSW = เสียเกลือ (ฉี่มาก แห้ง)\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Hyponatremia; SIADH and cerebral salt wasting); AAP Clinical Practice Guideline: Maintenance Intravenous Fluids in Children (2018)")

P[K(64)]=dict(
interp="เด็กไทย 2 ปี<b>จ้ำเลือดเอง eosinophil สูงมาก แต่เกล็ดเลือดและ coagulogram ปกติ</b> โจทย์บอกชื่อโรคแล้วว่า APDE — ถามว่า<b>การตรวจใดจะผิดปกติ</b> จึงต้องรู้ว่าโรคกระทบขั้นตอนไหนของการหยุดเลือด",
why="APDE คือ<b>จำนวนเกล็ดเลือดพอแต่ทำงานไม่ดี</b> เชื่อว่าสารจาก eosinophil หรือ immune complex กระตุ้นเกล็ดเลือดจนสูญ granule (acquired storage pool defect) smear จึงเห็นเกล็ดเลือดซีด เมื่อขาด ADP ภายใน <b>platelet aggregation ต่อ collagen/ADP/epinephrine จึงลด</b> และ bleeding time ยาวได้ ส่วนลิ่ม fibrin ไม่ถูกกระทบ PT/aPTT จึงปกติ มักสัมพันธ์กับพยาธิและหายเองในไม่กี่เดือน · ตรงคีย์ในไฟล์ตอบ B โดยแนบบทความ <b>\"APDE in Thai children\"</b> โจทย์เดิมถามสั้น ๆ ว่า what will be impaired",
wrong=dict(
A="Venous clotting time ดู<b>intrinsic pathway แบบหยาบ</b> ไม่ใช่เกล็ดเลือด จึงปกติใน APDE — จะถูกถ้าเป็นเด็กชาย<b>เลือดออกในข้อเข่า</b> factor VIII <1% ซึ่งเลือดในหลอดแข็งตัวช้า",
C="PT วัด<b>extrinsic/common pathway (factor VII)</b> ไม่เกี่ยวกับเกล็ดเลือด — จะถูกถ้าเป็นทารก 5 สัปดาห์<b>กินนมแม่ ไม่ได้ vitamin K แรกเกิด ซึม กระหม่อมโป่ง</b> = VKDB",
D="aPTT วัด <b>factor VIII, IX, XI, XII</b> ซึ่งไม่ถูกกระทบ โจทย์ก็บอกว่า coagulation ปกติ — จะถูกถ้าเป็นเด็กชาย 1 ปีเริ่มเดิน <b>จ้ำก้อนลึก เลือดออกในกล้ามเนื้อ</b> PT ปกติ",
E="Fibrinogen ต่ำเมื่อ<b>ใช้หมดหรือตับสร้างไม่ได้</b> จะทำให้ PT/aPTT ยาวด้วย — จะถูกถ้าเป็นเด็ก <b>meningococcemia ช็อก purpura fulminans เกล็ดเลือด 20,000</b> = DIC"),
trap="เห็นจ้ำเลือดแล้วเลือกตรวจ<b>การแข็งตัว (PT, aPTT, clotting time)</b> — ให้แยกชั้นก่อน: <b>จ้ำที่ผิวหนัง/เยื่อบุ = primary hemostasis</b> เมื่อจำนวนเกล็ดเลือดปกติจึงเหลือการทำงาน ซึ่งวัดด้วย aggregation",
summary=["APDE: <b>จ้ำเองเป็น ๆ หาย ๆ เด็กสบายดี eosinophil สูง เกล็ดเลือดปกติ</b> พบในไทยและเอเชียตะวันออกเฉียงใต้",
"กลไก: <b>acquired storage pool defect</b> เกล็ดเลือดขาด granule เห็นสีซีดใน smear",
"ผลตรวจ: <b>aggregation ผิดปกติ (เด่นต่อ collagen) ± bleeding time ยาว</b> PT/aPTT ปกติ",
"หาเหตุ: <b>stool exam หาพยาธิ</b> ถ่ายพยาธิด้วย albendazole ได้แม้บางรายตรวจไม่พบ",
"พยากรณ์ดี: <b>หายเองส่วนใหญ่ภายใน 6 เดือน</b> eosinophil อาจยังสูงต่อได้",
"เลี่ยง <b>aspirin, NSAID, ฉีดเข้ากล้าม</b>; ผ่าตัดด่วนหรือเลือดออกมากให้ platelet transfusion",
"Aggregation ช่วยแยก: <b>Glanzmann ไม่ตอบสนองเกือบทุกตัว แต่ ristocetin ปกติ · Bernard-Soulier กลับกัน</b>"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — ชื่อโรคคือ platelet dysfunction จึงกระทบ aggregation โดยตรง ในทางปฏิบัติ<b>ไม่จำเป็นต้องส่งทุกราย</b> ถ้าภาพทางคลินิก CBC และ smear ชัด เพราะโรคหายเอง",
variants=["เด็ก 5 ปีจ้ำที่ขา eosinophil 20% เกล็ดเลือดปกติ stool พบไข่พยาธิ → <b>albendazole และให้ความมั่นใจ</b>",
"เด็ก APDE ต้องถอนฟันไม่ด่วน → <b>เลื่อนจนการทำงานเกล็ดเลือดกลับปกติ</b>",
"เด็กจ้ำง่ายตั้งแต่ทารก เกล็ดเลือดปกติ aggregation ต่อ ADP/collagen หาย → <b>Glanzmann thrombasthenia</b>",
"เด็กจ้ำทั่วตัวหลังเป็นหวัด เกล็ดเลือด 8,000 → <b>immune thrombocytopenia</b>"],
mnemonic="<b>\"APDE = Amount ปกติ แต่ Aggregation พัง + Eosinophil พุ่ง\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Disorders of platelet function); Suvatte V et al., Acquired platelet dysfunction with eosinophilia: study of platelet function in 62 cases (1979)")

P[K(65)]=dict(
interp="เด็ก 10 ปี<b>ได้ anti-thymocyte globulin (โปรตีนจากม้า/กระต่าย) มา 2 สัปดาห์ แล้วไข้ ลมพิษ angioedema ปวดข้อ ต่อมน้ำเหลืองโต</b> — ถามโรค ใช้<b>ระยะเวลาและการเป็นทั้งตัว</b>แยก",
why="ร่างกายสร้าง antibody ต่อโปรตีนแปลกปลอมในราว 1–2 สัปดาห์ แล้วจับกันเป็น <b>immune complex ลอยในเลือดไปเกาะผนังหลอดเลือด ข้อ และไต</b> กระตุ้น complement จึงเป็น <b>type III hypersensitivity แบบทั้งตัว</b> เกิด 7–14 วันหลังได้ครั้งแรก (1–4 วันถ้าเคยได้) มีไข้ ผื่นลมพิษ ปวดข้อ ต่อมน้ำเหลืองโต C3/C4 ต่ำ รักษาด้วยหยุดยา antihistamine NSAID และ steroid ถ้ารุนแรง · ตรงคีย์ในไฟล์ตอบ A โดยจดว่า <b>\"Type III — systemic vs local\"</b> เพื่อแยกจาก Arthus",
wrong=dict(
B="Arthus เป็น type III เหมือนกันแต่<b>เฉพาะที่จุดฉีด</b> เพราะมี antibody สูงอยู่ก่อน — จะถูกถ้าเป็นเด็ก 11 ปี<b>ฉีด Td ซ้ำเร็วเกินไป แขนบวมแดงปวดทั้งต้นแขนใน 4–12 ชั่วโมง</b> ไม่มีไข้หรือปวดข้อ",
C="Anaphylaxis เป็น <b>type I เกิดในไม่กี่นาทีถึง 2 ชั่วโมง</b> มีหอบหรือความดันต่ำ — จะถูกถ้าเป็นเด็กที่<b>กำลังหยด ATG 10 นาที แล้วลมพิษ หายใจมีเสียงวี้ด ความดัน 60/30</b> ต้องให้ epinephrine",
D="DRESS เริ่ม <b>2–8 สัปดาห์หลังยากันชัก/allopurinol</b> ผื่นแดงทั่ว หน้าบวม eosinophil สูง ตับอักเสบ — จะถูกถ้าเป็นเด็กกิน <b>phenytoin 4 สัปดาห์ ไข้ หน้าบวม ALT 400 eosinophil 3,000</b>",
E="SJS เป็น<b>ตุ่มน้ำ ผิวหลุดลอก และแผลเยื่อบุ</b> ไม่ใช่ลมพิษที่คันและย้ายที่ — จะถูกถ้าเป็นเด็กกิน cotrimoxazole 10 วัน <b>ปากแตกเป็นแผล ตาแดง ผิวลอก 5%</b> กดเจ็บ"),
trap="เห็น<b>ลมพิษ + angioedema</b> แล้วตอบ anaphylaxis — ให้ดูเวลา: <b>นาที = type I · ชั่วโมงเฉพาะที่ = Arthus · 1–2 สัปดาห์ทั้งตัว + ปวดข้อ = serum sickness</b> ลมพิษในข้อนี้เกิดจาก complement ไม่ใช่ IgE",
summary=["Serum sickness: <b>ไข้ + ผื่นลมพิษ + ปวดข้อ + ต่อมน้ำเหลืองโต 7–14 วัน</b>หลังโปรตีนต่างชนิด",
"ตัวก่อเหตุ: <b>ATG, เซรุ่มแก้พิษงู/พิษสุนัขบ้าจากม้า, diphtheria antitoxin, rituximab, infliximab</b>",
"Serum sickness-like reaction: ยาเช่น <b>cefaclor, amoxicillin</b> อาการคล้ายแต่ complement มักปกติ ไตไม่อักเสบ",
"ตรวจ: <b>C3, C4, CH50 ต่ำ</b> UA (โปรตีน/เลือด), ESR/CRP, Cr; ไม่ต้องตัดชิ้นเนื้อถ้าภาพชัด",
"รักษา: <b>หยุดตัวก่อเหตุ + antihistamine + NSAID</b>; รุนแรงใช้ prednisolone 1–2 mg/กก./วัน แล้วลดลง",
"พยากรณ์: หายใน <b>1–2 สัปดาห์</b>; ได้ซ้ำจะเกิดเร็วและแรงกว่าเดิม ต้องบันทึกแพ้",
"Gell-Coombs: <b>I IgE · II antibody ต่อเซลล์ · III immune complex · IV T cell</b>"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ต้นฉบับให้ลมพิษ angioedema และ thymoglobulin 2 สัปดาห์ก่อน เว็บเติมไข้ ปวดข้อ ต่อมน้ำเหลืองโต ซึ่งเข้ากับ<b>ระยะ 7–14 วันแบบ systemic</b> และช้อยคู่คือ Arthus แยกด้วยอาการเฉพาะที่",
variants=["เด็กถูกงูกัดได้เซรุ่ม 10 วันก่อน ไข้ ปวดข้อ ลมพิษ → <b>serum sickness ให้ antihistamine ± prednisolone</b>",
"เด็ก 3 ปีกิน cefaclor 8 วัน ลมพิษเป็นวงม่วง ข้อบวม C3 ปกติ → <b>serum sickness-like reaction</b>",
"เด็กได้ ATG วันแรกมีไข้หนาวสั่นระหว่างหยด → <b>infusion reaction หยดช้าลงและให้ premedication</b>",
"เด็ก serum sickness ปัสสาวะแดง Cr ขึ้น → <b>glomerulonephritis จาก immune complex ให้ steroid</b>"],
mnemonic="<b>\"Serum = ทั้งระบบ สัปดาห์ที่สอง · Arthus = ที่แขน ไม่กี่ชั่วโมง\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Serum sickness); Middleton's Allergy: Principles and Practice 9th ed. (2020)")

P[K(66)]=dict(
interp="เด็กหญิง 12 ปี<b>เป็น toxic epidermal necrolysis หลังเริ่ม carbamazepine 3 สัปดาห์</b> วินิจฉัยและยาต้นเหตุชัดแล้ว — ถาม<b>สิ่งแรกที่ต้องทำ</b> ในขณะที่ทุกช้อยดูเป็นการรักษาที่มีส่วนถูก",
why="TEN เกิดจาก cytotoxic T cell ที่ยากระตุ้นหลั่ง <b>granulysin/Fas ligand ทำให้ keratinocyte ตายทั้งชั้น</b> ผิวลอก >30% ของผิวกาย (SJS <10%) ตราบใดที่ยายังอยู่ การลอกจะลามต่อ <b>การหยุดยาต้นเหตุเร็วลดการตาย</b>จึงต้องทำก่อน แล้วจึงดูแลแบบแผลไหม้ใน ICU: สารน้ำ อาหาร ความอุ่น แก้ปวด ทำแผลไม่ติด และตา ในไทยเสี่ยงสูงถ้ามี <b>HLA-B*15:02</b> · ตรงคีย์ในไฟล์ตอบ D โดยจดว่า <b>\"stop offending drug first\"</b> และสไลด์ที่แนบระบุว่า prophylactic antibiotics are not indicated",
wrong=dict(
A="สารน้ำจำเป็นเพราะผิวลอกเสียน้ำ แต่<b>ไม่หยุดกระบวนการที่ทำให้ลอก</b> จึงเป็นขั้นถัดไป — จะถูกถ้าเป็นเด็ก TEN ที่<b>หยุดยาแล้ว ผิวลอก 45% ความดัน 70/40 ปัสสาวะไม่ออก</b>",
B="Antibiotic ป้องกัน<b>ไม่ลดการตายและคัดเชื้อดื้อยา</b> ยาที่เพิ่มยังอาจเป็นตัวแพ้ใหม่ — จะถูกถ้าเป็นเด็ก TEN วันที่ 6 <b>ไข้หนาวสั่น ความดันตก แผลมีหนองเขียว</b> ซึ่งเป็นการรักษา sepsis",
C="ทำแผลด้วยวัสดุไม่ติดช่วยลดปวดและติดเชื้อ แต่<b>ยายังออกฤทธิ์ผิวก็ลอกต่อ</b> — จะถูกถ้าเป็นเด็กที่<b>หยุดยาไป 3 วัน สัญญาณชีพคงที่</b> ผิวหยุดลอกและมี dermis เปิดอยู่",
E="Acyclovir ใช้กับ HSV ซึ่งก่อ <b>erythema multiforme</b> ไม่ใช่ TEN จากยา — จะถูกถ้าเป็นเด็ก atopic dermatitis <b>ไข้ ตุ่มน้ำและแผลเจาะกลมเท่ากันเป็นกลุ่ม</b> = eczema herpeticum"),
trap="TEN ดูแลเหมือนแผลไหม้ จึงเลือก<b>น้ำเกลือหรือทำแผล</b>เพราะดูเร่งด่วน — คำว่า <b>initial ในโรคที่ยาเป็นเหตุ = หยุดยาก่อนเสมอ</b> ใช้เวลาไม่กี่วินาทีและเปลี่ยนการตาย แล้วจึงทำข้ออื่นพร้อมกัน",
summary=["แบ่งตามผิวลอก: <b>SJS <10% · overlap 10–30% · TEN >30%</b>; Nikolsky sign บวก เยื่อบุ ≥2 แห่ง",
"ช่วงเสี่ยง: <b>4–28 วันหลังเริ่มยา</b> (ถึง ~8 สัปดาห์) ยาที่กินมานานเกินนี้มักไม่ใช่ตัวการ",
"ยาก่อเหตุในเด็ก: <b>carbamazepine, phenytoin, lamotrigine, phenobarbital, cotrimoxazole</b>; เชื้อ Mycoplasma",
"<b>HLA-B*15:02</b> พบบ่อยในคนไทย ควรตรวจก่อนเริ่ม carbamazepine; บวก = ห้ามใช้ และเลี่ยง oxcarbazepine/phenytoin",
"ดูแลหลังหยุดยา: <b>ICU/burn unit, สารน้ำ, NG feeding, ห้องอุ่น, แก้ปวด, จักษุแพทย์ทุกราย</b>",
"ยากดภูมิ (cyclosporine, etanercept, steroid, IVIG): <b>หลักฐานยังไม่แน่ชัด</b> ใช้เสริม ไม่แทนการหยุดยา",
"ระยะยาว: <b>ตาแห้ง symblepharon</b> ผิวด่าง ช่องคลอดตีบ และห้ามได้ยากลุ่มเดิมตลอดชีวิต"],
opinion="เห็นด้วยกับคีย์ D <b>ความมั่นใจสูง</b> — ทุกแนวทางให้หยุดยาทันทีเป็นอันดับแรก ถ้าผู้ป่วยช็อกอยู่จริง<b>ให้น้ำพร้อมกับหยุดยา</b> แต่เด็กในโจทย์ไม่มีข้อมูลว่าช็อก และต้องเปลี่ยนยากันชักเป็นกลุ่มที่ไม่ข้ามแพ้ เช่น levetiracetam",
variants=["เด็กไทยชักแบบ focal จะเริ่ม carbamazepine → <b>ตรวจ HLA-B*15:02 ก่อน</b>",
"เด็ก TEN จาก carbamazepine ยังต้องคุมชัก → <b>levetiracetam ห้าม phenytoin/phenobarbital</b>",
"เด็ก 10 ปีไอ 1 สัปดาห์ แผลปากรุนแรง ผื่นน้อย → <b>Mycoplasma-induced rash and mucositis</b>",
"ทารก 1 ปีผิวลอกตื้นรอบปาก เยื่อบุปกติ → <b>SSSS ให้ cloxacillin</b>"],
mnemonic="<b>\"TEN: Terminate ยาก่อน → แล้วค่อย Treat เหมือน burn\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (SJS/TEN); Society of Dermatology Hospitalists: Supportive Care Guidelines for SJS/TEN in Adults (J Am Acad Dermatol 2020)")

P[K(67)]=dict(
interp="เด็กชาย 6 ปี<b>ถ่ายไม่บ่อย อุจจาระแข็งก้อนใหญ่จนส้วมตัน และคลำก้อนแข็งที่ท้องน้อย</b> = functional constipation ที่มี fecal impaction — ถาม<b>การรักษาแรก</b> คือต้องทำอะไรก่อนกับก้อนที่ค้าง",
why="ก้อนค้างทำให้ rectum ขยาย <b>ความรู้สึกปวดถ่ายหายไป</b> ถ่ายแล้วเจ็บจึงยิ่งกลั้น วนซ้ำ การฝึกนั่งหรือเพิ่มกากใยตอนที่ก้อนยังอยู่จึงไม่ได้ผล ต้อง<b>ล้างก้อนก่อนด้วย PEG กิน 1–1.5 g/กก./วัน 3–6 วัน</b> ซึ่งได้ผลเท่ากับการสวนแต่ไม่ทำให้เด็กกลัว แล้วต่อ maintenance 0.4–0.8 g/กก./วันอย่างน้อย 2 เดือน พร้อมฝึกนั่งหลังอาหาร · ตรงคีย์ในไฟล์ไฮไลต์ B โจทย์เดิมจดว่า <b>\"ขี้ใหญ่จนส้วมตัน\"</b> และช้อยเดิมมีแค่ toilet training กับ PEG",
wrong=dict(
A="Toilet training สำคัญระยะยาว แต่<b>ก้อนยังอุดและถ่ายยังเจ็บ</b> เด็กจึงนั่งไม่ออกและยิ่งกลัว — จะถูกถ้าเป็นเด็ก 4 ปี<b>กลั้นเพราะติดเล่น อุจจาระนิ่ม คลำไม่พบก้อน</b> ท้องไม่โต",
C="นมวัวมากทำให้<b>อิ่มจนกินกากใยน้อย</b> และบางคนท้องผูกจากแพ้โปรตีนนมวัว จึงยิ่งแย่ — <b>ไม่มีสถานการณ์ใดที่รักษาท้องผูกเด็ก 6 ปีด้วยการเพิ่มนมวัว</b> ควรจำกัดราว 500 mL/วัน",
D="ภาพรังสี<b>ไม่จำเป็นเมื่อคลำก้อนได้แล้ว</b> และแปลผลได้ไม่สม่ำเสมอ — จะถูกถ้าเป็นเด็กอ้วนที่<b>คลำท้องไม่ได้และไม่ยอมให้ตรวจทวาร</b> แต่ยังสงสัยก้อนค้าง หรือสงสัยลำไส้อุดตัน",
E="Barium enema ใช้ดู<b>transition zone ของ Hirschsprung</b> ไม่ใช่การรักษา — จะถูกถ้าเป็นทารก 2 เดือน <b>ขี้เทาออกช้ากว่า 48 ชั่วโมง ท้องอืด อุจจาระลำเล็ก</b> rectum ว่างแล้วพุ่งตาม"),
trap="จำได้ว่า<b>การปรับพฤติกรรมมาก่อนยา</b>จึงเลือก toilet training — หลักนี้ใช้เมื่อไม่มีก้อนค้าง ให้คลำท้องก่อน: <b>มี impaction = ล้างก้อนก่อน แล้ว maintenance แล้วจึงฝึกนั่ง</b> และอุจจาระใหญ่จนส้วมตันเป็นหลักฐานของ rectum ขยาย",
summary=["Rome IV: <b>≥2 ข้อ นาน 1 เดือน</b>: ถ่าย ≤2 ครั้ง/สัปดาห์ กลั้น เจ็บ ก้อนใหญ่ใน rectum ส้วมตัน เปื้อนกางเกง",
"ล้างก้อน: <b>PEG 1–1.5 g/กก./วัน 3–6 วัน</b>; ทางเลือกคือสวนทวารวันละครั้ง 3–6 วัน",
"Maintenance: <b>PEG 0.4–0.8 g/กก./วัน ≥2 เดือน</b> ไม่มีอาการ ≥1 เดือนจึงค่อยลด; ทางเลือก lactulose",
"พฤติกรรม: นั่งส้วม <b>5–10 นาทีหลังอาหาร</b> ใช้ gastrocolic reflex มีที่วางเท้า และให้รางวัล",
"อุจจาระเหลวเปื้อนกางเกง = <b>overflow รอบก้อน</b> ต้องล้างก้อน ห้ามให้ยาหยุดถ่าย",
"Red flag: <b>เริ่มก่อน 1 เดือน ขี้เทาช้า ไม่โต ขาอ่อนแรง หลุมที่ก้นกบ</b> → หา Hirschsprung, spinal dysraphism",
"ตรวจเลือด (TSH, Ca, celiac) <b>เฉพาะรายดื้อยาหรือมี red flag</b> ไม่ต้องทำทุกคน"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — ESPGHAN/NASPGHAN ให้ล้างก้อนด้วย PEG ก่อน maintenance ต้นฉบับไม่ได้บอกว่าคลำก้อนได้ เว็บเติมให้ แต่<b>ส้วมตันและก้อนใหญ่</b>ก็ชี้ว่าอุจจาระค้างอยู่แล้ว",
variants=["เด็กเดียวกันล้างก้อนหมดแล้ว → <b>PEG maintenance ≥2 เดือน + นั่งส้วมหลังอาหาร</b>",
"เด็ก 7 ปีกางเกงเปื้อนอุจจาระเหลวทุกวัน คลำก้อนท้องน้อย → <b>overflow incontinence ล้างก้อนด้วย PEG</b>",
"ทารก 3 วันยังไม่ถ่ายขี้เทา ท้องอืด อาเจียนเขียว → <b>contrast enema และ rectal suction biopsy</b>",
"เด็กไม่ยอมกิน PEG ท้องอืดมาก → <b>สวนทวารหรือ PEG ทาง NG ในโรงพยาบาล</b>"],
mnemonic="<b>\"ล้าง → เลี้ยงให้นิ่ม → ฝึกนั่ง\" (Disimpact → Maintain → Train)</b>",
guide="ESPGHAN/NASPGHAN Functional Constipation Guideline (2014 และฉบับปรับปรุง 2026); Rome IV criteria (2016)")
ap=mkap(P,K)
def w(n,t):   # แทรกความรู้ก่อนประโยคคีย์ในไฟล์
  s=P[K(n)]['why'];i=max(s.rfind(' · ตรงคีย์'),s.rfind(' · คีย์ในไฟล์'));assert i>0;P[K(n)]['why']=s[:i]+t+s[i:]
ap(63, 'summary', 3, ', TB meningitis')
ap(63, 'variants', 0, ' ทุก 6–12 ชั่วโมง')
ap(63, 'variants', 1, ' ซ้ำได้จนหยุดชัก')
ap(63, 'variants', 2, ' ให้ desmopressin และน้ำทดแทน')
ap(64, 'summary', 0, ' อายุมัก 3–10 ปี')
ap(64, 'summary', 2, ' และจำนวนเกล็ดเลือดไม่ลด')
ap(64, 'summary', 4, ' ไม่เหลือความผิดปกติถาวร')
ap(66, 'variants', 0, ' ถ้าบวกให้ใช้ levetiracetam แทน')
ap(66, 'variants', 2, ' ให้ macrolide และดูแลเยื่อบุ')
ap(67, 'summary', 5, ' หรือ anorectal malformation')
w(65, ' ต่างจากไวรัสตรงที่<b>มีประวัติได้ซีรัมและ complement ต่ำ</b>')
w(66, ' ประเมินด้วย <b>SCORTEN</b> ใน 24 ชั่วโมงแรก')
w(67, ' ก้อนใหญ่ขนาดนี้มักไม่ใช่โรคทางกาย เพราะ <b>functional เกินร้อยละ 90</b>')
save(P,'data_ped','zq76B4_02')
