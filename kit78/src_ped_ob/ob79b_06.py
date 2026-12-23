from _save import save,mkap
P={}
K=lambda n:f'MDCU79|RoB|{n}'
P[K('อื่น ๆ 10')]=dict(
interp="ทารกคลอด<b>ไหล่ติด</b> แล้ว<b>มือขวาอ่อนแรง ไม่มี grasp reflex</b> ร่วมกับ<b>หนังตาขวาตก</b>ข้างเดียวกัน — ถามชื่อกลุ่มอาการที่ทำให้หนังตาตก ต้องโยงรอยโรคระดับ C8–T1 เข้ากับ sympathetic",
why="การดึงคอและแขนตอนไหล่ติดทำให้ brachial plexus ส่วนล่าง <b>C8–T1</b> ยืดหรือขาด กล้ามเนื้อมือจึงอ่อนแรงและ grasp หาย (<b>Klumpke palsy</b>) ราก T1 มี <b>preganglionic sympathetic</b> ที่ขึ้นไป superior cervical ganglion เมื่อเสียไป Müller muscle ไม่ทำงาน หนังตาจึงตกเล็กน้อยร่วมกับ miosis และ anhidrosis คือ <b>Horner syndrome</b> ซึ่งบ่งว่ารากประสาทขาดใกล้ไขสันหลัง พยากรณ์โรคจึงแย่กว่า Erb palsy · ไฟล์ไม่มีคีย์ ผู้จดเขียนแค่ <b>\"เด็กแรกเกิด ptosis\"</b> กับ 2 ช้อย คือ Horner syndrome และ down syndrome",
wrong=dict(
B="Down syndrome มี<b>ตาเฉียงขึ้น epicanthal fold และตัวอ่อนปวกเปียกทั้งตัว</b> ไม่ใช่หนังตาตกข้างเดียวกับมืออ่อนแรง — จะถูกถ้าเป็นทารก<b>ตัวอ่อนทั้งสองข้าง</b> ตาเฉียงขึ้น มี single palmar crease และฟังได้ murmur",
C="เส้นประสาทสมองคู่ที่ 7 เลี้ยง orbicularis oculi เมื่อเสียจึง<b>หลับตาไม่สนิท</b> ไม่ใช่หนังตาตก — จะถูกถ้าเป็นทารกคลอดด้วย <b>forceps</b> ร้องแล้วมุมปากเบี้ยวและตาข้างนั้นปิดไม่ลง",
D="Erb palsy เสีย <b>C5–C6</b> แขนหุบ หมุนเข้าใน คว่ำมือ แต่ <b>grasp ยังอยู่</b> และไม่มีหนังตาตก — จะถูกถ้าเป็นทารก 4,500 g หลังไหล่ติด แขนอยู่ท่า <b>waiter's tip</b> Moro ข้างนั้นหาย แต่กำมือได้",
E="Hypothyroidism แต่กำเนิดทำให้<b>ซึม ตัวเหลืองนาน ลิ้นโต สะดือจุ่น</b> อาการเป็นทั่วตัว — จะถูกถ้าเป็นทารก 3 สัปดาห์ <b>เหลืองนาน ท้องผูก ร้องเสียงแหบ</b> และ TSH คัดกรองสูง"),
trap="เห็นไหล่ติดแล้วตอบ <b>Erb palsy</b> ทันทีเพราะพบบ่อยที่สุด — ให้ดู<b>ตำแหน่งที่อ่อนแรง</b>: ไหล่กับศอก = C5–C6 ส่วน<b>มือกับ grasp = C8–T1</b> และเมื่อมีหนังตาตกร่วมคือ T1 sympathetic เสีย",
summary=["Horner syndrome: <b>ptosis เล็กน้อย + miosis + anhidrosis</b> จาก sympathetic เสีย รูม่านตายังตอบสนองต่อแสง",
"Erb (C5–C6): <b>waiter's tip · Moro หาย · grasp อยู่</b> พบบ่อยสุดและมักหายเอง",
"Klumpke (C8–T1): <b>มืออ่อนแรง · grasp หาย · อาจมี Horner</b>; พบเดี่ยว ๆ น้อยมาก",
"อัมพาตทั้งแขน (C5–T1) ร่วมกับ Horner = <b>พยากรณ์โรคแย่ที่สุด</b>",
"ตรวจร่วม: <b>คลำ clavicle, X-ray กระดูกต้นแขน และดูการหายใจ</b>เผื่อ phrenic nerve (C3–C5) เสีย",
"รักษา: <b>กายภาพเร็ว</b> ส่งต่อศูนย์เฉพาะทางเมื่อไม่ฟื้นใน 1 เดือน พิจารณาผ่าตัดราว <b>3–9 เดือน</b>",
"Horner ในเด็กที่<b>ไม่มีประวัติบาดเจ็บจากการคลอด</b> ต้องหา <b>neuroblastoma</b> ที่คอหรือทรวงอก"],
opinion="ไม่มีคีย์ในไฟล์ เลือก A <b>ความมั่นใจสูงสำหรับโจทย์ในเว็บ</b> — หนังตาตกข้างเดียวกับมืออ่อนแรงเข้ากับ T1 ชัด แต่เรื่องไหล่ติดกับช้อย C–E <b>เติมเอง</b> ข้อสอบจริงผู้จดจำได้แค่ \"ptosis\" กับ 2 ช้อย ซึ่ง Horner ก็ยังเหมาะกว่า Down",
variants=["ทารก 4,600 g หลังไหล่ติด แขนหุบคว่ำมือ กำมือได้ → <b>Erb palsy (C5–C6)</b>",
"ทารกหลังไหล่ติด หายใจเร็ว X-ray กะบังลมขวายกสูง → <b>phrenic nerve palsy (C3–C5)</b>",
"ทารก 5 เดือน หนังตาซ้ายตก รูม่านตาเล็ก คลอดปกติ คลำก้อนที่คอ → <b>หา neuroblastoma</b>",
"ทารกหลังคลอดยาก ขยับแขนขวาน้อย คลำกรอบแกรบที่ไหปลาร้า → <b>clavicle fracture</b>"],
mnemonic="<b>\"Erb = ไหล่ · Klumpke = มือ · T1 = Horner\"</b>",
guide="ACOG Task Force Report: Neonatal Brachial Plexus Palsy (2014); Nelson Textbook of Pediatrics 22nd ed. (Birth Injuries)")

