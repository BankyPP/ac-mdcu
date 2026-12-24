import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r19.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 181, ['s14'],
 stem='A 68-year-old man reports a weak urinary stream, hesitancy, and nocturia for two years. Digital rectal examination reveals a symmetrically enlarged, smooth, rubbery prostate without nodules. PSA is 2.1 ng/mL. Which best describes the underlying pathologic change responsible for his symptoms?',
 opts=['Adenocarcinoma arising in the peripheral zone','Granulomatous inflammation after bacterial infection','Cystic dilatation of a midline Müllerian duct remnant','Fibrotic narrowing of the bladder neck after prior surgery','Stromal and glandular hyperplasia in the transition zone'],
 interp='ชาย 68 ปี LUTS แบบอุดกั้น 2 ปี DRE ต่อมโต<b>เรียบ สมมาตร หยุ่น ไม่มีก้อน</b> PSA ปกติ = ลักษณะ <b>BPH</b> → ถามพยาธิสภาพจริงของการโต ต้องรู้ว่าเป็น hyperplasia ของเนื้อเยื่ออะไร และเกิดที่ zone ไหน',
 why='BPH คือการเพิ่ม<b>จำนวนเซลล์ (hyperplasia)</b> ไม่ใช่เนื้องอก เกิดทั้ง<b>เยื่อบุต่อม (glandular epithelium)</b> และ <b>stroma ที่เป็น fibromuscular</b> เป็น nodule เริ่มที่ <b>transition zone</b> และ periurethral glands ซึ่งล้อม prostatic urethra จึงบีบท่อได้แม้ต่อมโตไม่มาก และดันเนื้อรอบนอกออกไปเป็น<b>เปลือก (surgical capsule)</b> — การผ่าตัด BPH จึงเอาแกนในออกเหลือเปลือก · ต่างจาก<b>มะเร็งต่อมลูกหมาก ~70% เกิดที่ peripheral zone</b> ด้านหลังติดทวารหนัก จึงคลำได้เป็นก้อนแข็งทาง DRE · การอุดกั้นมีทั้ง <b>static</b> (ก้อนเนื้อ) และ <b>dynamic</b> (smooth muscle tone ผ่าน α1-receptor) ซึ่งเป็นเป้าของยาคนละกลุ่ม ขนาดต่อมจึงไม่สัมพันธ์ตรงกับอาการ · ปัจจัยหลักคือ<b>อายุ + androgen (DHT)</b> · ชีทหน้า 14 <b>"เป็น hyperplasia ของทั้ง glandular tissue และ stroma ซึ่งเป็น fibromuscular tissue"</b>',
 wrong={
  'A':'มะเร็งต่อมลูกหมากเกิดที่ peripheral zone จริง แต่ DRE จะคลำได้<b>ก้อนแข็ง ขรุขระ</b> และมักไม่มีอาการจนลุกลาม ไม่ใช่ต่อมเรียบหยุ่นกับ PSA 2.1 · จะถูกถ้าชาย 70 ปีปัสสาวะลำบาก DRE คลำได้ก้อนแข็งเป็นปุ่มที่กลีบซ้าย PSA 28 ng/mL',
  'B':'Granulomatous prostatitis เกิดจากสารคัดหลั่งรั่วออกนอกท่อต่อมหลังติดเชื้อ ต่อมแข็งเป็นก้อนคล้ายมะเร็ง ไม่ใช่ต่อมโตเรียบ · จะถูกถ้าชาย 60 ปีที่ 6 สัปดาห์หลังรักษา acute bacterial prostatitis ต่อมแข็งเป็นก้อน PSA สูง',
  'C':'Müllerian duct cyst เป็นถุงน้ำแต่กำเนิดแนวกลางหลังต่อม พบในชายอายุน้อย ทำให้ปัสสาวะติดขัดหรือ hemospermia แต่ไม่ทำให้ต่อมโตทั้งต่อม · จะถูกถ้าชาย 28 ปีปัสสาวะไม่พุ่ง TRUS พบถุงน้ำรูปหยดน้ำกลางต่อมเหนือ verumontanum',
  'D':'Bladder neck contracture = พังผืดรัดคอกระเพาะปัสสาวะหลังผ่าตัดต่อม แต่ผู้ป่วยในโจทย์ไม่เคยผ่าตัดและต่อมยังโต · จะถูกถ้าชาย 66 ปีที่ 4 เดือนหลัง radical prostatectomy ปัสสาวะค่อย ๆ ไม่พุ่ง cystoscopy พบคอตีบเป็นวงพังผืด'},
 trap='คำว่า "adenoma" และชื่อเก่า "hypertrophy" ทำให้คิดว่าเป็นเนื้องอก หรือจำ zone สลับกับมะเร็ง — ตัวแยก: <b>BPH = hyperplasia gland + stroma ที่ transition zone (แกนใน)</b> · <b>CA = peripheral zone (รอบนอก คลำได้)</b>',
 summary=['BPH = <b>hyperplasia ของ gland + stroma (fibromuscular)</b> ที่ <b>transition zone</b> และ periurethral รอบ prostatic urethra',
  'ต่อมที่โตดันเนื้อรอบนอกเป็น<b>เปลือก (surgical capsule)</b> → ผ่าตัดเอาแกนในออก เหลือเปลือก',
  'Zone ปกติ: peripheral ~70% · central ~25% · transition ~5% · <b>มะเร็ง ~70% ที่ peripheral zone</b> → คลำได้ทาง DRE',
  'DRE: BPH เรียบ สมมาตร หยุ่น · มะเร็งแข็ง ขรุขระ เป็นปุ่ม',
  'อุดกั้น = static (ก้อน) + dynamic (α1 smooth muscle tone) · ขนาดต่อมไม่สัมพันธ์ตรงกับอาการ',
  'ปัจจัยหลัก: อายุ + androgen (DHT) · ชีทหน้า 14: ก้อน "มีลักษณะเป็นเหมือน adenoma แต่ความจริงแล้วเป็น hyperplasia"'],
 opinion='เห็นด้วยกับคำตอบ E ความมั่นใจสูง — DRE และ PSA เข้ากับ BPH และ hyperplasia ที่ transition zone เป็นความรู้มาตรฐาน · ชีทหน้า 14 ว่าก้อนอยู่ "ส่วนในของต่อมลูกหมาก" ตรงกับ transition zone แต่ไม่ใช้ชื่อ zone และให้สาเหตุแค่ hormonal imbalance (ปัจจุบัน อายุ + DHT)',
 mnemonic='<b>"BPH โตจากใน (Transition) · CA โตจากนอก (Peripheral)"</b>',
 guide='Campbell-Walsh-Wein Urology 13th ed. (2025) — Benign prostatic hyperplasia: etiology and pathophysiology; EAU Guidelines on Management of Non-neurogenic Male LUTS 2025',
 variants=['ชาย 60 ปี DRE พบปุ่มแข็งด้านหลังกลีบขวา ต่อมไม่โต ไม่มีอาการ → นึกถึงมะเร็งที่ peripheral zone ส่ง PSA + MRI ก่อน biopsy',
  'ชาย 72 ปีต่อมโตเพียง 30 mL แต่อาการอุดกั้นรุนแรง → อาจมี median lobe ยื่นเข้ากระเพาะปัสสาวะ ขนาดต่อมไม่บอกความรุนแรง',
  'ชาย 75 ปีหลัง TURP ผลชิ้นเนื้อพบ adenocarcinoma ปนเล็กน้อย → มะเร็งเกิดใน transition zone ได้ราว 20% จึงพบโดยบังเอิญจากเนื้อที่คว้าน (T1a หรือ T1b)'])

