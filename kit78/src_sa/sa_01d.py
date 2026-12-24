from _sv import *
R='short ans รวม||'
k=R+'17'
Q(k,
interp='ถามว่า <b>Apgar score คืออะไร</b> คำตอบเต็มต้องมี 3 ส่วน คือใช้ประเมินสภาพทารกแรกเกิดที่ 1 และ 5 นาที มี 5 องค์ประกอบ และให้ช่องละ 0–2 รวม 10',
trap='เข้าใจผิดบ่อยว่า<b>ต้องรอ Apgar 1 นาทีก่อนเริ่มกู้ชีพ</b> ที่ถูกคือเริ่มทันทีตามการหายใจ อัตราหัวใจ และ tone อีกจุดคือให้ปลายมือเท้าเขียว 2 คะแนน ทั้งที่ <b>acrocyanosis ได้ 1</b>',
summary=[
'ประเมินที่ <b>1 และ 5 นาที</b>หลังคลอด เต็ม 10 คะแนน ใช้สื่อสารสภาพทารกและผลของการช่วยเหลือ',
'<b>5 องค์ประกอบ</b>: Appearance, Pulse, Grimace, Activity, Respiration ช่องละ 0, 1, 2',
'คะแนน 5 นาทีตาม AAP/ACOG: <b>7–10 reassuring · 4–6 moderately abnormal · 0–3 low</b>',
'5 นาทีได้ &lt; 7 → <b>ประเมินซ้ำทุก 5 นาทีจนถึง 20 นาที</b>',
'<b>1 นาที</b>บอกสภาพแรกคลอด · <b>5 นาที</b>บอกการตอบสนองต่อการช่วย และสัมพันธ์กับการเสียชีวิตมากกว่า',
'<b>Apgar ต่ำอย่างเดียว</b>วินิจฉัย birth asphyxia ไม่ได้ ต้องดู cord blood gas และอาการทางสมองร่วม',
'<b>ค่าต่ำจากเหตุอื่น</b>ได้ เช่น คลอดก่อนกำหนด ยาที่แม่ได้รับ และความพิการแต่กำเนิด ต้องแยกก่อนสรุป'],
opinion='เห็นด้วยกับไฟล์เรื่องเวลาและ 5 องค์ประกอบ <b>ความมั่นใจสูง</b> ส่วนที่ไฟล์ว่า 1 นาทีบอก O2 ในเลือดและระดับการช่วยเหลือ<b>พูดเกินไป</b> เพราะ AAP/ACOG ไม่ใช้ Apgar ตัดสินการกู้ชีพ ตอนสอบเขียนนิยาม เวลา และตารางคะแนน',
mnemonic='<b>APGAR</b> — Appearance, Pulse, Grimace, Activity, Respiration',
variants=[
'ตัวชมพู ปลายมือเท้าเขียว HR 120 ร้องดี หน้านิ่ว งอแขนขาเล็กน้อย → <b>1+2+1+1+2 = 7</b>',
'ที่ 5 นาทีได้ 5 คะแนน ต้องประเมินต่ออย่างไร → <b>ซ้ำทุก 5 นาทีถึง 20 นาที</b>',
'แรกคลอดไม่หายใจ ตัวอ่อนปวกเปียก รอให้คะแนนครบ 1 นาทีไหม → <b>ไม่รอ เริ่มกู้ชีพทันที</b>',
'Apgar 5 นาที = 3 แต่ cord pH 7.28 สรุป asphyxia ได้ไหม → <b>ไม่ได้ หาสาเหตุอื่น</b>'])
S(k+'#1',exp='<p><b>Apgar score</b> คือคะแนนสรุป<b>สภาพทารกแรกเกิด</b>และการตอบสนองต่อการช่วยเหลือ ให้ที่ 1 และ 5 นาทีหลังคลอด</p><table><tr><th></th><th>0</th><th>1</th><th>2</th></tr><tr><td><b>Appearance</b> (สีผิว)</td><td>ซีด/เขียวทั้งตัว</td><td>ลำตัวชมพู ปลายมือเท้าเขียว</td><td>ชมพูทั้งตัว</td></tr><tr><td><b>Pulse</b> (HR)</td><td>ไม่มี</td><td>&lt; 100</td><td>≥ 100</td></tr><tr><td><b>Grimace</b> (reflex)</td><td>ไม่ตอบสนอง</td><td>หน้านิ่ว</td><td>ร้อง/ไอ/จาม</td></tr><tr><td><b>Activity</b> (tone)</td><td>ปวกเปียก</td><td>งอแขนขาเล็กน้อย</td><td>เคลื่อนไหวดี</td></tr><tr><td><b>Respiration</b></td><td>ไม่หายใจ</td><td>ช้า ไม่สม่ำเสมอ</td><td>ร้องดี</td></tr></table><ul><li><b>เหตุผล:</b> เมื่อขาดออกซิเจน สีผิวและการหายใจเสียก่อน หัวใจช้าลงเป็นสัญญาณรุนแรง</li><li><b>5 นาทีได้ 0–3</b> สัมพันธ์กับการตายและความผิดปกติทางระบบประสาทในระดับประชากร แต่ทำนายรายคนไม่ได้</li></ul><p><b>ที่ไฟล์เขียน:</b> คะแนนประเมินทารกที่ 1 และ 5 นาที เต็ม 10 จาก appearance, pulse, grimace, activity, respiration · 1 นาทีบอก O2 และการช่วยเหลือ (ปัจจุบันไม่ใช้ตัดสินการกู้ชีพ) · 5 นาทีสัมพันธ์กับ morbidity และ mortality</p>')

