import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l29_common import mk, save
OUT='parts/fill/l29_r01.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}

# ---------- 1 ----------
mk(Q, 1, [5],
stem="A 2-year-old boy has an intermittent right groin bulge. Which groin hernia type is most common at this age?",
opts=["Direct inguinal hernia","Indirect inguinal hernia","Femoral hernia","Combined pantaloon hernia","Spigelian hernia"],
interp="เด็กชาย 2 ปี มีก้อนขาหนีบขวาเป็น ๆ หาย ๆ → ภาวะ groin hernia ในเด็ก → ถามว่าชนิดไหนพบบ่อยที่สุดในวัยนี้ ต้องใช้หลักว่าไส้เลื่อนขาหนีบเด็กเกือบทั้งหมดมาจาก processus vaginalis ที่ไม่ปิด ไม่ใช่ผนังท้องอ่อนแอแบบผู้ใหญ่",
why="ไส้เลื่อนขาหนีบในเด็กเป็น<b>โรคแต่กำเนิด</b> เกิดจาก <b>patent processus vaginalis (PPV)</b> ที่ไม่ปิดหลัง testis ลงถุงอัณฑะ ถุง hernia จึงออกทาง <b>deep inguinal ring ด้าน lateral ต่อ inferior epigastric vessels (IEV)</b> = <b>indirect inguinal hernia</b> ซึ่งคิดเป็น <b>~95–99%</b> ของ groin hernia ในเด็กทั้งชายและหญิง · ขวา ~60% (testis ขวาลงช้ากว่า PV จึงปิดช้ากว่า) ซ้าย ~30% สองข้าง ~10% · ส่วน <b>direct</b> (ผนังหลังใน Hesselbach's triangle อ่อนแอแบบ acquired) และ <b>femoral</b> hernia ในเด็กพบชนิดละ &lt;1% มักตามหลังการผ่าตัดขาหนีบหรือโรคเนื้อเยื่อเกี่ยวพัน · การรักษาจึงเป็น <b>herniotomy</b> (high ligation ผูกตัดถุง) ไม่ต้องเสริมผนังแบบ herniorrhaphy ผู้ใหญ่ · สไลด์หน้า 5 <b>\"Indirect inguinal hernia, lateral to the inferior epigastric vessels, is the most common type of hernia in children\"</b> และลายมือไฟล์ 79 <b>\"95-99% ในเด็ก\"</b>",
wrong={
"A":"Direct inguinal hernia ดันผ่าน Hesselbach's triangle ด้าน medial ต่อ IEV จากผนังหลัง (transversalis fascia) ที่อ่อนแอแบบ acquired — สัดส่วนสูงขึ้นในชายสูงอายุ แต่ในเด็กพบ &lt;1% · จะถูกถ้าเด็กชาย 6 ปีที่เคยทำ herniotomy ขวามาก่อน กลับมามีก้อนกลมโผล่ตรงเหนือหัวหน่าวเวลาเบ่ง ไม่ลงถุงอัณฑะ ผ่าตัดซ้ำพบ defect อยู่ medial ต่อ IEV",
"C":"Femoral hernia ออกใต้ inguinal ligament ผ่าน femoral canal ด้าน medial ต่อ femoral vein — ในเด็กพบ &lt;1% มักถูกวินิจฉัยผิดเป็น inguinal hernia และพบในหญิงวัยกลางคนถึงสูงอายุมากกว่า · จะถูกถ้าหญิงอายุ 65 ปีมีก้อนแข็งใต้ inguinal ligament ด้านข้างล่างของ pubic tubercle ค่อนลงไปที่ต้นขาด้านใน",
"D":"Pantaloon (saddlebag) hernia คือมีถุงทั้ง indirect และ direct คร่อม IEV ข้างเดียวกัน — เป็นไส้เลื่อนของผู้ใหญ่ ส่วนใหญ่เห็นตอนผ่าตัด ในเด็กแทบไม่พบ · จะถูกถ้าชายอายุ 60 ปีที่ส่องกล้องซ่อมไส้เลื่อนแล้วพบถุงสองถุงข้างเดียวกัน อยู่ทั้ง lateral และ medial ต่อ IEV",
"E":"Spigelian hernia โผล่ผ่าน spigelian fascia ตามแนว linea semilunaris ขอบนอก rectus — อยู่สูงและ lateral กว่าขาหนีบ ในเด็กพบน้อยมากและสัมพันธ์กับ undescended testis ข้างเดียวกัน (spigelian–cryptorchidism) · จะถูกถ้าทารกชายมีก้อนนุ่มที่ผนังท้องน้อยด้านข้างขอบ rectus ร่วมกับถุงอัณฑะข้างนั้นว่าง"},
trap="ติดภาพผู้ใหญ่ว่า 'ไส้เลื่อน = ผนังท้องอ่อน' แล้วเลือก direct — ไส้เลื่อนขาหนีบเด็กแทบทั้งหมดคือ PPV แต่กำเนิด = indirect · ชนิดอื่นนึกถึงเมื่อมีเหตุพิเศษ: เคยผ่าตัดขาหนีบ โรค connective tissue หรือก้อนอยู่ใต้ inguinal ligament",
summary=[
"Groin hernia ในเด็ก = <b>indirect inguinal hernia ~95–99%</b> ทั้งชายและหญิง · ออก deep ring lateral ต่อ IEV",
"กลไก: patent processus vaginalis (congenital) — ไม่ใช่ผนังหลังอ่อนแอแบบผู้ใหญ่",
"ขวา ~60% · ซ้าย ~30% · สองข้าง ~10% · อุบัติการณ์ ~1–5% ในเด็กครบกำหนด สูงถึง ~30% ใน preterm",
"Direct และ femoral ในเด็กพบชนิดละ &lt;1% — นึกถึงเมื่อเคยผ่าตัดขาหนีบ, connective tissue disease หรือก้อนใต้ inguinal ligament",
"Spigelian ในทารกสัมพันธ์กับ UDT ข้างเดียวกัน · pantaloon = indirect + direct คร่อม IEV (ผู้ใหญ่)",
"รักษา: herniotomy ผูกตัดถุงแบบ high ligation ไม่ต้องซ่อมผนัง (ต่างจาก herniorrhaphy ผู้ใหญ่)"],
opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 5 เขียนตรงว่า indirect inguinal hernia เป็น most common type of hernia in children และลายมือไฟล์ 79 ระบุ 95–99% ในเด็ก ตรงกับ Holcomb and Ashcraft 2020 · ถ้านับ umbilical hernia ด้วย ทารกอาจพบบ่อยกว่า แต่ไม่ใช่ groin hernia และส่วนใหญ่ปิดเอง คำถามจึงจำกัดที่ groin hernia ให้คำตอบเดียวชัด",
mnemonic="<b>'เด็ก = Indirect = In-born (PPV แต่กำเนิด)'</b>",
guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; Sabiston Textbook of Surgery 21st ed. (2022) — Pediatric surgery",
variants=[
"เด็กหญิง 8 ปีผ่าตัด inguinal hernia ไปแล้วแต่ก้อนเดิมยังอยู่ ตรวจซ้ำพบก้อนอยู่ใต้ inguinal ligament ด้าน medial ต่อ femoral vein → femoral hernia ที่พลาดไปตอนแรก ต้องผ่าซ่อม femoral canal",
"ทารกชาย 3 เดือน คลอดตอน 29 สัปดาห์ มีก้อนขาหนีบโป่งทั้งสองข้างเวลาร้อง → bilateral indirect inguinal hernia ซึ่งพบบ่อยใน preterm · laparoscopic repair เห็นและปิดได้ทั้งสองข้างในครั้งเดียว",
"เด็กชาย 4 ปีมี Ehlers–Danlos syndrome ผ่าตัดไส้เลื่อนพบ defect ผนังหลังกว้างอยู่ medial ต่อ IEV ร่วมกับถุง indirect → hernia ในโรค connective tissue มักเกิดซ้ำ ต้องซ่อมผนังร่วมด้วย"]
)

# ---------- 2 ----------
mk(Q, 2, [5, 7],
stem="A 2-month-old girl born at 31 weeks' gestation has a nontender bulge in the right groin extending into the right labium majus. Within it, a firm, mobile, ovoid 1-cm mass is palpable that cannot be reduced into the abdomen. She feeds well, and the overlying skin is normal. Through which route does this hernia sac most likely pass?",
opts=["Through Hesselbach's triangle, medial to the inferior epigastric vessels",
"Through the femoral canal, below the inguinal ligament and medial to the femoral vein",
"Through the deep inguinal ring, lateral to the inferior epigastric vessels",
"Through the obturator canal, alongside the obturator nerve and vessels",
"Through the linea semilunaris, lateral to the rectus sheath"],
interp="ทารกหญิงคลอดก่อนกำหนด ก้อนขาหนีบลง labium majus คลำได้ก้อนรูปไข่เคลื่อนได้ ดันกลับไม่ได้ = ovary อยู่ใน hernia sac → ถามเส้นทางของถุง ต้องใช้หลักว่าเด็กหญิงก็มี processus vaginalis (canal of Nuck) วิ่งตาม round ligament เหมือนเด็กชาย",
why="ในเพศหญิง gubernaculum กลายเป็น ovarian ligament + <b>round ligament</b> และมี peritoneum ยื่นตามลงไปใน labium majus เรียก <b>canal of Nuck</b> (= processus vaginalis ของผู้หญิง) ถ้าไม่ปิดจะเกิด <b>indirect inguinal hernia</b> ออกทาง <b>deep inguinal ring lateral ต่อ inferior epigastric vessels</b> ไปตาม inguinal canal คู่กับ round ligament ลงสู่ labium majus — เส้นทางเดียวกับเด็กชาย · ก้อนแข็งรูปไข่เคลื่อนได้ในถุง = <b>ovary ± fallopian tube</b> มักเป็น sliding hernia · ovary ที่ดันกลับไม่ได้เสี่ยง <b>torsion และขาดเลือด</b> จึงควรผ่าตัดเร็วภายในไม่กี่วัน ไม่ดันแรง และต้องดู gonad ในถุงทุกครั้ง เพราะเด็กหญิงที่มี inguinal hernia ~1–2% เป็น <b>complete androgen insensitivity syndrome (CAIS)</b> ก้อนในถุงอาจเป็น testis · สไลด์หน้า 5 <b>\"lateral to the inferior epigastric vessels\"</b> และหน้า 7 <b>\"Protrudes through deep inguinal ring, lateral to inferior epigastric vessels\"</b>",
wrong={
"A":"Hesselbach's triangle เป็นทางของ direct inguinal hernia จากผนังหลังอ่อนแอแบบ acquired — ไม่มีถุงที่วิ่งไปตามช่อง inguinal จึงไม่พา ovary ลง labium majus และในทารกแทบไม่พบ · จะถูกถ้าชายอายุ 70 ปีไอเรื้อรัง มีก้อนกลมโผล่เหนือหัวหน่าวตรงหน้าเมื่อยืน ผ่าตัดพบ defect อยู่ medial ต่อ IEV",
"B":"Femoral canal อยู่ใต้ inguinal ligament ด้าน medial ต่อ femoral vein — ก้อนจะอยู่ต้นขาด้านในใต้เส้นเอ็น ไม่ลง labium majus และในเด็กพบ &lt;1% · จะถูกถ้าหญิงอายุ 60 ปีมีก้อนแข็งเจ็บที่ต้นขาด้านในใต้ inguinal ligament ด้านข้างล่างของ pubic tubercle",
"D":"Obturator hernia ออกทาง obturator canal ลงต้นขาด้านใน มักคลำไม่ได้ เด่นในหญิงสูงอายุผอมมากที่มาด้วยลำไส้อุดตัน — ไม่ใช่ก้อนขาหนีบในทารก · จะถูกถ้าหญิงอายุ 85 ปีน้ำหนักน้อยมีลำไส้อุดตัน ร่วมกับปวดร้าวต้นขาด้านในเวลาหมุนสะโพกเข้า (Howship–Romberg sign)",
"E":"Linea semilunaris เป็นทางของ spigelian hernia ที่ผนังท้องด้านข้างขอบ rectus สูงกว่าขาหนีบ ก้อนไม่ลง labium majus · จะถูกถ้าหญิงอายุ 50 ปีมีก้อนเจ็บที่ผนังท้องล่างข้างขอบนอก rectus ต่ำกว่าระดับสะดือ CT เห็นถุงผ่าน spigelian fascia อยู่ใต้ external oblique aponeurosis"},
trap="คิดว่า 'ผู้หญิงไม่มี processus vaginalis' จึงเดา femoral หรือ direct — canal of Nuck คือ PPV ของผู้หญิง ถุงยังออก deep ring lateral ต่อ IEV · ก้อนลง labium majus ตาม round ligament = ผ่าน inguinal canal ส่วน femoral ก้อนอยู่ใต้ inguinal ligament",
summary=[
"เด็กหญิงก็เป็น <b>indirect</b> เหมือนเด็กชาย: canal of Nuck (PPV ผู้หญิง) → deep ring lateral ต่อ IEV → ตาม round ligament ลง labium majus",
"Gubernaculum ในเพศหญิง → ovarian ligament + round ligament",
"ก้อนรูปไข่เคลื่อนได้ในถุง = ovary ± tube (มัก sliding) · ดันกลับไม่ได้ → เสี่ยง torsion ผ่าตัดเร็วภายในไม่กี่วัน",
"เด็กหญิงมี inguinal hernia ~1–2% เป็น CAIS → ดู gonad ทุกครั้ง โดยเฉพาะเป็นสองข้างหรือคลำได้ gonad ในถุง",
"Preterm: hernia สูงถึง ~30% และเป็นสองข้างบ่อย",
"Direct = Hesselbach medial ต่อ IEV · femoral = ใต้ inguinal ligament medial ต่อ femoral vein · obturator = หญิงสูงอายุผอม ลำไส้อุดตัน"],
opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 5 และตารางหน้า 7 ระบุ indirect hernia ออก deep ring lateral ต่อ IEV โดยไม่แยกเพศ และหน้า 5 ให้ M:F 5–10:1 ซึ่งแปลว่าเด็กหญิงก็เป็นได้ · สไลด์ไม่ได้กล่าวถึง canal of Nuck, ovary ในถุง และ CAIS — ส่วนนี้ตาม Holcomb and Ashcraft 2020 (ผ่าตัด ovary ที่ดันกลับไม่ได้โดยเร็ว · ตรวจ gonad ในถุงทุกราย)",
mnemonic="<b>'Nuck = PV ของผู้หญิง' — หญิงก็ indirect ไปตาม round ligament</b>",
guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; Langman's Medical Embryology 14th ed. (2018) — Urogenital system; Sabiston Textbook of Surgery 21st ed. (2022) — Pediatric surgery",
variants=[
"เด็กหญิงรูปร่างภายนอกปกติ 3 ปี มี inguinal hernia สองข้าง ผ่าตัดพบ gonad ในถุงลักษณะคล้าย testis → สงสัย CAIS ส่ง karyotype และวางแผนเรื่อง gonad ร่วมกับทีม DSD",
"หญิงอายุ 25 ปีมีก้อนน้ำนุ่ม ส่องไฟผ่าน อยู่ใน labium majus ไม่ยุบเมื่อนอน → hydrocele of the canal of Nuck",
"ทารกหญิง 1 เดือนมีก้อน ovary ในถุงขาหนีบที่แดง บวม กดเจ็บ ร้องกวน → สงสัย ovarian torsion ใน hernia sac ต้องผ่าตัดฉุกเฉิน"]
)