mk(Q, 182, ['s15'],
 stem='A 64-year-old man has bothersome weak stream and nocturia. Which is NOT part of his routine initial evaluation?',
 opts=['Digital rectal examination','International Prostate Symptom Score','Urinalysis','Review of current medications','Intravenous urography'],
 interp='ชาย 64 ปี LUTS ที่รบกวน = สงสัย BPH → ถามการตรวจที่<b>ไม่อยู่ใน</b> initial evaluation แบบ routine ต้องรู้ชุดการตรวจพื้นฐานตาม guideline และรู้ว่าการถ่ายภาพทางเดินปัสสาวะส่วนบนใช้เมื่อมีข้อบ่งชี้เท่านั้น',
 why='Initial evaluation ของ male LUTS (EAU 2025 · AUA 2023) = <b>ประวัติรวมยาที่ใช้ + IPSS</b> (0–7 น้อย · 8–19 ปานกลาง · 20–35 มาก + คะแนน bother) · <b>DRE</b> ประเมินขนาดและความแข็ง · <b>urinalysis</b> หา infection/hematuria · <b>PSA</b> เมื่อผลจะเปลี่ยนการรักษาหรือคาดว่ามีชีวิต &gt;10 ปี · PVR และ uroflowmetry โดยเฉพาะก่อนทำหัตถการ · <b>imaging ทางเดินปัสสาวะส่วนบนไม่ routine</b> ทำเมื่อมี hematuria, UTI ซ้ำ, นิ่ว, PVR สูงหรือ Cr สูง และใช้ <b>ultrasound</b> ไม่ฉีดสี · IVU ต้องใช้สารทึบรังสี ประเมินขนาดต่อมไม่แม่น และไม่เปลี่ยนการรักษา BPH จึงเลิกใช้ในบทบาทนี้ · cystoscopy และ urodynamics ก็ไม่ทำทุกราย · ชีทหน้า 15 <b>"การตรวจด้วย IVP ไม่สู้จะให้ความแม่นยำในการประมาณขนาดของต่อมลูกหมาก"</b>',
 wrong={
  'A':'ข้อความถูก: DRE เป็นการตรวจพื้นฐานทุกราย ประเมินขนาดต่อมคร่าว ๆ (ช่วยเลือก 5ARI) หาก้อนแข็งของมะเร็ง และดู anal tone กับ perianal sensation ที่บอกสาเหตุทางระบบประสาท · ชีทหน้า 15 ให้การคลำทางทวารหนักเป็นวิธีวินิจฉัยหลัก',
  'B':'ข้อความถูก: IPSS 7 ข้อ (อาการ voiding + storage) คะแนน 0–35 + คำถาม quality of life ใช้แบ่งความรุนแรงเพื่อเลือก watchful waiting ยา หรือผ่าตัด และใช้ติดตามผลการรักษา เป็น routine ตามทั้ง EAU และ AUA',
  'C':'ข้อความถูก: urinalysis ทำทุกราย เพราะ UTI, hematuria จากมะเร็งกระเพาะปัสสาวะหรือนิ่ว และ glycosuria จากเบาหวานที่ทำให้ปัสสาวะบ่อย ให้อาการคล้าย LUTS ได้ ถ้าผิดปกติต้องสืบค้นต่อก่อนสรุปว่าเป็น BPH',
  'D':'ข้อความถูก: ทบทวนยาเป็นส่วนของประวัติทุกราย เพราะยา anticholinergic, antihistamine, pseudoephedrine, opioid และ TCA ทำให้ปัสสาวะไม่ออก ส่วน diuretic ทำให้ปัสสาวะบ่อย — ปรับยาอาจแก้อาการได้โดยไม่ต้องรักษา BPH'},
 trap='ตำราเก่าใช้ IVP ประเมินไตและต่อมโตทุกราย คนจึงคิดว่าต้องถ่ายภาพไต — ตัวแยก: initial evaluation = <b>ประวัติ + ยา + IPSS + DRE + UA</b> (± PSA, PVR) · ภาพทางเดินปัสสาวะส่วนบนเมื่อมีข้อบ่งชี้ และใช้ ultrasound',
 summary=['Initial evaluation LUTS/BPH: <b>ประวัติ + ทบทวนยา + IPSS + DRE + urinalysis</b> ทุกราย · ไม่ใช้ IVU',
  'IPSS: 0–7 mild · 8–19 moderate · 20–35 severe + คะแนน bother',
  'PSA: เมื่อผลจะเปลี่ยนการรักษาหรือคาดชีวิต &gt;10 ปี · ช่วยประมาณขนาดต่อม',
  'PVR + uroflowmetry: ก่อนเริ่มหัตถการ · Qmax ต่ำแยก obstruction จาก detrusor อ่อนแรงไม่ได้',
  'Upper tract ultrasound เมื่อ hematuria, UTI ซ้ำ, นิ่ว, PVR สูง, Cr สูง · ไม่ routine',
  'Cystoscopy เมื่อ hematuria หรือวางแผนผ่าตัด · urodynamics เมื่อสงสัย detrusor ผิดปกติหรือ neurogenic',
  'ชีทหน้า 15: การตรวจเพิ่มเหล่านี้ "ไม่ได้ทำทุกราย"'],
 opinion='เห็นด้วยกับคำตอบ E ความมั่นใจสูง — EAU 2025 และ AUA 2023 ไม่ทำ upper tract imaging routine และไม่ใช้ IVU · ชีทหน้า 15 (ฉบับเก่า) จัด cystoscopy เป็นวิธีวินิจฉัยหลักคู่กับ DRE ปัจจุบันทำเมื่อ hematuria หรือก่อนผ่าตัด และชีทไม่ได้พูดถึง urinalysis กับการทบทวนยา',
 mnemonic='<b>"LUTS เริ่มด้วย 4 อย่างง่าย: ซักประวัติ-ยา · IPSS · DRE · UA"</b>',
 guide='EAU Guidelines on Management of Non-neurogenic Male LUTS 2025 — Diagnostic evaluation; AUA Guideline: Management of LUTS attributed to BPH (2021, amended 2023)',
 variants=['ชาย 66 ปี LUTS + urinalysis พบ RBC 20/HPF ไม่มี infection → hematuria workup: CT urography + cystoscopy ก่อนสรุปว่าเป็น BPH',
  'ชาย 70 ปี LUTS เริ่มหลังได้ยาแก้หวัดที่มี pseudoephedrine → หยุดยาก่อน อาการอาจหายเองโดยไม่ต้องรักษา BPH',
  'ชาย 68 ปี LUTS + PVR 450 mL Cr สูง → ultrasound ไตหา hydronephrosis และคาสายระบาย',
  'ชาย 62 ปีมีเบาหวาน LUTS ไม่ดีขึ้นด้วย α-blocker และมี neuropathy → urodynamics แยก detrusor underactivity'])

