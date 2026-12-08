import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r10.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 91, [47, 's7'],
 stem="A 67-year-old man underwent radical nephroureterectomy with bladder cuff excision for a 2.5-cm low-grade noninvasive urothelial carcinoma of the left renal pelvis. Preoperative cystoscopy was normal, and surgical margins were negative. Which is the most likely site of subsequent tumor, and how should it be monitored?",
 opts=["Contralateral upper tract, by retrograde pyelography every three months",
       "Bladder, by cystoscopy at regular intervals",
       "Renal fossa, by ultrasonography every three months",
       "Lungs, by chest radiography every month",
       "Skeleton, by annual radionuclide bone scan"],
 interp="RNU + bladder cuff ครบแล้วสำหรับ UTUC low-grade ไม่ลุกลาม margin ลบ → ถามตำแหน่งที่มะเร็งเกิดใหม่บ่อยสุดและวิธีติดตาม ต้องใช้หลัก field change/seeding ของ urothelium",
 why="Urothelial carcinoma เป็นโรคของ<b>เยื่อบุทั้งระบบ (field change)</b> และเซลล์จากส่วนบน<b>หลุดลงไปเกาะ (seeding)</b> ที่กระเพาะปัสสาวะได้ หลัง RNU จึงพบ<b>มะเร็งกระเพาะปัสสาวะตามมา 22–47% (EAU ~30%)</b> ส่วนใหญ่ใน 2 ปีแรก บ่อยกว่าไตอีกข้าง (~2–6%) มาก · เสี่ยงขึ้นใน: ชาย เคยเป็น bladder cancer, cytology บวก, เคยทำ URS biopsy, ตัด bladder cuff ไม่ครบ · ป้องกันด้วย <b>single postoperative intravesical chemotherapy</b> · EAU 2025 low-risk: <b>cystoscopy ที่ 3 เดือน → อีก 9 เดือน → ปีละครั้งถึง 5 ปี</b> · high-risk เพิ่ม cytology ทุก 6 เดือนใน 2 ปี + CT urography/CT ทรวงอก · ชีทหน้า 7 <b>\"หลังการผ่าตัดจะต้องส่องกล้องตรวจกระเพาะปัสสาวะเป็นระยะ\"</b>",
 wrong={
  "A":"ไตอีกข้างเกิดมะเร็งเพียง ~2–6% และ retrograde pyelography ทุก 3 เดือนรุกล้ำเกินจำเป็น (ใช้ CT urography) · จะถูกถ้า ผู้ป่วย Lynch syndrome หลัง RNU ที่ CT นัดพบ filling defect ใหม่ในไตอีกข้าง และแพ้สารทึบรังสีจนต้องดูด้วย retrograde pyelography",
  "C":"Renal fossa recurrence พบในโรค high-grade ≥pT3 หรือ margin บวก ไม่ใช่ low-grade noninvasive · จะถูกถ้า หญิงตั้งครรภ์หลัง RNU พยาธิ pT3 margin บวก — ห่วง local recurrence และเลี่ยงรังสีด้วย US ชั่วคราว",
  "D":"ปอดเป็น distant metastasis ของโรคลุกลาม ไม่ใช่หลัง low-grade noninvasive และ CXR ทุกเดือนไม่มี guideline ใดใช้กับ UTUC · ไม่มีสถานการณ์ใดในปัจจุบันที่ใช้ CXR ทุกเดือนติดตามมะเร็ง เพราะเฝ้าระวังปอดด้วย CT ทรวงอกทุก 3–6 เดือน",
  "E":"Bone scan ใช้เมื่อปวดกระดูกหรือ ALP สูงในโรคลุกลาม ไม่ใช่การติดตามประจำของ UTUC · จะถูกถ้า ผู้ป่วยมะเร็งต่อมลูกหมาก high-risk ที่ PSA กลับขึ้นเร็วหลังผ่าตัด — กระดูกเป็นตำแหน่งแพร่กระจายบ่อยสุด"},
 trap="คิดว่าเอาไต ท่อไต และ cuff ออกครบแล้ว มะเร็งน่าจะไปไตอีกข้างหรือไปไกล — ตัวแยก: urothelium ที่เหลือมากสุดคือกระเพาะปัสสาวะ seeding ทำให้กลับเป็นที่นั่นบ่อยสุด",
 summary=["หลัง RNU ตำแหน่งที่มะเร็งเกิดใหม่บ่อยสุด = กระเพาะปัสสาวะ 22–47% (EAU ~30%) → cystoscopy เป็นระยะ",
  "กลไก: field change + intraluminal seeding จากบนลงล่าง",
  "ไตอีกข้างเพียง ~2–6%",
  "EAU 2025 low-risk: cystoscopy 3 เดือน → อีก 9 เดือน → ปีละครั้งถึง 5 ปี",
  "high-risk: + cytology ทุก 6 เดือนใน 2 ปี + CT urography และ CT ทรวงอก",
  "ลดการกลับเป็น: single postoperative intravesical chemotherapy",
  "ก่อนผ่าตัดก็ต้อง cystoscopy หา concomitant bladder cancer (สไลด์หน้า 47)"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 7 ให้ส่องกล้องกระเพาะปัสสาวะเป็นระยะหลังผ่าตัด และสไลด์หน้า 47 ใช้ cystoscopy หา concomitant bladder cancer · ชีทให้อัตรา 30–50% ส่วน EAU UTUC 2025 ให้ 22–47% (~30%) ไม่กระทบคำตอบ · ชีทไม่มีตารางนัด ปัจจุบันแยกตาม low/high-risk",
 mnemonic="<b>'ท่อบนหาย กระเพาะยังอยู่ — ส่องกระเพาะตลอด'</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 (Follow-up, Disease management); NCCN Clinical Practice Guidelines in Oncology: Bladder Cancer (Upper GU tract tumors) 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["หลัง RNU พยาธิ pT2 high-grade N0 → adjuvant platinum-based chemotherapy (POUT) + CT ทุก 6 เดือน",
  "จบ RNU ไม่มี bladder perforation → mitomycin C เข้ากระเพาะปัสสาวะครั้งเดียวหลังผ่าตัด",
  "หลัง RNU 8 เดือน cystoscopy พบ papillary tumor 1 cm → TURBT รักษาแบบ NMIBC ไม่ใช่ distant metastasis",
  "เคยเป็น NMIBC มาก่อน UTUC high-risk → หลัง RNU cystoscopy + cytology ทุก 3 เดือนใน 2 ปีแรก"])

