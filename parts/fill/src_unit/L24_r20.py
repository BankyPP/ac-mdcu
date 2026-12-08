import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r20.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 191, ['s19'],
 stem='A 70-year-old man has mild nocturia. Digital rectal examination reveals a stone-hard, irregular nodule confined to the left lobe of the prostate. Which is the most likely diagnosis and its site of origin?',
 opts=['Adenocarcinoma of the peripheral zone','Benign hyperplasia of the transition zone','Prostatic calculi within the central zone','Urothelial carcinoma of the prostatic urethra','Granulomatous prostatitis after BCG therapy'],
 interp='ชาย 70 ปี อาการน้อย แต่ DRE คลำได้<b>ก้อนแข็งเหมือนหิน ขรุขระ</b> เฉพาะกลีบซ้าย → ถามโรคและ zone ที่เกิด ต้องรู้ว่ามะเร็งต่อมลูกหมากเป็นชนิดใดและทำไม DRE คลำเจอ',
 why='มะเร็งต่อมลูกหมากกว่า 95% เป็น <b>acinar adenocarcinoma</b> และราว <b>70% เกิดที่ peripheral zone</b> ซึ่งอยู่ด้านหลังติดผนังทวารหนัก จึงคลำได้ทาง DRE เป็น<b>ก้อนแข็ง ขรุขระ</b> ในกลีบใดกลีบหนึ่ง ถ้าลามมากต่อมจะแข็งทั้งต่อมผิวขรุขระ · ส่วน transition zone ~20% และ central zone ~5% · ระยะแรกมัก<b>ไม่มีอาการ</b> เพราะก้อนอยู่ห่าง urethra อาการปัสสาวะที่มีจึงมักมาจาก BPH ร่วม · DRE ที่ผิดปกติเป็นข้อบ่งชี้ส่ง PSA + MRI แล้ว biopsy (ก้อนคลำได้ = อย่างน้อย cT2) · โรคที่ต้องแยก: prostatic calculi (คลำได้ crepitus เม็ดเล็กหลายเม็ด) · granulomatous prostatitis · ชีทหน้า 19 <b>"เป็น adenocarcinoma ซึ่งเกิดขึ้นใน peripheral zone ของต่อมลูกหมาก"</b> และ <b>"แข็งเหมือนไม้หรือหิน"</b>',
 wrong={
  'B':'BPH เกิดที่ transition zone ล้อม urethra DRE จะพบต่อมโต<b>เรียบ สมมาตร หยุ่นเหมือนยาง</b> ไม่ใช่ปุ่มแข็งกลีบเดียว และมักมีอาการอุดกั้นชัด · จะถูกถ้าชาย 70 ปีปัสสาวะไม่พุ่งมาหลายปี DRE พบต่อมโตเรียบหยุ่นทั้งสองกลีบ ไม่มีปุ่ม',
  'C':'นิ่วต่อมลูกหมากคลำได้แข็งแต่เป็น<b>เม็ดเล็กหลายเม็ด</b> กดแล้วกรอบแกรบ (crepitus) ไม่ใช่ปุ่มเดี่ยวผิวขรุขระ · จะถูกถ้าชาย 70 ปี DRE คลำได้เม็ดแข็งเล็กหลายเม็ดมี crepitus ภาพรังสีพบเงาหินปูนกลุ่มเล็กกลางต่อม',
  'D':'Urothelial carcinoma ของ prostatic urethra มักลามจาก bladder CIS มี<b>ปัสสาวะเป็นเลือด</b> พบจาก cystoscopy ไม่ใช่ก้อนแข็ง · จะถูกถ้าชาย 70 ปีเคยเป็น bladder CIS ยังมีเลือดในปัสสาวะ biopsy prostatic urethra พบ urothelial carcinoma',
  'E':'Granulomatous prostatitis ทำให้ต่อมแข็งเลียนแบบมะเร็งได้ แต่ต้องมีประวัติ<b>ใส่ BCG เข้ากระเพาะปัสสาวะ</b>หรือติดเชื้อมาก่อน · จะถูกถ้าชาย 70 ปีที่เพิ่งครบ BCG induction สำหรับ bladder cancer แล้ว DRE พบปุ่มแข็ง biopsy พบ granuloma'},
 trap='ผู้ป่วยมีแค่ nocturia จึงเผลอโยงกับ BPH — ตัวแยกคือเนื้อสัมผัส: <b>เรียบหยุ่น = BPH (transition)</b> · <b>แข็งเหมือนหิน ขรุขระ เฉพาะจุด = มะเร็ง (peripheral)</b> อาการปัสสาวะไม่ช่วยแยก',
 summary=['DRE ก้อนแข็งเหมือนหิน ขรุขระ = <b>adenocarcinoma ที่ peripheral zone</b> จนกว่าจะพิสูจน์ได้ว่าไม่ใช่',
  'ตำแหน่ง: peripheral ~70% · transition ~20% · central ~5% · peripheral ติดทวารหนักจึงคลำได้',
  'ระยะแรกไม่มีอาการ · อาการปัสสาวะที่พบมักมาจาก BPH ร่วม · อาการลุกลาม: ปวดกระดูก ไตวายจากท่อไตอุดตันสองข้าง',
  'DRE ผิดปกติ → PSA + MRI → biopsy · ก้อนคลำได้ = อย่างน้อย cT2',
  'แยกโรค: prostatic calculi (crepitus หลายเม็ด) · granulomatous prostatitis (หลัง BCG/ติดเชื้อ) · BPH (เรียบหยุ่น)',
  'ชีทหน้า 19: "คลำพบเป็นตุ่มหรือ nodule แข็งอยู่ใน lobe ใด lobe หนึ่ง"'],
 opinion='เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ชีทหน้า 19 ให้ทั้งชนิด (adenocarcinoma) ตำแหน่ง (peripheral zone) และลักษณะ DRE ตรงกับ Campbell-Walsh-Wein 13e · ชีทฉบับเก่าว่าพบเป็นอันดับ 4 ที่จุฬาฯ และไม่มี MRI ก่อน biopsy (EAU 2025 แนะนำ)',
 mnemonic='<b>"Peripheral = Palpable = Prostate cancer"</b>',
 guide='Campbell-Walsh-Wein Urology 13th ed. (2025) — Pathology of prostatic neoplasia; EAU-EANM-ESTRO-ESUR-ISUP-SIOG Guidelines on Prostate Cancer 2025',
 variants=['ชาย 65 ปี PSA 9 ng/mL DRE ปกติ MRI พบรอยโรค PI-RADS 5 ที่ anterior transition zone → มะเร็งที่ DRE คลำไม่ถึง ต้องทำ targeted biopsy (transperineal เข้าถึงด้านหน้าง่าย)',
  'ชาย 58 ปีไข้หนาวสั่น ปัสสาวะแสบ DRE ต่อมบวมกดเจ็บมาก → acute bacterial prostatitis ห้ามนวดต่อม เลี่ยง biopsy ขณะอักเสบ',
  'ชาย 74 ปี DRE ต่อมแข็งทั้งต่อม ติดแน่นกับผนังเชิงกราน คลำ seminal vesicle แข็ง → มะเร็งลุกลามนอกต่อม cT3–T4 ส่ง biopsy และ staging'])

