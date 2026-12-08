import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r04.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

# ---------- 31 ----------
mk(Q, 31, [19],
stem="A 58-year-old obese hypertensive man who smoked 40 pack-years has renal cell carcinoma. Which exposure raises this risk dose-dependently?",
opts=["Dietary aflatoxin intake","Occupational asbestos exposure","Moderate alcohol intake","Daily coffee intake","Cigarette smoking"],
interp="ชายอายุ 58 อ้วน ความดันสูง สูบบุหรี่ 40 pack-year เป็น RCC → ถามสิ่งสัมผัสที่ความเสี่ยง RCC <b>เพิ่มตามปริมาณสะสม</b> ต้องรู้ว่า sporadic RCC มีปัจจัยเสี่ยงหลัก 3 ตัว และตัวไหนมี dose–response กับ 'การสัมผัส'",
why="Sporadic RCC มีปัจจัยเสี่ยงที่ยืนยันแล้ว 3 ตัวหลัก คือ <b>บุหรี่ · อ้วน · ความดันสูง</b> (ร่วมกับ CKD/ล้างไตนาน และ trichloroethylene จากงานอุตสาหกรรม) · ในบรรดา 'สิ่งที่ได้รับจากภายนอก' บุหรี่เป็นตัวที่ชัดที่สุด: RR ~<b>1.4–2.5</b> และ<b>เพิ่มตาม pack-year สะสม</b> (dose–response) ความเสี่ยงลดลงช้า ๆ หลังเลิกนานเกิน ~10 ปี — กลไกคือสารก่อมะเร็งในควัน (เช่น N-nitrosamine) ถูกกรองออกทางไตและสัมผัส tubular epithelium · อ้วนเพิ่มความเสี่ยงตาม BMI (ทุก 5 kg/m² RR ~1.2–1.3) ผ่าน insulin/IGF-1 และ adipokine ส่วนความดันสูงเพิ่มตามระดับความดัน แต่ทั้งสองไม่ใช่ 'exposure' และไม่อยู่ในช้อย · ข้อควรจำ: บุหรี่สัมพันธ์กับมะเร็งกระเพาะปัสสาวะ/UTUC แรงกว่า RCC มาก (RR 2–4) แต่ใน RCC ก็เป็นปัจจัยที่<b>แก้ไขได้</b>และควรแนะนำเลิกทุกราย · สไลด์หน้า 19 <b>\"Tobacco exposure (RR = 1.4-2.5), increase with cumulative dose or pack-year\"</b>",
wrong={
"A":"Aflatoxin (จาก Aspergillus ในถั่ว/ข้าวโพดที่เก็บชื้น) เป็นสารก่อมะเร็งตับที่ความเสี่ยงเพิ่มตามปริมาณ และเสริมฤทธิ์กับ HBV — ไม่ใช่ปัจจัยเสี่ยง RCC · จะถูกถ้าชายอายุ 50 ที่เป็น HBV carrier กินถั่วลิสงขึ้นราเป็นประจำแล้วเกิด hepatocellular carcinoma",
"B":"Asbestos เป็นสารก่อมะเร็งที่มี dose–response ชัดกับ mesothelioma และมะเร็งปอด (เสริมฤทธิ์กับบุหรี่) แต่ IARC ไม่จัดว่ามีหลักฐานพอกับมะเร็งไต · จะถูกถ้าช่างฉนวนท่อในอู่ต่อเรือ 30 ปีเกิด pleural mesothelioma ที่มีน้ำในช่องปอดและเยื่อหุ้มปอดหนาเป็นแผ่น",
"C":"การดื่มแอลกอฮอล์ปานกลาง การศึกษาส่วนใหญ่พบว่า<b>สัมพันธ์กับความเสี่ยง RCC ที่ต่ำลง</b> (ไม่ใช่สูงขึ้น) ขณะที่กับมะเร็งเต้านมความเสี่ยงเพิ่มตามปริมาณแม้ดื่มน้อย · จะถูกถ้าหญิงอายุ 55 ที่ดื่มไวน์วันละ 1–2 แก้วมานาน 20 ปี เป็นมะเร็งเต้านม ER-positive",
"D":"กาแฟถูก IARC ปี 2016 ลดเหลือ Group 3 (จัดไม่ได้ว่าก่อมะเร็ง) และสัมพันธ์กับความเสี่ยงมะเร็งตับและ endometrium ที่ต่ำลงด้วยซ้ำ · ไม่มีสถานการณ์ใดที่การดื่มกาแฟทุกวันเป็นปัจจัยเสี่ยงที่เพิ่มตามปริมาณของมะเร็งชนิดใด เพราะความเสี่ยงจากเครื่องดื่มร้อนจัดมาจากอุณหภูมิ &gt;65°C ไม่ใช่ตัวกาแฟ"},
trap="ช้อย aflatoxin และ asbestos เป็นตัวอย่างคลาสสิกของ 'dose-dependent carcinogen' ที่ท่องมา จึงดูน่าเลือก แต่เป็นของตับและปอด/เยื่อหุ้มปอด — ต้องผูกกับอวัยวะ: ไต = บุหรี่ (dose) + อ้วน + HT · ส่วนแอลกอฮอล์กลับดูเป็นปัจจัยป้องกัน",
summary=["RCC sporadic risk factors หลัก: <b>Tobacco · Obesity · Hypertension</b> (+ CKD/ESRD, trichloroethylene)","บุหรี่: RR <b>1.4–2.5</b> · เพิ่มตาม pack-year สะสม · ความเสี่ยงลดลงหลังเลิก &gt;10 ปี","อ้วน: ทุก BMI +5 kg/m² RR ~1.2–1.3 · HT: เพิ่มตามระดับความดัน (ทั้งสองไม่ใช่ exposure ภายนอก)","บุหรี่สัมพันธ์กับ urothelial CA (bladder/UTUC) แรงกว่า RCC — แต่เป็นปัจจัยที่แก้ไขได้ของทั้งคู่","แอลกอฮอล์ปานกลาง: สัมพันธ์กับความเสี่ยง RCC ต่ำลง · กาแฟ: IARC Group 3","Hereditary 2–3% (VHL, HPRC, HLRCC, BHD) — สงสัยเมื่อ 2 ข้าง/หลายก้อน/อายุน้อย"],
opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 19 ระบุชัดว่า tobacco มี RR 1.4–2.5 และเพิ่มตาม cumulative dose/pack-year ตรงกับ EAU Guidelines on RCC 2025 ที่จัดบุหรี่ อ้วน และความดันสูงเป็นปัจจัยเสี่ยงที่ยืนยันแล้ว · โจทย์ใส่อ้วนและ HT ไว้ใน stem เพื่อให้เห็นภาพผู้ป่วยจริง แต่ถามเฉพาะ 'exposure' จึงมีคำตอบเดียว · ไม่มีจุดที่สไลด์ขัด guideline",
mnemonic="<b>'ไตกลัว 3 อ: อัดควัน (dose) · อ้วน · อัดความดัน'</b>",
guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Epidemiology and aetiology; Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant renal tumors; IARC Monographs vol. 116 (2018) — Drinking coffee, mate, and very hot beverages",
variants=["ชายอายุ 45 ทำงานล้างคราบไขมันโลหะด้วยตัวทำละลายคลอรีนมา 20 ปี เกิด RCC → trichloroethylene (IARC Group 1 สำหรับมะเร็งไต)","ชายอายุ 70 สูบบุหรี่ 50 pack-year มีปัสสาวะเป็นเลือดไม่ปวด → นึกถึง urothelial CA ของกระเพาะปัสสาวะก่อน ต้อง cystoscopy + CT urography","ผู้ป่วยล้างไตมา 8 ปี พบก้อนทึบเล็กในไตที่ฝ่อและมีถุงน้ำหลายใบ → RCC ที่สัมพันธ์กับ acquired cystic kidney disease","ผู้ป่วย RCC ที่ยังสูบบุหรี่หลังผ่าตัด → แนะนำเลิกบุหรี่ เพราะเป็นปัจจัยเสี่ยงเดียวในกลุ่มนี้ที่เลิกได้ทันทีและลดความเสี่ยงระยะยาว"])