mk(Q, 183, ['s15'],
 stem='A 60-year-old man undergoes abdominal ultrasonography for vague dyspepsia, and his prostate is incidentally estimated at 50 g. A friend recently had surgery for a similar-sized gland. He has an IPSS of 2, normal urinalysis, a PSA of 1.4 ng/mL, and a post-void residual of 20 mL. What is the most appropriate management?',
 opts=['Transurethral resection of the prostate','Reassurance and no treatment','Transrectal ultrasound-guided prostate biopsy','Daily tamsulosin to prevent urinary retention','Open simple prostatectomy for the large gland'],
 interp='ชาย 60 ปี<b>ไม่มีอาการ</b> (IPSS 2) UA, PSA, PVR ปกติ แต่ ultrasound บังเอิญพบต่อม 50 g → ถามว่าต่อมโตอย่างเดียวต้องรักษาไหม หลักคือรักษา<b>อาการที่รบกวนและภาวะแทรกซ้อน</b> ไม่ใช่ขนาดต่อม',
 why='การรักษา BPH ตั้งตาม <b>อาการที่รบกวน (bother)</b> และ<b>ภาวะแทรกซ้อน</b> ไม่ใช่ขนาดต่อม — ขนาดสัมพันธ์กับอาการไม่ดี บางรายต่อม 80 g ไม่มีอาการ บางรายต่อม 30 g อาการมาก · ผู้ป่วยในโจทย์ IPSS 2 (mild 0–7) ไม่มี retention, UTI, นิ่ว, hematuria หรือไตเสื่อม PVR ต่ำ และ PSA เข้ากับขนาดต่อม → <b>ไม่มีข้อบ่งชี้ผ่าตัด ยา หรือ biopsy</b> อธิบายให้มั่นใจ บอกอาการที่ควรกลับมา และทบทวนอาการเป็นระยะ · ต่อม &gt;30–40 mL และ PSA &gt;1.5 เป็น<b>ปัจจัยเสี่ยงการดำเนินโรค</b> แต่ 5ARI ใช้เมื่อ<b>มี LUTS</b> ร่วมด้วย · ข้อบ่งชี้ผ่าตัด = refractory retention, UTI ซ้ำ, นิ่ว, gross hematuria ซ้ำ, ไตวายจาก BPH, อาการรบกวนที่ยาไม่ได้ผล · ชีทหน้า 15 ต่อมโตโดยไม่มีอาการ <b>"ไม่ได้เป็นข้อบ่งชี้ว่าจะต้องผ่าตัด"</b>',
 wrong={
  'A':'TURP เป็นการผ่าตัดมาตรฐานของ BPH แต่ใช้เมื่อมีข้อบ่งชี้ ไม่ใช่เพราะต่อมโต ผ่าคนไม่มีอาการได้แต่ความเสี่ยง · จะถูกถ้าชาย 70 ปีต่อม 50 g เกิด AUR ซ้ำ ถอดสายไม่สำเร็จแม้ได้ α-blocker และฟิตต่อการผ่าตัด',
  'C':'Biopsy ใช้เมื่อสงสัยมะเร็ง — PSA 1.4 ในต่อม 50 g (PSA density ~0.03) และไม่มีก้อนบ่งว่าความเสี่ยงต่ำ ขนาดต่อมไม่ใช่ข้อบ่งชี้ biopsy · จะถูกถ้าชาย 62 ปี PSA 9 ng/mL DRE คลำได้ก้อนแข็งกลีบซ้าย และ MRI พบรอยโรค PI-RADS 5',
  'D':'α-blocker รักษาอาการ ไม่ป้องกัน retention ในคนไม่มีอาการ และมีผลข้างเคียง hypotension · จะถูกถ้าชาย 72 ปีที่คาสายจาก AUR ครั้งแรกจาก BPH กำลังจะถอดสาย → ให้ tamsulosin 2–3 วันก่อนถอด ช่วยให้ถอดสำเร็จและลด retention ซ้ำ',
  'E':'Open simple prostatectomy ใช้กับต่อมใหญ่มาก (&gt;80 mL) ที่มีข้อบ่งชี้ผ่าตัด ต่อม 50 g ไม่ใหญ่พอและไม่มีอาการ · จะถูกถ้าชาย 74 ปีต่อม 150 mL AUR ซ้ำแม้ได้ยา มีนิ่วกระเพาะปัสสาวะก้อนใหญ่ และโรงพยาบาลไม่มี HoLEP'},
 trap='ล่อด้วย "ต่อมโตเกือบ 2.5 เท่าของปกติ" และเพื่อนที่ผ่าตัดไป คนจึงคิดว่าต่อมใหญ่ต้องผ่า — ตัวแยก: ถามก่อนว่า<b>มีอาการรบกวนหรือภาวะแทรกซ้อนไหม</b> ถ้าไม่มี = ไม่รักษา แม้ต่อมจะใหญ่',
 summary=['<b>ต่อมโตแต่ไม่มีอาการ ≠ ข้อบ่งชี้ผ่าตัดหรือยา</b> → อธิบายและติดตามอาการ',
  'ตัดสินการรักษาจาก <b>IPSS + bother + ภาวะแทรกซ้อน</b> ไม่ใช่จากกรัมของต่อม',
  'ข้อบ่งชี้ผ่าตัด: refractory retention · UTI ซ้ำ · นิ่วกระเพาะปัสสาวะ · gross hematuria ซ้ำ · ไตวายจาก BPH · อาการที่ยาไม่ได้ผล',
  'ต่อมปกติ ~20 g · ต่อม &gt;30–40 mL + PSA &gt;1.5 = เสี่ยงดำเนินโรค แต่ให้ 5ARI เมื่อมี LUTS เท่านั้น',
  'Biopsy ตาม PSA, DRE, MRI ไม่ใช่ตามขนาดต่อม · PSA density = PSA ÷ ปริมาตร',
  'ชีทหน้า 15: พบโดยคลำ ส่องกล้อง หรืออัลตราซาวนด์ ก็ไม่เป็นข้อบ่งชี้ผ่าตัด'],
 opinion='เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 15 ระบุชัดว่าต่อมโตโดยไม่มีอาการไม่ใช่ข้อบ่งชี้ผ่าตัด ตรงกับ AUA 2023 และ EAU 2025 ที่รักษาตาม bother และภาวะแทรกซ้อน · "no treatment" ไม่ใช่ไม่ติดตาม ควรสอนอาการที่ต้องกลับมา และแยกคุยเรื่องคัดกรองมะเร็ง',
 mnemonic='<b>"รักษาคน ไม่ใช่รักษากรัม"</b>',
 guide='AUA Guideline: Management of LUTS attributed to BPH (2021, amended 2023) — Surgical indications; EAU Guidelines on Management of Non-neurogenic Male LUTS 2025',
 variants=['ชาย 66 ปีต่อม 25 g แต่ IPSS 24 รบกวนมาก → เริ่ม α-blocker ได้เลย แม้ต่อมไม่โต',
  'ชาย 70 ปีต่อม 40 g ไม่มีอาการ แต่ ultrasound พบ hydronephrosis 2 ข้าง PVR 600 mL Cr สูง → silent chronic retention = ข้อบ่งชี้คาสายและผ่าตัด',
  'ชาย 64 ปี IPSS 9 ต่อม 55 mL PSA 2.5 bother ปานกลาง → ยาได้ และ 5ARI มีที่ใช้เพราะต่อมโตร่วมกับมีอาการ'])

mk(Q, 184, ['s16'],
 stem='A 63-year-old man with moderate bothersome LUTS starts tamsulosin. Which statement about this drug is correct?',
 opts=['It shrinks the gland by blocking androgen conversion','It relaxes the detrusor by blocking muscarinic receptors','It must be avoided in men taking nitrates for angina','It lowers outlet resistance without shrinking the gland','It relaxes the detrusor through beta-3 receptor stimulation'],
 interp='ชาย 63 ปี LUTS ปานกลางที่รบกวน เริ่ม <b>tamsulosin</b> → ถามคุณสมบัติของยา ต้องรู้ว่า α1-blocker ออกฤทธิ์ที่ไหน แก้ส่วนใดของการอุดกั้น และทำอะไรไม่ได้',
 why='Tamsulosin = <b>α1A-adrenergic blocker</b> คลาย smooth muscle ที่ bladder neck, prostatic capsule และ stroma → ลด <b>dynamic component</b> ของการอุดกั้น ปัสสาวะพุ่งขึ้นภายใน<b>วันถึงสัปดาห์</b> (IPSS ลด ~30–40%) แต่<b>ไม่ลดขนาดต่อม ไม่ลด PSA</b> และไม่ลดความเสี่ยง AUR หรือการผ่าตัดระยะยาว หยุดยาอาการกลับ · ผลข้างเคียง: <b>orthostatic hypotension</b> และเวียนศีรษะ (มากกับ terazosin, doxazosin ที่ไม่ selective → เริ่มขนาดต่ำ กินก่อนนอน) · <b>ejaculatory dysfunction</b> (tamsulosin, silodosin) · <b>intraoperative floppy iris syndrome</b> → แจ้งจักษุแพทย์ก่อนผ่าต้อกระจก · เป็นยาแรกของ LUTS ปานกลาง–มากที่รบกวน · ชีทหน้า 16 <b>"แต่จะไม่มีผลต่อขนาดของต่อมลูกหมาก เมื่อหยุดยาก็จะกลับมีอาการขึ้นใหม่อีก"</b>',
 wrong={
  'A':'การลดขนาดต่อมโดยยับยั้งการเปลี่ยน testosterone เป็น DHT คือกลไก 5ARI ใช้เวลาหลายเดือน ไม่ใช่ α-blocker · จะถูกถ้าชาย 68 ปี LUTS ต่อม 65 mL เริ่มกิน finasteride',
  'B':'การคลาย detrusor ด้วยการบล็อก muscarinic receptor คือ antimuscarinic สำหรับอาการ storage (urgency, frequency) · จะถูกถ้าชาย 66 ปี urgency และ frequency เด่น PVR 30 mL เริ่มกิน solifenacin',
  'C':'ข้อห้ามใช้ร่วมกับ nitrate เป็นของ PDE5 inhibitor เพราะความดันตกรุนแรง α-blocker แค่ต้องระวังความดัน · จะถูกถ้าชาย 60 ปี LUTS ร่วมกับ erectile dysfunction เริ่มกิน tadalafil 5 mg ทุกวัน',
  'E':'การกระตุ้น β3-receptor ให้ detrusor คลายตัวคือ mirabegron ใช้กับ overactive bladder ไม่มีผลข้างเคียงแบบ anticholinergic · จะถูกถ้าชาย 75 ปี urgency incontinence มีภาวะสมองเสื่อม PVR ต่ำ เริ่มกิน mirabegron'},
 trap='คนจำว่า "ยา BPH ทำให้ต่อมเล็กลง" จึงเลือกกลไก 5ARI หรือสับสนยา storage symptoms — ตัวแยก: <b>α-blocker = คลายกล้ามเนื้อ เร็ว ไม่ลดขนาด</b> · <b>5ARI = ลดขนาด ช้า ต้องต่อมโต</b>',
 summary=['α1-blocker: <b>คลาย smooth muscle ที่ bladder neck และต่อม</b> → ลดการอุดกั้นแบบ dynamic · <b>ไม่ลดขนาดต่อม</b>',
  'ผลเร็วในวันถึงสัปดาห์ · IPSS ลด ~30–40% · หยุดยาอาการกลับ',
  'ไม่ลด PSA และไม่ลดความเสี่ยง AUR หรือการผ่าตัดระยะยาว (ต่างจาก 5ARI)',
  'ผลข้างเคียง: orthostatic hypotension · ejaculatory dysfunction · floppy iris syndrome ตอนผ่าต้อกระจก',
  'ยา: tamsulosin, alfuzosin, silodosin (uroselective) · terazosin, doxazosin (ความดันตกมากกว่า)',
  'ชีทหน้า 16: ยาที่ "สกัดกั้นฤทธิ์ของประสาท sympathetic" และ "มีผลต่อความดันโลหิตบ้าง"'],
 opinion='เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ชีทหน้า 16 เขียนกลไกและข้อจำกัดของ α-blocker ตรงกับ EAU 2025 และ AUA 2023 · ชีทไม่ได้กล่าวถึง ejaculatory dysfunction และ floppy iris syndrome ซึ่งปัจจุบันต้องแจ้งผู้ป่วยก่อนเริ่มยา',
 mnemonic='<b>"α-blocker = Alpha Acts fast, size Absent"</b>',
 guide='EAU Guidelines on Management of Non-neurogenic Male LUTS 2025 — α1-blockers; AUA Guideline: Management of LUTS attributed to BPH (2021, amended 2023)',
 variants=['ชาย 70 ปีนัดผ่าต้อกระจก กิน tamsulosin อยู่ → แจ้งจักษุแพทย์เรื่อง floppy iris syndrome (การหยุดยาก่อนผ่าช่วยไม่แน่นอน)',
  'ชาย 72 ปีกิน doxazosin แล้วหน้ามืดตอนลุกยืน → เปลี่ยนเป็นยา uroselective และกินก่อนนอน',
  'ชาย 58 ปีกิน silodosin แล้วไม่มีน้ำอสุจิเวลาหลั่ง → ผลข้างเคียงที่ไม่อันตราย กลับคืนเมื่อหยุดยา'])

