import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l29_common import mk, save
OUT='parts/fill/l29_r06.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

mk(Q, 51, [22, 23],
 stem="A 13-month-old boy has a non-palpable right testis on repeated examinations, including one under anesthesia; the left testis is normal in the scrotum. Diagnostic laparoscopy shows a normal vas deferens and spermatic vessels passing into the right internal inguinal ring, and no testis is seen in the abdomen. What is the most appropriate next step?",
 opts=["Stop the operation and document an absent testis","Clip the spermatic vessels as a first-stage Fowler-Stephens procedure","Explore the inguinal canal through a groin incision","Send karyotype and hormone studies before further surgery","Perform a single-stage laparoscopic orchidopexy"],
 interp="เด็ก non-palpable UDT ข้างเดียว ส่องกล้องเห็น vas + spermatic vessels วิ่งลอดเข้า internal ring และไม่มีอัณฑะในท้อง → ถามขั้นต่อไปหลังได้ผล lap ต้องใช้หลักแบ่ง finding จาก lap 3 แบบ (อัณฑะในท้อง · vessels ปลายตัน · vessels เข้า ring)",
 why="Diagnostic laparoscopy ใน non-palpable UDT ตัดสินจาก<b>ปลายทางของ spermatic vessels</b> ไม่ใช่ vas อย่างเดียว (vas แยกจากอัณฑะได้): (1) <b>เห็นอัณฑะในท้อง</b> → lap orchidopexy แบบ single-stage ถ้าอยู่ใกล้ ring หรือ <b>two-stage Fowler-Stephens</b> ถ้าอยู่สูงจน vessels สั้น · (2) <b>vessels ปลายตันเหนือ ring</b> (blind-ending) = vanishing testis → หยุดได้ ไม่ต้องสำรวจขาหนีบ · (3) <b>vas + vessels วิ่งเข้า internal ring</b> แบบผู้ป่วยในโจทย์ = อัณฑะหรือซากอยู่ในคลอง → ต้อง<b>สำรวจขาหนีบ (inguinal ± scrotal exploration)</b> ถ้าพบอัณฑะดีทำ orchidopexy ถ้าพบเป็น<b>ก้อนฝ่อ (nubbin)</b> ให้ตัดออก เพราะหลายรายงานพบ germ cell หรือ seminiferous tubule ที่ยังมีชีวิตราว 10% (เสี่ยง malignancy) · การหยุดเพียงเพราะไม่เห็นอัณฑะในท้องจะพลาดอัณฑะที่อยู่ใน canal · สไลด์หน้า 22 <b>\"Laparoscopic diagnosis with possible orchidopexy or orchiectomy\"</b> และลายมือไฟล์ 79 <b>\"ถ้าหาไปไม่เจอ แต่ vas def int vss int canal → ต้อง explore inguinal\"</b>",
 wrong={
  "A":"การหยุดและบันทึกว่าไม่มีอัณฑะใช้ได้เฉพาะเมื่อเห็น <b>spermatic vessels ปลายตันในท้อง</b> (vanishing testis จาก torsion ในครรภ์) — vessels ที่ลอดเข้า ring บอกว่ายังมีเนื้อเยื่ออัณฑะหรือซากอยู่ในคลองที่ยังไม่ได้เห็น · จะถูกถ้าเด็กชาย non-palpable UDT ส่องกล้องพบ vessels เรียวเล็กสิ้นสุดเป็นปลายตันเหนือ internal ring",
  "B":"Fowler-Stephens หนีบ testicular vessels ให้อัณฑะอยู่ได้ด้วย collateral จาก artery to vas แล้วดึงลงในอีกราว 6 เดือน ใช้กับ<b>อัณฑะในท้องที่อยู่สูง</b> vessels สั้น — ผู้ป่วยในโจทย์ไม่เห็นอัณฑะในท้องจึงไม่มีอะไรให้ทำ · จะถูกถ้าเด็กอายุ 1 ปีส่องกล้องพบอัณฑะอยู่ใกล้ไต ห่าง internal ring มากจนดึงลงไม่ถึง",
  "D":"Karyotype และ hormone (17-OHP, testosterone, AMH) ใช้เมื่อสงสัย <b>DSD</b> เช่น คลำอัณฑะไม่ได้ทั้งสองข้าง หรือ UDT ร่วม hypospadias/ambiguous genitalia — ผู้ป่วยในโจทย์เป็นข้างเดียว อีกข้างปกติ อวัยวะเพศปกติ · จะถูกถ้าทารกแรกเกิดคลำอัณฑะไม่ได้ทั้งสองข้างร่วมกับ hypospadias รุนแรง (ต้องแยก 46,XX CAH ก่อน)",
  "E":"Single-stage lap orchidopexy ทำเมื่อ<b>เห็นอัณฑะในท้องใกล้ internal ring</b> และ vessels ยาวพอดึงลงถุงได้โดยไม่ตึง — ผู้ป่วยในโจทย์ไม่เห็นอัณฑะในท้องเลย จึงไม่มีอัณฑะให้ดึง · จะถูกถ้าเด็กอายุ 1 ปีส่องกล้องพบอัณฑะขนาดปกติอยู่เหนือ internal ring เพียงเล็กน้อย (peeping testis)"},
 trap="เห็นว่าในท้องไม่มีอัณฑะแล้วรีบสรุปว่าเป็น vanishing testis — ตัวแยกคือปลายทางของ vessels: ปลายตันในท้อง = หยุดได้ · ลอดเข้า ring = อัณฑะหรือ nubbin ยังอยู่ในคลอง ต้องตามไปสำรวจขาหนีบ",
 summary=["Lap ใน non-palpable UDT ดูปลาย spermatic vessels: <b>เข้า internal ring → inguinal exploration</b> · ปลายตันในท้อง → หยุด (vanishing testis)",
  "เห็นอัณฑะในท้อง: ใกล้ ring → single-stage lap orchidopexy · สูง vessels สั้น → two-stage Fowler-Stephens (ห่างกันราว 6 เดือน อาศัย artery to vas)",
  "สำรวจขาหนีบพบอัณฑะดี → orchidopexy · พบ nubbin → ตัดออก (พบเนื้อเยื่อมีชีวิตราว 10%)",
  "Non-palpable ≈ 20% ของ UDT · ตรวจซ้ำใต้ดมยาก่อนส่องกล้อง เพราะบางรายคลำได้เมื่อเด็กผ่อนคลาย",
  "Imaging (US, MRI) ไม่ช่วยตัดสินใจ — AUA ไม่แนะนำก่อนส่งต่อ แม้ non-palpable",
  "Non-palpable ทั้งสองข้าง หรือร่วม hypospadias → คิด DSD ส่ง karyotype + hormone ก่อน",
  "สไลด์หน้า 23 ลายมือไฟล์ 79: \"non-palpable → ทำ lap diag\" · \"Lap: single/two-stage.\""],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — AUA 2014 (amended 2018) และ EAU/ESPU 2025 ให้หลักเดียวกันว่า vessels เข้า internal ring ต้องสำรวจขาหนีบ ส่วน blind-ending vessels จึงหยุดได้ · ตรงกับลายมือไฟล์ 79 ที่เขียนไว้ขอบขวาสไลด์หน้า 22 และรูป A สไลด์หน้า 23 ที่ลายมือไฟล์ 78 ชี้ vas deferens กับ spermatic vs. ที่วิ่งเข้า ring · ตัวพิมพ์ให้เพียง orchidopexy or orchiectomy ไม่ได้แยกเงื่อนไข จึงต้องอาศัยลายมือและ guideline",
 mnemonic="<b>'เส้นเลือดลอดรู ต้องตามดูในคลอง · เส้นเลือดตันในท้อง ปิดกล้องได้'</b>",
 guide="AUA Guideline: Evaluation and Treatment of Cryptorchidism (2014, amended 2018); EAU/ESPU Guidelines on Paediatric Urology 2025 — Undescended testes; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Undescended testes",
 variants=["สำรวจขาหนีบแล้วพบเพียงก้อนเนื้อเยื่อสีน้ำตาลขนาดไม่กี่มิลลิเมตรที่ปลาย vas และ vessels → nubbin ตัดออกส่งพยาธิ",
  "เด็กชายอายุ 15 ปีพบอัณฑะข้างเดียวในท้อง อีกข้างปกติ → orchiectomy ดีกว่าดึงลง เพราะอัณฑะหลังวัยหนุ่มแทบไม่สร้างอสุจิและเสี่ยงมะเร็ง",
  "Fowler-Stephens ระยะแรกหนีบ vessels ไปแล้ว 6 เดือน → ผ่าระยะสองดึงอัณฑะลงถุงโดยอาศัยเลือดจาก artery to vas",
  "เด็กชาย non-palpable ข้างขวา ตรวจใต้ดมยาแล้วคลำได้อัณฑะที่ขาหนีบ → เปลี่ยนเป็น inguinal orchidopexy ไม่ต้องส่องกล้อง"])