# ---------- 32 ----------
mk(Q, 32, [19],
stem="A 28-year-old man presents with headache and gait ataxia. MRI shows a cerebellar hemangioblastoma. Contrast CT of the abdomen shows three solid enhancing masses in the right kidney, two in the left kidney, and multiple pancreatic cysts. His father died of a kidney tumor at age 45. Which histologic subtype are his renal tumors most likely to be?",
opts=["Clear cell renal cell carcinoma","Papillary renal cell carcinoma","Chromophobe renal cell carcinoma","Collecting duct carcinoma","Renal medullary carcinoma"],
interp="ชายอายุน้อย มีก้อนไตทึบ <b>สองข้าง หลายก้อน</b> + cerebellar hemangioblastoma + pancreatic cysts + ประวัติครอบครัว → hereditary RCC ชนิด VHL → ถามชนิดเนื้อเยื่อของก้อนไต ต้องรู้ว่าแต่ละกลุ่มอาการ hereditary ให้ RCC ชนิดใด",
why="ก้อนไตที่<b>เป็น 2 ข้าง · ข้างเดียวหลายก้อน · อายุน้อย</b> (EAU/NCCN ใช้ ≤46 ปีเป็นเกณฑ์ส่งตรวจพันธุกรรม) หรือมีญาติสายตรงเป็น ให้นึกถึง <b>hereditary RCC (2–3%)</b> · ร่วมกับ hemangioblastoma ของสมองน้อย/จอตา ถุงน้ำหรือ NET ของตับอ่อน และ pheochromocytoma = <b>von Hippel–Lindau</b> (autosomal dominant, ยีน <i>VHL</i> บน 3p25) · VHL protein ปกติทำลาย HIF เมื่อเสียไป HIF สะสม → กระตุ้น <b>VEGF/PDGF</b> → ก้อน <b>clear cell RCC ที่ hypervascular</b> ความเสี่ยงตลอดชีวิตราว 70% · การดูแล: เฝ้าดูด้วยภาพจน<b>ก้อนทึบใหญ่สุดถึง ~3 cm</b> จึงทำ nephron-sparing surgery เพื่อเก็บเนื้อไตไว้ เพราะจะเกิดก้อนใหม่ตลอดชีวิต และ <b>belzutifan</b> (HIF-2α inhibitor, FDA 2021) ใช้กับ VHL-associated RCC ที่ยังไม่ต้องผ่าตัดทันที · สไลด์หน้า 19 ลายมือใต้ Hereditary <b>\"↳ uncommon presentation : เป็น 2 ข้าง, ข้างเดียวมีหลายอัน, อายุน้อย\"</b> และท้าย Von Hippel-Lindau <b>\"→ most clear cell RCC\"</b>",
wrong={
"B":"Papillary RCC หลายก้อนสองข้างแบบถ่ายทอดคือ <b>hereditary papillary RCC</b> (ยีน <i>MET</i>) ซึ่งมีแต่ก้อนในไต ไม่มีรอยโรคในสมองหรือตับอ่อน · จะถูกถ้าชายอายุ 45 มีก้อนไต enhance น้อยหลายก้อนสองข้าง ไม่มีรอยโรคนอกไต และบิดากับอาเป็นแบบเดียวกัน",
"C":"Chromophobe RCC แบบถ่ายทอดพบใน <b>Birt–Hogg–Dubé</b> (ยีน <i>FLCN</i>) ซึ่งให้ก้อน chromophobe/hybrid oncocytic หลายก้อน ร่วมกับตุ่ม fibrofolliculoma ที่หน้า และถุงลมปอดแตกซ้ำ · จะถูกถ้าชายอายุ 40 มีตุ่มสีเนื้อเล็ก ๆ ที่หน้า เคย pneumothorax 2 ครั้ง และมีก้อนไตหลายก้อนสองข้าง",
"D":"Collecting duct carcinoma เกิดจาก duct of Bellini ใน medulla ก้อนแทรกซึมไม่มีขอบ เป็นเดี่ยว ข้างเดียว มักกระจายตั้งแต่วินิจฉัย ไม่มีกลุ่มอาการถ่ายทอด · จะถูกถ้าชายอายุ 55 มีก้อนแทรกซึมกลางไตข้างเดียวที่ไตยังรูปร่างเดิม enhance น้อย และมีต่อมน้ำเหลืองกับปอดกระจายแล้ว",
"E":"Renal medullary carcinoma พบในคนอายุน้อยที่มี <b>sickle cell trait</b> (ขาด SMARCB1/INI1) ก้อนเดี่ยวที่ medulla ข้างขวาบ่อย ลุกลามเร็วมาก ไม่ใช่ก้อนหลายก้อนสองข้าง · จะถูกถ้าชายผิวดำอายุ 22 ที่มี sickle cell trait มาด้วยปัสสาวะเป็นเลือดและก้อนแทรกซึมกลางไตขวาที่กระจายแล้ว"},
trap="เห็น 'หลายก้อนสองข้าง' แล้วนึกถึง papillary ที่เป็น multicentric ตามสไลด์ — แต่ตัวชี้ขาดคือรอยโรคนอกไต: hemangioblastoma + pancreatic cysts = VHL = clear cell · papillary แบบถ่ายทอด (HPRC) ไม่มีรอยโรคนอกไต",
summary=["Hereditary RCC 2–3%: สงสัยเมื่อ <b>2 ข้าง · หลายก้อน · อายุน้อย (≤46 ปี) · ญาติเป็น</b> → ส่งตรวจพันธุกรรม","<b>VHL</b> (3p25, AD) → <b>clear cell RCC</b> + hemangioblastoma สมอง/จอตา · pheochromocytoma · pancreatic cyst/NET","<b>HPRC</b> (MET) → papillary หลายก้อนสองข้าง ไม่มีรอยโรคนอกไต","<b>HLRCC</b> (FH) → FH-deficient RCC ก้อนเดียวแต่ดุ + leiomyoma ผิวหนังและมดลูก","<b>BHD</b> (FLCN) → chromophobe/hybrid oncocytic + fibrofolliculoma + lung cyst/pneumothorax","VHL: เฝ้าดูจนก้อนทึบใหญ่สุด ~3 cm แล้ว nephron-sparing · belzutifan สำหรับ VHL-RCC"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — hemangioblastoma + ก้อนไตทึบหลายก้อนสองข้าง + pancreatic cysts + ประวัติครอบครัว เข้าเกณฑ์ VHL ทางคลินิก และสไลด์หน้า 19 เขียนกำกับว่า VHL → most clear cell RCC ตรงกับ EAU Guidelines on RCC 2025 และ NCCN Kidney Cancer 2026 · EAU ใช้ 3-cm rule สำหรับ VHL ซึ่งสไลด์ไม่ได้กล่าวถึง แต่ไม่ขัดกัน",
mnemonic="<b>'VHL = Very Hypervascular cLear cell' · ไตสองข้าง + สมองน้อย = VHL'</b>",
guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Hereditary kidney tumours; NCCN Guidelines Kidney Cancer v.2026 — Hereditary RCC; Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant renal tumors",
variants=["หญิงอายุ 35 มีก้อนนูนแข็งหลายจุดที่ผิวหนังแขน เคยผ่าตัด myoma หลายก้อนตั้งแต่อายุน้อย พบก้อนไตเดี่ยว 3 cm → HLRCC ต้องผ่าตัดเร็ว ไม่ใช้ 3-cm rule เพราะกระจายเร็วแม้ก้อนเล็ก","ผู้ป่วย VHL มีก้อนไตทึบใหญ่สุด 2 cm → เฝ้าดูด้วย CT/MRI เป็นระยะ ยังไม่ผ่าตัด","ชายอายุ 30 ความดันสูงเป็นพัก ๆ ใจสั่น เหงื่อออก พบก้อนต่อมหมวกไตสองข้างและบิดามี hemangioblastoma → pheochromocytoma ใน VHL ต้องเตรียม alpha-blockade ก่อนผ่าตัดใด ๆ"])

# ---------- 33 ----------
mk(Q, 33, [20],
stem="A 62-year-old man undergoes radical nephrectomy for a 6-cm solitary solid renal mass found incidentally on ultrasound. He has no family history of kidney tumors. The pathology report confirms renal cell carcinoma, but the subtype line is left blank. Which subtype is it most likely to be?",
opts=["Papillary RCC","Chromophobe RCC","Collecting duct carcinoma","Unclassified RCC","Clear cell RCC"],
interp="ชายวัย 60 ก้อนเดี่ยว พบโดยบังเอิญ ไม่มีประวัติครอบครัว = sporadic RCC ทั่วไป ผลยืนยัน RCC แต่ไม่ระบุชนิด → ถามชนิดที่น่าจะเป็นที่สุด ต้องรู้สัดส่วนชนิดของ RCC ในผู้ใหญ่",
why="RCC เป็นมะเร็ง epithelium ของ renal tubule (~90% ของมะเร็งเนื้อไตผู้ใหญ่) แบ่งชนิดตามเนื้อเยื่อและพันธุกรรม (WHO 2022) สัดส่วนโดยประมาณ: <b>clear cell 70–80%</b> · papillary 10–15% · chromophobe 3–5% · collecting duct &lt;1% · unclassified 1–3% · clear cell และ papillary กำเนิดจาก <b>proximal tubule</b> ส่วน chromophobe (และ oncocytoma) มาจาก <b>intercalated cell</b> ของ collecting duct · sporadic clear cell มี <b>3p loss + VHL inactivation</b> ราว 90% → HIF สะสม จึงเป็นก้อน hypervascular · ชนิดมีผลต่อการรักษาและพยากรณ์: clear cell พยากรณ์แย่กว่า papillary และ chromophobe เมื่อเทียบระยะเดียวกัน และเป็นชนิดที่ยารักษาระยะแพร่กระจาย (IO + VEGFR-TKI) มีหลักฐานมากที่สุด · ในผู้ป่วยที่ไม่มีข้อมูลอื่น การเดาตามความชุกจึงได้ clear cell · สไลด์หน้า 20 ไฮไลต์ <b>\"Clear cell / conventional 70-80%\"</b>",
wrong={
"A":"Papillary RCC เป็นอันดับ 2 (10–15%) มักเป็นก้อน hypovascular หลายก้อน และพบมากใน ESRD — ไม่ใช่ชนิดที่พบบ่อยที่สุด · จะถูกถ้าชายอายุ 60 มีก้อนเล็กหลายก้อนสองข้างที่ enhance น้อย และชิ้นเนื้อเป็นแกน fibrovascular มีเซลล์เรียงเป็น papillae พร้อม foamy macrophage",
"B":"Chromophobe RCC 3–5% มาจาก intercalated cell เซลล์ขอบชัดแบบ plant cell + perinuclear halo พยากรณ์ดี · จะถูกถ้าผลชิ้นเนื้อระบุเซลล์ขนาดใหญ่ ไซโทพลาสซึมซีด ขอบเซลล์ชัด มี perinuclear halo และ CK7 ติดทั่วก้อน",
"C":"Collecting duct carcinoma &lt;1% เกิดใน medulla ก้อนแทรกซึม high grade มักกระจายตั้งแต่วินิจฉัย ตอบสนองต่อ platinum chemo มากกว่า IO · จะถูกถ้าก้อนอยู่กลางไตแทรกซึมไม่มีขอบ ชิ้นเนื้อเป็นท่อผิดรูปใน stroma ที่มี desmoplasia และไม่เข้ากับชนิดอื่น",
"D":"Unclassified RCC 1–3% เป็นชนิดที่พยาธิแพทย์ใช้เมื่อเนื้องอกไม่เข้ากับชนิดใดเลย ไม่ใช่ชนิดที่ใช้เดาเมื่อไม่มีข้อมูล · จะถูกถ้าชิ้นเนื้อเป็น sarcomatoid ล้วนโดยไม่เหลือส่วน epithelial ให้ระบุชนิดต้นกำเนิด (WHO จัดเป็น unclassified)"},
trap="อาจลังเลว่า 'ข้อมูลไม่พอ ต้องเป็น unclassified' — unclassified เป็นการวินิจฉัยทางพยาธิของก้อนที่ไม่เข้าชนิดใด ไม่ใช่รายงานที่เว้นว่าง · ในก้อนเดี่ยว sporadic ของผู้ใหญ่ ความน่าจะเป็นสูงสุดคือ clear cell 70–80%",
summary=["RCC ผู้ใหญ่: <b>clear cell 70–80%</b> &gt; papillary 10–15% &gt; chromophobe 3–5% &gt; collecting duct &lt;1% · unclassified 1–3%","กำเนิด: clear cell + papillary ← proximal tubule · chromophobe + oncocytoma ← intercalated cell","Sporadic clear cell: 3p loss + VHL inactivation ~90% → HIF → VEGF → hypervascular","พยากรณ์ระยะเดียวกัน: chromophobe ดีสุด · papillary กลาง · clear cell แย่กว่า · collecting duct/medullary แย่มาก","Unclassified = ไม่เข้าชนิดใด (รวม sarcomatoid ล้วน) ไม่ใช่ค่าเริ่มต้นเมื่อไม่มีข้อมูล","WHO 2022 เพิ่มกลุ่ม molecularly defined: FH-deficient, SDH-deficient, TFE3-rearranged ฯลฯ"],
opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 20 ให้ clear cell 70–80% ตรงกับ WHO Classification of Urinary and Male Genital Tumours 5th ed. (2022) และ EAU Guidelines on RCC 2025 · สไลด์ใช้ชื่อ 'Chromophobic' และ 'chromophilic' ซึ่งเป็นชื่อเก่า ปัจจุบันใช้ chromophobe และ papillary และ WHO 2022 เลิกแบ่ง papillary เป็น type 1/2 แล้ว",
mnemonic="<b>'7-1-5: Clear 70+ · Papillary 10+ · Chromophobe 5'</b>",
guide="WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); EAU Guidelines on Renal Cell Carcinoma 2025 — Histological diagnosis; Campbell-Walsh-Wein Urology 13th ed. (2025)",
variants=["เด็กหญิงอายุ 12 มีก้อนไต ชิ้นเนื้อเป็น RCC ที่มีเซลล์ใสและ papillae ปนกัน TFE3 ติดสีในนิวเคลียส → MiT family translocation RCC (ชนิด RCC ที่พบบ่อยในเด็ก)","ชิ้นเนื้อ clear cell RCC มีส่วน sarcomatoid 30% → พยากรณ์แย่ลงมาก จัดเป็น grade 4 (WHO/ISUP)","ผู้ป่วยหลายรายในคลินิกเดียวกันมี RCC ชนิด clear cell, papillary และ chromophobe → ชนิดที่กำเนิดจาก proximal tubule คือ clear cell และ papillary"])

save(Q, OUT)

# ---------- 34 ----------
mk(Q, 34, [20],
stem="A 55-year-old woman undergoes partial nephrectomy for a 3-cm solitary renal mass. She has no family history of kidney tumors. The pathologist reports renal cell carcinoma and specifically states that it is not the clear cell type. Which subtype is it most likely to be?",
opts=["Chromophobe RCC","Papillary RCC","Collecting duct carcinoma","Renal medullary carcinoma","MiT family translocation RCC"],
interp="RCC ที่<b>ไม่ใช่ clear cell</b> ในหญิงวัยกลางคน ก้อนเดี่ยว sporadic → ถามชนิดที่พบบ่อยที่สุดในกลุ่ม non-clear cell = ถามว่าอันดับ 2 ของ RCC ทั้งหมดคืออะไร",
why="เมื่อตัด clear cell (70–80%) ออก ชนิดที่เหลือเรียงตามความชุกคือ <b>papillary 10–15%</b> &gt; <b>chromophobe 3–5%</b> &gt; unclassified 1–3% &gt; collecting duct &lt;1% &gt; ชนิดหายากอื่น (renal medullary, MiT translocation, FH-deficient) — papillary จึงคิดเป็นราว <b>ครึ่งหนึ่งถึงสองในสามของ non-clear cell RCC</b> · papillary มาจาก proximal tubule เหมือน clear cell แต่พันธุกรรมต่างกัน (trisomy 7/17, loss of Y; แบบถ่ายทอดเกี่ยวกับ <i>MET</i>) ก้อน hypovascular มักหลายก้อน และพบมากใน ESRD · WHO 2022 เลิกแบ่ง type 1/2 เพราะ 'type 2' เดิมรวมหลายโรค (เช่น FH-deficient RCC) · การรู้ลำดับนี้สำคัญในทางปฏิบัติ: non-clear cell RCC ระยะแพร่กระจายมีหลักฐานการรักษาน้อยกว่า และ papillary ใช้ cabozantinib หรือ IO-based ได้ · สไลด์หน้า 20 ไฮไลต์ <b>\"Papillary / chromophilic 10-15%\"</b> และ <b>\"Chromophobic 3-5%\"</b>",
wrong={
"A":"Chromophobe RCC เป็นอันดับ <b>3</b> (3–5%) ไม่ใช่อันดับ 2 แม้เป็นชนิดที่ลักษณะจำง่าย (plant cell, perinuclear halo) · จะถูกถ้าผลชิ้นเนื้อระบุเพิ่มว่าเซลล์ขอบชัดคล้ายเซลล์พืช มี perinuclear halo และ Hale colloidal iron ติดสีทั่วเซลล์",
"C":"Collecting duct carcinoma &lt;1% เกิดใน medulla แทรกซึม high grade มักกระจายตั้งแต่วินิจฉัย · จะถูกถ้าผลชิ้นเนื้อระบุว่าเป็นท่อผิดรูป high grade ใน medulla ล้อมด้วย desmoplastic stroma โดยตัดชนิดอื่นและ urothelial carcinoma ออกแล้ว",
"D":"Renal medullary carcinoma หายากมาก พบในคนอายุน้อยที่มี sickle cell trait (ขาด SMARCB1/INI1) ลุกลามเร็ว · จะถูกถ้าชายอายุ 21 ที่มี sickle cell trait มีก้อนแทรกซึมที่ medulla และผลย้อมพบการขาดการแสดงออกของ INI1",
"E":"MiT family translocation RCC (TFE3/TFEB) พบน้อยในผู้ใหญ่ แต่เป็นชนิด RCC ที่พบบ่อยที่สุดใน<b>เด็กและวัยรุ่น</b> · จะถูกถ้าเด็กหญิงอายุ 10 ที่เคยได้เคมีบำบัดมีก้อนไต ชิ้นเนื้อเป็นเซลล์ใสเรียง papillae และ TFE3 ติดสีในนิวเคลียส"},
trap="Chromophobe เป็นชนิดที่ถูกสอนแยกหน้า มีลักษณะเด่นจำง่าย จึงรู้สึกว่า 'พบบ่อย' และถูกเลือกเป็นอันดับ 2 — ความโดดเด่นทางรูปลักษณ์ไม่เท่ากับความชุก · จำลำดับ <b>Clear &gt; Papillary &gt; Chromophobe</b> (70 / 10 / 5)",
summary=["ลำดับความชุก RCC: clear cell 70–80% &gt; <b>papillary 10–15% (อันดับ 2)</b> &gt; chromophobe 3–5% &gt; collecting duct &lt;1%","Non-clear cell RCC: papillary ~ครึ่งถึงสองในสาม · chromophobe รองลงมา","Papillary: proximal tubule · trisomy 7/17 · hypovascular · multicentric · พบมากใน ESRD · hereditary = MET","WHO 2022: เลิกแบ่ง papillary type 1/2 · แยก FH-deficient RCC ออกเป็นโรคของตัวเอง","ชนิดหายาก: renal medullary (sickle trait, INI1 loss) · MiT translocation (เด็ก/วัยรุ่น)","Metastatic non-clear cell: หลักฐานน้อยกว่า · papillary ใช้ cabozantinib หรือ IO-based · collecting duct/medullary ใช้ platinum"],
opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 20 ให้ papillary 10–15% เหนือ chromophobic 3–5% ตรงกับ WHO 2022 และ EAU Guidelines on RCC 2025 ที่ระบุ papillary เป็น non-clear cell ที่พบบ่อยที่สุด · สไลด์ใช้ 'chromophilic' ซึ่งเป็นชื่อเก่าของ papillary — ถ้าเจอคำนี้ในข้อสอบให้รู้ว่าเป็นชนิดเดียวกัน",
mnemonic="<b>'ใส-ปุ่ม-พืช = 70-10-5' (Clear &gt; Papillary &gt; Chromophobe)</b>",
guide="WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); EAU Guidelines on Renal Cell Carcinoma 2025 — Histological diagnosis and systemic therapy for non-clear-cell RCC",
variants=["หญิงอายุ 38 มีก้อน leiomyoma ที่ผิวหนังหลายจุด ก้อนไตเดี่ยวผลชิ้นเนื้อเคยเรียก papillary type 2 → ปัจจุบันจัดเป็น FH-deficient RCC ต้องส่งตรวจ FH germline","ผู้ป่วย papillary RCC ระยะแพร่กระจาย → cabozantinib เป็นตัวเลือกหลัก (SWOG PAPMET) หรือ IO-based","ก้อนไตสีน้ำตาลมะฮอกกานีมีแผลเป็นรูปดาวตรงกลาง ชิ้นเนื้อเป็นเซลล์ eosinophilic granular ไม่มี halo → oncocytoma (benign) ไม่นับเป็น RCC"])

# ---------- 35 ----------
mk(Q, 35, [21, 's2'],
stem="A 60-year-old man's nephrectomy shows a golden-yellow hemorrhagic tumor; histology shows nests of clear-cytoplasm epithelial cells. Which feature characterizes it?",
opts=["Hypervascular with aggressive behavior","Hypovascular and often multicentric","Plant-cell appearance with good prognosis","Central stellate scar with benign course","Macroscopic fat on unenhanced CT"],
interp="ก้อนไต<b>สีเหลืองทอง</b> มีเลือดออก + เซลล์ epithelium ไซโทพลาสซึมใสเรียงเป็นรัง = clear cell RCC → ถามลักษณะประจำชนิด ต้องรู้ว่าสีเหลืองและเซลล์ใสมาจากอะไร และเชื่อมกับ biology (hypervascular, aggressive)",
why="สีเหลืองทองของ clear cell RCC มาจาก<b>ไขมันและ glycogen ในเซลล์</b> ซึ่งถูกละลายออกระหว่างเตรียมสไลด์ จึงเห็นไซโทพลาสซึม<b>ใส</b> · เซลล์เรียงเป็นรังล้อมด้วยเครือข่ายหลอดเลือดฝอยบาง เพราะ VHL เสีย → HIF สะสม → <b>VEGF</b> สูง → ก้อน <b>hypervascular</b>: CT เห็น enhance จัดไม่สม่ำเสมอใน corticomedullary phase มีเนื้อตาย/เลือดออก (สีแดงคล้ำแทรกในเนื้อเหลือง) · ชอบลุกลามเข้า<b>หลอดเลือดดำ</b> (renal vein/IVC tumor thrombus ราว 4–10%) และกระจายทางเลือดไปปอด กระดูก · พยากรณ์แย่กว่า papillary/chromophobe ในระยะเดียวกัน (<b>aggressive</b>) แต่ biology เดียวกันนี้ทำให้ตอบสนองต่อ VEGF-targeted therapy และ immunotherapy · grading ใช้ WHO/ISUP (nucleoli) · สไลด์หน้า 21 ลายมือเหนือ Clear <b>\"cytoplasm ใส\"</b> และชีทหน้า 2 <b>\"หน้าตัดเป็นสีเหลืองคล้ายไขมันเพราะไขมันในเซลล์สูง\"</b>",
wrong={
"B":"Hypovascular และหลายก้อนเป็นลักษณะของ <b>papillary RCC</b> ซึ่งหน้าตัดมักสีเหลืองขาวหรือน้ำตาล มี foamy macrophage และ papillae · จะถูกถ้าชิ้นเนื้อเป็นก้อนหลายก้อนที่มีแกน fibrovascular เรียงเป็น papillae ร่วมกับ foamy macrophage และ psammoma body",
"C":"Plant cell + good prognosis เป็นลักษณะของ <b>chromophobe RCC</b> ซึ่งหน้าตัดสีน้ำตาลอ่อนเป็นเนื้อเดียว เซลล์ซีดแต่ขอบหนาชัด มี perinuclear halo ไม่ใช่รังเซลล์ใสในหลอดเลือดฝอย · จะถูกถ้าชิ้นเนื้อเป็นก้อนสีแทนเนื้อเดียว เซลล์ขอบชัดแบบเซลล์พืช และนิวเคลียสมีวงใสรอบ",
"D":"Central stellate scar + benign เป็นลักษณะของ <b>oncocytoma</b> ซึ่งหน้าตัดสีน้ำตาลมะฮอกกานี เซลล์ไซโทพลาสซึมแดงเป็นเม็ด (mitochondria) ไม่ใช่สีเหลืองเซลล์ใส · จะถูกถ้าชิ้นเนื้อเป็นก้อนสีน้ำตาลมะฮอกกานีมีแผลเป็นรูปดาวตรงกลาง และเซลล์ eosinophilic granular เรียงเป็นรังกลม",
"E":"ไขมันที่เห็นได้ใน CT (HU ติดลบ) เป็นลักษณะของ <b>angiomyolipoma</b> (หลอดเลือด + กล้ามเนื้อเรียบ + ไขมัน) — ไขมันใน clear cell อยู่ในเซลล์ ระดับจุลภาค ไม่ทำให้ HU ติดลบชัด · จะถูกถ้าชิ้นเนื้อเป็นไขมันโตเต็มที่ปนกล้ามเนื้อเรียบและหลอดเลือดผนังหนา ไม่มีเซลล์ epithelium"},
trap="สีเหลือง + 'ไขมันในเซลล์' ทำให้โยงไปช้อยไขมันใน CT (AML) — ไขมันของ clear cell เป็นไขมันในไซโทพลาสซึมระดับจุลภาค ส่วน AML เป็นเซลล์ไขมันจริง · คำว่า epithelial ใน stem ตัด AML ออก และ clear + hemorrhagic ชี้ hypervascular",
summary=["Clear cell RCC: <b>สีเหลืองทอง</b> (ไขมัน + glycogen ในเซลล์) · <b>cytoplasm ใส</b> · รังเซลล์ในเครือข่ายหลอดเลือดฝอย","VHL loss → HIF → VEGF → <b>hypervascular</b>: CT enhance จัด ไม่สม่ำเสมอ มีเนื้อตาย/เลือดออก","<b>Aggressive</b>: ลุกลามหลอดเลือดดำ (renal vein/IVC thrombus ~4–10%) · กระจายทางเลือด ปอด/กระดูก","ตอบสนอง <b>immunotherapy + targeted therapy</b> (VEGF-TKI) — chemo/hormone ไม่ได้ผล","แยก: papillary = hypovascular หลายก้อน · chromophobe = plant cell พยากรณ์ดี · oncocytoma = central scar · AML = ไขมัน HU ติดลบ","ชีท: หน้าตัดเหลืองคล้ายไขมัน · ลุกลามเข้าหลอดเลือดดำง่าย ลิ่มมะเร็งถึง IVC/right atrium"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 21 ให้ Yellow, hypervascular และ Aggressive behavior และชีทหน้า 2 อธิบายสีเหลืองจากไขมันในเซลล์กับการลุกลามหลอดเลือดดำ สอดคล้องกับ WHO 2022 และ EAU Guidelines on RCC 2025 · ชีทหน้า 2 เรียก RCC ว่า 'clear cell carcinoma' ร่วมกับชื่อเก่าอื่น (hypernephroma, Grawitz) ซึ่งปัจจุบันไม่ใช้แล้ว",
mnemonic="<b>'เหลือง-ใส-เลือดเยอะ = Clear cell ดุ'</b>",
guide="WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022); EAU Guidelines on Renal Cell Carcinoma 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant renal tumors",
variants=["ชาย RCC ขวา ขาบวมสองข้าง CT เห็นลิ่มในหลอดเลือดดำที่ enhance ต่อเนื่องจากก้อนถึง IVC → tumor thrombus ของ clear cell RCC ต้องวางแผน radical nephrectomy + thrombectomy","ชายมี varicocele ซ้ายเกิดใหม่ที่ไม่ยุบเมื่อนอน → นึกถึงก้อนไตซ้ายอุด left renal vein","ก้อนไตที่ CT มีส่วนไขมันชัดและจุดหินปูน → ระวัง RCC ที่กลืนไขมันรอบไต แยกจาก AML ด้วยหินปูน"])

save(Q, OUT)

# ---------- 36 ----------
mk(Q, 36, [21],
stem="A 59-year-old man had a radical nephrectomy for clear cell renal cell carcinoma 18 months ago. He now has right hip pain and cough. Imaging shows multiple bilateral lung nodules and a lytic lesion in the right iliac bone; biopsy confirms metastatic clear cell RCC. Karnofsky performance status is 80%, hemoglobin is below normal, and calcium and neutrophils are normal. Which first-line systemic approach is most appropriate?",
opts=["Checkpoint inhibitor-based combination","Platinum-based combination cytotoxic chemotherapy","Interferon-alfa monotherapy","High-dose progestin hormonal therapy","Radioactive iodine ablative therapy"],
interp="Metastatic clear cell RCC หลังผ่าตัด &lt;1 ปีครึ่ง มีอาการ (ปวดกระดูก ไอ) · Hb ต่ำ + ระยะจากวินิจฉัยถึงรักษา &lt;1 ปีไม่เข้า → IMDC intermediate risk → ถามการรักษา systemic บรรทัดแรก ต้องรู้ว่า clear cell RCC ตอบสนองต่อยากลุ่มใด",
why="Clear cell RCC <b>ดื้อต่อเคมีบำบัด</b> (P-glycoprotein/MDR1 สูง, response &lt;5–10%) และ<b>ไม่ตอบสนองต่อฮอร์โมน</b> แต่มีคุณสมบัติ 2 อย่างที่ใช้รักษา: (1) <b>immunogenic</b> — เคยมี spontaneous regression และตอบสนองต่อ IL-2/interferon ในอดีต และ (2) ขับเคลื่อนด้วย <b>VEGF</b> จาก VHL–HIF · ปัจจุบันบรรทัดแรก (EAU 2025, NCCN 2026) คือ <b>IO-based combination</b>: pembrolizumab + axitinib · pembrolizumab + lenvatinib · nivolumab + cabozantinib (ทุก IMDC risk) หรือ <b>nivolumab + ipilimumab</b> (intermediate/poor) — เพิ่ม overall survival เหนือ sunitinib ชัดเจน · IMDC ใช้ 6 ข้อ: KPS &lt;80% · วินิจฉัยถึงเริ่มยา &lt;1 ปี · Hb ต่ำ · Ca สูง · neutrophil สูง · platelet สูง (0 = favorable, 1–2 = intermediate, ≥3 = poor) · ผู้ป่วยในโจทย์มี 1 ข้อ (Hb ต่ำ; ผ่าตัดมา 18 เดือนจึงไม่เข้าข้อ &lt;1 ปี) = intermediate · รอยโรคกระดูกเพิ่ม bone-targeted agent (denosumab/zoledronic) ± RT ลดปวด · สไลด์หน้า 21 <b>\"Response to immunotherapy and targeted therapy\"</b> ลายมือ <b>\"เพื่อควบคุมโรค\"</b>",
wrong={
"B":"Platinum chemo ใช้ไม่ได้ผลใน clear cell RCC แต่เป็นบรรทัดแรกของ RCC ชนิดที่ไม่ใช่ clear cell บางชนิดที่มี biology คล้าย urothelium · จะถูกถ้าชายอายุ 55 ที่ผลชิ้นเนื้อเป็น <b>collecting duct carcinoma</b> มีต่อมน้ำเหลืองและปอดกระจาย (gemcitabine + cisplatin หรือ carboplatin)",
"C":"Interferon-alfa เคยเป็นมาตรฐานของ metastatic RCC ก่อนยุค TKI (ก่อนปี 2007) ปัจจุบันด้อยกว่าชัดเจนและไม่ใช้แล้ว · จะถูกถ้าหญิงตั้งครรภ์อายุ 30 ที่เป็น <b>polycythemia vera</b> ต้องลดเม็ดเลือด ซึ่งใช้ peginterferon alfa แทน hydroxyurea",
"D":"Progestin (medroxyprogesterone) เคยให้ใน RCC ในอดีตแต่ response แทบไม่มี — ไม่ควรใช้ · ฮอร์โมนนี้ได้ผลกับมะเร็งที่มี PR · จะถูกถ้าหญิงอายุ 65 ที่เป็น <b>endometrioid endometrial carcinoma grade 1 ER/PR บวก</b> กลับเป็นซ้ำที่ปอดเป็นก้อนเล็กไม่มีอาการ",
"E":"Radioactive iodine ได้ผลเฉพาะเซลล์ที่จับไอโอดีนได้ คือมะเร็งต่อมไทรอยด์ชนิด differentiated — เซลล์ไตไม่จับ · จะถูกถ้าหญิงอายุ 45 หลังผ่าตัดไทรอยด์ทั้งหมดจาก <b>papillary thyroid carcinoma</b> มีปอดกระจายเป็นจุดเล็กที่จับ iodine scan และ thyroglobulin สูง"},
trap="จำจากตำราเก่า/ชีทฉบับเก่าว่า RCC รักษาด้วย interferon หรือฮอร์โมน หรือคิดว่า 'มะเร็งกระจาย = เคมีบำบัด' — clear cell RCC ไม่ตอบสนองต่อ chemo และฮอร์โมน · ปัจจุบันเลือก <b>IO-based combination</b> (IO + IO หรือ IO + VEGFR-TKI)",
summary=["Clear cell RCC: <b>chemo-resistant · hormone-resistant</b> · immunogenic + VEGF-driven","บรรทัดแรก metastatic ccRCC = <b>IO-based combination</b>: pembro + axitinib · pembro + lenvatinib · nivo + cabozantinib · nivo + ipi (intermediate/poor)","IMDC 6 ข้อ: KPS &lt;80% · วินิจฉัย→เริ่มยา &lt;1 ปี · Hb ต่ำ · Ca สูง · neutrophil สูง · platelet สูง (0 / 1–2 / ≥3)","Favorable risk ก้อนน้อยไม่มีอาการ: active surveillance ได้ · oligometastasis: metastasectomy/SBRT","กระดูก: denosumab หรือ zoledronic acid + RT ลดปวด/ป้องกันกระดูกหัก","ยาเก่า IFN-α, IL-2, progestin ไม่ใช้เป็นบรรทัดแรกแล้ว"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 21 ระบุ clear cell ตอบสนองต่อ immunotherapy และ targeted therapy และลายมือ 'เพื่อควบคุมโรค' สื่อว่าเป็นการคุมโรค ไม่ใช่หายขาด ตรงกับ EAU Guidelines on RCC 2025 และ NCCN Kidney Cancer 2026 ที่ให้ IO-based combination เป็นบรรทัดแรก · ชีทฉบับเก่า (2541) ให้ฮอร์โมนและ interferon ซึ่งล้าสมัยแล้ว — ห้ามใช้ตอบ",
mnemonic="<b>'ไตใส ไม่กลัว Chemo แต่กลัว I-O + TKI'</b>",
guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Systemic therapy for metastatic RCC; NCCN Guidelines Kidney Cancer v.2026; Heng DY et al. J Clin Oncol 2009;27:5794 — IMDC prognostic model",
variants=["ผู้ป่วย metastatic ccRCC IMDC favorable มีก้อนปอดเล็ก 2 ก้อนไม่มีอาการ โตช้า → active surveillance ได้ก่อนเริ่มยา","ผู้ป่วยหลังผ่าตัด ccRCC pT3 high grade ไม่มีรอยโรคเหลือ → adjuvant pembrolizumab 1 ปี (KEYNOTE-564)","ผู้ป่วยที่ใช้ IO + TKI แล้วโรคลุกลาม → เปลี่ยนเป็น VEGFR-TKI ตัวอื่น เช่น cabozantinib ไม่ใช่กลับไป chemo","ผู้ป่วย metastatic ccRCC ปวดกระดูกสันหลังและขาอ่อนแรงเฉียบพลัน → MRI ด่วน + dexamethasone + RT หรือผ่าตัดลดการกดไขสันหลัง"])

# ---------- 37 ----------
mk(Q, 37, [22],
stem="A 52-year-old man has been on maintenance hemodialysis for 10 years for end-stage renal disease from chronic glomerulonephritis. Ultrasound shows small native kidneys with numerous bilateral cortical cysts, and a new 2.5-cm solid nodule in the left kidney. Among the following, which renal cell carcinoma subtype is classically over-represented in this setting?",
opts=["Chromophobe RCC","Collecting duct carcinoma","Papillary RCC","Renal medullary carcinoma","MiT family translocation RCC"],
interp="ล้างไตมา 10 ปี ไตเดิมฝ่อมีถุงน้ำหลายใบสองข้าง = <b>acquired cystic kidney disease</b> แล้วเกิดก้อนทึบใหม่ → ถามชนิด RCC ที่พบมากเป็นพิเศษในกลุ่มนี้ และเชื่อมไปเหตุผลที่ต้องเฝ้าระวัง",
why="ไตเดิมของผู้ป่วย ESRD จะฝ่อและเกิด<b>ถุงน้ำหลายใบสองข้าง (ACKD)</b> ความชุกเพิ่มตามระยะเวลาล้างไต — ราวครึ่งหนึ่งหลัง 3–5 ปี และ &gt;90% เมื่อนานเกิน 5–10 ปี — ไม่เกี่ยวกับวิธีล้างไตหรือโรคต้นเหตุ · เซลล์บุถุงน้ำเพิ่มจำนวนจาก uremic growth factor จึงเกิด<b>ก้อน papillary adenoma และ RCC</b> เสี่ยงสูงกว่าประชากรทั่วไปหลายเท่า และมักหลายก้อนสองข้าง · ชนิดที่โดดเด่นคือ <b>papillary RCC</b> (เทียบกับ sporadic ที่มีเพียง 10–15%) และ WHO แยก <b>ACD-associated RCC</b> ออกเป็นชนิดเฉพาะของกลุ่มนี้ด้วย · เพราะไตไม่ได้ใช้งานและผู้ป่วยมักไม่มีอาการ (hematuria แยกยาก) จึงควร<b>ตรวจภาพไตเดิมเป็นระยะ</b>ในผู้ที่ล้างไตนานและยังมีอายุคาดหมายดี โดยเฉพาะ<b>ก่อนและหลังปลูกถ่ายไต</b> (ยากดภูมิเพิ่มความเสี่ยง) — ไม่มีรอบที่กำหนดเป็นสากล · ก้อนทึบที่พบใช้ CT/MRI ประเมิน และมักทำ radical nephrectomy เพราะไม่ต้องเก็บเนื้อไต · สไลด์หน้า 22 <b>\"Common in ESRD with acquired renal cystic disease\"</b> ลายมือ <b>\"∴ คนไข้ล้างไตต้องไป screening\"</b>",
wrong={
"A":"Chromophobe RCC ไม่สัมพันธ์กับ ESRD/ACKD แต่พบหลายก้อนสองข้างใน Birt–Hogg–Dubé · จะถูกถ้าชายอายุ 45 ไตทำงานปกติ มีตุ่ม fibrofolliculoma ที่หน้า เคยเป็น pneumothorax และพบก้อนไตทึบหลายก้อนสองข้าง",
"B":"Collecting duct carcinoma ไม่สัมพันธ์กับการล้างไต เป็นก้อนเดี่ยวแทรกซึมใน medulla ดุมาก · จะถูกถ้าชายอายุ 50 ไตทำงานปกติ มีก้อนกลางไตแทรกซึมโดยไตยังรูปร่างเดิม ต่อมน้ำเหลืองโตและปอดกระจายตั้งแต่แรก",
"D":"Renal medullary carcinoma สัมพันธ์กับ sickle cell trait/hemoglobinopathy ในคนอายุน้อย ไม่ใช่ ESRD · จะถูกถ้าชายผิวดำอายุ 20 ที่มี sickle cell trait มีปัสสาวะเป็นเลือดและก้อนแทรกซึมที่ medulla ไตขวา",
"E":"MiT translocation RCC สัมพันธ์กับเด็ก/วัยรุ่น และผู้ที่เคยได้เคมีบำบัด ไม่ใช่การล้างไตระยะยาว · จะถูกถ้าวัยรุ่นอายุ 16 ที่เคยรักษา neuroblastoma ด้วยเคมีบำบัด ตรวจพบก้อนไตทึบที่ผลย้อม TFE3 ติดในนิวเคลียส"},
trap="ถุงน้ำหลายใบในไตทำให้นึกถึงชนิดที่ 'มีถุงน้ำ' หรือคิดว่าไตที่ไม่ใช้แล้วไม่ต้องสนใจ — ไตฝ่อของคนล้างไตกลับเป็นแหล่งเกิด RCC ชนิด papillary หลายก้อน จึงต้อง screen · ตัวชี้คือ ESRD + ACKD",
summary=["ESRD + <b>acquired cystic kidney disease</b> → RCC เสี่ยงสูงขึ้นหลายเท่า · ชนิดเด่น = <b>papillary</b> (+ ACD-associated RCC ตาม WHO)","ACKD เพิ่มตามระยะล้างไต: ราวครึ่งหนึ่งหลัง 3–5 ปี · &gt;90% เมื่อนานเกิน 5–10 ปี · ไม่ขึ้นกับวิธีล้างไต","ก้อนมักหลายก้อนสองข้าง ผู้ป่วยไม่มีอาการ → <b>ตรวจภาพไตเดิมเป็นระยะ</b> ในผู้ล้างไตนานที่อายุคาดหมายดี","ช่วงสำคัญ: ก่อนขึ้นทะเบียนและหลังปลูกถ่ายไต (ยากดภูมิเพิ่มความเสี่ยง)","ก้อนทึบใน ACKD: CT/MRI → มักทำ radical nephrectomy (ไม่ต้องรักษาเนื้อไต)","Papillary: อันดับ 2 · hypovascular · multicentric"],
opinion="เห็นด้วยกับคำตอบ C ความมั่นใจปานกลาง-สูง — สไลด์หน้า 22 โยง papillary กับ ESRD + acquired renal cystic disease และลายมือให้ screen คนล้างไต · ข้อควรรู้: WHO Classification 5th ed. (2022) จัด ACD-associated RCC เป็นชนิดเฉพาะที่พบบ่อยที่สุดในไต ACKD จึงไม่ใส่เป็นช้อยและถามชนิดที่ 'over-represented' · การ screen ยังไม่มีรอบมาตรฐานสากล ให้พิจารณารายบุคคลตามอายุคาดหมาย",
mnemonic="<b>'ล้างไตนาน → ไตมีถุง → ปุ่ม (Papillary) งอก → ต้องส่อง'</b>",
guide="WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022) — Acquired cystic disease-associated RCC; Campbell-Walsh-Wein Urology 13th ed. (2025) — Renal cystic disease and malignant renal tumors; EAU Guidelines on Renal Cell Carcinoma 2025",
variants=["ผู้รับไตปลูกถ่ายมา 5 ปี ตรวจพบก้อนทึบ 2 cm ในไตเดิมที่ฝ่อ → RCC ในไตเดิม ทำ nephrectomy ไตเดิมข้างนั้น","ผู้ป่วยล้างไต 6 ปี ปวดหลังเฉียบพลัน Hb ลด CT เห็นเลือดออกรอบไตเดิม → ถุงน้ำ ACKD แตกมีเลือดออก ต้องหาก้อนที่ซ่อนอยู่ด้วย","ผู้ป่วย tuberous sclerosis ที่ไตวาย พบก้อนไตหลายก้อนที่มีไขมัน → angiomyolipoma ไม่ใช่ RCC จาก ACKD"])

# ---------- 38 ----------
mk(Q, 38, [22],
stem="A 66-year-old man has microscopic hematuria. Multiphase CT shows four well-circumscribed, homogeneous cortical masses, 1.5 to 3 cm, in both kidneys. They contain no fat and enhance by only about 25 HU in the nephrographic phase. He has normal renal function, no family history, and no extrarenal lesions. Which renal cell carcinoma subtype best fits these findings?",
opts=["Papillary RCC","Clear cell RCC","Chromophobe RCC","Collecting duct carcinoma","Multilocular cystic renal neoplasm"],
interp="ก้อนทึบหลายก้อนสองข้าง ขอบเรียบ เนื้อเดียว อยู่ cortex ไม่มีไขมัน และ <b>enhance น้อย</b> (~25 HU) → ถามชนิด RCC ที่เข้ากับภาพ ต้องรู้ลักษณะ vascularity และการกระจายตัวของแต่ละชนิด",
why="ภาพ CT ช่วยเดาชนิดได้จาก <b>ระดับการ enhance</b> และ<b>จำนวนก้อน</b> · <b>Papillary RCC</b> มี papillae ที่แกนหลอดเลือดน้อย → <b>hypovascular</b>: enhance น้อยและค่อย ๆ ขึ้น (เพิ่มเพียงหลักสิบ HU; ≥20 HU ถือว่า enhance จริงจึงเป็นก้อนทึบไม่ใช่ถุงน้ำ) เนื้อค่อนข้างเดียว ขอบเรียบ และ <b>multicentric/bilateral</b> บ่อยกว่าชนิดอื่น · Clear cell = enhance จัดไม่สม่ำเสมอใน corticomedullary phase (มัก &gt;100 HU) มีเนื้อตาย · Chromophobe = enhance ปานกลาง เนื้อเดียว อาจมี central scar · Collecting duct = ก้อนแทรกซึมกลางไต · ก้อนที่ enhance น้อยต้องแยกจาก hyperdense cyst (ไม่ enhance) และ lipid-poor AML (มักเป็นเนื้อเดียว enhance ได้) — CT แยกชนิดได้ไม่แน่นอน ชิ้นเนื้อหรือผ่าตัดเป็นตัวยืนยัน · ก้อนหลายก้อนสองข้างควรทำ nephron-sparing และพิจารณาตรวจพันธุกรรม · สไลด์หน้า 22 <b>\"Hypovascular , multicentric\"</b>",
wrong={
"B":"Clear cell RCC เป็นก้อน hypervascular enhance จัดและไม่สม่ำเสมอ มีเนื้อตาย/เลือดออก ส่วนใหญ่ก้อนเดียวในรายที่ไม่ใช่ VHL · จะถูกถ้าชายอายุ 60 มีก้อนเดี่ยว 7 cm ที่ enhance จัดเกิน 100 HU ใน corticomedullary phase มีเนื้อตายตรงกลาง และลิ่มใน renal vein",
"C":"Chromophobe RCC มักเป็นก้อนเดี่ยวขนาดใหญ่ เนื้อเดียว enhance ปานกลาง อาจมี central scar · จะถูกถ้าหญิงอายุ 55 มีก้อนเดี่ยว 8 cm ขอบเรียบ เนื้อเดียว enhance ระดับปานกลางและมีแผลเป็นตรงกลาง ไม่มีเนื้อตาย",
"D":"Collecting duct carcinoma เป็นก้อนเดี่ยวแทรกซึมใน medulla ขอบไม่ชัด ไตยังรูปร่างเดิม enhance น้อยเช่นกัน แต่ไม่ใช่ก้อนกลมขอบเรียบหลายก้อน · จะถูกถ้าชายอายุ 55 มีก้อนเดี่ยวแทรกซึมกลางไต enhance น้อย ไตไม่เสียรูป และต่อมน้ำเหลืองโตแล้ว",
"E":"Multilocular cystic renal neoplasm of low malignant potential เป็นก้อนถุงน้ำหลายช่องมีผนังกั้นบาง ไม่มีส่วนทึบ (Bosniak III) พยากรณ์ดีมาก · จะถูกถ้าชายอายุ 50 มีก้อนถุงน้ำเดี่ยวหลายช่อง ผนังกั้นบางที่ enhance ไม่มีก้อนทึบ"},
trap="คิดว่าก้อนหลายก้อนสองข้าง = hereditary = VHL = clear cell — แต่ clear cell enhance จัด · ก้อนที่ enhance น้อยแต่ ≥20 HU และหลายก้อนเข้ากับ papillary · ระวังสับสน 'enhance น้อย' กับ 'ไม่ enhance' (ถุงน้ำ)",
summary=["<b>Papillary = Hypovascular + Multicentric</b>: enhance น้อย ค่อย ๆ ขึ้น เนื้อเดียว ขอบเรียบ มักหลายก้อนสองข้าง","Clear cell: hypervascular enhance จัดไม่สม่ำเสมอ (corticomedullary &gt;100 HU) มีเนื้อตาย","Chromophobe: enhance ปานกลาง เนื้อเดียว ก้อนใหญ่ ± central scar","Collecting duct: แทรกซึมใน medulla ไตไม่เสียรูป ดุ","Enhancement: ≥20 HU = ก้อนทึบ · 10–20 HU = กำกวม · &lt;10 HU = ไม่ enhance","หลายก้อนสองข้าง → nephron-sparing + พิจารณาส่งตรวจพันธุกรรม (HPRC/VHL)"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจปานกลาง-สูง — สไลด์หน้า 22 ให้ papillary เป็น hypovascular, multicentric และรูป CT ในหน้าเดียวกันแสดงก้อนหลายก้อน enhance น้อยสองข้าง ตรงกับโจทย์ · ในชีวิตจริง CT แยกชนิด RCC ได้ไม่ 100% (EAU Guidelines on RCC 2025 ให้ยืนยันด้วยพยาธิ) แต่เมื่อเทียบในช้อยชุดนี้ papillary เข้ากับภาพที่สุด",
mnemonic="<b>'ปุ่มซีด หลายปุ่ม = Papillary' · ใส = แดงจัด</b>",
guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Diagnostic evaluation; Campbell-Walsh-Wein Urology 13th ed. (2025) — Evaluation of renal masses; Silverman SG et al. Bosniak Classification version 2019 (Radiology 2019;292:475)",
variants=["ก้อนไต 2 cm HU ก่อนฉีดสี 60 หลังฉีด 62 → hyperdense cyst ที่ไม่ enhance (Bosniak II) ไม่ใช่ก้อนทึบ","ก้อนไตเดี่ยวที่ HU ก่อนฉีด -30 ในบางส่วน → มีไขมันชัด = angiomyolipoma","ชายมีก้อนไต hypovascular หลายก้อนสองข้าง บิดาเป็นแบบเดียวกัน ไม่มีรอยโรคนอกไต → hereditary papillary RCC (MET) ส่งตรวจพันธุกรรม"])

save(Q, OUT)

# ---------- 39 ----------
mk(Q, 39, [23],
stem="A 50-year-old woman's nephrectomy shows large pale cells with sharp, plant-like cell borders and perinuclear halos. Which description fits?",
opts=["Clear cell RCC with aggressive course","Papillary RCC that is often multicentric","Oncocytoma with no malignant potential","Chromophobe RCC with good prognosis","Collecting duct carcinoma with poor prognosis"],
interp="เซลล์ใหญ่ซีด <b>ขอบเซลล์หนาชัดแบบเซลล์พืช</b> + <b>perinuclear halo</b> = chromophobe RCC → ถามชนิดพร้อมพยากรณ์ ต้องรู้ลักษณะจุลพยาธิประจำชนิดและเทียบพยากรณ์กับ RCC ชนิดอื่น/oncocytoma",
why="Chromophobe RCC (3–5%) กำเนิดจาก <b>intercalated cell</b> ของ collecting duct (ต้นกำเนิดเดียวกับ oncocytoma) · ลักษณะจุลพยาธิ: เซลล์ polygonal ขนาดใหญ่ ไซโทพลาสซึมซีดเป็นฝอย (microvesicles) <b>เยื่อหุ้มเซลล์หนาชัดคล้ายผนังเซลล์พืช</b> นิวเคลียสหยักแบบลูกเกด (raisinoid) มี<b>วงใสรอบนิวเคลียส</b> · ย้อมพิเศษ: <b>Hale colloidal iron ติดทั่วเซลล์</b> · CK7 ติดทั่ว (diffuse) ช่วยแยกจาก oncocytoma ที่ติดเป็นหย่อม · CD117 ติดทั้งคู่ · พันธุกรรมมีการขาดหลายโครโมโซม (1, 2, 6, 10, 13, 17) · ตาเปล่าเป็นก้อนเนื้อเดียวสีน้ำตาลอ่อน ขอบชัด · <b>พยากรณ์ดี</b>: ส่วนใหญ่พบระยะต้น CSS 5 ปีราว 90% กระจายน้อย แต่ถ้ามี sarcomatoid change หรือ necrosis พยากรณ์แย่ลง · ไม่ใช้ WHO/ISUP grade กับชนิดนี้ · พบหลายก้อนใน Birt–Hogg–Dubé · สไลด์หน้า 23 <b>\"Good prognosis\"</b> และลายมือ <b>\"~ oncocytoma\"</b>",
wrong={
"A":"Clear cell RCC เป็นรังเซลล์ใสในเครือข่ายหลอดเลือดฝอยบาง ขอบเซลล์บาง ไม่มี perinuclear halo ตาเปล่าสีเหลืองทองมีเลือดออก · จะถูกถ้าชิ้นเนื้อเป็นก้อนสีเหลืองทองมีเนื้อตาย และเซลล์ไซโทพลาสซึมใสเรียงเป็นรังล้อมด้วยหลอดเลือดฝอย",
"B":"Papillary RCC มีแกน fibrovascular เรียงเป็น papillae มี foamy macrophage และ psammoma body ไม่ใช่เซลล์ขอบหนาแบบพืช · จะถูกถ้าชิ้นเนื้อเป็นก้อนหลายก้อนที่มี papillae แกนหลอดเลือดบุด้วยเซลล์ลูกบาศก์ และมี foamy macrophage ในแกน",
"C":"Oncocytoma คล้าย chromophobe (ลายมือ '~ oncocytoma') แต่เซลล์เป็น eosinophilic granular จาก mitochondria ไม่มีขอบหนาแบบพืช ไม่มี halo ชัด CK7 ติดเป็นหย่อม ตาเปล่าสีมะฮอกกานี + central scar · จะถูกถ้าชิ้นเนื้อเป็นรังเซลล์กลมไซโทพลาสซึมแดงเป็นเม็ดใน stroma บวมน้ำ",
"E":"Collecting duct carcinoma เป็นท่อผิดรูป high grade ใน desmoplastic stroma ที่ medulla พยากรณ์แย่มาก ไม่ใช่เซลล์ซีดขอบชัด · จะถูกถ้าชิ้นเนื้อจากก้อนแทรกซึมกลางไตเป็นท่อและโพรงบุด้วยเซลล์ hobnail นิวเคลียสผิดรูปมาก ล้อมด้วยพังผืดหนา"},
trap="ลายมือ '~ oncocytoma' ทำให้เลือก oncocytoma — สองชนิดนี้คล้ายกันและมาจากเซลล์เดียวกัน แต่ plant cell + perinuclear halo + CK7 diffuse เป็นของ <b>chromophobe</b> ซึ่งยังเป็นมะเร็ง (พยากรณ์ดี) ไม่ใช่ benign",
summary=["<b>Chromophobe = plant cell + perinuclear halo + good prognosis</b>","กำเนิดจาก intercalated cell (เดียวกับ oncocytoma) · 3–5% ของ RCC","ย้อม: Hale colloidal iron ทั่วเซลล์ · CK7 diffuse (oncocytoma = patchy) · CD117 บวกทั้งคู่","ตาเปล่า: สีน้ำตาลอ่อน เนื้อเดียว ขอบชัด · oncocytoma: มะฮอกกานี + central scar","พยากรณ์: CSS 5 ปี ~90% · แย่ลงถ้ามี sarcomatoid/necrosis · ไม่ใช้ WHO/ISUP grade","หลายก้อนสองข้าง + fibrofolliculoma + pneumothorax → Birt–Hogg–Dubé"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 23 ให้ plant cell, perinuclear halo และ Good prognosis ครบ ตรงกับ WHO Classification 5th ed. (2022) · ลายมือ '~ oncocytoma' หมายถึงความคล้ายทางจุลพยาธิและต้นกำเนิด ไม่ได้แปลว่าเป็นโรคเดียวกัน — oncocytoma เป็น benign แต่ chromophobe ยังกระจายได้ส่วนน้อย จึงต้องผ่าตัดและติดตาม (EAU Guidelines on RCC 2025)",
mnemonic="<b>'Chromophobe = ต้นไม้ (plant cell) มีรัศมี (halo) อายุยืน (good prognosis)'</b>",
guide="WHO Classification of Tumours: Urinary and Male Genital Tumours 5th ed. (2022) — Chromophobe RCC; EAU Guidelines on Renal Cell Carcinoma 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
variants=["ชิ้นเนื้อ chromophobe RCC ที่มี sarcomatoid change 40% และต่อมน้ำเหลืองกระจาย → พยากรณ์แย่ ไม่ใช่ 'good prognosis' แบบทั่วไป","ชิ้นเนื้อเข็มของก้อนไตเป็นเซลล์ oncocytic CK7 ติดเป็นหย่อม ไม่มี halo → เข้าได้กับ oncocytoma พิจารณาเฝ้าดูได้ในผู้สูงอายุ","ชายมีตุ่มเล็กสีเนื้อที่หน้าและก้อนไตที่ผสมลักษณะ chromophobe กับ oncocytoma → hybrid oncocytic tumor ใน Birt–Hogg–Dubé"])

# ---------- 40 ----------
mk(Q, 40, [24, 's3'],
stem="A 64-year-old woman undergoes abdominal ultrasound for suspected gallstones, which reveals a 3.5-cm solid mass in the right kidney. She has no hematuria, flank pain, weight loss, or palpable mass, and her urinalysis is normal. Which statement best describes how renal cell carcinoma is detected today?",
opts=["Most are found incidentally on imaging done for other reasons","Most present with the classic triad of flank pain, hematuria and a mass","Most are detected through routine urine cytology screening","Most present first with symptoms of distant metastasis","Most are detected by a raised serum tumor marker"],
interp="หญิงไม่มีอาการ พบก้อนไตทึบจาก US ที่ทำเพื่อหานิ่ว = <b>incidentaloma</b> → ถามภาพรวมว่า RCC ปัจจุบันส่วนใหญ่ตรวจพบอย่างไร ต้องรู้การเปลี่ยนแปลงของ presentation ในยุคที่มี US/CT แพร่หลาย",
why="ไตอยู่ลึกใน retroperitoneum ก้อนจึงโตได้มากโดยไม่มีอาการ ปัจจุบัน <b>RCC มากกว่าครึ่ง (~50–60%) พบโดยบังเอิญ</b>จาก US/CT/MRI ที่ทำเพื่อเหตุอื่น ส่งผลให้เกิด <b>stage migration</b> — ก้อนเล็กลง (T1a ≤4 cm เพิ่มขึ้น) พยากรณ์ดีขึ้น และทำ <b>partial nephrectomy</b> ได้มากขึ้น · ในทางกลับกัน <b>classic triad</b> (flank pain + gross hematuria + palpable mass) พบเพียง <b>~6–10%</b> และบ่งว่าโรคลุกลามแล้ว (too-late triad) · paraneoplastic syndrome ~20–30% (HT, anemia, hypercalcemia, polycythemia, Stauffer) · ราว 15–20% มีการกระจายตั้งแต่วินิจฉัย · ไม่มี tumor marker ที่ใช้ได้ urine cytology ไม่ช่วย และไม่มีโครงการคัดกรอง RCC ในประชากรทั่วไป · ก้อนไตทึบที่พบโดยบังเอิญให้ตรวจต่อด้วย multiphase CT หรือ MRI · สไลด์หน้า 24 ไฮไลต์ <b>\"Asymptomatic\"</b> และชีทหน้า 3 <b>\"พบก้อนโดยบังเอิญจากการตรวจ IVP หรืออัลตราซาวนด์ หรือ CT scan หรือ MRI ที่ทำเพื่อตรวจอย่างอื่น\"</b>",
wrong={
"B":"Classic triad เป็นภาพของ RCC ระยะลุกลาม พบเพียง ~6–10% (สไลด์เรียก TOO LATE TRIAD) ชีทเก่าเขียน 67% ซึ่งผิด · ไม่มีสถานการณ์ใดที่ RCC ส่วนใหญ่มาด้วย triad ครบ เพราะแม้ยุคก่อนมี US/CT แพร่หลาย triad ครบก็พบเพียงส่วนน้อย (~10–15%)",
"C":"Urine cytology ไม่มีประโยชน์ใน RCC เพราะก้อนอยู่ในเนื้อไต ไม่หลุดเซลล์ลงทางเดินปัสสาวะ (ชีทก็ระบุว่าไม่มีประโยชน์) · ไม่มีสถานการณ์ใดที่มะเร็งส่วนใหญ่ตรวจพบจากการคัดกรองด้วย urine cytology เพราะไม่มีโครงการคัดกรองมะเร็งใดใช้วิธีนี้ แม้ urothelial CA ก็พบจาก hematuria",
"D":"อาการจากการกระจาย (ปวดกระดูก ไอเรื้อรัง) เป็นอาการนำส่วนน้อยของ RCC (ราว 15–20% กระจายตอนวินิจฉัย) ไม่ใช่ส่วนใหญ่ · จะถูกถ้าผู้ป่วยเป็น <b>carcinoma of unknown primary</b> ซึ่งตามนิยามพบจากรอยโรคที่กระจายแล้วโดยหาก้อนต้นกำเนิดไม่พบ",
"E":"RCC ไม่มี serum tumor marker ที่ใช้คัดกรองหรือวินิจฉัย · จะถูกถ้าชายอายุ 62 เป็น<b>มะเร็งต่อมลูกหมาก</b>ในประเทศที่คัดกรองด้วย PSA ซึ่งส่วนใหญ่ตรวจพบจาก PSA สูงขณะยังไม่มีอาการ (T1c)"},
trap="ท่องจากชีทเก่าว่า '67% มี triad' หรือจำภาพตำราคลาสสิกว่า RCC มาด้วยปวดเอว ปัสสาวะเลือด คลำก้อนได้ — ปัจจุบันกลับกัน: ส่วนใหญ่ไม่มีอาการ พบจาก imaging · triad = too late",
summary=["RCC ปัจจุบัน: <b>~50–60% incidental</b> จาก US/CT/MRI ที่ทำด้วยเหตุอื่น → ก้อนเล็กลง พยากรณ์ดีขึ้น (stage migration)","Classic triad = <b>too-late triad</b> · พบเพียง ~6–10% (ชีทเก่า 67% ผิด)","Paraneoplastic ~20–30%: HT · anemia · hypercalcemia · polycythemia · Stauffer · ไข้ น้ำหนักลด","กระจายตั้งแต่วินิจฉัย ~15–20%: ปวดกระดูก · ไอเรื้อรัง/ก้อนในปอด","ไม่มี tumor marker · urine cytology ไม่ช่วย · ไม่มีการคัดกรองในประชากรทั่วไป","ก้อนไตทึบ incidental → multiphase CT/MRI ± chest CT เพื่อ staging"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 24 วาง Asymptomatic ไว้เป็นข้อแรกและเรียก triad ว่า TOO LATE TRIAD ชีทหน้า 3 ก็มีหัวข้อพบโดยบังเอิญ ตรงกับ EAU Guidelines on RCC 2025 ที่ระบุว่า RCC มากกว่าครึ่งพบโดยบังเอิญ · แต่ชีทหน้า 3 เขียน '67% ของผู้ป่วยมีอาการครบ 3 อย่าง' และเรียก Virchow's triad ซึ่งผิด — ตัวเลขจริง ~6–10% และ Virchow's triad เป็นของการเกิดลิ่มเลือด",
mnemonic="<b>'RCC วันนี้: เจอเพราะ Scan ไม่ใช่เพราะ Symptom'</b>",
guide="EAU Guidelines on Renal Cell Carcinoma 2025 — Diagnostic evaluation: symptoms; Campbell-Walsh-Wein Urology 13th ed. (2025) — Malignant renal tumors; NCCN Guidelines Kidney Cancer v.2026",
variants=["ชายอายุ 55 ตรวจสุขภาพพบ Hb 18 g/dL ไม่สูบบุหรี่ ไม่มีโรคปอด → นึกถึง secondary polycythemia จาก EPO ของก้อนไต ทำ US ไต","ผู้ป่วยก้อนไตมีค่าตับผิดปกติ ไม่มีรอยโรคในตับ และค่าตับกลับปกติหลังตัดไต → Stauffer syndrome","ผู้ป่วยก้อนไตมีแคลเซียมสูงโดยไม่มีรอยโรคกระดูก → PTHrP จากก้อน (paraneoplastic)","หญิงอายุ 40 ตรวจ CT หาไส้ติ่งอักเสบพบก้อนไตทึบ 2 cm → ทำ multiphase CT/MRI ยืนยัน แล้วพิจารณา partial nephrectomy หรือ active surveillance ตามปัจจัยผู้ป่วย"])

save(Q, OUT)

# ===== แก้หลังตรวจอิสระ + ตัดความยาว (ผู้ตรวจอิสระ 8 ธ.ค. 2026 · ทับค่าหลัง mk · รันซ้ำได้) =====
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
# 31
_R(31, 'interp', 'ชายอายุ 58 อ้วน ความดันสูง', 'ชาย 58 ปี อ้วน HT')
_R(31, 'why', ' (ร่วมกับ CKD/ล้างไตนาน และ trichloroethylene จากงานอุตสาหกรรม)', '')
_S(31, 'opinion', "เห็นด้วยกับ E ความมั่นใจสูง — สไลด์หน้า 19 ระบุ tobacco RR 1.4–2.5 เพิ่มตาม cumulative dose/pack-year ตรงกับ EAU Guidelines on RCC 2025 ที่จัดบุหรี่ อ้วน ความดันสูง เป็นปัจจัยเสี่ยงที่ยืนยันแล้ว · อ้วนและ HT ใน stem ไม่ใช่ exposure ภายนอกและไม่อยู่ในช้อย จึงมีคำตอบเดียว · สไลด์ไม่ขัด guideline")
_R(31, 'variants', 'มีปัสสาวะเป็นเลือดไม่ปวด → นึกถึง urothelial CA ของกระเพาะปัสสาวะก่อน', 'ปัสสาวะเป็นเลือดไม่ปวด → นึกถึง urothelial CA ก่อน',
   'พบก้อนทึบเล็กในไตที่ฝ่อและมีถุงน้ำหลายใบ → RCC ที่สัมพันธ์กับ acquired cystic kidney disease', 'พบก้อนทึบเล็กในไตฝ่อที่มีถุงน้ำหลายใบ → RCC จาก acquired cystic kidney disease',
   'ผู้ป่วย RCC ที่ยังสูบบุหรี่หลังผ่าตัด → แนะนำเลิกบุหรี่ เพราะเป็นปัจจัยเสี่ยงเดียวในกลุ่มนี้ที่เลิกได้ทันทีและลดความเสี่ยงระยะยาว', 'ผู้ป่วย RCC ที่ยังสูบบุหรี่หลังผ่าตัด → แนะนำเลิกบุหรี่ เพราะเป็นปัจจัยเสี่ยงที่แก้ไขได้')
_R(31, 'wA', 'Aflatoxin (จาก Aspergillus ในถั่ว/ข้าวโพดที่เก็บชื้น)', 'Aflatoxin (จากเชื้อราในถั่วที่เก็บชื้น)', 'ชายอายุ 50 ที่เป็น HBV carrier', 'ชาย 50 ปีที่เป็น HBV carrier')
_R(31, 'wB', ' (เสริมฤทธิ์กับบุหรี่)', '')
_R(31, 'wC', 'ขณะที่กับมะเร็งเต้านมความเสี่ยงเพิ่มตามปริมาณแม้ดื่มน้อย', 'แต่เพิ่มความเสี่ยงมะเร็งเต้านมตามปริมาณ', 'ที่ดื่มไวน์วันละ 1–2 แก้วมานาน 20 ปี', 'ดื่มไวน์วันละ 1–2 แก้วมา 20 ปี')
_S(31, 'wD', "กาแฟถูก IARC (2016) จัดเป็น Group 3 (จัดไม่ได้ว่าก่อมะเร็ง) และสัมพันธ์กับมะเร็งตับและ endometrium ที่ต่ำลงด้วยซ้ำ · ไม่มีสถานการณ์ใดที่การดื่มกาแฟทุกวันเป็นปัจจัยเสี่ยงที่เพิ่มตามปริมาณของมะเร็ง เพราะความเสี่ยงจากเครื่องดื่มร้อนจัดมาจากอุณหภูมิ &gt;65°C ไม่ใช่ตัวกาแฟ")
# 32
_R(32, 'interp', 'hereditary RCC ชนิด VHL', 'VHL', 'แต่ละกลุ่มอาการ hereditary ให้ RCC ชนิดใด', 'กลุ่มอาการถ่ายทอดแต่ละแบบให้ RCC ชนิดใด')
_R(32, 'why', ' (EAU/NCCN ใช้ ≤46 ปีเป็นเกณฑ์ส่งตรวจพันธุกรรม)', '', '(autosomal dominant, ยีน <i>VHL</i> บน 3p25)', '(AD, 3p25)', ' (HIF-2α inhibitor, FDA 2021)', ' (HIF-2α inhibitor)')
_S(32, 'opinion', "เห็นด้วยกับ A ความมั่นใจสูง — hemangioblastoma + ก้อนไตทึบหลายก้อนสองข้าง + pancreatic cysts + ประวัติครอบครัว เข้าเกณฑ์ VHL ทางคลินิก และสไลด์หน้า 19 กำกับว่า VHL → most clear cell RCC ตรงกับ EAU Guidelines on RCC 2025 · EAU ใช้ 3-cm rule ใน VHL ซึ่งสไลด์ไม่ได้กล่าวถึง แต่ไม่ขัดกัน")
_R(32, 'wC', 'ซึ่งให้ก้อน chromophobe/hybrid oncocytic หลายก้อน ร่วมกับตุ่ม fibrofolliculoma ที่หน้า และถุงลมปอดแตกซ้ำ', 'ก้อน chromophobe/hybrid oncocytic หลายก้อน + fibrofolliculoma ที่หน้า + pneumothorax ซ้ำ', 'ชายอายุ 40', 'ชาย 40 ปี')
_R(32, 'wD', 'ก้อนแทรกซึมไม่มีขอบ เป็นเดี่ยว ข้างเดียว มักกระจาย', 'ก้อนเดี่ยวแทรกซึม มักกระจาย', 'ชายอายุ 55 มีก้อนแทรกซึมกลางไตข้างเดียวที่ไตยังรูปร่างเดิม enhance น้อย', 'ชาย 55 ปี มีก้อนเดี่ยวแทรกซึมกลางไต enhance น้อย')
_R(32, 'wE', ' (ขาด SMARCB1/INI1)', '', 'ก้อนเดี่ยวที่ medulla ข้างขวาบ่อย ลุกลามเร็วมาก ไม่ใช่ก้อนหลายก้อนสองข้าง', 'ก้อนเดี่ยวที่ medulla ลุกลามเร็วมาก ไม่ใช่หลายก้อนสองข้าง')
# 33
_R(33, 'why', ' (~90% ของมะเร็งเนื้อไตผู้ใหญ่)', '')
_S(33, 'opinion', "เห็นด้วยกับ E ความมั่นใจสูง — สไลด์หน้า 20 ให้ clear cell 70–80% ตรงกับ WHO Classification 5th ed. (2022) และ EAU Guidelines on RCC 2025 · สไลด์ใช้ชื่อเก่า 'Chromophobic' และ 'chromophilic' ปัจจุบันเรียก chromophobe และ papillary และ WHO 2022 เลิกแบ่ง papillary เป็น type 1/2 แล้ว")
_R(33, 'wA', 'และชิ้นเนื้อเป็นแกน fibrovascular มีเซลล์เรียงเป็น papillae พร้อม foamy macrophage', 'ชิ้นเนื้อเป็น papillae แกน fibrovascular มี foamy macrophage', 'ชายอายุ 60', 'ชาย 60 ปี')
_R(33, 'wC', ' ตอบสนองต่อ platinum chemo มากกว่า IO', '')
# 34
_R(34, 'why', '(trisomy 7/17, loss of Y; แบบถ่ายทอดเกี่ยวกับ <i>MET</i>)', '(trisomy 7/17; แบบถ่ายทอด = <i>MET</i>)')
_S(34, 'opinion', "เห็นด้วยกับ B ความมั่นใจสูง — สไลด์หน้า 20 ให้ papillary 10–15% เหนือ chromophobic 3–5% ตรงกับ WHO 2022 และ EAU Guidelines on RCC 2025 ที่ระบุ papillary เป็น non-clear cell ที่พบบ่อยที่สุด · 'chromophilic' บนสไลด์คือชื่อเก่าของ papillary — เจอคำนี้ให้รู้ว่าเป็นชนิดเดียวกัน")
# 35
_S(35, 'opinion', "เห็นด้วยกับ A ความมั่นใจสูง — สไลด์หน้า 21 ให้ Yellow, hypervascular และ Aggressive behavior ชีทหน้า 2 อธิบายสีเหลืองจากไขมันในเซลล์และการลุกลามหลอดเลือดดำ สอดคล้องกับ WHO 2022 และ EAU Guidelines on RCC 2025 · ชีทหน้า 2 ใช้ชื่อเก่า (hypernephroma, Grawitz's tumour) ซึ่งปัจจุบันไม่ใช้แล้ว")
_R(35, 'wB', 'ซึ่งหน้าตัดมักสีเหลืองขาวหรือน้ำตาล มี foamy macrophage และ papillae', 'หน้าตัดมักสีเหลืองขาวหรือน้ำตาล')
_R(35, 'wC', 'ซึ่งหน้าตัดสีน้ำตาลอ่อนเป็นเนื้อเดียว เซลล์ซีดแต่ขอบหนาชัด มี perinuclear halo ไม่ใช่', 'หน้าตัดสีน้ำตาลอ่อนเนื้อเดียว ไม่ใช่')
_R(35, 'wD', 'ซึ่งหน้าตัดสีน้ำตาลมะฮอกกานี เซลล์ไซโทพลาสซึมแดงเป็นเม็ด (mitochondria) ไม่ใช่สีเหลืองเซลล์ใส', 'เซลล์ไซโทพลาสซึมแดงเป็นเม็ด (mitochondria) ไม่ใช่เซลล์ใสสีเหลือง')
_R(35, 'wE', ' (หลอดเลือด + กล้ามเนื้อเรียบ + ไขมัน)', '')
# 36
_S(36, 'interp', "Metastatic clear cell RCC หลังผ่าตัด 18 เดือน มีอาการ (ปวดกระดูก ไอ) · IMDC เข้า 1 ข้อคือ Hb ต่ำ (KPS 80% และ &gt;1 ปีไม่เข้า) = intermediate → ถามการรักษา systemic บรรทัดแรก ต้องรู้ว่า clear cell RCC ตอบสนองต่อยากลุ่มใด")
_S(36, 'why', "Clear cell RCC <b>ดื้อต่อเคมีบำบัด</b> (MDR1 สูง, response &lt;5–10%) และ<b>ไม่ตอบสนองต่อฮอร์โมน</b> แต่มี 2 คุณสมบัติที่ใช้รักษา: (1) <b>immunogenic</b> — เคยตอบสนองต่อ IL-2/interferon และ (2) ขับเคลื่อนด้วย <b>VEGF</b> จาก VHL–HIF · บรรทัดแรกปัจจุบัน (EAU 2025, NCCN 2026) คือ <b>IO-based combination</b>: pembrolizumab + axitinib · pembrolizumab + lenvatinib · nivolumab + cabozantinib (ทุก IMDC risk) หรือ <b>nivolumab + ipilimumab</b> (intermediate/poor) — เพิ่ม overall survival เหนือ sunitinib · IMDC 6 ข้อ: KPS &lt;80% · วินิจฉัยถึงเริ่มยา &lt;1 ปี · Hb ต่ำ · Ca สูง · neutrophil สูง · platelet สูง (0 = favorable, 1–2 = intermediate, ≥3 = poor) · ผู้ป่วยในโจทย์มี 1 ข้อ (Hb ต่ำ) = intermediate · รอยโรคกระดูกเพิ่ม denosumab/zoledronic acid ± RT · สไลด์หน้า 21 <b>\"Response to immunotherapy and targeted therapy\"</b> ลายมือ <b>\"เพื่อควบคุมโรค\"</b>")
_S(36, 'opinion', "เห็นด้วยกับ A ความมั่นใจสูง — สไลด์หน้า 21 ให้ตอบสนองต่อ immunotherapy และ targeted therapy ลายมือ 'เพื่อควบคุมโรค' สื่อว่าคุมโรค ไม่ใช่หายขาด ตรงกับ EAU Guidelines on RCC 2025 และ NCCN Kidney Cancer 2026 ที่ให้ IO-based combination บรรทัดแรก · ชีทฉบับเก่า (2541) ให้ฮอร์โมนและ interferon ซึ่งล้าสมัยแล้ว")
_R(36, 'variants', 'ผู้ป่วย metastatic ccRCC ปวดกระดูกสันหลังและขาอ่อนแรงเฉียบพลัน → MRI ด่วน + dexamethasone + RT หรือผ่าตัดลดการกดไขสันหลัง', 'ผู้ป่วย metastatic ccRCC ปวดหลังและขาอ่อนแรงเฉียบพลัน → MRI ด่วน + dexamethasone + RT หรือผ่าตัด')
_R(36, 'wB', 'Platinum chemo ใช้ไม่ได้ผลใน clear cell RCC แต่เป็นบรรทัดแรกของ RCC ชนิดที่ไม่ใช่ clear cell บางชนิดที่มี biology คล้าย urothelium', 'Platinum chemo ไม่ได้ผลใน clear cell RCC แต่เป็นบรรทัดแรกของ non-clear cell บางชนิดที่คล้าย urothelium', 'ชายอายุ 55 ที่', 'ชาย 55 ปีที่')
_R(36, 'wD', ' · ฮอร์โมนนี้ได้ผลกับมะเร็งที่มี PR', '')
_R(36, 'wE', 'ได้ผลเฉพาะเซลล์ที่จับไอโอดีนได้ คือมะเร็งต่อมไทรอยด์ชนิด differentiated — เซลล์ไตไม่จับ', 'ได้ผลเฉพาะ differentiated thyroid cancer ที่จับไอโอดีน — เซลล์ไตไม่จับ')
# 37
_R(37, 'why', ' — ไม่เกี่ยวกับวิธีล้างไตหรือโรคต้นเหตุ', '', 'เพราะไตไม่ได้ใช้งานและผู้ป่วยมักไม่มีอาการ (hematuria แยกยาก) จึงควร', 'ผู้ป่วยมักไม่มีอาการ จึงควร',
   ' — ไม่มีรอบที่กำหนดเป็นสากล', '', 'ก้อนทึบที่พบใช้ CT/MRI ประเมิน และมักทำ', 'ก้อนทึบมักทำ')
_S(37, 'opinion', "เห็นด้วยกับ C ความมั่นใจปานกลาง-สูง — สไลด์หน้า 22 โยง papillary กับ ESRD + acquired renal cystic disease และลายมือให้ screen คนล้างไต · WHO 2022 แยก ACD-associated RCC เป็นชนิดเฉพาะที่พบบ่อยที่สุดในกลุ่มนี้ จึงไม่ใส่เป็นช้อยและถามชนิดที่ over-represented · การ screen ยังไม่มีรอบมาตรฐานสากล")
# 38
_R(38, 'why', ' — CT แยกชนิดได้ไม่แน่นอน ชิ้นเนื้อหรือผ่าตัดเป็นตัวยืนยัน', '')
_S(38, 'opinion', "เห็นด้วยกับ A ความมั่นใจปานกลาง-สูง — สไลด์หน้า 22 ให้ papillary เป็น hypovascular, multicentric และรูป CT หน้าเดียวกันแสดงก้อนหลายก้อน enhance น้อยสองข้าง ตรงกับโจทย์ · CT แยกชนิดได้ไม่ 100% (EAU Guidelines on RCC 2025 ให้ยืนยันด้วยพยาธิ) แต่ในช้อยชุดนี้ papillary เข้ากับภาพที่สุด")
_R(38, 'wB', 'ส่วนใหญ่ก้อนเดียวในรายที่ไม่ใช่ VHL', 'มักเป็นก้อนเดียว', 'ชายอายุ 60', 'ชาย 60 ปี')
_R(38, 'wD', 'enhance น้อยเช่นกัน แต่', 'enhance น้อย แต่', 'ชายอายุ 55', 'ชาย 55 ปี')
# 39
_S(39, 'opinion', "เห็นด้วยกับ D ความมั่นใจสูง — สไลด์หน้า 23 ให้ plant cell, perinuclear halo และ Good prognosis ครบ ตรงกับ WHO 2022 · ลายมือ '~ oncocytoma' หมายถึงคล้ายทางจุลพยาธิและต้นกำเนิด ไม่ใช่โรคเดียวกัน — oncocytoma เป็น benign แต่ chromophobe กระจายได้ส่วนน้อย จึงต้องผ่าตัดและติดตาม (EAU Guidelines on RCC 2025)")
_R(39, 'wC', "Oncocytoma คล้าย chromophobe (ลายมือ '~ oncocytoma') แต่", 'Oncocytoma คล้าย chromophobe แต่', ' ไม่มี halo ชัด', '')
# 40
_R(40, 'why', ' — ก้อนเล็กลง (T1a ≤4 cm เพิ่มขึ้น) พยากรณ์ดีขึ้น และทำ <b>partial nephrectomy</b> ได้มากขึ้น', ' — ก้อนเล็กลง พยากรณ์ดีขึ้น ทำ <b>partial nephrectomy</b> ได้มากขึ้น',
   ' (HT, anemia, hypercalcemia, polycythemia, Stauffer)', '')
_S(40, 'opinion', "เห็นด้วยกับ A ความมั่นใจสูง — สไลด์หน้า 24 วาง Asymptomatic เป็นข้อแรกและเรียก triad ว่า TOO LATE TRIAD ตรงกับ EAU Guidelines on RCC 2025 ที่ว่า RCC มากกว่าครึ่งพบโดยบังเอิญ · แต่ชีทหน้า 3 เขียน '67% ของผู้ป่วยมีอาการครบ 3 อย่าง' และเรียก Virchow's triads ซึ่งผิด — จริง ~6–10% และ Virchow's triad เป็นเรื่องลิ่มเลือด")
_R(40, 'variants', 'หญิงอายุ 40 ตรวจ CT หาไส้ติ่งอักเสบพบก้อนไตทึบ 2 cm → ทำ multiphase CT/MRI ยืนยัน แล้วพิจารณา', 'หญิงอายุ 40 ทำ CT หาไส้ติ่งอักเสบพบก้อนไตทึบ 2 cm → multiphase CT/MRI แล้วพิจารณา')
_R(40, 'wC', ' (ชีทก็ระบุว่าไม่มีประโยชน์)', '', 'ไม่หลุดเซลล์ลงทางเดินปัสสาวะ', 'ไม่หลุดเซลล์ลงปัสสาวะ')
save(Q, OUT)
# รอบ 2 ตัดเพิ่ม
_S(31, 'opinion', "เห็นด้วยกับ E ความมั่นใจสูง — สไลด์หน้า 19 ระบุ tobacco RR 1.4–2.5 เพิ่มตาม pack-year ตรงกับ EAU Guidelines on RCC 2025 (บุหรี่ อ้วน HT = ปัจจัยเสี่ยงยืนยันแล้ว) · อ้วนและ HT ใน stem ไม่ใช่ exposure และไม่อยู่ในช้อย จึงมีคำตอบเดียว · สไลด์ไม่ขัด guideline")
_R(31, 'variants', ' (IARC Group 1 สำหรับมะเร็งไต)', ' (IARC Group 1)')
_R(31, 'wA', 'เป็นสารก่อมะเร็งตับที่ความเสี่ยงเพิ่มตามปริมาณ', 'ก่อมะเร็งตับตามปริมาณ')
_S(31, 'wD', "กาแฟถูก IARC (2016) จัดเป็น Group 3 และสัมพันธ์กับมะเร็งตับและ endometrium ที่ต่ำลงด้วยซ้ำ · ไม่มีสถานการณ์ใดที่การดื่มกาแฟทุกวันเป็นปัจจัยเสี่ยงที่เพิ่มตามปริมาณของมะเร็ง เพราะความเสี่ยงของเครื่องดื่มร้อนมาจากอุณหภูมิ &gt;65°C ไม่ใช่ตัวกาแฟ")
_S(32, 'opinion', "เห็นด้วยกับ A ความมั่นใจสูง — hemangioblastoma + ก้อนไตหลายก้อนสองข้าง + pancreatic cysts + ประวัติครอบครัว เข้าเกณฑ์ VHL และสไลด์หน้า 19 กำกับ VHL → most clear cell RCC ตรงกับ EAU Guidelines on RCC 2025 · EAU ใช้ 3-cm rule ใน VHL ซึ่งสไลด์ไม่ได้กล่าวถึง แต่ไม่ขัดกัน")
_R(32, 'wC', 'Chromophobe RCC แบบถ่ายทอดพบใน', 'Chromophobe แบบถ่ายทอดพบใน', 'มีตุ่มสีเนื้อเล็ก ๆ ที่หน้า', 'มีตุ่มสีเนื้อที่หน้า')
_S(33, 'opinion', "เห็นด้วยกับ E ความมั่นใจสูง — สไลด์หน้า 20 ให้ clear cell 70–80% ตรงกับ WHO 2022 และ EAU Guidelines on RCC 2025 · สไลด์ใช้ชื่อเก่า 'Chromophobic' และ 'chromophilic' ปัจจุบันเรียก chromophobe และ papillary และ WHO 2022 เลิกแบ่ง papillary เป็น type 1/2 แล้ว")
_R(33, 'wA', 'มักเป็นก้อน hypovascular หลายก้อน และพบมากใน ESRD', 'มักเป็นก้อน hypovascular หลายก้อน')
_S(34, 'opinion', "เห็นด้วยกับ B ความมั่นใจสูง — สไลด์หน้า 20 ให้ papillary 10–15% เหนือ chromophobic 3–5% ตรงกับ WHO 2022 และ EAU Guidelines on RCC 2025 ที่ระบุ papillary เป็น non-clear cell ที่พบบ่อยที่สุด · 'chromophilic' บนสไลด์คือชื่อเก่าของ papillary")
_S(35, 'opinion', "เห็นด้วยกับ A ความมั่นใจสูง — สไลด์หน้า 21 ให้ Yellow, hypervascular และ Aggressive behavior ชีทหน้า 2 อธิบายสีเหลืองจากไขมันในเซลล์ สอดคล้องกับ WHO 2022 และ EAU Guidelines on RCC 2025 · ชีทหน้า 2 ใช้ชื่อเก่า (hypernephroma, Grawitz's tumour) ซึ่งปัจจุบันไม่ใช้แล้ว")
_R(35, 'wD', 'เรียงเป็นรังกลม', 'เป็นรังกลม')
_S(36, 'interp', "Metastatic clear cell RCC หลังผ่าตัด 18 เดือน มีอาการ · IMDC เข้า 1 ข้อคือ Hb ต่ำ (KPS 80% และ &gt;1 ปีไม่เข้า) = intermediate → ถามการรักษา systemic บรรทัดแรก ต้องรู้ว่า clear cell RCC ตอบสนองต่อยากลุ่มใด")
_R(36, 'why', 'แต่มี 2 คุณสมบัติที่ใช้รักษา: ', 'แต่ ', ' — เพิ่ม overall survival เหนือ sunitinib', ' — OS ดีกว่า sunitinib', ' · รอยโรคกระดูกเพิ่ม denosumab/zoledronic acid ± RT', '')
_S(36, 'opinion', "เห็นด้วยกับ A ความมั่นใจสูง — สไลด์หน้า 21 ให้ตอบสนองต่อ immunotherapy และ targeted therapy ลายมือ 'เพื่อควบคุมโรค' = คุมโรค ไม่ใช่หายขาด ตรงกับ EAU Guidelines on RCC 2025 และ NCCN Kidney 2026 (IO-based combination) · ชีทฉบับเก่า (2541) ให้ฮอร์โมนและ interferon ซึ่งล้าสมัย")
_R(36, 'wB', ' (gemcitabine + cisplatin หรือ carboplatin)', ' (gemcitabine + platinum)')
_S(37, 'opinion', "เห็นด้วยกับ C ความมั่นใจปานกลาง-สูง — สไลด์หน้า 22 โยง papillary กับ ESRD + acquired renal cystic disease ลายมือให้ screen คนล้างไต · WHO 2022 แยก ACD-associated RCC เป็นชนิดเฉพาะที่พบบ่อยที่สุดในกลุ่มนี้ จึงไม่ใส่ในช้อยและถามชนิดที่ over-represented · การ screen ยังไม่มีรอบมาตรฐาน")
_S(38, 'opinion', "เห็นด้วยกับ A ความมั่นใจปานกลาง-สูง — สไลด์หน้า 22 ให้ papillary เป็น hypovascular, multicentric และรูป CT หน้าเดียวกันเป็นก้อนหลายก้อน enhance น้อยสองข้าง · CT แยกชนิดได้ไม่ 100% (EAU Guidelines on RCC 2025 ให้ยืนยันด้วยพยาธิ) แต่ในช้อยชุดนี้ papillary เข้ากับภาพที่สุด")
_S(39, 'opinion', "เห็นด้วยกับ D ความมั่นใจสูง — สไลด์หน้า 23 ให้ plant cell, perinuclear halo และ Good prognosis ตรงกับ WHO 2022 · ลายมือ '~ oncocytoma' = คล้ายทางจุลพยาธิและต้นกำเนิด ไม่ใช่โรคเดียวกัน — oncocytoma benign แต่ chromophobe กระจายได้ส่วนน้อย ต้องผ่าตัดและติดตาม (EAU Guidelines on RCC 2025)")
_S(40, 'opinion', "เห็นด้วยกับ A ความมั่นใจสูง — สไลด์หน้า 24 วาง Asymptomatic เป็นข้อแรกและเรียก triad ว่า TOO LATE TRIAD ตรงกับ EAU Guidelines on RCC 2025 (มากกว่าครึ่งพบโดยบังเอิญ) · ชีทหน้า 3 เขียน '67%' และเรียก Virchow's triads ซึ่งผิด — จริง ~6–10% และ Virchow's triad เป็นเรื่องลิ่มเลือด")
_R(40, 'variants', 'ไม่สูบบุหรี่ ไม่มีโรคปอด → นึกถึง secondary polycythemia จาก EPO ของก้อนไต ทำ US ไต', 'ไม่สูบบุหรี่ ไม่มีโรคปอด → นึกถึง EPO จากก้อนไต ทำ US ไต')
_R(40, 'wC', 'แม้ urothelial CA ก็พบจาก hematuria', 'แม้ urothelial CA')
save(Q, OUT)
# รอบ 3
_R(31, 'wD', 'และสัมพันธ์กับมะเร็งตับและ endometrium ที่ต่ำลงด้วยซ้ำ', 'และสัมพันธ์กับมะเร็งตับที่ต่ำลง')
_R(32, 'opinion', ' ซึ่งสไลด์ไม่ได้กล่าวถึง แต่ไม่ขัดกัน', ' ซึ่งสไลด์ไม่ได้กล่าวถึง')
_R(32, 'wC', 'จะถูกถ้าชาย 40 ปี', 'จะถูกถ้าชาย 40 ปี', ' เคย pneumothorax 2 ครั้ง', ' pneumothorax 2 ครั้ง')
_R(35, 'opinion', ' ซึ่งปัจจุบันไม่ใช้แล้ว', ' ซึ่งเลิกใช้แล้ว')
_R(36, 'interp', 'Metastatic clear cell RCC หลังผ่าตัด 18 เดือน มีอาการ', 'Metastatic clear cell RCC หลังผ่าตัด 18 เดือน')
_R(36, 'opinion', 'ให้ตอบสนองต่อ immunotherapy และ targeted therapy ลายมือ', 'ให้ immunotherapy และ targeted therapy ลายมือ')
_R(37, 'opinion', 'จึงไม่ใส่ในช้อยและถามชนิดที่ over-represented', 'จึงไม่ใส่ในช้อย', ' · การ screen ยังไม่มีรอบมาตรฐาน', ' · การ screen ยังไม่มีรอบมาตรฐาน')
_R(38, 'opinion', ' (EAU Guidelines on RCC 2025 ให้ยืนยันด้วยพยาธิ)', ' (EAU 2025 ให้ยืนยันด้วยพยาธิ)')
_R(39, 'opinion', ' = คล้ายทางจุลพยาธิและต้นกำเนิด ไม่ใช่โรคเดียวกัน', ' = คล้ายทางจุลพยาธิและต้นกำเนิด', ' ต้องผ่าตัดและติดตาม', ' จึงต้องผ่าตัด')
_R(40, 'opinion', ' และ Virchow\'s triad เป็นเรื่องลิ่มเลือด', ' และ Virchow\'s triad เป็นของลิ่มเลือด', 'วาง Asymptomatic เป็นข้อแรกและ', 'วาง Asymptomatic ข้อแรกและ', ' (มากกว่าครึ่งพบโดยบังเอิญ)', ' (&gt;50% incidental)')
save(Q, OUT)
_R(36, 'opinion', ' ซึ่งล้าสมัย', ' (ล้าสมัย)', 'ความมั่นใจสูง — ', 'มั่นใจสูง — ')
_R(39, 'opinion', 'ความมั่นใจสูง — ', 'มั่นใจสูง — ')
save(Q, OUT)