# ---------- 3 ----------
mk(Q, 3, [5],
stem="A newborn boy's mother asks how often inguinal hernia affects boys versus girls. What is the approximate ratio?",
opts=["Equal in both sexes","About twice as common in boys","Five to ten times more common in boys","Four times more common in girls","One and a half times more common in boys"],
interp="แม่ของทารกชายแรกเกิดถามว่าไส้เลื่อนขาหนีบเกิดในเด็กชายบ่อยกว่าเด็กหญิงแค่ไหน → ถามตัวเลข epidemiology ของ pediatric inguinal hernia ต้องรู้อัตราส่วนชาย:หญิง และเหตุผลเชิงกลไกที่ processus vaginalis ในชายใหญ่และปิดช้ากว่า",
why="Inguinal hernia ในเด็กเกิดจาก <b>patent processus vaginalis</b> ซึ่งในเด็กชายเป็นช่อง peritoneum ที่ <b>testis ลากลงไปถึงถุงอัณฑะ</b> ช่องจึงยาว กว้าง และปิดช้า ส่วนเด็กหญิงมีเพียง canal of Nuck เล็ก ๆ ตาม round ligament ทำให้ <b>เพศชายพบมากกว่า ~5–10 เท่า (M:F 5–10:1)</b> และ <b>lifetime incidence ในเพศชาย ~5%</b> ตามสไลด์ · อุบัติการณ์ในเด็กครบกำหนด ~1–5% แต่ใน <b>preterm สูงถึง ~30%</b> (ยิ่งคลอดก่อนและน้ำหนักน้อยยิ่งสูง เพราะ PV ยังไม่ทันปิด) · ปัจจัยเสี่ยงอื่น: ประวัติครอบครัว, ภาวะเพิ่มน้ำในช่องท้อง (VP shunt, peritoneal dialysis), connective tissue disease, cystic fibrosis · สไลด์หน้า 5 <b>\"Epidemiology: overall lifetime incidence ~5% in males, Males : Females = 5-10 : 1\"</b> และลายมือไฟล์ 79 <b>\"เกิดใน ♂ มากๆ\"</b>",
wrong={
"A":"พบเท่ากันทั้งสองเพศหมายความว่าความเสี่ยงไม่ขึ้นกับเพศ ซึ่งไม่จริงสำหรับ inguinal hernia เพราะกลไก PPV ผูกกับการลงของ testis · จะถูกถ้าแม่ของทารกอายุ 2 เดือนที่มีก้อนนุ่มโป่งที่สะดือถามอัตราส่วนเพศของ umbilical hernia ซึ่งพบพอ ๆ กันในชายและหญิง",
"B":"ชายมากกว่าราว 2 เท่าต่ำกว่าความจริงของ inguinal hernia มาก · เป็นตัวเลขของโรคที่ชายเด่นเพียงเล็กน้อย · จะถูกถ้าแม่ของทารกที่ตรวจพบไตบวมน้ำข้างซ้ายจาก ureteropelvic junction obstruction ถามว่าโรคนี้พบในเด็กชายมากกว่าเด็กหญิงแค่ไหน (~2:1)",
"D":"หญิงมากกว่า 4 เท่ากลับทิศกับ inguinal hernia ที่ชายเด่นชัดเจน · เป็นตัวเลขของโรคที่หญิงเด่น · จะถูกถ้าแม่ของเด็กหญิง 3 ขวบที่ตรวจพบ choledochal cyst ถามว่าโรคนี้พบในเพศใดมากกว่า (หญิง:ชาย ~3–4:1)",
"E":"ชายมากกว่าราว 1.5 เท่า (3:2) ต่ำเกินไปสำหรับ inguinal hernia · เป็นตัวเลขของโรคที่ชายเด่นเล็กน้อย · จะถูกถ้าแม่ของทารกชาย 8 เดือนที่ร้องปวดท้องเป็นพัก ๆ ถ่ายมูกเลือด และ US เห็น target sign ถามอัตราส่วนเพศของ intussusception (ชาย:หญิง ~3:2)"},
trap="จำได้ว่า 'hernia ชายมากกว่า' แต่กะขนาดไม่ถูก เลือก 1.5–2 เท่าเพราะคิดว่าเด็กหญิงก็เป็นบ่อย — ให้คิดจากกลไก: ช่อง PV ในชายถูก testis ดึงลงไปถึงถุงอัณฑะ ใหญ่และปิดช้ากว่า canal of Nuck มาก จึงต่างกันหลายเท่า (5–10 เท่า) ไม่ใช่แค่เท่าตัว",
summary=[
"Pediatric inguinal hernia: <b>M:F = 5–10 : 1</b> · lifetime ~5% ในเพศชาย (ตามสไลด์)",
"เหตุที่ชายมากกว่า: processus vaginalis ถูก testis ดึงลงถึงถุงอัณฑะ ช่องยาว กว้าง ปิดช้า · หญิงมีเพียง canal of Nuck",
"อุบัติการณ์ ~1–5% ในเด็กครบกำหนด · preterm สูงถึง ~30% · ขวา 60% ซ้าย 30% สองข้าง 10%",
"ปัจจัยเสี่ยง: preterm/ น้ำหนักแรกเกิดน้อย · ประวัติครอบครัว · VP shunt, peritoneal dialysis, ascites · connective tissue disease · cystic fibrosis · UDT",
"เทียบอัตราส่วนเพศ: umbilical hernia ~1:1 · UPJ obstruction ชาย ~2:1 · intussusception ชาย ~3:2 · choledochal cyst หญิง ~3–4:1",
"ผู้ใหญ่ก็ชายเด่นเช่นกัน (lifetime risk ชาย ~27% หญิง ~3%) — อย่าสับสนกับตัวเลข ~5% ของสไลด์"],
opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 5 ให้ Males : Females = 5-10 : 1 ตรงตัว และลายมือไฟล์ 79 วงตัวเลขนี้พร้อมเขียน 'เกิดใน ♂ มากๆ' · ตำรา (Holcomb and Ashcraft 2020) ให้ช่วงใกล้เคียงกัน (ราว 4–10:1 ขึ้นกับประชากรที่ศึกษา) · 'lifetime ~5% in males' บนสไลด์ต่างจากข้อมูลผู้ใหญ่ที่ lifetime risk ชายราว 27% (รวมไส้เลื่อนตอนโต) — บริบทเด็กให้ยึด ~5% ตามสไลด์",
mnemonic="<b>'ชาย 5–10 เท่า เพราะไข่ลากช่องลงไปถึงถุง'</b>",
guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; Sabiston Textbook of Surgery 21st ed. (2022) — Pediatric surgery",
variants=[
"ทารกชายคลอด 27 สัปดาห์ น้ำหนัก 900 กรัม ใกล้กลับบ้าน → กลุ่มเสี่ยง inguinal hernia สูงสุด (ถึง ~30%) ให้ตรวจขาหนีบทั้งสองข้างก่อน discharge และสอนพ่อแม่สังเกตก้อนเวลาร้อง",
"เด็กชาย 5 ปีที่ใส่ VP shunt มีก้อนขาหนีบโผล่ใหม่ → shunt เพิ่มน้ำในช่องท้องจนเปิด PPV ที่เดิมแฝงอยู่ เกิด hernia หรือ communicating hydrocele",
"เด็กชาย 2 ปีมี cystic fibrosis และก้อนขาหนีบ → CF เพิ่มความเสี่ยง inguinal hernia และอาจพบ absent vas deferens ระหว่างผ่าตัด"]
)

save(Q, OUT)

