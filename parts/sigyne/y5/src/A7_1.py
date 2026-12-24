import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
K='SI133|Ro402|8'
F(K,
interp="ภาพ cervix เป็น<b>ก้อน exophytic ผิวขรุขระ เปื่อยยุ่ย มีเลือดออก</b> เห็นได้ด้วยตาเปล่า = สงสัย <b>invasive cervical cancer</b> → ถามขั้นถัดไป ต้องแยกว่าควรคัดกรองต่อหรือเอาชิ้นเนื้อยืนยันเลย",
why="การคัดกรอง (cytology, HPV) และ colposcopy ออกแบบไว้หารอยโรคที่<b>มองไม่เห็นด้วยตาเปล่า</b> เมื่อเห็นก้อนชัดแล้วคำถามจึงเหลือเพียงว่าเป็นมะเร็งชนิดใด คำตอบมาจาก <b>histology</b> เท่านั้น จึงตัดชิ้นเนื้อบางส่วนจากก้อน (<b>incisional/punch biopsy</b>) ทำได้ที่ OPD โดยเลือกขอบก้อนที่เนื้อยังดี เลี่ยงกลางแผลที่ necrosis เพราะอาจอ่านไม่ได้ ได้ผลแล้วจึงตรวจภายในและทวารหนักร่วมกับภาพถ่ายเพื่อ<b>กำหนด FIGO stage</b> และเลือกผ่าตัดหรือ CCRT",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่จดว่า <b>\"ตัดชิ้นเนื้อบริเวณรอยโรคบางส่วนไปตรวจ\"</b>",
wrong={
"A":"LEEP ตัด transformation zone ออกทั้งวงเพื่อ<b>วินิจฉัยและรักษา CIN 2–3</b> ทำบนก้อนมะเร็งจะเลือดออกมาก ตัดไม่หมด และรบกวนการประเมิน stage — จะถูกถ้าเป็นหญิง 34 ปี cervix ดูปกติด้วยตาเปล่า และชิ้นเนื้อจาก colposcopy เป็น <b>CIN 3</b>",
"B":"Colposcopy ขยายภาพเพื่อหาจุด acetowhite ใน cervix ที่<b>ดูปกติแต่ผลคัดกรองผิดปกติ</b> ก้อนที่เห็นชัดแล้วไม่ต้องใช้กล้องนำ — จะถูกถ้าเป็นหญิง 38 ปี cervix เรียบ ไม่มีก้อน แต่ผล Pap smear เป็น <b>HSIL</b>",
"C":"Cytology เป็นการคัดกรอง และในก้อนมะเร็งอาจ<b>ลบลวง</b>เพราะมีเลือด หนอง และเซลล์ตายบัง ผลปกติจึงตัดมะเร็งออกไม่ได้ — จะถูกถ้าเป็นหญิง 40 ปี ไม่มีอาการ <b>cervix เรียบปกติ</b> และครบกำหนดคัดกรองในที่ที่ไม่มี HPV test",
"E":"HPV test บอกเพียงว่า<b>ติดเชื้อหรือไม่</b> ผลบวกไม่ได้บอกว่าเป็นมะเร็ง และผลลบก็ไม่ทำให้เลิกตัดชิ้นเนื้อ — จะถูกถ้าเป็นหญิง 35 ปี ไม่มีอาการ cervix ปกติ มา<b>คัดกรองตามรอบ</b>"},
trap="เห็นคำว่า cervix แล้วไล่ตามลำดับ Pap → HPV → colposcopy → biopsy ทั้งที่ลำดับนั้นใช้กับ<b>ปากมดลูกที่ดูปกติ</b> — ให้ถามก่อนว่า <b>\"เห็นก้อนหรือแผลด้วยตาเปล่าไหม\"</b> ถ้าเห็นให้ข้ามไป biopsy ได้ทันที",
summary=[
"เห็น<b>ก้อนหรือแผลที่ cervix</b> → punch/incisional biopsy ทันที ไม่รอผลคัดกรอง",
"ตัดที่<b>ขอบก้อนซึ่งยังมีเนื้อดี</b> เลี่ยงส่วน necrosis และห้ามเลือดด้วย Monsel solution หรือ packing",
"อาการนำที่พบบ่อย: <b>postcoital bleeding</b> เลือดออกกะปริบกะปรอย ตกขาวเหม็นปนเลือด",
"ปวดหลังร้าวลงขา ขาบวม หรือ hydronephrosis ชี้ว่า<b>ลามถึงผนังเชิงกราน (IIIB)</b>",
"ชนิดที่พบมากสุดคือ <b>squamous cell carcinoma</b> รองลงมาคือ adenocarcinoma; HPV 16/18 รวมกันราว 70%",
"FIGO 2018 ใช้ตรวจร่างกาย<b>ร่วมกับภาพถ่ายและพยาธิ</b>; IB1 ≤2 cm, IB2 &gt;2–4 cm, IB3 &gt;4 cm",
"รักษาโดยย่อ: ระยะต้น → <b>radical hysterectomy + ต่อมน้ำเหลือง</b>; IB3, IIA2–IVA → <b>CCRT</b>"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ที่ระบุว่ารอยโรคแบบนี้ไม่ทำ cytology, HPV หรือ colposcopy ก่อน และตรง NCCN · ช้อย \"excisional biopsy\" ในไฟล์ rotate คือช้อย A ที่เว็บเติมวงเล็บ LEEP",
mnemonic="<b>\"เห็นก้อน = ตัดชิ้นเนื้อ · ไม่เห็นก้อน = คัดกรองแล้วค่อยส่อง\"</b>",
guide="NCCN Guidelines — Cervical Cancer (ฉบับปัจจุบัน); FIGO staging of carcinoma of the cervix uteri (2018); Berek & Novak's Gynecology 17th ed. (2025) — Cervical cancer; Williams Gynecology 4th ed. (2020) — Cervical cancer",
variants=[
"หญิง 50 ปี ก้อน 5 cm ที่ cervix ชิ้นเนื้อเป็น SCC ไม่ลาม parametrium → stage <b>IB3 รักษาด้วย CCRT</b>",
"ตัดชิ้นเนื้อจากก้อนแล้วรายงานว่า necrotic tissue ทั้งหมด → <b>ตัดซ้ำที่ขอบก้อน</b>",
"หญิงตั้งครรภ์ 16 สัปดาห์ พบก้อนเปื่อยที่ cervix → <b>biopsy ได้</b> แต่งดทำ ECC",
"หญิงเป็นมะเร็งปากมดลูก ultrasound พบ hydronephrosis ซ้าย → <b>อย่างน้อย stage IIIB</b>"])
S('SI133|Ro404|1',K,tail="ไฟล์เฉลย D ตรงกับคีย์รุ่นพี่ที่ไฮไลต์ช้อยนี้ พร้อมจดว่า <b>\"เห็น lesion เลือดไหลขนาดนี้แล้ว biopsy ไปเลย\"</b>",
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และ NCCN · rotate นี้จดไว้เพียง 4 ช้อย (ไม่มี excisional biopsy) ช้อย A จึงเติมจาก rotate อื่นที่ใช้ภาพเดียวกัน แต่<b>ไม่ทำให้คำตอบเปลี่ยน</b>")
R(K,
rec='ตัวพิมพ์: "8. ทำไรต่อดีจ๊ะ เจองี้" · รูปที่แปะ: ภาพ colposcopy ของ cervix (มุมภาพพิมพ์ D3051005 IODINE) เป็นก้อน exophytic สีชมพูปนขาว ผิวขรุขระ มีจุดเลือดออกหลายแห่ง และมีแผลเนื้อตายด้านล่าง · ช้อย: A colposcopy · B Cytology · C HPV testing · D Incisional cervical biopsy · E. excisional biopsy · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "8. เจอ lesion แบบนี้ทำไงต่อดี" พร้อมรูปเดียวกัน · ช้อย A colposcopy · B Cytology · C HPV testing · <b>D Incisional cervical biopsy</b> (ตัวแดงหนา = คำตอบ) · E. excisional biopsy · คำอธิบายตัวแดง: "จากในรูปเป็น exophytic/ulcer lesion at cervix ซึ่งถือเป็นรอยโรคที่บ่งชี้ถึงการเป็น Cervical cancer ค่อนข้างสูง และเมื่อเห็นพยาธิสภาพที่ชัดแบบนี้จะทำการตัดชิ้นเนื้อเพื่อส่งตรวจทาง patho เลย ซึ่งคือการทำ Incisional cervical biopsy -&gt; ตัดชิ้นเนื้อบริเวณรอยโรคบางส่วนไปตรวจ" · "*จะไม่ทำการ screening อย่าง cytology, HPV testing, colposcopy วิธีเหล่านี้จะทำเมื่อเห็น normal cervix ไม่เจอพยาธิสภาพที่ชัดเจน และการทำ excisional biopsy เช่น LEEP มักทำเพื่อการวินิจฉัยและรักษา ในกรณีที่เป็นรอยโรคที่มองไม่เห็นด้วยตาเปล่า อย่าง CIN2,CIN3 (ที่ตรวจเจอด้วยการทำ colposcopy มา)"')
R('SI133|Ro404|1',
rec='ตัวพิมพ์: "1. What is the choice to do next?" · รูปในกรอบนี้เห็นเพียงขอบล่างของภาพ cervix ที่มีเลือดออก · ช้อย: A colposcopy · B Cytology · C HPV testing · D Incisional cervical biopsy · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "1. What is the choice to do next?" (เลขข้อมีวงกลมเขียว · รูปเห็นเพียงขอบล่าง) · ช้อย A colposcopy · B Cytology · C HPV testing · <b>D Incisional cervical biopsy</b> (ไฮไลต์เหลือง = คำตอบ) · ตัวแดงต่อท้าย: "เห็น lesion เลือดไหลขนาดนี้แล้ว biopsy ไปเลย"')
T(K,['Cervix','Onco']);T('SI133|Ro404|1',['Cervix','Onco'])

K='SI133|Ro402|9'
F(K,
interp="ผลคัดกรองด้วย Pap เป็น <b>ASC-US</b> และยังไม่มีผล HPV · โจทย์ระบุให้ใช้ <b>ASCCP 2019</b> → ถามวิธี triage ที่แนะนำที่สุดก่อนตัดสินว่าต้องส่องกล้องหรือไม่",
why="ASC-US คือเซลล์ผิดปกติ<b>ที่ยังไม่พอเรียก SIL</b> ส่วนใหญ่มาจากการอักเสบหรือ HPV ชั่วคราว มีเพียงส่วนน้อยที่ซ่อน CIN 3 จึงต้องคัดแยกด้วย <b>high-risk HPV test (reflex HPV)</b> จากขวด liquid-based เดิม ไม่ต้องนัดเก็บใหม่ · <b>HPV บวก → colposcopy</b> · <b>HPV ลบ → HPV-based test ซ้ำใน 3 ปี</b> เพราะความเสี่ยง CIN 3+ ต่ำมาก · การทำ cytology ซ้ำที่ 1 ปีเป็นทางสำรองเมื่อไม่มี HPV test",
tail="ไฟล์เฉลย E ตรงกับรุ่นพี่ที่จดว่า <b>\"Hr HPV test -&gt; prefer ในการทำต่อมากที่สุด\"</b> พร้อมแปะแผนภูมิ ASCCP 2012",
wrong={
"A":"Cytology ซ้ำที่ 6 และ 12 เดือนเป็น<b>ทางเลือกในแผนภูมิ RTCOG 2020</b> ที่รุ่นพี่แปะ ไม่ใช่ทางที่ ASCCP 2019 แนะนำ และไวต่อ CIN 3 น้อยกว่า HPV — จะถูกถ้าเป็นหญิง <b>22 ปี</b>ในไทยที่ได้ ASC-US (RTCOG ให้ซ้ำทุก 6 เดือน 2 ครั้ง)",
"B":"กลับไปตรวจตามรอบปกติทันทีเท่ากับ<b>ปล่อยรายที่ HPV บวก</b>ซึ่งอาจมี CIN 2–3 ซ่อนอยู่ — จะถูกถ้าเป็นหญิง 36 ปี ผล co-test เป็น <b>NILM และ HPV ลบ</b> จึงนัดอีก 5 ปี",
"C":"Colposcopy ทุกรายที่เป็น ASC-US ทำให้<b>ส่องเกินจำเป็น</b> เพราะราวครึ่งหนึ่ง HPV ลบและเสี่ยงต่ำ — จะถูกถ้าเป็นหญิง 33 ปี ผล ASC-US ที่ตรวจ reflex แล้ว <b>hr-HPV บวก</b>",
"D":"Cytology ซ้ำที่ 12 เดือนยอมรับได้เฉพาะเมื่อ<b>ไม่มี HPV test</b> เพราะเสียเวลา 1 ปีและพลาดรอยโรคได้มากกว่า — จะถูกถ้าเป็นหญิง <b>23 ปี</b>ที่ได้ ASC-US ตาม ASCCP 2019 ซึ่ง HPV ชั่วคราวพบบ่อยจนตรวจแล้วไม่ช่วยแยก"},
trap="จำแผนไทยเก่าที่ให้ส่อง colposcopy ใน ASC-US ได้เลย หรือสลับกับ LSIL — ให้แยกว่า <b>ASC-US = ถาม HPV ก่อน</b> ส่วน <b>LSIL ขึ้นไป = ส่องได้เลย</b> และดูว่าโจทย์อ้าง guideline ฉบับไหน",
summary=[
"ASC-US อายุ ≥25: <b>reflex hr-HPV</b> เป็นทางที่แนะนำที่สุดทั้ง ASCCP 2019 และ RTCOG 2568",
"ASC-US + <b>HPV บวก → colposcopy</b>; HPV ลบ → HPV-based test ซ้ำใน <b>3 ปี</b>",
"ASC-US อายุ &lt;25: ASCCP ให้ <b>cytology ซ้ำ 1 ปี</b>; RTCOG ให้ทุก 6 เดือน 2 ครั้ง",
"ASC-US ใน HIV: HPV ลบต้อง co-test ซ้ำใน <b>1 ปี</b> (RTCOG 2566) ไม่ใช่ 3 ปี",
"<b>ASC-H</b> ต่างจาก ASC-US เพราะเสี่ยง CIN 3 สูง → colposcopy ทุกรายไม่ดูผล HPV",
"หลักของ ASCCP 2019: <b>ความเสี่ยง CIN 3+ ทันที ≥4%</b> → colposcopy; ต่ำกว่านั้นใช้ช่วงนัด 1, 3 หรือ 5 ปี",
"Reflex HPV ใช้<b>น้ำยา liquid-based ขวดเดิม</b> ถ้าเก็บแบบ conventional ต้องนัดมาเก็บตัวอย่างใหม่"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่, ASCCP 2019 และ RTCOG GY 68-038 · ที่จดว่า \"2019 เหมือน 2012\" จริงเฉพาะผลลัพธ์ข้อนี้ เพราะ 2019 เปลี่ยนไปใช้<b>ระดับความเสี่ยง</b>แทนแผนภูมิ",
mnemonic="<b>\"ASC-US = Ask HPV: บวกส่อง ลบ 3 ปี\"</b>",
guide="ASCCP Risk-Based Management Consensus Guidelines (2019); RTCOG GY 68-038 Gynecologic Cancer Screening (2568); Berek & Novak's Gynecology 17th ed. (2025) — Intraepithelial disease of the cervix",
variants=[
"หญิง 40 ปี ASC-US และ hr-HPV ลบ นัดตรวจครั้งต่อไปเมื่อใด → <b>HPV-based test ใน 3 ปี</b>",
"หญิง 30 ปี ผล Pap เป็น ASC-H และยังไม่มีผล HPV → <b>colposcopy ได้เลย</b> ไม่ต้องรอผล HPV",
"หญิง 42 ปี ติด HIV ผล ASC-US และ HPV ลบ → <b>co-test ซ้ำใน 1 ปี</b>",
"หญิง 29 ปี ASC-US, HPV 16 บวก ส่องกล้องไม่พบรอยโรค → <b>ตรวจ HPV-based ซ้ำใน 1 ปี</b>"])
R(K,
rec='ตัวพิมพ์: "9. ตรวจ screen HPV screening by pap แล้วเจอ ASCUS ทำไรต่อดีอ้างอิงตาม ASCCP 2019" · ช้อย: 1. Colposcopy · 2. Hr HPV test · 3. Cytology at 6 month · 4. Cytology at 12 month · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน · คำตอบตัวแดงหนา <b>"2. Hr HPV test -&gt; prefer ในการทำต่อมากที่สุด"</b> · รูปซ้าย: สไลด์ ASCCP 2012 "Management of Women with ASC-US on Cytology" (ลายมือ: "NEW" และดอกจันแดง) — Repeat cytology @1 year (acceptable): negative → routine screening, ≥ASC → colposcopy · HPV testing (preferred): positive → colposcopy, negative → repeat cotesting @3 years · ใต้รูปตัวแดง "อาจารย์บอกว่า 2019 เหมือน 2012 เลย" · รูปขวา: สไลด์ศิริราช "Cervical cytology" (มุมล่าง RTCOG2020) ASC-US แยก 3 ทาง: Cytology ซ้ำที่ 6 และ 12 เดือน (ปกติ 2 ครั้ง → คัดกรองตามปกติ, ≥ASC-US → colposcopy) · Colposcopy (มีกากบาทแดงทับ) · hr-HPV testing (positive → colposcopy, negative → คัดกรองตามปกติ) · ลายมือบนสไลด์: "ตาราง CIN3+ ข้างบนเป็นของ USA อันนี้เป็นของไทย จะ colposcopy ได้นะ" · "(ได้เฉพาะ liquid based นะ) Reflex HPV testing นำ media ที่เก็บไปแล้วไปตรวจซ้ำ" · เหนือช่อง hr-HPV อ่านได้บางส่วน "US … prefer reflex HPV" · ด้านล่างอ่านได้ "ในข้อสอบ = [อ่านไม่ออก] guideline [อ่านไม่ออก]" · ลายมือเล็กจุดอื่น [อ่านไม่ออก] · ใต้รูปตัวแดง "guideline อีกอันๆๆๆ ตอบเหมือนกันๆๆๆ"')

K='SI133|Ro402|28'
F(K,
interp="ถามข้อความที่<b>ผิด</b>เกี่ยวกับ conventional Pap smear → ต้องรู้ครบทั้งอุปกรณ์เก็บ การใช้สารหล่อลื่น เวลา fix และ<b>ความเข้มข้นของ alcohol</b> ช้อยที่เหลือเป็นขั้นตอนที่ถูกทั้งหมด",
why="Conventional Pap ป้ายเซลล์บนสไลด์บาง ๆ แล้วต้อง <b>fix ทันทีใน 95% ethyl alcohol อย่างน้อย 15 นาที</b> หรือพ่น spray fixative · alcohol เข้มข้นดึงน้ำออกเร็วและตกตะกอนโปรตีน ทำให้<b>โครมาตินคมชัด</b>ก่อนย้อม Papanicolaou · alcohol 70–75% มีน้ำมากเกินไป เซลล์บวมและรายละเอียดนิวเคลียสเสีย ความเข้มข้นระดับนั้นเหมาะกับ<b>ฆ่าเชื้อที่ผิวหนัง</b> ถ้า fix ช้าเซลล์จะแห้ง (air-drying artefact) นิวเคลียสพองจนอ่านผิดเป็น atypia",
tail="ไฟล์เฉลย C (ไฟล์รวมพิมพ์ 70% ส่วน rotate นี้จด 75%) และรุ่นพี่จดค่าที่ถูกว่า <b>\"95% alcohol at least 15 min\"</b>",
wrong={
"A":"ข้อความถูก: <b>cytobrush</b> สอดเข้า canal แล้วหมุนราวครึ่งรอบถึงหนึ่งรอบ เก็บ<b>เซลล์ endocervix</b> ได้ดีกว่าไม้พันสำลี จึงได้ transformation zone ครบ ถ้าหมุนหลายรอบจะเลือดออกบังเซลล์",
"B":"ข้อความถูก: สารหล่อลื่นปนตัวอย่างจะ<b>บังเซลล์และทำให้อ่านไม่ได้</b> จึงใช้น้ำอุ่นหล่อ speculum แทน ถ้าจำเป็นใช้เจลชนิดละลายน้ำเพียงเล็กน้อยที่ใบ speculum และ<b>ไม่ให้โดนปากมดลูก</b>",
"D":"ข้อความถูก: ต้อง fix <b>ภายในไม่กี่วินาที</b>หลังป้าย เพราะเซลล์ที่แห้งก่อนจะพองและติดสีซีด เรียกว่า <b>air-drying artefact</b> ซึ่งทำให้อ่านเป็น atypia ผิดหรือรายงานว่าอ่านไม่ได้",
"E":"ข้อความถูก: <b>Ayre spatula</b> ปลายหยักวางให้เข้ารูปปากมดลูกแล้วหมุนครบ 360 องศา เก็บเซลล์ <b>ectocervix และ squamocolumnar junction</b> ใช้คู่กับ cytobrush โดยเก็บ spatula ก่อนเพื่อลดเลือดปน"},
trap="เลข 70–75% คุ้นตาเพราะเป็น<b>แอลกอฮอล์ล้างมือและเช็ดผิว</b> จึงอ่านผ่านโดยไม่สะดุด — จำแยกว่า <b>ฆ่าเชื้อ = 70%</b> แต่ <b>fix เซลล์ = 95%</b> และเลี่ยงสารหล่อลื่นเป็นคำแนะนำที่ถูก ไม่ใช่กับดัก",
summary=[
"Fix conventional Pap ด้วย <b>95% ethyl alcohol ≥15 นาที</b> ทันทีหลังป้ายสไลด์",
"ลำดับเก็บ: <b>Ayre spatula (ectocervix) ก่อน แล้ว cytobrush (endocervix)</b> เพื่อลดเลือดปน",
"เตรียมตัว: เลี่ยงประจำเดือน งดเพศสัมพันธ์ สวนล้าง และยาสอด <b>24–48 ชั่วโมง</b>ก่อนตรวจ",
"เก็บ cytology <b>ก่อนตรวจ bimanual</b> และก่อนป้าย acetic acid หรือ Lugol",
"<b>Liquid-based cytology</b> แกว่งแปรงในน้ำยา ไม่ต้อง fix ด้วย alcohol และใช้ขวดเดิมทำ reflex HPV ได้",
"รายงานแบบ Bethesda เริ่มจาก <b>specimen adequacy</b>; unsatisfactory → เก็บซ้ำใน 2–4 เดือน",
"RTCOG 2568: ถ้าใช้ <b>cytology อย่างเดียวตรวจทุก 2 ปี</b>; HPV หรือ co-test ทุก 5 ปี"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ให้ค่าที่ถูกคือ 95% นาน ≥15 นาที · recall มีแค่ช้อย \"FIX 75 percent alcohol\" ช้อยอื่นจึง<b>เติมจากปีอื่น</b> และไฟล์รวมพิมพ์ 70% แต่ผิดเหมือนกันทั้งสองค่า",
mnemonic="<b>\"เช็ดผิว 70 · fix เซลล์ 95\"</b>",
guide="The Bethesda System for Reporting Cervical Cytology 3rd ed. (2015); Berek & Novak's Gynecology 17th ed. (2025) — Intraepithelial disease of the cervix; Williams Gynecology 4th ed. (2020) — Preinvasive lesions; RTCOG GY 68-038 (2568)",
variants=[
"สไลด์ Pap วางทิ้งไว้ 5 นาทีก่อนแช่ alcohol ผลเสียคืออะไร → <b>air-drying artefact นิวเคลียสพอง</b>",
"ผล Pap ไม่พบ endocervical cell แต่ NILM ในหญิง 35 ปี → <b>ตรวจ HPV</b> ไม่ต้องรีบเก็บซ้ำ",
"ต้องการส่ง cytology และ reflex HPV จากการเก็บครั้งเดียว → <b>liquid-based cytology</b>",
"หญิงใช้ยาสอดช่องคลอดเมื่อคืนมาตรวจ Pap → <b>เลื่อนนัดอย่างน้อย 24–48 ชั่วโมง</b>"])
R(K,rec='ตัวพิมพ์: "28 Pap ข้อไหนผิด" · ช้อยที่จดได้: 1. FIX 75 percent alcohol · ไม่มีช้อยอื่น ลายมือ หรือไฮไลต์',
key_='ตัวพิมพ์: "28. Pap ข้อไหนผิด · 1. FIX 75 percent alcohol" · คำอธิบายตัวเทาใหญ่ <b>"95% alcohol at least 15 min"</b> · ไม่มีลายมือ')

K='SI133|Ro403|8'
F(K,
interp="หญิง 35 ปี HSIL และ biopsy เป็น CIN 3 · ชิ้น cone ขอบปลอดโรค แต่มี squamous cell <b>ลงลึกเลย basal layer &lt;1 mm</b> → ถามการวินิจฉัยสุดท้าย ต้องใช้<b>ความลึกของ stromal invasion</b>",
why="เส้นแบ่งระหว่าง CIN กับมะเร็งคือ <b>basement membrane</b> · CIN 3 กินเต็มความหนาของเยื่อบุแต่ยังไม่ทะลุ เมื่อเซลล์หลุดลงไปใน stroma แม้ไม่ถึง 1 mm ก็เป็น <b>invasive carcinoma</b> แล้ว · FIGO 2018 แบ่งระยะที่เห็นได้เฉพาะกล้องจุลทรรศน์ด้วยความลึก: <b>IA1 ≤3 mm</b>, <b>IA2 &gt;3–5 mm</b>, ลึกกว่า 5 mm = IB · ต้องวัดจาก <b>ชิ้น cone ที่ขอบปลอดโรค</b> เพราะ punch biopsy เล็กเกินไป อาจพลาดจุดที่ลึกสุด",
tail="ไฟล์เฉลย B ตรงกับรุ่นพี่ที่ทำตัวแดงช้อย <b>\"minimally invasive cervical cancer 1A1\"</b> และแปะตาราง FIGO",
wrong={
"A":"CIN 3 with glandular involvement คือ CIN 3 ที่ลามลง<b>ช่อง endocervical gland</b> แต่ยังอยู่ใน basement membrane จึงไม่นับเป็น invasion — จะถูกถ้าเป็นหญิง 35 ปี ผล cone เป็น CIN 3 ในต่อม <b>ขอบเรียบ ไม่มีเซลล์ใน stroma</b>",
"C":"ASC-US เป็น<b>คำรายงาน cytology</b> ของเซลล์ที่ผิดปกติเล็กน้อย ใช้เรียกผลชิ้นเนื้อไม่ได้ และเบากว่าโรคนี้มาก — จะถูกถ้าเป็นหญิง 35 ปีที่มีเพียงผล <b>Pap เซลล์ผิดปกติไม่ถึงเกณฑ์ SIL</b>",
"D":"CIN 3 ผิดปกติ<b>เต็มความหนาเยื่อบุแต่ไม่ทะลุ basement membrane</b> จึงไม่มีความลึกให้วัด — จะถูกถ้าเป็นหญิง 35 ปี HSIL แล้ว cone พบเซลล์ผิดปกติเต็มชั้น ขอบปลอดโรค และ<b>ไม่มี stromal invasion</b>",
"E":"IB1 ต้องลึก <b>&gt;5 mm</b> และขนาดก้อน <b>≤2 cm</b> โดยยังจำกัดที่ cervix — จะถูกถ้าเป็นหญิง 42 ปี มีก้อน 1.5 cm ที่ปากมดลูก ชิ้นเนื้อเป็น SCC ลึก 7 mm ไม่ลาม parametrium"},
trap="อ่าน biopsy เป็น CIN 3 แล้วหยุดที่ CIN 3 ทั้งที่ <b>ผล cone มาทีหลังและละเอียดกว่า</b> — คำตัดสินคือ <b>\"invading beyond basal layer\"</b> ถ้าผ่าน basement membrane แล้วจะไม่ใช่ CIN อีก และ free margin ไม่ได้ลด stage",
summary=[
"เซลล์ผ่าน <b>basement membrane</b> = invasive; ยังไม่ผ่าน = CIN ไม่ว่ากินเต็มชั้นหรือเข้าต่อม",
"FIGO 2018: <b>IA1 ≤3 mm · IA2 &gt;3–5 mm</b>; ไม่ใช้ความกว้าง 7 mm เป็นเกณฑ์แล้ว",
"IB คือลึก &gt;5 mm และอยู่ใน cervix: <b>IB1 ≤2 cm, IB2 &gt;2–4 cm, IB3 &gt;4 cm</b>",
"ระยะ IA วินิจฉัยจาก <b>cone หรือชิ้น hysterectomy</b> เท่านั้น ไม่ใช่ punch biopsy",
"IA1 ไม่มี LVSI: มีบุตรพอแล้ว → <b>simple hysterectomy</b>; ยังต้องการบุตร → <b>cone ขอบปลอดโรค + ติดตาม</b>",
"IA1 ที่มี <b>LVSI</b> หรือ IA2 ต้องประเมิน<b>ต่อมน้ำเหลืองเชิงกราน</b>ร่วมด้วย เพราะโอกาสลามเพิ่มขึ้น",
"โอกาสลามต่อมน้ำเหลืองของ IA1 ไม่มี LVSI <b>ต่ำกว่า 1%</b> จึงไม่ต้องเลาะต่อมน้ำเหลือง"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และ FIGO 2018 · ตารางในคีย์เขียน IA1 &lt;3 mm ส่วนฉบับที่ FIGO แก้ไขใช้ ≤3 mm แต่<b>ความลึก &lt;1 mm เป็น IA1 ทั้งสองแบบ</b> · recall ไม่ได้บอก LVSI ซึ่งมีผลต่อการรักษา",
mnemonic="<b>\"3-5-2-4\"</b> = IA1 ≤3 mm, IA2 ≤5 mm, IB1 ≤2 cm, IB2 ≤4 cm",
guide="FIGO staging of carcinoma of the cervix uteri (2018); NCCN Guidelines — Cervical Cancer (ฉบับปัจจุบัน); Berek & Novak's Gynecology 17th ed. (2025) — Cervical cancer; Williams Gynecology 4th ed. (2020) — Cervical cancer",
variants=[
"หญิง 29 ปี ยังไม่มีบุตร cone พบ IA1 ไม่มี LVSI ขอบปลอดโรค → <b>เก็บมดลูกไว้และติดตามหลัง cone ได้</b>",
"หญิง 40 ปี cone พบ SCC ลึก 4 mm โดยไม่มีก้อนที่มองเห็น → <b>FIGO IA2</b>",
"Cone พบ IA1 แต่ขอบชิ้นเนื้อยังมี CIN 3 → <b>ทำ cone ซ้ำ</b>เพื่อวัดความลึกจริง",
"หญิง 50 ปี มีบุตรพอแล้ว IA1 ไม่มี LVSI → <b>simple hysterectomy</b> ไม่ต้อง radical"])
R(K,rec='ตัวพิมพ์: "8. A 35-year old female G3P3, screening cervical cancer: HSIL, cervical biopsy CIN3, พบ atypical squamous, involved ที่ basal cells ไม่เกิน 1 mm, Colposcopy มีรูปมาให้ เห็น acetowhite lesion ชัดเจน เหมือนจะทำ conization แล้ว free margin สรุป dx ว่าอะไร" · ช้อย: A. CIN3 · B. CIN3 with glandular · C. ASC-US · D. minimally invasive cervical cancer 1A1 · E. Invasive cervical cancer 1B1 · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน (ไฮไลต์เหลืองที่ 35-year old, G3P3, screening cervical cancer, HSIL, biopsy CIN3, involved ที่ basal cells ไม่เกิน 1 mm, acetowhite, ทำ conization แล้ว free margin) · คำตอบตัวแดง <b>"D. minimally invasive cervical cancer 1A1"</b> · ตัวแดง "ข้อสอบเก่า" · รูปที่แปะ: ตาราง FIGO stage I–IV ของมะเร็งปากมดลูก แถบแดงทับ IA และ IA1 (measured stromal invasion &lt;3 mm in depth); IA2 ≥3 และ &lt;5 mm; IB1 ≥5 mm และ &lt;2 cm; IB2 ≥2 และ &lt;4 cm; IB3 ≥4 cm; IIA1/IIA2 ตัดที่ 4 cm; IIB parametrium; IIIA lower third vagina; IIIB pelvic wall/hydronephrosis; IIIC node; IVA/IVB · ลายมือบนตาราง: "Lesion only at cervix" (stage I) · "gross lesion เริ่มเห็นด้วยตาเปล่า" (IB) · "involve นอกเหนือจาก cervix เช่น vagina" (stage II) · "bladder &amp; rectum" (IVA)')

K='SI133|Ro403|10'
F(K,
interp="ตรวจพบ<b>ก้อนรูปดอกกะหล่ำที่ cervix</b> ยังไม่ลามไป vagina หรือที่อื่น → ถามขั้นถัดไป ข้อมูลเรื่องการลามเป็นเรื่อง stage ส่วนคำตอบขึ้นกับว่า<b>เห็นรอยโรคด้วยตาเปล่าแล้ว</b>",
why="ก้อน cauliflower ที่ผิวแตกยุ่ยเป็นลักษณะของ <b>exophytic cervical carcinoma</b> จนกว่าจะพิสูจน์ได้ว่าไม่ใช่ · การวินิจฉัยต้องใช้<b>ชิ้นเนื้อจากตัวก้อนโดยตรง</b> เพราะการรักษาทุกแบบ (radical hysterectomy, CCRT) เริ่มไม่ได้ถ้าไม่มีพยาธิยืนยัน · การที่ก้อนยังไม่ลาม vagina บอกคร่าว ๆ ว่าอาจเป็น <b>stage IB</b> แต่ยังต้องตรวจ parametrium ทางทวารหนักและภาพถ่ายหลังได้ผลชิ้นเนื้อ · cytology ให้ผลลบลวงได้สูงเมื่อก้อนมี necrosis",
tail="คีย์ในไฟล์รวมคือ E <b>\"Direct punch biopsy of the mass\"</b> ตรงกับช้อย A ในเว็บ และรุ่นพี่ทำตัวแดงที่ <b>\"Biopsy\"</b>",
wrong={
"B":"Cytology ขูดได้แต่เซลล์ผิวซึ่งในก้อนมะเร็งมักเป็นเลือดและเนื้อตาย ผล<b>ปกติจึงเชื่อไม่ได้</b> และผลผิดปกติก็ยังต้องตัดชิ้นเนื้ออยู่ดี — จะถูกถ้าเป็นหญิง 28 ปี <b>cervix ปกติ</b> มาคัดกรองในโรงพยาบาลที่ไม่มี HPV test",
"C":"Co-testing รวม cytology กับ HPV เพื่อ<b>คัดกรองคนไม่มีรอยโรค</b> ไม่ใช่ยืนยันก้อนที่เห็นแล้ว — จะถูกถ้าเป็นหญิง 41 ปี ไม่มีอาการ <b>NILM แต่ HPV ชนิดอื่นบวก</b> เมื่อ 1 ปีก่อนและถึงเวลาตรวจซ้ำ",
"D":"Colposcopy ช่วยเลือกจุดตัดเมื่อ<b>มองด้วยตาเปล่าไม่เห็น</b> ก้อนดอกกะหล่ำชี้ตำแหน่งให้แล้ว การส่องจึงทำให้ช้า — จะถูกถ้าเป็นหญิง 30 ปี cervix เรียบ ผล <b>ASC-US ที่ HPV บวก</b>",
"E":"Cold-knife cone ใช้เมื่อสงสัย microinvasion หรือรอยโรคใน canal ที่ <b>ไม่มีก้อนให้เห็น</b> ทำบนก้อนมะเร็งเสี่ยงตกเลือดและตัดผ่านเนื้องอก — จะถูกถ้าเป็นหญิง 45 ปี cytology เป็น HSIL แต่ <b>colposcopy เห็นรอยโรคไม่หมด</b>"},
trap="ประโยค \"ไม่ลามไป vagina\" ชวนให้ไปคิดเรื่อง<b>รักษาตาม stage</b> หรือเลือก cone เพราะคิดว่าระยะต้น — ยังไม่มีชิ้นเนื้อก็ยังไม่มี stage ให้เรียงว่า <b>เห็นก้อน → biopsy → stage → รักษา</b>",
summary=[
"ก้อน cauliflower ที่ cervix = <b>มะเร็งจนกว่าชิ้นเนื้อจะบอกว่าไม่ใช่</b> → direct biopsy",
"รูปแบบก้อน: <b>exophytic</b> (ดอกกะหล่ำ เลือดออกง่าย), <b>endophytic</b> (barrel-shaped cervix), ulcerative",
"แยกโรคก้อนที่ cervix: condyloma, <b>cervical polyp</b>, prolapsed submucous myoma, วัณโรค",
"ประเมินการลาม: <b>PV ดู vagina, PR คลำ parametrium</b> และคลำต่อมน้ำเหลือง supraclavicular กับขาหนีบ",
"จำกัดที่ cervix = stage I; ลาม vagina สองในสามบน = <b>IIA</b>; parametrium = <b>IIB</b>",
"ภาพถ่ายหลังได้ชิ้นเนื้อ: <b>MRI</b> ดูขนาดและ parametrium; CT หรือ PET/CT ดูต่อมน้ำเหลือง",
"<b>Barrel-shaped cervix</b> อาจดูผิวเรียบ ถ้าสงสัยให้ทำ endocervical curettage หรือ cone"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตัวอักษรในคีย์ไฟล์รวมเป็น E เพราะเรียงช้อยต่างกัน แต่<b>เนื้อหาเดียวกัน</b>และตรง NCCN · recall จดได้ 3 ช้อย (biopsy, cytology, co-testing) ส่วน D และ E เติมจากไฟล์รวม",
mnemonic="<b>\"ดอกกะหล่ำที่ cervix → เด็ดไปส่งพยาธิ\"</b>",
guide="NCCN Guidelines — Cervical Cancer (ฉบับปัจจุบัน); FIGO staging of carcinoma of the cervix uteri (2018); Berek & Novak's Gynecology 17th ed. (2025) — Cervical cancer; Williams Gynecology 4th ed. (2020) — Cervical cancer",
variants=[
"หญิง 48 ปี cervix โตแข็งทรงถัง ผิวเรียบ Pap ผิดปกติ → <b>endocervical curettage หรือ cone</b>",
"ก้อน 3 cm ที่ cervix ลามถึง upper vagina แต่ parametrium นุ่ม → <b>stage IIA1</b>",
"SCC ที่ cervix PR พบ parametrium หนาแต่ไม่ถึงผนังเชิงกราน → <b>stage IIB ให้ CCRT</b>",
"ก้อนกลมเรียบแน่นมีก้านลอดผ่าน os ในหญิงประจำเดือนมาก → <b>prolapsed submucous myoma</b>"])
R(K,rec='ตัวพิมพ์: "10. เจอ cauliflower mass ที่ cervix ไม่มีลามไป vagina หรือที่อื่นๆ จะทำอะไรต่อ" · ช้อย: 1. Biopsy · 2. Cytology · 3. Co testing · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน (ไฮไลต์เหลืองที่ "cauliflower mass ที่ cervix" และ "จะทำอะไรต่อ") · คำตอบตัวแดง <b>"1. Biopsy"</b> · ตัวแดงใหญ่ "ซ้ำข้อสอบเก่า"')
T(K,['Cervix','Onco'])

K='SI133|Ro404|2'
F(K,
interp="ผล co-test เป็น <b>NILM แต่ hr-HPV บวกชนิดที่ไม่ใช่ 16/18</b> → รู้ทั้ง cytology และ genotype แล้ว ถามช่วงติดตามที่เหมาะ โดยแยกจาก HPV 16/18 ที่ต้องส่องทันที",
why="HPV ชนิดเสี่ยงสูงอื่น ๆ ก่อมะเร็งได้แต่ช้ากว่า 16/18 และ<b>ส่วนใหญ่ร่างกายกำจัดได้ใน 1–2 ปี</b> เมื่อ cytology ยังปกติ ความเสี่ยง CIN 3+ ในขณะนั้นจึงต่ำกว่าเกณฑ์ 4% ที่ต้อง colposcopy แต่สูงเกินกว่าจะรอ 5 ปี · RTCOG 2568 และ ASCCP 2019 จึงตรงกันว่า <b>HPV-based test (co-test) ซ้ำใน 1 ปี</b> · ถ้าครั้งหน้า <b>HPV ยังบวกหรือ cytology ≥ASC-US → colposcopy</b> ถ้าลบทั้งคู่จึงผ่อนระยะการตรวจ",
tail="ไฟล์เฉลย A ตรงกับคีย์รุ่นพี่ที่ไฮไลต์ <b>\"Co-testing at 1 year\"</b> และแปะแผนภูมิ: ไม่พบ HPV 16/18 → co-testing ที่ 1 ปี",
wrong={
"B":"รอบ 5 ปีใช้เมื่อ <b>HPV ลบ</b> การติดเชื้อที่คงอยู่คือปัจจัยหลักของ CIN 3 จึงต้องเช็กเร็วกว่านั้น — จะถูกถ้าเป็นหญิง 38 ปี ผล co-test เป็น <b>NILM และ hr-HPV ลบ</b>",
"C":"Partial genotyping มีไว้แยก 16/18 ออกจากชนิดอื่น ซึ่งผลนี้<b>บอกแล้วว่าไม่ใช่ 16/18</b> จึงไม่ต้องเจาะจงว่าต้องตรวจเพิ่ม — จะถูกถ้าเป็นหญิง 40 ปี NILM + HPV บวกจากชุดตรวจที่<b>ไม่แยกชนิด</b> และต้องรอตรวจซ้ำ 1 ปี",
"D":"Colposcopy ตั้งแต่ครั้งแรกจะส่องคนที่กำลังหายเองจำนวนมาก — จะถูกถ้าเป็นหญิง 40 ปี NILM แต่ <b>HPV 16 หรือ 18 บวก</b> หรือชนิดอื่นที่<b>ยังบวกซ้ำเมื่อครบ 1 ปี</b>",
"E":"Reflex cytology คือการอ่านเซลล์ต่อเมื่อ <b>primary HPV บวก</b> แต่ co-test มีผลเซลล์อยู่แล้ว (NILM) — จะถูกถ้าเป็นหญิง 35 ปี ตรวจ <b>primary HPV อย่างเดียว</b> แล้วพบชนิดที่ไม่ใช่ 16/18"},
trap="เห็น HPV บวกแล้วส่ง colposcopy ทุกราย — ให้แยก 2 ชั้น: <b>16/18 → ส่องเลยแม้ NILM</b> ส่วน<b>ชนิดอื่น → ดู cytology</b> ถ้า NILM รอ 1 ปี ถ้า ≥ASC-US ส่อง · และ \"reflex cytology\" ใช้เฉพาะตอนที่ยังไม่มีผลเซลล์",
summary=[
"NILM + HPV <b>ชนิดเสี่ยงสูงที่ไม่ใช่ 16/18</b> → co-test ซ้ำใน <b>1 ปี</b> (RTCOG 2568 และ ASCCP 2019 ตรงกัน)",
"NILM + <b>HPV 16/18</b> → <b>colposcopy ทันที</b> แม้เซลล์ปกติ เพราะความเสี่ยง CIN 3+ สูงกว่าชนิดอื่นชัดเจน",
"ครบ 1 ปีแล้ว HPV ยังบวก หรือ cytology <b>≥ASC-US</b> → colposcopy",
"Primary HPV บวกชนิดอื่น → <b>reflex cytology</b> จากตัวอย่างเดิม ถ้า ≥ASC-US จึงส่อง",
"HPV เสี่ยงสูงชนิดอื่นที่พบบ่อย: <b>31, 33, 45, 52, 58</b>; HPV 52 และ 58 พบมากในเอเชีย",
"การติดเชื้อส่วนใหญ่<b>หายเองภายใน 2 ปี</b>; ที่ค้างนานหลายปีจึงกลายเป็น CIN 3 และมะเร็ง",
"ปัจจัยที่ทำให้เชื้อค้าง: <b>สูบบุหรี่ ภูมิคุ้มกันต่ำ และ HIV</b> จึงควรถามและแก้ไขทุกราย"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรง RTCOG GY 68-038, ASCCP 2019 และคีย์รุ่นพี่ที่<b>ไฮไลต์ A ชัดเจน</b> (บันทึกในไฟล์รวมที่ว่าเฉลยไม่ระบุชัดจึงคลาดจากคีย์) · ชุดตรวจจริงมักรายงาน 16/18 มาด้วย C จึงต่างจาก A น้อยมาก",
mnemonic="<b>\"16/18 ส่องเลย · ชนิดอื่นเซลล์ดี รอ 1 ปี\"</b>",
guide="RTCOG GY 68-038 Gynecologic Cancer Screening (2568); ASCCP Risk-Based Management Consensus Guidelines (2019); Berek & Novak's Gynecology 17th ed. (2025) — Intraepithelial disease of the cervix",
variants=[
"หญิง 36 ปี ปีก่อน NILM + HPV ชนิดอื่นบวก ปีนี้ตรวจซ้ำได้ผลเหมือนเดิม → <b>colposcopy</b>",
"หญิง 44 ปี ตรวจ primary HPV พบ HPV 18 บวก → <b>colposcopy</b> โดยไม่ต้องรอผล cytology",
"หญิง 31 ปี HPV 52 บวก และ cytology เป็น ASC-US → <b>colposcopy</b>",
"หญิง 39 ปี ถามว่า HPV บวกครั้งแรกต้องกินยาอะไร → <b>ไม่มียาฆ่าเชื้อ ให้ติดตามและเลิกบุหรี่</b>"])
R(K,rec='ตัวพิมพ์: "2. NILM, hr-HPV non16,18 positive" · ช้อย: A Co-testing at 1 year · B Co testing at 1 year with partial genotyping · C Reflex cytology · D Colposcopy · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน (เลขข้อมีวงกลมเขียว) · ไฮไลต์เหลือง <b>"A Co-testing at 1 year"</b> = คำตอบ · รูปที่แปะ: แผนภูมิภาษาไทย "HPV testing ร่วมกับ Cytology (Co-testing)" — cytology ปกติ + hr-HPV ลบ → คัดกรองตามกำหนดปกติ · ASC-US + hr-HPV ลบ → co-testing ที่ 3 ปีหรือ cytology ที่ 1 ปี · cytology ปกติ + hr-HPV บวก → เลือก (1) co-testing ที่ 1 ปี: ปกติทั้งคู่ → คัดกรองตามปกติ, HPV บวกหรือ ≥ASC-US → colposcopy (2) HPV16/18 genotyping: พบ 16/18 → colposcopy, ไม่พบ 16/18 → co-testing ที่ 1 ปี · ≥ASC-US + hr-HPV บวก หรือ &gt;ASC-US → colposcopy · ไม่มีลายมือ')
save('A7_1')