P[K('อื่น ๆ 11')]=dict(
interp="หญิง 16 ปี <b>primary amenorrhea</b> เต้านมและขนหัวหน่าวปกติ แต่ช่องคลอดเป็น<b>ถุงตัน</b> — ต้องแยก Müllerian agenesis กับ androgen insensitivity ถามการตรวจที่ให้<b>คำวินิจฉัยชี้ขาด</b>",
why="ช่องคลอดตันร่วมกับเต้านมปกติเหลือสองโรคหลัก <b>MRKH</b> คือ 46,XX ที่ท่อ Müllerian ไม่เจริญ รังไข่ปกติจึงมีเต้านมและ<b>ขนหัวหน่าวปกติ</b> ส่วน <b>CAIS</b> คือ 46,XY ที่ androgen receptor เสีย อัณฑะสร้าง AMH ทำให้ไม่มีมดลูก testosterone เปลี่ยนเป็น estrogen จึงมีเต้านม แต่<b>ขนน้อยหรือไม่มี</b> ทั้งคู่ภาพ ultrasound ไม่เห็นมดลูกเหมือนกัน ตัวแยกคือ <b>karyotype</b> ร่วมกับ testosterone และผลเปลี่ยนการดูแลเรื่องอวัยวะสืบพันธุ์ในท้อง · ไฟล์ไม่มีคีย์ ผู้จดเขียน <b>\"blind vaginal pouch def diag\"</b> และช้อยแรก ultrasound ช้อยสองว่าง",
wrong=dict(
A="Ultrasound เป็น<b>ภาพแรกที่ควรทำ</b>เพื่อดูว่ามีมดลูกและไตครบไหม แต่ทั้ง MRKH และ CAIS ไม่เห็นมดลูกเหมือนกันจึงไม่ชี้ขาด — จะถูกถ้าเป็นเด็ก 14 ปี <b>ปวดท้องน้อยทุกเดือน</b> มีก้อนที่ท้องน้อย สงสัยเลือดคั่งในช่องคลอด",
B="Laparoscopy ลุกล้ำและ<b>ไม่จำเป็นต่อการวินิจฉัย</b>เมื่อมี MRI กับ karyotype — จะถูกถ้าเป็นหญิง 18 ปีที่รู้ว่าเป็น MRKH แล้ว<b>ปวดท้องน้อยเป็นรอบ</b> สงสัย rudimentary horn ที่มีเยื่อบุหรือ endometriosis",
D="FSH บอกว่ารังไข่ทำงานหรือไม่ แต่เต้านมปกติแปลว่า<b>มี estrogen อยู่แล้ว</b> — จะถูกถ้าเป็นหญิง 16 ปี <b>เต้านมไม่ขึ้น ตัวเตี้ย คอมีพังผืด</b> และมีมดลูก สงสัย Turner syndrome",
E="Progestin challenge ใช้ดูว่ามี estrogen และ<b>ทางออกปกติ</b> จึงใช้ไม่ได้เมื่อไม่มีมดลูก — จะถูกถ้าเป็นหญิง 26 ปี ประจำเดือน<b>เคยมาแล้วขาด 6 เดือน</b> hCG ลบ TSH และ prolactin ปกติ"),
trap="เลือก <b>ultrasound</b> เพราะเป็นการตรวจแรกที่ทำจริง — ให้ดูคำว่า <b>definitive</b>: ultrasound บอกแค่ว่าไม่มีมดลูก ส่วน <b>XX หรือ XY</b> คือคำตอบชี้ขาด และขนหัวหน่าวช่วยเดาก่อนผลออก (ปกติ = MRKH, น้อย = CAIS)",
summary=["Primary amenorrhea: ไม่มีประจำเดือนที่<b>อายุ 15 ปีแม้มีเต้านม</b> หรือ 13 ปีที่ยังไม่มีเต้านม",
"MRKH: <b>46,XX · ขนปกติ · testosterone ระดับหญิง</b> · รังไข่ปกติ ไม่มีมดลูก",
"CAIS: <b>46,XY · ขนน้อยมาก · testosterone ระดับชาย</b> · มีอัณฑะในช่องท้องหรือขาหนีบ",
"MRKH ต้องหา<b>ความผิดปกติของไตและกระดูกสันหลัง</b>ร่วม เพราะพบได้บ่อย",
"CAIS: ตัดอัณฑะ<b>หลังเข้าวัยสาวเต็มที่</b> เพื่อลดเสี่ยง germ cell tumor แล้วให้ estrogen",
"สร้างช่องคลอด: <b>vaginal dilator เป็นทางเลือกแรก</b> สำเร็จมากกว่า 90% เริ่มเมื่อพร้อม",
"แยกจาก <b>imperforate hymen</b>: ปวดท้องเป็นรอบ เยื่อโป่งสีม่วง มีมดลูก → hymenectomy"],
opinion="ไม่มีคีย์ในไฟล์ เลือก C <b>ความมั่นใจปานกลางถึงสูง</b> — คำว่า \"def diag\" ชี้ไปที่การแยก XX กับ XY แต่ผู้จดจำได้แค่ช้อย ultrasound ในทางปฏิบัติ ACOG ให้ทำ<b>ภาพ + testosterone + karyotype ร่วมกัน</b> ไม่ใช่ทำอย่างเดียว",
variants=["หญิง 17 ปี เต้านมโต ขนหัวหน่าวแทบไม่มี ช่องคลอดตัน → <b>CAIS (46,XY)</b>",
"เด็ก 13 ปี ปวดท้องทุกเดือน เยื่อพรหมจารีโป่งสีม่วง → <b>imperforate hymen ทำ hymenectomy</b>",
"หญิง MRKH ถามว่ามีลูกที่เป็นพันธุกรรมตัวเองได้ไหม → <b>ได้ ด้วย IVF + อุ้มบุญ</b>",
"หญิง 16 ปี ไม่มีเต้านม มีมดลูก FSH 80 ส่งอะไรต่อ → <b>karyotype หา 45,X</b>"],
mnemonic="<b>\"ขนมี = MRKH (XX) · ขนหาย = CAIS (XY)\"</b>",
guide="ACOG Committee Opinion No. 728: Müllerian Agenesis (2018); Berek & Novak's Gynecology 17th ed. 2025")

