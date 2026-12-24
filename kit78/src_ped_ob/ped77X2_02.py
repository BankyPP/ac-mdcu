from _save import save,mkap
K=lambda n:'MDCU77|RoX|'+n
P={}
P[K('16')]=dict(
interp='เด็กชาย 5 ปี<b>เลือดกำเดาไหลเอง เกล็ดเลือดปกติ PT ใกล้ปกติ แต่ PTT 70 วินาที</b> = <b>isolated prolonged aPTT</b> — ถามการตรวจขั้นถัดไปที่เหมาะที่สุด',
why='PT ใกล้ปกติขณะ aPTT ยาวสองเท่า ชี้ว่าปัญหาอยู่ใน <b>intrinsic pathway</b> คือ factor VIII, IX, XI, XII หรือมี<b>สารยับยั้ง</b> การตรวจที่แยกสองกลุ่มนี้คือ <b>mixing study</b> ผสม plasma เด็กกับ plasma ปกติ 1:1 แล้ววัดทันทีและหลัง incubate 37 °C 1–2 ชั่วโมง ถ้า <b>aPTT กลับมาปกติ = ขาด factor</b> ให้วัด VIII, IX, XI ต่อ ถ้า<b>ไม่แก้ = มี inhibitor</b> เช่น lupus anticoagulant หรือแอนติบอดีต่อ factor VIII เด็กชายที่เลือดออกง่ายควรนึกถึง hemophilia และตรวจ VWF ด้วย · ไฟล์ไม่มีคีย์ทางการ มีวงและเครื่องหมายถูกที่ A พร้อมจด <b>"aPTT prolonged"</b>',
wrong=dict(
B='Fibrinogen อยู่ใน common pathway ถ้าต่ำมากต้องทำให้<b>ทั้ง PT, aPTT และ TT ยาว</b> — จะถูกถ้าเป็นเด็กติดเชื้อในกระแสเลือด มีจ้ำเลือด <b>PT และ aPTT ยาวทั้งคู่ เกล็ดเลือด 40,000</b> สงสัย DIC',
C='Factor VII อยู่ใน extrinsic pathway ขาดแล้ว <b>PT ยาวตัวเดียว aPTT ปกติ</b> ซึ่งตรงข้ามกับผลนี้ — จะถูกถ้าเป็นเด็ก 5 ปีเลือดกำเดาบ่อย ตับปกติ <b>PT 28 วินาที aPTT 33 วินาที</b> ให้ vitamin K แล้วไม่ดีขึ้น',
D='Thromboelastography ดูการสร้างและสลายลิ่มเลือดทั้งกระบวนการ <b>บอกไม่ได้ว่าขาด factor ตัวใด</b> — จะถูกถ้าเป็นเด็กผ่าตัดหัวใจ<b>เลือดออกมากในห้องผ่าตัด</b> ต้องเลือกส่วนประกอบเลือดอย่างรวดเร็ว',
E='Platelet aggregation ใช้หา platelet function defect ซึ่ง <b>aPTT ปกติ</b> — จะถูกถ้าเป็นเด็ก 5 ปีเลือดกำเดาและจ้ำเลือดตั้งแต่ทารก <b>เกล็ดเลือด 300,000 PT/aPTT ปกติ</b> สงสัย Glanzmann thrombasthenia'),
trap='เห็นเลือดกำเดาแล้วคิดว่าเป็นปัญหาเกล็ดเลือดจึงเลือก E — ให้เชื่อ<b>ผล coagulogram</b>: aPTT ยาวตัวเดียวต้องเริ่มที่ <b>mixing study</b> และช้อย C ลวงด้วย factor ที่กระทบ PT ไม่ใช่ aPTT',
summary=[
'<b>aPTT ยาวตัวเดียว</b>: ขาด VIII, IX, XI, XII, von Willebrand disease, heparin ปน หรือมี inhibitor',
'<b>PT ยาวตัวเดียว</b>: ขาด factor VII, ขาด vitamin K ระยะแรก, โรคตับระยะแรก หรือได้ warfarin',
'<b>ยาวทั้งคู่</b>: ขาด vitamin K มาก ตับวาย DIC หรือขาด I, II, V, X; ใช้เกล็ดเลือดและ fibrinogen ช่วยแยก',
'Mixing แก้ทันทีแต่<b>ยาวขึ้นหลัง incubate</b> = inhibitor ต่อ factor VIII; ไม่แก้ตั้งแต่ต้น = lupus anticoagulant',
'Hemophilia A/B เป็น <b>X-linked</b>; รุนแรง &lt;1% · ปานกลาง 1–5% · น้อย &gt;5–40% ของ factor activity',
'ขาด factor XII ทำให้ <b>aPTT ยาวมากแต่ไม่มีเลือดออก</b> ผ่าตัดได้โดยไม่ต้องให้ factor ทดแทน',
'ก่อนส่งต่อให้ตัดสาเหตุลวง: <b>เจาะผ่านสายที่มี heparin หลอดเลือดไม่เต็ม หรือ Hct สูงเกิน 55%</b>'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ทางการ รอยวงในไฟล์ชี้ A ตรงกัน ในทางปฏิบัติหลายแห่งส่ง <b>factor VIII, IX และ VWF</b> พร้อมกันได้เลยในเด็กชายที่เลือดออก แต่ไม่มีช้อยนั้น',
mnemonic='<b>"PTT ยาวตัวเดียว → Mix: แก้ = ขาด factor · ไม่แก้ = inhibitor"</b>',
guide='WFH Guidelines for the Management of Hemophilia 3rd ed. (2020); Nelson Textbook of Pediatrics 22nd ed. (Hemorrhagic and thrombotic diseases)',
variants=[
'เด็กชาย 2 ปีเข่าบวมหลังหกล้มเบา ๆ aPTT 90 mixing แก้ได้ ขั้นต่อไปตรวจอะไร → <b>factor VIII และ IX</b>',
'เด็กเตรียมผ่าทอนซิล aPTT 60 ไม่เคยเลือดออก mixing ไม่แก้ตั้งแต่แรก → <b>lupus anticoagulant</b>',
'เด็กหญิงประจำเดือนมามาก แม่เลือดกำเดาบ่อย aPTT 42 เกล็ดเลือดปกติ → <b>ตรวจ VWF antigen/activity</b>',
'เด็ก hemophilia A รุนแรง ล้มศีรษะกระแทก ยังรู้ตัวดี ทำอะไรก่อน → <b>ให้ factor VIII ทันทีก่อนทำ CT</b>'])
P[K('17')]=dict(
interp='เด็กชาย 3 ปี<b>ไข้ ซีด</b> ไขกระดูกตามคำบรรยายเป็น<b>แผ่น blast หน้าตาเหมือนกัน N:C ratio สูง</b> = <b>acute leukemia</b> — ถามการตรวจที่ช่วยยืนยันชนิดโรคมากที่สุด',
why='ไขกระดูกที่ถูก blast แทนที่ทั้งแผ่นบอกว่าเป็น acute leukemia แต่รูปร่างอย่างเดียว<b>แยก lymphoid กับ myeloid ได้ไม่แน่นอน</b> จึงต้องทำ <b>immunophenotype ด้วย flow cytometry</b> หาโปรตีนบนและในเซลล์: <b>B-ALL</b> CD19, CD10, CD79a, TdT · <b>T-ALL</b> cytoplasmic CD3, CD7 · <b>AML</b> CD13, CD33, MPO ผลได้เร็วภายใน 1–2 วัน ใช้เลือกสูตรยา และเป็นลายนิ้วมือไว้ติดตาม <b>MRD</b> ส่วน chromosome ใช้จัดกลุ่มเสี่ยงในขั้นต่อไป · ไฟล์ไม่มีคีย์ทางการ มีจุดแดงที่ D กากบาทหลัง A และจดข้างรูปว่า <b>"Blast 100%"</b>',
wrong=dict(
A='Urine VMA/HVA ใช้กับ neuroblastoma ซึ่งในไขกระดูกเป็น<b>กลุ่มก้อนหรือ rosette</b> ปนกับเซลล์ปกติ — จะถูกถ้าเป็นเด็ก 2 ปี<b>ตาช้ำสองข้าง</b> ก้อนในท้องข้ามแนวกลาง และไขกระดูกพบเซลล์เกาะเป็นกลุ่ม',
B='AFP เป็น marker ของ <b>hepatoblastoma และ yolk sac tumor</b> ซึ่งไม่ค่อยลามไขกระดูกแบบนี้ — จะถูกถ้าเป็นเด็ก 1 ปี<b>ก้อนที่ตับกลีบขวา</b> เกล็ดเลือด 800,000 โดยไม่มี blast ในเลือด',
C='CT ท้องใช้ดูตำแหน่งและขอบเขตของ<b>ก้อนเนื้องอก</b> ไม่บอกชนิดของ blast — จะถูกถ้าเป็นเด็ก 3 ปีสบายดี <b>คลำได้ก้อนที่เอวข้างเดียวและปัสสาวะเป็นเลือด</b> US สงสัย Wilms tumor',
E='Chromosome บอก<b>พยากรณ์และยามุ่งเป้า</b> เช่น BCR::ABL1 แต่ใช้เวลานานกว่าและหลายรายผลปกติ — จะถูกถ้าเป็นเด็ก 5 ปี cytopenia เรื้อรัง ไขกระดูกมี<b>เซลล์ dysplasia แต่ blast 3%</b> ต้องหา monosomy 7'),
trap='เห็นเซลล์กลมน้ำเงินแล้วนึกถึง neuroblastoma จึงเลือก VMA — ดูว่า<b>เกาะกลุ่มหรือเต็มแผ่น</b> และอย่าสลับ D กับ E: <b>immunophenotype บอกว่าเป็นโรคอะไร</b> ส่วน chromosome บอกความเสี่ยง',
summary=[
'ลำดับตรวจ acute leukemia: <b>CBC/smear → ไขกระดูก → immunophenotype → chromosome/FISH/molecular</b>',
'<b>B-ALL</b>: CD19, CD22, CD79a, CD10, TdT เป็นราว 80–85% ของ ALL เด็ก และพยากรณ์ดีที่สุดในช่วง 1–9 ปี',
'<b>T-ALL</b>: cytoplasmic CD3, CD7, CD5 พบในเด็กชายโต WBC สูง และมี mediastinal mass บ่อยกว่า',
'<b>AML</b>: MPO, CD13, CD33, CD117; พบ Auer rod หรือ t(8;21), inv(16), t(15;17) ช่วยยืนยันชนิด',
'<b>Neuroblastoma</b> ในไขกระดูก: เกาะกลุ่ม CD56 บวก CD45 ลบ; ยืนยันด้วย urine VMA/HVA และ MIBG scan',
'ตรวจเพิ่มแรกรับ: <b>K, Ca, phosphate, uric acid, creatinine, LDH, PT/aPTT, CXR</b> และเจาะ CSF เพื่อ staging',
'<b>MRD สิ้นสุด induction</b> เป็นตัวพยากรณ์ที่แรงที่สุดใน ALL ใช้ตัดสินว่าจะเพิ่มความเข้มของยาหรือไม่'],
opinion='เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ทางการ รอยแก้ในไฟล์ชี้ D เช่นกัน เว็บมีแค่<b>คำบรรยายรูป</b> แต่โน้ตว่า blast เต็มทั้งภาพสนับสนุน leukemia การตรวจจริงส่ง immunophenotype กับ chromosome จากตัวอย่างเดียวกัน',
mnemonic='<b>"Immunophenotype = ชนิด · Chromosome = ความเสี่ยง · VMA = เซลล์เกาะกลุ่ม"</b>',
guide='WHO Classification of Haematolymphoid Tumours 5th ed.; NCCN Guidelines: Pediatric Acute Lymphoblastic Leukemia; Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก 4 ปี blast 80% flow พบ CD19 CD10 TdT บวก MPO ลบ วินิจฉัยว่าเป็นอะไร → <b>B-cell precursor ALL</b>',
'เด็ก ALL พบ BCR::ABL1 ควรเพิ่มยาชนิดใดเข้าไปกับเคมีบำบัด → <b>tyrosine kinase inhibitor</b>',
'วัยรุ่น blast 60% มี Auer rod และ MPO บวก แต่ไม่มี t(15;17) วินิจฉัยว่าเป็นอะไร → <b>AML ที่ไม่ใช่ APL</b>',
'เด็กสงสัย leukemia เจาะดูดไขกระดูกไม่ได้เนื้อ (dry tap) ควรทำอะไรต่อ → <b>bone marrow biopsy</b>'])
P[K('18')]=dict(
interp='เด็ก autism 4 ปี<b>กินแต่ผลไม้กับนม</b> ซีด 2 เดือน <b>Hb 5.6 MCV 48 RDW 20%</b> เกล็ดเลือดสูงเล็กน้อย ไม่มีตับม้ามโต = <b>iron deficiency anemia</b> — ถามการตรวจที่เหมาะที่สุด',
why='นมวัวมีเหล็กน้อย calcium และ casein ขัดการดูดซึม ส่วนผลไม้แทบไม่มีเหล็ก เด็กจึงใช้เหล็กสะสมจนหมดและซีดช้า ๆ ลำดับคือ <b>ferritin ลดก่อน → serum iron ลด TIBC เพิ่ม → MCV ลด RDW เพิ่ม → Hb ลด</b> MCV 48 กับ RDW 20% โดยไม่มีเหลืองหรือม้ามโตชี้ขาดเหล็กมากกว่า thalassemia <b>Ferritin</b> สะท้อนเหล็กสะสมโดยตรง ในเด็ก &lt;5 ปี <b>ต่ำกว่า 12 ng/mL</b> ยืนยันได้ ควรดู CRP ร่วมเพราะการอักเสบทำให้สูงลวง · ไฟล์ไม่มีคีย์ทางการ มีวงแดงที่ D พร้อมจด <b>"Anemia → Reticulocyte"</b> แต่จุดแดงอยู่ที่ A',
wrong=dict(
B='Hb typing ใช้หา thalassemia ซึ่งมักมี<b>เหลือง ม้ามโต หรือประวัติครอบครัว</b> และขาดเหล็กทำให้ HbA2 ต่ำลวง — จะถูกถ้าเป็นเด็ก 4 ปีกินอาหารครบ ซีดเหลือง <b>ม้ามโต MCV 60</b> ferritin ปกติ',
C='Inclusion bodies ย้อม supravital เพื่อหา <b>HbH</b> ใน α-thalassemia — จะถูกถ้าเป็นเด็ก 4 ปีซีดเหลืองเรื้อรัง ตับม้ามโต <b>ซีดลงเร็วทุกครั้งที่มีไข้</b> Hb typing จากเลือดเก่าไม่เห็นแถบ H เพราะสลายง่าย',
D='Reticulocyte แยก<b>สร้างน้อยกับแตกมาก</b> ใช้เป็นขั้นแรกเมื่อยังไม่รู้สาเหตุ แต่ไม่ยืนยันว่าขาดเหล็ก — จะถูกถ้าเป็นเด็ก 4 ปีซีดเฉียบพลัน <b>MCV 85 เม็ดเลือดขาวและเกล็ดเลือดปกติ</b> ยังไม่รู้ว่าสร้างน้อยหรือแตก',
E='การเจาะไขกระดูกเจ็บและเกินจำเป็น เพราะ<b>ผิดปกติแค่เม็ดเลือดแดงและมีสาเหตุชัด</b> — จะถูกถ้าเป็นเด็ก 4 ปีซีด มีไข้ ปวดกระดูก <b>WBC 2,000 เกล็ดเลือด 30,000</b> ตับม้ามโต'),
trap='ท่องว่าซีดทุกรายต้องเริ่มที่ reticulocyte แล้วเลือก D — เมื่อ<b>ประวัติอาหาร + MCV ต่ำมาก + RDW สูง</b>ชี้โรคแล้ว ให้เลือกการตรวจที่<b>ยืนยันสาเหตุ</b>คือ ferritin ไม่ใช่การตรวจที่จัดกลุ่มกว้าง ๆ',
summary=[
'IDA: <b>MCV ต่ำ RDW สูง ferritin ต่ำ TIBC สูง transferrin saturation ต่ำ</b> และเกล็ดเลือดมักสูงตาม',
'เกณฑ์ WHO 2020: ferritin <b>&lt;12 ในเด็ก &lt;5 ปี · &lt;15 ng/mL ในอายุ ≥5 ปี</b>; มีการอักเสบใช้เกณฑ์สูงกว่านี้',
'<b>Mentzer index</b> = MCV ÷ RBC count: &gt;13 เอียงไปทางขาดเหล็ก &lt;13 เอียงไปทาง thalassemia trait',
'รักษา: elemental iron <b>3–6 mg/kg/วัน</b> ให้ห่างจากนม และกินต่ออีก 2–3 เดือนหลัง Hb กลับมาปกติ',
'ตอบสนอง: <b>reticulocyte ขึ้นใน 5–10 วัน · Hb เพิ่ม ≥1 g/dL ใน 4 สัปดาห์</b> ถ้าไม่ขึ้นให้ทบทวนการกินยาและโรคอื่น',
'ซีดเรื้อรังร่างกายปรับตัวแล้ว ให้ PRC เฉพาะเมื่อ<b>มีหัวใจวายหรือไม่คงที่</b> ให้ช้า ๆ ทีละน้อย ป้องกันน้ำเกิน',
'ป้องกัน: จำกัดนมวัว <b>ไม่เกิน 16–24 ออนซ์ต่อวัน</b> เพิ่มเนื้อแดง ตับ ไข่ และดูแลเรื่องเลือกกินในเด็ก autism'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ทางการ รอยแก้ในไฟล์ชี้ A แม้มีวงที่ D อยู่ด้วย และตรงกับ MDCU72 RoC ที่เป็นโจทย์เดียวกัน ในงานจริงส่ง <b>reticulocyte ร่วมด้วยได้</b> เพื่อเป็นค่าตั้งต้นก่อนให้เหล็ก',
mnemonic='<b>"นมเยอะ ไม่กินเนื้อ + MCV ต่ำ RDW สูง → Ferritin"</b>',
guide='WHO Guideline on use of ferritin concentrations to assess iron status (2020); Nelson Textbook of Pediatrics 22nd ed. (Iron-deficiency anemia)',
variants=[
'เด็ก 1 ปีซีดเล็กน้อย กินแต่นม Hb 9.5 MCV 65 สุขภาพดี เริ่มอย่างไร → <b>ลองให้เหล็กแล้วตรวจซ้ำ 4 สัปดาห์</b>',
'เด็กกินเหล็กครบ 2 เดือน Hb ไม่ขึ้น ferritin 80 พ่อ MCV 62 ควรตรวจอะไร → <b>Hb typing และ α-thal PCR</b>',
'วัยรุ่นหญิงซีด ferritin 5 ให้เหล็กแล้วกลับมาต่ำซ้ำ ปวดท้องและน้ำหนักลด → <b>หา celiac หรือ IBD</b>',
'เด็กข้ออักเสบเรื้อรัง Hb 9.5 ferritin 250 serum iron ต่ำ TIBC ต่ำ → <b>anemia of inflammation</b>'])
P[K('19')]=dict(
interp='เด็ก 6 ปีมี <b>chronic liver failure จ้ำเลือดง่าย PT 31 และ aPTT 55 วินาที</b> แต่<b>เกล็ดเลือด 350,000</b> = ขาด factor หลายตัวโดยไม่ใช่ DIC — ถามการวินิจฉัยที่น่าจะเป็นที่สุด',
why='PT ยาวเกือบสามเท่าแต่ aPTT ยาวไม่ถึงสองเท่า แปลว่า <b>factor VII ลดมากที่สุด</b> เข้ากับการขาด vitamin K ซึ่งใช้เติม γ-carboxyl ให้ <b>factor II, VII, IX, X</b> และ protein C, S โรคตับเรื้อรังในเด็กมักมี<b>น้ำดีคั่ง</b> เช่น biliary atresia จึงดูดซึม vitamin ที่ละลายในไขมันได้น้อย เกล็ดเลือดปกติค้าน DIC การพิสูจน์คือให้ vitamin K ทางหลอดเลือดแล้ว <b>PT ควรสั้นลงใน 24 ชั่วโมง</b> ถ้าไม่ดีขึ้นแปลว่าตับสร้าง factor ไม่ไหว · ไฟล์ไม่มีคีย์ทางการ มีวงและเครื่องหมายถูกที่ C พร้อมจด <b>"aPTT, PT prolonged"</b>',
wrong=dict(
A='Dysfibrinogenemia พบในโรคตับได้จริง แต่ตัวเด่นคือ <b>thrombin time ยาว</b> และ PT ไม่ค่อยยาวขนาดนี้ — จะถูกถ้าเป็นเด็กโรคตับที่<b>ให้ vitamin K แล้ว TT ยังยาว</b> fibrinogen activity ต่ำกว่าปริมาณ antigen มาก',
B='Acquired hemophilia คือแอนติบอดีต่อ factor VIII ทำให้ <b>aPTT ยาวตัวเดียว PT ปกติ</b> — จะถูกถ้าเป็นเด็กเป็น SLE มีจ้ำเลือดใหญ่ <b>aPTT 80 PT 12</b> และ mixing study ไม่แก้หลัง incubate',
D='Hypofibrinolysis ทำให้ลิ่ม fibrin <b>สลายช้า จึงไม่ใช่สาเหตุของจ้ำเลือด</b> และไม่ทำให้ PT/aPTT ยาว — จะถูกถ้าเป็นเด็กเยื่อบุตาอักเสบเป็นแผ่นแข็งเรื้อรัง <b>plasminogen activity ต่ำมาก</b> แต่ PT/aPTT ปกติ',
E='DIC ใช้ทั้ง factor และเกล็ดเลือด จึงควรมี<b>เกล็ดเลือดต่ำ fibrinogen ต่ำ D-dimer สูง</b> — จะถูกถ้าเป็นเด็ก 6 ปี septic shock เลือดซึมจากรอยเจาะ <b>เกล็ดเลือด 35,000</b> และเห็น schistocyte'),
trap='เห็นตับวายกับ PT/aPTT ยาวแล้วตอบ DIC หรือ dysfibrinogenemia — เริ่มที่<b>เกล็ดเลือด</b>: ปกติ = ไม่ใช่ DIC แล้วดู <b>TT และ fibrinogen</b>: ถ้าไม่มีข้อมูลว่าผิดปกติ ให้คิดถึง vitamin K ก่อน',
summary=[
'Vitamin K–dependent: <b>II, VII, IX, X, protein C, S</b>; VII ครึ่งชีวิตสั้นสุดราว 6 ชั่วโมง PT จึงยาวก่อน',
'แยกด้วย factor: <b>V ปกติ VII ต่ำ = ขาด vitamin K · V และ VII ต่ำ VIII ปกติหรือสูง = ตับสร้างไม่ได้</b>',
'<b>DIC</b>: เกล็ดเลือดและ fibrinogen ต่ำ PT/aPTT ยาว D-dimer สูง และ factor VIII ต่ำเพราะถูกใช้หมด',
'กลุ่มเสี่ยงขาด vitamin K: <b>cholestasis, cystic fibrosis, short bowel, ได้ antibiotic นาน</b> และทารกที่ไม่ได้ฉีดแรกเกิด',
'รักษา: <b>vitamin K ฉีดช้า ๆ</b> ใน cholestasis กินอาจไม่ดูดซึม; ถ้าเลือดออกรุนแรงให้ FFP 10–15 mL/kg ร่วมด้วย',
'<b>INR ≥1.5 ที่ไม่แก้ด้วย vitamin K + encephalopathy</b> หรือ INR ≥2.0 = เกณฑ์ acute liver failure ในเด็ก',
'เด็กน้ำดีคั่งเรื้อรังต้องเสริม <b>vitamin A, D, E, K</b> และใช้ไขมัน MCT ซึ่งดูดซึมได้โดยไม่ต้องอาศัยน้ำดี'],
opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลาง</b> — ไฟล์ไม่มีคีย์ทางการ รอยวงในไฟล์ชี้ C ตรงกัน แต่ liver failure แท้จริงอธิบายด้วย<b>ตับสร้าง factor ลด</b>ซึ่งไม่มีในช้อย และไม่มีค่า TT หรือ factor V เรื่องเดียวกันใน MDCU76 RoD คีย์ตอบ dysfibrinogenemia',
mnemonic='<b>"PT นำ + เกล็ดเลือดปกติ = ขาด K · เกล็ดเลือดต่ำ = DIC · TT ยาว = fibrinogen"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Postneonatal vitamin K deficiency; Liver disease coagulopathy)',
variants=[
'ทารก 5 สัปดาห์กินนมแม่ ไม่เคยได้ vitamin K ซึม กระหม่อมโป่ง PT ยาวมาก → <b>late VKDB มีเลือดออกในสมอง</b>',
'เด็กตับวายได้ vitamin K IV แล้ว 24 ชั่วโมง INR ยัง 3.2 factor V ต่ำ → <b>ตับสร้าง factor ไม่ได้</b>',
'เด็ก biliary atresia หลังผ่าตัด Kasai ยังเหลือง ข้อมือบวม ALP สูง → <b>rickets จากขาด vitamin D</b>',
'เด็กกินยาเบื่อหนูกลุ่ม superwarfarin INR 6 ไม่มีเลือดออก รักษาด้วยอะไร → <b>vitamin K ขนาดสูงและให้นาน</b>'])
save(P,'data_ped','zq77X2_02')
