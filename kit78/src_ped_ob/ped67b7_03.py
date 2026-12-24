from _save import save,mkap
K=lambda n:'MDCU67|RoB|'+n
P={}
P[K('x12')]=dict(
interp='ถามสิ่งตรวจพบที่บอกว่า <b>VSD มีรูใหญ่ เลือดลัดไปปอดมาก</b> — ต้องไล่ว่าเลือดที่เกินไหลกลับมาผ่าน<b>ลิ้นใด</b> แล้วเสียงผิดปกติจะเกิดที่ตำแหน่งใดในช่วง systole หรือ diastole',
why='รู VSD ยิ่งใหญ่ เลือดจาก LV ยิ่งลัดไป RV และปอดมาก เลือดนั้น<b>กลับเข้า LA แล้วต้องผ่าน mitral valve</b> ลิ้นขนาดปกติจึงแคบเมื่อเทียบกับปริมาณเลือด เกิดเสียง <b>mid-diastolic rumble ที่ apex</b> เรียก relative MS มักได้ยินเมื่อ <b>Qp:Qs ราว 2:1 ขึ้นไป</b> LA และ LV จึงโตตามปริมาณเลือดที่วนกลับมา ส่วนความดังของ pansystolic murmur บอกขนาดไม่ได้ เพราะรูเล็กมีความดันสองข้างต่างกันมาก เลือดพุ่งแรงเสียงจึงดังกว่า · ตรงคีย์ในไฟล์ที่ไฮไลต์ข้อ A <b>"relative MS"</b> ส่วนช้อย E ในไฟล์เว้นว่าง',
wrong=dict(
B='Suprasternal thrill มาจาก<b>เลือดพุ่งผ่านทางออก LV ที่แคบ</b> ส่วน thrill ของ VSD อยู่ที่ LLPSB — จะถูกถ้าเป็นเด็ก 8 ปีมี ejection click และ <b>systolic ejection murmur ที่ RUPSB ร้าวไปคอ</b> (aortic stenosis)',
C='Wide pulse pressure เกิดเมื่อ<b>เลือดรั่วออกจาก aorta ช่วง diastole</b> แต่ VSD ลัดที่ระดับ ventricle — จะถูกถ้าเป็นทารกคลอดก่อนกำหนด <b>ชีพจรแรงแบบ bounding</b> และ murmur ใต้ไหปลาร้าซ้าย (PDA)',
D='Wide fixed split S2 เกิดเพราะ <b>RV บีบเลือดมากกว่าปกติตลอดวงจรหายใจ</b> — จะถูกถ้าเป็นเด็ก 5 ปีไม่มีอาการ มี <b>ejection murmur เบาที่ LUPSB</b> และ ECG เป็น rSR′ ที่ V1 (secundum ASD)',
E='Machinery murmur เป็นเสียง<b>ต่อเนื่องทั้ง systole และ diastole</b> เพราะความดัน aorta สูงกว่าปอดตลอด — จะถูกถ้าเป็นเด็ก 2 ปีมีเสียงต่อเนื่อง<b>ใต้ไหปลาร้าซ้าย</b>และชีพจรแรง (PDA)'),
trap='คิดว่า <b>murmur ยิ่งดัง รูยิ่งใหญ่</b> หรือเห็นคำว่า MS แล้วตัดทิ้งเพราะลิ้นไม่ได้ตีบ — relative MS คือ<b>เลือดมากเกินลิ้น</b> ลิ้นปกติดี จึงไม่มี opening snap และหายเมื่อปิดรู',
summary=[
'สัญญาณ VSD ใหญ่: <b>rumble ที่ apex, LV heave, ตับโต, หอบ ดูดนมเหนื่อย เหงื่อออก น้ำหนักไม่ขึ้น</b>',
'เวลาเริ่มมีอาการ: ราว <b>4–8 สัปดาห์</b> เพราะ PVR ลดลงหลังเกิด ทารกแรกเกิดที่มีรูใหญ่จึงอาจยังไม่ได้ยิน murmur',
'Flow murmur แยกตาม shunt: <b>VSD, PDA = rumble ที่ apex (mitral) · ASD = rumble ที่ LLSB (tricuspid)</b>',
'VSD เล็ก: <b>murmur ดังและอาจมี thrill แต่เด็กโตดี S2 ปกติ</b> ปิดเองได้บ่อย โดยเฉพาะชนิด muscular',
'CXR ของรูใหญ่: <b>หัวใจโต เส้นเลือดปอดเพิ่ม LA โต</b> · ECG: LVH หรือ BVH ยืนยันขนาดและตำแหน่งด้วย echo',
'รักษา HF: <b>furosemide 1 mg/kg/ครั้ง ± ACEI + นมพลังงานสูง</b> ถ้ายังโตช้าหรือความดันปอดสูงให้ผ่าตัดปิดรู',
'<b>P2 ดังแต่ rumble หาย</b> = PVR สูงขึ้นจน shunt ลด เป็นทางไปสู่ Eisenmenger ต้องรีบส่งต่อ ไม่ใช่อาการดีขึ้น'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — relative MS บอกปริมาณเลือดที่ผ่านปอดได้ตรงกว่าความดังของ murmur และตรงกับ MDCU71 RoA ที่ถามเรื่องเดียวกัน เว็บเติม<b>ช้อย E</b> เท่านั้น ซึ่งไม่กระทบคำตอบ',
mnemonic='<b>"รูใหญ่ → เลือดล้น mitral → rumble ที่ apex · รูเล็ก → เสียงดังลั่น"</b>',
guide="Nelson Textbook of Pediatrics 22nd ed. (Ventricular septal defect); Park's Pediatric Cardiology for Practitioners 7th ed. (2021)",
variants=[
'ทารก 2 เดือน pansystolic murmur ดัง 4/6 มี thrill โตดี ไม่หอบ ไม่มี rumble → <b>VSD เล็ก นัดติดตาม</b>',
'เด็ก ASD ใหญ่มี rumble ที่ LLSB เสียงนี้มาจากเลือดผ่านลิ้นใดมากเกิน → <b>tricuspid valve</b>',
'VSD ใหญ่ไม่ได้รักษา อายุ 12 ปี เขียว นิ้วปุ้ม murmur เบา P2 ดังมาก → <b>Eisenmenger syndrome</b>',
'เด็กมี VSD อยู่เดิม ต่อมามี early diastolic murmur ที่ LSB ชีพจรแรง → <b>aortic regurgitation จากลิ้นห้อย</b>'])
P[K('x13')]=dict(
interp='เด็กหญิงเพิ่งวินิจฉัย SLE มี<b>ไข้ ข้ออักเสบ และ lupus nephritis</b> = โรคกำเริบถึงอวัยวะสำคัญ ต้องกดการอักเสบให้เร็ว — ถาม<b>ยาหลักในช่วงแรก</b>',
why='SLE ทำลายอวัยวะจาก <b>immune complex และ complement</b> ต้องหยุดการอักเสบก่อนไตเสียถาวร corticosteroid ออกฤทธิ์เร็วที่สุด กดทั้ง cytokine และเม็ดเลือดขาว จึงเป็น<b>แกนของการคุมโรคช่วงแรก</b> เมื่อมีไตอักเสบมักเริ่มด้วย <b>pulse methylprednisolone</b> แล้วต่อ prednisolone กิน จากนั้นรีบลดขนาด ทุกรายที่ไม่มีข้อห้ามได้ <b>hydroxychloroquine</b> คู่กัน และไต class III/IV ต้องเพิ่ม mycophenolate หรือ cyclophosphamide เพราะ steroid ตัวเดียวไม่พอในระยะยาว · ตรงคีย์ในไฟล์ที่ไฮไลต์ A <b>"prednisolone"</b> ซึ่งเป็นช้อยเดียวที่ผู้จดเขียนไว้',
wrong=dict(
B='Penicillin กำจัด <b>group A streptococcus</b> ไม่มีผลต่อ autoimmune — จะถูกถ้าเป็นเด็กหญิง 9 ปีไข้ <b>ปวดข้อย้ายที่</b> มี murmur ใหม่ของ mitral regurgitation และ ASO สูง (acute rheumatic fever) ซึ่งต้องกำจัดเชื้อ',
C='Colchicine กด neutrophil และ inflammasome เสริมใน pericarditis ได้ แต่<b>ไม่คุมไตอักเสบของ SLE</b> — จะถูกถ้าเป็นเด็กไข้ซ้ำครั้งละ 1–3 วันพร้อม<b>ปวดท้องและเจ็บหน้าอก</b> (familial Mediterranean fever)',
D='IVIG ใช้เสริมบางราย เช่น เกล็ดเลือดต่ำรุนแรงหรือ<b>ติดเชื้อหนักจนใช้ยากดภูมิไม่ได้</b> — ไม่มีสถานการณ์ใดที่ SLE ต้องได้ IVIG ทุกราย เพราะ<b>หลักฐานจำกัดและเสี่ยงไตวายกับลิ่มเลือด</b>',
E='Methimazole ยับยั้ง thyroid peroxidase ใช้ใน <b>Graves disease</b> และอาจกระตุ้น drug-induced lupus/ANCA ได้ — จะถูกถ้าเป็นเด็กหญิง 13 ปี<b>คอโต ตาโปน ใจสั่น น้ำหนักลด TSH ต่ำมาก</b>'),
trap='เห็นไข้กับข้ออักเสบแล้วคิดถึง <b>rheumatic fever จึงเลือก penicillin</b> หรือคิดว่า hydroxychloroquine ตัวเดียวพอ — เมื่อ<b>ไตอักเสบ</b>ต้องมี steroid และก่อนให้ยาต้องแยก<b>ไข้จากติดเชื้อ</b>ก่อน',
summary=[
'เลือกตามความรุนแรง: <b>ผิวหนังกับข้อ = HCQ ± NSAID/steroid ต่ำ · ไต สมอง เลือดรุนแรง = steroid สูง + ยากดภูมิ</b>',
'ขนาด: <b>methylprednisolone 30 mg/kg (สูงสุด 1 g) วันละครั้ง 3 วัน</b> แล้ว prednisolone สูงสุดราว 1–2 mg/kg/วัน',
'เป้าหมายคือลด prednisolone ให้ <b>≤5 mg/วัน</b> เมื่อโรคสงบ เพื่อลดผลต่อการโต กระดูก ตา น้ำตาล และการติดเชื้อ',
'Hydroxychloroquine <b>≤5 mg/kg/วัน</b>: ลดการกำเริบและป้องกันไต ต้องตรวจจอตาตั้งแต่เริ่มและติดตามเป็นระยะ',
'ก่อนกดภูมิ: <b>คัดกรอง TB, HBV และให้ยาพยาธิเมื่อเสี่ยง Strongyloides</b> พร้อมทบทวนวัคซีน งดวัคซีนเชื้อเป็น',
'ไข้ใน SLE: <b>CRP สูงมาก หนาวสั่น WBC สูง ชี้ติดเชื้อ</b> · WBC ต่ำและ C3/C4 ต่ำ ชี้โรคกำเริบ เพาะเชื้อทุกราย',
'ดูแลร่วม: <b>กันแดด คุมความดัน ACEI เมื่อโปรตีนรั่ว วิตามินดีและแคลเซียม</b> และย้ำห้ามหยุด steroid เอง'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — steroid เป็นแกนของช่วงแรกตาม KDIGO 2024 แต่ปัจจุบัน<b>ไม่ใช้เดี่ยว</b> ต้องคู่ hydroxychloroquine และยากดภูมิเมื่อไตเป็น class III/IV ต้นฉบับมีช้อยเดียว เว็บเติมอาการและช้อย B–E',
mnemonic='<b>"SLE: Steroid ดับไฟ · HCQ กันไฟ · MMF/CYC กันไหม้ไต"</b>',
guide='KDIGO 2024 Clinical Practice Guideline for the Management of Lupus Nephritis; EULAR Recommendations for the Management of SLE (2023 update)',
variants=[
'SLE เด็กมีแค่ผื่นแก้มและปวดข้อเล็กน้อย UA ปกติ เลือดปกติ ยาหลักคืออะไร → <b>hydroxychloroquine</b>',
'ผลชิ้นเนื้อไตเป็น class IV ได้ steroid แล้ว ต้องเพิ่มยากลุ่มใดเพื่อรักษาไต → <b>mycophenolate หรือ CYC</b>',
'เด็ก SLE กินยาครบแต่หยุด prednisolone เอง 3 วัน ซึม อาเจียน BP ต่ำ → <b>adrenal crisis ให้ hydrocortisone</b>',
'เด็ก SLE ได้ steroid สูงนาน ปวดสะโพกข้างเดียว เดินกะเผลก ไม่มีไข้ → <b>avascular necrosis ส่ง MRI</b>'])
P[K('x14')]=dict(
interp='เด็ก<b>ปัสสาวะเป็นเลือดเห็นด้วยตาภายใน 2 วันหลังเจ็บคอ</b> เคยเป็นแบบเดียวกันมาก่อน การได้ยินและ C3 ปกติ — ใช้<b>ระยะห่างจากการติดเชื้อกับระดับ C3</b> แยกโรคของ glomerulus',
why='เมื่อเยื่อบุทางเดินหายใจติดเชื้อ ร่างกายสร้าง <b>galactose-deficient IgA1</b> เพิ่ม แล้วจับเป็น immune complex ไปเกาะที่ mesangium ผู้ที่มีแนวโน้มอยู่แล้วจึงปัสสาวะเป็นเลือด<b>ภายใน 1–3 วัน</b> เรียก synpharyngitic hematuria และ<b>เป็นซ้ำทุกครั้งที่ติดเชื้อ</b> C3 ปกติ ต่างจาก PSGN ที่ต้องรอสร้างแอนติบอดีราว 1–2 สัปดาห์หลังคออักเสบและ C3 ต่ำ การวินิจฉัยแน่นอนใช้ชิ้นเนื้อไต แต่ไม่ต้องทำทุกราย ให้ดูโปรตีนรั่ว ความดัน และการทำงานของไตก่อน · ตรงคีย์ในไฟล์ที่ไฮไลต์ A <b>"IgA nephropathy"</b>',
wrong=dict(
B='Alport เกิดจาก <b>type IV collagen ผิดปกติ</b> ปัสสาวะเป็นเลือดหลังหวัดได้เหมือนกัน — จะถูกถ้าเป็นเด็กชาย 10 ปีมี microscopic hematuria ตลอด <b>หูตึงเสียงสูง</b> และลุงฝั่งแม่ไตวายตั้งแต่อายุ 25 ปี',
C='PSGN เกิด<b>หลังคออักเสบ 1–2 สัปดาห์</b> C3 ต่ำ และแทบไม่เป็นซ้ำ — จะถูกถ้าเป็นเด็ก 7 ปี<b>หายเจ็บคอแล้ว 10 วัน</b> จึงบวม ปัสสาวะสีโคล่า ความดัน 140/95 และ C3 ต่ำ',
D='Lupus nephritis มักมี<b>อาการหลายระบบและ C3, C4 ต่ำทั้งคู่</b> — จะถูกถ้าเป็นเด็กหญิง 13 ปี<b>ผื่นแก้ม ข้ออักเสบ แผลในปาก</b> ปัสสาวะมี RBC cast และ anti-dsDNA สูง',
E='Nephrolithiasis ให้เลือดจากทางเดินปัสสาวะ <b>RBC รูปร่างปกติ ไม่มี cast</b> และปวดเอว — จะถูกถ้าเป็นเด็ก 12 ปี<b>ปวดบิดเอวร้าวลงขาหนีบ</b> ปัสสาวะเลือดสด และ US พบนิ่ว'),
trap='เห็น sore throat แล้วตอบ PSGN ทันที — ให้นับวัน: <b>1–3 วัน = IgA · 1–2 สัปดาห์ = PSGN</b> และดูว่า<b>เคยเป็นซ้ำหรือไม่</b> ถ้ามีญาติปัสสาวะเป็นเลือดต้องถามเรื่องการได้ยินเสมอ',
summary=[
'แยกด้วยเวลาและ C3: <b>IgA 1–3 วัน C3 ปกติ เป็นซ้ำ · PSGN 1–2 สัปดาห์ C3 ต่ำ กลับปกติใน 6–8 สัปดาห์</b>',
'เลือดจาก glomerulus: <b>สีโคล่า dysmorphic RBC, RBC cast, โปรตีน</b> · จากทางเดินปัสสาวะ: แดงสด มีลิ่ม RBC ปกติ',
'ชิ้นเนื้อ IgAN: <b>mesangial IgA เด่นใน immunofluorescence</b> ใช้ MEST-C score บอกพยากรณ์ของไต',
'ทำ biopsy เมื่อ <b>โปรตีนรั่วต่อเนื่อง ความดันสูง หรือ creatinine เพิ่ม</b> ส่วน hematuria เดี่ยวให้ติดตามอย่างเดียวได้',
'รักษา: <b>ACEI/ARB เมื่อมีโปรตีนรั่ว คุมความดัน ลดเค็ม</b> และ steroid ในรายเสี่ยงสูงหรือไตอักเสบรุนแรง',
'พยากรณ์: <b>โปรตีนรั่วมาก ความดันสูง และ GFR ลด</b> เป็นสามตัวชี้ว่าไตจะเสื่อม ต้องติดตามต่อจนเป็นผู้ใหญ่',
'<b>IgA vasculitis (HSP)</b> ไตเหมือน IgAN แต่มี palpable purpura ที่ขา ปวดท้อง และปวดข้อร่วมด้วย'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b>ตามโจทย์ในเว็บ — แต่ต้นฉบับเขียนว่า<b>แม่มีประวัติ recurrent hematuria</b> ซึ่งทำให้ Alport หรือ thin basement membrane เป็นไปได้ เว็บจึงเติมว่าเด็กเคยเป็นเอง การได้ยินและ C3 ปกติ',
mnemonic='<b>"IgA = Immediately (วัน) · PSGN = Post (สัปดาห์) + C3 ตก"</b>',
guide='KDIGO 2025 Clinical Practice Guideline for IgA Nephropathy and IgA Vasculitis; Nelson Textbook of Pediatrics 22nd ed. (IgA nephropathy)',
variants=[
'เด็ก 8 ปี microscopic hematuria อย่างเดียว แม่และยายก็เป็นแต่ไตปกติ หูดี → <b>thin basement membrane</b>',
'เด็กเป็น PSGN ติดตามครบ 12 สัปดาห์แล้ว C3 ยังต่ำอยู่ ควรคิดถึงอะไร → <b>C3 glomerulopathy ทำ biopsy</b>',
'เด็กเป็น IgAN มีโปรตีนรั่วต่อเนื่อง 1 g/วัน ความดันค่อนสูง ยาแรกคืออะไร → <b>ACE inhibitor หรือ ARB</b>',
'เด็ก 6 ปีมีจุดนูนแดงที่ขาและก้น ปวดท้อง UA พบ RBC และโปรตีน → <b>IgA vasculitis nephritis</b>'])
P[K('x15')]=dict(
interp='ผลเลือดเด็กเข้าได้กับ <b>acquired platelet dysfunction with eosinophilia (APDE)</b> คือเกล็ดเลือดจำนวนปกติแต่ทำงานเสีย และ eosinophil สูง — ถามการตรวจที่ช่วย<b>หาสาเหตุที่รักษาได้</b>',
why='APDE พบบ่อยในเด็กไทยและเอเชียตะวันออกเฉียงใต้ เด็กมี<b>จ้ำเลือดขึ้นเองโดยไม่ป่วย</b> เกล็ดเลือดจำนวนปกติแต่จับกลุ่มไม่ดี เชื่อว่าภูมิที่ตอบสนองต่อ<b>พยาธิ</b>ทำให้ทั้ง eosinophil สูงและเกล็ดเลือดเสียการทำงาน จึงส่ง <b>stool examination หา ova and parasite</b> เพราะไม่เจ็บ ราคาถูก และผลบวกบอกยาที่ต้องใช้ ถ้าลบครั้งเดียวให้เก็บซ้ำคนละวัน เนื่องจากไข่ออกไม่สม่ำเสมอ ตัวโรคเลือดออกหายเองราว 6 เดือน จึงไม่ต้องเจาะไขกระดูกหรือให้ยากดภูมิ · ตรงคีย์ในไฟล์ที่ไฮไลต์ B <b>"stool parasite"</b>',
wrong=dict(
A='Bone marrow ใช้เมื่อสงสัยว่า<b>การสร้างเม็ดเลือดผิดปกติ</b> แต่ APDE มี Hb และเกล็ดเลือดปกติ — จะถูกถ้าเป็นเด็ก 4 ปีซีด ไข้นาน ตับม้ามโต <b>เกล็ดเลือด 20,000/µL และมี blast</b> ใน smear',
C='IgE จำเพาะต่อ aeroallergen ใช้หา<b>สารก่อภูมิแพ้ทางหายใจ</b> eosinophil สูงได้แต่ไม่ทำให้จ้ำเลือด — จะถูกถ้าเป็นเด็ก 8 ปี<b>คัดจมูก จามทุกเช้า</b>เมื่ออยู่ห้องนอน และทำ skin prick test ไม่ได้',
D='Mixing study แยก<b>ขาด factor กับมี inhibitor</b> เมื่อ aPTT หรือ PT ยาว ซึ่ง APDE ปกติทั้งคู่ — จะถูกถ้าเป็นเด็กชาย 1 ปี<b>เลือดออกในข้อเข่า aPTT 90 วินาที</b> PT และเกล็ดเลือดปกติ',
E='Platelet antibody ไม่แนะนำแม้ใน ITP เพราะความไวต่ำ และ APDE <b>จำนวนเกล็ดเลือดปกติ</b> — จะถูกถ้าเป็นทารกแรกเกิดแข็งแรง <b>เกล็ดเลือด 15,000/µL แม่ปกติ</b> สงสัย NAIT ต้องตรวจ anti-HPA'),
trap='เห็นจ้ำเลือดแล้วคิดถึง <b>leukemia หรือ ITP</b> จึงเลือก BM หรือ platelet antibody — ให้อ่าน CBC ก่อน <b>เกล็ดเลือดปกติ + eosinophil สูง</b> พาไปหาพยาธิ ไม่ใช่หาความผิดปกติของไขกระดูก',
summary=[
'APDE = <b>จ้ำเลือดขึ้นเองเป็น ๆ หาย ๆ + เกล็ดเลือดจำนวนปกติ + eosinophilia</b> ในเด็กที่เคยปกติและไม่มีประวัติครอบครัว',
'Smear เห็น<b>เกล็ดเลือดสีซีด granule น้อย</b>และ eosinophil มาก ส่วน PT และ aPTT ปกติ bleeding time มักยาว',
'พยาธิที่พบได้: <b>hookworm, Ascaris, Trichuris, Strongyloides</b> แต่หลายรายตรวจไม่พบ ผลลบจึงไม่ค้าน APDE',
'ยา: <b>albendazole 400 mg ครั้งเดียว (อายุ ≥2 ปี)</b> สำหรับพยาธิตัวกลมทั่วไป · Strongyloides ใช้ ivermectin',
'พยากรณ์ดี: <b>หายเองราว 6 เดือน</b> เลือดออกรุนแรงพบน้อย ไม่ต้องใช้ steroid และไม่ต้องให้เกล็ดเลือดเป็นประจำ',
'ระหว่างรอหาย: <b>งด aspirin และ NSAID เลี่ยงฉีดเข้ากล้ามและกีฬาปะทะ</b> แจ้งแพทย์และทันตแพทย์ก่อนทำหัตถการ',
'สงสัยโรคอื่นเมื่อ<b>ไม่หายเกิน 6–12 เดือน เลือดออกตั้งแต่เล็ก หรือญาติเป็น</b>: vWD, Glanzmann, storage pool disease'],
opinion='เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — การหาพยาธิเป็นการตรวจเดียวในช้อยที่<b>เปลี่ยนการรักษา</b> และตรงกับ MDCU71 RoC ต้นฉบับไม่ได้จดค่าเลือดไว้ เว็บเติมแค่ช้อย D, E ซึ่งไม่กระทบคำตอบ',
mnemonic='<b>"APDE: เกล็ดเลือดครบแต่ขี้เกียจ + Eo สูง → ดูอึหาพยาธิ"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Disorders of platelet function; Eosinophilia); CDC DPDx: Stool specimens—collection and examination',
variants=[
'เด็ก 6 ปีจ้ำเลือดเป็น ๆ หาย ๆ เกล็ดเลือด 300,000 eosinophil 20% ตรวจยืนยันด้วยอะไร → <b>platelet aggregation</b>',
'เด็กเป็น APDE มีไข้จากหวัด แม่ถามว่าควรใช้ยาลดไข้ตัวใด → <b>paracetamol เลี่ยง ibuprofen และ aspirin</b>',
'เด็ก 5 ปีมี petechiae หลังหวัด 2 สัปดาห์ เกล็ดเลือด 8,000/µL ส่วน Hb และ WBC ปกติ → <b>ITP</b>',
'เด็กหญิงเลือดกำเดาบ่อย แม่ประจำเดือนมามาก เกล็ดเลือดปกติ ควรส่งอะไร → <b>VWF antigen และ activity</b>'])
save(P,'data_ped','zq67B7_03')
