import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
TBLT='ตาราง: อาการ — ปกติ: เปลี่ยนแปลงตามรอบเดือน กลิ่นคาวเล็กน้อย ใสหรือคล้ายแป้งเปียก · Candidiasis: คัน แสบ แผลถลอก ก้อนคล้ายนมบูด เจ็บเวลามีเพศสัมพันธ์ · Cytolytic vaginitis: ระดูขาวปริมาณมาก แสบคันในช่องคลอดมาก ปัสสาวะแสบขัด ผนังช่องคลอดสีแดงบวม · Bacterial vaginosis: ระดูขาวกลิ่นเหม็นคาวปลา ระดูขาวเนียนสีขาวปนเทา ผนังช่องคลอดไม่อักเสบ · Aerobic vaginitis: ระดูขาวปริมาณมาก แสบคันในช่องคลอดมาก ช่องคลอดสีแดงบวม · Gonorrhea: ระดูขาวปริมาณมาก ท่อปัสสาวะอักเสบ มีหนองไหลออกจากท่อปัสสาวะ · Non-gonococcal infection: ระดูขาวปริมาณมาก ท่อปัสสาวะอักเสบ แต่อาการไม่มากเหมือน Gonorrhea · Trichomoniasis: ระดูขาวปริมาณมาก สีเขียวเหลือง ผนังช่องคลอดสีแดงบวม || ค่า pH — ≤4.5 ใน ปกติ, Candidiasis, Cytolytic · &gt;4.5 ใน BV, Aerobic, Gonorrhea, Non-gonococcal, Trichomoniasis || wet smear — PMN:EC &lt;1 ใน ปกติ, Candidiasis*, BV · PMN:EC &gt;1 ใน Cytolytic*, Aerobic, Gonorrhea, Non-gonococcal, Trichomoniasis || Gram stain — ปกติ และ Cytolytic: Lactobacilli (gram+ rod) · Candidiasis: pseudohyphae, budding yeast · BV: clue cells · Aerobic: Various organisms · Gonorrhea: Gram-negative diplococci · Trichomoniasis: Trichomonad'
SRC='ท้ายสไลด์: "การรักษาระดูขาวผิดปกติในสตรีวัยเจริญพันธุ์ แนวทางเวชปฏิบัติราชวิทยาลัยสูตินรีแพทย์แห่งประเทศไทย พ.ศ. 2565"'
K='SI133|Ro407|25'
F(K,
interp="ตกขาวที่มี<b>กลิ่นเหม็นคาวปลา (fishy odor)</b> → ถามเชื้อที่สัมพันธ์มากที่สุด ต้องโยงกลิ่นกับ <b>bacterial vaginosis</b> แล้วตอบชื่อเชื้อที่เป็นตัวแทนของโรค",
why="BV เกิดเมื่อ <b>lactobacilli ที่สร้าง lactic acid และ H₂O₂ หายไป</b> แล้ว <i>Gardnerella vaginalis</i> สร้าง biofilm เกาะ epithelial cell เปิดทางให้ anaerobe เช่น <i>Prevotella</i> และ <i>Fannyhessea</i> เพิ่มจำนวน เชื้อเหล่านี้สร้าง <b>amine</b> เช่น trimethylamine และ putrescine ซึ่งระเหยเมื่อ pH สูง กลิ่นจึงแรงหลังร่วมเพศ (อสุจิเป็นด่าง) หลังมีประจำเดือน หรือเมื่อหยด 10% KOH ใน <b>whiff test</b>",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ทำตัวแดง <b>\"Gardnella vaginalis\"</b> และตีกรอบช่อง BV ในสไลด์",
wrong={
"B":"N. gonorrhoeae ทำให้<b>หนองจาก endocervix หรือ urethra</b> และ dysuria ไม่มีกลิ่นคาวปลาเป็นจุดเด่น — จะถูกถ้าเป็นหญิง 22 ปี ตกขาวเป็นหนอง cervix เลือดออกง่าย และพบ <b>gram-negative diplococci ใน neutrophil</b>",
"C":"Candida ให้ตกขาว<b>ข้นเป็นก้อน ไม่มีกลิ่น คันมาก</b> pH ≤4.5 และ whiff test ลบ — จะถูกถ้าเป็นหญิง 26 ปี หลังกิน antibiotic คัน vulva แดง ตกขาวคล้ายนมบูด และพบ <b>pseudohyphae</b>",
"D":"Trichomonas อาจมีกลิ่นเหม็นและ whiff บวกได้ แต่เด่นที่<b>ตกขาวเหลืองเขียวเป็นฟอง คัน และ WBC มาก</b> — จะถูกถ้าเป็นหญิง 24 ปี ตกขาวเป็นฟอง ช่องคลอดแดง และ <b>wet smear พบตัวว่ายกระตุก</b>",
"E":"HSV ทำให้<b>ตุ่มน้ำแตกเป็นแผลเจ็บ</b> อาจมีตกขาวใสเมื่อเป็น cervicitis แต่ไม่สร้าง amine จึงไม่มีกลิ่นคาว — จะถูกถ้าเป็นหญิง 20 ปี ไข้ ตุ่มน้ำเป็นกลุ่มที่ vulva <b>เจ็บมาก</b> และต่อมน้ำเหลืองโต"},
trap="Trichomonas ก็มี pH สูงและมีกลิ่นได้ จึงลังเลสองข้อ — คำว่า <b>\"fishy\"</b> โดยไม่มีฟอง ไม่คัน และไม่มีการอักเสบ ชี้ไปที่ BV ส่วน <b>\"frothy + itching + WBC\"</b> ชี้ไปที่ trichomonas",
summary=[
"<b>Fishy odor = amine จาก anaerobe</b> ใน BV โดยมี <i>Gardnerella vaginalis</i> เป็นตัวแทนของโรค",
"Amsel <b>≥3 ใน 4</b>: ตกขาวเทาขาวเนียน · pH &gt;4.5 · whiff test บวก · clue cell ≥20%",
"มาตรฐานในงานวิจัย = <b>Nugent score 7–10</b> จาก Gram stain",
"BV <b>ไม่มีการอักเสบ</b>: ช่องคลอดไม่แดง ไม่ค่อยคัน WBC น้อย จึงเรียก vaginosis ไม่ใช่ vaginitis",
"รักษาเมื่อมีอาการ: <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b> หรือ metronidazole gel, clindamycin cream",
"BV เพิ่มความเสี่ยง <b>PID หลังหัตถการ, preterm birth</b> และการติด HIV กับ STI อื่น",
"พบ Gardnerella จาก culture หรือ Pap smear โดย<b>ไม่มีอาการ ไม่ต้องรักษา</b> เพราะพบในหญิงปกติได้"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่และสไลด์แนวทางไทย 2565 ตรงกัน ควรจำเพิ่มว่า BV เป็น<b>การเสียสมดุลของหลายเชื้อ</b> Gardnerella เป็นตัวแทนในข้อสอบ ไม่ใช่เชื้อเดียวที่ก่อโรค",
mnemonic="<b>\"Fishy = Gardnerella · Frothy = Trich · Curdy = Candida\"</b>",
guide="RTCOG GY 65-024 การรักษาระดูขาวผิดปกติในสตรีวัยเจริญพันธุ์ (2565); CDC STI Treatment Guidelines 2021 — Bacterial vaginosis; Berek & Novak's Gynecology 17th ed. (2025)",
variants=[
"หยด 10% KOH ลงบนตกขาวแล้วกลิ่นคาวแรงขึ้น เรียกว่าอะไร → <b>whiff (amine) test บวก</b>",
"หญิงครรภ์ 16 สัปดาห์ ตกขาวเหม็นคาว clue cell 40% → <b>metronidazole กิน 7 วัน</b>",
"หญิงไม่มีอาการ Pap smear รายงาน clue cell → <b>ไม่ต้องรักษา</b>",
"หญิงเหม็นคาวหลังร่วมเพศ เป็นซ้ำครั้งที่ 4 ใน 1 ปี → <b>metronidazole gel สัปดาห์ละ 2 ครั้งหลังรักษารอบแรก</b>"])
R(K,
rec='ตัวพิมพ์: "25. Woman with abnormal vaginal discharge with fishy odor. What is most likely causative organism" · ช้อย: 1.Trichomonas · 2.Gardnella vaginalis · 3.Candida · 4.Neisseria gonorrhea · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน (ขีดเส้นใต้ "fishy odor") · <b>2. Gardnella vaginalis</b> (ตัวแดง = คำตอบ) · รูปที่แปะ: สไลด์ศิริราช "Characteristics of vaginal discharge" กรอบแดงที่คอลัมน์ Bacterial vaginosis · '+TBLT+' · '+SRC)
S('SI132|Ro402|15',K,
tail="ไฟล์เฉลย A พร้อมเขียนว่า <b>\"The odor is enhanced by KOH (whiff test)\"</b> และรุ่นพี่ตอบ Gardnerella vaginalis ตรงกัน",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์เฉลยกับรุ่นพี่ตรงกัน ช้อย D เป็นตัวลวงที่ใกล้ที่สุดเพราะ trichomoniasis อาจมีกลิ่นและ <b>pH สูงเหมือนกัน</b> แต่ไฟล์เองก็ระบุว่ากลิ่นไม่จำเพาะเท่า BV")

F('SI133|Ro407|27',
interp="ให้เลือก<b>ตกขาวที่ปกติ</b>จากชุดค่า สี pH WBC clue cell และกลิ่น → ต้องใช้ <b>pH ≤4.5</b> เป็นด่านแรก แล้วดู WBC, clue cell และกลิ่นต่อ ไม่ใช่ตัดสินจากสี",
why="Estrogen ทำให้เยื่อบุช่องคลอดสะสม glycogen แล้ว <b>lactobacilli เปลี่ยนเป็น lactic acid</b> pH ปกติในวัยเจริญพันธุ์จึงอยู่ที่ <b>3.8–4.5</b> ตกขาวปกติใสถึงขาว คล้ายแป้งเปียก ปริมาณเปลี่ยนตามรอบเดือน กลิ่นไม่แรง wet smear เห็น epithelial cell มากกว่า WBC (<b>PMN:EC &lt;1</b>) และไม่มี clue cell ช้อย A ผ่านครบทุกด่าน ส่วน D ตกที่ pH 5.5 แม้อย่างอื่นปกติ",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ทำตัวแดง <b>\"Greyish discharge pH 4 WBC 0-3, clue cell 0, odor 0\"</b>",
wrong={
"B":"เทาบาง pH 5 <b>clue cell &gt;20%</b> และเหม็นคาว = เข้า Amsel ครบ 4 ข้อ เป็น bacterial vaginosis — จะถูกถ้าเป็นหญิงที่ตกขาวขาวใส <b>pH 4.2</b> มี lactobacilli มาก ไม่มี clue cell และไม่มีกลิ่น",
"C":"เขียวเป็นฟอง pH 6 WBC มาก และเหม็น = <b>trichomoniasis</b> จนกว่าจะพิสูจน์เป็นอื่น — จะถูกถ้าเป็นหญิงกลางรอบเดือน มูกใสยืดได้ <b>pH 4 WBC น้อย</b> และไม่คัน",
"D":"สีและเซลล์ดูปกติ แต่ <b>pH 5.5 สูงเกิน 4.5</b> แปลว่า lactobacilli ลด พบใน BV ระยะต้น ขาด estrogen หรือปนเลือดกับอสุจิ — จะถูกถ้าเป็นหญิงวัยเดียวกันที่ค่าอื่นเหมือนเดิมแต่ <b>pH 4.0</b>",
"E":"เหลือง pH 5 และ <b>WBC มาก</b> แปลว่ามีการอักเสบ เช่น cervicitis หรือ aerobic vaginitis แม้ไม่มี clue cell — จะถูกถ้าเป็นหญิงตั้งครรภ์ ตกขาวขาวเพิ่มขึ้น <b>pH 4 WBC 0–3</b> ไม่คัน ไม่เหม็น"},
trap="เลือก D เพราะ<b>สีขาวดูปกติกว่าสีเทา</b> — สีเปลี่ยนตามแสงและคนจด แต่ค่าที่วัดได้หลอกยากกว่า ให้ดู <b>pH ก่อนสี</b> เสมอ เกิน 4.5 ในวัยเจริญพันธุ์ถือว่าผิดปกติ",
summary=[
"ตกขาวปกติ: ใส–ขาว ไม่เหม็น ไม่คัน <b>pH 3.8–4.5</b> · PMN:EC &lt;1 · Gram stain เด่นที่ lactobacilli (gram-positive rod)",
"<b>pH &gt;4.5</b>: BV, trichomoniasis, aerobic vaginitis, cervicitis, atrophic vaginitis",
"<b>pH ≤4.5 แต่คัน</b>: candidiasis หรือ cytolytic vaginitis",
"ตกขาวเพิ่มได้ตามธรรมชาติช่วง<b>ตกไข่ ตั้งครรภ์ ใช้ estrogen</b> และเมื่อมีอารมณ์ทางเพศ",
"<b>WBC มากกว่า epithelial cell</b> = มีการอักเสบ ต้องหา trichomonas ใน wet smear และส่ง NAAT หา GC กับ CT",
"pH สูงโดยไม่ใช่โรค: ก่อนมีประจำเดือนครั้งแรก หลังหมดระดู หรือ<b>ปนเลือด อสุจิ น้ำคร่ำ</b>",
"วัด pH จาก<b>ผนังด้านข้างของช่องคลอด</b> ไม่ใช่มูกปากมดลูกซึ่งเป็นด่างและทำให้อ่านสูงเกินจริง"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่และตารางแนวทางไทย 2565 (ปกติ pH ≤4.5) ตรงกัน คำว่า <b>greyish แปลกไปสำหรับตกขาวปกติ</b> แต่ค่าที่วัดได้ปกติทุกตัว ช้อย B, C, E แต่งเติมจากที่รุ่นพี่จำได้คร่าว ๆ",
mnemonic="<b>\"pH ก่อนสี: ≤4.5 + ไม่มี WBC + ไม่มี clue + ไม่มีกลิ่น = ปกติ\"</b>",
guide="RTCOG GY 65-024 การรักษาระดูขาวผิดปกติในสตรีวัยเจริญพันธุ์ (2565); Berek & Novak's Gynecology 17th ed. (2025); Williams Gynecology 4th ed. (2020)",
variants=[
"หญิง 23 ปี มูกใสยืดได้กลางรอบเดือน ไม่คัน pH 4 → <b>ปกติ อธิบายให้สบายใจและไม่ให้ยา</b>",
"หญิง 58 ปี ช่องคลอดแห้ง pH 6.5 ไม่มี clue cell → <b>atrophic vaginitis (GSM)</b>",
"หญิงคันก่อนมีประจำเดือนทุกเดือน pH 4 lactobacilli แน่น เซลล์แตก KOH ลบ → <b>cytolytic vaginitis</b>",
"หญิงเพิ่งร่วมเพศเมื่อเช้า pH 6 ตรวจอื่นปกติ → <b>pH สูงลวงจากอสุจิ</b>"])
R('SI133|Ro407|27',
rec='ตัวพิมพ์: "27. Which is considered normal vaginal discharge in woman" · ช้อยที่จดได้: 1.Greyish discharge pH 4 WBC 0-3, clue cell 0, odor 0 · 2. Whitish discharge pH 5.5 WBC 0, Clue cell 0, odor 0 · "ที่เหลือเป็น yellowish, green discharge มี clue cell ไรงี้หมดเลย" · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน · <b>1. Greyish discharge pH 4 WBC 0-3, clue cell 0, odor 0</b> (ตัวแดง = คำตอบ) · รูปที่แปะ: สไลด์ศิริราช "Characteristics of vaginal discharge" กรอบแดงที่คอลัมน์ ปกติ · '+TBLT+' · '+SRC)

F('SI133|Ro407|29',
interp="หญิงเป็น <b>acute PID รักษาครบแล้ว</b> แต่<b>สามีไม่ยอมกินยา</b> → ถามสิ่งที่ควรทำต่อเพื่อป้องกันไม่ให้ติดเชื้อซ้ำจากคู่นอนที่ยังไม่ได้รักษา",
why="PID ส่วนหนึ่งเกิดจาก <i>N. gonorrhoeae</i> และ <i>C. trachomatis</i> ซึ่งชายมัก<b>ไม่มีอาการแต่ยังมีเชื้อ</b> เมื่อสามีไม่รักษา หญิงจะติดซ้ำ และ PID แต่ละครั้งเพิ่มโอกาส <b>tubal infertility, ectopic pregnancy และปวดเชิงกรานเรื้อรัง</b> สิ่งที่ป้องกันตัวหญิงได้ทันทีคือ<b>ใช้ถุงยางทุกครั้ง</b>หรืองดเพศสัมพันธ์ จนกว่าทั้งคู่จะรักษาครบ ระหว่างนั้นยังชวนสามีมาตรวจต่อ",
tail="ไฟล์เฉลย B ตรงกับรุ่นพี่ที่ทำตัวแดงข้อ condom 100% และจดว่า <b>\"Condom ต้องใส่ต่อจาก full Tx 2 wk\"</b>",
wrong={
"A":"ใบปฏิเสธการรักษาเป็นเพียง<b>หลักฐานทางเอกสาร</b> สามีไม่ใช่ผู้ป่วยที่มารักษา และไม่ลดโอกาสที่หญิงติดซ้ำ — จะถูกถ้าเป็นหญิง PID มี tubo-ovarian abscess ที่<b>เจ้าตัวไม่ยอมนอนโรงพยาบาล</b>หลังรับข้อมูลครบ",
"C":"การโพสต์เปิดเผยว่าใครเป็น STI <b>ละเมิดความลับผู้ป่วย</b>และผิดกฎหมาย ทั้งยังทำให้ไม่กลับมารักษา — ไม่มีสถานการณ์ใดที่ควรทำ เพราะการแจ้งคู่นอนต้องผ่าน<b>ผู้ป่วยหรือเจ้าหน้าที่แบบรักษาความลับ</b>",
"D":"PID วินิจฉัยและรักษาทางคลินิกแบบ <b>empirical</b> การหาเชื้อหลังกินยาครบมีโอกาสลบและไม่กันติดซ้ำ — จะถูกถ้าเป็นหญิง 23 ปี เพิ่งวินิจฉัย PID <b>ยังไม่ได้เริ่มยา</b> ควรเก็บ NAAT GC/CT ก่อน",
"E":"ให้ antibiotic ทุกเดือน<b>ไม่มีหลักฐาน</b> เพิ่มเชื้อดื้อยา และยังติดได้ระหว่างรอบยา — จะถูกถ้าเป็นหญิง 28 ปี ที่ต้องได้ <b>benzathine penicillin ทุก 3–4 สัปดาห์</b>เพื่อป้องกัน rheumatic fever ซ้ำ"},
trap="คิดว่าใบปฏิเสธการรักษาทำให้จบเรื่องทางกฎหมาย — คำถามคือ<b>ทำอะไรให้หญิงปลอดภัย</b> ให้เลือกข้อที่ลดการติดซ้ำได้จริง และจำว่าถุงยางใช้<b>จนครบเงื่อนไข</b> ไม่ใช่แทนการรักษาคู่",
summary=[
"PID: รักษาคู่นอนที่มีเพศสัมพันธ์ใน <b>60 วันก่อนเริ่มอาการ</b> ถ้านานกว่านั้นให้รักษาคู่คนล่าสุด",
"คู่ชายให้ยาที่<b>คลุมทั้ง GC และ CT</b> แม้ไม่มีอาการ และไม่ต้องรอหรืออิงผลเชื้อของฝ่ายหญิง",
"งดเพศสัมพันธ์จน<b>ยาครบ อาการหาย และคู่รักษาแล้ว</b> (CDC 2021)",
"ตำราไทยที่รุ่นพี่แปะ: ใช้ถุงยางทุกครั้งจนทั้งคู่<b>รักษาครบแล้วอย่างน้อย 2 สัปดาห์</b>",
"ยานอกโรงพยาบาล: <b>ceftriaxone 500 mg IM + doxycycline 14 วัน + metronidazole 14 วัน</b>",
"นัดดูอาการใน <b>72 ชั่วโมง</b> ไม่ดีขึ้น → นอนโรงพยาบาล ทำ ultrasound หา TOA และทบทวนการวินิจฉัย",
"GC หรือ CT บวก → <b>ตรวจซ้ำที่ 3 เดือน</b> และเสนอตรวจ HIV กับ syphilis ทั้งสองฝ่าย"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่และตำราไทยที่แปะตรงกัน แต่ CDC 2021 เข้มกว่าคือ<b>งดเพศสัมพันธ์จนคู่ได้รับการรักษา</b> ถุงยางจึงเป็นทางรองเมื่อสามียังปฏิเสธ และยังควรเสนอ EPT ต่อ",
mnemonic="<b>\"คู่ไม่กินยา → ถุงทุกครั้ง + ชวนต่อ ไม่ใช่เซ็นแล้วจบ\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Pelvic inflammatory disease, Partner services; Berek & Novak's Gynecology 17th ed. (2025); Williams Gynecology 4th ed. (2020)",
variants=[
"หญิง PID สามีอยากรักษาแต่มาโรงพยาบาลไม่ได้ → <b>expedited partner therapy คลุม GC/CT</b>",
"หญิง PID กินยา 3 วัน ยังไข้และปวดมากขึ้น → <b>admit ให้ยา IV และทำ ultrasound หา TOA</b>",
"หญิงใส่ IUD อยู่ เป็น PID ไม่รุนแรง → <b>ให้ยาได้โดยยังไม่ต้องถอด IUD</b>",
"หญิงขอให้แพทย์ปิดเรื่อง STI กับสามี → <b>รักษาความลับ และช่วยวางแผนบอกคู่เอง</b>"])
R('SI133|Ro407|29',
rec='ตัวพิมพ์: "29. ผญเป็น Acute PID กินยาครบคอร์สแล้ว แต่สามีไม่ยอมกิน ATB ควรทำยังไงดี" · ช้อย: 1.Find etiologic organism · 2.ให้สามีเซ็น treatment refusal form · 3.ให้ใช้ condom 100% หลังจากนี้ · 4.เอาลง Social · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน · <b>3.ให้ใช้ condom 100% หลังจากนี้</b> (ตัวแดง = คำตอบ) · ลายมือเขียว: "☆ Condom ต้องใส่ต่อจาก full Tx 2 wk" · ข้อความตำราที่แปะ หัวข้อ "การติดตามคู่เพศสัมพันธ์": สำหรับการอักเสบในอุ้งเชิงกรานที่อาจเกิดจากโรคติดเชื้อทางเพศสัมพันธ์ ควรตรวจคู่เพศสัมพันธ์ทั้งหมดภายใน 60 วันก่อนได้รับการวินิจฉัยการอักเสบในอุ้งเชิงกราน แต่หากผู้ป่วยไม่มีเพศสัมพันธ์เลยในช่วง 60 วันก่อนหน้าการวินิจฉัย ควรให้การรักษาคู่เพศสัมพันธ์คนล่าสุด โดยการตรวจหาเชื้อ N. gonorrhoeae, C. trachomatis และ M. genitalium หากไม่สามารถตรวจหาเชื้อดังกล่าวได้ ควรให้การรักษาที่ครอบคลุมเชื้อทั้งหมดไปเลย สำหรับยารักษา แนะนำ doxycycline มากกว่ายากลุ่ม macrolide · ไฮไลต์เขียว: "ควรใช้ถุงยางอนามัยเมื่อมีเพศสัมพันธ์ทุกครั้ง จนกว่าผู้ป่วยและคู่เพศสัมพันธ์จะได้รับการรักษาอย่างครบถ้วนไปแล้วอย่างน้อยสองสัปดาห์" · ย่อหน้าต่อ: การติดตามคู่เพศสัมพันธ์มารับการรักษาทำได้ทั้งโดยผู้ป่วยเองและ/หรือบุคลากรสาธารณสุข หน่วยโรคติดเชื้อทางนรีเวชและโรคติดเชื้อทางเพศสัมพันธ์สตรี โรงพยาบาลศิริราชใช้สื่อวิดิทัศน์ร่วมกับการให้คำปรึกษาโดยพยาบาล พบว่าผู้ป่วยเกือบทั้งหมดต้องการเป็นผู้ไปแจ้งผลการตรวจแก่คู่เพศสัมพันธ์ของตนเอง')

F('SI133|Ro407|44',
interp="หญิงวัย 30 กว่าปีมี<b>ปวดหัวหน่าว ปัสสาวะแสบขัด และปัสสาวะบ่อย</b> → ถามการวินิจฉัยที่น่าจะเป็นที่สุด โดยแยกโรคของกระเพาะปัสสาวะออกจากโรคนรีเวช",
why="เชื้อจากลำไส้ โดยเฉพาะ <i>E. coli</i> ขึ้นทาง <b>urethra ที่สั้นของผู้หญิง</b>แล้วทำให้เยื่อบุกระเพาะปัสสาวะอักเสบ เยื่อบุที่ไวต่อการยืดจึงให้สามอาการคือ <b>dysuria, frequency/urgency และ suprapubic pain</b> dysuria ร่วมกับ frequency โดยไม่มีตกขาวหรืออาการระคายช่องคลอด ทำให้โอกาสเป็น cystitis <b>สูงกว่า 90%</b> จึงรักษาได้จากอาการโดยไม่ต้องรอเพาะเชื้อในรายไม่ซับซ้อน",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่ทำตัวแดงและเขียนว่า <b>\"dysuria, burning sensation while urinating, … suprapubic pain ได้\"</b>",
wrong={
"A":"Ovarian cyst ทำให้<b>ปวดหน่วงข้างเดียว</b>หรือคลำได้ก้อน ก้อนใหญ่กดกระเพาะปัสสาวะให้ปัสสาวะบ่อยได้ แต่ไม่แสบขัด — จะถูกถ้าเป็นหญิง 32 ปี หน่วงท้องน้อยขวา ไม่มี dysuria และ <b>TVS พบถุงน้ำ 7 cm</b>",
"B":"PID ปวดท้องน้อยสองข้างร่วมกับ<b>ตกขาว ไข้ และ cervical motion tenderness</b> อาจมี dysuria จาก urethritis ได้ — จะถูกถ้าเป็นหญิง 24 ปี มีคู่นอนใหม่ ตกขาวเป็นหนอง และกดเจ็บเมื่อ<b>โยก cervix</b>",
"C":"Endometriosis ปวดตาม<b>รอบเดือน</b> dysmenorrhea และ dyspareunia ถ้าเกาะกระเพาะปัสสาวะจะแสบเฉพาะช่วงมีประจำเดือน — จะถูกถ้าเป็นหญิง 33 ปี ปวดประจำเดือนมากขึ้นทุกปี <b>มีบุตรยาก</b> และ urine ปกติ",
"E":"Myoma กดกระเพาะปัสสาวะทำให้<b>ปัสสาวะบ่อยหรือลำบาก</b> รุ่นพี่จดว่า difficulty ≠ dysuria — จะถูกถ้าเป็นหญิง 42 ปี ประจำเดือนมากเป็นก้อน มดลูกโต 16 สัปดาห์ ปัสสาวะบ่อยแต่<b>ไม่แสบ</b>"},
trap="ข้อสอบนรีเวชทำให้อยากตอบโรคมดลูกหรือรังไข่ และ myoma ก็ทำให้ปัสสาวะบ่อย — ให้ใช้ <b>dysuria เป็นตัวตัดสิน</b> ก้อนที่กดทำให้<b>บ่อยหรือเบ่งยาก</b> แต่ไม่ทำให้แสบขัด",
summary=[
"Acute cystitis = <b>dysuria + frequency/urgency ± suprapubic pain</b> โดยไม่มีไข้หรือปวดเอว",
"เชื้อหลัก <b><i>E. coli</i> 75–95%</b> รองลงมา <i>S. saprophyticus</i>, <i>Klebsiella</i>, <i>Proteus</i>",
"UA: <b>pyuria, leukocyte esterase, nitrite</b> · เพาะเชื้อเมื่อซับซ้อน เป็นซ้ำ ตั้งครรภ์ หรือไม่ตอบสนองยา",
"ยาแรก: <b>nitrofurantoin 100 mg วันละ 2 ครั้ง 5 วัน</b> หรือ fosfomycin 3 g ครั้งเดียว เลี่ยง fluoroquinolone",
"<b>ไข้ ปวดเอว CVA tenderness</b> → pyelonephritis ไม่ใช้ nitrofurantoin",
"Dysuria ร่วมกับ<b>ตกขาวหรือคัน</b> → คิดถึง vaginitis, urethritis จาก GC/CT และ herpes",
"เป็นซ้ำ <b>≥2 ครั้งใน 6 เดือน หรือ ≥3 ครั้งใน 1 ปี</b> → ปรับพฤติกรรม พิจารณายาป้องกัน และ vaginal estrogen ในวัยหมดระดู"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่อธิบายตรงกันว่า myoma ให้ <b>\"difficulty of urination ≠ dysuria\"</b> ในผู้ป่วยจริงวัยนี้ควรถามตกขาวและทำ UPT ก่อนเลือกยา ช้อย B, C เติมเข้ามา",
mnemonic="<b>\"แสบ + บ่อย + ปวดหัวหน่าว = Cystitis · บ่อยแต่ไม่แสบ = ก้อนกด\"</b>",
guide="ACOG Clinical Consensus No. 4 (2023) — Urinary tract infections in pregnant individuals (สำหรับรายตั้งครรภ์); Berek & Novak's Gynecology 17th ed. (2025); Williams Gynecology 4th ed. (2020)",
variants=[
"หญิง 30 ปี ปัสสาวะแสบ ไข้ 39 °C เคาะเอวเจ็บ → <b>acute pyelonephritis</b>",
"หญิงครรภ์ไม่มีอาการ urine culture พบ E. coli ≥10⁵ CFU/mL → <b>รักษา asymptomatic bacteriuria</b>",
"หญิงปวดกระเพาะปัสสาวะเรื้อรัง ดีขึ้นหลังปัสสาวะ เพาะเชื้อลบซ้ำ ๆ → <b>bladder pain syndrome</b>",
"หญิง 21 ปี ปัสสาวะแสบ pyuria แต่เพาะเชื้อไม่ขึ้น มีคู่ใหม่ → <b>NAAT หา chlamydia/gonorrhea</b>"])
R('SI133|Ro407|44',
rec='ตัวพิมพ์: "44. 30 กว่าๆ present with suprapubic pain, pain when urination and increase frequency. What is most likely diagnosis" · ช้อยที่จดได้: 1.Myoma · 2.Acute cystitis · 3.Ovarian cyst · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดียวกัน พร้อมคำอธิบายทุกช้อย · "1.Myoma -&gt; มักจะมีอาการพวก HMB, Pelvic pain ถ้ามี pressure symptoms มักมาด้วย Urinary frequency, urinary incontinence, difficulty of urination, hydronephrosis, constipation" · <b>"2.Acute cystitis -&gt; มักมาด้วยอาการ dysuria, burning sensation while urinating, frequent urge to urinate, suprapubic pain ได้"</b> (ตัวแดง = คำตอบ) · "3.Ovarian cyst -&gt; มัก pelvic pain, unilateral pain, ไม่ได้ทำให้ dysuria หรือ frequency" · ลายมือเขียว: ขีดเส้นใต้ "difficulty of urination" เขียน "≠ dysuria"')
T('SI133|Ro407|44',['Pelvic pain & endometriosis'])
save('A9_3')
