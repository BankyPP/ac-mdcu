from _sv import *
R='MDCU77|RoB|Recall 3.'
F='<b>ที่ไฟล์เขียน:</b> '
k=R+'1'
Q(k,
interp='ถาม <b>องค์ประกอบของ BPP</b> ต้องเขียนให้ครบ 5 ตัวแปร คือ NST 1 ตัว กับสิ่งที่ดูจาก ultrasound 4 ตัว — ไม่ได้ถามการแปลผล แต่เติมเกณฑ์ผ่านของแต่ละตัวได้จะชัดขึ้น',
trap='คนมัก<b>นับ fetal heart rate กับ NST แยกเป็น 2 ตัว</b> แล้วลืม fetal tone เหมือนรายการตัวอักษรในไฟล์ — วิธีแยก: movement คือขยับ<b>กี่ครั้ง</b> ส่วน tone คือ<b>เหยียดแล้วงอกลับ</b> หรือกำมือแบมืออย่างน้อย 1 ครั้ง',
summary=[
'BPP มี <b>5 ตัวแปร</b> ตัวละ 0 หรือ 2 คะแนน ไม่มี 1 คะแนน เต็ม 10',
'<b>NST</b>: reactive จึงได้ 2 คะแนน และ FHR ก็คือ NST ไม่ใช่ตัวแปรที่แยกออกมา',
'<b>Ultrasound ใน 30 นาที</b>: breathing ≥ 30 วินาที · movement ≥ 3 ครั้ง · tone ≥ 1 ครั้ง',
'<b>น้ำคร่ำ</b>: single deepest vertical pocket &gt; 2 cm จึงได้ 2 คะแนน เป็นตัวเดียวที่บอกภาวะขาดออกซิเจนเรื้อรัง',
'<b>8–10 ปกติ</b> เมื่อน้ำคร่ำปกติ · 6 ก้ำกึ่ง · 4 น่าจะขาดออกซิเจน · 0–2 ให้คลอด',
'RTCOG OB 64-026: <b>6 คะแนนครบกำหนดให้คลอด</b> ก่อนกำหนดตรวจซ้ำใน 24 ชม. · 4 คะแนนตรวจซ้ำวันเดียวกัน',
'<b>Modified BPP</b> = NST + น้ำคร่ำ ใช้คัดกรองได้เร็ว ผิดปกติแล้วทำ BPP เต็มหรือ CST ต่อ'],
opinion='<b>ไม่เห็นด้วยกับรายการตัวอักษร</b>ในไฟล์ที่แยก FHR กับ NST และขาด fetal tone แต่ตารางแนบในไฟล์ถูกและครบ <b>ความมั่นใจสูง</b> เพราะตรงกับ RTCOG OB 64-026 ตอนสอบเขียน 5 ตัวแปรตามตาราง',
mnemonic='<b>"NST + หายใจ ขยับ เกร็ง น้ำ"</b> — Breathing · Movement · Tone · Fluid',
variants=[
'NST nonreactive แต่ ultrasound ปกติครบ 4 อย่าง ได้กี่คะแนน → <b>8/10 น้ำคร่ำปกติ ถือว่าปกติ</b>',
'39 สัปดาห์ BPP 6/10 น้ำคร่ำปกติ → <b>ให้คลอด เพราะครบกำหนดแล้ว ตาม RTCOG</b>',
'30 สัปดาห์ BPP 6/10 น้ำคร่ำปกติ → <b>ยังไม่ครบกำหนด ตรวจซ้ำภายใน 24 ชม.</b>',
'ตัวแปรใดบอกการขาดออกซิเจนเรื้อรัง → <b>น้ำคร่ำ เพราะไตได้เลือดน้อยจึงปัสสาวะลดลง</b>'])
S(k+'#1',exp='<p><b>แนวคิด:</b> สมองทารกที่ได้ออกซิเจนพอจะสั่งให้หายใจ ขยับ และมีแรงตึงกล้ามเนื้อ ส่วน<b>น้ำคร่ำสะท้อนเลือดที่ไปไต</b> BPP จึงดูทั้งภาวะเฉียบพลันและเรื้อรัง</p><table><tr><th>ตัวแปร</th><th>ได้ 2 คะแนนเมื่อ</th><th>สะท้อน</th></tr><tr><td><b>NST</b></td><td>≥ 2 accelerations (≥ 15 bpm นาน ≥ 15 วินาที) ใน 20–40 นาที</td><td>เฉียบพลัน</td></tr><tr><td><b>Breathing</b></td><td>≥ 1 ช่วง ต่อเนื่อง ≥ 30 วินาที ใน 30 นาที</td><td>เฉียบพลัน</td></tr><tr><td><b>Movement</b></td><td>ลำตัวหรือแขนขา ≥ 3 ครั้ง ใน 30 นาที</td><td>เฉียบพลัน</td></tr><tr><td><b>Tone</b></td><td>เหยียดแล้วงอกลับ หรือกำมือแบมือ ≥ 1 ครั้ง</td><td>เฉียบพลัน มักหายท้ายสุด</td></tr><tr><td><b>Amniotic fluid</b></td><td>pocket ลึกสุด &gt; 2 cm (ตารางในไฟล์ใช้ 2 × 2 cm)</td><td>เรื้อรัง</td></tr></table><p><b>แปลผล:</b> 8–10 ปกติ · 6 ก้ำกึ่ง ครบกำหนดให้คลอด ก่อนกำหนดตรวจซ้ำใน 24 ชม. · 4 ตรวจซ้ำวันเดียวกัน ยัง ≤ 6 ให้คลอด · 0–2 ให้คลอด (RTCOG OB 64-026) · <b>4 คะแนนแหล่งขัดกัน</b> ACOG PB 229 (2021) มักให้คลอดเลย ยกเว้น &lt; 32 สัปดาห์ · <b>น้ำคร่ำน้อยต้องประเมินต่อแม้ได้ 8</b></p><p>'+F+'fetal movement · fetal heart rate · fetal breathing · AFI · NST ส่วนตารางแนบมีครบ 5 ตัวรวม fetal tone</p>')
k=R+'2'
Q(k,
interp='ถามนิยาม <b>reactive NST อย่างละเอียด</b> ต้องมีจำนวน acceleration, ความสูงและระยะเวลาตามอายุครรภ์, และเวลาที่ใช้ดู — คำว่าอย่างละเอียดหมายถึงให้เติม <b>baseline และ variability</b> ด้วย',
trap='คนมักเขียนแค่ 15 × 15 แล้ว<b>ลืมเกณฑ์ 10 × 10 ของ GA &lt; 32 สัปดาห์</b> หรือสรุป nonreactive ตั้งแต่ 20 นาที ทั้งที่ต้องดูต่อถึง 40 นาทีเผื่อทารกหลับ อีกจุดคือสับสนกับ Category I ซึ่งใช้ตอนเจ็บครรภ์คลอด',
summary=[
'<b>Reactive</b> = มี acceleration ≥ 2 ครั้งใน 20 นาที ไม่จำเป็นต้องตรงกับลูกดิ้น',
'<b>GA ≥ 32 สัปดาห์</b>: เพิ่ม ≥ 15 bpm นาน ≥ 15 วินาที',
'<b>GA &lt; 32 สัปดาห์</b>: เพิ่ม ≥ 10 bpm นาน ≥ 10 วินาที เพราะระบบประสาทอัตโนมัติของทารกยังเจริญไม่สมบูรณ์',
'ส่วนประกอบที่ควรเขียนเพิ่ม: <b>baseline 110–160 bpm</b> และ moderate variability 6–25 bpm',
'<b>Nonreactive</b> = ไม่ถึงเกณฑ์เมื่อดูครบ 40 นาที สาเหตุที่พบบ่อยคือทารกหลับ รองลงมาคือครรภ์อ่อนและยากดประสาท',
'Nonreactive ไม่ได้แปลว่าต้องคลอดทันที → <b>ทำ BPP หรือ CST ต่อ</b>',
'Reactive แปลว่าทารก<b>ไม่น่ามีภาวะเลือดเป็นกรดในขณะนั้น</b> แต่ทำนายเหตุเฉียบพลันอย่างรกลอกไม่ได้'],
opinion='<b>เห็นด้วย</b>กับเกณฑ์ acceleration ในไฟล์ ตรงกับ RTCOG OB 64-026 และ ACOG — จุดต่างคือไฟล์เขียน variability <b>5–25</b> แต่มาตรฐานคือ 6–25 และบางตำราไม่บังคับข้อนี้ ความมั่นใจกลางถึงสูง ตอนสอบเขียนไว้ด้วย',
mnemonic='<b>"2 ครั้ง ใน 20 · 15 × 15 · ก่อน 32 ใช้ 10 × 10"</b>',
variants=[
'30 สัปดาห์ เพิ่ม 12 bpm นาน 12 วินาที 2 ครั้งใน 20 นาที → <b>reactive</b> เพราะใช้ 10 × 10',
'36 สัปดาห์ เพิ่ม 12 bpm นาน 12 วินาที 2 ครั้ง → <b>ยังไม่ reactive ดูต่อถึง 40 นาที</b>',
'ครบ 40 นาทีไม่มี acceleration เลย → <b>nonreactive ทำ BPP หรือ CST ต่อ</b>',
'กระตุ้นด้วยเสียงแล้วได้ acceleration ครบเกณฑ์ → <b>นับเป็น reactive ได้เช่นกัน</b>'])
S(k+'#1',exp='<p><b>หลักการ:</b> ทารกที่ได้ออกซิเจนพอ เมื่อขยับจะมี sympathetic กระตุ้นให้หัวใจเต้นเร็วขึ้นชั่วคราว <b>acceleration จึงเป็นหลักฐานว่าสมองไม่ขาดออกซิเจนในขณะนั้น</b></p><table><tr><th>องค์ประกอบ</th><th>เกณฑ์</th></tr><tr><td><b>Acceleration</b></td><td>≥ 2 ครั้งใน 20 นาที ขึ้นถึงจุดสูงสุดใน &lt; 30 วินาที และนาน &lt; 2 นาที</td></tr><tr><td><b>GA ≥ 32 สัปดาห์</b></td><td>≥ 15 bpm เหนือ baseline นาน ≥ 15 วินาที</td></tr><tr><td><b>GA &lt; 32 สัปดาห์</b></td><td>≥ 10 bpm นาน ≥ 10 วินาที</td></tr><tr><td><b>Baseline</b></td><td>110–160 bpm</td></tr><tr><td><b>Variability</b></td><td>moderate 6–25 bpm (ไฟล์เขียน 5–25) เป็นข้อประกอบ</td></tr></table><p>ไม่ต้องให้ acceleration ตรงกับลูกดิ้น และ<b>ไม่ควรมี late หรือ variable deceleration ซ้ำ ๆ</b></p><p><b>ไม่ครบใน 20 นาที:</b> ดูต่อจนครบ 40 นาทีเพราะทารกอาจหลับ เหตุอื่นคือครรภ์อ่อน ยากดประสาท β-blocker และบุหรี่ อาจใช้ vibroacoustic stimulation · ครบแล้วไม่ได้จึงเป็น nonreactive แล้วทำ <b>BPP หรือ CST</b></p><p><b>Reactive แล้ว:</b> โอกาสทารกตายใน 1 สัปดาห์ต่ำมาก จึงนัดซ้ำสัปดาห์ละ 1–2 ครั้งตามความเสี่ยง</p><p>'+F+'variability 5–25 · baseline 110–160 · acceleration ≥ 2 ครั้งใน 20 นาที · 10 × 10 ก่อน 32 สัปดาห์ และ 15 × 15 ตั้งแต่ 32 · มีลายมือว่า EFM ไม่ต้องมีข้อนี้ ซึ่งตีความได้หลายแบบ</p>')
k=R+'3'
Q(k,
interp='ถาม <b>supportive criteria ของ PID 5 อย่าง</b> ซึ่งตรงกับกลุ่มที่ CDC เรียกว่า additional criteria — จำนวน 5 เป็นตัวบอกใบ้ เพราะ minimum criteria มีแค่ 3 อย่าง จึงไม่ใช่กลุ่มที่ต้องการ',
trap='คนมักเอา <b>การกดเจ็บ 3 ตำแหน่ง</b>มานับรวม ทั้งที่เป็น minimum criteria หรือเขียน <b>leukocytosis</b> เป็นอย่างแรก แม้ไฟล์รับ แต่ไม่อยู่ในรายการของ CDC — ให้นับ ESR กับ CRP แยกกัน แล้วใช้ไข้ &gt; 38.3 °C',
summary=[
'<b>Supportive = additional criteria</b> ใช้เพิ่มความจำเพาะ ไม่ใช่เงื่อนไขที่ต้องมีก่อนเริ่มยา',
'<b>ไข้</b>: CDC ใช้ทางปาก &gt; 38.3 °C ส่วนไฟล์เขียน &gt; 38 จึงควรเขียนตัวเลขที่เข้มกว่า',
'<b>ปากมดลูก</b>: หนองหรือเลือดออกง่ายเมื่อสัมผัส · ตรวจพบ gonorrhea หรือ chlamydia',
'<b>Wet mount</b>: WBC จำนวนมากในสารคัดหลั่งช่องคลอด ถ้าไม่มีทั้ง WBC และหนองให้หาสาเหตุอื่น',
'<b>ค่าอักเสบ</b>: ESR สูง · CRP สูง นับได้เป็นคนละอย่างตาม CDC แม้ไฟล์เขียนรวมกัน',
'<b>เริ่มรักษา</b>เมื่อหญิงเสี่ยงปวดท้องน้อยและกดเจ็บ ≥ 1 ใน 3 ตำแหน่ง โดยไม่มีสาเหตุอื่นที่ชัดกว่า',
'รอผลยืนยันจนช้าเสี่ยง <b>มีบุตรยาก ท้องนอกมดลูก และปวดเชิงกรานเรื้อรัง</b>'],
opinion='<b>เห็นด้วยกับไฟล์</b>ว่า supportive หมายถึง additional ความมั่นใจกลางถึงสูง เพราะโจทย์ขอ 5 อย่าง — ที่ต่างคือไฟล์ใช้<b>ไข้ &gt; 38</b> และนับ leukocytosis แต่ CDC 2021 ใช้ &gt; 38.3 °C และไม่นับ ตอนสอบเขียนตาม CDC',
mnemonic='<b>"ร้อน-หนอง-WBC-ESR/CRP-เชื้อ"</b> มาหลัง "กดเจ็บ 3 ที่"',
variants=[
'หญิง 20 ปี ปวดท้องน้อย กดปีกมดลูกเจ็บ รอผล NAAT → <b>ให้ยาเลย ไม่ต้องรอผล</b>',
'Laparoscopy พบท่อนำไข่บวมแดงมีหนอง → <b>เป็น specific criteria ไม่ใช่ supportive</b>',
'รักษา PID แบบผู้ป่วยนอก 72 ชม. แล้วไข้ไม่ลง → <b>รับไว้ หา TOA ด้วย ultrasound</b>',
'ยืนยัน PID จาก chlamydia คู่นอนต้องทำอย่างไร → <b>ตรวจและรักษาคู่ใน 60 วันก่อนมีอาการ</b>'])
S(k+'#1',exp='<p><b>ลำดับการคิด:</b> กดเจ็บอย่างน้อย 1 ใน 3 ตำแหน่งก็เริ่มยาได้ จากนั้น supportive criteria ช่วย<b>ยืนยันว่าความเจ็บมาจากการติดเชื้อ</b> ไม่ใช่ถุงน้ำบิดขั้วหรือไส้ติ่ง</p><table><tr><th>Supportive</th><th>บอกอะไร</th></tr><tr><td><b>ไข้ &gt; 38.3 °C</b></td><td>อักเสบทั้งตัว (ไฟล์ใช้ &gt; 38) แต่รายที่ไม่รุนแรงมักไม่มีไข้</td></tr><tr><td><b>Mucopurulent discharge หรือ cervical friability</b></td><td>ปากมดลูกอักเสบ เป็นด่านแรกก่อนเชื้อขึ้นบน</td></tr><tr><td><b>WBC มากใน saline wet mount</b></td><td>ไวมาก ถ้าไม่มีทั้ง WBC และหนอง โอกาสเป็น PID ต่ำ</td></tr><tr><td><b>ESR และ/หรือ CRP สูง</b></td><td>อักเสบจริง ใช้ติดตามการตอบสนองได้</td></tr><tr><td><b>GC หรือ CT บวก</b></td><td>พบเชื้อต้นเหตุ ต้องรักษาคู่ด้วย</td></tr></table><p><b>Leukocytosis:</b> ไฟล์รับ แต่ CDC ไม่ได้ใส่ไว้ จึงใช้เป็นตัวสำรอง</p><p><b>อย่าสลับกลุ่ม:</b> minimum = cervical motion, uterine, adnexal tenderness · specific = endometritis จากชิ้นเนื้อ, ท่อหนามีน้ำ/TOA ใน TVUS หรือ MRI, laparoscopy เข้าได้</p><p>'+F+'แยก minimum 3 อย่าง กับ additional คือ WBC ใน vaginal fluid · ESR or CRP · gonorrhea or chlamydia · fever &gt; 38 · leukocytosis · mucopurulent discharge และมีลายมือว่า Supportive = Additional ?</p>')
k=R+'4'
Q(k,
interp='ถาม <b>severe features ของ preeclampsia 5 อย่าง</b> — เลือกจาก 6 ระบบ ได้แก่ ความดัน สมอง/ตา ตับ ไต เกล็ดเลือด และปอด โดยเขียนตัวเลขตัดกำกับทุกอย่างที่มี',
trap='ไฟล์มี <b>oliguria และ FGR</b> อยู่ด้วย ถ้าลอกมาอาจเสียคะแนนเพราะเกณฑ์ปัจจุบันตัดออกแล้ว อีกจุดคือเครื่องหมาย BP ต้องเป็น <b>≥ 160 หรือ ≥ 110</b> ค่าใดค่าหนึ่งก็พอ ไม่ใช่ &gt; 160/110 ทั้งคู่',
summary=[
'<b>ความดัน</b>: SBP ≥ 160 หรือ DBP ≥ 110 mmHg สองครั้งห่าง ≥ 4 ชม. ค่าใดค่าหนึ่งถึงก็นับ',
'<b>สมองและตา</b>: ปวดศีรษะใหม่ไม่ตอบสนองยา · visual disturbance เป็นสัญญาณเตือนก่อนชัก',
'<b>ตับ</b>: enzyme ≥ 2 เท่า หรือปวด RUQ/ลิ้นปี่รุนแรงจาก capsule ถูกยืด',
'<b>ไตและเลือด</b>: Cr &gt; 1.1 mg/dL หรือเพิ่ม 2 เท่า · platelet &lt; 100,000/µL',
'<b>ปอด</b>: pulmonary edema จากหลอดเลือดรั่วและ afterload สูง ฟังปอดและวัด SpO<sub>2</sub> ทุกราย',
'<b>ไม่นับแล้ว</b>: oliguria &lt; 500 mL/วัน, FGR, proteinuria ≥ 5 g/วัน ตรงกันทั้ง ACOG PB 222 และ RTCOG OB 63-021',
'เมื่อพบให้ <b>MgSO<sub>4</sub> 4–6 g IV แล้ว 1–2 g/ชม.</b> ลด BP ภายใน 1 ชม. และคลอดเมื่อ ≥ 34 สัปดาห์'],
opinion='เห็นด้วยกับ 6 ระบบหลัก แต่<b>ไม่เห็นด้วยกับ FGR และ oliguria</b> ในไฟล์ เพราะ ACOG PB 222 กับ RTCOG OB 63-021 ไม่นับ <b>ความมั่นใจสูง</b> · RTCOG มีฉบับใหม่ OB 69-046 ที่ยังไม่ได้อ่าน ตอนสอบเลือกจาก 6 ระบบ',
mnemonic='<b>"160/110 · แสน · สอง · หนึ่งจุดหนึ่ง"</b> + ปอด หัว ตา',
variants=[
'Preeclampsia ปัสสาวะ 400 mL/วัน Cr 0.8 อย่างอื่นปกติ → <b>oliguria อย่างเดียวไม่จัดเป็น severe</b>',
'BP 165/95 สองครั้งห่าง 4 ชม. → <b>เป็น severe</b> เพราะ SBP ถึงเกณฑ์ตัวเดียวก็พอ',
'AST 3 เท่า platelet 80,000 LDH 700 → <b>HELLP ให้คลอดหลัง stabilize ทุก GA</b>',
'31 สัปดาห์ severe จาก BP คุมได้ ทารกปกติ → <b>steroid และดูแลต่อในที่พร้อมถึง 34 สัปดาห์</b>'])
S(k+'#1',exp='<ul><li><b>BP ≥ 160 หรือ ≥ 110:</b> สูงจนสมองคุมการไหลเวียนไม่ได้ เสี่ยงเลือดออกในสมอง วัด 2 ครั้งห่าง ≥ 4 ชม. แต่ถ้าสูงต่อเนื่อง<b>ให้ยาเลย ไม่ต้องรอ</b></li><li><b>ปวดศีรษะใหม่/ตามัว:</b> หลอดเลือดสมองหดเกร็งและสมองบวม เตือนก่อนชัก</li><li><b>ปวดลิ้นปี่/RUQ หรือ enzyme ≥ 2 เท่า:</b> เซลล์ตับขาดเลือด capsule ตึง หรือมี subcapsular hematoma</li><li><b>Platelet &lt; 100,000/µL:</b> เยื่อบุหลอดเลือดเสีย เกล็ดเลือดถูกใช้ไป</li><li><b>Cr &gt; 1.1 mg/dL หรือ 2 เท่า:</b> GFR ลดลง ปกติคนท้อง Cr ต่ำกว่านี้</li><li><b>Pulmonary edema:</b> หลอดเลือดรั่วร่วมกับ afterload สูง</li></ul><p><b>ที่ตัดออก:</b> oliguria &lt; 500 mL/วัน, FGR และ proteinuria ≥ 5 g/วัน ไม่ใช้แบ่งความรุนแรงแล้ว ตั้งแต่ ACOG 2013 ต่อมาถึง PB 222 (2020) และ RTCOG OB 63-021 (2563) ก็ไม่มี</p><p><b>จัดการ:</b> admit · MgSO<sub>4</sub> 4–6 g IV แล้ว 1–2 g/ชม. · IV labetalol, IV hydralazine หรือ oral nifedipine · ดูทารก · <b>คลอดเมื่อ ≥ 34 สัปดาห์หลังแม่คงที่</b> ส่วน HELLP และ eclampsia คลอดหลัง stabilize ทุก GA</p><p>'+F+'BP &gt; 160/110 · headache, visual disturbance, epigastric pain · oliguria &lt; 500 mL/day, elevated Cr · platelet &lt; 100,000 · elevated liver enzyme · pulmonary edema · FGR</p>')
k=R+'5'
Q(k,
interp='ถาม 3 ส่วนในคราวเดียว คือ <b>Amsel ใช้วินิจฉัยโรคอะไร มีเกณฑ์อะไรบ้าง และต้องพบกี่อย่าง</b> — คำตอบเต็มต้องมีชื่อ bacterial vaginosis, เกณฑ์ 4 อย่าง และคำว่าอย่างน้อย 3',
trap='คนมักไล่เกณฑ์ครบแต่<b>ไม่เขียนชื่อโรค</b> หรือสับสน whiff test กับ KOH prep ที่ใช้หาเชื้อรา — <b>whiff ใช้ดมกลิ่น</b>หลังหยด KOH ส่วน KOH prep ใช้ส่องหา hyphae และ clue cells ต้องดูในสไลด์ saline ไม่ใช่ KOH',
summary=[
'Amsel criteria ใช้วินิจฉัย <b>bacterial vaginosis (BV)</b> ที่ข้างเตียงได้ทันที',
'ต้องพบ <b>อย่างน้อย 3 จาก 4</b> ไม่จำเป็นต้องครบ เพราะแต่ละอย่างเดี่ยว ๆ ไม่จำเพาะพอ',
'<b>มองและวัด</b>: ตกขาวบาง ขาว-เทา เนื้อเดียวกัน · vaginal pH &gt; 4.5',
'<b>ดมและส่อง</b>: whiff test บวกหลังหยด 10% KOH · clue cells &gt; 20% ของเซลล์เยื่อบุใน saline wet mount',
'BV คือ <b>สมดุลเชื้อเสีย ไม่ใช่การอักเสบ</b> จึงมักไม่คัน ช่องคลอดไม่แดง และพบ WBC ไม่มาก',
'รักษา <b>metronidazole 500 mg กินวันละ 2 ครั้ง 7 วัน</b> หรือใช้ metronidazole gel หรือ clindamycin cream',
'คู่: RTCOG 2565 <b>ไม่ต้องรักษา</b> · ACOG 2025 ให้พิจารณารักษาคู่ชายเมื่อมีอาการและเป็นซ้ำ'],
opinion='<b>เห็นด้วยกับไฟล์ทั้งหมด</b> ความมั่นใจสูง เพราะ RTCOG GY 65-024 ใช้ 3 ใน 4 เหมือนกัน — clue cells บางแหล่งเขียน &gt; 20% บางแหล่ง ≥ 20% <b>ไม่ต่างในทางปฏิบัติ</b> ตอนสอบขึ้นต้นด้วยชื่อโรคแล้วค่อยไล่เกณฑ์',
mnemonic='<b>"มอง-วัด-ดม-ส่อง ได้ 3 พอ"</b> — ตกขาว · pH · whiff · clue cells',
variants=[
'pH 5.5 whiff บวก แต่ตกขาวปกติ ไม่มี clue cells → <b>ได้ 2 ใน 4 ยังไม่ครบ Amsel</b>',
'KOH prep เห็น pseudohyphae pH 4.0 → <b>candidiasis ให้ fluconazole 150 mg ครั้งเดียว</b>',
'ตั้งครรภ์ 20 สัปดาห์ มีอาการ ครบ 3 ใน 4 → <b>รักษาด้วย metronidazole 7 วันได้</b>',
'BV กลับเป็นซ้ำหลายครั้งในคู่ชายคนเดิม → <b>พิจารณารักษาคู่ด้วยตาม ACOG 2025</b>'])
S(k+'#1',exp='<p><b>ใช้วินิจฉัยอะไร:</b> bacterial vaginosis คือ Lactobacillus ลดลง แล้ว Gardnerella, anaerobes และ Mycoplasma โตแทน ผู้ป่วยมาด้วย<b>ตกขาวกลิ่นคาว ไม่ค่อยคัน</b></p><ol><li><b>ตกขาวบาง ขาว-เทา เนื้อเดียวกัน:</b> mucin ถูกเอนไซม์ของแบคทีเรียย่อยจนเหลว</li><li><b>Whiff test บวก:</b> KOH ทำให้เป็นด่าง putrescine และ cadaverine จึงระเหยเป็นกลิ่นคาวปลา</li><li><b>pH &gt; 4.5:</b> ขาด lactic acid จาก Lactobacillus วัดที่ผนังด้านข้าง เลี่ยงมูกปากมดลูกซึ่งเป็นด่าง</li><li><b>Clue cells &gt; 20%:</b> เซลล์เยื่อบุที่มีแบคทีเรียเกาะเต็มจนมองขอบไม่ชัด</li></ol><p><b>ต้องกี่อย่าง:</b> ≥ 3 ใน 4 มีความไวราว 90% ส่วน gold standard ในงานวิจัยคือ <b>Nugent score 7–10</b> จาก Gram stain</p><table><tr><th></th><th>BV</th><th>Candida</th><th>Trichomonas</th></tr><tr><td><b>pH</b></td><td>&gt; 4.5</td><td>≤ 4.5</td><td>&gt; 4.5</td></tr><tr><td><b>เด่น</b></td><td>กลิ่นคาว</td><td>คัน เป็นก้อน</td><td>เป็นฟอง WBC มาก</td></tr><tr><td><b>สไลด์</b></td><td>clue cells</td><td>hyphae</td><td>เชื้อเคลื่อนไหว</td></tr></table><p><b>รักษา:</b> metronidazole 500 mg วันละ 2 ครั้ง 7 วัน, metronidazole gel หรือ clindamycin cream · หญิงตั้งครรภ์รักษาเมื่อมีอาการ</p><p>'+F+'require 3/4 · thin greyish-white homogeneous discharge · whiff test positive · vaginal pH &gt; 4.5 · clue cells &gt; 20%</p>')
k=R+'6'
Q(k,
interp='ถาม <b>non-contraceptive benefits ของยาเม็ดคุมกำเนิดฮอร์โมนรวม 5 อย่าง</b> — ไฟล์ระบุว่าเลือกตอบอะไรก็ได้ จึงควรเลือก<b>อย่างที่หลักฐานแน่นที่สุด</b> และไม่ซ้ำกลุ่มกัน',
trap='รายการในไฟล์มี <b>ฮอร์โมนทดแทนวัยหมดประจำเดือนและป้องกันกระดูกพรุน</b> ซึ่งหลักฐานอ่อน ยาคุมมี estrogen ขนาดสูงกว่า MHT จึงไม่ใช้แทนกัน อีกจุดคือ <b>migraine with aura</b> ห้ามใช้ ต่างจาก menstrual migraine ที่ไม่มี aura',
summary=[
'<b>เลือดประจำเดือนลดและปวดน้อยลง</b> ใช้ได้ใน endometriosis และ leiomyoma ที่เลือดออกมาก จึงลดภาวะซีดด้วย',
'<b>คุมรอบให้สม่ำเสมอ</b> โดยเฉพาะ PCOS และป้องกันเยื่อบุหนาจากการไม่ตกไข่',
'<b>ลดสิวและขนดก</b> จาก LH ลดลงและ SHBG เพิ่มขึ้น จึงเหลือ testosterone อิสระน้อย',
'<b>ลดมะเร็งรังไข่ 30–50%</b> และมะเร็งเยื่อบุมดลูกอย่างน้อย 30% ผลอยู่ต่อหลังหยุดหลายปี',
'<b>ลด PMS/PMDD</b> และ menstrual migraine ที่ไม่มี aura เมื่อใช้แบบต่อเนื่อง',
'<b>อื่น ๆ</b>: benign breast disease, functional ovarian cyst, ท้องนอกมดลูก และ PID ชนิดรุนแรงพบน้อยลง',
'<b>หลักฐานอ่อน</b>: ป้องกันกระดูกพรุน และรักษา vasomotor symptoms ควรเลือกเป็นลำดับท้าย'],
opinion='<b>เห็นด้วยกับไฟล์</b>ว่าเลือกตอบได้ ความมั่นใจสูง — แต่ <b>กระดูกพรุนและ vasomotor symptoms หลักฐานอ่อน</b> ไฟล์รับจึงนับให้ ตอนสอบเลือกลดเลือด/ปวด คุมรอบ สิว/ขนดก ลดมะเร็งรังไข่ และลดมะเร็งเยื่อบุมดลูกก่อน',
mnemonic='<b>"รอบ-เลือด-ขน-มะเร็ง 2-อารมณ์"</b> — cycle · bleeding · acne/hirsutism · ovary + endometrium · PMS',
variants=[
'หญิง 24 ปี PMDD ต้องการคุมกำเนิดด้วย → <b>COC สูตร drospirenone ได้ทั้งสองอย่าง</b>',
'ปวดไมเกรนเห็นแสงซิกแซกก่อนปวด ขอยาคุม → <b>migraine with aura ห้าม COC เพราะเสี่ยง stroke</b>',
'หญิง 55 ปี ร้อนวูบวาบมาก หมดประจำเดือน 3 ปี → <b>ใช้ MHT ไม่ใช่ COC</b>',
'BRCA1 ถามผล COC ต่อมะเร็งรังไข่ → <b>ลดความเสี่ยงได้ แต่ไม่แทนการตัดรังไข่และท่อ</b>'])
S(k+'#1',exp='<ul><li><b>ลดเลือดและปวดประจำเดือน:</b> progestin ทำให้เยื่อบุบาง prostaglandin ลดลง ช่วยทั้ง endometriosis และเลือดออกจาก leiomyoma (ก้อนไม่ได้เล็กลง) จึงลดภาวะซีด</li><li><b>คุมรอบ:</b> ให้ฮอร์โมนเป็นรอบแทนการไม่ตกไข่ใน PCOS และ<b>ป้องกัน endometrial hyperplasia</b></li><li><b>ลด hirsutism และ acne:</b> LH ลด รังไข่สร้าง androgen น้อย SHBG สูงจึงเหลือ testosterone อิสระน้อย</li><li><b>ลดมะเร็งเยื่อบุมดลูกและรังไข่:</b> progestin ต้าน estrogen และหยุดการตกไข่ มะเร็งรังไข่ลด 30–50% เยื่อบุมดลูกลด ≥ 30% (NCI) ผลอยู่นานหลังหยุด</li><li><b>PMS/PMDD:</b> ฮอร์โมนไม่แกว่ง ใช้สูตร drospirenone</li><li><b>Menstrual migraine:</b> แบบต่อเนื่องช่วยเลี่ยงช่วง estrogen ตก แต่ <b>migraine with aura ห้ามใช้</b></li><li><b>Benign breast disease, functional cyst, ท้องนอกมดลูก, PID รุนแรง</b> พบน้อยลง</li></ul><p><b>ระวัง:</b> มะเร็งเต้านมเสี่ยงเพิ่มเล็กน้อยขณะใช้แล้วลดลงหลังหยุด จึงลดแค่ benign breast disease · กระดูกและ vasomotor ช่วยได้บ้างในช่วง perimenopause แต่หลังหมดประจำเดือนใช้ MHT</p><p>'+F+'reduced bleeding in endometriosis and leiomyoma · cycle control · benign breast disease · hirsutism, acne · hormonal replacement, vasomotor, osteoporosis · premenstrual syndrome · menstrual migraine · endometrial and ovarian cancer (เลือกเลย)</p>')
k=R+'7'
Q(k,
interp='ถาม <b>สาเหตุที่แก้ได้ของ urinary incontinence 5 อย่าง</b> — ไฟล์ใช้ DIAPPERS จึงเลือก 5 จาก 8 หัวข้อ โดยควรยกตัวอย่างในหัวข้อยาและปัสสาวะมากด้วย เพราะเป็นส่วนที่กรรมการดูว่าเข้าใจจริง',
trap='คนมักเขียนยาหลายตัวแยกเป็นหลายอย่าง ทั้งที่ <b>diuretics, ACEI และ sedatives รวมเป็น pharmaceuticals หัวข้อเดียว</b> หรือตอบ prolapse กับ vesicovaginal fistula ซึ่งต้องผ่าตัด ไม่ใช่เหตุชั่วคราวในชุดนี้',
summary=[
'<b>สมองและจิตใจ</b>: Delirium · Psychological เช่น major depression ทำให้ไม่รับรู้หรือไม่ใส่ใจจะไปห้องน้ำ',
'<b>ทางเดินปัสสาวะและช่องคลอด</b>: Infection (UTI) · Atrophic vaginitis/urethritis จากขาด estrogen',
'<b>ยา</b>: diuretics, anticholinergics, antihistamines, sedatives, antidepressants, ACEI, alcohol',
'<b>ปัสสาวะมาก</b>: DM, DI, ยาขับปัสสาวะ, hypercalcemia, caffeine',
'<b>เคลื่อนไหวลำบาก</b>และ<b>อุจจาระอุดตัน</b> พบบ่อยในผู้สูงอายุที่นอนโรงพยาบาลนาน',
'<b>ไอเรื้อรัง</b>จาก ACEI หรือติดเชื้อทางเดินหายใจ เพิ่มแรงดันในช่องท้องจนเล็ดแบบ stress',
'แก้สาเหตุเหล่านี้แล้ว<b>ประเมินซ้ำก่อน</b>ให้ยาคุมกระเพาะปัสสาวะหรือผ่าตัด'],
opinion='<b>เห็นด้วยกับไฟล์ทั้งหมด</b> ความมั่นใจสูง เพราะ DIAPPERS เป็นกรอบมาตรฐาน — ไฟล์เพิ่ม<b>การไอจากติดเชื้อทางเดินหายใจ</b>ไว้ในหัวข้อ infection ซึ่งใช้ได้ แต่ตอนสอบเขียน UTI เป็นตัวอย่างหลักจะตรงกว่า',
mnemonic='<b>DIAPPERS</b> = ผ้าอ้อม — ใส่ชั่วคราว แก้เหตุแล้วถอดได้',
variants=[
'หญิง 75 ปี หลังผ่าตัดสะโพก สับสน ปัสสาวะราด → <b>คิดถึง delirium ให้แก้สาเหตุก่อน</b>',
'ช่องคลอดแห้ง แสบ ปัสสาวะรีบ UA ปกติ → <b>atrophic urethritis ให้ vaginal estrogen</b>',
'เล็ดตลอดเวลาหลังตัดมดลูก 2 สัปดาห์ → <b>vesicovaginal fistula ไม่ใช่เหตุชั่วคราว</b>',
'กิน doxazosin คุมความดัน แล้วไอเล็ด → <b>α-blocker คลาย urethra ให้เปลี่ยนยา</b>'])
S(k+'#1',exp='<ul><li><b>D — Delirium:</b> สับสนจนไม่รับรู้ว่าปวดปัสสาวะ หายเมื่อแก้เหตุของ delirium</li><li><b>I — Infection:</b> UTI ทำให้เยื่อบุไวและปวดรีบ ส่วนติดเชื้อทางเดินหายใจทำให้ไอแล้วเล็ด</li><li><b>A — Atrophic vaginitis/urethritis:</b> ขาด estrogen เยื่อบุบาง urethra ปิดไม่สนิท ให้ <b>vaginal estrogen</b></li><li><b>P — Pharmaceuticals:</b> diuretic เพิ่มปัสสาวะ · anticholinergic, antihistamine และ antidepressant บางตัวทำให้ปัสสาวะคั่งแล้วล้น · sedative และ alcohol ทำให้ไม่รู้ตัว · ACEI ทำให้ไอ · α-blocker คลาย urethra</li><li><b>P — Psychological:</b> ซึมเศร้าจนไม่ใส่ใจไปห้องน้ำ</li><li><b>E — Excess urine output:</b> DM, DI, hypercalcemia, heart failure, ดื่มน้ำหรือ caffeine มาก กระเพาะปัสสาวะเต็มเร็ว</li><li><b>R — Restricted mobility:</b> กระเพาะปัสสาวะปกติแต่ไปไม่ทัน เรียก functional incontinence</li><li><b>S — Stool impaction:</b> ก้อนอุจจาระกดกระเพาะปัสสาวะและ urethra จนรีบหรือล้น ต้องระบายออก</li></ul><p><b>ขั้นต่อไป:</b> UA, ทบทวนยา, bladder diary และ PVR แล้วแก้ทีละเหตุ ถ้ายังเล็ดจึง<b>แยกชนิด stress, urge, overflow, mixed</b> เพราะแต่ละชนิดรักษาต่างกัน</p><p>'+F+'Delirium · Infection เช่น UTI, respiratory tract infection (coughing) · Atrophic vaginitis · Pharmaceutical use · Psychogenic เช่น MDD · Excessive urine output เช่น DM, DI · Reduced mobility · Stool impaction (วงกลม DIAPPERS)</p>')
k=R+'8'
Q(k,
interp='ถาม <b>ชนิดของ female sexual dysfunction 5 อย่าง</b> — ตอบเป็นชื่อ disorder ตาม DSM-5 ซึ่งยุบของเดิมเหลือไม่กี่กลุ่ม หรือจะตอบชุด DSM-IV ก็ได้ แต่<b>ไม่ควรผสม 2 ระบบจนซ้ำกัน</b>',
trap='คนมักเขียน <b>desire disorder กับ arousal disorder แยกกันแล้วใส่ FSIAD ด้วย</b> จึงนับซ้ำ เช่นเดียวกับ dyspareunia, vaginismus และ GPPPD — เลือกระบบเดียว ถ้าใช้ DSM-5 ให้<b>รวม</b> ถ้าใช้ DSM-IV ให้แยก',
summary=[
'<b>FSIAD</b>: ความสนใจทางเพศหรือการตื่นตัวลดลง โดย DSM-5 รวม 2 โรคเดิมไว้ด้วยกัน',
'<b>Female orgasmic disorder</b>: ไม่ถึงจุดสุดยอด ช้า หรือความรู้สึกลดลงชัดเจน',
'<b>GPPPD</b>: เจ็บ กลัวเจ็บ หรือสอดใส่ไม่ได้ รวม dyspareunia กับ vaginismus',
'<b>Substance/medication-induced</b>: เริ่มหลังได้หรือหยุดสาร เช่น SSRI, alcohol, opioids จึงต้องถามยาทุกราย',
'<b>Other specified / unspecified</b> ใช้เมื่อมีความทุกข์ใจจริงแต่ไม่ครบเกณฑ์ของกลุ่มอื่น',
'เกณฑ์ร่วม: อาการ <b>≥ 6 เดือน</b> เกิด 75–100% ของโอกาส และทำให้ทุกข์ใจ',
'<b>Sexual aversion disorder</b> อยู่ใน DSM-IV แต่ถูกตัดออกจาก DSM-5 แล้ว ใช้ตอบได้เฉพาะเมื่อยึดชุดเก่า'],
opinion='<b>เห็นด้วยกับ 4 อย่างแรก</b>ในไฟล์ แต่อย่างที่ 5 คือ sexual aversion ไม่มีใน DSM-5 แล้ว ไฟล์ก็บอกเอง ความมั่นใจกลางถึงสูง เพราะไม่รู้ว่าใช้ DSM ฉบับใด ตอนสอบใช้ <b>other specified/unspecified</b> แทน',
mnemonic='<b>"อยาก-ถึง-เจ็บ-ยา-อื่น"</b> — FSIAD · Orgasmic · GPPPD · Substance · Other',
variants=[
'เริ่ม sertraline แล้วไม่ถึงจุดสุดยอด เดิมปกติ → <b>medication-induced sexual dysfunction</b>',
'กล้ามเนื้อช่องคลอดเกร็งจนตรวจภายในไม่ได้ 1 ปี ทุกข์ใจมาก → <b>GPPPD</b>',
'ไม่สนใจเรื่องเพศมา 1 ปี แต่ไม่ทุกข์ใจ → <b>ไม่เข้าเกณฑ์ เพราะไม่มี distress</b>',
'หญิง 60 ปี เจ็บเวลามีเพศสัมพันธ์ เยื่อบุบางซีด → <b>GSM เริ่มด้วย vaginal estrogen</b>'])
S(k+'#1',exp='<p><b>วิธีจัดกลุ่ม:</b> ไล่ตามวงจรตอบสนองทางเพศ คือ อยาก ตื่นตัว ถึงจุดสุดยอด แล้วเพิ่มกลุ่มเจ็บและกลุ่มจากยา DSM-5 <b>ยุบ desire กับ arousal</b> เพราะในผู้หญิงมักเกิดคู่กัน</p><table><tr><th>DSM-5</th><th>ลักษณะ</th><th>DSM-IV เดิม</th></tr><tr><td><b>FSIAD</b></td><td>สนใจ คิดถึง หรือตื่นตัวทางเพศลดลง</td><td>hypoactive desire + arousal disorder</td></tr><tr><td><b>Female orgasmic disorder</b></td><td>ไม่ถึง ช้า หรือเบาลงมาก</td><td>ชื่อเดิม</td></tr><tr><td><b>GPPPD</b></td><td>เจ็บ กลัวเจ็บ หรือเกร็งจนสอดใส่ไม่ได้</td><td>dyspareunia + vaginismus</td></tr><tr><td><b>Substance/medication-induced</b></td><td>สัมพันธ์กับเวลาเริ่มหรือหยุดสาร เช่น SSRI, alcohol</td><td>มีเช่นกัน</td></tr><tr><td><b>Other specified/unspecified</b></td><td>ทุกข์ใจแต่ไม่ครบเกณฑ์</td><td>NOS</td></tr></table><p><b>เกณฑ์ร่วมของ 3 กลุ่มแรก:</b> ≥ 6 เดือน ทุกข์ใจชัด และไม่ได้อธิบายได้ด้วยโรคจิตเวชอื่น ความรุนแรงในความสัมพันธ์ ยา หรือโรคกาย · FSIAD กับ orgasmic เกิดราว 75–100% ของโอกาส</p><p><b>ดูแล:</b> ถามยา โรคร่วม และความสัมพันธ์ ตรวจหา atrophy/vulvodynia แล้วให้ sex therapy, vaginal estrogen, dilator/กายภาพอุ้งเชิงกราน หรือปรับยา</p><p>'+F+'FSIAD · female orgasmic disorder · GPPPD · substance/medication-induced · sexual aversion disorder (DSM-4 มีแต่ตัดทิ้งไปแล้ว)</p>')
k=R+'9'
Q(k,
interp='ถาม <b>ภาวะแทรกซ้อนของแม่ 5 อย่าง</b> จากการคลอดยาก (dystocia) — ไฟล์วงคำว่า “ในมารดาที่” ไว้ แปลว่าผลต่อทารกไม่ได้คะแนน ให้ไล่ตามเวลา ระหว่างคลอด หลังคลอด และระยะยาว',
trap='คนมักเขียน <b>brachial plexus injury, birth asphyxia หรือ caput</b> ซึ่งเป็นของทารก หรือเขียน<b>สาเหตุ</b>ของคลอดยาก เช่น CPD แทนผลที่ตามมา — เช็กทุกคำตอบว่าเกิดที่ตัวแม่และเกิดหลังคลอดยาก',
summary=[
'<b>มดลูกแตก</b> เมื่อส่วนนำติดแล้วมดลูกยังหดรัดตัว เสี่ยงมากถ้ามีแผลเดิมหรือได้ oxytocin เกินขนาด',
'<b>ตกเลือดหลังคลอด</b> จากมดลูกล้า (atony) และแผลฉีกขาดของปากมดลูกหรือช่องคลอด',
'<b>Chorioamnionitis</b> เพราะถุงน้ำแตกนานและตรวจภายในหลายครั้ง เชื้อจึงขึ้นจากช่องคลอด',
'<b>Postpartum endometritis</b> ต่อเนื่องจากการติดเชื้อ และเสี่ยงขึ้นเมื่อผ่าคลอด',
'<b>เส้นประสาทขาบาดเจ็บ</b> จากศีรษะทารกกด หรือท่า lithotomy นาน จนอาจเดินปลายเท้าตก (foot drop)',
'<b>Urinary retention</b> และ fistula จากกระเพาะปัสสาวะถูกกดนานจนบวมหรือเนื้อตาย',
'<b>ระยะยาว</b>: pelvic organ prolapse, incontinence และผลจากการผ่าคลอดหรือใช้เครื่องมือ'],
opinion='<b>เห็นด้วยกับไฟล์ทั้งหมด</b> ความมั่นใจสูง เพราะทุกอย่างอธิบายได้จากมดลูกล้า ติดเชื้อ และแรงกดนาน — ตอนสอบเขียน<b>มดลูกแตก ตกเลือด ติดเชื้อ 2 ชนิด และเส้นประสาท</b> แล้วเติม urinary retention เป็นตัวสำรอง',
mnemonic='<b>"แตก-ตก-ติด-ชา-คั่ง"</b> — Rupture · PPH · Infection · Nerve · Retention',
variants=[
'คลอดนาน เบ่ง 4 ชม. หลังคลอดเดินปลายเท้าตก → <b>common peroneal หรือ lumbosacral nerve injury</b>',
'เคยผ่าคลอด เจ็บท้องรุนแรง หยุดหดรัดตัว ส่วนนำถอยขึ้น → <b>uterine rupture ผ่าตัดด่วน</b>',
'คลอดติดขัด 2 วัน ต่อมามีปัสสาวะไหลทางช่องคลอดตลอด → <b>vesicovaginal fistula</b>',
'หลังคลอดนาน มดลูกนิ่ม เลือดออก 1,200 mL → <b>PPH จาก atony นวดมดลูกและให้ uterotonic</b>'])
S(k+'#1',exp='<p><b>ต้นเหตุ 3 ทาง:</b> มดลูกทำงานหนักจนล้า · เวลานานเปิดทางให้เชื้อ · <b>ส่วนนำกดเนื้อเยื่อแม่นาน</b></p><table><tr><th>ภาวะแทรกซ้อน</th><th>เกิดได้อย่างไร</th></tr><tr><td><b>Uterine rupture/tear</b></td><td>ส่วนนำไม่ลง lower segment ถูกยืดจนบางแล้วฉีก เสี่ยงขึ้นเมื่อมีแผลเดิมหรือได้ oxytocin</td></tr><tr><td><b>Postpartum hemorrhage</b></td><td>กล้ามเนื้อล้า บีบหลอดเลือดที่รกลอกไม่ได้ ร่วมกับแผลฉีกขาด</td></tr><tr><td><b>Chorioamnionitis</b></td><td>เชื้อจากช่องคลอดขึ้นไปหลังถุงน้ำแตกนานและ PV หลายครั้ง</td></tr><tr><td><b>Postpartum endometritis</b></td><td>เชื้อเดิมค้างที่เยื่อบุและแผลรก ผ่าคลอดยิ่งเสี่ยง</td></tr><tr><td><b>Lower-extremity nerve injury</b></td><td>กด lumbosacral plexus หรือ peroneal nerve ในท่า lithotomy</td></tr><tr><td><b>Urinary retention</b></td><td>กระเพาะปัสสาวะถูกกดจนบวม และยืดเกินจนไม่บีบตัว</td></tr></table><p><b>เสริมได้:</b> vesicovaginal/rectovaginal fistula จาก pressure necrosis · แผลฝีเย็บระดับ 3–4 จาก forceps/vacuum · pelvic floor เสื่อม · ขาดน้ำ ketosis อ่อนล้า</p><p><b>ป้องกัน:</b> ติดตามความก้าวหน้าการคลอด ให้ oxytocin เมื่อเหมาะ ลดจำนวน PV สวนปัสสาวะเมื่อเต็ม เปลี่ยนท่าขา และ<b>ไม่ปล่อยให้ติดขัดนาน</b></p><p>'+F+'uterine rupture/tear · postpartum hemorrhage (from atony) · chorioamnionitis · postpartum endometritis · lower extremities nerve injury · urinary retention</p>')
k=R+'10'
Q(k,
interp='ถาม <b>สาเหตุที่พบบ่อยของเลือดออกหลังหมดประจำเดือน 5 อย่าง</b> — คำว่าพบบ่อยทำให้ต้องเรียงจาก atrophy และ exogenous estrogen ก่อน แล้วตามด้วย polyp, hyperplasia และ cancer',
trap='คนมักเอา <b>cervical cancer หรือ trauma</b> มาแทน hyperplasia หรือ polyp ทั้งที่พบน้อยกว่า และบางคนไม่เขียน endometrial cancer เพราะคิดว่าไม่บ่อย — มะเร็งพบราว <b>10%</b> และเป็นเหตุผลที่ต้องตรวจทุกราย',
summary=[
'<b>พบบ่อยที่สุด</b>: atrophic vaginitis/endometrium และการใช้ exogenous estrogen',
'<b>ก้อนและเยื่อบุหนา</b>: endometrial polyp · endometrial hyperplasia ซึ่งบางชนิดกลายเป็นมะเร็งได้',
'<b>Endometrial cancer</b> ราว 10% ต้องตัดออกก่อนสรุปว่าเป็น atrophy',
'<b>พบน้อยกว่า</b>: cervical polyp, cervical cancer, บาดเจ็บ, เพศสัมพันธ์ จึงต้องส่อง speculum ทุกราย',
'ปัจจัยเสี่ยงมะเร็ง: <b>อ้วน DM, unopposed estrogen, tamoxifen</b>, ไม่มีบุตร, PCOS, Lynch syndrome',
'เยื่อบุ <b>≤ 4 mm เสี่ยงมะเร็งต่ำมาก</b> · &gt; 4 mm หรือออกซ้ำต้องเก็บชิ้นเนื้อ',
'ACOG เม.ย. 2026 ให้ <b>TVS ร่วมกับชิ้นเนื้อตั้งแต่แรก</b>ในคนส่วนใหญ่ (สรุปจากแหล่งรอง)'],
opinion='<b>เห็นด้วยกับไฟล์</b> ความมั่นใจสูง — ถ้าให้เลือกที่พบบ่อย ให้ใช้ <b>atrophy, exogenous estrogen, polyp, hyperplasia และ endometrial cancer</b> · การตรวจต่างกัน RTCOG ใช้จุดตัด 4 mm ส่วน ACOG 2026 เก็บชิ้นเนื้อกว้างกว่า',
mnemonic='<b>"ฝ่อกับฮอร์โมนมาก่อน ติ่ง หนา ร้าย ตามมา"</b>',
variants=[
'หญิง 60 ปี ช่องคลอดแห้ง เลือดออกครั้งเดียว เยื่อบุ 3 mm ไม่มีปัจจัยเสี่ยง → <b>น่าจะ atrophy นัดติดตาม</b>',
'เยื่อบุ 3 mm แต่เลือดออกเป็นครั้งที่ 3 → <b>เก็บชิ้นเนื้อหรือ hysteroscopy</b>',
'ใช้ estrogen อย่างเดียว 4 ปี ยังมีมดลูก → <b>เสี่ยง hyperplasia/cancer เก็บชิ้นเนื้อ</b>',
'ส่อง speculum เห็นก้อนเปื่อยที่ปากมดลูก → <b>biopsy ก้อนนั้น ไม่ใช่แค่ Pap</b>'])
S(k+'#1',exp='<table><tr><th>สาเหตุ</th><th>สัดส่วนคร่าว ๆ</th><th>กลไก</th></tr><tr><td><b>Atrophy</b> ช่องคลอด/เยื่อบุมดลูก</td><td>~ 60%</td><td>ขาด estrogen เยื่อบุบาง หลอดเลือดแตกง่าย</td></tr><tr><td><b>Exogenous estrogen (MHT)</b></td><td>~ 15–25%</td><td>กระตุ้นเยื่อบุแล้วหลุดไม่พร้อมกัน</td></tr><tr><td><b>Endometrial polyp</b></td><td>~ 2–12%</td><td>ติ่งมีหลอดเลือดเปราะ</td></tr><tr><td><b>Endometrial hyperplasia</b></td><td>~ 5–10%</td><td>estrogen ไม่มี progesterone ต้าน</td></tr><tr><td><b>Endometrial cancer</b></td><td>~ 10%</td><td>เนื้องอกตายและเลือดออก</td></tr></table><p>น้อยกว่านี้คือ <b>cervical polyp, cervical cancer, trauma และเพศสัมพันธ์</b> จึงต้องส่อง speculum ทุกราย</p><p><b>ตรวจ:</b> ACOG CO 734 (2018) ให้เริ่มด้วย TVUS หรือ office biopsy ก็ได้ · ≤ 4 mm เสี่ยงต่ำมาก · &gt; 4 mm หรือออกซ้ำเก็บชิ้นเนื้อ ไม่พอหรือยังออกทำ hysteroscopy ± D&amp;C · RTCOG GY 65-025 ใช้ 4 mm เช่นกัน · <b>ACOG เม.ย. 2026</b> ให้ TVS ร่วมกับชิ้นเนื้อในส่วนใหญ่ ข้ามได้เฉพาะออกครั้งเดียว ≤ 4 mm เห็นชัดทั้งหมด ไม่มีปัจจัยเสี่ยงเด่น และติดตามได้ (แหล่งรอง)</p><p>'+F+'atrophic vaginitis · exogenous estrogen use (more common) · atrophic endometrium · endometrial polyp · endometrial hyperplasia · endometrial cancer · cervical polyp · cervical cancer · mechanical injury</p>')
save('patch_sa_04b')