mk(Q, 192, ['s19'],
 stem='A 72-year-old man with biopsy-proven prostate adenocarcinoma, Gleason score 4 + 3, presents with three weeks of progressive low back pain. Serum alkaline phosphatase is elevated. Which imaging finding is most likely?',
 opts=['Lytic lesions in the skull and ribs','Expansile lytic lesion in a long bone','Sclerotic lesions in the lumbar spine','Multiple cannonball nodules in both lungs','Multiple hypodense lesions in the liver'],
 interp='ชาย 72 ปีมะเร็งต่อมลูกหมาก Gleason 4+3 ปวดหลังมากขึ้น ALP สูง = สงสัยแพร่กระจายไปกระดูก → ถามตำแหน่งและลักษณะรอยโรคบนภาพ ต้องรู้เส้นทางกระจายและชนิดรอยโรคกระดูก',
 why='มะเร็งต่อมลูกหมากกระจายทางเลือดไป<b>กระดูกมากที่สุด (~85–90% ของรายที่แพร่กระจาย)</b> โดยเฉพาะ<b>กระดูกสันหลังส่วนเอว เชิงกราน</b> ซี่โครง และต้นขา เพราะเลือดดำจากต่อมไหลผ่าน <b>Batson vertebral venous plexus</b> ที่ไม่มีลิ้น · รอยโรคเป็น <b>osteoblastic (sclerotic)</b> สร้างกระดูกใหม่ จึงทำให้ <b>ALP สูง</b> ต่างจากมะเร็งส่วนใหญ่ที่เป็น lytic · Gleason 4+3 = 7 คือ <b>ISUP Grade Group 3</b> (ตัวแรก = pattern ที่พบมากสุด ตัวหลัง = pattern รองหรือเกรดสูงสุดใน biopsy) · ปวดหลังในชายมะเร็งต่อมลูกหมากต้องถามอาการทางระบบประสาททุกครั้ง เพราะเสี่ยง <b>spinal cord compression</b> · ชีทหน้า 19 <b>"ไปตามกระแสโลหิตสู่กระดูกสันหลัง และกระดูกอื่น ๆ"</b>',
 wrong={
  'A':'รอย lytic แบบ punched-out ที่กะโหลกและซี่โครงเป็นลักษณะ multiple myeloma ซึ่ง ALP มักปกติเพราะไม่มีการสร้างกระดูก · จะถูกถ้าชาย 72 ปีปวดหลัง โลหิตจาง creatinine สูง serum protein electrophoresis พบ M-spike',
  'B':'รอย lytic ที่พองกระดูก (expansile) เลือดมาเลี้ยงมาก เป็นแบบของ RCC และมะเร็งไทรอยด์ ไม่ใช่รอยสร้างกระดูก · จะถูกถ้าชาย 72 ปีที่เคยผ่าตัดไตจาก clear cell RCC แล้วปวดต้นแขน ภาพรังสีพบรอย lytic พองกระดูก',
  'D':'ก้อนกลมหลายก้อนในปอดแบบ cannonball มาจากการกระจายทางเลือดของ choriocarcinoma ของอัณฑะหรือ RCC มะเร็งต่อมลูกหมากไปปอดได้แต่น้อยกว่ากระดูกมากและไม่อธิบายปวดหลังกับ ALP สูง · จะถูกถ้าชาย 25 ปีมีก้อนอัณฑะ β-hCG สูงมาก ไอเป็นเลือด',
  'E':'รอยโรคเนื้อตับความทึบต่ำหลายก้อนพบบ่อยใน colorectal cancer · มะเร็งต่อมลูกหมากไปตับในระยะท้ายและบ่งพยากรณ์แย่ แต่ไม่ใช่ตำแหน่งแรกที่อธิบายปวดหลัง · จะถูกถ้าชาย 72 ปีเคยผ่าตัด sigmoid cancer CEA สูงขึ้น ALP สูงพร้อม GGT สูง ตับโต'},
 trap='ALP สูงชวนให้คิดถึงตับ และ "มะเร็งไปกระดูก = lytic" ที่จำจากมะเร็งอื่น — ตัวแยก: <b>มะเร็งต่อมลูกหมากไปกระดูกเป็น blastic</b> ที่<b>กระดูกแกนกลาง</b> (lumbar spine เชิงกราน) ผ่าน Batson plexus',
 summary=['มะเร็งต่อมลูกหมากแพร่กระจายไป<b>กระดูกมากที่สุด</b> · lumbar spine เชิงกราน ซี่โครง ต้นขา ผ่าน <b>Batson vertebral venous plexus</b>',
  'รอยโรค <b>osteoblastic (sclerotic)</b> → ALP สูง · lytic เด่นนึกถึง myeloma RCC thyroid',
  'Gleason = pattern หลัก + pattern รอง (หรือเกรดสูงสุด) · 3+3 = GG1 · 3+4 = GG2 · 4+3 = GG3 · 8 = GG4 · 9–10 = GG5',
  '4+3 แย่กว่า 3+4 แม้รวมได้ 7 เท่ากัน เพราะ pattern 4 เป็นส่วนใหญ่',
  'ปวดหลัง + มะเร็งต่อมลูกหมาก → ถามขาอ่อนแรง ชา ปัสสาวะอุจจาระผิดปกติ · มี deficit = cord compression ฉุกเฉิน',
  'ชีทหน้า 19: Gleason "เอาเนื้อมะเร็งจาก 2 ที่มาจัด gradeเป็น 5 grade เมื่อรวมกัน 2 ที่จะได้เป็น 10 grade"'],
 opinion='เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 19 ระบุการกระจายทางเลือดสู่กระดูกสันหลังตรงกับ EAU 2025 · Gleason ในชีทเป็นแบบเดิม (รวม 2–10) ปัจจุบัน ISUP 2014 ไม่ใช้ pattern 1–2 ใน biopsy ต่ำสุดคือ 6 และจัดเป็น Grade Group 1–5',
 mnemonic='<b>"Prostate = Blastic · Batson · Back"</b>',
 guide='EAU-EANM-ESTRO-ESUR-ISUP-SIOG Guidelines on Prostate Cancer 2025; 2014 ISUP Consensus Conference on Gleason Grading (Epstein JI, Am J Surg Pathol 2016); Campbell-Walsh-Wein Urology 13th ed. (2025)',
 variants=['ชาย 75 ปีมะเร็งต่อมลูกหมาก ปวดหลังแล้วขาอ่อนแรงสองข้างภายใน 2 วัน → MRI whole spine ด่วน ให้ dexamethasone ตามด้วย RT หรือผ่าตัด decompression',
  'biopsy 12 cores ส่วนใหญ่เป็น pattern 3 มี pattern 5 เพียงเล็กน้อย → รายงานเป็น 3+5 = 8 (GG4) เพราะใน biopsy ให้นับเกรดสูงสุดเป็นตัวหลัง',
  'ชาย 80 ปีมะเร็งต่อมลูกหมากกระจายกระดูกทั่วตัว Hb ต่ำ เกล็ดเลือดต่ำ → มะเร็งแทรกในไขกระดูก (myelophthisis)'])

mk(Q, 193, ['s20'],
 stem='A 66-year-old man with acute bacterial prostatitis has a serum PSA of 18 ng/mL. How should this result be interpreted?',
 opts=['Confirmation of prostate adenocarcinoma','Likely skeletal metastasis needing bone scan','Prostatic inflammation, not proof of cancer','Indication for prostate biopsy this week','Transient rise from recent urethral catheterization'],
 interp='ชาย 66 ปี acute bacterial prostatitis มี PSA 18 ng/mL → ถามความหมายของ PSA ที่สูงขณะต่อมอักเสบ ต้องรู้ว่า PSA จำเพาะต่ออวัยวะ ไม่จำเพาะต่อมะเร็ง',
 why='PSA เป็นเอนไซม์ (kallikrein-3) ที่เซลล์เยื่อบุต่อมลูกหมากสร้าง ปกติถูกขับเข้าท่อต่อม รั่วเข้าเลือดน้อย เมื่อ<b>โครงสร้างต่อมถูกทำลาย</b> PSA จะรั่วเข้าเลือดมากขึ้นไม่ว่าสาเหตุใด จึงเป็น <b>organ-specific ไม่ใช่ cancer-specific</b> · สาเหตุที่ไม่ใช่มะเร็ง: <b>prostatitis</b> (สูงได้หลายสิบ) · BPH · prostatic infarction · AUR · ใส่สายสวน · biopsy/ TURP · ส่วน DRE ทำให้สูงน้อยมาก · ขณะอักเสบ<b>ห้าม biopsy</b> (เสี่ยง sepsis) ให้รักษาการติดเชื้อแล้ว<b>ตรวจ PSA ซ้ำหลังหายหลายสัปดาห์</b> ถ้ายังสูงจึงเข้าสู่ MRI → biopsy · ไม่ควรให้ยาปฏิชีวนะเพื่อหวังลด PSA ในคนที่ไม่มีอาการติดเชื้อ · ชีทหน้า 20 <b>"serum PSA ไม่มี specificity มากนัก เพราะการที่มีระดับสูงไม่ได้หมายความว่าจะต้องเป็นมะเร็ง"</b>',
 wrong={
  'A':'PSA บอกได้แค่ความเสี่ยง การยืนยันมะเร็งต้องใช้<b>ผลชิ้นเนื้อ</b>เท่านั้น และในผู้ป่วยที่อักเสบ ค่า 18 อธิบายได้จากการอักเสบเอง · ไม่มีสถานการณ์ใดที่ค่า PSA เพียงอย่างเดียวยืนยันชนิดเนื้อเยื่อ เพราะโรคต่อมลูกหมากทุกชนิดทำให้ PSA สูงได้',
  'B':'การส่ง bone scan ใช้หลังยืนยันมะเร็งแล้วและมีความเสี่ยงสูง เช่น PSA &gt;20 หรือ Grade Group 4–5 หรือมีปวดกระดูก ไม่ใช่จาก PSA ที่สูงขณะอักเสบ · จะถูกถ้าชาย 66 ปีที่ biopsy ยืนยันมะเร็ง Gleason 4+4 PSA 45 ปวดสะโพก',
  'D':'การ biopsy ขณะต่อมอักเสบเฉียบพลันเสี่ยงเชื้อเข้ากระแสเลือด และ PSA จะลดลงเองหลังรักษา จึงต้องรอแล้วตรวจซ้ำก่อน · จะถูกถ้าชาย 66 ปีไม่มีอาการติดเชื้อ PSA 18 ซ้ำสองครั้ง DRE มีปุ่มแข็ง MRI พบ PI-RADS 5',
  'E':'การใส่สายสวนปัสสาวะทำให้ PSA สูงชั่วคราวได้จริง แต่ผู้ป่วยในโจทย์ไม่มีประวัติใส่สาย สาเหตุที่อธิบายได้คือการอักเสบของต่อม · จะถูกถ้าชาย 66 ปีที่เจาะ PSA วันเดียวกับที่ใส่สายสวนแก้ acute urinary retention ได้ค่า 18 โดยไม่มีไข้'},
 trap='จำว่า "PSA = tumor marker ของมะเร็งต่อมลูกหมาก" จึงตีความค่าสูงว่าเป็นมะเร็งหรือรีบ biopsy — ตัวแยก: PSA ขึ้นกับ<b>โรคใดก็ได้ของต่อม</b> · ขณะอักเสบให้รักษาก่อนแล้วตรวจซ้ำ',
 summary=['PSA = <b>organ-specific ไม่ใช่ cancer-specific</b> · สูงได้ใน prostatitis BPH infarction AUR สายสวน biopsy TURP',
  'Prostatitis ทำ PSA สูงได้มาก → รักษาก่อน แล้ว<b>ตรวจซ้ำหลังหายหลายสัปดาห์</b>',
  'ห้าม biopsy ขณะต่อมอักเสบ (เสี่ยง sepsis)',
  'ยืนยันมะเร็งต้องใช้ผลชิ้นเนื้อเท่านั้น · PSA บอกความเสี่ยงและใช้ติดตามการรักษา',
  'จุดตัดดั้งเดิม 4 ng/mL · EAU 2025 ใช้ ≥3 ng/mL ในการคัดกรอง และให้ตรวจซ้ำก่อนตัดสินใจ',
  'ยา 5-ARI ลด PSA ราวครึ่งหนึ่ง → คูณ 2 ก่อนแปลผล',
  'ชีทหน้า 20: PSA "จะขึ้นสูงในโรคของต่อมลูกหมากใด ๆ"'],
 opinion='เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 20 ตรงกับ EAU 2025 ว่า PSA จำเพาะต่ออวัยวะไม่จำเพาะต่อมะเร็ง · ชีทใช้คำว่า "ความไวสูง" ซึ่งถูกเพียงบางส่วน เพราะ PSA ≤4 ยังพบมะเร็งได้ราว 15% (PCPT) · ชีทว่า 4–10 พบใน BPH แต่ปัจจุบันช่วงนี้พบมะเร็งได้ราว 1 ใน 4',
 mnemonic='<b>"PSA = Prostate-Specific ไม่ใช่ Cancer-Specific"</b>',
 guide='EAU-EANM-ESTRO-ESUR-ISUP-SIOG Guidelines on Prostate Cancer 2025 — Diagnostic evaluation; AUA/SUO Early Detection of Prostate Cancer Guideline 2023; Campbell-Walsh-Wein Urology 13th ed. (2025)',
 variants=['ชาย 62 ปีกิน finasteride มา 2 ปี PSA 2.4 ng/mL → ค่าที่ปรับแล้วราว 4.8 ต้องแปลผลว่าสูง',
  'ชาย 60 ปีไม่มีอาการ PSA 5.1 ครั้งแรก → ตรวจซ้ำในห้องแล็บเดิมหลังราว 4 สัปดาห์ก่อนส่ง MRI',
  'ชาย 70 ปีหลัง radical prostatectomy PSA จาก undetectable เป็น 0.4 ng/mL → biochemical recurrence เพราะไม่มีต่อมเหลือแล้ว PSA ที่ขึ้นมาจึงมาจากมะเร็ง'])

