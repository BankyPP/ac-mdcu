import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
CDC="CDC STI Treatment Guidelines 2021 — "
BN="Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections"
WG="Williams Gynecology 4th ed. (2020) — Gynecologic infection"
F('SI132|Ro406|22',
interp="ให้จับคู่<b>ลักษณะตกขาว ฟอง กลิ่น และระดับอาการคัน</b>กับ <b>trichomoniasis</b> — แต่ละช้อยเป็นภาพของตกขาวคนละสาเหตุ จึงต้องรู้ลักษณะเด่นของทุกโรค",
why="Trichomonas vaginalis ทำลายเยื่อบุ squamous และอยู่ร่วมกับ anaerobe ที่สร้างก๊าซ ตกขาวจึงมาก สี<b>เขียว เทา หรือเหลือง เป็นฟอง (frothy)</b> และมักเหม็น การอักเสบทำให้คัน แสบ และเจ็บเวลาร่วมเพศในระดับ<b>น้อยถึงปานกลาง</b> ไม่คันรุนแรงเท่า Candida บางรายเห็นจุดเลือดออกที่ปากมดลูก (strawberry cervix) อาการอย่างเดียวไม่จำเพาะและหลายรายไม่มีอาการ จึงต้องยืนยันด้วย <b>NAAT หรือ wet mount</b> ที่เห็นเชื้อเคลื่อนที่",
tail="ไฟล์เฉลย A และเฉลยรุ่น 405 จดไว้เฉพาะช้อยถูกคือ <b>\"green, grey, pruritus 1+, frothy 1–2+\"</b> ช้อยอื่นแต่งเพิ่ม",
wrong=dict(
B="ตกขาวเทาบางเนียน <b>เหม็นคาว ไม่คัน</b> คือ BV ซึ่งไม่อักเสบและไม่มีฟองเด่น — จะถูกถ้าเป็นหญิงติด <b>Trichomonas ร่วมกับ BV</b> ที่กลิ่นคาวเด่นและไม่มีอาการคัน แต่ไม่ใช่ลักษณะ typical ของเชื้อนี้",
C="มูกใสไม่มีกลิ่นไม่คันคือ <b>physiologic discharge</b> เช่น ช่วงใกล้ตกไข่ที่ estrogen สูง — จะถูกถ้าเป็นหญิงที่<b>ติดเชื้อแบบไม่มีอาการ</b> แล้วพบจาก NAAT คัดกรอง ซึ่งพบบ่อย แต่ไม่ใช่ภาพที่บ่งถึงโรค",
D="หนองปนมูกจาก<b>ปากมดลูก</b>โดยช่องคลอดปกติคือ cervicitis จาก chlamydia หรือ gonorrhea — จะถูกถ้าเป็นหญิงที่ Trichomonas ทำให้เกิด <b>cervicitis เด่น</b> ซึ่งพบได้ จึงต้องตรวจ TV ทุกรายที่มี cervicitis",
E="ก้อนขาวคล้ายนมบูด <b>คัน 3+ ไม่เหม็น</b> คือ vulvovaginal candidiasis ที่ pH ปกติ — จะถูกถ้าเป็นหญิงที่<b>ติดเชื้อราร่วมกับ Trichomonas</b> แล้วอาการของเชื้อราเด่นกว่า ซึ่งต้องอาศัย KOH และ wet mount แยก"),
trap="เห็นสี <b>grey</b> แล้วเลือก BV — BV เทาแต่<b>เนียน ไม่เป็นฟอง ไม่คัน</b> ส่วน Trichomonas มี<b>ฟองร่วมกับคัน</b> คำว่า frothy จึงมีน้ำหนักมากกว่าสี และถ้าคันรุนแรงเป็นก้อนให้ไปทาง Candida",
summary=[
"Trichomoniasis: ตกขาว<b>เขียวเหลืองหรือเทา เป็นฟอง เหม็น</b> คันน้อยถึงปานกลาง",
"หญิงติดเชื้อส่วนใหญ่<b>ไม่มีอาการหรือมีน้อยมาก</b> แต่ยังแพร่เชื้อได้นานหลายเดือนถึงหลายปี",
"ตรวจ: <b>NAAT ไวสุด</b>; wet mount ไวราว 44–68% และต้องอ่านทันทีก่อนเชื้อหยุดเคลื่อนที่; pH มัก &gt;5",
"Whiff test บวกได้เหมือน BV แต่ <b>WBC มาก</b>และเห็นเชื้อเคลื่อนที่ ต่างจาก BV ที่ WBC น้อยและมี clue cell",
"รักษาหญิง: <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b> ได้ผลดีกว่า 2 g ครั้งเดียว",
"ยาทา metronidazole gel <b>ใช้ไม่ได้</b> เพราะระดับยาใน urethra และต่อมรอบข้างไม่พอ",
"ผลเสีย: เพิ่มการติด <b>HIV</b>, preterm birth, PROM จึงรักษาหญิงตั้งครรภ์ที่มีอาการ พร้อมคู่นอน"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่ — ช้อย B–E ไฟล์แต่งขึ้นให้เป็นภาพของ BV, ปกติ, cervicitis และ candidiasis จึงแยกได้ชัดกว่าข้อสอบจริง ซึ่งอาจให้<b>คะแนนอาการใกล้เคียงกัน</b>",
mnemonic="<b>\"ฟองเขียวคัน = Tricho · เทาคาว = BV · ก้อนขาวคันมาก = Candida\"</b>",
guide=CDC+"Trichomoniasis; "+BN+"; "+WG,
variants=[
"ปากมดลูกมีจุดแดงคล้ายสตรอว์เบอร์รี ตกขาวเป็นฟอง → <b>Trichomonas vaginalis</b>",
"หญิงตั้งครรภ์ 14 สัปดาห์เป็น trichomoniasis มีอาการ ให้ยาอะไร → <b>metronidazole 500 mg 7 วัน</b>",
"รักษา 7 วันแล้ว NAAT ยังบวก คู่นอนยังไม่รักษา → <b>ติดซ้ำ ให้รักษาซ้ำพร้อมคู่นอน</b>",
"ชายคู่นอนของหญิง trichomoniasis ไม่มีอาการ ให้อย่างไร → <b>metronidazole 2 g ครั้งเดียว</b>"])

F('SI132|Ro406|23',
interp="คำถามเชิงลบ: ข้อใด<b>ไม่ใช่ปัจจัยเสี่ยง</b>ของ vulvovaginal candidiasis (VVC) — ใช้หลักว่า VVC เกิดจาก<b>เชื้อประจำถิ่นเพิ่มจำนวน</b> ไม่ใช่โรคติดต่อทางเพศสัมพันธ์",
why="Candida อยู่ในช่องคลอดและลำไส้อยู่แล้ว โรคเกิดเมื่อ<b>ปัจจัยของตัวผู้ป่วย</b>เปลี่ยน ได้แก่ estrogen สูงซึ่งเพิ่ม glycogen, น้ำตาลสูง, antibiotic ที่ฆ่า lactobacilli และภูมิคุ้มกันลดจาก steroid หรือ HIV <b>จำนวนคู่นอนไม่ได้เพิ่ม VVC</b> และพบ VVC ได้ในคนที่ไม่เคยมีเพศสัมพันธ์ CDC จึงไม่จัดเป็น STI และไม่ต้องรักษาคู่นอนที่ไม่มีอาการ ต่างจาก trichomoniasis, gonorrhea, chlamydia และ BV ที่สัมพันธ์กับคู่นอนใหม่หรือหลายคน",
tail="ไฟล์เฉลย D และเฉลยรุ่น 405 ตอบ <b>multiple sex partner</b> ตรงกัน",
wrong=dict(
A="ข้อความถูก: corticosteroid <b>กด T-cell และทำให้น้ำตาลสูง</b> เชื้อราจึงโตง่าย ผู้ที่ใช้ steroid ขนาดสูงหรือนานจัดเป็น complicated VVC และต้องให้ยา azole นานกว่าปกติ",
B="ข้อความถูก: estrogen จากยาคุมเพิ่ม <b>glycogen ในเยื่อบุ</b>และช่วยให้ Candida เกาะเซลล์ ความเสี่ยงชัดกับสูตร <b>estrogen ขนาดสูง</b> ส่วนสูตรขนาดต่ำในปัจจุบันหลักฐานไม่คงเส้นคงวา",
C="ข้อความถูก: เบาหวานที่คุมไม่ได้ทำให้<b>น้ำตาลในสารคัดหลั่งสูงและ neutrophil ทำงานลดลง</b> VVC จึงเป็นซ้ำและพบ C. glabrata มากขึ้น ผู้ที่เป็นซ้ำจึงควรตรวจ HbA1c",
E="ข้อความถูก: antibiotic นานฆ่า <b>lactobacilli</b> ที่คุมจำนวนเชื้อรา แต่ไม่ฆ่า Candida เชื้อจึงเพิ่มขึ้น เป็นประวัติที่พบบ่อยก่อนเกิดอาการคันและตกขาวเป็นก้อน"),
trap="คิดว่าตกขาวผิดปกติทุกชนิดเสี่ยงจาก<b>คู่นอนหลายคน</b> แล้วไปเลือก COC แทน — ให้แยก 2 กลุ่ม: <b>STI/BV เกี่ยวกับคู่นอน</b> ส่วน <b>VVC เกี่ยวกับฮอร์โมน น้ำตาล ยา และภูมิคุ้มกัน</b>",
summary=[
"VVC <b>ไม่ใช่ STI</b> พบได้ในคนที่ไม่เคยร่วมเพศ จึงไม่ต้องตามหรือรักษาคู่นอนที่ไม่มีอาการ",
"ปัจจัยเสี่ยง: <b>estrogen สูง ตั้งครรภ์ เบาหวาน antibiotic steroid HIV</b>",
"คู่นอนชายที่มี <b>balanitis</b> (แดง คันที่ glans) ให้ topical antifungal",
"คู่นอนหลายคนเพิ่มเสี่ยง <b>gonorrhea, chlamydia, trichomoniasis, syphilis, HIV, HPV, PID และ BV</b>",
"Complicated VVC: <b>รุนแรง เป็นซ้ำ non-albicans เบาหวานคุมไม่ได้ ภูมิคุ้มกันต่ำ</b>",
"C. glabrata ดื้อ azole: <b>boric acid 600 mg สอดช่องคลอดวันละครั้ง 3 สัปดาห์</b> และห้ามกิน",
"SGLT2 inhibitor ทำให้มี<b>น้ำตาลในปัสสาวะ</b> จึงเพิ่มการติดเชื้อราที่อวัยวะเพศทั้งหญิงและชาย"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่และ CDC 2021 — ช้อยที่เถียงได้คือ B เพราะ<b>COC ขนาดต่ำ</b>ในปัจจุบันมีหลักฐานไม่แน่นอน แต่กลไก estrogen ยังรองรับ และ D ไม่มีกลไกตรงเลย",
mnemonic="<b>\"Candida มากับ ยา–หวาน–ฮอร์โมน–ภูมิตก ไม่มากับคู่นอน\"</b>",
guide=CDC+"Vulvovaginal Candidiasis; "+BN+"; "+WG,
variants=[
"หญิงเบาหวานเริ่ม empagliflozin แล้วคัน vulva ตกขาวก้อน → <b>VVC จาก SGLT2 inhibitor</b>",
"หญิง VVC ครั้งแรก ถามว่าสามีที่ไม่มีอาการต้องรักษาด้วยไหม → <b>ไม่ต้องรักษา</b>",
"คู่นอนหลายคนเพิ่มเสี่ยงตกขาวชนิดใดที่ไม่ใช่ STI แท้ → <b>bacterial vaginosis</b>",
"หญิง VVC เป็นซ้ำ เพาะเชื้อได้ C. glabrata ให้ยาใด → <b>boric acid 600 mg สอด 3 สัปดาห์</b>"])

F('SI132|Ro407|6',
interp="ถาม<b>นิยามของ recurrent vulvovaginal candidiasis (RVVC)</b> — ต้องจำ 3 ส่วนคือ <b>จำนวนครั้ง มีอาการ และกรอบเวลา 1 ปี</b> และรู้ว่าเกณฑ์จำนวนต่างกันตามแหล่ง",
why="RVVC คือ VVC ที่<b>มีอาการ</b>ซ้ำหลายครั้งในเวลาไม่เกิน 1 ปี เกณฑ์ดั้งเดิมที่ตำราและ IDSA 2016 ใช้คือ <b>≥4 ครั้งต่อปี</b> ส่วน CDC 2021 ลดเหลือ <b>≥3 ครั้งใน &lt;1 ปี</b> พบไม่ถึง 5% ของหญิง หลายรายไม่มีปัจจัยเสี่ยงชัด ต้องเพาะเชื้อยืนยันและหา non-albicans รักษา 2 ช่วง: induction ด้วย fluconazole 100–200 mg วันที่ 1, 4, 7 หรือ topical azole 7–14 วัน แล้ว maintenance <b>fluconazole สัปดาห์ละครั้ง 6 เดือน</b>",
tail="ไฟล์เฉลย E และรุ่นพี่ตอบ <b>\"4 or more in 1 year\"</b> ตรงกัน",
wrong=dict(
A="เป็นครั้งที่สองโดย<b>ไม่มีกรอบเวลา</b>เกิดได้กับหญิงจำนวนมาก จึงไม่พอเรียก recurrent — ไม่มีสถานการณ์ใดที่ 2 ครั้งเข้าเกณฑ์ เพราะทั้งเกณฑ์เดิมและ CDC ต้องมี<b>อย่างน้อย 3 ครั้ง</b>",
B="สามครั้งแต่<b>กระจายเกิน 1 ปี</b> แปลว่าเป็นครั้งคราว รักษาแบบไม่ซับซ้อนทีละครั้งได้ — ไม่มีสถานการณ์ใดที่เข้าเกณฑ์ RVVC เพราะทุกแหล่งนับจำนวนครั้ง<b>ภายใน 1 ปี</b>",
C="มีกรอบ 1 ปีถูกแล้ว แต่ <b>2 ครั้งยังน้อยไป</b> ให้รักษาเป็นครั้งและหาปัจจัยกระตุ้น — ไม่มีสถานการณ์ใดที่ 2 ครั้งต่อปีเป็น RVVC เพราะ<b>เกณฑ์ต่ำสุดคือ 3 ครั้ง</b> (CDC 2021)",
D="สามครั้งใน 1 ปี<b>เข้าเกณฑ์ CDC 2021</b> แต่ยังไม่ถึงเกณฑ์ดั้งเดิม ≥4 ครั้งที่ไฟล์ใช้ — จะถูกถ้าเป็นหญิงที่มีอาการและเพาะเชื้อยืนยัน<b>ครบ 3 ครั้งใน 9 เดือน</b> แล้วใช้นิยามของ CDC ฉบับปัจจุบัน"),
trap="D กับ E ถูกคนละแหล่ง: <b>CDC 2021 = ≥3 ครั้ง</b>, <b>ตำราและเกณฑ์เดิม = ≥4 ครั้ง</b> — ดูก่อนว่าคำถามอ้าง CDC หรือไม่ และตรวจคำว่า <b>symptomatic</b> กับ <b>ใน 1 ปี</b> เสมอ เพราะช้อยหลอกมักเปลี่ยนสองคำนี้",
summary=[
"RVVC: เกณฑ์เดิม <b>≥4 ครั้งมีอาการใน 1 ปี</b>; CDC 2021 <b>≥3 ครั้งใน &lt;1 ปี</b>",
"ต้อง<b>เพาะเชื้อ</b>ยืนยันและแยก species เพราะ C. glabrata ตอบสนองต่อ fluconazole ไม่ดี",
"หาปัจจัยร่วม: <b>เบาหวาน HIV steroid antibiotic บ่อย</b> แต่ส่วนใหญ่ไม่พบสาเหตุ",
"Induction: <b>fluconazole 100–200 mg วันที่ 1, 4, 7</b> หรือ topical azole 7–14 วัน",
"Maintenance: <b>fluconazole 100–200 mg สัปดาห์ละครั้ง 6 เดือน</b> คุมได้ดีแต่กลับเป็นซ้ำบ่อยหลังหยุดยา",
"Non-albicans: เลี่ยง fluconazole ใช้ azole อื่น 7–14 วัน หรือ <b>boric acid 600 mg สอด 3 สัปดาห์</b>",
"RVVC จัดเป็น <b>complicated VVC</b> ร่วมกับชนิดรุนแรง non-albicans และภูมิคุ้มกันต่ำ"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจปานกลาง</b> ตรงคีย์รุ่นพี่และเกณฑ์เดิม — แต่ตาม <b>CDC 2021 ช้อย D ก็เข้านิยามแล้ว</b> ข้อนี้จึงมีสองคำตอบได้ เลือก E เพราะครบเกณฑ์ของทุกแหล่ง",
mnemonic="<b>\"ตำรา 4 · CDC 3 · ในปีเดียว · ต้องมีอาการ\"</b>",
guide=CDC+"Vulvovaginal Candidiasis; IDSA Clinical Practice Guideline for the Management of Candidiasis (2016); "+WG,
variants=[
"RVVC จาก C. albicans หายหลัง induction แล้ว ให้อะไรต่อ → <b>fluconazole สัปดาห์ละครั้ง 6 เดือน</b>",
"หญิง RVVC ตั้งครรภ์ 12 สัปดาห์ มีอาการ ใช้ยาอะไร → <b>topical azole 7 วัน</b>",
"หญิงคันเรื้อรัง รักษาเชื้อรา 5 ครั้งโดยไม่เคยตรวจ KOH → <b>ตรวจ KOH และเพาะเชื้อก่อน</b>",
"หญิงคัน vulva เรื้อรัง ผิวขาวบางย่นคล้ายกระดาษ เพาะเชื้อลบ → <b>lichen sclerosus ให้ตัดชิ้นเนื้อ</b>"])

F('SI132|Ro407|32',
interp="ให้คะแนนอาการ: discharge 2+, <b>pruritus 3+</b>, burning 1+, dysuria 2+, dyspareunia 2+ และ<b>ไม่มีกลิ่น</b> — ถามโรค โดยใช้อาการที่เด่นสุดและอาการที่หายไปเป็นตัวแยก",
why="Candida สร้าง hyphae แทรกเยื่อบุและปล่อย candidalysin กระตุ้นการอักเสบของ vulva กับช่องคลอด จึง<b>คันมากที่สุด</b> แสบ ปัสสาวะแสบเมื่อปัสสาวะโดนผิวที่อักเสบ (external dysuria) และเจ็บเวลาร่วมเพศ แต่ lactobacilli ยังอยู่และไม่มี anaerobe สร้าง amine จึง<b>ไม่เหม็นและ pH ≤4.5</b> ตกขาวมักเป็นก้อนขาว ยืนยันด้วย KOH ที่เห็น budding yeast หรือ pseudohyphae แล้วให้ topical azole หรือ fluconazole 150 mg ครั้งเดียว",
tail="ไฟล์เฉลย B แต่<b>รุ่นพี่วงทั้ง trichomoniasis และ candidiasis</b> เพื่อเขียนเปรียบเทียบ",
wrong=dict(
A="Trichomoniasis คันและแสบได้ แต่ตกขาว<b>มากเป็นฟองและมักเหม็น</b> คันไม่เด่นเท่านี้ — จะถูกถ้าเป็นหญิงที่ discharge 3+ เขียวเหลือง คัน 1+ <b>odor 2+ pH 6</b> และเห็นเชื้อเคลื่อนที่ใน wet mount",
C="Gonorrhea เป็นหนองที่<b>ปากมดลูกหรือท่อปัสสาวะ</b> ไม่ทำให้ vulva คัน และหญิงจำนวนมากไม่มีอาการ — จะถูกถ้าเป็นหญิงที่มี<b>หนองเหลืองจาก cervical os</b> ปัสสาวะแสบ ไม่คัน และ NAAT พบ N. gonorrhoeae",
D="BV <b>เหม็นคาวเด่น</b>และแทบไม่คันไม่แสบ ซึ่งตรงข้ามกับภาพนี้ทั้งสองจุด — จะถูกถ้าเป็นหญิงที่ discharge 2+ pruritus 0 dysuria 0 <b>odor 3+</b> pH 5 และพบ clue cell",
E="Chlamydia ส่วนใหญ่<b>ไม่มีอาการ</b> ถ้ามีมักเป็นมูกหนองน้อย เลือดออกหลังร่วมเพศ หรือปัสสาวะแสบภายใน ไม่คัน vulva — จะถูกถ้าเป็นหญิง 20 ปีที่<b>เลือดออกหลังร่วมเพศ</b> ปากมดลูกแตะแล้วเลือดออก และ NAAT บวก"),
trap="Trichomoniasis กับ candidiasis <b>คัน แสบ และเจ็บได้ทั้งคู่</b> จึงลังเลแบบรุ่นพี่ — ใช้ 2 จุดแยก: <b>pruritus 3+</b> เกินระดับของ Trichomonas และ <b>odor 0</b> ตัดทั้ง Trichomonas กับ BV ออก",
summary=[
"Candidiasis: <b>คันเด่นสุด + external dysuria + dyspareunia + ไม่เหม็น</b> ตกขาวเป็นก้อนคล้ายนมบูด",
"ตรวจพบ: vulva <b>แดงบวม มีรอยเกาหรือ satellite lesion</b> และก้อนขาวติดผนังช่องคลอด",
"pH <b>≤4.5</b>, whiff ลบ, KOH เห็น <b>budding yeast หรือ pseudohyphae</b>",
"KOH ลบราว<b>ครึ่งหนึ่ง</b>ของผู้ที่เพาะเชื้อขึ้น จึงเพาะเชื้อเมื่ออาการเข้าได้แต่ไม่เห็นเชื้อ",
"External dysuria แสบตอนปัสสาวะ<b>โดน vulva</b> ต่างจาก cystitis ที่ปวดเหนือหัวหน่าวและปัสสาวะบ่อย",
"รักษา: <b>clotrimazole สอด 1–7 วัน หรือ fluconazole 150 mg ครั้งเดียว</b>; ตั้งครรภ์ใช้ topical azole 7 วัน",
"พบ Candida โดย<b>ไม่มีอาการไม่ต้องรักษา</b> เพราะเป็นเชื้อประจำถิ่นได้ราว 10–20%"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่วงสองข้อ (A กับ B) เพื่อเทียบ ไม่ได้ฟันธง แต่คัน 3+ ร่วมกับ<b>ไม่มีกลิ่น</b>ชี้ candidiasis ชัด ในเวชปฏิบัติควรยืนยันด้วย pH และ KOH เพราะอาการไม่จำเพาะ",
mnemonic="<b>\"คัน 3+ กลิ่น 0 = Candida\"</b>",
guide=CDC+"Vulvovaginal Candidiasis; "+BN+"; "+WG,
variants=[
"Discharge 2+ pruritus 0 dysuria 0 odor 3+ → <b>bacterial vaginosis</b>",
"หญิงปัสสาวะแสบ ปัสสาวะบ่อย ปวดเหนือหัวหน่าว ไม่มีตกขาว ไม่คัน → <b>acute cystitis</b>",
"หญิงคันมาก vulva บวมแดงมีรอยแตกทั่ว KOH เห็น pseudohyphae ให้ยาอย่างไร → <b>fluconazole 150 mg 2–3 ครั้งห่างกัน 72 ชม.</b>",
"คัน vulva หลังเปลี่ยนแผ่นอนามัย ตกขาวปกติ KOH ลบ → <b>contact dermatitis หยุดสิ่งกระตุ้น</b>"])

F('SI132|Ro407|34',
interp="หญิงมี<b>หนองเหลืองไหลจากท่อปัสสาวะ (urethral discharge)</b> ร่วมกับ dysuria = <b>urethritis แบบเป็นหนอง</b> — ถามเชื้อที่น่าจะเป็น โดยตำแหน่งและลักษณะหนองเป็นตัวตัดสิน",
why="Neisseria gonorrhoeae เกาะเยื่อบุ columnar และ transitional ของ<b>ท่อปัสสาวะและ endocervix</b> แล้วดึง neutrophil มามาก จึงเกิด<b>หนองเหลืองข้น</b>กับปัสสาวะแสบภายใน 2–7 วันหลังรับเชื้อ Gram stain เห็น gram-negative intracellular diplococci แต่ในหญิงไวต่ำ จึงยืนยันด้วย <b>NAAT</b> และเพาะเชื้อดูการดื้อยาเมื่อรักษาล้มเหลว รักษาด้วย <b>ceftriaxone 500 mg IM ครั้งเดียว</b> และเพิ่ม doxycycline 100 mg วันละ 2 ครั้ง 7 วันเมื่อยังไม่ได้ตัด chlamydia",
tail="ไฟล์เฉลย A และรุ่นพี่ตอบ <b>gonorrhea</b> ตรงกัน",
wrong=dict(
B="Trichomonas ติดที่ท่อปัสสาวะได้ แต่ภาพเด่นคือ<b>ตกขาวจากช่องคลอดเป็นฟอง</b>และคัน — จะถูกถ้าเป็นหญิงที่ปัสสาวะแสบร่วมกับตกขาวเขียวเป็นฟอง และ <b>NAAT พบ T. vaginalis</b> ขณะที่ GC/CT ลบ",
C="Chlamydia ให้สารคัดหลั่ง<b>น้อย ใสหรือเป็นมูก</b> และมักไม่มีอาการ ฟักตัว 1–3 สัปดาห์ — จะถูกถ้าเป็นหญิง 21 ปีที่ปัสสาวะแสบ มีมูกใสเล็กน้อย Gram stain ไม่พบ diplococci และ <b>NAAT พบ C. trachomatis</b>",
D="Candidiasis ทำให้ปัสสาวะแสบจาก <b>vulva อักเสบ</b> ร่วมกับคันมาก ไม่มีหนองจากท่อปัสสาวะ — จะถูกถ้าเป็นหญิงที่คัน 3+ vulva แดง <b>ตกขาวเป็นก้อนขาว</b> และแสบเฉพาะตอนปัสสาวะโดนผิว",
E="BV เป็นความผิดปกติใน<b>ช่องคลอด</b> ไม่อักเสบ จึงไม่ทำให้เกิด urethritis หรือหนอง — จะถูกถ้าเป็นหญิงที่ตกขาวเทาบางเหม็นคาว <b>ไม่แสบ</b> และพบ clue cell"),
trap="Gonorrhea กับ chlamydia เป็น urethritis ได้ทั้งคู่ — แยกที่<b>หนอง</b>: <b>เหลืองข้นมาก → gonorrhea</b>, <b>ใสน้อย → chlamydia</b> แต่ใช้แยกได้แค่เบื้องต้น จึงต้องส่ง NAAT ทั้งสองเชื้อและรักษาครอบคลุมทั้งคู่ถ้ายังไม่มีผล",
summary=[
"Gonorrhea: <b>หนองเหลืองข้น + dysuria</b> ฟักตัวราว 2–7 วัน; หญิงจำนวนมากไม่มีอาการ",
"Chlamydia: <b>มูกใสหรือขุ่นน้อย</b> ฟักตัว 1–3 สัปดาห์ ส่วนใหญ่ไม่มีอาการ จึงต้องคัดกรองหญิงอายุ &lt;25 ปีทุกปี",
"ตรวจ: <b>NAAT จาก vaginal หรือ endocervical swab</b>; เพาะเชื้อเมื่อสงสัยดื้อยา",
"รักษา: <b>ceftriaxone 500 mg IM ครั้งเดียว</b> (น้ำหนัก ≥150 kg ใช้ 1 g)",
"ยังไม่ตัด chlamydia: เพิ่ม <b>doxycycline 100 mg วันละ 2 ครั้ง 7 วัน</b>; ตั้งครรภ์ใช้ azithromycin 1 g",
"รักษาคู่นอนในช่วง <b>60 วัน</b>ก่อนมีอาการ งดร่วมเพศ 7 วัน และตรวจซ้ำที่ 3 เดือน",
"ภาวะแทรกซ้อน: <b>PID, Bartholin abscess, Fitz-Hugh–Curtis, disseminated gonococcal infection</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่ — หนองเหลืองจากท่อปัสสาวะเป็นภาพคลาสสิก แต่ลักษณะหนอง<b>แยก C (chlamydia) ไม่ขาด</b> และติดร่วมกันบ่อย CDC 2021 จึงให้ตรวจ NAAT ทั้งสองเชื้อ",
mnemonic="<b>\"GC = Green-yellow Copious · CT = Clear Trace\"</b>",
guide=CDC+"Gonococcal Infections; Chlamydial Infections; "+BN+"; "+WG,
variants=[
"หญิง 23 ปี ข้อเข่าอักเสบ ตุ่มหนองที่ผิวหนัง tenosynovitis → <b>disseminated gonococcal infection</b>",
"หญิงตั้งครรภ์ 20 สัปดาห์ NAAT พบ chlamydia ให้ยาอะไร → <b>azithromycin 1 g ครั้งเดียว</b>",
"ทารก 3 วัน ตาบวมมีหนองข้นมาก → <b>gonococcal ophthalmia ให้ ceftriaxone</b>",
"ให้ ceftriaxone ครบแล้วหนองไม่ลดและไม่ได้ร่วมเพศซ้ำ → <b>เพาะเชื้อดูความไวต่อยา</b>"])

F('SI132|Ro407|48',
interp="หญิงมี<b>แผลอวัยวะเพศไม่เจ็บ ก้นสะอาด</b> = เข้ากับ chancre ของ <b>primary syphilis</b> — คำถามเชิงลบว่าการตรวจใด<b>ไม่เหมาะ</b> จึงต้องรู้ว่าแต่ละการตรวจหาเชื้ออะไร",
why="Chancre เป็นแผลเดี่ยวขอบนูนแข็ง <b>ไม่เจ็บ ก้นสะอาด</b> จาก Treponema pallidum การตรวจที่เหมาะคือหาเชื้อจากแผลด้วย <b>dark-field หรือ PCR</b> และ serology ทั้ง nontreponemal (VDRL/RPR) กับ treponemal (FTA-ABS, TPHA, CMIA) ส่วน <b>Unna–Pappenheim stain</b> (methyl green–pyronin) ใช้ดูแบคทีเรียเรียงแบบ school of fish ของ <b>Haemophilus ducreyi</b> ใน chancroid ซึ่งแผลเจ็บ ลึก ขอบยุ่ย ก้นมีหนอง จึงไม่เข้ากับแผลนี้",
tail="ไฟล์เฉลย D และรุ่นพี่ตอบ <b>Unna–Pappenheim stain</b> ตรงกัน ช้อยเดิมมี anti-HIV และ CMIA ใน partner",
wrong=dict(
A="ข้อความถูก: VDRL เป็น <b>nontreponemal test</b> ที่ให้ titer ใช้คัดกรองและติดตามการรักษา แต่ใน primary syphilis ช่วงแรกไวเพียงราว 70–80% ผลลบจึงต้องตรวจซ้ำใน 2–4 สัปดาห์",
B="ข้อความถูก: dark-field เห็น <b>spirochete เคลื่อนที่แบบเกลียวจากน้ำเหลืองของแผล</b> วินิจฉัยได้ทันทีแม้ serology ยังลบ จึงเหมาะที่สุดกับแผลชื้นไม่เจ็บช่วงสัปดาห์แรก",
C="ข้อความถูก: FTA-ABS เป็น <b>treponemal test</b> ที่บวกเร็วที่สุดตัวหนึ่งใน primary syphilis ใช้ยืนยันเมื่อ VDRL/RPR บวก หรือช่วยเมื่อสงสัยมากแต่ nontreponemal ยังลบ",
E="ข้อความถูก: TPHA ตรวจ <b>antibody จำเพาะต่อ T. pallidum</b> ใช้ยืนยันโรค เมื่อบวกแล้วมักบวกตลอดชีวิต จึงใช้ยืนยันว่าเคยติดเชื้อ แต่ไม่ใช้ติดตามผลการรักษา"),
trap="จำชื่อ stain ไม่ได้แล้วเดาตัด dark-field หรือ TPHA — จับคู่ให้แม่น: <b>Unna–Pappenheim หรือ Gram → chancroid (เจ็บ)</b>, <b>dark-field + serology → syphilis (ไม่เจ็บ)</b>, <b>Tzanck → herpes</b> และดูคำว่า NOT",
summary=[
"แผล<b>ไม่เจ็บ เดี่ยว ขอบแข็ง ก้นสะอาด</b> = syphilis; ต่อมน้ำเหลืองขาหนีบแข็งไม่เจ็บ",
"แผล<b>เจ็บ ลึก ขอบยุ่ย ก้นหนอง</b> = chancroid; ต่อมน้ำเหลืองเจ็บกลายเป็น bubo",
"แผล<b>เจ็บ ตื้น หลายแผล เริ่มจากตุ่มน้ำ</b> = genital herpes → PCR/NAAT",
"แผล<b>ไม่เจ็บ แดงเหมือนเนื้อ เลือดออกง่าย</b> = granuloma inguinale → Donovan bodies",
"แผลเล็กหายเองแล้ว<b>ต่อมน้ำเหลืองโตเป็นร่อง (groove sign)</b> = LGV จาก C. trachomatis L1–L3",
"แผลทุกชนิดต้องตรวจ <b>syphilis serology และ HIV</b> และตรวจ HSV ร่วมด้วย",
"Primary syphilis: <b>benzathine penicillin G 2.4 ล้านหน่วย IM ครั้งเดียว</b>; chancroid: azithromycin 1 g หรือ ceftriaxone 250 mg IM"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่ — ช้อยในเว็บต่างจากที่จดเดิม (anti-HIV และ CMIA ของคู่นอนถูกแทนด้วย FTA-ABS, TPHA) แต่ทั้งสองชุดมี <b>Unna–Pappenheim</b> เป็นตัวเดียวที่ตรวจ chancroid",
mnemonic="<b>\"ducreyi = do cry (เจ็บ) → Unna–Pappenheim · syphilis ไม่ร้อง → dark-field\"</b>",
guide=CDC+"Diseases Characterized by Genital, Anal, or Perianal Ulcers; Syphilis; Berek & Novak's Gynecology 17th ed. (2025) — Genital ulcer disease; "+WG,
variants=[
"หญิงแผลเจ็บลึก ก้นหนอง bubo กดเจ็บ ย้อมเห็น school of fish → <b>chancroid</b>",
"แผลแดงนูนเลือดออกง่าย ไม่เจ็บ พบ Donovan bodies → <b>granuloma inguinale ให้ azithromycin</b>",
"แผลไม่เจ็บ 1 สัปดาห์ VDRL ลบ dark-field ทำไม่ได้ → <b>รักษาเลยถ้าสงสัยมาก และเจาะซ้ำ 2–4 สัปดาห์</b>",
"สามีของหญิง primary syphilis ร่วมเพศกันเมื่อ 1 เดือนก่อน ผลเลือดลบ → <b>ให้ benzathine penicillin ป้องกัน</b>"])

F('SI132|Ro407|54',
interp="ให้เลือกข้อความที่ถูกเรื่อง <b>vaginal pH</b> — ครอบคลุมตัวกำหนด pH วิธีเก็บตัวอย่าง โรคที่ใช้ pH วินิจฉัย และผลของ<b>เลือดประจำเดือนกับ semen</b>",
why="pH ปกติ 3.8–4.5 ถูกกำหนดหลักโดย <b>intrinsic factor</b> คือ estrogen ทำให้เยื่อบุมี glycogen แล้ว lactobacilli สร้าง lactic acid ต่อเนื่อง ส่วน <b>extrinsic factor</b> เช่น เลือดประจำเดือน semen หรือการสวนล้าง ทำให้ pH สูงขึ้น<b>ชั่วคราว</b>แล้วกลับสู่ปกติเมื่อ flora ยังดี การวัดต้องแตะตกขาวจากผนังด้านข้างลงกระดาษ pH โดยตรง ไม่ใช้ตัวอย่างที่ผสม saline ของ wet smear และ pH เป็นเกณฑ์ของ <b>vaginitis/BV (Amsel)</b> ไม่ใช่ cervicitis",
tail="ไฟล์เฉลย B และรุ่นพี่ตอบ <b>ข้อ 2</b> คือ intrinsic มีผลมากกว่า extrinsic ตรงกัน",
wrong=dict(
A="ตัวอย่างของ wet smear <b>ผสม saline แล้ว</b> กรดจึงถูกเจือจางและ pH เปลี่ยน ต้องวัดจากตกขาวก่อนผสม — ไม่มีสถานการณ์ใดที่ใช้หยด wet smear วัดแทนได้ เพราะค่าที่ได้เป็นของ<b>น้ำเกลือปนตกขาว</b>",
C="Cervicitis วินิจฉัยจาก <b>mucopurulent discharge ที่ os หรือปากมดลูกแตะแล้วเลือดออกง่าย</b> ร่วมกับ NAAT — ไม่มีสถานการณ์ใดที่ pH เป็นเกณฑ์ของ cervicitis เพราะ<b>มูกปากมดลูกเป็นด่างอยู่แล้ว</b> จึงไม่ช่วยแยกโรค",
D="วันสุดท้ายของประจำเดือนยังมี<b>เลือด (pH ราว 7.4)</b> และ estrogen ต่ำ pH จึงมักสูงกว่า 4.5 — ไม่มีสถานการณ์ใดที่คาดว่า &lt;4.5 ในวันนั้น เพราะต้องรอ<b>เลือดหมดและ lactobacilli ฟื้น</b>ก่อน",
E="Semen เป็นด่าง <b>pH 7.2–8.0</b> มีฤทธิ์ buffer จึงทำให้ pH สูงกว่า 4.5 หลายชั่วโมงหลังร่วมเพศ — ไม่มีสถานการณ์ใดที่ semen ทำให้ค่า &lt;4.5 เพราะหน้าที่คือ<b>สะเทินกรด</b>ให้อสุจิรอด"),
trap="เลือก <b>C</b> เพราะจำว่า pH ใช้วินิจฉัยตกขาว — อ่านคำท้ายให้ชัด: <b>vaginitis ใช่ แต่ cervicitis ไม่ใช่</b> ข้อเวอร์ชัน SI131 เขียน vaginitis และเป็นคำตอบ ปีนี้เปลี่ยนคำเดียวจึงกลายเป็นช้อยหลอก",
summary=[
"ตัวกำหนดหลัก: <b>estrogen → glycogen → lactobacilli → lactic acid</b> ได้ pH 3.8–4.5",
"ปัจจัยภายนอกที่ทำให้สูงชั่วคราว: <b>เลือดประจำเดือน semen การสวนล้าง</b> สารหล่อลื่นบางชนิด",
"ช่วงชีวิต: ก่อนมีระดูและหลังหมดระดู <b>pH สูง</b>เพราะ estrogen ต่ำ; วัยเจริญพันธุ์และตั้งครรภ์ <b>pH ต่ำ</b>",
"Amsel ของ BV (≥3 ใน 4): <b>ตกขาวเนียน pH &gt;4.5 whiff บวก clue cell &gt;20%</b>",
"Cervicitis: ดู<b>มูกหนองที่ os และ friability</b> แล้วส่ง NAAT หา GC, CT, TV และตรวจ BV",
"ลำดับตรวจที่ถูก: <b>แตะกระดาษ pH ก่อน</b> แล้วจึงผสม saline และ KOH คนละหยด",
"หลังร่วมเพศโดยไม่ใช้ถุงยาง pH <b>สูงได้หลายชั่วโมง</b> จึงถามเวลาร่วมเพศล่าสุดก่อนแปลผล"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจปานกลาง</b> ตรงคีย์รุ่นพี่ — คำว่า intrinsic มากกว่า extrinsic เป็นหลักการที่<b>ไม่มี guideline เขียนเป็นเกณฑ์ตรง ๆ</b> จึงเลือกโดยตัด A, C, D, E ที่ผิดชัดเจนออก",
mnemonic="<b>\"ในคุม นอกกวน · pH ใช้กับ vagina ไม่ใช้กับ cervix\"</b>",
guide=CDC+"Diseases Characterized by Vulvovaginal Itching, Burning, Irritation, Odor, or Discharge; Cervicitis; "+BN+"; "+WG,
variants=[
"หญิง 24 ปี มูกหนองที่ os แตะแล้วเลือดออก ไม่เจ็บท้อง ส่งอะไร → <b>NAAT หา GC, CT, TV</b>",
"หญิงตั้งครรภ์ตกขาวขาวมาก ไม่คัน pH 4 → <b>physiologic discharge จาก estrogen สูง</b>",
"หญิงหลังคลอดให้นม ช่องคลอดแห้ง pH 6 เพราะอะไร → <b>estrogen ต่ำจาก prolactin สูง</b>",
"เด็กหญิง 6 ปี vaginal pH 7 ไม่มีอาการ → <b>ปกติ เพราะ estrogen ยังต่ำ</b>"])

F('SI132|Ro408|10',
interp="ถามเชื้อที่<b>มองเห็นตัวได้ใน wet preparation</b> (saline wet mount) — ต้องแยกเชื้อที่ใหญ่และเคลื่อนที่ให้เห็นสด ออกจากแบคทีเรียที่ต้องใช้ Gram stain, culture หรือ <b>NAAT</b>",
why="Saline wet mount เป็นการดูตกขาวสดที่กำลังขยาย 100–400 เท่าโดยไม่ย้อมสี จึงเห็นเฉพาะสิ่งที่<b>ใหญ่หรือเคลื่อนที่</b> Trichomonas vaginalis ยาวราว 10–20 µm ใกล้ WBC และมี <b>flagella</b> ว่ายกระตุก จึงระบุตัวเชื้อได้ตรง ส่วน Gardnerella เล็กมาก เห็นแค่ผลทางอ้อมคือ <b>clue cell</b> เชื้ออื่นในช้อยต้องย้อมหรือตรวจทางโมเลกุล ความไวของ wet mount ต่อ Trichomonas ราว 44–68% ผลลบจึงไม่ตัดโรค",
tail="ไฟล์เฉลย C และรุ่นพี่ตอบ <b>T. vaginalis</b> โดยช้อยตรงกับ SI131",
wrong=dict(
A="Gardnerella เป็น <b>coccobacilli ขนาดเล็ก</b> wet mount เห็นเพียงเซลล์เยื่อบุขอบพร่า (clue cell) จึงอนุมาน BV ไม่ใช่ระบุชนิดเชื้อ — จะถูกถ้าเป็นการตรวจที่<b>ย้อม Gram</b> แล้วเห็น gram-variable rod เกาะเซลล์",
B="Chlamydia เป็น <b>obligate intracellular</b> เล็กเกินกล้องธรรมดาและย้อม Gram ไม่ติด — ไม่มีสถานการณ์ใดที่เห็นใน wet mount เพราะต้องใช้ <b>NAAT</b> จาก vaginal หรือ endocervical swab",
D="GBS เป็น <b>gram-positive cocci เป็นสาย</b> มักเป็นเชื้อประจำถิ่น แยกจาก cocci อื่นด้วยตาไม่ได้ — จะถูกถ้าเป็นการตรวจที่ใช้<b>เพาะเชื้อจาก vaginal–rectal swab</b> ในหญิงตั้งครรภ์ช่วง 36–37 สัปดาห์",
E="N. gonorrhoeae เป็น <b>diplococci ใน neutrophil</b> ไม่เคลื่อนที่และเล็ก wet mount เห็นได้แค่ WBC มาก — จะถูกถ้าเป็นการตรวจ <b>Gram stain ของหนองท่อปัสสาวะชาย</b> ที่เห็น gram-negative intracellular diplococci"),
trap="เลือก <b>Gardnerella</b> เพราะ wet smear ใช้วินิจฉัย BV — คำถามคือ<b>เห็นตัวเชื้อ</b> ไม่ใช่วินิจฉัยโรค สิ่งที่เห็นใน BV คือ <b>clue cell</b> ซึ่งเป็นเซลล์เยื่อบุ ส่วน Trichomonas เห็นเป็นตัวว่ายจริง",
summary=[
"Saline wet mount: <b>trichomonad เคลื่อนที่, clue cell, WBC, epithelial cell, yeast</b> บางครั้ง",
"KOH 10%: ละลายเซลล์ให้เห็น <b>pseudohyphae/budding yeast</b> และใช้ทำ whiff test",
"Gram stain: <b>Nugent score ของ BV</b> และ intracellular diplococci ของ gonorrhea",
"NAAT: <b>chlamydia, gonorrhea, trichomonas</b> ไวที่สุด ใช้ vaginal swab ที่เก็บเองได้",
"GBS ในครรภ์: <b>เพาะเชื้อ vaginal–rectal swab</b> ช่วงใกล้ครบกำหนด เพื่อให้ antibiotic ระหว่างคลอด",
"อ่าน wet mount <b>ทันทีขณะยังอุ่น</b> เพราะ Trichomonas หยุดเคลื่อนที่แล้วแยกจาก WBC ยาก",
"wet mount ลบแต่ยังสงสัย → ส่ง <b>NAAT หา T. vaginalis</b> ไม่ใช้ผลลบตัดโรค"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่ — ช้อย A เถียงได้เพราะ BV วินิจฉัยจาก wet mount แต่สิ่งที่เห็นคือ clue cell <b>ไม่ใช่ตัว Gardnerella</b> ที่ระบุชนิดได้ ส่วน Trichomonas เห็นเชื้อตรง ๆ",
mnemonic="<b>\"Wet = ว่าย (Tricho) · KOH = รา · Gram = GC · NAAT = CT\"</b>",
guide=CDC+"Trichomoniasis; Bacterial Vaginosis; "+BN+"; "+WG,
variants=[
"ตกขาวเป็นก้อนขาว คันมาก หยด KOH 10% เพื่อหาเชื้อใด → <b>Candida (pseudohyphae/budding yeast)</b>",
"หญิงอายุ 22 ปีไม่มีอาการ คัดกรอง chlamydia ด้วยอะไร → <b>NAAT จาก vaginal swab ทุกปี</b>",
"Gram stain ตกขาวได้ Nugent score 8 → <b>bacterial vaginosis</b>",
"wet mount ทิ้งไว้ 1 ชม. ก่อนอ่าน ผลลบ แต่ตกขาวเป็นฟอง → <b>ผลลบลวงได้ ส่ง NAAT</b>"])
S('SI131|Ro411–412|9','SI132|Ro408|10',
tail="ไฟล์เฉลย C และรุ่นพี่ SI131 ตอบ <b>T. vaginalis</b> โดยจดช้อยไว้ครบ",
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่ SI131 และออกซ้ำใน SI132 ด้วยช้อยชุดเดิม — B, D, E ต้องใช้ NAAT, culture หรือ Gram stain ตามลำดับ เหลือ <b>C ที่เห็นตัวเชื้อว่ายได้</b>โดยไม่ต้องย้อม")
save('B7_3')
