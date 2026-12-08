import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r11.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 101, ['s8', 's2'],
 stem="A 66-year-old man has a 3-cm high-grade urothelial carcinoma of the left renal pelvis confirmed on CT urography and ureteroscopic biopsy. The surgeon plans radical nephroureterectomy with excision of the ipsilateral ureteral orifice and a bladder cuff, rather than the radical nephrectomy with division of the upper ureter used for renal cell carcinoma. What is the main reason for removing the entire ureter?",
 opts=["Its lymphatics are the main nodal drainage route of renal pelvic cancer",
       "A refluxing ureteral stump would cause recurrent infection",
       "Urothelial cancer is multifocal and recurs in a retained stump",
       "The tumour typically extends as a thrombus down the ureteral lumen",
       "Complete excision allows postoperative cystoscopy to be omitted"],
 interp="มะเร็ง urothelial ที่กรวยไต วางแผน nephroureterectomy + bladder cuff ต่างจาก RCC ที่ตัดท่อไตแค่ส่วนบน → ถามเหตุผลที่ต้องเอาท่อไตทั้งเส้น ต้องใช้หลัก field change/multifocal ของ urothelium",
 why="Urothelium ตั้งแต่กรวยไตถึงกระเพาะสัมผัส carcinogen ในปัสสาวะเดียวกัน จึงเกิด<b>field change</b> — เป็น<b>หลายตำแหน่ง (multifocal)</b> และเซลล์<b>หลุดไปฝังตัวตามทางปัสสาวะ (intraluminal seeding)</b> · ถ้าเหลือท่อไตส่วนล่างไว้ รายงานเดิมพบ<b>มะเร็งกลับเป็นใน ureteral stump ราว 30–75%</b> → มาตรฐานคือ <b>radical nephroureterectomy + bladder cuff excision</b> (EAU UTUC 2025) ตามด้วย <b>single postoperative intravesical chemotherapy</b> เพราะยังกลับเป็นในกระเพาะปัสสาวะได้ 22–47% · ส่วน RCC แพร่ทาง<b>tumor thrombus เข้า renal vein–IVC</b> และน้ำเหลือง ไม่ลงท่อไต จึงตัดท่อไตแค่ส่วนบน · ชีทหน้า 2 <b>\"อาจไปตามท่อน้ำเหลืองได้ด้วย แต่จะไม่ไปทางท่อไต\"</b> และชีทหน้า 8 <b>\"ใน transitional cell carcinoma ให้ตัดท่อไตออกถึงกระเพาะปัสสาวะ พร้อมทั้งเอาผนังกระเพาะปัสสาวะที่อยู่รอบท่อไตออกด้วย\"</b>",
 wrong={
  "A":"ท่อไตไม่ใช่ทางระบายน้ำเหลืองหลักของมะเร็งกรวยไต — กรวยไตระบายสู่ hilar และ paracaval/paraaortic nodes จึงทำ template lymph node dissection แยกต่างหาก · ไม่มีสถานการณ์ใดที่ท่อไตเป็นทางระบายน้ำเหลืองหลักของมะเร็งกรวยไต เพราะท่อน้ำเหลืองของไตวิ่งตามหลอดเลือดไปที่ hilum",
  "B":"stump ที่ไหลย้อนติดเชื้อซ้ำเป็นเหตุผลจริงของการตัดท่อไตทั้งเส้น แต่ในโรคไม่ร้ายแรงที่มี reflux ไม่เกี่ยวกับมะเร็ง · จะถูกถ้าเด็กอายุ 3 ปี ไตขวาไม่ทำงานจาก reflux nephropathy ร่วม vesicoureteral reflux grade V และติดเชื้อทางเดินปัสสาวะซ้ำ กำลังจะผ่าตัดเอาไตออก",
  "D":"tumor thrombus เป็นลักษณะของ RCC ที่ลามเข้า renal vein–IVC (ชีทรูป A) — urothelial carcinoma โตเป็นก้อน papillary และฝังตัวตามทางปัสสาวะ · ไม่มีสถานการณ์ใดที่ใช้ thrombus ในโพรงท่อไตเป็นเหตุผลหลักให้ตัดท่อไตทั้งเส้น เพราะการแพร่ลงท่อไตเกิดจาก multifocality และ seeding",
  "E":"ตรงข้ามกับความจริง — หลัง nephroureterectomy ยังกลับเป็นในกระเพาะปัสสาวะ 22–47% จึงต้อง<b>cystoscopy ติดตามทุกราย</b> (EAU UTUC 2025) และ CT urography ดูไตอีกข้าง · ไม่มีสถานการณ์ใดที่ผู้ป่วย UTUC หลังผ่าตัดงดส่องกล้องติดตามได้ เพราะความเสี่ยงกลับเป็นในกระเพาะปัสสาวะสูงทุกกลุ่ม"},
 trap="จำแค่ 'ผ่าตัดเอาไตออก' เหมือนกันทั้งสองโรค แล้วเดาเหตุผลจากหลอดเลือด/น้ำเหลือง — แยกด้วยต้นกำเนิด: เนื้อไต (RCC) แพร่ทางหลอดเลือด · เยื่อบุทางเดินปัสสาวะ (UC) แพร่ตามท่อและเกิดหลายจุด",
 summary=["UTUC → radical nephroureterectomy + bladder cuff เพราะ field change/ multifocal + intraluminal seeding ลงท่อไต",
  "เหลือ ureteral stump → กลับเป็นใน stump ราว 30–75% (รายงานเดิม) และติดตามยาก",
  "หลังผ่าตัด UTUC: single intravesical chemotherapy (MMC) ลดการกลับเป็นในกระเพาะปัสสาวะ (22–47%) + cystoscopy ติดตาม",
  "RCC: แพร่ทาง renal vein → IVC → right atrium เป็น tumor thrombus และน้ำเหลือง 'ไม่ไปทางท่อไต'",
  "RCC: radical nephrectomy ตัดท่อไตส่วนบน + เอา thrombus ออก · T1 ทำ partial nephrectomy ถ้าทำได้",
  "ชีทรูปที่ 1: A = RCC (เส้นประครอบไต+ท่อไตส่วนบน+thrombus) · B = TCC (ท่อไตทั้งเส้นถึงผนังกระเพาะ + TUR-B ก้อนในกระเพาะ)"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 2 และ 8 อธิบายขอบเขตผ่าตัดตามเส้นทางแพร่กระจายตรงกับ EAU UTUC 2025 · ชีทใช้คำเก่า transitional cell carcinoma (ปัจจุบัน urothelial carcinoma) และไม่ได้กล่าวถึง single postoperative intravesical instillation และ kidney-sparing ในก้อน low-risk",
 mnemonic="<b>'Vein for RCC, Urine for UC' — RCC ไปตามเลือด · UC ไปตามน้ำ (ปัสสาวะ) จึงต้องเอาท่อทั้งเส้น</b>",
 guide="EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025; EAU Guidelines on Renal Cell Carcinoma 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Urothelial tumors of the upper urinary tract",
 variants=["ผู้ป่วย low-grade UTUC ก้อนเดี่ยว &lt;2 cm ที่ท่อไตส่วนต้น CT ไม่มีการลุกลาม → kidney-sparing ด้วย ureteroscopic laser ablation แล้วส่องติดตามใกล้ชิด",
  "ผู้ป่วย RCC 9 cm มี tumor thrombus ใน IVC ใต้ hepatic veins → radical nephrectomy + IVC thrombectomy (ไม่ต้องเอาท่อไตทั้งเส้น)",
  "ผู้ป่วยหลัง nephroureterectomy ทำ cystoscopy 3 เดือนพบ papillary tumor ใหม่ในกระเพาะปัสสาวะ → TURBT (intravesical recurrence จาก seeding/field change)"])

