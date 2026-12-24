from _save import save,mkap
K=lambda n:'MDCU66|RoC|'+n
P={}
P[K('7')]=dict(
interp='เด็กกำลังกิน <b>warfarin</b> — ถามการตรวจที่ใช้ปรับขนาดยาให้กันลิ่มเลือดได้โดยไม่เลือดออก ต้องรู้ว่ายาลด <b>factor II, VII, IX, X</b> แล้วเลือกแลปที่ไวต่อการลดนี้',
why='Warfarin ขัดขวางการนำ vitamin K กลับมาใช้ ตับจึงสร้าง <b>factor II, VII, IX, X</b> ที่ทำงานได้ลดลง factor VII อายุสั้นที่สุดราว 6 ชั่วโมงและอยู่ใน extrinsic pathway <b>PT จึงยาวก่อนค่าอื่น</b> แต่น้ำยาแต่ละแล็บให้ค่าไม่เท่ากัน จึงแปลงเป็น <b>INR</b> เพื่อเทียบกันได้ เป้าส่วนใหญ่คือ 2–3 ในเด็กค่าแกว่งง่ายจากนม อาหาร การติดเชื้อ และยาอื่น จึงต้องตรวจถี่ช่วงเริ่มยาและทุกครั้งที่เปลี่ยนยา เมื่อคงที่จึงห่างเป็นราวทุก 4 สัปดาห์ · ตรงคีย์ในไฟล์ไฮไลต์ D <b>"Prothrombin time"</b> ในชุดช้อยเดิมครบห้าข้อ',
wrong=dict(
A='Warfarin <b>ไม่ลดจำนวนเกล็ดเลือด</b> ค่านี้จึงไม่บอกฤทธิ์ยา — จะถูกถ้าเป็นเด็กได้ <b>unfractionated heparin วันที่ 7</b> ที่ต้องเฝ้า heparin-induced thrombocytopenia (HIT)',
B='Bleeding time วัด<b>การทำงานของเกล็ดเลือดกับผนังหลอดเลือด</b> ไม่ใช่ coagulation factor — จะถูกถ้าเป็นเด็กจ้ำง่าย เกล็ดเลือด 250,000 PT และ aPTT ปกติ <b>สงสัยเกล็ดเลือดทำงานผิดปกติ</b>',
C='Thrombin time วัดขั้นที่ <b>fibrinogen เป็น fibrin</b> ซึ่ง warfarin ไม่กระทบ — จะถูกถ้าเป็นเด็กที่เจาะเลือดจากสายแล้ว aPTT ยาวผิดคาด <b>สงสัย heparin ปนเปื้อน</b>',
E='Clot retraction ดูการหดของลิ่มเลือดซึ่งใช้ <b>GPIIb/IIIa ของเกล็ดเลือด</b> — จะถูกถ้าเป็นเด็กเลือดกำเดาบ่อยตั้งแต่เล็ก เกล็ดเลือดปกติ <b>สงสัย Glanzmann thrombasthenia</b>'),
trap='สลับ <b>PT กับ aPTT หรือ thrombin time</b> เพราะชื่อคล้ายกัน — จับคู่ไว้ว่า <b>warfarin = PT/INR, UFH = aPTT หรือ anti-Xa</b> และการตรวจเกล็ดเลือดไม่ใช้ปรับขนาดยาทั้งสองตัว',
summary=[
'แลปคู่ยา: <b>warfarin → PT/INR</b> · UFH → aPTT หรือ anti-Xa · <b>LMWH → anti-Xa</b> เจาะหลังฉีด 4–6 ชั่วโมง',
'เป้า INR: <b>2–3</b> สำหรับ DVT/PE และหลังผ่าตัด Fontan ส่วนใหญ่ · ลิ้นโลหะตำแหน่ง mitral ใช้ <b>2.5–3.5</b>',
'รักษาลิ่มเลือดที่เกิดแล้ว: ให้ <b>heparin คู่อย่างน้อย 5 วัน</b> และ INR ≥2 นาน 24 ชั่วโมงก่อนหยุด heparin',
'<b>INR สูงขึ้น</b>เมื่อได้ co-trimoxazole, metronidazole, fluconazole, กินได้น้อย ท้องเสีย หรือตับเสีย',
'<b>INR ต่ำลง</b>เมื่อได้ rifampin, carbamazepine, phenobarbital หรือกินนมผงและผักที่มี vitamin K มาก',
'เลือดออกรุนแรง: หยุดยา ให้ <b>vitamin K IV + 4-factor PCC</b> หรือ FFP ถ้าไม่มี PCC แล้วตรวจ INR ซ้ำ',
'สอนครอบครัว: กินยาเวลาเดิม <b>เลี่ยง aspirin/NSAID ที่แพทย์ไม่ได้สั่ง</b> และกีฬาปะทะ มีเลือดออกให้มาทันที'],
opinion='เห็นด้วยกับคีย์ D <b>ความมั่นใจสูง</b> — PT รายงานเป็น INR คือค่ามาตรฐานที่ใช้ปรับ warfarin ทั้งเด็กและผู้ใหญ่ ตรงกับ MDCU68 RoC เว็บเติมคำว่า <b>INR</b> ให้ตรงกับที่ใช้จริง ไม่ได้เปลี่ยนช้อยอื่น',
mnemonic='<b>"WEPT = Warfarin–Extrinsic–PT · HEP ใช้ aPTT"</b>',
guide='ACCP/CHEST Antithrombotic Therapy in Neonates and Children (9th ed., 2012); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็กเริ่ม warfarin อย่างเดียว 4 วัน ผิวหนังต้นขาดำเจ็บ → <b>warfarin necrosis คิดถึง protein C deficiency</b>',
'เด็กลิ้นหัวใจโลหะ INR 2.8 ได้ co-trimoxazole รักษา UTI → <b>ตรวจ INR ซ้ำใน 3–5 วันหรือเลี่ยงยา</b>',
'เด็กได้ enoxaparin รักษา DVT และมีไตเสื่อม ต้องติดตามด้วยอะไร → <b>anti-factor Xa level</b>',
'เด็กกิน warfarin ล้มศีรษะกระแทก ซึมลง INR 5 → <b>vitamin K IV + PCC ทันทีและทำ CT สมอง</b>'])
P[K('8')]=dict(
interp='เด็ก AML มี febrile neutropenia หลังเคมีบำบัด ได้ ceftazidime 5 วัน<b>ไข้สูงไม่ลง แต่ความดันคงที่และเพาะเชื้อลบ</b> = persistent febrile neutropenia ในกลุ่มเสี่ยงสูง — ถามขั้นต่อไป',
why='ไข้ที่อยู่นาน <b>≥96 ชั่วโมง</b>ทั้งที่ได้ยาคลุม Pseudomonas แล้ว ทำให้ต้องคิดถึง <b>invasive fungal disease (IFD)</b> เด็ก AML เสี่ยงสูงเพราะ neutropenia ลึกและนาน ส่วน hemoculture มักไม่พบเชื้อราโดยเฉพาะ Aspergillus ผลลบจึงตัดออกไม่ได้ ให้เริ่ม <b>caspofungin หรือ liposomal amphotericin B</b> พร้อมทำ <b>CT ปอด</b> และพิจารณาภาพช่องท้อง ระหว่างนี้ให้ยาต้านแบคทีเรียเดิมต่อ อาการคงที่จึงไม่ต้องเปลี่ยนยาเพียงเพราะไข้ยังอยู่ · ตรงคีย์ในไฟล์ไฮไลต์ A <b>"ให้ยา antifungals"</b> แม้ต้นฉบับจดว่าได้ยามา 3 วัน',
wrong=dict(
B='หยุดยาทั้งหมดขณะยังไข้และเม็ดเลือดขาวต่ำ<b>เสี่ยง sepsis รุนแรง</b> — จะถูกถ้าเป็นเด็ก ALL ที่<b>ไข้ลงเกิน 24 ชั่วโมง</b> เพาะเชื้อลบครบ 48 ชั่วโมง และไขกระดูกเริ่มฟื้นแล้ว',
C='Amoxicillin <b>ไม่คลุม Pseudomonas และเชื้อรา</b> แคบกว่ายาที่ได้อยู่ — <b>ไม่มีสถานการณ์ใด</b>ที่ใช้ amoxicillin เดี่ยวใน febrile neutropenia เพราะแม้กลุ่มเสี่ยงต่ำยังต้องใช้ยากินที่คลุม gram-negative',
D='เคมีบำบัดเพิ่มจะ<b>กดไขกระดูกซ้ำขณะยังคุมการติดเชื้อไม่ได้</b> — จะถูกถ้าเป็นเด็ก AML ที่<b>ไข้ลงแล้ว ANC และเกล็ดเลือดฟื้นถึงเกณฑ์</b> ไม่พบการติดเชื้อค้าง และถึงกำหนดรอบต่อไป',
E='Antihistamine ไม่รักษาสาเหตุของไข้ และ<b>ง่วงจนบังอาการซึมจาก sepsis</b> — จะถูกถ้าเป็นเด็กที่<b>ลมพิษขึ้นระหว่างได้เกล็ดเลือด</b> ไม่มีไข้ ความดันปกติ และหายใจปกติ'),
trap='เห็นอาการคงที่กับเพาะเชื้อลบแล้วคิดว่า<b>รอดูได้หรือหยุดยาได้</b> — สองอย่างนี้บอกแค่ว่าไม่ต้องรีบเพิ่มยาต้านแบคทีเรีย แต่ครบ <b>96 ชั่วโมงใน AML</b> ต้องหาเชื้อราเสมอ',
summary=[
'Febrile neutropenia: ไข้ร่วมกับ <b>ANC &lt;500/µL</b> หรือคาดว่าจะต่ำกว่านี้ เป็นภาวะฉุกเฉิน ให้ยาใน 60 นาที',
'กลุ่มเสี่ยง IFD สูง: <b>AML, high-risk ALL, relapse, allogeneic HCT</b>, neutropenia นาน และได้ steroid สูง',
'ไข้ ≥96 ชั่วโมงในกลุ่มเสี่ยงสูง: <b>CT ปอด + พิจารณา US ช่องท้อง</b> ส่วน CT sinus ทำเมื่อมีอาการเฉพาะที่',
'Empirical antifungal ในเด็ก: <b>caspofungin หรือ liposomal amphotericin B</b> หยุดได้เมื่อ ANC ฟื้นและไม่พบ IFD',
'เพิ่ม <b>vancomycin</b> เมื่อช็อก ผิวหนังหรือสายสวนติดเชื้อ หรือสงสัย MRSA ไม่ใช่เพราะไข้ยังไม่ลงอย่างเดียว',
'อาการทรุดหรือช็อก: <b>ขยายเป็น meropenem</b> เพิ่มยาคลุม gram-negative อีกตัว และยาคลุม gram-positive',
'ตรวจร่างกายซ้ำทุกวัน: <b>ปาก ผิวหนัง ปอด ท้องขวาล่าง รอบทวาร</b> และสายสวน แต่งดการตรวจทางทวารหนัก'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ต้นฉบับให้ยา 3 วันซึ่งยังไม่ครบเกณฑ์ 96 ชั่วโมงของแนวทางเด็กปี 2023 เว็บจึงปรับเป็น <b>5 วัน</b> และเปลี่ยนช้อย vancomycin เป็น amoxicillin ข้อสรุปตรงกับ MDCU67 RoB ที่ไข้นาน 6 วัน',
mnemonic='<b>"FN 4 วันไข้ไม่ลง (96 ชม.) = หา Fungus"</b>',
guide='Guideline for the Management of Fever and Neutropenia in Pediatric Patients With Cancer and HCT Recipients: 2023 Update (J Clin Oncol); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก AML ไข้ 6 วัน CT ปอดมี nodule ล้อมด้วย halo galactomannan บวก → <b>aspergillosis ให้ voriconazole</b>',
'เด็ก ANC 50 ไข้ ปวดท้องขวาล่าง ผนัง cecum หนา → <b>typhlitis งดอาหาร ให้ยาคลุม anaerobe</b>',
'เด็ก ALL พอ ANC ฟื้น ไข้กลับ ALP สูง ตับม้ามมีจุดหลายจุด → <b>chronic disseminated candidiasis</b>',
'เด็กหลังเคมีบำบัดไข้ 39 °C วันแรก ANC 100 ความดันปกติ → <b>เพาะเชื้อแล้วให้ cefepime ใน 60 นาที</b>'])
P[K('9')]=dict(
interp='เด็กหนังตาแดง ร้อน บวม หลัง<b>แมลงกัดติดเชื้อใกล้ตา</b> แต่กลอกตาได้เต็มที่ไม่เจ็บ ตาไม่โปน มองเห็นปกติ = <b>preseptal cellulitis</b> — ถามยาที่ตรงกับเชื้อจากผิวหนัง',
why='Orbital septum กั้นหนังตาออกจากเบ้าตา การติดเชื้อหน้าแผ่นนี้จึงไม่กระทบกล้ามเนื้อตาและเส้นประสาทตา เมื่อต้นทางเป็นแผลที่ผิวหนัง เชื้อหลักคือ <b>S. aureus และ group A Streptococcus</b> ยาที่ตรงคือ <b>cloxacillin</b> หรือ cephalexin นาน 5–7 วัน เด็กที่ดูดีกินยาที่บ้านและนัดดูใน 24–48 ชั่วโมง ถ้ามี<b>ปวดเวลากลอกตา กลอกตาไม่สุด ตาโปน หรือตามัว</b> ให้คิดถึง orbital cellulitis ต้องนอนโรงพยาบาล ให้ยา IV และทำ <b>CT orbit และ sinus แบบฉีดสี</b> · ตรงคีย์ในไฟล์ตอบ <b>"cloxacillin"</b> โดยต้นฉบับจดแค่ว่าเด็กตาบวมคิดว่าเป็น cellulitis',
wrong=dict(
A='Acyclovir ใช้กับ <b>HSV หรือ VZV ไม่ฆ่าแบคทีเรีย</b> — จะถูกถ้าเป็นเด็ก 3 ปีมี<b>ตุ่มน้ำใสเป็นกลุ่มที่หนังตา</b> ตาแดงข้างเดียว และย้อม fluorescein พบ dendritic ulcer',
C='Metronidazole คลุมเฉพาะ <b>anaerobe ไม่คลุม staph และ strep</b> — <b>ไม่มีสถานการณ์ใด</b>ที่ใช้เดี่ยวกับหนังตาติดเชื้อ เพราะแม้ orbital cellulitis จาก sinus ก็ใช้เสริมยาหลักเท่านั้น',
D='Gentamicin คลุม gram-negative เป็นหลัก <b>ใช้เดี่ยวกับผิวหนังติดเชื้อไม่ได้ผลดี</b>และมีพิษต่อไตกับหู — จะถูกถ้าเป็นทารกอายุ 2 วัน<b>สงสัย early-onset sepsis</b> โดยให้คู่ ampicillin',
E='Co-trimoxazole คลุม MRSA ในชุมชน แต่<b>ไม่น่าไว้ใจต่อ group A Streptococcus</b> — จะถูกถ้าเป็นเด็กมี<b>ฝีที่หนังตาซึ่งระบายหนองแล้ว</b> เพาะขึ้น MRSA ที่ไวต่อยานี้'),
trap='เห็นตาบวมปิดแล้วส่ง CT ทุกราย หรือกลับกันคือให้ยากินโดย<b>ไม่ได้เปิดตาตรวจ</b> — ต้องดู <b>การกลอกตา ตาโปน และการมองเห็น</b>ทุกครั้ง เพราะสามอย่างนี้แยก preseptal กับ orbital',
summary=[
'Preseptal: หนังตาบวมแดงแต่ <b>กลอกตาปกติ ไม่เจ็บ ตาไม่โปน เห็นชัด</b> พบบ่อยกว่า orbital มากในเด็กเล็ก',
'Orbital: <b>ปวดเวลากลอกตา, ophthalmoplegia, proptosis, ตามัว</b> ต้นเหตุหลักคือ ethmoid sinusitis',
'ทำ <b>CT แบบฉีดสี</b>เมื่อมีอาการข้างต้น เปิดตาตรวจไม่ได้ มีอาการทางสมอง หรือไม่ดีขึ้นใน 24–48 ชั่วโมง',
'เลือกยา preseptal: <b>จากผิวหนัง = cloxacillin/cephalexin</b> · จาก sinusitis = amoxicillin-clavulanate',
'Orbital: <b>ceftriaxone + vancomycin หรือ clindamycin IV</b> ± metronidazole และปรึกษาจักษุกับ ENT',
'ผ่าระบายเมื่อ <b>การมองเห็นแย่ลง ฝีใหญ่</b> หรือให้ยา IV 24–48 ชั่วโมงแล้วไม่ดีขึ้น ต้องตรวจตาซ้ำบ่อย ๆ',
'แยกจากแพ้แมลงกัด: <b>คัน บวมนุ่ม ไม่ร้อนไม่เจ็บ ไม่มีไข้</b> เกิดในไม่กี่ชั่วโมง ให้ antihistamine และประคบเย็น'],
opinion='เห็นด้วยกับคีย์ <b>cloxacillin</b> (B) <b>ความมั่นใจสูง</b> — เชื้อจากแผลผิวหนังตรงกับยานี้ ต้นฉบับมีแค่ว่าเด็กตาบวม เว็บจึงเติมแมลงกัด ผลตรวจตา และช้อยทั้งหมด ถ้าต้นเหตุเป็น <b>sinusitis</b> ยาที่เหมาะจะเปลี่ยนเป็น amoxicillin-clavulanate',
mnemonic='<b>"กลอกเจ็บ ตาโปน ตามัว = หลัง septum → CT + ยา IV"</b>',
guide='IDSA Skin and Soft Tissue Infections Guideline (2014); Nelson Textbook of Pediatrics 22nd ed. (Orbital infections)',
variants=[
'เด็ก 7 ปี sinusitis ตาซ้ายโปน กลอกตาเจ็บ CT พบฝีใต้ periosteum → <b>ยา IV และปรึกษาจักษุกับ ENT</b>',
'เด็ก orbital cellulitis เริ่มบวมอีกตา ซึม CN VI เสีย → <b>cavernous sinus thrombosis ทำ MRI/MRV</b>',
'เด็กถูกสุนัขกัดที่แก้ม หนังตาบวมแดงร้อนวันถัดมา กลอกตาปกติ → <b>amoxicillin-clavulanate</b>',
'เด็ก 5 ปีหนังตาบวมสองข้างตอนเช้า ไม่แดงไม่เจ็บ ขาบวม → <b>nephrotic syndrome ตรวจปัสสาวะ</b>'])
save(P,'data_ped','zq66C1_03')
