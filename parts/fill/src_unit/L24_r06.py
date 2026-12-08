import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r06.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 51, [28, 's3'],
 stem="A 58-year-old man undergoes abdominal ultrasonography for dyspepsia, which shows a 4.5-cm solid, heterogeneous mass with internal vascularity in the upper pole of the right kidney. He has no hematuria or flank pain and no history of contrast allergy; serum creatinine is 0.9 mg/dL. What is the most important next investigation?",
 opts=["Percutaneous core needle biopsy","Contrast-enhanced abdominal CT","Technetium-99m DMSA scan","Whole-body bone scintigraphy","Gadolinium-enhanced MRI of the abdomen"],
 interp="ชาย 58 ปี US บังเอิญพบก้อน<b>solid</b> มีเลือดเลี้ยงที่ไตขวา ไม่แพ้สารทึบรังสี ไตทำงานปกติ → ถามการตรวจที่สำคัญที่สุดถัดไป · หลักคือ US แยกได้แค่ solid/ cyst ต้องใช้ <b>CT ฉีดสี</b> ดู enhancement ไขมัน และ staging ในครั้งเดียว",
 why="US บอกได้เพียงว่าก้อนเป็น<b>เนื้อตัน (solid)</b> หรือถุงน้ำ แต่บอกไม่ได้ว่าเป็นมะเร็งหรือไม่และไม่ให้ staging → การตรวจที่สำคัญที่สุดคือ <b>CT ช่องท้องแบบ multiphase</b> (ก่อนฉีด + nephrographic phase ± arterial/ excretory) ซึ่งตอบได้ครบ: (1) <b>enhancement</b> — เพิ่มขึ้น ≥15–20 HU = ก้อนมีเลือดเลี้ยง ถือเป็น RCC จนกว่าพิสูจน์ได้ · (2) <b>ไขมัน</b> ≤ −10 HU = AML · (3) <b>staging</b>: ขนาด (T1a ≤4 cm, T1b &gt;4–7, T2 &gt;7) การลาม perinephric fat, <b>tumor thrombus ใน renal vein/ IVC</b>, LN, adrenal, ตับ · (4) ไตอีกข้างทำงานและมีก้อนหรือไม่ · (5) กายวิภาคหลอดเลือดเพื่อวางแผน partial/ radical — ร่วมกับ <b>CT chest</b> หา lung mets · ถ้าแพ้สารไอโอดีนรุนแรง ตั้งครรภ์ หรือต้องดู thrombus ละเอียด ใช้ <b>MRI</b> แทน · bone scan/ brain imaging ทำเฉพาะเมื่อมีอาการ · urine cytology และ tumor marker ไม่มีประโยชน์ใน RCC · สไลด์หน้า 28 <b>CT scan with contrast ---- most important test</b>",
 wrong={
  "A":"การเจาะชิ้นเนื้อไม่ใช่การตรวจแรก — ต้องมี CT ก่อนเพื่อรู้ว่าก้อน enhance มีไขมันหรือไม่และ stage เท่าไร ซึ่งส่วนใหญ่ตัดสินการรักษาได้เลยโดยไม่ต้อง biopsy · จะถูกถ้าชาย 70 ปีที่ CT แล้วพบก้อนไต 8 cm ร่วมก้อนในปอดหลายก้อน และกำลังจะเริ่ม systemic therapy โดยยังไม่มีผลพยาธิ",
  "C":"DMSA จับที่ proximal tubule ใช้ดู<b>แผลเป็นของไต (renal scar)</b> และ split function — ไม่บอก enhancement ไขมัน หรือ staging ของก้อน · จะถูกถ้าเด็กหญิง 3 ขวบมี febrile UTI ซ้ำหลายครั้งร่วม vesicoureteral reflux และต้องการประเมิน renal scarring",
  "D":"Bone scan ใช้หา bone mets ใน RCC เฉพาะเมื่อมีอาการปวดกระดูก ALP สูง หรือกระดูกหัก (EAU ไม่แนะนำทำ routine) และทำหลังรู้แล้วว่าก้อนน่าจะเป็นมะเร็ง · จะถูกถ้าผู้ป่วย RCC ที่ CT stage แล้ว มาด้วยปวดหลังตอนกลางคืนและ ALP สูง",
  "E":"MRI ฉีด gadolinium เป็น<b>ทางเลือก</b>ของ CT ดู enhancement ได้ดีและเห็น tumor thrombus ชัด แต่แพงกว่า ใช้เวลานาน และไม่ได้ดูปอด — ผู้ป่วยไม่แพ้สารทึบรังสี ไตปกติ จึงใช้ CT ก่อน · จะถูกถ้าชาย 55 ปีพบก้อนไต solid จาก US และเคยแพ้สารทึบรังสีไอโอดีนรุนแรงจนช็อก"},
 trap="เห็นว่าก้อนเป็น solid แล้วรีบเลือก biopsy เพื่อ 'ยืนยันมะเร็ง' หรือเลือก MRI เพราะคิดว่าละเอียดกว่า — ลำดับที่ถูกคือ US พบก้อน → <b>CT ฉีดสี</b> ตอบทั้ง enhancement ไขมัน และ stage · MRI ใช้เมื่อฉีดสารไอโอดีนไม่ได้ · biopsy เฉพาะมีข้อบ่งชี้",
 summary=["US พบก้อนไต solid → <b>CT ฉีดสี multiphase</b> = most important test (ก่อนฉีด + หลังฉีด)",
  "Enhancement ≥15–20 HU = RCC จนกว่าพิสูจน์ได้ · ไขมัน ≤ −10 HU = AML",
  "CT ให้ staging: ขนาด (T1a ≤4 · T1b &gt;4–7 · T2 &gt;7 cm) · renal vein/ IVC thrombus · LN · adrenal · ไตอีกข้าง",
  "CT chest ทุกราย · bone scan/ brain imaging เฉพาะมีอาการ",
  "MRI = alternative: แพ้สารไอโอดีน ตั้งครรภ์ ดูระดับ thrombus",
  "Urine cytology/ tumor marker ไม่มีประโยชน์ใน RCC · biopsy ไม่ routine",
  "RCC &gt;50% พบโดยบังเอิญ · classic triad (hematuria + คลำก้อน + ปวดสีข้าง) พบเพียง ~6–10% และมักเป็นระยะลุกลาม"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 28 ระบุ CT with contrast เป็น most important test และ MRI เป็น alternative ตรงกับ EAU Guidelines on RCC 2025 และ AUA Renal Mass 2021 ที่ให้ multiphase CT/ MRI เป็นการตรวจหลัก · ชีทหน้า 3 (ฉบับเก่า) ยังใช้ IVP เป็นการตรวจหลักซึ่งเลิกใช้แล้ว และเขียนว่าผู้ป่วย 67% มีอาการครบ 3 อย่าง (เรียก Virchow's triads) — ปัจจุบัน classic triad พบเพียง ~6–10% เพราะส่วนใหญ่พบบังเอิญจากภาพ และชื่อ Virchow's triad เป็นของ thrombosis ไม่ใช่ RCC",
 mnemonic="<b>'US เห็นก้อน → CT ตัดสิน: Enhance? Fat? Stage?'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; AUA Guideline: Renal Mass and Localized Renal Cancer — Evaluation, Management, and Follow-up (2021); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ชาย 60 ปี CT พบก้อนไตซ้าย 7 cm ร่วมกับ varicocele ซ้ายที่ไม่ยุบเมื่อนอน → MRI ดูระดับ tumor thrombus ใน renal vein/ IVC เพื่อวางแผนผ่าตัด",
  "หญิงตั้งครรภ์ 24 สัปดาห์ US พบก้อนไต solid 5 cm → MRI ไม่ฉีด gadolinium แทน CT",
  "ชาย 55 ปี US พบถุงน้ำที่ไตผนังบางเรียบ ไม่มีผนังกั้น ไม่มีส่วน solid → simple cyst (Bosniak I) ไม่ต้องตรวจเพิ่มหรือติดตาม"])