mk(Q, 194, ['s20'],
 stem='A 65-year-old man has a PSA of 12 ng/mL on repeat testing, and digital rectal examination reveals a firm nodule in the right lobe. He has no urinary symptoms or infection. Which investigation is required to establish a definitive diagnosis?',
 opts=['Cystourethroscopy with bladder biopsy','Image-guided prostate needle biopsy','Multiparametric MRI of the prostate','Whole-body radionuclide bone scan','Fine-needle aspiration of an inguinal node'],
 interp='ชาย 65 ปี PSA 12 ซ้ำ + DRE มีปุ่มแข็ง ไม่มีการอักเสบ = สงสัยมะเร็งต่อมลูกหมากสูง → ถามการตรวจที่<b>ยืนยัน</b>การวินิจฉัย ต้องรู้ว่าอะไรให้ผลชิ้นเนื้อ',
 why='การวินิจฉัยมะเร็งต่อมลูกหมาก<b>แน่นอนได้ด้วยผลชิ้นเนื้อเท่านั้น</b> ซึ่งยังให้ <b>Gleason/ ISUP Grade Group</b> และจำนวน core ที่พบมะเร็ง ใช้จัด risk group · ปัจจุบันทำ <b>MRI ก่อน biopsy</b> เพื่อหาเป้า แล้วทำ <b>targeted + systematic biopsy</b> นำทางด้วย TRUS · EAU 2025 แนะนำ<b>ทาง transperineal</b> (strong) เพราะติดเชื้อน้อยกว่าทางทวารหนัก และเข้าถึงก้อนด้านหน้าและ apex ได้ดี · DRE ผิดปกติร่วมกับ PSA สูงเป็นข้อบ่งชี้ biopsy ชัดเจน แม้ MRI ปกติก็ยังต้องพิจารณา systematic biopsy · ชิ้นเนื้อจาก TURP มาจาก zone ใน จึงอาจพลาดก้อนที่ peripheral zone · ชีทหน้า 20 <b>"การวินิจฉัยมะเร็งต่อมลูกหมากทำได้แน่นอนก็ต่อเมื่อทำการตัดชิ้นเนื้อไปตรวจเท่านั้น"</b>',
 wrong={
  'A':'Cystoscopy ดูเยื่อบุกระเพาะปัสสาวะและท่อปัสสาวะ ใช้ยืนยันมะเร็งกระเพาะปัสสาวะ แต่ไม่เห็นเนื้อในต่อมลูกหมากและแยกมะเร็งจาก BPH ไม่ได้ · จะถูกถ้าชาย 65 ปีปัสสาวะเป็นเลือดไม่ปวด อัลตราซาวนด์พบก้อนยื่นในกระเพาะปัสสาวะ',
  'C':'MRI ใช้หาตำแหน่งที่น่าสงสัยและให้คะแนน PI-RADS ก่อน biopsy ควรทำก่อนจริง แต่บอกได้แค่<b>ความน่าจะเป็น</b> · ไม่มีสถานการณ์ใดที่ MRI ยืนยันมะเร็งต่อมลูกหมากได้ เพราะ PI-RADS 5 ยังเป็น benign ได้ และต้องใช้เกรดจากชิ้นเนื้อวางแผนรักษา',
  'D':'Bone scan ใช้หาการกระจายไปกระดูกหลังทราบว่าเป็นมะเร็งแล้ว รอยโรคบน bone scan ไม่บอกชนิดเซลล์ · ไม่มีสถานการณ์ใดที่ bone scan เป็นการตรวจยืนยันมะเร็งต่อมลูกหมาก เพราะ Paget disease กระดูกหักเก่า และข้อเสื่อมก็ติดสารได้',
  'E':'FNA ต่อมน้ำเหลืองขาหนีบใช้ยืนยันการกระจายของมะเร็งที่ระบายลงขาหนีบ เช่น มะเร็งองคชาต แต่ต่อมลูกหมากระบายไป pelvic node และผู้ป่วยในโจทย์ไม่มีต่อมโต · จะถูกถ้าชาย 65 ปีมีแผลก้อนที่หัวองคชาตร่วมกับคลำต่อมน้ำเหลืองขาหนีบโต'},
 trap='MRI เป็นขั้นตอนที่ guideline ให้ทำก่อน biopsy จึงเลือกเพราะคิดว่า "ขั้นต่อไป" — แต่คำถามคือ<b>ยืนยันการวินิจฉัย</b> MRI ให้แค่ความน่าจะเป็น ผลชิ้นเนื้อจึงเป็นคำตอบเดียว',
 summary=['ยืนยันมะเร็งต่อมลูกหมาก = <b>ผลชิ้นเนื้อเท่านั้น</b> (needle biopsy นำทางด้วยภาพ)',
  'ลำดับปัจจุบัน: DRE/ PSA ผิดปกติ → ตรวจ PSA ซ้ำ → <b>MRI (PI-RADS)</b> → targeted + systematic biopsy',
  'EAU 2025: biopsy ทาง <b>transperineal</b> (ติดเชื้อน้อยกว่า transrectal)',
  'ผลชิ้นเนื้อให้ Gleason/ Grade Group → จัด risk group → เลือก staging และการรักษา',
  'ชิ้นเนื้อจาก TURP มาจาก zone ใน อาจพลาดก้อนที่ peripheral zone',
  'Bone scan/ CT/ MRI ส่วนใหญ่ใช้ staging หลังทราบ dx · ชีทหน้า 20: needle biopsy "จะเข้าถึงเนื้อที่เป็นมะเร็งได้ดีกว่า"'],
 opinion='เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 20 และ EAU 2025 ตรงกันว่าผลชิ้นเนื้อเป็นตัวยืนยัน · ชีทให้ TRUS นำเข็มไป biopsy โดยไม่มี MRI ปัจจุบันแนะนำให้ทำก่อนเพื่อหาเป้าและลดการพบมะเร็งที่ไม่มีนัยสำคัญ และ EAU 2025 เลือกทาง transperineal มากกว่า transrectal',
 mnemonic='<b>"PSA สงสัย · MRI หาเป้า · Biopsy ตัดสิน"</b>',
 guide='EAU-EANM-ESTRO-ESUR-ISUP-SIOG Guidelines on Prostate Cancer 2025 — Diagnostic evaluation; AUA/SUO Early Detection of Prostate Cancer Guideline 2023; NCCN Prostate Cancer Early Detection 2025',
 variants=['ชาย 63 ปี PSA 7 MRI พบ PI-RADS 2 DRE ปกติ PSA density 0.08 → อาจเฝ้าติดตาม PSA โดยยังไม่ biopsy หลังคุยร่วมกัน',
  'ชาย 68 ปี biopsy ครั้งแรกไม่พบมะเร็งแต่ PSA ยังสูงขึ้น MRI พบ PI-RADS 5 ที่ด้านหน้า → ทำ MRI-targeted biopsy ซ้ำ',
  'ชาย 82 ปีโรคร่วมมาก DRE ต่อมแข็งทั้งต่อม PSA 400 มีรอยโรคกระดูกทั่วตัว ปวดมาก → เริ่ม ADT ได้ทันทีควบคู่การเก็บชิ้นเนื้อ ไม่ต้องรอผลจนเสียโอกาสบรรเทาอาการ'])