P[K('Gyn Anatomy 1')]=dict(
interp="ถามเอ็นที่เป็น<b>ตัวพยุงหลักของมดลูก</b> ช้อยเป็นคู่ จึงต้องรู้ว่าเอ็นใดรับน้ำหนักจริง เอ็นใดเป็นแค่<b>เยื่อหุ้มหรือทางผ่านหลอดเลือด</b> ถ้ามีตัวผิดแม้หนึ่งตัวก็ตัดทั้งช้อย",
why="มดลูกและส่วนบนของช่องคลอดแขวนไว้ด้วย <b>uterosacral–cardinal ligament complex</b> (DeLancey level I) cardinal ligament เป็น parametrium หนาจากปากมดลูกไปผนังเชิงกรานด้านข้าง กันไม่ให้เลื่อนลงและเอียงข้าง ส่วน uterosacral ดึงปากมดลูกไปด้านหลังหา sacrum ทำให้มดลูกวางอยู่บน <b>levator ani</b> ซึ่งเป็นตัวพยุงแบบ active เมื่อสองเอ็นนี้ยืดหรือขาดจึงเกิด <b>apical prolapse</b> ส่วน round, broad และ infundibulopelvic แทบไม่รับน้ำหนัก · ตรงคีย์ในไฟล์โจทย์ที่เขียน <b>\"ตอบ D.\"</b> และไฟล์ Key เขียน D",
wrong=dict(
A="มี cardinal ถูกหนึ่งตัว แต่ <b>round ligament</b> แค่ช่วยให้มดลูกคว่ำหน้า ยืดได้มากขณะตั้งครรภ์ — ไม่มีสถานการณ์ใดที่ round ligament เป็นตัวรับน้ำหนักหลัก; บทบาทเด่นคือหญิง 22 สัปดาห์<b>ปวดเสียวขาหนีบเมื่อเปลี่ยนท่า</b>",
B="มี uterosacral ถูกหนึ่งตัว แต่ขาด <b>cardinal ligament</b> ซึ่งแข็งแรงที่สุด — ไม่มีสถานการณ์ใดที่คู่นี้เป็นตัวพยุงหลัก เพราะ round ligament ไปจบที่ <b>labia majora</b> ไม่ได้ยึดกับกระดูกเชิงกราน",
C="ทั้งสองตัวไม่ใช่ตัวพยุง broad ligament เป็นแค่<b>เยื่อบุช่องท้องสองชั้น</b>คลุมมดลูกและท่อนำไข่ — ไม่มีสถานการณ์ใดที่คู่นี้กันมดลูกหย่อนได้ เพราะ<b>ตัดได้ในการผ่าตัดโดยมดลูกไม่เลื่อนลง</b>",
E="Infundibulopelvic ligament เป็นทางผ่านของ <b>ovarian artery และ vein</b> ยึดรังไข่ ไม่ใช่มดลูก — ไม่มีสถานการณ์ใดที่เป็นตัวพยุงมดลูก; ความสำคัญคือหญิงที่ทำ <b>oophorectomy</b> ต้องหา ureter ก่อนหนีบเอ็นนี้"),
trap="เลือกช้อยที่มี <b>round ligament</b> เพราะเห็นเด่นชัดตอนผ่าตัดและยึดกับมดลูกจริง — round ligament ให้<b>ทิศทาง ไม่ได้ให้แรงพยุง</b> วิธีตัดช้อย: มี round หรือ broad อยู่ในคู่ใดให้ตัดทิ้งทันที",
summary=["ตัวพยุงหลักของมดลูก: <b>cardinal + uterosacral ligament</b> (passive) และ <b>levator ani</b> (active)",
"DeLancey level I: <b>uterosacral–cardinal</b> → เสียแล้วเกิด uterine/vault prolapse",
"Level II: <b>arcus tendineus fascia pelvis</b> → cystocele, rectocele; level III: <b>perineal body</b>",
"Round ligament: จาก cornu ผ่าน inguinal canal ไป <b>labia majora</b> ทำให้มดลูกคว่ำหน้า",
"IP ligament = <b>ovarian vessels</b>; utero-ovarian ligament เชื่อมรังไข่กับมดลูก",
"Ureter ลอด<b>ใต้ uterine artery</b> ห่างปากมดลูกราว 1.5–2 cm ในฐาน cardinal ligament",
"ผ่าตัดแก้ apical prolapse: <b>uterosacral หรือ sacrospinous suspension, sacrocolpopexy</b>"],
opinion="เห็นด้วยกับคีย์ D <b>ความมั่นใจสูง</b> — ทั้งไฟล์โจทย์และไฟล์ Key ตอบตรงกัน และเป็นคู่เดียวที่<b>ถูกทั้งสองตัว</b> ผู้จดหมายเหตุว่า \"ตรงแอค yuzu\" แปลว่าออกซ้ำ ข้อควรเสริมคือ levator ani สำคัญไม่แพ้กันแต่ไม่อยู่ในช้อย",
variants=["หญิง 60 ปี ปากมดลูกโผล่พ้น hymen 2 cm ระดับพยุงใดเสีย → <b>level I (uterosacral–cardinal)</b>",
"ขณะหนีบ uterine artery ใน hysterectomy อวัยวะใดเสี่ยงที่สุด → <b>ureter</b>",
"หญิง 20 สัปดาห์ ปวดจี๊ดขาหนีบขวาเวลาลุก ไม่มีไข้ → <b>round ligament pain</b>",
"ตัดรังไข่ต้องหนีบเอ็นใดซึ่งมีหลอดเลือดรังไข่ → <b>infundibulopelvic ligament</b>"],
mnemonic="<b>\"US–Cardinal ยก · Round แค่คว่ำ · Broad แค่คลุม · IP แค่เลือด\"</b>",
guide="Berek & Novak's Gynecology 17th ed. 2025 (Anatomy); ACOG Practice Bulletin No. 214: Pelvic Organ Prolapse (2019)")