mk(Q, 92, [48, 's7'],
 stem="A 70-year-old man has painless hematuria and a right ureteral filling defect on CT urography. Which test establishes the diagnosis?",
 opts=["Ureteroscopy with biopsy",
       "Percutaneous CT-guided needle biopsy",
       "Repeat CT urography in three months",
       "Voided urine culture and sensitivity",
       "Diuretic renography with MAG3"],
 interp="ชายสูงอายุ hematuria ไม่ปวด + filling defect ใน ureter = สงสัย UTUC → ถามการตรวจที่ยืนยันการวินิจฉัย ต้องใช้หลักว่าต้องได้ชิ้นเนื้อจากในท่อไตผ่านกล้อง",
 why="Filling defect ใน ureter: <b>urothelial carcinoma</b>, นิ่ว uric acid (non-contrast CT ยังทึบกว่าเนื้องอกชัด), ลิ่มเลือด, fungal ball, sloughed papilla · ผู้สูงอายุ hematuria ไม่ปวดต้องคิดถึงมะเร็งก่อน · ยืนยันด้วย <b>ureteroscopy (URS) เห็นก้อน + biopsy</b> ได้<b>ชนิดและ grade</b> (&gt;90%) เพื่อแบ่ง low/high-risk ร่วมกับ <b>urine cytology</b> (selective จากท่อไตไวกว่า voided) · ข้อจำกัด: ชิ้นเล็กมัก<b>บอก stage ไม่ได้ และ undergrade ได้</b> · URS ก่อน RNU เพิ่ม bladder recurrence EAU 2025 จึงทำเมื่อ CT + cytology ยังไม่พอ · ห้ามเจาะผ่านผิวหนังเข้าก้อนในโพรงท่อไต (<b>seeding</b>) · สไลด์หน้า 48 <b>\"Ureterorenoscope (URS) – For diagnosis: biopsy\"</b>",
 wrong={
  "B":"เจาะผ่านผิวหนังเข้าก้อนในโพรงท่อไตเสี่ยง seeding ตามทางเข็มและได้ชิ้นเนื้อไม่ดี · จะถูกถ้า ผู้ป่วย lymphoma มีก้อน solid ในเนื้อไต 3 cm ซึ่งผลชิ้นเนื้อจะเปลี่ยนการรักษาจากผ่าตัดเป็นเคมีบำบัด",
  "C":"CT ซ้ำไม่ได้ให้พยาธิ และปล่อยมะเร็งที่อาจ high-grade ลุกลามไป 3 เดือน · จะถูกถ้า ชายหนุ่มได้ warfarin เกินขนาด hematuria มาก CT พบ filling defect เข้าได้กับลิ่มเลือด cystoscopy/cytology ปกติ — ถ่ายภาพซ้ำหลังลิ่มเลือดสลาย",
  "D":"Urine culture ยืนยันการติดเชื้อ ไม่บอกเนื้องอก และ hematuria ไม่ปวดไม่มีไข้ไม่ชวนติดเชื้อ · จะถูกถ้า หญิงอายุ 30 ปีไข้ ปวดเอว ปัสสาวะแสบขัด pyuria CT ไม่มี filling defect — urine culture ยืนยัน acute pyelonephritis",
  "E":"MAG3 บอก split function และว่า obstruction จริงไหม ไม่บอกว่าสิ่งที่อุดคืออะไร · จะถูกถ้า หญิงอายุ 25 ปีปวดเอวหลังดื่มน้ำมาก CT พบ hydronephrosis ตันที่ UPJ ไม่มีก้อนหรือนิ่ว — diuretic renography ยืนยัน UPJ obstruction"},
 trap="เห็นก้อนบน CT แล้วนึกถึงเจาะชิ้นเนื้อผ่านผิวหนังแบบก้อนในเนื้อไต — ตัวแยก: ก้อนอยู่ใน<b>โพรงท่อไต</b> ต้องเข้าทางในท่อด้วย URS (เห็น + biopsy) และเลี่ยง seeding",
 summary=["ยืนยัน UTUC = ureteroscopy + biopsy (ชนิด + grade) ± urine cytology",
  "Differential filling defect: มะเร็ง · นิ่ว uric acid · ลิ่มเลือด · fungal ball · sloughed papilla",
  "URS biopsy บอก grade ได้ &gt;90% แต่ stage มักประเมินไม่ได้ และ undergrade ได้",
  "Cytology: voided ไวต่ำ · selective/barbotage ไวกว่า โดยเฉพาะ high-grade",
  "EAU 2025: diagnostic URS เมื่อ CT urography + cytology ไม่พอ (URS เพิ่ม bladder recurrence)",
  "ไม่เจาะผ่านผิวหนังเข้าก้อนในท่อไต · cystoscopy ทุกรายหา bladder tumor"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 48 ให้ URS for diagnosis: biopsy คู่กับ urine cytology และชีทหน้า 7 กล่าวถึง brush biopsy กับ ureterorenoscope · EAU UTUC 2025 เสริมว่าไม่ต้อง URS ทุกรายถ้า CT + cytology ชัดพอ แต่เมื่อต้องการพยาธิยืนยัน URS + biopsy ยังเป็นมาตรฐาน",
 mnemonic="<b>'ก้อนในท่อ ส่องท่อตัด — ไม่เจาะทะลุผิว'</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 (Diagnosis); NCCN Clinical Practice Guidelines in Oncology: Bladder Cancer (Upper GU tract tumors) 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["Filling defect ในกรวยไต non-contrast CT พบค่า 400 HU → นิ่ว ไม่ใช่เนื้องอก (เนื้องอกก่อนฉีดสีมัก &lt;100 HU)",
  "UTUC ก้อน 5 cm ในกรวยไต CT ลุกลามเนื้อไตชัด cytology high-grade → ไป RNU ได้โดยไม่ต้อง URS",
  "Cytology high-grade แต่ cystoscopy ปกติ CT ไม่เห็นก้อน → selective upper tract cytology + URS หา CIS ของท่อไต",
  "สงสัย UTUC ทุกราย → cystoscopy หา concomitant bladder cancer ก่อนวางแผน"])

mk(Q, 93, [48],
 stem="A 62-year-old man has painless hematuria. CT urography shows a single 1-cm filling defect in an upper-pole calyx of the left kidney without wall thickening or hydronephrosis. Voided cytology is negative for high-grade cells, and flexible ureteroscopic biopsy shows low-grade papillary urothelial carcinoma. Which statement best describes the role of ureteroscopy in his further management?",
 opts=["Diagnostic only, with definitive treatment by nephroureterectomy",
       "Better avoided, because it adds intravesical recurrence risk",
       "Used only to relieve obstruction by stent placement",
       "Allows laser ablation of the tumor with kidney preservation",
       "Replaces cystoscopy for detecting concomitant bladder tumors"],
 interp="UTUC ก้อนเดียว 1 cm low-grade cytology ไม่ high-grade CT ไม่ invasive = low-risk → ถามว่า URS มีบทบาทอะไรต่อ ต้องใช้หลักว่า URS ทั้งวินิจฉัยและรักษาได้ (tumor ablation)",
 why="URS มี 2 บทบาท: <b>วินิจฉัย</b> (เห็นก้อน + biopsy + selective cytology) และ<b>รักษา</b> · ใน <b>low-risk UTUC</b> EAU 2025 ให้ <b>kidney-sparing management เป็นการรักษาหลัก (strong)</b> เพราะ survival ใกล้เคียง RNU แต่เก็บไตไว้ ลดความเสี่ยงไตวาย · ทำโดย <b>flexible URS + laser (Ho:YAG หรือ thulium) ablation</b> ± ตัดด้วย basket/forceps · ทางเลือก: percutaneous เมื่อก้อนใหญ่หรือ calyx ที่ URS เข้าไม่ถึง (เสี่ยง seeding ทางผิวหนัง) · ข้อแลกเปลี่ยน: <b>upper tract recurrence สูง</b> ต้อง<b>second-look URS ภายใน 8 สัปดาห์</b> และติดตามทั้ง upper tract (CT urography ที่ 3, 6 เดือน แล้วปีละครั้ง) และกระเพาะปัสสาวะ · ไม่ใช้ใน high-risk ยกเว้นไตข้างเดียว/ไตเสื่อม (imperative) · สไลด์หน้า 48 <b>\"For treatment: tumor ablation\"</b>",
 wrong={
  "A":"URS เพื่อวินิจฉัยแล้วไป RNU เป็นแนวทางของ high-risk ไม่ใช่ก้อน low-risk ที่ EAU ให้เก็บไตเป็นหลัก · จะถูกถ้า ผู้ป่วยมีก้อนกรวยไต 4 cm biopsy high-grade cytology บวก ไตอีกข้างปกติ — URS มีบทบาทวินิจฉัยแล้วรักษาด้วย RNU",
  "B":"URS เพิ่ม intravesical recurrence จริง แต่ก้อน low-risk ต้องใช้ URS ทั้งวินิจฉัยและรักษา · จะถูกถ้า ผู้ป่วยก้อนกรวยไต 5 cm CT ลุกลามเนื้อไตชัด cytology high-grade และวางแผน RNU อยู่แล้ว — URS ไม่เพิ่มข้อมูลจึงเลี่ยงได้",
  "C":"ใส่ stent เพื่อระบายเป็นแค่บรรเทาการอุดตัน ไม่ได้รักษาก้อน และก้อนนี้ไม่มี hydronephrosis · จะถูกถ้า ผู้ป่วยนิ่วอุดท่อไตร่วมกับไข้ hydronephrosis ติดเชื้อ (obstructed infected kidney) — URS ใช้เพียงใส่ stent ระบาย ห้ามยิงนิ่วตอนติดเชื้อ",
  "E":"URS ผ่านกระเพาะปัสสาวะก็จริง แต่ไม่ใช่การตรวจกระเพาะปัสสาวะอย่างเป็นระบบ ต้องทำ cystoscopy (± cytology) แยกทุกราย · ไม่มีสถานการณ์ใดที่ URS ใช้แทน cystoscopy หา bladder tumor เพราะ guideline ให้ cystoscopy เป็นขั้นตอนบังคับของ work-up UTUC"},
 trap="จำว่า URS = เครื่องมือวินิจฉัย หรือ URS = อันตราย seeding แล้วตัดทิ้ง — ตัวแยก: ก้อนครบเกณฑ์ low-risk ทั้งหมด → URS เป็นทั้งตัววินิจฉัยและตัวรักษา (ablation) เก็บไตไว้",
 summary=["Low-risk UTUC → URS laser ablation เก็บไต = การรักษาหลัก (EAU 2025 strong)",
  "URS 2 บทบาท: diagnosis (biopsy) · treatment (tumor ablation) — สไลด์หน้า 48",
  "Laser: Ho:YAG หรือ thulium · percutaneous เมื่อก้อนใหญ่หรือ calyx เข้าไม่ถึง",
  "Second-look URS ภายใน 8 สัปดาห์ · upper tract recurrence สูง ต้องติดตามเข้ม",
  "ติดตาม low-risk หลัง kidney-sparing: cystoscopy 3, 6 เดือน แล้วปีละครั้ง + CT urography 3, 6 เดือน แล้วปีละครั้ง",
  "High-risk ใช้ kidney-sparing เฉพาะ imperative (ไตข้างเดียว ไตเสื่อม) หรือก้อน distal ureter บางราย"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 48 แยกบทบาท URS เป็น For diagnosis: biopsy และ For treatment: tumor ablation ตรงกับ EAU UTUC 2025 ที่ให้ kidney-sparing เป็นทางเลือกหลักของ low-risk และให้ second-look URS ภายใน 8 สัปดาห์ · ก้อนในโจทย์ครบเกณฑ์ low-risk ทั้งหมด",
 mnemonic="<b>'URS = ตาเห็น + มือตัด + เลเซอร์เผา (low-risk)'</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 (Kidney-sparing management, Follow-up); NCCN Clinical Practice Guidelines in Oncology: Bladder Cancer (Upper GU tract tumors) 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ก้อน low-grade 1.5 cm ใน lower-pole calyx ที่ flexible URS งอเข้าไม่ถึง → percutaneous antegrade resection/ablation",
  "หลัง laser ablation 6 สัปดาห์ → second-look URS ยืนยันว่าไม่มีก้อนเหลือ",
  "ไตข้างเดียวมี UTUC high-grade 1.5 cm → พิจารณา endoscopic ablation รายต่อราย (imperative indication)",
  "low-grade UTUC กระจายในกรวยไตจน laser ทำไม่หมด → mitomycin gel ผ่าน catheter (pyelocalyceal) เป็นทางเลือกเก็บไต"])

