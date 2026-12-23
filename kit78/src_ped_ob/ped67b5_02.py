from _save import save,mkap
K=lambda n:'MDCU67|RoB|'+n
P={}
P[K('112')]=dict(
interp='เด็ก 18 เดือน<b>ไข้สูง 10 วัน ตาแดง ปากแตก ผื่นที่ลำตัว มือเท้าบวม</b> = Kawasaki disease (KD) ที่เข้าสู่ปลายสัปดาห์ที่ 2 — ถามผลเลือดที่คาดว่าจะพบ<b>ในช่วงเวลานี้</b>',
why='KD เป็น vasculitis ของหลอดเลือดขนาดกลาง ช่วงแรก WBC, CRP และ ESR สูงแต่<b>เกล็ดเลือดมักยังปกติ</b> ต่อมา IL-6 กระตุ้นตับให้สร้าง thrombopoietin เกล็ดเลือดจึงเริ่มขึ้น<b>หลังวันที่ 7 และสูงสุดในสัปดาห์ที่ 2–3</b> อาจเกิน 1,000,000/µL แล้วลงใน 4–8 สัปดาห์ ช่วงนี้เป็นเวลาที่ coronary aneurysm ก่อตัวพอดี จึงเสี่ยงลิ่มเลือดและกล้ามเนื้อหัวใจขาดเลือด ไข้ครบ 10 วันยังต้องรีบให้ <b>IVIG 2 g/kg + aspirin</b> และทำ echo · ตรงคีย์ในไฟล์ชุดที่ 1 ที่วง C และทั้งสองชุดจดโรคไว้ว่า <b>"Kawasaki"</b>',
wrong=dict(
A='Atypical lymphocyte คือ CD8 T cell ที่ถูกกระตุ้นจากไวรัส ส่วน KD <b>neutrophil เด่น</b> — จะถูกถ้าเป็นวัยรุ่น 15 ปีไข้ 10 วัน <b>ทอนซิลมีฝ้าขาว ต่อมหลังคอโต ม้ามโต</b> จาก EBV infectious mononucleosis',
B='KD มัก WBC <b>≥15,000/µL</b> ไม่ใช่ต่ำ ถ้าต่ำให้ทบทวนการวินิจฉัย — จะถูกถ้าเป็นเด็ก 7 ปีไข้สูง 4 วัน หน้าแดง ปวดท้อง อาเจียน <b>tourniquet test บวก</b> จาก dengue',
D='ANA ใช้หา autoimmune disease และ<b>มักลบใน KD</b> — จะถูกถ้าเป็นเด็กหญิง 13 ปีไข้ต่ำเรื้อรัง <b>ผื่นรูปผีเสื้อ แผลในปาก ข้ออักเสบ proteinuria</b> สงสัย SLE',
E='KD อักเสบมาก ESR จึงมัก <b>≥40 mm/hr</b> — จะถูกถ้าเป็นเด็ก KD ที่ไข้ไม่ลง <b>ม้ามโต เกล็ดเลือด 60,000 ferritin 8,000</b> จาก macrophage activation syndrome ซึ่ง fibrinogen ต่ำทำให้ ESR ตก'),
trap='จำว่า KD <b>เกล็ดเลือดสูง</b>แต่ลืมเรื่องเวลา — ในสัปดาห์แรกค่าอาจปกติ และห้ามใช้เกล็ดเลือดปกติตัดโรค ให้<b>นับวันของไข้</b>ก่อนแปลผล ที่วันที่ 10 จึงคาดว่าสูงแล้ว',
summary=[
'เวลาใน KD: <b>วันที่ 1–10 ไข้และอักเสบ · สัปดาห์ที่ 2–3 เกล็ดเลือดสูงและนิ้วลอก</b> · สัปดาห์ที่ 6–8 ESR กลับปกติ',
'เกณฑ์: <b>ไข้ ≥5 วัน + 4 ใน 5</b> คือ ตาแดงไม่มีขี้ตา ปากลิ้นแดง ผื่น มือเท้าบวมแดง ต่อมคอโต ≥1.5 cm',
'ผลเลือดที่ช่วยราย incomplete: <b>ซีด WBC ≥15,000 platelet ≥450,000 หลังวันที่ 7 albumin ≤3 ALT สูง</b> และ pyuria',
'IVIG <b>2 g/kg หยดเดียว 10–12 ชั่วโมง</b> ภายใน 10 วัน ลด coronary aneurysm จากราว 25% เหลือราว 4%',
'มาหลังวันที่ 10: ยังให้ IVIG ถ้า<b>มีไข้ต่อหรือมี aneurysm ร่วมกับ CRP สูง</b> เพราะการอักเสบยังดำเนินอยู่',
'Aspirin: ช่วงไข้ให้ขนาดต้านอักเสบ แล้วลดเป็น <b>3–5 mg/kg/วัน จนครบ 4–6 สัปดาห์</b> และ echo ปกติ',
'Echo: <b>ตอนวินิจฉัย, 1–2 สัปดาห์ และ 4–6 สัปดาห์</b>หลังรักษา ดู coronary Z-score; ≥2.5 ถือว่าเป็น aneurysm'],
opinion='เห็นด้วยกับคีย์ C <b>ความมั่นใจสูง</b> — ไข้วันที่ 10 ตรงช่วงที่เกล็ดเลือดเริ่มสูง คีย์ชุดที่ 2 จดเพียงชื่อโรคโดยไม่วงช้อย ต้นฉบับเว้นว่างตรงอาการ เว็บเติม <b>red eyes</b> และแต่งช้อย E',
mnemonic='<b>"KD: สัปดาห์แรกขาวขึ้น (WBC) · สัปดาห์สองเกล็ดขึ้น (platelet)"</b>',
guide='AHA Scientific Statement: Update on Diagnosis and Management of Kawasaki Disease (2024); Nelson Textbook of Pediatrics 22nd ed. (Kawasaki disease)',
variants=[
'เด็ก KD ได้ IVIG ครบแล้ว 36 ชั่วโมงยังไข้ 39 °C → <b>IVIG-resistant ให้การรักษาขั้นที่สองและ echo ซ้ำ</b>',
'เด็กหาย KD กิน aspirin อยู่ สัมผัสเพื่อนเป็นไข้หวัดใหญ่ → <b>ปรึกษาเรื่องพัก aspirin และใช้ยาอื่นแทน เพราะเสี่ยง Reye syndrome</b>',
'เด็ก KD ไข้วันที่ 6 platelet 320,000 อาการครบเกณฑ์ → <b>ให้ IVIG เลย ไม่รอให้เกล็ดเลือดสูง</b>',
'เด็กหลัง KD สัปดาห์ที่ 3 coronary Z-score 11 → <b>giant aneurysm ให้ aspirin + anticoagulant</b>'])
P[K('113')]=dict(
interp='เด็ก AML หลัง induction <b>ANC ราว 120/µL ไข้ไม่ลงหลังได้ยาปฏิชีวนะกว้างรวม 6 วัน เพาะเชื้อลบ</b> = persistent febrile neutropenia — ถามการรักษาที่ต้องเพิ่ม',
why='ANC = 1,000 × 12% = <b>120/µL</b> จึงเสี่ยงติดเชื้อสูง ยาปฏิชีวนะครอบคลุม Pseudomonas แล้วแต่ไข้ยังอยู่ ต้องคิดถึง <b>invasive fungal disease</b> โดยเฉพาะ Candida และ Aspergillus เพราะเพาะเชื้อจากเลือดพลาดได้บ่อย แนวทางเด็กให้เริ่ม <b>empirical antifungal เมื่อไข้ ≥96 ชั่วโมง</b>ในกลุ่มเสี่ยงสูง คือ AML, high-risk ALL, relapse และหลังปลูกถ่ายไขกระดูก ยาที่แนะนำคือ <b>caspofungin หรือ liposomal amphotericin B</b> พร้อมทำ CT ปอด · ตรงคีย์ในไฟล์ที่ไฮไลต์ B จด <b>"กลุ่ม Aspergillus"</b> และชุดที่ 1 เติมว่า "ไข้เกิน 4–7 d"',
wrong=dict(
A='ยาต้านไวรัสใช้เมื่อ<b>มีรอยโรคหรือผลตรวจชี้</b> ไม่ให้เพราะไข้อย่างเดียว — จะถูกถ้าเป็นเด็ก AML มีไข้ร่วมกับ<b>ตุ่มน้ำเจ็บเป็นกลุ่มที่ปากและก้น</b> PCR HSV บวก ต้องให้ acyclovir',
C='เคมีบำบัดรอบใหม่ขณะ ANC 120 และยังติดเชื้อ<b>จะกดไขกระดูกซ้ำจนอันตราย</b> — จะถูกถ้าเป็นเด็ก AML <b>ไข้ลง เชื้อหมด ANC 1,800 platelet 150,000</b> ไขกระดูกสงบแล้ว ถึงรอบ consolidation',
D='หยุดยาขณะ ANC ต่ำและยังไข้เสี่ยง <b>septic shock</b> — จะถูกถ้าเป็นเด็ก ALL <b>ไข้ลงเกิน 24 ชั่วโมง เพาะเชื้อลบ 48 ชั่วโมง และ ANC เริ่มฟื้น</b> จึงหยุดยาแล้วเฝ้าดูต่อได้',
E='ยาลดไข้แรง ๆ <b>แค่บดบังไข้</b> ไม่รักษาเหตุ และ NSAID เสี่ยงเลือดออกเมื่อเกล็ดเลือด 14,000 — จะถูกถ้าเป็นเด็กเกล็ดเลือดต่ำที่<b>ไข้หนาวสั่นเล็กน้อยระหว่างให้เลือด</b> ตรวจแล้วไม่มี hemolysis'),
trap='เห็นเพาะเชื้อลบแล้วคิดว่า<b>ไม่ติดเชื้อ</b> จึงหยุดยา หรือเปลี่ยนยาปฏิชีวนะไปเรื่อย ๆ — ในเด็กเสี่ยงสูงให้<b>นับชั่วโมงของไข้</b> ครบ 96 ชั่วโมงต้องหาเชื้อราและเริ่มยาโดยไม่รอผลยืนยัน',
summary=[
'Febrile neutropenia: <b>ไข้ ≥38.3 °C ครั้งเดียว หรือ ≥38.0 °C นาน 1 ชม. + ANC &lt;500</b> หรือกำลังจะต่ำกว่า 500',
'ชั่วโมงแรก: hemoculture แล้วให้ <b>antipseudomonal β-lactam ภายใน 60 นาที</b> เช่น cefepime, pip-tazo, meropenem',
'เพิ่ม <b>vancomycin</b> เมื่อช็อก ผิวหนังติดเชื้อ สาย catheter ติดเชื้อ หรือสงสัยเชื้อดื้อ ไม่ให้เป็นประจำทุกราย',
'หาเชื้อราเมื่อไข้ ≥96 ชม.: <b>CT ปอด</b> ± ultrasound ท้อง; ปอดมี nodule หรือ halo sign ชวนคิดถึง Aspergillus',
'เลือกยา: <b>caspofungin พิษต่อไตน้อย · L-AmB ครอบคลุมกว้างรวม Mucorales</b> แต่ต้องตาม K, Mg และ creatinine',
'พบ invasive aspergillosis แล้ว: ใช้ <b>voriconazole หรือ isavuconazole</b> เป็นหลัก แล้ววัดระดับยา voriconazole',
'ป้องกันรอบหน้า: เด็ก AML ที่คาดว่า neutropenia ลึกและนานควรได้ <b>antifungal prophylaxis ที่คลุมเชื้อราสาย</b>'],
opinion='เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — ไข้รวม 6 วันเกินเกณฑ์ <b>96 ชั่วโมง</b>ของแนวทางเด็กปี 2023 ตัวเลข 4–7 วันที่จดในคีย์จึงเข้ากันได้ เว็บเพียงแปลโจทย์เป็นอังกฤษ ไม่ได้เปลี่ยนเนื้อหา',
mnemonic='<b>"ไข้ + ANC ต่ำ: 1 ชั่วโมงให้ยาฆ่าเชื้อ · 96 ชั่วโมงคิดถึงเชื้อรา"</b>',
guide='Guideline for the Management of Fever and Neutropenia in Pediatric Patients With Cancer and HCT Recipients: 2023 Update (J Clin Oncol); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก ALL ไข้ 39 °C ANC 80 เพิ่งมาถึง ER ความดันปกติ → <b>hemoculture + cefepime ภายใน 1 ชั่วโมง</b>',
'เด็ก AML neutropenia ปวดท้องน้อยขวา ถ่ายเหลว CT ผนัง cecum หนา → <b>typhlitis งดอาหารและให้ยาที่คลุม anaerobe</b>',
'เด็ก AML ไข้วันที่ 7 CT ปอดมี nodule ล้อมด้วยฝ้า galactomannan บวก → <b>invasive aspergillosis ให้ voriconazole</b>',
'เด็กหลัง ANC ฟื้นยังไข้ ปวดชายโครงขวา ตับมีจุดหลายจุด → <b>chronic disseminated candidiasis</b>'])
P[K('115')]=dict(
interp='เด็ก 2 ปีไข้ ท้องเสีย เลือดกำเดาและจ้ำเลือด <b>platelet 23,000 ร่วมกับ PT, PTT, TT ยาวและ schistocyte</b> = DIC จากการติดเชื้อ — ถามการแก้<b>เลือดที่กำลังออก</b>',
why='ใน DIC การติดเชื้อกระตุ้น tissue factor เกิดลิ่มเลือดเล็กทั่วตัว จึง<b>ใช้ทั้งเกล็ดเลือดและ clotting factor จนหมด</b> เม็ดเลือดแดงถูกลิ่มเฉือนเป็น schistocyte ส่วน TT ยาวบอกว่า fibrinogen ต่ำหรือมี FDP มาก เมื่อ<b>เลือดออกและ platelet &lt;50,000</b> ให้ platelet ราว 10 mL/kg พร้อม <b>FFP 10–15 mL/kg</b> และเติม cryoprecipitate ถ้า fibrinogen ยัง &lt;150 mg/dL ควบคู่กับรักษาต้นเหตุ · ตรงคีย์ในไฟล์ที่ไฮไลต์ A โดยลายมือเดิมจดว่าคล้าย <b>"Hemolytic uremic syndrome"</b> แต่ชุดที่ 1 แก้เป็น <b>"DIC"</b> ซึ่งถูกกว่า เพราะ HUS ไม่ทำให้ PT/PTT ยาว',
wrong=dict(
B='Plasma exchange เอา<b>แอนติบอดีต่อ ADAMTS13 ออกและเติมเอนไซม์</b> ไม่ใช่การรักษา DIC — จะถูกถ้าเป็นวัยรุ่น 15 ปีจ้ำเลือด สับสน มี schistocyte <b>PT/PTT ปกติ ADAMTS13 3%</b> จาก immune TTP',
C='อุดจมูกห้ามเลือดเฉพาะที่ได้แต่<b>ไม่แก้การขาดเกล็ดเลือดและ factor</b> จุดอื่นจึงออกต่อ — จะถูกถ้าเป็นเด็ก 6 ปีแข็งแรง เลือดกำเดาไหลข้างเดียว <b>บีบจมูกครบ 15 นาทีแล้วไม่หยุด</b> CBC และ coagulogram ปกติ',
D='PRC เพิ่ม Hb แต่<b>ไม่มีเกล็ดเลือดหรือ factor</b> และ Hb 9 ยังไม่ถึงเกณฑ์ให้ในเด็กที่คงที่ — จะถูกถ้าเป็นเด็ก 2 ปีได้ platelet และ FFP จนเลือดหยุดแล้ว <b>Hb 5.5 ซีด ชีพจรเร็ว</b>',
E='Tranexamic acid ยับยั้งการละลายลิ่มเลือด ใน DIC จากติดเชื้ออาจทำให้<b>ลิ่มค้างจนอวัยวะขาดเลือด</b> — จะถูกถ้าเป็นเด็ก hemophilia A ที่ได้ factor VIII แล้ว <b>เลือดซึมหลังถอนฟัน</b>'),
trap='เห็น<b>ท้องเสีย + schistocyte + platelet ต่ำ</b>แล้วตอบ HUS จึงคิดว่าห้ามให้เกล็ดเลือด — ดู <b>PT/PTT/TT ก่อน</b> ถ้ายาวคือ DIC ถ้าปกติจึงเป็น HUS หรือ TTP',
summary=[
'DIC: <b>platelet ต่ำ PT/aPTT/TT ยาว fibrinogen ต่ำ D-dimer สูง</b> ร่วมกับโรคต้นเหตุ เช่น sepsis หรือมะเร็ง',
'เทียบ: <b>HUS/TTP มี schistocyte แต่ PT/aPTT ปกติ</b>; HUS ไตวายเด่น ส่วน TTP เกล็ดเลือดต่ำมากและ ADAMTS13 &lt;10%',
'ให้ platelet ใน DIC: <b>&lt;50,000 เมื่อเลือดออกหรือทำหัตถการ</b>; ถ้าไม่มีเลือดออกใช้เกณฑ์ต่ำกว่าคือ &lt;10,000–20,000',
'FFP <b>10–15 mL/kg</b> มี factor ทุกตัว; cryoprecipitate เข้มข้นด้วย <b>fibrinogen, factor VIII, vWF, XIII</b>',
'ไม่ให้ส่วนประกอบของเลือดเพื่อ<b>แก้ตัวเลขอย่างเดียว</b> ในเด็กที่อาการคงที่ไม่มีเลือดออกและไม่ต้องทำหัตถการ',
'ต้นเหตุสำคัญที่สุด: <b>ยาปฏิชีวนะภายใน 1 ชม. ถ้าช็อก สารน้ำ และ hemoculture</b> พร้อมตรวจ coagulogram ซ้ำทุก 6–8 ชม.',
'Spherocyte พบร่วมได้จากเม็ดเลือดแดงที่ถูกเฉือน แต่ถ้าเด่นให้ส่ง <b>DAT เพื่อแยก AIHA หรือ Evans syndrome</b>'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — PT, PTT และ TT ยาวพร้อมเลือดออกเข้ากับ DIC ต้นฉบับช้อย A เขียนแค่ platelet transfusion เว็บเติม <b>FFP</b> และคำว่า alone ในช้อยอื่น ให้ตรงแนวทางรักษา',
mnemonic='<b>"Schistocyte: PT ยาว = DIC (ให้ plt + FFP) · PT ปกติ = HUS/TTP"</b>',
guide='ISTH Guidance for Diagnosis and Treatment of DIC (2013); Nelson Textbook of Pediatrics 22nd ed. (Disseminated intravascular coagulation)',
variants=[
'เด็ก DIC เลือดออก ได้ FFP แล้ว fibrinogen ยัง 70 mg/dL → <b>cryoprecipitate</b> แล้วตรวจซ้ำ',
'เด็ก 3 ปีถ่ายเป็นเลือดแล้วปัสสาวะน้อย schistocyte PT ปกติ ไม่มีเลือดออก → <b>HUS ดูแลประคับประคอง</b>',
'วัยรุ่นเลือดออกตามไรฟัน smear พบ blast มี Auer rod ร่วมกับ DIC → <b>APL ให้ ATRA ทันทีโดยไม่รอผลยีน</b>',
'เด็ก 4 ปีจ้ำเลือดหลังเป็นหวัด platelet 8,000 PT/PTT ปกติ smear ไม่มี schistocyte → <b>ITP</b>'])
save(P,'data_ped','zq67B5_02')
