import sys;sys.path.insert(0,'parts/sigyne/y6');from mk6 import *
F('SI126|Ro415–416|44',
 interp="ถามผลฮอร์โมนที่<b>เป็นลักษณะเฉพาะของ PCOS</b> มากที่สุด — ต้องรู้ว่าแกนของโรคคือ <b>hyperandrogenism</b> ส่วน TSH และ prolactin เป็นการตรวจเพื่อตัดโรคเลียนแบบ",
 why="GnRH pulse ที่ถี่ทำให้ <b>LH เด่นกว่า FSH</b> LH ร่วมกับ insulin กระตุ้น <b>theca cell สร้าง androgen</b> ส่วน insulin ยังกดตับไม่ให้สร้าง SHBG free testosterone จึงสูง เกิดสิว ขนดก และ follicle หยุดโตกลางทาง การวินิจฉัยใช้ <b>2 ใน 3 ข้อ</b> คือ hyperandrogenism (อาการหรือผลเลือด), ไม่ตกไข่, และ PCO บน ultrasound หรือ AMH สูงในผู้ใหญ่ หลังตัดโรคอื่น ส่วน estradiol ไม่ต่ำ และ progesterone ต่ำเพราะไม่มี corpus luteum",
 tail="ไฟล์เฉลย C พร้อมจดว่าอีกฉบับมีช้อย <b>“FSH normal, LH high, E normal”</b> ซึ่งเป็นแนวคิดเดียวกัน",
 wrong=dict(
  A="TSH สูงคือ <b>primary hypothyroidism</b> ทำให้ระดูผิดปกติและอ้วนคล้ายกัน จึงตรวจเพื่อตัดออก — จะถูกถ้าเป็นหญิง 34 ปี ระดูห่าง เพลีย <b>หนาวง่าย ท้องผูก คอโต</b> ไม่มีสิวหรือขนดก",
  B="Prolactin สูงกด GnRH จนไม่ตกไข่ เป็น<b>โรคที่ต้องตัดออก</b>ก่อนวินิจฉัย PCOS — จะถูกถ้าเป็นหญิง 27 ปี ขาดระดู 6 เดือน <b>น้ำนมไหลสองข้าง</b> ปวดศีรษะ และลานสายตาแคบด้านข้าง",
  D="Estrogen ใน PCOS <b>ไม่ต่ำ</b> เพราะ follicle เล็กยังสร้างได้และไขมันเปลี่ยน androgen เป็น estrone — จะถูกถ้าเป็นหญิง 36 ปี ขาดระดู 8 เดือน <b>ร้อนวูบวาบ ช่องคลอดแห้ง</b> FSH 60 IU/L",
  E="Progesterone สูงต้องมี <b>corpus luteum หลังตกไข่</b> แต่ PCOS ส่วนใหญ่ไม่ตกไข่จึงต่ำ — จะถูกถ้าเป็นหญิง 26 ปี <b>รอบ 28 วันสม่ำเสมอ</b> เจาะเลือดวันที่ 21 เพื่อยืนยันว่ามีการตกไข่"),
 trap="จำว่า PCOS ไม่ตกไข่แล้วเลือก <b>estrogen ต่ำ</b> — ที่จริง estrogen ยังพอจนเยื่อบุหนาได้ ตัวที่ขาดคือ <b>progesterone</b> ส่วน TSH และ prolactin ที่สูงกลับทำให้<b>คิดถึงโรคอื่น</b>แทน PCOS",
 summary=[
  "PCOS ในผู้ใหญ่: ครบ <b>2 ใน 3</b> คือ hyperandrogenism, ไม่ตกไข่, PCO หรือ AMH สูง",
  "ผลเลือดที่ใช้: <b>total และ free testosterone</b> (หรือ free androgen index) เจาะขณะไม่ได้กิน COC",
  "ฮอร์โมนอื่น: <b>LH สูง, FSH ปกติหรือค่อนต่ำ, E2 ปกติ, SHBG ต่ำ</b>; LH:FSH ไม่อยู่ในเกณฑ์",
  "ตรวจเพื่อตัดโรคอื่น: <b>TSH, prolactin, 17-OHP ตอนเช้า</b> และการตั้งครรภ์ทุกราย",
  "Testosterone สูงมากหรือเสียงห้าวเร็วใน 2–3 เดือน → หา <b>androgen-secreting tumor</b>",
  "Unopposed estrogen เสี่ยง <b>endometrial hyperplasia</b> จึงต้องให้มีเลือดออกอย่างน้อยทุก 3 เดือน",
  "คัดกรองร่วม: <b>75-g OGTT, lipid, ความดัน, ซึมเศร้า</b> และถามอาการ sleep apnea"],
 opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — testosterone เป็นตัวเดียวที่อยู่ในเกณฑ์ของ <b>International PCOS Guideline 2023</b> ผลปกติไม่ตัดโรคเมื่อมีขนดกชัดเจน · ปี 2026 เริ่มใช้ชื่อใหม่ว่า PMOS",
 mnemonic="<b>“PCOS: T ขึ้น · E คงที่ · P หาย”</b>",
 guide="International Evidence-based PCOS Guideline (2023); ACOG Practice Bulletin No. 194: Polycystic Ovary Syndrome (2018); Berek & Novak's Gynecology 17th ed. (2025) — PCOS",
 variants=[
  "หญิง 24 ปี ระดูห่าง ขนดก 17-OHP ตอนเช้าสูง ยืนยันอย่างไร → <b>ACTH stimulation test</b>",
  "หญิง 29 ปี ระดูห่างและ PCO บน US แต่ testosterone ปกติ ไม่มีขนดก วินิจฉัยได้ไหม → <b>ได้ ครบ 2 ใน 3</b>",
  "หญิง 41 ปี หัวล้าน clitoromegaly ใน 3 เดือน ทำอะไรต่อ → <b>TVS และ CT adrenal</b>",
  "เด็กหญิง 15 ปี สงสัย PCOS ใช้ ultrasound วินิจฉัยได้ไหม → <b>ไม่ใช้ภายใน 8 ปีหลัง menarche</b>"])
