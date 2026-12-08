import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l24_common import mk, save
OUT='parts/fill/l24_r16.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 151, [75, 's27'],
 stem="A 31-year-old man has a painless, hard, irregular intratesticular mass that does not transilluminate. Most likely diagnosis?",
 opts=["Hydrocele of the tunica vaginalis","Spermatocele of the epididymal head","Acute bacterial epididymitis","Torsion of the spermatic cord","Testicular germ cell tumor"],
 interp="ชาย 31 ปี ก้อน<b>แข็ง ขรุขระ อยู่ในเนื้ออัณฑะ ไม่เจ็บ</b> และ<b>ส่องไฟไม่ผ่าน</b> = ก้อนทึบ ไม่ใช่ถุงน้ำ → ถามการวินิจฉัยที่น่าจะเป็นที่สุด หลักคือแยกก้อนในถุงอัณฑะด้วย 3 แกน: ในหรือนอกอัณฑะ · ทึบหรือน้ำ · ปวดเฉียบพลันหรือไม่",
 why="การแยกก้อนในถุงอัณฑะใช้ 3 แกน: (1) <b>ตำแหน่ง</b> — ก้อนที่แยกจากอัณฑะได้ (epididymis, cord) ส่วนใหญ่ไม่ร้าย แต่<b>ก้อนทึบในเนื้ออัณฑะ (intratesticular) ราว 90–95% เป็นมะเร็ง</b> (2) <b>ทึบหรือน้ำ</b> — hydrocele, spermatocele, epididymal cyst <b>ส่องไฟผ่าน (transilluminate)</b> ส่วนก้อนทึบไม่ผ่าน (3) <b>อาการปวด</b> — torsion และ epididymitis ปวดเฉียบพลัน กดเจ็บ ขณะที่<b>มะเร็งอัณฑะส่วนใหญ่ไม่เจ็บ</b> มักคลำพบเองหรือพบหลังถูกกระแทก · ชายอายุ 20–40 ปีที่มี<b>ก้อนแข็งในอัณฑะ ไม่เจ็บ ส่องไฟไม่ผ่าน = testicular germ cell tumor จนกว่าจะพิสูจน์ได้ว่าไม่ใช่</b> (germ cell ราว 95% ของมะเร็งอัณฑะ) → ยืนยันด้วย <b>scrotal US</b> (hypoechoic ในเนื้ออัณฑะ) + เจาะ markers แล้วผ่าตัดทางขาหนีบ · ระวัง hydrocele ที่เกิดใหม่ในชายหนุ่มอาจบังมะเร็งข้างใน ถ้าคลำเนื้ออัณฑะไม่ได้ต้อง US ทุกราย · สไลด์หน้า 75 <b>\"Scotal examination: solid testicular mass\"</b> ลายมือ <b>\"irregular surface, nodularity\"</b>",
 wrong={
 "A":"Hydrocele = น้ำใน tunica vaginalis <b>ล้อมรอบอัณฑะ</b> นุ่มตึง ส่องไฟผ่าน คลำเนื้ออัณฑะแยกไม่ชัด — ก้อนในโจทย์แข็ง ขรุขระ ส่องไฟไม่ผ่าน จึงไม่ใช่น้ำ · จะถูกถ้าชาย 62 ปีถุงอัณฑะขวาโตช้า ๆ หลายเดือน นุ่มตึง ส่องไฟสว่างทั้งก้อน คลำ cord เหนือก้อนได้ US เห็นน้ำรอบอัณฑะที่เนื้อปกติ",
 "B":"Spermatocele เป็นถุงน้ำของ epididymis อยู่<b>เหนือและหลังอัณฑะ แยกจากเนื้ออัณฑะได้</b> ส่องไฟผ่าน ไม่ร้าย — ก้อนในโจทย์อยู่ในเนื้ออัณฑะและส่องไฟไม่ผ่าน · จะถูกถ้าชาย 45 ปีคลำได้ก้อนกลมนุ่ม 2 cm ที่หัว epididymis เหนืออัณฑะซ้าย แยกจากอัณฑะได้ชัด ส่องไฟผ่าน ไม่เจ็บ",
 "C":"Acute epididymitis มาด้วย<b>ปวดบวมค่อยเป็นค่อยไป</b> มีไข้ ปัสสาวะแสบขัด กด epididymis ด้านหลังอัณฑะเจ็บ ยกอัณฑะแล้วปวดลด (Prehn sign) — โจทย์ไม่เจ็บ ไม่มีไข้ และก้อนอยู่ในเนื้ออัณฑะ · จะถูกถ้าชาย 24 ปีมีเพศสัมพันธ์ไม่ป้องกัน ปวดบวมด้านหลังอัณฑะ 3 วัน ไข้ ปัสสาวะมี pyuria กด epididymis เจ็บมาก",
 "D":"Torsion ปวด<b>เฉียบพลันรุนแรง</b>ในไม่กี่ชั่วโมง พบบ่อยในวัยรุ่น อัณฑะยกสูงวางแนวขวาง cremasteric reflex หาย — ชีทเน้นว่าปวดเป็นสำคัญและประวัติสั้น แต่โจทย์ไม่เจ็บเลย · จะถูกถ้าเด็กชาย 14 ปีตื่นนอนมาปวดอัณฑะซ้ายรุนแรง 3 ชั่วโมง คลื่นไส้อาเจียน อัณฑะยกสูงแนวขวาง cremasteric reflex ไม่มี"},
 trap="เห็นก้อนในถุงอัณฑะแล้วนึกถึง hydrocele ที่พบบ่อยกว่า — ตัวตัดสินคือ<b>ส่องไฟไม่ผ่าน + อยู่ในเนื้ออัณฑะ + ไม่เจ็บ</b> = มะเร็งจนกว่าพิสูจน์ได้ว่าไม่ใช่ · คำว่า 'painless' ตัด torsion และ epididymitis ออกทันที",
 summary=[
 "ก้อน<b>แข็งในเนื้ออัณฑะ ไม่เจ็บ ส่องไฟไม่ผ่าน</b> = testicular germ cell tumor จนกว่าพิสูจน์ได้ว่าไม่ใช่",
 "แยก 3 แกน: ในหรือนอกอัณฑะ · ทึบหรือน้ำ (transillumination) · ปวดเฉียบพลันหรือไม่",
 "ส่องไฟผ่าน: hydrocele (ล้อมรอบอัณฑะ) · spermatocele และ epididymal cyst (เหนือ-หลังอัณฑะ แยกได้)",
 "ปวดเด่น: torsion (เฉียบพลันเป็นชั่วโมง cremasteric reflex หาย) · epididymitis (ค่อยเป็น ไข้ pyuria Prehn sign) · hematocele หลังกระแทกเป็นก้อนทึบได้",
 "ยืนยันด้วย scrotal US: <b>hypoechoic ในเนื้ออัณฑะ</b> = suspicious · intratesticular solid mass ราว 90–95% เป็นมะเร็ง",
 "Germ cell ราว 95% ของมะเร็งอัณฑะ · พบบ่อยอายุ 20–40 ปี · ปัจจัยเสี่ยงหลัก cryptorchidism",
 "Hydrocele ใหม่ในชายหนุ่มที่คลำเนื้ออัณฑะไม่ได้ → US ทุกราย เพราะมะเร็งอาจซ่อนอยู่"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 75 ให้ solid testicular mass และลายมือ irregular surface, nodularity เป็นลักษณะที่สงสัยมะเร็ง ส่วนชีทหน้า 27 แยกกลุ่มถุงน้ำ (hydrocele, spermatocele, epididymal cyst) ออกจากก้อนทึบและ torsion ที่ปวดเด่น ตรงกับ EAU Testicular Cancer 2025 และ AUA 2023 ที่ให้ intratesticular solid mass ต้องทำ US + markers แล้วผ่าตัด · ชีทเพิ่ม hematocele ซึ่งเป็นก้อนเลือดทึบที่หน้าตาคล้ายกันได้ จึงต้องถามประวัติกระแทกและทำ US ไม่ตัดสินจากการคลำอย่างเดียว",
 mnemonic="<b>'แข็ง-ในอัณฑะ-ไม่เจ็บ-ไม่ส่องผ่าน = มะเร็งจนกว่าจะพิสูจน์ได้ว่าไม่ใช่'</b>",
 guide="EAU Guidelines on Testicular Cancer 2025; AUA/SUO Guideline: Diagnosis and Treatment of Early Stage Testicular Cancer 2023; Campbell-Walsh-Wein Urology 13th ed. (2025) — Neoplasms of the testis",
 variants=[
 "ชาย 28 ปีถุงอัณฑะโตจาก hydrocele ตึงจนคลำเนื้ออัณฑะไม่ได้ → scrotal US ก่อนเจาะดูดน้ำหรือผ่าตัด เพราะอาจมีมะเร็งซ่อนอยู่",
 "ชาย 35 ปีอัณฑะบวมเจ็บ ได้ยาปฏิชีวนะ 2 สัปดาห์แล้วยังเหลือก้อนแข็งในเนื้ออัณฑะ → US ซ้ำ + markers สงสัยมะเร็งที่แสดงอาการคล้ายอักเสบ",
 "ชาย 30 ปีนมโตสองข้าง คลำถุงอัณฑะไม่พบก้อน → scrotal US หามะเร็งอัณฑะขนาดเล็กที่หลั่ง hCG",
 "ชาย 40 ปีปวดหลังเรื้อรัง CT พบก้อนต่อมน้ำเหลือง retroperitoneum ขนาดใหญ่ → ตรวจอัณฑะและ US สองข้างหา primary germ cell tumor ก่อนสรุปว่าเป็นมะเร็งอื่น"])