k=R+'18'
Q(k,
interp='คำถามสั้นมาก ไฟล์ตีความว่าถาม<b>สาเหตุหรือปัจจัยเสี่ยงของทารก LGA</b> 5 อย่าง คือน้ำหนัก &gt; 90th percentile ตามอายุครรภ์ ไม่ใช่ยอดมดลูกสูงกว่าอายุครรภ์',
trap='สับสนกับ <b>size &gt; date</b> แล้วตอบ full bladder, wrong LMP, polyhydramnios หรือ myoma ซึ่งไม่ทำให้ทารกตัวโต อีกจุดคือใช้ LGA กับ macrosomia แทนกัน <b>LGA เทียบ percentile</b> ส่วน macrosomia ใช้น้ำหนักจริง',
summary=[
'<b>LGA</b> = น้ำหนัก &gt; P90 ตาม GA · <b>macrosomia</b> = ≥ 4,000 หรือ ≥ 4,500 g ไม่ขึ้นกับ GA',
'<b>Maternal diabetes</b> สำคัญที่สุดและลดได้ด้วยการคุมน้ำตาล ทั้ง pregestational และ GDM',
'<b>Maternal obesity และน้ำหนักขึ้นมาก</b> เพิ่มความเสี่ยงได้แม้แม่ไม่มีเบาหวาน',
'<b>Postterm &gt; 42 สัปดาห์</b> ทารกโตต่อเมื่อรกยังทำงานดี ถ้ารกเสื่อมจะผอมแทน (postmaturity)',
'<b>พันธุกรรมและประวัติ</b>: Beckwith–Wiedemann, พ่อแม่ตัวใหญ่, male fetus, multiparity, เคยคลอดตัวโต',
'<b>ผลเสีย</b>: shoulder dystocia, brachial plexus injury, CPD, PPH, neonatal hypoglycemia',
'RTCOG OB 63-023: <b>ไม่ชักนำก่อน 39 สัปดาห์</b>เพียงเพราะสงสัยทารกตัวโต'],
opinion='เห็นด้วยกับไฟล์ แต่<b>ความมั่นใจปานกลาง</b> เพราะไฟล์เองไม่แน่ใจว่าถามอะไร ถ้าหมายถึงยอดมดลูกสูงเกิน คำตอบจะเป็นแฝด น้ำคร่ำมาก วันผิด ตอนสอบ<b>เขียนนิยาม LGA ก่อน</b>แล้วเริ่มด้วยเบาหวาน ส่วน TGA เป็นความสัมพันธ์ที่อ่อนกว่า',
mnemonic='<b>"DO POST GENE"</b> — Diabetes · Obesity · Postterm · Genetic syndrome/พันธุกรรมพ่อแม่',
variants=[
'GDM คุมไม่ดี ทารกท้องใหญ่กว่าศีรษะ กลไกใด → <b>fetal hyperinsulinemia</b>',
'ทารกแรกเกิดตัวโต ลิ้นโต omphalocele น้ำตาลต่ำ คิดถึงอะไร → <b>Beckwith–Wiedemann syndrome</b>',
'ทารก 3,900 g ที่ 36 สัปดาห์ เรียก LGA หรือ macrosomia → <b>LGA ยังไม่ถึง 4,000 g</b>',
'เบาหวาน EFW 4,600 g GA 39 สัปดาห์ คลอดอย่างไร → <b>พิจารณาผ่าคลอด</b> (&gt; 4,500 g)'])
S(k+'#1',exp='<p><b>หลักคิด:</b> ทารกโตเกินเมื่อได้<b>อาหารมากเกิน มี growth factor มาก หรือมีเวลาโตนานขึ้น</b></p><ul><li><b>Maternal diabetes:</b> glucose แม่สูงผ่านรก → ตับอ่อนทารกหลั่ง insulin มาก → สะสมไขมันและโปรตีน (Pedersen hypothesis) ไหล่และลำตัวจึงใหญ่กว่าศีรษะ</li><li><b>Maternal obesity/weight gain มาก:</b> ดื้อ insulin และมีกรดไขมันส่งผ่านรกมากขึ้น</li><li><b>Postterm:</b> โตต่อหลังครบกำหนดถ้ารกยังดี</li><li><b>Genetic syndrome:</b> Beckwith–Wiedemann มี IGF-2 ทำงานเกิน</li><li><b>Fetal heart disease เช่น TGA:</b> พบสัมพันธ์กับทารกตัวใหญ่ และเบาหวานในแม่เพิ่มความเสี่ยงทั้งสองอย่าง</li><li><b>อื่น ๆ:</b> เคยคลอดตัวโต multiparity ทารกเพศชาย พ่อแม่ตัวใหญ่ ซึ่งสะท้อนพันธุกรรมและสภาพแม่ที่เกิดซ้ำ</li></ul><p><b>ภาวะแทรกซ้อน:</b> shoulder dystocia, brachial plexus injury, CPD, PPH, neonatal hypoglycemia</p><p><b>ที่ไฟล์เขียน:</b> postdatism (GA &gt; 42 weeks), maternal diabetes, maternal obesity, congenital disorders เช่น Beckwith–Wiedemann, heart diseases เช่น TGA และกำกับว่า<b>ไม่ได้หมายถึง fundal height &gt; GA</b></p>')

