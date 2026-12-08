import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l29_common import mk, save
OUT='parts/fill/l29_r03.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 21, [9, 41],
 stem="An 8-month-old boy is brought in with 18 hours of inconsolable crying, bilious vomiting, and a tense, tender right inguinoscrotal mass that his parents could previously push back. He has a temperature of 38.8 °C and a heart rate of 180 beats per minute; the skin over the mass is erythematous and dusky, and the abdomen is distended. What is the most appropriate management?",
 opts=["Sedation and gentle manual reduction, followed by herniotomy within 48 hours",
       "Inguinal ultrasound before deciding on any intervention",
       "Elective herniotomy on the next available list within two weeks",
       "Reassurance and observation, as most resolve without surgery",
       "Fluid resuscitation, antibiotics, and emergency operative exploration"],
 interp='''ก้อนขาหนีบที่เคยดันกลับได้ ตอนนี้ตึงเจ็บ ผิวแดงคล้ำ ไข้ ชีพจรเร็ว อาเจียนน้ำดี ท้องอืด → incarcerated hernia ที่มี <b>strangulation</b> → ถามการจัดการ · หลัก: มี sign ขาดเลือด = <b>ห้าม taxis</b> ผ่าฉุกเฉิน''',
 why='''Incarcerated inguinal hernia ในเด็กพบมากที่สุดใน<b>ขวบปีแรก</b> · ถ้า<b>ยังไม่มี</b>สัญญาณขาดเลือด มาตรฐานคือให้ยาสงบแล้วทำ <b>taxis</b> ซึ่งสำเร็จเป็นส่วนใหญ่ (ราว 80% ขึ้นไป) แล้วผ่า herniotomy ใน 24–48 ชม. หลังบวมยุบ · แต่เมื่อมี <b>sign ของ strangulation</b> — ผิวเหนือก้อนแดงคล้ำหรือม่วง ก้อนตึงเจ็บมาก ไข้ ชีพจรเร็ว อาเจียนน้ำดี ท้องอืด ถ่ายเป็นเลือด peritonitis หรือ shock — <b>ห้ามดันกลับ</b> เพราะอาจดันลำไส้ที่เน่าหรือใกล้ทะลุกลับเข้าท้องโดยไม่มีใครเห็น หรือดันทั้งถุงเข้าไปทั้งที่ยังรัดอยู่ (reduction en masse) · ต้อง <b>resuscitate</b> (IV fluid, NG decompression, broad-spectrum ATB, แก้ electrolyte) แล้ว<b>ผ่าตัดฉุกเฉิน</b>ผ่านแผลขาหนีบ ตรวจ viability ของลำไส้ ตัดต่อถ้าเน่า ผูกตัดถุงที่ deep ring และดู<b>อัณฑะ</b>ซึ่งขาดเลือดได้จาก cord ถูกถุงกด · สไลด์หน้า 41 <b>Early recognition of urgent conditions and knowing the initial management – Incarcerated hernia</b>''',
 wrong={
  "A":'''Sedation + taxis แล้วผ่าใน 48 ชม. คือการจัดการ incarcerated hernia ที่<b>ยังไม่มี</b> sign ขาดเลือด — ผู้ป่วยในโจทย์มี sign ครบ ดันแล้วเสี่ยงลำไส้เน่ากลับเข้าท้อง · จะถูกถ้าทารก 4 เดือนมีก้อนขาหนีบดันไม่กลับมา 4 ชม. ร้องกวนแต่ไม่มีไข้ ผิวสีปกติ ไม่อาเจียน ท้องไม่อืด''',
  "B":'''US ขาหนีบช่วยเมื่อก้อนแยกไม่ได้ว่าเป็นอะไรและเด็กสบายดี — เมื่อ strangulation ชัดทางคลินิก การรอ US ทำให้ขาดเลือดนานขึ้นโดยไม่เปลี่ยนการตัดสินใจ · จะถูกถ้าเด็กชาย 2 ปีมีก้อนขาหนีบตึงดันไม่เข้า แต่ไม่เจ็บ กินได้ ไม่อาเจียน ท้องไม่อืด และแยกไม่ได้ระหว่าง hydrocele of the cord กับ hernia''',
  "C":'''Elective herniotomy ภายในราว 2 สัปดาห์คือแนวทางของ <b>reducible</b> hernia ในทารก (ไม่ emergency แต่ไม่รอนานเพราะกลัว incarceration) — ก้อนที่ดันไม่กลับและมี sign ขาดเลือดรอไม่ได้แม้แต่วันเดียว · จะถูกถ้าทารก 3 เดือนมีก้อนขาหนีบโผล่ตอนร้องและยุบเองตอนหลับ ตรวจดันกลับได้ง่าย ไม่มีอาการอื่น''',
  "D":'''Reassurance และเฝ้าดูใช้กับภาวะที่หายเองได้ เช่น umbilical hernia หรือ congenital hydrocele — inguinal hernia <b>ไม่หายเอง</b> และก้อนที่รัดลำไส้จนขาดเลือดจะเน่าทะลุได้ในไม่กี่ชั่วโมง · จะถูกถ้าทารก 6 เดือนมีสะดือจุ่นนุ่ม โป่งตอนร้อง ดันกลับได้ง่าย fascial defect ราว 1 cm ไม่มีอาการอื่น'''},
 trap='''จำสูตร 'incarcerated → sedation + taxis' แล้วใช้กับทุกก้อนที่ดันไม่เข้า — ต้องไล่ sign strangulation ก่อน: ผิวแดงคล้ำ ไข้ ชีพจรเร็ว อาเจียนน้ำดี ท้องอืด มีอย่างใดอย่างหนึ่ง = ห้าม taxis ผ่าทันที''',
 summary=['Incarcerated hernia + sign strangulation (ผิวแดงคล้ำ ไข้ tachycardia อาเจียนน้ำดี ท้องอืด peritonitis) → resuscitate + ผ่าตัดฉุกเฉิน <b>ห้าม taxis</b>',
          'ไม่มี sign ขาดเลือด → sedation + taxis (สำเร็จเป็นส่วนใหญ่ ราว 80% ขึ้นไป) → herniotomy ใน 24–48 ชม. หลังบวมยุบ',
          'Resuscitation ก่อนผ่า: IV fluid · NG decompression · broad-spectrum ATB · แก้ electrolyte',
          'ผ่าตัด: inguinal approach ตรวจ viability ลำไส้ ± resection · high ligation ถุง · ดูอัณฑะ (cord ถูกกด → testicular infarction) · เด็กหญิงดูรังไข่',
          'อันตรายของการดันก้อนที่ขาดเลือด: ดันลำไส้เน่ากลับท้อง · reduction en masse',
          'ความเสี่ยง incarceration สูงสุดในขวบปีแรกและทารกเกิดก่อนกำหนด → reducible hernia จึงผ่าเร็ว ~2–4 สัปดาห์',
          'Take-home: Early recognition of urgent conditions and knowing the initial management – Incarcerated hernia'],
 opinion='''เห็นด้วยกับคำตอบ E ความมั่นใจสูง — อาการทั้งหมดคือ strangulated hernia ร่วม bowel obstruction ซึ่งตำราห้าม taxis · สไลด์หน้า 9 ให้เพียง Complications: Incarceration, Strangulation และหน้า 41 เน้น initial management โดยไม่ได้เขียนข้อห้ามของ taxis คำตอบจึงอาศัย Holcomb 2020 และ Sabiston 2022 ซึ่งไปทางเดียวกับลายมือไฟล์ 78 หน้า 9 "กลัว complication"''',
 mnemonic='''<b>'ผิวคล้ำ ไข้ อาเจียนเขียว = ห้ามดัน ต้องผ่า'</b>''',
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; Sabiston Textbook of Surgery 21st ed. (2022) — Pediatric surgery",
 variants=['เด็กหญิง 2 เดือนมีก้อนแข็งเล็กในแคมใหญ่ดันไม่กลับ ไม่เจ็บ กินได้ → รังไข่ติดอยู่ในถุง hernia ผ่าตัดเร็วภายในไม่กี่วัน ไม่รอคิว elective เพราะรังไข่บิดขาดเลือดได้',
           'ทารก incarcerated hernia ที่ taxis สำเร็จได้ 6 ชม. ต่อมาถ่ายเป็นเลือด ท้องอืด กดเจ็บทั่วท้อง → สงสัยดันลำไส้ขาดเลือดกลับเข้าไป ต้องผ่าตัดสำรวจช่องท้องด่วน',
           'ทารก incarcerated hernia ไม่มี sign ขาดเลือด แต่ taxis หลัง sedation ไม่สำเร็จ → ผ่าตัดเร่งด่วนในครั้งนั้น ไม่ดันซ้ำหลายรอบ',
           'ผ่า strangulated hernia แล้วพบอัณฑะสีคล้ำแต่ยังไม่เน่าชัด → ส่วนใหญ่เก็บอัณฑะไว้ แล้วนัดตรวจขนาดอัณฑะระยะยาว']
)

mk(Q, 22, [12],
 stem="A 7-month-old boy has a painless, transilluminating scrotal swelling. Where does the fluid accumulate?",
 opts=["Between the dartos muscle and the external spermatic fascia",
       "Between the parietal and visceral tunica vaginalis",
       "Beneath the tunica albuginea within the testis",
       "Within dilated veins of the pampiniform plexus",
       "Within a dilated efferent duct of the epididymal head"],
 interp='''ทารกชายมีถุงอัณฑะบวม ไม่เจ็บ ส่องไฟผ่าน = hydrocele → ถามว่าน้ำอยู่ในชั้นไหนของถุงอัณฑะ ต้องรู้นิยามและ embryology ว่า tunica vaginalis มาจาก processus vaginalis''',
 why='''Hydrocele นิยามว่าเป็น<b>น้ำ (serous fluid) ที่ขังระหว่าง parietal กับ visceral layer ของ tunica vaginalis</b> · tunica vaginalis คือปลายล่างของ <b>processus vaginalis</b> (peritoneum ที่ยื่นตามอัณฑะลงมา) ที่เหลือหลังส่วนบนปิด ซึ่งบุด้วย mesothelium เหมือนเยื่อบุช่องท้อง · visceral layer แนบกับ tunica albuginea ห่อหุ้มอัณฑะทุกด้าน<b>ยกเว้นด้านหลัง</b>ที่ epididymis และหลอดเลือดเข้า น้ำจึงล้อมอัณฑะด้านหน้าและข้าง ทำให้ถุงที่ตึงคลำอัณฑะแยกไม่ได้ และน้ำใสทำให้ <b>transillumination +</b> · ชั้นถุงอัณฑะจากนอกเข้าใน: skin → dartos → external spermatic fascia → cremasteric fascia → internal spermatic fascia → <b>parietal tunica vaginalis → [น้ำ] → visceral tunica vaginalis</b> → tunica albuginea · ทารกเป็น congenital จาก processus vaginalis ส่วนวัยรุ่นอาจเป็น secondary ต่อ tumor, torsion, epididymitis, trauma · สไลด์หน้า 12 <b>Definition: Fluid collection in the tunica vaginalis</b>''',
 wrong={
  "A":'''น้ำในชั้นผนังถุงอัณฑะ (ใต้ผิวหนังและ dartos) คือ scrotal wall edema — ผิวหนาตึง บวมทั้งถุง แต่คลำอัณฑะได้ปกติ ไม่ได้อยู่ในช่อง tunica vaginalis · จะถูกถ้าเด็กชาย 6 ปีมีถุงอัณฑะทั้งสองข้างบวมแดงเฉียบพลัน เจ็บเล็กน้อย ผิวหนา อัณฑะและ epididymis คลำได้ปกติ (acute idiopathic scrotal edema)''',
  "C":'''น้ำใต้ tunica albuginea อยู่ในเนื้ออัณฑะ เช่น intratesticular cyst ซึ่งอัณฑะเองโตหรือเห็นถุงน้ำใน parenchyma บน US ไม่ใช่น้ำล้อมรอบอัณฑะ · จะถูกถ้าเด็กชาย 10 ปีคลำอัณฑะได้ขนาดปกติ ไม่มีก้อนนอกอัณฑะ แต่ US พบ simple cyst ขนาดเล็กอยู่ในเนื้ออัณฑะ ผนังบาง ไม่มี solid part''',
  "D":'''หลอดเลือดดำ pampiniform ขยายคือ varicocele — คลำเหมือนถุงหนอนเหนืออัณฑะ ใหญ่ขึ้นตอนยืนหรือเบ่ง ยุบตอนนอน ไม่ส่องไฟ และพบในวัยรุ่น ไม่ใช่ทารก · จะถูกถ้าเด็กชาย 14 ปีมีก้อนนุ่มเหมือนถุงหนอนเหนืออัณฑะซ้าย ชัดขึ้นเมื่อยืนเบ่ง หายไปเมื่อนอนราบ''',
  "E":'''ท่อ efferent ductules ที่หัว epididymis ขยายเป็นถุงคือ spermatocele/ epididymal cyst — เป็นก้อนกลมเล็ก<b>แยก</b>จากอัณฑะ อยู่เหนือหรือหลังอัณฑะ ไม่ได้ล้อมอัณฑะ · จะถูกถ้าวัยรุ่น 16 ปีคลำได้ก้อนกลม 1 cm ส่องไฟผ่านที่หัว epididymis แยกจากอัณฑะที่คลำได้ปกติ'''},
 trap='''จำว่า 'hydrocele = น้ำในถุงอัณฑะ' กว้าง ๆ จนเลือกชั้นผนังถุง หรือสับสนกับ spermatocele ที่ส่องไฟผ่านเหมือนกัน — น้ำ hydrocele <b>ล้อม</b>อัณฑะในช่องที่มาจาก peritoneum ส่วน spermatocele เป็นก้อนแยกที่หัว epididymis''',
 summary=['Hydrocele = น้ำระหว่าง <b>parietal กับ visceral tunica vaginalis</b> (ช่องที่เหลือจาก processus vaginalis)',
          'Tunica vaginalis มาจาก peritoneum ที่ยื่นตามอัณฑะลงถุง → บุด้วย mesothelium เหมือนช่องท้อง',
          'Visceral layer หุ้มอัณฑะทุกด้านยกเว้นด้านหลัง → น้ำล้อมด้านหน้าและข้าง ถุงตึงคลำอัณฑะแยกไม่ได้',
          'ชั้นถุงอัณฑะ: skin → dartos → external spermatic → cremasteric → internal spermatic → tunica vaginalis → tunica albuginea',
          'แยกตามตำแหน่ง: vaginal hydrocele (รอบอัณฑะ) vs hydrocele of the spermatic cord (processus ส่วนกลางค้าง)',
          'เด็ก = congenital จาก processus vaginalis · วัยรุ่น/ผู้ใหญ่ = ไม่สมดุลการสร้าง–ดูดซึม หรือ secondary ต่อ tumor, torsion, epididymitis, trauma',
          'อาการ: painless scrotal swelling · transillumination + · get above ได้ · cystic'],
 opinion='''เห็นด้วยกับคำตอบ B ความมั่นใจสูง — เป็นนิยามตรงตัวในสไลด์หน้า 12 และตรงกับตำรา (Holcomb 2020, Campbell-Walsh-Wein 2025) ว่าน้ำอยู่ระหว่างสองชั้นของ tunica vaginalis · ลายมือไฟล์ 79 หน้า 12 "มาด้วย scortal swelling" (สะกดผิดในต้นฉบับ) เป็นอาการนำ ไม่ขัดกับนิยาม · ไม่มีจุดที่สไลด์ขัด guideline ในประเด็นนี้''',
 mnemonic='''<b>'Hydrocele = น้ำในซอง Vaginalis (ระหว่าง 2 ชั้น)'</b>''',
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; Campbell-Walsh-Wein Urology 13th ed. (2025) — Abnormalities of the testes and scrotum; EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele",
 variants=['วัยรุ่น 17 ปีมี hydrocele เกิดใหม่ภายในไม่กี่สัปดาห์ ถุงตึงจนคลำอัณฑะไม่ได้ → US อัณฑะเพื่อหา tumor หรือ torsion ที่ซ่อนอยู่ (reactive hydrocele)',
           'เด็กชาย 8 ปีหลังผ่าตัด varicocele แบบผูกหลอดเลือดดำ มีถุงอัณฑะบวมส่องไฟผ่าน → hydrocele จาก lymphatic ถูกผูก',
           'ทารกชายมีถุงอัณฑะสองข้างบวมส่องไฟผ่านตั้งแต่แรกเกิด ขนาดคงที่ → congenital non-communicating hydrocele เฝ้าดู',
           'เด็กชายมี hydrocele และต้องผ่าตัด → ผ่านแผลขาหนีบ ผูกตัด processus vaginalis ไม่ใช้วิธีเจาะดูดหรือฉีดสารให้ผนังติด']
)

