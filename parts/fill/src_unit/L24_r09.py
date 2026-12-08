import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r09.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 81, [41, 's6'],
 stem="""A 74-year-old man undergoes evaluation of hematuria and is diagnosed with urothelial carcinoma arising in the left renal pelvis. Which statement about this tumor type is correct?""",
 opts=["It accounts for the majority of urothelial carcinomas","It is more common in women than in men","It is unilateral in most patients","It usually presents in early childhood","It is more common in Black than in White patients"],
 interp="""ชายสูงอายุ มะเร็ง urothelial ที่กรวยไต = upper tract urothelial carcinoma (UTUC) → ถามระบาดวิทยา: UTUC พบน้อย (5–10%) ผู้สูงอายุ ชาย &gt; หญิง และส่วนใหญ่เป็นข้างเดียว""",
 why="""UTUC คือมะเร็ง urothelium <b>เหนือ ureterovesical junction</b> (renal pelvis, calyces, ureter) เป็นเพียง <b>5–10% ของ urothelial carcinoma</b> ทั้งหมด ที่เหลือ 90–95% อยู่ที่กระเพาะปัสสาวะ (EAU 2025) · พบสูงสุดช่วง <b>อายุ 70–90 ปี</b> · <b>ชายมากกว่าหญิงราว 2:1</b> · เกือบทั้งหมดเป็น<b>ข้างเดียว</b> — synchronous bilateral พบน้อยมาก และกลับเป็นซ้ำที่ upper tract อีกข้างเพียง <b>2–5%</b> ต่างจากกระเพาะปัสสาวะที่เกิดซ้ำได้ ~30% จาก field change และ seeding ลงล่าง · ราว 2 ใน 3 ของ UTUC เป็น invasive แล้วตอนวินิจฉัย (bladder 15–25%) เพราะผนัง renal pelvis และ ureter บางและมาช้า · สไลด์หน้า 41 <b>"5-10% of all urothelial tumors · Old age (70-90 years) · Male &gt; female (2:1) · White &gt; Black · Mostly unilateral"</b>""",
 wrong={
 "A":"""UTUC เป็นส่วนน้อยเพียง 5–10% ของ urothelial carcinoma — ส่วนใหญ่ 90–95% อยู่ที่กระเพาะปัสสาวะ ซึ่งมีพื้นผิวมากกว่าและสัมผัสปัสสาวะนานกว่า · จะถูกถ้าชายอายุ 68 ปีสูบบุหรี่ cystoscopy พบ papillary urothelial carcinoma ที่ผนังกระเพาะปัสสาวะ""",
 "B":"""UTUC พบในชายมากกว่าหญิงราว 2:1 (registry ของ EAU ชายราว 70%) จากการสูบบุหรี่และการสัมผัสสารเคมีจากอาชีพ · จะถูกถ้าหญิงอายุ 45 ปี CT พบก้อนไตที่มีไขมันชัดเจน เป็น sporadic angiomyolipoma ซึ่งพบในหญิงมากกว่าชายชัดเจน""",
 "D":"""UTUC เป็นโรคผู้สูงอายุ พบสูงสุดอายุ 70–90 ปี แทบไม่พบในเด็ก · จะถูกถ้าเด็กอายุ 3 ปีพ่อแม่คลำพบก้อนในท้องขณะอาบน้ำ ไม่มีอาการอื่น CT พบก้อนใหญ่จากเนื้อไต = Wilms tumor ซึ่งพบมากสุดช่วงอายุ 2–5 ปี""",
 "E":"""สไลด์ระบุ White &gt; Black และข้อมูล registry ในสหรัฐฯ ก็พบ UTUC ในคนผิวขาวมากกว่า · จะถูกถ้าชายผิวดำอายุ 62 ปี PSA สูงและ biopsy พบ prostate adenocarcinoma — มะเร็งต่อมลูกหมากพบในคนผิวดำมากกว่าคนผิวขาว อายุน้อยกว่าและเสียชีวิตมากกว่า"""},
 trap="""คนมักคิดว่ามะเร็ง urothelium ที่เป็น multifocal ต้องเป็นสองข้างบ่อย — ความจริงกระจายลงล่าง (กระเพาะปัสสาวะ ~30%) แต่ไปไตอีกข้างเพียง 2–5% · จำ: น้อย แก่ ชาย ข้างเดียว""",
 summary=[
 "UTUC = urothelial carcinoma เหนือ UVJ (renal pelvis, calyces, ureter) · 5–10% ของ urothelial carcinoma · bladder 90–95%",
 "อายุสูงสุด 70–90 ปี · ชาย:หญิง ~2:1 · White &gt; Black · ส่วนใหญ่ unilateral",
 "Field effect ลงล่าง: synchronous bladder cancer ~17% · bladder recurrence หลังรักษา ~30% (22–47%) · contralateral upper tract เพียง 2–5%",
 "~2 ใน 3 เป็น invasive ตอนวินิจฉัย (bladder 15–25%) เพราะผนังบางและมาช้า",
 "ปัจจัยเสี่ยงที่ต้องถามต่อ: smoking · aromatic amines · aristolochic acid · phenacetin · Lynch syndrome",
 "ชีทหน้า 6 เขียน '10-15% ของมะเร็งของไตในผู้ใหญ่' — ตัวหารคนละแบบกับสไลด์ (ของมะเร็งไต ไม่ใช่ของ urothelial tumors) ตอบตามสไลด์ 5–10% ของ urothelial tumors"],
 opinion="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 41 เขียน Mostly unilateral ตรงตัว และตัวเลข 5–10%, อายุ 70–90, 2:1 ตรงกับ EAU Guidelines on UTUC 2025 (contralateral recurrence 2–5%) · จุดต่าง: ชีทหน้า 6 (ฉบับเก่า) ว่าพบ 10–15% ของมะเร็งไตในผู้ใหญ่ ซึ่งใช้ตัวหารคนละแบบ ไม่ควรนำมาตอบสัดส่วนของ urothelial tumors""",
 mnemonic="""<b>'น้อย-แก่-ชาย-ข้างเดียว'</b> = 5–10% · 70–90 ปี · 2:1 · unilateral""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Epidemiology, aetiology and pathology; Campbell-Walsh-Wein Urology 13th ed. (2025) — Urothelial Tumors of the Upper Urinary Tract and Ureter""",
 variants=[
 "หญิงอายุ 58 ปีกินสมุนไพรจีนลดน้ำหนักที่มี Aristolochia มานาน มีไตเสื่อมและ hematuria → aristolochic acid nephropathy เสี่ยง UTUC (ผู้หญิงพบมากกว่า) ต้องตรวจ upper tract + cystoscopy",
 "ชายอายุ 64 ปีเป็น high-risk NMIBC ที่ trigone ร่วมกับ CIS → ตรวจ upper tract ด้วย CTU ตอนวินิจฉัยและเป็นระยะ เพราะ UTUC เกิดตามมาได้",
 "ชายอายุ 66 ปีมะเร็ง urothelial ที่ ureter ส่วนล่าง CT เห็นผนังหนาและไขมันรอบท่อไตขุ่น → UTUC มักเป็น invasive ตอนพบ ต้อง staging CT ทรวงอก-ช่องท้องก่อนผ่าตัด"])

