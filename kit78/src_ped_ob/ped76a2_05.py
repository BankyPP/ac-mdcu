from _save import save,mkap
P={}
K=lambda n:f'MDCU76|RoD|{n}'
P[K(1)]=dict(
interp="เด็กหญิง 5 ปี <b>ปัสสาวะแสบขัดและบ่อย ไม่มีไข้ ดูแข็งแรง กินได้ ตรวจปัสสาวะพบ pyuria</b> = cystitis (UTI ส่วนล่าง) — ถาม antibiotic ที่เหมาะที่สุด ต้องเลือก<b>ทั้งชนิดยาและทางให้</b>",
why="ไม่มีไข้ ไม่ปวดเอว แปลว่าเชื้ออยู่แค่<b>กระเพาะปัสสาวะ</b> เชื้อหลักคือ <b>E. coli</b> เด็กที่กินได้และดูดีให้<b>ยากินได้ผลเท่ายาฉีด</b> cefixime เป็น cephalosporin รุ่น 3 ชนิดกิน ครอบคลุม gram-negative ในลำไส้และขับทางปัสสาวะ ขนาด <b>8 mg/kg/วัน</b> ก่อนให้ยาต้อง<b>เก็บปัสสาวะเพาะเชื้อ</b>แบบ midstream แล้วปรับยาให้แคบลงตามผล cystitis ใช้ระยะสั้นกว่า febrile UTI และต้องหา<b>ท้องผูกกับการกลั้นปัสสาวะ</b> · ตรงคีย์ในไฟล์ตอบ A โดยโจทย์เดิมจดว่า <b>\"UTI afebrile ให้อะไร\"</b> คู่กับ Ciprofloxacin",
wrong=dict(
B="Ciprofloxacin ครอบคลุมดีแต่<b>ไม่ใช่ยาแรกในเด็ก</b> เพราะผลต่อเอ็น/ข้อและการดื้อยา — จะถูกถ้าเป็นเด็กมี neurogenic bladder <b>UTI จาก Pseudomonas</b> ที่ไวต่อยานี้และไม่มียากินอื่น",
C="Ceftriaxone IV ใช้เมื่อ<b>ไข้สูง ดูป่วย อาเจียน</b> รายนี้ไม่จำเป็นต้องเจ็บตัวหรือนอนโรงพยาบาล — จะถูกถ้าเป็นเด็ก 5 ปี<b>ไข้ 39.8 °C หนาวสั่น อาเจียนทุกมื้อ</b> เคาะเจ็บเอว",
D="Gentamicin ฆ่า gram-negative ได้ดี แต่เป็นยาฉีดและ<b>พิษต่อไตและหู</b> จึงเกินจำเป็น — จะถูกถ้าเป็นทารก 10 วัน<b>มีไข้จาก UTI</b> ให้คู่กับ ampicillin พร้อมตรวจระดับยา",
E="Vancomycin ครอบคลุม<b>เฉพาะ gram-positive</b> จึงไม่ฆ่า E. coli ซึ่งเป็นเชื้อหลัก — จะถูกถ้าเป็นเด็กคาสายสวนนาน <b>ไข้ ดูป่วย เพาะได้ Enterococcus ดื้อ ampicillin</b>"),
trap="เห็น UTI แล้วเลือก<b>ยาฉีด</b>เพราะกลัวแผลเป็นที่ไต หรือ ciprofloxacin ตามแนวผู้ใหญ่ — ถามสองข้อ: <b>มีไข้/ดูป่วยหรือไม่ และกินได้หรือไม่</b> ไม่ป่วยและกินได้ = <b>cephalosporin ชนิดกิน</b>",
summary=["Cystitis: <b>แสบ ขัด บ่อย ปวดหัวหน่าว ไม่มีไข้</b>; pyelonephritis: ไข้ ≥38 °C ปวดเอว อาเจียน",
"เชื้อ: <b>E. coli ราว 80–90%</b> ที่เหลือคือ Klebsiella, Proteus, Enterococcus และ S. saprophyticus ในวัยรุ่น",
"เก็บปัสสาวะ: คุมได้ = <b>midstream</b>; ใส่ผ้าอ้อม = <b>catheter หรือ suprapubic</b> ไม่ใช้ถุงเพื่อเพาะเชื้อ",
"ยากินเริ่มต้น: <b>cefixime, cephalexin, amoxicillin-clavulanate หรือ TMP-SMX</b> ตามความไวในพื้นที่",
"ให้ยาฉีดเมื่อ <b>toxic อาเจียน ทารกอายุน้อยมาก หรือยากินล้มเหลว</b>",
"Imaging: AAP 2026 ให้ <b>ultrasound หลัง febrile UTI ครั้งแรก</b>; cystitis ไม่มีไข้ครั้งแรกไม่ต้องทำทุกราย",
"กันซ้ำ: <b>รักษาท้องผูก ปัสสาวะทุก 2–3 ชั่วโมง ดื่มน้ำพอ เช็ดจากหน้าไปหลัง</b>"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ตรงหลักยากินในเด็กที่ดูดี ต้นฉบับ<b>ไม่ได้จดอายุ</b> (เว็บเติม 5 ปี) ถ้าเป็นทารกแรกเกิดคำตอบจะเปลี่ยนเป็นยาฉีด และพื้นที่ที่ ESBL สูงต้องดูผลเพาะเชื้อ",
variants=["เด็กหญิง 6 ปี UTI ซ้ำ 3 ครั้ง ถ่ายแข็ง กลั้นปัสสาวะ → <b>รักษา bladder-bowel dysfunction ก่อน</b>",
"ทารก 3 สัปดาห์ไข้ 38.5 °C UA พบ WBC มาก → <b>รับไว้ sepsis workup และยา IV</b>",
"เด็ก 2 ปีไม่มีอาการ ตรวจพบ E. coli 10⁵ แต่ไม่มี pyuria → <b>asymptomatic bacteriuria ไม่ต้องรักษา</b>",
"เด็กชาย 1 ปี UTI ซ้ำ หนังหุ้มปลายตีบ → <b>topical steroid หรือขลิบ</b>"],
mnemonic="<b>\"ไม่ไข้ กินได้ = Cefixime กิน · ไข้ อาเจียน = Ceftriaxone ฉีด\"</b>",
guide="AAP Clinical Practice Guideline: UTI in Children 8 Days to 5 Years (2026); Nelson Textbook of Pediatrics 22nd ed. (Urinary tract infections)")

P[K(2)]=dict(
interp="เด็ก 6 ปี chronic liver failure มีรอยช้ำ <b>platelet 350,000 ปกติ แต่ PT 32 (11–12) ยาวมากกว่า aPTT 51 (28–32)</b> — ถามสาเหตุของเลือดออก ต้องหา<b>ความผิดปกติของ coagulation factor</b> ที่เข้ากับโรคตับ",
why="PT ยาวเกือบ 3 เท่าขณะ aPTT ยาวน้อยกว่า บอกว่า <b>factor VII ลดมากที่สุด</b> เข้ากับการขาด vitamin K–dependent factors (II, VII, IX, X) โรคตับเรื้อรังมักมี<b>น้ำดีคั่ง ดูดซึม vitamin K ไม่ได้</b> จึงเติม γ-carboxyl ไม่ได้ Platelet ปกติค้าน DIC การทดสอบคือให้ vitamin K แล้ว PT ควรสั้นลงใน 24 ชั่วโมง · คีย์ในไฟล์ตอบ A (Dysfibrinogenemia) โดยอ้าง<b>\"Slide CMU Intensive Hemato Review\"</b> แต่เว็บตอบ C เพราะ dysfibrinogenemia เด่นที่ <b>thrombin time ยาว</b> ซึ่งโจทย์ไม่ได้ให้ และไม่ค่อยทำให้ PT ยาวขนาดนี้",
wrong=dict(
A="Dysfibrinogenemia พบได้จริงในโรคตับเรื้อรัง แต่<b>TT/reptilase time ยาวเด่น</b> PT, aPTT ยาวเล็กน้อย — จะถูกถ้าเป็นเด็กโรคตับ <b>ได้ vitamin K แล้วไม่ดีขึ้น TT ยาว fibrinogen activity ต่ำกว่า antigen</b>",
B="Acquired hemophilia คือ <b>autoantibody ต่อ factor VIII</b> ทำให้ aPTT ยาวอย่างเดียว PT ปกติ — จะถูกถ้าเป็นหญิงหลังคลอด <b>จ้ำใหญ่ aPTT 90 PT ปกติ mixing ไม่แก้</b>",
D="Hypofibrinolysis ทำให้ลิ่มเลือดสลายช้า จึง<b>เสี่ยงอุดตัน ไม่ใช่เลือดออก</b> และไม่ทำให้ PT ยาว — <b>ไม่มีสถานการณ์ใดที่อธิบายรอยช้ำได้</b> เพราะโรคตับที่เลือดออกมักเป็น hyperfibrinolysis",
E="DIC ทำให้ PT และ aPTT ยาวได้ แต่ต้องมี <b>platelet ต่ำ fibrinogen ต่ำ D-dimer สูง</b> — จะถูกถ้าเป็นเด็ก 6 ปี<b>ช็อกจากติดเชื้อ platelet 35,000</b> เลือดซึมจากรอยเจาะ smear พบ schistocyte"),
trap="เห็น PT และ aPTT ยาวทั้งคู่ในโรคตับแล้วตอบ <b>DIC หรือ dysfibrinogenemia</b> — ดู <b>platelet</b> ก่อน (ปกติ = ไม่ใช่ DIC) แล้วดู <b>TT</b>: ยาว = fibrinogen ผิดปกติ · ปกติ = ขาด factor และ PT นำ = <b>vitamin K</b>",
summary=["Vitamin K–dependent: <b>II, VII, IX, X, protein C, S</b>; VII half-life สั้นสุดราว 6 ชั่วโมง PT จึงยาวก่อน",
"แยกสามภาวะ: <b>ขาด K = V, VIII ปกติ · ตับวาย = V ต่ำ VIII สูง · DIC = V, VIII ต่ำทั้งคู่</b>",
"PT ไม่ดีขึ้นหลัง <b>vitamin K ทางฉีด 24 ชั่วโมง</b> = ตับสร้าง factor ไม่ได้ ซึ่งพยากรณ์แย่",
"ตับวายจริงมี<b>หลายกลไกร่วมกัน</b>: สร้าง factor ลด ขาด K, dysfibrinogenemia และเกล็ดเลือดต่ำจากม้ามโต",
"TT ยาว: <b>heparin, fibrinogen ต่ำ, dysfibrinogenemia</b>; reptilase time ไม่ถูกรบกวนจาก heparin",
"เลือดออกจริงหรือก่อนหัตถการ: <b>vitamin K ± FFP 10–15 mL/kg, cryoprecipitate เมื่อ fibrinogen ต่ำ</b>",
"INR ในโรคตับ<b>ไม่ทำนายเลือดออกได้ดี</b> เพราะสารกันเลือดแข็งก็ลดด้วย จึงไม่ให้ FFP เพื่อแก้ตัวเลข"],
opinion="ไม่ตรงกับคีย์ A — เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลาง</b> เพราะ PT เด่นและ platelet ปกติ แต่โจทย์เขียน liver failure ไม่ใช่ cholestasis และ<b>ไม่ให้ค่า TT, fibrinogen หรือ factor V</b> กลไกหลักที่ถูกที่สุดคือสร้าง factor ลด ซึ่งไม่มีในช้อย",
variants=["เด็กตับวายเฉียบพลัน INR 4 ให้ vitamin K แล้วไม่ลด ซึม → <b>ตับสร้าง factor ไม่ได้ ส่งศูนย์ปลูกถ่ายตับ</b>",
"ทารก 5 สัปดาห์กินนมแม่ ไม่ได้ vitamin K ชัก PT ยาวมาก → <b>late VKDB</b>",
"เด็กชาย aPTT 80 PT ปกติ เลือดออกในข้อ → <b>hemophilia ตรวจ factor VIII/IX</b>",
"เด็ก cystic fibrosis มีจ้ำ PT ยาว → <b>ขาด vitamin K จากดูดซึมไขมันไม่ได้</b>"],
mnemonic="<b>\"PT นำ = K (VII ไปก่อน) · TT ยาว = Fibrinogen · Plt ต่ำ = DIC\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Acquired coagulation disorders; Postneonatal vitamin K deficiency); Harrison's 22nd ed. 2025 (Coagulation disorders)")

P[K(3)]=dict(
interp="เด็ก <b>TOF ที่ยังไม่ได้ผ่าตัด</b> จะไปทา fluoride ที่ฟัน — ถามว่าต้องให้ยาป้องกัน infective endocarditis ตัวใด ต้องพิจารณา<b>ทั้งชนิดโรคหัวใจและชนิดหัตถการ</b>",
why="ต้องเข้า<b>สองเงื่อนไขพร้อมกัน</b>จึงให้ยา: (1) หัวใจเสี่ยงสูงสุด ซึ่ง <b>unrepaired cyanotic CHD อย่าง TOF เข้าเกณฑ์</b> (2) หัตถการที่<b>แตะเนื้อเหงือก รอบปลายรากฟัน หรือเจาะเยื่อบุช่องปาก</b> การทา fluoride สัมผัสแค่ผิวเคลือบฟัน ไม่ทำให้เลือดออกหรือมีเชื้อเข้ากระแสเลือด จึงขาดเงื่อนไขที่สองและไม่ต้องให้ยา การให้โดยไม่จำเป็นเสี่ยง<b>แพ้ยาและเชื้อดื้อ</b> ทั้งที่ fluoride ช่วยลดฟันผุซึ่งเป็นแหล่งเชื้อ · ตรงคีย์ในไฟล์ตอบ E โดยช้อยเดิมจดว่า <b>\"Unnecessary antibiotic\"</b>",
wrong=dict(
A="Amoxicillin 50 mg/kg (สูงสุด 2 g) เป็น<b>ยาแรกเมื่อต้องป้องกันจริง</b> แต่หัตถการนี้ไม่เข้าเกณฑ์ — จะถูกถ้าเป็นเด็ก TOF คนเดียวกันที่<b>มาถอนฟันกรามผุ</b> และไม่แพ้ penicillin",
B="Sulfadiazine ใช้ป้องกัน <b>rheumatic fever ซ้ำ</b> ในผู้แพ้ penicillin ไม่ใช่ป้องกัน IE — จะถูกถ้าเป็นเด็ก 10 ปี<b>เคยเป็น rheumatic carditis แพ้ penicillin</b> ต้องกินยาทุกวันต่อเนื่อง",
C="Co-trimoxazole ไม่ใช่ยาป้องกัน IE เพราะ <b>viridans streptococci ไวไม่แน่นอน</b> — จะถูกถ้าเป็นเด็กติดเชื้อ HIV <b>CD4 ต่ำ</b> ที่ต้องป้องกัน Pneumocystis pneumonia",
D="Ceftriaxone 50 mg/kg IM/IV เป็นทางเลือกเมื่อ<b>ต้องป้องกันแต่กินยาไม่ได้</b> — จะถูกถ้าเป็นเด็ก TOF <b>งดน้ำงดอาหารเพื่อถอนฟันใต้ยาสลบ</b> และไม่เคย anaphylaxis จาก penicillin"),
trap="เห็น <b>TOF + ทันตแพทย์</b> แล้วตอบ amoxicillin ทันที — ผ่านด่านหัวใจแล้วต้องถามด่านที่สองเสมอ: <b>หัตถการนี้ทำให้เหงือกเลือดออกหรือไม่</b> ทา fluoride, X-ray, ปรับเครื่องมือจัดฟัน = ไม่ให้",
summary=["หัวใจเสี่ยงสูงสุด: <b>ลิ้นเทียม · เคย IE · cyanotic CHD ยังไม่แก้ · วัสดุใหม่ ≤6 เดือน · รอยรั่วข้างวัสดุ · ปลูกถ่ายหัวใจที่ลิ้นผิดปกติ</b>",
"ต้องให้: <b>ถอนฟัน ขูดหินปูนใต้เหงือก ผ่าตัดเหงือก รักษารากเลยปลายราก</b>",
"ไม่ต้องให้: <b>fluoride, sealant, X-ray ฟัน, ฟันน้ำนมหลุดเอง, ฉีดยาชาผ่านเนื้อที่ไม่ติดเชื้อ</b>",
"ให้<b>ครั้งเดียว 30–60 นาทีก่อนทำ</b>; ลืมให้ยังให้ได้ภายใน 2 ชั่วโมงหลังทำ",
"แพ้ penicillin: <b>cephalexin 50 mg/kg, azithromycin 15 mg/kg หรือ doxycycline</b>; AHA 2021 ไม่ใช้ clindamycin",
"VSD, ASD, PDA ที่ยังไม่ปิด และ MVP <b>ไม่ต้องให้</b> แม้ถอนฟัน; หัตถการ GI/GU ก็ไม่ให้เพื่อกัน IE",
"สุขภาพช่องปากสำคัญกว่ายา: <b>แปรงฟันวันละ 2 ครั้ง พบทันตแพทย์ทุก 6 เดือน</b> ทา fluoride varnish สม่ำเสมอ"],
opinion="เห็นด้วยกับคีย์ E <b>ความมั่นใจสูง</b> — ตรง AHA 2021 ที่จำกัดยาไว้เฉพาะหัตถการซึ่งแตะเหงือกหรือเจาะเยื่อบุ ถ้าวันเดียวกันมี<b>ขูดหินปูนใต้เหงือกหรือถอนฟัน</b> ต้องให้ amoxicillin ตามหัตถการที่เสี่ยงที่สุด",
variants=["เด็ก VSD เล็กยังไม่ปิด จะถอนฟัน → <b>ไม่ต้องให้ยาป้องกัน IE</b>",
"เด็กปิด ASD ด้วย device มา 3 เดือน จะถอนฟัน → <b>amoxicillin 50 mg/kg ก่อนทำ 30–60 นาที</b>",
"เด็ก TOF เคย anaphylaxis จาก amoxicillin จะถอนฟัน → <b>azithromycin 15 mg/kg</b>",
"เด็กลิ้นเทียมไข้ 10 วัน มีจุดเลือดออกใต้เล็บ → <b>hemoculture 3 ชุดก่อน antibiotic และ echo</b>"],
mnemonic="<b>\"สองด่าน: หัวใจเสี่ยง + เหงือกเลือดออก — ขาดด่านเดียว = ไม่ให้\"</b>",
guide="AHA Scientific Statement: Prevention of Viridans Group Streptococcal Infective Endocarditis (2021); Nelson Textbook of Pediatrics 22nd ed. (Infective endocarditis)")

P[K(4)]=dict(
interp="ทารกคลอดด้วย forceps มี <b>subgaleal hemorrhage จนช็อก</b> หลายชั่วโมงต่อมา<b>แขนขาขวากระตุกพร้อม desaturation</b> = focal seizure จากรอยโรคสมองซีกซ้าย — ถามการตรวจหา<b>สาเหตุ</b>ที่เหมาะที่สุด",
why="ชัก<b>ข้างเดียว</b>หลังคลอดด้วยเครื่องมือและช็อก มีสองสาเหตุหลัก: <b>เลือดออกในกะโหลก</b>จากการบาดเจ็บเดียวกัน และ<b>สมองขาดเลือด</b>จากความดันต่ำ ทั้งคู่เห็นได้จากภาพสมอง CT ทำได้เร็ว เห็น<b>เลือดออก กะโหลกแตก และ hypodensity ของสมองขาดเลือด</b> ซึ่งกำหนดว่าต้องผ่าตัดหรือแก้การแข็งตัวของเลือดหรือไม่ ระหว่างนั้นดูแล ABC ตรวจ glucose, Ca, Na และให้ <b>phenobarbital 20 mg/kg</b> · ตรงคีย์ในไฟล์ตอบ B ซึ่งอธิบายว่า <b>\"hypovolemic shock → poor tissue perfusion → brain ischemia, CT จะเจอ hypodensity\"</b>",
wrong=dict(
A="EEG เป็นมาตรฐาน<b>ยืนยันว่าเป็นชักจริง</b>และเฝ้าชักที่ไม่แสดงอาการ แต่ไม่บอกรอยโรค — จะถูกถ้าเป็นทารก HIE <b>ได้ยากันชักแล้ว หยุดกระตุกแต่ยังไม่ตื่น</b> สงสัย subclinical seizure",
C="LP ใช้หา <b>meningitis</b> แต่รายนี้อธิบายได้ด้วยการบาดเจ็บ และเจาะขณะช็อก เลือดแข็งตัวผิดปกติเป็นอันตราย — จะถูกถ้าเป็นทารก 5 วัน<b>ไข้ ซึม กระหม่อมโป่ง ชัก</b> ความดันคงที่",
D="Hemoculture หาเชื้อในเลือด เหมาะเป็นการตรวจร่วมเมื่อสงสัย sepsis แต่<b>ไม่อธิบายชักข้างเดียว</b> — จะถูกถ้าเป็นทารก 3 วัน แม่น้ำเดิน 30 ชั่วโมง <b>ซึม อุณหภูมิไม่คงที่ หยุดหายใจ</b>",
E="Ammonia สูงใน <b>urea cycle defect</b> อาการมักเริ่มหลังกินนม 1–3 วัน และชักทั้งตัว — จะถูกถ้าเป็นทารก 3 วัน<b>คลอดปกติ แล้วซึมลง อาเจียน หายใจเร็ว</b> respiratory alkalosis"),
trap="เห็น jerky movement แล้วเลือก <b>EEG</b> — EEG ตอบว่า<b>ชักหรือไม่</b> แต่โจทย์มีเหตุชัด (forceps, ช็อก) และชัก<b>ข้างเดียว</b> สิ่งที่เปลี่ยนการรักษาคือ<b>มีเลือดออกหรือสมองขาดเลือดหรือไม่</b> จึงต้องทำภาพ",
summary=["สาเหตุชักในทารกแรกเกิด: <b>HIE (บ่อยสุด), stroke, เลือดออก, ติดเชื้อ, glucose/Ca/Na ผิดปกติ, metabolic</b>",
"ตรวจทันทีทุกราย: <b>glucose, Ca, Mg, Na, blood gas</b> แล้วแก้ก่อนหรือพร้อมยากันชัก",
"เลือกภาพ: <b>US ข้างเตียงทำก่อนได้ · CT เร็ว เห็นเลือดและกระดูก · MRI ไวที่สุดต่อ HIE/stroke</b>",
"ยาแรกคือ <b>phenobarbital 20 mg/kg IV</b> (ILAE 2023); ต่อด้วย phenytoin, levetiracetam หรือ midazolam",
"Subgaleal: <b>ข้าม suture นุ่มกระเพื่อม ลามถึงท้ายทอยและหลังหู</b> จุเลือดได้มากกว่าครึ่งของตัวทารก",
"รักษาช็อกจากเลือดออก: <b>NSS 10–20 mL/kg แล้วรีบให้ PRC</b> พร้อม FFP, platelet, vitamin K",
"ชักจริงต่างจาก jitteriness: <b>จับแล้วไม่หยุด ไม่ถูกกระตุ้นด้วยสัมผัส มีตาเหลือกหรือ SpO2 ตก</b>"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจปานกลางถึงสูง</b> — ภาพสมองเปลี่ยนการรักษาได้ทันที แต่ปัจจุบันนิยม <b>cranial US ก่อน และ MRI เป็นมาตรฐาน</b>เพื่อเลี่ยงรังสี ส่วน EEG ควรทำควบคู่กัน ในช้อยนี้มี CT เป็นภาพเพียงข้อเดียว",
variants=["ทารกแม่เบาหวาน 3 ชั่วโมง ชัก glucose 18 → <b>D10W 2 mL/kg IV แล้ว infusion</b>",
"ทารก HIE ปานกลาง อายุ 3 ชั่วโมง ≥36 สัปดาห์ → <b>therapeutic hypothermia 33.5 °C 72 ชั่วโมง</b>",
"ทารก 2 วันแข็งแรงดี ชักแขนขวาซ้ำ ๆ US ปกติ → <b>MRI หา perinatal arterial stroke</b>",
"ทารก 5 วันมือสั่นเมื่อร้อง จับแล้วหยุด → <b>jitteriness ตรวจ glucose, Ca</b>"],
mnemonic="<b>\"ชักข้างเดียว + คลอดยาก = ต้องเห็นสมอง (ภาพ) · EEG บอกแค่ว่าชัก\"</b>",
guide="ILAE Guidelines and Consensus-Based Recommendations: Treatment of Seizures in the Neonate (2023); Nelson Textbook of Pediatrics 22nd ed. (Neonatal seizures; Birth injury)")
if __name__=='__main__': save(P,'data_ped','zq76A2_05')
