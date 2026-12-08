import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r03.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

# ---------- 21 ----------
mk(Q, 21, [14],
 stem="A 46-year-old woman undergoes abdominal ultrasonography for vague dyspepsia. A 2-cm well-circumscribed lesion in the right renal cortex is markedly hyperechoic, as bright as the renal sinus fat, with faint posterior acoustic shadowing. She has no hematuria, and her renal function is normal. Which lesion is this finding most consistent with?",
 opts=["Simple renal cortical cyst","Renal abscess","Urothelial carcinoma of the renal pelvis","Renal lymphoma","Angiomyolipoma"],
 interp="หญิงวัยกลางคน ก้อนไต 2 cm บน US <b>สว่างเท่าไขมันใน renal sinus</b> มีเงาด้านหลัง ไม่มีอาการ → ถามว่ารอยโรคใดเข้ากับ echo แบบนี้มากที่สุด ต้องรู้ว่า echo สว่างจ้ามาจาก<b>ไขมันในก้อน</b> และแต่ละรอยโรคมี echo อย่างไร",
 why="บน ultrasound ไขมันที่ปนกับเส้นเลือดและกล้ามเนื้อเรียบมีรอยต่อ (interface) จำนวนมาก สะท้อนเสียงกลับแรง ก้อนที่มีไขมันจึงเป็น<b>hyperechoic สว่างเท่า renal sinus fat</b> — ลักษณะคลาสสิกของ <b>angiomyolipoma</b> (Angio + myo + lipoma) ซึ่งพบมากใน<b>หญิงวัยกลางคน</b> (sporadic หญิง:ชาย ราว 4:1) · <b>posterior acoustic shadowing</b> ช่วยหนุน AML เพิ่ม ส่วน anechoic rim หรือ cyst ในก้อนเอียงไปทาง RCC · แต่ hyperechoic <b>ไม่จำเพาะ</b>: RCC ขนาดเล็ก (≤3 cm) ราว 1 ใน 3 ก็สว่างได้ จึงต้อง<b>ยืนยันด้วย CT หาไขมัน ≤ −20 HU</b> ก่อนสรุปว่าเป็น AML และ follow-up ตามขนาด · สไลด์หน้า 14 <b>Presence of fat component in lesion · USG : hyperechoic lesion</b> ลายมือเหนือคำ <b>\"สีขาว\"</b>",
 wrong={
  "A":"Simple cyst มีน้ำใสข้างใน จึงเป็น <b>anechoic</b> (ดำ) ขอบเรียบ ผนังบาง และมี posterior acoustic enhancement คือด้านหลังสว่างขึ้น ตรงข้ามกับก้อนสว่างจ้ามีเงาในโจทย์ · จะถูกถ้าหญิงอายุ 55 ปีมีก้อนไตกลมดำสนิทบน US ผนังบาง ด้านหลังก้อนสว่างกว่าเนื้อไตรอบ ๆ",
  "B":"Renal abscess เป็นก้อน hypoechoic ถึง complex มีหนองหนืด ผนังหนาไม่เรียบ อาจมี debris หรือฟองแก๊ส และผู้ป่วยมักมีไข้ ปวดสีข้าง เม็ดเลือดขาวสูง · จะถูกถ้าหญิงเบาหวานมีไข้สูงหนาวสั่น ปวดสีข้าง US พบก้อนไต hypoechoic ผนังหนา มี debris ข้างใน",
  "C":"Urothelial carcinoma ของ renal pelvis อยู่ใน renal sinus ไม่ใช่ cortex ทำให้ central echo complex แยกออก ก้อนมัก hypoechoic กว่าไขมันใน sinus และมาด้วย gross hematuria · จะถูกถ้าชายสูบบุหรี่อายุ 68 ปีปัสสาวะเป็นเลือดไม่ปวด US พบก้อนทึบใน renal sinus แยก central echo",
  "D":"Renal lymphoma เป็นก้อนเนื้อเซลล์แน่นสม่ำเสมอ ไม่มีไขมัน จึง <b>hypoechoic มาก</b> เกือบดำ มักหลายก้อนสองข้างและมีต่อมน้ำเหลืองโตร่วม · จะถูกถ้าชายที่เป็น diffuse large B-cell lymphoma มีก้อนไตหลายก้อนสองข้าง hypoechoic มาก ร่วมกับต่อมน้ำเหลือง retroperitoneum โต"
 },
 trap="จำว่า 'สว่าง = แข็ง = มะเร็ง' หรือคิดว่า echo สว่างคือหินปูน/ซีสต์ — echo สว่างเท่า sinus fat คือ<b>ไขมัน</b> ให้คิด AML ก่อน แล้วอย่าลืมว่า RCC เล็กก็สว่างได้ ต้องยืนยันด้วย CT",
 summary=[
  "ก้อนไต <b>hyperechoic สว่างเท่า sinus fat</b> = นึกถึง AML (ไขมันในก้อน) ก่อน",
  "ไม่จำเพาะ: RCC ≤3 cm ราว 1 ใน 3 hyperechoic ได้ → ยืนยันด้วย CT ไขมัน ≤ −20 HU",
  "ช่วยแยกบน US: acoustic shadowing → AML · anechoic rim/cyst ในก้อน → RCC",
  "echo ของรอยโรคอื่น: simple cyst anechoic + posterior enhancement · abscess complex · lymphoma hypoechoic มาก",
  "AML พบมากในหญิงวัยกลางคน (ลายมือ <b>\"usually ♀ hormone เพศ\"</b>) · 20% สัมพันธ์ tuberous sclerosis (สองข้าง หลายก้อน อายุน้อย)",
  "สไลด์หน้า 14: <b>USG : hyperechoic lesion</b> (สีขาว) · <b>CT : area -20 HU or lower</b> (สีดำ)"
 ],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ก้อนสว่างเท่า sinus fat มีเงา ในหญิงวัยกลางคนไม่มีอาการ ตรงกับ AML ตามสไลด์หน้า 14 ที่ใช้ไขมันเป็นเกณฑ์ (USG hyperechoic) · สไลด์ไม่ได้บอกว่า hyperechoic ไม่จำเพาะ — ACR Appropriateness Criteria (2020) และ EAU 2025 ให้ยืนยันไขมันด้วย CT หรือ MRI ก่อนจัดเป็น AML เพราะ RCC เล็กก็สว่างได้",
 mnemonic="<b>'ไขมันขาวบน US ดำบน CT'</b> — AML สว่างบนคลื่นเสียง ติดลบบน CT",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Renal angiomyolipoma; ACR Appropriateness Criteria: Indeterminate Renal Mass (2020); Campbell-Walsh-Wein Urology 13th ed. (2025) — Benign renal tumors",
 variants=[
  "ผู้ป่วย tuberous sclerosis อายุ 20 ปี US พบก้อน hyperechoic หลายก้อนในไตทั้งสองข้าง → multiple AML ตรวจติดตามและพิจารณา mTOR inhibitor เมื่อก้อนโต",
  "ชายอายุ 60 ปี ก้อนไต 2 cm hyperechoic บน US แต่ CT ไม่มีบริเวณติดลบ และ enhance → จัดเป็น solid mass สงสัย RCC ไม่ใช่ AML",
  "หญิงอายุ 40 ปี ก้อนไต hyperechoic มี anechoic rim รอบก้อนและมี cyst เล็กข้างใน → ลักษณะเอียงไปทาง RCC ส่ง CT with contrast"
 ])

# ---------- 22 ----------
mk(Q, 22, [14, 's4'],
 stem="A 52-year-old woman has a 3.5-cm left renal mass found incidentally. Unenhanced CT shows a heterogeneous mass with several regions measuring −40 Hounsfield units, and the solid portions enhance after contrast. Which tissue component accounts for the attenuation that indicates angiomyolipoma and is not expected in renal cell carcinoma?",
 opts=["Smooth muscle bundles","Mature adipose tissue","Dysmorphic thick-walled blood vessels","Dystrophic calcification","Acute intratumoral hemorrhage"],
 interp="ก้อนไตมีบริเวณ <b>−40 HU</b> บน CT ไม่ฉีดสี ส่วนเนื้อ enhance → ถามว่าองค์ประกอบใดของ AML ให้ค่าติดลบนี้ และ RCC ไม่มี ต้องรู้ค่า HU ของเนื้อเยื่อแต่ละชนิด",
 why="CT วัดความทึบเป็น Hounsfield unit: น้ำ 0 · เนื้อเยื่ออ่อน/เลือด +30 ถึง +80 · หินปูน >100 · <b>ไขมันติดลบ (ราว −100)</b> · ดังนั้นบริเวณ <b>−20 HU หรือต่ำกว่า</b> ในก้อนไตหมายถึง<b>ไขมันก้อนใหญ่ (macroscopic fat) = mature adipose tissue</b> ซึ่งเป็นส่วน 'lipoma' ของ AML · เส้นเลือดผนังหนาและกล้ามเนื้อเรียบก็เป็นองค์ประกอบของ AML แต่ค่า HU เป็นบวกและ enhance จึงแยกจาก RCC ไม่ได้ · clear cell RCC มีไขมัน<b>ในไซโทพลาสซึม</b> (microscopic) ซึ่งไม่ทำให้ HU ติดลบบน CT · ข้อยกเว้นหายาก: RCC ที่มีไขมันมักมีหินปูนร่วม → ถ้าเห็นไขมัน + หินปูนต้องระวัง · ชีทหน้า 4 <b>Angiomyolipoma เป็น harmatoma ซึ่งมีลักษณะเป็นก้อนคล้ายมะเร็งของไตมาก การวินิจฉัยใช้ CT scan พบว่า มีส่วนประกอบเป็นไขมันมาก</b>",
 wrong={
  "A":"Smooth muscle bundles คือส่วน 'myo' ของ AML จริง แต่กล้ามเนื้อมีค่า HU บวกเหมือนเนื้อเยื่ออ่อนและ enhance จึงไม่ทำให้เกิดบริเวณ −40 HU · จะถูกถ้าหญิงที่ CT พบก้อนไต fat-poor AML ทึบกว่าเนื้อไตก่อนฉีดสี enhance สม่ำเสมอ ซึ่งความทึบนั้นมาจากกล้ามเนื้อเรียบ",
  "C":"เส้นเลือดผนังหนาผิดรูปคือส่วน 'angio' ของ AML ที่ทำให้เกิด aneurysm และเลือดออก แต่บน CT เป็นส่วนที่ enhance ค่าบวก · ไม่มีสถานการณ์ใดที่เส้นเลือดในก้อนทำให้เกิดความทึบที่บ่ง AML และไม่พบใน RCC เพราะเลือดและผนังหลอดเลือดมี HU บวกเสมอ (aneurysm ≥5 mm ใช้ทำนายเลือดออก ไม่ใช่วินิจฉัย)",
  "D":"Calcification มีค่า HU สูงเกิน +100 สว่างขาวบน CT ตรงข้ามกับ −40 HU และไขมัน + หินปูนในก้อนไตกลับต้องคิดถึง RCC มากกว่า AML · ไม่มีสถานการณ์ใดที่หินปูนเป็นองค์ประกอบที่บ่ง AML และไม่พบใน RCC เพราะหินปูนพบใน RCC ได้บ่อยกว่า AML",
  "E":"เลือดออกใหม่ในก้อนมีค่าราว +50 ถึง +80 HU ทึบกว่าเนื้อไต ไม่ติดลบ แม้ AML จะเลือดออกบ่อย · ไม่มีสถานการณ์ใดที่เลือดออกในก้อนเป็นความทึบที่บ่ง AML และไม่พบใน RCC เพราะ RCC ก็มีเลือดออกในก้อนได้ และเลือดยังบดบังไขมันจนต้องตรวจซ้ำเมื่อเลือดสลาย"
 },
 trap="รู้ว่า AML มีสามองค์ประกอบแล้วเลือกเส้นเลือด (เพราะชื่อ angio และเลือดออกบ่อย) หรือกล้ามเนื้อ — คำถามคือ<b>ค่าติดลบ</b> มีแต่ไขมันเท่านั้นที่ทำให้ HU ต่ำกว่า −20",
 summary=[
  "บริเวณ <b>≤ −20 HU</b> ในก้อนไต = <b>macroscopic fat</b> = วินิจฉัย AML (RCC ไม่มีไขมันก้อนใหญ่)",
  "ค่า HU: ไขมัน ~ −100 · น้ำ 0 · เนื้อเยื่ออ่อน/เลือด +30 ถึง +80 · หินปูน &gt;100",
  "AML = angio (เส้นเลือดผนังหนา → aneurysm เลือดออก) + myo (กล้ามเนื้อเรียบ) + lipoma (ไขมัน)",
  "Clear cell RCC มีไขมันในเซลล์ (microscopic) → อาจ signal drop บน MRI chemical shift แต่ไม่ติดลบบน CT",
  "ไขมัน + หินปูน ในก้อนไต → ระวัง RCC · fat-poor AML (~5%) ไม่เห็นไขมัน แยกจาก RCC ไม่ได้ด้วยภาพ",
  "ลายมือสไลด์หน้า 14 <b>\"cf. RCC ไม่มี fat เป็นองค์ประกอบ\"</b>"
 ],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ค่า −40 HU มาจากไขมันเท่านั้น ตรงกับสไลด์หน้า 14 (area -20 HU or lower) และชีทหน้า 4 ที่ใช้ CT หาไขมัน · EAU 2025 เพิ่มว่า fat-poor AML ไม่เห็นไขมันบน CT ต้องอาศัย biopsy · ชีทเขียน 'harmatoma' (ที่ถูกคือ hamartoma) ขณะที่ WHO 2022 จัด AML เป็น PEComa ไม่ใช่ hamartoma",
 mnemonic="<b>'ติดลบ = ไขมัน = AML'</b> — ค่าบวกทุกชนิดไม่ช่วยแยก",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Renal angiomyolipoma; WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
  "หญิงอายุ 45 ปีก้อนไต 4 cm ไม่เห็นไขมันบน CT แต่ MRI chemical shift มี signal drop → อาจเป็น fat-poor AML หรือ clear cell RCC ต้อง biopsy",
  "ชายอายุ 70 ปีก้อนไต 6 cm มีบริเวณ −30 HU ร่วมกับหินปูนหลายจุด → ระวัง RCC ที่มีไขมัน (osseous metaplasia) ส่งผ่าตัดหรือ biopsy",
  "ก้อนใหญ่ใน retroperitoneum มีไขมัน ดันไตแต่ไม่มี defect ที่ผิวไต → นึกถึง liposarcoma ไม่ใช่ AML (AML จะมี claw sign กับไต)"
 ])