mk(Q, 52, [28, 29],
 stem="A 42-year-old woman has intermittent right flank pain. CT shows a 5-cm right renal mass that enhances heterogeneously, increasing by 40 HU after contrast; on unenhanced images, several areas within the mass measure −30 HU. There is no calcification, and she has no skin lesions or seizures. What is the most likely diagnosis?",
 opts=["Clear cell renal cell carcinoma","Angiomyolipoma","Oncocytoma","Papillary renal cell carcinoma","Renal lymphoma"],
 interp="หญิง 42 ปี ก้อนไต 5 cm <b>enhance 40 HU</b> แต่มีบริเวณ <b>−30 HU</b> ก่อนฉีด ไม่มีหินปูน → ถามวินิจฉัย · หลักคือ HU ติดลบ = ไขมัน ซึ่งเป็นข้อยกเว้นของกฎ 'enhance = RCC'",
 why="ไขมันมีค่าประมาณ −50 ถึง −100 HU และใช้เกณฑ์ <b>≤ −10 HU</b> (บางเกณฑ์ −20) เป็น <b>macroscopic fat</b> — การพบไขมันในก้อนไตเกือบยืนยัน <b>angiomyolipoma (AML)</b> ซึ่งเป็น benign mesenchymal tumor (PEComa) ประกอบด้วย<b>หลอดเลือดผนังหนา + กล้ามเนื้อเรียบ + ไขมัน</b> · ส่วนหลอดเลือดและกล้ามเนื้อจึง<b>enhance ได้</b> ทำให้กฎ 'enhance &gt;15 HU = RCC' ใช้ไม่ได้เมื่อมีไขมัน · RCC ที่มีไขมันพบน้อยมากและแทบทุกรายมี<b>หินปูน</b>ร่วม ดังนั้นไขมันที่ไม่มีหินปูน = AML · ~5% เป็น <b>fat-poor AML</b> ที่ CT ไม่เห็นไขมัน แยกจาก RCC ยาก · ~20% สัมพันธ์กับ <b>tuberous sclerosis</b> (หลายก้อน สองข้าง) · อันตรายหลักคือ<b>เลือดออก</b> (Wunderlich syndrome) จาก aneurysm ในก้อน — รักษาเมื่อมีอาการ/ เลือดออก ก้อนใหญ่ (เกณฑ์ดั้งเดิม &gt;4 cm) aneurysm ≥5 mm หรือหญิงวัยเจริญพันธุ์ ด้วย <b>selective arterial embolization</b> หรือ nephron-sparing · TSC ใช้ <b>everolimus</b> · สไลด์หน้า 28 ลายมือ <b>\"ยกเว้นมี fat component → AML\"</b>",
 wrong={
  "A":"Clear cell RCC เป็นก้อน hypervascular enhance แรงไม่สม่ำเสมอ มี necrosis — ตรงกับส่วนที่ enhance แต่ RCC แทบไม่มี macroscopic fat ถ้ามีมักเกิดจากก้อนกิน sinus fat หรือ osseous metaplasia ที่มีหินปูนร่วม · จะถูกถ้าชาย 60 ปีมีก้อนไต 6 cm enhance แรงไม่สม่ำเสมอ มี necrosis ตรงกลาง และไม่มีบริเวณ HU ติดลบ",
  "C":"Oncocytoma เป็นเนื้องอกไม่ร้าย enhance ดี อาจเห็น <b>central stellate scar</b> แต่ไม่มีไขมัน และภาพแยกจาก RCC ไม่ได้แน่นอนจึงมักผ่าตัดเหมือน RCC · จะถูกถ้าชาย 64 ปีผ่าตัดก้อนไต enhance 4 cm ที่มี central scar แล้วพยาธิพบ eosinophilic oncocyte เรียงเป็นรัง ไม่มี necrosis",
  "D":"Papillary RCC (~10–15% ของ RCC) เป็นก้อน <b>hypoenhancing</b> เนื้อสม่ำเสมอ enhance น้อย อาจหลายก้อนหรือสองข้าง และไม่มีไขมัน · จะถูกถ้าชาย 65 ปีมีก้อนไต 3 cm เนื้อสม่ำเสมอ enhance เพิ่มเพียง 20 HU ไม่มีบริเวณ HU ติดลบ และไม่มีหินปูน",
  "E":"Renal lymphoma มักเป็น secondary จาก NHL ลักษณะ<b>หลายก้อนเนื้อสม่ำเสมอ enhance น้อย สองข้าง</b> หรือแทรกเนื้อไต ร่วมต่อมน้ำเหลืองหลังช่องท้องโต ไม่มีไขมัน — รักษาด้วยเคมีบำบัด · จะถูกถ้าชาย 55 ปีไข้ เหงื่อออกกลางคืน มีก้อนไตเนื้อสม่ำเสมอหลายก้อนทั้งสองข้างร่วม para-aortic LN โตมาก"},
 trap="เห็น <b>enhance 40 HU</b> แล้วตอบ RCC ตามกฎ &gt;15 HU ทันทีโดยไม่ดูภาพก่อนฉีด — ต้องอ่านภาพก่อนฉีดเสมอ: บริเวณ HU ติดลบ (≤ −10) = ไขมัน = AML · กฎ enhance ใช้กับก้อน solid ที่<b>ไม่มีไขมัน</b>เท่านั้น",
 summary=["ก้อนไตมี macroscopic fat (≤ −10 ถึง −20 HU) ก่อนฉีด = <b>AML</b> แม้ส่วนอื่นจะ enhance",
  "AML = หลอดเลือดผนังหนา + กล้ามเนื้อเรียบ + ไขมัน (PEComa) → ส่วนที่ไม่ใช่ไขมัน enhance ได้",
  "RCC มีไขมันน้อยมากและมักมีหินปูนร่วม · fat-poor AML (~5%) แยกจาก RCC ยาก",
  "AML ~20% สัมพันธ์ tuberous sclerosis (หลายก้อน สองข้าง) → everolimus",
  "อันตราย = เลือดออก (Wunderlich) · รักษาเมื่อมีอาการ ก้อนใหญ่ (ดั้งเดิม &gt;4 cm) aneurysm ≥5 mm หญิงวัยเจริญพันธุ์ → selective arterial embolization",
  "ก้อน solid ไม่มีไขมัน enhance &gt;15 HU = RCC จนกว่าพิสูจน์ได้"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 28 ให้กฎ enhance &gt;15 HU = RCC และลายมือเติมข้อยกเว้นว่ามี fat component → AML ตรงกับ EAU Guidelines 2025 และ AUA Renal Mass 2021 ที่ถือ macroscopic fat เป็นตัววินิจฉัย AML · ข้อควรรู้: เกณฑ์ enhancement ในงานวิจัยปัจจุบันใช้ ≥20 HU = enhance ชัด และ 10–19 HU = equivocal ส่วนสไลด์ใช้ 15 HU เป็นตัวเลขกลาง · fat-poor AML ยังต้องอาศัย MRI หรือ biopsy",
 mnemonic="<b>'ติดลบ = ไขมัน = AML (Fat beats enhance)'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; AUA Guideline: Renal Mass and Localized Renal Cancer (2021); Campbell-Walsh-Wein Urology 13th ed. (2025) — Benign renal tumors",
 variants=["หญิง 35 ปีปวดสีข้างเฉียบพลัน ช็อก CT พบก้อนไตมีไขมันร่วมเลือดออกรอบไต → AML แตก (Wunderlich syndrome) resuscitate + selective arterial embolization",
  "เด็กชาย 12 ปีมีอาการชัก facial angiofibroma CT พบก้อนไตมีไขมันหลายก้อนทั้งสองข้าง → AML จาก tuberous sclerosis ให้ mTOR inhibitor (everolimus)",
  "หญิง 40 ปีพบ AML 2 cm โดยบังเอิญ ไม่มีอาการ ไม่มี aneurysm → active surveillance ด้วยภาพเป็นระยะ"])

mk(Q, 53, [30, 's3'],
 stem="A 60-year-old man with well-controlled hypertension is found to have a 5-cm solid right renal mass that enhances by 45 HU on contrast CT, without fat, venous thrombus, enlarged nodes, or metastases on chest CT. The contralateral kidney is normal, and he is fit for surgery. What is the most appropriate next step?",
 opts=["Percutaneous core needle biopsy of the mass","Percutaneous radiofrequency ablation","Repeat CT in three months to assess growth","Urine cytology and diagnostic ureteroscopy","Surgery without preoperative biopsy"],
 interp="ชาย 60 ปี fit ก้อนไต solid 5 cm enhance ไม่มีไขมัน ไม่มี thrombus/ mets → RCC cT1b · ถามขั้นต่อไปว่าต้อง biopsy ก่อนผ่าหรือไม่ · หลักคือ biopsy <b>ไม่ routine</b> เมื่อผลไม่เปลี่ยนการรักษา",
 why="ก้อนไต solid ที่ <b>enhance &gt;15 HU และไม่มีไขมัน</b> = RCC จนกว่าพิสูจน์ได้ · ในผู้ป่วยที่ <b>fit และจะผ่าตัดอยู่แล้ว</b> biopsy <b>ไม่ได้ทำเป็น routine</b> เพราะผลไม่เปลี่ยนการตัดสินใจ: (1) biopsy <b>แยก RCC จาก oncocytoma ไม่ได้แน่นอน</b> (chromophobe RCC และ hybrid oncocytic tumor หน้าตาคล้ายกันในชิ้นเนื้อเล็ก) ผล 'oncocytoma' จึงไม่ทำให้เลิกผ่า · (2) ~10% ได้ผล <b>non-diagnostic</b> และผลลบไม่ตัดมะเร็ง · (3) เสี่ยงเลือดออก และ tumor seeding (ปัจจุบันพบน้อยมากเมื่อใช้ coaxial core) → จึง<b>ผ่าตัดเลย</b>: ก้อน 5 cm (T1b) ทำ <b>partial nephrectomy ถ้าทำได้ทางเทคนิค</b> ไม่เช่นนั้น radical · biopsy สงวนไว้เมื่อ dx ไม่ชัด ก่อน ablation/ active surveillance และก่อน systemic therapy · สไลด์หน้า 30 ลายมือ <b>\"ไม่ได้ทำเป็น routine\"</b>",
 wrong={
  "A":"Core needle biopsy บอกมะเร็งได้แม่นยำสูง แต่ในผู้ป่วย fit ที่จะผ่าอยู่แล้ว ผลไม่เปลี่ยนแผน แยก oncocytoma ไม่ขาด และอาจ non-diagnostic · จะถูกถ้าชาย 80 ปีโรคหัวใจรุนแรง มีก้อนไต enhance 2.5 cm ที่กำลังวางแผนรักษาด้วย thermal ablation (ต้องมี histology ก่อน)",
  "B":"RFA เป็น thermal ablation สำหรับก้อนเล็ก ≤3 cm ในผู้ป่วยที่ไม่ fit ผ่าตัด — ก้อน 5 cm จี้ไม่หมดและเกิดซ้ำสูง ผู้ป่วย fit ควรผ่าตัด · จะถูกถ้าหญิง 79 ปี heart failure EF 25% มีก้อน RCC 2 cm ที่ขอบนอกไต ไกล collecting system ซึ่ง biopsy ยืนยันแล้ว",
  "C":"Active surveillance เหมาะกับ small renal mass (≤4 cm) ในผู้สูงอายุหรือโรคร่วมมาก เพราะโตช้า (~0.1–0.3 cm/ปี) — ผู้ป่วย fit ก้อน 5 cm การรอเสี่ยงลุกลามและเสียโอกาสหาย · จะถูกถ้าชาย 84 ปี COPD ต้องใช้ออกซิเจนที่บ้าน มีก้อนไต enhance 2 cm พบโดยบังเอิญ",
  "D":"Urine cytology + ureteroscopy ใช้วินิจฉัย <b>upper tract urothelial carcinoma</b> ที่เป็นก้อนในกรวยไต/ filling defect — RCC เป็นก้อนในเนื้อไต cytology ไม่มีประโยชน์ · จะถูกถ้าชาย 65 ปีสูบบุหรี่ ปัสสาวะเป็นเลือด CT urography พบ filling defect ในกรวยไตซ้าย"},
 trap="คิดว่า 'ต้องได้ชิ้นเนื้อยืนยันมะเร็งก่อนผ่าตัดเสมอ' แบบมะเร็งเต้านมหรือลำไส้ — ก้อนไต enhance ไม่มีไขมันใน pt fit ภาพเพียงพอให้ผ่าตัดได้เลย · ถามตัวเองว่าผล biopsy จะเปลี่ยนแผนไหม ถ้าไม่ = ไม่เจาะ",
 summary=["ก้อนไต enhance ไม่มีไขมัน + pt fit วางแผนผ่าตัด → <b>ผ่าตัดเลย ไม่ต้อง biopsy</b> (ไม่ routine)",
  "เหตุผล: แยก RCC จาก oncocytoma ไม่ได้ · non-diagnostic ~10% · ผลไม่เปลี่ยนแผน",
  "ความเสี่ยง: เลือดออก (ส่วนใหญ่เล็กน้อย) · seeding พบน้อยมากเมื่อใช้ coaxial core biopsy",
  "ควร biopsy: dx ไม่แน่ · สงสัย abscess/ infected cyst · lymphoma · advanced RCC ก่อนให้ยา · mets มาไต · ก่อน ablation/ active surveillance",
  "ก้อน &gt;4–7 cm (T1b): partial nephrectomy ถ้าทำได้ทางเทคนิค ไม่เช่นนั้น radical",
  "Core biopsy ดีกว่า FNA · ชีทหน้า 3 เขียนตรงกันว่า biopsy และ FNA ไม่ได้ใช้โดยทั่วไป"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 30 ลายมือ 'ไม่ได้ทำเป็น routine' และชีทหน้า 3 ตรงกัน · EAU Guidelines 2025 แนะนำ biopsy ก่อน ablation, active surveillance และ systemic therapy แต่ไม่จำเป็นในผู้ป่วยที่จะผ่าตัดอยู่แล้ว · จุดต่าง: สไลด์ให้น้ำหนัก Bleeding &amp; tumor seeding แต่ข้อมูลปัจจุบันพบ seeding น้อยมาก และบางสถาบันเริ่มใช้ biopsy ใน small renal mass เพื่อลดการผ่าเนื้องอกไม่ร้าย — ก้อน 5 cm ใน pt fit ยังผ่าตัดโดยตรงได้",
 mnemonic="<b>'ผลไม่เปลี่ยนแผน = ไม่ต้องเจาะ'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Renal tumour biopsy; AUA Guideline: Renal Mass and Localized Renal Cancer (2021)",
 variants=["ชายที่กำลังรักษา lymphoma พบก้อนไตใหม่ 3 cm → biopsy แยก renal lymphoma กับ RCC เพราะ lymphoma รักษาด้วยเคมีบำบัด ไม่ผ่าตัด",
  "หญิงเบาหวานเคยไข้สูงหนาวสั่น CT พบ complex cystic lesion ผนังหนาที่ไต → เจาะดูด/ biopsy ส่งเพาะเชื้อ สงสัย abscess หรือ infected cyst",
  "ผู้ป่วยก้อนไต enhance 3 cm ภาพแยกไม่ได้ระหว่าง fat-poor AML กับ RCC และอยากเลือก active surveillance → biopsy ช่วยตัดสินใจ"])

save(Q, OUT)

mk(Q, 54, [30],
 stem="A 66-year-old man has a 6-cm enhancing renal mass. Which additional finding most warrants percutaneous biopsy before treatment?",
 opts=["Macroscopic fat seen on unenhanced CT images","Nonreducing left varicocele","Lung metastases before systemic therapy","Secondary polycythemia","Tumor thrombus extending into the IVC"],
 interp="ชาย 66 ปีก้อนไต enhance 6 cm ถามว่าข้อมูลเพิ่มใดทำให้<b>ควร biopsy ก่อนรักษา</b> · หลักคือ biopsy ทำเมื่อผลเปลี่ยนการรักษา — advanced RCC ต้องรู้ชนิดเซลล์ก่อนเลือกยา",
 why="Biopsy ก้อนไต<b>ไม่ใช่ routine</b> และมีข้อบ่งชี้เฉพาะเมื่อผลจะเปลี่ยนการรักษา · ผู้ป่วยที่มี<b>ก้อนในปอดหลายก้อน</b> = <b>advanced/ metastatic RCC</b> โอกาสผ่าตัดเพื่อหายขาดน้อย การรักษาหลักเปลี่ยนเป็น<b>ยา systemic</b> ซึ่งเลือกตาม<b>ชนิดเซลล์</b>: clear cell ใช้ IO-based combination (เช่น pembrolizumab + axitinib หรือ lenvatinib, nivolumab + cabozantinib หรือ ipilimumab) ส่วน non-clear cell (papillary, chromophobe, collecting duct) ใช้สูตรต่างกัน · EAU 2025 จึงให้ <b>biopsy ก่อนเริ่ม systemic therapy ถ้ายังไม่มีผลพยาธิ</b> (เจาะจากก้อนไตหรือจุดแพร่กระจายที่เข้าถึงง่ายกว่า) ร่วมกับประเมิน <b>IMDC risk</b> · cytoreductive nephrectomy ไม่ทำทันทีในทุกราย (CARMENA) · ข้อบ่งชี้อื่น: dx ไม่แน่, abscess/ infected cyst, lymphoma, mets มาไต, ก่อน ablation/ surveillance · สไลด์หน้า 30 ลายมือ <b>\"biopsy แล้วไปให้ยา ∵ โอกาสตัดหมดน้อย\"</b>",
 wrong={
  "A":"ไขมันในก้อน (≤ −10 HU) วินิจฉัย <b>AML</b> ได้จาก CT เลย การเจาะไม่เพิ่มข้อมูลและ AML มีหลอดเลือดผิดปกติเลือดออกง่าย · ไม่มีสถานการณ์ใดที่ macroscopic fat เป็นเหตุให้ต้อง biopsy เพราะตัวไขมันเองคือคำตอบ — biopsy ใช้กับ fat-poor AML ที่ภาพ<b>ไม่เห็น</b>ไขมันต่างหาก",
  "B":"Varicocele ซ้ายที่ไม่ยุบเมื่อนอนบอกว่า<b>ลิ่มมะเร็งอุด left renal vein</b> (left gonadal vein เทเข้า renal vein) → ต้องทำภาพดูระดับ thrombus เพื่อวางแผนผ่าตัด ไม่ใช่เจาะชิ้นเนื้อ · ไม่มีสถานการณ์ใดที่ varicocele เป็นเหตุให้ biopsy เพราะเป็นข้อมูล staging ของหลอดเลือด ไม่ได้ทำให้ชนิดก้อนไม่แน่นอน",
  "D":"Polycythemia เป็น paraneoplastic จาก <b>erythropoietin</b> ที่ก้อนสร้าง ยิ่งสนับสนุนว่าเป็น RCC และมักหายหลังตัดก้อน · ไม่มีสถานการณ์ใดที่ polycythemia เพียงอย่างเดียวเป็นเหตุให้ biopsy เพราะไม่ได้ทำให้ diagnosis ไม่แน่นอนและไม่เปลี่ยนแผนการผ่าตัด",
  "E":"Tumor thrombus ใน IVC (cT3b–c) ยังรักษาเพื่อหายได้ด้วย <b>radical nephrectomy + IVC thrombectomy</b> ถ้าไม่มี mets ภาพเพียงพอไม่ต้องเจาะ · ไม่มีสถานการณ์ใดที่ thrombus เพียงอย่างเดียวเป็นเหตุให้ biopsy — ถ้าต้อง biopsy ในรายที่มี thrombus เหตุผลคือมี mets และต้องให้ยา ไม่ใช่ตัว thrombus"},
 trap="เลือก thrombus ใน IVC หรือ varicocele เพราะคิดว่า 'โรคลุกลาม = ต้องเจาะ' — แต่ thrombus ยังผ่าตัดหายได้ biopsy ไม่เปลี่ยนแผน · ตัวแยกคือ<b>การรักษาหลักเปลี่ยนจากผ่าตัดเป็นยา</b> (มี distant mets) → ต้องรู้ histology ก่อนเลือกยา",
 summary=["Biopsy ก้อนไตทำเมื่อผลเปลี่ยนการรักษา · <b>advanced RCC ก่อนให้ systemic therapy</b> = ข้อบ่งชี้ชัด",
  "Systemic therapy เลือกตาม histology: clear cell → IO + IO/ TKI · non-clear cell ใช้สูตรต่างกัน · ประเมิน IMDC risk",
  "ข้อบ่งชี้ตามสไลด์: Uncertain diagnosis · abscess/ infected cyst (ลายมือ 'มีประวัติไข้สูงมาก่อน') · lymphoma (ลายมือ 'treat ได้ด้วย CMT') · advanced RCC · mets มาไต",
  "เพิ่มตามปัจจุบัน: ก่อน thermal ablation และ active surveillance",
  "ไม่ต้อง biopsy: ไขมัน (AML) · ก้อน enhance ใน pt fit ที่จะผ่า · thrombus ที่ยังผ่าตัดได้",
  "Thrombus/ varicocele ไม่ยุบ = ข้อมูล staging → MRI/ CT ดูระดับ thrombus ไม่ใช่ biopsy"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 30 ระบุ Advanced RCC เป็น primary indication และลายมือให้เหตุผลว่าโอกาสตัดหมดน้อยจึงต้องไปให้ยา ตรงกับ EAU Guidelines 2025 ที่แนะนำ biopsy ก่อน systemic therapy เมื่อยังไม่มีผลพยาธิ · สไลด์จัด limited value ไว้ที่เลือดออกและ seeding แต่ข้อมูลปัจจุบันพบ seeding น้อยมาก เหตุผลหลักที่ไม่ทำ routine จึงอยู่ที่ผลไม่เปลี่ยนแผน · ชิ้นเนื้ออาจเจาะจากจุดแพร่กระจายแทนได้",
 mnemonic="<b>'Biopsy เมื่อจะไม่ผ่า: ให้ยา · จี้ · เฝ้าดู · โรคอื่น'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer 2025; Méjean A et al. CARMENA (N Engl J Med 2018)",
 variants=["หญิงเคยเป็นมะเร็งเต้านมระยะกระจาย พบก้อนไตใหม่ 2 cm → biopsy แยก metastasis to kidney จาก primary RCC เพราะการรักษาต่างกัน",
  "ชาย 70 ปีก้อนไต 7 cm ร่วม lung mets biopsy ได้ clear cell IMDC intermediate risk → เริ่ม IO-based combination ก่อน ไม่ทำ cytoreductive nephrectomy ทันที",
  "ชาย 62 ปีก้อน RCC ที่ thrombus ขึ้นถึง right atrium ไม่มี mets → radical nephrectomy + thrombectomy ร่วม cardiopulmonary bypass ไม่ต้อง biopsy"])

mk(Q, 55, [31],
 stem="A 57-year-old man is found to have a 6-cm enhancing mass confined to the left kidney, with no venous thrombus, enlarged lymph nodes, or distant metastases. He has normal renal function and no significant comorbidity. What is the most appropriate primary treatment?",
 opts=["Surgical excision with clear margins","External beam radiotherapy","Immune checkpoint inhibitor combination","Platinum-based cytotoxic chemotherapy","Active surveillance with serial imaging"],
 interp="ชาย 57 ปี ก้อนไต enhance 6 cm จำกัดในไต ไม่มี thrombus/ LN/ mets = <b>localized RCC (cT1b)</b> pt fit → ถามการรักษาหลัก · หลักคือ RCC ดื้อรังสีและเคมี การหายขาดมาจาก<b>การผ่าตัด</b>",
 why="RCC <b>ดื้อต่อรังสีรักษาแบบ conventional และเคมีบำบัด cytotoxic</b> → การรักษาเดียวที่ให้โอกาส<b>หายขาด</b>ใน localized RCC คือ<b>ผ่าตัดเอาก้อนออกให้ขอบปลอดมะเร็ง (negative margin)</b> · ขอบแค่ไหนพอ: ขอบปลอดมะเร็ง<b>แม้เพียงบาง ๆ</b> ก็เพียงพอ (EAU: minimal tumour-free margin; enucleation ทำได้) ไม่ต้องเผื่อ 1 cm แบบเดิม · เลือก <b>partial vs radical</b> ตามขนาด ตำแหน่ง และ<b>การทำงานของไต</b> — ก้อน 6 cm (T1b) ทำ partial ถ้าทำได้ทางเทคนิค ไม่เช่นนั้น radical · approach open/ laparoscopic/ robotic ผล oncologic ใกล้เคียงกัน · หลังผ่าตัด ccRCC กลุ่ม intermediate-high/ high risk พิจารณา <b>adjuvant pembrolizumab 1 ปี</b> (KEYNOTE-564 เพิ่มทั้ง DFS และ OS) · ยาเดิมอย่าง interferon/ IL-2 เลิกใช้แล้ว · สไลด์หน้า 31 <b>Surgery --- main for curative treatment</b> และลายมือ <b>\"ตัดได้ free margin (แค่ 1 mm ก็พอ) → cure\"</b>",
 wrong={
  "B":"RCC <b>radioresistant</b> ต่อ conventional RT การฉายรังสีไม่ทำให้ก้อนในไตหายขาดและไม่ใช้เป็น adjuvant · ใช้ประคับประคองจุดแพร่กระจาย · จะถูกถ้าผู้ป่วยเคยผ่าตัด RCC แล้วมาด้วยปวดกระดูกสันหลังจาก bone mets จุดเดียว ไม่มี cord compression และต้องการลดปวด",
  "C":"IO combination (pembrolizumab + axitinib, nivolumab + ipilimumab) เป็นมาตรฐาน first-line ของ <b>metastatic</b> ccRCC — ใช้แทนการผ่าตัดใน localized ไม่ได้ มีเพียง pembrolizumab ตัวเดียวเป็น adjuvant หลังผ่า · จะถูกถ้าชาย 62 ปี ccRCC กระจายไปปอดและตับ IMDC intermediate risk",
  "D":"ccRCC <b>ดื้อเคมีบำบัด</b> cytotoxic ทั่วไป · platinum-based ใช้ใน RCC ชนิดหายากคือ <b>collecting duct carcinoma และ renal medullary carcinoma</b> · จะถูกถ้าชายผิวดำ 24 ปีมี sickle cell trait เป็น renal medullary carcinoma กระจายไปต่อมน้ำเหลืองและปอด",
  "E":"Active surveillance ใช้กับ small renal mass (≤4 cm) ในผู้สูงอายุหรือโรคร่วมมาก เพราะโตช้าและเสี่ยงกระจายต่ำ — ผู้ป่วย 57 ปี fit ก้อน 6 cm การรอเสียโอกาสหายขาด · จะถูกถ้าหญิง 88 ปีติดเตียงหลัง stroke มีก้อนไต enhance 1.5 cm พบโดยบังเอิญ"},
 trap="คิดว่า RCC ทุกระยะต้องให้ 'ยาใหม่' หรือรังสีเสริมแบบมะเร็งอื่น — RCC ดื้อรังสีและเคมี · localized → ผ่าตัดคือทางหายขาด · ยา IO ใช้เมื่อกระจาย หรือเป็น adjuvant หลังผ่าในกลุ่มเสี่ยงสูงเท่านั้น",
 summary=["Localized RCC → <b>ผ่าตัดให้ได้ negative margin</b> = การรักษาหลักเพื่อ cure",
  "Margin: ขอบปลอดมะเร็งบาง ๆ ก็พอ (ลายมือ 'แค่ 1 mm ก็พอ') · enucleation ทำได้",
  "RCC ดื้อ conventional RT และ cytotoxic chemo · RT ใช้ประคับประคอง bone/ brain mets",
  "Partial vs radical ตามขนาด ตำแหน่ง และ renal function · open/ lap/ robotic ผลใกล้เคียงกัน",
  "Adjuvant pembrolizumab 1 ปี หลังผ่า ccRCC intermediate-high/ high risk (KEYNOTE-564)",
  "Metastatic ccRCC → IO-based combination · active surveillance เฉพาะ SRM ใน pt สูงอายุ/ โรคร่วมมาก"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 31 ระบุ Surgery เป็น main for curative treatment ตรงกับ EAU Guidelines 2025 และ NCCN Kidney Cancer 2025 · ลายมือ 'แค่ 1 mm ก็พอ' สอดคล้องกับหลักปัจจุบันว่าขอบปลอดมะเร็งเพียงเล็กน้อยก็พอ แต่ไม่ใช่ตัวเลขกำหนดตายตัว · สิ่งที่สไลด์ไม่ได้กล่าว: adjuvant pembrolizumab ในกลุ่มเสี่ยงสูง ซึ่งเป็นมาตรฐานใหม่ตั้งแต่ปี 2021–2024",
 mnemonic="<b>'RCC: มีดคือยา — Cut to Cure'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer 2025; Choueiri TK et al. KEYNOTE-564 overall survival (N Engl J Med 2024)",
 variants=["ผู้ป่วยหลัง radical nephrectomy พยาธิเป็น ccRCC pT3a grade 4 ไม่มี mets → adjuvant pembrolizumab 1 ปี",
  "ผู้ป่วยหลัง partial nephrectomy พยาธิรายงาน positive margin จุดเล็ก ภาพไม่เห็นก้อนเหลือ → ติดตามด้วยภาพใกล้ชิด ไม่จำเป็นต้องผ่าซ้ำทันที",
  "ผู้ป่วย RCC กระจายไปสมอง 1 ก้อนขนาด 2 cm → stereotactic radiosurgery ควบคุมเฉพาะที่ได้ดีแม้ RCC ดื้อ conventional RT"])

mk(Q, 56, [31],
 stem="A 64-year-old man who underwent left nephrectomy for trauma 20 years ago has a 5-cm enhancing exophytic mass in the lower pole of his remaining right kidney. Serum creatinine is 1.7 mg/dL, and there is no venous thrombus, nodal enlargement, metastasis, or family history of renal tumors. Which factor is most decisive in choosing the type of nephrectomy?",
 opts=["Preservation of renal function","Extension of tumor into the renal vein","Tumor size and anatomic complexity","Germline von Hippel-Lindau mutation","Choice of open or robotic approach"],
 interp="ชาย 64 ปี<b>ไตเหลือข้างเดียว</b> (solitary kidney) Cr 1.7 มีก้อน RCC 5 cm ไม่มี thrombus/ mets/ ประวัติครอบครัว → ถามปัจจัยชี้ขาดระหว่าง partial vs radical · หลักคือ radical = ต้องฟอกไตตลอดชีวิต",
 why="การเลือก <b>radical หรือ partial nephrectomy</b> อาศัยขนาด/ ความซับซ้อนของก้อน การลามหลอดเลือด และ<b>การทำงานของไต</b> — ในผู้ป่วย<b>ไตข้างเดียว</b> ไตมีก้อนสองข้าง หรือ CKD ปัจจัยชี้ขาดคือ<b>ไต</b>: radical nephrectomy ใน solitary kidney = <b>anephric ต้องฟอกไตตลอดชีวิต</b> ซึ่งเพิ่มอัตราตายจากโรคหัวใจและคุณภาพชีวิตแย่ลงมาก จึงเป็น <b>absolute indication ของ nephron-sparing surgery</b> (partial หรือ ablation) แม้ก้อนใหญ่กว่า 4 cm หรือซับซ้อน · relative indication: ไตอีกข้างเสี่ยงเสื่อม (DM, HT, นิ่ว, CKD) หรือ hereditary RCC (VHL) · elective: ไตอีกข้างปกติ ก้อน T1 · การผ่าใน solitary kidney ควรลด warm ischemia (&lt;25 นาที) หรือใช้ cold ischemia/ off-clamp · ผล oncologic ของ partial ใน T1 เทียบเท่า radical · สไลด์หน้า 31 <b>Radical / Partial</b> ตาม <b>Renal function status</b>",
 wrong={
  "B":"การลามเข้า renal vein (cT3a) ในผู้ป่วยที่ไตอีกข้างปกติทำให้เลือก <b>radical nephrectomy + thrombectomy</b> เพราะ partial เอา thrombus ออกอย่างปลอดภัยได้ยาก — ผู้ป่วยในโจทย์ไม่มี thrombus · จะถูกถ้าชาย 55 ปีไตอีกข้างปกติ ก้อน 5 cm มี tumor thrombus ใน renal vein ทำให้ต้องเลือก radical",
  "C":"ขนาดและ nephrometry score (R.E.N.A.L.) ใช้ตัดสินในผู้ป่วย<b>ไตสองข้างปกติ</b> ว่า partial ทำได้ทางเทคนิคหรือไม่ — ใน solitary kidney แม้ก้อนซับซ้อนก็ยังพยายาม partial · จะถูกถ้าหญิง 50 ปีไตอีกข้างปกติ ก้อน 6.5 cm อยู่ลึกกลาง hilum แทรก collecting system ทำให้เลือก radical",
  "D":"VHL ทำให้เกิด RCC หลายก้อนทั้งสองข้างตลอดชีวิต จึงใช้ nephron-sparing และรอผ่าเมื่อก้อนใหญ่สุดถึง ~3 cm — ผู้ป่วยในโจทย์ไม่มีประวัติครอบครัว · จะถูกถ้าชาย 32 ปีมี VHL, hemangioblastoma ที่ cerebellum และก้อนไตหลายก้อนทั้งสองข้าง",
  "E":"Open/ laparoscopic/ robotic เป็นเรื่องวิธีเข้าถึง ทำได้ทั้ง radical และ partial ผล oncologic ใกล้เคียงกัน · ไม่มีสถานการณ์ใดที่ approach เป็นตัวตัดสิน radical vs partial เพราะ approach เลือกหลังจากตัดสินชนิดผ่าตัดแล้วตามก้อนและไต"},
 trap="เห็นก้อน 5 cm (&gt;4 cm) แล้วคิดว่าขนาดต้องเป็นตัวตัดสินและ partial ทำไม่ได้ — ใน solitary kidney การ<b>รักษาไต</b>สำคัญกว่าเกณฑ์ขนาด · ถามตัวเองเสมอว่าหลังผ่า radical ผู้ป่วยจะเหลือไตพอไหม",
 summary=["Solitary kidney/ bilateral RCC/ CKD → <b>renal function</b> เป็นตัวชี้ขาด = absolute indication ของ nephron-sparing",
  "Radical ใน solitary kidney = anephric ฟอกไตตลอดชีวิต",
  "ข้อบ่งชี้ NSS: absolute (ไตเดียว สองข้าง) · relative (DM HT CKD นิ่ว hereditary RCC) · elective (ไตอีกข้างปกติ T1)",
  "ไตสองข้างปกติ: ตัดสินตามขนาด ตำแหน่ง nephrometry และ thrombus",
  "Renal vein thrombus → radical + thrombectomy",
  "Approach open/ lap/ robotic ไม่ใช่ตัวตัดสินชนิดผ่าตัด · ลด warm ischemia ใน solitary kidney"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 31 วาง Radical/ Partial คู่กับ Renal function status ตรงกับ EAU Guidelines 2025 และ AUA Renal Mass 2021 ที่ให้ nephron-sparing เป็นทางเลือกแรกเมื่อเสี่ยงไตวาย (solitary kidney, bilateral, CKD) · สไลด์ไม่ได้แยกระดับ absolute/ relative/ elective ซึ่งตำราใช้จัดลำดับ · ผู้ป่วยในโจทย์ partial ยากขึ้นทางเทคนิคแต่คุ้มกว่าการฟอกไต",
 mnemonic="<b>'ไตเหลือข้างเดียว = เก็บเนื้อไตไว้ก่อน (Save the nephron)'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; AUA Guideline: Renal Mass and Localized Renal Cancer (2021); Campbell-Walsh-Wein Urology 13th ed. (2025) — Partial nephrectomy",
 variants=["ชาย 60 ปี RCC 3 cm ทั้งสองข้างพร้อมกัน → partial nephrectomy ทีละข้าง หรือ partial ข้างหนึ่ง + ablation อีกข้าง",
  "หญิง 58 ปี DM HT eGFR 50 ก้อน RCC 3.5 cm ไตอีกข้างปกติ → relative indication เลือก partial เพื่อลดเสี่ยง CKD ลุกลาม",
  "ผู้ป่วยไตข้างเดียวก้อน RCC 2.5 cm แต่ไม่ fit ผ่าตัด → thermal ablation เพื่อรักษาเนื้อไต"])

save(Q, OUT)

mk(Q, 57, [32],
 stem="A fit 61-year-old man has a 9-cm enhancing renal mass confined to the kidney. What is the standard operation?",
 opts=["Partial nephrectomy","Radical nephrectomy","Radical nephroureterectomy with bladder cuff","Percutaneous cryoablation","Simple nephrectomy"],
 interp="ชาย 61 ปี fit ก้อนไต enhance <b>9 cm</b> จำกัดในไต = RCC <b>cT2a</b> (&gt;7–10 cm) → ถามการผ่าตัดมาตรฐาน · หลักคือก้อนใหญ่ ไตอีกข้างปกติ = <b>radical nephrectomy</b> (gold standard)",
 why="ก้อน RCC ขนาดใหญ่ <b>&gt;7 cm (T2)</b> ที่จำกัดในไต มาตรฐานคือ <b>radical nephrectomy</b> — เอาไต + ไขมันรอบไต + Gerota's fascia ออก en bloc ร่วม early vascular control (adrenal และ LN เฉพาะมีข้อบ่งชี้) · เหตุที่ไม่เลือก partial: ก้อนใหญ่มักลึกถึง renal sinus/ collecting system เนื้อไตที่เหลือน้อย ภาวะแทรกซ้อน (urine leak, เลือดออก) และ positive margin สูงขึ้น ขณะที่ประโยชน์ด้านไตลดลง · EAU 2025: <b>T2 ทำ radical</b> เมื่อไตอีกข้างปกติ · partial ใน T2 เฉพาะ solitary kidney/ CKD ที่ทำได้ · <b>T1b (4–7 cm) ให้ partial ถ้าทำได้ทางเทคนิค</b> · T1a = partial มาตรฐาน · approach: <b>laparoscopic radical</b> เป็นมาตรฐานใน T2 ที่ไม่มี thrombus/ LN โต (open ถ้าก้อนใหญ่มากหรือลาม) · ไม่ต้องตัดท่อไตทั้งเส้นเพราะ RCC ไม่ใช่มะเร็งเยื่อบุ · สไลด์หน้า 32 <b>Gold standard treatment for large renal cell carcinoma</b>",
 wrong={
  "A":"Partial nephrectomy เป็นมาตรฐานของ T1a และ<b>เลือกก่อนใน T1b</b> ถ้าทำได้ — ก้อน 9 cm ในไตสองข้างปกติ partial เสี่ยง urine leak เลือดออก margin บวก และเหลือเนื้อไตน้อย · จะถูกถ้าหญิง 52 ปีมีก้อน RCC 3 cm exophytic ที่ขั้วล่างไต และไตอีกข้างปกติ",
  "C":"Radical nephroureterectomy + bladder cuff เป็นมาตรฐานของ <b>upper tract urothelial carcinoma</b> high-risk เพราะมะเร็งเกิดซ้ำตามท่อไตและรูเปิดท่อไต — RCC เป็นมะเร็งเนื้อไต ไม่ต้องตัดท่อไตทั้งเส้น · จะถูกถ้าชาย 70 ปีสูบบุหรี่ ก้อนในกรวยไต 3 cm ureteroscopic biopsy เป็น high-grade urothelial carcinoma",
  "D":"Cryoablation ใช้กับก้อน<b>≤3 cm</b> (T1a) ในผู้ป่วยไม่ fit ผ่าตัด และก้อนไม่ใกล้ collecting system — ก้อน 9 cm จี้ไม่หมดและเกิดซ้ำสูง · จะถูกถ้าหญิง 84 ปี aortic stenosis รุนแรง มีก้อน RCC 2.8 cm exophytic ด้านหลังไต ห่าง collecting system",
  "E":"Simple nephrectomy เอาเฉพาะไต<b>ไม่เอา Gerota's fascia และไขมันรอบไต</b> ใช้กับโรคไม่ร้าย — ใน RCC เสี่ยงเหลือมะเร็งที่ perinephric fat (pT3a) · จะถูกถ้าหญิง 45 ปีไตซ้ายฝ่อ split function 5% จาก UPJ obstruction เรื้อรัง ปวดและติดเชื้อซ้ำ"},
 trap="จำว่า 'partial ดีกว่าเพราะรักษาไต' จึงเลือก partial ทุกขนาด — partial เป็นมาตรฐานใน T1 (≤7 cm) ที่ทำได้ทางเทคนิค · &gt;7 cm + ไตอีกข้างปกติ = radical · คนที่สับสน RCC กับ UTUC จะเลือก nephroureterectomy",
 summary=["RCC ก้อนใหญ่ &gt;7 cm (T2) จำกัดในไต ไตอีกข้างปกติ → <b>radical nephrectomy</b> = gold standard",
  "T staging: T1a ≤4 · T1b &gt;4–7 · T2a &gt;7–10 · T2b &gt;10 cm (จำกัดในไต)",
  "T1a → partial มาตรฐาน · T1b → partial ถ้าทำได้ · T2 → radical (partial เฉพาะ solitary kidney/ CKD)",
  "Radical = ไต + perirenal fat + Gerota's fascia en bloc · early vascular control · adrenal/ LN ตามข้อบ่งชี้",
  "Laparoscopic radical = มาตรฐานใน T2 ที่ไม่มี thrombus/ LN โต · open ถ้าลามมาก",
  "UTUC → nephroureterectomy + bladder cuff ≠ RCC"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 32 ให้ radical nephrectomy เป็น gold standard ของ large RCC ตรงกับ EAU Guidelines 2025 (T2 ทำ radical เมื่อไตอีกข้างปกติ) · ลายมือเขียน '(&gt; 7 cm)' แล้วขีดต่อ 'T1b' ซึ่งไม่ตรงกัน เพราะ &gt;7 cm = T2 ส่วน T1b คือ &gt;4–7 cm ที่ปัจจุบันเลือก partial ก่อนถ้าทำได้ — ยึด TNM 8th (AJCC 2017): large = T2",
 mnemonic="<b>'เกิน 7 = Radical · ไม่ถึง 4 = Partial'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; AJCC Cancer Staging Manual 8th ed. (2017) — Kidney; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ชาย 66 ปีก้อน RCC 12 cm มี thrombus ใน IVC ระดับใต้ตับ ไม่มี mets → open radical nephrectomy + IVC thrombectomy",
  "หญิง 55 ปีก้อน RCC 6 cm exophytic ไตอีกข้างปกติ → partial nephrectomy ถ้าทำได้ทางเทคนิค (T1b)",
  "หญิง 72 ปีก้อน RCC 8 cm โรคร่วมพอผ่าตัดได้ ไม่มี thrombus/ LN โต → laparoscopic radical nephrectomy"])

mk(Q, 58, [32, 's4'],
 stem="A 59-year-old woman has a 10-cm renal cell carcinoma without local invasion. Which tissues should be removed en bloc?",
 opts=["The kidney alone","Kidney, perirenal fat, and Gerota's fascia","Kidney, entire ureter, and a cuff of bladder","Kidney, Gerota's fascia, and adjacent colon","Tumor with a rim of normal parenchyma"],
 interp="หญิง 59 ปี RCC <b>10 cm</b> ไม่ลามออกนอก = T2 → ถามว่าการผ่าตัดเอาเนื้อเยื่ออะไรออก<b>เป็นก้อนเดียว (en bloc)</b> · หลักคือ Gerota's fascia คือขอบเขตธรรมชาติของไต = ขอบของ radical nephrectomy",
 why="ไตอยู่ใน <b>perirenal (perinephric) fat</b> ซึ่งถูกห่อด้วย <b>Gerota's fascia</b> (renal fascia) — เป็นช่องที่มะเร็งลามออกนอกไตเป็นด่านแรก (pT3a = ลาม perinephric/ sinus fat · ทะลุ Gerota's = T4) · radical nephrectomy จึงเอา<b>ไต + perirenal fat + Gerota's fascia ออก en bloc</b> โดยผ่าอยู่<b>นอก</b> Gerota's fascia ไม่เปิดเข้าใกล้ก้อน (กันเนื้องอกแตกหกหรือเหลือ) · ส่วนประกอบเสริม: <b>adrenal ข้างเดียวกัน</b>เฉพาะเมื่อภาพเห็นลามหรือผิดปกติ (EAU: ไม่ทำ routine ถ้า adrenal ปกติ) · <b>LND</b> เฉพาะเมื่อ LN โต (staging) · ท่อไตผูกตัดที่ระดับสะดวก ไม่เอาทั้งเส้น · ถ้ามี thrombus เปิด renal vein/ IVC เอา thrombus ออกด้วย · สไลด์หน้า 32 <b>Remove kidney with Gerota’s fascia</b> ลายมือ <b>\"enbloc\"</b>",
 wrong={
  "A":"เอาไตอย่างเดียว (simple nephrectomy) ใช้กับไตไม่ทำงานจากโรคไม่ร้าย — ใน RCC ก้อนใหญ่อาจลาม perinephric fat ระดับที่ภาพมองไม่เห็น การทิ้งไขมันรอบไตเสี่ยงเหลือมะเร็ง · จะถูกถ้าชาย 50 ปีไตขวาฝ่อไม่ทำงานจาก renal artery stenosis และความดันสูงที่ควบคุมด้วยยาไม่ได้",
  "C":"ไต + ท่อไตทั้งเส้น + bladder cuff = <b>radical nephroureterectomy</b> ของ UTUC เพราะเยื่อบุทั้งแนวเสี่ยงเกิดซ้ำ · RCC ตัดท่อไตที่ระดับสะดวกยาวเท่าปกติ (ชีทหน้า 4 เขียนตรงกัน) · จะถูกถ้าหญิง 68 ปีปัสสาวะเป็นเลือด ก้อนในท่อไตส่วนต้น ureteroscopic biopsy เป็น high-grade urothelial carcinoma",
  "D":"การตัดลำไส้ใหญ่ร่วม en bloc ทำเมื่อก้อน<b>ลามทะลุ Gerota's fascia เข้าอวัยวะข้างเคียง (T4)</b> — ก้อนในโจทย์ไม่ลามเฉพาะที่ · จะถูกถ้าชาย 63 ปีก้อน RCC ไตซ้ายลามทะลุ Gerota's fascia เข้า descending colon โดยไม่มี mets ไกล",
  "E":"ตัดก้อนพร้อมขอบเนื้อไตปกติ = <b>partial nephrectomy</b> มาตรฐานของ T1a — ก้อน 10 cm ในไตอีกข้างปกติไม่เหมาะ เสี่ยง margin บวกและ urine leak · จะถูกถ้าชาย 48 ปีก้อน RCC 2.5 cm exophytic ที่ขั้วบนไต และไตอีกข้างปกติ"},
 trap="จำ 'radical' ว่าต้องเอาออกให้มากที่สุด จึงเลือกท่อไตทั้งเส้นหรืออวัยวะข้างเคียง — radical ของ RCC คือเอาถึงขอบเขต <b>Gerota's fascia</b> · ท่อไต + bladder cuff เป็นของ UTUC · อวัยวะข้างเคียงเฉพาะ T4",
 summary=["Radical nephrectomy = <b>ไต + perirenal fat + Gerota's fascia en bloc</b> (ผ่านอก Gerota's fascia)",
  "Gerota's fascia = ด่านกั้นการลาม · ลาม perinephric/ sinus fat = pT3a · ทะลุ Gerota's = T4",
  "Adrenal ข้างเดียวกัน: เฉพาะภาพผิดปกติหรือลามเข้า (ไม่ routine)",
  "Regional LND: ถ้ามี LN โต (ลายมือ 'ถ้ามี LN โต') · cN0 ไม่ต้อง",
  "ท่อไตตัดที่ระดับปกติ · ท่อไตทั้งเส้น + bladder cuff = nephroureterectomy ของ UTUC",
  "Partial = ตัดก้อน + ขอบเนื้อไตปกติ (T1) · simple = ไตอย่างเดียว (โรคไม่ร้าย)"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 32 และชีทหน้า 4 ตรงกันว่าเอาไต ไขมันรอบไต และ Gerota's fascia ออกเป็นก้อนเดียว ตรงกับ EAU Guidelines 2025 · จุดต่างคือสไลด์ให้ Excision of ipsilateral adrenal gland เป็นส่วนหนึ่งของ radical แบบดั้งเดิม (Robson) แต่ปัจจุบันไม่ตัด adrenal ถ้าภาพปกติและไม่มีการลามโดยตรง เพราะไม่เพิ่มการรอดชีวิต",
 mnemonic="<b>'Radical = ห่อทั้งถุง: ไต + ไขมัน + Gerota'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Open surgery of the kidney; Sabiston Textbook of Surgery 21st ed. (2022) — Urologic surgery",
 variants=["ก้อน RCC ขั้วบน 9 cm ที่ CT เห็นลามเข้า adrenal ข้างเดียวกัน → radical nephrectomy เอา adrenal ออก en bloc",
  "ระหว่าง radical nephrectomy คลำพบ LN ข้าง aorta โตแข็ง → ทำ regional LND เพื่อ staging",
  "ก้อน RCC 7.5 cm ที่ขั้วล่าง adrenal ปกติในภาพ → adrenal-sparing radical nephrectomy"])

save(Q, OUT)

mk(Q, 59, [32, 's4'],
 stem="A 66-year-old man with gross hematuria is found to have an 8-cm heterogeneously enhancing mass arising from the cortex of the right kidney and invading the collecting system. Urine cytology is negative, the adrenal gland and lymph nodes appear normal, and there is no venous thrombus. During open surgical removal of the tumor, which step is correct?",
 opts=["Excise the entire ureter with a bladder cuff","Incise Gerota's fascia to expose the tumor","Ligate the renal artery before the vein","Mobilize the kidney before hilar dissection","Perform regional lymphadenectomy"],
 interp="ชาย 66 ปี hematuria ก้อน 8 cm เกิดจาก<b>เนื้อไต (cortex)</b> ลามเข้า collecting system cytology ลบ adrenal/ LN ปกติ = RCC T2 → ถามขั้นตอนผ่าตัดที่ถูก · หลักคือ <b>early vascular control</b>",
 why="หลักของ radical nephrectomy คือ<b>ควบคุมหลอดเลือดที่ hilum ก่อนจับหรือเคลื่อนไต</b> (early vascular control): ผูก <b>renal artery ก่อน</b> แล้วจึงผูก renal vein — ถ้าผูก vein ก่อนขณะ artery ยังเปิด ไตจะคั่งเลือดบวม เลือดออกจาก collateral มาก · การคุมหลอดเลือดก่อนเคลื่อนไตยังลดเลือดออกจาก collateral ที่ขยายรอบก้อนใหญ่ และลดการบีบเซลล์มะเร็ง/ thrombus เข้ากระแสเลือด · open approach ผ่านหน้าท้อง (transperitoneal) ช่วยให้ถึง hilum ก่อน · RCC ที่ลามเข้า collecting system ทำให้ hematuria ได้แต่<b>ยังเป็น RCC</b> ท่อไตผูกตัดที่ระดับปกติ ไม่ต้องเอาทั้งเส้น · ผ่าอยู่นอก Gerota's fascia · adrenal/ LN ปกติ → ไม่ต้อง adrenalectomy/ LND · สไลด์หน้า 32 <b>Early vascular control</b> และชีทหน้า 4 <b>\"ผ่าเข้าทางหน้าท้องเพื่อจะได้ผูกหลอดเลือดแดงและดำของไตก่อน\"</b>",
 wrong={
  "A":"ตัดท่อไตทั้งเส้น + bladder cuff เป็นของ <b>UTUC</b> (urothelial carcinoma ของกรวยไต/ ท่อไต) — ก้อนนี้เกิดจาก cortex แค่ลามเข้า collecting system และ cytology ลบ จึงเป็น RCC ที่ตัดท่อไตระดับปกติ · จะถูกถ้าชาย 72 ปีมีก้อนเกิดในกรวยไต ureteroscopic biopsy เป็น high-grade urothelial carcinoma",
  "B":"การเปิด Gerota's fascia แล้วเลาะไขมันออกเพื่อเห็นก้อนเป็นขั้นตอนของ <b>partial nephrectomy</b> — ใน radical ต้องอยู่นอก Gerota's fascia เพื่อเอาไขมันรอบไตออกทั้งหมด · จะถูกถ้าหญิง 50 ปีก้อน RCC 3 cm exophytic ที่ขั้วล่าง ไตอีกข้างปกติ กำลังทำ open partial nephrectomy",
  "D":"การเคลื่อนไตก่อนคุม hilum ทำให้เลือดออกจาก collateral รอบก้อนมาก และบีบก้อน/ thrombus เข้ากระแสเลือด — ผิดหลัก early vascular control · ไม่มีสถานการณ์ใดที่การเคลื่อนไตที่มีมะเร็งก้อนใหญ่ออกทั้งหมดก่อนคุม renal artery เป็นขั้นที่ถูก เพราะหลักนี้ใช้กับ radical nephrectomy ทุกแบบ",
  "E":"Regional LND ทำเมื่อ <b>LN โตในภาพหรือคลำได้ระหว่างผ่า</b> เพื่อ staging · ใน cN0 RCT (EORTC 30881) ไม่พบประโยชน์ต่อการรอดชีวิต — ผู้ป่วยในโจทย์ LN ปกติ · จะถูกถ้าชาย 60 ปีก้อน RCC 8 cm ที่ CT พบ LN ข้าง aorta โต 2 cm และไม่มี mets ไกล"},
 trap="เห็น hematuria + ก้อนลาม collecting system แล้วคิดเป็น urothelial จึงเลือกตัดท่อไตทั้งเส้น — ดูต้นกำเนิด: ก้อน<b>เกิดจาก cortex</b> enhance ไม่สม่ำเสมอ cytology ลบ = RCC · จำว่า radical = อยู่นอก Gerota's + ผูก artery ก่อน",
 summary=["Radical nephrectomy: <b>early vascular control</b> — ผูก <b>renal artery ก่อน renal vein</b> ก่อนเคลื่อนไต",
  "ผูก vein ก่อน artery → ไตคั่งบวม เลือดออกมาก",
  "ผ่านอก Gerota's fascia เอาไต + perirenal fat en bloc · เปิด Gerota's = ขั้นตอนของ partial",
  "ท่อไตผูกตัดระดับปกติ · ท่อไตทั้งเส้น + bladder cuff = nephroureterectomy ของ UTUC",
  "Adrenal/ LND เฉพาะมีข้อบ่งชี้ (ภาพผิดปกติ/ LN โต) · cN0 LND ไม่เพิ่ม survival (EORTC 30881)",
  "RCC ลามเข้า collecting system ทำให้ hematuria ได้ — แยกจาก UTUC ด้วยตำแหน่งต้นกำเนิด ลักษณะ enhancement และ cytology/ ureteroscopy"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 32 ระบุ Early vascular control และชีทหน้า 4 ระบุผูกหลอดเลือดแดงและดำก่อน ตรงกับ Campbell-Walsh-Wein 13e (2025) · สไลด์ยังระบุ Excision of ipsilateral adrenal gland และ Regional lymphadenectomy เป็นส่วนประกอบ แต่ EAU Guidelines 2025 ไม่แนะนำทำ routine เมื่อ adrenal ปกติและ cN0 — จึงไม่ใช้สองเรื่องนั้นเป็นคำตอบ",
 mnemonic="<b>'A before V: Artery ก่อน Vein ก่อนจับไต'</b>",
 guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Open surgery of the kidney; EAU Guidelines on Renal Cell Carcinoma 2025; Blom JHM et al. EORTC 30881 (Eur Urol 2009)",
 variants=["ก้อน RCC มี thrombus ใน IVC ระดับใต้ตับ → คุม IVC เหนือและใต้ thrombus + contralateral renal vein ก่อนเปิด IVC เอา thrombus ออก",
  "Laparoscopic radical nephrectomy → ใช้ clip/ stapler คุม renal artery ก่อน renal vein ตามหลักเดียวกับ open",
  "ระหว่าง radical nephrectomy ทาง flank ฉีกเข้า pleura → เย็บปิดและดูดลมออก ตรวจ chest X-ray หลังผ่าหา pneumothorax"])

mk(Q, 60, [33],
 stem="A 48-year-old woman with no medical illness is found incidentally to have a 3-cm enhancing, exophytic mass in the lower pole of the left kidney. The contralateral kidney is normal, eGFR is 95 mL/min/1.73 m², and staging CT shows no metastases. What is the standard treatment?",
 opts=["Radical nephrectomy","Active surveillance","Percutaneous cryoablation","Partial nephrectomy","Tyrosine kinase inhibitor therapy"],
 interp="หญิง 48 ปีสุขภาพดี ก้อนไต enhance <b>3 cm</b> exophytic ไตอีกข้างปกติ ไม่มี mets = RCC <b>cT1a</b> → ถามการรักษามาตรฐาน · หลักคือก้อนเล็ก &lt;4 cm ใน pt fit = nephron-sparing (partial)",
 why="Small renal mass (≤4 cm, <b>T1a</b>) ในผู้ป่วย fit มาตรฐานคือ <b>partial nephrectomy</b> — ผล oncologic (cancer-specific survival &gt;95%) <b>เทียบเท่า radical</b> แต่<b>เก็บเนื้อไต</b> ลดความเสี่ยง CKD ใหม่และโรคหัวใจหลอดเลือดที่ตามมาจากไตเสื่อม · ขั้นตอน: หนีบ renal artery (warm ischemia สั้น หรือ off-clamp) ตัดก้อนพร้อมขอบเนื้อไตปกติบาง ๆ เย็บ collecting system/ หลอดเลือดที่พื้นแผล แล้ว renorrhaphy · ภาวะแทรกซ้อน: เลือดออก urine leak (urinoma) pseudoaneurysm · ก้อน exophytic ขั้วล่างทำ partial ง่าย (R.E.N.A.L. score ต่ำ) · approach open/ lap/ <b>robotic</b> · thermal ablation และ active surveillance เป็นทางเลือกเมื่อ<b>ไม่ fit</b>หรืออายุมาก ไม่ใช่มาตรฐานในผู้ป่วยอายุน้อยแข็งแรง · สไลด์หน้า 33 <b>Partial nephrectomy – Standard treatment of small renal mass &lt; 4 cm</b> ลายมือ <b>\"→ โอกาสไตวาย ↓\"</b>",
 wrong={
  "A":"Radical nephrectomy คุมมะเร็งได้ดีเท่ากัน แต่เสียไตทั้งข้างโดยไม่จำเป็น เพิ่มความเสี่ยง CKD และโรคหัวใจ — ก้อน 3 cm exophytic ทำ partial ได้ง่าย · จะถูกถ้าชาย 58 ปีไตอีกข้างปกติ ก้อน RCC 6.5 cm อยู่ลึกกลาง hilum ติด renal vessels จน partial ทำไม่ได้ทางเทคนิค",
  "B":"Active surveillance เหมาะกับ SRM ในผู้สูงอายุ/ โรคร่วมมาก อายุขัยสั้น (SRM โตช้า ~0.1–0.3 cm/ปี เริ่มรักษาเมื่อโต &gt;0.5 cm/ปี หรือ &gt;4 cm) — หญิง 48 ปีอายุขัยยาว · จะถูกถ้าชาย 89 ปีโรคหลอดเลือดหัวใจรุนแรงหลายเส้น อายุขัยคาดไม่เกิน 3 ปี มีก้อนไต enhance 1.5 cm",
  "C":"Cryoablation/ RFA เป็นทางเลือกของ T1a ในผู้ป่วย<b>ไม่ fit ผ่าตัด</b> ก้อน ≤3 cm ไม่ใกล้ collecting system — local recurrence สูงกว่า partial และต้อง biopsy ก่อน · จะถูกถ้าชาย 81 ปี COPD รุนแรงเสี่ยงสูงต่อการดมยา มีก้อน RCC 2.5 cm exophytic ด้านหลังไต ห่าง collecting system",
  "E":"TKI (sunitinib, pazopanib, cabozantinib) ใช้ใน <b>metastatic</b> RCC ปัจจุบันมักให้คู่ IO — ไม่ใช่การรักษา localized T1a และไม่ทำให้หายขาด · จะถูกถ้าชาย 66 ปี ccRCC กระจายไปปอดและกระดูก ที่รับ immunotherapy ไม่ได้เพราะโรค autoimmune รุนแรง"},
 trap="คิดว่า 'มะเร็งต้องตัดทั้งอวัยวะ' จึงเลือก radical หรือเห็นก้อนเล็กแล้วเลือกจี้/ เฝ้าดูเพราะ invasive น้อย — ก้อน T1a ในผู้ป่วย <b>fit</b> = partial (มาตรฐาน) · ablation/ surveillance สงวนไว้สำหรับคนที่ผ่าตัดไม่ไหวหรืออายุขัยสั้น",
 summary=["T1a (≤4 cm) ในผู้ป่วย fit → <b>partial nephrectomy</b> = มาตรฐาน · T1b ทำ partial ถ้าทำได้",
  "Partial: oncologic เทียบเท่า radical · ลด CKD (ลายมือ 'โอกาสไตวาย ↓')",
  "ขั้นตอน: clamp hilum → ตัดก้อน + ขอบเนื้อไต → เย็บ collecting system → renorrhaphy",
  "แทรกซ้อน: bleeding · urine leak · pseudoaneurysm",
  "Thermal ablation (cryo/ RFA): ผู้ป่วยไม่ fit · ก้อน ≤3 cm · ไม่ใกล้ collecting system · biopsy ก่อน",
  "Active surveillance: SRM ผู้สูงอายุ/ โรคร่วมมาก · เริ่มรักษาเมื่อโต &gt;0.5 cm/ปี หรือ &gt;4 cm"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 33 ระบุ partial nephrectomy เป็น standard ของ small renal mass &lt;4 cm ตรงกับ EAU Guidelines 2025 และ AUA Renal Mass 2021 · สิ่งที่สไลด์ไม่ได้บอก: EAU ปัจจุบันให้ partial ใน T1b (4–7 cm) ด้วยถ้าทำได้ทางเทคนิค และ thermal ablation เป็นทางเลือกของ T1a ในผู้สูงอายุ/ โรคร่วมมาก (ลายมือกำหนด ≤3 cm สอดคล้องกับข้อมูลที่ผลดีที่สุดในก้อน &lt;3 cm)",
 mnemonic="<b>'ก้อนเล็ก คนแข็งแรง = เก็บไต (Partial)'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; AUA Guideline: Renal Mass and Localized Renal Cancer (2021); Van Poppel H et al. EORTC 30904 (Eur Urol 2011)",
 variants=["ชาย 70 ปีหลัง partial nephrectomy วันที่ 7 มีปัสสาวะเป็นเลือดมากเป็นพัก ๆ → pseudoaneurysm ทำ angioembolization",
  "ผู้ป่วยหลัง partial nephrectomy มีน้ำออกจากท่อระบายมาก creatinine ในน้ำสูงกว่าในเลือด → urine leak ใส่ JJ stent ระบาย",
  "หญิง 52 ปีก้อน RCC 3.5 cm ลึกใกล้ hilum (R.E.N.A.L. สูง) → ยังพยายาม partial (robotic/ open) ที่ศูนย์ชำนาญก่อนเลือก radical"])

save(Q, OUT)

# ===== แก้หลังตรวจอิสระ + ตัดความยาว (ผู้ตรวจอิสระ 8 ธ.ค. 2026 · ทับค่าหลัง mk · รันซ้ำได้) =====
# แก้: ใส่เครื่องหมายคำพูดให้คำยกจากสไลด์ใน why (51,55,56,57,60) · ข้อ 59 ช้อย D เปลี่ยน 'ไม่มีสถานการณ์ใด' เป็นเคสจริง (hilum ถูกบัง)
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
_S(51, 'opinion', "เห็นด้วยกับ B มั่นใจสูง — สไลด์หน้า 28 ให้ CT with contrast เป็น most important test ตรงกับ EAU Guidelines 2025 และ AUA Renal Mass 2021 · ชีทหน้า 3 (ฉบับเก่า) ยังใช้ IVP เป็นการตรวจหลักซึ่งเลิกใช้แล้ว และเขียน triad '67%' ซึ่งผิด (จริง ~6–10%)")
_S(52, 'opinion', 'เห็นด้วยกับ B มั่นใจสูง — สไลด์หน้า 28 ให้กฎ enhance &gt;15 HU = RCC ลายมือเติมข้อยกเว้น fat component → AML ตรงกับ EAU 2025 และ AUA 2021 · เกณฑ์ปัจจุบันใช้ ≥20 HU = enhance ชัด (สไลด์ใช้ 15) · fat-poor AML ยังต้องใช้ MRI หรือ biopsy')
_S(53, 'opinion', "เห็นด้วยกับ E มั่นใจสูง — สไลด์หน้า 30 ลายมือ 'ไม่ได้ทำเป็น routine' และชีทหน้า 3 ตรงกัน · EAU 2025 ให้ biopsy ก่อน ablation, surveillance, systemic therapy แต่ไม่จำเป็นในรายที่จะผ่าอยู่แล้ว · สไลด์เน้น bleeding &amp; seeding แต่ปัจจุบัน seeding พบน้อยมาก")
_S(54, 'opinion', 'เห็นด้วยกับ C มั่นใจสูง — สไลด์หน้า 30 ให้ Advanced RCC เป็น primary indication ลายมือให้เหตุผลว่าโอกาสตัดหมดน้อย ตรงกับ EAU 2025 (biopsy ก่อน systemic therapy) · สไลด์เน้น seeding แต่ปัจจุบันพบน้อยมาก เหตุที่ไม่ทำ routine คือผลไม่เปลี่ยนแผน')
_S(55, 'opinion', "เห็นด้วยกับ A มั่นใจสูง — สไลด์หน้า 31 ให้ Surgery เป็น main for curative treatment ตรงกับ EAU 2025 และ NCCN Kidney 2025 · ลายมือ 'แค่ 1 mm ก็พอ' สอดคล้องหลักว่าขอบปลอดมะเร็งเล็กน้อยก็พอ · สไลด์ไม่ได้กล่าวถึง adjuvant pembrolizumab ในกลุ่มเสี่ยงสูง")
_S(56, 'opinion', 'เห็นด้วยกับ A มั่นใจสูง — สไลด์หน้า 31 วาง Radical/Partial คู่กับ Renal function status ตรงกับ EAU 2025 และ AUA 2021 ที่ให้ nephron-sparing เป็นทางแรกเมื่อเสี่ยงไตวาย · สไลด์ไม่แยก absolute/relative/elective · partial ยากกว่าแต่คุ้มกว่าการฟอกไต')
_S(57, 'opinion', "เห็นด้วยกับ B มั่นใจสูง — สไลด์หน้า 32 ให้ radical เป็น gold standard ของ large RCC ตรงกับ EAU 2025 · ลายมือ '(&gt; 7 cm)' ขีดต่อ 'T1b' ไม่ตรงกัน เพราะ &gt;7 cm = T2 ส่วน T1b (&gt;4–7 cm) ปัจจุบันเลือก partial ก่อนถ้าทำได้ — ยึด TNM 8th")
_S(58, 'opinion', "เห็นด้วยกับ B มั่นใจสูง — สไลด์หน้า 32 และชีทหน้า 4 ตรงกันว่าเอาไต ไขมันรอบไต Gerota's fascia ออกเป็นก้อนเดียว ตรงกับ EAU 2025 · สไลด์ให้ตัด adrenal เป็นส่วนของ radical แบบดั้งเดิม แต่ปัจจุบันไม่ตัดถ้าภาพปกติ เพราะไม่เพิ่มการรอดชีวิต")
_S(59, 'opinion', 'เห็นด้วยกับ C มั่นใจสูง — สไลด์หน้า 32 ให้ Early vascular control ชีทหน้า 4 ให้ผูกหลอดเลือดแดงและดำก่อน ตรงกับ Campbell-Walsh-Wein 13e · สไลด์ให้ adrenalectomy และ lymphadenectomy เป็นส่วนประกอบ แต่ EAU 2025 ไม่ทำ routine เมื่อ adrenal ปกติและ cN0')
_S(60, 'opinion', 'เห็นด้วยกับ D มั่นใจสูง — สไลด์หน้า 33 ให้ partial เป็น standard ของ small renal mass &lt;4 cm ตรงกับ EAU 2025 และ AUA 2021 · สไลด์ไม่ได้บอกว่า EAU ให้ partial ใน T1b ด้วยถ้าทำได้ และ thermal ablation เป็นทางเลือกในผู้ไม่ fit (ลายมือ ≤3 cm)')
_S(51, 'why', 'US บอกได้เพียงว่าก้อนเป็น<b>เนื้อตัน (solid)</b> หรือถุงน้ำ แต่ไม่บอกว่าเป็นมะเร็งหรือไม่และไม่ให้ staging → การตรวจที่สำคัญที่สุดคือ <b>CT ช่องท้อง multiphase</b> (ก่อนฉีด + nephrographic ± arterial/excretory) ซึ่งตอบได้ครบ: (1) <b>enhancement</b> ≥15–20 HU = ถือเป็น RCC จนกว่าพิสูจน์ได้ · (2) <b>ไขมัน</b> ≤ −10 HU = AML · (3) <b>staging</b>: ขนาด (T1a ≤4 cm, T1b &gt;4–7, T2 &gt;7) perinephric fat, <b>tumor thrombus ใน renal vein/IVC</b>, LN, adrenal, ตับ · (4) ไตอีกข้าง · (5) กายวิภาคหลอดเลือดเพื่อวางแผนผ่าตัด — ร่วมกับ <b>CT chest</b> หา lung mets · แพ้สารไอโอดีนรุนแรง ตั้งครรภ์ หรือต้องดู thrombus ละเอียด ใช้ <b>MRI</b> แทน · bone scan/brain imaging เฉพาะมีอาการ · สไลด์หน้า 28 <b>"CT scan with contrast ---- most important test"</b>')
_S(52, 'why', 'ไขมันมีค่าราว −50 ถึง −100 HU และใช้เกณฑ์ <b>≤ −10 HU</b> เป็น <b>macroscopic fat</b> — ไขมันในก้อนไตเกือบยืนยัน <b>angiomyolipoma (AML)</b> ซึ่งเป็น benign PEComa ประกอบด้วย<b>หลอดเลือดผนังหนา + กล้ามเนื้อเรียบ + ไขมัน</b> · ส่วนหลอดเลือดและกล้ามเนื้อ<b>enhance ได้</b> กฎ \'enhance &gt;15 HU = RCC\' จึงใช้ไม่ได้เมื่อมีไขมัน · RCC ที่มีไขมันพบน้อยมากและแทบทุกรายมี<b>หินปูน</b>ร่วม ไขมันที่ไม่มีหินปูนจึง = AML · ~5% เป็น <b>fat-poor AML</b> แยกจาก RCC ยาก · ~20% สัมพันธ์กับ <b>tuberous sclerosis</b> · อันตรายหลักคือ<b>เลือดออก</b> (Wunderlich) — รักษาเมื่อมีอาการ ก้อนใหญ่ (เดิม &gt;4 cm) aneurysm ≥5 mm หรือหญิงวัยเจริญพันธุ์ ด้วย <b>selective arterial embolization</b> หรือ nephron-sparing · TSC ใช้ <b>everolimus</b> · สไลด์หน้า 28 ลายมือ <b>"ยกเว้นมี fat component → AML"</b>')
_S(54, 'why', 'Biopsy ก้อนไต<b>ไม่ใช่ routine</b> ทำเมื่อผลจะเปลี่ยนการรักษา · <b>ก้อนในปอดหลายก้อน</b> = <b>advanced/metastatic RCC</b> โอกาสผ่าตัดหายขาดน้อย การรักษาหลักเปลี่ยนเป็น<b>ยา systemic</b> ซึ่งเลือกตาม<b>ชนิดเซลล์</b>: clear cell ใช้ IO-based combination ส่วน non-clear cell (papillary, chromophobe, collecting duct) ใช้สูตรต่างกัน · EAU 2025 จึงให้ <b>biopsy ก่อนเริ่ม systemic therapy ถ้ายังไม่มีผลพยาธิ</b> (จากก้อนไตหรือจุดแพร่กระจายที่เข้าถึงง่าย) ร่วมกับประเมิน <b>IMDC risk</b> · cytoreductive nephrectomy ไม่ทำทันทีทุกราย (CARMENA) · ข้อบ่งชี้อื่น: dx ไม่แน่, abscess/infected cyst, lymphoma, mets มาไต, ก่อน ablation/surveillance · สไลด์หน้า 30 ลายมือ <b>"biopsy แล้วไปให้ยา ∵ โอกาสตัดหมดน้อย"</b>')
_S(55, 'why', 'RCC <b>ดื้อต่อรังสีรักษาแบบ conventional และเคมีบำบัด</b> → การรักษาเดียวที่ให้โอกาส<b>หายขาด</b>ใน localized RCC คือ<b>ผ่าตัดเอาก้อนออกให้ขอบปลอดมะเร็ง (negative margin)</b> · ขอบปลอดมะเร็ง<b>แม้เพียงบาง ๆ</b> ก็พอ (EAU: minimal tumour-free margin; enucleation ทำได้) ไม่ต้องเผื่อ 1 cm แบบเดิม · เลือก <b>partial vs radical</b> ตามขนาด ตำแหน่ง และ<b>การทำงานของไต</b> — ก้อน 6 cm (T1b) ทำ partial ถ้าทำได้ทางเทคนิค ไม่เช่นนั้น radical · open/laparoscopic/robotic ผล oncologic ใกล้เคียงกัน · หลังผ่าตัด ccRCC กลุ่ม intermediate-high/high risk พิจารณา <b>adjuvant pembrolizumab 1 ปี</b> (KEYNOTE-564 เพิ่ม DFS และ OS) · สไลด์หน้า 31 <b>"Surgery --- main for curative treatment"</b> และลายมือ <b>"ตัดได้ free margin (แค่ 1 mm ก็พอ) → cure"</b>')
_S(57, 'why', 'ก้อน RCC ขนาดใหญ่ <b>&gt;7 cm (T2)</b> ที่จำกัดในไต มาตรฐานคือ <b>radical nephrectomy</b> — เอาไต + ไขมันรอบไต + Gerota\'s fascia ออก en bloc ร่วม early vascular control (adrenal และ LN เฉพาะมีข้อบ่งชี้) · ไม่เลือก partial เพราะก้อนใหญ่มักลึกถึง renal sinus/collecting system เนื้อไตเหลือน้อย ภาวะแทรกซ้อน (urine leak, เลือดออก) และ positive margin สูงขึ้น · EAU 2025: <b>T2 ทำ radical</b> เมื่อไตอีกข้างปกติ · partial ใน T2 เฉพาะ solitary kidney/CKD ที่ทำได้ · <b>T1b (4–7 cm) ให้ partial ถ้าทำได้ทางเทคนิค</b> · T1a = partial มาตรฐาน · <b>laparoscopic radical</b> เป็นมาตรฐานใน T2 ที่ไม่มี thrombus/LN โต · ไม่ต้องตัดท่อไตทั้งเส้นเพราะ RCC ไม่ใช่มะเร็งเยื่อบุ · สไลด์หน้า 32 <b>"Gold standard treatment for large renal cell carcinoma"</b>')
_S(60, 'why', 'Small renal mass (≤4 cm, <b>T1a</b>) ในผู้ป่วย fit มาตรฐานคือ <b>partial nephrectomy</b> — ผล oncologic (CSS &gt;95%) <b>เทียบเท่า radical</b> แต่<b>เก็บเนื้อไต</b> ลดความเสี่ยง CKD ใหม่และโรคหัวใจหลอดเลือดที่ตามมา · ขั้นตอน: หนีบ renal artery (warm ischemia สั้น หรือ off-clamp) ตัดก้อนพร้อมขอบเนื้อไตปกติบาง ๆ เย็บ collecting system/หลอดเลือดที่พื้นแผล แล้ว renorrhaphy · ภาวะแทรกซ้อน: เลือดออก urine leak pseudoaneurysm · ก้อน exophytic ขั้วล่างทำ partial ง่าย (R.E.N.A.L. score ต่ำ) · thermal ablation และ active surveillance เป็นทางเลือกเมื่อ<b>ไม่ fit</b>หรืออายุมาก ไม่ใช่มาตรฐานในผู้ป่วยอายุน้อยแข็งแรง · สไลด์หน้า 33 <b>"Partial nephrectomy – Standard treatment of small renal mass &lt; 4 cm"</b> ลายมือ <b>"→ โอกาสไตวาย ↓"</b>')
# 51
_R(51, 'interp', 'ไม่แพ้สารทึบรังสี ไตทำงานปกติ', 'ไม่แพ้สี ไตปกติ', '· หลักคือ US แยกได้แค่ solid/ cyst ต้องใช้', '· US แยกได้แค่ solid/cyst ต้องใช้')
_R(51, 'trap', "เพื่อ 'ยืนยันมะเร็ง' ", '', 'ลำดับที่ถูกคือ US พบก้อน', 'ลำดับที่ถูก: US พบก้อน')
_S(51, 'wA', "การเจาะชิ้นเนื้อไม่ใช่การตรวจแรก — ต้องมี CT ก่อนเพื่อรู้ว่าก้อน enhance มีไขมันหรือไม่และ stage ซึ่งส่วนใหญ่ตัดสินการรักษาได้โดยไม่ต้อง biopsy · จะถูกถ้าชาย 70 ปีที่ CT พบก้อนไต 8 cm + ก้อนในปอดหลายก้อน กำลังจะเริ่ม systemic therapy โดยยังไม่มีผลพยาธิ")
_R(51, 'wC', 'ร่วม vesicoureteral reflux', '+ VUR')
_R(51, 'wE', 'ดู enhancement ได้ดีและเห็น tumor thrombus ชัด แต่แพงกว่า ใช้เวลานาน และไม่ได้ดูปอด', 'เห็น thrombus ชัด แต่แพงกว่า และไม่ได้ดูปอด')
# 52
_S(52, 'wA', "Clear cell RCC enhance แรงไม่สม่ำเสมอ มี necrosis — ตรงกับส่วนที่ enhance แต่แทบไม่มี macroscopic fat ถ้ามีมักเกิดจากก้อนกิน sinus fat หรือมีหินปูนร่วม · จะถูกถ้าชาย 60 ปีก้อนไต 6 cm enhance แรงไม่สม่ำเสมอ necrosis ตรงกลาง ไม่มีบริเวณ HU ติดลบ")
_S(52, 'wC', "Oncocytoma เป็นเนื้องอกไม่ร้าย enhance ดี อาจมี <b>central stellate scar</b> แต่ไม่มีไขมัน · จะถูกถ้าชาย 64 ปีผ่าตัดก้อนไต enhance 4 cm ที่มี central scar แล้วพยาธิพบ oncocyte เรียงเป็นรัง ไม่มี necrosis")
_S(52, 'wE', "Renal lymphoma มักเป็น secondary จาก NHL เป็น<b>หลายก้อนเนื้อสม่ำเสมอ enhance น้อย สองข้าง</b> ร่วม retroperitoneal LN โต ไม่มีไขมัน · จะถูกถ้าชาย 55 ปีไข้ เหงื่อออกกลางคืน ก้อนไตเนื้อสม่ำเสมอหลายก้อนสองข้าง + para-aortic LN โตมาก")
# 53
_S(53, 'wA', "Core needle biopsy แม่นยำสูง แต่ในผู้ป่วย fit ที่จะผ่าอยู่แล้ว ผลไม่เปลี่ยนแผน แยก oncocytoma ไม่ขาด และอาจ non-diagnostic · จะถูกถ้าชาย 80 ปีโรคหัวใจรุนแรง ก้อนไต enhance 2.5 cm วางแผน thermal ablation (ต้องมี histology ก่อน)")
_R(53, 'wB', 'ก้อน 5 cm จี้ไม่หมดและเกิดซ้ำสูง ผู้ป่วย fit ควรผ่าตัด', 'ก้อน 5 cm จี้ไม่หมด')
_R(53, 'wC', '(~0.1–0.3 cm/ปี) ', '', 'การรอเสี่ยงลุกลามและเสียโอกาสหาย', 'การรอเสียโอกาสหาย')
_R(53, 'wD', ' ที่เป็นก้อนในกรวยไต/ filling defect', '')
# 54
_S(54, 'wA', "ไขมันในก้อน (≤ −10 HU) วินิจฉัย <b>AML</b> ได้จาก CT เลย การเจาะไม่เพิ่มข้อมูลและเสี่ยงเลือดออก · ไม่มีสถานการณ์ใดที่ macroscopic fat เป็นเหตุให้ต้อง biopsy เพราะไขมันคือคำตอบ — biopsy ใช้กับ fat-poor AML ที่ภาพ<b>ไม่เห็น</b>ไขมัน")
_S(54, 'wB', "Varicocele ซ้ายที่ไม่ยุบบอกว่า<b>ลิ่มมะเร็งอุด left renal vein</b> → ต้องทำภาพดูระดับ thrombus ไม่ใช่เจาะ · ไม่มีสถานการณ์ใดที่ varicocele เป็นเหตุให้ biopsy เพราะเป็นข้อมูล staging ของหลอดเลือด ไม่ได้ทำให้ชนิดก้อนไม่แน่นอน")
_R(54, 'wD', 'ยิ่งสนับสนุนว่าเป็น RCC และมักหายหลังตัดก้อน', 'ยิ่งสนับสนุน RCC')
_S(54, 'wE', "Tumor thrombus ใน IVC (cT3b–c) ยังรักษาหายได้ด้วย <b>radical nephrectomy + IVC thrombectomy</b> ถ้าไม่มี mets ภาพพอไม่ต้องเจาะ · ไม่มีสถานการณ์ใดที่ thrombus เพียงอย่างเดียวเป็นเหตุให้ biopsy — ถ้าต้อง biopsy เหตุผลคือมี mets และต้องให้ยา")
# 55
_R(55, 'wB', 'การฉายรังสีไม่ทำให้ก้อนในไตหายขาดและไม่ใช้เป็น adjuvant · ใช้ประคับประคองจุดแพร่กระจาย', 'ไม่ทำให้ก้อนในไตหายขาด ใช้ประคับประคองจุดแพร่กระจาย')
_R(55, 'wC', ' มีเพียง pembrolizumab ตัวเดียวเป็น adjuvant หลังผ่า', '')
_R(55, 'wD', ' cytotoxic ทั่วไป', '')
_R(55, 'wE', 'เพราะโตช้าและเสี่ยงกระจายต่ำ ', '')
# 56
_R(56, 'why', 'สไลด์หน้า 31 <b>Radical / Partial</b> ตาม <b>Renal function status</b>', 'สไลด์หน้า 31 <b>"Radical / Partial"</b> และ <b>"Renal function status"</b>')
_S(56, 'wB', "การลามเข้า renal vein (cT3a) ในไตอีกข้างปกติทำให้เลือก <b>radical + thrombectomy</b> เพราะ partial เอา thrombus ออกยาก — ผู้ป่วยในโจทย์ไม่มี thrombus · จะถูกถ้าชาย 55 ปีไตอีกข้างปกติ ก้อน 5 cm มี tumor thrombus ใน renal vein ทำให้ต้องเลือก radical")
_S(56, 'wC', "ขนาดและ R.E.N.A.L. score ใช้ตัดสินในผู้ป่วย<b>ไตสองข้างปกติ</b> ว่า partial ทำได้หรือไม่ — ใน solitary kidney แม้ก้อนซับซ้อนก็ยังพยายาม partial · จะถูกถ้าหญิง 50 ปีไตอีกข้างปกติ ก้อน 6.5 cm ลึกกลาง hilum แทรก collecting system จึงเลือก radical")
# 57
_R(57, 'wA', 'เสี่ยง urine leak เลือดออก margin บวก และเหลือเนื้อไตน้อย', 'เสี่ยง urine leak เลือดออก margin บวก')
_S(57, 'wC', "Radical nephroureterectomy + bladder cuff เป็นมาตรฐานของ <b>UTUC</b> high-risk เพราะมะเร็งเกิดซ้ำตามท่อไต — RCC เป็นมะเร็งเนื้อไต ไม่ต้องตัดท่อไตทั้งเส้น · จะถูกถ้าชาย 70 ปีสูบบุหรี่ ก้อนในกรวยไต 3 cm ureteroscopic biopsy เป็น high-grade urothelial carcinoma")
_R(57, 'wD', 'ในผู้ป่วยไม่ fit ผ่าตัด และก้อนไม่ใกล้ collecting system — ', 'ในผู้ป่วยไม่ fit ผ่าตัด — ')
# 58
_R(58, 'wA', 'ก้อนใหญ่อาจลาม perinephric fat ระดับที่ภาพมองไม่เห็น การทิ้งไขมันรอบไตเสี่ยงเหลือมะเร็ง', 'ก้อนใหญ่อาจลาม perinephric fat ที่ภาพมองไม่เห็น')
_S(58, 'wC', "ไต + ท่อไตทั้งเส้น + bladder cuff = <b>radical nephroureterectomy</b> ของ UTUC · RCC ตัดท่อไตยาวเท่าปกติ (ชีทหน้า 4 เขียนตรงกัน) · จะถูกถ้าหญิง 68 ปีปัสสาวะเป็นเลือด ก้อนในท่อไตส่วนต้น ureteroscopic biopsy เป็น high-grade urothelial carcinoma")
# 59
_S(59, 'wA', "ตัดท่อไตทั้งเส้น + bladder cuff เป็นของ <b>UTUC</b> — ก้อนนี้เกิดจาก cortex แค่ลามเข้า collecting system cytology ลบ จึงเป็น RCC ตัดท่อไตระดับปกติ · จะถูกถ้าชาย 72 ปีมีก้อนเกิดในกรวยไต ureteroscopic biopsy เป็น high-grade urothelial carcinoma")
_R(59, 'wB', "การเปิด Gerota's fascia แล้วเลาะไขมันออกเพื่อเห็นก้อนเป็นขั้นตอนของ", "การเปิด Gerota's fascia เพื่อเห็นก้อนเป็นขั้นตอนของ", 'ไตอีกข้างปกติ ', '')
_S(59, 'wD', "การเคลื่อนไตก่อนคุม hilum ทำให้เลือดออกจาก collateral มากและบีบก้อน/thrombus เข้ากระแสเลือด — ผิดหลัก early vascular control · จะถูกถ้าก้อนใหญ่มากหรือ LN โตบัง hilum จนเข้าถึง renal artery ทางด้านหน้าไม่ได้ ต้องเลาะไตด้านข้างและหลังก่อนเพื่อเข้าหา artery จากด้านหลัง")
# 60
_R(60, 'wA', 'คุมมะเร็งได้ดีเท่ากัน แต่เสียไตทั้งข้างโดยไม่จำเป็น เพิ่มความเสี่ยง CKD และโรคหัวใจ', 'คุมมะเร็งได้เท่ากัน แต่เสียไตทั้งข้างโดยไม่จำเป็น เพิ่มเสี่ยง CKD', 'ติด renal vessels ', '')
_R(60, 'wB', ' เริ่มรักษาเมื่อโต &gt;0.5 cm/ปี หรือ &gt;4 cm', '')
_R(60, 'wC', ' — local recurrence สูงกว่า partial และต้อง biopsy ก่อน', ' — local recurrence สูงกว่า partial', 'รุนแรงเสี่ยงสูงต่อการดมยา', 'รุนแรง')
_R(60, 'wE', '(sunitinib, pazopanib, cabozantinib) ', '')
save(Q, OUT)
# รอบ 2
_R(51, 'wA', 'การเจาะชิ้นเนื้อไม่ใช่การตรวจแรก — ต้องมี CT ก่อนเพื่อรู้ว่าก้อน enhance มีไขมันหรือไม่และ stage ซึ่งส่วนใหญ่', 'Biopsy ไม่ใช่การตรวจแรก — CT บอก enhancement ไขมัน และ stage ซึ่งส่วนใหญ่')
_R(52, 'wA', ' ถ้ามีมักเกิดจากก้อนกิน sinus fat หรือมีหินปูนร่วม', ' ถ้ามีมักมีหินปูนร่วม')
_R(54, 'wE', ' ภาพพอไม่ต้องเจาะ', ' ไม่ต้องเจาะ')
_R(56, 'wB', ' — ผู้ป่วยในโจทย์ไม่มี thrombus', '', 'ทำให้ต้องเลือก radical', 'จึงเลือก radical')
_R(56, 'wC', ' — ใน solitary kidney แม้ก้อนซับซ้อนก็ยังพยายาม partial', ' — solitary kidney แม้ซับซ้อนก็พยายาม partial')
_R(57, 'wC', ' high-risk เพราะมะเร็งเกิดซ้ำตามท่อไต', ' high-risk', 'ชาย 70 ปีสูบบุหรี่ ', 'ชาย 70 ปี ')
_R(58, 'wC', ' (ชีทหน้า 4 เขียนตรงกัน)', '')
_R(59, 'wA', ' แค่ลามเข้า collecting system cytology ลบ', ' แค่ลามเข้า collecting system')
_S(59, 'wD', "การเคลื่อนไตก่อนคุม hilum ทำให้เลือดออกจาก collateral มากและบีบก้อนหรือ thrombus เข้ากระแสเลือด — ผิดหลัก early vascular control · จะถูกถ้าก้อนใหญ่มากหรือ LN โตบัง hilum จนเข้าถึง renal artery ด้านหน้าไม่ได้ ต้องเลาะไตด้านข้างก่อนเพื่อเข้าหา artery")
save(Q, OUT)
_S(59, 'wD', "การเคลื่อนไตก่อนคุม hilum ทำให้เลือดออกจาก collateral มากและบีบ thrombus เข้ากระแสเลือด ผิดหลัก early vascular control · จะถูกถ้าก้อนใหญ่มากหรือ LN โตบัง hilum จนเข้าถึง renal artery ด้านหน้าไม่ได้ ต้องเลาะไตด้านข้างก่อน")
save(Q, OUT)