mk(Q, 82, [42, 's6'],
 stem="""A 65-year-old smoker working in dye manufacturing has hematuria and a renal pelvic mass. Which carcinogen group links both exposures?""",
 opts=["Aristolochic acid","Aflatoxin","Vinyl chloride","Aromatic amines","Asbestos fibers"],
 interp="""ชายสูบบุหรี่ ทำงานโรงงานผลิตสีย้อม มี hematuria + ก้อนใน renal pelvis = UTUC → ถามกลุ่มสารก่อมะเร็งที่เป็นตัวร่วมของทั้งบุหรี่และสีย้อม ต้องรู้ว่าทั้งสองเป็นแหล่งของ aromatic amines""",
 why="""Aromatic amines (<b>benzidine, 2-naphthylamine, 4-aminobiphenyl</b>) เป็นสารก่อมะเร็งหลักของ urothelium ทั้งระบบ — ถูกเปลี่ยนที่ตับแล้วขับทางปัสสาวะ ปล่อย <b>reactive metabolite</b> ที่จับ DNA ของ urothelium (DNA adduct) โดยตรง จึงก่อมะเร็งได้ทุกจุดที่ปัสสาวะสัมผัส ตั้งแต่กรวยไตถึงกระเพาะปัสสาวะ · <b>ควันบุหรี่</b> มี 4-aminobiphenyl และ 2-naphthylamine จึงเป็นปัจจัยเสี่ยงสำคัญที่สุดที่แก้ได้ของ UTUC (<b>RR 2.5–7</b> ตาม EAU 2025) และเพิ่มตาม pack-year · อาชีพที่สัมผัส <b>สีย้อม ยาง สิ่งทอ หนัง และอุตสาหกรรมเคมี</b> เสี่ยงจาก benzidine-based dyes โดยมี latency หลายสิบปี · ปัจจัยอื่นในสไลด์: phenacetin, arsenic, Lynch syndrome · สไลด์หน้า 42 <b>"Smoking (RR = 2-6) · Chemical dye · Analgesic : phenacetin · Arsenic, aromatic hydrocarbons"</b>""",
 wrong={
 "A":"""Aristolochic acid (สมุนไพรจีนบางชนิด และข้าวสาลีปนเปื้อนแถบ Balkan) ก่อ UTUC จริง แต่ไม่ได้มาจากบุหรี่หรือสีย้อม · จะถูกถ้าหญิงชาวนาแถบ Balkan กินขนมปังจากข้าวสาลีปนเมล็ด Aristolochia ร่วมกับยาสมุนไพรจีนลดน้ำหนัก มีไตเสื่อมและก้อนใน renal pelvis""",
 "B":"""Aflatoxin จากเชื้อรา Aspergillus ในถั่วลิสงและข้าวโพดที่เก็บในที่ชื้น ก่อ hepatocellular carcinoma ไม่เกี่ยวกับ urothelium · จะถูกถ้าชายชาวนาเป็นพาหะ HBV กินถั่วลิสงขึ้นราและข้าวโพดจากยุ้งชื้นเป็นประจำ แล้วตรวจพบก้อนในตับร่วมกับ AFP สูง""",
 "C":"""Vinyl chloride ในอุตสาหกรรมพลาสติก PVC ก่อ hepatic angiosarcoma ไม่ใช่มะเร็ง urothelium · จะถูกถ้าชายที่ทำความสะอาดถังปฏิกรณ์ polymerization และควบคุมเครื่องขึ้นรูปท่อ PVC มานาน 20 ปี มีก้อนในตับที่เลือดออกง่าย biopsy เป็น angiosarcoma""",
 "E":"""Asbestos ก่อ malignant mesothelioma และมะเร็งปอด (เสริมฤทธิ์กับบุหรี่) ไม่ใช่ urothelial carcinoma · จะถูกถ้าชายที่เคยทำงานติดฉนวนในอู่ต่อเรือและซ่อมผ้าเบรกรถยนต์ มีน้ำในเยื่อหุ้มปอดข้างเดียว CT เห็น pleural plaque และเยื่อหุ้มปอดหนาเป็นก้อน"""},
 trap="""มักเลือก aristolochic acid เพราะจำได้ว่าเป็น 'สารเฉพาะของ UTUC' — แต่โจทย์ให้บุหรี่ + สีย้อม ตัวร่วมคือ aromatic amines ส่วน aristolochic acid ต้องมีประวัติสมุนไพรจีนหรืออยู่แถบ Balkan""",
 summary=[
 "บุหรี่ + สีย้อม = aromatic amines (benzidine, 2-naphthylamine, 4-aminobiphenyl) → DNA adduct ทั่ว urothelium",
 "Smoking = ปัจจัยเสี่ยงสำคัญที่สุดที่แก้ได้ · RR 2.5–7 (EAU 2025) · สไลด์ 2–6 · เพิ่มตาม pack-year",
 "อาชีพเสี่ยง: dye · rubber · textile · leather · chemical · latency หลายสิบปี",
 "Aristolochic acid: สมุนไพรจีน + Balkan endemic nephropathy · ผู้หญิงพบมากกว่า · arsenic ในน้ำบาดาล (ไต้หวัน ชิลี)",
 "Phenacetin → analgesic nephropathy + papillary necrosis + UTUC (ยาเลิกใช้แล้ว)",
 "Hereditary: Lynch syndrome (MSH2 มากสุด) · UTUC เป็นมะเร็งอันดับ 3 ของ Lynch",
 "สไลด์หน้า 42 ไฮไลต์ Smoking, Chemical dye, Lynch syndrome · ชีทหน้า 6 'phenacetin และอาจพบร่วมกับนิ่วในไต'"],
 opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 42 ไฮไลต์ทั้ง Smoking และ Chemical dye ซึ่งกลไกร่วมคือ aromatic amines (IARC, EAU Guidelines on UTUC 2025) · จุดต่าง: สไลด์ให้ RR บุหรี่ 2–6 ส่วน EAU 2025 ให้ 2.5–7 · สไลด์เขียน 'aromatic hydrocarbons' ซึ่งเป็นสารคนละกลุ่ม สารในสีย้อมที่หลักฐานแน่นคือ aromatic amines""",
 mnemonic="""<b>'Amine อยู่ใน Smoke และ Dye'</b> — บุหรี่กับสีย้อมพาสาร amine ลงปัสสาวะไปทั้งท่อ""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Risk factors; IARC Monographs Volume 100F (2012) — Chemical agents and related occupations; Campbell-Walsh-Wein Urology 13th ed. (2025)""",
 variants=[
 "ชายอายุ 62 ปีเลิกบุหรี่ 10 ปี เคยทำงานโรงงานยาง microscopic hematuria &gt;25 RBC/HPF → high-risk ตาม AUA/SUFU ทำ cystoscopy + CT urography",
 "หญิงอายุ 55 ปีเคยกินยาแก้ปวดผสม phenacetin ทุกวันหลายปี มี papillary necrosis และไตเสื่อม → เสี่ยง UTUC ต้องสืบค้นทันทีเมื่อมี hematuria",
 "ชายอายุ 72 ปีชาวไต้หวันดื่มน้ำบาดาลที่มี arsenic สูงมานาน มี hematuria และ filling defect ที่ ureter → arsenic เป็นปัจจัยเสี่ยงของ UTUC ในพื้นที่นั้น"])

mk(Q, 83, [42],
 stem="""A 52-year-old woman has urothelial carcinoma of the right renal pelvis. Her father had colon cancer at age 45, and her sister had endometrial cancer at age 48. Which hereditary condition is most likely?""",
 opts=["Li-Fraumeni syndrome","Von Hippel-Lindau disease","Familial adenomatous polyposis","Birt-Hogg-Dubé syndrome","Lynch syndrome"],
 interp="""หญิงอายุ &lt;60 เป็น UTUC + พ่อเป็น colon cancer อายุ 45 + น้องสาวเป็น endometrial cancer อายุ 48 → ถามกลุ่มอาการทางพันธุกรรม: UTUC อยู่ใน spectrum ของ Lynch ใช้เกณฑ์ Amsterdam II""",
 why="""Lynch syndrome เป็น autosomal dominant จาก germline mutation ของยีน <b>mismatch repair (MMR)</b> — MLH1, <b>MSH2</b>, MSH6, PMS2 → ซ่อม DNA ไม่ได้ เกิด <b>microsatellite instability</b> · มะเร็งใน spectrum: colorectal และ endometrium พบบ่อยสุด ตามด้วย <b>UTUC เป็นอันดับ 3</b> · UTUC ใน Lynch ส่วนใหญ่เกิดในพาหะ <b>MSH2</b> และ MSH6 อายุน้อยกว่า sporadic และสัดส่วนผู้หญิงสูงขึ้น · EAU 2025 พบ germline MMR mutation ได้ถึง ~9% ของผู้ป่วย UTUC จึงแนะนำ<b>ซักประวัติครอบครัวตาม modified Amsterdam II ทุกราย</b> และตรวจ germline เมื่อสงสัย · ครอบครัวในโจทย์ครบ Amsterdam II: ญาติ ≥3 คนเป็นมะเร็งใน spectrum · หนึ่งคนเป็น first-degree ของอีกสองคน · ≥2 รุ่นติดกัน · ≥1 คนวินิจฉัยก่อนอายุ 50 · ผลต่อการดูแล: colonoscopy ทุก 1–2 ปีและตรวจยีนญาติ · สไลด์หน้า 42 <b>"Hereditary : Lynch syndrome"</b> ลายมือเหนือคำ Lynch <b>"colorectal CA"</b>""",
 wrong={
 "A":"""Li-Fraumeni (TP53) ให้ sarcoma มะเร็งเต้านมอายุน้อย brain tumor และ adrenocortical carcinoma — colorectal, endometrial และ UTUC ไม่ใช่แกนของโรค · จะถูกถ้าหญิงอายุ 30 ปีเป็นมะเร็งเต้านม ลูกชายเป็น adrenocortical carcinoma ตอน 2 ขวบ และพี่ชายเป็น osteosarcoma""",
 "B":"""VHL ให้ clear cell RCC หลายก้อนสองข้าง hemangioblastoma ของสมองน้อยและจอตา และ pheochromocytoma — มะเร็งไตเป็น RCC ไม่ใช่ urothelial · จะถูกถ้าชายอายุ 32 ปีมี clear cell RCC หลายก้อนทั้งสองไต ร่วมกับ retinal hemangioblastoma และแม่เคยผ่าตัด pheochromocytoma""",
 "C":"""FAP (APC) มี adenomatous polyp เป็นร้อยถึงพันก้อนตั้งแต่วัยรุ่น ไม่มี endometrial cancer หรือ UTUC เป็นแกน และ Amsterdam II ต้องตัด FAP ออก · จะถูกถ้าชายอายุ 22 ปีถ่ายเป็นเลือด colonoscopy พบ polyp &gt;100 ก้อน และพ่อเป็นมะเร็งลำไส้ตอนอายุ 38""",
 "D":"""Birt-Hogg-Dubé (FLCN) ให้ chromophobe หรือ oncocytic RCC, fibrofolliculoma ที่หน้า และ lung cyst กับ pneumothorax — ไม่ใช่ urothelial · จะถูกถ้าชายอายุ 45 ปีมีตุ่มสีเนื้อหลายตุ่มที่หน้า เคย pneumothorax ซ้ำ และ CT พบ RCC หลายก้อนทั้งสองข้าง"""},
 trap="""มะเร็งไต + ญาติเป็นมะเร็ง ชวนนึก VHL หรือ BHD — ตัวแยกคือชนิดเนื้องอก: urothelial carcinoma ของกรวยไต + colorectal + endometrial อายุน้อย = Lynch ไม่ใช่ hereditary RCC""",
 summary=[
 "UTUC + ญาติเป็น colorectal หรือ endometrial cancer อายุน้อย = Lynch syndrome (MMR: MLH1, MSH2, MSH6, PMS2)",
 "UTUC = มะเร็งอันดับ 3 ของ Lynch (หลัง colorectal และ endometrium) · ส่วนใหญ่ในพาหะ MSH2 และ MSH6",
 "EAU 2025: germline MMR mutation ถึง ~9% ของ UTUC · ซักประวัติครอบครัวตาม modified Amsterdam II ทุกราย (strong) · ตรวจ germline เมื่อสงสัย",
 "Amsterdam II (3-2-1): ญาติ ≥3 คนเป็นมะเร็งใน spectrum · ≥2 รุ่น · ≥1 คนอายุ &lt;50 · ตัด FAP ออก",
 "สัญญาณเตือนเพิ่ม: UTUC อายุ &lt;60 · เคยเป็นมะเร็งใน spectrum ของ Lynch มาก่อน",
 "ผลต่อการดูแล: colonoscopy ทุก 1–2 ปี · คัดกรอง endometrium · ตรวจยีนญาติ · เฝ้าระวัง upper tract อีกข้าง"],
 opinion="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ครอบครัวในโจทย์ครบ Amsterdam II และสไลด์หน้า 42 ไฮไลต์ Lynch syndrome พร้อมลายมือ colorectal CA · สไลด์จัด Lynch เป็นเพียงปัจจัยเสี่ยง ขณะที่ EAU Guidelines on UTUC 2025 ให้ซักประวัติครอบครัวทุกราย (strong) ตรวจ germline เมื่อสงสัย และเสนอตรวจ MMR หรือ MSI แม้ไม่สงสัย (weak)""",
 mnemonic="""<b>'Lynch = ลำไส้ มดลูก แล้วกรวยไต'</b> (อันดับ 1-2-3) · ยีนเด่นของ UTUC = <b>MSH2</b>""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Lynch syndrome and hereditary UTUC; NCCN Guidelines Genetic/Familial High-Risk Assessment: Colorectal, Endometrial, and Gastric 2025""",
 variants=[
 "ชายอายุ 48 ปีเป็น UTUC เคยผ่าตัดมะเร็งลำไส้ใหญ่ด้านขวาตอนอายุ 41 → personal history ของมะเร็งใน spectrum + อายุ &lt;60 ส่งตรวจ germline MMR และย้อม IHC ของชิ้นเนื้อ",
 "ญาติสายตรงที่ตรวจพบ MSH2 mutation โดยยังไม่มีอาการ → เริ่ม colonoscopy อายุ 20–25 ปี ทำซ้ำทุก 1–2 ปี และพิจารณาตรวจปัสสาวะเพื่อเฝ้าระวัง urinary tract",
 "ผู้ป่วย UTUC อายุ 78 ปีไม่มีประวัติมะเร็งในครอบครัว → ยังต้องซักประวัติตาม Amsterdam II และอาจเสนอ IHC MMR ของชิ้นเนื้อ (EAU weak) แม้โอกาสเป็น Lynch ต่ำ"])