# ---------- 23 ----------
mk(Q, 23, [14],
 stem="A 50-year-old woman has a 3-cm solid right renal mass detected on ultrasonography, where it appears hyperechoic. She is asymptomatic, and urinalysis is normal. Her physician wants to determine noninvasively whether the lesion is an angiomyolipoma rather than a renal cell carcinoma. Which imaging finding most reliably makes this distinction?",
 opts=["Avid heterogeneous arterial-phase enhancement","Size greater than 4 cm","Predominantly exophytic growth","Hyperechogenicity on ultrasonography","Fat attenuation on unenhanced CT"],
 interp="ก้อนไต solid 3 cm hyperechoic บน US ต้องการแยก AML กับ RCC โดยไม่เจาะ → ถาม imaging finding ที่<b>แยกได้จริง</b> ต้องรู้ว่ามีแต่ไขมันเท่านั้นที่ RCC ไม่มี ส่วน enhancement ขนาด echo พบได้ทั้งคู่",
 why="หลักแยก AML จาก RCC ไม่ใช่ว่าก้อนดูร้ายหรือไม่ แต่คือ<b>มีไขมันก้อนใหญ่หรือไม่</b> — <b>CT ไม่ฉีดสีพบบริเวณ ≤ −10 ถึง −20 HU</b> (วัด ROI เล็กหลายจุดหรือ pixel mapping) แทบวินิจฉัย AML ได้ เพราะ RCC ไม่มีไขมันก้อนใหญ่ ทางเลือกคือ MRI fat-suppressed sequence ที่สัญญาณไขมันหายไป · ส่วนอื่น<b>ซ้อนทับกัน</b>: AML มีเส้นเลือดมากจึง enhance แรงได้เหมือน clear cell RCC · ขนาดไม่บอกชนิดก้อน (4 cm เป็นเกณฑ์ตัดสินการรักษา AML ไม่ใช่เกณฑ์วินิจฉัย) · ทั้งคู่โตออกนอกไตได้ · RCC ≤3 cm ราว 1 ใน 3 hyperechoic ได้ · ข้อยกเว้น: fat-poor AML ไม่เห็นไขมัน ต้อง biopsy · สไลด์หน้า 14 <b>\"Presence of fat component in lesion\"</b> และ <b>\"CT : area -20 HU or lower\"</b>",
 wrong={
  "A":"Enhancement แรงช่วงหลอดเลือดแดงพบใน clear cell RCC ซึ่ง hypervascular แต่ AML มีเส้นเลือดผิดรูปมากก็ enhance แรงได้ จึงซ้อนทับกัน · ไม่มีสถานการณ์ใดที่รูปแบบ enhancement อย่างเดียวแยก AML จาก RCC ได้อย่างเชื่อถือ เพราะ fat-poor AML กับ clear cell RCC enhance ทับซ้อนกันจนแนวทางยังให้ biopsy",
  "B":"4 cm เป็น cut point ประเมินความเสี่ยงเลือดออกของ AML ที่วินิจฉัยแล้ว ไม่ใช่เกณฑ์แยกชนิดก้อน · ไม่มีสถานการณ์ใดที่ขนาดเกิน 4 cm แยก AML จาก RCC ได้ เพราะทั้งสองโรคมีได้ทุกขนาด ขนาดใช้ตัดสินการรักษา AML ไม่ใช่การวินิจฉัย",
  "C":"ก้อนโตออกนอกผิวไตพบได้ทั้ง AML (claw sign) RCC และ oncocytoma จึงช่วยวางแผน partial nephrectomy หรือ ablation แต่ไม่บอกชนิดก้อน · ไม่มีสถานการณ์ใดที่ exophytic growth แยก AML จาก RCC ได้ เพราะพบได้บ่อยในทั้งสองโรค",
  "D":"Hyperechoic เป็นจุดเริ่มสงสัย AML แต่ RCC เล็กราว 1 ใน 3 ก็สว่างได้ และโจทย์ให้ข้อมูลนี้มาแล้วแต่ยังแยกไม่ได้ · ไม่มีสถานการณ์ใดที่ความสว่างบน US อย่างเดียวแยก AML จาก RCC ได้เชื่อถือ เพราะต้องยืนยันไขมันด้วย CT/MRI เสมอ"
 },
 trap="เลือก 'hyperechoic' เพราะสไลด์เขียนไว้ หรือเลือก enhancement แรง = มะเร็ง — US เป็นแค่ตัวกรองเบื้องต้น ตัวแยกเด็ดขาดคือ<b>ไขมันบน CT/MRI</b> ส่วน 4 cm เป็นเกณฑ์รักษา",
 summary=[
  "ตัวแยก AML จาก RCC ที่เชื่อถือได้: <b>macroscopic fat บน CT ไม่ฉีดสี (≤ −10 ถึง −20 HU)</b> หรือ MRI fat-suppressed",
  "ซ้อนทับกัน แยกไม่ได้: enhancement แรง · ขนาด · exophytic · hyperechoic บน US",
  "4 cm = เกณฑ์รักษา AML (ความเสี่ยงเลือดออก) ไม่ใช่เกณฑ์วินิจฉัย",
  "Fat-poor AML ~5%: ไม่เห็นไขมัน → biopsy หรือรักษาแบบ RCC",
  "ไขมัน + หินปูน → ระวัง RCC",
  "สไลด์หน้า 14 ลายมือ <b>\"cf. RCC ไม่มี fat เป็นองค์ประกอบ\"</b>"
 ],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 14 ใช้ fat component เป็นเกณฑ์วินิจฉัย และ EAU 2025 กับ ACR Appropriateness Criteria (2020) ให้ CT ไม่ฉีดสีหรือ MRI หาไขมันเป็นวิธีแยกโดยไม่เจาะ · สไลด์เขียน -20 HU ขณะที่หลายสถาบันใช้ −10 HU ร่วมกับวัดหลายจุด หลักการเดียวกัน · สไลด์ไม่ได้พูดถึง fat-poor AML ซึ่งเป็นข้อยกเว้นสำคัญ",
 mnemonic="<b>'AML แยกด้วยไขมัน ไม่ใช่ด้วยขนาดหรือสี'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Diagnostic evaluation / Renal angiomyolipoma; ACR Appropriateness Criteria: Indeterminate Renal Mass (2020); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
  "ก้อนไต 1 cm ค่า HU ก้ำกึ่งจาก partial volume บน CT → MRI fat-suppressed หรือ CT ตัดบางวัดหลายจุด",
  "หญิงที่ AML ยืนยันแล้ว ถามว่าต้องทำ biopsy ไหม → ไม่ต้อง เพราะ macroscopic fat วินิจฉัยได้",
  "ชายก้อนไต 3 cm enhance แรง ไม่มีไขมัน → รักษาเหมือน RCC จนกว่าพิสูจน์ได้"
 ])

save(Q, OUT)

