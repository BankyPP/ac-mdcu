import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l29_common import mk, save
OUT='parts/fill/l29_r10.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}
G_LM="Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Lymphatic malformations; ISSVA Classification of Vascular Anomalies (2018)"
G_TT="Thomas J et al. Identification and Management of Ankyloglossia and Its Effect on Breastfeeding in Infants: Clinical Report. Pediatrics 2024 (AAP); Messner AH et al. Clinical Consensus Statement: Ankyloglossia in Children. Otolaryngol Head Neck Surg 2020 (AAO-HNS); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020)"

mk(Q, 91, [37],
 stem="A 2-month-old boy has had a soft, painless swelling in the left posterior triangle of the neck since birth, extending over the clavicle toward the axilla. It is compressible, nontender, and transilluminates brightly. He feeds and breathes normally. What is the most likely diagnosis?",
 opts=["Second branchial cleft cyst","Cystic hygroma","Thyroglossal duct cyst","Deep infantile hemangioma","Sternocleidomastoid tumor of infancy"],
 interp="ทารก 2 เดือน ก้อนนิ่มไม่เจ็บตั้งแต่เกิดที่ posterior triangle ลามข้าม clavicle ไปทางรักแร้ กดยุบ ส่องไฟผ่าน → ถามวินิจฉัย ต้องใช้ตำแหน่ง + ลักษณะถุงน้ำที่ส่องไฟผ่านแยกก้อนที่คอทารก",
 why="Cystic hygroma คือ <b>lymphatic malformation ชนิดถุงน้ำ</b> = subtype ที่พบบ่อยที่สุดของ lymphangioma เกิดจาก<b>ถุงน้ำเหลืองตัวอ่อนเชื่อมกับหลอดเลือดดำไม่สำเร็จ</b> น้ำเหลืองจึงคั่งเป็นถุง ตำแหน่งจึงอยู่ที่จุดรวมน้ำเหลือง-หลอดเลือดดำ: <b>posterior triangle ของคอ (~75%)</b> รองลงมาคือ<b>รักแร้ (~20%)</b> และลามข้าม clavicle ได้ · ลักษณะเด่น: ก้อน<b>ใหญ่ นิ่ม กดยุบ ขอบไม่ชัด ไม่เจ็บ</b> ผิวปกติ และ<b>ส่องไฟผ่าน (transillumination)</b> · 50–65% เห็นตั้งแต่แรกเกิด ราว 90% ภายใน 2 ปี · โตขึ้นทันทีได้เมื่อมีเลือดออกในถุงหรือติดเชื้อ · ยืนยันด้วย US (ถุงหลายช่องมีผนังกั้น ไม่มี flow ในถุง) แล้ว MRI ดูขอบเขตก่อนรักษา · สไลด์หน้า 37 <b>\"commonly occur at the posterior triangle of the neck\"</b> และ <b>\"A large, diffuse, and painless lump at the neck, clavicle, and/or axillary regions\"</b>",
 wrong={
 "A":"Second branchial cleft cyst อยู่<b>ขอบหน้าของ sternocleidomastoid</b> มักโผล่ในเด็กโตหลังติดเชื้อทางเดินหายใจ ก้อนเดี่ยวขอบชัด ไม่ลามรักแร้ · จะถูกถ้าเด็ก 8 ปีมีก้อนกลมขอบชัดที่ขอบหน้า SCM ระดับมุมขากรรไกร โตขึ้นหลังเป็นหวัด",
 "C":"Thyroglossal duct cyst อยู่<b>แนวกลางคอ</b>ระดับ hyoid และ<b>เลื่อนขึ้นเมื่อแลบลิ้นหรือกลืน</b>เพราะยึดกับ tract ที่ผ่าน hyoid — ไม่อยู่ posterior triangle และไม่ลามรักแร้ · จะถูกถ้าเด็ก 4 ปีมีก้อนกลมกลางคอใต้ hyoid ที่เลื่อนขึ้นเมื่อแลบลิ้น",
 "D":"Deep infantile hemangioma เป็นเนื้องอกหลอดเลือด มักไม่เห็นตอนเกิดแล้ว<b>โตเร็วช่วง 1–3 เดือนแรก</b> ก้อนอุ่น ผิวอมฟ้า Doppler มี flow สูง และ<b>ไม่ส่องไฟผ่าน</b> · จะถูกถ้าทารก 6 สัปดาห์มีก้อนอุ่นสีอมฟ้าหน้าหูที่ไม่เห็นตอนเกิดแต่โตเร็ว",
 "E":"Fibromatosis colli เป็นก้อน<b>แข็งในกล้าม SCM</b> พบช่วง 2–4 สัปดาห์หลังคลอด สัมพันธ์กับคลอดยาก ร่วมกับ<b>คอเอียง (torticollis)</b> และไม่ส่องไฟผ่าน · จะถูกถ้าทารก 3 สัปดาห์คลอดท่าก้นมีก้อนแข็งในกล้าม SCM ขวา ศีรษะเอียงขวาหน้าหันซ้าย"},
 trap="เห็นก้อนคอทารกแล้วนึกถึง branchial cyst หรือ hemangioma ก่อน — ตัวแยกคือตำแหน่ง posterior triangle ลามรักแร้ + นิ่ม กดยุบ ส่องไฟผ่าน = cystic hygroma · branchial อยู่ขอบหน้า SCM · TGDC อยู่กลางคอ",
 summary=["<b>ก้อนนิ่ม ไม่เจ็บ posterior triangle ± รักแร้ ส่องไฟผ่าน ในทารก = cystic hygroma</b>",
  "= lymphatic malformation ชนิดถุงน้ำ · M/C subtype ของ lymphangioma — ลายมือไฟล์ 79 \"M/C\" และ \"= lymphatic malformation\"",
  "กลไก: ถุงน้ำเหลืองเชื่อมหลอดเลือดดำไม่สำเร็จ → น้ำเหลืองคั่งเป็นถุง",
  "ตำแหน่ง: คอ ~75% (posterior triangle) · รักแร้ ~20% · ข้าม clavicle ได้",
  "50–65% เห็นตั้งแต่เกิด · ~90% ภายใน 2 ปี · โตทันทีเมื่อเลือดออกหรือติดเชื้อ",
  "แยก: branchial = ขอบหน้า SCM · TGDC = กลางคอเลื่อนตามลิ้น · hemangioma = อุ่น โตเร็ว ไม่ส่องไฟผ่าน · SCM tumor = แข็งในกล้าม + torticollis",
  "ยืนยัน US + MRI · nuchal cystic hygroma ก่อนคลอดสัมพันธ์กับ Turner และ trisomy 21"],
 opinion="เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ลักษณะก้อนและการส่องไฟผ่านตรงสไลด์หน้า 37 และ Holcomb and Ashcraft 7e (2020) · ISSVA (2018) เรียก macrocystic lymphatic malformation แทน cystic hygroma เพราะไม่ใช่เนื้องอก ตรงลายมือไฟล์ 79 \"= lymphatic malformation\"",
 mnemonic="<b>'หลังคอ นิ่ม ใส ไหลถึงรักแร้'</b> = cystic hygroma",
 guide=G_LM+"; Sabiston Textbook of Surgery 21st ed. (2022) — Pediatric surgery",
 variants=["ทารกก้อนคอนิ่มที่ขนาดคงที่มานาน แล้วโตเร็วใน 1 วัน ตึง ไม่ส่องไฟผ่าน ไม่มีไข้ → เลือดออกในถุง lymphatic malformation",
  "ทารกในครรภ์ 12 สัปดาห์ US พบ nuchal cystic hygroma มีผนังกั้น → ส่งตรวจโครโมโซมหา Turner และ trisomy 21",
  "เด็ก 3 ปีมี lymphatic malformation ที่คอ บวมแดงร้อนเจ็บหลังเป็นหวัด → ติดเชื้อในถุง ให้ antibiotic ให้สงบก่อนรักษาตัวก้อน"])

