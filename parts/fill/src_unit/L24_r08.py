import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r08.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 71, ['s5'],
 stem="A 3-year-old girl is brought in after her mother felt a firm mass in the left side of her abdomen while bathing her. The child is active, eating well, and has no fever, bone pain, or weight loss. Examination shows a smooth, nontender left flank mass that does not cross the midline. Blood pressure is mildly elevated for age, and urinalysis shows microscopic hematuria. What is the most likely diagnosis?",
 opts=["Wilms tumor","Neuroblastoma of the adrenal gland","Congenital mesoblastic nephroma","Ureteropelvic junction obstruction","Renal cell carcinoma"],
 interp="เด็ก 3 ปี แม่คลำก้อนท้องตอนอาบน้ำ เด็กแข็งแรงดี ก้อนเรียบที่สีข้างไม่ข้าม midline + BP สูงเล็กน้อย + microscopic hematuria → ถามการวินิจฉัย ต้องรู้ภาพทางคลินิกของมะเร็งไตในเด็กเทียบกับก้อนท้องเด็กโรคอื่น",
 why="<b>Wilms tumor</b> = มะเร็งไตที่พบบ่อยที่สุดในเด็ก (~90% ของ renal tumor เด็ก · ~5–6% ของมะเร็งเด็ก) อายุ <b>1–5 ปี</b> (median ~3–4 ปี) · อาการนำที่พบบ่อยที่สุด (~75–90%) คือ<b>ก้อนในท้องที่ไม่มีอาการ ผู้ปกครองคลำพบตอนอาบน้ำหรือแต่งตัว</b> เด็ก<b>ดูแข็งแรง</b> ก้อนเรียบ อยู่ที่สีข้าง <b>มักไม่ข้าม midline</b> · อาการร่วม: <b>hypertension ~25%</b> (จาก renin) · hematuria ~10–25% ส่วนใหญ่เป็นแบบ microscopic · กลุ่มอาการที่สัมพันธ์: <b>WAGR</b> (aniridia) · <b>Denys-Drash</b> · <b>Beckwith-Wiedemann</b> (hemihypertrophy) · ตรงข้ามกับ neuroblastoma ที่เด็กมัก<b>ดูป่วย</b> ซีด น้ำหนักลด ปวดกระดูก ก้อนแข็งขรุขระข้าม midline · ชีทหน้า 5 ระบุช่วงอายุ <b>\"พบในอายุ 1-5 ปี\"</b> และอาการ <b>\"แม่เด็กอาจคลำก้อนในท้องได้\"</b>",
 wrong={
 "B":"Neuroblastoma ต้องแยกเสมอ แต่เด็กมักอายุน้อยกว่า (median ~18 เดือน) <b>ดูป่วย</b> ก้อนแข็งขรุขระ<b>ข้าม midline</b> มี calcification และ VMA สูง · จะถูกถ้า เด็กอายุ 18 เดือนซีด น้ำหนักลด ปวดกระดูก มีรอยช้ำรอบตา CT พบก้อน adrenal ข้าม midline และ VMA สูง",
 "C":"Congenital mesoblastic nephroma เป็น renal tumor ที่พบบ่อยที่สุดใน<b>ทารกแรกเกิดถึงอายุ ~3 เดือน</b> — เด็ก 3 ปีเลยช่วงอายุนี้ไปมาก · จะถูกถ้า ทารกอายุ 3 สัปดาห์ที่ prenatal US พบ polyhydramnios และก้อน solid ที่ไต คลำได้ก้อนแข็งที่สีข้างหลังคลอด",
 "D":"UPJ obstruction ทำให้ไตบวมน้ำคลำได้เป็นก้อนนุ่มหยุ่น มักปวดเป็นพัก ๆ หลังดื่มน้ำมาก (Dietl crisis) US ไม่มีเนื้อ solid · จะถูกถ้า เด็กชายอายุ 8 ปีปวดสีข้างซ้ายเป็นพัก ๆ ร่วมอาเจียนหลังดื่มน้ำมาก US พบ pelvis และ calyces โป่ง ท่อไตไม่ขยาย",
 "E":"RCC ในเด็กพบบ่อยกว่า Wilms เฉพาะใน<b>วัยรุ่น</b> (มักเป็น translocation RCC ชนิด TFE3) · อายุ 3 ปีเข้ากับ Wilms มากกว่ามาก · จะถูกถ้า วัยรุ่นอายุ 14 ปีปัสสาวะเป็นเลือดและปวดสีข้าง CT พบก้อนไต solid 5 cm ผลชิ้นเนื้อหลังผ่าตัดย้อม TFE3 บวก"},
 trap="เห็น hematuria + BP สูงแล้วนึกถึง RCC แบบผู้ใหญ่ หรือเห็นก้อนท้องเด็กแล้วตอบ neuroblastoma ทันที — ตัวแยกคืออายุ 1–5 ปี + เด็กสบายดี + ก้อนเรียบที่สีข้างไม่ข้าม midline = Wilms",
 summary=["เด็ก 1–5 ปี ก้อนท้องไม่มีอาการ แม่คลำพบ เด็กดูดี ก้อนเรียบไม่ข้าม midline = Wilms tumor",
  "Wilms = มะเร็งไตเด็กที่พบบ่อยที่สุด (~90% ของ renal tumor เด็ก · ~5–6% ของมะเร็งเด็ก)",
  "อาการร่วม: HT ~25% (renin) · hematuria ~10–25% ไม่บ่อย · ปวดเฉียบพลันถ้าเลือดออกในก้อน/แตก",
  "Syndrome: WAGR · Denys-Drash · Beckwith-Wiedemann → คัดกรองด้วย US เป็นระยะ",
  "DDx ตามอายุ: ทารก &lt;3 เดือน = mesoblastic nephroma · วัยรุ่น = RCC · ไตบวมน้ำ = UPJO",
  "Neuroblastoma: อายุน้อยกว่า ดูป่วย ก้อนขรุขระข้าม midline calcification VMA สูง"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ภาพคลาสสิกครบทั้งอายุ ลักษณะการพบ และสภาพเด็ก ตรงกับชีทหน้า 5 · ชีทเป็นฉบับเก่า: เขียนว่า Wilms <b>8% ของมะเร็งเด็ก</b> ข้อมูลปัจจุบัน (Holcomb and Ashcraft 2020, NCCN Wilms Tumor 2025) ~5–6% และชีทให้ทำ IVP ซึ่งปัจจุบันใช้ US ตามด้วย CT/MRI แทน",
 mnemonic="<b>'Wilms = Well child, Within flank, Wont cross midline'</b>",
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Renal tumors; NCCN Clinical Practice Guidelines: Wilms Tumor (Nephroblastoma) 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Pediatric urologic oncology",
 variants=["เด็กอายุ 2 ปีมีตาไม่มีม่านตาทั้งสองข้าง (aniridia) และพัฒนาการช้า → เสี่ยง Wilms สูง (WAGR) ต้อง US ไตทุก 3 เดือนจนอายุ ~8 ปี",
  "เด็ก Wilms ที่ปวดท้องเฉียบพลัน Hb ลด ท้องอืด → นึกถึงก้อนแตกหรือเลือดออกในก้อน ต้อง resuscitate และประเมินผ่าตัดด่วน",
  "เด็กอายุ 3 ปีมีก้อนไตร่วมกับ varicocele ข้างขวาที่ไม่ยุบเมื่อนอน → สงสัย tumor thrombus อุด IVC ต้อง Doppler US ดู renal vein และ IVC"])