mk(Q, 195, ['s20'],
 stem='A 58-year-old asymptomatic man with no family history of cancer chooses prostate cancer screening after shared decision-making. Which statement about early detection is most accurate?',
 opts=['A normal DRE excludes clinically significant cancer','An elevated PSA alone establishes the diagnosis','Abdominal ultrasound is the preferred screening test','Screening should have started at age 40 in him','DRE plus PSA detects more cancer than either alone'],
 interp='ชาย 58 ปีไม่มีอาการ ไม่มีประวัติครอบครัว ตัดสินใจคัดกรองหลังคุยร่วมกัน → ถามข้อความที่ถูกเรื่องการคัดกรอง ต้องรู้บทบาทของ PSA กับ DRE เกณฑ์อายุ และจุดตัด PSA',
 why='การคัดกรองใช้ <b>PSA เป็นหลัก</b> (ERSPC: ลดการตายจากมะเร็งต่อมลูกหมากราว 20% แลกกับ overdiagnosis) จึงต้อง<b>คุยร่วมกันก่อน</b> · DRE เดี่ยว ๆ ไวต่ำ แต่จับมะเร็งบางรายที่ PSA ยังไม่สูงได้ (มักเป็นเกรดสูง) → <b>ใช้ DRE ร่วมกับ PSA พบมะเร็งได้มากกว่าวิธีใดวิธีเดียว</b> · กลุ่มอายุ (EAU 2025): เริ่ม <b>50 ปี</b> · <b>45 ปี</b> ถ้ามีญาติเป็นก่อน 60 ปีหรือเชื้อสายแอฟริกัน · <b>40 ปี</b> ถ้าเป็น BRCA2 carrier · ไม่คัดกรองเมื่อคาดว่าจะมีชีวิตอีกไม่ถึง 10–15 ปี · จุดตัดดั้งเดิม 4 ng/mL ปัจจุบัน EAU ใช้ <b>≥3 ng/mL</b> แล้วตรวจซ้ำ → risk calculator/ MRI ก่อนตัดสินใจ biopsy · ไม่มีค่า PSA ใดที่ปลอดภัยแน่นอน · ชีทหน้า 20 <b>"การทำ DRE ร่วมกับ PSA จะทำให้พบมะเร็งต่อมลูกหมากได้ดีกว่าวิธีหนึ่งวิธีใดวิธีเดียว"</b>',
 wrong={
  'A':'ผิดเพราะมะเร็งที่คลำไม่ได้ (cT1c พบจาก PSA) เป็นกลุ่มใหญ่ที่สุดในปัจจุบัน และก้อนด้านหน้าหรือ transition zone นิ้วเอื้อมไม่ถึง · ไม่มีสถานการณ์ใดที่ DRE ปกติตัดมะเร็งที่มีนัยสำคัญออกได้ เพราะ DRE ประเมินได้แค่ผิวด้านหลังของต่อม',
  'B':'ผิดเพราะ PSA เป็นแค่ตัวบอกความเสี่ยง ค่าสูงเกิน 4 พบใน BPH และ prostatitis ได้บ่อย และช่วง 4–10 พบมะเร็งเพียงราว 1 ใน 4 · ไม่มีสถานการณ์ใดที่ PSA สูงเพียงอย่างเดียวใช้แทนผลชิ้นเนื้อเพื่อยืนยันมะเร็ง',
  'C':'ผิดเพราะอัลตราซาวนด์ทางหน้าท้องเห็นต่อมไม่คมชัด แยกก้อนมะเร็งไม่ได้ ใช้วัดขนาดต่อมและปัสสาวะเหลือค้าง · ไม่มีสถานการณ์ใดที่อัลตราซาวนด์หน้าท้องเป็นวิธีคัดกรองมะเร็งต่อมลูกหมาก เพราะไม่มีความไวพอและไม่มีหลักฐานลดการตาย',
  'D':'ผิดสำหรับชายเสี่ยงปกติ ซึ่งเริ่มที่ราว 50 ปี (AUA 45–50 ปี) การเริ่มเร็วสงวนไว้ในกลุ่มเสี่ยงสูง · จะถูกถ้าชาย 46 ปีที่ตรวจพบว่าเป็น BRCA2 carrier หลังน้องสาวเป็นมะเร็งเต้านม ยังไม่เคยตรวจ PSA'},
 trap='คนเลือก A เพราะเชื่อว่าคลำต่อมปกติแล้ววางใจได้ หรือ B เพราะเห็นตัวเลข 4 คุ้นตา — ตัวแยก: <b>PSA + DRE = ประเมินความเสี่ยง</b> ไม่มีตัวใดยืนยันหรือตัดมะเร็งได้เดี่ยว ๆ',
 summary=['<b>DRE + PSA ร่วมกัน</b> พบมะเร็งได้มากกว่าวิธีเดียว · PSA เป็นแกนหลักของการคัดกรอง DRE เป็นตัวเสริม',
  'อายุเริ่ม (EAU 2025): 50 ปี · 45 ปีถ้ามีญาติเป็นก่อน 60 หรือเชื้อสายแอฟริกัน · 40 ปีถ้า BRCA2',
  'ไม่คัดกรองเมื่อคาดว่าจะมีชีวิตอีก &lt;10–15 ปี · ต้องคุยร่วมกันก่อน (overdiagnosis/ overtreatment)',
  'จุดตัด: ดั้งเดิม 4 ng/mL · EAU ใช้ ≥3 → ตรวจซ้ำ → risk calculator/ MRI',
  'PSA ≤4 ยังพบมะเร็งได้ราว 15% (PCPT) · DRE ปกติไม่ตัดมะเร็ง',
  'อัลตราซาวนด์หน้าท้องไม่ใช้คัดกรอง · ชีทหน้า 20: "การทำอัลตราซาวนด์ต่อมลูกหมากทางหน้าท้อง จะไม่ได้ภาพที่คมชัดพอ"'],
 opinion='เห็นด้วยกับคำตอบ E ความมั่นใจค่อนข้างสูง — ข้อความตรงชีทหน้า 20 และ AUA 2023 ยังให้ใช้ DRE ร่วมกับ PSA ได้ · แต่ EAU 2025 ให้ PSA เป็นหลัก ไม่ใช้ DRE เดี่ยวคัดกรอง · ชีทว่า PSA 0–4 ปกติและ 4–10 พบใน BPH ปัจจุบันไม่มีค่าปลอดภัยแน่นอน และ EAU ใช้จุดตัด ≥3',
 mnemonic='<b>"50 ปกติ · 45 ญาติ/ แอฟริกัน · 40 BRCA2"</b>',
 guide='EAU-EANM-ESTRO-ESUR-ISUP-SIOG Guidelines on Prostate Cancer 2025 — Screening and early detection; AUA/SUO Early Detection of Prostate Cancer Guideline 2023; ERSPC 16-year follow-up (Eur Urol 2019)',
 variants=['ชาย 47 ปีพ่อเป็นมะเร็งต่อมลูกหมากตอนอายุ 55 → เข้าเกณฑ์เริ่มตรวจ PSA หลังคุยร่วมกันได้แล้ว',
  'ชาย 84 ปีหัวใจล้มเหลวรุนแรง ไม่มีอาการปัสสาวะ ขอตรวจ PSA ประจำปี → ไม่แนะนำคัดกรอง เพราะคาดชีวิตเหลือน้อย',
  'ชาย 60 ปี PSA 1.5 ng/mL DRE ปกติ → ความเสี่ยงต่ำ เว้นการตรวจครั้งถัดไปได้ราว 2 ปีหรือนานกว่าตามความเสี่ยง'])