save(Q, OUT)

mk(Q, 84, [43, 's7'],
 stem="""A 70-year-old retired man is referred after urothelial carcinoma of the left renal pelvis is confirmed. Among patients with this disease, which presenting feature is most common?""",
 opts=["Flank pain from ureteral obstruction","Palpable abdominal mass","Incidental finding on imaging for another reason","Painless scrotal swelling","Microscopic or gross hematuria"],
 interp="""ชายสูงอายุ ยืนยันแล้วว่าเป็น UTUC ที่กรวยไต → ถามอาการนำที่พบบ่อยที่สุด: hematuria (microscopic หรือ gross) ส่วนปวดสีข้างและก้อนเป็นอาการรองจากการอุดตัน""",
 why="""UTUC งอกจาก urothelium ที่บุผิวด้านในของ collecting system ก้อน papillary มีหลอดเลือดเปราะ ผิวหลุดง่าย จึงมี<b>เลือดออกเข้าลำปัสสาวะโดยตรงตั้งแต่ก้อนยังเล็ก</b> — <b>hematuria เป็นอาการที่พบบ่อยที่สุด</b> (ราว 70–80%) อาจเป็น microscopic หรือ gross มักเป็นแบบ <b>painless</b> และเป็นพัก ๆ · <b>Flank pain</b> พบรองลงมา <b>20–32%</b> (EAU 2025) เกิดจาก<b>ก้อนหรือลิ่มเลือดอุดทาง</b> — clot อุดเฉียบพลันให้ปวดบิดแบบ colic เหมือนนิ่ว ก้อนอุดค่อยเป็นค่อยไปให้ปวดตื้อจาก distension · ก้อนที่คลำได้ส่วนใหญ่คือไตที่บวมจาก hydronephrosis · อาการ systemic (น้ำหนักลด เบื่ออาหาร ไข้ ปวดกระดูก ไอ) บ่งการแพร่กระจาย และผู้ที่มีอาการก่อนผ่าตัดมีพยากรณ์แย่กว่า · สไลด์หน้า 43 <b>"Hematuria : microscopic / gross ---most common"</b>""",
 wrong={
 "A":"""Flank pain พบเพียง 20–32% ของ UTUC เกิดเมื่อก้อนหรือ clot อุดทาง จึงเป็นอาการรอง · จะถูกถ้าชายอายุ 35 ปีปวดบิดสีข้างร้าวลงขาหนีบทันที NCCT พบนิ่ว 5 mm ที่ distal ureter — อาการนำที่พบบ่อยที่สุดของ ureteral stone คือ flank pain จาก obstruction""",
 "B":"""ก้อนคลำได้ใน UTUC พบน้อย และมักเป็นไตที่บวมน้ำจาก hydronephrosis มากกว่าตัวก้อนมะเร็ง · จะถูกถ้าเด็กอายุ 3 ปีพ่อแม่คลำพบก้อนในท้องขณะอาบน้ำ ไม่มีอาการอื่น CT พบก้อนจากเนื้อไต — อาการนำที่พบบ่อยที่สุดของ Wilms tumor คือ abdominal mass ที่ไม่มีอาการ""",
 "C":"""UTUC ส่วนน้อยพบโดยบังเอิญ เพราะเลือดออกตั้งแต่ก้อนเล็ก ผู้ป่วยส่วนใหญ่จึงมาด้วย hematuria ก่อน · จะถูกถ้าชายอายุ 58 ปีตรวจ US ช่องท้องเพื่อดูนิ่วในถุงน้ำดีแล้วพบก้อนในเนื้อไต 3 cm ที่ CT เข้าได้กับ RCC — ปัจจุบัน RCC มากกว่าครึ่งพบแบบ incidental""",
 "D":"""ก้อนอัณฑะไม่เจ็บไม่ใช่อาการของ UTUC แต่เป็นอาการนำที่พบบ่อยที่สุดของ testicular germ cell tumor · จะถูกถ้าชายอายุ 28 ปีคลำพบก้อนแข็งในอัณฑะขวาที่ไม่เจ็บมา 2 เดือน US พบก้อน hypoechoic ในเนื้ออัณฑะ"""},
 trap="""Hematuria ที่มากับ clot colic ทำให้ผู้ป่วยจำได้แต่อาการปวด จึงชวนเลือก flank pain — แต่ปวดพบเพียง 20–32% และเกิดหลังมีเลือดออกหรืออุดตันแล้ว ส่วน hematuria พบ 70–80% และมักเป็นอาการแรก""",
 summary=[
 "อาการที่พบบ่อยที่สุดของ UTUC = hematuria (microscopic หรือ gross) ~70–80% · มักเป็น painless และเป็นพัก ๆ",
 "Flank pain 20–32% (EAU 2025): clot หรือก้อนอุดเฉียบพลัน → colic · อุดช้า → ปวดตื้อจาก distension",
 "Abdominal mass = ไต hydronephrosis มากกว่าตัวก้อน · azotemia เมื่ออุดสองข้างหรือมีไตข้างเดียว",
 "Systemic symptoms (น้ำหนักลด ไข้ ปวดกระดูก ไอ) → หา metastasis · มีอาการก่อนผ่าตัด = พยากรณ์แย่",
 "Gross hematuria ในผู้ใหญ่ = ต้องตรวจทั้ง upper tract (CT urography) และ bladder (cystoscopy)",
 "ชีทหน้า 7 'ปัสสาวะเป็นเลือดโดยไม่มีอาการปวดคืออาการสำคัญ' · กลุ่มที่มีนิ่วร่วมมาด้วยอาการนิ่วและวินิจฉัยพลาดง่าย"],
 opinion="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 43 เขียน Hematuria …most common เป็นตัวแดง ตรงกับ EAU Guidelines on UTUC 2025 (haematuria พบบ่อยที่สุด flank pain 20–32%) · ชีทหน้า 7 สอดคล้องกัน และเตือนกลุ่มที่มีนิ่วร่วมซึ่งอาจมาด้วยอาการนิ่วจนวินิจฉัยพลาด""",
 mnemonic="""<b>'UTUC เลือดมาก่อน ปวดตามหลัง'</b> — hematuria first · pain = clot หรือ obstruction""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Diagnosis: symptoms; Campbell-Walsh-Wein Urology 13th ed. (2025) — Urothelial Tumors of the Upper Urinary Tract and Ureter""",
 variants=[
 "ชายอายุ 62 ปีปัสสาวะมีลิ่มเลือดยาวคล้ายไส้เดือนร่วมกับปวดบิดสีข้างซ้าย → ลิ่มยาวบ่งว่าเลือดมาจาก upper tract (หล่อเป็นรูปท่อไต) ต้องทำ CT urography",
 "หญิงอายุ 65 ปีกิน warfarin INR 2.5 มี gross hematuria → ยาต้านการแข็งตัวของเลือดในระดับรักษาไม่ได้อธิบายเลือดออก ต้องสืบค้นหามะเร็งเหมือนผู้ป่วยทั่วไป",
 "ชายอายุ 70 ปีมีนิ่วเขากวางในกรวยไตมา 20 ปี ปวดมากขึ้นและมีเลือดออกต่อเนื่อง → นึกถึง squamous cell carcinoma ของกรวยไตที่ซ่อนอยู่หลังอาการนิ่ว"])