# ---------- 24 ----------
mk(Q, 24, [15],
 stem="A 52-year-old asymptomatic woman has a 2.5-cm renal angiomyolipoma on CT. What is the most appropriate management?",
 opts=["Partial nephrectomy","Selective arterial angioembolization","Periodic imaging surveillance","Radical nephrectomy","Everolimus therapy"],
 interp="AML ยืนยันจาก CT แล้ว ขนาด <b>2.5 cm</b> ไม่มีอาการ ในหญิง 52 ปี → ถามแนวทางรักษา ต้องใช้หลักว่ารักษา AML ตาม<b>ความเสี่ยงเลือดออก</b> ซึ่งก้อนเล็กไม่มีอาการเสี่ยงต่ำ",
 why="AML เป็นเนื้องอก benign อันตรายหลักคือ<b>เลือดออก</b> จากเส้นเลือดผนังหนาผิดรูปที่ขาด elastic lamina จนโป่งเป็น aneurysm · ข้อมูลคลาสสิกพบว่าก้อน <b>&lt;4 cm ส่วนใหญ่ไม่มีอาการและเลือดออกน้อยมาก</b> ขณะที่ก้อน &gt;4 cm มีอาการและเลือดออกบ่อยกว่าชัดเจน จึงเป็นที่มาของ <b>4-cm cut point</b> · ก้อนเล็กไม่มีอาการ → <b>active surveillance</b> ตรวจ US หรือ CT ซ้ำเป็นระยะ (ส่วนใหญ่ปีละครั้ง ห่างขึ้นถ้าขนาดคงที่) เพราะ sporadic AML โตช้า · การผ่าตัดหรือ embolization ในก้อนนี้คือรับความเสี่ยงหัตถการโดยไม่ได้ประโยชน์ · ปัจจุบัน EAU ไม่ใช้ขนาดอย่างเดียว แต่ดูอาการ การโต aneurysm ≥5 mm หญิงที่วางแผนตั้งครรภ์ และการเข้าถึงการรักษาฉุกเฉินร่วมด้วย · สไลด์หน้า 15 <b>Depend on risk of bleeding: 4-cm cut point</b> ลายมือ <b>\"&lt; 4 cm → f/u\"</b>",
 wrong={
  "A":"Partial nephrectomy เป็นการรักษาแบบเก็บไตสำหรับ AML ที่มีอาการ โตเร็ว หรือแยกจาก RCC ไม่ได้ — ในก้อน 2.5 cm ที่วินิจฉัยแน่นอนแล้วเป็นการผ่าตัดเกินจำเป็น · จะถูกถ้าหญิงอายุ 48 ปีมีก้อนไต 3 cm ไม่มีไขมันบน CT (fat-poor) enhance แยกจาก RCC ไม่ได้ และพร้อมผ่าตัด",
  "B":"Selective angioembolization เป็นทางเลือกแรกเมื่อ AML เลือดออก หรือเป็นการรักษา elective ของก้อนใหญ่มีอาการ — ก้อนเล็กไม่มีอาการไม่ต้องทำ · จะถูกถ้าหญิงอายุ 40 ปีที่มี AML 8 cm ปวดสีข้างเฉียบพลัน CT พบ hematoma รอบไตและ contrast รั่วจากก้อน",
  "D":"Radical nephrectomy เอาไตออกทั้งข้างเหมาะเฉพาะ AML ที่ใหญ่มากจนแทนที่เนื้อไตเกือบทั้งหมด หรือเลือดออกที่คุมด้วยวิธีอื่นไม่ได้ (ลายมือ \"ก้อนใหญ่มาก\") · จะถูกถ้าหญิงมี AML 20 cm แทนที่ไตซ้ายเกือบทั้งข้าง renal scan ไตซ้ายทำงานไม่ถึง 10% และปวดท้องเรื้อรัง",
  "E":"Everolimus (mTOR inhibitor) ใช้ใน AML ที่สัมพันธ์กับ tuberous sclerosis complex ซึ่งมีหลายก้อนสองข้าง ไม่ใช่ sporadic ก้อนเดียวเล็ก · จะถูกถ้าผู้ป่วย tuberous sclerosis อายุ 22 ปีมี AML หลายก้อนในไตทั้งสองข้าง ก้อนใหญ่สุด 4 cm และโตขึ้นในหนึ่งปี"
 },
 trap="เห็นคำว่า 'tumor' แล้วรีบเลือกตัดออก หรือคิดว่าก้อนเส้นเลือดต้อง embolize ไว้ก่อน — AML benign และก้อน &lt;4 cm ไม่มีอาการเลือดออกน้อยมาก ประโยชน์ของการรักษาไม่คุ้มความเสี่ยง",
 summary=[
  "AML <b>&lt;4 cm ไม่มีอาการ → surveillance</b> (US/CT ซ้ำ ส่วนใหญ่ปีละครั้ง)",
  "รักษาตามความเสี่ยงเลือดออก: ขนาด &gt;4 cm · อาการ · aneurysm ≥5 mm · โตเร็ว · หญิงวางแผนตั้งครรภ์ · follow-up ไม่ได้",
  "ตัวเลือกเมื่อต้องรักษา: selective angioembolization · partial nephrectomy (เก็บไต) · total nephrectomy เมื่อก้อนใหญ่มาก",
  "TSC: AML หลายก้อนสองข้าง → mTOR inhibitor (everolimus) เมื่อก้อนโต ≥3 cm",
  "เลือดออกใน retroperitoneum ส่วนใหญ่ tamponade หยุดเอง (ลายมือสไลด์หน้า 15)",
  "สไลด์หน้า 15: <b>4-cm cut point</b> · <b>Partial / total nephrectomy</b> · <b>Angioembolization</b>"
 ],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 15 ใช้ 4-cm cut point และลายมือ &lt;4 cm → f/u ตรงกับ EAU 2025 ที่ให้ active surveillance เป็นแนวทางหลักของ AML ส่วนใหญ่ · จุดต่าง: EAU 2025 ไม่ใช้ 4 cm เป็นเกณฑ์เดี่ยว เพราะก้อนใหญ่กว่า 4 cm หลายก้อนไม่เคยเลือดออก จึงดูอาการ การโต และหญิงวัยเจริญพันธุ์ร่วม · ในโจทย์คำตอบไม่เปลี่ยน",
 mnemonic="<b>'ต่ำกว่าสี่ ดูไว้ก่อน'</b> — AML &lt;4 cm ไม่มีอาการ = f/u",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Renal angiomyolipoma; Campbell-Walsh-Wein Urology 13th ed. (2025) — Benign renal tumors; International TSC Consensus Recommendations (2021)",
 variants=[
  "หญิงอายุ 28 ปีมี AML 4.5 cm ไม่มีอาการ วางแผนตั้งครรภ์ → พิจารณารักษาก่อนตั้งครรภ์ (embolization หรือ partial nephrectomy)",
  "AML 3 cm ไม่มีอาการ แต่ CT angiography พบ aneurysm ในก้อน 7 mm → ความเสี่ยงเลือดออกสูง พิจารณา selective embolization",
  "AML 2 cm ตรวจติดตามแล้วโตขึ้นเป็น 4.8 cm ใน 2 ปี → ทบทวนวินิจฉัยและพิจารณารักษา"
 ])

# ---------- 25 ----------
mk(Q, 25, [15],
 stem="A 45-year-old woman has a 6-cm renal angiomyolipoma causing recurrent flank pain. What is the most appropriate management?",
 opts=["Continued annual imaging surveillance","Radical nephrectomy","Selective arterial embolization","Everolimus monotherapy","Percutaneous core needle biopsy"],
 interp="AML ขนาด <b>6 cm</b> มี<b>อาการปวดซ้ำ</b> ไม่มีภาวะฉุกเฉิน → ถามการรักษาแบบ elective ต้องใช้หลักว่าก้อน &gt;4 cm มีอาการต้องรักษา และควร<b>เก็บเนื้อไต</b>เพราะเป็นเนื้องอก benign",
 why="AML ที่ <b>&gt;4 cm และมีอาการ</b> (ปวดจาก microhemorrhage หรือก้อนดัน) มีโอกาสเลือดออกรุนแรงสูงกว่าก้อนเล็กชัดเจน จึงควรรักษาแบบ elective ก่อนเกิดเลือดออกใหญ่ · เป้าหมายคือ<b>ลดความเสี่ยงเลือดออกโดยเก็บเนื้อไตมากที่สุด</b> เพราะก้อน benign → <b>selective arterial embolization</b> อุดเฉพาะแขนงที่เลี้ยงก้อน เจ็บน้อย ก้อนยุบลงและลดเลือดออก ข้อเสียคือ post-embolization syndrome (ไข้ ปวด คลื่นไส้) และอาจต้องทำซ้ำราว 1 ใน 3 · <b>partial nephrectomy</b> เป็นทางเลือกเก็บไตที่เท่าเทียมกัน (เลือกตามตำแหน่งก้อนและความถนัดของสถาบัน) · <b>radical nephrectomy</b> สงวนไว้กรณีก้อนใหญ่มากจนไม่เหลือเนื้อไต · สไลด์หน้า 15 <b>Depend on risk of bleeding: 4-cm cut point · Partial / total nephrectomy · Angioembolization</b>",
 wrong={
  "A":"Surveillance เหมาะกับ AML ไม่มีอาการ โดยเฉพาะ &lt;4 cm — ก้อน 6 cm ที่ปวดซ้ำบ่งว่ามีเลือดออกเล็ก ๆ หรือก้อนดัน ความเสี่ยงเลือดออกใหญ่สูง การรอดูไม่ปลอดภัย · จะถูกถ้าหญิงอายุ 55 ปีมี AML 2 cm พบโดยบังเอิญ ไม่มีอาการ และไม่มี aneurysm ในก้อน",
  "B":"Radical nephrectomy เสียไตทั้งข้างเพื่อเนื้องอก benign ที่ยังเก็บเนื้อไตได้ เพิ่มความเสี่ยงไตเสื่อมระยะยาว — ใช้เมื่อก้อนแทนที่ไตเกือบทั้งหมด (ลายมือ \"ก้อนใหญ่มาก\") · จะถูกถ้าหญิงมี AML 22 cm กินพื้นที่ไตขวาเกือบทั้งข้าง เนื้อไตที่เหลือทำงานไม่ถึง 10% และปวดเรื้อรัง",
  "D":"Everolimus ลดขนาด AML ได้ราวครึ่งหนึ่งของผู้ป่วยใน tuberous sclerosis แต่ก้อนโตกลับเมื่อหยุดยา และไม่ใช่การรักษามาตรฐานของ sporadic AML ก้อนเดียว · จะถูกถ้าผู้ป่วย tuberous sclerosis อายุ 25 ปีมี AML หลายก้อนสองข้าง ใหญ่สุด 6 cm โตต่อเนื่อง ผ่าตัดเก็บไตไม่ได้",
  "E":"Biopsy ใช้เมื่อก้อนไตไม่มีไขมันแยกจาก RCC ไม่ได้ — AML ที่เห็นไขมันชัดบน CT วินิจฉัยได้แล้ว การเจาะไม่เปลี่ยนการรักษาและเพิ่มเลือดออก · จะถูกถ้าหญิงอายุ 50 ปีมีก้อนไต 3 cm ไม่มีไขมันบน CT สงสัย fat-poor AML และต้องการเลี่ยงผ่าตัดหากเป็นก้อน benign"
 },
 trap="เลือก radical nephrectomy เพราะก้อนใหญ่และมีอาการ หรือเลือก surveillance เพราะจำว่า AML benign — ต้องรวมสองหลัก: <b>มีอาการ/ใหญ่ → รักษา</b> แต่ <b>benign → เก็บไต</b>",
 summary=[
  "AML <b>&gt;4 cm มีอาการ</b> → รักษาแบบ elective ด้วยวิธี<b>เก็บไต</b>: selective embolization หรือ partial nephrectomy",
  "Embolization: เจ็บน้อย ก้อนยุบ · post-embolization syndrome · ทำซ้ำได้ราว 1 ใน 3",
  "Partial nephrectomy: ทางเลือกเท่าเทียม เลือกตามตำแหน่งก้อนและสถาบัน",
  "Total/radical nephrectomy: เฉพาะก้อนใหญ่มากไม่เหลือเนื้อไต หรือเลือดออกคุมไม่ได้",
  "TSC หลายก้อนสองข้าง → everolimus (ก้อนโตกลับเมื่อหยุดยา)",
  "สไลด์หน้า 15 ลายมือ <b>\"∵ มีสปก. ของเส้นเลือด\"</b> — เหตุที่ต้องประเมินความเสี่ยงเลือดออก"
 ],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจปานกลาง-สูง — ก้อน 6 cm มีอาการต้องรักษา และ embolization เป็นวิธีเก็บไตที่สไลด์หน้า 15 ระบุ · EAU 2025 ให้ SAE, partial nephrectomy และ thermal ablation เป็นทางเลือกโดยไม่ระบุว่าวิธีใดดีกว่า (ช้อยจึงไม่มี partial nephrectomy) · ข้อจำกัด: SAE ต้องทำซ้ำบ่อยกว่าการผ่าตัด ควรแจ้งผู้ป่วย",
 mnemonic="<b>'ใหญ่ + ปวด = รักษา · benign = เก็บไต'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Renal angiomyolipoma; Campbell-Walsh-Wein Urology 13th ed. (2025) — Benign renal tumors; EXIST-2 trial (Lancet 2013)",
 variants=[
  "AML 6 cm อยู่ขั้วล่างไต โตออกนอกไต ศัลยแพทย์ถนัด robotic → robotic partial nephrectomy เป็นทางเลือกเก็บไตได้",
  "AML 5 cm ไม่มีอาการ ไม่มี aneurysm หญิงอายุ 65 ปี โรคหัวใจหนัก → active surveillance ได้ตาม EAU",
  "หลัง embolization 1 วันมีไข้ 38.3°C ปวดสีข้าง ไม่มีหนองหรือแก๊สบน CT → post-embolization syndrome ให้ยาแก้ปวดลดไข้"
 ])

