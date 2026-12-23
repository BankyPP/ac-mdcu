from _save import save,mkap
K=lambda n:'MDCU73|RoA|'+n
P={}
P[K('6')]=dict(
interp='เด็ก 3 ปี<b>บวมกดบุ๋ม หนังตาบวม protein ในปัสสาวะ</b> ไม่มีเลือดปนหรือความดันสูง = nephrotic syndrome วัยนี้น่าจะเป็น <b>minimal change disease</b> — ถามกลไกของโรค',
why='เด็ก 1–10 ปีที่เป็น nephrotic syndrome ราว <b>80–90% เป็น MCD</b> แนวคิดหลักคือ <b>T cell ทำงานผิดปกติ</b>หลั่งสารที่ทำให้ podocyte เสียประจุลบและ slit diaphragm เท้าของ podocyte จึงแบนรวมกัน albumin รั่ว ความเข้าใจใหม่เพิ่ม<b>บทบาทของ B cell และ anti-nephrin antibody</b> ซึ่งอธิบายว่าทำไม rituximab ได้ผล ทั้งสองทางตอบสนองต่อ steroid และ <b>ไม่มี immune complex ให้เห็นใน IF</b> · ไฟล์ไม่มีคีย์ ช้อยเดิมจดว่า <b>"Dysfunctional T cell"</b>',
wrong=dict(
A='Nephrin (NPHS1) กลายพันธุ์ทำให้ <b>congenital nephrotic syndrome (Finnish type)</b> เริ่มภายใน 3 เดือนแรก และดื้อ steroid — จะถูกถ้าเป็นทารก<b>อายุ 3 สัปดาห์บวมทั้งตัว รกใหญ่</b> คลอดก่อนกำหนด',
C='Immune complex ที่ mesangium คือ <b>IgA nephropathy หรือ IgA vasculitis</b> ซึ่งเด่นที่ hematuria — จะถูกถ้าเป็นเด็ก 10 ปี<b>ปัสสาวะเป็นเลือด 1–2 วันหลังเป็นหวัด</b> และเป็นซ้ำหลายครั้ง',
D='Immune complex ที่ GBM คือ <b>PSGN (subepithelial hump), membranous หรือ lupus nephritis</b> — จะถูกถ้าเป็นเด็ก 7 ปีบวม <b>ปัสสาวะสีน้ำล้างเนื้อ BP สูง C3 ต่ำ</b> 2 สัปดาห์หลังเจ็บคอ',
E='Anti-GBM ทำให้ <b>RPGN ร่วมกับเลือดออกในปอด</b> พบน้อยมากในเด็กเล็ก — จะถูกถ้าเป็นวัยรุ่นชาย<b>ไอเป็นเลือด ไตวายเร็ว</b> IF เห็น IgG เรียงเป็นเส้นตามผนัง GBM'),
trap='เห็นคำว่า <b>nephrin</b> แล้วเลือก A เพราะรู้ว่าเป็นโปรตีนของ slit diaphragm — ใน MCD ยีนปกติ ปัญหามาจาก<b>ภูมิคุ้มกัน</b> ส่วน immune complex ต้องมี <b>hematuria หรือ C3 ต่ำ</b> ชวนคิด',
summary=[
'Nephrotic ในเด็ก: <b>UPCR ≥2 mg/mg (หรือ protein ≥3+) + albumin &lt;3 g/dL</b> ± บวม ไขมันสูง',
'MCD: <b>LM ปกติ IF ลบ EM เห็น foot process effacement</b> ไม่ต้องเจาะไตถ้าแบบฉบับ',
'รักษา: <b>prednisolone 60 mg/m²/วัน (2 mg/kg) 4–6 สัปดาห์</b> แล้ว 40 mg/m² วันเว้นวัน 4–6 สัปดาห์',
'เจาะไตเมื่อ <b>อายุ &lt;1 หรือ &gt;12 ปี, gross hematuria, BP สูง, C3 ต่ำ, ไตวาย, ดื้อ steroid</b>',
'ดื้อ steroid = protein ไม่หายหลังยาครบ 4 สัปดาห์ → <b>ตรวจยีน เจาะไต เริ่ม calcineurin inhibitor</b>',
'ภาวะแทรกซ้อน: <b>SBP จาก S. pneumoniae, thrombosis, AKI, hypovolemia</b>',
'Vaccine: ให้ <b>pneumococcal และ influenza</b>; งด live vaccine ช่วงได้ steroid ขนาดสูง'],
opinion='ไฟล์ไม่มีคีย์ ตอบ B <b>ความมั่นใจสูง</b> — อายุ 3 ปีไม่มี hematuria ชี้ MCD และช้อยอื่นเป็นกลไกของโรคอื่นชัดเจน ข้อสังเกตคือ <b>anti-nephrin antibody</b> เป็นหลักฐานใหม่ที่เพิ่มบทบาท B cell แต่ไม่ใช่ช้อย A ซึ่งเป็นยีนกลายพันธุ์',
mnemonic='<b>"MCD = T cell เพี้ยน · Finnish = ยีน nephrin · PSGN = immune complex"</b>',
guide='KDIGO Guideline for Nephrotic Syndrome in Children (2025); IPNA SSNS Recommendations (2022); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก nephrotic ที่ยังบวม มีไข้ ปวดท้อง กดเจ็บทั่วท้อง → <b>spontaneous bacterial peritonitis</b>',
'เด็ก nephrotic ปัสสาวะเป็นเลือด ปวดเอว ไตโตข้างเดียว → <b>renal vein thrombosis</b>',
'เด็กได้ prednisolone ครบ 4 สัปดาห์ แต่ protein ยัง 3+ → <b>steroid-resistant ตรวจยีนและเจาะไต</b>',
'เด็ก 7 ปีบวม ปัสสาวะสีโคลา C3 ต่ำ ASO สูง → <b>PSGN</b>'])
P[K('7')]=dict(
interp='ทารกไข้แล้วชักทั้งตัว <b>แต่หลังชักตื่นดี ร่าเริง</b> มีเพียงกระหม่อมตึง = febrile seizure ที่เข้ากับช่วงไข้ของ <b>roseola infantum</b> มากกว่า meningitis — ถามเชื้อ',
why='HHV-6B ติดเด็กเกือบทุกคนช่วง <b>6–24 เดือน</b> เมื่อภูมิจากแม่หมด ทำให้<b>ไข้สูง 39–40 °C นาน 3–5 วันแต่เด็กยังดูดี</b> เชื้อเข้าระบบประสาทได้และไข้ขึ้นเร็ว จึงเป็นสาเหตุสำคัญของ<b>ชักจากไข้ครั้งแรก</b> และทำให้<b>กระหม่อมหน้าโป่งได้โดยไม่มี meningitis</b> พอไข้ลงจึงมีผื่น maculopapular ขึ้นที่ลำตัว รักษาตามอาการ อย่างไรก็ดี ทารกที่กระหม่อมตึงต้อง<b>ตัด meningitis ด้วย LP</b>ก่อนเสมอ · ไฟล์ไม่มีคีย์ โจทย์เน้นว่า <b>"PE alert active"</b> และ "ที่เหลือปกติ"',
wrong=dict(
A='HSV encephalitis ทำให้<b>ซึมลง ชักเฉพาะที่</b> และพฤติกรรมเปลี่ยน ไม่ใช่เด็กที่ตื่นดี — จะถูกถ้าเป็นเด็ก 2 ปีไข้ <b>ซึมมาก ชักกระตุกซีกขวา</b> MRI ผิดปกติที่ temporal lobe',
C='S. pneumoniae เป็นสาเหตุหลักของ bacterial meningitis ในทารก แต่ต้อง<b>ซึม ร้องกวน ไม่ดูดนม</b> — จะถูกถ้าเป็นทารก 8 เดือน<b>ไข้ ซึม กระหม่อมโป่ง</b> CSF พบ gram-positive diplococci',
D='Hib meningitis ลดลงมากหลังมีวัคซีน และ<b>เด็กจะดูป่วยหนัก</b> — จะถูกถ้าเป็นทารก 9 เดือน<b>ไม่เคยได้วัคซีน</b> ไข้ ซึม ชัก CSF พบ gram-negative coccobacilli',
E='Meningococcus ทำให้<b>ทรุดเร็วในไม่กี่ชั่วโมง มี petechiae หรือ purpura</b> และช็อก — จะถูกถ้าเป็นเด็กไข้ 12 ชั่วโมง ซึม <b>มีจุดเลือดออกลามเร็วที่ขา</b> มือเท้าเย็น'),
trap='เห็น <b>ไข้ + ชัก + กระหม่อมตึง</b> แล้วเลือกเชื้อ bacterial meningitis — คำตัดสินคือ<b>ตื่นดี ร่าเริง ตรวจอื่นปกติ</b> แต่ในชีวิตจริงอาการนี้ยังต้องเจาะ LP ไม่ใช่วินิจฉัย roseola แล้วให้กลับบ้าน',
summary=[
'Roseola: <b>ไข้สูง 3–5 วัน → ไข้ลง → ผื่นขึ้น</b> ที่ลำตัวก่อนแล้วลามไปคอและแขนขา หายใน 1–3 วัน',
'เชื้อ: <b>HHV-6B เป็นหลัก รองลงมา HHV-7</b>; พบ Nagayama spots ที่เพดานอ่อนได้',
'ภาวะแทรกซ้อนที่พบบ่อยสุดของ roseola คือ <b>febrile seizure ราว 10–15%</b>',
'ทำ LP ในเด็กชักจากไข้เมื่อ <b>มี meningeal sign, ซึม, กระหม่อมโป่ง</b> หรือชักแบบ complex ร่วมกับดูป่วย',
'พิจารณา LP ในเด็ก <b>6–12 เดือนที่วัคซีน Hib/pneumococcus ไม่ครบ</b> หรือได้ยาปฏิชีวนะมาก่อน',
'Simple febrile seizure: <b>ทั้งตัว &lt;15 นาที ครั้งเดียวใน 24 ชม. อายุ 6–60 เดือน</b>',
'กระหม่อมโป่งโดยไม่มี meningitis: <b>roseola, วิตามินเอเกิน, เลือดออก, hydrocephalus</b>'],
opinion='ไฟล์ไม่มีคีย์ ตอบ B <b>ความมั่นใจสูง</b> — MDCU73 RoB จดเรื่องเดียวกันแล้วลงคำตอบว่า <b>"HHV-6"</b> เช่นกัน ข้อควรระวังคือไฟล์ไม่ได้จดอายุ และในงานจริง<b>ต้องทำ LP</b> เพราะกระหม่อมตึง',
mnemonic='<b>"ไข้สูง ชัก แต่ร่าเริง → HHV-6 รอไข้ลงแล้วดูผื่น"</b>',
guide='AAP Red Book 2024–2027 (Human Herpesvirus 6 and 7); AAP Febrile Seizures Guideline (2011); Nelson Textbook of Pediatrics 22nd ed. (Roseola)',
variants=[
'ทารก 10 เดือนไข้ 4 วันแล้วลง วันนี้มีผื่นแดงที่ลำตัว ดูสบายดี → <b>roseola infantum</b>',
'ทารก 7 เดือนไข้ ชัก กระหม่อมโป่ง ซึม → <b>LP และเริ่ม ceftriaxone + vancomycin</b>',
'ทารก 2 สัปดาห์ชัก มีตุ่มน้ำที่หนังศีรษะ → <b>IV acyclovir</b>',
'เด็ก 14 เดือนชักจากไข้ครั้งแรก แม่ถามโอกาสชักซ้ำเมื่อมีไข้ → <b>ราว 30%</b> สูงขึ้นถ้าเริ่มก่อน 1 ปี'])
P[K('8')]=dict(
interp='เด็ก G6PD deficiency กำลัง<b>เม็ดเลือดแดงแตกเฉียบพลันจนซีด</b> — ถามผลตรวจที่<b>อาจออกมาปกติ</b>ทั้งที่เป็นโรคจริง คือผลลบลวงจากจังหวะเวลาที่เจาะ',
why='G6PD เป็น enzyme ที่สร้าง <b>NADPH ให้ glutathione</b> และลดลงตามอายุเม็ดเลือดแดง เมื่อเจอสารออกซิแดนท์ <b>เซลล์แก่ที่ enzyme ต่ำสุดแตกไปก่อน</b> เหลือเซลล์อายุน้อยและ <b>reticulocyte ที่มี G6PD สูง</b> ค่าที่วัดช่วงนี้จึงสูงกว่าความจริงจนอยู่ในเกณฑ์ปกติ ถ้าสงสัยให้<b>ตรวจซ้ำราว 2–3 เดือนหลังหาย</b> ส่วนตัวชี้การแตกของเม็ดเลือดแดงผิดปกติหมด คือ LDH และ indirect bilirubin สูง haptoglobin ต่ำ มี hemoglobinuria · ไฟล์ไม่มีคีย์ โจทย์จดว่า <b>"ตรวจเจออะไร normal ได้"</b>',
wrong=dict(
B='ช่วงแตกเฉียบพลันส่วนใหญ่เป็น intravascular จึงมี <b>hemoglobinuria: แถบ blood บวกแต่ไม่พบ RBC</b> — จะถูกถ้าเป็นเด็ก <b>hereditary spherocytosis</b> ซึ่งแตกที่ม้าม ปัสสาวะมักไม่มีฮีโมโกลบิน',
C='LDH อยู่ในเม็ดเลือดแดงมาก จึง<b>สูงชัดเมื่อเซลล์แตก</b> — จะถูกถ้าเป็นเด็กซีดจาก<b>ขาดธาตุเหล็ก</b>เพราะกินนมวัวมาก ซึ่งเม็ดเลือดแดงสร้างน้อย ไม่ได้แตก',
D='Reticulocyte <b>เพิ่มใน 3–5 วัน</b>หลังเริ่มแตก วันแรกอาจยังไม่ขึ้น แต่เป็นเรื่องเวลา ไม่ใช่จุดเด่นที่ใช้สอบ — จะถูกถ้าเป็นเด็ก G6PD ที่<b>ตรวจภายใน 24 ชั่วโมงแรก</b>หลังกินถั่วปากอ้า',
E='Haptoglobin จับฮีโมโกลบินอิสระแล้วถูกกำจัด จึง<b>ต่ำมากหรือวัดไม่ได้</b> — จะถูกถ้าเป็นเด็กซีดจาก<b>ไขกระดูกฝ่อ</b> ซึ่งไม่มีเม็ดเลือดแดงแตก haptoglobin จึงปกติ'),
trap='คิดว่าโรคขาด G6PD <b>ค่า enzyme ต้องต่ำเสมอ</b>จึงตัดข้อ A ทิ้ง — ให้จำว่าการตรวจ<b>ตอนกำลังแตกหรือหลังให้เลือด</b>ทำให้ปกติลวง ผลปกติช่วงนี้จึงตัดโรคไม่ได้',
summary=[
'G6PD activity ช่วงแตกเฉียบพลันหรือหลังให้เลือด <b>ปกติลวงได้ ให้ตรวจซ้ำใน 2–3 เดือน</b>',
'ถ่ายทอดแบบ <b>X-linked</b>: ชายมีอาการเด่น หญิงพาหะมีอาการได้จาก lyonization',
'สเมียร์: <b>bite cell, blister cell, polychromasia</b>; Heinz body ต้องย้อม supravital',
'ตัวกระตุ้น: <b>ติดเชื้อ (พบบ่อยสุด), ถั่วปากอ้า, primaquine, dapsone, rasburicase, ลูกเหม็น</b>',
'Lab ของการแตก: <b>LDH ↑ indirect bilirubin ↑ haptoglobin ↓ hemoglobinuria DAT ลบ</b>',
'รักษา: หยุดตัวกระตุ้น ให้น้ำ <b>ให้เลือดเมื่อซีดรุนแรงหรือมีอาการ</b> ไม่ใช้ steroid',
'ทารก: เสี่ยง<b>ตัวเหลืองรุนแรงและ kernicterus</b> ต้องใช้เกณฑ์ส่องไฟที่ต่ำลงตาม AAP 2022'],
opinion='ไฟล์ไม่มีคีย์ ตอบ A <b>ความมั่นใจสูง</b> — ตรงกับคีย์ของโจทย์เดียวกันใน MDCU77 RoD ที่ตอบ <b>"Normal G6PD activity"</b> มีเพียง D ที่ปกติได้ในวันแรก แต่ไม่ใช่ลักษณะเฉพาะของโรคนี้',
mnemonic='<b>"ตัวแก่แตก ตัวอ่อนเหลือ → G6PD ปกติลวง"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (G6PD deficiency); WHO Guide to G6PD Deficiency Rapid Diagnostic Testing (2018)',
variants=[
'เด็กชายซีดเฉียบพลันหลังกินถั่วปากอ้า แต่ G6PD ปกติ ขั้นต่อไป → <b>ตรวจซ้ำใน 2–3 เดือน</b>',
'ปัสสาวะสีโคลา แถบ blood 3+ แต่ RBC 0–1 → <b>hemoglobinuria</b> (แยก myoglobinuria ด้วย CK)',
'เด็กซีดเหลือง สเมียร์พบ spherocyte มาก DAT บวก → <b>autoimmune hemolytic anemia</b>',
'เด็กขาด G6PD ต้องได้ยาป้องกัน PCP ควรเลี่ยงยาใดมากที่สุด → <b>dapsone</b>'])
P[K('9')]=dict(
interp='เด็ก 2 ปี<b>อาเจียนบ่อยและรุนแรง ถ่ายเหลว 1 วัน</b> ปากแห้งแต่ตาไม่โหล = gastroenteritis ขาดน้ำเล็กน้อย — ถามยาที่ช่วยให้<b>กิน ORS ได้</b>',
why='การรักษาหลักคือ <b>ORS</b> แต่อาเจียนถี่ทำให้กินไม่สำเร็จ <b>Ondansetron</b> ปิดกั้น <b>5-HT3</b> ที่ vagal afferent ในลำไส้และ chemoreceptor trigger zone ให้กิน<b>ครั้งเดียว</b> ขนาดตามน้ำหนัก (8–15 kg ใช้ 2 mg เด็ก 13 kg จึงได้ 2 mg) ลดอาเจียน ลดการให้น้ำเกลือและการนอนโรงพยาบาล แล้วเริ่ม ORS ทีละน้อยใน 15–30 นาที ระวัง <b>QT ยาว</b>และถ่ายเพิ่มชั่วคราว · ไฟล์ไม่มีคีย์ โจทย์เน้นว่า <b>"severe and frequent vomiting"</b>',
wrong=dict(
B='Metoclopramide ปิดกั้น D2 ผ่านเข้าสมองได้ ทำให้เกิด <b>dystonia ในเด็กเล็ก</b> และหลักฐานใน gastroenteritis อ่อน — จะถูกถ้าเป็นวัยรุ่นอาเจียนจาก<b>เคมีบำบัด</b>ที่ ondansetron กับ steroid คุมไม่อยู่',
C='Domperidone เป็น D2 blocker นอกสมอง แต่ RCT ใน gastroenteritis เด็ก<b>ไม่ดีกว่ายาหลอก</b>และเสี่ยง QT ยาว — <b>ไม่มีสถานการณ์ใดที่ใช้ก่อน ondansetron</b> ในเด็กท้องเสียเฉียบพลัน เพราะประโยชน์ไม่ชัด',
D='Lactose-free formula มีประโยชน์เมื่อ<b>เยื่อบุเสียจนขาด lactase</b> ไม่ใช่วันแรกของโรค — จะถูกถ้าเป็นทารกท้องเสียมา 16 วัน <b>ถ่ายเป็นฟองกลิ่นเปรี้ยว ก้นแดง</b> reducing substance บวก',
E='Zinc 10–14 วันช่วย<b>ลดระยะเวลาและการเป็นซ้ำ</b> แต่ไม่หยุดอาเจียน — จะถูกถ้าเป็นเด็ก 2 ปีถ่ายเหลว 3 วัน <b>ไม่อาเจียน กิน ORS ได้ดี</b> และอยู่ในพื้นที่ที่ขาดสังกะสี'),
trap='เลือก <b>zinc</b> เพราะ WHO ให้ในเด็กท้องเสีย — ให้ดูว่าโจทย์เน้นปัญหาอะไร <b>อาเจียนรุนแรงทำให้กินอะไรไม่ได้รวมทั้ง zinc</b> จึงต้องแก้อาเจียนก่อน ส่วนก้นแดงหรือท้องเสียนานจึงชี้ zinc หรือ lactose-free',
summary=[
'Ondansetron กินครั้งเดียวตามน้ำหนัก: <b>8–15 kg 2 mg · 15–30 kg 4 mg · &gt;30 kg 6–8 mg</b>',
'ข้อบ่งชี้: อายุ ≥6 เดือน <b>อาเจียนเด่น ขาดน้ำน้อยถึงปานกลาง</b> กิน ORS ไม่สำเร็จ',
'ระวังใน <b>long QT, K หรือ Mg ต่ำ</b>; ห้ามใช้เมื่อสงสัยลำไส้อุดตัน เช่น อาเจียนเป็นน้ำดี',
'ORS ใน some dehydration <b>75 mL/kg ใน 4 ชม.</b> โดยป้อนทีละ 5 mL ทุก 1–2 นาทีถ้าอาเจียน',
'กลับมา<b>กินนมและอาหารปกติโดยเร็ว</b> ไม่เจือจางนมและไม่ต้องงดนมวัวตั้งแต่วันแรก',
'Zinc: WHO 2024 ใช้ <b>5 mg/วัน นาน 10–14 วัน</b> (เดิม 20 mg) ให้ร่วมกับ ORS ในเด็กท้องเสีย',
'ให้น้ำทางหลอดเลือดเมื่อ <b>ช็อก ซึม อาเจียนจน ORS ล้มเหลว</b> หรือลำไส้หยุดทำงาน (ileus)'],
opinion='ไฟล์ไม่มีคีย์ ตอบ A <b>ความมั่นใจปานกลางถึงสูง</b> — ตรงกับ MDCU74 RoB ที่เป็นโจทย์เดียวกัน ที่นั่นมี <b>perianal redness</b> ซึ่งดึงไปทาง zinc แต่ฉบับนี้ไม่มี จึงเลือก ondansetron ได้ชัดขึ้น',
mnemonic='<b>"อ้วกเด่น → ondansetron 1 dose แล้ว ORS ทีละช้อน"</b>',
guide='Canadian Paediatric Society: Oral ondansetron for acute gastroenteritis; ESPGHAN/ESPID Acute Gastroenteritis Guideline (2014); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก 2 ปีท้องเสีย ซึม ตาโหลมาก capillary refill 5 วินาที → <b>IV isotonic crystalloid bolus</b>',
'ทารกท้องเสียนาน 3 สัปดาห์ อุจจาระเป็นฟองกลิ่นเปรี้ยว ก้นแดง → <b>ลองนม lactose-free</b>',
'เด็กได้ metoclopramide แล้วมีคอบิด ตาเหลือก → <b>diphenhydramine หรือ benztropine</b>',
'เด็กท้องเสียมีผื่นรอบปากและก้น ผมร่วง → <b>zinc deficiency</b>'])
P[K('10')]=dict(
interp='เด็กมี<b>ตุ่มและปื้นแดงส้ม สะเก็ดหนา</b> ที่<b>สะดือ</b>และลำตัว — ถามการวินิจฉัยจาก<b>ความหนาของสะเก็ดและตำแหน่ง</b>ที่ผื่นขึ้น โดยไม่มีรูปในไฟล์',
why='Psoriasis เกิดจาก <b>IL-23/Th17</b> เร่งให้ keratinocyte แบ่งตัวเร็วจนสะสมเป็น<b>ปื้นนูนขอบคม สะเก็ดหนาสีเงิน</b> ขูดแล้วเห็นจุดเลือดออก (<b>Auspitz sign</b>) ตำแหน่งที่ช่วยชี้คือ <b>หนังศีรษะ หลังหู สะดือ ร่องก้น ข้อศอก เข่า</b> และเล็บ เด็กมักมีปื้นบางและเล็กกว่าผู้ใหญ่ ชนิด guttate ขึ้นที่ลำตัวหลัง GAS pharyngitis <b>สะเก็ดหนาทั้งปื้นร่วมกับรอยโรคที่สะดือ</b>จึงเข้ากับ psoriasis มากที่สุด · ไฟล์ไม่มีคีย์ จดลักษณะว่า <b>"thick scale at umbilical, trunk"</b>',
wrong=dict(
B='Pityriasis rosea มี <b>herald patch</b> นำ ตามด้วยผื่นรูปไข่เรียงตามแนวผิวหนัง <b>สะเก็ดบางเป็นวงด้านใน</b> — จะถูกถ้าเป็นวัยรุ่นมีผื่นใหญ่ 1 วงนำมา 1 สัปดาห์ แล้วลามเป็น<b>รูปต้นคริสต์มาสที่หลัง</b>',
C='Tinea corporis เป็น<b>วงขอบนูนแดงมีสะเก็ดที่ขอบ ตรงกลางจาง</b> มักมีไม่กี่วงและไม่สมมาตร — จะถูกถ้าเป็นเด็กเล่นกับลูกแมว มีผื่นวงแหวนคันที่แขน <b>KOH พบ hyphae</b>',
D='Atopic dermatitis <b>คันมาก ขอบไม่ชัด</b> อยู่ที่ข้อพับในเด็กโต และสะเก็ดบาง — จะถูกถ้าเป็นเด็ก 5 ปี<b>คันจนนอนไม่หลับ</b> ผื่นหนาที่ข้อพับแขนขา มีประวัติหอบหืดในครอบครัว',
E='Seborrheic dermatitis มี<b>สะเก็ดเหลืองมัน</b> ในทารกอายุไม่กี่เดือน — จะถูกถ้าเป็นทารก 6 สัปดาห์มี<b>สะเก็ดเหลืองมันที่หนังศีรษะ คิ้ว ซอกคอ</b> ไม่คัน สบายดี'),
trap='เห็นผื่นที่<b>ลำตัวมีสะเก็ด</b>แล้วเลือก pityriasis rosea — แยกที่<b>ความหนาของสะเก็ด</b> (PR บางและอยู่แค่ขอบใน) และ<b>สะดือ</b>ซึ่งเป็นตำแหน่งที่ควรเปิดดูทุกครั้งเมื่อสงสัย psoriasis',
summary=[
'Psoriasis: <b>ปื้นแดงขอบคม สะเก็ดเงินหนา</b> ที่หนังศีรษะ ข้อศอก เข่า สะดือ ร่องก้น เล็บ',
'Sign: <b>Auspitz</b> (ขูดแล้วจุดเลือดออก) และ <b>Koebner</b> (ขึ้นตามรอยบาดเจ็บ)',
'Guttate: <b>ตุ่มหยดน้ำที่ลำตัว 1–3 สัปดาห์หลัง GAS pharyngitis</b> ตรวจและรักษาเชื้อ',
'ในทารก: <b>napkin psoriasis</b> แดงสดขอบชัด รวมร่องขาหนีบ และมีผื่นที่สะดือร่วม',
'รักษาเริ่มต้น: <b>topical steroid ± calcipotriol</b>; หน้าและข้อพับใช้ calcineurin inhibitor',
'โรคมากหรือดื้อยาทา: <b>phototherapy, methotrexate, biologic</b>; เลี่ยง systemic steroid (pustular flare)',
'โรคร่วม: <b>psoriatic arthritis, อ้วน, metabolic syndrome, uveitis</b> ต้องถามปวดข้อ'],
opinion='ไฟล์ไม่มีคีย์และไม่มีรูป ตอบ A <b>ความมั่นใจปานกลางถึงสูง</b> — สะเก็ดหนากับสะดือเข้ากับ psoriasis สี <b>orange-red</b> ทำให้นึกถึง pityriasis rubra pilaris ได้ แต่ไม่มีในช้อย',
mnemonic='<b>"สะเก็ดหนา + สะดือ = pSoriaSis"</b>',
guide='AAD–NPF Guidelines: Psoriasis in Pediatric Patients (2020); Nelson Textbook of Pediatrics 22nd ed. (Psoriasis)',
variants=[
'เด็ก 8 ปีเจ็บคอแล้ว 2 สัปดาห์ต่อมามีตุ่มแดงมีสะเก็ดเล็ก ๆ ทั่วลำตัว → <b>guttate psoriasis</b>',
'วัยรุ่นผื่นรูปไข่เรียงตามแนวซี่โครง มีวงใหญ่นำมาก่อน → <b>pityriasis rosea</b>',
'ผื่นแดงส้ม มีเกาะผิวปกติ ฝ่ามือฝ่าเท้าหนาสีส้ม → <b>pityriasis rubra pilaris</b>',
'เด็กเป็น psoriasis เล็บเป็นหลุม นิ้วบวมทั้งนิ้ว → <b>psoriatic arthritis</b>'])
save(P,'data_ped','zq73A1_02')
