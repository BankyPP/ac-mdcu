import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r01.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 1, [3, 's3'],
stem="A 58-year-old man with poorly controlled type 2 diabetes presents with 6 days of fever to 39.5 °C, chills, and right flank pain. He has right costovertebral angle tenderness. Urinalysis shows numerous white blood cells and bacteria. Contrast-enhanced CT shows a 4-cm round, low-attenuation lesion in the right kidney with a thick enhancing rim and perinephric fat stranding; no fat or calcification is seen. What is the most likely diagnosis?",
opts=["Necrotic renal cell carcinoma","Renal abscess","Xanthogranulomatous pyelonephritis","Acute focal pyelonephritis","Primary renal lymphoma"],
interp="ชาย DM คุมไม่ดี ไข้สูงหนาวสั่น ปวดสีข้าง CVA tenderness ปัสสาวะมี WBC + bacteria · CT ก้อนน้ำ rim enhance + fat stranding → ถามวินิจฉัย · ต้องใช้หลักว่าก้อนไตไม่ได้เป็น tumor เสมอ inflammatory process แสดงเป็น mass-like lesion ได้",
why="การประเมินก้อนไตทุกก้อนต้องถามก่อนว่าเป็น<b>กระบวนการอักเสบหรือเนื้องอก</b> — ราย&#8203;นี้มี<b>ไข้สูง หนาวสั่น CVA tenderness pyuria + bacteriuria</b> ร่วมกับ<b>เบาหวาน</b> และ CT เป็นก้อน<b>ภายในเป็นน้ำ ผนังหนา enhance เป็นวง (rim enhancement)</b> + <b>perinephric fat stranding</b> = <b>renal abscess</b> · กลไกส่วนใหญ่เป็น<b>ascending infection</b> (E. coli, Klebsiella) จาก pyelonephritis ที่ลุกลามเป็นหนอง (hematogenous S. aureus พบน้อยกว่า) · ในไทยผู้ป่วย DM ที่มีฝีหลายอวัยวะ (ไต ม้าม ตับ ต่อมลูกหมาก) ต้องนึกถึง<b>melioidosis</b> · รักษา: IV antibiotic · ก้อน &lt;3 cm มักหายด้วยยา ก้อนใหญ่กว่า ~3–5 cm หรือไม่ดีขึ้นใน 48–72 ชม. → <b>percutaneous drainage</b> · ตามภาพจนก้อนหายเพราะ RCC เนื้อตายเลียนแบบได้ · สไลด์หน้า 3 ลายมือเหนือ Inflammatory <b>\"อาจแสดงเป็น mass-like lesion\"</b> และชีทหน้า 3 <b>\"Renal abscess จะมีประวัติการอักเสบ ผู้ป่วยมักเป็นเบาหวานหรือมีการอักเสบที่ไต และมักจะพบเม็ดโลหิตขาวในปัสสาวะ\"</b>",
wrong={
"A":"Necrotic RCC: ก้อนใหญ่ที่เนื้อตายตรงกลางดูเป็นน้ำล้อมผนังหนา และมีไข้แบบ paraneoplastic ได้ — แต่ไม่ทำให้ pyuria + bacteriuria + CVA tenderness และผนังมักหนาไม่สม่ำเสมอมี solid nodule enhance · จะถูกถ้าชาย 62 ปีน้ำหนักลด ไข้ต่ำ ๆ ปัสสาวะปกติ CT พบก้อนไต 8 cm ผนังหนาไม่เรียบมี nodule enhance ตรงกลางเนื้อตาย",
"C":"XGP เป็นการอักเสบเรื้อรังที่เกือบทั้งหมดมี<b>นิ่ว staghorn</b>อุดตัน ไตโตไม่ทำงาน calyces ขยายรอบนิ่ว (bear paw sign) — ราย&#8203;นี้ไม่มีนิ่วหรือ calcification และเป็นก้อนเดียวในไตที่ยังทำงาน · จะถูกถ้าหญิง 50 ปี UTI ซ้ำเรื้อรัง น้ำหนักลด CT พบนิ่ว staghorn ไตซ้ายโต ไม่ขับสี calyces ขยายแบบ bear paw",
"D":"Acute focal pyelonephritis (lobar nephronia) คือเนื้อไตอักเสบเฉพาะที่ที่ยังไม่เป็นหนอง CT เห็นบริเวณรูปลิ่ม enhance ลดลง ขอบไม่ชัด <b>ไม่มีของเหลวตรงกลางหรือผนัง rim enhance</b> — เป็นระยะก่อน abscess · จะถูกถ้าหญิง 30 ปีไข้ ปวดสีข้าง pyuria CT พบบริเวณรูปลิ่ม enhance ลดลงในไตขวา ไม่มีก้อนน้ำหรือผนังหุ้ม",
"E":"Primary renal lymphoma พบน้อยมาก (ส่วนใหญ่ไตถูกลามจาก systemic NHL) CT เป็นก้อน solid เนื้อเดียว enhance น้อย ไม่มีผนังหุ้มหนอง มีไข้แบบ B symptoms ได้แต่ไม่มี pyuria · จะถูกถ้าชาย 60 ปีไข้ เหงื่อออกกลางคืน น้ำหนักลด CT พบก้อน solid enhance น้อยในไตข้างเดียว ไม่มีต่อมน้ำเหลืองโตที่อื่น biopsy เป็น DLBCL"},
trap="เห็น 'ก้อนในไต' ในชายวัยกลางคนแล้วกระโดดไป RCC — ตัวแยกคือบริบทติดเชื้อครบชุด: ไข้สูงหนาวสั่น + DM + pyuria + CVA tenderness + rim enhancement/fat stranding · ก้อนไตต้องแยก inflammatory vs tumor ก่อนเสมอ",
summary=["ก้อนไตต้องแยก 3 คู่: benign vs malignant · inflammatory vs tumor · cystic vs solid — inflammatory (abscess) แสดงเป็น mass-like lesion ได้",
"Renal abscess: ไข้สูง หนาวสั่น ปวดสีข้าง + DM/ภูมิต่ำ + pyuria · CT ก้อนน้ำ rim enhance + perinephric stranding",
"เชื้อ: ascending gram-negative (E. coli, Klebsiella) เป็นหลัก · hematogenous S. aureus · ไทย: DM + ฝีหลายอวัยวะ → melioidosis",
"รักษา: IV antibiotic · &lt;3 cm มักหายด้วยยา · ใหญ่กว่า ~3–5 cm หรือไม่ดีขึ้น 48–72 ชม. → percutaneous drainage",
"แยก: XGP = staghorn + ไตไม่ทำงาน + bear paw · focal pyelonephritis = รูปลิ่มไม่มีหนอง · necrotic RCC = ผนังหนาไม่เรียบมี nodule ไม่มี pyuria",
"ตามภาพจนก้อนหายเสมอ — ถ้าไม่ยุบต้องคิดถึง RCC ที่ติดเชื้อ/เนื้อตาย"],
opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ไข้สูง DM pyuria CVA tenderness และ rim enhancement เป็นภาพ abscess ชัด ไม่มีนิ่ว (ตัด XGP) และมีผนังหุ้มหนอง (ตัด focal pyelonephritis) · สไลด์หน้า 3 และชีทหน้า 3 สอดคล้องกัน ชีทฉบับเก่าแต่ส่วนนี้ยังถูก · เกณฑ์ขนาดเจาะระบาย (~3–5 cm) มาจาก Campbell-Walsh-Wein 13e ไม่ได้อยู่ในสไลด์",
mnemonic="<b>'ก้อนไต + ไข้ + เบาหวาน + หนองในฉี่ = ฝีก่อนมะเร็ง'</b>",
guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Infections of the urinary tract (renal and perirenal abscess); EAU Guidelines on Urological Infections 2025",
variants=["ชาย DM ภาคอีสาน ไข้สูงเรื้อรัง CT พบฝีหลายก้อนในไต ม้าม และต่อมลูกหมาก → melioidosis ให้ ceftazidime หรือ meropenem แล้วต่อ co-trimoxazole ระยะ eradication",
"หญิง 45 ปี ฝีไต 2 cm ไข้ลดลงหลังให้ IV antibiotic 48 ชม. → ให้ยาต่อจนครบโดยไม่ต้องเจาะระบาย แล้วตามภาพจนก้อนหาย",
"ชาย 55 ปี รักษาเป็นฝีไตครบ 6 สัปดาห์ CT ซ้ำก้อนไม่ยุบ ผนังหนามี nodule enhance → ต้องคิดถึง RCC ที่เนื้อตาย ประเมินแบบ renal mass",
"ผู้ใช้ยาเสพติดทางหลอดเลือด ไข้ ปวดสีข้าง ปัสสาวะไม่พบเชื้อ hemoculture ขึ้น S. aureus CT พบฝีในไต → hematogenous renal abscess"])