# ---------- 26 ----------
mk(Q, 26, [15],
 stem="A 34-year-old woman with a known 7-cm left renal angiomyolipoma presents with sudden severe left flank pain and a tender flank mass. Blood pressure is 84/50 mm Hg, pulse 126/min, and hemoglobin 7.6 g/dL. After 2 L of crystalloid and 2 units of packed red cells, blood pressure is 100/64 mm Hg. CT shows a large perirenal hematoma with active contrast extravasation from the mass. What is the most appropriate next step?",
 opts=["Emergency open radical nephrectomy","Bed rest with serial hemoglobin monitoring","Elective partial nephrectomy","Percutaneous drainage of the hematoma","Selective arterial embolization"],
 interp="AML 7 cm มาด้วยปวดสีข้างเฉียบพลัน + ก้อนที่สีข้าง + ช็อก (Lenk's triad) ตอบสนองต่อการ resuscitate บางส่วน CT มี <b>active extravasation</b> → ถามขั้นต่อไป ต้องใช้หลักหยุดเลือดแบบเก็บไตใน hemodynamically responder",
 why="ภาวะนี้คือ <b>Wunderlich syndrome</b> (spontaneous renal hemorrhage) — AML เป็นสาเหตุที่พบบ่อยที่สุด อาการ <b>Lenk's triad</b>: ปวดสีข้างเฉียบพลัน + คลำได้ก้อน + hypovolemic shock · ลายมือบอกว่าเลือดออกใน retroperitoneum ส่วนใหญ่หยุดเองจาก tamponade แต่เมื่อมี<b>ช็อก + contrast รั่วต่อเนื่อง</b> แปลว่ายังไม่หยุด รอไม่ได้ · ผู้ป่วยตอบสนองต่อสารน้ำและเลือดพอจะไปห้องหัตถการ → <b>selective arterial embolization</b> เป็นการรักษาแรกตาม EAU: หยุดเลือดสำเร็จสูงมาก อุดเฉพาะแขนงที่เลี้ยงก้อน <b>เก็บเนื้อไต</b> และเลี่ยงผ่าตัดใน retroperitoneum ที่เต็มไปด้วยเลือดซึ่งมักจบที่ตัดไตทั้งข้าง · ผ่าตัดฉุกเฉินเก็บไว้เมื่อช็อกไม่ตอบสนอง หรือ embolization ล้มเหลว/ทำไม่ได้ · สไลด์หน้า 15 <b>\"Depend on risk of bleeding: 4-cm cut point\"</b> และ <b>\"Angioembolization\"</b>",
 wrong={
  "A":"Radical nephrectomy ฉุกเฉินหยุดเลือดได้แน่นอนแต่เสียไตทั้งข้างในเนื้องอก benign — ใช้เมื่อช็อกไม่ตอบสนองต่อการให้เลือดหรือไม่มี interventional radiology · จะถูกถ้าหญิงที่ AML แตก ความดันยังต่ำ 70/40 mm Hg หลังให้เลือด 6 ยูนิต และโรงพยาบาลไม่มีห้อง angiography",
  "B":"Bed rest ติดตาม Hb อาศัย tamponade ใน retroperitoneum ตามลายมือ ซึ่งใช้ได้กับเลือดออกเล็กที่หยุดแล้ว — ผู้ป่วยในโจทย์มีช็อกและ contrast รั่วต่อเนื่อง · จะถูกถ้าหญิงที่มี AML 4.5 cm ปวดสีข้าง สัญญาณชีพปกติ Hb คงที่ CT มี hematoma ใต้ capsule เล็กไม่มี contrast รั่ว",
  "C":"Partial nephrectomy แบบ elective เป็นการรักษาเด็ดขาดหลังผู้ป่วยพ้นภาวะวิกฤต ไม่ใช่วิธีหยุดเลือดเฉียบพลันขณะช็อก · จะถูกถ้าหญิงที่ AML เลือดออกและ embolize สำเร็จเมื่อ 3 เดือนก่อน ก้อนยังเหลือ 5 cm มีอาการปวด และต้องการรักษาให้จบ",
  "D":"การเจาะระบาย hematoma ไม่หยุดเลือดจากแหล่งในก้อน และยังทำลาย tamponade ทำให้เลือดออกมากขึ้น · จะถูกถ้าหญิงที่เคย AML เลือดออกเมื่อ 3 สัปดาห์ก่อน ตอนนี้มีไข้สูง hematoma รอบไตมีแก๊สและผนัง enhance บน CT เข้ากับ hematoma ติดเชื้อ"
 },
 trap="จำลายมือ 'ส่วนใหญ่หยุดเองได้ (tamponade)' แล้วเลือก conservative หรือเห็นช็อกแล้วรีบผ่าตัดตัดไต — ตัวตัดสินคือ<b>ตอบสนองต่อ resuscitation หรือไม่</b>: ตอบสนอง + contrast รั่ว = embolize · ไม่ตอบสนอง = ผ่าตัด",
 summary=[
  "AML แตก + ช็อก + active extravasation ที่ตอบสนองต่อ resuscitation → <b>selective arterial embolization</b> (เก็บไต)",
  "<b>Wunderlich syndrome</b> = spontaneous renal hemorrhage · <b>Lenk's triad</b> = ปวดสีข้างเฉียบพลัน + ก้อน + ช็อก",
  "ช็อกไม่ตอบสนอง/ไม่มี IR/embolize ล้มเหลว → ผ่าตัดฉุกเฉิน (มักต้อง nephrectomy)",
  "เลือดออกเล็ก หยุดแล้ว สัญญาณชีพปกติ → conservative ได้ (tamponade)",
  "ปัจจัยเสี่ยงแตก: ขนาดใหญ่ · aneurysm ≥5 mm · ตั้งครรภ์ · TSC",
  "สไลด์หน้า 15 ลายมือ <b>\"ใน retroperitoneum ; ส่วนใหญ่หยุดเองได้ (temponade)\"</b>"
 ],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — EAU 2025 และ AUA Urotrauma Guideline ให้ selective angioembolization เป็นวิธีแรกของเลือดออกจากไตในผู้ที่ตอบสนองต่อการ resuscitate · สไลด์หน้า 15 ระบุ Angioembolization ส่วนลายมือ 'ส่วนใหญ่หยุดเองได้' ใช้กับเลือดออกเล็ก ไม่ใช่รายที่ช็อกและ contrast รั่ว (temponade ที่ถูกคือ tamponade)",
 mnemonic="<b>'Lenk's triad: Pain–Mass–Shock'</b> · <b>'ตอบสนองไป IR ไม่ตอบสนองไป OR'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Renal angiomyolipoma; AUA Urotrauma Guideline (2020 amendment); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
  "หญิงตั้งครรภ์ 28 สัปดาห์ที่มี AML 6 cm ปวดสีข้างเฉียบพลัน Hb ลด → ประเมินด้วย US/MRI แล้ว embolize ร่วมกับทีมสูติ (การตั้งครรภ์เพิ่มความเสี่ยงแตก)",
  "ชายอายุ 60 ปีไม่เคยรู้ว่ามีก้อนไต มาด้วย Wunderlich syndrome CT มีแต่ hematoma บดบังไต → embolize หยุดเลือด แล้ว CT/MRI ซ้ำหลังเลือดสลายเพื่อหา RCC",
  "ผู้ป่วย tuberous sclerosis มี AML สองข้าง ข้างหนึ่งแตก → superselective embolization เพื่อเก็บเนื้อไตให้มากที่สุด แล้วให้ everolimus ระยะยาวคุมก้อนที่เหลือ"
 ])

save(Q, OUT)

