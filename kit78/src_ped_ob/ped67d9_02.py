from _save import save,mkap
K=lambda n:'MDCU67|RoD|'+n
P={}
P[K('H1')]=dict(
interp='ทารก 10 เดือน<b>ความดันสูง มีก้อนเหนือไต 6 cm และ urine VMA สูง</b> = เนื้องอกที่สร้าง catecholamine จาก adrenal medulla — ถามการวินิจฉัยจากตำแหน่งและสารในปัสสาวะ',
why='Neuroblastoma มาจาก <b>neural crest</b> ที่ adrenal medulla หรือ sympathetic chain เป็นมะเร็งที่พบบ่อยที่สุดในขวบปีแรก เซลล์สร้าง catecholamine แล้วสลายเป็น <b>VMA และ HVA</b> ซึ่งสูงในปัสสาวะราว 90% ความดัน 120/80 สูงกว่าเกณฑ์ของทารก มักเกิดจากก้อน<b>กดหลอดเลือดไตจนกระตุ้น renin</b> และบางส่วนจาก catecholamine ต้องทำ MIBG scan ไขกระดูกสองข้าง และตัดชิ้นเนื้อดู <b>MYCN</b> อายุ &lt;18 เดือนพยากรณ์ดีกว่าเด็กโต และก้อนระยะต้นอาจแค่ผ่าตัดออก · ตรงคีย์ในไฟล์ที่ไฮไลต์ช้อย <b>"Neuroblastoma"</b>',
wrong=dict(
B='Wilms tumor มาจาก<b>เนื้อไตเอง</b> เห็น claw sign ความดันสูงได้จาก renin แต่ <b>VMA ปกติ</b> — จะถูกถ้าเป็นเด็ก 3 ปีสบายดี แม่คลำได้<b>ก้อนเรียบข้างเดียวไม่ข้ามแนวกลาง</b> มี hematuria',
C='Hepatoblastoma อยู่ใน<b>ตับ และ AFP สูงมาก</b> ไม่เกี่ยวกับ VMA — จะถูกถ้าเป็นทารก 10 เดือนเคยคลอดก่อนกำหนดน้ำหนักน้อย มี<b>ก้อนที่ตับกลีบขวา AFP 200,000 ng/mL</b>',
D='ALL เป็นโรคของไขกระดูก ทำให้<b>ซีด จ้ำเลือด ไข้ ตับม้ามโต</b> ไม่ใช่ก้อนเหนือไต — จะถูกถ้าเป็นเด็ก 4 ปีซีด ปวดกระดูก platelet 15,000 และ<b>ไขกระดูกมี lymphoblast 80%</b>',
E='Burkitt lymphoma โตเร็วเป็นวัน มักอยู่<b>แถว ileocecal หรือขากรรไกร</b> LDH และ uric acid สูง — จะถูกถ้าเป็นเด็กชาย 7 ปี<b>ท้องโตเร็วใน 2 สัปดาห์ ลำไส้กลืนกัน</b> ชิ้นเนื้อเห็น starry sky'),
trap='เห็น<b>ก้อนในท้องกับความดันสูง</b>แล้วเลือก Wilms เพราะสองโรคนี้ความดันสูงได้เหมือนกัน — ตัวตัดสินคือ <b>ตำแหน่งเหนือไตและ VMA สูง</b> ส่วน Wilms งอกจากตัวไต',
summary=[
'ก้อนท้องกับ marker: <b>neuroblastoma–VMA/HVA · hepatoblastoma–AFP · germ cell–AFP/β-hCG</b> · Wilms ไม่มี marker',
'CT: neuroblastoma <b>มี calcification โอบหลอดเลือด ดันไตลง</b>; Wilms ดันเนื้อไตเป็น claw และลามเข้า renal vein',
'การลาม: <b>ไขกระดูก กระดูก ตับ ผิวหนัง เบ้าตา</b> จึงมาด้วยปวดกระดูก ไข้ ซีด หรือ raccoon eyes ได้',
'Stage MS: อายุ <b>&lt;18 เดือน ลามแค่ผิวหนัง ตับ ไขกระดูก (&lt;10%)</b> หลายรายยุบเองได้ แต่ตับโตมากอาจหายใจลำบาก',
'พยากรณ์แย่: <b>MYCN amplification, อายุ ≥18 เดือนที่แพร่กระจาย, 11q deletion</b> และ histology แบบ unfavorable',
'Paraneoplastic: <b>opsoclonus-myoclonus</b> (ตาเต้น แขนขากระตุก) และถ่ายเหลวเรื้อรังจาก VIP; Horner เมื่อก้อนอยู่ที่คอหรืออก',
'รักษาตามความเสี่ยง: <b>ต่ำ = เฝ้าดูหรือผ่าตัด</b> · สูง = เคมี ผ่าตัด autologous SCT ฉายแสง และ anti-GD2'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — อายุ ตำแหน่ง suprarenal และ <b>VMA สูง</b> ชี้ตรงกันทั้งหมด Pheochromocytoma ก็ทำให้ VMA สูงได้ แต่พบน้อยมากในทารกและไม่มีในช้อย เว็บเติมแค่ช้อย E',
mnemonic='<b>"Neuro = เหนือไต VMA สูง ข้ามกลาง · Wilms = ในไต claw ไม่ข้าม"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Neuroblastoma); International Neuroblastoma Risk Group (INRG) Staging System',
variants=[
'เด็ก 18 เดือนตาเต้นไปมา แขนขากระตุก เดินเซ CSF ปกติ → <b>opsoclonus-myoclonus หาก้อน neuroblastoma</b>',
'ทารก 3 เดือนตับโต ตุ่มสีน้ำเงินที่ผิวหนัง ก้อน adrenal เล็ก MYCN ปกติ → <b>stage MS เฝ้าดูใกล้ชิดได้</b>',
'เด็ก 3 ปีไม่มีม่านตา (aniridia) พบก้อนที่ไตซ้าย → <b>Wilms tumor จาก WT1 (WAGR syndrome)</b>',
'วัยรุ่น 14 ปีปวดหัวเหงื่อออกใจสั่นเป็นพัก BP 180/110 → <b>pheochromocytoma ตรวจ metanephrine</b>'])
P[K('H2')]=dict(
interp='เด็ก 4 ปีสบายดี มี petechiae 2 วัน <b>platelet 27,000/µL</b> แต่ eosinophil 14% และไขกระดูกมี megakaryocyte มาก — ถามว่าเลือดออกจาก<b>จำนวน</b>หรือ<b>หน้าที่</b>ของเกล็ดเลือด',
why='แยกด้วย<b>จำนวนเกล็ดเลือด</b> ใน ITP แอนติบอดีต่อ GPIIb/IIIa ทำให้ม้ามเก็บเกล็ดเลือดไปทำลาย จึง &lt;100,000/µL และไขกระดูกเร่งสร้าง <b>megakaryocyte เพิ่ม</b> ตรงกับ 27,000/µL ส่วน APDE เกล็ดเลือดขาด granule <b>จำนวนจึงปกติแต่ bleeding time ยาว</b> เหมือน MDCU77 RoA ที่ platelet 160,000 Eosinophil ในข้อนี้ราว 1,000/µL พบได้จาก<b>พยาธิหรือภูมิแพ้</b>ที่บังเอิญมีร่วม จึงควรตรวจอุจจาระด้วย แต่ไม่เปลี่ยนการวินิจฉัย · คีย์ในไฟล์ไฮไลต์ B <b>"APDE"</b> แต่เว็บตอบ A เพราะเกล็ดเลือดต่ำชัดเจน ซึ่งไม่เข้ากับ APDE',
wrong=dict(
B='APDE มี eosinophil สูงและจ้ำเหมือนกัน แต่<b>นับเกล็ดเลือดได้ปกติ</b> เสียแค่หน้าที่ — จะถูกถ้าเป็นเด็ก 5 ปีจ้ำที่แขนขา <b>platelet 240,000 eosinophil 15% bleeding time ยาว</b> ตรวจพบไข่พยาธิ',
C='HES ต้องมี eosinophil <b>≥1,500/µL ต่อเนื่องและทำลายอวัยวะ</b> ข้อนี้ราว 1,000/µL และเด็กสบายดี — จะถูกถ้าเป็นเด็ก 10 ปี eosinophil 9,000/µL นานหลายเดือน <b>หัวใจล้มเหลว</b> หาสาเหตุอื่นไม่พบ',
D='Aplastic anemia ไขกระดูก<b>ฝ่อและ megakaryocyte ลดลง</b> พร้อมต่ำหลายสาย — จะถูกถ้าเป็นเด็ก 8 ปีซีดและมีไข้ <b>Hb 6 ANC 300 platelet 10,000</b> ไขกระดูกมีแต่ไขมัน',
E='Leukemia ไขกระดูกเต็มไปด้วย <b>blast ≥20%</b> เบียด megakaryocyte จนน้อย — จะถูกถ้าเป็นเด็ก 4 ปี<b>ไข้ ปวดขา ตับม้ามโต Hb 7 platelet 20,000</b> และ smear มี blast'),
trap='เห็น <b>eosinophil สูงกับจ้ำ</b> ในเด็กไทยแล้วตอบ APDE ทันที — ดู platelet ก่อนเสมอ: <b>ต่ำกว่า 100,000 = ปัญหาจำนวน</b> คิดถึง ITP; ปกติแต่ยังมีจ้ำ = ปัญหาหน้าที่ จึงคิดถึง APDE',
summary=[
'ลำดับคิดเด็กมีจ้ำ: <b>platelet count → PT/aPTT → การทำงานของเกล็ดเลือด (PFA-100 หรือ aggregation)</b>',
'APDE: <b>เกล็ดเลือดปกติ + eosinophil สูง + bleeding time ยาว</b> smear อาจเห็นเกล็ดเลือดซีดเพราะไม่มี granule',
'ITP: <b>platelet &lt;100,000 สายเดียว</b> เด็กดูดี ไม่มีตับม้ามโต; ไขกระดูกปกติหรือ megakaryocyte เพิ่ม',
'รายแบบฉบับ<b>ไม่ต้องเจาะไขกระดูก</b> ทำเมื่อมีสายอื่นผิดปกติ ปวดกระดูก ตับม้ามโต หรือรักษาแล้วไม่ตอบสนอง',
'คำนวณ AEC = <b>WBC × %eosinophil</b> เช่น 7,200 × 14% = 1,008/µL; เริ่มเรียกว่าสูงเมื่อเกิน 500/µL',
'Eosinophil สูงในเด็กไทย: <b>พยาธิ ภูมิแพ้ ยา</b> ตรวจอุจจาระแล้วรักษาตามผล ไม่เปลี่ยนการวินิจฉัย ITP',
'เลือดออกแค่ผิวหนัง: <b>สังเกตอาการ งด NSAID และกีฬาปะทะ</b> (ASH 2019) แม้ platelet ต่ำกว่า 30,000/µL'],
opinion='เห็นด้วยกับคำตอบเว็บ A ซึ่งต่างจากคีย์ที่ไฮไลต์ B <b>ความมั่นใจสูง</b> — platelet 27,000 กับ megakaryocyte เพิ่มเข้ากับ ITP ส่วน <b>APDE ต้องมีเกล็ดเลือดปกติ</b> คีย์น่าจะยึดแค่ eosinophil สูง',
mnemonic='<b>"APDE = เกล็ดครบแต่ไม่ทำงาน · ITP = เกล็ดหาย แต่ที่เหลือทำงานดี"</b>',
guide='ASH 2019 Guidelines for Immune Thrombocytopenia; Nelson Textbook of Pediatrics 22nd ed. (Platelet and blood vessel disorders)',
variants=[
'เด็ก 6 ปีจ้ำที่ขา platelet 280,000 eosinophil 18% PT/aPTT ปกติ → <b>APDE ตรวจอุจจาระและให้ความมั่นใจ</b>',
'เด็ก ITP platelet 20,000 พบไข่พยาธิตัวกลมในอุจจาระ → <b>ถ่ายพยาธิ และดูแล ITP ตามระดับเลือดออก</b>',
'ทารกชาย 8 เดือน eczema ติดเชื้อบ่อย platelet 25,000 ขนาดเล็ก → <b>Wiskott-Aldrich syndrome</b>',
'เด็กสบายดี ไม่มีจ้ำเลย เครื่องนับ platelet 30,000 smear เกาะกลุ่ม → <b>pseudothrombocytopenia ตรวจซ้ำด้วย citrate</b>'])
P[K('H3')]=dict(
interp='เด็ก 8 ปี AML หลัง induction <b>ANC 120 ไข้ไม่ลงแม้ได้ยาปฏิชีวนะรวม 6 วัน</b> เพาะเชื้อลบทุกแห่ง = persistent febrile neutropenia เสี่ยงสูง — ถามก้าวต่อไป',
why='เด็ก AML มี neutrophil ต่ำมากและนาน เยื่อบุลำไส้ถูกเคมีบำบัดทำลาย และมีสายสวน จึงเสี่ยง <b>Candida และ Aspergillus</b> ยา ceftriaxone ไม่คลุม Pseudomonas การเปลี่ยนเป็น meropenem จึงถูกต้อง แต่ไข้ยังอยู่อีก 3 วัน เพาะเชื้อลบ<b>ไม่ตัดเชื้อรา</b> เพราะ Aspergillus แทบไม่ขึ้นใน hemoculture แนวทางเด็กปี 2023 ให้เริ่ม <b>empirical antifungal เมื่อไข้ ≥96 ชั่วโมง</b> ในกลุ่มเสี่ยงสูง ด้วย <b>caspofungin หรือ liposomal amphotericin B</b> พร้อม CT ปอด · ตรงคีย์ในไฟล์ที่ไฮไลต์ช้อย <b>"add anti fungal"</b>',
wrong=dict(
A='ยาต้านไวรัสให้เมื่อ<b>มีรอยโรคหรือ PCR บวก</b> ไม่ใช่เพราะไข้ลอย ๆ — จะถูกถ้าเป็นเด็ก AML ANC 100 ช่วงระบาด มี<b>ไข้ ไอ PCR influenza บวก</b> ต้องเริ่ม oseltamivir ทันที',
C='หยุดยาขณะ ANC 120 และยังไข้ เสี่ยง<b>ช็อกจากเชื้อแกรมลบ</b>ในไม่กี่ชั่วโมง — จะถูกถ้าเป็นเด็ก ALL <b>ไข้ลงเกิน 24 ชั่วโมง เพาะเชื้อลบครบ 48 ชั่วโมง</b> และ ANC กำลังฟื้น',
D='ให้เคมีบำบัดต่อขณะไขกระดูกยังไม่ฟื้นและ<b>คุมการติดเชื้อไม่ได้</b> เพิ่มโอกาสเสียชีวิต — จะถูกถ้าเป็นเด็ก AML ที่<b>remission แล้ว ไม่มีไข้ ANC 2,000 platelet 160,000</b> ถึงรอบ consolidation',
E='ยาลดไข้และแก้แพ้<b>บดบังอาการโดยไม่ฆ่าเชื้อ</b> และ NSAID เสี่ยงเลือดออกเมื่อ platelet 14,000 — จะถูกถ้าเป็นเด็กที่<b>คันและมีลมพิษเล็กน้อยขณะรับเกล็ดเลือด</b> ความดันปกติ'),
trap='เห็น<b>เพาะเชื้อลบทุกแห่ง</b>แล้วคิดว่าไม่ติดเชื้อจึงหยุดยา หรือเปลี่ยนยาปฏิชีวนะไปเรื่อย ๆ — ให้นับ<b>ชั่วโมงที่ไข้ยังอยู่</b>: เกิน 96 ชั่วโมงใน AML ต้องคิดถึงเชื้อรา',
summary=[
'ANC: <b>&lt;500 = รุนแรง · &lt;100 = รุนแรงมาก</b> ยิ่งต่ำและนานเกิน 7–10 วัน ยิ่งเสี่ยงเชื้อราแพร่กระจาย',
'ยาตั้งต้นต้อง<b>คลุม Pseudomonas</b>: cefepime, piperacillin-tazobactam หรือ carbapenem; ceftriaxone ไม่คลุม',
'กลุ่มเสี่ยงเชื้อราสูง: <b>AML, high-risk ALL, relapse, หลัง allogeneic HSCT</b> และได้ steroid ขนาดสูงต่อเนื่อง',
'หาแหล่งเชื้อรา: <b>CT ปอดแม้ไม่มีอาการไอ</b> และพิจารณา ultrasound ท้องดูตับ ม้าม ไต; ตรวจ sinus เมื่อมีอาการ',
'ไข้ต่อเนื่องแต่อาการคงที่ <b>ไม่ต้องเพิ่มยาปฏิชีวนะเพราะไข้อย่างเดียว</b>; ถ้าทรุดให้ขยายให้คลุมเชื้อดื้อยา',
'ผลข้างเคียง: <b>amphotericin B – ไตเสีย K และ Mg ต่ำ</b> · echinocandin – เอนไซม์ตับสูง โดยรวมทนยาได้ดีกว่า',
'ดูแลร่วม: <b>platelet &lt;10,000 หรือมีไข้/เลือดออกให้พิจารณาเติม</b> ใช้เลือดฉายรังสี และห้ามสวนหรือวัดไข้ทางก้น'],
opinion='เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — เป็นโจทย์เดียวกับ MDCU67 RoB ไข้รวม 6 วันเกิน <b>96 ชั่วโมง</b> ต่างกันแค่ยาตัวแรกในข้อนี้คือ ceftriaxone ซึ่งไม่ใช่ยาที่ควรเริ่ม แต่ไม่เปลี่ยนคำตอบ',
mnemonic='<b>"FN: 1 ชม. ให้ยาคลุม Pseudomonas · 96 ชม. ไข้ยังอยู่ให้ยาเชื้อรา"</b>',
guide='Guideline for the Management of Fever and Neutropenia in Pediatric Patients With Cancer and HCT Recipients: 2023 Update (J Clin Oncol); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก AML ไข้ ANC 50 ความดัน 70/30 ตัวเย็น → <b>NSS bolus + meropenem ± aminoglycoside และ vancomycin</b>',
'เด็ก AML ไข้หนาวสั่นทุกครั้งที่ใช้สายสวน hemoculture ขึ้น Candida → <b>echinocandin ถอดสาย และตรวจตา</b>',
'เด็ก ALL neutropenia หน้าบวมข้างเดียว เพดานปากมีแผ่นดำ → <b>mucormycosis ให้ L-AmB และผ่าตัดด่วน</b>',
'เด็ก AML ได้ cefepime 2 วัน ไข้ยังมีแต่ดูดี เพาะเชื้อลบ → <b>ให้ยาเดิมต่อ ยังไม่ถึงเวลาเพิ่มยาเชื้อรา</b>'])
P[K('H4')]=dict(
interp='เด็กชาย 2 ปี<b>ซีดมากร่วมกับเหลือง</b> Hb 6.7 WBC และ platelet ปกติ smear มี <b>bite cell กับ nucleated RBC</b> = hemolysis จาก oxidative stress — ถามโรคต้นเหตุ',
why='ซีด เหลือง แต่ WBC กับ platelet ปกติ คือ<b>เม็ดเลือดแดงแตก ไม่ใช่ไขกระดูกฝ่อ</b> NRBC แปลว่าไขกระดูกเร่งส่งเซลล์อ่อนออกมา ตัวชี้โรคคือ <b>bite cell</b> เมื่อขาด G6PD เซลล์สร้าง NADPH ไม่พอ รักษา glutathione ไว้ต้าน oxidant ไม่ได้ Hb ตกตะกอนเป็น <b>Heinz body</b> แล้วม้ามกัดออกจนแหว่ง โรคเป็น <b>X-linked</b> จึงพบมากในเด็กชายและพบบ่อยในไทย ให้ถามประวัติติดเชื้อ ยา ถั่วปากอ้า และลูกเหม็น หยุดตัวกระตุ้น ให้น้ำพอ แล้วให้เลือดเมื่อซีดมากหรือมีอาการ · ตรงคีย์ในไฟล์ที่ไฮไลต์ช้อย <b>"G6PD deficiency"</b>',
wrong=dict(
B='HS เซลล์เสียเยื่อหุ้มจนเป็น<b>ก้อนกลมไม่มีจุดซีดตรงกลาง</b> ไม่แหว่ง — จะถูกถ้าเป็นเด็ก 5 ปีเหลืองเป็นพัก ๆ <b>ม้ามโต พ่อเคยตัดถุงน้ำดีตั้งแต่อายุน้อย</b> smear มี spherocyte และ MCHC สูง',
C='AIHA เกิดจาก<b>แอนติบอดีเกาะผิวเม็ดเลือดแดง</b> smear เป็น spherocyte — จะถูกถ้าเป็นเด็ก 3 ปีซีดเหลืองเร็วหลังเป็นหวัด <b>DAT บวก IgG และ C3</b> ต้องเริ่ม prednisolone',
D='HbH ซีดเรื้อรังแบบ<b>เม็ดเล็ก Hb ราว 8–10</b> smear มี target cell — จะถูกถ้าเป็นเด็ก 2 ปีซีดเล็กน้อยมานาน ม้ามโต <b>MCV 58 และเห็น inclusion body แบบลูกกอล์ฟ</b> ใน supravital stain',
E='DBA ไขกระดูก<b>ไม่สร้างเม็ดเลือดแดง</b> จึงไม่เหลืองและไม่มี NRBC — จะถูกถ้าเป็นทารก 3 เดือนซีดมาก <b>reticulocyte 0.1% MCV สูง</b> หัวแม่มือมีสามข้อ'),
trap='เด็กไทยซีดเหลืองแล้วตอบ <b>thalassemia</b> ทันที — ให้ดู<b>รูปเม็ดเลือดแดง</b>: bite หรือ blister cell ชี้ G6PD และเด็ก G6PD จะปกติดีก่อนเจอตัวกระตุ้น ไม่ซีดเรื้อรังและไม่โตช้า',
summary=[
'แยกซีดเร็ว: <b>reticulocyte สูง + เหลือง = แตกหรือเสียเลือด</b> · reticulocyte ต่ำ = ไม่สร้าง เช่น DBA, TEC, parvovirus',
'Bite cell และ blister cell บอก <b>oxidative hemolysis</b> ยืนยันด้วย Heinz body จากการย้อม supravital',
'ตัวกระตุ้น: <b>ติดเชื้อพบบ่อยที่สุด</b> รองมาคือถั่วปากอ้า primaquine, dapsone, rasburicase และลูกเหม็น (naphthalene)',
'ระดับเอนไซม์ช่วงแตกอาจ<b>ปกติลวง</b> เพราะ reticulocyte มี G6PD สูง ให้ตรวจซ้ำหลังอาการหายแล้ว 2–3 เดือน',
'แลปที่สนับสนุน: <b>LDH และ indirect bilirubin สูง haptoglobin ต่ำ DAT ลบ</b> ปัสสาวะสีเข้มจาก hemoglobin',
'ให้เลือด: <b>PRC ราว 10 mL/kg เมื่อ Hb &lt;7 หรือหัวใจทำงานหนัก</b> ให้น้ำพอและติดตามปัสสาวะกับ creatinine',
'ป้องกัน: <b>บัตรรายการยาที่ต้องเลี่ยง</b> แจ้งแพทย์ทุกครั้ง; ไม่ต้องกินธาตุเหล็กประจำและไม่ต้องตัดม้าม'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — bite cell ในเด็กชายไทยชี้ G6PD ชัด ต้นฉบับมีช้อยเดียว <b>B–E เว็บแต่งเอง</b> จึงใช้ฝึกแยกโรคได้ แต่ไม่ใช่ช้อยจริงของข้อสอบเดิม',
mnemonic='<b>"Bite = ม้ามกัด Heinz body = G6PD"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Glucose-6-phosphate dehydrogenase deficiency); WHO working group on G6PD deficiency classification (2022)',
variants=[
'เด็กชาย G6PD ปกติดี ต้องรักษา P. vivax ให้หายขาด → <b>เลี่ยง primaquine ขนาดปกติทุกวัน ปรึกษาสูตรสัปดาห์ละครั้ง</b>',
'เด็กเป็น HbH มีไข้ Hb ลดจาก 9 เหลือ 5 เหลืองขึ้นเร็ว → <b>HbH crisis ให้เลือดและหาเหตุติดเชื้อ</b>',
'เด็กขาด G6PD ตัวเขียว SpO2 85% เลือดสีช็อกโกแลตหลังได้ dapsone → <b>เลี่ยง methylene blue ใช้ vitamin C</b>',
'เด็กชายวัดระดับ G6PD ได้ปกติขณะซีดเหลือง แต่ smear มี bite cell ชัด → <b>ตรวจซ้ำใน 2–3 เดือน</b>'])
save(P,'data_ped','zq67D9_02')