mk(Q, 85, [43, 's7'],
 stem="""A 68-year-old man with ureteral urothelial carcinoma has a palpable flank mass. What most likely produces the mass?""",
 opts=["Tumor bulk invading the renal parenchyma","Hydronephrosis from ureteral blockage","Retroperitoneal nodal metastasis","Perinephric hematoma from tumor bleeding","A synchronous renal cell carcinoma"],
 interp="""ชายสูงอายุ มะเร็ง urothelial ที่ ureter + คลำก้อนได้ที่สีข้าง → ถามกลไกการเกิดก้อน ต้องรู้ว่าก้อนในท่อไตเล็กและลึกเกินจะคลำได้ สิ่งที่คลำได้คือไตที่บวมจากการอุดตัน (hydronephrosis)""",
 why="""ก้อน UTUC ใน ureter มักมีขนาดเพียงไม่กี่เซนติเมตร อยู่ลึกใน retroperitoneum จึง<b>คลำไม่ได้โดยตรง</b> · เมื่อก้อนโตในโพรงท่อไตหรือกินผนังจนตีบ ปัสสาวะไหลผ่านไม่ได้ → ความดันใน collecting system เหนือจุดอุดสูงขึ้น → <b>renal pelvis และ calyces ขยาย (hydronephrosis)</b> · เพราะอุดแบบ<b>ค่อยเป็นค่อยไป</b> ไตจึงขยายได้มากโดยปวดไม่มาก กลายเป็นก้อนนุ่มที่สีข้าง (ballottable) · การอุดเดียวกันอธิบาย <b>flank pain แบบ distension</b>, ไตข้างนั้นไม่ขับสารทึบรังสีใน IVP และ azotemia เมื่ออุดสองข้างหรือมีไตข้างเดียว · ทางคลินิก hydronephrosis จากก้อน<b>สัมพันธ์กับระยะ invasive และพยากรณ์แย่</b> EAU 2025 จึงจัดเป็นเกณฑ์ <b>high-risk UTUC</b> → แนะนำ radical nephroureterectomy มากกว่ารักษาแบบเก็บไต · สไลด์หน้า 43 <b>"Flank pain : obstruction / distension"</b> · <b>"Abdominal mass"</b> ลายมือ <b>"จาก hydronephrosis"</b>""",
 wrong={
 "A":"""UTUC ของกรวยไตที่ใหญ่มากอาจกินเนื้อไตจนไตโตได้ แต่ก้อนในโจทย์อยู่ที่ ureter สิ่งที่คลำได้คือไตบวมน้ำเหนือจุดอุด · จะถูกถ้าชายอายุ 70 ปีมี UTUC ก้อนใหญ่ในกรวยไตซ้าย CT เห็นเนื้อก้อนแทรกเข้าเนื้อไตจนไตโต ไม่มี hydronephrosis""",
 "C":"""ต่อมน้ำเหลือง retroperitoneum ของ UTUC มักโตไม่มากพอจะคลำได้ และอยู่แนวกลางลำตัวรอบ aorta ไม่ใช่ก้อนที่สีข้าง · จะถูกถ้าชายอายุ 25 ปีมีก้อนแข็งในอัณฑะ คลำได้ก้อนใหญ่ลึกกลางท้อง CT พบ bulky para-aortic nodes จาก nonseminomatous germ cell tumor""",
 "D":"""เลือดจากก้อน UTUC ไหลเข้าโพรงปัสสาวะเป็น hematuria ไม่ได้ทะลุออกรอบไต · จะถูกถ้าหญิงอายุ 40 ปีปวดสีข้างเฉียบพลัน ความดันตก คลำได้ก้อนที่สีข้าง CT พบ perinephric hematoma จาก angiomyolipoma ขนาด 6 cm แตก (Wunderlich syndrome)""",
 "E":"""RCC ร่วมกับ UTUC ในไตข้างเดียวกันพบน้อยมาก จึงไม่ใช่คำอธิบายแรก · จะถูกถ้าผู้ป่วย UTUC ของ ureter ที่ CT ไม่มี hydronephrosis แต่พบก้อน enhancing 8 cm ในเนื้อไตข้างเดียวกัน แยกจาก collecting system และผลชิ้นเนื้อเป็น clear cell RCC"""},
 trap="""คิดว่าก้อนที่คลำได้ = ตัวมะเร็งเอง แบบ RCC หรือ Wilms — แต่ UTUC ของ ureter เล็กและลึก สิ่งที่คลำได้คือผลของการอุด: ไตบวมน้ำ แยกได้ด้วย US หรือ CT ที่เห็น collecting system ขยายเหนือก้อน""",
 summary=[
 "ก้อนสีข้างใน UTUC ของ ureter = hydronephrosis จากก้อนอุด ไม่ใช่ตัวก้อนมะเร็งเอง",
 "อุดค่อยเป็นค่อยไป → ไตขยายมากแต่ปวดน้อย · อุดเฉียบพลันด้วย clot → colic",
 "ผลของการอุด: flank pain แบบ distension · IVP ไตข้างนั้นไม่ขับสี · azotemia ถ้าอุดสองข้างหรือไตเดี่ยว",
 "Hydronephrosis = เกณฑ์ high-risk UTUC ตาม EAU 2025 (สัมพันธ์กับ invasive disease) → radical nephroureterectomy",
 "High-risk อื่น: ก้อน ≥2 cm · high-grade cytology หรือ biopsy · multifocal · invasion บน CT · variant histology",
 "ชีทหน้า 7: มะเร็งที่อุดเต็มกรวยไตหรือท่อไต 'อาจทำให้ภาพรังสีของไตข้างนั้นไม่มีสีขับออก' · 'มะเร็งในท่อไต อาจพบมี hydronephrosis'"],
 opinion="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ลายมือสไลด์หน้า 43 เขียนตรงตัวว่า Abdominal mass 'จาก hydronephrosis' และชีทหน้า 7 ระบุมะเร็งในท่อไตอาจพบ hydronephrosis · EAU Guidelines on UTUC 2025 จัด hydronephrosis เป็นปัจจัย high-risk · ก้อนกรวยไตขนาดใหญ่ก็คลำได้ แต่โจทย์ระบุก้อนอยู่ใน ureter""",
 mnemonic="""<b>'คลำได้ = น้ำคั่ง ไม่ใช่ก้อน'</b> — ureter tumor → hydronephrosis""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Risk stratification (hydronephrosis = high-risk); Campbell-Walsh-Wein Urology 13th ed. (2025)""",
 variants=[
 "ผู้ป่วย UTUC ที่ ureter ส่วนล่าง ไตข้างนั้นบวมน้ำมากและ renal scan เหลือ split function 8% → nephroureterectomy แทบไม่ทำให้การทำงานไตโดยรวมลดลง ตัดสินใจผ่าตัดได้ง่าย",
 "ผู้ป่วย UTUC ที่มีไตข้างเดียว ก้อนใน ureter ทำให้ hydronephrosis + creatinine สูง + ไข้ → ระบายด้วย ureteral stent หรือ nephrostomy ก่อน แล้วค่อยวางแผนรักษาก้อน",
 "ชายอายุ 60 ปีไม่มีอาการ US พบ hydronephrosis ข้างเดียวโดยไม่มีนิ่ว → ต้องหาสาเหตุอุดตันรวมทั้งเนื้องอกของ ureter ด้วย CT urography ไม่ใช่สรุปว่าเป็น UPJ obstruction"])

mk(Q, 86, [45, 's7'],
 stem="""A 66-year-old man who has smoked for 40 years has painless gross hematuria. He has no history of stones or gout, and urine pH is 6.5. A plain abdominal radiograph shows no calcification. Intravenous pyelography shows an irregular radiolucent filling defect in the right renal pelvis. Which diagnosis is most likely?""",
 opts=["Calcium oxalate calculus","Uric acid calculus","Renal cell carcinoma distorting the calyces","Sloughed renal papilla","Urothelial carcinoma of the renal pelvis"],
 interp="""ชายสูบบุหรี่ painless gross hematuria + IVP เห็น radiolucent filling defect ขอบขรุขระในกรวยไต + plain film ไม่มี calcification → ถามวินิจฉัย ต้องแยกเนื้องอกจากนิ่ว uric acid ลิ่มเลือด และ papilla""",
 why="""IVP เห็น <b>filling defect</b> = มีสิ่งอยู่ในโพรง collecting system ที่ไม่รับสารทึบรังสี · ขั้นแรกดู <b>plain film (KUB)</b>: ถ้ามีเงาทึบตรงตำแหน่งเดียวกัน = นิ่วที่มี calcium · ถ้า<b>ไม่มี calcification</b> = radiolucent filling defect ซึ่ง DDx หลักคือ <b>urothelial carcinoma, นิ่ว uric acid, ลิ่มเลือด, sloughed papilla</b> · โจทย์ให้ผู้ป่วยอายุมาก สูบบุหรี่ 40 ปี มี <b>painless gross hematuria</b> รอยแหว่ง<b>ขอบขรุขระ</b> ไม่มีประวัตินิ่วหรือเกาต์ และปัสสาวะไม่เป็นกรด (นิ่ว uric acid ตกผลึกเมื่อ pH &lt;5.5) → <b>UTUC</b> มีโอกาสสูงสุด · ขั้นต่อไปคือ <b>CT urography</b>: นิ่ว uric acid ทึบชัดใน non-contrast phase (หลายร้อย HU) ส่วนเนื้องอกเป็น soft tissue ~30–50 HU และ<b>enhance</b> หลังฉีดสี · สไลด์หน้า 45 <b>"RADIOLUCENT FILLING DEFECTS"</b> ลายมือ <b>"& plain film ไม่เจอ calcify"</b> ใต้คำ <b>"(= ไม่ใช่นิ่ว)"</b>""",
 wrong={
 "A":"""นิ่ว calcium oxalate ทึบรังสี เห็นเป็นเงาขาวบน plain film ตรงตำแหน่งเดียวกับรอยแหว่ง — plain film ในโจทย์ไม่มี calcification จึงตัดออก · จะถูกถ้าชายอายุ 40 ปีปวดบิดสีข้างขวา KUB เห็นเงาทึบ 8 mm ซ้อนตรง renal pelvis และ IVP เห็นรอยแหว่งตรงตำแหน่งเดียวกัน""",
 "B":"""นิ่ว uric acid โปร่งรังสีบน plain film ภาพจึงคล้ายกัน แต่มักขอบเรียบ เกิดเมื่อ pH &lt;5.5 มีเกาต์หรือเบาหวาน และทึบชัดใน NCCT · จะถูกถ้าชายอายุ 55 ปีเป็นเกาต์ ปัสสาวะ pH 5.0 ปวดบิดสีข้าง IVP เห็นรอยแหว่งขอบเรียบ และ NCCT เห็นนิ่ว ~400 HU""",
 "C":"""RCC เป็นก้อนในเนื้อไตที่ดันหรือยืด calyces จากภายนอก (mass effect, calyceal distortion) ไม่ใช่รอยแหว่งในโพรงกรวยไต · จะถูกถ้าชายอายุ 60 ปี IVP เห็น calyces ส่วนบนถูกยืดและแยกห่างกัน ขอบไตนูนผิดรูป ไม่มีรอยแหว่งในโพรง และ CT พบก้อน enhancing ในเนื้อไต""",
 "D":"""Sloughed papilla จาก papillary necrosis เป็น radiolucent filling defect ได้ แต่พบในเบาหวาน ใช้ยาแก้ปวดนาน sickle cell หรือ pyelonephritis รุนแรง · จะถูกถ้าหญิงเบาหวานอายุ 55 ปี ไข้ ปวดสีข้าง มีชิ้นเนื้อหลุดออกมากับปัสสาวะ IVP เห็นรอยแหว่งสามเหลี่ยมใน calyx ร่วมกับ ring sign"""},
 trap="""เห็น radiolucent + ไม่มี calcification แล้วนึกถึงนิ่ว uric acid ทันที — ตัวแยกคือบริบท: สูบบุหรี่ อายุมาก painless gross hematuria ขอบขรุขระ pH ไม่เป็นกรด ไม่มีเกาต์ → เนื้องอกมาก่อน""",
 summary=[
 "IVP radiolucent filling defect + plain film ไม่มี calcification + painless hematuria ในผู้สูงอายุสูบบุหรี่ = UTUC จนกว่าจะพิสูจน์ได้",
 "DDx radiolucent filling defect: UTUC · นิ่ว uric acid · blood clot · sloughed papilla · fungus ball · air bubble · vascular impression",
 "นิ่ว uric acid: pH &lt;5.5 · เกาต์ เบาหวาน อ้วน · ขอบเรียบ · ทึบชัดใน NCCT (หลายร้อย HU)",
 "เนื้องอก: soft tissue ~30–50 HU · enhance หลังฉีดสี · ขอบขรุขระแบบ papillary ยึดผนัง",
 "Clot: ไม่ enhance · หายหรือเปลี่ยนรูปเมื่อตรวจซ้ำ",
 "ยืนยัน: CT urography → cytology + cystoscopy → ureteroscopy + biopsy · ชีทหน้า 7 ใช้ retrograde pyelogram ยืนยันรอยแหว่ง และ brush biopsy"],
 opinion="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 45 ให้ radiolucent filling defect เป็นภาพหลักของ UTUC ใน IVP · ระวัง: ลายมือ '(= ไม่ใช่นิ่ว)' ถูกเฉพาะนิ่วที่มี calcium เพราะนิ่ว uric acid ก็ไม่เห็นใน plain film · ปัจจุบัน EAU Guidelines on UTUC 2025 ใช้ CT urography แทน IVP ซึ่งแยกนิ่ว uric acid ได้จาก non-contrast phase""",
 mnemonic="""<b>'Radiolucent defect = TUBS'</b> — Tumor · Uric acid · Blood clot · Sloughed papilla""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Diagnosis: CT urography; EAU Guidelines on Urolithiasis 2025 — Diagnostic imaging; Campbell-Walsh-Wein Urology 13th ed. (2025)""",
 variants=[
 "หญิงอายุ 60 ปี IVP พบ filling defect ใน renal pelvis แต่ CT urography 2 สัปดาห์ต่อมาไม่พบรอยแหว่งแล้ว → ลิ่มเลือดที่สลายไป แต่ยังต้องหาแหล่งเลือดออกต่อ",
 "ชายอายุ 50 ปีอ้วนและเป็นเบาหวาน ปัสสาวะ pH 5.0 NCCT พบนิ่ว 10 mm ใน renal pelvis ~450 HU → นิ่ว uric acid ละลายได้ด้วย urinary alkalinization (potassium citrate)",
 "ผู้ป่วยสงสัย UTUC ที่ eGFR 25 รับ iodinated contrast ไม่ได้ → ใช้ retrograde pyelography ร่วมกับ ureteroscopy + biopsy เพื่อดู collecting system แทน CT urography"])