mk(Q, 23, [12],
 stem="A 2-year-old boy has had a painless swelling in the right groin for 3 months. Examination shows a 2-cm smooth, oval, nontender cystic mass above the scrotum that moves downward when the testis is gently pulled. The right testis is palpable separately below it, the examiner can get above the mass, it transilluminates, and its size does not change with crying. What is the most likely diagnosis?",
 opts=["Hydrocele of the spermatic cord",
       "Non-communicating vaginal hydrocele",
       "Incarcerated indirect inguinal hernia",
       "Reactive inguinal lymph node enlargement",
       "Paratesticular rhabdomyosarcoma of the cord"],
 interp='''ก้อน cystic ไม่เจ็บ เหนือถุงอัณฑะ เลื่อนตามเมื่อดึงอัณฑะ อัณฑะคลำแยกได้ข้างล่าง get above ได้ ส่องไฟผ่าน ขนาดไม่เปลี่ยน → ถามวินิจฉัย ต้องใช้การแบ่ง hydrocele <b>ตามตำแหน่ง</b>''',
 why='''Hydrocele of the spermatic cord เกิดเมื่อ processus vaginalis ปิด<b>ไม่ต่อเนื่อง</b>: ส่วนล่างรอบอัณฑะปิดแยกเป็น tunica vaginalis แต่<b>ส่วนกลางยังค้างเป็นถุง</b>มีน้ำขังอยู่บนแนว cord · ถ้าปลายบนปิดด้วยเรียก encysted (ขนาดคงที่) ถ้าปลายบนยังต่อช่องท้องเรียก funicular (ขนาดเปลี่ยนได้) · ลักษณะที่ใช้วินิจฉัย: ก้อนกลมรี cystic ในขาหนีบหรือเหนือถุงอัณฑะ · <b>คลำอัณฑะแยกได้ข้างล่าง</b> (ต่างจาก vaginal hydrocele ที่น้ำล้อมอัณฑะ) · <b>get above ได้</b> · ส่องไฟผ่าน · ดึงอัณฑะลงแล้วก้อนเลื่อนตามเพราะติดอยู่กับ cord · การจัดการเหมือน hydrocele ทั่วไป: ก้อนเล็กไม่มีอาการเฝ้าดูได้ ถ้าคงอยู่เกิน 1–2 ปี โตขึ้น หรือแยก hernia ไม่ได้ → ผ่าผ่านแผลขาหนีบ ตัดถุงและผูก processus ที่ deep ring · ในเด็กหญิงภาวะเดียวกันเป็นถุงน้ำตามแนว round ligament ในช่องขาหนีบ · สไลด์หน้า 12 แบ่ง <b>Based on Locations – Vaginal hydrocele – Hydrocele of the spermatic cord</b>''',
 wrong={
  "B":'''Vaginal hydrocele น้ำอยู่ใน tunica vaginalis <b>รอบอัณฑะ</b> ก้อนอยู่ในถุงอัณฑะและมักคลำอัณฑะแยกจากถุงน้ำไม่ได้ ไม่ได้อยู่เหนืออัณฑะบน cord · จะถูกถ้าทารก 5 เดือนมีถุงอัณฑะขวาโตขนาดเท่าเดิมทั้งวัน ส่องไฟผ่าน get above ได้ คลำอัณฑะแยกจากถุงน้ำไม่ได้''',
  "C":'''Incarcerated hernia ก้อนต่อขึ้นไปถึง internal ring จึง <b>get above ไม่ได้</b> ตึงเจ็บ เด็กร้องกวนหรืออาเจียน และส่องไฟมักไม่ผ่าน — ผู้ป่วยในโจทย์ไม่เจ็บ get above ได้ เป็นมา 3 เดือน · จะถูกถ้าทารก 5 เดือนมีก้อนขาหนีบลงถุงอัณฑะดันไม่กลับมา 3 ชม. ร้องกวน ขอบบนต่อเข้าช่องขาหนีบ''',
  "D":'''ต่อมน้ำเหลืองขาหนีบอยู่ใต้หรือขนาน inguinal ligament ใน femoral triangle เป็นก้อน solid ไม่ส่องไฟ ไม่เลื่อนตามเมื่อดึงอัณฑะ และมักมีแผลติดเชื้อที่ขาหรือฝีเย็บ · จะถูกถ้าเด็ก 3 ปีมีแผลติดเชื้อที่เท้าขวาแล้วคลำได้ก้อนเล็กเจ็บเล็กน้อยหลายก้อนใต้ inguinal ligament''',
  "E":'''Paratesticular rhabdomyosarcoma เป็นก้อน <b>solid</b> แข็ง โตเร็ว ไม่ส่องไฟ เกิดจาก cord หรือ epididymis พบในเด็กเล็กและวัยรุ่น ต้องผ่าแบบ radical inguinal orchiectomy · จะถูกถ้าเด็ก 4 ปีมีก้อนแข็งไม่เจ็บเหนืออัณฑะโตเร็วในไม่กี่สัปดาห์ ส่องไฟไม่ผ่าน US เป็น solid vascular mass แยกจากอัณฑะ'''},
 trap='''เห็นก้อนขาหนีบที่เด็กเล็กแล้วคิดถึง incarcerated hernia ทันที หรือเห็นคำว่า cystic ส่องไฟผ่านแล้วตอบ vaginal hydrocele — ให้ถามสามข้อ: get above ได้ไหม · อัณฑะคลำแยกได้ไหม · ก้อนอยู่บน cord หรือรอบอัณฑะ''',
 summary=['Hydrocele of the spermatic cord = processus vaginalis <b>ส่วนกลางค้าง</b> ปลายล่างปิดแยกจาก tunica vaginalis',
          'Encysted (ปลายบนปิด ขนาดคงที่) vs funicular (ปลายบนยังต่อช่องท้อง)',
          'PE: ก้อนกลมรีบน cord · อัณฑะคลำแยกได้ข้างล่าง · get above ได้ · ส่องไฟผ่าน · ดึงอัณฑะแล้วก้อนเลื่อนตาม',
          'Vaginal hydrocele: น้ำล้อมอัณฑะ คลำอัณฑะแยกไม่ได้',
          'ก้อน solid โตเร็ว ไม่ส่องไฟ บน cord → คิดถึง paratesticular rhabdomyosarcoma',
          'Management เหมือน hydrocele: เฝ้าดู → ผ่าผ่านขาหนีบถ้าคงอยู่เกิน 1–2 ปี โตขึ้น หรือแยก hernia ไม่ได้',
          'เด็กหญิง: ถุงน้ำแบบเดียวกันตามแนว round ligament ในช่องขาหนีบ'],
 opinion='''เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ก้อน cystic บน cord ที่คลำอัณฑะแยกได้และ get above ได้ เป็นภาพคลาสสิกของ hydrocele of the spermatic cord ตามสไลด์หน้า 12 และ Holcomb 2020 · ลายมือไฟล์ 78 หน้า 12 อธิบายกลไกว่า "จาก. ^ middle patent processus." ตรงกับตำรา · คำบนลายมือที่เขียน "spermatid cord" เป็นการสะกดผิดของ spermatic cord · ไม่มีจุดที่ขัด guideline''',
 mnemonic='''<b>'ก้อนอยู่บนสาย อัณฑะแยกได้ = Cord hydrocele'</b>''',
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele",
 variants=['เด็กชาย 18 เดือนมีก้อน cystic บน cord ที่ตอนเช้าเล็ก ตอนเย็นใหญ่ขึ้น → funicular hydrocele ปลายบนยังต่อช่องท้อง จัดการแบบ communicating',
           'เด็กชาย 3 ปีมีก้อน cystic บน cord ขนาดเท่าเดิมมา 1 ปีครึ่ง ไม่มีอาการ → ผ่าผ่านขาหนีบ ตัดถุงและผูก processus ที่ deep ring',
           'เด็กหญิง 4 ปีมีก้อนนุ่มส่องไฟผ่านในขาหนีบ ขนาดคงที่ ไม่เจ็บ → ถุงน้ำใน processus vaginalis ตามแนว round ligament',
           'เด็กชาย 2 ปีก้อนเหนืออัณฑะดูเหมือน cystic แต่ส่องไฟไม่ผ่านและแข็งขึ้นเร็ว → US ทันที ไม่เฝ้าดูแบบ hydrocele']
)

mk(Q, 24, [12, 13],
 stem="A 10-month-old boy is brought because his right hemiscrotum is almost flat each morning but becomes a tense, round swelling by evening, especially after active play. He has never vomited or seemed distressed by it. Afternoon examination shows a nontender cystic scrotal swelling that transilluminates; the examiner can get above it, and sustained gentle pressure shrinks it only slowly, without a gurgle. What is the most likely diagnosis?",
 opts=["Non-communicating hydrocele",
       "Encysted hydrocele of the cord",
       "Communicating hydrocele",
       "Reducible indirect inguinal hernia",
       "Varicocele of the pampiniform plexus"],
 interp='''ถุงน้ำที่เช้าแฟบ เย็นโตตึง ส่องไฟผ่าน get above ได้ บีบค่อย ๆ ยุบโดยไม่มีเสียงลำไส้ → ถามวินิจฉัย ต้องใช้การแบ่ง hydrocele <b>ตามการเชื่อมกับช่องท้อง</b> ซึ่งบอกจากขนาดที่เปลี่ยนในวัน''',
 why='''Communicating hydrocele คือ <b>processus vaginalis ยังเปิดตลอดแนว แต่รูเล็ก</b> ให้น้ำในช่องท้องไหลผ่านได้แต่ลำไส้ผ่านไม่ได้ · ขนาดจึง<b>เปลี่ยนในวัน</b>: นอนราบทั้งคืนน้ำไหลกลับช่องท้อง เช้าแฟบ · ลุกนั่ง เล่น ร้อง ความดันในท้องและแรงโน้มถ่วงดันน้ำลงถุง เย็นโตตึง · บีบค่อย ๆ ยุบช้า ๆ ไม่มี gurgle ต่างจาก hernia ที่โผล่ทันทีตอนร้อง ดันกลับเร็ว และ get above ไม่ได้ · การแยกชนิดนี้สำคัญเพราะ<b>บอก management</b>: non-communicating ไม่มีทางต่อ น้ำค่อย ๆ ถูกดูดซึม ส่วน communicating ยังมีทางเปิดที่อาจขยายเป็น hernia จึงเฝ้าดูได้เมื่อเล็กและอายุน้อย แต่ถ้าคงอยู่เกิน 1–2 ปี น้ำเข้าออกมาก หรือแยก hernia ไม่ได้ → ผ่าแบบเดียวกับ herniotomy คือผูกตัด processus ผ่านแผลขาหนีบ (ไม่เจาะดูดหรือฉีด sclerosant) · สไลด์หน้า 13 ภาพ <b>ถุงน้ำอัณฑะ เชื่อมต่อกับช่องท้อง – Communicating hydrocele</b> ลายมือไฟล์ 79 <b>"ไม่ใหญ่มาก (ไส้ผ่านไม่ได้)"</b>''',
 wrong={
  "A":'''Non-communicating hydrocele ส่วนบนของ processus ปิดแล้ว น้ำขังรอบอัณฑะโดยไม่มีทางไหลกลับ ขนาดจึง<b>คงที่</b>ทั้งวันและบีบไม่ยุบ — ไม่อธิบายถุงที่เช้าแฟบเย็นโต · จะถูกถ้าทารก 3 เดือนมีถุงอัณฑะบวมขนาดเท่าเดิมทั้งตอนตื่นและตอนหลับ บีบไม่ยุบ ส่องไฟผ่าน get above ได้''',
  "B":'''Encysted hydrocele of the cord เป็นถุงน้ำแยกกลาง cord ปลายบนและล่างปิด อยู่<b>เหนือ</b>อัณฑะที่คลำแยกได้ และขนาดคงที่ — ไม่ได้ล้อมอัณฑะในถุงและไม่เปลี่ยนในวัน · จะถูกถ้าเด็ก 2 ปีมีก้อนกลมรี cystic บน cord เหนือถุงอัณฑะ อัณฑะคลำแยกได้ข้างล่าง ขนาดไม่เปลี่ยนเลยมาหลายเดือน''',
  "D":'''Reducible hernia มีลำไส้ลงมาทางรูที่กว้าง ก้อน<b>โผล่ทันที</b>ตอนร้องหรือเบ่ง ดันกลับได้เร็วมักมี gurgle และ get above ไม่ได้เพราะต่อขึ้นไปถึง internal ring · จะถูกถ้าทารก 3 เดือนมีก้อนขาหนีบลงถุงอัณฑะโผล่ทุกครั้งที่ร้อง ยุบเองตอนหลับ ขอบบนต่อเข้าช่องขาหนีบ ดันกลับเร็วมีเสียงลำไส้''',
  "E":'''Varicocele คือหลอดเลือดดำ pampiniform ขยาย คลำเหมือนถุงหนอน ใหญ่ขึ้นตอนยืนหรือเบ่ง ส่องไฟไม่ผ่าน พบในวัยรุ่นและมักเป็นข้างซ้าย ไม่ใช่ทารก 10 เดือน · จะถูกถ้าเด็กชาย 14 ปีคลำได้ก้อนนุ่มเหมือนถุงหนอนเหนืออัณฑะซ้าย ชัดตอนยืนเบ่ง ยุบเมื่อนอนราบ'''},
 trap='''เห็น 'ใหญ่ขึ้นตอนเล่นหรือร้อง ยุบได้' แล้วตอบ reducible hernia — ตัวแยกคือของที่ผ่านรู: น้ำ = โตช้า ๆ ทั้งวัน ยุบช้า get above ได้ ส่องไฟผ่าน · ลำไส้ = โผล่ทันที ยุบเร็วมี gurgle get above ไม่ได้''',
 summary=['Communicating hydrocele = processus vaginalis เปิดแต่<b>รูเล็ก</b> น้ำผ่านได้ ลำไส้ผ่านไม่ได้',
          'ประวัติเด่น: <b>เช้าเล็ก เย็นใหญ่</b> · โตหลังเล่นหรือร้อง · บีบค่อย ๆ ยุบ ไม่มี gurgle',
          'Non-communicating: processus ส่วนบนปิดแล้ว ขนาดคงที่ บีบไม่ยุบ',
          'Hernia: โผล่ทันที ยุบเร็ว gurgle · get above ไม่ได้',
          'การแบ่งตามการเชื่อม "ไว้บอก management": communicating อาจขยายเป็น hernia ส่วน non-communicating มักถูกดูดซึมหาย',
          'ผ่าตัดในเด็ก = ผูกตัด processus vaginalis ผ่านแผลขาหนีบ (แบบ herniotomy) ไม่เจาะดูด ไม่ฉีดสาร sclerosant',
          'ผ่าเมื่อคงอยู่เกิน 1–2 ปี · น้ำเข้าออกมาก · แยก hernia ไม่ได้'],
 opinion='''เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ขนาดที่เปลี่ยนตามเวลาและท่าทางโดยไม่มีลำไส้ลงมา คือ communicating hydrocele ตามภาพสไลด์หน้า 13 และลายมือไฟล์ 78 หน้า 13 "ใหญ่ไม่พอให้ IIH เกิด" · ตรงกับ EAU/ESPU Paediatric Urology 2025 ที่ให้เฝ้าดูในช่วง 12–24 เดือนแรกถ้าไม่สงสัย hernia · ลายมือไฟล์ 79 หน้า 12 "ไว้บอก management" สรุปเหตุผลที่ต้องแยกชนิดได้ดี ไม่มีจุดขัด guideline''',
 mnemonic='''<b>'เช้าแฟบ เย็นโต = Communicating (น้ำผ่าน ไส้ไม่ผ่าน)'</b>''',
 guide="EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles",
 variants=['ทารก 6 เดือนถุงอัณฑะเช้าแฟบเย็นโต วันหนึ่งมีก้อนนุ่มโผล่ที่ขาหนีบตอนร้องแล้วดันกลับเสียงลำไส้ → ทางเปิดกว้างจนเป็น hernia แล้ว นัด herniotomy เร็ว',
           'เด็กชาย 3 ปีถุงอัณฑะยังเช้าแฟบเย็นโต → communicating hydrocele ที่คงอยู่เกิน 2 ปี ผ่าผูกตัด processus vaginalis ผ่านแผลขาหนีบ',
           'เด็กชาย 2 ปีหลังใส่ VP shunt ถุงอัณฑะขวาโตขึ้นเรื่อย ๆ ส่องไฟผ่าน → CSF ไหลลงทาง processus ที่เปิด ผ่าผูกตัด processus ผ่านแผลขาหนีบ',
           'ผ่า communicating hydrocele ในเด็กเล็กด้วยการเจาะดูดน้ำออก → น้ำกลับมาเพราะทางเปิดยังอยู่ จึงไม่ใช้วิธีนี้']
)