k=R+'19'
Q(k,
interp='ถาม<b>วิธียุติการตั้งครรภ์ 5 วิธี</b> อย่างละ 1 คะแนน ตอบได้ทั้งใช้ยาและหัตถการ ไม่ได้ถามข้อบ่งชี้หรือกฎหมาย แต่ถ้าแบ่งกลุ่มและระบุอายุครรภ์จะอ่านง่ายและครบกว่า',
trap='มักเขียน <b>MVA กับ EVA</b> หรือชื่อยาเดียวกันคนละทางเป็น 2 วิธี ซึ่งอาจถูกนับเป็นอย่างเดียว และเขียน<b>ยาคุมฉุกเฉิน</b> ซึ่งป้องกันการตั้งครรภ์ ไม่ใช่ยุติการตั้งครรภ์ ให้เลือกวิธีที่กลไกต่างกันชัด',
summary=[
'<b>หัตถการไตรมาสแรก</b>: vacuum aspiration (MVA/EVA) เป็นวิธีหลัก ปลอดภัยกว่า sharp curettage',
'<b>ใช้ยาไตรมาสแรก</b>: mifepristone 200 mg แล้ว misoprostol 800 µg ใน 24–48 ชม. สำเร็จ 95–99%',
'<b>Misoprostol อย่างเดียว</b> 800 µg ซ้ำได้ สำเร็จ 78–88% ใช้เมื่อไม่มี mifepristone',
'<b>ไตรมาสสอง</b>: mifepristone แล้ว misoprostol 400 µg ทุก 3 ชม. หรือ dilation &amp; evacuation',
'<b>Methotrexate</b> ฆ่า trophoblast ปัจจุบันใช้หลักใน ectopic pregnancy ที่ยังไม่แตก',
'<b>Hysterotomy หรือ hysterectomy</b> สำรองเมื่อวิธีอื่นไม่ได้ผลหรือมีโรคของมดลูกร่วม',
'<b>กฎหมายไทย ม.305</b>: ≤ 12 สัปดาห์ตามความประสงค์ · 12–20 สัปดาห์หลังรับคำปรึกษา'],
opinion='เห็นด้วยกับ 5 วิธีในไฟล์ <b>ความมั่นใจสูง</b>ว่าได้คะแนน แต่ในเวชปฏิบัติ sharp curettage ไม่ใช่วิธีแรก และ methotrexate ถูกแทนด้วย mifepristone + misoprostol ตอนสอบเขียน <b>vacuum aspiration และยาคู่นี้ก่อน</b> ตาม RTCOG OB 66-031',
mnemonic='<b>"3M + ดูด + ขูด"</b> — Mifepristone · Misoprostol · Methotrexate · Vacuum aspiration · Curettage',
variants=[
'GA 8 สัปดาห์ ไม่อยากทำหัตถการ → <b>mifepristone 200 mg แล้ว misoprostol 800 µg</b>',
'GA 10 สัปดาห์ เลือกหัตถการ วิธีใดเหมาะ → <b>vacuum aspiration</b> พร้อม doxycycline ป้องกันติดเชื้อ',
'GA 18 สัปดาห์ ทารกพิการรุนแรง → <b>mifepristone + misoprostol 400 µg ทุก 3 ชม.</b> หรือ D&amp;E',
'Ectopic ยังไม่แตก สัญญาณชีพปกติ hCG ต่ำ ใช้ยาใด → <b>methotrexate</b>'])
S(k+'#1',exp='<p><b>Surgical</b> เอาเนื้อครรภ์ออกโดยตรง</p><ul><li><b>Vacuum aspiration (manual/electric):</b> ใช้แรงดูด ทำได้ถึงราว 12–14 สัปดาห์ เสียเลือดและมดลูกทะลุน้อยกว่าขูด</li><li><b>Dilation &amp; curettage:</b> ถ่างปากมดลูกแล้วขูด ปัจจุบันเลี่ยง sharp curettage เพราะเสี่ยงพังผืด</li><li><b>Dilation &amp; evacuation:</b> ไตรมาสสอง ต้องเตรียมปากมดลูกและผู้ทำชำนาญ</li><li><b>Hysterotomy/hysterectomy:</b> ผ่าตัดใหญ่ ใช้น้อยมาก</li></ul><p><b>Medical</b> ทำให้ครรภ์หลุดแล้วมดลูกบีบออก</p><ul><li><b>Mifepristone (antiprogesterone):</b> decidua เสื่อม ปากมดลูกนุ่ม และมดลูกไวต่อ prostaglandin</li><li><b>Misoprostol (PGE1):</b> ปากมดลูกเปิดและมดลูกหดรัดตัว</li><li><b>Methotrexate (antimetabolite):</b> ยับยั้ง dihydrofolate reductase ทำให้ trophoblast หยุดแบ่งตัว</li><li><b>Oxytocin/Foley/laminaria:</b> ใช้เสริมในไตรมาสสอง</li></ul><p><b>ที่ไฟล์เขียน:</b> dilation and curettage, manual vacuum aspiration, mifepristone, methotrexate, misoprostol (ไฟล์สะกด misoprostal) และ<b>เพิ่ม hysterotomy</b></p>')