mk(Q, 152, [76],
 stem="A 27-year-old man has a solid hypoechoic intratesticular mass on scrotal ultrasonography. Radical inguinal orchiectomy is planned. Which serum tests should be obtained before surgery?",
 opts=["CA 19-9 and CEA","PTH and serum calcium","Plasma free metanephrine and normetanephrine","β-hCG, AFP and LDH","CA-125 and HE4"],
 interp="ชาย 27 ปี US พบ<b>ก้อนทึบ hypoechoic ในเนื้ออัณฑะ</b> = สงสัย testicular germ cell tumor และนัดผ่าตัดแล้ว → ถามเลือดที่ต้องเจาะ<b>ก่อน</b>ผ่าตัด หลักคือ markers 3 ตัวที่ใช้แยกชนิด staging และติดตามผล",
 why="Serum tumor markers ของ germ cell tumor มี 3 ตัว: <b>AFP</b> (จาก yolk sac และ embryonal — <b>ไม่สูงใน pure seminoma</b>) · <b>β-hCG</b> (จาก syncytiotrophoblast — สูงมากใน choriocarcinoma สูงเล็กน้อยใน seminoma บางราย) · <b>LDH</b> (ไม่จำเพาะ สะท้อนปริมาณก้อน) · ต้องเจาะ<b>ก่อนการรักษาใด ๆ รวมทั้ง orchiectomy</b> (AUA 2023) เพราะ (1) ช่วยบอกชนิด — AFP สูง = มีองค์ประกอบ non-seminoma (2) เป็น<b>ค่าตั้งต้น</b>ไว้ดูว่าหลังผ่าตัดลดลงตาม half-life หรือไม่ (AFP 5–7 วัน · hCG 24–36 ชม.) (3) ใช้กำหนด <b>S category</b> ใน TNMS (AJCC ใช้ค่าหลัง orchiectomy) และ risk group ของ IGCCCG · markers ปกติ<b>ไม่ได้ตัดมะเร็ง</b> เพราะ seminoma ส่วนใหญ่ markers ปกติ · ควรเสนอ<b>ฝากอสุจิ</b>ก่อนผ่าตัดในรายที่อัณฑะอีกข้างผิดปกติหรือมีบุตรยาก · สไลด์หน้า 76 ลายมือ <b>\"→ TNM<u>S</u> staging\"</b> และ <b>\"ต้องเจาะก่อน treat\"</b>",
 wrong={
 "A":"CA 19-9 และ CEA เป็น markers ของมะเร็งทางเดินอาหารและท่อน้ำดี ไม่ได้สร้างจาก germ cell tumor จึงไม่ช่วยแยกชนิดหรือ staging มะเร็งอัณฑะ · จะถูกถ้าชาย 64 ปีตัวเหลืองไม่เจ็บ น้ำหนักลด CT พบก้อนที่หัวตับอ่อนแบบผ่าตัดได้ และนัดทำ Whipple operation",
 "B":"PTH และแคลเซียมใช้ยืนยัน primary hyperparathyroidism ก่อนผ่าตัดต่อมพาราไทรอยด์ — ไม่เกี่ยวกับก้อนอัณฑะ · จะถูกถ้าหญิง 55 ปีนิ่วไตซ้ำ กระดูกบาง แคลเซียมในเลือดสูงจากการตรวจสุขภาพ US คอพบก้อนหลังต่อมไทรอยด์ และนัดทำ parathyroidectomy",
 "C":"Plasma metanephrines ใช้คัด pheochromocytoma ก่อนผ่าตัดต่อมหมวกไต เพื่อเตรียม alpha-blockade ไม่ให้ความดันพุ่งระหว่างผ่าตัด — ไม่เกี่ยวกับมะเร็งอัณฑะ · จะถูกถ้าหญิง 45 ปีความดันสูงเป็นพัก ๆ ใจสั่น เหงื่อแตก CT พบก้อนต่อมหมวกไตขวา 4 cm และนัดทำ adrenalectomy",
 "E":"CA-125 และ HE4 ใช้คำนวณความเสี่ยงมะเร็งรังไข่ (ROMA) ในก้อนที่ปีกมดลูก — ไม่ใช้ในเพศชายและไม่สร้างจากมะเร็งอัณฑะ · จะถูกถ้าหญิง 58 ปีวัยหมดประจำเดือน ท้องอืด US พบก้อนรังไข่ซ้ายมีส่วนทึบปนน้ำ และนัดผ่าตัดเอาก้อนออก"},
 trap="คิดว่าเจาะ markers หลังได้ผลชิ้นเนื้อก็ได้ — ถ้าเจาะหลังผ่าตัดอย่างเดียวจะ<b>ไม่มีค่าตั้งต้น</b> แปลผลการลดตาม half-life ไม่ได้ และพลาด AFP ที่บอกว่ามี non-seminoma · มะเร็งอัณฑะ = <b>AFP + β-hCG + LDH ก่อนมีด</b>",
 summary=[
 "ก้อนอัณฑะสงสัยมะเร็ง → เจาะ <b>AFP, β-hCG, LDH ก่อน orchiectomy</b> ทุกราย",
 "AFP: yolk sac และ embryonal · <b>ไม่สูงใน pure seminoma</b> · half-life 5–7 วัน",
 "β-hCG: syncytiotrophoblast · สูงมากใน choriocarcinoma · seminoma สูงเล็กน้อยได้ · half-life 24–36 ชม.",
 "LDH: ไม่จำเพาะ สะท้อน tumor burden · ใช้ทั้ง staging และพยากรณ์โรค",
 "S category ใช้ค่า<b>หลัง orchiectomy</b>: S1 = LDH &lt;1.5×ULN, hCG &lt;5,000 mIU/mL, AFP &lt;1,000 ng/mL · S3 = LDH &gt;10×ULN, hCG &gt;50,000, AFP &gt;10,000",
 "Markers ปกติไม่ตัดมะเร็ง · seminoma ส่วนใหญ่ markers ปกติ",
 "ก่อนผ่าตัดเสนอฝากอสุจิ โดยเฉพาะรายที่อัณฑะอีกข้างผิดปกติหรือมีบุตรยาก"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 76 ระบุ markers ทั้ง 3 และลายมือเน้นว่าต้องเจาะก่อนรักษาและใช้เป็น S ของ TNMS ตรงกับ AUA 2023 (เจาะก่อนการรักษาใด ๆ รวม orchiectomy) และ EAU 2025 · รายละเอียดที่สไลด์ไม่ได้บอก: ค่า S ตาม AJCC 8th ใช้ค่าหลังผ่าตัด ส่วน IGCCCG (update 2021) ใช้ค่าก่อนเริ่มเคมีบำบัด ค่าก่อนผ่าตัดจึงเป็นฐานไว้คำนวณการลดตาม half-life ไม่ใช่ค่าที่ใช้ stage โดยตรง",
 mnemonic="<b>'A-B-L ก่อนมีด' — AFP, β-hCG, LDH ก่อน orchiectomy</b>",
 guide="AUA/SUO Guideline: Diagnosis and Treatment of Early Stage Testicular Cancer 2023; EAU Guidelines on Testicular Cancer 2025; AJCC Cancer Staging Manual 8th ed. (2017) — Testis; IGCCCG Update Consortium (J Clin Oncol 2021)",
 variants=[
 "ชาย 30 ปี markers ทั้ง 3 ปกติ แต่ US พบก้อน hypoechoic ในอัณฑะ → ยังต้องทำ radical inguinal orchiectomy เพราะ markers ปกติไม่ตัดมะเร็ง",
 "ชาย 25 ปี AFP ก่อนผ่าตัด 4,000 ng/mL → หลังผ่าตัดเจาะซ้ำเป็นระยะ เทียบกับค่าที่คาดจาก half-life 5–7 วัน เพื่อแยก stage I กับ IS",
 "ชาย 33 ปีอัณฑะอีกข้างฝ่อจากอัณฑะค้างในวัยเด็ก และพบก้อนในข้างที่ปกติ → เสนอฝากอสุจิก่อนผ่าตัด และวัด testosterone เป็นค่าตั้งต้น",
 "ชาย 29 ปีเป็นไวรัสตับอักเสบบีเรื้อรัง AFP สูงเล็กน้อยคงที่ ไม่มีก้อนในอัณฑะ → ประเมินตับก่อน ไม่ใช่หลักฐานของ germ cell tumor"])

mk(Q, 153, [76, 's27'],
 stem="A 30-year-old man undergoes radical inguinal orchiectomy, and pathology reports pure seminoma. Preoperative AFP was 850 ng/mL and β-hCG was mildly elevated; liver function tests are normal. How should this tumor be managed?",
 opts=["As pure seminoma, per the histology report","As a nonseminomatous germ cell tumor","As a sex cord-stromal tumor","As a spermatocytic tumor","As primary testicular lymphoma"],
 interp="ผลชิ้นเนื้อ pure seminoma แต่<b>AFP ก่อนผ่าตัด 850 ng/mL</b> โดยการทำงานของตับปกติ · β-hCG สูงเล็กน้อยเป็นตัวล่อ → ถามว่าจะรักษาเป็นเนื้องอกชนิดใด หลักคือ<b>seminoma ไม่สร้าง AFP</b>",
 why="เซลล์ seminoma <b>ไม่สร้าง AFP</b> — AFP มาจากองค์ประกอบ <b>yolk sac tumor</b> (และ embryonal บางส่วน) เมื่อ AFP สูงชัดโดยไม่มีสาเหตุจากตับ จึงแปลว่ามี<b>องค์ประกอบ non-seminoma ที่พยาธิแพทย์ตัดตรวจไม่ถึง</b> (sampling error ของ mixed GCT ซึ่งพบบ่อยกว่าชนิดเดี่ยว) หรืออยู่ในจุดแพร่กระจาย → ต้องจัดเป็น <b>nonseminomatous GCT (NSGCT)</b> และรักษาตามแนวทาง NSGCT (surveillance, RPLND หรือ BEP ตามระยะ) ไม่ใช่แนวทาง seminoma (carboplatin หรือ radiotherapy ซึ่งไม่ครอบคลุม non-seminoma) · ส่วน<b>β-hCG สูงเล็กน้อยพบได้ใน seminoma ราว 15–20%</b> จาก syncytiotrophoblastic giant cells จึงไม่เปลี่ยนการวินิจฉัย · ก่อนสรุปต้องตัด AFP สูงจากสาเหตุอื่น: โรคตับ, hereditary persistence of AFP, ค่าสูงเล็กน้อยที่คงที่ไม่ขึ้น · ชีทหน้า 27 <b>\"ถ้า AFP สูง แสดงว่าไม่ใช่ pure seminoma น่าจะต้องรักษาแบบ non-seminoma\"</b>",
 wrong={
 "A":"ยึดผลชิ้นเนื้ออย่างเดียวพลาด เพราะพยาธิแพทย์ตรวจได้เพียงบางส่วนของก้อน — AFP 850 ที่ตับปกติบอกว่ามี non-seminoma ส่วน β-hCG สูงเล็กน้อยไม่ขัดกับ seminoma · จะถูกถ้าชาย 38 ปีผลชิ้นเนื้อ pure seminoma AFP ปกติ β-hCG 40 mIU/mL และ LDH สูงเล็กน้อย",
 "C":"Sex cord-stromal tumor (Leydig หรือ Sertoli) ไม่ใช่ germ cell จึงไม่สร้าง AFP หรือ hCG และพยาธิวิทยาก็ไม่ได้รายงาน · Leydig cell tumor อาจหลั่ง estrogen ทำให้นมโต · จะถูกถ้าชาย 40 ปีนมโตสองข้าง ก้อนเล็กในอัณฑะ markers ปกติ ผลชิ้นเนื้อเป็น Leydig cell tumor มี Reinke crystals",
 "D":"Spermatocytic tumor (ชื่อเดิม spermatocytic seminoma) พบในชาย<b>สูงอายุ</b> ไม่สัมพันธ์กับ GCNIS markers ปกติ แพร่กระจายน้อยมาก orchiectomy อย่างเดียวมักพอ — ไม่อธิบาย AFP สูง · จะถูกถ้าชาย 68 ปีก้อนอัณฑะโตช้า markers ปกติ ผลชิ้นเนื้อเป็นเซลล์สามขนาดและไม่มี GCNIS",
 "E":"Lymphoma ของอัณฑะเป็นก้อนอัณฑะที่พบบ่อยที่สุดในชาย<b>อายุเกิน 60 ปี</b> ส่วนใหญ่ diffuse large B-cell เป็นสองข้างได้ markers ปกติ รักษาด้วย R-CHOP ร่วม CNS prophylaxis — ไม่สร้าง AFP · จะถูกถ้าชาย 70 ปีอัณฑะสองข้างโต markers ปกติ ผลชิ้นเนื้อเป็น large B-cell ที่ CD20 บวก"},
 trap="เชื่อผลพยาธิ 'pure seminoma' และเห็น β-hCG สูงซึ่ง seminoma มีได้ — ตัวตัดสินคือ <b>AFP</b>: seminoma ไม่สร้าง AFP ถ้า AFP สูงชัดและตับปกติ = รักษาแบบ NSGCT เสมอ",
 summary=[
 "<b>AFP สูงชัด = ไม่ใช่ pure seminoma</b> → รักษาแบบ NSGCT แม้ผลชิ้นเนื้อเป็น pure seminoma",
 "Seminoma: AFP ปกติเสมอ · β-hCG สูงเล็กน้อยได้ราว 15–20% (syncytiotrophoblastic giant cells)",
 "AFP มาจาก yolk sac tumor ± embryonal · hCG มาจาก choriocarcinoma และ syncytiotrophoblast",
 "สาเหตุที่ผลชิ้นเนื้อพลาด: sampling error ของ mixed GCT ซึ่งพบบ่อยกว่าชนิดเดี่ยว",
 "ตัด AFP สูงจากสาเหตุอื่นก่อน: โรคตับ · hereditary persistence of AFP · ค่าสูงเล็กน้อยคงที่ไม่ขึ้น",
 "ผลต่อการรักษา: seminoma ไวต่อรังสีและ carboplatin · NSGCT ใช้ surveillance, RPLND หรือ BEP ตามระยะ"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 27 เขียนตรงว่า AFP สูงแสดงว่าไม่ใช่ pure seminoma ต้องรักษาแบบ non-seminoma และสไลด์หน้า 76 ให้ AFP เป็น marker ที่ต้องเจาะก่อนรักษา ตรงกับ AUA 2023 (AFP สูงชัดและเพิ่มขึ้นใน pure seminoma ให้รักษาเป็น NSGCT) และ EAU 2025 · จุดที่ชีทไม่ได้เตือน: AFP สูงเล็กน้อยคงที่อาจมาจากตับหรือพันธุกรรม จึงต้องดูแนวโน้มก่อนเปลี่ยนการรักษา ส่วนค่า 850 ที่ตับปกติชัดพอ",
 mnemonic="<b>'Seminoma ไม่มี A' — AFP ขึ้นเมื่อไร = non-seminoma</b>",
 guide="AUA/SUO Guideline: Diagnosis and Treatment of Early Stage Testicular Cancer 2023; EAU Guidelines on Testicular Cancer 2025; NCCN Guidelines Testicular Cancer 2025; WHO Classification of Urinary and Male Genital Tumours 5th ed. (2022)",
 variants=[
 "ชาย 26 ปี pure seminoma ก้อนจำกัดในอัณฑะ markers หลังผ่าตัดปกติ CT ปกติ → surveillance เป็นทางเลือกหลัก (carboplatin 1 cycle เป็นทางเลือก)",
 "ชาย 32 ปีผลชิ้นเนื้อ seminoma แต่ CT พบต่อมน้ำเหลือง retroperitoneum โตและ AFP สูงขึ้นทุกครั้ง → เคมีบำบัดแบบ NSGCT ตามกลุ่มเสี่ยง IGCCCG",
 "ชาย 28 ปี mixed GCT embryonal 60% ร่วม seminoma 40% → รักษาแบบ NSGCT องค์ประกอบ non-seminoma เพียงบางส่วนก็พอ",
 "ชาย 40 ปีไขมันพอกตับ AFP 12 ng/mL คงที่มา 2 ปี ไม่มีก้อนอัณฑะ → ไม่ใช่ข้อบ่งชี้รักษามะเร็ง ติดตามและหาสาเหตุจากตับ"])

# ---- ตัดความยาว 151–153 ให้ไม่เกินเพดาน (lenchk) ----
Q['151'].update(
 interp="ชาย 31 ปี ก้อน<b>แข็ง ขรุขระ ในเนื้ออัณฑะ ไม่เจ็บ</b> และ<b>ส่องไฟไม่ผ่าน</b> = ก้อนทึบ ไม่ใช่ถุงน้ำ → ถามการวินิจฉัยที่น่าจะเป็นที่สุด หลักคือแยกก้อน 3 แกน: ในหรือนอกอัณฑะ · ทึบหรือน้ำ · ปวดเฉียบพลันหรือไม่",
 why="การแยกก้อนในถุงอัณฑะใช้ 3 แกน: (1) <b>ตำแหน่ง</b> — ก้อนที่แยกจากอัณฑะได้ (epididymis, cord) ส่วนใหญ่ไม่ร้าย แต่<b>ก้อนทึบในเนื้ออัณฑะราว 90–95% เป็นมะเร็ง</b> (2) <b>ทึบหรือน้ำ</b> — hydrocele, spermatocele, epididymal cyst <b>ส่องไฟผ่าน</b> ก้อนทึบไม่ผ่าน (3) <b>อาการปวด</b> — torsion และ epididymitis ปวดเฉียบพลัน กดเจ็บ ขณะที่<b>มะเร็งอัณฑะส่วนใหญ่ไม่เจ็บ</b> มักคลำพบเองหรือพบหลังถูกกระแทก · ชายอายุ 20–40 ปีที่มี<b>ก้อนแข็งในอัณฑะ ไม่เจ็บ ส่องไฟไม่ผ่าน = testicular germ cell tumor จนกว่าจะพิสูจน์ได้ว่าไม่ใช่</b> (germ cell ราว 95% ของมะเร็งอัณฑะ) → ยืนยันด้วย <b>scrotal US</b> (hypoechoic ในเนื้ออัณฑะ) + เจาะ markers แล้วผ่าตัดทางขาหนีบ · สไลด์หน้า 75 <b>\"Scotal examination: solid testicular mass\"</b> ลายมือ <b>\"irregular surface, nodularity\"</b>",
 wrong={
 "A":"Hydrocele = น้ำใน tunica vaginalis <b>ล้อมรอบอัณฑะ</b> นุ่มตึง ส่องไฟผ่าน — ก้อนในโจทย์แข็ง ขรุขระ ส่องไฟไม่ผ่าน จึงไม่ใช่น้ำ · จะถูกถ้าชาย 62 ปีถุงอัณฑะขวาโตช้า ๆ หลายเดือน นุ่มตึง ส่องไฟสว่างทั้งก้อน US เห็นน้ำรอบอัณฑะที่เนื้อปกติ",
 "B":"Spermatocele เป็นถุงน้ำของ epididymis อยู่<b>เหนือและหลังอัณฑะ แยกจากเนื้ออัณฑะได้</b> ส่องไฟผ่าน — ก้อนในโจทย์อยู่ในเนื้ออัณฑะ ส่องไฟไม่ผ่าน · จะถูกถ้าชาย 45 ปีมีก้อนกลมนุ่ม 2 cm ที่หัว epididymis แยกจากอัณฑะได้ชัด ส่องไฟผ่าน ไม่เจ็บ",
 "C":"Acute epididymitis ปวดบวม<b>ค่อยเป็นค่อยไป</b> มีไข้ ปัสสาวะแสบขัด กด epididymis ด้านหลังอัณฑะเจ็บ — โจทย์ไม่เจ็บ ไม่มีไข้ ก้อนอยู่ในเนื้ออัณฑะ · จะถูกถ้าชาย 24 ปีปวดบวมด้านหลังอัณฑะ 3 วัน ไข้ pyuria กด epididymis เจ็บมาก",
 "D":"Torsion ปวด<b>เฉียบพลันรุนแรง</b>ในไม่กี่ชั่วโมง พบบ่อยในวัยรุ่น อัณฑะยกสูงแนวขวาง cremasteric reflex หาย — โจทย์ไม่เจ็บเลย · จะถูกถ้าเด็กชาย 14 ปีตื่นนอนมาปวดอัณฑะซ้ายรุนแรง 3 ชั่วโมง อาเจียน อัณฑะยกสูงแนวขวาง cremasteric reflex ไม่มี"},
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 75 ให้ solid testicular mass ลายมือ irregular surface, nodularity ชีทหน้า 27 แยกถุงน้ำออกจากก้อนทึบและ torsion ที่ปวดเด่น ตรงกับ EAU 2025 และ AUA 2023 · ชีทเพิ่ม hematocele ที่เป็นก้อนทึบคล้ายกัน จึงต้องทำ US ทุกราย",
 variants=Q['151']['variants'][:3])
Q['152'].update(
 wrong=dict(Q['152']['wrong'], **{
 "A":"CA 19-9 และ CEA เป็น markers ของมะเร็งทางเดินอาหารและท่อน้ำดี ไม่ได้สร้างจาก germ cell tumor · จะถูกถ้าชาย 64 ปีตัวเหลืองไม่เจ็บ น้ำหนักลด CT พบก้อนที่หัวตับอ่อนแบบผ่าตัดได้ และนัดทำ Whipple operation",
 "B":"PTH และแคลเซียมใช้ยืนยัน primary hyperparathyroidism ก่อนผ่าตัดพาราไทรอยด์ — ไม่เกี่ยวกับก้อนอัณฑะ · จะถูกถ้าหญิง 55 ปีนิ่วไตซ้ำ กระดูกบาง แคลเซียมสูงจากการตรวจสุขภาพ US พบก้อนหลังต่อมไทรอยด์ และนัดทำ parathyroidectomy",
 "C":"Plasma metanephrines ใช้คัด pheochromocytoma ก่อนผ่าตัดต่อมหมวกไตเพื่อเตรียม alpha-blockade — ไม่เกี่ยวกับมะเร็งอัณฑะ · จะถูกถ้าหญิง 45 ปีความดันสูงเป็นพัก ๆ ใจสั่น เหงื่อแตก CT พบก้อนต่อมหมวกไตขวา 4 cm และนัดทำ adrenalectomy"}),
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 76 ให้ markers ทั้ง 3 ลายมือเน้นต้องเจาะก่อนรักษาและเป็น S ของ TNMS ตรงกับ AUA 2023 และ EAU 2025 · สไลด์ไม่ได้บอกว่า S ตาม AJCC 8th ใช้ค่าหลังผ่าตัด ค่าก่อนผ่าตัดจึงเป็นฐานไว้ดูการลดตาม half-life",
 variants=Q['152']['variants'][:3])
Q['153'].update(
 why=Q['153']['why'].replace(" (sampling error ของ mixed GCT ซึ่งพบบ่อยกว่าชนิดเดี่ยว)"," (sampling error ของ mixed GCT)"),
 wrong=dict(Q['153']['wrong'], **{
 "A":"ยึดผลชิ้นเนื้ออย่างเดียวพลาด เพราะพยาธิแพทย์ตรวจได้เพียงบางส่วนของก้อน — AFP 850 ที่ตับปกติบอกว่ามี non-seminoma · จะถูกถ้าชาย 38 ปีผลชิ้นเนื้อ pure seminoma AFP ปกติ β-hCG 40 mIU/mL และ LDH สูงเล็กน้อย",
 "C":"Sex cord-stromal tumor (Leydig หรือ Sertoli) ไม่ใช่ germ cell จึงไม่สร้าง AFP หรือ hCG และพยาธิไม่ได้รายงาน · จะถูกถ้าชาย 40 ปีนมโตสองข้าง ก้อนเล็กในอัณฑะ markers ปกติ ผลชิ้นเนื้อเป็น Leydig cell tumor มี Reinke crystals",
 "D":"Spermatocytic tumor พบในชาย<b>สูงอายุ</b> ไม่สัมพันธ์กับ GCNIS markers ปกติ แทบไม่แพร่กระจาย orchiectomy อย่างเดียวมักพอ — ไม่อธิบาย AFP สูง · จะถูกถ้าชาย 68 ปีก้อนอัณฑะโตช้า markers ปกติ ผลชิ้นเนื้อเป็นเซลล์สามขนาดและไม่มี GCNIS",
 "E":"Lymphoma เป็นก้อนอัณฑะที่พบบ่อยที่สุดในชาย<b>อายุเกิน 60 ปี</b> ส่วนใหญ่ DLBCL เป็นสองข้างได้ markers ปกติ — ไม่สร้าง AFP · จะถูกถ้าชาย 70 ปีอัณฑะสองข้างโต markers ปกติ ผลชิ้นเนื้อเป็น large B-cell ที่ CD20 บวก"}),
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ชีทหน้า 27 เขียนตรงว่า AFP สูงแสดงว่าไม่ใช่ pure seminoma ต้องรักษาแบบ non-seminoma ตรงกับ AUA 2023 และ EAU 2025 · ชีทไม่ได้เตือนว่า AFP สูงเล็กน้อยคงที่อาจมาจากตับหรือพันธุกรรม จึงต้องดูแนวโน้ม ส่วนค่า 850 ที่ตับปกติชัดพอ",
 variants=Q['153']['variants'][:3])

mk(Q, 154, [76, 's27'],
 stem="A 29-year-old man underwent radical inguinal orchiectomy for a nonseminomatous germ cell tumor. Preoperative AFP was 2,400 ng/mL. Four weeks after surgery, AFP is 1,800 ng/mL, liver function tests are normal, and CT of the chest, abdomen and pelvis shows no lesion. What is the most likely explanation for this AFP result?",
 opts=["Complete resection with normal marker clearance","Benign elevation from acute hepatitis","Residual mature teratoma in the retroperitoneum","A new primary tumor in the remaining testis","Persistent occult metastatic disease"],
 interp="หลัง orchiectomy 4 สัปดาห์ <b>AFP ลดจาก 2,400 เหลือ 1,800</b> ทั้งที่ตับปกติและ CT ไม่พบรอยโรค → ถามว่าค่า AFP นี้อธิบายด้วยอะไร หลักคือ AFP half-life 5–7 วัน ถ้าตัดหมดต้องลดเร็วกว่านี้มาก",
 why="หลังตัดก้อนหมด markers ต้องลดตาม <b>half-life</b>: <b>AFP 5–7 วัน</b> · <b>β-hCG 24–36 ชม.</b> — 4 สัปดาห์คือ AFP ผ่านไป 4–5 half-life ค่า 2,400 ควรเหลือ<b>ไม่เกินราว 150 ng/mL</b> แต่ผู้ป่วยในโจทย์ยังเหลือ 1,800 (ลดเพียงราว 25%) = ยังมี<b>เซลล์มะเร็งที่สร้าง AFP เหลืออยู่</b> ซึ่งเล็กเกินกว่า CT จะเห็น → <b>occult metastatic disease</b> · CT ปกติแต่ markers ค้างหรือสูงขึ้นหลังผ่าตัด = <b>clinical stage IS</b> ถือเป็นโรคแพร่กระจาย รักษาด้วย<b>เคมีบำบัด (BEP 3 cycles หรือ EP 4 cycles)</b> ไม่ใช่ surveillance · ก่อนสรุปต้องเจาะซ้ำยืนยันแนวโน้ม และตัดเหตุลวง: โรคตับ (AFP) · hypogonadism ที่ LH สูงทำ hCG บวกลวง · US อัณฑะอีกข้างหา primary ที่สอง · ชีทหน้า 27 <b>\"หลังการผ่าตัดแล้วยังมีระดับของ tumour markers สูงอยู่ อาจแสดงว่ามีเนื้อมะเร็งหลงค้างอยู่ และอาจแสดงว่า stage ควรจะสูงกว่าที่ให้ไว้เดิม\"</b>",
 wrong={
 "A":"ถ้าตัดหมด AFP ต้องลดครึ่งทุก 5–7 วัน — ลดเพียงราว 25% ใน 4 สัปดาห์ช้าเกินไปมาก การดูแค่ว่า 'ลดลง' จึงพลาด · จะถูกถ้าชาย 26 ปี AFP ก่อนผ่าตัด 2,400 ng/mL หลังผ่าตัด 1 สัปดาห์เหลือ 1,100 สัปดาห์ที่ 4 เหลือ 120 และ CT ปกติ",
 "B":"ตับอักเสบหรือตับที่กำลังซ่อมแซมทำ AFP สูงได้ แต่มักสูงไม่มากและมี transaminase ผิดปกติ — โจทย์ระบุ LFT ปกติ · จะถูกถ้าชาย 30 ปีหลังรักษา NSGCT จน AFP ปกติแล้ว ต่อมาตัวเหลือง ALT 1,200 U/L HBsAg บวก และ AFP ขึ้นเป็น 60 ng/mL",
 "C":"Mature teratoma <b>ไม่สร้าง AFP หรือ hCG</b> teratoma ที่เหลือจึงมาเป็นก้อนบน CT ที่ markers ปกติ ไม่ใช่ AFP ค้างโดยไม่มีก้อน · ไม่มีสถานการณ์ใดที่ AFP สูงอธิบายได้ด้วย mature teratoma เพราะเนื้อเยื่อนี้ไม่สร้าง marker",
 "D":"มะเร็งอัณฑะอีกข้างพบราว 1–2% สร้าง AFP ได้โดย CT ไม่เห็น — แต่ AFP ที่<b>ไม่ลดตามคาดตั้งแต่หลังผ่าตัด</b>ชี้โรคค้างจากก้อนเดิม · จะถูกถ้าชาย 33 ปี AFP กลับปกติหลังผ่าตัด 3 ปีต่อมาสูงใหม่ CT ปกติ US อัณฑะที่เหลือพบก้อน hypoechoic 1 cm"},
 trap="เห็น AFP <b>ลดลง</b>จาก 2,400 เป็น 1,800 แล้วคิดว่าตอบสนองดี — ต้องเทียบกับ<b>ค่าที่คาดจาก half-life</b> ไม่ใช่ดูแค่ทิศทาง · CT ปกติไม่ได้แปลว่าไม่มีโรค markers ค้าง = stage IS",
 summary=[
 "หลังตัดหมด markers ต้องลดตาม half-life: <b>AFP 5–7 วัน · β-hCG 24–36 ชม.</b> · ลดช้ากว่าคาด ค้าง หรือสูงขึ้น = มีโรคเหลือ",
 "AFP 2,400 ผ่าน 4 สัปดาห์ (4–5 half-life) ควรเหลือไม่เกินราว 150 ng/mL",
 "CT ปกติ + markers ค้างหลัง orchiectomy = <b>clinical stage IS</b> → เคมีบำบัด BEP 3 cycles หรือ EP 4 cycles",
 "ก่อนสรุป: เจาะซ้ำยืนยันแนวโน้ม · ตัดโรคตับ (AFP) · hypogonadism LH สูงทำ hCG บวกลวง · US อัณฑะอีกข้าง",
 "Mature teratoma และ GCNIS <b>ไม่สร้าง markers</b> · teratoma ที่เหลือ = ก้อนบน CT ที่ markers ปกติ",
 "S category (AJCC 8th) ใช้ค่าหลัง orchiectomy · IGCCCG ใช้ค่าก่อนเริ่มเคมีบำบัด"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ชีทหน้า 27 เขียนตรงว่า markers ที่ยังสูงหลังผ่าตัดแสดงว่ามีมะเร็งค้างและ stage สูงกว่าเดิม ตรงกับ AUA 2023 และ EAU 2025 ที่ให้ stage IS รับเคมีบำบัด · ชีทไม่ได้บอกเกณฑ์ half-life และเหตุบวกลวงที่ต้องตัดก่อนรักษา",
 mnemonic="<b>'ไม่ลดตาม half-life = ยังมีมะเร็ง' — AFP 5–7 วัน · hCG 1–1.5 วัน</b>",
 guide="AUA/SUO Guideline: Diagnosis and Treatment of Early Stage Testicular Cancer 2023; EAU Guidelines on Testicular Cancer 2025; NCCN Guidelines Testicular Cancer 2025; AJCC Cancer Staging Manual 8th ed. (2017) — Testis",
 variants=[
 "ชาย 27 ปี seminoma β-hCG ก่อนผ่าตัด 300 mIU/mL หลังผ่าตัด 1 สัปดาห์เหลือ 8 → ลดตาม half-life เหมาะสม ติดตามจนปกติ ไม่ต้องให้เคมีบำบัด",
 "ชาย 35 ปี β-hCG ค้างต่ำ ๆ หลังผ่าตัด testosterone ต่ำ LH สูง → ให้ testosterone ระยะสั้นแล้วเจาะซ้ำ ถ้า hCG หายคือบวกลวงจาก LH",
 "ชาย 24 ปี NSGCT ระหว่าง surveillance AFP ที่เคยปกติสูงขึ้นสองครั้งติดกัน CT ยังปกติ → ถือเป็น relapse ประเมินกลุ่มเสี่ยงแล้วให้เคมีบำบัด"])

mk(Q, 155, [77],
 stem="A 26-year-old man has a right testicular germ cell tumor. Which lymph node group is the first landing site?",
 opts=["Left para-aortic nodes","Interaortocaval nodes","Superficial inguinal nodes","External iliac nodes","Left supraclavicular nodes"],
 interp="ชาย 26 ปีมะเร็ง germ cell ของ<b>อัณฑะขวา</b> → ถามต่อมน้ำเหลืองด่านแรก (primary landing zone) หลักคืออัณฑะเจริญจากระดับไตแล้วเลื่อนลง ทางน้ำเหลืองจึงตาม gonadal vessels ขึ้นไป retroperitoneum ไม่ใช่ขาหนีบ",
 why="อัณฑะเกิดที่ระดับ <b>L1–L2 ใกล้ไต</b> แล้วเลื่อนลงถุงอัณฑะโดยลากหลอดเลือดและท่อน้ำเหลืองตามมา ท่อน้ำเหลืองจึงวิ่งตาม <b>gonadal vein</b> ขึ้นไป retroperitoneum: <b>ข้างขวา</b> gonadal vein เทเข้า IVC โดยตรง → ด่านแรกคือ <b>interaortocaval</b> (ระหว่าง IVC กับ aorta ใต้ renal vein) รองลงมา precaval และ paracaval · <b>ข้างซ้าย</b> gonadal vein เทเข้า left renal vein → <b>left para-aortic</b> และ preaortic · การข้ามฝั่ง<b>จากขวาไปซ้ายพบได้</b> ส่วนซ้ายไปขวาพบน้อย มักเมื่อต่อมก้อนใหญ่ · มะเร็งกระจาย<b>เป็นลำดับ (stepwise)</b> จาก retroperitoneum → cisterna chyli → thoracic duct → mediastinum และ left supraclavicular · ไป <b>inguinal</b> เฉพาะเมื่อมี scrotal violation หรือก้อนลามถึงผิวถุงอัณฑะ · ใช้วางแผน template ของ RPLND และอ่าน CT staging · สไลด์หน้า 77 <b>\"Right : interaortocaval LN\"</b>",
 wrong={
 "A":"Left para-aortic เป็นด่านแรกของ<b>อัณฑะซ้าย</b> เพราะ gonadal vein ซ้ายเทเข้า left renal vein — อัณฑะขวาไปถึงได้จากการข้ามฝั่ง แต่ไม่ใช่ด่านแรก · จะถูกถ้าชาย 30 ปีมี seminoma อัณฑะซ้าย ไม่เคยผ่าตัดขาหนีบหรือถุงอัณฑะ",
 "C":"Superficial inguinal รับน้ำเหลืองจาก<b>ผิวถุงอัณฑะ</b> ไม่ใช่จากเนื้ออัณฑะ จะเกี่ยวข้องเมื่อทางน้ำเหลืองถูกเปลี่ยน · จะถูกถ้าชาย 34 ปีมะเร็งอัณฑะขวาที่ลามทะลุถึงผิวหนังถุงอัณฑะ หรือเคยตัดอัณฑะผ่านแผลที่ถุงอัณฑะ",
 "D":"External iliac รับน้ำเหลืองที่ตาม<b>ท่อนำอสุจิ</b>ลงอุ้งเชิงกราน ไม่ใช่ทางหลักของเนื้ออัณฑะ · จะถูกถ้าชาย 40 ปีมะเร็งอัณฑะขวาที่ลามเข้า epididymis และ spermatic cord จนน้ำเหลืองไหลตาม vas ไปต่อม external iliac",
 "E":"Left supraclavicular (Virchow node) เป็นด่าน<b>ปลายทาง</b>ที่มะเร็งไปถึงทาง thoracic duct หลังผ่าน retroperitoneum · ไม่มีสถานการณ์ใดที่เป็นด่านแรกของมะเร็งอัณฑะ เพราะน้ำเหลืองต้องผ่านต่อม retroperitoneum และ cisterna chyli ก่อน"},
 trap="จำสลับซ้ายขวา หรือคิดว่ามะเร็งอัณฑะไปขาหนีบแบบมะเร็งองคชาต — จำจากหลอดเลือดดำ: <b>ขวาเข้า IVC → interaortocaval · ซ้ายเข้า renal vein → para-aortic</b> · inguinal ต่อเมื่อถุงอัณฑะถูกรบกวน",
 summary=[
 "<b>อัณฑะขวา → interaortocaval</b> (รอง precaval, paracaval) · อัณฑะซ้าย → para-aortic, preaortic",
 "เหตุ: อัณฑะเกิดที่ระดับไต L1–L2 ท่อน้ำเหลืองตาม gonadal vein ขึ้นไป retroperitoneum",
 "ข้ามฝั่ง: ขวา → ซ้ายพบได้ · ซ้าย → ขวาพบน้อย มักเมื่อโรคก้อนใหญ่",
 "Stepwise: retroperitoneum → cisterna chyli → thoracic duct → mediastinum, left supraclavicular · ยกเว้น choriocarcinoma ไปทางเลือดเร็ว",
 "Inguinal เฉพาะ scrotal violation หรือก้อนลามผิวถุงอัณฑะ · ลาม epididymis หรือ cord อาจไป external iliac",
 "ใช้กำหนด template ของ RPLND และจุดที่ต้องดูใน CT staging"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 77 ระบุ Right : interaortocaval LN พร้อมแผนภาพกลุ่มต่อม 1–12 ตรงกับ Campbell-Walsh-Wein 13e และ template ของ RPLND ใน EAU 2025 · สไลด์ไม่ได้บอกการข้ามฝั่งขวาไปซ้าย ซึ่งทำให้ template ข้างขวากว้างกว่าข้างซ้าย",
 mnemonic="<b>'ขวาเข้า IVC — อยู่ระหว่างสองท่อ (interaortocaval) · ซ้ายเข้าไต — ข้าง aorta (para-aortic)'</b>",
 guide="EAU Guidelines on Testicular Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Surgery of testicular tumors; AUA/SUO Guideline: Early Stage Testicular Cancer 2023",
 variants=[
 "ชาย 28 ปี NSGCT อัณฑะขวา CT พบต่อม interaortocaval 2 cm ร่วมต่อม left para-aortic → การข้ามฝั่งขวาไปซ้ายพบได้ RPLND ต้องครอบคลุมฝั่งซ้ายด้วย",
 "ชาย 25 ปีมะเร็งอัณฑะ CT พบต่อม retroperitoneum ใหญ่ → คลำต่อม supraclavicular ซ้ายทุกราย เพราะเป็นทางต่อไปผ่าน thoracic duct",
 "ชายที่เคยผ่าตัดซ่อมไส้เลื่อนขาหนีบข้างเดียวกันแล้วเป็นมะเร็งอัณฑะ → ทางน้ำเหลืองอาจเปลี่ยน ต้องดูต่อม iliac และ inguinal ใน CT ด้วย"])

mk(Q, 156, [77],
 stem="A 24-year-old man has a painless left testicular mass. Scrotal ultrasonography shows a solid intratesticular lesion, and serum AFP is elevated. He has had no previous scrotal or inguinal surgery. Which nodal group is the most likely first site of metastasis?",
 opts=["Interaortocaval nodes","Left superficial inguinal nodes","Obturator nodes","Left renal hilar nodes","Left para-aortic nodes"],
 interp="ชาย 24 ปีก้อนทึบใน<b>อัณฑะซ้าย</b> AFP สูง = NSGCT · ระบุว่า<b>ไม่เคยผ่าตัดถุงอัณฑะหรือขาหนีบ</b> → ทางน้ำเหลืองปกติ ถามต่อมด่านแรก หลักคือตาม gonadal vein ซ้ายซึ่งเทเข้า left renal vein",
 why="น้ำเหลืองของอัณฑะวิ่งตาม <b>gonadal vessels</b> ขึ้นไป retroperitoneum ไม่ลงขาหนีบ เพราะอัณฑะเกิดที่ระดับไตแล้วเลื่อนลง · <b>gonadal vein ซ้ายเทเข้า left renal vein</b> ด่านแรกจึงเป็น <b>left para-aortic</b> (ข้าง aorta ใต้ left renal vein) และ preaortic · ข้างขวาเทเข้า IVC → interaortocaval · การ<b>ข้ามฝั่งซ้ายไปขวาพบน้อย</b> มักเกิดเมื่อต่อมก้อนใหญ่ ต่อมโตเฉพาะฝั่งขวาในมะเร็งอัณฑะซ้ายจึงผิดแบบแผน ต้องทบทวน · การที่ไม่เคยผ่าตัดถุงอัณฑะหรือขาหนีบสำคัญ เพราะ scrotal violation, orchiopexy หรือ herniorrhaphy เปลี่ยนทางน้ำเหลืองไป inguinal และ iliac · CT staging ต้องดู <b>primary landing zone</b> ให้ละเอียด และ RPLND template ข้างซ้ายครอบคลุม para-aortic ตั้งแต่ระดับ renal vein ถึงจุดที่ ureter ข้าม iliac · สไลด์หน้า 77 <b>\"Left : para-aortic LN\"</b>",
 wrong={
 "A":"Interaortocaval เป็นด่านแรกของ<b>อัณฑะขวา</b> เพราะ gonadal vein ขวาเทเข้า IVC — มะเร็งอัณฑะซ้ายไปถึงได้น้อยและมักเมื่อต่อมฝั่งซ้ายโตมากแล้ว · จะถูกถ้าชาย 31 ปี seminoma อัณฑะขวา ไม่เคยผ่าตัดถุงอัณฑะหรือขาหนีบ",
 "B":"Superficial inguinal รับน้ำเหลืองจากผิวถุงอัณฑะ ไม่ใช่เนื้ออัณฑะ — โจทย์ระบุไม่เคยผ่าตัดถุงอัณฑะหรือขาหนีบ · จะถูกถ้าชาย 29 ปีเคยตัดอัณฑะซ้ายผ่านแผลที่ถุงอัณฑะ แล้วผลเป็นมะเร็ง ทางน้ำเหลืองของผิวถุงอัณฑะซ้ายจึงไปขาหนีบซ้าย",
 "C":"Obturator nodes เป็นด่านแรกของมะเร็งในอุ้งเชิงกราน เช่น ต่อมลูกหมากและกระเพาะปัสสาวะ ไม่ใช่อัณฑะที่ระบายขึ้น retroperitoneum · จะถูกถ้าชาย 66 ปีมะเร็งต่อมลูกหมาก Gleason 4+4 PSA 25 ng/mL ที่วางแผน pelvic lymph node dissection",
 "D":"Renal hilar nodes อยู่ที่ขั้วไต เป็นทางระบายของ<b>ไต</b> — ต่อมของอัณฑะซ้ายอยู่ใต้ left renal vein ข้าง aorta ส่วน suprahilar เกี่ยวเมื่อโรคก้อนใหญ่ · จะถูกถ้าชาย 60 ปีมีก้อน renal cell carcinoma ไตซ้าย 7 cm และประเมินต่อมก่อนผ่าตัด"},
 trap="สลับซ้ายขวากับอัณฑะขวา หรือคิดว่ามะเร็งอัณฑะไปขาหนีบเหมือนก้อนผิวหนัง — ซ้ายตาม gonadal vein เข้า renal vein = <b>para-aortic</b> · ประโยค 'ไม่เคยผ่าตัด' ตัด inguinal ออก",
 summary=[
 "<b>อัณฑะซ้าย → left para-aortic</b> และ preaortic ใต้ left renal vein · อัณฑะขวา → interaortocaval",
 "เหตุ: gonadal vein ซ้ายเทเข้า left renal vein · ขวาเทเข้า IVC",
 "ซ้ายไปขวาพบน้อย (มักเมื่อโรคก้อนใหญ่) · ขวาไปซ้ายพบได้บ่อยกว่า",
 "ผ่าตัดถุงอัณฑะ orchiopexy herniorrhaphy เดิม → ทางน้ำเหลืองเปลี่ยนไป inguinal และ iliac",
 "CT staging: ดู primary landing zone ละเอียด · เกณฑ์ทั่วไป short axis ≥1 cm",
 "RPLND template ซ้าย: para-aortic ตั้งแต่ renal vein ลงไปถึงจุดที่ ureter ข้าม iliac"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 77 ระบุ Left : para-aortic LN และไฮไลต์หมายเลข 5 Paraaortic ในแผนภาพ ตรงกับ Campbell-Walsh-Wein 13e และ EAU 2025 · สไลด์ไม่ได้บอกว่าการผ่าตัดขาหนีบหรือถุงอัณฑะเดิมเปลี่ยนทางน้ำเหลือง ซึ่งต้องถามประวัติก่อนอ่าน CT",
 mnemonic="<b>'ซ้ายเข้าไต ข้าง aorta' — left gonadal vein → left renal vein → para-aortic</b>",
 guide="EAU Guidelines on Testicular Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025) — Surgery of testicular tumors; AUA/SUO Guideline: Early Stage Testicular Cancer 2023",
 variants=[
 "ชาย 27 ปี NSGCT อัณฑะซ้าย CT พบต่อม para-aortic ซ้าย 1.5 cm markers ปกติ → clinical stage IIA เลือก RPLND หรือเคมีบำบัดได้",
 "ชาย 33 ปีเคยทำ orchiopexy ซ้ายตอนเด็ก แล้วเป็นมะเร็งอัณฑะซ้าย → ทางน้ำเหลืองเปลี่ยน ต้องดูต่อม iliac และ inguinal ใน CT ด้วย",
 "ชาย 30 ปีมะเร็งอัณฑะซ้าย CT พบต่อมโตเฉพาะ interaortocaval ฝั่งซ้ายปกติ → ผิดแบบแผน ทบทวนภาพหรือหาสาเหตุอื่นของต่อมโต"])

mk(Q, 157, [77, 's26'],
 stem="A 23-year-old man with a testicular mass has hemoptysis and normal retroperitoneal nodes. Which histology is most likely?",
 opts=["Classic seminoma","Mature teratoma","Yolk sac tumor","Choriocarcinoma","Leydig cell tumor"],
 interp="ชาย 23 ปีก้อนอัณฑะ ไอเป็นเลือด (ก้อนที่ปอด) แต่<b>ต่อม retroperitoneum ปกติ</b> = กระจายข้ามขั้นไม่ผ่านต่อมน้ำเหลือง → ถามชนิดเนื้องอก หลักคือชนิดเดียวที่กระจายทางเลือดตั้งแต่แรก",
 why="มะเร็งอัณฑะส่วนใหญ่กระจาย<b>ทางน้ำเหลืองเป็นลำดับ</b> ไป retroperitoneum ก่อน แล้วจึงขึ้น thoracic duct ไปปอด · ข้อยกเว้นสำคัญคือ <b>choriocarcinoma</b> ซึ่งมี cytotrophoblast และ syncytiotrophoblast ที่ธรรมชาติ<b>รุกเข้าหลอดเลือด</b> จึง<b>กระจายทางเลือดตั้งแต่แรก</b> ไป<b>ปอด สมอง ตับ</b> แม้ต่อม retroperitoneum ปกติ · ก้อนในอัณฑะมักเล็กหรือฝ่อจนเป็น burned-out · <b>β-hCG สูงมาก</b> (มักเกิน 50,000 mIU/mL) ทำให้นมโต หรือ hyperthyroidism เพราะ hCG คล้าย TSH · ก้อนแพร่กระจาย<b>เลือดออกง่าย</b> → ไอเป็นเลือด เลือดออกในสมอง และ choriocarcinoma syndrome หลังเริ่มเคมีบำบัด · hCG &gt;50,000 หรือ nonpulmonary visceral metastasis = <b>poor risk</b> ตาม IGCCCG · สไลด์หน้า 77 <b>\"testicular cancer spreads in predictable and stepwise fashion except choriocarcinoma (distant metastasis)\"</b>",
 wrong={
 "A":"Seminoma กระจาย<b>ทางน้ำเหลืองเป็นลำดับ</b> ไป retroperitoneum ก่อน การไปปอดโดยข้ามต่อมพบน้อย β-hCG สูงได้เพียงเล็กน้อย · จะถูกถ้าชาย 38 ปีก้อนอัณฑะโตช้า AFP ปกติ CT พบต่อม retroperitoneum ก้อนเดียว 4 cm ปอดปกติ",
 "B":"Teratoma ในผู้ใหญ่ร้ายได้ กระจายทางน้ำเหลือง ดื้อเคมีบำบัด และไม่สร้าง markers — ไม่ใช่ชนิดที่ไปปอดทางเลือดตั้งแต่แรก · จะถูกถ้าชาย 27 ปีหลัง BEP markers ปกติแล้ว แต่ก้อน retroperitoneum โตขึ้นเรื่อย ๆ เป็นถุงน้ำหลายช่อง",
 "C":"Yolk sac tumor สร้าง <b>AFP</b> ในผู้ใหญ่มักอยู่ใน mixed GCT และกระจายตามลำดับทางน้ำเหลือง แต่เป็นมะเร็งอัณฑะที่พบบ่อยที่สุดในเด็กเล็ก · จะถูกถ้าเด็กชาย 18 เดือนอัณฑะขวาโตไม่เจ็บ AFP สูงเกินเกณฑ์ตามอายุมาก",
 "E":"Leydig cell tumor เป็น sex cord-stromal ส่วนใหญ่ไม่ร้าย (ร้ายราว 10%) สร้าง testosterone หรือ estrogen markers ปกติ · จะถูกถ้าเด็กชาย 7 ปีมีขนหัวหน่าว องคชาตโต โตเร็ว คลำได้ก้อนเล็กในอัณฑะ testosterone สูง"},
 trap="คิดว่ามะเร็งอัณฑะทุกชนิดต้องผ่าน retroperitoneum ก่อนไปปอด — ปอดมีก้อนแต่ต่อม retroperitoneum ปกติ = ข้ามขั้น = <b>choriocarcinoma</b> ที่รุกหลอดเลือดตั้งแต่แรก",
 summary=[
 "<b>Choriocarcinoma = กระจายทางเลือดตั้งแต่แรก</b> ข้ามต่อม retroperitoneum ไปปอด สมอง ตับ",
 "ชนิดอื่นกระจายทางน้ำเหลืองเป็นลำดับ: retroperitoneum → thoracic duct → mediastinum, supraclavicular → ปอด",
 "ลักษณะ: β-hCG สูงมาก (มัก &gt;50,000) · ก้อนอัณฑะเล็กหรือ burned-out · นมโต · hyperthyroidism",
 "ก้อนแพร่กระจายเลือดออกง่าย: ไอเป็นเลือด เลือดออกในสมอง · choriocarcinoma syndrome หลังเริ่มเคมีบำบัด",
 "IGCCCG poor risk (NSGCT): hCG &gt;50,000 · AFP &gt;10,000 · LDH &gt;10×ULN · nonpulmonary visceral mets · mediastinal primary",
 "ชีทหน้า 26: <b>อาจเข้าสู่หลอดเลือดดำของอัณฑะได้ ทำให้ไปทั่วร่างกายอย่างรวดเร็ว</b>"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 77 เขียนตรงว่า stepwise ยกเว้น choriocarcinoma (distant metastasis) ตรงกับ Campbell-Walsh-Wein 13e และ EAU 2025 · ชีทหน้า 26 เขียนเรื่องเข้าหลอดเลือดดำแบบรวม ๆ ไม่ได้ระบุว่าเป็น choriocarcinoma และไม่มี IGCCCG",
 mnemonic="<b>'Chorio = Circulation' — ไปทางเลือด hCG พุ่ง เลือดออกง่าย</b>",
 guide="EAU Guidelines on Testicular Cancer 2025; IGCCCG Update Consortium (J Clin Oncol 2021); Campbell-Walsh-Wein Urology 13th ed. (2025); WHO Classification of Urinary and Male Genital Tumours 5th ed. (2022)",
 variants=[
 "ชาย 25 ปีเริ่ม BEP แล้วไอเป็นเลือดมากและหอบภายในไม่กี่วัน β-hCG 200,000 → choriocarcinoma syndrome จากเลือดออกในก้อนปอด",
 "ชาย 22 ปีชักเฉียบพลัน CT สมองพบก้อนเลือดออกหลายจุด อัณฑะมีแผลเป็นเล็ก β-hCG สูงมาก → burned-out GCT ชนิด choriocarcinoma",
 "ชาย 28 ปีใจสั่น น้ำหนักลด TSH ต่ำ FT4 สูง ร่วมก้อนอัณฑะ → hCG สูงกระตุ้นตัวรับ TSH ให้ตรวจ β-hCG"])

mk(Q, 158, [78, 's27'],
 stem="A 28-year-old man has a 3-cm solid intratesticular mass on scrotal ultrasonography, with elevated β-hCG. The contralateral testis is normal, and staging shows no life-threatening metastasis. What is the most appropriate management?",
 opts=["Repeat ultrasonography in six to eight weeks","Inguinal orchiectomy with high cord ligation","Simple orchiectomy via scrotal incision","Chemotherapy first, then delayed orchiectomy","Partial orchiectomy through an inguinal incision"],
 interp="ชาย 28 ปีก้อนทึบในอัณฑะ 3 cm + β-hCG สูง = มะเร็งอัณฑะ อัณฑะอีกข้างปกติ ไม่มีการแพร่กระจายที่คุกคามชีวิต → ถามการจัดการ หลักคือผ่าทางขาหนีบ คุม cord ก่อน และตัดผูกสูงที่ internal ring",
 why="การผ่าตัดมาตรฐานคือ <b>radical inguinal orchiectomy</b>: ลงแผลที่<b>ขาหนีบ</b>เหมือนผ่าไส้เลื่อน เปิด external oblique เข้าหา spermatic cord แล้ว<b>หนีบ cord ด้วย soft clamp ก่อนจับอัณฑะ</b> (กันเซลล์มะเร็งหลุดเข้าหลอดเลือดและน้ำเหลืองขณะบีบ) จากนั้นดึงอัณฑะพร้อม tunics ออกทางแผล แล้ว<b>ตัดและผูก cord สูงที่ internal ring</b> (มักผูกด้วยไหมไม่ละลายเหลือปลายยาว ช่วยหาตอ cord ถ้าต้องทำ RPLND) — ได้ทั้งการวินิจฉัย การรักษาก้อนปฐมภูมิ และ pT staging · <b>ห้ามผ่าทางถุงอัณฑะ</b> เพราะเปิดทางน้ำเหลืองใหม่ไปขาหนีบ · ก่อนผ่าตัดเจาะ markers เสนอฝากอสุจิ และ<b>คุยเรื่องอัณฑะเทียม</b> · การเก็บอัณฑะ (partial) ใช้เฉพาะรายคัดเลือก · สไลด์หน้า 78 <b>\"High ligation of spermatic cord at internal ring\"</b> และ <b>\"Remove testis through inguinal incision\"</b>",
 wrong={
 "A":"US ซ้ำใน 6–8 สัปดาห์ใช้กับรอยโรคไม่ชัดเจนที่ markers ปกติ (AUA 2023) — ก้อนทึบ 3 cm ร่วม β-hCG สูงคือมะเร็ง การรอเสี่ยงแพร่กระจาย · จะถูกถ้าชาย 30 ปีตรวจมีบุตรยาก US พบจุด hypoechoic 4 mm คลำไม่ได้ markers ปกติ",
 "C":"ตัดอัณฑะผ่านถุงอัณฑะ = <b>scrotal violation</b> เปิดทางน้ำเหลืองไปขาหนีบ เพิ่ม local recurrence และคุม cord สูงไม่ได้ · จะถูกถ้าชาย 74 ปีมะเร็งต่อมลูกหมากแพร่กระจายกระดูก เลือกตัดอัณฑะสองข้างเพื่อลดฮอร์โมนแทนการฉีดยา",
 "D":"ให้เคมีบำบัดก่อนใช้เมื่อ<b>โรคแพร่กระจายรุนแรงจนคุกคามชีวิต</b> รอผ่าตัดไม่ได้ — โจทย์ระบุไม่มีภาวะนั้น · จะถูกถ้าชาย 25 ปีก้อนอัณฑะ หอบเหนื่อยจากก้อนเต็มปอด β-hCG 300,000 mIU/mL และมีก้อนในสมองหลายก้อน",
 "E":"ผ่าตัดเก็บอัณฑะใช้กับ<b>อัณฑะข้างเดียว ก้อนสองข้าง</b> หรือก้อน &lt;2 cm ในรายคัดเลือก — ก้อน 3 cm ที่อัณฑะอีกข้างปกติไม่เข้าเกณฑ์ · จะถูกถ้าชาย 32 ปีมีอัณฑะข้างเดียวหลังตัดอีกข้างจาก torsion พบก้อน 1 cm markers ปกติ"},
 trap="คิดว่าควรเก็บอัณฑะหรือผ่าทางถุงอัณฑะที่ใกล้ก้อนกว่า — มะเร็งอัณฑะต้อง<b>ผ่าทางขาหนีบ คุม cord ก่อน ผูกสูงที่ internal ring</b> · partial เฉพาะอัณฑะข้างเดียว ก้อนสองข้าง หรือก้อนเล็กรายคัดเลือก",
 summary=[
 "ก้อนอัณฑะสงสัยมะเร็ง → <b>radical inguinal orchiectomy + high ligation ที่ internal ring</b>",
 "ขั้นตอน: แผลขาหนีบ → หนีบ cord ด้วย soft clamp ก่อนจับอัณฑะ → ดึงอัณฑะพร้อม tunics ออก → ตัดผูกสูง",
 "ห้ามผ่าทางถุงอัณฑะ (scrotal violation) → ทางน้ำเหลืองไปขาหนีบ เพิ่ม local recurrence",
 "ก่อนผ่าตัด: markers · ฝากอสุจิ · คุยเรื่องอัณฑะเทียม (AUA 2023)",
 "Partial orchiectomy: อัณฑะข้างเดียว · ก้อนสองข้าง · ก้อน &lt;2 cm รายคัดเลือก",
 "รอยโรคไม่ชัดเจน markers ปกติ → US ซ้ำ 6–8 สัปดาห์ · แพร่กระจายคุกคามชีวิต → เคมีบำบัดก่อน",
 "ชีทหน้า 27: <b>หนีบ spermatic cord ด้วย soft clamp ก่อน แล้วจึงเอาอัณฑะขึ้นมาดู</b>"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 78 ให้ high ligation ที่ internal ring และเอาอัณฑะออกทางแผลขาหนีบ ชีทหน้า 27 บรรยายการหนีบ cord ก่อนจับอัณฑะ ตรงกับ AUA 2023 และ EAU 2025 · สไลด์และชีทไม่ได้พูดถึง partial orchiectomy อัณฑะเทียม และฝากอสุจิ",
 mnemonic="<b>'ขาหนีบ–หนีบก่อน–ผูกสูง' — ไม่แตะถุงอัณฑะ</b>",
 guide="AUA/SUO Guideline: Diagnosis and Treatment of Early Stage Testicular Cancer 2023; EAU Guidelines on Testicular Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
 "ชาย 35 ปีก้อนอัณฑะสองข้างพร้อมกัน ข้างละ 1.5 cm testosterone ปกติ → พิจารณา partial orchiectomy ทางขาหนีบร่วม frozen section เพื่อเก็บฮอร์โมน",
 "ชาย 26 ปีผ่าทางขาหนีบแล้ว frozen section ของก้อนเล็กเป็น epidermoid cyst → เก็บอัณฑะไว้ ตัดเฉพาะก้อน",
 "ชาย 29 ปีอยากมีบุตร ก่อน radical orchiectomy → ฝากอสุจิก่อน เพราะการรักษาต่อหลังผ่าตัดอาจกดการสร้างอสุจิ"])

mk(Q, 159, [78, 's27'],
 stem="A 25-year-old man has a 1.5-cm hypoechoic intratesticular mass. Tumor markers are normal, and he hopes to keep the testis if the lesion proves benign. Which of the following should be avoided?",
 opts=["Sperm banking before surgery","Discussion of a testicular prosthesis","Trans-scrotal needle aspiration","Inguinal exploration with early cord clamping","Frozen section during inguinal exploration"],
 interp="ก้อน hypoechoic 1.5 cm ในอัณฑะ markers ปกติ และอยากเก็บอัณฑะถ้าไม่ร้าย → ถามสิ่งที่<b>ต้องหลีกเลี่ยง</b> markers ปกติและความอยากเก็บอัณฑะคือตัวล่อให้เจาะพิสูจน์ก่อน หลักคือห้ามรบกวนถุงอัณฑะ",
 why="<b>ห้ามเจาะชิ้นเนื้อหรือดูดเซลล์ก้อนอัณฑะผ่านถุงอัณฑะ</b> (trans-scrotal biopsy หรือ FNA) เพราะเป็น <b>scrotal violation</b>: เข็มผ่าน tunica vaginalis และผิวถุงอัณฑะ ทำให้<b>เซลล์มะเร็งหลุดตามรอยเข็ม</b> และเปิดทาง<b>น้ำเหลืองใหม่ไปขาหนีบ</b> ซึ่งปกติอัณฑะไม่ระบายไป เพิ่ม local recurrence และพื้นที่ที่ต้องติดตาม · markers ปกติ<b>ไม่ตัดมะเร็ง</b> (seminoma ส่วนใหญ่ markers ปกติ) และ FNA ลบลวงได้ · ถ้าอยากเก็บอัณฑะ ทางที่ถูกคือ<b>ผ่าทางขาหนีบ หนีบ cord ก่อน</b> แล้วตัดเฉพาะก้อนส่ง <b>frozen section</b> — ไม่ร้ายเก็บอัณฑะ ร้ายทำ radical orchiectomy ต่อทันที (testis-sparing ในก้อน &lt;2 cm รายคัดเลือก, AUA 2023) · ฝากอสุจิและคุยเรื่องอัณฑะเทียมเป็นสิ่งที่ควรทำ · สไลด์หน้า 78 <b>\"Trans-scrotal biopsy or fine needle aspiration/ biopsy\"</b> ลายมือ <b>\"* ห้าม biopsy testicular mass\"</b>",
 wrong={
 "A":"ข้อความถูก — <b>ฝากอสุจิ</b>ควรเสนอก่อนผ่าตัดในรายที่ยังอยากมีบุตร เพราะผู้ป่วยมะเร็งอัณฑะจำนวนมากคุณภาพอสุจิต่ำตั้งแต่แรก และการรักษาต่อ (เคมีบำบัด รังสี RPLND) อาจทำให้มีบุตรยากหรือหลั่งไม่ออก · ไม่ทำให้มะเร็งแย่ลง",
 "B":"ข้อความถูก — AUA 2023 ให้<b>คุยเรื่องอัณฑะเทียมก่อนผ่าตัด</b> ใส่พร้อมกันทางแผลขาหนีบได้โดยไม่เพิ่มการกลับเป็นซ้ำ · ตัวล่อคือความเชื่อว่าห้ามใส่วัสดุเทียมในผ่าตัดมะเร็ง ความเสี่ยงหลักคือติดเชื้อหรือเลื่อนตำแหน่งซึ่งพบน้อย",
 "D":"ข้อความถูก — <b>ผ่าทางขาหนีบและหนีบ cord ก่อน</b>จับอัณฑะเป็นหลักของการผ่าตัดก้อนอัณฑะทั้ง radical และ testis-sparing กันเซลล์หลุดเข้าหลอดเลือดขณะบีบและไม่รบกวนถุงอัณฑะ · เป็นสิ่งที่ต้องทำ ไม่ใช่สิ่งที่ต้องหลีกเลี่ยง",
 "E":"ข้อความถูก — <b>frozen section</b> ระหว่างผ่าทางขาหนีบคือวิธีพิสูจน์ก้อนเล็กที่ markers ปกติอย่างปลอดภัยแทนการเจาะผ่านถุงอัณฑะ ถ้าไม่ร้าย เช่น epidermoid cyst ก็เก็บอัณฑะได้ · ใช้ในรายที่อยากเก็บอัณฑะแบบผู้ป่วยในโจทย์"},
 trap="markers ปกติ + ก้อนเล็ก + อยากเก็บอัณฑะ ชวนให้ 'เจาะพิสูจน์ก่อน' — ก้อนอัณฑะ<b>ห้ามเจาะผ่านถุงอัณฑะ</b> พิสูจน์ด้วย frozen section ทางขาหนีบ · อัณฑะเทียมและฝากอสุจิเป็นสิ่งที่ควรทำ",
 summary=[
 "<b>ห้าม trans-scrotal biopsy หรือ FNA ก้อนอัณฑะ</b> = scrotal violation",
 "ผลเสีย: เซลล์มะเร็งตามรอยเข็ม · ทางน้ำเหลืองใหม่ไป inguinal · local recurrence เพิ่ม",
 "Markers ปกติไม่ตัดมะเร็ง · FNA ลบลวงได้",
 "อยากเก็บอัณฑะ → ผ่าทางขาหนีบ หนีบ cord ก่อน ตัดก้อนส่ง frozen section",
 "Testis-sparing (AUA 2023): ก้อน &lt;2 cm รายคัดเลือก · อัณฑะข้างเดียว · ก้อนสองข้าง",
 "ควรทำก่อนผ่าตัด: markers · ฝากอสุจิ · คุยเรื่องอัณฑะเทียม",
 "ชีทหน้า 27: <b>ไม่มีการทำ biopsy ก่อนผ่าตัด</b>"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 78 จัด trans-scrotal biopsy หรือ FNA เป็น scrotal violation ลายมือเขียนห้าม biopsy ตรงกับ AUA 2023 และ EAU 2025 · ลายมือหมายถึงห้ามเจาะผ่านถุงอัณฑะ ปัจจุบันยังส่ง frozen section ทางขาหนีบได้ในรายเก็บอัณฑะ",
 mnemonic="<b>'เข็มห้ามแตะถุง' — พิสูจน์ก้อนอัณฑะด้วย frozen section ทางขาหนีบ</b>",
 guide="AUA/SUO Guideline: Diagnosis and Treatment of Early Stage Testicular Cancer 2023; EAU Guidelines on Testicular Cancer 2025; Campbell-Walsh-Wein Urology 13th ed. (2025)",
 variants=[
 "ชาย 30 ปี US พบก้อนลาย onion-ring ไม่มีเลือดไปเลี้ยง markers ปกติ สงสัย epidermoid cyst → ผ่าทางขาหนีบตัดก้อนส่ง frozen section เก็บอัณฑะได้",
 "ชาย 27 ปีเคยถูกเจาะ FNA ผ่านถุงอัณฑะแล้วผลเป็น seminoma → radical inguinal orchiectomy และนับเป็น scrotal violation ในการติดตาม",
 "ชาย 24 ปีก้อนอัณฑะสงสัยมะเร็ง ยังไม่อยากใส่อัณฑะเทียมวันผ่าตัด → ใส่ภายหลังได้ ไม่ต้องตัดสินวันนั้น"])

mk(Q, 160, [78, 's26', 's27'],
 stem="A 32-year-old man had a testicular tumor removed through a scrotal incision. Which additional nodal basin is now at risk?",
 opts=["Left supraclavicular nodes","Inguinal nodes","Ipsilateral iliac nodes","Contralateral para-aortic nodes","Axillary nodes"],
 interp="ตัดก้อนอัณฑะผ่าน<b>แผลที่ถุงอัณฑะ</b> = scrotal violation → ถามต่อมน้ำเหลืองที่เสี่ยงเพิ่มขึ้น หลักคือเนื้ออัณฑะระบายไป retroperitoneum แต่ผิวถุงอัณฑะระบายไปขาหนีบ",
 why="เนื้ออัณฑะระบายน้ำเหลืองตาม gonadal vessels ไป <b>retroperitoneum</b> ส่วน<b>ผิวหนังและชั้นของถุงอัณฑะระบายไป inguinal</b> · การผ่าตัดหรือเจาะผ่านถุงอัณฑะ (<b>scrotal violation</b>) ทำให้เซลล์มะเร็งปนเปื้อนแผลและเชื่อมทางน้ำเหลืองของอัณฑะกับถุงอัณฑะ → <b>ต่อม inguinal</b> และผิวถุงอัณฑะกลายเป็นที่เสี่ยงเพิ่ม และยังเหลือ cord ที่ไม่ได้ผูกสูง · ผลจริงน้อยกว่าที่เคยเชื่อ: meta-analysis พบ <b>local recurrence ราว 2.9% เทียบ 0.4%</b> แต่การกลับเป็นซ้ำที่ไกลและอัตรารอดไม่ต่างกัน · การดูแล: ตรวจขาหนีบและถุงอัณฑะในการติดตาม พิจารณาเอา cord ที่เหลือออกทางขาหนีบ ปัจจุบัน<b>ไม่ต้องตัด hemiscrotum หรือฉายรังสีขาหนีบทุกราย</b> และ stage I ยังเลือก surveillance ได้ · สไลด์หน้า 78 <b>\"SCOTAL VIOLATION\"</b> : <b>\"alter normal lymphatic drainage of testis\"</b>",
 wrong={
 "A":"Left supraclavicular เป็นด่านถัดจาก retroperitoneum ผ่าน thoracic duct เสี่ยงจากการกระจายตามลำดับ ไม่ได้เพิ่มจากแผลที่ถุงอัณฑะ · จะถูกถ้าชาย 28 ปีมะเร็งอัณฑะที่ CT พบต่อม retroperitoneum โตหลายต่อม ด่านถัดไปคือต่อมคอซ้าย",
 "C":"Iliac nodes เสี่ยงเพิ่มเมื่อเคย<b>ผ่าตัดขาหนีบ</b>ที่ตัดทางน้ำเหลืองเดิมตาม cord — แผลที่ถุงอัณฑะเปลี่ยนไปที่ขาหนีบเป็นหลัก · จะถูกถ้าชาย 30 ปีเคยทำ orchiopexy และซ่อมไส้เลื่อนขาหนีบข้างเดียวกันในวัยเด็ก แล้วเกิดมะเร็งในอัณฑะข้างนั้น",
 "D":"Para-aortic ฝั่งตรงข้ามเสี่ยงจากการข้ามฝั่ง โดยเฉพาะขวาไปซ้ายเมื่อต่อมฝั่งเดียวกันโตมาก ไม่เกี่ยวกับแผลที่ถุงอัณฑะ · จะถูกถ้าชาย 27 ปีมะเร็งอัณฑะขวาที่ CT พบต่อม interaortocaval 4 cm ฝั่งซ้ายจึงต้องรวมใน RPLND",
 "E":"Axillary ไม่อยู่ในเส้นทางน้ำเหลืองของอัณฑะหรือถุงอัณฑะ · ไม่มีสถานการณ์ใดที่การผ่าตัดหรือมะเร็งอัณฑะทำให้ต่อมรักแร้เป็นแอ่งเสี่ยงเพิ่ม เพราะผิวถุงอัณฑะระบายไปขาหนีบ และอัณฑะระบายไป retroperitoneum"},
 trap="คิดว่าผ่าทางไหนก็ได้ผลเท่ากันเพราะเอาก้อนออกหมด — ผิวถุงอัณฑะระบายไป<b>ขาหนีบ</b> การผ่าผ่านถุงอัณฑะจึงเพิ่มแอ่ง inguinal · ด่านอื่นเสี่ยงจากการกระจายตามลำดับ ไม่ใช่จากแผล",
 summary=[
 "<b>Scrotal violation → ต่อม inguinal เสี่ยงเพิ่ม</b> เพราะผิวถุงอัณฑะระบายไปขาหนีบ",
 "Scrotal violation: ตัดอัณฑะผ่านถุงอัณฑะ · trans-scrotal biopsy หรือ FNA",
 "ผล: local recurrence ราว 2.9% เทียบ 0.4% · distant recurrence และอัตรารอดไม่ต่างกัน",
 "ติดตาม: ตรวจขาหนีบและถุงอัณฑะ · พิจารณาเอา cord ที่เหลือออกทางขาหนีบ",
 "ปัจจุบันไม่ต้องตัด hemiscrotum หรือฉายรังสีขาหนีบทุกราย · stage I ยัง surveillance ได้",
 "ชีทหน้า 26: <b>โดยปกติจะไม่ไปต่อมน้ำเหลืองที่ขาหนีบถ้าไม่ได้ทำ biopsy</b>"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 78 ให้ scrotal violation alter normal lymphatic drainage of testis ชีทหน้า 26 เขียนว่าปกติไม่ไปขาหนีบถ้าไม่ได้ biopsy ตรงกับ AUA 2023 และ EAU 2025 · ข้อมูลปัจจุบันพบผลต่ออัตรารอดน้อย จึงไม่ต้องตัด hemiscrotum ทุกราย",
 mnemonic="<b>'ผ่าถุง → ลงขาหนีบ' — แผลถุงอัณฑะเปิดทาง inguinal</b>",
 guide="AUA/SUO Guideline: Diagnosis and Treatment of Early Stage Testicular Cancer 2023; EAU Guidelines on Testicular Cancer 2025; Capelouto CC et al. J Urol 1995 — meta-analysis of scrotal violation",
 variants=[
 "ชาย 30 ปีเคย scrotal orchiectomy มาก่อน seminoma stage I → ยังเลือก surveillance ได้ แต่ต้องตรวจขาหนีบและถุงอัณฑะทุกครั้งที่นัด",
 "ชาย 26 ปีหลัง scrotal orchiectomy มีก้อนเกิดซ้ำที่แผลถุงอัณฑะ → local recurrence จาก scrotal violation ตัดถุงอัณฑะส่วนที่มีก้อนออก",
 "ชาย 29 ปีก้อนอัณฑะลามทะลุผิวถุงอัณฑะเอง → ต่อม inguinal เสี่ยงแม้ไม่ได้ผ่าทางถุงอัณฑะ ต้องรวมในการประเมิน"])
save(Q, OUT)

# ---- แก้หลังตรวจอิสระ (ผู้ตรวจ 151–160) ----
def _R(k,f,old,new):
    v=Q[k][f]
    if isinstance(v,list):
        assert any(old in x for x in v),(k,f,old); Q[k][f]=[x.replace(old,new) for x in v]
    elif isinstance(v,dict):
        assert any(old in x for x in v.values()),(k,f,old); Q[k][f]={a:x.replace(old,new) for a,x in v.items()}
    else:
        assert old in v,(k,f,old); Q[k][f]=v.replace(old,new)
# 156: variant ซ้ำ summary ข้อเดียวกัน (ผ่าตัดเดิมเปลี่ยนทางน้ำเหลือง) → เปลี่ยนเป็นจุด relapse
_R('156','variants',"ชาย 33 ปีเคยทำ orchiopexy ซ้ายตอนเด็ก แล้วเป็นมะเร็งอัณฑะซ้าย → ทางน้ำเหลืองเปลี่ยน ต้องดูต่อม iliac และ inguinal ใน CT ด้วย",
   "ชาย 27 ปี NSGCT อัณฑะซ้ายระหว่าง surveillance → CT ดู left para-aortic ใต้ left renal vein ละเอียดที่สุด เพราะเป็นจุด relapse ที่พบบ่อย")
# 157: interp ห้ามเติมข้อมูลที่ stem ไม่ได้ให้
_R('157','interp',"ไอเป็นเลือด (ก้อนที่ปอด)","ไอเป็นเลือด (สงสัยกระจายไปปอด)")
save(Q, OUT)
