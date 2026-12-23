import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
K='SI133|Ro408|24'
F(K,
interp="กำลังจะเก็บ Pap smear แต่ใส่ speculum แล้ว<b>เห็นก้อนใหญ่ที่ cervix ด้วยตาเปล่า</b> → แผนต้องเปลี่ยนจากคัดกรองเป็นวินิจฉัยทันที ถามว่าขั้นถัดไปคือตรวจอะไร",
why="การคัดกรองมีไว้หาโรคในคนที่ <b>cervix ดูปกติ</b> พอเห็นก้อนแล้วความน่าจะเป็นของมะเร็งสูงจน cytology หรือ HPV ที่เป็นลบก็เชื่อไม่ได้ สิ่งที่เปลี่ยนการรักษาคือ<b>ผลพยาธิ</b> จึงตัดชิ้นเนื้อจากตัวก้อน (<b>punch/incisional biopsy</b>) ที่ OPD เลือกขอบก้อนที่เนื้อยังสด เลี่ยงส่วนเน่าตรงกลาง แล้วห้ามเลือด · ไม่ตัดก้อนออกทั้งหมด เพราะเลือดออกมากและทำให้ประเมิน <b>FIGO stage</b> ไม่ได้ ถ้าเป็นมะเร็งจึงส่งต่อ gynecologic oncologist",
tail="ไฟล์เฉลย E ตรงกับรุ่นพี่ที่ทำตัวแดงช้อย Excision และกำกับว่า <b>\"cervical biopsy\"</b>",
wrong={
"A":"Random biopsy สุ่มตัดตำแหน่งที่<b>มองไม่เห็นรอยโรค</b> จึงอาจพลาดเนื้อมะเร็งทั้งที่ก้อนอยู่ตรงหน้า ต้องตัดจากก้อนโดยตรง — จะถูกถ้าเป็นหญิง 35 ปี cytology เป็น HSIL ส่องกล้องเห็น SCJ ครบแต่<b>ไม่พบจุด acetowhite</b> เลย",
"B":"Co-testing คือ cytology + HPV เพื่อ<b>คัดกรอง</b> ก้อนที่มีเลือดและเนื้อตายทำให้ cytology ลบลวงได้ ผลปกติจึงไม่ทำให้เลิกตัดชิ้นเนื้อ — จะถูกถ้าเป็นหญิง 40 ปี ไม่มีอาการ <b>cervix เรียบ</b> และครบรอบตรวจ 5 ปี",
"C":"Primary HPV testing บอกความเสี่ยงในอนาคตของคนที่ยังไม่มีรอยโรค <b>ไม่ได้บอกว่าก้อนคืออะไร</b> และมะเร็งบางชนิดไม่สัมพันธ์กับ HPV — จะถูกถ้าเป็นหญิง 30 ปี cervix ปกติ มา<b>คัดกรองครั้งแรก</b>",
"D":"Colposcopy ช่วยหาจุดตัดเมื่อรอยโรค<b>เล็กเกินกว่าตาเห็น</b> ก้อนใหญ่เห็นตำแหน่งชัดแล้ว การรอส่องกล้องจึงทำให้วินิจฉัยช้า — จะถูกถ้าเป็นหญิง 33 ปี cervix ดูปกติ แต่ผลตรวจเป็น <b>HPV 16 บวก</b>"},
trap="ช้อยเดิมใช้คำว่า <b>excision</b> ทำให้ลังเลแล้วหันไปเลือก colposcopy เพราะคุ้นว่าต้องส่องกล้องก่อนตัด — แยกด้วยตา: <b>เห็นก้อน = biopsy ที่ก้อน</b>; ไม่เห็นก้อนแต่ผลคัดกรองผิดปกติ = colposcopy",
summary=[
"Gross cervical lesion → <b>biopsy ทันที</b> ไม่ว่าผล Pap หรือ HPV จะเป็นอย่างไร",
"ตัดบริเวณ<b>รอยต่อก้อนกับเนื้อดี</b> และให้ลึกพอเห็น stroma เพื่อบอกว่าลุกลามหรือไม่",
"ห้ามเลือดหลังตัดด้วย <b>Monsel solution</b>, silver nitrate หรือ vaginal packing",
"ชนิดที่พบบ่อยสุดคือ <b>squamous cell carcinoma</b> รองลงมาคือ adenocarcinoma ซึ่งมักซ่อนใน endocervical canal",
"หลังพยาธิยืนยัน: ตรวจ pelvic + rectovaginal, ดู<b>ไตบวมน้ำ</b> และทำ MRI/CT หรือ PET-CT เพื่อกำหนด stage",
"FIGO 2018: <b>IB1 &lt;2 cm · IB2 2 ถึง &lt;4 cm · IB3 ≥4 cm</b>; IIB ลาม parametrium",
"ระยะต้นผ่าตัดได้; ตั้งแต่ <b>IB3/IIA2 ขึ้นไป</b>ใช้ concurrent chemoradiation เป็นหลัก"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่เลือก Excision แต่อธิบายว่าหมายถึง cervical biopsy เว็บจึงใช้คำที่ถูกต้องกว่า และจดว่าอาจารย์บอก<b>ไม่ต้อง colposcope</b> · การตัดก้อนออกทั้งก้อนไม่ใช่ขั้นแรก",
mnemonic="<b>\"เห็นก้อน ตัดที่ก้อน — ไม่เห็นก้อน ค่อยส่องกล้อง\"</b>",
guide="ASCCP Risk-Based Management Consensus Guidelines 2019; Berek & Novak's Gynecology 17th ed. (2025) — Cervical cancer; Williams Gynecology 4th ed. (2020) — Cervical cancer; FIGO cervical cancer staging 2018",
variants=[
"หญิง 50 ปี ก้อน cervix 5 cm พยาธิเป็น SCC ลาม parametrium ขวา → <b>concurrent chemoradiation</b>",
"หญิง 29 ปี เห็นตุ่มใสเรียบ 5 mm บน cervix ไม่มีอาการ → <b>Nabothian cyst ไม่ต้องรักษา</b>",
"หญิงตั้งครรภ์ 16 สัปดาห์ มีก้อนเปื่อยที่ cervix → <b>biopsy ได้ แต่ห้าม endocervical curettage</b>",
"ชิ้นเนื้อจากกลางก้อนรายงาน necrosis อย่างเดียว → <b>ตัดซ้ำที่ขอบก้อน</b>"])
R(K,rec='ตัวพิมพ์: "24. จะ Pap smear เจอก้อนอันใหญ่จะทิ่มหน้าอยู่แล้วทำอะไรดี" · ช้อย: 1. primary HPV · 2. Random biopsy · 3. Co-testing · 4. Colposcope · 5. Excision ไปเลยจบๆ · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดิม · ช้อย: 1. primary HPV (กากบาทแดง) · 2. Random biopsy (เครื่องหมาย ?) · 3. Co-testing (กากบาทแดง) · 4. Colposcope ตัวน้ำเงิน "อาจารย์พูดในห้องว่าไม่ต้อง colposcope นะ" · <b>5. Excision ไปเลยจบๆ (ตัวแดง = คำตอบ) "cervical biopsy" (ตัวม่วง)</b> · ข้อความตำราที่แปะ: "All grossly abnormal cervical and vaginal lesions on examination should be biopsied or referred to a gynecologist for evaluation and management. Cervical cytology may be performed to guide the specialist to colposcopy or clinical follow-up but does not rule out cancer in the presence of a lesion. Women diagnosed as having CCA on cytology and/or biopsy need immediate referral to a gynecologic oncologist." · "คล้าย ๆ ข้อนี้" พร้อมภาพข้อสอบ Question 16: หญิง 45 ปีมาคัดกรอง พบ 2-cm cauliflower lesion at ectocervix ถาม most appropriate management ช้อย Perform a cervical cytology / Cervical biopsy / Endocervical curettage / LEEP (ไม่ได้วงคำตอบ)')
T(K,['Cervix','Onco'])

K='SI133|Ro408|25'
F(K,
interp="ผล<b>คัดกรองด้วย cytology เป็น HSIL</b> ยังไม่มีชิ้นเนื้อ และไม่ได้บอกอายุหรือการตั้งครรภ์ → ถามขั้นถัดไปที่เป็นมาตรฐาน ต้องแยกผลเซลล์ออกจากผลพยาธิ CIN",
why="HSIL จาก cytology หมายถึงเซลล์น่าสงสัยมาก มีโอกาสพบ <b>CIN 2 ขึ้นไปเกินครึ่ง</b> และอาจมีมะเร็งซ่อนอยู่ แต่ยังไม่รู้ตำแหน่งและความลึก จึงทำ <b>colposcopy</b>: ป้าย <b>3–5% acetic acid</b> ให้เซลล์ที่นิวเคลียสแน่นขึ้นเป็นฝ้าขาว (acetowhite) ส่องขยายดู punctation, mosaic, atypical vessel แล้ว<b>ตัดจุดที่แย่ที่สุด</b> ร่วมกับ endocervical sampling · RTCOG 2568 ให้ ASC-H/HSIL/AGC ส่องกล้องทุกราย",
tail="ไฟล์เฉลย E ตรงกับรุ่นพี่ที่จดว่า <b>\"HSIL -&gt; Colpo + biopsy\"</b>",
wrong={
"A":"Random biopsy ไม่มีกล้องนำจะ<b>พลาดจุดที่รุนแรงที่สุด</b> ใช้เป็นตัวเสริมเมื่อส่องแล้วไม่เห็นรอยโรคเท่านั้น — จะถูกถ้าเป็นหญิง 32 ปี HSIL ที่<b>ส่องกล้องครบแล้วไม่พบ acetowhite</b> และต้องเพิ่มความไวของการตรวจ",
"B":"รอ 6 เดือนเสี่ยงปล่อย <b>CIN 3 หรือมะเร็ง</b> และ cytology ซ้ำที่ปกติก็ไม่ลบล้างผล HSIL เดิม — จะถูกถ้าเป็นหญิง <b>22 ปี</b> cytology เป็น LSIL ซึ่ง RTCOG ให้ติดตามทุก 6 เดือน 2 ครั้ง",
"C":"Hysterectomy <b>เกินโรคและเสี่ยงพลาดมะเร็ง</b>เพราะยังไม่มีพยาธิ ถ้าเป็นระยะลุกลาม การตัดแบบธรรมดาจะไม่พอ — จะถูกถ้าเป็นหญิง 46 ปี มีบุตรพอแล้ว cone ยืนยัน <b>SCC stage IA1 ไม่มี LVSI</b>",
"D":"LEEP ทันที (<b>see-and-treat</b>) ทำได้ใน HSIL อายุ ≥25 ที่ไม่ตั้งครรภ์และมีบุตรพอแล้ว แต่ไม่ใช่ขั้นมาตรฐานของทุกราย — จะถูกถ้าเป็นหญิง 40 ปี ผล <b>HSIL ร่วมกับ HPV 16 บวก</b> และเข้าใจความเสี่ยงการตัดเกิน"},
trap="อ่าน <b>HSIL</b> เท่ากับ CIN 3 แล้วกระโดดไป LEEP หรือไม่เห็นคำว่า colposcopy จึงคิดว่าไม่มีในช้อย — ข้อความ <b>acetic acid + กำลังขยาย + biopsy</b> คือ colposcopy-directed biopsy นั่นเอง",
summary=[
"HSIL cytology → <b>colposcopy + directed biopsy</b> ทุกราย ไม่ว่าผล HPV จะบวกหรือลบ",
"Acetic acid ทำให้ acetowhite; <b>Lugol iodine</b> ไม่ติดบริเวณที่ไม่มี glycogen",
"จุดที่น่ากลัว: ฝ้าขาวหนา <b>coarse punctation/mosaic</b> และ atypical vessel (สงสัยลุกลาม)",
"เห็น TZ ไม่ครบ (<b>type 3</b>) → endocervical sampling และมักต้องตัดเป็นรูปกรวยเพื่อวินิจฉัย",
"ชิ้นเนื้อ CIN 2–3 → <b>LEEP/cone</b>; ชิ้นเนื้อ ≤CIN 1 → ทบทวนผลหรือติดตามใกล้ชิด",
"อายุ &lt;25 หรือตั้งครรภ์: <b>ไม่ทำ see-and-treat</b>; หญิงตั้งครรภ์ส่องกล้องได้แต่ห้ามขูด endocervix",
"หลังรักษา CIN 2–3: <b>HPV-based test ที่ 6 เดือน</b> แล้วติดตามต่ออย่างน้อย 25 ปี"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่และแผนภูมิ HSIL ที่แปะให้เริ่มที่ colposcopy · แผนภูมินั้นยอมรับ see-and-treat ด้วย ช้อย D จึงไม่ผิดเสียทีเดียว ส่วนที่จด <b>NILM F/U 3 ปี</b> ต่างจาก RTCOG ที่ใช้ 2 ปี",
mnemonic="<b>\"HSIL: ป้ายกรด ส่องกล้อง ตัดตรงจุด\"</b>",
guide="RTCOG GY 68-038 Gynecologic Cancer Screening (2568); ASCCP Risk-Based Management Consensus Guidelines 2019; Berek & Novak's Gynecology 17th ed. (2025) — Cervical intraepithelial neoplasia",
variants=[
"หญิง 34 ปี ชิ้นเนื้อจาก colposcopy เป็น CIN 3 เห็น TZ ครบ → <b>LEEP</b> แล้วติดตามด้วย HPV-based test",
"หญิงตั้งครรภ์ 20 สัปดาห์ cytology HSIL → <b>colposcopy ± biopsy</b> รักษาหลังคลอดหากไม่ลุกลาม",
"หญิง 41 ปี HSIL ส่องแล้วรอยโรคขึ้นไปใน canal มองไม่สุด → <b>diagnostic excision</b>",
"หลัง LEEP เพราะ CIN 3 ได้ 6 เดือน ตรวจอะไร → <b>HPV-based testing</b>"])
R(K,rec='ตัวพิมพ์: "25. ได้ผล HSIL ทำอะไรดี" · ช้อย: 1. random biopsy · 2. hysterectomy · 3. LEEP · 4. acetic acid-guided biopsy under microscope · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "ได้ผล HSIL ทำอะไรดี" "ถ้าผล HSIL จาก cytology (screening)" · ช้อย 1–3 เหมือนเดิม · <b>4. acetic acid-guided biopsy under microscope (ตัวแดง = คำตอบ) (colposcopy) (ตัวน้ำเงิน)</b> · ตัวน้ำเงิน: Cytology(PAP) NILM -&gt; F/U 3y · ASC-US -&gt; prefer Reflex HPV · LSIL -&gt; Colpo +/- biopsy · ASC-H -&gt; Colpo + biopsy · HSIL -&gt; Colpo + biopsy · SCC -&gt; Colpo + biopsy · แผนภูมิที่ 4 แนวทางการดูแลรักษาสตรีที่ผลเซลล์วิทยาเป็น HSIL: HSIL → Colposcopy และ Endocervical sampling (ECS) → Adequate colposcopy, TZ type 1, 2 → CDB ≤CIN 1 (cytology ทุก 6 เดือน 4 ครั้ง หรือ co-testing ที่ 6, 18 และ 30 เดือน หรือตัดปากมดลูกเป็นรูปกรวยเพื่อการวินิจฉัย) / CDB ≥CIN 2 (ตัดปากมดลูกออกเป็นรูปกรวยเพื่อการวินิจฉัย) · TZ type 3 หรือ Inadequate colposcopy → ตัดปากมดลูกออกเป็นรูปกรวยเพื่อการวินิจฉัย · อีกทาง: ตัดปากมดลูกออกเป็นรูปกรวยด้วยห่วงลวดไฟฟ้า (see and treat approach) · ผลติดตามปกติทุกครั้ง → co-testing 3 ปี หรือ cytology 1 ปี; ≥ASC-H → colposcopy')

K='SI133|Ro401|2'
F(K,
interp="หญิงมี<b>ตุ่มน้ำเป็นกลุ่ม (grouped vesicles)</b> ที่อวัยวะเพศ ร่วมกับตกขาวและ<b>ต่อมน้ำเหลืองขาหนีบโต</b> → ถามเชื้อก่อโรค ใช้ชนิดของรอยโรคเริ่มต้นเป็นตัวแยก genital ulcer disease",
why="ตุ่มน้ำใสเป็นกลุ่มบนฐานแดงเป็นลักษณะของ <b>HSV</b> ไวรัสทำลาย keratinocyte จนเกิดน้ำใต้ผิว แตกง่ายกลายเป็น<b>แผลตื้นหลายแผล เจ็บมาก</b> · การติดเชื้อครั้งแรกมักมีไข้ ปวดเมื่อย ต่อมน้ำเหลืองขาหนีบโตเจ็บสองข้าง และ <b>HSV cervicitis</b> ทำให้มีตกขาวได้ จากนั้นไวรัสแฝงใน sacral ganglia แล้วกลับเป็นซ้ำ · ในกลุ่มแผลที่อวัยวะเพศมีเพียง HSV ที่เริ่มด้วย vesicle ยืนยันด้วย <b>NAAT/PCR จากก้นแผล</b>",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่จดว่า <b>\"กลุ่มตุ่มน้ำใส (vesicles) แตกกลายเป็น shallow painful ulcers\"</b>",
wrong={
"B":"Klebsiella granulomatis ทำให้เกิดแผล<b>แดงสดเหมือนเนื้อวัว ไม่เจ็บ เลือดออกง่าย</b> ลามช้า ไม่มี vesicle และไม่ค่อยมีต่อมน้ำเหลืองโตจริง — จะถูกถ้าเป็นหญิง 35 ปี แผลนูนแดงสดเรื้อรัง 2 เดือน และย้อมพบ <b>Donovan body</b>",
"C":"C. trachomatis L1–L3 เริ่มด้วยแผลเล็กที่<b>หายเร็วจนไม่ทันสังเกต</b> แล้วเด่นที่ต่อมน้ำเหลืองอักเสบเป็น bubo ข้างเดียว — จะถูกถ้าเป็นหญิง 28 ปี ขาหนีบบวมเจ็บเป็นหนอง มี <b>groove sign</b> และ NAAT พบ chlamydia",
"D":"T. pallidum ระยะแรกเป็น <b>chancre แผลเดี่ยว ขอบแข็ง ก้นสะอาด ไม่เจ็บ</b> และต่อมน้ำเหลืองโตไม่เจ็บ — จะถูกถ้าเป็นหญิง 26 ปี แผลเดี่ยวขอบนูนแข็งที่ labia ไม่เจ็บ และ <b>dark-field พบ spirochete</b>",
"E":"H. ducreyi ให้แผลเจ็บเหมือนกัน แต่เริ่มจาก papule/pustule แล้วเป็น<b>แผลลึกขอบรุ่ย ก้นมีหนองเนื้อตาย</b> ไม่ผ่านระยะตุ่มน้ำ — จะถูกถ้าเป็นหญิง 30 ปี แผลลึกเจ็บก้นสกปรกพร้อม <b>bubo เป็นหนอง</b> และ PCR HSV ลบ"},
trap="เห็น <b>lymphadenopathy</b> แล้วโยงไป LGV หรือ chancroid — ต่อมน้ำเหลืองโตพบได้เกือบทุกโรคในกลุ่มนี้ ตัวชี้ขาดคือ<b>รอยโรคเริ่มแรก</b>: มี vesicle เป็นกลุ่ม = HSV เท่านั้น",
summary=[
"Grouped vesicles → <b>แผลตื้นหลายแผล เจ็บ</b> = genital herpes จาก HSV-2 หรือ HSV-1",
"แยกด้วยความเจ็บ — แผล<b>เจ็บ: HSV, chancroid</b>; แผล<b>ไม่เจ็บ: syphilis, LGV, granuloma inguinale</b>",
"ระยะฟักตัว HSV <b>2–12 วัน</b>; primary infection รุนแรงและหายช้ากว่าการกลับเป็นซ้ำ",
"ตรวจ: <b>NAAT/PCR</b> ไวที่สุด รองลงมาคือ viral culture; <b>Tzanck smear ไวต่ำ</b> และแยกชนิดไม่ได้",
"ครั้งแรก: <b>acyclovir 400 mg วันละ 3 ครั้ง 7–10 วัน</b> หรือ valacyclovir 1 g วันละ 2 ครั้ง",
"แผลที่อวัยวะเพศทุกราย<b>ตรวจ syphilis และ HIV</b> ร่วมด้วย เพราะติดร่วมกันได้",
"ระวัง <b>ปัสสาวะไม่ออก</b> จากเจ็บแผลหรือ sacral radiculitis และ aseptic meningitis"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ที่ทำตัวแดง Herpes genitalis และคำว่า vesicles เป็นลักษณะเฉพาะ · ช้อย E (chancroid) <b>แต่งเติมภายหลัง</b> เพราะไฟล์จดไว้ 4 ช้อย แต่ไม่กระทบคำตอบ",
mnemonic="<b>\"Vesicle เป็นพวง = Herpes พวงเดียวเท่านั้น\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Genital Herpes, Diseases Characterized by Genital Ulcers; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิง 24 ปี แผลตื้นเจ็บหลายแผลครั้งแรก มีไข้ ปัสสาวะไม่ออก → <b>primary genital herpes</b> ให้ acyclovir และใส่สายสวน",
"หญิงครรภ์ 39 สัปดาห์ เจ็บครรภ์และมีตุ่มน้ำที่ vulva → <b>cesarean delivery</b>",
"แผลเดี่ยวไม่เจ็บ RPR ยังลบ ตรวจอะไรได้ → <b>dark-field หรือตรวจ RPR ซ้ำใน 2–4 สัปดาห์</b>",
"ชาย 30 ปี bubo ขาหนีบเหนือและใต้ inguinal ligament → <b>LGV ให้ doxycycline 21 วัน</b>"])
R(K,rec='ตัวพิมพ์: "2. Group of vesicles at genitalia, discharge, lymphadenopathy. What is microbes" · ช้อย: 1. Herpes genitalia · 2. Primary syphilis · 3. Lymphogranuloma venereum · 4. Granuloma inguinale · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดิม · <b>1. Herpes genitalia (ตัวแดง = คำตอบ)</b> ตัวน้ำเงิน "ลักษณะเด่นคือ กลุ่มตุ่มน้ำใส (vesicles) แตกกลายเป็น shallow painful ulcers ร่วมกับ inguinal lymphadenopathy และอาจมี vaginal + cervical discharge ได้" + ภาพแผลตื้นหลายแผลที่ vulva · 2. Primary syphilis "มักเป็น chancre แผลเดี่ยว ขอบแข็ง ไม่เจ็บ + painless lymphadenopathy" + ภาพ "Newly formed syphilis ulcer." · 3. Lymphogranuloma venereum "มักเริ่มด้วย แผลตื้นเล็ก ๆ หายเร็ว ไม่ใช่ vesicle และเด่นที่ inguinal lymphadenitis แบบ buboes" + ภาพรอยโรคบริเวณ vulva/ขาหนีบ · 4. Granuloma inguinale "มักเป็น แผลเรื้อรัง เนื้อแดงสด bleed easily ไม่มี vesicle และไม่ค่อยเจอ lymphadenopathy" + ภาพแผลแดงจาก DermNet')

K='SI133|Ro401|4'
F(K,
interp="ตกขาว<b>เหม็นมากขึ้นหลังร่วมเพศ</b> สีเทาบาง <b>pH &gt;4.5 และ clue cells จำนวนมาก</b> → ถามการวินิจฉัย ให้นับว่าครบเกณฑ์ Amsel 3 ใน 4 ข้อหรือไม่",
why="Bacterial vaginosis คือการที่ <b>Lactobacillus ซึ่งสร้าง lactic acid ลดลง</b> แล้ว Gardnerella กับ anaerobe เพิ่มแทน pH จึงสูงขึ้น · anaerobe สร้าง amine ที่ระเหยเมื่อเจอด่าง น้ำอสุจิเป็นด่าง กลิ่นคาวปลาจึง<b>แรงขึ้นหลังร่วมเพศ</b> หลักเดียวกับ whiff test · <b>Amsel ≥3 ใน 4</b>: ตกขาวบางเนื้อเดียว, pH &gt;4.5, whiff บวก, clue cell &gt;20% ของ epithelial cell รายนี้มี 3 ข้อแล้วจึงพอวินิจฉัย และเยื่อบุไม่อักเสบ WBC จึงน้อย",
tail="ไฟล์เฉลย C ตรงกับรุ่นพี่ที่จดว่า <b>\"ตาม Amsel criteria เป๊ะๆ\"</b>",
wrong={
"A":"Candidiasis เด่นที่<b>คันและแสบ</b> ตกขาวขาวข้นเป็นก้อนเกาะผนัง ไม่มีกลิ่นคาว และ pH ปกติ — จะถูกถ้าเป็นหญิง 27 ปี เพิ่งกิน amoxicillin คันมาก ตกขาวเหมือนนมบูด <b>pH 4.0 และ KOH พบ pseudohyphae</b>",
"B":"Gonorrhoea ติดที่ <b>endocervix และท่อปัสสาวะ</b> จึงเป็นหนองจาก os ไม่ใช่ตกขาวเทาบางที่มี clue cell — จะถูกถ้าเป็นหญิง 23 ปี หนองเหลืองจาก os แตะแล้วเลือดออก และ <b>Gram stain พบ intracellular diplococci</b>",
"D":"Chlamydia มัก<b>ไม่มีอาการ</b>หรือเป็น mucopurulent cervicitis กับเลือดหลังร่วมเพศ ไม่ทำให้ pH และกลิ่นเปลี่ยนแบบนี้ — จะถูกถ้าเป็นหญิง 21 ปี cervix บวมแดงแตะเลือดออก WBC มาก และ <b>NAAT บวก</b>",
"E":"Trichomoniasis มี pH สูงและเหม็นเหมือนกัน แต่ตกขาว<b>เหลืองเขียวเป็นฟอง</b> คัน และมี WBC มาก — จะถูกถ้าเป็นหญิง 30 ปี ช่องคลอดแดง ตกขาวเป็นฟอง และ wet smear พบ <b>เชื้อมี flagella กระตุกไปมา</b>"},
trap="<b>pH &gt;4.5 กับกลิ่นเหม็น</b>พบได้ทั้ง BV และ trichomoniasis และคำว่าหลังร่วมเพศชวนให้คิดถึง STI — ตัดสินที่กล้อง: <b>clue cell มาก WBC น้อย = BV</b>; WBC มากกับเชื้อเคลื่อนไหว = trichomonas",
summary=[
"Amsel <b>≥3 ใน 4</b>: thin homogeneous discharge, pH &gt;4.5, whiff บวก, clue cell &gt;20%",
"<b>Clue cell</b> = squamous epithelial cell ที่มีแบคทีเรียเกาะจนขอบเซลล์มองไม่ชัด",
"มาตรฐานทางห้องแล็บคือ <b>Nugent score 7–10</b> จาก Gram stain (4–6 = intermediate)",
"รักษาเมื่อมีอาการ: <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b> หรือ gel 0.75% 5 วัน หรือ clindamycin cream 2% 7 วัน",
"ปัจจัยเสี่ยง: <b>สวนล้างช่องคลอด คู่นอนใหม่หรือหลายคน</b> ไม่ใช้ถุงยาง และสูบบุหรี่",
"ผลที่ตามมา: เสี่ยง <b>PID หลังหัตถการ ติด HIV/STI ง่ายขึ้น</b> และคลอดก่อนกำหนด",
"ครั้งแรก<b>ไม่ต้องรักษาคู่นอน</b>เป็น routine; ACOG 2025 ให้พิจารณาเมื่อเป็นซ้ำและมีอาการ"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ครบ Amsel 3 ข้อโดยไม่ต้องรอ whiff test ตรงคีย์รุ่นพี่ที่แปะตารางเกณฑ์ไว้ · รุ่นพี่แยก trichomoniasis ด้วย <b>ไม่พบ clue cell</b> แต่จริง ๆ อาจพบร่วมกันได้ จึงควรหาเชื้อเคลื่อนไหวด้วย",
mnemonic="<b>\"คาวปลา เทาบาง pH เกิน clue cell — 3 ใน 4 คือ BV\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Bacterial Vaginosis; ACOG Clinical Practice Update (2025) — BV partner therapy; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิง 29 ปี BV กลับเป็นซ้ำครั้งที่ 3 ในคู่นอนชายประจำ → <b>รักษาพร้อมคู่นอน (oral + topical)</b>",
"หญิงตั้งครรภ์ 14 สัปดาห์ BV มีอาการ → <b>metronidazole ให้ได้</b>",
"หญิง 32 ปี ตรวจ Pap smear พบ clue cell โดยบังเอิญ ไม่มีอาการ ไม่ตั้งครรภ์ → <b>ไม่ต้องรักษา</b>",
"หญิง 24 ปี Gram stain ตกขาวได้ Nugent score 8 → <b>bacterial vaginosis</b>"])
R(K,rec='ตัวพิมพ์: "4. 37. Malodorous discharge worsening after sexual intercourse · wet smear : thin greyish discharge, pH &gt;4.5, numerous clue cell · What is diagnosis?" · ช้อย: 1. Bacterial vaginosis · 2. Vaginal candidiasis · 3. Trichomoniasis · 4. Chlamydia · 5. Gonorhoeae · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดิม · <b>1. Bacterial vaginosis (ตัวแดง = คำตอบ)</b> ตัวน้ำเงิน "ตาม Amsel criteria เป๊ะๆ" · ตาราง TABLE 3 Amsel Diagnostic Criteria for Bacterial Vaginosis: Thin, homogenous discharge · Positive whiff test (amine odor เมื่อผสม 10% potassium hydroxide) · Clue cells present on microscopy · Vaginal pH &gt;4.5 · "Three out of four criteria must be met; establishes accurate diagnosis of bacterial vaginosis in 90% of affected women." · 2. Vaginal candidiasis "ตกขาวขาวข้นเป็นก้อนคล้าย cottage cheese, คันมาก, pH ปกติ ≤4.5, wet smear เห็น yeast หรือ pseudohyphae" · 3. Trichomoniasis "ตกขาวสีเหลือง-เขียว มีฟอง มีกลิ่น, pH &gt;4.5, wet smear เห็น motile trichomonads ไม่พบ clue cell" · 4+5 "มักสัมพันธ์กับ mucopurulent cervicitis มากกว่า ไม่ใช่ตกขาวสีเทามีกลิ่น และไม่พบ clue cell"')

K='SI133|Ro401|9'
F(K,
interp="หญิงมี<b>เจ็บเมื่อโยกปากมดลูกกับตกขาว</b> ภาพรวมเข้ากับ <b>PID</b> → ถามสิ่งที่ต้องทำ<b>ก่อนเป็นอันดับแรก</b> ไม่ใช่ถามยารักษา จึงต้องคิดว่าอะไรเปลี่ยนการวินิจฉัยและความปลอดภัย",
why="CMT เกิดจากเยื่อบุช่องท้องในเชิงกรานระคาย จึงพบใน <b>ectopic pregnancy</b> ได้เหมือน PID ซึ่งพลาดแล้วอันตรายถึงชีวิต · การตรวจ <b>urine/serum hCG</b> ได้ผลในไม่กี่นาทีและเปลี่ยนทุกอย่างต่อจากนั้น: ผลบวกต้องหา ectopic ด้วย TVS และ PID ในครรภ์ต้องนอน รพ. ให้ยา IV รวมทั้ง<b>เลี่ยง doxycycline</b> · ผลลบและมี minimum criteria ≥1 ข้อ → เริ่ม <b>empirical antibiotics ทันที</b>ไม่รอผลเชื้อ",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่จดว่า <b>\"ก่อนจะทำอะไรต่อต้อง rule out pregnancy ก่อน\"</b>",
wrong={
"A":"Fowler's position ให้นั่งศีรษะสูงเพื่อให้<b>หนองรวมใน cul-de-sac</b> เป็นการดูแลประคับประคอง ไม่ช่วยวินิจฉัย — จะถูกถ้าเป็นหญิง 32 ปี hCG ลบ ได้ยา IV รักษา <b>PID ที่มี pelvic peritonitis</b> อยู่แล้ว และถามการจัดท่า",
"B":"ESR/CRP เป็น<b>เกณฑ์เสริม</b>ที่เพิ่มความจำเพาะของ PID แต่ไม่จำเพาะโรคและแยก ectopic ไม่ได้ จึงไม่ใช่ขั้นแรก — จะถูกถ้าเป็นหญิง 30 ปี <b>hCG ลบแล้ว</b> อาการก้ำกึ่ง และต้องการหลักฐานการอักเสบเพิ่ม",
"C":"Empirical antibiotics คือการรักษาที่ถูกของ PID และไม่ควรช้า แต่ต้อง<b>รู้ผล hCG ก่อน</b>เพราะเปลี่ยนทั้งโรคและยา — จะถูกถ้าเป็นหญิง 24 ปี CMT กับ adnexal tenderness ที่ <b>pregnancy test ลบ</b> และไม่มีโรคอื่นอธิบาย",
"E":"Laparoscopy ยืนยัน salpingitis ได้ตรงที่สุด แต่<b>ต้องดมยาและรุกล้ำ</b> ใช้เมื่อวินิจฉัยไม่ชัดหรือรักษาไม่ดีขึ้น — จะถูกถ้าเป็นหญิง 28 ปี hCG ลบ ได้ยา IV ครบ <b>72 ชม. แล้วไม่ดีขึ้น</b> และแยกไส้ติ่งอักเสบไม่ได้"},
trap="วินิจฉัย PID ได้แล้วรีบเลือก <b>empirical antibiotics</b> เพราะจำว่าห้ามรอ — คำว่า <b>next</b> ในหญิงวัยเจริญพันธุ์ที่ปวดท้องน้อยคือ <b>hCG</b> เสมอ ให้เช็กก่อนว่ามีผลการตั้งครรภ์มาหรือยัง",
summary=[
"หญิงวัยเจริญพันธุ์ปวดท้องน้อย/CMT → <b>pregnancy test ก่อนทุกราย</b> แม้คุมกำเนิดหรือทำหมันแล้ว",
"PID minimum criteria <b>≥1 ข้อ</b>: cervical motion, uterine หรือ adnexal tenderness",
"เกณฑ์เสริม: <b>ไข้ &gt;38.3 °C</b>, mucopurulent discharge, WBC มาก, ESR/CRP สูง, พบเชื้อ gonorrhea หรือ chlamydia",
"OPD: <b>ceftriaxone 500 mg IM + doxycycline + metronidazole 14 วัน</b>",
"Admit: <b>ตั้งครรภ์ TOA</b> อาการหนัก อาเจียน กินยาไม่ได้ แยกโรคผ่าตัดไม่ได้ หรือยากินไม่ได้ผล",
"ประเมินซ้ำใน <b>72 ชม.</b>; ไม่ดีขึ้น → ทบทวนวินิจฉัย ทำ ultrasound หา TOA และให้ยา IV",
"ใส่ IUD อยู่<b>ไม่ต้องถอดทันที</b>; พิจารณาถอดถ้าไม่ดีขึ้นใน 48–72 ชม."],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ซึ่งเขียนต่อท้ายช้อย empirical antibiotic ว่า <b>\"ถ้าไม่ท้องตอบข้อนี้\"</b> · ในทางปฏิบัติทำสองอย่างติดกันได้ แต่ลำดับแรกยังเป็น hCG",
mnemonic="<b>\"ปวดท้องน้อยหญิงวัยเจริญพันธุ์: hCG ก่อน ยาทีหลัง\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Pelvic Inflammatory Disease; ACOG Practice Bulletin 193 (2018) — Tubal Ectopic Pregnancy; Williams Gynecology 4th ed. (2020) — Gynecologic infection",
variants=[
"หญิง 26 ปี CMT hCG บวก TVS โพรงมดลูกว่างและมีก้อนข้างรังไข่ → <b>ectopic pregnancy</b>",
"หญิง 30 ปี PID ร่วมกับก้อน 7 cm มีหนองข้างมดลูก → <b>นอน รพ. ให้ยา IV (TOA)</b>",
"หญิงตั้งครรภ์ 9 สัปดาห์สงสัย PID ต้องเลี่ยงยาใด → <b>doxycycline</b>",
"ชายที่เป็นคู่นอนของหญิง PID ภายใน 60 วันก่อนมีอาการ และไม่มีอาการ → <b>ตรวจและรักษา GC/CT เลย</b>"])
R(K,rec='ตัวพิมพ์: "9. Cervical tenderness, PV found discharge from vagina (โจทย์ให้มาคล้ายๆ PID) What should do next?" · ช้อย: 1. Empirical antibiotic · 2. pregnancy test · 3. ESR CRP · 4. Fowler position · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์เดิม (เลข 9 วงกลมแดง) · 1. Empirical antibiotic "ถ้าไม่ท้องตอบข้อนี้" · <b>2. pregnancy test (ตัวแดง = คำตอบ) "ก่อนจะทำอะไรต่อต้อง rule out pregnancy ก่อน"</b> · 3. ESR CRP · 4. Fowler position')

K='SI133|Ro401|22'
F(K,
interp="ตกขาว<b>มาก เป็นฟอง เหม็น</b> และ wet smear เห็น<b>เชื้อมี flagella เคลื่อนที่แบบกระตุก (jerky)</b> → ถามการวินิจฉัย ลักษณะการเคลื่อนไหวนี้จำเพาะกับเชื้อเดียว",
why="<b>Trichomonas vaginalis</b> เป็น protozoa รูปลูกแพร์ ขนาดใกล้เคียงเม็ดเลือดขาว มี flagella ด้านหน้า 4 เส้นและเส้นที่ห้าใน undulating membrane จึง<b>กระตุกและหมุนตัว</b>ใน saline ที่ยังอุ่น · เชื้อเกาะและทำลาย squamous epithelium เกิดการอักเสบ WBC มาก pH &gt;4.5 ตกขาวเหลืองเขียวเป็นฟอง · ต้องส่องทันทีเพราะเชื้อหยุดเคลื่อนไหวเร็ว และ <b>wet mount ไวเพียงราว 50–65%</b> ผลลบจึงควรส่ง NAAT",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ตอบ Trichomoniasis และจด <b>\"Treat ด้วย metronidazole\"</b>",
wrong={
"B":"Candida เป็นเชื้อรา <b>ไม่มี flagella และไม่เคลื่อนที่</b> ใน KOH เห็น budding yeast กับ pseudohyphae และตกขาวเป็นก้อนไม่เหม็น — จะถูกถ้าเป็นหญิง 34 ปี เบาหวานคุมไม่ดี คันมาก และ <b>KOH พบ pseudohyphae</b>",
"C":"Gonococcal cervicitis ให้<b>หนองจาก endocervix</b> เชื้อเป็น diplococci อยู่ใน PMN ต้องย้อม Gram ไม่เห็นเชื้อว่ายใน saline — จะถูกถ้าเป็นหญิง 22 ปี หนองจาก os ปัสสาวะแสบ และ <b>NAAT พบ N. gonorrhoeae</b>",
"D":"Atrophic vaginitis เกิดจาก estrogen ต่ำ เยื่อบุบางซีด smear เด่นที่ <b>parabasal cell</b> และ WBC โดยไม่มีเชื้อเคลื่อนไหว — จะถูกถ้าเป็นหญิง 63 ปี ช่องคลอดแห้ง แสบ เจ็บเวลาร่วมเพศ และ <b>rugae หาย</b>",
"E":"BV มีกลิ่นและ pH สูงเหมือนกัน แต่ตกขาวเทาบาง WBC น้อย และเห็น <b>clue cell</b> แทนเชื้อมี flagella — จะถูกถ้าเป็นหญิง 28 ปี กลิ่นคาวปลาหลังร่วมเพศ <b>whiff บวกและ clue cell 50%</b> ไม่มีเชื้อว่าย"},
trap="จำว่า<b>กลิ่นเหม็น + pH สูง = BV</b> จนมองข้ามผลกล้อง ทั้งสองโรคมีอาการซ้อนกันและพบร่วมกันได้ — คำที่ปิดคำตอบคือ <b>motile, flagellated, jerky</b> ซึ่งไม่มีในแบคทีเรียหรือเชื้อรา",
summary=[
"<b>Jerky/twitching motility</b> ใน saline wet mount = Trichomonas vaginalis",
"อาการ: ตกขาว<b>เหลืองเขียวเป็นฟอง</b> เหม็น คัน แสบ; ราวครึ่งหนึ่งขึ้นไปอาจ<b>ไม่มีอาการ</b>",
"<b>Strawberry cervix</b> (colpitis macularis) ค่อนข้างจำเพาะ แต่เห็นด้วยตาเปล่าเพียงราว 2% ส่วน colposcopy เห็นได้บ่อยกว่ามาก",
"ตรวจที่ไวที่สุดคือ <b>NAAT</b>; wet mount ต้องส่องสดภายในราว 10–20 นาที",
"หญิง: <b>metronidazole 500 mg วันละ 2 ครั้ง 7 วัน</b>; ชาย: 2 g ครั้งเดียว; ทางเลือก tinidazole 2 g",
"เป็น <b>STI: รักษาคู่นอนพร้อมกัน</b> งดร่วมเพศจนหายทั้งคู่ และตรวจ GC, CT, syphilis, HIV",
"ผู้หญิงตรวจซ้ำภายใน <b>3 เดือน</b>หลังรักษา เพราะติดซ้ำบ่อยแม้คู่นอนได้ยาแล้ว"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ตอบตรงกันและสไลด์ที่แปะขีดเส้นใต้ <b>jerky movement</b> · ไฟล์จดได้เพียงคำนี้กับคำตอบ โจทย์และช้อยที่เหลือแต่งเติม ส่วนขนาดยาหญิงปัจจุบันใช้ 7 วัน",
mnemonic="<b>\"Trich = Twitch\"</b> เชื้อกระตุก ตกขาวฟอง รักษาทั้งคู่",
guide="CDC STI Treatment Guidelines 2021 — Trichomoniasis; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิง 25 ปี ตกขาวเป็นฟอง pH 6 wet mount ไม่พบเชื้อ ตรวจอะไรต่อ → <b>NAAT for T. vaginalis</b>",
"หญิง 35 ปี ติดเชื้อ HIV ตรวจพบ trichomoniasis → <b>metronidazole 500 mg bid 7 วัน</b>",
"รักษาแล้ว 1 เดือนกลับมาเป็นอีก สามีไม่เคยได้ยา → <b>ติดซ้ำ รักษาทั้งคู่</b>",
"หญิงตั้งครรภ์ 12 สัปดาห์ ตกขาวเป็นฟองและพบ trichomonads → <b>metronidazole ให้ได้</b>"])
R(K,rec='ตัวพิมพ์: "22. jerky movement" · ช้อยที่จดได้: 1. Trichomoniasis · ไม่มีช้อยอื่น ลายมือ หรือไฮไลต์',
key_='ตัวพิมพ์: "22. jerky movement" · <b>1. Trichomoniasis (ตัวแดง = คำตอบ)</b> · ตัวน้ำเงิน "Treat ด้วย metronidazole" · สไลด์ Vaginal Trichomoniasis: "เชื้อ Trichomonas vaginalis ขนาดใกล้เคียงเม็ดเลือดขาว มี flagella 5 เส้น เคลื่อนไหวแบบ <u>jerky movement</u> แบ่งตัวแบบ binary fission และเป็น facultative anaerobe กินแบคทีเรียโดย phagocytosis" "เชื้อนี้พบได้เฉพาะในคน" พร้อมภาพเชื้อย้อมสีและภาพ cervix แดงมีตกขาว · ลายมือ: "STD + รักษา partner" และ "ตกขาวมีฟอง"')
S('SI129|Ro411–412|19',K,
tail="ไฟล์เฉลย A พร้อมบันทึกจากห้องสอบว่า <b>\"ส่องกล้อง wet preparation เจอ jerky movement\"</b>",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ผลส่องสดที่เห็นเชื้อกระตุกพอวินิจฉัยได้ ช้อย E ไม่มีเชื้อเคลื่อนไหว · ผู้จดไม่ได้จดช้อย ช้อยทั้งหมดจึงมาจากไฟล์รวม ซึ่งแนะนำให้<b>รักษาคู่นอน</b>ตรงกับ CDC 2021")
S('SI128|Ro405–406|2',K,
tail="ไฟล์เฉลย A · บันทึกว่า <b>\"sexually active yellowish discharge, wet smear immature squamous cells, jerky movement\"</b>",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — บันทึกปีนี้มีทั้งตกขาวเหลือง เพศสัมพันธ์ และ jerky movement · <b>immature squamous cells</b> (parabasal) ที่จดไว้มาจากเยื่อบุถูกทำลายจากการอักเสบ อย่าพลิกไปตอบช้อย D เพราะเห็นเชื้อเคลื่อนไหว")

K='SI133|Ro402|1'
F(K,
interp="หญิง 25 ปี มี<b>ก้อนขอบไม่เรียบ ไม่เจ็บ</b> ที่ labia majora นาน 2 สัปดาห์ → ถามโรคที่น่าจะเป็นที่สุด ต้องแยก<b>ก้อนนูน</b>ออกจาก<b>แผล</b> และแยกเจ็บหรือไม่เจ็บ",
why="Condyloma acuminata เกิดจาก <b>HPV 6 และ 11</b> (ราว 90%) กระตุ้นให้เยื่อบุหนาตัวเป็นติ่งย่อย ๆ จึงเห็นเป็น<b>ก้อนผิวขรุขระคล้ายหงอนไก่/ดอกกะหล่ำ</b> ขอบไม่เรียบ นุ่ม ไม่เจ็บ อาจคันเล็กน้อย และค้างอยู่หลายสัปดาห์ถึงเดือน · ช้อยอื่นเป็นแผลหรือฝีจึงไม่เข้ากับคำว่า mass · วินิจฉัยด้วยตาได้ ตัดชิ้นเนื้อเมื่อ<b>ไม่ชัด มีสีคล้ำ แข็ง เป็นแผล เลือดออก</b> หรือรักษาแล้วไม่ดีขึ้น",
tail="ไฟล์เฉลย B ตรงกับรุ่นพี่ที่ไฮไลต์และจดว่า <b>\"irregular border ไม่เจ็บ อยู่นาน\"</b>",
wrong={
"A":"Behçet disease ให้<b>แผลร้อนในเจ็บ เป็น ๆ หาย ๆ</b> ที่ปากและอวัยวะเพศ ก้นแผลเหลือง หายแล้วเป็นแผลเป็น ไม่ใช่ก้อน — จะถูกถ้าเป็นหญิง 27 ปี แผลเจ็บที่ vulva ร่วมกับ<b>แผลในปากซ้ำ ๆ และ uveitis</b>",
"C":"Primary syphilis ไม่เจ็บเหมือนกัน แต่เป็น <b>chancre แผลเดี่ยว ขอบเรียบนูนแข็ง ก้นสะอาด</b> และต่อมน้ำเหลืองโต — จะถูกถ้าเป็นหญิง 25 ปี แผลเดี่ยวไม่เจ็บขอบแข็งที่ labia และ <b>treponemal test บวก</b>",
"D":"Bartholin abscess อยู่ที่<b>ด้านล่างของปากช่องคลอด (4 หรือ 8 นาฬิกา)</b> บวมแดงร้อนและเจ็บมากในไม่กี่วัน — จะถูกถ้าเป็นหญิง 30 ปี ก้อนตึง 4 cm ข้างเดียวที่ 5 นาฬิกา <b>เดินไม่ไหวเพราะเจ็บ</b> 3 วัน",
"E":"Chancroid เป็น<b>แผลลึกเจ็บ ขอบรุ่ย ก้นมีหนอง</b> ร่วมกับ bubo ขาหนีบ จึงขัดทั้งคำว่า mass และ painless — จะถูกถ้าเป็นหญิง 29 ปี แผลเจ็บมากก้นสกปรก <b>ต่อมน้ำเหลืองขาหนีบเป็นหนอง</b>"},
trap="คำว่า <b>painless</b> ที่อวัยวะเพศทำให้ตอบ syphilis ทันที — chancre เป็น<b>แผลขอบเรียบ</b> ส่วนที่นี่เป็น<b>ก้อนขอบไม่เรียบ</b> แต่ก้อนแบนชื้นผิวเรียบให้คิดถึง condyloma lata ของ secondary syphilis",
summary=[
"ก้อนขรุขระนุ่ม ไม่เจ็บ = <b>condyloma acuminata</b> จาก HPV 6/11 ซึ่งเป็นชนิด low risk ไม่ก่อมะเร็ง",
"<b>Condyloma lata</b> แบน ชื้น ผิวเรียบ = secondary syphilis ตรวจ RPR และ treponemal test",
"ผู้ป่วยทาเอง: <b>imiquimod, podofilox, sinecatechins</b>; แพทย์ทำ: cryotherapy, TCA 80–90%, ตัดออก",
"ตั้งครรภ์: ใช้ <b>TCA, cryotherapy หรือผ่าตัด</b>; ห้าม podofilox/podophyllin และเลี่ยง imiquimod",
"กลับเป็นซ้ำบ่อยใน <b>3 เดือนแรก</b> เพราะรักษาก้อนแต่ไม่ได้กำจัดไวรัส",
"คัดกรองมะเร็งปากมดลูก<b>ตามรอบปกติ</b> หูดไม่ได้ทำให้ต้องตรวจถี่ขึ้น",
"วัคซีน HPV <b>4 และ 9 สายพันธุ์</b>ป้องกันหูดได้; คู่นอนควรมาตรวจหูดและ STI อื่นด้วย"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจปานกลางถึงสูง</b> — ตรงคีย์รุ่นพี่ที่ไฮไลต์ช้อยนี้และแปะภาพหูด · ที่ไม่เต็มเพราะคำบรรยายสั้นและไม่ได้บอกว่าเป็นแผลหรือไม่ ทางเวชปฏิบัติจึงควร<b>ตรวจ syphilis serology ร่วมด้วย</b>",
mnemonic="<b>\"Acuminata = แหลมขรุขระ (HPV) · Lata = แบนราบ (syphilis)\"</b>",
guide="CDC STI Treatment Guidelines 2021 — Anogenital Warts; Williams Gynecology 4th ed. (2020) — Gynecologic infection; Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections",
variants=[
"หญิงครรภ์ 20 สัปดาห์มีหูดเล็กหลายเม็ดที่ vulva → <b>TCA หรือ cryotherapy</b>",
"หญิง 58 ปี ก้อนขรุขระแข็งมีแผลที่ labia majora คันเรื้อรัง → <b>biopsy หา vulvar SCC</b>",
"ก้อนแบนชื้นหลายก้อนที่ vulva พร้อมผื่นฝ่ามือ → <b>condyloma lata ให้ benzathine penicillin</b>",
"HPV ชนิดที่พบในมะเร็งปากมดลูกมากที่สุด ไม่ใช่ชนิดที่ก่อหูด → <b>HPV 16 และ 18</b>"])
R(K,rec='ตัวพิมพ์: "1. A 25 year-old female, irregular-border mass at labia majora persist 2 week, painless. What is most diagnosis?" · ช้อย: 1. Behcet disease · 2. Condyloma acuminata · 3. Primary syphillis · 4. Bartholin abcess · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดิม · <b>2. Condyloma acuminata (ไฮไลต์เหลือง) "(เฉลย)"</b> · คำอธิบาย: 1. "Behcet disease เป็น recurrent painful aphthous ulcer ที่ labia minora มากกว่า (ไม่เป็น mass)" · 2. (ตัวแดง) "Condyloma acuminata เป็น irregular border ไม่เจ็บ อยู่นาน" · 3. "Primary syphilis เป็น Chancre (ulcer with indurated &lt;แข็ง&gt; border) มีขอบชัด ไม่ใช่ irregular-border, ถ้าเป็น secondary syphilis ถึงจะมี condyloma lata" · 4. "Bartholin abscess เป็นหนองที่ Bartholin\'s gland เจ็บมาก บวม แดง ร้อน acute onset (days)" · ภาพ: ก้อนหูดผิวขรุขระสีเทาหลายก้อนที่ปากช่องคลอดด้านล่าง')
save('A8_1')
