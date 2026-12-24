from _save import save,mkap
K=lambda n:'MDCU69|RoB|'+n
P={}
P[K('x11')]=dict(
interp='เด็ก leukemia มี <b>phosphate, uric acid และ K สูง ร่วมกับ Ca ต่ำ</b> = tumor lysis syndrome (TLS) — ถาม<b>การรักษาเริ่มต้น</b>ที่ป้องกันไตวายและแก้ต้นเหตุ',
why='เซลล์มะเร็งที่แตกปล่อย K, phosphate และกรดนิวคลีอิก ซึ่งกลายเป็น <b>uric acid ตกผลึกในท่อไต</b> ส่วน phosphate จับกับ Ca จน Ca ต่ำ แกนการรักษาคือ<b>ให้น้ำ 2–3 L/m²/วันโดยไม่ใส่ K</b> เพื่อเพิ่มปัสสาวะ คู่กับยาลด uric acid โดย <b>rasburicase</b> สลาย uric acid ที่มีอยู่แล้วได้เร็ว ส่วน allopurinol ป้องกันได้แค่การสร้างใหม่ ต้องเฝ้า ECG และรักษา K สูงไปพร้อมกัน · คีย์ในไฟล์ตอบ A แต่เขียนว่า <b>"Hydration + alkalinize urine"</b> เว็บเปลี่ยนส่วนหลังเป็นยาลด uric acid เพราะปัสสาวะที่เป็นด่างทำให้ <b>calcium phosphate ตกตะกอน</b>ในไต',
wrong=dict(
B='การจำกัดน้ำทำให้ปัสสาวะเข้มข้นและ<b>ผลึกอุดท่อไตมากขึ้น</b> — จะถูกถ้าเป็นเด็ก 7 ปี <b>acute glomerulonephritis</b> ปัสสาวะสีโคล่า บวม ความดันสูง และมีน้ำท่วมปอด',
C='Potassium phosphate เติมสิ่งที่<b>สูงอยู่แล้วทั้งสองตัว</b> อาจทำให้หัวใจหยุดเต้น — จะถูกถ้าเป็นวัยรุ่น anorexia nervosa เริ่มให้อาหาร 3 วัน อ่อนแรง <b>PO4 0.8 และ K 2.5</b> (refeeding syndrome)',
D='การให้ Ca ขณะ phosphate สูงทำให้ <b>calcium phosphate ตกในไตและเนื้อเยื่อ</b> — ไม่มีสถานการณ์ใดที่ให้เป็นประจำใน TLS ที่ไม่มีอาการ เพราะให้เฉพาะเมื่อ<b>ชัก tetany หรือ ECG ผิดปกติ</b>',
E='เคมีเต็มขนาดทำให้<b>เซลล์แตกเพิ่มขณะไตกำลังเสี่ยง</b> — ไม่มีสถานการณ์ใดที่เริ่มเคมีเต็มขนาดก่อนแก้ TLS ที่เกิดแล้ว เพราะต้องให้น้ำ ลด uric acid และคุม K ก่อน แล้วจึง<b>เริ่มด้วยขนาดต่ำ</b>'),
trap='จำตำราเก่าว่าต้อง<b>ให้ NaHCO3 เพื่อ alkalinize ปัสสาวะ</b> หรือเห็น Ca ต่ำแล้วรีบเติม — ทั้งสองอย่างเพิ่มการตกของ calcium phosphate ให้แก้ที่<b>น้ำ uric acid K และ phosphate</b> ก่อน',
summary=[
'TLS = <b>K สูง PO4 สูง uric acid สูง Ca ต่ำ</b> มักเกิด 12–72 ชั่วโมงหลังเริ่มเคมี หรือเกิดเองก่อนได้',
'Lab TLS (Cairo-Bishop): ผิดปกติอย่างน้อย 2 ข้อจาก <b>uric acid ≥8, K ≥6, PO4 ≥6.5, Ca ≤7</b>',
'น้ำ <b>2–3 L/m²/วัน ไม่ใส่ K, Ca หรือ phosphate</b> เป้าปัสสาวะราว 80–100 mL/m²/ชั่วโมง',
'Rasburicase <b>0.2 mg/kg IV</b> เมื่อเสี่ยงสูงหรือ uric acid สูงแล้ว; <b>ห้ามใช้ใน G6PD deficiency</b>',
'Allopurinol ใช้<b>ป้องกันในกลุ่มเสี่ยงปานกลาง</b> ไม่ลดของเดิมที่สูงแล้ว และทำให้ xanthine สะสมได้',
'K สูงมี ECG เปลี่ยน: <b>calcium gluconate → insulin + glucose, salbutamol</b> แล้วขับออกหรือทำ dialysis',
'เรียกทีมไตเพื่อ <b>dialysis</b> เมื่อปัสสาวะไม่ออก น้ำเกิน หรือ K กับ phosphate คุมไม่ได้; ตรวจ lab ทุก 4–6 ชั่วโมง'],
opinion='เห็นด้วยกับ A <b>ความมั่นใจสูง</b>ตามช้อยในเว็บ — คีย์ในไฟล์ถูกเรื่อง hydration แต่ <b>alkalinize urine ไม่แนะนำเป็นประจำแล้ว</b> ตาม consensus 2010 เว็บจึงแก้ส่วนนี้ หากพบช้อยเดิมในข้อสอบเก่า ตัวที่มี hydration ยังเป็นคำตอบที่ดีที่สุด',
mnemonic='<b>"TLS: น้ำมาก + Rasburicase · ไม่ด่าง ไม่เติม Ca ถ้าไม่มีอาการ"</b>',
guide='Tumor Lysis Syndrome Consensus Guidelines (Cairo et al., Br J Haematol 2010); Nelson Textbook of Pediatrics 22nd ed. (Oncologic emergencies)',
variants=[
'เด็กชาย Burkitt lymphoma ขาด G6PD uric acid 12 → <b>ให้น้ำ + allopurinol เลี่ยง rasburicase</b>',
'เด็ก TLS มี tetany และ QT ยาว Ca 6.2 → <b>calcium gluconate IV ช้า ๆ พร้อมเฝ้า ECG</b>',
'เด็กได้ rasburicase แล้วเขียวคล้ำ SpO2 86% PaO2 ปกติ → <b>methemoglobinemia หยุดยา ตรวจ G6PD</b>',
'เด็ก ALL TLS ปัสสาวะไม่ออก 8 ชั่วโมง K 7.4 น้ำท่วมปอด → <b>dialysis ด่วน</b>'])
P[K('x12')]=dict(
interp='เด็ก<b>ตัวเตี้ย ลานสายตาด้านนอกหายสองข้าง ปัสสาวะมากและดื่มน้ำมาก</b> MRI เห็นก้อนเหนือ sella เป็นถุงน้ำมีหินปูน — ถามการวินิจฉัยจาก<b>ตำแหน่งและลักษณะก้อน</b>',
why='Craniopharyngioma เกิดจากเซลล์ที่เหลือของ <b>Rathke pouch</b> อยู่บริเวณ suprasellar เป็นเนื้องอกโตช้า แต่กดหลายโครงสร้าง: กด <b>optic chiasm</b> เกิด bitemporal hemianopia กดต่อมใต้สมองส่วนหน้าทำให้ขาด GH จึงเตี้ย และกด hypothalamus หรือก้านต่อมใต้สมองจนขาด ADH เกิด <b>central diabetes insipidus</b> ชนิดในเด็กมักเป็น adamantinomatous มี<b>ถุงน้ำและหินปูน</b> · ตรงคีย์ในไฟล์ตอบ A ที่จดว่า <b>"โดน Hypothalamus"</b> แต่ลายมือที่โยง polydipsia กับ SIADH ไม่ถูก เพราะ SIADH ทำให้ปัสสาวะน้อยและ Na ต่ำ',
wrong=dict(
B='ก้อนที่ pineal กด tectum ทำให้<b>มองขึ้นบนไม่ได้และ hydrocephalus</b> แต่ germinoma ทำให้เกิด DI ได้ — จะถูกถ้าเป็นเด็กชาย 13 ปีปวดหัว อาเจียน <b>upward gaze palsy</b> และมีก้อนที่ pineal',
C='Medulloblastoma อยู่ที่ <b>cerebellar vermis</b> กด fourth ventricle ไม่กระทบ chiasm — จะถูกถ้าเป็นเด็ก 6 ปีปวดหัวตอนเช้า อาเจียน <b>เดินเซ ลำตัวโคลง</b> และมีก้อนทึบกลาง posterior fossa',
D='Pilocytic astrocytoma ที่ cerebellum เป็น<b>ถุงน้ำมีก้อนเล็กติดผนัง</b>ใน posterior fossa — จะถูกถ้าเป็นเด็ก 8 ปี <b>มือสั่นและเซข้างเดียว</b> ชี้นิ้วพลาดเป้า ค่อยเป็นหลายเดือน',
E='Brainstem glioma ทำให้<b>เส้นประสาทสมองหลายเส้นเสียร่วมกับแขนขาอ่อนแรง</b> — จะถูกถ้าเป็นเด็ก 7 ปีตาเข หน้าเบี้ยว กลืนลำบาก เดินเซใน 1 เดือน และ <b>pons โตทั้งก้อน</b>'),
trap='จำว่าเนื้องอกสมองกับปัสสาวะมากคือ <b>SIADH</b> หรือเลือก pinealoma เพราะ germinoma ทำให้เกิด DI ได้ — แยกด้วย<b>ตำแหน่ง suprasellar หินปูน และลานสายตา</b> และจำว่า DI คือขาด ADH',
summary=[
'Craniopharyngioma: <b>suprasellar + ถุงน้ำ + หินปูน</b> ในเด็กพบหินปูนราว 90% พบมากช่วงอายุ 5–14 ปี',
'อาการ: <b>ปวดหัว ตามัว โตช้า ปัสสาวะมาก</b> วัยรุ่นอาจมาด้วยไม่เข้าวัยหนุ่มสาวหรืออ้วนขึ้นเร็ว',
'Central DI: <b>serum osmolality สูง Na สูง แต่ปัสสาวะเจือจาง</b>; ให้ desmopressin แล้วปัสสาวะเข้มขึ้น',
'SIADH ตรงข้ามกัน: <b>Na ต่ำ serum osmolality ต่ำ ปัสสาวะเข้มข้นและออกน้อย</b> รักษาด้วยการจำกัดน้ำ',
'ก้อน suprasellar อื่น: <b>germinoma, optic pathway glioma (NF1), LCH, pituitary adenoma</b> แยกด้วย MRI กับ marker',
'ก่อนผ่าตัดตรวจ <b>cortisol, free T4, TSH, IGF-1, Na</b>; ให้ hydrocortisone ก่อน levothyroxine เสมอ',
'รักษา: <b>ผ่าตัด ± ฉายรังสี</b> อัตรารอดสูง แต่มักเหลือ hypopituitarism, DI และ hypothalamic obesity'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b>ตามโจทย์ในเว็บ — ต้นฉบับมีแค่ brain tumor กับ polydipsia ซึ่ง <b>pineal germinoma ก็เป็นได้</b> เว็บจึงเติมตัวเตี้ย ลานสายตา และ MRI ลายมือที่เขียน SIADH ควรแก้เป็น central DI',
mnemonic='<b>"Cranio = Chiasm + Calcified Cyst + เตี้ย + DI (ไม่ใช่ SIADH)"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Brain tumors in childhood; Diabetes insipidus)',
variants=[
'เด็กชาย 12 ปี DI ก้าน pituitary หนา β-hCG ใน CSF สูงเล็กน้อย → <b>germinoma</b>',
'เด็ก 4 ปี DI มีรอยโรคกะโหลกแบบ punched-out และผื่นหนังศีรษะเรื้อรัง → <b>Langerhans cell histiocytosis</b>',
'หลังผ่าตัด craniopharyngioma วันแรก ปัสสาวะ 8 mL/kg/ชม. Na 156 → <b>central DI ให้น้ำและ desmopressin</b>',
'เด็ก 5 ปี มีปาน café-au-lait 8 จุด ตามัวลง ก้อนที่ optic chiasm → <b>optic pathway glioma ใน NF1</b>'])
P[K('x13')]=dict(
interp='เด็กเล็กมี<b>ก้อนในท้องร่วมกับขาโตไม่เท่ากัน (hemihypertrophy)</b> = กลุ่มที่เสี่ยง Wilms tumor และ hepatoblastoma — ถาม <b>marker</b> ที่ช่วยวินิจฉัยได้มากที่สุด',
why='Hemihypertrophy หรือ lateralized overgrowth อยู่ในกลุ่มเดียวกับ Beckwith-Wiedemann จากความผิดปกติของ <b>imprinting ที่ 11p15</b> ทำให้เสี่ยงเนื้องอกตัวอ่อนสองชนิดเด่น คือ <b>Wilms tumor ซึ่งไม่มี marker จำเพาะในเลือด และ hepatoblastoma ซึ่ง AFP สูงราว 90%</b> ในช้อยที่มี AFP จึงให้ข้อมูลมากที่สุด ใช้ทั้งวินิจฉัยและติดตามผล ควรทำ ultrasound คู่กันเพื่อดูว่าก้อนมาจากตับหรือไต · คีย์ในไฟล์ตอบ E โดยจดว่า <b>"R/O Neuroblastoma"</b> แต่เว็บตอบ D เพราะ hemihypertrophy ไม่ใช่ลักษณะเด่นของ neuroblastoma',
wrong=dict(
A='CEA ใช้<b>ติดตามมะเร็งลำไส้ใหญ่</b>เป็นหลัก ไม่จำเพาะและแทบไม่ใช้ในก้อนท้องเด็กเล็ก — จะถูกถ้าเป็นวัยรุ่น 17 ปี <b>familial adenomatous polyposis</b> ถ่ายเป็นเลือด พบมะเร็งลำไส้ใหญ่',
B='CA-125 สูงใน <b>epithelial ovarian tumor</b> ซึ่งพบน้อยมากก่อนวัยรุ่น — จะถูกถ้าเป็นหญิง 19 ปีท้องโตขึ้นช้า ๆ มี<b>ก้อนรังไข่เป็นถุงน้ำหลายช่อง</b>และ ascites โดย AFP กับ hCG ปกติ',
C='hCG มาจาก <b>trophoblast และ germ cell tumor</b> ไม่ใช่ marker หลักของก้อนตับหรือไต — จะถูกถ้าเป็นหญิง 13 ปีมีก้อนที่ท้องน้อย <b>ผลตรวจตั้งครรภ์บวก แต่มดลูกว่าง</b> สงสัย choriocarcinoma',
E='Urine VMA และ HVA เป็น marker ของ <b>neuroblastoma</b> ที่หลั่ง catecholamine — จะถูกถ้าเป็นเด็ก 2 ปีซีด ปวดกระดูก <b>รอบตาเขียวช้ำ</b> ก้อนแข็งขรุขระข้ามแนวกลาง และแขนขาเท่ากันดี'),
trap='เห็น<b>ก้อนในท้องเด็กเล็ก</b>แล้วตอบ VMA ทันทีเพราะนึกถึง neuroblastoma — คำที่ตัดสินคือ <b>asymmetrical leg hypertrophy</b> ซึ่งพาไปหา Wilms tumor กับ hepatoblastoma และมีแค่ตัวหลังที่มี marker',
summary=[
'Hemihypertrophy + ก้อนในท้อง: นึกถึง <b>Wilms tumor (ไต) และ hepatoblastoma (ตับ)</b> ก่อนโรคอื่น',
'AFP สูงใน <b>hepatoblastoma, yolk sac tumor และ HCC</b> ใช้ดูผลการรักษาและการกลับเป็นซ้ำ',
'ทารกปกติมี <b>AFP สูงมากตั้งแต่แรกเกิด</b> แล้วลดถึงระดับผู้ใหญ่ราว 8–12 เดือน ต้องเทียบค่าตามอายุ',
'Wilms: <b>เด็ก 2–5 ปี ดูสบายดี ก้อนเรียบมักไม่ข้ามแนวกลาง</b> อาจมี hematuria หรือความดันสูง',
'Neuroblastoma: <b>ก้อนขรุขระข้ามแนวกลาง ป่วย ปวดกระดูก</b> ตาช้ำ มีหินปูน; ส่ง urine VMA/HVA และ MIBG scan',
'ตรวจต่อ: <b>ultrasound ท้องก่อน แล้ว CT หรือ MRI</b> และภาพปอด; เลี่ยงการคลำท้องแรงหรือซ้ำบ่อย',
'เด็กที่มี hemihypertrophy หรือ BWS: <b>เฝ้าระวังด้วย AFP และ ultrasound ท้องทุก 3 เดือน</b>ในวัยเด็กเล็ก'],
opinion='เห็นด้วยกับเว็บที่ตอบ D <b>ความมั่นใจปานกลางถึงสูง</b> แม้คีย์ตอบ E — hemihypertrophy ชี้ hepatoblastoma มากกว่า neuroblastoma และตรงกับข้อ AFP ในชุดเดียวกัน แต่โจทย์<b>ไม่บอกตำแหน่งก้อน</b> ถ้าเป็น Wilms AFP จะปกติ',
mnemonic='<b>"ขาโตข้างเดียว = Wilms (ไม่มี marker) + Hepatoblastoma (AFP) · ตาช้ำ = Neuroblastoma (VMA)"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Neoplasms of the liver; Neoplasms of the kidney; Neuroblastoma); AACR Pediatric Cancer Predisposition Surveillance Recommendations: Beckwith-Wiedemann (2024)',
variants=[
'เด็ก 3 ปีสบายดี ก้อนเรียบที่เอวซ้าย ไม่มีม่านตา → <b>Wilms tumor ใน WAGR (11p13)</b>',
'เด็ก 2 ปีตากระตุกหลายทิศทาง กล้ามเนื้อกระตุก เดินเซ → <b>หา neuroblastoma ส่ง urine VMA/HVA</b>',
'ทารกลิ้นโต omphalocele น้ำตาลต่ำแรกเกิด → <b>Beckwith-Wiedemann ตรวจ methylation 11p15</b>',
'เด็กหญิง 2 ปีมีก้อนที่ก้นกบ AFP สูงมาก → <b>yolk sac tumor ใน sacrococcygeal teratoma</b>'])
save(P,'data_ped','zq69B3_03')