P[K('Gyn Anatomy 2')]=dict(
interp="ถามต้นกำเนิดของ<b>ไตถาวร (metanephros)</b> ช้อยใช้ชื่อคล้ายกันคือ mesonephric, metanephric, paramesonephric และ ureteric bud ต้องจำว่าไตเกิดจาก<b>สองส่วนที่เหนี่ยวนำกัน</b>",
why="ไตมี 3 รุ่นคือ pronephros, mesonephros และ <b>metanephros</b> รุ่นสุดท้ายเป็นไตถาวร เริ่มราว<b>สัปดาห์ที่ 5</b> เมื่อ <b>ureteric bud</b> งอกจาก mesonephric duct เข้าไปใน <b>metanephric mesoderm</b> สองส่วนเหนี่ยวนำกัน bud แตกแขนงเป็น<b>ureter, renal pelvis, calyx และ collecting duct</b> ส่วน mesoderm กลายเป็น<b>nephron ตั้งแต่ glomerulus ถึง distal tubule</b> ถ้า bud ไม่งอกหรือไม่ไปถึง mesoderm จะเกิด renal agenesis · ตรงคีย์ในไฟล์โจทย์ที่เขียน <b>\"ตอบ D\"</b> และไฟล์ Key เขียน D หมายเหตุว่าตรงแอค 77A",
wrong=dict(
A="Metanephric mesoderm ถูก แต่ mesonephric duct เป็นแค่<b>ต้นทางที่ ureteric bud งอกออกมา</b> ไม่ได้กลายเป็นไตโดยตรง — ไม่มีสถานการณ์ใดที่คู่นี้สร้างไตถาวรได้ เพราะ<b>ขาดระบบท่อรวม</b>ที่มาจาก bud",
B="Paramesonephric (Müllerian) duct กลายเป็น<b>ท่อนำไข่ มดลูก และช่องคลอดส่วนบน</b> ไม่ใช่ไต — ไม่มีสถานการณ์ใดที่ท่อนี้สร้างเนื้อไต; แต่ความผิดปกติมัก<b>พบร่วมกัน</b> เช่นหญิง MRKH ที่ไม่มีไตข้างหนึ่ง",
C="คู่นี้คือ <b>mesonephros ไตชั่วคราว</b>ที่ทำงานช่วงปลายไตรมาสแรกแล้วเสื่อมไป — จะถูกถ้าเป็นการหาต้นกำเนิดของ<b>ท่อสืบพันธุ์ในทารกชาย</b> คือ epididymis, vas deferens และ efferent ductule",
E="Ureteric bud ถูก แต่ขาด <b>metanephric mesoderm</b> ที่จะเป็น nephron — ไม่มีสถานการณ์ใดที่คู่นี้ได้ไตที่กรองได้ เพราะ<b>ได้แค่ท่อกับ trigone</b> โดยไม่มี glomerulus"),
trap="สับสนคำว่า <b>meso- กับ meta-</b> — meso = ไตชั่วคราวที่กลายเป็นท่อเพศชาย ส่วน <b>meta = ไตถาวร</b> และจำว่า ureteric bud เป็น \"กิ่ง\" ที่งอกจาก mesonephric duct จึงมีช้อยลวงที่ใส่ mesonephric duct แทน bud",
summary=["ไตถาวร = <b>ureteric bud + metanephric mesoderm</b> เริ่มราวสัปดาห์ที่ 5",
"Ureteric bud → <b>ureter, renal pelvis, calyx, collecting duct</b>",
"Metanephric mesoderm → <b>glomerulus, Bowman capsule, PCT, loop of Henle, DCT</b>",
"ไตเลื่อนจากเชิงกรานขึ้นสู่ระดับเอว; <b>horseshoe kidney ติดที่ inferior mesenteric artery</b>",
"Bilateral renal agenesis → <b>oligohydramnios → Potter sequence</b> ปอดแฟบ",
"Bud แบ่งก่อนกำหนด → <b>duplicated ureter</b>; bud ไม่งอก → ไม่มีไตข้างนั้น",
"Mesonephric (Wolffian) = <b>ท่อชาย</b>; paramesonephric (Müllerian) = <b>ท่อหญิง</b> จึงตรวจไตเมื่อมดลูกผิดปกติ"],
opinion="เห็นด้วยกับคีย์ D <b>ความมั่นใจสูง</b> — ทั้งสองไฟล์ตอบ D และเป็น embryology ที่คงที่ไม่ขึ้นกับ guideline โจทย์ถามคำว่า kidney เฉย ๆ จึงหมายถึง<b>ไตถาวร</b> ถ้าระบุ mesonephros คำตอบจะต่างออกไป",
variants=["ทารก 20 สัปดาห์ ไม่มีน้ำคร่ำ ไม่เห็นไตทั้งสองข้าง ปอดเป็นอย่างไร → <b>pulmonary hypoplasia</b>",
"หญิงพบ uterus didelphys ควรตรวจอะไรเพิ่ม → <b>ultrasound ไต</b>",
"Collecting duct มาจากโครงสร้างใด → <b>ureteric bud</b>",
"หญิงมีถุงน้ำข้างผนังช่องคลอดด้านหน้า–ข้าง จากท่อใดหลงเหลือ → <b>mesonephric duct (Gartner cyst)</b>"],
mnemonic="<b>\"Bud = ท่อ · Blastema = กรอง\"</b> (ureteric bud + metanephric)",
guide="Langman's Medical Embryology 15th ed. 2023 (Urogenital System); Berek & Novak's Gynecology 17th ed. 2025 (Embryology)")