# ---------- 27 ----------
mk(Q, 27, [16],
 stem="A 58-year-old man has an incidental 4.5-cm right renal mass on CT performed for suspected appendicitis. The mass enhances avidly, contains no fat, and has a central stellate low-attenuation area. Chest CT is clear, and renal function is normal. Which investigation establishes the definitive diagnosis?",
 opts=["Multiphase contrast-enhanced CT","MRI with fat-suppressed sequences","Histopathologic examination","Selective renal angiography","Technetium-99m sestamibi scintigraphy"],
 interp="ก้อนไต solid enhance ไม่มีไขมัน มี <b>central stellate scar</b> → นึกถึง oncocytoma แต่ถามว่าอะไร<b>ยืนยันวินิจฉัยได้เด็ดขาด</b> ต้องรู้ว่า oncocytoma แยกจาก RCC ด้วย clinical/imaging ไม่ได้",
 why="Oncocytoma เป็นเนื้องอก <b>benign</b> ราว 3–7% ของก้อนไต solid มาจาก intercalated cell ของ collecting duct หน้าตัดสีน้ำตาลแดง (mahogany) และมี <b>central scar</b> ราว 1 ใน 3 · ปัญหาคือ<b>ไม่มีลักษณะทางภาพใดจำเพาะ</b>: central scar พบใน RCC ได้ (โดยเฉพาะ chromophobe และ clear cell ที่มี necrosis ตรงกลาง) · spoke-wheel บน angiography และ segmental enhancement inversion บน MRI ก็ไม่แม่นพอ · และพบ RCC ร่วมในไตเดียวกันได้ → การวินิจฉัยเด็ดขาดคือ<b>พยาธิวิทยา</b> · core biopsy ช่วยได้ แต่บางครั้งรายงานได้แค่ 'oncocytic neoplasm' เพราะคล้าย chromophobe RCC และ hybrid oncocytic tumor · ชิ้นเนื้อจาก partial nephrectomy ให้คำตอบสุดท้ายและเป็นการรักษาไปพร้อมกัน · สไลด์หน้า 16 <b>Cannot differentiated from RCC by clinical or radiographic finding · Pathologic diagnosis</b>",
 wrong={
  "A":"CT หลายเฟส (ไม่ฉีดสี + nephrographic) ใช้พิสูจน์ว่าก้อน enhance หรือไม่ ซึ่งก้อนในโจทย์ enhance แน่นอนแล้ว และ CT ไม่แยก oncocytoma กับ RCC · จะถูกถ้าชายที่มีรอยโรคไต 2 cm ทึบ 75 HU บน CT ฉีดสีเฟสเดียว แล้ว CT หลายเฟสพบว่าไม่ enhance ยืนยัน hyperdense cyst",
  "B":"MRI fat-suppressed ยืนยันไขมันก้อนใหญ่ใน AML ที่ CT ก้ำกึ่ง แต่ไม่มีลักษณะที่จำเพาะต่อ oncocytoma และก้อนนี้ไม่มีไขมัน · จะถูกถ้าหญิงที่มีก้อนไต 1 cm ซึ่ง CT วัดไขมันไม่ได้ชัดเพราะ partial volume และ MRI พบสัญญาณไขมันหายไปเมื่อ fat suppression",
  "D":"Angiography เห็นรูปแบบ spoke-wheel ใน oncocytoma บางราย แต่ไม่จำเพาะ ปัจจุบันใช้วินิจฉัยและรักษาความผิดปกติของเส้นเลือดไต · จะถูกถ้าหญิงปัสสาวะเป็นเลือดสดหลังเจาะชิ้นเนื้อไต 1 สัปดาห์ Doppler สงสัย arteriovenous fistula ต้องการยืนยันและ embolize",
  "E":"Sestamibi SPECT ช่วยคัดกรอง: oncocytoma และ hybrid oncocytic tumor มักจับสาร ส่วน RCC ส่วนใหญ่ไม่จับ แต่ chromophobe บางรายจับได้ จึงเป็นแค่เครื่องมือเสริม · ไม่มีสถานการณ์ใดที่ sestamibi ยืนยันชนิดก้อนไตได้เด็ดขาด เพราะผลบวกเกิดได้ทั้ง benign และมะเร็ง"
 },
 trap="เห็น central scar แล้วคิดว่าภาพวินิจฉัย oncocytoma ได้ จึงเลือกภาพที่ละเอียดขึ้น — ภาพทุกชนิดแยก oncocytoma จาก RCC ไม่ได้ คำตอบเดียวที่ 'definitive' คือ<b>พยาธิวิทยา</b>",
 summary=[
  "Oncocytoma วินิจฉัยเด็ดขาดด้วย<b>พยาธิวิทยา</b> — clinical/imaging แยกจาก RCC ไม่ได้",
  "Central scar พบ ~1 ใน 3 ของ oncocytoma และพบใน RCC ได้ · spoke-wheel ไม่จำเพาะ",
  "Biopsy อาจได้แค่ 'oncocytic neoplasm' (คล้าย chromophobe, hybrid tumor) · partial nephrectomy ให้คำตอบสุดท้าย",
  "ที่มา: intercalated cell ของ collecting duct · สีน้ำตาลแดง (mahogany) · eosinophilic granular cytoplasm (mitochondria มาก)",
  "Sestamibi: oncocytoma มักจับสาร RCC ส่วนใหญ่ไม่จับ — เครื่องมือเสริม ไม่ใช่การยืนยัน",
  "ลายมือสไลด์หน้า 16 <b>\"~ RCC (chromophabe)\"</b>"
 ],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 16 เขียนตรงว่า Pathologic diagnosis และ EAU 2025 ยืนยันว่า imaging แยก oncocytoma จาก RCC ไม่ได้ · ข้อควรรู้เพิ่ม: biopsy ปัจจุบันปลอดภัย seeding พบน้อยมาก ใช้ได้ก่อน active surveillance แต่ความแม่นยำสำหรับ oncocytic tumor ต่ำกว่าก้อนชนิดอื่น · ลายมือสะกด chromophabe ที่ถูกคือ chromophobe",
 mnemonic="<b>'Scar ไม่ใช่ใบรับรอง — Onco ต้องดูชิ้นเนื้อ'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Renal tumour biopsy / Oncocytoma; WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
  "ผู้ป่วย Birt-Hogg-Dubé (fibrofolliculoma ที่หน้า pneumothorax ซ้ำ) มีก้อนไตหลายก้อนสองข้าง → hybrid oncocytic/chromophobe tumor ทำ nephron-sparing",
  "ชายอายุ 78 ปี โรคร่วมมาก ก้อนไต 2.5 cm biopsy ได้ oncocytic neoplasm เข้าได้กับ oncocytoma → active surveillance ได้",
  "ก้อนไต 4 cm ไม่มีไขมัน ผู้ป่วยแข็งแรง → partial nephrectomy เลยได้โดยไม่ต้อง biopsy เพราะผลชิ้นเนื้อไม่เปลี่ยนการรักษา"
 ])

# ---------- 28 ----------
mk(Q, 28, [16],
 stem="A 66-year-old woman with type 2 diabetes and stage 3 chronic kidney disease has an incidental 3.5-cm enhancing left renal mass with a central stellate scar and no fat on CT. She has read that such scars mean a benign oncocytoma and wishes to avoid surgery. Which statement is correct?",
 opts=["The central scar confirms oncocytoma and excludes malignancy","Imaging cannot reliably distinguish it from renal cell carcinoma","A biopsy showing oncocytic cells excludes chromophobe carcinoma","Absence of macroscopic fat proves the lesion is malignant","Interval growth during surveillance confirms renal cell carcinoma"],
 interp="ก้อนไต 3.5 cm enhance มี <b>central stellate scar</b> ไม่มีไขมัน ผู้ป่วย CKD อยากเลี่ยงผ่าตัดเพราะเชื่อว่า scar = benign → ถามข้อความที่ถูก ต้องรู้ข้อจำกัดของ imaging และ biopsy ใน oncocytoma",
 why="จุดหลอกคือความเชื่อว่า <b>central scar = oncocytoma = ไม่ต้องทำอะไร</b> · ความจริง scar พบเพียงราว 1 ใน 3 ของ oncocytoma และ<b>พบใน RCC ได้</b> (chromophobe และ clear cell ที่ตายตรงกลาง) ไม่มี imaging ใด (CT MRI angiography) ที่แยกได้แน่นอน → ก้อน solid enhance ต้องถือเป็น <b>RCC จนกว่าพยาธิวิทยาพิสูจน์</b> · สำหรับผู้ป่วยที่ไตเสื่อมและอยากเลี่ยงผ่าตัด ทางที่เหมาะคือ <b>renal mass biopsy</b>: ถ้าได้ oncocytic neoplasm เข้าได้กับ oncocytoma → active surveillance ได้ ถ้าเป็น RCC → partial nephrectomy หรือ thermal ablation (ก้อน ≤3–4 cm) เพื่อเก็บไต · การโตระหว่างติดตามไม่ได้แยก benign กับมะเร็ง เพราะ oncocytoma ก็โตได้ใกล้เคียง small RCC · สไลด์หน้า 16 <b>Central scar · Cannot differentiated from RCC by clinical or radiographic finding</b>",
 wrong={
  "A":"Central scar เป็นลักษณะที่พบบ่อยของ oncocytoma แต่ไม่จำเพาะ พบใน chromophobe และ clear cell RCC ที่มี necrosis ตรงกลางได้ และ oncocytoma ส่วนใหญ่ไม่มี scar · ไม่มีสถานการณ์ใดที่ scar บนภาพยืนยัน oncocytoma และตัดมะเร็งได้ เพราะ scar ไม่ได้บอกชนิดเซลล์",
  "C":"Biopsy ที่เห็น oncocytic cell (cytoplasm ชมพูเป็นแกรนูล) พบได้ทั้ง oncocytoma, eosinophilic chromophobe RCC และ hybrid tumor ต้องอาศัย immunohistochemistry (เช่น CK7 กระจายทั่วใน chromophobe) และบางครั้งยังสรุปไม่ได้ · ไม่มีสถานการณ์ใดที่ลักษณะ oncocytic cell อย่างเดียวตัด chromophobe ได้",
  "D":"ก้อนไม่มีไขมันอาจเป็น benign ได้หลายชนิด: oncocytoma, fat-poor AML, metanephric adenoma — การไม่มีไขมันแค่ตัด AML แบบคลาสสิกออก ไม่ได้พิสูจน์มะเร็ง · ไม่มีสถานการณ์ใดที่การไม่มีไขมันพิสูจน์ว่าเป็นมะเร็ง เพราะการพิสูจน์มะเร็งต้องใช้พยาธิวิทยา",
  "E":"Oncocytoma โตได้ระหว่างติดตามในอัตราใกล้เคียง small RCC (ราว 1–3 mm ต่อปี) การโตจึงเป็นเหตุให้ทบทวนการรักษา แต่ไม่ยืนยันมะเร็ง · ไม่มีสถานการณ์ใดที่การโตอย่างเดียวยืนยัน RCC ได้ เพราะเนื้องอก benign หลายชนิดก็โตและการยืนยันต้องใช้ชิ้นเนื้อ"
 },
 trap="ข้อมูลล่อคือ 'central stellate scar' + ความเชื่อของผู้ป่วย ทำให้เลือก A หรือคิดว่า biopsy แยกได้เสมอ — ยึดหลัก imaging แยก oncocytoma จาก RCC ไม่ได้ ข้อความที่ใช้ confirms/proves/excludes จากภาพหรือการโตผิดหมด",
 summary=[
  "Central scar <b>ไม่จำเพาะ</b> → imaging แยก oncocytoma จาก RCC ไม่ได้ ก้อน solid enhance = RCC จนกว่าพิสูจน์",
  "Scar พบ ~1 ใน 3 ของ oncocytoma · พบใน chromophobe และ clear cell RCC ที่มี necrosis",
  "ผู้ป่วยอยากเลี่ยงผ่าตัด/ไตเสื่อม → biopsy: oncocytoma → surveillance · RCC → partial nephrectomy หรือ ablation",
  "Biopsy oncocytic cell ≠ ตัด chromophobe ได้ (ต้อง IHC บางครั้งได้แค่ oncocytic neoplasm)",
  "การโตไม่แยก benign กับ malignant · การไม่มีไขมันไม่พิสูจน์มะเร็ง",
  "สไลด์หน้า 16: <b>Benign renal tumor</b> · <b>Central scar</b> · <b>Pathologic diagnosis</b>"
 ],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ตรงกับสไลด์หน้า 16 และ EAU 2025 ที่ว่าไม่มี imaging ใดแยก oncocytoma จาก RCC ได้ · สไลด์ไม่ได้พูดถึง: EAU 2025 และ AUA Renal Mass 2021 แนะนำ biopsy ก่อน active surveillance หรือ ablation และยอมรับ surveillance ใน oncocytoma ที่ biopsy ยืนยัน · 'Cannot differentiated' ที่ถูกคือ cannot be differentiated",
 mnemonic="<b>'Scar ≠ Safe'</b> — confirms/proves/excludes จากภาพ = ผิด",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Renal tumour biopsy / Oncocytoma; AUA Guideline: Renal Mass and Localized Renal Cancer (2021); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
  "ชายอายุ 70 ปีไตข้างเดียว ก้อน 2.8 cm biopsy ได้ clear cell RCC → thermal ablation หรือ partial nephrectomy เพื่อเก็บไต",
  "หญิงที่ biopsy ได้ oncocytoma ติดตาม 2 ปีก้อนโต 2 mm/ปี ไม่มีอาการ → ติดตามต่อได้ ไม่ต้องรีบผ่าตัดเพียงเพราะโต",
  "ก้อนไต biopsy รายงาน 'oncocytic neoplasm, cannot exclude chromophobe' ผู้ป่วยแข็งแรง → partial nephrectomy เพื่อวินิจฉัยและรักษา"
 ])

save(Q, OUT)

