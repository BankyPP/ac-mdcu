from _save import save,mkap
P={}
K=lambda n:f'MDCU78|RoB|x{n}'
P[K(1)]=dict(
interp="ทารก 7 วันกินนมแม่ <b>เหลือง ตับโต อาเจียน E. coli sepsis ต้อกระจกสองข้าง ปัสสาวะ reducing substance บวกแต่ glucose dipstick ลบ</b> — ถามโรคที่อธิบายได้ทั้งหมด",
why="Classic galactosemia ขาด <b>GALT</b> จึงสะสม galactose-1-phosphate ซึ่งเป็นพิษต่อตับ ไต และสมอง ส่วน galactose ที่เหลือเปลี่ยนเป็น <b>galactitol ทำให้เลนส์ขุ่น</b> อาการเริ่มหลังได้นมที่มี lactose ไม่กี่วัน และ<b>เสี่ยง E. coli sepsis สูง</b> ในปัสสาวะ galactose ให้ reducing substance (Clinitest) บวก แต่ <b>glucose oxidase จับเฉพาะ glucose จึงลบ</b> ต้อง<b>หยุดนมทันทีโดยไม่รอผล</b> เปลี่ยนเป็น soy formula · ไฟล์ไม่มีคีย์ จดเพียงว่า <b>\"urine reducing substance +ve\"</b> และมีช้อย galactosemia",
wrong=dict(
A="Tyrosinemia type 1 ทำให้ตับวายและ <b>renal Fanconi</b> แต่ไม่มีต้อกระจก — จะถูกถ้าเป็นทารก 3 เดือน <b>PT ยาวมาก กลิ่นกะหล่ำปลี</b> AFP สูง และ urine succinylacetone บวก",
C="Congenital hypothyroidism เหลืองนาน ท้องผูก ลิ้นโต แต่<b>ไม่มี reducing substance หรือ sepsis</b> — จะถูกถ้าเป็นทารก 3 สัปดาห์ <b>ร้องเสียงแหบ สะดือจุ่น</b> TSH 80",
D="Hereditary fructose intolerance ให้ reducing substance บวกเช่นกัน แต่เริ่มเมื่อ<b>ได้น้ำตาล/ผลไม้</b> — จะถูกถ้าเป็นทารก 6 เดือน <b>อาเจียนและน้ำตาลต่ำหลังเริ่มกล้วยบด</b>",
E="Biliary atresia ทารก<b>ดูสบายดีช่วงแรก</b> direct bilirubin สูง อุจจาระซีด — จะถูกถ้าเป็นทารก 6 สัปดาห์ <b>อุจจาระสีซีดลงเรื่อย ๆ ตับแข็ง</b> น้ำหนักขึ้นดี"),
trap="เห็น dipstick glucose ลบแล้วสรุปว่า<b>ไม่มีน้ำตาลในปัสสาวะ</b> — dipstick จับเฉพาะ glucose ส่วน <b>reducing substance จับน้ำตาลรีดิวซ์ทุกตัว</b>: บวก/ลบคู่กันแบบนี้ = <b>galactose หรือ fructose</b> แล้วดูอายุกับอาหาร",
summary=["Galactosemia: <b>เหลือง ตับโต อาเจียนหลังได้นม + ต้อกระจก oil-drop + E. coli sepsis</b>",
"ยืนยัน: <b>GALT activity ในเม็ดเลือดแดง</b> (ตรวจก่อนให้เลือด) และ gal-1-P",
"รักษา: <b>งด lactose/galactose ตลอดชีวิต</b> ใช้ soy formula; <b>ห้ามนมแม่</b>",
"ระยะยาวแม้คุมอาหาร: <b>พูดช้า สติปัญญาลด ovarian insufficiency ในหญิง</b>",
"Galactokinase deficiency: <b>ต้อกระจกอย่างเดียว</b> ตับและสมองปกติ",
"Reducing substance บวก: <b>glucose, galactose, fructose, lactose</b>; sucrose ให้ผลลบ",
"ทารกเหลือง + sepsis E. coli ทุกราย ให้นึกถึง <b>galactosemia และ UTI</b>"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ อาการเว็บเติมให้ครบ แต่ในช้อยเดิม (tyrosinemia, galactosemia, hypothyroid) มี <b>galactosemia ตัวเดียวที่ให้ reducing substance</b> ชัดเจน",
variants=["ทารก 5 วันสงสัย galactosemia ผล GALT ใช้เวลา 1 สัปดาห์ ทำอะไรก่อน → <b>หยุดนมแม่ เปลี่ยน soy formula</b>",
"เด็ก 1 ปีต้อกระจกสองข้าง ตับปกติ galactose ในเลือดสูง → <b>galactokinase deficiency</b>",
"ทารกน้ำตาลต่ำหลังกินน้ำผลไม้ aldolase B ผิดปกติ → <b>hereditary fructose intolerance</b>",
"ทารกตับวาย succinylacetone บวก → <b>nitisinone (NTBC)</b>"],
mnemonic="<b>\"นมเข้า → ตาขุ่น ตับพัง E. coli มา = Galactosemia\"</b>",
guide="International Clinical Guideline for Classical Galactosemia (2017); Nelson Textbook of Pediatrics 22nd ed. (Defects in galactose metabolism)")

P[K(2)]=dict(
interp="เด็กหญิง 12 ปี<b>คอพอกแข็งผิวขรุขระไม่เจ็บ เหนื่อย ท้องผูก โตช้า TSH 25, free T4 ต่ำ, anti-TPO บวก</b> = <b>Hashimoto thyroiditis ที่ overt hypothyroid แล้ว</b> — ถามการรักษา",
why="Hashimoto คือ T cell และ antibody (<b>anti-TPO, anti-thyroglobulin</b>) ทำลายต่อมไทรอยด์ช้า ๆ เป็นสาเหตุ hypothyroid ที่พบบ่อยสุดในเด็กโต เมื่อ<b>TSH สูงร่วมกับ free T4 ต่ำ = overt</b> ต้องทดแทนด้วย <b>levothyroxine (อายุ 6–12 ปีราว 4–5 · เกิน 12 ปีราว 2–3 mcg/kg/วัน)</b> กินท้องว่าง ปรับจาก TSH ทุก 6–8 สัปดาห์ การรักษาคืนอัตราการโตและพัฒนาการเพศ ถ้าเป็นมานานให้เริ่มขนาดต่ำ · ไฟล์ไม่มีคีย์ ผู้จดเขียนเพียงว่า <b>\"hashimoto เหมือน ac\"</b>",
wrong=dict(
B="Methimazole ยับยั้งการสร้างฮอร์โมน ใช้กับ <b>Graves disease</b> จะทำให้แย่ลง — จะถูกถ้าเป็นเด็กหญิง 12 ปี <b>ใจสั่น น้ำหนักลด ตาโปน</b> TSH &lt;0.01 และ TRAb บวก",
C="Radioactive iodine ทำลายต่อมที่<b>ทำงานเกิน</b> — จะถูกถ้าเป็นวัยรุ่น 16 ปี Graves <b>กลับเป็นซ้ำหลัง methimazole 2 ปี</b> และต่อมไม่ใหญ่มาก",
D="Thyroidectomy ใช้กับ<b>มะเร็ง ต่อมใหญ่กดทางเดินหายใจ หรือ Graves ดื้อยา</b> — จะถูกถ้าเป็นเด็ก 12 ปีก้อนแข็งข้างเดียว <b>FNA เป็น papillary carcinoma</b> ต่อมคอโต",
E="ไอโอดีนเสริมใน Hashimoto <b>กดต่อมมากขึ้น (Wolff-Chaikoff)</b> — จะถูกถ้าเป็นเด็กในพื้นที่<b>ขาดไอโอดีน คอพอกทั้งหมู่บ้าน</b> anti-TPO ลบ"),
trap="เห็นคอพอกแล้วคิดว่าเป็น<b>ไทรอยด์เป็นพิษ</b>จึงเลือก methimazole หรือคิดว่าคอพอกต้องเสริมไอโอดีน — ให้อ่าน <b>TSH ก่อน</b>: <b>TSH สูง + T4 ต่ำ = เติมฮอร์โมน</b> ไม่ว่าต่อมจะใหญ่แค่ไหน",
summary=["Hashimoto: <b>คอพอกแข็งหยุ่นผิวขรุขระ anti-TPO บวก</b> หญิงมากกว่าชาย พบมากวัยรุ่น",
"อาการในเด็กที่เด่นสุดคือ <b>โตช้าแต่น้ำหนักขึ้น</b> bone age ช้า; การเรียนมักยังปกติ",
"Overt (<b>TSH สูง T4 ต่ำ</b>) → รักษา; subclinical <b>TSH 5–10</b> → ติดตาม; &gt;10 → มักให้ยา",
"กิน levothyroxine <b>ท้องว่าง ห่างธาตุเหล็ก แคลเซียม และนมถั่วเหลือง ≥4 ชั่วโมง</b>",
"โรคที่พบร่วม: <b>T1DM, celiac, Addison (APS-2), Down, Turner</b> → คัดกรอง TSH เป็นระยะ",
"Hashitoxicosis: <b>ไทรอยด์เป็นพิษชั่วคราว</b>จากฮอร์โมนรั่ว ใช้แค่ β-blocker",
"ก้อนเด่นหรือโตเร็วในต่อม Hashimoto → <b>ultrasound และ FNA</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> ต่อโจทย์ที่เว็บแต่ง — ไฟล์จดแค่ชื่อโรค ข้อสอบจริงอาจถาม<b>การวินิจฉัย (anti-TPO)</b> หรือพยาธิวิทยา (lymphocytic infiltration, Hürthle cell) ควรรู้ทั้งสามมุม",
variants=["เด็กหญิง 11 ปีคอพอก TSH 3 free T4 ปกติ anti-TPO บวก → <b>ไม่ต้องให้ยา ตรวจ TSH ทุก 6–12 เดือน</b>",
"เด็ก Hashimoto ได้ levothyroxine แล้วเหนื่อยเพลีย ความดันต่ำ ผิวคล้ำ → <b>Addison disease ให้ hydrocortisone ก่อน</b>",
"ทารกแรกเกิด TSH คัดกรอง 60 → <b>ยืนยันและเริ่ม levothyroxine 10–15 mcg/kg/วันทันที</b>",
"เด็ก T1DM ส่วนสูงเริ่มช้าลง → <b>ตรวจ TSH และ celiac serology</b>"],
mnemonic="<b>\"Hashi = Hypo = Hormone เติม\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Thyroiditis; Hypothyroidism); ATA Guidelines for the Treatment of Hypothyroidism (2014)")

P[K(3)]=dict(
interp="ทารกครบกำหนดแข็งแรงมี<b>ปากแหว่งข้างเดียวแบบสมบูรณ์ เพดานปกติ</b> — ถามเวลาที่เหมาะสำหรับ<b>ผ่าตัดซ่อมริมฝีปากครั้งแรก</b>",
why="ผ่าตัดเร็วเกินไปเสี่ยงดมยาและเนื้อเยื่อเล็กเย็บยาก ช้าเกินไปกระทบการกิน ความผูกพัน และรูปหน้า จุดสมดุลคือ<b>ราว 3 เดือน (10–12 สัปดาห์)</b> ใช้ <b>กฎ 10: อายุ 10 สัปดาห์ น้ำหนัก 10 ปอนด์ (~4.5 kg) Hb 10 g/dL</b> ก่อนหน้านั้นอาจใช้เทปหรือ nasoalveolar molding ช่วยดึงขอบเข้าหากัน ส่วน<b>เพดานซ่อมที่ 9–12 เดือน</b> ก่อนเริ่มพูดเป็นคำ · ไฟล์ไม่มีคีย์ ผู้จดเขียนเพียงว่า <b>\"cleft lip ac\"</b> โดยไม่มีช้อย",
wrong=dict(
A="48 ชั่วโมงแรก<b>เสี่ยงดมยาสูงและยังไม่ได้หาโรคร่วม</b> ผลความสวยงามก็ไม่ดีกว่า — จะถูกถ้าเป็นภาวะที่ต้องผ่าด่วนแรกเกิด เช่น <b>gastroschisis</b> ที่ลำไส้อยู่นอกท้อง",
C="12 เดือน<b>ช้าเกินสำหรับริมฝีปาก</b> แต่เป็นขอบบนของการซ่อมเพดาน — จะถูกถ้าเป็นเด็ก<b>เพดานโหว่</b>อายุ 11 เดือน กำลังเริ่มออกเสียงพยัญชนะ",
D="4 ปีเป็นช่วงพิจารณา<b>แก้เสียงขึ้นจมูกหรือแต่งแผลเป็น</b> ไม่ใช่ซ่อมครั้งแรก — จะถูกถ้าเป็นเด็ก 4 ปีหลังซ่อมเพดานแล้ว <b>velopharyngeal insufficiency</b> ฝึกพูดไม่ดีขึ้น",
E="หลัง 6 ปีเป็นเวลาของ <b>alveolar bone graft (7–11 ปี)</b> ก่อนเขี้ยวแท้ขึ้น — จะถูกถ้าเป็นเด็ก 8 ปี <b>เหงือกแหว่ง ฟันเขี้ยวกำลังจะขึ้น</b> ผ่านช่องแหว่ง"),
trap="จำสลับระหว่าง<b>ริมฝีปากกับเพดาน</b> จึงเลือก 12 เดือน — ให้ผูกกับหน้าที่: <b>ปาก = กินและหน้าตา → 3 เดือน</b> · <b>เพดาน = พูด → ก่อน 1 ขวบ</b>",
summary=["Timeline: <b>3 เดือน ริมฝีปาก · 9–12 เดือน เพดาน · 4–6 ปี แก้เสียง · 7–11 ปี bone graft · จบการโต orthognathic</b>",
"กฎ 10: <b>10 สัปดาห์ 10 ปอนด์ Hb 10</b> และต้องไม่มีการติดเชื้อ",
"เพดานแยกจากปาก: <b>เพดานโหว่เดี่ยวสัมพันธ์กับ syndrome มากกว่า</b>จึงต้องตรวจหัวใจและ genetics",
"ความเสี่ยงเป็นซ้ำ: พี่น้องหรือพ่อแม่เป็น 1 คน <b>ราว 3–5%</b>; 2 คนขึ้นไปเพิ่มเป็นราว 10–15%",
"ปากแหว่งอย่างเดียว<b>ให้นมแม่ได้</b> ใช้เต้านมอุดรอยแยก",
"ดูแลโดย<b>ทีมสหสาขา</b>: ศัลยกรรม ทันตกรรม ENT ฝึกพูด จิตวิทยา พันธุศาสตร์",
"หลังผ่าตัด: <b>ป้องกันมือจับแผล</b> ให้นมต่อได้ และทำความสะอาดแผลด้วย NSS"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> ต่อโจทย์ที่เว็บแต่ง — ไฟล์มีแค่คำว่า cleft lip ac จึง<b>ไม่รู้คำถามจริง</b> บางศูนย์ผ่าเร็วกว่านี้ แต่ราว 3 เดือนยังเป็นคำตอบมาตรฐานของข้อสอบ",
variants=["ทารก 10 สัปดาห์ปากแหว่ง น้ำหนัก 4.6 kg Hb 8 → <b>แก้ซีดก่อนผ่าตัด</b>",
"เด็ก 10 เดือนเพดานโหว่ แข็งแรง → <b>palatoplasty ± ใส่ท่อระบายหู</b>",
"เด็ก 5 ปีซ่อมเพดานแล้วเสียงขึ้นจมูกมาก → <b>ประเมิน velopharyngeal insufficiency</b>",
"พ่อแม่ปกติมีลูกคนแรกปากแหว่ง ถามโอกาสลูกคนต่อไป → <b>ราว 3–5% และแนะนำ folic acid</b>"],
mnemonic="<b>\"ปาก 3 เดือน เพดานก่อนขวบ เหงือกก่อนเขี้ยว\"</b>",
guide="ACPA Parameters for Evaluation and Treatment of Patients with Cleft Lip/Palate (2018); Nelson Textbook of Pediatrics 22nd ed. (Cleft lip and palate)")

P[K(4)]=dict(
interp="ทารก<b>เกินกำหนด น้ำคร่ำมีขี้เทาข้น หอบ ภาพรังสีปอดโป่งสลับฝ้าหยาบไม่สมมาตร</b> = <b>meconium aspiration syndrome</b> — ถามกลไกที่ทำให้<b>ปอดโป่ง (hyperinflation)</b>",
why="ขี้เทาเหนียวเข้าหลอดลม ถ้า<b>อุดบางส่วน</b> ตอนหายใจเข้าหลอดลมกว้างลมผ่านได้ แต่ตอนออกหลอดลมแคบลงลมออกไม่ได้ เรียก <b>ball-valve effect → air trapping → ปอดโป่ง</b>และเสี่ยง pneumothorax ถ้า<b>อุดหมด</b>จะเกิด atelectasis จึงเห็นภาพสลับกัน ขี้เทายัง<b>ทำลาย surfactant ทำให้ปอดอักเสบทางเคมี</b> และกระตุ้น <b>PPHN</b> · ไฟล์ไม่มีคีย์ จดเพียงว่า <b>\"MAS x-ray ถาม mechanism\"</b>",
wrong=dict(
B="ขาด surfactant ทำให้<b>ถุงลมแฟบ ปอดเล็กลง</b> ภาพเป็น ground-glass ตรงข้ามกับปอดโป่ง — จะถูกถ้าเป็นทารก <b>29 สัปดาห์ หอบตั้งแต่เกิด</b> ภาพ reticulogranular และ air bronchogram",
C="น้ำในปอดค้างคือ <b>TTN</b> ปอดโป่งเล็กน้อยแต่มีน้ำใน fissure ไม่หยาบ — จะถูกถ้าเป็นทารก<b>ผ่าคลอดก่อนเจ็บครรภ์</b> RR 80 ดีขึ้นใน 48 ชั่วโมง",
D="Pulmonary hypoplasia ปอด<b>เล็ก</b>จากน้ำคร่ำน้อยหรือถูกกด — จะถูกถ้าเป็นทารก <b>renal agenesis</b> หน้าแบน แขนขาผิดรูป น้ำคร่ำน้อยมาก (Potter)",
E="Congenital lobar overinflation โป่ง<b>กลีบเดียว</b> มักเป็น left upper lobe — จะถูกถ้าเป็นทารก 3 สัปดาห์<b>หอบมากขึ้นช้า ๆ</b> ภาพกลีบบนซ้ายโป่งดัน mediastinum"),
trap="จำว่า MAS ทำให้ <b>surfactant เสีย</b> จึงเลือก B — จริงทั้งคู่ แต่คำถามถามกลไกของ<b>ปอดโป่ง</b>: <b>surfactant ขาด = แฟบ</b> · <b>อุดบางส่วน = โป่ง</b>",
summary=["กลไก MAS 4 ข้อ: <b>อุดกั้นหลอดลม · chemical pneumonitis · surfactant inactivation · PPHN</b>",
"อุดบางส่วน → <b>air trapping/pneumothorax</b>; อุดหมด → <b>atelectasis, V/Q mismatch</b>",
"เสี่ยง: <b>อายุครรภ์ ≥41–42 สัปดาห์, SGA, fetal distress</b>; preterm แทบไม่พบ",
"ห้องคลอด (NRP 8): ทารกไม่ตื่นตัว → <b>ขั้นตอนปกติและ PPV</b> ไม่ดูดผ่านท่อเป็นประจำ",
"รักษา: <b>O2/CPAP → ventilator (expiratory time พอ) → surfactant → iNO → ECMO</b>",
"PPHN: <b>SpO2 มือขวาสูงกว่าเท้า ≥10%</b> ยืนยันด้วย echo",
"X-ray เทียบ: <b>RDS ground-glass ปอดเล็ก · TTN fissure · MAS หยาบสลับโป่ง · GBS คล้าย RDS</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> ต่อโจทย์นี้ — ไฟล์จดแค่ว่าถามกลไกจากภาพ MAS ถ้าข้อสอบจริงถาม<b>กลไกโดยรวม</b>ของภาวะพร่องออกซิเจน อาจต้องตอบ V/Q mismatch หรือ PPHN",
variants=["ทารก MAS ใส่เครื่องช่วยหายใจ SpO2 ตกฉับพลัน เสียงปอดซ้ายหาย → <b>tension pneumothorax ระบายทันที</b>",
"ทารกขี้เทาข้น ตื่นตัว ร้องดัง → <b>ให้อยู่กับแม่และสังเกตอาการ</b>",
"ทารก MAS SpO2 มือ 94% เท้า 78% ใช้ O2 100% → <b>PPHN ให้ inhaled nitric oxide</b>",
"ทารกขี้เทาข้น ตัวอ่อน ไม่หายใจ → <b>PPV ภายใน 60 วินาที</b>"],
mnemonic="<b>\"Meconium = ลิ้นบอล: เข้าได้ ออกไม่ได้ → โป่ง\"</b>",
guide="AAP/AHA Textbook of Neonatal Resuscitation 8th ed. (2021); Nelson Textbook of Pediatrics 22nd ed. (Meconium aspiration)")

P[K(5)]=dict(
interp="เด็กชาย 18 เดือน<b>อดอาหาร 24 ชั่วโมงแล้วซึม น้ำตาล 30 แต่ ketone ต่ำผิดคาด AST/ALT และ ammonia สูงเล็กน้อย</b> = <b>hypoketotic hypoglycemia</b> — ถามกลุ่มโรคพันธุกรรมเมตาบอลิก",
why="เมื่ออดนาน glycogen หมด ร่างกายต้อง<b>สลายไขมันผ่าน β-oxidation ในไมโทคอนเดรียให้เป็น ketone</b> ถ้าขั้นนี้เสีย (เช่น <b>MCAD deficiency</b>) จะไม่มี ketone และไม่มีพลังงานพอทำ gluconeogenesis จึงน้ำตาลต่ำ<b>พร้อม ketone ต่ำ</b> ไขมันคั่งตับทำให้ ALT สูงคล้าย Reye syndrome ยืนยันด้วย <b>acylcarnitine profile (C8 สูงใน MCAD)</b> รักษาด้วย dextrose และห้ามอดนาน · ไฟล์ไม่มีคีย์ จดว่า <b>\"ketone ต่ำ น้ำตาลต่ำ\"</b> พร้อมช้อย Fatty acid oxidation",
wrong=dict(
B="GSD type I น้ำตาลต่ำ<b>เร็วหลังอดแค่ 3–4 ชั่วโมง</b> มี lactate, uric acid, TG สูง และตับโตมาก — จะถูกถ้าเป็นทารก 5 เดือน <b>แก้มตุ๊กตา ตับโต 8 cm</b> lactate 9",
C="MSUD สะสม branched-chain amino acid ทำให้<b>ketone สูงและปัสสาวะกลิ่นน้ำเชื่อม</b> — จะถูกถ้าเป็นทารก 6 วัน <b>ซึม เกร็งสลับอ่อน</b> กลิ่นน้ำตาลไหม้ leucine สูง",
D="Urea cycle disorder เด่นที่ <b>ammonia สูงมาก + respiratory alkalosis</b> น้ำตาลปกติ — จะถูกถ้าเป็นทารก 3 วัน <b>ซึม หอบ ammonia 900</b> pH 7.5",
E="Galactosemia เริ่มใน<b>สัปดาห์แรกหลังได้นม</b> มีต้อกระจกและเหลือง — จะถูกถ้าเป็นทารก 8 วัน <b>ตับวาย E. coli sepsis</b> reducing substance บวก"),
trap="เห็นน้ำตาลต่ำแล้วคิดถึง <b>glycogen storage</b> ทันที — ให้ดู <b>ketone เป็นตัวแยก</b>: <b>ketone ต่ำ = FAO หรือ insulin เกิน</b> · ketone สูง = GSD 0/III, ketotic hypoglycemia, organic acidemia",
summary=["Hypoglycemia + ketone ต่ำ: <b>FAO defect (FFA สูง) หรือ hyperinsulinism (FFA ต่ำ)</b>",
"FAO: <b>อดนานหรือป่วยแล้วซึม · ตับโต ALT สูง · CK/กล้ามเนื้อหัวใจผิดปกติใน long-chain</b>",
"เก็บ <b>critical sample ขณะน้ำตาลต่ำ</b>: glucose, insulin, ketone, FFA, cortisol, GH, lactate, ammonia, acylcarnitine",
"MCAD: <b>C8 acylcarnitine สูง</b> พบ 3 เดือน–2 ปี; ตายกะทันหันได้ คัดกรองด้วย tandem MS",
"รักษาฉุกเฉิน: <b>dextrose 10% 2–5 mL/kg แล้วหยด GIR 8–10 mg/kg/นาที</b>",
"ป้องกัน: <b>ห้ามอดเกิน 8–12 ชั่วโมง (ตามอายุ)</b> ป่วยกินไม่ได้ต้องมาให้ dextrose",
"MCAD ห้ามใช้ <b>MCT oil</b> แต่ใน long-chain defect กลับใช้ MCT เป็นพลังงาน"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ แต่คำใบ้คู่ <b>\"ketone ต่ำ น้ำตาลต่ำ\"</b> กับช้อยที่จดไว้ตรงกันพอดี ถ้าเป็นแรกเกิดตัวโตต้องคิดถึง hyperinsulinism แทน",
variants=["ทารกแรกเกิด 4.5 kg แม่ไม่เป็นเบาหวาน ต้องใช้ GIR 15 ketone ต่ำ → <b>congenital hyperinsulinism ให้ diazoxide</b>",
"เด็ก 3 ปีผอม น้ำตาลต่ำตอนเช้าหลังป่วย ketone 4+ → <b>ketotic hypoglycemia ให้กินก่อนนอน</b>",
"ทารก 2 วันซึม pH 7.1 AG 30 ketone สูง ammonia 400 → <b>organic acidemia</b>",
"เด็ก MCAD อาเจียนกินไม่ได้ 6 ชั่วโมง น้ำตาล 85 → <b>ให้ dextrose IV ทันที ไม่รอน้ำตาลตก</b>"],
mnemonic="<b>\"อดแล้วต่ำ ไร้ ketone = เผาไขมันไม่ได้\"</b>",
guide="ACMG ACT Sheets (Elevated C8: MCAD Deficiency); Nelson Textbook of Pediatrics 22nd ed. (Defects in fatty acid oxidation; Hypoglycemia)")

P[K(6)]=dict(
interp="ทารก 2 สัปดาห์<b>ทราบว่าเป็น CAH ชนิดเสียเกลือ ซึม สั่น DTX 37, Na 124, K 6.8</b> เปิดเส้นแล้ว = <b>adrenal crisis ที่มี symptomatic hypoglycemia</b> — ถามการรักษาแรก",
why="ขาด cortisol ทำให้ gluconeogenesis ลด น้ำตาลจึงต่ำ และขาด aldosterone ทำให้เสีย Na คั่ง K คำตอบเว็บคือ <b>hydrocortisone IV 50–100 mg/m² (ทารกราว 25 mg)</b> เพราะแก้ต้นเหตุของทุกค่าพร้อมกัน แต่ฤทธิ์เพิ่มน้ำตาลใช้เวลาเป็นชั่วโมง ในทางปฏิบัติจึงต้อง<b>ให้ dextrose ทันทีคู่กัน</b> โดยทารกใช้ <b>D10W 2–5 mL/kg</b> แล้วตามด้วย D5–D10/NSS 10–20 mL/kg · ไฟล์ไม่มีคีย์ จดช้อยไว้สองข้อคือ <b>\"25% dextrose\"</b> และ <b>\"Hydrocortisone\"</b>",
wrong=dict(
A="Dextrose แก้น้ำตาลได้<b>เร็วที่สุดและจำเป็นจริง</b> แต่ D25 เข้มเกินสำหรับทารก (ใช้ D10) และไม่แก้ cortisol — จะถูกถ้าเป็นเด็ก 5 ปีเบาหวาน<b>ฉีด insulin เกิน ซึม DTX 35</b>",
C="Fludrocortisone เป็นยากินสำหรับ<b>ระยะยาว</b> ออกฤทธิ์ช้าและไม่แก้น้ำตาล — จะถูกถ้าเป็นทารกคนเดิม<b>หลังพ้น crisis กินได้</b> และลด hydrocortisone แล้ว",
D="3% NaCl ใช้เมื่อ <b>ชักหรือโคมาจาก Na ต่ำ</b> รายนี้ซึมสั่นจากน้ำตาลต่ำ และ NSS เพียงพอ — จะถูกถ้าเป็นทารกชงนมผิดสัดส่วน <b>Na 112 ชักไม่หยุด</b> น้ำตาลปกติ",
E="Insulin ลด K ได้แต่<b>น้ำตาล 37 จะตกถึงชีวิต</b> และ K จะลดเองเมื่อได้ steroid กับ NSS — จะถูกถ้าเป็นเด็กไตวาย <b>K 7.5 น้ำตาล 120</b> หลังได้ calcium"),
trap="เลือกทีละค่าตาม lab (dextrose, 3% NaCl หรือ insulin) โดยไม่เห็นว่า<b>ทุกค่ามาจากขาด cortisol/aldosterone</b> — แต่อย่าลืมว่าในคนไข้จริง <b>dextrose ห้ามรอ</b> ต้องให้พร้อม hydrocortisone",
summary=["Adrenal crisis ต้องได้ <b>3 อย่างพร้อมกัน: Dextrose + NSS + Hydrocortisone</b>",
"น้ำตาลต่ำมีอาการ: ทารก <b>D10W 2–5 mL/kg</b> · เด็กโต D25W 2–4 mL/kg · แล้วหยดต่อเนื่อง",
"Hydrocortisone bolus: <b>ทารก 25 mg · วัยเรียน 50 mg · วัยรุ่น 100 mg</b> IV/IM",
"ต่อด้วย <b>50–100 mg/m²/วัน แบ่งทุก 6 ชั่วโมง</b> แล้วลดเมื่อดีขึ้น",
"ขนาดสูง (≥50 mg/m²/วัน) <b>มีฤทธิ์ mineralocorticoid พอ</b> จึงยังไม่ต้องใช้ fludrocortisone",
"K สูงใน CAH มักทนได้ดี แต่ถ้า <b>ECG ผิดปกติให้ calcium gluconate</b>",
"ตรวจน้ำตาลทุก <b>30–60 นาที</b> และ Na ทุก 2–4 ชั่วโมง ไม่ให้ Na ขึ้นเกิน 8–10 mEq/L/วัน"],
opinion="ไม่เห็นด้วยเต็มที่กับคำตอบเว็บ B — ไฟล์ไม่มีคีย์ และทารก<b>มีอาการจากน้ำตาล 37</b> ซึ่งต้องแก้ทันที ถ้าถามว่า \"ให้อะไรก่อนเป็นอย่างแรก\" ผมเอนไปทาง <b>dextrose (A)</b> แล้วตามด้วย hydrocortisone ในไม่กี่นาที",
variants=["ทารก CAH ชักจากน้ำตาล 20 ยังเปิดเส้นไม่ได้ → <b>glucagon IM หรือ dextrose ทาง IO และ hydrocortisone IM</b>",
"เด็ก CAH 6 ปีจะผ่าตัดไส้เลื่อน → <b>stress-dose hydrocortisone ก่อนดมยา</b>",
"ทารก crisis K 8.2 QRS กว้าง → <b>calcium gluconate IV ทันที</b>",
"เด็กกิน prednisolone 6 เดือนแล้วหยุดเอง ช็อก น้ำตาลต่ำ → <b>secondary adrenal insufficiency ให้ hydrocortisone</b>"],
mnemonic="<b>\"SSS: Sugar + Salt + Steroid\"</b> ให้พร้อมกัน",
guide="Endocrine Society CAH Guideline (2018); Nelson Textbook of Pediatrics 22nd ed. (Adrenal insufficiency; Hypoglycemia)")

P[K(7)]=dict(
interp="ทารก 2 เดือน<b>ไข้ ไอ wheeze 2 วัน แต่เลี้ยงไม่โต เหงื่อออกตอนดูดนมมาหลายสัปดาห์ holosystolic murmur และตับโต</b> — ถามโรคพื้นฐานที่ซ่อนอยู่ใต้อาการหวัด",
why="เมื่ออายุ <b>4–8 สัปดาห์ pulmonary vascular resistance ลดลง</b> เลือดจึงไหลผ่าน VSD ขนาดใหญ่จากซ้ายไปขวามากขึ้น ปอดคั่งเลือดและหัวใจซ้ายรับภาระ เกิด<b>หัวใจวาย: หอบ เหงื่อออกขณะดูดนม น้ำหนักไม่ขึ้น ตับโต</b> หลอดลมที่บวมและถูกกดทำให้ <b>cardiac wheeze</b> ไวรัสเพียงกระตุ้นให้อาการชัด ตรวจ CXR (หัวใจโต) และ echo รักษาด้วย furosemide · ไฟล์ไม่มีคีย์ จดเพียงว่า <b>\"2 เดือน ไข้ systolic murmur, wheeze\"</b>",
wrong=dict(
B="Bronchiolitis อธิบายไข้กับ wheeze ได้ แต่<b>ไม่อธิบาย murmur ตับโต และเลี้ยงไม่โตหลายสัปดาห์</b> — จะถูกถ้าเป็นทารก 4 เดือน<b>แข็งแรงมาก่อน</b> น้ำมูก 3 วันแล้ว wheeze ตับไม่โต",
C="Infantile asthma ไม่วินิจฉัยใน<b>ทารก 2 เดือน</b>และไม่มี murmur — จะถูกถ้าเป็นเด็ก 3 ปี <b>wheeze ซ้ำ ๆ แม้ไม่เป็นหวัด</b> มี eczema และแม่เป็น asthma",
D="ทารก 2 เดือน<b>ยังหยิบของเข้าปากไม่ได้</b> และอาการเป็นทันที — จะถูกถ้าเป็นเด็ก 18 เดือน <b>สำลักถั่วแล้ว wheeze ข้างเดียว</b> เสียงปอดลดข้างนั้น",
E="Vascular ring ให้<b>เสียง stridor/wheeze ตลอดตั้งแต่แรกเกิด กลืนลำบาก</b> ไม่ทำให้หัวใจวาย — จะถูกถ้าเป็นทารก 3 เดือน <b>stridor สองระยะ แหงนคอตลอด</b> barium เห็นรอยกด"),
trap="เห็นไข้ + wheeze ในทารกแล้วตอบ bronchiolitis ทันที — ให้ถาม <b>อาการก่อนป่วย</b>: <b>เหงื่อออกตอนดูดนม น้ำหนักไม่ขึ้น murmur ตับโต = หัวใจวาย</b> และ salbutamol จะไม่ช่วย",
summary=["VSD ใหญ่แสดงอาการ <b>4–8 สัปดาห์</b> เมื่อ PVR ลด; แรกเกิดมักไม่ได้ยิน murmur",
"หัวใจวายในทารก: <b>ดูดนมนาน เหงื่อออก หายใจเร็ว ชีพจรเร็ว ตับโต น้ำหนักไม่ขึ้น</b>",
"VSD: <b>holosystolic ที่ LLSB</b>; รูเล็กเสียงดังแต่ไม่มีอาการ; ใหญ่มี mid-diastolic rumble ที่ apex",
"รักษา: <b>furosemide ± ACEI/digoxin + นมพลังงานสูง 120–150 kcal/kg/วัน</b>",
"ผ่าตัดปิดเมื่อ<b>หัวใจวายดื้อยา โตไม่ดี หรือ pulmonary hypertension</b> มักก่อน 6–12 เดือน",
"ไม่ปิด → <b>Eisenmenger syndrome</b>: เขียว นิ้วปุ้ม P2 ดัง ปิดรูไม่ได้แล้ว",
"ทารก CHD ที่มีผลต่อการไหลเวียน: ให้ <b>RSV prophylaxis (nirsevimab)</b> และวัคซีนครบ"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลาง</b> — ไฟล์ไม่มีคีย์หรือช้อย จดแค่ไข้ systolic murmur และ wheeze เว็บเติมอาการหัวใจวาย ข้อสอบจริงอาจถามเพียง <b>\"ส่งตรวจอะไร\"</b> ซึ่งควรเป็น CXR/echo",
variants=["ทารก 3 เดือน VSD หัวใจวาย น้ำหนักไม่ขึ้นแม้ได้ยาเต็มที่ → <b>ผ่าตัดปิด VSD</b>",
"เด็ก 4 ปี VSD เสียงดัง 4/6 มี thrill โตดี ไม่มีอาการ → <b>รูเล็ก ติดตามได้ มักปิดเอง</b>",
"ทารก 10 วันช็อก คลำ femoral pulse ไม่ได้ → <b>coarctation ให้ prostaglandin E1</b>",
"ทารก Down 2 เดือนหอบ ตับโต ECG superior axis → <b>AVSD</b>"],
mnemonic="<b>\"Wheeze + ตับโต + เหงื่อตอนดูดนม = หัวใจ ไม่ใช่หลอดลม\"</b>",
guide="Park's Pediatric Cardiology for Practitioners 7th ed. (2021); Nelson Textbook of Pediatrics 22nd ed. (Ventricular septal defect)")

P[K(8)]=dict(
interp="ให้หาคู่ที่<b>จับผิด</b> จากห้าคู่คนละเรื่อง: ยาระบาย DMD, Alagille, asthma และ biliary atresia — ต้องรู้<b>กลไกหรือจุดจำหลัก</b>ของแต่ละคู่",
why="<b>Polyethylene glycol (PEG) เป็น osmotic laxative</b> ไม่ใช่ bulk-forming โมเลกุลใหญ่ไม่ถูกดูดซึม อุ้มน้ำไว้ในลำไส้ทำให้อุจจาระนิ่ม เป็น<b>ยาแรกของ functional constipation ในเด็ก</b> ทั้งช่วงเอาอุจจาระที่อุดออก (1–1.5 g/kg/วัน 3–6 วัน) และช่วงคุม (0.4–0.8 g/kg/วัน) ส่วน <b>bulk-forming คือ psyllium, methylcellulose</b> คู่อื่นถูกทั้งหมด · ไฟล์ไม่มีคีย์ จดเป็นคู่ 4 แถว รวมถึง <b>\"Polyethelene glycol - Bulgh forming agent\"</b> เว็บจึงตีความเป็นข้อจับคู่ผิด",
wrong=dict(
B="ข้อความถูก: <b>prednisolone 0.75 mg/kg/วัน</b> (หรือ deflazacort) เป็นยาหลักของ Duchenne ยืดเวลาที่เดินได้ ชะลอหลังคดและการหายใจเสื่อม แม้ไม่ได้แก้ยีน",
C="ข้อความถูก: Alagille (<b>JAG1/NOTCH2</b>) มี <b>interlobular bile duct น้อย</b> ร่วมกับ peripheral PS, butterfly vertebrae และ posterior embryotoxon จึงเหลืองและคัน",
D="ข้อความถูก: <b>wheeze แม้ไม่เป็นหวัด</b>เป็น minor criterion ของ Asthma Predictive Index เพิ่มโอกาสเป็น asthma ต่อเนื่อง ต่างจาก viral-induced wheeze",
E="ข้อความถูก: <b>Kasai portoenterostomy</b> ต่อลำไส้กับขั้วตับให้น้ำดีไหล ได้ผลดีเมื่อทำก่อนอายุ <b>30–45 วัน และไม่ควรเกิน 60 วัน</b>"),
trap="เห็น PEG ทำให้อุจจาระ<b>มากและนิ่มขึ้น</b>จึงคิดว่าเป็น bulk-forming — ให้จำจากกลไก: <b>PEG/lactulose ดึงน้ำ = osmotic</b> · <b>ใยอาหารพองตัว = bulk</b> · senna/bisacodyl = stimulant",
summary=["Osmotic: <b>PEG, lactulose, milk of magnesia</b>; Stimulant: <b>senna, bisacodyl</b>; Bulk: <b>psyllium</b>",
"Functional constipation (Rome IV): <b>≥2 ข้อ นาน 1 เดือน</b> เช่น ถ่าย ≤2 ครั้ง/สัปดาห์ กลั้น ก้อนใหญ่ เล็ด",
"ลำดับ: <b>disimpaction → maintenance ≥2 เดือน → ค่อย ๆ ลด</b> + ฝึกนั่งหลังอาหาร",
"API (≥4 wheeze/ปี +): Major <b>พ่อแม่ asthma, atopic dermatitis</b>; Minor <b>wheeze นอกหวัด, eosinophil ≥4%, AR</b>",
"DMD: <b>CK สูงมาก Gowers sign</b> ยาหลักคือ steroid ร่วมกับดูแลหัวใจและปอด",
"Alagille เทียบ biliary atresia: <b>ท่อน้ำดีน้อย เทียบกับ ท่อน้ำดี proliferation</b>",
"ท้องผูกที่ต้องสืบค้น: <b>ขี้เทาช้า โตช้า ท้องอืดมาก สันหลังผิดปกติ เริ่มก่อน 1 เดือน</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลาง</b> — PEG เป็น osmotic แน่นอน แต่ไฟล์จดเป็น 4 แถวไม่มีโจทย์ อาจเป็น<b>คำตอบของ 4 ข้อแยกกัน</b> ไม่ใช่ข้อจับคู่ผิดก็ได้",
variants=["เด็ก 5 ปีถ่าย 1 ครั้ง/สัปดาห์ อุจจาระเล็ด คลำก้อนที่ท้อง → <b>PEG ขนาดสูงเพื่อ disimpaction</b>",
"ทารก 4 เดือนท้องผูก ต้องการ osmotic ที่ใช้ได้ในวัยนี้ → <b>lactulose</b>",
"เด็ก 2 ปี wheeze 5 ครั้ง/ปี มี atopic dermatitis → <b>API บวก พิจารณา ICS</b>",
"ทารก 8 สัปดาห์อุจจาระซีด ไม่มี murmur ท่อน้ำดี proliferation → <b>biliary atresia ส่งทำ Kasai</b>"],
mnemonic="<b>\"PEG Pulls water\"</b> = osmotic · Psyllium Puffs = bulk",
guide="ESPGHAN/NASPGHAN Functional Constipation Guideline (2014 และฉบับปรับปรุง 2026); Nelson Textbook of Pediatrics 22nd ed.")
ap=mkap(P,K)
ap(1,'summary',1,' เพราะเลือดผู้บริจาคทำให้ผลปกติลวง');ap(1,'summary',2,'และนมที่มี lactose');ap(1,'summary',4,' ถ้างดนมเร็วเลนส์อาจใสขึ้น');ap(1,'summary',5,' จึงต้องอ่านคู่กับ glucose dipstick')
ap(2,'summary',0,'หญิง');ap(2,'summary',4,'ทุก 1–2 ปี');ap(2,'summary',5,' แล้วมักกลายเป็น hypothyroid')
ap(3,'interp',0,'ในเด็กที่ไม่มีโรคร่วม');ap(3,'trap',0,' ตามพัฒนาการ');ap(3,'summary',1,' ก่อนดมยาสลบ');ap(3,'summary',5,' ตั้งแต่แรกเกิดจนโตเต็มที่');ap(3,'variants',0,' แล้วนัดใหม่');ap(3,'variants',2,' ด้วย nasopharyngoscopy')
P[K(4)]['why']=P[K(4)]['why'].replace('จึงเห็นภาพสลับกัน','จึงเห็นภาพโป่งสลับแฟบในปอดเดียวกัน')
ap(4,'trap',0,'และลมค้าง');ap(4,'summary',0,' เกิดพร้อมกันได้');ap(4,'summary',2,' เพราะลำไส้ยังไม่บีบตัว');ap(4,'variants',1,' ไม่ต้องดูดผ่านท่อ');ap(4,'variants',3,' โดยไม่ดูดขี้เทาผ่านท่อก่อน')
ap(6,'summary',3,'และสัญญาณชีพคงที่');ap(6,'summary',0,' โดยไม่รอผล 17-OHP');ap(6,'summary',5,' ก่อน')
ap(7,'summary',0,' จนอายุหลายวันถึงสัปดาห์');ap(7,'variants',0,' ไม่รอให้ครบ 6 เดือน');ap(7,'variants',2,' แล้วทำ echo');ap(7,'variants',3,' ผ่าตัดราว 3–6 เดือน')
save(P,'data_ped','zq78B_12')
