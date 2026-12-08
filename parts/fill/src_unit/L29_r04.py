import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l29_common import mk, save
OUT='parts/fill/l29_r04.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}
G15="EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles"

mk(Q, 31, [15],
 stem="A 3-month-old boy has a painless, soft, transilluminating right scrotal swelling since birth. Best management?",
 opts=["Inguinal herniotomy within two weeks",
       "Needle aspiration of the fluid",
       "Scrotal ultrasound and serum AFP",
       "Scrotal hydrocelectomy with eversion of the tunica",
       "Observe, reviewing every three to six months"],
 interp="ทารก 3 เดือน ถุงอัณฑะบวม<b>ไม่เจ็บ</b> นุ่ม ส่องไฟผ่าน เป็นตั้งแต่เกิด = congenital hydrocele ไม่มีอาการ → ถามการจัดการ ต้องใช้ natural history ว่าส่วนใหญ่หายเองในขวบปีแรก",
 why="Congenital hydrocele เกิดจาก<b>processus vaginalis ยังปิดไม่สนิท</b> (เปิดอยู่ 80–94% ของทารกแรกเกิด) ช่องมักเล็กจนผ่านได้แค่น้ำ และส่วนใหญ่<b>ปิดเองต่อในขวบปีแรก</b> — EAU/ESPU 2025: หายเอง <b>92% ถ้าอายุ &lt;1 ปี</b> เหลือ 43% เมื่อ &gt;3 ปี จึงให้<b>เฝ้าดูอย่างน้อย 12 เดือน</b> · ทำ: ยืนยันว่าเป็น hydrocele (ไม่เจ็บ ส่องไฟผ่าน get above ได้ คลำอัณฑะได้) แล้ว<b>นัดทุก 3–6 เดือน</b> สอนให้กลับทันทีถ้า<b>ใหญ่ขึ้นหรือตึง</b> หรือมีก้อนโผล่ถึงขาหนีบ · US ทำเมื่อไม่แน่ใจลักษณะก้อน ไม่ใช่ routine · <b>ห้ามเจาะดูดหรือ sclerotherapy</b> เพราะน้ำกลับผ่าน processus และเสี่ยง chemical peritonitis · สไลด์หน้า 15 <b>\"most subsides within the first year of life, managed by follow-up every 3-6 months\"</b> และลายมือไฟล์ 79 <b>\"F/U q 3 mo / พร้อมฉีด vaccine.\"</b>",
 wrong={
  "A":"Herniotomy เร็วคือการรักษา <b>inguinal hernia</b> ทารก ซึ่งไม่หายเองและเสี่ยง incarceration สูงในขวบปีแรก — ก้อนในโจทย์ส่องไฟผ่าน ไม่มีลำไส้ · จะถูกถ้าทารก 3 เดือนมีก้อนขาหนีบขวาโผล่เวลาร้อง ดันกลับเข้าท้องได้ ส่องไฟไม่สว่าง",
  "B":"เจาะดูดในเด็กน้ำกลับมาเร็วเพราะ processus ยังเปิด เสี่ยงติดเชื้อ เลือดออก และแทงโดนลำไส้ถ้ามี hernia ร่วม · จะถูกถ้าชาย 85 ปีมี hydrocele ใหญ่จนเดินลำบาก แต่โรคหัวใจรุนแรงจนดมยาไม่ได้ จึงเจาะดูดร่วม sclerotherapy",
  "C":"US ร่วม AFP ใช้เมื่อสงสัย<b>เนื้องอกอัณฑะ</b> ที่คลำได้ก้อน solid แข็ง ส่องไฟไม่ผ่าน — hydrocele ที่คลำอัณฑะได้ปกติไม่ต้องตรวจเพิ่ม · จะถูกถ้าเด็กชาย 14 เดือนมีอัณฑะซ้ายโตแข็งไม่เจ็บ ค่อย ๆ โตใน 2 เดือน ส่องไฟไม่ผ่าน",
  "D":"ผ่าทางถุงอัณฑะพลิก tunica (Jaboulay) ใช้กับ <b>acquired non-communicating hydrocele</b> วัยรุ่น/ผู้ใหญ่ ไม่ใช่ทารกที่ processus ยังเปิดและหายเองได้สูง · จะถูกถ้าชาย 40 ปีมี hydrocele ซ้ายโตช้า ๆ มา 1 ปี รบกวนชีวิต US อัณฑะปกติ",
 },
 trap="เห็นถุงอัณฑะโตในทารกแล้วรีบผ่าแบบ hernia หรือส่ง US ทุกราย — ตัวแยก: ไม่เจ็บ ส่องไฟผ่าน get above ได้ อายุ &lt;1 ปี ไม่ใหญ่ขึ้น = เฝ้าดูทุก 3–6 เดือน",
 summary=["Congenital hydrocele อายุ &lt;1 ปี ไม่มีอาการ → <b>observe</b> นัดทุก 3–6 เดือน",
  "กลไก: processus vaginalis ยังเปิด (80–94% ของทารกแรกเกิด) ช่องเล็กผ่านได้แค่น้ำ",
  "หายเอง 92% ถ้า &lt;1 ปี · เหลือ 43% เมื่อ &gt;3 ปี (EAU/ESPU 2025)",
  "ใหญ่ขึ้นหรือตึง → urgent evaluation · persist เกิน 1–2 ปี → ผ่าตัด",
  "ห้ามเจาะดูดหรือ sclerotherapy ในเด็ก: เป็นซ้ำ + chemical peritonitis",
  "ลายมือไฟล์ 79: \"F/U q 3 mo / พร้อมฉีด vaccine.\" = ใช้นัดวัคซีนเป็นนัดตรวจ"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงกับสไลด์หน้า 15 (F/U ทุก 3–6 เดือนในขวบปีแรก) และ EAU/ESPU 2025 ที่ให้เฝ้าดูอย่างน้อย 12 เดือนเพราะหายเอง 92% · ลายมือไฟล์ 79 ย่อเป็นนัดทุก 3 เดือนพร้อมวัคซีน เป็นวิธีปฏิบัติที่สะดวกและไม่ขัด guideline",
 mnemonic="<b>'ขวบปีแรก รอได้ — นัดพร้อมวัคซีน'</b>",
 guide=G15,
 variants=["ทารกแรกเกิดมี hydrocele สองข้าง ตึงเล็กน้อยแต่ไม่โตขึ้น → ยังเฝ้าดู นัดตรวจซ้ำ ไม่ผ่าในช่วงแรกเกิด",
  "ทารก 5 เดือน hydrocele ตึงจนคลำอัณฑะไม่ได้และส่องไฟไม่ชัด → scrotal US ยืนยันน้ำและดูอัณฑะก่อนตัดสินใจ",
  "ทารก 2 เดือนมีก้อนน้ำรูปไข่ในช่องขาหนีบ แยกจากอัณฑะ ส่องไฟผ่าน ขยับตาม spermatic cord → hydrocele of the cord เฝ้าดูในขวบปีแรกเช่นกัน"])

mk(Q, 32, [15],
 stem="A 2.5-year-old boy has had a painless left scrotal swelling since infancy. It transilluminates, has not decreased over serial visits, and the testis is palpable and normal. There is no groin bulge with crying. What is the most appropriate management?",
 opts=["Continue observing until the age of five years",
       "Aspiration followed by sclerotherapy",
       "Inguinal ligation of the processus vaginalis",
       "Scrotal eversion of the tunica vaginalis",
       "Emergency scrotal exploration tonight"],
 interp="เด็ก 2½ ปี hydrocele ตั้งแต่ทารก ไม่เล็กลงหลายนัด อัณฑะปกติ = congenital hydrocele ที่<b>persist เกิน 1–2 ปี</b> → ถามการจัดการ ต้องรู้ว่าต้องผ่าแล้ว และผ่าวิธีไหนในเด็ก",
 why="Hydrocele เด็กเกือบทั้งหมดเป็น<b>communicating</b> (processus vaginalis ยังเปิด) โอกาสปิดเองลดตามอายุ (EAU/ESPU 2025: 92% ถ้า &lt;1 ปี เหลือ 43% ถ้า &gt;3 ปี) เมื่อ<b>ยังอยู่เกิน 1–2 ปี</b>จึงผ่าตัด · วิธีมาตรฐาน: <b>แผลขาหนีบ แยกแล้วผูก processus vaginalis ที่ internal ring (high ligation)</b> เหมือน herniotomy เปิดปลายถุงทิ้งไว้ ไม่ต้องตัด tunica · ทำ laparoscopy ได้ · <b>ไม่ใช้ scrotal approach</b> แบบผู้ใหญ่เพราะไม่ปิดรูต้นเหตุ และ<b>ห้าม sclerotherapy</b> (สารเข้าช่องท้อง → chemical peritonitis) · แจ้งภาวะแทรกซ้อน: บาดเจ็บ vas/vessels, recurrence, iatrogenic UDT · สไลด์หน้า 15 <b>\"Consider surgery if the hydrocele persists beyond 1-2 years of life\"</b> และลายมือไฟล์ 79 <b>\"เกิน 2 yrs ต้องผ่า\"</b>",
 wrong={
  "A":"รอถึง 5 ปีเป็นเกณฑ์ของ <b>umbilical hernia</b> ที่ fascia ยังปิดเองได้ถึง 4–5 ปี — hydrocele 2½ ปีที่ไม่เล็กลงเลยมีโอกาสหายต่ำแล้ว · จะถูกถ้าเด็ก 3 ปีมีสะดือจุ่นนุ่มดันกลับได้ ไม่มีอาการ ขอบ fascia 1 cm",
  "B":"Sclerotherapy ใช้กับ hydrocele ผู้ใหญ่ที่ไม่ต่อช่องท้อง — ในเด็กสารไหลผ่าน processus เข้าช่องท้องเกิด <b>chemical peritonitis</b> EAU/ESPU จึงห้าม · จะถูกถ้าชาย 80 ปีมี hydrocele ใหญ่กลับเป็นซ้ำ ไม่ต่อช่องท้อง โรคร่วมมากจนไม่เหมาะผ่าตัด",
  "D":"Jaboulay/Lord ผ่าทางถุงอัณฑะจัดการแค่ถุงน้ำ ไม่ผูก processus จึงเหมาะกับ <b>acquired non-communicating hydrocele</b> · จะถูกถ้าชาย 16 ปีเกิด hydrocele ขวาหลังบาดเจ็บถุงอัณฑะ ยังอยู่หลังเฝ้าดู 9 เดือน US อัณฑะปกติ",
  "E":"ผ่าสำรวจฉุกเฉินใช้กับ<b>testicular torsion</b> ที่ปวดเฉียบพลัน อัณฑะสูงแนวขวาง cremasteric reflex หาย — hydrocele ไม่เจ็บเป็นมานานผ่าแบบ elective · จะถูกถ้าเด็กชาย 12 ปีปวดอัณฑะซ้ายรุนแรงทันที 3 ชม. อาเจียน อัณฑะซ้ายอยู่สูงแนวขวาง",
 },
 trap="จำว่า 'hydrocele หายเองได้' แล้วรอต่อ หรือเลือก scrotal approach แบบผู้ใหญ่ — เด็ก = communicating ต้องผูก processus ทางขาหนีบ และเลย 2 ปีแล้วหายเองน้อย",
 summary=["Hydrocele <b>persist เกิน 1–2 ปี</b> → ผ่าตัด elective",
  "วิธี: <b>inguinal approach + high ligation ของ processus vaginalis</b> (เหมือน herniotomy) · laparoscopy ได้",
  "ปลายถุงเปิดทิ้งไว้ ไม่ต้องตัด tunica รอบอัณฑะ",
  "Scrotal approach (Lord/Jaboulay) = acquired non-communicating hydrocele วัยรุ่น/ผู้ใหญ่",
  "ห้าม aspiration/sclerotherapy ในเด็ก (chemical peritonitis, recurrence)",
  "ลายมือไฟล์ 79: \"เกิน 2 yrs ต้องผ่า\""],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 15 ให้ผ่าเมื่อ persist เกิน 1–2 ปี ตรงกับ EAU/ESPU 2025 ที่ให้เฝ้าดูอย่างน้อย 12 เดือนแล้วปิด processus vaginalis ที่ internal ring · สไลด์ไม่ได้บอกวิธีผ่า แต่ guideline ชัดว่าเด็กใช้ inguinal ligation ไม่ใช่ scrotal approach",
 mnemonic="<b>'เด็ก = ผูกรูที่ขาหนีบ · ผู้ใหญ่ = จัดการถุงที่อัณฑะ'</b>",
 guide=G15,
 variants=["เด็ก 3 ปี hydrocele สองข้างไม่หายตั้งแต่เกิด → ผูก processus ทั้งสองข้าง ทำ laparoscopy ได้",
  "เด็ก 2 ปีมีก้อนน้ำยาวจากถุงอัณฑะขึ้นไปในช่องท้องเหนือ internal ring (abdominoscrotal hydrocele) → ผ่าตัด ไม่เฝ้าดู",
  "เด็กหญิง 2 ปีมีก้อนน้ำส่องไฟผ่านที่ labia majora ไม่หายตั้งแต่ทารก → hydrocele of the canal of Nuck ผูก processus ทางขาหนีบ",
  "เด็ก 4 ปีหลังผูก processus แล้วถุงอัณฑะยังบวมน้ำเล็กน้อยใน 2 สัปดาห์ → น้ำค้างในปลายถุง ยุบเองได้ เฝ้าดู"])

mk(Q, 33, [15],
 stem="An 8-month-old boy has had a right hydrocele since birth. Over three weeks it has steadily enlarged and is now tense, making the testis difficult to palpate. He is feeding well, and there is no vomiting or tenderness. What is the most appropriate next step?",
 opts=["Reassure that it will resolve by the first birthday",
       "Needle aspiration to relieve the tension",
       "Urgent surgical evaluation for early repair",
       "Antibiotics for presumed epididymo-orchitis",
       "Plan elective repair after two years of age"],
 interp="Hydrocele ทารก 8 เดือนที่<b>ใหญ่ขึ้นเรื่อย ๆ และตึง</b> คลำอัณฑะยาก ไม่มีอาการลำไส้อุดตัน → ถามขั้นต่อไป ต้องใช้หลัก increase in size or pressure = urgent evaluation",
 why="Hydrocele ที่เฝ้าดูได้คือก้อน<b>นุ่ม ขนาดคงที่หรือเล็กลง</b> — ถ้า<b>ใหญ่ขึ้นเรื่อย ๆ หรือตึง</b> แปลว่า processus กว้างพอให้น้ำสะสมมากขึ้น รูขนาดนี้ให้ลำไส้หรือ omentum ลงได้ (<b>แยก inguinal hernia ไม่ได้</b>) และความดันในถุงอาจกด testis จึงต้อง<b>ให้ศัลยแพทย์เด็กประเมินเร่งด่วน</b>: get above ได้ไหม silk glove sign ลำไส้ในถุง ทำ US เมื่อคลำอัณฑะไม่ได้ แล้ว<b>ผ่าเร็ว (inguinal ligation)</b> ไม่ต้องรอครบ 1–2 ปี · ระหว่างรอสอน red flag ของ incarceration: ก้อนแข็งดันไม่กลับ ร้องกวน อาเจียน · การเจาะดูดไม่แก้รู · สไลด์หน้า 15 <b>\"Increase in size or pressure -&gt; Urgent evaluation\"</b> และลายมือไฟล์ 79 <b>\"↳ testicular atrophy ได้\"</b>",
 wrong={
  "A":"รอหายเองใช้กับ hydrocele ขวบปีแรกที่<b>ขนาดคงที่หรือเล็กลง</b> — ก้อนที่โตต่อเนื่องจนตึงไม่อยู่ใน natural history นั้น และอาจมี hernia ซ่อน · จะถูกถ้าทารก 8 เดือนมี hydrocele นุ่ม เล็กลงจากนัดก่อน ส่องไฟผ่าน คลำอัณฑะได้ปกติ",
  "B":"เจาะดูดยุบชั่วคราว แต่ processus ที่เปิดเติมน้ำกลับ เสี่ยงติดเชื้อ เลือดออก และแทงโดนลำไส้ถ้ามี hernia — ไม่ใช้ในเด็ก · จะถูกถ้าชาย 78 ปีมี hydrocele ตึงใหญ่ ต้องลดขนาดชั่วคราวเพราะโรคร่วมมากจนยังผ่าไม่ได้",
  "D":"Epididymo-orchitis มาด้วยถุงอัณฑะ<b>แดง ร้อน เจ็บ</b> มักมีไข้หรือ UTI ในทารกสัมพันธ์กับความผิดปกติทางเดินปัสสาวะ — ก้อนตึงไม่เจ็บไม่ใช่การอักเสบ · จะถูกถ้าทารก 4 เดือนมีไข้ UTI ถุงอัณฑะขวาแดงบวมเจ็บ US เห็น epididymis โตเลือดเลี้ยงเพิ่ม",
  "E":"นัดผ่าหลัง 2 ปีใช้กับ hydrocele ที่<b>ไม่มีอาการและไม่โตขึ้น</b>แต่ไม่หายเอง — ก้อนตึงที่โตเร็วต้องผ่าก่อน · จะถูกถ้าเด็ก 18 เดือนมี hydrocele นุ่มขนาดคงที่ ไม่เจ็บ ส่องไฟผ่าน ผู้ปกครองขอรอดูต่ออีกระยะ",
 },
 trap="เห็นอายุยังไม่ถึง 1 ขวบแล้วเลือก 'รอหายเอง' ตามกฎทั่วไป — ตัวเปลี่ยนการจัดการคือขนาดที่โตขึ้นหรือความตึง ซึ่งสไลด์ให้ urgent evaluation ไม่ใช่รอตามรอบ",
 summary=["Hydrocele <b>ใหญ่ขึ้นหรือตึง</b> = urgent evaluation → ผ่าเร็ว ไม่รอ 1–2 ปี",
  "เหตุผล: รูกว้าง → แยก hernia ไม่ได้ · ความดันกด testis → testicular atrophy",
  "ประเมิน: get above ได้ไหม · silk glove sign · คลำอัณฑะไม่ได้ → US",
  "ผ่าเร็วตามสไลด์: แยก hernia ไม่ได้ · large, symptomatic, under pressure · communicating ที่น้ำเข้าออกมาก",
  "วิธีผ่า: inguinal ligation ของ processus vaginalis",
  "Red flag ระหว่างรอ: ก้อนแข็งดันไม่กลับ ร้องกวน อาเจียน = incarcerated hernia"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 15 ระบุ Increase in size or pressure → Urgent evaluation สอดคล้องกับ EAU/ESPU 2025 ที่ให้ผ่าเร็วเมื่อสงสัย hernia ร่วมหรือพยาธิสภาพของอัณฑะ · ลายมือไฟล์ 79 ให้ testicular atrophy เป็นเหตุผล ซึ่งเป็นความกังวลที่พบไม่บ่อย ไม่ขัด guideline",
 mnemonic="<b>'โตขึ้น–ตึงขึ้น = ห้ามรอ'</b>",
 guide=G15,
 variants=["ทารก 6 เดือน hydrocele ตึงจนผิวถุงอัณฑะเป็นมัน คลำอัณฑะไม่ได้ → US ดูอัณฑะและสิ่งในถุง แล้วนัดผ่าเร็ว",
  "ทารก 10 เดือน hydrocele ต่อขึ้นถึงขาหนีบ get above ไม่ได้ → ถือว่าแยก hernia ไม่ได้ ผ่าเร็ว",
  "ทารก 7 เดือน hydrocele กลายเป็นก้อนแข็งดันไม่กลับ ร้องกวน อาเจียน → incarcerated inguinal hernia ลอง taxis แล้วผ่าภายใน 24–48 ชม."])

mk(Q, 34, [15],
 stem="A 14-month-old boy has a left scrotal swelling that is small on waking and becomes large and tense by evening, especially after crying. It transilluminates, and a thickened spermatic cord is felt at the pubic tubercle. No bowel is palpable. What is the best management?",
 opts=["Early ligation of the processus vaginalis",
       "Observe until the child reaches two years of age",
       "Fit an infant truss to compress the inguinal ring",
       "Scrotal hydrocelectomy leaving the processus open",
       "Manual reduction now, then repair within 48 hours"],
 interp="ก้อนเช้าเล็ก–เย็นใหญ่ตึง ส่องไฟผ่าน cord หนา = <b>communicating hydrocele ที่น้ำเข้าออกมาก</b> อายุ &lt;2 ปี → ถามการจัดการ ต้องรู้ว่ารูกว้างแบบนี้ = potential hernia ผ่าเร็ว",
 why="Hydrocele ที่<b>เปลี่ยนขนาดตามเวลาและการร้อง</b> คือ communicating hydrocele — น้ำในท้องไหลลงตามแรงโน้มถ่วงและแรงดันตอนกลางวัน แล้วไหลกลับตอนนอน · ถ้า<b>น้ำเข้าออกมากและเร็ว</b> แปลว่า processus กว้างใกล้เคียงถุง hernia จน<b>แยก inguinal hernia ไม่ได้ (potential hernia)</b> วันหนึ่งลำไส้หรือ omentum ลงมาได้และเสี่ยง incarceration จึง<b>ผ่าเร็ว ไม่รอครบ 2 ปี</b> · การผ่าเหมือน herniotomy: แผลขาหนีบ แยก processus จาก vas และ vessels แล้ว high ligation (หรือ laparoscopic closure) · การรอหรือใส่อุปกรณ์กดไม่ปิดรู และ scrotal approach ไม่แก้ต้นเหตุ · สไลด์หน้า 15 <b>\"Concerning communicating hydrocele with a great volume of fluid coming in and out -&gt; potential hernia\"</b> และลายมือไฟล์ 79 <b>\"รูใหญ่ ↑ → hernia ได้\"</b>",
 wrong={
  "B":"รอถึง 2 ปีใช้กับ hydrocele <b>เล็ก นุ่ม ขนาดคงที่</b> ที่รูผ่านได้แค่น้ำ — ก้อนยุบ–โป่งมากทุกวันบอกว่ารูกว้างจนเป็น potential hernia · จะถูกถ้าเด็ก 14 เดือนมี hydrocele นุ่มขนาดเท่าเดิมตลอดวัน ไม่เปลี่ยนตามการร้อง และเล็กลงจากนัดก่อน",
  "C":"Truss กดรูจากภายนอกไม่ทำให้ processus ปิด ในเด็กทำผิวอักเสบและกดอัณฑะ จึงไม่ใช้ในเด็ก · จะถูกถ้าชาย 88 ปีมี inguinal hernia ดันกลับง่าย ไม่ปวด แต่โรคร่วมรุนแรงและปฏิเสธผ่าตัด จึงใส่ truss บรรเทาอาการ",
  "D":"Lord/Jaboulay ผ่าทางถุงอัณฑะจัดการถุงน้ำแต่ไม่ปิดรูที่ internal ring น้ำและลำไส้ยังลงได้ — เหมาะกับ <b>acquired non-communicating hydrocele</b> · จะถูกถ้าชาย 50 ปีมี hydrocele ขวาขนาดคงที่ตลอดวันมา 2 ปี ไม่มี hernia US อัณฑะปกติ",
  "E":"Taxis แล้วผ่าใน 24–48 ชม. คือการจัดการ <b>incarcerated inguinal hernia</b> ที่ยังไม่มี sign ของ strangulation — ก้อนในโจทย์ส่องไฟผ่าน ไม่มีลำไส้ ไม่เจ็บ · จะถูกถ้าทารก 10 เดือนมีก้อนแข็งที่ขาหนีบดันไม่กลับ 4 ชม. ร้องกวน อาเจียน ผิวไม่คล้ำ",
 },
 trap="เห็นส่องไฟผ่านและอายุ &lt;2 ปีจึงรอ — ตัวแยกคือปริมาณน้ำที่เข้าออก: ยุบ–โป่งมากในวันเดียว = รูกว้าง = potential hernia ต้องผ่าเร็ว",
 summary=["Communicating hydrocele ที่<b>น้ำเข้าออกมาก</b> = potential hernia → ผ่าเร็ว แม้อายุ &lt;2 ปี",
  "ประวัติ: เช้าเล็ก–เย็นใหญ่ · โตตอนร้องหรือเบ่ง · cord หนา (silk glove sign)",
  "ขนาดรู: เล็ก → ผ่านแค่น้ำ (hydrocele) · ใหญ่ → ลำไส้ลงได้ (hernia) — pathophysiology เดียวกัน",
  "ผ่าแบบ herniotomy: inguinal high ligation หรือ laparoscopic closure",
  "ไม่ใช้ truss, aspiration, sclerotherapy หรือ scrotal approach ในเด็ก",
  "ลายมือไฟล์ 79: \"รูใหญ่ ↑ → hernia ได้\""],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 15 ให้ผ่าเร็วเมื่อ communicating hydrocele มีน้ำเข้าออกมาก สอดคล้องกับ EAU/ESPU 2025 ที่ให้ผ่าเร็วเมื่อสงสัย hernia ร่วม · ลายมือไฟล์ 79 เขียนว่าโอกาสกลายเป็น hernia 'ไม่มาก' — จริง แต่ถ้าเกิดคือ incarceration จึงยังผ่าเร็ว ไม่ขัด guideline",
 mnemonic="<b>'ยุบ–โป่งมาก = รูใหญ่ = hernia รอคิว'</b>",
 guide=G15,
 variants=["เด็ก 18 เดือน hydrocele ขวาที่มีก้อนนุ่มโผล่ขึ้นถึงขาหนีบตอนเบ่งถ่าย หายตอนนอน → แยก hernia ไม่ได้ ผ่าเร็ว",
  "เด็กชาย 5 ปีเพิ่งมีถุงอัณฑะบวมน้ำขึ้นลงตามวัน → communicating hydrocele ในเด็กโต ไม่หายเอง ผ่า inguinal ligation",
  "เด็ก 2 ปีที่ทำ peritoneal dialysis ถุงอัณฑะบวมน้ำทันทีหลังเริ่มล้างท้อง → น้ำยาไหลผ่าน patent processus ต้องผูก processus"])

mk(Q, 35, [17],
 stem="A 2-month-old infant has a soft, reducible umbilical bulge that enlarges when crying. Underlying mechanism?",
 opts=["Persistent vitelline duct communication",
       "Failure of midgut return into the abdomen",
       "Paraumbilical body wall closure defect",
       "Persistent urachal connection to the bladder",
       "Incomplete closure of the umbilical ring"],
 interp="ทารก 2 เดือน ก้อนนุ่มที่สะดือ ดันกลับได้ โป่งเวลาร้อง ผิวหนังคลุม = umbilical hernia → ถามกลไก ต้องใช้ embryology ของ umbilical ring หลังสายสะดือหลุด",
 why="Umbilical ring คือรูใน fascia (linea alba) ที่สายสะดือผ่าน · หลังสายสะดือหลุด เส้นเลือดในสายสะดือ thrombose หดเป็นพังผืด และ fascia รอบวงหดจน<b>รูปิดเอง</b> · ถ้า<b>umbilical ring ปิดไม่สมบูรณ์</b> จะเหลือรูที่ fascia โดยมี<b>peritoneum และผิวหนังปกติคลุม</b> ลำไส้หรือ omentum โป่งออกเวลาความดันในท้องสูง (ร้อง เบ่ง) และดันกลับได้ง่าย · พบบ่อยใน<b>ทารกคลอดก่อนกำหนด น้ำหนักน้อย เชื้อสายแอฟริกัน</b> สัมพันธ์กับ congenital hypothyroidism, Down syndrome, Beckwith-Wiedemann · ต่างจาก omphalocele (midgut ไม่กลับ มีถุงใส) และ gastroschisis (รูข้างสายสะดือ ลำไส้เปลือย) · ส่วนใหญ่ปิดเองภายใน 3–5 ปี · สไลด์หน้า 17 <b>\"A result of the failure of the umbilical ring (where the umbilical cord passes) to close after birth\"</b> และลายมือไฟล์ 79 <b>\"สายสะดือไม่ปิดหลังคลอด\"</b>",
 wrong={
  "A":"Vitelline duct ที่ยังเปิดตลอดแนวทำให้<b>อุจจาระหรือน้ำย่อยไหลทางสะดือ</b> หรือเห็น mucosa ลำไส้แดงชื้น ไม่ใช่ก้อนผิวปกติที่ดันกลับได้ · จะถูกถ้าทารก 3 สัปดาห์มีของเหลวสีเขียวกลิ่นอุจจาระซึมจากสะดือตลอด เห็น mucosa แดงที่ฐานสะดือ",
  "B":"Midgut ไม่กลับเข้าท้องหลัง physiologic herniation คือ <b>omphalocele</b> เห็นตั้งแต่คลอด มีถุงใสคลุม ไม่มีผิวหนัง · จะถูกถ้าทารกแรกเกิดมีถุงใส 6 cm ที่ฐานสายสะดือ เห็นลำไส้และตับในถุง สายสะดือติดที่ยอดถุง",
  "C":"รูผนังหน้าท้อง<b>ข้างสายสะดือ</b> (มักขวา) จากการปิดผนังลำตัวผิดปกติคือ <b>gastroschisis</b> ลำไส้เปลือยไม่มีถุงหรือผิวคลุม เห็นทันทีที่คลอด · จะถูกถ้าทารกแรกเกิดมีลำไส้บวมแดงไม่มีเยื่อคลุมโผล่จากรูด้านขวาของสายสะดือที่ปกติ",
  "D":"Urachus ที่ยังเปิดต่อกระเพาะปัสสาวะทำให้<b>ปัสสาวะซึมทางสะดือ</b> สะดือเปียกตลอด โดยเฉพาะเวลาร้องหรือเบ่ง ไม่ใช่ก้อน hernia · จะถูกถ้าทารก 2 สัปดาห์สะดือเปียกใสตลอด ฉีดสีเข้ากระเพาะปัสสาวะแล้วสีออกทางสะดือ",
 },
 trap="สะดือมี embryology หลายโครงสร้างซ้อนกัน (vitelline duct, urachus, midgut) — ตัวแยก: ก้อนนุ่ม ผิวปกติคลุม ดันกลับได้ ไม่มีอะไรไหลออก = fascia ring ปิดไม่สนิท",
 summary=["Umbilical hernia = <b>umbilical ring (fascia) ปิดไม่สมบูรณ์หลังคลอด</b>",
  "ลักษณะ: ก้อนนุ่มที่สะดือ ผิวปกติคลุม โป่งเวลาร้องหรือเบ่ง ดันกลับได้",
  "Risk: preterm, LBW, เชื้อสายแอฟริกัน · สัมพันธ์ hypothyroidism, Down, Beckwith-Wiedemann",
  "Omphalocele = midgut ไม่กลับ + ถุงใส · gastroschisis = รูข้างสายสะดือ ลำไส้เปลือย",
  "Vitelline duct เปิด → อุจจาระทางสะดือ · urachus เปิด → ปัสสาวะทางสะดือ",
  "ลายมือไฟล์ 78: bulge \"esp.เวลาร้องไห้\""],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงตัวกับสไลด์หน้า 17 Pathophysiology · ลายมือไฟล์ 79 'สายสะดือไม่ปิดหลังคลอด' หมายถึงรูของสายสะดือ (umbilical ring) ที่ fascia ไม่ใช่ตัวสายสะดือ · Holcomb 2020 อธิบายกลไกเดียวกัน ไม่มีจุดขัด guideline",
 mnemonic="<b>'ผิวคลุม–ดันกลับได้ = ring ยังไม่หด'</b>",
 guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Umbilical and other abdominal wall hernias; Sabiston Textbook of Surgery 21st ed. (2022) — Pediatric surgery",
 variants=["ทารก 3 สัปดาห์มีก้อนเนื้อแดงชุ่มเล็ก ๆ ที่ฐานสะดือหลังสายสะดือหลุด ไม่มีของเหลวไหล → umbilical granuloma จี้ silver nitrate",
  "ทารกแรกเกิดตัวโต ลิ้นโต และถุงใสที่ฐานสายสะดือ → omphalocele ใน Beckwith-Wiedemann เฝ้าระวังน้ำตาลต่ำ",
  "เด็ก 3 ปีมีก้อนเล็กแข็งเหนือสะดือ 3 cm ตรง linea alba ดันกลับไม่ได้ เจ็บเล็กน้อย → epigastric hernia ไม่หายเอง นัดผ่า"])

mk(Q, 36, [17],
 stem="A 6-month-old girl has an umbilical bulge that becomes large and tense whenever she cries. It reduces easily, the fascial ring admits a fingertip of about 1 cm, and she feeds and grows normally. Her grandmother insists on taping a coin over it, and the parents fear it will burst. What is the most appropriate management?",
 opts=["Coin strapping until the bulge disappears",
       "Elective repair now before it enlarges further",
       "Urgent repair because strangulation is common",
       "Reassure; most close by three to five years",
       "Thyroid function testing before any decision"],
 interp="ทารก 6 เดือน umbilical hernia รู ~1 cm ดันกลับได้ โตปกติ — มีข้อมูลล่อ (ตึงเวลาร้อง กลัวแตก ยายจะใช้เหรียญ) → ถามการจัดการ ต้องใช้ natural history ว่าส่วนใหญ่ปิดเองภายใน 3–5 ปี",
 why="Umbilical hernia ทารกส่วนใหญ่<b>ปิดเองได้</b>เพราะ umbilical ring ยังหดต่อหลังคลอด — สไลด์ให้ <b>most resolve by 3–5 years</b> และ APSA systematic review (2017) สรุปว่า<b>เฝ้าดูจนอายุ 4–5 ปีปลอดภัย</b> เพราะ incarceration ในเด็กพบน้อยมาก (ต่างจาก inguinal hernia ทารกที่ต้องผ่าเร็ว) · โป่งตึงเวลาร้องเป็นธรรมชาติของ hernia ที่ดันกลับได้ ไม่ใช่จะแตก · <b>ไม่ใช้เหรียญกดรัด</b>: ไม่ช่วยให้ fascia ปิด ผิวเป็นแผล และเหรียญหลุดเสี่ยงกลืน (strapping เทปกาวมีข้อมูลจากญี่ปุ่นว่าเร่งการปิดระยะสั้นแต่ผิวแดงอักเสบ ~41% ยังไม่ใช่มาตรฐาน) · ทำ: <b>reassure</b> อธิบาย natural history สอน red flag (ก้อนแข็งดันไม่กลับ เจ็บ ผิวคล้ำ อาเจียน) นัดดูจนอายุ 4–5 ปี · สไลด์หน้า 17 <b>\"Most resolve by 3-5 years of age\"</b> และลายมือไฟล์ 79 <b>\"มักหายเอง\"</b>",
 wrong={
  "A":"การกดด้วยเหรียญเป็นความเชื่อพื้นบ้าน ไม่ช่วยให้ fascia ปิด ทำผิวระคายเป็นแผลติดเชื้อ และเหรียญหลุดเสี่ยงเด็กกลืน — ไม่มีสถานการณ์ใดที่การรัดเหรียญเป็นการจัดการที่ดีที่สุด เพราะ hernia ที่ปิดได้ก็ปิดเองโดยไม่ต้องกด ส่วนที่ไม่ปิดต้องผ่าตัด",
  "B":"ผ่าตอน 6 เดือนเพิ่มความเสี่ยงดมยาในทารกโดยไม่จำเป็น เพราะ hernia ส่วนใหญ่ยังปิดเองได้ · จะถูกถ้าเด็ก 5 ปีที่ยังมีสะดือจุ่นนูน รู fascia 1 cm ไม่เล็กลงจากหลายนัด (persist หลัง 4–5 ปี)",
  "C":"Strangulation ใน umbilical hernia เด็ก<b>พบน้อยมาก</b> ไม่ใช่เหตุให้ผ่าด่วนทุกราย — ผ่าด่วนเฉพาะเมื่อ incarcerate จริง · จะถูกถ้าเด็ก 3 ปีมีก้อนที่สะดือแข็ง เจ็บ ดันไม่กลับ 6 ชม. ผิวเหนือก้อนแดงคล้ำ อาเจียน",
  "E":"Congenital hypothyroidism สัมพันธ์กับ umbilical hernia แต่ตรวจเมื่อมีอาการอื่นร่วม — ทารกในโจทย์กินดีโตปกติ · จะถูกถ้าทารก 2 เดือนมีสะดือจุ่น ร่วมกับตัวเหลืองนาน ท้องผูก ลิ้นโต กระหม่อมหลังกว้าง ตัวอ่อนปวกเปียก",
 },
 trap="ข้อมูลล่อ 'ตึงมากเวลาร้อง' 'กลัวแตก' 'ยายจะใช้เหรียญ' ชวนให้รีบผ่าหรือกดรัด — ตัวตัดสินคือ อายุ &lt;4–5 ปี ดันกลับได้ ไม่มีอาการ = reassure",
 summary=["Umbilical hernia ทารกที่ดันกลับได้ ไม่มีอาการ → <b>reassure + observe</b> จนอายุ 4–5 ปี",
  "ส่วนใหญ่ปิดเองภายใน 3–5 ปี · APSA review 2017: เฝ้าดูถึง 4–5 ปีปลอดภัย",
  "Incarceration ในเด็ก<b>พบน้อยมาก</b> (ต่างจาก inguinal hernia ทารก)",
  "โป่งตึงเวลาร้อง = ปกติของ hernia ไม่ใช่จะแตก",
  "ไม่กดเหรียญ: ไม่ช่วยปิด ผิวเป็นแผล เสี่ยงกลืน · strapping เทปกาวยังไม่ใช่มาตรฐาน",
  "Red flag: แข็ง ดันไม่กลับ เจ็บ ผิวคล้ำ อาเจียน → มาทันที"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงกับสไลด์หน้า 17 (ส่วนใหญ่หายภายใน 3–5 ปี) และ APSA systematic review 2017 ที่สนับสนุนเฝ้าดูจนอายุ 4–5 ปี · ลายมือไฟล์ 79 เขียน '&gt; 5 yrs.' กำกับ เข้ากับเกณฑ์ผ่าหน้าถัดไป · สไลด์ไม่พูดถึง strapping ซึ่งหลักฐานยังจำกัด",
 mnemonic="<b>'สะดือจุ่น 3–5 ขวบหายเอง — ไม่ต้องใช้เหรียญ'</b>",
 guide="Zens T, et al. Management of asymptomatic pediatric umbilical hernias: a systematic review by the APSA Outcomes and Evidence-Based Practice Committee. J Pediatr Surg 2017; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Umbilical and other abdominal wall hernias",
 variants=["ทารกคลอดก่อนกำหนด 4 เดือนมีสะดือจุ่นรู 2 cm ดันกลับได้ ไม่มีอาการ → ยังเฝ้าดู ทารก preterm มีโอกาสปิดเองสูง",
  "เด็ก 1 ปีสะดือจุ่นดันกลับได้ แต่ปวดตรงก้อนบ่อยจนร้องกวน → symptomatic ส่งศัลยแพทย์พิจารณาผ่าก่อนวัย",
  "ทารก 3 เดือนที่แม่กดเหรียญทับสะดือจนผิวแดงแฉะ → เอาเหรียญออก ทำแผล อธิบาย natural history"])

save(Q, OUT)

GUH="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Umbilical and other abdominal wall hernias; Zens T, et al. APSA Outcomes and Evidence-Based Practice Committee systematic review of asymptomatic pediatric umbilical hernias. J Pediatr Surg 2017"
mk(Q, 37, [18],
 stem="A 5-year-old girl still has a reducible, asymptomatic umbilical hernia with a 1-cm fascial defect. Management?",
 opts=["Elective umbilical herniorrhaphy",
       "Observe for another two years",
       "Silver nitrate cauterisation of the umbilicus",
       "Emergency repair on the same day",
       "Laparoscopic intraperitoneal mesh repair"],
 interp="เด็ก 5 ปี umbilical hernia ดันกลับได้ ไม่มีอาการ รู 1 cm ที่<b>ยังไม่ปิดหลังอายุ 4–5 ปี</b> → ถามการจัดการ ต้องใช้ข้อบ่งชี้ผ่าตัดว่า persist เลยวัยที่ปิดเองได้ = ผ่า elective",
 why="Umbilical ring ส่วนใหญ่หดปิดเองภายใน 3–5 ปี — ถ้า<b>ยังเปิดหลังอายุ 4–5 ปี</b> โอกาสปิดเองต่อไปต่ำมาก และ hernia ที่ค้างถึงผู้ใหญ่มีโอกาส incarceration สูงกว่าในเด็ก (โดยเฉพาะหญิงที่ตั้งครรภ์ภายหลังจะโตขึ้น) จึง<b>ผ่าแบบ elective</b> แม้ไม่มีอาการ · ข้อบ่งชี้ผ่าตัดครบสามข้อ: <b>persist หลัง 4–5 ปี · symptomatic · defect &gt;1.5 cm</b> (บางสถาบันผ่ารูใหญ่ตั้งแต่อายุ 2 ปีเพราะปิดเองยาก) · วิธี: แผลโค้งใต้สะดือ (infraumbilical) แยกถุงออกจากผิวสะดือ เย็บปิด fascia แบบ primary ด้วย interrupted suture แล้วเย็บผิวสะดือยึด fascia ให้สะดือบุ๋ม (umbilicoplasty) — <b>ไม่ใช้ mesh ในเด็ก</b> เป็นผู้ป่วยนอก recurrence และภาวะแทรกซ้อนต่ำ · สไลด์หน้า 18 <b>\"Persistence lesion after age 4-5\"</b> และลายมือไฟล์ 79 <b>\"(rare : 2-3 cases/yr (OR))\"</b>",
 wrong={
  "B":"เฝ้าดูต่อเหมาะกับเด็กที่<b>ยังอยู่ในวัยที่ ring ปิดเองได้</b> — อายุ 5 ปีเลยช่วงนั้นแล้ว รอต่อไม่เพิ่มโอกาสปิดแต่เลื่อนการรักษา · จะถูกถ้าเด็ก 2 ปีมีสะดือจุ่นนุ่มดันกลับได้ ไม่มีอาการ รู fascia 1 cm และเล็กลงจากนัดก่อน",
  "C":"Silver nitrate ใช้จี้ <b>umbilical granuloma</b> ซึ่งเป็นเนื้อเยื่อแกรนูลแดงชื้นที่ฐานสะดือหลังสายสะดือหลุด ไม่ใช่รูที่ fascia · จะถูกถ้าทารก 3 สัปดาห์มีก้อนเนื้อแดงชุ่มขนาด 4 mm ที่ฐานสะดือ มีน้ำเหลืองซึม ไม่มีอุจจาระหรือปัสสาวะไหล",
  "D":"ผ่าฉุกเฉินใช้กับ hernia ที่ <b>incarcerated/strangulated</b> — เด็กในโจทย์ดันกลับได้ ไม่มีอาการ จึงนัดผ่าแบบ elective · จะถูกถ้าเด็ก 5 ปีมีก้อนสะดือแข็ง เจ็บมาก ดันไม่กลับ ผิวแดงคล้ำ อาเจียน ท้องอืด",
  "E":"Mesh repair เป็นแนวทางของ<b>ผู้ใหญ่</b> (EHS/AHS 2020 แนะนำ mesh เมื่อ defect ≥1 cm และ laparoscopic สำหรับรูใหญ่หรืออ้วน) — เด็กปิด fascia แบบ primary ได้ดี ไม่ต้องใส่วัสดุถาวร · จะถูกถ้าชาย 55 ปี BMI 38 มี umbilical hernia กลับเป็นซ้ำ defect 5 cm",
 },
 trap="จำแค่ 'umbilical hernia เด็กหายเอง' แล้วรอต่อไม่มีกำหนด — ตัวแยกคืออายุ: เลย 4–5 ปีแล้วยังไม่ปิด = ข้อบ่งชี้ผ่า แม้ไม่มีอาการและรูเล็กกว่า 1.5 cm",
 summary=["Umbilical hernia <b>persist หลังอายุ 4–5 ปี</b> → elective herniorrhaphy",
  "ข้อบ่งชี้ผ่า: persist หลัง 4–5 ปี · symptomatic · large defect &gt;1.5 cm (ข้อใดข้อหนึ่ง)",
  "เหตุผล: ring ไม่ปิดต่อ · hernia ผู้ใหญ่ incarcerate บ่อยกว่า · ตั้งครรภ์ทำให้โตขึ้น",
  "เทคนิค: แผลโค้งใต้สะดือ · primary fascial closure · umbilicoplasty · ไม่ใช้ mesh ในเด็ก",
  "ผู้ใหญ่ต่างกัน: EHS/AHS 2020 ใช้ mesh เมื่อ defect ≥1 cm",
  "ลายมือไฟล์ 79: \"(rare : 2-3 cases/yr (OR))\" = ส่วนน้อยที่ต้องผ่า"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงกับสไลด์หน้า 18 ข้อแรก Persistence lesion after age 4-5 และ APSA systematic review 2017 ที่ให้เฝ้าดูจนประมาณ 4–5 ปีแล้วผ่าถ้ายังอยู่ · ลายมือไฟล์ 79 บันทึกว่าผ่าเพียงปีละ 2–3 ราย สะท้อนว่าส่วนใหญ่หายเอง ไม่มีจุดขัด guideline",
 mnemonic="<b>'4–5 ขวบไม่ปิด = ปิดให้ (ไม่ใช้ mesh)'</b>",
 guide=GUH+"; Henriksen NA, et al. Guidelines for treatment of umbilical and epigastric hernias from the EHS and AHS. Br J Surg 2020",
 variants=["เด็ก 3 ปีสะดือจุ่นรู fascia 2 cm ไม่เล็กลงเลยใน 1 ปี → defect &gt;1.5 cm ผ่าได้โดยไม่ต้องรอถึง 4–5 ปี",
  "เด็ก 4 ปีสะดือจุ่นที่เคยติดค้างดันกลับยากและปวดสองครั้ง → symptomatic ผ่า elective เร็ว",
  "เด็ก 6 ปีหลังผ่า umbilical hernia มีน้ำเหลืองซึมและแดงรอบแผลวันที่ 4 → wound infection ทำแผล ให้ยาตามความเหมาะสม",
  "หญิงตั้งครรภ์ 30 สัปดาห์มี umbilical hernia ที่มีมาตั้งแต่เด็ก ดันกลับได้ ไม่มีอาการ → เฝ้าดู ผ่าหลังคลอด"])

mk(Q, 38, [18],
 stem="A 2-year-old boy has a 4-cm-long, trunk-like skin protrusion at the umbilicus that his parents find unsightly. It reduces easily and has never been painful. On palpation, the fascial ring measures 0.8 cm. The parents request surgery now. What is the most appropriate management?",
 opts=["Repair now since the protrusion exceeds 1.5 cm in length",
       "Urgent repair for impending skin rupture",
       "Excise the redundant umbilical skin only",
       "Observe and reassess at four to five years",
       "Ultrasound to measure the fascial defect"],
 interp="เด็ก 2 ปี สะดือยื่นยาวเป็นงวง (proboscoid) 4 cm แต่<b>รูที่ fascia แค่ 0.8 cm</b> ดันกลับได้ ไม่มีอาการ → ถามการจัดการ ต้องรู้ว่าเกณฑ์ &gt;1.5 cm วัดที่ fascia ไม่ใช่ความยาวผิวหนัง",
 why="ตัวกำหนดว่า umbilical hernia จะปิดเองหรือไม่คือ<b>ขนาดรูที่ fascia (umbilical ring)</b> ไม่ใช่ความยาวหรือความใหญ่ของผิวหนังที่ยื่น — ผิวสะดือที่ถูกดันออกนานจะยืดเป็นงวงดูน่ากลัว แต่ถ้ารู fascia เล็ก (&lt;1.5 cm) ring ยังหดปิดได้ตามธรรมชาติภายใน 3–5 ปี และผิวที่ยืดส่วนใหญ่หดกลับตามมา · วัดโดยกด hernia กลับแล้วใช้ปลายนิ้วคลำขอบ fascia · เด็กในโจทย์อายุ 2 ปี ไม่มีอาการ รู 0.8 cm จึง<b>ไม่เข้าข้อบ่งชี้ใดเลย</b> (persist หลัง 4–5 ปี · symptomatic · defect &gt;1.5 cm) → <b>เฝ้าดู</b> อธิบายผู้ปกครองว่าความยาวผิวไม่ใช่เกณฑ์ และนัดประเมินจนถึง 4–5 ปี ถ้า fascia ปิดแต่ผิวยังย้อย ค่อยทำ umbilicoplasty · สไลด์หน้า 18 <b>\"Large defect (&gt;1.5 cm)\"</b> และลายมือไฟล์ 78 <b>\"∟ดูที่ sheath\"</b>",
 wrong={
  "A":"เกณฑ์ &gt;1.5 cm หมายถึง<b>รูที่ fascia</b> ไม่ใช่ความยาวผิวที่ยื่น ซึ่งหลอกตาได้ — ข้อนี้คือกับดักหลักของโจทย์ · จะถูกถ้าเด็ก 2 ปีมีสะดือจุ่นที่คลำขอบ fascia ได้กว้าง 2 cm ไม่เล็กลงจากนัดก่อน และผิวยื่นยาว 1.6 cm",
  "B":"ผิวสะดือแตกจริงพบได้ยากมาก และเกิดเมื่อผิว<b>บาง มัน เป็นแผลหรือเปลี่ยนสี</b> — ผิวที่ยื่นยาวแต่หนาปกติไม่ได้บอกว่าจะแตก · จะถูกถ้าทารก 10 เดือนมีสะดือจุ่นที่ผิวบางใสจนเห็นลำไส้ใต้ผิว มีแผลถลอกและน้ำเหลืองซึมที่ยอด",
  "C":"ตัดแต่งผิวอย่างเดียวไม่ได้ปิดรู fascia ถ้าทำตอน hernia ยังเปิด ลำไส้ยังโป่งออกมาได้ · จะถูกถ้าเด็ก 6 ปีที่ fascia ปิดสนิทแล้วแต่เหลือผิวสะดือย้อยยื่นรบกวนความงาม → umbilicoplasty ตัดแต่งผิวอย่างเดียว",
  "E":"US วัดขนาด defect ไม่จำเป็นเมื่อคลำขอบ fascia ได้ชัดอยู่แล้ว (0.8 cm) — ใช้เมื่อคลำไม่ได้และการตัดสินใจขึ้นกับขนาด · จะถูกถ้าเด็ก 4 ปีอ้วนมาก ไขมันหน้าท้องหนาจนคลำขอบรู fascia ไม่ได้ ผู้ปกครองต้องการรู้ว่าเข้าเกณฑ์ผ่าหรือไม่",
 },
 trap="ข้อมูลล่อคือ '4 cm ยื่นยาวเป็นงวง' ชวนให้เทียบกับ 1.5 cm — ตัวเลขในเกณฑ์คือรูที่ fascia (sheath) ซึ่งในโจทย์แค่ 0.8 cm และอายุยังไม่ถึง 4–5 ปี",
 summary=["Large defect <b>&gt;1.5 cm วัดที่ fascia (sheath)</b> ไม่ใช่ความยาวผิวที่ยื่น",
  "Proboscoid umbilicus ดูน่ากลัว แต่ถ้ารู fascia เล็ก ring ยังปิดได้และผิวหดตาม",
  "วัด: กด hernia กลับแล้วคลำขอบ fascia ด้วยปลายนิ้ว · คลำไม่ได้ (อ้วน) → US",
  "ข้อบ่งชี้ผ่า: persist หลัง 4–5 ปี · symptomatic · defect &gt;1.5 cm",
  "Fascia ปิดแล้วแต่ผิวย้อย → umbilicoplasty ภายหลัง",
  "ลายมือไฟล์ 79: \"size ดูที่ตัว sheath\""],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 18 ให้ Large defect &gt;1.5 cm และลายมือทั้งไฟล์ 78 และ 79 เน้นว่าดูที่ sheath ไม่ใช่ผิวหนัง · Holcomb 2020 ระบุว่าบางศัลยแพทย์ผ่าเร็วใน proboscoid hernia ที่รูใหญ่ แต่รู 0.8 cm ในเด็ก 2 ปีมีโอกาสปิดเองสูง จึงยังเฝ้าดู",
 mnemonic="<b>'วัดที่ sheath ไม่ใช่ที่ skin'</b>",
 guide=GUH,
 variants=["เด็ก 18 เดือนสะดือจุ่นผิวไม่ยื่นมาก แต่คลำรู fascia ได้ 2.5 cm → large defect พิจารณาผ่าโดยไม่ต้องรอ 4–5 ปี",
  "เด็ก 3 ปีสะดือยื่นเป็นงวงที่ค่อย ๆ สั้นลงทุกนัด รู fascia เล็กลงจาก 1 เหลือ 0.5 cm → ring กำลังปิด เฝ้าดูต่อ",
  "เด็ก 2 ปีมีก้อนเหนือสะดือเล็กน้อยรูปพระจันทร์ ขอบรูอยู่เหนือ ring → supraumbilical hernia ไม่ค่อยปิดเอง นัดผ่า"])

GUD="AUA Guideline: Evaluation and Treatment of Cryptorchidism 2014 (amended 2018); EAU/ESPU Guidelines on Paediatric Urology 2025 — Undescended testes; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Undescended testes"
mk(Q, 39, [19],
 stem="A 10-month-old boy's right testis is palpable above the scrotum and cannot be brought down. Best term?",
 opts=["Retractile testis",
       "Cryptorchidism",
       "Testicular regression syndrome",
       "Encysted hydrocele of the spermatic cord",
       "Indirect inguinal hernia"],
 interp="เด็ก 10 เดือน คลำอัณฑะได้เหนือถุงอัณฑะและ<b>ดึงลงไม่ได้</b> → ถามชื่อภาวะ ต้องใช้นิยามว่า testis ที่ลงไม่ถึง scrotum = cryptorchidism และแยกจาก retractile testis",
 why="<b>Cryptorchidism (undescended testis, UDT)</b> = testis ที่<b>ลงไม่ถึงก้นถุงอัณฑะ</b> แบ่งเป็น <b>palpable</b> (อยู่ใน inguinal canal, upper scrotum หรือ ectopic นอกแนว เช่น superficial inguinal pouch) และ <b>nonpalpable</b> (intra-abdominal หรือไม่มีอัณฑะ) · พบ 1.0–4.6% ของทารกครบกำหนด และ 1.1–45% ของทารกก่อนกำหนด (EAU/ESPU 2025) เหลือราว 1% ที่อายุ 1 ปี · ตรวจในห้องอุ่น ท่า frog-leg รีดจาก internal ring ลงมา: ถ้า<b>ดึงลงถึงก้นถุงและค้างอยู่ได้หลังปล่อย = retractile</b> (ไม่ใช่ UDT แต่นัดตรวจทุกปี) ถ้าดึงไม่ลงหรือดีดกลับทันที = UDT · อายุ 10 เดือนเลยช่วงลงเองแล้ว → AUA 2014: ส่งศัลยแพทย์ตั้งแต่ 6 เดือน และทำ orchiopexy ภายใน 18 เดือน · สไลด์หน้า 19 <b>\"Failure of the testis to descend into the scrotum\"</b> และลายมือไฟล์ 79 <b>\"ลงไม่ถึง scrotum.\"</b>",
 wrong={
  "A":"Retractile testis คืออัณฑะที่ลงครบแล้วแต่ถูก cremasteric reflex ดึงขึ้น<b>ดึงลงถึงก้นถุงได้และค้างอยู่</b>หลังปล่อย — ในโจทย์ดึงลงไม่ได้ · จะถูกถ้าเด็ก 4 ปีพบอัณฑะขวาที่ขาหนีบตอนตรวจ แต่ในห้องอุ่นรีดลงถึงก้นถุงได้และค้างอยู่ ผู้ปกครองเห็นอยู่ในถุงตอนอาบน้ำ",
  "C":"Testicular regression (vanishing testis) คืออัณฑะฝ่อหายจาก torsion ก่อนคลอด จึง<b>คลำไม่ได้</b> — ในโจทย์คลำได้ · จะถูกถ้าเด็ก 1 ปีคลำอัณฑะซ้ายไม่ได้ laparoscopy เห็น vas และ vessels ปลายตันเข้า internal ring ไปจบที่ nubbin ไม่มีเนื้ออัณฑะ",
  "D":"Encysted hydrocele of the cord เป็น<b>ก้อนน้ำส่องไฟผ่าน</b>ตามแนว cord แยกจากอัณฑะ ซึ่งยังอยู่ในถุงตามปกติ · จะถูกถ้าทารก 8 เดือนมีก้อนกลมนุ่มส่องไฟผ่านในขาหนีบขวา ขยับตามการดึง cord และคลำอัณฑะขวาได้ปกติในถุง",
  "E":"Indirect inguinal hernia คือลำไส้ลงมาตาม processus vaginalis เป็นก้อนที่<b>โผล่เวลาร้อง ดันกลับเข้าท้องได้</b> อัณฑะยังอยู่ในถุง · จะถูกถ้าทารก 10 เดือนมีก้อนนุ่มขาหนีบขวาโผล่ตอนร้อง ดันกลับได้ silk glove sign บวก และอัณฑะขวาอยู่ในถุงปกติ",
 },
 trap="อัณฑะที่ขาหนีบอาจเป็น retractile ได้ — ตัวแยกคือดึงลงถึงก้นถุงแล้วค้างได้หรือไม่ ในโจทย์ดึงไม่ลง = UDT · อย่าเอาก้อนที่ขาหนีบไปเหมาเป็น hernia หรือ hydrocele เมื่อถุงว่าง",
 summary=["Cryptorchidism = <b>testis ลงไม่ถึง scrotum</b>",
  "Palpable: canalicular, upper scrotal, ectopic · Nonpalpable: intra-abdominal หรือ absent",
  "อุบัติการณ์: ครบกำหนด 1.0–4.6% · ก่อนกำหนด 1.1–45% · อายุ 1 ปี ~1%",
  "Retractile = ดึงลงถึงก้นถุงและค้างได้ → ไม่ใช่ UDT แต่ตรวจซ้ำทุกปี",
  "ลงเองส่วนใหญ่ภายใน 6 เดือน (corrected) → ส่งต่อที่ 6 เดือน · orchiopexy ภายใน 18 เดือน (AUA 2014)",
  "ลายมือไฟล์ 79: \"ลงไม่ถึง scrotum.\""],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — นิยามตรงกับสไลด์หน้า 19 และลายมือไฟล์ 79 · จุดที่ต้องระวังในส่วนถัดไปของสไลด์คือช่วงลงเอง: AUA 2014 และ EAU/ESPU 2025 ให้ส่วนใหญ่ลงภายใน 6 เดือน (corrected) หลังจากนั้นแทบไม่ลง ราย 10 เดือนจึงควรได้รับการผ่าตัด ไม่ใช่รอต่อ",
 mnemonic="<b>'Crypto-orchid = ไข่ซ่อน · ดึงลงค้างได้ = retractile'</b>",
 guide=GUD,
 variants=["เด็ก 3 ปีมีอัณฑะที่ปีก่อนอยู่ในถุงปกติ ตอนนี้อยู่สูงที่ขาหนีบดึงลงไม่ได้ → ascending (acquired) UDT ทำ orchiopexy",
  "ทารก 2 เดือนคลอดก่อนกำหนด 32 สัปดาห์ อัณฑะขวาอยู่ที่ external ring → UDT ที่ยังลงเองได้ นัดตรวจจนอายุ corrected 6 เดือน",
  "เด็ก 1 ปีคลำอัณฑะได้ที่ฝีเย็บข้างถุงอัณฑะ → ectopic testis (perineal) ลงเองไม่ได้ ทำ orchiopexy",
  "ทารกแรกเกิดคลำอัณฑะไม่ได้ทั้งสองข้าง ร่วมกับ hypospadias → สงสัย DSD (เช่น CAH ใน 46,XX) ตรวจ karyotype และ 17-OHP ด่วน"])

mk(Q, 40, [19],
 stem="A 7-month-old boy born at 34 weeks with low birth weight has a persistent left undescended testis palpable in the inguinal canal. The penis, right testis, and abdominal wall are normal, and he has had no previous surgery. His parents ask what caused it. Which statement best describes the etiology?",
 opts=["Perinatal torsion of a descended testis",
       "Entrapment after previous groin surgery",
       "Hypogonadotropic hypogonadism from Kallmann syndrome",
       "Deficient abdominal wall musculature",
       "Multifactorial hormonal and genetic influences"],
 interp="ทารกคลอดก่อนกำหนด น้ำหนักน้อย UDT ข้างเดียว คลำได้ อวัยวะเพศและผนังท้องปกติ ไม่เคยผ่าตัด = isolated UDT → ถามสาเหตุ ต้องรู้ว่า UDT ทั่วไปเป็น multifactorial",
 why="การเคลื่อนลงของอัณฑะมีสองระยะ: <b>transabdominal phase</b> (ราวสัปดาห์ 8–15) อาศัย <b>INSL3</b> จาก Leydig cell ทำให้ gubernaculum บวมยึดอัณฑะไว้ใกล้ internal ring ร่วมกับ AMH · <b>inguinoscrotal phase</b> (ราวสัปดาห์ 25–35) อาศัย<b>androgen</b> และ genitofemoral nerve (CGRP) นำ gubernaculum ลงถุงอัณฑะ ร่วมกับแรงดันในช่องท้อง · ขั้นใดสะดุดก็เกิด UDT ได้ ส่วนใหญ่ของ isolated UDT จึงเป็น<b>multifactorial</b>: ฮอร์โมน (HPG axis, androgen, INSL3) + พันธุกรรม (เช่น INSL3/RXFP2, androgen receptor, ประวัติครอบครัว) + มารดา/สิ่งแวดล้อม (preterm, LBW, SGA, มารดาสูบบุหรี่, endocrine disruptors) · <b>คลอดก่อนกำหนด</b>เป็น risk สำคัญเพราะระยะ inguinoscrotal จบช่วงไตรมาสสาม · สาเหตุเฉพาะ (Kallmann, prune belly, iatrogenic) มีลักษณะร่วมให้เห็น · สไลด์หน้า 19 ลายมือไฟล์ 79 <b>\"multifactorial { hormones / genetics\"</b>",
 wrong={
  "A":"Torsion ช่วงปริกำเนิดทำให้อัณฑะ<b>ฝ่อหายไป</b> (vanishing testis) คลำไม่ได้ ไม่ใช่อัณฑะที่ยังคลำได้ในขาหนีบ · จะถูกถ้าเด็ก 1 ปีคลำอัณฑะซ้ายไม่ได้ laparoscopy เห็น vessels ปลายตันเข้า internal ring จบที่ nubbin มี hemosiderin",
  "B":"Iatrogenic (trapped) UDT เกิดจากแผลเป็นดึงอัณฑะขึ้นหลังผ่าตัดขาหนีบ — เด็กในโจทย์ไม่เคยผ่าตัด · จะถูกถ้าเด็ก 3 ปีที่อัณฑะซ้ายเคยอยู่ในถุงปกติ หลัง herniotomy ซ้ายตอน 1 ปี อัณฑะถูกดึงขึ้นติดแผลที่ขาหนีบ ดึงลงไม่ได้",
  "C":"Kallmann syndrome (GnRH deficiency) ทำให้ androgen ต่ำ มักเป็น<b>UDT สองข้างร่วมกับ micropenis</b> และภายหลังพบ anosmia — ในโจทย์ข้างเดียว penis ปกติ · จะถูกถ้าทารก 6 เดือนมี UDT สองข้าง micropenis LH/FSH และ testosterone ต่ำใน mini-puberty พ่อไม่ได้กลิ่น",
  "D":"กล้ามเนื้อหน้าท้องขาด (<b>prune belly syndrome</b>) ทำให้แรงดันช่วยดันอัณฑะลงไม่พอ มักเป็น intra-abdominal UDT สองข้าง · จะถูกถ้าทารกแรกเกิดผนังท้องย่นหย่อนเหมือนลูกพรุน ทางเดินปัสสาวะขยายทั้งระบบ และคลำอัณฑะไม่ได้ทั้งสองข้าง",
 },
 trap="ช้อยผิดทุกข้อเป็นสาเหตุ UDT จริงในบางกลุ่ม — ตัวแยกคือหาลักษณะเฉพาะ (สองข้าง micropenis ผนังท้องผิดปกติ เคยผ่าตัด คลำไม่ได้) ถ้าไม่มีเลย = isolated UDT แบบ multifactorial",
 summary=["Isolated UDT = <b>multifactorial</b>: ฮอร์โมน + พันธุกรรม + มารดา/สิ่งแวดล้อม",
  "Transabdominal phase (สัปดาห์ 8–15): INSL3 + AMH → gubernaculum",
  "Inguinoscrotal phase (สัปดาห์ 25–35): androgen + genitofemoral nerve (CGRP) + แรงดันในท้อง",
  "Risk: preterm, LBW, SGA, มารดาสูบบุหรี่, ประวัติครอบครัว, endocrine disruptors",
  "Syndromic/เฉพาะ: Kallmann (สองข้าง + micropenis) · prune belly · iatrogenic หลังผ่าขาหนีบ",
  "ลายมือไฟล์ 79: \"▸ hormones ▸ genetic } multifactorial.\""],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 19 ตัวพิมพ์ไม่ได้บอกสาเหตุ แต่ลายมือไฟล์ 79 เขียนสองที่ว่า multifactorial (hormones, genetics) ตรงกับ EAU/ESPU 2025 และ Holcomb 2020 · guideline เพิ่มปัจจัยมารดา/สิ่งแวดล้อม (preterm, LBW, endocrine disruptors) ที่ลายมือไม่ได้เขียน ไม่ขัดกัน",
 mnemonic="<b>'ไข่ไม่ลง = หลายปัจจัย: Hormone + Gene + แม่/สิ่งแวดล้อม'</b>",
 guide=GUD,
 variants=["เด็กชาย 1 ปี UDT ข้างเดียว พี่ชายเคยผ่า orchiopexy → familial risk สูงขึ้น สนับสนุนองค์ประกอบทางพันธุกรรม",
  "ทารกที่มารดาสูบบุหรี่ตลอดการตั้งครรภ์ คลอดน้ำหนัก 2,100 g มี UDT → ปัจจัยมารดา/สิ่งแวดล้อมใน multifactorial",
  "ทารกแรกเกิด gastroschisis มีอัณฑะอยู่นอกผนังท้องร่วมกับลำไส้ → UDT จากผนังท้องผิดปกติ มักลงเองได้หลังปิดผนังท้อง",
  "ทารก hypotonia ดูดนมไม่ดี มี UDT สองข้างและ penis เล็ก → นึกถึง Prader-Willi syndrome ส่งตรวจพันธุกรรม"])

save(Q, OUT)

# ===== แก้หลังตรวจอิสระ + ตัดความยาว (rv29b · 8 ธ.ค. 2026) — ทับค่าหลัง mk · รันซ้ำได้ =====
def _fx(n, **kw):
    q = Q[str(n)]
    for k, v in kw.items():
        if k.startswith('w_'): q['wrong'][k[2:]] = v
        else: q[k] = v
def _r(n, field, old, new):
    q = Q[str(n)]
    if field.startswith('w_'):
        c = field[2:]; assert old in q['wrong'][c], (n, field, old); q['wrong'][c] = q['wrong'][c].replace(old, new)
    else:
        assert old in q[field], (n, field, old); q[field] = q[field].replace(old, new)
def _v(n, i, new):
    Q[str(n)]['variants'][i] = new

_r(31, 'w_B', 'จึงเจาะดูดร่วม sclerotherapy', 'จึงเจาะดูดบรรเทาชั่วคราว')
_fx(32, opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 15 ให้ผ่าเมื่อ persist เกิน 1–2 ปี ตรงกับ EAU/ESPU 2025 ที่เฝ้าดูอย่างน้อย 12 เดือนแล้วผูก processus vaginalis ทางขาหนีบ · สไลด์ไม่ได้บอกวิธีผ่า แต่ guideline ชัดว่าเด็กใช้ inguinal ligation ไม่ใช่ scrotal approach")
_v(32, 3, "เด็ก 4 ปีหลังผูก processus 2 สัปดาห์ ถุงยังบวมน้ำ → น้ำค้างในปลายถุง ยุบเอง เฝ้าดู")
_fx(33, opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 15 ระบุ Increase in size or pressure → Urgent evaluation สอดคล้องกับ EAU/ESPU 2025 ที่ผ่าเร็วเมื่อสงสัย hernia หรือพยาธิสภาพอัณฑะร่วม · ลายมือไฟล์ 79 อ้าง testicular atrophy เป็นเหตุผล พบไม่บ่อยแต่ไม่ขัด guideline")
_fx(34, opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 15 ให้ผ่าเร็วเมื่อ communicating hydrocele มีน้ำเข้าออกมาก ตรงกับ EAU/ESPU 2025 ที่ผ่าเร็วเมื่อสงสัย hernia ร่วม · ลายมือไฟล์ 79 เขียนว่าการกลายเป็น hernia 'โอกาสไม่มาก' — จริง แต่ถ้าเกิดคือ incarceration")
_r(34, 'w_E', 'ที่ยังไม่มี sign ของ strangulation', 'ที่ไม่มี strangulation')
_r(36, 'why', '(strapping เทปกาวมีข้อมูลจากญี่ปุ่นว่าเร่งการปิดระยะสั้นแต่ผิวแดงอักเสบ ~41% ยังไม่ใช่มาตรฐาน)', '(strapping เทปกาวมีข้อมูลว่าอาจเร่งการปิดแต่ผิวอักเสบบ่อย ยังไม่ใช่มาตรฐาน)')
_fx(36, w_A="การกดด้วยเหรียญเป็นความเชื่อพื้นบ้าน ไม่ช่วยให้ fascia ปิด ทำผิวเป็นแผลติดเชื้อ และเหรียญหลุดเสี่ยงกลืน — ไม่มีสถานการณ์ใดที่การรัดเหรียญเป็นการจัดการที่ดีที่สุด เพราะ hernia ที่ปิดได้ก็ปิดเองโดยไม่ต้องกด ส่วนที่ไม่ปิดต้องผ่าตัด",
    w_B="ผ่าตอน 6 เดือนเพิ่มความเสี่ยงดมยาในทารกโดยไม่จำเป็น เพราะ hernia ส่วนใหญ่ยังปิดเองได้ และก้อนที่ดูโตตอนร้องไม่ใช่เหตุผ่า · จะถูกถ้าเด็ก 5 ปีที่สะดือจุ่นยังอยู่ และรู fascia โตขึ้นจาก 1 เป็น 1.8 cm ในปีที่ผ่านมา")
_fx(37, opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงกับสไลด์หน้า 18 ข้อแรก Persistence lesion after age 4-5 และ APSA systematic review 2017 ที่ให้เฝ้าดูจนราว 4–5 ปีแล้วผ่าถ้ายังอยู่ · ลายมือไฟล์ 79 บันทึกว่าผ่าเพียงปีละ 2–3 ราย สะท้อนว่าส่วนใหญ่หายเอง ไม่ขัด guideline",
    w_E="Mesh repair เป็นแนวทางของ<b>ผู้ใหญ่</b> (EHS/AHS 2020: mesh เมื่อ defect ≥1 cm) — เด็กปิด fascia แบบ primary ได้ดี ไม่ต้องใส่วัสดุถาวร · จะถูกถ้าชาย 55 ปี BMI 38 มี umbilical hernia กลับเป็นซ้ำ defect 5 cm")
_fx(38, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 18 ให้ Large defect &gt;1.5 cm และลายมือทั้งไฟล์ 78 และ 79 เน้นว่าวัดที่ sheath ไม่ใช่ผิวหนัง · Holcomb 2020: บางศัลยแพทย์ผ่าเร็วใน proboscoid hernia ที่รูใหญ่ แต่รู 0.8 cm ในเด็ก 2 ปีมีโอกาสปิดเองสูง จึงเฝ้าดู",
    w_A="เกณฑ์ &gt;1.5 cm หมายถึง<b>รูที่ fascia</b> ไม่ใช่ความยาวผิวที่ยื่น ซึ่งหลอกตาได้ · ไม่มีสถานการณ์ใดที่ความยาวผิวที่ยื่นเป็นเหตุผลให้ผ่า เพราะทุกเกณฑ์วัดจากรู fascia อายุ หรืออาการ (รู fascia 2 cm ผ่าได้ไม่ว่าผิวยื่นเท่าใด)")
_fx(39, w_A="Retractile testis คืออัณฑะที่ลงครบแล้วแต่ cremasteric reflex ดึงขึ้น <b>ดึงลงถึงก้นถุงได้และค้างอยู่</b>หลังปล่อย — ในโจทย์ดึงลงไม่ได้ · จะถูกถ้าเด็ก 4 ปีพบอัณฑะขวาที่ขาหนีบ แต่ในห้องอุ่นรีดลงถึงก้นถุงได้และค้างอยู่",
    w_C="Testicular regression (vanishing testis) คืออัณฑะฝ่อหายจาก torsion ก่อนคลอด จึง<b>คลำไม่ได้</b> — ในโจทย์คลำได้ · จะถูกถ้าเด็ก 1 ปีคลำอัณฑะซ้ายไม่ได้ laparoscopy เห็น vas และ vessels ปลายตันเหนือ internal ring ไม่มีเนื้ออัณฑะ",
    w_E="Indirect inguinal hernia คือลำไส้ลงตาม processus vaginalis เป็นก้อนที่<b>โผล่เวลาร้อง ดันกลับเข้าท้องได้</b> อัณฑะยังอยู่ในถุง · จะถูกถ้าทารก 10 เดือนมีก้อนนุ่มขาหนีบขวาโผล่ตอนร้อง ดันกลับได้ silk glove sign บวก อัณฑะขวาอยู่ในถุงปกติ")
_v(39, 3, "ทารกแรกเกิดคลำอัณฑะซ้ายไม่ได้ องคชาตปกติ → นัดตรวจซ้ำ ส่งต่อที่ 6 เดือน")
_r(40, 'why', ' · สาเหตุเฉพาะ (Kallmann, prune belly, iatrogenic) มีลักษณะร่วมให้เห็น', '')
_fx(40, opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตัวพิมพ์สไลด์หน้า 19 ไม่ได้บอกสาเหตุ แต่ลายมือไฟล์ 79 เขียนสองที่ว่า multifactorial (hormones, genetics) ตรงกับ EAU/ESPU 2025 และ Holcomb 2020 · guideline เพิ่มปัจจัยมารดา/สิ่งแวดล้อม (preterm, LBW) ไม่ขัดกัน",
    w_C="Kallmann syndrome (GnRH deficiency) ทำให้ androgen ต่ำ มักเป็น<b>UDT สองข้างร่วมกับ micropenis</b> — ในโจทย์ข้างเดียว penis ปกติ · จะถูกถ้าทารก 6 เดือนมี UDT สองข้าง micropenis LH/FSH และ testosterone ต่ำช่วง mini-puberty")
_v(40, 2, "ทารก gastroschisis มีอัณฑะออกมานอกผนังท้องพร้อมลำไส้ → มักลงเองได้หลังปิดผนังท้อง")

save(Q, OUT)
