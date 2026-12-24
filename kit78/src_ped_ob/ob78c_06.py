from _save import save,mkap
P={}
K=lambda n:f'MDCU78|RoC|{n}'
P[K('อื่น ๆ 4')]=dict(
interp="ทารกแรกเกิด <b>เพศชาย hydronephrosis สองข้างร่วมกับท่อไตโตสองข้าง</b> — ถามการวินิจฉัย ท่อไตที่โตทั้งสองข้างบอกว่าจุดอุดอยู่ต่ำกว่าท่อไต คือที่คอกระเพาะปัสสาวะหรือท่อปัสสาวะ",
why="<b>Posterior urethral valves (PUV)</b> เป็นเยื่อผิดปกติใน prostatic urethra พบเฉพาะเพศชาย ขวางปัสสาวะตั้งแต่ในครรภ์ แรงดันย้อนทำให้กระเพาะปัสสาวะหนา ท่อไตและไตโตทั้งสองข้าง และเป็นสาเหตุอุดกั้นทางเดินปัสสาวะส่วนล่างที่พบบ่อยสุดในทารกชาย US อาจเห็น <b>keyhole sign</b> ยืนยันด้วย VCUG แล้วใส่สายสวนก่อน ตามด้วย valve ablation · ตรงคีย์ในไฟล์ที่ตอบ <b>\"A\"</b> ผู้จดเขียนว่า <b>\"Posterior urethral reflux\"</b> ซึ่งเว็บตีความเป็น valves",
wrong=dict(
B="UPJ obstruction อุดที่รอยต่อกรวยไตกับท่อไต ไตจึงโตแต่ <b>ท่อไตไม่โต</b> และมักเป็นข้างเดียว — จะถูกถ้าเป็นทารกที่ US เห็น <b>กรวยไตซ้ายโต 20 mm ท่อไตมองไม่เห็น</b> กระเพาะปัสสาวะปกติ",
C="MCDK เป็นถุงน้ำหลายขนาด <b>ไม่ต่อถึงกันและไม่มีเนื้อไตทำงาน</b> ท่อไตมักตีบ — จะถูกถ้าเป็นทารกคลำได้ก้อนที่เอวข้างเดียว US เห็นถุงน้ำคล้ายพวงองุ่น และ <b>สแกนไตไม่พบการทำงาน</b>",
D="ARPKD ทำให้ไต <b>โตขาวทั้งสองข้างจากถุงน้ำเล็กมาก</b> ไม่ใช่กรวยไตโต — จะถูกถ้าเป็นทารกน้ำคร่ำน้อย ไตใหญ่ echogenic สองข้าง ความดันสูง และมี <b>congenital hepatic fibrosis</b>",
E="ไม่มีไตทั้งสองข้างจะไม่มีปัสสาวะ จึงไม่มีอะไรให้โป่ง — จะถูกถ้าเป็นทารก <b>แทบไม่มีน้ำคร่ำตั้งแต่ 18 สัปดาห์</b> ไม่เห็นไตและกระเพาะปัสสาวะ หน้าแบบ Potter และปอดไม่โต"),
trap="เห็น hydronephrosis แล้วตอบ <b>UPJ obstruction</b> เพราะพบบ่อยที่สุด — ให้ดู <b>ท่อไตโตไหม และเป็นกี่ข้าง</b> ถ้าท่อไตโตสองข้างในเด็กชาย จุดอุดต้องอยู่ใต้กระเพาะปัสสาวะ และต้องคิดถึง PUV ก่อน",
summary=["PUV: <b>เพศชาย + ไตและท่อไตโตสองข้าง + กระเพาะปัสสาวะหนา</b> ± น้ำคร่ำน้อย",
"US ในครรภ์: <b>keyhole sign</b> (กระเพาะปัสสาวะโตและ posterior urethra โป่ง)",
"หลังคลอด: ปัสสาวะพุ่งอ่อนหรือหยด คลำกระเพาะปัสสาวะได้ ติดเชื้อ หรือ <b>Cr สูง</b>",
"วินิจฉัยด้วย <b>voiding cystourethrogram (VCUG)</b> และพบ vesicoureteral reflux ร่วมบ่อย",
"รักษา: <b>ใส่สายสวน แก้เกลือแร่และติดเชื้อ → endoscopic valve ablation</b>",
"ระดับอุด: <b>กรวยไตโตอย่างเดียว = UPJ · ท่อไตโตด้วย = UVJ หรือ reflux · สองข้าง + bladder = PUV</b>",
"พยากรณ์แย่: <b>น้ำคร่ำน้อยก่อน 24 สัปดาห์</b> และ Cr ต่ำสุดในขวบปีแรก &gt;0.8–1 mg/dL"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b>สำหรับโจทย์ในเว็บที่เติมว่าเป็นเพศชาย แต่ต้นฉบับเขียน reflux ซึ่ง <b>ไม่ใช่ชื่อโรคจริง</b> และเขียนแค่ \"เด็ก\" ถ้าเป็นเพศหญิงต้องคิดถึง vesicoureteral reflux หรือ ureterocele แทน",
variants=["ทารกชายปัสสาวะหยด ไตโตสองข้าง Cr 2.5 ทำอะไรก่อน → <b>ใส่สายสวนปัสสาวะแล้วทำ VCUG</b>",
"เด็กหญิง 2 ปี UTI ซ้ำ ท่อไตโตสองข้าง → <b>vesicoureteral reflux ยืนยันด้วย VCUG</b>",
"ทารกไตซ้ายโต ท่อไตปกติ ไม่มีอาการ → <b>UPJ obstruction ติดตาม US และ diuretic renogram</b>",
"ทารกชายหน้าท้องย่น อัณฑะไม่ลง ท่อไตโต → <b>prune belly syndrome</b>"],
mnemonic="<b>\"ชาย + สองข้าง + ท่อไตโต = Valve ที่ท่อปัสสาวะ\"</b>",
guide="Nelson Textbook of Pediatrics 22nd ed. 2024 (Obstruction of the Urinary Tract); Campbell-Walsh-Wein Urology 12th ed. 2021 (Posterior Urethral Valves)")

P[K('อื่น ๆ 5')]=dict(
interp="ถามระยะพัฒนาการของปอดทารกที่ <b>26 สัปดาห์</b> — เป็นความจำเรื่องช่วงเวลา แต่ 26 สัปดาห์อยู่ตรงรอยต่อของสองระยะ จึงต้องรู้ว่าตำราแบ่งช่วงอย่างไร",
why="ปอดพัฒนา 5 ระยะ: embryonic → pseudoglandular → canalicular → terminal sac (saccular) → alveolar ระยะ <b>terminal sac เริ่มราว 24–26 สัปดาห์</b> ปลายท่อขยายเป็นถุงผนังบาง หลอดเลือดฝอยเข้ามาชิด และ type II pneumocyte เริ่มหลั่ง surfactant ทารกจึงเริ่มมีโอกาสรอด ตำราที่ให้ canalicular จบที่ 25–26 สัปดาห์จึงจัด 26 สัปดาห์เป็น terminal sac · ตรงคีย์ในไฟล์ที่ตอบ <b>\"B\"</b> จากช้อยเดิม A–D โดยช้อย E ในไฟล์ว่าง",
wrong=dict(
A="Canalicular ราว <b>16–26 สัปดาห์</b> เป็นช่วงสร้าง respiratory bronchiole และหลอดเลือด จึงซ้อนกันพอดีที่ปลายช่วง — จะถูกถ้าเป็นทารก <b>22 สัปดาห์</b> ที่ผิวแลกก๊าซยังหนาและแทบไม่มี surfactant",
C="Alveolar เริ่มราว <b>36 สัปดาห์และดำเนินต่อหลังคลอดหลายปี</b> — จะถูกถ้าเป็นเด็กอายุ <b>1 ปี</b> ที่ถุงลมแท้ยังเพิ่มจำนวนอยู่ ซึ่งเป็นเหตุให้ปอดของทารกก่อนกำหนดยังฟื้นได้บางส่วน",
D="Pseudoglandular ราว <b>5–16 สัปดาห์</b> แตกแขนงหลอดลมถึง terminal bronchiole แลกก๊าซไม่ได้เลย — จะถูกถ้าเป็นทารก <b>12 สัปดาห์</b> ช่วงที่ไส้เลื่อนกะบังลมรบกวนการแตกแขนง",
E="Embryonic ราว <b>4–7 สัปดาห์</b> เป็นช่วงที่ lung bud งอกจาก foregut — จะถูกถ้าเป็นตัวอ่อน <b>5 สัปดาห์</b> ที่ถ้าแยกหลอดลมกับหลอดอาหารไม่ขาดจะเกิด tracheoesophageal fistula"),
trap="จำว่า canalicular จบที่ <b>26 สัปดาห์</b> แล้วเลือก A เพราะเลขตรงกัน — ให้ยึดว่า <b>terminal sac เริ่ม 24 สัปดาห์</b> ซึ่งเป็นเส้นที่ทารกเริ่มรอดได้ อายุ 26 สัปดาห์จึงเลยเส้นนี้มาแล้ว",
summary=["Embryonic <b>4–7 สัปดาห์</b>: lung bud งอกจาก foregut → ผิดปกติได้ TEF",
"Pseudoglandular <b>5–16 สัปดาห์</b>: แตกแขนงถึง terminal bronchiole ยังหายใจไม่ได้",
"Canalicular <b>16–26 สัปดาห์</b>: respiratory bronchiole และหลอดเลือดฝอยเพิ่มขึ้น",
"Terminal sac (saccular) <b>24–26 สัปดาห์ถึงราว 36 สัปดาห์</b>: ถุงผนังบางและเริ่มมี surfactant",
"Alveolar <b>36 สัปดาห์ถึงวัยเด็ก</b>: ถุงลมแท้เพิ่มจำนวนหลังคลอดมากที่สุดใน 2–3 ปีแรก",
"Surfactant เริ่มสร้าง <b>20–24 สัปดาห์</b> พอใช้ราว 35 สัปดาห์ จึงให้ steroid ก่อน 34 สัปดาห์",
"ปอดต้องการ <b>น้ำคร่ำ การหายใจในครรภ์ และที่ว่างในอก</b>; ขาดข้อใดเกิด pulmonary hypoplasia"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจปานกลาง</b> — 26 สัปดาห์อยู่ตรงรอยต่อ บางเล่มนับ canalicular ถึง 26–28 สัปดาห์ ซึ่งจะตอบ A ได้ ตำรา embryology ที่ใช้กันมากเริ่ม terminal sac ที่ <b>24 หรือ 26 สัปดาห์</b> จึงหนุนคีย์มากกว่า",
variants=["ทารก 20 สัปดาห์ น้ำเดิน ปอดอยู่ระยะใด → <b>canalicular เสี่ยง pulmonary hypoplasia</b>",
"ทารก 32 สัปดาห์ ปอดอยู่ระยะใด → <b>terminal sac (saccular)</b>",
"ทารก 14 สัปดาห์ มีไส้เลื่อนกะบังลม กระทบระยะใด → <b>pseudoglandular แตกแขนงน้อยลง</b>",
"ทารกคลอด 25 สัปดาห์ ใช้เครื่องช่วยหายใจนานจนเป็นโรคปอดเรื้อรัง → <b>bronchopulmonary dysplasia</b>"],
mnemonic="<b>\"Every Pulmonologist Can See Alveoli\"</b> = Embryonic · Pseudo · Canalicular · Saccular · Alveolar",
guide="Moore, Persaud & Torchia, The Developing Human 11th ed. (Respiratory System); Langman's Medical Embryology 14th ed. (Respiratory System)")

P[K('อื่น ๆ 6')]=dict(
interp="การตรวจ <b>sensitivity 95% specificity 90%</b> ใช้ในประชากรที่ <b>ความชุก 5%</b> — ถาม PPV โดยประมาณ ต้องตั้งตาราง 2×2 เพราะ PPV ขึ้นกับความชุก ไม่ได้เท่ากับ sensitivity",
why="สมมติ 1,000 คน เป็นโรค 50 คน ตรวจบวกจริง 95% = <b>47.5 คน</b> ไม่เป็นโรค 950 คน บวกลวง 10% = <b>95 คน</b> ดังนั้น PPV = 47.5 ÷ (47.5 + 95) = <b>33.3%</b> แม้การตรวจดูดี แต่โรคพบน้อย คนไม่เป็นมีมากจึงบวกลวงมากกว่าบวกจริงสองเท่า ผลบวกต้องยืนยันซ้ำ · คีย์ในไฟล์เขียน <b>\"A\"</b> ซึ่งในแถวนั้นคือ 33% ตรงกับช้อย B ของเว็บที่ใช้ช้อย 5 ข้อจาก Tab 1",
wrong=dict(
A="5% คือความชุก หรือโอกาสเป็นโรค <b>ก่อนตรวจ</b> — จะถูกถ้าเป็นการตรวจที่ไม่มีประโยชน์เลย เช่น <b>sensitivity 50% specificity 50%</b> ในประชากรเดียวกัน ซึ่งผลบวกไม่เปลี่ยนความน่าจะเป็น",
C="50% ต้องมีบวกจริงเท่ากับบวกลวง — จะถูกถ้าใช้การตรวจเดิมในกลุ่มที่ <b>ความชุกราว 10%</b> (บวกจริง 95 ต่อบวกลวง 90 ใน 1,000 คน) หรือมี specificity 95% ที่ความชุก 5%",
D="75% ต้องมีบวกจริงเป็นสามเท่าของบวกลวง — จะถูกถ้าใช้การตรวจเดิมใน <b>คลินิกเฉพาะทางที่ความชุกราว 24%</b> ซึ่งคนมาตรวจมีอาการหรือปัจจัยเสี่ยงอยู่แล้ว",
E="90% คือค่า specificity ไม่ใช่ PPV — จะถูกถ้าใช้การตรวจเดิมในกลุ่มที่ <b>ความชุกราว 50%</b> (บวกจริง 475 ต่อบวกลวง 50 ใน 1,000 คน) เช่น ผู้ป่วยที่อาการเข้าได้ชัดเจน"),
trap="เห็น <b>sensitivity 95%</b> แล้วคิดว่าผลบวกต้องเป็นโรคเกือบแน่ — sensitivity อ่านจากคนป่วย ส่วน PPV อ่านจาก <b>คนที่ผลบวก</b> ให้คูณความชุกเข้าไปทุกครั้ง โรคที่พบน้อย PPV จะต่ำเสมอ",
summary=["<b>PPV = TP ÷ (TP + FP)</b> · NPV = TN ÷ (TN + FN) อ่านจากคนที่รู้ผลตรวจแล้ว",
"<b>Sensitivity = TP ÷ คนป่วยทั้งหมด</b> · specificity = TN ÷ คนไม่ป่วยทั้งหมด ไม่ขึ้นกับความชุก",
"ความชุกสูงขึ้น → <b>PPV เพิ่ม NPV ลด</b>; ความชุกต่ำลงให้ผลตรงข้าม",
"วิธีคิดเร็ว: สมมติ <b>1,000 คน</b> แล้วเติมตาราง 2×2 ทีละช่อง",
"LR+ = sens ÷ (1 − spec) = 0.95 ÷ 0.10 = <b>9.5</b>; LR− = 0.05 ÷ 0.90 = 0.06",
"NPV ของข้อนี้ = 855 ÷ 857.5 = <b>99.7%</b> ผลลบจึงใช้ตัดโรคได้ดี",
"เพิ่ม PPV โดย <b>คัดกรองกลุ่มเสี่ยงสูง</b> หรือตรวจยืนยันด้วยวิธี specificity สูง"],
opinion="เห็นด้วยกับคีย์ <b>ความมั่นใจสูง</b> — คำนวณได้ 33.3% ตรงค่า ตัวอักษรในคีย์เป็น A เพราะลำดับช้อยในแถวนั้นต่างจากเว็บ และถ้าใช้ sensitivity 90% ตาม Tab 1 จะได้ <b>ราว 32%</b> ซึ่งยังตอบ 33% เหมือนกัน",
variants=["Sens 90% spec 90% ความชุก 1% PPV ราวเท่าใด → <b>8% (9 ÷ 108)</b>",
"การตรวจเดิมย้ายไปใช้ในกลุ่มเสี่ยงสูง ค่าใดเพิ่มขึ้น → <b>PPV เพิ่ม ส่วน sensitivity คงเดิม</b>",
"NIPT trisomy 21 บวกในหญิง 25 ปี ขั้นต่อไป → <b>เสนอ CVS/amniocentesis เพราะ PPV ไม่ใช่ 99%</b>",
"ต้องการตัดโรคออกให้มั่นใจเมื่อผลลบ เลือกการตรวจแบบใด → <b>sensitivity สูง (SnNout)</b>"],
mnemonic="<b>\"PPV ตามความชุก (Prevalence) · Sens/Spec ไม่ตาม\"</b>",
guide="Gordis Epidemiology 6th ed. 2019 (Assessing the Validity and Reliability of Diagnostic and Screening Tests)")

P[K('อื่น ๆ 7')]=dict(
interp="ถามคำบรรยายที่ตรงกับ <b>clinical trial phase III</b> — ช้อยเรียงระยะการพัฒนายาตั้งแต่สัตว์ทดลองถึงหลังวางขาย ต้องจับคู่ <b>คำถามหลักและจำนวนคน</b> ของแต่ละระยะ",
why="Phase III คือการยืนยันว่ายา <b>ได้ผลและปลอดภัยในผู้ป่วยจำนวนมาก</b> หลายร้อยถึงหลายพันคน มักเป็น <b>randomized controlled trial</b> เทียบกับยาหลอกหรือยามาตรฐาน และเป็นข้อมูลหลักที่ใช้ขอขึ้นทะเบียน จำนวนคนมากทำให้เห็นผลข้างเคียงที่พบไม่บ่อยได้ดีกว่าระยะก่อน แต่ผลที่หายากมากยังต้องรอ phase IV · ตรงคีย์ในไฟล์ที่ตอบ <b>\"B\"</b> ซึ่งเขียน normal population เว็บใช้คำว่า <b>large population</b> ตาม Tab 1",
wrong=dict(
A="การเฝ้าระวังหลังวางขายคือ <b>phase IV</b> หาผลข้างเคียงที่พบน้อยหรือเกิดระยะยาว — จะถูกถ้าเป็นการติดตามผู้ใช้วัคซีน <b>1 ล้านคนหลังขึ้นทะเบียน</b> เพื่อหาภาวะที่พบ 1 ในแสน",
C="ความปลอดภัยและขนาดยาในอาสาสมัครสุขภาพดีคือ <b>phase I</b> ราว 20–100 คน — จะถูกถ้าเป็นการให้ยาใหม่ในคน <b>เป็นครั้งแรก</b> เพิ่มขนาดทีละขั้นและเจาะดูระดับยา",
D="ผู้ป่วยราวร้อยถึงสองสามร้อยคนเพื่อดูแนวโน้มผลและหาขนาดที่เหมาะคือ <b>phase II</b> — จะถูกถ้าเป็นการทดลองยาลดความดัน <b>3 ขนาดในผู้ป่วย 200 คน</b> เพื่อเลือกขนาดไปต่อ",
E="การทดสอบในสัตว์หรือเซลล์คือ <b>preclinical</b> ยังไม่นับเป็น phase ในคน — จะถูกถ้าเป็นการดู <b>พิษต่อตัวอ่อนในหนูและกระต่าย</b> ก่อนยื่นขอทดลองในมนุษย์"),
trap="สลับ phase II กับ III เพราะทั้งคู่วัด efficacy — ให้ดู <b>จำนวนคนและจุดประสงค์</b>: II หาแนวโน้มและขนาดในคนน้อย ส่วน <b>III ยืนยันเทียบกับมาตรฐานในคนมาก</b> แล้วใช้ขึ้นทะเบียน",
summary=["Preclinical: <b>เซลล์และสัตว์ทดลอง</b> ดูพิษและกลไกก่อนขออนุญาตทดลองในคน",
"Phase I: <b>20–100 คน สุขภาพดี</b> ดูความปลอดภัย ขนาดยา pharmacokinetics (ยามะเร็งใช้ผู้ป่วย)",
"Phase II: <b>ผู้ป่วยราว 100–300 คน</b> ดูแนวโน้มผลและเลือกขนาดที่เหมาะ",
"Phase III: <b>ผู้ป่วยหลายร้อยถึงหลายพัน แบบ RCT</b> ยืนยันผล ใช้ขอขึ้นทะเบียน",
"Phase IV: <b>หลังวางขาย</b> หาผลข้างเคียงหายาก ผลระยะยาว และผลในกลุ่มที่ไม่เคยศึกษา",
"Randomization ลด <b>confounding และ selection bias</b>; blinding ลด measurement bias",
"<b>Intention-to-treat</b> วิเคราะห์ตามกลุ่มที่สุ่มได้ เพื่อรักษาผลของการสุ่ม แม้ผู้ป่วยหยุดยา"],
opinion="เห็นด้วยกับคีย์ B <b>ความมั่นใจสูง</b> — แก่นของ phase III คือยืนยัน efficacy และ safety ในคนจำนวนมาก คำว่า <b>normal population ในคีย์คลาดเคลื่อน</b> เพราะศึกษาในผู้ที่เป็นโรคหรือกลุ่มเป้าหมาย ไม่ใช่อาสาสมัครสุขภาพดี",
variants=["ยาใหม่เทียบยามาตรฐานใน 3,000 คน แบบสุ่ม ก่อนขึ้นทะเบียน → <b>phase III</b>",
"พบตับวายจากยา 1 ใน 50,000 หลังวางขาย 2 ปี → <b>phase IV</b>",
"ให้ยาใหม่ในชายสุขภาพดี 30 คน เพิ่มขนาดทีละขั้น → <b>phase I</b>",
"ผู้ป่วยถูกสุ่มได้ยาแต่ไม่กิน วิเคราะห์อยู่กลุ่มใด → <b>กลุ่มยา ตาม intention-to-treat</b>"],
mnemonic="<b>\"I ปลอดภัย · II ได้ผลไหม · III ดีกว่าเดิมไหม · IV ขายแล้วเป็นไง\"</b>",
guide="U.S. FDA: The Drug Development Process, Step 3 Clinical Research; ICH E8(R1): General Considerations for Clinical Studies (2021)")

P[K('Gyn Anatomy 1')]=dict(
interp="ถามเส้นประสาทหลักที่รับความรู้สึกผิวหนัง <b>mons pubis</b> — บริเวณนี้อยู่ด้านหน้าสุดของ vulva จึงได้เส้นจาก lumbar plexus ไม่ใช่จาก sacral ซึ่งเป็นตัวลวงหลัก",
why="Vulva ส่วนหน้ากับส่วนหลังได้เส้นประสาทคนละที่ ส่วนหน้าคือ mons pubis และ labia majora ด้านหน้าได้จาก <b>ilioinguinal nerve (L1)</b> ซึ่งผ่าน inguinal canal ออกทาง superficial ring แล้วให้ <b>anterior labial branch</b> โดยมี iliohypogastric และ genital branch ของ genitofemoral ช่วยบางส่วน ส่วนหลังกับ perineum ได้จาก pudendal (S2–4) pudendal block จึงไม่ชาบริเวณนี้ · ตรงคีย์ในไฟล์ที่ตอบ <b>\"A\"</b> ช้อย A–D เป็นของต้นฉบับ",
wrong=dict(
B="Pudendal (S2–4) เลี้ยง <b>clitoris, labia ส่วนหลัง, perineum และ external anal sphincter</b> — จะถูกถ้าเป็นหญิงคลอดที่ต้องเย็บฝีเย็บ และต้องหาเส้นที่ <b>ฉีดยาชาใกล้ ischial spine</b>",
C="Inferior rectal เป็นแขนงของ pudendal เลี้ยง <b>ผิวรอบทวารหนักและ external anal sphincter</b> — จะถูกถ้าเป็นหญิงปวดรุนแรงจาก <b>thrombosed external hemorrhoid</b> ใต้ dentate line",
D="Genitofemoral (L1–2) แขนง genital ช่วยเลี้ยง <b>labia majora ด้านหน้าส่วนน้อย</b> และแขนง femoral เลี้ยงต้นขาด้านหน้าส่วนบน — จะถูกถ้าเป็นหญิงชา <b>ผิวใต้ inguinal ligament</b> หลังเลาะต่อมน้ำเหลืองเหนือ psoas",
E="Obturator (L2–4) เลี้ยง <b>ผิวด้านในต้นขาและกล้ามเนื้อ adductor</b> — จะถูกถ้าเป็นหญิงหลังเลาะต่อมน้ำเหลืองในเชิงกรานแล้ว <b>หุบขาไม่ได้และชาด้านในต้นขา</b>"),
trap="ท่องว่า <b>vulva = pudendal</b> แล้วเลือก B — ให้แบ่งหน้ากับหลัง: <b>หน้า (mons) = L1 ilioinguinal</b> ส่วนหลังและ perineum = S2–4 pudendal ซึ่งเป็นเหตุให้ผ่าหรือตัดชิ้นเนื้อด้านหน้าต้องฉีดชาเพิ่ม",
summary=["ผิวหนังด้านหน้า (mons, labia majora หน้า): <b>ilioinguinal (L1) ± iliohypogastric, genitofemoral</b>",
"ผิวหนังด้านหลังและ perineum: <b>pudendal (S2–4)</b> ผ่าน posterior labial และ inferior rectal",
"Ilioinguinal บาดเจ็บจาก <b>แผล Pfannenstiel ที่ยาวเลยขอบ rectus</b> หรือ trocar ด้านล่างข้าง",
"อาการเส้นถูกรัด: <b>ปวดแสบร้าวไปขาหนีบและ mons</b> ดีขึ้นเมื่อฉีดยาชาที่จุดกดเจ็บ",
"Pudendal block: เข็มใกล้ <b>ischial spine/sacrospinous ligament</b> ชา perineum แต่ไม่กันเจ็บมดลูก",
"เจ็บครรภ์ระยะแรก <b>T10–L1</b>; ระยะที่สองเพิ่ม <b>S2–4</b> จากการยืดของ perineum",
"Femoral nerve บาดเจ็บจาก <b>retractor กดหรืองอสะโพกมาก</b> → เหยียดเข่าไม่ได้"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ตรงตำรากายวิภาคทั่วไป เว็บเติมคำว่า <b>main</b> เพราะ genitofemoral และ iliohypogastric ก็ช่วยเลี้ยงบริเวณใกล้กัน แต่ ilioinguinal เป็นตัวหลักที่ข้อสอบถาม",
variants=["หลังผ่าคลอดแผลยาว ปวดแสบร้าวไป mons และขาหนีบซ้าย → <b>ilioinguinal nerve entrapment</b>",
"ต้องเย็บฝีเย็บ ผู้ป่วยไม่มี epidural เลือก block ใด → <b>pudendal nerve block</b>",
"หลังเลาะต่อมน้ำเหลือง obturator fossa หุบขาอ่อนแรง → <b>obturator nerve injury</b>",
"หลังตัดมดลูกใช้ retractor นาน เหยียดเข่าไม่ได้ เข่าทรุด → <b>femoral nerve injury</b>"],
mnemonic="<b>\"หน้า = Ilioinguinal L1 · หลัง = Pudendal S2–4\"</b>",
guide="Berek & Novak's Gynecology 17th ed. 2025 (Anatomy); Gray's Anatomy for Students 5th ed. (Perineum)")

P[K('Gyn Anatomy 2')]=dict(
interp="ถามต่อมน้ำเหลืองหลักที่รับน้ำเหลืองจาก <b>ยอดมดลูก (fundus)</b> — มดลูกแต่ละส่วนระบายไปคนละกลุ่ม ให้คิดตามหลอดเลือดที่เลี้ยงส่วนนั้น",
why="น้ำเหลืองเดินย้อนตามหลอดเลือดแดง ยอดมดลูกได้เลือดร่วมจาก <b>ovarian artery</b> ซึ่งออกจาก aorta ระดับ L2 น้ำเหลืองจึงขึ้นไปกับหลอดเลือดรังไข่ใน infundibulopelvic ligament สู่ <b>para-aortic (lumbar) nodes</b> เหมือนรังไข่กับท่อนำไข่ ส่วนตัวมดลูกล่างและปากมดลูกลงสู่ต่อมในเชิงกราน มะเร็งเยื่อบุที่อยู่ยอดมดลูกจึงข้ามไป para-aortic ได้ · ตรงคีย์ในไฟล์ที่ตอบ <b>\"C\"</b> = Para aortic ช้อย A–D เป็นของต้นฉบับ",
wrong=dict(
A="Internal iliac รับจาก <b>ปากมดลูก ช่องคลอดส่วนบน และตัวมดลูกส่วนล่าง</b> ตาม uterine artery — จะถูกถ้าเป็นการหาต่อมจาก <b>cervix</b> ร่วมกับ obturator และ external iliac",
B="External iliac เป็นทางหลักของ <b>ตัวมดลูกและปากมดลูก</b>ที่ผ่าน broad ligament — จะถูกถ้าเป็นหญิงมะเร็งเยื่อบุที่ <b>ฉีด ICG ที่ปากมดลูก</b> แล้วหา sentinel node ซึ่งพบบ่อยที่สุดบริเวณนี้",
D="Superficial inguinal รับจาก vulva ช่องคลอดส่วนล่าง และ <b>มุมมดลูกใกล้ round ligament</b> เพียงเล็กน้อย — จะถูกถ้าเป็นหญิงมะเร็ง vulva ลึก 3 mm ที่ต้อง <b>ประเมินต่อมขาหนีบ</b>",
E="Presacral รับจาก <b>ปากมดลูกด้านหลัง</b>ผ่าน uterosacral ligament และจาก rectum — จะถูกถ้าเป็นมะเร็งปากมดลูกที่ <b>ลามไปทาง uterosacral ligament</b>"),
trap="ท่องว่า <b>มดลูก = iliac nodes</b> ซึ่งจริงกับตัวมดลูกและปากมดลูก — โจทย์เจาะจง <b>fundus</b> ให้โยงไปที่ ovarian artery จาก aorta จึงเป็น para-aortic และจำข้อยกเว้น round ligament → inguinal",
summary=["Fundus, รังไข่, ท่อนำไข่ → <b>para-aortic nodes</b> ตาม ovarian vessel",
"ตัวมดลูก → <b>external iliac</b>; ปากมดลูก → <b>obturator, internal/external iliac, presacral</b>",
"มุมมดลูกตาม round ligament → <b>superficial inguinal nodes</b>",
"ช่องคลอด: <b>บน → iliac · ล่างใต้ hymen → inguinal</b>",
"Vulva → <b>superficial inguinal → deep femoral (Cloquet) → external iliac</b>",
"มะเร็งเยื่อบุมดลูก: ปัจจุบันใช้ <b>sentinel node mapping ด้วย ICG</b> แทนการเลาะทั้งหมดในหลายราย",
"FIGO 2023: ต่อมในเชิงกราน = <b>IIIC1 · para-aortic = IIIC2</b> พยากรณ์แย่กว่า"],
opinion="เห็นด้วยกับคีย์ C <b>ความมั่นใจสูง</b> — ตำรากายวิภาคให้ fundus ไป para-aortic เป็นหลัก ในทางคลินิก <b>การแพร่ไป para-aortic โดยไม่ผ่านเชิงกรานพบน้อย</b> แต่ข้อสอบถามทางระบายตามกายวิภาค",
variants=["มะเร็งปากมดลูกระยะต้น กระจายต่อมใดก่อน → <b>obturator และ iliac nodes ในเชิงกราน</b>",
"มะเร็ง vulva ข้างขวาห่าง midline ลึก 2 mm → <b>sentinel node ที่ขาหนีบขวา</b>",
"มะเร็งรังไข่ กระจายทางน้ำเหลืองไปที่ใดก่อน → <b>para-aortic nodes ระดับ renal vessel</b>",
"มะเร็งช่องคลอดส่วนล่างหนึ่งในสาม → <b>inguinal nodes</b>"],
mnemonic="<b>\"Fundus ขึ้นฟ้า (Aorta) · Cervix ลงข้าง (Iliac) · Vulva ออกขาหนีบ\"</b>",
guide="Berek & Novak's Gynecology 17th ed. 2025 (Anatomy; Uterine Cancer); Gray's Anatomy for Students 5th ed. (Pelvis)")

P[K('Gyn Anatomy 3')]=dict(
interp="ถามว่า <b>pudendal nerve</b> ผ่าน canal ใดใน perineum — ข้อกายวิภาคตรงตัว แต่ต้นฉบับใช้ชื่อ Alcock canal ต้องรู้ว่าเป็นอันเดียวกับ pudendal canal",
why="Pudendal nerve (S2–4) ออกจากเชิงกรานทาง <b>greater sciatic foramen</b> อ้อมหลัง ischial spine และ sacrospinous ligament แล้วเข้า perineum ทาง <b>lesser sciatic foramen</b> จากนั้นวิ่งใน <b>pudendal (Alcock) canal</b> ซึ่งเป็นช่องใน fascia ของ obturator internus ที่ผนังข้าง ischioanal fossa พร้อม internal pudendal vessels แล้วแตกเป็น inferior rectal, perineal และ dorsal nerve of clitoris · ตรงคีย์ในไฟล์ที่ตอบ <b>\"A\"</b> ว่า <b>\"Alcock canal (pudendal canal)\"</b>",
wrong=dict(
B="Obturator canal อยู่ด้านบนของ obturator foramen ให้ <b>obturator nerve และหลอดเลือด</b>ลงต้นขาด้านใน — จะถูกถ้าเป็นหญิงผอมสูงอายุที่ <b>ลำไส้อุดตันและปวดร้าวด้านในต้นขา</b> จาก obturator hernia",
C="Inguinal canal ในหญิงมี <b>round ligament และ ilioinguinal nerve</b> — จะถูกถ้าเป็นการหาทางเดินของ <b>เส้นที่เลี้ยงผิวหนัง mons pubis</b> ก่อนออกทาง superficial inguinal ring",
D="Femoral canal อยู่ด้านในของ femoral vein มี <b>ไขมันและต่อม Cloquet</b> ไม่มีเส้นประสาท — จะถูกถ้าเป็นหญิง 65 ปีมีก้อนเจ็บ <b>ใต้และข้าง pubic tubercle</b> จาก femoral hernia ติดคา",
E="Adductor canal อยู่กลางต้นขา มี <b>femoral vessels และ saphenous nerve</b> — จะถูกถ้าเป็นผู้ป่วยผ่าเข่าที่ต้อง block เส้นรับความรู้สึก <b>โดยไม่ทำให้ quadriceps อ่อนแรง</b>"),
trap="สลับกับ <b>obturator canal</b> เพราะ pudendal canal อยู่บน obturator internus fascia — จำว่า <b>ช่องชื่อเดียวกับเส้นประสาท</b> pudendal อยู่ใน pudendal canal และ obturator อยู่ใน obturator canal",
summary=["ทางเดิน: <b>S2–4 → greater sciatic foramen → อ้อม ischial spine → lesser sciatic → Alcock canal</b>",
"แขนง: <b>inferior rectal · perineal · dorsal nerve of clitoris</b>",
"เลี้ยงกล้ามเนื้อ: <b>external anal sphincter, external urethral sphincter</b> และกล้ามเนื้อ perineum",
"Pudendal block: ฉีดใกล้ <b>ปลาย ischial spine ผ่าน sacrospinous ligament</b> ดูดก่อนฉีดเพราะใกล้หลอดเลือด",
"Block ใช้กับ <b>second stage, เย็บฝีเย็บ, operative vaginal delivery</b> แบบ outlet",
"คลอดนานหรือใช้ forceps ยืดเส้นนี้ → <b>กลั้นอุจจาระและปัสสาวะไม่อยู่</b> มักฟื้นได้เอง",
"Pudendal neuralgia: <b>ปวดแสบ perineum มากขึ้นเมื่อนั่ง</b> ดีขึ้นเมื่อยืนหรือนั่งโถส้วม"],
opinion="เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — Alcock canal คือชื่อเดิมของ pudendal canal ช้อยที่ถูกในเว็บจึงตรงกัน ข้อสังเกตคือ <b>คำตอบมีคำเดียวกับโจทย์</b> ทำให้ง่ายกว่าข้อสอบจริงที่น่าจะเขียนว่า Alcock",
variants=["หญิงปวดแสบ perineum เมื่อนั่งนาน ยืนแล้วดีขึ้น → <b>pudendal neuralgia ที่ Alcock canal</b>",
"จุดอ้างอิงที่คลำเพื่อทำ pudendal block → <b>ischial spine</b>",
"ฉีด pudendal block แล้วใจสั่น ชารอบปาก → <b>local anesthetic toxicity ให้ lipid emulsion</b>",
"คลอดด้วย forceps แล้วกลั้นลมไม่อยู่ sphincter ไม่ฉีก → <b>pudendal nerve stretch injury</b>"],
mnemonic="<b>\"ออก Greater เข้า Lesser แล้วลง Alcock\"</b>",
guide="Gray's Anatomy for Students 5th ed. (Perineum); Berek & Novak's Gynecology 17th ed. 2025 (Anatomy)")

P[K('Gyn Amenorrhea 1')]=dict(
interp="เด็กหญิง 2 ปี <b>เลือดออกทางอวัยวะเพศ มีก้อนเปื่อยเป็นพวงยื่นจากช่องคลอด</b> — ภาพนี้ชี้ sarcoma botryoides ถามขั้นต่อไป จึงต้องได้ชิ้นเนื้อก่อนวางแผนรักษา",
why="ก้อนคล้ายพวงองุ่นในเด็กอายุ &lt;5 ปีคือ <b>embryonal rhabdomyosarcoma ชนิด botryoid</b> จนกว่าจะพิสูจน์เป็นอื่น เกิดจากเซลล์กล้ามเนื้อลายใต้เยื่อบุช่องคลอด ต้อง <b>ตรวจภายใต้ยาสลบและตัดชิ้นเนื้อ</b> ดู rhabdomyoblast และ desmin/myogenin แล้วจึงทำภาพหาระยะ ให้ <b>เคมีบำบัด VAC เป็นหลัก</b> เพื่อเก็บอวัยวะ · ไฟล์ไม่มีคีย์ ผู้จดเขียน <b>\"friable mass (นจ sarcoma botryoides)\"</b> และจำช้อยได้แค่ Estrogen กับ Biopsy",
wrong=dict(
A="Estrogen ครีมใช้กับ <b>urethral prolapse หรือ labial adhesion</b> ไม่ใช่ก้อนเป็นพวงจากช่องคลอด — จะถูกถ้าเป็นเด็กหญิง 6 ปี เลือดออกและเห็น <b>วงเนื้อแดงรูปโดนัทรอบรูปัสสาวะ</b> ช่องคลอดปกติ",
B="การรอดูทำให้ <b>มะเร็งที่รักษาหายได้ลุกลาม</b> — จะถูกถ้าเป็นทารกหญิงอายุ 5 วัน มีเลือดออกเล็กน้อยไม่มีก้อน จาก <b>ฮอร์โมนแม่ลดลงหลังคลอด</b>",
C="Antibiotic รักษา vulvovaginitis ซึ่งมีตกขาวและแดง ไม่ทำให้เกิดก้อน — จะถูกถ้าเป็นเด็กหญิง 4 ปี ตกขาวปนเลือดหลังเจ็บคอ เพาะพบ <b>group A Streptococcus</b>",
E="ตัดออกกว้างก่อนรู้ชนิดทำให้เสียช่องคลอดและมดลูกโดยไม่จำเป็น เพราะโรคนี้ <b>ตอบสนองดีต่อเคมีบำบัด</b> — จะถูกถ้าเป็นเด็กที่ได้เคมีครบแล้วแต่ <b>ยังเหลือก้อนเฉพาะที่</b>"),
trap="เห็นเลือดออกกับก้อนในเด็กแล้วนึกถึง <b>urethral prolapse</b> จึงให้ estrogen — แยกที่ตำแหน่งและรูปร่าง: <b>วงรอบรูปัสสาวะ = prolapse</b> ส่วน <b>พวงองุ่นจากช่องคลอด = ต้องตัดชิ้นเนื้อ</b>",
summary=["Sarcoma botryoides: <b>เด็กหญิง &lt;5 ปี ก้อนพวงองุ่นยื่นจากช่องคลอด เลือดออก</b>",
"วินิจฉัยด้วย <b>examination under anesthesia + vaginoscopy + biopsy</b>",
"พยาธิ: <b>rhabdomyoblast, cambium layer</b>, desmin+ และ myogenin+",
"หาระยะ: <b>MRI เชิงกราน CT ปอด</b> และประเมินกระดูก/ไขกระดูกตามความเสี่ยง",
"รักษา: <b>VAC (vincristine, actinomycin D, cyclophosphamide)</b> ± ผ่าตัดเล็กหรือรังสี เก็บอวัยวะ",
"เลือดออกในเด็กก่อนวัยสาว: <b>สิ่งแปลกปลอม, vulvovaginitis, บาดเจ็บ, urethral prolapse</b>, เป็นสาวก่อนวัย, เนื้องอก",
"ทุกรายต้องคิดถึง <b>การถูกล่วงละเมิด</b> และตรวจโดยผู้มีประสบการณ์"],
opinion="ไม่มีคีย์ในไฟล์ เลือก D <b>ความมั่นใจสูง</b>สำหรับโจทย์ในเว็บ แต่ต้นฉบับเขียนว่าเลือดออก \"uretral\" ถ้าข้อสอบจริงเป็น <b>ก้อนรอบรูปัสสาวะ</b> จะเป็น urethral prolapse ซึ่งตอบ estrogen เว็บยึดตามที่ผู้จดวงเล็บว่า sarcoma",
variants=["เด็กหญิง 5 ปี วงเนื้อแดงรอบรูปัสสาวะ เลือดซึม → <b>urethral prolapse ให้ topical estrogen</b>",
"เด็กหญิง 4 ปี ตกขาวเหม็นมากปนเลือด ไม่มีก้อน → <b>หาสิ่งแปลกปลอมด้วย vaginoscopy</b>",
"Biopsy เด็ก 3 ปีเป็น embryonal rhabdomyosarcoma → <b>เคมีบำบัด VAC หลังหาระยะ</b>",
"หญิง 18 ปี แม่เคยได้ DES มีก้อนในช่องคลอด → <b>clear cell adenocarcinoma</b>"],
mnemonic="<b>\"พวงองุ่น = Botryoid = Biopsy\"</b> · โดนัทรอบรูฉี่ = Estrogen",
guide="Berek & Novak's Gynecology 17th ed. 2025 (Vaginal Cancer; Pediatric Gynecology); Nelson Textbook of Pediatrics 22nd ed. 2024 (Soft Tissue Sarcomas)")

P[K('Gyn Amenorrhea 2')]=dict(
interp="หญิง 16 ปี <b>ไม่เคยมีประจำเดือน เต้านมและขนหัวหน่าวปกติ ช่องคลอดตัน</b> — เข้ากับ Müllerian agenesis (MRKH) มากกว่า ถามการตรวจที่ให้คำวินิจฉัยแน่ชัด ต้องแยกจาก androgen insensitivity",
why="ช่องคลอดตันร่วมกับเต้านมปกติมีสองโรคหลัก คือ <b>MRKH (46,XX)</b> ซึ่งท่อ Müllerian ไม่เจริญแต่รังไข่ปกติ ขนจึงปกติ และ <b>complete androgen insensitivity (46,XY)</b> ซึ่งมีอัณฑะแต่ตัวรับ androgen เสีย ขนจึงน้อย ultrasound บอกว่าไม่มีมดลูกได้แต่เหมือนกันทั้งสองโรค <b>karyotype</b> จึงเป็นตัวแยกที่แน่นอน และกำหนดว่าต้องตัดอัณฑะหรือไม่ · ไฟล์ไม่มีคีย์ ผู้จดเขียน <b>\"What is definitive diagnosis\"</b> และช้อยแรกคือ Karyotype",
wrong=dict(
A="US เป็นการตรวจแรกที่ควรทำ เห็นว่าไม่มีมดลูก แต่ <b>แยก MRKH กับ CAIS ไม่ได้เด็ดขาด</b> — จะถูกถ้าเป็นเด็ก 14 ปี ปวดท้องทุกเดือน เยื่อโป่งสีคล้ำที่ปากช่องคลอด ซึ่งดู <b>hematocolpos จาก imperforate hymen</b>",
B="Laparoscopy ไม่จำเป็นเพราะ US/MRI ให้ข้อมูลพอ — จะถูกถ้าเป็นหญิง MRKH ที่ <b>ปวดท้องเป็นรอบ</b> และ MRI สงสัย uterine horn ที่มีเยื่อบุหรือ endometriosis ซึ่งต้องผ่าตัดออก",
D="FSH แยกว่ารังไข่เสียหรือสมองไม่กระตุ้น ใช้เมื่อ <b>เต้านมไม่ขึ้น</b> รายนี้เต้านมปกติแปลว่ามี estrogen — จะถูกถ้าเป็นหญิง 16 ปี ตัวเตี้ย <b>เต้านมไม่ขึ้น</b> มีมดลูก สงสัย Turner syndrome",
E="Progestin challenge ดูว่ามี estrogen และทางออกปกติ แต่ช่องคลอดตันหรือไม่มีมดลูก <b>เลือดออกไม่ได้อยู่แล้ว</b> — จะถูก (ช่วยประเมิน) ถ้าเป็นหญิง 24 ปี ขาดประจำเดือน 6 เดือน <b>มดลูกปกติ</b> สงสัย PCOS"),
trap="เลือก ultrasound เพราะเป็น <b>การตรวจแรกที่ทำจริง</b> — โจทย์ถามคำว่า <b>definitive</b> ให้คิดว่าเมื่อรู้แล้วว่าไม่มีมดลูก อะไรแยกสองโรคที่เหลือ คำตอบคือโครโมโซม และขนหัวหน่าวเป็นตัวบอกใบ้",
summary=["เต้านมปกติ + ไม่มีมดลูก: <b>MRKH (46,XX ขนปกติ) หรือ CAIS (46,XY ขนน้อย)</b>",
"แยกด้วย <b>karyotype + testosterone</b>: MRKH ระดับหญิง · CAIS ระดับชาย",
"MRKH: ตรวจ <b>ไตและกระดูกสันหลัง</b> เพราะผิดปกติร่วมได้ราว 30% ขึ้นไป",
"MRKH รักษา: <b>vaginal dilator เป็นวิธีแรก</b> เมื่อพร้อม; มีลูกได้ด้วยไข่ตนเองผ่าน surrogate",
"CAIS: <b>ตัดอัณฑะหลังวัยสาวครบ</b> เพราะเสี่ยง germ cell tumor แล้วให้ estrogen",
"Primary amenorrhea: ไม่มีประจำเดือนที่ <b>15 ปี หรือ 3 ปีหลังเต้านมขึ้น</b> หรือ 13 ปีไม่มีเต้านม",
"ลำดับคิด: <b>มีเต้านมไหม → มีมดลูกไหม → FSH หรือ karyotype</b>"],
opinion="ไม่มีคีย์ในไฟล์ เลือก C <b>ความมั่นใจปานกลางถึงสูง</b> — karyotype แยก MRKH กับ CAIS ได้แน่ ต้นฉบับถาม definitive diagnosis และขนปกติชี้ MRKH ถ้าผู้ออกข้อสอบหมายถึง <b>การยืนยันว่าไม่มีมดลูก</b> คำตอบอาจเป็น ultrasound/MRI",
variants=["หญิง 17 ปี เต้านมดี ขนหัวหน่าวน้อย ก้อนขาหนีบ ช่องคลอดตัน → <b>CAIS (46,XY)</b>",
"หญิง MRKH ต้องตรวจอะไรเพิ่ม → <b>renal ultrasound และกระดูกสันหลัง</b>",
"หญิง 15 ปี ปวดท้องทุกเดือน เยื่อโป่งสีม่วงที่ปากช่องคลอด → <b>imperforate hymen ผ่าเปิดเยื่อ</b>",
"หญิง 16 ปี เต้านมไม่ขึ้น FSH 80 มีมดลูก → <b>karyotype หา Turner syndrome</b>"],
mnemonic="<b>\"ขนปกติ = MRKH XX · ขนน้อย = CAIS XY\"</b> → karyotype ตัดสิน",
guide="ACOG Committee Opinion No. 728: Müllerian Agenesis (2018); Berek & Novak's Gynecology 17th ed. 2025 (Amenorrhea)")

P[K('Gyn Amenorrhea 3')]=dict(
interp="นักวิ่งมาราธอน 22 ปี <b>ขาดประจำเดือน 6 เดือน ซ้อมหนัก น้ำหนักลด 4 kg UPT ลบ</b> — ภาพเข้ากับ functional hypothalamic amenorrhea (FHA) ถามขั้นต่อไป ซึ่งต้องตัดโรคอื่นก่อนสรุป",
why="พลังงานไม่พอทำให้ hypothalamus หลั่ง <b>GnRH ลดลง LH และ FSH จึงต่ำหรือปกติ estrogen ต่ำ</b> FHA เป็น <b>การวินิจฉัยโดยตัดโรคอื่น</b> จึงต้องตรวจ hCG, FSH, LH, estradiol, prolactin และ TSH ก่อน FSH สำคัญเพราะแยก <b>primary ovarian insufficiency (FSH สูง)</b> ซึ่งรักษาต่างกันมาก ขาดประจำเดือนเกิน 3 เดือนถือว่าต้องตรวจ และรายนี้เสี่ยงกระดูกบาง · ไฟล์ไม่มีคีย์ ผู้จดเขียนโจทย์แค่ <b>\"marathon runner\"</b> กับช้อย FSH และ Reassure",
wrong=dict(
A="ปลอบอย่างเดียวพลาดโรคอื่นและ <b>ปล่อยให้ estrogen ต่ำจนกระดูกบาง</b> — จะถูกถ้าเป็นเด็กหญิง 13 ปี มีประจำเดือนมา 8 เดือนแล้ว <b>รอบยังไม่สม่ำเสมอ</b> น้ำหนักปกติ",
B="COC ทำให้มีเลือดออกแต่ <b>บังอาการและไม่เพิ่มมวลกระดูกใน FHA</b> Endocrine Society จึงไม่ให้ใช้เพื่อจุดนี้ — จะถูกถ้าเป็นหญิง 24 ปี PCOS ตรวจครบแล้ว <b>ไม่อยากมีบุตร</b> มีสิวและขนดก",
C="MRI ทำเมื่อมีข้อบ่งชี้ ไม่ใช่ทุกราย — จะถูกถ้าเป็นหญิงขาดประจำเดือนที่ <b>prolactin 150 ng/mL ปวดหัว ตามัว</b> หรือ gonadotropin ต่ำโดยไม่มีเหตุเรื่องพลังงาน",
D="Karyotype ใช้เมื่อ FSH สูงในหญิงอายุน้อยหรือไม่เคยมีประจำเดือน — จะถูกถ้าเป็นหญิง 22 ปี <b>FSH 60 IU/L สองครั้ง</b> ซึ่งต้องหา Turner mosaic และ FMR1 premutation"),
trap="เห็น <b>marathon runner</b> แล้วสรุปว่าเป็นเรื่องปกติของนักกีฬา จึงเลือก reassurance — การออกกำลังเป็นคำอธิบายที่เป็นไปได้ แต่ <b>ต้องตรวจฮอร์โมนก่อน</b> และการขาดประจำเดือนไม่เคยเป็นเรื่องปกติของการซ้อม",
summary=["FHA: <b>พลังงานไม่พอ + ออกกำลังหนัก + เครียด</b> → GnRH ลด LH/FSH ต่ำหรือปกติ E2 ต่ำ",
"ตรวจขั้นแรก: <b>hCG, FSH, LH, estradiol, prolactin, TSH</b> ± androgen",
"แปลผล FSH: <b>สูง = รังไข่เสีย · ต่ำหรือปกติ = hypothalamus/pituitary</b> หรือ PCOS",
"<b>RED-S / female athlete triad</b>: พลังงานไม่พอ ประจำเดือนผิดปกติ กระดูกบาง",
"ตรวจ <b>DXA</b> เมื่อขาดประจำเดือน ≥6 เดือน หรือเคยกระดูกหักล้า",
"รักษาที่ต้นเหตุ: <b>ดูแลร่วมกับนักโภชนาการ จิตใจ และผู้ฝึกสอน</b> เพื่อคืนสมดุลพลังงาน",
"ยังไม่ดีขึ้น: <b>transdermal estradiol + cyclic progestin</b> ระยะสั้น ดีกว่า COC เรื่องกระดูก"],
opinion="ไม่มีคีย์ในไฟล์ เลือก E <b>ความมั่นใจปานกลางถึงสูง</b> — ตรงกับ Endocrine Society 2017 ที่ให้ตรวจตัดโรคอื่นก่อน แต่ FSH ควรตรวจพร้อมฮอร์โมนอื่น ไม่ใช่ตัวเดียว ถ้าข้อสอบจริงตัดโรคอื่นมาครบแล้ว คำตอบจะเป็น <b>ปรับการซ้อมและพลังงาน</b>",
variants=["หญิง 21 ปี ขาดประจำเดือน 5 เดือน FSH 55 ซ้ำแล้วยังสูง → <b>primary ovarian insufficiency</b>",
"นักวิ่ง FSH 2 E2 ต่ำ prolactin และ TSH ปกติ → <b>FHA ปรับพลังงานและการซ้อม</b>",
"นักกีฬาขาดประจำเดือน 1 ปี ปวดหน้าแข้ง กระดูกหักล้า → <b>ตรวจ DXA และรักษา RED-S</b>",
"หญิง 23 ปี ประจำเดือนห่าง BMI 31 ขนดก FSH ปกติ → <b>polycystic ovary syndrome</b>"],
mnemonic="<b>\"ขาดเมนส์: ตั้งครรภ์ → TSH/PRL → FSH\"</b> แล้วจึงโทษการวิ่ง",
guide="Endocrine Society Clinical Practice Guideline: Functional Hypothalamic Amenorrhea (2017); AAFP: Amenorrhea, A Practical Approach (American Family Physician, ก.ค. 2026)")

P[K('Gyn Amenorrhea 4')]=dict(
interp="นางแบบ 22 ปี ขาดประจำเดือน 4 เดือน <b>หนัก 40 kg สูง 170 cm UPT ลบ</b> — ถามการวินิจฉัยที่น่าจะเป็นที่สุด ตัวเลขน้ำหนักกับส่วนสูงและอาชีพคือคำใบ้หลัก",
why="คำนวณดัชนีมวลกายได้ <b>40 ÷ 1.7² = 13.8 kg/m²</b> ต่ำมาก ร่างกายที่ขาดพลังงานลด leptin ทำให้ hypothalamus หลั่ง GnRH น้อย <b>LH, FSH และ estrogen จึงต่ำ</b> ประจำเดือนขาด อาชีพที่กดดันเรื่องรูปร่างหนุน anorexia nervosa ซึ่งต้องถามความกลัวน้ำหนักขึ้นและมุมมองต่อร่างกาย ระดับนี้เสี่ยงหัวใจเต้นผิดจังหวะ จึงต้องประเมินรับไว้ในโรงพยาบาล · ไฟล์ไม่มีคีย์ ผู้จดเขียนคำตอบเดียวว่า <b>\"Anorexia nervosa\"</b>",
wrong=dict(
A="Prolactin สูงกดการตกไข่ได้ แต่ <b>ไม่ทำให้น้ำหนักต่ำ</b> และมักมีน้ำนมไหล — จะถูกถ้าเป็นหญิง 26 ปี น้ำหนักปกติ <b>น้ำนมไหลสองข้าง</b> prolactin 120 ng/mL หรือกำลังกิน risperidone",
C="PCOS มักมีประจำเดือนห่างร่วมกับ <b>สิว ขนดก และน้ำหนักเกิน</b> estrogen ไม่ต่ำ — จะถูกถ้าเป็นหญิง 23 ปี BMI 31 <b>ประจำเดือนปีละ 4 ครั้ง</b> ขนดก และรังไข่มีถุงเล็กจำนวนมาก",
D="รังไข่เสื่อมก่อนวัยมี <b>ร้อนวูบวาบ ช่องคลอดแห้ง และ FSH สูง</b> ไม่เกี่ยวกับน้ำหนักต่ำ — จะถูกถ้าเป็นหญิง 32 ปี ร้อนวูบวาบ <b>FSH 70 IU/L สองครั้ง</b> หลังได้เคมีบำบัด",
E="Asherman คือพังผืดในโพรงมดลูกหลังหัตถการ <b>ฮอร์โมนปกติทั้งหมด</b> — จะถูกถ้าเป็นหญิง 30 ปี ขาดประจำเดือนหลัง <b>ขูดมดลูกเพราะแท้งติดเชื้อ</b> และให้ estrogen + progestin แล้วไม่มีเลือดออก"),
trap="มองข้ามตัวเลขแล้วเลือก <b>PCOS หรือ prolactin</b> เพราะพบบ่อยในวัยนี้ — ให้ <b>คำนวณดัชนีมวลกายทุกครั้ง</b> ที่โจทย์ให้น้ำหนักกับส่วนสูง และนึกถึงความเสี่ยงทางหัวใจกับเกลือแร่ ไม่ใช่แค่ประจำเดือน",
summary=["Anorexia nervosa (DSM-5-TR): <b>กินจำกัดจนน้ำหนักต่ำ + กลัวอ้วน + มองรูปร่างผิดจริง</b>",
"DSM-5 <b>ตัดเกณฑ์ขาดประจำเดือนออกแล้ว</b> แต่ยังพบบ่อยจาก hypothalamic amenorrhea",
"ฮอร์โมน: <b>LH/FSH ต่ำ E2 ต่ำ T3 ต่ำ cortisol สูง</b>",
"ตรวจร่างกาย: <b>ชีพจรช้า ความดันต่ำ ตัวเย็น ขนอ่อน (lanugo)</b> และต่อมน้ำลายโตถ้าอาเจียน",
"รับไว้เมื่อ: <b>ชีพจร &lt;40–50, ความดันต่ำ, เกลือแร่ผิดปกติ, หมดสติ</b> หรือเสี่ยงทำร้ายตนเอง",
"ระวัง <b>refeeding syndrome: phosphate, K, Mg ต่ำ</b> จึงฟื้นฟูโดยทีมเฉพาะทางและให้ thiamine",
"รักษา: <b>ทีมสหสาขา + จิตบำบัด</b> (family-based ในวัยรุ่น); COC ไม่ช่วยกระดูก"],
opinion="ไม่มีคีย์ในไฟล์ เลือก B <b>ความมั่นใจสูง</b> ตรงกับที่ผู้จดเขียน — ข้อจำกัดคือโจทย์ไม่ให้ข้อมูลเรื่องความกลัวอ้วนหรือพฤติกรรมการกิน ในงานจริงต้อง <b>ซักประวัติและตัดโรคทางกาย</b> เช่น ไทรอยด์เป็นพิษ ก่อนสรุป",
variants=["หญิงน้ำหนักต่ำมาก ชีพจร 38 K 2.6 → <b>รับไว้ในโรงพยาบาลและติดตาม ECG</b>",
"เริ่มให้อาหารวันที่ 3 แล้วบวม หายใจล้ม phosphate ต่ำ → <b>refeeding syndrome</b>",
"หญิงน้ำหนักปกติ ฟันสึก ต่อม parotid โต K ต่ำ → <b>bulimia nervosa</b>",
"หญิง 24 ปี ผอมลงทั้งที่กินเก่ง ใจสั่น มือสั่น ขาดประจำเดือน → <b>hyperthyroidism ตรวจ TSH</b>"],
mnemonic="<b>\"ให้น้ำหนัก + ส่วนสูง = คำนวณ BMI ก่อน\"</b> ต่ำมาก → hypothalamus หยุดสั่ง",
guide="DSM-5-TR (2022): Feeding and Eating Disorders; APA Practice Guideline for the Treatment of Patients With Eating Disorders, 4th ed. (2023); Endocrine Society: Functional Hypothalamic Amenorrhea (2017)")

P[K('Gyn Amenorrhea 5')]=dict(
interp="หญิง 28 ปี ขาดประจำเดือนกับน้ำนมไหล <b>prolactin 180 ng/mL และ pituitary adenoma 8 mm ลานตาปกติ</b> = microprolactinoma ที่มีอาการและอยากมีบุตร — ถามการรักษาแรก",
why="Prolactin สูงกด GnRH ทำให้ไม่ตกไข่และ estrogen ต่ำ <b>dopamine agonist</b> จับ D2 receptor ลดทั้งการหลั่งและขนาดก้อน <b>cabergoline</b> ได้ผลดีกว่าและคลื่นไส้น้อยกว่า bromocriptine กินสัปดาห์ละ 1–2 ครั้ง เริ่ม 0.25–0.5 mg ค่ากลับปกติได้ราว 80–90% ใน microadenoma และไข่ตกกลับมาเร็ว จึงต้องบอกว่าอาจตั้งครรภ์ก่อนมีประจำเดือน · ไฟล์ไม่มีคีย์และไม่มีช้อย ผู้จดเขียนเพียงคำว่า <b>\"Prolactinoma\"</b>",
wrong=dict(
B="ผ่าตัดทาง sphenoid ไม่ใช่ตัวแรกทั่วไป แม้แนวทาง 2023 ให้ <b>เสนอเป็นทางเลือกในก้อนเล็กที่ตัดหมดได้</b>โดยศัลยแพทย์ชำนาญ — จะถูกถ้าเป็นหญิงที่ <b>ทนยาไม่ได้หรือดื้อ cabergoline</b> หรือมี CSF รั่ว",
C="รังสีออกฤทธิ์ช้าหลายปีและทำให้ <b>ต่อมใต้สมองทำงานน้อยถาวร</b> — จะถูกถ้าเป็นผู้ป่วยก้อนลุกลามที่ <b>ผ่าตัดและยาขนาดสูงล้มเหลว</b> และก้อนยังโตขึ้น",
D="COC แก้ estrogen ต่ำแต่ไม่ลด prolactin และ <b>ขัดกับความต้องการมีบุตร</b> — จะถูกถ้าเป็นหญิง microprolactinoma ที่ <b>ไม่ต้องการมีบุตร</b> น้ำนมไหลไม่รบกวน และอยากคุมกำเนิด",
E="การเฝ้าดูไม่แก้ภาวะ estrogen ต่ำที่ทำให้กระดูกบาง และไม่ช่วยให้มีบุตร — จะถูกถ้าเป็นหญิงหลังหมดประจำเดือน <b>ก้อน 5 mm ไม่มีอาการ</b> prolactin สูงเล็กน้อย ติดตามเป็นระยะได้"),
trap="เห็น <b>pituitary adenoma บน MRI</b> แล้วเลือกผ่าตัดเหมือนเนื้องอกชนิดอื่น — prolactinoma เป็น <b>ชนิดที่ใช้ยาเป็นหลัก</b> แม้ก้อนใหญ่กดเส้นประสาทตา ส่วน GH, ACTH และชนิดไม่สร้างฮอร์โมนจึงผ่าเป็นหลัก",
summary=["Prolactinoma: ขาดประจำเดือน น้ำนมไหล มีบุตรยาก; <b>prolactin &gt;200 ชี้ก้อนชัด</b>",
"ก่อนสรุปตัด: <b>ตั้งครรภ์ hypothyroidism ไตวาย ยา (antipsychotic, metoclopramide)</b>",
"<b>Micro &lt;10 mm · macro ≥10 mm</b>; macro ต้องตรวจลานตาและฮอร์โมนอื่น",
"รักษาแรก: <b>cabergoline 0.25–0.5 mg/สัปดาห์</b> แล้วเพิ่มตาม prolactin; ผลข้างเคียงคลื่นไส้ หน้ามืด หุนหันพลันแล่น",
"ขนาดสูงนาน ๆ: <b>echocardiogram ดูลิ้นหัวใจ</b> โดยเฉพาะ &gt;2 mg/สัปดาห์",
"ตั้งครรภ์: <b>หยุดยาเมื่อ UPT บวกใน micro</b>; macro อาจให้ต่อ และดูอาการปวดหัวกับลานตา",
"หยุดยาได้เมื่อปกติ <b>≥2 ปีและก้อนเล็กลงหรือหายไป</b> แล้วติดตามการกลับเป็นซ้ำ"],
opinion="ไม่มีคีย์ในไฟล์ เลือก A <b>ความมั่นใจสูง</b>สำหรับโจทย์ในเว็บ ซึ่งแต่งขึ้นทั้งหมด Pituitary Society 2023 ยังให้ cabergoline เป็นยาหลัก แต่ <b>เพิ่มบทบาทผ่าตัดในก้อนเล็กที่ตัดหมดได้</b> คำเดิมอาจเป็นช้อยลวงของข้อก่อนหน้าก็ได้",
variants=["หญิง microprolactinoma กิน cabergoline แล้ว UPT บวก → <b>หยุดยาและติดตามอาการ</b>",
"หญิง macroprolactinoma 25 mm ตามัวสองข้างด้านนอก → <b>cabergoline ก่อน ติดตามลานตาใกล้ชิด</b>",
"หญิงขาดประจำเดือน prolactin 60 TSH 45 → <b>ให้ levothyroxine ก่อน ไม่ใช่ cabergoline</b>",
"หญิงกิน risperidone prolactin 90 น้ำนมไหล → <b>ปรึกษาจิตแพทย์เปลี่ยนเป็น aripiprazole</b>"],
mnemonic="<b>\"Prolactinoma = Pill ก่อน Knife\"</b> → cabergoline",
guide="Pituitary Society International Consensus: Diagnosis and Management of Prolactin-Secreting Pituitary Adenomas (Nat Rev Endocrinol 2023); Berek & Novak's Gynecology 17th ed. 2025 (Endocrine Disorders)")
ap=mkap(P,K)
ap('อื่น ๆ 4','summary',0,' หรือปอดไม่โตตั้งแต่เกิด')
ap('อื่น ๆ 4','summary',1,' ในทารกเพศชาย')
ap('อื่น ๆ 4','summary',3,' จึงต้องดูทั้งสองอย่าง')
ap('อื่น ๆ 4','summary',4,' เมื่ออาการคงที่')
ap('อื่น ๆ 4','variants',0,' เมื่อคงที่')
ap('อื่น ๆ 4','variants',3,' (Eagle-Barrett)')
ap('อื่น ๆ 5','summary',0,' ร่วมกับหลอดอาหารตัน')
ap('อื่น ๆ 5','summary',2,' ปลายช่วงเริ่มแลกก๊าซได้บ้าง')
ap('อื่น ๆ 5','summary',4,' จึงฟื้นได้หลังเกิด')
P[K('อื่น ๆ 6')]['why']=P[K('อื่น ๆ 6')]['why'].replace('ผลบวกต้องยืนยันซ้ำ','จึงต้องอ่านผลบวกคู่กับความชุกเสมอ และตรวจยืนยันก่อนรักษา')
ap('อื่น ๆ 6','summary',0,' จึงตรงกับคำถามของผู้ป่วยที่ถือผลมา')
ap('อื่น ๆ 6','summary',1,' ในกลุ่มที่เทียบกันได้')
ap('อื่น ๆ 6','summary',2,' เสมอ แม้ใช้ชุดตรวจเดิม')
ap('อื่น ๆ 6','summary',3,' โดยเริ่มจากจำนวนคนป่วยก่อน')
ap('อื่น ๆ 6','summary',4,' ซึ่งนำไปคูณ odds ก่อนตรวจได้')
ap('อื่น ๆ 6','summary',5,' แต่ใช้ยืนยันโรคไม่ได้')
ap('อื่น ๆ 7','summary',0,' และขนาดเริ่มต้นที่ปลอดภัย')
ap('อื่น ๆ 7','summary',2,' ก่อนลงทุนการศึกษาใหญ่')
ap('อื่น ๆ 7','summary',3,' กับหน่วยงานยา')
ap('อื่น ๆ 7','summary',5,' จากผู้ประเมิน')
ap('อื่น ๆ 7','variants',0,' เพราะยืนยันผลเทียบมาตรฐาน')
ap('อื่น ๆ 7','variants',1,' (post-marketing surveillance)')
ap('อื่น ๆ 7','variants',2,' ดูความปลอดภัยและระดับยา')
ap('Gyn Anatomy 2','summary',0,' ใน infundibulopelvic ligament')
ap('Gyn Anatomy 2','summary',2,' จึงพบโตได้บ้างในมะเร็งเยื่อบุที่มุมมดลูก')
ap('Gyn Anatomy 2','summary',3,' จึงต้องดูตำแหน่งก้อนก่อนวางแผน')
ap('Gyn Anatomy 2','summary',4,' ตามลำดับ ไม่ค่อยข้ามขั้น')
ap('Gyn Anatomy 2','summary',5,' ที่ก้อนอยู่ในมดลูก')
ap('Gyn Anatomy 2','summary',6,' และเปลี่ยนแผนรังสี')
ap('Gyn Anatomy 2','variants',0,' ก่อน para-aortic')
ap('Gyn Anatomy 2','variants',1,' ข้างเดียวพอ')
ap('Gyn Anatomy 2','variants',2,' ตาม ovarian vessel')
ap('Gyn Anatomy 2','variants',3,' เหมือน vulva')
ap('Gyn Amenorrhea 1','summary',0,' หรือก้อนหลุดออกมา')
ap('Gyn Amenorrhea 1','summary',1,' ไม่ใช้การตรวจภายในแบบผู้ใหญ่')
ap('Gyn Amenorrhea 1','summary',2,' ช่วยยืนยันกล้ามเนื้อลาย')
ap('Gyn Amenorrhea 1','summary',3,' ก่อนเริ่มยา')
ap('Gyn Amenorrhea 1','summary',6,' ทั้งด้านร่างกายและจิตใจ')
ap('Gyn Amenorrhea 2','summary',0,' แยกกันด้วยขนและโครโมโซม')
ap('Gyn Amenorrhea 2','summary',1,' หรือสูงกว่า')
ap('Gyn Amenorrhea 2','summary',2,' และอาจมีการได้ยินผิดปกติ')
ap('Gyn Amenorrhea 2','summary',4,' ต่อเนื่อง')
ap('Gyn Amenorrhea 2','summary',6,' แล้วตรวจตามกลุ่มที่ได้')
ap('Gyn Amenorrhea 2','variants',0,' ยืนยันด้วย karyotype')
ap('Gyn Amenorrhea 2','variants',1,' เพราะผิดปกติร่วมบ่อย')
ap('Gyn Amenorrhea 3','summary',1,' ตามอาการ')
ap('Gyn Amenorrhea 3','summary',2,' ที่ต้องแยกด้วยอาการ')
ap('Gyn Amenorrhea 3','summary',3,' ทั้งสามเกี่ยวกัน')
ap('Gyn Amenorrhea 3','summary',4,' ซ้ำ ๆ')
ap('Gyn Amenorrhea 3','summary',5,' ก่อนใช้ยา')
ap('Gyn Amenorrhea 4','summary',2,' เป็นการปรับตัวต่อการขาดพลังงาน')
ap('Gyn Amenorrhea 4','summary',3,' ซ้ำ ๆ')
ap('Gyn Amenorrhea 4','summary',4,' ทุกราย')
ap('Gyn Amenorrhea 4','summary',6,' แม้มีเลือดออกตามรอบ')
ap('Gyn Amenorrhea 4','variants',1,' ชะลอและแก้เกลือแร่')
ap('Gyn Amenorrhea 4','variants',2,' จากการอาเจียนซ้ำ')
ap('Gyn Amenorrhea 5','summary',1,' เสมอ')
ap('Gyn Amenorrhea 5','summary',2,' ที่อาจขาดร่วม')
ap('Gyn Amenorrhea 5','summary',4,' ตั้งแต่ก่อนเริ่มและเป็นระยะ')
ap('Gyn Amenorrhea 5','summary',5,' ทุกไตรมาส')
save(P,'data_obgyn','zq78C_06')
print(len(P))