mk(Q, 185, ['s16'],
 stem='A 67-year-old man with a 65-mL prostate and bothersome LUTS is started on finasteride. He asks how the drug works and when he can expect improvement. Which statement best describes its mechanism?',
 opts=['Blocks conversion of dihydrotestosterone to testosterone','Inhibits type 2 5-alpha reductase, reducing DHT','Blocks alpha-1A receptors on prostatic smooth muscle','Competitively blocks androgen receptors in prostate cells','Suppresses LH release by blocking pituitary GnRH receptors'],
 interp='ชาย 67 ปีต่อม 65 mL มี LUTS เริ่ม <b>finasteride</b> → ถามกลไกยา ต้องรู้ทิศทางของเอนไซม์ <b>5α-reductase (testosterone → DHT)</b> และแยกจากยาฮอร์โมนกลุ่มอื่น',
 why='Finasteride ยับยั้ง <b>5α-reductase type 2</b> (dutasteride ยับยั้งทั้ง type 1 และ 2) ซึ่งเปลี่ยน <b>testosterone → DHT</b> — DHT จับ androgen receptor แรงกว่าและเป็นตัวขับการโตของต่อม · DHT ในเลือดลด ~70% → epithelium ฝ่อ ต่อมเล็กลง <b>~18–28%</b> · อาการดีขึ้นช้า ต้องกิน<b>อย่างน้อย 6 เดือน</b> หยุดยาต่อมกลับโต · <b>PSA ลด ~50%</b> ใน 6–12 เดือน → แปลผลต้องคูณ 2 · ลดความเสี่ยง AUR และการผ่าตัดระยะยาว ได้ผลเมื่อต่อม &gt;30–40 mL · testosterone ในเลือดไม่ลด (เพิ่มเล็กน้อย) · ผลข้างเคียง: libido ลด, ED, น้ำอสุจิลด, gynecomastia · ชีทหน้า 16 พิมพ์ทิศทาง<b>กลับด้าน</b>: <b>"ซึ่งมีฤทธิ์ขัดขวางการเปลี่ยน dihydro-testosterone เป็น testosterone"</b>',
 wrong={
  'A':'เป็นทิศทางกลับด้านของจริง (ตามที่ชีทพิมพ์ไว้) — 5α-reductase เปลี่ยน testosterone เป็น DHT ทางเดียว · ไม่มีสถานการณ์ใดที่ข้อความนี้เป็นกลไกยา เพราะร่างกายไม่มีเอนไซม์เปลี่ยน DHT กลับเป็น testosterone',
  'C':'การบล็อก α1A-receptor คือ tamsulosin หรือ silodosin คลายกล้ามเนื้อเรียบ ได้ผลเร็วแต่ไม่ลดขนาดต่อม · จะถูกถ้าชาย 60 ปี LUTS ปานกลาง ต่อม 25 mL เริ่มกิน tamsulosin',
  'D':'การแย่งจับ androgen receptor คือ antiandrogen เช่น bicalutamide ใช้ในมะเร็งต่อมลูกหมาก ไม่ใช้รักษา BPH · จะถูกถ้าชาย 70 ปี metastatic CA prostate เริ่มกิน bicalutamide ก่อนฉีด GnRH agonist เพื่อกัน flare',
  'E':'การบล็อก GnRH receptor ที่ต่อมใต้สมองคือ degarelix (GnRH antagonist) กด LH และ testosterone ทันทีโดยไม่มี flare · จะถูกถ้าชาย 72 ปี metastatic CA prostate กระจายไปกระดูกสันหลัง เริ่มฉีด degarelix'},
 trap='ชีทพิมพ์ "DHT → testosterone" ทำให้ช้อย A ดูคุ้นตา — ตัวแยก: ชื่อเอนไซม์บอกทิศ <b>5α-<u>reduct</u>ase รีดิวซ์ testosterone ให้เป็น DHT</b> ยาจึงทำให้ DHT ลด testosterone ไม่ลด',
 summary=['Finasteride = <b>5α-reductase type 2 inhibitor</b> → ยับยั้ง <b>testosterone → DHT</b> (ไม่ใช่ทางกลับ)',
  'Dutasteride ยับยั้ง type 1 + 2 · DHT ในเลือดลดมากกว่า (&gt;90% เทียบ ~70%) แต่ผลทางคลินิกใกล้เคียงกัน',
  'ต่อมเล็กลง ~18–28% · เห็นผล<b>อย่างน้อย 6 เดือน</b> · หยุดยาต่อมกลับโต',
  '<b>PSA ลด ~50%</b> → คูณ 2 ตอนแปลผล · testosterone ไม่ลด',
  'ลดความเสี่ยง AUR และการผ่าตัด · ใช้เมื่อต่อม &gt;30–40 mL',
  'ผลข้างเคียงทางเพศ: libido ลด, ED, น้ำอสุจิลด · gynecomastia',
  'ชีทหน้า 16: ต่อม "ต้องกินเป็นเวลานาน เช่น 6 เดือนจึงจะเห็นผล" และหยุดยา "ต่อมลูกหมากก็จะกลับโตอีก"'],
 opinion='เห็นด้วยกับคำตอบ B ความมั่นใจสูง — กลไกยับยั้ง testosterone → DHT เป็นข้อเท็จจริงทางเภสัชวิทยา · <b>ชีทหน้า 16 พิมพ์กลับด้าน</b> ห้ามใช้เป็นคำตอบ ส่วนเรื่อง 6 เดือนจึงเห็นผลและหยุดยาต่อมกลับโต ชีทเขียนถูกตรงกับ EAU 2025',
 mnemonic='<b>"5ARI: กัน T กลายเป็น DHT · ต่อมหดใน 6 เดือน · PSA เหลือครึ่ง"</b>',
 guide='EAU Guidelines on Management of Non-neurogenic Male LUTS 2025 — 5α-reductase inhibitors; Campbell-Walsh-Wein Urology 13th ed. (2025)',
 variants=['ชาย 66 ปีกิน dutasteride 1 ปี PSA 2.0 ng/mL → เทียบเท่าราว 4.0 ถ้าไม่ได้กินยา ใช้ค่าที่คูณ 2 ตัดสินใจ',
  'ชาย 70 ปีกิน finasteride แล้ว PSA ต่ำสุดแล้วกลับขึ้นต่อเนื่อง → สงสัยมะเร็ง ต้องประเมินเพิ่ม',
  'ชาย 74 ปี gross hematuria ซ้ำจาก BPH หลังตรวจไม่พบสาเหตุอื่น → 5ARI ช่วยลดเลือดออกจากหลอดเลือดต่อม'])