mk(Q, 25, [13, 15],
 stem="A 14-month-old boy is evaluated for a right scrotal swelling that enlarges during the day and shrinks overnight. His twin brother underwent repair of a right indirect inguinal hernia at 3 months of age. The parents ask why the two conditions are considered closely related. What shared mechanism links them?",
 opts=["Weakness of the transversalis fascia medial to the inferior epigastric vessels",
       "Fluid secretion by the tunica vaginalis exceeding its absorption",
       "Abnormal attachment of the gubernaculum outside the scrotum",
       "A patent processus vaginalis whose width determines the contents",
       "Lymphatic obstruction along the spermatic cord"],
 interp='''แฝดคนหนึ่งเป็นถุงน้ำที่ขนาดเปลี่ยนในวัน (communicating hydrocele) อีกคนเป็น indirect inguinal hernia → ถามกลไกร่วม ต้องใช้หลักว่าทั้งคู่เกิดจาก processus vaginalis ที่ไม่ปิด''',
 why='''Processus vaginalis คือ peritoneum ที่ยื่นผ่าน deep ring ตามอัณฑะลงถุงอัณฑะ ปกติปิดเป็นแถบพังผืดช่วงปลายการตั้งครรภ์ถึงขวบปีแรก เหลือเพียงปลายล่างเป็น tunica vaginalis · ถ้าไม่ปิด (<b>patent processus vaginalis, PPV</b>) สิ่งที่ลงมาขึ้นกับ<b>ขนาดรู</b>: รูเล็ก → น้ำในท้องลงได้อย่างเดียว = <b>communicating hydrocele</b> · รูกว้าง → ลำไส้ omentum หรือรังไข่ลงได้ = <b>indirect inguinal hernia</b> · ส่วนกลางค้าง = hydrocele of the cord · ทั้งหมดจึงเป็น<b>สเปกตรัมเดียวกัน</b> · ผลทางคลินิก: (1) ผ่าตัดเหมือนกันคือผูกตัด PPV ที่ระดับ deep ring (herniotomy) ไม่ซ่อม posterior wall (2) communicating hydrocele ที่น้ำเข้าออกมากหรือแยกไม่ได้ ถือเป็น potential hernia ผ่าเร็ว (3) ปัจจัยเสี่ยงร่วมกัน: ทารกเกิดก่อนกำหนด เพศชาย ประวัติครอบครัวหรือแฝด · สไลด์หน้า 13 ลายมือไฟล์ 78 <b>"ใหญ่ไม่พอให้ IIH เกิด"</b>''',
 wrong={
  "A":'''Transversalis fascia อ่อนแอใน Hesselbach triangle medial ต่อ inferior epigastric vessels คือกลไกของ <b>direct</b> hernia ซึ่งเป็น acquired ในผู้ใหญ่และแทบไม่พบในเด็ก · จะถูกถ้าชายพี่น้อง 2 คนอายุ 65 และ 68 ปี ทำงานยกของหนัก ต่างมีก้อนกลมขาหนีบ medial ต่อ IEV ไม่ลงถุงอัณฑะ''',
  "B":'''การสร้างน้ำมากกว่าการดูดซึมของ tunica vaginalis คือกลไกของ hydrocele ในผู้ใหญ่และ reactive hydrocele — ไม่อธิบาย hernia และไม่อธิบายถุงที่ขนาดเปลี่ยนในวัน · จะถูกถ้าชาย 55 ปีมี hydrocele ทั้งสองข้างค่อย ๆ โตตอนผู้ใหญ่ ขนาดคงที่ processus ปิดสนิท และ US อัณฑะปกติ''',
  "C":'''Gubernaculum เกาะผิดที่นอกถุงอัณฑะทำให้อัณฑะไปอยู่นอกแนวลงปกติ = <b>ectopic testis</b> ไม่ใช่กลไกของ hydrocele หรือ hernia · จะถูกถ้าเด็กชาย 1 ปีมีอัณฑะข้างหนึ่งคลำได้ที่ perineum และอีกข้างที่ superficial inguinal pouch ถุงอัณฑะว่างทั้งสองข้าง''',
  "E":'''Lymphatic อุดตันตามแนว cord ทำให้ hydrocele แบบ secondary เช่น filariasis หรือหลังผ่าตัด varicocele ที่ผูก lymphatic ไปด้วย ไม่ทำให้เกิด hernia · จะถูกถ้าชายจากพื้นที่ระบาดพยาธิฟิลาเรียมี hydrocele ใหญ่ร่วมกับ lymphedema ของถุงอัณฑะและขา'''},
 trap='''คิดว่า hydrocele คือ 'น้ำ' และ hernia คือ 'ผนังอ่อน' จึงเป็นคนละโรค — ในเด็กทั้งสองมาจากรูเดียวกันคือ PPV ต่างกันแค่ขนาดรู จำภาพ 4 ช่อง: ปิด → ปิดบน → รูเล็ก (น้ำ) → รูใหญ่ (ไส้)''',
 summary=['Communicating hydrocele กับ indirect inguinal hernia = <b>สเปกตรัมเดียวกันของ PPV</b> ต่างที่ขนาดรู',
          'รูเล็ก → น้ำอย่างเดียว · รูกว้าง → ลำไส้ omentum รังไข่ · ส่วนกลางค้าง → hydrocele of the cord · ส่วนบนปิด → non-communicating',
          'Processus vaginalis ปกติปิดช่วงปลายการตั้งครรภ์ถึงขวบปีแรก เหลือปลายล่างเป็น tunica vaginalis',
          'ผ่าตัดเหมือนกัน: high ligation ของ PPV ที่ deep ring ไม่ซ่อม posterior wall ไม่ใช้ mesh',
          'Communicating hydrocele ที่น้ำเข้าออกมาก = potential hernia → ผ่าเร็ว',
          'ปัจจัยเสี่ยงร่วม: preterm · เพศชาย · ประวัติครอบครัวหรือแฝด',
          'Direct hernia (Hesselbach, acquired) เป็นกลไกของผู้ใหญ่ ไม่ใช่เด็ก'],
 opinion='''เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ภาพ 4 ช่องในสไลด์หน้า 13 แสดงลำดับปกติ → non-communicating → communicating → inguinal hernia ตามขนาดทางเปิด และลายมือไฟล์ 78 หน้า 15 เขียนตรงประเด็นว่า "(pathophysio มันเหมือนกัน)" · ตรงกับ Holcomb 2020 และ EAU/ESPU 2025 · ลายมือไฟล์ 79 หน้า 15 "บางทีแยกกับ communicating hydrocele ไม่ได้" ก็สะท้อนว่าทางคลินิกสองภาวะนี้ซ้อนกันได้ ไม่มีจุดขัด guideline''',
 mnemonic='''<b>'รูเดียว ต่างขนาด: เล็ก = น้ำ · ใหญ่ = ไส้'</b>''',
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele",
 variants=['เด็กหญิง 2 ปีมีก้อนนุ่มที่แคมใหญ่ขวาโผล่ตอนร้อง → indirect hernia ผ่าน processus vaginalis ที่เปิดตามแนว round ligament ผูกตัดถุงแบบเดียวกับเด็กชาย',
           'ทารกที่ทำ peritoneal dialysis แล้วถุงอัณฑะโตขึ้นเรื่อย ๆ → น้ำยาล้างไตไหลลงทาง PPV ปิด processus ก่อนกลับมาล้างต่อ',
           'แฝดชายของทารกที่เพิ่งผ่า hernia ตรวจขาหนีบปกติ ไม่มีก้อน → ไม่ผ่าป้องกัน แต่สอนพ่อแม่สังเกตก้อนตอนร้อง เพราะความเสี่ยงสูงกว่าเด็กทั่วไป',
           'ทารกเกิดก่อนกำหนด 30 สัปดาห์มี hernia ข้างขวา → มีโอกาส PPV และ hernia ข้างซ้ายสูงกว่าทารกครบกำหนด']
)