mk(Q, 196, ['s20'],
 stem='A 68-year-old man has biopsy-proven prostate adenocarcinoma, Gleason 4 + 5, with a PSA of 32 ng/mL. He has no bone pain or neurologic symptoms. Which investigation is most appropriate next?',
 opts=['Repeat prostate biopsy for confirmation','Flexible cystoscopy of the bladder','Bone scan with CT of abdomen and pelvis','Ultrasonography of both kidneys','Serum prostatic acid phosphatase measurement'],
 interp='ชาย 68 ปีมะเร็งต่อมลูกหมากยืนยันแล้ว Gleason 4+5 PSA 32 = <b>high risk</b> แม้ไม่มีอาการปวดกระดูก → ถามการตรวจขั้นต่อไป ต้องรู้ว่าตอนนี้เป็นขั้น staging ไม่ใช่การวินิจฉัย',
 why='Gleason 4+5 = 9 คือ <b>Grade Group 5</b> และ <b>PSA &gt;20</b> → เข้าเกณฑ์ <b>high risk</b> (EAU: PSA &gt;20 หรือ ISUP 4–5 หรือ cT2c) ซึ่งมีโอกาสแพร่กระจายตั้งแต่ตอนวินิจฉัยสูง แม้ไม่มีอาการ · EAU 2025 (strong): ตรวจหาการแพร่กระจายด้วย <b>PSMA PET/CT ถ้ามี</b> หรืออย่างน้อย <b>CT/ MRI ช่องท้องและเชิงกราน + bone scan</b> เพื่อดูต่อมน้ำเหลืองและกระดูก ผล staging เป็นตัวแยก<b>รักษาเฉพาะที่</b> (ผ่าตัด/ RT + ADT) กับ<b>รักษาทั้งระบบ</b> · กลุ่ม low risk ไม่ต้องทำ staging imaging เพราะโอกาสพบน้อยมาก · การวินิจฉัยครบแล้วจึงไม่ต้อง biopsy ซ้ำ · ชีทหน้า 20 <b>"การทำ isotope bone scan ไม่ใช้เป็นการวินิจฉัย แต่ใช้เมื่อทราบแล้วว่าเป็นมะเร็ง เพื่อตรวจการแพร่กระจายสู่กระดูก"</b>',
 wrong={
  'A':'ผลชิ้นเนื้อยืนยันมะเร็งและให้เกรดแล้ว การเจาะซ้ำไม่เปลี่ยนการรักษาและเพิ่มความเสี่ยงติดเชื้อ · จะถูกถ้าชาย 68 ปี PSA สูงขึ้นต่อเนื่อง MRI พบ PI-RADS 5 แต่ biopsy ครั้งแรกไม่พบมะเร็ง',
  'B':'Cystoscopy ไม่ได้ใช้ staging มะเร็งต่อมลูกหมาก และแยกมะเร็งต่อมลูกหมากจาก BPH ไม่ได้ ใช้หาเหตุของเลือดในปัสสาวะ · จะถูกถ้าชาย 68 ปีปัสสาวะเป็นเลือดสด ไม่ปวด สูบบุหรี่ ยังไม่เคยตรวจหาสาเหตุ',
  'D':'อัลตราซาวนด์ไตใช้หาไตบวมน้ำจากท่อไตถูกกดหรือมะเร็งลามบริเวณ trigone แต่ไม่บอกการกระจายไปกระดูกและต่อมน้ำเหลือง · จะถูกถ้าชาย 68 ปีมะเร็งต่อมลูกหมากลุกลามเฉพาะที่ creatinine สูงขึ้นเร็ว ปัสสาวะออกน้อย',
  'E':'Prostatic acid phosphatase สูงเมื่อมะเร็งกระจายแล้ว แต่ไวและจำเพาะต่ำ ถูก PSA กับ imaging แทนที่แล้ว · ไม่มีสถานการณ์ใดในปัจจุบันที่ PAP เป็นการตรวจ staging ที่เหมาะที่สุด เพราะไม่บอกตำแหน่งรอยโรค'},
 trap='ผู้ป่วยไม่ปวดกระดูกจึงคิดว่าไม่ต้องตรวจหาการกระจาย หรือคิดว่ายังต้องยืนยันซ้ำ — ตัวแยก: <b>dx แล้ว + high risk = staging</b> ทำตามความเสี่ยง ไม่ใช่รออาการ',
 summary=['Biopsy ยืนยันแล้ว + <b>high risk</b> → <b>staging</b>: PSMA PET/CT หรือ CT/ MRI ช่องท้อง-เชิงกราน + bone scan',
  'High risk (EAU): PSA &gt;20 หรือ ISUP Grade Group 4–5 หรือ cT2c · ลุกลามเฉพาะที่ = cT3–4 หรือ cN+',
  'Low risk (PSA &lt;10 + GG1 + cT1–2a) ไม่ต้องทำ staging imaging',
  'Gleason 4+5 = 9 = Grade Group 5',
  'ผล staging แยกรักษาเฉพาะที่ (RP/ RT + ADT) กับรักษาทั้งระบบ',
  'ชีทหน้า 20: CT หรือ MRI "ใช้ในการตรวจการลุกลามของโรคเมื่อทราบว่าเป็นมะเร็งแล้ว"'],
 opinion='เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ชีทหน้า 20 วาง bone scan, CT, MRI เป็นการ staging หลังทราบ dx ตรงกับ EAU 2025 · จุดที่ชีทเก่า: ยังมี acid phosphatase และ IVP ซึ่งเลิกใช้แล้ว และไม่มี PSMA PET/CT ที่ EAU 2025 ให้เลือกก่อนถ้ามีเพราะแม่นกว่า',
 mnemonic='<b>"Biopsy บอกว่าเป็น · Staging บอกว่าไปถึงไหน"</b>',
 guide='EAU-EANM-ESTRO-ESUR-ISUP-SIOG Guidelines on Prostate Cancer 2025 — Staging; NCCN Prostate Cancer v.2025; proPSMA trial (Hofman MS, Lancet 2020)',
 variants=['ชาย 64 ปี Gleason 3+3 ใน 1 core PSA 5 DRE ปกติ → low risk ไม่ต้องส่ง bone scan หรือ PSMA PET พิจารณา active surveillance',
  'ชาย 70 ปี high risk ทำ PSMA PET/CT พบต่อมน้ำเหลืองในเชิงกรานติดสารแต่ไม่มีรอยโรคกระดูก → cN1 ยังรักษาด้วย RT + ADT ระยะยาวได้',
  'ชาย 66 ปีหลัง radical prostatectomy PSA ขึ้นเป็น 0.3 ng/mL → PSMA PET/CT หาตำแหน่งกลับเป็นซ้ำ ไวกว่า bone scan มากที่ PSA ต่ำ'])