mk(Q, 186, ['s16'],
 stem='A 70-year-old man has bothersome LUTS with an IPSS of 21. DRE reveals a smooth, enlarged prostate, transrectal ultrasound estimates 70 mL, PSA is 4.2 ng/mL, and post-void residual is 80 mL. Urinalysis and creatinine are normal. He has never had retention and declines surgery. Which is the most appropriate medical treatment?',
 opts=['Tamsulosin combined with dutasteride','Tamsulosin combined with an antimuscarinic','Daily tadalafil at five milligrams alone','Dutasteride monotherapy','Watchful waiting with lifestyle advice'],
 interp='ชาย 70 ปี IPSS 21 (อาการ<b>มาก</b>) ต่อม <b>70 mL</b> PSA 4.2 ยังไม่มีภาวะแทรกซ้อนและไม่ต้องการผ่าตัด → ถามยาที่เหมาะสุด หลักคือต่อมโต + อาการมาก = เสี่ยงดำเนินโรคสูง',
 why='IPSS 21 = อาการมาก ต่อม <b>70 mL (&gt;40)</b> และ PSA &gt;1.5 = <b>เสี่ยงดำเนินโรค</b> (AUR, ต้องผ่าตัด) สูง → <b>combination α-blocker + 5ARI</b> (EAU 2025: อาการปานกลาง–มาก + เสี่ยงดำเนินโรค · AUA 2023: เฉพาะรายที่ต่อมโตจริง) · α-blocker ให้อาการดีขึ้นในไม่กี่วัน 5ARI ลดขนาดต่อมใน 6–12 เดือนและลดความเสี่ยง AUR และการผ่าตัด · MTOPS และ CombAT: combination ลด clinical progression ได้ดีกว่ายาเดี่ยว (MTOPS ลด ~66% เทียบยาหลอก) · PVR 80 mL ไม่ห้ามใช้ยา · <b>5ARI ลด PSA ~50%</b> → ติดตามต้องคูณ 2 · PSA 4.2 ในต่อม 70 mL (density 0.06) เข้ากับ BPH · ชีทหน้า 16 ยา 5α-reductase inhibitor <b>"ต้องกินเป็นเวลานาน เช่น 6 เดือนจึงจะเห็นผล"</b>',
 wrong={
  'B':'α-blocker + antimuscarinic ใช้เมื่ออาการ storage (urgency, frequency) ยังเด่นหลังได้ α-blocker และ PVR ต่ำ ไม่ลดการดำเนินโรคของต่อมโต · จะถูกถ้าชาย 65 ปีต่อม 25 mL กิน tamsulosin แล้วยังมี urgency เด่น PVR 30 mL',
  'C':'Tadalafil 5 mg ลด IPSS ได้และรักษา erectile dysfunction ด้วย แต่ไม่ลดขนาดต่อมและไม่ลดความเสี่ยง AUR · จะถูกถ้าชาย 58 ปี LUTS ปานกลาง ต่อม 30 mL ร่วมกับ erectile dysfunction ไม่ได้กิน nitrate',
  'D':'5ARI เดี่ยวลดขนาดต่อมและความเสี่ยง AUR ได้ แต่อาการดีขึ้นช้า 6 เดือน ไม่พอกับอาการมาก · จะถูกถ้าชาย 68 ปีต่อม 60 mL อาการปานกลาง ทน α-blocker ไม่ได้เพราะหน้ามืดซ้ำ ๆ',
  'E':'Watchful waiting ใช้กับอาการน้อย (IPSS 0–7) หรืออาการไม่รบกวน IPSS 21 ที่รบกวนและต่อมโตเสี่ยงแย่ลง · จะถูกถ้าชาย 62 ปี IPSS 5 ไม่รู้สึกรำคาญ ต่อม 30 mL UA ปกติ'},
 trap='เห็นอาการมากแล้วเลือก α-blocker ร่วมยาอื่นที่คุ้น หรือคิดว่ายาเดี่ยวพอ — ตัวแยก: <b>ต่อม &gt;40 mL หรือ PSA &gt;1.5 + อาการปานกลาง–มาก = combination</b> เพื่อรักษาอาการเร็วและกันการดำเนินโรค',
 summary=['ต่อมโต (&gt;40 mL) + อาการปานกลาง–มาก → <b>α-blocker + 5ARI</b>',
  'α-blocker: เร็ว ลดอาการ · 5ARI: ช้า 6–12 เดือน ลดขนาดต่อม <b>ลด AUR และการผ่าตัด</b>',
  'MTOPS, CombAT: combination ดีกว่ายาเดี่ยวในการกันการดำเนินโรค',
  'ปัจจัยเสี่ยงดำเนินโรค: อายุมาก · ต่อมใหญ่ · PSA &gt;1.5 · PVR สูง · IPSS สูง',
  '<b>5ARI ลด PSA ~50%</b> → ติดตามด้วยค่าที่คูณ 2 · PSA ที่ขึ้นขณะกินยาต้องสงสัยมะเร็ง',
  'Storage symptoms เหลือ + PVR ต่ำ → เพิ่ม antimuscarinic หรือ β3-agonist'],
 opinion='เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงกับ EAU 2025 และ AUA 2023 · ชีทหน้า 16 แยก α-blocker กับ 5ARI เป็นยาเดี่ยว ไม่ได้กล่าวถึง combination และการลด PSA ~50% ซึ่งปัจจุบันเป็นเรื่องที่ต้องรู้เวลาติดตาม PSA',
 mnemonic='<b>"ต่อมใหญ่ อาการมาก = ใช้คู่ (Alpha + 5ARI)"</b>',
 guide='EAU Guidelines on Management of Non-neurogenic Male LUTS 2025 — Combination therapies; AUA Guideline: Management of LUTS attributed to BPH (2021, amended 2023); MTOPS (N Engl J Med 2003)',
 variants=['ชาย 74 ปีต่อม 80 mL IPSS 18 กิน combination 1 ปี อาการดี → พิจารณาหยุด α-blocker คง 5ARI ไว้',
  'ชาย 69 ปีต่อม 90 mL IPSS 26 กิน combination แล้วยัง AUR → ข้อบ่งชี้ผ่าตัด (enucleation)',
  'ชาย 66 ปีวางแผนมีบุตร LUTS ต่อมโต → เลี่ยง 5ARI เพราะลดปริมาณและคุณภาพน้ำอสุจิ'])