mk(Q, 72, ['s5'],
 stem="A 2-year-old boy has a large abdominal mass. Which finding favors Wilms tumor over neuroblastoma?",
 opts=["Claw sign of renal parenchyma around the mass","Extensive stippled calcification within the mass","Elevated urinary vanillylmandelic acid level","Encasement of the aorta across the midline","Periorbital ecchymosis with bone pain"],
 interp="เด็ก 2 ปีมีก้อนท้องใหญ่ (อยู่ในช่วงอายุที่ทับกันของสองโรค) → ถามลักษณะที่ชี้ไปทาง Wilms มากกว่า neuroblastoma ต้องรู้ตัวแยกด้านต้นกำเนิดก้อน ภาพรังสี และ marker",
 why="ต้นกำเนิดต่างกัน: Wilms เกิด<b>ในเนื้อไต</b> → เนื้อไตปกติโอบรอบก้อนเป็น<b>claw sign</b> ส่วน neuroblastoma เกิดจาก<b>adrenal medulla/ sympathetic chain</b> → ก้อนอยู่นอกไต ดันไตลงล่างและออกด้านข้าง (drooping lily บน IVP) · ตัวแยกอื่น: <b>calcification</b> Wilms ~10–15% vs NB ~80–90% (stippled) · <b>หลอดเลือด</b> Wilms ดันหลอดเลือดออกและอาจลาม<b>เข้า renal vein/IVC</b> (tumor thrombus) แต่ NB <b>หุ้มรอบ (encase)</b> aorta, celiac, SMA และข้าม midline · <b>marker</b> NB มี urine VMA/HVA สูง ~90% Wilms ปกติ · <b>การกระจาย</b> Wilms ไปปอดเป็นหลัก NB ไปกระดูก ไขกระดูก ตับ ผิวหนัง และรอบตา (raccoon eyes) · เด็ก 2 ปีอยู่ในช่วงอายุที่ทับกัน ตัดสินด้วยอายุไม่ได้ · ชีทหน้า 5 <b>\"ต้องวินิจฉัยแยกจากโรคอื่น ๆ เช่น neuroblastoma, congenital mesoblastic nephroma, hydronephrosis, ถุงน้ำ\"</b>",
 wrong={
 "B":"Calcification แบบจุดกระจายทั่วก้อนเป็นลักษณะของ neuroblastoma (~80–90% บน CT) — Wilms มี calcification เพียง ~10–15% และมักเป็นแนวโค้งบาง ๆ · ไม่มีสถานการณ์ใดที่ calcification กระจายทั่วก้อนเป็นตัวช่วยเลือก Wilms เพราะยิ่งพบมากยิ่งชี้ไปทาง NB",
 "C":"Urine VMA/HVA สูงพบใน neuroblastoma ~90% เพราะเซลล์ sympathetic สร้าง catecholamine — Wilms ไม่สร้างสารนี้ · ไม่มีสถานการณ์ใดที่ VMA สูงช่วยเลือก Wilms เหนือ NB เพราะเป็นตัวยืนยันฝั่ง NB โดยตรง",
 "D":"การหุ้มรอบ aorta และแขนงแล้วข้าม midline เป็นพฤติกรรมของ NB — Wilms ดันหลอดเลือดออกไปโดยไม่หุ้ม แต่ลามเข้าในหลอดเลือดดำ (renal vein/IVC) ได้ · ไม่มีสถานการณ์ใดที่ vascular encasement ข้าม midline เป็นตัวช่วยเลือก Wilms เพราะเป็นลักษณะเด่นของ NB",
 "E":"รอยช้ำรอบตา (raccoon eyes) และปวดกระดูกจาก bone/marrow metastasis เป็นอาการของ neuroblastoma — Wilms กระจายไปปอดเป็นหลัก ไม่ค่อยไปกระดูก (ยกเว้น clear cell sarcoma of kidney) · ไม่มีสถานการณ์ใดที่อาการนี้ช่วยเลือก Wilms เหนือ NB"},
 trap="ลักษณะทุกช้อยเป็นของจริงที่เจอในก้อนท้องเด็ก จึงเลือกตามความคุ้น — ตัวแยกคือถามว่า 'ก้อนเกิดในไตหรือนอกไต': claw sign = ในไต = Wilms · ที่เหลือเป็นฝั่ง NB ทั้งหมด",
 summary=["Wilms vs NB: ก้อนเกิดในไต (claw sign) = Wilms · ก้อนนอกไตดันไตลง = NB",
  "Calcification: Wilms ~10–15% · NB ~80–90% แบบจุดกระจาย",
  "หลอดเลือด: Wilms ดันออก + ลามเข้า renal vein/IVC · NB หุ้มรอบ aorta/SMA ข้าม midline",
  "Marker: urine VMA/HVA สูง ~90% ใน NB · Wilms ปกติ",
  "Metastasis: Wilms → ปอด · NB → กระดูก ไขกระดูก ตับ ผิวหนัง รอบตา",
  "อายุ: NB median ~18 เดือน · Wilms ~3–4 ปี · เด็กดูดี = Wilms · ดูป่วย = NB"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — claw sign บอกต้นกำเนิดในไต ช้อยอื่นเป็นลักษณะของ neuroblastoma · ชีทหน้า 5 ให้ neuroblastoma เป็น DDx ลำดับแรก ตรงกับปัจจุบัน แต่ชีทใช้ IVP แยกก้อน ปัจจุบัน (Holcomb and Ashcraft 2020, NCCN Wilms 2025) ใช้ US + CT/MRI + urine catecholamine · ระวัง NB ที่ลุกลามเข้าไตอาจคล้าย claw sign ได้",
 mnemonic="<b>'Wilms อยู่ในไต (claw) · NB อยู่นอกไต (crosses, calcifies, catecholamine)'</b>",
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Renal tumors and Neuroblastoma; NCCN Clinical Practice Guidelines: Wilms Tumor (Nephroblastoma) 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["เด็กอายุ 1 ปีมีก้อนท้อง ร่วมกับตากระตุกและกล้ามเนื้อกระตุก (opsoclonus-myoclonus) → neuroblastoma ตรวจ urine VMA/HVA และ MIBG",
  "ทารก 2 เดือนมีก้อนท้องร่วมกับตุ่มสีน้ำเงินที่ผิวหนังและตับโต → neuroblastoma stage MS ซึ่งหลายรายยุบเอง",
  "เด็ก Wilms ที่ CT chest พบก้อนในปอดหลายก้อน → stage IV ตำแหน่ง metastasis ที่พบบ่อยที่สุดของ Wilms คือปอด"])

mk(Q, 73, ['s5'],
 stem="A 4-year-old boy is brought in because his father noticed that one side of his abdomen looked larger. He is playful and afebrile. Examination reveals a firm, smooth right flank mass that does not cross the midline. Complete blood count, urinalysis, and serum creatinine are normal. Which is the most appropriate initial imaging study?",
 opts=["Intravenous pyelography","Technetium-99m DMSA renal scintigraphy","Voiding cystourethrography","Plain abdominal radiography","Abdominal ultrasonography"],
 interp="เด็ก 4 ปีมีก้อนเรียบที่สีข้างขวา ไม่ข้าม midline เด็กแข็งแรง ผลเลือดปกติ → สงสัยก้อนจากไต ถามการตรวจภาพแรก ต้องใช้หลักว่าต้องรู้ก่อนว่าก้อนมาจากอวัยวะใดและเป็น solid หรือ cystic",
 why="ก้อนท้องในเด็กเริ่มด้วย<b>อัลตราซาวนด์</b>เสมอ: ไม่มีรังสี ไม่ต้องดมยาหรือฉีดสี ทำข้างเตียงได้ และตอบคำถามแรกได้ครบ — <b>ก้อนมาจากอวัยวะใด</b> (ไต vs adrenal vs ตับ) · <b>solid vs cystic vs hydronephrosis</b> · ใช้ <b>Doppler</b> ดู tumor thrombus ใน renal vein/IVC (~4–10% ของ Wilms) และดูไตอีกข้าง (bilateral ~5–7%) · เมื่อ US พบ solid renal mass แล้วจึงทำ <b>CT หรือ MRI ช่องท้องแบบฉีดสี</b>เพื่อ staging และวางแผนผ่าตัด (ขนาด การลามรอบไต ต่อมน้ำเหลือง ตับ ไตอีกข้าง) ร่วมกับ <b>CT chest</b> เพราะปอดเป็นตำแหน่ง metastasis ที่พบบ่อยที่สุด · ส่ง CBC, creatinine, UA, coagulation (acquired von Willebrand พบได้) · ชีทหน้า 5 <b>\"การตรวจด้วยอัลตราซาวนด์จะช่วยแยกระหว่างถุงน้ำและเนื้องอกได้\"</b>",
 wrong={
 "A":"IVP เคยเป็นการตรวจหลักสมัยก่อน แต่ต้องฉีดสีและใช้รังสีหลายภาพ บอกไม่ได้ว่าก้อน solid หรือ cystic และไม่เห็นหลอดเลือด · ไม่มีสถานการณ์ใดในปัจจุบันที่ IVP เป็นภาพแรกของก้อนท้องเด็ก เพราะ US ได้ข้อมูลมากกว่าโดยไม่มีรังสี และ CT/MRI ใช้ staging แทน",
 "B":"DMSA scan ดูเนื้อไตที่ทำงานและแผลเป็น (renal scar) และแบ่งการทำงานไตแต่ละข้าง แต่ไม่บอกลักษณะก้อน · จะถูกถ้า เด็กหญิงอายุ 3 ปีที่เคยเป็น febrile UTI หลายครั้งเมื่อ 6 เดือนก่อน ต้องการประเมินว่ามีแผลเป็นที่เนื้อไตหรือไม่",
 "C":"VCUG ใช้วินิจฉัย vesicoureteral reflux และ posterior urethral valve โดยใส่สายสวนฉีดสีเข้ากระเพาะปัสสาวะ ไม่ได้ประเมินก้อนที่ไต · จะถูกถ้า ทารกชายอายุ 2 เดือนเป็น febrile UTI และ US พบ hydroureteronephrosis ทั้งสองข้างร่วมกับผนังกระเพาะปัสสาวะหนา",
 "D":"ภาพรังสีช่องท้องธรรมดาเห็นเงาก้อน calcification หรือลม แต่ไม่บอกอวัยวะต้นกำเนิดหรือเนื้อก้อน · จะถูกถ้า เด็กอายุ 4 ปีปวดท้องบิดเป็นพัก ๆ อาเจียน ท้องอืด ไม่ถ่าย สงสัยลำไส้อุดตัน ต้องการดู air-fluid level เป็นภาพแรก"},
 trap="ชีทเก่าเขียนให้ทำ IVP จึงเลือกตาม หรือคิดว่าสงสัยมะเร็งต้อง CT เลย — หลักคือภาพแรกต้องตอบว่า 'ก้อนมาจากไหน solid หรือ cystic' โดยไม่มีรังสี = US แล้วค่อย CT/MRI",
 summary=["ก้อนท้องเด็ก: ภาพแรก = US (+Doppler) → ยืนยันว่ามาจากไต แยก solid/cystic/hydronephrosis",
  "Doppler: ดู tumor thrombus ใน renal vein/IVC (~4–10% ของ Wilms) · ดูไตอีกข้าง (bilateral ~5–7%)",
  "US พบ solid renal mass → CT หรือ MRI ช่องท้องฉีดสี เพื่อ staging + วางแผนผ่าตัด",
  "CT chest ทุกราย เพราะปอด = metastasis ที่พบบ่อยที่สุด",
  "Lab: CBC · creatinine · UA · coagulation (acquired von Willebrand)",
  "IVP = ล้าสมัย (ชีทเก่า) · DMSA = แผลเป็นไต · VCUG = reflux/PUV"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ชีทหน้า 5 เขียนว่า US ช่วยแยกถุงน้ำกับเนื้องอก และแยก hydronephrosis ได้ ซึ่งยังถูกต้อง · จุดที่ชีทเก่าต่างจากปัจจุบัน: ชีทเริ่มด้วย IVP แต่ Holcomb and Ashcraft 2020 และ NCCN Wilms Tumor 2025 ใช้ US เป็นภาพแรก ตามด้วย CT/MRI ช่องท้องและ CT chest และไม่มีที่ใช้ของ IVP แล้ว",
 mnemonic="<b>'ก้อนท้องเด็ก: U ก่อน (US) → C ตาม (CT/MRI + CT chest)'</b>",
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Renal tumors; NCCN Clinical Practice Guidelines: Wilms Tumor (Nephroblastoma) 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["US ของเด็กก้อนท้องพบ pelvis และ calyces โป่งมาก ไม่มีเนื้อ solid ท่อไตไม่ขยาย → UPJ obstruction ตรวจต่อด้วย MAG3 diuretic renography",
  "US พบก้อน solid ที่ไตขวาและ Doppler เห็น thrombus ใน IVC ถึงระดับใต้ตับ → CT/MRI วางแผนผ่าตัดร่วม และอาจให้ chemo ก่อนเพื่อให้ thrombus ยุบ",
  "ทารกแรกเกิดคลำก้อนที่สีข้าง US พบไตเป็นถุงน้ำหลายถุงไม่ต่อกัน ไม่มีเนื้อไต → multicystic dysplastic kidney ติดตามด้วย US"])

mk(Q, 74, ['s5'],
 stem="A 3-year-old girl has a 9-cm left abdominal mass found by her mother. Abdominal CT shows a solid mass arising within the left kidney, with a normal right kidney and no distant spread in the abdomen. She is otherwise well. Her parents insist on a definite tissue diagnosis before any major operation, and upfront nephrectomy is being planned. Which of the following should be avoided?",
 opts=["Computed tomography of the chest for staging","Doppler evaluation of the renal vein and vena cava","Sampling of hilar and para-aortic lymph nodes","Percutaneous needle biopsy of the mass","Inspection of the peritoneum and liver at laparotomy"],
 interp="เด็ก 3 ปี ก้อน solid ในไตซ้าย 9 cm เข้ากับ Wilms ที่จะผ่าตัดออกได้ทันที + พ่อแม่ขอผลชิ้นเนื้อก่อน (ข้อมูลล่อ) → ถามสิ่งที่ไม่ควรทำ ต้องใช้หลักว่า biopsy ก่อนผ่าตัดทำให้ upstage",
 why="Wilms ที่ผ่าตัดออกได้ (แนวทาง COG) ให้<b>ผ่าตัด nephrectomy เลยโดยไม่ biopsy</b> เพราะภาพ US/CT ในเด็ก 1–5 ปีแม่นพอ และ biopsy เสีย 2 ทาง: <b>ทะลุ capsule ทำให้เซลล์มะเร็งปนเปื้อนแนวเข็ม/ช่องท้อง</b> และตามเกณฑ์ COG ปัจจุบัน <b>biopsy ใด ๆ ก่อนตัดก้อน = stage III</b> ทันที → ต้องเพิ่ม <b>doxorubicin + flank radiotherapy</b> · biopsy มีที่ใช้เฉพาะก้อนที่<b>ผ่าตัดไม่ได้</b> หรือภาพไม่เข้ากับ Wilms (อายุ &lt;6 เดือนหรือ &gt;10 ปี ก้อนมี calcification มาก ต่อมน้ำเหลืองโตมาก) · ส่วนที่ต้องทำก่อน/ระหว่างผ่าตัด: <b>CT chest</b> หา lung metastasis · <b>Doppler/CT ดู renal vein และ IVC</b> หา tumor thrombus · ขณะผ่าตัด<b>เก็บต่อมน้ำเหลือง</b>แม้ดูปกติ และตรวจช่องท้อง ตับ · ชีทหน้า 5 <b>\"จะเห็นว่าการวินิจฉัยมะเร็งของไตจะไม่ใช้การ biopsy ก่อนผ่าตัด\"</b>",
 wrong={
 "A":"ข้อความถูก: CT chest เป็นส่วนหนึ่งของ staging ทุกราย เพราะปอดเป็นตำแหน่ง metastasis ที่พบบ่อยที่สุดของ Wilms และผลจะเปลี่ยนการรักษา (stage IV ต้องให้ยาเข้มขึ้น ± whole-lung RT) จึงควรทำก่อนผ่าตัด ไม่ใช่สิ่งที่ต้องหลีกเลี่ยง",
 "B":"ข้อความถูก: Wilms ลามเข้า renal vein/IVC เป็น tumor thrombus ได้ราว 4–10% ต้องรู้ก่อนผ่าตัดเพื่อวางแผนเปิดหลอดเลือดเอา thrombus ออก หรือให้ chemo ก่อนถ้า thrombus ขึ้นสูงเหนือ hepatic vein จึงควรทำ ไม่ใช่สิ่งที่ต้องหลีกเลี่ยง",
 "C":"ข้อความถูก: การเก็บต่อมน้ำเหลืองเป็นสิ่งจำเป็นในการ staging เพราะต่อมที่ดูปกติด้วยตาอาจมีมะเร็ง (ต่อมบวก = stage III ต้องเพิ่ม doxorubicin + RT) ถ้าไม่เก็บจะ understage และให้การรักษาไม่พอ จึงต้องทำทุกราย",
 "E":"ข้อความถูก: ขณะเปิดท้องต้องตรวจ peritoneum ตับ และอวัยวะรอบ ๆ หา implant หรือ metastasis ที่ภาพรังสีอาจไม่เห็น เพราะ peritoneal implant = stage III และ liver metastasis = stage IV ผลเปลี่ยนการรักษาโดยตรง จึงควรทำ"},
 trap="คำขอของพ่อแม่และหลัก 'มะเร็งต้องมีชิ้นเนื้อก่อนรักษา' แบบผู้ใหญ่หรือ neuroblastoma ล่อให้คิดว่า biopsy สมเหตุผล — ใน Wilms ที่ผ่าตัดออกได้ biopsy = upstage เป็น III ต้องผ่าตัดเลย",
 summary=["Wilms resectable: nephrectomy เลย ไม่ biopsy ก่อน (COG)",
  "Biopsy ก่อนตัดก้อน = stage III (COG) → เพิ่ม doxorubicin + flank RT",
  "Biopsy ทำเมื่อ: ผ่าตัดไม่ได้ · ภาพไม่เข้ากับ Wilms (อายุ &lt;6 เดือนหรือ &gt;10 ปี calcification มาก ต่อมน้ำเหลืองโตมาก)",
  "ก่อนผ่าตัดต้องมี: CT/MRI ช่องท้อง · CT chest · Doppler ดู renal vein/IVC · ดูไตอีกข้าง",
  "ระหว่างผ่าตัด: เก็บต่อมน้ำเหลือง hilar/para-aortic เสมอ · ตรวจ peritoneum และตับ",
  "SIOP (ยุโรป): ให้ chemo ก่อนผ่าตัดโดยไม่ biopsy เป็นส่วนใหญ่"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ชีทหน้า 5 ว่าไม่ biopsy ก่อนผ่าตัด ตรงกับ COG และ NCCN Wilms Tumor 2025 · ต่างตามสำนัก: SIOP-RTSG (UMBRELLA 2016) ทำ core biopsy แบบ coaxial ในรายที่ภาพไม่ typical และไม่นับเป็น stage III ส่วน COG นับ biopsy ทุกชนิดเป็น stage III · เด็กที่ผ่าตัดได้ทันทีแบบในโจทย์ ทั้งสองสำนักไม่ biopsy",
 mnemonic="<b>'Wilms เจาะ = III เลย' — ผ่าตัดได้ ห้ามเจาะ</b>",
 guide="Children's Oncology Group renal tumor staging (AREN03B2); NCCN Clinical Practice Guidelines: Wilms Tumor (Nephroblastoma) 2025; SIOP-RTSG UMBRELLA protocol (2016); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020)",
 variants=["เด็กอายุ 4 ปี ก้อนไตใหญ่ลามติดตับและ mesentery ผ่าตัดออกไม่ได้ → biopsy เพื่อยืนยันและ histology แล้วให้ chemo ก่อนผ่าตัด",
  "เด็กอายุ 12 ปีมีก้อนไต solid มี calcification มาก → ภาพไม่ typical ของ Wilms (อาจเป็น RCC) พิจารณา biopsy หรือผ่าตัดแบบผู้ใหญ่",
  "เด็กอายุ 2 ปีมีก้อนที่ไตทั้งสองข้าง → chemo ก่อนผ่าตัดโดยไม่ biopsy ตั้งแต่แรก แล้วทำ nephron-sparing surgery หลังก้อนยุบ"])

mk(Q, 75, ['s6'],
 stem="A 4-year-old boy underwent nephrectomy for stage II favorable-histology Wilms tumor. Which adjuvant regimen is standard?",
 opts=["Bleomycin, etoposide, and cisplatin","Gemcitabine and cisplatin","Methotrexate, vinblastine, doxorubicin, and cisplatin","Vincristine and dactinomycin","Carboplatin and vincristine"],
 interp="เด็ก 4 ปีหลังผ่าตัด Wilms stage II favorable histology (ตัดหมด ไม่มี spill ต่อมน้ำเหลืองลบ) → ถาม chemo หลังผ่าตัดมาตรฐาน ต้องรู้ยาหลักของ Wilms และการแบ่งตามระยะ",
 why="Wilms ไวต่อ chemo มาก ยาหลักคือ <b>vincristine + dactinomycin (actinomycin D)</b> ± <b>doxorubicin</b> ให้ตาม stage และ histology (แนวทาง COG): <b>stage I–II favorable histology</b> → <b>EE-4A = vincristine + dactinomycin ~19 สัปดาห์ ไม่ต้อง RT</b> · <b>stage III</b> → <b>DD-4A</b> = เพิ่ม doxorubicin + <b>flank RT 10.8 Gy</b> · <b>stage IV ปอด</b> → DD-4A แล้วปรับตามการตอบสนองที่ 6 สัปดาห์ (ไม่หาย → เพิ่มยา + whole-lung RT) · กลุ่ม<b>very low risk</b> (อายุ &lt;2 ปี ไตหนัก &lt;550 g stage I favorable histology เก็บต่อมน้ำเหลืองครบ) ผ่าตัดแล้ว<b>สังเกตอาการได้โดยไม่ให้ chemo</b> · <b>anaplasia</b> หรือ LOH 1p/16q → ยกระดับสูตรยา · ผลการรักษา favorable histology อัตรารอด &gt;90% · ชีทหน้า 6 <b>\"โดยใช้ยามากกว่า 1 อย่างคือ actinomycin-D, vincristine, doxorubicin (adriamycin)\"</b>",
 wrong={
 "A":"BEP เป็นสูตรมาตรฐานของ germ cell tumor (ในชีทเก่ายังเป็น PVB) ไม่ใช้ใน Wilms · จะถูกถ้า ชายอายุ 28 ปีหลัง radical orchiectomy ผล nonseminomatous germ cell tumor มีต่อมน้ำเหลือง retroperitoneum 6 cm (stage IIC) ต้องให้ chemo",
 "B":"Gemcitabine + cisplatin ใช้ใน urothelial carcinoma ผู้ใหญ่ เช่น neoadjuvant MIBC หรือ adjuvant หลังผ่าตัด upper tract (POUT trial) · จะถูกถ้า ชายอายุ 66 ปีหลัง radical nephroureterectomy ผลเป็น urothelial carcinoma pT3N0 ไตทำงานดี ต้องให้ adjuvant chemo",
 "C":"MVAC (ปัจจุบันใช้แบบ dose-dense) เป็นสูตร neoadjuvant ก่อน radical cystectomy ใน MIBC ผู้ใหญ่ที่ให้ cisplatin ได้ ไม่เกี่ยวกับ Wilms · จะถูกถ้า ชายอายุ 62 ปี MIBC cT3N0 ไตทำงานดี performance ดี รอผ่าตัด radical cystectomy",
 "E":"Carboplatin + vincristine เป็นสูตรแรกมาตรฐานของ low-grade glioma ในเด็ก ใช้ vincristine เหมือนกันแต่ไม่ใช่สูตรของ Wilms · จะถูกถ้า เด็กอายุ 5 ปีมี optic pathway glioma ที่โตขึ้นและสายตาแย่ลง ต้องเริ่ม chemo"},
 trap="เห็นชื่อยาที่มี vincristine หรือ cisplatin คุ้นเคยจากมะเร็งอื่น — ยึดคู่หลักของ Wilms: VA สำหรับ stage I–II แล้วเติม doxorubicin + RT ตั้งแต่ stage III",
 summary=["Wilms stage I–II favorable histology: vincristine + dactinomycin (EE-4A) ~19 สัปดาห์ ไม่ RT",
  "Stage III: + doxorubicin (DD-4A) + flank RT 10.8 Gy · stage IV ปอดไม่หายที่ 6 สัปดาห์: + whole-lung RT",
  "Very low risk (อายุ &lt;2 ปี ไต &lt;550 g stage I FH): ผ่าตัดแล้วสังเกตอาการได้",
  "Anaplasia → สูตรเข้ม (+ cyclophosphamide, carboplatin, etoposide) · LOH 1p+16q → ยกระดับสูตรยา",
  "Favorable histology อัตรารอด &gt;90%",
  "พิษสำคัญ: doxorubicin → cardiotoxicity · vincristine → neuropathy · dactinomycin → hepatic VOD"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ชีทหน้า 6 ระบุยาทั้งสามตรงกับปัจจุบัน · ชีทเก่าต่างจากปัจจุบัน: ชีทให้ chemo หลังผ่าตัด<b>ทุกราย</b> แต่ COG ให้กลุ่ม very low risk ผ่าตัดอย่างเดียวได้ · ชีทให้ RT <b>2000 rad</b> (20 Gy) ก่อน chemo ในรายลักษณะไม่ดี ปัจจุบัน (NCCN Wilms Tumor 2025) flank RT 10.8 Gy เฉพาะ stage III ขึ้นไป",
 mnemonic="<b>'Wilms = VAD: V+A พอสำหรับ I–II · เติม D + RT ตั้งแต่ III'</b>",
 guide="NCCN Clinical Practice Guidelines: Wilms Tumor (Nephroblastoma) 2025; Children's Oncology Group risk-based therapy (AREN0532/AREN0533); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020)",
 variants=["เด็กอายุ 18 เดือน ไตที่ตัดหนัก 400 g stage I favorable histology เก็บต่อมน้ำเหลืองครบ → very low risk ผ่าตัดแล้วสังเกตอาการ ไม่ให้ chemo",
  "เด็ก Wilms หลังผ่าตัดพบต่อมน้ำเหลือง para-aortic มีมะเร็ง → stage III ให้ vincristine + dactinomycin + doxorubicin ร่วมกับ flank RT",
  "เด็ก Wilms ที่ผลชิ้นเนื้อเป็น diffuse anaplasia → unfavorable histology ต้องใช้สูตรยาเข้มขึ้นร่วม RT และพยากรณ์โรคแย่ลง"])

mk(Q, 76, ['s6'],
 stem="A 3-year-old girl has a 10-cm left renal mass. Imaging shows a solid intrarenal mass, a normal right kidney, no vena cava thrombus, no enlarged lymph nodes, and clear lungs. Upfront radical nephrectomy is planned. Which principle is most important during the operation?",
 opts=["Avoid tumor spill and sample regional lymph nodes","Enucleate the tumor to spare the remaining kidney","Omit lymph node sampling when nodes look normal","Use a small flank incision to limit wound morbidity","Explore the contralateral kidney despite normal imaging"],
 interp="เด็ก 3 ปี Wilms ข้างเดียว ผ่าตัดออกได้ ภาพไตอีกข้างปกติ ไม่มี thrombus ไม่มี metastasis → ถามหลักสำคัญระหว่างผ่าตัด ต้องรู้ว่าอะไรกำหนด stage และผลการรักษา",
 why="หลักผ่าตัด Wilms ข้างเดียว: <b>radical nephrectomy</b> ผ่าน<b>แผลใหญ่ transverse transperitoneal</b> (หรือ thoracoabdominal) ให้เห็นชัด · เอาก้อนออก<b>ทั้งก้อนพร้อม Gerota fascia โดยไม่ให้แตก</b> เพราะ <b>spill ใด ๆ = stage III</b> ต้องเพิ่ม doxorubicin + RT และเพิ่ม local recurrence ชัดเจน · <b>ผูก renal artery และ vein ก่อน</b>ถ้าทำได้ปลอดภัย (ปัจจุบันไม่บังคับถ้าจะทำให้ก้อนแตก) · <b>เก็บต่อมน้ำเหลือง hilar + para-aortic/paracaval เสมอแม้ดูปกติ</b> (sampling ไม่ใช่ radical dissection) เพราะต่อมบวก = stage III · <b>ไม่ต้องเปิดดูไตอีกข้าง</b>ถ้า CT/MRI ก่อนผ่าตัดคุณภาพดี · favorable histology อัตรารอด &gt;90% · ชีทหน้า 6 <b>\"คือเข้าไปผูกหลอดเลือดแดงและดำก่อน แล้วจึงตัดไตออก\"</b>",
 wrong={
 "B":"การตัดเฉพาะก้อน (nephron-sparing) เสี่ยง margin บวกและ spill ใน Wilms ข้างเดียวที่ไตอีกข้างปกติ จึงทำ radical nephrectomy · จะถูกถ้า เด็กอายุ 2 ปี Wilms ที่ไตทั้งสองข้าง (stage V) หลังให้ chemo ก่อนผ่าตัดจนก้อนยุบ ต้องเก็บเนื้อไตไว้ให้มากที่สุด",
 "C":"ต่อมน้ำเหลืองที่ดูหรือคลำปกติมีมะเร็งได้ และภาพรังสีก็ไม่ไวพอ ถ้าไม่เก็บจะ understage (ต่อมบวก = stage III ต้องเพิ่ม doxorubicin + RT) · ไม่มีสถานการณ์ใดใน nephrectomy ของ Wilms ที่ควรงดเก็บต่อมน้ำเหลือง เพราะ COG และ SIOP กำหนดให้ sampling ทุกราย",
 "D":"แผลเล็กทาง flank ทำให้เห็นไม่ชัด ต้องดึงก้อนใหญ่ผ่านช่องแคบ เสี่ยงก้อนแตก และเข้าถึงต่อมน้ำเหลืองกับช่องท้องไม่ได้ · จะถูกถ้า หญิงอายุ 50 ปีมีไตข้างหนึ่งไม่ทำงานจากนิ่ว staghorn เรื้อรังและติดเชื้อซ้ำ ต้องทำ simple nephrectomy",
 "E":"สมัย NWTS-4 กำหนดให้เปิด Gerota ไตอีกข้างทุกราย แต่ CT/MRI ปัจจุบันไวพอ COG จึงเลิกแล้ว การเปิดดูเพิ่มเวลาผ่าตัดและภาวะแทรกซ้อนโดยไม่เปลี่ยนผล · ไม่มีสถานการณ์ใดในปัจจุบันที่ต้องเปิดดูไตอีกข้างทั้งที่ภาพปกติ เพราะ imaging คุณภาพดีแทนได้"},
 trap="ชีทเน้น 'ผูกหลอดเลือดก่อน' จึงมักคิดว่าเป็นหัวใจของการผ่าตัด และเคยท่อง 'ต้องดูไตอีกข้าง' จาก NWTS — สิ่งที่กำหนด stage จริงคือ ก้อนไม่แตก + เก็บต่อมน้ำเหลือง",
 summary=["Wilms ข้างเดียว: radical nephrectomy · ห้ามก้อนแตก · เก็บต่อมน้ำเหลืองเสมอ",
  "Spill ใด ๆ หรือต่อมบวก = stage III → เพิ่ม doxorubicin + flank RT",
  "แผล transverse transperitoneal ขนาดใหญ่ · ผูก vessel ก่อนถ้าปลอดภัย (ชีทหน้า 6)",
  "Lymph node sampling (hilar + para-aortic/paracaval) ไม่ใช่ radical dissection",
  "ไม่ต้องเปิดดูไตอีกข้างถ้า CT/MRI ดี (เลิกตั้งแต่หลัง NWTS-4)",
  "Nephron-sparing: bilateral (stage V) · ไตข้างเดียว · syndrome เสี่ยงเป็นซ้ำ",
  "Favorable histology อัตรารอด &gt;90%"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — COG และ Holcomb and Ashcraft 2020 ให้การไม่ให้ก้อนแตกและการเก็บต่อมน้ำเหลืองเป็นตัวกำหนด stage · ชีทหน้า 6 เน้นผูกหลอดเลือดก่อน ปัจจุบันยังแนะนำแต่ไม่บังคับ ถ้าเข้า hilum ก่อนจะทำให้ก้อนใหญ่แตก ให้ mobilize ก้อนอย่างนุ่มนวลก่อนได้ · ชีทให้อัตรารอด 85–90% ปัจจุบัน favorable histology &gt;90%",
 mnemonic="<b>'ไม่แตก ไม่ข้ามต่อม' — No Spill, Sample Nodes</b>",
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Renal tumors; Children's Oncology Group surgical guidelines (AREN03B2); NCCN Clinical Practice Guidelines: Wilms Tumor (Nephroblastoma) 2025",
 variants=["ระหว่างผ่าตัด Wilms คลำพบ thrombus ใน renal vein ยื่นเข้า IVC → เปิดหลอดเลือดเอา thrombus ออกทั้งชิ้น ถ้าตัดผ่าน thrombus = stage III",
  "Wilms ที่ติดแน่นกับลำไส้และตับมาก ต้องตัดอวัยวะข้างเคียงจำนวนมาก → หยุดที่ biopsy แล้วให้ chemo ก่อน ผ่าตัดหลังก้อนยุบ",
  "เด็ก Beckwith-Wiedemann มี Wilms ข้างเดียว ก้อนเล็กที่ขั้วไต → พิจารณา partial nephrectomy เพราะเสี่ยงเกิดก้อนใหม่ที่ไตอีกข้าง"])

mk(Q, 77, ['s6'],
 stem="A 4-year-old boy undergoes radical nephrectomy for a unilateral favorable-histology Wilms tumor. During mobilization, the capsule tears and a small amount of tumor spills, confined to the left flank, before the tumor is removed completely. Pathology shows negative margins, an uninvolved renal sinus, and 9 tumor-free lymph nodes. Chest CT and the right kidney are normal. Under current Children's Oncology Group criteria, what is the stage?",
 opts=["Stage I, confined to the kidney and completely resected","Stage III, as spillage counts as abdominal disease","Stage II, extending beyond the kidney but fully excised","Stage IV, with hematogenous spread beyond the abdomen","Stage V, with bilateral renal involvement at diagnosis"],
 interp="Wilms ข้างเดียว ตัดออกหมด margin ลบ ต่อมน้ำเหลืองลบ ไม่มี metastasis แต่ก้อนแตกระหว่างผ่าตัด (spill เฉพาะที่ flank) → ถาม stage ตาม COG ปัจจุบัน ต้องรู้ว่า spill ทุกชนิดจัดเป็น stage ใด",
 why="COG staging ปัจจุบัน: <b>stage I</b> = อยู่ในไต ตัดหมด ไม่แตก ไม่เคย biopsy · <b>stage II</b> = ลามออกนอกไต (perirenal fat หรือ renal sinus vessels) แต่ตัดออกหมด margin ลบ <b>ไม่มี spill</b> · <b>stage III</b> = โรคเหลือในช่องท้องที่ไม่ใช่ทางเลือด: <b>ต่อมน้ำเหลืองบวก · margin บวก · spill ทุกชนิด (ก่อนหรือระหว่างผ่าตัด เฉพาะที่หรือกระจาย) · biopsy ก่อนตัด · ตัดเป็นชิ้น · peritoneal implant</b> · <b>stage IV</b> = hematogenous metastasis หรือต่อมน้ำเหลืองนอกช่องท้อง · <b>stage V</b> = bilateral ตั้งแต่วินิจฉัย · ผลต่อการรักษา: stage III ต้องเปลี่ยนจาก VA เป็น <b>VAD + flank RT 10.8 Gy</b> · เดิม NWTS-4 นับ local spill เป็น stage II แต่ COG เปลี่ยนเพราะ spill เพิ่ม local recurrence ชัดเจน · ชีทหน้า 6 (staging เก่า) <b>\"Stage II มะเร็งที่เคยทำ biopsy หรือแผลมี contamination จากมะเร็ง\"</b>",
 wrong={
 "A":"Stage I ต้องไม่มีทั้ง spill และ biopsy แม้ margin และต่อมน้ำเหลืองลบ ก้อนแตกจึงหลุดจาก stage I ทันที · จะถูกถ้า เด็กอายุ 3 ปี Wilms อยู่ในไต capsule สมบูรณ์ ตัดออกทั้งก้อนไม่แตก ไม่เคย biopsy margin และต่อมน้ำเหลืองลบ",
 "C":"Stage II คือก้อนลามนอกไตแต่ตัดหมดโดยไม่มี spill — การนับ local spill เป็น II เป็นเกณฑ์ NWTS-4/ชีทเก่า · จะถูกถ้า เด็กอายุ 4 ปี Wilms ลามทะลุ capsule เข้าไขมันรอบไตและ renal sinus vessels แต่ตัดออกทั้งก้อนไม่แตก margin ลบ ต่อมน้ำเหลืองลบ",
 "D":"Stage IV ต้องมีการกระจายทางเลือดไปปอด ตับ กระดูก สมอง หรือต่อมน้ำเหลืองนอกช่องท้อง spill อยู่ในช่องท้องจึงไม่ใช่ hematogenous · จะถูกถ้า เด็กอายุ 3 ปี Wilms ข้างเดียวที่ CT chest ก่อนผ่าตัดพบก้อนในปอดทั้งสองข้างหลายก้อน",
 "E":"Stage V คือมะเร็งที่ไตทั้งสองข้าง ไม่เกี่ยวกับก้อนแตก และผู้ป่วยในโจทย์ไตขวาปกติ · จะถูกถ้า เด็กอายุ 2 ปีที่ CT ตอนวินิจฉัยพบก้อน solid ที่ไตทั้งสองข้าง ทั้งสองข้างเข้ากับ Wilms"},
 trap="ข้อมูล margin ลบ ต่อมลบ ไม่มี metastasis และ spill 'เฉพาะ flank' ล่อให้ตอบ I หรือ II ตามชีท/NWTS-4 — COG ปัจจุบัน: spill ทุกชนิดหรือ biopsy = III เสมอ",
 summary=["COG ปัจจุบัน: tumor spill ทุกชนิด (local หรือ diffuse ก่อนหรือระหว่างผ่าตัด) = stage III",
  "Stage III อื่น: ต่อมน้ำเหลืองบวก · margin บวก · biopsy ก่อนตัด · ตัดเป็นชิ้น · peritoneal implant",
  "Stage I = ในไต ไม่แตก ไม่ biopsy · stage II = ลามนอกไตแต่ตัดหมด ไม่ spill",
  "Stage IV = hematogenous (ปอดบ่อยสุด) · stage V = bilateral ตั้งแต่วินิจฉัย",
  "Stage III → VAD + flank RT 10.8 Gy · spill กระจาย → whole-abdomen RT",
  "ชีทหน้า 6 และ NWTS-4: biopsy/local spill = II → ล้าสมัย"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — COG (AREN03B2) และ NCCN Wilms Tumor 2025 จัด spill ทุกชนิดเป็น stage III · ชีทหน้า 6 เป็น staging ยุค NWTS ที่ให้ biopsy หรือแผลปนเปื้อนเป็น stage II ซึ่งล้าสมัย ส่วน stage V = bilateral ยังตรง · SIOP-RTSG (UMBRELLA) ก็นับ rupture เป็น stage III แต่ไม่นับ core needle biopsy",
 mnemonic="<b>'แตก เจาะ ต่อม ขอบ = III' (Spill, Biopsy, Node, Margin)</b>",
 guide="Children's Oncology Group renal tumor staging (AREN03B2); NCCN Clinical Practice Guidelines: Wilms Tumor (Nephroblastoma) 2025; SIOP-RTSG UMBRELLA protocol (2016); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020)",
 variants=["เด็ก Wilms ที่ก่อนผ่าตัดปวดท้องเฉียบพลัน CT พบเลือดในช่องท้องจากก้อนแตก แม้ตัดออกหมด → stage III (preoperative rupture)",
  "Wilms ตัดออกหมด แต่ tumor thrombus ใน renal vein ถูกตัดผ่านกลางที่ขอบ → stage III",
  "Wilms ข้างเดียวตัดหมด ไม่แตก แต่ผลชิ้นเนื้อพบมะเร็งที่ต่อมน้ำเหลือง hilar 1 ต่อม → stage III ให้ VAD + flank RT"])

mk(Q, 78, [40],
 stem="A 66-year-old man is evaluated for painless gross hematuria. Which statement about urothelial carcinoma distribution is correct?",
 opts=["Renal pelvic tumors outnumber urinary bladder tumors","Distal ureteral tumors outnumber proximal ones","Primary urethral tumors outnumber ureteral tumors","Ureteral tumors outnumber renal pelvic tumors","Proximal ureteral tumors outnumber mid ones"],
 interp="ชายสูงอายุ gross hematuria ไม่ปวด → สงสัย urothelial carcinoma ถามการกระจายตำแหน่งที่พบในระบบทางเดินปัสสาวะ ต้องรู้ลำดับความถี่ bladder → renal pelvis → ureter (distal มากสุด) → urethra",
 why="Urothelium บุตั้งแต่ <b>minor calyx ถึง proximal urethra</b> แต่ความถี่ของมะเร็งขึ้นกับ<b>เวลาที่สัมผัสปัสสาวะที่มี carcinogen</b>: <b>bladder</b> พบมากที่สุด (~90–95%) เพราะเป็นที่<b>เก็บปัสสาวะ</b>นานที่สุด · upper tract (UTUC) ~5–10% โดย <b>renal pelvis/calyx ~2 เท่าของ ureter</b> · ใน ureter พบ <b>distal ~70% &gt; mid ~25% &gt; proximal ~5%</b> เพราะปัสสาวะไหลช้าและค้างที่ส่วนปลายก่อนเข้า bladder · urethra (primary) พบน้อยมาก (&lt;1% ของมะเร็งระบบปัสสาวะ) · gross hematuria ในผู้สูงอายุจึงต้องตรวจทั้ง cystoscopy และ <b>CT urography</b> · สไลด์หน้า 40 ตัวแดง <b>\"bladder&gt; renal pelvis&gt; ureter (distal &gt; mid &gt; proximal)&gt; urethral\"</b> และลายมือเหนือ \"(distal &gt;\" <b>\"มี stasis ของ urine\"</b>",
 wrong={
 "A":"ข้อความผิด: renal pelvis พบบ่อยอันดับสอง แต่ bladder พบบ่อยกว่ามาก (~90–95%) แม้ในพื้นที่สัมผัส aristolochic acid ที่ UTUC สูงขึ้น bladder ยังมากกว่า · ไม่มีสถานการณ์ใดในระดับประชากรที่ renal pelvis มากกว่า bladder",
 "C":"ข้อความผิด: primary urethral carcinoma พบน้อยที่สุดในลำดับ (&lt;1%) น้อยกว่า ureteral tumor ชัดเจน ลายมือเขียนใต้ urethral ว่า 'ไม่ค่อยเจอ' · ไม่มีสถานการณ์ใดในระดับประชากรที่ urethra มากกว่า ureter เพราะ urethra สัมผัสปัสสาวะเพียงช่วงสั้นขณะถ่าย",
 "D":"ข้อความผิด: ใน upper tract renal pelvis และ calyx พบบ่อยกว่า ureter ราว 2 เท่า (EAU) ตามลำดับในสไลด์ renal pelvis &gt; ureter · ไม่มีสถานการณ์ใดในระดับประชากรที่ ureter มากกว่า renal pelvis แม้ภายใน ureter ส่วนปลายจะพบมากที่สุดก็ตาม",
 "E":"ข้อความผิด: ใน ureter พบ distal ~70% mid ~25% proximal ~5% ส่วน proximal จึงน้อยที่สุด ไม่ใช่มากกว่า mid · ไม่มีสถานการณ์ใดในระดับประชากรที่ proximal มากกว่า mid เพราะปัสสาวะค้างนานขึ้นเมื่อเข้าใกล้ bladder"},
 trap="คิดว่า renal pelvis 'อยู่ต้นทางจึงเจอ carcinogen ก่อน' หรือ ureter ยาวจึงเจอมาก — ตัวกำหนดคือเวลาสัมผัสปัสสาวะ: bladder (storage) &gt; pelvis &gt; ureter ส่วนปลาย (stasis) &gt; urethra",
 summary=["ความถี่ urothelial carcinoma: bladder &gt; renal pelvis &gt; ureter (distal &gt; mid &gt; proximal) &gt; urethra",
  "Bladder ~90–95% · UTUC ~5–10% · renal pelvis ~2 เท่าของ ureter",
  "Ureter: distal ~70% · mid ~25% · proximal ~5% (stasis ของปัสสาวะ)",
  "Urothelium: minor calyx → proximal urethra (ลายมือ 'lined by urothelium')",
  "Gross hematuria ผู้สูงอายุ → cystoscopy + CT urography",
  "UTUC: bladder cancer ร่วม ~17% · เกิด bladder ตามมา 22–47%"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ตรงกับบรรทัดตัวแดงสไลด์หน้า 40 และ EAU Guidelines on UTUC 2025 (pyelocaliceal ~2 เท่าของ ureter) · ลายมือ 'storage' และ 'มี stasis ของ urine' ตรงกับหลักเวลาสัมผัส carcinogen · ตัวเลขร้อยละในแต่ละส่วนของ ureter มาจากตำรา (Campbell-Walsh-Wein 13e) สไลด์ให้เพียงลำดับ ไม่มีจุดใดขัดกับ guideline",
 mnemonic="<b>'ปัสสาวะค้างที่ไหน มะเร็งเกิดที่นั่น' — Bladder &gt; Pelvis &gt; Ureter ปลาย &gt; Urethra</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Urothelial tumors of the upper urinary tract and ureter; AUA/SUO Guideline on Non-Metastatic Upper Tract Urothelial Carcinoma (2023)",
 variants=["ชายอายุ 60 ปี gross hematuria ไม่ปวด cystoscopy ปกติ → ต้องทำ CT urography หา UTUC ก่อนสรุปว่าไม่มีมะเร็ง",
  "ผู้ป่วย UTUC หลัง nephroureterectomy → ติดตามด้วย cystoscopy เป็นระยะ เพราะเกิดมะเร็งใน bladder ตามมาได้ 22–47%",
  "ผู้ป่วยอายุ 50 ปีมี UTUC ร่วมกับประวัติครอบครัวมะเร็งลำไส้ใหญ่ → สงสัย Lynch syndrome ตรวจ MMR"])

mk(Q, 79, [40],
 stem="A 68-year-old man with a 40-pack-year smoking history underwent transurethral resection and intravesical BCG for multifocal high-grade non-muscle-invasive bladder cancer with carcinoma in situ 3 years ago. He now has gross hematuria. Cystoscopy and bladder biopsies are negative, but CT urography shows a filling defect in the left renal pelvis. He has no family history of cancer, no kidney stones, and no regular analgesic use. Which best explains the development of this lesion?",
 opts=["Hematogenous metastasis from the bladder primary","Inherited mismatch repair gene deficiency","Urinary carcinogens acting on all urothelium","Analgesic nephropathy from phenacetin abuse","Chronic stone irritation of the renal pelvis"],
 interp="ชายสูบบุหรี่หนัก เคยเป็น high-grade NMIBC + CIS ตอนนี้มี filling defect ที่ renal pelvis (UTUC) ไม่มีประวัติครอบครัว นิ่ว ยาแก้ปวด → ถามกลไกการเกิด ต้องใช้หลัก field change",
 why="สารก่อมะเร็ง เช่น <b>aromatic amines จากบุหรี่</b> สารเคมีโรงงานสี และ aristolochic acid ถูก<b>ขับทางปัสสาวะ</b> แล้วสัมผัส urothelium ทุกส่วนตั้งแต่ calyx ถึง proximal urethra → เยื่อบุทั้งระบบเปลี่ยนแปลงพร้อมกัน <b>(field cancerization)</b> จึงเกิดมะเร็งได้<b>หลายตำแหน่งทั้งพร้อมกันและต่างเวลา (multifocal, metachronous)</b> · อีกกลไกเสริมคือ <b>intraluminal seeding</b> เซลล์หลุดไปเกาะที่ใหม่ (ปลายน้ำได้ง่ายกว่า หรือย้อนขึ้นผ่าน reflux) · หลัง bladder cancer เกิด UTUC ~2–4% แต่เสี่ยงสูงขึ้นเมื่อมี <b>CIS · multifocal · high grade · tumor ที่ trigone · reflux · BCG ไม่ได้ผล</b> → high-risk NMIBC ต้องตรวจ upper tract ด้วย <b>CT urography</b> เป็นระยะ · สไลด์หน้า 40 ไฮไลต์ม่วง <b>\"Carcinogen in urine\"</b>",
 wrong={
 "A":"UC กระจายทางเลือดไปปอด ตับ กระดูก ไม่ได้เกิดเป็นก้อนบนเยื่อบุ renal pelvis และผู้ป่วยไม่เคยเป็น MIBC · จะถูกถ้า ชายอายุ 66 ปีหลัง radical cystectomy สำหรับ MIBC pT3N1 สองปีก่อน ตอนนี้ CT พบก้อนในปอดทั้งสองข้างและรอยโรคที่กระดูกสันหลัง",
 "B":"Lynch syndrome ทำให้เกิด UTUC ได้จริง แต่มักมีประวัติครอบครัวหรืออายุน้อย ซึ่งผู้ป่วยไม่มี · จะถูกถ้า หญิงอายุ 50 ปีไม่สูบบุหรี่มี UTUC ร่วมกับแม่เป็นมะเร็งลำไส้ใหญ่อายุ 45 ปีและพี่สาวเป็นมะเร็งเยื่อบุโพรงมดลูก",
 "D":"Phenacetin ทำให้ papillary necrosis และเพิ่มความเสี่ยง UTUC จริง แต่ผู้ป่วยไม่ได้ใช้ยาแก้ปวดประจำ · จะถูกถ้า หญิงอายุ 60 ปีกินยาแก้ปวดผสม phenacetin ทุกวันนานกว่า 15 ปี มี papillary necrosis แล้วพบก้อนที่ renal pelvis",
 "E":"นิ่วและการอักเสบเรื้อรังทำให้เกิด squamous metaplasia และ <b>squamous cell carcinoma</b> ของ renal pelvis และผู้ป่วยไม่มีนิ่ว · จะถูกถ้า ชายอายุ 58 ปีมี staghorn calculus ติดเชื้อเรื้อรังหลายปี ผลชิ้นเนื้อ renal pelvis เป็น squamous cell carcinoma"},
 trap="เห็นประวัติมะเร็งเดิมแล้วคิดว่าเป็น metastasis หรือคิดถึงสาเหตุเฉพาะที่จำได้ (Lynch, phenacetin, นิ่ว) — โจทย์ตัดสาเหตุเหล่านั้นออกหมด เหลือบุหรี่ + urothelium ทั้งระบบสัมผัส carcinogen เดียวกัน",
 summary=["Carcinogen ในปัสสาวะสัมผัส urothelium ทั้งระบบ → field cancerization → multifocal + metachronous",
  "กลไกเสริม: intraluminal seeding (ลายมือ 'มาเกาะแล้วโตขึ้น')",
  "หลัง bladder cancer เกิด UTUC ~2–4% · หลัง UTUC เกิด bladder cancer 22–47%",
  "เสี่ยง UTUC สูงขึ้น: CIS · multifocal · high grade · trigone · reflux · BCG ไม่ได้ผล",
  "High-risk NMIBC → ตรวจ upper tract ด้วย CT urography เป็นระยะ · cytology บวกแต่ cystoscopy ปกติ → หา UTUC",
  "สาเหตุอื่นของ UTUC: บุหรี่ · aristolochic acid · Lynch · phenacetin (นิ่วเรื้อรัง → SCC)"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงกับไฮไลต์ 'Carcinogen in urine' และลายมือ 'lined by urothelium' สไลด์หน้า 40 · EAU UTUC และ NMIBC 2025 ให้ความเสี่ยง UTUC หลัง bladder cancer ~2–4% และแนะนำตรวจ upper tract เป็นระยะใน high-risk · ทางพันธุกรรมพบทั้ง field change และ clonal seeding ร่วมกัน สไลด์ให้ทั้งสองกลไก",
 mnemonic="<b>'ปัสสาวะเดียวกัน อาบทุกท่อ' — Carcinogen in urine = ทั้งระบบเสี่ยง</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025; EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ผู้ป่วย high-risk NMIBC ที่ urine cytology บวกซ้ำแต่ cystoscopy และ biopsy bladder ปกติ → ตรวจ upper tract ด้วย CT urography + ureteroscopy และ prostatic urethra",
  "ผู้ป่วยหลัง nephroureterectomy สำหรับ UTUC → ให้ intravesical chemotherapy ครั้งเดียวหลังผ่าตัดเพื่อลดการเกิดซ้ำใน bladder",
  "ชายทำงานโรงงานย้อมสีนาน 20 ปี hematuria → นึกถึง urothelial carcinoma จาก aromatic amines ต้องตรวจทั้ง bladder และ upper tract"])

mk(Q, 80, [40],
 stem="A 70-year-old man undergoes ureteroscopic biopsy of a distal ureteral tumor. Why must ureteral perforation be especially avoided?",
 opts=["Urosepsis from infected urine entering tissue","Absorption of irrigation fluid into the circulation","Ureteral stricture from scarring of the wall","Urinoma from leakage of urine","Implantation of tumor cells outside the ureter"],
 interp="ชายสูงอายุทำ ureteroscopic biopsy ก้อนใน ureter ส่วนปลาย (UTUC) → ถามเหตุผลเฉพาะที่ต้องระวังไม่ให้ท่อไตทะลุในผู้ป่วยมะเร็ง ต้องรู้ว่าเซลล์ urothelial carcinoma หลุดและฝังตัวที่ใหม่ได้ง่าย",
 why="เซลล์ urothelial carcinoma <b>ยึดกันหลวม หลุดง่าย</b> และ<b>ฝังตัวแล้วโตต่อบนผิวที่ถูกทำลาย</b> (tumor implantation) · ผนัง ureter และ renal pelvis <b>บางมาก</b> ล้อมด้วยไขมันที่มี lymphatic มาก ถ้า<b>ทะลุ</b>ระหว่าง URS เซลล์มะเร็งและน้ำล้างแรงดันสูงจะรั่วออกนอก urothelium → <b>tumor seeding ใน retroperitoneum</b> ตัดออกไม่หมดและเพิ่ม local recurrence · หลักปฏิบัติ: URS อย่างนุ่มนวล <b>แรงดันน้ำต่ำ</b> · URS ก่อน nephroureterectomy สัมพันธ์กับ <b>intravesical recurrence สูงขึ้น</b> จึงทำเมื่อผลจะเปลี่ยนการรักษา · nephroureterectomy ต้อง<b>ไม่เปิดทางเดินปัสสาวะ</b> ตัด bladder cuff ออกทั้งชิ้น และให้ <b>single-dose intravesical chemotherapy</b> หลังผ่าตัด · สไลด์หน้า 40 ลายมือท้าย Tumor implantation <b>\"มาเกาะแล้วโตขึ้น\"</b> และท้าย Tumor seeding <b>\"* ห้ามทำให้ทะลุ\"</b>",
 wrong={
 "A":"Urosepsis เกิดจากน้ำล้างแรงดันสูงหรือปัสสาวะติดเชื้อรั่วเข้าเนื้อเยื่อ เป็นความเสี่ยงทั่วไปของ URS แต่ไม่ใช่เหตุผลเฉพาะของมะเร็ง · จะถูกถ้า หญิงอายุ 45 ปีมีนิ่วอุดท่อไตร่วมไข้และปัสสาวะติดเชื้อ ทำ URS ทันทีโดยไม่ระบายก่อนแล้วท่อไตทะลุ",
 "B":"การดูดซึมน้ำล้างทำให้ fluid overload หรือ hyponatremia พบในการผ่าตัดนาน แรงดันสูง รูทะลุใหญ่ ไม่ใช่ประเด็นทางมะเร็ง · จะถูกถ้า ชายอายุ 60 ปีทำ PCNL นิ่ว staghorn นานกว่า 2 ชั่วโมงแล้ว collecting system ทะลุขนาดใหญ่ร่วมกับใช้แรงดันน้ำสูง",
 "C":"Stricture เป็นผลระยะยาวของการทะลุ โดยเฉพาะตรงที่นิ่วฝังแน่นหรือใช้ laser มาก เป็นปัญหาทั่วไปไม่เฉพาะมะเร็ง · จะถูกถ้า หญิงอายุ 50 ปีมีนิ่วฝังในท่อไตนาน 3 เดือน ทำ URS laser แล้วท่อไตทะลุตรงตำแหน่งที่นิ่วฝัง",
 "D":"Urinoma เกิดเมื่อปัสสาวะรั่วจากรูทะลุออกไปขังรอบท่อไต ป้องกันได้ด้วยใส่ double-J stent เป็นภาวะแทรกซ้อนทั่วไปที่แก้ไขได้ ไม่ใช่เหตุผลเฉพาะของมะเร็ง · จะถูกถ้า ชายอายุ 40 ปีทำ URS นิ่วท่อไตแล้วท่อไตทะลุเล็กน้อยแต่ไม่ได้ใส่ stent หลังผ่าตัด"},
 trap="ทุกช้อยเป็นผลเสียจริงของท่อไตทะลุ จึงเลือกตามที่เจอบ่อยในนิ่ว — คำว่า 'especially' + ก้อนมะเร็ง ชี้ไปที่ผลเฉพาะของ urothelial carcinoma คือเซลล์ฝังตัวนอกท่อไต",
 summary=["UTUC: ห้ามทำให้ทะลุ เพราะเซลล์มะเร็งหลุดง่ายและฝังตัว (implantation/seeding) นอก urothelium",
  "ผนัง upper tract บาง ล้อมด้วยไขมันที่มี lymphatic มาก → seeding ใน retroperitoneum ตัดออกไม่หมด",
  "URS: นุ่มนวล · แรงดันน้ำต่ำ · ทำเมื่อผลเปลี่ยนการรักษา (URS ก่อน RNU เพิ่ม intravesical recurrence)",
  "RNU: ไม่เปิดทางเดินปัสสาวะ · ตัด bladder cuff ทั้งชิ้น · single-dose intravesical chemo หลังผ่าตัด",
  "Percutaneous approach เสี่ยง seeding ตามแนวท่อ",
  "ท่อไตทะลุทั่วไป: urosepsis · urinoma · stricture · fluid absorption"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงกับลายมือสไลด์หน้า 40 · EAU Guidelines on UTUC 2025 เตือนว่า diagnostic URS ก่อน nephroureterectomy เพิ่ม intravesical recurrence และแนะนำ single-dose intravesical instillation หลังผ่าตัด · สไลด์ไม่ได้พูดถึงแรงดันน้ำหรือ instillation แต่หลักไม่ขัดกัน",
 mnemonic="<b>'UTUC ทะลุ = มะเร็งหลุด' — เซลล์หลุดง่าย เกาะแล้วโต</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025; AUA/SUO Guideline on Non-Metastatic Upper Tract Urothelial Carcinoma (2023); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ผู้ป่วย low-risk UTUC ก้อนเล็ก unifocal low grade → kidney-sparing ด้วย ureteroscopic laser ablation และติดตามด้วย URS ซ้ำ",
  "หลัง radical nephroureterectomy → ให้ mitomycin C เข้า bladder ครั้งเดียวภายในไม่กี่วันเพื่อลดการเกิดซ้ำใน bladder",
  "ผู้ป่วยหลัง percutaneous resection ของก้อนใน renal pelvis พบก้อนโตตามแนวท่อระบายที่ผิวหนัง → tumor seeding ตามแนวเครื่องมือ"])
save(Q, OUT)

# ===== แก้หลังตรวจอิสระ + ตัดความยาว (8 ธ.ค. 2026) — ทับค่าหลัง mk · รันซ้ำได้ =====
def F(n, **kw):
    q = Q[str(n)]
    for k, v in kw.items():
        if k.startswith('w_'): q['wrong'][k[2:]] = v
        else: q[k] = v
def RP(n, k, old, new):
    q = Q[str(n)]
    d, key = (q['wrong'], k[2:]) if k.startswith('w_') else (q, k)
    if isinstance(d[key], list):
        hit = [i for i, s in enumerate(d[key]) if old in s]; assert hit, (n, k, old[:40])
        for i in hit: d[key][i] = d[key][i].replace(old, new)
    else:
        assert old in d[key], (n, k, old[:40]); d[key] = d[key].replace(old, new)

RP(71, 'interp', "ต้องรู้ภาพทางคลินิกของมะเร็งไตในเด็กเทียบกับก้อนท้องเด็กโรคอื่น", "ต้องรู้ภาพคลินิกของมะเร็งไตเด็กเทียบก้อนท้องโรคอื่น")
RP(71, 'opinion', "ชีทเป็นฉบับเก่า: เขียนว่า Wilms", "ชีทเก่าว่า Wilms")
RP(71, 'opinion', ", NCCN Wilms Tumor 2025", "")
RP(71, 'w_B', "ต้องแยกเสมอ แต่", "แต่")
RP(71, 'w_C', " คลำได้ก้อนแข็งที่สีข้างหลังคลอด", "")
RP(71, 'w_D', " (Dietl crisis)", "")

RP(72, 'opinion', "ชีทหน้า 5 ให้ neuroblastoma เป็น DDx ลำดับแรก ตรงกับปัจจุบัน แต่ชีทใช้ IVP แยกก้อน ปัจจุบัน (Holcomb and Ashcraft 2020, NCCN Wilms 2025) ใช้ US + CT/MRI + urine catecholamine", "ชีทหน้า 5 ให้ neuroblastoma เป็น DDx แรก ตรงกับปัจจุบัน แต่ชีทใช้ IVP ซึ่งปัจจุบันใช้ US + CT/MRI + urine catecholamine แทน")
RP(72, 'w_B', " และมักเป็นแนวโค้งบาง ๆ", "")
RP(72, 'w_D', " แต่ลามเข้าในหลอดเลือดดำ (renal vein/IVC) ได้", "")

RP(73, 'opinion', "จุดที่ชีทเก่าต่างจากปัจจุบัน: ", "")
RP(73, 'opinion', " และไม่มีที่ใช้ของ IVP แล้ว", "")
RP(73, 'opinion', " ซึ่งยังถูกต้อง", "")
RP(73, 'w_A', "และใช้รังสีหลายภาพ ", "")
RP(73, 'w_C', " โดยใส่สายสวนฉีดสีเข้ากระเพาะปัสสาวะ", "")

F(74, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ชีทหน้า 5 ว่าไม่ biopsy ก่อนผ่าตัด ตรงกับ COG และ NCCN Wilms Tumor 2025 · SIOP-RTSG (UMBRELLA) ทำ core biopsy ในรายที่ภาพไม่ typical และไม่นับเป็น stage III ส่วน COG นับ biopsy ทุกชนิดเป็น stage III")

RP(75, 'opinion', "ชีทเก่าต่างจากปัจจุบัน: ", "")
RP(75, 'opinion', " ในรายลักษณะไม่ดี", "")
RP(75, 'opinion', " (NCCN Wilms Tumor 2025)", "")
RP(75, 'w_B', "เช่น neoadjuvant MIBC หรือ adjuvant หลังผ่าตัด upper tract (POUT trial)", "เช่น neoadjuvant MIBC หรือ adjuvant UTUC (POUT)")

RP(76, 'opinion', " ถ้าเข้า hilum ก่อนจะทำให้ก้อนใหญ่แตก ให้ mobilize ก้อนอย่างนุ่มนวลก่อนได้", "ถ้าเสี่ยงก้อนแตก")
RP(76, 'opinion', " · ชีทให้อัตรารอด 85–90% ปัจจุบัน favorable histology &gt;90%", "")
RP(76, 'w_B', " จึงทำ radical nephrectomy", "")
RP(76, 'w_C', " และภาพรังสีก็ไม่ไวพอ", "")
RP(76, 'w_E', "เพิ่มเวลาผ่าตัดและภาวะแทรกซ้อน", "เพิ่มภาวะแทรกซ้อน")

RP(77, 'opinion', " ส่วน stage V = bilateral ยังตรง", "")
RP(77, 'opinion', "(AREN03B2) ", "")
RP(77, 'w_C', "การนับ local spill เป็น II เป็นเกณฑ์", "local spill = II เป็นเกณฑ์")

RP(78, 'opinion', " (pyelocaliceal ~2 เท่าของ ureter)", "")
RP(78, 'opinion', "ตัวเลขร้อยละในแต่ละส่วนของ ureter มาจากตำรา (Campbell-Walsh-Wein 13e) สไลด์ให้เพียงลำดับ ไม่มีจุดใดขัดกับ guideline", "ตัวเลขร้อยละใน ureter มาจากตำรา สไลด์ให้เพียงลำดับ ไม่ขัด guideline")
RP(78, 'w_C', "เพราะ urethra สัมผัสปัสสาวะเพียงช่วงสั้นขณะถ่าย", "เพราะสัมผัสปัสสาวะเพียงช่วงสั้น")

F(79, opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงกับไฮไลต์ 'Carcinogen in urine' และลายมือ 'lined by urothelium' สไลด์หน้า 40 · EAU NMIBC 2025 แนะนำตรวจ upper tract เป็นระยะใน high-risk · ทางพันธุกรรมพบทั้ง field change และ clonal seeding ซึ่งสไลด์ให้ไว้ทั้งสองกลไก")
RP(79, 'w_A', " และผู้ป่วยไม่เคยเป็น MIBC", "")
RP(79, 'w_E', "<b>squamous cell carcinoma</b> ของ renal pelvis", "<b>squamous cell carcinoma</b>")

RP(80, 'opinion', " · สไลด์ไม่ได้พูดถึงแรงดันน้ำหรือ instillation แต่หลักไม่ขัดกัน", "")
RP(80, 'w_A', "แต่ไม่ใช่เหตุผลเฉพาะของมะเร็ง", "ไม่เฉพาะมะเร็ง")
RP(80, 'w_B', " รูทะลุใหญ่", "")
RP(80, 'w_D', "เป็นภาวะแทรกซ้อนทั่วไปที่แก้ไขได้ ไม่ใช่เหตุผลเฉพาะของมะเร็ง", "เป็นภาวะแทรกซ้อนทั่วไป ไม่เฉพาะมะเร็ง")
RP(72, 'opinion', "เป็น DDx แรก ตรงกับปัจจุบัน แต่ชีทใช้ IVP ซึ่งปัจจุบันใช้", "เป็น DDx แรก แต่ชีทใช้ IVP ขณะที่ปัจจุบันใช้")
RP(72, 'opinion', "อาจคล้าย claw sign ได้", "อาจคล้าย claw sign")
RP(77, 'opinion', " ซึ่งล้าสมัย", "")
save(Q, OUT)
