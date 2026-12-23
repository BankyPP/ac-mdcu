from _save import save,mkap
K=lambda n:'MDCU73|RoA|'+n
P={}
P[K('1')]=dict(
interp='ทารก 3 เดือน stridor ตั้งแต่เกิด <b>นอนคว่ำแล้วดีขึ้น ดูดนมแล้วดังขึ้น</b> = เข้ากับ laryngomalacia ซึ่งวินิจฉัยจากอาการได้ — ถามว่า<b>อะไรไม่เข้ากับโรคนี้</b>จนต้องส่องกล้อง',
why='Laryngomalacia เกิดจาก <b>supraglottis อ่อนยุบเข้าหากันตอนหายใจเข้า</b> จึงดังเมื่อนอนหงาย ร้อง หรือดูดนม และดีเมื่อคว่ำ แต่<b>สายเสียงปกติ เสียงร้องจึงต้องใส</b> เสียงแหบแปลว่ารอยโรคอยู่ที่ <b>glottis</b> เช่น vocal cord paralysis, laryngeal web, papilloma, hemangioma ซึ่งแยกด้วยอาการไม่ได้และรักษาต่างกัน จึงต้องส่องกล้องดูการขยับของสายเสียง ข้อบ่งชี้อื่นคือ น้ำหนักไม่ขึ้น หยุดหายใจ เขียว retraction มาก และ biphasic stridor · ไฟล์ไม่มีคีย์ จดในผลตรวจร่างกายแค่คำว่า <b>"hoarseness"</b> ซึ่งตรงกับช้อย D',
wrong=dict(
A='ขณะดูดนมต้องหายใจแรงขึ้น supraglottis จึงยุบมากขึ้น เป็น<b>ลักษณะปกติของ laryngomalacia</b> และรายนี้กินได้ดี — จะถูกถ้าเป็นทารกที่ดูดนมแล้ว<b>ไอ สำลัก เขียวทุกมื้อ</b> ต้องหา laryngeal cleft หรือ TE fistula',
B='น้ำหนัก 5 kg ที่ 3 เดือนอยู่<b>ราว P3 ต้องติดตาม</b> แต่ไม่มีน้ำหนักแรกเกิดให้เทียบ และกินได้ดี จึงยังไม่ใช่เหตุผลหลัก — จะถูกถ้าเป็นทารก 3 เดือน<b>หนัก 3.6 kg จากแรกเกิด 3 kg</b> เพราะแปลว่า laryngomalacia รุนแรง',
C='Retraction <b>เล็กน้อย</b>พบได้ใน laryngomalacia จากแรงดันลบในอก ยังไม่ใช่ข้อบ่งชี้ — จะถูกถ้าเป็นทารกที่<b>อกบุ๋มมากขณะพัก SpO2 88%</b> ซึ่งต้องประเมินกล่องเสียงด่วน',
E='Laryngomalacia เป็นสาเหตุ stridor แต่กำเนิดที่<b>พบบ่อยที่สุด</b> มักเริ่มใน 2 สัปดาห์แรก — จะถูกถ้าเป็นทารกที่มี <b>biphasic stridor ตั้งแต่นาทีแรกหลังคลอด</b> ซึ่งชี้ไปที่ subglottic stenosis หรือ web'),
trap='เห็น stridor since birth แล้วรีบเลือก E หรือเห็น <b>worse during feeding</b> แล้วคิดว่าผิดปกติ — ทั้งสองเป็นของ laryngomalacia อยู่แล้ว ให้หา<b>สิ่งที่โรคนี้อธิบายไม่ได้</b> คือเสียงแหบ',
summary=[
'Stridor เรื้อรังในทารกที่ต้องส่องกล้อง: <b>เสียงแหบ biphasic น้ำหนักไม่ขึ้น apnea/เขียว retraction มาก</b>',
'Laryngomalacia: เริ่มใน 2 สัปดาห์แรก <b>ดังสุด 4–8 เดือน หายเองใน 12–24 เดือน</b> เสียงร้องปกติ',
'เสียงบอกตำแหน่ง: <b>inspiratory = เหนือสายเสียง · biphasic = glottis/subglottis · expiratory = หลอดลมในอก</b>',
'Vocal cord paralysis: ข้างเดียว<b>เสียงแหบ สำลัก</b>; สองข้าง<b>เสียงร้องอาจปกติแต่ stridor รุนแรง</b> ต้องหา Arnold–Chiari',
'Subglottic hemangioma: อาการ<b>เริ่มหลังเกิด 1–2 เดือนแล้วแย่ลง</b> ครึ่งหนึ่งมี hemangioma ที่ผิวหนัง ใช้ propranolol',
'เครื่องมือ: <b>flexible laryngoscopy ตอนตื่น</b> ดูสายเสียงขยับ; ดูใต้สายเสียงใช้ bronchoscopy',
'Laryngomalacia ส่วนใหญ่<b>เฝ้าดู + รักษา GERD ถ้ามีอาการ</b>; รุนแรงทำ <b>supraglottoplasty</b>'],
opinion='ไฟล์ไม่มีคีย์ ตอบ D <b>ความมั่นใจสูง</b> — เป็นข้อเดียวที่ laryngomalacia อธิบายไม่ได้ และตรงกับคีย์ของโจทย์เดียวกันใน MDCU77 RoD ที่ตอบ <b>"Hoarseness Poor weight gain"</b>',
mnemonic='<b>"เสียงแหบ = สายเสียง = ต้องส่อง"</b>',
guide='International Pediatric Otolaryngology Group (IPOG) Consensus on Laryngomalacia (2016); Nelson Textbook of Pediatrics 22nd ed. (Congenital anomalies of the larynx)',
variants=[
'ทารก 6 สัปดาห์ stridor ดีเมื่อคว่ำ เสียงร้องใส น้ำหนักขึ้นดี → <b>ให้ความมั่นใจและนัดติดตาม</b>',
'ทารก 2 เดือน biphasic stridor แย่ลงเรื่อย ๆ มี hemangioma ที่คาง → <b>subglottic hemangioma</b>',
'ทารกเสียงแหบหลังผ่าตัด PDA ligation → <b>left recurrent laryngeal nerve injury</b>',
'Laryngomalacia หนักไม่ขึ้น มี apnea ขณะหลับ → <b>ส่งทำ supraglottoplasty</b>'])
P[K('2')]=dict(
interp='เด็ก 3 ปี<b>ปวดหัว อาเจียน papilledema</b> (ICP สูง) ร่วมกับ<b>ตัวเตี้ยมากและปัสสาวะมาก</b> = ก้อนบริเวณ suprasellar เช่น craniopharyngioma — ถามการตรวจร่างกายที่<b>บอกตำแหน่งก้อน</b>ก่อนส่ง CT',
why='ต้องรวมสามกลุ่มอาการ: <b>ICP สูง</b>จากก้อนอุดทาง CSF, <b>ส่วนสูง 75 cm (เด็ก 3 ปีควรราว 95 cm)</b> จาก GH deficiency, และ <b>polyuria</b> จาก AVP deficiency (central DI) จุดเดียวที่อธิบายได้หมดคือ <b>hypothalamus–pituitary</b> ในเด็กนึกถึง <b>craniopharyngioma</b> ก่อน ซึ่งอยู่ติด <b>optic chiasm</b> จึงกดจนเกิด <b>bitemporal hemianopia</b> การตรวจลานสายตาแบบ confrontation ทำได้ข้างเตียง ช่วยระบุตำแหน่ง และเป็นค่าตั้งต้นก่อนผ่าตัด · ไฟล์ไม่มีคีย์ โจทย์ถามว่า <b>"ทำอะไรก่อนส่ง CT"</b>',
wrong=dict(
A='Romberg ตรวจ <b>proprioception</b> โดยยืนหลับตา ไม่ช่วยบอกก้อนที่ sella และเด็ก 3 ปีทำตามได้ยาก — จะถูกถ้าเป็นเด็ก 12 ปี<b>เดินเซมากขึ้นในที่มืด</b> สงสัย dorsal column เสียจาก Friedreich ataxia',
B='Tandem gait ตรวจ <b>cerebellar vermis</b> — จะถูกถ้าเป็นเด็ก 6 ปีปวดหัวตอนเช้า อาเจียน <b>เดินเซขากว้าง</b> ส่วนสูงปกติ ไม่มี polyuria ซึ่งนึกถึง <b>medulloblastoma</b> ที่ posterior fossa',
C='Brudzinski หา <b>meningeal irritation</b> แต่รายนี้ไม่มีไข้และเป็นมา 3 สัปดาห์พร้อมฮอร์โมนขาด — จะถูกถ้าเป็นเด็ก 3 ปี<b>ไข้สูง ซึม คอแข็ง 1 วัน</b> สงสัย bacterial meningitis',
E='BP เป็นสัญญาณชีพที่ต้องวัดในเด็กทุกราย และบอก <b>Cushing triad</b> ได้ แต่ไม่ช่วยระบุตำแหน่งก้อน — จะถูกถ้าเป็นเด็ก 8 ปีปวดหัว ตามัว <b>ปัสสาวะสีน้ำล้างเนื้อ บวม</b> สงสัย hypertensive encephalopathy'),
trap='เห็น papilledema แล้วเลือก <b>BP</b> เพราะคิดแต่ ICP สูง หรือเลือก tandem เพราะก้อนสมองเด็กมักอยู่ posterior fossa — แต่<b>เตี้ย + polyuria</b> ชี้ sella จึงต้องตรวจ<b>ลานสายตา</b>',
summary=[
'ก้อน suprasellar ในเด็ก: <b>ปวดหัว + ตามัว/ลานสายตาแคบ + เตี้ย + polyuria</b>',
'Craniopharyngioma: จาก Rathke pouch พบบ่อย 5–14 ปี CT เห็น <b>calcification + cyst</b>',
'กด chiasm ตรงกลาง → <b>bitemporal hemianopia</b> เด็กเล็กมักไม่บ่น แต่พบจากเดินชนของหรือเอียงหน้ามอง',
'ตรวจก่อนผ่าตัด: <b>cortisol, FT4, IGF-1, Na, osmolality</b> และตรวจจอตากับลานสายตา',
'ฮอร์โมนขาดหลายตัว: <b>ให้ hydrocortisone ก่อน levothyroxine</b> เพื่อเลี่ยง adrenal crisis',
'Polyuria ในเด็ก: <b>ตรวจน้ำตาลก่อน</b> แล้วดู Na กับ urine osmolality แยก AVP deficiency',
'มี papilledema หรือ focal sign: <b>ถ่ายภาพสมองก่อน LP</b> เพื่อเลี่ยง brain herniation'],
opinion='ไฟล์ไม่มีคีย์ ตอบ D <b>ความมั่นใจปานกลางถึงสูง</b> — อาการรวมกันชี้ sellar region ชัด ข้อจำกัดคือ<b>เด็ก 3 ปีตรวจลานสายตาได้หยาบ</b> และในงานจริงต้องวัด BP ทุกรายอยู่แล้ว ส่วน <b>MRI</b> ให้รายละเอียดดีกว่า CT',
mnemonic='<b>"เตี้ย + ฉี่บ่อย + ปวดหัว = ก้อนเหนือ sella → ตรวจลานสายตา"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Brain tumors in childhood; Hypopituitarism)',
variants=[
'เด็ก 7 ปีเดินเซ ปวดหัวตอนเช้า ก้อนที่ vermis → <b>medulloblastoma</b>',
'เด็กหลังผ่าตัด craniopharyngioma ปัสสาวะ 8 mL/kg/ชม. Na 152 → <b>AVP deficiency ให้ desmopressin</b>',
'เด็กชายตัวเตี้ย CT พบก้อนเหนือ sella มี calcification → <b>craniopharyngioma</b>',
'เด็กมีตากระตุก ผอมมากทั้งที่กินดี → <b>diencephalic syndrome จาก optic pathway glioma</b>'])
P[K('3')]=dict(
interp='ทารก 1 สัปดาห์มีไข้ กินไม่ได้ เขียว <b>ตัวเย็น ชีพจร 180</b> แต่<b>หัวใจ ปอดปกติ และตับไม่โต</b> = neonatal sepsis ที่เริ่มช็อก — ถามการรักษาแรก',
why='ทารกแรกเกิดที่ติดเชื้ออาจ<b>ไข้แล้วกลับตัวเย็น</b> ท้องอืด กินไม่ได้ และเขียวจากเลือดไปเลี้ยงส่วนปลายไม่พอ HR 180 กับ RR 60 คือการชดเชย ส่วน <b>BP 70/40 ยังไม่ต่ำ เพราะความดันตกเป็นสัญญาณช่วงท้าย</b> จึงเริ่มด้วย <b>isotonic crystalloid 10–20 mL/kg</b> แล้วประเมินซ้ำทุกครั้งว่าตับโตหรือมี crepitation ไหม พร้อมเพาะเชื้อและให้ <b>ampicillin + gentamicin หรือ cefotaxime ภายใน 1 ชั่วโมง</b> · ไฟล์ไม่มีคีย์ จดว่า <b>"heart lung normal … no organmegaly"</b> จึงไม่ชี้โรคหัวใจ',
wrong=dict(
A='Furosemide ลด preload ทำให้<b>ช็อกแย่ลง</b>เมื่อขาดปริมาตรเลือด — จะถูกถ้าเป็นทารก 6 สัปดาห์หายใจเร็ว เหงื่อออกขณะดูดนม <b>ตับโต ปอดมี crepitation</b> จาก VSD ขนาดใหญ่',
B='Indomethacin ปิด PDA โดยยับยั้ง prostaglandin และลดเลือดไปไตกับลำไส้ ห้ามใช้เมื่อสงสัย sepsis — จะถูกถ้าเป็น<b>ทารกเกิดก่อนกำหนด 28 สัปดาห์</b>มี PDA ที่มีผลต่อระบบไหลเวียน ไตและเกล็ดเลือดปกติ',
D='PGE1 เปิด ductus ใน <b>ductal-dependent heart disease</b> ซึ่งช็อกในสัปดาห์แรกได้เหมือนกัน แต่มักคลำชีพจรขาไม่ได้และตับโต — จะถูกถ้าเป็นทารก 7 วัน<b>ชีพจรขาเบากว่าแขน ตับโต</b> สงสัย coarctation',
E='Bicarbonate ไม่แก้ต้นเหตุของ lactic acidosis และเพิ่มภาระ CO2 กับ Na ในทารก — จะถูกถ้าเป็นทารก<b>renal tubular acidosis</b> น้ำหนักไม่ขึ้น HCO3 12 anion gap ปกติ ไม่ได้ช็อก'),
trap='เห็น<b>ทารก 1 สัปดาห์ + เขียว</b>แล้วเลือก PGE1 ทันที — ให้ดู<b>ไข้ ตัวเย็น ท้องอืด หัวใจปกติ ตับไม่โต</b>ซึ่งชี้ sepsis แต่ถ้าชีพจรขาเบา ตับโต หรือให้น้ำแล้วแย่ลง ต้องเริ่ม PGE1 โดยไม่รอ echo',
summary=[
'ทารกแรกเกิดช็อก: เปิดทางเดินหายใจ ให้ O2 → <b>crystalloid 10–20 mL/kg → เพาะเชื้อ → ยาใน 1 ชม.</b>',
'SSC Children 2026: รวมได้ถึง <b>40–60 mL/kg ในชั่วโมงแรก</b>เมื่อมี ICU และเลือก balanced crystalloid ก่อน NSS',
'หยุดให้น้ำเมื่อ<b>ตับโตขึ้น crepitation หรือหายใจแย่ลง</b> แล้วเริ่ม epinephrine หรือ norepinephrine',
'DDx ทารกช็อก 1–2 สัปดาห์: <b>sepsis · ductal-dependent CHD · CAH · metabolic · volvulus · AHT</b>',
'ตรวจเพิ่ม: <b>glucose, blood gas, lactate, Na/K, CBC, hemoculture</b>; LP เมื่ออาการคงที่',
'ชี้ coarctation/HLHS: <b>ชีพจรขาเบา SpO2 มือขวาต่างจากเท้า ตับโต หัวใจโต</b>',
'ทารกช็อก + <b>Na ต่ำ K สูง</b> = CAH ให้ NSS + <b>hydrocortisone 25 mg IV</b>'],
opinion='ไฟล์ไม่มีคีย์ ตอบ C <b>ความมั่นใจปานกลาง</b> — ผลตรวจหัวใจปกติและตัวเย็นชี้ sepsis แต่ <b>D มีเหตุผล</b>เพราะ ductus ปิดช่วงนี้และตรวจหัวใจอาจดูปกติได้ แนวทาง 2026 แนะนำ balanced crystalloid มากกว่า NSS',
mnemonic='<b>"ทารกช็อก: หัวใจปกติ ให้น้ำ · ชีพจรขาเบา ให้ PGE"</b>',
guide='Surviving Sepsis Campaign International Guidelines for Sepsis and Septic Shock in Children (2026); AHA/AAP PALS 2025; Nelson Textbook of Pediatrics 22nd ed. (Neonatal sepsis)',
variants=[
'ทารก 8 วันช็อก ชีพจรขาคลำไม่ได้ ตับโต 4 cm → <b>PGE1 infusion ทันที</b>',
'ทารกชาย 2 สัปดาห์อาเจียน Na 118 K 7.2 หัวนมคล้ำ → <b>NSS + hydrocortisone</b>',
'ทารก sepsis ได้น้ำ 40 mL/kg แล้วตับโตขึ้น BP ต่ำ → <b>หยุดน้ำ เริ่ม epinephrine</b>',
'ทารก 5 วันอาเจียนสีเขียว ท้องอืด ถ่ายเป็นเลือด และช็อก → <b>midgut volvulus ให้น้ำแล้วผ่าตัดด่วน</b>'])
P[K('4')]=dict(
interp='ทารก 8 เดือน<b>ร้องกวน อาเจียน ถ่ายเป็นเลือด</b> สัญญาณชีพปกติ เสียงลำไส้ลดลง = ลำไส้อุดตันร่วมกับเยื่อบุขาดเลือด — ถามโรคที่น่าจะเป็นที่สุดในวัยนี้',
why='Intussusception พบมากช่วง <b>3 เดือน–3 ปี โดยเฉพาะ 5–9 เดือน</b> ลำไส้ส่วนต้น (มัก <b>ileocolic</b>) มุดเข้าส่วนปลาย ดึง mesentery ไปด้วย จึงปวดบิดเป็นพัก ๆ และอาเจียนจากอุดตัน ต่อมาเลือดดำคั่งจนเยื่อบุหลุดออกเป็น<b>มูกเลือด (currant jelly)</b> เด็กเล็กมักไม่มี lead point แต่ตามหลังไวรัสที่ทำให้ Peyer patch โต ยืนยันด้วย <b>ultrasound เห็น target sign</b> แล้วดันกลับด้วย air หรือ hydrostatic enema · ไฟล์ไม่มีคีย์ และจดผลตรวจไม่จบว่า <b>"decrease bowel sound,..."</b>',
wrong=dict(
A='Food protein-induced proctocolitis ทำให้<b>มูกเลือดปนอุจจาระในทารกที่แข็งแรงดี</b> ไม่อาเจียนและไม่มีลำไส้อุดตัน — จะถูกถ้าเป็นทารก 6 สัปดาห์กินนมแม่ น้ำหนักขึ้นดี <b>มีเลือดเป็นสายในอุจจาระ</b>',
C='Salmonella ทำให้<b>ไข้และถ่ายเหลวหลายครั้ง</b> เสียงลำไส้มักเพิ่ม ไม่ใช่ลด — จะถูกถ้าเป็นทารก 8 เดือน<b>ไข้ 39.5 °C ถ่ายเหลวมีมูกเลือดวันละ 10 ครั้ง</b> หลังกินไข่ไม่สุก',
D='IBD เป็นโรคเรื้อรัง พบน้อยมากก่อน 1 ปี — จะถูกถ้าเป็นเด็ก 13 ปี<b>ถ่ายเป็นเลือดนาน 2 เดือน น้ำหนักลด โตช้า</b> และมีแผลรอบทวารหนัก',
E='Pyloric stenosis เริ่มช่วง <b>2–8 สัปดาห์</b> อาเจียนพุ่งไม่มีน้ำดี และไม่ถ่ายเป็นเลือด — จะถูกถ้าเป็นทารกชาย 5 สัปดาห์<b>อาเจียนพุ่งหลังกินนมแล้วหิวทันที</b> คลำได้ก้อนคล้ายลูกมะกอก'),
trap='เห็น <b>bloody diarrhea</b> แล้วเลือก Salmonella หรือเลือก proctocolitis เพราะสัญญาณชีพปกติ — แยกด้วย<b>ปวดเป็นพัก ๆ + อาเจียน + เสียงลำไส้ลด</b>ในวัย 5–9 เดือน และครบ triad จริงมีไม่ถึงหนึ่งในสาม',
summary=[
'Triad: <b>ปวดบิดเป็นพัก ๆ + อาเจียน + มูกเลือด</b> แต่ครบสามอย่างน้อยกว่า 1 ใน 3',
'ตรวจร่างกาย: <b>ก้อนรูปไส้กรอกที่ท้องขวาบน</b> และ RLQ ว่าง (Dance sign) บางรายมาด้วยซึมอย่างเดียว',
'วินิจฉัย: <b>US target / pseudokidney sign</b> ความไวเกือบ 100%',
'รักษา: ให้น้ำ แล้ว <b>air หรือ hydrostatic enema</b> สำเร็จราว 80–90% ซ้ำได้ราว 10%',
'ผ่าตัดทันทีเมื่อ <b>peritonitis, perforation, ช็อกไม่ดีขึ้น</b> หรือดันไม่สำเร็จ',
'อายุ <b>&lt;3 เดือนหรือ &gt;5 ปี หรือเป็นซ้ำหลายครั้ง</b> ต้องหา lead point เช่น Meckel, lymphoma, IgA vasculitis',
'Rotavirus vaccine: <b>ประวัติ intussusception เป็นข้อห้าม</b> ความเสี่ยงเพิ่มเล็กน้อยใน 1 สัปดาห์หลังเข็มแรก'],
opinion='ไฟล์ไม่มีคีย์ ตอบ B <b>ความมั่นใจสูง</b> — อายุและกลุ่มอาการตรงแบบ ไฟล์จดว่า <b>"bloody diarrhea"</b> แต่มูกเลือดของโรคนี้ปริมาณน้อย ไม่ใช่ถ่ายเหลวหลายครั้งแบบลำไส้อักเสบ',
mnemonic='<b>"5–9 เดือน ร้องเป็นพัก อ้วก มูกเลือด → US หา target"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Intussusception); American Pediatric Surgical Association systematic review: Intussusception (2021)',
variants=[
'ทารก 8 เดือนสงสัย intussusception สัญญาณชีพคงที่ ตรวจอะไรก่อน → <b>abdominal ultrasound</b>',
'US พบ target sign ไม่มี peritonitis → <b>air enema reduction</b>',
'เด็ก 6 ปีมี palpable purpura ปวดท้อง US พบ ileoileal intussusception → <b>IgA vasculitis</b>',
'ทารก intussusception ท้องแข็งเกร็ง free air → <b>ให้น้ำ ยาปฏิชีวนะ แล้วผ่าตัด</b>'])
P[K('5')]=dict(
interp='เด็กไข้สูงวันที่ 4 ปวดท้อง <b>WBC ต่ำ เกล็ดเลือดต่ำ pulse pressure แคบ</b> = dengue shock syndrome ช่วง critical phase — ถามกลไกของ shock',
why='ในไข้เลือดออก ช่วงไข้ลงราว <b>วันที่ 3–7</b> ภูมิคุ้มกันต่อเซลล์ติดเชื้อ (เด่นใน secondary infection ผ่าน ADE) ร่วมกับ <b>NS1 ทำลาย endothelial glycocalyx</b> ทำให้<b>พลาสมารั่วออกนอกหลอดเลือด 24–48 ชั่วโมง</b> จึงเกิด hypovolemic shock ที่ <b>Hct สูงขึ้น ≥20%</b> มีน้ำในช่องปอดและท้อง และ <b>pulse pressure ≤20</b> ก่อนความดันตก ปวดท้องเป็น warning sign ของการรั่ว รักษาด้วย isotonic crystalloid ปรับตาม Hct · ไฟล์ไม่มีคีย์ จดช้อยแค่ <b>"A. Cytokine"</b> กับ <b>"B. Fluid leak"</b>',
wrong=dict(
A='Cytokine เป็น<b>ต้นทางหนึ่งของการรั่ว</b> แต่การกดกล้ามเนื้อหัวใจไม่ใช่กลไกหลักของ dengue shock — จะถูกถ้าเป็นเด็กไข้เลือดออกที่ <b>EF 30% ตับโต ปอดบวมน้ำ</b> และให้น้ำแล้วแย่ลง (dengue myocarditis)',
C='เลือดออกภายในทำให้ช็อกได้แต่ <b>Hct ต้องลดลงหรือไม่สูงขึ้น</b> — จะถูกถ้าเป็นเด็กไข้เลือดออกวันที่ 5 <b>Hct ตกจาก 45 เหลือ 25%</b> ท้องอืด และให้น้ำแล้วความดันยังไม่ขึ้น',
D='Endotoxin ทำให้<b>หลอดเลือดขยาย</b> pulse pressure มักกว้างช่วงแรกและ WBC มักสูง — จะถูกถ้าเป็นเด็ก<b>ไข้ purpura ลามเร็ว มือเท้าเย็น</b> เพาะเชื้อขึ้น Neisseria meningitidis',
E='Adrenal insufficiency ทำให้ช็อกที่<b>ไม่ตอบสนองต่อน้ำ</b> พร้อม Na ต่ำ K สูง — จะถูกถ้าเป็นเด็ก<b>กิน prednisolone มานาน 6 เดือนแล้วหยุดเอง</b> มีไข้และความดันตก'),
trap='เลือก cytokine เพราะเป็น<b>ต้นเหตุระดับโมเลกุล</b> — โจทย์ถามว่า shock เกิดได้อย่างไร คำตอบคือ<b>ปริมาตรในหลอดเลือดหายไปจากการรั่ว</b> และต้องเช็ก Hct เสมอ เพราะ Hct ต่ำเปลี่ยนคำตอบเป็นเลือดออก',
summary=[
'Dengue shock = <b>plasma leakage → hypovolemia</b> รั่วนาน 24–48 ชม. ช่วงไข้ลง (วันที่ 3–7 ของไข้)',
'หลักฐานการรั่ว: <b>Hct เพิ่ม ≥20%, pleural effusion, ascites, albumin ต่ำ</b>',
'Warning signs: <b>ปวดท้อง อาเจียนมาก ซึม เลือดออกเยื่อบุ ตับโต &gt;2 cm Hct ขึ้นพร้อม plt ลด</b>',
'WBC ต่ำ <b>≤5,000 + atypical lymphocyte</b> มักนำหน้าเกล็ดเลือดต่ำ บอกว่าไข้จะลงใน 24 ชม.',
'DSS (grade III): <b>crystalloid 10 mL/kg/ชม.</b> แล้วค่อยลด; วัดความดันไม่ได้ (grade IV) <b>bolus 10 mL/kg</b>',
'ไม่ดีขึ้นให้ดู <b>ABCS: Acidosis, Bleeding, Calcium, Sugar</b>',
'หลังรั่วครบ 48 ชม. น้ำจะกลับเข้าหลอดเลือด: <b>หยุดน้ำเกลือ</b> ระวังน้ำเกินและปอดบวมน้ำ'],
opinion='ไฟล์ไม่มีคีย์ ตอบ B <b>ความมั่นใจสูง</b> — ไข้วันที่ 4 กับ WBC และ plt ต่ำเป็นไข้เลือดออกตรงแบบ ไฟล์<b>ไม่ได้จด Hct</b> ถ้าข้อสอบจริงให้ Hct ต่ำ คำตอบต้องเป็นเลือดออก แบบ MDCU73 RoB ที่ Hct 20%',
mnemonic='<b>"Hct ขึ้น = รั่ว · Hct ลง = เลือดออก"</b>',
guide='WHO SEARO Comprehensive Guidelines for Dengue/DHF, revised ed. (2011); CDC Dengue Case Management Pocket Guide (2024); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก DHF วันที่ 5 ช็อก Hct 48 → 26% → <b>ให้เลือด หาแหล่งเลือดออก</b>',
'เด็ก DHF BP 100/85 มือเท้าเย็น Hct 50% → <b>DSS เริ่ม crystalloid 10 mL/kg/ชม.</b>',
'เด็ก DHF พ้นช็อกแล้ว 48 ชม. กลับมาหอบ ปอดมี crepitation → <b>หยุดน้ำ ให้ furosemide</b>',
'เด็กไข้สูงวันที่ 2 ปวดกระบอกตา สงสัย dengue จะตรวจยืนยันด้วยอะไร → <b>NS1 antigen หรือ RT-PCR</b>'])
save(P,'data_ped','zq73A1_01')