mk(Q, 2, [3, 's3'],
stem="A 52-year-old woman undergoing abdominal ultrasonography for biliary colic is found to have an asymptomatic 3-cm rounded lesion in the lower pole of the right kidney. She has no hematuria, fever, or weight loss, and her renal function is normal. Which is the most appropriate first step in characterizing this lesion?",
opts=["Classify the lesion as cystic or solid on imaging","Obtain a percutaneous core needle biopsy","Send urine cytology for malignant cells","Measure serum tumor markers for renal cancer","Proceed directly to radical nephrectomy for tissue"],
interp="ก้อนไต 3 cm พบโดยบังเอิญ ไม่มีอาการ ไม่มีบริบทติดเชื้อ ไตทำงานปกติ → ถามขั้นแรกของการ characterize · ต้องใช้หลักว่าทุกก้อนไตต้องแยก cystic vs solid ก่อน เพราะกำหนดทางเดินต่อทั้งหมด",
why="ก้อนไตที่พบโดยบังเอิญต้อง characterize เป็นลำดับ: ไม่มีไข้หรือ pyuria → ไม่ชี้ inflammatory → ขั้นแรกคือ<b>แยกว่าเป็นถุงน้ำ (cystic) หรือเนื้อตัน (solid)</b> ด้วย imaging เพราะสองทางนี้แยกกันตั้งแต่ต้น: <b>cystic</b> → จัด <b>Bosniak 2019</b> ด้วย CT/MRI (I/II ไม่ต้องตาม · IIF ตามภาพ · III/IV ส่ง urology) · <b>solid</b> → ดูว่า <b>enhance &gt;15 HU</b> และ<b>มีไขมัน</b> (≤ −20 HU = AML) หรือไม่ ถ้า enhance ไม่มีไขมัน = <b>RCC จนกว่าจะพิสูจน์ได้</b> · US เป็นด่านแรกที่ถูกและแยกได้ดี (anechoic + ผนังบาง + posterior acoustic enhancement = simple cyst) ถ้าไม่ใช่ simple cyst ชัด → <b>CT renal mass protocol</b> (ก่อนฉีด + nephrographic phase) หรือ MRI · การเจาะชิ้นเนื้อ ส่งปัสสาวะ หรือเจาะเลือดหา marker ไม่ช่วย characterize ในขั้นนี้ · สไลด์หน้า 3 ไฮไลต์ <b>\"Cystic VS Solid mass\"</b> และชีทหน้า 3 <b>\"การใช้อัลตราซาวนด์จะช่วยแยกได้ว่าเป็นก้อนเนื้อหรือถุงน้ำ\"</b>",
wrong={
"B":"Core needle biopsy ใช้เมื่อผลจะเปลี่ยนการรักษา เช่นก่อน active surveillance/ablation หรือสงสัย metastasis — ไม่ใช่ขั้นแรกก่อนรู้ว่าก้อนเป็นน้ำหรือเนื้อ และ cystic mass เจาะได้ผลต่ำ · จะถูกถ้าชาย 65 ปีเป็นมะเร็งปอดระยะแพร่กระจาย CT พบก้อนไต solid enhance ใหม่ 3 cm ที่ต้องแยก metastasis จาก RCC ปฐมภูมิ",
"C":"Urine cytology ไวต่อ high-grade urothelial carcinoma ใน collecting system/bladder แต่<b>ไม่มีประโยชน์ใน RCC</b> ที่เกิดจาก tubular epithelium ไม่หลุดลงปัสสาวะ · จะถูกถ้าชาย 68 ปีสูบบุหรี่ gross hematuria CT urography พบ filling defect ใน renal pelvis ต้องการตรวจไม่รุกล้ำหา high-grade tumor",
"D":"ยังไม่มี serum tumor marker ที่ specific สำหรับ RCC (ต่างจาก AFP/β-hCG/LDH ของ germ cell tumor) Ca หรือ ALP สูงเป็น paraneoplastic ไม่ใช่ตัววินิจฉัย · ไม่มีสถานการณ์ใดที่การเจาะเลือดหา tumor marker เป็นขั้นแรกของการ characterize ก้อนไต เพราะยังไม่มี marker ในเลือดที่วินิจฉัย RCC ได้",
"E":"Radical nephrectomy ก่อน characterize เกินเหตุ — ก้อนไตบังเอิญจำนวนมากเป็นซีสต์หรือ benign และ RCC เล็ก (T1a) ปัจจุบันเลือก partial nephrectomy · ไม่มีสถานการณ์ใดที่ตัดไตทั้งข้างเพื่อเอาชิ้นเนื้อเป็นขั้นแรก เพราะต้องรู้ชนิด ขนาด stage และการทำงานของไตอีกข้างจาก imaging ก่อนเสมอ"},
trap="คิดว่า 'ก้อนไต = ต้องได้ชิ้นเนื้อ' แบบอวัยวะอื่น — ก้อนไตวินิจฉัยด้วย imaging เป็นหลัก: แยกน้ำ/เนื้อก่อน แล้วจัด Bosniak หรือดู enhancement/ไขมัน · biopsy ไม่ routine · cytology/marker ไม่ช่วยใน RCC",
summary=["ก้อนไตบังเอิญ ไม่มีอาการติดเชื้อ → ขั้นแรก = แยก cystic vs solid ด้วย imaging (US → CT/MRI)",
"US simple cyst: anechoic กลม ผนังบางเรียบ posterior acoustic enhancement → จบ ไม่ต้องตาม",
"Cystic ที่ไม่ simple → Bosniak 2019 (CT หรือ MRI): I/II benign · IIF ตามภาพ · III/IV ส่ง urology",
"Solid: enhance &gt;15 HU ไม่มีไขมัน = RCC จนกว่าพิสูจน์ · มีไขมัน ≤ −20 HU = AML",
"CT renal mass protocol = ก่อนฉีด + หลังฉีด (nephrographic) เพื่อวัด enhancement",
"ไม่ใช้: urine cytology (ไม่มีประโยชน์ใน RCC) · tumor marker (ไม่มีตัว specific) · biopsy ไม่ routine"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 3 วางหลัก Cystic VS Solid mass และชีทหน้า 3 บอกว่าอัลตราซาวนด์ช่วยแยกก้อนเนื้อกับถุงน้ำ ตรงกับ AUA Renal Mass and Localized Renal Cancer 2021 ที่ให้ characterize ด้วย CT/MRI ก่อนตัดสินใจ · ชีทเขียนว่า biopsy ไม่ได้ใช้โดยทั่วไป ยังถูกในบริบทนี้ แม้ EAU 2025 ยอมรับ biopsy มากขึ้นในบางกลุ่ม",
mnemonic="<b>'ก้อนไต: น้ำหรือเนื้อ ก่อนคิดเรื่องอื่น'</b>",
guide="AUA Guideline: Renal Mass and Localized Renal Cancer (2021, amended 2023); EAU Guidelines on Renal Cell Carcinoma 2025; Silverman SG et al. Bosniak Classification Version 2019 (Radiology 2019)",
variants=["ชาย 60 ปี US พบก้อนไต anechoic ผนังบาง posterior enhancement → simple cyst ไม่ต้องตามต่อ",
"หญิง 50 ปี US พบก้อนไตมี internal echo ไม่ชัดว่าน้ำหรือเนื้อ → CT renal mass protocol (ก่อนและหลังฉีด) หรือ MRI ถ้าแพ้สารทึบรังสี",
"ชาย 55 ปี CT พบก้อนไต solid 30 HU ก่อนฉีด → 80 HU หลังฉีด ไม่มีไขมัน → RCC จนกว่าพิสูจน์ได้ วางแผนผ่าตัดโดยไม่ต้อง biopsy",
"หญิง 40 ปี CT พบก้อนไตมีบริเวณ −35 HU → AML วินิจฉัยจากไขมันได้เลยโดยไม่ต้องเจาะ"])

mk(Q, 3, [4],
stem="A 72-year-old man has an asymptomatic renal lesion on routine ultrasonography. Which lesion is most likely?",
opts=["Simple renal cyst","Renal cell carcinoma","Angiomyolipoma","Oncocytoma","Upper tract urothelial carcinoma"],
interp="ผู้สูงอายุ ไม่มีอาการ พบรอยโรคไตจาก US ตรวจสุขภาพ → ถามรอยโรคที่พบบ่อยที่สุด · หลัก: renal cyst เป็น benign lesion ที่พบบ่อยสุดของไตและเป็นก้อนไตไม่มีอาการส่วนใหญ่ ความชุกเพิ่มตามอายุ",
why="<b>Simple renal cyst</b> เป็นรอยโรคของไตที่<b>พบบ่อยที่สุด</b> ความชุก<b>เพิ่มตามอายุ</b> — พบได้ราว 1 ใน 3 ถึงครึ่งหนึ่งของคนอายุ &gt;50 ปีบน CT เกือบทั้งหมดเป็น <b>sporadic</b> (ปัจจัยเสี่ยง: <b>อายุมาก ชาย HT renal insufficiency</b>) เชื่อว่าเกิดจาก tubular diverticula ของ distal/collecting tubule ที่ขยายเป็นถุง · ส่วนใหญ่<b>ไม่มีอาการ</b>และพบโดยบังเอิญจาก US/CT · US ของ simple cyst: กลม <b>anechoic</b> ผนังบางเรียบ มี <b>posterior acoustic enhancement</b> → เทียบ Bosniak I ไม่ต้องตามหรือรักษา · ใน solid mass ที่พบบังเอิญ RCC พบบ่อยสุด แต่ในภาพรวมของก้อนไตไม่มีอาการ ซีสต์มากกว่ามาก · ฝั่ง familial (ADPKD/ARPKD) เป็นซีสต์หลายอันสองข้างและไตเสื่อม ต่างจาก sporadic · สไลด์หน้า 4 <b>\"Most common benign kidney lesions, &gt;70% of asymptomatic kidney masses\"</b>",
wrong={
"B":"RCC เป็น<b>มะเร็งไตที่พบบ่อยสุด</b>ในผู้ใหญ่ และปัจจุบันกว่าครึ่งพบโดยบังเอิญ แต่เป็นเพียง 2–3% ของมะเร็งผู้ใหญ่ ในก้อนไตไม่มีอาการพบน้อยกว่าซีสต์มาก · จะถูกถ้าชาย 64 ปีสูบบุหรี่ US พบก้อน solid และ CT พบก้อน enhance &gt;15 HU ไม่มีไขมัน ถามว่าเป็นอะไรมากที่สุด",
"C":"AML เป็น benign solid tumor ที่พบบ่อยสุด (ความชุกในประชากรราว 0.3–0.4%) พบในหญิงมากกว่า US hyperechoic CT มีไขมัน ≤ −20 HU — แต่น้อยกว่าซีสต์มาก · จะถูกถ้าหญิง 45 ปี US พบก้อน hyperechoic สว่างเท่าไขมันรอบไต และ CT พบบริเวณ −40 HU ในก้อน",
"D":"Oncocytoma เป็น benign solid tumor ราว 3–7% ของ solid renal mass อาจเห็น central stellate scar แต่ imaging แยกจาก RCC ไม่ได้ ต้องอาศัยพยาธิ · จะถูกถ้าผู้ป่วยหลัง partial nephrectomy ก้อนไต enhance มี central scar พยาธิพบ oncocytes cytoplasm eosinophilic เรียงเป็นรัง ถามว่าเป็นอะไร",
"E":"UTUC เกิดจาก urothelium ของ renal pelvis/ureter เป็นเพียง 5–10% ของ urothelial tumor ส่วนใหญ่มาด้วย painless gross hematuria และเห็นเป็น filling defect ไม่ใช่ก้อนในเนื้อไตบน US ตรวจสุขภาพ · จะถูกถ้าชาย 70 ปีสูบบุหรี่ painless gross hematuria CT urography พบ filling defect ใน renal pelvis"},
trap="คิดว่า 'ก้อนในไตผู้สูงอายุ = มะเร็งไว้ก่อน' — คำถาม 'พบบ่อยสุด' วัดที่ความชุก: ซีสต์ (benign) มากกว่า solid tumor หลายเท่า · RCC เป็นคำตอบเมื่อรู้แล้วว่าเป็น solid enhancing mass",
summary=["ก้อนไตไม่มีอาการที่พบบ่อยสุด = simple renal cyst (&gt;70% ของ asymptomatic kidney masses)",
"sporadic เป็นส่วนใหญ่ · ปัจจัยเสี่ยง: อายุมาก · ชาย · HT · renal insufficiency",
"familial: ADPKD (ผู้ใหญ่ ซีสต์สองข้าง → ESRD) · ARPKD (ทารก + congenital hepatic fibrosis)",
"US simple cyst: anechoic กลม ผนังบางเรียบ posterior acoustic enhancement → ไม่ต้องตาม",
"ใน solid renal mass: RCC พบบ่อยสุด · AML = benign solid ที่พบบ่อยสุด (มีไขมัน) · oncocytoma แยกด้วยภาพไม่ได้",
"ก้อนที่ไม่ใช่ simple cyst ชัดบน US → CT/MRI renal mass protocol เพื่อจัด Bosniak หรือดู enhancement"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 4 ระบุ Most common benign kidney lesions และ &gt;70% of asymptomatic kidney masses ตรงคำถาม สอดคล้องกับ Campbell-Walsh-Wein 13e (2025) ว่าซีสต์เป็นรอยโรคไตที่พบบ่อยสุดและเพิ่มตามอายุ · โจทย์ไม่ได้ให้ลักษณะภาพจึงตอบตามความชุก ถ้าภาพเป็น solid enhancing mass คำตอบจะเปลี่ยนเป็น RCC",
mnemonic="<b>'ก้อนไตบังเอิญในผู้สูงอายุ — Cyst is Common'</b>",
guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Renal cystic disease; Silverman SG et al. Bosniak Classification of Cystic Renal Masses, Version 2019 (Radiology 2019;292:475–488)",
variants=["ชาย 70 ปี US พบก้อนไต anechoic กลม ผนังบาง posterior enhancement → simple cyst ไม่ต้องตามภาพหรือรักษา",
"ทารกแรกเกิด ไตโตสองข้าง ปอดเล็ก ประวัติ oligohydramnios → ARPKD (familial cystic disease ไม่ใช่ sporadic)",
"ผู้ป่วยฟอกเลือด 10 ปี US พบซีสต์เล็กหลายอันในไตฝ่อทั้งสองข้าง → acquired cystic kidney disease เสี่ยง papillary RCC ต้อง screen เป็นระยะ",
"เด็ก 3 ปี คลำก้อนท้องเรียบ ไม่ข้าม midline US พบ solid renal mass → Wilms tumor (ก้อนไต solid ที่พบบ่อยสุดในเด็ก)"])

save(Q, OUT)

mk(Q, 4, [4],
stem="A 38-year-old man is evaluated for hypertension. Ultrasonography shows bilaterally enlarged kidneys replaced by innumerable cysts of varying size, and several hepatic cysts. His mother began hemodialysis at age 55, and a maternal uncle died of a ruptured intracranial aneurysm. Serum creatinine is 1.4 mg/dL. Which statement about his condition is most accurate?",
opts=["It is sporadic and mainly reflects aging and male sex","It is inherited as an autosomal recessive trait","Unroofing all the cysts will prevent renal failure","It commonly progresses to end-stage renal disease","Its cysts grow about 1.9 mm per year and rarely matter"],
interp="ชาย 38 ปี HT ไตโตสองข้างเต็มไปด้วยซีสต์ + ซีสต์ตับ + แม่ฟอกไต + ญาติ aneurysm แตก → ADPKD · ถามธรรมชาติของโรค ต้องแยก familial ที่ไตเสื่อมจนถึง ESRD ออกจาก sporadic cyst ที่ไม่ทำให้ไตวาย",
why="<b>ADPKD</b> = familial cystic disease ที่พบบ่อยสุด (ราว 1:400–1:1,000) ถ่ายทอดแบบ <b>autosomal dominant</b> (PKD1 ~78% รุนแรงกว่า · PKD2 ~15%) ซีสต์เกิดจากท่อไตทุกส่วนทั่วทั้งสองข้าง โตขึ้นเรื่อย ๆ จนเบียดเนื้อไต → GFR ลดลงตั้งแต่วัยกลางคน <b>ราวครึ่งหนึ่งเข้าสู่ ESRD ภายในอายุ ~60 ปี</b> และเป็นสาเหตุของ ESRD ราว 5–10% · อาการนอกไต: <b>HT เกิดเร็ว</b> (มักก่อน GFR ลด) · <b>ซีสต์ตับ</b> (นอกไตที่พบบ่อยสุด) · <b>intracranial aneurysm</b> (ราว 9–12% สูงขึ้นถ้ามีประวัติครอบครัว) · MVP · colonic diverticula · รักษา: คุมความดันด้วย ACEI/ARB และ <b>tolvaptan</b> ในรายที่เสี่ยงไตเสื่อมเร็ว (Mayo imaging class 1C–1E) · ต่างจาก <b>sporadic cyst</b> ที่มีไม่กี่อัน โตช้า และไม่ทำให้ไตวาย · สไลด์หน้า 4 ไฮไลต์ <b>\"ADPKD, ARPKD\"</b> และลายมือเหนือ ADPKD <b>\"ส่วนใหญ่ → ESRD\"</b>",
wrong={
"A":"Sporadic cyst พบบ่อยสุด ปัจจัยเสี่ยงคืออายุ ชาย HT renal insufficiency แต่มักมีไม่กี่อัน ไตขนาดปกติ ไม่มีซีสต์ตับ ไม่ถ่ายทอดในครอบครัว — ราย&#8203;นี้อายุน้อย ซีสต์นับไม่ถ้วนสองข้าง มีประวัติครอบครัว · จะถูกถ้าชาย 75 ปี HT US พบซีสต์ผนังบาง 2 อันในไตขวา ไตขนาดปกติ ไม่มีประวัติครอบครัวโรคไต",
"B":"Autosomal recessive = ARPKD (PKHD1) แสดงอาการตั้งแต่ในครรภ์/ทารก: oligohydramnios ปอดเล็ก ไตโตสองข้าง + congenital hepatic fibrosis — ไม่ใช่ผู้ใหญ่ที่แม่เป็นโรค (dominant ถ่ายทอดทุกรุ่น) · จะถูกถ้าทารกแรกเกิดมีประวัติ oligohydramnios หายใจลำบากจากปอดเล็ก ไตโตสองข้าง echogenic และพ่อแม่ไม่เป็นโรค",
"C":"Laparoscopic unroofing/decortication ช่วย<b>ลดปวด</b>จากซีสต์ใหญ่ที่เป็นต้นเหตุ แต่ไม่ชะลอการเสื่อมของไต และเปิดซีสต์นับร้อยที่เกิดใหม่ต่อเนื่องไม่ได้ · ไม่มีสถานการณ์ใดที่การ unroof ซีสต์ทั้งหมดป้องกันไตวายใน ADPKD ได้ เพราะซีสต์เกิดจากความผิดปกติทางพันธุกรรมของท่อไตทุกส่วนและเกิดใหม่ตลอด",
"E":"1.9 mm/ปีเป็นอัตราโตของ <b>sporadic simple cyst</b> ซึ่งไม่มีผลทางคลินิก — ซีสต์ ADPKD โตเร็วกว่ามาก total kidney volume เพิ่มราว 5% ต่อปีและใช้พยากรณ์การเสื่อมของไต · จะถูกถ้าชาย 70 ปีมีซีสต์เดี่ยว Bosniak I ในไตซ้าย ตามภาพโดยบังเอิญ 5 ปีโตขึ้นราว 1 cm ไม่มีอาการ"},
trap="เห็น 'ซีสต์ไต' แล้วนึกถึงข้อมูล sporadic cyst (โตช้า benign) — ตัวแยกคือซีสต์นับไม่ถ้วนสองข้าง + ซีสต์ตับ + ประวัติครอบครัว (ฟอกไต aneurysm) = ADPKD ซึ่งไตเสื่อมสู่ ESRD · ผู้ใหญ่ + แม่เป็น = dominant ไม่ใช่ recessive",
summary=["ซีสต์ไตแบ่ง sporadic (benign ไม่ทำให้ไตวาย) vs familial ADPKD/ARPKD (ไตเสื่อม → ESRD)",
"ADPKD: autosomal dominant · PKD1 ~78% (รุนแรงกว่า) · PKD2 ~15% · ความชุก ~1:400–1:1,000",
"ธรรมชาติ ADPKD: ~50% ESRD ภายในอายุ ~60 ปี · total kidney volume/Mayo class ใช้พยากรณ์",
"นอกไต: HT เร็ว · ซีสต์ตับ · intracranial aneurysm (~9–12%) · MVP · diverticula",
"รักษา: คุมความดันด้วย ACEI/ARB · tolvaptan ในรายเสี่ยงไตเสื่อมเร็ว · screen aneurysm ถ้ามีประวัติครอบครัว",
"ARPKD: ทารก oligohydramnios ปอดเล็ก ไตโต echogenic + congenital hepatic fibrosis"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ภาพเป็น ADPKD ชัด (ซีสต์สองข้างนับไม่ถ้วน ซีสต์ตับ ครอบครัวฟอกไตและ aneurysm) · ลายมือหน้า 4 'ส่วนใหญ่ → ESRD' ถูกสำหรับ PKD1 แต่ PKD2 เสื่อมช้ากว่ามากและบางรายไม่ถึง ESRD · KDIGO ADPKD 2025 ใช้ Mayo imaging class คาดอัตราเสื่อมและให้ tolvaptan ในกลุ่มเสี่ยงสูง ซึ่งสไลด์ไม่ได้กล่าวถึง",
mnemonic="<b>'Dominant = ผู้ใหญ่ Dialysis · Recessive = เด็ก + ตับ fibrosis'</b>",
guide="KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of Autosomal Dominant Polycystic Kidney Disease (Kidney Int 2025); Campbell-Walsh-Wein Urology 13th ed. (2025) — Renal cystic disease",
variants=["หญิง 30 ปีเป็น ADPKD ญาติเสียชีวิตจาก subarachnoid hemorrhage → screen intracranial aneurysm ด้วย MRA",
"ชาย 35 ปี ADPKD eGFR 70 แต่ total kidney volume โตเร็ว (Mayo 1D) → พิจารณา tolvaptan ชะลอการเสื่อมของไต",
"ผู้ป่วย ADPKD ไข้ ปวดสีข้าง สงสัยซีสต์ติดเชื้อ → antibiotic ที่ซึมเข้าซีสต์ได้ดี เช่น fluoroquinolone",
"หญิง 25 ปี แม่เป็น ADPKD US พบซีสต์ไตรวม ≥3 อัน → เข้าเกณฑ์วินิจฉัย ADPKD ในช่วงอายุ 15–39 ปี"])

mk(Q, 5, [5],
stem="A 66-year-old woman's asymptomatic simple renal cyst enlarged from 30 to 35 mm over 3 years. Which interpretation is correct?",
opts=["Malignant transformation requiring surgical excision","Rapid growth warranting percutaneous aspiration","Probable cyst infection requiring antibiotics","Expected slow growth needing no intervention","Hemorrhage into the cyst requiring MRI"],
interp="ซีสต์ simple ไม่มีอาการ โต 5 mm ใน 3 ปี (~1.7 mm/ปี) → ถามการตีความ · ต้องรู้ natural history ของ sporadic cyst ว่าโตช้าโดยธรรมชาติ ~1.9 mm/ปี และขนาดที่โตอย่างเดียวไม่ใช่สัญญาณมะเร็ง",
why="Sporadic simple cyst มี<b>ธรรมชาติโตช้า</b> — การศึกษาติดตามระยะยาวพบ<b>อัตราโตเฉลี่ย ~1.9 mm/ปี</b> และ<b>อัตราโตลดลงเมื่ออายุมากขึ้น</b> · ราย&#8203;นี้โต 5 mm ใน 3 ปี ≈ <b>1.7 mm/ปี</b> ตรงกับธรรมชาติ · สิ่งที่บอกว่าซีสต์อาจไม่ benign คือ<b>การเปลี่ยน morphology</b> ไม่ใช่ขนาด: ผนัง/septa หนาขึ้น มี nodule หรือ enhancement ใหม่ (upgrade Bosniak) · Bosniak 2019 จึงให้ <b>Bosniak I/II ไม่ต้องตามภาพ</b> และแม้ IIF ที่ตามอยู่ การโตอย่างเดียวไม่ใช่เหตุให้ upgrade · การรักษา (aspiration + sclerotherapy หรือ unroofing) ทำเฉพาะซีสต์ที่<b>มีอาการ</b> เช่น ปวด อุดกั้นทางเดินปัสสาวะ · ซีสต์ติดเชื้อหรือเลือดออกจะมีอาการและภาพเปลี่ยน (ไข้ ปวดเฉียบพลัน hyperattenuating) · สไลด์หน้า 5 <b>\"Average growth rate 1.9 mm/year\"</b> · <b>\"Rate of increase size decreased with age\"</b> ลายมือ <b>\"โตช้า\"</b>",
wrong={
"A":"มะเร็งในซีสต์ประเมินจาก<b>morphology</b> (ผนัง/septa หนา nodule enhance) ไม่ใช่ขนาดที่โตช้าตามธรรมชาติ simple cyst มีความเสี่ยงมะเร็ง ~0% · จะถูกถ้าหญิง 60 ปีแข็งแรงมีซีสต์ Bosniak IIF ที่ตามภาพ แล้ว CT ซ้ำพบ enhancing nodule 6 mm ใหม่บนผนัง (upgrade เป็น IV)",
"B":"Aspiration ใช้บรรเทาอาการซีสต์ใหญ่ที่ปวด/อุดกั้น และกลับเป็นซ้ำสูงถ้าไม่ใส่ sclerosing agent — 1.7 mm/ปีไม่ใช่การโตเร็ว และไม่มีอาการ · ไม่มีสถานการณ์ใดที่การโตของ simple cyst ที่ไม่มีอาการเป็นข้อบ่งชี้ aspiration เพราะการรักษาซีสต์ทำเพื่อลดอาการ (ปวด/อุดกั้น) ไม่ใช่เพื่อหยุดขนาด",
"C":"ซีสต์ติดเชื้อมาด้วย<b>ไข้ ปวดสีข้าง</b> เม็ดเลือดขาวสูง ภาพผนังหนา enhance มี debris — ราย&#8203;นี้ไม่มีอาการและลักษณะยังเป็น simple · จะถูกถ้าหญิง 60 ปีที่มีซีสต์ไตเดิม มีไข้ 39 °C ปวดสีข้าง เม็ดเลือดขาวสูง CT พบซีสต์ผนังหนาขึ้น enhance และมีตะกอนข้างใน",
"E":"เลือดออกในซีสต์ทำให้ปวดเฉียบพลัน ซีสต์ความหนาแน่นสูงขึ้น ถ้าเนื้อในไม่สม่ำเสมอและ CT บอก enhancement ไม่ได้จึงใช้ MRI แยกจากเนื้องอก — ราย&#8203;นี้ไม่มีอาการ ภาพยัง simple · จะถูกถ้าชาย 55 ปีปวดสีข้างเฉียบพลัน CT ฉีดสารเฟสเดียวพบซีสต์เดิมกลายเป็นเนื้อ heterogeneous ประเมิน enhancement ไม่ได้"},
trap="เห็น 'ก้อนโตขึ้น' แล้วตกใจว่าเป็นมะเร็ง — ต้องคำนวณเป็นต่อปีก่อน (5 mm/3 ปี ≈ 1.7 mm/ปี = ธรรมชาติ) และจำว่าซีสต์ตัดสินด้วย morphology/enhancement ไม่ใช่ขนาด · ไม่มีอาการ = ไม่รักษา",
summary=["Sporadic simple cyst โตช้า ~1.9 mm/ปี · อัตราโตลดลงตามอายุ → การโตเล็กน้อยเป็นเรื่องปกติ",
"ตัดสิน benign/malignant ด้วย morphology: ผนัง/septa หนา · nodule · enhancement ใหม่ ไม่ใช่ขนาด",
"Bosniak I/II: ไม่ต้องตามภาพ · IIF: ตาม 6 และ 12 เดือน แล้วปีละครั้งรวม 5 ปี",
"รักษาเฉพาะซีสต์มีอาการ: ปวด (capsule distension) · อุดกั้น → hydronephrosis · aspiration + sclerotherapy หรือ laparoscopic unroofing",
"ซีสต์ติดเชื้อ: ไข้ ปวด ผนังหนา debris · ซีสต์เลือดออก: ปวดเฉียบพลัน hyperattenuating",
"คำนวณอัตราโตต่อปีเสมอก่อนตีความ"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — โต ~1.7 mm/ปี ตรงกับ 1.9 mm/year ในสไลด์หน้า 5 และไม่มีอาการ · Bosniak 2019 ให้ Bosniak I/II ไม่ต้องตามภาพ สอดคล้องกับลายมือ 'โตช้า' · ข้อระวัง: ใช้ได้เมื่อภาพยังเป็น simple cyst จริง ถ้ามี septa หรือผนังหนาขึ้นต้องจัด Bosniak ใหม่แม้ขนาดไม่เปลี่ยน",
mnemonic="<b>'ซีสต์โตปีละ 2 มิล — ดูรูปทรง ไม่ดูไซซ์'</b>",
guide="Silverman SG et al. Bosniak Classification of Cystic Renal Masses, Version 2019 (Radiology 2019;292:475–488); Campbell-Walsh-Wein Urology 13th ed. (2025) — Renal cystic disease",
variants=["ชาย 80 ปีมีซีสต์ simple 4 cm ตามภาพ 5 ปีขนาดแทบไม่เปลี่ยน → สอดคล้องกับอัตราโตที่ลดลงตามอายุ ไม่ต้องทำอะไร",
"หญิง 50 ปีซีสต์ simple 10 cm เบียด renal pelvis เกิด hydronephrosis และปวด → รักษาเพราะมีอาการ (laparoscopic unroofing)",
"ชาย 62 ปีซีสต์ Bosniak IIF ตามภาพครบ 5 ปี ขนาดโตเล็กน้อยแต่ morphology คงเดิม → หยุดตามภาพได้",
"ชาย 45 ปี CT portal venous phase พบรอยโรคไตเนื้อเดียว 25 HU ผนังบาง → Bosniak II (21–30 HU portal venous) ไม่ต้องตามภาพ"])

mk(Q, 6, [6],
stem="A 55-year-old woman has had dull, persistent right flank pain for 4 months. She is afebrile, and urinalysis is normal. CT shows a 9-cm thin-walled, nonenhancing cyst of water attenuation arising near the right renal hilum and displacing the renal pelvis, with dilatation of the right calyces; the ureter is not dilated. What is the most likely mechanism of her pain?",
opts=["Spontaneous hemorrhage into the cyst","Secondary infection of the cyst fluid","Tumor invasion of the collecting system","Rupture of the cyst into the renal pelvis","Compression of the pelvicaliceal system"],
interp="หญิงปวดสีข้างตื้อเรื้อรัง ไม่มีไข้ UA ปกติ ซีสต์ simple 9 cm ใกล้ hilum + calyces ขยาย ureter ไม่ขยาย → ถามกลไกปวด · หลัก: ซีสต์ใหญ่ปวดจาก capsule distension หรือกดเบียด calyx/renal pelvis → hydronephrosis",
why="Renal cyst ส่วนใหญ่ไม่มีอาการ อาการเกิดเมื่อซีสต์<b>ใหญ่</b>หรืออยู่<b>ตำแหน่งสำคัญ</b>: (1) <b>capsule distension</b> — ซีสต์ที่โตใต้ capsule ยืดเยื่อหุ้มไตจนปวดตื้อ (2) <b>caliceal หรือ renal pelvic obstruction</b> — ซีสต์ใกล้ hilum (parapelvic) กดเบียด infundibulum หรือ renal pelvis ปัสสาวะไหลไม่สะดวก → <b>hydronephrosis</b> และปวดจากระบบรวบรวมปัสสาวะยืดตัว · ราย&#8203;นี้ calyces ขยายแต่ ureter ไม่ขยาย = อุดที่ระดับ pelvis/calyx ตรงตำแหน่งซีสต์ · ซีสต์ยัง simple (ผนังบาง ไม่ enhance ค่าน้ำ) ไม่มีไข้ UA ปกติ จึงตัดติดเชื้อ เลือดออก และมะเร็ง · ยืนยันการอุดกั้นด้วย CT urography หรือ diuretic renogram ก่อนรักษา ซีสต์ที่มีอาการ → aspiration + sclerotherapy หรือ <b>laparoscopic unroofing</b> · สไลด์หน้า 6 <b>\"Caliceal or renal pelvic obstruction\"</b> ลายมือ <b>\"→ hydronephrosis\"</b>",
wrong={
"A":"เลือดออกในซีสต์ทำให้ปวด<b>เฉียบพลัน</b> และ CT ก่อนฉีดซีสต์จะ<b>ความหนาแน่นสูง</b> (hyperattenuating) หรือมี fluid level — ราย&#8203;นี้ปวดตื้อเรื้อรัง 4 เดือน ซีสต์ค่าน้ำ · จะถูกถ้าชาย 60 ปีที่มีซีสต์ไตเดิม ปวดสีข้างเฉียบพลันหลังยกของหนัก CT ก่อนฉีดซีสต์มีความหนาแน่น 65 HU และไม่ enhance",
"B":"ซีสต์ติดเชื้อมี<b>ไข้ ปวด กดเจ็บ</b> เม็ดเลือดขาวสูง ภาพผนังหนาขึ้น enhance มี debris — ราย&#8203;นี้ไม่มีไข้ UA ปกติ ผนังบาง · จะถูกถ้าผู้ป่วย ADPKD มีไข้ 39 °C ปวดสีข้างซ้าย CRP สูง MRI พบซีสต์หนึ่งอันผนังหนาอักเสบและมีตะกอนข้างใน",
"C":"เนื้องอกลุกลามเข้า collecting system ทำให้มี <b>hematuria</b> และภาพต้องมีผนังหนา/nodule enhance — ราย&#8203;นี้ซีสต์ simple UA ปกติ · จะถูกถ้าชาย 65 ปี gross hematuria ปวดสีข้าง CT พบ cystic mass ที่มี enhancing nodule ยื่นเข้าไปใน renal pelvis",
"D":"ซีสต์แตกเข้า renal pelvis ทำให้ปวดเฉียบพลันร่วม hematuria ซีสต์ยุบลง และอาจเห็นสารทึบรังสีไหลเข้าซีสต์ใน delayed phase — ราย&#8203;นี้ซีสต์ยังใหญ่ 9 cm ปวดเรื้อรัง · จะถูกถ้าหญิง 50 ปีมีซีสต์ไตใหญ่เดิม ปวดเฉียบพลันและปัสสาวะเป็นเลือดหลังอุบัติเหตุ CT พบซีสต์ยุบและ contrast ไหลเข้าซีสต์"},
trap="ชินกับ 'cyst ส่วนใหญ่ไม่มีอาการ' จึงมองหาสาเหตุที่น่ากลัว (มะเร็ง เลือดออก) — ซีสต์ยัง simple ไม่มีไข้ UA ปกติ ปวดเรื้อรัง และ calyces ขยาย = ก้อนกดเบียดระบบทางเดินปัสสาวะ ไม่ใช่ภาวะแทรกซ้อนเฉียบพลัน",
summary=["Renal cyst ส่วนใหญ่ไม่มีอาการ · อาการที่พบ: คลำก้อน · ปวดท้อง/สีข้าง · hematuria",
"กลไกปวด 2 แบบ: capsule distension · caliceal/renal pelvic obstruction → hydronephrosis",
"ซีสต์ใกล้ hilum (parapelvic) เสี่ยงกดเบียด pelvis/infundibulum มากสุด",
"ปวดเฉียบพลัน + hyperattenuating = เลือดออก · ไข้ + ผนังหนา debris = ติดเชื้อ · hematuria + nodule = คิดถึง malignancy",
"ซีสต์มีอาการ: aspiration + sclerotherapy (ลดการกลับเป็นซ้ำ) หรือ laparoscopic unroofing (recurrence ต่ำสุด)",
"ยืนยันการอุดกั้นจริงด้วย CT urography/ diuretic renogram ก่อนผ่าตัด"],
opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — calyces ขยายตรงตำแหน่งซีสต์ ureter ไม่ขยาย ซีสต์ simple ไม่มีอาการติดเชื้อหรือเลือดออก ตรงกับ caliceal/renal pelvic obstruction ในสไลด์หน้า 6 และลายมือ '→ hydronephrosis' · Campbell-Walsh-Wein 13e (2025) ให้กลไกปวดเหมือนกันและรักษาเฉพาะรายมีอาการ · สไลด์ไม่ได้แยก parapelvic cyst ซึ่งอุดกั้นบ่อยที่สุด",
mnemonic="<b>'ซีสต์ปวดเพราะ ยืด (capsule) กับ เบียด (calyx/pelvis)'</b>",
guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Renal cystic disease (simple cysts: symptoms and management)",
variants=["หญิง 60 ปี ซีสต์ simple 12 cm ใต้ capsule ขั้วล่าง ปวดหน่วงเรื้อรัง ไม่มี hydronephrosis → ปวดจาก capsule distension พิจารณา unroofing",
"ชาย 50 ปี parapelvic cyst 5 cm ไม่มีอาการ calyces ขยายเล็กน้อย diuretic renogram ไม่อุดกั้น → ติดตามโดยไม่ต้องผ่าตัด",
"ผู้ป่วยซีสต์ใหญ่ เจาะดูดแล้วปวดหาย 3 เดือนแล้วกลับมาเพราะซีสต์กลับมาเต็ม → laparoscopic unroofing",
"หญิง 40 ปี ADPKD ปวดเรื้อรังจากซีสต์ใหญ่หลายอัน → cyst decortication ลดปวดได้แต่ไม่ชะลอไตเสื่อม"])
save(Q, OUT)

mk(Q, 7, [6],
stem="A 63-year-old man with a known renal cyst develops new painless gross hematuria. What must be excluded first?",
opts=["Spontaneous cyst hemorrhage","Kidney stone disease","Bacterial cystitis","Cystic renal malignancy","Benign prostatic enlargement"],
interp="ชาย 63 ปีมีซีสต์ไตเดิม เกิด painless gross hematuria ใหม่ → ถามสิ่งที่ต้องตัดออกก่อน · หลัก: simple cyst ไม่ทำให้ hematuria · hematuria ในผู้มีซีสต์ = ซีสต์อาจลุกลามเข้า collecting system → คิดถึง malignancy",
why="Simple cyst แยกจาก collecting system ด้วยผนังบาง จึง<b>ไม่ทำให้ปัสสาวะเป็นเลือด</b> · เมื่อผู้ป่วยที่มีซีสต์เกิด <b>hematuria</b> ต้องคิดว่ารอยโรคนั้นอาจ<b>ไม่ใช่ simple cyst</b> เช่น <b>cystic RCC</b> ที่ผนังหรือ nodule ลุกลามเข้า collecting system และในผู้ใหญ่อายุ &gt;35–40 ปี <b>gross hematuria เสี่ยงมะเร็งทางเดินปัสสาวะสูง</b> (ราว 10–20% แม้ไม่มีซีสต์) · ประเมินให้ครบ: <b>CT urography</b> (ดูซีสต์ว่ามีผนังหนา/nodule enhance → จัด Bosniak ใหม่ และดู upper tract) + <b>cystoscopy</b> (ดู bladder) ± urine cytology · ห้ามสรุปว่าเลือดมาจาก 'ซีสต์เดิม' หรือ 'ต่อมลูกหมากโต' จนกว่าจะตัดมะเร็งได้ · สไลด์หน้า 6 ลายมือท้าย Hematuria <b>\"cyst มีการ invade เข้า collecting system\"</b> ลูกศรลง <b>\"↳ คิดถึง malignancy\"</b>",
wrong={
"A":"เลือดออกในซีสต์ทำให้ปวดเฉียบพลันและภาพ hyperattenuating แต่เลือดจะลงปัสสาวะเมื่อซีสต์แตกเข้า collecting system เท่านั้น และในชายสูงอายุสรุปได้หลังตัดมะเร็งแล้ว · จะถูกถ้าผู้ป่วย ADPKD อายุ 35 ปี gross hematuria ร่วมปวดสีข้างหลังออกกำลัง ซึ่ง cyst hemorrhage เป็นสาเหตุที่พบบ่อยที่สุดในโรคนี้",
"B":"นิ่วทำให้ hematuria ได้แต่มักมี<b>ปวด colic</b> ร้าวลงขาหนีบ คลื่นไส้ — painless gross hematuria ในชายสูงอายุต้องคิดถึงมะเร็งก่อน · จะถูกถ้าชาย 40 ปีปวดบิดสีข้างร้าวลงขาหนีบเฉียบพลัน คลื่นไส้ microscopic hematuria ต้องแยกนิ่วอุดกั้นที่ต้องรีบระบายก่อน",
"C":"Bacterial cystitis มี<b>dysuria frequency urgency</b> UA มี pyuria/nitrite พบบ่อยในหญิง — ชายไม่มีอาการระคายเคือง และ hematuria ที่ยังอยู่หลังรักษาการติดเชื้อต้อง workup ต่อเสมอ · จะถูกถ้าหญิง 25 ปีแสบขัดปัสสาวะ ปัสสาวะบ่อย มีเลือดปนตอนท้าย UA nitrite บวก pyuria",
"E":"BPH ทำให้ gross hematuria จากหลอดเลือดเปราะที่ต่อมลูกหมากได้ แต่เป็น <b>diagnosis of exclusion</b> หลังตัดมะเร็งด้วย CT urography + cystoscopy แล้วเท่านั้น · ไม่มีสถานการณ์ใดที่ต่อมลูกหมากโตเป็นสิ่งที่ต้องตัดออกก่อนใน gross hematuria เพราะเป็นสาเหตุ benign ที่สรุปได้หลังตัดมะเร็งแล้วเสมอ"},
trap="ยึดว่า 'มีซีสต์อยู่แล้ว เลือดคงมาจากซีสต์หรือต่อมลูกหมาก' — simple cyst ไม่ทำให้ hematuria · ลายมือสไลด์ชัดว่า hematuria ในผู้มีซีสต์ = คิดถึง malignancy · ชายสูงอายุ painless gross hematuria ต้องตัดมะเร็งก่อน",
summary=["Hematuria ในผู้มี renal cyst → ซีสต์อาจไม่ simple/ลุกลามเข้า collecting system → คิดถึง malignancy",
"Simple cyst ไม่ทำให้ hematuria · อาการส่วนใหญ่คือไม่มีอาการ/คลำก้อน/ปวด",
"Painless gross hematuria ในผู้ใหญ่ ≥35–40 ปี = ต้อง workup มะเร็งทางเดินปัสสาวะทุกราย",
"Workup: CT urography (ไต + upper tract + จัด Bosniak ใหม่) + cystoscopy ± urine cytology",
"BPH/ ซีสต์เลือดออก/ นิ่ว = สรุปได้หลังตัดมะเร็งแล้ว ไม่ใช่ก่อน",
"Bosniak III–IV (ผนังหนา/nodule enhance) → treat เหมือน CA"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ลายมือสไลด์หน้า 6 เชื่อม hematuria ใน renal cyst กับ malignancy โดยตรง สอดคล้องกับ AUA/SUFU Microhematuria 2020 ที่ให้ประเมิน gross hematuria ทางระบบทางเดินปัสสาวะทุกราย · ในความเป็นจริงต้นเหตุอาจเป็น bladder cancer ได้บ่อยกว่า แต่ในตัวเลือกที่ให้ cystic renal malignancy เป็นสิ่งเดียวที่ต้องตัดออกก่อน",
mnemonic="<b>'ซีสต์ + เลือดในฉี่ = ซีสต์ไม่ธรรมดา'</b>",
guide="AUA/SUFU Guideline: Microhematuria (2020); EAU Guidelines on Renal Cell Carcinoma 2025; Silverman SG et al. Bosniak Classification Version 2019 (Radiology 2019)",
variants=["ชาย 58 ปีมีซีสต์ไตเดิม gross hematuria CT urography พบซีสต์มี enhancing nodule 8 mm → Bosniak IV ส่งผ่าตัด",
"หญิง 70 ปีซีสต์ไตเดิม gross hematuria CT urography ซีสต์ยัง simple แต่ cystoscopy พบ papillary tumor ใน bladder → TURBT",
"ชาย 50 ปีสูบบุหรี่ 40 pack-year มีซีสต์ไตเดิม ตรวจพบ microscopic hematuria ซ้ำ → ประเมินแบบความเสี่ยงสูงด้วย CT urography + cystoscopy",
"ชาย 66 ปี gross hematuria CT urography และ cystoscopy ปกติ ต่อมลูกหมากโตมีเส้นเลือดเปราะ → hematuria จาก BPH (สรุปหลังตัดมะเร็งแล้ว)"])

mk(Q, 8, [7, 8],
stem="A 49-year-old man undergoes contrast-enhanced CT for suspected diverticulitis. An incidental 3.5-cm left renal cystic lesion is well defined with a smooth 1-mm wall and contains two smooth, 1-mm septa that enhance slightly. The fluid measures 8 HU on the noncontrast images. There is no wall thickening, nodule, or calcification. Which Bosniak category best fits this lesion?",
opts=["Bosniak I","Bosniak IIF","Bosniak III","Bosniak II","Bosniak IV"],
interp="ซีสต์ไตผนังบางเรียบ 1 mm มี septa บางเรียบ 2 เส้น enhance เล็กน้อย ค่าน้ำ ไม่มีส่วนหนาหรือ nodule → ถามจัด Bosniak · หลัก: จำนวน (1–3) และความหนา (≤2 mm) ของ septa ตัดสิน I vs II vs IIF โดยจัดด้วย CT หรือ MRI",
why="Bosniak 2019 ใช้กับ cystic renal mass ที่<b>ส่วน enhance ≤25%</b> และจัดด้วย <b>CT หรือ MRI</b> ที่มีภาพก่อนและหลังฉีด (US ใช้จัดไม่ได้) · ตัดสินด้วย<b>ความหนาและจำนวนของผนัง/septa</b> และการมี nodule: <b>I</b> = ผนัง ≤2 mm ของเหลว −9 ถึง 20 HU <b>ไม่มี septa</b> · <b>II</b> = ผนังบาง ≤2 mm + <b>septa บาง ≤2 mm จำนวน 1–3 เส้น</b> (enhance ได้ มี calcification ได้) หรือ hyperattenuating ≥70 HU ก่อนฉีด · <b>IIF</b> = ผนัง/septa หนาขึ้นเล็กน้อย <b>3 mm</b> หรือ septa บาง <b>≥4 เส้น</b> · <b>III</b> = ผนัง/septa <b>≥4 mm</b> หรือขรุขระ enhance · <b>IV</b> = <b>enhancing nodule</b> · ราย&#8203;นี้ septa บาง 2 เส้น = <b>Bosniak II</b> → benign (มะเร็ง ~0%) <b>ไม่ต้องตามภาพ</b> · สไลด์หน้า 7 ไฮไลต์ <b>\"CT or MRI kidney\"</b> และหน้า 8 ลายมือคร่อม I–IIF <b>\"benign\"</b>",
wrong={
"A":"Bosniak I = simple cyst ผนัง ≤2 mm ของเหลว −9 ถึง 20 HU <b>ไม่มี septa หรือ calcification</b> (ผนัง enhance ได้) — ราย&#8203;นี้มี septa 2 เส้นจึงไม่เข้า I · จะถูกถ้าชาย 60 ปี CT พบซีสต์ไต 4 cm ผนังเรียบ 1 mm ของเหลว 5 HU ไม่มี septa ไม่มี calcification ไม่มี nodule",
"B":"Bosniak IIF ต้องมีผนัง/septa <b>หนาขึ้นเล็กน้อย 3 mm</b> enhance หรือ septa บาง<b>มาก ≥4 เส้น</b> — septa 2 เส้นบาง 1 mm ยังเป็น II · จะถูกถ้าหญิง 55 ปี CT พบซีสต์ไตมี septum เรียบหนา 3 mm enhance หนึ่งเส้น ไม่มี nodule",
"C":"Bosniak III ต้องมีผนังหรือ septa <b>หนา ≥4 mm</b> enhance หรือขรุขระ (นูน ≤3 mm ขอบป้าน) — ราย&#8203;นี้ทุกส่วนบาง 1 mm · จะถูกถ้าชาย 62 ปี CT พบซีสต์ไตผนังเรียบหนา 5 mm enhance ชัด ไม่มี nodule ยื่นเข้าไปในซีสต์",
"E":"Bosniak IV ต้องมี <b>enhancing nodule</b> (นูน ≥4 mm ขอบป้าน หรือขนาดใดก็ได้ถ้าขอบแหลม) — ราย&#8203;นี้ไม่มี nodule · จะถูกถ้าหญิง 58 ปี CT พบซีสต์ไตมีก้อนเนื้อ 7 mm นูนจากผนังเข้าไปในซีสต์ enhance ชัด"},
trap="เห็น 'septa' หรือ 'enhance' แล้วรีบยกเป็น IIF/III — ใน 2019 septa บาง ≤2 mm 1–3 เส้นที่ enhance ยังเป็น II · ตัวยกระดับคือความหนา (3 mm = IIF, ≥4 mm = III) จำนวน (≥4 = IIF) และ nodule (IV)",
summary=["Bosniak 2019: จัดด้วย CT หรือ MRI (ไม่ใช่ US) · ใช้กับ cystic mass ส่วน enhance ≤25%",
"I: ผนัง ≤2 mm · −9 ถึง 20 HU · ไม่มี septa/calcification",
"II: septa บาง ≤2 mm 1–3 เส้น (enhance ได้ calcification ได้) · hyperattenuating ≥70 HU ก่อนฉีด",
"IIF: ผนัง/septa 3 mm หรือ septa บาง ≥4 เส้น → ตามภาพ",
"III: ผนัง/septa ≥4 mm หรือขรุขระ enhance · IV: enhancing nodule → treat เหมือน CA",
"I/II = benign ไม่ต้องตามภาพ"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — septa บาง 1 mm สองเส้น ผนังบาง ของเหลวค่าน้ำ ตรงเกณฑ์ II แบบแรกในตารางสไลด์หน้า 8 · Bosniak 2019 ต่างจากฉบับ 2005 ที่ใช้คำว่า hairline septa และ perceived enhancement โดยกำหนดตัวเลขความหนา (≤2/3/≥4 mm) และจำนวน septa ชัดเจน · สไลด์ใช้ฉบับ 2019 ซึ่งยังเป็นฉบับปัจจุบัน",
mnemonic="<b>'≤2 บาง · 3 = IIF · ≥4 = III · มีก้อน = IV' และ septa 1–3 = II, ≥4 = IIF</b>",
guide="Silverman SG et al. Bosniak Classification of Cystic Renal Masses, Version 2019 (Radiology 2019;292:475–488); Herts BR et al. Management of the Incidental Renal Mass on CT: ACR Incidental Findings Committee White Paper (J Am Coll Radiol 2018)",
variants=["หญิง 50 ปี CT ก่อนฉีดพบรอยโรคไตเนื้อเดียว 2 cm ความหนาแน่น 80 HU ขอบเรียบ → Bosniak II (hyperattenuating ≥70 HU) ไม่ต้องตามภาพ",
"ชาย 65 ปีแพ้สารทึบรังสี MRI พบซีสต์ไต T2 สว่างเท่า CSF ผนังบาง septum 1 เส้น → Bosniak II จัดด้วย MRI ได้",
"หญิง 48 ปีซีสต์ไตมี calcification หนาที่ผนัง แต่ไม่มีผนังหนาหรือ nodule enhance → calcification อย่างเดียวไม่ยกระดับ ยังเป็น II",
"ชาย 52 ปี US พบซีสต์ไตมี septa → ต้องจัด Bosniak ด้วย CT/MRI ก่อน ไม่ใช้ US"])

mk(Q, 9, [8],
stem="A 61-year-old woman undergoes renal mass–protocol CT for an indeterminate lesion seen on ultrasonography. It shows a 4-cm cystic mass in the right kidney with a smooth, uniformly thickened 5-mm wall and one 4-mm septum, both of which enhance clearly. There is no nodule or convex protrusion, and enhancing tissue makes up well under a quarter of the mass. Which Bosniak category applies?",
opts=["Bosniak II","Bosniak IIF","Bosniak III","Bosniak IV","Predominantly solid renal mass"],
interp="ซีสต์ไต 4 cm ผนังเรียบหนา 5 mm + septum 4 mm enhance ชัด ไม่มี nodule ส่วน enhance &lt;25% → ถามจัด Bosniak · หลัก: ความหนา ≥4 mm (แม้เรียบ) = III ต้องมี nodule จึงเป็น IV",
why="Bosniak 2019 แยก III กับ IV ด้วย<b>รูปร่างของส่วนที่ enhance</b>: <b>III</b> = ผนังหรือ septa ที่ <b>enhance และหนา ≥4 mm</b> หรือ <b>enhance และขรุขระ</b> (นูน <b>≤3 mm ขอบป้าน</b>) · <b>IV</b> = <b>enhancing nodule</b> คือนูน <b>≥4 mm ขอบป้าน</b> หรือ<b>นูนขนาดใดก็ได้ที่ขอบแหลม</b> · ส่วน IIF หนาเพียง <b>3 mm</b> · ราย&#8203;นี้ผนัง 5 mm และ septum 4 mm เรียบ enhance ไม่มี nodule = <b>Bosniak III</b> · ความเสี่ยงมะเร็งราว <b>50%</b> (indeterminate) และที่เป็นมะเร็งส่วนใหญ่เกรดต่ำ → ส่ง urology รักษาเหมือนมะเร็ง (มักเป็น partial nephrectomy) แต่ AUA/EAU ปัจจุบันยอมรับ <b>active surveillance</b> ในผู้สูงอายุหรือ comorbid สูง · ถ้าส่วน enhance &gt;25% ของก้อน ไม่ใช้ Bosniak แต่จัดเป็น solid mass · สไลด์หน้า 8 ตาราง III <b>\"One or more enhancing thick (≥4 mm width) or enhancing irregular (displaying ≤ 3-mm obtusely margined convex protrusion[s]) walls or septa\"</b> ลายมือ <b>\"treat เหมือน CA\"</b>",
wrong={
"A":"Bosniak II ผนังและ septa ต้อง<b>บาง ≤2 mm</b> (septa 1–3 เส้น) — ผนัง 5 mm เกินไปมาก · จะถูกถ้าชาย 50 ปี CT พบซีสต์ไต 3 cm ผนังบาง 1 mm มี septa เรียบบาง 1 mm สองเส้น enhance เล็กน้อย ไม่มี nodule",
"B":"Bosniak IIF คือผนังหรือ septa <b>หนาขึ้นเล็กน้อย 3 mm</b> หรือ septa บาง ≥4 เส้น ซึ่งตามภาพ 6, 12 เดือนแล้วปีละครั้งรวม 5 ปี — ราย&#8203;นี้หนา 4–5 mm เกินเกณฑ์ · จะถูกถ้าหญิง 57 ปี CT พบซีสต์ไตผนังเรียบหนา 3 mm enhance ไม่มี septum หนาหรือ nodule",
"D":"Bosniak IV ต้องมี <b>enhancing nodule</b>: นูน ≥4 mm ขอบป้าน หรือนูนขนาดใดก็ได้ที่ขอบแหลม — ผนังหนาเรียบสม่ำเสมอไม่ใช่ nodule · จะถูกถ้าชาย 63 ปี CT พบซีสต์ไตมีก้อนเนื้อ 6 mm นูนจากผนังเข้าไปในซีสต์ขอบป้าน enhance ชัด",
"E":"Bosniak 2019 ใช้เฉพาะก้อนที่ส่วน enhance <b>≤25%</b> ของปริมาตร ถ้ามากกว่าจัดเป็น <b>solid mass ที่มี cystic/necrotic change</b> และประเมินแบบ solid renal mass — ราย&#8203;นี้ส่วน enhance น้อยกว่าหนึ่งในสี่ · จะถูกถ้าหญิง 66 ปี CT พบก้อนไต 5 cm ที่ส่วน enhance เป็นเนื้อตันกินพื้นที่ราว 60% มีบริเวณน้ำตรงกลาง"},
trap="คิดว่า 'ผนังหนา enhance ชัด = มะเร็งแน่ = IV' — IV ต้องมี nodule (นูน ≥4 mm ขอบป้าน หรือขอบแหลม) ผนังหนาเรียบไม่ว่าหนาแค่ไหนเป็น III · อีกด้าน อย่าลดเป็น IIF เพราะ IIF หนาแค่ 3 mm",
summary=["III vs IV: ผนัง/septa หนา ≥4 mm หรือขรุขระนูน ≤3 mm ขอบป้าน = III · enhancing nodule = IV",
"Nodule = นูน ≥4 mm ขอบป้าน หรือนูนขนาดใดก็ได้ที่ขอบแหลม",
"ความหนา: ≤2 mm (I/II) · 3 mm (IIF) · ≥4 mm (III)",
"III: มะเร็ง ~50% ส่วนใหญ่เกรดต่ำ → urology, treat เหมือน CA หรือ active surveillance ในผู้สูงอายุ/comorbid",
"IV: มะเร็ง ~90% → surgical excision",
"ส่วน enhance &gt;25% → ไม่ใช้ Bosniak จัดเป็น solid mass"],
opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ผนัง 5 mm และ septum 4 mm เรียบ enhance ไม่มี nodule ตรงนิยาม III ในตารางสไลด์หน้า 8 · ลายมือ 'treat เหมือน CA' ตรงกับแนวทางดั้งเดิม แต่ AUA Renal Mass 2021 และ EAU RCC 2025 เปิดทางให้ active surveillance ของ III ในผู้ที่เสี่ยงผ่าตัดสูง · ตัวเลข ~50% (meta-analysis 2017 ราว 55%) ต่างกันตามสถาบัน",
mnemonic="<b>'หนาเรียบ = III · มีหัวนูน = IV'</b>",
guide="Silverman SG et al. Bosniak Classification Version 2019 (Radiology 2019;292:475–488); AUA Guideline: Renal Mass and Localized Renal Cancer (2021, amended 2023); EAU Guidelines on Renal Cell Carcinoma 2025",
variants=["ชาย 60 ปีซีสต์ไตผนังขรุขระมีนูนเล็ก 2 mm ขอบป้าน enhance → Bosniak III (irregular) ไม่ใช่ IV",
"หญิง 55 ปีซีสต์ไตมีนูน 2 mm แต่ขอบทำมุมแหลมกับผนัง enhance → Bosniak IV (ขอบแหลมขนาดใดก็ได้)",
"ชาย 85 ปีหัวใจล้มเหลว ซีสต์ไต Bosniak III 3 cm → active surveillance เป็นทางเลือกที่เหมาะ",
"หญิง 45 ปีแข็งแรง Bosniak III 3 cm ขั้วล่าง → partial nephrectomy"])

mk(Q, 10, [8],
stem="A 57-year-old man's CT shows a renal cyst with six smooth, thin, enhancing septa, none thickened. Which Bosniak category applies?",
opts=["Bosniak II","Bosniak III","Bosniak IIF","Bosniak IV","Outside the Bosniak system"],
interp="ซีสต์ไตมี septa บางเรียบ enhance 6 เส้น ไม่มีเส้นใดหนา → ถามจัด Bosniak · จุดหลอกคือจำนวน septa มากชวนให้ยกเป็น III แต่ III ใช้ความหนา ≥4 mm ไม่ใช่จำนวน",
why="Bosniak 2019 ใช้ทั้ง<b>จำนวน</b>และ<b>ความหนา</b>ของ septa แต่แยกบทบาทกัน: <b>จำนวน</b>แบ่ง II กับ IIF — septa บาง ≤2 mm <b>1–3 เส้น = II</b> · <b>≥4 เส้น = IIF</b> · <b>ความหนา</b>แบ่ง IIF กับ III — 3 mm = IIF · <b>≥4 mm = III</b> · ส่วน IV ต้องมี enhancing nodule · ดังนั้น septa บาง 6 เส้นไม่ว่ามากเท่าไรก็ยังเป็น <b>IIF</b> ตราบที่ไม่มีเส้นใดหนา ≥4 mm หรือขรุขระ · IIF มะเร็งราว 5–10% และที่เป็นมะเร็งเกือบทั้งหมดโตช้า → <b>ตามภาพ CT/MRI ที่ 6 และ 12 เดือน แล้วปีละครั้งรวม 5 ปี</b> ถ้า morphology ไม่เปลี่ยนตลอด 5 ปีถือว่า benign และหยุดตาม · ถ้าหนาขึ้นหรือมี nodule → upgrade · สไลด์หน้า 8 ตาราง IIF <b>\"many (≥4) smooth thin (≤2 mm) enhancing septa\"</b> ลายมือ <b>\"follow up\"</b>",
wrong={
"A":"Bosniak II จำกัดที่ septa บาง<b>เพียง 1–3 เส้น</b> — 6 เส้นเกินเกณฑ์ ต้องยกเป็น IIF · จะถูกถ้าหญิง 52 ปี CT พบซีสต์ไตมี septa บางเรียบ 1 mm สามเส้น enhance เล็กน้อย ไม่มีผนังหนาหรือ nodule",
"B":"Bosniak III ต้องมีผนังหรือ septa <b>หนา ≥4 mm</b> หรือขรุขระ enhance — จำนวน septa ที่มากไม่ทำให้เป็น III · จะถูกถ้าชาย 60 ปี CT พบซีสต์ไตมี septa สองเส้น เส้นหนึ่งหนา 5 mm enhance ชัด ไม่มี nodule",
"D":"Bosniak IV ต้องมี <b>enhancing nodule</b> (นูน ≥4 mm ขอบป้าน หรือขอบแหลมขนาดใดก็ได้) — ราย&#8203;นี้มีเพียง septa บาง · จะถูกถ้าหญิง 64 ปี CT พบซีสต์ไตมี septa หลายเส้นและมีก้อนเนื้อ 8 mm นูนที่ฐาน septum enhance ชัด",
"E":"Bosniak 2019 ไม่ใช้กับรอยโรคจาก<b>การติดเชื้อ การอักเสบ หลอดเลือด</b> ก้อนที่ส่วน enhance &gt;25% และผู้ป่วยกลุ่มอาการ hereditary RCC — ซีสต์ที่มี septa บางในผู้ป่วยทั่วไปอยู่ในระบบ · จะถูกถ้าชาย 50 ปีไข้สูง ปวดสีข้าง pyuria CT พบรอยโรคไตเป็นน้ำผนังหนาอักเสบ ซึ่งเป็น renal abscess"},
trap="รู้สึกว่า 'septa เยอะ = ซับซ้อน = III' — III ใช้ความหนา ≥4 mm หรือขรุขระเท่านั้น · จำนวน ≥4 เส้นที่บางเรียบเพียงยก II → IIF · อ่านให้แยก 'จำนวน' กับ 'ความหนา'",
summary=["Septa: จำนวนแบ่ง II/IIF (1–3 = II · ≥4 = IIF) · ความหนาแบ่ง IIF/III (3 mm = IIF · ≥4 mm = III)",
"IV ต้องมี enhancing nodule เท่านั้น",
"IIF: มะเร็งราว 5–10% ส่วนใหญ่โตช้า → CT/MRI ที่ 6, 12 เดือน แล้วปีละครั้งรวม 5 ปี",
"IIF ที่ morphology คงที่ครบ 5 ปี = benign หยุดตาม · upgrade เมื่อหนาขึ้น/มี nodule",
"ไม่ใช้ Bosniak: infection/inflammation/vascular · ส่วน enhance &gt;25% · hereditary RCC syndrome",
"จัดด้วย CT หรือ MRI ที่มีภาพก่อน-หลังฉีด"],
opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — Bosniak 2019 กำหนด many (≥4) smooth thin enhancing septa เป็น IIF ชัดเจนในตารางสไลด์หน้า 8 และลายมือ 'follow up' ตรงกับแผนตามภาพ · ฉบับ 2005 ใช้คำว่า multiple hairline septa โดยไม่มีตัวเลข ตำราเก่าจึงจัดไม่ตรงกัน · แผนตาม 6, 12 เดือนแล้วรายปีถึง 5 ปียังใช้ในปัจจุบัน",
mnemonic="<b>'นับเส้นแยก II/IIF — วัดความหนาแยก IIF/III — หาก้อนแยก IV'</b>",
guide="Silverman SG et al. Bosniak Classification of Cystic Renal Masses, Version 2019 (Radiology 2019;292:475–488); EAU Guidelines on Renal Cell Carcinoma 2025",
variants=["หญิง 60 ปีซีสต์ไต Bosniak IIF ตามภาพ 12 เดือน septum หนาขึ้นเป็น 5 mm → upgrade เป็น III ส่ง urology",
"ชาย 55 ปีซีสต์ไตผนังเรียบหนา 3 mm enhance ไม่มี septa → IIF (ผนังหนาเล็กน้อย) ตามภาพ",
"ผู้ป่วย VHL มีซีสต์ไตหลายอันมี septa → ไม่ใช้ Bosniak ทั่วไป ติดตามตามแนวทาง VHL",
"MRI พบซีสต์ไตสว่างไม่สม่ำเสมอบน fat-saturated T1 ไม่มีส่วนหนา → IIF ตามเกณฑ์ MRI"])
save(Q, OUT)

# ---------- ตัดความยาว 8 ธ.ค. (ผู้ใช้สั่ง: ยาวเท่า Gen Sx / 78 / L28 ไม่เกิน — เนื้อหา/คำตอบเดิม) ----------
Q["1"]["interp"]="ชาย DM ไข้สูงหนาวสั่น ปวดสีข้าง CVA tenderness ปัสสาวะมี WBC + bacteria · CT ก้อนน้ำ rim enhance + fat stranding → ถามวินิจฉัย · ต้องใช้หลักว่า inflammatory process แสดงเป็น mass-like lesion ได้"
Q["1"]["why"]="ก้อนไตต้องแยกก่อนว่าเป็น<b>การอักเสบหรือเนื้องอก</b> — ราย&#8203;นี้มี<b>ไข้สูง หนาวสั่น CVA tenderness pyuria + bacteriuria</b> ร่วมกับ<b>เบาหวาน</b> และ CT เป็นก้อน<b>ภายในเป็นน้ำ ผนังหนา enhance เป็นวง (rim enhancement)</b> + <b>perinephric fat stranding</b> = <b>renal abscess</b> · ส่วนใหญ่เป็น<b>ascending infection</b> (E. coli, Klebsiella) จาก pyelonephritis · ในไทยผู้ป่วย DM ที่มีฝีหลายอวัยวะต้องนึกถึง<b>melioidosis</b> · รักษา: IV antibiotic · ก้อน &lt;3 cm มักหายด้วยยา ก้อน ~3–5 cm ขึ้นไปหรือไม่ดีขึ้นใน 48–72 ชม. → <b>percutaneous drainage</b> · ตามภาพจนก้อนหายเพราะ RCC เนื้อตายเลียนแบบได้ · สไลด์หน้า 3 ลายมือเหนือ Inflammatory <b>\"อาจแสดงเป็น mass-like lesion\"</b> และชีทหน้า 3 <b>\"Renal abscess จะมีประวัติการอักเสบ ผู้ป่วยมักเป็นเบาหวานหรือมีการอักเสบที่ไต และมักจะพบเม็ดโลหิตขาวในปัสสาวะ\"</b>"
Q["1"]["opinion"]="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ไข้ DM pyuria CVA tenderness และ rim enhancement เป็นภาพ abscess ไม่มีนิ่ว (ตัด XGP) มีผนังหุ้มหนอง (ตัด focal pyelonephritis) · สไลด์หน้า 3 และชีทหน้า 3 สอดคล้องกัน · เกณฑ์เจาะระบาย ~3–5 cm มาจาก Campbell-Walsh-Wein 13e"
Q["1"]["variants"]=["ชาย DM อีสาน ฝีหลายก้อนในไต ม้าม ต่อมลูกหมาก → melioidosis ให้ ceftazidime/meropenem ต่อด้วย co-trimoxazole", "ฝีไต 2 cm ไข้ลดหลัง IV antibiotic 48 ชม. → ให้ยาต่อจนครบ ไม่ต้องเจาะระบาย ตามภาพจนก้อนหาย", "รักษาฝีไตครบ 6 สัปดาห์ ก้อนไม่ยุบ ผนังหนามี nodule enhance → คิดถึง RCC เนื้อตาย ประเมินแบบ renal mass", "ผู้ใช้ยาเสพติดทางหลอดเลือด ไข้ ปวดสีข้าง ปัสสาวะไม่พบเชื้อ hemoculture ขึ้น S. aureus → hematogenous renal abscess"]
Q["1"]["wrong"]["A"]="Necrotic RCC เนื้อตายตรงกลางดูเป็นน้ำ มีไข้ได้ แต่ไม่มี pyuria/CVA tenderness ผนังหนาไม่เรียบมี nodule enhance · จะถูกถ้าชาย 62 ปีน้ำหนักลด ปัสสาวะปกติ CT พบก้อนไต 8 cm ผนังหนาไม่เรียบมี nodule enhance ตรงกลางเนื้อตาย"
Q["1"]["wrong"]["C"]="XGP เป็นการอักเสบเรื้อรังที่เกือบทั้งหมดมี<b>นิ่ว staghorn</b> ไตโตไม่ทำงาน — ราย&#8203;นี้ไม่มีนิ่วและไตยังทำงาน · จะถูกถ้าหญิง 50 ปี UTI ซ้ำเรื้อรัง น้ำหนักลด CT พบนิ่ว staghorn ไตซ้ายโต ไม่ขับสี calyces ขยายแบบ bear paw"
Q["1"]["wrong"]["D"]="Focal pyelonephritis (lobar nephronia) คือไตอักเสบที่ยังไม่เป็นหนอง CT เป็นรูปลิ่ม enhance ลดลง <b>ไม่มีของเหลวหรือ rim enhance</b> · จะถูกถ้าหญิง 30 ปีไข้ ปวดสีข้าง pyuria CT พบรูปลิ่ม enhance ลดลงในไตขวา ไม่มีก้อนน้ำหรือผนังหุ้ม"
Q["1"]["wrong"]["E"]="Primary renal lymphoma พบน้อยมาก CT เป็นก้อน solid เนื้อเดียว enhance น้อย ไม่มีผนังหุ้มหนอง ไม่มี pyuria · จะถูกถ้าชาย 60 ปีไข้ เหงื่อออกกลางคืน น้ำหนักลด CT พบก้อน solid enhance น้อยในไตข้างเดียว biopsy เป็น DLBCL"
Q["2"]["why"]="ก้อนไตที่พบโดยบังเอิญต้อง characterize เป็นลำดับ: ไม่มีไข้หรือ pyuria → ไม่ชี้ inflammatory → ขั้นแรกคือ<b>แยกว่าเป็นถุงน้ำ (cystic) หรือเนื้อตัน (solid)</b> ด้วย imaging เพราะกำหนดทางเดินต่อ: <b>cystic</b> → จัด <b>Bosniak 2019</b> ด้วย CT/MRI (I/II ไม่ต้องตาม · IIF ตามภาพ · III/IV ส่ง urology) · <b>solid</b> → ดูว่า <b>enhance &gt;15 HU</b> และ<b>มีไขมัน</b> (≤ −20 HU = AML) หรือไม่ ถ้า enhance ไม่มีไขมัน = <b>RCC จนกว่าจะพิสูจน์ได้</b> · US เป็นด่านแรก (anechoic + ผนังบาง + posterior acoustic enhancement = simple cyst) ถ้าไม่ใช่ simple cyst ชัด → <b>CT renal mass protocol</b> หรือ MRI · การเจาะชิ้นเนื้อ ส่งปัสสาวะ หรือเจาะเลือดหา marker ไม่ช่วย characterize ในขั้นนี้ · สไลด์หน้า 3 ไฮไลต์ <b>\"Cystic VS Solid mass\"</b> และชีทหน้า 3 <b>\"การใช้อัลตราซาวนด์จะช่วยแยกได้ว่าเป็นก้อนเนื้อหรือถุงน้ำ\"</b>"
Q["2"]["opinion"]="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 3 วางหลัก Cystic VS Solid mass และชีทหน้า 3 ให้อัลตราซาวนด์แยกก้อนเนื้อกับถุงน้ำ ตรงกับ AUA Renal Mass 2021 · ชีทว่า biopsy ไม่ใช้โดยทั่วไป ยังถูกในบริบทนี้ แม้ EAU 2025 ยอมรับ biopsy มากขึ้นในบางกลุ่ม"
Q["2"]["wrong"]["B"]="Core needle biopsy ใช้เมื่อผลจะเปลี่ยนการรักษา — ไม่ใช่ขั้นแรกก่อนรู้ว่าก้อนเป็นน้ำหรือเนื้อ · จะถูกถ้าชาย 65 ปีมะเร็งปอดระยะแพร่กระจาย พบก้อนไต solid enhance ใหม่ 3 cm ต้องแยก metastasis จาก RCC ปฐมภูมิ"
Q["2"]["wrong"]["C"]="Urine cytology ไวต่อ high-grade urothelial CA แต่<b>ไม่มีประโยชน์ใน RCC</b> ที่เซลล์ไม่หลุดลงปัสสาวะ · จะถูกถ้าชาย 68 ปีสูบบุหรี่ gross hematuria CT urography พบ filling defect ใน renal pelvis ต้องการตรวจไม่รุกล้ำหาเซลล์มะเร็ง"
Q["2"]["wrong"]["D"]="ยังไม่มี serum tumor marker ที่ specific สำหรับ RCC (ต่างจาก AFP/β-hCG/LDH ของ germ cell tumor) Ca หรือ ALP สูงเป็นเพียง paraneoplastic · ไม่มีสถานการณ์ใดที่การหา tumor marker ในเลือดเป็นขั้นแรกของการ characterize ก้อนไต"
Q["2"]["wrong"]["E"]="Radical nephrectomy ก่อน characterize เกินเหตุ — ก้อนไตบังเอิญจำนวนมากเป็นซีสต์หรือ benign และ RCC T1a เลือก partial nephrectomy · ไม่มีสถานการณ์ใดที่ตัดไตทั้งข้างเพื่อเอาชิ้นเนื้อเป็นขั้นแรก ต้องได้ข้อมูลจาก imaging ก่อน"
Q["3"]["opinion"]="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 4 ระบุ Most common benign kidney lesions และ &gt;70% of asymptomatic kidney masses สอดคล้องกับ Campbell-Walsh-Wein 13e · โจทย์ไม่ได้ให้ลักษณะภาพจึงตอบตามความชุก ถ้าเป็น solid enhancing mass คำตอบจะเปลี่ยนเป็น RCC"
Q["3"]["variants"]=["ชาย 70 ปี US พบก้อนไต anechoic กลม ผนังบาง posterior enhancement → simple cyst ไม่ต้องตามหรือรักษา", "ทารกแรกเกิด ไตโตสองข้าง ปอดเล็ก oligohydramnios → ARPKD (familial cystic disease ไม่ใช่ sporadic)", "ฟอกเลือด 10 ปี ซีสต์เล็กหลายอันในไตฝ่อสองข้าง → acquired cystic kidney disease เสี่ยง papillary RCC ต้อง screen", "เด็ก 3 ปี คลำก้อนท้องเรียบ ไม่ข้าม midline US พบ solid renal mass → Wilms tumor (ก้อนไต solid ที่พบบ่อยสุดในเด็ก)"]
Q["3"]["wrong"]["B"]="RCC เป็น<b>มะเร็งไตที่พบบ่อยสุด</b>ในผู้ใหญ่ กว่าครึ่งพบโดยบังเอิญ แต่ในก้อนไตไม่มีอาการพบน้อยกว่าซีสต์มาก · จะถูกถ้าชาย 64 ปีสูบบุหรี่ CT พบก้อน solid enhance &gt;15 HU ไม่มีไขมัน ถามว่าเป็นอะไรมากที่สุด"
Q["3"]["wrong"]["C"]="AML เป็น benign solid tumor ที่พบบ่อยสุด (ความชุก ~0.3–0.4%) พบในหญิงมากกว่า CT มีไขมัน ≤ −20 HU — แต่น้อยกว่าซีสต์มาก · จะถูกถ้าหญิง 45 ปี US พบก้อน hyperechoic สว่างเท่าไขมันรอบไต และ CT พบบริเวณ −40 HU ในก้อน"
Q["3"]["wrong"]["D"]="Oncocytoma เป็น benign solid tumor ราว 3–7% ของ solid renal mass อาจมี central scar แต่ภาพแยกจาก RCC ไม่ได้ · จะถูกถ้าก้อนไต enhance มี central scar หลัง partial nephrectomy พยาธิพบ oncocytes cytoplasm eosinophilic เรียงเป็นรัง"
Q["3"]["wrong"]["E"]="UTUC (5–10% ของ urothelial tumor) มาด้วย painless gross hematuria เห็นเป็น filling defect ใน collecting system ไม่ใช่ก้อนในเนื้อไต · จะถูกถ้าชาย 70 ปีสูบบุหรี่ gross hematuria CT urography พบ filling defect ใน renal pelvis"
Q["4"]["opinion"]="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ภาพเป็น ADPKD ชัด (ซีสต์สองข้างนับไม่ถ้วน ซีสต์ตับ ครอบครัวฟอกไตและ aneurysm) · ลายมือหน้า 4 'ส่วนใหญ่ → ESRD' ถูกสำหรับ PKD1 แต่ PKD2 เสื่อมช้ากว่ามาก · KDIGO ADPKD 2025 ให้ tolvaptan ในกลุ่มเสี่ยงสูงตาม Mayo class"
Q["4"]["wrong"]["A"]="Sporadic cyst พบบ่อยสุด ปัจจัยเสี่ยงคืออายุ ชาย HT แต่มักมีไม่กี่อัน ไตขนาดปกติ ไม่มีซีสต์ตับ ไม่ถ่ายทอดในครอบครัว · จะถูกถ้าชาย 75 ปี HT US พบซีสต์ผนังบาง 2 อันในไตขวา ไตขนาดปกติ ไม่มีประวัติครอบครัวโรคไต"
Q["4"]["wrong"]["B"]="Autosomal recessive = ARPKD (PKHD1) แสดงอาการตั้งแต่ในครรภ์/ทารก: ปอดเล็ก ไตโตสองข้าง + congenital hepatic fibrosis · จะถูกถ้าทารกแรกเกิดมีประวัติ oligohydramnios หายใจลำบากจากปอดเล็ก ไตโตสองข้าง echogenic พ่อแม่ไม่เป็นโรค"
Q["4"]["wrong"]["C"]="Laparoscopic unroofing/decortication ช่วย<b>ลดปวด</b>จากซีสต์ใหญ่ แต่ไม่ชะลอการเสื่อมของไต · ไม่มีสถานการณ์ใดที่การ unroof ซีสต์ทั้งหมดป้องกันไตวายใน ADPKD ได้ เพราะซีสต์เกิดจากความผิดปกติทางพันธุกรรมของท่อไตทุกส่วนและเกิดใหม่ตลอด"
Q["4"]["wrong"]["E"]="1.9 mm/ปีเป็นอัตราโตของ <b>sporadic simple cyst</b> — ซีสต์ ADPKD โตเร็วกว่ามาก total kidney volume เพิ่มราว 5% ต่อปีและใช้พยากรณ์การเสื่อมของไต · จะถูกถ้าชาย 70 ปีมีซีสต์เดี่ยว Bosniak I ในไตซ้าย ตามภาพ 5 ปีโตขึ้นราว 1 cm ไม่มีอาการ"
Q["5"]["opinion"]="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — โต ~1.7 mm/ปี ตรงกับ 1.9 mm/year ในสไลด์หน้า 5 และไม่มีอาการ · Bosniak 2019 ให้ I/II ไม่ต้องตามภาพ สอดคล้องกับลายมือ 'โตช้า' · ข้อระวัง: ถ้ามี septa หรือผนังหนาขึ้นต้องจัด Bosniak ใหม่แม้ขนาดไม่เปลี่ยน"
Q["5"]["variants"]=["ชาย 80 ปีซีสต์ simple 4 cm ตามภาพ 5 ปีขนาดแทบไม่เปลี่ยน → อัตราโตลดลงตามอายุ ไม่ต้องทำอะไร", "หญิง 50 ปีซีสต์ simple 10 cm เบียด renal pelvis เกิด hydronephrosis และปวด → รักษาเพราะมีอาการ (laparoscopic unroofing)", "ซีสต์ Bosniak IIF ตามภาพครบ 5 ปี โตเล็กน้อยแต่ morphology คงเดิม → หยุดตามภาพได้", "CT portal venous phase พบรอยโรคไตเนื้อเดียว 25 HU ผนังบาง → Bosniak II (21–30 HU portal venous) ไม่ต้องตามภาพ"]
Q["5"]["wrong"]["A"]="มะเร็งในซีสต์ประเมินจาก<b>morphology</b> (ผนัง/septa หนา nodule enhance) ไม่ใช่ขนาดที่โตช้าตามธรรมชาติ · จะถูกถ้าหญิง 60 ปีมีซีสต์ Bosniak IIF ที่ตามภาพ แล้ว CT ซ้ำพบ enhancing nodule 6 mm ใหม่บนผนัง (upgrade เป็น IV)"
Q["5"]["wrong"]["B"]="Aspiration ใช้บรรเทาซีสต์ใหญ่ที่ปวด/อุดกั้น กลับเป็นซ้ำสูงถ้าไม่ใส่ sclerosing agent — 1.7 mm/ปีไม่ใช่การโตเร็ว · ไม่มีสถานการณ์ใดที่การโตของ simple cyst ไม่มีอาการเป็นข้อบ่งชี้ aspiration เพราะรักษาเพื่อลดอาการ"
Q["5"]["wrong"]["C"]="ซีสต์ติดเชื้อมาด้วย<b>ไข้ ปวดสีข้าง</b> เม็ดเลือดขาวสูง ผนังหนา enhance มี debris — ราย&#8203;นี้ไม่มีอาการ ภาพยัง simple · จะถูกถ้าหญิง 60 ปีมีซีสต์ไตเดิม ไข้ 39 °C ปวดสีข้าง เม็ดเลือดขาวสูง CT พบซีสต์ผนังหนาขึ้น enhance มีตะกอน"
Q["5"]["wrong"]["E"]="เลือดออกในซีสต์ทำให้ปวดเฉียบพลัน ซีสต์ทึบขึ้น ถ้าเนื้อในไม่สม่ำเสมอและ CT บอก enhancement ไม่ได้จึงใช้ MRI · จะถูกถ้าชาย 55 ปีปวดสีข้างเฉียบพลัน CT ฉีดสารเฟสเดียวพบซีสต์เดิมกลายเป็นเนื้อ heterogeneous ประเมิน enhancement ไม่ได้"
Q["6"]["interp"]="หญิงปวดสีข้างตื้อเรื้อรัง ไม่มีไข้ UA ปกติ ซีสต์ simple 9 cm ใกล้ hilum + calyces ขยาย ureter ไม่ขยาย → ถามกลไกปวด · หลัก: ซีสต์ใหญ่กดเบียด calyx/renal pelvis → hydronephrosis"
Q["6"]["opinion"]="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — calyces ขยายตรงซีสต์ ureter ไม่ขยาย ไม่ติดเชื้อ/เลือดออก ตรงกับ caliceal/renal pelvic obstruction สไลด์หน้า 6 และลายมือ '→ hydronephrosis' · Campbell-Walsh-Wein 13e ตรงกัน · สไลด์ไม่ได้แยก parapelvic cyst ซึ่งอุดกั้นบ่อย"
Q["6"]["variants"]=["ซีสต์ simple 12 cm ใต้ capsule ขั้วล่าง ปวดหน่วงเรื้อรัง ไม่มี hydronephrosis → ปวดจาก capsule distension พิจารณา unroofing", "parapelvic cyst 5 cm ไม่มีอาการ calyces ขยายเล็กน้อย diuretic renogram ไม่อุดกั้น → ติดตามโดยไม่ผ่าตัด", "ผู้ป่วยซีสต์ใหญ่ เจาะดูดแล้วปวดหาย 3 เดือนแล้วกลับมาเพราะซีสต์กลับมาเต็ม → laparoscopic unroofing", "ADPKD ปวดเรื้อรังจากซีสต์ใหญ่หลายอัน → cyst decortication ลดปวดได้แต่ไม่ชะลอไตเสื่อม"]
Q["6"]["wrong"]["A"]="เลือดออกในซีสต์ทำให้ปวด<b>เฉียบพลัน</b> CT ก่อนฉีดซีสต์<b>ความหนาแน่นสูง</b> — ราย&#8203;นี้ปวดตื้อเรื้อรัง ซีสต์ค่าน้ำ · จะถูกถ้าชาย 60 ปีมีซีสต์ไตเดิม ปวดสีข้างเฉียบพลันหลังยกของหนัก CT ก่อนฉีดซีสต์ 65 HU ไม่ enhance"
Q["6"]["wrong"]["C"]="เนื้องอกลุกลามเข้า collecting system ทำให้มี <b>hematuria</b> และภาพมีผนังหนา/nodule enhance — ซีสต์ simple UA ปกติ · จะถูกถ้าชาย 65 ปี gross hematuria ปวดสีข้าง CT พบ cystic mass ที่มี enhancing nodule ยื่นเข้า renal pelvis"
Q["6"]["wrong"]["D"]="ซีสต์แตกเข้า renal pelvis ทำให้ปวดเฉียบพลันร่วม hematuria ซีสต์ยุบลง — ราย&#8203;นี้ซีสต์ยังใหญ่ ปวดเรื้อรัง · จะถูกถ้าหญิง 50 ปีมีซีสต์ไตใหญ่ ปวดเฉียบพลันและปัสสาวะเป็นเลือดหลังอุบัติเหตุ CT พบซีสต์ยุบและ contrast ไหลเข้าซีสต์"
Q["7"]["interp"]="ชาย 63 ปีมีซีสต์ไตเดิม เกิด painless gross hematuria ใหม่ → ถามสิ่งที่ต้องตัดออกก่อน · หลัก: simple cyst ไม่ทำให้ hematuria · hematuria ในผู้มีซีสต์ → คิดถึง malignancy ที่ลุกลามเข้า collecting system"
Q["7"]["opinion"]="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ลายมือสไลด์หน้า 6 เชื่อม hematuria ใน renal cyst กับ malignancy โดยตรง สอดคล้อง AUA/SUFU 2020 ที่ให้ประเมิน gross hematuria ทุกราย · bladder cancer พบบ่อยกว่า แต่ในตัวเลือก cystic renal malignancy คือสิ่งที่ต้องตัดออกก่อน"
Q["7"]["variants"]=["ซีสต์ไตเดิม gross hematuria CT urography พบซีสต์มี enhancing nodule 8 mm → Bosniak IV ส่งผ่าตัด", "ซีสต์ไตเดิม gross hematuria ซีสต์ยัง simple แต่ cystoscopy พบ papillary tumor ใน bladder → TURBT", "สูบบุหรี่ 40 pack-year มีซีสต์ไตเดิม microscopic hematuria ซ้ำ → ความเสี่ยงสูง ทำ CT urography + cystoscopy", "gross hematuria CT urography และ cystoscopy ปกติ ต่อมลูกหมากโตมีเส้นเลือดเปราะ → hematuria จาก BPH (หลังตัดมะเร็งแล้ว)"]
Q["7"]["wrong"]["A"]="เลือดออกในซีสต์ทำให้ปวดเฉียบพลัน เลือดลงปัสสาวะเฉพาะเมื่อซีสต์แตกเข้า collecting system และในชายสูงอายุสรุปได้หลังตัดมะเร็ง · จะถูกถ้าผู้ป่วย ADPKD อายุ 35 ปี gross hematuria ร่วมปวดสีข้างหลังออกกำลัง"
Q["7"]["wrong"]["B"]="นิ่วทำให้ hematuria ได้แต่มักมี<b>ปวด colic</b> ร้าวลงขาหนีบ — painless gross hematuria ในชายสูงอายุต้องคิดถึงมะเร็งก่อน · จะถูกถ้าชาย 40 ปีปวดบิดสีข้างร้าวลงขาหนีบเฉียบพลัน คลื่นไส้ microscopic hematuria ต้องแยกนิ่วอุดกั้นก่อน"
Q["7"]["wrong"]["C"]="Bacterial cystitis มี<b>dysuria frequency urgency</b> UA มี pyuria/nitrite พบบ่อยในหญิง — ไม่มีอาการระคายเคือง และ hematuria ที่ยังอยู่หลังรักษาต้อง workup ต่อ · จะถูกถ้าหญิง 25 ปีแสบขัด ปัสสาวะบ่อย มีเลือดปนตอนท้าย UA nitrite บวก pyuria"
Q["7"]["wrong"]["E"]="BPH ทำให้ gross hematuria จากหลอดเลือดเปราะได้ แต่เป็น <b>diagnosis of exclusion</b> หลังตัดมะเร็งด้วย CT urography + cystoscopy · ไม่มีสถานการณ์ใดที่ต่อมลูกหมากโตเป็นสิ่งที่ต้องตัดออกก่อนใน gross hematuria เพราะเป็นสาเหตุ benign"
Q["8"]["interp"]="ซีสต์ไตผนังบางเรียบ 1 mm มี septa บางเรียบ 2 เส้น enhance เล็กน้อย ค่าน้ำ ไม่มี nodule → ถามจัด Bosniak · หลัก: จำนวน (1–3) และความหนา (≤2 mm) ของ septa ตัดสิน I vs II vs IIF ด้วย CT หรือ MRI"
Q["8"]["opinion"]="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — septa บาง 1 mm สองเส้น ผนังบาง ค่าน้ำ ตรงเกณฑ์ II ในตารางสไลด์หน้า 8 · Bosniak 2019 ต่างจากฉบับ 2005 (hairline septa) ที่กำหนดตัวเลขความหนา (≤2/3/≥4 mm) และจำนวน septa ชัดเจน · ฉบับ 2019 ยังเป็นฉบับปัจจุบัน"
Q["8"]["variants"]=["CT ก่อนฉีดพบรอยโรคไตเนื้อเดียว 2 cm 80 HU ขอบเรียบ → Bosniak II (hyperattenuating ≥70 HU) ไม่ต้องตามภาพ", "แพ้สารทึบรังสี MRI พบซีสต์ไต T2 สว่างเท่า CSF ผนังบาง septum 1 เส้น → Bosniak II จัดด้วย MRI ได้", "ซีสต์ไตมี calcification หนาที่ผนัง ไม่มีผนังหนาหรือ nodule enhance → calcification อย่างเดียวไม่ยกระดับ ยังเป็น II", "US พบซีสต์ไตมี septa → ต้องจัด Bosniak ด้วย CT/MRI ก่อน ไม่ใช้ US"]
Q["8"]["wrong"]["A"]="Bosniak I = simple cyst ผนัง ≤2 mm ของเหลว −9 ถึง 20 HU <b>ไม่มี septa หรือ calcification</b> — ราย&#8203;นี้มี septa 2 เส้น · จะถูกถ้าชาย 60 ปี CT พบซีสต์ไต 4 cm ผนังเรียบ 1 mm ของเหลว 5 HU ไม่มี septa ไม่มี calcification ไม่มี nodule"
Q["9"]["why"]="Bosniak 2019 แยก III กับ IV ด้วย<b>รูปร่างของส่วนที่ enhance</b>: <b>III</b> = ผนังหรือ septa ที่ <b>enhance และหนา ≥4 mm</b> หรือ <b>enhance และขรุขระ</b> (นูน <b>≤3 mm ขอบป้าน</b>) · <b>IV</b> = <b>enhancing nodule</b> คือนูน <b>≥4 mm ขอบป้าน</b> หรือ<b>นูนขนาดใดก็ได้ที่ขอบแหลม</b> · ส่วน IIF หนาเพียง <b>3 mm</b> · ราย&#8203;นี้ผนัง 5 mm และ septum 4 mm เรียบ enhance ไม่มี nodule = <b>Bosniak III</b> · ความเสี่ยงมะเร็งราว <b>50%</b> (indeterminate) → ส่ง urology รักษาเหมือนมะเร็ง แต่ AUA/EAU ยอมรับ <b>active surveillance</b> ในผู้สูงอายุหรือ comorbid สูง · ถ้าส่วน enhance &gt;25% ของก้อน จัดเป็น solid mass · สไลด์หน้า 8 ตาราง III <b>\"One or more enhancing thick (≥4 mm width) or enhancing irregular (displaying ≤ 3-mm obtusely margined convex protrusion[s]) walls or septa\"</b> ลายมือ <b>\"treat เหมือน CA\"</b>"
Q["9"]["opinion"]="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ผนัง 5 mm septum 4 mm เรียบ enhance ไม่มี nodule ตรงนิยาม III สไลด์หน้า 8 · ลายมือ 'treat เหมือน CA' ตรงแนวทางดั้งเดิม แต่ AUA 2021/EAU 2025 ให้ active surveillance ได้ในผู้เสี่ยงผ่าตัดสูง · ตัวเลข ~50% ต่างตามสถาบัน"
Q["9"]["wrong"]["B"]="Bosniak IIF คือผนังหรือ septa <b>หนาขึ้นเล็กน้อย 3 mm</b> หรือ septa บาง ≥4 เส้น ตามภาพ 6, 12 เดือนแล้วปีละครั้งรวม 5 ปี — ราย&#8203;นี้หนา 4–5 mm · จะถูกถ้าหญิง 57 ปี CT พบซีสต์ไตผนังเรียบหนา 3 mm enhance ไม่มี septum หนาหรือ nodule"
Q["9"]["wrong"]["E"]="Bosniak 2019 ใช้เฉพาะก้อนที่ส่วน enhance <b>≤25%</b> ถ้ามากกว่าจัดเป็น <b>solid mass ที่มี cystic/necrotic change</b> — ราย&#8203;นี้ส่วน enhance น้อย · จะถูกถ้าหญิง 66 ปี CT พบก้อนไต 5 cm ส่วน enhance เป็นเนื้อตันราว 60% มีบริเวณน้ำตรงกลาง"
Q["10"]["opinion"]="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — Bosniak 2019 กำหนด many (≥4) smooth thin enhancing septa เป็น IIF ในสไลด์หน้า 8 ลายมือ 'follow up' ตรงแผนตามภาพ · ฉบับ 2005 ใช้ multiple hairline septa ไม่มีตัวเลข · แผนตาม 6, 12 เดือนแล้วรายปีถึง 5 ปียังใช้อยู่"
Q["10"]["wrong"]["E"]="Bosniak 2019 ไม่ใช้กับรอยโรค<b>ติดเชื้อ อักเสบ หลอดเลือด</b> ก้อนที่ส่วน enhance &gt;25% และ hereditary RCC — ซีสต์ septa บางในผู้ป่วยทั่วไปอยู่ในระบบ · จะถูกถ้าชาย 50 ปีไข้สูง ปวดสีข้าง pyuria CT พบรอยโรคไตเป็นน้ำผนังหนา (renal abscess)"
save(Q, OUT)
