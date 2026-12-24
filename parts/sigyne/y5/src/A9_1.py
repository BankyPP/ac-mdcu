import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
F('SI133|Ro404|15',
interp="หญิง 20 ปี คัน vulva และตกขาวมาก wet preparation พบ <b>WBC เด่น + เชื้อเคลื่อนไหวแบบกระตุก (jerky)</b> และมี clue cell บางส่วน → ถามการวินิจฉัย ต้องเลือกว่าสิ่งใดจำเพาะกว่ากัน",
why="<i>Trichomonas vaginalis</i> เป็น protozoa มี flagella ด้านหน้า 4 เส้นและเส้นที่ 5 แนบ undulating membrane จึง<b>ว่ายแบบกระตุก</b> ในน้ำเกลืออุ่นสด ๆ เห็นตัวที่เคลื่อนไหวเพียงตัวเดียวก็วินิจฉัยได้ เชื้อทำลาย squamous epithelium และดึง neutrophil เข้ามา ทำให้ <b>WBC มากกว่า epithelial cell</b> คัน และตกขาวมาก ส่วน clue cell มาจาก anaerobe ที่เพิ่มขึ้นเมื่อ <b>pH &gt;4.5</b> จึงพบร่วมกันได้บ่อย แต่ BV อย่างเดียวไม่มี WBC เด่น",
tail="ไฟล์เฉลย trichomoniasis ตรงกับรุ่นพี่ที่ไฮไลต์ <b>\"Trichomoniasis\"</b>",
wrong={
"B":"BV เป็น<b>เชื้อเสียสมดุลที่ไม่มีการอักเสบ</b> ตกขาวเทาบางเหม็นคาว ไม่ค่อยคัน WBC น้อย และไม่มีเชื้อว่ายกระตุก — จะถูกถ้าเป็นหญิง 28 ปี ตกขาวเทา pH 5 whiff test บวก <b>clue cell 40%</b> และ WBC น้อย",
"C":"Gonorrhea ทำให้เกิด <b>mucopurulent cervicitis</b> เห็นหนองจาก cervical os และ gram-negative diplococci ใน neutrophil เชื้อไม่ว่ายใน wet smear — จะถูกถ้าเป็นหญิง 22 ปี หนองออกจาก cervix และ <b>NAAT พบ N. gonorrhoeae</b>",
"D":"Chlamydia เป็นเชื้อในเซลล์ มองไม่เห็นใน wet smear ส่วนใหญ่<b>ไม่มีอาการ</b>หรือมี cervix เลือดออกง่าย ไม่ค่อยคัน — จะถูกถ้าเป็นหญิง 20 ปี เลือดออกหลังร่วมเพศ cervix เปื่อยแดง และ <b>NAAT chlamydia บวก</b>",
"E":"Candida ทำให้คันมากเหมือนกัน แต่ตกขาว<b>ข้นเป็นก้อนคล้ายนมบูด</b> pH ≤4.5 และเห็นเชื้อราไม่ใช่ตัวว่าย — จะถูกถ้าเป็นหญิง 25 ปี หลังกิน amoxicillin คันมาก และ KOH พบ <b>budding yeast กับ pseudohyphae</b>"},
trap="เห็น <b>clue cell</b> แล้วตอบ BV ทันที — clue cell พบร่วมใน trichomoniasis ได้ แต่ <b>เชื้อว่ายกระตุก</b>ไม่พบใน BV ให้ใช้สิ่งที่จำเพาะที่สุดตัดสิน แล้วใช้ <b>WBC เด่น</b> ยืนยันว่ามีการอักเสบ",
summary=[
"ตัวว่ายแบบ <b>jerky ใน wet smear</b> = trichomoniasis เห็นตัวเดียวก็วินิจฉัยได้ (ความจำเพาะเกือบ 100%)",
"Wet smear <b>ไวเพียงราวครึ่งหนึ่ง</b> และลดลงเร็วเมื่อ slide เย็นหรือแห้ง ผลลบแต่ยังสงสัย → <b>NAAT</b>",
"อาการ: ตกขาวเหลืองเขียว <b>เป็นฟอง</b> คัน แสบ dysuria · strawberry cervix เห็นด้วยตาเปล่าเพียงราว 2%",
"pH <b>&gt;4.5</b> ทั้ง BV และ trichomoniasis แยกกันด้วย <b>WBC และตัวเชื้อ</b>",
"รักษาหญิง: <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b> (CDC 2021) ซึ่งครอบคลุม BV ที่พบร่วมด้วย",
"RTCOG 2565 ให้ใช้ <b>2 g ครั้งเดียว</b>หรือ 400–500 mg วันละ 2 ครั้ง 5–7 วันได้",
"<b>รักษาคู่นอนทุกราย</b> งดเพศสัมพันธ์จนครบยา ตรวจ STI อื่นและ HIV และตรวจซ้ำที่ 3 เดือน"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ไฮไลต์ตรงกัน และใส่วงเล็บสีแดงคร่อม \"some clue cells\" ว่าเป็นตัวลวง ในเวชปฏิบัติถ้าเข้าเกณฑ์ BV ด้วยก็เขียนวินิจฉัยได้ <b>ทั้งสองโรค</b> และ metronidazole 7 วันรักษาได้ทั้งคู่",
mnemonic="<b>\"ตัวว่ายชนะ clue cell — Jerky = Trich\"</b>",
guide="RTCOG GY 65-024 การรักษาระดูขาวผิดปกติในสตรีวัยเจริญพันธุ์ (2565); CDC STI Treatment Guidelines 2021 — Trichomoniasis; Berek & Novak's Gynecology 17th ed. (2025)",
variants=[
"หญิง 30 ปี ตกขาวเทาเหม็นคาว pH 5 clue cell 50% WBC น้อย ไม่มีตัวว่าย → <b>bacterial vaginosis</b>",
"หญิง 24 ปี ตกขาวเขียวเป็นฟอง wet smear ลบ ส่งตรวจอะไรต่อ → <b>NAAT for T. vaginalis</b>",
"หญิง trichomoniasis กลับมาเป็นซ้ำใน 1 เดือน สามียังไม่ได้ยา → <b>reinfection จากคู่นอน</b>",
"ชายคู่นอนของหญิง trichomoniasis ไม่มีอาการ → <b>metronidazole 2 g ครั้งเดียว</b>"])
R('SI133|Ro404|15',
rec='ตัวพิมพ์: "34. 20F" · "Pruritus vulva(?) and profuse vaginal discharge" · "Wet preparation: Prominent WBC, few jerky movement organisms, some clue cells" · "Dx" · ช้อย: Trichomoniasis · Bacterial vaginosis · Gonococal · Chlamydial cervicitis · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "15. Pruritus vulva(?) and profuse vaginal discharge" (เลขข้อมีวงกลมเขียว) · "Wet preparation: Prominent WBC, few jerky movement organisms, some clue cells" · ไฮไลต์เหลืองอ่อนที่ "Pruritus vulva", "vaginal discharge", "WBC", "jerky movement organisms" · ปากกาแดงใส่เครื่องหมายคำพูดคร่อม "jerky movement organisms" และวงเล็บคร่อม "some clue cells" · Dx: <b>Trichomoniasis</b> (ไฮไลต์เหลือง = คำตอบ) · Bacterial vaginosis · Gonococal · Chlamydial cervicitis')

F('SI133|Ro407|24',
interp="หญิงมีตกขาวผิดปกติ wet smear พบ<b>เชื้อเคลื่อนไหวแบบ jerky</b> กับ <b>clue cell เพียงเล็กน้อย</b> → ถามการวินิจฉัย โดยต้องตัดสินระหว่างตัวเชื้อที่เห็นตรง ๆ กับ clue cell ที่ยังไม่ถึงเกณฑ์",
why="การเห็น trophozoite ของ <i>T. vaginalis</i> <b>ว่ายกระตุก</b>คือการเห็นเชื้อก่อโรคโดยตรง จึงวินิจฉัย TV ได้ทันทีโดยไม่ต้องครบเกณฑ์อื่น ต่างจาก BV ที่ต้องใช้ <b>Amsel 3 ใน 4 ข้อ</b> และ clue cell ต้องมี <b>≥20%</b> ของ epithelial cell คำว่า few จึงยังไม่ถึงเกณฑ์ ที่พบ clue cell ปนได้เพราะ TV ทำให้ lactobacilli ลดลง pH สูงขึ้น และ anaerobe โตตาม",
tail="ไฟล์เฉลย trichomoniasis ตรงกับรุ่นพี่ที่ตีกรอบแดง <b>\"2.TV\"</b> และแปะสไลด์ที่จดว่า <b>\"T. vaginalis วิ่ง = jerky\"</b>",
wrong={
"A":"BV ต้องเข้า Amsel ≥3 ใน 4 ข้อ โดย <b>clue cell ≥20%</b> และเชื้อใน BV ไม่ว่ายกระตุกให้เห็น — จะถูกถ้าเป็นหญิง 32 ปี ตกขาวเทาเนียน เหม็นคาวหลังร่วมเพศ <b>pH 5.5 whiff บวก</b> และ clue cell 60%",
"C":"VVC วินิจฉัยจาก <b>budding yeast หรือ pseudohyphae</b> ซึ่งไม่เคลื่อนที่ pH ปกติ และไม่เกี่ยวกับ clue cell — จะถูกถ้าเป็นหญิงเบาหวาน 40 ปี คันมาก ตกขาวเป็นก้อนขาว และ <b>KOH พบ pseudohyphae</b>",
"D":"Gonorrhea ติดที่ <b>endocervix</b> ไม่ใช่เยื่อบุช่องคลอด ตรวจจาก Gram stain, culture หรือ NAAT ไม่เห็นตัวว่ายใน wet smear — จะถูกถ้าเป็นหญิง 21 ปี หนองจาก os และย้อมพบ <b>intracellular gram-negative diplococci</b>",
"E":"Atrophic vaginitis เกิดจากขาด estrogen เห็น <b>parabasal cell กับ WBC</b> และ lactobacilli หาย แต่ไม่มีเชื้อที่ว่าย — จะถูกถ้าเป็นหญิง 62 ปี ช่องคลอดแห้งแสบ เยื่อบุซีดบาง และพบ <b>parabasal cell เด่น</b>"},
trap="จำว่า clue cell = BV แล้วข้ามคำว่า <b>few</b> กับ <b>jerky movement</b> — ให้ถามก่อนว่ามีตัวเชื้อที่จำเพาะไหม ถ้ามีให้ตอบโรคนั้น แล้วจึงนับ clue cell ว่าถึง <b>20%</b> หรือไม่",
summary=[
"<b>Jerky/twitching motility</b> คือคำเฉพาะของ <i>Trichomonas vaginalis</i> ในข้อสอบตกขาว",
"Amsel (3 ใน 4): ตกขาวเทาขาวเนียน · <b>pH &gt;4.5</b> · whiff test บวกหลังหยด 10% KOH · <b>clue cell ≥20%</b>",
"Clue cell = epithelial cell ที่<b>ขอบขรุขระเพราะแบคทีเรียเกาะ</b> ไม่ใช่เซลล์อักเสบ",
"<i>T. vaginalis</i> ขนาด <b>10–20 µm</b> ใกล้เคียงหรือใหญ่กว่า WBC เล็กน้อย อยู่ใน<b>คนเท่านั้น</b>",
"ติดต่อทาง<b>เพศสัมพันธ์แทบทั้งหมด</b> จึงต้องรักษาคู่นอนพร้อมกันและตรวจ STI อื่น",
"ยาหลัก <b>metronidazole หรือ tinidazole</b> แบบกิน ยาสอดช่องคลอดไม่พอเพราะเชื้ออยู่ใน urethra และ gland ด้วย",
"pH อ่านผิดได้ถ้าปน<b>เลือด อสุจิ หรือน้ำคร่ำ</b> จึงเก็บจากผนังด้านข้างของช่องคลอด"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ตีกรอบ TV ตรงกัน สไลด์ที่แปะจดว่า clue cell &gt;20% จึงวินิจฉัย BV ได้เลย ซึ่ง <b>\"few\" ยังไม่ถึง</b> ช้อย D และ E เป็นช้อยที่เติมเพราะ rotate จำได้เพียง 3 ช้อย",
mnemonic="<b>\"Few clue ไม่ใช่ BV — เห็นตัววิ่งคือ TV\"</b>",
guide="RTCOG GY 65-024 การรักษาระดูขาวผิดปกติในสตรีวัยเจริญพันธุ์ (2565); CDC STI Treatment Guidelines 2021 — Trichomoniasis, Bacterial vaginosis",
variants=[
"หญิง 27 ปี clue cell 35% pH 5 whiff บวก ไม่มีอาการคัน → <b>BV ให้ metronidazole 7 วัน</b>",
"หญิงตั้งครรภ์ 20 สัปดาห์ มีอาการ พบ trichomonad ว่าย → <b>metronidazole กินได้</b>",
"Slide ที่ทิ้งไว้ 1 ชม.ไม่พบตัวว่าย ทั้งที่ตกขาวเป็นฟอง → <b>ผลลบลวง ส่ง NAAT</b>",
"หญิงไม่มีอาการ Pap smear แบบเดิมรายงานพบ trichomonad → <b>ยืนยันด้วย wet smear/NAAT ก่อนรักษา</b>"])
R('SI133|Ro407|24',
rec='ตัวพิมพ์: "24. Woman with abnormal vaginal discharge. Wet smear show organism with jerky movement and few clue cell. What is diagnosis" · ช้อยที่จดได้: 1.BV · 2.TV · 3.VVC · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดียวกัน (ตัวแดงที่ "organism with jerky movement" และ "few clue cell") · ช้อย 1.BV · <b>2.TV</b> (กรอบแดง = คำตอบ) · 3.VVC · รูปซ้าย: สไลด์ "Vaginal Trichomoniasis" — เชื้อ Trichomonas vaginalis ขนาดใกล้เคียงเม็ดเลือดขาวคือ 10-20 µm มี flagellum ออกมาจาก anterior kinetosomal complex และ flagellum เส้นที่ 5 · ตรวจพบปากมดลูกแดงลักษณะอักเสบ อาจมีจุดสีแดงร่วมด้วย (Strawberry cervix) · Wet smear: T. vaginalis วิ่ง · ลายมือบนสไลด์: "STI" · "ติดต่อ; sex only, ในคน only" (กรอบแดง บรรทัดล่าง [อ่านไม่ออก]) · "asymmetry เลย jerky movement" · "= jerky" · "Pap smear / Gram stain" · "discharge บาง, สีเขียว, คันมาก" · ลูกศรแดงชี้ที่ jerky · รูปขวา: สไลด์ "Bacterial vaginosis (BV)" Amsel\'s criteria มี 3 ใน 4 ข้อต่อไปนี้ — Thin homogeneous whitish discharge · Fishy odor of vaginal secretion (amine test or whiff test) · Clue cells from wet preparation, gram stain, or Pap smear · pH &gt; 4.5 พร้อมภาพ clue cells · ลายมือ: "Bedside Dx" · "grayish /" · "10% KOH หยด จะกลิ่นชัด" · "แม้เจอตัวเดียว" · "(ใช้ไม่ได้ถ้า blood, amniotic fluid ปน)" · "Cell จะขรุขระ" · ในกรอบ "หรือ clue cells &gt;20% → ไม่ดูข้ออื่น, Dx เลย" (ลูกศรแดงชี้)')

F('SI133|Ro406|5',
interp="Wet smear พบเชื้อ<b>เคลื่อนไหวแบบ jerky</b> = <i>Trichomonas vaginalis</i> → ถามข้อความที่<b>ไม่ถูกต้อง</b> ต้องรู้ทั้งขนาดเชื้อ อาการ การติดต่อ และการรักษา",
why="<i>T. vaginalis</i> เป็น protozoa รูปคล้ายลูกแพร์ ยาวราว <b>10–20 µm</b> ส่วน neutrophil บน wet smear ราว 10–15 µm เชื้อจึง<b>ใกล้เคียงหรือใหญ่กว่า WBC เล็กน้อย</b> ไม่ใช่เล็กกว่า เมื่อหยุดว่ายจึงดูคล้าย WBC จนอ่านพลาด ต้องหา flagella หรือการเคลื่อนไหวขณะ slide ยังสด เชื้อนี้อยู่ในคนเท่านั้น ไม่มีระยะ cyst จึงติดต่อผ่าน<b>เพศสัมพันธ์แทบทั้งหมด</b> และรักษาด้วย nitroimidazole แบบกิน",
tail="ไฟล์เฉลย C ตรงกับรุ่นพี่ที่กากบาท \"smaller\" แล้วเขียนแก้ว่า <b>\"ใหญ่กว่า\"</b>",
wrong={
"A":"ข้อความถูก: เมื่อมีอาการ ภาพคลาสสิกคือ<b>ตกขาวเป็นฟองเหลืองเขียว</b> คัน แสบ และ dysuria ฟองเกิดจากแก๊สที่เชื้อสร้าง แต่พบครบทุกอย่างเพียงบางราย",
"B":"ข้อความถูก: ยาหลักคือ <b>metronidazole</b> แบบกิน (หญิง 500 mg วันละ 2 ครั้ง 7 วัน) หรือ tinidazole 2 g ครั้งเดียว และต้องรักษาคู่นอนพร้อมกันเพื่อกันติดซ้ำ",
"D":"ข้อความนี้ก็ไม่ตรงข้อมูล CDC เพราะผู้ติดเชื้อราว <b>70–85% ไม่มีอาการหรือมีน้อย</b> แต่รุ่นพี่ติ๊กว่าถูก — จะถูกถ้าดูเฉพาะหญิงที่<b>มาคลินิกด้วยตกขาวเป็นฟอง</b> ซึ่งเป็นกลุ่มที่มีอาการอยู่แล้ว ไม่ใช่ผู้ติดเชื้อทั้งหมด",
"E":"ข้อความถูก: ในผู้ใหญ่ติดผ่าน<b>เพศสัมพันธ์แทบทั้งหมด</b> การติดผ่านของเปียกแทบไม่พบ คำว่า only เกินไปเล็กน้อย เพราะทารกแรกเกิดหญิงติดจาก<b>ช่องคลอดมารดา</b>ได้"},
trap="ช้อย <b>\"Most infections are symptomatic\"</b> ก็ผิดตามข้อมูลปัจจุบัน จึงลังเลระหว่าง C กับ D — ขนาดเชื้อเป็น<b>ค่าคงที่ที่สไลด์สอนตรง ๆ</b> และเป็นข้อที่รุ่นพี่ตอบ จึงเลือก C ในข้อสอบแบบนี้",
summary=[
"ขนาด <i>T. vaginalis</i> <b>10–20 µm ใกล้เคียงหรือใหญ่กว่า WBC เล็กน้อย</b> เล็กกว่า squamous epithelial cell",
"มี flagella ด้านหน้า 4 เส้น เส้นที่ 5 แนบ <b>undulating membrane</b> และมี axostyle โผล่ด้านท้าย",
"มีแต่ระยะ <b>trophozoite ไม่มี cyst</b> จึงทนนอกร่างกายได้ไม่นาน",
"ผู้ติดเชื้อ <b>70–85% ไม่มีอาการหรือมีน้อย</b> และเชื้ออยู่ได้นานเป็นเดือนถึงปี",
"ตรวจ: wet smear ทำได้เร็วแต่ไวต่ำ · <b>NAAT ไวที่สุด</b> · culture ใช้เมื่อสงสัยดื้อยา",
"เพิ่มความเสี่ยง<b>ติดและแพร่ HIV</b> และสัมพันธ์กับ preterm birth, PROM ในหญิงตั้งครรภ์",
"รักษาคู่นอน งดเพศสัมพันธ์จนหาย และ<b>ตรวจซ้ำภายใน 3 เดือน</b>ในหญิงที่ยังมีเพศสัมพันธ์"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลาง</b> — คีย์รุ่นพี่และสไลด์สนับสนุน แต่ <b>D ก็เป็นข้อความผิด</b>ตาม CDC 2021 ข้อนี้จึงมีคำตอบได้มากกว่าหนึ่ง ให้จำข้อเท็จจริงทั้งสอง ส่วนช้อย B เป็นช้อยที่เติมเข้ามา",
mnemonic="<b>\"Trich ตัวโต 10–20 µm — ไม่เล็กกว่า WBC และส่วนใหญ่เงียบ\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Trichomoniasis; RTCOG GY 65-024 (2565); Williams Gynecology 4th ed. (2020) — Gynecologic infection",
variants=[
"ชาย 30 ปี คู่นอนเป็น trichomoniasis ตนเองไม่มีอาการ → <b>รักษาเลย เพราะส่วนใหญ่ไม่มีอาการ</b>",
"หญิงกิน metronidazole ครบและไม่มีเพศสัมพันธ์ซ้ำ ยังพบเชื้อ → <b>สงสัย metronidazole resistance</b>",
"เด็กหญิง 8 ปีตรวจพบ <i>T. vaginalis</i> → <b>ประเมินการล่วงละเมิดทางเพศ</b>",
"หญิง HIV ที่เพิ่งเริ่มดูแล ไม่มีตกขาว ควรคัดกรองอะไร → <b>trichomonas ปีละครั้ง</b>"])
R('SI133|Ro406|5',
rec='ตัวพิมพ์: "5. Wet smear : jerky movement organism, which statement is incorrect" · ช้อย: 1.common symptoms is frothy discharge and itchy vaginal · 2. Mostly symptomatic · 3. Only transmission is sexual contact · 4. Trichomonas is smaller than WBC · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน (เลขข้อมีวงกลมเขียว ขีดเส้นใต้ "jerky movement organism, which statement is incorrect" และมีกากบาทใต้ "is incorrect") · ลายมือ: เครื่องหมายถูกที่ช้อย 1, 2, 3 · ช้อย <b>4. Trichomonas is smaller than WBC</b> มีรอยขีดทับเลขข้อและกากบาทใหญ่ที่ "smaller" = คำตอบ · ลายมือแดงเหนือ smaller: "ใหญ่กว่า" (คำก่อนหน้าถูกขีดฆ่า) · ลายมือข้างรูป: "TV" ลูกศรไป "ในคน only" และ "SI only" · รูปที่แปะ: สไลด์ "Vaginal Trichomoniasis" ภาพเชื้อย้อมสีและภาพวาดโครงสร้าง ข้อความเล็ก อ่านได้บางส่วน: เชื้อ Trichomonas vaginalis … µm · flagellum … anterior kinetosomal complex · flagellum เส้นที่ 5 · undulating membranes · axostyle · jerky movement · binary fission · facultative anaerobe · phagocytosis ส่วนอื่น [อ่านไม่ออก]')

F('SI133|Ro406|11',
interp="แผลที่อวัยวะเพศ<b>เจ็บและเป็นซ้ำ 6 ครั้งใน 1 ปี</b> = recurrent genital herpes ที่เป็นบ่อย → ถามสิ่งที่<b>กังวลน้อยที่สุด</b> ต้องรู้ว่าการดูแลเน้นยา คู่นอน และคุณภาพชีวิต",
why="HSV หลบใน <b>sacral ganglia</b> แล้วกำเริบซ้ำ แผลรอบหลังเล็ก ตื้น หายเองใน<b>ราว 5–10 วัน</b>โดยไม่เป็นแผลเป็น จึงแทบไม่ต้องทำแผลมากกว่าล้างให้สะอาดและแห้ง สิ่งที่เปลี่ยนผลลัพธ์คือ <b>suppressive antiviral ทุกวัน</b>เมื่อเป็น ≥6 ครั้ง/ปี ซึ่งลดการกำเริบ 70–80% การคุยเรื่องแพร่เชื้อแม้ไม่มีแผล และการดูแลใจ",
tail="ไฟล์เฉลย A แต่รุ่นพี่<b>วงแดงที่ \"Vaginal health\"</b> และเขียนว่า <b>\"HSV เป็นโรคที่ external genitalia ไม่เกี่ยวโดยตรงกับช่องคลอด\"</b>",
wrong={
"B":"เป็นซ้ำ 6 ครั้ง/ปีทำให้<b>เจ็บ กังวล อับอาย และกระทบเพศสัมพันธ์</b> การดูแลใจจึงเป็นแกนของ counseling — จะถูกถ้าเป็นหญิง 30 ปี แผลเริมครั้งแรก<b>ปัสสาวะไม่ออก</b> ที่ต้องแก้ retention ก่อนเรื่องสุขภาวะทั่วไป",
"C":"รอยโรคส่วนใหญ่อยู่ที่ vulva แต่ HSV ขึ้นที่<b>ช่องคลอดและ cervix</b> ได้ และหญิงมีแผลควรตรวจ STI ร่วม — จะถูกถ้าเป็นหญิงที่แผลจำกัดที่<b>ต้นขาและก้น</b> ตรวจ speculum ช่องคลอดกับ cervix ปกติ และผล STI อื่นลบ",
"D":"≥6 ครั้ง/ปีเป็นกลุ่มที่ได้ประโยชน์ชัดจาก <b>suppressive therapy</b> จึงเป็นเรื่องสำคัญที่สุด — จะถูกถ้าเป็นหญิงภูมิคุ้มกันปกติ กำเริบ <b>1 ครั้งใน 3 ปี</b> แผลใกล้หายแล้ว และไม่ต้องการกินยา",
"E":"คู่นอนติดได้จาก <b>asymptomatic shedding</b> จึงต้องแจ้งโรค ใช้ถุงยาง และงดเพศสัมพันธ์เมื่อมีแผลหรืออาการนำ — จะถูกถ้าเป็นหญิงที่<b>ไม่มีคู่นอนและไม่มีเพศสัมพันธ์</b>มานานหลายปี"},
trap="คำว่า <b>\"dirty ulcer\"</b> ชวนคิดถึง chancroid แล้วให้น้ำหนักกับการทำแผล — คำชี้โรคคือ <b>\"recurrent 6 times\"</b> เพราะ chancroid ไม่กลับเป็นซ้ำเป็นรอบแบบนี้ จึงใช้กรอบดูแลของ recurrent HSV",
summary=[
"แผลเจ็บที่<b>กำเริบซ้ำตำแหน่งเดิม</b> = genital herpes ส่วนใหญ่เป็น HSV-2 ซึ่งกำเริบบ่อยกว่า HSV-1",
"<b>≥6 ครั้ง/ปี</b> → suppressive therapy เช่น acyclovir 400 mg วันละ 2 ครั้ง หรือ valacyclovir 500 mg–1 g วันละครั้ง",
"Suppressive therapy ลดการกำเริบ <b>70–80%</b> และ<b>ทบทวนความจำเป็นทุกปี</b>",
"Episodic therapy ต้องเริ่ม<b>ภายใน 1 วัน</b>ของรอยโรคหรือช่วงมีอาการนำ (คัน เสียว ชา)",
"Valacyclovir 500 mg/วันลดการแพร่สู่คู่นอนต่างเพศที่ยังไม่ติด<b>ราวครึ่งหนึ่ง</b> ใช้ร่วมกับถุงยาง",
"กำเริบบ่อยหรือแผลใหญ่ผิดปกติ → <b>ตรวจ HIV</b> และคิดถึง HSV ดื้อ acyclovir",
"ตั้งครรภ์ที่มีประวัติเริม: ให้ acyclovir ตั้งแต่ <b>36 สัปดาห์</b> และผ่าคลอดเมื่อมีแผลหรืออาการนำตอนเจ็บครรภ์"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจต่ำ</b> — คีย์รุ่นพี่ของ rotate นี้เลือก <b>Vaginal health</b> และติ๊กถูกที่ wound care ซึ่งมีเหตุผลเพราะรอยโรคอยู่ภายนอก guideline ไม่ได้จัดลำดับสองข้อนี้ แต่ยืนยันว่ายา คู่นอน และจิตใจสำคัญแน่นอน",
mnemonic="<b>\"เริม 6 ครั้ง/ปี = ยากด + คู่นอน + ใจ — แผลหายเอง\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Genital herpes; ACOG Practice Bulletin 220 (2020) — Genital herpes in pregnancy; Berek & Novak's Gynecology 17th ed. (2025)",
variants=[
"หญิง 35 ปี เริมกำเริบ 8 ครั้ง/ปี ขอวิธีลดการเป็นซ้ำ → <b>suppressive antiviral ทุกวัน</b>",
"หญิงเริมไม่มีแผลขณะนี้ ถามว่าแพร่เชื้อได้ไหม → <b>ได้ จาก asymptomatic shedding</b>",
"หญิง 28 ปี แผลก้นสกปรก ขอบรุ่ย เจ็บมาก + bubo ข้างเดียว ครั้งแรก → <b>chancroid</b>",
"หญิงครรภ์ 39 สัปดาห์ เจ็บครรภ์และมีแผลเริมที่ vulva → <b>cesarean delivery</b>"])
R('SI133|Ro406|11',
rec='ตัวพิมพ์: "11. ผญ recurrent painful, dirty genital ulcer 6 times in 1 year, what is LEAST to be concerned" · ช้อย: 1. General wellbeing · 2. Vaginal health · 3. Partner · 4. Wound care · 5. Antiviral drug · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน (เลขข้อมีวงกลมเขียว) · ไฮไลต์เขียวที่ "painful" และ "genital ulcer" · ไฮไลต์ส้มที่ "6 times in 1 year" · ขีดเส้นใต้ "LEAST" พร้อมกากบาท · ลายมือ: "HSV, chancroid" เหนือ genital ulcer · ลายมือที่ถูกขีดแดงทับ: "dirty ulcer [อ่านไม่ออก] chancroid" · "[อ่านไม่ออก]" · "STI อื่นๆ" · เครื่องหมายถูกดำที่ช้อย 1, 2, 3 และ 4 · รอยขีดดำทับเลข 5 (มีลูกศรจากข้อความที่ถูกขีดทิ้งมาที่ช้อย 5) · <b>วงกลมแดงที่เลข 2 Vaginal health</b> = คำตอบที่แก้ทีหลัง พร้อมตัวพิมพ์สีน้ำเงิน "HSVเป็นโรคที่ external genitalia ไม่เกี่ยวโดยตรงกับช่องคลอด"')
T('SI133|Ro404|15',['Vaginitis & STI'])
T('SI133|Ro407|24',['Vaginitis & STI'])
save('A9_1')
