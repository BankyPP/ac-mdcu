import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r12.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 111, [57, 's10'],
 stem="A 62-year-old male smoker has painless gross hematuria. Intravenous pyelography is normal. What is the next step?",
 opts=["Repeat urinalysis within six months",
       "Empirical antibiotics for presumed cystitis",
       "Cystoscopy",
       "Percutaneous renal biopsy",
       "Diagnostic ureteroscopy with biopsy"],
 interp="ชาย 62 ปีสูบบุหรี่ <b>gross hematuria ไม่เจ็บ</b> = เสี่ยงสูงต่อ urothelial carcinoma · IVP ปกติเป็นตัวล่อ → ถามขั้นต่อไป หลักคือ<b>ภาพ upper tract ไม่ได้ดูเยื่อบุกระเพาะปัสสาวะ</b> ต้องส่องกล้อง",
 why="Hematuria ต้องประเมินครบ<b>สองส่วน</b>: <b>upper tract</b> ด้วยภาพ และ <b>lower tract</b> ด้วย <b>cystoscopy</b> — ภาพรังสีเห็นเฉพาะก้อนที่ใหญ่พอเป็น filling defect ก้อน papillary เล็กและ <b>CIS ที่แบนราบมองไม่เห็นในภาพ</b> IVP ปกติจึง<b>ตัดมะเร็งกระเพาะปัสสาวะไม่ได้</b> · gross hematuria พบมะเร็งทางเดินปัสสาวะราว <b>1 ใน 5</b> (AUA ~23%) ร่วมกับ<b>บุหรี่</b> (เสี่ยงราว 3 เท่า เป็นสาเหตุราวครึ่งหนึ่งของ bladder CA) อายุ &gt;60 และเพศชาย → <b>cystoscopy ทุกราย</b> แม้เลือดหยุดเองหรือภาพปกติ · ปัจจุบัน upper tract ใช้ <b>CT urography</b> แทน IVP ส่วน urine cytology เป็นตัวเสริม ไม่ใช่ตัวแทนการส่องกล้อง · สไลด์หน้า 57 <b>Upper tract : IVP / CT / MRI</b> ลายมือ <b>\"+\"</b> <b>Lower tract : Cystoscopy</b> · ชีทหน้า 10 <b>\"แต่ถ้า IVP ปกติไม่ได้หมายความว่าไม่มีมะเร็ง\"</b>",
 wrong={
  "A":"ตรวจปัสสาวะซ้ำใน 6 เดือนเป็นทางเลือกขั้นต่ำของ <b>microhematuria ความเสี่ยงต่ำ</b> ตาม AUA — gross hematuria ในชายสูงอายุสูบบุหรี่เป็นความเสี่ยงสูง การรอเลื่อนการวินิจฉัยมะเร็ง · จะถูกถ้าหญิง 32 ปีไม่สูบบุหรี่ ตรวจสุขภาพพบ RBC 4 ตัว/HPF ครั้งแรก ไม่มีปัจจัยเสี่ยงอื่น",
  "B":"ยาปฏิชีวนะใช้เมื่อเลือดมาจากการติดเชื้อชัดเจน — โจทย์ไม่มีแสบขัด ไข้ หรือ pyuria และให้ยาโดยไม่ส่องกล้องในชายสูบบุหรี่เสี่ยงพลาดมะเร็ง · จะถูกถ้าหญิง 25 ปีแสบขัด ถ่ายบ่อย ปัสสาวะมีเลือดปน dipstick nitrite และ leukocyte esterase บวก",
  "D":"เจาะไตใช้กับ hematuria จาก<b>โรคของ glomerulus</b> — gross hematuria ไม่เจ็บในชายสูบบุหรี่ชี้ไปที่ urothelium ไม่ใช่ glomerulus · จะถูกถ้าชาย 40 ปี microhematuria ร่วม dysmorphic RBC, RBC cast, proteinuria 2 g/วัน และ creatinine สูงขึ้น",
  "E":"Ureteroscopy + biopsy ใช้เมื่อ<b>ภาพ upper tract พบ filling defect</b> หรือ cytology บวกแต่ cystoscopy ปกติ — IVP ในโจทย์ปกติ และยังไม่ได้ดูกระเพาะปัสสาวะซึ่งพบมะเร็งบ่อยกว่ามาก · จะถูกถ้าชาย 70 ปี cystoscopy ปกติ แต่ CT urography พบ filling defect ในท่อไตซ้าย"},
 trap="เห็น 'IVP ปกติ' แล้วคิดว่าตัดมะเร็งแล้ว — IVP ดูแค่ upper tract และพลาดก้อนเล็ก/CIS ในกระเพาะปัสสาวะ · gross hematuria + บุหรี่ = <b>cystoscopy เสมอ</b> ไม่ว่าภาพเป็นอย่างไร",
 summary=["Hematuria workup = <b>upper tract imaging + lower tract cystoscopy</b> ต้องครบทั้งคู่",
  "IVP/CT ปกติ <b>ไม่ตัด</b>มะเร็งกระเพาะปัสสาวะ — ก้อนเล็กและ CIS แบนราบมองไม่เห็นในภาพ",
  "Gross hematuria: มะเร็งราว 1 ใน 5 (AUA ~23%) → cystoscopy + CT urography ทุกราย",
  "ปัจจัยเสี่ยง: <b>บุหรี่</b> (~3 เท่า) · อายุ &gt;60 · ชาย · aniline dye/อุตสาหกรรมยาง · schistosomiasis (SCC)",
  "Upper tract ปัจจุบัน: <b>CT urography</b> แทน IVP · MR urography ถ้าแพ้สารทึบรังสี/ไตเสื่อม",
  "Cytology: sensitivity สูงใน high-grade/CIS (~84%) ต่ำใน low-grade (~16%) → เสริม ไม่ทดแทน cystoscopy"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 57 ให้ upper tract imaging + cystoscopy และชีทหน้า 10 เขียนชัดว่า IVP ปกติไม่ได้แปลว่าไม่มีมะเร็ง ตรงกับ AUA Microhematuria 2025 และ EAU NMIBC 2025 · จุดต่างคือ IVP ล้าสมัยแล้ว ปัจจุบันใช้ CT urography เป็นภาพ upper tract มาตรฐาน",
 mnemonic="<b>'ภาพดูบน กล้องดูล่าง — ภาพปกติ กล้องยังต้องส่อง'</b>",
 guide="AUA/SUFU Microhematuria Guideline 2025 (amended); EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Evaluation of the urologic patient",
 variants=["ชาย 58 ปีสูบบุหรี่ gross hematuria ครั้งเดียวแล้วหายเอง → ยังต้อง cystoscopy + CT urography เลือดหยุดเองไม่ได้ตัดมะเร็ง",
  "ชาย 66 ปีกิน warfarin INR อยู่ในช่วงรักษา มี gross hematuria → ตรวจหาสาเหตุครบเหมือนคนทั่วไป ยาไม่ได้อธิบายเลือดออก",
  "หญิง 70 ปี cytology พบ high-grade cells แต่ cystoscopy และ CT urography ปกติ → random mapping biopsy + ประเมิน upper tract ด้วย ureteroscopy หา CIS ที่ซ่อนอยู่"])

mk(Q, 112, [58],
 stem="A 66-year-old man with painless hematuria has a 1.3-cm wall-based bladder mass on ultrasound. What is the next step?",
 opts=["Image-guided percutaneous core biopsy",
       "Intravesical BCG instillation",
       "Cystoscopy with transurethral resection",
       "Immediate radical cystectomy with urinary diversion",
       "Neoadjuvant cisplatin-based chemotherapy"],
 interp="ชาย 66 ปี hematuria ไม่เจ็บ + US พบก้อน 1.3 cm ติดผนังกระเพาะปัสสาวะ = สงสัย bladder tumor → ถามขั้นต่อไป หลักคือต้องได้<b>ชนิด grade และ depth</b> จากเนื้อเยื่อผ่านทางท่อปัสสาวะ",
 why="ภาพ (US CT หรือ IVP filling defect) บอกได้แค่ว่า<b>มีก้อน</b> ไม่บอกชนิด grade และความลึก ซึ่งกำหนดการรักษาทั้งหมด → ขั้นต่อไปคือ <b>cystoscopy ร่วมกับ TURBT</b>: ดูจำนวน ขนาด ตำแหน่ง ลักษณะ (papillary/ sessile/ flat) แล้วตัดก้อนออกให้หมดพร้อมชั้น <b>detrusor muscle</b> เป็น<b>ทั้งวินิจฉัยและรักษา</b>ในครั้งเดียว · EAU 2025: ภาพเห็นก้อนชัดแล้ว อาจข้าม diagnostic cystoscopy ที่ OPD ไป TURBT ได้เลย · <b>ไม่เจาะผ่านผนังหน้าท้อง</b>เข้าก้อนเพราะเสี่ยง seeding ตามทางเข็ม · BCG cystectomy หรือ neoadjuvant chemo ทุกตัว<b>ต้องรู้ stage จากพยาธิก่อน</b> · upper tract ใช้ CT urography ในก้อนที่ trigone หลายก้อน หรือความเสี่ยงสูง · สไลด์หน้า 58 ภาพ ultrasound ป้าย <b>1.3 CM</b> · <b>U BLAD MASS</b>",
 wrong={
  "A":"Core biopsy ผ่านผิวหนังใช้กับก้อนที่กล้องเข้าไม่ถึง — ก้อนในกระเพาะปัสสาวะเข้าถึงด้วย cystoscope ได้ และการแทงผ่านผนังเสี่ยง seeding อีกทั้งประเมินความลึกไม่ได้ · จะถูกถ้าชาย 30 ปีต่อมน้ำเหลือง retroperitoneum โต อัณฑะปกติทั้งตรวจและ US tumor markers ปกติ สงสัย lymphoma",
  "B":"BCG ให้<b>หลัง</b>ได้พยาธิว่าเป็น high-risk NMIBC หรือ CIS — ให้ก่อนรู้ชนิดและความลึกไม่ได้ และ BCG ไม่ใช่การรักษาก้อนที่ยังไม่ตัด · จะถูกถ้าชาย 64 ปีหลัง TURBT และ re-TURBT พยาธิเป็น T1 high-grade ตัดหมดแล้ว",
  "D":"Radical cystectomy ใช้กับ MIBC หรือ NMIBC ความเสี่ยงสูงมาก — ตัดกระเพาะปัสสาวะทั้งอันโดยไม่มีพยาธิยืนยันไม่ได้ · จะถูกถ้าชาย 60 ปี re-TURBT ยืนยัน T1 high-grade ร่วม micropapillary variant และ lymphovascular invasion ร่างกายแข็งแรง",
  "E":"Neoadjuvant cisplatin ให้ก่อน cystectomy ใน <b>MIBC ที่พยาธิยืนยันแล้ว</b> — ก้อน 1.3 cm ยังไม่มีชิ้นเนื้อ และก้อนเล็กส่วนใหญ่เป็น NMIBC · จะถูกถ้าชาย 62 ปี TURBT พบ urothelial carcinoma ลุกเข้า detrusor muscle CT ไม่พบการกระจาย eGFR 75"},
 trap="เห็นก้อนในภาพแล้วคิดว่าต้องเจาะชิ้นเนื้อแบบก้อนอวัยวะอื่น หรือกระโดดไปรักษาเลย — bladder tumor ทุกก้อนต้องผ่าน <b>cystoscopy + TURBT</b> ซึ่งเป็นทั้งวินิจฉัย staging และรักษาครั้งแรก",
 summary=["ภาพพบ bladder mass → <b>cystoscopy + TURBT</b> (วินิจฉัย + staging + รักษา ในครั้งเดียว)",
  "ภาพบอกได้แค่ 'มีก้อน' — ชนิด grade และ depth (ต้องมี detrusor muscle) ได้จากพยาธิเท่านั้น",
  "EAU 2025: ภาพเห็นก้อนชัด → ข้าม OPD cystoscopy ไป TURBT ได้",
  "ไม่ทำ percutaneous biopsy ก้อนในกระเพาะปัสสาวะ → seeding ตามทางเข็ม",
  "BCG/ neoadjuvant chemo/ radical cystectomy <b>ต้องรู้พยาธิก่อน</b>ทุกตัว",
  "Upper tract: CT urography ในก้อนที่ trigone หลายก้อน หรือ high-risk"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 58 แสดงก้อนจาก US CT และ IVP ซึ่งเป็นเพียงขั้นตรวจพบ การวินิจฉัยต้องผ่าน cystoscopy และ TURBT ตรงกับ EAU NMIBC 2025 และ AUA/SUO NMIBC 2024 · สไลด์ไม่ได้เขียนขั้นต่อไปบนหน้านี้ แต่ลำดับสไลด์ถัดไป (cystoscopy → TUR-BT) ตรงกัน ไม่มีจุดขัด guideline",
 mnemonic="<b>'เห็นก้อนในภาพ → ส่องแล้วขูด (TURBT) ไม่แทง'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; AUA/SUO Guideline on Non-Muscle Invasive Bladder Cancer 2024 (amended); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["หญิง 55 ปี CT พบผนังกระเพาะปัสสาวะหนาทั่ว ๆ ร่วมอาการกระเพาะอักเสบ เพาะเชื้อขึ้น E. coli → รักษาติดเชื้อแล้วประเมินซ้ำ",
  "ชาย 68 ปี US พบก้อนที่เคลื่อนตามท่า ไม่มีเลือดมาเลี้ยงใน Doppler หลังเลือดออกมาก → นึกถึง blood clot แต่ยังต้อง cystoscopy หาต้นเหตุ",
  "ชาย 72 ปีก้อนกระเพาะปัสสาวะร่วม hydronephrosis ข้างเดียวกัน → สงสัยลุกถึงกล้ามเนื้อที่ ureteric orifice · TURBT + CT ช่องอก ท้อง เชิงกราน"])