mk(Q, 26, [13, 15],
 stem="A 4-month-old boy has had a smooth swelling of the left hemiscrotum since birth. His mother notes that it stays the same size day and night and does not enlarge with crying. It is nontender, transilluminates, cannot be reduced by gentle compression, and the examiner can get above it. Which anatomical state best explains these findings?",
 opts=["A widely patent processus vaginalis admitting loops of bowel",
       "A narrow patent processus admitting only peritoneal fluid",
       "A patent mid-cord segment sealed at both ends",
       "A sealed proximal processus with fluid around the testis",
       "Reactive fluid secretion from an underlying testicular tumor"],
 interp='''ถุงน้ำรอบอัณฑะขนาดคงที่ทั้งวัน ไม่โตตอนร้อง บีบไม่ยุบ ส่องไฟผ่าน get above ได้ → non-communicating hydrocele → ถามสภาพกายวิภาคที่อธิบายได้ และนำไปสู่การจัดการ''',
 why='''Non-communicating hydrocele เกิดเมื่อ<b>ส่วนบนของ processus vaginalis ปิด (obliterate) แล้ว</b> แต่ยังมีน้ำค้างอยู่ใน tunica vaginalis รอบอัณฑะ ซึ่งมักเป็นน้ำที่ลงมาก่อนทางเชื่อมปิด · เพราะไม่มีทางต่อกับช่องท้อง ขนาดจึง<b>คงที่</b> ไม่เปลี่ยนตามเวลา ท่าทาง หรือการร้อง และบีบไม่ยุบ · ผลต่อ management: ไม่มีทางเปิดให้ลำไส้ลงมา จึง<b>ไม่กลายเป็น hernia</b> และ tunica ค่อย ๆ ดูดซึมน้ำ → ทารกส่วนใหญ่หายเองในขวบปีแรก จึงเฝ้าดูและนัดตรวจทุก 3–6 เดือน · ผ่าตัดเมื่อคงอยู่เกิน 1–2 ปี หรือเร็วกว่านั้นถ้าใหญ่ ตึง มีอาการ หรือแยก hernia ไม่ได้ · ในเด็กมักผ่าผ่านแผลขาหนีบเพราะอาจพบ PPV เล็ก ๆ ร่วม ส่วนวัยรุ่นที่เป็นแบบผู้ใหญ่ผ่าทางถุงอัณฑะได้ · hydrocele ที่เกิดใหม่ในเด็กโตต้องหาสาเหตุ (tumor, torsion, epididymitis, trauma) · สไลด์หน้า 13 ภาพ <b>ถุงน้ำอัณฑะ ไม่เชื่อมต่อกับช่องท้อง – Non-communicating hydrocele</b> ลายมือไฟล์ 78 <b>"obliterate แล้ว"</b>''',
 wrong={
  "A":'''PPV ที่เปิดกว้างจนลำไส้ลงได้คือ indirect inguinal hernia — ก้อนโผล่ตอนร้อง ดันกลับได้มีเสียงลำไส้ และ get above ไม่ได้ ไม่ใช่ถุงน้ำขนาดคงที่ · จะถูกถ้าทารก 2 เดือนมีก้อนขาหนีบลงถุงอัณฑะโผล่ตอนร้อง ยุบตอนหลับ ขอบบนต่อเข้าช่องขาหนีบ ดันกลับมีเสียงลำไส้''',
  "B":'''PPV รูเล็กที่น้ำผ่านได้อย่างเดียวคือ communicating hydrocele — ขนาดต้อง<b>เปลี่ยน</b>ในวัน เช้าเล็กเย็นใหญ่ และบีบค่อย ๆ ยุบ · จะถูกถ้าทารก 10 เดือนมีถุงอัณฑะที่เช้าแฟบ เย็นโตตึงหลังเล่น บีบค่อย ๆ ยุบไม่มีเสียงลำไส้ ส่องไฟผ่าน''',
  "C":'''Processus ส่วนกลางค้างโดยปลายบนและล่างปิดคือ encysted hydrocele of the cord — ก้อนอยู่บน cord <b>เหนือ</b>อัณฑะที่คลำแยกได้ ไม่ได้อยู่รอบอัณฑะในถุงอัณฑะ · จะถูกถ้าเด็ก 2 ปีมีก้อนกลมรี cystic เหนือถุงอัณฑะ เลื่อนตามเมื่อดึงอัณฑะ อัณฑะคลำแยกได้ข้างล่าง ขนาดคงที่''',
  "E":'''Reactive hydrocele จาก tumor ในอัณฑะเป็นสาเหตุแบบ secondary ที่ต้องนึกถึงในเด็กโตหรือวัยรุ่นที่ hydrocele เกิดใหม่ ไม่ใช่ทารกที่บวมตั้งแต่แรกเกิด · จะถูกถ้าเด็กชาย 2 ปีมี hydrocele เกิดใหม่ร่วมกับอัณฑะข้างนั้นโตแข็ง US พบ solid mass ในอัณฑะและ AFP สูง'''},
 trap='''เห็น 'ส่องไฟผ่าน get above ได้' แล้วตอบ communicating ทันทีเพราะเป็นคำที่ได้ยินบ่อย — ข้อมูลที่แยก communicating กับ non-communicating คือขนาดที่<b>เปลี่ยน</b>ในวันและบีบยุบช้า ๆ ถ้าคงที่ตลอด = ทางเชื่อมปิดแล้ว''',
 summary=['Non-communicating hydrocele = processus vaginalis <b>ส่วนบนปิดแล้ว</b> น้ำค้างใน tunica vaginalis รอบอัณฑะ',
          'อาการ: ขนาดคงที่ทั้งวัน ไม่โตตอนร้อง บีบไม่ยุบ · ส่องไฟผ่าน · get above ได้',
          'ไม่มีทางเปิด → ไม่กลายเป็น hernia · น้ำถูกดูดซึม → ส่วนใหญ่หายใน<b>ขวบปีแรก</b>',
          'จัดการ: F/U ทุก 3–6 เดือน · ผ่าเมื่อคงอยู่เกิน 1–2 ปี',
          'ผ่าเร็ว: ใหญ่ ตึง มีอาการ · แยก hernia ไม่ได้ · ขนาดหรือความตึงเพิ่ม → urgent evaluation',
          'เด็กผ่าทางขาหนีบ (หา PPV เล็ก) · วัยรุ่นแบบผู้ใหญ่ผ่าทางถุงอัณฑะได้',
          'Hydrocele เกิดใหม่ในเด็กโต → หา tumor, torsion, epididymitis, trauma'],
 opinion='''เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ภาพช่องที่ 2 ของสไลด์หน้า 13 และลายมือไฟล์ 78 "obliterate แล้ว" ตรงกับกลไกนี้ และสไลด์หน้า 15 ให้ most subsides within the first year of life, managed by follow-up every 3-6 months · EAU/ESPU 2025 ใช้กรอบ 12–24 เดือนก่อนพิจารณาผ่า ใกล้กับ 1–2 ปีในสไลด์ · ลายมือไฟล์ 78 หน้า 15 "เกิน 2 yrs ต้องผ่า" เป็นขอบบน ไม่ขัด guideline''',
 mnemonic='''<b>'ขนาดนิ่ง = ประตูปิด (Non-communicating) → รอได้'</b>''',
 guide="EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles",
 variants=['ทารก 5 เดือนมีถุงน้ำอัณฑะขนาดคงที่แต่โตเร็วขึ้นในสองสัปดาห์จนตึงแข็ง → urgent evaluation (US) ไม่รอนัดปกติ',
           'เด็กชาย 2 ปีครึ่งยังมีถุงน้ำอัณฑะขนาดคงที่ตั้งแต่แรกเกิด → ผ่าผ่านแผลขาหนีบ ผูก processus ที่พบร่วม',
           'วัยรุ่น 16 ปีมี hydrocele ขนาดคงที่ US อัณฑะปกติ รำคาญเวลาเล่นกีฬา → hydrocelectomy ผ่านทางถุงอัณฑะ',
           'ทารกแรกเกิดถุงน้ำอัณฑะสองข้างขนาดคงที่ คลำ cord ไม่หนา → อธิบายพ่อแม่ว่าส่วนใหญ่หายเอง นัดดูพร้อมฉีดวัคซีน']
)

mk(Q, 27, [14],
 stem="A 3-year-old boy has a painless, oval swelling in the right inguinal canal that transilluminates. The right testis is palpable in the scrotum below it. Ultrasound shows an anechoic sac midway along the spermatic cord, separate from the testis, with no connection to the peritoneal cavity above or to the tunica vaginalis below; it does not change in size with crying or straining. Which variant is this?",
 opts=["Funicular hydrocele of the spermatic cord",
       "Encysted hydrocele of the cord",
       "Communicating hydrocele with a narrow channel",
       "Abdominoscrotal hydrocele",
       "Incomplete indirect inguinal hernia sac"],
 interp='''ถุงน้ำกลาง cord ที่<b>ปิดทั้งปลายบน</b> (ไม่ต่อช่องท้อง) <b>และปลายล่าง</b> (ไม่ต่อ tunica vaginalis) ขนาดไม่เปลี่ยน → ถามชนิดย่อยของ hydrocele ตามแผนภาพการจำแนก ต้องรู้ว่าปลายไหนเปิดหรือปิด''',
 why='''แผนภาพการจำแนก hydrocele (J Ultrasound Med 2023) แยกชนิดตาม<b>ตำแหน่งของน้ำ</b>และ<b>ส่วนของ processus vaginalis ที่ยังเปิด</b> · ภาพถุงน้ำรูปไข่ลอยอยู่กลางแนว cord โดยเส้น processus เหนือและใต้ถุงปิดเป็นพังผืด และอัณฑะแยกอยู่ด้านล่าง = <b>encysted hydrocele of the cord</b> (processus ส่วนกลางค้าง ปลายทั้งสองปิด) · ต่างจาก <b>funicular</b> ที่ปลายบนยังต่อช่องท้อง ขนาดจึงเปลี่ยนได้ · ข้อมูลที่ใช้: US เห็นถุง anechoic แยกจากอัณฑะ ไม่มี peristalsis ไม่มีทางต่อ และขนาดไม่เปลี่ยนเมื่อเบ่ง · ความสำคัญทางคลินิกคือก้อนนี้ดันไม่เข้าจึงถูกสับสนกับ incarcerated hernia ได้ แต่เด็กไม่เจ็บ get above ได้ ส่องไฟผ่าน · การรักษาเหมือน hydrocele: เล็กและไม่มีอาการเฝ้าดู ถ้าคงอยู่ โตขึ้น หรือแยก hernia ไม่ได้ → ผ่าผ่านแผลขาหนีบ ตัดถุงและผูก processus ที่ deep ring · สไลด์หน้า 14 แผนภาพถุงน้ำแยกกลาง cord คือ <b>Type 7</b>''',
 wrong={
  "A":'''Funicular hydrocele คือ processus ส่วนบน<b>ยังเปิด</b>ต่อช่องท้องแต่ปลายล่างปิดแยกจาก tunica vaginalis น้ำจึงเข้าออกได้ ขนาดเปลี่ยนตามท่าทาง · จะถูกถ้าเด็ก 18 เดือนมีก้อน cystic บน cord ที่ US เห็นต่อขึ้นไปเปิดเข้าช่องท้องที่ internal ring ปลายล่างปิดเหนืออัณฑะ ก้อนโตขึ้นเมื่อเบ่ง''',
  "C":'''Communicating hydrocele ที่ทางเชื่อมเล็กมีน้ำ<b>ล้อมอัณฑะ</b>ใน tunica vaginalis และมีทางน้ำเล็กต่อขึ้นช่องท้อง ไม่ใช่ถุงแยกกลาง cord · จะถูกถ้าทารก 9 เดือนมีถุงน้ำรอบอัณฑะที่เช้าเล็กเย็นใหญ่ US เห็นทางน้ำเล็ก ๆ ต่อจาก internal ring ลงมาถึงถุงน้ำรอบอัณฑะ''',
  "D":'''Abdominoscrotal hydrocele คือ hydrocele ขนาดใหญ่ที่ขยายจากถุงอัณฑะผ่านช่องขาหนีบเข้าไปในอุ้งเชิงกรานเป็นรูปดัมเบล กดถุงอัณฑะแล้วก้อนในท้องน้อยโป่ง ต้องผ่าตัด · จะถูกถ้าทารก 6 เดือนมี hydrocele ใหญ่ตึง กดที่ถุงอัณฑะแล้วคลำได้ก้อนโป่งในท้องน้อยเหนือ inguinal ligament''',
  "E":'''Incomplete hernia sac คือถุง hernia ที่ลงมาค้างในช่องขาหนีบไม่ถึงถุงอัณฑะ ข้างในเป็นลำไส้หรือ omentum ต่อเปิดกับช่องท้อง จึงโผล่ตอนร้องและ get above ไม่ได้ · จะถูกถ้าทารก 3 เดือนมีก้อนนุ่มในช่องขาหนีบโผล่ตอนร้อง ไม่ลงถุงอัณฑะ US เห็นขดลำไส้ขยับในถุงที่ต่อช่องท้อง'''},
 trap='''จำได้แค่ 'hydrocele of the cord' แล้วเลือก funicular เพราะคำยาวกว่าและดูเฉพาะเจาะจง — ให้ดูปลายบน: ปิด = encysted (ขนาดคงที่) · เปิดต่อช่องท้อง = funicular (ขนาดเปลี่ยน)''',
 summary=['Encysted hydrocele of the cord = processus <b>ส่วนกลางค้าง ปลายบนและล่างปิด</b> (แผนภาพ Type 7)',
          'Funicular = ปลายบนยังต่อช่องท้อง ปลายล่างปิด → ขนาดเปลี่ยน',
          'Communicating = น้ำล้อมอัณฑะ + ทางเชื่อมเล็กถึงช่องท้อง',
          'Abdominoscrotal = hydrocele ใหญ่รูปดัมเบลเข้าอุ้งเชิงกราน → ผ่าตัด',
          'US: ถุง anechoic แยกจากอัณฑะ · ไม่มี peristalsis · ขนาดไม่เปลี่ยนเมื่อเบ่ง → แยกจาก incarcerated hernia',
          'รักษา: เล็กเฝ้าดู · คงอยู่ โตขึ้น หรือแยก hernia ไม่ได้ → ผ่าผ่านแผลขาหนีบ ตัดถุง ผูก processus'],
 opinion='''เห็นด้วยกับคำตอบ B ความมั่นใจปานกลาง-สูง — ลักษณะปลายบนและล่างปิดเป็นนิยามของ encysted hydrocele of the cord ตาม Holcomb 2020 และตรงกับภาพ Type 7 ในสไลด์หน้า 14 · สไลด์หน้านี้เป็นแผนภาพจากบทความทบทวนเท่านั้น ไม่มีชื่อเรียกของแต่ละ type และไม่มีลายมือ จึงยึดชื่อทางคลินิกจากตำราแทนเลข type · การจำแนกนี้ยังไม่ใช่ระบบมาตรฐานใน EAU/ESPU 2025''',
 mnemonic='''<b>'ปิดหัวปิดท้าย = Encysted · เปิดหัว = Funicular'</b>''',
 guide="A Review of Classification, Diagnosis, and Management of Hydrocele. J Ultrasound Med 2024;43(3):599–607 (online Nov 2023); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles",
 variants=['เด็กชาย 4 ปีมีก้อน cystic บน cord ขนาดคงที่มา 2 ปี → ผ่าผ่านแผลขาหนีบ ตัดถุงและผูก processus ที่ deep ring',
           'เด็กชาย 2 ปีมีก้อนขาหนีบแข็งตึงดันไม่เข้าแต่ไม่เจ็บ กินได้ → US แยก encysted hydrocele ออกจาก incarcerated hernia ก่อนตัดสินใจ',
           'US ถุงอัณฑะเด็กชาย 1 ปีพบน้ำเล็กน้อยรอบอัณฑะ ไม่มีก้อนที่คลำได้ → น้ำปริมาณน้อยแบบปกติ ไม่ต้องรักษา']
)

