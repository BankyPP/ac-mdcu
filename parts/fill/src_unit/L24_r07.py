import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r07.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 61, [33],
 stem="An 82-year-old man with ischemic cardiomyopathy, an ejection fraction of 25%, and recurrent admissions for heart failure is found to have a 2.5-cm enhancing exophytic mass at the lower pole of the left kidney, well away from the renal sinus and collecting system. Biopsy shows clear cell renal cell carcinoma, and there is no metastasis. Anesthesia assessment considers him unfit for major surgery, and after counseling he prefers active treatment over observation. Which is the most appropriate management?",
 opts=["Open radical nephrectomy","Robotic partial nephrectomy","Active surveillance with serial imaging","First-line sunitinib therapy","Percutaneous cryoablation"],
 interp="ชาย 82 ปี หัวใจล้มเหลว EF 25% ไม่ fit ผ่าตัดใหญ่ ก้อน RCC 2.5 cm exophytic ห่าง collecting system ยังไม่กระจาย และผู้ป่วยเลือกรักษา → ถามทางรักษาเฉพาะที่ที่ไม่ต้องผ่าตัด ต้องใช้เกณฑ์ thermal ablation (unfit · ≤3 cm · ไม่ใกล้ collecting system)",
 why="Small renal mass ระยะ <b>cT1a</b> (≤4 cm) มาตรฐานคือ <b>partial nephrectomy</b> แต่ราย&#8203;นี้ EF 25% และหัวใจล้มเหลวกำเริบบ่อย การดมยาสลบและผ่าตัดใหญ่เสี่ยงเกินประโยชน์ · ทางเลือกที่ทำลายก้อนได้โดยไม่เปิดแผลคือ <b>thermal ablation</b> แบบ percutaneous ใต้ CT/US — <b>cryoablation</b> (แช่แข็งรอบก้อนเป็น ice ball) หรือ <b>RFA/microwave</b> (ความร้อน) มักทำได้ด้วย sedation นอนโรงพยาบาลสั้น · ได้ผลดีเมื่อก้อน <b>≤3 cm</b> (AUA 2021 ให้เป็นทางเลือกของก้อน &lt;3 cm) ตำแหน่ง <b>exophytic</b> และ<b>ห่าง collecting system/hilum</b> เพราะความร้อน/เย็นทำลาย urothelium จนเกิด urine leak หรือ stricture และหลอดเลือดใหญ่ใกล้ก้อนพาความร้อนออก (heat-sink) ทำให้ไม่ไหม้หมด · EAU 2025 ให้ <b>biopsy ก่อนหรือขณะ ablation</b> เสมอ · local recurrence สูงกว่าผ่าตัดเล็กน้อยแต่ทำซ้ำได้ และ cancer-specific survival ใกล้เคียงกัน · AS ก็เหมาะกับผู้สูงอายุ comorbid สูง แต่ผู้ป่วยในโจทย์เลือกรักษาหลังได้รับคำปรึกษา · สไลด์หน้า 33 ลายมือท้าย Thermal ablative therapy <b>\"ถ้า [สัญลักษณ์รูปคน] ไม่ fit พอ Sx , ก้อน ≤ 3 cm, ไม่ใกล้ collecting system\"</b>",
 wrong={
  "A":"Open radical nephrectomy เอาไตทั้งข้างพร้อม Gerota's fascia เป็น gold standard ของก้อนใหญ่ — ก้อน 2.5 cm ไม่ต้องเสียไตทั้งข้าง เพิ่มความเสี่ยงไตวาย และแผลเปิดใหญ่เสี่ยงที่สุดในหัวใจ EF 25% · จะถูกถ้าชาย 60 ปีแข็งแรง มีก้อน RCC 11 cm กินกลางไตถึง hilum ยังไม่กระจาย ไตอีกข้างปกติ",
  "B":"Robotic partial nephrectomy คือมาตรฐานของ cT1a ในผู้ที่ผ่าตัดได้ ถนอมเนื้อไตและผลมะเร็งดีที่สุด แต่ต้องดมยาสลบ ใช้ pneumoperitoneum และหนีบ hilum ซึ่งเสี่ยงสูงในหัวใจล้มเหลวรุนแรง · จะถูกถ้าชาย 55 ปีไม่มีโรคร่วม พบก้อน RCC 2.5 cm exophytic ที่ขั้วล่างไตซ้าย ในศูนย์ที่ชำนาญ robotic surgery",
  "C":"Active surveillance เหมาะกับ small renal mass ในผู้สูงอายุ comorbid สูงเพราะก้อนโตช้า (~2–3 mm/ปี) และสมเหตุสมผลจริงทางการแพทย์ แต่ผู้ป่วยในโจทย์เลือกรักษาหลังได้รับคำปรึกษา และ ablation ทำได้เสี่ยงต่ำ · จะถูกถ้าชาย 82 ปี EF 25% มีก้อน 2.5 cm เท่ากัน แต่หลังให้คำปรึกษาเลือกเฝ้าติดตามด้วย imaging เป็นระยะ",
  "D":"Sunitinib เป็น TKI สำหรับ metastatic RCC (ปัจจุบันใช้เป็นยาเดี่ยวเมื่อให้ IO ไม่ได้) ไม่มีบทบาทกับก้อนเฉพาะที่ที่ยังไม่กระจาย และผลข้างเคียงความดันสูง/หัวใจล้มเหลวอันตรายใน EF ต่ำ · จะถูกถ้าชาย 70 ปีที่ได้รับปลูกถ่ายตับ มี clear cell RCC กระจายไปปอดหลายตำแหน่ง และใช้ immune checkpoint inhibitor ไม่ได้"},
 trap="เห็น 'RCC ผ่าตัดได้ = cure' แล้วเลือก partial/radical โดยไม่ดู fitness หรือเห็นผู้สูงอายุ comorbid แล้วเลือก AS ทันทีโดยไม่อ่านว่าผู้ป่วยเลือกรักษา — ตัวแยก: unfit + ก้อน ≤3 cm exophytic ห่าง collecting system + ต้องการรักษา = thermal ablation",
 summary=["Unfit ผ่าตัด + ก้อน ≤3 cm + ไม่ใกล้ collecting system → thermal ablation (cryo/RFA/microwave) แบบ percutaneous",
  "ผู้ป่วยผ่าตัดได้ ก้อน &lt;4 cm → partial nephrectomy = มาตรฐาน (ลายมือ: โอกาสไตวาย ↓)",
  "ก้อนที่เหมาะ ablate: exophytic · ห่าง hilum/ureter · ติดลำไส้แยกได้ด้วย hydrodissection",
  "Biopsy ก่อนหรือขณะ ablation (EAU 2025) — ยืนยันชนิด เป็นฐานติดตาม",
  "ผล: local recurrence สูงกว่าผ่าตัดเล็กน้อยแต่ ablate ซ้ำได้ · CSS ใกล้เคียง · ติดตาม CT/MRI ดู enhancement ใน ablation zone",
  "AS เป็นทางเลือกเท่าเทียมในผู้สูงอายุ comorbid สูง — ตัดสินด้วย shared decision"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ครบทุกเงื่อนไขในลายมือสไลด์หน้า 33 (ไม่ fit ผ่าตัด, ก้อน ≤3 cm, ไม่ใกล้ collecting system) และโจทย์ระบุว่าผู้ป่วยเลือกรักษาจึงตัด AS ออก · EAU Guidelines 2025 และ AUA Renal Mass Guideline 2021 ให้ thermal ablation เป็นทางเลือกของ cT1a ในผู้สูงอายุ/comorbid สูง และแนะนำ biopsy ก่อนทำ · สไลด์ระบุเพียง cryosurgery และ RFA ปัจจุบันมี microwave ablation เพิ่ม ส่วนเกณฑ์ 3 cm ในลายมือสอดคล้องกับ AUA ไม่ขัดกัน",
 mnemonic="<b>'แก่ อ่อนแอ ก้อนเล็กริมไต → จี้ทำลาย ไม่ต้องผ่า'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; AUA Guideline: Renal Mass and Localized Renal Cancer — Evaluation, Management, and Follow-up (2021); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ชายสูงอายุ unfit มีก้อน RCC 2 cm อยู่ติด renal hilum → ablation เสี่ยงทำลาย collecting system และ heat-sink ทำให้ไหม้ไม่หมด ควรเลือก AS มากกว่า",
  "หลัง cryoablation 6 เดือน CT พบ nodular enhancement ที่ขอบ ablation zone → residual/recurrent tumor ทำ ablation ซ้ำได้",
  "ก้อน RCC 2.5 cm ด้านหน้าไตติด colon ในผู้ป่วย unfit → ฉีดน้ำแยกลำไส้ออก (hydrodissection) ก่อน ablation",
  "ผู้ป่วย unfit มีก้อน 6 cm → เกินขนาดที่ ablation ได้ผลดี local recurrence สูง พิจารณา AS หรือทางเลือกอื่นแทน"])

mk(Q, 62, [33, 's4'],
 stem="A 56-year-old man with a solitary kidney has a 4.5-cm enhancing renal mass. What is the preferred operation?",
 opts=["Radical nephrectomy followed by dialysis","Radical nephrectomy with adrenalectomy and lymphadenectomy","Partial nephrectomy","Simple nephrectomy","Nephroureterectomy with bladder cuff"],
 interp="ชาย 56 ปีมีไตข้างเดียว พบก้อนไต enhance 4.5 cm (cT1b, ถือเป็น RCC) → ถามการผ่าตัดที่เหมาะ ต้องใช้หลัก imperative indication ของ nephron-sparing surgery: ไตข้างเดียว/ก้อนสองข้าง ต้องเก็บเนื้อไตไว้",
 why="<b>Imperative (absolute) indication</b> ของ nephron-sparing surgery คือสถานการณ์ที่ radical nephrectomy จะทำให้<b>ต้องฟอกไตทันที</b>: <b>ไตข้างเดียว</b> (anatomical แต่กำเนิด/เคยตัด หรือ functional เพราะอีกข้างไม่ทำงาน) และ<b>ก้อนสองข้าง</b> (synchronous bilateral, VHL) · <b>relative</b> = ไตอีกข้างมีโรคที่อาจเสื่อม (DM, HT, นิ่ว, hereditary RCC) · <b>elective</b> = ไตอีกข้างปกติ · ก้อน 4.5 cm = <b>cT1b</b> ซึ่งแม้ในคนไตปกติสองข้าง EAU 2025 ก็ให้ทำ partial ถ้าเทคนิคทำได้ ในไตข้างเดียวยิ่งต้องพยายาม partial แม้ก้อนใหญ่หรือซับซ้อนกว่านี้ · ผลมะเร็งของ <b>partial ≈ radical ใน T1</b> ขอบตัดบางก็พอ ข้อแลกคือเลือดออก/urine leak มากขึ้นเล็กน้อย และหลังผ่าตัดเสี่ยง CKD จาก nephron ที่เหลือน้อย ต้องติดตาม creatinine และ proteinuria · ถ้าผ่าตัดไม่ได้และก้อนเล็ก thermal ablation เป็นทางเลือก nephron-sparing อีกทาง · ชีทหน้า 4 <b>\"ถ้ามีมะเร็งทั้งสองข้าง หรือไตเสียไป 1 ข้างไม่สามารถจะตัดไตที่เป็นมะเร็งออกทั้งข้างได้ อาจต้องใช้ nephron sparing surgery\"</b>",
 wrong={
  "A":"Radical nephrectomy ในไตข้างเดียวทำให้ anephric ต้อง<b>ฟอกไตตลอดชีวิต</b> อัตรารอดและคุณภาพชีวิตแย่ลง ทั้งที่ partial ให้ผลมะเร็งเทียบเท่าใน cT1 · จะถูกถ้าชายไตข้างเดียวมีก้อน RCC 14 cm แทนที่เนื้อไตเกือบทั้งหมด ลามเข้า renal vein และไม่มีเนื้อไตเหลือพอให้ทำ partial",
  "B":"Radical nephrectomy เต็มรูปแบบพร้อมเอา adrenal และ LN ออก ใช้เมื่อก้อนใหญ่ขั้วบนลุก adrenal หรือมี LN โตจากภาพ — ในไตข้างเดียวทำให้ anephric และก้อน 4.5 cm ที่ไม่มี LN โตไม่ต้องเอา adrenal · จะถูกถ้าชายมีไตอีกข้างปกติ พบก้อน 10 cm ขั้วบนไตซ้ายลุกเข้า adrenal และมี hilar LN โต ไม่มี metastasis",
  "D":"Simple nephrectomy ตัดเฉพาะไตไม่เอา Gerota's fascia ใช้กับไตที่ไม่ทำงานจากโรคไม่ร้าย ไม่ใช่การผ่าตัดมะเร็ง และยังเอาไตข้างเดียวที่เหลือออก · จะถูกถ้าหญิง 50 ปีมีไตขวาไม่ทำงาน (split function 3%) จาก staghorn stone ติดเชื้อซ้ำ ไตซ้ายปกติ",
  "E":"Nephroureterectomy with bladder cuff เป็นมาตรฐานของ upper tract urothelial carcinoma (เนื้องอกเยื่อบุ pelvis/ureter) ไม่ใช่ก้อนเนื้อไต และในไตข้างเดียวก็ทำให้ฟอกไต (UTUC ไตข้างเดียวก็พยายาม kidney-sparing) · จะถูกถ้าชาย 68 ปีไตสองข้างปกติ มี high-grade urothelial carcinoma 3 cm ใน renal pelvis จาก ureteroscopic biopsy"},
 trap="ก้อน 4.5 cm เกิน 4 cm จึงนึกว่าต้อง radical ตามประโยค 'partial = มาตรฐานก้อน &lt;4 cm' — ขนาดนั้นเป็นเกณฑ์ของคนไตปกติสองข้าง เมื่อเหลือไตข้างเดียว เป้าหมายแรกคือไม่ให้ต้องฟอกไต จึงพยายาม partial ทุกขนาดที่เทคนิคทำได้",
 summary=["ไตข้างเดียว/ก้อนสองข้าง = imperative indication → nephron-sparing (partial nephrectomy) แม้ก้อน &gt;4 cm",
  "Relative: ไตอีกข้างเสี่ยงเสื่อม (DM, HT, นิ่ว, hereditary RCC) · Elective: ไตอีกข้างปกติ",
  "cT1a ≤4 cm → partial = มาตรฐาน · cT1b 4–7 cm → partial ถ้าทำได้ทางเทคนิค (EAU 2025)",
  "ผลมะเร็ง partial ≈ radical ใน T1 · แลกกับเลือดออก/urine leak มากขึ้นเล็กน้อย",
  "Radical ในไตข้างเดียว = anephric → ฟอกไต และต้องรอปลอดมะเร็งก่อนปลูกถ่าย",
  "ผ่าตัดไม่ได้ + ก้อนเล็ก → thermal ablation เป็นทางเลือก nephron-sparing"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 4 ระบุชัดว่ามะเร็งสองข้างหรือไตเสียไปหนึ่งข้างให้ใช้ nephron sparing surgery และสไลด์หน้า 33 ให้ partial nephrectomy พร้อมลายมือ 'โอกาสไตวาย ↓' · ชีทเป็นฉบับเก่าที่วาง nephron-sparing ไว้เฉพาะกรณีจำเป็น ขณะที่ EAU Guidelines 2025 และ AUA 2021 ให้ partial เป็นมาตรฐานของ T1a ทุกราย และควรทำใน T1b ถ้าทำได้ — ไม่เปลี่ยนคำตอบ แต่อย่าจำว่า partial สงวนไว้แค่ไตข้างเดียวหรือก้อนสองข้าง",
 mnemonic="<b>'ไตเหลือดวงเดียว → เก็บทุก nephron'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; AUA Guideline: Renal Mass and Localized Renal Cancer (2021); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ชาย 40 ปี VHL มีก้อนไตสองข้างหลายก้อน ใหญ่สุด 2 cm → เฝ้าติดตามจนก้อนใหญ่สุดถึง 3 cm แล้วจึง partial nephrectomy (3-cm rule) เพื่อเก็บเนื้อไตตลอดชีวิต",
  "หญิงเบาหวาน eGFR 45 มีก้อน 3 cm ที่ไตขวา ไตซ้ายฝ่อเล็ก → relative indication ทำ partial nephrectomy",
  "ผู้ป่วยแข็งแรงมีก้อน 2–3 cm ที่ไตสองข้างพร้อมกัน → partial nephrectomy ทั้งสองข้าง (มักทำทีละข้าง) ไม่ตัดไตข้างใดทั้งข้าง"])

