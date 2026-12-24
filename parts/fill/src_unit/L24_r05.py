import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r05.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 41, [24, 's3'],
 stem="A 62-year-old man has flank pain, gross hematuria, and a palpable flank mass. Which statement about this triad is correct?",
 opts=["It is present in about two-thirds of affected patients at diagnosis",
       "It indicates an early, organ-confined tumor that is usually curable",
       "It is now the most common way this tumor is first detected",
       "It occurs in a minority and usually signals advanced disease",
       "It reliably distinguishes this tumor from urothelial carcinoma of the renal pelvis"],
 interp="ชายสูงอายุ ปวดสีข้าง + ปัสสาวะเป็นเลือด + คลำก้อนได้ = classic triad ของ RCC → ถามความหมายของ triad ไม่ใช่ถามวินิจฉัย ต้องรู้ว่า triad พบน้อยและเป็นสัญญาณของโรคระยะลุกลาม",
 why='Classic triad ของ RCC = <b>flank pain + gross hematuria + palpable mass</b> ปัจจุบันพบครบทั้ง 3 อย่างเพียง <b>~6–10%</b> (EAU 2025) และเมื่อพบมักสัมพันธ์กับ <b>ก้อนใหญ่ ลุกลามเฉพาะที่หรือแพร่กระจายแล้ว</b> พยาธิสภาพ aggressive จึงเรียกว่า <b>too-late triad</b> — เหตุผลเชิงกลไก: ไตอยู่ลึกใน retroperitoneum ก้อนต้องโตมากจึงคลำได้ทางหน้าท้อง (มักต้องใช้ <b>bimanual palpation</b>), gross hematuria เกิดเมื่อก้อน<b>ทะลุเข้า collecting system</b> และอาการปวดเกิดจากก้อนยืดแคปซูล เลือดออกในก้อน หรือ clot ผ่านท่อไต · ปัจจุบัน RCC <b>&gt;50–60% พบโดยบังเอิญ (incidental)</b> จาก US/CT ที่ทำด้วยเหตุอื่น ขณะยังเป็นก้อนเล็กไม่มีอาการ ทำให้ stage migration ไปทาง T1 · ผู้ป่วยที่มา triad ครบจึงต้องตรวจ staging เต็มที่ (CT ทรวงอก-ช่องท้อง ประเมิน thrombus ใน renal vein/IVC) ก่อนวางแผน · สไลด์หน้า 24 <b>"Classic triad ( TOO LATE TRIAD ) – Flank pain – Gross hematuria – Palpable abdominal mass"</b>',
 wrong={
  "A":"ตัวเลข 67% มาจากชีทรุ่นเก่าที่เขียนว่าผู้ป่วยมีอาการครบ 3 อย่างถึงสองในสาม — ข้อมูลปัจจุบันพบครบเพียง ~6–10% เพราะส่วนใหญ่ตรวจพบตั้งแต่ก้อนเล็กโดยบังเอิญ · ไม่มีสถานการณ์ใดที่ triad พบได้ในสองในสามของผู้ป่วย RCC เพราะแม้ยุคก่อนมี US/CT สัดส่วนที่มีครบ 3 อย่างก็ไม่เกินราวหนึ่งในห้า",
  "B":"เป็นความเข้าใจกลับด้าน — ก้อนที่จำกัดอยู่ในไตและรักษาหายได้ดีมักไม่มีอาการ ส่วน triad บ่งว่าก้อนใหญ่และมักลุกลามแล้ว · ไม่มีสถานการณ์ใดที่ triad บ่งว่าเป็นระยะต้น เพราะการคลำได้และเลือดออกในปัสสาวะต้องอาศัยก้อนใหญ่หรือทะลุ collecting system ภาพที่บ่งระยะต้นจริงคือก้อน ≤4 cm ที่พบบังเอิญโดยไม่มีอาการ",
  "C":"วิธีที่พบบ่อยที่สุดปัจจุบันคือ incidental imaging (&gt;50–60%) ไม่ใช่ triad ซึ่งพบน้อยกว่า 1 ใน 10 · ไม่มีสถานการณ์ใดที่ triad เป็นช่องทางตรวจพบหลักในยุคที่ US/CT แพร่หลาย เพราะก้อนส่วนใหญ่ถูกเห็นจากภาพถ่ายตั้งแต่ก่อนโตพอจะคลำได้หรือก่อนทะลุเข้าระบบทางเดินปัสสาวะ",
  "E":"ทั้ง triad ใช้แยก RCC ออกจาก UTUC ไม่ได้ — urothelial carcinoma ของกรวยไตก็มาด้วย gross hematuria ปวดสีข้างจาก clot colic และคลำก้อนได้จาก hydronephrosis · ไม่มีสถานการณ์ใดที่อาการทางคลินิกชุดนี้แยกสองโรคได้อย่างเชื่อถือได้ เพราะการแยกต้องอาศัย CT urography (filling defect ในกรวยไต) ร่วมกับ urine cytology และ ureteroscopy"},
 trap="ข้อหลอกคือตัวเลข 67% ที่ท่องจากชีทเก่า และความเชื่อว่า 'classic' = 'พบบ่อย' — ตัวแยกคือคำว่า too-late: triad บ่งก้อนใหญ่ระยะลุกลามและพบเพียงส่วนน้อย ส่วน RCC ยุคปัจจุบันส่วนใหญ่ incidental",
 summary=["Classic triad = flank pain + gross hematuria + palpable mass · พบครบ ~6–10% · บ่ง advanced disease (too-late triad)",
  "RCC ปัจจุบัน &gt;50–60% incidental จาก US/CT · ส่วนใหญ่เป็นก้อนเล็ก T1 ไม่มีอาการ",
  "Gross hematuria = ก้อนทะลุ collecting system · คลำได้ต้องก้อนใหญ่ (ลายมือสไลด์หน้า 24 'อย่างน้อย 15 cm ถึงคลำได้' ใช้ bimanual palpation)",
  "อาการอื่นที่ควรนึกถึง: constitutional (ไข้ น้ำหนักลด) · paraneoplastic ~20% · อาการจาก mets: bone pain, persistent cough",
  "เจอ triad → staging เต็ม: CT ทรวงอก-ช่องท้องฉีดสี ประเมิน renal vein/IVC thrombus และ nodes",
  "ชีทหน้า 3 เขียน 67% และเรียก Virchow's triad — ผิด/เก่า ห้ามใช้เป็นคำตอบ"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 24 เรียกชัดว่า TOO LATE TRIAD และ EAU Guidelines 2025 ระบุ triad พบ 6–10% สัมพันธ์กับ aggressive histology และ advanced disease · จุดที่ต้องระวัง: ชีทหน้า 3 (ฉบับเก่า) เขียน '67% ของผู้ป่วยมีอาการครบ 3 อย่าง' และเรียกว่า Virchow's triad ซึ่งทั้งตัวเลขและชื่อไม่ตรงกับปัจจุบัน (Virchow's triad คือปัจจัยการเกิดลิ่มเลือด) · ลายมือ '15 cm' เป็นตัวเลขจำง่ายจากผู้สอน ไม่ใช่เกณฑ์ใน guideline",
 mnemonic="<b>'Classic แต่ Late'</b> — triad ครบ = มาช้า ก้อนใหญ่ ไม่ใช่อาการที่พบบ่อย",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Diagnostic evaluation: symptoms; Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant Renal Tumors",
 variants=["ชายอายุ 55 ปีตรวจสุขภาพประจำปี US ช่องท้องพบก้อนไต 3 cm ไม่มีอาการ → รูปแบบการพบ RCC ที่บ่อยที่สุดในปัจจุบัน ส่งต่อ CT ฉีดสีเพื่อ characterize",
  "หญิงอายุ 60 ปีมี gross hematuria เป็นลิ่มยาว ๆ คล้ายไส้เดือนร่วมกับปวดบิดสีข้าง → clot colic จากเลือดออกในทางเดินปัสสาวะส่วนบน ต้องหาแหล่งเลือดด้วย CT urography",
  "ชายอายุ 68 ปีมี triad ครบร่วมกับน้ำหนักลด 8 kg → ก่อนผ่าตัดต้องตรวจ CT ทรวงอกเพื่อหา lung metastasis และประเมิน IVC เพราะ triad บ่งโรคลุกลาม"])

mk(Q, 42, [24, 's2'],
 stem="A 58-year-old man presents with a 2-month history of persistent dry cough and progressive right thigh pain. He denies hematuria and flank pain. Chest radiography shows multiple well-circumscribed round nodules in both lungs, and femoral radiography shows a purely lytic, expansile lesion in the proximal femur. Abdominal ultrasonography reveals a 7-cm solid mass in the left kidney. Which mechanism best explains his presenting symptoms?",
 opts=["Tumor secretion of parathyroid hormone-related peptide",
       "Hematogenous metastasis from a primary renal cell carcinoma",
       "Primary lung carcinoma with secondary deposits in the kidney and femur",
       "Primary osteosarcoma of the femur with pulmonary metastases",
       "Disseminated tuberculosis involving the lung, bone, and kidney"],
 interp="ชายวัยกลางคน ไอเรื้อรัง + ปวดต้นขา มี cannonball nodules ในปอดทั้งสองข้าง + lytic expansile lesion ที่ femur + ก้อน solid ที่ไต 7 cm โดยไม่มีอาการทางไต → ถามกลไกของอาการ ต้องรู้ว่า RCC มาด้วยอาการจาก metastasis ได้ก่อนอาการเฉพาะที่",
 why='RCC มีนิสัย<b>ลุกลามเข้าหลอดเลือดดำ</b> (renal vein → IVC) จึงแพร่ทาง<b>กระแสเลือด</b>ได้เร็ว ผู้ป่วยราว 1 ใน 5–1 ใน 4 มี <b>synchronous metastasis</b> ตั้งแต่วินิจฉัย และบางรายมาด้วยอาการจาก metastasis โดยไม่มีอาการทางไตเลย · ตำแหน่งที่พบบ่อย: <b>ปอด</b> (บ่อยสุด ~45–50% ของรายที่มี mets ภาพ <b>cannonball</b> nodules ขอบเรียบหลายก้อน → ไอเรื้อรัง ไอเป็นเลือด) · <b>กระดูก</b> (~30% เป็น <b>purely osteolytic, expansile</b> ไม่ค่อยมี sclerosis → ปวด กระดูกหักจากพยาธิสภาพ hypercalcemia และ bone scan อาจ false negative) · ต่อมน้ำเหลือง ตับ adrenal สมอง · ก้อน solid ขนาดใหญ่ที่ไตในคนอายุ &gt;50 ปีร่วมกับ lytic bone lesion + lung nodules จึงอธิบายได้ด้วยโรคเดียวคือ RCC ระยะแพร่กระจาย (cT2 M1) · ขั้นต่อไป: CT ทรวงอก-ช่องท้องฉีดสี ± MRI สมอง, biopsy ก้อนไตหรือ metastasis เพื่อยืนยัน histology ก่อน systemic therapy, ประเมิน IMDC risk · รอย lytic ที่ femur เสี่ยงหัก → ประเมินทาง orthopedics เพื่อ prophylactic fixation และ RT · สไลด์หน้า 24 <b>"Metastasis – Bone pain – Persistence cough"</b>',
 wrong={
  "A":"PTHrP เป็นกลไกของ hypercalcemia แบบ paraneoplastic ซึ่งให้อาการซึม ท้องผูก ปัสสาวะมาก ไม่ทำให้เกิด nodules ในปอดหรือรอย lytic เฉพาะที่ · จะถูกถ้า ผู้ป่วยก้อนไต 8 cm มาด้วยซึม ท้องผูก ปัสสาวะมาก Ca 13.5 mg/dL PTH ถูกกด และ CT ทั้งตัวไม่มี lesion ที่กระดูกเลย",
  "C":"Lung cancer แพร่ไปไตและกระดูกได้จริง (ชีทหน้า 2 ระบุมะเร็งทุติยภูมิของไตมักมาจากปอด) แต่ renal mets มักเล็ก หลายก้อน สองข้าง และปอดจะมีก้อนเด่นก้อนเดียว ไม่ใช่ nodules กลมเรียบกระจายทั้งสองข้าง · จะถูกถ้า ชายสูบบุหรี่ 60 pack-year มีก้อน spiculated 5 cm ที่ปอดขวาบน ร่วมกับก้อนเล็กหลายก้อนในไตทั้งสองข้างและรอยที่ femur",
  "D":"Osteosarcoma แพร่ไปปอดเป็นหลักจริง แต่พบในวัยรุ่น ตำแหน่ง metaphysis รอบเข่า ภาพเป็น mixed lytic-sclerotic มี sunburst/Codman triangle และไม่อธิบายก้อนไต 7 cm · จะถูกถ้า เด็กชายอายุ 15 ปีปวดเข่าตอนกลางคืน มีก้อนที่ distal femur ภาพ sunburst และ CT ปอดมี nodules ไตปกติ",
  "E":"วัณโรคแพร่กระจายมีได้ทั้งปอด กระดูก และไต แต่ภาพคือ miliary/cavity, Pott's spine และไตเป็น sterile pyuria กับ calyceal destruction ไม่ใช่ก้อน solid ขนาดใหญ่ · จะถูกถ้า ชายมีไข้ต่ำ ๆ เหงื่อออกกลางคืน CXR เป็น miliary pattern ปวดหลังจาก Pott's spine และปัสสาวะมี sterile pyuria"},
 trap="ติดกับว่าโรคไตต้องมีอาการทางไต (hematuria, flank pain) จึงไปนึกถึงมะเร็งปฐมภูมิที่ปอดหรือกระดูก — ตัวแยกคือก้อน solid ที่ไตขนาดใหญ่ + cannonball nodules + purely lytic expansile bone lesion = ลายเซ็นของ RCC แพร่ทางเลือด",
 summary=["RCC มาด้วยอาการจาก metastasis ได้โดยไม่มีอาการทางไต · synchronous mets ราว 1 ใน 5–1 ใน 4",
  "แพร่ทางเลือดเพราะชอบลุกลาม renal vein/IVC · ไม่แพร่ตามท่อไต (ชีทหน้า 2)",
  "ปอด = บ่อยสุด (cannonball nodules → persistent cough) · กระดูก = purely osteolytic expansile → bone pain, pathologic fracture",
  "Bone scan อาจพลาด lytic lesion ของ RCC → ใช้ CT/MRI/PET-CT เมื่อสงสัย",
  "Metastatic RCC: ยืนยัน histology (biopsy) + IMDC risk → first-line IO-based combination · cytoreductive nephrectomy เลือกเฉพาะราย",
  "Lytic lesion ในกระดูกรับน้ำหนัก → ประเมิน prophylactic fixation + RT + bone-targeted agent"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 24 ระบุอาการจาก metastasis คือ bone pain และ persistence cough ตรงกับผู้ป่วยในโจทย์ และชีทหน้า 2 อธิบายว่ามะเร็งลุกลามเข้าหลอดเลือดดำได้ง่าย · การรักษาในชีทเก่า (hormone, interferon) ล้าสมัยแล้ว — EAU 2025/NCCN 2026 ให้ IO-based combination (เช่น pembrolizumab + axitinib, nivolumab + cabozantinib) เป็น first-line และไม่ทำ cytoreductive nephrectomy ทันทีในกลุ่ม intermediate/poor risk ที่ต้องได้ systemic therapy (CARMENA)",
 mnemonic="<b>'RCC ไอ + ปวดกระดูก = ไปทางเลือด'</b> — ปอด cannonball · กระดูก lytic",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Metastatic disease; NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer 2026; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ชายอายุ 63 ปีมีอาการชักครั้งแรก MRI สมองพบก้อนหลายก้อนที่มีเลือดออก และ CT พบก้อนไตขวา 8 cm → brain metastasis จาก RCC รักษา lesion ในสมองด้วย SRS/ผ่าตัดก่อนเริ่ม systemic therapy",
  "หญิงอายุ 66 ปีกระดูกต้นแขนหักจากล้มเบา ๆ ภาพเป็น lytic expansile และพบก้อนไต → pathologic fracture จาก RCC ระวังเลือดออกมากขณะผ่าตัดยึดกระดูกเพราะรอยโรค hypervascular ควรพิจารณา preoperative embolization",
  "ชายอายุ 70 ปีมี RCC แพร่กระจายไปปอดหลายก้อน IMDC poor risk → เริ่ม IO-based combination therapy ก่อน ไม่ผ่าตัดไตทันที"])