mk(Q, 187, ['s16', 's17', 's18'],
 stem='A 72-year-old man presents with his second episode of acute urinary retention in three months. A trial without catheter after three days of alfuzosin failed. Transrectal ultrasound shows a 45-mL prostate, and a 2-cm bladder stone is seen. PSA is 2.4 ng/mL, renal function is normal, and he is fit for anesthesia. What is the most appropriate definitive management?',
 opts=['Transurethral prostate resection with stone removal','Long-term indwelling urethral catheter drainage','Add finasteride to reduce the risk of recurrence','Open simple prostatectomy','Endoscopic bladder stone removal without prostate surgery'],
 interp='ชาย 72 ปี <b>AUR ซ้ำ</b> ถอดสายไม่สำเร็จแม้ได้ α-blocker + <b>นิ่วกระเพาะปัสสาวะ</b> ต่อม 45 mL ฟิตต่อการผ่าตัด → ถามการรักษา definitive ต้องรู้ข้อบ่งชี้ผ่าตัด BPH และวิธีที่เหมาะกับขนาดต่อม',
 why='AUR ซ้ำหลัง <b>trial without catheter ล้มเหลวแม้ได้ α-blocker</b> = <b>refractory retention</b> และ<b>นิ่วกระเพาะปัสสาวะ</b> = ภาวะแทรกซ้อนจาก stasis — ทั้งคู่เป็น<b>ข้อบ่งชี้ผ่าตัด</b> (AUA 2023 · EAU 2025) เช่นเดียวกับ UTI ซ้ำ, gross hematuria ซ้ำ และไตวายจาก BPH · ต่อม 30–80 mL → <b>TURP</b> เป็นมาตรฐานอ้างอิง คว้านแกนในรอบ prostatic urethra เหลือเปลือก และเอานิ่วออกด้วย <b>cystolitholapaxy</b> ในครั้งเดียว — ถ้าเอาแค่นิ่ว ทางออกยังอุดและนิ่วเกิดซ้ำ · ทางเลือกเทียบเท่า: HoLEP (ไม่ขึ้นกับขนาดต่อม), laser vaporization · ต่อม &gt;80 mL พิจารณา enucleation หรือ simple prostatectomy · ชีทหน้า 16 TUR-P <b>"ยังถือเป็นมาตรฐานที่เรียกว่ามาตรฐานทองคำ หรือ gold standard อยู่"</b>',
 wrong={
  'B':'คาสายถาวรเป็นทางสุดท้ายเมื่อผ่าตัดไม่ได้ เสี่ยง UTI, นิ่ว, ท่อปัสสาวะบาดเจ็บ ไม่เหมาะกับคนฟิต · จะถูกถ้าชาย 90 ปีติดเตียง ASA IV AUR ซ้ำ ผ่าตัดไม่ได้และผู้ดูแลทำ CISC ไม่ได้',
  'C':'เพิ่ม 5ARI ลดความเสี่ยง AUR ครั้งต่อไปได้ แต่ AUR ซ้ำที่ถอดสายไม่ผ่านร่วมกับนิ่วเป็นข้อบ่งชี้ผ่าตัดแล้ว · จะถูกถ้าชาย 75 ปีต่อม 60 mL ถอดสายผ่านหลัง AUR ครั้งแรก ไม่ต้องการผ่าตัด',
  'D':'Open simple prostatectomy ใช้กับต่อมใหญ่มาก (&gt;80 mL) แผลใหญ่ เสียเลือดและนอนนานกว่า ต่อม 45 mL ทำทางกล้องได้ · จะถูกถ้าชาย 74 ปีต่อม 160 mL AUR ซ้ำ นิ่วก้อนใหญ่ 5 cm และโรงพยาบาลไม่มี HoLEP',
  'E':'เอานิ่วออกอย่างเดียวแก้ปลายเหตุ ทางออกยังอุดจึงเกิดนิ่วและ retention ซ้ำ · จะถูกถ้าชาย 45 ปีอัมพาตครึ่งล่างจาก spinal cord injury สวนปัสสาวะเองเป็นระยะ มีนิ่วกระเพาะปัสสาวะ ไม่มีต่อมโต'},
 trap='นิ่วเห็นชัดบน ultrasound จึงอยากแก้แค่นิ่ว หรือคิดว่าเพิ่มยาก่อนได้อีก — ตัวแยก: <b>refractory retention + นิ่ว = ผ่าตัดแก้ทางออก</b> และเอานิ่วออกในครั้งเดียว',
 summary=['ข้อบ่งชี้ผ่าตัด BPH: <b>refractory retention</b> · <b>นิ่วกระเพาะปัสสาวะ</b> · UTI ซ้ำ · gross hematuria ซ้ำ · ไตวายจาก BPH · อาการที่ยาไม่ได้ผล',
  'AUR ครั้งแรก: คาสาย + α-blocker 2–3 วัน → trial without catheter ก่อน · ล้มเหลวหรือเป็นซ้ำ → ผ่าตัด',
  'ต่อม 30–80 mL → <b>TURP</b> (มาตรฐานอ้างอิง) · HoLEP ใช้ได้ทุกขนาด · &gt;80 mL → enucleation หรือ simple prostatectomy',
  'นิ่วร่วม → cystolitholapaxy ในการผ่าตัดเดียวกัน',
  'ชีทหน้า 18: ผ่าตัด 4 แบบ ได้ผลเหมือนกันคือเหลือแต่เปลือก และ TUR-P "นับว่าได้ผลดีที่สุด"'],
 opinion='เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงกับ AUA 2023 และ EAU 2025 · ชีทหน้า 17 ให้ AUR ทุกรายเป็นข้อบ่งชี้ผ่าตัด ปัจจุบันลองถอดสายร่วมกับ α-blocker ก่อน และชีทว่าวิธี laser "ยังไม่เป็นที่ยอมรับ" ซึ่งเก่า ปัจจุบัน HoLEP และ laser vaporization เป็นมาตรฐาน',
 mnemonic='<b>"ข้อบ่งชี้ผ่าตัด RUSHES: Retention ดื้อ · UTI ซ้ำ · Stone · Hematuria · Elevated Cr · Symptoms ดื้อยา"</b>',
 guide='AUA Guideline: Management of LUTS attributed to BPH (2021, amended 2023) — Surgical therapy; EAU Guidelines on Management of Non-neurogenic Male LUTS 2025',
 variants=['ชาย 78 ปี UTI ซ้ำ 3 ครั้งในปีจาก PVR สูงของ BPH → ข้อบ่งชี้ผ่าตัด แม้ IPSS ไม่สูงมาก',
  'ชาย 70 ปีกินยาต้านเกล็ดเลือดจำเป็น ต่อม 100 mL AUR ซ้ำ → HoLEP หรือ laser vaporization เสียเลือดน้อยกว่า TURP',
  'ชาย 64 ปีต่อม 25 mL ปัสสาวะอุดกั้นที่คอกระเพาะปัสสาวะ ไม่อยากเสียการหลั่ง → transurethral incision of the prostate'])

