from _save import save,mkap
P={}
K=lambda n:f'MDCU77|RoA|{n}'
P[K(60)]=dict(
interp="ทารก late preterm 7 วัน<b>อาเจียน ถ่ายเป็นเลือด ท้องกดเจ็บผิวแดง ภาพรังสีกระเพาะกับ duodenum โป่ง ลมส่วนปลายน้อย ไม่มี pneumatosis</b> — ถามว่าเป็น<b>ลำไส้บิดขั้วหรือ NEC</b>",
why="Malrotation ทำให้ mesentery ฐานแคบ midgut จึงหมุนรอบ SMA ได้ จุดบิดกดที่ <b>duodenum ส่วนที่ 2–3 ลมจึงค้างเหนือจุดนั้นและส่วนปลายแทบไม่มีลม</b> ขณะเดียวกันเลือดดำและแดงถูกบีบ เยื่อบุตาย<b>ถ่ายเป็นเลือด</b> ผนังท้องแดงแปลว่าเริ่มเนื้อตายหรือเยื่อบุช่องท้องอักเสบ จึงต้อง<b>ผ่าตัดทันที</b> NEC มักเห็น pneumatosis และลำไส้โป่งทั่วท้อง · ตรงคีย์ในไฟล์ตอบ B แม้คีย์ให้เหตุผลจาก <b>non-bilious vomiting ว่ารอยโรคอยู่เหนือ ampulla</b> ซึ่งไม่ใช่ลักษณะปกติของ volvulus",
wrong=dict(
A="NEC เข้าได้กับ late preterm ถ่ายเป็นเลือดและท้องแดง แต่ภาพควรมี <b>pneumatosis, portal venous gas หรือลำไส้โป่งหลายห่วง</b> — จะถูกถ้าเป็นทารก 29 สัปดาห์ อายุ 3 สัปดาห์ <b>รับนมไม่ได้ เห็นลมในผนังลำไส้</b>",
C="Pyloric stenosis อาเจียนพุ่งไม่มีน้ำดี <b>ไม่ถ่ายเป็นเลือด ท้องไม่กดเจ็บ</b> — จะถูกถ้าเป็นทารกชาย 4 สัปดาห์ <b>หิวหลังอาเจียน Cl ต่ำ HCO3 สูง</b> ultrasound pylorus หนา 4 mm",
D="Jejunal atresia แสดงตั้งแต่<b>วันแรก เห็น air-fluid 3–4 ระดับ</b> ไม่ขาดเลือดฉับพลันที่ 7 วัน — จะถูกถ้าเป็นทารก 1 วัน <b>อาเจียนเขียว ลำไส้โป่ง 3 ฟอง</b> ไม่มีลมปลาย",
E="Hirschsprung เป็นการอุดกั้น<b>ส่วนปลาย ลำไส้โป่งทั้งท้อง</b> ขี้เทาออกช้า — จะถูกถ้าเป็นทารก 7 วัน <b>ยังไม่เคยถ่ายเอง</b> PR แล้วลมและขี้เทาพุ่ง"),
trap="เห็น <b>late preterm + ถ่ายเป็นเลือด + ท้องแดง</b>แล้วเลือก NEC — ให้กลับไปดู<b>ภาพรังสี</b>: <b>โป่งแค่กระเพาะกับ duodenum + ลมปลายน้อย + ไม่มี pneumatosis = volvulus</b> และพลาดแล้วเสียลำไส้ทั้งท่อน",
summary=["Midgut volvulus: <b>อาเจียน (มักเขียว) + ถ่ายเป็นเลือด + ซึม/ช็อกเร็ว</b> ครึ่งหนึ่งเกิดในเดือนแรก",
"ภาพธรรมดา: <b>gastroduodenal distension ลมปลายน้อย</b> หรือดูปกติก็ได้ จึงตัดโรคไม่ได้",
"คงที่: <b>UGI series เห็น DJ flexure ผิดที่/corkscrew</b> หรือ ultrasound whirlpool; ไม่คงที่: <b>ผ่าตัดเลย</b>",
"NEC (Bell): <b>I สงสัย · II pneumatosis/portal gas · III ช็อกหรือทะลุ</b> เสี่ยงใน preterm กินนมผสม",
"NEC รักษา: <b>NPO 7–14 วัน + OG + antibiotic ครอบ gram-negative/anaerobe</b> ผ่าเมื่อทะลุหรือเนื้อตาย",
"ผนังท้องแดงในทารก = <b>เยื่อบุช่องท้องอักเสบหรือลำไส้ตาย</b> เป็นสัญญาณผ่าตัดทั้งสองโรค",
"Ladd procedure: <b>คลายบิดทวนเข็มนาฬิกา ตัด Ladd bands ขยายฐาน mesentery ตัดไส้ติ่ง</b>"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจปานกลาง</b> — ตัดสินจากภาพเป็นหลัก แต่ต้นฉบับบอก <b>non-bilious vomiting</b> ซึ่งขัดกับ volvulus ที่บิดใต้ ampulla และ late preterm ท้องแดงก็เข้ากับ NEC ได้ คำบรรยายภาพเว็บเติมเพื่อให้เหลือข้อเดียว",
variants=["ทารก 30 สัปดาห์ อายุ 14 วัน ท้องอืด ภาพมีลมในผนังลำไส้และ portal vein → <b>NEC stage II งดนมและ antibiotic</b>",
"ทารก 7 วันอาเจียนเขียว BP ตก ท้องแข็ง ภาพลมปลายน้อย → <b>เปิดช่องท้องฉุกเฉินไม่รอ UGI</b>",
"NEC ระหว่างรักษาเห็น free air ใต้กะบังลม → <b>ผ่าตัด หรือ peritoneal drain ถ้าตัวเล็กมาก</b>",
"ทารกหลังตัดลำไส้เหลือ 25 cm ถ่ายเหลวเรื้อรัง → <b>short bowel syndrome ให้ PN และเริ่มนมทีละน้อย</b>"],
mnemonic="<b>\"โป่งบน แห้งล่าง ถ่ายเลือด = บิด · ลมในผนัง = NEC\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (Malrotation; Necrotizing enterocolitis); Holcomb and Ashcraft's Pediatric Surgery 7th ed. (2020)")

P[K(61)]=dict(
interp="ทารก 3 วัน<b>ยังไม่ถ่ายขี้เทาแต่ปัสสาวะปกติ ท้องอืด PR แล้วขี้เทาพุ่งออกแรง</b> พร้อมภาพรังสีช่องท้อง — ถามสาเหตุของ<b>ลำไส้อุดกั้นส่วนปลาย</b>",
why="Neural crest เคลื่อนลงไปไม่ถึงปลายลำไส้ จึงไม่มี ganglion cell ใน <b>Meissner และ Auerbach plexus</b> ส่วนนั้นหดค้าง คลายตัวไม่ได้ ลำไส้เหนือขึ้นไปจึงโป่ง เมื่อสอดนิ้วผ่านจุดที่ตีบ แรงดันที่ค้างถูกปล่อย ขี้เทาและลมจึง<b>พุ่งออก (squirt/blast sign)</b> ซึ่งไม่พบใน atresia หรือ meconium ileus ยืนยันด้วย <b>rectal suction biopsy</b> ราว 80% เป็นแบบ rectosigmoid · ตรงคีย์ในไฟล์ตอบ A โดยโจทย์เดิมจดว่า <b>\"PR เจอ expulsive ของ meconium\"</b>",
wrong=dict(
B="Jejunal atresia ตันสูงกว่า <b>อาเจียนเขียวตั้งแต่วันแรก</b> PR ไม่มีขี้เทาพุ่ง — จะถูกถ้าเป็นทารก 1 วัน <b>อาเจียนเขียว ภาพมีฟองลมใหญ่ 3 ฟอง</b> ไม่มีลมในอุ้งเชิงกราน",
C="Meconium plug เป็นก้อนขี้เทาอุดลำไส้ใหญ่ปลาย <b>ถ่ายออกแล้วหายเลย</b> — จะถูกถ้าเป็นลูกแม่เบาหวาน <b>หลัง contrast enema ถ่ายเป็นแท่งขาว-เขียว</b> แล้วท้องยุบไม่กลับมาอืด",
D="Meconium ileus ขี้เทาเหนียวอุด ileum <b>PR ได้มูกขาวแห้ง</b> เป็น cystic fibrosis — จะถูกถ้าเป็นทารก 2 วัน <b>ภาพ soap-bubble RLQ</b> contrast enema เห็น microcolon",
E="Ileal atresia อุดกั้นสมบูรณ์ <b>ไม่มีขี้เทาพุ่งหลัง PR</b> และ microcolon — จะถูกถ้าเป็นทารก 2 วัน <b>ลำไส้เล็กโป่งหลายห่วง ท้องอืดมาก</b> contrast ไหลไม่ถึงส่วนโป่ง"),
trap="ทุกช้อยทำให้<b>ไม่ถ่ายขี้เทา</b>เหมือนกันหมด จึงเลือกตามชื่อที่มีคำว่า meconium — ตัวแยกมีแค่ผล <b>PR: พุ่งออก = Hirschsprung</b> · มูกแห้ง/ว่าง = meconium ileus หรือ atresia · ออกเป็นก้อนแล้วหาย = plug",
summary=["Hirschsprung: <b>1 ใน 5,000 ชายมากกว่าหญิงราว 4 เท่า</b> สัมพันธ์กับ Down และ RET",
"อุดกั้นส่วนปลายในทารก: <b>Hirschsprung · meconium ileus · meconium plug · ileal atresia · anorectal malformation</b>",
"Contrast enema: <b>transition zone · rectosigmoid ratio &lt;1 · contrast ค้าง 24 ชั่วโมง</b> ห้ามสวนล้างก่อนทำ",
"Biopsy: <b>ไม่พบ ganglion cell เส้นประสาทหนา calretinin ลบ AChE เพิ่ม</b> เป็นมาตรฐานยืนยัน",
"ระหว่างรอ: <b>OG decompression + rectal irrigation NSS 10–20 mL/kg</b> เฝ้า enterocolitis",
"ผ่าตัด: <b>transanal pull-through (Soave, Swenson, Duhamel)</b> ครั้งเดียวได้ถ้าแข็งแรงและลำไส้ไม่โป่งมาก",
"Meconium ileus ไม่ซับซ้อน: <b>Gastrografin enema</b> และส่ง sweat test/CFTR"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ผล PR ที่ขี้เทาพุ่งออกจำเพาะกับ Hirschsprung มากที่สุดในช้อย ข้อมูลว่า<b>ปัสสาวะปกติ</b>ใส่มาเพื่อตัดภาวะขาดน้ำและโรคทางเดินปัสสาวะ ภาพรังสีช่วยยืนยันว่าอุดกั้นส่วนปลาย",
variants=["ทารก 3 วัน contrast enema เห็นลำไส้ตรงแคบกว่า sigmoid → <b>rectal suction biopsy ยืนยัน</b>",
"ทารกเดิมอายุ 3 สัปดาห์ ไข้ ท้องอืด ถ่ายพุ่งเหม็น → <b>HAEC ให้ metronidazole และ rectal irrigation</b>",
"ทารก contrast enema แล้วถ่ายก้อนเทาขาว ท้องยุบ → <b>meconium plug ติดตามและตัด Hirschsprung/CF</b>",
"เด็ก 5 ปีท้องผูกตั้งแต่เกิด ampulla ว่าง ไม่เคย soiling → <b>short-segment Hirschsprung ทำ biopsy</b>"],
mnemonic="<b>\"ถอนนิ้วแล้วพุ่ง = ไม่มี Ganglion\"</b>",
guide="ERNICA Guidelines for Rectosigmoid Hirschsprung Disease (2020); Nelson Textbook of Pediatrics 22nd ed. (Hirschsprung disease)")

P[K(62)]=dict(
interp="ทารกชาย 2 วัน<b>ไม่ปัสสาวะตั้งแต่เกิด และคลำก้อนโป่งเหนือหัวหน่าว</b> = <b>กระเพาะปัสสาวะโป่งจากทางออกอุดกั้น</b> คิดถึง posterior urethral valves — ถามว่าควร<b>ระบายหรือส่งภาพก่อน</b>",
why="ก้อนเหนือหัวหน่าวบอกว่า<b>ไตสร้างปัสสาวะได้แต่ออกไม่ได้</b> แรงดันย้อนขึ้นไตทุกชั่วโมง ในทารกชายสาเหตุที่ต้องคิดก่อนคือ <b>posterior urethral valves</b> การสวนด้วยสายเล็กไม่มี balloon (feeding tube 5–8 Fr) จึงเป็นทั้ง<b>การรักษาและช่วยวินิจฉัย</b> แล้วทำ ultrasound KUB ตามทันที จากนั้น VCUG และ valve ablation · คีย์ในไฟล์ตอบ <b>B (USG kidney ureter bladder)</b> แต่คำตอบบนเว็บเป็น A เพราะโจทย์บอกชัดว่ากระเพาะปัสสาวะโป่งแล้ว",
wrong=dict(
B="Ultrasound จำเป็นเพื่อดู <b>hydronephrosis ผนังกระเพาะหนา และ keyhole sign</b> แต่ไม่ลดแรงดัน จึงทำทันทีหลังระบาย — จะถูกถ้าเป็นทารก 2 วันไม่ปัสสาวะที่<b>คลำกระเพาะปัสสาวะไม่ได้</b> ต้องแยกว่าไตไม่ผลิตหรือตัน",
C="Suprapubic aspiration ใช้<b>เก็บปัสสาวะเพาะเชื้อ หรือระบายเมื่อสวนไม่ผ่าน</b> — จะถูกถ้าเป็นทารกชายรายเดิมที่<b>ลองสวนโดยผู้ชำนาญแล้วไม่ผ่าน valve</b>",
D="Furosemide เพิ่มปัสสาวะเหนือจุดตัน ทำให้ <b>hydronephrosis แย่ลง</b> — จะถูกถ้าเป็นทารก AKI หลังขาดออกซิเจนที่<b>บวมน้ำ</b> และตัดการอุดกั้นแล้ว",
E="รอดูอีก 24 ชั่วโมงใช้ไม่ได้เมื่อ<b>เกิน 48 ชั่วโมงและกระเพาะปัสสาวะโป่ง</b> — จะถูกถ้าเป็นทารก <b>อายุ 14 ชั่วโมง</b> ตรวจปกติ ท้องไม่มีก้อน กินนมได้"),
trap="จำว่า <b>ultrasound เป็นการตรวจแรกของ PUV</b> จึงเลือก B เหมือนคีย์ — เป็นความจริงเมื่อถามการ<b>ตรวจ</b> แต่คำถามคือ <b>\"ทำอะไรต่อ\"</b> กับทารกที่<b>กระเพาะโป่งอยู่ตรงหน้า = ระบายก่อน</b>",
summary=["ปัสสาวะครั้งแรก: <b>เกือบทุกคนภายใน 24 ชั่วโมง</b>; เกิน 48 ชั่วโมงถือว่าผิดปกติ ต้องหาสาเหตุ",
"แยกสองทาง: <b>กระเพาะโป่ง = ตัน/neurogenic · กระเพาะว่าง = ขาดน้ำ AKI หรือไม่มีไต</b>",
"PUV: เฉพาะเด็กชาย <b>ผนังกระเพาะหนา trabeculation hydroureteronephrosis สองข้าง keyhole sign</b>",
"ใช้<b>สายไม่มี balloon</b> เพราะ balloon กระตุ้นกระเพาะหดเกร็งจนอุดรูท่อไต",
"หลังระบายเฝ้า <b>post-obstructive diuresis Na/HCO3 เสีย</b> ทดแทนน้ำตามปัสสาวะ",
"ยืนยันด้วย <b>VCUG เห็น posterior urethra โป่ง</b> แล้วส่องกล้องตัดลิ้น; ให้ prophylactic antibiotic",
"ระยะยาว: <b>CKD ราวหนึ่งในสาม กระเพาะบีบตัวผิดปกติ (valve bladder) VUR</b> ต้องติดตามตลอด"],
opinion="ไม่ตรงกับคีย์ B — เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลาง</b> เพราะทารกอุดกั้นชัดต้องลดแรงดันทันที แต่ถ้าผู้ออกข้อสอบเน้น<b>ยืนยันว่าก้อนคือกระเพาะปัสสาวะจริงก่อนสวน</b> B ก็มีเหตุผล ในชีวิตจริงใช้ ultrasound ข้างเตียงแล้วสวนต่อได้ในไม่กี่นาที",
variants=["ทารกชายสวนแล้วได้ปัสสาวะ 90 mL ขั้นต่อไป → <b>ultrasound KUB ตามด้วย VCUG</b>",
"ทารกหญิง 2 วันไม่ปัสสาวะ มีก้อนที่ introitus โป่งตอนร้อง → <b>ectopic ureterocele หรือ hydrocolpos ทำ ultrasound</b>",
"ทารกชาย PUV Cr 3 K 6.9 ยังไม่ได้ผ่าตัด → <b>คงสายสวน แก้เกลือแร่ก่อน valve ablation</b>",
"ทารกหน้าท้องย่น อัณฑะไม่ลง กระเพาะปัสสาวะใหญ่ → <b>prune belly syndrome</b>"],
mnemonic="<b>\"โป่งแล้วระบาย ระบายแล้วค่อยถ่ายภาพ\"</b>",
guide="EAU/ESPU Guidelines on Paediatric Urology (Posterior urethral valves); Nelson Textbook of Pediatrics 22nd ed. (Obstruction of the urinary tract)")

P[K(63)]=dict(
interp="ทารก 3 เดือน<b>inspiratory stridor ตั้งแต่เกิด ดีขึ้นเมื่อนอนคว่ำ แย่ลงเมื่อนอนหงายหรือร้อง กินได้ น้ำหนักดี ไม่เขียว</b> = <b>laryngomalacia แบบไม่รุนแรง</b> — ถามการดูแลขั้นถัดไป",
why="Laryngomalacia เป็นสาเหตุ stridor ที่พบบ่อยสุดในทารก เนื้อเยื่อเหนือกล่องเสียง (epiglottis, arytenoid) <b>อ่อนจึงถูกดูดเข้าขณะหายใจเข้า</b> นอนหงายหรือร้องยิ่งยุบมาก นอนคว่ำลิ้นและ epiglottis ตกไปข้างหน้าจึงดีขึ้น เสียงดังสุดที่ <b>4–8 เดือนและหายเองราว 12–24 เดือน</b> เมื่อไม่มีเขียว หยุดหายใจ หรือโตช้า จึง<b>ให้ความมั่นใจ นัดติดตามน้ำหนัก และคุม reflux</b> · ตรงคีย์ในไฟล์ตอบ A แม้ต้นฉบับมีคำว่า <b>\"hoarseness\"</b> ซึ่งเว็บไม่ใส่เพราะเป็นข้อบ่งชี้ให้ส่องกล้อง",
wrong=dict(
B="Laryngoscopy/bronchoscopy ใช้เมื่อ<b>รุนแรงหรือไม่เข้าแบบ</b> — จะถูกถ้าเป็นทารก 3 เดือน stridor ร่วม<b>เสียงแหบ เขียวตอนกินนม น้ำหนักไม่ขึ้น</b> หรือเป็น biphasic",
C="Supraglottoplasty ใช้ในรายรุนแรงราว 10–20% — จะถูกถ้าเป็นทารก laryngomalacia ที่ยืนยันแล้ว <b>หยุดหายใจ โตช้า อกบุ๋มมาก</b> หรือมี cor pulmonale",
D="CT ช่วยเมื่อสงสัย<b>หลอดเลือดรัดหลอดลมหรือก้อน</b> — จะถูกถ้าเป็นทารก <b>biphasic stridor ไม่เปลี่ยนตามท่า กลืนลำบาก</b> barium เห็นรอยกดหลอดอาหาร (vascular ring)",
E="ICS ไม่มีผลเพราะเป็น<b>ปัญหาโครงสร้างเหนือกล่องเสียง</b> ไม่ใช่หลอดลมอักเสบ — จะถูกถ้าเป็นเด็ก 3 ปี <b>expiratory wheeze ซ้ำ ๆ แม้ไม่เป็นหวัด</b> มี eczema"),
trap="ได้ยินว่า<b>ทารกมี stridor ตั้งแต่เกิด</b>แล้วรู้สึกว่าต้องส่องกล้องทุกราย — ให้หา <b>red flag ก่อน: เขียว หยุดหายใจ กินลำบาก โตช้า เสียงแหบ biphasic</b> ไม่มีเลย + <b>เปลี่ยนตามท่า</b> = ติดตามได้",
summary=["Laryngomalacia: <b>เริ่มใน 2–4 สัปดาห์แรก inspiratory stridor เปลี่ยนตามท่า เสียงร้องปกติ</b>",
"ส่องกล้องเมื่อ: <b>เขียว apnea กินลำบาก FTT เสียงแหบ biphasic/expiratory หรือไม่ดีขึ้นตามวัย</b>",
"จังหวะเสียงบอกตำแหน่ง: <b>inspiratory = เหนือเส้นเสียง · biphasic = subglottis · expiratory = หลอดลมในอก</b>",
"เสียงแหบ/ร้องเบา = <b>vocal cord paralysis, web, papilloma</b> ไม่ใช่ laryngomalacia",
"Subglottic hemangioma: <b>stridor biphasic เริ่ม 1–3 เดือน มี hemangioma ที่คาง</b> → propranolol",
"GERD พบร่วมบ่อย: <b>อุ้มตั้งหลังนม ให้มื้อเล็ก</b> พิจารณายาลดกรดถ้ามีอาการ",
"ทารกยังต้อง<b>นอนหงายตอนหลับ</b>เพื่อลด SIDS แม้ stridor ดีขึ้นเมื่อคว่ำ"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b>ตามโจทย์บนเว็บ — แต่ต้นฉบับมี <b>hoarseness</b> ซึ่งทำให้ควรส่อง flexible laryngoscopy มากขึ้น ถ้าข้อสอบจริงมีคำนี้และถามว่าควรยืนยันอะไร B ก็น่าเลือก โดยเฉพาะในโรงพยาบาลที่ส่องข้างเตียงได้",
variants=["ทารก 5 เดือน laryngomalacia น้ำหนักตกเส้น อกบุ๋มลึก → <b>ส่องกล้องและ supraglottoplasty</b>",
"ทารก 2 เดือน biphasic stridor มีปื้นแดงนูนที่คาง → <b>subglottic hemangioma ให้ propranolol</b>",
"ทารกหลังผ่าตัด PDA ร้องเสียงแหบ สำลักนม → <b>left vocal cord paralysis</b>",
"เด็ก 18 เดือนไอเสียงก้อง stridor หลังหวัด 2 วัน → <b>croup ให้ dexamethasone</b>"],
mnemonic="<b>\"คว่ำดี หงายดัง โตดี = Laryngomalacia รอได้\"</b>",
guide="International Pediatric ORL Group (IPOG) Laryngomalacia Consensus (2016); Nelson Textbook of Pediatrics 22nd ed. (Laryngomalacia)")

P[K(64)]=dict(
interp="เด็กชาย 3 ปี<b>ตัวเหลือง ปัสสาวะเข้มหลังเป็นไข้</b> พร้อมภาพ PBS ที่พบ<b>เซลล์ Hb หดชิดข้างเดียวและ blister cell</b> = hemolysis จาก oxidative stress — ถามการตรวจยืนยัน",
why="ไข้/ติดเชื้อทำให้เกิดอนุมูลอิสระ เม็ดเลือดแดงที่ขาด <b>G6PD สร้าง NADPH ไม่พอ</b> glutathione จึงถูกใช้หมด Hb ตกตะกอนเป็น Heinz body ม้ามกัดออกเกิด <b>bite cell และ blister cell</b> ส่วน Hb ที่เหลือหดไปข้างหนึ่งเรียก <b>eccentrocyte/contracted cell</b> จึงยืนยันด้วย<b>วัดระดับ G6PD activity</b> แต่ถ้าตรวจตอนแตกเฉียบพลันอาจปกติลวง ต้องตรวจซ้ำใน 2–3 เดือน · ตรงคีย์ในไฟล์ตอบ A โดยคีย์อ่านภาพว่า <b>Hb contracted cells, blister cells</b>",
wrong=dict(
B="Hb electrophoresis วินิจฉัย <b>thalassemia/hemoglobinopathy</b> ซึ่ง PBS เป็น hypochromic microcytic กับ target cell — จะถูกถ้าเป็นเด็ก 3 ปี <b>ซีดเรื้อรัง MCV 60 ม้ามโต</b> หน้า thalassemia",
C="Direct Coombs ใช้ยืนยัน <b>AIHA</b> ซึ่ง PBS เป็น microspherocyte และเม็ดเลือดเกาะกลุ่ม — จะถูกถ้าเป็นเด็กชาย 3 ปีซีดเร็วหลังหวัด <b>PBS มี spherocyte กับ agglutination</b>",
D="Osmotic fragility ตรวจ <b>hereditary spherocytosis</b> (ปัจจุบันใช้ EMA binding แทน) — จะถูกถ้าเป็นเด็กที่ <b>PBS มี spherocyte DAT ลบ</b> พ่อเคยตัดม้ามหรือมีนิ่วถุงน้ำดี",
E="Bone marrow จำเป็นเมื่อสงสัย<b>ไขกระดูกล้มเหลวหรือ leukemia</b> ไม่ใช่เม็ดเลือดแดงแตก — จะถูกถ้าเป็นเด็กซีด <b>เกล็ดเลือดต่ำ มี blast ใน PBS</b> และปวดกระดูก"),
trap="เห็นซีดเหลืองในเด็กไทยแล้วเลือก <b>Hb electrophoresis</b> เพราะ thalassemia พบบ่อย — ให้ใช้<b>ภาพ PBS เลือกการตรวจ</b>: <b>bite/blister = G6PD · spherocyte เกาะกลุ่ม = Coombs · target cell = Hb typing</b>",
summary=["จับคู่ PBS: <b>blister/bite → G6PD · spherocyte+DAT → AIHA · schistocyte → HUS/TTP · target → thalassemia</b>",
"Acute hemolysis: <b>เริ่ม 1–3 วันหลังสิ่งกระตุ้น Hb ต่ำสุดวันที่ 3–5</b> retic ขึ้นราววันที่ 5",
"ตรวจร่วม: <b>UA dipstick blood บวกแต่ RBC น้อย · LDH สูง · haptoglobin ต่ำ · Heinz body</b>",
"G6PD activity <b>ปกติลวงช่วงแตกหรือหลังได้เลือด</b> → ตรวจซ้ำหลังหาย 2–3 เดือน",
"ให้เลือดเมื่อ <b>Hb &lt;7 หรือ &lt;9 แต่ยังแตกต่อ (hemoglobinuria)</b> และดื่ม/ให้น้ำรักษาไต",
"เลี่ยง: <b>ถั่วปากอ้า ลูกเหม็น primaquine dapsone nitrofurantoin rasburicase methylene blue</b>",
"ให้บัตรประจำตัว สอนสังเกต <b>ปัสสาวะสีโคล่า</b> และตรวจพี่น้องชาย/แม่เป็นพาหะ"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ภาพ blister cell จำเพาะต่อ G6PD และเป็นเด็กชาย จุดที่ข้อสอบชอบถามต่อคือ<b>ผลระดับ enzyme วันนี้อาจปกติ</b> การวินิจฉัยช่วงแรกจึงใช้อาการกับ smear ก่อน",
variants=["เด็กเดิมผล G6PD วันแรกปกติ ทำอย่างไร → <b>รักษาแบบ G6PD deficiency และตรวจซ้ำ 2–3 เดือน</b>",
"เด็กซีดเฉียบพลัน PBS spherocyte เม็ดเลือดเกาะกลุ่ม → <b>direct antiglobulin test</b>",
"เด็กซีด ไตวาย PBS schistocyte เกล็ดเลือดต่ำ → <b>HUS ตรวจ Shiga toxin</b>",
"พี่ชาย 8 ปีไม่มีอาการ จะเดินทางไปแอฟริกาต้องใช้ยามาลาเรีย → <b>ตรวจ G6PD ก่อนให้ primaquine/tafenoquine</b>"],
mnemonic="<b>\"Bite & Blister = Broken by oxidant = G6PD\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. (G6PD deficiency); WHO Guide to G6PD Deficiency Rapid Diagnostic Testing (2018)")

P[K(65)]=dict(
interp="พ่อแม่ของเด็ก 7 ปี<b>เพิ่งได้ยินว่าลูกเป็น leukemia ตกใจมากและปฏิเสธการรักษา</b> — ถามขั้นต่อไปของการสื่อสาร ซึ่งต้องรู้ว่าตอนนี้อยู่<b>ขั้นไหนของ SPIKES</b>",
why="หลังแจ้งข่าว (Knowledge) ขั้นถัดไปใน SPIKES คือ <b>E = Emotion</b> ขณะช็อก สมองรับข้อมูลใหม่ได้น้อยมาก การให้สถิติหรือทางเลือกทันทีจึงไม่เข้าหู ต้อง<b>หยุด ฟัง ตั้งชื่ออารมณ์ และถามเปิดว่ากังวลเรื่องอะไรที่สุด</b> มักพบเหตุผลที่แก้ได้ เช่น กลัวลูกทรมาน เคยเห็นญาติเสียชีวิตจากเคมี หรือค่าใช้จ่าย จากนั้นจึงวางแผน (Strategy) และนัดคุยซ้ำใน 24–48 ชั่วโมง เพราะ ALL ต้องเริ่มยาเร็ว · ตรงคีย์ในไฟล์ตอบ A ซึ่งคีย์อ้าง <b>SPIKES</b>",
wrong=dict(
B="เด็ก 7 ปียังตัดสินใจแทนพ่อแม่ไม่ได้ การให้<b>ต่อรองกับพ่อแม่เป็นภาระเกินวัย</b> — จะถูกถ้าเป็นวัยรุ่น 16 ปีที่<b>เข้าใจโรคดีและอยากมีส่วนในแผนการรักษา</b> โดยแพทย์เป็นผู้ประสาน",
C="ให้ข้อมูลเป็นขั้นที่ต้องทำแต่<b>หลังอารมณ์สงบแล้ว</b> — จะถูกถ้าเป็นพ่อแม่ที่กลับมาวันรุ่งขึ้น <b>สงบแล้วถามว่า \"มีวิธีรักษาอะไรบ้าง\"</b>",
D="ศาลหรือคุ้มครองเด็กเป็น<b>ทางสุดท้าย</b>เมื่อคุยหลายรอบแล้วยังปฏิเสธการรักษาที่ช่วยชีวิต — จะถูกถ้าเป็นเด็ก ALL <b>กำลังเข้าสู่ภาวะอันตราย พ่อแม่ปฏิเสธซ้ำหลังปรึกษา ethics</b>",
E="ยอมให้กลับบ้านทันทีขัดกับ<b>ประโยชน์สูงสุดของเด็ก</b> เพราะ ALL รักษาหายได้เป็นส่วนใหญ่ — <b>ไม่มีสถานการณ์ใดที่จำหน่ายเด็ก leukemia ใหม่โดยไม่สำรวจเหตุผลและวางแผนติดตาม</b>"),
trap="ข้อมูลว่า <b>\"รักษาหายได้ราว 90%\"</b> ดูน่าจะเปลี่ยนใจพ่อแม่ได้ จึงเลือก C — แต่คำใบ้คือ <b>shocked</b>: เมื่อเห็นอารมณ์ในโจทย์ <b>คำตอบแรกคือรับอารมณ์ ไม่ใช่ให้ข้อมูล</b>",
summary=["SPIKES: <b>Setting · Perception · Invitation · Knowledge · Emotion · Strategy/Summary</b>",
"รับอารมณ์ด้วย <b>EVE: Explore – Validate – Empathize</b> และเว้นความเงียบให้ร้องไห้ได้",
"ประโยคที่ใช้ได้: <b>\"ฟังแล้วคงตกใจมาก ตอนนี้กังวลเรื่องไหนที่สุดคะ/ครับ\"</b>",
"หลีกเลี่ยง: <b>\"ผมเข้าใจดี\" \"อย่าคิดมาก\" การขู่ หรือรีบเซ็นเอกสาร</b>",
"สำรวจอุปสรรคจริง: <b>เงิน งาน ลูกคนอื่น การเดินทาง ความเชื่อ แพทย์ทางเลือก</b> แล้วส่งต่อให้ตรง",
"บอกเด็กตามวัย: <b>ชื่อโรค จะเกิดอะไร ไม่ใช่ความผิดหนู</b> และเปิดให้ถาม",
"ปฏิเสธต่อเนื่อง: <b>second opinion → ethics committee → กลไกคุ้มครองเด็ก</b> บันทึกทุกขั้น"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ตรงกับขั้น Emotion ของ SPIKES ที่คีย์อ้าง ข้อนี้ออกคล้ายกันหลายปี จุดหลอกประจำคือ<b>ให้ข้อมูลเร็วเกินไป</b> ส่วนช้อยให้เด็กตกลงกับพ่อแม่ใช้ไม่ได้กับอายุ 7 ปี",
variants=["แม่เด็ก ALL พูดว่า \"ลูกฉันจะตายเหมือนยายไหม\" ตอบอย่างไร → <b>สะท้อนความกลัวและถามเรื่องยายก่อน</b>",
"พ่อสงบแล้ว ขอทราบผลข้างเคียงของเคมี → <b>ให้ข้อมูลทีละส่วนและ teach-back</b>",
"พ่อแม่ขอพาลูกไปรักษาสมุนไพรอย่างเดียว → <b>สำรวจเหตุผล หาทางใช้ควบคู่ที่ปลอดภัย ไม่ตำหนิ</b>",
"ก่อนแจ้งข่าวร้าย ควรถามอะไรพ่อแม่เป็นอันดับแรก → <b>ตอนนี้เข้าใจอาการลูกว่าอย่างไร (Perception)</b>"],
mnemonic="<b>\"ช็อก → S-P-I-K แล้วต้อง E ก่อน S\"</b>",
guide="SPIKES Protocol (Baile et al., Oncologist 2000); AAP Policy: Informed Consent in Decision-Making in Pediatric Practice (2016)")

P[K(66)]=dict(
interp="เด็กซีด <b>WBC 80,000 มี blast 20% เกล็ดเลือด 80,000 กำลังจะเริ่มเคมีบำบัด</b> — ถามภาวะแทรกซ้อนที่<b>เสี่ยงมากที่สุดในจังหวะนี้</b>",
why="เมื่อเคมีทำให้เซลล์มะเร็งจำนวนมากแตกพร้อมกัน <b>K, phosphate และกรดนิวคลีอิก</b>ทะลักออกมา กรดนิวคลีอิกกลายเป็น uric acid ตกตะกอนในไต ส่วน phosphate จับ Ca ทำให้ <b>Ca ต่ำ</b> เกิด AKI ชัก และหัวใจเต้นผิดจังหวะ มักใน <b>12–72 ชั่วโมงแรกของเคมี</b> WBC สูงและไวต่อยาอย่าง ALL จึงเสี่ยงมาก ป้องกันด้วย<b>น้ำ 2–3 L/m²/วัน + allopurinol หรือ rasburicase</b> และตรวจ lab ทุก 6–8 ชั่วโมง · ตรงคีย์ในไฟล์ตอบ A โดยโจทย์เดิมให้ <b>WBC 80,000 (blast 20%)</b>",
wrong=dict(
B="Leukostasis เกิดเมื่อ blast หนืดอุดหลอดเลือดเล็ก มักที่ <b>WBC &gt;100,000 ใน AML หรือ &gt;300,000–400,000 ใน ALL</b> — จะถูกถ้าเป็นเด็ก AML <b>WBC 220,000 ซึม หอบ</b> ภาพปอดมีฝ้า",
C="DIC พบเด่นใน <b>APL (M3)</b> จาก procoagulant ใน promyelocyte — จะถูกถ้าเป็นวัยรุ่น <b>เลือดออกหลายที่ fibrinogen 80</b> PBS มี Auer rods หลายแท่ง",
D="SVC syndrome มาจาก<b>ก้อน anterior mediastinum</b> มักเป็น T-cell — จะถูกถ้าเป็นเด็กชาย 13 ปี <b>หน้าบวม นอนราบไม่ได้</b> CXR mediastinum กว้าง",
E="Typhlitis เกิดเมื่อ <b>neutropenia รุนแรงหลังเคมีราว 1–2 สัปดาห์</b> — จะถูกถ้าเป็นเด็กหลังเคมี 10 วัน <b>ANC 50 ไข้ ปวด RLQ</b> CT ผนัง cecum หนา"),
trap="เห็น WBC สูงแล้วเลือก <b>leukostasis</b> — ให้เทียบตัวเลข: 80,000 <b>ยังไม่ถึงเกณฑ์</b> และโจทย์บอก <b>\"chemotherapy is about to start\"</b> ซึ่งเป็นตัวจุดชนวน <b>tumor lysis</b> โดยตรง",
summary=["TLS lab (Cairo-Bishop): <b>uric acid ≥8 · K ≥6 · PO4 ≥6.5 (เด็ก) · Ca ≤7</b> หรือเปลี่ยน 25% อย่างน้อย 2 ข้อ",
"Clinical TLS: <b>Cr สูง ชัก หรือ arrhythmia</b> ร่วมกับ lab TLS",
"เสี่ยงสูง: <b>Burkitt · ALL WBC ≥100,000 · LDH &gt;2 เท่า · ไตผิดปกติเดิม · ก้อนใหญ่</b>",
"ป้องกัน: <b>hyperhydration ไม่ใส่ K</b> + allopurinol; เสี่ยงสูงใช้ <b>rasburicase 0.2 mg/kg</b>",
"ก่อน rasburicase ต้อง<b>ตรวจ G6PD</b> เพราะทำให้ hemolysis/methemoglobinemia",
"ไม่แนะนำ <b>alkalinize ปัสสาวะ</b>แล้ว เพราะ calcium phosphate ตกตะกอนในไต",
"รักษา: K สูงตามขั้นตอน · <b>ให้ Ca เฉพาะมีอาการ</b> · dialysis เมื่อคุมไม่ได้"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — WBC 80,000 ยังต่ำกว่าเกณฑ์ leukostasis และเซลล์ ALL ไวต่อยา ข้อความว่า<b>กำลังจะเริ่มเคมี</b>เว็บเติมเพื่อเน้นเวลา แต่ TLS เกิดเองก่อนเคมีได้ใน Burkitt จึงคำตอบไม่เปลี่ยน",
variants=["เด็ก Burkitt เริ่มเคมีได้ 12 ชั่วโมง ปัสสาวะน้อย uric acid 14 → <b>rasburicase หลังตรวจ G6PD และ dialysis ถ้าไม่ดีขึ้น</b>",
"เด็ก AML WBC 180,000 ปวดหัว สับสน → <b>leukostasis ลดเซลล์ด่วน เลี่ยงให้ PRC</b>",
"เด็ก TLS Ca 6.2 ไม่มีอาการ PO4 11 → <b>ไม่ให้ Ca ให้ phosphate binder/น้ำ</b>",
"เด็กชาย G6PD deficiency เสี่ยง TLS → <b>allopurinol ไม่ใช้ rasburicase</b>"],
mnemonic="<b>\"TLS: PUK สูง Ca ต่ำ\"</b> — Phosphate, Uric acid, K",
guide="Tumor Lysis Syndrome Consensus Guidelines (Cairo et al., Br J Haematol 2010); Nelson Textbook of Pediatrics 22nd ed. (Oncologic emergencies)")
ap=mkap(P,K)
ap(65,'summary',0,' เชิญคนในครอบครัวที่พ่อแม่ไว้ใจมาด้วย')
ap(65,'summary',6,' ถ้าอันตรายเฉียบพลันรักษาช่วยชีวิตก่อนได้')
ap(66,'interp',None,' และต้องป้องกันก่อนให้ยา')
ap(66,'summary',1,' ต้องย้ายเข้าที่เฝ้า ECG ต่อเนื่อง')
ap(66,'summary',6,' ปรึกษาไตเด็กตั้งแต่เนิ่น ๆ ในรายเสี่ยงสูง')
save(P,'data_ped','zq77A3_02')
