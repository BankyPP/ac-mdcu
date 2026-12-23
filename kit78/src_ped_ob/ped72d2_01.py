from _save import save,mkap
K=lambda n:'MDCU72|RoD|'+n
P={}
P[K('x5')]=dict(
interp='เด็กมี<b>เม็ดเลือดต่ำทั้งสามสาย (pancytopenia) ร่วมกับรูปร่างผิดปกติแต่กำเนิด</b> = ไขกระดูกสร้างไม่พอจากโรคพันธุกรรม — ถามกลุ่มโรคที่อธิบายทั้งสองอย่างพร้อมกัน',
why='รูปร่างผิดปกติเกิดตั้งแต่ในครรภ์ ส่วน pancytopenia มาทีหลัง สิ่งที่เชื่อมสองอย่างได้คือ<b>ยีนผิดปกติที่กระทบทั้งการสร้างอวัยวะและ stem cell</b> โรคที่พบบ่อยสุดคือ <b>Fanconi anemia</b> ซึ่งซ่อม DNA interstrand crosslink ไม่ได้ จึงเตี้ย หัวแม่มือหรือ radius ผิดรูป มี café-au-lait และไตผิดปกติ เม็ดเลือดเริ่มต่ำราว<b>อายุ 5–10 ปี</b> โดยมักมี macrocytosis และ HbF สูง คัดกรองด้วย <b>chromosomal breakage test (DEB หรือ MMC)</b> แล้วยืนยันด้วยยีน · ตรงคีย์ในไฟล์ตอบ A ซึ่งเป็นช้อยเดียวที่จดไว้ว่า <b>"inherited marrow failure syndrome"</b>',
wrong=dict(
B='Acquired aplastic anemia มี pancytopenia และไขกระดูกว่างเหมือนกัน แต่<b>รูปร่างปกติและเคยมี CBC ปกติ</b> — จะถูกถ้าเป็นเด็ก 10 ปีตัวสูงปกติ มีจ้ำเลือดและซีดหลัง<b>ตับอักเสบ 2 เดือน</b> ไขกระดูก cellularity 5% และ chromosomal breakage ปกติ',
C='ALL กดไขกระดูกจน pancytopenia ได้ แต่มักมี<b>ไข้ ปวดกระดูก ตับม้ามและต่อมน้ำเหลืองโต</b> — จะถูกถ้าเป็นเด็ก 4 ปีรูปร่างปกติ ไข้ 2 สัปดาห์ ปวดขา ม้ามโต และ<b>ไขกระดูกมี lymphoblast 80%</b>',
D='HLH เม็ดเลือดต่ำจากการอักเสบรุนแรงและ macrophage กินเม็ดเลือด — จะถูกถ้าเป็นทารก 5 เดือนรูปร่างปกติ <b>ไข้ไม่ลง 10 วัน ม้ามโต ferritin 12,000</b> triglyceride สูง และ fibrinogen ต่ำ',
E='Megaloblastic anemia ทำให้ pancytopenia แบบ MCV สูงได้ แต่<b>แก้ได้ด้วยวิตามินและไม่ทำให้รูปร่างผิดปกติ</b> — จะถูกถ้าเป็นทารก 9 เดือนกินนมแม่ที่แม่เป็น <b>vegan</b> ซีด พัฒนาการถดถอย พบ hypersegmented neutrophil'),
trap='เห็น pancytopenia แล้วตอบ aplastic anemia หรือ leukemia ทันที — คำที่ตัดสินคือ <b>dysmorphic features</b> จึงต้องวัดส่วนสูง ดู<b>หัวแม่มือ ผิวหนัง เล็บ และช่องปาก</b>ในเด็กที่เม็ดเลือดต่ำทุกคน',
summary=[
'<b>Fanconi anemia</b>: เตี้ย หัวแม่มือหรือ radius ผิดรูป café-au-lait ไตผิดปกติ ส่วนใหญ่ถ่ายทอดแบบ AR',
'<b>Dyskeratosis congenita</b>: เล็บผิดรูป ผิวลายร่างแห oral leukoplakia ตรวจพบ telomere สั้นมาก และเสี่ยงพังผืดที่ปอด',
'<b>Shwachman-Diamond</b>: neutropenia + ถ่ายไขมันจากตับอ่อนสร้าง enzyme ไม่พอ + กระดูกผิดปกติ',
'<b>Diamond-Blackfan</b>: ซีดสายเดียวก่อน 1 ปี reticulocyte ต่ำ MCV สูง หัวแม่มือมี 3 ข้อได้ มักตอบสนองต่อ steroid',
'ราว 1 ใน 4–1 ใน 3 ของ Fanconi <b>ไม่มีลักษณะภายนอกให้เห็น</b> จึงตรวจ breakage ในเด็กไขกระดูกฝ่อทุกคน',
'ติดตาม: <b>CBC และไขกระดูกเป็นระยะ เฝ้าระวัง MDS/AML</b> และมะเร็ง squamous ที่ช่องปาก คอ และอวัยวะเพศ',
'รักษาเม็ดเลือดให้หายได้ด้วย <b>HSCT แบบลดขนาดยาเคมีและรังสี</b> และต้องตรวจพี่น้องก่อนใช้เป็น donor'],
opinion='เห็นด้วยกับคำตอบ A ตรงคีย์ในไฟล์ <b>ความมั่นใจสูง</b> — ลักษณะผิดรูปตัดโรคที่เกิดภายหลังออก <b>ช้อย B–E เว็บเติมเอง</b> และโจทย์ไม่บอกว่าผิดรูปที่ใด จึงตอบได้แค่ระดับกลุ่มโรค ไม่ควรสรุปเป็น Fanconi ทันที',
mnemonic='<b>"เลือดต่ำ + หน้าตาหรือนิ้วแปลก = ไขกระดูกฝ่อแต่กำเนิด → ส่ง chromosomal breakage"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Inherited bone marrow failure syndromes with pancytopenia); Fanconi Anemia Clinical Care Guidelines 5th ed. (2020)',
variants=[
'เด็ก 7 ปีเตี้ย หัวแม่มือเล็ก pancytopenia MCV 104 ตรวจอะไรคัดกรอง → <b>chromosomal breakage test</b>',
'เด็กชาย 9 ปีเล็บกุด ลิ้นมีฝ้าขาว ผิวคอเป็นลายร่างแห เม็ดเลือดต่ำ → <b>dyskeratosis congenita</b>',
'ทารก 10 เดือนตัวเล็ก ถ่ายมันเหม็น ติดเชื้อซ้ำ neutrophil 400 → <b>Shwachman-Diamond syndrome</b>',
'ผู้ป่วย Fanconi จะปลูกถ่ายไขกระดูกจากพี่ชายที่แข็งแรง → <b>ตรวจ Fanconi ในพี่ก่อนเสมอ</b>'])
P[K('x6')]=dict(
interp='เด็ก 5 ปี<b>ปวดขาสองข้างตอนกลางคืน นวดแล้วดีขึ้น กลางวันวิ่งเล่นได้ ตรวจร่างกายปกติ</b> = growing pains (benign nocturnal limb pain) — ถามว่าต้องทำอะไรต่อ',
why='Growing pains วินิจฉัยได้<b>จากประวัติและการตรวจร่างกาย</b> เกณฑ์คือปวดสองข้างในกล้ามเนื้อ ไม่ใช่ที่ข้อ มาตอนเย็นหรือกลางคืนเป็นพัก ๆ เช้าหายสนิท และไม่กะเผลก เด็กคนนี้เข้าครบ และการ<b>นวดแล้วดีขึ้น</b>สนับสนุนอีก เพราะโรคที่กระดูกหรือข้อมักไม่ยอมให้จับ การตรวจเลือดหรือ X-ray จึงไม่ให้ประโยชน์และทำให้ครอบครัวกังวล ให้อธิบายว่าไม่อันตราย <b>นวด ประคบอุ่น ยืดน่องและต้นขาก่อนนอน</b> พร้อมบอกอาการที่ต้องกลับมา · ตรงคีย์ในไฟล์ขีดเลือกข้อ A พร้อมจด <b>"Growing pain ไม่เป็นอะไร"</b>',
wrong=dict(
B='US สะโพกใช้หา<b>น้ำในข้อ</b> เมื่อเด็กกะเผลกหรือขยับสะโพกแล้วเจ็บ — จะถูกถ้าเป็นเด็ก 5 ปีเพิ่งหายหวัด <b>ปวดขาหนีบขวา เดินกะเผลก</b> หมุนสะโพกเข้าในได้น้อย และต้องแยก transient synovitis จาก septic hip',
C='Bone marrow aspiration ใช้เมื่อสงสัย <b>leukemia หรือ neuroblastoma</b> ซึ่งต้องมีสัญญาณอื่นร่วม — จะถูกถ้าเป็นเด็ก 5 ปีปวดขาทั้งกลางวันกลางคืนจนไม่ยอมเดิน <b>ไข้ ซีด มีจ้ำ</b> และเกล็ดเลือด 40,000',
D='Prednisolone ใช้กับโรคอักเสบ ให้ก่อนวินิจฉัยอาจ<b>บดบัง leukemia</b> — จะถูกถ้าเป็นเด็ก 6 ปีปวดต้นขาสองข้าง <b>ลุกจากพื้นไม่ไหว เปลือกตาม่วง</b> มี Gottron papules และ CK สูง (juvenile dermatomyositis)',
E='IV cloxacillin ครอบคลุม S. aureus ในกระดูกและข้อติดเชื้อ ซึ่งปวด<b>ข้างเดียวและมีไข้</b> — จะถูกถ้าเป็นเด็ก 5 ปีไข้ 39 °C ไม่ลงน้ำหนักขาซ้าย <b>กดเจ็บเหนือเข่า CRP 90</b> (osteomyelitis)'),
trap='ได้ยินว่า <b>ปวดจนตื่นกลางคืน</b> แล้วกลัว leukemia จนสั่งตรวจทุกอย่าง — ให้เช็กสามคำถาม: <b>สองข้างไหม เช้าปกติไหม ตรวจร่างกายปกติไหม</b> ผิดแม้ข้อเดียวจึงค่อยสืบค้น',
summary=[
'Growing pains พบบ่อยช่วง <b>3–12 ปี</b> ปวดหน้าขา น่อง หรือหลังเข่า <b>ไม่เกี่ยวกับช่วงที่ตัวยืดเร็ว</b>',
'ตรวจให้ครบ: <b>ท่าเดิน ข้อทุกข้อ กดกระดูก ผิวหนัง ต่อมน้ำเหลือง ตับม้าม</b> และดูกราฟการเจริญเติบโต',
'สัญญาณอันตราย: <b>ข้างเดียวจุดเดิม กะเผลก ข้อบวม ฝืดตอนเช้า ไข้ ซีด จ้ำเลือด น้ำหนักลด</b>',
'สืบค้นรอบแรกเมื่อมีสัญญาณอันตราย: <b>CBC + smear, ESR/CRP และ X-ray ตำแหน่งที่ปวด</b> แล้วนัดฟังผลเร็ว',
'ปวดกลางคืนจุดเดิมและ <b>NSAID ช่วยได้ชัด</b> → osteoid osteoma ให้ X-ray หา nidus ถ้าไม่เห็นให้ทำ CT',
'อยากขยับขาตลอดก่อนนอน เดินแล้วดีขึ้น → <b>restless legs syndrome</b> ตรวจ ferritin และเติมเหล็กถ้าต่ำ',
'ยาแก้ปวดใช้ <b>paracetamol 10–15 mg/kg เป็นครั้งคราว</b> ในคืนที่ปวดมาก ส่วนใหญ่หายเองใน 1–2 ปี'],
opinion='เห็นด้วยกับคำตอบ A ตรงคีย์ในไฟล์ <b>ความมั่นใจสูง</b> — ลักษณะครบและไม่มีสัญญาณอันตราย ต้นฉบับจดแค่ปวดสองข้างกับนวดแล้วดีขึ้น เว็บจึงเติม<b>อายุและผลตรวจร่างกายปกติ</b> ซึ่งเป็นเงื่อนไขที่ทำให้ให้ความมั่นใจได้อย่างปลอดภัย',
mnemonic='<b>"สองข้าง กลางคืน นวดหาย เช้าวิ่งได้ = growing pains → reassure"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Musculoskeletal pain syndromes: Growing pains)',
variants=[
'เด็ก 6 ปีปวดหน้าแข้งขวาจุดเดิมทุกคืน กิน ibuprofen แล้วหายสนิท → <b>X-ray หา osteoid osteoma</b>',
'เด็ก 3 ปีเข่าซ้ายบวม ตื่นเช้าเดินขัดราวชั่วโมง เป็นมา 2 เดือน → <b>oligoarticular JIA ส่งตรวจตา</b>',
'เด็กชาย 6 ปีกะเผลกไม่ค่อยเจ็บมา 1 เดือน กางสะโพกได้น้อย → <b>X-ray สะโพกหา Perthes disease</b>',
'เด็ก 7 ปีเคยเป็น growing pains กลับมาด้วยปวดกลางวัน ซีดลง → <b>ประเมินใหม่ ส่ง CBC และ smear</b>'])
P[K('x7')]=dict(
interp='เด็ก<b>ปวดกระดูก ซีด และ blood smear สงสัย blast</b> = นึกถึง acute leukemia ก่อน — ถามการตรวจที่<b>ให้การวินิจฉัย</b> ไม่ใช่แค่ตรวจเบื้องต้น',
why='Blast ที่เพิ่มจำนวนในไขกระดูกเบียดการสร้างเม็ดเลือดปกติจึงซีด และ<b>ดัน periosteum กับโพรงกระดูก</b>จึงปวดกระดูกยาวและหลัง ใน ALL เด็กพบอาการปวดกระดูกได้ราวหนึ่งในสี่ถึงหนึ่งในสาม ค่า WBC อาจต่ำ ปกติ หรือสูง smear จึงใช้<b>สงสัย</b> แต่ยืนยันด้วย <b>bone marrow aspiration ที่พบ blast ≥20–25%</b> พร้อมส่ง flow cytometry แยก B, T, myeloid และส่ง cytogenetics กับ molecular เพื่อจัดความเสี่ยงและเลือกยา · ตรงคีย์ในไฟล์ขีดเลือกข้อ B ซึ่งต้นฉบับเขียนว่า <b>"Bone marrow"</b> คู่กับ X Ray',
wrong=dict(
A='X-ray ใน leukemia อาจเห็น <b>metaphyseal band</b> หรือกระดูกบาง แต่ไม่จำเพาะ — จะถูกถ้าเป็นวัยรุ่น 14 ปีปวด<b>เหนือเข่าข้างเดียว</b> คลำได้ก้อน CBC ปกติ X-ray เห็น sunburst (osteosarcoma) เป็นการตรวจแรก',
C='Ferritin บอก<b>คลังเหล็ก</b> และสูงลวงเมื่ออักเสบ ไม่บอกเรื่อง blast — จะถูกถ้าเป็นเด็ก 2 ปีกินนมวัววันละลิตร ซีด <b>MCV 62 RDW สูง</b> smear ไม่มี blast (iron deficiency)',
D='ANA ใช้คัดกรอง <b>SLE</b> ซึ่งปวดข้อและซีดได้ แต่ไม่ทำให้มี blast — จะถูกถ้าเป็นเด็กหญิง 13 ปี<b>ผื่นแก้มแพ้แดด ข้ออักเสบหลายข้อ</b> DAT บวก และมีโปรตีนในปัสสาวะ',
E='Bone density (DXA) วัด<b>มวลกระดูก</b> — จะถูกถ้าเป็นเด็ก 11 ปีกิน prednisolone มา 2 ปี ปวดหลังจาก <b>vertebral compression fracture</b> CBC และ smear ปกติ จึงต้องประเมินภาวะกระดูกพรุน'),
trap='ปวดกระดูกแล้วสั่งแค่ X-ray หรือคิดเป็นข้ออักเสบจนให้ steroid ไปก่อน — <b>ซีดร่วมกับ blast</b> คือเรื่องของไขกระดูก และ <b>ห้ามให้ steroid ก่อนเจาะไขกระดูก</b> เพราะทำให้วินิจฉัยพลาดได้',
summary=[
'เด็กปวดกระดูกร่วมกับ<b>ไข้ ซีด จ้ำ ตับม้ามโต หรือปวดเกินสิ่งที่ตรวจพบ</b> ต้องส่ง CBC พร้อม smear ทันที',
'ALL พบสูงสุดอายุ <b>2–5 ปี</b> ส่วนใหญ่เป็น B-cell; T-cell มักเป็นเด็กชายโตที่มี mediastinal mass',
'ก่อนเจาะ: <b>CXR ดู mediastinal mass</b> เพราะนอนหงายหรือดมยาแล้วทางเดินหายใจอุดตันได้ทันที',
'เลือดชุดแรก: <b>K, PO4, Ca, uric acid, creatinine, LDH</b> ดู tumor lysis และ PT/aPTT กับ fibrinogen ดู DIC',
'ป้องกัน tumor lysis: <b>ให้น้ำมาก + allopurinol</b> ใช้ rasburicase ในกลุ่มเสี่ยงสูงหลังตรวจ G6PD',
'ความเสี่ยงต่ำแบบ NCI: <b>อายุ 1–&lt;10 ปี และ WBC &lt;50,000</b>; ผล MRD หลัง induction บอกพยากรณ์ดีที่สุด',
'เจาะ CSF ด้วยเพื่อหา <b>CNS leukemia</b> และให้ intrathecal chemotherapy ใน ALL ทุกคนเพื่อกันกลับเป็นซ้ำ'],
opinion='เห็นด้วยกับคำตอบ B ตรงคีย์ในไฟล์ <b>ความมั่นใจสูง</b> — โจทย์เดิมให้แค่ปวดกระดูกกับซีด เว็บเติมว่า<b>สงสัย blast</b> เพื่อให้เหลือคำตอบเดียว เพราะในชีวิตจริงต้องเริ่มที่ CBC กับ smear ก่อนแล้วจึงเจาะไขกระดูก',
mnemonic='<b>"ปวดกระดูก + ซีด → CBC/smear → เจอ blast → เจาะไขกระดูก"</b>',
guide="Nelson Textbook of Pediatrics 22nd ed. (The Leukemias); NCCN Guidelines: Pediatric Acute Lymphoblastic Leukemia",
variants=[
'เด็กชาย 12 ปี ALL WBC 180,000 นอนราบแล้วหอบ หน้าบวม → <b>ส่ง CXR ก่อน ห้ามดมยาหรือจับนอนราบ</b>',
'เด็ก ALL เริ่มยาเคมีวันแรก K 6.8 PO4 9 Ca 6.5 ปัสสาวะน้อย → <b>tumor lysis syndrome</b> แก้ K ก่อน',
'เด็ก 2 ปีปวดขา ซีด ตาช้ำสองข้าง คลำได้ก้อนในท้อง → <b>neuroblastoma ส่ง urine VMA/HVA</b>',
'เด็กได้ prednisolone จากหมอคลินิก 1 สัปดาห์ แล้ว blast หายจาก smear → <b>ยังต้องเจาะไขกระดูก</b>'])
P[K('x8')]=dict(
interp='เด็ก<b>ถ่ายเป็นเลือดแล้วไตวาย พบ schistocytes 2+</b> = hemolytic uremic syndrome (HUS) จาก E. coli ที่สร้าง Shiga toxin — ถาม<b>กลไกที่ทำให้ไตวาย</b>',
why='เชื้อ EHEC เช่น O157:H7 อยู่ในลำไส้และไม่ค่อยเข้ากระแสเลือด แต่ปล่อย <b>Shiga toxin</b> ไปจับ receptor <b>Gb3</b> ซึ่งมีมากที่ endothelium ของ glomerulus เด็ก สารพิษหยุดการสร้างโปรตีน เซลล์จึงบวม หลุด และเปิดผิวที่กระตุ้นเกล็ดเลือด เกิด <b>thrombotic microangiopathy</b> อุดหลอดเลือดฝอย ทำให้ GFR ลด เม็ดเลือดแดงที่ไหลผ่านถูกเฉือนเป็น <b>schistocyte</b> และเกล็ดเลือดถูกใช้จนต่ำ จึงเริ่มที่ <b>endothelial damage</b> ไม่ใช่ immune complex · ตรงคีย์ในไฟล์ขีดเลือกข้อ A พร้อมจด <b>"HUS"</b> และ <b>"E. coli"</b>',
wrong=dict(
B='Immune complex ทำให้ <b>glomerulonephritis</b> มี RBC cast และ complement ต่ำ ไม่ทำให้มี schistocyte — จะถูกถ้าเป็นเด็ก 7 ปีบวม ความดันสูง ปัสสาวะสีโคล่า <b>2 สัปดาห์หลังเจ็บคอ C3 ต่ำ</b> และ creatinine สูง (APSGN)',
C='Sepsis กับความดันต่ำทำให้<b>ไตขาดเลือดจนเป็น ATN</b> — จะถูกถ้าเป็นเด็ก 3 ปีไข้สูง มือเท้าเย็น <b>BP 60/30 lactate 7</b> ปัสสาวะออกน้อยหลังช็อก พบ muddy brown cast',
D='Anti-GBM antibody จับ collagen IV ทำให้ <b>crescentic GN ร่วมกับเลือดออกในปอด</b> พบน้อยมากในเด็ก — จะถูกถ้าเป็นวัยรุ่นชาย 17 ปี<b>ไอเป็นเลือด</b> creatinine ขึ้นเร็ว biopsy เห็น linear IgG',
E='Podocyte effacement ทำให้<b>โปรตีนรั่วมากและบวม</b> ไม่ใช่เม็ดเลือดแตก — จะถูกถ้าเป็นเด็ก 9 ปี nephrotic syndrome <b>ดื้อ steroid</b> biopsy เป็น FSGS แล้ว creatinine ค่อย ๆ สูงขึ้น'),
trap='ถ่ายเป็นเลือดแล้วเลือก <b>sepsis กับช็อก</b> หรือเห็นไตวายในเด็กแล้วนึกถึง immune complex — ให้ดูเม็ดเลือดแดง: <b>schistocyte = หลอดเลือดเล็กเสียหาย</b> จึงชี้ไปที่ endothelium',
summary=[
'ลำดับเวลา: ถ่ายเหลว → เป็นเลือดใน 1–3 วัน → <b>HUS ราววันที่ 5–10</b> มักเกิดตอนท้องเสียเริ่มดีขึ้น',
'สามอย่างของ HUS: <b>MAHA ที่ Coombs ลบ + เกล็ดเลือดต่ำ + ไตวายเฉียบพลัน</b> โดย PT, aPTT ปกติ',
'ส่ง <b>stool culture บน SMAC และตรวจ Shiga toxin หรือ PCR</b> ให้เร็ว เพราะเชื้อหมดไปในไม่กี่วัน',
'ห้าม: <b>antibiotic และยาหยุดถ่าย</b> เมื่อสงสัย STEC เพราะเพิ่มความเสี่ยง HUS; เลี่ยง NSAID ด้วย',
'ดูแล: <b>สมดุลน้ำและเกลือแร่ คุมความดัน PRC เมื่อ Hb &lt;7</b> และ dialysis ราวครึ่งหนึ่งของผู้ป่วย',
'<b>Atypical HUS</b>: complement ทำงานเกินจากพันธุกรรม C3 อาจต่ำ รักษาด้วย eculizumab หรือ ravulizumab',
'<b>Pneumococcal HUS</b>: neuraminidase เปิด T antigen หลังปอดอักเสบรุนแรง และ Coombs อาจบวกได้'],
opinion='เห็นด้วยกับคำตอบ A ตรงคีย์ในไฟล์ <b>ความมั่นใจสูง</b> — ขอแก้คำที่จดว่า <b>"endotoxin"</b> เพราะ Shiga toxin เป็น <b>exotoxin</b> ส่วน endotoxin คือ LPS ของแกรมลบ แต่ไม่กระทบคำตอบ ช้อย D และ E เว็บเติมเอง',
mnemonic='<b>"Shiga → Gb3 → Endothelium พัง → ลิ่มเลือดฝอย → schistocyte + ไตวาย"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Hemolytic-uremic syndrome); IDSA Clinical Practice Guidelines for Infectious Diarrhea (2017)',
variants=[
'เด็ก 3 ปีถ่ายเป็นเลือด ไม่มีไข้ กินเนื้อบดไม่สุก Hb ปกติ → <b>ส่ง Shiga toxin ไม่ให้ antibiotic</b>',
'เด็ก HUS วันที่ 3 ไม่มีปัสสาวะ K 7.0 มี ECG เปลี่ยน → <b>calcium gluconate แล้ว dialysis</b>',
'เด็กเป็น HUS ซ้ำครั้งที่สอง ไม่มีท้องเสีย ลุงเคยไตวาย → <b>atypical HUS ให้ eculizumab</b>',
'วัยรุ่นหญิงสับสน ไข้ platelet 9,000 creatinine 1.1 พบ schistocyte → <b>TTP ส่ง ADAMTS13</b>'])
P[K('x9')]=dict(
interp='ผู้ป่วย <b>Kawasaki disease</b> ถามการรักษาที่<b>ป้องกันภาวะแทรกซ้อนระยะยาว</b>ได้ดีที่สุด ซึ่งหมายถึง coronary artery aneurysm ไม่ใช่แค่ทำให้ไข้ลง',
why='Kawasaki เป็น vasculitis ของหลอดเลือดขนาดกลาง ถ้าไม่รักษาจะเกิด <b>coronary artery aneurysm (CAA) ราว 25%</b> ซึ่งนำไปสู่ลิ่มเลือด หลอดเลือดตีบ และกล้ามเนื้อหัวใจตายในอนาคต <b>IVIG 2 g/kg ครั้งเดียวใน 10–12 ชั่วโมง</b> ให้ภายใน 10 วันแรกของไข้ ลด CAA เหลือราว <b>4%</b> คาดว่ากดการอักเสบผ่าน Fc receptor และเพิ่ม regulatory T cell ส่วน ASA ช่วยลดไข้และต้านเกล็ดเลือด แต่<b>ใช้เดี่ยวไม่ลด CAA</b> · คีย์ในไฟล์จดว่า <b>"Ans IVIg + ASA"</b> เพื่อ <b>"ป้องกัน coronary aneurysm"</b> เว็บจึงเลือก A ซึ่งเป็นตัวที่ให้ผลนี้',
wrong=dict(
B='ASA เดี่ยวกันลิ่มเลือดได้แต่<b>ไม่ลดการเกิด aneurysm</b> จึงต้องคู่กับ IVIG — จะถูกถ้าเป็นเด็ก 4 ปีหลัง Kawasaki 3 เดือน ไข้และ CRP ปกติแล้ว เหลือ <b>aneurysm เล็ก z-score 3</b> ใช้ low-dose ASA กันลิ่มเลือดต่อ',
C='Steroid ใช้<b>เสริม</b> IVIG ในกลุ่มเสี่ยงสูงหรือดื้อ IVIG ไม่ได้ใช้แทน — <b>ไม่มีสถานการณ์ใดที่ steroid เดี่ยวเป็นตัวแรก</b>เมื่อให้ IVIG ได้ เพราะหลักฐานลด CAA มาจาก IVIG หรือ IVIG ร่วมกับ steroid',
D='Clopidogrel ยับยั้ง P2Y12 ใช้เมื่อมี aneurysm แล้ว ไม่ได้ระงับ vasculitis — จะถูกถ้าเป็นเด็กที่มี aneurysm เล็กเหลืออยู่ กิน ASA ประจำแต่<b>กำลังเป็นไข้หวัดใหญ่</b> จึงต้องเปลี่ยนยาต้านเกล็ดเลือดเพื่อเลี่ยง Reye syndrome',
E='Antibiotic ไม่มีผลเพราะ Kawasaki<b>ไม่ใช่การติดเชื้อแบคทีเรีย</b>ที่กำลังดำเนินอยู่ — จะถูกถ้าเป็นเด็ก 9 ปี<b>acute rheumatic fever มี MR</b> ซึ่งต้องฉีด benzathine penicillin สม่ำเสมอกันโรคหัวใจ rheumatic ลุกลาม'),
trap='จำได้ว่า Kawasaki ต้องให้ <b>aspirin</b> จึงเลือก ASA — แยกหน้าที่ให้ชัด: <b>IVIG ป้องกัน aneurysm</b> ส่วน ASA กันลิ่มเลือด และคำว่า gamma globulin ในช้อยก็คือ IVIG นั่นเอง',
summary=[
'เกณฑ์: <b>ไข้ ≥5 วัน + 4 ใน 5</b> (ตาแดงไม่มีขี้ตา, ปากลิ้นแดง, ผื่น, มือเท้าบวมแดง, ต่อมคอ ≥1.5 cm)',
'Incomplete KD: ไข้ ≥5 วัน + 2–3 ข้อ → ดู <b>CRP ≥3 mg/dL หรือ ESR ≥40</b> แล้วดูแลปเสริมและ echo',
'ให้ IVIG หลังวันที่ 10 ของไข้ได้ ถ้า<b>ยังมีไข้ หรือมี aneurysm พร้อมค่าอักเสบที่ยังสูง</b>',
'ASA: ช่วงแรกขนาดปานกลางถึงสูง แล้วลดเป็น <b>3–5 mg/kg/วัน</b> จนครบ 4–6 สัปดาห์ถ้า coronary ปกติ',
'ดื้อ IVIG: <b>ไข้ยังอยู่หรือกลับมา ≥36 ชั่วโมงหลัง IVIG หมด</b> → IVIG ซ้ำ infliximab หรือ steroid',
'Echo: <b>ตอนวินิจฉัย ที่ 1–2 สัปดาห์ และ 4–6 สัปดาห์</b> ใช้ z-score; ≥2.5 คือ aneurysm, ≥10 คือ giant',
'หลังได้ IVIG 2 g/kg <b>เลื่อน MMR และ varicella 11 เดือน</b>; ฉีด influenza ชนิดเชื้อตายได้ตามปกติ'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — คีย์ในไฟล์เขียน IVIG + ASA ซึ่งเป็นการรักษาจริงตาม AHA 2024 แต่ตัวที่ลด aneurysm คือ <b>gamma globulin</b> เว็บเติมคำว่า alone ให้ช้อย ASA และ steroid เพื่อไม่ให้ตีความว่าใช้ร่วมกัน',
mnemonic='<b>"IVIG ภายใน 10 วัน: aneurysm 25% → 4%"</b>',
guide='AHA Scientific Statement: Update on Diagnosis and Management of Kawasaki Disease (Jone PN et al., Circulation 2024); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'ทารก 5 เดือนไข้ 8 วัน ตาแดง ปากแดง CRP 12 ไม่ครบเกณฑ์ → <b>echo และรักษาแบบ incomplete KD</b>',
'เด็ก KD ไข้กลับ 40 ชั่วโมงหลัง IVIG หมด → <b>ดื้อ IVIG ให้ยาขั้นที่สอง เช่น infliximab</b>',
'เด็ก KD มี giant aneurysm z-score 12 → <b>low-dose ASA + anticoagulant</b> กันลิ่มเลือดอุดตัน',
'เด็ก KD ความดันตก หัวใจบีบตัวลด มือเท้าเย็น → <b>KD shock syndrome ดูแลใน ICU และให้ IVIG</b>'])
# ต่อท้ายให้ครบความรู้
P[K('x5')]['summary'][2]+=' และโตช้า'
P[K('x6')]['summary'][2]+=' หรือไม่ยอมเดิน'
P[K('x6')]['summary'][6]+=' โดยไม่มีผลต่อข้อ'
P[K('x8')]['summary'][1]+=' ต่างจาก DIC'
P[K('x8')]['summary'][2]+='หลังเริ่มถ่าย'
P[K('x8')]['summary'][4]+=' ส่วนใหญ่ไตฟื้น'
P[K('x9')]['summary'][1]+=' ประกอบการตัดสินใจ'
P[K('x9')]['summary'][2]+=' เช่น CRP'
P[K('x8')]['summary'][6]+='ต่างจาก HUS ทั่วไป'
save(P,'data_ped','zq72D2_01')