mk(Q, 197, ['s21', 's22'],
 stem='A fit 62-year-old man with organ-confined prostate cancer chooses radical prostatectomy. Which complications should counseling before the procedure emphasize?',
 opts=['Hemospermia and urinary tract infection','Rectal bleeding and radiation cystitis','Retrograde ejaculation with preserved erections','Gynecomastia and loss of bone mineral density','Urinary incontinence and erectile dysfunction'],
 interp='ชาย 62 ปีแข็งแรง มะเร็งต่อมลูกหมากจำกัดในต่อม เลือก radical prostatectomy → ถามภาวะแทรกซ้อนที่ต้องแจ้งก่อนผ่าตัด ต้องรู้ว่าผ่าตัดเอาอะไรออกและกระทบโครงสร้างใด',
 why='Radical prostatectomy ตัด<b>ต่อมลูกหมากพร้อม capsule และ seminal vesicles</b> แล้วต่อคอกระเพาะปัสสาวะกับท่อปัสสาวะ (vesicourethral anastomosis) · เสีย internal sphincter ที่คอกระเพาะปัสสาวะและ prostatic urethra เหลือแต่ <b>external sphincter</b> ซึ่งอาจบาดเจ็บ → <b>stress urinary incontinence</b> ส่วนใหญ่ค่อย ๆ ดีขึ้นภายใน 6–12 เดือน (ฝึกขมิบช่วย) ส่วนน้อยรั่วถาวร · <b>neurovascular bundle</b> ข้างต่อมเลี้ยงองคชาต ถ้าบาดเจ็บ → <b>erectile dysfunction</b> ซึ่งพบบ่อยที่สุด แม้ทำ nerve-sparing ก็ฟื้นช้าได้ถึง 2 ปี · ทุกรายจะ<b>ไม่มีน้ำอสุจิ (anejaculation)</b> และมีบุตรเองไม่ได้ · เลือกผ่าตัดในผู้ป่วยแข็งแรงที่คาดว่าจะมีชีวิตอีก &gt;10 ปี · ชีทหน้า 21 <b>"เสี่ยงต่อการกลั้นปัสสาวะไม่ได้ และมักจะตามมาด้วย impotence ยกเว้นจะป้องกันเส้นประสาทที่ไป supply องคชาตไว้"</b>',
 wrong={
  'A':'เลือดในน้ำอสุจิและติดเชื้อทางเดินปัสสาวะเป็นผลแทรกซ้อนเด่นของ<b>การเจาะชิ้นเนื้อต่อมลูกหมาก</b> ไม่ใช่ผลระยะยาวของการตัดต่อมทั้งต่อม · จะถูกถ้าชาย 62 ปี PSA 9 MRI พบ PI-RADS 4 กำลังจะทำ prostate biopsy',
  'B':'เลือดออกทางทวารหนักจาก radiation proctitis และ radiation cystitis เป็นผลของ<b>รังสีรักษา</b> เพราะ rectum และกระเพาะปัสสาวะอยู่ในลำรังสี · จะถูกถ้าชาย 62 ปีมะเร็งจำกัดในต่อม เลือก external beam radiotherapy แทนการผ่าตัด',
  'C':'น้ำอสุจิไหลย้อนเข้ากระเพาะปัสสาวะโดยยังแข็งตัวได้เป็นผลของ <b>TURP</b> ที่ทำลายคอกระเพาะปัสสาวะแต่ไม่แตะเส้นประสาท · หลัง radical prostatectomy ไม่มีน้ำอสุจิเลย · จะถูกถ้าชาย 62 ปี BPH ต่อมโตปานกลาง ปัสสาวะคั่งซ้ำ เลือกทำ TURP',
  'D':'เต้านมโตและกระดูกบางเป็นผลของ<b>การลดฮอร์โมนเพศชายระยะยาว</b> โดยเฉพาะ antiandrogen เดี่ยว ไม่ใช่ผลของการตัดต่อม · จะถูกถ้าชาย 72 ปีมะเร็งกระจายไปกระดูก กำลังเริ่ม androgen deprivation therapy ระยะยาว'},
 trap='จำผลแทรกซ้อนสลับกันระหว่างวิธีรักษา — ตัวแยก: <b>RP = ปัสสาวะเล็ด + ED</b> · <b>RT = ลำไส้ตรง/ กระเพาะปัสสาวะอักเสบ</b> · <b>TURP = retrograde ejaculation</b> · <b>ADT = ร้อนวูบวาบ กระดูกบาง</b>',
 summary=['Radical prostatectomy → <b>urinary incontinence + erectile dysfunction</b> คือสองเรื่องหลักที่ต้องแจ้ง',
  'Incontinence: stress type จาก external sphincter · ส่วนใหญ่ดีขึ้นใน 6–12 เดือน · ฝึก pelvic floor',
  'ED: บาดเจ็บ neurovascular bundle · nerve-sparing ช่วยแต่ฟื้นช้าได้ถึง 2 ปี',
  'ทุกราย: anejaculation (เอา seminal vesicles ออก) · มีบุตรเองไม่ได้',
  'เลือก RP ในผู้ที่แข็งแรงและคาดว่าจะมีชีวิต &gt;10 ปี · ทางเลือก: EBRT/ brachytherapy (ผลแทรกซ้อนทางลำไส้ตรงและกระเพาะปัสสาวะ)',
  'ชีทหน้า 22: เอา "ต่อมลูกหมากและเปลือกต่อมลูกหมาก รวมทั้ง seminal vesicles ออกด้วย"'],
 opinion='เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ชีทหน้า 21 ระบุทั้งการกลั้นปัสสาวะไม่ได้และ impotence ตรง EAU 2025 · ชีทให้อายุไม่เกิน 70 ปัจจุบันใช้ life expectancy &gt;10 ปี · ชีทว่ารังสี "สู้การผ่าตัดไม่ได้" แต่ ProtecT 2023 ไม่พบความต่างของการตายจากมะเร็งระหว่าง RP กับ RT',
 mnemonic='<b>"RP = Rain + Rest" (ปัสสาวะเล็ด + องคชาตพัก)</b>',
 guide='EAU-EANM-ESTRO-ESUR-ISUP-SIOG Guidelines on Prostate Cancer 2025 — Treatment of localised disease; AUA/ASTRO Clinically Localized Prostate Cancer Guideline 2022; ProtecT 15-year outcomes (Hamdy FC, N Engl J Med 2023)',
 variants=['ชาย 64 ปีหลัง RP 18 เดือนยังใส่แผ่นซับวันละ 4 แผ่นแม้ฝึกขมิบ → พิจารณา artificial urinary sphincter',
  'ชาย 60 ปีหลัง nerve-sparing RP 3 เดือนยังแข็งตัวไม่ได้ → เริ่ม PDE5 inhibitor เพื่อ penile rehabilitation',
  'ชาย 66 ปีมะเร็งจำกัดในต่อม เคยผ่าตัดลำไส้ใหญ่และมี inflammatory bowel disease → เลี่ยง EBRT เพราะลำไส้ตรงเสี่ยงอักเสบรุนแรง'])

mk(Q, 198, ['s21'],
 stem='A 74-year-old man with newly diagnosed prostate adenocarcinoma has multiple osteoblastic lesions in the pelvis and ribs and a PSA of 85 ng/mL. He has no neurologic deficit. What is the cornerstone of initial treatment?',
 opts=['Radical prostatectomy','Platinum-based combination chemotherapy','External beam radiotherapy to the prostate','Active surveillance with serial PSA','Androgen deprivation therapy'],
 interp='ชาย 74 ปีมะเร็งต่อมลูกหมากวินิจฉัยใหม่ มีรอยโรค osteoblastic หลายตำแหน่ง PSA 85 = <b>metastatic hormone-sensitive</b> → ถามแกนหลักของการรักษาเริ่มแรก ต้องรู้ว่ามะเร็งนี้ขึ้นกับ androgen',
 why='เซลล์มะเร็งต่อมลูกหมากเติบโตด้วย <b>androgen</b> การตัดฮอร์โมนเพศชายจึงทำให้มะเร็งที่กระจายยุบได้ราว 80% → <b>ADT เป็นแกนหลัก (backbone)</b> ของโรคระยะแพร่กระจาย · วิธีทำ: <b>bilateral orchiectomy</b> (ถาวร เร็ว ถูก) · <b>LHRH agonist</b> (goserelin, leuprolide — มี testosterone flare ต้องให้ antiandrogen ช่วงแรก) · <b>GnRH antagonist</b> (degarelix, relugolix ไม่มี flare) · ปัจจุบัน EAU/ NCCN ให้ <b>ADT + androgen receptor pathway inhibitor</b> (abiraterone, enzalutamide, apalutamide, darolutamide) ± docetaxel ในผู้ที่ทนได้ ไม่ใช้ ADT เดี่ยว · low-volume เพิ่ม RT ที่ต่อม · สุดท้ายมักเข้าสู่ castration-resistant · ชีทหน้า 21 <b>"การรักษาด้วยวิธีนี้จึงมีการตอบสนองที่ดีมาก คือได้ผลประมาณ 80%"</b>',
 wrong={
  'A':'ผ่าตัดเอาต่อมออกรักษาให้หายได้เฉพาะโรคที่ยังอยู่ในต่อม เมื่อกระจายไปกระดูกแล้วการผ่าตัดไม่ควบคุมรอยโรคทั่วร่างกาย · จะถูกถ้าชาย 62 ปีแข็งแรง Gleason 3+4 PSA 8 staging ไม่พบการแพร่กระจาย',
  'B':'เคมีบำบัดกลุ่ม platinum เป็นแกนของมะเร็งเซลล์สืบพันธุ์ในอัณฑะ ส่วนมะเร็งต่อมลูกหมากใช้ docetaxel เป็นตัว<b>เสริม ADT</b> ไม่ใช่แกน · จะถูกถ้าชาย 28 ปี nonseminoma ของอัณฑะ มีก้อนในปอดหลายก้อน β-hCG สูง หลังตัดอัณฑะแล้ว',
  'C':'ฉายรังสีที่ต่อมเพิ่มการรอดชีวิตได้ใน mHSPC กลุ่ม low-volume แต่<b>ต้องให้ร่วมกับ ADT</b> ไม่ใช่แกนหลัก · จะถูกถ้าชาย 75 ปี Gleason 4+3 PSA 12 ไม่มีการแพร่กระจาย ไม่ประสงค์ผ่าตัด',
  'D':'การเฝ้าติดตามด้วย PSA, MRI และ biopsy ซ้ำใช้กับมะเร็งเสี่ยงต่ำที่อาจไม่ก่อปัญหาตลอดชีวิต ไม่ใช่โรคที่กระจายไปกระดูกแล้ว · จะถูกถ้าชาย 65 ปี Gleason 3+3 ใน 2 cores PSA 5 DRE ปกติ'},
 trap='เห็นรอยโรคกระดูกจึงคิดถึงเคมีบำบัดหรือฉายรังสีก่อน — ตัวแยก: มะเร็งต่อมลูกหมากเป็น<b>มะเร็งที่ขึ้นกับฮอร์โมน</b> แกนของโรคกระจายคือ <b>ADT</b> ส่วน docetaxel และ RT เป็นตัวเสริม',
 summary=['มะเร็งต่อมลูกหมากแพร่กระจาย (hormone-sensitive) → <b>ADT เป็นแกนหลัก</b> ตอบสนองราว 80%',
  'วิธี ADT: bilateral orchiectomy · LHRH agonist (มี flare) · GnRH antagonist (ไม่มี flare)',
  'ปัจจุบัน: <b>ADT + ARPI</b> (abiraterone, enzalutamide, apalutamide, darolutamide) ± docetaxel · low-volume เพิ่ม RT ที่ต่อม',
  'เป้าหมาย testosterone ระดับ castrate (&lt;50 ng/dL)',
  'ADT ระยะยาว: ร้อนวูบวาบ กระดูกบาง กล้ามเนื้อลด เบาหวาน โรคหัวใจ → ดูแลกระดูกและ metabolic',
  'ชีทหน้า 21: "ตัดแหล่งผลิต hormone เพศชายออก โดยการทำ orhidectomy"'],
 opinion='เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ชีทหน้า 21 ให้ endocrine therapy ตอบสนองราว 80% ตรงหลักการปัจจุบัน · แต่ชีทยังมี DES ซึ่งเลิกใช้เพราะลิ่มเลือดและโรคหัวใจ และไม่มี ARPI ที่ EAU 2025/ NCCN ให้ร่วมกับ ADT ทุกรายที่ทนได้ เพราะเพิ่มการรอดชีวิตชัดเจน',
 mnemonic='<b>"กระดูกเต็มตัว → ตัดฮอร์โมนก่อน (ADT first)"</b>',
 guide='EAU-EANM-ESTRO-ESUR-ISUP-SIOG Guidelines on Prostate Cancer 2025 — Metastatic hormone-sensitive disease; NCCN Prostate Cancer v.2025; Campbell-Walsh-Wein Urology 13th ed. (2025)',
 variants=['ชาย 72 ปีได้ ADT มา 2 ปี testosterone ระดับ castrate แต่ PSA สูงขึ้นต่อเนื่องและมีรอยโรคใหม่ → castration-resistant ให้ ADT ต่อแล้วเพิ่มยาตัวใหม่',
  'ชาย 78 ปีอยู่ไกล มาตามนัดฉีดยาไม่ได้ อยากจบในครั้งเดียว → bilateral subcapsular orchiectomy',
  'ชาย 70 ปีมีรอยโรคกระดูก 2 จุด ไม่มีอวัยวะภายใน (low-volume) → ADT + ARPI ร่วมกับฉายรังสีที่ต่อมลูกหมาก'])

