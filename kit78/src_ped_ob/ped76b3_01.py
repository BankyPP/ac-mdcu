from _save import save,mkap
P={}
K=lambda n:f'MDCU76|RoB|{n}'
P[K(39)]=dict(
interp="ทารกครบกำหนดอายุ 3 วัน<b>ยังไม่ถ่ายขี้เทา ท้องอืด อาเจียนเป็นน้ำดี</b> และ contrast enema เห็น rectum แคบต่อกับ<b>รอยต่อรูปกรวยและลำไส้ใหญ่ส่วนบนที่โป่ง</b> — ถามโรคที่ทำให้ลำไส้อุดตันส่วนปลาย",
why="Hirschsprung เกิดจาก neural crest cell เคลื่อนลงไม่ถึงปลายลำไส้ จึง<b>ไม่มี ganglion cell ใน submucosal และ myenteric plexus</b> เริ่มจาก rectum ขึ้นไป ส่วนนั้นหดเกร็งไม่คลาย ลำไส้ปกติด้านบนจึงโป่ง ได้ <b>transition zone รูปกรวยและ rectosigmoid ratio &lt;1</b> ทารกครบกำหนดส่วนใหญ่ถ่ายขี้เทาใน 24 ชม. เกิน 48 ชม. ต้องสงสัย ยืนยันด้วย <b>rectal suction biopsy</b> แล้วสวนล้างลำไส้ก่อนผ่าตัด pull-through · ไฟล์ไม่ได้วงคีย์ ใส่ <b>\"?\"</b> แต่ช้อยเดียวที่จดไว้คือ <b>\"Hirschsprung\"</b> พร้อมภาพ contrast enema",
wrong=dict(
B="Meconium ileus ขี้เทาเหนียวอุดที่ <b>terminal ileum</b> ลำไส้ใหญ่จึงเล็กทั้งเส้น (microcolon) ไม่มีรอยต่อที่ rectum — จะถูกถ้าเป็นทารก 2 วันที่พี่เป็น <b>cystic fibrosis</b> ฟิล์มเห็นเงาฟองสบู่ที่ท้องขวาล่างและ microcolon",
C="IHPS อุดเหนือ ampulla จึง<b>อาเจียนพุ่งไม่มีน้ำดี</b> และเริ่มอายุ 3–6 สัปดาห์ ขี้เทาออกปกติ — จะถูกถ้าเป็นทารกชาย 4 สัปดาห์ หิวหลังอาเจียน <b>คลำได้ก้อนเหมือนลูกมะกอก</b> และ Cl ต่ำ alkalosis",
D="Small left colon แคบตั้งแต่ anus ถึง <b>splenic flexure</b> แต่ rectum มักขยายได้ปกติ และหายเองหลังสวน — จะถูกถ้าเป็นทารกของ<b>แม่เบาหวาน</b> ท้องอืดวันที่ 2 รอยต่ออยู่ที่ splenic flexure แล้วถ่ายได้หลังสวน contrast",
E="Anorectal malformation วินิจฉัยจาก<b>การดูฝีเย็บ</b> และสวน contrast ทางทวารไม่ได้ถ้าไม่มีรูเปิด — จะถูกถ้าเป็นทารกแรกเกิดที่<b>ไม่มีรูทวาร</b> มีขี้เทาออกทางปัสสาวะ และกระดูก sacrum ผิดรูป"),
trap="ทุกช้อยทำให้ทารกอาเจียนหรือท้องอืดได้ คนจึงเลือกจากอาการอย่างเดียว — ให้ดู<b>ตำแหน่งที่แคบ</b>: <b>rectum แคบ = Hirschsprung · ซ้ายทั้งแถบถึง splenic flexure = small left colon · เล็กทั้งเส้น = อุดที่ ileum</b>",
summary=["Hirschsprung: <b>ไม่มี ganglion cell จาก rectum ขึ้นไป</b> ราว 80% จำกัดที่ rectosigmoid พบในชายมากกว่าหญิงราว 4 เท่า",
"อาการ: <b>ขี้เทาช้ากว่า 48 ชม. ท้องอืด อาเจียนน้ำดี</b>; เด็กโตท้องผูกเรื้อรัง โตช้า rectum ว่าง",
"ตรวจทวารหนัก: <b>หูรูดแน่น พอถอนนิ้วมีลมและอุจจาระพุ่ง</b> (blast sign)",
"ยืนยัน: <b>rectal suction biopsy</b> ไม่พบ ganglion cell, เส้นประสาทโต, acetylcholinesterase เพิ่ม, calretinin ไม่ติด",
"Contrast enema <b>ห้ามสวนล้างก่อน</b>เพราะทำให้รอยต่อหายไป และช่วงแรกเกิดอาจยังดูปกติได้",
"อันตรายสุดคือ <b>enterocolitis (HAEC)</b>: ไข้ ท้องอืด ถ่ายเหลวเหม็น → สารน้ำ ยาปฏิชีวนะ และสวนล้าง rectum",
"พบร่วมกับ <b>Down syndrome, RET mutation, Waardenburg และ central hypoventilation</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — คีย์ใส่เครื่องหมาย ? ไว้ และเว็บเติมประวัติกับช้อยอื่นให้ครบ แต่ภาพที่แปะในไฟล์และ<b>รอยต่อรูปกรวยเหนือ rectum ที่แคบ</b>ชี้ Hirschsprung ชัด โดยยังต้องยืนยันด้วย biopsy",
variants=["เด็กชาย 2 เดือนเป็น Hirschsprung มีไข้ ท้องอืด ถ่ายเหลวพุ่ง → <b>HAEC ให้ยาปฏิชีวนะและ rectal irrigation</b>",
"ทารกสงสัย Hirschsprung ต้องยืนยันด้วยอะไร → <b>rectal suction biopsy</b>",
"ทารก 1 วันอาเจียนน้ำดี ฟิล์มเห็น double bubble → <b>duodenal atresia</b>",
"ทารก 5 วันเคยถ่ายปกติ อาเจียนน้ำดีทันที → <b>malrotation with volvulus ทำ UGI ด่วน</b>"],
mnemonic="<b>\"Rectum แคบ บนโป่ง ไม่มี ganglion = Hirschsprung\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Congenital aganglionic megacolon); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020)")

P[K(40)]=dict(
interp="ทารก<b>ครรภ์ 31 สัปดาห์ หอบ grunting ภายในไม่กี่ชั่วโมงหลังเกิด</b> และภาพรังสีเป็น ground-glass กับ air bronchogram = <b>respiratory distress syndrome (RDS)</b> — ถามกลไกหลักของโรค",
why="Type II pneumocyte เริ่มสร้าง surfactant ราว 24 สัปดาห์แต่<b>พอใช้เมื่อราว 34–35 สัปดาห์</b> เมื่อขาด แรงตึงผิวสูง ตามกฎ Laplace (P = 2T/r) <b>ถุงลมเล็กจึงแฟบตอนหายใจออก</b> ปอดแข็ง เกิด shunt ขาดออกซิเจน และโปรตีนรั่วเป็น hyaline membrane รักษาด้วย <b>CPAP 6–8 cmH₂O</b> และให้ surfactant เมื่อ FiO₂ >0.30 โดยเลือกวิธี LISA ก่อน · ตรงคีย์ในไฟล์ตอบ A พร้อมจดว่า <b>\"preterm RDS\"</b>",
wrong=dict(
B="Phosphatidylinositol เด่นใน surfactant ที่<b>ยังไม่โตเต็มที่</b> ก่อนถูกแทนด้วย phosphatidylglycerol แต่เป็นเครื่องหมายของความไม่พร้อม ไม่ใช่ตัวทำให้ปอดแฟบ — <b>ไม่มีสถานการณ์ใดที่สารนี้เกินแล้วเป็นกลไกหลักของโรคปอด</b> เพราะปัญหาคือปริมาณขาด",
C="น้ำค้างในปอดคือ TTN ภาพเป็น <b>perihilar streaking และน้ำใน fissure</b> ปอดพองดี — จะถูกถ้าเป็นทารก 38 สัปดาห์<b>ผ่าคลอดก่อนเจ็บครรภ์</b> หอบเล็กน้อย แล้วหายเองใน 48 ชั่วโมง",
D="Meconium aspiration พบในทารก<b>ครบหรือเกินกำหนด</b> ภาพเป็นปื้นหยาบสลับปอดพอง — จะถูกถ้าเป็นทารก 41 สัปดาห์ <b>น้ำคร่ำเขียวข้น เล็บติดสีเขียว</b> หอบตั้งแต่เกิด",
E="Pulmonary hypoplasia ปอด<b>เล็กตั้งแต่ในครรภ์</b> จากน้ำคร่ำน้อยหรือถูกเบียด ปอดในภาพจะเล็กและลมรั่วง่าย — จะถูกถ้าเป็นทารก<b>ไม่มีไตสองข้าง น้ำคร่ำแห้ง</b> หน้าแบบ Potter หายใจล้มเหลวทันที"),
trap="ช้อย B มีชื่อ phospholipid จึงดูเข้ากับเรื่อง surfactant — จำว่า RDS คือ<b>ขาดปริมาณ surfactant ไม่ใช่มีสารตัวใดเกิน</b> และใช้<b>อายุครรภ์กับภาพ ground-glass</b> แยกจาก TTN กับ meconium",
summary=["RDS: <b>preterm + หอบใน 6 ชั่วโมงแรก + ground-glass, air bronchogram, ปอดปริมาตรน้อย</b>",
"Surfactant: <b>DPPC (lecithin) เป็นหลัก + SP-B, SP-C</b>; ปอดพร้อมเมื่อ L/S ratio ≥2 หรือพบ phosphatidylglycerol",
"เสี่ยงเพิ่ม: <b>แม่เบาหวาน (insulin กด surfactant), ชาย, ผ่าคลอดก่อนเจ็บครรภ์, asphyxia</b>",
"ป้องกัน: <b>antenatal corticosteroid</b> เมื่อเสี่ยงคลอดก่อน 34 สัปดาห์ เหมาะที่สุดคือให้ก่อนคลอด ≥24 ชั่วโมง",
"รักษา: <b>CPAP ตั้งแต่ห้องคลอด</b>; surfactant เมื่อ FiO₂ >0.30 (poractant 200 mg/kg) ทาง LISA",
"เป้า SpO₂ <b>90–94%</b> ลด ROP และให้ <b>caffeine</b> ในทารก <32 สัปดาห์ช่วยเรื่องหยุดหายใจ",
"แยกยากจาก <b>GBS pneumonia/sepsis</b> จึงมักเก็บเลือดเพาะเชื้อและให้ ampicillin + gentamicin เมื่อเสี่ยง"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ครรภ์ 31 สัปดาห์กับภาพรังสีเป็นแบบฉบับ เกณฑ์ให้ surfactant ใช้ตาม <b>European Consensus 2022 (FiO₂ >0.30)</b> ช้อย B ในไฟล์จดไม่จบ เว็บเติมเป็น phosphatidylinositol แต่ไม่กระทบคำตอบ",
variants=["หญิงครรภ์ 30 สัปดาห์เจ็บครรภ์ ป้องกัน RDS อย่างไร → <b>antenatal betamethasone/dexamethasone</b>",
"ทารก RDS ใส่ท่อ แย่ลงทันที เสียงปอดซ้ายหาย → <b>pneumothorax ระบายลมทันที</b>",
"ทารก 28 สัปดาห์ CPAP 7 ใช้ FiO₂ 0.45 หายใจเองได้ → <b>ให้ surfactant แบบ LISA</b>",
"ทารก 29 สัปดาห์ วันที่ 4 ต้องใช้ O₂ เพิ่ม murmur ชีพจรแรง → <b>PDA</b>"],
mnemonic="<b>\"ก่อน 34 สัปดาห์: Surfactant ขาด → ถุงลมแฟบ → Ground-glass\"</b>",
guide="European Consensus Guidelines on the Management of RDS: 2022 Update (Neonatology 2023); Nelson Textbook of Pediatrics 22nd ed. (RDS)")

P[K(41)]=dict(
interp="เด็ก 3 ปี <b>septic shock แล้วเลือดซึมจากรอยเจาะเลือดและมีจุดเลือดออก</b> = เลือดออกหลายแบบพร้อมกัน เข้ากับ DIC — ถามผลตรวจที่เข้ากับ<b>การใช้ clotting factor และเกล็ดเลือดจนหมด</b>",
why="ใน sepsis, endotoxin และ cytokine ทำให้ monocyte แสดง <b>tissue factor</b> กระตุ้น thrombin ทั่วร่างกาย เกิดลิ่มเลือดเล็ก ๆ พร้อมใช้ factor กับเกล็ดเลือดหมด แล้ว plasmin สลาย fibrin ต่อ ผลคือ <b>fibrinogen ต่ำ เกล็ดเลือดต่ำ PT/aPTT ยาว D-dimer สูง และมี schistocyte</b> แต่ fibrinogen เป็น acute phase reactant ระยะแรกจึงอาจปกติ ต้องดูแนวโน้ม รักษาที่ต้นเหตุก่อนด้วยยาปฏิชีวนะและการกู้ช็อก แล้วให้ส่วนประกอบเลือดเมื่อเลือดออก · ตรงคีย์ในไฟล์ตอบ A พร้อมแปะสไลด์ <b>\"pathogenesis of DIC\"</b>",
wrong=dict(
B="PT ใน DIC <b>ยาวขึ้น</b>เพราะ factor VII, X, V, II และ fibrinogen ถูกใช้หมด — <b>ไม่มีสถานการณ์ใดที่ PT สั้นเป็นหลักฐานของ DIC</b> เพราะค่าสั้นมักมาจากการเก็บเลือดไม่ดีหรือ factor สูง",
C="D-dimer เกิดเมื่อ plasmin ตัด cross-linked fibrin จึง<b>ต้องสูง</b>ใน DIC — <b>ไม่มีสถานการณ์ใดที่ D-dimer ลดลงสนับสนุน DIC</b> เพราะค่าปกติกลับช่วยค้านโรค",
D="เกล็ดเลือดใน DIC <b>ลดลงจากการถูกใช้</b> ค่าสูงพบในการอักเสบหรือขาดเหล็ก — <b>ไม่มีสถานการณ์ใดที่เกล็ดเลือดเพิ่มเป็นผลของ DIC</b> แม้ค่าเริ่มต้นสูงก็ต้องเห็นแนวโน้มลง",
E="Factor VIII ต่ำเดี่ยวคือ <b>hemophilia A</b> ซึ่ง aPTT มักยาว ส่วน DIC factor ลดหลายตัว — <b>ไม่มีสถานการณ์ใดที่แบบนี้เป็น DIC</b> เพราะ DIC ไม่เลือกใช้ factor VIII ตัวเดียวและ aPTT มักยาว"),
trap="จำสลับว่า DIC <b>\"สร้างลิ่มมาก\" แล้วค่าการแข็งตัวน่าจะสั้น</b> — ให้คิดว่าของถูกใช้หมด: <b>ทุกอย่างที่ใช้สร้างลิ่มลดลง (เกล็ดเลือด fibrinogen) เวลายาวขึ้น ส่วนเศษจากการสลาย (D-dimer) สูง</b>",
summary=["DIC: <b>เกล็ดเลือด ↓ fibrinogen ↓ PT/aPTT ↑ D-dimer ↑ + schistocyte</b> ในผู้ที่มีโรคกระตุ้น",
"สาเหตุในเด็ก: <b>sepsis (บ่อยสุด โดยเฉพาะ meningococcus), บาดเจ็บหนัก, APL, Kasabach-Merritt</b>",
"ISTH score ใช้ <b>เกล็ดเลือด D-dimer PT และ fibrinogen</b>; ≥5 คะแนน = overt DIC และต้องตรวจซ้ำเป็นระยะ",
"แยกจากโรคตับ: <b>factor VIII ปกติหรือสูงในตับวาย</b> แต่ต่ำใน DIC",
"แยกจาก HUS/TTP: มี schistocyte เหมือนกันแต่ <b>PT, aPTT และ fibrinogen ปกติ</b>",
"รักษา: <b>แก้ต้นเหตุก่อน</b>; เลือดออกหรือต้องทำหัตถการจึงให้เกล็ดเลือด FFP และ cryoprecipitate",
"Purpura fulminans: ผิวม่วงดำลามเร็วจาก <b>protein C หมด</b> พบใน meningococcemia"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ช้อยอื่นเป็นทิศตรงข้ามกับ DIC ทั้งหมด ข้อควรรู้คือ <b>fibrinogen ปกติยังไม่ตัด DIC</b> ในภาวะติดเชื้อ เว็บเติมประวัติ septic shock ให้ครบจากต้นฉบับที่จดเพียง DIC",
variants=["เด็ก sepsis เลือดออกมาก fibrinogen 60 mg/dL → <b>ให้ cryoprecipitate พร้อมรักษาการติดเชื้อ</b>",
"เด็กซีด เกล็ดเลือดต่ำ schistocyte ไตวาย แต่ PT ปกติ → <b>HUS ไม่ใช่ DIC</b>",
"วัยรุ่นเลือดออก fibrinogen ต่ำ PBS พบ Auer rod → <b>APL เริ่ม ATRA ทันที</b>",
"ทารกมีก้อนหลอดเลือดโตเร็ว เกล็ดเลือด 10,000 fibrinogen ต่ำ → <b>Kasabach-Merritt phenomenon</b>"],
mnemonic="<b>\"DIC = ของใช้หมด (Plt, Fibrinogen ↓) เวลายาว (PT, aPTT ↑) เศษล้น (D-dimer ↑)\"</b>",
guide="ISTH Scoring System for Overt DIC; Nelson Textbook of Pediatrics 22nd ed. (Disseminated intravascular coagulation)")

P[K(42)]=dict(
interp="เด็ก 3 ปี<b>ถ่ายเป็นเลือดแล้ว 1 สัปดาห์ต่อมาซีด มีจุดเลือดออก ปัสสาวะน้อย และพบ schistocyte</b> = <b>STEC-HUS</b> — ถามเซลล์ที่ถูกทำลายเป็นจุดเริ่มต้น ไม่ใช่ผลปลายทาง",
why="<b>Shiga toxin</b> จาก E. coli O157:H7 หรือ S. dysenteriae type 1 จับ <b>Gb3 receptor บน endothelium</b> ซึ่งมีมากในไตเด็ก แล้วหยุดการสร้างโปรตีนที่ 60S ribosome เซลล์บวมหลุดลอก เกล็ดเลือดเกาะเป็น microthrombi เม็ดเลือดแดงถูกฉีกเป็น schistocyte และ GFR ลด จึงครบสาม: <b>MAHA + เกล็ดเลือดต่ำ + ไตวาย</b> โดย PT/aPTT ปกติ รักษาประคับประคองและ dialysis เมื่อจำเป็น · ตรงคีย์ในไฟล์ตอบ A พร้อมสไลด์ <b>\"Shiga toxin HUS\"</b>",
wrong=dict(
B="เม็ดเลือดแดงแตกเพราะ<b>ถูกเฉือนด้วย fibrin</b> ในหลอดเลือดเล็ก ตัว membrane ปกติ — จะถูกถ้าเป็นเด็ก 6 ปี ซีดเหลืองเป็น ๆ หาย ๆ <b>ม้ามโต พบ spherocyte</b> และพ่อเคยตัดม้าม (hereditary spherocytosis)",
C="เกล็ดเลือดต่ำใน HUS เพราะ<b>ถูกใช้ไปใน microthrombi</b> ไม่ใช่ receptor เสีย — จะถูกถ้าเป็นเด็กเลือดกำเดาบ่อยตั้งแต่เล็ก <b>เกล็ดเลือดจำนวนปกติแต่ไม่เกาะกลุ่ม</b> (Glanzmann ขาด GPIIb/IIIa)",
D="GBM เป็นเป้าของ antibody ใน <b>anti-GBM disease</b> ส่วน HUS เสียที่ endothelium ซึ่งวางอยู่บน GBM — จะถูกถ้าเป็นวัยรุ่น<b>ไอเป็นเลือด ไตวายเร็ว</b> immunofluorescence เป็นเส้นตรง",
E="ไขกระดูกใน HUS ยังทำงานดี <b>reticulocyte จึงสูง</b> — จะถูกถ้าเป็นเด็กซีด มีจุดเลือดออก และติดเชื้อบ่อย โดย<b>pancytopenia, reticulocyte ต่ำ</b> และไขกระดูกโล่ง (aplastic anemia)"),
trap="เห็น schistocyte แล้วคิดว่าโรคเริ่มที่<b>เม็ดเลือดแดง</b> หรือเห็นไตวายแล้วตอบ GBM — schistocyte เป็น<b>ผลจากการวิ่งผ่านหลอดเลือดที่เสีย</b> ต้องไล่กลับว่า toxin จับอะไรก่อน คือ <b>endothelium</b>",
summary=["HUS triad: <b>MAHA (schistocyte, Coombs ลบ) + เกล็ดเลือดต่ำ + AKI</b> หลังถ่ายเป็นเลือด 5–10 วัน",
"กลไก: <b>Shiga toxin จับ Gb3 → endothelium เสีย → microthrombi</b> ในไต ลำไส้ และสมอง",
"Lab: <b>LDH สูง haptoglobin ต่ำ PT/aPTT ปกติ</b>; ส่ง stool Shiga toxin PCR และเพาะเชื้อ O157",
"เลี่ยง <b>ยาปฏิชีวนะและยาหยุดถ่าย</b>เมื่อสงสัย STEC เพราะอาจเพิ่มการปล่อยหรือคั่งของ toxin",
"รักษา: <b>ให้สารน้ำ isotonic แต่แรก คุมความดัน ให้ PRC เมื่อซีดมาก และ dialysis</b>; เลี่ยงให้เกล็ดเลือดถ้าไม่เลือดออก",
"ไม่มีประวัติถ่ายเหลวหรือเป็นซ้ำ → คิดถึง <b>atypical HUS จาก complement</b> รักษาด้วย eculizumab/ravulizumab",
"TTP: <b>ADAMTS13 <10%</b> อาการสมองเด่น ไตเสียน้อยกว่า → plasma exchange"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — กลไก Gb3 บน endothelium เป็นที่ยอมรับ ไฟล์จดคำว่า <b>\"mechanism?\"</b> กำกับไว้ จึงถามจุดเริ่มของโรค ส่วนโรคไตและเม็ดเลือดแดงแตกเป็นผลตามมา",
variants=["เด็กเป็นปอดอักเสบหนองในช่องปอด แล้วซีด ไตวาย Coombs บวก → <b>pneumococcal HUS</b>",
"เด็ก HUS ซ้ำครั้งที่ 2 ไม่มีท้องเสีย C3 ต่ำ → <b>atypical HUS ให้ eculizumab</b>",
"เด็กถ่ายเป็นเลือดหลังกินเนื้อบดดิบ ไม่มีไข้ → <b>ตรวจ Shiga toxin และงดยาปฏิชีวนะไว้ก่อน</b>",
"หญิง 17 ปีสับสน schistocyte ADAMTS13 3% → <b>TTP ทำ plasma exchange</b>"],
mnemonic="<b>\"Shiga → Gb3 → Endothelium พัง → เกล็ดเลือดอุด → เม็ดแดงฉีก → ไตวาย\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Hemolytic-uremic syndrome); IDSA Infectious Diarrhea Guidelines (2017)")

P[K(43)]=dict(
interp="เด็ก 2 ปี<b>ไข้ ไอ น้ำมูก 3 วัน</b> ภาพรังสีเป็น <b>perihilar interstitial infiltrate สองข้างร่วมกับปอดพอง</b> และไม่สำลักเวลากิน — ถามการวินิจฉัย โดยแยกปอดอักเสบไวรัสจากแบคทีเรียและการสำลัก",
why="เด็ก <5 ปีเป็นปอดอักเสบจากไวรัสมากที่สุด นำโดย <b>RSV</b> และ hMPV, influenza, parainfluenza, adenovirus เชื้อลามจากจมูกลงเยื่อบุหลอดลมฝอย ผนังบวมและเสมหะอุดบางส่วน จึงเห็น<b>เส้นรอบขั้วปอดสองข้าง ปอดพอง และ atelectasis เป็นหย่อม</b> ต่างจาก pneumococcus ที่น้ำเต็มถุงลมเป็นกลีบ รักษาประคับประคอง ให้ O₂ เมื่อต่ำ และ <b>ไม่ต้องให้ยาปฏิชีวนะเป็นประจำ</b> · ตรงคีย์ในไฟล์ตอบ A พร้อมสไลด์ <b>\"viral vs bacterial pneumonia\"</b>",
wrong=dict(
B="H-type TEF มีรูต่อโดยหลอดอาหารไม่ตัน ทำให้<b>ไอสำลักทุกครั้งที่กินน้ำ</b>และปอดอักเสบซ้ำตั้งแต่เล็ก — จะถูกถ้าเป็นทารก 4 เดือน <b>ไอและเขียวขณะดูดนม</b> ท้องอืดด้วยลม ปอดอักเสบครั้งที่ 3",
C="Pneumococcus ให้ <b>lobar consolidation ข้างเดียว</b> ไข้สูงเฉียบพลัน ไม่ค่อยมีน้ำมูกนำ — จะถูกถ้าเป็นเด็ก 4 ปีไข้ 40 °C หนาวสั่น เจ็บอก <b>ปอดขวาล่างทึบ มี air bronchogram</b> และ WBC 25,000",
D="Foreign body มัก<b>เริ่มทันทีหลังสำลัก</b> และปอดพองข้างเดียว — จะถูกถ้าเป็นเด็ก 2 ปีไอทันทีขณะกินถั่ว <b>wheeze ขวาข้างเดียว</b> ไม่มีไข้หรือน้ำมูก",
E="Pleural effusion เห็น <b>costophrenic angle ทื่อหรือปอดทึบมี meniscus</b> ฟังเสียงหายใจเบา เคาะทึบ — จะถูกถ้าเป็นเด็กปอดอักเสบได้ยา 3 วันยังไข้ <b>เจ็บอก เคาะทึบข้างขวา</b>"),
trap="ช้อย TEF ดึงให้คิดถึงการสำลัก หรือเห็นคำว่า infiltrate แล้วให้ยาปฏิชีวนะ — ดูการกระจาย: <b>สองข้างรอบขั้วปอด + ปอดพอง + น้ำมูก = ไวรัส · กลีบเดียว = แบคทีเรีย · ข้างเดียวพองหลังสำลัก = foreign body</b>",
summary=["Viral pneumonia: <b>น้ำมูกนำ ไข้ต่ำถึงปานกลาง wheeze สองข้าง</b> ภาพ interstitial รอบขั้วปอดและปอดพอง",
"Bacterial: <b>ไข้สูงฉับพลัน ดูป่วย crackle เฉพาะที่</b> lobar consolidation ± effusion",
"เชื้อตามวัย: <b>แรกเกิด GBS, E. coli · <5 ปี ไวรัสและ pneumococcus · ≥5 ปี เพิ่ม Mycoplasma</b>",
"หายใจเร็วตาม WHO: <b><2 เดือน ≥60 · 2–11 เดือน ≥50 · 1–5 ปี ≥40 ครั้ง/นาที</b>",
"ภาพรังสีและ CRP <b>แยกไวรัสกับแบคทีเรียได้ไม่เด็ดขาด</b> จึงใช้ประกอบกับอาการและการติดตาม",
"รักษาไวรัส: <b>O₂ น้ำ ดูดน้ำมูก</b>; influenza ที่ต้องนอนโรงพยาบาลให้ oseltamivir ทันที",
"รับไว้เมื่อ: <b>SpO₂ ต่ำ retraction มาก กินไม่ได้ ซึม หรืออายุน้อยกว่า 3–6 เดือน</b>"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — อายุ น้ำมูก และภาพสองข้างเข้ากับไวรัส ต้นฉบับจดเพียง <b>\"perihilar infiltration\"</b> เว็บเติมประวัติไม่สำลักเพื่อตัด TEF ถ้าไข้กลับหรือหอบมากขึ้นต้องคิดถึงแบคทีเรียซ้อน",
variants=["เด็ก 9 ปีไอแห้ง 10 วัน ไข้ต่ำ ดูไม่ป่วยมาก infiltrate สองข้าง → <b>Mycoplasma ให้ azithromycin</b>",
"ทารก 5 เดือนน้ำมูก หอบ wheeze ครั้งแรก → <b>bronchiolitis ประคับประคอง</b>",
"เด็กไข้หวัดใหญ่ดีขึ้นแล้วไข้สูงใหม่ ปอดเป็นโพรง → <b>S. aureus pneumonia</b>",
"เด็ก 3 ปีไข้สูง ปอดทึบกลีบเดียว กินได้ SpO₂ 97% → <b>amoxicillin ขนาดสูงแบบกิน</b>"],
mnemonic="<b>\"สองข้าง + พอง + น้ำมูก = Virus · กลีบเดียว + ไข้พุ่ง = Bacteria\"</b>",
guide="PIDS/IDSA Community-Acquired Pneumonia in Children Guideline; Nelson Textbook of Pediatrics 22nd ed. (Community-acquired pneumonia)")

import re
def W(n,t):   # แทรกความรู้ก่อนประโยคอ้างไฟล์ท้าย why
  P[K(n)]['why'],c=re.subn(r' · (?=ตรงคีย์|ไฟล์ไม่|คีย์ในไฟล์)',lambda m:' '+t+' · ',P[K(n)]['why'],count=1); assert c==1,n
ap=mkap(P,K)
W(39,"หากเสียตลอดลำไส้ใหญ่ (total colonic) ภาพอาจไม่เห็นรอยต่อชัด")
W(40,"ส่วน <b>antenatal corticosteroid</b> ช่วยเร่งให้ปอดสร้าง surfactant ตั้งแต่ในครรภ์ อาการหลังเกิดหนักสุดที่ 48–72 ชั่วโมง แล้วดีขึ้นเมื่อปอดเริ่มสร้างเอง")
W(42,"เด็กเล็กเสี่ยงที่สุด มักเกิด 5–10 วันหลังเริ่มท้องเสีย ตอนที่อุจจาระเริ่มดีขึ้นแล้ว จึงต้องนัดตรวจ CBC และ Cr ซ้ำ")
W(43,"ไวรัสมักเริ่มด้วยน้ำมูกและไข้ แล้วไอมากขึ้นใน 2–3 วัน ฟังได้ wheeze หรือ crackle ทั้งสองข้าง")
for n,f,i,t in [(39,'summary',2,' ต่างจากท้องผูกทั่วไปที่มีอุจจาระเต็ม rectum'),
(40,'summary',0,' อาการหนักขึ้นใน 48–72 ชั่วโมงแรก'),(40,'variants',0,' ครบคอร์ส'),
(41,'summary',0,' เช่น ติดเชื้อรุนแรง'),(41,'summary',1,' และงูพิษกลุ่มที่มีผลต่อเลือดในไทย'),(41,'summary',4,' เพราะ clotting factor ไม่ถูกใช้'),(41,'summary',6,' ต้องให้ ceftriaxone ทันที'),
(42,'variants',2,' พร้อมติดตาม CBC และ Cr'),(42,'summary',6,' และ steroid'),
(43,'summary',0,' หรือ atelectasis เป็นหย่อม'),(43,'summary',2,' และ Chlamydophila'),(43,'summary',5,' โดยไม่รอผลยืนยัน')]: ap(n,f,i,t)
save(P,'data_ped','zq76B3_01')