# ---------- 29 ----------
mk(Q, 29, [18, 's2'],
 stem="A 64-year-old man undergoes partial nephrectomy for an incidentally detected 3-cm enhancing cortical mass in the left kidney. Histology shows nests of cells with clear cytoplasm in a delicate vascular network, confirming clear cell renal cell carcinoma. From which cells does this tumor originate?",
 opts=["Renal tubular epithelial cells","Urothelial cells of the renal pelvis","Nephrogenic blastemal cells","Juxtaglomerular cells","Perivascular epithelioid cells"],
 interp="ก้อน cortical 3 cm พบโดยบังเอิญ พยาธิวิทยาเป็น <b>clear cell RCC</b> → ถามต้นกำเนิดเซลล์ ต้องรู้ว่า RCC เป็น <b>adenocarcinoma จาก renal tubular epithelium</b> ต่างจากมะเร็งไตชนิดอื่น",
 why="RCC คือ <b>adenocarcinoma ที่เกิดจากเยื่อบุท่อไตฝอย (renal tubular epithelium)</b> ในเนื้อไตส่วน cortex — ชนิดย่อยต่างกันตามส่วนของ nephron: <b>clear cell และ papillary มาจาก proximal convoluted tubule</b> · chromophobe (และ oncocytoma) มาจาก intercalated cell ของ distal nephron/collecting duct · collecting duct carcinoma มาจากท่อ Bellini · เซลล์ clear cell ใสเพราะสะสม<b>ไขมันและ glycogen</b> หน้าตัดจึงเป็นสีเหลืองทอง ซึ่งเป็นที่มาของชื่อเก่า 'hypernephroma' (เดิมเชื่อว่ามาจากเนื้อต่อมหมวกไตที่หลงอยู่ในไต — ไม่จริง) · ต่างจาก urothelial carcinoma ของ renal pelvis ที่มาจากเยื่อบุทางเดินปัสสาวะ และ Wilms tumor จาก metanephric blastema · สไลด์หน้า 18 <b>Pathology : adenocarcinoma derived from renal tubular epithelial cells</b>",
 wrong={
  "B":"Urothelium ของ renal pelvis เป็นต้นกำเนิดของ urothelial carcinoma (upper tract) ที่อยู่ใน renal sinus/collecting system ไม่ใช่ก้อนใน cortex · จะถูกถ้าชายสูบบุหรี่ 70 ปีปัสสาวะเป็นเลือด CT urography พบ filling defect ใน renal pelvis และ nephroureterectomy ได้ high-grade urothelial carcinoma",
  "C":"Nephrogenic (metanephric) blastema เป็นเซลล์ตัวอ่อนของไตที่ค้างอยู่ เป็นต้นกำเนิดของ Wilms tumor ในเด็ก ซึ่งมี triphasic histology (blastema, epithelium, stroma) · จะถูกถ้าเด็กอายุ 3 ปีมีก้อนท้องใหญ่คลำได้ข้างเดียว ผ่าตัดแล้วพยาธิวิทยาเป็น triphasic nephroblastoma",
  "D":"Juxtaglomerular cell เป็นต้นกำเนิดของ reninoma (juxtaglomerular cell tumor) ก้อนไตเล็ก benign ที่หลั่ง renin ทำให้ความดันสูงรุนแรงและ hypokalemia ในคนอายุน้อย · จะถูกถ้าหญิงอายุ 22 ปีความดันสูงรุนแรง potassium ต่ำ renin สูง พบก้อนไต 2 cm และผ่าตัดแล้วความดันกลับปกติ",
  "E":"Perivascular epithelioid cell (PEC) เป็นต้นกำเนิดของ angiomyolipoma ซึ่ง WHO จัดในกลุ่ม PEComa (เซลล์ย้อม HMB-45 และ melan-A ได้) · จะถูกถ้าหญิงอายุ 45 ปีมีก้อนไตที่มีไขมัน −60 HU บน CT ผ่าตัดแล้วพบไขมัน กล้ามเนื้อเรียบ เส้นเลือดผนังหนา ย้อม HMB-45 บวก"
 },
 trap="ชื่อเก่า 'hypernephroma' ชวนให้คิดว่ามาจากต่อมหมวกไต และคำว่า 'มะเร็งไต' ชวนนึกถึง urothelium ของ pelvis — RCC อยู่ใน cortex และเป็น <b>adenocarcinoma</b> = มาจากเซลล์เยื่อบุท่อไตฝอย",
 summary=[
  "RCC = <b>adenocarcinoma จาก renal tubular epithelium</b> (cortex)",
  "Clear cell + papillary ← proximal convoluted tubule · chromophobe + oncocytoma ← intercalated cell · collecting duct carcinoma ← ท่อ Bellini",
  "Clear cell ใสจากไขมัน + glycogen → หน้าตัดสีเหลืองทอง (ชื่อเก่า hypernephroma, Grawitz tumor)",
  "มะเร็ง/ก้อนไตอื่น: urothelial carcinoma ← urothelium · Wilms ← metanephric blastema · AML ← PEC · reninoma ← juxtaglomerular cell",
  "แนวโน้มปัจจุบัน: พบ small tumor โดยบังเอิญมากขึ้น (โน้ตผู้จดสไลด์หน้า 18: เจอระยะแรกตัดหมด โอกาสหายสูง)",
  "ชีทหน้า 2: ชื่อเรียกอื่น <b>(Adenocarcinoma, renal carcinoma, Grawitz's tumour, hypernephroma, nephrocarcinoma, clear cell carcinoma)</b>"
 ],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 18 เขียนตรงว่า adenocarcinoma derived from renal tubular epithelial cells ตรงกับ WHO 2022 · จุดที่ชีทหน้า 2 ต่างจากปัจจุบัน: ใช้ hypernephroma/clear cell carcinoma เป็นชื่อรวมของ RCC ขณะที่ WHO 2022 ให้ clear cell เป็นชนิดย่อยหนึ่ง (70–80%) และเลิกใช้ hypernephroma เพราะสื่อว่ามาจากต่อมหมวกไต",
 mnemonic="<b>'RCC = Rim (cortex) + Tubule → adeno'</b> · Clear/Papillary = Proximal",
 guide="WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant renal tumors; Robbins and Cotran Pathologic Basis of Disease 10th ed. (2020)",
 variants=[
  "ผู้ป่วยล้างไตมานาน 10 ปี มี acquired cystic kidney disease และก้อนไตหลายก้อน → papillary RCC (จาก proximal tubule) ต้อง screen เป็นระยะ",
  "ชายอายุ 30 ปีมี sickle cell trait ก้อนไตลุกลามที่ medulla แพร่กระจายเร็ว → renal medullary carcinoma",
  "ผู้ป่วย VHL มี clear cell RCC หลายก้อนสองข้าง → กลไกคือ VHL inactivation → HIF สะสม → VEGF สูง (เหตุที่ตอบสนองยา anti-VEGF)"
 ])

# ---------- 30 ----------
mk(Q, 30, [18, 's3', 's4'],
 stem="A 62-year-old man asks about his newly diagnosed renal cell carcinoma. Which statement is correct?",
 opts=["It is the most common urologic cancer","Most patients present with flank pain, hematuria, and a palpable mass","Its peak incidence occurs in the fourth decade","Cytotoxic chemotherapy is the mainstay of cure","Complete resection of localized disease is often curative"],
 interp="ชายวัย 60 ปีเพิ่งวินิจฉัย RCC ถามข้อความที่ถูก → ต้องรู้ epidemiology และธรรมชาติของ RCC: พบบ่อยแค่ไหน อายุ อาการที่พบจริง และ<b>หลักรักษาที่หายขาดได้คือผ่าตัด</b>",
 why="RCC คิดเป็นราว <b>2–3% ของมะเร็งผู้ใหญ่</b> พบมากใน<b>อายุ 60–70 ปี</b> และเป็นมะเร็งทางเดินปัสสาวะที่พบบ่อยซึ่ง<b>ร้ายแรงที่สุด</b> (สัดส่วนผู้เสียชีวิตต่อผู้ป่วยใหม่สูงกว่า prostate และ bladder) เพราะดื้อต่อ<b>เคมีบำบัดและรังสี</b>และมักไม่มีอาการจนลุกลาม · แต่ปัจจุบันกว่าครึ่ง<b>พบโดยบังเอิญ</b>จาก US/CT ขณะก้อนยังเล็กและอยู่ในไต → <b>ผ่าตัดเอาออกหมด</b> (partial หรือ radical nephrectomy) มีโอกาสหายขาดสูง: อัตรารอด 5 ปีของโรคเฉพาะที่ราว 90% เทียบกับต่ำกว่า 20% เมื่อแพร่กระจาย · classic triad พบเพียงราว 6–10% และบ่งโรคระยะลุกลาม · โรคแพร่กระจายใช้ immunotherapy ± targeted therapy ไม่ใช่เคมีบำบัด · สไลด์หน้า 18 โน้ตที่เพิ่มไว้ <b>\"**เจอระยะแรก if remove ก้อนได้หมด = โอกาสหายขาดสูงมากๆๆๆ\"</b>",
 wrong={
  "A":"มะเร็งทางเดินปัสสาวะที่พบบ่อยที่สุดคือ prostate cancer ตามด้วย bladder cancer — RCC พบน้อยกว่าแต่ร้ายแรงที่สุดในกลุ่มนี้ สไลด์จึงเขียน most lethal ไม่ใช่ most common · จะถูกถ้าชายอายุ 70 ปีเพิ่งวินิจฉัย prostate adenocarcinoma จาก PSA สูงและ biopsy ถามข้อความเดียวกันเกี่ยวกับมะเร็งของตน",
  "B":"Classic triad (ปวดสีข้าง ปัสสาวะเป็นเลือด คลำก้อนได้) พบเพียงราว 6–10% ของ RCC และมักหมายถึงโรคลุกลามแล้ว (too-late triad) ส่วนใหญ่ไม่มีอาการ · ไม่มีสถานการณ์ใดที่ผู้ป่วย RCC ส่วนใหญ่มาด้วย triad ครบ เพราะแม้ในยุคก่อน CT ก็พบ triad ครบเพียงส่วนน้อย",
  "C":"RCC ทั่วไปพบมากในทศวรรษที่ 6–7 (อายุ 60–70 ปี) — ทศวรรษที่ 4 เป็นช่วงอายุของ RCC ทางพันธุกรรม · จะถูกถ้าชายอายุ 36 ปีที่เป็น von Hippel-Lindau (เคยผ่าตัด cerebellar hemangioblastoma) เพิ่งวินิจฉัย clear cell RCC ซึ่งใน VHL มักเกิดเฉลี่ยราวอายุ 40 ปี",
  "D":"RCC ดื้อต่อเคมีบำบัดแบบ cytotoxic (ชีทหน้า 4 ก็ว่าส่วนใหญ่ไม่ได้ผล) โรคแพร่กระจายใช้ immune checkpoint inhibitor ± TKI · จะถูกถ้าชายอายุ 25 ปีเพิ่งวินิจฉัย metastatic nonseminomatous germ cell tumor ของอัณฑะ ซึ่ง BEP เป็นหลักของการรักษาให้หาย"
 },
 trap="จำคำว่า 'most' บนสไลด์สลับเป็น most common และจำ classic triad จากตำราเก่า/ชีทว่าพบบ่อย — สไลด์เขียน <b>most lethal</b> และแนวโน้มคือ<b>incidental small tumor</b> ซึ่งผ่าตัดหายขาดได้",
 summary=[
  "RCC เฉพาะที่ <b>ผ่าตัดเอาออกหมด → โอกาสหายขาดสูง</b> (5-yr survival ~90%) · แพร่กระจาย &lt;20%",
  "<b>2–3% ของมะเร็งผู้ใหญ่</b> · อายุ 60–70 ปี · ชาย &gt; หญิง",
  "<b>Most lethal</b> ของมะเร็ง urologic ที่พบบ่อย (ไม่ใช่ most common — prostate พบบ่อยสุด)",
  "แนวโน้ม: incidental small tumor เพิ่มขึ้น (มากกว่าครึ่งพบโดยบังเอิญ) · triad พบ ~6–10% = too-late triad",
  "ดื้อเคมีบำบัด/รังสี → metastatic ใช้ IO ± TKI ร่วม cytoreductive nephrectomy ในรายเลือก",
  "สไลด์หน้า 18: <b>Most lethal of the common urologic cancers · Typical : sixth and seventh decade of live</b>"
 ],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงกับโน้ตบนสไลด์หน้า 18 และ EAU 2025 ที่ผ่าตัดเป็นการรักษาเดียวที่หายขาดใน localized RCC · ชีทฉบับเก่าขัดปัจจุบัน: ชีทหน้า 3 ว่า triad พบ 67% (จริงราว 6–10%) และชีทหน้า 4 ให้ฮอร์โมน BCG interferon ในโรคแพร่กระจาย ซึ่ง NCCN Kidney Cancer 2026 ใช้ immune checkpoint inhibitor ± TKI แทน",
 mnemonic="<b>'RCC: เจอเล็ก ตัดหมด หาย — เจอ triad สายไป'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; NCCN Clinical Practice Guidelines: Kidney Cancer (2026); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
  "ชายอายุ 55 ปีก้อนไต 7.5 cm อยู่ในไต ไม่มี met → radical nephrectomy เป็นการรักษาเพื่อหายขาด ตามด้วยพิจารณา adjuvant pembrolizumab ถ้าความเสี่ยงกลับเป็นซ้ำสูง",
  "หญิงอายุ 60 ปีมาด้วยปวดกระดูกและไอเป็นเลือด พบก้อนไตและก้อนในปอดหลายก้อน → metastatic RCC ใช้ IO-based combination",
  "ชายอายุ 50 ปีเพิ่งวินิจฉัย RCC ถามว่าฉายรังสีที่ไตแทนผ่าตัดได้ไหม → RCC ตอบสนองรังสีแบบธรรมดาไม่ดี ผ่าตัดยังเป็นหลัก (รังสีใช้บรรเทา met กระดูก)"
 ])

