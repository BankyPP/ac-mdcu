from _save import save,mkap
K=lambda n:'MDCU73|RoB|'+n
P={}
P[K('1')]=dict(
interp='ทารก 7 เดือน<b>ท้องเสียเป็นน้ำ 1 สัปดาห์ร่วมกับผื่นแดงรอบทวารหนัก</b> = ชวนให้นึกถึง <b>zinc deficiency</b> ช้อยเป็น enzyme ของสารอาหารคนละตัว — ถามผลแลปที่ตามมา',
why='Zinc เป็น cofactor ของ enzyme จำนวนมาก รวมถึง <b>alkaline phosphatase (ALP)</b> เมื่อขาด ALP จึง<b>ต่ำ</b> ใช้เป็นเบาะแสทางอ้อมได้ ท้องเสียทำให้<b>เสีย zinc ทางอุจจาระ</b> และเมื่อขาดเยื่อบุลำไส้ซ่อมช้า ท้องเสียจึงยิ่งนาน ผิวหนังที่แบ่งตัวเร็วจะเกิดผื่นแดงลอก<b>รอบปาก รอบทวาร และปลายมือเท้า</b> ร่วมกับผมร่วงและติดเชื้อง่าย ตรวจยืนยันด้วย <b>plasma zinc</b> ซึ่งต่ำลวงได้ช่วงอักเสบ · ไฟล์ไม่มีคีย์และไม่ได้จดคำถาม แต่ช้อยเขียนว่า <b>"Decreased ALP"</b>',
wrong=dict(
A='Lysyl hydroxylase ใช้ <b>vitamin C</b> เป็น cofactor ในการสร้าง collagen — จะถูกถ้าเป็นเด็ก 2 ปี<b>กินแต่นมต้ม เหงือกบวมเลือดออก ปวดขาไม่ยอมเดิน</b> (scurvy)',
B='Transketolase ใช้ <b>thiamine (B1)</b> วัดในเม็ดเลือดแดง — จะถูกถ้าเป็นทารก 3 เดือนกินนมแม่ที่แม่งดของแสลง มี<b>หัวใจวายเฉียบพลันและเสียงแหบ</b> (infantile beriberi)',
D='Ceruloplasmin เป็น acute phase reactant ไม่ใช่ตัวชี้ zinc และ<b>ได้ zinc มากกลับทำให้ copper ต่ำ</b> — จะถูกถ้าเป็นเด็กที่มี<b>ไข้และการอักเสบเรื้อรัง</b> ซึ่ง ceruloplasmin สูงขึ้นได้',
E='Aminotransferase ใช้ <b>vitamin B6</b> เป็น cofactor และสูงเมื่อเซลล์ตับเสีย — จะถูกถ้าเป็นเด็ก 5 ปี<b>ไข้ คลื่นไส้ ตัวเหลือง ตับโตกดเจ็บ</b> จาก hepatitis A'),
trap='เห็นผื่นรอบก้นแล้วคิดแค่<b>ระคายเคืองจากอุจจาระ</b> หรือจำคู่ enzyme กับวิตามินสลับกัน — จับคู่ไว้ให้แม่น: <b>C–hydroxylase, B1–transketolase, zinc–ALP, copper–ceruloplasmin</b>',
summary=[
'Zinc deficiency: <b>ผื่นรอบปาก รอบก้น ปลายมือเท้า + ท้องเสีย + ผมร่วง</b> และโตช้า ติดเชื้อง่าย',
'แลป: <b>plasma zinc ต่ำ ALP ต่ำ</b> ควรเจาะเช้าและแปลผลร่วมกับ CRP และ albumin',
'คู่ enzyme: <b>B1 = transketolase · C = prolyl/lysyl hydroxylase · B6 = aminotransferase</b>',
'<b>Acrodermatitis enteropathica</b>: AR ยีน SLC39A4 เริ่มเมื่อหย่านมแม่ ต้องกิน zinc ตลอดชีวิต',
'กลุ่มเสี่ยง: <b>ท้องเสียเรื้อรัง คลอดก่อนกำหนด short bowel, TPN ที่ไม่เติม zinc</b>',
'รักษาภาวะขาด: elemental zinc <b>1–3 mg/kg/วัน</b> ผื่นมักดีขึ้นภายใน 1–2 สัปดาห์',
'ท้องเสียเฉียบพลันทั่วไป: WHO 2024 ใช้ zinc <b>5 mg/วัน 10–14 วัน</b> ร่วมกับ ORS'],
opinion='ไฟล์ไม่มีคีย์ ตอบ C <b>ความมั่นใจปานกลางถึงสูง</b> — ผื่นรอบก้นกับท้องเสียและช้อยที่เป็น enzyme ทั้งชุดชี้ zinc MDCU72 RoC มีโจทย์คล้ายกันแต่คนทำเฉลยระบาย <b>"decreased lysyl hydroxylase"</b> ซึ่งเป็นของ vitamin C จึงไม่เห็นด้วย',
mnemonic='<b>"Zinc ขาด → ALP ตก · ผื่นรอบรู (ปาก ก้น) + ปลายมือเท้า"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Micronutrient mineral deficiencies); WHO Guideline on management of pneumonia and diarrhoea in children (2024)',
variants=[
'ทารก 5 เดือนเพิ่งหย่านมแม่ มีผื่นรอบปากและก้น ผมร่วง → <b>acrodermatitis enteropathica ให้ zinc</b>',
'ทารกชาย 3 เดือนชัก ผมหงิกเปราะ copper และ ceruloplasmin ต่ำ → <b>Menkes disease</b>',
'ทารก short bowel ได้ TPN มีผื่นรอบก้น ALP 40 → <b>ตรวจและเพิ่ม zinc ใน TPN</b>',
'เด็กกิน zinc ขนาดสูงนาน ซีด neutrophil ต่ำ → <b>copper deficiency</b>'])
P[K('2')]=dict(
interp='ผื่นแดงมีขุยหลายจุดที่<b>ลำตัว หลัง ต้นขา เรียงตามแนวร่องผิวหนัง</b> = การกระจายตาม <b>Langer lines</b> — ถามการวินิจฉัยจากรูปแบบการเรียงตัว',
why='Pityriasis rosea เป็นผื่นหายเอง เชื่อว่าสัมพันธ์กับ<b>การกำเริบของ HHV-6/7</b> พบมากอายุ 10–35 ปี ราวครึ่งขึ้นไปมี <b>herald patch</b> ขนาด 2–5 cm นำมาก่อน 1–2 สัปดาห์ แล้วจึงมีผื่นรูปไข่สีชมพู <b>ขุยบางเป็นวงด้านใน (collarette)</b> แกนยาวขนานกับแนวผิวหนัง จนเห็นเป็น <b>ต้นคริสต์มาสที่หลัง</b> วินิจฉัยจากอาการ หายใน 6–8 สัปดาห์ รักษาตามอาการคัน · ไฟล์ไม่มีคีย์แยก แต่ผู้จดเขียนต่อท้ายโจทย์ว่า <b>"Pityriasis rosea"</b>',
wrong=dict(
A='Psoriasis เป็นปื้น<b>ขอบคม สะเก็ดเงินหนา</b> ที่ข้อศอก เข่า หนังศีรษะ ไม่เรียงตามแนวผิว — จะถูกถ้าเป็นเด็ก 10 ปีมีปื้นหนาที่ข้อศอกสองข้าง <b>เล็บเป็นหลุม</b>',
C='Tinea corporis เป็น<b>วงแหวนขอบนูนมีขุยที่ขอบนอก</b> มักมี 1–3 วง — จะถูกถ้าเป็นเด็กเลี้ยงแมว มีวงแดงคัน 2 วงที่แขน ขยายช้า ๆ และ <b>KOH พบ hyphae</b>',
D='Secondary syphilis คล้าย PR มากแต่<b>ลามฝ่ามือฝ่าเท้า</b> และมีต่อมน้ำเหลืองโต — จะถูกถ้าเป็นวัยรุ่นมีเพศสัมพันธ์ไม่ป้องกัน ผื่นไม่คันรวม<b>ฝ่ามือฝ่าเท้า RPR บวก</b>',
E='Nummular eczema เป็น<b>ปื้นกลมเหรียญ คันมาก มีน้ำเหลืองซึม</b> ที่แขนขา — จะถูกถ้าเป็นเด็กผิวแห้ง มีปื้นกลมตกสะเก็ดเยิ้มที่หน้าแข้ง <b>คันจนเกาเลือดออก</b>'),
trap='มองแค่ <b>papule + scale</b> แล้วเลือก psoriasis หรือกลาก — คำที่ตัดสินคือ <b>"along skin crease"</b> และในวัยรุ่นอย่าลืมดูฝ่ามือฝ่าเท้าเพื่อแยก syphilis',
summary=[
'PR: <b>herald patch → 1–2 สัปดาห์ → ผื่นรูปไข่ทั่วลำตัว</b> เรียงตาม Langer lines',
'ขุยแบบ <b>collarette</b> อยู่ขอบในของผื่น หันปลายเข้าหาตรงกลาง ต่างจากกลากที่ขุยอยู่ขอบนอก',
'ดำเนินโรค: <b>หายเอง 6–8 สัปดาห์</b> อาจยาวถึง 12 สัปดาห์ เป็นซ้ำน้อยกว่า 5% และไม่ต้องแยกตัวจากโรงเรียน',
'รักษา: <b>ให้ความมั่นใจ emollient, antihistamine, topical steroid อ่อน</b> เมื่อคัน; เลี่ยงน้ำร้อนและสบู่แรง',
'<b>Inverse PR</b> ขึ้นรักแร้และขาหนีบ พบในเด็กเล็กและคนผิวคล้ำมากกว่า',
'ตรวจ <b>RPR/VDRL</b> ในวัยรุ่นที่มีเพศสัมพันธ์ ผื่นไม่คัน หรือมีผื่นฝ่ามือฝ่าเท้า',
'หญิงตั้งครรภ์ที่เป็น PR ช่วง <b>15 สัปดาห์แรก</b> เสี่ยงแท้งมากขึ้น ควรติดตามใกล้ชิด'],
opinion='เห็นด้วยกับคำตอบที่ผู้จดเขียนไว้ (B) <b>ความมั่นใจสูง</b> — การเรียงตามร่องผิวหนังเป็นลักษณะเฉพาะที่สุดของ PR ไฟล์ไม่ได้จด <b>herald patch</b> และช้อย A, C–E เว็บเติมเองจากโรคที่ต้องแยก',
mnemonic='<b>"PR = แม่มาก่อน (herald) ลูกตามเป็นต้นคริสต์มาส"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Pityriasis rosea); AAD patient and clinician resources: Pityriasis rosea',
variants=[
'วัยรุ่นมีปื้นรูปไข่ 4 cm ที่หน้าอกวงเดียว ขุยขอบใน 5 วันก่อน → <b>herald patch</b> รอดูผื่นตามมา',
'เด็กได้ griseofulvin 2 สัปดาห์จากวงเดียว แล้วผื่นขึ้นทั่วหลัง → <b>PR ที่ถูกรักษาเป็นกลาก</b>',
'ผื่นคล้าย PR แต่ลามฝ่ามือฝ่าเท้า ปากมี mucous patch → <b>secondary syphilis ให้ benzathine penicillin</b>',
'ผื่นรูปไข่นานเกิน 3 เดือนไม่หาย → <b>ทบทวนวินิจฉัย พิจารณา biopsy</b>'])
P[K('3')]=dict(
interp='ทารกไข้สูง 3 วัน <b>พอไข้ลงจึงมีผื่นแดง maculopapular ที่ลำตัว</b> = roseola infantum (exanthem subitum) — ถามเชื้อก่อโรคจากลำดับไข้กับผื่น',
why='หัวใจคือ<b>ลำดับเวลาของไข้กับผื่น</b> HHV-6B ติดเด็กเกือบทุกคนก่อน 2 ปี เมื่อภูมิจากแม่หมดที่ 6–12 เดือน เชื้อเพิ่มจำนวนใน CD4 T cell ทำให้<b>ไข้สูง 39–40 °C 3–5 วันโดยเด็กดูดี</b> เมื่อภูมิคุ้มกันเริ่มจับเชื้อได้ ไข้ลงแล้ว<b>ผื่นสีชมพูขึ้นที่ลำตัว</b> ลามไปคอและแขนขา อยู่ 1–3 วันโดยไม่ลอก อาจเห็น Nagayama spots ที่เพดานอ่อน รักษาตามอาการ · ไฟล์ไม่มีคีย์แยก แต่ผู้จดเขียนคำตอบต่อท้ายว่า <b>"HHV-6"</b>',
wrong=dict(
B='Measles ผื่นขึ้น<b>ขณะไข้สูงที่สุด</b> เริ่มจากไรผมลงล่าง มี cough, coryza, conjunctivitis และ Koplik spots — จะถูกถ้าเป็นทารก 10 เดือน<b>ไม่ได้ MMR ตาแดง ไอ ผื่นเริ่มที่หน้า</b>',
C='Rubella ไข้ต่ำ ผื่นเริ่มที่หน้าแล้วหายใน 3 วัน และ<b>ต่อมน้ำเหลืองหลังหูกับท้ายทอยโต</b> — จะถูกถ้าเป็นเด็ก 6 ปีไม่ได้วัคซีน <b>ไข้ต่ำ ๆ ต่อมหลังหูโต</b>',
D='Parvovirus B19 ทำให้<b>แก้มแดงเหมือนถูกตบ</b> แล้วเป็นผื่นลายลูกไม้ที่แขนขา — จะถูกถ้าเป็นเด็ก 7 ปีสบายดี <b>แก้มแดงสองข้าง</b> ตามด้วยผื่นร่างแหที่แขน',
E='GAS ทำให้ scarlet fever ผื่น<b>สากเหมือนกระดาษทราย</b>พร้อมเจ็บคอ พบน้อยก่อน 3 ปี — จะถูกถ้าเป็นเด็ก 7 ปี<b>เจ็บคอ ลิ้นสตรอว์เบอร์รี ผื่นสาก</b>'),
trap='เห็น<b>ไข้ + ผื่น maculopapular</b> แล้วเลือกหัด — ให้ถามก่อนว่า<b>ผื่นขึ้นตอนไข้ยังสูงหรือไข้ลงแล้ว</b> และเด็กดูป่วยหรือดูดี เพราะลักษณะผื่นอย่างเดียวแยกไม่ได้',
summary=[
'วันที่ผื่นขึ้น: <b>varicella วันที่ 1 · scarlet 2 · measles 4 · roseola หลังไข้ลง</b>',
'Roseola พบ <b>6–24 เดือน</b> สูงสุดราว 9–12 เดือน แพร่ทางน้ำลายจากผู้ใหญ่ในบ้าน',
'ภาวะแทรกซ้อนที่พบบ่อยสุด: <b>febrile seizure ราว 10–15%</b> ช่วงไข้สูง โดยมากเป็นชนิด simple',
'ไม่ต้องตรวจยืนยันในเด็กแข็งแรง; <b>PCR</b> ใช้ในผู้ปลูกถ่ายอวัยวะหรือสงสัย encephalitis',
'รักษาตามอาการ; <b>ganciclovir หรือ foscarnet</b> เฉพาะภูมิต่ำที่มี encephalitis',
'ระวัง: ผื่นหลังได้ amoxicillin วันที่ 3 มัก<b>ถูกเข้าใจผิดว่าแพ้ยา</b> จนติดป้ายแพ้ penicillin ไปตลอด',
'เมื่อผื่นขึ้นเด็ก<b>มักพ้นช่วงไข้แล้ว</b> กลับไปสถานรับเลี้ยงเด็กได้ถ้าไม่มีไข้และดูดี'],
opinion='เห็นด้วยกับคำตอบที่ผู้จดเขียนไว้ (A) <b>ความมั่นใจสูง</b> — ลำดับไข้แล้วตามด้วยผื่นที่ลำตัวตรง roseola ไฟล์เขียนแค่คำว่า <b>"then"</b> เว็บจึงแปลว่าผื่นขึ้นหลังไข้ลงให้ชัด',
mnemonic='<b>"ไข้ลง ผื่นลง (ลำตัว) = Roseola · ไข้ขึ้น ผื่นขึ้น = Measles"</b>',
guide='AAP Red Book 2024–2027 (Human Herpesvirus 6 and 7); Nelson Textbook of Pediatrics 22nd ed. (Roseola)',
variants=[
'เด็ก 11 เดือนไข้สูง 4 วัน ได้ amoxicillin พอไข้ลงมีผื่นชมพู ดูดี → <b>roseola ไม่ใช่แพ้ยา</b>',
'เด็กไข้ 4 วัน ตาแดง จุดขาวที่กระพุ้งแก้ม ผื่นเริ่มไรผม → <b>measles ให้ vitamin A</b>',
'เด็ก thalassemia ซีดลงเร็ว reticulocyte 0.1% → <b>parvovirus B19 aplastic crisis</b>',
'เด็กหลังปลูกถ่ายไขกระดูก สับสน PCR HHV-6 บวกใน CSF → <b>ganciclovir หรือ foscarnet</b>'])
P[K('4')]=dict(
interp='ทารกไข้และชัก <b>กระหม่อมหน้าโป่ง แต่ยังตื่นตัวดี</b> = febrile seizure จากช่วงไข้ของ roseola มากกว่า bacterial meningitis — ถามเชื้อที่น่าจะเป็นที่สุด',
why='HHV-6 เป็นสาเหตุของ<b>ชักจากไข้ครั้งแรกราว 1 ใน 5–1 ใน 3</b>ของทารก เพราะไข้ขึ้นเร็วและเชื้อเข้าระบบประสาทได้ รายงานพบ<b>กระหม่อมหน้าโป่งได้ราวหนึ่งในสี่</b>ของ roseola โดย CSF ปกติ เชื่อว่าความดันในกะโหลกเพิ่มชั่วคราว จุดแยกจาก meningitis คือ<b>เด็กตื่นดีหลังชัก</b> ถึงอย่างนั้นอาการนี้เป็น<b>ข้อบ่งชี้ให้ทำ LP</b> และเริ่มยาปฏิชีวนะถ้าทำทันทีไม่ได้ · ไฟล์ไม่มีคีย์แยก แต่ผู้จดเขียนคำตอบต่อท้ายว่า <b>"HHV-6"</b> ตรงกับลักษณะ "alert"',
wrong=dict(
B='S. pneumoniae ทำให้ meningitis ที่<b>ซึม ร้องเสียงแหลม ไม่กิน</b> เด็กไม่ควรตื่นดี — จะถูกถ้าเป็นทารก 9 เดือนไข้ ซึม กระหม่อมโป่ง <b>CSF WBC 2,000 neutrophil 90% น้ำตาลต่ำ</b>',
C='Hib พบน้อยลงมากหลังวัคซีนรวมใน EPI ไทย และเด็กจะ<b>ป่วยหนัก</b> — จะถูกถ้าเป็นทารก 7 เดือน<b>ยังไม่เคยได้วัคซีน</b> ซึม ชัก CSF พบ gram-negative coccobacilli',
D='HSV ทำให้ <b>encephalitis: ซึม ชักเฉพาะที่</b> พฤติกรรมเปลี่ยน — จะถูกถ้าเป็นเด็ก 2 ปีไข้ ชักซีกขวาซ้ำ ปลุกไม่ค่อยตื่น <b>CSF lymphocyte สูงและมี RBC</b>',
E='N. meningitidis <b>ทรุดเร็วพร้อมจุดเลือดออกและช็อก</b> — จะถูกถ้าเป็นเด็กไข้ไม่ถึงวัน ซึม มือเท้าเย็น <b>purpura ลามที่ขาสองข้าง</b>'),
trap='จำว่า <b>bulging fontanelle = meningitis</b> แล้วเลือกแบคทีเรีย — คำว่า <b>alert</b> คือตัวตัดสินในข้อสอบ แต่ในห้องฉุกเฉินให้ทำ LP ก่อนเสมอ เพราะ meningitis ระยะแรกอาจยังดูดี',
summary=[
'ทารกไข้ + กระหม่อมโป่ง: <b>ทำ LP</b> ถ้าอาการคงที่และไม่มีข้อห้าม แม้เด็กจะดูดีหลังชักก็ตาม',
'กระหม่อมปกติจะ<b>แบนหรือบุ๋มเล็กน้อยเมื่ออุ้มนั่งและสงบ</b> ต้องไม่ตรวจขณะร้อง',
'CSF bacterial: <b>WBC &gt;1,000 PMN เด่น น้ำตาล &lt;40 โปรตีน &gt;100</b>; roseola CSF ปกติ',
'Simple febrile seizure ที่ดูดีหลังชัก: <b>ไม่ต้อง EEG, CT หรือเจาะเลือดเป็นประจำ</b>',
'Meningitis ทารก &gt;1 เดือน: <b>ceftriaxone หรือ cefotaxime + vancomycin</b> ± dexamethasone',
'HSV เริ่ม acyclovir เมื่อ <b>ซึม ชักเฉพาะที่ หรืออายุ &lt;1 เดือนที่ดูป่วย</b> โดยไม่รอผล PCR ของ CSF',
'ห้ามทำ LP ทันทีเมื่อ <b>ช็อก หายใจไม่คงที่ focal deficit หรือเกล็ดเลือดต่ำมาก</b>'],
opinion='เห็นด้วยกับคำตอบที่ผู้จดเขียนไว้ (A) <b>ความมั่นใจปานกลางถึงสูง</b> — คำว่า alert ชี้ทางนี้ และเป็นโจทย์เดียวกับ MDCU73 RoA ข้อควรระวังคือ<b>คำตอบข้อสอบไม่เท่ากับแนวปฏิบัติ</b> ผู้ป่วยจริงต้องได้ LP ก่อน',
mnemonic='<b>"โป่งแต่ยิ้ม = HHV-6 · โป่งและซึม = meningitis (แต่เจาะทั้งคู่)"</b>',
guide='AAP Red Book 2024–2027 (HHV-6 and HHV-7); AAP Febrile Seizures Guideline (2011); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'ทารก 8 เดือนไข้ ชัก กระหม่อมโป่ง ตื่นดี CSF ปกติ 2 วันต่อมาไข้ลงผื่นขึ้น → <b>roseola</b>',
'ทารก 5 เดือนไม่มีไข้ ซึม กระหม่อมโป่ง จอตามีเลือดออก → <b>abusive head trauma</b>',
'ทารก 4 เดือน meningitis รักษา 5 วันแล้วไข้กลับ ศีรษะโตขึ้น → <b>US หรือ MRI หา subdural effusion</b>',
'เด็ก 3 ปีชักจากไข้ 5 นาที ตื่นดี ตรวจปกติ → <b>หาแหล่งไข้และให้ความรู้พ่อแม่</b>'])
P[K('5')]=dict(
interp='เด็ก 1 ปี<b>กินแต่นม ปวดขามากจนกรีดร้อง นอนกางขาแบบกบ</b> = scurvy (vitamin C deficiency) — ถาม<b>กลไกของความปวด</b> ไม่ได้ถามชื่อโรคโดยตรง',
why='Vitamin C จำเป็นต่อ <b>prolyl และ lysyl hydroxylase</b> ที่ทำให้ collagen เชื่อมข้ามกันแข็งแรง เมื่อขาด ผนังหลอดเลือดฝอยเปราะ และ periosteum ของเด็กเกาะกระดูกหลวม จึงมี<b>เลือดเซาะใต้เยื่อหุ้มกระดูก</b>โดยเฉพาะปลายล่าง femur และ tibia เยื่อนี้มีเส้นประสาทมาก จึงปวดรุนแรงเมื่อขยับ เด็กเลย<b>งอสะโพกและเข่ากางออก (pseudoparalysis)</b> นมวัวโดยเฉพาะที่ต้มหรือ UHT มี vitamin C น้อย · ไฟล์ไม่มีคีย์ ผู้จดเขียนว่า <b>"อ่านโจทย์แล้วเหมือนชงเป็น scurvy"</b>',
wrong=dict(
B='Osteomyelitis ปวด<b>ข้างเดียวเฉพาะจุด มีไข้ CRP สูง</b> ไม่เกี่ยวกับอาหาร — จะถูกถ้าเป็นเด็ก 1 ปีไข้ 39 °C ไม่ขยับขาซ้าย <b>กดเจ็บที่ปลาย femur</b> เพาะเชื้อขึ้น S. aureus',
C='Polyneuropathy ทำให้<b>อ่อนแรงจริงและ reflex หาย</b> ไม่ใช่ปวดจนไม่ยอมขยับ — จะถูกถ้าเป็นทารกขาด B1 หรือเด็กหลังท้องเสีย <b>อ่อนแรงไล่จากขาขึ้นบน DTR หาย</b>',
D='กระดูกหักใน scurvy เกิดได้ที่ <b>metaphysis</b> แต่ไม่ใช่กลไกหลักของความปวด — จะถูกถ้าเป็นทารกยังไม่เดินที่มี <b>spiral fracture ของ femur</b> ประวัติไม่เข้ากัน สงสัยถูกทำร้าย',
E='Septic arthritis ท่ากางขาแบบกบได้แต่<b>เป็นข้อเดียว ไข้สูง ขยับข้อไม่ได้เลย</b> — จะถูกถ้าเป็นทารก 1 ปีไข้ สะโพกขวางอกางออก <b>US มีน้ำในข้อ</b> ESR 60'),
trap='เห็น <b>frog leg</b> แล้วคิดถึงกล้ามเนื้ออ่อนแรง (SMA) จึงเลือก polyneuropathy — แยกที่<b>ปวดหรือไม่ปวด</b> SMA อ่อนปวกเปียกแต่ไม่ปวด ส่วน scurvy <b>แรงดีแต่ปวดจนไม่ขยับ</b>',
summary=[
'Scurvy เกิดหลังขาด vitamin C ราว <b>1–3 เดือน</b> พบมากอายุ 6–24 เดือนและเด็กเลือกกิน (autism)',
'อาการ: <b>เหงือกบวมม่วงเลือดออก, petechiae รอบรูขน, ปวดขา, ผมขด</b> และหงุดหงิดเมื่อถูกอุ้ม',
'X-ray: <b>Fränkel line, Wimberger ring, Pelkan spur, Trümmerfeld zone, ground-glass</b> เด่นที่รอบเข่า',
'รักษา: vitamin C <b>100–300 mg/วัน</b> ปวดลดใน 1–2 วัน ให้ต่อจนครบ 1–3 เดือน',
'ซีดร่วมได้จาก <b>ขาดเหล็กและ folate</b> เพราะกินแต่นม ต้องตรวจและแก้พร้อมกัน',
'Rosary: scurvy <b>แหลมและเจ็บ</b> · rickets <b>มนและไม่เจ็บ</b> ทั้งคู่เห็นที่รอยต่อซี่โครงกับกระดูกอ่อน',
'นมแม่มี vitamin C พอถ้าแม่กินปกติ; <b>เริ่มอาหารเสริมที่มีผลไม้ตั้งแต่ 6 เดือน</b>'],
opinion='ไฟล์ไม่มีคีย์ ตอบ A <b>ความมั่นใจสูง</b> — ตรงกับ MDCU78 RoB และ MDCU74 RoA ที่เป็นเรื่องเดียวกัน และเป็นช้อยเดียวที่มาจากการขาด vitamin C โดยตรง <b>Septic arthritis</b> ที่เว็บเติมต้องแยกเสมอในเด็กจริงที่มีไข้',
mnemonic='<b>"ขาด C → Collagen เปราะ → เลือดเซาะใต้ periosteum → ปวดจนกางขา"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Vitamin C deficiency); AAP Pediatric Nutrition 8th ed.',
variants=[
'เด็ก autism 5 ปีกินแต่ขนมปัง เหงือกบวมเลือดออก ปวดขาจนไม่ยอมเดิน → <b>scurvy ให้ vitamin C</b>',
'เด็ก 14 เดือนกินนมแม่เป็นหลัก ขาโก่ง ALP สูง metaphysis เป็นถ้วย → <b>rickets</b>',
'ทารก 4 เดือนตัวอ่อน นอนกางขา ไม่ปวด ไม่มี DTR ลิ้นพลิ้ว → <b>SMA</b>',
'X-ray เห็น epiphysis เป็นวงขาวรอบกลางจาง ในเด็กปวดขา → <b>Wimberger ring ของ scurvy</b>'])
P[K('6')]=dict(
interp='ทารกหญิง 3 เดือน<b>หน้ากลม อ้วน ลายม่วง ไม่ได้รับ steroid</b> = endogenous Cushing syndrome ในทารก ซึ่งมักมาจาก<b>เนื้องอกต่อมหมวกไต</b> — ถามสิ่งที่พบร่วมได้',
why='Cushing ก่อน 7 ปีส่วนใหญ่เป็น <b>ACTH-independent จาก adrenocortical tumor</b> (รองลงมาคือ McCune–Albright ในทารก) เนื้องอกนี้มักสร้าง <b>cortisol พร้อม androgen (DHEA-S)</b> จึงมี<b>ขนหัวหน่าว สิว clitoris โต</b>ได้ตั้งแต่ทารก ส่วน cortisol เกินกด GH, IGF-1 และการสร้างกระดูก ทำให้<b>น้ำหนักขึ้นแต่ส่วนสูงชะลอ</b> ซึ่งเป็นจุดแยกจากอ้วนธรรมดาที่มักสูงด้วย · ไฟล์ไม่มีคีย์ จดช้อยไว้ว่า <b>"Pubic hair tanner II"</b> กับ "Breast tanner IV"',
wrong=dict(
A='เต้านม Tanner 4 ต้องได้ <b>estrogen สูงเป็นเวลานาน</b> แต่เนื้องอกหมวกไตเด่น androgen — จะถูกถ้าเป็นเด็กหญิงมี <b>estrogen-secreting ovarian tumor</b> เต้านมโตเร็วและมีเลือดออกทางช่องคลอด',
C='Cortisol เกินทำให้<b>ส่วนสูงชะลอ</b> ไม่ใช่เพิ่ม — จะถูกถ้าเป็นเด็ก<b>อ้วนจากกินมากเกิน</b> หรือ simple virilizing CAH ที่ตัวสูงเร็วและอายุกระดูกล้ำ',
D='Cushing ทำให้<b>ร้องกวน กล้ามเนื้ออ่อนแรง</b>ได้ แต่พัฒนาการช้าไม่ใช่ลักษณะเด่น — จะถูกถ้าเป็นทารกหน้ากลม ลิ้นโต ท้องผูก <b>FT4 ต่ำ</b> จาก congenital hypothyroidism',
E='Bitemporal hemianopia มาจาก <b>ก้อนใหญ่กด chiasm</b> ขณะที่ Cushing disease ในเด็กโตมักเป็น microadenoma — จะถูกถ้าเป็นเด็ก 10 ปีปวดหัว เตี้ย ปัสสาวะมาก จาก <b>craniopharyngioma</b>'),
trap='เห็นน้ำหนัก P97 แล้วคิดว่า<b>เด็กอ้วนสูงเร็ว</b>จึงเลือก C — ในเด็ก <b>อ้วน + เตี้ยหรือหยุดสูง</b> คือสัญญาณของโรคต่อมไร้ท่อ และในทารกให้มองหาสัญญาณ androgen ที่บอกว่ามาจากหมวกไต',
summary=[
'Cushing ในเด็ก: <b>น้ำหนักขึ้น + ส่วนสูงชะลอ</b> เป็นคู่อาการที่ไวที่สุด',
'สาเหตุตามอายุ: <b>&lt;7 ปี adrenal tumor · &gt;7 ปี pituitary adenoma</b>; โดยรวมบ่อยสุดคือได้ steroid',
'คัดกรอง: <b>24-h urine free cortisol, late-night salivary cortisol, dexamethasone suppression 1 mg</b>',
'แยกตำแหน่ง: <b>ACTH ต่ำ → CT/MRI adrenal</b>; ACTH ปกติหรือสูง → MRI pituitary',
'Adrenocortical carcinoma ในเด็กเล็ก: คิดถึง <b>Li–Fraumeni (TP53)</b> และ Beckwith–Wiedemann',
'McCune–Albright: <b>café-au-lait ขอบหยัก + fibrous dysplasia + precocious puberty</b>',
'หลังตัดก้อนต้องให้ <b>hydrocortisone ทดแทน</b> เพราะต่อมอีกข้างและ HPA axis ถูกกด'],
opinion='ไฟล์ไม่มีคีย์ ตอบ B <b>ความมั่นใจปานกลางถึงสูง</b> — adrenal tumor สร้าง androgen ร่วมได้ และช้อยอื่นขัดกับ cortisol เกิน คีย์ของโจทย์คล้ายกันใน MDCU71 RoC เลือก <b>Breast SMR 4</b> แต่ชุดนั้นช้อยขนหัวหน่าวเป็น stage 1 จึงไม่ขัดกัน',
mnemonic='<b>"ทารก Cushing = ก้อนหมวกไต = cortisol + androgen (ขนมา เต้าไม่มา สูงไม่ขึ้น)"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Cushing syndrome; Adrenocortical tumors); Endocrine Society Guideline: Diagnosis of Cushing Syndrome (2008)',
variants=[
'เด็ก 11 ปีอ้วนขึ้น หยุดสูง ลายม่วง ACTH สูงเล็กน้อย → <b>MRI pituitary</b>',
'เด็ก 2 ปีมีขนหัวหน่าว หน้ากลม DHEA-S สูงมาก → <b>CT หรือ MRI adrenal หา adrenocortical tumor</b>',
'ทารกใช้ครีม clobetasol ที่ก้นนาน 3 เดือน หน้ากลม → <b>exogenous Cushing ลดยาช้า ๆ</b>',
'เด็กอ้วน P97 ส่วนสูง P95 ไม่มีลายม่วง → <b>simple obesity</b> ไม่ต้องตรวจ cortisol'])
P[K('7')]=dict(
interp='ทารก 1 ปี<b>ก้อนเลือดใหญ่หลังล้มเบา ๆ</b> เกล็ดเลือด bleeding time และ PT ปกติ แต่ <b>aPTT ยาวเดี่ยว 83 วินาที</b> = ปัญหาของ intrinsic pathway — ถามการตรวจขั้นถัดไป',
why='aPTT ยาวเดี่ยวเกิดได้ 2 แบบ คือ<b>ขาด factor VIII, IX, XI</b> หรือมี<b>ตัวยับยั้ง</b> <b>Mixing study</b> ผสมพลาสมาผู้ป่วยกับพลาสมาปกติ 1:1 ถ้า aPTT <b>กลับมาปกติ = ขาด factor</b> ถ้าไม่กลับหรือยาวขึ้นหลังบ่ม 1–2 ชั่วโมง = inhibitor แล้วจึงส่ง <b>factor VIII และ IX assay</b> เด็กชายที่เริ่มหัดเดินแล้วมี deep hematoma ส่วนใหญ่เป็น <b>hemophilia A</b> และก้อนที่ศีรษะต้องระวังเลือดออกในสมอง · ไฟล์ไม่มีคีย์ ช้อยเดิมจดว่า <b>"Mixing study"</b> และไม่มี factor VIII ให้เลือก',
wrong=dict(
B='Factor V อยู่ใน <b>common pathway</b> ถ้าขาด PT และ aPTT ต้องยาวทั้งคู่ — จะถูกถ้าเป็นเด็กเลือดออกผิดปกติที่ <b>PT 25 และ aPTT 80</b> โดยตับและ vitamin K ปกติ',
C='D-dimer บอกการสลาย fibrin ใช้ใน <b>DIC</b> ซึ่งเกล็ดเลือดต่ำและ PT ยาวด้วย — จะถูกถ้าเป็นเด็ก sepsis <b>เลือดซึมทุกจุดเจาะ plt 40,000</b> fibrinogen ต่ำ',
D='Platelet aggregation ใช้หาความผิดปกติของ<b>การทำงานเกล็ดเลือด</b> ซึ่ง bleeding time จะยาว — จะถูกถ้าเป็นเด็กเลือดกำเดาบ่อย <b>plt ปกติ bleeding time 15 นาที</b> aPTT ปกติ',
E='vWD รุนแรงทำให้ aPTT ยาวจาก factor VIII ต่ำได้ แต่ <b>bleeding time ต้องยาว</b> และเลือดออกที่เยื่อบุ — จะถูกถ้าเป็นเด็กหญิง<b>เลือดกำเดาบ่อย แม่ประจำเดือนมาก</b> bleeding time ยาว'),
trap='เห็นช้อย <b>factor assay</b> แล้วรีบเลือกโดยไม่ดูว่าเป็น factor ไหน — <b>V อยู่ common pathway</b> และเห็นเลขสุดท้ายที่พิมพ์ว่า PTT อาจงงว่าขัดกัน ให้ดูค่าควบคุม 11–12 ซึ่งเป็นของ PT',
summary=[
'aPTT ยาวเดี่ยว: <b>VIII, IX, XI, XII, heparin, lupus anticoagulant</b>; XII ไม่ทำให้เลือดออก',
'PT ยาวเดี่ยว: <b>factor VII หรือขาด vitamin K ระยะแรก</b>; ยาวทั้งคู่: X, V, II, fibrinogen, DIC, ตับ',
'Mixing: <b>แก้ได้ = ขาด factor · แก้ไม่ได้ = inhibitor</b> (FVIII inhibitor ต้องบ่ม 37 °C)',
'Hemophilia: <b>&lt;1% รุนแรง · 1–5% ปานกลาง · 6–40% เล็กน้อย</b> X-linked recessive มารดาอาจเป็นพาหะ',
'Factor VIII 1 IU/kg เพิ่มระดับ <b>2%</b>; factor IX 1 IU/kg เพิ่มราว <b>1%</b>',
'บาดเจ็บศีรษะใน hemophilia: <b>ให้ factor ถึง 100% ก่อน แล้วค่อย CT</b>',
'เลี่ยง <b>ฉีดเข้ากล้าม, aspirin, NSAID</b>; ป้องกันด้วย factor หรือ emicizumab ในชนิดรุนแรง'],
opinion='ไฟล์ไม่มีคีย์ ตอบ A <b>ความมั่นใจสูง</b> — เป็นขั้นมาตรฐานของ aPTT ยาวเดี่ยวและไม่มี factor VIII/IX ในช้อย จุดที่เว็บแก้คือ <b>"PTT 12" เป็น PT 12</b> ถ้าไม่แก้โจทย์จะขัดกันเอง',
mnemonic='<b>"aPTT ยาวเดี่ยว → Mix ก่อน → แก้ได้ = ขาด (8, 9, 11)"</b>',
guide='WFH Guidelines for the Management of Hemophilia 3rd ed. (2020); Nelson Textbook of Pediatrics 22nd ed. (Hemophilia)',
variants=[
'เด็กชาย hemophilia A ศีรษะกระแทก อาเจียน → <b>factor VIII 50 IU/kg ทันที แล้ว CT</b>',
'Mixing ทันทีปกติ แต่บ่ม 2 ชม. แล้ว aPTT ยาวกลับ → <b>factor VIII inhibitor</b>',
'ทารกคลอดบ้านอายุ 5 สัปดาห์กินนมแม่ PT และ aPTT ยาว เลือดออกในสมอง → <b>late VKDB</b>',
'เด็กก่อนผ่าทอนซิล aPTT ยาว ไม่เคยเลือดออก mixing แก้ไม่ได้ → <b>lupus anticoagulant</b>'])
P[K('8')]=dict(
interp='เด็ก nephrotic syndrome <b>กลับมาบวมพร้อมหวัด</b> และเคยกลับเป็นซ้ำ 3 ครั้งใน 6 เดือน = <b>frequently relapsing NS ที่กำลัง relapse</b> — ถามการรักษาครั้งนี้',
why='ไวรัสทางเดินหายใจเป็น<b>ตัวกระตุ้น relapse ที่พบบ่อยที่สุด</b> ไม่ว่ากลับเป็นซ้ำบ่อยแค่ไหน การรักษา relapse ยังเป็น <b>prednisolone 60 mg/m²/วัน (2 mg/kg สูงสุด 60 mg) จน protein ลบ 3 วันติด</b> แล้ว 40 mg/m² วันเว้นวันอย่างน้อย 4 สัปดาห์ เมื่อโรคสงบแล้วจึงเพิ่ม<b>ยาลด steroid แบบกิน</b> เช่น levamisole, MMF, cyclophosphamide หรือ CNI เพราะรายนี้เข้าเกณฑ์ frequent relapse · ไฟล์ไม่มีคีย์ ช้อยเดิมจดว่า <b>"Continue high dose corticosteroid"</b> ส่วนอีกสองข้อเป็นยา IV',
wrong=dict(
A='Cyclosporin เป็นยาลด steroid ที่ใช้<b>ทางปากหลังโรคสงบ</b> รูป IV ไม่ใช่มาตรฐาน — จะถูกถ้าเป็นเด็ก<b>ดื้อ steroid (SRNS)</b> ซึ่ง CNI เป็นยาหลัก และกินไม่ได้ชั่วคราว',
B='Cyclophosphamide ใน FRNS ใช้<b>กิน 2 mg/kg/วัน 8–12 สัปดาห์ เริ่มเมื่อ remission</b> และไม่ควรให้ขณะติดเชื้อมีไข้ — จะถูกถ้าเป็นวัยรุ่น <b>lupus nephritis class IV</b> ที่ต้องให้ยาเหนี่ยวนำ',
D='Albumin ช่วยแค่อาการบวมหรือขาดน้ำในหลอดเลือด <b>ไม่หยุดโปรตีนรั่ว</b> และเสี่ยงปอดบวมน้ำ — จะถูกถ้าเป็นเด็ก nephrotic ที่ <b>albumin 1.2 มือเท้าเย็น ปัสสาวะน้อย</b> จาก hypovolemia',
E='รอดูได้ไม่กี่วันเมื่อ protein เพิ่มแต่<b>ยังไม่บวม</b> เพราะบางรายหายเอง — จะถูกถ้าเป็นเด็ก NS เป็นหวัด <b>protein 2+ มา 1 วัน ไม่บวม</b> กินได้ดี'),
trap='เห็น<b>กลับเป็นซ้ำบ่อย</b>แล้วเลือกยากดภูมิที่แรงกว่าทันที — แยก 2 เป้าหมาย: <b>ทำให้สงบ = steroid</b> และ<b>ป้องกันกลับ = ยาลด steroid ที่เริ่มหลังสงบ</b> อีกทั้งช้อยยาทั้งสองเป็น IV',
summary=[
'Relapse = <b>protein ≥3+ (UPCR ≥2) 3 วันติด</b> หลังเคยสงบ; remission = trace หรือลบ 3 วัน',
'FRNS: <b>≥2 ครั้งใน 6 เดือนแรก หรือ ≥3 ครั้งใน 12 เดือน</b> (KDIGO 2025, IPNA 2022)',
'SDNS: relapse 2 ครั้งติดกัน<b>ระหว่างลดยาหรือภายใน 14 วัน</b>หลังหยุด steroid',
'ยาลด steroid: <b>levamisole, MMF, cyclophosphamide, CNI, rituximab</b> เลือกตามพิษและอายุ',
'Cyclophosphamide: ระวัง <b>กดไขกระดูก hemorrhagic cystitis และเป็นหมัน</b> สะสม ≤168 mg/kg',
'ติดหวัดขณะได้ steroid วันเว้นวัน: หลักฐานใหม่<b>ไม่สนับสนุนการเพิ่มยาทุกวันเป็นประจำ</b> ในทุกราย',
'บวม + ไข้ ต้องหา <b>SBP, cellulitis, pneumonia</b> และตรวจท้องทุกครั้งที่มา'],
opinion='ไฟล์ไม่มีคีย์ ตอบ C <b>ความมั่นใจปานกลางถึงสูง</b> — เป็นการรักษา relapse มาตรฐานและยาอีกสองตัวเขียนเป็น IV คำว่า <b>"Continue"</b> ชวนคิดว่าเด็กได้ steroid อยู่แล้ว ถ้ากินเต็มขนาดครบ 4–6 สัปดาห์แล้วไม่สงบ คำตอบจะเปลี่ยนเป็น CNI',
mnemonic='<b>"Relapse = Steroid ก่อน · สงบแล้วค่อย Sparing"</b>',
guide='KDIGO Guideline for Nephrotic Syndrome in Children (2025); IPNA SSNS Recommendations (2022); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก FRNS สงบแล้ว หน้ากลม ตัวเตี้ยลงจาก steroid → <b>เริ่มยาลด steroid เช่น levamisole หรือ MMF</b>',
'เด็กได้ prednisolone เต็มขนาด 6 สัปดาห์ protein ยัง 4+ → <b>SRNS เริ่ม CNI + RAAS inhibitor</b>',
'เด็กกิน cyclophosphamide ปัสสาวะแดง ปวดเบ่ง → <b>hemorrhagic cystitis</b> ให้น้ำมากและหยุดยา',
'เด็ก NS ได้ prednisolone 2 mg/kg สัมผัสอีสุกอีใส ไม่มีภูมิ → <b>VZIG หรือ IVIG</b>'])
save(P,'data_ped','zq73B1_01')