save(Q, OUT)

mk(Q, 113, [59, 's9'],
 stem="A 64-year-old man who worked for years in a rubber factory presents with painless gross hematuria. Cystoscopy shows a solitary 2-cm frond-like tumor attached to the bladder wall by a narrow stalk, waving freely in the irrigation fluid; the surrounding mucosa looks normal. Which characteristic is this tumor most likely to have?",
 opts=["Superficial disease with a favorable prognosis",
       "Muscle-invasive disease requiring radical cystectomy",
       "Carcinoma in situ with a high risk of progression",
       "Squamous cell carcinoma from chronic stone irritation",
       "Secondary adenocarcinoma invading from adjacent bowel"],
 interp="ชายเคยทำงานโรงงานยาง (carcinogen) + gross hematuria · cystoscopy เห็นก้อนเดี่ยวเป็นพู่ <b>มีก้านเล็ก</b> พลิ้วในน้ำ = <b>papillary tumor</b> → ถามแนวโน้มของก้อน ต้องใช้หลักว่ารูปร่างที่เห็นในกล้องบอกความลึกได้คร่าว ๆ",
 why="รูปร่างใน cystoscopy เป็น<b>ตัวทำนายความลึกเบื้องต้น</b>ก่อนได้พยาธิ: <b>papillary</b> = พู่คล้ายสาหร่าย มีแกน fibrovascular แตกกิ่ง ยึดผนังด้วย<b>ก้านเล็ก</b> พลิ้วตามน้ำ → ส่วนใหญ่เป็น <b>Ta/T1 low-grade</b> ยังไม่ลุกเข้า detrusor = <b>NMIBC</b> ซึ่งเป็นราว 70–75% ของ bladder CA รายใหม่ (Ta มากที่สุด) — ลุกลามเป็น MIBC น้อย แต่<b>เกิดซ้ำบ่อย</b>จึงต้องส่องกล้องติดตาม ตรงข้ามกับ <b>sessile/solid ฐานกว้าง</b>ที่มักกินลึกถึงกล้ามเนื้อ · ข้อจำกัด: รูปร่างเป็นแค่แนวโน้ม papillary อาจเป็น high-grade T1 ได้ <b>ต้องยืนยันด้วย TURBT ที่มี detrusor muscle</b> และ grade/stage เป็นตัวตัดสินจริง · ประวัติโรงงานยาง (aromatic amine) และบุหรี่เป็นปัจจัยเสี่ยงของ urothelial carcinoma · สไลด์หน้า 59 <b>Cystoscopy : papillary tumor</b> ลายมือ <b>\"prognosis ดี (รากเล็ก)\"</b> · ชีทหน้า 9 <b>\"ชนิดแรกไม่ค่อยจะรุนแรงมากนัก\"</b>",
 wrong={
  "B":"MIBC มักเห็นเป็น<b>ก้อน sessile/solid ฐานกว้าง</b> ผิวขรุขระหรือเนื้อตาย ไม่ใช่พู่มีก้านเล็กพลิ้วน้ำ — papillary ก้านเล็กส่วนใหญ่อยู่ในเยื่อบุ · จะถูกถ้าชาย 70 ปีสูบบุหรี่ cystoscopy พบก้อนแข็งฐานกว้าง 5 cm ใกล้ ureteric orifice ร่วม hydronephrosis ข้างเดียวกัน",
  "C":"CIS เป็น<b>ปื้นแดงแบนราบ</b> velvety ไม่มีก้อนยื่น — ก้อนพู่มีก้านไม่ใช่ลักษณะ CIS และเยื่อบุรอบก้อนในโจทย์ปกติ · จะถูกถ้าชาย 58 ปีถ่ายบ่อย ปวดเบ่ง เพาะเชื้อไม่ขึ้น cytology high-grade cystoscopy เห็นปื้นแดงแบนหลายตำแหน่ง",
  "D":"SCC ของกระเพาะปัสสาวะสัมพันธ์กับ<b>การระคายเคืองเรื้อรัง</b> (นิ่ว สายสวนค้าง schistosomiasis) มักเป็นก้อน solid มี keratin — โจทย์ไม่มีปัจจัยเหล่านี้ และ urothelial carcinoma พบบ่อยที่สุด · จะถูกถ้าชาย 50 ปี spinal cord injury คาสายสวน 20 ปี มีนิ่วกระเพาะปัสสาวะเรื้อรัง ชิ้นเนื้อพบ keratin pearl",
  "E":"Adenocarcinoma ทุติยภูมิ<b>ลามจากลำไส้ข้างเคียง</b> (ชีทหน้า 9 กล่าวถึง) มักเป็นก้อนที่ผนัง dome/ posterior ร่วม fistula — โจทย์ไม่มีอาการลำไส้หรือ pneumaturia · จะถูกถ้าชาย 68 ปีมะเร็ง sigmoid ลุกลาม มี pneumaturia ปัสสาวะมีเศษอุจจาระ cystoscopy พบก้อนที่ dome"},
 trap="เห็น 'มะเร็ง' + ประวัติ carcinogen แล้วคิดว่าต้องร้ายแรงลุกลาม — รูปร่าง<b>พู่มีก้านเล็ก</b>บอกว่าส่วนใหญ่ยังตื้น · ตัวแยก: papillary ก้านเล็ก = ตื้น · sessile ฐานกว้าง = ลึก · ปื้นแดงแบน = CIS",
 summary=["Cystoscopy ① <b>papillary ก้านเล็ก</b> = ส่วนใหญ่ superficial (Ta/T1) prognosis ดี",
  "② <b>sessile/solid ฐานกว้าง</b> = มักลุกเข้า detrusor (MIBC) · ③ <b>ปื้นแดงแบน</b> = CIS",
  "NMIBC ราว 70–75% ของรายใหม่ · Ta 70% · T1 20% · CIS 10%",
  "Papillary: แกน fibrovascular แตกกิ่ง · <b>เกิดซ้ำบ่อย</b> แต่ progression ต่ำ (ถ้า low-grade)",
  "รูปร่างเป็นแค่แนวโน้ม — ยืนยันด้วย <b>TURBT ที่มี detrusor muscle</b> · grade + stage ตัดสินจริง",
  "ปัจจัยเสี่ยง: บุหรี่ · aromatic amine (โรงงานยาง สีย้อม aniline) · schistosomiasis/นิ่ว → SCC"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 59 ลายมือ 'prognosis ดี (รากเล็ก)' และชีทหน้า 9 ว่า papillary 'ไม่ค่อยรุนแรง' ตรงกับ EAU NMIBC 2025 ที่ Ta low-grade มี progression ต่ำแต่ recurrence สูง · ข้อควรระวังคือรูปร่างไม่ใช่การวินิจฉัย papillary บางก้อนเป็น high-grade T1 ได้ · ชีทหน้า 9 ใช้ grade 4 ระดับ และ Jewett staging ซึ่งปัจจุบันใช้ WHO 2022 (low/high grade) และ TNM 8th แทน",
 mnemonic="<b>'ก้านเล็ก พลิ้วน้ำ = ตื้น ดี · ฐานกว้าง แข็ง = ลึก ร้าย'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); Campbell-Walsh-Wein Urology 13th ed. (2025) — Tumors of the bladder",
 variants=["ชาย 55 ปี ติดตามหลัง TURBT ของ Ta low-grade พบก้อน papillary 3 mm ใหม่หนึ่งก้อน → recurrence ที่พบบ่อยของ NMIBC ตัดหรือจี้ออกแล้วติดตามต่อ",
  "หญิง 62 ปี papillary tumor หลายก้อนกระจายทั่วกระเพาะปัสสาวะ ใหญ่สุด 4 cm → แม้รูปร่าง papillary แต่หลายก้อนและใหญ่ = ความเสี่ยงเกิดซ้ำสูง",
  "ชาย 66 ปี papillary tumor ก้านเล็ก แต่พยาธิหลัง TURBT เป็น high-grade ลุก lamina propria → T1 high-grade ต้อง re-TURBT และ BCG รูปร่างไม่ได้รับประกัน prognosis"])

mk(Q, 114, [60],
 stem="A 70-year-old man who smokes heavily has gross hematuria with clots and left flank discomfort. Ultrasound shows left hydronephrosis. Cystoscopy reveals a 4-cm solid, broad-based tumor with a necrotic surface near the left ureteric orifice; no fronds are seen. Which feature is this tumor most likely to have?",
 opts=["Confinement to the mucosa with a favorable prognosis",
       "Invasion into the detrusor muscle",
       "A benign inverted papilloma",
       "Origin from an urachal remnant",
       "Complete response to intravesical BCG alone"],
 interp="ชายสูงอายุสูบบุหรี่ gross hematuria + <b>hydronephrosis</b> · cystoscopy เห็นก้อน <b>solid ฐานกว้าง ผิวเนื้อตาย</b> ไม่มีพู่ = sessile tumor → ถามแนวโน้มความลึก หลักคือรูปร่าง sessile + ท่อไตอุด ชี้ว่ากินลึกถึงกล้ามเนื้อ",
 why="<b>Sessile/solid ฐานกว้าง</b>เป็นรูปร่างของก้อนที่<b>เติบโตลงลึกเข้าผนัง</b>แทนที่จะยื่นเข้าโพรง มักเป็น <b>high-grade</b> และส่วนใหญ่ลุกเข้า <b>detrusor muscle (≥T2 = MIBC)</b> · ตัวช่วยอื่นในโจทย์: ผิวเนื้อตาย ขนาด &gt;3 cm และ <b>hydronephrosis</b> ข้างเดียวกันจากก้อนกินรอบ ureteric orifice ซึ่งสัมพันธ์กับ muscle invasion และพยากรณ์แย่ · MIBC เป็นราว 25% ของรายใหม่ → TURBT ลึกให้ได้กล้ามเนื้อ + staging ด้วย <b>CT ช่องอก ท้อง เชิงกราน</b> (± mpMRI VI-RADS) · ถ้ายืนยัน cT2–T4a N0: <b>neoadjuvant cisplatin-based chemo + radical cystectomy กับ pelvic LND</b> หรือ trimodality therapy ในรายที่เหมาะ · BCG ไม่ใช่การรักษา MIBC · สไลด์หน้า 60 <b>Cystoscopy: sessile tumor</b> ลายมือ <b>\"solid mass, ฐานกว้าง\"</b>",
 wrong={
  "A":"อยู่ในเยื่อบุ prognosis ดี เป็นแนวโน้มของ <b>papillary tumor ก้านเล็ก</b> — ก้อน solid ฐานกว้างเนื้อตายร่วม hydronephrosis บ่งชี้ตรงข้าม · จะถูกถ้าชาย 60 ปี cystoscopy พบก้อนพู่เดี่ยว 1.5 cm มีก้านเล็กพลิ้วตามน้ำ เยื่อบุรอบปกติ",
  "C":"Inverted papilloma เป็นเนื้องอก<b>ไม่ร้าย</b> ผิวเรียบโค้งนูน มีเยื่อบุปกติคลุม มักอยู่ที่ trigone/ bladder neck ขนาดเล็ก — ไม่ทำให้ท่อไตอุดหรือผิวเนื้อตาย · จะถูกถ้าชาย 50 ปี hematuria เล็กน้อย cystoscopy พบตุ่มนูนผิวเรียบ 1 cm ที่ bladder neck เยื่อบุคลุมปกติ",
  "D":"Urachal carcinoma (มักเป็น adenocarcinoma) เกิดที่ <b>dome/ผนังหน้า</b>ตามแนวกลางไปสะดือ อาจมีมูกในปัสสาวะ — ก้อนในโจทย์อยู่ที่ lateral ใกล้ ureteric orifice · จะถูกถ้าชาย 50 ปีปัสสาวะมีมูก CT พบก้อนที่ dome ต่อเนื่องตามแนวกลางขึ้นไปทางสะดือ",
  "E":"การตอบสนองต่อ BCG ในกระเพาะปัสสาวะเป็นจุดเด่นของ <b>CIS และ NMIBC</b> — BCG ซึมได้แค่ผิวเยื่อบุ ไม่ถึงก้อนที่ลุกกล้ามเนื้อ · จะถูกถ้าชาย 62 ปีพยาธิเป็น primary CIS ไม่มีก้อน papillary ร่วม เยื่อบุเป็นปื้นแดงแบน cytology high-grade"},
 trap="เห็นภาพในกล้องแล้วจำแค่ว่า 'ก้อนในกระเพาะปัสสาวะ = superficial ส่วนใหญ่' — ตัวเลข 70% เป็นภาพรวม แต่ก้อน <b>sessile ฐานกว้าง + hydronephrosis</b> เป็นสัญญาณของ MIBC",
 summary=["<b>Sessile/solid ฐานกว้าง</b> = มัก high-grade + ลุก detrusor (≥T2, MIBC)",
  "สัญญาณ MIBC อื่น: ผิวเนื้อตาย · ก้อน &gt;3 cm · <b>hydronephrosis</b> จากก้อนกิน ureteric orifice",
  "MIBC ราว 25% ของรายใหม่ · T2 = กินเข้าชั้นกล้ามเนื้อ (ลายมือสไลด์ 'เริ่มกินเข้าชั้นกล้ามเนื้อ')",
  "Workup: TURBT ให้ได้กล้ามเนื้อ + CT ช่องอก ท้อง เชิงกราน (± mpMRI VI-RADS)",
  "รักษา cT2–T4a N0: <b>neoadjuvant cisplatin + radical cystectomy + PLND</b> หรือ trimodality therapy",
  "BCG ใช้กับ NMIBC/CIS เท่านั้น ไม่ใช่ MIBC"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 60 ลายมือ 'solid mass, ฐานกว้าง' เป็นรูปร่างที่ตรงข้ามกับ papillary ตรงกับ EAU MIBC 2025 ที่ hydronephrosis สัมพันธ์กับ muscle invasion · ข้อควรระวัง: รูปร่างในกล้องเป็นแค่แนวโน้ม stage จริงต้องได้จาก TURBT ที่มี detrusor muscle ร่วมภาพตัดขวาง ไม่มีจุดขัด guideline",
 mnemonic="<b>'ฐานกว้าง รากลึก — sessile = กินถึงกล้าม'</b>",
 guide="EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025; NCCN Guidelines Bladder Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Management of muscle-invasive bladder cancer",
 variants=["ชาย 74 ปีก้อน sessile ฐานกว้าง TURBT ยืนยัน T2 แต่ cisplatin-ineligible (eGFR 35) → radical cystectomy โดยไม่ให้ neoadjuvant cisplatin",
  "ชาย 65 ปี MIBC ก้อนเดี่ยว ไม่มี hydronephrosis ไม่มี CIS ต้องการเก็บกระเพาะปัสสาวะ → trimodality therapy: maximal TURBT + chemoradiation",
  "ชาย 68 ปีก้อน sessile CT พบต่อมน้ำเหลืองโตทั่ว retroperitoneum และปอด → metastatic urothelial carcinoma รักษา systemic (enfortumab vedotin + pembrolizumab) ไม่ผ่าตัด"])

mk(Q, 115, ['s10'],
 stem="A 58-year-old man who smokes has 3 months of frequency, urgency, and dysuria with repeatedly sterile urine cultures. Urine cytology shows high-grade malignant cells. Cystoscopy reveals flat, velvety red patches without any mass, and biopsy confirms urothelial carcinoma in situ. Which statement best describes this lesion?",
 opts=["A reactive change that resolves with antibiotics",
       "A low-grade lesion with minimal progression risk",
       "A lesion reliably detected by ultrasound",
       "A lesion that usually has negative urine cytology",
       "A high-grade lesion that may become invasive"],
 interp="ชายสูบบุหรี่ irritative symptoms เพาะเชื้อไม่ขึ้น cytology high-grade · cystoscopy ปื้นแดงแบนไม่มีก้อน ชิ้นเนื้อ = <b>CIS</b> → ถามธรรมชาติของโรค หลักคือ CIS แม้แบนและอยู่ในเยื่อบุ แต่เป็น high-grade ที่ลุกลามได้",
 why="<b>CIS (Tis)</b> = เซลล์มะเร็ง<b>high-grade ทุกราย</b> (ตามนิยาม) อยู่ในชั้นเยื่อบุ แบนราบ ไม่มีก้อนยื่น จึงดูเหมือนไม่ร้าย แต่ธรรมชาติ<b>ก้าวร้าว</b>: ถ้าไม่รักษา <b>ราว 54% ลุกลามเป็น MIBC</b> (EAU 2025) ร่วมกับ T1 หรือ high-grade papillary ยิ่งพยากรณ์แย่ · ลักษณะเด่น: <b>อาการระคายเคือง</b> (ถ่ายบ่อย ปวดเบ่ง แสบขัด) คล้ายกระเพาะอักเสบแต่เพาะเชื้อไม่ขึ้น · <b>cytology บวกได้สูง</b> (sensitivity ใน high-grade/CIS ~84%) · ภาพรังสีมองไม่เห็นเลย ต้อง cystoscopy + biopsy (ปื้นแดง velvety คล้ายการอักเสบ ใช้ blue-light ช่วยหาได้) · ผู้ชายต้องตรวจ prostatic urethra และ upper tract ด้วย · CIS จัดเป็น <b>high-risk NMIBC</b> รักษาด้วย BCG ไม่ใช่ TURBT อย่างเดียว · ชีทหน้า 10 <b>\"ดูคล้ายจะเป็นมะเร็งที่ไม่ร้ายแรง แต่ความจริงแล้วธรรมชาติของมันอาจร้ายแรงกว่าที่เห็น\"</b>",
 wrong={
  "A":"การอักเสบจากเชื้อทำให้เยื่อบุแดงและอาการระคายเคืองได้เหมือนกัน แต่เพาะเชื้อในโจทย์ไม่ขึ้นซ้ำ ๆ และชิ้นเนื้อยืนยันมะเร็งแล้ว · จะถูกถ้าหญิง 30 ปีแสบขัดเฉียบพลัน เพาะเชื้อขึ้น E. coli cytology ปกติ เยื่อบุแดงเป็นปื้นจาก acute bacterial cystitis",
  "B":"Low-grade + progression ต่ำเป็นลักษณะของ <b>Ta low-grade papillary</b> — CIS เป็น high-grade ตามนิยามและเป็นกลุ่ม high-risk NMIBC · จะถูกถ้าชาย 60 ปีพยาธิหลัง TURBT เป็น Ta low-grade papillary ก้อนเดียวขนาด 1.5 cm เป็นครั้งแรก",
  "C":"Ultrasound เห็นได้เฉพาะ<b>ก้อนที่ยื่นเข้าโพรง</b>ขนาดพอควร — CIS แบนราบ ภาพรังสีทุกชนิดมองไม่เห็น ต้องอาศัย cystoscopy + biopsy · จะถูกถ้าชาย 70 ปี gross hematuria มีก้อน papillary 4 cm ยื่นเข้าโพรงกระเพาะปัสสาวะ",
  "D":"Cytology ลบบ่อยใน <b>low-grade</b> (sensitivity ~16%) เพราะเซลล์คล้ายปกติ — CIS เป็น high-grade จึง cytology บวกได้สูง (~84%) ดังที่เห็นในโจทย์ · จะถูกถ้าชาย 62 ปีพยาธิเป็น Ta low-grade papillary ก้อนเล็ก 8 mm"},
 trap="เห็นคำ 'in situ' + 'แบน ไม่มีก้อน' แล้วคิดว่าเป็นระยะแรกสุด ไม่ร้าย — CIS ของกระเพาะปัสสาวะเป็น <b>high-grade</b> ลุกลามได้ราวครึ่งถ้าไม่รักษา · อย่าเทียบกับ 'in situ' ของอวัยวะอื่น",
 summary=["<b>CIS = flat, high-grade, อยู่ในเยื่อบุ แต่ aggressive</b> — ไม่รักษา ~54% เป็น MIBC",
  "อาการ: irritative (ถ่ายบ่อย ปวดเบ่ง แสบขัด) + เพาะเชื้อไม่ขึ้น · hematuria",
  "Cytology บวกสูง (~84% ใน high-grade/CIS) · ภาพรังสีมองไม่เห็น",
  "Cystoscopy: ปื้นแดง velvety คล้ายอักเสบ → biopsy · blue-light ช่วยหา",
  "CIS = <b>high-risk NMIBC</b> · ร่วม T1/high-grade papillary = พยากรณ์แย่",
  "ผู้ชาย: ตรวจ prostatic urethra + upper tract ด้วย (CIS กระจายได้หลายตำแหน่ง)"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ชีทหน้า 10 เขียนตรงว่า CIS ดูไม่ร้ายแต่ธรรมชาติร้ายแรงกว่าที่เห็น และ CIS ร่วม solid/poorly differentiated พยากรณ์แย่ ตรงกับ EAU NMIBC 2025 (ไม่รักษา ~54% ลุกลาม) · ชีทใช้ Jewett staging จัด CIS เป็น Stage O รวมกับ papillary ในเยื่อบุ ปัจจุบัน TNM 8th แยก Tis และจัดเป็น high-risk ไม่ใช่กลุ่มเดียวกับ Ta",
 mnemonic="<b>'CIS แบนแต่แสบ — in situ แต่ high-grade'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; AUA/SUO Guideline on Non-Muscle Invasive Bladder Cancer 2024 (amended); WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022)",
 variants=["ชาย 65 ปี cytology high-grade ซ้ำ cystoscopy ดูปกติ CT urography ปกติ → mapping biopsy กระเพาะปัสสาวะ + prostatic urethra หา CIS ที่มองไม่เห็น",
  "ชาย 70 ปี TURBT พบ T1 high-grade ร่วม CIS รอบก้อน → very high/high-risk NMIBC พิจารณา BCG เต็มรูปแบบหรือ early cystectomy",
  "หญิง 60 ปีถ่ายบ่อยปวดเบ่ง ได้ยาปฏิชีวนะหลายรอบ เพาะเชื้อไม่ขึ้นทุกครั้ง → ห้ามรักษาเป็น cystitis ซ้ำ ต้องส่ง cytology + cystoscopy"])

save(Q, OUT)

# ---- กระชับความยาว 113–115 ----
Q['113']['wrong']['D']="SCC สัมพันธ์กับ<b>การระคายเคืองเรื้อรัง</b> (นิ่ว สายสวนค้าง schistosomiasis) มักเป็นก้อน solid มี keratin — โจทย์ไม่มีปัจจัยเหล่านี้ · จะถูกถ้าชาย 50 ปี spinal cord injury คาสายสวน 20 ปี มีนิ่วกระเพาะปัสสาวะเรื้อรัง ชิ้นเนื้อพบ keratin pearl"
Q['113']['opinion']="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 59 ลายมือ 'prognosis ดี (รากเล็ก)' และชีทหน้า 9 ว่า papillary 'ไม่ค่อยรุนแรง' ตรงกับ EAU NMIBC 2025 (Ta low-grade progression ต่ำ recurrence สูง) · รูปร่างไม่ใช่การวินิจฉัย papillary บางก้อนเป็น high-grade T1 ได้ · ชีทใช้ grade 4 ระดับและ Jewett ปัจจุบันใช้ WHO 2022 (low/high grade) และ TNM 8th"
Q['114']['opinion']="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 60 ลายมือ 'solid mass, ฐานกว้าง' เป็นรูปร่างตรงข้าม papillary ตรงกับ EAU MIBC 2025 ที่ hydronephrosis สัมพันธ์กับ muscle invasion · รูปร่างในกล้องเป็นแค่แนวโน้ม stage จริงต้องได้จาก TURBT ที่มี detrusor muscle ร่วมภาพตัดขวาง ไม่มีจุดขัด guideline"
Q['115']['opinion']="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ชีทหน้า 10 เขียนตรงว่า CIS ดูไม่ร้ายแต่ธรรมชาติร้ายแรงกว่าที่เห็น ตรงกับ EAU NMIBC 2025 (ไม่รักษา ~54% ลุกลาม) · ชีทใช้ Jewett จัด CIS เป็น Stage O รวมกับ papillary ในเยื่อบุ ปัจจุบัน TNM 8th แยกเป็น Tis และจัดเป็น high-risk ไม่ใช่กลุ่มเดียวกับ Ta"

mk(Q, 116, ['s10', 's13'],
 stem="A 61-year-old woman has biopsy-proven primary carcinoma in situ of the bladder with no papillary tumor. CT urography and upper-tract cytology are normal, and she is fit for surgery. What is the most appropriate initial treatment?",
 opts=["Radical cystectomy with urinary diversion",
       "Intravesical BCG induction and maintenance",
       "A single postoperative instillation of mitomycin C",
       "Neoadjuvant gemcitabine and cisplatin chemotherapy",
       "External beam radiotherapy to the bladder"],
 interp="หญิง 61 ปี <b>primary CIS</b> ของกระเพาะปัสสาวะ ไม่มีก้อน papillary upper tract ปกติ ผ่าตัดได้ → ถามการรักษาเริ่มต้น หลักคือ CIS แบนกระจายตัดออกด้วย TURBT ไม่ได้ ต้องใช้ยาที่สัมผัสเยื่อบุทั้งกระเพาะปัสสาวะ",
 why="CIS กระจายเป็นปื้นแบนหลายตำแหน่ง ตัดให้หมดด้วยกล้องไม่ได้ → ต้องรักษา<b>ทั้งผิวเยื่อบุ</b>ด้วย <b>intravesical BCG</b> (เชื้อวัณโรคอ่อนฤทธิ์ กระตุ้นภูมิคุ้มกันเฉพาะที่ผ่าน Th1/cytokine) ซึ่งเป็นการรักษาที่ดีที่สุดของ CIS เหนือ intravesical chemo · ตารางมาตรฐาน: <b>induction 6 ครั้งทุกสัปดาห์</b> เริ่ม 2–4 สัปดาห์หลังตัดชิ้นเนื้อ แล้ว<b>maintenance</b> 3 ครั้งทุกสัปดาห์ที่ 3, 6, 12 เดือน และต่อทุก 6 เดือนจน<b>ครบ 1–3 ปี</b> (high-risk แนะนำ 3 ปี) · ประเมินด้วย cystoscopy + cytology ± biopsy ที่ 3 เดือน · ถ้า <b>BCG-unresponsive</b> (CIS ยังอยู่หรือกลับมาภายใน 12 เดือนหลังได้ BCG เพียงพอ) → <b>radical cystectomy</b> เป็นมาตรฐาน ส่วนรายผ่าตัดไม่ได้มีทางเลือกใหม่ (pembrolizumab, nadofaragene firadenovec) · ห้ามให้ BCG ช่วงมีเลือดออกมาก ใส่สายสวนบาดเจ็บ หรือภูมิคุ้มกันบกพร่อง · ชีทหน้า 13 <b>\"มะเร็งที่เป็น CIS อาจใช้วิธีรักษาด้วยการใช้ immunotherapy คือใช้ intravesical BCG ก่อน หากไม่ได้ผลจึงพิจารณาทำ radical cystectomy\"</b>",
 wrong={
  "A":"Radical cystectomy เป็นขั้นต่อไปเมื่อ<b>BCG ไม่ได้ผล</b> — primary CIS ส่วนใหญ่ตอบสนองต่อ BCG และเก็บกระเพาะปัสสาวะได้ การตัดทันทีเป็นการรักษาเกินในรอบแรก · จะถูกถ้าหญิง 63 ปี CIS ได้ BCG induction + maintenance ครบแล้ว biopsy ที่ 6 เดือนยังพบ CIS ร่างกายแข็งแรง",
  "C":"Single instillation หลัง TURBT ภายใน 24 ชั่วโมง ลดการเกิดซ้ำใน<b>ก้อน papillary low-risk</b> — ไม่พอสำหรับ CIS ซึ่งต้องการ BCG ต่อเนื่อง · จะถูกถ้าชาย 58 ปีเพิ่ง TURBT ก้อน papillary เดี่ยว 1.5 cm ดูเป็น low-grade ไม่มี perforation",
  "D":"Neoadjuvant gemcitabine + cisplatin ให้ก่อน cystectomy ใน <b>MIBC cT2–T4a N0</b> — CIS อยู่ในเยื่อบุ ยาเคมีทางระบบไม่ใช่การรักษาหลักของ NMIBC · จะถูกถ้าชาย 64 ปี TURBT ยืนยัน T2 ไม่มีการกระจาย eGFR 70 ร่างกายแข็งแรง",
  "E":"รังสีรักษาไม่ใช่การรักษาของ CIS ที่ผ่าตัดได้ ใช้ในรูป trimodality ของ MIBC หรือ<b>บรรเทาเลือดออก</b> · จะถูกถ้าชาย 88 ปีมะเร็งกระเพาะปัสสาวะลุกลามผ่าตัดไม่ได้ ปัสสาวะเป็นเลือดเรื้อรังจนต้องให้เลือดซ้ำ"},
 trap="เห็น 'CIS = aggressive' แล้วกระโดดไป cystectomy ทันที หรือคิดว่า TURBT + single instillation พอ — ลำดับที่ถูก: <b>BCG induction + maintenance ก่อน</b> → ไม่ตอบสนองจึง cystectomy",
 summary=["<b>CIS → intravesical BCG ก่อน</b> · BCG-unresponsive → <b>radical cystectomy</b>",
  "BCG: induction 6 ครั้งทุกสัปดาห์ + maintenance 3 ครั้งที่ 3, 6, 12 เดือน แล้วทุก 6 เดือน รวม 1–3 ปี",
  "BCG-unresponsive: CIS ยังอยู่/กลับมาภายใน 12 เดือนหลัง BCG เพียงพอ (≥5/6 induction + ≥2 ครั้งของรอบถัดไป)",
  "ผ่าตัดไม่ได้/ไม่ยอมผ่า: pembrolizumab · nadofaragene firadenovec (ทางเลือกใหม่)",
  "Single instillation หลัง TURBT = low-risk papillary ไม่ใช่ CIS",
  "ห้าม BCG: gross hematuria · traumatic catheterization · ภูมิคุ้มกันบกพร่อง · ใน 2 สัปดาห์หลัง TURBT"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 13 ให้ BCG ก่อน ไม่ได้ผลจึง radical cystectomy ตรงกับ EAU NMIBC 2025 และ AUA/SUO 2024 · ชีทไม่ได้พูดถึง maintenance ซึ่งปัจจุบันจำเป็น (induction อย่างเดียวไม่พอ) และ intravesical chemo ในชีท (thio-TEPA, doxorubicin) ด้อยกว่า BCG ใน CIS · ระบบยา MVAC ในชีทหน้า 13 ปัจจุบันใช้ gem-cis หรือ dd-MVAC",
 mnemonic="<b>'CIS → BCG ก่อน ไม่หาย ค่อยตัด'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; AUA/SUO Guideline on Non-Muscle Invasive Bladder Cancer 2024 (amended); NCCN Guidelines Bladder Cancer 2025",
 variants=["ชาย 66 ปีได้ BCG แล้วมีไข้สูง หนาวสั่น ความดันต่ำหลังใส่ยา → สงสัย BCG sepsis หยุด BCG ให้ยาต้านวัณโรค ± steroid",
  "ชาย 72 ปี CIS กลับเป็นซ้ำ 2 ปีหลังครบ BCG (เกิน 12 เดือน) → ยังไม่ใช่ BCG-unresponsive พิจารณา BCG รอบใหม่ได้",
  "หญิง 80 ปี BCG-unresponsive CIS ผ่าตัดไม่ได้เพราะโรคหัวใจรุนแรง → ทางเลือกรักษาแบบเก็บกระเพาะปัสสาวะ เช่น pembrolizumab"])

save(Q, OUT)

# ---- กระชับ 113/116 ----
Q['113']['opinion']="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 59 ลายมือ 'prognosis ดี (รากเล็ก)' และชีทหน้า 9 ว่า papillary 'ไม่ค่อยรุนแรง' ตรงกับ EAU NMIBC 2025 · แต่รูปร่างไม่ใช่การวินิจฉัย papillary บางก้อนเป็น high-grade T1 ได้ · ชีทใช้ grade 4 ระดับและ Jewett ปัจจุบันใช้ WHO 2022 (low/high grade) และ TNM 8th"
Q['116']['why']="CIS กระจายเป็นปื้นแบนหลายตำแหน่ง ตัดให้หมดด้วยกล้องไม่ได้ → ต้องรักษา<b>ทั้งผิวเยื่อบุ</b>ด้วย <b>intravesical BCG</b> (เชื้อวัณโรคอ่อนฤทธิ์ กระตุ้นภูมิคุ้มกันเฉพาะที่) ซึ่งได้ผลดีกว่า intravesical chemo ใน CIS · ตารางมาตรฐาน: <b>induction 6 ครั้งทุกสัปดาห์</b> แล้ว <b>maintenance</b> 3 ครั้งทุกสัปดาห์ที่ 3, 6, 12 เดือน และต่อทุก 6 เดือน<b>รวม 1–3 ปี</b> (high-risk แนะนำ 3 ปี) · ประเมินด้วย cystoscopy + cytology ± biopsy ที่ 3 เดือน · ถ้า <b>BCG-unresponsive</b> (CIS ยังอยู่หรือกลับมาภายใน 12 เดือนหลังได้ BCG เพียงพอ) → <b>radical cystectomy</b> เป็นมาตรฐาน รายผ่าตัดไม่ได้มีทางเลือกใหม่ เช่น pembrolizumab · ห้ามให้ BCG ช่วง gross hematuria หรือหลังใส่สายสวนบาดเจ็บ · ชีทหน้า 13 <b>\"มะเร็งที่เป็น CIS อาจใช้วิธีรักษาด้วยการใช้ immunotherapy คือใช้ intravesical BCG ก่อน หากไม่ได้ผลจึงพิจารณาทำ radical cystectomy\"</b>"
Q['116']['opinion']="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 13 ให้ BCG ก่อน ไม่ได้ผลจึง radical cystectomy ตรงกับ EAU NMIBC 2025 และ AUA/SUO 2024 · ชีทไม่ได้พูดถึง maintenance ซึ่งปัจจุบันจำเป็น และ intravesical chemo ในชีท (thio-TEPA, doxorubicin) ด้อยกว่า BCG ใน CIS · MVAC ในชีทปัจจุบันใช้ gem-cis หรือ dd-MVAC"

mk(Q, 117, [61, 62],
 stem="A 67-year-old man undergoes initial transurethral resection of a newly found bladder tumor. What are its main goals?",
 opts=["Take random biopsies of normal-looking mucosa only",
       "Remove all visible tumor and include detrusor for staging",
       "Achieve hemostasis while leaving the tumor in place",
       "Relieve bladder outlet obstruction from an enlarged prostate",
       "Remove visible tumor without needing detrusor muscle"],
 interp="ชาย 67 ปีทำ <b>TURBT ครั้งแรก</b>ของก้อนที่เพิ่งพบ ยังไม่รู้ grade และความลึก → ถามเป้าหมายของหัตถการ หลักคือ TURBT เป็น<b>ทั้งการรักษาและการ staging</b> ในครั้งเดียว",
 why="TURBT ครั้งแรกมี<b>สองเป้าหมายหลัก</b>: ① <b>ตัดก้อนที่มองเห็นออกให้หมด</b> (complete resection) ซึ่งเป็นการรักษาหลักของ NMIBC และ ② <b>วินิจฉัยและ staging</b> — ต้องได้ชิ้นเนื้อที่มี <b>detrusor muscle</b> เพราะเส้นแบ่ง T1 กับ T2 (NMIBC กับ MIBC) อยู่ที่กล้ามเนื้อ ถ้าไม่มีกล้ามเนื้อจะ<b>บอกไม่ได้ว่าลุกถึงชั้นนี้หรือไม่</b> เสี่ยง understaging · ก้อนใหญ่ตัดเป็นชิ้น ๆ แยกส่งส่วนฐานก้อน หรือทำ <b>en bloc resection</b> ให้ได้ชิ้นเนื้อเรียงชั้นชัด · ร่วมกับบันทึกจำนวน ขนาด ตำแหน่ง ลักษณะก้อน ตรวจ bimanual ใต้ยาสลบ และ biopsy เยื่อบุที่ผิดปกติหรือ prostatic urethra เมื่อสงสัย CIS · ข้อมูลเหล่านี้กำหนด risk group และการรักษาต่อ · สไลด์หน้า 62 <b>Resection of all visible tumors</b> · <b>Staging: depth include detrusor muscle</b>",
 wrong={
  "A":"Random (mapping) biopsy เยื่อบุที่ดูปกติใช้เมื่อ<b>ไม่มีก้อนให้เห็น</b>แต่ cytology บวก เพื่อหา CIS — ก้อนที่เห็นในโจทย์ต้องตัดออก ไม่ใช่ biopsy สุ่มอย่างเดียว · จะถูกถ้าชาย 68 ปี cytology high-grade ซ้ำ cystoscopy ไม่เห็นก้อน CT urography ปกติ",
  "C":"การจี้ห้ามเลือดโดยไม่ตัดก้อนเป็นหัตถการ<b>บรรเทาอาการ</b>ในผู้ป่วยระยะท้าย — ก้อนที่เพิ่งพบในโจทย์ต้องตัดออกเพื่อรักษาและ staging · จะถูกถ้าชาย 86 ปีมะเร็งกระเพาะปัสสาวะกระจายไปปอด clot retention จากก้อนที่เลือดออกซ้ำ",
  "D":"การตัดผ่านท่อปัสสาวะเพื่อแก้การอุดกั้นทางออกคือ <b>TURP</b> ของ BPH ไม่ใช่เป้าหมายของ TURBT · จะถูกถ้าชาย 72 ปี BPH ปัสสาวะไม่ออกซ้ำแม้ได้ alpha-blocker และล้มเหลวการถอดสายสวน 2 ครั้ง ทำ transurethral resection ของต่อมลูกหมาก",
  "E":"การไม่ต้องได้กล้ามเนื้อยอมรับได้ใน<b>ก้อนที่รู้แล้วว่าเป็น Ta low-grade</b> (EAU ยกเว้น TaLG) — ก้อนใหม่ยังไม่รู้ grade/stage จึงต้องได้กล้ามเนื้อ · จะถูกถ้าชาย 66 ปีมีประวัติ Ta low-grade ติดตามพบ papillary เล็ก 4 mm กลับเป็นซ้ำหนึ่งก้อน"},
 trap="คิดว่า TURBT เป็นแค่การ 'ขูดเอาชิ้นเนื้อ' หรือแค่ 'ตัดก้อนออก' อย่างใดอย่างหนึ่ง — ต้องได้<b>ทั้งสองอย่าง</b>: ตัดหมด + มี detrusor muscle เพื่อแยก T1 กับ T2",
 summary=["TURBT aims: ① <b>resect all visible tumors</b> ② <b>staging ต้องได้ detrusor muscle</b>",
  "เส้นแบ่ง NMIBC/MIBC = detrusor (T2 'เริ่มกินเข้าชั้นกล้ามเนื้อ') ไม่มีกล้ามเนื้อ = understaging",
  "เทคนิค: ส่งฐานก้อนแยก · en bloc resection ให้ชิ้นเนื้อเรียงชั้น",
  "บันทึก: จำนวน ขนาด ตำแหน่ง ลักษณะ · bimanual exam ใต้ยาสลบ",
  "Biopsy เยื่อบุผิดปกติ/ prostatic urethra เมื่อสงสัย CIS · mapping biopsy เมื่อ cytology บวกแต่ไม่เห็นก้อน",
  "หลัง TURBT: single instillation ใน low-risk (ถ้าไม่มี perforation) · ข้อมูลกำหนด risk group"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 62 ระบุ Aims of TUR-BT ตรงตัวทั้ง resection of all visible tumors และ staging ที่ต้องมี detrusor muscle ตรงกับ EAU NMIBC 2025 และ AUA/SUO 2024 · สไลด์หน้า 61 แสดงภาพการตัดด้วยห่วงลวด สอดคล้องกัน ไม่มีจุดขัด guideline (ปัจจุบันเพิ่ม en bloc resection เป็นทางเลือก)",
 mnemonic="<b>'TURBT = ตัดให้หมด + เอากล้ามมาด้วย'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; AUA/SUO Guideline on Non-Muscle Invasive Bladder Cancer 2024 (amended); Campbell-Walsh-Wein Urology 13th ed. (2025) — Transurethral and open surgery for bladder cancer",
 variants=["ชาย 70 ปีก้อน 6 cm ตัดไม่หมดในครั้งแรกเพราะใหญ่ → TURBT ไม่สมบูรณ์ ต้อง re-TURBT ภายใน 2–6 สัปดาห์",
  "หญิง 60 ปีก้อนอยู่ใน bladder diverticulum ซึ่งไม่มีชั้นกล้ามเนื้อ → ลุกออกนอกผนังได้เร็ว ตัดลึกเสี่ยงทะลุ",
  "ชาย 65 ปีก้อนที่ trigone ร่วม cytology high-grade → biopsy prostatic urethra ร่วมด้วย เพราะ CIS ลามเข้าท่อปัสสาวะส่วนต่อมลูกหมากได้"])

mk(Q, 118, [62],
 stem="A 69-year-old man's first TURBT shows noninvasive high-grade papillary carcinoma; no muscle is present. Best next step?",
 opts=["Repeat transurethral resection within six weeks",
       "Surveillance cystoscopy at three months",
       "Immediate radical cystectomy",
       "Neoadjuvant cisplatin-based chemotherapy",
       "A single mitomycin C instillation, then surveillance"],
 interp="TURBT ครั้งแรกรายงาน 'noninvasive' high-grade papillary แต่<b>ไม่มีกล้ามเนื้อในชิ้นเนื้อ</b> → ถามขั้นต่อไป ตัวล่อคือคำว่า noninvasive ชวนให้คิดว่าเป็น Ta จบแล้ว หลักคือไม่มีกล้ามเนื้อ = stage ยังไม่ครบ",
 why="Stage ของ bladder CA ตัดสินที่ <b>detrusor muscle</b>: คำว่า 'noninvasive' ในชิ้นเนื้อที่<b>ไม่มีกล้ามเนื้อ</b> แปลว่า<b>ส่วนที่ได้มาไม่ลุก</b> แต่ไม่ได้พิสูจน์ว่าก้อนที่เหลือไม่ลุกถึงกล้ามเนื้อ → staging ไม่สมบูรณ์ เสี่ยง<b>ก้อนเหลือและ understaging</b> (บางรายเป็น T1 หรือ T2 จริง) · EAU 2025 แนะนำ <b>second TURBT ใน 2–6 สัปดาห์</b>เมื่อ: ไม่มีกล้ามเนื้อในชิ้นเนื้อแรก (ยกเว้น Ta low-grade และ primary CIS) · ทุก T1 · ตัดครั้งแรกไม่หมด · ก้อนนี้เป็น <b>high-grade</b> จึงไม่อยู่ในข้อยกเว้น · หลัง re-TURBT ถ้ายังเป็น Ta high-grade → <b>BCG induction + maintenance</b> · ถ้าพบลุกกล้ามเนื้อ → แนวทาง MIBC · สไลด์หน้า 62 <b>Staging: depth include detrusor muscle</b>",
 wrong={
  "B":"Cystoscopy ที่ 3 เดือนเป็นขั้นแรกของการติดตาม<b>หลัง staging ครบแล้ว</b> — ชิ้นเนื้อ high-grade ที่ไม่มีกล้ามเนื้อยังรู้ความลึกไม่ได้ · จะถูกถ้าชาย 60 ปี TURBT ก้อนเดี่ยว 1.5 cm พยาธิเป็น Ta low-grade ตัดหมด (ไม่จำเป็นต้องมีกล้ามเนื้อใน TaLG)",
  "C":"Radical cystectomy ทันทีใช้กับ MIBC หรือ NMIBC กลุ่ม<b>เสี่ยงสูงมาก/ล้มเหลว BCG</b> — ยังไม่รู้ stage จริงจึงตัดสินใจผ่าตัดใหญ่ไม่ได้ · จะถูกถ้าชาย 65 ปี T1 high-grade กลับเป็นซ้ำที่ 6 เดือนหลังได้ BCG ครบ ร่างกายแข็งแรง",
  "D":"Neoadjuvant cisplatin ให้ใน <b>MIBC ที่ยืนยันแล้ว</b> — ชิ้นเนื้อในโจทย์ไม่มีหลักฐานลุกกล้ามเนื้อ (และไม่มีกล้ามเนื้อให้ประเมิน) · จะถูกถ้าชาย 64 ปี re-TURBT พบลุกเข้า detrusor CT ไม่พบการกระจาย eGFR 70",
  "E":"Single instillation ให้ภายใน 24 ชั่วโมงหลัง TURBT ใน<b>ก้อนที่ดูเป็น low-risk</b> — ช้าไปแล้วสำหรับโจทย์ที่ได้พยาธิแล้ว และ high-grade ต้องได้ BCG ไม่ใช่ instillation ครั้งเดียว · จะถูกถ้าชาย 57 ปีเพิ่ง TURBT ก้อน papillary เดี่ยว 1 cm ดู low-grade ไม่มี perforation"},
 trap="อ่าน 'noninvasive' แล้วสรุปเป็น Ta จบที่ surveillance — ความหมายจริงคือ<b>ชิ้นเนื้อที่ได้</b>ไม่ลุก แต่ไม่มีกล้ามเนื้อ = ยังไม่ได้ stage · high-grade + no muscle = <b>re-TURBT</b>",
 summary=["<b>ไม่มี detrusor muscle ในชิ้นเนื้อ = staging ไม่สมบูรณ์</b> → second TURBT 2–6 สัปดาห์",
  "ข้อยกเว้น (ไม่ต้อง re-TURBT แม้ไม่มีกล้ามเนื้อ): Ta low-grade · primary CIS",
  "ข้อบ่งชี้ re-TURBT อื่น: ทุก T1 · ตัดครั้งแรกไม่หมด",
  "เหตุผล: ก้อนเหลือได้บ่อย + upstaging เป็น T1/T2 → เปลี่ยนการรักษา",
  "หลัง re-TURBT: Ta/T1 high-grade → BCG induction + maintenance · ลุกกล้ามเนื้อ → แนวทาง MIBC",
  "Single instillation = ภายใน 24 ชม. หลัง TURBT ใน low-risk เท่านั้น"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 62 ให้ staging ต้องมี detrusor muscle ซึ่งชิ้นเนื้อในโจทย์ขาด ตรงกับ EAU NMIBC 2025 (second resection 2–6 สัปดาห์เมื่อไม่มีกล้ามเนื้อ ยกเว้น TaLG และ primary CIS) และ AUA/SUO 2024 · สไลด์ไม่ได้ระบุ re-TURBT ตรง ๆ แต่เป็นผลโดยตรงของหลัก staging ไม่มีจุดขัด",
 mnemonic="<b>'ไม่มีกล้าม = ไม่มี stage → ขูดซ้ำ'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; AUA/SUO Guideline on Non-Muscle Invasive Bladder Cancer 2024 (amended); NCCN Guidelines Bladder Cancer 2025",
 variants=["ชาย 61 ปี TURBT ครั้งแรกเป็น T1 high-grade และมีกล้ามเนื้อไม่ลุก → ยังต้อง re-TURBT เพราะทุก T1 ต้องตัดซ้ำ",
  "หญิง 58 ปี primary CIS จาก biopsy ไม่มีกล้ามเนื้อ → ไม่ต้อง re-TURBT ไป BCG ได้เลย",
  "ชาย 70 ปี re-TURBT ที่ 4 สัปดาห์พบลุก detrusor → upstage เป็น MIBC เปลี่ยนเป็น neoadjuvant chemo + cystectomy"])

save(Q, OUT)

mk(Q, 119, [62],
 stem="During bipolar saline transurethral resection of a large bladder tumor in a 72-year-old man, the bladder wall is perforated and perivesical fat becomes visible. Besides urine extravasation, which specific risk does this event create?",
 opts=["Dilutional hyponatremia from glycine absorption",
       "Stenosis of the ureteric orifice",
       "Urethral stricture",
       "Extravesical tumor implantation",
       "Bladder neck contracture"],
 interp="ระหว่าง TURBT แบบ bipolar (น้ำเกลือ) ผนังกระเพาะปัสสาวะ<b>ทะลุ</b>เห็นไขมันรอบนอก → ถามความเสี่ยงเฉพาะของเหตุการณ์นี้นอกจากน้ำรั่ว หลักคือรูทะลุเปิดทางให้เซลล์มะเร็งออกนอกกระเพาะปัสสาวะ",
 why="Perforation ระหว่าง TURBT แบ่งเป็น <b>extraperitoneal</b> (พบบ่อย มักเล็ก รักษาด้วยคาสายสวนระบาย 5–7 วัน) และ <b>intraperitoneal</b> (มักที่ dome รูใหญ่ ต้องผ่าตัดเย็บซ่อม) · ความเสี่ยงทางมะเร็งที่เฉพาะคือ<b>เซลล์มะเร็งหลุดออกนอกผนัง</b>ไปฝังตัวใน perivesical space หรือช่องท้อง = <b>extravesical tumor seeding/implantation</b> พบไม่บ่อยแต่พยากรณ์แย่ โดยเฉพาะ intraperitoneal · ผลต่อการรักษา: <b>ห้ามให้ single immediate instillation</b> (ยารั่วออกนอกผนังทำให้เนื้อเยื่ออักเสบรุนแรง) · การป้องกัน: ก้อนที่ lateral wall ระวัง <b>obturator jerk</b> (ไฟกระตุ้น obturator nerve ทำให้ขากระตุกจนห่วงทะลุผนัง) ใช้ obturator nerve block หรือยาหย่อนกล้ามเนื้อ ไม่เติมน้ำจนกระเพาะปัสสาวะตึง · bipolar ใช้น้ำเกลือจึงไม่มี hyponatremia แบบ glycine · สไลด์หน้า 62 <b>Perforation : risk of tumor seeding (implantation)</b>",
 wrong={
  "A":"Hyponatremia จากการดูดซึมน้ำ <b>glycine</b> (TUR syndrome) เกิดกับ <b>monopolar</b> ที่ใช้น้ำไม่มีเกลือแร่ — โจทย์ใช้ bipolar น้ำเกลือ จึงไม่เกิด dilutional hyponatremia · จะถูกถ้าชาย 75 ปีทำ monopolar TURP ใช้ glycine นาน 100 นาที แล้วสับสน คลื่นไส้ Na 118 mmol/L",
  "B":"รูเปิดท่อไตตีบเกิดจาก<b>การตัดหรือจี้บริเวณ ureteric orifice</b> ไม่ได้เป็นผลของผนังทะลุที่ตำแหน่งอื่น · จะถูกถ้าชาย 68 ปีทำ TURBT ก้อนที่คลุม ureteric orifice ซ้ายด้วยไฟจี้มาก 3 เดือนต่อมามี hydronephrosis ข้างซ้าย",
  "C":"ท่อปัสสาวะตีบเป็นผลแทรกซ้อน<b>ระยะยาว</b>จากเครื่องมือขนาดใหญ่เสียดสีหรือผ่าตัดนาน ไม่เกี่ยวกับผนังกระเพาะปัสสาวะทะลุ · จะถูกถ้าชาย 70 ปีหลัง TURP นาน 2 ชั่วโมงด้วย resectoscope ใหญ่ 4 เดือนต่อมาปัสสาวะลำเล็ก ต้องเบ่ง urethrogram พบตีบที่ bulbar urethra",
  "E":"Bladder neck contracture เป็นแผลเป็นที่คอกระเพาะปัสสาวะ พบหลัง <b>TURP ในต่อมลูกหมากขนาดเล็ก</b> หรือ radical prostatectomy ไม่ใช่ผลของผนังทะลุ · จะถูกถ้าชาย 60 ปีทำ TURP ต่อมลูกหมาก 18 g แล้ว 6 เดือนต่อมาปัสสาวะไม่พุ่ง cystoscopy พบคอกระเพาะปัสสาวะตีบเป็นวง"},
 trap="เลือกภาวะแทรกซ้อนของ TUR ที่คุ้นเคยที่สุด (TUR syndrome) โดยไม่เห็นคำว่า <b>bipolar saline</b> — และลืมว่าหัตถการนี้ตัด<b>มะเร็ง</b> รูทะลุจึงเปิดทางให้ seeding",
 summary=["<b>Perforation ระหว่าง TURBT → risk of tumor seeding (implantation)</b> นอกกระเพาะปัสสาวะ",
  "Extraperitoneal (พบบ่อย): คาสายสวน 5–7 วัน · intraperitoneal (dome, รูใหญ่): ผ่าตัดซ่อม",
  "มี perforation → <b>ห้าม single immediate instillation</b>",
  "Lateral wall: <b>obturator jerk</b> → obturator nerve block/ยาหย่อนกล้ามเนื้อ · ไม่เติมน้ำจนตึง",
  "TUR syndrome (hyponatremia) = monopolar + glycine · bipolar น้ำเกลือไม่เกิด",
  "ก้อนใน diverticulum (ไม่มีกล้ามเนื้อ) และผนังบางเสี่ยงทะลุมากขึ้น"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 62 เขียนตรงตัว Perforation : risk of tumor seeding (implantation) ตรงกับ EAU NMIBC 2025 ที่ห้าม single instillation เมื่อมี perforation และรายงานการกลับเป็นนอกกระเพาะปัสสาวะหลัง perforation · ข้อสังเกต: อุบัติการณ์ seeding จริงต่ำ โดยเฉพาะ extraperitoneal แต่เป็นความเสี่ยงที่เฉพาะกับหัตถการมะเร็ง",
 mnemonic="<b>'ทะลุ = รั่วน้ำ + รั่วเซลล์ → งด instillation'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Transurethral and open surgery for bladder cancer; AUA/SUO Guideline on Non-Muscle Invasive Bladder Cancer 2024 (amended)",
 variants=["ชาย 66 ปี TURBT ก้อนที่ dome แล้วท้องอืด ปวดทั่วท้อง creatinine ขึ้น น้ำล้างเข้าไม่ออก → intraperitoneal perforation ผ่าตัดเย็บซ่อม",
  "ชาย 70 ปี TURBT ก้อนที่ lateral wall ขากระตุกทุกครั้งที่จี้ → obturator reflex ทำ obturator nerve block ก่อนตัดต่อ",
  "หญิง 62 ปี TURBT ก้อนเล็กมีรูทะลุ extraperitoneal เล็กน้อย → ไม่ให้ mitomycin C หลังผ่าตัด คาสายสวนระบายจนรูปิด"])

mk(Q, 120, [63, 's11'],
 stem="A 63-year-old woman undergoes transurethral resection of a papillary bladder tumor. Pathology shows urothelial carcinoma invading the lamina propria, while the detrusor muscle in the specimen is free of tumor. How should this tumor be classified?",
 opts=["Ta, noninvasive papillary carcinoma",
       "Tis, flat carcinoma in situ",
       "T2a, invasion of superficial muscle",
       "T3a, microscopic perivesical invasion",
       "T1, non-muscle-invasive disease"],
 interp="TURBT ก้อน papillary พยาธิลุก <b>lamina propria</b> และมีกล้ามเนื้อในชิ้นเนื้อที่<b>ไม่มีมะเร็ง</b> (staging เชื่อถือได้) → ถามการจัด T stage หลักคือ TNM: ลุก lamina propria = T1 ซึ่งยังเป็น NMIBC",
 why="TNM 8th (UICC/AJCC) ของ bladder: <b>Ta</b> = papillary ไม่ลุก · <b>Tis</b> = CIS แบน · <b>T1</b> = ลุก <b>lamina propria</b> (subepithelial connective tissue) · <b>T2a/T2b</b> = ลุก detrusor ครึ่งใน/ครึ่งนอก · <b>T3a/T3b</b> = ไขมันรอบนอกระดับกล้องจุลทรรศน์/ตาเปล่า · T4 = อวัยวะข้างเคียง → ก้อนในโจทย์ = <b>T1</b> และกล้ามเนื้อปลอดมะเร็ง = <b>NMIBC</b> (Ta + T1 + Tis ราว 70–75% ของรายใหม่) · T1 ส่วนใหญ่เป็น high-grade = <b>high-risk NMIBC</b>: ต้อง <b>re-TURBT 2–6 สัปดาห์</b> (ทุก T1) แล้ว <b>BCG induction + maintenance</b> · กลุ่มเสี่ยงสูงมาก (เช่น variant histology, LVI, ร่วม CIS) พิจารณา early cystectomy · T1G3 ที่ได้ BCG maintenance ยังลุกลามราว 20% ใน 5 ปี · ชีทใช้ Jewett (Stage A = submucosa ≈ T1) · สไลด์หน้า 63 <b>Not invaded the detrusor muscle</b> · <b>Ta (70%), T1 (20%), CIS (10%)</b>",
 wrong={
  "A":"Ta คือ papillary ที่<b>ยังไม่ลุกผ่าน basement membrane</b> อยู่ในเยื่อบุ — โจทย์ลุก lamina propria แล้วจึงเลื่อนเป็น T1 · จะถูกถ้าหญิง 60 ปี TURBT ก้อนพู่ พยาธิเป็น papillary urothelial carcinoma ไม่ลุก lamina propria มีกล้ามเนื้อปกติในชิ้นเนื้อ",
  "B":"Tis คือ CIS ที่<b>แบนราบ</b> high-grade อยู่ในเยื่อบุ ไม่มีก้อนพู่และไม่ลุก lamina propria — ก้อนในโจทย์เป็น papillary และลุกแล้ว · จะถูกถ้าชาย 58 ปีปื้นแดงแบนไม่มีก้อน biopsy พบเซลล์ high-grade เต็มชั้นเยื่อบุ ไม่ลุกลงล่าง",
  "C":"T2a คือ<b>ลุก detrusor ครึ่งใน</b> — โจทย์ระบุกล้ามเนื้อในชิ้นเนื้อปลอดมะเร็ง จึงยังไม่ถึง T2 · จะถูกถ้าชาย 66 ปี TURBT พบมะเร็งลุกเข้า muscularis propria ครึ่งใน และ cystectomy ยืนยันไม่ลึกเกินครึ่งในของกล้ามเนื้อ",
  "D":"T3a คือ<b>ลุกผ่านกล้ามเนื้อเข้าไขมันรอบกระเพาะปัสสาวะในระดับกล้องจุลทรรศน์</b> ซึ่งประเมินได้จากชิ้น cystectomy — โจทย์ยังไม่ถึงกล้ามเนื้อ · จะถูกถ้าชาย 70 ปีพยาธิจาก radical cystectomy พบมะเร็งลุกเข้า perivesical fat เห็นได้เฉพาะในกล้องจุลทรรศน์"},
 trap="เห็นคำว่า 'invading' แล้วคิดว่าเป็น invasive = MIBC — เส้นแบ่ง NMIBC/MIBC คือ <b>detrusor muscle</b> ไม่ใช่ basement membrane · ลุก lamina propria = <b>T1 ยังเป็น NMIBC</b> แต่เป็น high-risk",
 summary=["<b>ลุก lamina propria ไม่ถึงกล้ามเนื้อ = T1 = NMIBC</b>",
  "TNM: Ta papillary ไม่ลุก · Tis CIS แบน · T1 lamina propria · T2a/b กล้ามเนื้อครึ่งใน/นอก · T3a/b ไขมันกล้องจุลทรรศน์/ตาเปล่า · T4 อวัยวะข้างเคียง",
  "NMIBC ราว 70–75% · Ta 70% · T1 20% · CIS 10% (สไลด์หน้า 63)",
  "T1 (ส่วนใหญ่ high-grade) = high-risk → <b>re-TURBT ทุกราย</b> → BCG induction + maintenance",
  "T1 กลุ่มเสี่ยงสูงมาก (variant, LVI, ร่วม CIS) → พิจารณา early cystectomy",
  "Jewett เก่า: O = mucosa/CIS · A = submucosa (≈T1) · B1/B2 = กล้ามเนื้อตื้น/ลึก"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 63 นิยาม NMIBC ว่า Not invaded the detrusor muscle และรวม T1 ไว้ ตรงกับ TNM 8th และ EAU NMIBC 2025 · ชีทหน้า 11 ใช้ Jewett (O, A, B1, B2, C, D) ซึ่งเลิกใช้แล้ว Stage A เทียบ T1 · สไลด์ไม่ได้ระบุว่า T1 เป็น high-risk ที่ต้อง re-TURBT และ BCG ซึ่งปัจจุบันเป็นมาตรฐาน",
 mnemonic="<b>'a ผิว · 1 ใต้ผิว · 2 กล้าม · 3 ไขมัน · 4 ข้างบ้าน'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025; UICC TNM Classification of Malignant Tumours 8th ed. (2017) / AJCC Cancer Staging Manual 8th ed.; WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022)",
 variants=["ชาย 64 ปี T1 high-grade ร่วม micropapillary variant หลัง re-TURBT → very high-risk NMIBC พิจารณา radical cystectomy เร็ว",
  "ชาย 66 ปีมะเร็งลุกเข้า stroma ของต่อมลูกหมากจากกระเพาะปัสสาวะ → T4a",
  "หญิง 58 ปี T1 high-grade ที่ re-TURBT ไม่พบก้อนเหลือ → BCG induction + maintenance 3 ปี ติดตาม cystoscopy + cytology ทุก 3 เดือนในช่วง 2 ปีแรก"])

save(Q, OUT)

Q['119']['opinion']="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 62 เขียนตรงตัว Perforation : risk of tumor seeding (implantation) และ EAU NMIBC 2025 ห้าม single instillation เมื่อมี perforation · ข้อสังเกต: seeding จริงพบไม่บ่อย โดยเฉพาะ extraperitoneal แต่เป็นความเสี่ยงที่เฉพาะกับการตัดมะเร็ง ไม่มีจุดขัด guideline"
save(Q, OUT)

# ===== แก้หลังตรวจอิสระ + ตัดความยาว (8 ธ.ค. 2026) — ทับค่าหลัง mk และบรรทัดทับค่าเดิม (รันซ้ำได้) =====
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

# 111 — gross hematuria: มะเร็งราว 10–20% (ไม่ยืนยันตัวเลข AUA ~23%) ให้ตรงกับข้อ 107
rp('111','why','ราว <b>1 ใน 5</b> (AUA ~23%)','ราว <b>10–20%</b>'); rp('111','summary','มะเร็งราว 1 ใน 5 (AUA ~23%)','มะเร็งราว 10–20%')
Q['111']['opinion']="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 57 ให้ upper tract imaging + cystoscopy และชีทหน้า 10 เขียนว่า IVP ปกติไม่ได้แปลว่าไม่มีมะเร็ง ตรงกับ AUA Microhematuria 2025 และ EAU NMIBC 2025 · IVP ล้าสมัยแล้ว ปัจจุบันใช้ CT urography"
Q['111']['wrong']['A']="ตรวจปัสสาวะซ้ำใน 6 เดือนเป็นทางเลือกของ <b>microhematuria ความเสี่ยงต่ำ</b> — gross hematuria ในชายสูงอายุสูบบุหรี่เป็นความเสี่ยงสูง · จะถูกถ้าหญิง 32 ปีไม่สูบบุหรี่ ตรวจสุขภาพพบ RBC 4 ตัว/HPF ครั้งแรก ไม่มีปัจจัยเสี่ยงอื่น"
rp('111','B',' ถ่ายบ่อย'); rp('111','E','ซึ่งพบมะเร็งบ่อยกว่ามาก')
# 112
Q['112']['opinion']="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 58 แสดงก้อนจาก US CT และ IVP ซึ่งเป็นแค่ขั้นตรวจพบ การวินิจฉัยต้องผ่าน cystoscopy + TURBT ตรงกับ EAU NMIBC 2025 และ AUA/SUO 2024 · ไม่มีจุดขัด guideline"
Q['112']['wrong']['A']="Core biopsy ผ่านผิวหนังใช้กับก้อนที่กล้องเข้าไม่ถึง — ก้อนในกระเพาะปัสสาวะเข้าถึงด้วย cystoscope ได้ การแทงผ่านผนังเสี่ยง seeding และประเมินความลึกไม่ได้ · จะถูกถ้าชาย 30 ปีต่อมน้ำเหลือง retroperitoneum โต อัณฑะและ tumor markers ปกติ สงสัย lymphoma"
rp('112','D',' ร่างกายแข็งแรง')
# 113 — quote ชีทหน้า 9 ต้องตรงตัว
rp('113','interp',' (carcinogen)')
Q['113']['opinion']="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 59 ลายมือ 'prognosis ดี (รากเล็ก)' และชีทหน้า 9 ว่าชนิด papillary 'ไม่ค่อยจะรุนแรงมากนัก' ตรงกับ EAU NMIBC 2025 · ชีทใช้ grade 4 ระดับและ Jewett ปัจจุบันใช้ WHO 2022 (low/high grade) และ TNM 8th"
rp('113','variants',' รูปร่างไม่ได้รับประกัน prognosis')
rp('113','B',' — papillary ก้านเล็กส่วนใหญ่อยู่ในเยื่อบุ'); rp('113','D',' มักเป็นก้อน solid มี keratin')
rp('113','E',' (ชีทหน้า 9 กล่าวถึง)'); rp('113','E',' ปัสสาวะมีเศษอุจจาระ')
# 114 — ลายมือ 'เริ่มกินเข้าชั้นกล้ามเนื้อ' อยู่สไลด์หน้า 62 ซึ่งไม่อยู่ใน pages → ตัด quote
rp('114','interp','ชายสูงอายุสูบบุหรี่','ชายสูบบุหรี่')
rp('114','summary'," (ลายมือสไลด์ 'เริ่มกินเข้าชั้นกล้ามเนื้อ')")
Q['114']['opinion']="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 60 ลายมือ 'solid mass, ฐานกว้าง' เป็นรูปร่างตรงข้าม papillary ตรงกับ EAU MIBC 2025 ที่ hydronephrosis สัมพันธ์กับ muscle invasion · รูปร่างเป็นแค่แนวโน้ม stage จริงต้องได้จาก TURBT ที่มี detrusor muscle ไม่มีจุดขัด guideline"
rp('114','variants',' (enfortumab vedotin + pembrolizumab)')
rp('114','C',' มีเยื่อบุปกติคลุม'); rp('114','C',' ขนาดเล็ก'); rp('114','D',' อาจมีมูกในปัสสาวะ')
# 115 — Stage O อยู่ชีทหน้า 9 ซึ่งไม่อยู่ใน pages → ตัดจาก opinion
rp('115','interp','และอยู่ในเยื่อบุ ')
Q['115']['opinion']="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ชีทหน้า 10 เขียนตรงว่า CIS ดูไม่ร้ายแต่ธรรมชาติร้ายแรงกว่าที่เห็น ตรงกับ EAU NMIBC 2025 (ไม่รักษา ~54% ลุกลาม) · ปัจจุบัน TNM 8th แยก CIS เป็น Tis และจัดเป็น high-risk NMIBC ไม่ใช่กลุ่มเดียวกับ Ta"
rp('115','A','ไม่ขึ้นซ้ำ ๆ','ไม่ขึ้น'); rp('115','A',' cytology ปกติ')
# 116 — EAU 2025 absolute contraindication: 2 สัปดาห์หลัง TURBT · visible haematuria · traumatic catheterisation · symptomatic UTI
rp('116','why',' · ห้ามให้ BCG ช่วง gross hematuria หรือหลังใส่สายสวนบาดเจ็บ')
rp('116','summary','ภูมิคุ้มกันบกพร่อง','UTI ที่มีอาการ')
Q['116']['opinion']="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 13 ให้ BCG ก่อน ไม่ได้ผลจึง radical cystectomy ตรงกับ EAU NMIBC 2025 · ชีทไม่ได้พูดถึง maintenance ซึ่งปัจจุบันจำเป็น และ intravesical chemo ในชีท (thio-TEPA, doxorubicin) ด้อยกว่า BCG ใน CIS"
rp('116','A',' การตัดทันทีเป็นการรักษาเกินในรอบแรก')
# 117
Q['117']['opinion']="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 62 ระบุ Aims of TUR-BT ตรงตัวทั้ง resection of all visible tumors และ staging ที่ต้องมี detrusor muscle ตรงกับ EAU NMIBC 2025 และ AUA/SUO 2024 · ไม่มีจุดขัด (ปัจจุบันเพิ่ม en bloc resection เป็นทางเลือก)"
rp('117','A','อย่างเดียว'); rp('117','E',' (EAU ยกเว้น TaLG)')
# 118 — EAU 2025: single instillation สำหรับก้อนที่ดู low-risk และ intermediate บางราย
Q['118']['opinion']="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 62 ให้ staging ต้องมี detrusor muscle ซึ่งชิ้นเนื้อในโจทย์ขาด ตรงกับ EAU NMIBC 2025 (second resection 2–6 สัปดาห์ ยกเว้น TaLG และ primary CIS) · สไลด์ไม่ได้ระบุ re-TURBT ตรง ๆ แต่เป็นผลโดยตรงของหลัก staging"
rp('118','summary',' ใน low-risk เท่านั้น',' ในก้อนที่ดู low-risk (EAU: intermediate บางราย)')
rp('118','B',' (ไม่จำเป็นต้องมีกล้ามเนื้อใน TaLG)'); rp('118','E',' ไม่ใช่ instillation ครั้งเดียว'); rp('118','E','สำหรับโจทย์')
# 119
rp('119','why',' · bipolar ใช้น้ำเกลือจึงไม่มี hyponatremia แบบ glycine')
Q['119']['opinion']="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 62 เขียนตรงตัว Perforation : risk of tumor seeding (implantation) และ EAU NMIBC 2025 ห้าม single instillation เมื่อมี perforation · seeding จริงพบไม่บ่อย แต่เป็นความเสี่ยงเฉพาะของการตัดมะเร็ง"
rp('119','A',' ที่ใช้น้ำไม่มีเกลือแร่'); rp('119','A',' คลื่นไส้'); rp('119','C','ขนาดใหญ่เสียดสีหรือผ่าตัดนาน','ขนาดใหญ่'); rp('119','E',' หรือ radical prostatectomy')
# 120 — ตัวเลข T1G3 ~20% ไม่ยืนยัน (EAU ให้ 15–22% เฉพาะ very high-risk) → ตัด
rp('120','why','T1G3 ที่ได้ BCG maintenance ยังลุกลามราว 20% ใน 5 ปี · ')
Q['120']['opinion']="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 63 นิยาม NMIBC ว่า Not invaded the detrusor muscle และรวม T1 ไว้ ตรงกับ TNM 8th และ EAU NMIBC 2025 · ชีทหน้า 11 ใช้ Jewett ซึ่งเลิกใช้แล้ว (Stage A เทียบ T1) · สไลด์ไม่ได้ระบุว่า T1 ต้อง re-TURBT และ BCG"
rp('120','A',' อยู่ในเยื่อบุ'); rp('120','A',' ก้อนพู่'); rp('120','D',' ซึ่งประเมินได้จากชิ้น cystectomy')
# รอบ 2 ตัดความยาว
rp('112','A',' การแทงผ่านผนังเสี่ยง seeding และประเมินความลึกไม่ได้',' แทงผ่านผนังเสี่ยง seeding')
rp('114','opinion',' ไม่มีจุดขัด guideline')
save(Q, OUT)