mk(Q, 28, [15, 16],
 stem="A 9-month-old boy has a painless scrotal swelling that glows uniformly on transillumination. Most likely diagnosis?",
 opts=["Acute testicular torsion",
       "Incarcerated inguinal hernia",
       "Yolk sac tumor of the testis",
       "Traumatic scrotal hematocele",
       "Hydrocele"],
 interp='''ถุงอัณฑะบวม<b>ไม่เจ็บ</b> และส่องไฟผ่านสว่างทั่วถุง → ถามวินิจฉัย ต้องใช้หลักว่าแสงผ่านได้เฉพาะของเหลวใส ส่วน solid เลือด และลำไส้ที่บวมเลือดคั่งทึบแสง''',
 why='''<b>Transillumination test</b>: ทำในห้องมืด ใช้ไฟฉายแนบด้านหลังหรือด้านล่างถุงอัณฑะ ถ้าข้างในเป็น<b>ของเหลวใส</b> แสงจะกระจายให้ถุงเรืองแดงทั้งถุง = positive · ภาวะที่ทึบแสง: เนื้อ solid (testicular tumor), เลือด (hematocele, torsion ที่บวมเลือดคั่ง), หนอง และลำไส้ที่บวมขาดเลือด · ร่วมกับ<b>ไม่เจ็บ</b> จึงเข้ากับ <b>hydrocele</b> ที่สุด ซึ่งมาด้วย painless scrotal or inguinal swelling, get above ได้, cystic · ข้อควรระวัง: transillumination สนับสนุนแต่<b>ไม่ใช่ตัวตัดสิน 100%</b> — ลำไส้ทารกที่ผนังบางและมีลมก็เรืองแสงได้ ส่วน hydrocele ที่ตึงหรือผนังหนาอาจส่องไม่ผ่าน ถ้าประวัติไม่เข้า หรือคลำอัณฑะไม่ได้ → US · การจัดการ hydrocele ในขวบปีแรก: ส่วนใหญ่หายเอง นัดดูทุก 3–6 เดือน · สไลด์หน้า 15 <b>Clinical features: Painless Scrotal swelling or Inguinal swelling, Transillumination test positive</b>''',
 wrong={
  "A":'''Testicular torsion มาด้วย<b>ปวด</b>อัณฑะเฉียบพลัน อัณฑะอยู่สูง แนวขวาง cremasteric reflex หาย และอัณฑะที่บวมเลือดคั่งทึบแสง ส่องไฟไม่ผ่าน · จะถูกถ้าเด็กชาย 13 ปีปวดอัณฑะซ้ายรุนแรงทันทีขณะหลับ อาเจียน อัณฑะซ้ายอยู่สูงแนวขวาง cremasteric reflex หาย''',
  "B":'''Incarcerated hernia มีลำไส้ติดค้างในถุงที่ต่อขึ้นไปถึง internal ring เด็ก<b>ร้องกวนเจ็บ</b> ก้อนตึง get above ไม่ได้ และลำไส้ที่บวมมักทึบแสง · จะถูกถ้าทารก 5 เดือนมีก้อนขาหนีบลงถุงอัณฑะดันไม่กลับมา 3 ชม. ร้องกวน อาเจียน ขอบบนต่อเข้าช่องขาหนีบ''',
  "C":'''Yolk sac tumor เป็นมะเร็งอัณฑะที่พบบ่อยที่สุดในเด็กก่อนวัยรุ่น (มักก่อน 2 ปี) อัณฑะโตแข็ง ไม่เจ็บ แต่เป็นเนื้อ <b>solid ทึบแสง</b> และ AFP สูง · จะถูกถ้าเด็กชาย 18 เดือนมีอัณฑะขวาโตแข็งไม่เจ็บค่อย ๆ โตใน 2 เดือน ส่องไฟไม่ผ่าน AFP สูงเกินค่าปกติตามอายุ''',
  "D":'''Hematocele คือ<b>เลือด</b>ใน tunica vaginalis หลังบาดเจ็บ ถุงบวมคล้ำ เจ็บ และเลือดทึบแสงจึงส่องไฟไม่ผ่าน · จะถูกถ้าเด็กชาย 10 ปีถูกเตะที่ถุงอัณฑะ ถุงบวมคล้ำเจ็บมาก ส่องไฟไม่ผ่าน US เห็นเลือดล้อมอัณฑะที่ยังมีเลือดไปเลี้ยง'''},
 trap='''บางคนจำว่า 'ทารกถุงอัณฑะโต = hernia' โดยไม่ดูว่าไม่เจ็บและส่องไฟผ่านทั้งถุง — ใช้สองคำถาม: เจ็บไหม (torsion, incarceration, hematocele เจ็บ) และแสงผ่านไหม (solid, เลือด ทึบแสง)''',
 summary=['Painless scrotal swelling + transillumination <b>positive</b> = hydrocele',
          'แสงผ่าน = ของเหลวใส · ทึบแสง = solid (tumor), เลือด (hematocele, torsion), หนอง, ลำไส้บวมขาดเลือด',
          'PE ชุด hydrocele: transillumination +ve · can get above mass · cystic consistency',
          'Transillumination ไม่ใช่ตัวตัดสิน 100%: ลำไส้ทารกเรืองแสงได้ · hydrocele ตึงหรือผนังหนาอาจไม่ผ่าน',
          'ประวัติไม่เข้า หรือคลำอัณฑะไม่ได้ → scrotal US',
          'Hydrocele ทารก: ส่วนใหญ่หายในขวบปีแรก → F/U ทุก 3–6 เดือน'],
 opinion='''เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ไม่เจ็บและส่องไฟผ่านทั้งถุงตรงกับ clinical features ในสไลด์หน้า 15 และภาพถ่ายในสไลด์หน้า 16 ที่ถุงอัณฑะทารกเรืองแดงทั้งถุง · ลายมือไฟล์ 79 หน้า 16 เติมอีกสองข้อคือ "can get above mass" และ "cystic consistency" ซึ่งช่วยแยกจาก hernia · ตำรา (Holcomb 2020, EAU/ESPU 2025) เตือนว่าลำไส้ทารกส่องไฟผ่านได้ จึงไม่ควรใช้การส่องไฟอย่างเดียว ไม่มีจุดขัด guideline''',
 mnemonic='''<b>'ไม่เจ็บ + เรืองทั้งถุง = น้ำ (Hydrocele)'</b>''',
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele",
 variants=['ทารก 3 เดือนถุงอัณฑะบวมไม่เจ็บ ส่องไฟผ่านแต่มีเงาทึบกลางถุงตรงอัณฑะ → ปกติของ hydrocele เพราะอัณฑะเป็นเนื้อ solid',
           'วัยรุ่น 15 ปีมีถุงอัณฑะโตแข็งไม่เจ็บ ส่องไฟไม่ผ่าน → US อัณฑะและ tumor markers สงสัย testicular tumor',
           'เด็กชาย 2 ปีมี hydrocele ตึงมากจนส่องไฟผ่านได้ไม่ชัดและคลำอัณฑะไม่ได้ → US เพื่อยืนยันน้ำและดูอัณฑะข้างใน',
           'เด็กชาย 8 ปีถุงอัณฑะบวมแดงทั้งสองข้าง คันเล็กน้อย อัณฑะคลำปกติ → acute idiopathic scrotal edema รักษาตามอาการ']
)

mk(Q, 29, [9, 16],
 stem="A 14-month-old boy has had a painless right scrotal swelling since birth. It stays the same size day and night, does not enlarge with crying, and the right testis cannot be felt separately from it. Which set of examination findings would be expected?",
 opts=["Cannot get above, soft, gurgles, reduces with pressure",
       "Can get above, hard, nontender, does not transilluminate",
       "Can get above, feels like a bag of worms, enlarges on standing",
       "Can get above, cystic, transilluminates",
       "High-riding testis, horizontal lie, absent cremasteric reflex"],
 interp='''ถุงอัณฑะบวมไม่เจ็บตั้งแต่เกิด ขนาดคงที่ คลำอัณฑะแยกไม่ได้ → ภาพของ hydrocele → ถามชุดตรวจร่างกายที่ต้องเจอ ต้องรู้ 3 sign หลักที่แยก hydrocele จาก hernia และก้อน solid''',
 why='''การตรวจถุงอัณฑะที่บวมใช้ 3 คำถามหลัก · (1) <b>get above the mass ได้ไหม</b>: คลำขอบบนของก้อนแล้วมี cord ปกติอยู่เหนือขอบนั้น แปลว่าก้อนจำกัดอยู่ในถุงอัณฑะ = hydrocele · ถ้าก้อนต่อขึ้นไปถึง internal ring จนคลำขอบบนไม่ได้ = inguinal hernia · (2) <b>consistency</b>: cystic นุ่มหยุ่นแบบมีน้ำ vs solid แข็ง (tumor) vs ถุงหนอน (varicocele) vs ลำไส้นุ่มมี gurgle (hernia) · (3) <b>transillumination</b>: น้ำใสส่องไฟผ่าน · ร่วมกับไม่เจ็บและคลำอัณฑะแยกไม่ได้เพราะน้ำล้อมอยู่ จึงเข้ากับ vaginal hydrocele · ข้อจำกัด: ทารกที่ตัวเล็ก ร้อง หรือ hernia ที่ลงลึก อาจคลำขอบบนลำบาก และลำไส้ทารกส่องไฟผ่านได้ จึงต้องใช้ประวัติขนาดที่เปลี่ยนหรือไม่ร่วมด้วย ถ้ายังไม่แน่ใจ → US · สไลด์หน้า 16 ลายมือไฟล์ 79 <b>"- transillumination +ve"</b> <b>"- can get above mass"</b> <b>"- cystic consistency"</b>''',
 wrong={
  "A":'''Get above ไม่ได้ + นุ่มมี gurgle + ดันกลับได้ คือชุดของ <b>reducible inguinal hernia</b> ที่ลำไส้ลงมาทาง PPV — ไม่เข้ากับก้อนขนาดคงที่ไม่โตตอนร้อง · จะถูกถ้าทารก 3 เดือนมีก้อนขาหนีบลงถุงอัณฑะ โผล่ทุกครั้งที่ร้องและยุบตอนหลับ''',
  "B":'''Get above ได้ แต่แข็ง ไม่เจ็บ ส่องไฟไม่ผ่าน คือชุดของ <b>testicular tumor</b> เช่น yolk sac tumor หรือ teratoma ในเด็กเล็ก — ก้อนในโจทย์เป็นมาตั้งแต่เกิดและน้ำล้อมอัณฑะ · จะถูกถ้าเด็กชาย 18 เดือนมีอัณฑะขวาโตแข็งไม่เจ็บค่อย ๆ โตใน 2 เดือน และ AFP สูง''',
  "C":'''ถุงหนอนที่โตขึ้นเมื่อยืนคือชุดของ <b>varicocele</b> จากหลอดเลือดดำ pampiniform ขยาย พบในวัยรุ่น มักข้างซ้าย และส่องไฟไม่ผ่าน · จะถูกถ้าเด็กชาย 14 ปีมีก้อนนุ่มเหนืออัณฑะซ้าย คลำเหมือนถุงหนอนเมื่อยืน และยุบลงเมื่อนอนราบ''',
  "E":'''อัณฑะอยู่สูง แนวขวาง cremasteric reflex หาย คือชุดของ <b>testicular torsion</b> ซึ่งมาด้วยปวดเฉียบพลัน ไม่ใช่ก้อนไม่เจ็บตั้งแต่เกิด · จะถูกถ้าเด็กชาย 13 ปีปวดอัณฑะซ้ายรุนแรงทันที 3 ชม. คลื่นไส้อาเจียน อัณฑะซ้ายเจ็บมากเมื่อแตะ'''},
 trap='''บางคนสลับความหมาย 'get above ได้' กับ 'get above ไม่ได้' — จำว่า hernia ต่อขึ้นไปในช่องขาหนีบจึงหาขอบบนไม่เจอ ส่วน hydrocele จบในถุงอัณฑะ ขอบบนคลำได้และมี cord ปกติอยู่เหนือก้อน''',
 summary=['PE ชุด hydrocele: <b>get above ได้ · cystic · transillumination +</b> · ไม่เจ็บ',
          'Hernia: <b>get above ไม่ได้</b> · โผล่ตอนร้อง · ดันกลับได้ มี gurgle',
          'Testicular tumor: แข็ง ไม่เจ็บ ส่องไฟไม่ผ่าน · ดู AFP/ β-hCG',
          'Varicocele: ถุงหนอน โตตอนยืน วัยรุ่น ข้างซ้าย',
          'Torsion: ปวดเฉียบพลัน อัณฑะสูง แนวขวาง cremasteric reflex หาย',
          'Vaginal hydrocele คลำอัณฑะแยกไม่ได้เพราะน้ำล้อม · แยกไม่ได้หรือไม่แน่ใจ → US'],
 opinion='''เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงกับลายมือไฟล์ 79 และ 78 ในสไลด์หน้า 16 ที่เขียนสามข้อเดียวกัน และลายมือไฟล์ 78 สไลด์หน้า 9 ใต้หัวข้อ hernia "get above mass ไม่ได้" เป็นด้านตรงข้าม · Holcomb 2020 ใช้เกณฑ์เดียวกัน แต่เตือนว่าในทารกการคลำขอบบนอาจทำได้ยาก และการส่องไฟไม่แยก hernia ได้ 100% จึงต้องใช้ประวัติร่วม · ไม่มีจุดขัด guideline''',
 mnemonic='''<b>'Hydrocele = 3 C: Can get above · Cystic · Clear light'</b>''',
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele",
 variants=['ทารก 6 เดือนก้อนถุงอัณฑะส่องไฟผ่าน แต่ get above ไม่ได้และโตขึ้นตอนร้อง → ถือเป็น hernia จนกว่าจะพิสูจน์ได้ว่าไม่ใช่ นัดผ่า',
           'เด็กชาย 1 ปีก้อนถุงอัณฑะส่องไฟผ่าน get above ได้ แต่คลำอัณฑะไม่ได้เลยทั้งสองข้าง → US เพื่อยืนยันว่ามีอัณฑะอยู่ในถุง',
           'ทารก 2 เดือนร้องตลอดการตรวจจนคลำขอบบนไม่ได้ → ตรวจซ้ำตอนสงบหรือหลับ หรือให้พ่อแม่ถ่ายรูปก้อนตอนเป็น']
)

mk(Q, 30, [15, 16],
 stem="A 1-month-old boy born at 34 weeks has a right inguinoscrotal swelling that glows brightly when a penlight is held against it. His parents report that it bulges when he cries and disappears while he sleeps. The examiner cannot clearly palpate its upper border at the inguinal ring. What is the best interpretation of the transillumination finding?",
 opts=["It confirms a hydrocele, so follow-up every 3 to 6 months is appropriate",
       "It indicates a communicating hydrocele that can be watched until age 2",
       "It calls for ultrasound to exclude a testicular tumor",
       "It cannot exclude a hernia, as infant bowel may also glow",
       "It reflects ischemic bowel, so emergency exploration is required"],
 interp='''ทารกเกิดก่อนกำหนด ก้อนขาหนีบลงถุงอัณฑะส่องไฟผ่าน แต่โผล่ตอนร้อง หายตอนหลับ คลำขอบบนไม่ได้ → ถามการแปลผล transillumination · จุดล่อคือแสงผ่านชวนให้ตอบ hydrocele''',
 why='''Transillumination บอกเพียงว่าในถุงมี<b>สิ่งที่แสงผ่านได้</b> ไม่ได้บอกว่าเป็นน้ำเสมอ · ในทารก ผนังลำไส้บาง มีลมและน้ำอยู่ข้างใน ถุงอัณฑะก็บาง ลำไส้ที่ลงมาใน hernia จึง<b>เรืองแสงได้</b> การส่องไฟผ่านในทารกจึงไม่ตัด hernia ออก · ข้อมูลที่ตัดสินคือประวัติและการคลำ: ก้อน<b>โผล่ตอนร้อง หายตอนหลับ</b> (ลำไส้เข้าออกเร็ว ไม่ใช่น้ำที่ค่อย ๆ เปลี่ยนในวัน) และ<b>คลำขอบบนที่ inguinal ring ไม่ได้</b> = inguinal hernia · ทารกเกิดก่อนกำหนดและอายุน้อยมีความเสี่ยง incarceration สูง จึงนัด herniotomy เร็วโดยไม่รอดูแบบ hydrocele · สไลด์ให้หลักนี้ไว้ว่า hydrocele ที่<b>แยกจาก hernia ไม่ได้</b>ต้องผ่าเร็ว ไม่เฝ้าดู · ถ้ายังไม่แน่ใจ US ช่วยเห็นลำไส้ที่ขยับในถุงได้ · สไลด์หน้า 15 <b>Surgery earlier if – The existence of an inguinal hernia cannot be excluded</b>''',
 wrong={
  "A":'''การส่องไฟผ่าน<b>ไม่ยืนยัน</b> hydrocele ในทารก และก้อนที่โผล่ตอนร้องคลำขอบบนไม่ได้ ถ้าเฝ้าดูจะเสี่ยง incarceration · จะถูกถ้าทารก 2 เดือนมีถุงอัณฑะบวมขนาดคงที่ ไม่โตตอนร้อง get above ได้ คลำ cord เหนือก้อนปกติ และส่องไฟผ่าน''',
  "B":'''Communicating hydrocele ขนาดเปลี่ยน<b>ช้า ๆ ในวัน</b> (เช้าเล็ก เย็นใหญ่) และ get above ได้ ไม่ใช่ก้อนที่โผล่ทันทีตอนร้องและหายทันทีตอนหลับ · จะถูกถ้าทารก 8 เดือนมีถุงอัณฑะเช้าแฟบเย็นโต get above ได้ ไม่เคยมีก้อนโผล่ที่ขาหนีบ และน้ำเข้าออกไม่มาก''',
  "C":'''US เพื่อหา tumor ใช้เมื่อคลำอัณฑะไม่ได้หรือ hydrocele เกิดใหม่ในเด็กโต ไม่ใช่การแปลผลของก้อนที่เข้าออกตอนร้องในทารก ซึ่งชี้ไปทาง hernia · จะถูกถ้าเด็กชาย 4 ปีที่ตอนทารกถุงอัณฑะปกติ มี hydrocele เกิดใหม่ตึงจนคลำอัณฑะไม่ได้''',
  "E":'''ลำไส้ที่ขาดเลือดบวมเลือดคั่งและ<b>ทึบแสง</b> และเด็กจะเจ็บ ร้องกวน อาเจียน ไม่ใช่ก้อนที่ยุบเองตอนหลับ · ไม่มีสถานการณ์ใดที่การส่องไฟ<b>ผ่าน</b>บ่งบอกลำไส้ขาดเลือด เพราะเลือดคั่งและผนังบวมทำให้แสงผ่านไม่ได้'''},
 trap='''เห็น 'glows brightly' แล้วสรุปว่าเป็นน้ำ ตอบเฝ้าดู — ในทารก transillumination ไม่ตัด hernia · ให้ใช้ประวัติโผล่ตอนร้อง หายตอนหลับ และคลำขอบบนไม่ได้เป็นตัวตัดสิน และทารกเกิดก่อนกำหนดต้องรีบผ่า''',
 summary=['ทารก: transillumination + <b>ไม่ตัด hernia</b> เพราะลำไส้ผนังบางที่มีลมเรืองแสงได้',
          'ตัวตัดสิน hernia: โผล่ตอนร้อง หายตอนหลับ · get above ไม่ได้ · silk glove sign',
          'Communicating hydrocele: เปลี่ยนช้า ๆ ในวัน · get above ได้',
          'แยก hernia ไม่ได้ → ผ่าเร็ว ไม่เฝ้าดูแบบ hydrocele',
          'Preterm + อายุน้อย → เสี่ยง incarceration สูง → herniotomy เร็ว',
          'ลำไส้ขาดเลือด เลือด และเนื้อ solid ทึบแสง · ไม่แน่ใจ → US'],
 opinion='''เห็นด้วยกับคำตอบ D ความมั่นใจสูง — Holcomb 2020 และ EAU/ESPU 2025 ระบุว่าการส่องไฟไม่แยก hernia ในทารกได้ และสไลด์หน้า 15 ให้ผ่าเร็วเมื่อ inguinal hernia cannot be excluded พร้อมลายมือไฟล์ 79 "บางทีแยกกับ communicating hydrocele ไม่ได้" · สไลด์หน้า 16 แสดงเพียงภาพ Transillumination test – Positive โดยไม่ได้เตือนข้อจำกัดนี้ จึงอาจทำให้เข้าใจว่าแสงผ่าน = hydrocele เสมอ''',
 mnemonic='''<b>'ทารก: แสงผ่าน ≠ น้ำเสมอ — ไส้ทารกก็เรือง'</b>''',
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele",
 variants=['ทารก 2 เดือนก้อนถุงอัณฑะส่องไฟผ่าน แยกไม่ได้ว่าเป็น hernia หรือ hydrocele แม้ตรวจซ้ำ → ถือเป็น hernia ผ่าผ่านแผลขาหนีบ',
           'ทารก 3 สัปดาห์เกิดก่อนกำหนดที่ยังนอน NICU มี inguinal hernia ดันกลับได้ → ผ่าก่อนกลับบ้านหรือเร็วหลังกลับบ้าน เพราะเสี่ยง incarceration สูง',
           'ทารก 2 เดือนก้อนถุงอัณฑะส่องไฟผ่าน แต่ US เห็นขดลำไส้ขยับในถุง → inguinal hernia แม้แสงผ่าน']
)
save(Q, OUT)