mk(Q, 188, ['s17'],
 stem='A 76-year-old man has had dribbling incontinence for several months. A nontender suprapubic mass is palpable. Creatinine is 4.6 mg/dL and potassium 5.4 mmol/L, and ultrasound shows bilateral hydronephrosis with a distended bladder. A urethral catheter drains 2,100 mL. What is the most appropriate management at this stage?',
 opts=['Transurethral resection of the prostate','Alpha-blocker and catheter removal after two days','Bilateral percutaneous nephrostomy','Clean intermittent self-catheterization','Catheter drainage with fluid balance monitoring'],
 interp='ชาย 76 ปีปัสสาวะไหลซึม (overflow) กระเพาะปัสสาวะโป่ง hydronephrosis 2 ข้าง Cr 4.6 = <b>chronic retention + uremia</b> → ถามการจัดการช่วงแรกหลังใส่สาย ต้องรู้เรื่อง <b>post-obstructive diuresis</b> และจังหวะผ่าตัด',
 why='Overflow incontinence + กระเพาะปัสสาวะคลำได้ + hydronephrosis 2 ข้าง + Cr สูง = <b>high-pressure chronic retention</b> → <b>คาสายระบายต่อ</b> (urethral หรือ suprapubic) ให้ไตฟื้น · เฝ้าระวัง <b>post-obstructive diuresis</b>: ปัสสาวะ <b>&gt;200 mL/ชม. ติดกัน 2 ชม. หรือ &gt;3 L/24 ชม.</b> จากการขับ urea, Na และน้ำที่คั่ง ร่วมกับ tubule ยัง concentrate ไม่ได้ — ส่วนใหญ่ physiologic หายใน 24–48 ชม. บางรายเป็น pathologic เสียน้ำและเกลือแร่ → วัด urine output ทุกชั่วโมง ตรวจ electrolyte ทุก 6–12 ชม. ให้สารน้ำทดแทนบางส่วน (ไม่ทดแทนเต็มจำนวน จะกระตุ้น diuresis) · <b>ผ่าตัดเมื่อ Cr คงที่</b> (มักหลายสัปดาห์) และอาจทำ urodynamics ก่อนเพราะ detrusor อาจเสีย · ชีทหน้า 17 <b>"อาจต้องคาสายสวนไว้หลายวันกว่าการทำงานของไตจะดีขึ้น เมื่อดีขึ้นถึงที่สุดแล้วจึงทำผ่าตัด"</b>',
 wrong={
  'A':'TURP เป็นการรักษาสุดท้ายของผู้ป่วยในโจทย์ แต่ผ่าขณะ uremia และเกลือแร่ไม่สมดุลเสี่ยงเลือดออกและภาวะแทรกซ้อนสูง ต้องรอไตฟื้น · จะถูกถ้าชาย 74 ปี chronic retention คาสายมา 4 สัปดาห์ Cr ลดจาก 4.0 เหลือคงที่ 1.5 ฟิตต่อการผ่าตัด',
  'B':'α-blocker + ถอดสายใช้กับ AUR ครั้งแรกที่ไตปกติ — high-pressure chronic retention ถอดสายเร็วจะ retention ซ้ำและไตแย่ลง · จะถูกถ้าชาย 68 ปี AUR ครั้งแรกหลังกินยาแก้หวัด สวนได้ 800 mL Cr ปกติ',
  'C':'Nephrostomy ใช้เมื่อการอุดอยู่ที่ท่อไต ระบายจากกระเพาะปัสสาวะไม่ได้ผล — ที่นี่อุดที่ทางออกกระเพาะปัสสาวะ สายสวนพอ · จะถูกถ้าหญิง 50 ปี CA cervix ลามกดท่อไต 2 ข้าง hydronephrosis Cr สูง กระเพาะปัสสาวะว่าง',
  'D':'CISC เหมาะกับ chronic retention ระยะยาวที่ไม่ต้องเฝ้าปริมาณปัสสาวะรายชั่วโมงและผู้ป่วยทำเองได้ ไม่ใช่ช่วงไตวายที่ต้องระบายต่อเนื่อง · จะถูกถ้าชาย 60 ปีเบาหวาน detrusor underactivity PVR 500 mL Cr ปกติ มือใช้ได้ดี'},
 trap='ล่อด้วย "รู้แล้วว่าเป็น BPH ก็ผ่าเลย" หรือรีบถอดสายแบบ AUR — ตัวแยก: <b>chronic retention + uremia = คาสาย เฝ้า diuresis รอ Cr คงที่ แล้วค่อยผ่า</b>',
 summary=['Chronic retention + uremia → <b>คาสายระบาย</b> แก้น้ำและเกลือแร่ <b>ผ่าเมื่อไตฟื้นถึงจุดคงที่</b>',
  '<b>Post-obstructive diuresis</b>: &gt;200 mL/ชม. × 2 ชม. หรือ &gt;3 L/24 ชม. · ส่วนใหญ่หายใน 24–48 ชม.',
  'เฝ้า: urine output ทุกชั่วโมง · electrolyte ทุก 6–12 ชม. · ให้สารน้ำทดแทนบางส่วน ไม่ไล่ตามทุก mL',
  'เสี่ยง diuresis มาก: Cr สูง · บวม · หัวใจวาย · ซึมสับสน',
  'ไม่ต้อง clamp ค่อย ๆ ระบาย · hematuria หลังระบายพบได้ มักไม่รุนแรง',
  'ก่อนผ่าพิจารณา urodynamics เพราะ detrusor อาจเสียจาก overdistension',
  'ชีทหน้า 17: ต้อง "คอยตรวจแก้ไขภาวะสมดุลย์ของน้ำและเกลือแร่ให้ดีเสียก่อน"'],
 opinion='เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ชีทหน้า 17 เขียนลำดับคาสาย แก้สมดุล รอไตฟื้นแล้วจึงผ่าตัด ตรงกับแนวทางปัจจุบัน (Campbell-Walsh-Wein 13e 2025) · ชีทไม่ได้ให้นิยามตัวเลขของ post-obstructive diuresis และไม่ได้กล่าวถึงการประเมิน detrusor ก่อนผ่า',
 mnemonic='<b>"ระบาย → รอ → ผ่า (Drain, Wait, Resect)"</b>',
 guide='Campbell-Walsh-Wein Urology 13th ed. (2025) — Management of urinary retention and postobstructive diuresis; EAU Guidelines on Management of Non-neurogenic Male LUTS 2025',
 variants=['ชาย 80 ปีหลังใส่สายจาก chronic retention ปัสสาวะ 500 mL/ชม. ซึมลง Na 128 → pathologic diuresis ให้ 0.45% NaCl ทดแทนบางส่วน ตรวจ electrolyte ถี่',
  'ชาย 77 ปีหลังคาสาย 6 สัปดาห์ Cr ไม่ลดลงเลย → ประเมินโรคไตเรื้อรังร่วม ก่อนตัดสินว่าผ่าตัดจะช่วยไต',
  'ชาย 82 ปี chronic retention ไตฟื้นแล้ว แต่ urodynamics พบ detrusor ไม่บีบ → ผ่าตัดอาจไม่ช่วย ใช้ CISC'])

mk(Q, 189, ['s17'],
 stem='A 70-year-old man voided well after TURP but, two months later, has a progressively weaker stream. Most likely cause?',
 opts=['Regrowth of residual adenomatous prostate tissue','Bladder neck contracture or urethral stricture','Detrusor underactivity','Clot retention from secondary hemorrhage','Cancer in the remaining peripheral zone'],
 interp='ชายหลัง TURP ปัสสาวะดีขึ้นก่อน แล้ว <b>2 เดือนต่อมาค่อย ๆ ไม่พุ่ง</b> → ถามสาเหตุที่เป็นไปได้มากสุด ต้องรู้ภาวะแทรกซ้อนของ TURP แยกตามเวลาที่เกิด',
 why='อาการกลับมาหลังช่วงที่ปัสสาวะดี ใน<b>สัปดาห์ถึงเดือนแรก ๆ</b> = <b>urethral stricture</b> หรือ <b>bladder neck contracture</b> ซึ่งเป็นภาวะแทรกซ้อน<b>ระยะยาว</b>ของ TURP: stricture ~2–10%, BNC ~0.3–9% (Eur Urol 2006) · Stricture เกิดจากเยื่อบุบาดเจ็บจาก resectoscope กระแสไฟรั่ว คาสายนาน หรือติดเชื้อ มักที่ meatus หรือ bulbar urethra · BNC พบมากเมื่อคว้านต่อมเล็ก (&lt;30 mL) · ตรวจ: uroflow ได้กราฟแบนรูปที่ราบ, retrograde urethrogram หรือ cystoscopy · รักษา: dilatation หรือ urethrotomy · BNC ใช้ incision · แยกตามเวลา: ระหว่างผ่า = เลือดออก, TUR syndrome, perforation · ช่วงแรก = clot retention, UTI, epididymitis · ระยะยาว = stricture, BNC, retrograde ejaculation, ต่อมโตซ้ำ (หลายปี) · ชีทหน้า 17 <b>"ท่อปัสสาวะตีบและ contracted bladder neck อาจเป็นภาวะแทรกในภายหลังได้"</b>',
 wrong={
  'A':'เนื้อต่อมที่เหลือโตซ้ำเกิดช้า ต้องใช้<b>หลายปี</b> (re-treatment ~3–15% ใน 5 ปี) ไม่ใช่ 2 เดือน · จะถูกถ้าชาย 78 ปีที่ 8 ปีหลัง TURP อาการอุดกั้นค่อย ๆ กลับมา TRUS พบต่อมโตขึ้น',
  'C':'Detrusor อ่อนแรงทำให้ปัสสาวะไม่ดีขึ้นตั้งแต่หลังผ่าตัด ไม่ใช่ดีก่อนแล้วแย่ลง · จะถูกถ้าชายเบาหวาน 72 ปีหลัง TURP ปัสสาวะไม่พุ่งตั้งแต่ถอดสาย urodynamics พบแรงบีบต่ำ flow ต่ำ',
  'D':'Secondary hemorrhage เกิดราว 10–14 วันหลังผ่าเมื่อสะเก็ดหลุด มาด้วยปัสสาวะเป็นเลือดและลิ่มเลือดอุดเฉียบพลัน ไม่ใช่ค่อย ๆ ไม่พุ่งที่ 2 เดือน · จะถูกถ้าชาย 70 ปีที่ 12 วันหลัง TURP ปัสสาวะแดงมีลิ่ม แล้วปัสสาวะไม่ออก',
  'E':'TURP เอาแค่แกนในออก peripheral zone ยังเหลือจึงเกิดมะเร็งได้ แต่โตช้า ไม่ทำให้อุดภายใน 2 เดือน · จะถูกถ้าชาย 76 ปีที่ 5 ปีหลัง TURP ปัสสาวะไม่พุ่ง DRE แข็งเป็นก้อน PSA 40 ng/mL'},
 trap='คิดว่า "ปัสสาวะไม่พุ่งหลังผ่า = ต่อมโตซ้ำ" — ตัวแยกคือ<b>เวลา</b>: ดีก่อนแล้วแย่ลงในไม่กี่เดือน = <b>แผลเป็นตีบ (stricture, BNC)</b> · หลายปี = ต่อมโตซ้ำหรือมะเร็ง',
 summary=['หลัง TURP ปัสสาวะดีแล้วค่อย ๆ ไม่พุ่งในสัปดาห์ถึงเดือน → <b>urethral stricture หรือ bladder neck contracture</b>',
  'อัตรา: stricture ~2–10% · BNC ~0.3–9% · BNC มากขึ้นเมื่อต่อมเล็ก',
  'ระหว่างผ่า: เลือดออก · <b>TUR syndrome</b> (hyponatremia จากน้ำล้าง) · perforation และ extravasation',
  'ช่วงแรก: clot retention · secondary hemorrhage 10–14 วัน · UTI · epididymitis · urge incontinence',
  'ระยะยาว: retrograde ejaculation (พบบ่อยสุด) · stricture · BNC · ต่อมโตซ้ำหลายปี',
  'ตรวจ uroflow + urethrogram หรือ cystoscopy · รักษา dilatation, urethrotomy, bladder neck incision'],
 opinion='เห็นด้วยกับคำตอบ B ความมั่นใจสูง — เวลาและอาการเข้ากับแผลเป็นตีบ ชีทหน้า 17 ระบุ stricture และ contracted bladder neck เป็นภาวะแทรกในภายหลัง ตรงกับปัจจุบัน · ชีทไม่ได้กล่าวถึง TUR syndrome และ retrograde ejaculation ซึ่งเป็นภาวะแทรกซ้อนสำคัญที่ต้องแจ้งก่อนผ่า',
 mnemonic='<b>"ดีแล้วแย่ใน 2 เดือน = แผลเป็นตีบ · แย่หลายปี = ต่อมโตซ้ำ"</b>',
 guide='Complications of TURP: incidence, management, and prevention (Eur Urol 2006;50:969–80); EAU Guidelines on Management of Non-neurogenic Male LUTS 2025 — Monopolar and bipolar TURP',
 variants=['ชาย 72 ปีระหว่าง monopolar TURP นาน 90 นาที สับสน ความดันสูงแล้วต่ำ Na 118 → TUR syndrome หยุดผ่า ให้ hypertonic saline',
  'ชาย 68 ปีหลัง TURP ไม่มีน้ำอสุจิเวลาถึงจุดสุดยอด → retrograde ejaculation พบบ่อยที่สุด ไม่อันตราย',
  'ชาย 66 ปีที่ 5 วันหลัง TURP อัณฑะบวมแดงปวดไข้ → epididymitis จากเชื้อลามตามท่ออสุจิ ให้ยาปฏิชีวนะ'])