mk(Q, 63, [34],
 stem="An 88-year-old man with severe chronic obstructive pulmonary disease requiring home oxygen, heart failure, and stage 4 chronic kidney disease has a 2-cm solid enhancing mass in the right kidney, found incidentally on ultrasound and characterized by MRI. He has no hematuria or flank pain, and chest imaging shows no metastasis. Which is the most appropriate initial management?",
 opts=["Active surveillance with serial imaging","Laparoscopic radical nephrectomy","Robotic partial nephrectomy","Immediate percutaneous radiofrequency ablation","Systemic therapy with pembrolizumab"],
 interp="ชาย 88 ปี COPD ใช้ออกซิเจนที่บ้าน หัวใจล้มเหลว CKD 4 พบก้อนไต solid 2 cm ไม่มีอาการ ไม่กระจาย → ถามการดูแลเริ่มต้น ต้องใช้หลักว่า small renal mass โตช้า และความเสี่ยงตายจากโรคร่วมสูงกว่ามะเร็ง = active surveillance",
 why="Small renal mass (≤4 cm) ส่วนใหญ่<b>โตช้า</b> เฉลี่ยราว <b>2–3 mm/ปี</b> ราว 20–30% เป็นเนื้องอกไม่ร้าย (oncocytoma, fat-poor AML) และโอกาสกระจายระหว่างเฝ้าติดตามต่ำมาก (~1–2%) ขณะที่ผู้สูงอายุ comorbid สูงมี<b>ความเสี่ยงเสียชีวิตจากโรคร่วม (competing risk) สูงกว่าจากมะเร็ง</b>หลายเท่า · AUA 2021: เมื่อความเสี่ยงของการรักษาหรือ competing risk สูงกว่าประโยชน์ทางมะเร็ง ให้ <b>active surveillance</b> เป็นทางแรก และก้อน &lt;2 cm ให้ AS เป็นหลัก · EAU 2025: AS (± biopsy) ในผู้สูงอายุ/comorbid หรือ life expectancy สั้น · <b>AS ≠ ไม่ทำอะไร</b>: imaging ทุก 3–6 เดือนในปีแรก แล้วห่างขึ้น ดูอัตราโต แล้วเปลี่ยนเป็นรักษาเมื่อ progression · ราย&#8203;นี้ CKD 4 ยิ่งต้องเลี่ยงการเสียเนื้อไต และการดมยาสลบใน COPD ที่ใช้ออกซิเจนเสี่ยงเสียชีวิตสูงเกินประโยชน์ · สไลด์หน้า 34 ไฮไลต์ <b>\"Old age, high comorbidities\"</b> และลายมือเหนือคำว่า renal <b>\"โตช้า\"</b>",
 wrong={
  "B":"Laparoscopic radical nephrectomy เอาไตทั้งข้าง เหมาะกับก้อนใหญ่ — ก้อน 2 cm ไม่ต้องเสียไตทั้งข้าง ใน CKD 4 จะทำให้ต้องฟอกไต และดมยาสลบใน COPD ใช้ออกซิเจนเสี่ยงสูง · จะถูกถ้าชาย 62 ปีแข็งแรง ไตอีกข้างปกติ มีก้อน RCC 9 cm กินกลางไตถึง hilum ไม่มีการกระจาย",
  "C":"Robotic partial nephrectomy = มาตรฐานของก้อน &lt;4 cm ในผู้ที่ผ่าตัดได้และ life expectancy ยาว — ราย&#8203;นี้ความเสี่ยงจากดมยาสลบและการหนีบหลอดเลือดไตใน CKD 4 สูงกว่าประโยชน์จากการตัดก้อนที่โตช้า · จะถูกถ้าหญิง 50 ปีไม่มีโรคร่วม พบก้อน solid enhance 2 cm ที่ขั้วบนไตขวา",
  "D":"RFA เป็นทางเลือกในผู้ป่วย unfit ก้อน ≤3 cm แต่ควรมีเหตุให้รักษาเชิงรุก (ผู้ป่วยต้องการรักษา หรือก้อนโตเร็ว) — ก้อน 2 cm ในผู้ป่วยอายุคาดเฉลี่ยสั้น AS ปลอดภัยกว่าและไม่ต้องทำหัตถการทันที · จะถูกถ้าชาย 80 ปีหัวใจล้มเหลวไม่ fit ผ่าตัด มีก้อน RCC 2.5 cm exophytic ห่าง collecting system และต้องการรักษาทันทีหลังได้รับคำปรึกษา",
  "E":"Pembrolizumab ใช้ใน metastatic RCC (ร่วม TKI) หรือเป็น adjuvant หลัง nephrectomy ในกลุ่มเสี่ยงกลับเป็นซ้ำสูง ไม่ใช้รักษาก้อนเล็กเฉพาะที่ที่ยังไม่ได้ผ่าตัด · จะถูกถ้าชาย 58 ปีหลัง radical nephrectomy ผลพยาธิ clear cell RCC pT3a grade 4 ไม่มีการกระจาย (adjuvant ตาม KEYNOTE-564)"},
 trap="คิดว่า 'พบมะเร็งต้องรักษาทันที' หรือเลือก ablation เพราะดูปลอดภัย — ตัวแยก: อายุมาก + comorbid หนัก + ก้อนเล็กโตช้า + ไม่มีอาการ → เริ่มด้วย AS ไม่รีบทำหัตถการ และเปลี่ยนเป็นรักษาเมื่อมี progression",
 summary=["Small renal mass + old age + high comorbidities → active surveillance เป็นทางแรก",
  "SRM โตช้า ~2–3 mm/ปี · 20–30% benign · metastasis ระหว่าง AS ~1–2%",
  "เหตุผล: competing risk of death จากโรคร่วมสูงกว่าความเสี่ยงจากมะเร็ง",
  "AUA 2021: ก้อน &lt;2 cm → AS เป็นหลัก · AS เมื่อความเสี่ยงการรักษาสูงกว่าประโยชน์",
  "AS = imaging ทุก 3–6 เดือนปีแรก แล้วห่างขึ้น · biopsy ช่วยตัดสินได้",
  "เริ่มรักษาเมื่อ progression: โต &gt;5 mm/ปี · ขนาด &gt;4 cm · มีอาการ (สไลด์: Start treatment if tumor progression)"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงกับสไลด์หน้า 34 ทุกองค์ประกอบ (small renal mass, old age, high comorbidities) และลายมือ 'โตช้า' คือเหตุผลของ AS · AUA Renal Mass Guideline 2021 และ EAU Guidelines 2025 สนับสนุน AS ในผู้สูงอายุที่มี competing risk สูง · สไลด์ไม่ได้ให้ตาราง imaging หรือเกณฑ์ progression เป็นตัวเลข ต้องเติมจาก guideline (โต &gt;5 mm/ปี หรือ &gt;4 cm) · ablation เป็นทางเลือกได้ถ้าผู้ป่วยต้องการรักษา แต่ไม่ใช่ทางเริ่มต้นที่ดีที่สุดสำหรับก้อน 2 cm ในบริบทนี้",
 mnemonic="<b>'แก่ โรคเยอะ ก้อนเล็ก → ดูไปก่อน'</b>",
 guide="AUA Guideline: Renal Mass and Localized Renal Cancer (2021); EAU Guidelines on Renal Cell Carcinoma 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["หญิง 79 ปี comorbid สูง ก้อนไต 3 cm ต้องการข้อมูลเพิ่มก่อนเลือก AS → renal mass biopsy ดูชนิดและ grade ช่วยตัดสิน",
  "ชาย 90 ปีติดเตียง dementia รุนแรง พบก้อนไต 3 cm → expectant management ไม่ต้อง imaging ถี่ เพราะจะไม่รักษาไม่ว่าก้อนโตแค่ไหน",
  "ชาย 45 ปีแข็งแรงพบก้อนไต 1.5 cm อยากเลี่ยงการผ่าตัด → AS ทำได้ด้วย shared decision เพราะก้อน &lt;2 cm โตช้าและเปลี่ยนไปผ่าตัดภายหลังได้"])

save(Q, OUT)