save(Q, OUT)

mk(Q, 87, [44],
 stem="""A 69-year-old man who has smoked for 35 years has two episodes of painless gross hematuria. Ultrasound shows a soft-tissue lesion in the left renal pelvis without stones. His renal function is normal, and he has no contrast allergy. Which evaluation is most appropriate next?""",
 opts=["Renal ultrasound with cystoscopy","Non-contrast CT of the kidneys, ureters and bladder","Retrograde pyelography with ureteroscopy","CT urography with cystoscopy","Magnetic resonance urography with cystoscopy"],
 interp="""ชายสูบบุหรี่ gross hematuria + US เห็นก้อน soft tissue ในกรวยไต ไตปกติ ไม่แพ้สารทึบรังสี → ถามการตรวจขั้นต่อไป: ต้องเห็น urothelium ทั้งระบบ ทั้ง upper tract และกระเพาะปัสสาวะ""",
 why="""UTUC เป็น <b>field disease</b> ของ urothelium — อาจมีก้อนหลายจุดตามแนว collecting system ในไตอีกข้าง และใน<b>กระเพาะปัสสาวะ (synchronous ~17%)</b> หลักการตรวจจึงต้อง<b>เห็นทุกส่วนของ collecting system</b> ไม่ใช่ดูแค่ก้อนที่เจอ · <b>CT urography</b> เป็น imaging ที่แม่นยำที่สุด: <b>sensitivity ~92% specificity ~95%</b> (EAU 2025) เห็นทั้งสองไตและท่อไตตลอดแนว และใช้ staging ได้ · ส่วนกระเพาะปัสสาวะต้องใช้ <b>cystoscopy</b> (EAU strong) เพราะก้อนเล็กและ CIS ใน bladder CT มองไม่เห็น · ถ้า imaging กับ cytology ยังไม่พอ → <b>diagnostic ureteroscopy + biopsy</b> ซึ่งให้ grade ได้ &gt;90% · MR urography ใช้เมื่อ CT ทำไม่ได้ (แพ้ iodine, ตั้งครรภ์) แต่ไวต่ำกว่าในก้อน &lt;2 cm · สไลด์หน้า 44 <b>"Concept : seeing all parts of collecting system"</b> ลายมือ <b>"CT scan + cystoscope → ต้องเห็น urothelial ทั้ง system"</b>""",
 wrong={
 "A":"""US + cystoscopy เป็นแนวทางของ microhematuria intermediate-risk ตาม AUA/SUFU — US ไม่เห็นก้อนแบนหรือก้อนในท่อไต และ staging ไม่ได้ · จะถูกถ้าหญิงอายุ 55 ปีไม่สูบบุหรี่ microscopic hematuria 15 RBC/HPF จากปัสสาวะครั้งเดียว ไม่เคยมี gross hematuria""",
 "B":"""NCCT (CT KUB) ใช้หานิ่วเป็นหลัก ไม่มี excretory phase จึงไม่เห็นรอยแหว่งในโพรง collecting system และไม่ได้ประเมินผนังกระเพาะปัสสาวะ · จะถูกถ้าชายอายุ 30 ปีปวดบิดสีข้างเฉียบพลันร้าวลงขาหนีบ มี microscopic hematuria สงสัย ureteral stone""",
 "C":"""Retrograde pyelography + ureteroscopy เป็นหัตถการ invasive ใช้เมื่อ imaging และ cytology ไม่พอวินิจฉัย ไม่ใช่ขั้นแรก และไม่ได้ดูกระเพาะปัสสาวะ · จะถูกถ้าผู้ป่วยที่ทำ CTU และ cystoscopy แล้ว เห็นเพียงรอยแหว่งไม่ชัดใน calyx และ cytology กำกวม""",
 "E":"""MRU + cystoscopy ครอบคลุมทั้งระบบเช่นกัน แต่ไวน้อยกว่า CTU โดยเฉพาะก้อน &lt;2 cm (sensitivity ~75%) จึงเป็นทางเลือกรอง · จะถูกถ้าชายอายุ 65 ปีมี gross hematuria และเคย anaphylaxis จาก iodinated contrast โดย eGFR 70 ซึ่งยังรับ gadolinium ได้"""},
 trap="""เห็นก้อนในกรวยไตแล้วโฟกัสแค่ไต ลืมกระเพาะปัสสาวะ หรือเลือก MRU เพราะคิดว่าละเอียดกว่า — CTU แม่นที่สุดสำหรับ upper tract แต่ดู bladder ไม่ครบ จึงต้องคู่กับ cystoscopy""",
 summary=[
 "สงสัย UTUC → ต้องเห็น urothelium ทั้งระบบ: CT urography + cystoscopy (+ voided cytology)",
 "CTU = imaging ที่แม่นที่สุด sensitivity ~92% specificity ~95% (EAU 2025) · ใช้ staging ได้ · node โตบ่ง metastasis",
 "Cystoscopy = EAU strong recommendation · หา synchronous bladder cancer (~17%)",
 "Diagnostic ureteroscopy + biopsy เมื่อ imaging + cytology ไม่พอ · grade แม่น &gt;90% แต่อาจ under-stage และเพิ่ม intravesical recurrence",
 "MRU เมื่อ CT ทำไม่ได้ · sensitivity ~75% ในก้อน &lt;2 cm · selective upper tract cytology ไวกว่า voided cytology",
 "Microhematuria (AUA/SUFU): intermediate-risk = US + cystoscopy · high-risk หรือ gross hematuria = CTU + cystoscopy"],
 opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ลายมือสไลด์หน้า 44 เขียนตรงตัวว่า CT scan + cystoscope เพื่อเห็น urothelial ทั้งระบบ ตรงกับ EAU Guidelines on UTUC 2025 (CTU = imaging หลัก, cystoscopy = strong) · จุดต่าง: สไลด์วาง IVP เทียบเท่า CT และ MRI ปัจจุบัน IVP ไม่ใช้แล้ว และ MRU เป็นทางเลือกเมื่อ CT ห้ามใช้""",
 mnemonic="""<b>'Top by CT, Bottom by scope'</b> — upper tract ด้วย CTU · bladder ด้วย cystoscopy""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Diagnosis (CT urography, cystoscopy, cytology, ureteroscopy); AUA/SUFU Guideline on Microhematuria 2020""",
 variants=[
 "ชายอายุ 72 ปี gross hematuria, CTU ปกติ แต่ cystoscopy พบ papillary tumor 2 cm ที่ผนังกระเพาะปัสสาวะ → TURBT · CTU อย่างเดียวพลาดก้อนในกระเพาะปัสสาวะได้",
 "ผู้ป่วยที่ voided cytology เป็น high-grade แต่ cystoscopy ปกติ และ CTU เห็นเพียงผนัง ureter หนาเล็กน้อย → ureteroscopy + selective cytology และ biopsy เพื่อหาตำแหน่ง",
 "หญิงตั้งครรภ์ 20 สัปดาห์มี gross hematuria ซ้ำ → US ก่อน ตามด้วย MRU แบบไม่ฉีด gadolinium + cystoscopy เพื่อเลี่ยงรังสี"])

mk(Q, 88, [44],
 stem="""A 72-year-old man with diabetes has a 3-cm high-grade urothelial carcinoma of the right renal pelvis confirmed by CT urography and ureteroscopic biopsy. Cystoscopy is normal, and staging shows no metastasis. His serum creatinine is 1.6 mg/dL. Before radical nephroureterectomy is chosen, which assessment is most important?""",
 opts=["Bone scintigraphy for skeletal metastasis","Diagnostic ureteroscopy with biopsy","Cystoscopy for a concomitant bladder tumor","Contralateral kidney function","Whole-body PET for nodal staging"],
 interp="""ชายเบาหวาน creatinine 1.6 มี high-grade UTUC 3 cm ที่ยืนยันแล้ว cystoscopy ปกติ ไม่มี metastasis → ถามสิ่งที่ต้องประเมินก่อนตัดไตทั้งข้าง: หลังผ่าตัดเหลือไตอีกข้างเพียงข้างเดียว""",
 why="""Radical nephroureterectomy (RNU) + bladder cuff เป็นมาตรฐานของ <b>high-risk UTUC</b> แต่เป็นการ<b>เอาไตออกทั้งข้าง</b> — หลังผ่าตัดผู้ป่วยอยู่ด้วยไตอีกข้างเพียงข้างเดียว จึงต้องรู้ก่อนว่า<b>ไตอีกข้างทำงานพอหรือไม่</b> · ผู้ป่วยเบาหวานอายุมาก creatinine 1.6 มี CKD อยู่แล้ว ประเมินด้วย <b>eGFR ร่วมกับ renal scintigraphy (DTPA หรือ MAG3) วัด split renal function</b> · ผลต่อการตัดสินใจ: ถ้าไตอีกข้างไม่พอ หรือมีไตข้างเดียว (imperative indication) → พิจารณา <b>kidney-sparing</b> (endoscopic ablation, segmental ureterectomy) แม้เป็น high-risk · eGFR ที่ลดลงหลัง RNU ทำให้ผู้ป่วยจำนวนมาก<b>ไม่เข้าเกณฑ์ cisplatin</b> จึงมีผลต่อการวางแผนเคมีบำบัด (พิจารณา neoadjuvant ขณะไตยังดี หรือ adjuvant platinum ตาม POUT) · สไลด์หน้า 44 <b>"Evaluation of contralateral kidney function : decision of management"</b>""",
 wrong={
 "A":"""Bone scan ไม่ใช่การตรวจ routine ใน UTUC ที่ไม่มีอาการ staging มาตรฐานคือ CT ทรวงอก-ช่องท้อง · จะถูกถ้าชายอายุ 70 ปี high-grade UTUC รอผ่าตัด แต่ปวดกระดูกสันหลังตลอดเวลาและ alkaline phosphatase สูง ต้องแยก bone metastasis ก่อนเลือกผ่าตัด""",
 "B":"""Ureteroscopy + biopsy ใช้ยืนยันวินิจฉัยหรือแยก low กับ high-risk เมื่อ imaging ไม่ชัด — โจทย์ได้ high-grade แล้ว ทำซ้ำไม่เปลี่ยนแผนและเพิ่ม intravesical recurrence · จะถูกถ้าชายอายุ 68 ปี CTU พบรอยแหว่ง 1 cm ใน calyx cytology กำกวม ต้องแยกว่าเก็บไตได้หรือไม่""",
 "C":"""Cystoscopy หา synchronous bladder cancer จำเป็นก่อนผ่าตัดทุกราย แต่โจทย์ทำแล้วและปกติ · จะถูกถ้าชายอายุ 70 ปีที่ CTU และ ureteroscopic biopsy ยืนยัน high-grade UTUC แล้ว แต่ยังไม่เคยส่องกระเพาะปัสสาวะ และกำลังจะนัดผ่าตัด RNU""",
 "E":"""PET-CT ไม่ใช่การตรวจมาตรฐานของ UTUC ใช้แก้ปัญหาเมื่อผล CT กำกวม · จะถูกถ้าชายอายุ 66 ปี high-grade UTUC ที่ CT staging พบต่อมน้ำเหลือง para-aortic 1.2 cm ไม่แน่ชัด และผลจะเปลี่ยนแผนจาก RNU ไปเป็น systemic therapy"""},
 trap="""นึกถึงแต่ staging ก่อนผ่าตัดมะเร็ง (bone scan, PET) — แต่ RNU เอาไตออกทั้งข้าง สิ่งที่ตัดสินว่าควรตัดหรือเก็บไตคือไตที่จะเหลือ โดยเฉพาะในเบาหวานที่ creatinine สูงอยู่แล้ว""",
 summary=[
 "ก่อน RNU ต้องประเมิน contralateral kidney function: eGFR + renal scan (DTPA, MAG3) split function + กายวิภาคจาก CTU",
 "ไตอีกข้างไม่พอ ไตเดี่ยว หรือ bilateral UTUC = imperative indication → พิจารณา kidney-sparing แม้ high-risk",
 "Low-risk UTUC (unifocal &lt;2 cm, low-grade, ไม่มี invasion บน CT) → kidney-sparing เป็นทางเลือกแรก แม้ไตอีกข้างปกติ",
 "High-risk: high-grade · ≥2 cm · hydronephrosis · multifocal · invasion · variant histology → RNU + bladder cuff",
 "หลัง RNU eGFR ลด → หลายรายไม่เข้าเกณฑ์ cisplatin · adjuvant platinum (POUT) สำหรับ pT2–T4 หรือ N+",
 "ก่อนผ่าตัดยังต้องมี cystoscopy + CT ทรวงอก-ช่องท้อง · bone scan หรือ PET เฉพาะเมื่อมีข้อบ่งชี้"],
 opinion="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 44 เขียนตรงตัวว่า Evaluation of contralateral kidney function : decision of management · EAU Guidelines on UTUC 2025 ให้พิจารณา kidney-sparing ใน imperative cases และการทำงานไตที่เหลือกำหนดชนิด platinum ที่ให้ได้ · สไลด์ไม่ระบุวิธีวัด ในทางปฏิบัติใช้ eGFR ร่วมกับ renal scan""",
 mnemonic="""<b>'ก่อนตัดไต ดูไตที่จะเหลือ'</b>""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Risk stratification, kidney-sparing management, perioperative chemotherapy; POUT trial (Lancet 2020); Campbell-Walsh-Wein Urology 13th ed. (2025)""",
 variants=[
 "ผู้ป่วยที่มีไตข้างเดียวจากการบริจาคไต เกิด high-grade UTUC 1.5 cm ที่ ureter ส่วนล่าง → distal ureterectomy + ureteral reimplantation เก็บไตไว้",
 "หญิงอายุ 60 ปี UTUC low-grade ก้อนเดียว 1 cm ใน calyx CT ไม่มี invasion → endoscopic laser ablation (kidney-sparing) แม้ไตอีกข้างปกติ",
 "ชายอายุ 65 ปีหลัง RNU ผลชิ้นเนื้อ pT3N0 eGFR 40 → cisplatin ไม่ได้ ให้ adjuvant gemcitabine-carboplatin แทน (แนวทางเดียวกับกลุ่มไตไม่พอใน POUT)"])
