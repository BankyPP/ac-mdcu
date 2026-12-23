from _save import save,mkap
P={}
K=lambda n:f'MDCU78|RoB|{n}'
P[K(55)]=dict(
interp="เด็ก 2 ปี<b>กินแต่นมต้ม ไม่กินผักผลไม้ ไม่ยอมเดิน นอนท่ากบ เหงือกบวมเลือดออก</b> = <b>scurvy (ขาด vitamin C)</b> — ถามสิ่งที่พบได้จากโรคนี้",
why="Vitamin C เป็น cofactor ของ <b>prolyl/lysyl hydroxylase</b> ที่ทำให้ collagen แข็งแรง เมื่อขาดผนังหลอดเลือดเปราะจึงเลือดออกที่เหงือก ผิวหนัง และ<b>ใต้เยื่อหุ้มกระดูก (subperiosteal hemorrhage)</b> ซึ่งปวดมากจนไม่ยอมเดิน (pseudoparalysis) นมวัวมี vitamin C น้อยและ<b>การต้มทำลายเพิ่ม</b> X-ray เห็น Fränkel line, Wimberger ring และ Pelkan spur ให้ vitamin C <b>100–300 mg/วัน</b> อาการปวดดีขึ้นใน 1–2 วัน · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"Subperiosteal hemorrhage\"</b> คู่กับโจทย์ \"VitC def ac\"",
wrong=dict(
B="Craniotabes คือกะโหลกนิ่มบุ๋มของ <b>rickets</b> ในทารก — จะถูกถ้าเป็นทารก 5 เดือนกินนมแม่ล้วน <b>ไม่ได้เสริม vitamin D</b> กดกะโหลกแล้วบุ๋มเด้งเหมือนลูกปิงปอง",
C="Cupping/fraying คือ metaphysis ที่<b>ไม่มีแคลเซียมเกาะ</b>ใน rickets ส่วน scurvy แนว metaphysis กลับขาวทึบ — จะถูกถ้าเป็นเด็ก 18 เดือน <b>ขาโก่ง rachitic rosary</b> ALP สูง",
D="ตาขาวสีฟ้าเกิดจาก collagen type I ผิดปกติแต่กำเนิดใน <b>osteogenesis imperfecta</b> — จะถูกถ้าเป็นเด็ก 2 ปี <b>กระดูกหักซ้ำจากแรงเบา</b> และพ่อหูตึงตั้งแต่หนุ่ม",
E="Night blindness เป็นอาการแรกของ <b>ขาด vitamin A</b> — จะถูกถ้าเป็นเด็ก 3 ปีขาดสารอาหาร <b>เดินชนของตอนค่ำ มี Bitot spots</b> และตาแห้ง"),
trap="เด็กไม่ยอมเดินกับกระดูกผิดปกติทำให้นึกถึง <b>rickets</b> จึงเลือก craniotabes หรือ cupping — ให้หา<b>เลือดออก</b>: <b>เหงือก + ปวดกระดูก + นมต้ม = scurvy</b> ส่วน rickets ไม่เลือดออก",
summary=["Scurvy: <b>เหงือกบวมเลือดออก · จุดเลือดรอบรูขุมขน · ผมม้วนเกลียว · ปวดขาไม่ยอมเดิน</b>",
"เสี่ยง: <b>กินนมต้มล้วน เลือกกินมาก autism, cerebral palsy</b> ใช้เวลาขาด 1–3 เดือน",
"X-ray เข่า: <b>Fränkel line, Trümmerfeld zone, Wimberger ring, Pelkan spur, ground-glass</b>",
"รักษา: <b>vitamin C 100–300 mg/วัน 1–3 เดือน</b>; ปวดดีขึ้นใน 24–48 ชั่วโมง",
"Rickets: <b>craniotabes, rosary, ขาโก่ง, cupping/fraying, ALP สูง</b>",
"แยก: <b>osteomyelitis, leukemia, non-accidental trauma</b> ซึ่งก็ไม่ยอมเดินและมีจ้ำ",
"ความต้องการ: เด็ก 1–3 ปี <b>15 mg/วัน</b> (ฝรั่งครึ่งผลก็เกิน); นมแม่มีเพียงพอ"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ และสถานการณ์เว็บแต่งจากคำว่า <b>\"VitC def\"</b> แต่ช้อยที่จดไว้ตรงกับพยาธิสภาพเฉพาะของ scurvy ช้อยอื่นเป็นของวิตามินคนละตัว",
variants=["เด็กชาย autism 6 ปีไม่ยอมเดิน เหงือกบวม CK ปกติ → <b>ให้ vitamin C และดูการตอบสนอง</b>",
"ทารก 8 เดือนขาโก่ง ข้อมือบาน ALP 1,200 → <b>nutritional rickets ให้ vitamin D + calcium</b>",
"เด็กขาดอาหาร ตาแห้ง กระจกตาขุ่น → <b>vitamin A ขนาดสูงวันที่ 1, 2, 14</b>",
"เด็กกินแต่ข้าวโพด ผื่นที่คอ ท้องเสีย สับสน → <b>pellagra (niacin)</b>"],
mnemonic="<b>\"C = Collagen = Capillary เปราะ → Subperiosteal bleed\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Vitamin C deficiency); AAP Pediatric Nutrition 8th ed.")

P[K(56)]=dict(
interp="เด็กหญิง 2 ปี<b>ไข้ ถ่ายบ่อยครั้งละน้อยเป็นมูกเลือด ปวดเบ่ง</b> = <b>acute inflammatory diarrhea (dysentery)</b> — ถามการตรวจที่ให้คำตอบเรื่องเชื้อ",
why="มูกเลือดกับปวดเบ่งแปลว่า<b>เชื้อรุกล้ำเยื่อบุลำไส้ใหญ่</b> ได้แก่ <b>Shigella, Salmonella, Campylobacter, EIEC/EHEC</b> และ E. histolytica การตรวจอุจจาระเห็น WBC/RBC หรือ trophozoite ได้ทันที ส่วน<b>stool culture บอกเชื้อและความไวต่อยา</b> ซึ่งสำคัญเพราะ Shigella ดื้อยามากขึ้น และต้องรู้ถ้าเป็น <b>EHEC เพราะไม่ควรให้ยาฆ่าเชื้อ (เสี่ยง HUS)</b> ระหว่างรอผลให้ ORS และ zinc · คีย์ในไฟล์ไม่ได้เลือกตัวอักษร แต่เขียนว่า <b>\"Stool มั้ย\"</b> เว็บจึงเพิ่มเป็นช้อย C",
wrong=dict(
A="Urinalysis หา UTI ในเด็กเล็ก<b>ไข้ไม่มีแหล่ง</b> แต่รายนี้มีแหล่งชัดที่ลำไส้ — จะถูกถ้าเป็นเด็กหญิง 2 ปี <b>ไข้ 39 °C วันที่ 2 ไม่มีอาการอื่น</b>",
B="Hemoculture มีประโยชน์เมื่อ<b>สงสัยเชื้อเข้ากระแสเลือด</b> แต่ให้ผลบวกน้อยใน dysentery ทั่วไป — จะถูกถ้าเป็นทารก <b>2 เดือนถ่ายมูกเลือด ซึม</b> หรือเด็ก thalassemia ที่สงสัย Salmonella bacteremia",
D="Plain film ใช้เมื่อสงสัย<b>อุดตัน ทะลุ หรือ toxic megacolon</b> — จะถูกถ้าเป็นเด็ก shigellosis ที่<b>ท้องอืดตึงมากขึ้น หยุดถ่าย</b> และกดเจ็บทั่วท้อง",
E="Colonoscopy ไม่ใช่ขั้นแรกในอาการ<b>เฉียบพลัน 2 วัน</b>และเสี่ยงทะลุ — จะถูกถ้าเป็นวัยรุ่น <b>ถ่ายเป็นเลือด 8 สัปดาห์ น้ำหนักลด</b> culture ลบ สงสัย ulcerative colitis"),
trap="เห็นไข้แล้วเลือกตรวจตามสูตร <b>UA + hemoculture</b> ของเด็กไข้ไม่มีแหล่ง — เมื่อ<b>แหล่งอยู่ที่ลำไส้และเป็นมูกเลือด</b> ให้ตรวจ<b>สิ่งที่ออกมา คืออุจจาระ</b>ก่อน",
summary=["Dysentery: <b>ไข้ + มูกเลือด + ปวดเบ่ง ครั้งละน้อย</b> = ลำไส้ใหญ่; watery ปริมาณมาก = ลำไส้เล็ก",
"ส่ง stool culture เมื่อ<b>มูกเลือด ไข้สูง ป่วยหนัก ภูมิต่ำ ระบาด หรือนานเกิน 7 วัน</b>",
"Shigella: <b>ชักได้ ไข้สูง</b> เชื้อ 10–100 ตัวก็ติด; ยา <b>azithromycin หรือ ceftriaxone</b>",
"Salmonella non-typhi: <b>ไม่ให้ยาในเด็กแข็งแรง</b> ให้ใน &lt;3 เดือน ภูมิต่ำ หรือ thalassemia",
"EHEC O157: <b>เลือดมากแต่ไข้ต่ำ</b> เลี่ยง antibiotic และ antimotility เฝ้า HUS 5–10 วัน",
"Amebiasis: <b>trophozoite กิน RBC</b> → metronidazole แล้วตามด้วย paromomycin",
"ทุกราย: <b>ORS osmolarity ต่ำ + zinc 10–14 วัน</b> (WHO 2024 ใช้ 5 mg/วัน เดิม 20 mg) ให้อาหารต่อ"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — คีย์เขียนแบบไม่แน่ใจว่า <b>\"Stool มั้ย\"</b> เพราะช้อยที่จดมามีแค่ UA กับ H/C แต่ตามหลัก IDSA มูกเลือด + ไข้เป็นข้อบ่งชี้ stool culture ชัดเจน",
variants=["เด็ก 3 ปีไข้ 40 °C ชัก แล้วถ่ายมูกเลือด → <b>Shigella ให้ azithromycin หรือ ceftriaxone</b>",
"เด็ก 4 ปีถ่ายเป็นเลือดมาก ไม่มีไข้ 6 วันต่อมาซีด ปัสสาวะน้อย → <b>HUS จาก EHEC</b>",
"เด็ก 10 เดือนถ่ายเป็นน้ำ อาเจียน ไข้ต่ำ → <b>rotavirus/norovirus ให้ ORS ไม่ต้อง culture</b>",
"เด็กได้ amoxicillin-clavulanate 7 วัน ถ่ายมูกเลือด อายุ 6 ปี → <b>ตรวจ C. difficile</b>"],
mnemonic="<b>\"มูกเลือด + ไข้ = เก็บอึ\"</b>",
guide="IDSA Clinical Practice Guidelines for Infectious Diarrhea (2017); WHO Guideline on Pneumonia and Diarrhoea in Children (2024)")

P[K(57)]=dict(
interp="เด็กชาย 6 ปี<b>acute bacterial sinusitis 5 ครั้งใน 1 ปี หายสนิทระหว่างครั้ง</b> = <b>recurrent acute sinusitis</b> — ถามขั้นถัดไปที่จะหาว่าทำไมเป็นซ้ำ",
why="นิยาม recurrent คือ <b>≥3 ครั้งใน 6 เดือน หรือ ≥4 ครั้งใน 12 เดือน โดยหายสนิทคั่นกลาง ≥10 วัน</b> เป็นบ่อยขนาดนี้ต้องหาต้นเหตุ ได้แก่ <b>allergic rhinitis, adenoid โต, ความผิดปกติของรูเปิดไซนัส, ภูมิคุ้มกันบกพร่อง (IgA/IgG), cystic fibrosis และ primary ciliary dyskinesia</b> การส่ง ENT ทำ nasal endoscopy และวางแผนภาพ/ผ่าตัดจึงเหมาะที่สุด ร่วมกับตรวจภูมิแพ้และภูมิคุ้มกัน · คีย์ในไฟล์ตอบ <b>\"B?\"</b> (มีเครื่องหมายคำถาม) แต่เว็บเลือก A ซึ่งช้อยเดิมคือ <b>\"Consult ENT\"</b>",
wrong=dict(
B="Plain film sinus<b>ความไวและความจำเพาะต่ำ</b> หวัดธรรมดาก็ขุ่นได้ และไม่บอกสาเหตุ AAP จึงไม่แนะนำ — <b>ไม่มีสถานการณ์ใดที่ plain film เป็นขั้นถัดไปของ recurrent sinusitis</b> เพราะ CT/endoscopy ให้คำตอบกว่า",
C="Prophylactic antibiotic ระยะยาว<b>เพิ่มเชื้อดื้อและหลักฐานน้อย</b> — จะถูกถ้าเป็นเด็ก 6 ปีที่ยืนยัน <b>IgG deficiency</b> ติดเชื้อซ้ำแม้คุมปัจจัยอื่นแล้ว",
D="FESS เป็น<b>ขั้นท้าย</b>เมื่อรักษายาเต็มที่และทำ adenoidectomy แล้วไม่ดีขึ้น — จะถูกถ้าเป็นเด็ก CF มี <b>nasal polyp อุดเต็มโพรงจมูก</b> และ CT ผิดปกติชัด",
E="5 ครั้งต่อปี<b>เกินเกณฑ์ปกติ</b>จึงไม่ควรแค่ให้ความมั่นใจ — จะถูกถ้าเป็นเด็ก 3 ปีเข้าเนอสเซอรี่ <b>เป็นหวัด 6 ครั้งต่อปี</b> หายเองใน 7–10 วัน โตดี"),
trap="คิดว่าต้องมีภาพไซนัสก่อนส่งต่อ จึงเลือก X-ray เหมือนคีย์ — <b>sinusitis วินิจฉัยจากอาการ</b> ภาพใช้เมื่อสงสัย<b>ภาวะแทรกซ้อนหรือวางแผนผ่าตัด</b> และใช้ CT/MRI ไม่ใช่ plain film",
summary=["ABRS 3 แบบ: <b>น้ำมูก/ไอกลางวัน &gt;10 วัน · แย่ลงหลังดีขึ้น · ไข้ ≥39 °C + น้ำมูกเขียว ≥3 วัน</b>",
"ยาแรก: <b>amoxicillin ± clavulanate (45–90 mg/kg/วัน)</b> ประเมินซ้ำใน 72 ชั่วโมง",
"Recurrent: <b>≥3 ครั้ง/6 เดือน หรือ ≥4 ครั้ง/ปี</b>; Chronic: อาการต่อเนื่อง <b>&gt;12 สัปดาห์</b>",
"หาสาเหตุ: <b>allergic rhinitis, adenoid hypertrophy, GER, ควันบุหรี่, immunodeficiency, CF, PCD</b>",
"ตรวจเพิ่ม: <b>IgG/IgA/IgM, sweat chloride</b> เมื่อมีปอดหรือหูอักเสบซ้ำหรือโตช้า",
"ภาวะแทรกซ้อน: <b>orbital cellulitis, subdural/epidural empyema, Pott puffy tumor</b> → CT contrast",
"ศัลยกรรมในเด็ก: <b>adenoidectomy ก่อน FESS</b> และพ่น intranasal steroid กับล้างจมูกร่วม"],
opinion="ไม่ตรงกับคีย์ซึ่งใส่ <b>\"B?\"</b> แบบไม่มั่นใจ — เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลางถึงสูง</b> เพราะ AAP 2013 ไม่ให้ใช้ plain film และเด็กเป็นซ้ำเกินเกณฑ์ต้องหาต้นเหตุ",
variants=["เด็ก sinusitis ตาบวมแดง ตาโปน กลอกตาเจ็บ → <b>CT orbit contrast และ antibiotic IV</b>",
"เด็ก 7 ปี sinusitis ปอดอักเสบซ้ำ หัวใจอยู่ขวา → <b>primary ciliary dyskinesia (Kartagener)</b>",
"เด็ก 5 ปี nasal polyp ทั้งสองข้าง เลี้ยงไม่โต → <b>sweat chloride test</b>",
"เด็ก 8 ปีน้ำมูกใสและไอ 6 วัน ไข้หายแล้ว → <b>viral URI ไม่ให้ antibiotic</b>"],
mnemonic="<b>\"3 ใน 6 · 4 ใน 12 → หาต้นเหตุ ไม่ใช่หาเงาใน X-ray\"</b>",
guide="AAP Clinical Practice Guideline: Acute Bacterial Sinusitis in Children (2013); AAO-HNS Clinical Consensus: Pediatric Chronic Rhinosinusitis (2014)")

P[K(58)]=dict(
interp="เด็กหญิง 13 ปี<b>เป็นลมขณะยืนนาน มีอาการนำ ร้อน คลื่นไส้ ฟื้นเร็ว</b> = <b>vasovagal syncope</b> — แต่ถามการตรวจที่<b>ต้องทำในเด็กทุกคนที่เป็นลม</b>",
why="ส่วนใหญ่ในเด็กเป็น vasovagal ซึ่งวินิจฉัยจากประวัติ แต่สิ่งที่พลาดไม่ได้คือ<b>สาเหตุจากหัวใจที่ทำให้ตายเฉียบพลัน</b> ECG 12 leads ถูก เร็ว ไม่เจ็บ และเห็น <b>long QT, WPW, Brugada, AV block และ LVH จาก HCM</b> จึงแนะนำใน<b>ทุกราย</b>คู่กับประวัติ (รวมการตายกะทันหันในครอบครัว) ตรวจร่างกาย และวัดความดันท่านอน–ยืน ถ้าปกติทั้งหมดไม่ต้องตรวจต่อ · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"EKG\"</b> คู่กับโจทย์ \"Syncope ส่งอะไร\"",
wrong=dict(
B="EEG ใช้เมื่อสงสัย <b>ชัก</b> ซึ่งต่างที่สับสนหลังชักนาน กัดลิ้นด้านข้าง — จะถูกถ้าเป็นเด็ก 13 ปี <b>เกร็งกระตุก 3 นาที ปัสสาวะราด ซึมต่อ 30 นาที</b>",
C="CT สมองแทบไม่พบสาเหตุและได้รังสี — จะถูกถ้าเป็นเด็กที่ล้มแล้ว<b>ศีรษะกระแทก อาเจียนซ้ำ ซึมลง</b> หรือปวดหัวรุนแรงทันทีก่อนหมดสติ",
D="Tilt-table ใช้เมื่อ<b>เป็นซ้ำและยังไม่ชัด</b>หลังตรวจพื้นฐานแล้ว — จะถูกถ้าเป็นวัยรุ่นหน้ามืดทุกครั้งที่ลุก <b>ชีพจรขึ้น ≥40 ครั้ง/นาที</b>ใน 10 นาที สงสัย POTS",
E="Echo ทำเมื่อ<b>ประวัติ ตรวจร่างกาย หรือ ECG ผิดปกติ</b> — จะถูกถ้าเป็นเด็กชาย 15 ปี <b>เป็นลมขณะวิ่ง</b> มี murmur ดังขึ้นเมื่อ Valsalva"),
trap="ประวัติชัดว่าเป็น vasovagal จนคิดว่าไม่ต้องตรวจอะไร หรือกลัวชักจึงเลือก EEG — คำถามถาม <b>\"ทุกคน\"</b> จึงเป็น <b>ECG</b> ที่คัดโรคหัวใจอันตรายออก",
summary=["ทุกราย: <b>ประวัติ + ตรวจร่างกาย + orthostatic vital signs + ECG</b>",
"Red flags: <b>เป็นลมขณะออกแรง ไม่มีอาการนำ ใจสั่น/เจ็บอก murmur ครอบครัวตายก่อน 50 ปี</b>",
"ECG ที่ต้องหา: <b>QTc &gt;460–470 ms · delta wave · Brugada · LVH/T กลับ · AV block</b>",
"Vasovagal: <b>ยืนนาน ร้อน เจ็บ กลัวเลือด + อาการนำ</b> ฟื้นใน 1–2 นาที อาจกระตุกสั้น ๆ ได้",
"ดูแล: <b>ดื่มน้ำ เพิ่มเกลือ นั่งหรือนอนเมื่อมีอาการนำ</b> ทำ counter-pressure maneuver",
"Breath-holding spell อายุ <b>6 เดือน–5 ปี</b> หลังร้องหรือตกใจ → ตรวจ ferritin",
"POTS: ชีพจรเพิ่ม <b>≥40 ครั้ง/นาทีใน 10 นาที (วัยรุ่น)</b> โดยความดันไม่ตก"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และจดช้อยเดียว แต่ ACC/AHA 2017 แนะนำ <b>ECG ในการประเมินแรก</b>ของ syncope ทั้งเด็กและผู้ใหญ่",
variants=["เด็กหญิง 10 ปีเป็นลมเมื่อนาฬิกาปลุกดัง QTc 510 ms → <b>long QT syndrome ให้ β-blocker</b>",
"นักบาส 16 ปีเป็นลมขณะแข่ง ECG มี LVH → <b>งดกีฬาและทำ echocardiogram (HCM)</b>",
"เด็ก 2 ปีร้องจนเขียวแล้วหมดสติ 20 วินาที Hb 9 → <b>breath-holding spell ให้ธาตุเหล็ก</b>",
"เด็กเป็นลมหลังใจสั่น ECG PR สั้นมี delta wave → <b>WPW ส่ง ablation</b>"],
mnemonic="<b>\"ลมทุกคน ECG ทุกคน · ลมตอนวิ่ง = หัวใจ\"</b>",
guide="ACC/AHA/HRS Guideline for the Evaluation and Management of Syncope (2017); Nelson Textbook of Pediatrics 22nd ed. (Syncope)")

P[K(59)]=dict(
interp="เด็กชาย 10 ปี <b>จาม น้ำมูก คัดจมูก คันตาเกือบทุกวัน กระทบการนอนและเรียน turbinate ซีดบวม</b> = <b>allergic rhinitis ระดับ moderate–severe persistent</b> — ถามยาที่ได้ผลที่สุด",
why="สารก่อภูมิแพ้จับ IgE บน mast cell หลั่ง histamine (จาม คัน) แล้วตามด้วย <b>late phase ที่มี eosinophil และ cytokine</b> ซึ่งเป็นต้นเหตุของคัดจมูกเรื้อรัง <b>Intranasal corticosteroid ยับยั้งการอักเสบทั้งสองระยะ</b> จึงคุมได้<b>ทุกอาการรวมคัดจมูกและตา</b> ดีกว่ายาต้านฮิสตามีนและ montelukast เริ่มเห็นผลใน 12 ชั่วโมงถึงไม่กี่วัน เต็มที่ราว 2 สัปดาห์ ใช้ทุกวันและพ่นชี้ออกจาก septum · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"ICS\"</b> คู่กับ \"most potent treatment\"",
wrong=dict(
B="Antihistamine รุ่นสองคุม<b>คัน จาม น้ำมูก</b>ได้เร็ว แต่แก้คัดจมูกได้น้อย — จะถูกถ้าเป็นเด็ก 8 ปีมีอาการ<b>สัปดาห์ละ 1–2 วัน เล็กน้อย</b> ไม่กระทบการนอน",
C="Montelukast ได้ผล<b>ด้อยกว่า INCS</b> และมี boxed warning เรื่อง<b>อารมณ์และพฤติกรรม</b> — จะถูกถ้าเป็นเด็กที่มี asthma ร่วมและ<b>ใช้ยาพ่นไม่ได้เลย</b> หลังคุยความเสี่ยงแล้ว",
D="Pseudoephedrine ลดคัดจมูกชั่วคราวแต่<b>นอนไม่หลับ ใจสั่น ความดันขึ้น</b> ไม่แก้การอักเสบ — จะถูกถ้าเป็นวัยรุ่น 15 ปี<b>ต้องขึ้นเครื่องบิน</b>ขณะคัดจมูกมาก ใช้ไม่กี่วัน",
E="Cromolyn ปลอดภัยมากแต่<b>ฤทธิ์อ่อนและต้องพ่นวันละ 3–4 ครั้ง</b>ก่อนสัมผัส — จะถูกถ้าเป็นเด็ก 3 ปี <b>แพ้แมว จะไปบ้านเพื่อนที่เลี้ยงแมว</b> และผู้ปกครองไม่อยากใช้ steroid"),
trap="เลือก antihistamine เพราะเป็นยาที่ใช้บ่อยที่สุดในชีวิตจริง — โจทย์ถาม <b>\"ได้ผลที่สุด\"</b> และให้<b>คัดจมูก + กระทบการนอน</b> = moderate–severe → <b>intranasal steroid</b>",
summary=["ARIA: <b>intermittent &lt;4 วัน/สัปดาห์หรือ &lt;4 สัปดาห์ · persistent มากกว่านั้นทั้งสอง</b>",
"Moderate–severe = <b>กระทบการนอน เรียน กิจวัตร หรือรบกวนมาก</b> อย่างน้อยหนึ่งข้อ",
"ขั้นยา: <b>INCS หรือ INCS + intranasal antihistamine แบบผสม</b> → เพิ่ม oral antihistamine/ตา → immunotherapy",
"พ่นถูกวิธี: <b>ก้มหน้าเล็กน้อย ชี้ไปทางหูข้างเดียวกัน ไม่สูดแรง</b> ลดเลือดกำเดา",
"อาการแสดง: <b>allergic shiners, Dennie-Morgan lines, nasal crease, turbinate ซีดบวม</b>",
"สารก่อภูมิแพ้หลักในไทย: <b>ไรฝุ่น แมลงสาบ แมว หญ้า</b>; ยืนยันด้วย skin prick test",
"ตรวจโรคร่วม: <b>asthma, sinusitis, หูชั้นกลางมีน้ำ, OSA, atopic dermatitis</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ ต้นฉบับเขียน \"ICS\" ซึ่งในบริบทนี้คือ <b>intranasal</b> ไม่ใช่ inhaled ARIA 2024–2025 ให้ <b>INCS เหนือ antihistamine พ่น</b> และให้<b>ยาพ่นผสมสองตัว</b>นำ INCS เดี่ยว แต่ไม่มีช้อยยาผสม",
variants=["เด็ก AR ใช้ INCS ถูกวิธี 4 สัปดาห์ยังคัด → <b>เพิ่ม intranasal antihistamine (azelastine)</b>",
"เด็ก 9 ปี AR แพ้ไรฝุ่น คุมไม่ได้แม้ใช้ยาครบ → <b>allergen immunotherapy</b>",
"เด็ก 4 ปีน้ำมูกเหม็นข้างเดียว → <b>foreign body ในจมูก</b>",
"วัยรุ่นใช้ oxymetazoline พ่นทุกวัน 2 เดือน คัดมากขึ้น → <b>rhinitis medicamentosa หยุดยาและใช้ INCS</b>"],
mnemonic="<b>\"คัดจมูกเรื้อรัง = อักเสบ = Steroid พ่นจมูก\"</b>",
guide="ARIA–EAACI Guidelines 2024–2025 Revision (Intranasal Treatments); AAAAI/ACAAI Rhinitis Practice Parameter (2020)")

P[K(60)]=dict(
interp="เด็กชาย 15 ปี<b>ปื้นขาวเป็นขุยละเอียดหลายจุดรวมกันที่หลังและอก</b> = <b>pityriasis (tinea) versicolor</b> — ถามการตรวจยืนยันที่เหมาะที่สุด",
why="เกิดจาก <b>Malassezia</b> ซึ่งเป็น yeast ปกติบนผิวที่เปลี่ยนเป็น<b>รูปเส้นใย (hyphae)</b>เมื่อร้อนชื้น มัน และเหงื่อมาก สร้าง <b>azelaic acid</b> กด melanocyte จึงเห็นเป็นปื้นขาว ขูดขุยแล้วหยด <b>KOH ร่วมกับ methylene blue</b> จะเห็น<b>เส้นใยสั้นกับ spore กลมเป็นกลุ่ม \"spaghetti and meatballs\"</b> สีช่วยให้เห็นชัดขึ้น ทำได้ทันทีที่ห้องตรวจ รักษาด้วยยาทา/แชมพู ketoconazole หรือ selenium sulfide · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"Methylene blue\"</b> ประกอบรูปผื่น",
wrong=dict(
B="Gram stain ใช้หา<b>แบคทีเรีย</b> เช่น S. aureus ในตุ่มหนอง — จะถูกถ้าเป็นเด็ก 5 ปี <b>สะเก็ดสีน้ำผึ้งรอบปาก</b> (impetigo) ที่ดื้อยาและต้องการหาเชื้อ",
C="Tzanck smear หา <b>multinucleated giant cell</b> ของ HSV/VZV จากฐานตุ่มน้ำ แต่รายนี้ไม่มีตุ่มน้ำ — จะถูกถ้าเป็นเด็ก 10 ปี <b>ตุ่มน้ำเป็นกลุ่มบนฐานแดง</b> และไม่มี PCR",
D="Skin biopsy รุกล้ำเกินไปเมื่อขูดตรวจได้ — จะถูกถ้าเป็นวัยรุ่นปื้นขาว<b>ชาและไม่มีเหงื่อ</b> สงสัยโรคเรื้อน หรือ mycosis fungoides ที่ KOH ลบ",
E="Patch test หาสารที่ทำให้เกิด <b>allergic contact dermatitis</b> — จะถูกถ้าเป็นวัยรุ่น<b>ผื่นคันแดงใต้สายนาฬิกา</b>เป็นซ้ำทุกครั้งที่ใส่"),
trap="ไม่คุ้นว่า <b>methylene blue</b> ใช้กับเชื้อรา (นึกถึง methemoglobinemia) จึงข้ามไปเลือก biopsy — ผื่น<b>มีขุย = ขูดได้</b> ให้<b>ขูดดูใต้กล้องก่อน</b>เสมอ",
summary=["PV: <b>ปื้นขาว/ชมพู/น้ำตาล ขุยละเอียด ที่หลัง อก ต้นแขน</b> ในวัยรุ่น ไม่ค่อยคัน",
"ตรวจ: <b>KOH + methylene blue → spaghetti & meatballs</b>; Wood lamp เหลืองทอง (บวกราวหนึ่งในสาม)",
"Scratch sign: <b>ขูดเบา ๆ แล้วขุยชัดขึ้น</b> (Besnier) ช่วยแยกจากปื้นขาวอื่น",
"รักษา: <b>ketoconazole 2% shampoo ทิ้งไว้ 5 นาที 3 วัน หรือ selenium sulfide 2.5% 7 วัน</b>",
"เป็นกว้างหรือดื้อ: <b>fluconazole 300 mg สัปดาห์ละครั้ง 2 สัปดาห์</b>; ห้าม ketoconazole กิน (พิษตับ)",
"<b>Griseofulvin และ terbinafine กินไม่ได้ผล</b> เพราะไม่ใช่ dermatophyte",
"สีผิวกลับช้า<b>หลายเดือน</b> ไม่ได้แปลว่ารักษาไม่หาย; เป็นซ้ำบ่อยในหน้าร้อน"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และรูปไม่ได้แนบมา แต่ผู้จดระบุโรคไว้ ในไทยนิยม <b>KOH ผสม methylene blue หรือ Parker ink</b> จึงเข้ากับช้อยที่จดได้",
variants=["เด็ก 7 ปีปื้นขาวขอบไม่ชัดที่แก้ม ผิวแห้ง KOH ลบ → <b>pityriasis alba ให้ emollient</b>",
"เด็กปื้นขาวล้วนขอบชัดรอบตาและมือ ไม่มีขุย Wood lamp ขาวจ้า → <b>vitiligo</b>",
"เด็กผื่นวงขอบนูนมีขุย กลางหาย KOH เห็น septate hyphae → <b>tinea corporis ให้ topical azole/terbinafine</b>",
"ปื้นขาวชาที่ต้นแขน เส้นประสาทโต → <b>leprosy ทำ slit-skin smear</b>"],
mnemonic="<b>\"Spaghetti & Meatballs = Malassezia\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Cutaneous fungal infections); Hurwitz Clinical Pediatric Dermatology 6th ed. (2022)")
ap=mkap(P,K)
ap(55,'summary',4,' ไม่มีเลือดออก');ap(55,'summary',6,'ตามปกติ');ap(55,'summary',1,'จึงเริ่มมีอาการ');ap(55,'variants',0,'ใน 1–2 วัน')
ap(58,'summary',0,' ถ้าปกติหมดไม่ต้องตรวจเพิ่ม');ap(58,'summary',5,' ถ้าต่ำให้ธาตุเหล็ก');ap(58,'variants',2,' และสอนผู้ปกครอง')
ap(59,'summary',5,' หรือ specific IgE')
ap(60,'summary',2,' ในทางคลินิก')
save(P,'data_ped','zq78B_10')