k=R+'20'
Q(k,
interp='ให้ประวัติ 4 ครรภ์แล้วให้<b>เขียน Para แบบ 4 ตัวเลข</b> Term–Preterm–Abortion–Living คะแนนอยู่ที่การจัดแต่ละครรภ์ลงถูกช่อง โดยมีแฝดและ ectopic เป็นจุดวัดความเข้าใจ',
trap='แฝดนับ <b>P เป็น 1</b> เพราะนับตามครั้งที่คลอด แต่นับ <b>L เป็น 2</b> ตามจำนวนลูก ส่วน ectopic และ molar pregnancy ไม่ใช่การคลอด <b>รวมในช่อง A</b> ถ้านับแฝดเป็น preterm 2 จะได้ 1-2-2-3 ซึ่งผิด',
summary=[
'คำตอบ <b>G4 P1-1-2-3</b> ตามลำดับ Term–Preterm–Abortion–Living',
'<b>T = 1</b> จากครรภ์ที่สี่ คลอดครบกำหนด (≥ 37 สัปดาห์) ทารก 3,200 g',
'<b>P = 1</b> จากแฝดที่คลอด 32 สัปดาห์ นับ 1 ครั้งแม้มีทารก 2 คน',
'<b>A = 2</b> จากแท้ง 8 สัปดาห์ และ ectopic pregnancy ถ้ามี molar pregnancy ก็นับในช่องนี้เช่นกัน',
'<b>L = 3</b> จากแฝด 2 คนและลูกคนสุดท้าย 1 คน โดยถือว่ายังมีชีวิตทุกคน เด็กที่เสียชีวิตภายหลังจะไม่นับในช่องนี้',
'<b>G นับจำนวนครรภ์</b> ไม่ใช่จำนวนทารก แฝดจึงเป็น 1 gravida และรวมครรภ์ปัจจุบันถ้าท้องอยู่',
'<b>วิธีคลอดและน้ำหนักทารก</b>ไม่เปลี่ยนตัวเลข ผ่าคลอดหรือคลอดเองนับเหมือนกัน แต่ควรจดแยกเพราะมีผลต่อการคลอดครั้งหน้า'],
opinion='เห็นด้วยกับไฟล์ <b>1-1-2-3 ความมั่นใจสูง</b> เงื่อนไขเดียวคือไม่ได้บอกว่าลูกทุกคนยังมีชีวิต จึงถือตามปกติว่ามีชีวิต ตอนสอบเขียน G4 นำหน้า และ<b>กำกับชื่อช่อง</b> T-P-A-L เพื่อให้ผู้ตรวจเห็นวิธีคิด',
mnemonic='<b>"TPAL"</b> — Term · Preterm · Abortion · Living (T, P นับครั้งคลอด · L นับหัว)',
variants=[
'เคยคลอดแฝดครบกำหนดครั้งเดียว มีชีวิตทั้งคู่ ตอนนี้ไม่ได้ท้อง เขียนอย่างไร → <b>G1 P1-0-0-2</b>',
'ท้องอยู่ เคยคลอดครบกำหนด 1 ครั้ง เคยเป็น mole 1 ครั้ง → <b>G3 P1-0-1-1</b>',
'เคยคลอด 34 สัปดาห์ ครั้งเดียว ทารกเสียชีวิตหลังคลอด 2 วัน เขียนอย่างไร → <b>G1 P0-1-0-0</b>',
'กำลังตั้งครรภ์ เคยแท้ง 2 ครั้ง ไม่เคยคลอดเลย เขียนอย่างไร → <b>G3 P0-0-2-0</b>'])
S(k+'#1',exp='<p><b>วิธีคิด:</b> วางทีละครรภ์ลงตาราง โดยถามว่า<b>คลอดหรือไม่ อายุครรภ์เท่าไร และเหลือลูกกี่คน</b></p><table><tr><th>ครรภ์</th><th>เหตุการณ์</th><th>T</th><th>P</th><th>A</th><th>L</th></tr><tr><td>1</td><td>แฝด ผ่าคลอด 32 สัปดาห์</td><td>0</td><td>1</td><td>0</td><td>2</td></tr><tr><td>2</td><td>แท้ง 8 สัปดาห์</td><td>0</td><td>0</td><td>1</td><td>0</td></tr><tr><td>3</td><td>Ectopic pregnancy</td><td>0</td><td>0</td><td>1</td><td>0</td></tr><tr><td>4</td><td>Term 3,200 g</td><td>1</td><td>0</td><td>0</td><td>1</td></tr><tr><td><b>รวม</b></td><td><b>G4</b></td><td><b>1</b></td><td><b>1</b></td><td><b>2</b></td><td><b>3</b></td></tr></table><ul><li><b>แฝด:</b> T และ P นับเหตุการณ์คลอด จึงเป็น 1 ส่วน L นับจำนวนเด็กจึงเป็น 2</li><li><b>Ectopic:</b> จบก่อนทารกเลี้ยงรอดและไม่ใช่การคลอด จึงรวมใน A</li><li><b>ประโยชน์:</b> P 1 บอกความเสี่ยงคลอดก่อนกำหนดซ้ำ และประวัติ ectopic บอกให้ทำ ultrasound ยืนยันตำแหน่งครรภ์เร็วในท้องถัดไป</li></ul><p><b>ที่ไฟล์เขียน:</b> para 1–1–2–3 (term – preterm – abort – alive)</p>')