save(Q, OUT)

# ---------- ตัดความยาว 8 ธ.ค. (ผู้ใช้สั่ง: ยาวเท่า Gen Sx / 78 / L28 ไม่เกิน — เนื้อหา/คำตอบเดิม) ----------
Q["21"]["interp"]="หญิงวัยกลางคน ก้อนไต 2 cm บน US <b>สว่างเท่าไขมันใน renal sinus</b> มีเงาด้านหลัง ไม่มีอาการ → ถามรอยโรคที่เข้ากับ echo นี้ · ต้องรู้ว่า echo สว่างจ้ามาจาก<b>ไขมันในก้อน</b> และแต่ละรอยโรคมี echo อย่างไร"
Q["21"]["opinion"]="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ก้อนสว่างเท่า sinus fat มีเงา ในหญิงไม่มีอาการ ตรงกับ AML ตามสไลด์หน้า 14 (USG hyperechoic) · สไลด์ไม่ได้บอกว่า hyperechoic ไม่จำเพาะ — ACR 2020 และ EAU 2025 ให้ยืนยันไขมันด้วย CT/MRI ก่อน เพราะ RCC เล็กก็สว่างได้"
Q["21"]["wrong"]["A"]="Simple cyst เป็น <b>anechoic</b> (ดำ) ผนังบาง มี posterior acoustic enhancement ตรงข้ามกับก้อนสว่างจ้ามีเงา · จะถูกถ้าหญิง 55 ปีมีก้อนไตกลมดำสนิทบน US ผนังบาง ด้านหลังก้อนสว่างกว่าเนื้อไตรอบ ๆ"
Q["21"]["wrong"]["B"]="Renal abscess เป็นก้อน hypoechoic ถึง complex ผนังหนาไม่เรียบ มี debris/แก๊ส ผู้ป่วยมีไข้ ปวดสีข้าง · จะถูกถ้าหญิงเบาหวานไข้สูงหนาวสั่น ปวดสีข้าง US พบก้อนไต hypoechoic ผนังหนา มี debris ข้างใน"
Q["21"]["wrong"]["C"]="Urothelial carcinoma ของ renal pelvis อยู่ใน renal sinus ทำให้ central echo แยก ก้อน hypoechoic กว่าไขมัน มาด้วย gross hematuria · จะถูกถ้าชาย 68 ปีสูบบุหรี่ ปัสสาวะเป็นเลือดไม่ปวด US พบก้อนทึบใน renal sinus แยก central echo"
Q["21"]["wrong"]["D"]="Renal lymphoma เป็นเนื้อเซลล์แน่นไม่มีไขมัน จึง <b>hypoechoic มาก</b> มักหลายก้อนสองข้างร่วมต่อมน้ำเหลืองโต · จะถูกถ้าผู้ป่วย DLBCL มีก้อนไตหลายก้อนสองข้าง hypoechoic มาก ร่วมกับต่อมน้ำเหลือง retroperitoneum โต"
Q["22"]["opinion"]="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — −40 HU มาจากไขมันเท่านั้น ตรงสไลด์หน้า 14 (area -20 HU or lower) และชีทหน้า 4 · EAU 2025 เพิ่มว่า fat-poor AML ไม่เห็นไขมันบน CT ต้อง biopsy · ชีทเขียน 'harmatoma' (ที่ถูกคือ hamartoma) ขณะที่ WHO 2022 จัด AML เป็น PEComa"
Q["22"]["wrong"]["A"]="Smooth muscle คือส่วน 'myo' ของ AML จริง แต่มี HU บวกและ enhance ไม่ทำให้เกิด −40 HU · จะถูกถ้า CT พบ fat-poor AML ทึบกว่าเนื้อไตก่อนฉีดสี enhance สม่ำเสมอ ถามว่าความทึบนั้นมาจากองค์ประกอบใด"
Q["22"]["wrong"]["C"]="เส้นเลือดผนังหนาผิดรูปคือส่วน 'angio' ของ AML ที่ทำให้เกิด aneurysm และเลือดออก แต่ HU บวก · ไม่มีสถานการณ์ใดที่เส้นเลือดในก้อนเป็นความทึบที่บ่ง AML เพราะเลือดและผนังหลอดเลือดมี HU บวกเสมอ (aneurysm ≥5 mm ใช้ทำนายเลือดออก)"
Q["22"]["wrong"]["E"]="เลือดออกใหม่ในก้อนราว +50 ถึง +80 HU ไม่ติดลบ · ไม่มีสถานการณ์ใดที่เลือดออกในก้อนเป็นความทึบที่บ่ง AML เพราะ RCC ก็เลือดออกได้ และเลือดยังบดบังไขมันจนต้องตรวจซ้ำเมื่อเลือดสลาย"
Q["23"]["opinion"]="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 14 ใช้ fat component เป็นเกณฑ์ และ EAU 2025 กับ ACR 2020 ให้ CT ไม่ฉีดสีหรือ MRI หาไขมันเป็นวิธีแยกโดยไม่เจาะ · สไลด์ใช้ -20 HU หลายสถาบันใช้ −10 HU หลักเดียวกัน · สไลด์ไม่พูดถึง fat-poor AML ซึ่งเป็นข้อยกเว้นสำคัญ"
Q["23"]["wrong"]["A"]="Enhancement แรงช่วง arterial พบใน clear cell RCC แต่ AML ก็ enhance แรงได้ · ไม่มีสถานการณ์ใดที่รูปแบบ enhancement อย่างเดียวแยก AML จาก RCC ได้ เพราะ fat-poor AML กับ clear cell RCC ทับซ้อนกันจนแนวทางยังให้ biopsy"
Q["24"]["opinion"]="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 15 ใช้ 4-cm cut point และลายมือ &lt;4 cm → f/u ตรงกับ EAU 2025 ที่ให้ active surveillance เป็นหลัก · จุดต่าง: EAU 2025 ไม่ใช้ 4 cm เป็นเกณฑ์เดี่ยว แต่ดูอาการ การโต และหญิงวัยเจริญพันธุ์ร่วม · คำตอบข้อนี้ไม่เปลี่ยน"
Q["24"]["wrong"]["A"]="Partial nephrectomy ใช้กับ AML ที่มีอาการ โตเร็ว หรือแยกจาก RCC ไม่ได้ — ก้อน 2.5 cm ที่วินิจฉัยแน่แล้วเป็นการผ่าตัดเกินจำเป็น · จะถูกถ้าหญิง 48 ปีก้อนไต 3 cm ไม่มีไขมันบน CT แยกจาก RCC ไม่ได้ และพร้อมผ่าตัด"
Q["24"]["wrong"]["B"]="Selective angioembolization เป็นทางเลือกแรกเมื่อ AML เลือดออก หรือก้อนใหญ่มีอาการ — ก้อนเล็กไม่มีอาการไม่ต้องทำ · จะถูกถ้าหญิง 40 ปี AML 8 cm ปวดสีข้างเฉียบพลัน CT พบ hematoma รอบไตและ contrast รั่วจากก้อน"
Q["24"]["wrong"]["D"]="Radical nephrectomy เหมาะเฉพาะ AML ที่แทนที่เนื้อไตเกือบทั้งหมด หรือเลือดออกที่คุมด้วยวิธีอื่นไม่ได้ (ลายมือ \"ก้อนใหญ่มาก\") · จะถูกถ้าหญิงมี AML 20 cm แทนที่ไตซ้ายเกือบทั้งข้าง ไตซ้ายทำงานไม่ถึง 10% และปวดเรื้อรัง"
Q["24"]["wrong"]["E"]="Everolimus (mTOR inhibitor) ใช้ใน AML ของ tuberous sclerosis complex ที่มีหลายก้อนสองข้าง ไม่ใช่ sporadic ก้อนเดียวเล็ก · จะถูกถ้าผู้ป่วย TSC อายุ 22 ปีมี AML หลายก้อนในไตสองข้าง ใหญ่สุด 4 cm และโตขึ้นในหนึ่งปี"
Q["25"]["opinion"]="เห็นด้วยกับคำตอบ C ความมั่นใจปานกลาง-สูง — ก้อน 6 cm มีอาการต้องรักษา และ embolization เป็นวิธีเก็บไตที่สไลด์หน้า 15 ระบุ · EAU 2025 ให้ SAE, partial nephrectomy และ thermal ablation เป็นทางเลือกโดยไม่จัดลำดับ · ข้อจำกัด: SAE ต้องทำซ้ำบ่อยกว่าการผ่าตัด"
Q["25"]["wrong"]["A"]="Surveillance เหมาะกับ AML ไม่มีอาการ โดยเฉพาะ &lt;4 cm — ก้อน 6 cm ปวดซ้ำบ่งว่ามีเลือดออกเล็ก ๆ เสี่ยงเลือดออกใหญ่ · จะถูกถ้าหญิง 55 ปี AML 2 cm พบโดยบังเอิญ ไม่มีอาการ ไม่มี aneurysm ในก้อน"
Q["25"]["wrong"]["B"]="Radical nephrectomy เสียไตทั้งข้างเพื่อเนื้องอก benign ที่ยังเก็บไตได้ — ใช้เมื่อก้อนแทนที่ไตเกือบทั้งหมด (ลายมือ \"ก้อนใหญ่มาก\") · จะถูกถ้าหญิงมี AML 22 cm กินไตขวาเกือบทั้งข้าง เนื้อไตที่เหลือทำงานไม่ถึง 10% และปวดเรื้อรัง"
Q["25"]["wrong"]["D"]="Everolimus ลดขนาด AML ได้ราวครึ่งหนึ่งใน tuberous sclerosis แต่โตกลับเมื่อหยุดยา ไม่ใช่มาตรฐานของ sporadic AML ก้อนเดียว · จะถูกถ้าผู้ป่วย TSC อายุ 25 ปี AML หลายก้อนสองข้าง ใหญ่สุด 6 cm โตต่อเนื่อง ผ่าตัดเก็บไตไม่ได้"
Q["25"]["wrong"]["E"]="Biopsy ใช้เมื่อก้อนไตไม่มีไขมันแยกจาก RCC ไม่ได้ — AML ที่เห็นไขมันชัดวินิจฉัยได้แล้ว เจาะไม่เปลี่ยนการรักษา · จะถูกถ้าหญิง 50 ปีก้อนไต 3 cm ไม่มีไขมันบน CT สงสัย fat-poor AML และอยากเลี่ยงผ่าตัดถ้า benign"
Q["26"]["interp"]="AML 7 cm ปวดสีข้างเฉียบพลัน + ก้อน + ช็อก (Lenk's triad) ตอบสนองต่อ resuscitation บางส่วน CT มี <b>active extravasation</b> → ถามขั้นต่อไป · หลัก: หยุดเลือดแบบเก็บไตใน responder"
Q["26"]["opinion"]="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — EAU 2025 และ AUA Urotrauma ให้ selective angioembolization เป็นวิธีแรกของเลือดออกจากไตใน responder · สไลด์หน้า 15 ระบุ Angioembolization ส่วนลายมือ 'ส่วนใหญ่หยุดเองได้' ใช้กับเลือดออกเล็ก ไม่ใช่รายช็อกที่ contrast รั่ว"
Q["26"]["variants"]=["ตั้งครรภ์ 28 สัปดาห์ AML 6 cm ปวดเฉียบพลัน Hb ลด → ประเมินด้วย US/MRI แล้ว embolize ร่วมทีมสูติ", "Wunderlich syndrome ไม่เคยรู้ว่ามีก้อน CT มีแต่ hematoma → embolize แล้ว CT/MRI ซ้ำหลังเลือดสลายเพื่อหา RCC", "TSC มี AML สองข้าง ข้างหนึ่งแตก → superselective embolization เก็บเนื้อไต แล้วให้ everolimus คุมก้อนที่เหลือ"]
Q["26"]["wrong"]["A"]="Radical nephrectomy ฉุกเฉินหยุดเลือดได้แน่แต่เสียไตทั้งข้าง — ใช้เมื่อช็อกไม่ตอบสนองต่อการให้เลือดหรือไม่มี interventional radiology · จะถูกถ้าหญิง AML แตก ความดันยัง 70/40 mm Hg หลังให้เลือด 6 ยูนิต และไม่มีห้อง angiography"
Q["26"]["wrong"]["B"]="Bed rest ติดตาม Hb อาศัย tamponade ใช้กับเลือดออกเล็กที่หยุดแล้ว — ราย&#8203;นี้ช็อกและ contrast รั่วต่อเนื่อง · จะถูกถ้าหญิง AML 4.5 cm ปวดสีข้าง สัญญาณชีพปกติ Hb คงที่ CT มี hematoma ใต้ capsule เล็กไม่มี contrast รั่ว"
Q["27"]["opinion"]="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 16 เขียนว่า Pathologic diagnosis และ EAU 2025 ยืนยันว่า imaging แยก oncocytoma จาก RCC ไม่ได้ · biopsy ปลอดภัย seeding น้อยมาก แต่แม่นยำต่ำกว่าใน oncocytic tumor · สะกด chromophabe ที่ถูกคือ chromophobe"
Q["27"]["wrong"]["A"]="CT หลายเฟสใช้พิสูจน์ว่าก้อน enhance หรือไม่ ซึ่งก้อนนี้ enhance แน่แล้ว และ CT ไม่แยก oncocytoma กับ RCC · จะถูกถ้ารอยโรคไต 2 cm ทึบ 75 HU บน CT ฉีดสีเฟสเดียว แล้ว CT หลายเฟสพบว่าไม่ enhance ยืนยัน hyperdense cyst"
Q["27"]["wrong"]["B"]="MRI fat-suppressed ยืนยันไขมันใน AML ที่ CT ก้ำกึ่ง แต่ไม่มีลักษณะจำเพาะต่อ oncocytoma · จะถูกถ้าก้อนไต 1 cm ที่ CT วัดไขมันไม่ชัดเพราะ partial volume และ MRI พบสัญญาณไขมันหายเมื่อ fat suppression"
Q["27"]["wrong"]["D"]="Angiography เห็น spoke-wheel ใน oncocytoma บางรายแต่ไม่จำเพาะ ปัจจุบันใช้กับความผิดปกติของเส้นเลือดไต · จะถูกถ้าปัสสาวะเป็นเลือดสดหลังเจาะชิ้นเนื้อไต 1 สัปดาห์ Doppler สงสัย arteriovenous fistula ต้องการยืนยันและ embolize"
Q["27"]["wrong"]["E"]="Sestamibi SPECT: oncocytoma/hybrid oncocytic tumor มักจับสาร RCC ส่วนใหญ่ไม่จับ แต่ chromophobe บางรายจับ จึงเป็นแค่เครื่องมือเสริม · ไม่มีสถานการณ์ใดที่ sestamibi ยืนยันชนิดก้อนไตได้เด็ดขาด เพราะผลบวกเกิดได้ทั้ง benign และมะเร็ง"
Q["28"]["opinion"]="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ตรงสไลด์หน้า 16 และ EAU 2025 ว่าไม่มี imaging ใดแยก oncocytoma จาก RCC ได้ · สไลด์ไม่ได้พูดถึง: EAU 2025/AUA 2021 แนะนำ biopsy ก่อน surveillance หรือ ablation และยอมรับ surveillance ใน oncocytoma ที่ biopsy ยืนยัน"
Q["28"]["wrong"]["A"]="Central scar พบบ่อยใน oncocytoma แต่ไม่จำเพาะ พบใน chromophobe และ clear cell RCC ที่ necrosis ตรงกลางได้ · ไม่มีสถานการณ์ใดที่ scar บนภาพยืนยัน oncocytoma และตัดมะเร็งได้ เพราะ scar ไม่ได้บอกชนิดเซลล์"
Q["28"]["wrong"]["C"]="Oncocytic cell (cytoplasm ชมพูเป็นแกรนูล) พบได้ทั้ง oncocytoma, eosinophilic chromophobe RCC และ hybrid tumor ต้องใช้ IHC (เช่น CK7 กระจายทั่วใน chromophobe) · ไม่มีสถานการณ์ใดที่ลักษณะ oncocytic cell อย่างเดียวตัด chromophobe ได้"
Q["28"]["wrong"]["D"]="ก้อนไม่มีไขมันอาจเป็น benign ได้ เช่น oncocytoma, fat-poor AML, metanephric adenoma — แค่ตัด AML คลาสสิกออก · ไม่มีสถานการณ์ใดที่การไม่มีไขมันพิสูจน์ว่าเป็นมะเร็ง เพราะต้องใช้พยาธิวิทยา"
Q["28"]["wrong"]["E"]="Oncocytoma โตระหว่างติดตามได้ใกล้เคียง small RCC (ราว 1–3 mm/ปี) การโตเป็นเหตุทบทวนการรักษาแต่ไม่ยืนยันมะเร็ง · ไม่มีสถานการณ์ใดที่การโตอย่างเดียวยืนยัน RCC เพราะเนื้องอก benign ก็โตได้และต้องใช้ชิ้นเนื้อ"
Q["29"]["opinion"]="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 18 เขียนว่า adenocarcinoma derived from renal tubular epithelial cells ตรง WHO 2022 · ชีทหน้า 2 ใช้ hypernephroma/clear cell carcinoma เป็นชื่อรวม แต่ WHO 2022 ให้ clear cell เป็นชนิดย่อย และเลิกใช้ hypernephroma"
Q["29"]["wrong"]["B"]="Urothelium ของ renal pelvis เป็นต้นกำเนิดของ upper tract urothelial carcinoma ไม่ใช่ก้อนใน cortex · จะถูกถ้าชาย 70 ปีสูบบุหรี่ hematuria CT urography พบ filling defect ใน renal pelvis ผ่าตัดได้ high-grade urothelial carcinoma"
Q["29"]["wrong"]["C"]="Nephrogenic blastema เป็นเซลล์ตัวอ่อนของไตที่ค้างอยู่ ต้นกำเนิดของ Wilms tumor ในเด็ก (triphasic: blastema, epithelium, stroma) · จะถูกถ้าเด็ก 3 ปีก้อนท้องใหญ่คลำได้ข้างเดียว ผ่าตัดแล้วพยาธิเป็น triphasic nephroblastoma"
Q["29"]["wrong"]["D"]="Juxtaglomerular cell เป็นต้นกำเนิดของ reninoma ก้อนไตเล็ก benign หลั่ง renin ทำให้ความดันสูงรุนแรงและ hypokalemia ในคนอายุน้อย · จะถูกถ้าหญิง 22 ปีความดันสูงรุนแรง K ต่ำ renin สูง พบก้อนไต 2 cm ผ่าตัดแล้วความดันปกติ"
Q["29"]["wrong"]["E"]="Perivascular epithelioid cell (PEC) เป็นต้นกำเนิดของ AML ซึ่ง WHO จัดในกลุ่ม PEComa (ย้อม HMB-45/melan-A ได้) · จะถูกถ้าหญิง 45 ปีก้อนไตมีไขมัน −60 HU ผ่าตัดพบไขมัน กล้ามเนื้อเรียบ เส้นเลือดผนังหนา HMB-45 บวก"
Q["30"]["opinion"]="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงโน้ตสไลด์หน้า 18 และ EAU 2025 ที่ผ่าตัดเป็นทางเดียวที่หายขาดใน localized RCC · ชีทเก่าขัดปัจจุบัน: ชีทหน้า 3 ว่า triad พบ 67% (จริง 6–10%) และชีทหน้า 4 ให้ฮอร์โมน BCG interferon ซึ่ง NCCN 2026 ใช้ IO ± TKI แทน"
Q["30"]["wrong"]["A"]="มะเร็งทางเดินปัสสาวะที่พบบ่อยสุดคือ prostate ตามด้วย bladder — RCC พบน้อยกว่าแต่ร้ายแรงสุด (most lethal) · จะถูกถ้าชาย 70 ปีเพิ่งวินิจฉัย prostate adenocarcinoma จาก PSA สูงและ biopsy ถามข้อความเดียวกันเกี่ยวกับมะเร็งของตน"
Q["30"]["wrong"]["B"]="Classic triad (ปวดสีข้าง ปัสสาวะเป็นเลือด คลำก้อนได้) พบเพียงราว 6–10% และมักหมายถึงโรคลุกลาม (too-late triad) ส่วนใหญ่ไม่มีอาการ · ไม่มีสถานการณ์ใดที่ผู้ป่วย RCC ส่วนใหญ่มาด้วย triad ครบ แม้ในยุคก่อน CT"
Q["30"]["wrong"]["C"]="RCC ทั่วไปพบมากในทศวรรษที่ 6–7 — ทศวรรษที่ 4 เป็นช่วงของ RCC ทางพันธุกรรม · จะถูกถ้าชาย 36 ปีเป็น von Hippel-Lindau (เคยผ่าตัด cerebellar hemangioblastoma) เพิ่งวินิจฉัย clear cell RCC ซึ่งใน VHL มักเกิดราวอายุ 40 ปี"
Q["30"]["wrong"]["D"]="RCC ดื้อต่อเคมีบำบัด cytotoxic (ชีทหน้า 4 ก็ว่าส่วนใหญ่ไม่ได้ผล) โรคแพร่กระจายใช้ checkpoint inhibitor ± TKI · จะถูกถ้าชาย 25 ปีเพิ่งวินิจฉัย metastatic nonseminomatous germ cell tumor ของอัณฑะ ซึ่ง BEP เป็นหลักของการรักษาให้หาย"
save(Q, OUT)