mk(Q, 94, [49],
 stem="A 65-year-old man has a 4-cm high-grade urothelial carcinoma of the renal pelvis; the contralateral kidney is normal. Best treatment?",
 opts=["Radical nephroureterectomy with bladder cuff excision",
       "Radical nephrectomy with division of the proximal ureter",
       "Ureteroscopic laser ablation and second-look ureteroscopy",
       "Percutaneous tumor resection with BCG instillation",
       "Systemic therapy alone without surgery"],
 interp="UTUC กรวยไต 4 cm high-grade (high-risk) ไตอีกข้างปกติ ไม่บอกการแพร่กระจาย → ถามการรักษามาตรฐาน ต้องใช้หลัก gold standard ของ high-risk UTUC",
 why="ก้อนนี้เป็น <b>high-risk</b> (high-grade, ≥2 cm) → EAU 2025 <b>RNU สำหรับ high-risk non-metastatic UTUC (strong)</b>: เอา<b>ไตพร้อม Gerota's fascia + ท่อไตทั้งเส้น + bladder cuff รอบรูเปิดท่อไต</b> ออกเป็นชิ้นเดียว เพราะมะเร็งกระจายตามเยื่อบุลงล่างและเกิด stump recurrence ถ้าเหลือท่อไต · ผ่าแบบ open, laparoscopic หรือ robotic ได้ แต่<b>ห้ามเปิดทางเดินปัสสาวะ</b> (seeding) · ร่วมกับ <b>template lymphadenectomy</b> (weak) · <b>single intravesical chemotherapy</b> หลังผ่าตัดลด bladder recurrence · <b>adjuvant platinum chemotherapy เมื่อ pT2–T4 หรือ N+</b> (POUT) · ต้องเช็กไตอีกข้าง เพราะหลังเอาไตออก eGFR ลดจน cisplatin อาจให้ไม่ได้ · สไลด์หน้า 49 <b>\"Radical nephroureterectomy with bladder cuff excision\"</b>",
 wrong={
  "B":"Radical nephrectomy ตัดท่อไตส่วนต้นเป็นการผ่าตัดของ RCC ซึ่งไม่ลามตามท่อไต — ใน UTUC จะเหลือ ureter + intramural segment ให้เกิด stump recurrence · จะถูกถ้า ผู้ป่วยมีก้อน solid enhancing 8 cm ในเนื้อไต ไม่ลาม collecting system เข้าได้กับ clear cell RCC",
  "C":"Laser ablation เป็น kidney-sparing สำหรับ low-risk ส่วนก้อน high-grade 4 cm มี understaging และ progression สูง · จะถูกถ้า ผู้ป่วยมีก้อนเดียว 1 cm low-grade biopsy cytology ไม่ high-grade CT ไม่ invasive ไตอีกข้างปกติ",
  "D":"Percutaneous resection + BCG ใช้เก็บไตในกรณีจำเป็น ไม่ใช่เมื่อไตอีกข้างปกติ · จะถูกถ้า ผู้ป่วยมีไตข้างเดียว (imperative) ก้อน papillary ในกรวยไตร่วมกับ CIS ที่ส่องกล้องเอาออกได้ → percutaneous resection แล้วหยอด BCG ทาง nephrostomy",
  "E":"Systemic therapy อย่างเดียวใช้เมื่อโรคแพร่กระจาย ก้อนนี้ไม่มีหลักฐานแพร่กระจายจึงต้องผ่าตัดหวังหาย · จะถูกถ้า ผู้ป่วย UTUC มี metastasis ที่ปอดและตับหลายก้อน — first-line เช่น enfortumab vedotin + pembrolizumab โดยไม่ผ่าตัด"},
 trap="เห็นก้อนอยู่ในไตแล้วคิดว่าผ่าแบบ RCC (radical nephrectomy) พอ — ตัวแยก: UTUC เป็นโรคของเยื่อบุทั้งท่อ ต้องเอาท่อไตทั้งเส้น + bladder cuff",
 summary=["High-risk UTUC + ไตอีกข้างปกติ → radical nephroureterectomy + bladder cuff excision = gold standard",
  "High-risk: high-grade cytology/biopsy · invasion บน CT · ≥2 cm · multifocal · hydronephrosis · variant histology",
  "หลักผ่าตัด: en bloc ไม่เปิดทางเดินปัสสาวะ · open = laparoscopic = robotic ถ้าทำตามหลัก",
  "Template lymphadenectomy ใน high-risk · single intravesical chemotherapy หลังผ่าตัด",
  "Adjuvant platinum chemo เมื่อ pT2–T4 หรือ N+ (POUT)",
  "ลายมือสไลด์หน้า 49: \"ส่วนใหญ่เก็บไตไม่ได้ ∵ ไม่อยากให้แตก\""],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 49 ให้ RNU with bladder cuff excision เป็น gold standard ตรงกับ EAU UTUC 2025 · ลายมือ \"ส่วนใหญ่เก็บไตไม่ได้ ∵ ไม่อยากให้แตก\" สื่อถึงการเอาออก en bloc ไม่ให้เนื้องอกหก แต่ปัจจุบันยังมี template LND, intravesical instillation และ adjuvant chemotherapy ที่สไลด์ไม่ได้ระบุ",
 mnemonic="<b>'UTUC ไตร้าย = ไต + ท่อ + ปาก (cuff)'</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 (Management of high-risk non-metastatic UTUC); Birtle AJ et al. POUT trial (Lancet 2020; J Clin Oncol 2024); NCCN Clinical Practice Guidelines in Oncology: Bladder Cancer 2025",
 variants=["UTUC high-risk eGFR 65 ก่อนผ่าตัด → พิจารณา neoadjuvant cisplatin ก่อน RNU เพราะหลังผ่าตัดไตอาจไม่พอให้ cisplatin",
  "UTUC high-grade ใน distal ureter เท่านั้น ไตดี → distal ureterectomy + reimplant เป็นทางเลือก (EAU weak)",
  "พยาธิหลัง RNU pT3N1 → adjuvant platinum chemotherapy; ถ้าให้ไม่ได้พิจารณา adjuvant nivolumab",
  "UTUC high-grade ในไตข้างเดียว → พิจารณา kidney-sparing รายต่อราย แลกกับ dialysis"])

