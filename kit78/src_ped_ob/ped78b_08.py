from _save import save,mkap
P={}
K=lambda n:f'MDCU78|RoB|{n}'
P[K(43)]=dict(
interp="ทารกแรกเกิด<b>ตัวอ่อน ร้องเบา หายใจลำบาก แต่ตื่นตัวดี</b> และ<b>แม่อ่อนล้าแม้แค่ลืมตาหรือกินข้าว</b> = แม่น่าจะเป็น myasthenia gravis → <b>transient neonatal MG</b> — ถามการตรวจยืนยัน",
why="IgG ต่อ <b>acetylcholine receptor</b> ของแม่ผ่านรกไปปิดตัวรับที่ neuromuscular junction ของทารก เกิดราว <b>10–20% ของลูกแม่ MG</b> อาการเริ่ม<b>ภายใน 72 ชั่วโมง</b>: ร้องเบา ดูดไม่ดี หน้าไม่ขยับ หายใจตื้น โดย<b>รู้ตัวดีและ reflex ยังอยู่</b> หายเองใน 2–4 สัปดาห์เมื่อ antibody หมดไป คำใบ้จากแม่จึงนำไปสู่ <b>anti-AChR antibody ทั้งแม่และลูก</b> ดูแลการหายใจ ให้อาหารทางสาย และ neostigmine ก่อนกินนม · ตรงคีย์ในไฟล์ตอบ B ช้อยเดิมจดว่า <b>\"Anti-acetylcholine receptor assay\"</b>",
wrong=dict(
A="SMA type 1 (SMN1) ทำให้ frog-leg และตื่นตัวดีเหมือนกัน แต่<b>แม่ปกติ reflex หาย มี tongue fasciculation</b> — จะถูกถ้าเป็นทารก 2 เดือน อ่อนแรงมากขึ้น <b>ลิ้นพลิ้ว อกรูประฆัง</b>",
C="Methylation 15q11–q13 ตรวจ <b>Prader-Willi</b> ซึ่งตัวอ่อนมากและดูดไม่ดี แต่ไม่ค่อยหายใจลำบากและแม่ปกติ — จะถูกถ้าเป็นทารกชายตัวอ่อน <b>อัณฑะไม่ลง ซึม ตาชิดรูปอัลมอนด์</b>",
D="CK สูงใน <b>congenital muscular dystrophy</b> แต่ปกติในโรคที่ junction จึงไม่ยืนยัน — จะถูกถ้าเป็นทารกตัวอ่อน <b>ข้อติดหลายข้อ</b> ร่วมกับความผิดปกติของสมองและตา",
E="Microarray หา copy-number variant ในเด็ก<b>รูปลักษณ์ผิดปกติหลายระบบ</b> — จะถูกถ้าเป็นทารกตัวอ่อนมี <b>หัวใจพิการ หน้าแปลก และพัฒนาการช้า</b> โดยไม่เข้ากับโรคใดชัด"),
trap="เห็น <b>frog-leg + ร้องเบา + ตื่นตัวดี</b> แล้วเลือก SMN1 ทันที — โจทย์ใส่<b>ประวัติแม่</b>มาเพื่อเปลี่ยนคำตอบ และ SMA type 1 มักเริ่มหลังเกิดเป็นสัปดาห์ถึงเดือน ไม่ใช่วันแรก",
summary=["Neonatal MG: <b>antibody จากแม่ เริ่มใน 72 ชั่วโมง หายใน 2–4 สัปดาห์</b> (ช้าสุดราว 2–3 เดือน)",
"แม่อาจ<b>ยังไม่เคยวินิจฉัย</b>: ถามหนังตาตก เห็นภาพซ้อน เคี้ยวเมื่อย อาการแย่ช่วงเย็น",
"ตรวจ: <b>anti-AChR (หรือ anti-MuSK) · neostigmine test · repetitive nerve stimulation</b>",
"รักษา: <b>ช่วยหายใจ ให้นมทางสาย neostigmine ก่อนมื้อนม</b>; รุนแรงให้ IVIG/exchange",
"Congenital myasthenic syndrome: <b>ยีนผิดปกติ antibody ลบ แม่ปกติ ไม่หายเอง</b>",
"เลี่ยง <b>magnesium และ aminoglycoside</b> เพราะทำให้อ่อนแรงมากขึ้นทั้งแม่และลูก",
"Floppy infant: <b>ตื่นตัวดี + อ่อนแรงจริง = ปลายประสาท/กล้ามเนื้อ · ซึม + reflex ไว = สมอง</b>"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — ประวัติแม่<b>ล้าแม้ลืมตา</b>คือ ptosis/fatigability ของ MG โจทย์อังกฤษต้นฉบับครบ อีกโรคที่ผ่านแม่คือ congenital myotonic dystrophy แต่จะซึมและไม่มีช้อยนี้",
variants=["ทารก 3 เดือนอ่อนแรง reflex หาย ลิ้นพลิ้ว → <b>SMN1 deletion และเริ่ม disease-modifying therapy เร็ว</b>",
"ทารกตัวอ่อน ใบหน้าไม่ขยับ แม่กำมือแล้วคลายช้า → <b>congenital myotonic dystrophy (DMPK)</b>",
"แม่ MG ครรภ์เป็นพิษรุนแรง ควรเลี่ยงยาใด → <b>magnesium sulfate</b>",
"ทารก 4 เดือนท้องผูก หนังตาตก อ่อนแรงจากบนลงล่าง → <b>infant botulism</b>"],
mnemonic="<b>\"แม่ตาตก ลูกตัวอ่อน = AChR antibody ข้ามรก\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Myasthenia gravis; Hypotonic infant); MGFA International Consensus Guidance (2020 update)")

P[K(44)]=dict(
interp="เด็กชาย 8 ปี<b>หน้าซ้ายกระตุก น้ำลายไหล พูดไม่ได้หลังเพิ่งหลับ 2 ครั้ง รู้ตัว พัฒนาการปกติ EEG centrotemporal spikes</b> = <b>self-limited epilepsy with centrotemporal spikes (Rolandic)</b> — ถามการดูแล",
why="Rolandic epilepsy เป็น focal epilepsy ที่พบบ่อยสุดในเด็ก อายุ <b>4–10 ปี</b> มีปัจจัยพันธุกรรม ชักสั้นที่หน้าและคอหอยช่วงหลับ เพราะ spikes อยู่ที่ <b>lower rolandic area และเพิ่มขึ้นตอนหลับ</b> ลักษณะครบแบบนี้<b>ไม่ต้องทำ MRI</b> พยากรณ์ดีมาก <b>หายเองก่อนอายุราว 13–16 ปี</b> เมื่อชักไม่บ่อย สั้น และกลางคืนจึงไม่ต้องใช้ยา สอนวิธีปฐมพยาบาลแทน ใช้ยาเมื่อชักบ่อย ชักกลางวัน หรือครอบครัวต้องการ · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"Reassure\"</b> คู่กับโจทย์ \"Rolandic ถามทำไร\"",
wrong=dict(
B="Valproate เป็น broad-spectrum สำหรับ <b>generalized epilepsy</b> และผลข้างเคียงมากเกินสำหรับโรคที่หายเอง — จะถูกถ้าเป็นเด็กชาย 15 ปี <b>แขนกระตุกตอนเช้า</b> EEG polyspike-wave 4–6 Hz",
C="Phenytoin มีผลข้างเคียงและระดับยาแกว่ง และยากลุ่ม sodium channel บางตัว<b>อาจทำให้ spikes ขณะหลับแย่ลง</b> — จะถูกถ้าเป็นเด็ก <b>ชักต่อเนื่อง 15 นาที</b>ที่ไม่หยุดหลัง benzodiazepine",
D="MRI ไม่จำเป็นเมื่อ<b>อาการและ EEG ตรงแบบ ตรวจระบบประสาทปกติ</b> — จะถูกถ้าเป็นเด็ก 8 ปี focal seizure <b>มีแขนขาอ่อนแรงค้าง</b> หรือ EEG มีคลื่นช้าเฉพาะที่",
E="Ketogenic diet ใช้ใน <b>drug-resistant epilepsy หรือ GLUT1 deficiency</b> — จะถูกถ้าเป็นเด็ก 3 ปี ชักดื้อยา 3 ชนิด <b>CSF glucose ต่ำแต่ในเลือดปกติ</b>"),
trap="เห็นชักสองครั้งกับ EEG ผิดปกติแล้วรู้สึกว่า<b>ต้องเริ่มยาเสมอ</b> — การรักษา epilepsy ขึ้นกับ <b>syndrome</b>: <b>Rolandic ที่ชักน้อยและตอนหลับ = ไม่ต้องใช้ยา</b> ส่วน MRI ไม่ช่วยเปลี่ยนการดูแล",
summary=["SeLECTS: <b>อายุ 4–10 ปี หน้าครึ่งซีกกระตุก น้ำลายไหล พูดไม่ออก รู้ตัว</b> เกิดช่วงหลับหรือใกล้ตื่น",
"EEG: <b>centrotemporal spikes เพิ่มตอนหลับ</b> พื้นหลังปกติ จึงควรทำ sleep-deprived EEG",
"พยากรณ์: <b>หายเองเกือบทั้งหมดก่อนวัยรุ่นตอนปลาย</b> สติปัญญาปกติ แต่อาจมีปัญหาเรียนเล็กน้อย",
"เริ่มยาเมื่อ <b>ชักบ่อย ชักกลางวัน กลายเป็น GTC หรือกระทบชีวิต</b>: levetiracetam, oxcarbazepine",
"ระวังกลายเป็น <b>DEE-SWAS (เดิม ESES)</b>: ภาษาหรือการเรียนถดถอย → ทำ sleep EEG ซ้ำ",
"แยก <b>childhood absence</b>: เหม่อ 5–10 วินาที 3-Hz spike-wave → ethosuximide",
"ปฐมพยาบาล: <b>ตะแคง ไม่งัดปาก จับเวลา เกิน 5 นาทีเรียก 1669</b> และว่ายน้ำต้องมีผู้ดูแล"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และจดช้อยเดียว แต่<b>ชัก 2 ครั้ง สั้น ตอนหลับ</b>เข้าเกณฑ์ไม่ต้องใช้ยา ควรตัดสินใจร่วมกับครอบครัว",
variants=["เด็ก 7 ปี Rolandic ชักสัปดาห์ละครั้งและเริ่มชักกลางวัน → <b>levetiracetam หรือ oxcarbazepine</b>",
"เด็ก 6 ปีเหม่อวันละ 20 ครั้ง hyperventilation แล้วเกิดอาการ → <b>ethosuximide</b>",
"เด็ก Rolandic พูดน้อยลง ผลการเรียนตกเร็ว → <b>EEG ขณะหลับหา DEE-SWAS</b>",
"เด็ก 5 ปีชักตอนกลางคืน อาเจียน ตาเหลือบ นาน 20 นาที → <b>Panayiotopoulos syndrome</b>"],
mnemonic="<b>\"Rolandic: Roll ตอนหลับ หน้ากระตุก โตแล้วหาย\"</b>",
guide="ILAE Classification of Epilepsy Syndromes with Onset in Childhood (2022); Nelson Textbook of Pediatrics 22nd ed. (Self-limited focal epilepsies)")

P[K(45)]=dict(
interp="เด็กชาย 6 ปี <b>palpable purpura ที่ก้นและขา ปวดท้องบิด ข้อเท้าบวม แต่เกล็ดเลือดและ coagulation ปกติ</b> = <b>IgA vasculitis (HSP)</b> — ถามกลไกของโรค",
why="หลังติดเชื้อทางเดินหายใจ (โดยเฉพาะ GAS) ร่างกายสร้าง <b>galactose-deficient IgA1</b> จับกันเป็น immune complex ไปเกาะ<b>หลอดเลือดเล็กที่ผิวหนัง ลำไส้ ข้อ และ mesangium ของไต</b> กระตุ้น complement และ neutrophil ได้ <b>leukocytoclastic vasculitis ที่ย้อม IF พบ IgA เด่น</b> ผื่นจึง<b>นูนคลำได้</b> และอยู่ที่ส่วนต่ำเพราะแรงโน้มถ่วง ต่างจากจ้ำแบนของเกล็ดเลือดต่ำ · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"IgA deposit\"</b> คู่กับโจทย์ \"Purpura + ปวดท้อง\"",
wrong=dict(
B="IgG ต่อเกล็ดเลือดคือ <b>ITP</b> จ้ำจะแบน ไม่ปวดท้องหรือข้อ และ<b>เกล็ดเลือดต่ำ</b> — จะถูกถ้าเป็นเด็ก 4 ปีสบายดี petechiae ทั่วตัว <b>เกล็ดเลือด 9,000</b>",
C="Immune complex ที่กิน complement พบใน <b>SLE, PSGN, cryoglobulinemia</b> แต่ IgA vasculitis มัก <b>C3 ปกติ</b> — จะถูกถ้าเป็นเด็กหญิง 13 ปี <b>malar rash ข้ออักเสบ C3/C4 ต่ำ</b> ANA บวก",
D="ANCA vasculitis (GPA, MPA) <b>แทบไม่มี immune complex</b> และเด่นที่ปอดกับไต — จะถูกถ้าเป็นวัยรุ่น 16 ปี <b>ไซนัสอักเสบเรื้อรัง ไอเป็นเลือด</b> creatinine ขึ้นเร็ว c-ANCA บวก",
E="ขาด vitamin C ทำให้หลอดเลือดเปราะ เลือดออก<b>รอบรูขุมขนและเหงือก</b> — จะถูกถ้าเป็นเด็ก 5 ปี autism กินแต่ข้าวขาว <b>ผมม้วนเป็นเกลียว เหงือกบวม ไม่ยอมเดิน</b>"),
trap="เห็น purpura แล้วคิดถึง ITP จึงเลือก antibody ต่อเกล็ดเลือด — ให้ <b>คลำผื่นและดูเกล็ดเลือด</b>: <b>นูน + เกล็ดเลือดปกติ = vasculitis</b> · แบน + เกล็ดเลือดต่ำ = ITP",
summary=["เกณฑ์ EULAR/PRINTO/PRES: <b>palpable purpura + ≥1: ปวดท้อง, ข้อ, ไต, ชิ้นเนื้อพบ IgA</b>",
"อายุ <b>3–15 ปี</b> มักตาม URI 1–3 สัปดาห์ หายเองใน 4–6 สัปดาห์ กลับเป็นซ้ำราวหนึ่งในสาม",
"ลำไส้: ปวดบิด ถ่ายเป็นเลือด <b>intussusception แบบ ileoileal</b> → ultrasound",
"ไต: hematuria/proteinuria ใน 20–50% เป็นตัว<b>กำหนดพยากรณ์ระยะยาว</b>",
"ติดตาม <b>urinalysis และความดัน อย่างน้อย 6 เดือน</b> แม้ครั้งแรกปกติ",
"รักษาตามอาการ: <b>NSAID/paracetamol</b> (เลี่ยง NSAID ถ้าไตหรือ GI เลือดออก)",
"Prednisolone 1–2 mg/kg เมื่อ<b>ปวดท้องรุนแรงหรือ orchitis</b>; ไม่ป้องกันไตอักเสบ"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และจดช้อยเดียว แต่ triad ครบและ<b>เกล็ดเลือดปกติ</b> ปัจจุบันใช้ชื่อ IgA vasculitis แทน Henoch-Schönlein purpura",
variants=["เด็ก IgA vasculitis ปวดท้องมาก ถ่ายเป็นเลือด คลำก้อนได้ → <b>ultrasound หา intussusception</b>",
"เด็ก IgA vasculitis urinalysis ครั้งแรกปกติ → <b>ตรวจปัสสาวะและความดันต่อเนื่อง 6 เดือน</b>",
"เด็ก 10 ปีปัสสาวะสีโคล่า 1 วันหลังเจ็บคอ C3 ปกติ ไม่มีผื่น → <b>IgA nephropathy</b>",
"เด็ก IgA vasculitis protein ในปัสสาวะระดับ nephrotic → <b>renal biopsy</b>"],
mnemonic="<b>\"PAAR\"</b> = Purpura, Abdominal pain, Arthritis, Renal → IgA",
guide="SHARE Recommendations for IgA Vasculitis (2019); KDIGO Glomerular Diseases/IgAN-IgAV Guideline (2025); Nelson Textbook of Pediatrics 22nd ed.")

P[K(46)]=dict(
interp="เด็ก 7 ปี <b>gross hematuria ความดัน 140/100 หนังตาบวม เสียงปอดล่างขวาลด Cr 2.5</b> = <b>acute glomerulonephritis ที่มี volume overload</b> — ถามการรักษาแรก",
why="ใน acute GN (มักเป็น <b>PSGN</b>) GFR ลดจึง<b>คั่งเกลือและน้ำ</b> ทำให้บวม ความดันสูง และน้ำในเยื่อหุ้มปอด ปริมาตรในหลอดเลือด<b>เกิน ไม่ใช่ขาด</b> จึงต้องเอาน้ำออกด้วย <b>furosemide IV 1 mg/kg (เพิ่มได้ถึง 2–4 mg/kg ใน AKI)</b> พร้อมจำกัดเกลือกับน้ำ และเพิ่ม nifedipine/nicardipine ถ้าความดันยังสูง การให้ <b>albumin จะดึงน้ำเข้าหลอดเลือดเพิ่ม</b> เสี่ยงน้ำท่วมปอด · คีย์ในไฟล์ตอบ <b>D (Albumin + furosemide IV)</b> แต่คำตอบเว็บเป็น C เพราะโจทย์ไม่มีข้อมูลว่า albumin ต่ำ",
wrong=dict(
A="Methylprednisolone pulse ใช้เมื่อสงสัย <b>RPGN/crescentic GN</b> หรือ lupus nephritis หลังคุมน้ำแล้ว — จะถูกถ้าเป็นเด็กหญิง 12 ปี SLE <b>creatinine ขึ้นเท่าตัวใน 1 สัปดาห์</b> ชิ้นเนื้อมี crescent",
B="Albumin เดี่ยวเพิ่ม oncotic pressure ทำให้<b>ปริมาตรในหลอดเลือดเพิ่ม ความดันยิ่งสูง</b> — จะถูกถ้าเป็นเด็ก nephrotic syndrome albumin 1.2 <b>มือเท้าเย็น Hct สูง ความดันต่ำ</b>",
D="Albumin + furosemide เป็นสูตรของ <b>nephrotic edema รุนแรงที่ albumin ต่ำมาก</b> ไม่ใช่ GN ที่น้ำเกิน — จะถูกถ้าเป็นเด็ก nephrotic <b>albumin 1.3 บวมทั้งตัว หอบจาก effusion</b> ดื้อยาขับปัสสาวะ",
E="NaHCO3 มี <b>Na มาก</b> ทำให้น้ำเกินและความดันแย่ลง — จะถูกถ้าเป็นเด็ก AKI <b>pH 7.05 K 7 แต่ไม่บวม</b> ระหว่างเตรียม dialysis"),
trap="เห็นบวมแล้วใช้สูตร <b>albumin + furosemide</b> ของ nephrotic — ให้ถามว่า<b>น้ำอยู่ที่ไหน</b>: <b>ความดันสูง + hematuria = น้ำเกินในหลอดเลือด ห้าม albumin</b> · ความดันต่ำ + albumin ต่ำ = nephrotic",
summary=["Nephritic: <b>hematuria (RBC cast) ความดันสูง บวม ปัสสาวะน้อย Cr สูง</b>",
"PSGN: <b>หลังคอ 1–2 สัปดาห์ หลังผิวหนัง 3–6 สัปดาห์</b>; C3 ต่ำ C4 ปกติ; ASO หรือ anti-DNase B",
"รักษา: <b>จำกัดเกลือ/น้ำ + furosemide + CCB</b>; ให้ penicillin กำจัดเชื้อ แต่ไม่เปลี่ยนการดำเนินโรค",
"เลี่ยง <b>ACEI ช่วง AKI</b> เพราะ K สูงและ GFR ลด",
"Hypertensive emergency (ชัก ซึม): <b>nicardipine/labetalol IV</b> ลดไม่เกิน 25% ใน 8 ชั่วโมงแรก",
"C3 ต้องกลับปกติใน <b>6–8 สัปดาห์</b> ไม่กลับ → biopsy หา C3G/lupus",
"Dialysis เมื่อ <b>น้ำเกินดื้อยา K สูง หรือ uremia</b>; hematuria กล้องอยู่ได้ถึง 1–2 ปี"],
opinion="ไม่เห็นด้วยกับคีย์ D — เลือก C <b>ความมั่นใจสูง</b> เพราะความดัน 140/100 + gross hematuria คือน้ำเกิน การให้ albumin อันตราย คีย์จะถูกก็ต่อเมื่อข้อสอบจริงบอกว่า <b>albumin ต่ำมาก</b> ซึ่งต้นฉบับไม่ได้จด",
variants=["เด็ก PSGN ความดัน 170/110 ชัก → <b>nicardipine IV</b> (PRES)",
"เด็ก GN C3 ยังต่ำที่ 12 สัปดาห์ → <b>renal biopsy</b> หา C3 glomerulopathy",
"เด็ก nephrotic albumin 1.1 ความดัน 75/40 ปวดท้อง → <b>albumin 5% หรือ isotonic fluid แก้ hypovolemia</b>",
"เด็ก GN น้ำท่วมปอด furosemide แล้วไม่มีปัสสาวะ → <b>dialysis เอาน้ำออก</b>"],
mnemonic="<b>\"Nephritic = น้ำล้น → Lasix เดี่ยว · Nephrotic = น้ำรั่ว → Albumin ได้\"</b>",
guide="KDIGO Clinical Practice Guideline for Glomerular Diseases (2021); Nelson Textbook of Pediatrics 22nd ed. (Acute poststreptococcal glomerulonephritis)")

P[K(47)]=dict(
interp="เด็ก 4 ปี <b>nephrotic syndrome บวมปานกลาง ความดันปกติ มืออุ่น CRT ปกติ</b> เริ่ม prednisolone แล้ว — ถามการลดบวมที่ปลอดภัยเมื่อ<b>ปริมาตรในหลอดเลือดไม่ขาด</b>",
why="Nephrotic บวมจาก <b>albumin ต่ำร่วมกับไตดูดกลับ Na เพิ่มเอง (ENaC)</b> การลดบวมหลักคือ<b>รักษาโรคด้วย steroid</b> ซึ่งปัสสาวะจะออกเองใน 1–2 สัปดาห์ ระหว่างนั้น<b>จำกัดเกลือ</b>และให้ <b>furosemide กิน 1–2 mg/kg/วัน</b>ได้เมื่อไม่มีสัญญาณ hypovolemia (มือเย็น ชีพจรเร็ว ปวดท้อง Hct สูง) เพราะถ้าให้ขณะขาดน้ำจะเกิด AKI และลิ่มเลือด · ไฟล์ไม่มีคีย์ ช้อยที่จดไว้คือ <b>\"Furosemide\"</b> พร้อมหมายเหตุว่า <b>\"ไม่ให้ช้อย albumin มา\"</b>",
wrong=dict(
B="Mannitol ดึงน้ำเข้าหลอดเลือดใช้กับ<b>ความดันในกะโหลกสูง</b> ใน nephrotic เสี่ยงน้ำท่วมปอด — จะถูกถ้าเป็นเด็ก 6 ปี TBI <b>pupil ไม่เท่ากัน Cushing triad</b>",
C="NSS bolus ใช้เมื่อ<b>ปริมาตรพร่อง</b> แต่เด็กมืออุ่น ความดันปกติ Na จะยิ่งทำให้บวม — จะถูกถ้าเป็นเด็ก nephrotic <b>ปวดท้อง มือเท้าเย็น CRT 4 วินาที</b> Hct 50%",
D="Acetazolamide ขับปัสสาวะอ่อนและทำให้<b>เลือดเป็นกรด</b> ไม่ใช้รักษาบวม — จะถูกถ้าเป็นวัยรุ่นหญิงอ้วน <b>ปวดหัว papilledema</b> ภาพสมองปกติ (IIH)",
E="จำกัดน้ำเข้มอย่างเดียว<b>เสี่ยง hypovolemia และ AKI</b> และไม่แก้การคั่ง Na — จะถูกถ้าเป็นเด็กบวมที่มี <b>Na 122 จากน้ำเกิน</b> หรือไตวายไม่มีปัสสาวะ"),
trap="หาช้อย <b>albumin</b> แล้วไม่เจอจึงไปเลือก mannitol เพราะเป็นตัวดึงน้ำเหมือนกัน — ให้ประเมิน <b>volume ก่อน</b>: <b>มืออุ่น ความดันปกติ = ยาขับปัสสาวะได้</b> · มือเย็น = ต้องเติมก่อน",
summary=["Nephrotic: <b>UPCR ≥2 mg/mg · albumin ≤3 g/dL · บวม</b> ± cholesterol สูง (IPNA)",
"Steroid: <b>prednisolone 60 mg/m²/วัน (2 mg/kg, max 60) 4–6 สัปดาห์</b> แล้ว 40 mg/m² วันเว้นวันเท่ากัน",
"บวมเล็กน้อย: <b>จำกัดเกลือพอ</b>; ปานกลาง: + furosemide; รุนแรง: <b>albumin 20% + furosemide</b>",
"Hypovolemia: <b>ปวดท้อง มือเย็น CRT ยาว Hct สูง urine Na &lt;20</b> → งดยาขับปัสสาวะ",
"ติดเชื้อ: <b>spontaneous bacterial peritonitis (S. pneumoniae, E. coli)</b> → ceftriaxone",
"ลิ่มเลือด: <b>renal vein thrombosis = hematuria + ปวดเอว + เกล็ดเลือดลด</b> จากเสีย AT III",
"วัคซีน: <b>PCV/PPSV23, influenza</b>; งดเชื้อเป็นขณะได้ steroid ขนาดสูง"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลางถึงสูง</b> — ไฟล์ไม่มีคีย์ แต่ผู้จดเน้นว่าไม่มีช้อย albumin เมื่อเด็กไม่ขาดปริมาตร <b>furosemide + จำกัดเกลือ</b>เหมาะที่สุด ถ้าบวมน้อยจริงใช้แค่จำกัดเกลือก็พอ",
variants=["เด็ก nephrotic albumin 1.0 บวมมาก หอบ ดื้อ furosemide → <b>albumin 20% ตามด้วย furosemide</b>",
"เด็ก nephrotic ไข้ ปวดท้องกดเจ็บทั่ว → <b>เจาะ ascites และให้ ceftriaxone (SBP)</b>",
"เด็ก nephrotic ได้ steroid 6 สัปดาห์ protein ยัง 4+ → <b>steroid-resistant ทำ biopsy และตรวจยีน</b>",
"เด็ก nephrotic หายแล้ว protein 3+ 3 วันติดกัน → <b>relapse เริ่ม prednisolone ใหม่</b>"],
mnemonic="<b>\"อุ่น = ขับได้ · เย็น = เติมก่อน\"</b>",
guide="IPNA Clinical Practice Recommendations for Steroid-Sensitive Nephrotic Syndrome (2022); KDIGO Nephrotic Syndrome in Children Guideline (2025)")

P[K(48)]=dict(
interp="ผู้ป่วยเด็กต้องอยู่<b>ห้องแรงดันลบ (airborne isolation)</b> — ถามโรคที่<b>แพร่ทางอากาศ</b>ด้วยละอองขนาดเล็กที่ลอยได้ไกล",
why="การแยกผู้ป่วยแบ่งตามทางแพร่ <b>airborne</b> คือ droplet nuclei <b>≤5 ไมครอน</b> ลอยในอากาศได้นานและไปไกล ได้แก่ <b>measles, varicella (และ zoster กระจาย), tuberculosis</b> ต้องอยู่ห้องแรงดันลบ แลกเปลี่ยนอากาศ ≥12 ครั้ง/ชั่วโมง ปิดประตู และผู้ดูแลใส่ <b>N95</b> Measles แพร่ได้ตั้งแต่<b>4 วันก่อนถึง 4 วันหลังผื่นขึ้น</b> และเชื้อค้างในห้องได้ถึง 2 ชั่วโมง ติดผู้ไม่มีภูมิราว 90% · ไฟล์ไม่มีคีย์ ช้อยเดียวที่จดไว้คือ <b>\"Measles\"</b> คู่กับโจทย์ \"Negative pressure ac\"",
wrong=dict(
B="Mumps แพร่ทาง <b>droplet</b> ใช้ห้องเดี่ยวกับ surgical mask 5 วันหลังต่อมโต — จะถูกถ้าเป็นคำถามว่าใครต้องใช้ droplet: เด็ก 7 ปี <b>ต่อม parotid บวมสองข้าง</b> ไม่มีผื่น",
C="Pertussis แพร่ทาง <b>droplet</b> จนครบ 5 วันของ macrolide ไม่ต้องใช้แรงดันลบ — จะถูกถ้าเป็นทารก 2 เดือน<b>ไอเป็นชุดจนเขียว</b> ที่กำลังหาห้องเดี่ยวแบบ droplet",
D="Influenza ใช้ <b>droplet</b> เป็นหลัก และใช้ N95 เฉพาะตอนทำ aerosol-generating procedure — จะถูกถ้าเป็นเด็กไข้หวัดใหญ่<b>กำลังใส่ท่อช่วยหายใจ</b>ในห้องที่ควบคุมอากาศ",
E="Rubella แพร่ทาง <b>droplet</b> 7 วันหลังผื่นขึ้น อาการเบา — จะถูกถ้าเป็นเด็ก 5 ปี <b>ผื่นชมพู ต่อมหลังหูโต</b> ที่ต้องแยกจากหญิงตั้งครรภ์ด้วย droplet precautions"),
trap="เห็นโรคทางเดินหายใจแล้วคิดว่าต้องแรงดันลบทุกโรค — ให้จำรายชื่อสั้น ๆ: <b>measles, varicella, TB</b> ที่เหลือที่ไอจามคือ <b>droplet</b> และ measles มักสับสนกับ rubella ที่ชื่อคล้ายกัน",
summary=["Airborne: <b>Measles, TB, Varicella/disseminated zoster</b> → แรงดันลบ + N95",
"Droplet: <b>influenza, pertussis, mumps, rubella, meningococcus, Mycoplasma, GAS</b> → surgical mask",
"Contact: <b>RSV, rotavirus, C. difficile, scabies, MRSA, enterovirus</b> → กาวน์ + ถุงมือ",
"Varicella ต้อง <b>airborne + contact</b> จนตุ่มตกสะเก็ดทั้งหมด",
"สัมผัส measles: <b>MMR ภายใน 72 ชั่วโมง หรือ immunoglobulin ภายใน 6 วัน</b>",
"Measles ในเด็กให้ <b>vitamin A 2 วัน</b> (≥12 เดือน 200,000 IU/วัน) ลดตาบอดและตาย",
"C. difficile และ norovirus <b>แอลกอฮอล์เจลไม่พอ ต้องล้างด้วยสบู่กับน้ำ</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และมีช้อยเดียว แต่ในห้าช้อยมี measles โรคเดียวที่เป็น airborne ถ้าข้อสอบมี <b>varicella หรือ TB</b> ร่วมด้วยต้องอ่านรายละเอียดผื่นและอาการ",
variants=["เด็ก 6 ปีตุ่มน้ำหลายระยะทั่วตัว ต้องนอนโรงพยาบาล → <b>airborne + contact</b>",
"ทารก RSV bronchiolitis แยกแบบใด → <b>contact</b> ± droplet",
"เด็กเยื่อหุ้มสมองอักเสบ N. meningitidis → <b>droplet จนครบ 24 ชั่วโมงหลังได้ยา</b>",
"ทารก 7 เดือนสัมผัส measles เมื่อวาน ยังไม่มีภูมิ → <b>MMR ภายใน 72 ชั่วโมง (นับเป็นเข็มเสริม)</b>"],
mnemonic="<b>\"MTV on Air\"</b> = Measles, TB, Varicella",
guide="CDC/HICPAC Guideline for Isolation Precautions (2007, updated); AAP Red Book 2024–2027 (Infection control; Measles)")
ap=mkap(P,K)
ap(45,'summary',0,' ผิดปกติ');ap(45,'summary',2,' เมื่อปวดมากหรือคลำได้ก้อน');ap(45,'summary',3,'ของเด็ก');ap(45,'summary',4,' เพราะไตมักตามมาทีหลัง')
ap(46,'summary',0,' ต่างจาก nephrotic ที่โปรตีนรั่วเด่น');ap(46,'variants',1,' หรือ lupus nephritis')
ap(48,'interp',0,'และอยู่ในห้องได้นาน');ap(48,'summary',0,' และห้องต้องปิดประตูตลอด');ap(48,'summary',3,' ใช้เวลาราว 5–7 วัน');ap(48,'variants',0,' จนตุ่มตกสะเก็ด');ap(48,'variants',1,' ใส่กาวน์และถุงมือ')
save(P,'data_ped','zq78B_08')
