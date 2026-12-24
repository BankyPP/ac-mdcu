from _save import save,mkap
P={}
K=lambda n:f'MDCU78|RoD|{n}'
P[K(1)]=dict(
interp="เด็กหญิง 3 ปี<b>ผื่น purpura กดไม่จางที่ขา แขน และใบหู ปวดขาเวลายืน เกล็ดเลือด coagulation ความดัน และ UA ปกติ</b> = <b>IgA vasculitis ที่ยังไม่มีไตอักเสบ</b> — ถามการดูแล",
why="IgA vasculitis ส่วนใหญ่<b>หายเองใน 4–6 สัปดาห์</b> รักษาตามอาการ สิ่งที่กำหนดพยากรณ์ระยะยาวคือ<b>ไตอักเสบ</b> ซึ่งมักโผล่<b>ทีหลังผื่น</b> ราว 85% ใน 4 สัปดาห์แรก และเกือบทั้งหมดภายใน 6 เดือน ผล UA ปกติวันนี้จึงยังไม่พอ ต้อง<b>ตรวจปัสสาวะและวัดความดันซ้ำเป็นระยะอย่างน้อย 6 เดือน</b> Steroid ไม่ป้องกันไตอักเสบ จึงเก็บไว้ใช้เมื่อปวดท้องรุนแรง · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) ช้อยที่จดไว้คือ <b>\"follow up UA, BP\"</b> คู่กับ prednisolone และ bedrest",
wrong=dict(
A="Prednisolone ลดปวดท้องและข้อได้ แต่<b>ไม่ป้องกันไตอักเสบ</b> เด็กรายนี้ปวดขาเล็กน้อยเท่านั้น — จะถูกถ้าเป็นเด็ก 6 ปีโรคเดียวกัน<b>ปวดท้องรุนแรงจนกินไม่ได้</b> ถ่ายมีเลือด และตัด intussusception แล้ว",
C="นอนพักช่วยให้สบายขึ้นช่วงปวดข้อ แต่<b>ไม่เปลี่ยนการดำเนินโรค</b>และไม่ต้องเข้มงวด — จะถูกถ้าเป็นเด็ก 8 ปี<b>หลังเจาะไต</b>วันแรก ที่ต้องนอนราบเฝ้าเลือดออก",
D="เกล็ดเลือดปกติ จ้ำเกิดจาก<b>ผนังหลอดเลือดอักเสบ</b> ไม่ใช่เกล็ดเลือดน้อย — จะถูกถ้าเป็นเด็ก leukemia <b>เกล็ดเลือด 6,000</b> มีไข้และเลือดออกเยื่อบุ",
E="Biopsy ไม่จำเป็นเมื่อผื่นและอายุตรงแบบ ใช้เมื่อ<b>วินิจฉัยไม่ชัด</b> — จะถูกถ้าเป็นวัยรุ่น 17 ปี purpura <b>ที่หน้าและลำตัว มีแผลเนื้อตาย</b> ไอเป็นเลือด"),
trap="เห็น vasculitis แล้วรีบให้ <b>prednisolone</b> เพราะคิดว่าจะป้องกันไต — หลักฐานบอกว่า<b>ไม่ป้องกัน</b> คำตอบจึงเป็น<b>เฝ้าไต (UA + BP)</b> และอย่าวางใจกับ UA ปกติครั้งแรก",
summary=["วินิจฉัย: <b>palpable purpura + ≥1 ข้อ: ปวดท้อง ข้ออักเสบ/ปวดข้อ ไต หรือชิ้นเนื้อพบ IgA</b>",
"เด็กเล็กผื่นขึ้นที่<b>หน้า ใบหู แขน</b>ได้ เพราะไม่ได้ยืนเดินตลอดเหมือนเด็กโตที่ผื่นลงขา",
"ตารางติดตาม UA + BP: <b>ทุก 1–2 สัปดาห์ใน 2 เดือนแรก แล้วทุก 1–2 เดือนจนครบ 6 เดือน</b>",
"รักษา: <b>พัก น้ำพอ paracetamol/NSAID</b>; steroid เมื่อปวดท้องมาก orchitis หรือไตอักเสบรุนแรง",
"ส่งโรคไตเมื่อ <b>proteinuria คงอยู่ &gt;4 สัปดาห์ ระดับ nephrotic Cr สูง หรือความดันสูง</b>",
"<b>Acute hemorrhagic edema of infancy</b>: 4–24 เดือน ผื่นวงใหญ่ที่หน้า หู บวม แต่เด็กดูดี",
"Purpura + ไข้ + ดูป่วย → <b>meningococcemia จนกว่าจะพิสูจน์ได้</b> ให้ ceftriaxone ทันที"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ แต่ UA และความดันปกติในโจทย์ทำให้ขั้นต่อไปคือ<b>ติดตามไต</b> ตรงกับ SHARE และ KDIGO ที่ไม่ให้ steroid เพื่อป้องกันไตอักเสบ",
variants=["เด็ก IgA vasculitis สัปดาห์ที่ 3 ตรวจพบ RBC 20/HPF protein trace ความดันปกติ → <b>ติดตามถี่ขึ้น ยังไม่ต้อง biopsy</b>",
"เด็ก IgA vasculitis UPCR 3.5 Cr เริ่มสูง → <b>ส่ง renal biopsy</b>",
"ทารก 10 เดือนผื่นวงแดงม่วงที่แก้มและหู เท้าบวม ร่าเริงดี → <b>acute hemorrhagic edema of infancy</b>",
"เด็กชาย IgA vasculitis อัณฑะปวดบวมข้างเดียว → <b>Doppler แยก orchitis กับ torsion</b>"],
mnemonic="<b>\"ผื่นหายก่อน ไตมาทีหลัง → ฉี่กับความดัน 6 เดือน\"</b>",
guide="SHARE Recommendations for IgA Vasculitis (2019); KDIGO IgAN/IgAV Guideline (2025); Nelson Textbook of Pediatrics 22nd ed.")

P[K(2)]=dict(
interp="ทารก LGA 4 kg <b>แขนหุบ บิดเข้าใน ศอกเหยียด ข้อมืองอ แต่นิ้วยังกำได้</b> = ท่า <b>waiter's tip</b> — ถามการบาดเจ็บของเส้นประสาทส่วนใด",
why="ทารกตัวใหญ่เสี่ยง <b>shoulder dystocia</b> คอถูกดึงห่างจากไหล่จนราก <b>C5–C6 (±C7)</b> ยืด กล้ามเนื้อ deltoid, supraspinatus, infraspinatus, biceps และ supinator อ่อนแรง แขนจึงหุบ หมุนเข้าใน ศอกเหยียด คว่ำมือ ถ้าโดน C7 ข้อมือจะงอ แต่ <b>C8–T1 ยังดี จึงกำมือได้</b> Moro หายข้างนั้น ราว 80–90% หายเองใน 3 เดือน เริ่มกายภาพหลัง 7–10 วัน · ไฟล์ไม่มีคีย์ ต้นฉบับเป็นรูป ช้อยที่จดไว้คือ <b>\"erb\"</b> และบรรยายว่านิ้วโป้ง ชี้ กลางหุบ ในเด็ก 4 โล LGA",
wrong=dict(
B="Klumpke คือ <b>C8–T1</b> มืออ่อนแรง <b>กำไม่ได้</b> claw hand และอาจมี Horner แต่รายนี้นิ้วยังกำ — จะถูกถ้าเป็นทารกคลอดท่าก้น <b>ไม่มี grasp reflex หนังตาตก ม่านตาเล็ก</b>",
C="Radius หักจะ<b>บวมกดเจ็บที่ปลายแขน</b> ไม่ทำให้แขนบิดเข้าในทั้งแขน — จะถูกถ้าเป็นเด็ก 7 ปี<b>ล้มเอามือยัน</b> ข้อมือบวมผิดรูป",
D="Shoulder dislocation <b>แทบไม่พบในทารกแรกเกิด</b> เพราะ physis หลุดก่อนข้อ — จะถูกถ้าเป็นวัยรุ่น 17 ปี<b>เล่นบาสแล้วไหล่เหลี่ยม</b> แขนกางหมุนออก",
E="Wrist defect แต่กำเนิดผิดรูป<b>เฉพาะข้อมือ</b> ไหล่และศอกขยับปกติ — จะถูกถ้าเป็นทารก <b>ไม่มีนิ้วโป้งและ radius สั้น</b> (VACTERL, TAR, Fanconi)"),
trap="เห็น<b>ข้อมือและนิ้วงอ</b>แล้วคิดว่าเป็นโรคของมือจึงเลือก Klumpke — ให้ทดสอบ <b>grasp</b>: <b>กำได้ = C8–T1 ดี = Erb</b> · กำไม่ได้ = Klumpke หรือทั้ง plexus",
summary=["Erb (<b>C5–C6 ± C7</b>): หุบ หมุนเข้าใน ศอกเหยียด คว่ำมือ <b>Moro หาย grasp อยู่</b> พบบ่อยสุด",
"Klumpke (<b>C8–T1</b>): มืออ่อนแรง grasp หาย ± <b>Horner syndrome</b> พบน้อยมาก",
"Total plexus: <b>แขนห้อยอ่อนทั้งแขน ไม่มี reflex</b> พยากรณ์แย่สุดโดยเฉพาะเมื่อมี Horner",
"เสี่ยง: <b>macrosomia แม่เบาหวาน shoulder dystocia ใช้เครื่องช่วยคลอด</b>",
"ตรวจร่วม: <b>clavicle/humerus fracture และ phrenic nerve palsy (C3–5)</b> ถ้าหอบ",
"รักษา: <b>กายภาพ passive ROM หลัง 7–10 วัน</b> กันข้อติด ไม่ผูกแขนนาน",
"ส่งผ่าตัดเส้นประสาทเมื่อ <b>biceps ยังไม่ขยับที่ 3 เดือน (ช้าสุดราว 6–9 เดือน)</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และเป็นข้อรูป คำบรรยายของผู้จดเน้น <b>นิ้วโป้ง ชี้ กลางหุบ</b> ซึ่งแปลว่านิ้วยังงอได้ จึงตัด Klumpke ได้ และ LGA ชี้การบาดเจ็บจากคลอดยาก",
variants=["ทารก Erb palsy อายุ 3 เดือน งอศอกเองไม่ได้เลย → <b>ส่งประเมินผ่าตัด brachial plexus</b>",
"ทารก Erb palsy ข้างขวา หายใจเร็ว กะบังลมขวายกสูง → <b>phrenic nerve palsy</b>",
"ทารกแขนไม่ขยับ Moro ไม่เท่ากัน คลำ crepitus ที่ไหปลาร้า → <b>clavicle fracture</b>",
"ทารกหนังตาตก ม่านตาเล็ก มือไม่กำข้างเดียวกัน → <b>Klumpke palsy + Horner syndrome</b>"],
mnemonic="<b>\"Erb = Elbow เหยียด รอทิป (C5–6) · Klumpke = มือ Klaw (C8–T1)\"</b>",
guide="ACOG Task Force: Neonatal Brachial Plexus Palsy (2014); Nelson Textbook of Pediatrics 22nd ed. (Birth injuries)")

P[K(3)]=dict(
interp="เด็ก 6 ปีใน PICU <b>บวม เสียงปอดลดที่ฐานสองข้าง fluid balance +2 ลิตร ปัสสาวะ &lt;0.3 mL/kg/ชม. 4 ชั่วโมง แต่ความดันปกติ</b> = <b>fluid overload ร่วมกับ oliguria</b> — ถามการรักษา",
why="Oliguria ใน ICU ไม่ได้แปลว่าขาดน้ำเสมอ ต้องดู<b>สถานะน้ำก่อน</b> เด็ก 6 ปี (~20 kg) ที่สะสม +2 ลิตรมี <b>%fluid overload ราว 10%</b> ซึ่งสัมพันธ์กับใส่เครื่องช่วยหายใจนานและอัตราตายเพิ่ม น้ำที่คั่งในเยื่อบุไตยังทำให้ <b>venous congestion</b> กด GFR จึงต้องเอาน้ำออกด้วย <b>furosemide 1 mg/kg IV</b> ประเมินใน 2 ชั่วโมง ถ้าไม่ตอบสนองให้เตรียม CRRT · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) โจทย์เดิมจดว่า <b>\"i/o positive 2 L\"</b> และช้อย furosemide",
wrong=dict(
A="Fluid challenge เหมาะกับ oliguria ที่<b>ปริมาตรพร่อง</b> รายนี้น้ำเกินจะยิ่งหอบ — จะถูกถ้าเป็นเด็กหลังผ่าตัด <b>ชีพจรเร็ว CRT 4 วินาที balance ติดลบ</b> ปอดโล่ง",
B="จำกัดน้ำจำเป็นแต่<b>ไม่เอาน้ำที่คั่งแล้วออก</b> จึงไม่พอเมื่อเริ่มหอบ — จะถูกถ้าเป็นเด็ก <b>SIADH Na 128 ไม่มีอาการ</b> ไม่บวม หายใจปกติ",
D="Low-dose dopamine<b>ไม่ป้องกันหรือรักษา AKI</b> และเสี่ยงหัวใจเต้นผิดจังหวะ — <b>ไม่มีสถานการณ์ใดที่ใช้ renal-dose dopamine เพื่อเพิ่มปัสสาวะ</b> เพราะ RCT ไม่พบประโยชน์",
E="Albumin เพิ่มปริมาตรในหลอดเลือด<b>เสี่ยงน้ำท่วมปอด</b> — จะถูกถ้าเป็นเด็ก nephrotic <b>albumin 1.1 บวมมาก มือเย็น</b> โดยให้คู่ furosemide"),
trap="เห็นปัสสาวะน้อยแล้วตอบ <b>fluid challenge</b> ตามสูตร prerenal — ให้ดู <b>บวม + เสียงปอดลด + balance บวก</b> ก่อน: <b>น้ำเกิน = เอาออก</b> ไม่ใช่เติม",
summary=["% fluid overload = <b>(น้ำเข้า − ออก เป็นลิตร) ÷ น้ำหนักแรกรับ (kg) × 100</b>; <b>&gt;10% เริ่มอันตราย, &gt;15–20% คิดถึง CRRT</b>",
"Oliguria: เด็ก <b>&lt;0.5 mL/kg/ชม.</b> ทารก <b>&lt;1 mL/kg/ชม.</b> → ตรวจสายสวนอุดก่อนเสมอ",
"แยกสามกลุ่ม: <b>prerenal (FENa &lt;1%) · ATN (FENa &gt;2%, muddy brown cast) · postrenal (hydronephrosis)</b>",
"<b>Furosemide stress test</b>: 1–1.5 mg/kg แล้วปัสสาวะ &lt;200 mL ใน 2 ชม. (ผู้ใหญ่) ทำนาย AKI ลุกลาม",
"Furosemide<b>ไม่ได้รักษา AKI</b> แต่ใช้จัดการน้ำเกิน ระวัง K ต่ำและหูตึงเมื่อฉีดเร็ว",
"ดูแลร่วม: <b>จำกัดน้ำเหลือ insensible loss + ปัสสาวะ หยุดยาพิษต่อไต</b> ปรับขนาดยา",
"PICU phases: <b>resuscitate → stabilize → de-resuscitate</b> อย่าให้ maintenance เต็มเมื่อพ้นช็อก"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ แต่ balance +2 ลิตรกับเสียงปอดลดชี้น้ำเกินชัด <b>อาการบวมและความดันปกติ</b>เป็นส่วนที่เว็บเติม ในจริงควร echo/ultrasound ดูน้ำก่อน",
variants=["เด็ก PICU fluid overload 18% ดื้อ furosemide K 6.3 → <b>เริ่ม CRRT</b>",
"เด็กหลังผ่าตัดปัสสาวะหยุดทันที ความดันปกติ ใส่สายสวนอยู่ → <b>ล้างหรือเปลี่ยนสายสวน</b>",
"เด็กท้องเสีย CRT 4 วินาที ปัสสาวะน้อย FENa 0.3% → <b>isotonic bolus 10–20 mL/kg</b>",
"เด็กปอดบวมน้ำ ความดัน 70/40 LV บีบอ่อน → <b>inotrope ก่อนยาขับปัสสาวะ</b>"],
mnemonic="<b>\"ฉี่น้อย ถามก่อนว่า แห้ง หรือ ล้น หรือ ตัน\"</b>",
guide="KDIGO AKI Guideline (2012); ADQI Pediatric AKI Consensus (2022); Nelson Textbook of Pediatrics 22nd ed.")

P[K(4)]=dict(
interp="ทารกครบกำหนด <b>2 วันยังไม่ถ่ายขี้เทา ท้องอืด อาเจียนเขียว PR แล้วลมกับขี้เทาพุ่ง</b> = <b>Hirschsprung disease ที่มีลำไส้อุดกั้น</b> ได้ NPO + IV แล้ว — ถามขั้นถัดไป",
why="ลำไส้ปลายไม่มี ganglion cell จึงหดค้าง ลมและน้ำคั่งเหนือจุดนั้น ทำให้ท้องอืด อาเจียนเขียว และดันกะบังลม หลักของ<b>ลำไส้อุดกั้นในทารกทุกชนิด</b>คือ NPO + IV fluid + <b>ใส่สาย OG ขนาด 8–10 Fr ดูดลมออก</b> เพื่อลดแรงดัน ป้องกันสำลักและทะลุ ทารกใช้ OG เพราะหายใจทางจมูก แล้วจึง <b>contrast enema และ rectal suction biopsy</b> พร้อมสวนล้างลำไส้ · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) โจทย์เดิมจดว่า <b>\"NPO+IV แล้ว ทำอะไรต่อดี\"</b> และช้อย OG decompression",
wrong=dict(
A="Antibiotic จำเป็นเมื่อมี <b>enterocolitis หรือ sepsis</b> แต่ทารกยังไม่มีไข้หรือซึม — จะถูกถ้าเป็นทารกคนเดิมที่<b>ไข้ 38.8 °C ถ่ายเหลวเหม็นปนเลือด ท้องแดงตึง</b>",
B="Peritoneal drain ใช้ใน <b>NEC ที่ทะลุในทารกตัวเล็กมาก</b>ที่ยังผ่าตัดไม่ไหว — จะถูกถ้าเป็นทารก <b>700 g pneumoperitoneum</b> ความดันต่ำ",
D="ผ่าตัด pull-through ทำ<b>หลังยืนยันชิ้นเนื้อและลำไส้ยุบแล้ว</b> — จะถูกถ้าเป็นทารกที่ biopsy <b>ไม่พบ ganglion cell</b> สวนล้างจนท้องแฟบ น้ำหนักขึ้นดี",
E="Barium meal จากด้านบนเสี่ยงสำลักและค้าง ภาพที่ถูกคือ <b>contrast enema</b> — จะถูกถ้าเป็นทารก<b>อาเจียนเขียวเฉียบพลัน ท้องไม่อืด</b> สงสัย malrotation ซึ่งใช้ upper GI series"),
trap="วินิจฉัย Hirschsprung ได้แล้วกระโดดไป<b>ผ่าตัดหรือส่งภาพ</b> — ลำดับของลำไส้อุดกั้นคือ <b>NPO → IV → ระบายลม (OG) → จึงหาสาเหตุ</b> โจทย์ให้สองข้อแรกมาเพื่อถามข้อที่สาม",
summary=["ขี้เทา: <b>95–99% ออกใน 48 ชั่วโมง</b>; ช้ากว่านั้นคิดถึง Hirschsprung, meconium ileus/plug, atresia",
"PR ใน Hirschsprung: <b>รูทวารตึง ampulla ว่าง ถอนนิ้วแล้วพุ่ง (squirt sign)</b>",
"ขั้นแรกทุก obstruction: <b>NPO + OG ดูดต่อเนื่อง + IV + แก้เกลือแร่</b> แล้วปรึกษาศัลยกรรม",
"Contrast enema: <b>transition zone</b> อาจยังไม่ชัดในสัปดาห์แรก",
"ยืนยัน: <b>rectal suction biopsy เหนือ dentate line 1–3 cm</b> ไม่พบ ganglion + เส้นประสาทหนา",
"พบร่วม: <b>Down syndrome, RET, MEN2A, Waardenburg, congenital central hypoventilation</b>",
"Meconium ileus: <b>microcolon + soap-bubble</b> → ตรวจ cystic fibrosis"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ แต่คำว่า <b>\"NPO+IV แล้ว\"</b> ชี้ว่าเหลือ decompression ถ้าในช้อยจริงมี rectal irrigation ก็เป็นการระบายที่ตรงจุดกับ Hirschsprung มากขึ้นอีก",
variants=["ทารกท้องอืดยุบหลังใส่ OG ขั้นวินิจฉัยต่อไป → <b>contrast enema แล้ว rectal suction biopsy</b>",
"ทารก 2 วันอาเจียนเขียว X-ray double bubble ไม่มีลมปลาย → <b>duodenal atresia</b>",
"ทารกแม่เบาหวาน ขี้เทาช้า contrast enema เห็นลำไส้ซ้ายเล็ก แล้วถ่ายได้ → <b>small left colon syndrome</b>",
"ทารกไม่มีรูทวาร มีขี้เทาที่ท่อปัสสาวะ → <b>colostomy ก่อนซ่อม</b>"],
mnemonic="<b>\"อุดตัน = Nothing in, Needle in, Tube in แล้วค่อยหาเหตุ\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Hirschsprung disease); ERNICA Guidelines for Rectosigmoid Hirschsprung Disease (2020)")

P[K(5)]=dict(
interp="ทารก LGA 4 kg <b>แขนขวาขยับน้อย คลำ crepitus ที่ไหปลาร้า ภาพรังสียืนยันหักกลางท่อน Moro ไม่เท่ากันแต่ grasp ปกติ</b> — ถามการดูแล",
why="ไหปลาร้าเป็น<b>กระดูกที่หักบ่อยที่สุดจากการคลอด</b> โดยเฉพาะ shoulder dystocia ทารกมีเยื่อหุ้มกระดูกหนาและสร้างกระดูกเร็ว จึงติดเองใน <b>2–3 สัปดาห์โดยไม่ต้องดาม</b> เริ่มคลำ callus ได้ราววันที่ 7–10 การดูแลคือ<b>อธิบายให้พ่อแม่มั่นใจ อุ้มและใส่เสื้อเบามือ</b> (ใส่แขนข้างเจ็บก่อน ถอดทีหลัง) ถ้าร้องปวดอาจกลัดแขนเสื้อไว้กับอกชั่วคราว และต้องตรวจ brachial plexus · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) ช้อยแรกที่จดไว้คือ <b>\"reassurance\"</b> ในทารก 4 kg LGA",
wrong=dict(
B="Arm sling ใช้ในเด็กโตเพื่อลดปวด ในทารก<b>ไม่จำเป็นและใส่ยาก</b> — จะถูกถ้าเป็นเด็ก <b>8 ปีล้มจักรยาน</b> ไหปลาร้าหักกลางท่อนไม่เคลื่อนมาก",
C="Figure-of-eight <b>ไม่ดีกว่า sling และเจ็บกว่า</b> เสี่ยงกดเส้นประสาทและผิวหนัง — <b>ไม่มีสถานการณ์ใดในทารกแรกเกิดที่ควรใช้ figure-of-eight</b> เพราะกระดูกติดเองโดยไม่ต้องดาม",
D="ผ่าตัดยึดใช้เมื่อ<b>กระดูกทิ่มผิวหนัง แผลเปิด หรือหลอดเลือดบาดเจ็บ</b> — จะถูกถ้าเป็นวัยรุ่น 16 ปี <b>กระดูกเกยกัน 2.5 cm ผิวหนังตึงซีด</b>",
E="ดามทั้งแขน<b>ทำให้ข้อติด</b>และไม่ช่วยให้ติดเร็วขึ้น — จะถูกถ้าเป็นทารก <b>humeral shaft fracture</b> ซึ่งใช้ผ้าพันแขนแนบลำตัว 2–4 สัปดาห์"),
trap="คิดว่า<b>กระดูกหักต้องดามเสมอ</b> จึงเลือก sling หรือ figure-of-eight — ใน<b>ทารกแรกเกิด ไหปลาร้าหักไม่ต้องทำอะไร</b> สิ่งที่ห้ามลืมกลับเป็น <b>ตรวจ Erb palsy ร่วม</b>",
summary=["อาการ: <b>แขนขยับน้อย (pseudoparalysis) crepitus Moro ไม่เท่ากัน</b> หรือไม่มีอาการจนคลำก้อน callus ได้",
"แยกจาก Erb: <b>clavicle fracture มี biceps reflex ปกติ ขยับเมื่อไม่เจ็บ</b>; Erb ท่า waiter's tip",
"อาจพบ<b>ร่วมกับ brachial plexus palsy</b> เพราะกลไกเดียวกัน จึงต้องตรวจแขนซ้ำเมื่อหายปวด",
"พยากรณ์: <b>ติดสมบูรณ์ ไม่เหลือผิดรูป</b> ไม่ต้องถ่ายภาพซ้ำถ้าอาการดีขึ้น",
"เสี่ยง: <b>น้ำหนัก &gt;4 kg แม่เบาหวาน shoulder dystocia ใช้คีม/vacuum</b>",
"หักหลายแห่งหรือแรงน้อยมาก → คิดถึง <b>osteogenesis imperfecta</b>",
"ทารกพ้นวัยแรกเกิดที่ไหปลาร้าหักโดยไม่มีประวัติ → <b>คิดถึง non-accidental trauma</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ แต่เป็นหลักที่ตรงกันทุกตำรา บางโรงพยาบาลไทยยัง<b>กลัดแขนเสื้อติดอก 7–10 วัน</b>เพื่อลดเจ็บ ซึ่งทำได้แต่ไม่ใช่การรักษาให้ติด",
variants=["ทารก 10 วันแม่คลำพบก้อนแข็งที่ไหปลาร้า ทารกขยับแขนดี → <b>callus จาก clavicle fracture ให้ความมั่นใจ</b>",
"ทารกคลอดท่าก้น ต้นแขนบวมผิดรูป → <b>humeral fracture พันแขนแนบลำตัว</b>",
"ทารกไหปลาร้าหัก 2 สัปดาห์ผ่านไปแขนยังไม่ขยับ → <b>ตรวจ brachial plexus palsy</b>",
"ทารกแรกเกิดกระดูกหักหลายท่อน ตาขาวฟ้า → <b>osteogenesis imperfecta</b>"],
mnemonic="<b>\"ไหปลาร้าทารก: อุ้มเบา ๆ ไม่ต้องดาม\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Birth injuries: Fractures); Fanaroff & Martin's Neonatal-Perinatal Medicine 11th ed. (2020)")

P[K(6)]=dict(
interp="ทารก 2 เดือน<b>ปื้นแดงชมพูแบนที่ท้ายทอยตั้งแต่เกิด เข้มขึ้นตอนร้อง</b> = <b>nevus simplex (stork bite / salmon patch)</b> — ถามการดูแล",
why="Nevus simplex คือ<b>หลอดเลือดฝอยในผิวขยายตัว</b> พบได้ 30–80% ของทารก ตำแหน่งจำเพาะคือ<b>แนวกลาง: ท้ายทอย หว่างคิ้ว เปลือกตา</b> สีจางเมื่อกดและเข้มขึ้นเมื่อร้อง ที่หน้า<b>จางหายใน 1–2 ปี</b> ที่ท้ายทอยอาจอยู่ถึงผู้ใหญ่แต่ผมบังและไม่มีอันตราย จึง<b>แค่ให้ความมั่นใจ</b> ต่างจาก port-wine stain ที่มักข้างเดียว สีเข้ม และไม่หาย · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) เป็นข้อรูป ช้อยแรกที่จดไว้คือ <b>\"reassure\"</b> ตามด้วย laser และ propranolol",
wrong=dict(
B="Pulsed dye laser ใช้กับ <b>port-wine stain</b> ซึ่งไม่หายเองและหนาขึ้น — จะถูกถ้าเป็นทารก 2 เดือน <b>ปื้นแดงเข้มครึ่งหน้าข้างเดียว</b> ขอบชัด ไม่จางลงเลย",
C="Oral propranolol เป็นยาหลักของ <b>infantile hemangioma ที่เสี่ยงสูง</b> — จะถูกถ้าเป็นทารก 6 สัปดาห์ <b>ก้อนแดงนูนโตเร็วที่เปลือกตา</b> บังการมองเห็น",
D="Topical timolol ใช้กับ hemangioma <b>ตื้น บาง ขนาดเล็ก</b> — จะถูกถ้าเป็นทารก 2 เดือน <b>ก้อนแดงสด 1 cm ที่แขน</b> เพิ่งโผล่ตอนอายุ 3 สัปดาห์และกำลังโต",
E="Systemic steroid เคยใช้กับ hemangioma แต่<b>ถูกแทนด้วย propranolol</b> — จะถูกถ้าเป็นทารก hemangioma คุกคามชีวิตที่<b>มีข้อห้ามต่อ β-blocker</b>"),
trap="เห็นรอยแดงในทารกแล้วเหมารวมเป็น <b>hemangioma</b> จึงเลือก propranolol — แยกด้วย <b>เวลาและความนูน</b>: <b>มีตั้งแต่เกิด แบน แนวกลาง = nevus simplex</b> · โผล่ทีหลัง นูน โตเร็ว = hemangioma",
summary=["Nevus simplex: <b>แบน ชมพู แนวกลาง กดจาง</b> ท้ายทอย หว่างคิ้ว เปลือกตา → ไม่ต้องรักษา",
"Port-wine stain: <b>แดงเข้ม ข้างเดียว ตาม segment ไม่หาย หนาขึ้น (GNAQ)</b> → pulsed dye laser เร็ว",
"PWS ที่<b>หน้าผาก/V1</b> → เสี่ยง Sturge-Weber: ชัก ต้อหิน → ตรวจตาและ MRI",
"Infantile hemangioma: <b>โผล่ 1–4 สัปดาห์ โตเร็วถึง 3–5 เดือน แล้วยุบ</b>; GLUT1 บวก",
"Hemangioma ที่ต้องรักษา: <b>รอบตา จมูก ปาก ทางหายใจ เป็นแผล ใหญ่ที่หน้า (PHACE) ≥5 จุด</b>",
"Propranolol <b>2–3 mg/kg/วัน</b> พร้อมนม เฝ้า<b>น้ำตาลต่ำ ชีพจรช้า หลอดลมหด</b>",
"รอยที่<b>แนวกลางหลังส่วนล่าง</b> + กระจุกขน/รูบุ๋ม → ultrasound/MRI หา spinal dysraphism"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลางถึงสูง</b> — เป็นข้อรูปไม่มีโจทย์และไม่มีคีย์ การวินิจฉัยอาศัยรูปในไฟล์ ถ้าในข้อสอบจริงเป็น<b>รูปอื่น เช่น ก้อนนูนแดง</b> คำตอบจะเปลี่ยนไปเป็น propranolol",
variants=["ทารก 5 สัปดาห์ก้อนแดงนูนโตเร็วที่ปลายจมูก → <b>oral propranolol</b>",
"ทารกปื้นแดงเข้มที่หน้าผากและเปลือกตาบนขวา → <b>ตรวจตาหาต้อหินและ MRI (Sturge-Weber)</b>",
"ทารก 3 เดือนมี hemangioma 7 จุดตามตัว → <b>ultrasound ตับ</b>",
"ทารกก้อนม่วงแข็งโตเร็ว เกล็ดเลือด 12,000 → <b>Kasabach-Merritt phenomenon</b>"],
mnemonic="<b>\"แบน กลาง ร้องแล้วแดง = นกกระสาคาบ → หายเอง\"</b>",
guide="AAP Clinical Practice Guideline: Infantile Hemangiomas (2019); Nelson Textbook of Pediatrics 22nd ed. (Vascular disorders)")

P[K(7)]=dict(
interp="ทารก 4 เดือน<b>ปื้นเหลืองส้ม ไม่มีผม ผิวขรุขระเล็กน้อยที่หนังศีรษะ มีตั้งแต่เกิด</b> — ถามการวินิจฉัยจากสี ผิว และการไม่มีผม",
why="Nevus sebaceus (of Jadassohn) เป็น <b>hamartoma ของต่อมไขมัน รูขุมขน และ epidermis</b> จาก postzygotic mutation ของ <b>HRAS/KRAS</b> แรกเกิดเห็นเป็นปื้นเหลืองส้มเรียบเพราะต่อมไขมันถูกกระตุ้นจากฮอร์โมนแม่ วัยเด็กค่อนข้างแบน พอ<b>เข้าวัยรุ่นหนาเป็นหูด (verrucous)</b> ผมไม่ขึ้นตลอด โตขึ้นเกิดเนื้องอกแทรกได้ ส่วนใหญ่เป็นชนิดดี (trichoblastoma) จึงติดตามหรือตัดออกภายหลัง · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) จดว่า <b>\"Verrucous surface since birth (ac)\"</b> พร้อมช้อย nevus sebaceous",
wrong=dict(
B="Juvenile xanthogranuloma เป็น<b>ตุ่มนูนกลมสีเหลืองน้ำตาล</b> โผล่ในขวบแรกและยุบเอง — จะถูกถ้าเป็นทารก 5 เดือน <b>ตุ่มโดมเดี่ยว 8 mm ที่ศีรษะ</b> เพิ่งขึ้นและผมรอบ ๆ ปกติ",
C="Epidermal nevus เป็น<b>แนวเส้นสีน้ำตาลผิวหูด</b>ตาม Blaschko มักอยู่ลำตัวแขนขา — จะถูกถ้าเป็นเด็ก 3 ปี <b>แถบน้ำตาลขรุขระยาวตามแขน</b> ตั้งแต่เกิด",
D="Congenital melanocytic nevus มี<b>สีน้ำตาลดำและมักมีขนดก</b> ตรงข้ามกับไม่มีผม — จะถูกถ้าเป็นทารก <b>ปื้นดำ 12 cm มีขนที่หลัง</b> ซึ่งต้องเฝ้า melanoma",
E="Aplasia cutis เป็น<b>ผิวหนังขาดแต่กำเนิด</b> เห็นเป็นแผลหรือแผลเป็นบาง ไม่เหลืองนูน — จะถูกถ้าเป็นทารกแรกเกิด <b>แผลกลม 1 cm ที่ vertex</b> มีขอบขนดก (hair collar)"),
trap="อ่านคำว่า <b>verrucous</b> แล้วเลือก epidermal nevus ซึ่งผิวเหมือนหูดเช่นกัน — ตัวแยกคือ<b>หนังศีรษะ + ไม่มีผม + สีเหลืองส้ม = ต่อมไขมัน = nevus sebaceus</b>",
summary=["Nevus sebaceus: <b>ปื้นเหลืองส้มไม่มีผมที่ศีรษะ/หน้า ตั้งแต่เกิด</b> หนาขึ้นตอนวัยรุ่น",
"พันธุกรรม: <b>HRAS/KRAS mosaic</b> ไม่ถ่ายทอด; กว้างมาก + ชัก + ตาผิดปกติ = <b>Schimmelpenning syndrome</b>",
"เนื้องอกแทรกในผู้ใหญ่: <b>trichoblastoma, syringocystadenoma papilliferum</b> ชนิดดี; BCC พบน้อย (&lt;1%)",
"การดูแล: <b>ติดตามได้</b> ตัดเมื่อเปลี่ยนแปลงเร็ว มีแผล หรือเพื่อความงามเมื่อเด็กร่วมมือได้",
"ผมร่วงเป็นหย่อมแต่กำเนิดอื่น: <b>aplasia cutis, triangular alopecia</b>",
"Aplasia cutis สัมพันธ์กับ <b>trisomy 13, Adams-Oliver, ยา methimazole ในครรภ์</b>",
"รอยกลางศีรษะที่มี <b>hair collar</b> → ภาพก่อนสะกิดหรือตัด เพราะอาจต่อกับสมอง"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และเป็นข้อรูป แต่ <b>\"verrucous since birth\"</b> ที่หนังศีรษะเข้ากันที่สุด ผู้จดเขียนว่า ac แปลว่าเคยออก ปัจจุบันไม่แนะนำตัดทุกรายเพื่อป้องกันมะเร็งแล้ว",
variants=["วัยรุ่น 14 ปีปื้นเดิมที่ศีรษะหนาขึ้น มีตุ่มใหม่โตเร็วและเลือดออก → <b>ตัดออกส่งพยาธิวิทยา</b>",
"ทารก nevus sebaceus กว้างครึ่งหน้า ชักเป็นชุด → <b>Schimmelpenning syndrome ทำ MRI และ EEG</b>",
"ทารกแรกเกิดแผลลึกที่ vertex แม่กิน methimazole → <b>aplasia cutis congenita</b>",
"เด็กมี JXG หลายจุดและ café-au-lait → <b>เฝ้า NF1 และ JMML</b>"],
mnemonic="<b>\"Sebaceus = Scalp, Slick (ไม่มีผม), Sunset-yellow\"</b>",
guide="Hurwitz Clinical Pediatric Dermatology 6th ed. (2022); Nelson Textbook of Pediatrics 22nd ed. (Cutaneous nevi)")

P[K(8)]=dict(
interp="เด็ก 8 ปี<b>ซีดเรื้อรัง Hb 4.5 ได้ PRC 4 ชั่วโมงแล้วหอบ ความดันสูง เส้นเลือดคอโป่ง crackles สองข้าง ไม่มีไข้</b> = <b>TACO (transfusion-associated circulatory overload)</b> — ถามการรักษาหลังหยุดเลือด",
why="ซีดเรื้อรังร่างกายชดเชยด้วย<b>พลาสมาเพิ่มและหัวใจบีบแรงอยู่แล้ว</b> เมื่อได้เลือดเร็วหรือมากปริมาตรจึงเกิน เกิด <b>hydrostatic pulmonary edema ภายใน 6–12 ชั่วโมง</b> ลักษณะคือความดันสูง JVP สูง BNP สูง ต่างจาก TRALI ที่ความดันต่ำและมีไข้ รักษาด้วย<b>หยุดเลือด นั่งหัวสูง O2 และ furosemide 1 mg/kg IV</b> ครั้งต่อไปให้ <b>PRC 4–5 mL/kg หยดช้า 3–4 ชั่วโมง</b> · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) จดว่า <b>\"ได้เลือดมา 4 hr แล้วมี crep\"</b> พร้อมช้อยเดียวคือ furosemide",
wrong=dict(
B="เพิ่มอัตราเลือดยิ่ง<b>เพิ่มปริมาตรที่เกินอยู่แล้ว</b> — จะถูกถ้าเป็นเด็ก 8 ปี<b>อุบัติเหตุเสียเลือดมาก ช็อก</b> ปอดโล่ง ที่ต้องให้เลือดแบบ massive transfusion",
C="Antihistamine ใช้กับ <b>allergic reaction</b> ซึ่งมีลมพิษคัน ไม่มี crackles — จะถูกถ้าเป็นเด็กได้เลือด 30 นาทีแล้ว<b>ลมพิษที่ลำตัว สัญญาณชีพปกติ</b>",
D="Hydrocortisone ไม่ช่วยน้ำท่วมปอดจากปริมาตร — จะถูกถ้าเป็นเด็ก <b>autoimmune hemolytic anemia</b> ซีดเฉียบพลัน DAT บวก ที่ต้องกดภูมิคุ้มกัน",
E="Epinephrine เพิ่มความดันและ afterload จะ<b>ทำให้น้ำท่วมปอดแย่ลง</b> — จะถูกถ้าเป็นเด็ก IgA deficiency ได้เลือดไม่กี่ mL แล้ว <b>stridor ความดันตก</b> (anaphylaxis)"),
trap="หอบหลังได้เลือดทำให้คิดถึง<b>แพ้เลือดหรือ TRALI</b> — ให้ดู <b>ความดัน + JVP + ไข้</b>: <b>ความดันสูง ไม่มีไข้ = TACO → furosemide</b> · ความดันต่ำ มีไข้ = TRALI → ประคับประคอง",
summary=["TACO: <b>หอบภายใน 12 ชม. + ความดันสูง + JVP สูง + BNP สูง</b> ตอบสนองต่อ furosemide",
"TRALI: <b>ภายใน 6 ชม. ความดันต่ำ ไข้ BNP ปกติ</b> จาก anti-HLA/HNA → O2/ventilator ไม่ให้ยาขับปัสสาวะ",
"Acute hemolytic: <b>ไข้ ปวดหลัง ปัสสาวะแดง ความดันต่ำ</b> → หยุด NSS ส่ง DAT ตรวจหมู่เลือดซ้ำ",
"FNHTR: <b>ไข้ขึ้น ≥1 °C โดยไม่มี hemolysis</b> ป้องกันด้วย leukoreduction",
"ซีดเรื้อรังรุนแรง (Hb &lt;5): ให้ PRC <b>เท่าค่า Hb เช่น 4–5 mL/kg ต่อครั้ง ใน 3–4 ชม.</b> ± furosemide",
"ขนาดปกติ: <b>PRC 10–15 mL/kg เพิ่ม Hb 2–3 g/dL</b>; ต้องหมดใน 4 ชั่วโมง",
"ทุกปฏิกิริยา ขั้นแรกคือ <b>หยุดเลือด คงเส้นด้วย NSS และตรวจชื่อ–ถุงเลือดซ้ำ</b>"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์และจดสั้นมาก บริบทซีดเรื้อรังกับความดันสูงเว็บเติม แต่ช้อย <b>furosemide</b> ที่จดไว้บอกเองว่าผู้ออกข้อสอบหมายถึง TACO",
variants=["เด็กได้ PRC 1 ชั่วโมง ไข้ 39 °C ปวดหลัง ปัสสาวะแดง → <b>หยุดเลือด ให้ NSS ส่ง DAT (ABO mismatch)</b>",
"เด็กได้ FFP 2 ชั่วโมง หอบ ความดัน 70/40 ปอดขาวสองข้าง → <b>TRALI ให้ช่วยหายใจ</b>",
"เด็ก thalassemia Hb 4 ไม่มีอาการ ต้องให้เลือดอย่างไร → <b>PRC 4–5 mL/kg หยดช้า</b>",
"เด็กปลูกถ่ายไขกระดูกจะได้เลือด ต้องเตรียมแบบใด → <b>irradiated, leukoreduced</b>"],
mnemonic="<b>\"TACO = Too much → Lasix · TRALI = Low BP → Lung support\"</b>",
guide="ISBT/IHN/AABB TACO Criteria (2018); AABB Technical Manual 21st ed. (2023); Nelson Textbook of Pediatrics 22nd ed. (Transfusion reactions)")

P[K(9)]=dict(
interp="ทารก 8 เดือน<b>ถ่ายเหลวเป็นน้ำ อาเจียน ไข้ 2 วัน อุจจาระ WBC 2–3 RBC 0</b> = <b>non-inflammatory diarrhea จากไวรัส</b> — ถามเชื้อที่น่าจะเป็นที่สุดตามอายุ",
why="Rotavirus ทำลาย <b>enterocyte ที่ปลาย villi ของลำไส้เล็ก</b> และสร้าง NSP4 ซึ่งเป็น enterotoxin จึงถ่ายเป็นน้ำปริมาณมากโดย<b>ไม่มี WBC/RBC</b> พบมากสุดอายุ <b>6–24 เดือน</b> เมื่อภูมิจากแม่หมด แบบฉบับคือ<b>อาเจียนและไข้นำ 1–2 วันแล้วถ่ายเหลว 3–8 วัน</b> เสี่ยงขาดน้ำและ lactase ลดชั่วคราว รักษาด้วย ORS + zinc ไม่ใช้ยาฆ่าเชื้อ ป้องกันด้วย<b>วัคซีนกิน</b> · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) โจทย์อังกฤษจดครบว่า <b>\"Stool exam reveal WBC 2–3, RBC 0\"</b> ช้อยแรกคือ rota",
wrong=dict(
B="Norovirus อาเจียนเด่นและ<b>ไข้ต่ำหรือไม่มี หายใน 1–3 วัน</b> มักระบาดเป็นกลุ่มทุกวัย — จะถูกถ้าเป็นเด็ก 9 ปี <b>เพื่อนทั้งห้องอาเจียนพร้อมกัน</b>หลังกินหอยนางรม",
C="Vibrio cholerae ถ่าย<b>น้ำซาวข้าวปริมาณมหาศาล ไม่มีไข้</b> ขาดน้ำใน 1 วัน — จะถูกถ้าเป็นเด็ก 6 ปีในพื้นที่ระบาด <b>ถ่ายเหมือนน้ำซาวข้าว ช็อกเร็ว</b>",
D="Salmonella มัก<b>ไข้สูงและอุจจาระมี WBC/RBC</b> หรือมูกเลือด — จะถูกถ้าเป็นทารก 8 เดือนไข้ 39.5 °C <b>ถ่ายมูกเลือด WBC 30–50</b> หลังสัมผัสไข่ดิบ",
E="Shigella ให้<b>มูกเลือด ปวดเบ่ง ชักได้</b> และ WBC มาก — จะถูกถ้าเป็นเด็ก 3 ปีไข้ 40 °C ชัก <b>ถ่ายครั้งละน้อยเป็นมูกเลือด</b>"),
trap="Rota กับ noro ต่างกันน้อยจนเลือกผิดได้ง่าย — ให้ใช้ <b>อายุ + ไข้</b>: <b>ต่ำกว่า 2 ปี มีไข้ ถ่ายหลายวัน = rota</b> · ทุกวัย อาเจียนเด่น ระบาด จบใน 1–3 วัน = noro",
summary=["แบ่งก่อน: <b>watery ไม่มี WBC = ลำไส้เล็ก (ไวรัส, ETEC, cholera) · มูกเลือด WBC มาก = ลำไส้ใหญ่</b>",
"Rotavirus: <b>6–24 เดือน อาเจียน ไข้ ถ่ายน้ำ ก้นแดง metabolic acidosis</b> ยืนยันด้วย antigen/PCR",
"วัคซีน rotavirus: เริ่ม <b>6–14 สัปดาห์ (ไม่เกิน 15 สัปดาห์) จบก่อน 8 เดือน</b>; ห้ามถ้าเคย intussusception/SCID",
"หลังมีวัคซีน <b>norovirus กลายเป็นสาเหตุอันดับหนึ่ง</b>ในหลายประเทศ",
"ประเมินขาดน้ำ: <b>&lt;5% เล็กน้อย · 5–10% ตาโหล skin turgor ช้า · &gt;10% ช็อก</b>",
"รักษา: <b>ORS 50–100 mL/kg ใน 4 ชม. + ทดแทน 10 mL/kg ต่อครั้งที่ถ่าย + zinc 10–14 วัน</b> (WHO 2024 ใช้ 5 mg/วัน เดิม 20 mg)",
"<b>ondansetron ครั้งเดียว</b>ช่วยให้กิน ORS ได้; ห้าม loperamide ในเด็กเล็ก"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ แต่อายุ 8 เดือนพร้อมไข้และอุจจาระไม่อักเสบเข้ากับ rotavirus มากสุด ถ้าเด็กได้<b>วัคซีนครบแล้ว</b>ต้องยก norovirus ขึ้นมาใกล้เคียงกัน",
variants=["ทารก 8 เดือนหลัง rotavirus 10 วันยังถ่ายเหลวเป็นฟองหลังกินนม ก้นแดง → <b>secondary lactose intolerance</b>",
"ทารก 16 สัปดาห์ยังไม่เคยได้วัคซีน rotavirus → <b>ไม่เริ่ม เพราะเลย 15 สัปดาห์</b>",
"เด็กถ่ายน้ำซาวข้าว ช็อก → <b>IV fluid ทันที + azithromycin/doxycycline</b>",
"ทารกร้องเป็นพัก ๆ 5 วันหลังวัคซีน rota ถ่ายเยลลี่แดง → <b>intussusception</b>"],
mnemonic="<b>\"Rota = ทารก ไข้ อาเจียน น้ำ · Noro = No fever No age limit\"</b>",
guide="ESPGHAN/ESPID Acute Gastroenteritis Guidelines (2014); AAP Red Book 2024–2027 (Rotavirus Infections); Nelson 22nd ed.")

P[K(10)]=dict(
interp="เด็ก 10 ปี<b>ไข้ต่ำ ปวดหัว น้ำหนักลด 10 kg ใน 3 เดือน คอแข็ง CT เห็นเยื่อหุ้มสมองที่ฐานติดสี</b> = <b>เยื่อหุ้มสมองอักเสบเรื้อรังจากวัณโรค</b> — ถาม CSF ที่เข้ากันที่สุด",
why="การอักเสบแบบ granuloma ที่ basal cistern ทำให้<b>สิ่งกีดกั้นเลือด–สมองรั่ว โปรตีนจึงล้นเข้ามา</b> และเมื่อทางเดิน CSF ถูกอุด โปรตีนยิ่งสูงจนเกิน <b>500–1,000 mg/dL</b> พร้อม glucose ต่ำจากเชื้อและเซลล์ใช้ไป และเซลล์เด่นเป็น lymphocyte ค่า <b>800 mg/dL จึงเข้ากับ TBM ระยะเรื้อรัง</b> ส่งตรวจ Xpert Ultra โดยเก็บ CSF ≥6 mL (เด็กเท่าที่ปลอดภัย) และเริ่มยาทันที · ไฟล์ไม่มีคีย์ในชุดนี้ (คอลัมน์ Key ว่าง) ช้อยเดิมคือ <b>\"Protein 800\"</b> และ <b>\"Yellow color\"</b> ซึ่งเว็บปรับเป็นน้ำใส",
wrong=dict(
A="15 cmH2O อยู่ในช่วงปกติ ขณะที่ TBM มัก <b>&gt;25 cmH2O</b> จาก hydrocephalus — จะถูกถ้าเป็นเด็ก 10 ปี <b>เจาะหลังตรวจ Guillain-Barré</b> เซลล์ปกติ โปรตีนสูงเล็กน้อย",
C="PMN 80% บอก<b>แบคทีเรียเฉียบพลัน</b> ใน TBM พบ PMN เด่นได้แค่ช่วงไม่กี่วันแรก — จะถูกถ้าเป็นเด็ก 10 ปี <b>ไข้สูง 2 วัน petechiae คอแข็ง</b> (meningococcal)",
D="น้ำใสไม่มีสีพบเมื่อ<b>โปรตีนและเซลล์น้อย</b> แต่ TBM มักเหลืองหรือเป็นฝ้า ตั้งไว้มี pellicle — จะถูกถ้าเป็นเด็ก 8 ปีไข้ ปวดหัว 2 วัน <b>lymphocyte 60 glucose ปกติ</b> จาก enterovirus",
E="Glucose 80 เทียบเลือด 90 <b>ratio เกือบ 0.9</b> ขัดกับ TBM ที่มัก &lt;0.5 — จะถูกถ้าเป็นเด็กหญิง 13 ปี <b>SLE aseptic meningitis หลังกิน ibuprofen</b>"),
trap="WBC 500 ตรงกับช่วงของ TBM (50–500) จึงถูกหลอกให้เลือก C — ต้องอ่าน<b>ให้จบว่า PMN 80%</b> แล้วใช้<b>ระยะเวลา 3 เดือน</b>ตัดสินว่าเซลล์ควรเป็น lymphocyte",
summary=["CSF ของ TBM: <b>เหลือง/ฝ้า · OP สูง · lymphocyte เด่น · protein 100–500 (อุดตัน &gt;1,000) · glucose &lt;40</b>",
"เบาะแสทางคลินิก: <b>อาการ &gt;5–7 วัน น้ำหนักลด CN VI palsy ซึมลงช้า ๆ</b> และประวัติสัมผัสในบ้าน",
"ภาพ: <b>basal enhancement, hydrocephalus, infarct ที่ basal ganglia</b> ครบสาม = จำเพาะสูงมาก",
"Xpert Ultra/culture ลบ <b>ไม่ตัดโรค</b>; เริ่ม HRZE + steroid เมื่อสงสัยมาก",
"ก่อนเจาะหลังต้อง CT เมื่อ <b>ซึม papilledema หรือ focal deficit</b>",
"เฝ้า <b>Na ต่ำ (SIADH/cerebral salt wasting)</b> ชัก และตับอักเสบจากยา",
"แยกเยื่อหุ้มสมองเรื้อรังอื่น: <b>cryptococcus, carcinomatous, sarcoid</b>; เด็ก HIV ส่ง CrAg เสมอ"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ชุดนี้ไม่มีคีย์ แต่ข้อเดียวกันใน RoB คีย์ให้ <b>B และ D (yellow)</b> ทั้งคู่ถูกตามต้นฉบับ เว็บเปลี่ยน D เป็นน้ำใสเพื่อให้เหลือคำตอบเดียว",
variants=["เด็ก TBM วันที่ 3 ของยา Na 118 ชัก → <b>3% NaCl และหา SIADH กับ salt wasting</b>",
"เด็ก TBM เริ่มยา 6 สัปดาห์ ปวดหัวมากขึ้น มี tuberculoma ใหม่ → <b>paradoxical reaction ให้ steroid ต่อ/เพิ่ม</b>",
"เด็ก 10 ปี CSF OP 40 lymphocyte 30 CrAg บวก → <b>cryptococcal meningitis</b>",
"เด็กหาย TBM แล้ว ตามัวหลังกิน ethambutol → <b>หยุดยาและตรวจ optic neuritis</b>"],
mnemonic="<b>\"ช้า + ฐาน + โปรตีนพุ่ง + น้ำตาลร่วง = TBM\"</b>",
guide="WHO Consolidated Guidelines on TB, Module 5 (2022); Nelson Textbook of Pediatrics 22nd ed. (Tuberculosis; CNS infections)")

P[K(11)]=dict(
interp="เด็กชาย 3 ปี <b>AOM ได้ amoxicillin ขนาดมาตรฐาน 3 วันแล้วยังไข้ ปวดหู แก้วหูโป่ง</b> = <b>treatment failure ที่ 72 ชั่วโมง</b> — ถามยาขั้นถัดไป",
why="AOM เกิดจาก <b>S. pneumoniae, H. influenzae (NTHi) และ M. catarrhalis</b> เมื่อ amoxicillin ล้มเหลวใน 48–72 ชั่วโมง สาเหตุสำคัญคือ <b>NTHi/Moraxella ที่สร้าง β-lactamase</b> ซึ่งเพิ่มขนาด amoxicillin ก็ไม่ช่วย จึงเปลี่ยนเป็น <b>amoxicillin-clavulanate ขนาดสูง (amoxicillin 90 mg/kg/วัน)</b> clavulanate ยับยั้ง enzyme และ amoxicillin ขนาดสูงคุม pneumococcus ดื้อ ถ้ายังไม่ดีขึ้นใช้ ceftriaxone 3 วัน · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) โจทย์เดิมจดว่า <b>\"receive amoxicillin, does not get better\"</b> และช้อย Amoxi-clav",
wrong=dict(
A="High-dose amoxicillin แก้ได้เฉพาะ <b>pneumococcus ที่ดื้อผ่าน PBP</b> ไม่สู้ β-lactamase — จะถูกถ้าเป็นเด็ก 3 ปี AOM <b>ยังไม่เคยได้ยาใน 30 วัน</b> ไม่มีตาอักเสบเป็นหนอง",
C="Azithromycin <b>ดื้อสูงทั้ง pneumococcus และ H. influenzae</b> — จะถูกถ้าเป็นเด็ก AOM <b>แพ้ penicillin แบบ anaphylaxis</b> และใช้ cephalosporin ไม่ได้ โดยยอมรับว่าได้ผลน้อยกว่า",
D="ให้ยาเดิมต่อเมื่อครบ 72 ชั่วโมงและ<b>แก้วหูยังโป่ง</b>เสี่ยง mastoiditis — จะถูกถ้าเป็นเด็กได้ยา<b>เพียง 24 ชั่วโมง</b> ไข้เริ่มลดและปวดน้อยลง",
E="ยาหยอดหูเข้าไม่ถึงหูชั้นกลางเมื่อ<b>แก้วหูไม่ทะลุ</b> — จะถูกถ้าเป็นเด็ก<b>ใส่ท่อระบายหูแล้วมีหนองไหล</b> ไม่มีไข้ ใช้ ofloxacin หยอด"),
trap="เห็นว่าเดิมได้<b>ขนาดมาตรฐาน</b>จึงเลือกเพิ่มขนาดเป็น high-dose — เพิ่มขนาดไม่แก้ <b>β-lactamase</b> เมื่อล้มเหลวที่ 48–72 ชั่วโมงให้<b>เปลี่ยนชนิด</b> เป็น amoxicillin-clavulanate",
summary=["วินิจฉัย AOM: <b>แก้วหูโป่งปานกลาง–มาก หรือหนองไหลใหม่ หรือโป่งเล็กน้อย + ปวด &lt;48 ชม./แดงจัด</b>",
"ยาแรก: <b>amoxicillin 80–90 mg/kg/วัน</b>; ใช้ amox-clav ตั้งแต่แรกถ้าได้ยาใน 30 วันหรือตาแดงหนอง (NTHi)",
"ล้มเหลว 48–72 ชม.: <b>amox-clav 90 mg/kg/วัน → ceftriaxone 50 mg/kg 3 วัน → tympanocentesis</b>",
"Watchful waiting: <b>≥2 ปีไม่รุนแรง หรือ 6–23 เดือนเป็นข้างเดียวไม่รุนแรง</b>",
"ระยะเวลา: <b>&lt;2 ปีหรือรุนแรง 10 วัน · 2–5 ปี 7 วัน · ≥6 ปี 5–7 วัน</b>",
"น้ำค้างหลัง AOM (OME) หายเองใน 3 เดือน; <b>&gt;3 เดือน + ได้ยินลด → ใส่ท่อ</b>",
"แทรกซ้อน: <b>mastoiditis (ใบหูกาง บวมหลังหู), facial palsy, meningitis</b>"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ แต่ตรงกับ AAP 2013 ซึ่งยังเป็นฉบับที่ใช้ คำว่า <b>\"standard-dose\"</b> เว็บเติม บางคนจึงอยากเลือก A แต่ guideline ให้เปลี่ยนเป็น amox-clav",
variants=["เด็ก AOM ได้ amox-clav 3 วันยังไข้สูง → <b>ceftriaxone IM/IV วันละครั้ง 3 วัน</b>",
"เด็ก AOM ใบหูกาง หลังหูบวมแดงกดเจ็บ → <b>acute mastoiditis รับไว้ ให้ IV และ CT</b>",
"เด็ก 4 ปีหูอื้อ 4 เดือน แก้วหูมีน้ำ ไม่ปวด ได้ยินลด → <b>tympanostomy tube</b>",
"เด็ก 18 เดือน AOM ร่วมกับตาแดงมีหนอง → <b>amoxicillin-clavulanate ตั้งแต่แรก</b>"],
mnemonic="<b>\"Amoxy ไม่ดีใน 3 วัน → เติม Clav\"</b>",
guide="AAP Clinical Practice Guideline: Diagnosis and Management of Acute Otitis Media (2013); Nelson Textbook of Pediatrics 22nd ed. (Otitis media)")

P[K(12)]=dict(
interp="เด็ก 4 ปีปอดอักเสบ <b>S. pneumoniae ในเลือด วันต่อมาแน่นหน้าอกทันที ข้างขวาเสียงหายใจและ vocal resonance ลดลง แต่เคาะโปร่ง</b> — ถามภาวะแทรกซ้อน โดยใช้<b>ผลการเคาะ</b>ตัดสิน",
why="เสียงหายใจลดเกิดได้ทั้งจากลมและน้ำ แต่<b>ลมสะท้อนเสียงเคาะโปร่ง ส่วนน้ำหรือหนองเคาะทึบ</b> vocal resonance ลดทั้งคู่เพราะมีชั้นกั้นระหว่างปอดกับผนังอก การเคาะจึงเป็นตัวชี้ว่าเป็น <b>pneumothorax</b> ปอดอักเสบ pneumococcus โดยเฉพาะ serotype 3 และ 19A ทำให้เกิด <b>necrotizing pneumonia</b> เนื้อปอดแตกเข้าช่องเยื่อหุ้มปอดได้ ให้ O2 ประเมิน tension และใส่ ICD ถ้าใหญ่หรือมีอาการ · ไฟล์ไม่มีคีย์ (คอลัมน์ Key ว่าง) จดว่า <b>\"decrease vocal resonance ... resonance on percussion\"</b>",
wrong=dict(
B="Empyema คือหนอง จึง<b>เคาะทึบ</b>และไข้ไม่ลงหลายวัน ไม่ใช่แน่นทันที — จะถูกถ้าเป็นเด็ก 4 ปี pneumococcal pneumonia <b>ไข้วันที่ 7 เคาะทึบ</b> เจาะได้หนอง pH 6.9",
C="Atelectasis <b>เคาะทึบ</b>และหลอดลมถูกดึงเข้าหาข้างที่เป็น — จะถูกถ้าเป็นเด็กหลังผ่าตัดช่องท้อง 1 วัน <b>เสียงปอดล่างลด เคาะทึบ</b> ดีขึ้นเมื่อฝึกหายใจ",
D="Parapneumonic effusion เสียงลดและ resonance ลดเหมือนกัน แต่<b>เคาะทึบ</b> — จะถูกถ้าเป็นเด็กคนเดิมที่<b>เคาะทึบถึงกลางปอด</b> decubitus เห็นน้ำไหล",
E="Lobar consolidation <b>เคาะทึบแต่ vocal resonance เพิ่ม</b> มี bronchial breath sound — จะถูกถ้าเป็นเด็ก 5 ปีไข้ ไอ <b>ได้ยิน egophony ที่ปอดขวาล่าง</b>"),
trap="เห็นปอดอักเสบ pneumococcus แล้วตอบ <b>empyema/effusion</b> เพราะเป็นภาวะแทรกซ้อนที่คุ้นที่สุด — ให้ไล่ <b>เคาะก่อน</b>: <b>โปร่ง = ลมเท่านั้น</b> ทุกช้อยที่เหลือเคาะทึบหมด",
summary=["<b>เสียงลด + เคาะโปร่ง + VR ลด = pneumothorax</b>",
"<b>เสียงลด + เคาะทึบ + VR ลด = effusion/empyema</b>; ดัน mediastinum ออกถ้ามาก",
"<b>Bronchial + เคาะทึบ + VR เพิ่ม = consolidation</b> มี crackles และ egophony",
"<b>เสียงลด + เคาะทึบ + หลอดลมเข้าหา = atelectasis</b> จากเสมหะหรือสิ่งแปลกปลอม",
"Pneumothorax เล็กและไม่มีอาการ: <b>O2 และเฝ้าดู</b>; ใหญ่ หอบ หรือ secondary → <b>ICD</b>",
"Ultrasound: <b>ไม่มี lung sliding, barcode sign, lung point</b> เร็วและไวกว่าภาพนอน",
"Pneumococcus รุนแรง: <b>empyema, necrotizing pneumonia, HUS, meningitis</b>; ป้องกันด้วย PCV"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ไฟล์ไม่มีคีย์ คำบรรยายเสียงเคาะในต้นฉบับสับสนเล็กน้อย (\"auscultation reveal resonance on percussion\") แต่ความหมายคือ<b>เคาะโปร่ง</b> ซึ่งเหลือคำตอบเดียว",
variants=["เด็กคนเดิมความดัน 60/30 หลอดลมเอียงซ้าย → <b>needle decompression ก่อนถ่ายภาพ</b>",
"เด็ก pneumococcal pneumonia ซีด ปัสสาวะน้อย เกล็ดเลือด 30,000 → <b>pneumococcal HUS</b>",
"เด็กใส่ ICD แล้วลมยังรั่วเกิน 7 วัน → <b>bronchopleural fistula ปรึกษาศัลยกรรม</b>",
"เด็ก 4 ปีเคาะทึบ VR เพิ่ม มี bronchial breath sound → <b>lobar consolidation</b>"],
mnemonic="<b>\"โปร่ง = ลม · ทึบ+VR ลด = น้ำ · ทึบ+VR เพิ่ม = เนื้อปอดแข็ง\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Pneumothorax; Community-acquired pneumonia); IDSA/PIDS CAP Guideline Update (2026)")
ap=mkap(P,K)
ap(2,'interp',0,'ของ plexus');ap(2,'summary',2,'ร่วม');ap(2,'summary',3,' หรือคลอดท่าก้นที่ดึงแขน');ap(2,'summary',6,' เพราะเส้นประสาทขาดมักไม่ฟื้นเอง')
ap(3,'trap',0,'เพิ่ม');ap(3,'variants',1,'ก่อนคิดถึง AKI อื่น')
ap(4,'summary',3,' จึงแปลผลลบด้วยความระวัง');ap(4,'summary',0,' ที่ลำไส้เล็กด้วย')
ap(5,'summary',3,'ภายในไม่กี่เดือน');ap(5,'summary',5,'หรือโรคกระดูกอื่น');ap(5,'variants',1,' ราว 2–4 สัปดาห์')
ap(6,'summary',6,'ก่อนอายุ 6 เดือน');ap(6,'variants',0,'และส่งต่อผู้ชำนาญ');ap(6,'variants',1,' แล้ววางแผน laser');ap(6,'variants',2,' หา hepatic hemangioma')
ap(7,'interp',0,'ในบริเวณนั้น');ap(7,'variants',2,' ไม่ใช่แผลจากการคลอด')
ap(11,'summary',5,'หู');ap(11,'summary',2,' เพื่อเพาะเชื้อ');ap(11,'variants',2,' และตรวจการได้ยิน')
ap(12,'summary',0,' เกิดขึ้นทันที เจ็บแปลบ');ap(12,'summary',1,' ไข้มักยังไม่ลง');ap(12,'summary',5,' ในมือผู้ชำนาญ');ap(12,'summary',6,' ตามวัย')
save(P,'data_ped','zq78D_01')