save(Q, OUT)

mk(Q, 89, [46],
 stem="""A 71-year-old man who smoked for 40 years has two weeks of painless gross hematuria. Non-contrast CT shows no calculus. Excretory-phase CT urography shows an enhancing intraluminal soft-tissue filling defect in the mid left ureter with mild proximal hydronephrosis. What is the most likely diagnosis?""",
 opts=["Radiolucent uric acid ureteral stone","Retroperitoneal fibrosis encasing the ureter","Urothelial carcinoma of the left ureter","Fibroepithelial polyp of the ureter","Ureteral endometriosis with intrinsic involvement"],
 interp="""ชายสูบบุหรี่ painless gross hematuria + CTU เห็น filling defect soft tissue ที่ enhance ใน ureter ซ้าย + hydronephrosis + NCCT ไม่มีนิ่ว → ถามวินิจฉัย: แยก UTUC จากนิ่ว การรัดจากภายนอก และ polyp""",
 why="""CT urography (excretory phase) ทำให้ collecting system เต็มไปด้วยสารทึบรังสี สิ่งใดในโพรงที่ไม่รับสีจะเห็นเป็น <b>filling defect</b> · ลักษณะที่บ่ง <b>UTUC</b>: ก้อน <b>soft tissue ในโพรง (intraluminal) ที่ enhance</b> หลังฉีดสี (มีเลือดมาเลี้ยง ต่างจาก clot) ขอบขรุขระ หรือผนังท่อไตหนาไม่สมมาตร ร่วมกับ <b>hydronephrosis เหนือก้อน</b>จากการอุด (สัมพันธ์กับระยะ invasive = high-risk) · <b>NCCT ไม่มีนิ่ว</b>ตัดนิ่วทุกชนิดออก รวมทั้ง uric acid ซึ่งทึบชัดใน CT · UTUC ที่ ureter พบน้อยกว่ากรวยไตราวครึ่งหนึ่ง และส่วนใหญ่อยู่ <b>distal ureter</b> แต่ mid ureter ก็พบได้ · ขั้นต่อไปคือ cystoscopy + cytology + ureteroscopy + biopsy เพื่อ grade แล้วเลือก RNU หรือ segmental ureterectomy · ภาพ coronal กลางของสไลด์หน้า 46 ลูกศรชี้รอยโรคในท่อไตซ้าย ใต้หัวข้อ <b>"CT or MRI"</b>""",
 wrong={
 "A":"""นิ่ว uric acid โปร่งรังสีเฉพาะบน plain film แต่ทึบชัดใน NCCT และไม่ enhance — NCCT ในโจทย์ไม่มีนิ่วจึงตัดออก · จะถูกถ้าชายอายุ 50 ปีเป็นเกาต์ ปวดบิดสีข้างซ้าย KUB ไม่เห็นเงาทึบ แต่ NCCT เห็นนิ่ว 6 mm ความทึบ ~400 HU ที่ mid ureter ร่วมกับ hydronephrosis""",
 "B":"""Retroperitoneal fibrosis เป็นพังผืดรอบ aorta ที่รัด ureter จากภายนอกและดึงเข้าแนวกลาง ไม่มีก้อนในโพรง · จะถูกถ้าชายอายุ 58 ปีปวดหลังตื้อ ESR และ IgG4 สูง CT เห็นแผ่น soft tissue หุ้มรอบ aorta และ ureter ทั้งสองข้างถูกดึงเข้ากลางร่วมกับ hydronephrosis""",
 "D":"""Fibroepithelial polyp เป็นเนื้องอกไม่ร้าย ให้ filling defect ยาวเรียวขอบเรียบ ขยับได้ มักอยู่ proximal ureter ในวัยหนุ่มสาว · จะถูกถ้าชายอายุ 28 ปีไม่สูบบุหรี่ ปวดสีข้างเป็นพัก ๆ CTU เห็น filling defect ยาว 4 cm ขอบเรียบที่ proximal ureter ขยับได้""",
 "E":"""Endometriosis ที่ ureter เกิดในหญิงวัยเจริญพันธุ์ ส่วนใหญ่รัดจากภายนอก ชนิด intrinsic พบน้อย ผู้ป่วยในโจทย์เป็นชายจึงตัดออก · จะถูกถ้าหญิงอายุ 34 ปีปัสสาวะเป็นเลือดเป็นรอบตรงกับประจำเดือน ปวดท้องน้อยเรื้อรัง CTU เห็นก้อนในผนัง distal ureter"""},
 trap="""เห็น filling defect + hydronephrosis แล้วนึกถึงนิ่วตามความเคยชิน — ตัวแยกคือ NCCT ไม่มีนิ่ว และก้อน enhance (มีเลือดเลี้ยง) ในบริบทผู้สูงอายุสูบบุหรี่ painless hematuria = UTUC""",
 summary=[
 "CTU: enhancing intraluminal soft-tissue filling defect ใน ureter + painless hematuria + ไม่มีนิ่ว = UTUC",
 "NCCT ตัดนิ่วทุกชนิด (uric acid ก็ทึบใน CT) · clot ไม่ enhance และเปลี่ยนรูปเมื่อตรวจซ้ำ",
 "Hydronephrosis เหนือก้อน = เกณฑ์ high-risk (สัมพันธ์กับ invasive disease)",
 "ตำแหน่ง: กรวยไตพบมากกว่า ureter ~2:1 · ใน ureter ส่วนใหญ่อยู่ distal",
 "DDx: fibroepithelial polyp (หนุ่มสาว ยาวเรียบ proximal) · RPF (รัดจากภายนอก medial deviation) · endometriosis (หญิง cyclic hematuria)",
 "CTU ใช้ staging: periureteral stranding · node · metastasis · ขั้นต่อไป cystoscopy + ureteroscopy + biopsy"],
 opinion="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ภาพ coronal กลางในสไลด์หน้า 46 แสดงรอยโรคในท่อไตซ้ายแบบเดียวกับโจทย์ และ EAU Guidelines on UTUC 2025 ให้ CTU แม่นยำที่สุด (sensitivity ~92%) · สไลด์มีเพียงหัวข้อ CT or MRI ไม่บรรยายภาพ จึงอาศัย enhancement และ NCCT แยกนิ่ว · ปัจจุบัน MRI เป็นทางเลือกรองเมื่อ CT ห้ามใช้""",
 mnemonic="""<b>'Enhance + ไม่มีนิ่ว + บุหรี่ = เนื้องอก'</b>""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Diagnosis: CT urography; Campbell-Walsh-Wein Urology 13th ed. (2025) — Urothelial Tumors of the Upper Urinary Tract and Ureter""",
 variants=[
 "ชายอายุ 70 ปี CTU เห็นเพียงผนัง distal ureter ขวาหนาไม่สมมาตร ไม่มีก้อนชัด → ยังต้องสงสัย UTUC ชนิด sessile ทำ ureteroscopy + biopsy",
 "ผู้ป่วย UTUC ที่ mid ureter low-grade ก้อนเดียว 1 cm → kidney-sparing ด้วย ureteroscopic laser ablation หรือ segmental ureterectomy",
 "ผู้ป่วย UTUC ที่ CTU เห็นไขมันรอบ ureter ขุ่นและ node ข้าง iliac 2 cm → บ่ง locally advanced หรือ N+ พิจารณาเคมีบำบัดก่อนผ่าตัด"])

