from _save import save,mkap
P={}
K=lambda n:f'MDCU74|RoB|{n}'
P[K(39)]=dict(
interp="ถามกลไกของ <b>red man syndrome จาก vancomycin</b> (ชื่อปัจจุบัน vancomycin infusion reaction) — ต้องแยกให้ได้ว่าเป็น<b>การกระตุ้น mast cell โดยตรงที่ไม่ผ่านภูมิคุ้มกัน</b> หรือเป็นการแพ้แบบ Gell–Coombs ชนิดใด",
why="Vancomycin จับตัวรับ <b>MRGPRX2 บนผิว mast cell</b> แล้วทำให้หลั่ง histamine ทันที ไม่ต้องมี IgE และไม่ต้องเคยได้ยามาก่อน จึง<b>เกิดได้ตั้งแต่ครั้งแรก</b>และแรงขึ้นตาม<b>ความเร็วที่หยด</b> อาการคือแดง ร้อน คันที่หน้า คอ และอกส่วนบน มักเริ่ม 4–30 นาทีหลังเริ่มหยด ส่วนน้อยความดันตก แก้โดยหยุดหยด ให้ antihistamine เมื่อผื่นหายจึงเริ่มใหม่ที่ความเร็วครึ่งเดียว ป้องกันด้วยการหยดนาน <b>≥60 นาที หรือไม่เกิน 10 mg/นาที</b> และไม่ต้องบันทึกว่าแพ้ยา · ไฟล์ไม่มีคีย์ โจทย์เดิมจดว่า <b>\"Mechanism of red man syndrome (vanco)?\"</b> พร้อมช้อย direct mast cell stimulation",
wrong=dict(
A="IgE-mediated ต้อง<b>เคยสัมผัสยาจนสร้าง IgE</b> ก่อน และเกิดซ้ำแม้ได้ยาน้อยหรือหยดช้า ต่างจากปฏิกิริยานี้ที่ขึ้นกับความเร็ว — จะถูกถ้าเป็นเด็ก 6 ปี เคยได้ amoxicillin แล้วครั้งนี้<b>ลมพิษ หอบ ความดันตกใน 10 นาที</b>",
C="T-cell–mediated (type IV) เกิดช้า<b>เป็นวันถึงสัปดาห์</b> ไม่ใช่ระหว่างหยดยา — จะถูกถ้าเป็นเด็ก 8 ปี ได้ carbamazepine มา 2 สัปดาห์ แล้วมี<b>ไข้ ผิวหนังลอก และแผลในปาก</b>จาก Stevens–Johnson syndrome",
D="Immune complex (type III) มี antigen–antibody ไปเกาะหลอดเลือดและข้อ มักเริ่ม <b>1–2 สัปดาห์หลังได้ยา</b> — จะถูกถ้าเป็นเด็กได้เซรุ่มแก้พิษงู 10 วันก่อน แล้วมี<b>ไข้ ผื่นลมพิษ และปวดข้อ</b> จาก serum sickness",
E="Complement ถูกกระตุ้นได้ในปฏิกิริยาจากสารบางชนิด แต่<b>ไม่ใช่ทางหลักของ vancomycin</b> — จะถูกถ้าเป็นเด็กได้เลือดผิดหมู่ แล้ว<b>ไข้ ปวดหลัง ปัสสาวะแดง</b> จาก IgM กระตุ้น complement ทำลายเม็ดเลือดแดง"),
trap="เห็นผื่นแดงคันทันทีหลังได้ยาแล้วตอบ <b>IgE-mediated</b> เพราะปลายทางคือ histamine เหมือนกัน — ให้ถามว่า <b>เกิดครั้งแรกได้ไหม และหยดช้าลงแล้วหายไหม</b> ถ้าใช่ทั้งสองข้อคือกระตุ้น mast cell โดยตรง ไม่ใช่แพ้ยา",
summary=["Vancomycin infusion reaction = <b>non-IgE mast cell activation ผ่าน MRGPRX2</b> เกิดเข็มแรกได้และขึ้นกับอัตราหยด",
"อาการเด่น: <b>แดง คัน ร้อนที่หน้า คอ อกส่วนบน</b>; รุนแรงอาจปวดกล้ามเนื้อ เจ็บอก หรือความดันตก",
"รักษา: <b>หยุดหยด → H1 ± H2 antihistamine</b> → หายแล้วเริ่มใหม่ที่ครึ่งความเร็ว",
"ป้องกัน: หยด <b>≥60 นาที หรือ ≤10 mg/นาที</b>; ให้ antihistamine นำเฉพาะรายที่เคยเป็นหรือต้องหยดเร็ว",
"มี <b>wheeze, stridor, ลมพิษทั่วตัว หรือช็อก</b> → รักษาแบบ anaphylaxis ด้วย epinephrine 0.01 mg/kg IM ก่อน",
"ยาอื่นที่กระตุ้น mast cell ตรง: <b>opioid, fluoroquinolone, muscle relaxant บางตัว, สารทึบรังสี</b>",
"Gell–Coombs: <b>I = IgE ทันที · II = antibody ทำลายเซลล์ · III = immune complex · IV = T cell ช้า</b>"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ แต่กลไก MRGPRX2 มีหลักฐานชัดและตำรายาตรงกัน ข้อควรรู้คือปัจจุบันแนะนำใช้ชื่อ <b>vancomycin infusion reaction</b> แทนชื่อเดิม เว็บเติมช้อย D กับ E ซึ่งไม่กระทบคำตอบ",
variants=["เด็กได้ vancomycin ครั้งแรก หน้าแดงคันที่ 15 นาที ความดันปกติ → <b>หยุดหยดและให้ antihistamine</b>",
"ผื่นหายแล้วยังต้องใช้ vancomycin รักษา MRSA → <b>ให้ต่อโดยหยดช้าลงครึ่งหนึ่ง</b>",
"ได้ morphine IV แล้วคันแดงตามแนวเส้นเลือด ไม่หอบ → <b>direct histamine release ไม่ใช่แพ้จริง</b>",
"หยด vancomycin แล้วหอบ wheeze ความดัน 60/30 → <b>epinephrine IM ทันที</b>"],
mnemonic="<b>\"Red man = Rate ไม่ใช่ IgE\"</b> — หยดเร็วแดง หยดช้าหาย",
guide="Nelson Textbook of Pediatrics 22nd ed. (Adverse reactions to drugs); Drug Allergy: A 2022 Practice Parameter Update (AAAAI/ACAAI)")

P[K(61)]=dict(
interp="เด็ก 2 ปี ไข้ ไอ หอบ <b>chest retraction กินไม่ได้ 3 วัน</b> bronchial breath sound และฝ้าที่ปอดขวาล่าง = <b>community-acquired pneumonia ชนิด lobar ที่รุนแรงพอต้องนอนโรงพยาบาล</b> — ถามยาที่เหมาะที่สุด",
why="เสียง bronchial กับฝ้าเฉพาะกลีบชี้ <b>bacterial pneumonia</b> เชื้อหลักคือ <b>S. pneumoniae</b> รองลงมาคือ H. influenzae อาการอกบุ๋มและกินไม่ได้แปลว่าใช้ยากินไม่ได้ผลแน่นอน ต้องรับไว้และให้ยา <b>ทางหลอดเลือดดำ</b> ตาม PIDS/IDSA ยาแรกคือ ampicillin หรือ penicillin G ในเด็กที่วัคซีนครบ และใช้ <b>ceftriaxone 50–100 mg/kg/วัน</b> เมื่อวัคซีนไม่ครบ ป่วยหนัก หรือพื้นที่มีเชื้อดื้อ penicillin ข้อนี้ไม่มี ampicillin ให้เลือก ceftriaxone จึงเหมาะสุด พร้อม O<sub>2</sub> และสารน้ำ · ไฟล์ไม่มีคีย์ โจทย์เดิมจดว่า <b>\"กินไม่ลง 3 วัน\"</b> ซึ่งเป็นเหตุที่ต้องใช้ยาฉีด",
wrong=dict(
A="Amoxicillin ตรงเชื้อ pneumococcus และเป็นยาแรกของ <b>ผู้ป่วยนอก</b> 80–90 mg/kg/วัน แต่เด็กกินไม่ได้และหอบมาก — จะถูกถ้าเป็นเด็ก 2 ปี <b>หายใจเร็วแต่อกไม่บุ๋ม กินได้ SpO<sub>2</sub> 98%</b> รักษาที่บ้านได้",
B="Azithromycin ครอบคลุม <b>Mycoplasma และ Chlamydophila</b> ซึ่งพบในเด็กโต แต่ pneumococcus ดื้อมาก — จะถูกถ้าเป็นเด็ก 9 ปี ไอแห้งนาน 10 วัน ไข้ต่ำ อาการทั่วไปดี <b>ฝ้า interstitial สองข้าง</b>",
D="Ceftazidime เด่นที่ <b>Pseudomonas และ B. pseudomallei</b> แต่ฤทธิ์ต่อ pneumococcus ด้อยกว่า ceftriaxone — จะถูกถ้าเป็นเด็กธาลัสซีเมียจากอุบลราชธานี ปอดอักเสบร่วมกับ<b>ฝีในตับและม้าม</b> สงสัย melioidosis",
E="Piperacillin-tazobactam กว้างเกินจำเป็นสำหรับเด็กแข็งแรงที่ติดเชื้อจากชุมชน เก็บไว้ใช้กับ <b>เชื้อในโรงพยาบาล</b> — จะถูกถ้าเป็นเด็กใส่ท่อช่วยหายใจวันที่ 7 <b>ไข้ใหม่ เสมหะเขียว ฝ้าใหม่</b>"),
trap="จำได้ว่า <b>amoxicillin คือยาแรกของ CAP</b> แล้วตอบเลย — ให้ตัดสินก่อนว่า<b>รักษานอกหรือใน รพ.</b>: อกบุ๋ม กินไม่ได้ SpO<sub>2</sub> ต่ำ หรือซึม = ยาฉีด แล้วค่อยเปลี่ยนเป็น amoxicillin เมื่อไข้ลงและกินได้",
summary=["เกณฑ์นอน รพ.: <b>อกบุ๋ม SpO<sub>2</sub> &lt;90–92% กินไม่ได้ ซึม อายุน้อยกว่า 3–6 เดือน</b> หรือมีน้ำในเยื่อหุ้มปอด",
"หายใจเร็วตาม WHO: <b>&lt;2 เดือน ≥60 · 2–11 เดือน ≥50 · 1–5 ปี ≥40 ครั้ง/นาที</b>",
"เชื้อตามอายุ: ต่ำกว่า 5 ปี <b>ไวรัสมากสุด แบคทีเรียหลักคือ pneumococcus</b>; ตั้งแต่ 5 ปี เพิ่ม Mycoplasma",
"ผู้ป่วยใน: <b>ampicillin ถ้าวัคซีนครบ · ceftriaxone ถ้าวัคซีนไม่ครบหรือหนัก</b>; สงสัย S. aureus เพิ่ม cloxacillin หรือ vancomycin",
"ไข้ไม่ลงใน <b>48–72 ชั่วโมง</b> → ตรวจซ้ำหา effusion/empyema ด้วย ultrasound เชื้อดื้อ หรือวินิจฉัยผิด",
"Effusion ปานกลางที่หอบ หรือใหญ่ → <b>chest tube เล็ก ≤12 Fr + fibrinolytic</b> (IDSA/PIDS 2026)",
"รายไม่ซับซ้อน ไข้ลงและกินได้ → <b>เปลี่ยนเป็น amoxicillin</b> รวมราว 5–7 วัน; ไม่ต้องถ่ายภาพซ้ำถ้าหายดี"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลางถึงสูง</b> — ไฟล์ไม่มีคีย์ เด็กต้องใช้ยาฉีดและช้อยไม่มี ampicillin ซึ่งเป็น<b>ยาแรกในเด็กที่วัคซีนครบ</b>ตาม PIDS/IDSA 2011 ฉบับ 2026 ปรับเฉพาะเรื่องน้ำในเยื่อหุ้มปอด",
variants=["เด็ก 3 ปี CAP วัคซีนครบ ต้องนอน รพ. แต่ไม่ช็อก ยาแรกคืออะไร → <b>ampicillin IV</b>",
"ปอดอักเสบหลังไข้หวัดใหญ่ มี pneumatocele ทรุดเร็ว → <b>S. aureus เพิ่ม vancomycin หรือ cloxacillin</b>",
"ได้ ceftriaxone 3 วันไข้ยังสูง เคาะทึบ เสียงลด → <b>ultrasound ทรวงอกหา empyema</b>",
"ทารก 6 สัปดาห์ ไอเป็นชุด ไม่มีไข้ ตาแดง → <b>Chlamydia trachomatis ให้ azithromycin</b>"],
mnemonic="<b>\"กินได้ = amoxy · กินไม่ได้ อกบุ๋ม = ฉีด (ampi/ceftri)\"</b>",
guide="PIDS/IDSA Community-Acquired Pneumonia in Infants and Children (2011; ปรับส่วน parapneumonic effusion 2026); Nelson Textbook of Pediatrics 22nd ed. (Community-acquired pneumonia)")

P[K(62)]=dict(
interp="เด็กชาย 2 ปี ไข้ <b>อาเจียนบ่อยและรุนแรง</b> ถ่ายเป็นน้ำ ปากแห้งแต่<b>ตาไม่โหล</b> ก้นแดง = <b>acute viral gastroenteritis ขาดน้ำไม่มาก</b> — ปัญหาที่ขวางการรักษาคืออาเจียนจนกิน ORS ไม่ได้ ถามการจัดการที่เหมาะที่สุด",
why="หัวใจของการรักษาคือ <b>ORS</b> แต่จะสำเร็จได้ต้องหยุดอาเจียนก่อน <b>Ondansetron</b> ปิดกั้นตัวรับ <b>5-HT<sub>3</sub></b> ที่ vagal afferent ในลำไส้และ chemoreceptor trigger zone การให้กิน<b>ครั้งเดียว 0.15 mg/kg</b> (8–15 kg ใช้ 2 mg) ลดอาเจียน ลดการให้น้ำเกลือ และลดการนอน รพ. เริ่ม ORS ทีละน้อยใน 15–30 นาทีหลังได้ยา ข้อเสียคือถ่ายเพิ่มชั่วคราวและ QT ยาว จึงไม่ให้ซ้ำหลายครั้ง ส่วน zinc ให้ร่วมได้แต่ไม่ช่วยให้หยุดอาเจียน · ไฟล์ไม่มีคีย์ โจทย์เดิมเน้นว่า <b>\"frequent and severe vomiting\"</b> จึงชี้ไปที่ยาแก้อาเจียน",
wrong=dict(
B="Metoclopramide ต้าน dopamine D<sub>2</sub> ผ่านเข้าสมองได้ เด็กเล็กเสี่ยง <b>acute dystonia และง่วง</b> หลักฐานในท้องเสียเฉียบพลันอ่อน — จะถูกถ้าเป็นเด็ก 12 ปี <b>อาเจียนจากเคมีบำบัด</b>ที่ใช้ ondansetron แล้วไม่ได้ผล",
C="Domperidone ผ่านเข้าสมองน้อยจึง dystonia น้อยกว่า แต่การศึกษาแบบสุ่ม<b>ไม่ลดอาเจียนต่างจาก placebo</b> และเสี่ยง QT ยาว — จะถูกถ้าเป็นวัยรุ่น 16 ปี <b>gastroparesis จากเบาหวาน</b> อิ่มเร็ว ECG ปกติ",
D="Zinc 10–14 วัน (WHO 2024 ใช้ 5 mg/วัน) ช่วยลดเวลาถ่ายและการเป็นซ้ำ แต่<b>ขณะอาเจียนหนักให้แล้วมักอาเจียนออก</b> — จะถูกถ้าเป็นเด็ก 2 ปี <b>ถ่ายเหลวแต่ไม่อาเจียน กิน ORS ได้ดี</b> และจะกลับบ้าน",
E="ก้นแดงชวนคิดถึงอุจจาระเป็นกรดจาก lactase ลดชั่วคราว แต่<b>ไม่ต้องเปลี่ยนนมทุกราย</b> — จะถูกถ้าเป็นเด็ก 1 ปี <b>ถ่ายเหลวเกิน 7 วัน</b> ท้องอืด ถ่ายพุ่งหลังกินนม stool pH &lt;5.5"),
trap="เห็น<b>ก้นแดง</b>แล้วเลือกนม lactose-free หรือเห็นท้องเสียเด็กแล้วเลือก <b>zinc</b> ตามสูตร — ให้หา<b>อาการที่ขวางการให้ ORS ตอนนี้</b> โจทย์ย้ำว่าอาเจียนบ่อยและรุนแรง จึงแก้อาเจียนก่อน แล้ว zinc ค่อยตามเมื่อกินได้",
summary=["Ondansetron กิน<b>ครั้งเดียว</b>: 8–15 kg = 2 mg · 15–30 kg = 4 mg · >30 kg = 6–8 mg ใช้ตั้งแต่อายุ 6 เดือน",
"หลังได้ยา 15–30 นาทีเริ่ม <b>ORS 5 mL ทุก 1–2 นาที</b>; อาเจียนซ้ำให้พัก 10 นาทีแล้วเริ่มช้าลง",
"เลี่ยง ondansetron ใน <b>long QT, K หรือ Mg ต่ำ</b> และอย่าใช้เมื่อสงสัยลำไส้อุดตัน",
"ขาดน้ำ: ปากแห้งอย่างเดียว = น้อย; <b>ตาโหล skin turgor ช้า กระหายน้ำมาก</b> = some dehydration → ORS 75 mL/kg ใน 4 ชม.",
"อาเจียนเขียว ปวดท้องมาก ท้องอืด ซึม → <b>ไม่ใช่ gastroenteritis</b> จนกว่าจะตัด volvulus, intussusception, DKA",
"ยาที่ไม่ใช้ในเด็กเล็ก: <b>loperamide, antibiotic โดยไม่มีข้อบ่งชี้</b>; metoclopramide ไม่ใช่ยาประจำ",
"กินอาหารและ<b>นมเดิมต่อทันที</b>ที่หายขาดน้ำ ไม่ต้องเจือจางนม พร้อม zinc 10–14 วัน"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลางถึงสูง</b> — ไฟล์ไม่มีคีย์ CPS แนะนำ ondansetron ครั้งเดียวในรายที่อาเจียนเด่นและขาดน้ำน้อยถึงปานกลาง ข้อที่แย่งคะแนนได้คือ <b>zinc</b> เพราะ WHO ให้ในเด็กท้องเสียทุกราย",
variants=["เด็ก 2 ปีได้ ondansetron แล้วยังอาเจียนทุกครั้งที่กิน ตาโหล ซึมลง → <b>ให้น้ำทาง NG หรือ IV</b>",
"เด็ก 3 ปีได้ metoclopramide แล้วคอบิด ตาเหลือกขึ้น → <b>acute dystonia ให้ diphenhydramine</b>",
"ทารก 9 เดือน อาเจียน ร้องเป็นพัก ๆ ถ่ายมูกเลือด → <b>ultrasound หา intussusception</b>",
"เด็ก long QT syndrome ท้องเสีย อาเจียน → <b>เลี่ยง ondansetron ใช้ ORS ทีละช้อน/NG</b>"],
mnemonic="<b>\"อาเจียนบัง ORS → Ondansetron 1 dose แล้ว ORS ทีละช้อน\"</b>",
guide="Canadian Paediatric Society: Oral ondansetron for acute gastroenteritis; ESPGHAN/ESPID Acute Gastroenteritis Guideline 2014; Nelson Textbook of Pediatrics 22nd ed.")

P[K(67)]=dict(
interp="ทารก 2 เดือน<b>เขียวร่วมกับชีพจรเร็ว หายใจเร็ว ตับโต และ crepitation สองข้าง</b> มี systolic ejection murmur 3/6 = <b>cyanotic CHD ที่เลือดไปปอดมากจนหัวใจวาย</b> — ถามยาที่ช่วยตามสรีรวิทยานี้",
why="เขียวพร้อมกับ<b>ปอดท่วมและตับโต</b> แปลว่าเลือดดำปนเลือดแดงแต่<b>เลือดไปปอดเพิ่ม</b> เช่น TGA ที่มี VSD, truncus arteriosus หรือ TAPVR เมื่อแรงต้านหลอดเลือดปอดลดลงช่วง 4–8 สัปดาห์ เลือดยิ่งท่วมปอดจนหัวใจวาย ยาแรกคือ <b>furosemide 1 mg/kg IV</b> ลด preload และน้ำในปอด แล้วทำ echo และส่งผ่าตัด ต่างจาก TOF ที่เลือดไปปอดน้อย <b>ปอดใสและไม่มีหัวใจวาย</b> จึงไม่ใช่ข้อบ่งชี้ของยารักษา spell · ไฟล์ไม่มีคีย์ โจทย์เดิมจดว่า <b>\"hepatomegaly, lung fine crepitation(?)\"</b> ผู้จดใส่เครื่องหมายคำถามไว้ที่เสียงปอด",
wrong=dict(
A="Morphine ลดการหายใจแรงและคลายกล้ามเนื้อ infundibulum ใช้ใน <b>hypercyanotic spell</b> ส่วนรายนี้ปอดท่วม ไม่ใช่ปอดแห้ง — จะถูกถ้าเป็นทารก 4 เดือน TOF <b>ร้องแล้วเขียวจัด murmur เบาลง ปอดใส</b> แม้อุ้มท่าเข่าชิดอกแล้ว",
C="Salbutamol ขยายหลอดลม แต่เสียง <b>crepitation กับตับโต</b>มาจากหัวใจวาย ยายังเพิ่มชีพจรให้แย่ลง — จะถูกถ้าเป็นเด็ก 5 ปี <b>หอบ wheeze ทั่วปอด</b> เคยพ่นยาแล้วดีขึ้น ไม่มี murmur",
D="PGE<sub>1</sub> เปิด ductus ใน<b>ทารกแรกเกิด</b>ที่ต้องพึ่ง duct แต่ที่ 2 เดือน duct ปิดถาวรแล้ว และยาอาจเพิ่มเลือดไปปอด — จะถูกถ้าเป็นทารก 2 วัน <b>SpO<sub>2</sub> 70% ปอดใส</b> จาก pulmonary atresia",
E="Propranolol ใช้<b>ป้องกัน spell ใน TOF</b> ระหว่างรอผ่าตัด แต่ลดแรงบีบ จึงทำให้หัวใจวายแย่ลง — จะถูกถ้าเป็นทารก 5 เดือน TOF <b>เขียวเป็นพัก ๆ ซ้ำ</b> ไม่มีหัวใจวาย รอคิวผ่าตัด"),
trap="เห็น<b>เขียว + ejection murmur ที่ขอบซ้าย</b>แล้วคิดว่าเป็น TOF จึงเลือก morphine หรือ PGE<sub>1</sub> — ให้ดู<b>ปอดกับตับ</b>: ปอดใส ตับไม่โต = เลือดไปปอดน้อย · <b>crepitation + ตับโต = เลือดไปปอดมาก → diuretic</b>",
summary=["แบ่ง cyanotic CHD ด้วยเลือดไปปอด: <b>น้อย = TOF, pulmonary atresia, tricuspid atresia บางชนิด</b> · มาก = TGA+VSD, truncus, TAPVR",
"หัวใจวายในทารก: <b>ดูดนมเหนื่อย เหงื่อออก น้ำหนักไม่ขึ้น หายใจเร็ว ตับโต</b>; ขาบวมพบน้อย",
"รักษาเบื้องต้น: <b>furosemide 1 mg/kg</b> + นมแคลอรีสูง ± ACE inhibitor แล้วส่งผ่าตัดแก้ต้นเหตุ",
"ให้ O<sub>2</sub> พอประมาณใน shunt ที่ปอดท่วม เพราะ<b>ออกซิเจนขยายหลอดเลือดปอด</b>ทำให้เลือดไปปอดเพิ่ม",
"Tet spell: <b>เข่าชิดอก → O<sub>2</sub> → morphine → NSS → propranolol/phenylephrine</b>",
"PGE<sub>1</sub> 0.01–0.05 mcg/kg/นาที ใช้ใน<b>แรกเกิดที่ duct-dependent</b> ระวังหยุดหายใจ",
"ภาพรังสี: TGA = <b>egg on string</b> · TAPVR = snowman · TOF = boot-shaped และ<b>ปอดดำ</b>"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ แต่ตับโตกับ crepitation ชี้หัวใจวาย มีข้อควรระวังคือผู้จดไม่แน่ใจเสียงปอด ถ้าจริงแล้ว<b>ปอดใสและเป็น spell</b> คำตอบจะเปลี่ยนเป็น morphine เว็บเติมช้อย E",
variants=["ทารก 3 เดือนไม่เขียว VSD ใหญ่ ดูดนมเหนื่อย ตับโต น้ำหนักไม่ขึ้น → <b>furosemide และนมแคลอรีสูง</b>",
"ทารก 1 วันเขียว SpO<sub>2</sub> 65% ให้ O<sub>2</sub> 100% ไม่ขึ้น → <b>เริ่ม PGE<sub>1</sub> และทำ echo</b>",
"ทารก TOF ร้องแล้วเขียวจัด murmur เบาลง ทำอะไรก่อน → <b>จับท่าเข่าชิดอกและให้ O<sub>2</sub></b>",
"ทารก 6 สัปดาห์ ชีพจร 260 QRS แคบ ตับโต ไม่ช็อก → <b>SVT ให้ adenosine 0.1 mg/kg</b>"],
mnemonic="<b>\"เขียว + ปอดแฉะ = Furosemide · เขียว + ปอดแห้ง = แก้ spell/เปิด duct\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Cyanotic congenital heart disease; Heart failure); Park's Pediatric Cardiology for Practitioners 7th ed.")
import re
def cl(v):
  if isinstance(v,str): return re.sub(r'</?sub>','',v)
  if isinstance(v,(list,tuple)): return [cl(x) for x in v]
  return {k:cl(x) for k,x in v.items()}
P={k:cl(v) for k,v in P.items()}
save(P,'data_ped','zq74E3_01')