mk(Q, 190, ['s16', 's17'],
 stem='A 58-year-old man has an IPSS of 6 and is not bothered by his symptoms. What is the best management?',
 opts=['Transurethral resection of the prostate','Watchful waiting with periodic review','Daily tamsulosin therapy','Daily finasteride therapy','Permanent prostatic urethral stent'],
 interp='ชาย 58 ปี IPSS 6 (อาการ<b>น้อย</b> 0–7) และ<b>ไม่รบกวน</b> → ถามการจัดการที่เหมาะ ต้องรู้ว่าการรักษา BPH แบ่งตามความรุนแรงและ bother',
 why='IPSS 0–7 หรืออาการไม่รบกวนชีวิต และไม่มีภาวะแทรกซ้อน → <b>watchful waiting</b> (EAU 2025 · AUA 2023) ซึ่งไม่ใช่ "ไม่ทำอะไร" แต่ประกอบด้วย <b>ให้ความรู้และความมั่นใจ</b>, ปรับพฤติกรรม: ลดน้ำดื่มช่วงเย็น ลดกาแฟและแอลกอฮอล์ double voiding ฝึกกลั้น รักษาท้องผูก ทบทวนยาที่กระทบการปัสสาวะ แล้ว<b>ติดตามเป็นระยะ</b> (ชีทว่า 6 เดือน ปัจจุบันมักทุกปี) · ส่วนใหญ่อาการคงที่หรือดีขึ้นในหลายปี · เปลี่ยนไปใช้ยาเมื่ออาการรบกวน และผ่าตัดเมื่อมีข้อบ่งชี้ · ปลายอีกด้าน: รายที่มี retention แต่ผ่าตัดไม่ได้ ใช้ stent หรือคาสายถาวร · ชีทหน้า 16 watchful waiting <b>"การรักษาวิธีนี้คือยังไม่ให้ยา และยังไม่ผ่าตัด"</b>',
 wrong={
  'A':'TURP เป็นการรักษามาตรฐานเมื่อมีข้อบ่งชี้ — อาการน้อยไม่รบกวนได้ความเสี่ยงโดยไม่มีประโยชน์ · จะถูกถ้าชาย 70 ปี IPSS 25 รบกวนมาก กินยาครบทั้ง α-blocker และ 5ARI แล้วไม่ดีขึ้น ฟิตต่อการผ่าตัด',
  'C':'α-blocker ใช้เมื่อ LUTS ปานกลาง–มากที่รบกวน อาการน้อยที่ไม่รบกวนได้ผลข้างเคียงมากกว่าประโยชน์ · จะถูกถ้าชาย 60 ปี IPSS 15 รบกวนการนอน ต่อม 25 mL UA ปกติ',
  'D':'5ARI เดี่ยวใช้เมื่อมี LUTS ร่วมกับต่อมโต หรือ hematuria ซ้ำจาก BPH ไม่ใช่อาการน้อยไม่รบกวน · จะถูกถ้าชาย 72 ปี gross hematuria ซ้ำจาก BPH หลัง CT urography และ cystoscopy ไม่พบสาเหตุอื่น',
  'E':'Stent ถาวรใช้กับรายที่มี retention แต่ผ่าตัดไม่ได้ มีปัญหาเคลื่อนที่ ระคายเคือง ติดเชื้อ · จะถูกถ้าชาย 88 ปีหัวใจล้มเหลวรุนแรง AUR ซ้ำ ดมยาไม่ได้ และไม่ต้องการคาสายถาวร'},
 trap='คิดว่าทุกคนที่มีอาการต้องได้ยา — ตัวแยก: <b>IPSS ≤7 หรือไม่รบกวน + ไม่มีภาวะแทรกซ้อน = watchful waiting</b> · ยาเมื่อรบกวน · ผ่าตัดเมื่อมีข้อบ่งชี้',
 summary=['อาการน้อย (IPSS 0–7) หรือไม่รบกวน → <b>watchful waiting</b>',
  'Watchful waiting = ความรู้ + ปรับพฤติกรรม + ทบทวนยา + <b>ติดตามเป็นระยะ</b>',
  'ปรับพฤติกรรม: ลดน้ำช่วงเย็น · ลดกาแฟ แอลกอฮอล์ · double voiding · ฝึกกลั้น · แก้ท้องผูก',
  'อาการรบกวน → ยา · มีข้อบ่งชี้ → ผ่าตัด',
  'Retention แต่ผ่าตัดไม่ได้ → <b>stent หรือคาสายถาวร</b> (urethral หรือ suprapubic)',
  'ชีทหน้า 17: stent "เหมาะสำหรับผู้ป่วยที่มีอาการปัสสาวะคั่งแล้ว แต่ทำผ่าตัดไม่ได้ด้วยเหตุใดก็ตาม"'],
 opinion='เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 16 และ EAU 2025 ตรงกัน · ชีทนัด 6 เดือน ปัจจุบันมักทุกปี และชีทหน้า 17 ว่าวิธีรุกล้ำน้อย "ยังไม่เป็นที่ยอมรับ" ซึ่งเก่า ปัจจุบัน prostatic urethral lift และ water vapor therapy อยู่ใน AUA 2023',
 mnemonic='<b>"น้อยแล้วไม่รำคาญ = Watch · รำคาญ = Pill · มีข้อบ่งชี้ = Cut"</b>',
 guide='EAU Guidelines on Management of Non-neurogenic Male LUTS 2025 — Conservative management; AUA Guideline: Management of LUTS attributed to BPH (2021, amended 2023)',
 variants=['ชาย 62 ปี IPSS 12 แต่บอกว่าไม่รำคาญเลย ไม่มีภาวะแทรกซ้อน → watchful waiting ได้ เพราะยึด bother ร่วมกับคะแนน',
  'ชาย 60 ปี nocturia 3 ครั้งจากดื่มชาตอนดึก IPSS 7 → ปรับพฤติกรรมเป็นหลัก',
  'ชาย 85 ปีติดเตียง retention ซ้ำ ทำ CISC ไม่ได้ → คาสาย suprapubic ถาวร'])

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
# 183: 5ARI ใช้กับ hematuria จาก BPH ได้ด้วย ("เท่านั้น" เกินจริง/ขัดข้อ 185, 190)
_R(183, 'summary', 'แต่ให้ 5ARI เมื่อมี LUTS เท่านั้น', 'แต่ไม่ให้ 5ARI ป้องกันในคนที่ไม่มีอาการ')
save(Q, OUT)