# ===== แก้หลังตรวจอิสระ (reviewer) — ทับค่าหลัง mk =====
def _rep(n, fld, old, new, key=None):
    q = Q[str(n)]
    if key is not None:
        assert old in q[fld][key], (n, fld, key, old); q[fld][key] = q[fld][key].replace(old, new)
    elif isinstance(q[fld], list):
        hit = [i for i, s in enumerate(q[fld]) if old in s]; assert hit, (n, fld, old)
        for i in hit: q[fld][i] = q[fld][i].replace(old, new)
    else:
        assert old in q[fld], (n, fld, old); q[fld] = q[fld].replace(old, new)
def _set(n, fld, val, key=None):
    if key is not None: Q[str(n)][fld][key] = val
    else: Q[str(n)][fld] = val
# Q21 — "กลัว complication" อยู่ในลายมือไฟล์ 79 ไม่ใช่ 78
_rep(21, 'opinion', 'ลายมือไฟล์ 78 หน้า 9 "กลัว complication"', 'ลายมือไฟล์ 79 หน้า 9 "กลัว complication"')
# Q22 — "มาด้วย scortal swelling" อยู่ในไฟล์ 78 · variant ผ่าตัด varicocele อายุสมจริง
_rep(22, 'opinion', 'ลายมือไฟล์ 79 หน้า 12 "มาด้วย scortal swelling"', 'ลายมือไฟล์ 78 หน้า 12 "มาด้วย scortal swelling"')
_rep(22, 'variants', 'เด็กชาย 8 ปีหลังผ่าตัด varicocele', 'วัยรุ่น 15 ปีหลังผ่าตัด varicocele')
# Q23 — "จาก. ^ middle patent processus." อยู่ในไฟล์ 79
_rep(23, 'opinion', 'ลายมือไฟล์ 78 หน้า 12 อธิบายกลไก', 'ลายมือไฟล์ 79 หน้า 12 อธิบายกลไก')
# Q24 — สลับไฟล์ 78/79 ให้ตรง notes + opinion กระชับ + variant ภาษา
_rep(24, 'why', 'ลายมือไฟล์ 79 <b>"ไม่ใหญ่มาก', 'ลายมือไฟล์ 78 <b>"ไม่ใหญ่มาก')
_set(24, 'opinion', 'เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ขนาดเปลี่ยนตามเวลาและท่าทางโดยไม่มีลำไส้ลงมา ตรงกับภาพสไลด์หน้า 13 และลายมือไฟล์ 79 "ใหญ่ไม่พอให้ IIH เกิด" · EAU/ESPU Paediatric Urology 2025 ให้เฝ้าดูใน 12–24 เดือนแรกถ้าไม่สงสัย hernia · ลายมือไฟล์ 78 หน้า 12 "ไว้บอก management" สรุปเหตุที่ต้องแยกชนิด ไม่มีจุดขัด guideline')
_rep(24, 'variants', 'ผ่า communicating hydrocele ในเด็กเล็กด้วยการเจาะดูดน้ำออก → น้ำกลับมาเพราะทางเปิดยังอยู่', 'เจาะดูดน้ำ communicating hydrocele ในเด็กเล็ก → น้ำกลับมาเพราะทางเปิดยังอยู่ และเสี่ยงติดเชื้อ')
# Q25 — สลับไฟล์ให้ตรง notes + opinion กระชับ
_rep(25, 'why', 'ลายมือไฟล์ 78 <b>"ใหญ่ไม่พอ', 'ลายมือไฟล์ 79 <b>"ใหญ่ไม่พอ')
_set(25, 'opinion', 'เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ภาพ 4 ช่องสไลด์หน้า 13 เรียงปกติ → non-communicating → communicating → inguinal hernia ตามขนาดทางเปิด และลายมือไฟล์ 79 หน้า 15 "(pathophysio มันเหมือนกัน)" ตรงกับ Holcomb 2020 · ลายมือไฟล์ 78 หน้า 15 "บางทีแยกกับ communicating hydrocele ไม่ได้" สะท้อนว่าทางคลินิกสองภาวะนี้ซ้อนกันได้ ไม่มีจุดขัด guideline')
# Q26 — "obliterate แล้ว" และ "เกิน 2 yrs ต้องผ่า" อยู่ในไฟล์ 79
_rep(26, 'why', 'ลายมือไฟล์ 78 <b>"obliterate', 'ลายมือไฟล์ 79 <b>"obliterate')
_set(26, 'opinion', 'เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ภาพช่องที่ 2 สไลด์หน้า 13 และลายมือไฟล์ 79 "obliterate แล้ว" ตรงกับกลไกนี้ หน้า 15 ให้ most subsides within the first year of life, managed by follow-up every 3-6 months · EAU/ESPU 2025 ใช้กรอบ 12–24 เดือนก่อนพิจารณาผ่า ตรงกับ 1–2 ปีในสไลด์ · ลายมือไฟล์ 79 หน้า 15 "เกิน 2 yrs ต้องผ่า" เป็นขอบบน ไม่ขัด guideline')
# Q27 — ถามชื่อทางคลินิก (เลข Type ในแผนภาพไม่มีชื่อกำกับ) · ปีอ้างอิงให้ตรง guide
_rep(27, 'stem', 'Which variant is this?', 'What is the most likely diagnosis?')
_rep(27, 'interp', 'ถามชนิดย่อยของ hydrocele ตามแผนภาพการจำแนก ต้องรู้ว่าปลายไหนเปิดหรือปิด', 'ถามวินิจฉัยชนิดย่อยของ hydrocele ต้องรู้ว่าปลายไหนของ processus เปิดหรือปิด')
_rep(27, 'why', 'แผนภาพการจำแนก hydrocele (J Ultrasound Med 2023)', 'แผนภาพการจำแนก hydrocele ในบทความทบทวน (J Ultrasound Med 2024 ออนไลน์ พ.ย. 2023)')
_rep(27, 'opinion', 'จึงยึดชื่อทางคลินิกจากตำราแทนเลข type', 'โจทย์จึงถามชื่อทางคลินิกตามตำรา ไม่ถามเลข type')
# Q28 — "can get above mass" อยู่ในไฟล์ 78 · opinion กระชับ ไม่อ้าง EAU เกินที่เขียน
_set(28, 'opinion', 'เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ไม่เจ็บและส่องไฟผ่านทั้งถุงตรงกับ clinical features สไลด์หน้า 15 และภาพถุงอัณฑะทารกเรืองแดงทั้งถุงหน้า 16 · ลายมือไฟล์ 78 หน้า 16 เติม "can get above mass" และ "cystic consistency" ซึ่งช่วยแยกจาก hernia · Holcomb 2020 เตือนว่าลำไส้ทารกส่องไฟผ่านได้ จึงไม่ใช้การส่องไฟอย่างเดียว ไม่มีจุดขัด guideline')
# Q29 — สามข้อใน why เป็นลายมือไฟล์ 78 · "get above mass ไม่ได้" หน้า 9 เป็นไฟล์ 79
_rep(29, 'why', 'สไลด์หน้า 16 ลายมือไฟล์ 79', 'สไลด์หน้า 16 ลายมือไฟล์ 78')
_rep(29, 'opinion', 'ตรงกับลายมือไฟล์ 79 และ 78 ในสไลด์หน้า 16 ที่เขียนสามข้อเดียวกัน และลายมือไฟล์ 78 สไลด์หน้า 9', 'ตรงกับลายมือไฟล์ 78 สไลด์หน้า 16 ที่เขียนสามข้อนี้ (ไฟล์ 79 เขียนสองข้อหลัง) และลายมือไฟล์ 79 สไลด์หน้า 9')
# Q30 — quote ไฟล์ 78 · ไม่อ้าง EAU เกินที่เขียน · variant preterm ใน NICU ให้ตรง AAP 2023/ HIP trial · trap
_rep(30, 'opinion', 'Holcomb 2020 และ EAU/ESPU 2025 ระบุว่า', 'Holcomb 2020 ระบุว่า')
_rep(30, 'opinion', 'พร้อมลายมือไฟล์ 79 "บางทีแยกกับ', 'พร้อมลายมือไฟล์ 78 "บางทีแยกกับ')
_rep(30, 'variants', 'ทารก 3 สัปดาห์เกิดก่อนกำหนดที่ยังนอน NICU มี inguinal hernia ดันกลับได้ → ผ่าก่อนกลับบ้านหรือเร็วหลังกลับบ้าน เพราะเสี่ยง incarceration สูง', 'ทารกเกิดก่อนกำหนดอายุ 3 สัปดาห์ที่ยังนอน NICU มี inguinal hernia ดันกลับได้ ไม่เคยติดค้าง → เลื่อนไปผ่าหลังจำหน่าย (AAP 2023, HIP trial JAMA 2024) พร้อมสอนพ่อแม่สังเกตอาการ incarceration')
_rep(30, 'trap', 'และทารกเกิดก่อนกำหนดต้องรีบผ่า', 'และทารกเกิดก่อนกำหนดที่กลับบ้านแล้วยิ่งต้องรีบนัดผ่า')
# ===== ตัดความยาว 8 ธ.ค. (เพดาน lenchk) — ทับทั้งช่อง =====
def _rr(s,pairs):
    for a,b in pairs:
        assert a in s,(a,); s=s.replace(a,b)
    return s