mk(Q, 92, [37],
 stem="A 3-week-old girl has had a large, soft, transilluminating mass in the right posterior neck and supraclavicular fossa since birth. Over two days the mass enlarges toward the midline, and she develops inspiratory stridor with suprasternal retractions. Which mechanism best explains this presentation?",
 opts=["Infected thyroglossal duct remnant obstructing the tongue base","Proliferating subglottic capillary endothelium narrowing the airway","Softened supraglottic cartilage collapsing during inspiration","Failed lymphatic-venous connection with cysts compressing airway","Fibrosis within the sternocleidomastoid after birth trauma"],
 interp="ทารก 3 สัปดาห์ ก้อนนิ่มส่องไฟผ่านที่ posterior neck ตั้งแต่เกิด โตขึ้นแล้วมี stridor + retraction → ถามกลไกที่อธิบายทั้งก้อนและอาการ ต้องรู้ pathophysiology ของ cystic hygroma และ compressive symptom",
 why="ก้อนนิ่มส่องไฟผ่านที่ posterior triangle ตั้งแต่เกิด = <b>cystic hygroma</b> · กลไก: ถุงน้ำเหลืองตัวอ่อน (jugular lymph sac) <b>เชื่อมกับ internal jugular vein ไม่สำเร็จ</b> น้ำเหลืองระบายไม่ได้จึง<b>คั่งเป็นถุงหลายช่อง</b> แทรกไปตามช่องเนื้อเยื่อโดยไม่มีแคปซูล · ก้อนโตขึ้นจากน้ำเหลืองสะสม เลือดออก หรือติดเชื้อ แล้ว<b>กดเบียดหลอดลมและคอหอยจากภายนอก</b> หรือลามเข้า floor of mouth, tongue base, mediastinum → <b>stridor หายใจลำบาก กลืนลำบาก</b> · stridor = <b>airway emergency</b>: <b>ยึดทางเดินหายใจก่อน</b> (intubation โดยทีมที่พร้อม หรือ tracheostomy) แล้วจึง MRI ดูขอบเขตและรักษาตัวก้อน · รายที่รู้ก่อนคลอดว่าก้อนใหญ่กด airway → คลอดแบบ <b>EXIT procedure</b> · สไลด์หน้า 37 <b>\"failure of communication -&gt; lymphatic accumulation\"</b> และลายมือไฟล์ 79 <b>\"e.g. stridor เบียด airway\"</b>",
 wrong={
 "A":"Thyroglossal duct cyst ที่<b>โคนลิ้น (lingual TGDC)</b> ทำให้ทารก stridor ได้จริง แต่อยู่แนวกลางในช่องปาก ไม่ใช่ก้อนส่องไฟผ่านที่ posterior triangle · จะถูกถ้าทารก 1 เดือน stridor ดูดนมลำบาก ส่องกล้องพบถุงกลมที่ vallecula คอภายนอกปกติ",
 "B":"Subglottic hemangioma จาก endothelium แบ่งตัว ทำให้ <b>biphasic stridor</b> ช่วง 6–12 สัปดาห์ มักมี hemangioma ที่ผิว<b>บริเวณเครา</b> — ไม่มีก้อนส่องไฟผ่านที่คอ · จะถูกถ้าทารก 8 สัปดาห์ stridor มากขึ้น มีปานแดงนูนที่คางและริมฝีปากล่าง",
 "C":"Laryngomalacia: supraglottic cartilage นิ่ม ยุบเข้าเมื่อหายใจเข้า เป็น<b>สาเหตุ stridor ที่พบบ่อยที่สุดในทารก</b> — ไม่มีก้อนที่คอ · จะถูกถ้าทารก 3 สัปดาห์ inspiratory stridor ดังขึ้นเวลานอนหงายและดูดนม ตรวจคอไม่พบก้อน น้ำหนักขึ้นดี",
 "E":"Fibromatosis colli เป็นพังผืดในกล้าม SCM หลังคลอดยาก ก้อนแข็ง ไม่ส่องไฟผ่าน อาการเด่นคือ<b>คอเอียง</b> ไม่กด airway จน stridor · จะถูกถ้าทารก 3 สัปดาห์คลอดด้วยคีม มีก้อนแข็งในกล้าม SCM ซ้าย ศีรษะเอียงซ้ายหน้าหันขวา คลำคอส่วนอื่นปกติ"},
 trap="เห็น stridor ในทารกแล้วนึก laryngomalacia (พบบ่อยสุด) หรือ subglottic hemangioma — ตัวแยกคือก้อนนิ่มส่องไฟผ่านที่คอซึ่งโตพร้อมอาการ = cystic hygroma กดเบียด airway จากภายนอก",
 summary=["<b>Cystic hygroma: lymph sac เชื่อมหลอดเลือดดำไม่สำเร็จ → น้ำเหลืองคั่ง → ถุงโตกด airway</b>",
  "ลายมือไฟล์ 79 \"lymph. vein join ผิด\" · สไลด์หน้า 37 \"Compressive symptoms\"",
  "ถุงแทรกตามช่องเนื้อเยื่อ ไม่มีแคปซูล → ลาม floor of mouth, tongue base, mediastinum ได้",
  "โตเร็วเมื่อ: เลือดออกในถุง · ติดเชื้อ (มักตามหลังหวัด)",
  "Stridor = airway emergency → ยึด airway ก่อน (intubation หรือ tracheostomy) แล้วจึง MRI และรักษาก้อน",
  "รู้ก่อนคลอดว่าก้อนใหญ่กด airway → EXIT procedure",
  "Stridor ทารกที่ไม่มีก้อน: laryngomalacia (พบบ่อยสุด) · subglottic hemangioma (biphasic + ปานบริเวณเครา)"],
 opinion="เห็นด้วยกับคำตอบ D ความมั่นใจสูง — กลไกตรงสไลด์หน้า 37 และลายมือไฟล์ 79 ระบุ stridor จากการเบียด airway · Holcomb and Ashcraft 7e (2020) เน้นยึด airway ก่อนรักษาตัวก้อน ซึ่งสไลด์เขียนเพียง \"Compressive symptoms\" ไม่ได้บอกลำดับการจัดการ",
 mnemonic="<b>'ท่อไม่ต่อ น้ำเหลืองค้าง ถุงโต เบียดทางหายใจ'</b>",
 guide=G_LM+"; Elluru RG et al. Lymphatic malformations: diagnosis and management. Semin Pediatr Surg 2014;23:178–185",
 variants=["ทารกในครรภ์ US พบ lymphatic malformation ใหญ่ล้อมหลอดลม → วางแผนคลอดแบบ EXIT ยึด airway ขณะยังได้ออกซิเจนจากรก",
  "เด็ก 2 ปี lymphatic malformation ที่คอ ก้อนบวมแดงเจ็บหลังเป็นหวัด หายใจปกติ → ติดเชื้อในถุง ให้ IV antibiotic รอสงบก่อน sclerotherapy",
  "ทารก cystic hygroma ลามเข้า floor of mouth ลิ้นยื่นปิดปากไม่ได้ → ประเมิน airway และการกิน อาจต้อง tracheostomy ร่วมกับ gastrostomy"])
save(Q, OUT)