mk(Q, 199, ['s21'],
 stem='A 70-year-old man with newly diagnosed metastatic prostate cancer has painful thoracic vertebral metastases. Neurologic examination is normal, and MRI shows no cord compression. Monthly goserelin injections are planned. Which should be given with the first injection?',
 opts=['No additional drug is needed','A short course of bicalutamide','Daily oral diethylstilbestrol','Finasteride to block androgen conversion','Dexamethasone with urgent spinal radiotherapy'],
 interp='ชาย 70 ปีมะเร็งต่อมลูกหมากกระจายไปกระดูกสันหลังอก ยังไม่กดไขสันหลัง จะเริ่ม goserelin (LHRH agonist) → ถามยาที่ต้องให้ร่วมเข็มแรก ต้องรู้ปรากฏการณ์ testosterone flare',
 why='LHRH agonist กระตุ้นตัวรับที่ต่อมใต้สมองอย่างต่อเนื่อง ช่วงแรก<b>หลั่ง LH เพิ่ม</b> → testosterone พุ่งขึ้นในไม่กี่วันแรก (<b>flare</b>) ก่อนตัวรับลดจำนวนจนเข้าสู่ระดับ castrate ในราว 2–4 สัปดาห์ · flare ทำให้ปวดกระดูกมากขึ้น ปัสสาวะคั่ง และในรายที่มีรอยโรคกระดูกสันหลังอาจเกิด <b>cord compression</b> · ป้องกันด้วย <b>antiandrogen รุ่นแรก</b> (bicalutamide, flutamide, cyproterone) เริ่มก่อนหรือพร้อมเข็มแรก ให้ต่อระยะสั้นราว 2–4 สัปดาห์ (EAU 2025) · ถ้าเสี่ยงกดไขสันหลังใกล้เกิด ทางเลือกที่ไม่มี flare คือ <b>GnRH antagonist</b> (degarelix, relugolix) หรือ <b>bilateral orchiectomy</b> · ชีทหน้า 21 <b>"การให้ยาประเภทนี้จึงจำเป็นต้องให้ antiandrogen ร่วมไปพร้อมกันเป็นเวลาประมาณ 1 สัปดาห์"</b>',
 wrong={
  'A':'ผิดเพราะ LHRH <b>agonist</b> ทำให้ testosterone สูงขึ้นก่อนจะลด รอยโรคกระดูกสันหลังจึงเสี่ยงจาก flare · จะถูกถ้าชาย 70 ปีรอยโรคกระดูกสันหลังแบบเดียวกันแต่เริ่มด้วย degarelix (GnRH antagonist) ลด testosterone ในไม่กี่วันโดยไม่มี flare',
  'C':'DES เป็น estrogen ที่ยับยั้ง LH ได้และเคยใช้ แต่ทำให้ลิ่มเลือดและโรคหัวใจสูง จึงเลิกใช้ และไม่ได้ใช้กัน flare · ไม่มีสถานการณ์ใดในปัจจุบันที่ DES เป็นยาที่ควรให้ร่วมเข็มแรก เพราะมี antiandrogen และ GnRH antagonist ที่ปลอดภัยกว่า',
  'D':'Finasteride ยับยั้ง 5α-reductase ลดการเปลี่ยน testosterone เป็น DHT ใช้ใน BPH แต่ไม่ปิดกั้นตัวรับ androgen · ไม่มีสถานการณ์ใดที่ finasteride เป็นยาป้องกัน flare เพราะ testosterone ที่พุ่งขึ้นยังจับตัวรับได้โดยตรง',
  'E':'Dexamethasone + ฉายรังสีด่วนเป็นการรักษา<b>ไขสันหลังถูกกด</b> แต่ผู้ป่วยในโจทย์ตรวจระบบประสาทปกติและ MRI ไม่พบการกด · จะถูกถ้าชาย 70 ปีปวดหลังแล้วขาอ่อนแรงสองข้าง MRI พบรอยโรคกระดูกสันหลังอกกดไขสันหลัง'},
 trap='ชื่อ "LHRH agonist" ใช้ลดฮอร์โมน จึงคิดว่าลด testosterone ได้ทันที หรือเห็นรอยโรคกระดูกสันหลังแล้วรีบเลือก dexamethasone — ตัวแยก: <b>agonist = ขึ้นก่อนลง ต้องมี antiandrogen</b> · ไม่มี deficit = ยังไม่ใช่ cord compression',
 summary=['เริ่ม LHRH agonist ในโรคกระจาย → ให้ <b>antiandrogen รุ่นแรกระยะสั้น</b> เริ่มก่อนหรือพร้อมเข็มแรก',
  'Flare: testosterone พุ่งในไม่กี่วันแรก → ปวดกระดูก ปัสสาวะคั่ง <b>cord compression</b>',
  'ระดับ castrate ราว 2–4 สัปดาห์หลังเข็มแรก',
  'ไม่มี flare: GnRH antagonist (degarelix, relugolix) · bilateral orchiectomy → เลือกเมื่อเสี่ยงกดไขสันหลัง',
  'มี deficit = ฉุกเฉิน: dexamethasone + MRI ทั้งแนว + RT หรือผ่าตัด decompression',
  'ชีทหน้า 21: LH-RH analogue "จะกระตุ้นการหลั่ง testosterone ในตอนแรก และหยุดยั้งในระยะต่อมา"'],
 opinion='เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 21 อธิบาย flare และให้ antiandrogen ร่วมตรงกับ EAU 2025 · ชีทให้ราว 1 สัปดาห์ ปัจจุบันให้ต่อ 2–4 สัปดาห์จนพ้น flare · ชีทใช้ ketoconazole ในภาวะฉุกเฉิน ปัจจุบันใช้ GnRH antagonist หรือ orchiectomy',
 mnemonic='<b>"Agonist ขึ้นก่อนลง → Antiandrogen คุมไว้"</b>',
 guide='EAU-EANM-ESTRO-ESUR-ISUP-SIOG Guidelines on Prostate Cancer 2025 — Hormonal therapy; NCCN Prostate Cancer v.2025; Campbell-Walsh-Wein Urology 13th ed. (2025)',
 variants=['ชาย 68 ปีมะเร็งกระจายกระดูกสันหลัง เริ่มชาขา เดินลำบาก ยังไม่ได้ยาฮอร์โมน → orchiectomy หรือ degarelix ลด testosterone ทันที ร่วม dexamethasone และ RT',
  'ชาย 75 ปีต่อมลูกหมากโตมากและปัสสาวะไม่ค่อยออก จะเริ่ม leuprolide → flare อาจทำให้ปัสสาวะคั่ง ให้ antiandrogen ก่อนและเฝ้าระวัง',
  'ชาย 72 ปีกิน bicalutamide เดี่ยวนาน 1 ปีแล้วมีเต้านมโตเจ็บ → ผลข้างเคียงเด่นของ antiandrogen เดี่ยว ป้องกันด้วยการฉายรังสีเต้านมหรือ tamoxifen'])