# ---------- 4 ----------
mk(Q, 4, [5, 6],
stem="A 3-month-old boy born at term has a right groin swelling that enlarges when he cries and disappears during sleep. Both testes are in the scrotum, and the right spermatic cord feels thickened. Which mechanism underlies this condition?",
opts=["Weakness of the transversalis fascia in Hesselbach's triangle","Defective collagen synthesis in the abdominal wall","Widened femoral ring beneath the inguinal ligament","Failure of the processus vaginalis to obliterate","Disruption of the conjoint tendon from straining"],
interp="ทารกชาย 3 เดือนครบกำหนด ก้อนขาหนีบโตตอนร้อง ยุบตอนหลับ cord ข้างนั้นหนา testis อยู่ในถุง = indirect inguinal hernia → ถามกลไกพื้นฐานของโรค ต้องแยกกลไก congenital ของเด็ก (PV ไม่ปิด) ออกจากกลไก acquired ของผู้ใหญ่ (ผนังอ่อนแอ)",
why="Processus vaginalis (PV) เป็น<b>ถุง peritoneum ที่ยื่นตาม testis</b> ผ่าน inguinal canal ลงถุงอัณฑะ (ราวเดือนที่ 3 เริ่มเกิด และ testis ผ่าน canal ราวเดือนที่ 7) · ปกติหลัง testis ลงถุง <b>ส่วนต้นของ PV จะตีบปิด</b> เหลือส่วนปลายเป็น tunica vaginalis · ถ้า<b>ไม่ปิด (patent processus vaginalis, PPV)</b> ช่องท้องจะต่อถึงขาหนีบ เมื่อร้องหรือเบ่งความดันในท้องสูง ลำไส้/ omentum ลงมาในถุง = indirect inguinal hernia ส่วน<b>ผนังหลังของ inguinal canal ปกติ</b> · แรกเกิด PV ยังเปิดได้ราว 80% แล้วค่อย ๆ ปิดในขวบปีแรก ๆ และผู้ใหญ่ ~15–30% ยังมี PPV โดยไม่มีอาการ → <b>PPV จำเป็นแต่ไม่พอ</b> ต้องมีอวัยวะลงมาด้วย · ขนาดและระดับที่เปิดกำหนดภาพทางคลินิก: กว้าง = hernia · แคบให้ผ่านแต่น้ำ = communicating hydrocele · การรักษาจึงเป็น <b>herniotomy (high ligation ที่ deep ring)</b> ไม่ต้องเสริมผนัง · สไลด์หน้า 5 <b>\"Pathophysiology: Patent Processus Vaginalis\"</b> และสไลด์หน้า 6 ลายมือไฟล์ 78 <b>\"ค่อย, descend ลงมา (เอา peritoneum ลงมาด้วย)\"</b>",
wrong={
"A":"ผนังหลัง (transversalis fascia) ใน Hesselbach's triangle อ่อนแอเป็นกลไกของ direct hernia แบบ acquired ที่สะสมหลายสิบปี — ทารก 3 เดือนผนังหลังปกติ ก้อนลงตาม cord · จะถูกถ้าชายอายุ 68 ปีทำงานยกของหนัก มีก้อนกลมโผล่ตรงหน้าเหนือหัวหน่าวเมื่อยืน ยุบเมื่อนอน ผ่าตัดพบผนังหลังโป่งทั้งแผ่น medial ต่อ IEV",
"B":"Collagen ผิดปกติเป็นปัจจัยเสริมให้ไส้เลื่อนเกิดง่ายและเกิดซ้ำ (เช่น Marfan, Ehlers–Danlos, cutis laxa) ไม่ใช่กลไกหลักของ hernia ในทารกทั่วไป · จะถูกถ้าเด็กชาย 7 ปีที่มี Marfan syndrome รูปร่างสูง แขนขายาว lens เคลื่อน มีไส้เลื่อนขาหนีบสองข้างเกิดซ้ำหลังผ่าตัดมาแล้วหลายครั้ง",
"C":"Femoral ring กว้างเป็นกลไกของ femoral hernia ก้อนจะอยู่ใต้ inguinal ligament ด้าน medial ต่อ femoral vein ไม่ลงตาม spermatic cord และในทารกพบน้อยมาก · จะถูกถ้าหญิงอายุ 55 ปีที่ตั้งครรภ์มาหลายครั้ง มีก้อนเล็กแข็งใต้ inguinal ligament ที่ต้นขาด้านใน",
"E":"Conjoint tendon ฉีกจากการเบ่งหรือบิดตัวซ้ำ ๆ เป็นกลไกหนึ่งของ athletic pubalgia (sportsman's groin) ในผู้ใหญ่นักกีฬา ซึ่งมักไม่มีก้อนคลำได้ · จะถูกถ้านักฟุตบอลชายอายุ 22 ปีปวดขาหนีบเรื้อรังเวลาเตะบอลหรือไอ ตรวจไม่พบก้อน MRI เห็นรอยฉีกบริเวณ conjoint tendon ที่เกาะ pubis"},
trap="ช้อย A ฟังเป็น 'กลไกไส้เลื่อน' ที่จำจากผู้ใหญ่ — ตัวแยกคืออายุทารก + ก้อนลงตาม cord + cord หนา → congenital PPV · ผนังอ่อนแอเป็นเรื่อง acquired ที่ใช้เวลาหลายสิบปี ส่วน collagen ผิดปกติเป็นแค่ปัจจัยเสริมในโรคเฉพาะ",
summary=[
"กลไก pediatric inguinal hernia = <b>patent processus vaginalis (congenital)</b> — ผนังหลังปกติ",
"PV = peritoneum ที่ยื่นตาม testis · หลัง testis ลงถุง ส่วนต้นปิด ส่วนปลายเหลือเป็น tunica vaginalis",
"แรกเกิด PV ยังเปิด ~80% ค่อย ๆ ปิดในขวบปีแรก ๆ · ผู้ใหญ่ ~15–30% ยังเปิดโดยไม่มีอาการ → PPV จำเป็นแต่ไม่พอ",
"ขนาดรูกำหนดภาพ: กว้าง = hernia · แคบ = communicating hydrocele",
"รักษา: herniotomy ผูกตัดถุงที่ deep ring (high ligation) ไม่ต้องเสริมผนัง",
"ผู้ใหญ่: transversalis fascia อ่อน (direct) · femoral ring กว้าง (femoral) · conjoint tendon ฉีก (athletic pubalgia) · collagen ผิดปกติเป็นปัจจัยเสริม"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 5 ระบุ Pathophysiology: Patent Processus Vaginalis ตรงตัว และสไลด์หน้า 6 แสดง vaginal process เกิดตามการลงของ testis โดยลายมือไฟล์ 78 'เอา peritoneum ลงมาด้วย' และไฟล์ 79 'peritoneum ที่งอกมา' อธิบายที่มาของถุง · ตรงกับ Holcomb and Ashcraft 2020 · ข้อเสริม: PPV เป็นเงื่อนไขจำเป็นแต่ไม่เพียงพอ จึงไม่มีบทบาทของการผ่าตัดปิด PPV ที่ไม่มีอาการ",
mnemonic="<b>'เด็ก = ประตูไม่ปิด (PPV) · ผู้ใหญ่ = กำแพงผุ (fascia)'</b>",
guide="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; Langman's Medical Embryology 14th ed. (2018) — Urogenital system; Sabiston Textbook of Surgery 21st ed. (2022) — Hernias",
variants=[
"เด็กชาย 3 ปีมีก้อนน้ำรูปไข่เหนือ testis ตามแนว cord ไม่ยุบ ดึง testis ลงแล้วก้อนเคลื่อนตาม → hydrocele of the spermatic cord (PV ปิดสองปลาย เหลือช่องกลาง)",
"ผ่าตัด herniotomy ทารกชาย พบผนังหลัง inguinal canal แข็งแรงดี → ผูกตัดถุงที่ deep ring พอ ไม่ต้องทำ mesh หรือ Bassini repair",
"ทารกชาย 2 เดือนที่เริ่มทำ peritoneal dialysis แล้วถุงอัณฑะบวมขึ้นทันที → น้ำยาลงตาม PPV ที่เปิดอยู่ ต้องปิด PV ก่อนทำ PD ต่อ"]
)

# ---------- 5 ----------
mk(Q, 5, [6],
stem="A 6-month-old boy has a right inguinal hernia. Which embryologic structure guides the testis into the scrotum?",
opts=["Processus vaginalis","Tunica albuginea","Gubernaculum","Mesonephric duct","Cremaster muscle"],
interp="เด็กชาย 6 เดือนมี inguinal hernia → โจทย์ถาม embryology ของการลงของ testis ว่าโครงสร้างใดเป็นตัวนำ testis ลงถุง ต้องแยก 'ตัวนำ' (gubernaculum) ออกจาก 'ถุง peritoneum ที่ยื่นตาม' (processus vaginalis) ซึ่งเป็นตัวการของ hernia",
why="Testis เริ่มเจริญที่ <b>retroperitoneum</b> ระดับ upper lumbar แล้วลงสองระยะ: <b>transabdominal phase (~8–15 สัปดาห์)</b> — <b>gubernaculum</b> ซึ่งเป็นแถบ mesenchyme จากขั้วล่าง testis ไปยังบริเวณขาหนีบ <b>บวมโต (swelling reaction) ภายใต้ INSL3</b> จาก Leydig cells ยึด testis ไว้ใกล้ deep ring ขณะที่ cranial suspensory ligament ถดถอยด้วย androgen · <b>inguinoscrotal phase (~25–35 สัปดาห์)</b> — gubernaculum <b>เคลื่อนผ่าน inguinal canal ลงถุงอัณฑะภายใต้ androgen</b> และ CGRP จาก genitofemoral nerve โดยมี processus vaginalis ยื่นตามไปด้วย · ลงเสร็จแล้ว gubernaculum เหลือเป็น scrotal ligament · ความผิดปกติของกระบวนการนี้ (hormones, genetic = multifactorial) → undescended testis · ในเพศหญิง gubernaculum กลายเป็น ovarian ligament + round ligament · สไลด์หน้า 6 ลายมือไฟล์ 79 ลากลูกศรจากป้าย Gubernaculum เขียน <b>\"ตัวดึง testis\"</b>",
wrong={
"A":"Processus vaginalis เป็นถุง peritoneum ที่ยื่นตาม testis ลงไป เป็นทางผ่าน ไม่ใช่ตัวนำ — ถ้าไม่ปิดจะเกิด hernia หรือ hydrocele · ไม่มีสถานการณ์ใดที่ processus vaginalis เป็นตัวนำ testis ลงถุง เพราะมันเป็นเพียงเยื่อบุช่องท้องที่ถูกพาลงตามหลังการ migrate ของ gubernaculum",
"B":"Tunica albuginea เป็นแคปซูลพังผืดหนาที่หุ้มเนื้อ testis เอง เจริญจาก mesenchyme ของ gonad ไม่ได้ยึดกับขาหนีบ · ไม่มีสถานการณ์ใดที่ tunica albuginea เป็นตัวนำ testis ลงถุง เพราะเป็นส่วนหนึ่งของ testis ที่เคลื่อนลงไปพร้อมกัน ไม่ได้เป็นโครงสร้างยึดภายนอก",
"D":"Mesonephric (Wolffian) duct ภายใต้ testosterone กลายเป็น epididymis, vas deferens และ seminal vesicle — ถูกพาลงไปกับ testis แต่ไม่ได้นำทาง · ไม่มีสถานการณ์ใดที่ mesonephric duct เป็นตัวนำ testis ลงถุง เพราะเป็นท่อนำอสุจิที่วิ่งตามหลัง testis ผ่าน deep ring",
"E":"Cremaster muscle มาจาก internal oblique ห่อ spermatic cord หดตัวแล้ว<b>ดึง testis ขึ้น</b> (cremasteric reflex) เป็นสาเหตุของ retractile testis · ไม่มีสถานการณ์ใดที่ cremaster เป็นตัวนำ testis ลงถุง เพราะทิศทางการดึงของมันคือขึ้นสู่ขาหนีบ ตรงข้ามกับการลง"},
trap="สับสน processus vaginalis กับ gubernaculum เพราะทั้งคู่ลงไปถุงอัณฑะพร้อม testis และอยู่ในหัวข้อ hernia — PV คือ 'ถุง' peritoneum ที่ยื่นตาม (ไม่ปิด → hernia) ส่วน gubernaculum คือ 'เชือกนำ' ที่บวมและพา testis ลง (ผิดปกติ → UDT)",
summary=[
"<b>Gubernaculum = ตัวนำ testis ลงถุงอัณฑะ</b> · processus vaginalis = peritoneum ที่ยื่นตาม",
"Testis เริ่มที่ retroperitoneum ระดับ upper lumbar",
"Transabdominal phase ~8–15 wk: INSL3 → gubernaculum swelling ยึด testis ไว้ที่ deep ring · androgen ให้ cranial suspensory ligament ถดถอย",
"Inguinoscrotal phase ~25–35 wk: androgen + CGRP (genitofemoral nerve) → gubernaculum migrate ลงถุง",
"ผิดปกติ (hormones, genetic = multifactorial) → UDT · PV ไม่ปิด → hernia/ hydrocele",
"อนุพันธ์: gubernaculum → scrotal ligament (ชาย) · ovarian + round ligament (หญิง) · mesonephric duct → epididymis, vas · cremaster ← internal oblique"],
opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ภาพสไลด์หน้า 6 (ภาพเดียวกับ Langman) แสดง gubernaculum ยึดขั้วล่าง testis ลงขาหนีบทุกระยะ และลายมือไฟล์ 79 กำกับ 'ตัวดึง testis' ตรงกับตำรา embryology · ข้อละเอียด: กลไกจริงไม่ใช่การหดดึงแบบกล้ามเนื้อ แต่เป็น swelling แล้ว migrate ของ gubernaculum ที่พา testis ลงมา คำว่า 'ดึง' ในลายมือจึงเป็นการจำแบบง่ายที่ใช้ตอบได้",
mnemonic="<b>'Guber = Guide (เชือกนำ) · Processus = Pocket (ถุงตาม)'</b>",
guide="Langman's Medical Embryology 14th ed. (2018) — Urogenital system; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Undescended testes; Campbell-Walsh-Wein Urology 13th ed. (2025) — Disorders of the testis",
variants=[
"ทารกชายแรกเกิดมี testis ขวาคลำได้ที่ฝีเย็บ ถุงอัณฑะขวาว่าง → perineal ectopic testis (gubernaculum นำไปผิดทาง) ไม่ลงเอง ต้องผ่าตัดย้ายลงถุง",
"ทารกชายที่มี congenital hypopituitarism มี micropenis ร่วมกับ UDT สองข้าง → androgen ไม่พอสำหรับ inguinoscrotal phase",
"ผ่าตัด orchidopexy เด็กชาย 1 ปี ต้องตัดแถบ gubernacular attachment ที่ยึดขั้วล่าง testis ก่อน จึงจะเลาะ cord และเคลื่อน testis ลงถุงได้"]
)

# ---------- 6 ----------
mk(Q, 6, [6, 19],
stem="A 4-year-old boy undergoes right herniotomy. His parents ask why the left side never developed a hernia. The surgeon explains that the testis passes through the inguinal canal around the seventh month of gestation and reaches the scrotum before birth, after which the proximal processus vaginalis normally obliterates. What does the persisting distal portion normally become?",
opts=["Tunica albuginea","Internal spermatic fascia","Tunica vaginalis","Dartos fascia","Cremasteric fascia"],
interp="เด็กชายทำ herniotomy ข้างขวา โจทย์อธิบายการลงของ testis และการปิดของ processus vaginalis ส่วนต้นในคนปกติ → ถามว่าส่วนปลายของ PV ที่เหลืออยู่กลายเป็นอะไร ต้องรู้ embryology ว่า PV เป็น peritoneum และชั้นห่อหุ้ม testis แต่ละชั้นมาจากไหน",
why="Processus vaginalis เป็น<b>ถุง peritoneum ที่ยื่นตาม testis</b> ผ่าน inguinal canal ลงถุงอัณฑะ testis ผ่าน canal ราว<b>เดือนที่ 7</b> และถึงถุงก่อนคลอด หลังจากนั้น <b>ส่วนต้น (จาก deep ring ถึงเหนือ testis) ตีบปิดเป็นแถบพังผืด</b> ส่วน<b>ส่วนปลายที่ห่อ testis คงอยู่เป็น tunica vaginalis</b> มีสองชั้น (parietal + visceral) และช่องว่างศักย์ระหว่างกันซึ่งเป็นที่สะสมน้ำของ hydrocele · ชั้นห่อ testis จากนอกเข้าใน: skin → <b>dartos</b> (superficial fascia) → <b>external spermatic fascia</b> (external oblique) → <b>cremaster</b> (internal oblique) → <b>internal spermatic fascia</b> (transversalis fascia) → <b>tunica vaginalis</b> (peritoneum) → tunica albuginea (แคปซูลของ testis เอง) · ถ้าส่วนต้นไม่ปิด → inguinal hernia หรือ communicating hydrocele · ภาพเดียวกันใช้ซ้ำในสไลด์หน้า 19 เรื่อง undescended testis · สไลด์หน้า 6 ภาพ <b>\"D. Shortly after birth\"</b> ป้าย <b>\"Tunica vaginalis\"</b> และลายมือไฟล์ 79 <b>\"(คนปกติ)\"</b>",
wrong={
"A":"Tunica albuginea เป็นแคปซูลพังผืดหนาของ testis เอง เจริญจาก mesenchyme ของ gonad ตั้งแต่ก่อน testis ลง อยู่ลึกกว่า tunica vaginalis ชั้น visceral · ไม่มีสถานการณ์ใดที่ processus vaginalis กลายเป็น tunica albuginea เพราะ PV เป็นเยื่อบุช่องท้อง ส่วน albuginea เป็นเนื้อพังผืดของอวัยวะ",
"B":"Internal spermatic fascia มาจาก <b>transversalis fascia</b> ที่ถูก cord ดันออกตรง deep ring ห่ออยู่นอก PV อีกชั้น — เป็นชั้นที่ต้องเปิดเพื่อหาถุง hernia · ไม่มีสถานการณ์ใดที่ PV กลายเป็น internal spermatic fascia เพราะ PV เป็น peritoneum ซึ่งเป็นคนละชั้นกับ fascia ของผนังท้อง",
"D":"Dartos fascia เป็น superficial fascia ต่อจาก Scarpa/ Colles fascia มีกล้ามเนื้อเรียบใต้ผิวถุงอัณฑะ ทำให้ผิวถุงย่น — เป็นช่องที่ใช้ทำ subdartos pouch ใน orchidopexy · ไม่มีสถานการณ์ใดที่ PV กลายเป็น dartos เพราะ dartos เป็นชั้นตื้นสุดใต้ผิวหนัง ไม่เกี่ยวกับ peritoneum",
"E":"Cremasteric fascia และกล้ามเนื้อ cremaster มาจาก <b>internal oblique</b> (และ transversus) ห่อ cord ชั้นกลาง ทำหน้าที่ดึง testis ขึ้น · ไม่มีสถานการณ์ใดที่ PV กลายเป็น cremasteric fascia เพราะ cremaster เป็นอนุพันธ์ของกล้ามเนื้อผนังท้อง ไม่ใช่ peritoneum"},
trap="เห็นคำ 'tunica' สองตัวแล้วสลับกัน หรือคิดว่า PV ส่วนปลายหายไปหมด — จำว่า PV เป็น peritoneum: ชั้นเดียวรอบ testis ที่มาจาก peritoneum คือ tunica vaginalis (มีช่องให้เกิด hydrocele) · tunica albuginea เป็นแคปซูลของ testis เอง",
summary=[
"<b>PV ส่วนปลาย → tunica vaginalis</b> (parietal + visceral) · ส่วนต้นตีบปิดเป็นแถบพังผืด",
"Timeline: PV เกิด ~เดือนที่ 3 · testis ผ่าน inguinal canal ~เดือนที่ 7 · ถึงถุงอัณฑะก่อนคลอด",
"ชั้นห่อ testis ↔ ผนังท้อง: dartos (superficial fascia) · external spermatic (external oblique) · cremaster (internal oblique) · internal spermatic (transversalis fascia) · tunica vaginalis (peritoneum)",
"Tunica albuginea = แคปซูลของ testis ไม่ได้มาจาก PV",
"ส่วนต้นไม่ปิด → hernia/ communicating hydrocele · น้ำใน tunica vaginalis ที่ส่วนต้นปิดแล้ว → noncommunicating hydrocele",
"สไลด์หน้า 6 และ 19 ภาพเดียวกัน: A เดือนที่ 2 · B กลางเดือนที่ 3 · C เดือนที่ 7 (vaginal process) · D หลังคลอด (tunica vaginalis)"],
opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 6 ภาพ D ป้าย Tunica vaginalis และลายมือไฟล์ 79 เขียน '(คนปกติ)' กับ 'peritoneum หุ้มไข่' ภาพเดียวกันซ้ำในสไลด์หน้า 19 ตรงกับ Langman 2018 · ข้อละเอียด: ภาพ C 'In the 7th month' คือช่วงที่ testis ผ่าน inguinal canal ส่วนการถึงก้นถุงเสร็จราว 33–35 สัปดาห์ ไม่ควรจำว่าเดือนที่ 7 อยู่ในถุงแล้วทุกราย — ทารกคลอดก่อนกำหนดจึงพบ UDT บ่อย",
mnemonic="<b>'Vaginalis มาจาก Vaginal process' — ชื่อเดียวกัน ชั้นเดียวกัน (peritoneum)</b>",
guide="Langman's Medical Embryology 14th ed. (2018) — Urogenital system; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles",
variants=[
"ทารกชาย 3 เดือน ถุงอัณฑะขวาบวมน้ำ ส่องไฟผ่าน ขนาดคงที่ตลอดวัน คลำ cord เหนือก้อนได้ปกติ → noncommunicating hydrocele ส่วนใหญ่ยุบเองภายใน 1–2 ปี",
"เด็กชาย 14 ปีปวดอัณฑะเฉียบพลัน testis วางแนวขวาง cremasteric reflex หาย → intravaginal torsion จาก bell-clapper deformity (tunica vaginalis ยึดสูง) ผ่าตัดด่วนและ fix อีกข้างด้วย",
"ระหว่าง herniotomy ศัลยแพทย์เปิด external spermatic fascia แยก cremaster แล้วพบถุง hernia อยู่ anteromedial ต่อ vas และ vessels ภายใน internal spermatic fascia"]
)
save(Q, OUT)

# ---------- 7 ----------
mk(Q, 7, [7],
stem="At surgery, a 3-year-old boy's hernia sac exits the deep ring. Where is it relative to the inferior epigastric vessels?",
opts=["Lateral to the vessels","Medial to the vessels","Straddling both sides of the vessels","Directly anterior to the vessels","Inferior to the inguinal ligament"],
interp="เด็กชาย 3 ปี ผ่าตัดพบถุง hernia ออกทาง deep inguinal ring = indirect inguinal hernia → ถามความสัมพันธ์เชิงกายวิภาคกับ inferior epigastric vessels (IEV) ต้องรู้ว่า IEV เป็นเส้นแบ่ง indirect (deep ring) กับ direct (Hesselbach's triangle)",
why="<b>Inferior epigastric vessels</b> แตกจาก external iliac เหนือ inguinal ligament แล้ววิ่งขึ้นไปทาง medial เข้า rectus sheath จึงเป็น<b>เส้นแบ่งของผนังหลัง inguinal canal</b>: <b>deep inguinal ring</b> = รูใน transversalis fascia เหนือจุดกึ่งกลาง inguinal ligament ราว 1–2 cm อยู่<b>ด้าน lateral ต่อ IEV</b> → ถุง indirect ที่มาจาก patent processus vaginalis ออกตรงนี้ · <b>Hesselbach's triangle</b> (lateral = IEV · medial = ขอบนอก rectus · inferior = inguinal ligament) อยู่<b>ด้าน medial</b> = ทาง direct hernia · femoral hernia ออกใต้ inguinal ligament · สไลด์หน้า 7 ตาราง indirect <b>\"Protrudes through deep inguinal ring, lateral to inferior epigastric vessels\"</b> เทียบกับ direct <b>\"Protrudes through Hesselbach's triangle, medial to inferior epigastric vessels\"</b>",
wrong={
"B":"Medial ต่อ IEV คือตำแหน่งของ direct hernia ที่ดันผ่าน Hesselbach's triangle จากผนังหลังอ่อนแอ ไม่ได้ออกทาง deep ring · จะถูกถ้าชายอายุ 65 ปีส่องกล้องซ่อมไส้เลื่อนแบบ TEP แล้วพบ defect ที่ผนังหลังเหนือ inguinal ligament อยู่ด้านในของ lateral umbilical fold ส่วน deep ring ปิดสนิท",
"C":"คร่อมสองฝั่งของ IEV คือ pantaloon (saddlebag) hernia ที่มีถุง indirect และ direct พร้อมกันในข้างเดียว พบในผู้ใหญ่ ไม่ใช่ถุงเดี่ยวที่ออก deep ring ของเด็ก · จะถูกถ้าชายอายุ 55 ปีผ่าตัดเปิดแล้วพบถุงสองถุงข้างเดียวกันเชื่อมกันเป็นรูปกางเกง โดยมี IEV พาดอยู่ตรงกลาง",
"D":"ด้านหน้าตรงกับหลอดเลือดพอดีไม่ใช่ทางออกของ hernia ใด ๆ เพราะ IEV วางอยู่ใน extraperitoneal tissue หน้า peritoneum ถุงที่ดันออกจากช่องท้องต้องเบี่ยงออกด้าน lateral หรือ medial ของหลอดเลือด · ไม่มีสถานการณ์ใดที่ถุงไส้เลื่อนขาหนีบโผล่ตรงหน้า IEV พอดี เพราะหลอดเลือดเป็นแนวแบ่งที่ถุงต้องอ้อมไม่ฝั่งใดก็ฝั่งหนึ่ง",
"E":"ใต้ inguinal ligament คือทางของ femoral hernia ผ่าน femoral canal ด้าน medial ต่อ femoral vein ไม่ได้ออกทาง deep ring · จะถูกถ้าหญิงอายุ 60 ปีส่องกล้องแล้วพบ defect อยู่ใต้ iliopubic tract ด้าน medial ต่อ external iliac vein มีไขมันยื่นลงไปในรู"},
trap="จำทิศสลับกัน หรือมองภาพจากกล้อง laparoscope แล้วงงซ้ายขวา — ให้ยึดว่า IEV เป็นเส้นแบ่ง: ฝั่งไกลเส้นกลางตัว (lateral) คือ deep ring = indirect · ฝั่งใกล้ rectus (medial) คือ Hesselbach = direct · ช้อย 'anterior' ฟังดูเป็นไปได้แต่ไม่มีทางออกจริงตรงนั้น",
summary=[
"<b>Indirect = deep ring = lateral ต่อ IEV</b> · direct = Hesselbach = medial ต่อ IEV · femoral = ใต้ inguinal ligament",
"Hesselbach's triangle: lateral = IEV · medial = ขอบนอก rectus · inferior = inguinal ligament",
"Deep ring = รูใน transversalis fascia เหนือจุดกึ่งกลาง inguinal ligament ~1–2 cm",
"ถุง indirect ในเด็กอยู่ anteromedial ต่อ vas และ testicular vessels ภายใน internal spermatic fascia → เลาะแยกแล้วผูกที่ deep ring (high ligation)",
"Laparoscopy: lateral umbilical fold (IEV) เป็นหลัก · ring เปิดด้าน lateral = indirect",
"Pantaloon = ถุง indirect + direct คร่อม IEV (ผู้ใหญ่)"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตารางและแผนภาพสไลด์หน้า 7 ระบุ indirect ออก deep inguinal ring lateral ต่อ IEV และ direct ผ่าน Hesselbach's triangle medial ต่อ IEV ลายมือทั้งไฟล์ 78 และ 79 ไฮไลต์ทั้งสองแถว · ตรงกับ Sabiston 2022 และ Holcomb and Ashcraft 2020 · ข้อเสริม: การแยก indirect กับ direct ด้วยการตรวจร่างกายแม่นยำต่ำ การยืนยันจริงคือดูความสัมพันธ์กับ IEV ระหว่างผ่าตัด",
mnemonic="<b>'MDs don't LIe' — Medial = Direct · Lateral = Indirect</b>",
guide="Sabiston Textbook of Surgery 21st ed. (2022) — Hernias; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles",
variants=[
"ผ่าตัดเปิดเด็กชาย 2 ปี เลาะถุงขึ้นไปจนเห็น IEV อยู่ด้าน medial ของคอถุงพอดี → ถึงระดับ deep ring แล้ว ผูกตัดถุงตรงนี้ = high ligation",
"ชายอายุ 70 ปีส่องกล้องพบทั้ง deep ring ที่เปิดและ defect ใน Hesselbach's triangle ข้างเดียวกัน → pantaloon hernia ซ่อมทั้งสองจุดด้วย mesh แผ่นเดียว",
"เด็กชาย 1 ปีส่องกล้องซ่อม hernia ขวา เห็น internal ring ซ้ายด้าน lateral ต่อ IEV เปิดอยู่โดยยังไม่มีก้อน → contralateral PPV พิจารณาปิดในครั้งเดียว"]
)

# ---------- 8 ----------
mk(Q, 8, [7],
stem="A 6-year-old boy who underwent right open herniotomy at age 1 now has a recurrent right groin bulge. At re-exploration, the previous high ligation of the sac is intact, and a broad-necked bulge protrudes through the posterior wall of the inguinal canal medial to the inferior epigastric vessels. Which statement about this type of hernia is NOT correct?",
opts=["It protrudes through Hesselbach's triangle","It lies medial to the inferior epigastric vessels","It results from an acquired weakness of the posterior wall","It commonly descends into the scrotum","Its broad neck makes incarceration uncommon"],
interp="เด็กชายเคยทำ herniotomy มีก้อนซ้ำ ผ่าตัดพบถุงเดิมผูกดี แต่ก้อนคอกว้างโผล่ผนังหลัง medial ต่อ IEV = direct inguinal hernia → ถามข้อความที่ผิดเกี่ยวกับ direct hernia (EXCEPT) ต้องแยกคุณสมบัติ direct ออกจาก indirect โดยเฉพาะการลงถุงอัณฑะ",
why="Direct hernia ดัน<b>ผนังหลัง (transversalis fascia) ใน Hesselbach's triangle</b> ออกมาตรง ๆ <b>medial ต่อ IEV</b> ถุงไม่ได้อยู่ใน processus vaginalis และไม่ได้วิ่งในชั้น internal spermatic fascia ร่วมกับ cord จึง<b>ไม่ลงถุงอัณฑะ</b> (อย่างมากโผล่ถึง superficial ring ก้อนใหญ่มากจึงลงได้น้อยมาก) ต่างจาก indirect ที่ PPV ต่อเนื่องกับ tunica vaginalis จึงลงถุงได้ · direct เป็น <b>acquired defect</b> ในเด็กพบ &lt;1% สาเหตุหลักคือ<b>ผนังหลังบาดเจ็บจากการผ่าตัดขาหนีบครั้งก่อน</b> รองลงมาคือ connective tissue disease (Ehlers–Danlos, Marfan) และความดันท้องสูงเรื้อรัง · คอกว้างจึง incarceration น้อย · การรักษาต้อง<b>ซ่อมผนังหลัง</b> (เช่น McVay หรือ laparoscopic repair) herniotomy อย่างเดียวไม่พอ · recurrence หลัง herniotomy ในเด็ก (~1%) ส่วนใหญ่ยังเป็น indirect จากถุงผูกไม่สูงพอหรือหลุด · สไลด์หน้า 7 ตาราง direct <b>\"Cannot descend into scrotum\"</b> ต่างจาก indirect <b>\"Can descend into scrotum\"</b> ที่ลายมือไฟล์ 79 อธิบายว่า <b>\"(∵ มันเชื่อมกัน)\"</b>",
wrong={
"A":"ข้อความถูก: direct hernia ดันผ่าน Hesselbach's triangle (IEV ด้าน lateral · ขอบนอก rectus ด้าน medial · inguinal ligament ด้านล่าง) ซึ่งผนังหลังมีเพียง transversalis fascia จึงเป็นจุดอ่อนที่สุดของ inguinal floor ตรงกับที่ผ่าตัดพบในผู้ป่วยในโจทย์",
"B":"ข้อความถูก: IEV เป็นเส้นแบ่ง direct (medial) กับ indirect (lateral) และเป็นหลักที่ใช้ยืนยันชนิดไส้เลื่อนระหว่างผ่าตัดทั้งแบบเปิดและส่องกล้อง เพราะการตรวจร่างกายแยกสองชนิดนี้ได้ไม่แม่น",
"C":"ข้อความถูก: direct hernia เป็น acquired defect ของผนังหลังเสมอ แม้ในเด็ก — ผู้ป่วยในโจทย์เกิดจาก inguinal floor บาดเจ็บจากการผ่าตัดครั้งก่อน อีกสาเหตุคือ connective tissue disease หรือความดันท้องสูงเรื้อรัง ไม่ได้เกิดจาก PPV",
"E":"ข้อความถูก: direct hernia มีคอกว้างจากผนังหลังที่โป่งทั้งแผ่น ลำไส้เข้าออกง่าย incarceration และ strangulation จึงพบน้อย ต่างจาก indirect ในทารกที่คอแคบตรง deep ring และเสี่ยง incarceration สูงสุดในขวบปีแรก"},
trap="คำว่า 'เด็ก' + 'เคยผ่าตัด hernia' ล่อให้คิดว่าเป็น indirect เกิดซ้ำ และล่อให้เลือก C เพราะคิดว่าเด็กไม่น่ามี acquired defect — แต่ผ่าตัดเห็นชัดว่าถุงเดิมผูกดี ก้อนโผล่ medial ต่อ IEV = direct จากผนังหลังบาดเจ็บ (acquired จริง) · ข้อผิดคือ 'ลงถุงอัณฑะบ่อย' ซึ่งเป็นคุณสมบัติของ indirect",
summary=[
"<b>Direct ลงถุงอัณฑะไม่ได้</b> (ไม่อยู่ใน PV และ cord) · indirect ลงได้เพราะ PPV ต่อกับ tunica vaginalis",
"Direct: Hesselbach · medial ต่อ IEV · acquired defect ผนังหลัง · คอกว้าง incarceration น้อย",
"Direct ในเด็ก &lt;1%: หลังผ่าตัดขาหนีบ (floor บาดเจ็บ) · Ehlers–Danlos, Marfan · ความดันท้องสูงเรื้อรัง",
"Recurrence หลัง herniotomy เด็ก ~1% ส่วนใหญ่ยังเป็น indirect (ผูกไม่สูงพอ ถุงฉีก ถุงหลุด)",
"Direct ต้องซ่อมผนังหลัง (McVay หรือ laparoscopic) — herniotomy อย่างเดียวไม่พอ",
"Indirect ในทารกคอแคบที่ deep ring → incarceration สูงสุดในขวบปีแรก"],
opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตารางสไลด์หน้า 7 เขียน direct 'Cannot descend into scrotum' และลายมือไฟล์ 79 วงคำ Cannot ไว้ · ในความเป็นจริง direct hernia ขนาดใหญ่มากในผู้ใหญ่ลงถุงอัณฑะได้บ้างแต่น้อยมาก (Sabiston 2022) ช้อยจึงใช้คำว่า 'commonly' เพื่อให้ผิดชัดโดยไม่ขึ้นกับคำว่า 'ไม่ได้เลย' บนสไลด์ · ช้อยอื่นตรงกับตารางหน้าเดียวกันทุกข้อ",
mnemonic="<b>'Direct = Dead end ลงถุงไม่ได้ · Indirect = INto scrotum'</b>",
guide="Sabiston Textbook of Surgery 21st ed. (2022) — Hernias; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles",
variants=[
"ชายอายุ 72 ปีมีก้อนกลมที่ขาหนีบโผล่ตรงหน้าเมื่อยืน ยุบทันทีเมื่อนอน ไม่ลงถุงอัณฑะ → direct inguinal hernia เสี่ยง incarceration ต่ำ",
"เด็กชาย 2 ปีหลัง herniotomy 3 เดือนมีก้อนเดิมซ้ำ ลงถุงอัณฑะได้ → recurrent indirect hernia (ผูกถุงไม่สูงพอหรือหลุด) ผ่าตัดซ้ำ",
"ทารกชาย 4 เดือนก้อนขาหนีบแข็ง ดันไม่กลับ ร้องไม่หยุด แต่ผิวไม่แดง ท้องไม่อืด → incarcerated indirect hernia ลอง taxis แล้วผ่าตัดภายใน 24–48 ชม. หลังบวมยุบ"]
)
save(Q, OUT)

# ---------- 9 ----------
mk(Q, 9, [8, 9],
stem="A 4-month-old boy is brought in because his parents noticed a painless right groin swelling that appears when he cries or strains and disappears when he sleeps. Their phone photograph shows a smooth bulge extending from the right groin into the right hemiscrotum. During crying, a soft mass extends from the groin into the scrotum; the examiner cannot palpate a normal cord above it, and it reduces with a gurgle on gentle pressure. Both testes are in the scrotum. What is the most likely diagnosis?",
opts=["Communicating hydrocele","Retractile testis","Hydrocele of the spermatic cord","Direct inguinal hernia","Indirect inguinal hernia"],
interp="ทารกชาย 4 เดือน ก้อนขาหนีบลงถุงอัณฑะ ไม่เจ็บ โผล่ตอนร้องหรือเบ่ง หายตอนหลับ คลำเหนือก้อนไม่ได้ ดันกลับได้พร้อมเสียง gurgle testis ปกติ → ถามวินิจฉัย ต้องแยกไส้เลื่อนออกจาก hydrocele และ testis ที่เคลื่อน",
why="ภาพคลาสสิกของ <b>indirect inguinal hernia</b> ในทารกคือ<b>ก้อน inguinal ± scrotal ไม่เจ็บ เป็น ๆ หาย ๆ</b> โผล่เมื่อ<b>ความดันในช่องท้องสูง</b> (ร้อง เบ่ง ไอ) และยุบเมื่อหลับ เพราะลำไส้หรือ omentum เลื่อนเข้าออกตาม patent processus vaginalis ซึ่งต่อเนื่องถึงถุงอัณฑะ · ตรวจร่างกาย: <b>get above the mass ไม่ได้</b> (ก้อนต่อขึ้นไปถึง deep ring) · <b>ดันกลับได้พร้อม gurgle</b> = มีลำไส้ · testis แยกจากก้อนและอยู่ในถุง · ถ้าตรวจวันนั้นไม่เห็นก้อนให้ดู<b>รูปจากมือถือพ่อแม่</b>หรือคลำ silk glove sign · <b>วินิจฉัยจาก history + PE</b> ไม่ต้อง lab หรือ imaging · การส่องไฟผ่าน (transillumination) แยก hernia กับ hydrocele ในทารกไม่ได้ เพราะลำไส้ทารกผนังบางก็โปร่งแสงได้ · reducible hernia ไม่ใช่ emergency แต่ต้องนัดผ่าตัดเร็ว · สไลด์หน้า 9 <b>\"Asymptomatic intermittent inguinal and/or scrotal bulge\"</b> ลายมือไฟล์ 79 <b>\"ก้อนเป็นๆหายๆ เป็นตอนร้อง\"</b> และ <b>\"get above mass ไม่ได้\"</b> · สไลด์หน้า 8 ลายมือไฟล์ 79 <b>\"bulge ∝ crying ∟ increase intraab. P\"</b>",
wrong={
"A":"Communicating hydrocele เกิดจาก PPV รูเล็กที่ให้ผ่านแต่น้ำ ก้อนค่อย ๆ โตระหว่างวัน (เช้าเล็ก เย็นใหญ่) ตึงนุ่ม ดันกลับทันทีไม่ได้และไม่มีเสียง gurgle · จะถูกถ้าทารกชาย 8 เดือนถุงอัณฑะขวาบวมใส ตื่นเช้าแทบยุบหมด ตกเย็นตึงขึ้นทุกวัน กดแล้วไม่ยุบทันที คลำได้ spermatic cord ปกติเหนือก้อน",
"B":"Retractile testis คือ testis ที่ cremaster ดึงขึ้นไปที่ขาหนีบชั่วคราว ดึงกลับลงถุงได้และค้างอยู่ เวลาขึ้นไปถุงอัณฑะจะว่าง ไม่ใช่ก้อนโผล่เพิ่มขณะ testis อยู่ในถุง · จะถูกถ้าเด็กชาย 4 ปีที่แม่เห็นถุงอัณฑะขวาว่างเป็นบางครั้ง ตรวจพบ testis ที่ขาหนีบ ดึงลงถุงได้และค้างอยู่หลังปล่อยมือ",
"C":"Hydrocele of the spermatic cord เป็นถุงน้ำปิดสองปลายตามแนว cord ขนาดคงที่ ไม่โผล่หรือยุบตามการร้อง คลำเหนือก้อนได้ และเลื่อนลงตามเมื่อดึง testis · จะถูกถ้าเด็กชาย 2 ปีมีก้อนรูปไข่ตึงขนาดคงที่ในขาหนีบเหนือ testis ส่องไฟผ่าน คลำ cord ปกติเหนือก้อนได้ และก้อนเลื่อนลงเมื่อดึง testis",
"D":"Direct inguinal hernia ดันผ่าน Hesselbach's triangle medial ต่อ IEV จากผนังหลังอ่อนแอแบบ acquired ไม่ลงถุงอัณฑะ และในทารกแทบไม่พบ · จะถูกถ้าชายอายุ 80 ปีที่มีต่อมลูกหมากโตต้องเบ่งปัสสาวะประจำ มีก้อนกลมที่ขาหนีบสองข้างโผล่ตรงหน้าเมื่อยืน ไม่ลงถุงอัณฑะ ยุบทันทีเมื่อนอน"},
trap="ก้อนลงถุงอัณฑะ + เป็น ๆ หาย ๆ ทำให้ลังเลกับ communicating hydrocele เพราะกลไก PPV เดียวกัน — ตัวแยก: hernia โผล่ทันทีเมื่อร้อง ยุบทันทีพร้อม gurgle · hydrocele ค่อย ๆ โตตลอดวัน ดันกลับทันทีไม่ได้ · การส่องไฟผ่านแยกไม่ได้ในทารก",
summary=[
"<b>Indirect inguinal hernia</b>: ก้อน inguinal ± scrotal ไม่เจ็บ เป็น ๆ หาย ๆ โผล่ตอนร้อง/ เบ่ง (↑intra-abdominal pressure)",
"PE: get above ไม่ได้ · ดันกลับได้พร้อม gurgle · cord หนา (silk glove sign) · ตรวจ testis ทั้งสองข้างเสมอ",
"Dx จาก history + PE (รูปจากมือถือพ่อแม่ใช้ได้) ไม่ต้อง lab หรือ imaging",
"Communicating hydrocele: เช้าเล็ก เย็นใหญ่ ไม่มี gurgle · hydrocele of cord: ขนาดคงที่ get above ได้ เลื่อนตาม testis",
"Transillumination ใช้แยก hernia กับ hydrocele ในทารกไม่ได้",
"Reducible = ไม่ emergency แต่นัดผ่าตัดเร็ว · irreducible = incarcerated ต้องรีบจัดการ"],
opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 9 ให้ clinical presentation ว่า asymptomatic intermittent inguinal and/or scrotal bulge และลายมือไฟล์ 79 เสริม 'ก้อนเป็นๆหายๆ เป็นตอนร้อง' กับ 'get above mass ไม่ได้' ส่วนรูปสไลด์หน้า 8 ลายมือไฟล์ 79 อธิบาย bulge สัมพันธ์กับการร้อง ตรงกับ AAP Clinical Report 2012 และ Holcomb and Ashcraft 2020",
mnemonic="<b>'ร้องโผล่ · หลับหาย · กดแล้วกุ๊ก (gurgle) · คลำเหนือไม่ได้' = Hernia</b>",
guide="AAP Section on Surgery Clinical Report: Assessment and Management of Inguinal Hernia in Infants (Pediatrics 2012;130:768); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles",
variants=[
"เด็กหญิง 3 ปีมีก้อนขาหนีบซ้ายโผล่เวลาเบ่ง ยุบเมื่อนอน → indirect inguinal hernia ผ่าน canal of Nuck ตรวจ gonad ในถุงขณะผ่าตัด",
"ทารกชาย 6 สัปดาห์ก้อนขาหนีบขวาแข็ง ดันไม่กลับ อาเจียนเขียว ท้องอืด ผิวเหนือก้อนแดง → strangulated inguinal hernia ไม่ลอง taxis ผ่าตัดฉุกเฉิน",
"เด็กชาย 5 ปีมีก้อนแข็งกดเจ็บที่ขาหนีบ มีไข้ และแผลติดเชื้อที่เท้าข้างเดียวกัน ขนาดไม่เปลี่ยนตามการร้อง → inguinal lymphadenitis ไม่ใช่ hernia",
"เด็กชาย 1 ปีก้อนขาหนีบขวาเป็น ๆ หาย ๆ ร่วมกับถุงอัณฑะขวาว่างตลอด → hernia ร่วมกับ UDT (PPV ร่วมกัน) ทำ herniotomy พร้อม orchidopexy"]
)

# ---------- 10 ----------
mk(Q, 10, [9],
stem="A 10-month-old boy is brought in because his parents have repeatedly seen a right groin bulge extending into the scrotum when he cries, which disappears at rest. They show clear mobile-phone photographs of the bulge. Today he is calm, no mass is visible or palpable even with crying, and both testes are in the scrotum. What is the most appropriate next step?",
opts=["Schedule elective inguinal hernia repair","Obtain inguinal ultrasound to confirm the hernia","Reassure and reassess at age 2 for spontaneous closure","Arrange emergency groin exploration tonight","Apply a truss and review in three months"],
interp="ทารกชาย 10 เดือน พ่อแม่เห็นก้อนขาหนีบลงถุงอัณฑะเวลาร้องหลายครั้งและมีรูปถ่ายชัด แต่ตรวจวันนี้ไม่เจอก้อน → ถาม next step ต้องใช้หลักว่า inguinal hernia วินิจฉัยจาก history + PE (รวมรูปจากพ่อแม่) และไม่ปิดเอง",
why="Inguinal hernia เป็น<b>การวินิจฉัยทางคลินิก</b>: ประวัติก้อนขาหนีบเป็น ๆ หาย ๆ ที่ชัดเจนจากพ่อแม่ โดยเฉพาะมี<b>รูปถ่ายจากมือถือ</b>เห็นก้อนลงถุงอัณฑะ ถือว่าเพียงพอแม้ตรวจวันนั้นไม่เจอก้อน (เด็กสงบ ความดันท้องไม่สูง) · ตัวช่วยเพิ่มเมื่อไม่เห็นก้อน: ให้ร้อง เบ่ง หรือยืน และคลำ <b>silk glove sign</b> · <b>ไม่ต้อง lab</b> และ <b>US ไม่ routine</b> (ผลลบไม่ตัดโรค ใช้เมื่อประวัติไม่ชัด) · hernia <b>ไม่ปิดเอง</b> ต่างจาก hydrocele จึงต้องผ่าตัดทุกราย · reducible hernia ไม่ใช่ emergency แต่ควรนัดเร็ว เพราะ incarceration สูงสุดในขวบปีแรก ข้อมูลในทารกพบว่ารอผ่าตัดนานเกิน 14 วัน ความเสี่ยง incarceration เพิ่มราว 2 เท่า · ผ่าตัดแบบเปิด (herniotomy) หรือ laparoscopic (เช่น LPEC) ซึ่งดูอีกข้างได้ · <b>truss ห้ามใช้ในเด็ก</b> · สไลด์หน้า 9 <b>\"Diagnosis based on history and physical examination\"</b> ลายมือไฟล์ 79 <b>\"ไม่ต้องส่ง Lab.\"</b> และ <b>\"reducible ไม่ emer แต่ก็ within 2-4 wk\"</b>",
wrong={
"B":"US ขาหนีบไม่จำเป็นเมื่อประวัติชัด ผลขึ้นกับผู้ตรวจ ผลลบไม่ตัด hernia และทำให้ผ่าตัดช้าออกไป · จะถูกถ้าเด็กหญิง 3 ปีที่แม่เล่าว่าเคยเห็นก้อนขาหนีบเพียงครั้งเดียวและไม่แน่ใจ ไม่มีรูปถ่าย ตรวจไม่พบก้อนและคลำ cord สองข้างได้เหมือนกัน",
"C":"รอดูถึงอายุ 2 ปีใช้กับ hydrocele ที่ไม่มี hernia ร่วม ซึ่ง PV ส่วนใหญ่ปิดเองในช่วงนี้ — hernia ไม่ปิดเองและเสี่ยง incarceration ระหว่างรอ · จะถูกถ้าทารกชาย 10 เดือนมีถุงอัณฑะขวาบวมน้ำ ส่องไฟผ่าน ขนาดคงที่ตลอดวัน ไม่มีก้อนขาหนีบ คลำ cord เหนือก้อนได้ปกติ",
"D":"ผ่าตัดฉุกเฉินคืนนี้ใช้กับ hernia ที่ดันไม่กลับร่วมกับสัญญาณ strangulation หรือ taxis ไม่สำเร็จ — ราย&#8203;นี้ก้อนยุบเองและไม่มีอาการ · จะถูกถ้าทารกชาย 10 เดือนมีก้อนขาหนีบขวาแข็ง ผิวแดง ดันไม่กลับ อาเจียนเขียวและท้องอืด",
"E":"Truss ในเด็กไม่ได้ผล ทำให้ผิวหนังบาดเจ็บ และอาจกด cord หรือลำไส้จนขาดเลือด จึงไม่ใช้ · ในผู้ใหญ่ใช้ได้เฉพาะคนที่ผ่าตัดไม่ได้ · จะถูกถ้าชายอายุ 92 ปีที่หัวใจล้มเหลวรุนแรงจนดมยาไม่ได้ มี reducible inguinal hernia ที่ทำให้ไม่สบายเวลาเดิน และปฏิเสธการผ่าตัด"},
trap="ตรวจวันนี้ไม่เจอก้อนเลยอยากได้ US 'ให้ชัวร์' หรือนัดดูอีกที — ประวัติชัด + รูปเห็นก้อนลงถุงอัณฑะเวลาร้อง = วินิจฉัยได้แล้ว · US ผลลบไม่ตัดโรคและทำให้ผ่าตัดช้า เสี่ยง incarceration · hernia ไม่ปิดเองต่างจาก hydrocele",
summary=[
"<b>Inguinal hernia วินิจฉัยจาก history + PE</b> — ประวัติชัดหรือรูปจากพ่อแม่ยืนยันได้แม้ตรวจวันนั้นไม่เจอก้อน",
"เมื่อไม่เห็นก้อน: ให้ร้อง เบ่ง หรือยืน · คลำ silk glove sign",
"ไม่ต้อง lab · US ไม่ routine ใช้เมื่อประวัติไม่ชัด",
"Hernia ไม่ปิดเอง → ผ่าตัดทุกราย · reducible = elective แต่เร็ว (ลายมือ within 2–4 wk · รอ &gt;14 วันในทารก incarceration ~2 เท่า)",
"Irreducible + strangulation → ผ่าตัดด่วน · truss ห้ามใช้ในเด็ก",
"Hydrocele ที่ไม่มี hernia → เฝ้าดูได้ถึง 1–2 ปี"],
opinion="เห็นด้วยกับคำตอบ A ความมั่นใจปานกลาง-สูง — สไลด์หน้า 9 'Diagnosis based on history and physical examination' และลายมือไฟล์ 79 'ไม่ต้องส่ง Lab.' ตรงกับ AAP Clinical Report 2012 ที่ยอมรับประวัติชัดจากพ่อแม่ (รวมรูปถ่าย) เป็นหลักฐานพอ · ถ้าประวัติคลุมเครือ การนัดตรวจซ้ำหรือ US ก็สมเหตุผล ความมั่นใจจึงไม่เต็ม · ทารก preterm ใน NICU เป็นอีกกรณี (HIP trial, JAMA 2024)",
mnemonic="<b>'รูปชัด + ประวัติชัด = นัดผ่า (ไม่ต้อง US)'</b>",
guide="AAP Section on Surgery Clinical Report: Assessment and Management of Inguinal Hernia in Infants (Pediatrics 2012;130:768); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; HIP Trial (JAMA 2024) — timing of repair in preterm infants",
variants=[
"ทารกชายคลอด 28 สัปดาห์ใน NICU มี reducible inguinal hernia ใกล้ discharge → HIP trial 2024: เลื่อนไปผ่าตัดหลังกลับบ้าน serious adverse events น้อยกว่า ถ้าไม่มี incarceration",
"ทารกชาย 3 เดือนรอคิวผ่าตัด แต่คืนนี้ก้อนแข็ง ดันไม่กลับ 2 ชั่วโมง ผิวไม่แดง ท้องไม่อืด → ลอง taxis (± sedation) ลดได้แล้วผ่าตัดภายใน 24–48 ชม. หลังบวมยุบ",
"เด็กชาย 4 ปีผ่าตัด hernia ขวาด้วย laparoscopy เห็น internal ring ซ้ายเปิดด้วย → ปิดอีกข้างในคราวเดียว เป็นข้อดีของ MIS"]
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
AAP12 = "AAP Section on Surgery Clinical Report: Assessment and Management of Inguinal Hernia in Infants (Pediatrics 2012;130:768)"
AAP23 = "Khan FA, et al. Assessment and Management of Inguinal Hernias in Children. Pediatrics 2023;152(1):e2023062510 (AAP Clinical Report)"
# Q1 — trap/ wrong A กระชับ
_set(1, 'trap', "ติดภาพผู้ใหญ่ 'ไส้เลื่อน = ผนังท้องอ่อน' จึงเลือก direct — ไส้เลื่อนขาหนีบเด็กแทบทั้งหมดคือ PPV แต่กำเนิด = indirect · ชนิดอื่นนึกถึงเมื่อเคยผ่าตัดขาหนีบ, connective tissue disease หรือก้อนอยู่ใต้ inguinal ligament")
_rep(1, 'wrong', "ที่อ่อนแอแบบ acquired — สัดส่วนสูงขึ้นในชายสูงอายุ แต่ในเด็กพบ", "ที่อ่อนแอแบบ acquired — ในเด็กพบ", key='A')
# Q2 — trap กระชับ
_set(2, 'trap', "คิดว่า 'ผู้หญิงไม่มี processus vaginalis' จึงเดา femoral หรือ direct — canal of Nuck คือ PPV ของผู้หญิง ถุงออก deep ring lateral ต่อ IEV แล้วลง labium majus ตาม round ligament · femoral ก้อนอยู่ใต้ inguinal ligament")
# Q3 — opinion/ trap กระชับ + quote ให้ตรงสไลด์
_set(3, 'opinion', "เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 5 ให้ Males : Females = 5-10 : 1 ตรงตัว ลายมือไฟล์ 79 วงตัวเลขนี้และเขียน 'เกิดใน ♂ มากๆ' · Holcomb and Ashcraft 2020 ให้ช่วงใกล้เคียง (ราว 4–10:1 ตามประชากร) · ตัวเลข 'lifetime incidence ~5% in males' บนสไลด์คืออุบัติการณ์วัยเด็ก ต่างจาก lifetime risk ของชายผู้ใหญ่ ~27% อย่าสับสน")
_set(3, 'trap', "จำได้ว่า hernia ชายมากกว่า แต่กะขนาดไม่ถูกจึงเลือก 1.5–2 เท่า — คิดจากกลไก: PV ในชายถูก testis ลากลงถึงถุงอัณฑะ ใหญ่และปิดช้ากว่า canal of Nuck มาก จึงต่างกัน 5–10 เท่า ไม่ใช่แค่เท่าตัว")
# Q4 — opinion (แก้ข้อความเกินจริงเรื่องปิด PPV) + trap
_set(4, 'opinion', "เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 5 ระบุ Pathophysiology: Patent Processus Vaginalis ตรงตัว หน้า 6 ลายมือไฟล์ 78 'เอา peritoneum ลงมาด้วย' และไฟล์ 79 'peritoneum ที่งอกมา' อธิบายที่มาของถุง ตรงกับ Holcomb and Ashcraft 2020 · ข้อเสริม: PPV จำเป็นแต่ไม่พอ จึงไม่ผ่าปิด PPV ที่ไม่มีอาการเป็น routine (AAP Clinical Report 2023)")
_rep(4, 'trap', " ส่วน collagen ผิดปกติเป็นแค่ปัจจัยเสริมในโรคเฉพาะ", "")
# Q5 — trap
_rep(5, 'trap', " และอยู่ในหัวข้อ hernia", "")
# Q6 — opinion
_set(6, 'opinion', "เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 6 ภาพ D ป้าย Tunica vaginalis ลายมือไฟล์ 79 เขียน '(คนปกติ)' กับ 'peritoneum หุ้มไข่' (ภาพเดียวกันซ้ำในหน้า 19) ตรงกับ Langman 2018 · ข้อละเอียด: ภาพ C 'In the 7th month' คือช่วงที่ testis ผ่าน inguinal canal ส่วนการลงถึงถุงเสร็จราว 33–35 สัปดาห์ ทารกคลอดก่อนกำหนดจึงพบ UDT บ่อย")
# Q7 — quote ตรงสไลด์ (’) · opinion แก้ 'ไฟล์ 79 ไฮไลต์ทั้งสองแถว' (จริง: ไฟล์ 78) · trap/ wrong D กระชับ
_rep(7, 'why', "Hesselbach's triangle, medial to inferior epigastric vessels\"</b>", "Hesselbach’s triangle, medial to inferior epigastric vessels\"</b>")
_set(7, 'opinion', "เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตารางและแผนภาพสไลด์หน้า 7 ระบุ indirect ออก deep inguinal ring lateral ต่อ IEV และ direct ผ่าน Hesselbach's triangle medial ต่อ IEV (ไฟล์ 78 ไฮไลต์ทั้งสองแถว) ตรงกับ Sabiston 2022 และ Holcomb and Ashcraft 2020 · ข้อเสริม: ตรวจร่างกายแยก indirect กับ direct ได้ไม่แม่น ยืนยันจริงด้วยตำแหน่งเทียบ IEV ระหว่างผ่าตัด")
_set(7, 'trap', "จำทิศสลับ หรือมองภาพจากกล้องแล้วงงซ้ายขวา — ยึด IEV เป็นเส้นแบ่ง: ฝั่งไกลเส้นกลางตัว (lateral) = deep ring = indirect · ฝั่งใกล้ rectus (medial) = Hesselbach = direct · 'anterior' ฟังดูเป็นไปได้แต่ไม่มีทางออกจริง")
_set(7, 'wrong', "ด้านหน้าหลอดเลือดพอดีไม่ใช่ทางออกของ hernia ใด ๆ — IEV วางใน extraperitoneal tissue หน้า peritoneum ถุงที่ดันออกต้องเบี่ยงไปด้าน lateral (indirect) หรือ medial (direct) · ไม่มีสถานการณ์ใดที่ถุงไส้เลื่อนขาหนีบโผล่ตรงหน้า IEV พอดี เพราะหลอดเลือดเป็นแนวแบ่งที่ถุงต้องอ้อมไม่ฝั่งใดก็ฝั่งหนึ่ง", key='D')
# Q8 — trap กระชับ · opinion ไม่ใส่คำที่สไลด์ไม่ได้เขียน
_set(8, 'trap', "'เด็ก + เคยผ่า hernia' ล่อให้คิดว่าเป็น indirect เกิดซ้ำ หรือเลือก C เพราะคิดว่าเด็กไม่มี acquired defect — ผ่าตัดเห็นถุงเดิมผูกดี ก้อนโผล่ medial ต่อ IEV = direct จากผนังหลังบาดเจ็บ · ข้อผิดคือ 'ลงถุงอัณฑะบ่อย' ซึ่งเป็นคุณสมบัติของ indirect")
_rep(8, 'opinion', "โดยไม่ขึ้นกับคำว่า 'ไม่ได้เลย' บนสไลด์", "โดยไม่ต้องอาศัยคำว่า Cannot บนสไลด์")
# Q9–10 — AAP Clinical Report ฉบับล่าสุด 2023
_rep(9, 'opinion', "AAP Clinical Report 2012", "AAP Clinical Report 2023")
_rep(9, 'guide', AAP12, AAP23)
_set(10, 'opinion', "เห็นด้วยกับคำตอบ A ความมั่นใจปานกลาง-สูง — สไลด์หน้า 9 'Diagnosis based on history and physical examination' และลายมือไฟล์ 79 'ไม่ต้องส่ง Lab.' ตรงกับ AAP Clinical Report 2023 และ Holcomb 2020 ที่ถือ hernia เป็นการวินิจฉัยทางคลินิก ประวัติชัดพร้อมรูปถ่ายจึงพอ · ถ้าประวัติคลุมเครือ นัดตรวจซ้ำหรือ US ก็สมเหตุผล · preterm ใน NICU เป็นอีกกรณี (HIP trial, JAMA 2024)")
_rep(10, 'guide', AAP12, AAP23)
# ===== ตัดความยาว 8 ธ.ค. (เพดาน lenchk) — ทับทั้งช่อง =====
def _rr(s,pairs):
    for a,b in pairs:
        assert a in s,(a,); s=s.replace(a,b)
    return s
# Q1
Q["1"]["interp"]="""เด็กชาย 2 ปี ก้อนขาหนีบขวาเป็น ๆ หาย ๆ → groin hernia ในเด็ก → ถามชนิดที่พบบ่อยที่สุด ต้องใช้หลักว่าไส้เลื่อนขาหนีบเด็กเกือบทั้งหมดมาจาก processus vaginalis ที่ไม่ปิด ไม่ใช่ผนังท้องอ่อนแอแบบผู้ใหญ่"""
Q["1"]["why"]=Q["1"]["why"].replace(" (testis ขวาลงช้ากว่า PV จึงปิดช้ากว่า)","").replace("(high ligation ผูกตัดถุง)","(high ligation)")
Q["1"]["opinion"]="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — สไลด์หน้า 5 เขียนตรงว่า indirect inguinal hernia เป็น most common type of hernia in children และลายมือไฟล์ 79 ระบุ 95–99% ในเด็ก ตรงกับ Holcomb and Ashcraft 2020 · umbilical hernia ในทารกอาจพบบ่อยกว่า แต่ไม่ใช่ groin hernia"""
Q["1"]["wrong"]["A"]="""Direct hernia ดันผ่าน Hesselbach's triangle medial ต่อ IEV จากผนังหลังอ่อนแอแบบ acquired — ในเด็กพบ &lt;1% · จะถูกถ้าเด็กชาย 6 ปีเคยทำ herniotomy กลับมามีก้อนกลมเหนือหัวหน่าวเวลาเบ่ง ไม่ลงถุงอัณฑะ ผ่าซ้ำพบ defect medial ต่อ IEV"""
Q["1"]["wrong"]["C"]="""Femoral hernia ออกใต้ inguinal ligament ผ่าน femoral canal medial ต่อ femoral vein — ในเด็กพบ &lt;1% พบในหญิงสูงอายุมากกว่า · จะถูกถ้าหญิง 65 ปีมีก้อนแข็งใต้ inguinal ligament ด้านข้างล่างของ pubic tubercle"""
Q["1"]["wrong"]["D"]="""Pantaloon (saddlebag) hernia คือถุง indirect และ direct คร่อม IEV ข้างเดียวกัน — เป็นไส้เลื่อนผู้ใหญ่ ในเด็กแทบไม่พบ · จะถูกถ้าชาย 60 ปีส่องกล้องซ่อมไส้เลื่อนแล้วพบถุงสองถุงข้างเดียวกัน ทั้ง lateral และ medial ต่อ IEV"""
Q["1"]["wrong"]["E"]="""Spigelian hernia โผล่ตาม linea semilunaris ขอบนอก rectus — สูงและ lateral กว่าขาหนีบ ในทารกพบน้อยมาก สัมพันธ์กับ UDT ข้างเดียวกัน · จะถูกถ้าทารกชายมีก้อนนุ่มที่ผนังท้องน้อยข้างขอบ rectus ร่วมกับถุงอัณฑะข้างนั้นว่าง"""
# Q2
Q["2"]["interp"]="""ทารกหญิงคลอดก่อนกำหนด ก้อนขาหนีบลง labium majus มีก้อนรูปไข่เคลื่อนได้ดันไม่กลับ = ovary ใน hernia sac → ถามเส้นทางถุง ต้องรู้ว่าเด็กหญิงก็มี processus vaginalis (canal of Nuck) ตาม round ligament"""
_w=Q["2"]["why"]
for a,b in [("ในเพศหญิง gubernaculum กลายเป็น ovarian ligament + <b>round ligament</b> และมี peritoneum ยื่นตามลงไปใน labium majus เรียก","ในเพศหญิงมี peritoneum ยื่นตาม <b>round ligament</b> ลง labium majus เรียก"),
            (" — เส้นทางเดียวกับเด็กชาย",""),("จึงควรผ่าตัดเร็วภายในไม่กี่วัน ไม่ดันแรง","จึงควรผ่าตัดเร็ว")]:
    assert a in _w,(2,a); _w=_w.replace(a,b)
Q["2"]["why"]=_w
Q["2"]["opinion"]="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 5 และตารางหน้า 7 ระบุ indirect hernia ออก deep ring lateral ต่อ IEV โดยไม่แยกเพศ · canal of Nuck, ovary ในถุง และ CAIS สไลด์ไม่ได้กล่าวถึง — ส่วนนี้ตาม Holcomb and Ashcraft 2020 (ตรวจ gonad ในถุงทุกราย)"""
Q["2"]["wrong"]["A"]="""Hesselbach's triangle เป็นทางของ direct hernia จากผนังหลังอ่อนแอแบบ acquired — ไม่ไปตามช่อง inguinal จึงไม่พา ovary ลง labium majus · จะถูกถ้าชาย 70 ปีไอเรื้อรัง มีก้อนกลมโผล่เหนือหัวหน่าวเมื่อยืน ผ่าตัดพบ defect medial ต่อ IEV"""
Q["2"]["wrong"]["B"]="""Femoral canal อยู่ใต้ inguinal ligament medial ต่อ femoral vein — ก้อนอยู่ต้นขาด้านใน ไม่ลง labium majus ในเด็กพบ &lt;1% · จะถูกถ้าหญิง 60 ปีมีก้อนแข็งเจ็บที่ต้นขาด้านในใต้ inguinal ligament ด้านข้างล่างของ pubic tubercle"""
Q["2"]["wrong"]["D"]="""Obturator hernia ออกทาง obturator canal มักคลำไม่ได้ เด่นในหญิงสูงอายุผอมมากที่มาด้วยลำไส้อุดตัน — ไม่ใช่ก้อนขาหนีบทารก · จะถูกถ้าหญิง 85 ปีน้ำหนักน้อยมีลำไส้อุดตัน ร่วมกับปวดร้าวต้นขาด้านในเวลาหมุนสะโพกเข้า (Howship–Romberg sign)"""
Q["2"]["wrong"]["E"]="""Linea semilunaris เป็นทางของ spigelian hernia ข้างขอบ rectus สูงกว่าขาหนีบ ไม่ลง labium majus · จะถูกถ้าหญิง 50 ปีมีก้อนเจ็บที่ผนังท้องล่างข้างขอบนอก rectus ต่ำกว่าสะดือ CT เห็นถุงผ่าน spigelian fascia ใต้ external oblique"""
# Q3
Q["3"]["interp"]="""แม่ของทารกชายแรกเกิดถามว่าไส้เลื่อนขาหนีบเกิดในเด็กชายบ่อยกว่าเด็กหญิงแค่ไหน → ถาม epidemiology ต้องรู้อัตราส่วนชาย:หญิง และเหตุที่ processus vaginalis ในชายใหญ่และปิดช้ากว่า"""
Q["3"]["opinion"]="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 5 ให้ Males : Females = 5-10 : 1 ตรงตัว ลายมือไฟล์ 79 วงตัวเลขนี้และเขียน 'เกิดใน ♂ มากๆ' · Holcomb 2020 ให้ราว 4–10:1 · 'lifetime incidence ~5% in males' บนสไลด์คือวัยเด็ก ต่างจาก lifetime risk ชายผู้ใหญ่ ~27%"""
Q["3"]["variants"]=["""ทารกชายคลอด 27 สัปดาห์ 900 กรัม ใกล้กลับบ้าน → เสี่ยง inguinal hernia สูงสุด (~30%) ตรวจขาหนีบสองข้างก่อน discharge และสอนพ่อแม่สังเกตก้อน""",
"""เด็กชาย 5 ปีใส่ VP shunt มีก้อนขาหนีบใหม่ → น้ำในช่องท้องเพิ่มจนเปิด PPV ที่แฝงอยู่ เกิด hernia หรือ communicating hydrocele""",
Q["3"]["variants"][2]]
Q["3"]["wrong"]["A"]="""พบเท่ากันสองเพศไม่จริงสำหรับ inguinal hernia เพราะกลไก PPV ผูกกับการลงของ testis · จะถูกถ้าแม่ของทารก 2 เดือนที่มีก้อนนุ่มโป่งที่สะดือถามอัตราส่วนเพศของ umbilical hernia ซึ่งพบพอ ๆ กันในชายและหญิง"""
Q["3"]["wrong"]["B"]="""ชายมากกว่าราว 2 เท่าต่ำกว่าความจริงของ inguinal hernia มาก · จะถูกถ้าแม่ของทารกที่ตรวจพบไตบวมน้ำข้างซ้ายจาก ureteropelvic junction obstruction ถามว่าโรคนี้พบในเด็กชายมากกว่าเด็กหญิงแค่ไหน (~2:1)"""
Q["3"]["wrong"]["E"]="""ชายมากกว่าราว 1.5 เท่า (3:2) ต่ำเกินไปสำหรับ inguinal hernia · จะถูกถ้าแม่ของทารกชาย 8 เดือนที่ร้องปวดท้องเป็นพัก ๆ ถ่ายมูกเลือด US เห็น target sign ถามอัตราส่วนเพศของ intussusception (ชาย:หญิง ~3:2)"""
# Q4
Q["4"]["interp"]="""ทารกชาย 3 เดือน ก้อนขาหนีบโตตอนร้อง ยุบตอนหลับ cord หนา testis อยู่ในถุง = indirect inguinal hernia → ถามกลไก ต้องแยก congenital ของเด็ก (PV ไม่ปิด) จาก acquired ของผู้ใหญ่ (ผนังอ่อนแอ)"""
_w=Q["4"]["why"]
for a,b in [(" (ราวเดือนที่ 3 เริ่มเกิด และ testis ผ่าน canal ราวเดือนที่ 7)",""),("เมื่อร้องหรือเบ่งความดันในท้องสูง ","เมื่อร้องหรือเบ่ง "),
            ("แรกเกิด PV ยังเปิดได้ราว 80% แล้วค่อย ๆ ปิดในขวบปีแรก ๆ และผู้ใหญ่","ผู้ใหญ่"),("ขนาดและระดับที่เปิด","ขนาดที่เปิด"),
            ("<b>herniotomy (high ligation ที่ deep ring)</b>","<b>herniotomy</b>")]:
    assert a in _w,(4,a); _w=_w.replace(a,b)
Q["4"]["why"]=_w
Q["4"]["opinion"]="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — สไลด์หน้า 5 ระบุ Pathophysiology: Patent Processus Vaginalis หน้า 6 ลายมือไฟล์ 78 'เอา peritoneum ลงมาด้วย' และไฟล์ 79 'peritoneum ที่งอกมา' ตรงกับ Holcomb 2020 · PPV จำเป็นแต่ไม่พอ จึงไม่ผ่าปิด PPV ที่ไม่มีอาการ (AAP 2023)"""
Q["4"]["wrong"]["A"]="""ผนังหลังใน Hesselbach's triangle อ่อนแอเป็นกลไกของ direct hernia แบบ acquired — ทารกผนังหลังปกติ · จะถูกถ้าชาย 68 ปียกของหนัก มีก้อนกลมโผล่เหนือหัวหน่าวเมื่อยืน ยุบเมื่อนอน ผ่าตัดพบผนังหลังโป่งทั้งแผ่น medial ต่อ IEV"""
Q["4"]["wrong"]["B"]="""Collagen ผิดปกติ (Marfan, Ehlers–Danlos) เป็นปัจจัยเสริมให้ไส้เลื่อนเกิดง่ายและเกิดซ้ำ ไม่ใช่กลไกหลักในทารกทั่วไป · จะถูกถ้าเด็กชาย 7 ปีมี Marfan syndrome สูง แขนขายาว lens เคลื่อน มีไส้เลื่อนขาหนีบสองข้างเกิดซ้ำหลายครั้ง"""
Q["4"]["wrong"]["C"]="""Femoral ring กว้างเป็นกลไกของ femoral hernia ก้อนอยู่ใต้ inguinal ligament medial ต่อ femoral vein ไม่ลงตาม cord ในทารกพบน้อยมาก · จะถูกถ้าหญิง 55 ปีตั้งครรภ์มาหลายครั้ง มีก้อนเล็กแข็งใต้ inguinal ligament ที่ต้นขาด้านใน"""
Q["4"]["wrong"]["E"]="""Conjoint tendon ฉีกจากการเบ่งหรือบิดตัวซ้ำ ๆ เป็นกลไกของ athletic pubalgia ในนักกีฬาผู้ใหญ่ มักไม่มีก้อน · จะถูกถ้านักฟุตบอลชาย 22 ปีปวดขาหนีบเรื้อรังเวลาเตะบอลหรือไอ ตรวจไม่พบก้อน MRI เห็นรอยฉีกที่ conjoint tendon เกาะ pubis"""
# Q5
Q["5"]["interp"]="""เด็กชาย 6 เดือนมี inguinal hernia → ถาม embryology ว่าโครงสร้างใดนำ testis ลงถุง ต้องแยก 'ตัวนำ' (gubernaculum) จาก 'ถุง peritoneum ที่ยื่นตาม' (processus vaginalis) ซึ่งเป็นตัวการของ hernia"""
_w=Q["5"]["why"]
for a,b in [("ซึ่งเป็นแถบ mesenchyme จากขั้วล่าง testis ไปยังบริเวณขาหนีบ","แถบ mesenchyme จากขั้วล่าง testis ถึงขาหนีบ"),
            ("ความผิดปกติของกระบวนการนี้ (hormones, genetic = multifactorial) →","กระบวนการนี้ผิดปกติ →")]:
    assert a in _w,(5,a); _w=_w.replace(a,b)
Q["5"]["why"]=_w
Q["5"]["opinion"]="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 6 (ภาพ Langman) แสดง gubernaculum ยึดขั้วล่าง testis ลงขาหนีบ ลายมือไฟล์ 79 กำกับ 'ตัวดึง testis' · กลไกจริงคือ gubernaculum บวมแล้ว migrate ไม่ใช่หดดึงแบบกล้ามเนื้อ 'ดึง' จึงเป็นการจำแบบง่ายที่ใช้ตอบได้"""
Q["5"]["wrong"]["A"]="""Processus vaginalis เป็นถุง peritoneum ที่ยื่นตาม testis ลงไป เป็นทางผ่าน ไม่ใช่ตัวนำ — ถ้าไม่ปิดจะเกิด hernia หรือ hydrocele · ไม่มีสถานการณ์ใดที่ PV เป็นตัวนำ testis ลงถุง เพราะเป็นเพียงเยื่อบุช่องท้องที่ถูกพาลงตาม gubernaculum"""
Q["5"]["wrong"]["B"]="""Tunica albuginea เป็นแคปซูลพังผืดหนาหุ้มเนื้อ testis เอง ไม่ได้ยึดกับขาหนีบ · ไม่มีสถานการณ์ใดที่ tunica albuginea เป็นตัวนำ testis ลงถุง เพราะเป็นส่วนหนึ่งของ testis ที่เคลื่อนลงไปพร้อมกัน ไม่ใช่โครงสร้างยึดภายนอก"""
Q["5"]["wrong"]["D"]="""Mesonephric (Wolffian) duct กลายเป็น epididymis, vas deferens และ seminal vesicle — ถูกพาลงไปกับ testis แต่ไม่นำทาง · ไม่มีสถานการณ์ใดที่ mesonephric duct เป็นตัวนำ testis ลงถุง เพราะวิ่งตามหลัง testis ผ่าน deep ring"""
Q["5"]["wrong"]["E"]="""Cremaster muscle มาจาก internal oblique หดตัวแล้ว<b>ดึง testis ขึ้น</b> (cremasteric reflex) เป็นสาเหตุของ retractile testis · ไม่มีสถานการณ์ใดที่ cremaster เป็นตัวนำ testis ลงถุง เพราะทิศดึงคือขึ้นสู่ขาหนีบ ตรงข้ามกับการลง"""

Q["1"]["variants"]=["""เด็กหญิง 8 ปีหลังผ่าตัด inguinal hernia ก้อนยังอยู่ ตรวจพบใต้ inguinal ligament medial ต่อ femoral vein → femoral hernia ที่พลาดไป ต้องซ่อม femoral canal""","""ทารกชาย 3 เดือน คลอด 29 สัปดาห์ ก้อนขาหนีบสองข้างเวลาร้อง → bilateral indirect hernia ของ preterm · laparoscopy ปิดได้สองข้างพร้อมกัน""","""เด็กชาย 4 ปีมี Ehlers–Danlos พบ defect ผนังหลัง medial ต่อ IEV ร่วมกับถุง indirect → hernia ในโรค connective tissue เกิดซ้ำง่าย ต้องซ่อมผนังด้วย"""]
Q["1"]["variants"]=["""เด็กหญิง 8 ปีหลังผ่าตัด inguinal hernia ก้อนยังอยู่ ตรวจพบใต้ inguinal ligament medial ต่อ femoral vein → femoral hernia ที่พลาดไป""","""ทารกชาย 3 เดือน คลอด 29 สัปดาห์ ก้อนขาหนีบสองข้างเวลาร้อง → bilateral indirect hernia ของ preterm · laparoscopy ปิดได้สองข้างพร้อมกัน""","""เด็กชาย 4 ปีมี Ehlers–Danlos พบ defect ผนังหลัง medial ต่อ IEV ร่วมกับถุง indirect → hernia ในโรค connective tissue เกิดซ้ำง่าย ต้องซ่อมผนังด้วย"""]
Q["6"]["interp"]="""เด็กชายทำ herniotomy ขวา โจทย์อธิบายการลงของ testis และการปิดของ PV ส่วนต้น → ถามว่าส่วนปลายของ PV กลายเป็นอะไร ต้องรู้ว่า PV เป็น peritoneum และชั้นห่อ testis แต่ละชั้นมาจากไหน"""
Q["6"]["why"]=_rr(Q["6"]["why"],[("ลงถุงอัณฑะ testis ผ่าน canal ราว<b>เดือนที่ 7</b> และถึงถุงก่อนคลอด หลังจากนั้น <b>ส่วนต้น","ลงถุงอัณฑะ หลัง testis ลงถุง <b>ส่วนต้น"),("และช่องว่างศักย์ระหว่างกันซึ่งเป็นที่สะสมน้ำของ hydrocele","ช่องระหว่างชั้นคือที่สะสมน้ำของ hydrocele"),("tunica albuginea (แคปซูลของ testis เอง)","tunica albuginea"),(" · ภาพเดียวกันใช้ซ้ำในสไลด์หน้า 19 เรื่อง undescended testis","")])
Q["6"]["opinion"]="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 6 ภาพ D ป้าย Tunica vaginalis ลายมือไฟล์ 79 เขียน '(คนปกติ)' กับ 'peritoneum หุ้มไข่' ตรงกับ Langman 2018 · ภาพ C 'In the 7th month' = ช่วงผ่าน inguinal canal ลงถึงถุงเสร็จราว 33–35 สัปดาห์ preterm จึงพบ UDT บ่อย"""
Q["6"]["variants"]=["""ทารกชาย 3 เดือน ถุงอัณฑะขวาบวมน้ำ ส่องไฟผ่าน ขนาดคงที่ คลำ cord เหนือก้อนปกติ → noncommunicating hydrocele ส่วนใหญ่ยุบเองใน 1–2 ปี""","""เด็กชาย 14 ปีปวดอัณฑะเฉียบพลัน testis วางแนวขวาง cremasteric reflex หาย → torsion จาก bell-clapper deformity (tunica vaginalis ยึดสูง) ผ่าตัดด่วน fix สองข้าง""","""ระหว่าง herniotomy เปิด external spermatic fascia แยก cremaster แล้วพบถุง hernia anteromedial ต่อ vas และ vessels ใน internal spermatic fascia"""]
Q["6"]["wrong"]["A"]="""Tunica albuginea เป็นแคปซูลพังผืดของ testis เอง เจริญจาก mesenchyme ของ gonad อยู่ลึกกว่า tunica vaginalis ชั้น visceral · ไม่มีสถานการณ์ใดที่ PV กลายเป็น tunica albuginea เพราะ PV เป็นเยื่อบุช่องท้อง ไม่ใช่พังผืดของอวัยวะ"""
Q["6"]["wrong"]["B"]="""Internal spermatic fascia มาจาก <b>transversalis fascia</b> ที่ deep ring ห่ออยู่นอก PV — ต้องเปิดชั้นนี้เพื่อหาถุง · ไม่มีสถานการณ์ใดที่ PV กลายเป็น internal spermatic fascia เพราะ PV เป็น peritoneum คนละชั้นกับ fascia ผนังท้อง"""
Q["6"]["wrong"]["D"]="""Dartos เป็น superficial fascia ต่อจาก Scarpa/ Colles fascia มีกล้ามเนื้อเรียบ — ใช้ทำ subdartos pouch ใน orchidopexy · ไม่มีสถานการณ์ใดที่ PV กลายเป็น dartos เพราะ dartos เป็นชั้นตื้นสุดใต้ผิวหนัง ไม่เกี่ยวกับ peritoneum"""
Q["6"]["wrong"]["E"]="""Cremaster มาจาก <b>internal oblique</b> ห่อ cord ชั้นกลาง ทำหน้าที่ดึง testis ขึ้น · ไม่มีสถานการณ์ใดที่ PV กลายเป็น cremasteric fascia เพราะ cremaster เป็นอนุพันธ์ของกล้ามเนื้อผนังท้อง ไม่ใช่ peritoneum"""
Q["7"]["interp"]="""เด็กชาย 3 ปี ผ่าตัดพบถุงออกทาง deep inguinal ring = indirect hernia → ถามตำแหน่งเทียบกับ inferior epigastric vessels (IEV) ต้องรู้ว่า IEV แบ่ง indirect (deep ring) กับ direct (Hesselbach's triangle)"""
Q["7"]["opinion"]="""เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 7 ระบุ indirect ออก deep ring lateral ต่อ IEV และ direct ผ่าน Hesselbach's triangle medial ต่อ IEV (ไฟล์ 78 ไฮไลต์) ตรงกับ Sabiston 2022 · ตรวจร่างกายแยกสองชนิดได้ไม่แม่น ยืนยันด้วยตำแหน่งเทียบ IEV ขณะผ่าตัด"""
Q["7"]["variants"]=["""ผ่าตัดเปิดเด็กชาย 2 ปี เลาะถุงขึ้นจนเห็น IEV อยู่ medial ของคอถุงพอดี → ถึง deep ring แล้ว ผูกตัดถุงตรงนี้ = high ligation""",Q["7"]["variants"][1],Q["7"]["variants"][2]]
Q["7"]["wrong"]["B"]="""Medial ต่อ IEV คือ direct hernia ที่ดันผ่าน Hesselbach's triangle ไม่ได้ออกทาง deep ring · จะถูกถ้าชาย 65 ปีส่องกล้องแบบ TEP แล้วพบ defect ที่ผนังหลังเหนือ inguinal ligament ด้านในของ lateral umbilical fold ส่วน deep ring ปิดสนิท"""
Q["7"]["wrong"]["C"]="""คร่อมสองฝั่ง IEV คือ pantaloon hernia ที่มีถุง indirect และ direct พร้อมกันข้างเดียว พบในผู้ใหญ่ · จะถูกถ้าชาย 55 ปีผ่าตัดเปิดแล้วพบถุงสองถุงข้างเดียวกันเชื่อมกันเป็นรูปกางเกง โดยมี IEV พาดอยู่ตรงกลาง"""
Q["7"]["wrong"]["D"]="""ด้านหน้าหลอดเลือดพอดีไม่ใช่ทางออกของ hernia ใด — ถุงที่ดันออกต้องเบี่ยงไป lateral (indirect) หรือ medial (direct) · ไม่มีสถานการณ์ใดที่ถุงไส้เลื่อนขาหนีบโผล่ตรงหน้า IEV พอดี เพราะหลอดเลือดเป็นแนวแบ่งที่ถุงต้องอ้อม"""
Q["7"]["wrong"]["E"]="""ใต้ inguinal ligament คือทางของ femoral hernia ผ่าน femoral canal medial ต่อ femoral vein · จะถูกถ้าหญิง 60 ปีส่องกล้องแล้วพบ defect ใต้ iliopubic tract medial ต่อ external iliac vein มีไขมันยื่นลงไปในรู"""
Q["8"]["interp"]="""เด็กชายเคยทำ herniotomy มีก้อนซ้ำ ผ่าตัดพบถุงเดิมผูกดี ก้อนคอกว้างโผล่ผนังหลัง medial ต่อ IEV = direct hernia → ถามข้อที่ผิด (EXCEPT) ต้องแยก direct จาก indirect โดยเฉพาะการลงถุงอัณฑะ"""
Q["8"]["why"]=_rr(Q["8"]["why"],[("และไม่ได้วิ่งในชั้น internal spermatic fascia ร่วมกับ cord จึง","และไม่วิ่งร่วมกับ cord จึง"),("(อย่างมากโผล่ถึง superficial ring ก้อนใหญ่มากจึงลงได้น้อยมาก)","(ก้อนใหญ่มากจึงลงได้น้อยมาก)"),("connective tissue disease (Ehlers–Danlos, Marfan)","connective tissue disease"),(" (เช่น McVay หรือ laparoscopic repair)",""),("ในเด็ก (~1%) ส่วนใหญ่ยังเป็น indirect จากถุงผูกไม่สูงพอหรือหลุด","ในเด็กส่วนใหญ่ยังเป็น indirect")])
Q["8"]["trap"]="""'เด็ก + เคยผ่า hernia' ล่อให้คิดว่าเป็น indirect เกิดซ้ำ หรือเลือก C เพราะคิดว่าเด็กไม่มี acquired defect — ถุงเดิมผูกดี ก้อนโผล่ medial ต่อ IEV = direct จากผนังหลังบาดเจ็บ · ข้อผิดคือ 'ลงถุงอัณฑะบ่อย' ซึ่งเป็นของ indirect"""
Q["8"]["opinion"]="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ตารางสไลด์หน้า 7 เขียน direct 'Cannot descend into scrotum' ลายมือไฟล์ 79 วงคำ Cannot · direct ใหญ่มากในผู้ใหญ่ลงถุงได้บ้างแต่น้อยมาก (Sabiston 2022) ช้อยใช้ 'commonly' จึงผิดชัดโดยไม่ต้องอาศัยคำว่า Cannot"""
Q["8"]["wrong"]["A"]="""ข้อความถูก: direct hernia ดันผ่าน Hesselbach's triangle (IEV ด้าน lateral · ขอบนอก rectus ด้าน medial · inguinal ligament ด้านล่าง) ผนังหลังมีเพียง transversalis fascia จึงอ่อนที่สุดของ inguinal floor ตรงกับที่ผ่าตัดพบในโจทย์"""
Q["6"]["variants"]=["""ทารกชาย 3 เดือน ถุงอัณฑะขวาบวมน้ำ ส่องไฟผ่าน ขนาดคงที่ คลำ cord เหนือก้อนปกติ → noncommunicating hydrocele ส่วนใหญ่ยุบเองใน 1–2 ปี""","""เด็กชาย 14 ปีปวดอัณฑะเฉียบพลัน testis วางแนวขวาง cremasteric reflex หาย → torsion จาก bell-clapper deformity (tunica vaginalis ยึดสูง) ผ่าตัดด่วน fix สองข้าง""","""ระหว่าง herniotomy เปิด external spermatic fascia แยก cremaster พบถุง hernia anteromedial ต่อ vas และ vessels"""]
Q["9"]["interp"]="""ทารกชาย 4 เดือน ก้อนขาหนีบลงถุงอัณฑะ ไม่เจ็บ โผล่ตอนร้อง หายตอนหลับ คลำเหนือก้อนไม่ได้ ดันกลับได้มี gurgle testis ปกติ → ถามวินิจฉัย ต้องแยกไส้เลื่อนจาก hydrocele และ testis ที่เคลื่อน"""
Q["9"]["why"]=_rr(Q["9"]["why"],[("(ร้อง เบ่ง ไอ) และยุบเมื่อหลับ เพราะลำไส้หรือ omentum เลื่อนเข้าออกตาม patent processus vaginalis ซึ่งต่อเนื่องถึงถุงอัณฑะ","(ร้อง เบ่ง) ยุบเมื่อหลับ เพราะลำไส้เลื่อนเข้าออกตาม patent processus vaginalis"),(" (ก้อนต่อขึ้นไปถึง deep ring)",""),("ถ้าตรวจวันนั้นไม่เห็นก้อนให้ดู<b>รูปจากมือถือพ่อแม่</b>หรือคลำ silk glove sign","ไม่เห็นก้อนให้ดู<b>รูปจากมือถือพ่อแม่</b>"),("เพราะลำไส้ทารกผนังบางก็โปร่งแสงได้","เพราะลำไส้ทารกโปร่งแสงได้"),(" · reducible hernia ไม่ใช่ emergency แต่ต้องนัดผ่าตัดเร็ว","")])
Q["9"]["opinion"]="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 9 ให้ asymptomatic intermittent inguinal and/or scrotal bulge ลายมือไฟล์ 79 เสริม 'ก้อนเป็นๆหายๆ เป็นตอนร้อง' กับ 'get above mass ไม่ได้' และหน้า 8 bulge สัมพันธ์กับการร้อง ตรงกับ AAP 2023 และ Holcomb 2020"""
Q["9"]["variants"]=["""เด็กหญิง 3 ปีก้อนขาหนีบซ้ายโผล่เวลาเบ่ง ยุบเมื่อนอน → indirect hernia ผ่าน canal of Nuck ตรวจ gonad ในถุงขณะผ่าตัด""","""ทารกชาย 6 สัปดาห์ก้อนขาหนีบแข็ง ดันไม่กลับ อาเจียนเขียว ผิวแดง → strangulated hernia ไม่ลอง taxis ผ่าตัดฉุกเฉิน""","""เด็กชาย 5 ปีก้อนขาหนีบแข็งกดเจ็บ มีไข้ แผลติดเชื้อที่เท้าข้างเดียวกัน ขนาดไม่เปลี่ยนตามการร้อง → inguinal lymphadenitis""","""เด็กชาย 1 ปีก้อนขาหนีบขวาเป็น ๆ หาย ๆ ร่วมกับถุงอัณฑะขวาว่างตลอด → hernia ร่วม UDT ทำ herniotomy พร้อม orchidopexy"""]
Q["9"]["wrong"]["A"]="""Communicating hydrocele = PPV รูเล็กผ่านแต่น้ำ ก้อนโตระหว่างวัน (เช้าเล็ก เย็นใหญ่) ดันกลับทันทีไม่ได้ ไม่มี gurgle · จะถูกถ้าทารกชาย 8 เดือนถุงอัณฑะขวาบวมใส ตื่นเช้าแทบยุบ ตกเย็นตึงขึ้นทุกวัน กดไม่ยุบทันที คลำ cord ปกติเหนือก้อน"""
Q["9"]["wrong"]["B"]="""Retractile testis คือ testis ที่ cremaster ดึงขึ้นขาหนีบชั่วคราว ถุงจะว่าง ไม่ใช่ก้อนเพิ่มขณะ testis อยู่ในถุง · จะถูกถ้าเด็กชาย 4 ปีที่แม่เห็นถุงอัณฑะขวาว่างบางครั้ง ตรวจพบ testis ที่ขาหนีบ ดึงลงถุงได้และค้างอยู่หลังปล่อยมือ"""
Q["9"]["wrong"]["C"]="""Hydrocele of the cord เป็นถุงน้ำปิดสองปลายตาม cord ขนาดคงที่ ไม่โผล่ตามการร้อง คลำเหนือก้อนได้ · จะถูกถ้าเด็กชาย 2 ปีมีก้อนรูปไข่ตึงขนาดคงที่ในขาหนีบเหนือ testis ส่องไฟผ่าน คลำ cord ปกติเหนือก้อนได้ และก้อนเลื่อนลงเมื่อดึง testis"""
Q["9"]["wrong"]["D"]="""Direct hernia ดันผ่าน Hesselbach's triangle medial ต่อ IEV จากผนังหลังอ่อนแอแบบ acquired ไม่ลงถุงอัณฑะ ในทารกแทบไม่พบ · จะถูกถ้าชาย 80 ปี BPH ต้องเบ่งปัสสาวะ มีก้อนกลมที่ขาหนีบสองข้างโผล่เมื่อยืน ไม่ลงถุงอัณฑะ ยุบทันทีเมื่อนอน"""
Q["10"]["interp"]="""ทารกชาย 10 เดือน พ่อแม่เห็นก้อนขาหนีบลงถุงอัณฑะเวลาร้องและมีรูปถ่ายชัด แต่ตรวจวันนี้ไม่เจอ → ถาม next step ต้องใช้หลักว่า inguinal hernia วินิจฉัยจาก history + PE (รวมรูปจากพ่อแม่) และไม่ปิดเอง"""
Q["10"]["why"]=_rr(Q["10"]["why"],[(" (เด็กสงบ ความดันท้องไม่สูง)",""),("ข้อมูลในทารกพบว่ารอผ่าตัดนานเกิน 14 วัน ความเสี่ยง incarceration เพิ่มราว 2 เท่า","ทารกที่รอเกิน 14 วันเสี่ยง incarceration ~2 เท่า"),("(ผลลบไม่ตัดโรค ใช้เมื่อประวัติไม่ชัด)","(ใช้เมื่อประวัติไม่ชัด)"),("laparoscopic (เช่น LPEC) ซึ่ง","laparoscopic ซึ่ง")])
Q["10"]["opinion"]="""เห็นด้วยกับคำตอบ A ความมั่นใจปานกลาง-สูง — สไลด์หน้า 9 'Diagnosis based on history and physical examination' ลายมือไฟล์ 79 'ไม่ต้องส่ง Lab.' ตรงกับ AAP 2023 · ประวัติคลุมเครือจึงค่อยนัดตรวจซ้ำหรือ US · preterm ใน NICU เป็นอีกกรณี (HIP trial 2024)"""
Q["10"]["variants"]=["""ทารกคลอด 28 สัปดาห์ใน NICU มี reducible hernia ใกล้ discharge → HIP trial 2024: ผ่าหลังกลับบ้าน serious adverse events น้อยกว่า""","""ทารกชาย 3 เดือนรอคิวผ่าตัด ก้อนแข็งดันไม่กลับ 2 ชั่วโมง ผิวไม่แดง ท้องไม่อืด → ลอง taxis ลดได้แล้วผ่าตัดภายใน 24–48 ชม.""",Q["10"]["variants"][2]]
Q["10"]["wrong"]["C"]="""รอดูถึงอายุ 2 ปีใช้กับ hydrocele ที่ไม่มี hernia ซึ่ง PV มักปิดเอง — hernia ไม่ปิดเองและเสี่ยง incarceration · จะถูกถ้าทารกชาย 10 เดือนถุงอัณฑะขวาบวมน้ำ ส่องไฟผ่าน ขนาดคงที่ตลอดวัน ไม่มีก้อนขาหนีบ คลำ cord เหนือก้อนได้ปกติ"""
Q["10"]["wrong"]["E"]="""Truss ในเด็กไม่ได้ผล ทำให้ผิวบาดเจ็บ และอาจกด cord หรือลำไส้จนขาดเลือด · ผู้ใหญ่ใช้เฉพาะคนผ่าตัดไม่ได้ · จะถูกถ้าชาย 92 ปีหัวใจล้มเหลวรุนแรงจนดมยาไม่ได้ มี reducible inguinal hernia ไม่สบายเวลาเดิน และปฏิเสธการผ่าตัด"""
Q["9"]["variants"]=["""เด็กหญิง 3 ปีก้อนขาหนีบซ้ายโผล่เวลาเบ่ง → indirect hernia ผ่าน canal of Nuck ตรวจ gonad ในถุงขณะผ่าตัด""","""ทารก 6 สัปดาห์ก้อนขาหนีบแข็ง ดันไม่กลับ อาเจียนเขียว → strangulated hernia ผ่าตัดฉุกเฉิน ไม่ลอง taxis""","""เด็กชาย 5 ปีก้อนขาหนีบกดเจ็บ มีไข้ แผลที่เท้าข้างเดียวกัน ไม่เปลี่ยนตามการร้อง → inguinal lymphadenitis""","""เด็กชาย 1 ปีก้อนขาหนีบเป็น ๆ หาย ๆ ร่วมกับถุงอัณฑะข้างนั้นว่าง → hernia ร่วม UDT ทำ herniotomy + orchidopexy"""]
save(Q, OUT)