mk(Q, 64, [34],
 stem="A 76-year-old woman with coronary artery disease and diabetes has been on active surveillance for a 2.2-cm solid enhancing left renal mass. She remains asymptomatic, and her renal function is stable. Which finding on follow-up imaging most clearly indicates that definitive treatment should now be offered?",
 opts=["Unchanged diameter over two years of imaging","Growth from 2.2 to 2.4 cm over one year","A new Bosniak I cyst in the opposite kidney","A transient creatinine rise after CT contrast","Growth from 2.2 to 3.1 cm over one year"],
 interp="หญิง 76 ปี comorbid อยู่ใน active surveillance ของก้อนไต solid 2.2 cm ไม่มีอาการ → ถามสิ่งตรวจพบที่บอกว่าต้องเปลี่ยนเป็นการรักษา ต้องใช้เกณฑ์ progression: อัตราโต &gt;5 mm/ปี · ขนาด &gt;4 cm · มีอาการ",
 why="Active surveillance ไม่ใช่การปล่อยทิ้ง แต่เป็นการเฝ้าดู<b>ชีววิทยาของก้อน</b>ด้วย imaging ซ้ำ (US/CT/MRI ทุก 3–6 เดือนในปีแรก แล้วห่างขึ้น) · เกณฑ์เปลี่ยนเป็น <b>delayed intervention</b> (DISSRM registry, AUA 2021, EAU 2025): <b>(1) อัตราโต &gt;5 mm/ปี</b> <b>(2) ขนาดถึง &gt;4 cm</b> <b>(3) มีอาการ</b> เช่น hematuria ปวดสีข้าง (4) ผู้ป่วยขอเปลี่ยนเป็นรักษา · ก้อนนี้โต 2.2 → 3.1 cm = <b>9 mm ใน 1 ปี</b> เกิน 5 mm/ปีชัดเจน และมากกว่าค่าเฉลี่ยของ small renal mass (~2–3 mm/ปี) หลายเท่า บ่งว่ามีแนวโน้มเป็น RCC ที่ aggressive กว่า → เสนอรักษา: <b>partial nephrectomy</b> ถ้าผ่าตัดได้ หรือ <b>thermal ablation</b> ถ้า unfit และก้อนยัง ≤3 cm · ข้อมูล DISSRM: เมื่อรักษาตามเกณฑ์นี้ ผลมะเร็งไม่แย่กว่าการรักษาทันที · ควรเทียบขนาดด้วย modality เดียวกันเพราะความคลาดเคลื่อนการวัดราว 2–3 mm · สไลด์หน้า 34 <b>\"Start treatment if tumor progression\"</b>",
 wrong={
  "A":"ขนาดคงที่ 2 ปีบ่งชี้ก้อนโตช้ามาก เป็นเหตุผลให้ AS ต่อและยืดช่วง imaging ให้ห่างขึ้น ไม่ใช่เกณฑ์เริ่มรักษา · ไม่มีสถานการณ์ใดที่ขนาดคงที่เป็นเหตุให้เปลี่ยนเป็นการรักษา เพราะเกณฑ์ progression ทุกข้อ (โตเร็ว ใหญ่เกิน 4 cm มีอาการ) ไม่มีข้อใดเกิดจากก้อนที่ไม่เปลี่ยนแปลง — ถ้าจะรักษาต้องมาจากเหตุอื่น เช่น ผู้ป่วยเปลี่ยนใจ",
  "B":"โต 2 mm ใน 1 ปีอยู่ในอัตราปกติของ small renal mass และใกล้เคียงความคลาดเคลื่อนการวัด ไม่ถึงเกณฑ์ &gt;5 mm/ปี และขนาด 2.4 cm ยังห่างจาก 4 cm · ไม่มีสถานการณ์ใดที่การโต 2 mm/ปีจาก 2.2 เป็น 2.4 cm เป็นเกณฑ์เริ่มรักษาโดยตัวมันเอง เพราะยังต่ำกว่าทั้งเกณฑ์อัตราโตและเกณฑ์ขนาด",
  "C":"Bosniak I คือ simple cyst ผนังบาง ไม่มี septa ไม่ enhance โอกาสเป็นมะเร็ง ~0% ไม่ต้องติดตาม และไม่สะท้อนการลุกลามของก้อนที่เฝ้าดูอยู่ · ไม่มีสถานการณ์ใดที่ simple cyst ใหม่ในไตอีกข้างเป็นเหตุให้เริ่มรักษาก้อนที่อยู่ใน AS เพราะเป็นรอยโรคไม่ร้ายที่พบบ่อยตามอายุ",
  "D":"Creatinine ขึ้นชั่วคราวหลังฉีดสีเป็น contrast-associated AKI ไม่ใช่การลุกลามของก้อน · ควรปรับวิธีติดตาม (ใช้ US หรือ MRI ไม่ฉีด/ฉีด gadolinium ตาม eGFR) ไม่ใช่เร่งรักษา · ไม่มีสถานการณ์ใดที่ creatinine ขึ้นชั่วคราวจาก contrast เป็นเกณฑ์ให้รักษาก้อนไต เพราะไม่ได้บอกพฤติกรรมของเนื้องอก และการผ่าตัดยิ่งเสียเนื้อไต"},
 trap="คิดว่าก้อนโตขึ้นเท่าไรก็ต้องรักษา (เลือก 2.2 → 2.4 cm) หรือหลงไปที่ข้อมูลอื่นในการติดตาม — ตัวแยกคือคำนวณอัตราโตต่อปีเทียบเกณฑ์ &gt;5 mm/ปี และขนาด &gt;4 cm: 2 mm/ปี = AS ต่อ · 9 mm/ปี = เสนอรักษา",
 summary=["AS → เริ่มรักษาเมื่อ progression: โต &gt;5 mm/ปี · ขนาด &gt;4 cm · มีอาการ · ผู้ป่วยขอรักษา",
  "SRM ทั่วไปโต ~2–3 mm/ปี · ความคลาดเคลื่อนการวัด ~2–3 mm → เทียบด้วย modality เดิม",
  "Imaging: ทุก 3–6 เดือนในปีแรก แล้วทุก 6–12 เดือนถ้าคงที่",
  "Delayed intervention ตามเกณฑ์ไม่ทำให้ผลมะเร็งแย่กว่ารักษาทันที (DISSRM)",
  "เมื่อถึงเกณฑ์: partial nephrectomy ถ้าผ่าได้ · thermal ablation ถ้า unfit และก้อน ≤3 cm",
  "Simple cyst Bosniak I ไม่ต้องติดตาม · AKI จาก contrast → เปลี่ยนวิธี imaging ไม่ใช่เร่งรักษา"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 34 ให้หลักการ 'Start treatment if tumor progression' แต่ไม่ได้นิยามเป็นตัวเลข จึงใช้เกณฑ์จาก AUA Renal Mass Guideline 2021, EAU Guidelines 2025 และ DISSRM registry คือโต &gt;5 mm/ปี หรือขนาด &gt;4 cm · ก้อนในโจทย์โต 9 mm ใน 1 ปีซึ่งเกินความคลาดเคลื่อนของการวัดชัดเจน · บางสถาบันใช้ 3 cm เป็นเกณฑ์ขนาด (โดยเฉพาะ hereditary RCC) แต่ไม่กระทบคำตอบ",
 mnemonic="<b>'5–4–อาการ: โต &gt;5 mm/ปี · ใหญ่ &gt;4 cm · มีอาการ → เลิกดู เริ่มรักษา'</b>",
 guide="AUA Guideline: Renal Mass and Localized Renal Cancer (2021); EAU Guidelines on Renal Cell Carcinoma 2025; Pierorazio PM et al. DISSRM Registry (Eur Urol 2015)",
 variants=["ชายใน AS ก้อนโตช้า 3 mm/ปี จนวัดได้ 4.2 cm → ถึงเกณฑ์ขนาด &gt;4 cm เสนอ partial nephrectomy แม้อัตราโตไม่เร็ว",
  "หญิงใน AS ก้อน 2.5 cm ขนาดคงที่ แต่มี gross hematuria ซ้ำโดยไม่พบสาเหตุอื่น → มีอาการ = เกณฑ์เปลี่ยนเป็นรักษา",
  "ผู้ป่วย AS ก้อน 2 cm คงที่ 3 ปีติดกัน → ยืด imaging เป็นปีละครั้ง ไม่ต้องรักษา"])

mk(Q, 65, [35],
 stem="A fully active 58-year-old man has a resectable 9-cm renal carcinoma and three small lung metastases. Best management?",
 opts=["Best supportive care without tumor-directed therapy","Cytoreductive nephrectomy with systemic therapy","Cytotoxic chemotherapy with gemcitabine and cisplatin","Palliative renal artery embolization alone","Stereotactic radiotherapy to the lung nodules alone"],
 interp="ชาย 58 ปี performance ดี (fully active ≈ ECOG 0) ก้อนไต 9 cm ตัดได้ มี lung metastasis 3 ก้อนเล็ก → ถามการรักษา metastatic RCC ต้องใช้หลักว่าในผู้ป่วยที่เลือกแล้ว cytoreductive nephrectomy ร่วมกับ systemic therapy มีประโยชน์",
 why="Metastatic RCC <b>ไม่ตอบสนองต่อ chemotherapy และ RT แบบเดิม</b> หลักการรักษาจึงเป็น <b>systemic therapy (IO-based combination / targeted therapy)</b> ร่วมกับ<b>ผ่าตัดเอาก้อนหลักออก (cytoreductive nephrectomy, CN)</b> ในผู้ป่วยที่เลือกแล้ว · ยุค interferon (SWOG 8949/EORTC 30947) CN + IFN ยืดอายุ ส่วนยุค TKI <b>CARMENA 2018</b> พบว่า sunitinib เดี่ยวไม่ด้อยกว่า CN + sunitinib ในกลุ่ม intermediate/poor ที่ภาระโรคสูง → ปัจจุบัน<b>เลือกคน</b>: <b>PS ดี</b> ก้อนหลักตัดได้ <b>ภาระ metastasis ต่ำ</b> IMDC risk factor ไม่เกิน 1 (โรคกระจายตั้งแต่แรกนับ 'diagnosis-to-treatment &lt;1 ปี' เป็น 1 ข้อเสมอ) ไม่มี sarcomatoid → ได้ประโยชน์จาก CN ทั้งแบบ<b>ทำทันที</b> (เมื่อยังไม่ต้องเริ่มยาทันที อาจรักษา mets เฉพาะที่ด้วย metastasectomy/SBRT) หรือ<b>deferred CN</b> หลังยา IO-based ตอบสนอง · ไม่ทำ CN ใน IMDC poor risk หรือ PS แย่ · สไลด์หน้า 35 ลายมือท้าย Surgery (cytoreductive surgery) <b>\"ผ่าได้ → ผ่า\"</b>",
 wrong={
  "A":"Best supportive care ใช้เมื่อ PS แย่มาก ภาระโรคสูง หรือผู้ป่วยไม่ต้องการรักษา — ผู้ป่วยในโจทย์ fully active ภาระโรคต่ำ ได้ประโยชน์ชัดจากทั้งผ่าตัดและยา · จะถูกถ้าชาย 80 ปีติดเตียง ECOG 4 มี RCC กระจายตับ ปอด กระดูกหลายตำแหน่ง Hb ต่ำ calcium สูง และปฏิเสธการรักษาทุกชนิดหลังรับทราบทางเลือก",
  "C":"Gemcitabine-cisplatin เป็น chemotherapy ของ urothelial carcinoma — clear cell RCC ดื้อ cytotoxic chemo (มี MDR-1 pump) อัตราตอบสนองต่ำมาก จึงไม่ใช้ · จะถูกถ้าชาย 66 ปีหลัง nephroureterectomy สำหรับ upper tract urothelial carcinoma ผลพยาธิ pT3 N0 ไตที่เหลือทำงานดีพอให้ cisplatin ได้ (adjuvant ตาม POUT trial)",
  "D":"Renal artery embolization ใช้บรรเทาอาการ เช่น hematuria รุนแรงหรือปวด ในผู้ที่ผ่าตัดไม่ได้ ไม่ควบคุมโรคและไม่ยืดอายุ จึงไม่ใช่ทางหลักของผู้ป่วยที่ fit และก้อนตัดได้ · จะถูกถ้าชาย 85 ปี ECOG 3 มี RCC ไตซ้ายที่ผ่าตัดไม่ได้ เลือดออกในปัสสาวะต่อเนื่องจนต้องให้เลือดซ้ำ และปฏิเสธยารักษามะเร็ง",
  "E":"SBRT ต่อ lung nodules เป็น local therapy ของ oligometastasis ที่ใช้ได้จริง แต่ราย&#8203;นี้ก้อนหลัก 9 cm ยังอยู่ ถ้ารักษาแค่ปอดก็ปล่อยแหล่งมะเร็งใหญ่ที่สุดไว้ · จะถูกถ้าชาย 65 ปีหลัง radical nephrectomy 5 ปี พบ lung metastasis 2 ก้อนเป็นตำแหน่งเดียวของโรค และการผ่าตัดปอดเสี่ยงสูงจาก COPD"},
 trap="จำได้ว่า CARMENA แสดงว่า CN ไม่ช่วยจึงเลือกไม่ผ่า หรือเห็นมะเร็งกระจายแล้วคิดว่ารักษาได้แค่ประคับประคอง — ตัวแยก: PS ดี + ก้อนหลักตัดได้ + mets ภาระต่ำ = กลุ่มที่ได้ประโยชน์จาก CN ร่วมยา (CARMENA ศึกษากลุ่มภาระโรคสูง/ความเสี่ยงสูง)",
 summary=["Metastatic RCC + PS ดี + ก้อนหลักตัดได้ + mets ภาระต่ำ → cytoreductive nephrectomy ร่วม systemic therapy",
  "ไม่ทำ CN: IMDC poor risk · PS แย่ · ภาระ mets สูง · ก้อนหลักเล็กเทียบภาระ mets · sarcomatoid",
  "IMDC 6 ข้อ: KPS &lt;80 · dx-to-treatment &lt;1 ปี · Hb ต่ำ · Ca สูง · neutrophil สูง · platelet สูง",
  "CARMENA 2018: sunitinib เดี่ยวไม่ด้อยกว่า CN + sunitinib ในกลุ่ม intermediate/poor",
  "ลำดับ: immediate CN ถ้ายังไม่ต้องเริ่มยาทันที · deferred CN หลังยาตอบสนองถ้าต้องเริ่มยาก่อน",
  "Oligomets: metastasectomy/SBRT ร่วมได้ · chemo และ RT แบบเดิมไม่ได้ผลกับ RCC"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจปานกลางถึงสูง — สไลด์หน้า 35 วาง cytoreductive surgery คู่กับ immunotherapy และ targeted therapy และลายมือ 'ผ่าได้ → ผ่า' ตรงกับผู้ป่วย PS ดีก้อนตัดได้ · แต่ลายมือกว้างเกินไปเทียบ EAU Guidelines 2025 และ NCCN Kidney Cancer 2025 ซึ่งหลัง CARMENA/SURTIME ให้เลือกเฉพาะ PS ดี ภาระโรคต่ำ IMDC favourable หรือ intermediate 1 ข้อ และไม่ทำ CN ใน poor risk แม้ผ่าได้ · ลำดับ immediate หรือ deferred ขึ้นกับว่าต้องเริ่มยาทันทีหรือไม่",
 mnemonic="<b>'ฟิต + ก้อนตัดได้ + mets น้อย → ตัดก้อนหลัก + ยา'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; NCCN Guidelines Kidney Cancer 2025; Méjean A et al. CARMENA (N Engl J Med 2018;379:417-427)",
 variants=["ชาย 70 ปี ECOG 2 ก้อนไต 5 cm แต่ mets ตับและกระดูกจำนวนมาก Hb ต่ำ calcium สูง (IMDC poor) → เริ่ม IO-based systemic therapy ไม่ทำ CN",
  "ผู้ป่วยได้ IO-based combination แล้ว lung mets หายเกือบหมด เหลือก้อนไต → deferred cytoreductive nephrectomy",
  "หลัง radical nephrectomy 4 ปี พบ metastasis ที่ตับอ่อนก้อนเดียว → metastasectomy (RCC เป็นมะเร็งที่ตัด oligomets แล้วได้ประโยชน์)"])

mk(Q, 66, [35, 's4'],
 stem="A 64-year-old man develops multiple new lung and liver metastases 18 months after radical nephrectomy for clear cell renal cell carcinoma. He is fully ambulatory with a Karnofsky score of 90%. Hemoglobin is below normal, while calcium, neutrophil, and platelet counts are normal. His family has read that hormone therapy or immunotherapy with BCG or interferon is used for kidney cancer. Which first-line systemic regimen is most appropriate?",
 opts=["Medroxyprogesterone acetate","Gemcitabine plus cisplatin","Pembrolizumab plus axitinib","Bacillus Calmette-Guérin active immunotherapy","Interferon alfa monotherapy"],
 interp="ชาย 64 ปี clear cell RCC กระจายปอด/ตับหลังผ่าตัด 18 เดือน KPS 90 มี Hb ต่ำ 1 ปัจจัย = IMDC intermediate → ถาม first-line systemic ปัจจุบัน ต้องใช้หลัก IO-based combination ไม่ใช่ hormone/BCG/IFN/chemo ตามความเชื่อเก่า",
 why="Clear cell RCC เป็นมะเร็งที่<b>ไวต่อภูมิคุ้มกัน (immunogenic)</b> และขับเคลื่อนด้วย <b>VHL loss → HIF สะสม → VEGF</b> จึงตอบสนองต่อ <b>immune checkpoint inhibitor (anti-PD-1, anti-CTLA-4)</b> และ <b>VEGFR-TKI</b> แต่<b>ดื้อต่อ chemotherapy</b> · IMDC: KPS &lt;80, diagnosis-to-treatment &lt;1 ปี, Hb ต่ำ, Ca สูง, neutrophil สูง, platelet สูง → ราย&#8203;นี้มี Hb ต่ำอย่างเดียว (18 เดือน &gt;1 ปี) = <b>intermediate</b> · first-line ปัจจุบัน (EAU 2025, NCCN 2025) = <b>IO-based combination</b>: <b>pembrolizumab + axitinib</b> (KEYNOTE-426), nivolumab + cabozantinib (CheckMate 9ER), pembrolizumab + lenvatinib (CLEAR) ใช้ได้ทุก risk group และ nivolumab + ipilimumab (CheckMate 214) สำหรับ intermediate/poor · TKI เดี่ยวสงวนไว้เมื่อให้ IO ไม่ได้ · immunotherapy ยุคเก่า (IFN-α, high-dose IL-2) และ hormone ถูกแทนที่แล้ว · สไลด์หน้า 35 ระบุ <b>\"Immunotherapy\"</b> และ <b>\"Targeted therapy\"</b>",
 wrong={
  "A":"Medroxyprogesterone (progestin) เคยใช้ใน RCC ยุคก่อนตามชีท อัตราตอบสนองต่ำมาก (&lt;5%) ไม่ยืดอายุ จึงเลิกใช้กับมะเร็งไตแล้ว · จะถูกถ้าหญิง 70 ปีมี low-grade endometrioid endometrial cancer ที่กลับเป็นซ้ำในปอดเป็นก้อนเล็ก ไม่มีอาการ และ estrogen/progesterone receptor positive",
  "B":"Gemcitabine-cisplatin เป็น chemo ของ urothelial carcinoma และ collecting duct carcinoma ของไต — clear cell RCC ดื้อ cytotoxic chemo (MDR-1 pump) อัตราตอบสนองต่ำมาก · จะถูกถ้าชาย 50 ปีมี collecting duct carcinoma ของไตที่กระจายไปปอดและต่อมน้ำเหลืองหลายตำแหน่ง ไตที่เหลือทำงานพอให้ cisplatin ได้",
  "D":"BCG เป็น immunotherapy ของ non-muscle-invasive bladder cancer โดยหยอดเข้ากระเพาะปัสสาวะ — การให้ BCG เพื่อกระตุ้นภูมิแบบ active immunotherapy ใน RCC เป็นงานทดลองในชีทเก่าที่ไม่ได้ผล · ไม่มีสถานการณ์ใดที่ BCG แบบ active immunotherapy เป็น first-line systemic ของมะเร็งที่กระจาย เพราะ BCG ทางคลินิกใช้เฉพาะที่ในกระเพาะปัสสาวะเท่านั้น ไม่มีผลต่อ metastasis",
  "E":"Interferon-α เคยเป็นมาตรฐาน first-line ของ RCC ยุค 1990s (response ~10–15%) และเป็น comparator ในงานวิจัย TKI แต่ถูกแทนที่ด้วย TKI และ IO combination ที่ยืดอายุได้ชัดกว่า · จะถูกถ้าหญิงตั้งครรภ์ 30 ปีเป็น polycythemia vera ความเสี่ยงสูงที่ต้องลดเม็ดเลือด (hydroxyurea ห้ามในครรภ์ จึงใช้ pegylated interferon alfa)"},
 trap="โจทย์ใส่ความเชื่อจากตำราเก่า (hormone, BCG, interferon) และคำว่า immunotherapy ทำให้เลือก BCG หรือ IFN — ตัวแยก: immunotherapy ของ RCC ปัจจุบัน = immune checkpoint inhibitor ร่วม TKI ไม่ใช่ BCG/IFN และ clear cell RCC ไม่ตอบสนองต่อ chemo/hormone",
 summary=["Metastatic clear cell RCC first-line = IO-based combination (EAU 2025, NCCN 2025)",
  "IO + TKI ทุก risk: pembrolizumab + axitinib · nivolumab + cabozantinib · pembrolizumab + lenvatinib",
  "IO + IO: nivolumab + ipilimumab สำหรับ IMDC intermediate/poor",
  "IMDC 6 ปัจจัย: 0 = favourable · 1–2 = intermediate · ≥3 = poor",
  "TKI เดี่ยว (sunitinib, pazopanib, cabozantinib) เมื่อให้ IO ไม่ได้ เช่น ปลูกถ่ายอวัยวะ",
  "ชีทเก่า: hormone, BCG, interferon → เลิกใช้กับ RCC · chemo ไม่ได้ผล (ยังถูก)"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 35 ให้ immunotherapy และ targeted therapy ซึ่งปัจจุบันคือ IO + TKI ตรงกับ pembrolizumab + axitinib (KEYNOTE-426) ที่ EAU Guidelines 2025 และ NCCN Kidney Cancer 2025 ให้เป็น first-line ทุก risk group · ชีทหน้า 4 (ฉบับเก่า) เขียนว่าเคมีบำบัดไม่ได้ผล ซึ่งยังถูก แต่ให้ฮอร์โมน (progesterone/testosterone) และ immunotherapy ด้วย BCG/interferon ซึ่งล้าสมัยแล้ว — คำว่า 'immunotherapy' ในชีทกับในสไลด์จึงหมายถึงคนละอย่าง",
 mnemonic="<b>'RCC ยุคใหม่ = IO + TKI (ปลดเบรก PD-1 + ตัดเส้นเลือด VEGF)'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; NCCN Guidelines Kidney Cancer 2025; Rini BI et al. KEYNOTE-426 (N Engl J Med 2019;380:1116-1127)",
 variants=["ผู้ป่วย metastatic clear cell RCC ที่ได้รับปลูกถ่ายไตและกิน immunosuppressant → VEGFR-TKI เดี่ยว เพราะ IO เสี่ยง graft rejection",
  "Metastatic RCC ที่มี sarcomatoid features → IO-based combination ตอบสนองดีกว่ายุค TKI เดี่ยวชัดเจน",
  "ผู้ป่วยได้ pembrolizumab + axitinib แล้วถ่ายเหลว 7 ครั้ง/วันร่วมปวดท้อง → immune-related colitis หยุด IO ให้ corticosteroid"])
save(Q, OUT)

mk(Q, 67, [36, 37],
 stem="A 55-year-old man presents with a 4-month history of right flank fullness, an 8-kg weight loss, and intermittent painless hematuria. On examination, a large firm mass is palpable in the right flank. Contrast-enhanced CT shows a 15-cm heterogeneous enhancing mass arising from the right kidney, occupying the space below the liver and displacing the bowel medially. It contains no fat attenuation. The renal vein and inferior vena cava are patent, no enlarged lymph nodes are seen, and chest CT is clear. What is the most likely diagnosis and appropriate treatment?",
 opts=["Angiomyolipoma treated by selective embolization","Upper tract urothelial carcinoma treated by nephroureterectomy","Wilms tumor treated by preoperative chemotherapy","Renal cell carcinoma treated by radical nephrectomy","Renal abscess treated by percutaneous drainage"],
 interp="ชาย 55 ปี ก้อนที่สีข้างขวาคลำได้ น้ำหนักลด hematuria · CT ก้อน enhance ไม่สม่ำเสมอ 15 cm จากไตขวา ไม่มีไขมัน ไม่มี thrombus/LN/mets → ถาม dx + การรักษา ต้องใช้หลักก้อนไต solid enhance ในผู้ใหญ่ = RCC และก้อนใหญ่ = radical nephrectomy",
 why="ก้อนไต <b>solid ที่ enhance และไม่มีไขมัน</b>ในผู้ใหญ่ ถือเป็น <b>RCC จนกว่าจะพิสูจน์ได้ว่าไม่ใช่</b> (RCC ~90% ของมะเร็งเนื้อไตผู้ใหญ่) · ก้อนใหญ่มากมักเนื้อไม่สม่ำเสมอเพราะมี<b>เนื้อตายและเลือดออก</b>ภายใน คลำได้ที่สีข้าง และมีอาการทั่วไป เช่น น้ำหนักลด · ปัจจุบันส่วนใหญ่พบโดยบังเอิญ triad ปวดสีข้าง + hematuria + ก้อน พบเพียง ~6–10% และมักบ่งโรคลุกลาม · 15 cm ยังจำกัดในไต = <b>cT2b</b> (&gt;10 cm) → <b>radical nephrectomy</b> = gold standard: เอาไตพร้อม <b>perirenal fat และ Gerota's fascia en bloc</b> · <b>early vascular control</b> ผูก renal artery ก่อน vein · เอา adrenal เมื่อก้อนลุกหรือภาพผิดปกติ · LND เมื่อ LN โต · ก้อนใหญ่กินพื้นที่ใต้ตับมักเลือก <b>open approach</b> · ไม่ต้อง biopsy ก่อนในผู้ที่ผ่าตัดได้เพราะผลไม่เปลี่ยนการรักษา และไม่มี neoadjuvant มาตรฐาน · specimen ผ่าดูเห็นเนื้องอกสีเหลืองทอง (lipid ใน clear cell) ปนเลือดออก/เนื้อตาย · สไลด์หน้า 37 ลายมือบนภาพผู้ป่วยนอนตะแคงชี้ท้องที่โป่ง <b>\"คลำก้อนได้\"</b>",
 wrong={
  "A":"AML เป็น hamartoma (ไขมัน กล้ามเนื้อเรียบ หลอดเลือด) CT เห็น<b>ไขมันค่าติดลบ</b>ในก้อน ไม่ทำให้น้ำหนักลด · embolization ใช้กับ AML ที่เลือดออกหรือเสี่ยงแตก — ก้อนนี้ไม่มีไขมัน · จะถูกถ้าหญิง 38 ปี tuberous sclerosis มีก้อนไต 7 cm ที่ CT พบไขมันชัด มาด้วยปวดสีข้างเฉียบพลันจากเลือดออกรอบไต hemodynamic คงที่",
  "B":"UTUC เกิดจากเยื่อบุ renal pelvis/ureter ภาพเป็น filling defect ใน collecting system ไม่ใช่ก้อนเนื้อไต 15 cm ที่ดันลำไส้ · ต้องตัดถึง bladder cuff เพราะเกิดซ้ำตามแนว urothelium · จะถูกถ้าชาย 70 ปีสูบบุหรี่ มี gross hematuria CT urography พบ filling defect 3 cm ใน renal pelvis ขวา และ ureteroscopic biopsy เป็น high-grade urothelial carcinoma",
  "C":"Wilms tumor เป็นมะเร็งไตของเด็กอายุ 1–5 ปี พบน้อยมากในผู้ใหญ่ · แนวทาง SIOP ให้ chemotherapy ก่อนผ่าตัด (COG ผ่าตัดก่อน) — ผู้ใหญ่ 55 ปีที่มีก้อน enhance แบบนี้คือ RCC · จะถูกถ้าเด็ก 3 ปีในศูนย์ที่ใช้ SIOP protocol มีก้อนท้องขวาโต CT พบก้อนจากไตลักษณะ claw sign ไม่มี calcification",
  "E":"Renal abscess มีไข้ หนาวสั่น WBC สูง pyuria ภาพเป็น collection ที่ขอบ enhance แต่ตรงกลางไม่ enhance ไม่ใช่ก้อน solid enhance ไม่สม่ำเสมอในผู้ไม่มีไข้ · จะถูกถ้าหญิงเบาหวานไข้สูง 1 สัปดาห์ pyuria CT พบ collection 5 cm ที่ rim enhancement ในไตขวา ไม่ดีขึ้นหลัง antibiotic 48 ชั่วโมง"},
 trap="ก้อนใหญ่มากดันลำไส้และคลำได้ในท้องทำให้นึกถึง Wilms (ก้อนท้องในเด็ก) หรือ abscess — ตัวแยก: ผู้ใหญ่ + ก้อน solid enhance จากไต + ไม่มีไขมัน + ไม่มีไข้ = RCC และก้อน &gt;7 cm จำกัดในไต = radical nephrectomy ไม่ใช่ partial",
 summary=["ผู้ใหญ่ ก้อนไต solid enhance ไม่มีไขมัน = RCC จนกว่าพิสูจน์ · ก้อนใหญ่ → radical nephrectomy (gold standard)",
  "Radical: ไต + perirenal fat + Gerota's fascia en bloc · early vascular control (artery ก่อน vein) · adrenal ถ้าลุก · LND ถ้า LN โต",
  "ขนาด: T1a ≤4 · T1b &gt;4–7 · T2a &gt;7–10 · T2b &gt;10 cm (จำกัดในไต)",
  "Classic triad (ปวด + hematuria + ก้อน) ~6–10% = มักระยะลุกลาม · ส่วนใหญ่พบบังเอิญ",
  "ก้อนใหญ่กินใต้ตับ → open approach มักเหมาะ · ไม่ต้อง biopsy ก่อนในผู้ที่ผ่าตัดได้",
  "Specimen: เนื้องอกสีเหลืองทอง (lipid ใน clear cell) ปนเลือดออกและเนื้อตาย"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 36 เป็น CT ก้อนไตขวาขนาดใหญ่ใต้ตับดันลำไส้ และหน้า 37 แสดงท้องที่โป่งพร้อมลายมือ 'คลำก้อนได้' ต่อด้วยภาพยกไตทั้งก้อนออกและชิ้นเนื้อสีเหลืองปนเลือด ซึ่งคือ radical nephrectomy · EAU Guidelines 2025 ให้ radical nephrectomy ใน T2 ที่ partial ทำไม่ได้ · ชีทฉบับเก่าเขียนว่า triad พบ 67% ซึ่งไม่ตรงปัจจุบัน (~6–10%) — ก้อนคลำได้แบบในภาพเป็นข้อยกเว้นในยุค imaging ไม่ใช่การนำเสนอทั่วไป",
 mnemonic="<b>'ผู้ใหญ่ + ก้อนไตเนื้อตัน enhance + ใหญ่ = ยกทั้งไตทั้งถุง Gerota'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; AUA Guideline: Renal Mass and Localized Renal Cancer (2021); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ก้อน RCC 12 cm ไตขวามี tumor thrombus ใน IVC ต่ำกว่ากระบังลม → radical nephrectomy ร่วม IVC thrombectomy",
  "ก้อน RCC 9 cm ขั้วล่างไตซ้าย CT adrenal ปกติ → radical nephrectomy โดยเก็บ adrenal ไว้ได้",
  "ก้อนไต 10 cm ที่ CT มีไขมันค่าติดลบชัด → AML ไม่ใช่ RCC พิจารณา embolization หรือ mTOR inhibitor ถ้าเป็น tuberous sclerosis"])

mk(Q, 68, [38],
 stem="A 64-year-old man with renal cell carcinoma has hip pain and an iliac bone lesion. Most likely description?",
 opts=["Osteoblastic metastasis responsive to androgen deprivation","Osteolytic metastasis, palliative radiotherapy for pain","Myeloma lesion requiring systemic chemotherapy","Primary chondrosarcoma needing hemipelvectomy","Paget disease needing bisphosphonate only"],
 interp="ชาย 64 ปีเป็น RCC มีปวดสะโพกและรอยโรคที่ iliac bone → ถามลักษณะ bone metastasis และการดูแล ต้องใช้หลัก RCC กระจายกระดูกแบบ osteolytic (hypervascular) และ palliative RT ช่วยปวด",
 why="กระดูกเป็นตำแหน่งกระจายที่พบบ่อยรองจากปอดของ RCC (~30% ของ metastatic RCC) ลักษณะ<b>เกือบทั้งหมดเป็น osteolytic</b> — กระดูกถูกกินเป็นรู มักมี <b>soft-tissue mass</b> และ <b>hypervascular</b> · กลไก: เซลล์มะเร็งหลั่ง RANKL/PTHrP กระตุ้น osteoclast ขณะที่การสร้างกระดูกใหม่น้อย จึง <b>bone scan อาจ false negative</b> ควรใช้ CT/MRI · ผลที่ตามมา (skeletal-related events): ปวด pathologic fracture spinal cord compression hypercalcemia · การดูแล: <b>palliative RT</b> ลดปวดได้ดี — RCC ค่อนข้างดื้อต่อ conventional fractionation จึงนิยม <b>SBRT/single high dose</b> ซึ่งคุมโรคเฉพาะที่ได้ดีกว่า · <b>bone-targeted agent</b> (denosumab, zoledronic acid) ลด SRE · ผ่าตัดยึดกระดูกเมื่อหักหรือเสี่ยงหัก โดย<b>embolize ก่อนผ่า</b>เพราะเลือดออกมาก · solitary bone met อาจตัดออกเพื่อควบคุมโรค · ทั้งหมดร่วมกับ systemic IO-based therapy · สไลด์หน้า 38 ลายมือเหนือภาพขวา <b>\"bone metas. → osteolytic lesion\"</b>",
 wrong={
  "A":"Osteoblastic metastasis ที่ตอบสนองต่อ ADT คือลักษณะของ<b>มะเร็งต่อมลูกหมาก</b> (กระดูกหนาขาว ALP สูง PSA สูง) ไม่ใช่ RCC ซึ่งเป็น osteolytic และไม่ขึ้นกับฮอร์โมน · จะถูกถ้าชาย 72 ปี PSA 250 ng/mL ปวดหลัง CT และ bone scan พบรอยโรค sclerotic หลายตำแหน่งที่กระดูกเชิงกรานและกระดูกสันหลัง",
  "C":"Multiple myeloma ทำ lytic lesion แบบ punched-out ได้เหมือนกัน แต่เป็นมะเร็งพลาสมาเซลล์ที่มี M-protein ซีด calcium สูง ไตวาย — ผู้ป่วยในโจทย์มี RCC อยู่แล้ว รอยโรคกระดูกใหม่จึงอธิบายด้วย metastasis · จะถูกถ้าชาย 68 ปีปวดหลัง ซีด calcium สูง creatinine สูง SPEP พบ M-spike และ X-ray กะโหลกเป็น punched-out lesions",
  "D":"Chondrosarcoma เป็นมะเร็งกระดูกปฐมภูมิที่พบบ่อยในเชิงกรานผู้ใหญ่ ภาพมี chondroid matrix (ring-and-arc calcification) ดื้อ chemo/RT รักษาด้วย wide resection — ในผู้ป่วยที่มี RCC รอยโรคกระดูกใหม่ต้องนึกถึง metastasis ก่อน · จะถูกถ้าชาย 50 ปีไม่มีประวัติมะเร็ง ปวดสะโพกเรื้อรัง ก้อนที่ iliac bone มี ring-and-arc calcification และ biopsy เป็น high-grade chondrosarcoma",
  "E":"Paget disease ทำให้กระดูกหนา ใหญ่ trabeculae หยาบ ALP สูง รักษาด้วย bisphosphonate (zoledronic acid) ไม่มี soft-tissue mass และไม่สัมพันธ์กับ RCC · จะถูกถ้าชาย 72 ปีปวดสะโพก ALP สูงโดยการทำงานตับปกติ X-ray เชิงกรานพบ cortical thickening และ coarse trabeculae โดยไม่มีประวัติมะเร็ง"},
 trap="จำรวมว่า 'bone metastasis ในชายสูงอายุ = sclerotic และใช้ฮอร์โมน' แบบมะเร็งต่อมลูกหมาก — ตัวแยกคือ primary: RCC ไทรอยด์ myeloma = lytic · prostate = blastic · breast = mixed",
 summary=["RCC bone metastasis = osteolytic (hypervascular, มี soft-tissue mass)",
  "Blastic = prostate · Lytic = RCC, thyroid, myeloma, NSCLC · Mixed = breast",
  "Bone scan อาจ false negative ใน lytic lesion → ใช้ CT/MRI/PET",
  "Palliative RT ลดปวด · SBRT/single high dose คุมโรคเฉพาะที่ได้ดีกว่า conventional",
  "Denosumab/zoledronic acid ลด SRE · ผ่าตัดยึดกระดูกเมื่อหักหรือเสี่ยงหัก (embolize ก่อน)",
  "ร่วม systemic IO-based therapy · solitary bone met พิจารณา metastasectomy"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 38 แสดง CT iliac bone ถูกทำลายเป็นรูร่วมกับก้อนเนื้อเยื่ออ่อน และลายมือ 'bone metas. → osteolytic lesion' ตรงตัว · ส่วน palliative RT สไลด์ไม่ได้ระบุ แต่ EAU Guidelines 2025 สนับสนุน RT (single-dose image-guided RT &gt;24 Gy คุมเฉพาะที่ได้ดีกว่า hypofractionated) ร่วมกับ bone-targeted agent และ systemic therapy · RCC ไม่ radiosensitive แบบ seminoma/myeloma แต่ RT ยังลดปวดได้จริง",
 mnemonic="<b>'ไต-ไทรอยด์-myeloma กินกระดูกเป็นรู (lytic) · ต่อมลูกหมากพอกกระดูกขาว (blastic)'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; NCCN Guidelines Kidney Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ผู้ป่วย RCC ปวดหลังรุนแรงและขาอ่อนแรงเฉียบพลัน MRI พบ metastasis กด spinal cord → dexamethasone + decompressive surgery ตามด้วย RT",
  "รอยโรค lytic ของ RCC ที่ femur กินเกิน 2/3 ของ cortex → prophylactic fixation โดย embolize ก่อนผ่าตัด",
  "ผู้ป่วย RCC กระจายกระดูกหลายตำแหน่ง → เพิ่ม denosumab + calcium/vitamin D และตรวจฟันก่อนเริ่มยาเพื่อลด osteonecrosis of jaw"])

mk(Q, 69, ['s4'],
 stem="A 61-year-old man undergoes radical nephrectomy for a renal mass. Pathology shows a 6-cm clear cell renal cell carcinoma that extends through the renal capsule into the perinephric fat, but Gerota's fascia is intact. The renal vein is free of tumor, the adrenal gland is uninvolved, all six retrieved lymph nodes are negative, and staging CT shows no distant metastasis. An older staging chart on the ward would label this disease as stage II. According to the current TNM classification, what is the pathologic T category?",
 opts=["pT1b, confined within the renal capsule","pT2a, contained inside Gerota fascia","pT3b, with thrombus in the vena cava","pT3a, regardless of tumor diameter","pT4, extending through Gerota fascia"],
 interp="ก้อน RCC 6 cm ลามผ่าน capsule เข้า perinephric fat แต่ Gerota's fascia ยังดี ไม่มี vein/adrenal/LN/mets → ถาม pT ตาม TNM ปัจจุบัน ต้องรู้ว่าการลาม fat = T3a ไม่ขึ้นกับขนาด (ล่อด้วย 6 cm → T1b และ Robson stage II)",
 why="TNM 8th (AJCC/UICC) ของ RCC: <b>T1</b> ≤7 cm จำกัดในไต (T1a ≤4, T1b &gt;4–7) · <b>T2</b> &gt;7 cm จำกัดในไต (T2a &gt;7–10, T2b &gt;10) · <b>T3a</b> = ลามเข้า <b>renal vein หรือแขนง segmental</b> หรือ <b>pelvicalyceal system</b> หรือ <b>perirenal และ/หรือ renal sinus fat</b> แต่<b>ไม่เลย Gerota's fascia</b> · <b>T3b</b> = thrombus ใน IVC ใต้กระบังลม · <b>T3c</b> = IVC เหนือกระบังลมหรือลุกผนัง IVC · <b>T4</b> = ทะลุ Gerota's fascia รวมทั้งลุก ipsilateral adrenal ต่อเนื่อง · หลักสำคัญ: <b>เมื่อลามออกนอกไตแล้ว ขนาดไม่ใช้กำหนด T</b> — ก้อน 6 cm ที่ลาม perinephric fat จึงเป็น <b>pT3a</b> และเมื่อ N0 M0 = <b>stage III</b> · ระบบ Robson (เก่า) เรียกการลาม perinephric fat ภายใน Gerota ว่า stage II ซึ่งเลิกใช้แล้ว และไม่เท่ากับ TNM stage II (T2 N0 M0) · ชีทหน้า 4 <b>\"Stage II มะเร็งลามออกมานอกไตแต่ยังอยู่ใน Gerota's space\"</b>",
 wrong={
  "A":"pT1b = ก้อน &gt;4–7 cm <b>จำกัดอยู่ในไต</b> — ขนาด 6 cm ตรง แต่ก้อนนี้ทะลุ capsule เข้า fat แล้วจึงขึ้นเป็น T3a ไม่ว่าขนาดเท่าไร · จะถูกถ้าชาย 58 ปีผ่าตัดก้อน RCC 6 cm ที่ capsule ยังสมบูรณ์ ไม่ลุก perinephric fat ไม่ลุก renal sinus fat หรือ renal vein",
  "B":"pT2a = ก้อน &gt;7–10 cm ที่จำกัดในไต (จึงอยู่ใน Gerota ด้วย) — 'อยู่ใน Gerota' เป็นเกณฑ์ของ Robson II ในชีทเก่า ไม่ใช่ TNM และก้อนนี้เพียง 6 cm และลุก fat แล้ว · จะถูกถ้าชาย 60 ปีผ่าตัดก้อน RCC 8.5 cm ที่จำกัดในไต capsule สมบูรณ์ ไม่ลุก fat หรือ renal vein",
  "C":"pT3b = tumor thrombus ลามเข้า IVC ใต้กระบังลม — ก้อนนี้ renal vein ไม่มี tumor · ต้องระบุระดับ thrombus ด้วย CT/MRI ก่อนผ่าเพราะเปลี่ยนวิธีผ่าตัด · จะถูกถ้าชาย 65 ปีมีก้อน RCC 9 cm ที่มี tumor thrombus จาก renal vein เข้า IVC ขึ้นไปถึงใต้ hepatic veins ต่ำกว่ากระบังลม",
  "E":"pT4 = ทะลุ Gerota's fascia หรือลุก ipsilateral adrenal แบบต่อเนื่อง — ก้อนนี้ Gerota ยังสมบูรณ์ การลาม fat ภายใน Gerota เป็นเพียง T3a · จะถูกถ้าชาย 63 ปีมีก้อน RCC ที่ทะลุ Gerota's fascia ลุกกล้ามเนื้อ psoas และผนังลำไส้ใหญ่ที่อยู่ติดกัน"},
 trap="ขนาด 6 cm ชวนให้ตอบ T1b ทันที และคำว่า Gerota ยังดีกับ 'stage II' จากตารางเก่าชวนให้คิดว่ายังจำกัด — ตัวแยก: ลามเข้า fat = T3a เสมอ ไม่ดูขนาด · T4 ต้องทะลุ Gerota หรือลุก adrenal ต่อเนื่อง",
 summary=["ลาม perinephric/renal sinus fat ภายใน Gerota = pT3a ไม่ว่าขนาดเท่าไร",
  "T1 ≤7 cm (1a ≤4, 1b &gt;4–7) · T2 &gt;7 cm (2a ≤10, 2b &gt;10) — เฉพาะที่จำกัดในไต",
  "T3a renal vein/segmental, pelvicalyceal, fat · T3b IVC ใต้กระบังลม · T3c เหนือกระบังลมหรือผนัง IVC",
  "T4 ทะลุ Gerota's fascia หรือลุก ipsilateral adrenal ต่อเนื่อง (adrenal แยกก้อน = M1)",
  "Stage: I = T1N0 · II = T2N0 · III = T3 หรือ N1 · IV = T4 หรือ M1",
  "Robson (ชีทเก่า): II = fat ใน Gerota · IIIA vein · IIIB LN — ห้ามใช้แทน TNM"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — TNM 8th (AJCC/UICC 2017) ที่ EAU Guidelines 2025 และ NCCN Kidney Cancer 2025 ใช้อยู่ จัดการลาม perinephric fat เป็น T3a โดยไม่ขึ้นกับขนาด · ชีทหน้า 4 ยังใช้ระบบ Robson ซึ่งจัดผู้ป่วยแบบเดียวกันเป็น stage II และแยก stage III เป็น vein (A) กับ LN (B) ซึ่งเลิกใช้แล้ว — ถ้าตอบตามชีทจะได้ 'stage II' ที่ไม่ตรงกับ TNM stage II (T2N0M0) จึงต้องตอบตามระบบปัจจุบัน",
 mnemonic="<b>'ออกนอกไต = ลืมขนาด: ไขมัน/vein = 3a · IVC ใต้กระบังลม = 3b · ทะลุ Gerota/adrenal = 4'</b>",
 guide="AJCC Cancer Staging Manual 8th ed. (2017) — Kidney; EAU Guidelines on Renal Cell Carcinoma 2025; NCCN Guidelines Kidney Cancer 2025",
 variants=["ก้อน RCC 3 cm ที่พยาธิพบลุก renal sinus fat → pT3a แม้ก้อนเล็ก (CT มักมองไม่ชัด) จึงต้องระวังขอบตัดเมื่อทำ partial nephrectomy",
  "ก้อน RCC ขั้วบนลุกเข้า adrenal ข้างเดียวกันโดยตรง → pT4 · ถ้าเป็นก้อนที่ adrenal แยกจากก้อนไต = M1",
  "ก้อน RCC 5 cm จำกัดในไต แต่ hilar LN 1 ต่อมมีมะเร็ง → pT1b N1 M0 = stage III"])

mk(Q, 70, ['s5'],
 stem="A 62-year-old man undergoes radical nephrectomy with regional lymphadenectomy for a 6-cm clear cell renal cell carcinoma. Pathology shows an ISUP grade 2 tumor confined to the kidney without sarcomatoid features, but 2 of 8 hilar lymph nodes contain metastatic carcinoma. Chest CT is clear. He asks how these findings affect his outlook. Which statement is most accurate?",
 opts=["Tumor thrombus in the vena cava precludes long-term survival","Patient age matters more than stage for survival","Nodal metastasis confers markedly worse survival","Stage I disease has a five-year survival below 50%","Granular or sarcomatoid features improve the outlook"],
 interp="ชาย 62 ปี RCC 6 cm grade 2 จำกัดในไต แต่ hilar LN 2/8 มีมะเร็ง (pT1b N1 M0 = stage III) → ถามข้อความเรื่องพยากรณ์โรค ต้องรู้ว่า stage/grade กำหนด prognosis และ LN involvement พยากรณ์แย่ชัดเจน",
 why="พยากรณ์ของ RCC แบ่งปัจจัยเป็น <b>anatomic</b> (TNM: ขนาด venous invasion LN metastasis) · <b>histologic</b> (ISUP/WHO grade, <b>sarcomatoid/rhabdoid</b>, necrosis, subtype) · <b>clinical</b> (PS, อาการ) · 5-year cancer-specific survival โดยประมาณ: <b>stage I ~90%+</b> · stage II ~75–80% · stage III ~55–65% · stage IV ~10–15% (ดีขึ้นในยุค IO) · <b>LN metastasis (N1) เป็นปัจจัยเสียที่แรงที่สุดตัวหนึ่ง</b> ผู้ป่วย N1M0 แม้ตัดออกหมดก็กลับเป็นซ้ำส่วนใหญ่ 5-year survival ราว 20–40% ในหลายชุดข้อมูล เพราะสะท้อนการกระจายทางระบบแล้ว · ต่างจาก <b>tumor thrombus ใน renal vein/IVC</b> ที่ถ้าไม่มี LN/mets และตัดออกหมด รอด 5 ปีได้ ~40–65% · หลังผ่าตัดใช้ <b>Leibovich score/UISS</b> แบ่ง risk เพื่อกำหนดการติดตาม และ N1 เป็นกลุ่มที่ได้ <b>adjuvant pembrolizumab</b> (KEYNOTE-564) · ชีทหน้า 5 <b>\"มะเร็งที่ลามเข้าต่อมน้ำเหลืองแล้วมีการพยากรณ์โรคที่ไม่ดี\"</b>",
 wrong={
  "A":"IVC thrombus เพิ่มความยากของการผ่าตัดแต่ไม่ได้ทำลายพยากรณ์ ถ้าไม่มี LN/mets และตัดออกหมด 5 ปีรอด ~40–65% — ชีทก็เขียนว่าเข้า vena cava ไม่สู้เปลี่ยนการทำนายโรคมากนัก · ไม่มีสถานการณ์ใดที่ thrombus ใน vena cava อย่างเดียวทำให้รอดระยะยาวไม่ได้ เพราะผู้ป่วยที่ผ่าเอา thrombus ออกหมดจำนวนมากรอดเกิน 5–10 ปี",
  "B":"อายุมีผลต่อ overall survival ผ่าน competing risk แต่การรอดจากมะเร็งไตถูกกำหนดโดย stage และ grade เป็นหลัก — nomogram หลัก (Leibovich, UISS, SSIGN) ไม่ใช้อายุเป็นตัวแปร · ไม่มีสถานการณ์ใดที่อายุสำคัญกว่า stage ในการทำนายการรอดจาก RCC เพราะ stage สะท้อนภาระและการกระจายของโรคโดยตรง",
  "D":"Stage I (T1N0M0) มี 5-year cancer-specific survival ~90–95% ในปัจจุบัน (ชีทเก่าให้ 60–80% ซึ่งต่ำกว่าปัจจุบัน) · ไม่มีสถานการณ์ใดที่ stage I RCC มีอัตรารอดจากมะเร็งที่ 5 ปีต่ำกว่า 50% เพราะโรคจำกัดในไตและผ่าตัดหายขาดได้เกือบทั้งหมด",
  "E":"Sarcomatoid (dedifferentiation) และ rhabdoid เป็นปัจจัยเสียที่แรง ส่วน 'granular cell' ในชีทเก่าก็พยากรณ์ด้อยกว่า clear cell well-differentiated · ไม่มีสถานการณ์ใดที่ sarcomatoid feature ทำให้พยากรณ์ดีขึ้น เพราะสัมพันธ์กับการโตเร็วและกระจาย แม้จะตอบสนองต่อ IO ดีกว่ายุค TKI ก็ตาม"},
 trap="ก้อนจำกัดในไต 6 cm grade 2 ทำให้คิดว่าพยากรณ์ดีแบบ stage I หรือจำว่า IVC thrombus แย่ที่สุด — ตัวแยก: N1 ยกเป็น stage III และเป็นตัวทำนายกลับเป็นซ้ำ/เสียชีวิตที่แรง ส่วน IVC thrombus ที่ตัดหมดพยากรณ์ดีกว่าที่คิด",
 summary=["LN metastasis (N1) = พยากรณ์แย่ชัดเจน · 5 ปีราว 20–40% แม้ตัดหมด (ชีท 0–30%)",
  "Stage I 5-year CSS ~90%+ · stage IV ~10–15% (ดีขึ้นในยุค IO)",
  "ปัจจัย: stage (T, N, M) · grade ISUP/WHO · sarcomatoid/rhabdoid · necrosis · PS",
  "IVC thrombus ไม่มี N/M ตัดหมด → 5 ปี ~40–65% (ชีท: ไม่สู้เปลี่ยนการทำนายโรคมากนัก)",
  "หลังผ่าตัด: Leibovich/UISS กำหนด follow-up · adjuvant pembrolizumab (KEYNOTE-564) ในกลุ่มเสี่ยงสูงรวม N1",
  "pT1b N1 M0 = stage III — N1 ยก stage แม้ T ต่ำ"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 5 เขียนตรงว่ามะเร็งลามต่อมน้ำเหลืองพยากรณ์ไม่ดี (5 ปี 0–30%) และการเข้า vena cava ไม่เปลี่ยนการทำนายมาก ซึ่งสอดคล้องหลักการปัจจุบัน · ตัวเลขชีทเก่าต่างจากปัจจุบัน: stage I 60–80% ขณะที่ปัจจุบัน ~90–95% (EAU Guidelines 2025) และชีทใช้ stage ตาม Robson · 'granular cell' ไม่ใช่ subtype ใน WHO 2022 แล้ว ปัจจุบันใช้ ISUP/WHO grade ร่วมกับ TNM 8th",
 mnemonic="<b>'ต่อมน้ำเหลืองติด = ติดลบ · IVC ตัดหมด = ยังมีหวัง'</b>",
 guide="EAU Guidelines on Renal Cell Carcinoma 2025; AJCC Cancer Staging Manual 8th ed. (2017); Choueiri TK et al. KEYNOTE-564 (N Engl J Med 2021;385:683-694)",
 variants=["หลัง radical nephrectomy ผลพยาธิ clear cell RCC มี sarcomatoid component 30% → พยากรณ์แย่ ติดตามถี่และพิจารณา adjuvant pembrolizumab",
  "RCC 7 cm มี tumor thrombus ใน IVC ใต้ตับ ไม่มี LN/mets ผ่าตัดเอาออกหมด → pT3b N0 พยากรณ์ยังค่อนข้างดี",
  "RCC 2.5 cm grade 1 จำกัดในไต partial nephrectomy margin negative → stage I ความเสี่ยงกลับเป็นซ้ำต่ำ ติดตามห่างได้"])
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

F(61,
 interp="ชาย 82 ปี EF 25% ไม่ fit ผ่าตัดใหญ่ ก้อน RCC 2.5 cm exophytic ห่าง collecting system ไม่กระจาย และเลือกรักษา → ถามการรักษา ใช้เกณฑ์ thermal ablation (unfit · ≤3 cm · ไม่ใกล้ collecting system)",
 why="Small renal mass <b>cT1a</b> (≤4 cm) มาตรฐานคือ <b>partial nephrectomy</b> แต่ EF 25% กับหัวใจล้มเหลวกำเริบบ่อยทำให้การดมยาและผ่าตัดใหญ่เสี่ยงเกินประโยชน์ · ทางที่ทำลายก้อนได้โดยไม่ผ่าตัดคือ <b>percutaneous thermal ablation</b> ใต้ CT/US — <b>cryoablation</b> (ice ball) หรือ <b>RFA/microwave</b> (ความร้อน) มักทำได้ภายใต้ sedation · ได้ผลดีเมื่อก้อน <b>≤3 cm</b> <b>exophytic</b> และ<b>ห่าง collecting system/hilum</b> เพราะความร้อน/เย็นทำลาย urothelium จน urine leak หรือ stricture และหลอดเลือดใหญ่พาความร้อนออก (heat-sink) ทำให้ไหม้ไม่หมด · EAU 2025 ให้ <b>biopsy ก่อนหรือขณะ ablation</b> · local recurrence สูงกว่าผ่าตัดเล็กน้อยแต่ทำซ้ำได้ CSS ใกล้เคียงกัน · สไลด์หน้า 33 ลายมือท้าย Thermal ablative therapy <b>\"ถ้า [สัญลักษณ์รูปคน = pt] ไม่ fit พอ Sx , ก้อน ≤ 3 cm, ไม่ใกล้ collecting system\"</b>",
 w_A="Open radical nephrectomy เอาไตทั้งข้างพร้อม Gerota's fascia ใช้กับก้อนใหญ่ — ก้อน 2.5 cm ไม่ต้องเสียไตทั้งข้าง และแผลเปิดใหญ่เสี่ยงที่สุดใน EF 25% · จะถูกถ้าชาย 60 ปีแข็งแรง มีก้อน RCC 11 cm กินกลางไตถึง hilum ไม่กระจาย",
 w_B="Robotic partial nephrectomy คือมาตรฐานของ cT1a ในผู้ที่ผ่าตัดได้ แต่ต้องดมยาสลบ ใช้ pneumoperitoneum และหนีบ hilum ซึ่งเสี่ยงสูงในหัวใจล้มเหลวรุนแรง · จะถูกถ้าชาย 55 ปีไม่มีโรคร่วม มีก้อน RCC 2.5 cm exophytic ที่ขั้วล่างไตซ้าย",
 w_C="Active surveillance เหมาะกับ small renal mass ในผู้สูงอายุ comorbid สูงเพราะก้อนโตช้า แต่ผู้ป่วยในโจทย์เลือกรักษาหลังได้รับคำปรึกษา และ ablation เสี่ยงต่ำ · จะถูกถ้าชาย 82 ปี EF 25% ก้อน 2.5 cm เท่ากัน แต่เลือกเฝ้าติดตาม",
 w_D="Sunitinib เป็น TKI ของ metastatic RCC (ยาเดี่ยวเมื่อให้ IO ไม่ได้) ไม่มีบทบาทกับก้อนเฉพาะที่ และผลข้างเคียงความดันสูง/หัวใจล้มเหลวอันตรายใน EF ต่ำ · จะถูกถ้าชาย 70 ปีปลูกถ่ายตับ มี clear cell RCC กระจายไปปอด ใช้ IO ไม่ได้",
 trap="เห็น RCC แล้วเลือกผ่าตัดโดยไม่ดู fitness หรือเห็นผู้สูงอายุ comorbid แล้วเลือก AS ทันทีโดยไม่อ่านว่าผู้ป่วยเลือกรักษา — ตัวแยก: unfit + ก้อน ≤3 cm exophytic ห่าง collecting system + ต้องการรักษา = thermal ablation",
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ครบเงื่อนไขในลายมือสไลด์หน้า 33 (ไม่ fit, ≤3 cm, ไม่ใกล้ collecting system) และผู้ป่วยเลือกรักษาจึงตัด AS · EAU 2025 และ AUA 2021 ให้ thermal ablation เป็นทางเลือกของ cT1a ใน comorbid สูง และให้ biopsy ก่อน")
Q['61']['variants'] = Q['61']['variants'][:3]

F(62,
 why="<b>Imperative indication</b> ของ nephron-sparing surgery คือเมื่อ radical nephrectomy จะทำให้<b>ต้องฟอกไต</b>: <b>ไตข้างเดียว</b> (anatomical หรือ functional) และ<b>ก้อนสองข้าง</b> (bilateral, VHL) · <b>relative</b> = ไตอีกข้างมีโรคที่อาจเสื่อม (DM, HT, นิ่ว, hereditary RCC) · <b>elective</b> = ไตอีกข้างปกติ · ก้อน 4.5 cm = <b>cT1b</b> ซึ่งแม้ไตปกติสองข้าง EAU 2025 ก็ให้ partial ถ้าทำได้ทางเทคนิค ในไตข้างเดียวยิ่งต้องพยายาม partial · ผลมะเร็ง <b>partial ≈ radical ใน T1</b> แลกกับเลือดออก/urine leak มากขึ้นเล็กน้อย และต้องติดตาม creatinine/proteinuria หลังผ่าตัด · ผ่าตัดไม่ได้และก้อนเล็ก → thermal ablation เป็นทางเลือก · ชีทหน้า 4 <b>\"ถ้ามีมะเร็งทั้งสองข้าง หรือไตเสียไป 1 ข้างไม่สามารถจะตัดไตที่เป็นมะเร็งออกทั้งข้างได้ อาจต้องใช้ nephron sparing surgery\"</b>",
 w_A="Radical nephrectomy ในไตข้างเดียวทำให้ anephric ต้อง<b>ฟอกไตตลอดชีวิต</b> ทั้งที่ partial ให้ผลมะเร็งเทียบเท่าใน cT1 · จะถูกถ้าชายไตข้างเดียวมีก้อน RCC 14 cm แทนที่เนื้อไตเกือบทั้งหมด ลามเข้า renal vein ไม่มีเนื้อไตเหลือพอให้ทำ partial",
 w_B="Radical nephrectomy ร่วมเอา adrenal และ LN ใช้เมื่อก้อนลุก adrenal หรือ LN โต — ในไตข้างเดียวทำให้ anephric และก้อนนี้ไม่มี LN โต · จะถูกถ้าชายไตอีกข้างปกติ มีก้อน 10 cm ขั้วบนไตซ้ายลุก adrenal และมี hilar LN โต ไม่มี metastasis",
 w_D="Simple nephrectomy ตัดเฉพาะไตไม่เอา Gerota's fascia ใช้กับไตไม่ทำงานจากโรคไม่ร้าย ไม่ใช่การผ่าตัดมะเร็ง และยังเอาไตข้างเดียวออก · จะถูกถ้าหญิง 50 ปีไตขวาไม่ทำงาน (split function 3%) จาก staghorn stone ติดเชื้อซ้ำ ไตซ้ายปกติ",
 w_E="Nephroureterectomy with bladder cuff เป็นมาตรฐานของ UTUC ไม่ใช่ก้อนเนื้อไต และในไตข้างเดียวก็ทำให้ฟอกไต · จะถูกถ้าชาย 68 ปีไตสองข้างปกติ มี high-grade urothelial carcinoma 3 cm ใน renal pelvis จาก ureteroscopic biopsy",
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 4 ให้ nephron sparing surgery เมื่อมะเร็งสองข้างหรือไตเสียหนึ่งข้าง สไลด์หน้า 33 ลายมือ 'โอกาสไตวาย ↓' · ชีทสงวน partial ไว้เฉพาะกรณีจำเป็น แต่ EAU 2025 ให้ partial เป็นมาตรฐานของ T1a และ T1b ถ้าทำได้")

F(63,
 interp="ชาย 88 ปี COPD ใช้ออกซิเจน หัวใจล้มเหลว CKD 4 ก้อนไต solid 2 cm ไม่มีอาการ ไม่กระจาย → ถามการดูแลเริ่มต้น ใช้หลัก small renal mass โตช้า + ความเสี่ยงตายจากโรคร่วมสูงกว่ามะเร็ง = active surveillance",
 why="Small renal mass (≤4 cm) ส่วนใหญ่<b>โตช้า</b> ~<b>2–3 mm/ปี</b> ราว 20–30% เป็นเนื้องอกไม่ร้าย และโอกาสกระจายระหว่างเฝ้าติดตามต่ำมาก (~1–2%) ขณะที่ผู้สูงอายุ comorbid สูงมี<b>ความเสี่ยงเสียชีวิตจากโรคร่วม (competing risk) สูงกว่าจากมะเร็ง</b>หลายเท่า · AUA 2021: เมื่อความเสี่ยงของการรักษาหรือ competing risk สูงกว่าประโยชน์ทางมะเร็ง ให้ <b>active surveillance</b> เป็นทางแรก (ยิ่งก้อน &lt;2 cm ยิ่งเหมาะ) · EAU 2025: AS (± biopsy) ในผู้สูงอายุ/comorbid หรือ life expectancy สั้น · <b>AS ≠ ไม่ทำอะไร</b>: imaging ทุก 3–6 เดือนในปีแรกแล้วห่างขึ้น เปลี่ยนเป็นรักษาเมื่อ progression · CKD 4 ยิ่งต้องเลี่ยงการเสียเนื้อไต และดมยาใน COPD ที่ใช้ออกซิเจนเสี่ยงสูง · สไลด์หน้า 34 ไฮไลต์ <b>\"Old age, high comorbidities\"</b> และลายมือเหนือคำว่า renal <b>\"โตช้า\"</b>",
 w_B="Laparoscopic radical nephrectomy เอาไตทั้งข้าง เหมาะกับก้อนใหญ่ — ก้อน 2 cm ใน CKD 4 จะทำให้ต้องฟอกไต และดมยาใน COPD ใช้ออกซิเจนเสี่ยงสูง · จะถูกถ้าชาย 62 ปีแข็งแรง ไตอีกข้างปกติ มีก้อน RCC 9 cm กินกลางไตถึง hilum ไม่กระจาย",
 w_C="Robotic partial nephrectomy = มาตรฐานของก้อน &lt;4 cm ในผู้ที่ผ่าตัดได้ — ราย&#8203;นี้ความเสี่ยงจากดมยาและหนีบหลอดเลือดไตใน CKD 4 สูงกว่าประโยชน์ · จะถูกถ้าหญิง 50 ปีไม่มีโรคร่วม พบก้อน solid enhance 2 cm ที่ขั้วบนไตขวา",
 w_D="RFA เป็นทางเลือกในผู้ unfit ก้อน ≤3 cm เมื่อผู้ป่วยต้องการรักษาหรือก้อนโตเร็ว — ก้อน 2 cm ไม่มีอาการ AS ปลอดภัยกว่า · จะถูกถ้าชาย 80 ปีหัวใจล้มเหลว unfit ก้อน RCC 2.5 cm exophytic ห่าง collecting system และขอรักษาทันที",
 w_E="Pembrolizumab ใช้ใน metastatic RCC (ร่วม TKI) หรือ adjuvant หลัง nephrectomy ในกลุ่มเสี่ยงสูง ไม่ใช้กับก้อนเล็กที่ยังไม่ผ่าตัด · จะถูกถ้าชาย 58 ปีหลัง radical nephrectomy ผล clear cell RCC pT3a grade 4 ไม่กระจาย (KEYNOTE-564)",
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงกับสไลด์หน้า 34 ทุกองค์ประกอบ และลายมือ 'โตช้า' คือเหตุผลของ AS · AUA 2021 และ EAU 2025 สนับสนุน AS เมื่อ competing risk สูง · สไลด์ไม่ได้ให้เกณฑ์ progression เป็นตัวเลข จึงใช้ guideline (โต &gt;5 mm/ปี หรือ &gt;4 cm)")
RP(63, 'summary', "AUA 2021: ก้อน &lt;2 cm → AS เป็นหลัก · AS เมื่อความเสี่ยงการรักษาสูงกว่าประโยชน์", "AUA 2021: AS เมื่อความเสี่ยงการรักษา/competing risk สูงกว่าประโยชน์ · ยิ่งก้อน &lt;2 cm ยิ่งเหมาะ")

RP(64, 'why', "· ข้อมูล DISSRM: เมื่อรักษาตามเกณฑ์นี้ ผลมะเร็งไม่แย่กว่าการรักษาทันที ", "")
F(64,
 w_A="ขนาดคงที่ 2 ปีบ่งว่าก้อนโตช้ามาก เป็นเหตุผลให้ AS ต่อ · ไม่มีสถานการณ์ใดที่ขนาดคงที่เป็นเหตุให้เปลี่ยนเป็นการรักษา เพราะเกณฑ์ progression (โตเร็ว ใหญ่เกิน 4 cm มีอาการ) ไม่มีข้อใดเกิดจากก้อนที่ไม่เปลี่ยนแปลง",
 w_B="โต 2 mm ใน 1 ปีอยู่ในอัตราปกติของ small renal mass ไม่ถึงเกณฑ์ &gt;5 mm/ปี และ 2.4 cm ยังห่างจาก 4 cm · ไม่มีสถานการณ์ใดที่การโตจาก 2.2 เป็น 2.4 cm ใน 1 ปีเป็นเกณฑ์เริ่มรักษาโดยตัวมันเอง เพราะต่ำกว่าทั้งเกณฑ์อัตราโตและขนาด",
 w_C="Bosniak I คือ simple cyst ผนังบาง ไม่มี septa ไม่ enhance โอกาสเป็นมะเร็ง ~0% ไม่ต้องติดตาม และไม่สะท้อนการลุกลามของก้อนที่เฝ้าดู · ไม่มีสถานการณ์ใดที่ simple cyst ใหม่ในไตอีกข้างเป็นเหตุให้รักษาก้อนที่อยู่ใน AS",
 w_D="Creatinine ขึ้นชั่วคราวหลังฉีดสีเป็น contrast-associated AKI ไม่ใช่การลุกลามของก้อน · ควรเปลี่ยนเป็น US หรือ MRI · ไม่มีสถานการณ์ใดที่ creatinine ขึ้นชั่วคราวจาก contrast เป็นเกณฑ์รักษาก้อนไต เพราะไม่ได้บอกพฤติกรรมเนื้องอก",
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 34 ให้หลัก 'Start treatment if tumor progression' แต่ไม่ได้นิยามเป็นตัวเลข จึงใช้เกณฑ์ AUA 2021, EAU 2025 และ DISSRM คือโต &gt;5 mm/ปี หรือ &gt;4 cm · ก้อนในโจทย์โต 9 mm ใน 1 ปี เกินความคลาดเคลื่อนการวัดชัดเจน")

F(65,
 interp="ชาย 58 ปี fully active (≈ ECOG 0) ก้อนไต 9 cm ตัดได้ + lung mets 3 ก้อนเล็ก → ถามการรักษา metastatic RCC ใช้หลักว่าในผู้ป่วยที่เลือกแล้ว cytoreductive nephrectomy ร่วม systemic therapy มีประโยชน์",
 why="Metastatic RCC <b>ไม่ตอบสนองต่อ chemotherapy และ RT แบบเดิม</b> หลักการคือ <b>systemic therapy (IO-based / targeted)</b> ร่วมกับ<b>ตัดก้อนหลัก (cytoreductive nephrectomy, CN)</b> ในผู้ป่วยที่เลือกแล้ว · ยุค interferon CN + IFN ยืดอายุ แต่ <b>CARMENA 2018</b> พบ sunitinib เดี่ยวไม่ด้อยกว่า CN + sunitinib ในกลุ่ม intermediate/poor ภาระโรคสูง → ปัจจุบัน<b>เลือกคน</b>: <b>PS ดี</b> ก้อนหลักตัดได้ <b>ภาระ metastasis ต่ำ</b> IMDC risk factor ไม่เกิน 1 (โรคกระจายตั้งแต่แรกนับ 'diagnosis-to-treatment &lt;1 ปี' เป็น 1 ข้อเสมอ) ไม่มี sarcomatoid → ได้ประโยชน์จาก CN ทั้ง<b>ทำทันที</b> หรือ<b>deferred</b> หลังยาตอบสนอง · ไม่ทำ CN ใน IMDC poor risk หรือ PS แย่ · สไลด์หน้า 35 ลายมือท้าย Surgery (cytoreductive surgery) <b>\"ผ่าได้ → ผ่า\"</b>",
 w_A="Best supportive care ใช้เมื่อ PS แย่มาก ภาระโรคสูง หรือผู้ป่วยไม่ต้องการรักษา — ผู้ป่วยในโจทย์ fully active ภาระโรคต่ำ · จะถูกถ้าชาย 80 ปีติดเตียง ECOG 4 มี RCC กระจายตับ ปอด กระดูก Hb ต่ำ calcium สูง และปฏิเสธการรักษาทุกชนิด",
 w_C="Gemcitabine-cisplatin เป็น chemo ของ urothelial carcinoma — clear cell RCC ดื้อ cytotoxic chemo · จะถูกถ้าชาย 66 ปีหลัง nephroureterectomy สำหรับ UTUC ผลพยาธิ pT3 N0 ไตที่เหลือทำงานดีพอให้ cisplatin (adjuvant ตาม POUT)",
 w_D="Renal artery embolization ใช้บรรเทา hematuria รุนแรงหรือปวดในผู้ที่ผ่าตัดไม่ได้ ไม่คุมโรคและไม่ยืดอายุ · จะถูกถ้าชาย 85 ปี ECOG 3 มี RCC ที่ผ่าตัดไม่ได้ เลือดออกในปัสสาวะจนต้องให้เลือดซ้ำ และปฏิเสธยารักษามะเร็ง",
 w_E="SBRT ต่อ lung nodules เป็น local therapy ของ oligometastasis แต่ก้อนหลัก 9 cm ยังอยู่ รักษาแค่ปอดไม่พอ · จะถูกถ้าชาย 65 ปีหลัง radical nephrectomy 5 ปี พบ lung metastasis 2 ก้อนเป็นตำแหน่งเดียวของโรค และผ่าตัดปอดไม่ได้",
 trap="จำว่า CARMENA แสดงว่า CN ไม่ช่วยจึงเลือกไม่ผ่า หรือคิดว่ามะเร็งกระจายรักษาได้แค่ประคับประคอง — ตัวแยก: PS ดี + ก้อนหลักตัดได้ + mets ภาระต่ำ = กลุ่มที่ได้ประโยชน์จาก CN ร่วมยา (CARMENA ศึกษากลุ่มภาระโรคสูง)",
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจปานกลางถึงสูง — ลายมือสไลด์หน้า 35 'ผ่าได้ → ผ่า' ตรงกับผู้ป่วย · แต่ลายมือกว้างเกิน: EAU 2025 และ NCCN 2025 หลัง CARMENA เลือกเฉพาะ PS ดี ภาระโรคต่ำ IMDC favourable หรือ intermediate 1 ข้อ ไม่ทำใน poor risk แม้ผ่าได้")

F(66,
 interp="ชาย 64 ปี clear cell RCC กระจายปอด/ตับหลังผ่าตัด 18 เดือน KPS 90 Hb ต่ำ 1 ปัจจัย = IMDC intermediate → ถาม first-line systemic ปัจจุบัน ใช้หลัก IO-based combination ไม่ใช่ hormone/BCG/IFN/chemo",
 w_A="Medroxyprogesterone เคยใช้ใน RCC ตามชีทเก่า อัตราตอบสนองต่ำมาก (&lt;5%) ไม่ยืดอายุ จึงเลิกใช้แล้ว · จะถูกถ้าหญิง 70 ปีมี low-grade endometrioid endometrial cancer กลับเป็นซ้ำในปอดเป็นก้อนเล็ก ไม่มีอาการ และ ER/PR positive",
 w_B="Gemcitabine-cisplatin เป็น chemo ของ urothelial carcinoma และ collecting duct carcinoma — clear cell RCC ดื้อ cytotoxic chemo · จะถูกถ้าชาย 50 ปีมี collecting duct carcinoma ของไตกระจายไปปอดและต่อมน้ำเหลืองหลายตำแหน่ง ไตทำงานดี",
 w_D="BCG เป็น immunotherapy ของ NMIBC — BCG แบบ active immunotherapy ใน RCC เป็นงานทดลองในชีทเก่าที่ไม่ได้ผล · ไม่มีสถานการณ์ใดที่ BCG เป็น first-line systemic ของมะเร็งที่กระจาย เพราะใช้ทางคลินิกเฉพาะที่ในกระเพาะปัสสาวะ",
 w_E="Interferon-α เคยเป็นมาตรฐาน first-line ของ RCC ยุค 1990s แต่ถูกแทนที่ด้วย TKI และ IO combination · จะถูกถ้าหญิงตั้งครรภ์ 30 ปีเป็น polycythemia vera ความเสี่ยงสูงที่ต้องลดเม็ดเลือด (ใช้ pegylated interferon alfa แทน hydroxyurea)",
 trap="ความเชื่อจากตำราเก่า (hormone, BCG, interferon) และคำว่า immunotherapy ชวนเลือก BCG หรือ IFN — ตัวแยก: immunotherapy ของ RCC ปัจจุบัน = immune checkpoint inhibitor ร่วม TKI และ clear cell RCC ไม่ตอบสนองต่อ chemo/hormone",
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — immunotherapy + targeted therapy ในสไลด์หน้า 35 ปัจจุบันคือ IO + TKI ที่ EAU 2025 ให้ first-line ทุก risk group · ชีทหน้า 4 ให้ hormone และ BCG/interferon ซึ่งล้าสมัย — 'immunotherapy' ในชีทกับสไลด์คนละอย่าง")
RP(66, 'why', " (anti-PD-1, anti-CTLA-4)", "")
RP(66, 'why', "· TKI เดี่ยวสงวนไว้เมื่อให้ IO ไม่ได้ · immunotherapy ยุคเก่า (IFN-α, high-dose IL-2) และ hormone ถูกแทนที่แล้ว ", "")

F(67,
 interp="ชาย 55 ปี ก้อนสีข้างขวาคลำได้ น้ำหนักลด hematuria · CT ก้อนไตขวา 15 cm enhance ไม่สม่ำเสมอ ไม่มีไขมัน → ถาม dx + การรักษา: ก้อนไต solid enhance ในผู้ใหญ่ = RCC ก้อนใหญ่ = radical nephrectomy",
 why="ก้อนไต <b>solid ที่ enhance และไม่มีไขมัน</b>ในผู้ใหญ่ ถือเป็น <b>RCC จนกว่าจะพิสูจน์ได้ว่าไม่ใช่</b> · ก้อนใหญ่มักเนื้อไม่สม่ำเสมอจาก<b>เนื้อตายและเลือดออก</b> คลำได้ที่สีข้าง และมีน้ำหนักลด · ปัจจุบันส่วนใหญ่พบโดยบังเอิญ triad ปวดสีข้าง + hematuria + ก้อน พบเพียง ~6–10% และมักบ่งโรคลุกลาม · 15 cm จำกัดในไต = <b>cT2b</b> (&gt;10 cm) → <b>radical nephrectomy</b> = gold standard: เอาไตพร้อม <b>perirenal fat และ Gerota's fascia en bloc</b> · <b>early vascular control</b> ผูก renal artery ก่อน vein · เอา adrenal เมื่อก้อนลุกหรือภาพผิดปกติ · LND เมื่อ LN โต · ก้อนใหญ่ใต้ตับมักเลือก <b>open approach</b> · ไม่ต้อง biopsy ก่อนในผู้ที่ผ่าตัดได้เพราะไม่เปลี่ยนการรักษา · สไลด์หน้า 37 ลายมือบนภาพผู้ป่วยนอนตะแคงชี้ท้องที่โป่ง <b>\"คลำก้อนได้\"</b>",
 w_A="AML เป็น hamartoma CT เห็น<b>ไขมันค่าติดลบ</b> ไม่ทำให้น้ำหนักลด · embolization ใช้กับ AML ที่เลือดออกหรือเสี่ยงแตก · จะถูกถ้าหญิง 38 ปี tuberous sclerosis ก้อนไต 7 cm มีไขมันชัด ปวดสีข้างเฉียบพลันจากเลือดออกรอบไต hemodynamic คงที่",
 w_B="UTUC เกิดจากเยื่อบุ renal pelvis/ureter ภาพเป็น filling defect ใน collecting system ไม่ใช่ก้อนเนื้อไตใหญ่ · จะถูกถ้าชาย 70 ปีสูบบุหรี่ gross hematuria CTU พบ filling defect 3 cm ใน renal pelvis ขวา biopsy เป็น urothelial carcinoma",
 w_C="Wilms tumor เป็นมะเร็งไตของเด็ก 1–5 ปี พบน้อยมากในผู้ใหญ่ · SIOP ให้ chemo ก่อนผ่าตัด (COG ผ่าตัดก่อน) · จะถูกถ้าเด็ก 3 ปีในศูนย์ที่ใช้ SIOP protocol มีก้อนท้องขวา CT พบก้อนจากไตลักษณะ claw sign ไม่มี calcification",
 w_E="Renal abscess มีไข้ WBC สูง pyuria ภาพเป็น collection ขอบ enhance ตรงกลางไม่ enhance ไม่ใช่ก้อน solid · จะถูกถ้าหญิงเบาหวานไข้สูง 1 สัปดาห์ pyuria CT พบ collection 5 cm rim enhancement ในไตขวา ไม่ดีขึ้นหลัง antibiotic 48 ชั่วโมง",
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 36 เป็น CT ก้อนไตขวาใหญ่ใต้ตับดันลำไส้ หน้า 37 ลายมือ 'คลำก้อนได้' และภาพยกไตทั้งก้อนออก ตรงกับ EAU 2025 · ชีทฉบับเก่าว่า triad พบ 67% ซึ่งไม่ตรงปัจจุบัน (~6–10%) — ก้อนคลำได้แบบในภาพเป็นข้อยกเว้นในยุค imaging")

F(68,
 why="กระดูกเป็นตำแหน่งกระจายที่พบบ่อยรองจากปอดของ RCC (~30% ของ metastatic RCC) ลักษณะ<b>เกือบทั้งหมดเป็น osteolytic</b> — กระดูกถูกกินเป็นรู มักมี <b>soft-tissue mass</b> และ <b>hypervascular</b> · เซลล์มะเร็งกระตุ้น osteoclast (RANKL/PTHrP) ขณะสร้างกระดูกใหม่น้อย จึง <b>bone scan อาจ false negative</b> ควรใช้ CT/MRI · ผลที่ตามมา: ปวด pathologic fracture cord compression hypercalcemia · การดูแล: <b>palliative RT</b> ลดปวดได้ดี — RCC ค่อนข้างดื้อ conventional fractionation จึงนิยม <b>SBRT/single high dose</b> · <b>denosumab/zoledronic acid</b> ลด SRE · ผ่าตัดยึดกระดูกเมื่อหักหรือเสี่ยงหัก โดย<b>embolize ก่อน</b>เพราะเลือดออกมาก · ทั้งหมดร่วม systemic IO-based therapy · สไลด์หน้า 38 ลายมือเหนือภาพขวา <b>\"bone metas. → osteolytic lesion\"</b>",
 w_A="Osteoblastic metastasis ที่ตอบสนองต่อ ADT คือลักษณะของ<b>มะเร็งต่อมลูกหมาก</b> ไม่ใช่ RCC · จะถูกถ้าชาย 72 ปี PSA 250 ng/mL ปวดหลัง CT และ bone scan พบรอยโรค sclerotic หลายตำแหน่งที่เชิงกรานและกระดูกสันหลัง",
 w_C="Myeloma ทำ lytic lesion แบบ punched-out ได้ แต่มี M-protein ซีด calcium สูง — ผู้ป่วยมี RCC อยู่แล้วจึงนึกถึง metastasis · จะถูกถ้าชาย 68 ปีซีด calcium และ creatinine สูง SPEP พบ M-spike และ X-ray กะโหลกเป็น punched-out lesions",
 w_D="Chondrosarcoma เป็นมะเร็งกระดูกปฐมภูมิ รักษาด้วย wide resection — ผู้ที่มี RCC ต้องนึกถึง metastasis ก่อน · จะถูกถ้าชาย 50 ปีไม่มีประวัติมะเร็ง ก้อนที่ iliac bone มี ring-and-arc calcification และ biopsy เป็น chondrosarcoma",
 w_E="Paget disease ทำให้กระดูกหนา ใหญ่ trabeculae หยาบ ALP สูง ไม่มี soft-tissue mass และไม่สัมพันธ์กับ RCC · จะถูกถ้าชาย 72 ปีปวดสะโพก ALP สูงโดยตับปกติ X-ray เชิงกรานพบ cortical thickening และ coarse trabeculae ไม่มีประวัติมะเร็ง",
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 38 แสดง iliac bone ถูกทำลายเป็นรูพร้อมลายมือ 'bone metas. → osteolytic lesion' ตรงตัว · palliative RT สไลด์ไม่ได้ระบุ แต่ EAU 2025 สนับสนุน RT (single high dose คุมเฉพาะที่ได้ดีกว่า) ร่วม bone-targeted agent")

F(69,
 interp="ก้อน RCC 6 cm ลามผ่าน capsule เข้า perinephric fat แต่ Gerota ยังดี ไม่มี vein/adrenal/LN/mets → ถาม pT ตาม TNM ปัจจุบัน: ลาม fat = T3a ไม่ขึ้นกับขนาด (ล่อด้วย 6 cm → T1b และ Robson stage II)",
 w_A="pT1b = ก้อน &gt;4–7 cm <b>จำกัดในไต</b> — 6 cm ตรง แต่ก้อนนี้ทะลุ capsule เข้า fat แล้วจึงเป็น T3a · จะถูกถ้าชาย 58 ปีผ่าตัดก้อน RCC 6 cm ที่ capsule สมบูรณ์ ไม่ลุก perinephric fat, renal sinus fat หรือ renal vein",
 w_B="pT2a = ก้อน &gt;7–10 cm จำกัดในไต — 'อยู่ใน Gerota' เป็นเกณฑ์ Robson II ในชีทเก่า ไม่ใช่ TNM และก้อนนี้ 6 cm ลุก fat แล้ว · จะถูกถ้าชาย 60 ปีผ่าตัดก้อน RCC 8.5 cm จำกัดในไต capsule สมบูรณ์ ไม่ลุก fat หรือ renal vein",
 w_C="pT3b = tumor thrombus เข้า IVC ใต้กระบังลม — ก้อนนี้ renal vein ไม่มี tumor · จะถูกถ้าชาย 65 ปีก้อน RCC 9 cm มี tumor thrombus จาก renal vein เข้า IVC ถึงใต้ hepatic veins ต่ำกว่ากระบังลม",
 w_E="pT4 = ทะลุ Gerota's fascia หรือลุก ipsilateral adrenal ต่อเนื่อง — ก้อนนี้ Gerota สมบูรณ์ การลาม fat ภายใน Gerota เป็นเพียง T3a · จะถูกถ้าชาย 63 ปีก้อน RCC ทะลุ Gerota's fascia ลุกกล้ามเนื้อ psoas และผนังลำไส้ใหญ่ที่ติดกัน",
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — TNM 8th ที่ EAU 2025 และ NCCN 2025 ใช้ จัดการลาม perinephric fat เป็น T3a ไม่ขึ้นกับขนาด · ชีทหน้า 4 ใช้ระบบ Robson ที่เรียกแบบเดียวกันว่า stage II ซึ่งเลิกใช้แล้ว — 'stage II' ตามชีทไม่ตรงกับ TNM stage II (T2N0M0)")

RP(70, 'why', "· หลังผ่าตัดใช้ <b>Leibovich score/UISS</b> แบ่ง risk เพื่อกำหนดการติดตาม และ N1 เป็นกลุ่มที่ได้", "· N1 เป็นกลุ่มที่ได้")
F(70,
 w_A="IVC thrombus เพิ่มความยากของการผ่าตัดแต่ไม่ทำลายพยากรณ์ ถ้าไม่มี LN/mets และตัดหมด 5 ปีรอด ~40–65% · ไม่มีสถานการณ์ใดที่ thrombus ใน vena cava อย่างเดียวทำให้รอดระยะยาวไม่ได้ เพราะรายที่ตัดหมดจำนวนมากรอดเกิน 5 ปี",
 w_B="อายุมีผลต่อ overall survival ผ่าน competing risk แต่การรอดจากมะเร็งไตกำหนดโดย stage และ grade · ไม่มีสถานการณ์ใดที่อายุสำคัญกว่า stage ในการทำนายการรอดจาก RCC เพราะ stage สะท้อนภาระและการกระจายโดยตรง",
 w_D="Stage I (T1N0M0) มี 5-year CSS ~90–95% ในปัจจุบัน (ชีทเก่าให้ 60–80%) · ไม่มีสถานการณ์ใดที่ stage I RCC มีอัตรารอดจากมะเร็งที่ 5 ปีต่ำกว่า 50% เพราะโรคจำกัดในไตและผ่าตัดหายขาดได้เกือบทั้งหมด",
 w_E="Sarcomatoid และ rhabdoid เป็นปัจจัยเสียที่แรง ส่วน 'granular cell' ในชีทเก่าก็พยากรณ์ด้อยกว่า clear cell well-differentiated · ไม่มีสถานการณ์ใดที่ sarcomatoid ทำให้พยากรณ์ดีขึ้น เพราะสัมพันธ์กับการโตเร็วและกระจาย",
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 5 เขียนตรงว่ามะเร็งลามต่อมน้ำเหลืองพยากรณ์ไม่ดี และการเข้า vena cava ไม่เปลี่ยนการทำนายมาก · ตัวเลขชีทเก่าต่างจากปัจจุบัน: stage I 60–80% ขณะที่ EAU 2025 ~90–95% · 'granular cell' ไม่ใช่ subtype ใน WHO 2022 แล้ว")
save(Q, OUT)
