from _save import save,mkap
P={}
K=lambda n:f'MDCU77|RoD|{n}'
P[K('10.1')]=dict(
interp="เด็กชายไทย 4 ปี<b>ซีด ปัสสาวะเข้ม เหลือง 2 วันหลังกินถั่วปากอ้า Hb ลดจาก 12 เหลือ 7 reticulocyte 10%</b> = <b>favism ใน G6PD deficiency</b> — ถามผลตรวจที่เข้ากับช่วงเม็ดเลือดแดงแตก",
why="ถั่วปากอ้ามี <b>vicine และ convicine</b> สร้างอนุมูลอิสระ เซลล์ที่ G6PD น้อยสร้าง NADPH ไม่พอ glutathione หมด Hb ตกตะกอนเป็น Heinz body แล้วแตกทั้งในหลอดเลือดและที่ม้าม <b>เซลล์แก่ที่ enzyme ต่ำสุดหายไปก่อน</b> ขณะที่ไขกระดูกปล่อย <b>reticulocyte (รายนี้ 10%) ซึ่งมี G6PD สูง</b>ออกมา ค่าที่วัดจึง<b>ปกติลวงได้</b> ต้องตรวจซ้ำราว 2–3 เดือนหลังหาย · ตรงคีย์ในไฟล์ตอบ A ช้อยเดิมจดว่า <b>\"Normal G6PD activity\"</b> คู่กับ bilirubin และ LDH ปกติ",
wrong=dict(
B="Heme ที่สลายกลายเป็น <b>unconjugated bilirubin</b> จึงสูงและตาเหลือง — จะถูกถ้าเป็นเด็ก 4 ปีซีดจาก <b>aplastic anemia</b> ซึ่งไม่มีเม็ดเลือดแดงแตกและ retic ต่ำ",
C="LDH อยู่ในเม็ดเลือดแดงปริมาณมาก แตกแล้ว<b>ต้องสูง</b> — จะถูกถ้าเป็นเด็ก 2 ปี <b>กินนมวัววันละ 1 ลิตร</b> ซีดช้า ๆ MCV 60 (ขาดธาตุเหล็ก)",
D="DAT บวกเมื่อ<b>มี antibody หรือ complement เกาะ</b> G6PD เป็นความผิดปกติของ enzyme จึงลบ — จะถูกถ้าเป็นเด็ก 4 ปีหลังติดเชื้อไวรัส <b>ซีดเหลืองเร็ว smear มี spherocyte</b> (AIHA)",
E="Smear ของ G6PD เด่นที่ <b>bite cell และ blister cell</b> ส่วน hemoglobinuria ต้องบวก — จะถูกถ้าเป็นเด็ก <b>hereditary spherocytosis</b> เหลืองเรื้อรัง ม้ามโต พ่อเคยตัดม้าม"),
trap="คิดตรงไปตรงมาว่า<b>ขาด enzyme ผลต้องต่ำ</b>จึงตัด A ทิ้ง — ให้สังเกต <b>reticulocyte 10%</b> ที่โจทย์ให้มา แปลว่าเลือดเต็มไปด้วยเซลล์อายุน้อย ผลปกติตอนนี้<b>จึงตัดโรคไม่ได้</b>",
summary=["Favism: อาการเริ่ม <b>24–48 ชั่วโมง</b>หลังกินถั่ว ซีดเร็ว ปัสสาวะสีโค้ก ไข้ ปวดท้อง มักในเด็กชาย",
"ผลเลือด: <b>Hb ลด retic สูงภายในไม่กี่วัน LDH และ indirect bilirubin สูง haptoglobin ต่ำ DAT ลบ</b>",
"ปัสสาวะ: <b>dipstick blood บวกแต่ RBC ในกล้องน้อย</b> = hemoglobinuria",
"ค่าปกติลวงเกิดจาก <b>reticulocytosis หรือเพิ่งได้รับเลือด</b> ให้ตรวจซ้ำหลัง 2–3 เดือน",
"Variant ในไทยที่พบบ่อยคือ <b>Viangchan และ Mahidol</b> ชายไทยขาดเอนไซม์นี้ราวหนึ่งในสิบ",
"รักษา: <b>ให้น้ำ เฝ้าปัสสาวะและ creatinine ให้ PRC เมื่อ Hb ต่ำมากหรือมีอาการ</b>; steroid ไม่ช่วย",
"ให้<b>บัตรรายการยาและอาหารต้องห้าม</b>: ถั่วปากอ้า ลูกเหม็น dapsone primaquine rasburicase"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ช้อยอื่นขัดกับการแตกของเม็ดเลือดแดงทุกข้อ เว็บเขียนว่า <b>\"may be in the normal range\"</b> ซึ่งแม่นกว่าต้นฉบับ เพราะ variant รุนแรงในไทยบางรายยังวัดได้ต่ำแม้ช่วงเฉียบพลัน",
variants=["เด็กชายคนเดิม 3 เดือนต่อมาสบายดี Hb 12 ตรวจอะไร → <b>วัด G6PD activity ซ้ำ</b>",
"เด็กชาย G6PD ปัสสาวะสีดำ creatinine เริ่มขึ้น → <b>IV fluid ป้องกัน pigment nephropathy</b>",
"เด็กซีดเหลืองเฉียบพลัน DAT บวก IgG spherocyte มาก → <b>warm AIHA ให้ prednisolone</b>",
"แม่ถามว่าพ่อที่เป็น G6PD ถ่ายทอดให้ลูกชายได้ไหม → <b>ไม่ได้ เพราะเป็น X-linked ลูกสาวเป็นพาหะทุกคน</b>"],
mnemonic="<b>\"กำลังแตก = ค่าหลอก · รอ 3 เดือนค่อยเชื่อ\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (G6PD deficiency); WHO Guide to G6PD Deficiency Rapid Diagnostic Testing (2018)")

P[K('10.2')]=dict(
interp="เด็กน้ำหนัก 12 kg <b>MCV ต่ำ RDW สูง ได้ธาตุเหล็ก 15 mg/วัน แล้ว MCV เท่าเดิม reticulocyte 1%</b> = <b>iron deficiency ที่ไม่ตอบสนองต่อการรักษา</b> — ถามสาเหตุ ซึ่งต้อง<b>คำนวณขนาดยาก่อน</b>",
why="ขนาดรักษาคือ <b>elemental iron 3–6 mg/kg/วัน</b> เด็ก 12 kg ต้องได้ <b>36–72 mg/วัน</b> แต่ได้เพียง <b>15 mg = 1.25 mg/kg/วัน</b> ซึ่งใกล้ขนาดป้องกัน ไขกระดูกจึงไม่มีวัตถุดิบ <b>retic ไม่ขึ้น (ควรพุ่งใน 5–10 วัน)</b> และ Hb ไม่เพิ่ม ถ้าขนาดพอ Hb ควรขึ้นอย่างน้อย 1 g/dL ใน 4 สัปดาห์ ก่อนสรุปว่าเป็นโรคอื่นต้องเช็ก<b>ขนาด การกินจริง และสิ่งที่ขัดการดูดซึม</b> · ตรงคีย์ในไฟล์ตอบ C ช้อยเดิมจดว่า <b>\"Insufficient supplementation\"</b>",
wrong=dict(
A="เลือดออกแฝงทำให้ไม่หายได้ แต่ถ้าเหล็กพอ<b>retic ควรสูง</b> — จะถูกถ้าเป็นเด็ก 12 kg ได้เหล็ก <b>60 mg/วันสม่ำเสมอ</b> retic 6% แต่ Hb ยังตก และอุจจาระ occult blood บวก",
B="วินิจฉัยผิดเป็นไปได้ แต่ <b>MCV ต่ำ + RDW สูง</b> เข้ากับขาดเหล็กดีอยู่แล้ว — จะถูกถ้าเป็นเด็กที่ได้<b>ขนาดถูกต้องครบ 4 สัปดาห์</b> ferritin 90 และ MCV ยังต่ำ",
D="β-thal trait มี MCV ต่ำมากแต่ <b>RDW ปกติ RBC count สูง</b> (Mentzer &lt;13) — จะถูกถ้าเป็นเด็ก 3 ปี<b>ซีดเล็กน้อย RBC 5.8 ล้าน MCV 62</b> HbA2 5%",
E="G6PD deficiency เป็น <b>normocytic hemolysis เป็นครั้ง ๆ</b> และ retic สูงช่วงแตก — จะถูกถ้าเป็นเด็กชาย<b>ซีดเหลืองปัสสาวะดำ</b>หลังติดเชื้อ โดย MCV ปกติ"),
trap="เห็นรักษาแล้วไม่ดีขึ้นจึงรีบหา<b>เลือดออกหรือ thalassemia</b> — โจทย์ให้<b>น้ำหนักกับ mg มา แปลว่าต้องหาร</b>: 15 ÷ 12 = <b>1.25 mg/kg ไม่ถึงครึ่งของขนาดรักษา</b> คำตอบอยู่ที่ตัวเลขนี้",
summary=["ขนาดธาตุเหล็ก: <b>รักษา 3–6 mg/kg/วัน · ป้องกัน 1–2 mg/kg/วัน</b> คิดเป็น elemental iron เสมอ",
"ตัวยา: ferrous sulfate มี elemental ราว <b>20%</b>, fumarate 33%, gluconate 12% จึงต้องอ่านฉลาก",
"การตอบสนอง: <b>retic ขึ้นใน 5–10 วัน · Hb เพิ่ม ≥1 g/dL ใน 4 สัปดาห์</b> · MCV ปรับช้ากว่านั้น",
"ให้ต่ออีก <b>2–3 เดือนหลัง Hb ปกติ</b> เพื่อเติม ferritin",
"ไม่ตอบสนองให้ไล่: <b>ขนาด → กินจริงไหม → กินกับนม/ชาไหม → เลือดออก → H. pylori/celiac → วินิจฉัยผิด</b>",
"แยก thalassemia trait: <b>Mentzer index (MCV/RBC) &lt;13 · RDW ปกติ · ferritin ปกติ</b>",
"ป้องกัน: <b>จำกัดนมวัวไม่เกิน 480–720 mL/วัน</b> เนื้อแดงตามวัย และกินเหล็กคู่ vitamin C"],
opinion="เห็นด้วยกับคีย์ C <b>ความมั่นใจสูง</b> — คำนวณได้ 1.25 mg/kg/วันชัดเจน ในไทยควรตรวจ <b>Hb typing</b> คู่ไปด้วยเพราะ thalassemia พบบ่อยและเป็นร่วมกันได้ แต่ขั้นแรกคือแก้ขนาดยาก่อน",
variants=["เด็ก 10 kg ขาดเหล็ก ต้องการ 4 mg/kg/วัน ใช้ยาน้ำ elemental 15 mg/0.6 mL → <b>40 mg = 1.6 mL/วัน</b>",
"เด็กได้เหล็ก 5 mg/kg/วันครบเดือน Hb ไม่ขึ้น กินพร้อมนมทุกมื้อ → <b>ย้ายไปกินท้องว่างหรือกับน้ำส้ม</b>",
"เด็กเริ่มเหล็กได้ 7 วัน retic 8% → <b>ตอบสนองดี ให้ต่อจนครบ</b>",
"เด็กกลืนเม็ดธาตุเหล็กของแม่ อาเจียนเป็นเลือด เป็นกรด → <b>deferoxamine IV</b>"],
mnemonic="<b>\"เหล็กไม่ขึ้น → หาร mg ด้วย kg ก่อนโทษโรค\"</b> (ต้อง 3–6)",
guide="AAP Clinical Report: Iron Deficiency and Iron-Deficiency Anemia in Infants and Young Children (2010); Nelson Textbook of Pediatrics 22nd ed. (Iron-deficiency anemia)")

P[K('11.1')]=dict(
interp="ทารก 9 เดือน<b>ร้องเป็นพัก ๆ งอเข่า อาเจียน ถ่ายเป็นเยลลี่แดง</b> = สงสัย <b>intussusception</b> — ถามการตรวจที่เหมาะที่สุดเพื่อยืนยันก่อนรักษา",
why="ลำไส้ส่วนต้นมุดเข้าส่วนปลาย มักเป็น <b>ileocolic</b> จาก Peyer patch โตหลังติดเชื้อไวรัส ทำให้เลือดดำคั่ง เยื่อบุหลุดเป็นมูกเลือด <b>Ultrasound</b> มีความไวและความจำเพาะ<b>ใกล้ 100%</b>ในมือผู้ชำนาญ เห็น <b>target (doughnut) sign และ pseudokidney</b> ไม่มีรังสี ไม่ต้องดมยาสลบ บอก lead point และเลือดไปเลี้ยงได้ จากนั้นจึงดันด้วยลมหรือน้ำทางทวารหนัก · ตรงคีย์ในไฟล์ตอบ A ช้อยเดิมจดว่า <b>\"U/S\"</b> ในคำถาม most appropriate investigation",
wrong=dict(
B="Plain film <b>ปกติได้ในหลายราย</b>จึงตัดโรคไม่ได้ แต่ใช้หาลมรั่ว — จะถูกถ้าเป็นทารก 9 เดือนโรคเดียวกันที่<b>ท้องแข็งเกร็ง ไข้ ซึม</b> สงสัยลำไส้ทะลุก่อนดัน",
C="CT เห็นได้แต่<b>รังสีสูงและไม่จำเป็น</b>ในเด็กเล็ก — จะถูกถ้าเป็นผู้ใหญ่ 50 ปี<b>ปวดท้องเป็น ๆ หาย ๆ น้ำหนักลด</b> สงสัย intussusception จากก้อนมะเร็ง",
D="MRI <b>ใช้เวลานานและมักต้องให้ยานอนหลับ</b> จึงไม่เหมาะกับภาวะเร่งด่วน — จะถูกถ้าเป็นวัยรุ่น 14 ปี <b>Crohn disease</b> ต้องประเมินลำไส้เล็กและ perianal fistula",
E="Barium meal ใช้ดูลำไส้เล็กส่วนต้น ช้า และ<b>ห้ามถ้าสงสัยทะลุ</b> — จะถูกถ้าเป็นทารก 2 สัปดาห์<b>อาเจียนเขียว</b> สงสัย malrotation (ใช้ upper GI series)"),
trap="จำว่า <b>contrast/air enema ทั้งวินิจฉัยและรักษา</b>จึงไปเลือกช้อยที่มี barium — แต่ในช้อยเป็น <b>barium meal (กลืน)</b> คนละอย่างกัน และปัจจุบัน<b>ultrasound ยืนยันก่อน แล้วจึงดัน</b>",
summary=["อายุพบบ่อย <b>3 เดือน–3 ปี</b> สูงสุดช่วง 4–10 เดือน ชายมากกว่าหญิง",
"Triad: <b>ปวดเป็นพัก ก้อนรูปไส้กรอก currant-jelly stool</b> ครบทั้งสามไม่ถึงหนึ่งในสาม; บางรายมาแค่ซึม",
"Ultrasound: <b>target sign ขวาง · pseudokidney ยาว</b>; เส้นผ่านศูนย์กลางเกินราว 2.5–3 cm ชี้ ileocolic",
"รักษา: <b>air หรือ hydrostatic enema</b> สำเร็จราว 80–90% หลังให้สารน้ำและมีศัลยแพทย์พร้อม",
"ห้ามดัน: <b>peritonitis, free air, ช็อกที่ยังไม่แก้</b> → ผ่าตัด",
"Pathologic lead point มักใน<b>เด็กโตกว่า 3–5 ปี</b>: Meckel, polyp, lymphoma, IgA vasculitis",
"เป็นซ้ำหลังดันราว <b>10%</b> ส่วนใหญ่ใน 24–48 ชั่วโมง จึงต้องสอนอาการเตือน"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ultrasound เป็นภาพแรกของแนวทางโรงพยาบาลเด็กทั่วไปในปัจจุบัน ต้นฉบับจดแค่ชื่อโรคกับช้อย ถ้าข้อสอบถามว่า <b>\"การรักษา\"</b> คำตอบจะเปลี่ยนเป็น air/hydrostatic enema",
variants=["ทารก 8 เดือน ultrasound พบ target sign สัญญาณชีพคงที่ ท้องนิ่ม → <b>air enema reduction</b>",
"ทารก intussusception ท้องแข็ง X-ray มี free air → <b>ผ่าตัดเปิดท้องทันที</b>",
"เด็ก 7 ปี intussusception ครั้งที่ 3 น้ำหนักลด → <b>หา lead point เช่น lymphoma</b>",
"เด็ก IgA vasculitis ปวดท้องบิด ultrasound พบ ileoileal → <b>enema มักดันไม่ถึง เฝ้าดูหรือผ่าตัด</b>"],
mnemonic="<b>\"ร้องเป็นพัก → Ultrasound หาโดนัท → เป่าลมดัน\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Intussusception); RCH Melbourne Clinical Practice Guideline: Intussusception")

P[K('11.2')]=dict(
interp="วัยรุ่น<b>ปวดลิ้นปี่รุนแรงร้าวไปหลัง อาเจียน amylase 1,450 U/L</b> (เกิน 3 เท่า) = <b>acute pancreatitis</b> — ถามการรักษาแรกที่มีผลต่อพยากรณ์มากที่สุด",
why="Trypsin ที่ถูกกระตุ้นในตับอ่อนทำให้<b>หลอดเลือดรั่ว น้ำเสียเข้า third space</b> เลือดข้นและไปเลี้ยงตับอ่อนน้อยลงจนเนื้อตาย จึงต้องให้ <b>isotonic crystalloid (นิยม lactated Ringer) เร็วในวันแรก</b> bolus ตามภาวะขาดน้ำแล้วให้เกิน maintenance โดย<b>ประเมินชีพจร ปัสสาวะ BUN และ Hct ซ้ำทุกไม่กี่ชั่วโมง</b> พร้อม opioid/paracetamol และเริ่มกินเมื่อทนได้ · ตรงคีย์ในไฟล์ตอบ A ช้อยเดิมจดว่า <b>\"aggressive iv fluid 4–6 L/24 hr\"</b> ซึ่งเป็นขนาดผู้ใหญ่",
wrong=dict(
B="Antibiotic ป้องกัน<b>ไม่ลดการติดเชื้อหรือการตาย</b> — จะถูกถ้าเป็นวัยรุ่นตับอ่อนอักเสบสัปดาห์ที่ 3 <b>ไข้สูงกลับมา CT มีฟองแก๊สในเนื้อตาย</b> ให้ carbapenem",
C="NSAID แก้ปวดได้แต่<b>ไม่แก้ hypovolemia</b> และเสี่ยงไตเมื่อขาดน้ำ จึงใช้เดี่ยวไม่ได้ — จะถูกถ้าเป็นวัยรุ่นหญิง<b>ปวดท้องน้อยวันแรกของประจำเดือน</b> amylase ปกติ",
D="งดอาหารนานทำให้<b>เยื่อบุลำไส้ฝ่อและติดเชื้อเพิ่ม</b> ควรกินใน 24–72 ชั่วโมง — จะถูกถ้าเป็นวัยรุ่น<b>ลำไส้อุดตันจากพังผืด</b> ท้องอืด อาเจียนเขียว ซึ่งต้องงดจนลำไส้ทำงาน",
E="ERCP ด่วนทำเมื่อ<b>มี cholangitis หรือท่อน้ำดีอุดชัด</b> — จะถูกถ้าเป็นวัยรุ่น hereditary spherocytosis <b>ไข้ เหลือง ปวด RUQ</b> ท่อน้ำดีโตมีนิ่ว"),
trap="เห็นปวดรุนแรงกับ amylase สูงมากแล้วคิดว่าต้อง<b>antibiotic หรืองดอาหารยาว</b> ตามตำราเก่า — ค่า amylase <b>ไม่บอกความรุนแรง</b> สิ่งที่เปลี่ยนผลลัพธ์ใน 24 ชั่วโมงแรกคือ <b>สารน้ำ</b>",
summary=["วินิจฉัย 2 ใน 3: <b>ปวดเข้าได้ · amylase/lipase ≥3 เท่า · ภาพเข้าได้</b>; lipase จำเพาะกว่าและสูงนานกว่า",
"สารน้ำเด็ก: <b>bolus 10–20 mL/kg เมื่อขาดน้ำ แล้ว 1.5–2 เท่าของ maintenance</b> ใน 24–48 ชั่วโมงแรก",
"ผู้ใหญ่: WATERFALL trial พบว่า<b>ให้น้ำมากเกินเพิ่ม fluid overload</b> จึงนิยมแบบปานกลางและประเมินซ้ำ",
"สาเหตุที่ต้องหาทุกราย: <b>ultrasound หานิ่ว, triglyceride, calcium, ยา, อุบัติเหตุ</b>",
"แก้ปวดด้วย <b>opioid ได้ รวมทั้ง morphine</b>; อาหารไขมันต่ำเริ่มได้เมื่อหิว",
"เฝ้า<b>หายใจเร็ว SpO2 ลด Ca ต่ำ ปัสสาวะน้อย</b> = สัญญาณ organ failure",
"เป็นซ้ำ ≥2 ครั้ง → <b>MRCP และตรวจยีน PRSS1, SPINK1, CFTR, CTRC</b>"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b>ว่าสารน้ำมาก่อน — แต่คำว่า <b>\"aggressive\"</b> กำลังเปลี่ยน ในผู้ใหญ่แนะนำให้น้ำปานกลางตามการประเมิน ส่วนเด็กข้อมูลยังสนับสนุนให้น้ำเกิน maintenance และตัวเลข 4–6 L ใช้กับเด็กเล็กไม่ได้",
variants=["วัยรุ่นตับอ่อนอักเสบ 48 ชั่วโมง ปวดน้อยลง หิว lipase ยังสูง → <b>เริ่มอาหารไขมันต่ำได้เลย</b>",
"เด็กชักได้ valproate ปวดท้อง lipase สูง 5 เท่า → <b>หยุด valproate เปลี่ยนยากันชัก</b>",
"วัยรุ่นตับอ่อนอักเสบได้น้ำ 24 ชั่วโมง หอบ crackles น้ำหนักขึ้น → <b>ลดสารน้ำ ประเมิน fluid overload/ARDS</b>",
"วัยรุ่นตับอ่อนอักเสบจากนิ่ว หายปวดแล้ว → <b>cholecystectomy ก่อนกลับบ้าน</b>"],
mnemonic="<b>\"ตับอ่อนอักเสบ: น้ำ–แก้ปวด–กินเร็ว ไม่ใช่ยาฆ่าเชื้อ\"</b>",
guide="NASPGHAN Management of Acute Pancreatitis in the Pediatric Population (2018); ACG Guideline: Acute Pancreatitis (2024); Nelson Textbook of Pediatrics 22nd ed.")

P[K('11.3')]=dict(
interp="เด็กชาย 10 ปี<b>portal hypertension จาก EHPVO อาเจียนเป็นเลือดสงสัย esophageal varices ให้น้ำและเลือดแล้ว</b> — ถามสิ่งที่ทำต่อทันทีเพื่อ<b>ลดความดันใน portal ก่อนส่องกล้อง</b>",
why="เลือดออกจาก varices ขึ้นกับ<b>ความดัน portal และแรงตึงของผนังหลอดเลือด</b> <b>octreotide</b> ทำให้หลอดเลือด splanchnic หดตัว เลือดเข้า portal น้อยลง จึงเริ่มได้ทันทีที่สงสัยโดยไม่ต้องรอยืนยัน ให้ <b>1–2 mcg/kg bolus แล้วหยด 1–2 mcg/kg/ชั่วโมง</b> พร้อม antibiotic จากนั้น EGD ทำ band ligation เมื่อสัญญาณชีพคงที่ ช่วยให้มองเห็นชัดและลดเลือดออกซ้ำ · ตรงคีย์ในไฟล์ตอบ B โดยคีย์เขียนว่า <b>\"EGD ภายใน 24–48 h, ควรให้ octreotide\"</b>",
wrong=dict(
A="EGD ใน 1 ชั่วโมง<b>เร็วเกินไป</b> เสี่ยงสำลักและยังไม่ลดความดัน portal — จะถูกถ้าเป็นเด็ก 3 ปี<b>ถ่านกระดุมติดหลอดอาหาร</b> ซึ่งต้องส่องเอาออกด่วนที่สุด",
C="Propranolol ใช้<b>ป้องกันเลือดออกระยะยาว</b> ขณะเลือดออกจะบังชีพจรเร็วและทำให้ความดันตก — จะถูกถ้าเป็นเด็กคนเดิม<b>เลือดหยุดแล้วหลายสัปดาห์</b> varices ยังใหญ่",
D="Sengstaken-Blakemore ใช้<b>ชั่วคราวเมื่อยาและกล้องห้ามเลือดไม่อยู่</b> เสี่ยงหลอดอาหารทะลุ — จะถูกถ้าเป็นเด็ก<b>เลือดพุ่งไม่หยุดหลัง octreotide และส่องกล้อง</b> ใส่ท่อช่วยหายใจแล้ว",
E="Shunt ฉุกเฉินเป็น<b>ทางสุดท้าย</b>เพราะเสี่ยงสูง — จะถูกถ้าเป็นเด็ก EHPVO <b>เลือดออกซ้ำแม้ทำ band หลายครั้ง</b> และ left portal vein ยังเปิด (วางแผน meso-Rex bypass)"),
trap="รู้ว่า EGD ทั้งวินิจฉัยและรักษาจึงเลือก A — ให้ดูคำว่า <b>\"within 1 hour\"</b> และลำดับเวลา: <b>กู้ชีพ → octreotide → antibiotic → EGD ภายในวันแรก</b> ยาเริ่มได้เร็วกว่ากล้องเสมอ",
summary=["ลำดับ: <b>airway/IV → PRC เป้า Hb 7–9 → octreotide → antibiotic → EGD + band ligation</b>",
"EHPVO: <b>ม้ามโต เกล็ดเลือดต่ำ ตับเล็กหรือปกติ LFT ปกติ</b> เด็กทนเลือดออกได้ดีกว่า cirrhosis",
"สาเหตุ: <b>สายสวนหลอดเลือดสะดือ, omphalitis, sepsis แรกเกิด, thrombophilia</b>; ครึ่งหนึ่งไม่พบเหตุ",
"ยืนยันด้วย <b>Doppler ultrasound: cavernous transformation</b> ของ portal vein",
"อย่าให้เลือดจน Hb สูงปกติเพราะ<b>ความดัน portal เพิ่ม เลือดออกซ้ำ</b>",
"หลังเลือดหยุด: <b>band ligation ซ้ำจนยุบ ± propranolol</b> และประเมิน meso-Rex bypass",
"แนะนำ: <b>เลี่ยง aspirin/NSAID</b> งดกีฬาปะทะเพราะม้ามโต และติดตามการเติบโต"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — ตรงกับ Baveno VII ที่ให้ vasoactive drug ทันทีที่สงสัย คีย์เขียนเวลา EGD <b>24–48 ชั่วโมง</b> แต่แนวทางปัจจุบันนิยมเร็วกว่า คือ<b>ภายใน 12–24 ชั่วโมง</b>เมื่อคงที่",
variants=["เด็กคนเดิมสัญญาณชีพคงที่หลัง octreotide 10 ชั่วโมง → <b>EGD ทำ band ligation</b>",
"เด็กคนเดิมระหว่างหยด octreotide ชีพจร 50 น้ำตาล 45 → <b>ผลข้างเคียงของยา ลดขนาดและแก้น้ำตาล</b>",
"เด็ก 8 ปีม้ามโต เกล็ดเลือด 60,000 LFT ปกติ ยังไม่เคยเลือดออก → <b>Doppler ultrasound portal vein</b>",
"เด็ก biliary atresia เลือดออก varices INR 2.4 ท้องมาน → <b>octreotide + ceftriaxone และแก้ coagulopathy</b>"],
mnemonic="<b>\"ให้เลือด → ให้ O (octreotide) → ค่อยส่อง\"</b>",
guide="Baveno VII Consensus on Portal Hypertension (2022); Nelson Textbook of Pediatrics 22nd ed. (Portal hypertension and varices)")

P[K('11.4')]=dict(
interp="ทารก 1 เดือน<b>เหลือง อึซีด ปัสสาวะเข้ม คางแหลมเล็ก systolic ejection murmur ตับโต direct 5.8 GGT 831 HIDA ขับช้า</b> = <b>Alagille syndrome</b> — ถามพยาธิสภาพที่เป็นต้นเหตุ",
why="Direct bilirubin สูงกับ GGT 831 บอกว่าเป็น<b>ปัญหาที่ท่อน้ำดี</b> คางแหลมกับ murmur ของ <b>peripheral pulmonary stenosis</b> ชี้โรคหลายระบบจากยีน <b>JAG1/NOTCH2</b> ซึ่งคุมการสร้างท่อน้ำดี หัวใจ กระดูกสันหลัง และตา ผลคือ <b>interlobular bile duct น้อย (paucity)</b> น้ำดีออกจากเซลล์ตับไม่ได้ HIDA จึงขับช้า ต้องแยกจาก biliary atresia เพื่อเลี่ยงผ่าตัด Kasai โดยไม่จำเป็น · ตรงคีย์ในไฟล์ตอบ B โดยโจทย์เดิมจดว่า <b>\"small pointed chin, a systolic ejection murmur\"</b>",
wrong=dict(
A="Hepatocyte อักเสบคือ <b>neonatal hepatitis</b> ALT/AST สูงเด่น GGT ไม่สูงขนาดนี้ และหน้าตาปกติ — จะถูกถ้าเป็นทารก 1 เดือน <b>ตับม้ามโต ศีรษะเล็ก ALT 600</b> urine CMV PCR บวก",
C="Ectasia ของท่อในตับคือ <b>Caroli disease</b> มาด้วยไข้ cholangitis ในเด็กโต — จะถูกถ้าเป็นเด็ก 8 ปี<b>ไข้หนาวสั่นซ้ำ ๆ</b> MRCP เห็นท่อโป่งเป็นถุงในตับ และไตมีถุงน้ำ",
D="Biliary atresia อึซีดและ GGT สูงเหมือนกัน แต่<b>ไม่มีหน้าตาเฉพาะหรือ peripheral PS</b> — จะถูกถ้าเป็นทารก 5 สัปดาห์หน้าตาปกติ <b>triangular cord sign</b> ไม่เห็นถุงน้ำดี",
E="Canalicular transport defect คือ <b>PFIC</b> ชนิด 1–2 <b>GGT ปกติหรือต่ำ</b> ซึ่งตรงข้ามกับ 831 — จะถูกถ้าเป็นทารก 5 เดือน <b>คันมาก GGT 25</b> bile acid สูง พ่อแม่เป็นญาติ"),
trap="อึซีด + GGT สูง + HIDA ขับช้า ชวนให้ตอบ <b>biliary atresia (D)</b> — ให้หาคำใบ้ที่ไม่ใช่ตับ: <b>คางแหลม + murmur = Alagille</b> และใช้ <b>GGT</b> แยก PFIC ที่ค่าปกติ",
summary=["หน้าตา Alagille: <b>หน้าผากกว้าง ตาลึก จมูกตรง คางแหลม</b> มักดูยากในทารกเล็ก",
"5 ระบบ: <b>ตับ (cholestasis) · หัวใจ (peripheral PS) · กระดูก (butterfly vertebra) · ตา (posterior embryotoxon) · ไต</b>",
"GGT ใน cholestasis: <b>สูง = biliary atresia, Alagille, PFIC3 · ปกติ = PFIC1–2, bile acid synthesis defect</b>",
"ตรวจต่อ: <b>echo, X-ray กระดูกสันหลัง, ตรวจตา slit lamp, ยีน JAG1</b> และตรวจพ่อแม่",
"Direct bilirubin <b>&gt;1 mg/dL</b> ในทารกถือว่าผิดปกติ ต้องหาสาเหตุทันที ห้ามรอดู",
"รักษา: <b>MCT, vitamin A D E K, ursodiol, IBAT inhibitor</b> แก้คัน; ปลูกถ่ายตับเมื่อรุนแรง",
"ภาวะที่ต้องระวังตลอดชีวิต: <b>หลอดเลือดสมองผิดปกติ ไตเสื่อม กระดูกหัก xanthoma</b>"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — โจทย์ให้ทั้งใบหน้า หัวใจ และ GGT สูงครบ ข้อระวังคือในทารกเล็ก <b>paucity อาจยังไม่ชัดในชิ้นเนื้อ</b> ถ้าอึซีดตลอดและยังแยก biliary atresia ไม่ได้ต้องทำ cholangiogram",
variants=["ทารก 5 สัปดาห์อึซีด หน้าตาปกติ direct 6 ultrasound ไม่เห็นถุงน้ำดี → <b>intraoperative cholangiogram ± Kasai</b>",
"เด็ก Alagille 3 ปีคันจนนอนไม่ได้แม้ใช้ ursodiol → <b>IBAT inhibitor เช่น maralixibat</b>",
"ทารก cholestasis GGT ปกติ bile acid ในเลือดต่ำมาก → <b>bile acid synthesis defect ให้ cholic acid</b>",
"เด็ก Alagille ปวดหัวรุนแรงทันที → <b>CT/MRA หาเลือดออกจากหลอดเลือดสมองผิดปกติ</b>"],
mnemonic="<b>\"คางแหลม + ฟู่ที่ปอด + GGT สูง = ท่อน้ำดีน้อย\"</b>",
guide="NASPGHAN/ESPGHAN Guideline: Evaluation of Cholestatic Jaundice in Infants (2017); Nelson Textbook of Pediatrics 22nd ed. (Alagille syndrome)")
ap=mkap(P,K)
ap('11.1','summary',4,' หลังให้น้ำและยา')
ap('11.3','summary',0,'หลอดเลือด');ap('11.3','summary',3,' เป็นการตรวจแรก')
save(P,'data_ped','zq77D2_02')
