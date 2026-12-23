from _save import save,mkap
K=lambda n:'MDCU67|RoC|'+n
P={}
P[K('56')]=dict(
interp='เด็กหอบหืดกำเริบได้ <b>salbutamol พ่นซ้ำหลายครั้งแล้ว K ต่ำ</b> โดยไม่มีท้องเสียหรือโรคไต — ถามกลไก ต้องแยกว่า K แค่ย้ายที่ หรือหายออกจากร่างกายจริง',
why='แบ่งสาเหตุ K ต่ำเป็นสามทาง คือ<b>ย้ายเข้าเซลล์ เสียทางไต และเสียทางลำไส้</b> เหตุการณ์ที่เกิดภายในไม่กี่ชั่วโมงหลังพ่นยาเข้ากับทางแรก ตัวรับ beta-2 บนกล้ามเนื้อลายเมื่อถูกกระตุ้นจะเพิ่ม cAMP ทำให้ <b>Na+/K+-ATPase</b> ปั๊ม K เข้าเซลล์มากขึ้น ตับอ่อนยังหลั่ง <b>insulin</b> มาเสริมฤทธิ์ ปริมาณ K ทั้งตัวจึงเท่าเดิม และค่าในเลือดฟื้นเองภายในไม่กี่ชั่วโมงเมื่อเว้นระยะยา สิ่งที่ต้องทำคือดู ECG กับค่า K เป็นระยะ และ<b>ไม่หยุดยาพ่นที่ยังจำเป็น</b> · ตรงคีย์ในไฟล์ที่ไฮไลต์ข้อ a <b>"intracellular shift"</b>',
wrong=dict(
B='RTA ชนิด 1 และ 2 เสีย K ทางปัสสาวะ พร้อม<b>เลือดเป็นกรดแบบ normal anion gap</b> — จะถูกถ้าเป็นเด็ก 2 ปีโตช้า กล้ามเนื้ออ่อนแรง HCO3 12 ปัสสาวะ pH 7 และมี<b>นิ่วในเนื้อไต</b>',
C='อุจจาระเหลวมี K มาก จึงเสียได้จริงเมื่อ<b>ถ่ายปริมาณมากหลายวัน</b> — จะถูกถ้าเป็นเด็ก 1 ปีท้องเสีย 5 วัน ท้องอืด แขนขาอ่อนแรง <b>K 2.3 และ K ในปัสสาวะต่ำ</b>',
D='ไม่มีสถานการณ์ใดที่ adrenal insufficiency ทำให้ K ต่ำ เพราะ<b>ขาด aldosterone แล้วไตขับ K ไม่ออก</b> ผลจึงเป็น K สูง Na ต่ำ เช่นทารก CAH ชนิด salt-wasting ที่อาเจียนและช็อก',
E='ไม่มีสถานการณ์ใดที่การเจือจางอธิบาย K ต่ำชัดเจนได้ดีที่สุด เพราะ<b>น้ำที่เกินจะกด Na ให้เห็นก่อน</b> และยาพ่นมีปริมาณน้ำเพียงไม่กี่มิลลิลิตร จึงไม่ทำให้เลือดเจือจาง'),
trap='เห็น K ต่ำแล้ว<b>รีบคิดว่าร่างกายขาด K</b> จึงมองหาทางเสียที่ไตหรือลำไส้ — ให้ดูเวลา ถ้าค่าตกในไม่กี่ชั่วโมงหลังได้ beta-2 agonist หรือ insulin ให้คิดถึง <b>shift</b> ก่อน และอย่าเติม K เร็วจนเกิน',
summary=[
'K ต่ำหลังพ่น salbutamol: <b>K ย้ายเข้าเซลล์</b> จากฤทธิ์ beta-2 ต่อ Na+/K+-ATPase โดย K รวมทั้งตัวไม่ลดลง',
'ยาหอบที่ทำให้ K ต่ำลงอีก: <b>systemic steroid และ aminophylline</b> โดยเฉพาะเด็กที่กินได้น้อยมาหลายวัน',
'เฝ้าระวัง: ได้ยาพ่นถี่หรือต่อเนื่องให้<b>ตรวจ K เป็นระยะและติด ECG</b> หา T แบน U wave หรือหัวใจเต้นผิดจังหวะ',
'เติม K เมื่อ<b>ต่ำมาก มีอาการ หรือ ECG เปลี่ยน</b> โดยผสมในสารน้ำหลังปัสสาวะออก ห้ามฉีด K เข้าเส้นแบบ push',
'ภาวะอื่นที่ K ย้ายเข้าเซลล์: <b>insulin, alkalosis, refeeding, periodic paralysis</b> และการได้ epinephrine',
'ใช้ประโยชน์จากกลไกนี้: <b>salbutamol พ่นช่วยลด K สูงชั่วคราว</b> แต่ต้องขับ K ออกจากร่างกายด้วยวิธีอื่นต่อ',
'Salbutamol ขนาดสูงยังทำให้<b>น้ำตาลและ lactate สูง</b> เด็กหายใจเร็วขึ้นได้ อย่าเพิ่งแปลว่าหลอดลมตีบแย่ลง'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — สองคีย์ไฮไลต์ตรงกัน และเป็นคำตอบเดียวกับ MDCU68 RoA ต้นฉบับมีช้อยเดียว เว็บจึงแต่งช้อย B–E จากสาเหตุอื่นของ K ผิดปกติ ซึ่งไม่มีข้อใดแย่งคำตอบ',
mnemonic='<b>"Beta-2 กับ insulin = พา K เข้าบ้าน (เซลล์) ไม่ได้ไล่ออกนอกเมือง"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Potassium disorders; Childhood asthma); GINA Global Strategy for Asthma Management and Prevention 2026',
variants=[
'เด็กไตวาย K 7.2 ECG มี T สูงแหลม → <b>calcium gluconate IV ก่อน</b> แล้วจึง insulin + glucose และพ่น salbutamol',
'วัยรุ่นชายอ่อนแรงสองขาหลังกินข้าวมื้อใหญ่ K 2.1 ชีพจรเร็ว → <b>thyrotoxic periodic paralysis</b> ตรวจ TFT',
'เด็ก DKA K 3.0 ก่อนเริ่ม insulin → <b>เติม K ก่อนหรือพร้อมสารน้ำ</b> และชะลอ insulin จนค่า K ดีขึ้น',
'เด็กหอบได้ยาพ่นต่อเนื่อง lactate สูงแต่เสียงวี้ดลดลง → <b>ผลจาก beta-2 agonist</b> พิจารณาลดความถี่ยา'])
P[K('59')]=dict(
interp='ทารกมีอาการชัก ร่วมกับ<b>ปื้นขาวรูปไข่หลายจุดที่ลำตัว เห็นชัดขึ้นใต้ Wood lamp</b> = hypomelanotic (ash-leaf) macules — ถามโรค neurocutaneous ที่เชื่อมผิวหนังกับสมอง',
why='Tuberous sclerosis complex (TSC) เกิดจากยีน <b>TSC1 (hamartin) หรือ TSC2 (tuberin)</b> เสียหน้าที่ ทำให้ <b>mTOR</b> ทำงานเกินและมี hamartoma หลายอวัยวะ รอยขาวเป็นอาการที่<b>เห็นเร็วที่สุดตั้งแต่ทารก</b> ผิวยังมี melanin อยู่บ้าง จึงต้องใช้ Wood lamp ช่วยในเด็กผิวขาว ส่วน cortical tuber เป็นต้นเหตุของการชัก ซึ่งในวัยนี้มักเป็น <b>infantile spasms</b> เกณฑ์วินิจฉัยใช้ 2 major หรือ 1 major + ≥2 minor หรือพบยีนก่อโรค โดยรอยขาว <b>≥3 จุด ขนาด ≥5 mm</b> นับเป็น 1 major · ตรงคีย์ในไฟล์ที่ไฮไลต์ข้อ a <b>"tuberous sclerosis"</b>',
wrong=dict(
B='NF1 มีรอย<b>สีน้ำตาล (café-au-lait) ไม่ใช่สีขาว</b> และชักไม่ใช่อาการเด่น — จะถูกถ้าเป็นเด็ก 5 ปีมีรอยสีกาแฟ <b>≥6 จุด ขนาด ≥5 mm</b> กระที่รักแร้ และมี Lisch nodules',
C='Sturge-Weber ชักได้ตั้งแต่ทารก แต่ผิวหนังเป็น<b>ปานแดง port-wine ที่หน้าผากและเปลือกตา</b> — จะถูกถ้าเป็นทารก 6 เดือนมีปานแดงครึ่งหน้าบน <b>ชักด้านตรงข้าม</b> และต้อหิน',
D='Incontinentia pigmenti ชักได้ แต่ผื่นเริ่มจาก<b>ตุ่มน้ำเรียงเป็นเส้นตาม Blaschko</b> — จะถูกถ้าเป็นทารกหญิงแรกเกิดมีตุ่มน้ำเป็นแนวที่ขา <b>ต่อมาเป็นหูดแล้วเป็นลายวนสีน้ำตาล</b>',
E='Vitiligo เป็นรอย<b>ขาวเหมือนชอล์กเพราะไม่มี melanocyte</b> เกิดทีหลังและไม่ทำให้ชัก — จะถูกถ้าเป็นเด็ก 9 ปีพัฒนาการปกติ มีรอยขาวขอบชัด<b>รอบปากและหลังมือสองข้าง</b>'),
trap='จำแค่ว่า <b>ผิวหนัง + ชัก = neurocutaneous</b> แล้วเลือกสลับโรค — แยกด้วย<b>สีของรอย</b>: ขาว = TSC, น้ำตาล = NF1, แดง = Sturge-Weber ส่วน angiofibroma ที่หน้ามักยังไม่ขึ้นในทารก จึงไม่ควรรอ',
summary=[
'TSC ตามวัย: <b>ทารก = รอยขาว + rhabdomyoma + spasms</b> · เด็กโต = facial angiofibroma, shagreen patch',
'พันธุกรรม: autosomal dominant แต่<b>ราวสองในสามเป็น de novo</b> พ่อแม่ปกติจึงไม่ตัดโรค ควรตรวจครอบครัวด้วย',
'สมอง: <b>cortical tuber, subependymal nodule และ SEGA</b> ซึ่งโตอุด foramen of Monro จนเกิด hydrocephalus ได้',
'หัวใจ: <b>rhabdomyoma พบมากตั้งแต่ในครรภ์</b> ส่วนใหญ่ยุบเอง แต่ต้องตรวจ echo และ ECG หาการอุดกั้นกับ arrhythmia',
'ไตและปอด: <b>angiomyolipoma เสี่ยงเลือดออก</b> ในเด็กโตและผู้ใหญ่ ส่วน LAM ของปอดพบในผู้หญิงวัยผู้ใหญ่',
'ตรวจแรกวินิจฉัย: <b>MRI สมอง, EEG, echo, ภาพไต, ตรวจตา</b> และประเมินพัฒนาการรวม autism (TAND) เป็นระยะ',
'รักษา: spasms ใน TSC ใช้ <b>vigabatrin เป็นยาแรก</b>; SEGA หรือชักดื้อยาบางรายใช้ everolimus (mTOR inhibitor)'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ปื้นขาวรูปไข่กับชักเป็นคู่คลาสสิก สองคีย์ตรงกัน เว็บเติม <b>Wood lamp</b> และคำว่าหลายจุดให้ชี้ชัดขึ้น รอยขาวจุดเดียวพบในเด็กปกติได้ จึงต้องตรวจตามเกณฑ์ก่อนสรุป',
mnemonic='<b>"ขาว–ชัก = TSC · กาแฟ–กระรักแร้ = NF1 · ปานแดงครึ่งหน้า–ชัก = Sturge-Weber"</b>',
guide='International TSC Consensus Group: Updated Diagnostic Criteria and Surveillance Recommendations (2021); Nelson Textbook of Pediatrics 22nd ed. (Neurocutaneous syndromes)',
variants=[
'ทารกในครรภ์ 30 สัปดาห์ echo พบก้อนหลายก้อนในหัวใจ → <b>rhabdomyoma ให้หา TSC</b> หลังคลอด',
'เด็ก TSC 12 ปีปวดหัว อาเจียนตอนเช้า จานประสาทตาบวม → <b>MRI หา SEGA</b> ที่อุดทางเดิน CSF',
'ทารก TSC 2 เดือนยังไม่ชัก → <b>ทำ EEG ติดตามเป็นระยะ</b> และสอนพ่อแม่ให้ถ่ายคลิปเมื่อเห็น spasms',
'เด็ก 4 ปีมี café-au-lait 8 จุด ตามัวข้างเดียว จานประสาทตาซีด → <b>optic pathway glioma ใน NF1</b>'])
P[K('61')]=dict(
interp='เด็ก acute leukemia ที่กำลังได้ <b>vincristine มี foot drop, areflexia และเดินยกเท้าสูง</b> = รอยโรค lower motor neuron ส่วนปลาย — ถามสาเหตุที่เข้ากับยาที่ได้มากที่สุด',
why='Vincristine จับ tubulin ยับยั้งการสร้าง microtubule จึงฆ่าเซลล์มะเร็ง แต่ axon ใช้ microtubule เป็นรางขนส่งสารจากตัวเซลล์ไปปลายประสาท <b>เส้นที่ยาวที่สุดจึงเสียก่อน</b> เริ่มจาก <b>ankle reflex หาย</b> ชาปลายเท้า แล้วกล้ามเนื้อกระดกเท้าอ่อนจนเกิด foot drop และต้องยกเข่าสูงเวลาเดิน อาการขึ้นกับ<b>ขนาดสะสม</b> และหนักขึ้นเมื่อได้ azole หรือมีโรค Charcot-Marie-Tooth แฝง การรับรู้ การขับถ่ายปัสสาวะ และแรงส่วนต้นมักยังดี · ตรงคีย์ในไฟล์ที่ไฮไลต์ข้อ a <b>"toxic neuropathy"</b> ต้นฉบับเขียนกว้าง ๆ ว่าได้ chemotherapy',
wrong=dict(
B='Cord compression ให้ <b>reflex ไวใต้ระดับรอยโรค มี sensory level และกลั้นปัสสาวะไม่ได้</b> — จะถูกถ้าเป็นเด็ก leukemia ปวดหลังมาก ขาอ่อนแรงสองข้างใน 2 วัน <b>ปัสสาวะไม่ออก</b> ต้องทำ MRI ด่วน',
C='GBS ก็ areflexia แต่<b>อ่อนแรงไล่ขึ้นภายในวันถึงสัปดาห์</b> และมักตามหลังติดเชื้อ — จะถูกถ้าเป็นเด็ก 7 ปีหลังท้องเสีย 2 สัปดาห์ ขาอ่อนแล้วลามถึงแขน <b>CSF โปรตีนสูงแต่เซลล์ปกติ</b>',
D='CNS leukemia มาด้วย<b>ปวดหัว อาเจียน cranial nerve palsy</b> ไม่ใช่ปลายเท้าสองข้าง — จะถูกถ้าเป็นเด็ก ALL ที่หน้าเบี้ยว เห็นภาพซ้อน และ <b>CSF พบ blast</b>',
E='Steroid myopathy อ่อนแรง<b>ส่วนต้นของขาและ reflex ยังอยู่</b> — จะถูกถ้าเป็นเด็ก ALL ได้ dexamethasone นาน <b>ลุกจากพื้นและขึ้นบันไดลำบาก</b> แต่กระดกเท้าได้ปกติ CK ปกติ'),
trap='เห็น <b>areflexia</b> แล้วเลือก GBS ทันที — ให้ดูการกระจายกับยาก่อน: <b>เริ่มปลายเท้า ค่อย ๆ เป็นตามจำนวนครั้งที่ได้ยา = พิษ vincristine</b> ส่วน GBS ลามเร็วและแรงส่วนต้นตกด้วย',
summary=[
'Vincristine neuropathy: <b>sensorimotor axonal จากปลายขึ้นมา</b> ankle jerk หายก่อน แล้วจึงชาและ foot drop',
'พิษอื่นของ vincristine: <b>ท้องผูกหรือ ileus, ปวดกราม, เสียงแหบ, หนังตาตก</b> และ SIADH ทำให้ Na ต่ำจนชักได้',
'ยาที่เพิ่มพิษ: <b>itraconazole, voriconazole, posaconazole</b> เพราะยับยั้ง CYP3A4 จึงควรเลี่ยงหรือเว้นช่วงยา',
'ก่อนเริ่มยาถามประวัติครอบครัว <b>เท้าโก่งหรือ CMT</b> เพราะให้ยาเพียงขนาดน้อยก็อ่อนแรงรุนแรงจนเดินไม่ได้',
'ดูแล: <b>ลดขนาดหรือพักยาเมื่ออาการรุนแรง</b> ร่วมกายภาพ และ ankle-foot orthosis ส่วนใหญ่ดีขึ้นในหลายสัปดาห์ถึงเดือน',
'Vincristine <b>ให้ทาง IV เท่านั้น ฉีดเข้าไขสันหลังแล้วเสียชีวิต</b> จึงควรเตรียมใน minibag และแยกจากยา IT',
'พิษยา ALL อื่น: <b>asparaginase = ตับอ่อนอักเสบ ลิ่มเลือด</b> · anthracycline = หัวใจ · methotrexate = ไต เยื่อบุปาก'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — อาการครบแบบ distal lower motor neuron และเว็บระบุ <b>vincristine</b> ให้ชัดจากคำว่า chemotherapy ช้อย B–E แต่งเพิ่ม ในเด็กจริงต้องตรวจ sensory level และการขับถ่ายก่อนเสมอ',
mnemonic='<b>"Vin-CRIS-tine = เส้นยาวเสียก่อน: reflex ข้อเท้าหาย → ชา → เท้าตก"</b>',
guide="Nelson Textbook of Pediatrics 22nd ed. (Acute lymphoblastic leukemia; Toxic neuropathies); Pizzo & Poplack's Pediatric Oncology 8th ed.",
variants=[
'เด็ก ALL หลังได้ vincristine 5 วัน ท้องอืด ไม่ถ่าย ปวดท้อง → <b>autonomic neuropathy ทำให้ ileus</b>',
'เด็ก ALL ได้ asparaginase ปวดหัวมาก ชัก แขนขวาอ่อนแรง → <b>MRI/MRV หา sinus thrombosis</b>',
'เด็กได้ vincristine 2 ครั้งแล้วเดินไม่ได้ พ่อมีเท้าโก่ง → <b>ตรวจ CMT1A (PMP22 duplication)</b>',
'เด็ก ALL ชัก Na 118 หลังได้ vincristine → <b>SIADH ให้ 3% NaCl</b> แล้วจำกัดน้ำเมื่อหยุดชัก'])
P[K('63')]=dict(
interp='เด็กซีดและเหลืองเฉียบพลัน smear มี <b>RBC agglutination ร่วมกับ spherocyte</b> = เม็ดเลือดแดงถูกแอนติบอดีเกาะ (AIHA) — ถามการตรวจที่ยืนยันกลไกนี้',
why='เม็ดเลือดแดงปกติผลักกันด้วยประจุลบ จะจับเป็นกระจุกได้เมื่อมี<b>แอนติบอดีเชื่อมระหว่างเซลล์</b> ส่วน spherocyte เกิดเพราะ macrophage ในม้ามกัดเยื่อหุ้มที่มี IgG ออก สองอย่างนี้รวมกันจึงชี้ <b>immune hemolysis</b> Direct antiglobulin test (DAT) เติม anti-IgG และ anti-C3d ลงในเม็ดเลือดของเด็ก ถ้าจับกลุ่มแปลว่ามี<b>แอนติบอดีหรือ complement เกาะอยู่จริง</b> IgG บวกเด่นคือ warm type ส่วน C3d บวกอย่างเดียวชี้ cold agglutinin หรือ PCH ผล DAT ลบพบได้บ้าง จึงไม่ตัดโรคเมื่ออาการชัด · ตรงคีย์ในไฟล์ที่ไฮไลต์ข้อ a <b>"coomb\'s test"</b>',
wrong=dict(
B='G6PD deficiency แตกจาก oxidative stress smear เป็น <b>bite cell และ Heinz body ไม่จับกลุ่ม</b> — จะถูกถ้าเป็นเด็กชาย 3 ปีซีดเหลือง <b>ปัสสาวะสีโค้กหลังกินถั่วปากอ้า</b> 1 วัน',
C='OF test บวกได้ใน spherocyte ทุกสาเหตุ จึง<b>บอกรูปร่าง ไม่บอกกลไก</b> — จะถูกถ้าเป็นเด็ก 6 ปีซีดเรื้อรัง ม้ามโต <b>พ่อเคยตัดม้าม DAT ลบ</b> สงสัย HS แม้ปัจจุบันนิยม EMA binding มากกว่า',
D='Hb electrophoresis หา hemoglobin ผิดปกติ ซึ่งให้ <b>microcytosis และ target cell</b> — จะถูกถ้าเป็นเด็กไทย 4 ปีซีดเรื้อรัง ตับม้ามโต <b>MCV 58</b> หน้าเปลี่ยนแบบ thalassemia',
E='Ferritin บอก<b>เหล็กสะสม</b> ไม่เกี่ยวกับการแตกของเม็ดเลือด — จะถูกถ้าเป็นเด็ก 15 เดือนดื่มนมวัววันละ 1 ลิตร ซีดช้า ๆ ไม่เหลือง <b>MCV 62 RDW สูง</b> reticulocyte ต่ำ'),
trap='เห็นคำว่า <b>spherocyte</b> แล้วนึกถึง hereditary spherocytosis จึงเลือก OF test — ตัวตัดสินคือ <b>agglutination</b> ซึ่ง HS ไม่มี และต้องไม่สับสนกับ rouleaux ที่เรียงเป็นแถวเหมือนเหรียญและหายเมื่อหยด saline',
summary=[
'Agglutination + spherocyte + ซีดเหลืองเร็ว → <b>AIHA ส่ง DAT ก่อนให้เลือดหรือเริ่ม steroid</b> ถ้าอาการยังรอได้',
'<b>Direct Coombs = ดูแอนติบอดีบนเม็ดเลือดของเด็ก</b> · indirect = ดูแอนติบอดีลอยในซีรัม ใช้ก่อนให้เลือดและฝากครรภ์',
'แลปที่บอกว่าแตก: <b>reticulocyte, LDH, indirect bilirubin สูง haptoglobin ต่ำ</b> แต่ reticulocyte อาจต่ำช่วงแรก',
'Warm AIHA: IgG แตกในม้าม รักษาด้วย <b>prednisolone 2 mg/kg/วัน</b> ลดยาช้า ๆ หลายเดือน ไม่ตอบให้ rituximab',
'Cold agglutinin: IgM + C3d หลัง <b>Mycoplasma หรือ EBV</b> ให้ร่างกายอุ่น steroid ช่วยน้อย มักหายเองในเด็ก',
'เลือดของเด็ก AIHA <b>cross-match ไม่ค่อยเข้ากัน</b> ถ้าซีดจนช็อกหรือหัวใจวายให้เลือดที่เข้ากันมากที่สุดช้า ๆ ไม่รอ',
'หาโรคร่วม: <b>SLE, ALPS, ภูมิคุ้มกันบกพร่อง</b> และถ้าเกล็ดเลือดต่ำด้วยคือ Evans syndrome ซึ่งเป็นซ้ำบ่อยกว่า'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ต้นฉบับให้แค่ <b>agglutinated RBC</b> ก็พอเลือกได้ เว็บเติมซีด เหลือง และ spherocyte ให้สมบูรณ์ สอดคล้องกับ MDCU77 RoA ที่ใช้ smear ลักษณะเดียวกันแล้วตอบ AIHA',
mnemonic='<b>"เกาะกลุ่ม → Coombs · กัดแหว่ง → G6PD · กลมทั้งบ้าน → HS · เป้าธนู → thalassemia"</b>',
guide='First International Consensus on AIHA (Jäger et al., Blood Rev 2020); Nelson Textbook of Pediatrics 22nd ed. (Autoimmune hemolytic anemias)',
variants=[
'เด็ก 3 ปีหลังหวัด ปัสสาวะแดงหลังโดนอากาศเย็น DAT บวกเฉพาะ C3d → <b>ส่ง Donath-Landsteiner test (PCH)</b>',
'เด็กได้ ceftriaxone แล้วซีดเหลืองเฉียบพลันใน 1 ชั่วโมง → <b>หยุดยาทันที ส่ง DAT</b> และห้ามให้ซ้ำอีก',
'วัยรุ่นหญิง DAT บวก ผื่นแก้ม โปรตีนในปัสสาวะ → <b>ส่ง ANA, anti-dsDNA, C3/C4</b> หา SLE ที่ซ่อนอยู่',
'ทารกแรกเกิดเหลืองใน 24 ชั่วโมง แม่ Rh ลบ DAT บวกแรง → <b>Rh hemolytic disease ส่องไฟทันที</b>'])
save(P,'data_ped','zq67C3_01')
