import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
K='SI133|Ro407|23'
F(K,
interp="ผลเป็น <b>HSIL ร่วมกับสงสัย squamous invasion</b> ยังยืนยันไม่ได้ → ถาม investigation ที่เหมาะ ต้องเลือกวิธีที่ได้เนื้อมากพอวัด<b>ความลึกของการลุกลาม</b> เพื่อแยก CIN 3 กับ IA1, IA2",
why="Punch biopsy ได้ชิ้นเล็กและตื้น เห็นว่าน่าจะลุกลามแต่<b>วัดความลึกไม่ได้</b> · <b>Diagnostic conization</b> ตัดปากมดลูกรูปกรวยทั้ง transformation zone และ canal ส่วนล่าง ทำให้วัด stromal invasion ดู <b>LVSI</b> และขอบได้ครบ · ผลเป็นตัวแยกทางรักษา: CIN 3 จบที่ cone, <b>IA1 ≤3 mm</b> → cone หรือ simple hysterectomy, <b>IA2 &gt;3–5 mm</b> ต้องประเมินต่อมน้ำเหลือง · นิยม <b>cold-knife</b> เพราะขอบไม่ไหม้ แต่ LEEP ที่ได้ชิ้นเดียวขอบอ่านได้ก็ใช้ได้",
tail="ไฟล์เฉลย B ตรงกับรุ่นพี่ที่ล้อมกรอบ <b>\"Diagnostic conization\"</b> และเขียน <b>\"Biopsy\"</b> เหนือคำว่า HSIL",
wrong={
"A":"Therapeutic conization ใช้เมื่อ<b>รู้แน่แล้วว่าเป็น CIN 2–3</b> และมุ่งเอารอยโรคออก แต่ที่นี่ยังไม่รู้ว่าลุกลามหรือไม่ — จะถูกถ้าเป็นหญิง 34 ปี ชิ้นเนื้อเป็น <b>CIN 3</b> colposcopy เห็นครบ และไม่มีสัญญาณ invasion",
"C":"Hysterectomy ก่อนแยกมะเร็งเสี่ยง<b>ผ่าตัดไม่พอ</b> เพราะถ้าลึกกว่า IA1 ต้อง radical hysterectomy และเลาะต่อมน้ำเหลือง — จะถูกถ้าเป็นหญิง 50 ปี มีบุตรพอแล้ว <b>cone ยืนยัน IA1 ไม่มี LVSI</b>",
"D":"Cytology ซ้ำ 6 เดือนให้ข้อมูล<b>น้อยกว่าที่มีอยู่แล้ว</b> และปล่อยมะเร็งระยะต้นให้ลุกลามต่อ — จะถูกถ้าเป็นหญิง <b>22 ปี</b>ในไทย ผล Pap เป็น ASC-US ซึ่ง RTCOG ให้ตรวจซ้ำ 6 เดือน 2 ครั้ง",
"E":"Co-test 1 ปีเป็นการ<b>ติดตามโรคความเสี่ยงต่ำ</b> ส่วน HSIL ต้องรักษา ยิ่งสงสัย invasion ยิ่งรอไม่ได้ — จะถูกถ้าเป็นหญิง 35 ปี ASC-US แล้วชิ้นเนื้อจาก colposcopy เป็น <b>CIN 1</b>"},
trap="diagnostic กับ therapeutic conization ตัดเหมือนกันแต่<b>จุดประสงค์ต่างกัน</b> — คำที่ชี้ขาดคือ <b>\"suspect invasion\"</b> และ <b>\"investigation\"</b> · ถ้าเห็นก้อนชัดด้วยตาจะกลับไปใช้ punch biopsy ไม่ใช่ cone",
summary=[
"สงสัย microinvasion จาก biopsy หรือ colposcopy → <b>diagnostic conization</b> เพื่อวัดความลึก",
"ข้อบ่งชี้อื่น: <b>เห็น SCJ ไม่ครบ, ECC เป็น CIN 2–3, ผลเซลล์รุนแรงกว่าชิ้นเนื้อ, AIS</b>",
"ห้าม <b>ablation</b> เมื่อยังแยก invasion ไม่ได้ เพราะไม่เหลือชิ้นเนื้อให้ตรวจ",
"CIN 2–3 อายุ ≥25 ปี: <b>ablation หรือ excision</b> และไม่ใช้ hysterectomy เป็นการรักษาแรก",
"หลังรักษา CIN 2–3 (แนวไทยในไฟล์): <b>co-test ที่ 6 เดือน แล้วทุก 1 ปี 3 ครั้ง</b> จึงเป็นทุก 3 ปี",
"Cone ขอบบวกหรือ ECC บวกพร้อมสงสัย invasion → <b>cone ซ้ำ</b> ก่อนตัดสิน stage",
"ตั้งครรภ์: ทำ cone เฉพาะเมื่อ<b>สงสัย invasive cancer</b> เพราะเสี่ยงเลือดออกและแท้ง"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูงเมื่ออ่านแบบคีย์รุ่นพี่</b> คือ HSIL เป็นผล biopsy · ถ้า invasion เป็นเพียง<b>ภาพจากกล้อง</b> ควรทำ directed biopsy ก่อนตามหมายเหตุในไฟล์ แต่ไม่มีช้อยนั้น B จึงยังดีที่สุด",
mnemonic="<b>\"สงสัยลุก = cone เพื่อวัดลึก\"</b>",
guide="ASCCP Risk-Based Management Consensus Guidelines (2019); NCCN Guidelines — Cervical Cancer (ฉบับปัจจุบัน); แนวทางการป้องกันและรักษามะเร็งปากมดลูก (ฉบับที่แปะในไฟล์); Williams Gynecology 4th ed. (2020)",
variants=[
"หญิง 40 ปี ชิ้นเนื้อเป็น AIS ยังไม่ได้ทำอะไรต่อ → <b>diagnostic excision ก่อนวางแผน</b>",
"Diagnostic cone พบ CIN 3 ขอบปลอดโรค ไม่มี invasion → <b>co-test ติดตามที่ 6 เดือน</b>",
"Cone พบลุกลามลึก 2 mm มี LVSI → <b>IA1 ที่ต้องประเมินต่อมน้ำเหลืองเชิงกราน</b>",
"หญิงตั้งครรภ์ 14 สัปดาห์ ชิ้นเนื้อเป็น CIN 3 ไม่สงสัย invasion → <b>ติดตามและรักษาหลังคลอด</b>"])
R(K,rec='ตัวพิมพ์: "23. Colposcopy reveal HSIL with suspect squamous invasion. What is appropriate investigation" · ช้อย: 1.Diagnostic conization · 2.Therapeutic conization · 3.Hysterectomy · 4.Co test 1 year · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน ("HSIL with suspect squamous invasion" ตัวแดง) · ลายมือเขียว: วงรอบ HSIL และเขียน "Biopsy" ด้านบน · กรอบแดงรอบ <b>"1.Diagnostic conization"</b> = คำตอบ · รูปที่แปะ 1: หน้า 49 "แนวทางการป้องกันและรักษามะเร็งปากมดลูก" การดูแล CIN 2-3 ในสตรีอายุ ≥25 ปี (แผนภูมิที่ 5): CIN 2-3 จำเป็นต้องรักษา ยกเว้นบางกรณี (CIN 2 อายุ &lt;25 ปี, CIN 3 ในสตรีตั้งครรภ์) · (1) colposcopy adequate, TZ type 1 or 2 เห็นขอบเขตรอยโรคทั้งหมดและ ECS ไม่พบ CIN 2-3 → ablation หรือ conization ยกเว้นในสตรีตั้งครรภ์ · (2) inadequate หรือ TZ type 3 หรือรอยโรคมากกว่าร้อยละ 75 หรือ 3 เสี้ยว หรือ ECS พบ CIN 2-3 หรือเคย ablation ล้มเหลว → LEEP/LLETZ, cold-knife หรือ laser conization · ไม่แนะนำ hysterectomy เป็นการรักษาแรกโดยยังไม่ได้ทำ conization · ลายมือน้ำเงินข้างข้อ 2: "ถ้า Bx [อ่านไม่ชัด] greatest abnormality" · รูปที่แปะ 2: แผนภูมิที่ 5 CIN 2 หรือ CIN 3 (วงเขียว) → adequate, TZ 1/2, ECC ปกติ → รักษาด้วย excision หรือ ablation (ลายมือ ": Theraputic conization.") · TZ 3/inadequate/ECS เป็น CIN 2-3 → diagnostic excision · ติดตามด้วย cytology ทุก 6 เดือน x 6 ครั้ง หรือ co-testing ที่ 6 เดือนและทุก 1 ปี x 3 ครั้ง · ผิดปกติ → colposcopy ร่วมกับ ECS · co-testing ปกติทั้ง 4 ครั้ง → ซ้ำที่ 3 ปี → คัดกรองตามปกติ')

K='SI133|Ro407|42'
F(K,
interp="หญิง 32 ปี Pap ปกติเมื่อ 3 ปีก่อน = <b>ถึงรอบคัดกรองแล้ว</b> พบก้อนคล้ายติ่ง 1×2 cm ที่ os แตะแล้วเลือดออก ส่วนอื่นปกติ → ถามว่าจะคัดกรองกับเอาติ่งออกใน<b>ลำดับใด</b>",
why="มีงานสองอย่างในนัดเดียว: <b>คัดกรอง</b>และ<b>เอาติ่งออกส่งพยาธิ</b> · เก็บตัวอย่างก่อนทำให้ได้เซลล์จากปากมดลูกที่ยังไม่มีแผล บิดติ่งก่อนจะมีเลือดปนตัวอย่างและเซลล์ผิวบางส่วนหลุดไป · เลือก <b>hr-HPV test</b> เพราะไวต่อ CIN 3 กว่า cytology และ RTCOG 2568 ให้ตรวจทุก 5 ปี ถ้าบวกจึงอ่านเซลล์หรือส่องกล้องต่อ · ติ่งเรียบมีก้านที่ส่วนอื่นปกติ <b>ไม่ต้อง colposcopy</b> บิดที่ OPD ได้เลย",
tail="ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ทำตัวแดง <b>\"high risk HPV test and twist polyps subsequently\"</b> และจดว่าอาจารย์ในคาบ CBL บอกข้อนี้",
wrong={
"A":"Colposcopy กับตัดชิ้นเนื้อบางส่วนเหมาะกับ<b>ก้อนที่สงสัยมะเร็ง</b>หรือผลคัดกรองผิดปกติ ติ่งมีก้านเอาออกได้ทั้งก้อนและได้พยาธิครบกว่า — จะถูกถ้าเป็นหญิง 32 ปี ผล HPV 16 บวก และเห็น<b>ปื้นขาวขอบชัดผิวขรุขระ</b>ข้างติ่ง",
"B":"บิดก่อนแล้วเก็บ LBC ทันทีทำได้ แต่<b>เลือดปนตัวอย่าง</b> และใช้ cytology ที่ไวน้อยกว่า HPV — จะถูกถ้าเป็นหญิง 32 ปี ติ่งใหญ่<b>บัง os จนสอดแปรงเก็บเซลล์ไม่ได้</b> และหน่วยนั้นคัดกรองด้วย LBC",
"D":"ไม่มีสถานการณ์ใดที่ต้องบิดติ่งแล้วนัดเก็บ LBC อีก 2 สัปดาห์ เพราะเก็บ<b>ในนัดเดียวกันได้</b> การเลื่อนเสี่ยงขาดนัด และแผลที่กำลังซ่อมทำให้เซลล์ดูผิดปกติจาก <b>reparative change</b>",
"E":"LBC อย่างเดียวตอบโจทย์คัดกรอง แต่<b>ทิ้งติ่งที่เลือดออกไว้</b>โดยไม่มีพยาธิและอาการไม่หาย — จะถูกถ้าเป็นหญิง 32 ปี Pap ปกติ 2 ปีก่อน <b>ไม่มีติ่งหรืออาการ</b> ในที่ที่ไม่มี HPV test"},
trap="ช้อย B, C, D มีทั้งบิดติ่งและคัดกรองเหมือนกัน ต่างที่<b>ลำดับและชนิดการตรวจ</b> — ยึดหลัก <b>\"เก็บก่อน บิดทีหลัง จบในวันเดียว\"</b> และอย่าให้ contact bleeding พาไปเลือก colposcopy ทั้งที่รูปร่างเป็นติ่ง",
summary=[
"พบ cervical polyp ตอนถึงรอบคัดกรอง → <b>เก็บ HPV/cytology ก่อน แล้วบิดติ่งส่งพยาธิ</b>",
"หลังบิด: จี้ฐานด้วย <b>silver nitrate หรือ Monsel</b>; ก้านใหญ่ใช้การผูกหรือตัดด้วย loop",
"RTCOG 2568: primary HPV หรือ co-test <b>ทุก 5 ปี</b>; cytology อย่างเดียว<b>ทุก 2 ปี</b>",
"HPV 16/18 บวก → <b>colposcopy</b>; ชนิดอื่นบวก → <b>reflex cytology</b> ถ้า ≥ASC-US จึงส่อง",
"Co-test เพิ่มโอกาสจับ <b>CIN 3 ที่ HPV ลบลวง</b>เพียงเล็กน้อย แต่แลกกับค่าใช้จ่ายที่สูงขึ้น",
"ผลพยาธิของติ่งไม่แทนการคัดกรอง เพราะ<b>ไม่ได้เก็บเซลล์จาก transformation zone</b>",
"ก้อนที่ os แต่<b>แข็ง ฐานกว้าง หรือปวดบีบ</b> → คิดถึง prolapsed myoma หรือมะเร็ง ไม่บิดทันที"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลาง</b> — ตรงคีย์รุ่นพี่และ RTCOG GY 68-038 ที่ใช้ HPV · ข้อคล้ายกันปี SI130 คีย์ตอบ<b>บิดติ่งก่อนแล้วเก็บ LBC</b> เพราะไม่มีแนวทางบังคับลำดับ จึงให้ยึดช้อยที่มีในชุดนั้น",
mnemonic="<b>\"เก็บก่อน บิดทีหลัง ส่งพยาธิเสมอ\"</b>",
guide="RTCOG GY 68-038 Gynecologic Cancer Screening (2568); Berek & Novak's Gynecology 17th ed. (2025) — Benign diseases of the cervix; Williams Gynecology 4th ed. (2020) — Benign disorders of the lower genital tract",
variants=[
"หลังบิดติ่ง ผล HPV กลับมาเป็นชนิด 18 บวก ส่วนพยาธิของติ่ง benign → <b>colposcopy</b>",
"หญิง 32 ปี ติ่งที่ os แต่ HPV ลบเมื่อปีก่อน → <b>บิดติ่งส่งพยาธิ ไม่ต้องคัดกรองซ้ำ</b>",
"หญิงบิดติ่งแล้วกลับมาเป็นซ้ำหลายครั้งพร้อม AUB → <b>TVS/hysteroscopy ดูโพรงมดลูก</b>",
"Primary HPV บวกชนิดอื่น และ reflex cytology เป็น NILM → <b>ตรวจซ้ำใน 1 ปี</b>"])
R(K,rec='ตัวพิมพ์: "42. 32 years old woman During cervical cancer screening check up, polypoid 1x2 cm at cervical os was found and have bleeding when contact. Last pap 3 years ago: normal. Others unremarkable. What is appropriate management" · ช้อย: 1.Twist polyp now and followup for liquid based cytology 2 weeks later · 2.Twist polyps and liquid based cytology subsequently · 3.Colposcopy and cervical mass biopsy · 4. Liquid based cervical cytology · 5.high risk HPV test and twist polyps subsequently · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: โจทย์และช้อยเดียวกัน · คำตอบตัวแดง <b>"5.high risk HPV test and twist polyps subsequently"</b> · ลายมือเขียว: ขีดเส้นใต้ "Last pap 3 years ago" → "มารอบนี้ก็ตรวจได้แล้ว." · ลูกศรชี้ช้อย 5 "คาบ CBL 134 อาจารย์บอกอันนี้." · คำอธิบายพิมพ์: "ก็ทำ HPV risk test ไปก่อนแล้วก็ในโจทย์มีเป็น polypoid shape แล้วก็มี bleeding when contact สตคิดว่าก็ทำเป็น twist polyps ไปเลย" · "คือตอนแรกกเค้าสงสัยว่าตะไมไม่ส่ง co-test ไปเลย" · ภาพข้อความแชตที่แปะ (ไม่ระบุชื่อ): "จริงๆมันคือ hpv based เหมือนกันจ้า Primary hpv Cotesting" · "ในไทย เค้าเน้นอยากให้ทุกคนได้ screen แบบ ไว้ triage ก็เลยทำแค่ primary hpv ไปก่อน ถ้า neg ก็ยาวไป ถ้า pos ก็ reflex cytology" · "แต่ชีวิตจริง ถ้าคนไข้ไม่ติดอะไร พี่ทำ cotest นะ 5555 พี่เคยเจอ hsil hpv neg มาแล้วจาก cotest ซึ่งไป colpo ก็มี lesion ด้วย 555 (ซึ่งถ้าทำแค่ hpv พอ neg ก็ยาวเลย 5ปี แต่เจอไม่บ่อยๆ)" · "แต่บางทีราคาที่เค้าต้องจ่ายมันมากขึ้นด้วย เค้าอาจทำแค่ liquid cytology ที่เรา cyto 350 hpv อีก600 บางทีราคาอาจจะสูงไปสำหรับคนไข้ด้วยจ้า"')
T(K,['Cervix'])

K='SI133|Ro407|45'
F(K,
interp="ถามสิ่งที่<b>ไม่ใช่ secondary prevention</b> ของมะเร็งปากมดลูกจาก HPV → ต้องวางแต่ละวิธีบนเส้นเวลา ก่อนติดเชื้อ, มีรอยโรคก่อนมะเร็ง, เป็นมะเร็งแล้ว แล้วหาตัวที่<b>อยู่คนละช่วง</b>",
why="ระดับการป้องกันแบ่งตามจุดที่เข้าไปขัดเส้นทางโรค · <b>Primary</b> กันไม่ให้ติดเชื้อ: HPV vaccine, ถุงยาง, ลดจำนวนคู่นอน, เลิกบุหรี่ · <b>Secondary</b> หาและรักษารอยโรคก่อนลุกลาม: HPV test, cytology, co-test, VIA, colposcopy, LEEP, ablation · <b>Tertiary</b> รักษามะเร็งที่เป็นแล้วเพื่อลดความพิการและการตาย · วัคซีนกระตุ้น <b>neutralizing antibody ต่อ L1</b> ก่อนรับเชื้อ และ<b>ไม่รักษาเชื้อหรือ CIN ที่มีอยู่</b> จึงเป็น primary เท่านั้น",
tail="ไฟล์เฉลย A ตรงกับรุ่นพี่ที่เขียนว่า <b>\"HPV vaccine -&gt; primary\"</b>",
wrong={
"B":"ข้อความถูก: LEEP เป็น secondary เพราะ<b>ตัดรอยโรคก่อนมะเร็ง (CIN 2–3)</b> ออกก่อนกลายเป็นมะเร็ง แม้ชื่อจะเป็นการรักษา แต่รักษา precancer ไม่ใช่มะเร็ง จึงไม่นับเป็น tertiary",
"C":"ข้อความถูก: Co-testing เป็น secondary เพราะใช้ <b>HPV ร่วมกับ cytology</b> ค้นหาคนที่เสี่ยงหรือมีรอยโรคแล้วแต่ยังไม่มีอาการ RTCOG 2568 ให้ตรวจ<b>ทุก 5 ปี</b> ในหญิงอายุ 25 ปีขึ้นไป",
"D":"ข้อความถูก: HPV-based screening เป็น secondary เพราะ<b>ตรวจพบการติดเชื้อที่เกิดขึ้นแล้ว</b> ไม่ได้กันการติดเชื้อ ชื่อมีคำว่า HPV เหมือนวัคซีนจึงสลับกันง่าย · ตรวจทุก 5 ปี",
"E":"ข้อความถูก: Colposcopy เป็น secondary เพราะเป็นขั้น<b>ยืนยันหลังคัดกรองผิดปกติ</b> ช่วยหาตำแหน่งตัดชิ้นเนื้อเพื่อพบ CIN 2–3 และรักษาได้ก่อนลุกลาม ไม่ได้ป้องกันการติดเชื้อ"},
trap="เห็น LEEP เป็นหัตถการรักษาแล้วคิดว่าเป็น tertiary — ดูที่<b>สิ่งที่รักษา</b>: precancer = secondary, cancer = tertiary · และคำว่า <b>HPV</b> มีทั้งในวัคซีน (primary) และการตรวจ (secondary) ให้ดูว่ากันหรือหา",
summary=[
"<b>Primary</b> = กันการติดเชื้อ: HPV vaccine, ถุงยาง, ลดคู่นอน, <b>เลิกบุหรี่</b>",
"<b>Secondary</b> = คัดกรอง + ยืนยัน + รักษา precancer: HPV test, Pap, VIA, colposcopy, LEEP, cryotherapy",
"<b>Tertiary</b> = รักษามะเร็งที่เป็นแล้ว: radical hysterectomy, CCRT และ palliative care",
"WHO 90-70-90 ภายในปี 2030: <b>วัคซีน 90%</b> ก่อนอายุ 15, <b>คัดกรอง 70%</b> ที่อายุ 35 และ 45, <b>รักษา 90%</b>",
"วัคซีนให้ได้ผลดีที่สุด<b>ก่อนมีเพศสัมพันธ์</b>; เริ่มก่อนอายุ 15 ใช้ 2 เข็มห่างอย่างน้อย 6 เดือน",
"อายุ ≥15 ปีหรือภูมิคุ้มกันต่ำ ใช้<b>ชุด 3 เข็ม</b>ตามตารางมาตรฐาน (0, 1–2, 6 เดือน)",
"ฉีดวัคซีนแล้ว<b>ยังต้องคัดกรองตามรอบ</b> เพราะไม่คลุมทุกสายพันธุ์"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ สไลด์ศิริราชเรื่อง Prevention และกรอบ WHO · ช้อยที่จดจริงคือ cytology, LEEP, hrHPV testing, HPV vaccine เว็บปรับเป็น 5 ช้อย แต่<b>ตัวที่แปลกพวกยังเป็นวัคซีน</b>",
mnemonic="<b>\"ฉีด = primary · ส่อง/ตรวจ/ตัด CIN = secondary · รักษามะเร็ง = tertiary\"</b>",
guide="WHO Global strategy to accelerate the elimination of cervical cancer (2020); WHO position paper on HPV vaccines (2022); RTCOG GY 68-038 Gynecologic Cancer Screening (2568); Berek & Novak's Gynecology 17th ed. (2025)",
variants=[
"หญิง SCC stage IIB ได้ CCRT จัดเป็นการป้องกันระดับใด → <b>tertiary prevention</b>",
"รณรงค์ใช้ถุงยางและเลิกบุหรี่เพื่อลดมะเร็งปากมดลูก → <b>primary prevention</b>",
"พยาบาลชุมชนทำ VIA แล้วจี้เย็นในวันเดียวกัน (screen-and-treat) → <b>secondary prevention</b>",
"หญิง 26 ปี มี CIN 2 ถามว่าฉีดวัคซีนแล้ว CIN จะหายไหม → <b>ไม่หาย วัคซีนไม่ใช่การรักษา</b>"])
S('SI131|Ro409–410|16',K,tail="ไฟล์เฉลย A ตรงกับคีย์รุ่นพี่ที่ตอบ <b>HPV vaccination</b> และบันทึกว่าเป็นข้อสอบเก่า",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และกรอบ WHO · rotate นี้<b>จดช้อยมาครบ</b> และข้อเดียวกันออกซ้ำใน SI133 จึงควรจำทั้งสามระดับ เผื่อเปลี่ยนไปถาม primary หรือ tertiary")
R(K,rec='ตัวพิมพ์: "45. What is not secondary prevention of HPV" · ช้อย: 1.Cytology · 2.LEEP · 3.HrHPV testing · 4.HPV vaccine · ไม่มีลายมือหรือไฮไลต์',
key_='ตัวพิมพ์: "45 What is not secondary prevention of HPV" · "1.Cytology -&gt; cervical cancer screening -&gt; secondary" · "2.LEEP -&gt; treatment of precancerous lesion -&gt; secondary" · "3.HrHPV testing -&gt; cervical cancer screening -&gt; secondary" · <b>"4.HPV vaccine -&gt; primary"</b> (ตัวแดง = คำตอบ) · สไลด์ศิริราชที่แปะ "Prevention": Primary prevention — HPV vaccination · Secondary prevention — Screening and treatment of precancerous lesions · Tertiary prevention — Effective treatment of clinical disease (ลายมือเหนือช่อง: "รีบรักษาตั้งแต่ early stage") · ด้านล่างเป็นเส้นทาง Normal ⇄ HPV infection/CIN 1 (persistence) ⇄ CIN 2,3 → Cancer · อ้างอิงบนสไลด์: Berek and Novak 16th ed., Berek and Hacker 6th ed. · หมายเหตุพิมพ์: "* ออกใน MEQ กับ SEQ ได้นะเหมือนจะเคยออก เสริมตรง primary prevention อาจจะเพิ่มพวกเรื่องถุงยาง คู่นอนไรงี้"')
save('A7_4')
