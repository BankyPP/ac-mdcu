import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
K='SI133|Ro404|3'
F(K,
interp="แผลที่ labia <b>เป็น ๆ หาย ๆ 1 ปี</b> ครั้งล่าสุด 7 วันก่อนและ<b>หายแล้วเหลือรอยตื้น</b> → ถามยาที่เหมาะ ต้องวินิจฉัยจากแบบแผนการกลับเป็นซ้ำก่อน",
why="แผลตื้นที่<b>กลับมาซ้ำที่เดิมและหายเองในราว 1 สัปดาห์</b>เป็นธรรมชาติของ <b>recurrent genital herpes</b> เพราะ HSV แฝงใน sacral ganglia แล้วกำเริบเป็นระยะ โรคแผลอื่นไม่หายเร็วและไม่วนซ้ำแบบนี้ · ยาคือ <b>acyclovir</b> ซึ่งต้องถูก viral thymidine kinase เปลี่ยนก่อนจึงยับยั้ง DNA polymerase ได้ · แผลหายแล้วจึงคุยได้ 2 แบบ: <b>episodic</b> เริ่มกินภายใน 1 วันที่มีอาการครั้งหน้า หรือ <b>suppressive</b> 400 mg วันละ 2 ครั้งทุกวัน",
tail="ไฟล์เฉลย Acyclovir ตรงกับรุ่นพี่ที่ไฮไลต์และจดว่า <b>\"เป็น ๆ หาย ๆ\"</b> บ่งชี้ herpes genitalis",
wrong={
"A":"Benzathine penicillin G รักษา syphilis ซึ่งเป็น<b>แผลเดี่ยวขอบแข็ง ไม่เจ็บ</b> หายใน 3–6 สัปดาห์และไม่กลับมาที่เดิมเป็นรอบ ๆ — จะถูกถ้าเป็นหญิง 26 ปี แผลเดี่ยวไม่เจ็บ 2 สัปดาห์ และ <b>RPR 1:32 กับ treponemal test บวก</b>",
"C":"Doxycycline รักษา chlamydia, LGV และ granuloma inguinale ซึ่ง<b>ไม่ใช่แผลที่หายเองแล้ววนกลับ</b> ไม่มีฤทธิ์ต่อไวรัส — จะถูกถ้าเป็นหญิง 30 ปี ต่อมขาหนีบบวมเป็นหนองข้างเดียว และ <b>NAAT พบ C. trachomatis L2</b>",
"D":"Metronidazole ใช้กับ anaerobe และ protozoa ทำให้<b>ตกขาวผิดปกติ ไม่ใช่แผลที่ labia</b> — จะถูกถ้าเป็นหญิง 27 ปี ไม่มีแผล ตกขาวเหลืองเขียวเป็นฟอง และ wet smear พบ <b>trichomonads เคลื่อนไหว</b>",
"E":"Ceftriaxone ใช้กับหนองในและเป็นทางเลือกของ <b>chancroid</b> ซึ่งแผลลึก เจ็บ ก้นมีหนอง และไม่หายเองเป็นรอบ — จะถูกถ้าเป็นหญิง 24 ปี แผลลึกขอบรุ่ย 10 วัน <b>bubo เป็นหนอง</b> PCR พบ H. ducreyi"},
trap="เห็นว่าแผล<b>หายแล้ว</b>และไม่ได้เขียนว่าเจ็บ จึงคิดถึง chancre ที่หายเองแล้วตอบ penicillin — chancre หาย<b>ครั้งเดียวจบ</b> ส่วน<b>วนกลับหลายรอบใน 1 ปี</b> คือ HSV",
summary=[
"แผลตื้นที่อวัยวะเพศ <b>on-off หลายรอบ</b> = recurrent genital herpes ส่วนใหญ่จาก HSV-2",
"ก่อนแผลขึ้นมักมี <b>prodrome</b> แสบ ชา หรือคันที่เดิม 1–2 วัน เป็นจังหวะที่ดีที่สุดในการเริ่มยา",
"Episodic: <b>acyclovir 800 mg วันละ 2 ครั้ง 5 วัน</b> หรือ valacyclovir 500 mg วันละ 2 ครั้ง 3 วัน",
"Suppressive: <b>acyclovir 400 mg วันละ 2 ครั้ง</b> หรือ valacyclovir 500 mg–1 g วันละครั้ง",
"Suppressive ลดการกำเริบราว <b>70–80%</b> ในคนที่เป็นบ่อย; valacyclovir ลดการแพร่สู่คู่นอน",
"ช่วงไม่มีแผลตรวจด้วย <b>type-specific IgG</b> ได้; ไม่ใช้ HSV IgM และไม่คัดกรองคนทั่วไป",
"แจ้งว่า<b>แพร่ได้แม้ไม่มีแผล</b> งดร่วมเพศช่วงมีอาการ ใช้ถุงยาง และตรวจ syphilis/HIV"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ไฮไลต์ Acyclovir และแบบแผนกำเริบชัด · ที่ต้องเข้าใจคือ<b>แผลที่หายแล้วไม่ต้องรักษารอบนี้</b> ยามีบทบาทกับรอบหน้าหรือแบบกดโรค · ช้อย E แต่งเติมจากที่จดไว้ 4 ข้อ",
mnemonic="<b>\"หายแล้วมาใหม่ที่เดิม = Herpes · หายแล้วไปออกผื่น = Syphilis\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Genital Herpes; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิง 32 ปี recurrent herpes ปีละ 8 ครั้ง กระทบชีวิตคู่ → <b>suppressive acyclovir/valacyclovir ทุกวัน</b>",
"หญิงตั้งครรภ์เคยเป็น genital herpes ลดการกำเริบตอนคลอดอย่างไร → <b>acyclovir ตั้งแต่ 36 สัปดาห์</b>",
"หญิง 28 ปี เริ่มแสบที่เดิมก่อนแผลขึ้น → <b>เริ่ม episodic therapy ทันที</b>",
"Acyclovir ใช้ไม่ได้ผลในผู้ติด HIV เพราะ TK mutation → <b>foscarnet</b>"])
R(K,rec='ตัวพิมพ์: "3x. ผู้ป่วยหญิงพบ labia ulcer มาเป็นระยะเวลา 1 ปี มีแผลแบบ off and on โดยมี ulcer ล่าสุดเมื่อ 7 วันก่อนมาพบแพทย์ แพทย์ตรวจร่างกายพบร่องรอยของแผลที่หายแล้วเป็นแบบ superficial lesion ถามว่ายาอะไรเหมาะสม" · ช้อย: A. benzathine penicillin g · B. Acyclovir · C. Doxycycline · D. Metronidazole · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดิม (เลข 3 ไฮไลต์เขียว) · <b>B. Acyclovir (ไฮไลต์เหลือง = คำตอบ)</b> · ตัวแดง: "ลักษณะ เป็น ๆ หาย ๆ, เป็นมานาน 1 ปี, และ แผลผิวเผิน (superficial) → บ่งชี้ herpes genitalis (Herpes Simplex Virus; HSV) มากที่สุด" · "HSV มีลักษณะ recurrent ได้บ่อย และแผลมักตื้น เจ็บ มี crust หรือ erosions" · "แผลของซิฟิลิส (ที่ใช้ benzathine penicillin G) มักเป็น ulcer เดี่ยว ไม่เจ็บ หายไปเอง และไม่ได้กลับมาเป็นซ้ำบ่อยขนาดนี้" · "Doxycycline ใช้ใน chlamydia หรือ lymphogranuloma venereum แต่แผลจะลึกและมักเจ็บปวดมาก" · "Metronidazole ใช้ใน trichomoniasis หรือ BV, ไม่ใช่ ulcer"')