mk(Q, 102, [54],
 stem="A 72-year-old man presents with two episodes of painless gross hematuria. Cystoscopy shows a 2-cm papillary tumour on the lateral bladder wall. He has smoked one pack per day for 45 years, drinks four cups of coffee daily, uses saccharin sweetener, and has taken pioglitazone for type 2 diabetes for three years. Which factor contributes most to his bladder cancer risk?",
 opts=["Cigarette smoking","Daily coffee consumption","Saccharin sweetener use","Long-term pioglitazone therapy","Type 2 diabetes mellitus itself"],
 interp="ชาย 72 ปี painless gross hematuria พบ papillary tumor ในกระเพาะปัสสาวะ มีหลายปัจจัยปน → ถามปัจจัยเสี่ยงที่มีน้ำหนักมากที่สุด ต้องรู้ว่า smoking เป็นสาเหตุอันดับหนึ่ง",
 why="<b>การสูบบุหรี่</b>เป็นปัจจัยเสี่ยงที่สำคัญที่สุดของ bladder cancer — สารก่อมะเร็งในควัน (<b>aromatic amines เช่น 4-aminobiphenyl</b> และ polycyclic aromatic hydrocarbons) ถูกเปลี่ยนที่ตับแล้ว<b>ขับออกทางปัสสาวะ</b> แช่ urothelium อยู่นาน · ความเสี่ยงเพิ่ม <b>2–6 เท่า</b> (EAU 2025: ผู้ที่ยังสูบ HR ~4.1 เลิกแล้ว ~2.2) สัมพันธ์กับ pack-years และคิดเป็น<b>สาเหตุราว 50–65% ในชาย</b> · เลิกบุหรี่ความเสี่ยงลดลง ~40% ใน 1–4 ปีแต่ไม่กลับเท่าคนไม่สูบ และการเลิกยังลดการกลับเป็นซ้ำหลัง TURBT → ต้องแนะนำเลิกบุหรี่ทุกราย · ปัจจัยอื่นในโจทย์มีหลักฐานอ่อนหรือไม่มี: กาแฟและ saccharin ไม่สัมพันธ์ในคน pioglitazone มีสัญญาณเสี่ยงเล็กน้อยไม่สม่ำเสมอ · ชายอายุ 72 ปียังตรงกับ peak 70–80 และเพศชาย 3–4 เท่า · สไลด์หน้า 54 <b>\"Cigarette smoking : 2-6 folds\"</b>",
 wrong={
  "B":"กาแฟเคยถูกสงสัยจากการศึกษาแบบ case-control เก่า แต่เมื่อปรับการสูบบุหรี่ (คนดื่มกาแฟมักสูบด้วย) ความสัมพันธ์หายไป IARC 2016 จัดกาแฟเป็น Group 3 · ไม่มีสถานการณ์ใดที่กาแฟเป็นปัจจัยเสี่ยงหลักของ bladder cancer เพราะหลักฐานในคนไม่พบความสัมพันธ์อิสระ",
  "C":"saccharin ทำให้เกิดมะเร็งกระเพาะปัสสาวะในหนูผ่านกลไก urinary precipitate เฉพาะสัตว์ฟันแทะ ไม่เกิดในคน จึงถูกถอดจากรายการสารก่อมะเร็งของสหรัฐฯ ตั้งแต่ปี 2000 · ไม่มีสถานการณ์ใดที่ saccharin เป็นปัจจัยเสี่ยงหลักในมนุษย์ เพราะกลไกในหนูไม่เกิดในคน",
  "D":"pioglitazone มีรายงาน (FDA 2011) ว่าใช้นานเกิน 1–2 ปีอาจเพิ่มความเสี่ยงเล็กน้อย แต่ meta-analysis ไม่สม่ำเสมอ และน้อยกว่าบุหรี่มาก · จะถูกถ้าชายอายุ 70 ปีไม่เคยสูบบุหรี่ ไม่มีสัมผัสสารเคมี ใช้ pioglitazone ขนาดสูงมา 5 ปี แล้วพบ papillary tumor (เป็นปัจจัยเดียวที่มี)",
  "E":"เบาหวานเองมีความสัมพันธ์กับ bladder cancer อ่อนมากและถูกปนด้วยบุหรี่/ยา · ความสำคัญของเบาหวานคือเพิ่มการติดเชื้อทางเดินปัสสาวะซึ่งอาจบัง hematuria · ไม่มีสถานการณ์ใดที่เบาหวานเป็นปัจจัยเสี่ยงหลักเหนือบุหรี่ 45 pack-years เพราะขนาดผลต่างกันหลายเท่า"},
 trap="ช้อยที่ 'เคยมีข่าว' (saccharin, pioglitazone, กาแฟ) ดูน่าสงสัย แต่ขนาดผลเล็กหรือไม่มีในคน — ในโจทย์ปัจจัยเสี่ยง ให้มองหา smoking ก่อนเสมอ แล้วจึงดูอาชีพ ยา และรังสี",
 summary=["Bladder cancer: ปัจจัยเสี่ยงอันดับหนึ่ง = cigarette smoking 2–6 เท่า · สาเหตุราว 50–65% ในชาย 20–30% ในหญิง",
  "กลไก: aromatic amines (4-aminobiphenyl) + PAH ขับทางปัสสาวะ แช่ urothelium",
  "เลิกบุหรี่: ความเสี่ยงลด ~40% ใน 1–4 ปี ~60% หลัง 25 ปี แต่ไม่เท่าคนไม่สูบ",
  "ระบาดวิทยาตามสไลด์: ชาย:หญิง 3–4:1 · peak อายุ 70–80 ปี",
  "ปัจจัยอื่นตามสไลด์: chemical dye/aromatic amines · phenacetin · pelvic irradiation · cyclophosphamide",
  "กาแฟ/ saccharin: ไม่สัมพันธ์ในคน · pioglitazone: สัญญาณอ่อน ไม่สม่ำเสมอ"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 54 วาง smoking 2–6 เท่าเป็นข้อแรกและพิมพ์สีแดง ตรงกับ EAU NMIBC/MIBC 2025 ที่ระบุ tobacco เป็นปัจจัยเสี่ยงสำคัญที่สุด (current smoker HR ~4) · สไลด์ไม่ได้กล่าวถึง saccharin หรือ pioglitazone ซึ่งปัจจุบันถือว่าไม่ใช่หรือเป็นปัจจัยเสี่ยงอ่อนมาก",
 mnemonic="<b>'Bladder = Butt (ก้นบุหรี่) ก่อนเสมอ'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025 — Epidemiology and aetiology; EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Tumors of the bladder",
 variants=["หญิงอายุ 65 ปีสูบบุหรี่ 30 pack-years หลัง TURBT ถามว่าทำอะไรลดการกลับเป็นซ้ำได้ด้วยตนเอง → เลิกบุหรี่",
  "ชายอายุ 60 ปีเลิกสูบบุหรี่มา 15 ปี มี microscopic hematuria → ยังถือว่ามีความเสี่ยงสูงกว่าคนไม่สูบ ต้องประเมินตาม risk stratification",
  "ชายอายุ 55 ปีไม่สูบบุหรี่ ใช้ยาแก้ปวด phenacetin ปริมาณมากนานหลายปี มี gross hematuria → นึกถึง urothelial carcinoma (โดยเฉพาะกรวยไต) และ analgesic nephropathy"])

mk(Q, 103, [54],
 stem="A 61-year-old woman, irradiated 12 years ago for cervical cancer and later given cyclophosphamide, has painless hematuria. Most likely malignancy?",
 opts=["Recurrent cervical carcinoma invading the bladder","Urothelial carcinoma of the bladder","Clear cell renal cell carcinoma","Therapy-related acute myeloid leukemia","Angiosarcoma of the bladder"],
 interp="หญิงเคยฉายแสงเชิงกรานรักษา CA cervix 12 ปีก่อน + ได้ cyclophosphamide ตอนนี้ painless hematuria → ถามมะเร็งที่น่าจะเป็นที่สุด ต้องรู้ว่าทั้งสองเป็นปัจจัยเสี่ยงของ bladder cancer",
 why="ทั้ง<b>pelvic irradiation</b>และ<b>cyclophosphamide</b>เป็นปัจจัยเสี่ยงของ<b>urothelial carcinoma ของกระเพาะปัสสาวะ</b> · การฉายแสงรักษามะเร็งนรีเวชหรือต่อมลูกหมากทำให้ DNA ของ urothelium เสียหาย เพิ่มความเสี่ยง <b>~2–4 เท่า</b> (EAU 2025) มักเกิดหลังฉาย<b>เกิน 5–10 ปี</b> และมักเป็น high-grade/ลุกลาม · cyclophosphamide ถูกเปลี่ยนเป็น<b>acrolein</b>ขับทางปัสสาวะ ทำให้ hemorrhagic cystitis ระยะสั้นและมะเร็งระยะยาว ความเสี่ยงขึ้นกับ<b>ขนาดยาสะสม</b> (ป้องกัน cystitis ด้วย mesna + ดื่มน้ำมาก) · ความเสี่ยงสองอย่างเสริมกัน และ hematuria หลังฉายแสงห้ามสรุปว่าเป็นแค่ radiation cystitis จนกว่าจะส่อง<b>cystoscopy + CT urography</b> · สไลด์หน้า 54 <b>\"Pelvic irradiation\"</b> ลายมือ <b>\"ใน Rx gynecologic malignancy, CA prostate\"</b> และ <b>\"Cyclophosphamide\"</b>",
 wrong={
  "A":"CA cervix กลับเป็นซ้ำลามเข้ากระเพาะได้ แต่ส่วนใหญ่ใน 2–3 ปีแรก มาด้วยเลือดออกทางช่องคลอด ปวดเชิงกราน หรือ fistula — 12 ปีเข้ากับมะเร็งใหม่มากกว่า · จะถูกถ้าหญิงอายุ 50 ปีหลังฉายแสงรักษา CA cervix 18 เดือน มีเลือดออกทางช่องคลอด ปวดเชิงกราน และปัสสาวะออกทางช่องคลอด",
  "C":"RCC ทำให้ painless hematuria ได้ แต่ไม่สัมพันธ์กับการฉายแสงเชิงกรานหรือ cyclophosphamide (ไตอยู่นอก field) · จะถูกถ้าชายอายุ 60 ปีสูบบุหรี่ อ้วน ความดันสูง มี hematuria ร่วมคลำก้อนที่สีข้าง และ CT พบ enhancing solid renal mass",
  "D":"t-AML สัมพันธ์กับ cyclophosphamide และรังสีจริง (มักเกิด 5–7 ปีหลังได้ยา) แต่มาด้วยซีด ติดเชื้อ จ้ำเลือด ไม่ใช่ hematuria เดี่ยว ๆ · จะถูกถ้าหญิงอายุ 55 ปีเคยได้ cyclophosphamide 6 ปีก่อน มีไข้ จ้ำเลือดทั่วตัว CBC พบ blasts และเกล็ดเลือดต่ำ",
  "E":"angiosarcoma ของกระเพาะปัสสาวะเป็นมะเร็งจากรังสีที่มีจริงแต่พบน้อยมาก เทียบกับ urothelial carcinoma ที่เพิ่ม 2–4 เท่าและพบบ่อยกว่ามาก · จะถูกถ้าหญิงหลังฉายแสงเชิงกรานมี hematuria แล้วชิ้นเนื้อจาก TURBT พบ atypical vascular channels ย้อม CD31/ERG บวก"},
 trap="เห็นประวัติ CA cervix แล้วคิดว่า 'กลับเป็นซ้ำ' — ระยะเวลา 12 ปี + hematuria ไม่เจ็บ + เคยได้ cyclophosphamide ชี้มะเร็งใหม่จาก urothelium · อย่าสรุปว่าเป็น radiation cystitis จนกว่าจะส่องกล้อง",
 summary=["Pelvic irradiation + cyclophosphamide → เสี่ยง urothelial carcinoma ของกระเพาะปัสสาวะ",
  "รังสี (gyn malignancy, CA prostate): RR ~2–4 · latency มัก &gt;5–10 ปี · มัก high-grade",
  "Cyclophosphamide → acrolein ในปัสสาวะ: hemorrhagic cystitis (ระยะสั้น) + bladder cancer (ระยะยาว ขึ้นกับขนาดยาสะสม) · ป้องกัน cystitis ด้วย mesna + hydration",
  "Hematuria หลังฉายแสง: ต้องส่อง cystoscopy + CT urography ห้ามโทษ radiation cystitis ไปก่อน",
  "มะเร็งเดิมกลับเป็นซ้ำส่วนใหญ่ใน 2–3 ปีแรก — ยิ่งห่างนานยิ่งนึกถึงมะเร็งใหม่",
  "รายการสไลด์: smoking · chemical dye · phenacetin · pelvic irradiation · cyclophosphamide"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 54 ระบุทั้ง pelvic irradiation (ลายมือขยายว่าจากการรักษา gynecologic malignancy และ CA prostate) และ cyclophosphamide ตรงกับ EAU NMIBC 2025 ที่ให้ RR 2–4 หลังฉายรังสีมะเร็งนรีเวช · radiation cystitis ก็ทำให้ hematuria ได้ จึงต้องส่องกล้องเสมอ",
 mnemonic="<b>'ฉาย (Ray) + ไซโคล (Cyclo) = กระเพาะปัสสาวะ (Bladder) ในอีกหลายปี'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025 — Epidemiology and aetiology; Campbell-Walsh-Wein Urology 13th ed. (2025) — Tumors of the bladder; NCCN Guidelines Bladder Cancer 2025",
 variants=["ชายอายุ 70 ปีเคยฉายแสงรักษา CA prostate 10 ปีก่อน มี gross hematuria → อย่าสรุปว่า radiation cystitis ต้องส่องกล้องหา bladder cancer",
  "เด็กได้ cyclophosphamide ขนาดสูงก่อนปลูกถ่ายไขกระดูก มีปัสสาวะเป็นเลือดสดในสัปดาห์แรก → hemorrhagic cystitis จาก acrolein (ป้องกันด้วย mesna + hydration)",
  "หญิงอายุ 45 ปีหลังฉายแสงรักษา CA cervix 9 เดือน มีปัสสาวะไหลทางช่องคลอดตลอดเวลา → vesicovaginal fistula จากรังสี/การกลับเป็นซ้ำ ต้องตัดชิ้นเนื้อขอบรู"])

save(Q, OUT)

mk(Q, 104, [54, 's9'],
 stem="A 58-year-old man who has never smoked presents with painless gross hematuria. For 25 years he worked in a rubber tyre factory and later in a plant producing aniline-based dyes, without respiratory or skin protection. Cystoscopy shows a papillary bladder tumour. Which group of occupational carcinogens is most strongly implicated?",
 opts=["Asbestos fibres","Benzene solvents","Aromatic amines","Vinyl chloride monomer","Crystalline silica dust"],
 interp="ชายไม่สูบบุหรี่ ทำงานโรงงานยางและสีย้อม aniline 25 ปี มี painless hematuria และ papillary tumor → ถามกลุ่มสารก่อมะเร็งจากอาชีพ ต้องรู้ว่าสารกลุ่มไหนขับทางปัสสาวะแล้วก่อ bladder cancer",
 why="<b>Aromatic amines</b> (2-naphthylamine, benzidine, 4-aminobiphenyl, o-toluidine) ใช้ในอุตสาหกรรม<b>สีย้อม (aniline dye) ยาง (antioxidant) สิ่งทอ สี หนัง และพิมพ์</b> · เข้าร่างกายทางหายใจ/ผิวหนัง ตับทำ <b>N-hydroxylation</b> แล้ว conjugate เป็น glucuronide ขับทางปัสสาวะ — ในปัสสาวะที่เป็นกรดหรือมี β-glucuronidase สารแตกตัวกลับเป็นรูปออกฤทธิ์จับ DNA ของ urothelium · คนที่เป็น <b>slow acetylator (NAT2)</b> กำจัดสารได้ช้าจึงเสี่ยงกว่า · ความเสี่ยงชัดเมื่อสัมผัส <b>≥10 ปี</b> และ <b>latency มักเกิน 30 ปี</b> (EAU 2025) จึงต้องซักประวัติอาชีพย้อนหลังทั้งชีวิต · นับเป็นโรคจากการทำงานที่ต้องรายงาน/ชดเชย · สไลด์หน้า 54 <b>\"Chemical dye, aromatic amines\"</b> และชีทหน้า 9 <b>\"antioxidant ที่ใช้ในอุตสาหกรรมยาง สารที่เป็น intermediate product ของสีพวก aniline dye\"</b>",
 wrong={
  "A":"asbestos ก่อ mesothelioma และมะเร็งปอด (เสริมกับบุหรี่) ไม่ได้ขับทางปัสสาวะและไม่สัมพันธ์กับ bladder cancer · จะถูกถ้าชายอายุ 65 ปีเคยทำงานรื้อฉนวนท่อในอู่ต่อเรือ มีหอบเหนื่อย น้ำในช่องเยื่อหุ้มปอดข้างเดียว และ pleural plaque",
  "B":"benzene มีในอุตสาหกรรมยางเช่นกัน (จึงเป็นตัวลวง) แต่พิษอยู่ที่ไขกระดูก ก่อ aplastic anemia และ AML ไม่ใช่ urothelium · จะถูกถ้าชายทำงานผสมตัวทำละลายในโรงงานยาง 15 ปี มีซีด ติดเชื้อบ่อย และ CBC พบ blasts ในเลือด",
  "D":"vinyl chloride ในอุตสาหกรรม PVC ก่อ hepatic angiosarcoma ไม่ใช่มะเร็งกระเพาะปัสสาวะ · จะถูกถ้าชายเคยทำความสะอาดถังปฏิกรณ์ในโรงงานผลิต PVC นานหลายปี มีตับโต ปวดท้องขวาบน และ CT พบก้อนในตับเลือดออก",
  "E":"silica ก่อ silicosis และมะเร็งปอด ไม่ขับทางปัสสาวะในรูปที่ก่อมะเร็ง urothelium · จะถูกถ้าชายทำงานพ่นทราย/ตัดหินแกรนิต 20 ปี มีเหนื่อยเรื้อรัง CXR พบ nodule เล็กกระจายที่ปอดส่วนบนและ eggshell calcification ของต่อมน้ำเหลือง"},
 trap="โรงงานยางทำให้นึกถึง benzene ซึ่งก่อ leukemia — ให้ถามว่าสารนั้น 'ขับทางปัสสาวะแล้วแช่ urothelium' หรือไม่: aromatic amines เป็นกลุ่มที่ทำเช่นนั้น · ไม่สูบบุหรี่ยิ่งชี้ว่าเหตุคืออาชีพ",
 summary=["Aromatic amines (2-naphthylamine, benzidine, 4-aminobiphenyl) = สารก่อ bladder cancer จากอาชีพที่สำคัญที่สุด",
  "อาชีพเสี่ยง: สีย้อม (aniline dye) · ยาง · สิ่งทอ · สี · หนัง · โรงพิมพ์ · อลูมิเนียม",
  "กลไก: ตับ N-hydroxylation → glucuronide ทางปัสสาวะ → ปลดปล่อยรูปออกฤทธิ์ใน bladder · slow acetylator (NAT2) เสี่ยงกว่า",
  "สัมผัส ≥10 ปี · latency มัก &gt;30 ปี → ซักอาชีพย้อนหลังทั้งชีวิต",
  "Benzene → AML · asbestos → mesothelioma · vinyl chloride → hepatic angiosarcoma · silica → silicosis/ ปอด",
  "บุหรี่ก็มี aromatic amines (4-aminobiphenyl) — กลไกเดียวกันกับอาชีพ"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 54 และชีทหน้า 9 ระบุ chemical dye/aromatic amines และอุตสาหกรรมยาง/aniline dye ตรงกับ EAU 2025 ที่ให้ latency เกิน 30 ปี · ชีทกล่าวถึง nitrate→nitrosamine และสีผสมอาหารราคาถูกซึ่งหลักฐานในคนอ่อนกว่ามาก ส่วนชีทเขียนชาย:หญิง 2 เท่า ต่างจากสไลด์ 3–4:1 (ยึดสไลด์)",
 mnemonic="<b>'สีย้อม ยาง สิ่งทอ = Amines → ไต→ปัสสาวะ→Bladder'</b>",
 guide="EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025 — Epidemiology and aetiology; IARC Monographs Vol. 99 (2010) and Vol. 100F (2012) — Aromatic amines; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ช่างพิมพ์/ช่างทำผมอาชีพหลายสิบปี มี painless gross hematuria → ซักประวัติสัมผัส aromatic amines และส่องกล้องหา bladder cancer",
  "คนงานโรงงานสีย้อม benzidine ที่เป็น slow acetylator (NAT2) → ความเสี่ยง bladder cancer สูงกว่าเพื่อนร่วมงาน fast acetylator",
  "คนงานโรงงานยางมีซีด เกล็ดเลือดต่ำ และ blasts → benzene-related AML ไม่ใช่ผลของ aromatic amines",
  "คนงานเคยสัมผัส 2-naphthylamine เลิกงานมา 25 ปี ไม่มีอาการ → ความเสี่ยงยังคงอยู่เพราะ latency ยาว ต้องรีบประเมินเมื่อมี hematuria"])

mk(Q, 105, [55, 's9'],
 stem="A 54-year-old man with T6 paraplegia for 22 years has managed his bladder with a chronic indwelling urethral catheter and has had recurrent urinary tract infections and bladder stones. He now has new gross hematuria and a foul-smelling discharge around the catheter; CT shows an irregular mass in the bladder wall. Which histologic type is most characteristically associated with his predisposing condition?",
 opts=["Squamous cell carcinoma","Urothelial carcinoma","Primary adenocarcinoma","Small cell neuroendocrine carcinoma","Leiomyosarcoma"],
 interp="paraplegic คาสายสวน 22 ปี ติดเชื้อซ้ำ มีนิ่ว ตอนนี้ hematuria + ก้อนผนังกระเพาะ → ถามชนิดเนื้อเยื่อที่สัมพันธ์เฉพาะกับภาวะระคายเรื้อรัง ต้องรู้เส้นทาง chronic irritation → squamous metaplasia → SCC",
 why="การ<b>ระคายเคืองเรื้อรัง</b>จาก<b>สายสวนคาเรื้อรัง นิ่วในกระเพาะปัสสาวะ ติดเชื้อซ้ำ</b> หรือ <b>Schistosoma haematobium</b> ทำให้ urothelium เปลี่ยนเป็น<b>keratinizing squamous metaplasia → dysplasia → squamous cell carcinoma</b> · ในผู้ป่วยไขสันหลังบาดเจ็บที่คาสายนาน (โดยเฉพาะ <b>&gt;10 ปี</b>) ความเสี่ยงมะเร็งกระเพาะปัสสาวะสูงขึ้นและสัดส่วน SCC สูงกว่าประชากรทั่วไปมาก · อาการมักถูกกลบด้วย UTI/ hematuria จากสายสวน จึงมาเมื่อ<b>ลุกลามแล้ว</b> พยากรณ์โรคแย่ · SCC ตอบสนองต่อเคมีบำบัด/รังสีไม่ดีเท่า UC → การรักษาหลักคือ<b>radical cystectomy</b> · hematuria ใหม่หรือเปลี่ยนรูปแบบในผู้คาสายต้องส่องกล้อง + ตัดชิ้นเนื้อ · สไลด์หน้า 55 <b>\"Squamous cell carcinoma 5%\"</b> <b>\"Vesical stone, chronic indwelling catheter\"</b> และชีทหน้า 9 <b>\"squamous cell carcinoma เกิดร่วมกับนิ่วในกระเพาะปัสสาวะ\"</b>",
 wrong={
  "B":"urothelial carcinoma เป็นชนิดที่พบบ่อยที่สุดโดยรวม (&gt;90%) และพบในผู้คาสายได้ด้วย แต่ไม่ใช่ชนิดที่ผูกกับการระคายเรื้อรังโดยเฉพาะ · จะถูกถ้าชายอายุ 68 ปีสูบบุหรี่ 40 pack-years ไม่มีสายสวน มี painless gross hematuria และพบ papillary tumor ที่ผนังข้าง",
  "C":"primary adenocarcinoma สัมพันธ์กับ urachal remnant ที่ dome, bladder exstrophy และ cystitis glandularis — ไม่ใช่ squamous metaplasia จากสายสวน · จะถูกถ้าชายอายุ 25 ปีที่เกิดมาเป็น bladder exstrophy เคยผ่าตัดปิดกระเพาะปัสสาวะในวัยเด็ก แล้วมี hematuria และก้อนในกระเพาะ",
  "D":"small cell carcinoma ของกระเพาะปัสสาวะพบน้อย (&lt;1%) ดุมาก มักมีบางส่วนปน UC และสัมพันธ์กับบุหรี่ ไม่ใช่สายสวน · จะถูกถ้าชายสูบบุหรี่มี hematuria ก้อนใหญ่ และชิ้นเนื้อเป็นเซลล์เล็ก nuclear molding ย้อม synaptophysin บวก",
  "E":"leiomyosarcoma เป็น sarcoma ที่พบบ่อยที่สุดของกระเพาะปัสสาวะในผู้ใหญ่ แต่พบน้อยมาก และสัมพันธ์กับ cyclophosphamide หรือรังสี ไม่ใช่สายสวน · จะถูกถ้าผู้ใหญ่ที่เคยได้ cyclophosphamide มีก้อนเนื้อใหญ่ในผนังกระเพาะ ชิ้นเนื้อเป็น spindle cells ย้อม desmin/SMA บวก"},
 trap="เลือก urothelial เพราะ 'พบบ่อยที่สุด' — แต่คำถามถามชนิดที่สัมพันธ์กับภาวะเฉพาะ: ระคายเรื้อรัง (สายสวน นิ่ว Schistosoma) = squamous · urachus/exstrophy = adenocarcinoma",
 summary=["ระคายเรื้อรัง (chronic indwelling catheter · vesical stone · recurrent UTI · Schistosoma) → squamous metaplasia → SCC",
  "สัดส่วนชนิด (สไลด์): UC &gt;90% · SCC 5% · adenocarcinoma + อื่น ๆ &lt;2%",
  "SCI คาสายนาน (&gt;10 ปี): เสี่ยงมะเร็งเพิ่ม สัดส่วน SCC สูง มักมาเมื่อลุกลาม",
  "SCC: พยากรณ์โรคไม่ดี · ตอบสนองเคมี/รังสีน้อย → radical cystectomy เป็นหลัก",
  "Hematuria ใหม่ในผู้คาสาย → cystoscopy + biopsy อย่าโทษสายสวนอย่างเดียว",
  "Adenocarcinoma: urachus (dome) · exstrophy · cystitis glandularis"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 55 ผูก SCC กับ chronic inflammation, Schistosoma, vesical stone และ chronic indwelling catheter ตรงกับ EAU MIBC 2025 และ Campbell-Walsh-Wein 13e · ส่วนการส่องกล้องคัดกรองประจำปีในผู้คาสายระยะยาวยังมีหลักฐานจำกัด (EAU Neuro-Urology 2025) แต่ hematuria ใหม่ต้องตรวจทุกราย",
 mnemonic="<b>'สาย-นิ่ว-หนอน (Schisto) = Squamous'</b>",
 guide="EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025 — Histological variants; EAU Guidelines on Neuro-Urology 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Tumors of the bladder",
 variants=["ชายอายุ 45 ปีชาวอียิปต์เคยเป็น schistosomiasis มี hematuria และกระเพาะปัสสาวะผนังหนามี calcification → SCC สัมพันธ์ Schistosoma haematobium",
  "ผู้ป่วย SCI ใช้ clean intermittent catheterization แทนการคาสาย → ลดการติดเชื้อและนิ่ว จึงลดปัจจัยระคายเรื้อรังที่นำไปสู่ SCC",
  "ผู้ป่วยนิ่วในกระเพาะปัสสาวะก้อนใหญ่ไม่ได้รักษาหลายปี มี hematuria แม้เอานิ่วออกแล้ว → ส่องกล้อง biopsy ผนังกระเพาะหา squamous metaplasia/ SCC"])

save(Q, OUT)

mk(Q, 106, [55, 's9'],
 stem="A 46-year-old man has intermittent gross hematuria and has noticed strands of mucus in his urine. Cystoscopy shows a sessile mass at the bladder dome with normal-appearing mucosa elsewhere. CT shows a midline mass with stippled calcification extending from the dome along the anterior abdominal wall toward the umbilicus. Colonoscopy is normal. What is the most likely diagnosis?",
 opts=["Urothelial carcinoma","Squamous cell carcinoma","Urachal adenocarcinoma","Embryonal rhabdomyosarcoma","Metastatic colorectal adenocarcinoma"],
 interp="ชายวัยกลางคน hematuria + mucus ในปัสสาวะ ก้อนที่ dome แนวกลาง ลามตามผนังหน้าท้องไปสะดือ มี calcification · colonoscopy ปกติ → ถามวินิจฉัย ต้องรู้ตำแหน่งของ urachal remnant",
 why="Urachus คือท่อ allantois เดิมที่เชื่อม<b>dome ของกระเพาะปัสสาวะกับสะดือ</b> ฝ่อเป็น median umbilical ligament · เศษเยื่อบุที่เหลือเกิด<b>urachal adenocarcinoma</b> (ส่วนใหญ่ <b>mucinous/enteric type</b>) · ลักษณะเด่น: อายุน้อยกว่า UC ทั่วไป (40–60 ปี) ก้อนอยู่<b>แนวกลางที่ dome/ผนังหน้า</b> มี<b>calcification</b> บ่อยบน CT ปัสสาวะมี<b>mucus (mucusuria)</b> และอาจมี CEA/CA19-9 สูง · ต้องแยก<b>มะเร็งลำไส้ใหญ่ลามมา</b> (histology เหมือนกัน) ด้วย colonoscopy · รักษาด้วย<b>partial cystectomy แบบ en bloc เอา urachal ligament + สะดือ (umbilectomy)</b> ± pelvic lymphadenectomy · primary adenocarcinoma ทั้งหมดพบ &lt;2% · สไลด์หน้า 55 <b>\"Adenocarcinoma + others &lt; 2%\"</b> และชีทหน้า 9 <b>\"adenocarcinoma เป็นมะเร็งที่อาจเกิดจาก remnant ของ urachus ซึ่งมักจะพบที่บริเวณ dome ของกระเพาะปัสสาวะ\"</b>",
 wrong={
  "A":"UC พบบ่อยที่สุด (&gt;90%) และเกิดที่ dome ได้ แต่เป็นก้อนในเยื่อบุ (papillary/solid) ไม่ลามเป็นแนวกลางนอกกระเพาะไปสะดือ ไม่มี mucusuria · จะถูกถ้าชายอายุ 70 ปีสูบบุหรี่ มี painless gross hematuria และส่องกล้องพบ papillary tumor หลายก้อนที่ผนังข้างและ trigone",
  "B":"SCC สัมพันธ์กับระคายเรื้อรัง (สายสวน นิ่ว Schistosoma) และมักอยู่ผนังข้าง/trigone ไม่ใช่ urachus และไม่มี mucus · จะถูกถ้าชายอายุ 55 ปีเป็นอัมพาตคาสายสวนมา 20 ปี มีนิ่วซ้ำ และชิ้นเนื้อพบ keratin pearls",
  "D":"embryonal rhabdomyosarcoma ของกระเพาะปัสสาวะ/ต่อมลูกหมากพบในเด็ก (ชีทเขียน 'พบในเด็ก') มักเป็น botryoid ก้อนคล้ายพวงองุ่นที่ trigone ไม่ใช่ผู้ใหญ่ 46 ปี · จะถูกถ้าเด็กชายอายุ 3 ปีมีปัสสาวะไม่ออก hematuria และส่องกล้องพบก้อนคล้ายพวงองุ่นที่ bladder base",
  "E":"มะเร็งลำไส้ใหญ่ลามเข้ากระเพาะให้ histology เหมือน urachal ได้ (ชีทกล่าวถึง) แต่มักลามจาก sigmoid เข้าผนังหลัง มี pneumaturia และ colonoscopy ผิดปกติ · จะถูกถ้าชายอายุ 65 ปีมีปัสสาวะมีลม (pneumaturia) และ colonoscopy พบก้อนที่ sigmoid ติดกระเพาะปัสสาวะ"},
 trap="เลือก urothelial เพราะ 'พบบ่อยที่สุด' — แต่ตำแหน่ง dome แนวกลางลามไปสะดือ + mucus + calcification คือรอยของ urachus · และต้อง colonoscopy ก่อนสรุปว่าเป็น primary",
 summary=["ก้อนที่ dome แนวกลาง ลามตามผนังหน้าท้องไปสะดือ + mucusuria + calcification = urachal adenocarcinoma",
  "Urachus = allantois เดิม dome → สะดือ · ฝ่อเป็น median umbilical ligament",
  "ชนิดตามสไลด์: UC &gt;90% · SCC 5% · adenocarcinoma + อื่น ๆ &lt;2%",
  "แยกจาก colorectal adenocarcinoma ลามมาด้วย colonoscopy (histology คล้ายกัน)",
  "รักษา: partial cystectomy en bloc + urachal ligament + umbilectomy ± pelvic LND",
  "Adenocarcinoma ที่ไม่ใช่ urachus: bladder exstrophy · cystitis glandularis"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 9 ระบุ adenocarcinoma จาก urachal remnant ที่ dome และกล่าวถึง adenocarcinoma ทุติยภูมิจากลำไส้ สอดคล้องกับ Campbell-Walsh-Wein 13e และ EAU MIBC 2025 (variant histology) · ชีทใช้ staging แบบ Jewett เก่า ปัจจุบันใช้ TNM และสำหรับ urachal ใช้ Sheldon/Mayo staging",
 mnemonic="<b>'Dome + Mucus + สะดือ = Urachus (Adeno)'</b>",
 guide="Campbell-Walsh-Wein Urology 13th ed. (2025) — Tumors of the bladder: nonurothelial tumors; EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025 — Variant histologies; NCCN Guidelines Bladder Cancer 2025 — Non-urothelial carcinoma of the bladder",
 variants=["ชายอายุ 30 ปีมีของเหลวไหลซึมจากสะดือเป็นปัสสาวะตลอด → patent urachus (โรคไม่ร้ายแรงของ urachal remnant) ตัด urachus ออกทั้งเส้น",
  "ผู้ป่วย urachal adenocarcinoma ทำ TURBT อย่างเดียวแล้วกลับเป็นที่สะดือ → เพราะไม่ได้ตัด urachal ligament + umbilicus en bloc",
  "ชิ้นเนื้อจากกระเพาะเป็น enteric adenocarcinoma ก้อนอยู่ผนังหลัง → ทำ colonoscopy หา colorectal primary ก่อนสรุปว่าเป็น primary bladder"])

mk(Q, 107, [56],
 stem="A 68-year-old man has had three days of painless gross hematuria with clots. What is the most likely diagnosis?",
 opts=["Obstructing ureteric calculus","Urothelial carcinoma of the bladder","Benign prostatic hyperplasia","Acute hemorrhagic bacterial cystitis","Clear cell renal cell carcinoma"],
 interp="ชาย 68 ปี ปัสสาวะเป็นเลือดสดมีลิ่มเลือดโดยไม่เจ็บ → ถามวินิจฉัยที่ต้องคิดก่อน ต้องใช้หลัก painless gross hematuria ในผู้สูงอายุ = มะเร็งกระเพาะปัสสาวะจนกว่าจะพิสูจน์ว่าไม่ใช่",
 why="<b>Painless gross hematuria</b> เป็นอาการนำของ bladder cancer <b>~85%</b> · ก้อน papillary มีเส้นเลือดเปราะ เลือดออกเป็นพัก ๆ แล้วหยุดเอง ทำให้ผู้ป่วยชะล่าใจ — การที่หยุดไปเองไม่ได้ตัดมะเร็ง · ในผู้ใหญ่ที่มี gross hematuria โอกาสพบมะเร็งทางเดินปัสสาวะสูง (ราว 10–20%) และสูงขึ้นตามอายุ เพศชาย บุหรี่ · มะเร็งกระเพาะปัสสาวะพบบ่อยกว่ามะเร็งไตและ UTUC หลายเท่า จึงเป็นคำตอบที่น่าจะเป็นที่สุด · ลิ่มเลือดก้อนไม่เป็นรูปร่างชวนนึกถึงเลือดจากกระเพาะ ส่วนลิ่มยาวเป็นเส้น (worm-like) ชวนนึกถึงทางเดินส่วนบน · AUA 2025 ให้ gross hematuria ทุกรายได้<b>cystoscopy + multiphasic CT urography</b> ± urine cytology · สไลด์หน้า 56 <b>\"Painless hematuria 85%\"</b>",
 wrong={
  "A":"นิ่วอุดท่อไตทำให้ hematuria ได้ แต่มาด้วย<b>ปวดบิดเอว (renal colic)</b> ร้าวลงขาหนีบ คลื่นไส้ ไม่ใช่ painless · จะถูกถ้าชายอายุ 40 ปีปวดบิดสีข้างซ้ายร้าวลงขาหนีบทันที ตัวบิดไปมา มี microscopic hematuria และ NCCT พบนิ่ว 5 มม. ที่ UVJ",
  "C":"BPH ทำให้เลือดออกจาก prostatic varices ได้ และพบบ่อยในชายวัยนี้ แต่เป็น<b>การวินิจฉัยหลังตัดมะเร็งแล้วเท่านั้น</b> · จะถูกถ้าชายอายุ 70 ปีมี LUTS มี hematuria ซ้ำ ตรวจ CT urography และ cytology ปกติ และ cystoscopy เห็นเพียงต่อมลูกหมากโตมีเส้นเลือดโป่งเลือดซึม",
  "D":"hemorrhagic cystitis ทำให้เลือดสดมีลิ่มได้ แต่มี<b>แสบขัด ปวดท้องน้อย ปัสสาวะบ่อย</b> และ UA พบ pyuria/bacteriuria · พบบ่อยในหญิงวัยเจริญพันธุ์ · จะถูกถ้าหญิงอายุ 25 ปีปัสสาวะแสบขัดบ่อยปวดหัวหน่าว 1 วัน มีเลือดสดปน UA พบ WBC มากและ nitrite บวก",
  "E":"RCC ทำให้ painless total hematuria ได้ แต่พบน้อยกว่า bladder cancer มากในผู้มี gross hematuria และมักพบโดยบังเอิญจาก imaging · จะถูกถ้าชายอายุ 60 ปีมี hematuria ลิ่มยาวเป็นเส้น ปวดสีข้าง คลำก้อนที่ท้อง และ CT พบ enhancing renal mass 8 cm"},
 trap="เลือก BPH เพราะพบบ่อยในชายสูงอายุ หรือ RCC เพราะ painless — หลักคือ painless gross hematuria ในผู้สูงอายุ = bladder cancer ก่อน แล้วค่อยวินิจฉัยโรคไม่ร้ายแรงเมื่อตรวจครบ",
 summary=["Painless gross hematuria ผู้สูงอายุ = bladder cancer จนกว่าจะพิสูจน์ว่าไม่ใช่ (สไลด์: 85%)",
  "เลือดออกเป็นพักแล้วหยุดเอง ไม่ตัดมะเร็ง",
  "Gross hematuria → cystoscopy + multiphasic CT urography ± cytology (AUA 2025)",
  "ลิ่มเลือด: ก้อนไม่เป็นรูป → กระเพาะ · เป็นเส้น worm-like → ไต/ท่อไต",
  "มีปวด: colic → นิ่ว · แสบขัด + pyuria → cystitis",
  "BPH/ prostatic bleeding = วินิจฉัยหลังตัดมะเร็งแล้ว",
  "อาการอื่นในสไลด์: irritative · ขาบวม · pelvic mass · azotemia · metastasis"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 56 วาง painless hematuria 85% เป็นอาการเด่น ตรงกับ AUA/SUFU 2025 ที่ถือว่า gross hematuria มีความเสี่ยงมะเร็งสูงพอให้ส่อง cystoscopy และทำ CT urography ทุกราย · ตัวเลข 85% เป็นสัดส่วนของผู้ป่วยมะเร็งที่มาด้วย hematuria ไม่ใช่โอกาสเป็นมะเร็งเมื่อมี hematuria",
 mnemonic="<b>'ไม่เจ็บ แต่แดง = Bladder จนกว่าจะส่องกล้อง'</b>",
 guide="AUA/SUFU Microhematuria Guideline (2020, amended 2025); EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025 — Diagnosis; Campbell-Walsh-Wein Urology 13th ed. (2025) — Evaluation of hematuria",
 variants=["หญิงอายุ 65 ปีมี gross hematuria ครั้งเดียวหายเอง UA ปกติในวันนัด → ยังต้อง cystoscopy + CT urography เพราะเลือดหยุดเองไม่ตัดมะเร็ง",
  "ชายกิน warfarin INR 2.5 มี gross hematuria → ยังต้องตรวจหาสาเหตุ เพราะยาต้านการแข็งตัวไม่ใช่คำอธิบายเพียงพอ",
  "ชายมีลิ่มเลือดยาวเป็นเส้นปนปัสสาวะ ปวดสีข้างเล็กน้อย → นึกถึงเลือดจากทางเดินส่วนบน (UTUC/ RCC) ทำ CT urography",
  "ชายมีลิ่มเลือดอุดจนปัสสาวะไม่ออก (clot retention) → ใส่สายสวน 3 ทางล้างลิ่มเลือดก่อน แล้วจึงส่องกล้องหาสาเหตุ"])

save(Q, OUT)

mk(Q, 108, [56, 's10'],
 stem="A 63-year-old man with a 40-pack-year smoking history has had urinary frequency, urgency and dysuria for four months despite three courses of antibiotics. Repeated urinalyses show 10 to 20 red cells per high-power field without pyuria, and urine cultures, including three early-morning acid-fast bacilli cultures, are negative. The prostate is small and non-tender, and ultrasonography shows no bladder mass and minimal post-void residual. What is the most likely diagnosis?",
 opts=["Chronic bacterial prostatitis","Bladder pain syndrome","Idiopathic overactive bladder with detrusor overactivity","Genitourinary tuberculosis","Carcinoma in situ of the bladder"],
 interp="ชายสูบบุหรี่หนัก มีอาการระคายกระเพาะเรื้อรัง ยาฆ่าเชื้อไม่ช่วย ปัสสาวะมีเลือดแต่เพาะเชื้อ/AFB ลบ US ไม่เห็นก้อน → ถามวินิจฉัย ต้องรู้ว่า CIS ให้อาการเหมือน cystitis และมองไม่เห็นด้วย US",
 why="<b>Carcinoma in situ (CIS)</b> เป็น high-grade urothelial carcinoma แบบ<b>แบนราบ</b> อยู่ในเยื่อบุ ไม่เป็นก้อน จึง<b>มองไม่เห็นด้วย US/CT</b> และในกล้องอาจเห็นเพียงผื่นแดงกำมะหยี่หรือดูปกติ · ทำให้เกิด<b>irritative LUTS (frequency, urgency, dysuria)</b> คล้าย cystitis แต่<b>เพาะเชื้อไม่ขึ้น</b> ยาฆ่าเชื้อไม่ช่วย มักมี microscopic hematuria → ในผู้สูงอายุสูบบุหรี่ที่มีอาการแบบนี้ต้องคิดถึง CIS · ตรวจด้วย<b>urine cytology</b> (ไวสูงใน high-grade/CIS) + <b>cystoscopy ตัดชิ้นเนื้อจุดแดงและ mapping biopsies</b> · ถ้าไม่รักษา CIS ลุกลามเป็น muscle-invasive ได้ราวครึ่งหนึ่ง → <b>intravesical BCG induction + maintenance</b> · สไลด์หน้า 56 <b>\"Symptom of bladder irritability : frequency, urgency and dysuria\"</b> และชีทหน้า 10 <b>\"เป็นมะเร็งชนิด CIS เช่นมีอาการถ่ายปัสสาวะบ่อยมากคล้ายกระเพาะปัสสาวะอักเสบ\"</b>",
 wrong={
  "A":"chronic bacterial prostatitis ให้ LUTS ปวดฝีเย็บ และ<b>ติดเชื้อซ้ำเชื้อเดิม</b> — เพาะเชื้อต้องขึ้น ซึ่งในโจทย์ลบซ้ำ · จะถูกถ้าชายอายุ 45 ปีมี E. coli UTI ซ้ำ 3 ครั้งในปีเดียว ปวดฝีเย็บ และ Meares-Stamey test พบเชื้อเดิมในตัวอย่างหลังนวดต่อมลูกหมาก",
  "B":"bladder pain syndrome คือปวดสัมพันธ์กับการกลั้น พบในหญิงมากกว่า และเป็น<b>การวินิจฉัยหลังตัด CIS และสาเหตุอื่นแล้ว</b> · จะถูกถ้าหญิงอายุ 40 ปีไม่สูบบุหรี่ ปวดหัวหน่าวเวลากลั้นเกิน 6 เดือน cytology และ cystoscopy พร้อมชิ้นเนื้อไม่พบมะเร็ง",
  "C":"OAB คือ urgency ± urge incontinence โดย<b>ไม่มี</b>พยาธิสภาพอื่น — dysuria และ hematuria เป็น red flag ที่ต้องหาสาเหตุก่อน · จะถูกถ้าหญิงอายุ 55 ปีมี urgency ปัสสาวะราด กลางคืนตื่น 3 ครั้ง ไม่แสบขัด UA ปกติ และ urodynamics พบ detrusor overactivity",
  "D":"GU tuberculosis ให้ irritative LUTS ที่เพาะเชื้อธรรมดาไม่ขึ้น (สำคัญในไทย) แต่มี<b>sterile pyuria</b> และ AFB culture บวก กระเพาะหดเล็ก — ในโจทย์ไม่มี pyuria และ AFB ลบ · จะถูกถ้าชายอายุ 35 ปีมีปัสสาวะบ่อยมาก sterile pyuria ซ้ำ ๆ ไตข้างหนึ่งมีหินปูน และ urine AFB culture ขึ้น"},
 trap="เห็น frequency/urgency/dysuria แล้วตามไปทาง infection หรือ OAB — ตัวแยกคือ: เพาะเชื้อลบ + ยาไม่ช่วย + hematuria + ผู้สูบบุหรี่สูงอายุ = ต้องคิด CIS และ US ปกติไม่ตัด CIS",
 summary=["Irritative LUTS + sterile urine + hematuria + ไม่ตอบสนองยาฆ่าเชื้อ ในผู้สูบบุหรี่สูงอายุ → bladder CIS",
  "CIS = high-grade แบนราบ · US/CT มองไม่เห็น · กล้องเห็นผื่นแดงกำมะหยี่หรือปกติ",
  "ตรวจ: urine cytology (ไวสูงใน high-grade/CIS) + cystoscopy + biopsy จุดแดง/ mapping ± blue-light",
  "ไม่รักษา: ลุกลามเป็น MIBC ได้ราวครึ่งหนึ่ง → intravesical BCG induction + maintenance",
  "BCG-unresponsive CIS → radical cystectomy (หรือทางเลือกใหม่ในผู้ไม่ผ่าตัด)",
  "OAB/ bladder pain syndrome = วินิจฉัยหลังตัด CIS แล้ว · GU TB = sterile pyuria + AFB"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจปานกลาง-สูง — สไลด์หน้า 56 และชีทหน้า 10 ระบุ irritative symptoms จาก CIS ชัดเจน ตรงกับ EAU NMIBC 2025 · ชีทจัด CIS เป็น 'Stage O' ตาม Jewett (ปัจจุบัน TNM = Tis) และว่า 'อาจต้องรักษาอย่าง radical' — ปัจจุบันเริ่มด้วย BCG ส่วน cystectomy สงวนไว้ใน BCG-unresponsive",
 mnemonic="<b>'Cystitis ที่ไม่มีเชื้อ ในคนสูบบุหรี่ = CIS จนกว่าจะพิสูจน์ว่าไม่ใช่'</b>",
 guide="EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025 — Carcinoma in situ, diagnosis and BCG; AUA/SUO Guideline on Non-muscle-invasive Bladder Cancer (2020, amended 2024); Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ผู้ป่วย urine cytology พบ high-grade urothelial cells แต่ cystoscopy ปกติ → mapping biopsies + ตรวจ prostatic urethra + CT urography/ ureteroscopy หา CIS หรือ UTUC",
  "ผู้ป่วย CIS ได้ BCG induction ครบ 6 สัปดาห์ biopsy ที่ 3 เดือนหายดี → ให้ BCG maintenance ต่อ 1–3 ปี",
  "ผู้ป่วย CIS ยังมีโรคหลัง BCG induction + maintenance ที่เพียงพอ → BCG-unresponsive พิจารณา radical cystectomy"])

mk(Q, 109, [56, 's10'],
 stem="A 71-year-old man with muscle-invasive urothelial carcinoma involving the bladder trigone declined treatment two months ago. He now has fatigue, bilateral leg swelling and a serum creatinine of 3.4 mg/dL, up from 1.0. A urethral catheter drains small volumes of clear urine, and ultrasonography shows an empty bladder with bilateral hydronephrosis and ureters dilated down to the bladder wall. CT shows enlarged bilateral external iliac lymph nodes. Serum albumin is 3.8 g/dL and urine protein is trace. What is the most likely mechanism of his azotemia?",
 opts=["Tumour obstruction of both ureteral orifices","Bladder outlet obstruction from clot retention","Prerenal hypoperfusion from chronic blood loss","Bilateral renal parenchymal metastases","Paraneoplastic membranous nephropathy"],
 interp="bladder CA ลุกลามที่ trigone · Cr ขึ้น · hydronephrosis 2 ข้างท่อไตโป่งถึงผนังกระเพาะ · สายสวนระบายได้ · ขาบวม + iliac nodes → ถามกลไก azotemia ต้องแยก post-renal ระดับ ureteral orifice",
 why="ก้อนที่<b>trigone</b>ลุกลามเข้ากล้ามเนื้อจะ<b>อุดรูเปิดท่อไตทั้ง 2 ข้าง (ureteral orifices)</b> → hydroureteronephrosis 2 ข้าง → <b>post-renal azotemia/uremia</b> · ท่อไตที่โป่งลงไปถึงผนังกระเพาะ บอกว่าจุดอุดอยู่ที่ UVJ ไม่ใช่ที่ pelvic brim · สายสวนระบายได้และกระเพาะว่าง ตัด bladder outlet obstruction · hydronephrosis ใน bladder cancer เป็นตัวบ่ง<b>muscle invasion และพยากรณ์โรคไม่ดี</b> · จัดการ: แก้การอุดก่อนด้วย<b>percutaneous nephrostomy</b> (ใส่ stent ย้อนผ่านก้อนที่ trigone มักยาก) ไตที่ฟื้นตัวช่วยให้ได้ cisplatin (เกณฑ์ GFR ≥60) · <b>ขาบวม 2 ข้าง</b>มาจาก pelvic/iliac nodes อุดทางเดินน้ำเหลืองและกดหลอดเลือดดำ — ต้องแยก DVT ด้วย Doppler · สไลด์หน้า 56 <b>\"Lower extremities edema\"</b> <b>\"Azotemia\"</b> และชีทหน้า 10 <b>\"ผู้ป่วยอาจมี uraemia เพราะมะเร็งอุดท่อไตทั้ง 2 ข้าง\"</b>",
 wrong={
  "B":"clot retention ทำให้ hydronephrosis 2 ข้างได้ แต่กระเพาะจะ<b>โป่งเต็มลิ่มเลือด</b> ปวดหน่วงท้องน้อย และสายสวนอุดตัน — ในโจทย์สายสวนระบายดีและกระเพาะว่าง · จะถูกถ้าชายมี gross hematuria มาก ปวดท้องน้อย คลำได้กระเพาะโป่ง US พบลิ่มเลือดเต็มกระเพาะ และ Cr ดีขึ้นหลังล้างลิ่มเลือด",
  "C":"เลือดออกเรื้อรังทำให้ซีด แต่ไม่ทำให้ hydronephrosis และ prerenal จะมีความดันต่ำ ชีพจรเร็ว BUN:Cr &gt;20 FENa &lt;1% · จะถูกถ้าชายมี hematuria มากจนความดันต่ำ Hb ลดฮวบ US ไตปกติไม่มี hydronephrosis และ Cr กลับปกติหลังให้เลือดและสารน้ำ",
  "D":"มะเร็งกระจายเข้าเนื้อไตทั้งสองข้างพบน้อยมาก และไม่ทำให้ท่อไตโป่งลงถึงผนังกระเพาะ · urothelial carcinoma กระจายไปต่อมน้ำเหลือง ปอด กระดูก ตับเป็นหลัก · จะถูกถ้าผู้ป่วย lymphoma มีไตโตทั้งสองข้างจาก infiltration ไม่มี hydronephrosis และ Cr ขึ้น",
  "E":"membranous nephropathy จากมะเร็งให้ nephrotic syndrome — โปรตีนในปัสสาวะ &gt;3.5 g/วัน albumin ต่ำ บวมทั้งตัว — อธิบายขาบวมได้แต่โจทย์ albumin ปกติ protein trace และมี hydronephrosis · จะถูกถ้าผู้ป่วยมะเร็งปอดมีบวมทั้งตัว albumin 2.0 g/dL urine protein 6 g/วัน และ PLA2R ลบ"},
 trap="เห็นขาบวม + Cr สูง แล้วคิด nephrotic หรือไตวายจาก metastasis — ให้ดู US: hydronephrosis 2 ข้าง + ท่อไตโป่งถึงผนังกระเพาะ + กระเพาะว่าง = อุดที่ ureteral orifices จากก้อน",
 summary=["Bladder CA + azotemia + hydronephrosis 2 ข้าง → ก้อน (มัก trigone) อุด ureteral orifices = post-renal",
  "กระเพาะว่าง + สายสวนระบายดี = ไม่ใช่ outlet obstruction · ท่อไตโป่งถึงผนัง = อุดที่ UVJ",
  "Hydronephrosis ใน bladder CA = บ่ง muscle invasion · พยากรณ์ไม่ดี",
  "แก้: percutaneous nephrostomy (stent ผ่าน trigone มักยาก) → ไตฟื้นช่วยให้ได้ cisplatin (GFR ≥60)",
  "ขาบวม: pelvic/iliac nodes อุดน้ำเหลือง/กดหลอดเลือดดำ · แยก DVT ด้วย Doppler",
  "อาการตามสไลด์: painless hematuria 85% · irritative · leg edema · pelvic mass · azotemia · metastasis"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ชีทหน้า 10 ระบุ uraemia จากการอุดท่อไตทั้ง 2 ข้าง และสไลด์หน้า 56 มีทั้ง lower extremities edema และ azotemia · EAU MIBC 2025 ถือ hydronephrosis เป็นตัวบ่ง locally advanced disease และการแก้การอุดก่อนช่วยให้ได้ cisplatin-based neoadjuvant chemotherapy",
 mnemonic="<b>'Trigone ตัน → ไตตัน 2 ข้าง' · 'Nodes ตัน → ขาบวม'</b>",
 guide="EAU Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2025 — Diagnostic evaluation and prognostic factors; NCCN Guidelines Bladder Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=["ผู้ป่วย bladder CA มี hydronephrosis ข้างเดียว Cr ปกติ → บ่ง muscle invasion ข้างนั้น ทำ staging ครบก่อนวางแผน radical cystectomy",
  "ผู้ป่วย MIBC ไตวายจากการอุด 2 ข้าง ใส่ nephrostomy แล้ว GFR กลับเป็น 65 → พิจารณา cisplatin-based neoadjuvant chemotherapy ได้",
  "ผู้ป่วย bladder CA ขาบวมข้างเดียวทันที ปวดน่อง → Doppler หา DVT (cancer-associated) ก่อนโทษต่อมน้ำเหลือง",
  "ผู้ป่วยมะเร็งกระเพาะลุกลาม ปัสสาวะไม่ออก คลำกระเพาะโป่ง → urethral/ suprapubic catheter แก้ outlet obstruction ก่อน"])

mk(Q, 110, [57],
 stem="A 66-year-old woman who smoked for 35 years reports one episode of painless gross hematuria last week that resolved spontaneously. Today urinalysis shows 8 red cells per high-power field without pyuria, urine culture is negative, and serum creatinine is normal. She has no contrast allergy. Which evaluation is most appropriate?",
 opts=["Repeat urinalysis in six months before further testing","Renal and bladder ultrasonography alone","Voided urine cytology alone","Cystoscopy alone","CT urography plus cystoscopy"],
 interp="หญิงสูงอายุสูบบุหรี่ มี painless gross hematuria หายเอง ไม่ติดเชื้อ ไตปกติ ไม่แพ้สารทึบรังสี → ถามการตรวจที่เหมาะสม ต้องรู้ว่าต้องตรวจทั้ง upper tract และ lower tract",
 why="Urothelium ทั้งทางเดินปัสสาวะส่วนบนและล่างเป็นมะเร็งได้ (field change) และ gross hematuria อาจมาจากไต ท่อไต หรือกระเพาะ → ต้องตรวจ<b>ทั้งสองส่วน</b> · <b>Upper tract: multiphasic CT urography</b> (excretory phase เห็น filling defect ไวต่อ UTUC ~92%) — ถ้าใช้ contrast ไม่ได้ใช้ MR urography หรือ retrograde pyelography · <b>Lower tract: cystoscopy</b> เป็นมาตรฐานของกระเพาะปัสสาวะ เพราะ CT พลาดก้อนเล็กและ CIS ที่แบนราบ · urine cytology เป็นตัวเสริม ไม่ใช่ตัวแทน · AUA/SUFU 2025: gross hematuria และกลุ่ม high-risk (อายุ ≥60 ปี สูบบุหรี่ &gt;30 pack-years) → <b>cystoscopy + multiphasic CT urography</b> · เลือดหยุดเองหรือ UA วันนี้ดีขึ้นไม่ลดความจำเป็น · สไลด์หน้า 57 <b>\"Upper tract : IVP / CT / MRI\"</b> ลายมือ <b>\"+\"</b> <b>\"Lower tract : Cystoscopy\"</b>",
 wrong={
  "A":"การตรวจ UA ซ้ำภายใน 6 เดือนเป็นแนวทางของ<b>microhematuria กลุ่ม low-risk</b> เท่านั้น — gross hematuria และผู้สูบบุหรี่อายุ ≥60 ต้องตรวจเต็มทันที · จะถูกถ้าหญิงอายุ 35 ปีไม่สูบบุหรี่ ไม่เคยมี gross hematuria ตรวจพบ 4 RBC/HPF จาก UA ครั้งเดียวโดยบังเอิญ",
  "B":"US เห็นก้อนไตใหญ่และ hydronephrosis แต่พลาด UTUC เล็กและ CIS · ในผู้ใหญ่ใช้คู่กับ cystoscopy เฉพาะ intermediate-risk microhematuria · จะถูกถ้าเด็กชายอายุ 6 ปีมี gross hematuria ไม่มีโปรตีนในปัสสาวะ RBC ไม่ dysmorphic (ในเด็ก cystoscopy แทบไม่จำเป็น)",
  "C":"cytology ไวสูงต่อ high-grade/CIS แต่<b>ไวต่ำในก้อน low-grade</b> และไม่บอกตำแหน่ง · AUA 2025 ใช้แทนกล้องได้เฉพาะ intermediate-risk microhematuria และยังต้องตรวจภาพไตร่วม · ไม่มีสถานการณ์ใดที่ cytology อย่างเดียวพอสำหรับประเมิน hematuria เพราะไม่ประเมินทั้ง upper tract และตำแหน่งก้อน",
  "D":"cystoscopy ประเมินกระเพาะได้ดีที่สุดแต่<b>ไม่เห็นไตและท่อไต</b> จึงพลาด UTUC/RCC · จะถูกถ้าผู้ป่วย low-grade Ta หลัง TURBT 3 เดือนไม่มีอาการ มาตรวจติดตามตามนัด (CT urography ทำไปแล้วตอนวินิจฉัย)"},
 trap="คิดว่าตรวจอย่างใดอย่างหนึ่งก็พอ เช่น ส่องกล้องเพราะสงสัย bladder หรือ US เพราะทำง่าย — หลักคือ hematuria ต้องดู 'Upper + Lower' เสมอ (ลายมือ '+' บนสไลด์)",
 summary=["Hematuria/ สงสัย bladder CA → Upper tract imaging + Lower tract cystoscopy (ต้องครบทั้งคู่)",
  "Upper: multiphasic CT urography (มาตรฐาน) · แพ้ contrast/ ไตเสื่อม → MR urography หรือ retrograde pyelography · IVP ใช้น้อยลงมาก",
  "Lower: cystoscopy = มาตรฐาน · CT พลาดก้อนเล็กและ CIS",
  "Urine cytology = ตัวเสริม ไวใน high-grade/CIS ไวต่ำใน low-grade",
  "AUA/SUFU 2025 high-risk: ≥60 ปี · &gt;30 pack-years · &gt;25 RBC/HPF · เคยมี gross hematuria → cystoscopy + CTU",
  "Low-risk microhematuria → UA ซ้ำใน 6 เดือน · intermediate → cystoscopy + renal US",
  "เลือดหยุดเอง ไม่ลดความจำเป็นในการตรวจ"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 57 ให้ investigation 'same as tumor in renal pelvis and ureter' แยก upper และ lower tract และลายมือเขียน '+' เชื่อมสองส่วน ตรงกับ AUA/SUFU Microhematuria 2025 · สไลด์ยังใส่ IVP ซึ่งปัจจุบันถูกแทนด้วย multiphasic CT urography เพราะไวกว่าในการหาก้อนเล็กของทางเดินส่วนบน",
 mnemonic="<b>'Hematuria = Upper (CTU) + Lower (Cysto)' — บนด้วยภาพ ล่างด้วยกล้อง</b>",
 guide="AUA/SUFU Microhematuria Guideline (2020, amended 2025); EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025 — Diagnosis; EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025",
 variants=["ผู้ป่วย gross hematuria มี eGFR 25 → ใช้ non-contrast CT + retrograde pyelography ร่วมกับ cystoscopy แทน CT urography",
  "ผู้ป่วย cystoscopy พบก้อนที่ trigone หลายก้อน → ต้องทำ CT urography ประเมินทางเดินส่วนบนก่อน/ร่วมกับ TURBT",
  "ชายอายุ 50 ปีสูบบุหรี่ 15 pack-years มี 15 RBC/HPF โดยไม่เคยมี gross hematuria → intermediate-risk: cystoscopy + renal ultrasonography",
  "ผู้ป่วย CT urography พบ filling defect ในกรวยไตซ้าย cystoscopy ปกติ → ureteroscopy + biopsy และ selective cytology ยืนยัน UTUC"])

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
def dv(k, start):
    v = [s for s in Q[k]['variants'] if not s.startswith(start)]
    assert len(v) == len(Q[k]['variants']) - 1, (k, start); Q[k]['variants'] = v

# 101 — stump recurrence ให้ตรงกับข้อ 95 (หลายชุดรายงาน 30–60%)
rp('101','why','30–75%','30–60%'); rp('101','summary','30–75%','30–60%')
rp('101','opinion',' และ kidney-sparing ในก้อน low-risk'); rp('101','variants',' (ไม่ต้องเอาท่อไตทั้งเส้น)')
Q['101']['wrong']['A']="ท่อไตไม่ใช่ทางระบายน้ำเหลืองหลัก — กรวยไตระบายสู่ hilar และ paracaval/paraaortic nodes จึงทำ template lymphadenectomy แยกต่างหาก · ไม่มีสถานการณ์ใดที่ท่อไตเป็นทางระบายน้ำเหลืองหลักของมะเร็งกรวยไต เพราะน้ำเหลืองของไตวิ่งตามหลอดเลือดไปที่ hilum"
Q['101']['wrong']['B']="Stump ที่ไหลย้อนแล้วติดเชื้อซ้ำเป็นเหตุผลของการตัดท่อไตทั้งเส้นในโรคไม่ร้ายที่มี reflux ไม่เกี่ยวกับมะเร็ง · จะถูกถ้าเด็ก 3 ปีไตขวาไม่ทำงานจาก reflux nephropathy ร่วม VUR grade V ติดเชื้อซ้ำ กำลังจะผ่าตัดเอาไตออก"
Q['101']['wrong']['D']="Tumor thrombus เป็นลักษณะของ RCC ที่ลามเข้า renal vein–IVC (ชีทรูป A) — urothelial carcinoma โตเป็นก้อนและฝังตัวตามทางปัสสาวะ · ไม่มีสถานการณ์ใดที่ thrombus ในโพรงท่อไตเป็นเหตุผลหลักให้ตัดท่อไตทั้งเส้น เพราะการลามลงท่อไตเกิดจาก multifocality และ seeding"
Q['101']['wrong']['E']="ตรงข้ามความจริง — หลัง nephroureterectomy ยังกลับเป็นในกระเพาะปัสสาวะ 22–47% จึงต้อง<b>cystoscopy ติดตามทุกราย</b> (EAU UTUC 2025) · ไม่มีสถานการณ์ใดที่ผู้ป่วย UTUC หลังผ่าตัดงดส่องกล้องติดตามได้ เพราะความเสี่ยงกลับเป็นในกระเพาะปัสสาวะสูงทุกกลุ่ม"
# 102 — EAU 2025: บุหรี่ ~50% ของผู้ป่วย · RR ~2.5 (10 มวน/วัน) ถึง ~3.3 (20 มวน/วัน)
rp('102','why','(EAU 2025: ผู้ที่ยังสูบ HR ~4.1 เลิกแล้ว ~2.2)','(EAU 2025: 20 มวน/วัน RR ~3.3)')
Q['102']['opinion']="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 54 วาง smoking 2–6 เท่าเป็นข้อแรกและพิมพ์สีแดง ตรงกับ EAU 2025 ที่ให้บุหรี่เป็นปัจจัยเสี่ยงสำคัญที่สุด (ราวครึ่งหนึ่งของผู้ป่วย) · สไลด์ไม่ได้กล่าวถึง saccharin หรือ pioglitazone ซึ่งปัจจุบันไม่ใช่หรือเป็นปัจจัยเสี่ยงอ่อนมาก"
rp('102','B',' (คนดื่มกาแฟมักสูบด้วย)'); rp('102','C',' ตั้งแต่ปี 2000'); rp('102','C','ผ่านกลไก urinary precipitate เฉพาะสัตว์ฟันแทะ','ผ่านกลไกเฉพาะสัตว์ฟันแทะ')
Q['102']['wrong']['D']="Pioglitazone มีรายงาน (FDA 2011) ว่าใช้เกิน 1–2 ปีอาจเพิ่มความเสี่ยงเล็กน้อย แต่ผลไม่สม่ำเสมอและน้อยกว่าบุหรี่มาก · จะถูกถ้าชาย 70 ปีไม่เคยสูบบุหรี่ ไม่สัมผัสสารเคมี ใช้ pioglitazone ขนาดสูงมา 5 ปี เป็นปัจจัยเดียวที่มี"
rp('102','E',' · ความสำคัญของเบาหวานคือเพิ่มการติดเชื้อทางเดินปัสสาวะซึ่งอาจบัง hematuria')
# 103
Q['103']['opinion']="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 54 ระบุทั้ง pelvic irradiation (ลายมือ: จากการรักษา gynecologic malignancy และ CA prostate) และ cyclophosphamide ตรงกับ EAU MIBC 2025 ที่ให้ RR 2–4 หลังฉายรังสีมะเร็งนรีเวช · ไม่มีจุดขัด guideline"
rp('103','variants',' (ป้องกันด้วย mesna + hydration)')
Q['103']['wrong']['A']="CA cervix กลับเป็นซ้ำลามเข้ากระเพาะได้ แต่ส่วนใหญ่ใน 2–3 ปีแรก มาด้วยเลือดออกทางช่องคลอด ปวดเชิงกราน หรือ fistula — 12 ปีเข้ากับมะเร็งใหม่มากกว่า · จะถูกถ้าหญิง 50 ปีหลังฉายแสง 18 เดือน มีเลือดออกทางช่องคลอด ปวดเชิงกราน ปัสสาวะออกทางช่องคลอด"
rp('103','D',' (มักเกิด 5–7 ปีหลังได้ยา)'); rp('103','E',' เทียบกับ urothelial carcinoma ที่เพิ่ม 2–4 เท่าและพบบ่อยกว่ามาก')
# 104 — variant benzene AML ซ้ำเคส "จะถูกถ้า" ของช้อย B → ตัด
Q['104']['opinion']="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 54 และชีทหน้า 9 ระบุ chemical dye/aromatic amines และอุตสาหกรรมยาง/aniline dye ตรงกับ EAU 2025 (latency มักเกิน 30 ปี) · ชีทยังกล่าวถึง nitrate→nitrosamine และสีผสมอาหารซึ่งหลักฐานในคนอ่อนกว่ามาก"
dv('104','คนงานโรงงานยางมีซีด')
# 105
Q['105']['opinion']="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 55 ผูก SCC กับ chronic inflammation, Schistosoma, vesical stone และ chronic indwelling catheter ตรงกับ EAU MIBC 2025 · การส่องกล้องคัดกรองประจำในผู้คาสายระยะยาวยังมีหลักฐานจำกัด แต่ hematuria ใหม่ต้องตรวจทุกราย"
rp('105','B',' และพบในผู้คาสายได้ด้วย')
Q['105']['wrong']['C']="Primary adenocarcinoma สัมพันธ์กับ urachal remnant ที่ dome, bladder exstrophy และ cystitis glandularis ไม่ใช่ squamous metaplasia จากสายสวน · จะถูกถ้าชาย 25 ปีเกิดมาเป็น bladder exstrophy เคยผ่าตัดปิดในวัยเด็ก แล้วมี hematuria และก้อนในกระเพาะ"
Q['105']['wrong']['E']="Leiomyosarcoma เป็น sarcoma ที่พบบ่อยสุดของกระเพาะปัสสาวะผู้ใหญ่แต่พบน้อยมาก สัมพันธ์กับ cyclophosphamide/รังสี ไม่ใช่สายสวน · จะถูกถ้าผู้ใหญ่เคยได้ cyclophosphamide มีก้อนใหญ่ในผนังกระเพาะ ชิ้นเนื้อ spindle cells ย้อม desmin/SMA บวก"
# 106
Q['106']['opinion']="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 9 ระบุ adenocarcinoma จาก urachal remnant ที่ dome และกล่าวถึง adenocarcinoma ทุติยภูมิจากลำไส้ ตรงกับ Campbell-Walsh-Wein 13e · ชีทใช้ Jewett ส่วนปัจจุบันใช้ TNM และ urachal ใช้ Sheldon/Mayo staging"
rp('106','A',' (papillary/solid)'); rp('106','A','ชายอายุ 70 ปีสูบบุหรี่','ชาย 70 ปี')
rp('106','D'," (ชีทเขียน 'พบในเด็ก')"); rp('106','D','อายุ ')
rp('106','E',' (ชีทกล่าวถึง)'); rp('106','E','อายุ '); rp('106','E',' (pneumaturia)')
# 107 — variant warfarin ซ้ำกับข้อ 111 → ตัด
Q['107']['opinion']="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 56 วาง painless hematuria 85% เป็นอาการเด่น ตรงกับ AUA/SUFU 2025 ที่ให้ gross hematuria ทุกรายได้ cystoscopy + CT urography · 85% คือสัดส่วนผู้ป่วยมะเร็งที่มาด้วย hematuria ไม่ใช่โอกาสเป็นมะเร็งเมื่อมี hematuria"
dv('107','ชายกิน warfarin')
rp('107','C',' และพบบ่อยในชายวัยนี้'); rp('107','C','อายุ '); rp('107','D',' · พบบ่อยในหญิงวัยเจริญพันธุ์'); rp('107','E',' และมักพบโดยบังเอิญจาก imaging')
# 108 — Stage O อยู่ชีทหน้า 9 ซึ่งไม่อยู่ใน pages → ตัดออกจาก opinion
Q['108']['opinion']="เห็นด้วยกับคำตอบ E ความมั่นใจปานกลาง-สูง — สไลด์หน้า 56 และชีทหน้า 10 ระบุ irritative symptoms จาก CIS ตรงกับ EAU NMIBC 2025 · ชีทว่า CIS 'อาจต้องรักษาอย่าง radical' แต่ปัจจุบันเริ่มด้วย BCG ส่วน cystectomy สงวนไว้ใน BCG-unresponsive"
rp('108','A','อายุ '); rp('108','A','3 ครั้งในปีเดียว','3 ครั้ง/ปี'); rp('108','A','ในตัวอย่าง')
rp('108','B','อายุ '); rp('108','C','อายุ '); rp('108','C',' กลางคืนตื่น 3 ครั้ง')
Q['108']['wrong']['D']="GU tuberculosis ให้ irritative LUTS ที่เพาะเชื้อธรรมดาไม่ขึ้น (สำคัญในไทย) แต่มี <b>sterile pyuria</b> AFB culture บวก กระเพาะหดเล็ก — โจทย์ไม่มี pyuria และ AFB ลบ · จะถูกถ้าชาย 35 ปีปัสสาวะบ่อยมาก sterile pyuria ซ้ำ ไตข้างหนึ่งมีหินปูน และ urine AFB culture ขึ้น"
# 109 — variant outlet obstruction ใกล้เคียงเคส "จะถูกถ้า" ช้อย B → ตัด
Q['109']['opinion']="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ชีทหน้า 10 ระบุ uraemia จากมะเร็งอุดท่อไตทั้ง 2 ข้าง และสไลด์หน้า 56 มีทั้ง lower extremities edema และ azotemia · EAU MIBC 2025 ถือ hydronephrosis เป็นตัวบ่ง locally advanced และการแก้การอุดช่วยให้ได้ cisplatin"
dv('109','ผู้ป่วยมะเร็งกระเพาะลุกลาม ปัสสาวะไม่ออก')
Q['109']['wrong']['B']="Clot retention ทำให้ hydronephrosis 2 ข้างได้ แต่กระเพาะจะ<b>โป่งเต็มลิ่มเลือด</b> ปวดหน่วง สายสวนอุดตัน — โจทย์สายสวนระบายดีและกระเพาะว่าง · จะถูกถ้าชายมี gross hematuria มาก คลำได้กระเพาะโป่ง US พบลิ่มเลือดเต็มกระเพาะ และ Cr ดีขึ้นหลังล้างลิ่มเลือด"
rp('109','D',' · urothelial carcinoma กระจายไปต่อมน้ำเหลือง ปอด กระดูก ตับเป็นหลัก')
Q['109']['wrong']['E']="Membranous nephropathy จากมะเร็งให้ nephrotic syndrome (โปรตีน &gt;3.5 g/วัน albumin ต่ำ บวมทั้งตัว) — โจทย์ albumin ปกติ protein trace และมี hydronephrosis · จะถูกถ้าผู้ป่วยมะเร็งปอดบวมทั้งตัว albumin 2.0 g/dL urine protein 6 g/วัน และ PLA2R ลบ"
# 110 — variant CTU filling defect → URS ซ้ำกับข้อ 92/111 → ตัด
Q['110']['opinion']="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 57 แยก upper และ lower tract และลายมือเขียน '+' เชื่อมสองส่วน ตรงกับ AUA/SUFU Microhematuria 2025 · สไลด์ยังใส่ IVP ซึ่งปัจจุบันถูกแทนด้วย multiphasic CT urography ที่ไวกว่า"
dv('110','ผู้ป่วย CT urography พบ filling defect')
Q['110']['wrong']['A']="การตรวจ UA ซ้ำภายใน 6 เดือนเป็นแนวทางของ<b>microhematuria กลุ่ม low-risk</b> เท่านั้น — gross hematuria และผู้สูบบุหรี่อายุ ≥60 ต้องตรวจเต็มทันที · จะถูกถ้าหญิง 35 ปีไม่สูบบุหรี่ ไม่เคยมี gross hematuria พบ 4 RBC/HPF จาก UA ครั้งเดียว"
Q['110']['wrong']['B']="US เห็นก้อนไตใหญ่และ hydronephrosis แต่พลาด UTUC เล็กและ CIS · ผู้ใหญ่ใช้คู่กับ cystoscopy เฉพาะ intermediate-risk microhematuria · จะถูกถ้าเด็กชาย 6 ปีมี gross hematuria ไม่มีโปรตีนในปัสสาวะ RBC ไม่ dysmorphic (เด็กแทบไม่ต้อง cystoscopy)"
Q['110']['wrong']['C']="Cytology ไวสูงต่อ high-grade/CIS แต่<b>ไวต่ำในก้อน low-grade</b> และไม่บอกตำแหน่ง · ไม่มีสถานการณ์ใดที่ cytology อย่างเดียวพอสำหรับประเมิน hematuria เพราะไม่ได้ประเมิน upper tract และหาตำแหน่งก้อนไม่ได้"
# รอบ 2 ตัดความยาว
rp('101','A',' แยกต่างหาก'); rp('101','A','ของมะเร็งกรวยไต')
rp('101','D',' (ชีทรูป A)'); rp('101','D','urothelial carcinoma โตเป็นก้อนและฝังตัวตามทางปัสสาวะ','urothelial ฝังตัวตามทางปัสสาวะ')
rp('101','E',' (EAU UTUC 2025)')
rp('102','opinion',' (ราวครึ่งหนึ่งของผู้ป่วย)')
rp('103','A',' มาด้วยเลือดออกทางช่องคลอด ปวดเชิงกราน หรือ fistula')
rp('105','C',' ไม่ใช่ squamous metaplasia จากสายสวน'); rp('105','E','ชิ้นเนื้อ spindle','spindle')
rp('108','D',' (สำคัญในไทย)'); rp('108','D',' กระเพาะหดเล็ก'); rp('108','D','ปัสสาวะบ่อยมาก','ปัสสาวะบ่อย')
rp('109','B',' ปวดหน่วง'); rp('109','B',' คลำได้กระเพาะโป่ง')
rp('109','E',' (โปรตีน &gt;3.5 g/วัน albumin ต่ำ บวมทั้งตัว)')
rp('110','B',' ไม่มีโปรตีนในปัสสาวะ')
save(Q, OUT)