k=R+'21'
Q(k,
interp='ถาม<b>ปัจจัยเสี่ยงของถุงน้ำคร่ำแตกก่อนเจ็บครรภ์</b> 5 อย่าง อย่างละ 1 คะแนน เลือกจากกลุ่มประวัติเดิม การติดเชื้อ มดลูกยืดเกิน ปากมดลูกผิดปกติ และพฤติกรรมของแม่',
trap='มักเขียน<b>ผลที่ตามมา</b> เช่น cord prolapse หรือ neonatal sepsis แทนปัจจัยเสี่ยง และเขียน <b>oligohydramnios</b> ซึ่งเป็นผลจากน้ำเดิน ที่ถูกคือ <b>polyhydramnios</b> ส่วน chorioamnionitis เป็นได้ทั้งเหตุและผล',
summary=[
'<b>Prior PROM/PPROM</b> เป็นปัจจัยเสี่ยงสำคัญที่สุด ควรเขียนเป็นตัวแรก และถามประวัติทุกครรภ์',
'<b>ติดเชื้อ</b>: chorioamnionitis และการติดเชื้อช่องคลอด/ปากมดลูก (BV, GC, CT)',
'<b>มดลูกยืดเกิน</b>: polyhydramnios และ multiple pregnancy',
'<b>ปากมดลูก</b>: cervical insufficiency, short cervix, เคยทำ conization หรือผ่าตัดปากมดลูก',
'<b>พฤติกรรมและสภาพแม่</b>: smoking, low socioeconomic status, low BMI, antepartum bleeding',
'วินิจฉัยด้วย <b>speculum เห็นน้ำขัง, nitrazine, ferning</b> และเลี่ยง PV ด้วยนิ้วเพราะเสี่ยงติดเชื้อ',
'<b>PPROM &lt; 34 สัปดาห์</b>ไม่มีข้อห้าม → ประคับประคอง ให้ antibiotic และ steroid (RTCOG OB 67-035)'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> ตอนสอบเขียน 5 ตัวที่ไฟล์ไฮไลต์ คือ <b>prior PROM, smoking, chorioamnionitis, polyhydramnios, twin</b> โดย smoking ไฟล์ไฮไลต์แต่ไม่ได้ติ๊ก ยังใช้ได้เพราะเป็นปัจจัยที่ ACOG ยอมรับ',
mnemonic='<b>"PICS²"</b> — Prior PROM · Infection · Cervix ผิดปกติ · Stretch (แฝด/น้ำมาก) · Smoking',
variants=[
'GA 30 สัปดาห์ น้ำใสไหลจากช่องคลอด ตรวจอะไรก่อน → <b>sterile speculum หา pooling</b>',
'GA 31 สัปดาห์ PPROM ไม่มีไข้ ทารกปกติ → <b>antibiotic + steroid + MgSO4 เมื่อใกล้คลอด</b>',
'PPROM ไข้ 38.5°C ทารกหัวใจเร็ว มดลูกกดเจ็บ → <b>ให้คลอดทุกอายุครรภ์</b> พร้อม antibiotic',
'GA 39 สัปดาห์ PROM ยังไม่เจ็บครรภ์ → <b>ชักนำทันที ไม่ควรรอเกิน 12 ชม. (RTCOG OB 65-028)</b>'])
S(k+'#1',exp='<p><b>กลไกร่วม:</b> ถุงน้ำแข็งแรงเพราะ collagen ถ้า<b>เอนไซม์ย่อย collagen เพิ่ม หรือถูกยืดเกิน</b> ถุงน้ำจะบางและแตกก่อนเจ็บครรภ์</p><ul><li><b>Prior PROM/PPROM:</b> ความผิดปกติเดิมของเยื่อหุ้ม ปากมดลูก หรือการติดเชื้อมักคงอยู่ เสี่ยงซ้ำสูง</li><li><b>Chorioamnionitis และ vaginal/cervical infection:</b> แบคทีเรียและเม็ดเลือดขาวหลั่ง protease กับ prostaglandin ทำลายเยื่อหุ้ม</li><li><b>Polyhydramnios, multiple pregnancy:</b> ความดันในมดลูกยืดเยื่อหุ้มจนบาง</li><li><b>Smoking:</b> ลดการสร้าง collagen และเลือดเลี้ยง decidua</li><li><b>Cervical insufficiency/short cervix:</b> ถุงน้ำขาดตัวพยุงและสัมผัสเชื้อในช่องคลอด</li><li><b>Low socioeconomic status, low BMI:</b> โภชนาการและการเข้าถึงบริการไม่ดี</li><li><b>Antepartum bleeding:</b> thrombin จากเลือดใน decidua กระตุ้น protease</li><li><b>Prior conization, amniocentesis:</b> ปากมดลูกอ่อนแอหรือเยื่อหุ้มถูกเจาะ</li></ul><p><b>ที่ไฟล์เขียน:</b> ไฮไลต์ prior PROM &amp; PPROM ✓, smoking, chorioamnionitis ✓, polyhydramnios ✓, twin ✓ · ต่อด้วย vaginal/cervical infection, <b>cervical incompetence</b>, low socioeconomic status</p>')
save('patch_sa_01d')