mk(Q, 200, ['s23'],
 stem='A 60-year-old man with longstanding urethral stricture develops a bulbar urethral mass with bloody discharge. Which diagnosis is most likely?',
 opts=['Fibroepithelial polyp of the posterior urethra','Squamous cell carcinoma of the urethra','Periurethral abscess from stricture','Adenocarcinoma arising in a urethral diverticulum','Condyloma acuminatum of the meatus'],
 interp='ชาย 60 ปีท่อปัสสาวะตีบเรื้อรัง มีก้อนที่ bulbar urethra + น้ำเลือดออกท่อปัสสาวะ → ถามโรคที่เป็นไปได้มากที่สุด ต้องรู้ว่าการระคายเคืองเรื้อรังทำให้เกิดมะเร็งชนิดใดที่ตำแหน่งนี้',
 why='มะเร็งท่อปัสสาวะปฐมภูมิ<b>พบน้อย</b> ในชายสัมพันธ์กับ<b>การระคายเคืองเรื้อรัง</b> ได้แก่ urethral stricture, urethritis/ HPV 16, lichen sclerosus, สวนปัสสาวะซ้ำ → เยื่อบุเปลี่ยนเป็น squamous metaplasia → <b>squamous cell carcinoma</b> ซึ่งเกิดมากที่ <b>bulbar/ bulbomembranous urethra</b> ตรงกับตำแหน่งที่ตีบบ่อย · อาการ: ปัสสาวะลำบากแย่ลงเร็วแม้ขยายท่อ เลือดหรือ discharge ออก คลำได้ก้อน ฝีหรือรูทะลุรอบท่อ · มักวินิจฉัยช้าเพราะนึกว่า stricture กำเริบ · วินิจฉัยด้วย cystourethroscopy + <b>biopsy ทางท่อหรือเข็ม</b> MRI ดูการลุกลาม · ระบายน้ำเหลือง: ส่วนปลาย → <b>inguinal</b> · ส่วนต้น → <b>pelvic</b> · ส่วนปลายพยากรณ์ดีกว่า · ชีทหน้า 23 <b>"ส่วนใหญ่เป็น squamous cell carcinoma, ส่วนน้อยเป็น transitional cell และ adenocarcinoma ตามลำดับ"</b>',
 wrong={
  'A':'Fibroepithelial polyp เป็นติ่งเนื้อมีก้านไม่ร้าย มักพบใน<b>เด็กชาย</b> ใกล้ verumontanum ไม่สัมพันธ์กับ stricture เรื้อรังในผู้ใหญ่ · จะถูกถ้าเด็กชาย 6 ปีปัสสาวะสะดุดเป็นพัก ๆ มีเลือดปน cystoscopy พบติ่งมีก้านใกล้ verumontanum',
  'C':'ฝีรอบท่อปัสสาวะเป็นผลแทรกซ้อนของ stricture จริง แต่เป็นก้อน<b>บวม แดง ร้อน กดเจ็บ</b> มีไข้ ไม่ใช่ก้อนแข็งมีเลือดออก · จะถูกถ้าชาย 60 ปีมี stricture เรื้อรัง ไข้สูง ฝีเย็บบวมแดงกดเจ็บ คลำได้ fluctuation',
  'D':'Adenocarcinoma ในถุงผนังท่อปัสสาวะพบในเพศหญิงเป็นหลัก เกิดจาก urethral diverticulum หรือต่อม Skene ในชายพบน้อยมาก · จะถูกถ้าหญิง 58 ปีมีก้อนที่ผนังช่องคลอดด้านหน้า กดแล้วมีเลือดปนหนองออกท่อปัสสาวะ MRI พบ diverticulum ที่มีเนื้อทึบ',
  'E':'หูดหงอนไก่จาก HPV ชนิดเสี่ยงต่ำ เป็นตุ่มขรุขระที่<b>รูเปิดท่อปัสสาวะ</b>และ fossa navicularis ไม่ลึกถึง bulbar urethra · จะถูกถ้าชาย 25 ปีมีตุ่มหูดคล้ายดอกกะหล่ำที่รูเปิดท่อปัสสาวะ หลังมีเพศสัมพันธ์ไม่ป้องกัน'},
 trap='เห็น stricture เรื้อรังจึงคิดว่าเป็นแค่ผลแทรกซ้อนอักเสบ (ฝี) — ตัวแยก: <b>ก้อนแข็ง + เลือดออก + stricture ที่แย่ลงเร็ว = ต้องคิดถึง SCC</b> และยืนยันด้วยชิ้นเนื้อ',
 summary=['Stricture เรื้อรัง + ก้อนที่ bulbar urethra + เลือดออก → <b>urethral SCC</b>',
  'ปัจจัยเสี่ยงในชาย: stricture · urethritis/ HPV 16 · lichen sclerosus · สวนปัสสาวะซ้ำ · หลัง urethroplasty หรือฉายรังสี',
  'ตำแหน่ง: bulbar/ bulbomembranous มากที่สุด · fossa navicularis',
  'Dx: cystourethroscopy + biopsy ทางท่อหรือเข็ม · MRI ดูการลุกลาม',
  'ส่วนปลาย (penile, fossa navicularis) → inguinal LN · ส่วนต้น (bulbomembranous, prostatic) → pelvic LN',
  'ส่วนปลายพยากรณ์ดีกว่าส่วนต้นชัดเจน',
  'ชีทหน้า 23: "ไม่สมควรจะเปิดเข้าไป biopsy"'],
 opinion='เห็นด้วยกับคำตอบ B ความมั่นใจค่อนข้างสูง — stricture เรื้อรัง + ก้อน bulbar เข้ากับ SCC ตามชีทหน้า 23 · แต่ EAU 2026 (SEER) พบว่าในชายภาพรวม urothelial carcinoma มากสุด (78%) ชีทที่ว่า "ส่วนใหญ่เป็น squamous cell carcinoma" จึงใช้กับ bulbar ที่มี stricture',
 mnemonic='<b>"Stricture เรื้อรัง ระคายนาน → Squamous"</b>',
 guide='EAU Guidelines on Primary Urethral Carcinoma 2026; Campbell-Walsh-Wein Urology 13th ed. (2025) — Tumors of the penis and urethra',
 variants=['หญิง 65 ปีมีเลือดออกจากรูเปิดท่อปัสสาวะ คลำก้อนแข็งที่ distal urethra และต่อมน้ำเหลืองขาหนีบโต → มะเร็งท่อปัสสาวะส่วนปลายกระจายลง inguinal LN',
  'ชาย 63 ปีมะเร็งท่อปัสสาวะส่วนปลายองคชาต ไม่ลุกลามลึก → distal urethrectomy หรือ partial penectomy เว้นขอบตัดให้ปลอดมะเร็ง',
  'ชาย 58 ปีมี SCC ท่อปัสสาวะร่วมกับต่อมน้ำเหลืองขาหนีบโต FNA พบมะเร็ง → inguinal lymph node dissection'])

save(Q, OUT)

# ===== แก้หลังตรวจอิสระ (ผู้ตรวจอิสระ 8 ธ.ค. 2026 · ทับค่าหลัง mk · รันซ้ำได้) =====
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
# 195: EAU 2025 risk-adapted — อายุ 60 PSA &lt;2 = not at risk → เว้นได้ถึง 8 ปี (เดิม "ราว 2 ปี" ผิด)
_R(195, 'variants', 'ชาย 60 ปี PSA 1.5 ng/mL DRE ปกติ → ความเสี่ยงต่ำ เว้นการตรวจครั้งถัดไปได้ราว 2 ปีหรือนานกว่าตามความเสี่ยง',
    'ชาย 60 ปี PSA 1.5 ng/mL (ต่ำกว่า 2) → ไม่อยู่กลุ่มเสี่ยง EAU 2025 ให้เว้นตรวจครั้งถัดไปได้ถึง 8 ปี')
# 197: กระดูกบางมาจาก castration ไม่ใช่ antiandrogen เดี่ยว (antiandrogen เดี่ยวคง BMD)
_S(197, 'wD', 'เต้านมโต (เด่นใน antiandrogen เดี่ยว) และกระดูกบาง (จาก castration ระยะยาว) เป็นผลของ<b>การรักษาด้วยฮอร์โมน</b> ไม่ใช่ผลของการตัดต่อม · จะถูกถ้าชาย 72 ปีมะเร็งกระจายไปกระดูก กำลังเริ่ม androgen deprivation therapy ระยะยาว')
# 199: EAU แนะนำ antiandrogen ระยะสั้นใน M1 — ระยะ 2–4 สัปดาห์เป็นแนวปฏิบัติทั่วไป ไม่ใช่ตัวเลขของ EAU
_R(199, 'why', 'ให้ต่อระยะสั้นราว 2–4 สัปดาห์ (EAU 2025)', 'ให้ระยะสั้นราว 2–4 สัปดาห์ (EAU 2025 แนะนำใน M1)')
# 200: ให้ SCC ชัด ไม่กำกวมกับฝี — ก้อนแข็ง ไม่เจ็บ (stem ยัง ≤20 คำ)
_S(200, 'stem', 'A 60-year-old man with longstanding urethral stricture has a hard, nontender bulbar urethral mass and bloody discharge. Most likely diagnosis?')
_R(200, 'interp', 'มีก้อนที่ bulbar urethra + น้ำเลือดออกท่อปัสสาวะ', 'มี<b>ก้อนแข็ง ไม่เจ็บ</b>ที่ bulbar urethra + น้ำเลือดออกท่อปัสสาวะ')
_R(200, 'trap', 'ก้อนแข็ง + เลือดออก + stricture ที่แย่ลงเร็ว = ต้องคิดถึง SCC', 'ก้อนแข็ง ไม่เจ็บ ไม่มีไข้ + เลือดออก บน stricture เรื้อรัง = ต้องคิดถึง SCC')
_R(200, 'wC', 'ไม่ใช่ก้อนแข็งมีเลือดออก', 'ไม่ใช่ก้อนแข็งไม่เจ็บ')
save(Q, OUT)