S('SI124|Ro401–402|4','SI126|Ro415–416|44',
 tail="ไฟล์เฉลย C โดยอธิบายว่า estrogen <b>คงที่ไม่ต่ำ</b> ส่วน TSH และ prolactin สูงเป็นโรคเลียนแบบ",
 opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ช้อยไม่มี LH มาแข่ง จึงเหลือ androgen ตัวเดียวที่เข้ากับโรค A และ B เป็นสิ่งที่<b>ต้องปกติ</b>ก่อนวินิจฉัย ส่วน D กับ E ขัดกับกลไก anovulation ที่ยังมี estrogen")
S('SI124|Ro411–412|24','SI126|Ro415–416|44',
 tail="ไฟล์เฉลย C ให้ <b>free/total testosterone</b> เป็นผลเลือดประจำโรค และไม่มีบันทึกเพิ่มจากผู้สอบ",
 opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — Ro411–412 ออกคู่กับข้อกลไก insulin ซึ่งลงท้ายที่ androgen เหมือนกัน ข้อควรระวังคือ <b>COC ทำให้ testosterone ต่ำลวง</b> ควรหยุดยาราว 3 เดือนก่อนเจาะ")

F('SI134|Ro402|42',
 interp="ถามกลไกที่ <b>prolactin สูงทำให้ไม่ตกไข่</b> — ต้องไล่แกน HPO ว่ารอยขัดอยู่ที่ <b>hypothalamus</b> ไม่ใช่ที่รังไข่หรือตัวรับ จึงคาดผล FSH, LH และ E2 ได้ด้วย",
 why="Prolactin ที่สูงออกฤทธิ์ผ่าน <b>kisspeptin neuron</b> ใน hypothalamus ทำให้ <b>GnRH pulse ลดลง</b> ต่อมใต้สมองจึงหลั่ง LH และ FSH น้อย follicle ไม่โต ไม่มี estradiol สูงพอจะเกิด LH surge จึงไม่ตกไข่ เริ่มจาก luteal phase สั้น แล้วเป็นระดูห่างจนขาดระดู ภาพรวมคือ <b>hypogonadotropic hypogonadism</b> ถ้านานจะกระดูกบาง กลไกเดียวกันนี้ทำให้แม่ที่ให้นมไม่มีระดู ส่วนยาแก้คือ <b>dopamine agonist</b> เพราะ dopamine เป็นตัวยับยั้ง prolactin ตามปกติ",
 tail="ไฟล์เฉลยไฮไลต์ช้อยเดียวที่จดได้คือ <b>“กด GnRH”</b>",
 wrong=dict(
  B="ยาที่ปิด estrogen receptor คือกลุ่ม <b>SERM/SERD</b> ส่วน prolactin มีตัวรับของตัวเอง — <b>ไม่มีสถานการณ์ใดที่ prolactin ปิด estrogen receptor</b> เพราะเป็นคนละตัวรับกัน",
  C="FSH ใน hyperprolactinemia <b>ต่ำหรือปกติ</b> เพราะ GnRH ถูกกด FSH สูงบอกว่ารังไข่เสื่อม — จะถูกถ้าเป็นหญิง 35 ปี ไม่ตกไข่เพราะ <b>POI</b> มีร้อนวูบวาบ FSH 55 IU/L และ prolactin ปกติ",
  D="Follicle <b>ยังอยู่ครบ</b> แค่ไม่ถูกกระตุ้น พอ prolactin ลดก็ตกไข่ได้อีก — จะถูกถ้าเป็นหญิง 30 ปี ขาดระดูถาวรหลังได้ <b>cyclophosphamide</b> หรือฉายรังสีเชิงกราน และ AMH ต่ำมาก",
  E="SHBG สูงเกิดจาก <b>estrogen กิน ตั้งครรภ์ หรือ hyperthyroidism</b> ทำให้ free hormone ลดแต่ไม่ใช่เหตุหลักที่ไม่ตกไข่ — จะถูกถ้าเป็นหญิง 28 ปี ใจสั่น น้ำหนักลด ระดูห่าง และ <b>TSH ต่ำมาก</b>"),
 trap="คิดว่า prolactin ไปทำลายหรือปิดรังไข่โดยตรง — ให้จำว่ารังไข่<b>ปกติแต่ไม่ได้รับคำสั่ง</b> FSH/LH จึง<b>ต่ำหรือปกติ ไม่ใช่สูง</b> และกลับมาตกไข่ได้ภายในไม่กี่เดือนหลังให้ cabergoline",
 summary=[
  "Prolactin สูง → <b>GnRH pulse ลด</b> → LH/FSH ต่ำ → E2 ต่ำ → ไม่ตกไข่",
  "Dopamine <b>ยับยั้ง</b> prolactin ส่วน <b>TRH กระตุ้น</b> hypothyroidism จึงทำให้ prolactin สูง ต้องตรวจ TSH ทุกราย",
  "สาเหตุที่ต้องตัดก่อน: <b>ตั้งครรภ์ ให้นม ยา (antipsychotic, metoclopramide) hypothyroidism ไตวาย</b>",
  "Prolactin <b>&gt;200 ng/mL</b> ชี้ macroprolactinoma; สูงเล็กน้อยร่วมกับก้อนใหญ่ให้คิดถึง <b>stalk effect</b>",
  "สูงโดยไม่มีสาเหตุอธิบาย → <b>MRI pituitary</b>; macroadenoma ตรวจ<b>ลานสายตา</b>",
  "ยาแรกของ prolactinoma คือ <b>cabergoline</b> แม้ก้อนใหญ่; ผ่าตัดเมื่อดื้อหรือทนยาไม่ได้",
  "ผลจาก E2 ต่ำนาน: <b>กระดูกบาง ช่องคลอดแห้ง</b> และ progestin challenge อาจให้ผลลบ"],
 opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงไฮไลต์และสรีรวิทยา แม้ผู้จดจำช้อยได้ตัวเดียว กลไกรองที่มีรายงานคือ prolactin รบกวนรังไข่โดยตรง แต่<b>ทางหลักคือกด GnRH</b> เพราะให้ GnRH เป็นจังหวะแล้วตกไข่ได้",
 mnemonic="<b>“Prolactin สูง = สมองคิดว่ากำลังให้นม → ปิด GnRH”</b>",
 guide="Endocrine Society Guideline: Hyperprolactinemia (2011); Berek & Novak's Gynecology 17th ed. (2025) — Amenorrhea and hyperprolactinemia; Williams Gynecology 4th ed. (2020) — Amenorrhea",
 variants=[
  "หญิง 30 ปี กิน risperidone แล้วน้ำนมไหล ขาดระดู ทำอะไรก่อน → <b>UPT แล้วปรึกษาจิตแพทย์เปลี่ยนยา</b>",
  "หญิง 26 ปี ก้อน 14 mm ที่ pituitary prolactin 480 ng/mL → <b>cabergoline</b>",
  "หญิง 38 ปี prolactin 45 TSH 60 ระดูห่าง → <b>levothyroxine</b> ก่อน ยังไม่ต้อง MRI",
  "หญิงให้นมอย่างเดียว คลอด 4 เดือน ไม่มีระดู โอกาสตั้งครรภ์ → <b>ต่ำกว่า 2% (LAM)</b>"])

S('SI134|Ro403|41','SI133|Ro401|1',
 interp="หญิงที่<b>เต้านมยังเป็น Tanner 1</b> PCT ลบแต่ EPCT บวก แปลว่าไม่มี estrogen แต่<b>มดลูกและทางออกใช้ได้</b> — ถามโรค ซึ่งเหลือกลุ่มสมองกับกลุ่มรังไข่ให้แยกกัน",
 tail="คีย์ Ro403 ติ๊กทั้ง <b>Kallmann และ Turner</b> จดว่า “แยกด้วยปริมาณ Gonadotropin (FSH, LH)”",
 wrong=dict(
  D="Asherman คือพังผืดในโพรงมดลูก <b>EPCT จะลบ</b> และเต้านมปกติเพราะรังไข่ทำงาน — จะถูกถ้าเป็นหญิง 30 ปี ขาดระดูหลัง<b>ขูดมดลูก</b> เต้านมปกติ แต่ EPCT ไม่มีเลือดออก",
  E="Imperforate hymen ทำให้เลือดคั่งข้างใน <b>EPCT จึงไม่มีเลือดให้เห็น</b> และเต้านมขึ้นตามวัย — จะถูกถ้าเป็นหญิง 14 ปี Tanner 4 <b>ปวดท้องทุกเดือน</b> เยื่อพรหมจารีโป่งสีคล้ำ"),
 opinion="ตอบ A ได้แต่<b>ความมั่นใจต่ำ</b> — คีย์ Ro403 และไฟล์ Key รวมให้ทั้ง Kallmann กับ Turner เพราะไม่มี FSH หรือความสูงช่วยแยก ข้อมูลจริงจึง<b>ถูกได้ทั้ง A และ B</b> ที่ตอบ A เพราะข้อเดียวกันของปีก่อนเฉลยไว้แบบนี้")
R('SI134|Ro403|41',k1="ลายมือ: ใต้คำว่า Breast ขีดเส้นพร้อมลูกศรชี้ไป E ในวงกลม · เหนือ tanner stage I “= ไม่มี breast” · เหนือ Progestin challenge test neg “= ไม่มี E” · PECT ถูกวงและขีดฆ่า แก้เป็น “E-PCT” · เหนือ pos มีลูกศร “= uterus ทำงานได้ ถ้ามี hormone &lt; E, P” · ปีกกาคร่อมช้อย A กับ B “แยกด้วยปริมาณ Gonadotropin (FSH, LH)” แตกเป็น “Kallman = hypogonadotropic hypogonadism” และ “Turner = hypergonadotropic hypogonadism” (ขีดเส้นใต้ hypo และ hyper) · รูป/สไลด์ที่แปะ: ไม่มี · ติ๊กถูกทั้งช้อย A (หมึกม่วง) และ B (หมึกเขียว)")

F('SI127|Ro401–402|10',
 interp="หญิง 18 ปี primary amenorrhea แต่<b>เต้านม Tanner 4</b> และ<b>ช่องคลอดเป็นถุงตัน</b> = มี estrogen แต่ไม่มีมดลูก — ถามการตรวจที่แยก MRKH ออกจาก androgen insensitivity",
 why="เต้านมที่ขึ้นดีบอกว่ามี estrogen ส่วนช่องคลอดตันบอกว่า<b>ท่อ Müllerian ไม่เจริญ</b> เหลือ 2 โรค: <b>MRKH (46,XX)</b> รังไข่ปกติ ขนหัวหน่าวปกติ testosterone ระดับหญิง กับ <b>complete androgen insensitivity (46,XY)</b> มีอัณฑะที่สร้าง AMH ทำให้มดลูกฝ่อ ขนน้อย testosterone ระดับชาย <b>karyotype</b> จึงแยกได้เด็ดขาดและเปลี่ยนการรักษา เพราะ 46,XY ต้องวางแผนตัด gonad หลังวัยสาวเพื่อลดเสี่ยงมะเร็ง น้ำหนัก 42 kg (BMI ราว 16) อธิบายถุงตันไม่ได้",
 tail="ไฟล์เฉลย C และเตือนว่า <b>serum testosterone</b> ก็ช่วยแยกสองโรคนี้ได้",
 wrong=dict(
  A="Prolactin ใช้เมื่อขาดระดูโดย<b>มีมดลูกและช่องคลอดปกติ</b> ไม่อธิบายถุงตัน — จะถูกถ้าเป็นหญิง 18 ปี เต้านมปกติ ยังไม่มีระดู ช่องคลอดลึกปกติ และมี <b>น้ำนมไหลกับปวดศีรษะ</b>",
  B="17-OHP ใช้หา <b>CAH จากขาด 21-hydroxylase</b> ซึ่งยังมีมดลูก เด่นที่ androgen เกิน — จะถูกถ้าเป็นหญิง 18 ปี ยังไม่มีระดู ตัวเตี้ย <b>ขนดก clitoromegaly</b> และ US เห็นมดลูกปกติ",
  D="Estradiol ตอบแค่ว่ามี estrogen ซึ่ง<b>เต้านม Tanner 4 บอกแล้ว</b> และปกติได้ทั้งสองโรค — <b>ไม่มีสถานการณ์ใดที่ E2 แยก MRKH จาก CAIS</b> เพราะ CAIS เปลี่ยน testosterone เป็น E2 ได้",
  E="FSH/LH ใช้แยกรังไข่กับสมองเมื่อ<b>เต้านมไม่ขึ้น</b> แต่ใน MRKH ปกติจึงไม่ช่วย — จะถูกถ้าเป็นหญิง 16 ปี <b>Tanner 1</b> ไม่มีระดู ช่องคลอดและมดลูกปกติ ต้องแยก Turner กับ Kallmann"),
 trap="เห็นน้ำหนัก 42 kg แล้วคิดถึง hypothalamic amenorrhea จึงเลือก <b>FSH/LH</b> — ให้เริ่มที่<b>เต้านมกับมดลูก</b>เสมอ ผอมแค่ไหนก็ไม่ทำให้<b>ช่องคลอดเป็นถุงตัน</b> ซึ่งเป็นปัญหาแต่กำเนิด",
 summary=[
  "มีเต้านม + ไม่มีมดลูก = <b>MRKH หรือ CAIS</b> ซึ่งแยกกันด้วย karyotype ร่วมกับระดับ testosterone",
  "MRKH: <b>46,XX ขนปกติ</b> testosterone ระดับหญิง รังไข่ตกไข่ตามปกติ จึงอาจปวดกลางรอบได้",
  "CAIS: <b>46,XY ขนน้อย testosterone ระดับชาย</b> ญาติฝ่ายแม่อาจเป็นเหมือนกัน (X-linked) และอาจคลำอัณฑะได้ที่ขาหนีบ",
  "MRKH ต้องตรวจ<b>ไต (US) และกระดูกสันหลัง</b> พบความผิดปกติร่วมบ่อย",
  "CAIS: ตัด gonad <b>หลังวัยสาวสมบูรณ์</b> แล้วให้ estrogen อย่างเดียว เพราะไม่มีมดลูก",
  "สร้างช่องคลอด: <b>vaginal dilator เป็นทางแรก</b> ผ่าตัดเมื่อไม่ได้ผล เริ่มเมื่อผู้ป่วยพร้อม",
  "ถุงตัน + ปวดท้องเป็นรอบ + มีก้อนเลือด → <b>transverse vaginal septum</b> หรือ imperforate hymen",
  ],
 opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — เป็นช้อยเดียวที่แยก 46,XX กับ 46,XY ได้ ในเวชปฏิบัติจะทำ <b>pelvic ultrasound และ testosterone</b> พร้อมกัน แต่ไม่มีให้เลือก ความสูงและน้ำหนักใส่มาเป็นตัวลวง",
 mnemonic="<b>“มีนม ไม่มีมดลูก → นับโครโมโซม: XX = MRKH · XY = CAIS”</b>",
 guide="ACOG Committee Opinion 651 — Menstruation in Girls and Adolescents (2015); ACOG Committee Opinion 728 — Müllerian Agenesis (2018); Williams Gynecology 4th ed. (2020) — Amenorrhea",
 variants=[
  "หญิง 17 ปี 46,XX ช่องคลอดตัน ไม่มีมดลูก ตรวจอะไรเพิ่ม → <b>renal ultrasound</b>",
  "หญิง 20 ปี CAIS เต้านมสมบูรณ์แล้ว ต้องทำอะไรกับอัณฑะในท้อง → <b>คุยเรื่อง gonadectomy</b>",
  "หญิง MRKH อยากมีลูกทางพันธุกรรม → <b>IVF ด้วยไข่ตนเองและตั้งครรภ์แทน</b>",
  "หญิง 13 ปี เต้านม Tanner 4 ปวดท้องทุกเดือน เยื่อพรหมจารีโป่งสีคล้ำ → <b>hymenotomy แบบ cruciate</b>"])
S('SI127|Ro407–408|14','SI127|Ro401–402|10',
 tail="ไฟล์เฉลย C ให้ karyotype เป็น<b>การตรวจชี้ขาด</b> และเป็นคำตอบที่ข้อสอบคาดหวัง",
 opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — คำตอบเดียวกันออกซ้ำสอง rotation ในปีนี้ E เป็นตัวลวงที่ใกล้สุดเพราะใช้บ่อยใน primary amenorrhea แต่<b>FSH/LH ปกติใน MRKH</b> จึงไม่บอกว่าเป็นโรคใด")

F('SI124|Ro405–406|2',
 interp="ถามฮอร์โมนที่เป็น<b>ตัวสั่งให้ไข่ตกโดยตรง</b> — ต้องแยกฮอร์โมนที่ทำให้ follicle โต ฮอร์โมนที่ส่งสัญญาณย้อนกลับ และฮอร์โมนที่ทำให้ <b>follicle แตก</b>",
 why="เมื่อ estradiol จาก dominant follicle สูงเกินราว <b>200 pg/mL นานประมาณ 50 ชั่วโมง</b> feedback เปลี่ยนเป็นบวก เกิด <b>LH surge</b> LH ทำให้ oocyte เดินต่อจาก prophase I ถึง <b>metaphase II</b> ทำให้ granulosa cell เริ่มสร้าง progesterone และกระตุ้น prostaglandin กับเอนไซม์ย่อยผนัง follicle จนแตก ไข่ตกราว <b>34–36 ชั่วโมงหลังเริ่ม surge</b> หรือ 10–12 ชั่วโมงหลัง LH สูงสุด ใน IVF จึงฉีด hCG ซึ่งจับตัวรับเดียวกันแทน LH แล้วเก็บไข่ก่อนตก",
 tail="ไฟล์เฉลย A ระบุ <b>midcycle LH surge</b> และเวลา 34–36 ชั่วโมงตรงกัน",
 wrong=dict(
  B="FSH ทำให้ <b>follicle โตและสร้าง aromatase</b> มียอดเล็กพร้อม LH แต่ไม่ใช่ตัวสั่งหลัก — จะถูกถ้าเป็นหญิง 29 ปี <b>hypogonadotropic</b> ต้องเลือกฮอร์โมนที่กระตุ้นให้ follicle เริ่มโตก่อน",
  C="Estradiol เป็น<b>ตัวเปิด LH surge</b> ผ่าน positive feedback แต่ไม่ได้ทำให้ follicle แตกเอง — จะถูกถ้าเป็นหญิงรอบปกติวันที่ 12 ที่หาว่าฮอร์โมนใดจากรังไข่<b>ไปกระตุ้นต่อมใต้สมอง</b>",
  D="GnRH หลั่งเป็นจังหวะจาก hypothalamus สั่งต่อมใต้สมองอีกทอด จึงเป็น<b>ตัวอ้อม</b> — จะถูกถ้าเป็นหญิง 24 ปี <b>Kallmann syndrome</b> ที่ฮอร์โมนต้นทางขาดตั้งแต่กำเนิดจนไม่ตกไข่",
  E="Progesterone ขึ้นเล็กน้อยก่อนตกไข่ช่วยเสริม surge แต่<b>สูงจริงหลังตกไข่</b> จาก corpus luteum — จะถูกถ้าเป็นหญิงรอบ 28 วัน เจาะเลือด<b>วันที่ 21</b> เพื่อยืนยันว่าไข่ตกไปแล้ว"),
 trap="สับสนระหว่าง<b>ตัวจุดชนวน surge</b> (estradiol) กับ<b>ตัวที่ทำให้ไข่ตก</b> (LH) — ให้ไล่ลำดับ E2 สูงค้าง → LH surge → ไข่ตก → progesterone สูง คำว่า trigger of ovulation จึงหยุดที่ LH",
 summary=[
  "ลำดับกลางรอบ: <b>E2 สูงค้างราว 2 วัน → LH surge → ไข่ตก → progesterone สูง</b> จาก corpus luteum",
  "ไข่ตก <b>34–36 ชม. หลังเริ่ม LH surge</b> หรือ 10–12 ชม. หลัง LH สูงสุด",
  "LH ทำให้ <b>meiosis I เสร็จ</b> แล้ว oocyte หยุดรอที่ metaphase II จนกว่าจะมีการปฏิสนธิ",
  "LH จับ <b>theca</b> สร้าง androgen; FSH จับ <b>granulosa</b> เปลี่ยนเป็น estrogen (two-cell)",
  "ชุดตรวจปัสสาวะหา <b>LH</b> เมื่อบวกให้มีเพศสัมพันธ์วันนั้นและวันถัดไปถ้าอยากมีบุตร",
  "<b>hCG</b> ใช้แทน LH ได้ใน ovulation induction เพราะจับ LH/hCG receptor ตัวเดียวกันแต่ half-life ยาวกว่า",
  "ยืนยันย้อนหลังว่าตกไข่แล้ว: <b>progesterone กลาง luteal &gt;3 ng/mL</b> (ราว 7 วันก่อนระดู)",
  ],
 opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงเฉลยในไฟล์และสรีรวิทยาพื้นฐาน ช้อย C เป็นคู่แข่งเดียวเพราะเป็นเหตุของ surge แต่ <b>estrogen ไม่ทำให้ follicle แตก</b> เห็นได้จาก PCOS ที่มี estrogen แต่ไม่ตกไข่",
 mnemonic="<b>“FSH ให้โต · E2 จุดชนวน · LH ให้ตก · P ตามหลัง”</b>",
 guide="Berek & Novak's Gynecology 17th ed. (2025) — Reproductive physiology; Williams Gynecology 4th ed. (2020) — Reproductive endocrinology",
 variants=[
  "หญิงทำ IVF follicle 18 mm หลายใบ ฉีดอะไรก่อนเก็บไข่ → <b>hCG หรือ GnRH agonist trigger</b>",
  "หญิงรอบ 28 วัน ชุดตรวจ LH บวกเช้านี้ ไข่น่าจะตกเมื่อใด → <b>ภายในราว 1–2 วัน</b>",
  "หญิงรอบ 35 วันสม่ำเสมอ ไข่ตกวันที่เท่าไร → <b>ราววันที่ 21</b> เพราะ luteal phase คงที่ 14 วัน",
  "กิน levonorgestrel 1.5 mg หลังเริ่ม LH surge แล้ว ผลเป็นอย่างไร → <b>แทบไม่ยับยั้งการตกไข่</b>"])

F('SI127|Ro403–404|24',
 interp="หญิง 29 ปี <b>ทำหมันแล้ว</b> ระดูห่างขึ้นเรื่อย ๆ และรังไข่มีถุงเล็ก 5 mm หลายใบ = <b>anovulation เรื้อรังแบบ PCOS</b> — ถามการรักษาเมื่อไม่ต้องการบุตรและไม่มีอาการ androgen เกิน",
 why="ไม่ตกไข่จึงไม่มี progesterone เยื่อบุโพรงมดลูกได้รับ <b>unopposed estrogen</b> ต่อเนื่อง เสี่ยงเลือดออกผิดปกติ hyperplasia และมะเร็ง เป้าหมายจึงเป็น<b>ปกป้องเยื่อบุ</b> ด้วย cyclic progestin เช่น <b>MPA 10 mg นาน 10–14 วัน</b> ทุก 1–3 เดือน หรือ COC ซึ่งเหมาะกว่าเมื่อมีสิว ขนดกหรือปวดระดู ก่อนเริ่มต้องตรวจ <b>UPT</b> (ทำหมันล้มเหลวได้) TSH และ prolactin การทำหมันไม่ทำให้รังไข่หยุดทำงาน",
 tail="ไฟล์เฉลย C คีย์รุ่นพี่จดว่า <b>“regulate cycle / long-term cyclic P”</b>",
 wrong=dict(
  A="Antiandrogen เช่น spironolactone ลด<b>ขนดกและสิว</b> แต่ไม่ป้องกันเยื่อบุ และไม่มีอาการดังกล่าว — จะถูกถ้าเป็นหญิง 29 ปี PCOS กิน COC ครบ 6 เดือนแล้ว <b>ขนดกยังไม่ดีขึ้น</b>",
  B="ปล่อยไว้ไม่ได้ เพราะเยื่อบุที่ไม่ลอกนาน ๆ <b>เสี่ยง hyperplasia</b> — จะถูกถ้าเป็นหญิง 29 ปี <b>รอบ 30 วันสม่ำเสมอ</b> พบรังไข่หลายถุงเล็กโดยบังเอิญ และไม่มีอาการ androgen เกิน",
  D="Ovarian drilling จี้รังไข่ให้กลับมาตกไข่ ใช้เมื่อ<b>อยากมีบุตรและดื้อยากิน</b> — จะถูกถ้าเป็นหญิง 30 ปี PCOS ต้องการบุตร ไม่ตกไข่แม้ใช้ <b>letrozole เต็มขนาด</b> และเลี่ยง gonadotropin",
  E="Thyroid test ควรส่งก่อนเริ่มยา แต่เป็น<b>การสืบค้น ไม่ใช่การรักษา</b> และตรวจอย่างเดียวไม่พอ — จะถูกถ้าเป็นหญิง 29 ปี ระดูห่าง <b>คอโต หนาวง่าย ชีพจรช้า</b> และรังไข่ปกติ"),
 trap="ยึดคำว่า <b>ทำหมันแล้ว</b> จึงตอบ reassurance เพราะไม่ต้องการบุตร — ทำหมันแค่ปิดท่อ ไม่ได้ช่วย<b>เยื่อบุที่ขาด progesterone</b> ส่วน drilling เป็นเรื่องของคนที่<b>อยากมีลูก</b>เท่านั้น",
 summary=[
  "PCOS ไม่ต้องการบุตร: <b>COC เป็นหลัก</b> หรือ cyclic progestin เมื่อใช้ estrogen ไม่ได้หรือไม่ต้องการกินยาทุกวัน",
  "ต้องให้เยื่อบุลอก<b>อย่างน้อยทุก 3 เดือน</b> เพื่อกัน endometrial hyperplasia",
  "Cyclic progestin: <b>MPA 10 mg หรือ micronized progesterone 200 mg นาน 10–14 วัน</b>",
  "<b>LNG-IUS</b> ปกป้องเยื่อบุได้ดีและลดปวดระดู; ส่วน cyclic progestin ไม่ช่วยคุมกำเนิด",
  "ต้องการบุตร: ลดน้ำหนัก → <b>letrozole เป็นยาแรก</b> → gonadotropin หรือ laparoscopic drilling",
  "ขาดระดูนาน เลือดออกผิดปกติ หรืออ้วนมาก → <b>endometrial sampling</b> แม้อายุ &lt;45",
  "ทำหมัน<b>ไม่ทำให้ระดูขาด</b>; ถ้าขาดระดูต้องนึกถึงการตั้งครรภ์รวม ectopic ก่อน"],
 opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ ข้อโต้แย้งคือมี dysmenorrhea ซึ่ง <b>COC หรือ LNG-IUS</b> ตอบโจทย์กว่า และควรตรวจ UPT, TSH, prolactin ก่อน แต่ E เขียนว่าตรวจไทรอยด์อย่างเดียวจึงไม่พอ",
 mnemonic="<b>“ไม่ตกไข่ + ไม่อยากมีลูก = ให้ P · อยากมีลูก = ให้ letrozole”</b>",
 guide="International Evidence-based PCOS Guideline (2023); ACOG Practice Bulletin No. 194: Polycystic Ovary Syndrome (2018); RTCOG GY 65-025 Approach to AUB (2565)",
 variants=[
  "หญิง 24 ปี PCOS สิวและขนดก BP ปกติ ไม่อยากมีบุตร → <b>COC</b>",
  "หญิง 33 ปี PCOS ไมเกรนมี aura ระดูปีละ 3 ครั้ง → <b>cyclic progestin หรือ LNG-IUS</b> ไม่ใช้ COC",
  "หญิง 31 ปี ทำหมันแล้ว ขาดระดู 7 สัปดาห์ ปวดท้องน้อย → <b>UPT หา ectopic pregnancy</b>",
  "หญิง 38 ปี PCOS อ้วน เลือดออกกะปริบกะปรอย 3 เดือน → <b>endometrial biopsy ก่อนให้ฮอร์โมน</b>"])
S('SI127|Ro415–416|1','SI127|Ro403–404|24',
 tail="ไฟล์เฉลย C และจดว่าช้อยของ Ro415–416 มี <b>PCT แทน TSH</b> คีย์รุ่นพี่ยังเป็น long-term cyclic P",
 opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — แม้ฉบับที่ rotate นี้สอบมี PCT เป็นตัวเลือก คีย์รุ่นพี่ก็ยังเป็น cyclic P เพราะ PCT เป็นแค่<b>การทดสอบครั้งเดียว</b> ส่วนการรักษาต้องให้ progestin <b>เป็นรอบต่อเนื่อง</b>")

F('SI124|Ro407–408|22',
 interp="หญิงอ้วนเป็น PCOS ถามว่า <b>insulin สูงทำให้ androgen เกินผ่านทางใด</b> — ต้องรู้ทิศทางของ SHBG, IGFBP-1 และการสร้าง androgen ของ <b>theca cell</b> ว่าขึ้นหรือลง",
 why="ภาวะดื้อ insulin ทำให้ insulin ในเลือดสูง แต่รังไข่และตับยังตอบสนอง จึงเกิดผล 3 ทางพร้อมกัน: 1) เสริม LH ที่ <b>theca cell ให้สร้าง androgen เพิ่ม</b> 2) กดตับสร้าง <b>SHBG</b> ทำให้ free testosterone สูง 3) กดตับสร้าง <b>IGFBP-1</b> ซึ่งเป็นตัวจับ IGF-1 จึงเหลือ <b>free IGF-1</b> มากขึ้นไปกระตุ้น theca cell ซ้ำอีก androgen ที่สูงทำให้ follicle หยุดโตและไขมันลงพุง วนกลับไปดื้อ insulin ต่อ ลดน้ำหนัก 5–10% จึงช่วยทั้งวงจร",
 tail="ไฟล์เฉลย A และเขียนว่า insulin <b>กดทั้ง SHBG และ IGFBP-1</b> ที่ตับ",
 wrong=dict(
  B="Androgen เกินมาจาก LH ที่<b>เด่นขึ้น</b> แม้คนอ้วนบางรายมี LH pulse เตี้ยลง ก็ไม่ใช่เหตุให้ androgen สูง — จะถูกถ้าเป็นหญิง 22 ปี <b>BMI 16</b> ออกกำลังหนัก ขาดระดู ฮอร์โมนต่ำหมด",
  C="Insulin <b>ลด SHBG</b> ช้อยนี้จึงกลับทิศ ภาวะที่ SHBG สูงคือได้ estrogen กินหรือ hyperthyroidism — ไม่มีสถานการณ์ใดที่ SHBG สูงแล้ว <b>free testosterone เพิ่ม</b> เพราะ SHBG เป็นตัวจับไว้",
  D="IGFBP-1 เป็น<b>ตัวจับ IGF-1</b> ถ้าสูงขึ้น free IGF-1 จะน้อยลง ซึ่งกลับทิศกับภาวะ insulin สูง — จะถูกถ้าเป็นหญิง 20 ปี <b>anorexia nervosa</b> insulin ต่ำ และไม่มีอาการ androgen เกิน",
  E="Insulin <b>เพิ่ม</b>การสร้าง androgen ที่ theca โดยเสริมฤทธิ์ LH ช้อยนี้จึงตรงข้าม — จะถูกถ้าเป็นหญิง 28 ปี PCOS ที่<b>ได้ COC</b> LH ถูกกด theca จึงสร้าง androgen น้อยลงและสิวดีขึ้น"),
 trap="จำได้ว่า SHBG เกี่ยวข้องแล้วเลือก C ทันทีโดยไม่อ่านว่า <b>higher</b> — ให้ท่องว่า insulin สูงทำให้<b>โปรตีนจับจากตับลดทั้งคู่</b> (SHBG และ IGFBP-1) ผลคือ <b>ตัวอิสระเพิ่ม</b>ทั้ง testosterone และ IGF-1",
 summary=[
  "Insulin สูง: <b>theca androgen ↑ · SHBG ↓ · IGFBP-1 ↓</b> → free testosterone และ free IGF-1 ↑",
  "ดื้อ insulin พบได้ทั้งใน<b>คนอ้วนและคนผอม</b>ที่เป็น PCOS โดยความอ้วนทำให้ insulin สูงขึ้นอีก",
  "สัญญาณที่ผิวหนังของ insulin สูงคือ <b>acanthosis nigricans</b> ปื้นดำหนาที่คอ รักแร้ และขาหนีบ",
  "คัดกรองเบาหวานใน PCOS ด้วย <b>75-g OGTT</b> ซึ่งไวกว่า fasting glucose และ HbA1c ในกลุ่มนี้",
  "ลดน้ำหนัก <b>5–10%</b> ทำให้ SHBG สูงขึ้น free androgen ลด และกลับมาตกไข่ได้",
  "<b>Metformin</b> ใช้เพื่อผลทาง metabolic; ส่วนการกระตุ้นไข่ตกใช้ letrozole ได้ผลดีกว่า",
  "COC เพิ่ม <b>SHBG</b> และกด LH จึงลดสิวและขนดก โดยขนดกต้องรอราว 6 เดือนจึงเห็นผล"],
 opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — เป็นช้อยเดียวที่ทิศทางถูก แม้คำว่า mainly อาจชวนเถียง เพราะผลที่คลินิกเห็นชัดกว่าคือ <b>SHBG ลดและ insulin เสริม LH ที่ theca โดยตรง</b> แต่ทั้งสองข้อถูกเขียนกลับทิศใน C และ E",
 mnemonic="<b>“Insulin ขึ้น ตัวจับลง (SHBG, IGFBP-1) ตัวอิสระพุ่ง”</b>",
 guide="International Evidence-based PCOS Guideline (2023); ACOG Practice Bulletin No. 194: Polycystic Ovary Syndrome (2018); Berek & Novak's Gynecology 17th ed. (2025) — PCOS",
 variants=[
  "หญิง 26 ปี PCOS คอดำหนา fasting glucose 98 ตรวจอะไรต่อ → <b>75-g OGTT</b>",
  "หญิงอ้วน PCOS อยากมีบุตร เริ่มอย่างไร → <b>ลดน้ำหนัก 5–10% ร่วมกับ letrozole</b>",
  "หญิง 23 ปี PCOS ผล total testosterone ปกติแต่ขนดก เพราะอะไร → <b>SHBG ต่ำ free testosterone สูง</b>",
  "หญิง 21 ปี PCOS กิน COC แล้วสิวดีขึ้น กลไกคือ → <b>SHBG เพิ่มและ LH ถูกกด</b>"])
S('SI124|Ro411–412|25','SI124|Ro407–408|22',
 tail="ไฟล์เฉลย A ระบุว่า <b>free IGF-1 กระตุ้น theca ซ้ำ</b> และลดน้ำหนัก 5–10% ช่วยให้ตกไข่",
 opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรวจทีละช้อยแล้ว B ถึง E กลับทิศหรือไม่ใช่เหตุของ androgen เกินทุกตัว Ro411–412 ถามต่อจากข้อ testosterone จึงใช้<b>วงจร insulin → free androgen</b> ตอบได้ทั้งสองข้อ")

F('SI127|Ro413–414|4',
 interp="หญิง 19 ปี <b>secondary amenorrhea UPT ลบ</b> จะทำ progestin challenge test — ถามขนาดและระยะเวลายาที่ถูก คือพอให้<b>เยื่อบุเปลี่ยนเป็น secretory แล้วลอกเมื่อหยุดยา</b>",
 why="หลักการคือเลียนแบบ corpus luteum ให้ progestin นานพอ แล้วหยุดเพื่อให้ระดับฮอร์โมนตก เยื่อบุที่ <b>ได้ estrogen มาก่อน</b> จึงลอกออก สูตรมาตรฐานคือ <b>MPA 10 mg กินวันละครั้ง 5–10 วัน</b> หรือ progesterone in oil 200 mg IM ครั้งเดียว ผลบวกคือมีเลือดภายใน <b>2–7 วันหลังหยุดยา</b> แปลว่ามี estrogen และทางออกเปิด เหลือสาเหตุคือไม่ตกไข่ ผลลบแปลว่า estrogen ต่ำหรือมีปัญหาที่มดลูก ให้ต่อด้วย <b>estrogen + progestin challenge</b> และ FSH",
 tail="ไฟล์เฉลย C โดยผู้สอบจำได้แค่ช้อยที่ตอบคือ <b>“MPA 10 mg po daily 7–10 d”</b>",
 wrong=dict(
  A="Norethisterone 5 mg <b>เม็ดเดียวสั้นเกินไป</b> เยื่อบุยังไม่ทันเปลี่ยน ต้องกินต่อเนื่องหลายวัน — จะถูกถ้าเป็นหญิง 19 ปี ทดสอบด้วย norethisterone แต่ให้<b>วันละ 5 mg ติดกัน 7–10 วัน</b>",
  B="MPA 2.5 mg เป็นขนาดใน <b>MHT แบบ continuous combined</b> และ 3 วันก็สั้นไป ผลลบจึงเชื่อไม่ได้ — จะถูกถ้าเป็นหญิง 54 ปี ยังมีมดลูก ใช้ estrogen ทุกวัน และกิน <b>MPA 2.5 mg ทุกวัน</b>คู่กัน",
  D="DMPA ออกฤทธิ์ <b>12–14 สัปดาห์</b> ไม่มีช่วงที่ระดับยาตกเร็ว จึงไม่เกิด withdrawal และทำให้ขาดระดูเอง — จะถูกถ้าเป็นหญิง 19 ปี UPT ลบ ต้องการ<b>คุมกำเนิดแบบฉีด</b>",
  E="Estrogen อย่างเดียวทำให้เยื่อบุ<b>หนาแต่ไม่ลอกเป็นรอบ</b> ใช้เป็นครึ่งแรกของ EPCT เท่านั้น — จะถูกถ้าเป็นหญิง 19 ปี <b>PCT ลบแล้ว</b> ขั้นต่อไปให้ estrogen 21 วันโดยเติม progestin ช่วงท้าย"),
 trap="เห็นชื่อ medroxyprogesterone แล้วเลือกตัวแรกที่เจอ — ต้องเช็ก <b>10 mg และ 5–10 วัน</b> ให้ครบ ขนาด 2.5 mg เป็นของวัยหมดระดู และ <b>DMPA ก็คือ MPA แบบ depot</b> ที่ไม่ทำให้เกิด withdrawal",
 summary=[
  "PCT: <b>MPA 10 mg/วัน 5–10 วัน</b> อ่านผลเลือดออกใน 2–7 วันหลังหยุดยา (บางตำรารอถึง 14 วัน)",
  "ก่อนทำต้องมี <b>UPT ลบ</b> และส่ง TSH กับ prolactin ไปพร้อมกัน เพราะผล PCT แยกสองโรคนี้ไม่ได้",
  "บวก → <b>มี estrogen + ทางออกเปิด = ไม่ตกไข่</b> สาเหตุที่พบบ่อยสุดคือ PCOS",
  "ลบ → ให้ <b>EPCT</b>: CEE 1.25 mg/วัน 21 วัน โดยเพิ่ม MPA 10 mg ช่วง 5–10 วันท้าย",
  "EPCT ลบ → ปัญหาอยู่ที่<b>มดลูกหรือทางออก</b> เช่น Asherman; EPCT บวก → ขาด estrogen ให้ดู FSH",
  "FSH สูง = <b>รังไข่ (POI)</b>; FSH ต่ำหรือปกติ = <b>hypothalamus/pituitary</b> พิจารณา MRI",
  "ข้อจำกัด: POI หรือ hypothalamic บางรายยังมีเลือดออกได้ จึงควรแปลผล<b>ร่วมกับ FSH และ E2</b>"],
 opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — เป็นสูตรมาตรฐานเดียวในช้อย แม้ผู้สอบจำช้อยอื่นไม่ได้ ตำราใช้ช่วง 5–10 วันจึงครอบ 7–10 วันพอดี ปัจจุบันหลายแนวทาง<b>วัด FSH, E2 แทนหรือร่วม</b>เพราะ PCT ผิดพลาดได้",
 mnemonic="<b>“PCT = MPA 10 mg × 10 วัน รอเลือดใน 1 สัปดาห์”</b>",
 guide="Berek & Novak's Gynecology 17th ed. (2025) — Amenorrhea; Williams Gynecology 4th ed. (2020) — Amenorrhea",
 variants=[
  "หญิง 23 ปี PCT ลบ EPCT บวก FSH 2 IU/L น้ำหนักลด 12 kg → <b>functional hypothalamic amenorrhea</b>",
  "หญิง 31 ปี หลังขูดมดลูก PCT และ EPCT ลบ ยืนยันด้วยอะไร → <b>hysteroscopy</b>",
  "หญิง 27 ปี แพ้ถั่วลิสงรุนแรง ควรเลี่ยง progestin ตัวใด → <b>micronized progesterone ที่มี peanut oil</b>",
  "หญิง 21 ปี ขาดระดู 4 เดือน ยังไม่ได้ตรวจอะไร ก่อนให้ MPA → <b>UPT</b>"])
save('N14_1')