save(Q, OUT)

mk(Q, 43, [25],
 stem="A 61-year-old woman with a 9-cm enhancing solid left renal mass on contrast-enhanced CT presents with constipation, polyuria, and lethargy. Serum calcium is 13.2 mg/dL with normal albumin, intact parathyroid hormone is suppressed, phosphate is low-normal, and creatinine is normal. CT of the chest, abdomen, and pelvis and whole-spine MRI show no osseous lesions. She takes no supplements. Which mechanism most likely explains her hypercalcemia?",
 opts=["Tumor secretion of parathyroid hormone-related peptide",
       "Ectopic tumor production of calcitriol",
       "Primary hyperparathyroidism from a coexisting parathyroid adenoma",
       "Excess calcium carbonate intake causing milk-alkali syndrome",
       "Osteolytic destruction by occult skeletal metastases"],
 interp="ก้อนไตขนาดใหญ่ + Ca 13.2 + PTH ถูกกด + ไม่มีรอยโรคกระดูกทั้ง CT และ MRI → hypercalcemia ที่ไม่ได้มาจาก PTH และไม่ได้มาจาก bone met → ถามกลไก ต้องรู้ humoral hypercalcemia of malignancy",
 why='Hypercalcemia พบใน RCC ราว <b>13–20%</b> มี 2 กลไกหลักตามสไลด์: (1) <b>humoral hypercalcemia of malignancy</b> — ก้อนหลั่ง <b>PTH-related peptide (PTHrP)</b> ซึ่งจับ PTH1 receptor เหมือน PTH → เพิ่ม osteoclastic bone resorption + เพิ่มการดูด Ca กลับที่ distal tubule + ขับฟอสเฟตทิ้ง แต่<b>ไม่กระตุ้น 1α-hydroxylase มาก</b> → แคลเซียมสูง ฟอสเฟตต่ำหรือต่ำค่อนปกติ และ <b>intact PTH ถูกกด</b> (negative feedback) · (2) <b>osteolytic bony metastasis</b> — ทำลายกระดูกเฉพาะที่ ต้องมีรอยโรคให้เห็น (bone scan อาจพลาด lytic lesion จึงใช้ CT/MRI) · ผู้ป่วยในโจทย์ CT ทั้งตัวและ MRI spine ไม่มีรอยโรค → กลไกที่เหลือคือ PTHrP ยืนยันได้ด้วยระดับ PTHrP สูง · การดูแล: <b>IV NSS</b> ให้ปัสสาวะออกดี → <b>bisphosphonate (zoledronic acid)</b> หรือ <b>denosumab</b> (ถ้าไตไม่ดี) ± calcitonin ระยะสั้น · <b>ตัดก้อน (nephrectomy) มักทำให้ Ca กลับปกติ</b> ถ้ากลับมาสูงอีกบ่งชี้ recurrence · สไลด์หน้า 25 <b>"Hypercalcemia – Parathyroid hormone-like peptides – Osteolytic bony metastasis"</b>',
 wrong={
  "B":"การสร้าง calcitriol (1,25-dihydroxyvitamin D) เองเป็นกลไกของ lymphoma และ granulomatous disease ไม่ใช่กลไกหลักของ RCC · จะถูกถ้า ผู้ป่วย diffuse large B-cell lymphoma ที่มีก้อนที่ไตทั้งสองข้าง Ca 12.8 PTH ถูกกด PTHrP ปกติ แต่ 1,25-dihydroxyvitamin D สูง",
  "C":"Primary hyperparathyroidism เป็นสาเหตุ hypercalcemia ที่พบบ่อยที่สุดในผู้ป่วยนอก แต่ต้องมี PTH สูงหรือปกติที่ไม่เหมาะสม ไม่ใช่ PTH ถูกกด · จะถูกถ้า ผู้ป่วยก้อนไตที่มี Ca 11.2 mg/dL PTH 145 pg/mL ฟอสเฟตต่ำ และ sestamibi scan พบ adenoma ที่ parathyroid ขวาล่าง",
  "D":"Milk-alkali syndrome เกิดจากกิน calcium carbonate ปริมาณมากจนมี hypercalcemia + metabolic alkalosis + AKI และ PTH ถูกกดได้เช่นกัน แต่ผู้ป่วยในโจทย์ไม่กินอาหารเสริม ไตปกติ · จะถูกถ้า หญิงกิน calcium carbonate วันละ 6 g รักษาโรคกระเพาะ มี HCO3 34 mEq/L creatinine สูงขึ้น และ PTH ต่ำ",
  "E":"Osteolytic bony metastasis เป็นอีกกลไกที่สไลด์ระบุไว้จริงและ RCC มักแพร่ไปกระดูกเป็นแบบ lytic แต่ต้องมีรอยโรคที่เห็นได้จากภาพ ซึ่ง CT ทั้งตัวและ MRI spine ของราย&#8203;นี้ไม่พบ · จะถูกถ้า ผู้ป่วย RCC มี Ca สูง PTH ถูกกด และ CT พบรอย lytic expansile หลายตำแหน่งที่ซี่โครงและกระดูกเชิงกราน"},
 trap="ท่องว่า RCC ชอบไปกระดูก จึงเลือก bone metastasis ทันที — ตัวแยกคือภาพ CT และ MRI ไม่มีรอยโรคกระดูกเลย Ca สูงร่วมกับ PTH ถูกกดโดยไม่มี lesion = humoral (PTHrP) ส่วน PTH สูง = primary hyperparathyroidism",
 summary=["RCC + Ca สูง + PTH ถูกกด + ไม่มี bone lesion = PTHrP (humoral hypercalcemia of malignancy)",
  "Hypercalcemia ใน RCC ~13–20% · 2 กลไกตามสไลด์: PTHrP กับ osteolytic bony metastasis",
  "PTHrP → bone resorption ↑ + Ca reabsorption ↑ + ฟอสเฟตต่ำ · intact PTH ต่ำ · 1,25-D ไม่สูง",
  "แยกสาเหตุ: PTH สูง = primary HPT · 1,25-D สูง = lymphoma/granuloma · มีรอย lytic = bone met",
  "รักษา: IV NSS → zoledronic acid หรือ denosumab ± calcitonin · nephrectomy มักแก้ Ca ได้",
  "Ca กลับสูงหลังผ่าตัด → สงสัย recurrence/metastasis"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 25 ระบุ 2 กลไก (parathyroid hormone-like peptides และ osteolytic bony metastasis) และโจทย์ตัดกลไกที่สองด้วย CT + MRI ไม่พบรอยโรค · ข้อควรระวังเชิงปฏิบัติ: bone scan ใน RCC มี false negative ได้เพราะรอยโรคเป็น lytic ล้วน ถ้ามีแค่ bone scan ปกติยังตัด bone met ไม่ได้เต็มที่ (EAU 2025 แนะนำ CT/MRI เมื่อมีอาการ) · ชีทไม่ได้แยกกลไกไว้ ระบุเพียงว่าอาจมีแคลเซียมในเลือดสูง",
 mnemonic="<b>'PTH ต่ำ Ca สูง ไม่มีรู = PTHrP'</b> · มีรูในกระดูก = lytic met",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Paraneoplastic syndromes; Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant Renal Tumors; Endocrine Society Clinical Practice Guideline: Treatment of Hypercalcemia of Malignancy in Adults (J Clin Endocrinol Metab 2023)",
 variants=["ชายมี RCC และ Ca 14 mg/dL ซึม creatinine 2.8 → IV NSS แล้วเลือก denosumab แทน zoledronic acid เพราะไตทำงานลดลง",
  "หญิงหลัง radical nephrectomy Ca กลับปกติ 6 เดือนต่อมา Ca สูงขึ้นอีก PTH ต่ำ → สงสัย recurrence/metastasis ของ RCC ต้อง restage ด้วย CT",
  "ชายมีก้อนไตและ Ca 12 mg/dL ร่วมกับ PTH สูง 160 pg/mL → hypercalcemia ไม่ได้มาจากก้อนไต ต้องหา parathyroid adenoma ร่วม"])

mk(Q, 44, [25],
 stem="A 55-year-old man with a large renal tumor develops new-onset hypertension. Which is NOT a recognized mechanism?",
 opts=["Increased renin production by the tumor",
       "Compression or encasement of the renal artery",
       "Arteriovenous fistula within the tumor",
       "Raised intracranial pressure from brain metastasis",
       "Catecholamine secretion by the tumor cells"],
 interp="ก้อนไตใหญ่ + ความดันสูงเกิดใหม่ → ถามแบบ NOT ว่ากลไกใดไม่ใช่สาเหตุ ต้องรู้ 4 กลไกของ hypertension ใน RCC ตามสไลด์ และรู้ว่า RCC ไม่ใช่เนื้องอก neuroendocrine",
 why='Hypertension พบใน RCC ราว <b>20–40%</b> กลไกที่ยอมรับมี 4 กลุ่ม: (1) <b>ก้อนสร้าง renin เอง</b> (หรือเพิ่ม renin จากเนื้อไตรอบก้อนที่ขาดเลือด) → angiotensin II ↑ หลอดเลือดหดตัว + aldosterone ↑ เก็บเกลือ · (2) <b>compression/encasement ของ renal artery</b> → เนื้อไตส่วนปลายขาดเลือดคล้าย renovascular hypertension (Goldblatt) → renin ↑ · (3) <b>AV fistula ภายในก้อน</b> ที่มีหลอดเลือดมาก → shunt เลือด เนื้อไตส่วนอื่นขาดเลือด + high-output state · (4) <b>ICP สูงจาก brain metastasis</b> → Cushing reflex · ส่วน <b>catecholamine</b> เป็นผลิตผลของ chromaffin cell ใน pheochromocytoma/paraganglioma ไม่ใช่ของ RCC ซึ่งมาจาก proximal tubule epithelium — แม้ใน <b>von Hippel-Lindau</b> จะพบ RCC และ pheochromocytoma ร่วมกันได้ แต่ catecholamine มาจากก้อนที่ adrenal ไม่ใช่จากเซลล์ RCC · ทางคลินิก: HT จาก renin มักดีขึ้นหลัง nephrectomy · ผู้ป่วยก้อนไตที่ HT แบบ paroxysmal ใจสั่น เหงื่อออก ต้องตรวจ plasma metanephrines ก่อนผ่าตัด · สไลด์หน้า 25 <b>"Hypertension – Increase renin production – Compression or encasement of renal artery – AV fistula within tumor – Increase intracranial pressure due to metastasis"</b>',
 wrong={
  "A":"ข้อความถูก: การสร้าง renin เพิ่มเป็นกลไกหลักของ hypertension แบบ paraneoplastic ใน RCC ทั้งจากเซลล์มะเร็งเองและจากเนื้อไตข้างเคียงที่ขาดเลือด ผลคือ angiotensin II และ aldosterone สูง plasma renin activity สูง และความดันมักดีขึ้นหลังตัดไต",
  "B":"ข้อความถูก: ก้อนที่กดหรือหุ้มรอบ renal artery ทำให้เลือดไปเลี้ยงเนื้อไตส่วนที่เหลือลดลง กลไกเดียวกับ renal artery stenosis คือ juxtaglomerular apparatus รับรู้ความดันต่ำแล้วหลั่ง renin เพิ่ม จึงเกิด renovascular hypertension",
  "C":"ข้อความถูก: RCC เป็นก้อนที่มีหลอดเลือดมาก อาจเกิด AV fistula ในก้อน ทำให้เลือดลัดผ่านโดยไม่ผ่าน capillary เนื้อไตส่วนอื่นขาดเลือดและหลั่ง renin รวมทั้งเพิ่ม cardiac output บางรายฟังได้ bruit ที่สีข้าง",
  "D":"ข้อความถูก: RCC แพร่ไปสมองได้ ก้อนในสมองทำให้ intracranial pressure สูง ร่างกายตอบสนองด้วย Cushing reflex คือความดันสูง หัวใจเต้นช้า หายใจผิดปกติ ร่วมกับปวดศีรษะ อาเจียน papilledema จึงนับเป็นกลไก HT ที่สไลด์ระบุไว้"},
 trap="ติดภาพ von Hippel-Lindau ที่มีทั้ง RCC และ pheochromocytoma จึงคิดว่า catecholamine มาจาก RCC — ตัวแยกคือเซลล์ต้นกำเนิด: RCC มาจาก tubular epithelium หลั่ง renin/EPO/PTHrP ส่วน catecholamine มาจาก chromaffin cell เท่านั้น",
 summary=["HT ใน RCC (~20–40%) มี 4 กลไกตามสไลด์: renin ↑ · compression/encasement renal artery · AV fistula ในก้อน · ICP ↑ จาก brain met",
  "Catecholamine ไม่ใช่ผลิตผลของ RCC — มาจาก pheochromocytoma/paraganglioma",
  "VHL: RCC + pheochromocytoma + hemangioblastoma ร่วมกันได้ → ก้อนไต + HT paroxysmal ให้ตรวจ plasma metanephrines ก่อนผ่าตัด",
  "Renin-mediated HT มักดีขึ้นหลัง nephrectomy",
  "Paraneoplastic ของ RCC โดยรวม ~20%: hypercalcemia · HT · polycythemia · Stauffer · constitutional",
  "Cushing reflex = ความดันสูง + หัวใจเต้นช้า + หายใจผิดปกติ → คิดถึง brain met"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 25 ระบุครบ 4 กลไก (renin, compression/encasement renal artery, AV fistula, ICP จาก metastasis) และ catecholamine ไม่ใช่ผลิตผลของ RCC ตาม Campbell-Walsh-Wein 13e · ข้อควรรู้เพิ่มคือ VHL ทำให้ RCC อยู่ร่วมกับ pheochromocytoma ได้ จึงต้องคัดกรอง metanephrines ก่อนผ่าตัดใน VHL ตาม EAU 2025 · ชีทไม่ได้กล่าวถึง hypertension ใน RCC",
 mnemonic="<b>'RAAI'</b> — Renin · Artery กด · AV fistula · ICP = 4 ทางของ HT ใน RCC",
 guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant Renal Tumors: paraneoplastic syndromes; EAU Guidelines on Renal Cell Carcinoma 2025 — Hereditary RCC (VHL)",
 variants=["ชายอายุ 32 ปีมี RCC หลายก้อนสองข้าง hemangioblastoma ที่ cerebellum และความดันสูงเป็นพัก ๆ ใจสั่น → VHL สงสัย pheochromocytoma ร่วม ตรวจ plasma metanephrines และให้ alpha-blocker ก่อนผ่าตัด",
  "ผู้ป่วยก้อนไตใหญ่ฟังได้ continuous bruit ที่สีข้าง ร่วมกับ HT และหัวใจล้มเหลวแบบ high-output → AV fistula ในก้อน",
  "หญิงมี RCC ความดัน 200/110 ปวดศีรษะ อาเจียน ชีพจร 50 ครั้ง/นาที → ICP สูงจาก brain metastasis ต้องทำ CT/MRI สมองด่วน"])

save(Q, OUT)

mk(Q, 45, [26, 's3'],
 stem="A 64-year-old man is referred for an elevated hematocrit found on routine testing. Hemoglobin is 19.4 g/dL and hematocrit is 58%; white blood cell and platelet counts are normal, and there is no splenomegaly. He is a lifelong nonsmoker, takes no medications, oxygen saturation on room air is 98%, and a sleep study is normal. Serum erythropoietin is elevated. Ultrasonography shows a 6-cm solid right renal mass. Which mechanism best explains his erythrocytosis?",
 opts=["Tumor production of erythropoietin",
       "Autonomous JAK2-driven marrow proliferation",
       "Hypoxemia-driven erythropoietin release from chronic lung disease",
       "Plasma volume contraction from chronic diuretic use",
       "Androgen-stimulated erythropoiesis from testosterone therapy"],
 interp="ชาย Hct 58% เฉพาะเม็ดเลือดแดง ไม่มีม้ามโต SpO2 ปกติ ไม่สูบบุหรี่ ไม่ใช้ยา + EPO สูง + ก้อนไต solid 6 cm → secondary erythrocytosis ที่ไม่ได้มาจาก hypoxia → ถามกลไก ต้องรู้ paraneoplastic polycythemia ของ RCC",
 why='Polycythemia/erythrocytosis พบใน RCC ราว <b>3–10%</b> กลไกคือ<b>ก้อนสร้าง erythropoietin (EPO) เพิ่ม</b> — clear cell RCC ส่วนใหญ่มี<b>การสูญเสีย VHL</b> ทำให้ <b>HIF (hypoxia-inducible factor)</b> ไม่ถูกทำลาย เซลล์จึงทำตัวเหมือนขาดออกซิเจนตลอดเวลา (pseudohypoxia) และกระตุ้นยีนเป้าหมายของ HIF คือ <b>EPO</b> และ VEGF (อธิบายว่าทำไมก้อน hypervascular) นอกจากนี้ก้อนที่กดเนื้อไตรอบ ๆ ให้ขาดเลือดก็เพิ่ม EPO จากเนื้อไตปกติได้ · หลักแยก erythrocytosis: <b>EPO ต่ำ</b> + WBC/platelet สูง ม้ามโต = <b>polycythemia vera</b> (JAK2 V617F) · <b>EPO สูง</b> = secondary → ตรวจ SpO2/ประวัติสูบบุหรี่/OSA ถ้าไม่มี hypoxia ต้องหา <b>ก้อนที่สร้าง EPO</b> (RCC, hepatocellular carcinoma, cerebellar hemangioblastoma, uterine leiomyoma) · การรักษาที่แก้ต้นเหตุคือ <b>nephrectomy</b> หลังผ่าตัด Hct มักลดลง และ Hct ที่กลับสูงอีกเป็นสัญญาณ recurrence · ก่อนผ่าตัด Hct สูงมากเพิ่มความหนืดและเสี่ยง thrombosis อาจทำ phlebotomy · สไลด์หน้า 26 <b>"Polycythemia – Increase production of erythropoietin"</b>',
 wrong={
  "B":"JAK2-driven proliferation คือ polycythemia vera ซึ่งเป็น primary marrow disorder EPO จะต่ำ และมักมี WBC/platelet สูง ม้ามโต คันหลังอาบน้ำ · จะถูกถ้า ชายอายุ 60 ปี Hct 60% platelet 650,000 ม้ามโต คันหลังอาบน้ำอุ่น EPO ต่ำ และตรวจพบ JAK2 V617F",
  "C":"Hypoxemia กระตุ้นไตปกติให้หลั่ง EPO เป็น secondary erythrocytosis ที่พบบ่อยที่สุด แต่ราย&#8203;นี้ SpO2 98% ไม่สูบบุหรี่และ sleep study ปกติ · จะถูกถ้า ชายสูบบุหรี่ 50 pack-year เป็น COPD SpO2 ขณะพัก 86% Hct 57% EPO สูง และไม่มีก้อนในช่องท้อง",
  "D":"Plasma volume ลดลงจากยาขับปัสสาวะทำให้ Hct สูงแบบ relative โดย red cell mass ปกติและ EPO ไม่สูง · จะถูกถ้า หญิงความดันสูงได้ hydrochlorothiazide ขนาดสูงมานาน Hct 54% red cell mass ปกติ EPO ปกติ และ Hct ลดลงหลังหยุดยาและให้น้ำเพียงพอ",
  "E":"Testosterone กระตุ้น erythropoiesis ได้จริงและเป็นสาเหตุ erythrocytosis ที่พบบ่อยในชายที่ใช้ฮอร์โมน แต่ราย&#8203;นี้ไม่ได้ใช้ยาใดเลย · จะถูกถ้า ชายอายุ 50 ปีฉีด testosterone enanthate ทุก 2 สัปดาห์มา 1 ปี Hct ขึ้นจาก 45% เป็น 56% โดยไม่มี hypoxia และไม่มีก้อน"},
 trap="เห็น Hct สูงแล้วนึกถึง polycythemia vera หรือ hypoxia จากปอดทันที — ตัวแยกคือ EPO: สูง = secondary และเมื่อ SpO2 ปกติ ไม่สูบบุหรี่ ไม่มี OSA ต้องหาก้อนที่สร้าง EPO ซึ่งก้อนไตตอบโจทย์",
 summary=["RCC + Hct สูง + EPO สูง + ไม่มี hypoxia = paraneoplastic erythrocytosis จาก EPO ↑",
  "กลไก: VHL loss → HIF สะสม (pseudohypoxia) → EPO ↑ และ VEGF ↑",
  "EPO ต่ำ + WBC/plt ↑ + ม้ามโต = polycythemia vera (JAK2) · EPO สูง = secondary",
  "Secondary ไม่มี hypoxia → หาก้อนสร้าง EPO: RCC · HCC · cerebellar hemangioblastoma · leiomyoma",
  "ภาวะตรงข้ามที่พบบ่อยกว่าใน RCC คือ anemia (~20–40%)",
  "Nephrectomy แก้ Hct ได้ · Hct กลับสูงหลังผ่าตัดบ่ง recurrence"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 26 ระบุ polycythemia จาก increase production of erythropoietin และชีทหน้า 3 เขียนว่า polycythaemia เกิดจาก erythropoietin ขับออกมาสูง ตรงกัน · ข้อควรรู้เพิ่ม: แม้สไลด์ยก polycythemia แต่ในทางปฏิบัติ RCC พบ anemia บ่อยกว่า erythrocytosis มาก (Campbell-Walsh-Wein 13e) และกลไก VHL-HIF เป็นฐานของยา HIF-2α inhibitor (belzutifan) ที่ใช้ใน VHL disease ปัจจุบัน",
 mnemonic="<b>'EPO สูง ไม่มี hypoxia → หาก้อน: ไต ตับ สมองน้อย มดลูก'</b>",
 guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant Renal Tumors: paraneoplastic syndromes; EAU Guidelines on Renal Cell Carcinoma 2025; WHO Classification of Haematolymphoid Tumours 5th ed. (2022) — polycythaemia vera criteria",
 variants=["ชายอายุ 45 ปี Hct 57% EPO สูง SpO2 ปกติ ไม่มีก้อนไต แต่มีเดินเซ MRI พบก้อน cystic ที่ cerebellum → hemangioblastoma สร้าง EPO นึกถึง VHL",
  "ผู้ป่วย RCC ที่ Hct กลับปกติหลังผ่าตัด 1 ปีต่อมา Hct สูงขึ้นอีกเป็น 56% → สงสัย recurrence ทำ CT restaging",
  "หญิงอายุ 40 ปี Hct 55% EPO สูง มีมดลูกโตจาก leiomyoma ขนาดใหญ่ → myomatous erythrocytosis หายหลัง hysterectomy"])

mk(Q, 46, [26],
 stem="A 59-year-old man has a 10-cm enhancing left renal mass on contrast-enhanced CT without venous tumor thrombus. He has low-grade fever and weight loss. The liver edge is palpable 3 cm below the costal margin. Laboratory studies show alkaline phosphatase 420 U/L, albumin 2.8 g/dL, prolonged prothrombin time, mildly elevated aminotransferases, and total bilirubin 0.8 mg/dL. Contrast-enhanced liver MRI shows diffuse hepatomegaly without focal lesions or biliary dilatation, and the hepatic veins are patent. Viral hepatitis serologies are negative. Chest CT and bone scan show no metastases. Which is the most appropriate interpretation?",
 opts=["Diffuse hepatic metastases that preclude nephrectomy in favor of systemic therapy",
       "Malignant biliary obstruction requiring drainage before any surgery",
       "Decompensated cirrhosis that contraindicates major surgery",
       "Hepatic venous outflow obstruction from a caval tumor thrombus",
       "Paraneoplastic hepatic dysfunction that does not preclude nephrectomy"],
 interp="ก้อนไต 10 cm + ไข้ น้ำหนักลด ตับโต ALP สูง albumin ต่ำ PT ยาว โดย MRI ไม่มี lesion ในตับ ไม่มีท่อน้ำดีขยาย hepatic veins เปิด → ถามการตีความผลตับ ต้องรู้ Stauffer syndrome และผลต่อการตัดสินใจผ่าตัด",
 why='<b>Stauffer syndrome</b> = <b>hepatic dysfunction แบบ paraneoplastic โดยไม่มี liver metastasis</b> พบใน RCC ราว <b>3–20%</b> ลักษณะ: <b>ALP สูง</b> (เด่นสุด) <b>PT ยาว</b> <b>hypoalbuminemia</b> α2-globulin สูง transaminase สูงเล็กน้อย bilirubin มักปกติ (non-icteric) ตับม้ามโต มักร่วมกับไข้ น้ำหนักลด · กลไกเชื่อว่าเกิดจาก<b>cytokine โดยเฉพาะ IL-6</b> ที่ก้อนหลั่ง ทำให้ตับอักเสบ sinusoid ขยาย และเปลี่ยนการสร้างโปรตีน · ก่อนสรุปต้อง<b>ตัดสาเหตุอื่นออกให้ครบ</b>: liver metastasis (MRI ไม่มี focal lesion), biliary obstruction (ไม่มีท่อขยาย bilirubin ปกติ), Budd-Chiari จาก tumor thrombus (hepatic veins เปิด ไม่มี thrombus), viral hepatitis · ประเด็นสำคัญเชิงตัดสินใจ: Stauffer <b>ไม่ใช่ข้อห้ามผ่าตัด</b> และไม่ได้บ่งว่าเป็น M1 → ทำ <b>radical nephrectomy</b> ได้ หลังผ่าตัดค่าตับกลับปกติในราว 60–70% · ถ้าค่าตับไม่กลับหรือกลับผิดปกติซ้ำ = บ่งชี้โรคเหลือค้างหรือ recurrence และพยากรณ์โรคไม่ดี · สไลด์หน้า 26 ลายมือใต้หัวข้อ Stauffer syndrome <b>"จาก abn. liver fn ไม่ใช่ liver met."</b>',
 wrong={
  "A":"Liver metastasis จาก RCC ต้องเห็นเป็น focal lesion ที่ enhance ใน arterial phase บน CT/MRI ส่วน MRI ราย&#8203;นี้ไม่มี lesion · จะถูกถ้า ผู้ป่วยก้อนไต 10 cm มีก้อนในตับหลายสิบก้อนสองกลีบ biopsy ยืนยัน clear cell RCC KPS 60 และ IMDC poor risk จึงเริ่ม systemic therapy ก่อน",
  "B":"Biliary obstruction จะมี bilirubin สูง ตัวเหลือง และท่อน้ำดีขยายบนภาพ ซึ่งราย&#8203;นี้ไม่มีเลย · จะถูกถ้า ผู้ป่วย RCC ที่ตัวเหลือง bilirubin 9 mg/dL MRCP พบ nodal mass ที่ porta hepatis กดท่อน้ำดีจนขยาย และต้องใส่ stent ระบายก่อนให้การรักษาอื่น",
  "C":"Cirrhosis ระยะ decompensated มี ascites encephalopathy varices ตับมักเล็กขอบขรุขระ ไม่ใช่ตับโตเรียบแบบนี้ และ serology/ภาพไม่สนับสนุน · จะถูกถ้า ผู้ป่วยตับแข็งจากแอลกอฮอล์ Child-Pugh C มีน้ำในท้องมาก สับสนจาก hepatic encephalopathy และพบก้อนไต 2.5 cm โดยบังเอิญ",
  "D":"Tumor thrombus ที่ขึ้นเหนือ hepatic veins (level III–IV) ทำให้เกิด Budd-Chiari ตับโต เจ็บ ascites และค่าตับผิดปกติได้จริง แต่ราย&#8203;นี้ไม่มี thrombus และ hepatic veins เปิด · จะถูกถ้า ผู้ป่วย RCC ขวามีท้องโตจาก ascites ตับโตกดเจ็บ และ MRI เห็น thrombus ใน IVC ขึ้นถึงระดับ hepatic veins"},
 trap="เห็นก้อนไตใหญ่ + ตับโต + ค่าตับผิดปกติ แล้วสรุปว่า liver metastasis ผ่าตัดไม่ได้ — ตัวแยกคือภาพตับไม่มี focal lesion ไม่มีท่อน้ำดีขยาย ไม่มี thrombus = Stauffer ซึ่งไม่ใช่ M1 และหายได้หลังตัดไต",
 summary=["RCC + ALP ↑ + albumin ↓ + PT ยาว + ตับโต โดยไม่มี liver met = Stauffer syndrome",
  "ไม่ใช่ข้อห้ามผ่าตัด ไม่ใช่ M1 → radical nephrectomy ได้ · ค่าตับกลับปกติราว 60–70%",
  "กลไกเชื่อว่าเป็น cytokine (IL-6) · bilirubin มักปกติ",
  "ก่อนสรุปต้องตัด: liver met (MRI) · biliary obstruction · Budd-Chiari จาก IVC thrombus · viral hepatitis",
  "ค่าตับไม่กลับหรือกลับผิดปกติซ้ำหลังผ่าตัด → residual/recurrent disease พยากรณ์ไม่ดี",
  "สไลด์หน้า 26: Stauffer = Elevated ALP + Hypoalbuminemia"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 26 ให้ Stauffer = elevated ALP + hypoalbuminemia และลายมือเน้นว่าเกิดจาก abnormal liver function ไม่ใช่ liver met ตรงกับ Campbell-Walsh-Wein 13e ที่ว่าหายได้หลัง nephrectomy · โจทย์ตั้งใจตัดทุกสาเหตุอื่นด้วยภาพ MRI ซึ่งในทางปฏิบัติจำเป็นจริง เพราะ Stauffer เป็น diagnosis of exclusion · ข้อปฏิบัติที่ต่อยอดจากสไลด์: ติดตาม ALP หลังผ่าตัดเป็นตัวบ่งชี้ recurrence ได้",
 mnemonic="<b>'Stauffer = Stuff จากก้อน ไม่ใช่ก้อนในตับ'</b> — ตัดไตแล้วตับดีขึ้น",
 guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant Renal Tumors: paraneoplastic syndromes; EAU Guidelines on Renal Cell Carcinoma 2025",
 variants=["ผู้ป่วย Stauffer syndrome หลัง radical nephrectomy 3 เดือน ALP กลับปกติ แต่ 1 ปีต่อมา ALP สูงขึ้นอีก → สงสัย recurrence ทำ CT restaging",
  "ผู้ป่วย RCC ที่ ALP สูงร่วมกับ GGT ปกติและปวดกระดูกหลายตำแหน่ง → ALP อาจมาจากกระดูก (bone met) ต้องแยกด้วย ALP isoenzyme/GGT และภาพกระดูก",
  "ผู้ป่วย RCC ตัวเหลือง bilirubin 6 mg/dL ไม่มี lesion ในตับ ไม่มีท่อขยาย → icteric variant ของ Stauffer ซึ่งพบน้อย ยังต้องตัดสาเหตุอื่นก่อนสรุป"])

save(Q, OUT)

mk(Q, 47, [27, 's3'],
 stem="A 56-year-old man has a new left varicocele persisting when supine and a left renal mass. Most likely mechanism?",
 opts=["Incompetent valves of the left internal spermatic vein",
       "Tumor thrombus occluding the left renal vein",
       "Left renal vein compression between the aorta and SMA",
       "Spontaneous thrombosis of the pampiniform plexus",
       "Retroperitoneal fibrosis encasing the left gonadal vein"],
 interp="ชายวัยกลางคน varicocele ซ้ายเพิ่งเกิด ไม่ยุบเมื่อนอน + ก้อนไตซ้าย → secondary varicocele ถามกลไก ต้องรู้ทางระบายของ left gonadal vein และ venous involvement ของ RCC",
 why='<b>Left gonadal (internal spermatic) vein</b> ระบายเข้า <b>left renal vein</b> ในมุมฉาก ส่วนข้างขวาเข้า IVC โดยตรง · RCC มีนิสัย<b>ลุกลามเป็น tumor thrombus</b> ใน renal vein (~10%) และ IVC (~4–10%) เมื่อ thrombus อุด left renal vein ตรงปากทางเข้าหรือเหนือปากทาง เลือดจาก pampiniform plexus ระบายไม่ได้ → <b>varicocele ซ้ายที่ไม่ยุบเมื่อนอนราบ (nonreducing)</b> เพราะการอุดเป็นแบบกลไก ไม่ได้ขึ้นกับแรงโน้มถ่วงเหมือน primary varicocele ที่เกิดจาก valve incompetence · <b>red flags ของ secondary varicocele</b>: เกิดใหม่ในคน &gt;40 ปี · ไม่ยุบเมื่อนอน · เป็นข้างขวาข้างเดียว · เกิดเร็ว → ต้องตรวจ US/CT ช่องท้องหาก้อน retroperitoneum/ไต · พบ thrombus แล้วต้อง CT/MRI ระบุระดับ (Mayo 0–IV) เพื่อวางแผน radical nephrectomy + thrombectomy · varicocele ข้างขวาเดี่ยว ๆ ก็ต้องนึกถึงการอุด IVC · สไลด์หน้า 27 <b>"Tumor thrombus in renal vein and IVC · Nonreducing varicocele, bilateral leg edema, pulmonary embolism"</b>',
 wrong={
  "A":"Valve incompetence = primary varicocele พบ ~15% ของชาย เกิดวัยรุ่น ข้างซ้าย ยุบเมื่อนอน โป่งเมื่อยืนหรือเบ่ง ไม่สัมพันธ์กับก้อนไต · จะถูกถ้า ชายอายุ 17 ปีคลำได้ bag of worms ที่ถุงอัณฑะซ้าย ยุบเมื่อนอนราบ โป่งเมื่อ Valsalva และ US ไตปกติ",
  "C":"Nutcracker phenomenon คือ left renal vein ถูกบีบระหว่าง aorta กับ superior mesenteric artery ทำให้ varicocele ซ้าย hematuria ปวดสีข้าง แต่พบในคนอายุน้อย ผอม และไม่มีก้อน · จะถูกถ้า ชายผอมอายุ 22 ปีมี microscopic hematuria ปวดสีข้างซ้ายและ varicocele ซ้าย Doppler/CT เห็น LRV ตีบใต้ SMA โดยไตปกติ",
  "D":"Thrombosis ของ pampiniform plexus เป็นภาวะเฉียบพลันพบน้อย ปวดอัณฑะทันที คลำ cord แข็งกดเจ็บ ไม่เกี่ยวกับก้อนไต · จะถูกถ้า ชายอายุ 35 ปีที่เคยมี varicocele ซ้าย ปวดถุงอัณฑะซ้ายทันทีหลังยกของหนัก คลำได้เส้นแข็งกดเจ็บ และ Doppler ไม่มี flow ในเส้นเลือดขอด",
  "E":"Retroperitoneal fibrosis หุ้มโครงสร้าง retroperitoneum (ureters, IVC, gonadal vessels) ทำให้เกิด secondary varicocele ได้ แต่ไม่อธิบายก้อนไต · จะถูกถ้า ชายอายุ 58 ปีปวดหลังตื้อ ๆ ESR สูง IgG4 สูง CT เห็นแผ่นเนื้อเยื่อหุ้มรอบ aorta และ ureter ทั้งสองข้าง ร่วมกับ varicocele ซ้ายที่ไม่ยุบ"},
 trap="เห็น varicocele ซ้ายแล้วตอบ valve incompetence ตามความถี่ — ตัวแยกคือ 3 red flags: อายุมาก เกิดใหม่ ไม่ยุบเมื่อนอน และก้อนไตข้างเดียวกัน = การอุดทางระบายเชิงกลไกจาก tumor thrombus ใน left renal vein",
 summary=["Varicocele ซ้ายเกิดใหม่ ไม่ยุบเมื่อนอน + ก้อนไตซ้าย = tumor thrombus อุด left renal vein",
  "Left gonadal vein → left renal vein · right gonadal vein → IVC โดยตรง",
  "RCC tumor thrombus: renal vein ~10% · IVC ~4–10%",
  "Red flags ของ secondary varicocele: อายุ &gt;40 ปี เกิดใหม่ · ไม่ยุบเมื่อนอน · ข้างขวาเดี่ยว → หาก้อน retroperitoneum",
  "พบ thrombus → CT/MRI บอกระดับ (Mayo 0–IV) ก่อน radical nephrectomy + thrombectomy",
  "ชีทหน้า 3: ลิ่มมะเร็งจากไตอุดหลอดเลือดดำของอัณฑะ ทำให้เส้นเลือดขอดอัณฑะข้างซ้าย"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 27 ระบุ nonreducing varicocele เป็นผลของ tumor thrombus ใน renal vein และชีทหน้า 3 เขียนตรงกันว่าลิ่มมะเร็งจากไตทำให้เส้นเลือดขอดของอัณฑะข้างซ้าย · varicocele พบไม่บ่อยใน RCC แต่เป็นอาการที่ EAU Guidelines 2025 ระบุเป็น physical finding ที่ควรนำไปสู่การตรวจทางรังสี",
 mnemonic="<b>'ซ้ายไม่ยุบ = ไตซ้ายอุด'</b> · ขวาข้างเดียว = IVC อุด",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Physical examination; Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant Renal Tumors; EAU Guidelines on Sexual and Reproductive Health 2025 — Varicocele",
 variants=["ชายอายุ 60 ปีมี varicocele ขวาข้างเดียวเพิ่งเกิด ไม่ยุบเมื่อนอน → นึกถึงการอุด IVC หรือก้อน retroperitoneum ข้างขวา ทำ CT ช่องท้อง",
  "ชายอายุ 50 ปี varicocele ซ้ายเกิดใหม่ US ไตปกติ แต่ CT พบ lymph node โตใหญ่ที่ para-aortic → retroperitoneal nodes กด gonadal vein หาต้นตอเช่น testicular tumor หรือ lymphoma",
  "หลัง radical nephrectomy ซ้ายพร้อมเอา thrombus ออก varicocele ซ้ายยุบลงเอง → ยืนยันว่าเกิดจากการอุดทางระบาย"])

mk(Q, 48, [27, 28, 's2', 's3'],
 stem="A 63-year-old man presents with 3 weeks of progressive bilateral leg swelling and dilated superficial veins over the abdominal wall. He has intermittent right flank discomfort. Examination shows pitting edema to both thighs. Serum albumin is 3.9 g/dL, urine dipstick is negative for protein, and echocardiography shows normal ventricular function. Ultrasonography reveals a 9-cm solid right renal mass with echogenic material within the inferior vena cava. Which is the most appropriate next investigation to plan management?",
 opts=["Duplex ultrasonography of both lower-limb deep veins",
       "Percutaneous core biopsy of the renal mass",
       "Radionuclide bone scan for skeletal staging",
       "Twenty-four-hour urine protein to exclude nephrotic syndrome",
       "Multiphase contrast-enhanced CT of the chest and abdomen"],
 interp="ขาบวมสองข้าง + หลอดเลือดดำผนังท้องโป่ง (collateral) โดยตัดหัวใจ ไต และ albumin ต่ำออก + ก้อนไตขวา 9 cm มีเงาใน IVC → IVC obstruction จาก tumor thrombus ถามการตรวจถัดไปเพื่อวางแผน ต้องรู้ว่าภาพต้องบอก stage และระดับยอด thrombus",
 why='ขาบวม<b>ทั้งสองข้าง</b> + <b>collateral veins ผนังหน้าท้อง</b> = <b>IVC obstruction</b> ส่วนต้นเหตุในโจทย์คือ <b>RCC tumor thrombus</b> ที่ลามจาก renal vein เข้า IVC (เกิดใน ~4–10% ของ RCC ข้างขวาเกิดบ่อยกว่าเพราะ renal vein สั้น) · การตรวจที่ต้องได้ก่อนวางแผนผ่าตัด = <b>CT ฉีดสีหลาย phase ของช่องท้อง + ทรวงอก</b> เพื่อ (1) ยืนยันก้อนและ stage (thrombus ใน IVC ใต้กระบังลม = <b>cT3b</b>, เหนือกระบังลมหรือผนัง IVC ถูกลุกลาม = <b>cT3c</b>) (2) บอก<b>ระดับยอด thrombus</b> ตาม <b>Mayo level 0–IV</b> (0 renal vein · I ≤2 cm เหนือ renal vein · II ใต้ hepatic veins · III ระดับ hepatic veins ใต้กระบังลม · IV เหนือกระบังลม/เข้า right atrium) ซึ่งกำหนดเทคนิคผ่าตัด (liver mobilization, bypass) (3) หา lung metastasis และ nodes · <b>MRI</b> เป็นทางเลือกเมื่อ CT ไม่ชัดเรื่องยอด thrombus หรือแพ้สารทึบรังสี และช่วยแยก tumor thrombus กับ bland thrombus · TEE ใช้ระหว่างผ่าตัดใน level III–IV · ภาพต้องทำใกล้วันผ่าตัด เพราะ thrombus ขยายได้ · สไลด์หน้า 28 <b>"CT scan with contrast ---- most important test"</b>',
 wrong={
  "A":"Duplex US ของ deep veins ขาใช้หา DVT ซึ่งมักบวมข้างเดียว และไม่ช่วยบอก stage หรือยอด thrombus ใน IVC ที่ต้องใช้วางแผนผ่าตัด · จะถูกถ้า ผู้ป่วยหลังผ่าตัดสะโพก 5 วัน น่องซ้ายบวมแดงกดเจ็บ ขาขวาปกติ และไม่มีก้อนในช่องท้อง",
  "B":"Biopsy ก้อนไตไม่จำเป็นในผู้ป่วยที่ภาพชัดว่าเป็น RCC และจะผ่าตัดอยู่แล้ว และไม่ได้ช่วยวางแผนเรื่องระดับ thrombus · จะถูกถ้า ผู้ป่วยก้อนไต 2.5 cm อายุ 80 ปี โรคร่วมหลายโรค ที่วางแผนทำ percutaneous ablation และต้องการ histology ก่อนทำลายก้อน",
  "C":"Bone scan ไม่ทำเป็น routine ใน RCC ทำเฉพาะเมื่อมีอาการหรือผลเลือดชี้ (ปวดกระดูก ALP สูง) และไม่ช่วยประเมิน thrombus · จะถูกถ้า ผู้ป่วย RCC ที่ตรวจ CT แล้ว มาด้วยปวดหลังส่วนล่างกลางคืนและ ALP สูงโดย GGT ปกติ ต้องการหารอยโรคกระดูก",
  "D":"การหา nephrotic syndrome เป็นการตรวจสาเหตุขาบวมจาก albumin ต่ำ แต่ราย&#8203;นี้ albumin ปกติและ dipstick ไม่มีโปรตีน · จะถูกถ้า ผู้ป่วยบวมทั้งตัวรอบตา albumin 1.9 g/dL dipstick protein 4+ cholesterol สูง และ US ไตไม่มีก้อน"},
 trap="เห็นขาบวมแล้วไปหาสาเหตุขาบวมทั่วไป (DVT, nephrotic) หรือรีบ biopsy — ตัวแยกคือ collateral veins + echogenic material ใน IVC + ก้อนไต = IVC tumor thrombus สิ่งที่ต้องการคือ staging และระดับยอด thrombus ด้วย CT ฉีดสี",
 summary=["ขาบวม 2 ข้าง + collateral ผนังท้อง + ก้อนไต = IVC obstruction จาก tumor thrombus",
  "Next: multiphase contrast CT ช่องท้อง + ทรวงอก (most important test) · MRI ถ้า CT ไม่ชัดหรือแพ้สี",
  "TNM: IVC ใต้กระบังลม = T3b · เหนือกระบังลม/ลุกลามผนัง IVC = T3c",
  "Mayo level 0–IV กำหนดแผนผ่าตัด (III–IV อาจต้อง liver mobilization, bypass, TEE)",
  "ภาพควรทำใกล้วันผ่าตัด เพราะ thrombus โตได้",
  "รักษา: radical nephrectomy + IVC thrombectomy ใน M0 · ไม่ biopsy/bone scan เป็น routine"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 28 ให้ CT with contrast เป็น most important test และสไลด์หน้า 27 ระบุ bilateral leg edema จาก tumor thrombus (ลายมือ IVC obstruction) · ชีทหน้า 3 เน้นว่า MRI แสดงลิ่มมะเร็งใน renal vein/vena cava ได้ดีโดยไม่ต้องฉีดสี ซึ่งปัจจุบัน EAU 2025 ยังใช้ MRI เป็นทางเลือกเมื่อ CT ไม่ชัด ไม่ใช่การตรวจแรก · การบอกระดับ thrombus ปัจจุบันใช้ TNM 8th (T3b/T3c) ร่วมกับ Mayo level",
 mnemonic="<b>'ขาบวม 2 ข้าง + ก้อนไต = ดู IVC ด้วย CT แล้วนับ Mayo 0–IV'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Diagnostic evaluation and venous tumour thrombus; NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer 2026; Blute ML et al. Mayo classification of IVC tumour thrombus (BJU Int 2004)",
 variants=["ผู้ป่วย RCC มี IVC thrombus ที่ CT ไม่ชัดว่ายอดอยู่ใต้หรือเหนือ hepatic veins → MRI เพื่อระบุยอด thrombus ก่อนวางแผนผ่าตัด",
  "ผู้ป่วย RCC มี thrombus ขึ้นถึง right atrium (Mayo IV) → ผ่าตัดร่วมกับ cardiothoracic team ใช้ cardiopulmonary bypass และ TEE ระหว่างผ่าตัด",
  "ผู้ป่วย IVC thrombus ภาพ CT ทำไว้ 2 เดือนก่อนผ่าตัด → ทำภาพซ้ำใกล้วันผ่าตัดเพราะยอด thrombus อาจขึ้นสูงกว่าเดิม"])

save(Q, OUT)

mk(Q, 49, [27, 's2'],
 stem="A 60-year-old man with a renal mass and caval tumor thrombus needs nephrectomy. Which intraoperative event is most dangerous?",
 opts=["Hypercalcemic crisis triggered by tumor handling",
       "Catecholamine surge causing a hypertensive crisis",
       "Acute adrenal insufficiency after ipsilateral adrenalectomy",
       "Tumor thrombus embolization to the pulmonary artery",
       "Tumor lysis syndrome from intraoperative tumor handling"],
 interp="ก้อนไต + tumor thrombus ใน IVC กำลังจะผ่าตัด → ถามเหตุการณ์ระหว่างผ่าตัดที่อันตรายที่สุด ต้องรู้ว่า thrombus หลุดไปปอดได้ และหลักผ่าตัดที่ป้องกัน",
 why='Tumor thrombus ใน IVC เป็นก้อนมะเร็งที่ยื่นลอยในกระแสเลือด ยึดกับไตเพียงปลายเดียว เมื่อ<b>จับหรือพลิกไต/IVC</b> ระหว่าง mobilization ส่วนยอดอาจ<b>หลุด (embolize)</b> ไปอุด <b>pulmonary artery</b> → หัวใจห้องขวาล้มเหลวเฉียบพลัน ความดันตก หัวใจหยุดเต้นบนโต๊ะ อัตราตายสูงมาก (intraoperative tumor embolism) · หลักป้องกัน: (1) <b>early vascular control</b> — ผูก <b>renal artery ก่อน</b> เพื่อลดเลือดไปเลี้ยงก้อน ลด engorgement ของ collateral และ thrombus อาจหดลง (2) <b>no-touch</b> — หลีกเลี่ยงการจับไตแรง ๆ ก่อนคุม IVC (3) <b>ควบคุม IVC เหนือยอด thrombus</b> ก่อน แล้วคุม IVC ใต้ thrombus และ contralateral renal vein (sequential clamping) ก่อนเปิด cavotomy (4) ใช้ <b>TEE ระหว่างผ่าตัด</b> ใน level สูงเพื่อเฝ้าดูยอด thrombus และตรวจจับ embolus · ก่อนผ่าตัดอาจพิจารณา IVC filter ในบางกรณีที่มี bland thrombus ร่วม แต่ไม่ใช่ routine · ถ้าเกิด embolism อาจต้อง cardiopulmonary bypass ทำ pulmonary embolectomy · สไลด์หน้า 27 ลายมือเหนือ pulmonary embolism <b>"หลุดไปปอด"</b>',
 wrong={
  "A":"Hypercalcemia จาก PTHrP หรือ bone met ค่อย ๆ เกิดเป็นวันถึงสัปดาห์ ไม่ได้พุ่งขึ้นจากการจับก้อน · ไม่มีสถานการณ์ใดที่การจับก้อนระหว่างผ่าตัดกระตุ้น hypercalcemic crisis เฉียบพลัน เพราะ PTHrP ต้องอาศัยเวลาในการเพิ่ม bone resorption ภาวะแคลเซียมเฉียบพลันที่ใกล้เคียงคือ hypocalcemia จาก hungry bone หลัง parathyroidectomy",
  "B":"Catecholamine surge เกิดเมื่อจับ pheochromocytoma ระหว่างผ่าตัด ไม่ใช่ RCC เพราะ RCC ไม่หลั่ง catecholamine · จะถูกถ้า ชายอายุ 30 ปีที่เป็น VHL มีก้อน adrenal ขวา plasma metanephrines สูง 5 เท่า และกำลังผ่าตัด adrenalectomy",
  "C":"การตัด adrenal ข้างเดียวในคนที่ adrenal อีกข้างปกติไม่ทำให้เกิด adrenal insufficiency และปัจจุบันไม่ตัด adrenal เป็น routine ใน radical nephrectomy ถ้าภาพปกติ · จะถูกถ้า ผู้ป่วยที่เคยตัด adrenal ซ้ายไปแล้ว กำลังผ่าตัด radical nephrectomy ขวาพร้อม ipsilateral adrenalectomy เพราะก้อนลุกลาม adrenal",
  "E":"Tumor lysis syndrome เกิดหลังเริ่มเคมีบำบัดในมะเร็งที่โตเร็วมาก เช่น Burkitt lymphoma หรือ ALL ใน 12–72 ชั่วโมง ไม่ได้เกิดจากการจับ solid tumor ที่โตช้าอย่าง RCC ระหว่างผ่าตัด · ไม่มีสถานการณ์ใดที่ TLS เป็นเหตุการณ์ระหว่างผ่าตัดที่อันตรายที่สุด เพราะต้องอาศัยการแตกของเซลล์จำนวนมหาศาลจากยาเป็นชั่วโมงถึงวัน"},
 trap="นึกถึงภาวะ endocrine ที่เคยท่องคู่กับ RCC (Ca สูง, catecholamine ใน VHL) — ตัวแยกคือคำว่า tumor thrombus ใน IVC: สิ่งที่ลอยในหลอดเลือดดำใหญ่และจับแล้วหลุดได้ คือแหล่งของ pulmonary embolism",
 summary=["IVC tumor thrombus + ผ่าตัด → อันตรายสุด = thrombus หลุดไปอุด pulmonary artery (tumor embolism)",
  "Early vascular control: ผูก renal artery ก่อน renal vein · no-touch ก่อนคุม IVC",
  "คุม IVC เหนือยอด thrombus → ใต้ thrombus → contralateral renal vein ก่อน cavotomy",
  "TEE ระหว่างผ่าตัดใน level III–IV · level IV อาจต้อง cardiopulmonary bypass",
  "PE จาก tumor thrombus เกิดได้ทั้งก่อนผ่าตัดและระหว่างผ่าตัด (ชีทหน้า 2: ลิ่มมะเร็งเข้า IVC ถึง right atrium)",
  "M0 + IVC thrombus → radical nephrectomy + thrombectomy ให้โอกาสหายได้"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 27 ระบุ pulmonary embolism เป็นผลของ tumor thrombus และลายมือเขียนว่าหลุดไปปอด ภาพผ่าตัดในหน้าเดียวกันแสดงการเกี่ยว left renal artery ก่อน (early vascular control) · ชีทหน้า 2 บรรยายลิ่มมะเร็งเข้า IVC ถึง right atrium ตรงกัน · ในความเป็นจริงเลือดออกมากก็เป็นความเสี่ยงสำคัญของ caval thrombectomy แต่ในตัวเลือกที่ให้มา tumor embolism คือเหตุการณ์ที่เฉพาะและร้ายแรงที่สุด (EAU 2025, Campbell-Walsh-Wein 13e)",
 mnemonic="<b>'Artery ก่อน Vein · คุมเหนือ thrombus ก่อนจับ'</b> — กันลิ่มหลุดไปปอด",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Management of venous tumour thrombus; Campbell-Walsh-Wein Urology 13th ed. (2025) — Open Surgery of the Kidney: IVC thrombectomy; NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer 2026",
 variants=["ระหว่าง radical nephrectomy ที่มี IVC thrombus ความดันตกทันที SpO2 ลด TEE เห็นหัวใจห้องขวาโป่งและยอด thrombus หายไป → intraoperative tumor embolism ต้องเตรียม cardiopulmonary bypass ทำ pulmonary embolectomy",
  "ผู้ป่วย RCC มี thrombus ใน renal vein ขวาที่ยื่นเข้า IVC 1 cm (Mayo I) → milk thrombus กลับเข้า renal vein แล้วใช้ Satinsky clamp ที่ IVC รอบปากทาง ไม่ต้องใช้ bypass",
  "ผู้ป่วย RCC รอผ่าตัดมีหอบเหนื่อยเฉียบพลัน CT pulmonary angiogram พบ filling defect ใน pulmonary artery → สงสัย tumor embolism ก่อนผ่าตัด"])

mk(Q, 50, [28, 29],
 stem="A 57-year-old woman undergoes CT for evaluation of gallstones, which incidentally shows a 4.5-cm solid right renal mass. On the unenhanced phase, the mass measures 35 HU throughout, with no region of negative attenuation. On the nephrographic phase, it measures 75 HU. There are no calcifications or cystic components. Which is the most appropriate interpretation?",
 opts=["Hyperdense benign cyst because unenhanced attenuation exceeds 20 HU",
       "Classic angiomyolipoma that can be managed by surveillance",
       "Pseudoenhancement artifact that needs no further evaluation",
       "Enhancing solid mass presumed malignant until proven otherwise",
       "Renal abscess requiring percutaneous drainage first"],
 interp="ก้อนไต solid 4.5 cm พบบังเอิญ unenhanced 35 HU → หลังฉีดสี 75 HU (เพิ่ม 40 HU) ไม่มีไขมัน → ถามการตีความ ต้องใช้เกณฑ์ enhancement &gt;15 HU และข้อยกเว้นเรื่องไขมัน",
 why='หลักการ: เทียบความทึบของก้อน<b>ก่อนและหลังฉีดสี</b>ในตำแหน่งเดียวกัน · ก้อนนี้ <b>35 → 75 HU = เพิ่ม 40 HU</b> ซึ่งเกินเกณฑ์ <b>&gt;15 HU</b> ตามสไลด์ (Bosniak 2019 ใช้ <b>≥20 HU = enhancement ชัดเจน</b> · 10–19 HU = ไม่แน่นอน · &lt;10 HU = ไม่ enhance) → <b>solid enhancing renal mass = ถือเป็น RCC จนกว่าจะพิสูจน์ได้ว่าไม่ใช่</b> · ข้อยกเว้นสำคัญคือมี<b>ไขมันมหภาค (≤ −10 ถึง −20 HU)</b> ในก้อน = angiomyolipoma ซึ่งก้อนนี้ไม่มีบริเวณ negative attenuation · ข้อจำกัด: CT แยก RCC ออกจาก <b>oncocytoma</b> หรือ <b>fat-poor AML</b> ไม่ได้แน่นอน จึงใช้คำว่า presumed malignant · ขั้นต่อไป: staging CT ทรวงอก, ประเมิน R.E.N.A.L. nephrometry · ก้อน 4.5 cm = <b>cT1b</b> → <b>partial nephrectomy</b> ถ้าทำได้ทางเทคนิค (radical ถ้าไม่ได้) · renal mass biopsy ทำได้ปลอดภัยเมื่อผลจะเปลี่ยนการรักษา เช่น ก่อน ablation หรือ surveillance · สไลด์หน้า 28 <b>"Any renal mass that enhanced with contrast &gt; 15 HU should be considered RCC until prove otherwise"</b>',
 wrong={
  "A":"Hyperdense cyst มี unenhanced attenuation สูงได้จริง แต่ต้อง<b>ไม่ enhance</b> หลังฉีดสี ค่า &gt;20 HU ก่อนฉีดอย่างเดียวไม่ได้บอกว่าเป็นถุงน้ำ · จะถูกถ้า ผู้ป่วยมีก้อนไต 2 cm ขอบเรียบ homogeneous unenhanced 75 HU และหลังฉีดเป็น 78 HU (เปลี่ยน &lt;10 HU) ซึ่ง Bosniak 2019 จัดเป็น II benign",
  "B":"Classic AML ต้องมีไขมันมหภาคในก้อน (ค่าติดลบ เช่น −30 ถึง −100 HU) ซึ่งเป็นข้อยกเว้นของกฎ 15 HU แต่ก้อนนี้ไม่มีบริเวณติดลบ · จะถูกถ้า หญิงอายุ 45 ปีมีก้อนไต 2.5 cm ไม่มีอาการ CT unenhanced พบบริเวณ −50 HU ชัดเจนในก้อน",
  "C":"Pseudoenhancement คือค่าเพิ่มปลอม 10–20 HU ในถุงน้ำเล็กที่ฝังในเนื้อไตซึ่ง enhance แรงรอบ ๆ ไม่ใช่เพิ่ม 40 HU ในก้อน solid 4.5 cm · จะถูกถ้า ผู้ป่วยมีถุงน้ำ 1 cm ฝังในเนื้อไต unenhanced 5 HU เพิ่มเป็น 17 HU และ US ยืนยันเป็น simple cyst anechoic",
  "E":"Renal abscess มีไข้ ปวด WBC สูง pyuria และภาพเป็นก้อนที่มี rim enhance รอบ<b>ของเหลวตรงกลางที่ไม่ enhance</b> ไม่ใช่ก้อน solid enhance ทั้งก้อนแบบนี้ · จะถูกถ้า หญิงเบาหวานไข้สูงหนาวสั่น 5 วัน pyuria CT พบ collection 5 cm ที่มี rim enhancement และไม่ตอบสนองต่อ antibiotic"},
 trap="เห็น unenhanced 35 HU สูงกว่าน้ำแล้วคิดว่าเป็น hyperdense cyst หรือเห็นก้อน enhance แรงแล้วนึกถึง AML — ตัวแยกคือ Δ ก่อน-หลังฉีด (40 HU &gt;15) และการไม่มีไขมัน → solid enhancing = RCC จนกว่าพิสูจน์",
 summary=["ก้อนไต enhance &gt;15 HU (สไลด์) = RCC จนกว่าพิสูจน์ · Bosniak 2019: ≥20 HU ชัดเจน · 10–19 ไม่แน่นอน",
  "วัด Δ = HU หลังฉีด − HU ก่อนฉีด ในตำแหน่งเดียวกัน · ก้อนนี้ Δ 40 HU",
  "ข้อยกเว้น: มีไขมันมหภาค (ค่าติดลบ) = AML (ลายมือสไลด์หน้า 28)",
  "CT แยก RCC จาก oncocytoma/fat-poor AML ไม่ได้ → presumed malignant",
  "CT with contrast = most important test · MRI = alternative (แพ้สี, ไตไม่ดี)",
  "4.5 cm = cT1b → partial nephrectomy ถ้าทำได้ · biopsy เมื่อผลเปลี่ยนการรักษา"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 28 ให้เกณฑ์ &gt;15 HU และลายมือยกเว้นก้อนที่มี fat component ส่วนสไลด์หน้า 29 แสดงก้อนไตที่ enhance ชัดหลังฉีดสี · เกณฑ์ปัจจุบันของ Bosniak 2019 และ AUA Renal Mass Guideline 2021 ใช้ ≥20 HU เป็น unequivocal enhancement และ 10–19 HU เป็นช่วงไม่แน่นอน ก้อนในโจทย์ (Δ 40 HU) ผ่านทุกเกณฑ์จึงไม่ขัดกัน · คำว่า RCC จนกว่าพิสูจน์ไม่ได้แปลว่าต้อง radical nephrectomy เสมอ — EAU 2025 ให้ partial nephrectomy ใน T1",
 mnemonic="<b>'ฉีดแล้วขึ้นเกิน 15 = มะเร็งไว้ก่อน · ติดลบ = ไขมัน = AML'</b>",
 guide="Silverman SG et al. Bosniak Classification of Cystic Renal Masses, Version 2019 (Radiology 2019); AUA Guideline: Renal Mass and Localized Renal Cancer (2021); EAU Guidelines on Renal Cell Carcinoma 2025",
 variants=["ก้อนไต 3 cm unenhanced 30 HU หลังฉีด 42 HU (Δ 12 HU) → equivocal enhancement ทำ MRI ฉีด gadolinium ด้วย subtraction เพื่อตัดสิน",
  "ผู้ป่วยไตเสื่อม eGFR 25 พบก้อนไต solid จาก US → ใช้ MRI แทน CT ฉีดสีไอโอดีนเพื่อ characterize",
  "ก้อนไต 5 cm enhance ชัด มี central stellate scar บน CT → ยังแยก oncocytoma กับ RCC ไม่ได้ ถือเป็น RCC ไว้ก่อน พิจารณา biopsy หรือ partial nephrectomy"])

save(Q, OUT)

# ===== แก้หลังตรวจอิสระ + ตัดความยาว (ผู้ตรวจอิสระ 8 ธ.ค. 2026 · ทับค่าหลัง mk · รันซ้ำได้) =====
# ค้นยืนยันตัวเลข: hypercalcemia ~10–20% (PMC8021432) · polycythemia ~1–8% (PMC8021432) · Stauffer 3–20% (รายงานต่างกัน 3–6% ถึง 10–15%)
# HT 20–40% และค่าตับกลับปกติ 60–70% ยืนยันจากแหล่งที่ค้นไม่ได้ → เขียนเป็นหลักการ
def _S(n, k, v):
    if k.startswith('w') and len(k) == 2: Q[str(n)]['wrong'][k[1]] = v
    else: Q[str(n)][k] = v
def _R(n, k, *pairs):
    q = Q[str(n)]
    for old, new in zip(pairs[::2], pairs[1::2]):
        if k.startswith('w') and len(k) == 2:
            assert old in q['wrong'][k[1]], (n, k, old); q['wrong'][k[1]] = q['wrong'][k[1]].replace(old, new)
        elif isinstance(q[k], list):
            assert any(old in x for x in q[k]), (n, k, old); q[k] = [x.replace(old, new) for x in q[k]]
        else:
            assert old in q[k], (n, k, old); q[k] = q[k].replace(old, new)
# 41
_S(41, 'why', "Classic triad ของ RCC = <b>flank pain + gross hematuria + palpable mass</b> ปัจจุบันพบครบเพียง <b>~6–10%</b> (EAU 2025) และเมื่อพบมักสัมพันธ์กับ<b>ก้อนใหญ่ ลุกลามเฉพาะที่หรือแพร่กระจายแล้ว</b> จึงเรียก <b>too-late triad</b> — กลไก: ไตอยู่ลึกใน retroperitoneum ก้อนต้องโตมากจึงคลำได้ (มักต้อง <b>bimanual palpation</b>), gross hematuria เกิดเมื่อก้อน<b>ทะลุเข้า collecting system</b> และปวดจากก้อนยืดแคปซูล เลือดออกในก้อน หรือ clot ผ่านท่อไต · ปัจจุบัน RCC <b>&gt;50% พบโดยบังเอิญ</b> จาก US/CT ขณะยังเป็นก้อนเล็กไม่มีอาการ (stage migration ไปทาง T1) · ผู้ที่มา triad ครบจึงต้อง staging เต็มที่ (CT ทรวงอก-ช่องท้อง ประเมิน thrombus ใน renal vein/IVC) · สไลด์หน้า 24 <b>\"Classic triad ( TOO LATE TRIAD ) – Flank pain – Gross hematuria – Palpable abdominal mass\"</b>")
_S(41, 'opinion', "เห็นด้วยกับ D มั่นใจสูง — สไลด์หน้า 24 เรียก TOO LATE TRIAD และ EAU Guidelines 2025 ระบุ triad พบ 6–10% สัมพันธ์กับ advanced disease · ชีทหน้า 3 (ฉบับเก่า) เขียน '67% ของผู้ป่วยมีอาการครบ 3 อย่าง' และเรียก Virchow's triads ซึ่งผิดทั้งตัวเลขและชื่อ (Virchow's triad เป็นของการเกิดลิ่มเลือด)")
_R(41, 'variants', 'ชายอายุ 55 ปีตรวจสุขภาพประจำปี US ช่องท้องพบก้อนไต 3 cm ไม่มีอาการ → รูปแบบการพบ RCC ที่บ่อยที่สุดในปัจจุบัน ส่งต่อ CT ฉีดสีเพื่อ characterize', 'ชายอายุ 55 ปีตรวจสุขภาพ US พบก้อนไต 3 cm ไม่มีอาการ → รูปแบบที่พบบ่อยสุดปัจจุบัน ส่งต่อ CT ฉีดสี')
_S(41, 'wA', "ตัวเลข 67% มาจากชีทรุ่นเก่า — ปัจจุบันพบครบเพียง ~6–10% เพราะส่วนใหญ่ตรวจพบตั้งแต่ก้อนเล็กโดยบังเอิญ · ไม่มีสถานการณ์ใดที่ triad พบในสองในสามของผู้ป่วย RCC เพราะแม้ยุคก่อนมี US/CT สัดส่วนที่มีครบ 3 อย่างก็ไม่เกินราวหนึ่งในห้า")
_S(41, 'wB', "เข้าใจกลับด้าน — ก้อนที่จำกัดในไตและรักษาหายได้ดีมักไม่มีอาการ ส่วน triad บ่งก้อนใหญ่ที่มักลุกลามแล้ว · ไม่มีสถานการณ์ใดที่ triad บ่งระยะต้น เพราะการคลำได้และ gross hematuria ต้องอาศัยก้อนใหญ่หรือทะลุ collecting system ภาพระยะต้นจริงคือก้อน ≤4 cm ที่พบบังเอิญ")
_S(41, 'wC', "วิธีที่พบบ่อยที่สุดปัจจุบันคือ incidental imaging (&gt;50%) ไม่ใช่ triad ที่พบไม่ถึง 1 ใน 10 · ไม่มีสถานการณ์ใดที่ triad เป็นช่องทางตรวจพบหลักในยุคที่ US/CT แพร่หลาย เพราะก้อนส่วนใหญ่ถูกเห็นจากภาพก่อนโตพอจะคลำได้หรือทะลุเข้าระบบทางเดินปัสสาวะ")
_S(41, 'wE', "triad ใช้แยก RCC ออกจาก UTUC ไม่ได้ — urothelial carcinoma ของกรวยไตก็มี gross hematuria ปวดสีข้างจาก clot colic และคลำก้อนได้จาก hydronephrosis · ไม่มีสถานการณ์ใดที่อาการชุดนี้แยกสองโรคได้อย่างเชื่อถือได้ เพราะการแยกต้องอาศัย CT urography (filling defect ในกรวยไต)")
# 42
_S(42, 'interp', "ชายไอเรื้อรัง + ปวดต้นขา · cannonball nodules ปอดสองข้าง + lytic expansile lesion ที่ femur + ก้อนไต solid 7 cm โดยไม่มีอาการทางไต → ถามกลไกของอาการ ต้องรู้ว่า RCC มาด้วยอาการจาก metastasis ได้ก่อนอาการเฉพาะที่")
_S(42, 'why', "RCC ชอบ<b>ลุกลามเข้าหลอดเลือดดำ</b> (renal vein → IVC) จึงแพร่ทาง<b>กระแสเลือด</b> ราว 1 ใน 5–1 ใน 4 มี <b>synchronous metastasis</b> ตั้งแต่วินิจฉัย และบางรายมาด้วยอาการจาก metastasis โดยไม่มีอาการทางไตเลย · ตำแหน่งบ่อย: <b>ปอด</b> (บ่อยสุด ภาพ <b>cannonball</b> nodules ขอบเรียบหลายก้อน → ไอเรื้อรัง ไอเป็นเลือด) · <b>กระดูก</b> (<b>purely osteolytic, expansile</b> → ปวด กระดูกหัก hypercalcemia และ bone scan อาจ false negative) · ต่อมน้ำเหลือง ตับ adrenal สมอง · ก้อนไต solid ขนาดใหญ่ในคนอายุ &gt;50 ปี + lytic bone lesion + lung nodules จึงอธิบายได้ด้วยโรคเดียวคือ RCC ระยะแพร่กระจาย · ขั้นต่อไป: CT ทรวงอก-ช่องท้อง ± MRI สมอง, biopsy ยืนยัน histology ก่อน systemic therapy, ประเมิน IMDC risk · รอย lytic ที่ femur เสี่ยงหัก → ประเมิน prophylactic fixation + RT · สไลด์หน้า 24 <b>\"Metastasis – Bone pain – Persistence cough\"</b>")
_S(42, 'opinion', "เห็นด้วยกับ B มั่นใจสูง — สไลด์หน้า 24 ระบุอาการจาก metastasis คือ bone pain และ persistence cough ชีทหน้า 2 ว่ามะเร็งลุกลามเข้าหลอดเลือดดำง่าย · การรักษาในชีทเก่า (hormone, interferon) ล้าสมัย — EAU 2025/NCCN 2026 ให้ IO-based combination first-line และไม่ทำ cytoreductive nephrectomy ทันทีในรายที่ต้องได้ systemic therapy (CARMENA)")
_S(42, 'variants', ["ชายอายุ 63 ชักครั้งแรก MRI สมองพบก้อนหลายก้อนมีเลือดออก + ก้อนไตขวา 8 cm → brain metastasis จาก RCC รักษาด้วย SRS/ผ่าตัดก่อนเริ่ม systemic therapy",
    "หญิงอายุ 66 ต้นแขนหักจากล้มเบา ๆ ภาพ lytic expansile + ก้อนไต → pathologic fracture จาก RCC รอยโรค hypervascular พิจารณา preoperative embolization ก่อนยึดกระดูก",
    "ชายอายุ 70 RCC แพร่ไปปอดหลายก้อน IMDC poor risk → เริ่ม IO-based combination ก่อน ไม่ผ่าตัดไตทันที"])
_S(42, 'wA', "PTHrP เป็นกลไกของ hypercalcemia แบบ paraneoplastic (ซึม ท้องผูก ปัสสาวะมาก) ไม่ทำให้เกิด nodules ในปอดหรือรอย lytic · จะถูกถ้า ผู้ป่วยก้อนไต 8 cm มาด้วยซึม ท้องผูก ปัสสาวะมาก Ca 13.5 mg/dL PTH ถูกกด และ CT ทั้งตัวไม่มีรอยโรคกระดูก")
_S(42, 'wC', "Lung cancer แพร่ไปไตและกระดูกได้ แต่ renal mets มักเล็ก หลายก้อนสองข้าง และปอดมีก้อนเด่นก้อนเดียว ไม่ใช่ nodules กลมเรียบกระจายสองข้าง · จะถูกถ้า ชายสูบบุหรี่ 60 pack-year มีก้อน spiculated 5 cm ปอดขวาบน + ก้อนเล็กหลายก้อนในไตสองข้างและรอยที่ femur")
_S(42, 'wD', "Osteosarcoma แพร่ไปปอดจริง แต่พบในวัยรุ่น ที่ metaphysis รอบเข่า ภาพ mixed lytic-sclerotic มี sunburst/Codman triangle และไม่อธิบายก้อนไต · จะถูกถ้า เด็กชายอายุ 15 ปวดเข่ากลางคืน ก้อนที่ distal femur ภาพ sunburst CT ปอดมี nodules ไตปกติ")
_S(42, 'wE', "วัณโรคแพร่กระจายได้ทั้งปอด กระดูก ไต แต่ภาพคือ miliary/cavity, Pott's spine และไตเป็น sterile pyuria + calyceal destruction ไม่ใช่ก้อน solid ใหญ่ · จะถูกถ้า ชายไข้ต่ำ ๆ เหงื่อออกกลางคืน CXR miliary ปวดหลังจาก Pott's spine และ sterile pyuria")
# 43
_S(43, 'why', "Hypercalcemia พบใน RCC ราว <b>10–20%</b> มี 2 กลไกตามสไลด์: (1) <b>humoral hypercalcemia of malignancy</b> — ก้อนหลั่ง <b>PTH-related peptide (PTHrP)</b> จับ PTH1 receptor → osteoclastic bone resorption ↑ + ดูด Ca กลับที่ distal tubule ↑ + ขับฟอสเฟต แต่<b>ไม่กระตุ้น 1α-hydroxylase มาก</b> → Ca สูง ฟอสเฟตต่ำหรือต่ำค่อนปกติ <b>intact PTH ถูกกด</b> · (2) <b>osteolytic bony metastasis</b> — ต้องมีรอยโรคให้เห็น (bone scan อาจพลาด lytic lesion จึงใช้ CT/MRI) · ผู้ป่วยในโจทย์ CT ทั้งตัวและ MRI spine ไม่มีรอยโรค → เหลือ PTHrP (ยืนยันด้วยระดับ PTHrP) · ดูแล: <b>IV NSS</b> → <b>zoledronic acid</b> หรือ <b>denosumab</b> (ไตไม่ดี) ± calcitonin · <b>nephrectomy มักทำให้ Ca กลับปกติ</b> ถ้ากลับสูงอีกบ่ง recurrence · สไลด์หน้า 25 <b>\"Hypercalcemia – Parathyroid hormone-like peptides – Osteolytic bony metastasis\"</b>")
_R(43, 'summary', 'Hypercalcemia ใน RCC ~13–20%', 'Hypercalcemia ใน RCC ~10–20%')
_S(43, 'opinion', "เห็นด้วยกับ A มั่นใจสูง — สไลด์หน้า 25 ให้ 2 กลไก (parathyroid hormone-like peptides, osteolytic bony metastasis) และโจทย์ตัดกลไกที่สองด้วย CT + MRI · bone scan ใน RCC มี false negative เพราะรอยโรค lytic ล้วน ใช้ CT/MRI เมื่อมีอาการ (EAU 2025) · ชีทระบุเพียงว่าอาจมีแคลเซียมในเลือดสูง ไม่แยกกลไก")
_S(43, 'wB', "การสร้าง calcitriol (1,25-dihydroxyvitamin D) เองเป็นกลไกของ lymphoma และ granulomatous disease ไม่ใช่กลไกหลักของ RCC · จะถูกถ้า ผู้ป่วย diffuse large B-cell lymphoma มีก้อนที่ไตสองข้าง Ca 12.8 PTH ถูกกด PTHrP ปกติ แต่ 1,25-dihydroxyvitamin D สูง")
_S(43, 'wC', "Primary hyperparathyroidism เป็นสาเหตุ hypercalcemia ที่พบบ่อยสุดในผู้ป่วยนอก แต่ PTH ต้องสูงหรือปกติที่ไม่เหมาะสม ไม่ใช่ถูกกด · จะถูกถ้า ผู้ป่วยก้อนไตมี Ca 11.2 mg/dL PTH 145 pg/mL ฟอสเฟตต่ำ และ sestamibi พบ adenoma ที่ parathyroid ขวาล่าง")
_S(43, 'wD', "Milk-alkali syndrome เกิดจากกิน calcium carbonate มากจน hypercalcemia + metabolic alkalosis + AKI และ PTH ถูกกดได้ แต่ผู้ป่วยในโจทย์ไม่กินอาหารเสริม ไตปกติ · จะถูกถ้า หญิงกิน calcium carbonate วันละ 6 g รักษาโรคกระเพาะ HCO3 34 mEq/L creatinine สูงขึ้น PTH ต่ำ")
_S(43, 'wE', "Osteolytic bony metastasis เป็นอีกกลไกที่สไลด์ระบุ แต่ต้องมีรอยโรคให้เห็น ซึ่ง CT ทั้งตัวและ MRI spine ของราย&#8203;นี้ไม่พบ · จะถูกถ้า ผู้ป่วย RCC มี Ca สูง PTH ถูกกด และ CT พบรอย lytic expansile หลายตำแหน่งที่ซี่โครงและกระดูกเชิงกราน")
# 44
_S(44, 'why', "Hypertension เป็น paraneoplastic ของ RCC ที่รายงานบ่อย (ตัวเลขต่างกันมากตามการศึกษา) กลไกที่ยอมรับมี 4 กลุ่ม: (1) <b>ก้อนสร้าง renin</b> (หรือเนื้อไตรอบก้อนที่ขาดเลือดหลั่ง renin) → angiotensin II ↑ + aldosterone ↑ · (2) <b>compression/encasement ของ renal artery</b> → เนื้อไตส่วนปลายขาดเลือดแบบ renovascular (Goldblatt) · (3) <b>AV fistula ในก้อน</b> → shunt เลือด เนื้อไตส่วนอื่นขาดเลือด + high-output · (4) <b>ICP สูงจาก brain metastasis</b> → Cushing reflex · ส่วน <b>catecholamine</b> มาจาก chromaffin cell ของ pheochromocytoma/paraganglioma ไม่ใช่ RCC ซึ่งมาจาก tubular epithelium — แม้ใน <b>VHL</b> จะพบ RCC กับ pheochromocytoma ร่วมกัน catecholamine ก็มาจากก้อนที่ adrenal · ก้อนไต + HT paroxysmal ใจสั่น เหงื่อออก → ตรวจ plasma metanephrines ก่อนผ่าตัด · สไลด์หน้า 25 <b>\"Hypertension – Increase renin production – Compression or encasement of renal artery – AV fistula within tumor – Increase intracranial pressure due to metastasis\"</b>")
_R(44, 'summary', 'HT ใน RCC (~20–40%) มี 4 กลไก', 'HT ใน RCC มี 4 กลไก')
_S(44, 'opinion', "เห็นด้วยกับ E มั่นใจสูง — สไลด์หน้า 25 ให้ครบ 4 กลไก (renin, compression/encasement renal artery, AV fistula, ICP จาก metastasis) และ catecholamine ไม่ใช่ผลิตผลของ RCC (Campbell-Walsh-Wein 13e) · VHL ทำให้ RCC อยู่ร่วมกับ pheochromocytoma ได้ จึงต้องคัดกรอง metanephrines ก่อนผ่าตัด (EAU 2025) · ชีทไม่กล่าวถึง HT")
_R(44, 'wA', 'ทั้งจากเซลล์มะเร็งเองและจากเนื้อไตข้างเคียงที่ขาดเลือด', 'ทั้งจากเซลล์มะเร็งและเนื้อไตข้างเคียงที่ขาดเลือด')
# 45
_R(45, 'interp', 'ก้อนไต solid 6 cm', 'ก้อนไต 6 cm', 'ที่ไม่ได้มาจาก hypoxia', 'ที่ไม่ใช่ hypoxia')
_S(45, 'why', "Polycythemia/erythrocytosis พบใน RCC ราว <b>1–8%</b> กลไกคือ<b>ก้อนสร้าง erythropoietin (EPO)</b> — clear cell RCC ส่วนใหญ่<b>สูญเสีย VHL</b> → <b>HIF</b> ไม่ถูกทำลาย เซลล์ทำตัวเหมือนขาดออกซิเจนตลอด (pseudohypoxia) กระตุ้นยีนเป้าหมาย <b>EPO</b> และ VEGF · ก้อนที่กดเนื้อไตรอบ ๆ ให้ขาดเลือดก็เพิ่ม EPO ได้ · หลักแยก: <b>EPO ต่ำ</b> + WBC/platelet สูง ม้ามโต = <b>polycythemia vera</b> (JAK2 V617F) · <b>EPO สูง</b> = secondary → ดู SpO2/บุหรี่/OSA ถ้าไม่มี hypoxia ต้องหา<b>ก้อนที่สร้าง EPO</b> (RCC, HCC, cerebellar hemangioblastoma, uterine leiomyoma) · แก้ต้นเหตุด้วย <b>nephrectomy</b> หลังผ่าตัด Hct มักลดลง ถ้ากลับสูงอีกบ่ง recurrence · Hct สูงมากก่อนผ่าตัดเสี่ยง thrombosis อาจทำ phlebotomy · สไลด์หน้า 26 <b>\"Polycythemia – Increase production of erythropoietin\"</b>")
_S(45, 'opinion', "เห็นด้วยกับ A มั่นใจสูง — สไลด์หน้า 26 (increase production of erythropoietin) และชีทหน้า 3 (polycythaemia จาก erythropoietin ขับออกมาสูง) ตรงกัน · ในทางปฏิบัติ RCC พบ anemia บ่อยกว่า erythrocytosis มาก (Campbell-Walsh-Wein 13e) และกลไก VHL–HIF เป็นฐานของ belzutifan (HIF-2α inhibitor)")
_R(45, 'wB', 'ซึ่งเป็น primary marrow disorder EPO จะต่ำ', '(primary marrow disorder) EPO ต่ำ', 'ชายอายุ 60 ปี', 'ชาย 60 ปี')
_R(45, 'wC', 'Hypoxemia กระตุ้นไตปกติให้หลั่ง EPO', 'Hypoxemia กระตุ้นไตหลั่ง EPO', 'ที่พบบ่อยที่สุด', 'ที่พบบ่อยสุด', 'และไม่มีก้อนในช่องท้อง', 'ไม่มีก้อนในท้อง')
_R(45, 'wD', 'ขนาดสูงมานาน', 'ขนาดสูง')
_R(45, 'wE', 'ได้จริงและเป็นสาเหตุ erythrocytosis ที่พบบ่อยในชายที่ใช้ฮอร์โมน แต่', 'ได้จริง แต่')
# 46
_S(46, 'why', "<b>Stauffer syndrome</b> = <b>hepatic dysfunction แบบ paraneoplastic โดยไม่มี liver metastasis</b> รายงานใน RCC ราว <b>3–20%</b> (ต่างกันตามการศึกษา) ลักษณะ: <b>ALP สูง</b> (เด่นสุด) <b>PT ยาว</b> <b>hypoalbuminemia</b> transaminase สูงเล็กน้อย bilirubin มักปกติ ตับม้ามโต มักร่วมกับไข้ น้ำหนักลด · กลไกเชื่อว่าเกิดจาก<b>cytokine โดยเฉพาะ IL-6</b> · ก่อนสรุปต้อง<b>ตัดสาเหตุอื่นให้ครบ</b>: liver metastasis (MRI ไม่มี focal lesion), biliary obstruction (ท่อไม่ขยาย bilirubin ปกติ), Budd-Chiari จาก tumor thrombus (hepatic veins เปิด), viral hepatitis · Stauffer <b>ไม่ใช่ข้อห้ามผ่าตัด</b> และไม่ใช่ M1 → ทำ <b>radical nephrectomy</b> ได้ หลังผ่าตัดค่าตับมักกลับปกติ · ถ้าไม่กลับหรือผิดปกติซ้ำ = โรคเหลือค้างหรือ recurrence พยากรณ์ไม่ดี · สไลด์หน้า 26 ลายมือใต้หัวข้อ Stauffer syndrome <b>\"จาก abn. liver fn ไม่ใช่ liver met.\"</b>")
_R(46, 'summary', 'ค่าตับกลับปกติราว 60–70%', 'ค่าตับมักกลับปกติหลังผ่าตัด')
_S(46, 'opinion', "เห็นด้วยกับ E มั่นใจสูง — สไลด์หน้า 26 ให้ Stauffer = elevated ALP + hypoalbuminemia ลายมือเน้นว่าเกิดจาก abnormal liver function ไม่ใช่ liver met ตรงกับ Campbell-Walsh-Wein 13e ที่ว่าหายได้หลัง nephrectomy · Stauffer เป็น diagnosis of exclusion โจทย์จึงตัดสาเหตุอื่นด้วย MRI · ติดตาม ALP หลังผ่าตัดช่วยบอก recurrence")
_S(46, 'wA', "Liver metastasis ต้องเห็นเป็น focal lesion บน CT/MRI ส่วน MRI ราย&#8203;นี้ไม่มี lesion · จะถูกถ้า ผู้ป่วยก้อนไต 10 cm มีก้อนในตับหลายสิบก้อนสองกลีบ biopsy ยืนยัน clear cell RCC KPS 60 IMDC poor risk จึงเริ่ม systemic therapy ก่อน")
_R(46, 'wB', 'และต้องใส่ stent ระบายก่อนให้การรักษาอื่น', 'ต้องใส่ stent ระบายก่อน')
_S(46, 'wC', "Cirrhosis ระยะ decompensated มี ascites encephalopathy varices ตับมักเล็กขอบขรุขระ ไม่ใช่ตับโตเรียบแบบนี้ · จะถูกถ้า ผู้ป่วยตับแข็งจากแอลกอฮอล์ Child-Pugh C น้ำในท้องมาก สับสนจาก hepatic encephalopathy และพบก้อนไต 2.5 cm โดยบังเอิญ")
_S(46, 'wD', "Tumor thrombus ที่ขึ้นถึง hepatic veins (level III–IV) ทำให้เกิด Budd-Chiari ตับโต ascites ค่าตับผิดปกติได้จริง แต่ราย&#8203;นี้ hepatic veins เปิด ไม่มี thrombus · จะถูกถ้า ผู้ป่วย RCC ขวามี ascites ตับโตกดเจ็บ และ MRI เห็น thrombus ใน IVC ขึ้นถึงระดับ hepatic veins")
# 47 (แก้ quote ที่รวมสองบรรทัดของสไลด์เป็นอันเดียว + ตัวเลข venous involvement)
_S(47, 'why', "<b>Left gonadal (internal spermatic) vein</b> ระบายเข้า <b>left renal vein</b> ในมุมฉาก ส่วนข้างขวาเข้า IVC โดยตรง · RCC ชอบ<b>ลุกลามเป็น tumor thrombus</b> ใน renal vein/IVC (~4–10%) เมื่อ thrombus อุด left renal vein ที่ปากทางหรือเหนือปากทาง เลือดจาก pampiniform plexus ระบายไม่ได้ → <b>varicocele ซ้ายที่ไม่ยุบเมื่อนอนราบ (nonreducing)</b> เพราะเป็นการอุดเชิงกลไก ไม่ขึ้นกับแรงโน้มถ่วงเหมือน primary varicocele จาก valve incompetence · <b>red flags ของ secondary varicocele</b>: เกิดใหม่ในคน &gt;40 ปี · ไม่ยุบเมื่อนอน · ข้างขวาข้างเดียว · เกิดเร็ว → ตรวจ US/CT หาก้อน retroperitoneum/ไต · พบ thrombus แล้วต้อง CT/MRI ระบุระดับ (Mayo 0–IV) เพื่อวางแผน radical nephrectomy + thrombectomy · สไลด์หน้า 27 <b>\"Tumor thrombus in renal vein and IVC\"</b> และ <b>\"Nonreducing varicocele\"</b>")
_R(47, 'summary', 'RCC tumor thrombus: renal vein ~10% · IVC ~4–10%', 'RCC tumor thrombus ใน renal vein/IVC ~4–10%')
_S(47, 'opinion', "เห็นด้วยกับ B มั่นใจสูง — สไลด์หน้า 27 ให้ nonreducing varicocele เป็นผลของ tumor thrombus ใน renal vein และชีทหน้า 3 ว่าลิ่มมะเร็งจากไตทำให้เส้นเลือดขอดอัณฑะข้างซ้าย · varicocele พบไม่บ่อยใน RCC แต่ EAU 2025 ให้เป็น physical finding ที่ต้องตรวจทางรังสีต่อ")
_R(47, 'wA', 'ชายอายุ 17 ปีคลำได้', 'ชาย 17 ปีคลำได้', 'โป่งเมื่อยืนหรือเบ่ง', 'โป่งเมื่อยืน')
_S(47, 'wC', "Nutcracker phenomenon คือ left renal vein ถูกบีบระหว่าง aorta กับ SMA ทำให้ varicocele ซ้าย hematuria ปวดสีข้าง แต่พบในคนอายุน้อย ผอม ไม่มีก้อน · จะถูกถ้า ชายผอมอายุ 22 ปี microscopic hematuria ปวดสีข้างซ้าย varicocele ซ้าย CT เห็น LRV ตีบใต้ SMA ไตปกติ")
_S(47, 'wD', "Thrombosis ของ pampiniform plexus พบน้อย ปวดอัณฑะเฉียบพลัน คลำ cord แข็งกดเจ็บ ไม่เกี่ยวกับก้อนไต · จะถูกถ้า ชายอายุ 35 ที่เคยมี varicocele ซ้าย ปวดถุงอัณฑะซ้ายทันทีหลังยกของหนัก คลำได้เส้นแข็งกดเจ็บ Doppler ไม่มี flow")
_S(47, 'wE', "Retroperitoneal fibrosis หุ้ม ureters, IVC, gonadal vessels ทำให้ secondary varicocele ได้ แต่ไม่อธิบายก้อนไต · จะถูกถ้า ชายอายุ 58 ปวดหลังตื้อ ๆ ESR และ IgG4 สูง CT เห็นแผ่นเนื้อเยื่อหุ้ม aorta และ ureter สองข้าง ร่วมกับ varicocele ซ้ายที่ไม่ยุบ")
# 48
_S(48, 'interp', "ขาบวมสองข้าง + collateral ผนังท้อง โดยตัดหัวใจ ไต albumin ต่ำออก + ก้อนไตขวา 9 cm มีเงาใน IVC → IVC obstruction จาก tumor thrombus ถามการตรวจถัดไปเพื่อวางแผน ต้องรู้ว่าภาพต้องบอก stage และระดับยอด thrombus")
_S(48, 'why', "ขาบวม<b>สองข้าง</b> + <b>collateral veins ผนังหน้าท้อง</b> = <b>IVC obstruction</b> ต้นเหตุคือ <b>RCC tumor thrombus</b> จาก renal vein เข้า IVC (~4–10% ของ RCC ข้างขวาบ่อยกว่าเพราะ renal vein สั้น) · ก่อนวางแผนผ่าตัดต้องได้ <b>CT ฉีดสีหลาย phase ช่องท้อง + ทรวงอก</b> เพื่อ (1) stage: thrombus ใน IVC ใต้กระบังลม = <b>cT3b</b> เหนือกระบังลมหรือลุกลามผนัง IVC = <b>cT3c</b> (2) <b>ระดับยอด thrombus</b> ตาม <b>Mayo 0–IV</b> (0 renal vein · I ≤2 cm เหนือ renal vein · II ใต้ hepatic veins · III ระดับ hepatic veins ใต้กระบังลม · IV เหนือกระบังลม/right atrium) ซึ่งกำหนดเทคนิคผ่าตัด (3) หา lung metastasis และ nodes · <b>MRI</b> เป็นทางเลือกเมื่อ CT ไม่ชัดหรือแพ้สารทึบรังสี และช่วยแยก tumor กับ bland thrombus · ภาพควรทำใกล้วันผ่าตัดเพราะ thrombus ขยายได้ · สไลด์หน้า 28 <b>\"CT scan with contrast ---- most important test\"</b>")
_S(48, 'opinion', "เห็นด้วยกับ E มั่นใจสูง — สไลด์หน้า 28 ให้ CT with contrast เป็น most important test สไลด์หน้า 27 ให้ bilateral leg edema จาก tumor thrombus (ลายมือ IVC obstruction) · ชีทหน้า 3 เน้น MRI แสดงลิ่มมะเร็งโดยไม่ต้องฉีดสี ปัจจุบัน EAU 2025 ใช้ MRI เมื่อ CT ไม่ชัด ไม่ใช่การตรวจแรก")
_S(48, 'wB', "Biopsy ไม่จำเป็นเมื่อภาพชัดว่าเป็น RCC และจะผ่าตัดอยู่แล้ว และไม่ช่วยบอกระดับ thrombus · จะถูกถ้า ผู้ป่วยก้อนไต 2.5 cm อายุ 80 ปี โรคร่วมหลายโรค วางแผนทำ percutaneous ablation และต้องการ histology ก่อนทำลายก้อน")
# 49 (แก้ตำแหน่งลายมือ: อยู่เหนือคำ "pulmonary")
_S(49, 'why', "Tumor thrombus ใน IVC คือก้อนมะเร็งที่ลอยในกระแสเลือด ยึดกับไตเพียงปลายเดียว เมื่อ<b>จับหรือพลิกไต/IVC</b> ระหว่าง mobilization ส่วนยอดอาจ<b>หลุด (embolize)</b> ไปอุด <b>pulmonary artery</b> → right heart failure เฉียบพลัน ความดันตก หัวใจหยุดเต้นบนโต๊ะ อัตราตายสูงมาก · หลักป้องกัน: (1) <b>early vascular control</b> — ผูก <b>renal artery ก่อน</b> ลดเลือดไปเลี้ยงก้อนและ collateral thrombus อาจหดลง (2) <b>no-touch</b> — ไม่จับไตแรงก่อนคุม IVC (3) <b>คุม IVC เหนือยอด thrombus</b> ก่อน แล้วคุม IVC ใต้ thrombus และ contralateral renal vein ก่อนเปิด cavotomy (4) <b>TEE ระหว่างผ่าตัด</b> ใน level สูงเพื่อเฝ้ายอด thrombus · ถ้าเกิด embolism อาจต้อง cardiopulmonary bypass ทำ pulmonary embolectomy · สไลด์หน้า 27 ลายมือเหนือ pulmonary <b>\"หลุดไปปอด\"</b>")
_S(49, 'opinion', "เห็นด้วยกับ D มั่นใจสูง — สไลด์หน้า 27 ระบุ pulmonary embolism จาก tumor thrombus ลายมือ 'หลุดไปปอด' และภาพผ่าตัดหน้าเดียวกันแสดงการเกี่ยว renal artery ก่อน (early vascular control) · เลือดออกมากก็เป็นความเสี่ยงสำคัญของ caval thrombectomy แต่ในช้อยที่ให้ tumor embolism ร้ายแรงที่สุด (EAU 2025)")
_S(49, 'variants', ["ระหว่าง radical nephrectomy ที่มี IVC thrombus ความดันตกทันที SpO2 ลด TEE เห็น RV โป่งและยอด thrombus หายไป → intraoperative tumor embolism เตรียม bypass ทำ pulmonary embolectomy",
    "thrombus ใน renal vein ขวายื่นเข้า IVC 1 cm (Mayo I) → milk thrombus กลับเข้า renal vein แล้วใช้ Satinsky clamp ที่ IVC รอบปากทาง ไม่ต้อง bypass",
    "ผู้ป่วย RCC รอผ่าตัดหอบเหนื่อยเฉียบพลัน CTPA พบ filling defect ใน pulmonary artery → สงสัย tumor embolism ก่อนผ่าตัด"])
_S(49, 'wA', "Hypercalcemia จาก PTHrP หรือ bone met ค่อย ๆ เกิดเป็นวันถึงสัปดาห์ ไม่ได้พุ่งขึ้นจากการจับก้อน · ไม่มีสถานการณ์ใดที่การจับก้อนระหว่างผ่าตัดกระตุ้น hypercalcemic crisis เฉียบพลัน เพราะ PTHrP ต้องอาศัยเวลาเพิ่ม bone resorption")
_S(49, 'wC', "การตัด adrenal ข้างเดียวเมื่ออีกข้างปกติไม่ทำให้ adrenal insufficiency และปัจจุบันไม่ตัด adrenal เป็น routine ถ้าภาพปกติ · จะถูกถ้า ผู้ป่วยที่เคยตัด adrenal ซ้ายแล้ว กำลังทำ radical nephrectomy ขวาพร้อม ipsilateral adrenalectomy เพราะก้อนลุกลาม adrenal")
_S(49, 'wE', "Tumor lysis syndrome เกิดหลังเริ่มเคมีบำบัดในมะเร็งที่โตเร็วมาก (Burkitt, ALL) ใน 12–72 ชั่วโมง ไม่ใช่จากการจับ RCC ระหว่างผ่าตัด · ไม่มีสถานการณ์ใดที่ TLS เป็นเหตุการณ์ระหว่างผ่าตัดที่อันตรายที่สุด เพราะต้องอาศัยการแตกของเซลล์ปริมาณมากจากยาเป็นชั่วโมงถึงวัน")
# 50
_S(50, 'why', "หลักการ: เทียบความทึบของก้อน<b>ก่อนและหลังฉีดสี</b>ในตำแหน่งเดียวกัน · ก้อนนี้ <b>35 → 75 HU = เพิ่ม 40 HU</b> เกินเกณฑ์ <b>&gt;15 HU</b> ตามสไลด์ (Bosniak 2019: <b>≥20 HU = enhance ชัด</b> · 10–19 HU = ไม่แน่นอน · &lt;10 HU = ไม่ enhance) → <b>solid enhancing renal mass = ถือเป็น RCC จนกว่าจะพิสูจน์ว่าไม่ใช่</b> · ข้อยกเว้นคือมี<b>ไขมันมหภาค (ค่าติดลบ ≤ −10 ถึง −20 HU)</b> = angiomyolipoma ซึ่งก้อนนี้ไม่มี · CT แยก RCC จาก <b>oncocytoma</b> หรือ <b>fat-poor AML</b> ไม่ได้แน่นอน จึงใช้คำว่า presumed malignant · ต่อไป: staging CT ทรวงอก · ก้อน 4.5 cm = <b>cT1b</b> → <b>partial nephrectomy</b> ถ้าทำได้ทางเทคนิค · biopsy เมื่อผลจะเปลี่ยนการรักษา เช่น ก่อน ablation หรือ surveillance · สไลด์หน้า 28 <b>\"Any renal mass that enhanced with contrast &gt; 15 HU should be considered RCC until prove otherwise\"</b>")
_S(50, 'opinion', "เห็นด้วยกับ D มั่นใจสูง — สไลด์หน้า 28 ให้เกณฑ์ &gt;15 HU ลายมือยกเว้นก้อนที่มี fat component และสไลด์หน้า 29 แสดงก้อนที่ enhance หลังฉีดสี · Bosniak 2019 และ AUA Renal Mass 2021 ใช้ ≥20 HU เป็น enhancement ชัด ก้อนในโจทย์ Δ 40 HU ผ่านทุกเกณฑ์ · RCC จนกว่าพิสูจน์ ไม่ได้แปลว่าต้อง radical เสมอ")
_S(50, 'wA', "Hyperdense cyst มีค่าก่อนฉีดสูงได้ แต่ต้อง<b>ไม่ enhance</b> หลังฉีด ค่า &gt;20 HU ก่อนฉีดอย่างเดียวไม่บอกว่าเป็นถุงน้ำ · จะถูกถ้า ก้อนไต 2 cm ขอบเรียบ homogeneous unenhanced 75 HU หลังฉีด 78 HU (เปลี่ยน &lt;10 HU) ซึ่ง Bosniak 2019 จัดเป็น II")
_R(50, 'wC', 'ไม่ใช่เพิ่ม 40 HU ในก้อน solid 4.5 cm', 'ไม่ใช่ Δ 40 HU ในก้อน 4.5 cm', 'และ US ยืนยันเป็น simple cyst anechoic', 'US ยืนยัน simple cyst')
_S(50, 'wE', "Renal abscess มีไข้ ปวด WBC สูง pyuria ภาพเป็น rim enhance รอบ<b>ของเหลวตรงกลางที่ไม่ enhance</b> ไม่ใช่ก้อน solid enhance ทั้งก้อน · จะถูกถ้า หญิงเบาหวานไข้สูงหนาวสั่น 5 วัน pyuria CT พบ collection 5 cm มี rim enhancement ไม่ตอบสนองต่อ antibiotic")
save(Q, OUT)
# รอบ 2 ตัดเพิ่ม
_S(41, 'opinion', "เห็นด้วยกับ D มั่นใจสูง — สไลด์หน้า 24 เรียก TOO LATE TRIAD และ EAU Guidelines 2025 ระบุ triad พบ 6–10% · ชีทหน้า 3 เขียน '67% ของผู้ป่วยมีอาการครบ 3 อย่าง' และเรียก Virchow's triads ซึ่งผิดทั้งตัวเลขและชื่อ (Virchow's triad เป็นของการเกิดลิ่มเลือด)")
_S(41, 'wB', "เข้าใจกลับด้าน — ก้อนที่จำกัดในไตและรักษาหายได้ดีมักไม่มีอาการ ส่วน triad บ่งก้อนใหญ่ที่มักลุกลามแล้ว · ไม่มีสถานการณ์ใดที่ triad บ่งระยะต้น เพราะการคลำได้และ gross hematuria ต้องอาศัยก้อนใหญ่หรือทะลุ collecting system")
_S(41, 'wC', "วิธีที่พบบ่อยที่สุดปัจจุบันคือ incidental imaging (&gt;50%) ไม่ใช่ triad ที่พบไม่ถึง 1 ใน 10 · ไม่มีสถานการณ์ใดที่ triad เป็นช่องทางตรวจพบหลักในยุคที่ US/CT แพร่หลาย เพราะก้อนส่วนใหญ่ถูกเห็นจากภาพก่อนโตพอจะคลำได้")
_S(41, 'wE', "triad ใช้แยก RCC ออกจาก UTUC ไม่ได้ — urothelial carcinoma ของกรวยไตก็มี gross hematuria ปวดสีข้างจาก clot colic และคลำก้อนได้จาก hydronephrosis · ไม่มีสถานการณ์ใดที่อาการชุดนี้แยกสองโรคได้ เพราะต้องอาศัย CT urography")
_R(42, 'interp', 'ต้องรู้ว่า RCC มาด้วยอาการจาก metastasis ได้ก่อนอาการเฉพาะที่', 'ต้องรู้ว่า RCC มาด้วยอาการจาก metastasis ได้')
_R(42, 'why', ' · ต่อมน้ำเหลือง ตับ adrenal สมอง', '', ' ไอเรื้อรัง ไอเป็นเลือด)', ' ไอเรื้อรัง)')
_S(42, 'opinion', "เห็นด้วยกับ B มั่นใจสูง — สไลด์หน้า 24 ให้อาการจาก metastasis คือ bone pain และ persistence cough ชีทหน้า 2 ว่ามะเร็งลุกลามเข้าหลอดเลือดดำง่าย · ชีทเก่ารักษาด้วย hormone/interferon ซึ่งล้าสมัย — EAU 2025 ให้ IO-based combination first-line")
_S(42, 'wC', "Lung cancer แพร่ไปไตและกระดูกได้ แต่ renal mets มักเล็กหลายก้อนสองข้าง และปอดมีก้อนเด่นก้อนเดียว ไม่ใช่ nodules กลมเรียบกระจาย · จะถูกถ้า ชายสูบบุหรี่ 60 pack-year มีก้อน spiculated 5 cm ปอดขวาบน + ก้อนเล็กหลายก้อนในไตสองข้าง")
_S(42, 'wD', "Osteosarcoma แพร่ไปปอดจริง แต่พบในวัยรุ่น ที่ metaphysis รอบเข่า ภาพ sunburst/Codman triangle และไม่อธิบายก้อนไต · จะถูกถ้า เด็กชายอายุ 15 ปวดเข่ากลางคืน ก้อนที่ distal femur ภาพ sunburst CT ปอดมี nodules ไตปกติ")
_S(42, 'wE', "วัณโรคแพร่ได้ทั้งปอด กระดูก ไต แต่ภาพคือ miliary/cavity, Pott's spine และไตเป็น sterile pyuria ไม่ใช่ก้อน solid ใหญ่ · จะถูกถ้า ชายไข้ต่ำ ๆ เหงื่อออกกลางคืน CXR miliary ปวดหลังจาก Pott's spine และ sterile pyuria")
_S(43, 'opinion', "เห็นด้วยกับ A มั่นใจสูง — สไลด์หน้า 25 ให้ 2 กลไก (PTH-like peptides, osteolytic bony metastasis) โจทย์ตัดกลไกที่สองด้วย CT + MRI · bone scan ใน RCC อาจ false negative เพราะรอยโรค lytic ล้วน (EAU 2025) · ชีทระบุเพียงว่าอาจมีแคลเซียมสูง")
_S(43, 'wB', "การสร้าง calcitriol เองเป็นกลไกของ lymphoma และ granulomatous disease ไม่ใช่กลไกหลักของ RCC · จะถูกถ้า ผู้ป่วย diffuse large B-cell lymphoma มีก้อนที่ไตสองข้าง Ca 12.8 PTH ถูกกด PTHrP ปกติ แต่ 1,25-dihydroxyvitamin D สูง")
_S(43, 'wC', "Primary hyperparathyroidism เป็นสาเหตุ hypercalcemia ที่พบบ่อยสุดในผู้ป่วยนอก แต่ PTH ต้องสูงหรือปกติที่ไม่เหมาะสม · จะถูกถ้า ผู้ป่วยก้อนไตมี Ca 11.2 mg/dL PTH 145 pg/mL ฟอสเฟตต่ำ และ sestamibi พบ parathyroid adenoma")
_S(43, 'wD', "Milk-alkali syndrome เกิดจากกิน calcium carbonate มาก → hypercalcemia + metabolic alkalosis + AKI แต่ผู้ป่วยในโจทย์ไม่กินอาหารเสริม ไตปกติ · จะถูกถ้า หญิงกิน calcium carbonate วันละ 6 g HCO3 34 mEq/L creatinine สูงขึ้น PTH ต่ำ")
_S(43, 'wE', "Osteolytic bony metastasis เป็นอีกกลไกที่สไลด์ระบุ แต่ต้องมีรอยโรคให้เห็น ซึ่ง CT และ MRI ของราย&#8203;นี้ไม่พบ · จะถูกถ้า ผู้ป่วย RCC มี Ca สูง PTH ถูกกด และ CT พบรอย lytic expansile หลายตำแหน่งที่ซี่โครงและเชิงกราน")
_S(44, 'why', "Hypertension เป็น paraneoplastic ของ RCC ที่รายงานบ่อย (ตัวเลขต่างกันมาก) กลไกมี 4 กลุ่ม: (1) <b>ก้อนสร้าง renin</b> (หรือจากเนื้อไตที่ขาดเลือด) → angiotensin II + aldosterone ↑ · (2) <b>กดหรือหุ้ม renal artery</b> → เนื้อไตขาดเลือดแบบ renovascular · (3) <b>AV fistula ในก้อน</b> → shunt เลือด + high-output · (4) <b>ICP สูงจาก brain metastasis</b> → Cushing reflex · <b>catecholamine</b> มาจาก chromaffin cell ของ pheochromocytoma ไม่ใช่ RCC ซึ่งมาจาก tubular epithelium — แม้ใน <b>VHL</b> จะพบสองก้อนร่วมกัน catecholamine ก็มาจากก้อนที่ adrenal · สไลด์หน้า 25 <b>\"Hypertension – Increase renin production – Compression or encasement of renal artery – AV fistula within tumor – Increase intracranial pressure due to metastasis\"</b>")
_S(44, 'opinion', "เห็นด้วยกับ E มั่นใจสูง — สไลด์หน้า 25 ให้ครบ 4 กลไก และ catecholamine ไม่ใช่ผลิตผลของ RCC (Campbell-Walsh-Wein 13e) · VHL ทำให้ RCC อยู่ร่วมกับ pheochromocytoma ได้ จึงต้องคัดกรอง metanephrines ก่อนผ่าตัด (EAU 2025) · ชีทไม่กล่าวถึง HT")
_R(44, 'wA', 'plasma renin activity สูง และ', 'PRA สูง')
_S(45, 'opinion', "เห็นด้วยกับ A มั่นใจสูง — สไลด์หน้า 26 และชีทหน้า 3 ให้ polycythemia จาก erythropoietin ตรงกัน · ในทางปฏิบัติ RCC พบ anemia บ่อยกว่า erythrocytosis มาก (Campbell-Walsh-Wein 13e) และกลไก VHL–HIF เป็นฐานของ belzutifan (HIF-2α inhibitor)")
_R(46, 'why', 'ตับม้ามโต มักร่วมกับไข้', 'ร่วมกับไข้')
_S(46, 'opinion', "เห็นด้วยกับ E มั่นใจสูง — สไลด์หน้า 26 ให้ Stauffer = elevated ALP + hypoalbuminemia ลายมือเน้นว่าไม่ใช่ liver met ตรงกับ Campbell-Walsh-Wein 13e (หายได้หลัง nephrectomy) · Stauffer เป็น diagnosis of exclusion โจทย์จึงตัดสาเหตุอื่นด้วย MRI")
_S(46, 'wC', "Cirrhosis ระยะ decompensated มี ascites encephalopathy varices ตับมักเล็กขอบขรุขระ ไม่ใช่ตับโตเรียบ · จะถูกถ้า ผู้ป่วยตับแข็งจากแอลกอฮอล์ Child-Pugh C น้ำในท้องมาก สับสนจาก encephalopathy และพบก้อนไต 2.5 cm โดยบังเอิญ")
_S(46, 'wD', "Tumor thrombus ที่ขึ้นถึง hepatic veins ทำให้ Budd-Chiari ได้ แต่ราย&#8203;นี้ hepatic veins เปิด ไม่มี thrombus · จะถูกถ้า ผู้ป่วย RCC ขวามี ascites ตับโตกดเจ็บ ค่าตับผิดปกติ MRI เห็น thrombus ใน IVC ขึ้นถึง hepatic veins")
_S(47, 'wC', "Nutcracker คือ left renal vein ถูกบีบระหว่าง aorta กับ SMA ทำให้ varicocele ซ้าย hematuria ปวดสีข้าง แต่พบในคนอายุน้อย ผอม ไม่มีก้อน · จะถูกถ้า ชายผอมอายุ 22 ปี hematuria ปวดสีข้างซ้าย varicocele ซ้าย CT เห็น LRV ตีบใต้ SMA ไตปกติ")
_S(47, 'wE', "Retroperitoneal fibrosis หุ้ม ureters, IVC, gonadal vessels ทำให้ secondary varicocele ได้ แต่ไม่อธิบายก้อนไต · จะถูกถ้า ชายอายุ 58 ปวดหลัง IgG4 สูง CT เห็นแผ่นเนื้อเยื่อหุ้ม aorta และ ureter สองข้าง และ varicocele ซ้ายที่ไม่ยุบ")
_R(48, 'interp', 'ถามการตรวจถัดไปเพื่อวางแผน', 'ถามการตรวจถัดไป')
_S(48, 'opinion', "เห็นด้วยกับ E มั่นใจสูง — สไลด์หน้า 28 ให้ CT with contrast เป็น most important test สไลด์หน้า 27 ให้ bilateral leg edema จาก tumor thrombus · ชีทหน้า 3 เน้น MRI โดยไม่ต้องฉีดสี ปัจจุบัน EAU 2025 ใช้ MRI เมื่อ CT ไม่ชัด ไม่ใช่การตรวจแรก")
_S(49, 'opinion', "เห็นด้วยกับ D มั่นใจสูง — สไลด์หน้า 27 ระบุ pulmonary embolism จาก tumor thrombus ลายมือ 'หลุดไปปอด' ภาพผ่าตัดหน้าเดียวกันแสดง early vascular control · เลือดออกมากก็เป็นความเสี่ยงสำคัญ แต่ในช้อยที่ให้ tumor embolism ร้ายแรงที่สุด (EAU 2025)")
_R(49, 'variants', 'เตรียม bypass ทำ pulmonary embolectomy', 'ต้อง bypass + embolectomy', 'แล้วใช้ Satinsky clamp ที่ IVC รอบปากทาง', 'แล้ว Satinsky clamp รอบปากทาง')
_R(49, 'wC', 'ถ้าภาพปกติ · ', '· ', 'พร้อม ipsilateral adrenalectomy', 'พร้อม adrenalectomy')
_S(49, 'wE', "Tumor lysis syndrome เกิดหลังเริ่มเคมีบำบัดในมะเร็งที่โตเร็วมาก ไม่ใช่จากการจับ RCC ระหว่างผ่าตัด · ไม่มีสถานการณ์ใดที่ TLS เป็นเหตุการณ์ระหว่างผ่าตัดที่อันตรายที่สุด เพราะต้องอาศัยการแตกของเซลล์จากยาเป็นชั่วโมงถึงวัน")
_S(50, 'opinion', "เห็นด้วยกับ D มั่นใจสูง — สไลด์หน้า 28 ให้เกณฑ์ &gt;15 HU ลายมือยกเว้น fat component สไลด์หน้า 29 แสดงก้อนที่ enhance · Bosniak 2019 และ AUA 2021 ใช้ ≥20 HU ก้อนในโจทย์ Δ 40 HU ผ่านทุกเกณฑ์ · RCC จนกว่าพิสูจน์ ไม่ได้แปลว่าต้อง radical เสมอ")
_S(50, 'wE', "Renal abscess มีไข้ WBC สูง pyuria ภาพเป็น rim enhance รอบ<b>ของเหลวตรงกลางที่ไม่ enhance</b> ไม่ใช่ก้อน solid enhance ทั้งก้อน · จะถูกถ้า หญิงเบาหวานไข้สูงหนาวสั่น 5 วัน pyuria CT พบ collection 5 cm มี rim enhancement")
save(Q, OUT)
_R(45, 'summary', 'คือ anemia (~20–40%)', 'คือ anemia (พบบ่อยกว่ามาก)')
save(Q, OUT)
