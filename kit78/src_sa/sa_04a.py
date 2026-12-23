from _sv import *
R='MDCU77|RoA|Recall '
N='<b>ที่ไฟล์เขียน:</b> ไม่มีเฉลยในไฟล์ คำตอบนี้เรียบเรียงจาก '
k=R+'1'
Q(k,
interp='ถามวิธีวินิจฉัย bacterial vaginosis (BV) ด้วย Amsel ต้องเขียน <b>เกณฑ์ครบ 4 อย่าง พร้อมตัวเลข</b> และปิดท้ายว่า<b>ต้องพบอย่างน้อย 3 ใน 4</b> — ขาดประโยคนี้ได้แค่คะแนนบางส่วน',
trap='คนมักเขียนครบ 4 อย่างแต่<b>ลืมจำนวนที่ต้องพบ</b> หรือสลับตัวเลข pH — BV ใช้ <b>pH &gt; 4.5</b> ส่วนเชื้อรา pH มักปกติ อีกจุดคือใส่ WBC จำนวนมากเข้าไป ซึ่งชวนให้คิดถึง trichomonas หรือปากมดลูกอักเสบมากกว่า',
summary=[
'วินิจฉัย BV เมื่อพบ <b>≥ 3 ใน 4</b> ของ Amsel criteria',
'<b>ตกขาว</b> บาง สีขาว-เทา เป็นเนื้อเดียวกัน เคลือบผนังช่องคลอด มักไม่คันและไม่แดง',
'<b>Vaginal pH &gt; 4.5</b> เพราะ Lactobacillus ที่สร้าง lactic acid ลดลง',
'<b>Whiff test บวก</b>: หยด 10% KOH แล้วได้กลิ่นคาวปลาจาก amine',
'<b>Clue cells ≥ 20%</b> ของ epithelial cells ใน saline wet mount คือเซลล์ที่แบคทีเรียเกาะจนขอบพร่า',
'มาตรฐานเทียบทางห้องปฏิบัติการคือ <b>Nugent score</b> จาก Gram stain: 0–3 ปกติ · 4–6 ก้ำกึ่ง · 7–10 เป็น BV',
'รักษาด้วย <b>metronidazole 500 mg กินวันละ 2 ครั้ง 7 วัน</b> · RTCOG GY 65-024 (2565) ไม่ต้องรักษาคู่ แต่ ACOG 2025 ให้พิจารณารักษาคู่ชายในรายที่เป็นซ้ำ'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ แต่<b>ความมั่นใจสูง</b> เพราะ RTCOG GY 65-024 ใช้ 3 ใน 4 เหมือนกัน — RTCOG กับ ACOG ต่างกันเรื่อง<b>รักษาคู่ในรายเป็นซ้ำ</b> ซึ่งไม่กระทบคำตอบ ตอนสอบเขียนตัวเลข 4.5 และ 20% ให้ครบ',
mnemonic='<b>"3 ใน 4 ของ D-P-W-C"</b> — Discharge บาง · pH &gt; 4.5 · Whiff บวก · Clue cells ≥ 20%',
variants=[
'ตกขาวเทาบาง pH 5.0 whiff ลบ clue cells 30% → <b>ครบ 3 ใน 4 วินิจฉัย BV ได้</b>',
'ตกขาวเป็นก้อนคล้ายนมบูด คันมาก pH 4.0 → <b>vulvovaginal candidiasis ไม่ใช่ BV</b>',
'ตกขาวเขียวเป็นฟอง pH 6 เห็นตัวเชื้อเคลื่อนไหว → <b>trichomoniasis ต้องรักษาคู่ด้วย</b>',
'Gram stain ได้ Nugent score 8 → <b>เข้าได้กับ BV</b> เพราะคะแนนตั้งแต่ 7–10 นับเป็นผลบวก'])
S(k+'#1',exp='<p><b>ที่มาของทั้ง 4 อย่าง:</b> BV คือสมดุลเชื้อในช่องคลอดเสียไป Lactobacillus ลดลง แล้ว Gardnerella กับ anaerobes เพิ่มขึ้นแทน</p><table><tr><th>เกณฑ์</th><th>เกิดจากอะไร</th></tr><tr><td><b>ตกขาวบาง ขาว-เทา เนื้อเดียวกัน</b></td><td>แบคทีเรียย่อย mucin ที่เคลือบผนังช่องคลอด จึงเหลวและเกาะผนังเรียบ</td></tr><tr><td><b>pH &gt; 4.5</b></td><td>lactic acid ลดลง แต่ไม่จำเพาะ เพราะเลือด น้ำอสุจิ และ trichomonas ก็ทำให้ pH สูง</td></tr><tr><td><b>Whiff test บวก</b></td><td>10% KOH ทำให้เป็นด่าง amine จาก anaerobes จึงระเหยเป็นกลิ่นคาวปลา</td></tr><tr><td><b>Clue cells ≥ 20%</b></td><td>squamous cell ที่แบคทีเรียเกาะแน่นจนขอบเซลล์พร่า ดูใน saline</td></tr></table><p><b>ทำไมต้อง 3 ใน 4:</b> แต่ละอย่างเดี่ยว ๆ พบในภาวะอื่นได้ เมื่อใช้ร่วมกันจึงแม่นขึ้น ส่วนงานวิจัยเทียบกับ <b>Nugent score</b> (Gram stain, 7–10 = BV)</p><p><b>รักษา:</b> metronidazole 500 mg กินวันละ 2 ครั้ง 7 วัน หรือ metronidazole gel / clindamycin cream · คู่ชาย: RTCOG GY 65-024 (2565) ไม่ต้องรักษา ส่วน ACOG (2025) ให้พิจารณาเมื่อ<b>มีอาการและเป็นซ้ำ</b></p><p>'+N+'Amsel criteria และ RTCOG GY 65-024</p>')
k=R+'2'
Q(k,
interp='ถาม <b>additional criteria ของ PID 5 อย่าง</b> คือสิ่งที่เพิ่มความจำเพาะหลังตรวจพบอาการกดเจ็บแล้ว — ไม่ได้ถาม minimum criteria และไม่ได้ถามผล laparoscopy ต้องใส่ตัวเลขไข้ให้ถูกด้วย',
trap='คนมักตอบ <b>cervical motion, uterine หรือ adnexal tenderness</b> ซึ่งเป็น minimum criteria จึงไม่ได้คะแนน อีกกลุ่มตอบ TOA หรือ endometritis ซึ่งเป็น specific criteria — วิธีแยก: additional คือ<b>ไข้ หนอง WBC ค่าอักเสบ และเชื้อ</b>',
summary=[
'<b>Minimum</b> พบ ≥ 1 ในหญิงเสี่ยงที่ปวดท้องน้อย ก็เริ่มรักษาได้: กดเจ็บที่ปากมดลูกเมื่อโยก ที่มดลูก หรือที่ปีกมดลูก',
'<b>Additional</b> จากการตรวจร่างกาย: ไข้ทางปาก &gt; 38.3 °C · หนองจากปากมดลูกหรือปากมดลูกเลือดออกง่าย',
'<b>Additional</b> จากห้องปฏิบัติการ: WBC มากใน wet mount · ESR สูง · CRP สูง · พบ GC หรือ CT',
'<b>Specific</b>: endometritis จากชิ้นเนื้อ · ท่อหนามีน้ำหรือ TOA ในภาพ · laparoscopy เข้าได้',
'ไม่มีหนองและไม่มี WBC ใน wet mount → <b>PID ไม่น่าเป็น หาสาเหตุอื่น</b>',
'รับไว้ในโรงพยาบาลเมื่อ <b>มี TOA ตั้งครรภ์ อาการหนัก</b> หรือกินยาไม่ได้',
'ผู้ป่วยนอก (CDC 2021): <b>ceftriaxone 500 mg IM ครั้งเดียว + doxycycline + metronidazole 14 วัน</b>'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ แต่<b>ความมั่นใจสูง</b> เพราะตรงกับ CDC 2021 — ตำราบางเล่มใช้คำว่า additional รวม <b>supportive กับ specific</b> ไว้ด้วยกัน ตอนสอบเขียน 5 อย่างจากกลุ่มไข้ หนอง WBC ESR CRP เชื้อ ปลอดภัยที่สุด',
mnemonic='<b>"ไข้ หนอง ขาว เร็ว ซี เชื้อ"</b> — Fever · Pus · WBC · ESR · CRP · GC/CT',
variants=[
'ปวดท้องน้อย โยกปากมดลูกเจ็บ ไม่มีไข้ ESR ปกติ → <b>เริ่มรักษา PID ได้เลย</b> เพราะครบ minimum แล้ว',
'Ultrasound พบท่อนำไข่หนามีน้ำข้างใน จัดอยู่กลุ่มใด → <b>specific criteria</b>',
'PID ในหญิงตั้งครรภ์ รักษาที่ไหน → <b>รับไว้ในโรงพยาบาล ให้ยาทางหลอดเลือด</b>',
'ตกขาวปกติ ไม่มี WBC ใน wet mount แต่ปวดท้องน้อยขวา → <b>หาสาเหตุอื่นก่อน เช่น appendicitis</b>'])
S(k+'#1',exp='<p><b>ทำไมแบ่ง 3 ระดับ:</b> PID อาการไม่ชัดแต่ทิ้งไว้ทำให้มีบุตรยากและท้องนอกมดลูก จึงตั้ง<b>เกณฑ์ขั้นต่ำให้ไวไว้ก่อน</b> แล้วใช้ additional criteria เพิ่มความจำเพาะ</p><ul><li><b>ไข้ทางปาก &gt; 38.3 °C:</b> การติดเชื้อลามจนมีปฏิกิริยาทั้งตัว</li><li><b>หนองจากปากมดลูก หรือปากมดลูกเลือดออกง่าย:</b> มี cervicitis ซึ่งเป็นต้นทางของเชื้อที่ลามขึ้นบน</li><li><b>WBC จำนวนมากใน saline wet mount:</b> มีการอักเสบของทางเดินสืบพันธุ์ส่วนล่าง</li><li><b>ESR สูง และ CRP สูง:</b> ค่าอักเสบในเลือด นับแยกเป็น 2 อย่าง</li><li><b>พบ N. gonorrhoeae หรือ C. trachomatis ที่ปากมดลูก:</b> มักตรวจด้วย NAAT แต่ผลลบไม่ได้ตัด PID ส่วนบนออก</li></ul><table><tr><th>ระดับ</th><th>มีอะไร</th></tr><tr><td><b>Minimum</b></td><td>cervical motion / uterine / adnexal tenderness อย่างใดอย่างหนึ่ง ในหญิงเสี่ยง STI ที่ปวดท้องน้อยและไม่มีสาเหตุอื่น</td></tr><tr><td><b>Specific</b></td><td>endometritis จากชิ้นเนื้อ · TVUS/MRI ท่อหนามีน้ำ ± free fluid หรือ TOA · laparoscopy เข้าได้</td></tr></table><p>ไม่มีทั้งหนองและ WBC → <b>PID ไม่น่าเป็น</b></p><p>'+N+'CDC STI Guidelines 2021</p>')
k=R+'3'
Q(k,
interp='ถาม <b>severe features ของ preeclampsia 5 อย่าง</b> คะแนนอยู่ที่ตัวเลขตัด ได้แก่ BP, platelet, creatinine และ liver enzyme — พบเพียงอย่างเดียวก็จัดเป็น severe แล้ว แต่คำสั่งให้เขียน 5 อย่าง',
trap='คนมักเขียน<b>เกณฑ์ BP 140/90 หรือ proteinuria</b> ซึ่งใช้วินิจฉัย preeclampsia เฉย ๆ ไม่ใช่ severe อีกจุดคือเขียนชื่ออวัยวะโดยไม่มีตัวเลข — จำแยก: <b>proteinuria ≥ 5 g, oliguria และ FGR เป็นเกณฑ์เก่า</b>',
summary=[
'<b>BP</b>: SBP ≥ 160 หรือ DBP ≥ 110 mmHg วัด 2 ครั้งห่าง ≥ 4 ชม.',
'<b>เลือดและไต</b>: platelet &lt; 100,000/µL · creatinine &gt; 1.1 mg/dL หรือเพิ่ม 2 เท่า',
'<b>ตับ</b>: transaminase ≥ 2 เท่าของค่าสูงสุดปกติ หรือปวด RUQ/ลิ้นปี่รุนแรงไม่ตอบสนองยา',
'<b>ปอดและสมอง</b>: pulmonary edema · ปวดศีรษะใหม่ที่ไม่ตอบสนองยาและไม่มีสาเหตุอื่น · ตามัว',
'<b>เกณฑ์เก่า</b> ที่ ACOG และ RTCOG OB 63-021 ไม่นับแล้ว: proteinuria ≥ 5 g/24 ชม., oliguria &lt; 500 mL/24 ชม., FGR',
'พบแล้วต้อง <b>admit และให้ MgSO<sub>4</sub></b> กันชัก รักษา BP ≥ 160/110 ภายใน 1 ชม.',
'คลอดเมื่อ <b>≥ 34 สัปดาห์</b> หลังแม่คงที่ · HELLP หรือ eclampsia คลอดหลัง stabilize ทุก GA'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ แต่<b>ความมั่นใจสูง</b> เพราะ RTCOG OB 63-021 และ ACOG PB 222 ตรงกัน — RTCOG มีฉบับใหม่ OB 69-046 ที่ยังไม่ได้อ่าน ข้อสอบเก่าอาจรับเกณฑ์เก่า แต่ตอนสอบเลือก <b>5 อย่างจากเกณฑ์ปัจจุบัน</b>ก่อน',
mnemonic='<b>"ดัน-เกล็ด-ตับ-ไต-ปอด-หัว-ตา"</b> — 160/110 · 100,000 · 2 เท่า · 1.1',
variants=[
'BP 150/100 platelet 90,000 หลัง 30 สัปดาห์ ไม่มี proteinuria → <b>preeclampsia with severe features</b>',
'BP 145/95 proteinuria 6 g/วัน อย่างอื่นปกติ → <b>ไม่จัดเป็น severe</b> ตามเกณฑ์ปัจจุบัน',
'Severe features ที่ 35 สัปดาห์ BP คุมได้แล้ว → <b>ให้คลอดหลังแม่คงที่</b>',
'ได้ MgSO<sub>4</sub> แล้ว reflex หาย RR 10 → <b>หยุดยา ให้ 10% calcium gluconate 10 mL IV</b>'])
S(k+'#1',exp='<p><b>หลักคิด:</b> หลอดเลือดหดและเยื่อบุหลอดเลือดเสียหายทั้งตัว severe features จึงเป็น<b>หลักฐานว่าอวัยวะปลายทางเริ่มเสีย</b></p><table><tr><th>ระบบ</th><th>เกณฑ์</th><th>เพราะ</th></tr><tr><td><b>BP</b></td><td>≥ 160 หรือ ≥ 110 สองครั้งห่าง ≥ 4 ชม. (ไม่ต้องรอถ้าเริ่มยาลดความดันแล้ว)</td><td>เสี่ยงเลือดออกในสมอง</td></tr><tr><td><b>Platelet</b></td><td>&lt; 100,000/µL</td><td>ถูกใช้ที่เยื่อบุหลอดเลือด</td></tr><tr><td><b>ตับ</b></td><td>enzyme ≥ 2 เท่า หรือปวด RUQ/ลิ้นปี่รุนแรง</td><td>เซลล์ตับขาดเลือด capsule ตึง</td></tr><tr><td><b>ไต</b></td><td>Cr &gt; 1.1 mg/dL หรือ 2 เท่า</td><td>GFR ลดลง</td></tr><tr><td><b>ปอด</b></td><td>pulmonary edema</td><td>หลอดเลือดรั่ว afterload สูง</td></tr><tr><td><b>สมอง/ตา</b></td><td>ปวดศีรษะใหม่ไม่ตอบสนองยา ตามัว</td><td>สมองบวม หลอดเลือดหดเกร็ง</td></tr></table><p><b>เกณฑ์เก่าที่ข้อสอบเก่าอาจรับ:</b> proteinuria ≥ 5 g/24 ชม., oliguria &lt; 500 mL/24 ชม., FGR ปัจจุบันไม่นับ และ<b>ไม่ต้องมี proteinuria</b> ถ้ามีอวัยวะเสียแล้ว</p><p><b>ต่อจากนั้น:</b> admit, MgSO<sub>4</sub>, ลด BP และคลอดเมื่อ ≥ 34 สัปดาห์หลังแม่คงที่</p><p>'+N+'RTCOG OB 63-021 (2563) และ ACOG PB 222 (2020)</p>')
k=R+'4'
Q(k,
interp='ถามว่าเจอ EFM category II–III แล้วทำอะไร ให้เขียน <b>หลัก intrauterine resuscitation (IUR) 5 อย่าง</b> — คะแนนอยู่ที่การแก้ต้นเหตุที่ทำให้ออกซิเจนไปไม่ถึงทารก และต้องจบว่าไม่ดีขึ้นให้คลอด',
trap='คนมักตอบแค่ <b>“ผ่าตัดคลอด”</b> ซึ่งข้ามการแก้ต้นเหตุ หรือลืม<b>หยุด oxytocin</b> ที่เป็นสาเหตุแก้ได้เร็วที่สุด อีกจุดคือยก O<sub>2</sub> เป็นอย่างแรก ทั้งที่ ACOG 2025 ไม่แนะนำเมื่อแม่ไม่ hypoxic แม้ RTCOG ยังมี O<sub>2</sub>',
summary=[
'<b>เปลี่ยนท่า</b> นอนตะแคงซ้ายหรือขวา ลดการกด aorta และ vena cava เลือดจึงไปรกมากขึ้น',
'<b>IV fluid</b> 500–1,000 mL เพิ่มปริมาตรเลือดแม่ แต่ระวังน้ำเกินใน preeclampsia',
'<b>หยุด oxytocin/prostaglandin</b> ถ้า tachysystole ไม่หาย ให้ terbutaline 0.25 mg SC',
'<b>แก้ความดันต่ำ</b> โดยเฉพาะหลัง epidural ด้วยสารน้ำและ vasopressor',
'<b>ตรวจภายใน</b> หา cord prolapse และดูความก้าวหน้า · amnioinfusion เมื่อมี recurrent variable deceleration',
'<b>O<sub>2</sub> แหล่งขัดกัน</b>: RTCOG OB 63-025 ยังให้ · ACOG CPG 10 (2025) ไม่ให้เป็นประจำถ้าแม่ไม่ hypoxic',
'Category III แก้แล้วไม่ดีขึ้น → <b>คลอดเร็วที่สุด</b> ทางช่องคลอดหรือผ่าตัด'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ <b>ความมั่นใจสูง</b>ใน 5 หลัก — จุดขัดกันคือ <b>O<sub>2</sub></b>: RTCOG 2563 และ Williams (Table 24-3) ยังให้ แต่ ACOG CPG 10 (2025) ไม่แนะนำถ้าแม่ไม่ hypoxic ตอนสอบเขียน 5 อย่างอื่นให้ครบก่อน แล้วค่อยเติม O<sub>2</sub>',
mnemonic='<b>"ตะแคง-น้ำ-หยุดยา-ดัน-ตรวจสาย"</b> แล้วไม่ดีขึ้น = คลอด',
variants=[
'หลัง epidural BP 80/50 เกิด late deceleration → <b>ตะแคง ให้สารน้ำ และ vasopressor</b>',
'ได้ oxytocin หดรัดตัว 7 ครั้งใน 10 นาที Category II → <b>หยุดหรือลด oxytocin ก่อน</b>',
'ถุงน้ำแตกแล้ว bradycardia ทันที คลำได้สายสะดือ → <b>ดันส่วนนำขึ้น แล้วผ่าคลอดฉุกเฉิน</b>',
'Absent variability กับ recurrent late ไม่ดีขึ้นหลัง IUR → <b>Category III ให้คลอดทันที</b>'])
S(k+'#1',exp='<p><b>เป้าหมาย:</b> เพิ่มเลือดไปรก ลดการหดรัดตัว และคลายการกดสายสะดือ โดยเลือกตาม pattern ที่เห็น</p><ul><li><b>เปลี่ยนท่า:</b> มดลูกไม่กด vena cava เลือดกลับหัวใจและไปรกมากขึ้น ทั้งยังขยับสายสะดือที่ถูกกด</li><li><b>IV fluid</b> crystalloid 500–1,000 mL: เพิ่มปริมาตรเลือด ระวังน้ำท่วมปอดใน preeclampsia</li><li><b>หยุด/ลด oxytocin เอา prostaglandin ออก:</b> มดลูกคลายตัวเลือดจึงเข้ารกได้ · tachysystole &gt; 5 ครั้ง/10 นาที (เฉลี่ย 30 นาที) ที่ไม่หายให้ <b>terbutaline 0.25 mg SC</b> ระวังโรคหัวใจและเบาหวานคุมไม่ดี</li><li><b>แก้ hypotension:</b> หลัง epidural ให้สารน้ำ, ephedrine/phenylephrine และลดยา epidural</li><li><b>ตรวจภายใน:</b> หา cord prolapse และความก้าวหน้า · <b>amnioinfusion</b> ลด recurrent variable deceleration หลังถุงน้ำแตก · minimal variability อาจกระตุ้นหนังศีรษะทารก</li></ul><p><b>O<sub>2</sub>:</b> RTCOG OB 63-025 (2563) และตาราง Williams ให้ได้ แต่ ACOG CPG 10 (2025) ไม่แนะนำถ้าแม่ไม่ hypoxic เพราะไม่ช่วยให้ umbilical artery pH ดีขึ้น <b>สองฝั่งขัดกัน</b></p><p><b>Category III</b> (absent variability ร่วมกับ recurrent late/variable หรือ bradycardia; หรือ sinusoidal): ทำ IUR พร้อมเตรียมคลอด ไม่ดีขึ้นให้คลอดทันที</p><p>'+N+'RTCOG และ ACOG</p>')
k=R+'5'
Q(k,
interp='ถาม <b>ภาวะที่ไม่ใช่มะเร็ง 5 อย่าง</b> ซึ่งทำให้ CA-125 สูงได้ — ตอบเป็นชื่อโรคหรือภาวะ จะเลือกจากกลุ่มนรีเวชล้วนหรือผสมกลุ่มนอกนรีเวชก็ได้ คะแนนนับตามจำนวนที่ถูก',
trap='คนมักใส่ <b>มะเร็งตับอ่อน เต้านม หรือเยื่อบุมดลูก</b> ลงไป ซึ่งทำให้ค่าสูงจริงแต่ไม่ใช่ benign จึงไม่ได้คะแนน — วิธีคิดให้ครบคือไล่หา<b>อะไรก็ตามที่ระคายเยื่อบุช่องท้อง เยื่อหุ้มปอด หรือเยื่อบุโพรงมดลูก</b>',
summary=[
'CA-125 สร้างจาก <b>เยื่อบุที่มาจาก coelomic epithelium</b> เช่น peritoneum, pleura ไม่ได้มาจากรังไข่อย่างเดียว',
'<b>นรีเวช</b>: endometriosis, adenomyosis, PID, leiomyoma, ถุงน้ำรังไข่ชนิดไม่ร้าย',
'<b>ภาวะปกติ</b>: ช่วงมีประจำเดือน และการตั้งครรภ์ไตรมาสแรก',
'<b>ช่องท้องและตับ</b>: cirrhosis, ascites, hepatitis, pancreatitis, TB peritonitis',
'<b>ทรวงอกและระบบอื่น</b>: pleural/pericardial effusion, heart failure, ไตวาย, SLE, หลังผ่าตัดช่องท้อง',
'ผลบวกลวงพบมากใน<b>หญิงก่อนหมดประจำเดือน</b> จึงไม่ใช้คัดกรองหญิงทั่วไป',
'ใช้จริงเพื่อ <b>ติดตาม epithelial ovarian cancer</b> และคำนวณ RMI ของก้อนรังไข่ โดยแปลผลคู่กับวัยและภาพ ultrasound'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ แต่<b>ความมั่นใจสูง</b> เพราะเป็นรายการมาตรฐานที่แหล่งต่าง ๆ ตรงกัน — ตอนสอบเลือก <b>endometriosis, PID, myoma, ประจำเดือน/ตั้งครรภ์ และ cirrhosis</b> เป็น 5 อย่างแรกที่กรรมการรับแน่นอน',
mnemonic='<b>"เยื่อบุถูกกวน CA-125 ก็ขึ้น"</b> — มดลูก ท่อ ท้อง ปอด หัวใจ',
variants=[
'หญิง 28 ปี ปวดประจำเดือน ถุงน้ำ ground-glass CA-125 80 → <b>คิดถึง endometrioma ก่อนมะเร็ง</b>',
'หญิง 62 ปี ก้อนรังไข่มีส่วนตัน ascites CA-125 600 → <b>สงสัยมะเร็งรังไข่ ส่ง gynecologic oncologist</b>',
'ท้องมาน CA-125 สูง น้ำในท้องเป็น lymphocyte เด่น ADA สูง → <b>TB peritonitis</b>',
'หญิงปกติไม่มีอาการ ขอตรวจ CA-125 คัดกรอง → <b>ไม่แนะนำ เพราะผลบวกลวงสูง</b>'])
S(k+'#1',exp='<p><b>กลไกเดียวที่อธิบายได้ทั้งหมด:</b> CA-125 คือ glycoprotein MUC16 จากเยื่อบุที่เจริญมาจาก coelomic epithelium ได้แก่ peritoneum, pleura, pericardium, เยื่อบุท่อนำไข่ และ endometrium <b>เมื่อเยื่อบุเหล่านี้อักเสบหรือถูกยืด</b> ค่าจะสูงโดยไม่ต้องมีมะเร็ง</p><table><tr><th>กลุ่ม</th><th>ภาวะ</th><th>เพราะ</th></tr><tr><td><b>เยื่อบุมดลูก</b></td><td>endometriosis, adenomyosis, leiomyoma, ประจำเดือน</td><td>เยื่อบุอยู่ผิดที่หรือหลุดลอกแล้วปล่อย MUC16 · endometriosis สูงได้มาก</td></tr><tr><td><b>ท่อและรังไข่</b></td><td>PID/TOA, ถุงน้ำรังไข่ไม่ร้าย, ovarian hyperstimulation</td><td>อักเสบหรือระคาย peritoneum</td></tr><tr><td><b>ตั้งครรภ์</b></td><td>ไตรมาสแรก</td><td>decidua และ trophoblast บุกรุก</td></tr><tr><td><b>ช่องท้อง</b></td><td>cirrhosis, ascites, hepatitis, pancreatitis, TB peritonitis, หลังผ่าตัด</td><td>น้ำยืดและกระตุ้น mesothelium</td></tr><tr><td><b>นอกช่องท้อง</b></td><td>pleural/pericardial effusion, heart failure, ไตวาย, SLE</td><td>เยื่อหุ้มอักเสบหรือมีน้ำคั่ง</td></tr></table><p><b>ไม่นับเป็นคำตอบ:</b> มะเร็งตับอ่อน เต้านม ปอด ลำไส้ และเยื่อบุมดลูก เพราะไม่ใช่ benign</p><p><b>นำไปใช้:</b> ใช้ติดตามมะเร็งรังไข่และช่วยประเมินก้อน (RMI) ไม่ใช้คัดกรองทั่วไป</p><p>'+N+'ความรู้มาตรฐาน</p>')
k=R+'6'
Q(k,
interp='ถาม <b>สาเหตุเลือดออกหลังหมดประจำเดือน 5 อย่าง</b> โดยเน้นที่มาจากเยื่อบุโพรงมดลูก — คำตอบที่ดีต้องมี<b>ทั้ง atrophy ที่พบบ่อยที่สุดและ endometrial cancer ที่ห้ามพลาด</b>',
trap='คนมักตอบสาเหตุของวัยเจริญพันธุ์ เช่น <b>PCOS หรือแท้ง</b> ซึ่งไม่เข้ากับวัยนี้ หรือใส่มะเร็งเป็นสาเหตุที่พบบ่อยที่สุด — ที่จริง <b>atrophy พบบ่อยที่สุด</b> ส่วนมะเร็งพบราว 10% แต่ต้องตัดออกก่อนเสมอ',
summary=[
'<b>Atrophy</b> ของเยื่อบุมดลูกหรือช่องคลอด พบบ่อยที่สุดราว 60–80% เพราะขาด estrogen เยื่อบุจึงบางและแตกง่าย',
'<b>Endometrial polyp</b> และ endometrial hyperplasia ซึ่งเกิดจาก estrogen ที่ไม่มี progesterone ต้าน',
'<b>Endometrial cancer</b> ราว 10% ของเลือดออกหลังหมดประจำเดือน ต้องตัดออกก่อนสรุปว่าฝ่อทุกราย',
'<b>ฮอร์โมนและยา</b>: MHT, estrogen, tamoxifen, anticoagulant',
'<b>แหล่งอื่น</b>: polyp หรือมะเร็งปากมดลูก, submucous myoma, granulosa cell tumor',
'RTCOG GY 65-025 และ GY 67-036: เยื่อบุ <b>&gt; 4 mm ต้องเก็บชิ้นเนื้อ</b>',
'ACOG เม.ย. 2026 เข้มกว่า: <b>TVS ร่วมกับเก็บชิ้นเนื้อ</b>ในคนส่วนใหญ่ตั้งแต่แรก (จากแหล่งรอง)'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ แต่<b>ความมั่นใจสูง</b>เรื่องรายชื่อสาเหตุ — ที่ต่างกันคือการตรวจ RTCOG ใช้จุดตัด <b>4 mm</b> ส่วน ACOG 2026 ให้เก็บชิ้นเนื้อร่วมด้วยเกือบทุกราย ตอนสอบเขียน atrophy และ cancer ให้มีทั้งคู่',
mnemonic='<b>"ฝ่อ-ติ่ง-หนา-ร้าย-ยา"</b> — Atrophy · Polyp · Hyperplasia · Cancer · Estrogen/tamoxifen',
variants=[
'หญิง 58 ปี เลือดออก เยื่อบุ 12 mm อ้วน เบาหวาน → <b>endometrial biopsy เพื่อตัดมะเร็ง</b>',
'กิน tamoxifen 3 ปี มีเลือดออก → <b>เก็บชิ้นเนื้อ</b> เพราะเสี่ยง polyp, hyperplasia และมะเร็ง',
'ชิ้นเนื้อปกติแต่ยังเลือดออกซ้ำ → <b>ทำ hysteroscopy ± ขูดมดลูกต่อ</b>',
'หญิง 65 ปี ก้อนรังไข่ตัน เยื่อบุมดลูกหนา estradiol สูง → <b>granulosa cell tumor</b>'])
S(k+'#1',exp='<ul><li><b>Atrophy (ราว 60–80%):</b> ขาด estrogen เยื่อบุบางและหลอดเลือดเปราะ จึงแตกง่าย</li><li><b>Endometrial polyp:</b> เยื่อบุโตเฉพาะที่ ผิวติ่งขาดเลือดแล้วหลุด</li><li><b>Hyperplasia และ endometrial cancer (ราว 10%):</b> ได้ estrogen โดยไม่มี progesterone ต้าน จากอ้วน ยา หรือเนื้องอก ทำให้เยื่อบุแบ่งตัวเกิน</li><li><b>MHT และ tamoxifen:</b> MHT แบบต่อเนื่องเลือดออกได้ในช่วงแรก · tamoxifen ออกฤทธิ์คล้าย estrogen ที่มดลูก</li><li><b>Submucous myoma, granulosa cell tumor:</b> ก้อนดันเยื่อบุ และเนื้องอกสร้าง estrogen</li><li><b>ปากมดลูก ช่องคลอด:</b> polyp, cervicitis, มะเร็ง, บาดเจ็บ, สิ่งแปลกปลอม</li><li><b>Coagulopathy/anticoagulant</b> · เลือดจาก urethral caruncle กระเพาะปัสสาวะ หรือทวารหนัก <b>ต้องแยกแหล่งก่อน</b></li></ul><p><b>ตรวจต่อ:</b> ACOG CO 734 (2018) เริ่มด้วย TVUS หรือ biopsy ก็ได้ เยื่อบุ ≤ 4 mm เสี่ยงต่ำมาก · <b>&gt; 4 mm หรือออกซ้ำ → เก็บชิ้นเนื้อ</b> ถ้าไม่พอทำ hysteroscopy ± D&amp;C · ปรับโดย ACOG เม.ย. 2026 ให้ TVS ร่วมกับชิ้นเนื้อในคนส่วนใหญ่ ข้ามชิ้นเนื้อได้เมื่อออกครั้งเดียว ≤ 4 mm เห็นชัดทั้งหมด ไม่มีปัจจัยเสี่ยงเด่น และติดตามได้ (สรุปจากแหล่งรอง)</p><p>'+N+'ACOG และ RTCOG GY 65-025</p>')
k=R+'7'
Q(k,
interp='ถาม <b>signs ของ hydrops fetalis 5 อย่าง</b> ซึ่งหมายถึงสิ่งที่เห็นจาก ultrasound — ควรเขียนน้ำคั่ง 4 ตำแหน่งในตัวทารกให้ครบก่อน แล้วเติม<b>รกหนาหรือ polyhydramnios</b> เป็นอย่างที่ 5',
trap='คนมักตอบเป็น<b>สาเหตุ</b> เช่น Hb Bart’s หรือ parvovirus B19 แทนสิ่งที่ตรวจพบ หรือคิดว่ามีน้ำที่เดียวก็เรียก hydrops — นิยามต้องมี<b>น้ำคั่ง ≥ 2 ตำแหน่ง</b> ถ้าเจอ ascites อย่างเดียวให้เรียก isolated ascites',
summary=[
'นิยาม: มีน้ำคั่งผิดปกติในทารก <b>≥ 2 ตำแหน่ง</b>',
'<b>4 ตำแหน่งหลัก</b>: ascites · pleural effusion · pericardial effusion · skin edema &gt; 5 mm',
'<b>รกหนา</b>: ≥ 4 cm ในไตรมาส 2 หรือ ≥ 6 cm ในไตรมาส 3',
'<b>Polyhydramnios</b>: AFI ≥ 24 cm หรือ DVP ≥ 8 cm ช่วยสนับสนุน แต่ไม่ใช่น้ำที่คั่งในตัวทารก',
'พบร่วมได้: <b>หัวใจโต ตับม้ามโต</b> และ MCA-PSV สูงเมื่อทารกซีด',
'สาเหตุแบ่งเป็น <b>immune</b> (Rh alloimmunization) กับ non-immune ซึ่งพบมากกว่าในปัจจุบัน เพราะมีการให้ anti-D ป้องกันแล้ว',
'ในไทยต้องคิดถึง <b>Hb Bart’s hydrops fetalis</b> จาก homozygous α-thalassemia 1 ก่อนเสมอ และแม่เสี่ยง preeclampsia จาก mirror syndrome'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ แต่<b>ความมั่นใจสูง</b>เรื่องน้ำคั่ง 4 ตำแหน่ง — ตำราบางเล่มนับ<b>น้ำ 1 ตำแหน่งร่วมกับรกบวมหรือ polyhydramnios</b> ด้วย แต่นิยามที่ใช้กว้างคือ ≥ 2 ตำแหน่ง ตอนสอบเขียน 4 ตำแหน่งแล้วเติมรกหนา',
mnemonic='<b>"ท้อง-ปอด-หัวใจ-ผิว + รก-น้ำคร่ำ"</b> — น้ำ ≥ 2 ที่ = hydrops',
variants=[
'ทารก 28 สัปดาห์ มี ascites กับ skin edema 7 mm → <b>เข้านิยาม hydrops fetalis</b>',
'พ่อแม่เป็นพาหะ α-thalassemia 1 ทั้งคู่ ทารกหัวใจโต รกหนา → <b>Hb Bart’s hydrops</b>',
'แม่สัมผัสเด็กเป็น fifth disease ทารกบวมน้ำ MCA-PSV สูง → <b>parvovirus B19 ทำให้ซีด</b>',
'แม่ของทารก hydrops บวม ความดันสูง มี proteinuria → <b>mirror syndrome</b> (แม่บวมตามลูก)'])
S(k+'#1',exp='<p><b>ทำไมน้ำจึงคั่ง:</b> hydrostatic pressure สูงจากหัวใจล้มเหลว · oncotic pressure ต่ำจากตับสร้าง albumin ได้น้อย · หลอดเลือดรั่วหรือ<b>ระบบน้ำเหลืองระบายไม่ทัน</b></p><table><tr><th>Sign</th><th>สิ่งที่เห็นใน ultrasound</th></tr><tr><td><b>Ascites</b></td><td>น้ำล้อมลำไส้และตับ</td></tr><tr><td><b>Pleural effusion</b></td><td>น้ำรอบปอด ถ้ามากและนานทำให้ปอดไม่เจริญ</td></tr><tr><td><b>Pericardial effusion</b></td><td>น้ำรอบหัวใจ มักพบเร็วเมื่อเหตุมาจากหัวใจหรือซีด</td></tr><tr><td><b>Skin edema</b></td><td>ผิวหนังหนา &gt; 5 mm เห็นชัดที่หนังศีรษะ</td></tr><tr><td><b>Placental edema</b></td><td>รกหนา ≥ 4 cm (ไตรมาส 2) หรือ ≥ 6 cm (ไตรมาส 3)</td></tr><tr><td><b>Polyhydramnios</b></td><td>AFI ≥ 24 หรือ DVP ≥ 8 cm ระยะท้ายอาจกลายเป็นน้ำคร่ำน้อย</td></tr></table><p>หัวใจโตและตับม้ามโตเป็น<b>สัญญาณประกอบ</b> เพราะทารกซีดต้องสร้างเม็ดเลือดนอกไขกระดูก</p><p><b>หาสาเหตุ:</b> immune = Rh alloimmunization · non-immune = Hb Bart’s, parvovirus B19, หัวใจผิดปกติ/เต้นผิดจังหวะ, Turner/trisomy, TTTS, TORCH จึงตรวจ indirect Coombs, thalassemia ของพ่อแม่, <b>MCA-PSV</b> และหัวใจทารก</p><p>'+N+'นิยามมาตรฐานทาง ultrasound</p>')
k=R+'8'
Q(k,
interp='ถาม <b>โรคหรือภาวะที่ทำให้ prolactin สูง 5 อย่าง</b> — ตอบให้กระจายหลายกลุ่ม ทั้งต่อมใต้สมอง ไทรอยด์ ยา ภาวะปกติ และไต โดยควรมี <b>prolactinoma, hypothyroidism และยา</b>เสมอ',
trap='คนมักเขียน <b>hyperthyroidism</b> ซึ่งผิดทิศ ที่ถูกคือ primary hypothyroidism เพราะ TRH สูง อีกจุดคือนับยาหลายตัวเป็นหลายอย่าง ทั้งที่<b>ยาทั้งหมดอยู่ในกลุ่มเดียว</b> และห้ามลืมตั้งครรภ์ซึ่งต้องตรวจก่อนเสมอ',
summary=[
'<b>Dopamine ยับยั้ง prolactin</b> สิ่งใดลด dopamine ปิดตัวรับ D2 หรือกด pituitary stalk ค่าจะสูง',
'<b>ภาวะปกติ</b>: ตั้งครรภ์ ให้นม กระตุ้นหัวนม เครียด นอนหลับ ออกกำลังกาย จึงควรเจาะซ้ำก่อนสรุป',
'<b>ยา</b>: antipsychotics, metoclopramide, domperidone, methyldopa, verapamil, opioids',
'<b>ต่อมใต้สมอง</b>: prolactinoma หรือก้อนอื่นที่กด pituitary stalk',
'<b>โรคทั่วตัว</b>: primary hypothyroidism, ไตวายเรื้อรัง, cirrhosis และพบสูงเล็กน้อยได้ใน PCOS',
'ตรวจตามลำดับ <b>UPT → ทบทวนยา → TSH, Cr → MRI</b> pituitary',
'Prolactinoma รักษาด้วย <b>dopamine agonist</b> เช่น cabergoline หรือ bromocriptine ก่อนผ่าตัด แม้ก้อนใหญ่'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ แต่<b>ความมั่นใจสูง</b>ในกลุ่มหลัก — ส่วน <b>PCOS หลักฐานอ่อนกว่า</b> เพราะมักสูงเล็กน้อยและต้องหาเหตุอื่นก่อน ตอนสอบเลือก prolactinoma, hypothyroidism, ยา, ตั้งครรภ์/ให้นม และไตวาย',
mnemonic='<b>"ท้อง-ยา-ก้อน-ไทรอยด์-ไต"</b> — 5 กลุ่มที่ทำ prolactin สูง',
variants=[
'ขาดประจำเดือน น้ำนมไหล TSH 40 prolactin 60 → <b>รักษา hypothyroidism ก่อน</b>',
'กิน risperidone แล้วประจำเดือนหาย → <b>ยาต้าน dopamine D2 เป็นเหตุ ปรึกษาจิตแพทย์ก่อนปรับยา</b>',
'Prolactin 400 ng/mL ก้อน 2 cm ตามัวด้านข้าง → <b>macroprolactinoma เริ่ม cabergoline</b>',
'ค่าสูงแต่ไม่มีอาการเลย → <b>ตรวจ macroprolactin ด้วย PEG precipitation</b>'])
S(k+'#1',exp='<p><b>แกนควบคุม:</b> hypothalamus ปล่อย dopamine ลงมาทาง pituitary stalk เพื่อ<b>กด lactotroph ไว้ตลอด</b> ส่วน TRH และ estrogen กระตุ้น ทุกสาเหตุจึงอธิบายได้จากแกนนี้</p><table><tr><th>สาเหตุ</th><th>กลไก</th></tr><tr><td><b>Prolactinoma</b></td><td>เนื้องอกสร้างเอง ค่ามักสัมพันธ์กับขนาด micro &lt; 10 mm มัก &lt; 200 · macro มัก &gt; 200 ng/mL</td></tr><tr><td><b>ก้อนกด stalk</b></td><td>craniopharyngioma, nonfunctioning adenoma, empty sella, sarcoid, ฉายแสง ทำให้ dopamine ลงมาไม่ถึง</td></tr><tr><td><b>Primary hypothyroidism</b></td><td>TRH สูงกระตุ้น lactotroph</td></tr><tr><td><b>ยา</b></td><td>antipsychotics, metoclopramide/domperidone ปิดตัวรับ D2 · methyldopa ลด dopamine · verapamil, SSRI/TCA, opioids, estrogen</td></tr><tr><td><b>ตั้งครรภ์ ให้นม</b></td><td>estrogen สูงและการดูดนม</td></tr><tr><td><b>ไตวาย, cirrhosis</b></td><td>กำจัด prolactin ได้น้อยลง</td></tr><tr><td><b>แผลผนังอก, herpes zoster</b></td><td>สัญญาณประสาทเหมือนถูกดูดนม</td></tr></table><p>ที่เหลือ: PCOS, เครียด นอนหลับ ออกกำลังกาย, idiopathic และ macroprolactinemia</p><p><b>ก่อนส่ง MRI:</b> ตัดตั้งครรภ์ ยา ไทรอยด์ และไตออกก่อน · prolactin สูงกด GnRH จึง<b>ขาดประจำเดือนและมีบุตรยาก</b></p><p>'+N+'ความรู้มาตรฐาน</p>')
k=R+'9'
Q(k,
interp='ถาม <b>ประโยชน์ของยาเม็ดคุมกำเนิดที่ไม่เกี่ยวกับการคุมกำเนิด 5 อย่าง</b> — เลือกจาก 3 กลุ่ม คือ ประจำเดือน โรคนรีเวช/ฮอร์โมนเพศชาย และการลดมะเร็ง คะแนนนับตามจำนวนที่ถูก',
trap='คนมักเขียน<b>ลดมะเร็งเต้านมหรือมะเร็งปากมดลูก</b> ซึ่งผิด เพราะสองชนิดนี้เสี่ยงเพิ่มเล็กน้อยระหว่างใช้ — ที่ลดจริงคือ <b>ovarian, endometrial และ colorectal</b> อีกจุดคือตอบว่าป้องกัน STI ซึ่งยาทำไม่ได้',
summary=[
'<b>ประจำเดือน</b>: ปวดน้อยลง เลือดน้อยลง มาสม่ำเสมอ ลดภาวะซีดจากขาดธาตุเหล็ก',
'<b>โรคนรีเวช</b>: ลดปวดจาก endometriosis ลด functional ovarian cyst เพราะไม่มีการตกไข่',
'<b>ฮอร์โมนเพศชาย</b>: สิวและขนดกดีขึ้น โดยเฉพาะใน PCOS เพราะ SHBG สูงขึ้นและ LH ลดลง',
'<b>มะเร็งรังไข่ลด 30–50%</b> และมะเร็งเยื่อบุมดลูกลดอย่างน้อย 30% ยิ่งใช้นานยิ่งลด',
'<b>อื่น ๆ</b>: PMS/PMDD, ท้องนอกมดลูก, benign breast disease, PID ชนิดรุนแรง พบน้อยลงหรืออาการดีขึ้น',
'<b>ไม่ลดมะเร็งเต้านมและปากมดลูก</b> ความเสี่ยงเพิ่มเล็กน้อยระหว่างใช้และลดลงหลังหยุด',
'ก่อนสั่งต้องหาข้อห้าม estrogen: <b>VTE, migraine with aura, อายุ ≥ 35 ที่สูบบุหรี่จัด</b>'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ แต่<b>ความมั่นใจสูง</b>ในรายการหลัก — ส่วน <b>ป้องกันกระดูกพรุนหลักฐานอ่อนกว่า</b> จึงไม่ควรเลือกเป็นอย่างแรก ตอนสอบเขียนลดปวด ลดเลือด ลดสิว/ขนดก ลดมะเร็งรังไข่ และลดมะเร็งเยื่อบุมดลูก',
mnemonic='<b>"เลือดน้อย ปวดน้อย สิวน้อย มะเร็งน้อย ถุงน้ำน้อย"</b>',
variants=[
'PCOS ขนดก ประจำเดือนห่าง ยังไม่อยากมีบุตร → <b>COC เป็นตัวแรก ช่วยทั้งรอบเดือนและขนดก</b>',
'ญาติเป็นมะเร็งรังไข่ ถามผลของ COC → <b>ลดความเสี่ยงมะเร็งรังไข่ และผลอยู่ต่อหลังหยุด</b>',
'ปวดประจำเดือนมาก แต่เคยเป็น DVT → <b>ห้าม COC เลือก progestin หรือ LNG-IUS</b>',
'PMDD ต้องการคุมกำเนิดด้วย เลือก progestin ใด → <b>COC ที่มี drospirenone</b>'])
S(k+'#1',exp='<p><b>กลไก 3 ทาง:</b> ยับยั้งการตกไข่ · progestin ทำให้เยื่อบุมดลูกบาง · estrogen เพิ่ม SHBG จึง<b>ลด free testosterone</b></p><table><tr><th>ประโยชน์</th><th>มาจาก</th></tr><tr><td><b>ลด dysmenorrhea และปวด endometriosis</b></td><td>เยื่อบุบาง prostaglandin น้อย รอยโรคถูกกด</td></tr><tr><td><b>ลดเลือดประจำเดือน รอบสม่ำเสมอ</b></td><td>เลือดลดราว 40–50% จึงลดภาวะซีด และใช้รักษา AUB</td></tr><tr><td><b>ลดสิวและขนดก</b></td><td>LH ต่ำ รังไข่สร้าง androgen น้อย และ SHBG สูง</td></tr><tr><td><b>ลดมะเร็งรังไข่ 30–50%</b></td><td>ไม่ตกไข่ ผิวรังไข่ไม่ต้องซ่อมซ้ำ ผลอยู่ได้หลายสิบปีหลังหยุด</td></tr><tr><td><b>ลดมะเร็งเยื่อบุมดลูก ≥ 30%</b></td><td>progestin ต้าน estrogen</td></tr><tr><td><b>ลด functional cyst และท้องนอกมดลูก</b></td><td>ไม่มี follicle โตและไม่มีการตกไข่</td></tr><tr><td><b>PMS/PMDD</b></td><td>ระดับฮอร์โมนคงที่ ใช้สูตร drospirenone</td></tr></table><p>ที่เหลือ: benign breast disease, PID ชนิดรุนแรง, colorectal cancer ลดราว 15–20% และเลือดออก/ร้อนวูบวาบช่วง perimenopause</p><p><b>อีกด้าน:</b> มะเร็งเต้านมและปากมดลูกเสี่ยงเพิ่มเล็กน้อยระหว่างใช้ แล้วลดลงหลังหยุด (ตัวเลขมะเร็งจาก NCI)</p><p>'+N+'ความรู้มาตรฐาน</p>')
k=R+'10'
Q(k,
interp='ถาม <b>สาเหตุ urinary incontinence ที่แก้แล้วหายได้ 5 อย่าง</b> — ใช้ชุดจำ DIAPPERS ซึ่งมี 8 อย่าง เลือกเขียน 5 คะแนนอยู่ที่ชื่อสาเหตุ ถ้ายกตัวอย่างยาหรือโรคประกอบจะชัดขึ้น',
trap='คนมักตอบ <b>stress, urge, overflow</b> ซึ่งเป็นชนิดของ incontinence ไม่ใช่สาเหตุชั่วคราว หรือตอบ prolapse กับ sphincter เสีย ซึ่งต้องรักษาระยะยาว — ให้ถามตัวเองว่า<b>แก้สิ่งนี้แล้วกลั้นได้ภายในไม่กี่วันถึงสัปดาห์ไหม</b>',
summary=[
'<b>D-I-A</b>: Delirium · Infection (UTI มีอาการ) · Atrophic urethritis/vaginitis',
'<b>P-P</b>: Pharmaceuticals · Psychological เช่น depression',
'<b>E-R-S</b>: Excess urine output · Restricted mobility · Stool impaction',
'<b>ยาที่พบบ่อย</b>: diuretics, anticholinergics, α-blockers, sedatives, opioids, ACEI (ไอ)',
'<b>ปัสสาวะมาก</b>: เบาหวาน เบาจืด hypercalcemia, heart failure, caffeine, alcohol',
'พบมากใน<b>ผู้สูงอายุและผู้ป่วยในโรงพยาบาล</b> ต้องหาและแก้ก่อนสรุปว่าเป็น stress หรือ urge และก่อนส่ง urodynamics',
'ตรวจเริ่มต้น: <b>UA, ทบทวนยา, bladder diary, PVR</b>, น้ำตาลในเลือด และตรวจทวารหนักเพื่อหาอุจจาระอุดตัน'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ แต่<b>ความมั่นใจสูง</b> เพราะ DIAPPERS เป็นกรอบมาตรฐานของ transient incontinence — ตอนสอบเขียนชื่อเต็ม 5 อย่างพร้อมตัวอย่าง โดยเริ่มจาก <b>UTI, atrophic vaginitis, ยา, ปัสสาวะมาก และอุจจาระอุดตัน</b>',
mnemonic='<b>DIAPPERS</b> — Delirium · Infection · Atrophic · Pharmaceuticals · Psychological · Excess urine · Restricted mobility · Stool',
variants=[
'หญิง 70 ปี ปัสสาวะเล็ดเวลาไอหลังเริ่ม enalapril → <b>ไอจาก ACEI เปลี่ยนยาก่อน</b>',
'หญิง 80 ปี ท้องผูก 10 วัน ปัสสาวะราดตลอด → <b>สวนหรือล้วงอุจจาระออก แล้วประเมินใหม่</b>',
'ปัสสาวะเล็ด ดื่มน้ำมาก น้ำตาล 380 mg/dL → <b>คุมเบาหวานก่อน อาการมักดีขึ้น</b>',
'กิน antihistamine แล้วปัสสาวะไม่สุด PVR 400 mL → <b>overflow จาก anticholinergic หยุดยา</b>'])
S(k+'#1',exp='<p><b>หลักคิด:</b> คนเรากลั้นได้เมื่อรู้ตัว เดินไปห้องน้ำทัน กระเพาะปัสสาวะไม่ถูกกวน และ urethra ปิดสนิท <b>DIAPPERS คือสิ่งที่รบกวนชั่วคราว</b></p><table><tr><th>สาเหตุ</th><th>ทำให้เล็ดเพราะ</th><th>แก้</th></tr><tr><td><b>Delirium</b></td><td>ไม่รับรู้ว่าปวด</td><td>หาเหตุของ delirium</td></tr><tr><td><b>Infection</b></td><td>UTI ทำให้ปวดรีบ</td><td>antibiotic เฉพาะที่มีอาการ</td></tr><tr><td><b>Atrophic</b></td><td>เยื่อบุ urethra บาง ปิดไม่สนิท</td><td>vaginal estrogen</td></tr><tr><td><b>Pharmaceuticals</b></td><td>diuretic ปัสสาวะมาก · α-blocker คลาย urethra · anticholinergic/opioid ปัสสาวะคั่ง · sedative ไม่รู้ตัว</td><td>ปรับหรือหยุดยา</td></tr><tr><td><b>Psychological</b></td><td>ซึมเศร้าจนไม่ใส่ใจ</td><td>รักษา depression</td></tr><tr><td><b>Excess urine</b></td><td>เบาหวาน hypercalcemia, heart failure, caffeine</td><td>แก้โรค ลดเครื่องดื่ม</td></tr><tr><td><b>Restricted mobility</b></td><td>ไปห้องน้ำไม่ทัน</td><td>กายภาพ จัดเก้าอี้ขับถ่าย</td></tr><tr><td><b>Stool impaction</b></td><td>กดกระเพาะปัสสาวะและ urethra</td><td>ระบายอุจจาระ</td></tr></table><p>แก้แล้วยังไม่หาย จึง<b>แยก stress, urge, mixed, overflow</b> ด้วย cough stress test, PVR และ urodynamics ตามข้อบ่งชี้</p><p>'+N+'กรอบ DIAPPERS</p>')
save('patch_sa_04a')