mk(Q, 93, [38],
 stem="A 2-year-old girl has had a soft, painless left neck mass since infancy. MRI shows several thin-walled cysts up to 3 cm with fluid-fluid levels, wrapped around the carotid sheath, without solid enhancement. She breathes and feeds normally. What is the preferred initial treatment?",
 opts=["Observation until spontaneous involution by school age","Complete surgical excision as the first procedure","Intralesional sclerotherapy","Oral sirolimus as first-line medical therapy","Oral propranolol to induce involution"],
 interp="เด็ก 2 ปี ก้อนคอนิ่ม MRI ถุงผนังบางถึง 3 ซม. ล้อม carotid sheath ไม่มี solid หายใจปกติ → macrocystic lymphatic malformation → ถามการรักษาแรก ต้องรู้ว่าชนิดนี้ตอบดีต่อ sclerotherapy",
 why="ถุง &gt;1 cm ไม่มี solid = <b>macrocystic lymphatic malformation</b> · การรักษาแรกที่นิยมคือ<b>intralesional sclerotherapy</b>: ดูดน้ำในถุงออกภายใต้ US หรือ fluoroscopy แล้วฉีด sclerosant ให้ endothelium อักเสบ ผนังถุงยึดติดและฝ่อ · ยา: <b>OK-432 (picibanil)</b> · <b>bleomycin</b> (ระวัง pulmonary fibrosis ตาม cumulative dose แม้พบน้อย) · <b>doxycycline</b> · ethanol · macrocystic ตอบสนองดีราว 80% ขึ้นไป ส่วน microcystic ตอบสนองน้อย · เหนือกว่าผ่าตัดเพราะก้อนแทรกรอบ carotid sheath การตัดออกหมด<b>เสี่ยงบาดเจ็บ vagus, hypoglossal, marginal mandibular nerve</b> และกลับเป็นซ้ำ · ผ่าตัดเก็บไว้สำหรับก้อนเล็กขอบเขตชัด หรือส่วนที่เหลือหลังฉีดยา · สไลด์หน้า 38 <b>\"Sclerosing agent\"</b> และลายมือไฟล์ 79 <b>\"esp. macrocystic\"</b>",
 wrong={
 "A":"Lymphatic malformation <b>ยุบเองพบไม่บ่อย</b> ไม่หายตามอายุ และเสี่ยงติดเชื้อ เลือดออก · ยุบเองตามอายุเป็นธรรมชาติของ infantile hemangioma · จะถูกถ้าเด็ก 2 ปีมี infantile hemangioma เล็กที่ต้นแขน ไม่มีแผล เริ่มสีจางและแบนลง",
 "B":"ผ่าตัดเคยเป็นมาตรฐาน แต่ก้อนแทรกรอบ carotid sheath ตัดหมดยาก เสี่ยงบาดเจ็บเส้นประสาทและกลับเป็นซ้ำ · จะถูกถ้าเด็ก 5 ปีมี macrocystic lymphatic malformation ถุงเดียว 3 cm ใต้ผิวหนังขอบเขตชัด ไม่แทรกโครงสร้างสำคัญ",
 "D":"Sirolimus (mTOR inhibitor) ใช้กับ <b>microcystic หรือรายซับซ้อน</b>ที่ฉีดยาหรือผ่าไม่ได้ — ไม่ใช่ first-line ของ macrocystic · จะถูกถ้าเด็ก 2 ปีมี microcystic lymphatic malformation ทั่วลิ้นและ floor of mouth เลือดออกซ้ำ",
 "E":"Propranolol เป็น first-line ของ <b>infantile hemangioma</b> ที่ต้องรักษา ออกฤทธิ์ต่อ endothelium ที่กำลังแบ่งตัว ไม่มีผลต่อ lymphatic malformation · จะถูกถ้าทารก 2 เดือนมี infantile hemangioma ที่เปลือกตาบนกำลังโตจนบังการมองเห็น"},
 trap="เห็น 'ผ่าออกให้หมด' แล้วคิดว่า definitive กว่า หรือคิดว่ายุบเองแบบ hemangioma — macrocystic ตอบดีต่อ sclerotherapy · ผ่าตัดเสี่ยงเส้นประสาทและกลับเป็นซ้ำ · sirolimus ไว้สำหรับ microcystic หรือรายซับซ้อน",
 summary=["<b>Macrocystic lymphatic malformation (ถุง &gt;1 cm) → first-line = intralesional sclerotherapy</b>",
  "Sclerosant: OK-432 · bleomycin (ลายมือไฟล์ 79 \"S/E chemo.\") · doxycycline (\"ABX.\") · ethanol",
  "Macro ตอบสนองดี ~80% ขึ้นไป · micro ตอบสนองน้อย → พิจารณา sirolimus",
  "ผ่าตัด: ก้อนเล็กขอบเขตชัด หรือส่วนที่เหลือหลังฉีดยา · เสี่ยงบาดเจ็บเส้นประสาท กลับเป็นซ้ำ",
  "Observation: ก้อนเล็กไม่มีอาการ — ยุบเองพบไม่บ่อย มักหลังติดเชื้อหรือเลือดออก",
  "ก่อนรักษาก้อน: มี stridor ยึด airway ก่อน · ติดเชื้อรักษาให้สงบก่อน",
  "สไลด์หน้า 38 Treatment: Observation · Surgical removal · Sclerosing agent (Bleomycin, Doxycycline, OK-432)"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 38 ให้ sclerosing agent และลายมือทั้งสองไฟล์ระบุว่าใช้ใน macrocystic (79 \"esp. macrocystic\" · 78 \"ใน macrocystic\") ตรง Holcomb and Ashcraft 7e (2020) · สไลด์ไม่มี sirolimus ทางเลือกหลักปัจจุบันของ microcystic",
 mnemonic="<b>'Macro = ฉีดให้ฝ่อ · Micro = mTOR'</b>",
 guide=G_LM+"; Cronan JC et al. The role of interventional radiologists in the treatment of congenital lymphatic malformations. Semin Intervent Radiol 2020;37:285–294",
 variants=["เด็ก 4 ปี microcystic lymphatic malformation ทั่วแก้มและลิ้น เลือดออกในถุงซ้ำ → oral sirolimus",
  "เด็กที่ได้ bleomycin sclerotherapy หลายรอบ → ติดตาม cumulative dose เพราะเสี่ยง pulmonary fibrosis",
  "เด็ก lymphatic malformation คอที่ฉีดยาแล้วเหลือพังผืดก้อนเล็กขอบชัด → ผ่าตัดเอาส่วนที่เหลือออก"])

mk(Q, 94, [38],
 stem="A 1-year-old boy's neck lymphatic malformation contains only cysts measuring 2–3 cm on ultrasound. How is it classified?",
 opts=["Macrocystic","Microcystic","Mixed macrocystic and microcystic","Venous malformation","Generalized lymphatic anomaly"],
 interp="เด็ก 1 ปี lymphatic malformation ที่คอ ทุกถุงขนาด 2–3 ซม. → ถามการแบ่งชนิด ต้องรู้เกณฑ์ขนาดถุงของ macrocystic (&gt;1 cm) ซึ่งเป็นตัวกำหนดการรักษา",
 why="Lymphatic malformation (cystic hygroma) แบ่งตาม<b>ขนาดถุงแต่ละถุง</b>เป็น 3 ชนิด: <b>macrocystic</b> (ถุง &gt;1 cm — บางตำราใช้ ≥2 cm แต่ถุง 2–3 cm เข้าเกณฑ์ทั้งสองแบบ) · <b>microcystic</b> (ถุงเล็กกว่าเกณฑ์ เป็นเนื้อฟองน้ำแทรกเนื้อเยื่อ ผิวอาจมีตุ่มใส) · <b>mixed/combined</b> (มีทั้งสองแบบ) · ต้องแยกเพราะ<b>ชนิดบอกการรักษา</b>: macrocystic ดูดน้ำแล้วฉีด sclerosant ได้ผลดี · microcystic ฉีดเข้าถุงเล็กยาก ตอบสนองน้อย มักใช้ sirolimus หรือผ่าตัดบางส่วน · mixed รักษาส่วน macro ด้วย sclerotherapy ก่อน · แยกชนิดด้วย <b>US</b> (ถุงน้ำมีผนังกั้น ไม่มี flow) และ <b>MRI</b> (T2 สว่าง จับสีเฉพาะผนังกั้น) · สไลด์หน้า 38 <b>\"Macrocystic (diameter &gt; 1cm)\"</b> และลายมือไฟล์ 79 <b>\"// บอก Tx.\"</b>",
 wrong={
 "B":"Microcystic = ถุงเล็กกว่า 1 cm แทรกเนื้อเยื่อเป็นฟองน้ำ ฉีดยาเข้าถุงยาก — ผู้ป่วยในโจทย์ถุงทุกถุง 2–3 cm จึงไม่ใช่ · จะถูกถ้าเด็ก 1 ปีมี lymphatic malformation ที่แก้มเนื้อนุ่มแน่น US เห็นถุงเล็ก 2–5 mm จำนวนมาก ไม่มีถุงเกิน 1 cm",
 "C":"Mixed ต้องมีทั้งถุงใหญ่ &gt;1 cm และถุงเล็กในก้อนเดียว — โจทย์ระบุมีแต่ถุง 2–3 cm · จะถูกถ้าเด็ก 1 ปีมี lymphatic malformation ที่คอ US พบถุงใหญ่ 3 cm ส่วนล่าง ร่วมกับเนื้อฟองน้ำถุงเล็ก 3 mm ส่วนบน",
 "D":"Venous malformation สีอมฟ้า โป่งเมื่อก้มหรือเบ่ง มี <b>phlebolith</b> Doppler มี flow ช้า — ไม่ใช่ถุงน้ำเหลือง · จะถูกถ้าเด็ก 1 ปีมีก้อนนิ่มสีอมฟ้าที่คอ โตเมื่อร้องหรือก้มหน้า US พบ phlebolith และช่องหลอดเลือดที่มี flow ช้า",
 "E":"Generalized lymphatic anomaly คือ lymphatic malformation <b>หลายตำแหน่ง</b> ลามถึงกระดูกและช่องอก — ผู้ป่วยในโจทย์มีก้อนเดียวที่คอ · จะถูกถ้าเด็ก 1 ปีมี lymphatic malformation ที่คอร่วมกับ chylothorax และ lytic lesion หลายจุดในกระดูก"},
 trap="เอาขนาดก้อนรวมมาตัดสิน — การแบ่งใช้ขนาดถุงแต่ละถุง · ก้อนใหญ่ที่ประกอบด้วยถุงเล็กทั้งหมดยังเป็น microcystic · ถุงทุกถุง &gt;1 cm = macrocystic",
 summary=["<b>Macrocystic = ถุง &gt;1 cm (บางตำรา ≥2 cm) · microcystic = เล็กกว่า · mixed = มีทั้งสอง</b>",
  "แบ่งตามขนาดถุงแต่ละถุง ไม่ใช่ขนาดก้อนรวม",
  "ชนิดบอกการรักษา — ลายมือไฟล์ 79 \"// บอก Tx.\"",
  "Macro → sclerotherapy ได้ผลดี · micro → ตอบสนองน้อย ใช้ sirolimus หรือผ่าตัดบางส่วน · mixed → ฉีดส่วน macro ก่อน",
  "แยกชนิดด้วย US และ MRI (T2 สว่าง จับสีเฉพาะผนังกั้น)",
  "แยกจาก venous malformation: สีอมฟ้า โป่งเมื่อเบ่ง มี phlebolith"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ถุงทุกถุง 2–3 cm เข้าเกณฑ์ macrocystic ทั้งตามสไลด์หน้า 38 (&gt;1 cm) และตำราที่ใช้ ≥2 cm · Cronan 2020 ระบุว่าเกณฑ์ขนาดยังไม่มีมาตรฐานเดียว (1–2 cm) · ISSVA (2018) ใช้คำ macrocystic, microcystic, mixed cystic",
 mnemonic="<b>'เกิน 1 เซนต์ = Macro'</b> — แบ่งที่ถุง ไม่ใช่ที่ก้อน",
 guide=G_LM+"; Cronan JC et al. Semin Intervent Radiol 2020;37:285–294",
 variants=["เด็ก 6 เดือน lymphatic malformation ที่รักแร้ US พบถุงเดียวขนาด 5 cm ผนังบาง → macrocystic เหมาะ sclerotherapy",
  "เด็ก 3 ปีมีตุ่มใสเล็ก ๆ คล้ายไข่กบที่ลิ้น ซึมน้ำใสปนเลือดเป็นพัก ๆ → microcystic lymphatic malformation ของเยื่อบุ",
  "เด็กที่ส่วนถุงใหญ่ยุบหลังฉีดยา แต่เหลือเนื้อฟองน้ำถุงเล็ก → ส่วน microcystic ที่เหลือ พิจารณา sirolimus หรือผ่าตัด"])

mk(Q, 95, [39],
 stem="A 2-week-old breastfed boy has not regained his birth weight. His mother reports a poor latch, a clicking sound during feeds, and painful, compressed nipples. When he cries, a short, thick band tethers the tongue tip to the floor of the mouth, and the tongue cannot lift to the upper gum. What is the most likely diagnosis?",
 opts=["Submucous cleft palate","Ranula","Macroglossia","Pierre Robin sequence","Ankyloglossia"],
 interp="ทารก 2 สัปดาห์ ดูดนมแม่ไม่ติด มีเสียงคลิก แม่เจ็บหัวนม น้ำหนักยังไม่กลับถึงแรกเกิด + แถบใต้ลิ้นสั้นหนารั้งปลายลิ้น ยกลิ้นไม่ขึ้น → ถามวินิจฉัย ต้องเชื่อมปัญหาดูดนมกับ lingual frenulum",
 why="<b>Ankyloglossia (tongue tie)</b> = <b>lingual frenulum สั้นหรือหนา</b>ยึดใกล้ปลายลิ้น ทำให้ลิ้น<b>ยื่นเลยเหงือกล่างไม่ได้ ยกไม่ถึงเพดาน</b> และปลายลิ้นเว้ารูปหัวใจเมื่อยื่น · พบราว 4–10% ของทารกแรกเกิด เพศชายมากกว่า · การดูดนมแม่ต้องใช้ลิ้นยื่นคลุมเหงือกล่างแล้วทำคลื่นรีดน้ำนม ลิ้นที่ถูกรั้งจึง<b>อมหัวนมไม่ลึก (poor latch)</b> หลุดบ่อยจนเกิดเสียงคลิก ใช้เหงือกบีบแทนจน<b>แม่เจ็บหัวนม หัวนมแบนหรือแตก</b> ได้น้ำนมน้อยจึง<b>น้ำหนักขึ้นไม่ดี</b> · ทารกปกติกลับถึงน้ำหนักแรกเกิดภายใน 10–14 วัน · วินิจฉัยจากการทำงานของลิ้นร่วมกับการสังเกตการเข้าเต้า ไม่ใช่ดูรูปร่าง frenulum อย่างเดียว · สไลด์หน้า 39 <b>\"Short/thick lingual frenulum\"</b> และ <b>\"Newborns/Infants: Poor latch, Breastfeeding difficulties, Poor weight gain\"</b>",
 wrong={
 "A":"Submucous cleft palate มี <b>bifid uvula</b> ร่องกลางเพดานอ่อนสีจาง คลำได้รอยเว้าที่ขอบเพดานแข็ง ทารกดูดไม่มีแรง นมไหลออกจมูก — ลิ้นและ frenulum ปกติ · จะถูกถ้าทารก 2 สัปดาห์ดูดนมนาน นมไหลออกจมูก ตรวจพบ uvula แยกสองแฉก ลิ้นเคลื่อนไหวปกติ",
 "B":"Ranula เป็น mucocele ของ <b>sublingual gland</b> เห็นเป็นถุงใสสีอมฟ้าที่ floor of mouth ข้างหนึ่ง ดันลิ้นขึ้น — ไม่ใช่แถบพังผืดรั้งปลายลิ้น · จะถูกถ้าทารก 2 เดือนมีถุงใสสีฟ้าใต้ลิ้นด้านขวา ดันลิ้นขึ้นจนดูดนมลำบาก",
 "C":"Macroglossia ลิ้นโตจนยื่นพ้นปาก ทำให้ดูดนมและหายใจลำบาก พบใน <b>Beckwith-Wiedemann</b>, Down syndrome, hypothyroidism — frenulum ปกติ · จะถูกถ้าทารก 2 สัปดาห์ดูดนมลำบากเพราะลิ้นใหญ่ยื่นพ้นริมฝีปากตลอดเวลา frenulum ปกติ",
 "D":"Pierre Robin sequence = <b>micrognathia → glossoptosis → airway obstruction</b> มักมีเพดานโหว่รูปตัว U — ลิ้นตกไปด้านหลัง ไม่ได้ถูกรั้ง · จะถูกถ้าทารก 2 สัปดาห์คางเล็กถอยมาก ลิ้นตกปิดคอจนหายใจครืดคราดเวลานอนหงาย และมีเพดานโหว่รูปตัว U"},
 trap="ทารกน้ำหนักไม่ขึ้นแล้วคิดถึงความผิดปกติโครงสร้างใหญ่ เช่น เพดานโหว่หรือ Pierre Robin — ตัวแยกคือแม่เจ็บหัวนม + เสียงคลิก + frenulum สั้นรั้งปลายลิ้น ยกลิ้นไม่ขึ้น = ankyloglossia",
 summary=["<b>Ankyloglossia = lingual frenulum สั้นหรือหนา รั้งปลายลิ้น</b> — ลายมือไฟล์ 79 \"(เส้นใต้ลิ้น ตึงไป)\"",
  "ทารก: poor latch (ลายมือไฟล์ 79 \"ดูดนมไม่ดี\") · เสียงคลิก · แม่เจ็บหัวนม · น้ำหนักขึ้นไม่ดี",
  "เด็กโต: articulation — ร ล ไม่ชัด · ยกลิ้นแตะเพดานไม่ได้",
  "ตรวจ: ยื่นลิ้นเลยเหงือกล่างไม่ได้ · ปลายลิ้นเว้ารูปหัวใจ · ยกลิ้นไม่ถึงเหงือกบน",
  "พบ ~4–10% ของทารก · ชายมากกว่าหญิง",
  "ประเมินที่การทำงานของลิ้นและการเข้าเต้า ไม่ใช่รูปร่าง frenulum อย่างเดียว",
  "ทารกปกติกลับถึงน้ำหนักแรกเกิดภายใน 10–14 วัน"],
 opinion="เห็นด้วยกับคำตอบ E ความมั่นใจสูง — อาการตรงสไลด์หน้า 39 ที่สองไฟล์ไฮไลต์ · AAP Clinical Report (2024) เน้นให้ประเมินการเข้าเต้าโดยผู้เชี่ยวชาญ lactation และหาสาเหตุอื่นก่อนสรุปว่าปัญหาดูดนมมาจาก tongue tie เพราะการวินิจฉัยเพิ่มขึ้นเกินจริง",
 mnemonic="<b>'ลิ้นติด–ดูดไม่ติด'</b> — ทารกดูดนมไม่ติด เด็กโตพูด ร ล ไม่ชัด",
 guide=G_TT,
 variants=["แม่เจ็บหัวนมตั้งแต่วันที่ 3 ทารกดูดนานเกือบชั่วโมง ลิ้นยื่นได้เลยริมฝีปาก frenulum ปกติ → ปัญหาท่าเข้าเต้า ส่ง lactation consultant",
  "ทารก 1 เดือน ดูดนมไม่ติด น้ำหนักไม่ขึ้น ลิ้นยื่นได้ปกติ แต่ตัวอ่อนปวกเปียก ดูดอ่อนแรง → หาสาเหตุ hypotonia ไม่ใช่ tongue tie",
  "เด็ก 10 ปีเลียริมฝีปากบนไม่ได้ เป่าเครื่องดนตรีลำบาก frenulum หนาสั้น → ankyloglossia ในเด็กโต พิจารณา frenuloplasty"])

mk(Q, 96, [39, 40],
 stem="A 4-year-old girl cannot pronounce 'l' and 'r' clearly; her protruded tongue tip is heart-shaped. What is the diagnosis?",
 opts=["Ankyloglossia","Bifid tongue","Hypoglossal nerve palsy","Submucous cleft palate","Macroglossia"],
 interp="เด็ก 4 ปี พูด ล ร ไม่ชัด + ยื่นลิ้นแล้วปลายลิ้นเว้ารูปหัวใจ → ถามวินิจฉัย ต้องรู้อาการ tongue tie ในเด็กโต และว่ารอยเว้าเกิดจาก frenulum รั้งกึ่งกลางปลายลิ้น",
 why="เมื่อยื่นลิ้น frenulum ที่สั้นจะ<b>รั้งกึ่งกลางปลายลิ้นไว้</b>ขณะที่สองข้างยื่นออกได้ ปลายลิ้นจึง<b>เว้าเป็นรูปหัวใจ (heart-shaped)</b> = ลักษณะเด่นของ <b>ankyloglossia</b> ร่วมกับยื่นลิ้นเลยเหงือกล่างไม่ได้และยกปลายลิ้นแตะเพดานหลังฟันบนไม่ได้ · ในเด็กโตอาการคือ<b>ปัญหา articulation</b> เฉพาะเสียงที่ต้องยกปลายลิ้นแตะปุ่มเหงือกบน (alveolar ridge) เช่น <b>ล ร ท ด น</b> ขณะที่พัฒนาการภาษาโดยรวมปกติ · อื่น ๆ: เลียริมฝีปากหรือไอศกรีมลำบาก เศษอาหารค้างในปาก · ยืนยันด้วยการตรวจพบ frenulum สั้นยึดใกล้ปลายลิ้น · อาการรบกวนการพูดจริง → ประเมินโดย speech therapist แล้วพิจารณา frenuloplasty · สไลด์หน้า 39 <b>\"Older children: Articulation issues\"</b> และลายมือไฟล์ 78 <b>\"กระดกลิ้นไม่ได้, พูด ร/ล ไม่ชัด\"</b>",
 wrong={
 "B":"Bifid tongue ปลายลิ้น<b>แยกเป็นร่องลึกตลอดเวลา</b>แม้ไม่ยื่น frenulum ปกติ มักร่วม oral-facial-digital syndrome · จะถูกถ้าเด็ก 4 ปีปลายลิ้นแยกสองแฉกขณะอยู่นิ่ง ยกลิ้นได้ปกติ ร่วมกับนิ้วเกินและริมฝีปากบนแหว่งกลาง",
 "C":"Hypoglossal nerve palsy ทำให้ลิ้น<b>เบี้ยวไปข้างที่เป็น</b>เมื่อยื่น มีลิ้นลีบและ fasciculation ข้างนั้น — ไม่ใช่รอยเว้ากลางปลายลิ้น · จะถูกถ้าเด็ก 4 ปีหลังผ่าตัดก้อนที่คอซ้าย ยื่นลิ้นแล้วเบี้ยวไปซ้าย ลิ้นซีกซ้ายลีบ พูดไม่ชัด",
 "D":"Submucous cleft palate ทำให้<b>เสียงขึ้นจมูก (hypernasal)</b> ลมรั่วทางจมูกจาก velopharyngeal insufficiency มี bifid uvula — ลิ้นปกติ · จะถูกถ้าเด็ก 4 ปีพูดเสียงขึ้นจมูก ตอนทารกนมไหลออกจมูก ตรวจพบ uvula แยกสองแฉก ลิ้นปกติ",
 "E":"Macroglossia ลิ้นใหญ่ยื่นพ้นฟัน พูดไม่ชัดได้ แต่ลิ้นเคลื่อนไหวอิสระ ไม่มีรอยเว้ารูปหัวใจ · จะถูกถ้าเด็ก 4 ปีที่เป็น Beckwith-Wiedemann ลิ้นโตยื่นพ้นริมฝีปากตลอดเวลา มีรอยฟันที่ขอบลิ้น พูดไม่ชัด"},
 trap="พูดไม่ชัดแล้วคิดถึงปัญหาเพดานหรือเส้นประสาท — ตัวแยก: เสียงขึ้นจมูก = cleft palate · ลิ้นเบี้ยว = CN XII · ปลายลิ้นเว้ารูปหัวใจเมื่อยื่น + ล ร ไม่ชัด = tongue tie",
 summary=["<b>เด็กโต: ปลายลิ้นเว้ารูปหัวใจเมื่อยื่น + พูด ล ร ไม่ชัด = ankyloglossia</b>",
  "รูปหัวใจ: frenulum รั้งกลางปลายลิ้น — ลายมือไฟล์ 79 หน้า 40 \"frenulum สั้น / ดึงมากลาง-ปลายลิ้น\"",
  "เสียงที่กระทบ: ล ร ท ด น (ยกปลายลิ้นแตะเหงือกบน) · ลายมือไฟล์ 79 \"(ร/ล ไม่ชัด)\"",
  "ตรวจ: ยื่นเลยเหงือกล่างไม่ได้ · ยกแตะเพดานไม่ได้ · เลียริมฝีปากไม่ได้",
  "แยก: เสียงขึ้นจมูก = cleft palate · ลิ้นเบี้ยว + ลีบ = CN XII · ร่องแยกขณะนิ่ง = bifid tongue",
  "ปัญหาการพูด: ให้ speech therapist ประเมินก่อน แล้วพิจารณา frenuloplasty ถ้าเกิดจากลิ้นถูกรั้งจริง"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงสไลด์หน้า 39 Articulation issues ที่ลายมือทั้งสองไฟล์ขยายว่า ร/ล ไม่ชัด และภาพหน้า 40 · AAO-HNS Consensus (2020) และ AAP (2024): หลักฐานว่า tongue tie ทำให้พูดไม่ชัดยังจำกัด จึงควรประเมินการพูดก่อนตัดสินผ่าตัด",
 mnemonic="<b>'ลิ้นรูปหัวใจ = ใจถูกผูก'</b> — tongue tie",
 guide=G_TT,
 variants=["เด็ก 6 ปีพูด ส ไม่ชัด แต่ยื่นลิ้นเลยริมฝีปากได้ ปลายลิ้นมน → ปัญหาการออกเสียงที่ไม่เกี่ยว tongue tie ส่ง speech therapy",
  "เด็ก 5 ปี tongue tie พูด ล ร ไม่ชัด speech therapist ยืนยันว่าเกิดจากลิ้นยกไม่ได้ → frenuloplasty ใต้ GA ร่วมกับฝึกพูด",
  "เด็ก 8 ปี tongue tie เลียไอศกรีมไม่ค่อยได้ แต่พูดชัด กินได้ปกติ ไม่กังวล → ไม่ต้องผ่าตัด"])

mk(Q, 97, [40],
 stem="A 3-week-old with poor latch and weight gain despite lactation support has a short tethering frenulum. Which treatment is indicated?",
 opts=["Observation and reassessment at six months","Frenuloplasty under general anesthesia at age one","Lingual frenotomy","Speech therapy before school entry","Switch to bottle-fed formula until weaning"],
 interp="ทารก 3 สัปดาห์ ดูดนมไม่ติด น้ำหนักไม่ขึ้น แม้ได้ lactation support แล้ว + frenulum สั้นรั้งลิ้น → ankyloglossia ที่มีอาการ → ถามการรักษา ต้องรู้ข้อบ่งชี้และวิธีทำ frenotomy",
 why="<b>Ankyloglossia ที่มีอาการ</b> (ดูดนมไม่ติด น้ำหนักไม่ขึ้น แม่เจ็บหัวนม) หลังประเมินการเข้าเต้าและแก้สาเหตุอื่นแล้ว → <b>lingual frenotomy</b> = ตัดแถบ frenulum ส่วนบางให้ขาด · ทารกเล็ก (ราว &lt;3–4 เดือน) ทำที่ OPD <b>ไม่ต้องดมยา</b>: ยกลิ้นด้วยนิ้วหรือ grooved director จับ frenulum ด้วย <b>clamp</b> แล้วตัดด้วย<b>กรรไกร Metzenbaum</b> เฉพาะส่วนบาง ระวัง<b>ท่อ submandibular (Wharton duct) และ lingual vein</b> · เลือดออกน้อย กดด้วยผ้าก๊อซ แล้วให้ดูดนมได้ทันที · ช่วยลดเจ็บหัวนมของแม่ในระยะสั้น ผลต่อการให้นมแม่ระยะยาวหลักฐานยังจำกัด · เด็กโตหรือ frenulum หนามีกล้ามเนื้อ → <b>frenuloplasty</b> ใต้ GA · สไลด์หน้า 40 <b>\"If symptomatic, lingual frenotomy\"</b> และลายมือไฟล์ 79 <b>\"Clamp + Metzenbaum แล้ว ตัด\"</b>",
 wrong={
 "A":"การรอดูเหมาะกับ tongue tie ที่ไม่มีอาการ แต่ทารกน้ำหนักไม่ขึ้นแม้แก้การเข้าเต้าแล้ว รอ 6 เดือนจะขาดสารอาหารและเสียโอกาสให้นมแม่ · จะถูกถ้าทารก 3 สัปดาห์มี frenulum สั้นเล็กน้อย เข้าเต้าดี น้ำหนักขึ้นตามเกณฑ์ แม่ไม่เจ็บหัวนม",
 "B":"Frenuloplasty ใต้ GA ใช้กับ<b>เด็กโต</b>หรือ frenulum หนามีกล้ามเนื้อ ทารกเล็กไม่ต้องดมยา และการรอถึง 1 ขวบทำให้ปัญหาดูดนมลากยาว · จะถูกถ้าเด็ก 1 ขวบ frenulum หนาสั้น ยื่นลิ้นไม่พ้นเหงือก กินอาหารลำบาก และไม่ร่วมมือทำในคลินิก",
 "D":"ฝึกพูดใช้กับเด็กโตที่มีปัญหา articulation — ทารก 3 สัปดาห์ยังไม่พูด และปัญหาปัจจุบันคือการดูดนม · จะถูกถ้าเด็ก 4 ปีที่เคยทำ frenotomy แล้ว ลิ้นยกได้ดี แต่ยังออกเสียง ล ร ไม่ชัด",
 "E":"เปลี่ยนเป็นนมผสมทางขวดเลี่ยงปัญหาได้ แต่เสียประโยชน์นมแม่ทั้งที่แก้สาเหตุได้ด้วยหัตถการง่าย · จะถูกถ้าทารก 3 สัปดาห์ frenulum สั้น ดูดนมแม่ไม่ติด แต่แม่เพิ่งเริ่มเคมีบำบัดซึ่งห้ามให้นมแม่ และทารกดูดขวดได้ดี"},
 trap="เห็นว่าทารกยังเล็กแล้วเลือกรอ หรือรอผ่าใต้ GA ตอนโต — ทารกที่มีอาการทำ frenotomy ได้เลยที่ OPD ไม่ต้องดมยา · frenuloplasty ใต้ GA สำหรับเด็กโตหรือ frenulum หนา",
 summary=["<b>Tongue tie + อาการ (ดูดนมไม่ติด น้ำหนักไม่ขึ้น แม่เจ็บหัวนม) → lingual frenotomy</b>",
  "ก่อนทำ: ประเมินการเข้าเต้าและแก้สาเหตุอื่นก่อน (AAP 2024)",
  "ทารกเล็กไม่ต้องดมยา — ลายมือไฟล์ 79 \"if newborn.\" · ไฟล์ 78 \"ในเด็กเล็ก; ใช้ clamp &amp; metzenbaum ตัดได้เลย\"",
  "ระวัง Wharton duct และ lingual vein · เลือดออกน้อย ดูดนมได้ทันที",
  "เด็กโตหรือ frenulum หนา → frenuloplasty ใต้ GA",
  "Cochrane 2017: ลดเจ็บหัวนมระยะสั้น ผลระยะยาวยังไม่ชัด"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงสไลด์หน้า 40 และลายมือทั้งสองไฟล์ (clamp + Metzenbaum ในเด็กเล็ก) · AAP (2024) ให้ทำเมื่อมีอาการหลังประเมินการให้นมและหาสาเหตุอื่นแล้ว ขั้นนี้สไลด์ไม่ได้เขียน · Cochrane 2017: ลดเจ็บหัวนมระยะสั้น ผลระยะยาวยังไม่ชัด",
 mnemonic="<b>'มีอาการ = ตัด · ไม่มีอาการ = ปล่อย'</b> — ทารกตัดที่ OPD ด้วย clamp + Metzenbaum",
 guide=G_TT+"; O'Shea JE et al. Frenotomy for tongue-tie in newborn infants. Cochrane Database Syst Rev 2017;3:CD011065",
 variants=["ทารกหลัง frenotomy เลือดซึมไม่หยุดหลังกด 10 นาที → ตรวจหาภาวะเลือดออกง่าย เช่น vitamin K deficiency หรือ hemophilia",
  "ทารก 2 สัปดาห์ frenulum สั้นเล็กน้อย แต่ปัญหาดูดนมมาจากหัวนมแม่แบน → แก้ท่าเข้าเต้าก่อน ยังไม่ทำ frenotomy",
  "เด็ก 2 ปี frenulum หนามีกล้ามเนื้อ ยื่นลิ้นไม่พ้นเหงือก → frenuloplasty ใต้ GA เย็บปิดแผลตามแนวยาว"])

mk(Q, 98, [40],
 stem="A 6-week-old girl is exclusively breastfed, latches comfortably, and is gaining weight along the 50th percentile; her mother has no nipple pain. A thin frenulum attaches near the tongue tip, which looks slightly notched when she cries. Having read that tongue-tie causes speech problems, the mother requests that it be cut today. What is the most appropriate management?",
 opts=["Reassure without a procedure","Clamp-and-scissors frenotomy in the clinic today","Lactation consultant assessment before frenotomy","Frenuloplasty under general anesthesia","Referral to a speech therapist for assessment"],
 interp="ทารก 6 สัปดาห์ เข้าเต้าดี น้ำหนักขึ้นตามเกณฑ์ แม่ไม่เจ็บหัวนม มี frenulum บางยึดใกล้ปลายลิ้น แม่ขอตัดเพราะกลัวพูดไม่ชัด → tongue tie ไม่มีอาการ → ถามการจัดการ ต้องรู้ว่าทำหัตถการเฉพาะรายที่มีอาการ",
 why="ข้อบ่งชี้ของ frenotomy คือ<b>อาการ</b> ไม่ใช่รูปร่าง frenulum · ทารกที่<b>เข้าเต้าดี น้ำหนักขึ้นตามเกณฑ์ แม่ไม่เจ็บหัวนม</b> = <b>asymptomatic ankyloglossia</b> → <b>ไม่ทำหัตถการ</b> อธิบายให้แม่เข้าใจและติดตามตามนัดปกติ · ไม่มีหลักฐานว่าการตัดเพื่อ<b>ป้องกัน</b>ปัญหาการพูดหรือ sleep apnea ได้ประโยชน์ เด็ก tongue tie ส่วนใหญ่พูดได้ปกติ และถ้ามีปัญหาภายหลังยังแก้ได้ · หัตถการมีความเสี่ยงแม้พบน้อย: เลือดออก ติดเชื้อ บาดเจ็บ Wharton duct พังผืดยึดซ้ำ และดูดนมแย่ลงชั่วคราว · การตัดตามคำขอเพื่อความสบายใจจึงไม่คุ้ม แม้หัตถการดูง่าย · AAP 2024 ให้สงวน frenotomy ไว้สำหรับรายที่มีปัญหาการทำงานชัดและแก้แบบไม่ผ่าตัดไม่ได้ · สไลด์หน้า 40 <b>\"If symptomatic, lingual frenotomy\"</b>",
 wrong={
 "B":"Frenotomy ด้วย clamp และกรรไกรที่ OPD เป็นวิธีมาตรฐานในทารก แต่ใช้เมื่อ<b>มีอาการ</b> — ทารกในโจทย์ดูดดี น้ำหนักขึ้นดี · จะถูกถ้าทารก 6 สัปดาห์ frenulum สั้นรั้งปลายลิ้น ดูดนมไม่ติด แม่เจ็บหัวนม น้ำหนักไม่ขึ้นแม้ได้ lactation support",
 "C":"ให้ lactation consultant ประเมินก่อนตัดสิน frenotomy เป็นขั้นที่ AAP 2024 แนะนำเมื่อ<b>มีปัญหาการดูดนม</b> — ทารกในโจทย์ไม่มีปัญหาให้แก้ · จะถูกถ้าทารก 2 สัปดาห์ frenulum สั้น แม่เจ็บหัวนม ดูดหลุดบ่อย ยังไม่ได้รับการช่วยเรื่องท่าเข้าเต้า",
 "D":"Frenuloplasty ใต้ GA ใช้กับเด็กโตหรือ frenulum หนาที่<b>มีอาการ</b> การดมยาทารกเพื่อป้องกันปัญหาที่อาจไม่เกิดไม่คุ้มความเสี่ยง · จะถูกถ้าเด็ก 4 ปี frenulum หนา ยกลิ้นไม่ได้ และ speech therapist ยืนยันว่า ล ร ไม่ชัดจากลิ้นถูกรั้ง",
 "E":"ทารก 6 สัปดาห์ยังไม่มีการพูดให้ประเมิน ปัญหาการพูดจะประเมินได้เมื่อเด็กเริ่มพูดและมีอาการจริง · จะถูกถ้าเด็ก 3 ปี tongue tie พูด ล ร ไม่ชัด แม่ขอให้ตัด แต่ยังไม่เคยได้รับการประเมินการพูด"},
 trap="เห็น frenulum ยึดใกล้ปลายลิ้น + แม่ขอ + ความเชื่อว่าทำให้พูดไม่ชัด แล้วตัดเลยเพราะง่าย — ตัดสินที่อาการ ไม่ใช่รูปร่าง: ดูดดี น้ำหนักขึ้น แม่ไม่เจ็บ = ไม่ทำ",
 summary=["<b>Tongue tie ไม่มีอาการ → ไม่ทำหัตถการ อธิบายและติดตาม</b>",
  "ข้อบ่งชี้ = อาการ (ดูดนมไม่ติด น้ำหนักไม่ขึ้น แม่เจ็บหัวนม) ไม่ใช่รูปร่าง frenulum",
  "ไม่มีหลักฐานว่าตัดป้องกันปัญหาการพูดหรือ sleep apnea (AAP 2024)",
  "ความเสี่ยง: เลือดออก ติดเชื้อ บาดเจ็บ Wharton duct พังผืดยึดซ้ำ",
  "ภายหลังมีปัญหาพูด → speech therapist ประเมินก่อน แล้วพิจารณา frenuloplasty",
  "สไลด์หน้า 40 เงื่อนไขคือ \"If symptomatic\" — ไฟล์ 78 ไฮไลต์คำ symptomatic"],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 40 เขียนเงื่อนไข \"If symptomatic\" ซึ่งไฟล์ 78 ไฮไลต์ไว้ · AAP Clinical Report (2024) และ AAO-HNS Consensus (2020) ระบุตรงกันว่าทารกที่กินได้ดีไม่ต้องทำ และไม่มีหลักฐานสนับสนุนการตัดเพื่อป้องกันปัญหาการพูด",
 mnemonic="<b>'ดูดดี โตดี แม่ไม่เจ็บ = ไม่ตัด'</b>",
 guide=G_TT,
 variants=["ทารก 1 เดือน tongue tie ไม่มีอาการ แม่เพิ่งเจ็บหัวนม มีคราบขาวในปากลูก → thrush รักษาเชื้อราทั้งแม่และลูก ไม่ใช่ frenotomy",
  "ทารก tongue tie ที่เคยไม่มีอาการ 2 เดือนต่อมาดูดนมไม่ติด น้ำหนักลด แก้ท่าแล้วไม่ดีขึ้น → ตอนนี้มีอาการ พิจารณา frenotomy",
  "ทารก 2 สัปดาห์ frenulum ปกติ แต่ถูกบอกว่ามี posterior tongue tie และ lip tie แม่ขอ laser → ไม่ทำ ประเมินการเข้าเต้าก่อน"])

mk(Q, 99, [41, 28],
 stem="A 5-week-old term boy is brought to a well-baby clinic for routine review, and his mother raises several concerns. Which finding requires urgent referral to a pediatric surgeon?",
 opts=["Persistent jaundice with pale, clay-colored stools","A soft, transilluminating scrotal swelling of stable size","A 1-cm reducible umbilical bulge that enlarges with crying","A testis that can be brought into the scrotum and stays","A unilateral palpable undescended testis in the groin"],
 interp="ทารก 5 สัปดาห์มาตรวจสุขภาพ แม่มีหลายข้อกังวล → ถามว่าสิ่งใดต้องส่งต่อด่วน ต้องรู้ว่าภาวะใดมีเวลาจำกัด (biliary atresia ต้อง Kasai ก่อน 60 วัน) และภาวะใดรอได้",
 why="<b>เหลืองนานเกิน 2 สัปดาห์ + อุจจาระซีดสีดินเหนียว</b> = cholestasis ต้องคิดถึง <b>biliary atresia</b> จนกว่าจะพิสูจน์ได้ว่าไม่ใช่ · ผลของ <b>Kasai portoenterostomy</b> ขึ้นกับอายุตอนผ่า: ทำ<b>เร็วที่สุด ก่อน 60 วัน</b> ระบายน้ำดีได้ดีกว่าและรอดด้วยตับตัวเองนานกว่า ช้ากว่านั้นตับเป็น cirrhosis มากขึ้น · ทารก 5 สัปดาห์ (~35 วัน) เหลือเวลาไม่ถึง 4 สัปดาห์สำหรับ direct bilirubin, US, DISIDA หรือ IOC จึงต้อง<b>ส่งต่อทันที</b> · ใช้ <b>stool color card</b> คัดกรอง · ส่วน hydrocele, umbilical hernia เล็ก, retractile testis ให้คำแนะนำและนัดติดตาม · UDT ส่งต่อเมื่ออายุ 6 เดือน · สไลด์หน้า 41 <b>\"Early recognition of urgent conditions\"</b> ซึ่งยก <b>\"Biliary atresia\"</b> และสไลด์หน้า 28 <b>\"As early as possible, &lt;60 days\"</b>",
 wrong={
 "B":"ถุงน้ำส่องไฟผ่าน ขนาดคงที่ = <b>non-communicating hydrocele</b> ส่วนใหญ่หายเองใน 1–2 ปี ให้คำแนะนำและติดตาม · ไม่มีสถานการณ์ใดที่ hydrocele ขนาดคงที่ไม่เจ็บต้องส่งด่วน เพราะไม่มีอวัยวะขาดเลือด แม้ไม่หายก็ผ่าแบบ elective",
 "C":"ก้อนสะดือ 1 cm ดันกลับได้ โป่งเวลาร้อง = <b>umbilical hernia</b> ปิดเองส่วนใหญ่ภายใน 4–5 ปี incarceration พบน้อยมาก · ไม่มีสถานการณ์ใดที่ umbilical hernia ที่ดันกลับได้ต้องส่งด่วน — ส่งด่วนเมื่อดันกลับไม่ได้ เจ็บ หรือผิวเปลี่ยนสี",
 "D":"อัณฑะที่รูดลงถุงได้และค้างอยู่ = <b>retractile testis</b> จาก cremasteric reflex แรง ไม่ต้องผ่า ติดตามเป็นระยะเพราะบางรายกลายเป็น ascending testis · ไม่มีสถานการณ์ใดที่ต้องส่งด่วน เพราะอัณฑะลงถุงได้และไม่มีภาวะขาดเลือด",
 "E":"UDT คลำได้ที่ขาหนีบในทารก 5 สัปดาห์ยังอาจลงเองภายใน 6 เดือน (corrected) → นัดตรวจซ้ำ ส่งต่อที่ 6 เดือน ผ่า 6–18 เดือน · ไม่มีสถานการณ์ใดที่ UDT ข้างเดียวคลำได้ต้องส่งด่วน — ด่วนเมื่อขาหนีบบวมเจ็บ (torsion) ซึ่งเป็นอีกภาวะ"},
 trap="คิดว่าก้อนที่มองเห็น (ถุงอัณฑะบวม สะดือโป่ง) น่ากังวลกว่าตัวเหลือง — ภาวะที่มีนาฬิกาเดินคือ biliary atresia: เหลืองนาน + อุจจาระซีด ต้องส่งทันทีเพื่อ Kasai ก่อน 60 วัน",
 summary=["<b>Urgent: biliary atresia (Kasai &lt;60 วัน) · incarcerated hernia</b> — สไลด์หน้า 41",
  "เหลืองเกิน 2 สัปดาห์ → ตรวจ direct bilirubin · อุจจาระซีด = ส่งต่อทันที",
  "Stool color card ช่วยคัดกรอง biliary atresia",
  "Expectant: hydrocele (หายเองใน 1–2 ปี) · umbilical hernia (ปิดเองส่วนใหญ่ภายใน 4–5 ปี) — ลายมือไฟล์ 79 \"} advice (ไม่รีบ)\"",
  "UDT: ส่งต่อเมื่อ 6 เดือน ผ่าตัด 6–18 เดือน · retractile testis ติดตาม",
  "ลายมือไฟล์ 79 หน้า 41 \"(first 60 d ต้อง Dx.)\""],
 opinion="เห็นด้วยกับคำตอบ A ความมั่นใจสูง — ตรงสไลด์หน้า 41 และสไลด์หน้า 28 (KPE &lt;60 days) ตาม Tam 2024 · ลายมือไฟล์ 78 หน้า 41 \"ผ่าใน 60-90 day\" ขัดกับสไลด์หน้า 28 และหลักฐานปัจจุบัน ให้ยึดเร็วที่สุดก่อน 60 วัน · ลายมือไฟล์ 79 \"(first 60 d ต้อง Dx.)\" สอดคล้องกว่า",
 mnemonic="<b>'อุจจาระซีด = นาฬิกาเดิน'</b> — biliary atresia ส่งทันที · ถุงน้ำ สะดือ ไม่รีบ",
 guide="Tam PKH et al. Biliary atresia. Nat Rev Dis Primers 2024;10:47; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020); NICE CG98 Jaundice in newborn babies under 28 days (updated 2023)",
 variants=["ทารก 3 เดือนมีก้อนขาหนีบดันกลับไม่ได้ ร้องกวน 3 ชม. ผิวไม่แดง → incarcerated hernia ส่งด่วน ลองดันกลับแล้วผ่าภายใน 24–48 ชม.",
  "ทารก 7 สัปดาห์ เหลือง อุจจาระซีด direct bilirubin สูง → ส่งต่อด่วนเพื่อ IOC และ Kasai ไม่รอนัดตรวจซ้ำ",
  "เด็ก 5 ปี umbilical hernia ยังไม่ปิด รูกว้าง 2 cm → ผ่าตัดแบบ elective"])

mk(Q, 100, [41],
 stem="A 4-month-old boy has a right scrotal swelling. Which finding supports observation with parental reassurance?",
 opts=["A bulge that reduces up the inguinal canal with a gurgle","A firm, tender, irreducible groin mass with bilious vomiting","Fluid around the testis with a normal cord above it","A high-riding tender testis with an absent cremasteric reflex","A firm, painless intratesticular mass that does not transilluminate"],
 interp="ทารก 4 เดือน ถุงอัณฑะขวาบวม → ถามว่าลักษณะใดทำให้รอดูและให้คำแนะนำได้ ต้องแยก hydrocele ที่หายเองได้ ออกจาก hernia, incarceration, torsion และ tumor",
 why="<b>Non-communicating hydrocele</b> = น้ำล้อมอัณฑะใน tunica vaginalis ส่องไฟผ่าน <b>คลำ spermatic cord เหนือก้อนได้ปกติ (get above the swelling)</b> ขนาดไม่เปลี่ยนตามเวลาหรือการร้อง · processus vaginalis ปิดแล้ว น้ำที่ค้างจะถูกดูดซึม ส่วนใหญ่<b>หายเองภายใน 1–2 ปี</b> → <b>ให้คำแนะนำและนัดติดตาม</b> (EAU/ESPU: ไม่ผ่าในขวบปีแรก) · ผ่าเมื่อ<b>ยังอยู่หลัง 1–2 ปี</b> ขนาดเปลี่ยนตามวัน (communicating) มี hernia ร่วม หรือสงสัยพยาธิสภาพของอัณฑะ · ตรงข้าม: hernia ต้องผ่าแบบ elective เร็วเพราะทารกเสี่ยง incarceration สูง · incarceration และ torsion = emergency · ก้อนแข็งในอัณฑะต้องคิดถึง tumor · สไลด์หน้า 41 <b>\"Some common conditions can be managed expectedly\"</b> และลายมือไฟล์ 79 <b>\"} advice (ไม่รีบ)\"</b>",
 wrong={
 "A":"ก้อนดันกลับขึ้น inguinal canal ได้พร้อมเสียงลำไส้ = <b>inguinal hernia</b> ทารกเสี่ยง incarceration สูง ต้องนัด herniotomy แบบ elective เร็ว · ไม่มีสถานการณ์ใดที่ hernia ในทารกรอดูได้ เพราะ processus vaginalis ที่เปิดกว้างไม่ปิดเอง",
 "B":"ก้อนแข็ง กดเจ็บ ดันไม่กลับ + อาเจียนน้ำดี = <b>incarcerated inguinal hernia</b> มีลำไส้อุดตัน ต้องลองดันกลับหรือผ่าด่วน · ไม่มีสถานการณ์ใดที่รอดูได้ เพราะลำไส้และอัณฑะเสี่ยงขาดเลือดภายในไม่กี่ชั่วโมง",
 "D":"อัณฑะอยู่สูง กดเจ็บ cremasteric reflex หาย = <b>testicular torsion</b> ต้องผ่าตัด detorsion และ orchidopexy ด่วนภายใน 6 ชั่วโมง · ไม่มีสถานการณ์ใดที่รอดูได้ เพราะอัณฑะตายตามเวลาที่ขาดเลือด",
 "E":"ก้อนแข็งในเนื้ออัณฑะ ไม่ส่องไฟผ่าน = <b>testicular tumor</b> จนกว่าจะพิสูจน์ได้ (ทารกพบ yolk sac tumor และ teratoma) ต้อง US และ tumor marker แล้วผ่าทาง inguinal · ไม่มีสถานการณ์ใดที่รอดูโดยไม่สืบค้นได้ เพราะอาจเป็นมะเร็ง"},
 trap="เห็นถุงอัณฑะบวมในทารกแล้วคิดว่าทุกก้อนรอได้ หรือทุกก้อนต้องผ่าด่วน — ตัวแยก: คลำ cord เหนือก้อนได้ + ส่องไฟผ่าน + ขนาดคงที่ = hydrocele รอได้ · ดันกลับขึ้นขาหนีบ = hernia ต้องผ่า",
 summary=["<b>Non-communicating hydrocele: ส่องไฟผ่าน · get above ได้ · ขนาดคงที่ → advice + ติดตาม</b>",
  "หายเองส่วนใหญ่ภายใน 1–2 ปี · EAU/ESPU: ไม่ผ่าในขวบปีแรก",
  "ผ่าเมื่อ: อยู่เกิน 1–2 ปี · communicating (ขนาดเปลี่ยนตามวัน) · มี hernia ร่วม · สงสัยโรคอัณฑะ",
  "Inguinal hernia ในทารก → herniotomy แบบ elective เร็ว ไม่รอ",
  "Emergency: incarcerated hernia · testicular torsion",
  "ก้อนแข็งในอัณฑะ → US + tumor marker + inguinal approach",
  "ลายมือไฟล์ 79 \"} advice (ไม่รีบ)\" หลัง Hydrocele และ Umbilical hernia"],
 opinion="เห็นด้วยกับคำตอบ C ความมั่นใจสูง — ตรงสไลด์หน้า 41 และ EAU/ESPU Paediatric Urology Guidelines 2025 ที่ไม่ผ่า hydrocele ในขวบปีแรก · สไลด์ใช้คำ \"managed expectedly\" ซึ่งหมายถึง expectantly · การรอดูใช้กับ hydrocele ไม่ใช่ inguinal hernia ที่ต้องผ่าเร็ว",
 mnemonic="<b>'ใส-คงที่-เหนือได้ = รอ'</b> · ดันกลับขึ้นขาหนีบ = ผ่า",
 guide="EAU/ESPU Guidelines on Paediatric Urology 2025 — Hydrocele; Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles",
 variants=["เด็ก 3 ปี hydrocele ที่ยุบตอนเช้าโตตอนเย็น → communicating hydrocele ผ่าตัด high ligation ของ processus vaginalis",
  "เด็ก 10 ปี hydrocele เกิดใหม่หลังกระแทก คลำอัณฑะไม่ชัด → US ถุงอัณฑะหา tumor หรือ torsion ที่ซ่อนอยู่",
  "ทารก 2 เดือน hydrocele สองข้างขนาดคงที่ ส่องไฟผ่าน → ติดตามถึง 1–2 ปี"])
save(Q, OUT)

# ===== แก้หลังตรวจอิสระ (8 ธ.ค. 2026) — รันซ้ำได้ =====
def _rep(n, k, old, new, sub=None):
    tgt = Q[n][k] if sub is None else Q[n][k][sub]
    if old not in tgt:
        assert new in tgt, (n, k, sub, old[:40])
        return
    if sub is None: Q[n][k] = tgt.replace(old, new)
    else: Q[n][k][sub] = tgt.replace(old, new)
# ข้อ 99 E: torsion ของ UDT ที่คลำได้ = เคสจริงที่ต้องส่งด่วน → เปลี่ยนเป็น "จะถูกถ้า"
_rep('99', 'wrong', "· ไม่มีสถานการณ์ใดที่ UDT ข้างเดียวคลำได้ต้องส่งด่วน — ด่วนเมื่อขาหนีบบวมเจ็บ (torsion) ซึ่งเป็นอีกภาวะ",
     "· จะถูกถ้าทารกที่ UDT ขาหนีบนั้นบวมแดง กดเจ็บ ร้องไม่หยุด = torsion ของ UDT ต้องส่งผ่าด่วน", 'E')
# ข้อ 99 variants: เดิมซ้ำ stem ตัวเอง (BA 7 สัปดาห์) และซ้ำ stem ข้อ 37 (umbilical hernia 5 ปี)
Q['99']['variants'] = [
    "ทารก 3 เดือนมีก้อนขาหนีบดันกลับไม่ได้ ร้องกวน 3 ชม. ผิวไม่แดง → incarcerated hernia ส่งด่วน ลองดันกลับแล้วผ่าภายใน 24–48 ชม.",
    "ทารก 2 สัปดาห์ อาเจียนเขียวทันทีหลังดูดนม ท้องยังไม่อืด → สงสัย malrotation with volvulus ส่งด่วนทำ upper GI study",
    "ทารก 1 เดือน สะดือมีน้ำใสซึมตลอด เปียกมากขึ้นเวลาร้อง → patent urachus ไม่ใช่ hernia ส่ง US แล้วนัดผ่าแบบ elective"]
# ข้อ 100 A: preterm ที่เลื่อนผ่าหลังจำหน่ายก็ยังต้องผ่า — เหตุผล "ไม่มีสถานการณ์ใด" ให้แม่น
_rep('100', 'wrong', "· ไม่มีสถานการณ์ใดที่ hernia ในทารกรอดูได้ เพราะ processus vaginalis ที่เปิดกว้างไม่ปิดเอง",
     "· ไม่มีสถานการณ์ใดที่ hernia เด็กแค่รอดู เพราะไม่ปิดเอง — preterm ที่เลื่อนผ่าหลังจำหน่ายก็ยังนัดผ่า", 'A')
_rep('100', 'wrong', "ต้องนัด herniotomy แบบ elective เร็ว", "ต้องนัด herniotomy เร็ว", 'A')
# ข้อ 100 variants: ข้อ 3 เดิม = โจทย์เดิมเปลี่ยนเป็นสองข้าง
Q['100']['variants'][2] = "ทารก 4 เดือน hydrocele ขวาขนาดคงที่ แต่อัณฑะซ้ายคลำไม่ได้ในถุง → hydrocele ขวารอดูได้ ส่วน UDT ซ้ายส่งต่อเมื่อ 6 เดือน (corrected)"
save(Q, OUT)