mk(Q, 90, [47],
 stem="""A 67-year-old man has a left ureteral urothelial tumor on CT urography. Before surgery, which test excludes a bladder tumor?""",
 opts=["Urethrocystoscopy","Voided urine cytology","Transabdominal bladder ultrasonography","Multiparametric bladder MRI","Urine dipstick for blood"],
 interp="""ชายสูงอายุ CTU พบ UTUC ที่ ureter ซ้าย กำลังจะผ่าตัด → ถามการตรวจที่ใช้ตัดมะเร็งกระเพาะปัสสาวะร่วม ต้องรู้ว่าต้องส่องดูเยื่อบุโดยตรง (cystoscopy) ไม่ใช่ใช้ภาพรังสีหรือปัสสาวะ""",
 why="""UTUC มี <b>synchronous bladder cancer ~17%</b> (EAU 2025) จาก field change และ seeding ของเซลล์มะเร็งลงตามลำปัสสาวะ · ก่อนผ่าตัดจึงต้อง<b>ส่องดูกระเพาะปัสสาวะและท่อปัสสาวะโดยตรง (urethrocystoscopy)</b> ซึ่งเป็น <b>strong recommendation</b> ของ EAU — เพราะเห็นได้ทั้งก้อน papillary เล็ก ๆ และรอยแดงแบนของ <b>CIS</b> ที่ imaging ทุกชนิดมองไม่เห็น · ถ้าพบก้อนในกระเพาะปัสสาวะแผนการรักษาเปลี่ยน: ทำ TURBT ก่อนหรือพร้อม RNU และถ้าเป็น muscle-invasive อาจต้องทำ cystectomy ร่วมกับ nephroureterectomy · cystoscopy ยังเป็นแกนของการติดตามหลังผ่าตัด เพราะ bladder recurrence ราว 22–47% ส่วนใหญ่ในสองปีแรก · voided cytology ช่วยเสริมแต่ไวต่ำในก้อน low-grade จึงใช้ตัดโรคไม่ได้ · สไลด์หน้า 47 <b>"Cystoscopy"</b> · <b>"Search for concomitant bladder cancer"</b>""",
 wrong={
 "B":"""Voided cytology ไวเฉพาะ high-grade และ CIS แต่พลาด low-grade จำนวนมาก ผลลบจึงตัดโรคไม่ได้ และบอกไม่ได้ว่าเซลล์มาจากไตหรือ bladder · ไม่มีสถานการณ์ใดที่ cytology ใช้ตัดมะเร็งกระเพาะปัสสาวะแทนการส่องกล้องได้ เพราะ low-grade tumor หลุดเซลล์ผิดปกติน้อย""",
 "C":"""US เห็นเฉพาะก้อนที่ยื่นเข้าโพรงและใหญ่พอ พลาดก้อนเล็กและ CIS และแยก clot จากก้อนไม่ได้ · ไม่มีสถานการณ์ใดที่ US ใช้ตัดมะเร็งกระเพาะปัสสาวะได้ บทบาทที่เหมาะคือตรวจเบื้องต้นร่วมกับ cystoscopy ใน microhematuria intermediate-risk""",
 "D":"""mpMRI (VI-RADS) ประเมินความลึกของก้อนในกระเพาะปัสสาวะที่รู้แล้ว ไม่ใช่คัดกรองหาก้อน และมองไม่เห็น CIS · ไม่มีสถานการณ์ใดที่ MRI ใช้ตัดมะเร็งกระเพาะปัสสาวะแทน cystoscopy ได้ บทบาทที่ถูกคือ local staging ของก้อนที่ส่องเห็นแล้ว""",
 "E":"""Dipstick บอกเพียงว่ามี heme ในปัสสาวะ ให้ผลบวกลวงจาก myoglobin หรือ hemoglobin และผลลบไม่ได้ตัดก้อนที่เลือดออกเป็นพัก ๆ · ไม่มีสถานการณ์ใดที่ dipstick ใช้ตัดมะเร็งกระเพาะปัสสาวะได้ ใช้เพียงคัดกรองแล้วต้องยืนยัน RBC ด้วย urine microscopy ก่อนสืบค้นต่อ"""},
 trap="""คิดว่า CTU ที่ดูทั้งระบบแล้วพอ หรือใช้ cytology แทนได้ — CTU เห็นกระเพาะปัสสาวะไม่ละเอียด พลาดก้อนเล็กและ CIS · ตัวแยก: คำว่า 'exclude' ต้องเห็นเยื่อบุโดยตรง = cystoscopy เท่านั้น""",
 summary=[
 "ก่อนผ่าตัด UTUC ทุกราย → urethrocystoscopy หา concomitant bladder cancer (EAU strong)",
 "Synchronous bladder cancer ~17% · bladder recurrence หลัง RNU 22–47% (ส่วนใหญ่ใน 2 ปีแรก)",
 "Cystoscopy เห็นก้อนเล็กและ CIS ที่ imaging ทุกชนิดมองไม่เห็น + ตัดชิ้นเนื้อได้ทันที",
 "พบ bladder tumor → TURBT ก่อนหรือพร้อม RNU · ถ้า muscle-invasive อาจต้อง cystectomy ร่วม",
 "Voided cytology: ไวต่อ high-grade และ CIS แต่พลาด low-grade → ใช้เสริม ไม่ใช่ตัดโรค",
 "US และ MRI ไม่ใช่การตัดโรค · mpMRI (VI-RADS) = local staging ของก้อนที่รู้แล้ว",
 "ลด bladder recurrence หลัง RNU: single postoperative intravesical chemotherapy (เช่น mitomycin C) ตาม EAU"],
 opinion="""เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 47 เขียนตรงตัวว่า cystoscopy ใช้ search for concomitant bladder cancer และ EAU Guidelines on UTUC 2025 ให้ urethrocystoscopy เป็น strong recommendation · สไลด์ไม่ได้กล่าวถึง single postoperative intravesical instillation ซึ่ง EAU แนะนำเพื่อลด bladder recurrence หลัง RNU""",
 mnemonic="""<b>'Upper เจอ ต้องดู Lower'</b> — UTUC ทุกราย = scope bladder""",
 guide="""EAU Guidelines on Upper Urinary Tract Urothelial Carcinoma 2025 — Diagnosis: cystoscopy; Follow-up and bladder recurrence; EAU Guidelines on Non-muscle-invasive Bladder Cancer 2025""",
 variants=[
 "ชายอายุ 70 ปี UTUC ที่ ureter ซ้าย cystoscopy ก่อนผ่าตัดพบ papillary tumor 1.5 cm ที่ผนังด้านข้าง → TURBT ร่วมในการผ่าตัดเดียวกับ RNU และติดตามแบบ bladder cancer ด้วย",
 "ผู้ป่วยหลัง RNU + bladder cuff ที่ไม่มีการรั่วของรอยเย็บ → ให้ single intravesical mitomycin C หลังผ่าตัดเพื่อลด bladder recurrence",
 "ผู้ป่วย UTUC ที่ cystoscopy ปกติแต่ voided cytology เป็น high-grade ขณะที่ก้อน upper tract เป็น low-grade → ต้องหา CIS ด้วย random bladder biopsy ส่วน prostatic urethra และ selective cytology ของ upper tract อีกข้าง"])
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


F(81,
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 41 เขียน Mostly unilateral ตรงตัว และตัวเลข 5–10%, อายุ 70–90, 2:1 ตรงกับ EAU Guidelines on UTUC 2025 (contralateral recurrence 2–5%) · ชีทหน้า 6 (ฉบับเก่า) ว่าพบ 10–15% ของมะเร็งไตในผู้ใหญ่ ซึ่งใช้ตัวหารคนละแบบ",
 variants=["หญิง 58 ปีกินสมุนไพรจีนที่มี Aristolochia มานาน ไตเสื่อมและ hematuria → aristolochic acid nephropathy เสี่ยง UTUC ต้องตรวจ upper tract + cystoscopy",
  "ชาย 64 ปี high-risk NMIBC ที่ trigone ร่วมกับ CIS → ตรวจ upper tract ด้วย CTU ตอนวินิจฉัยและเป็นระยะ เพราะ UTUC เกิดตามมาได้",
  "ชาย 66 ปี UTUC ที่ ureter ส่วนล่าง CT เห็นไขมันรอบท่อไตขุ่น → มักเป็น invasive แล้ว ต้อง staging CT ทรวงอก-ช่องท้องก่อนผ่าตัด"])
RP(81, 'w_A', "ซึ่งมีพื้นผิวมากกว่าและสัมผัสปัสสาวะนานกว่า", "ซึ่งสัมผัสปัสสาวะนานกว่า")
RP(81, 'w_E', "สไลด์ระบุ White &gt; Black และข้อมูล registry ในสหรัฐฯ ก็พบ UTUC ในคนผิวขาวมากกว่า", "สไลด์ระบุ White &gt; Black ตรงกับ registry ในสหรัฐฯ")