Q["21"]["why"]=_rr(Q["21"]["why"],[(" (ราว 80% ขึ้นไป)",""),("ไข้ ชีพจรเร็ว อาเจียนน้ำดี ท้องอืด ถ่ายเป็นเลือด peritonitis หรือ shock","ไข้ อาเจียนน้ำดี ท้องอืด peritonitis หรือ shock"),("(IV fluid, NG decompression, broad-spectrum ATB, แก้ electrolyte)","(IV fluid, NG, ATB)")])
Q["21"]["opinion"]="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — อาการทั้งหมดคือ strangulated hernia ร่วม bowel obstruction ซึ่งตำราห้าม taxis · สไลด์หน้า 9 และ 41 ไม่ได้เขียนข้อห้าม taxis คำตอบอาศัย Holcomb 2020 และ Sabiston 2022 · ลายมือไฟล์ 79 หน้า 9 "กลัว complication" ไปทางเดียวกัน"""
Q["21"]["variants"]=["""เด็กหญิง 2 เดือนก้อนแข็งเล็กในแคมใหญ่ดันไม่กลับ ไม่เจ็บ → รังไข่ในถุง hernia ผ่าภายในไม่กี่วัน เพราะรังไข่บิดได้""","""ทารกหลัง taxis สำเร็จ 6 ชม. ถ่ายเป็นเลือด ท้องอืด กดเจ็บทั่วท้อง → สงสัยดันลำไส้ขาดเลือดกลับ ผ่าตัดสำรวจด่วน""","""ทารก incarcerated hernia ไม่มี sign ขาดเลือด แต่ taxis หลัง sedation ไม่สำเร็จ → ผ่าเร่งด่วน ไม่ดันซ้ำหลายรอบ""","""ผ่า strangulated hernia พบอัณฑะคล้ำแต่ยังไม่เน่าชัด → ส่วนใหญ่เก็บอัณฑะไว้ ติดตามขนาดระยะยาว"""]
Q["21"]["wrong"]["A"]="""Sedation + taxis แล้วผ่าใน 48 ชม. ใช้กับ incarcerated hernia ที่<b>ยังไม่มี</b> sign ขาดเลือด — โจทย์มี sign ครบ ห้ามดัน · จะถูกถ้าทารก 4 เดือนก้อนขาหนีบดันไม่กลับ 4 ชม. ร้องกวนแต่ไม่มีไข้ ผิวสีปกติ ไม่อาเจียน ท้องไม่อืด"""
Q["21"]["wrong"]["B"]="""US ช่วยเมื่อแยกก้อนไม่ได้และเด็กสบายดี — เมื่อ strangulation ชัด การรอ US ทำให้ขาดเลือดนานขึ้น · จะถูกถ้าเด็กชาย 2 ปีมีก้อนขาหนีบตึงดันไม่เข้า แต่ไม่เจ็บ กินได้ ท้องไม่อืด แยกไม่ได้ระหว่าง hydrocele of the cord กับ hernia"""
Q["21"]["wrong"]["C"]="""Elective herniotomy ในราว 2 สัปดาห์คือแนวทางของ <b>reducible</b> hernia ในทารก — ก้อนที่ดันไม่กลับและมี sign ขาดเลือดรอไม่ได้แม้วันเดียว · จะถูกถ้าทารก 3 เดือนมีก้อนขาหนีบโผล่ตอนร้องและยุบเองตอนหลับ ดันกลับได้ง่าย ไม่มีอาการอื่น"""
Q["21"]["wrong"]["D"]="""เฝ้าดูใช้กับภาวะที่หายเองได้ เช่น umbilical hernia หรือ congenital hydrocele — inguinal hernia <b>ไม่หายเอง</b> · จะถูกถ้าทารก 6 เดือนมีสะดือจุ่นนุ่ม โป่งตอนร้อง ดันกลับง่าย fascial defect ราว 1 cm ไม่มีอาการอื่น"""
Q["22"]["why"]=_rr(Q["22"]["why"],[(" ซึ่งบุด้วย mesothelium เหมือนเยื่อบุช่องท้อง",""),("ทำให้ถุงที่ตึงคลำอัณฑะแยกไม่ได้","คลำอัณฑะแยกไม่ได้"),("ทารกเป็น congenital จาก processus vaginalis ส่วนวัยรุ่นอาจเป็น","วัยรุ่นอาจเป็น"),("(peritoneum ที่ยื่นตามอัณฑะลงมา)","(peritoneum ที่ยื่นตามอัณฑะ)"),(", trauma","")])
Q["22"]["opinion"]="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — นิยามตรงตัวในสไลด์หน้า 12 ตรงกับ Holcomb 2020 และ Campbell-Walsh-Wein 2025 ว่าน้ำอยู่ระหว่างสองชั้นของ tunica vaginalis · ลายมือไฟล์ 78 หน้า 12 "มาด้วย scortal swelling" (สะกดผิดในต้นฉบับ) เป็นอาการนำ ไม่ขัดนิยาม"""
Q["22"]["variants"]=["""วัยรุ่น 17 ปีมี hydrocele เกิดใหม่ไม่กี่สัปดาห์ ตึงจนคลำอัณฑะไม่ได้ → US หา tumor หรือ torsion (reactive hydrocele)""","""วัยรุ่น 15 ปีหลังผูกหลอดเลือดดำรักษา varicocele ถุงอัณฑะบวมส่องไฟผ่าน → hydrocele จาก lymphatic ถูกผูก""","""ทารกชายถุงอัณฑะสองข้างบวมส่องไฟผ่านตั้งแต่แรกเกิด ขนาดคงที่ → congenital non-communicating hydrocele เฝ้าดู""","""เด็กชาย hydrocele ที่ต้องผ่า → ผ่านแผลขาหนีบ ผูกตัด processus vaginalis ไม่เจาะดูดหรือฉีดสารให้ผนังติด"""]
Q["22"]["wrong"]["A"]="""น้ำในผนังถุงอัณฑะ (ใต้ผิวหนังและ dartos) คือ scrotal wall edema — คลำอัณฑะได้ปกติ ไม่ได้อยู่ใน tunica vaginalis · จะถูกถ้าเด็กชาย 6 ปีถุงอัณฑะสองข้างบวมแดงเฉียบพลัน เจ็บเล็กน้อย อัณฑะปกติ (acute idiopathic scrotal edema)"""
Q["22"]["wrong"]["C"]="""น้ำใต้ tunica albuginea อยู่ในเนื้ออัณฑะ เช่น intratesticular cyst ไม่ใช่น้ำล้อมรอบอัณฑะ · จะถูกถ้าเด็กชาย 10 ปีคลำอัณฑะได้ขนาดปกติ ไม่มีก้อนนอกอัณฑะ แต่ US พบ simple cyst เล็กในเนื้ออัณฑะ ผนังบาง ไม่มี solid part"""
Q["22"]["wrong"]["D"]="""หลอดเลือดดำ pampiniform ขยายคือ varicocele — คลำเหมือนถุงหนอนเหนืออัณฑะ ใหญ่ขึ้นตอนยืน ยุบตอนนอน ไม่ส่องไฟ พบในวัยรุ่น · จะถูกถ้าเด็กชาย 14 ปีมีก้อนนุ่มเหมือนถุงหนอนเหนืออัณฑะซ้าย ชัดขึ้นเมื่อยืนเบ่ง หายไปเมื่อนอนราบ"""
Q["22"]["wrong"]["E"]="""ท่อ efferent ductules ที่หัว epididymis ขยายคือ spermatocele/ epididymal cyst — ก้อนกลมเล็ก<b>แยก</b>จากอัณฑะ ไม่ได้ล้อมอัณฑะ · จะถูกถ้าวัยรุ่น 16 ปีคลำได้ก้อนกลม 1 cm ส่องไฟผ่านที่หัว epididymis แยกจากอัณฑะที่คลำได้ปกติ"""
Q["23"]["why"]=_rr(Q["23"]["why"],[(" · ในเด็กหญิงภาวะเดียวกันเป็นถุงน้ำตามแนว round ligament ในช่องขาหนีบ",""),("การจัดการเหมือน hydrocele ทั่วไป: ","การจัดการ: ")])
Q["23"]["opinion"]="""เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ก้อน cystic บน cord ที่คลำอัณฑะแยกได้และ get above ได้ ตรงสไลด์หน้า 12 และ Holcomb 2020 · ลายมือไฟล์ 79 หน้า 12 อธิบายกลไก "จาก. ^ middle patent processus." ตรงกับตำรา · "spermatid cord" ในลายมือคือสะกดผิดของ spermatic cord"""
Q["23"]["variants"]=["""เด็กชาย 18 เดือนก้อน cystic บน cord เช้าเล็ก เย็นใหญ่ → funicular hydrocele ปลายบนยังต่อช่องท้อง จัดการแบบ communicating""","""เด็กชาย 3 ปีก้อน cystic บน cord ขนาดคงที่ 1 ปีครึ่ง → ผ่าผ่านขาหนีบ ตัดถุงและผูก processus ที่ deep ring""","""เด็กหญิง 4 ปีก้อนนุ่มส่องไฟผ่านในขาหนีบ ขนาดคงที่ → ถุงน้ำใน processus vaginalis ตามแนว round ligament""","""เด็กชาย 2 ปีก้อนเหนืออัณฑะส่องไฟไม่ผ่านและแข็งขึ้นเร็ว → US ทันที ไม่เฝ้าดูแบบ hydrocele"""]
Q["23"]["wrong"]["B"]="""Vaginal hydrocele น้ำอยู่ใน tunica vaginalis <b>รอบอัณฑะ</b> มักคลำอัณฑะแยกจากถุงน้ำไม่ได้ ไม่ได้อยู่เหนืออัณฑะบน cord · จะถูกถ้าทารก 5 เดือนถุงอัณฑะขวาโตขนาดเท่าเดิมทั้งวัน ส่องไฟผ่าน get above ได้ คลำอัณฑะแยกจากถุงน้ำไม่ได้"""
Q["23"]["wrong"]["C"]="""Incarcerated hernia ก้อนต่อถึง internal ring จึง <b>get above ไม่ได้</b> ตึงเจ็บ ร้องกวนหรืออาเจียน — โจทย์ไม่เจ็บ get above ได้ เป็นมา 3 เดือน · จะถูกถ้าทารก 5 เดือนมีก้อนขาหนีบลงถุงอัณฑะดันไม่กลับมา 3 ชม. ร้องกวน ขอบบนต่อเข้าช่องขาหนีบ"""
Q["23"]["wrong"]["D"]="""ต่อมน้ำเหลืองขาหนีบอยู่ใต้ inguinal ligament เป็นก้อน solid ไม่ส่องไฟ ไม่เลื่อนตามเมื่อดึงอัณฑะ มักมีแผลติดเชื้อที่ขาหรือฝีเย็บ · จะถูกถ้าเด็ก 3 ปีมีแผลติดเชื้อที่เท้าขวาแล้วคลำได้ก้อนเล็กเจ็บเล็กน้อยหลายก้อนใต้ inguinal ligament"""
Q["23"]["wrong"]["E"]="""Paratesticular rhabdomyosarcoma เป็นก้อน <b>solid</b> แข็ง โตเร็ว ไม่ส่องไฟ จาก cord หรือ epididymis · จะถูกถ้าเด็ก 4 ปีมีก้อนแข็งไม่เจ็บเหนืออัณฑะโตเร็วในไม่กี่สัปดาห์ ส่องไฟไม่ผ่าน US เป็น solid vascular mass แยกจากอัณฑะ"""
Q["21"]["variants"]=["""เด็กหญิง 2 เดือนก้อนแข็งเล็กในแคมใหญ่ดันไม่กลับ ไม่เจ็บ → รังไข่ในถุง hernia ผ่าภายในไม่กี่วัน เพราะรังไข่บิดได้""","""ทารกหลัง taxis สำเร็จ 6 ชม. ถ่ายเป็นเลือด ท้องอืด กดเจ็บทั่วท้อง → สงสัยดันลำไส้ขาดเลือดกลับ ผ่าตัดสำรวจด่วน""","""ทารก incarcerated hernia ไม่มี sign ขาดเลือด แต่ taxis หลัง sedation ไม่สำเร็จ → ผ่าเร่งด่วน ไม่ดันซ้ำหลายรอบ""","""ผ่า strangulated hernia พบอัณฑะคล้ำแต่ไม่เน่าชัด → ส่วนใหญ่เก็บไว้ ติดตามขนาดระยะยาว"""]
Q["22"]["variants"]=["""วัยรุ่น 17 ปีมี hydrocele เกิดใหม่ไม่กี่สัปดาห์ ตึงจนคลำอัณฑะไม่ได้ → US หา tumor หรือ torsion (reactive hydrocele)""","""วัยรุ่น 15 ปีหลังผูกหลอดเลือดดำรักษา varicocele ถุงอัณฑะบวมส่องไฟผ่าน → hydrocele จาก lymphatic ถูกผูก""","""ทารกชายถุงอัณฑะสองข้างบวมส่องไฟผ่านตั้งแต่แรกเกิด ขนาดคงที่ → congenital non-communicating hydrocele เฝ้าดู""","""เด็กชาย hydrocele ที่ต้องผ่า → ผ่านแผลขาหนีบ ผูกตัด processus vaginalis ไม่เจาะดูดหรือฉีด sclerosant"""]
Q["24"]["why"]=_rr(Q["24"]["why"],[(" (ไม่เจาะดูดหรือฉีด sclerosant)",""),("ลุกนั่ง เล่น ร้อง ความดันในท้องและแรงโน้มถ่วงดันน้ำลงถุง เย็นโตตึง","ลุกเล่น ร้อง น้ำไหลลงถุง เย็นโตตึง")])
Q["24"]["opinion"]="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ขนาดเปลี่ยนตามเวลาโดยไม่มีลำไส้ลงมา ตรงกับภาพสไลด์หน้า 13 และลายมือไฟล์ 79 "ใหญ่ไม่พอให้ IIH เกิด" · EAU/ESPU 2025 ให้เฝ้าดูใน 12–24 เดือนแรกถ้าไม่สงสัย hernia · ลายมือไฟล์ 78 หน้า 12 "ไว้บอก management" คือเหตุที่ต้องแยกชนิด"""
Q["24"]["variants"]=["""ทารก 6 เดือนถุงอัณฑะเช้าแฟบเย็นโต วันหนึ่งมีก้อนโผล่ที่ขาหนีบตอนร้อง ดันกลับมีเสียงลำไส้ → กลายเป็น hernia นัด herniotomy เร็ว""","""เด็กชาย 3 ปีถุงอัณฑะยังเช้าแฟบเย็นโต → communicating hydrocele เกิน 2 ปี ผูกตัด processus ผ่านแผลขาหนีบ""","""เด็กชาย 2 ปีหลังใส่ VP shunt ถุงอัณฑะขวาโตขึ้นเรื่อย ๆ ส่องไฟผ่าน → CSF ไหลลงทาง processus ที่เปิด ผูกตัดผ่านขาหนีบ""","""เจาะดูดน้ำ communicating hydrocele ในเด็กเล็ก → น้ำกลับมาเพราะทางเปิดยังอยู่ และเสี่ยงติดเชื้อ"""]
Q["24"]["wrong"]["A"]="""Non-communicating hydrocele ส่วนบนปิดแล้ว น้ำไม่มีทางไหลกลับ ขนาดจึง<b>คงที่</b>ทั้งวัน บีบไม่ยุบ — ไม่อธิบายถุงที่เช้าแฟบเย็นโต · จะถูกถ้าทารก 3 เดือนมีถุงอัณฑะบวมขนาดเท่าเดิมทั้งตอนตื่นและตอนหลับ บีบไม่ยุบ ส่องไฟผ่าน get above ได้"""
Q["24"]["wrong"]["B"]="""Encysted hydrocele of the cord เป็นถุงน้ำกลาง cord ปลายบนล่างปิด อยู่<b>เหนือ</b>อัณฑะ ขนาดคงที่ — ไม่ล้อมอัณฑะและไม่เปลี่ยนในวัน · จะถูกถ้าเด็ก 2 ปีมีก้อนกลมรี cystic บน cord เหนือถุงอัณฑะ อัณฑะคลำแยกได้ข้างล่าง ขนาดไม่เปลี่ยนหลายเดือน"""
Q["24"]["wrong"]["D"]="""Reducible hernia มีลำไส้ลงทางรูกว้าง ก้อน<b>โผล่ทันที</b>ตอนร้อง ดันกลับเร็วมี gurgle และ get above ไม่ได้ · จะถูกถ้าทารก 3 เดือนมีก้อนขาหนีบลงถุงอัณฑะโผล่ทุกครั้งที่ร้อง ยุบเองตอนหลับ ขอบบนต่อเข้าช่องขาหนีบ ดันกลับเร็วมีเสียงลำไส้"""
Q["24"]["wrong"]["E"]="""Varicocele คือหลอดเลือดดำ pampiniform ขยาย คลำเหมือนถุงหนอน ใหญ่ขึ้นตอนยืน ส่องไฟไม่ผ่าน พบในวัยรุ่นข้างซ้าย ไม่ใช่ทารก · จะถูกถ้าเด็กชาย 14 ปีคลำได้ก้อนนุ่มเหมือนถุงหนอนเหนืออัณฑะซ้าย ชัดตอนยืนเบ่ง ยุบเมื่อนอนราบ"""
Q["25"]["why"]=_rr(Q["25"]["why"],[("ปกติปิดเป็นแถบพังผืดช่วงปลายการตั้งครรภ์ถึงขวบปีแรก ","ปกติปิดเป็นแถบพังผืด ")])
Q["25"]["opinion"]="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ภาพ 4 ช่องสไลด์หน้า 13 เรียงตามขนาดทางเปิด และลายมือไฟล์ 79 หน้า 15 "(pathophysio มันเหมือนกัน)" ตรงกับ Holcomb 2020 · ลายมือไฟล์ 78 หน้า 15 "บางทีแยกกับ communicating hydrocele ไม่ได้" สะท้อนว่าสองภาวะซ้อนกันได้"""
Q["25"]["variants"]=["""เด็กหญิง 2 ปีก้อนนุ่มที่แคมใหญ่ขวาโผล่ตอนร้อง → indirect hernia ผ่าน PPV ตามแนว round ligament ผูกตัดถุงแบบเด็กชาย""","""ทารกทำ peritoneal dialysis แล้วถุงอัณฑะโตขึ้นเรื่อย ๆ → น้ำยาไหลลงทาง PPV ปิด processus ก่อนล้างต่อ""","""แฝดชายของทารกที่เพิ่งผ่า hernia ขาหนีบปกติ → ไม่ผ่าป้องกัน แต่สอนพ่อแม่สังเกตก้อน เพราะเสี่ยงสูงกว่าเด็กทั่วไป""","""ทารกเกิด 30 สัปดาห์มี hernia ขวา → โอกาส PPV และ hernia ข้างซ้ายสูงกว่าทารกครบกำหนด"""]
Q["25"]["wrong"]["A"]="""Transversalis fascia อ่อนใน Hesselbach triangle medial ต่อ IEV คือกลไกของ <b>direct</b> hernia แบบ acquired ในผู้ใหญ่ · จะถูกถ้าชายพี่น้อง 2 คนอายุ 65 และ 68 ปี ทำงานยกของหนัก ต่างมีก้อนกลมขาหนีบ medial ต่อ IEV ไม่ลงถุงอัณฑะ"""
Q["25"]["wrong"]["B"]="""น้ำสร้างมากกว่าดูดซึมของ tunica vaginalis คือกลไกของ hydrocele ผู้ใหญ่และ reactive hydrocele — ไม่อธิบาย hernia · จะถูกถ้าชาย 55 ปีมี hydrocele สองข้างค่อย ๆ โตตอนผู้ใหญ่ ขนาดคงที่ processus ปิดสนิท และ US อัณฑะปกติ"""
Q["25"]["wrong"]["C"]="""Gubernaculum เกาะผิดที่ทำให้อัณฑะอยู่นอกแนวลงปกติ = <b>ectopic testis</b> ไม่ใช่กลไกของ hydrocele หรือ hernia · จะถูกถ้าเด็กชาย 1 ปีมีอัณฑะข้างหนึ่งคลำได้ที่ perineum และอีกข้างที่ superficial inguinal pouch ถุงอัณฑะว่างทั้งสองข้าง"""
Q["25"]["wrong"]["E"]="""Lymphatic อุดตันทำให้ hydrocele แบบ secondary เช่น filariasis หรือหลังผ่าตัด varicocele ที่ผูก lymphatic ไม่ทำให้เกิด hernia · จะถูกถ้าชายจากพื้นที่ระบาดพยาธิฟิลาเรียมี hydrocele ใหญ่ร่วมกับ lymphedema ของถุงอัณฑะและขา"""
Q["26"]["why"]=_rr(Q["26"]["why"],[(" · hydrocele ที่เกิดใหม่ในเด็กโตต้องหาสาเหตุ (tumor, torsion, epididymitis, trauma)","")])
Q["26"]["opinion"]="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ภาพช่องที่ 2 สไลด์หน้า 13 และลายมือไฟล์ 79 "obliterate แล้ว" หน้า 15 ให้ most subsides within the first year of life · EAU/ESPU 2025 ใช้กรอบ 12–24 เดือนก่อนพิจารณาผ่า ตรงกับ "เกิน 2 yrs ต้องผ่า" ในลายมือไฟล์ 79 หน้า 15"""
Q["26"]["wrong"]["A"]="""PPV ที่กว้างจนลำไส้ลงได้คือ indirect hernia — ก้อนโผล่ตอนร้อง ดันกลับมีเสียงลำไส้ get above ไม่ได้ · จะถูกถ้าทารก 2 เดือนมีก้อนขาหนีบลงถุงอัณฑะโผล่ตอนร้อง ยุบตอนหลับ ขอบบนต่อเข้าช่องขาหนีบ ดันกลับมีเสียงลำไส้"""
Q["26"]["wrong"]["C"]="""Processus ส่วนกลางค้างโดยปลายบนล่างปิดคือ encysted hydrocele of the cord — ก้อนอยู่<b>เหนือ</b>อัณฑะที่คลำแยกได้ · จะถูกถ้าเด็ก 2 ปีมีก้อนกลมรี cystic เหนือถุงอัณฑะ เลื่อนตามเมื่อดึงอัณฑะ อัณฑะคลำแยกได้ข้างล่าง ขนาดคงที่"""
Q["26"]["wrong"]["E"]="""Reactive hydrocele จาก tumor เป็นสาเหตุ secondary ในเด็กโตหรือวัยรุ่นที่ hydrocele เกิดใหม่ ไม่ใช่ทารกที่บวมตั้งแต่แรกเกิด · จะถูกถ้าเด็กชาย 2 ปีมี hydrocele เกิดใหม่ร่วมกับอัณฑะข้างนั้นโตแข็ง US พบ solid mass และ AFP สูง"""
Q["22"]["variants"]=["""วัยรุ่น 17 ปีมี hydrocele เกิดใหม่ไม่กี่สัปดาห์ ตึงจนคลำอัณฑะไม่ได้ → US หา tumor หรือ torsion (reactive hydrocele)""","""วัยรุ่น 15 ปีหลังผ่า varicocele ถุงอัณฑะบวมส่องไฟผ่าน → hydrocele จาก lymphatic ถูกผูก""","""ทารกชายถุงอัณฑะสองข้างบวมส่องไฟผ่านตั้งแต่แรกเกิด ขนาดคงที่ → congenital non-communicating hydrocele เฝ้าดู""","""เด็กชาย hydrocele ที่ต้องผ่า → ผ่านแผลขาหนีบ ผูกตัด processus vaginalis ไม่เจาะดูดหรือฉีด sclerosant"""]
Q["24"]["variants"]=["""ทารก 6 เดือนถุงอัณฑะเช้าแฟบเย็นโต วันหนึ่งก้อนโผล่ที่ขาหนีบตอนร้อง มีเสียงลำไส้ → กลายเป็น hernia นัด herniotomy เร็ว""","""เด็กชาย 3 ปีถุงอัณฑะยังเช้าแฟบเย็นโต → communicating hydrocele เกิน 2 ปี ผูกตัด processus ผ่านแผลขาหนีบ""","""เด็กชาย 2 ปีหลังใส่ VP shunt ถุงอัณฑะโตขึ้นเรื่อย ๆ → CSF ไหลลงทาง processus ที่เปิด ผูกตัดผ่านขาหนีบ""","""เจาะดูดน้ำ communicating hydrocele ในเด็กเล็ก → น้ำกลับมาเพราะทางเปิดยังอยู่ และเสี่ยงติดเชื้อ"""]
Q["27"]["why"]=_rr(Q["27"]["why"],[("(J Ultrasound Med 2024 ออนไลน์ พ.ย. 2023)","(J Ultrasound Med 2024)"),("ข้อมูลที่ใช้: US เห็นถุง anechoic แยกจากอัณฑะ ไม่มี peristalsis ไม่มีทางต่อ และขนาดไม่เปลี่ยนเมื่อเบ่ง","US เห็นถุง anechoic แยกจากอัณฑะ ไม่มีทางต่อ ขนาดไม่เปลี่ยนเมื่อเบ่ง"),("การรักษาเหมือน hydrocele: เล็กและไม่มีอาการเฝ้าดู","การรักษา: เล็กไม่มีอาการเฝ้าดู"),("ความสำคัญทางคลินิกคือก้อนนี้","สำคัญเพราะก้อนนี้")])
Q["27"]["opinion"]="""เห็นด้วยกับคำตอบ B ความมั่นใจปานกลาง-สูง — ปลายบนและล่างปิดคือนิยาม encysted hydrocele of the cord ตาม Holcomb 2020 ตรงกับภาพ Type 7 สไลด์หน้า 14 · สไลด์เป็นแผนภาพจากบทความทบทวน ไม่มีชื่อ type โจทย์จึงถามชื่อทางคลินิก · ยังไม่ใช่การจำแนกมาตรฐานของ EAU/ESPU"""
Q["27"]["wrong"]["A"]="""Funicular hydrocele คือ processus ส่วนบน<b>ยังเปิด</b>ต่อช่องท้อง ปลายล่างปิด น้ำเข้าออกได้ ขนาดเปลี่ยน · จะถูกถ้าเด็ก 18 เดือนมีก้อน cystic บน cord ที่ US เห็นต่อเข้าช่องท้องที่ internal ring ปลายล่างปิดเหนืออัณฑะ ก้อนโตขึ้นเมื่อเบ่ง"""
Q["27"]["wrong"]["C"]="""Communicating hydrocele มีน้ำ<b>ล้อมอัณฑะ</b>ใน tunica vaginalis และทางน้ำเล็กต่อขึ้นช่องท้อง ไม่ใช่ถุงแยกกลาง cord · จะถูกถ้าทารก 9 เดือนมีถุงน้ำรอบอัณฑะที่เช้าเล็กเย็นใหญ่ US เห็นทางน้ำเล็ก ๆ จาก internal ring ลงถึงถุงน้ำรอบอัณฑะ"""
Q["27"]["wrong"]["D"]="""Abdominoscrotal hydrocele คือ hydrocele ใหญ่ที่ขยายจากถุงอัณฑะผ่านช่องขาหนีบเข้าอุ้งเชิงกรานเป็นรูปดัมเบล ต้องผ่าตัด · จะถูกถ้าทารก 6 เดือนมี hydrocele ใหญ่ตึง กดที่ถุงอัณฑะแล้วคลำได้ก้อนโป่งในท้องน้อยเหนือ inguinal ligament"""
Q["27"]["wrong"]["E"]="""Incomplete hernia sac คือถุง hernia ค้างในช่องขาหนีบไม่ถึงถุงอัณฑะ ต่อกับช่องท้อง จึงโผล่ตอนร้องและ get above ไม่ได้ · จะถูกถ้าทารก 3 เดือนมีก้อนนุ่มในช่องขาหนีบโผล่ตอนร้อง ไม่ลงถุงอัณฑะ US เห็นขดลำไส้ขยับในถุงที่ต่อช่องท้อง"""
Q["28"]["why"]=_rr(Q["28"]["why"],[("ทำในห้องมืด ใช้ไฟฉายแนบด้านหลังหรือด้านล่างถุงอัณฑะ","ห้องมืด ไฟฉายแนบหลังถุงอัณฑะ")])
Q["28"]["opinion"]="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ไม่เจ็บและส่องไฟผ่านทั้งถุงตรงสไลด์หน้า 15–16 · ลายมือไฟล์ 78 หน้า 16 เติม "can get above mass" และ "cystic consistency" ช่วยแยกจาก hernia · Holcomb 2020 เตือนว่าลำไส้ทารกส่องไฟผ่านได้ จึงไม่ใช้การส่องไฟอย่างเดียว"""
Q["28"]["variants"]=["""ทารก 3 เดือนถุงอัณฑะบวมไม่เจ็บ ส่องไฟผ่านแต่มีเงาทึบตรงอัณฑะ → ปกติของ hydrocele เพราะอัณฑะเป็น solid""",Q["28"]["variants"][1],Q["28"]["variants"][2],Q["28"]["variants"][3]]
Q["28"]["wrong"]["A"]="""Testicular torsion มาด้วย<b>ปวด</b>อัณฑะเฉียบพลัน อัณฑะอยู่สูงแนวขวาง reflex หาย และส่องไฟไม่ผ่าน · จะถูกถ้าเด็กชาย 13 ปีปวดอัณฑะซ้ายรุนแรงทันทีขณะหลับ อาเจียน อัณฑะซ้ายอยู่สูงแนวขวาง cremasteric reflex หาย"""
Q["28"]["wrong"]["B"]="""Incarcerated hernia มีลำไส้ติดค้างในถุงที่ต่อถึง internal ring เด็ก<b>ร้องกวนเจ็บ</b> get above ไม่ได้ ลำไส้บวมมักทึบแสง · จะถูกถ้าทารก 5 เดือนมีก้อนขาหนีบลงถุงอัณฑะดันไม่กลับมา 3 ชม. ร้องกวน อาเจียน ขอบบนต่อเข้าช่องขาหนีบ"""
Q["28"]["wrong"]["C"]="""Yolk sac tumor เป็นมะเร็งอัณฑะที่พบบ่อยสุดในเด็กก่อนวัยรุ่น อัณฑะโตแข็ง ไม่เจ็บ แต่ <b>solid ทึบแสง</b> และ AFP สูง · จะถูกถ้าเด็กชาย 18 เดือนมีอัณฑะขวาโตแข็งไม่เจ็บค่อย ๆ โตใน 2 เดือน ส่องไฟไม่ผ่าน AFP สูงเกินค่าปกติตามอายุ"""
Q["29"]["opinion"]="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงกับลายมือไฟล์ 78 สไลด์หน้า 16 ที่เขียนสามข้อนี้ และลายมือไฟล์ 79 หน้า 9 "get above mass ไม่ได้" ของ hernia เป็นด้านตรงข้าม · Holcomb 2020 ใช้เกณฑ์เดียวกัน แต่เตือนว่าในทารกคลำขอบบนอาจยากและส่องไฟไม่แยก hernia ได้ 100%"""
Q["29"]["wrong"]["B"]="""Get above ได้ แต่แข็ง ไม่เจ็บ ส่องไฟไม่ผ่าน คือชุดของ <b>testicular tumor</b> เช่น yolk sac tumor — ก้อนในโจทย์เป็นตั้งแต่เกิดและน้ำล้อมอัณฑะ · จะถูกถ้าเด็กชาย 18 เดือนมีอัณฑะขวาโตแข็งไม่เจ็บค่อย ๆ โตใน 2 เดือน และ AFP สูง"""
Q["30"]["opinion"]="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — Holcomb 2020 ระบุว่าการส่องไฟไม่แยก hernia ในทารก สไลด์หน้า 15 ให้ผ่าเร็วเมื่อ inguinal hernia cannot be excluded ลายมือไฟล์ 78 "บางทีแยกกับ communicating hydrocele ไม่ได้" · สไลด์หน้า 16 มีเพียงภาพส่องไฟผ่าน ไม่เตือนข้อนี้"""
Q["30"]["wrong"]["B"]="""Communicating hydrocele ขนาดเปลี่ยน<b>ช้า ๆ ในวัน</b> (เช้าเล็ก เย็นใหญ่) และ get above ได้ ไม่ใช่ก้อนที่โผล่ทันทีตอนร้อง · จะถูกถ้าทารก 8 เดือนมีถุงอัณฑะเช้าแฟบเย็นโต get above ได้ ไม่เคยมีก้อนโผล่ที่ขาหนีบ และน้ำเข้าออกไม่มาก"""
save(Q, OUT)