mk(Q, 52, [22],
 stem="A 4-month-old boy has a palpable left undescended testis. At what age should orchidopexy ideally be performed?",
 opts=["Within the first month of life","At two to four months of age","At two to three years of age","At six to eighteen months of age","At puberty when the testis enlarges"],
 interp="เด็กชาย 4 เดือน UDT คลำได้ข้างเดียว → ถามช่วงอายุที่ควรทำ orchidopexy ต้องใช้หลักชั่งระหว่างโอกาสลงเองในช่วงแรก (ส่วนใหญ่ภายใน 6 เดือน) กับความเสียหายต่อ germ cell ที่เพิ่มขึ้นเมื่อปล่อยไว้นาน",
 why="อัณฑะที่ยังไม่ลงตอนเกิด<b>ลงเองส่วนใหญ่ในช่วง 3 เดือนแรก</b> (ช่วง mini-puberty ที่ gonadotropin/testosterone สูง) และแทบไม่ลงอีก<b>หลังอายุ 6 เดือน (corrected)</b> → ผ่าก่อนนั้นอาจผ่าโดยไม่จำเป็น และ cord ยังเล็กบาง เสี่ยง vascular injury จน atrophy · ขณะเดียวกันอัณฑะที่อยู่ในอุณหภูมิแกนกลางจะ<b>เปลี่ยน gonocyte เป็น Ad spermatogonia ได้ไม่ดี</b> และ germ cell ลดลงชัดเมื่อปล่อยเกินขวบปีแรก ยิ่งช้ายิ่งกระทบ fertility ส่วนความเสี่ยงมะเร็งลดได้มากกว่าเมื่อผ่า<b>ก่อนวัยหนุ่ม</b> · จึงให้<b>ส่งต่อศัลยแพทย์ที่ 6 เดือน และผ่าภายใน 18 เดือน</b> (AUA 2014 amended 2018) · EAU/ESPU 2025 แนะนำผ่าระหว่าง 6–12 เดือน อย่างช้า 18 เดือน · สไลด์หน้า 22 <b>\"Timing of Surgery – 6-18 months of age\"</b> และลายมือไฟล์ 79 <b>\"(TH, EU) ∵ ตัวเล็ก, อัณฑะเล็ก ∴ ต้องรอให้ใหญ่\"</b>",
 wrong={
  "A":"ผ่าในเดือนแรกเร็วเกินไปสำหรับ UDT — ยังมีโอกาสลงเองสูง อัณฑะและ vessels เล็กบาง เสี่ยง atrophy และความเสี่ยงดมยาในทารกแรกเกิดสูงกว่า · จะถูกถ้าทารกอายุ 10 วันมีอัณฑะข้างหนึ่งบวมแข็งเปลี่ยนสีเฉียบพลันจาก postnatal torsion → explore ฉุกเฉินและทำ orchidopexy fix ข้างตรงข้ามในเดือนแรกนั้นเลย",
  "B":"2–4 เดือนยังเป็นช่วงที่อัณฑะลงเองได้ การนัดผ่า UDT ธรรมดาช่วงนี้จึงไม่คุ้ม และ AUA ให้รอส่งต่อที่ 6 เดือน · จะถูกถ้าทารกอายุ 3 เดือนมี UDT ร่วมกับ inguinal hernia ข้างเดียวกันที่เคย incarcerate ต้องผ่า herniotomy เร็ว จึงทำ orchidopexy ไปพร้อมกันในการผ่าตัดครั้งนั้น",
  "C":"รอถึง 2–3 ปีเกินกรอบ 18 เดือน germ cell ลดลงแล้วและความเสี่ยงมะเร็งไม่ลดเท่าการผ่าเร็ว — เป็นอายุที่เคยใช้ในอดีต แต่ guideline ปัจจุบันเลื่อนให้เร็วขึ้น · จะถูกถ้าเด็กชายที่ไม่เคยได้รับการตรวจมาก่อน เพิ่งพบ UDT คลำได้ครั้งแรกตอนอายุ 2 ปีครึ่ง ซึ่งต้องผ่าทันทีที่วินิจฉัยในช่วงอายุนั้น",
  "E":"การรอให้อัณฑะโตตอนวัยหนุ่มเป็นความเชื่อเก่า — ถึงตอนนั้น spermatogenesis เสียหายถาวร และการผ่าหลังวัยหนุ่มลดความเสี่ยงมะเร็งได้น้อยกว่าผ่าก่อนวัยหนุ่ม · จะถูกถ้าเด็กชายอายุ 13 ปีเพิ่งพบ UDT คลำได้ที่ขาหนีบ อีกข้างปกติ และเลือกเก็บอัณฑะไว้ → orchidopexy ในวัยหนุ่มนั้นเลย (เพราะเพิ่งพบ ไม่ใช่ตั้งใจรอ)"},
 trap="ติดคำว่า 'อัณฑะเล็กต้องรอให้โต' หรือเคยได้ยินว่าผ่าตอนเข้าเรียนก็ได้ จึงเลือกช้าเกิน — จำกรอบสองฝั่ง: ไม่ผ่าก่อน 6 เดือน (ยังลงเองได้) ไม่ปล่อยเกิน 18 เดือน (germ cell เสีย)",
 summary=["Orchidopexy สำหรับ UDT: <b>6–18 เดือน</b> (EAU/ESPU 2025: 6–12 เดือน อย่างช้า 18 เดือน)",
  "ลงเองส่วนใหญ่ใน 3 เดือนแรก · หลัง 6 เดือน (corrected) แทบไม่ลง → ส่งต่อศัลยแพทย์ที่ 6 เดือน",
  "ช้าเกิน: germ cell ลดลง (ชัดหลังขวบปีแรก) → infertility · ผ่าก่อนวัยหนุ่มลดความเสี่ยงมะเร็ง (seminoma) ได้มากกว่า",
  "เร็วเกิน: ผ่าโดยไม่จำเป็น · cord เล็ก เสี่ยง vascular injury → testicular atrophy",
  "อุบัติการณ์: ทารกครบกำหนด 1–4% · ก่อนกำหนดสูงถึง ~45% · อายุ 1 ปีเหลือราว 1%",
  "Hormonal therapy (hCG, GnRH) ไม่แนะนำเพื่อให้อัณฑะลง (AUA, EAU)",
  "พบ UDT หลัง 6 เดือน หรือ acquired (ascending) testis → ส่งต่อและผ่าเมื่อวินิจฉัย"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงกับตัวพิมพ์สไลด์หน้า 22 และ AUA 2014 (amended 2018) ที่ให้ผ่าหลัง 6 เดือน (corrected) อย่างช้า 18 เดือน · จุดต่าง: บรรทัดถัดไปของสไลด์เขียน spontaneous descent 3 to 12 months ขณะที่ AUA/EAU ระบุว่าหลัง 6 เดือนแทบไม่ลงเอง จึงไม่ควรรอดูถึง 12 เดือน · EAU/ESPU 2025 เน้นให้จบภายใน 12 เดือนถ้าทำได้",
 mnemonic="<b>'หก ถึง สิบแปด — ก่อนหกยังลงเอง หลังสิบแปด germ cell หาย'</b>",
 guide="AUA Guideline: Evaluation and Treatment of Cryptorchidism (2014, amended 2018); EAU/ESPU Guidelines on Paediatric Urology 2025 — Undescended testes; Cryptorchidism: Rapid Evidence Review, Am Fam Physician 2023",
 variants=["ทารกเกิดก่อนกำหนด 32 สัปดาห์ อายุจริง 6 เดือนอัณฑะยังไม่ลง → นับอายุแบบ corrected (ราว 4 เดือน) ตรวจซ้ำอีกราว 2 เดือนก่อนส่งต่อ",
  "เด็กชายอายุ 6 ปี อัณฑะเคยอยู่ในถุงตอนตรวจสุขภาพ ตอนนี้คลำได้ที่ขาหนีบดึงลงไม่ได้ → acquired (ascending) UDT ผ่า orchidopexy",
  "เด็กชายอายุ 3 ปี อัณฑะดึงลงถุงได้และค้างอยู่ชั่วคราว → retractile testis ไม่ต้องผ่า แต่ตรวจติดตามปีละครั้งเพราะอาจกลายเป็น ascending",
  "เด็กชายอายุ 9 เดือน UDT คลำได้ที่ขาหนีบ → นัด inguinal orchidopexy ในไม่กี่เดือน ไม่ต้องให้ hCG ก่อน"])

mk(Q, 53, [22],
 stem="A 2-month-old boy born at term has a right testis palpable in the superficial inguinal pouch that cannot be manipulated into the scrotum. The left testis is in the scrotum, and the penis is normal. His mother requests surgery now because she has read that any delay will make him infertile. What is the most appropriate management?",
 opts=["Observe and re-examine at six months of age","Schedule inguinal orchidopexy within the next few weeks","Refer for emergency groin exploration today","Give a course of hCG injections to induce descent","Arrange karyotype and endocrine testing first"],
 interp="ทารกครบกำหนดอายุ 2 เดือน UDT คลำได้ข้างเดียว อวัยวะเพศปกติ แม่กังวลเรื่องมีบุตรอยากให้ผ่าทันที → ถามการจัดการที่เหมาะ ต้องใช้หลัก spontaneous descent ก่อน 6 เดือน และไม่ให้ความกังวลเปลี่ยนจังหวะผ่า",
 why="UDT ข้างเดียวในทารกครบกำหนดที่<b>อวัยวะเพศปกติ</b> ไม่ปวด ไม่บวม ไม่ใช่ภาวะเร่งด่วน — อัณฑะยัง<b>ลงเองได้ในช่วงเดือนแรก ๆ</b> (ส่วนใหญ่ภายใน 3 เดือน แทบไม่ลงหลัง 6 เดือน) และความเสียหายต่อ germ cell ชัดขึ้นหลังช่วง 6–12 เดือน การรอถึง 6 เดือนจึง<b>ไม่ทำให้ fertility แย่ลง</b> แต่ช่วยไม่ให้ผ่าเด็กที่อัณฑะจะลงเอง · แนวทางคือ<b>อธิบายแม่และนัดตรวจซ้ำเมื่ออายุราว 6 เดือน (corrected)</b> ถ้ายังไม่ลงให้ส่งศัลยแพทย์เด็กและผ่าภายใน 18 เดือน · ไม่ต้องส่ง US ก่อนส่งต่อ และไม่ใช้ hCG/GnRH เพื่อให้อัณฑะลง · สิ่งที่ต้องสอนแม่: ถ้าก้อนที่ขาหนีบบวมแดงเจ็บทันทีให้มาทันที เพราะ UDT บิดขั้ว (torsion) ได้ง่ายกว่าอัณฑะปกติ · สไลด์หน้า 22 <b>\"Spontaneous descent in the first 3 to 12 months of life\"</b> และลายมือไฟล์ 78 ต่อท้าย <b>\"→ไม่ต้องผ่า\"</b>",
 wrong={
  "B":"การผ่าภายในไม่กี่สัปดาห์ตอนอายุ 2 เดือนคือการผ่าก่อนรู้ว่าอัณฑะจะลงเองหรือไม่ cord ยังเล็กเสี่ยง atrophy และความกังวลของแม่ไม่ใช่ข้อบ่งชี้ทางการแพทย์ · จะถูกถ้าเด็กชายอายุ 8 เดือนมี UDT คลำได้ที่ขาหนีบ ไม่ลงเลยตั้งแต่เกิด และถูกส่งมาถึงศัลยแพทย์เด็กแล้ว",
  "C":"การสำรวจขาหนีบฉุกเฉินใช้เมื่อมี<b>อาการเฉียบพลัน</b> — ทารกในโจทย์ไม่ปวด ไม่บวม ไม่แดง ก้อนอยู่นิ่งมาตั้งแต่เกิด · จะถูกถ้าทารกอายุ 2 เดือนที่รู้ว่ามี UDT ร้องกวนไม่หยุด ก้อนที่ขาหนีบข้างนั้นบวมแข็งแดงเจ็บขึ้นทันที ถุงอัณฑะข้างนั้นว่าง (torsion ของ UDT)",
  "D":"hCG/GnRH ทำให้อัณฑะลงได้น้อย (สำเร็จไม่ถึง 20% และกลับขึ้นได้) ทั้งยังอาจกระตุ้น germ cell apoptosis · AUA 2014 และ EAU/ESPU 2025 ไม่แนะนำ hormonal therapy เพื่อให้อัณฑะลง · ไม่มีสถานการณ์ใดที่ guideline ปัจจุบันแนะนำ hCG เป็นวิธีทำให้อัณฑะลงแทนการรอหรือการผ่าตัด",
  "E":"Karyotype และ endocrine เป็นขั้นแรกเมื่อสงสัย DSD — ผู้ป่วยในโจทย์เป็นข้างเดียว คลำได้ อวัยวะเพศปกติ ไม่มีข้อบ่งชี้ · จะถูกถ้าทารกแรกเกิดดูเป็นเพศชายแต่คลำอัณฑะไม่ได้ทั้งสองข้าง ต้องตรวจ 17-OHP, electrolyte และ karyotype ทันที เพราะอาจเป็น 46,XX CAH ที่เสี่ยง salt-wasting crisis"},
 trap="ความกังวลเรื่องมีบุตรทำให้รู้สึกว่า 'ผ่าเร็วยิ่งดี' — แต่ก่อน 6 เดือนอัณฑะยังลงเองได้ และ germ cell ยังไม่เสียหาย · ตัวแยก: UDT ไม่มีอาการ + อายุ &lt;6 เดือน + อวัยวะเพศปกติ = นัดตรวจซ้ำ ไม่ใช่ผ่า",
 summary=["UDT ข้างเดียว อายุ &lt;6 เดือน อวัยวะเพศปกติ → <b>รอและตรวจซ้ำที่ ~6 เดือน (corrected)</b> ไม่ผ่าทันที",
  "ยังไม่ลงที่ 6 เดือน → ส่งศัลยแพทย์เด็ก ผ่า orchidopexy ภายใน 18 เดือน",
  "รอถึง 6 เดือนไม่ลด fertility — germ cell เริ่มเสียชัดหลังช่วง 6–12 เดือน",
  "ไม่ต้อง US ก่อนส่งต่อ · ไม่ใช้ hCG/GnRH เพื่อให้ลง (สำเร็จ &lt;20%)",
  "ฉุกเฉิน: ก้อนขาหนีบบวมแดงเจ็บทันทีใน UDT = torsion → explore ทันที",
  "คลำไม่ได้ทั้งสองข้าง หรือ UDT + hypospadias → karyotype + 17-OHP ก่อน (แยก CAH)",
  "สไลด์หน้า 22 ลายมือไฟล์ 79: \"รออายุ 6-12 m ↑ ปทป.\""],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — AUA 2014 (amended 2018) ให้ส่งต่อเมื่ออัณฑะไม่ลงที่ 6 เดือน (corrected) และ EAU/ESPU 2025 ไม่ผ่าก่อน 6 เดือน · สไลด์หน้า 22 เขียน spontaneous descent 3 to 12 months และลายมือไฟล์ 79 'รออายุ 6-12 m' ซึ่งยาวกว่า guideline — ใช้ 6 เดือนเป็นจุดส่งต่อ ไม่รอถึง 12 เดือน เพราะหลัง 6 เดือนแทบไม่ลงเองแล้ว",
 mnemonic="<b>'สองเดือนอย่าเพิ่งผ่า หกเดือนค่อยมาดูใหม่'</b>",
 guide="AUA Guideline: Evaluation and Treatment of Cryptorchidism (2014, amended 2018); EAU/ESPU Guidelines on Paediatric Urology 2025 — Undescended testes; Cryptorchidism: Rapid Evidence Review, Am Fam Physician 2023",
 variants=["ทารกอายุ 3 เดือน UDT ข้างเดียว ตรวจพบอัณฑะเลื่อนลงถุงเองแล้วอยู่นิ่ง → ไม่ต้องผ่า นัดตรวจถุงอัณฑะเป็นระยะเพราะอาจขึ้นใหม่",
  "ทารกอายุ 7 เดือน UDT คลำได้ ยังไม่ลง → ส่งศัลยแพทย์เด็กทันที วางแผนผ่าให้เสร็จก่อน 18 เดือน",
  "ทารกครบกำหนด UDT ข้างขวา คลำไม่ได้ทั้งในถุงและขาหนีบ อายุ 6 เดือนแล้ว → ส่งต่อทันที ไม่ต้อง US วางแผน diagnostic laparoscopy",
  "แม่ของทารก UDT อายุ 4 เดือนถามว่าควรฉีดฮอร์โมนช่วยไหม → ไม่แนะนำ รอตรวจซ้ำที่ 6 เดือน"])

save(Q, OUT)

mk(Q, 54, [25],
 stem="A 6-week-old girl has conjugated jaundice, acholic stools, and dark urine. Which diagnosis is most likely?",
 opts=["Choledochal cyst","Alagille syndrome","Biliary atresia","Inspissated bile syndrome","Alpha-1 antitrypsin deficiency"],
 interp="ทารก 6 สัปดาห์ conjugated jaundice + อุจจาระสีซีด + ปัสสาวะเข้ม = obstructive cholestasis → ถามสาเหตุที่น่าจะเป็นที่สุด ต้องรู้ว่าสาเหตุที่พบบ่อยที่สุดของ obstructive cholestasis ในทารกคือ biliary atresia",
 why="อุจจาระซีด (acholic) + ปัสสาวะเข้ม บอกว่า<b>น้ำดีลงลำไส้ไม่ได้</b> และ conjugated bilirubin ที่ละลายน้ำล้นออกทางไต = <b>obstructive cholestasis</b> · สาเหตุที่พบบ่อยที่สุดในทารกคือ <b>biliary atresia (BA)</b> ราว 25–40% ของ neonatal cholestasis และเป็นข้อบ่งชี้ปลูกถ่ายตับในเด็กที่พบบ่อยที่สุด — สำคัญเพราะ<b>แก้ได้ด้วยการผ่าตัดที่ต้องทำเร็ว</b> (Kasai &lt;60 วัน) แต่ทารกมักดูแข็งแรง กินดี น้ำหนักขึ้น จึงถูกมองข้าม · สาเหตุอื่นต้องมีเบาะแสเพิ่ม: choledochal cyst เห็นถุงใน US · Alagille มีลักษณะนอกตับ · A1AT deficiency (สาเหตุทางพันธุกรรมที่พบบ่อยที่สุด) ต้องตรวจระดับและ phenotype · inspissated bile ต้องมี hemolysis หรือ TPN นำมาก่อน · ลำดับการวินิจฉัย: fractionated bilirubin → US → DISIDA หรือ IOC · สไลด์หน้า 25 <b>\"The most common cause of obstructive cholestasis in the neonate\"</b>",
 wrong={
  "A":"Choledochal cyst คือท่อน้ำดีโป่งแต่กำเนิด ทารกบางราย (infantile form) มีเหลือง + อุจจาระซีดคล้าย BA แต่พบน้อยกว่ามาก และ US เห็นถุงน้ำใต้ตับชัดเจน · จะถูกถ้าทารก 6 สัปดาห์ที่ conjugated jaundice และ US พบถุงน้ำต่อเนื่องกับ CBD ที่ขยายตัว ท่อน้ำดีในตับขยายด้วย",
  "B":"Alagille (JAG1, NOTCH2) มี paucity of interlobular bile ducts ทำให้ cholestasis GGT สูงคล้าย BA แต่มัก<b>มีลักษณะนอกตับ</b> — ใบหน้าสามเหลี่ยม butterfly vertebrae posterior embryotoxon และ peripheral pulmonary stenosis · จะถูกถ้าทารก cholestasis มี murmur จาก peripheral pulmonary stenosis และ X-ray พบ butterfly vertebrae",
  "D":"Inspissated bile คือน้ำดีข้นอุดท่อ เกิดหลัง<b>hemolysis รุนแรง</b> (Rh, ABO) TPN หรือ cystic fibrosis — พบไม่บ่อยและต้องมีปัจจัยนำ · จะถูกถ้าทารกที่เคยมี Rh hemolytic disease จนต้องเปลี่ยนถ่ายเลือด ต่อมาเหลืองแบบ conjugated อุจจาระซีด และ US เห็น sludge ใน CBD ที่ขยาย",
  "E":"A1AT deficiency (PiZZ) เป็นสาเหตุ<b>ทางพันธุกรรม</b>ที่พบบ่อยที่สุดของ neonatal cholestasis แต่เป็นปัญหาของเซลล์ตับ ไม่ใช่การอุดท่อทางกายวิภาค และโดยรวมพบน้อยกว่า BA · จะถูกถ้าทารก cholestasis ที่ระดับ alpha-1 antitrypsin ต่ำ phenotype PiZZ และ biopsy พบ PAS-positive diastase-resistant globules"},
 trap="ทารกที่ดูแข็งแรงทำให้คิดว่าเป็นโรคไม่ร้ายแรง หรือจำสลับว่า A1AT เป็น 'most common' — A1AT พบมากที่สุดเฉพาะในกลุ่มสาเหตุทางพันธุกรรม · ภาพรวมของ obstructive cholestasis ในทารกคือ BA",
 summary=["Obstructive cholestasis ในทารก (DB สูง + อุจจาระซีด + ปัสสาวะเข้ม) → <b>biliary atresia พบบ่อยที่สุด</b> (~25–40% ของ neonatal cholestasis)",
  "BA = ข้อบ่งชี้ปลูกถ่ายตับในเด็กที่พบบ่อยที่สุด · ไม่รักษาจะเกิด biliary cirrhosis และเสียชีวิตส่วนใหญ่ภายใน ~2 ปี",
  "ทารก BA มักดูแข็งแรง น้ำหนักขึ้น → วินิจฉัยช้า · stool color card ช่วยคัดกรอง",
  "A1AT deficiency = สาเหตุทางพันธุกรรมที่พบบ่อยที่สุด · Alagille มีลักษณะนอกตับ · choledochal cyst เห็นจาก US",
  "Inspissated bile: หลัง hemolysis, TPN, cystic fibrosis",
  "ลำดับ: fractionated bilirubin → US (triangular cord, GB ghost triad) → DISIDA หรือ IOC → Kasai &lt;60 วัน"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงกับประโยคแรกตัวพิมพ์สไลด์หน้า 25 (ไฟล์ 79 ไฮไลต์ชมพู most common cause of obstructive cholestasis) และ NASPGHAN-ESPGHAN 2017 ที่ระบุ BA เป็นสาเหตุที่พบบ่อยที่สุดของ cholestasis ในทารก · ช้อยอื่นเป็นสาเหตุจริงแต่ต้องมีเบาะแสเฉพาะที่โจทย์ไม่ได้ให้ · ในเอเชียคำตอบนี้ยิ่งชัดเพราะ BA พบบ่อยกว่าประเทศตะวันตก",
 mnemonic="<b>'อึขาว ฉี่เข้ม ตัวเหลือง = คิด BA ก่อนเสมอ'</b>",
 guide="NASPGHAN-ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (J Pediatr Gastroenterol Nutr 2017;64:154–168); Tam PKH et al. Biliary atresia. Nat Rev Dis Primers 2024;10:47; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Biliary atresia",
 variants=["ทารก 3 สัปดาห์ กินนมแม่ เหลือง อุจจาระเหลืองปกติ ปัสสาวะใส DB ปกติ แข็งแรง → breast milk jaundice ให้นมแม่ต่อ",
  "ทารก cholestasis คันมาก GGT ปกติหรือต่ำ → นึกถึง PFIC 1–2 หรือ bile acid synthesis defect มากกว่า BA",
  "ทารก cholestasis ร่วม situs inversus, polysplenia และ preduodenal portal vein → BASM (BA ชนิด syndromic) วางแผนผ่าตัดโดยระวัง anomaly ของหลอดเลือด",
  "ทารก cholestasis + cataract + E. coli sepsis หลังเริ่มนม → galactosemia หยุดนมที่มี lactose ทันที"])

mk(Q, 55, [25],
 stem="A 7-week-old Thai boy has had progressive jaundice and clay-colored stools since 3 weeks of age. Ultrasound shows a small, irregular gallbladder and an echogenic fibrous cone at the porta hepatis. Which statement best describes the underlying disease?",
 opts=["Congenital cystic dilatation of the bile ducts with a risk of malignancy","Progressive inflammatory obliteration of ducts, commoner in East Asia","Paucity of interlobular ducts with cardiac and vertebral anomalies","An inherited canalicular bile transport defect with a low serum GGT","Mechanical obstruction of the common duct by impacted sludge or stones"],
 interp="ทารก 7 สัปดาห์ เหลืองมากขึ้นเรื่อย ๆ อุจจาระซีด US เห็น GB เล็กผนังไม่เรียบ + fibrous cone ที่ porta hepatis (triangular cord) = biliary atresia → ถามธรรมชาติของโรค ต้องรู้นิยามและระบาดวิทยาของ BA",
 why="BA ไม่ใช่การที่ท่อน้ำดี 'ไม่เกิด' แบบคงที่ แต่เป็น<b>การอักเสบที่ทำลายท่อน้ำดีนอกตับแบบลุกลาม (progressive inflammatory obliterative cholangiopathy)</b> จนท่อกลายเป็นแถบพังผืด (เห็นเป็น triangular cord ใน US) แล้วลามเข้าท่อในตับ → biliary cirrhosis · กลไกเชื่อว่าเป็น <b>injury + immune response ต่อ injury</b> ตัวกระตุ้นที่เสนอ เช่น ไวรัส (CMV, reovirus, rotavirus) toxin (biliatresone) และพันธุกรรม · ส่วนใหญ่เป็น isolated BA และราว 10% เป็น BASM ที่มี polysplenia หรือ situs anomaly · ระบาดวิทยาขึ้นกับเชื้อชาติ: <b>เอเชียตะวันออกพบบ่อยกว่า</b> (~1:5,000–9,000) เทียบประเทศตะวันตก (~1:14,000–22,000) · เพราะโรคลุกลามตามเวลา ผลของ Kasai จึงดีที่สุดเมื่อทำเร็ว · สไลด์หน้า 25 <b>\"Definition: An inflammatory obliterative disease of the bile ducts\"</b> ลายมือไฟล์ 78 เติม <b>\"progressive\"</b> และตัวพิมพ์ <b>\"East Asia – 1:5000 to 1:9000\"</b>",
 wrong={
  "A":"ท่อน้ำดีโป่งแต่กำเนิดที่เสี่ยงมะเร็ง (cholangiocarcinoma) คือ <b>choledochal cyst</b> — ท่อขยาย ไม่ได้ถูกทำลายจนตัน และ US จะเห็นถุงน้ำ ไม่ใช่ GB เล็กกับ fibrous cone · จะถูกถ้าเด็กหญิงอายุ 4 ปีมีปวดท้อง เหลือง และคลำได้ก้อนใต้ชายโครงขวา US พบ CBD โป่งเป็นถุง",
  "C":"Paucity of interlobular ducts + หัวใจ (peripheral pulmonary stenosis) + กระดูกสันหลัง (butterfly vertebrae) คือ <b>Alagille syndrome</b> (autosomal dominant, JAG1) — ท่อในตับน้อย ไม่ใช่ท่อนอกตับถูกทำลาย · จะถูกถ้าทารก cholestasis ที่ biopsy พบท่อน้ำดีระหว่าง lobule น้อย ร่วมกับ posterior embryotoxon ที่ตา",
  "D":"ความบกพร่องการขนส่งน้ำดีระดับ canaliculus ที่ GGT ต่ำคือ <b>PFIC ชนิด 1–2</b> (ATP8B1, ABCB11) — เป็นปัญหาของเซลล์ตับ ทางเดินน้ำดีนอกตับปกติ อาการเด่นคือคันมาก · จะถูกถ้าทารก 3 เดือน cholestasis คันจนเกาเลือดออก GGT ปกติ และพี่น้องเป็นโรคตับแบบเดียวกัน",
  "E":"การอุดจาก sludge หรือนิ่วคือ <b>inspissated bile หรือ choledocholithiasis ในทารก</b> ท่อน้ำดียังมีรูและมักขยายเหนือจุดอุด ต้องมีปัจจัยนำ (hemolysis, TPN, CF, furosemide) — ไม่ใช่การอักเสบที่ทำลายผนังท่อ · จะถูกถ้าทารกเกิดก่อนกำหนดที่ได้ TPN นาน เหลืองแบบ conjugated และ US พบ CBD ขยายมีตะกอนอุด"},
 trap="จำ BA เป็น 'ท่อน้ำดีไม่เกิดแต่กำเนิดแบบคงที่' จึงมองข้ามคำว่า progressive หรือจำสลับว่าพบมากในตะวันตก — BA เป็นการอักเสบที่ลุกลามต่อเนื่องในช่วงปริกำเนิด และพบบ่อยกว่าในเอเชียตะวันออก",
 summary=["BA = <b>progressive inflammatory obliterative cholangiopathy</b> ของท่อน้ำดีนอกตับ → ลามเข้าท่อในตับ → biliary cirrhosis",
  "อุบัติการณ์: เอเชียตะวันออก ~1:5,000–9,000 · ตะวันตก ~1:14,000–22,000",
  "สาเหตุยังไม่ทราบ: injury (ไวรัส เช่น CMV, toxin, พันธุกรรม) + immune response ต่อ injury",
  "ชนิด: isolated BA เป็นส่วนใหญ่ · BASM ~10% (polysplenia, situs inversus, preduodenal portal vein, IVC ขาด, หัวใจ) · cystic BA",
  "โรคลุกลามตามเวลา → Kasai ยิ่งเร็วยิ่งดี (&lt;60 วัน)",
  "แยก: choledochal cyst (ท่อโป่ง) · Alagille (paucity ท่อในตับ) · PFIC (GGT ต่ำ) · inspissated bile (ตะกอนอุด)"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ตรงกับนิยามสไลด์หน้า 25 (inflammatory obliterative + ลายมือไฟล์ 78 'progressive' + ลายมือไฟล์ 79 'อักเสบ จน bile duct obliterate ไป') และตัวเลขเอเชียตะวันออกที่ตัวพิมพ์ทำตัวหนา · ตำราปัจจุบัน (Holcomb 2020, Tam et al. 2024) อธิบายเป็นการอักเสบที่ลุกลามจนท่อกลายเป็นพังผืดเช่นกัน · ช้อยอื่นเป็นนิยามของโรคแยกโรคแต่ละตัว ไม่มีช้อยใดทับกัน",
 mnemonic="<b>'BA = Burning Away ducts — ไฟอักเสบค่อย ๆ เผาท่อ · เจอมากฝั่ง Asia'</b>",
 guide="Tam PKH et al. Biliary atresia. Nat Rev Dis Primers 2024;10:47; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Biliary atresia; NASPGHAN-ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (2017)",
 variants=["ทารก BA ร่วม polysplenia, situs inversus และ interrupted IVC → BASM พยากรณ์โรคแย่กว่า isolated BA",
  "ทารกที่ US ก่อนคลอดเห็นถุงน้ำที่ porta hepatis หลังคลอดเหลือง อุจจาระซีด → นึกถึง cystic BA แยกจาก choledochal cyst ด้วย cholangiogram (ท่อในตับผิดปกติใน BA)",
  "ทารก BA ที่ไม่ได้รับการผ่าตัด → biliary cirrhosis, portal hypertension และเสียชีวิตส่วนใหญ่ภายใน 2 ปี",
  "ทารก BA ที่ CMV IgM บวก → กลุ่ม CMV-associated BA ที่มีรายงานผลหลัง Kasai แย่กว่า"])

mk(Q, 56, [26],
 stem="A 4-week-old formula-fed boy is brought for a routine visit. He has been yellow since the second week of life. His mother reports pale yellow stools and dark urine that stains the diaper. He is feeding well and has regained his birth weight. The liver edge is palpable 2 cm below the right costal margin. What is the most appropriate next step?",
 opts=["Start phototherapy and recheck total bilirubin in a day","Schedule intraoperative cholangiography this week","Order a hepatobiliary scintigraphy scan","Reassure and review again in two weeks","Measure total and direct serum bilirubin"],
 interp="ทารก 4 สัปดาห์ เหลืองนานเกิน 2 สัปดาห์ + อุจจาระซีด + ปัสสาวะเข้ม (+ ตับโต) = สงสัย cholestasis/BA → ถามขั้นแรกที่ควรทำ ต้องรู้ว่าทุกรายต้องแยก conjugated กับ unconjugated ก่อนตรวจอื่น",
 why="ทารกที่<b>ยังเหลืองหลังอายุ 2 สัปดาห์</b> (preterm 3 สัปดาห์) คือ prolonged jaundice และเมื่อร่วมกับ<b>อุจจาระซีดและปัสสาวะเข้ม</b>ซึ่งบอกว่า conjugated bilirubin สูง ต้องเจาะ <b>total และ direct (conjugated) bilirubin</b> ทันที — NASPGHAN-ESPGHAN 2017 ถือ <b>DB &gt;1.0 mg/dL ผิดปกติเสมอ</b> · ผลนี้เป็นจุดแยกทางทั้งหมด: ถ้า unconjugated จึงคิด breast milk jaundice, hemolysis, hypothyroidism · ถ้า conjugated → liver biochemistry, PT/INR (ให้ vit K ถ้ายาว) แล้ว US ช่องท้อง จากนั้น DISIDA หรือ IOC ตามผัง · การวัดแค่ TcB หรือ total bilirubin ไม่พอ เพราะ TB ใน BA อาจไม่สูงมาก · ตับโตเป็น late sign บอกว่าเวลาเหลือไม่มาก เพราะ Kasai ควรทำ &lt;60 วัน · สไลด์หน้า 26 (ไฟล์ 78 มีดาวแดงสัญลักษณ์คณะ) <b>\"Prolonged jaundice (&gt;2 weeks), pale stool, dark urine, hepatomegaly\"</b> และ <b>\"Serum liver biochemistry: TB, DB, AST, ALT, ALP, GGT, Alb, Total protein, PT, INR\"</b>",
 wrong={
  "A":"Phototherapy ลดได้เฉพาะ <b>unconjugated</b> bilirubin ใน cholestasis ไม่ช่วยและอาจเกิด bronze baby syndrome · การเริ่มก่อนแยกชนิด bilirubin ทำให้วินิจฉัย BA ช้า · จะถูกถ้าทารกอายุ 3 วันกินนมแม่ เหลืองถึงขา TB สูงเกินเกณฑ์ phototherapy ตาม AAP 2022 อุจจาระเหลืองปกติ",
  "B":"IOC เป็น gold standard แต่เป็นขั้น<b>ท้าย</b>หลังยืนยัน conjugated hyperbilirubinemia และทำ US แล้ว — ขณะนี้ยังไม่รู้ด้วยซ้ำว่า bilirubin ชนิดไหนสูง · จะถูกถ้าทารก 7 สัปดาห์ DB 6 mg/dL GGT สูง และ US พบ triangular cord sign (ผังให้ไป IOC ได้เลย)",
  "C":"DISIDA ใช้ <b>r/o BA</b> หลังยืนยัน conjugated hyperbilirubinemia และ US ไม่พบ triangular cord ในทารกอายุ &lt;60 วัน — ข้ามขั้นตรวจเลือดไม่ได้ · จะถูกถ้าทารก 5 สัปดาห์ DB สูง GGT สูง US ไม่พบ triangular cord และ GB ดูไม่ชัด",
  "D":"การนัดอีก 2 สัปดาห์เสียเวลาที่มีค่า (Kasai &lt;60 วัน) และอุจจาระซีด ปัสสาวะเข้มไม่ใช่ลักษณะของ physiologic jaundice · จะถูกถ้าทารกครบกำหนดอายุ 8 วัน เหลืองเล็กน้อยถึงอก TB ต่ำกว่าเกณฑ์มาก อุจจาระเหลือง ปัสสาวะใส กินดี"},
 trap="เห็นทารกกินดี น้ำหนักขึ้นจึงคิดว่าเป็นตัวเหลืองธรรมดาแล้วส่องไฟ หรือรีบข้ามไป imaging — ลำดับที่ถูก: แยก conjugated ด้วย TB + DB ก่อนทุกครั้ง แล้วจึง US และ DISIDA หรือ IOC",
 summary=["เหลือง &gt;2 สัปดาห์ (preterm &gt;3) หรือมีอุจจาระซีด/ปัสสาวะเข้ม → <b>เจาะ TB + DB ทันที</b>",
  "DB &gt;1.0 mg/dL = ผิดปกติเสมอ (NASPGHAN-ESPGHAN 2017) → workup cholestasis",
  "ต่อด้วย LFT (AST, ALT, ALP, GGT, albumin) + PT/INR · ให้ vit K ถ้า INR ยาว",
  "US: triangular cord, GB ghost triad · ไม่พบ cord + อายุ &lt;60 วัน → DISIDA · &gt;60 วัน หรือพบ cord → IOC",
  "ตับโต = late sign · ทารก BA มักกินดีน้ำหนักขึ้น อย่าใช้ภาพรวมที่ดูดีตัด BA",
  "Phototherapy ใช้กับ unconjugated เท่านั้น · ใน cholestasis เสี่ยง bronze baby"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — NASPGHAN-ESPGHAN 2017 และ NICE CG98 ให้ทารกที่เหลืองเกิน 14 วัน (preterm 21 วัน) ตรวจ conjugated bilirubin เป็นขั้นแรก ตรงกับสไลด์หน้า 26 ที่ไฟล์ 78 ใส่ดาวแดงสัญลักษณ์คณะหน้า Prolonged jaundice และเรียง Serum liver biochemistry เป็นข้อแรกของ Diagnosis · ผังที่ผู้จดไฟล์ 79 แปะในหน้าเดียวกันก็เริ่มจาก conjugated hyperbilirubinemia ก่อนไป US",
 mnemonic="<b>'เหลืองเกินสองอาทิตย์ — แยก Direct ก่อนคิดต่อ'</b>",
 guide="NASPGHAN-ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (J Pediatr Gastroenterol Nutr 2017;64:154–168); NICE CG98 Jaundice in newborn babies under 28 days (updated 2023); AAP Clinical Practice Guideline: Management of Hyperbilirubinemia in the Newborn Infant 35 or More Weeks of Gestation (Pediatrics 2022)",
 variants=["ทารกเกิดก่อนกำหนด 32 สัปดาห์ อายุ 18 วัน ยังเหลืองเล็กน้อย อุจจาระเหลือง → ยังไม่ถึงเกณฑ์ prolonged ของ preterm (21 วัน) แต่ถ้าอุจจาระซีดเมื่อใดต้องเจาะ DB ทันที",
  "ทารก 5 สัปดาห์ DB 4.5 mg/dL INR 2.0 → ให้ vitamin K ทางหลอดเลือดก่อนทำหัตถการใด ๆ แล้วทำ US ช่องท้อง",
  "ทารก 9 สัปดาห์ DB สูง US ไม่พบ triangular cord → อายุเกิน 60 วันแล้ว ข้าม DISIDA ไป IOC เลย",
  "ทารกเหลืองตั้งแต่ 24 ชั่วโมงแรกหลังคลอด → pathologic เสมอ ตรวจ TB หมู่เลือด DAT หา hemolysis"])

save(Q, OUT)

mk(Q, 57, [26],
 stem="A 5-week-old exclusively breastfed girl has been jaundiced since day 4 of life. At 2 weeks, another physician diagnosed breast milk jaundice and advised continued breastfeeding. She is active and has gained 900 g since birth. Over the past 2 weeks her stools have become pale cream-colored, and her urine is dark yellow. What is the most appropriate next step?",
 opts=["Continue breastfeeding and reassure the mother","Check thyroid function as the next step","Order an abdominal ultrasound","Arrange a percutaneous liver biopsy","Measure total and direct bilirubin now"],
 interp="ทารกกินนมแม่ 5 สัปดาห์ เหลืองต่อเนื่อง เคยถูกบอกว่าเป็น breast milk jaundice แต่ตอนนี้อุจจาระซีดและปัสสาวะเข้ม → ถามขั้นต่อไป ต้องรู้ว่า breast milk jaundice เป็น unconjugated และต้องพิสูจน์ด้วย DB ก่อนเสมอ",
 why="<b>Breast milk jaundice</b> เป็น <b>unconjugated</b> hyperbilirubinemia ในทารกที่แข็งแรง เริ่มหลังสัปดาห์แรก อยู่ได้ถึง 8–12 สัปดาห์ แต่<b>อุจจาระต้องเหลืองปกติและปัสสาวะต้องใส</b> เพราะ unconjugated bilirubin ไม่ละลายน้ำจึงไม่ออกทางปัสสาวะ — <b>อุจจาระซีดและปัสสาวะเข้ม</b>บอก conjugated hyperbilirubinemia จากการอุดตันที่ breast milk jaundice อธิบายไม่ได้ · การวินิจฉัยครั้งก่อนเป็นข้อมูลล่อ และน้ำหนักขึ้นดีก็ไม่ตัด BA เพราะทารก BA ส่วนใหญ่ดูแข็งแรงในช่วงแรก · ต้อง<b>เจาะ TB + DB ทันที</b>แล้วเร่ง workup BA ให้ทัน Kasai &lt;60 วัน (อายุ 35 วัน เหลือเวลาไม่ถึง 4 สัปดาห์) · NASPGHAN-ESPGHAN 2017 ยอมให้ทารกนมแม่ที่ตรวจร่างกาย อุจจาระ และปัสสาวะปกติ เลื่อนตรวจได้ถึง 3 สัปดาห์ แต่ทารกในโจทย์เลยทั้งอายุและมีอุจจาระซีดแล้ว · สไลด์หน้า 26 ลายมือไฟล์ 79 <b>\"! เด็ก &gt;2wk ยังเหลืองอยู่ ไม่น่าใช่จาก breast milk ละ\"</b>",
 wrong={
  "A":"ให้นมแม่ต่อและอธิบายแม่เป็นการจัดการ breast milk jaundice ที่ถูก (ไม่ต้องหยุดนมแม่) — แต่ใช้ได้หลังยืนยันว่าเป็น unconjugated และอุจจาระปกติเท่านั้น · จะถูกถ้าทารกนมแม่ 5 สัปดาห์ แข็งแรง อุจจาระเหลืองทอง ปัสสาวะใส ผลเลือด DB ปกติ และ TB สูงเพียงเล็กน้อย",
  "B":"Congenital hypothyroidism ทำให้ prolonged <b>unconjugated</b> jaundice ได้ (ไทยคัดกรอง TSH แรกเกิดทุกราย) แต่ไม่อธิบายอุจจาระซีดและปัสสาวะเข้ม และไม่ควรมาก่อน DB · จะถูกถ้าทารก 5 สัปดาห์ที่ผล DB ปกติแล้ว ยังเหลืองแบบ unconjugated ร่วมท้องผูก ลิ้นโต สะดือจุ่น ซึม และติดตามผลคัดกรองแรกเกิดไม่ได้",
  "C":"US ช่องท้องเป็นขั้นที่สอง ใช้หา triangular cord, GB ghost triad หรือ choledochal cyst หลังยืนยัน conjugated hyperbilirubinemia — การส่ง US ก่อนรู้ชนิด bilirubin ทำให้ล่าช้าและแปลผลยาก · จะถูกถ้าทารก 5 สัปดาห์อุจจาระซีดที่ผล DB 5 mg/dL และ GGT สูงออกมาแล้ว",
  "D":"Percutaneous liver biopsy (accuracy ~90%) ใช้มากในอเมริกาเหนือและ UK แต่เป็นขั้นหลัง US/DISIDA และต้องแก้ coagulopathy ก่อน · ในผังที่แปะในสไลด์ใช้เมื่อพบ isotope ในลำไส้ หรือ IOC พบว่าไม่ใช่ BA · จะถูกถ้าทารก 6 สัปดาห์ conjugated jaundice ที่ DISIDA เห็น isotope ลงลำไส้ (ตัด BA แล้ว) ต้องหาสาเหตุในเนื้อตับ"},
 trap="เชื่อการวินิจฉัย breast milk jaundice ครั้งก่อนและเห็นทารกน้ำหนักขึ้นดี — แต่อาการเปลี่ยนแล้ว: อุจจาระซีด ปัสสาวะเข้ม = conjugated · หลักคือ breast milk jaundice ต้องพิสูจน์ด้วย DB ปกติ ไม่ใช่สันนิษฐาน",
 summary=["ทารกนมแม่เหลือง &gt;2 สัปดาห์ + อุจจาระซีด/ปัสสาวะเข้ม → <b>อย่าเหมาว่า breast milk jaundice เจาะ TB + DB ทันที</b>",
  "Breast milk jaundice: unconjugated · แข็งแรง · อุจจาระเหลือง ปัสสาวะใส · อยู่ได้ถึง 8–12 สัปดาห์ · ให้นมแม่ต่อ",
  "NASPGHAN-ESPGHAN 2017: ทารกนมแม่ที่ทุกอย่างปกติเลื่อนตรวจได้ถึง 3 สัปดาห์ · มีอุจจาระซีดเมื่อใดตรวจทันที",
  "ปัสสาวะเข้ม = conjugated bilirubin (ละลายน้ำ) · unconjugated ไม่ออกทางปัสสาวะ",
  "ทารก BA มักกินดี น้ำหนักขึ้น → ภาพรวมดีไม่ตัด BA · stool color card ช่วยให้พ่อแม่จับอุจจาระซีดได้เร็ว",
  "เวลาคือหัวใจ: Kasai &lt;60 วัน — ทารก 5 สัปดาห์เหลือเวลาไม่ถึง 4 สัปดาห์"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 26 ไฟล์ 78 มีดาวแดงสัญลักษณ์คณะหน้า Prolonged jaundice และลายมือไฟล์ 79 ย้ำว่าเกิน 2 สัปดาห์ไม่น่าใช่ breast milk · จุดละเอียด: ลายมือไฟล์ 78 'ถ้าไม่ใช่ breast feeding' สื่อว่าทารกนมแม่ยืดเกณฑ์ได้ ซึ่งตรงกับ NASPGHAN-ESPGHAN 2017 ที่ให้รอถึง 3 สัปดาห์ เฉพาะเมื่ออุจจาระ ปัสสาวะ และตรวจร่างกายปกติ — ใช้ไม่ได้กับทารกในโจทย์",
 mnemonic="<b>'นมแม่ทำเหลืองได้ แต่อึต้องเหลือง ฉี่ต้องใส'</b>",
 guide="NASPGHAN-ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (J Pediatr Gastroenterol Nutr 2017;64:154–168); NICE CG98 Jaundice in newborn babies under 28 days (updated 2023); AAP Clinical Practice Guideline: Management of Hyperbilirubinemia in the Newborn Infant 35 or More Weeks of Gestation (Pediatrics 2022)",
 variants=["ทารกนมแม่ 3 สัปดาห์ เหลือง อุจจาระเหลือง ปัสสาวะใส ตรวจร่างกายปกติ → เจาะ TB + DB ตอนนี้ ถ้า DB ปกติจึงสรุป breast milk jaundice",
  "ทารกนมแม่ 6 สัปดาห์ เหลือง มาด้วยชักและ CT พบเลือดออกในสมอง → late VKDB จาก cholestasis ให้ vitamin K ทางหลอดเลือด + FFP แล้ว workup BA",
  "ทารก 4 สัปดาห์ แม่เทียบอุจจาระกับ stool color card ได้สีซีด แต่ตัวเหลืองไม่มาก → ยังต้องเจาะ DB เพราะอุจจาระซีดสำคัญกว่าระดับความเหลือง"])

mk(Q, 58, [26],
 stem="A term newborn remains visibly jaundiced. Beyond what age must this jaundice prompt a fractionated bilirubin test?",
 opts=["Two weeks","Three weeks","One week","Six weeks","Twelve weeks"],
 interp="ทารกครบกำหนดที่ยังเหลือง → ถามจุดตัดอายุที่ต้องเจาะ fractionated bilirubin ต้องรู้นิยาม prolonged jaundice (ครบกำหนด &gt;2 สัปดาห์ · preterm &gt;3 สัปดาห์) และอาการที่บอก cholestasis",
 why="Physiologic jaundice ในทารกครบกำหนดขึ้นหลัง 24 ชม. สูงสุดราววันที่ 3–5 และ<b>หายภายในราว 2 สัปดาห์</b> · เหลืองที่<b>เกิน 14 วัน</b> (ครบกำหนด) หรือ <b>21 วัน</b> (preterm) จึงเรียก <b>prolonged jaundice</b> ต้องเจาะ <b>total + direct bilirubin</b> เพื่อหา cholestasis โดยเฉพาะ BA ที่ต้องผ่าตัดภายใน 60 วัน (NASPGHAN-ESPGHAN 2017, NICE CG98) · อาการ cholestasis ที่ต้องถามทุกราย: <b>อุจจาระซีด ปัสสาวะเข้ม</b> — ถ้ามีให้เจาะทันทีไม่ต้องรอครบ 2 สัปดาห์ · <b>ตับโตเป็น late sign</b> (เกิดเมื่อ cholestasis และพังผืดสะสมแล้ว) การรอให้ตับโตก่อนตรวจจึงช้าเกินไป · ข้อยกเว้นคือทารกนมแม่ที่ตรวจร่างกาย อุจจาระ ปัสสาวะปกติ NASPGHAN ยอมให้เลื่อนถึง 3 สัปดาห์ · สไลด์หน้า 26 <b>\"Clinical signs: Prolonged jaundice (&gt;2 weeks)\"</b> และลายมือไฟล์ 78 ใต้ hepatomegaly <b>\"late presentation\"</b>",
 wrong={
  "B":"3 สัปดาห์ (21 วัน) เป็นเกณฑ์ของ<b>ทารกเกิดก่อนกำหนด</b> และเป็นข้อยกเว้นให้ทารกนมแม่ที่ตรวจร่างกาย อุจจาระ ปัสสาวะปกติ — ไม่ใช่เกณฑ์ทั่วไปของทารกครบกำหนด · จะถูกถ้าทารกเกิดก่อนกำหนด 33 สัปดาห์ที่ยังเหลือง แล้วถามว่าเกินอายุเท่าไรต้องเจาะ fractionated bilirubin",
  "C":"ไม่มีสถานการณ์ใดที่ใช้ 1 สัปดาห์เป็นจุดตัด เพราะทารกครบกำหนดอายุ 1 สัปดาห์ที่ยังเหลืองเล็กน้อยยังอยู่ในช่วง physiologic และ breastfeeding jaundice ตามปกติ · การเจาะ DB ก่อน 2 สัปดาห์ทำเพราะมีอาการ cholestasis (อุจจาระซีด ปัสสาวะเข้ม) ไม่ใช่เพราะอายุครบ 1 สัปดาห์",
  "D":"ไม่มีสถานการณ์ใดที่ควรรอถึง 6 สัปดาห์ — อายุ 42 วันเหลือเวลาก่อน Kasai &lt;60 วันไม่ถึง 3 สัปดาห์ ไม่พอสำหรับ US, DISIDA และ IOC · 6 สัปดาห์มักเป็นอายุที่ทารก BA <b>ถูกส่งต่อช้า</b>ในทางปฏิบัติ ไม่ใช่เกณฑ์เริ่มตรวจ",
  "E":"ไม่มีสถานการณ์ใดที่ควรรอถึง 12 สัปดาห์ แม้ breast milk jaundice จะอยู่ได้ถึง 8–12 สัปดาห์ — การรู้ว่าเป็น breast milk jaundice ต้องได้จาก DB ปกติตั้งแต่ 2–3 สัปดาห์ และอายุ 12 สัปดาห์ (84 วัน) เลยช่วง Kasai ที่ได้ผลดีที่สุดไปแล้ว"},
 trap="จำสลับกับเกณฑ์ preterm (3 สัปดาห์) หรือคิดว่าต้องรอให้มีตับโตก่อน — ทารกครบกำหนดใช้ 2 สัปดาห์ และตับโตเป็น late sign · มีอุจจาระซีดเมื่อใดเจาะทันทีไม่ต้องรอเกณฑ์อายุ",
 summary=["Prolonged jaundice: <b>ครบกำหนด &gt;2 สัปดาห์ · preterm &gt;3 สัปดาห์</b> → TB + DB",
  "Physiologic jaundice: เริ่มหลัง 24 ชม. สูงสุดวัน 3–5 หายในราว 2 สัปดาห์ · เหลืองใน 24 ชม.แรก = pathologic เสมอ",
  "ทารกนมแม่ที่ทุกอย่างปกติ เลื่อนตรวจได้ถึง 3 สัปดาห์ (NASPGHAN-ESPGHAN 2017)",
  "อุจจาระซีดหรือปัสสาวะเข้ม → เจาะ DB ทันทีทุกอายุ",
  "Clinical signs ของ BA: prolonged jaundice, pale stool, dark urine, hepatomegaly (late) · ระยะท้าย splenomegaly, ascites, failure to thrive",
  "DB &gt;1.0 mg/dL = ผิดปกติ · เป้าหมายคือ Kasai &lt;60 วัน"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตัวพิมพ์สไลด์หน้า 26 ระบุ &gt;2 weeks (ไฟล์ 78 ใส่ดาวแดงสัญลักษณ์คณะ) ตรงกับ NASPGHAN-ESPGHAN 2017 และ NICE CG98 (14 วันในทารกครบกำหนด) · โจทย์ระบุ term เพื่อตัดเกณฑ์ 21 วันของ preterm · ลายมือไฟล์ 78 'ถ้าไม่ใช่ breast feeding' สอดคล้องกับข้อยกเว้น 3 สัปดาห์ของทารกนมแม่ที่ปกติทุกอย่าง แต่ไม่ได้เปลี่ยนเกณฑ์ทั่วไป",
 mnemonic="<b>'Term สอง Preterm สาม — เกินแล้วเจาะ Direct'</b>",
 guide="NASPGHAN-ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (J Pediatr Gastroenterol Nutr 2017;64:154–168); NICE CG98 Jaundice in newborn babies under 28 days (updated 2023); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Biliary atresia",
 variants=["ทารกครบกำหนดอายุ 10 วัน เหลืองเล็กน้อย แต่แม่บอกอุจจาระสีขาวซีด → เจาะ TB + DB ทันทีไม่ต้องรอครบ 2 สัปดาห์",
  "ทารกครบกำหนดอายุ 16 วัน เหลืองจางลงต่อเนื่อง อุจจาระเหลือง → ยังต้องเจาะ TB + DB หนึ่งครั้งเพราะเลย 14 วันแล้ว",
  "ทารก BA อายุ 4 เดือนที่ไม่ได้รับการผ่าตัด ตับม้ามโต ท้องมาน → late presentation พิจารณาปลูกถ่ายตับเป็นหลัก",
  "ทารกเกิดก่อนกำหนด 30 สัปดาห์ อายุ 25 วัน ยังเหลือง → เกิน 21 วันแล้ว เจาะ TB + DB"])

save(Q, OUT)

mk(Q, 59, [26],
 stem="A 7-week-old boy with conjugated hyperbilirubinemia, acholic stools, and a triangular cord sign on ultrasound is scheduled for intraoperative cholangiography. He received intramuscular vitamin K at birth. Preoperative tests show an INR of 2.6, a platelet count of 310,000/µL, and a normal fibrinogen level. He has no active bleeding. What is the most appropriate management of the coagulopathy?",
 opts=["Fresh frozen plasma transfusion","Platelet transfusion","Oral vitamin K with feeds","Cryoprecipitate infusion","Intravenous vitamin K"],
 interp="ทารก 7 สัปดาห์ สงสัย BA รอผ่า IOC มี INR ยาว เกล็ดเลือดและ fibrinogen ปกติ ไม่มีเลือดออก → ถามวิธีแก้ coagulopathy ต้องรู้กลไกที่ vit K ดูดซึมไม่ได้ใน cholestasis และทางให้ที่ได้ผล",
 why="Vitamin K เป็น<b>วิตามินละลายในไขมัน</b> การดูดซึมต้องอาศัย<b>bile salts สร้าง micelle</b> ในลำไส้ — BA ที่น้ำดีลงลำไส้ไม่ได้จึงขาด vit K → ตับ carboxylate factor II, VII, IX, X ไม่ได้ → <b>PT/INR ยาว</b> แม้ได้ IM vit K ตอนเกิด เพราะฤทธิ์ป้องกันหมดไปแล้ว (เป็นที่มาของ late vitamin K deficiency bleeding อายุ 2–12 สัปดาห์ ซึ่งอาจมาด้วยเลือดออกในสมอง) · การแก้ต้อง<b>ให้ vit K ทางหลอดเลือด</b> (IV ช้า ๆ) ข้ามปัญหาการดูดซึม แล้ว<b>ตรวจ INR ซ้ำในราว 12–24 ชม.</b> ถ้าแก้ได้ยืนยันว่าเป็นการขาด vit K ถ้าแก้ไม่ได้บ่งว่า<b>ตับสังเคราะห์ไม่ได้</b> (cirrhosis หรือ liver failure) · FFP สงวนไว้สำหรับเลือดออกจริงหรือต้องผ่าด่วนก่อน vit K ออกฤทธิ์ · ระยะยาวหลัง Kasai ให้ ADEK เสริมและติดตาม INR · สไลด์หน้า 26 ตัวพิมพ์ <b>\"PT, INR\"</b> และลายมือไฟล์ 79 ต่อท้าย <b>\"(fat soluble vit absorp)\"</b>",
 wrong={
  "A":"FFP เติม clotting factor ได้ทันทีแต่<b>อยู่สั้น</b> ไม่แก้ต้นเหตุ เพิ่ม volume และความเสี่ยงจากการรับเลือด — ทารกในโจทย์ไม่มีเลือดออกและมีเวลาให้ vit K ออกฤทธิ์ก่อนผ่า · จะถูกถ้าทารก cholestasis มาด้วยชักจากเลือดออกในสมอง INR 6 ต้องแก้ทันที (ให้ FFP ร่วมกับ IV vit K)",
  "B":"เกล็ดเลือดไม่ได้แก้ PT/INR ที่ยาว และผู้ป่วยในโจทย์เกล็ดเลือด 310,000/µL ปกติ · ใน BA ระยะท้ายเกล็ดเลือดต่ำได้จาก hypersplenism แต่ไม่ใช่ภาพนี้ · จะถูกถ้าทารกที่ต้องผ่าตัดมีเกล็ดเลือด 20,000/µL จาก neonatal alloimmune thrombocytopenia ขณะที่ INR ปกติ",
  "C":"Vit K ทางปากต้องอาศัยน้ำดีในการดูดซึม — ใน cholestasis ที่อุจจาระซีด ดูดซึมได้น้อยและไม่แน่นอน จึงไม่เหมาะแก้ INR ที่ยาวก่อนผ่า · จะถูกถ้าทารกหลัง Kasai ที่ bile flow กลับมาดี อุจจาระเหลือง INR ยาวเล็กน้อย 1.3 ไม่มีเลือดออกและไม่มีหัตถการที่ต้องทำ (ปรับ vit K ทางปากเสริม)",
  "D":"Cryoprecipitate ให้ fibrinogen, factor VIII, vWF และ XIII ใช้เมื่อ fibrinogen ต่ำ — ผู้ป่วยในโจทย์ fibrinogen ปกติ และ factor ที่ขาดคือกลุ่มพึ่ง vit K (II, VII, IX, X) ซึ่ง cryo แทบไม่มี · จะถูกถ้าทารก sepsis มี DIC เลือดออกตามรอยเจาะ fibrinogen 60 mg/dL"},
 trap="เห็นว่าได้ IM vit K ตอนเกิดแล้วจึงคิดว่าไม่ใช่การขาด vit K และกระโดดไป FFP — vit K ตอนเกิดป้องกันได้ชั่วคราว ใน cholestasis ยังขาดได้ · ไม่มีเลือดออก + fibrinogen และเกล็ดเลือดปกติ = IV vit K แล้ววัด INR ซ้ำ",
 summary=["BA + INR ยาว = <b>ขาด vit K จากการดูดซึมไขมันไม่ได้</b> (ไม่มีน้ำดีสร้าง micelle) → <b>ให้ vit K ทางหลอดเลือด</b>",
  "INR แก้ได้ใน 12–24 ชม. = ขาด vit K · แก้ไม่ได้ = ตับสังเคราะห์ไม่ได้ (cirrhosis)",
  "FFP: เลือดออกจริงหรือต้องผ่าด่วน · cryo: fibrinogen ต่ำ · platelet: เกล็ดเลือดต่ำ",
  "Late VKDB (2–12 สัปดาห์): cholestasis + นมแม่ → เลือดออกในสมองได้ แม้ได้ IM vit K ตอนเกิด",
  "ขาดวิตามินละลายในไขมันครบชุด ADEK: xerophthalmia (A) · rickets (D) · neuropathy (E) · เลือดออก (K)",
  "หลัง Kasai: ADEK เสริม + UDCA และติดตาม INR ระยะยาว"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — กลไกตรงกับลายมือไฟล์ 79 สไลด์หน้า 26 ที่เขียนต่อท้าย INR ว่าเป็นปัญหาการดูดซึมวิตามินละลายในไขมัน และ NASPGHAN-ESPGHAN 2017 ให้ตรวจ PT/INR ตั้งแต่ต้นและแก้ด้วย parenteral vitamin K ในทารก cholestasis · ตัวพิมพ์สไลด์ระบุเพียงชื่อ lab ไม่ได้บอกวิธีแก้ คำตอบจึงอาศัย guideline และตำราเป็นหลัก",
 mnemonic="<b>'ไม่มีน้ำดี = ไม่มี ADEK · INR ยาวให้ K เข้าเส้น'</b>",
 guide="NASPGHAN-ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (J Pediatr Gastroenterol Nutr 2017;64:154–168); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Biliary atresia; Tam PKH et al. Biliary atresia. Nat Rev Dis Primers 2024;10:47",
 variants=["ทารก BA ได้ IV vit K แล้ว 24 ชม. INR ยังยาวเท่าเดิม ร่วม albumin ต่ำ ท้องมาน → synthetic liver failure จาก cirrhosis พิจารณาปลูกถ่ายตับ",
  "เด็ก 8 เดือนหลัง failed Kasai ขาโก่ง ALP สูง → rickets จากขาด vit D ให้ vit D ขนาดสูงหรือรูปแบบละลายน้ำ",
  "เด็ก cholestasis เรื้อรังเดินเซ reflex หาย → ขาด vit E (neuropathy) ให้ vitamin E รูปแบบ TPGS",
  "ทารก cholestasis ก่อนเจาะ percutaneous liver biopsy INR 1.9 → ให้ IV vit K ก่อนแล้วตรวจ INR ซ้ำจนปลอดภัยจึงเจาะ"])

mk(Q, 60, [26],
 stem="A 6-week-old girl has had jaundice since 2 weeks of age, with pale stools and dark urine. She is feeding well and gaining weight. The liver is firm and palpable 3 cm below the costal margin; the spleen is not palpable. Which set of laboratory results is most consistent with the most likely diagnosis?",
 opts=["TB 9.0, DB 6.8 mg/dL, GGT 620 U/L, ALT 140 U/L, albumin 3.7 g/dL","TB 16.0, DB 0.7 mg/dL, GGT 45 U/L, ALT 20 U/L, albumin 3.9 g/dL","TB 9.0, DB 6.8 mg/dL, GGT 30 U/L, ALT 140 U/L, albumin 3.7 g/dL","TB 9.0, DB 6.8 mg/dL, GGT 620 U/L, ALT 2400 U/L, albumin 3.7 g/dL","TB 3.0, DB 0.4 mg/dL, GGT 40 U/L, ALT 25 U/L, albumin 3.8 g/dL"],
 interp="ทารก 6 สัปดาห์ เหลืองตั้งแต่ 2 สัปดาห์ อุจจาระซีด ปัสสาวะเข้ม ตับโตแข็ง น้ำหนักขึ้นดี = สงสัย BA → ถามชุด lab ที่เข้ากัน ต้องรู้ pattern: DB เด่น · GGT สูง · transaminase สูงไม่มาก · albumin ยังปกติในระยะต้น",
 why="BA เป็นการอุดตันของท่อน้ำดี lab จึงเป็น <b>cholestatic pattern</b>: <b>DB เด่น</b> (&gt;1.0 mg/dL และมักเกิน 20% ของ TB) · <b>GGT และ ALP สูงชัด</b> (GGT มักหลายร้อย U/L เพราะเยื่อบุท่อน้ำดีถูกทำลายและมีการเพิ่มจำนวนของท่อเล็ก) · AST/ALT สูงเพียง<b>เล็กน้อยถึงปานกลาง</b> (มักไม่กี่ร้อย U/L) ไม่ใช่หลักพันแบบ hepatitis · <b>albumin ยังปกติ</b>ในช่วงแรกเพราะตับยังสังเคราะห์ได้ จะต่ำเมื่อเข้าสู่ cirrhosis ระยะท้าย ขณะที่ PT/INR อาจยาวได้ตั้งแต่ต้นจากการขาด vit K ไม่ใช่จากตับวาย · GGT เป็นตัวแยกสำคัญ: cholestasis ที่ <b>GGT ต่ำ</b>ชี้ไปทาง PFIC 1–2 หรือ bile acid synthesis defect · lab ช่วยจัดกลุ่มแต่ไม่วินิจฉัย BA — ต้องต่อด้วย US และ DISIDA หรือ IOC · สไลด์หน้า 26 ลายมือไฟล์ 79 วง DB พร้อมคำว่า <b>\"เด่น\"</b> และเหนือ Alb <b>\"late จะ ↓\"</b>",
 wrong={
  "B":"TB สูงแต่ DB เพียง 0.7 = <b>unconjugated hyperbilirubinemia</b> GGT และ ALT ปกติ — ไม่เข้ากับอุจจาระซีดและปัสสาวะเข้ม เป็นภาพของ breast milk jaundice, hemolysis หรือ hypothyroidism · จะถูกถ้าทารกนมแม่ 6 สัปดาห์ เหลืองแต่แข็งแรง อุจจาระเหลืองทอง ปัสสาวะใส ตับไม่โต",
  "C":"DB เด่นเหมือน BA แต่ <b>GGT ต่ำ</b> ซึ่งไม่เข้ากับการทำลายท่อน้ำดี — cholestasis ที่ GGT ต่ำชี้ไปทาง PFIC 1–2 (ATP8B1, ABCB11) หรือ bile acid synthesis defect · จะถูกถ้าทารก 2 เดือน cholestasis คันมาก ท้องเสีย และพี่น้องเป็นโรคตับเรื้อรังแบบเดียวกัน",
  "D":"ALT หลักพันบ่งการตายของเซลล์ตับรุนแรง (hepatocellular pattern) เช่น neonatal hepatitis จากไวรัส HSV, enterovirus หรือ ischemia — BA ไม่ทำให้ transaminase สูงระดับนี้ · จะถูกถ้าทารก 2 สัปดาห์ไข้ ซึม ตับโต INR ยาว ALT หลายพัน และแม่มีแผลที่อวัยวะเพศช่วงคลอด (neonatal HSV)",
  "E":"ค่าเกือบปกติทั้งหมด TB 3 DB 0.4 — ไม่อธิบายทารกที่ตัวเหลือง อุจจาระซีด ปัสสาวะเข้ม และตับโตแข็ง · จะถูกถ้าทารก 6 สัปดาห์ที่เคยเหลืองจาก breast milk jaundice และตอนนี้เหลืองจางลงมาก อุจจาระเหลือง ปัสสาวะใส ตับไม่โต"},
 trap="เห็น DB เด่นในหลายช้อยแล้วเลือกช้อยที่ค่าดูหนักที่สุด (ALT หลักพัน) หรือคิดว่า albumin ต้องต่ำเพราะตับโต — BA ระยะต้นเป็น cholestatic pattern: DB + GGT สูง ALT ไม่มาก albumin ยังปกติ",
 summary=["Lab ของ BA = <b>cholestatic pattern</b>: DB เด่น · GGT/ALP สูงชัด · AST/ALT สูงไม่มาก · albumin ปกติในระยะต้น",
  "Albumin ต่ำ = late (cirrhosis) · INR ยาวได้ตั้งแต่ต้นจากขาด vit K",
  "GGT ต่ำ + cholestasis → PFIC 1–2, bile acid synthesis defect · GGT สูงพบใน BA และ Alagille",
  "ALT หลักพัน → hepatitis, ischemia, neonatal HSV ไม่ใช่ BA",
  "Unconjugated เด่น → breast milk jaundice, hemolysis, hypothyroidism",
  "Lab จัดกลุ่มได้แต่ไม่วินิจฉัย BA → US → DISIDA หรือ IOC · MMP-7 ในเลือดเป็น biomarker ใหม่ที่ไวต่อ BA"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ชุด lab ตรงกับลายมือไฟล์ 79 สไลด์หน้า 26 ที่วง DB ว่าเด่น วาดลูกศรขึ้นที่ AST, ALT, ALP, GGT และเขียนว่า albumin late จะลด · ช้อย A จงใจให้ albumin ปกติเพราะทารกอายุ 6 สัปดาห์ยังโตดี · ตัวเลขในช้อยเป็นค่าตัวอย่างตาม pattern ที่ NASPGHAN-ESPGHAN 2017 และ Holcomb 2020 อธิบาย ไม่ใช่เกณฑ์ตัดสินตายตัว",
 mnemonic="<b>'BA: D เด่น G สูง ALT ไม่พุ่ง Alb ปกติ (ช่วงแรก)'</b>",
 guide="NASPGHAN-ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (J Pediatr Gastroenterol Nutr 2017;64:154–168); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Biliary atresia; Tam PKH et al. Biliary atresia. Nat Rev Dis Primers 2024;10:47",
 variants=["ทารก BA อายุ 5 เดือนที่มาช้า ท้องมาน ม้ามโต albumin 2.4 g/dL → BA ระยะท้ายร่วม cirrhosis พิจารณาปลูกถ่ายตับ",
  "ทารก cholestasis GGT สูง ใบหน้าสามเหลี่ยม มี murmur และ butterfly vertebrae → Alagille ไม่ทำ Kasai เพราะทำให้ผลแย่ลง",
  "ทารก 40 วัน cholestasis DB 6 GGT 400 ALT 90 US ไม่พบ triangular cord → DISIDA scan ต่อ",
  "ทารก cholestasis ที่ cholesterol สูงมากร่วม xanthoma และคันมาก → นึกถึง Alagille มากกว่า PFIC เพราะ GGT สูง"])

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

_fx(51, interp="เด็ก non-palpable UDT ข้างเดียว ส่องกล้องเห็น vas + spermatic vessels ลอดเข้า internal ring ไม่มีอัณฑะในท้อง → ถามขั้นต่อไป ต้องแยก finding ของ lap: อัณฑะในท้อง · vessels ปลายตัน · vessels เข้า ring",
    why="Diagnostic laparoscopy ใน non-palpable UDT ตัดสินจาก<b>ปลายทางของ spermatic vessels</b> ไม่ใช่ vas อย่างเดียว: (1) <b>เห็นอัณฑะในท้อง</b> → single-stage lap orchidopexy ถ้าใกล้ ring หรือ <b>two-stage Fowler-Stephens</b> ถ้าสูงจน vessels สั้น · (2) <b>vessels ปลายตันเหนือ ring</b> = vanishing testis → หยุดได้ · (3) <b>vas + vessels เข้า internal ring</b> (~40%) แบบในโจทย์ = อัณฑะหรือซากอยู่ในคลอง → ต้อง<b>สำรวจขาหนีบ ± ถุงอัณฑะ</b> พบอัณฑะดีทำ orchidopexy พบ <b>nubbin</b> ตัดออก เพราะราว 10% ยังมี germ cell หรือ seminiferous tubule ที่มีชีวิต · หยุดเพราะไม่เห็นอัณฑะในท้องจะพลาดอัณฑะใน canal · สไลด์หน้า 22 <b>\"Laparoscopic diagnosis with possible orchidopexy or orchiectomy\"</b> และลายมือไฟล์ 79 <b>\"ถ้าหาไปไม่เจอ แต่ vas def int vss int canal → ต้อง explore inguinal\"</b>",
    opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — AUA 2014 (amended 2018) และ EAU/ESPU 2025: vessels เข้า internal ring ต้องสำรวจขาหนีบ blind-ending vessels จึงหยุดได้ · ตรงกับลายมือไฟล์ 79 ขอบขวาสไลด์หน้า 22 · ตัวพิมพ์ให้เพียง orchidopexy or orchiectomy ไม่แยกเงื่อนไข",
    w_A="หยุดและบันทึกว่าไม่มีอัณฑะใช้ได้เมื่อเห็น <b>vessels ปลายตันในท้อง</b> (vanishing testis) — vessels ที่ลอดเข้า ring บอกว่ายังมีอัณฑะหรือซากในคลอง · จะถูกถ้าเด็กชาย non-palpable UDT ส่องกล้องพบ vessels เรียวเล็กปลายตันเหนือ internal ring",
    w_B="Fowler-Stephens หนีบ testicular vessels ให้อัณฑะอยู่ด้วย collateral จาก artery to vas แล้วดึงลงในราว 6 เดือน ใช้กับ<b>อัณฑะในท้องที่อยู่สูง</b> — ในโจทย์ไม่เห็นอัณฑะในท้อง · จะถูกถ้าเด็ก 1 ปีส่องกล้องพบอัณฑะใกล้ไต ห่าง ring มาก",
    w_D="Karyotype และ hormone ใช้เมื่อสงสัย <b>DSD</b> เช่นคลำอัณฑะไม่ได้ทั้งสองข้าง หรือ UDT ร่วม hypospadias — ในโจทย์เป็นข้างเดียว อวัยวะเพศปกติ · จะถูกถ้าทารกแรกเกิดคลำอัณฑะไม่ได้ทั้งสองข้างร่วมกับ hypospadias รุนแรง",
    w_E="Single-stage lap orchidopexy ทำเมื่อ<b>เห็นอัณฑะในท้องใกล้ internal ring</b> และ vessels ยาวพอ — ในโจทย์ไม่เห็นอัณฑะในท้องเลย · จะถูกถ้าเด็ก 1 ปีส่องกล้องพบอัณฑะขนาดปกติอยู่เหนือ internal ring เพียงเล็กน้อย",
    variants=["สำรวจขาหนีบพบเพียงก้อนเนื้อเยื่อสีน้ำตาลไม่กี่มิลลิเมตรที่ปลาย vas และ vessels → nubbin ตัดออกส่งพยาธิ",
              "เด็กชาย 15 ปีพบอัณฑะข้างเดียวในท้อง อีกข้างปกติ → orchiectomy ดีกว่าดึงลง เพราะแทบไม่สร้างอสุจิและเสี่ยงมะเร็ง",
              "Fowler-Stephens ระยะแรกหนีบ vessels ไปแล้ว 6 เดือน → ระยะสองดึงอัณฑะลงถุงโดยอาศัยเลือดจาก artery to vas"])
_fx(52, opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตรงกับตัวพิมพ์สไลด์หน้า 22 และ AUA 2014 (amended 2018) · จุดต่าง: บรรทัดถัดไปของสไลด์เขียน spontaneous descent 3 to 12 months แต่ AUA/EAU ระบุว่าหลัง 6 เดือนแทบไม่ลงเอง จึงไม่ควรรอถึง 12 เดือน",
    w_A="ผ่าในเดือนแรกเร็วเกินไปสำหรับ UDT — ยังลงเองได้สูง vessels เล็กบาง เสี่ยง atrophy · จะถูกถ้าทารก 3 สัปดาห์มี inguinal hernia ที่ incarcerate ร่วมกับ UDT ข้างเดียวกัน ต้องผ่า herniotomy เร่งด่วนจึงทำ orchidopexy ไปในครั้งนั้น",
    w_B="2–4 เดือนอัณฑะยังลงเองได้ การนัดผ่า UDT ธรรมดาช่วงนี้จึงไม่คุ้ม AUA ให้ส่งต่อที่ 6 เดือน · จะถูกถ้าทารก 3 เดือนมี UDT ร่วม inguinal hernia ข้างเดียวกันที่นัดทำ herniotomy จึงทำ orchidopexy ไปพร้อมกัน",
    w_C="รอถึง 2–3 ปีเกินกรอบ 18 เดือน germ cell ลดลงแล้ว — เป็นอายุที่ใช้ในอดีต · จะถูกถ้าเด็กชายที่ไม่เคยได้รับการตรวจ เพิ่งพบ UDT คลำได้ครั้งแรกตอนอายุ 2 ปีครึ่ง ซึ่งต้องผ่าเมื่อวินิจฉัย",
    w_E="การรอให้อัณฑะโตตอนวัยหนุ่มเป็นความเชื่อเก่า — ถึงตอนนั้น spermatogenesis เสียถาวรและลดความเสี่ยงมะเร็งได้น้อยกว่า · จะถูกถ้าเด็กชาย 13 ปีเพิ่งพบ UDT คลำได้ที่ขาหนีบ อีกข้างปกติ และเลือกเก็บอัณฑะไว้")
Q['52']['variants'] = Q['52']['variants'][:3]
# 53 — superficial inguinal pouch = ectopic (ไม่ลงเอง ขัด Q41/42) → เปลี่ยนเป็น inguinal canal
_r(53, 'stem', 'palpable in the superficial inguinal pouch', 'palpable in the inguinal canal')
_fx(53, opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — AUA 2014 (amended 2018) ให้ส่งต่อเมื่อไม่ลงที่ 6 เดือน (corrected) EAU/ESPU 2025 ไม่ผ่าก่อน 6 เดือน · สไลด์หน้า 22 เขียน spontaneous descent 3 to 12 months และลายมือไฟล์ 79 'รออายุ 6-12 m' ยาวกว่า guideline",
    w_B="ผ่าภายในไม่กี่สัปดาห์ตอน 2 เดือนคือผ่าก่อนรู้ว่าอัณฑะจะลงเองหรือไม่ cord เล็กเสี่ยง atrophy และความกังวลของแม่ไม่ใช่ข้อบ่งชี้ · จะถูกถ้าเด็กชาย 8 เดือนมี UDT คลำได้ที่ขาหนีบ ไม่ลงเลยตั้งแต่เกิด",
    w_C="สำรวจขาหนีบฉุกเฉินใช้เมื่อมี<b>อาการเฉียบพลัน</b> — ทารกในโจทย์ไม่ปวด ไม่บวม ไม่แดง · จะถูกถ้าทารก 2 เดือนที่รู้ว่ามี UDT ร้องกวนไม่หยุด ก้อนที่ขาหนีบข้างนั้นบวมแข็งแดงเจ็บขึ้นทันที",
    w_D="hCG/GnRH ทำให้อัณฑะลงได้น้อย (สำเร็จไม่ถึง 20% และกลับขึ้นได้) และอาจกระตุ้น germ cell apoptosis · AUA และ EAU/ESPU ไม่แนะนำ · ไม่มีสถานการณ์ใดที่ guideline ปัจจุบันแนะนำ hCG เพื่อให้อัณฑะลงแทนการรอหรือผ่าตัด",
    w_E="Karyotype และ endocrine เป็นขั้นแรกเมื่อสงสัย DSD — ในโจทย์เป็นข้างเดียว คลำได้ อวัยวะเพศปกติ · จะถูกถ้าทารกแรกเกิดดูเป็นชายแต่คลำอัณฑะไม่ได้ทั้งสองข้าง ต้องตรวจ 17-OHP, electrolyte และ karyotype ทันที")
_r(54, 'why', ' · ลำดับการวินิจฉัย: fractionated bilirubin → US → DISIDA หรือ IOC', '')
_fx(54, interp="ทารก 6 สัปดาห์ conjugated jaundice + อุจจาระซีด + ปัสสาวะเข้ม = obstructive cholestasis → ถามสาเหตุที่น่าจะเป็นที่สุด ต้องรู้ว่าสาเหตุที่พบบ่อยที่สุดในทารกคือ BA",
    opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงกับประโยคแรกสไลด์หน้า 25 (ไฟล์ 79 ไฮไลต์ชมพู) และ NASPGHAN-ESPGHAN 2017 ที่ระบุ BA เป็นสาเหตุที่พบบ่อยที่สุดของ cholestasis ในทารก · ช้อยอื่นเป็นสาเหตุจริงแต่ต้องมีเบาะแสเฉพาะที่โจทย์ไม่ได้ให้",
    w_A="Choledochal cyst คือท่อน้ำดีโป่งแต่กำเนิด infantile form เหลือง + อุจจาระซีดคล้าย BA ได้ แต่พบน้อยกว่ามาก และ US เห็นถุงน้ำชัด · จะถูกถ้าทารก 6 สัปดาห์ conjugated jaundice และ US พบถุงน้ำต่อเนื่องกับ CBD ที่ขยาย",
    w_B="Alagille (JAG1, NOTCH2) มี paucity of interlobular bile ducts cholestasis GGT สูงคล้าย BA แต่มี<b>ลักษณะนอกตับ</b> · จะถูกถ้าทารก cholestasis มี murmur จาก peripheral pulmonary stenosis และ X-ray พบ butterfly vertebrae",
    w_D="Inspissated bile คือน้ำดีข้นอุดท่อหลัง<b>hemolysis รุนแรง</b> TPN หรือ cystic fibrosis — ต้องมีปัจจัยนำ · จะถูกถ้าทารกที่เคยมี Rh hemolytic disease จนเปลี่ยนถ่ายเลือด ต่อมาเหลืองแบบ conjugated US เห็น sludge ใน CBD ที่ขยาย",
    w_E="A1AT deficiency (PiZZ) เป็นสาเหตุ<b>ทางพันธุกรรม</b>ที่พบบ่อยที่สุด แต่โดยรวมพบน้อยกว่า BA และไม่ใช่การอุดท่อ · จะถูกถ้าทารก cholestasis ที่ระดับ A1AT ต่ำ phenotype PiZZ biopsy พบ PAS-positive diastase-resistant globules")
Q['54']['variants'] = Q['54']['variants'][:3]
_r(55, 'why', 'ตัวกระตุ้นที่เสนอ เช่น ไวรัส (CMV, reovirus, rotavirus) toxin (biliatresone) และพันธุกรรม', 'ตัวกระตุ้น: ไวรัส toxin พันธุกรรม')
Q['53']['variants'] = Q['53']['variants'][:3]
_fx(55, opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ตรงกับนิยามสไลด์หน้า 25 (ลายมือไฟล์ 78 'progressive' และไฟล์ 79 'อักเสบ จน bile duct obliterate ไป') และตัวเลขเอเชียตะวันออกที่ตัวพิมพ์ทำตัวหนา · Holcomb 2020 และ Tam 2024 อธิบายแบบเดียวกัน",
    w_A="ท่อน้ำดีโป่งแต่กำเนิดที่เสี่ยง cholangiocarcinoma คือ <b>choledochal cyst</b> — ท่อขยาย ไม่ได้ถูกทำลายจนตัน US เห็นถุงน้ำ · จะถูกถ้าเด็กหญิง 4 ปีปวดท้อง เหลือง คลำได้ก้อนใต้ชายโครงขวา US พบ CBD โป่งเป็นถุง",
    w_C="Paucity of interlobular ducts + pulmonary stenosis + butterfly vertebrae คือ <b>Alagille syndrome</b> (AD, JAG1) — ท่อในตับน้อย ท่อนอกตับไม่ถูกทำลาย · จะถูกถ้าทารกที่ biopsy พบ bile duct paucity ร่วม posterior embryotoxon",
    w_E="Sludge หรือนิ่วอุดคือ <b>inspissated bile หรือ choledocholithiasis ในทารก</b> ท่อยังมีรูและขยายเหนือจุดอุด ต้องมีปัจจัยนำ — ไม่ใช่การอักเสบทำลายผนังท่อ · จะถูกถ้าทารกก่อนกำหนดที่ได้ TPN นาน เหลืองแบบ conjugated US พบ CBD ขยายมีตะกอนอุด")
Q['55']['variants'] = Q['55']['variants'][1:]
_fx(55, w_D="Canalicular transport defect ที่ GGT ต่ำคือ <b>PFIC 1–2</b> (ATP8B1, ABCB11) — ปัญหาของเซลล์ตับ ท่อนอกตับปกติ เด่นที่คันมาก · จะถูกถ้าทารก 3 เดือน cholestasis คันจนเกาเลือดออก GGT ปกติ พี่น้องเป็นโรคตับแบบเดียวกัน")
_r(56, 'why', ' · การวัดแค่ TcB หรือ total bilirubin ไม่พอ เพราะ TB ใน BA อาจไม่สูงมาก', '')
_r(56, 'why', ' (ไฟล์ 78 มีดาวแดงสัญลักษณ์คณะ)', '')
_fx(56, opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — NASPGHAN-ESPGHAN 2017 และ NICE CG98 ให้ทารกที่เหลืองเกิน 14 วัน (preterm 21 วัน) ตรวจ conjugated bilirubin ก่อน ตรงกับสไลด์หน้า 26 ที่ไฟล์ 78 ใส่ดาวแดงสัญลักษณ์คณะหน้า Prolonged jaundice ",
    w_A="Phototherapy ลดได้เฉพาะ <b>unconjugated</b> bilirubin ใน cholestasis ไม่ช่วยและอาจเกิด bronze baby · เริ่มก่อนแยกชนิดทำให้วินิจฉัย BA ช้า · จะถูกถ้าทารก 3 วันกินนมแม่ เหลืองถึงขา TB เกินเกณฑ์ phototherapy ตาม AAP 2022 อุจจาระเหลือง",
    w_B="IOC เป็น gold standard แต่เป็นขั้น<b>ท้าย</b>หลังยืนยัน conjugated hyperbilirubinemia และทำ US — ตอนนี้ยังไม่รู้ว่า bilirubin ชนิดไหนสูง · จะถูกถ้าทารก 7 สัปดาห์ DB 6 mg/dL GGT สูง US พบ triangular cord sign")
_v(56, 1, "ทารก 5 สัปดาห์ DB 4.5 mg/dL INR 2.0 → ให้ IV vitamin K แล้วทำ US ช่องท้อง")
_v(56, 0, "ทารกเกิดก่อนกำหนด 32 สัปดาห์ อายุ 18 วัน ยังเหลืองเล็กน้อย อุจจาระเหลือง → ยังไม่ถึงเกณฑ์ preterm (21 วัน) แต่ถ้าอุจจาระซีดต้องเจาะ DB ทันที")
_r(57, 'why', ' (อายุ 35 วัน เหลือเวลาไม่ถึง 4 สัปดาห์)', '')
_fx(57, interp="ทารกนมแม่ 5 สัปดาห์ เหลืองต่อเนื่อง เคยถูกบอกว่าเป็น breast milk jaundice แต่ตอนนี้อุจจาระซีด ปัสสาวะเข้ม → ถามขั้นต่อไป ต้องรู้ว่า breast milk jaundice เป็น unconjugated ต้องพิสูจน์ด้วย DB ก่อน",
    opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 26 ไฟล์ 78 มีดาวแดงสัญลักษณ์คณะ ลายมือไฟล์ 79 ย้ำว่าเกิน 2 สัปดาห์ไม่น่าใช่ breast milk · ไฟล์ 78 'ถ้าไม่ใช่ breast feeding' ตรงกับ NASPGHAN-ESPGHAN 2017 ที่ให้ทารกนมแม่ที่ปกติทุกอย่างรอได้ถึง 3 สัปดาห์",
    w_A="ให้นมแม่ต่อและอธิบายแม่เป็นการจัดการ breast milk jaundice ที่ถูก — แต่ใช้หลังยืนยันว่าเป็น unconjugated และอุจจาระปกติ · จะถูกถ้าทารกนมแม่ 5 สัปดาห์ แข็งแรง อุจจาระเหลืองทอง ปัสสาวะใส DB ปกติ TB สูงเล็กน้อย",
    w_B="Congenital hypothyroidism ทำให้ prolonged <b>unconjugated</b> jaundice ได้ แต่ไม่อธิบายอุจจาระซีดและปัสสาวะเข้ม และไม่ควรมาก่อน DB · จะถูกถ้าทารก 5 สัปดาห์ที่ DB ปกติ ยังเหลืองร่วมท้องผูก ลิ้นโต ซึม และไม่มีผลคัดกรอง TSH",
    w_C="US ช่องท้องเป็นขั้นที่สอง หา triangular cord, ghost triad หรือ choledochal cyst หลังยืนยัน conjugated hyperbilirubinemia — ส่งก่อนรู้ชนิด bilirubin ทำให้ช้า · จะถูกถ้าทารก 5 สัปดาห์อุจจาระซีดที่ผล DB 5 mg/dL และ GGT สูงออกมาแล้ว",
    w_D="Percutaneous liver biopsy (accuracy ~90%) ใช้มากในอเมริกาเหนือและ UK แต่เป็นขั้นหลัง US/DISIDA และต้องแก้ coagulopathy ก่อน · จะถูกถ้าทารก 6 สัปดาห์ conjugated jaundice ที่ DISIDA เห็น isotope ลงลำไส้ ต้องหาสาเหตุในเนื้อตับ")
_fx(58, opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตัวพิมพ์สไลด์หน้า 26 ระบุ &gt;2 weeks (ไฟล์ 78 ใส่ดาวแดงสัญลักษณ์คณะ) ตรงกับ NASPGHAN-ESPGHAN 2017 และ NICE CG98 · ลายมือไฟล์ 78 'ถ้าไม่ใช่ breast feeding' สอดคล้องกับข้อยกเว้น 3 สัปดาห์ของทารกนมแม่ที่ปกติทุกอย่าง",
    w_B="3 สัปดาห์ (21 วัน) เป็นเกณฑ์ของ<b>ทารกเกิดก่อนกำหนด</b> และข้อยกเว้นของทารกนมแม่ที่ปกติทุกอย่าง — ไม่ใช่เกณฑ์ของทารกครบกำหนดทั่วไป · จะถูกถ้าเป็นทารกเกิดก่อนกำหนด 33 สัปดาห์ที่ยังเหลือง",
    w_C="ไม่มีสถานการณ์ใดที่ใช้ 1 สัปดาห์เป็นจุดตัด เพราะทารกครบกำหนดอายุ 1 สัปดาห์ที่ยังเหลืองเล็กน้อยยังอยู่ในช่วง physiologic · การเจาะ DB ก่อน 2 สัปดาห์ทำเพราะมีอุจจาระซีดหรือปัสสาวะเข้ม ไม่ใช่เพราะอายุ")
_v(58, 3, "ทารกครบกำหนด 3 วัน เหลืองถึงอก อุจจาระเหลือง → ช่วง physiologic ใช้ TSB ตามเกณฑ์ AAP 2022")
_v(58, 1, "ทารกครบกำหนด 16 วัน เหลืองจางลง อุจจาระเหลือง → ยังต้องเจาะ TB + DB เพราะเลย 14 วัน")
_fx(59, opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — กลไกตรงกับลายมือไฟล์ 79 สไลด์หน้า 26 ที่เขียนต่อท้าย INR ว่าเป็นปัญหาการดูดซึมวิตามินละลายในไขมัน และ NASPGHAN-ESPGHAN 2017 ที่ให้ตรวจ PT/INR และแก้ด้วย parenteral vitamin K · ตัวพิมพ์บอกเพียงชื่อ lab",
    w_A="FFP เติม clotting factor ได้ทันทีแต่<b>อยู่สั้น</b> ไม่แก้ต้นเหตุ เพิ่ม volume และความเสี่ยงจากการรับเลือด — ในโจทย์ไม่มีเลือดออกและรอ vit K ออกฤทธิ์ได้ · จะถูกถ้าทารก cholestasis ชักจากเลือดออกในสมอง INR 6 (FFP ร่วม IV vit K)",
    w_B="เกล็ดเลือดไม่แก้ PT/INR ที่ยาว และในโจทย์เกล็ดเลือดปกติ · BA ระยะท้ายเกล็ดเลือดต่ำได้จาก hypersplenism แต่ไม่ใช่ภาพนี้ · จะถูกถ้าทารกที่ต้องผ่าตัดมีเกล็ดเลือด 20,000/µL จาก alloimmune thrombocytopenia ขณะ INR ปกติ",
    w_C="Vit K ทางปากต้องอาศัยน้ำดีในการดูดซึม — ใน cholestasis ที่อุจจาระซีดดูดซึมไม่แน่นอน จึงไม่เหมาะแก้ INR ก่อนผ่า · จะถูกถ้าทารกหลัง Kasai ที่ bile flow ดี อุจจาระเหลือง INR 1.3 ไม่มีเลือดออก ไม่มีหัตถการ",
    w_D="Cryoprecipitate ให้ fibrinogen, factor VIII, vWF, XIII ใช้เมื่อ fibrinogen ต่ำ — ในโจทย์ fibrinogen ปกติ และ factor ที่ขาดคือ II, VII, IX, X ซึ่ง cryo แทบไม่มี · จะถูกถ้าทารก sepsis มี DIC เลือดออกตามรอยเจาะ fibrinogen 60 mg/dL")
Q['59']['variants'] = Q['59']['variants'][:3]
# 60 — ช้อยมี "/" (uchk) → ย้ายหน่วยไป stem
_r(60, 'stem', 'Which set of laboratory results is most consistent with the most likely diagnosis?', 'Which set of laboratory results is most consistent with the most likely diagnosis? Units: bilirubin mg/dL, enzymes U/L, albumin g/dL.')
_fx(60, opts=["TB 9.0, DB 6.8, GGT 620, ALT 140, albumin 3.7",
              "TB 16.0, DB 0.7, GGT 45, ALT 20, albumin 3.9",
              "TB 9.0, DB 6.8, GGT 30, ALT 140, albumin 3.7",
              "TB 9.0, DB 6.8, GGT 620, ALT 2400, albumin 3.7",
              "TB 3.0, DB 0.4, GGT 40, ALT 25, albumin 3.8"],
    interp="ทารก 6 สัปดาห์ เหลืองตั้งแต่ 2 สัปดาห์ อุจจาระซีด ปัสสาวะเข้ม ตับโตแข็ง น้ำหนักขึ้นดี = สงสัย BA → ถามชุด lab ที่เข้ากัน ต้องรู้ pattern: DB เด่น · GGT สูง · ALT สูงไม่มาก · albumin ยังปกติ",
    opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงกับลายมือไฟล์ 79 สไลด์หน้า 26 ที่วง DB ว่าเด่น วาดลูกศรขึ้นที่ AST, ALT, ALP, GGT และเขียนว่า albumin late จะลด · ตัวเลขในช้อยเป็นค่าตัวอย่างตาม pattern ของ NASPGHAN-ESPGHAN 2017 ไม่ใช่เกณฑ์ตายตัว",
    w_B="TB สูงแต่ DB เพียง 0.7 = <b>unconjugated hyperbilirubinemia</b> GGT และ ALT ปกติ — ไม่เข้ากับอุจจาระซีดและปัสสาวะเข้ม เป็นภาพของ breast milk jaundice หรือ hemolysis · จะถูกถ้าทารกนมแม่ 6 สัปดาห์ เหลืองแต่แข็งแรง อุจจาระเหลืองทอง ตับไม่โต",
    w_C="DB เด่นเหมือน BA แต่ <b>GGT ต่ำ</b> ไม่เข้ากับการทำลายท่อน้ำดี — ชี้ไปทาง PFIC 1–2 หรือ bile acid synthesis defect · จะถูกถ้าทารก 2 เดือน cholestasis คันมาก ท้องเสีย และพี่น้องเป็นโรคตับเรื้อรังแบบเดียวกัน",
    w_D="ALT หลักพันบ่งเซลล์ตับตายรุนแรง (hepatocellular pattern) เช่น neonatal HSV, enterovirus หรือ ischemia — BA ไม่ทำให้สูงระดับนี้ · จะถูกถ้าทารก 2 สัปดาห์ไข้ ซึม ตับโต INR ยาว ALT หลายพัน แม่มีแผลที่อวัยวะเพศช่วงคลอด")

save(Q, OUT)