F(82, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 42 ไฮไลต์ทั้ง Smoking และ Chemical dye ซึ่งกลไกร่วมคือ aromatic amines (EAU UTUC 2025) · สไลด์ให้ RR บุหรี่ 2–6 ส่วน EAU 2025 ให้ 2.5–7 · 'aromatic hydrocarbons' ในสไลด์เป็นคนละกลุ่มกับ aromatic amines")
RP(82, 'w_A', " (สมุนไพรจีนบางชนิด และข้าวสาลีปนเปื้อนแถบ Balkan)", "")
RP(82, 'w_B', " ในถั่วลิสงและข้าวโพดที่เก็บในที่ชื้น", "")
RP(82, 'w_C', "ที่ทำความสะอาดถังปฏิกรณ์ polymerization และควบคุมเครื่องขึ้นรูปท่อ PVC มานาน 20 ปี", "ที่ทำความสะอาดถังปฏิกรณ์ PVC มานาน 20 ปี")
RP(82, 'w_E', " (เสริมฤทธิ์กับบุหรี่)", "")

RP(83, 'why', "· ผลต่อการดูแล: colonoscopy ทุก 1–2 ปีและตรวจยีนญาติ ", "")
F(83, opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ครอบครัวครบ Amsterdam II และสไลด์หน้า 42 ไฮไลต์ Lynch syndrome พร้อมลายมือ colorectal CA · สไลด์จัด Lynch เป็นเพียงปัจจัยเสี่ยง ขณะที่ EAU UTUC 2025 ให้ซักประวัติครอบครัวทุกราย (strong) และตรวจ germline เมื่อสงสัย",
 variants=["ชาย 48 ปี UTUC เคยผ่าตัดมะเร็งลำไส้ใหญ่ตอนอายุ 41 → มะเร็งใน spectrum + อายุ &lt;60 ส่งตรวจ germline MMR และย้อม IHC ชิ้นเนื้อ",
  "ญาติสายตรงที่ตรวจพบ MSH2 mutation ยังไม่มีอาการ → เริ่ม colonoscopy อายุ 20–25 ปี ทำซ้ำทุก 1–2 ปี",
  "ผู้ป่วย UTUC อายุ 78 ปีไม่มีประวัติครอบครัว → ยังต้องซักประวัติตาม Amsterdam II และอาจเสนอ IHC MMR ของชิ้นเนื้อ (EAU weak)"])
RP(83, 'w_A', "adrenocortical carcinoma — colorectal, endometrial และ UTUC ไม่ใช่แกนของโรค", "adrenocortical carcinoma ไม่ใช่ UTUC")
RP(83, 'w_B', "หลายก้อนสองข้าง hemangioblastoma ของสมองน้อยและจอตา และ", "hemangioblastoma และ")
RP(83, 'w_C', " และ Amsterdam II ต้องตัด FAP ออก", "")
RP(83, 'w_D', " และ lung cyst กับ pneumothorax", " และ lung cyst")

RP(84, 'variants', " (หล่อเป็นรูปท่อไต)", "")
RP(84, 'variants', "ชายอายุ 62 ปี", "ชาย 62 ปี")
RP(84, 'w_A', "อาการนำที่พบบ่อยที่สุดของ ureteral stone คือ flank pain จาก obstruction", "อาการนำที่พบบ่อยสุดของ ureteral stone คือ flank pain")
RP(84, 'w_B', "— อาการนำที่พบบ่อยที่สุดของ Wilms tumor คือ abdominal mass ที่ไม่มีอาการ", "— อาการนำที่พบบ่อยสุดของ Wilms คือ abdominal mass")
RP(84, 'w_C', "เพื่อดูนิ่วในถุงน้ำดี", "")

RP(85, 'why', " (ballottable)", "")
RP(85, 'opinion', " · ก้อนกรวยไตขนาดใหญ่ก็คลำได้ แต่โจทย์ระบุก้อนอยู่ใน ureter", "")
F(85, variants=["ผู้ป่วย UTUC ที่ ureter ส่วนล่าง ไตข้างนั้นบวมน้ำมาก split function 8% → nephroureterectomy แทบไม่ลดการทำงานไตโดยรวม",
  "ผู้ป่วย UTUC ไตข้างเดียว ก้อนใน ureter ทำให้ hydronephrosis + creatinine สูง + ไข้ → ระบายด้วย stent หรือ nephrostomy ก่อนวางแผนรักษาก้อน",
  "ชาย 60 ปีไม่มีอาการ US พบ hydronephrosis ข้างเดียวโดยไม่มีนิ่ว → ต้องหาเนื้องอกของ ureter ด้วย CT urography ไม่ใช่สรุปว่าเป็น UPJ obstruction"])
RP(85, 'w_C', "มักโตไม่มากพอจะคลำได้ และอยู่แนวกลางลำตัว", "อยู่แนวกลางลำตัว")
RP(85, 'w_E', " จึงไม่ใช่คำอธิบายแรก", "")

F(86, opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 45 ให้ radiolucent filling defect เป็นภาพหลักของ UTUC ใน IVP · ระวัง: ลายมือ '(= ไม่ใช่นิ่ว)' ถูกเฉพาะนิ่ว calcium เพราะนิ่ว uric acid ก็ไม่เห็นใน plain film · ปัจจุบัน EAU UTUC 2025 ใช้ CT urography แทน IVP")
Q['86']['variants'][1] = "ชาย 50 ปีอ้วน เบาหวาน ปัสสาวะ pH 5.0 NCCT พบนิ่ว 10 mm ~450 HU ใน renal pelvis → นิ่ว uric acid ละลายด้วย potassium citrate"
Q['86']['variants'][2] = "สงสัย UTUC แต่ eGFR 25 รับ contrast ไม่ได้ → retrograde pyelography + ureteroscopy + biopsy แทน CT urography"
RP(86, 'w_A', " จึงตัดออก", "")
RP(86, 'w_A', "และ IVP เห็นรอยแหว่งตรงตำแหน่งเดียวกัน", "และ IVP เห็นรอยแหว่งตรงนั้น")
RP(86, 'w_B', " มีเกาต์หรือเบาหวาน", "")
RP(86, 'w_A', "เห็นเป็นเงาขาว", "เห็นเงาขาว")
RP(86, 'w_C', " (mass effect, calyceal distortion)", "")
RP(86, 'w_D', "Sloughed papilla จาก papillary necrosis เป็น", "Sloughed papilla เป็น")
RP(86, 'w_D', " sickle cell หรือ pyelonephritis รุนแรง", " หรือ sickle cell")

F(87, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ลายมือสไลด์หน้า 44 'CT scan + cystoscope' ตรงกับ EAU UTUC 2025 (CTU = imaging หลัก, cystoscopy = strong) · สไลด์วาง IVP เทียบเท่า CT และ MRI แต่ปัจจุบันไม่ใช้ IVP แล้ว และ MRU เป็นทางเลือกเมื่อ CT ห้ามใช้")
Q['87']['variants'][0] = "ชาย 72 ปี gross hematuria CTU ปกติ แต่ cystoscopy พบ papillary tumor 2 cm → TURBT · CTU อย่างเดียวพลาดก้อนใน bladder ได้"
RP(87, 'w_A', " และ staging ไม่ได้", "")
RP(87, 'w_B', " และไม่ได้ประเมินผนังกระเพาะปัสสาวะ", "")
RP(87, 'w_C', " และไม่ได้ดูกระเพาะปัสสาวะ", "")
RP(87, 'w_E', " (sensitivity ~75%)", "")

RP(88, 'why', " (พิจารณา neoadjuvant ขณะไตยังดี หรือ adjuvant platinum ตาม POUT)", "")
F(88, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 44 เขียนตรงตัวว่า Evaluation of contralateral kidney function : decision of management · EAU UTUC 2025 ให้พิจารณา kidney-sparing ใน imperative cases · สไลด์ไม่ระบุวิธีวัด ในทางปฏิบัติใช้ eGFR + renal scan")
RP(88, 'w_A', "ตลอดเวลา", "")
RP(88, 'w_B', "ใช้ยืนยันวินิจฉัยหรือแยก low กับ high-risk เมื่อ imaging ไม่ชัด", "ใช้เมื่อ imaging ไม่ชัด")

F(89, opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ภาพ coronal กลางในสไลด์หน้า 46 แสดงรอยโรคในท่อไตซ้ายแบบเดียวกับโจทย์ และ EAU UTUC 2025 ให้ CTU แม่นยำที่สุด (sensitivity ~92%) · สไลด์มีเพียงหัวข้อ CT or MRI จึงอาศัย enhancement และ NCCT แยกนิ่ว")
RP(89, 'w_A', " และไม่ enhance — NCCT ในโจทย์ไม่มีนิ่วจึงตัดออก", " — NCCT ในโจทย์ไม่มีนิ่ว")
RP(89, 'w_B', "และดึงเข้าแนวกลาง ไม่มีก้อนในโพรง", " ไม่มีก้อนในโพรง")
RP(89, 'w_B', "ปวดหลังตื้อ ", " ")
RP(89, 'w_D', "มักอยู่ proximal ureter ในวัยหนุ่มสาว", "พบในวัยหนุ่มสาว")
RP(89, 'w_E', "ส่วนใหญ่รัดจากภายนอก ชนิด intrinsic พบน้อย ", "")

F(90, opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 47 เขียนตรงตัวว่า cystoscopy ใช้ search for concomitant bladder cancer และ EAU UTUC 2025 ให้ urethrocystoscopy เป็น strong recommendation · สไลด์ไม่ได้กล่าวถึง single postoperative instillation ที่ EAU แนะนำหลัง RNU",
 variants=["ชาย 70 ปี UTUC ที่ ureter ซ้าย cystoscopy ก่อนผ่าตัดพบ papillary tumor 1.5 cm → TURBT ร่วมในการผ่าตัดเดียวกับ RNU",
  "หลัง RNU + bladder cuff ที่รอยเย็บไม่รั่ว → single intravesical mitomycin C เพื่อลด bladder recurrence",
  "UTUC ที่ cystoscopy ปกติแต่ voided cytology เป็น high-grade ขณะที่ก้อน upper tract เป็น low-grade → หา CIS ด้วย random bladder biopsy และ selective cytology ของ upper tract อีกข้าง"])
RP(90, 'w_B', " และบอกไม่ได้ว่าเซลล์มาจากไตหรือ bladder", "")
RP(90, 'w_E', " ให้ผลบวกลวงจาก myoglobin หรือ hemoglobin และ", "")
save(Q, OUT)
