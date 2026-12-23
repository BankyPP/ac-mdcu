from _save import save,mkap
K=lambda n:'MDCU73|RoD|'+n
P={}
P[K('12')]=dict(
interp='ตุ่มน้ำใส papule และสะเก็ด<b>หลายระยะพร้อมกันที่ลำตัว</b> = varicella (VZV ครั้งแรก) — ถามภาวะแทรกซ้อนที่พบบ่อยที่สุด<b>เฉพาะในช้อยที่ให้มา</b> ซึ่งไม่มีผิวหนังติดเชื้อแบคทีเรีย',
why='ภาวะแทรกซ้อนที่พบบ่อยที่สุดจริงในเด็กคือ<b>ผิวหนังติดเชื้อแบคทีเรียซ้ำ</b>จาก GAS และ S. aureus แต่ไม่มีในช้อย รองลงมาในเด็กแข็งแรงคือ<b>กลุ่มระบบประสาท</b> ได้แก่ acute cerebellar ataxia ราว 1 ใน 4,000 ราย ซึ่งหายเอง และ encephalitis ซึ่งพบน้อยกว่าแต่รุนแรง มักเกิดปลายสัปดาห์แรกของผื่น ส่วน <b>varicella pneumonia เด่นในผู้ใหญ่</b> หญิงตั้งครรภ์ และผู้มีภูมิต่ำ เมื่อเทียบช้อยที่เหลือในเด็ก encephalitis จึงเป็นตัวแทนของกลุ่ม CNS · ตรงคีย์ในไฟล์ตอบ A โดยผู้จดเขียนว่า <b>"รูปผื่น vzv -&gt; most common complication อะไร"</b>',
wrong=dict(
B='Otitis media ตามหลัง varicella ได้แต่ไม่ใช่ภาวะเด่นของโรคนี้ — จะถูกถ้าเป็นเด็ก 2 ปีไม่ได้ MMR <b>ไอ ตาแดง Koplik spots ผื่นเริ่มที่หน้า</b> เพราะหูชั้นกลางอักเสบเป็นแทรกซ้อนที่พบบ่อยของ measles',
C='Varicella pneumonia เกิดวันที่ 1–6 ของผื่น พบน้อยใน<b>เด็กแข็งแรง</b> — จะถูกถ้าเป็น<b>หญิงตั้งครรภ์ 28 ปี</b> สูบบุหรี่ เป็นอีสุกอีใสวันที่ 4 แล้วไอ หอบ SpO2 90% ภาพรังสีเป็น nodular infiltrate สองข้าง',
D='Varicella มักไข้ไม่สูงมาก febrile seizure จึงพบได้แต่ไม่เด่น — จะถูกถ้าเป็นทารก 10 เดือน<b>ไข้ 40 °C 3 วันแล้วไข้ลงผื่นขึ้น</b> (roseola) ซึ่งชักจากไข้ราว 10–15%',
E='Glomerulonephritis หลัง varicella พบน้อย และมักมาจาก <b>GAS ที่ติดเชื้อซ้ำบนตุ่ม</b> — จะถูกถ้าเป็นเด็ก 6 ปีเป็น <b>impetigo เมื่อ 3 สัปดาห์ก่อน</b> แล้วบวม ปัสสาวะสีน้ำล้างเนื้อ C3 ต่ำ'),
trap='จำว่า <b>pneumonia คือแทรกซ้อนรุนแรงของ varicella</b> แล้วเลือก C โดยไม่ดูอายุ — แยกตามวัย: <b>เด็ก = ผิวหนัง แล้วระบบประสาท · ผู้ใหญ่ = ปอด</b> และถ้ามีช้อยผิวหนังติดเชื้อแบคทีเรีย ให้เลือกช้อยนั้นก่อนเสมอ',
summary=[
'แทรกซ้อนของ varicella ในเด็ก: <b>ผิวหนังติดเชื้อแบคทีเรีย (บ่อยสุด)</b> รองลงมาคือระบบประสาทและปอด',
'<b>Acute cerebellar ataxia</b>: เดินเซ พูดไม่ชัด แต่รู้ตัวดี มักเกิดราวสัปดาห์แรกหลังผื่น และหายเองใน 2–4 สัปดาห์',
'<b>Encephalitis</b>: ซึม ชัก สับสน ต้องรับไว้รักษา ทำ MRI และ LP ส่ง VZV PCR แล้วให้ acyclovir IV',
'<b>GAS</b> บนตุ่มอีสุกอีใส: ไข้กลับหลังวันที่ 3–4 ปวดเกินรอยโรค ผื่นแดงลามเร็ว ให้นึกถึง necrotizing fasciitis',
'Acyclovir กินภายใน 24 ชม.: <b>อายุ &gt;12 ปี โรคผิวหนังหรือปอดเรื้อรัง</b> ได้ steroid หรือ aspirin ระยะยาว',
'<b>ห้าม aspirin</b> เพราะเสี่ยง Reye syndrome และเลี่ยง NSAID เพราะสัมพันธ์กับ GAS ที่ผิวหนังรุนแรง',
'ป้องกัน: <b>วัคซีน 2 เข็ม</b>; ผู้สัมผัสที่ไม่มีภูมิฉีดภายใน 3–5 วัน ส่วนกลุ่มเสี่ยงสูงให้ VZIG ภายใน 10 วัน'],
opinion='เห็นด้วยกับคำตอบ A ตามคีย์ <b>ความมั่นใจปานกลาง</b> — คำตอบจริงคือผิวหนังติดเชื้อแบคทีเรียซึ่งไม่มีในช้อย และถ้านับ <b>encephalitis เดี่ยว ๆ ไม่รวม ataxia</b> ความถี่ในเด็กที่นอนโรงพยาบาลใกล้เคียง pneumonia มาก',
mnemonic='<b>"อีสุกอีใส: เด็กระวังผิวกับสมอง ผู้ใหญ่ระวังปอด"</b>',
guide='AAP Red Book 2024–2027 (Varicella-Zoster Virus Infections); Cameron JC et al. Arch Dis Child 2007 (severe varicella, UK and Ireland); Nelson 22nd ed.',
variants=[
'เด็ก 5 ปีอีสุกอีใสวันที่ 7 เดินเซ แต่พูดคุยรู้เรื่อง ไม่มีไข้ → <b>acute cerebellar ataxia ดูตามอาการ</b>',
'เด็กอีสุกอีใสวันที่ 5 ไข้กลับ ต้นขาบวมแดงปวดมาก → <b>GAS invasive ให้ยา IV และตามศัลยแพทย์</b>',
'เด็ก ALL ได้เคมีบำบัด เพิ่งมีตุ่มน้ำ 10 ตุ่ม ไข้ต่ำ ๆ → <b>acyclovir IV ทันที ไม่รอให้ผื่นกระจาย</b>',
'แม่มีผื่นอีสุกอีใส 2 วันก่อนคลอด ทารกยังดูปกติและดูดนมดี → <b>ให้ VZIG แก่ทารกทันทีหลังเกิด</b>'])
P[K('13')]=dict(
interp='ชักครั้งแรก 6 เดือนแบบ<b>ครึ่งซีก นาน พร้อมไข้</b> ต่อมาชักทั้งมีและไม่มีไข้ และ<b>พัฒนาการเริ่มช้า</b> = Dravet syndrome — ถามยากันชักแรก โดยต้องเลี่ยงยาที่ทำให้ชักแย่ลง',
why='Dravet syndrome ส่วนใหญ่เกิดจาก <b>SCN1A loss of function</b> ทำให้ Na channel (Nav1.1) ของเซลล์ประสาทยับยั้งทำงานน้อยลง สมองจึงไวต่อการชักโดยเฉพาะเมื่อมีไข้ ยาแรกคือ <b>valproate</b> ถ้ายังชักให้เสริม <b>clobazam</b>, stiripentol หรือ fenfluramine ส่วนยาที่ปิด Na channel เช่น carbamazepine และ lamotrigine <b>กดเซลล์ยับยั้งซ้ำจึงชักมากขึ้น</b> เด็กอายุ &lt;2 ปีต้องระวังตับวายจาก valproate ควรตัดโรค mitochondria (POLG) ก่อน · ตรงคีย์ในไฟล์ตอบ A ที่จดว่า <b>"VPA (1st) + Clobazam (Add-on)"</b>',
wrong=dict(
B='Carbamazepine ปิด Na channel ใช้ได้ดีใน focal epilepsy แต่<b>ทำให้ Dravet ชักแย่ลง</b> — จะถูกถ้าเป็นเด็ก 9 ปีพัฒนาการปกติ <b>เหม่อ เคี้ยวปาก มือขวาเกร็ง</b> MRI พบ hippocampal sclerosis',
C='Phenytoin เป็นยาปิด Na channel ไม่ใช้คุมระยะยาวใน Dravet — จะถูกถ้าเป็นเด็ก 6 ปีเดิมแข็งแรง <b>ชักต่อเนื่อง 25 นาที</b>แม้ได้ benzodiazepine ครบ 2 ครั้งแล้ว จึงให้ phenytoin/fosphenytoin IV',
D='Lamotrigine ใช้กว้างในหลาย epilepsy แต่<b>เป็นข้อห้ามใน Dravet</b> เพราะเพิ่ม myoclonic และชักนาน — จะถูกถ้าเป็น<b>หญิง 16 ปี</b> GTC ช่วงเช้า EEG generalized spike-wave ไม่มี myoclonus และต้องเลี่ยง valproate',
E='การให้ความมั่นใจใช้กับ simple febrile seizure ที่สั้นและพัฒนาการปกติ — จะถูกถ้าเป็นเด็ก 18 เดือน<b>ชักเกร็งกระตุกทั้งตัว 3 นาทีครั้งเดียว</b>ขณะไข้ 39 °C ตื่นดีและตรวจระบบประสาทปกติ'),
trap='เห็นชักกับไข้แล้วคิดว่าเป็น <b>febrile seizure ธรรมดา</b> หรือเห็นชักครึ่งซีกจึงให้ยา focal อย่าง carbamazepine — สัญญาณของ Dravet คือ <b>เริ่มก่อน 1 ปี ชักนาน สลับข้าง ต่อมาชักโดยไม่มีไข้</b>',
summary=[
'Dravet: ทารกปกติ <b>เริ่มชัก 2–15 เดือน</b> แบบครึ่งซีกหรือทั้งตัว นาน มักมีไข้ อาบน้ำอุ่น หรือวัคซีนเป็นตัวกระตุ้น',
'หลัง 1 ปี: <b>myoclonic, atypical absence, focal seizure</b> ตามมา พัฒนาการช้าลง และเดินเซหรือเดินงอเข่า',
'วินิจฉัย: <b>ตรวจยีน SCN1A</b> พบความผิดปกติมากกว่า 80%; EEG และ MRI ช่วงแรกมักปกติ จึงตัดโรคไม่ได้',
'ยาคุม: <b>valproate → clobazam, stiripentol, fenfluramine</b> และ cannabidiol; ketogenic diet เมื่อดื้อยา',
'เลี่ยงใช้ระยะยาว: <b>carbamazepine, oxcarbazepine, lamotrigine, phenytoin</b> และ vigabatrin เพราะชักแย่ลง',
'ทุกครอบครัวต้องมี<b>ยาหยุดชักที่บ้าน</b> (diazepam ทางทวาร หรือ midazolam) ให้เมื่อชักเกิน 5 นาที',
'พยากรณ์: ดื้อยา สติปัญญาบกพร่อง และเสี่ยง <b>SUDEP กับ status epilepticus</b> สูงกว่าโรคลมชักทั่วไป'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์ในไฟล์และ International Consensus 2022 ที่ให้ valproate เป็นยาแรก ปัจจุบัน <b>fenfluramine และ stiripentol</b> เลือกใช้เร็วขึ้นได้ ไม่จำเป็นต้องเป็น clobazam เสมอ',
mnemonic='<b>"Dravet: Depakine ได้ — Na-blocker Die (ห้าม CBZ, LTG, PHT)"</b>',
guide='Wirrell EC et al. International Consensus on Diagnosis and Management of Dravet Syndrome, Epilepsia 2022; Nelson 22nd ed. (Epilepsy syndromes)',
variants=[
'ทารก 7 เดือนชักซีกซ้าย 30 นาทีหลังวัคซีน เดือนต่อมาชักซีกขวานานอีก → <b>ส่งตรวจยีน SCN1A</b>',
'เด็ก Dravet เพิ่งเปลี่ยนเป็น oxcarbazepine แล้วชักถี่ขึ้นมาก → <b>หยุด Na-channel blocker</b>',
'เด็ก Dravet ได้ valproate อยู่ อาเจียน ซึม ไม่มีไข้ → <b>ตรวจ ammonia, LFT และระดับยา</b>',
'เด็ก Dravet จะเริ่ม fenfluramine เป็นยาเสริมหลังดื้อยา 2 ตัว → <b>ทำ echo ก่อนและระหว่างใช้ยา</b>'])
P[K('14')]=dict(
interp='เด็ก 4 ปีสติปัญญาบกพร่อง <b>ชักหลายแบบ</b> (tonic ตอนหลับ, atypical absence, drop attack) และ EEG <b>slow spike-wave &lt;2.5 Hz</b> — ถามชื่อ epilepsy syndrome',
why='Lennox-Gastaut syndrome (LGS) เป็น developmental and epileptic encephalopathy ที่มักเริ่ม<b>อายุ 18 เดือน–8 ปี (มากสุด 3–5 ปี)</b> วินิจฉัยจากสามอย่าง คือ <b>ชักหลายชนิดโดยต้องมี tonic seizure</b> สติปัญญาหรือพฤติกรรมบกพร่อง และ EEG มี <b>slow spike-wave ≤2.5 Hz</b> ร่วมกับ generalized paroxysmal fast activity ตอนหลับ ราวหนึ่งในห้าหรือมากกว่าเคยเป็น infantile spasms มาก่อน สาเหตุมีทั้ง HIE, TSC, สมองผิดรูป และยีน · ตรงคีย์ในไฟล์ตอบ B ที่จดว่า <b>"tonic-clonic + absence, mental retard"</b>',
wrong=dict(
A='Dravet เริ่มใน<b>ขวบปีแรก</b>ด้วยชักนานเมื่อมีไข้ และ tonic seizure ไม่ใช่ลักษณะเด่น — จะถูกถ้าเป็นเด็ก 14 เดือน <b>เคยชักครึ่งซีก 40 นาทีตอนไข้</b>เมื่ออายุ 6 เดือน และพบ SCN1A variant',
C='Childhood absence เด็กฉลาดปกติ เหม่อสั้น ๆ วันละหลายสิบครั้ง EEG <b>3 Hz spike-wave</b> — จะถูกถ้าเป็นเด็กหญิง 6 ปีเรียนดี <b>หยุดนิ่ง 10 วินาทีแล้วทำต่อทันที</b> กระตุ้นได้ด้วย hyperventilation',
D='Infantile spasms เกิดในวัย 3–12 เดือน EEG เป็น <b>hypsarrhythmia</b> — จะถูกถ้าเป็นทารก 6 เดือน<b>ผงกหัวงอตัวเป็นชุดตอนตื่นนอน</b> และเลิกยิ้มเลิกคว้าของ',
E='Centrotemporal spikes พบในเด็กปกติ ชัก<b>หน้าครึ่งซีกตอนหลับ</b> หายเองในวัยรุ่น — จะถูกถ้าเป็นเด็กชาย 8 ปีเรียนปกติ <b>มุมปากกระตุก น้ำลายไหล</b> พูดไม่ออกหลังหลับไม่นาน'),
trap='เห็นคำว่า <b>absence</b> แล้วเลือก childhood absence epilepsy — ดูสามจุด: <b>สติปัญญา, ชนิดชัก, ความถี่ของ spike-wave</b> (3 Hz = CAE · &lt;2.5 Hz = LGS) absence ของ LGS เริ่มและจบไม่ชัด',
summary=[
'LGS = <b>ชักหลายแบบ (ต้องมี tonic) + สติปัญญาบกพร่อง + slow spike-wave ≤2.5 Hz</b> ชักต่อเนื่องถึงผู้ใหญ่',
'Tonic seizure มักเกิด<b>ตอนหลับ</b> พ่อแม่จึงไม่เห็น ต้องทำ <b>EEG ขณะหลับ</b> ซึ่งจะพบ paroxysmal fast activity',
'<b>Drop attack</b> (tonic หรือ atonic) ทำให้หน้าและศีรษะบาดเจ็บ ควรใส่หมวกกันกระแทกและจัดบ้านให้ปลอดภัย',
'ยาแรก: <b>valproate</b> แล้วเสริม lamotrigine, rufinamide, topiramate, clobazam, cannabidiol หรือ fenfluramine',
'ดื้อยา: <b>ketogenic diet, VNS, corpus callosotomy</b> (ลด drop attack); ถ้ามีรอยโรคเฉพาะที่ให้ประเมินผ่าตัด',
'ระวัง: <b>carbamazepine</b> อาจเพิ่ม drop attack และ absence; benzodiazepine IV อาจกระตุ้น tonic status ได้',
'EEG จำคู่: <b>hypsarrhythmia = IESS · 3 Hz = CAE · &lt;2.5 Hz = LGS · centrotemporal = SeLECTS</b> · 4–6 Hz = JME'],
opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ครบทั้งสามองค์ประกอบ แต่ที่ผู้จดเขียนช่องยาว่า <b>"No drug"</b> ไม่ควรจำ เพราะแม้หายขาดยาก ยายังลด drop attack ได้จริงและต้องรักษา',
mnemonic='<b>"LGS = Lots of seizures, Gets slow (สมองช้า + spike-wave ช้า &lt;2.5 Hz)"</b>',
guide='ILAE Classification of Epilepsy Syndromes with Onset in Childhood (2022); Nelson Textbook of Pediatrics 22nd ed. (Epilepsy syndromes)',
variants=[
'เด็ก LGS ได้ valproate แล้วยังล้มฟุบวันละหลายครั้ง → <b>เสริม rufinamide หรือ clobazam</b>',
'เด็ก LGS เริ่ม lamotrigine เร็ว ขณะได้ valproate แล้วผื่นลอก → <b>SJS หยุด lamotrigine ทันที</b>',
'เด็ก 3 ปีเคยเป็น infantile spasms เริ่มเกร็งทั้งตัวตอนหลับ → <b>สงสัย LGS ทำ sleep EEG</b>',
'เด็ก LGS 10 ปีดื้อยาหลายตัว ล้มหน้าแตกบ่อยมาก → <b>พิจารณา corpus callosotomy หรือ VNS</b>'])
P[K('15')]=dict(
interp='เด็ก<b>ไข้ ซึม และชักเฉพาะที่</b> = encephalitis ที่มีรอยโรคเฉพาะจุด ต้องนึกถึง <b>herpes simplex</b> ก่อน — ถามว่าผื่นแบบใดสนับสนุนเชื้อนี้ ต้องแปลคำบรรยายผื่นเป็นชื่อโรค',
why='HSV-1 เข้าสมองทาง olfactory หรือ trigeminal nerve และชอบทำลาย <b>temporal lobe กับ orbitofrontal</b> จึงเกิด <b>ไข้ ซึม พฤติกรรมเปลี่ยน และ focal seizure</b> ผื่นของ HSV คือ<b>ตุ่มน้ำเล็กเป็นกลุ่มบนฐานแดง</b>ที่ริมฝีปาก ตรวจ MRI, EEG และ CSF ซึ่งมี lymphocyte เด่นและมักมี RBC เพราะสมองส่วนนั้นตายและมีเลือดออก แล้วยืนยันด้วย <b>HSV PCR</b> ต้องเริ่ม <b>acyclovir IV ทันทีโดยไม่รอผล</b> เพราะช้าแล้วตายหรือพิการสูง · ตรงคีย์ในไฟล์ที่ขีดเลือก A ซึ่งจดว่า <b>"บรรยายผื่น herpes"</b> คู่กับคำว่า "ชัก focal"',
wrong=dict(
B='ตุ่มหลายระยะที่ลำตัวคือ <b>varicella</b> อาการสมองที่พบบ่อยกว่าคือเดินเซ — จะถูกถ้าเป็นเด็ก 5 ปีไม่เคยได้วัคซีน คันทั้งตัว 6 วัน แล้ว<b>เดินเซ มือสั่น แต่ยังพูดรู้เรื่อง</b> (cerebellar ataxia)',
C='แผลตื้นที่ tonsillar pillar และเพดานอ่อนคือ <b>herpangina</b> จาก enterovirus — จะถูกถ้าเป็นเด็ก 3 ปี<b>ไข้สูงทันที เจ็บคอ ไม่ยอมกลืน</b> แต่ตื่นดีและไม่ชัก',
D='ตุ่มน้ำที่ฝ่ามือฝ่าเท้าคือ <b>HFMD</b>; EV-A71 ทำให้ก้านสมองอักเสบ — จะถูกถ้าเป็นเด็ก 2 ปีไข้ แผลในปาก <b>ผวาบ่อย เดินเซ HR 180</b> มากกว่าชักเฉพาะที่',
E='Palpable purpura ที่ขาคือ <b>IgA vasculitis</b> ไม่ทำให้ไข้กับซึมโดยทั่วไป — จะถูกถ้าเป็นเด็ก 6 ปี<b>ปวดท้องบิด ข้อเท้าบวมสองข้าง</b> เกล็ดเลือดปกติ และมีเลือดในปัสสาวะ'),
trap='เลือก VZV หรือ HFMD เพราะ<b>ทำให้สมองอักเสบได้เหมือนกัน</b> — ให้เริ่มจากตำแหน่งในสมอง: <b>focal seizure = HSV · เดินเซ = VZV · ผวาและก้านสมอง = EV-A71</b> แล้วค่อยจับคู่กับผื่น',
summary=[
'HSV encephalitis: <b>ไข้ + ซึมหรือพฤติกรรมเปลี่ยน + focal seizure</b> = เริ่ม acyclovir ทันที ก่อนได้ผลตรวจ',
'CSF: <b>lymphocyte เด่น RBC สูง protein สูง น้ำตาลมักปกติ</b>; HSV PCR ไวราว 95% ในผู้ใหญ่ เด็กอาจต่ำกว่า',
'PCR ลบใน <b>72 ชม.แรก</b> แต่ยังสงสัยมาก → ให้ยาต่อและเจาะซ้ำใน 3–7 วัน อย่าหยุดยาจากผลครั้งเดียว',
'Acyclovir นอกวัยทารกแรกเกิด: <b>10–15 mg/kg ทุก 8 ชม. 14–21 วัน</b>; ให้น้ำพอและตาม creatinine กันไตวาย',
'ทารกแรกเกิด: <b>20 mg/kg ทุก 8 ชม. 21 วัน</b> ถ้าเข้าสมอง แล้วกินต่อ 6 เดือน เพราะลดการกำเริบ',
'MRI: <b>T2/FLAIR สูงที่ temporal และ insula</b> ข้างเดียวหรือสองข้าง; ทารกเล็กอาจกระจายนอก temporal lobe',
'อาการกลับมาหลังรักษา 2–8 สัปดาห์: <b>anti-NMDAR encephalitis</b> ให้ส่ง antibody ใน CSF และรักษาด้วยกดภูมิ'],
opinion='เห็นด้วยกับคำตอบ A ตามคีย์ <b>ความมั่นใจสูง</b> สำหรับข้อสอบ แต่ในชีวิตจริง <b>เริมที่ปากไม่ไวและไม่จำเพาะ</b> ผู้ป่วย HSV encephalitis ส่วนใหญ่ไม่มีผื่น จึงห้ามรอเห็นตุ่มก่อนให้ acyclovir',
mnemonic='<b>"Focal + Fever + Fuzzy (ซึม) = HSV → Acyclovir ก่อน PCR"</b>',
guide='IDSA Encephalitis Guideline (2008); AAP Red Book 2024–2027 (Herpes Simplex); Nelson 22nd ed. (Viral encephalitis)',
variants=[
'ทารก 12 วันชัก มีตุ่มน้ำที่หนังศีรษะ แม่ไม่มีประวัติเริม → <b>neonatal HSV ให้ acyclovir</b>',
'เด็ก HSV encephalitis หายแล้ว 4 สัปดาห์ ปากขยับเอง หงุดหงิด → <b>anti-NMDAR encephalitis</b>',
'เด็กได้ acyclovir IV วันที่ 3 แล้ว creatinine ขึ้น 2 เท่า → <b>ให้น้ำเพิ่มและปรับขนาดยา</b>',
'เด็ก atopic dermatitis ไข้ มีตุ่มและแผลเจาะเป็นหลุมทั่วใบหน้าและคอ → <b>eczema herpeticum</b>'])
save(P,'data_ped','zq73D2_01')