K='SI133|Ro404|16'
F(K,
interp="หญิง 30 ปี มีแผลที่ vulva 7 วัน ตรวจพบ<b>แผลตื้นเล็กหลายแผลที่เก่าแล้ว</b> และเป็น ๆ หาย ๆ 1 ปี → ถาม<b>การจัดการ</b> ซึ่งมีช้อยไม่ให้ยาอยู่ด้วย จึงต้องชั่งประโยชน์ของยาต้านไวรัส",
why="แผลเล็กตื้นหลายแผลและ<b>กำเริบเป็นรอบ</b>เข้ากับ <b>recurrent genital herpes</b> · รอบที่กำเริบมักหายเองใน 7–10 วัน ยาได้ผลดีที่สุดเมื่อเริ่ม<b>ภายใน 1 วันแรก</b> แต่คนที่เป็นซ้ำตลอดปียังได้ประโยชน์จาก <b>acyclovir</b> ทั้งจ่ายไว้กินเองเมื่อเริ่มมีอาการ และกินทุกวันเพื่อลดจำนวนครั้งกับการแพร่เชื้อ · ยา<b>ไม่กำจัดไวรัสที่แฝง</b>ใน ganglia หยุดแล้วจึงเป็นซ้ำได้ · ควร swab ส่ง PCR และตรวจ syphilis ด้วย",
tail="ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ไฮไลต์ Acyclovir และคำว่า <b>\"On and off for 1 year\"</b>",
wrong={
"A":"ไม่ให้ยาเลยพอรับได้ในรายที่กำเริบ<b>นาน ๆ ครั้งและเบามาก</b> แต่ที่นี่เป็นซ้ำตลอดปีและยังมีแผล จึงควรเสนอยาต้านไวรัส — จะถูกถ้าเป็นหญิง 30 ปี แผลถลอกเล็กจากการโกนขน <b>ครั้งเดียว PCR HSV ลบ</b> และกำลังหาย",
"B":"Benzathine penicillin G 2.4 MU เป็นยาของ syphilis ซึ่ง primary stage เป็น<b>แผลเดี่ยวแข็งไม่เจ็บ</b> ไม่ใช่แผลเล็กหลายแผลวนซ้ำ — จะถูกถ้าเป็นหญิง 30 ปี แผลเดี่ยวขอบแข็งที่ vulva 7 วัน และ <b>dark-field พบ Treponema</b>",
"D":"Metronidazole ไม่มีผลต่อไวรัส ใช้รักษา <b>BV กับ trichomoniasis</b> ซึ่งไม่ทำให้เกิดแผลที่ vulva — จะถูกถ้าเป็นหญิง 30 ปี ตกขาวเทาเหม็นคาว 7 วัน <b>pH 5 และ clue cell มาก</b> vulva ปกติ",
"E":"Doxycycline 21 วันใช้กับ <b>LGV</b> และเป็นทางเลือกของ syphilis เมื่อแพ้ penicillin แต่ไม่ออกฤทธิ์ต่อ HSV — จะถูกถ้าเป็นหญิง 30 ปี แผลเล็กที่หายเร็ว ตามด้วย <b>bubo ขาหนีบโตเจ็บ</b>ข้างเดียว"},
trap="เห็นคำว่า <b>old ulcer</b> และรู้ว่า herpes หายเอง จึงเลือก no medication — จริงที่รอบนี้ยาช่วยน้อย แต่คำว่า <b>on and off 1 year</b> ทำให้การจัดการต้องคลุมถึง<b>การกำเริบครั้งต่อไป</b>ด้วย",
summary=[
"Recurrent genital herpes มี 2 ทาง: <b>episodic</b> (กินเมื่อเริ่มกำเริบ) หรือ <b>suppressive</b> (กินทุกวัน)",
"Episodic ต้องเริ่ม<b>ภายใน 1 วันหลังแผลขึ้นหรือช่วง prodrome</b> จึงควรให้ยาติดบ้านไว้",
"เลือก suppressive เมื่อ<b>กำเริบบ่อย กังวลมาก หรือคู่นอนยังไม่ติดเชื้อ</b> แล้วทบทวนทุกปี",
"รอบซ้ำเบากว่าครั้งแรก: <b>แผลน้อย ข้างเดียว ไม่มีไข้</b> และหายใน 7–10 วัน",
"<b>HSV-2 กำเริบบ่อยกว่า HSV-1</b> จึงควรรู้ชนิดจาก PCR เพื่อบอกพยากรณ์โรคและเลือกแผนยา",
"<b>ยาทา acyclovir ได้ประโยชน์น้อยมาก</b> ไม่แนะนำ; ดูแลแผลด้วย sitz bath และยาแก้ปวดควบคู่กัน",
"แผลเรื้อรังไม่หายหรือรูปร่างแปลก → <b>biopsy</b> ตัดมะเร็ง vulva และตรวจ HIV"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลางถึงสูง</b> — คีย์รุ่นพี่ตอบ Acyclovir เช่นกัน ที่หักไว้เพราะแผลเก่าเกิน 1 วันแล้ว <b>ช้อย A จึงพอมีเหตุผลสำหรับรอบนี้</b> · ช้อยเดิมข้อ 6 คือ \"ผ่า\" ซึ่งเว็บไม่ได้ใส่",
mnemonic="<b>\"นาน ๆ ที = กินเมื่อเป็น · บ่อย ๆ = กินทุกวัน\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Genital Herpes; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections; Williams Gynecology 4th ed. (2020) — Gynecologic infection",
variants=[
"หญิง 26 ปี herpes ปีละครั้ง อาการเบา ต้องการยาเฉพาะตอนเป็น → <b>episodic valacyclovir 3 วัน</b>",
"หญิง 35 ปี HSV-2 สามีตรวจแล้วไม่ติดเชื้อ ลดการแพร่อย่างไร → <b>valacyclovir ทุกวัน + ถุงยาง</b>",
"หญิง 66 ปี แผลที่ vulva 3 เดือนไม่หาย ขอบนูนแข็ง → <b>punch biopsy</b>",
"หญิง 25 ปี แผลในปากและ vulva เจ็บซ้ำ ๆ PCR HSV ลบ ตาแดงอักเสบ → <b>Behçet disease</b>"])
R(K,rec='ตัวพิมพ์: "35. 30F · Vulva ulcer for 7 days · PE old small superficial ulcer on vulva · On and off for 1 year · Mx" · ช้อย: No medication · Benz Pen G · Acyclovir · Metronidazole · Doxycycline · ผ่า · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "16. Vulva ulcer for 7 days PE old small superficial ulcer on vulva On and off for 1 year Mx" (เลข 16 ไฮไลต์เขียว; ไฮไลต์เหลืองที่ small superficial ulcer on vulva และ On and off for 1 year) · 1.No medication · 2.Benz Pen G · <b>3.Acyclovir (ไฮไลต์เหลือง = คำตอบ)</b> · 4.Metronidazole · 5.Doxycycline · 6.ผ่า · ไม่มีคำอธิบายเพิ่ม')

K='SI133|Ro407|26'
F(K,
interp="แผลในช่องคลอดที่<b>เจ็บ</b>และ<b>กลับเป็นซ้ำ on-off 1 ปี</b> → ถามการรักษา ใช้ 2 คำนี้แยก: เจ็บเหลือ HSV กับ chancroid แล้วการเป็นซ้ำตัดสินว่าเป็นโรคใด",
why="แผลอวัยวะเพศที่<b>เจ็บ</b>มี 2 โรคหลักคือ <b>HSV</b> และ <b>H. ducreyi (chancroid)</b> ส่วน syphilis, LGV และ donovanosis มักไม่เจ็บ · chancroid เป็นแบคทีเรีย ให้ antibiotic แล้วหายขาด ไม่แฝงในร่างกาย ส่วน <b>HSV แฝงใน sacral dorsal root ganglia</b> จึงกำเริบซ้ำได้เป็นปี → รักษาด้วย <b>acyclovir</b> ยับยั้ง viral DNA polymerase ให้แผลหายเร็วและลดการปล่อยเชื้อ · chancroid ใช้ azithromycin 1 g ครั้งเดียวหรือ ceftriaxone 250 mg IM",
tail="ไฟล์เฉลย Acyclovir ตรงกับรุ่นพี่ที่วง painful แล้วเขียนมือว่า <b>\"HSV, H. ducreyi\"</b>",
wrong={
"A":"Metronidazole รักษา BV และ trichomoniasis ซึ่งเป็น<b>โรคตกขาว ไม่ทำให้เกิดแผลเจ็บ</b>วนซ้ำ — จะถูกถ้าเป็นหญิง 29 ปี ตกขาวเหม็นเป็นฟองพร้อมคัน และ<b>เห็นเชื้อกระตุกใน wet smear</b> โดยไม่มีแผล",
"C":"Penicillin G คือยาของ syphilis ซึ่งเป็นแผล<b>เดี่ยว ไม่เจ็บ ขอบแข็ง</b> ตรงข้ามกับแผลเจ็บที่กลับซ้ำ — จะถูกถ้าเป็นหญิง 31 ปี แผลที่ผนังช่องคลอด<b>ไม่เจ็บ ก้นสะอาด</b> ต่อมน้ำเหลืองโตไม่เจ็บ และ RPR บวก",
"D":"Ceftriaxone 250 mg IM รักษา <b>chancroid</b> ที่แผลเจ็บเหมือนกัน แต่ก้นแผลเป็นหนองเนื้อตายและไม่กำเริบเองเป็นปี — จะถูกถ้าเป็นหญิง 27 ปี <b>แผลลึกก้นสกปรกครั้งแรก</b> 1 สัปดาห์ และต่อมขาหนีบเป็นหนอง",
"E":"Doxycycline รักษา <b>LGV และ granuloma inguinale</b> ซึ่งแผลมักไม่เจ็บ ไม่ออกฤทธิ์ต่อไวรัส — จะถูกถ้าเป็นหญิง 33 ปี เคยมีแผลเล็กที่หายเอง แล้ว<b>ขาหนีบบวมเป็น bubo มี groove sign</b>"},
trap="จำได้ว่าแผลเจ็บคือ <b>chancroid</b> จึงเลือก ceftriaxone — ใช้คำที่สองช่วย: <b>recurrence 1 ปี</b> มีเฉพาะ HSV ที่แฝงในปมประสาท; chancroid พบน้อยมากในปัจจุบันและมักมีแผลลึกกับ bubo",
summary=[
"แผล<b>เจ็บ = 2H</b>: Herpes และ H. ducreyi; แผล<b>ไม่เจ็บ</b> = syphilis, LGV, donovanosis",
"เจ็บ + ตื้น หลายแผล เป็นซ้ำ → <b>HSV: acyclovir, valacyclovir, famciclovir</b> ลดอาการแต่ไม่กำจัดเชื้อ",
"เจ็บ + ลึก ก้นหนอง + bubo → <b>chancroid: azithromycin 1 g หรือ ceftriaxone 250 mg IM</b>",
"ไม่เจ็บ + เดี่ยว ขอบแข็ง → <b>primary syphilis: benzathine penicillin G 2.4 MU IM ครั้งเดียว</b>",
"Bubo + แผลหายเร็ว → <b>LGV: doxycycline 100 mg วันละ 2 ครั้ง 21 วัน</b>",
"แผลแดงสดเลือดออกง่าย → <b>donovanosis: azithromycin อย่างน้อย 3 สัปดาห์</b>จนแผลหาย",
"ตรวจทุกราย: <b>HSV PCR + syphilis serology + HIV</b> เพราะดูด้วยตาผิดได้บ่อย"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ทำตัวแดง Acyclovir และจับคู่ Penicillin G = syphilis, Ceftriaxone = chancroid ถูกต้อง · ช้อย E แต่งเติม · คำว่า <b>vaginal ulcer</b> พบน้อยกว่าที่ vulva แต่ HSV เกิดได้ทั้งสองที่",
mnemonic="<b>\"เจ็บ = 2H (HSV, H. ducreyi) · เป็นซ้ำ = H แรก\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Diseases Characterized by Genital, Anal, or Perianal Ulcers; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิง 25 ปี แผลลึกเจ็บก้นหนอง bubo แตก PCR HSV ลบ RPR ลบ → <b>azithromycin 1 g ครั้งเดียว</b>",
"หญิง 40 ปี แผลนูนแดงสดไม่เจ็บ ย้อม Giemsa พบ Donovan body → <b>azithromycin ≥3 สัปดาห์</b>",
"หญิง 23 ปี genital herpes ครั้งแรก กินยาได้ → <b>acyclovir 400 mg วันละ 3 ครั้ง 7–10 วัน</b>",
"หญิง 30 ปี genital herpes ซึม คอแข็ง ไข้สูง → <b>นอน รพ. ให้ acyclovir IV</b>"])
R(K,rec='ตัวพิมพ์: "26. Woman present with painful vaginal ulcer and has recurrence off and on for 1 year. What is appropriate treatment" · ช้อย: 1.Metronidazole · 2.Acyclovir · 3.Penicillin G · 4.Ceftriaxone · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดิม ขีดเส้นใต้ "painful vaginal ulcer" และ "recurrence off and on for 1 year" · ลายมือ (เขียว): วงคำว่า painful แล้วเขียน "HSV" และ "H. ducreyi" ขีดเส้นใต้ตัว H ทั้งสอง · 1. Metronidazole · <b>2. Acyclovir (ตัวแดง = คำตอบ)</b> · 3. Penicillin G -&gt; Syphilis · 4. Ceftriaxone -&gt; Chancroid · สไลด์ศิริราช Genital Ulcer (ตาราง): Painful – Herpes genitalis (กรอบแดง; Herpes simplex virus; Papule -&gt; Vesicle -&gt; small painful ulcer; Tzanck\'s smear, Ag detection (IF), viral isolation, nucleic acid) / Chancroid (Haemophilus ducreyi; Papule -&gt; painful ulcer with necrotic tissue; Gram stain, culture, nucleic acid) · Painless – Primary Syphilis (Treponema pallidum subsp. pallidum; hard chancre ± lymphadenopathy; dark-field microscope, antibody (T, NT), nucleic acid) / LGV (Chlamydia trachomatis serovars L1, L2, L3; early papule/pustule, small ulcers; late inguinal lymphadenopathy; nucleic acid, culture) / Granuloma inguinale (Donovanosis) (Klebsiella granulomatis; beefy-red ulcers with bleeding on contact, no lymphadenopathy; Giemsa staining, nucleic acid)')

K='SI133|Ro404|4'
F(K,
interp="ตกขาว<b>ขาวเนื้อเดียว ฟอง 1+ pH 5.5 WBC 0–1</b> แต่ผู้จดเขียน clue cell 0 → ถามการวินิจฉัย ต้องหาโรคที่ <b>pH สูงโดยไม่มีการอักเสบ</b> แล้วชั่งผลที่ขัดกัน",
why="เริ่มที่ <b>pH 5.5</b> ซึ่งเกินค่าปกติ 3.8–4.5 จึงไม่ใช่ตกขาวปกติและไม่เข้ากับ candidiasis · ต่อด้วย <b>WBC 0–1</b> แปลว่าเยื่อบุไม่อักเสบ → trichomoniasis กับหนองในไม่เข้า · เหลือ <b>bacterial vaginosis</b> ที่ lactobacilli ลดลงแล้ว anaerobe เพิ่ม ตกขาวจึงบางเนื้อเดียวและมีฟองเล็กน้อยได้ · จุดอ่อนคือ <b>clue cell 0</b> ทำให้ได้ Amsel เพียง 2 ใน 4 ต้องมี whiff บวกจึงครบ 3 ข้อ หรือยืนยันด้วย Gram stain (Nugent 7–10)",
tail="ไฟล์รวมเฉลย <b>Bacterial vaginosis</b> ส่วนคีย์รุ่นพี่ไฮไลต์ \"Normal\"",
wrong={
"A":"Normal discharge ไม่อักเสบและไม่มี clue cell เหมือนกัน แต่ต้องมี <b>pH 3.8–4.5</b> ค่า 5.5 จึงไม่เข้า เว้นแต่ปนเลือดหรือน้ำอสุจิ — จะถูกถ้าเป็นหญิง 24 ปี ตกขาวขาวใส ไม่เหม็น ไม่คัน <b>pH 4.0</b> และ lactobacilli เด่น",
"C":"Candidiasis ต้อง<b>คัน ตกขาวเป็นก้อน และ pH ≤4.5</b> ค่า 5.5 กับตกขาวเนื้อเดียวจึงไม่เข้า — จะถูกถ้าเป็นหญิง 26 ปี คันมาก ตกขาวเป็นก้อนเกาะผนัง pH 4.0 และ <b>KOH พบ pseudohyphae</b>",
"D":"Trichomoniasis ให้ฟองและ pH สูงได้ แต่เป็นโรคอักเสบ จึงมัก<b>มี WBC มาก</b>และเห็นเชื้อเคลื่อนไหว — จะถูกถ้าเป็นหญิง 30 ปี ตกขาวเขียวเป็นฟอง pH 6 <b>WBC 4+ และเชื้อกระตุก</b>",
"E":"Gonorrhea เป็น cervicitis ที่มี<b>หนองและ PMN จำนวนมาก</b> WBC 0–1 จึงไม่สนับสนุน และไม่ทำให้ตกขาวเนื้อเดียวเป็นฟอง — จะถูกถ้าเป็นหญิง 22 ปี หนองจาก os และ <b>NAAT N. gonorrhoeae บวก</b>"},
trap="เห็น <b>clue cell 0 กับ WBC 0–1</b> แล้วสรุปว่าปกติ โดยมองข้าม <b>pH 5.5</b> — ไม่อักเสบไม่ได้แปลว่าปกติ เพราะ BV ก็ไม่อักเสบ ส่วนฟอง 1+ ตัวเดียวก็ไม่พอให้ตอบ trichomoniasis",
summary=[
"<b>pH &gt;4.5 + WBC น้อย</b> → คิดถึง BV; pH &gt;4.5 + WBC มาก → trichomoniasis หรือ atrophic vaginitis",
"Amsel <b>≥3 ใน 4</b>: ตกขาวบางเนื้อเดียว, pH &gt;4.5, whiff บวก, clue cell &gt;20%",
"ได้ Amsel แค่ 2 ข้อ → ทำ <b>whiff test หรือ Gram stain (Nugent)</b> ก่อนสรุปว่าเป็นหรือไม่เป็น",
"ตกขาวปกติ: ไม่เหม็น ไม่คัน <b>pH 3.8–4.5</b> lactobacilli เด่น และ PMN:EC &lt;1",
"pH สูงลวง: <b>เลือด น้ำอสุจิ มูกปากมดลูก น้ำคร่ำ</b> และหลังหมดระดูที่ขาด estrogen",
"<b>ฟอง 1+ ไม่จำเพาะ</b> พบได้ทั้ง BV และ trichomoniasis ต้องแปลร่วมกับ WBC และเชื้อในกล้อง",
"BV ที่มีอาการ: <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b>; ไม่มีอาการไม่ต้องรักษา"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจปานกลาง</b> — คีย์รุ่นพี่ตอบ Normal เพราะไม่มีอาการเด่นและคิดว่า pH ขึ้นถึง 5.5 ได้ แต่ชุดผลนี้ตรงกับข้อ BV ของ SI128, 130, 131 · ที่ไม่เต็มเพราะ <b>clue cell 0</b> ทำให้ Amsel ไม่ครบ",
mnemonic="<b>\"pH สูง เม็ดขาวน้อย = BV · pH สูง เม็ดขาวมาก = Trich\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Bacterial Vaginosis; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections; Williams Gynecology 4th ed. (2020) — Gynecologic infection",
variants=[
"หญิง 24 ปี ตกขาวใสยืดได้ช่วงกลางรอบ ไม่คัน pH 4.2 → <b>physiologic discharge ไม่ต้องรักษา</b>",
"หญิง 29 ปี ตกขาวเทา pH 5.5 clue cell ไม่ชัด Nugent score 9 → <b>bacterial vaginosis</b>",
"หญิง 60 ปี ไม่มีอาการ pH 6 parabasal cell เด่น → <b>เปลี่ยนตามการขาด estrogen</b>",
"หญิง 27 ปี pH 5.5 ตรวจหลังร่วมเพศ 6 ชม. ไม่มีอาการ → <b>ตรวจซ้ำ เพราะน้ำอสุจิเป็นด่าง</b>"])
R(K,rec='ตัวพิมพ์: "9.pH 5.5 WBC 0-1 clue cell 0 whitish homogeneous discharge fronty +1 · What is diagnosis" · ช้อย: A. Normal · B. BV · C. Candida · D. (เว้นว่าง) · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "4.pH 5.5 WBC 0-1 clue cell 0 whitish homogeneous discharge frothy +1 · What is diagnosis" (เลข 4 ไฮไลต์เขียว) · ตัวแดง: "เนื่องจากข้อนี้ไม่มีอาการใดที่เข้ากับโรคใดเป็นพิเศษ จึงนึกถึง normal มากกว่า ซึ่งบางครั้งอาจมี pH เปลี่ยนแปลงถึง 5.5 ได้" · <b>A. Normal (ไฮไลต์เหลือง = คำตอบ)</b> · B. BV · C. Candida · D. (เว้นว่าง)')

K='SI133|Ro404|11'
F(K,
interp="ผลตกขาว<b>สีเทา ฟอง 1+ ไม่มี parabasal cell</b> โดยไม่มี pH, WBC หรือ clue cell ให้ → ถามว่าเป็นอาการแสดงของเชื้อใด ต้องแยก Gardnerella กับ Trichomonas",
why="ตกขาว<b>สีเทา</b>เป็นลักษณะของ BV ซึ่ง lactobacilli ลดลงแล้ว <b>Gardnerella vaginalis</b> กับ anaerobe เพิ่มจำนวน เชื้อเกาะผิวเซลล์โดย<b>ไม่ทำลายเยื่อบุ</b> จึงไม่มีเซลล์ชั้นลึกหลุดออกมา (<b>parabasal 0</b>) และ anaerobe สร้างก๊าซให้มีฟองเล็กน้อยได้ · Trichomonas ทำให้เยื่อบุอักเสบ จึงมักเหลืองเขียว ฟองมาก WBC มาก และอาจมี parabasal cell · ยืนยันด้วย pH, whiff test, <b>clue cell</b> และหาเชื้อเคลื่อนไหวใน wet mount",
tail="ไฟล์รวมเฉลย <b>Bacterial vaginosis</b> ส่วนคีย์รุ่นพี่เลือก trichomonas เพราะ \"Frothiness +, gray discharge\"",
wrong={
"B":"Trichomonas vaginalis เด่นเรื่อง<b>ฟอง</b>และเป็นสีเทาเขียวได้ จึงเป็นคู่แข่งหลัก แต่มักอักเสบชัดและมี parabasal cell — จะถูกถ้าเป็นหญิง 30 ปี คัน ตกขาวเขียวฟองมาก <b>WBC 4+ parabasal 1–2+</b> และเชื้อกระตุก",
"C":"Candida albicans ให้ตกขาว<b>ขาวข้นเป็นก้อน คันมาก</b> ไม่เทาและไม่มีฟอง — จะถูกถ้าเป็นหญิง 31 ปี เบาหวาน คันมาก ตกขาวเหมือนนมบูดเกาะผนัง และ <b>KOH พบ budding yeast กับ pseudohyphae</b>",
"D":"N. gonorrhoeae ติดที่ endocervix ให้<b>หนองเหลืองจาก os</b> ไม่เปลี่ยนตกขาวในช่องคลอดเป็นสีเทามีฟอง — จะถูกถ้าเป็นหญิง 23 ปี ปัสสาวะแสบ มี <b>mucopurulent discharge จาก os</b> และ PMN มาก",
"E":"C. trachomatis มัก<b>ไม่มีอาการ</b>หรือมีเพียง cervicitis เปราะเลือดออกง่าย ลักษณะตกขาวไม่จำเพาะ — จะถูกถ้าเป็นหญิง 20 ปี เลือดออกหลังร่วมเพศ <b>cervix บวมแดงเปราะ</b> และ NAAT บวก"},
trap="เห็นคำว่า <b>frothy</b> แล้วตอบ Trichomonas โดยไม่อ่านผลที่เหลือ — ฟองเพียง 1+ ไม่จำเพาะ ให้ดูสีคู่กับ<b>หลักฐานการอักเสบ</b>: เทา + parabasal 0 = BV; เขียว + WBC มาก = Trichomonas",
summary=[
"<b>BV</b>: เทาหรือขาวบาง ฟอง 0–1+ WBC 0–1 ไม่มี parabasal cell และเห็น clue cell",
"<b>Trichomonas</b>: เหลืองเขียว/เทาเขียว ฟองชัด WBC มาก parabasal 1–2+ เห็นเชื้อกระตุก",
"ทั้งสองโรคมี <b>pH &gt;4.5 และ whiff บวกได้</b> จึงใช้สองข้อนี้แยกกันไม่ได้",
"<b>Parabasal cell</b> พบใน atrophic vaginitis, desquamative inflammatory vaginitis และการอักเสบรุนแรง",
"BV เป็นการเสียสมดุลหลายเชื้อ (Gardnerella, Prevotella, Mobiluncus) <b>ไม่ใช่เชื้อเดียว</b>",
"แยกไม่ออกให้ส่ง <b>NAAT Trichomonas</b> ร่วมกับ Gram stain ให้คะแนน Nugent score",
"<b>Metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b>ครอบทั้งสองโรค แต่ trichomoniasis ต้องรักษาคู่นอนทุกราย"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลาง</b> — คีย์รุ่นพี่เลือก Trichomonas จากฟอง แต่เขียนเองว่าข้อมูลน้อย · ตกขาวเทา ฟอง 1+ parabasal 0 ตรงแถว <b>BV</b> ในข้อสอบ SI128–131 และเฉลยไฟล์รวม · ไม่มี WBC และ clue cell จึงไม่เต็มร้อย",
mnemonic="<b>\"เทา ฟองน้อย ไม่อักเสบ = Gardnerella · เขียว ฟองมาก อักเสบ = Trich\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Bacterial Vaginosis, Trichomoniasis; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections; Williams Gynecology 4th ed. (2020) — Gynecologic infection",
variants=[
"ตกขาวเทาเขียวเป็นฟอง WBC 4+ parabasal cell 2+ → <b>Trichomonas vaginalis</b>",
"หญิง 26 ปี ตกขาวเทา epithelial cell มีแบคทีเรียเกาะจนขอบเบลอ → <b>clue cell ของ BV</b>",
"หญิง 64 ปี ตกขาวเหลืองบาง parabasal cell 3+ lactobacilli ไม่มี → <b>atrophic vaginitis</b>",
"หญิง 28 ปี wet smear พบทั้ง clue cell และเชื้อกระตุก → <b>รักษา trichomoniasis พร้อมคู่นอน</b> ยาครอบ BV ด้วย"])
R(K,rec='ตัวพิมพ์: "9. Gray discharge frothiness1+ parabasal 0 ถามว่าเป็น manifestationของ ตัวไหน : gardnerella/trichomonas/candida……" · ถัดลงมามีเลข "10." และ "21." ที่เว้นว่าง · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "11. Gray discharge frothiness1+ parabasal 0 ถามว่าเป็น manifestationของ ตัวไหน :" (เลข 11 ไฮไลต์เขียว) ตัวแดง "ข้อมูลน้อยงั้บ รอดูโจทเตมดีก่าา" · 1.gardnerella (Bacterial Vaginosis) (ขีดเส้นใต้) "ลักษณะ: grayish thin discharge, กลิ่นเหม็นคาวปลา ไม่มีอาการคันหรือแสบมาก ไม่ค่อยมีฟอง Clue cells (+), pH &gt;4.5 ไม่ใช่ frothy, ไม่มี inflammatory cells มาก" · 2.trichomonas "ลักษณะ: frothy, greenish-gray discharge, มีกลิ่นเหม็น มักมี pruritus, vaginal erythema (“strawberry cervix”) Microscopy: WBC เพิ่มขึ้น, อาจเห็น trichomonads ที่เคลื่อนไหวได้, no parabasal cells <b>Frothiness +, gray discharge → ตรงกับคำถามมากที่สุด</b>" · 3.candida…… "ลักษณะ: ขาวข้นคล้าย cottage cheese, คันมาก Microscopy: Pseudohyphae, budding yeast, pH ปกติ (~4.0-4.5) ไม่ฟอง ไม่เทา ไม่มี parabasal cells" · ภาพตาราง Treatment of Vasomotor symptoms (VMS) ที่ติดมาด้านขวาเป็นของข้ออื่น')

K='SI133|Ro404|5'
F(K,
interp="ชาย 22 ปี <b>ผื่น maculopapular ที่ฝ่ามือ ฝ่าเท้า และท้อง</b> ก่อนหน้ามี<b>แผลที่อวัยวะเพศซึ่งหายเอง</b> → ถามโรคต้นเหตุ ใช้ลำดับแผลหายแล้วผื่นขึ้น",
why="Treponema pallidum เข้าทางรอยถลอก เกิด <b>chancre</b> ใน 10–90 วัน (เฉลี่ย 3 สัปดาห์) แผลไม่เจ็บและ<b>หายเองใน 3–6 สัปดาห์</b> แต่เชื้อกระจายทางเลือดแล้ว อีกหลายสัปดาห์จึงเกิด <b>secondary syphilis</b>: ผื่นไม่คันทั่วตัวรวม<b>ฝ่ามือฝ่าเท้า</b> ไข้ต่ำ ต่อมน้ำเหลืองโต mucous patch, condyloma lata · ยืนยันด้วย <b>RPR/VDRL คู่กับ treponemal test</b> ซึ่งระยะนี้บวกเกือบทุกราย · รักษา benzathine penicillin G 2.4 ล้านยูนิต IM ครั้งเดียว",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่จดว่า <b>\"palm and sole ตอบ secondary syphilis\"</b>",
wrong={
"A":"COVID-19 มีผื่นได้หลายแบบแต่<b>มาพร้อมไข้และอาการทางเดินหายใจ</b> ไม่ทำให้เกิดแผลอวัยวะเพศนำมาก่อน — จะถูกถ้าเป็นชาย 22 ปี ไข้ ไอ จมูกไม่ได้กลิ่น 3 วัน ผื่นตามตัว และ <b>ATK บวก</b> โดยไม่มีแผล",
"B":"Measles มี<b>ไข้สูง ไอ น้ำมูก ตาแดง และ Koplik spots</b> ผื่นเริ่มที่ไรผมไล่ลงล่าง — จะถูกถ้าเป็นชาย 22 ปี ไม่เคยได้วัคซีน ไข้สูง 4 วัน แล้ว<b>ผื่นขึ้นจากหน้าลงตัว</b> พร้อมจุดขาวในกระพุ้งแก้ม",
"C":"Rubella ผื่นสีชมพูจางขึ้นจากหน้าลงตัวและ<b>หายใน 3 วัน</b> ต่อมน้ำเหลืองหลังหูโต ไม่เกี่ยวกับแผลอวัยวะเพศ — จะถูกถ้าเป็นชาย 22 ปี ไข้ต่ำ ผื่น 3 วัน <b>ต่อมหลังหูและท้ายทอยโตเจ็บ</b> IgM บวก",
"E":"Hand, foot and mouth disease เป็น<b>ตุ่มน้ำที่มือเท้ากับแผลในปาก</b> จาก enterovirus มักเป็นเด็กเล็ก และไม่มีแผลอวัยวะเพศนำ — จะถูกถ้าเป็นชาย 22 ปี ลูกเพิ่งป่วย มี<b>ตุ่มน้ำเจ็บที่ฝ่ามือกับแผลในปาก</b>"},
trap="เห็นว่า<b>แผลหายแล้ว</b>จึงตัด syphilis ทิ้ง หรือเห็นผื่นมือเท้าแล้วนึกถึง HFMD — chancre หายเองเป็นธรรมชาติของโรค และผื่นของ syphilis เป็น<b>ปื้น/ตุ่มแดงไม่คัน ไม่ใช่ตุ่มน้ำ</b>",
summary=[
"<b>แผลไม่เจ็บหายเอง → ผื่นฝ่ามือฝ่าเท้า</b> = secondary syphilis",
"ลำดับ: primary (chancre) → secondary (ผื่น) → <b>latent (ไม่มีอาการ serology บวก)</b> → tertiary",
"อาการร่วม: <b>condyloma lata, mucous patch, patchy alopecia</b> ต่อมน้ำเหลืองโตทั่วตัว ตับอักเสบ",
"Nontreponemal (<b>RPR/VDRL</b>) ใช้ติดตามผล; treponemal (<b>CMIA, TPHA, FTA-ABS</b>) มักบวกตลอดชีวิต",
"รักษา early syphilis: <b>benzathine penicillin G 2.4 MU IM ครั้งเดียว</b>; แพ้ใช้ doxycycline 14 วัน (ไม่ตั้งครรภ์)",
"ไข้หนาวสั่นใน 24 ชม.หลังฉีด = <b>Jarisch–Herxheimer reaction</b> รักษาตามอาการ",
"ติดตาม RPR ให้ลด <b>≥4 เท่าใน 12 เดือน</b>; ตรวจ HIV และรักษาคู่นอนใน 90 วันก่อน"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และแผลที่หายเองก่อนผื่นเป็นแบบฉบับ · ระยะ<b>เพียง 1 สัปดาห์</b>สั้นกว่าที่พบทั่วไป แต่ chancre กับผื่นคาบเกี่ยวกันได้ · รอบนี้จดแค่ \"palm and sole\" กับคำตอบ",
mnemonic="<b>\"แผลหาย ผื่นมา ฝ่ามือฝ่าเท้า = ซิฟิลิสระยะ 2\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Syphilis; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิงตั้งครรภ์ secondary syphilis แพ้ penicillin → <b>desensitization แล้วให้ penicillin</b>",
"ชาย 25 ปี ไข้หนาวสั่น 6 ชม.หลังฉีด benzathine penicillin → <b>Jarisch–Herxheimer reaction</b>",
"ชาย 30 ปี RPR 1:4 TPHA บวก ไม่มีอาการ ไม่รู้เวลาติดเชื้อ → <b>penicillin สัปดาห์ละครั้ง 3 ครั้ง</b>",
"ชาย 40 ปี syphilis ตามัวเฉียบพลัน → <b>aqueous penicillin G IV 10–14 วัน (ocular syphilis)</b>"])
R(K,rec='ตัวพิมพ์: "10. ข้อสอบเก่าpalm and sole ตอบ secondary syphilis j" · ไม่มีช้อย ลายมือ หรือไฮไลต์',
key_='ตัวพิมพ์: "5. ข้อสอบเก่าpalm and sole ตอบ <b>secondary syphilis</b>" (เลข 5 ไฮไลต์เขียว; ไฮไลต์เหลืองที่ secondary syphilis = คำตอบ) · ขอบล่างของภาพมีลายมือแดงของข้อถัดไปติดมา [อ่านไม่ออก]')
S('SI132|Ro404|16',K,
tail="ไฟล์เฉลย D และบันทึกว่ารุ่นพี่ตอบ <b>secondary syphilis</b> ตรงกัน",
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ปีนี้จดช้อยมาครบและรุ่นพี่ตอบตรงกับเฉลยในไฟล์ · ช้อย A, B, C และ E ไม่มีโรคใดอธิบาย<b>แผลอวัยวะเพศที่นำมาก่อน</b>ได้ ในคลินิกควรตรวจ HIV พร้อมกัน เพราะ acute HIV มีผื่นได้")
save('A8_3')