P[K('Gyn Anatomy 3')]=dict(
interp="ถามกล้ามเนื้อที่บุ<b>ผนังด้านข้างของ pelvic cavity</b> ช้อยเป็นกล้ามเนื้อเชิงกรานทั้งหมด จึงต้องแยก<b>ผนังข้าง ผนังหลัง พื้น และ perineum</b> ออกจากกัน",
why="ผนังด้านข้างของ true pelvis คือกระดูก ilium กับ ischium และ obturator membrane ที่บุด้วย <b>obturator internus</b> กล้ามเนื้อนี้ออกจากเชิงกรานทาง <b>lesser sciatic foramen</b> ไปเกาะ greater trochanter ทำหน้าที่หมุนต้นขาออก พังผืดของมันหนาเป็น <b>arcus tendineus levator ani</b> ให้ levator ani เกาะ และเป็นผนังของ pudendal (Alcock) canal ส่วน piriformis อยู่ผนังหลัง levator ani กับ coccygeus เป็นพื้น · ตรงคีย์ในไฟล์โจทย์ที่เขียน <b>\"ตอบ B.\"</b> และไฟล์ Key เขียน B",
wrong=dict(
A="Piriformis บุ<b>ผนังด้านหลัง (posterolateral)</b> จาก sacrum ผ่าน greater sciatic foramen — จะถูกถ้าเป็นหญิง 40 ปี <b>ปวดก้นร้าวลงขาเมื่อนั่งนาน</b> และกดเจ็บลึกตรงจุดที่ sciatic nerve ออกจากเชิงกราน",
C="Levator ani เป็น<b>พื้นเชิงกราน (pelvic floor)</b> ไม่ใช่ผนัง แม้จะเกาะจากพังผืดของ obturator internus — จะถูกถ้าเป็นหญิงหลังคลอดยากหลายครั้งที่<b>ฝึก Kegel</b> เพื่อเสริมกล้ามเนื้อพยุงอวัยวะ",
D="Coccygeus เป็นส่วนหลังของ <b>pelvic diaphragm</b> ทาบบน sacrospinous ligament จึงเป็นพื้น — จะถูกถ้าเป็นหญิง 65 ปีที่ทำ <b>sacrospinous ligament fixation</b> แล้วเย็บผ่านกล้ามเนื้อที่ทาบเอ็นนี้",
E="Ischiocavernosus อยู่ใน <b>superficial perineal pouch</b> นอก pelvic cavity คลุม crus ของ clitoris — ไม่มีสถานการณ์ใดที่เป็นผนังเชิงกราน เพราะอยู่<b>ใต้ perineal membrane</b>"),
trap="เลือก <b>piriformis</b> เพราะรู้ว่าเป็นกล้ามเนื้อผนังเชิงกรานเหมือนกัน — แยกด้วยรูที่ออก: <b>piriformis ออก greater sciatic foramen (หลัง)</b> ส่วน <b>obturator internus ออก lesser (ข้าง)</b> และ levator เป็นพื้นเสมอ",
summary=["ผนังข้าง: <b>obturator internus</b>; ผนังหลัง: <b>sacrum + piriformis</b>; ผนังหน้า: pubic symphysis",
"พื้น (pelvic diaphragm): <b>levator ani + coccygeus</b>",
"Levator ani: <b>puborectalis, pubococcygeus, iliococcygeus</b> เลี้ยงด้วย S3–S4 และ pudendal",
"Pudendal nerve (<b>S2–S4</b>) อ้อม ischial spine เข้า Alcock canal → จุดทำ <b>pudendal block</b>",
"Obturator nerve (<b>L2–L4</b>) ทอดผนังข้าง เสี่ยงขณะเลาะ pelvic node → <b>หุบขาไม่ได้</b>",
"Obturator sign: หมุนต้นขาเข้าแล้วปวด = <b>pelvic appendicitis หรือหนองในเชิงกราน</b>",
"Superficial perineal pouch: <b>ischiocavernosus, bulbospongiosus, superficial transverse perineal</b>"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — ทั้งสองไฟล์ตอบ B และเป็น anatomy พื้นฐานที่ไม่เปลี่ยน ข้อควรระวังคือ piriformis บางตำราเรียก <b>posterolateral wall</b> แต่เมื่อมี obturator internus ในช้อยให้ตอบตัวนี้เสมอ",
variants=["หลังเลาะ pelvic lymph node หญิงหุบต้นขาซ้ายไม่ได้ → <b>obturator nerve injury</b>",
"แพทย์ทำ pudendal block ใช้จุดสังเกตใด → <b>ischial spine</b>",
"ชาย 20 ปี ปวดท้องน้อยขวา ปวดมากเมื่องอสะโพกแล้วหมุนเข้าใน → <b>pelvic appendicitis</b>",
"กล้ามเนื้อใดเป็นพื้นเชิงกรานหลักที่ฉีกบ่อยเมื่อคลอดยาก → <b>levator ani (puborectalis)</b>"],
mnemonic="<b>\"OI = ข้าง · Piri = หลัง · Levator = พื้น\"</b>",
guide="Gray's Anatomy for Students 5th ed. 2023 (Pelvis and Perineum); Berek & Novak's Gynecology 17th ed. 2025 (Anatomy)")

P[K('Gyn Anatomy 4')]=dict(
interp="ถามตรงว่า<b>ทำหมันชาย (vasectomy)</b> ตัดที่โครงสร้างใด ช้อยเรียงตามทางเดินอสุจิ ต้องเลือกจุดที่<b>กั้นอสุจิได้โดยไม่กระทบฮอร์โมน</b>และเข้าถึงง่าย",
why="อสุจิเดินจาก seminiferous tubule → efferent ductule → epididymis → <b>vas deferens</b> → ejaculatory duct → urethra Vasectomy ตัดและอุด <b>vas deferens ในถุงอัณฑะ</b> ซึ่งอยู่ตื้น คลำได้ใน spermatic cord จึงทำใต้ยาชาได้ อัณฑะยังสร้าง testosterone ตามปกติ อารมณ์เพศ การแข็งตัว และปริมาณน้ำอสุจิแทบไม่เปลี่ยน เพราะน้ำอสุจิส่วนใหญ่มาจาก <b>seminal vesicle และต่อมลูกหมาก</b> อสุจิที่ค้างทำให้ยังไม่หมันทันที · ตรงคีย์ในไฟล์โจทย์ที่เขียน <b>\"C.\"</b> และไฟล์ Key เขียน C",
wrong=dict(
A="การตัดอัณฑะ (orchiectomy) ทำให้<b>ขาด testosterone</b> จึงไม่ใช่วิธีคุมกำเนิด — จะถูกถ้าเป็นชาย 75 ปี <b>มะเร็งต่อมลูกหมากแพร่กระจาย</b> ที่เลือก surgical castration หรือชาย 25 ปีมีก้อนที่อัณฑะ",
B="Epididymis เป็นที่อสุจิ<b>เจริญเต็มที่และเก็บสะสม</b> ท่อขดละเอียด ตัดแล้วต่อคืนยาก — จะถูกถ้าเป็นชาย 45 ปี ปวดถุงอัณฑะเรื้อรังจาก<b>ก้อนที่ epididymis</b> รักษาด้วยยาไม่ได้ผล จึงทำ epididymectomy",
D="Efferent ductule เป็นท่อเล็กมากหลายเส้นเชื่อม <b>rete testis กับ epididymis</b> — ไม่มีสถานการณ์ใดที่เลือกตัดเพื่อทำหมัน เพราะเล็กและ<b>เข้าถึงยากโดยไม่บาดเจ็บอัณฑะ</b>",
E="Ejaculatory duct อยู่<b>ในต่อมลูกหมาก</b> ถ้าอุดจะทำให้น้ำอสุจิน้อยด้วย — จะถูกถ้าเป็นชายมีบุตรยาก <b>น้ำอสุจิน้อย ไม่มีตัวอสุจิ</b> TRUS เห็น seminal vesicle โป่ง ซึ่งรักษาโดยผ่าเปิดท่อนี้"),
trap="ลังเลระหว่าง <b>epididymis กับ vas deferens</b> เพราะอยู่ติดกัน — ชื่อหัตถการบอกอยู่แล้ว <b>vas-ectomy = ตัด vas</b> และอย่าลืมว่า<b>ยังไม่หมันทันที</b> ซึ่งต่างจากหมันหญิงและออกสอบคู่กันบ่อย",
summary=["Vasectomy ตัด <b>vas deferens ในถุงอัณฑะ</b> ใต้ยาชา ไม่กระทบ testosterone",
"หลังทำต้อง<b>คุมกำเนิดต่อจนตรวจน้ำอสุจิผ่าน</b> เริ่มตรวจได้ตั้งแต่ 8 สัปดาห์",
"เกณฑ์ผ่าน (AUA 2026): <b>ไม่พบอสุจิ หรือไม่เคลื่อนไหว ≤100,000 ตัว/mL</b>",
"อัตราล้มเหลวราว <b>0.15% ในปีแรก</b> ต่ำกว่าหมันหญิง (ราว 0.5%) และเสี่ยงผ่าตัดน้อยกว่า",
"ทางเดินอสุจิ <b>SEVEN UP</b>: Seminiferous, Epididymis, Vas, Ejaculatory, Urethra, Penis",
"ภาวะแทรกซ้อน: <b>เลือดคั่ง ติดเชื้อ sperm granuloma และปวดเรื้อรัง 1–2%</b>",
"ไม่เพิ่มเสี่ยงมะเร็งต่อมลูกหมากหรือโรคหัวใจ; ให้ถือเป็น<b>วิธีถาวร</b> แม้ต่อหมันได้"],
opinion="เห็นด้วยกับคีย์ C <b>ความมั่นใจสูง</b> — ทั้งสองไฟล์ตอบ C และเป็นนิยามของหัตถการ จุดที่มักถามต่อคือ<b>ต้องตรวจน้ำอสุจิก่อนหยุดคุมกำเนิด</b> ซึ่งต่างจากหมันหญิงที่ได้ผลทันที",
variants=["ชายทำหมันมา 2 สัปดาห์ ถามว่าเลิกใช้ถุงยางได้ไหม → <b>ยัง รอผลน้ำอสุจิตั้งแต่ 8 สัปดาห์</b>",
"ชายกังวลว่าทำหมันแล้วนกเขาไม่ขัน → <b>ให้ความมั่นใจ ฮอร์โมนไม่เปลี่ยน</b>",
"หลังทำหมัน 3 เดือน พบอสุจิไม่เคลื่อนไหว 50,000 ตัว/mL → <b>หยุดคุมกำเนิดได้</b>",
"คู่สมรสมีบุตรพอแล้ว วิธีหมันใดเสี่ยงน้อยกว่า → <b>vasectomy</b>"],
mnemonic="<b>\"Vas-ectomy = ตัด Vas · รอ ≥8 สัปดาห์แล้วตรวจน้ำ\"</b>",
guide="AUA Guideline: Vasectomy (2026); CDC U.S. Selected Practice Recommendations for Contraceptive Use (2024)")

P[K('Gyn Anatomy 5')]=dict(
interp="ขณะ<b>ทำหมันหญิงแบบ tubal resection</b> ต้องรู้ความสัมพันธ์ของโครงสร้างที่<b>มุมมดลูก (cornu)</b> เพื่อไม่ตัดผิดเส้น ช้อยบอกตำแหน่งหน้า–หลังของท่อนำไข่กับเอ็นข้างเคียง",
why="ที่ cornu มี 3 โครงสร้างเรียงจาก<b>หน้าไปหลัง คือ round ligament → fallopian tube → utero-ovarian ligament</b> round ligament เป็นเส้นกลมคล้ายท่อ จึงเป็น<b>เส้นที่ถูกผูกผิดบ่อยที่สุด</b> รู้ว่ามันอยู่หน้าต่อท่อนำไข่จะช่วยเลือกเส้นถัดมาทางหลัง แล้วต้อง<b>ไล่ตามท่อไปจนเห็น fimbria</b> ก่อนผูกและตัดเสมอ และส่งชิ้นเนื้อยืนยัน · ไฟล์ไม่มีคีย์ (ช่องเฉลยว่าง) ผู้จดเขียนโจทย์ว่า <b>\"ความรู้ anatomy ที่จะช่วยคือ?\"</b> และช้อย B ว่า \"Round ligament is anterior to fallopian tube\"",
wrong=dict(
A="กลับทิศ ท่อนำไข่อยู่<b>หน้าต่อ</b> utero-ovarian ligament ไม่ใช่หลัง — ไม่มีสถานการณ์ใดที่กายวิภาคปกติเป็นแบบนี้ เพราะ utero-ovarian ligament เป็นตัว<b>หลังสุดของสามเส้น</b>และต่อไปถึงรังไข่",
C="กลับลำดับทั้งหมด round ligament อยู่<b>หน้าสุด</b> ส่วน utero-ovarian อยู่หลังสุด — ไม่มีสถานการณ์ใดที่สองเส้นนี้สลับกัน; ถ้าเส้นที่จับ<b>ไปจบที่รังไข่</b> แปลว่าจับ utero-ovarian ligament ผิดเส้น",
D="Round ligament ทอด<b>อยู่ภายในรอยพับด้านหน้าของ broad ligament</b> จึงไม่ได้แยกอยู่หน้าและไม่ช่วยหาท่อ — ไม่มีสถานการณ์ใดที่ข้อนี้ช่วยระบุท่อนำไข่ เพราะ broad ligament <b>คลุมทุกโครงสร้างอยู่แล้ว</b>",
E="Uterosacral อยู่ด้านหลังจริง แต่เกาะที่<b>ระดับปากมดลูก</b> ห่างจาก cornu มาก — จะถูกถ้าเป็นหญิง 58 ปีทำ <b>uterosacral ligament suspension</b> แก้ apical prolapse ซึ่งต้องหาเอ็นนี้ทางด้านหลัง"),
trap="เลือก E เพราะเป็น<b>ข้อความที่จริง</b> — โจทย์ถามว่าอะไร<b>ช่วยหาท่อนำไข่ตอนผ่าตัด</b> จึงต้องเป็นเส้นที่อยู่ติดกันและหยิบผิดได้ คือ <b>round ligament</b> ที่ cornu ไม่ใช่เอ็นที่ปากมดลูก",
summary=["ที่ cornu จากหน้าไปหลัง: <b>round ligament → tube → utero-ovarian ligament</b>",
"ยืนยันท่อทุกครั้งโดย<b>ไล่จนเห็น fimbria</b>; เส้นที่ผูกผิดบ่อยสุดคือ <b>round ligament</b>",
"Pomeroy: ยกท่อเป็นห่วง ผูกด้วย <b>plain gut แล้วตัด</b> ปลายจะแยกจากกันเมื่อไหมละลาย",
"ทำหลังคลอด: แผล<b>ใต้สะดือ</b> เพราะยอดมดลูกอยู่ระดับสะดือ ทำใน 24–48 ชั่วโมง",
"ล้มเหลวสะสม 10 ปีราว <b>1.85% (CREST)</b>; ถ้าตั้งครรภ์ต้องคิดถึง <b>ectopic pregnancy</b>",
"ACOG สนับสนุน <b>opportunistic salpingectomy</b> เพื่อลดเสี่ยงมะเร็งรังไข่ชนิด serous",
"คุยก่อนทำ: เป็นวิธี<b>ถาวร</b> เสี่ยงเสียใจภายหลังสูงในหญิง <b>อายุ &lt;30 ปี</b> และมี LARC เป็นทางเลือก"],
opinion="ไม่มีคีย์ในไฟล์ เลือก B <b>ความมั่นใจสูง</b> — ช้อย A กับ C ผิดกายวิภาค ช้อย D กับ E ไม่ช่วยหาท่อ เหลือ B ที่<b>ทั้งจริงและใช้ได้ตอนผ่าตัด</b> คำว่า \"at the uterine cornu\" เติมเองให้โจทย์ชัดขึ้น",
variants=["ผลชิ้นเนื้อหลังทำหมันเป็น smooth muscle ไม่มี lumen → <b>ตัดผิดเป็น round ligament ต้องคุมกำเนิดต่อ</b>",
"หญิงทำหมัน 3 ปีก่อน ขาดประจำเดือน ปวดท้อง hCG บวก → <b>คิดถึง ectopic pregnancy</b>",
"ก่อนตัดท่อ ขั้นตอนยืนยันที่สำคัญที่สุด → <b>ไล่ท่อไปเห็น fimbria</b>",
"หญิง 24 ปี ลูก 1 คน ลังเลเรื่องหมัน ควรเสนออะไร → <b>LARC (IUD/ยาฝัง)</b>"],
mnemonic="<b>\"R–T–O หน้าไปหลัง\"</b> = Round · Tube · Ovarian ligament",
guide="ACOG Practice Bulletin No. 208: Benefits and Risks of Sterilization (2019); ACOG Committee Opinion No. 774: Opportunistic Salpingectomy (2019)")

P[K('Gyn Dysmenorrhea 1')]=dict(
interp="หญิง 46 ปี มีบุตรแล้ว <b>endometriosis รุนแรง ปวดจนทำงานไม่ได้</b> และ <b>DMPA 6 เดือนไม่ได้ผล</b> — ถามขั้นถัดไปหลังยากลุ่มแรกล้มเหลว ว่าควรเปลี่ยนยาหรือผ่าตัดเลย",
why="รอยโรค endometriosis โตด้วย <b>estrogen</b> เมื่อ progestin (DMPA) ไม่ได้ผล ขั้นถัดไปของการรักษาด้วยยาคือกด hypothalamic–pituitary–ovarian axis ให้มากขึ้น <b>GnRH antagonist</b> (elagolix, relugolix) จับ receptor ที่ pituitary ทำให้ LH/FSH และ estradiol ลด<b>ทันทีโดยไม่มี flare</b> กินได้ และปรับขนาดได้ ใช้ร่วมกับ <b>add-back therapy</b> เพื่อลดร้อนวูบวาบและกระดูกบาง จึงควรลองก่อนผ่าตัดใหญ่ โดยหญิงวัยนี้ใกล้หมดประจำเดือนซึ่งอาการมักดีขึ้นเอง · ตรงคีย์ในไฟล์โจทย์และไฟล์ Key ที่เขียน <b>\"B.\"</b>",
wrong=dict(
A="Danazol กดรังไข่ได้แต่เป็น androgen ทำให้<b>สิว ขนดก เสียงห้าว ไขมันผิดปกติ และพิษต่อตับ</b> จึงแทบไม่ใช้แล้ว — จะถูกถ้าเป็นหญิงที่<b>ใช้ GnRH analog และ progestin ไม่ได้ทุกตัว</b> และยอมรับผลข้างเคียงได้",
C="Laser ablation รักษารอยโรคตื้นและเก็บมดลูกไว้ แต่<b>กลับเป็นซ้ำบ่อย</b> และไม่เหมาะกับโรครุนแรง — จะถูกถ้าเป็นหญิง 30 ปี <b>อยากมีบุตร</b> endometriosis ระยะ I–II และมีบุตรยาก",
D="TAH อย่างเดียวเหลือรังไข่และรอยโรคนอกมดลูก จึง<b>ยังปวดซ้ำได้</b> — จะถูกถ้าเป็นหญิง 45 ปี มีบุตรพอ ปวดประจำเดือนและเลือดมากจาก <b>adenomyosis</b> ที่ยาไม่ได้ผล และไม่มีรอยโรคในเชิงกราน",
E="TAH + BSO เป็นการรักษา<b>เด็ดขาดแต่เป็นขั้นท้าย</b> และทำให้หมดประจำเดือนทันที — จะถูกถ้าเป็นหญิง 48 ปี มีบุตรพอ <b>ล้มเหลวทั้ง progestin และ GnRH analog</b> และรับความเสี่ยงของการขาด estrogen ได้"),
trap="เห็นอายุ 46 ปี มีลูกพอ และปวดรุนแรงจึงตอบ <b>TAH + BSO</b> — โจทย์บอกว่าเพิ่งล้มเหลว<b>ยาตัวเดียว</b> ยังมียาขั้นที่สองที่ได้ผล ให้ไล่ตามลำดับ <b>NSAID/CHC/progestin → GnRH analog → ผ่าตัด</b>",
summary=["ลำดับยา: <b>NSAID + CHC/progestin → GnRH agonist หรือ antagonist + add-back → aromatase inhibitor</b>",
"GnRH antagonist: ออกฤทธิ์<b>ทันที ไม่มี flare กินได้</b>; agonist ฉีด มี flare 1–2 สัปดาห์แรก",
"Elagolix <b>150 mg/วัน ได้ถึง 24 เดือน</b> หรือ 200 mg วันละ 2 ครั้ง ได้ไม่เกิน 6 เดือน",
"Relugolix 40 mg + E2 + norethindrone = <b>มี add-back ในเม็ดเดียว</b> ใช้ได้ถึง 24 เดือน",
"ผลข้างเคียงหลัก: <b>ร้อนวูบวาบ และ bone mineral density ลด</b> ให้แคลเซียม วิตามิน D",
"ACOG CPG No. 11 (2026): <b>วินิจฉัยจากอาการและตรวจร่างกายแล้วเริ่มรักษาได้</b> ไม่ต้องส่องกล้องก่อน",
"ผ่าตัดเมื่อ<b>ยาไม่ได้ผล มีบุตรยาก endometrioma ใหญ่ หรืออุดตันลำไส้/ท่อไต</b>"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจปานกลางถึงสูง</b> — ตรงกับการเลื่อนขั้นยาก่อนผ่าตัด แต่หญิง 46 ปีมีบุตรพอและปวดมาก<b>การผ่าตัดก็เป็นทางเลือกที่ยอมรับได้</b>หลังคุยกัน แนวทาง ACOG ปี 2026 ออกเฉพาะการวินิจฉัย ส่วนการรักษากำลังจัดทำ",
variants=["หญิง 24 ปี ปวดประจำเดือนมาก สงสัย endometriosis ยังไม่เคยรักษา → <b>NSAID + CHC/progestin</b>",
"หญิงได้ leuprolide 3 เดือน ร้อนวูบวาบมาก ควรเพิ่มอะไร → <b>add-back therapy</b>",
"หญิง 32 ปี endometrioma 6 cm ปวดมาก ทำอะไร → <b>laparoscopic cystectomy</b>",
"หญิงกำลังจะเริ่ม elagolix แต่มี osteoporosis อยู่แล้ว → <b>ห้ามใช้ เลือกวิธีอื่น</b>"],
mnemonic="<b>\"Progestin พลาด → GnRH → มีดทีหลัง\"</b>",
guide="ESHRE Guideline: Endometriosis (2022); ACOG Clinical Practice Guideline No. 11: Diagnosis of Endometriosis (2026)")
ap=mkap(P,K)
ap('อื่น ๆ 10','variants',3,' หายเอง ตรึงแขนไว้')
ap('อื่น ๆ 11','summary',4,' และเฝ้ากระดูกบาง')
ap('อื่น ๆ 11','summary',3,' จึงทำ renal ultrasound ทุกราย')
ap('อื่น ๆ 11','variants',0,' ยืนยันด้วย karyotype')
ap('Gyn Anatomy 1','variants',1,' เพราะลอดใต้หลอดเลือดนี้')
ap('Gyn Anatomy 2','summary',0,' และผลิตปัสสาวะราวสัปดาห์ที่ 10')
ap('Gyn Anatomy 2','summary',2,' และเป็นต้นกำเนิดของ Wilms tumor')
ap('Gyn Anatomy 2','variants',1,' เพราะมักไม่มีไตข้างหนึ่ง')
ap('Gyn Anatomy 3','summary',0,' และ obturator membrane')
ap('Gyn Anatomy 3','variants',1,' แล้วฉีดยาชาใกล้ sacrospinous ligament')
ap('Gyn Anatomy 4','summary',0,' และไม่กระทบการแข็งตัวหรือความรู้สึกทางเพศ')
ap('Gyn Anatomy 4','summary',4,' (N = Nothing)')
ap('Gyn Anatomy 4','summary',1,' เพราะยังมีอสุจิค้างในท่อส่วนปลาย')
ap('Gyn Anatomy 4','variants',3,' ทำใต้ยาชาและล้มเหลวน้อยกว่าหมันหญิง')
ap('Gyn Anatomy 5','summary',0,' ท่อจึงเป็นเส้นกลาง')
ap('Gyn Anatomy 5','variants',2,' ทั้งสองข้าง')
save(P,'data_obgyn','zq79B_06')