mk(Q, 95, ['s7', 's8'],
 stem="A 68-year-old man is scheduled for surgery for a high-grade urothelial carcinoma of the left renal pelvis; the contralateral kidney is normal. A colleague proposes a radical nephrectomy that divides the ureter just below the ureteropelvic junction, as is done for renal cell carcinoma, to shorten the operation. What is the main concern with this approach?",
 opts=["Urine leak from an inadequately closed collecting system",
       "Recurrent infection within a refluxing ureteral stump",
       "Tumor recurrence in the retained ureteral stump",
       "Residual tumor thrombus within the vena cava",
       "Pelvic lymphocele from disrupted iliac lymphatics"],
 interp="UTUC high-grade ที่กรวยไต แต่จะผ่าแบบ RCC ตัดท่อไตแค่ส่วนต้น → ถามปัญหาหลักของการเหลือท่อไตไว้ ต้องใช้หลักการกระจายตามเยื่อบุ (seeding/multifocal) ของ urothelial carcinoma",
 why="Urothelial carcinoma <b>ลามตามเยื่อบุลงล่าง (seeding) และเกิดหลายจุดพร้อมกัน (multifocal/field change)</b> ทุกส่วนของเยื่อบุท่อไตที่เหลือจึงเสี่ยงเป็นมะเร็งใหม่ · ถ้าเหลือ ureter ไว้ <b>stump recurrence สูงถึงราวครึ่งหนึ่ง (รายงานสูงสุด ~58%)</b> และตรวจยาก เพราะ stump ที่ผูกไว้ไม่มีปัสสาวะผ่าน ทำ cytology หรือ CT urography ไม่ได้ · จึงต้องเอา <b>ท่อไตทั้งเส้นรวม intramural segment + bladder cuff</b> รอบรูเปิด — EAU ระบุว่าตัด bladder cuff ไม่ครบเพิ่ม bladder recurrence · ต่างจาก <b>RCC</b> ที่กระจายทาง<b>หลอดเลือดดำ (renal vein → IVC)</b> ไม่ไปทางท่อไต จึงตัดท่อไตส่วนต้นได้ · ชีทหน้า 7 <b>\"ทั้งนี้เพราะถ้าไม่เอาท่อไตออกจะเกิดมะเร็งขึ้นใน stump ของ ureter\"</b>",
 wrong={
  "A":"Urine leak เกิดเมื่อเปิด collecting system ที่ไตยังเหลืออยู่ แต่ radical nephrectomy เอาไตออกทั้งลูก ไม่มี collecting system ให้รั่ว · จะถูกถ้า ผู้ป่วยทำ partial nephrectomy ก้อน RCC ลึกถึง collecting system และเย็บปิดไม่แน่น — ปัญหาหลักคือ urinoma",
  "B":"Refluxing stump ติดเชื้อได้จริงเมื่อ ureter ที่ reflux ถูกทิ้งไว้ แต่ประเด็นหลักของ UTUC คือมะเร็งใน stump · จะถูกถ้า เด็กมีไตฝ่อไม่ทำงานจาก VUR grade V ที่ทำ nephrectomy แล้วผูกท่อไตสูง — ปัญหาหลักคือ stump ติดเชื้อซ้ำ",
  "D":"Tumor thrombus ใน IVC เป็นลักษณะของ RCC ที่ลามทาง renal vein ส่วน urothelial carcinoma ไม่มีลักษณะนี้เป็นปกติ · จะถูกถ้า ผู้ป่วย RCC มี level II IVC thrombus แล้วศัลยแพทย์จะผูก renal vein ที่ขั้วไตโดยไม่เปิด IVC — ปัญหาหลักคือ thrombus ค้าง",
  "E":"Lymphocele เกิดหลังเลาะต่อมน้ำเหลือง iliac/pelvic ซึ่งการตัด ureter สูงไม่ได้แตะบริเวณนั้น · จะถูกถ้า ผู้ป่วยทำ radical prostatectomy + extended pelvic lymph node dissection โดยไม่ clip ท่อน้ำเหลือง — ปัญหาหลักคือ pelvic lymphocele"},
 trap="สะดุดคำ 'เหมือน RCC' ทำให้คิดว่าผ่าเหมือนกันได้ แล้วไปเลือกภาวะแทรกซ้อนทั่วไปทางเทคนิค — ตัวแยก: ชนิดเซลล์กำหนดเส้นทางลาม urothelial = ตามท่อ → เหลือท่อ = เหลือมะเร็ง",
 summary=["ไม่เอาท่อไตทั้งเส้นใน UTUC → stump recurrence (สูงถึง ~ครึ่งหนึ่ง, สูงสุด ~58%)",
  "กลไก: seeding ลงล่าง + multifocal/field change ของ urothelium",
  "Stump ที่ผูกไว้ไม่มีปัสสาวะผ่าน → cytology/CT urography ตรวจไม่เห็น",
  "ต้องเอา intramural ureter + bladder cuff · cuff ไม่ครบ → bladder recurrence เพิ่ม",
  "RCC ลามทาง renal vein → IVC ไม่ไปทางท่อไต จึงตัดท่อไตส่วนต้นได้",
  "ชีทหน้า 8: RCC ตัดไต + ท่อไตส่วนบน · TCC ตัดท่อไตถึงกระเพาะปัสสาวะพร้อมผนังรอบรูเปิด"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 7 ระบุเหตุผลตรงตัว และชีทหน้า 8 วาดเปรียบเทียบขอบเขตผ่าตัด RCC กับ TCC · ชีทเป็นฉบับเก่าใช้ IVP/retrograde แต่หลักการนี้ยังตรงกับ EAU UTUC 2025 ที่ให้ RNU + bladder cuff และระบุว่าตัด cuff ไม่ครบเพิ่ม bladder recurrence",
 mnemonic="<b>'RCC วิ่งเส้นเลือด — TCC ไหลตามท่อ'</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 (Radical nephroureterectomy, bladder cuff); Campbell-Walsh-Wein Urology 13th ed. (2025) — Management of upper tract urothelial carcinoma",
 variants=["ตัด cuff แบบ endoscopic pluck → เสี่ยง tumor spillage นอกกระเพาะปัสสาวะและ recurrence สูงกว่าตัดแบบเปิด",
  "ผู้ป่วยเคย nephrectomy ที่อื่นเพราะคิดว่าเป็น RCC ผลพยาธิเป็น urothelial carcinoma → completion ureterectomy + bladder cuff",
  "หลัง nephrectomy ที่เหลือ stump มี hematuria → cystoscopy เห็นเลือดออกจากรูเปิดข้างที่ตัด สงสัยมะเร็งใน stump",
  "UTUC ใน distal ureter → ตัด bladder cuff รอบรูเปิดเสมอแม้ทำ distal ureterectomy"])

mk(Q, 96, [50, 49],
 stem="A 71-year-old man with painless gross hematuria undergoes surgery. The resected specimen consists of the kidney with perirenal fat in continuity with the full length of the ureter; opening the renal pelvis reveals a friable papillary tumor. Which operation was performed, and what must it also include?",
 opts=["Radical nephrectomy including the adrenal gland and Gerota's fascia",
       "Partial nephrectomy including a rim of normal parenchyma",
       "Nephroureterectomy including a cuff of bladder wall",
       "Distal ureterectomy including ureteral reimplantation",
       "Radical cystectomy including both distal ureters"],
 interp="ชิ้นเนื้อเป็นไตพร้อมไขมันรอบไตต่อกับท่อไตทั้งเส้น + papillary tumor ในกรวยไต = UTUC → ถามชื่อการผ่าตัดและส่วนที่ต้องรวม ต้องรู้องค์ประกอบของ RNU",
 why="ไตพร้อม<b>ไขมันรอบไตใน Gerota's fascia</b> ติดกับ<b>ท่อไตยาวทั้งเส้น</b> และ <b>papillary tumor ในกรวยไต</b> = specimen ของ <b>radical nephroureterectomy</b> สำหรับ UTUC · ส่วนที่ต้องรวมคือ <b>bladder cuff</b> = intramural ureter + รูเปิดท่อไต + ขอบผนังกระเพาะปัสสาวะ เพราะเป็น urothelium ที่เสี่ยงเช่นกัน — ตัดไม่ครบเพิ่ม bladder recurrence · เทคนิค cuff: open transvesical, extravesical หรือ endoscopic — แต่ต้องปิดกระเพาะปัสสาวะและเอาออกเป็นชิ้นเดียว<b>ไม่เปิดทางเดินปัสสาวะ</b> · ไม่ต้องเอา adrenal ประจำ (ต่างจาก RCC ก้อนใหญ่ upper pole ที่ลาม adrenal) · ใน high-risk เพิ่ม <b>template lymphadenectomy</b> · สไลด์หน้า 49 ป้ายในภาพ <b>\"Parts removed at Nephroureterectomy\"</b>",
 wrong={
  "A":"Radical nephrectomy + adrenal เป็นของ RCC ที่ลาม adrenal และไม่ได้เอาท่อไตทั้งเส้น ซึ่งไม่ตรงกับ specimen ที่มี ureter ยาวและก้อนในกรวยไต · จะถูกถ้า specimen เป็นไตที่มีก้อนสีเหลือง 11 cm ที่ upper pole ติดต่อมหมวกไต ท่อไตถูกตัดสั้นที่ขั้วไต",
  "B":"Partial nephrectomy ได้แค่ก้อนในเนื้อไตพร้อมขอบเนื้อปกติ ไม่มีไตทั้งลูกหรือท่อไต · จะถูกถ้า specimen เป็นก้อนกลมสีเหลืองส้ม 3 cm จากเนื้อไต มีเนื้อไตปกติหุ้มบาง ๆ รอบก้อน (RCC cT1a)",
  "D":"Distal ureterectomy ได้เฉพาะท่อไตส่วนปลาย เก็บไตไว้ และต่อท่อไตเข้ากระเพาะปัสสาวะใหม่ · จะถูกถ้า specimen เป็นท่อไตส่วนปลายยาว 4 cm พร้อม bladder cuff มีก้อน papillary low-grade 1.5 cm อยู่ภายใน",
  "E":"Radical cystectomy เอากระเพาะปัสสาวะออก (ชายรวม prostate และ seminal vesicles) พร้อมท่อไตส่วนปลายสั้น ๆ ไม่มีไต · จะถูกถ้า specimen เป็นกระเพาะปัสสาวะที่มีก้อนลึกถึงกล้ามเนื้อ ติด prostate และปลายท่อไตสองข้าง (MIBC)"},
 trap="เห็นไตทั้งลูกพร้อมไขมันรอบไตแล้วตอบ radical nephrectomy — ตัวแยก: ท่อไตยาวทั้งเส้น + ก้อน papillary ในกรวยไต = nephroureterectomy และต้องจบที่ bladder cuff",
 summary=["Specimen ไต + ไขมันรอบไต + ท่อไตทั้งเส้น + papillary tumor ในกรวยไต = radical nephroureterectomy",
  "ต้องรวม bladder cuff: intramural ureter + รูเปิดท่อไต + ขอบผนังกระเพาะปัสสาวะ",
  "Cuff ไม่ครบ → bladder recurrence เพิ่ม (EAU) · ห้ามเปิดทางเดินปัสสาวะ ต้อง en bloc",
  "Adrenalectomy ไม่ใช่ส่วนประจำ · high-risk เพิ่ม template lymphadenectomy",
  "เทียบ RCC: radical nephrectomy ตัดท่อไตส่วนต้น · ไม่ต้องเอาท่อไตทั้งเส้น",
  "สไลด์หน้า 49: เส้นประ Parts removed at Nephroureterectomy ครอบไต ท่อไตทั้งเส้น และรอบรูเปิดท่อไต"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 50 เป็นภาพ specimen ไตต่อท่อไตทั้งเส้นและก้อน papillary ในโพรง และสไลด์หน้า 49 วาดขอบเขตที่ตัดรวม bladder cuff ตรงกับ EAU UTUC 2025 · สไลด์ไม่ได้พูดเรื่อง lymphadenectomy และวิธีจัดการ cuff ซึ่ง EAU 2025 ปรับปรุงใหม่ แต่ไม่เปลี่ยนคำตอบ",
 mnemonic="<b>'เห็นท่อยาวติดไต = nephroureterectomy · ปลายต้องมี cuff'</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 (Surgical approach for RNU, bladder cuff management); Campbell-Walsh-Wein Urology 13th ed. (2025); Sabiston Textbook of Surgery 21st ed. (2022) — Urologic surgery",
 variants=["Specimen ไตที่มี thrombus สีเหลืองยื่นออกจาก renal vein ท่อไตตัดสั้น → radical nephrectomy + thrombectomy ของ RCC",
  "ทำ laparoscopic RNU แล้วพยาธิรายงาน distal ureteral margin บวก → ไม่ได้เอา cuff ครบ ต้องเอา distal ureter + cuff ออกเพิ่ม",
  "ระหว่าง RNU ท่อไตขาดและปัสสาวะไหลในช่องท้อง → เสี่ยง tumor seeding ควรเลี่ยงด้วยการ clip ท่อไตตั้งแต่ต้น",
  "Specimen ท่อไตส่วนปลายพร้อม cuff ก้อน low-grade ไตเก็บไว้ → distal ureterectomy + ureteroneocystostomy"])

mk(Q, 97, [51, 52],
 stem="A 60-year-old woman has a single 1.5-cm low-grade mid-ureteral urothelial carcinoma; cytology and CT show no high-risk features. Best management?",
 opts=["Radical nephroureterectomy with bladder cuff excision",
       "Radical nephrectomy with proximal ureteral ligation",
       "Intravesical BCG instillation as sole therapy",
       "Kidney-sparing endoscopic tumor ablation",
       "Active surveillance with periodic imaging"],
 interp="UTUC ก้อนเดียว 1.5 cm low-grade cytology และ CT ไม่มีลักษณะ high-risk ไตอีกข้างไม่บอกว่าผิดปกติ = low-risk → ถามการรักษา ต้องใช้หลักว่า low-risk ครบเกณฑ์ → เก็บไต",
 why="Low-risk UTUC ต้องครบ <b>5 ข้อ</b>: <b>unifocal · &lt;2 cm · cytology ไม่ high-grade · URS biopsy low-grade · CT ไม่มีลักษณะลุกลาม</b> — ก้อนนี้ครบ → EAU 2025 <b>kidney-sparing เป็นการรักษาหลัก (strong)</b> เพราะ cancer-specific survival ไม่ต่างจาก RNU แต่เก็บไตไว้ · ก้อน<b>กลางท่อไต</b> ใช้ <b>URS laser ablation</b> เป็นหลัก (segmental resection ของท่อไตส่วนกลาง/ต้นล้มเหลวมากกว่า) ส่วนก้อน distal ureter เลือกได้ทั้ง endoscopic และ distal ureterectomy · ราคาที่ต้องจ่าย: recurrence ใน upper tract บ่อย ต้อง second-look URS ใน 8 สัปดาห์ และติดตามทั้งท่อไตและกระเพาะปัสสาวะ · ถ้าข้อใดข้อหนึ่งไม่ครบ = high-risk → RNU · สไลด์หน้า 51 <b>\"Nephron-sparing surgery : SELECTED CASE\"</b>",
 wrong={
  "A":"RNU เป็น gold standard ของ high-risk แต่ใน low-risk ทำให้เสียไตโดยไม่เพิ่ม survival · จะถูกถ้า ผู้ป่วยมีก้อนกรวยไต 3 cm biopsy high-grade cytology high-grade ไตอีกข้างปกติ",
  "B":"Radical nephrectomy ตัดท่อไตส่วนต้นเป็นการผ่าตัดของ RCC — ใน UTUC เหลือ ureter ที่ก้อนอยู่และเสี่ยง stump recurrence · จะถูกถ้า ผู้ป่วยมีก้อน solid enhancing 7.5 cm ในเนื้อไต ไม่ลาม collecting system เข้าได้กับ RCC cT2a",
  "C":"BCG เข้ากระเพาะปัสสาวะรักษาเยื่อบุกระเพาะปัสสาวะ ไม่ถึงก้อน papillary ในท่อไต และ BCG ใช้กับ CIS/high-grade มากกว่า low-grade · จะถูกถ้า ผู้ป่วยมี carcinoma in situ ของกระเพาะปัสสาวะหลัง TURBT ไม่มีก้อนลุกลามกล้ามเนื้อ",
  "E":"การเฝ้าดูอย่างเดียวไม่ใช้กับ UTUC ที่ยืนยันแล้ว เพราะก้อนโตและอุดท่อไตจนเสียไต · จะถูกถ้า ชายอายุ 85 ปี โรคร่วมมากมี small renal mass 1.5 cm (cT1a) พบโดยบังเอิญ — active surveillance ด้วย imaging เป็นระยะ"},
 trap="กลัวคำว่า carcinoma แล้วเลือก RNU ไว้ก่อน — ตัวแยก: ก้อนครบ 5 เกณฑ์ low-risk → เก็บไตด้วย endoscopic ablation ได้ผลเท่ากัน RNU ไว้สำหรับ high-risk",
 summary=["Low-risk UTUC (ครบ 5 ข้อ) → kidney-sparing เป็นการรักษาหลัก (EAU 2025 strong)",
  "5 ข้อ: unifocal · &lt;2 cm · cytology ไม่ high-grade · URS biopsy low-grade · CT ไม่ invasive",
  "Mid/proximal ureter → URS laser ablation · distal ureter → endoscopic หรือ distal ureterectomy",
  "Percutaneous: ก้อนกรวยไต/calyx ที่ URS เข้าไม่ถึง (เสี่ยง seeding)",
  "Second-look URS ใน 8 สัปดาห์ · ติดตามทั้ง upper tract และกระเพาะปัสสาวะ",
  "ลายมือสไลด์หน้า 52: \"ต้องครบทั้ง 5 ข้อ\" · ไม่ครบ = high-risk → RNU"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 51 ให้ nephron-sparing เฉพาะ selected case และสไลด์หน้า 52 ให้เกณฑ์ low-risk 5 ข้อพร้อมลายมือว่าต้องครบทั้ง 5 ข้อ ตรงกับ EAU UTUC 2025 ที่จัด low-risk ไว้แบบเดียวกันและให้ kidney-sparing เป็นการรักษาหลัก (สไลด์เรียก nephron-sparing แต่ guideline ใช้ kidney-sparing)",
 mnemonic="<b>'ครบ 5 = เก็บไต · ขาด 1 = เอาไต'</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 (Risk stratification, Kidney-sparing management); NCCN Clinical Practice Guidelines in Oncology: Bladder Cancer (Upper GU tract tumors) 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ก้อน low-grade 1.2 cm ใน distal ureter ครบเกณฑ์ low-risk → อภิปรายทั้ง laser ablation และ distal ureterectomy กับผู้ป่วย",
  "ก้อน low-grade 1 cm แต่ CT เห็นผนังท่อไตหนาและไขมันรอบท่อไตขุ่น → ไม่ใช่ low-risk ไป RNU",
  "หลัง laser ablation low-risk ก้อนกลับมาซ้ำหลายครั้งจนคุมไม่ได้ → เปลี่ยนเป็น RNU",
  "ก้อน low-grade 1.5 cm ใน lower-pole calyx URS เข้าไม่ถึง → percutaneous resection"])

mk(Q, 98, [52],
 stem="A 72-year-old man with a 40-pack-year smoking history has painless gross hematuria. CT urography shows a 1.5-cm papillary lesion in the left renal pelvis and a separate 0.8-cm lesion in the upper ureter, without wall thickening or hydronephrosis. Voided cytology shows atypical urothelial cells, negative for high-grade carcinoma. Ureteroscopic biopsies of both lesions show low-grade urothelial carcinoma. Which feature excludes him from the low-risk category?",
 opts=["Number of separate tumors",
       "Voided urine cytology result",
       "Tumor size on imaging",
       "Cumulative smoking exposure",
       "Location in the renal pelvis"],
 interp="UTUC low-grade 2 ก้อน (1.5 + 0.8 cm) cytology atypical แต่ไม่ high-grade CT ไม่ invasive + ข้อมูลล่อ (บุหรี่ อายุ) → ถามว่าข้อไหนทำให้ไม่เข้า low-risk ต้องใช้หลักต้องครบ 5 ข้อ",
 why="Low-risk UTUC ต้องมี<b>ครบทุกข้อ</b>: <b>unifocal · &lt;2 cm · negative for high-grade cytology · low-grade URS biopsy · no invasive aspect on CT</b> · ไล่ทีละข้อ: ขนาด 1.5 cm (&lt;2 cm ผ่าน) · cytology <b>atypical แต่ไม่ high-grade</b> (ผ่าน — เกณฑ์ตัดเฉพาะ high-grade) · biopsy low-grade ทั้งสองก้อน (ผ่าน) · CT ไม่หนาตัวไม่บวมน้ำ (ผ่าน) · แต่มี <b>2 ก้อนแยกกัน = multifocal → ไม่ผ่าน</b> จึงไม่ใช่ low-risk · EAU 2025 จัด multifocal เป็น <b>weak high-risk factor</b> (ร่วมกับ ≥2 cm และ hydronephrosis) และระบุว่าในก้อน low-grade ปัจจัยกลุ่มนี้พยากรณ์ invasive disease ได้ไม่แรง จึงอาจพิจารณาเก็บไตรายต่อรายได้ แต่ตามนิยามแล้วไม่ใช่ low-risk · ลายมือสไลด์หน้า 52 <b>\"ต้องครบทั้ง 5 ข้อ\"</b>",
 wrong={
  "B":"Cytology atypical ไม่ใช่ high-grade จึงผ่านเกณฑ์ negative for high-grade cytology ข้อนี้ไม่ทำให้หลุด low-risk · จะถูกถ้า ผู้ป่วยมีก้อนเดียว 1 cm biopsy low-grade CT ปกติ แต่ voided cytology รายงาน positive for high-grade urothelial carcinoma",
  "C":"ทั้งสองก้อนเล็กกว่า 2 cm (1.5 และ 0.8 cm) ขนาดจึงผ่านเกณฑ์ · จะถูกถ้า ผู้ป่วยมีก้อนเดียว low-grade ขนาด 2.5 cm cytology ไม่ high-grade และ CT ไม่ invasive — ขนาด ≥2 cm คือข้อเดียวที่ทำให้หลุด low-risk",
  "D":"บุหรี่เป็นปัจจัยเสี่ยงสำคัญของการเกิด urothelial carcinoma แต่ไม่อยู่ในเกณฑ์แบ่ง risk ของ EAU · ไม่มีสถานการณ์ใดที่ปริมาณบุหรี่ทำให้ UTUC หลุดจาก low-risk เพราะเกณฑ์ใช้เฉพาะลักษณะก้อน cytology biopsy และ CT",
  "E":"ตำแหน่งกรวยไตหรือท่อไตไม่อยู่ใน 5 เกณฑ์ ตำแหน่งมีผลแค่การเลือกวิธีเก็บไต (เช่น distal ureter ทำ distal ureterectomy ได้) · ไม่มีสถานการณ์ใดที่ตำแหน่งในกรวยไตทำให้หลุด low-risk เพราะเกณฑ์ไม่ได้นับตำแหน่ง"},
 trap="ข้อมูลล่อ: cytology 'atypical' ชวนคิดว่าผิดเกณฑ์ ขนาด 1.5 cm ชวนคิดว่าใกล้ 2 และบุหรี่ 40 pack-year ดูน่ากลัว — ตัวแยก: ไล่ 5 เกณฑ์ทีละข้อ ข้อเดียวที่ไม่ผ่านคือจำนวนก้อน (multifocal)",
 summary=["Multifocal = ไม่ใช่ low-risk แม้ทุกก้อน low-grade &lt;2 cm (ต้องครบ 5 ข้อ)",
  "5 เกณฑ์: unifocal · &lt;2 cm · cytology ไม่ high-grade · URS biopsy low-grade · CT ไม่ invasive",
  "Cytology atypical ≠ high-grade → ยังผ่านเกณฑ์",
  "EAU 2025 high-risk strong: high-grade cytology/biopsy · invasion บน CT · variant histology",
  "High-risk weak: multifocal · ≥2 cm · hydronephrosis (ในก้อน low-grade พยากรณ์ invasion ไม่แรง)",
  "บุหรี่ อายุ ตำแหน่ง gross hematuria ไม่อยู่ในเกณฑ์แบ่ง risk"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 52 ให้ unifocal tumor เป็นเกณฑ์แรกและลายมือว่าต้องครบทั้ง 5 ข้อ ตรงกับนิยาม low-risk ใน EAU UTUC 2025 · ปัจจุบันละเอียดกว่าสไลด์: multifocal เป็น weak high-risk factor ในก้อน low-grade จึงอาจเก็บไตรายต่อรายได้ แต่ยังไม่ใช่ low-risk",
 mnemonic="<b>'5 ข้อ ขาดข้อเดียว = ไม่ low' · ก้อนที่สอง = หลุด</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 (Chapter 6 Risk stratification, Figure 6.1); EAU Pocket Guidelines on UTUC 2026; The Paris System for Reporting Urinary Cytology 2nd ed. (2022)",
 variants=["ก้อนเดียว 1.8 cm low-grade แต่ CT พบ hydronephrosis ปานกลาง → weak high-risk factor ต้องชั่งน้ำหนักกับปัจจัยอื่น ไม่นับเป็น low-risk ตรง ๆ",
  "ก้อนเดียว 1 cm biopsy low-grade แต่ cytology high-grade → high-risk (strong) เพราะ biopsy อาจ undergrade",
  "ผู้ป่วยไตข้างเดียวมี low-grade multifocal 2 ก้อน → kidney-sparing ด้วย endoscopy ได้ (imperative)",
  "ก้อนเดียว 1 cm low-grade CT พบเงาลุกลามไขมันรอบกรวยไต → high-risk (strong) ไป RNU"])

mk(Q, 99, [51],
 stem="A 57-year-old man has painless hematuria. Ureteroscopy reveals a single 1.8-cm papillary tumor in the left distal ureter, 3 cm above the orifice, whose broad base cannot be completely ablated endoscopically. Biopsy shows low-grade urothelial carcinoma, voided cytology is negative for high-grade cells, and CT shows no wall invasion. His renal function is normal. Which procedure is most appropriate?",
 opts=["Distal ureterectomy with ureteroneocystostomy",
       "Radical nephroureterectomy with bladder cuff excision",
       "Percutaneous antegrade resection of the tumor",
       "Radical nephrectomy with proximal ureteral ligation",
       "Upper tract BCG instillation through a nephrostomy"],
 interp="UTUC low-risk ครบเกณฑ์ อยู่ distal ureter แต่ฐานกว้าง laser ทำไม่หมด → ถามหัตถการเก็บไตที่เหมาะ ต้องใช้หลัก segmental (distal) ureterectomy + reimplant และรู้ความเสี่ยงของมัน",
 why="ก้อนครบเกณฑ์ <b>low-risk</b> → เก็บไต · ก้อนใน <b>distal ureter</b> EAU 2025 ให้<b>อภิปรายทั้ง endoscopic และ distal ureterectomy (strong)</b> เมื่อ endoscopic เอาออกไม่หมด → <b>distal ureterectomy + bladder cuff + ureteroneocystostomy (reimplant)</b> ถ้าช่องว่างยาวใช้ <b>psoas hitch หรือ Boari flap</b> · ข้อดีเหนือ ablation: ได้<b>ชิ้นเนื้อครบเพื่อ stage/grade จริง</b> และ margin ชัด · ส่วนต้น/กลางท่อไต segmental resection + ureteroureterostomy ล้มเหลวมากกว่า จึงนิยม endoscopic · ความเสี่ยงหลักของการผ่าเปิดท่อไตที่มีมะเร็งคือ<b>เซลล์หกออก (tumor spillage/seeding)</b> ลดได้โดย clip ท่อไตเหนือก้อนก่อนตัด ไม่เปิดโพรงใกล้ก้อน และเอาออกเป็นชิ้นเดียว · ลายมือสไลด์หน้า 51 <b>\"↳ มีโอกาสเกิด tumor spillage\"</b>",
 wrong={
  "B":"RNU รักษาหายได้ แต่ทำให้เสียไตทั้งลูกโดยไม่จำเป็นในก้อน low-risk ที่ distal ureter · จะถูกถ้า ผู้ป่วยมีก้อน distal ureter 3 cm biopsy high-grade cytology high-grade และ CT เห็นลามรอบท่อไต ไตอีกข้างปกติ",
  "C":"Percutaneous ใช้กับก้อนในกรวยไตหรือ calyx ที่ URS เข้าไม่ถึง ไม่ใช่ distal ureter ที่ห่างไตมาก และเพิ่มความเสี่ยง seeding ตามทางเจาะ · จะถูกถ้า ผู้ป่วยมีก้อน low-grade 1.5 cm ใน lower-pole calyx ที่ flexible URS งอเข้าไม่ถึง",
  "D":"Radical nephrectomy ตัดท่อไตส่วนต้นเหมาะกับ RCC และไม่ได้เอาก้อนใน distal ureter ออกเลย · จะถูกถ้า ผู้ป่วยมีก้อน solid enhancing 8 cm ในเนื้อไตไม่ลาม collecting system เข้าได้กับ clear cell RCC",
  "E":"BCG ผ่าน nephrostomy ใช้รักษา CIS ของ upper tract ไม่ได้ใช้กับก้อน papillary ที่จับต้องได้ · จะถูกถ้า ผู้ป่วยไตข้างเดียวมี cytology high-grade CT ไม่พบก้อน และ URS พบ CIS ทั่วกรวยไต"},
 trap="เห็นคำว่า cannot be ablated แล้วกระโดดไป RNU — ตัวแยก: ยังเป็น low-risk และอยู่ distal ureter จึงตัดเฉพาะส่วนปลายแล้วต่อเข้ากระเพาะปัสสาวะได้ เก็บไตไว้",
 summary=["Low-risk distal ureter ที่ endoscopy ไม่หมด → distal ureterectomy + bladder cuff + ureteroneocystostomy",
  "EAU 2025 (strong): distal ureter → อภิปรายทั้ง endoscopic และ distal ureterectomy",
  "ช่องว่างยาว → psoas hitch หรือ Boari flap",
  "ข้อดีกว่า ablation: ได้ชิ้นเนื้อครบ stage/grade จริง",
  "ความเสี่ยง: tumor spillage → clip เหนือก้อน ไม่เปิดโพรงใกล้ก้อน en bloc",
  "ส่วนต้น/กลางท่อไต: segmental resection ล้มเหลวมากกว่า → นิยม endoscopic",
  "High-risk distal ureter บางรายก็ทำ distal ureterectomy ได้ (EAU weak)"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 51 วาด segmental ureterectomy พร้อมลายมือ \"ตัดต่อ ureter\" และเตือน tumor spillage ตรงกับ EAU UTUC 2025 ที่ให้ distal ureterectomy เป็นทางเลือกของก้อน distal ureter · ภาพในสไลด์เป็นการต่อปลายท่อไตเข้าหากัน ส่วน distal ureter ปัจจุบันนิยม reimplant เข้ากระเพาะปัสสาวะ",
 mnemonic="<b>'ปลายท่อ ตัดปลาย ต่อกระเพาะ — ระวังหก'</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 (Kidney-sparing management: distal ureterectomy); Campbell-Walsh-Wein Urology 13th ed. (2025) — Surgical management of UTUC",
 variants=["ก้อน low-grade 1 cm ใน proximal ureter → URS laser ablation ก่อน เพราะ segmental resection ส่วนต้นล้มเหลวสูง",
  "หลังตัด distal ureter ช่องว่างยาวเกิน psoas hitch → Boari flap จากผนังกระเพาะปัสสาวะ",
  "ผู้ป่วย high-grade จำกัดอยู่ distal ureter ไตอีกข้างปกติ → distal ureterectomy เป็นทางเลือก (EAU weak) แทน RNU ได้",
  "ก้อน low-grade 1 cm ใน distal ureter ที่ laser เอาออกได้หมด → endoscopic ablation + second-look URS ไม่ต้องผ่าเปิด"])

mk(Q, 100, ['s8'],
 stem="A 64-year-old man has urothelial carcinoma of the renal pelvis. How does its spread typically differ from renal cell carcinoma?",
 opts=["It more often forms tumor thrombus in the renal vein and vena cava",
       "It spreads mainly to the liver through the portal venous system",
       "It metastasizes mainly through lymphatics to inguinal nodes",
       "It seeds along the urothelium to the ureter and bladder",
       "It stays confined to the kidney until it exceeds 7 cm"],
 interp="Urothelial carcinoma ของกรวยไต เทียบกับ RCC → ถามความต่างของเส้นทางแพร่กระจาย ต้องใช้หลัก urothelial ไปตามเยื่อบุท่อ (seeding/multifocal) ส่วน RCC ไปทางหลอดเลือดดำ",
 why="<b>Urothelial carcinoma (TCC)</b> ของกรวยไต: เยื่อบุทั้งระบบเสี่ยงพร้อมกัน (field change) และเซลล์<b>หลุดไปเกาะตามท่อไตลงกระเพาะปัสสาวะ (seeding)</b> → ก้อน<b>หลายจุด (multifocal)</b> ทั้งพร้อมกันและตามมา (bladder tumor ร่วมตอนวินิจฉัย ~17% · เกิดตามหลัง RNU 22–47%) · โรคลุกลามยังลามเข้าเนื้อไต ไขมันรอบกรวยไต และต่อมน้ำเหลือง hilar/para-aortic ได้ · <b>RCC</b>: เกิดในเนื้อไต โตดันเนื้อดีเป็น pseudocapsule และ<b>ลามเข้าหลอดเลือดดำ</b> เกิด thrombus ใน renal vein/IVC (~4–10%) แพร่ทางเลือดไปปอด กระดูก สมอง แต่<b>ไม่ไปทางท่อไต</b> · ผลต่อการผ่าตัด: RCC → radical nephrectomy ตัดท่อไตส่วนต้น ± thrombectomy · UTUC → nephroureterectomy + bladder cuff ± TURBT · ชีทหน้า 8 <b>\"B. transitional cell carcinoma ซึ่งกระจายลงไปตามท่อไตและกระเพาะปัสสาวะ\"</b>",
 wrong={
  "A":"Thrombus ใน renal vein/IVC เป็นลักษณะเด่นของ RCC ไม่ใช่ urothelial carcinoma จึงกลับด้าน · จะถูกถ้า ผู้ป่วยมี clear cell RCC 9 cm ที่ต้องเทียบการแพร่กับ urothelial carcinoma ของกรวยไต — RCC สร้าง thrombus เข้า renal vein และ IVC บ่อยกว่า",
  "B":"การแพร่ไปตับผ่าน portal vein เป็นของมะเร็งทางเดินอาหาร เพราะเลือดดำจากลำไส้ไหลเข้า portal ส่วนเลือดจากไตเข้า IVC · จะถูกถ้า ผู้ป่วยมีมะเร็ง sigmoid colon ที่ต้องเทียบการแพร่กับ RCC — มะเร็งลำไส้ไปตับทาง portal เป็นหลัก",
  "C":"Inguinal node รับน้ำเหลืองจากองคชาต ผิวหนังขาและฝีเย็บ ไม่ใช่จากไต ซึ่งไป hilar/para-aortic · จะถูกถ้า ผู้ป่วยมี squamous cell carcinoma ขององคชาตที่ต้องเทียบการแพร่กับ RCC — penile SCC ไป inguinal node ตามลำดับก่อน",
  "E":"7 cm คือจุดตัด T1/T2 ใน TNM ของ RCC ไม่ใช่เกณฑ์ว่าก้อนจะเริ่มแพร่ และ UTUC ไม่ใช้ขนาดแบ่ง T · ไม่มีสถานการณ์ใดที่มะเร็งไตจำกัดอยู่ในไตจนเกิน 7 cm เสมอ เพราะก้อนเล็กก็แพร่กระจายได้ (เช่น RCC 3 cm ที่มี bone metastasis)"},
 trap="จำได้ว่า 'มะเร็งไตชอบเข้า IVC' แล้วใช้กับทุกมะเร็งที่อยู่ในไต — ตัวแยก: ชนิดเซลล์ไม่ใช่อวัยวะ RCC = ทางหลอดเลือดดำ · urothelial = ตามท่อลงล่างหลายจุด",
 summary=["UTUC แพร่ตามเยื่อบุท่อไต → กระเพาะปัสสาวะ (seeding + multifocal/field change)",
  "Bladder tumor ร่วมตอนวินิจฉัย ~17% · ตามหลัง RNU 22–47%",
  "RCC ลามทาง renal vein → IVC (thrombus ~4–10%) แพร่ทางเลือดไปปอด กระดูก สมอง ไม่ไปทางท่อไต",
  "RCC → radical nephrectomy ตัดท่อไตส่วนต้น ± thrombectomy",
  "UTUC → nephroureterectomy + bladder cuff ± TURBT ก้อนในกระเพาะปัสสาวะ",
  "ชีทหน้า 8: เส้นประ A (RCC) ครอบไต + ท่อไตส่วนบน + ลิ่มใน IVC · B (TCC) ครอบถึงผนังรอบรูเปิดท่อไต"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ชีทหน้า 8 วาดเปรียบเทียบชัดว่า RCC invade vein และ IVC ส่วน TCC กระจายลงตามท่อไตและกระเพาะปัสสาวะ ตรงกับ EAU UTUC 2025 และ EAU RCC 2025 · ชีทใช้คำเก่า transitional cell carcinoma ปัจจุบันเรียก urothelial carcinoma และ EAU ระบุว่าการเกิดหลายจุดมาจากทั้ง seeding และ field change",
 mnemonic="<b>'RCC วิ่งเส้นเลือด — TCC ไหลตามท่อ'</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025; EAU Guidelines on Renal Cell Carcinoma 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["RCC 8 cm มี thrombus ใน IVC ใต้ hepatic vein → radical nephrectomy + IVC thrombectomy",
  "UTUC กรวยไตร่วมกับก้อนในกระเพาะปัสสาวะ 2 ก้อน → RNU + bladder cuff และ TURBT ในการรักษาเดียวกัน",
  "ผู้ป่วยมีก้อนในกระเพาะปัสสาวะซ้ำหลายครั้งหลัง TURBT → ประเมิน upper tract ด้วย CT urography เป็นระยะเพราะ field change",
  "ก้อนไต infiltrative ไม่มีขอบ ลามจากกรวยไตเข้าเนื้อไต → นึกถึง UTUC ลามเข้าไต ไม่ใช่ RCC"])

save(Q, OUT)

# ===== แก้หลังตรวจอิสระ + ตัดความยาว (8 ธ.ค. 2026) — ทับค่าหลัง mk (รันซ้ำได้) =====
def rp(k, fld, old, new=''):
    q = Q[k]
    if fld in ('summary', 'variants'):
        hit = False
        for i, s in enumerate(q[fld]):
            if old in s: q[fld][i] = s.replace(old, new); hit = True
        assert hit, (k, fld, old)
    elif len(fld) == 1:
        assert old in q['wrong'][fld], (k, fld, old); q['wrong'][fld] = q['wrong'][fld].replace(old, new)
    else:
        assert old in q[fld], (k, fld, old); q[fld] = q[fld].replace(old, new)

# 91 — EAU UTUC 2025: contralateral upper tract 2–5%
rp('91','why','(~2–6%)','(~2–5%)'); rp('91','summary','~2–6%','~2–5%')
rp('91','A','~2–6%','~2–5%'); rp('91','A',' (ใช้ CT urography)')
Q['91']['opinion']="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 7 ให้ส่องกล้องกระเพาะปัสสาวะเป็นระยะหลังผ่าตัด และสไลด์หน้า 47 ใช้ cystoscopy หา concomitant bladder cancer · ชีทให้อัตรา 30–50% ส่วน EAU UTUC 2025 ให้ ~30% (22–47%) ไม่กระทบคำตอบ · ปัจจุบันแบ่งตารางนัดตาม low/high-risk"
# 92
rp('92','opinion',' คู่กับ urine cytology'); rp('92','opinion','เสริมว่า')
# 93
rp('93','opinion',' และให้ second-look URS ภายใน 8 สัปดาห์')
rp('93','C',' ห้ามยิงนิ่วตอนติดเชื้อ'); rp('93','E',' (± cytology)')
# 94
Q['94']['opinion']="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 49 ให้ RNU with bladder cuff excision ตรงกับ EAU UTUC 2025 · ลายมือ \"ส่วนใหญ่เก็บไตไม่ได้ ∵ ไม่อยากให้แตก\" สื่อถึงการเอาออก en bloc · สไลด์ไม่ได้ระบุ template LND, intravesical instillation และ adjuvant chemotherapy ที่ปัจจุบันเป็นส่วนของการรักษา"
rp('94','B',' ซึ่งไม่ลามตามท่อไต'); rp('94','B',' + intramural segment'); rp('94','D',' (imperative)')
# 95 — stump recurrence: หลายชุดรายงาน 30–60%
rp('95','why','สูงถึงราวครึ่งหนึ่ง (รายงานสูงสุด ~58%)','ราว 30–60% ในหลายชุดรายงาน')
rp('95','summary','(สูงถึง ~ครึ่งหนึ่ง, สูงสุด ~58%)','(ราว 30–60%)')
rp('95','opinion',' และระบุว่าตัด cuff ไม่ครบเพิ่ม bladder recurrence')
rp('95','A',' ไม่มี collecting system ให้รั่ว'); rp('95','D',' — ปัญหาหลักคือ thrombus ค้าง'); rp('95','E',' — ปัญหาหลักคือ pelvic lymphocele')
# 96
rp('96','opinion',' ซึ่ง EAU 2025 ปรับปรุงใหม่'); rp('96','variants',' ควรเลี่ยงด้วยการ clip ท่อไตตั้งแต่ต้น')
rp('96','A',' ซึ่งไม่ตรงกับ specimen ที่มี ureter ยาวและก้อนในกรวยไต')
# 97
Q['97']['opinion']="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 51 ให้ nephron-sparing เฉพาะ selected case และสไลด์หน้า 52 ให้เกณฑ์ low-risk 5 ข้อพร้อมลายมือว่าต้องครบทั้ง 5 ข้อ ตรงกับ EAU UTUC 2025 ที่ให้ kidney-sparing เป็นการรักษาหลักของ low-risk · สไลด์ใช้คำ nephron-sparing ส่วน guideline ใช้ kidney-sparing"
# 98
rp('98','opinion','ปัจจุบันละเอียดกว่าสไลด์: '); rp('98','B',' ข้อนี้ไม่ทำให้หลุด low-risk')
# 99
rp('99','opinion',' ที่ให้ distal ureterectomy เป็นทางเลือกของก้อน distal ureter')
rp('99','opinion','ภาพในสไลด์เป็นการต่อปลายท่อไตเข้าหากัน ส่วน distal ureter ปัจจุบันนิยม reimplant เข้ากระเพาะปัสสาวะ','สไลด์วาดต่อปลายท่อไตเข้าหากัน แต่ distal ureter ปัจจุบัน reimplant เข้ากระเพาะปัสสาวะ')
# 100 — 4–10% = IVC involvement; จะถูกถ้า A เดิมเปลี่ยนคำถาม (สลับตัวเปรียบเทียบ)
rp('100','why','(~4–10%)','(IVC ~4–10%)'); rp('100','summary','(thrombus ~4–10%)','(IVC thrombus ~4–10%)')
Q['100']['wrong']['A']="Thrombus ใน renal vein/IVC เป็นลักษณะเด่นของ RCC ไม่ใช่ urothelial carcinoma จึงกลับด้าน · ไม่มีสถานการณ์ใดที่ urothelial carcinoma ของกรวยไตเกิด thrombus ใน renal vein/IVC บ่อยกว่า RCC เพราะ RCC เป็นมะเร็งไตที่ลามเข้าหลอดเลือดดำเด่นที่สุด"
Q['100']['opinion']="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ชีทหน้า 8 วาดเปรียบเทียบชัดว่า RCC ลามเข้า vein และ IVC ส่วน TCC กระจายลงตามท่อไตและกระเพาะปัสสาวะ ตรงกับ EAU UTUC และ RCC 2025 · ชีทใช้คำเก่า transitional cell carcinoma ปัจจุบันเรียก urothelial carcinoma และอธิบายการเกิดหลายจุดด้วยทั้ง seeding และ field change"
# รอบ 2 ตัดความยาว
rp('91','opinion',' ไม่กระทบคำตอบ')
Q['94']['opinion']="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 49 ให้ RNU with bladder cuff excision ตรงกับ EAU UTUC 2025 · ลายมือ \"ส่วนใหญ่เก็บไตไม่ได้ ∵ ไม่อยากให้แตก\" = เอาออก en bloc · สไลด์ไม่มี template LND, intravesical instillation และ adjuvant chemo ของปัจจุบัน"
Q['97']['opinion']="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 51 ให้ nephron-sparing เฉพาะ selected case และสไลด์หน้า 52 ให้เกณฑ์ low-risk 5 ข้อที่ต้องครบ ตรงกับ EAU UTUC 2025 ที่ให้ kidney-sparing เป็นการรักษาหลักของ low-risk · ต่างแค่ชื่อ: สไลด์เรียก nephron-sparing"
Q['100']['opinion']="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ชีทหน้า 8 วาดชัดว่า RCC ลามเข้า vein และ IVC ส่วน TCC กระจายลงตามท่อไตและกระเพาะปัสสาวะ ตรงกับ EAU UTUC และ RCC 2025 · ชีทใช้คำเก่า transitional cell carcinoma ปัจจุบันเรียก urothelial carcinoma"
rp('100','A',' จึงกลับด้าน')
save(Q, OUT)
