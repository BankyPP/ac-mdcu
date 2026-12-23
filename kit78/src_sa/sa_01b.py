from _sv import *
R='short ans รวม||'
k=R+'7.1'
Q(k,
interp='ให้ผลตรวจภายในครบ 5 ช่องแล้วถาม 2 อย่าง คือ <b>Bishop score รวมเท่าไร</b> และ <b>favorable หรือไม่</b> ต้องแสดงคะแนนรายช่องด้วย เพราะถ้ารวมผิดยังได้คะแนนบางส่วน',
trap='พลาดบ่อย 2 ช่อง คือให้ <b>posterior 1 คะแนน</b> ทั้งที่ได้ 0 และเห็น soft แล้วสรุปว่าพร้อม ทั้งที่ช่องอื่นได้น้อย — ให้รวมครบทุกช่องก่อนแปลผล และ<b>ตัวเลข 5 ไม่ถึง favorable</b> ไม่ว่าใช้เกณฑ์ใด',
summary=[
'<b>คิดรายช่อง</b>: dilatation 1 + effacement 1 + station 1 + consistency 2 + position 0 = 5',
'<b>ไม่ favorable</b> เพราะต้อง ≥ 9 ตามไฟล์ และ RTCOG OB 65-028 ให้โอกาสสำเร็จราว 96% ที่ ≥ 9',
'ตาม ACOG PB 107 เดิม <b>≤ 6 = unfavorable</b> คะแนน 5 จึงเข้าเกณฑ์นี้ชัดเจน',
'ตามไฟล์ unfavorable คือ ≤ 4 ดังนั้น 5 อยู่<b>ช่วงกลาง</b> แต่ยังสรุปว่าไม่ favorable',
'ถ้ามีข้อบ่งชี้ต้องชักนำ → <b>cervical ripening ก่อน</b> ด้วย misoprostol, dinoprostone หรือ Foley catheter',
'RTCOG: misoprostol ช่องคลอด <b>25 µg ทุก 6 ชม.</b> · ACOG CPG 9 (2025) ใช้ 25 µg ทุก 3–6 ชม.',
'มีแผลที่มดลูก <b>ห้ามใช้ prostaglandin</b> เลือก Foley catheter แทน'],
opinion='เห็นด้วยกับไฟล์ที่ได้ <b>5 คะแนน</b> ความมั่นใจสูง ส่วนคำแปลผลต่างกันตามจุดตัด ไฟล์ใช้ ≤ 4 เป็น unfavorable แต่ ACOG เดิมใช้ ≤ 6 ตอนสอบเขียนว่า <b>5 คะแนน ไม่ favorable (&lt; 9)</b> ถูกทั้งสองเกณฑ์',
mnemonic='<b>"1-1-1-2-0"</b> — Dilatation · Effacement · Station · Consistency · Position = 5',
variants=[
'ผลเดิมแต่ปากมดลูกชี้มาด้านหน้า ได้กี่คะแนน → <b>7 ยังไม่ถึง 9 จึงยังไม่ favorable</b>',
'ผลเดิมแต่เปิด 3 cm และ station 0 ได้กี่คะแนน → <b>2 + 1 + 2 + 2 + 0 = 7</b>',
'คะแนน 5 เคยผ่าคลอด 1 ครั้ง ต้องชักนำ ใช้อะไร → <b>Foley catheter</b> เลี่ยง misoprostol',
'คะแนน 5 GA 39 สัปดาห์ ไม่มีข้อบ่งชี้ ยังไม่เจ็บครรภ์ → <b>รอเจ็บครรภ์เองได้</b> และคุยทางเลือกชักนำ'])
S(k+'#1',exp='<table><tr><th>ช่อง</th><th>ผลตรวจ</th><th>คะแนน</th><th>เหตุผล</th></tr><tr><td><b>Dilatation</b></td><td>1 cm</td><td>1</td><td>ช่วง 1–2 cm</td></tr><tr><td><b>Effacement</b></td><td>50%</td><td>1</td><td>ช่วง 40–50%</td></tr><tr><td><b>Station</b></td><td>−2</td><td>1</td><td>−3 ได้ 0 · −1, 0 ได้ 2</td></tr><tr><td><b>Consistency</b></td><td>soft</td><td>2</td><td>firm 0 · medium 1</td></tr><tr><td><b>Position</b></td><td>posterior</td><td>0</td><td>mid 1 · anterior 2</td></tr></table><p><b>รวม 5 จากเต็ม 13</b> ปากมดลูกนุ่มแล้ว แต่ยังเปิดน้อย บางครึ่งเดียว ชี้หลัง และส่วนนำสูง แปลว่ายังไม่พร้อมให้เร่งด้วย oxytocin ทันที</p><p><b>แปลผล:</b> ไฟล์ใช้ favorable ≥ 9 และ unfavorable ≤ 4 · ACOG PB 107 (2009) ใช้ unfavorable ≤ 6, favorable &gt; 8 · RTCOG OB 65-028 (2565) ระบุ ≥ 9 สำเร็จ 96% และ ≤ 3 มักล้มเหลว คะแนน 5 จึง<b>ไม่ favorable ทุกแหล่ง</b> ควรทำ cervical ripening เช่น misoprostol หรือ Foley ก่อนชักนำ</p><p><b>ที่ไฟล์เขียน:</b> 1 + 1 + 1 + 2 + 0 = 5 คะแนน และเพราะ &lt; 9 จึงไม่ favorable cervix</p>')

k=R+'7.2'
Q(k,
interp='ให้ผลตรวจภายในแล้วให้<b>คำนวณ Bishop score</b> อย่างเดียว แต่ควรแปลผลต่อท้ายด้วย คะแนนอยู่ที่การให้คะแนนรายช่องถูก โดยเฉพาะ dilatation และ effacement ที่อยู่ตรงขอบช่วง',
trap='ผิดบ่อยที่ <b>dilatation 2 cm ให้ 2 คะแนน</b> ทั้งที่ช่วง 1–2 cm ได้ 1 และ <b>effacement 80% ให้ 2</b> ทั้งที่ ≥ 80% ได้ 3 — ถ้าผิดทั้งคู่ผลรวมจะบังเอิญเป็น 9 เหมือนกัน จึงต้องแสดงรายช่องให้เห็น',
summary=[
'<b>คิดรายช่อง</b>: dilatation 1 + effacement 3 + station 1 + consistency 2 + position 2 = 9',
'<b>9 = favorable</b> ตรงกันทั้งไฟล์, RTCOG OB 65-028 และเกณฑ์ &gt; 8 ของ ACOG PB 107',
'RTCOG: คะแนน ≥ 9 <b>คลอดทางช่องคลอดสำเร็จราว 96%</b>',
'ช่องเต็ม 3 คะแนนมีแค่ <b>dilatation, effacement, station</b> ส่วน consistency และ position เต็ม 2 รวมทั้งหมด 13 คะแนน',
'ถ้ามีข้อบ่งชี้ → ชักนำได้เลยด้วย <b>amniotomy ร่วมกับ oxytocin</b> ไม่ต้องทำ cervical ripening ก่อน',
'ก่อนเจาะถุงน้ำต้องแน่ใจว่า<b>ศีรษะกระชับแล้ว</b> เพราะ station −2 ยังสูง เสี่ยง cord prolapse',
'ห้าม amniotomy ใน <b>placenta previa, vasa previa</b> หรือคลำได้สายสะดือนำ'],
opinion='เห็นด้วยกับไฟล์ <b>9 คะแนน favorable</b> ความมั่นใจสูง เพราะทุกแหล่งให้จุดตัดเดียวกันที่ ≥ 9 หรือ &gt; 8 ตอนสอบเขียนตัวเลขรายช่อง 1/3/1/2/2 ก่อนแล้วจึงรวม และเติมคำว่า favorable แม้ไม่ได้ถาม',
mnemonic='<b>"1-3-1-2-2"</b> — เปิด 2 cm ยังได้ 1 แต่บาง 80% ได้ 3 รวม 9',
variants=[
'ผลเดิมแต่ effacement 70% ได้กี่คะแนน → <b>8 เพราะช่อง effacement เหลือ 2 ยังไม่ถึง 9</b>',
'ผลเดิมแต่เปิด 3 cm ได้กี่คะแนน → <b>10 เพราะช่อง dilatation เพิ่มเป็น 2</b>',
'Bishop 9 GA 41 สัปดาห์ ศีรษะกระชับ ชักนำอย่างไร → <b>เจาะถุงน้ำร่วมกับ oxytocin</b>',
'Bishop 9 แต่ศีรษะลอยไม่กระชับ จะเร่งคลอด ทำอย่างไร → <b>เริ่ม oxytocin ก่อน</b> รอศีรษะลงแล้วจึงเจาะถุงน้ำ'])
S(k+'#1',exp='<table><tr><th>ช่อง</th><th>ผลตรวจ</th><th>คะแนน</th><th>จุดที่คิดผิด</th></tr><tr><td><b>Dilatation</b></td><td>2 cm</td><td>1</td><td>ต้อง 3–4 cm จึงได้ 2</td></tr><tr><td><b>Effacement</b></td><td>80%</td><td>3</td><td>≥ 80% ได้เต็ม 3 · 60–70% ได้ 2</td></tr><tr><td><b>Station</b></td><td>−2</td><td>1</td><td>ยังสูงกว่า ischial spine</td></tr><tr><td><b>Consistency</b></td><td>soft</td><td>2</td><td>เต็ม 2</td></tr><tr><td><b>Position</b></td><td>anterior</td><td>2</td><td>mid 1 · posterior 0</td></tr></table><p><b>รวม 9 จากเต็ม 13 = favorable cervix</b> แม้เปิดแค่ 2 cm และ station ยังสูง แต่ปากมดลูก<b>บางมาก นุ่ม และชี้มาด้านหน้า</b> แปลว่า collagen ถูกย่อยจนสุกแล้ว มดลูกหดรัดตัวเมื่อไรก็เปิดต่อได้ง่าย การชักนำจึงมีโอกาสสำเร็จสูง (RTCOG OB 65-028 ให้ราว 96% ที่ ≥ 9)</p><p><b>นำไปใช้:</b> ไม่ต้องใช้ misoprostol หรือ Foley เพื่อเตรียมปากมดลูก เริ่ม oxytocin และเจาะถุงน้ำเมื่อศีรษะกระชับ</p><p><b>ที่ไฟล์เขียน:</b> 1 + 3 + 1 + 2 + 2 = 9 คะแนน จัดเป็น favorable cervix โอกาสคลอดสำเร็จสูง</p>')

k=R+'8'
Q(k,
interp='ถาม<b>จำนวนกลุ่มและชื่อ</b>ของความดันโลหิตสูงในครรภ์ ต้องตอบทั้งตัวเลขและรายชื่อ ปัจจุบันใช้ 4 กลุ่ม แต่ข้อสอบเก่าใช้ 3 กลุ่ม จึงควรระบุว่าใช้ระบบใด',
trap='มักแยก <b>eclampsia เป็นกลุ่มที่ 5</b> หรือลืม <b>superimposed preeclampsia</b> — eclampsia คือการชักใน preeclampsia จึงนับกลุ่มเดียวกัน ส่วน HELLP เป็นรูปแบบรุนแรงของ preeclampsia ไม่ใช่กลุ่มแยก',
summary=[
'<b>Chronic hypertension</b>: BP ≥ 140/90 ก่อนตั้งครรภ์ ก่อน 20 สัปดาห์ หรือยังสูงเกิน 12 สัปดาห์หลังคลอด',
'<b>Gestational hypertension</b>: สูงครั้งแรกหลัง 20 สัปดาห์ ไม่มี proteinuria และไม่มี severe features',
'<b>Preeclampsia–eclampsia</b>: ความดันสูงหลัง 20 สัปดาห์ ร่วมกับ proteinuria หรืออวัยวะผิดปกติ',
'<b>Superimposed preeclampsia</b>: เป็น chronic HT อยู่แล้วเกิด preeclampsia ซ้อน',
'วัดซ้ำ <b>ห่าง 4 ชม.</b> ยกเว้น ≥ 160/110 ให้วัดซ้ำในไม่กี่นาทีแล้วรีบรักษา',
'<b>Proteinuria</b>: ≥ 300 mg/24 ชม. หรือ UPCR ≥ 0.3 หรือ dipstick ≥ 2+ เมื่อไม่มีวิธีอื่น',
'ระบบเก่า 3 กลุ่ม = <b>chronic HT / PIH / PAH</b> โรคชุดเดียวกันแต่จัดกลุ่มต่างกัน'],
opinion='<b>ต่างจากไฟล์</b>ที่ตอบ 3 กลุ่มตามศัพท์เก่า ACOG PB 222 (2020) และ Williams 26e ใช้ 4 กลุ่ม ความมั่นใจสูง ตอนสอบตอบ <b>4 กลุ่ม</b> แล้ววงเล็บชื่อเก่า PIH/PAH เผื่อผู้ตรวจใช้ระบบเดิม · RTCOG มีฉบับใหม่ OB 69-046 ที่ยังไม่ได้อ่าน',
mnemonic='<b>"C-G-P-S"</b> — Chronic · Gestational · Preeclampsia–eclampsia · Superimposed',
variants=[
'GA 14 สัปดาห์ BP 150/96 ไม่มี proteinuria → <b>chronic hypertension</b>',
'GA 35 สัปดาห์ BP 146/92 UPCR 0.1 platelet และ LFT ปกติ → <b>gestational hypertension</b>',
'GA 33 สัปดาห์ BP 150/95 ไม่มี proteinuria แต่ platelet 85,000 → <b>preeclampsia with severe features</b>',
'Chronic HT คุมได้ดี GA 30 สัปดาห์ BP พุ่ง proteinuria ใหม่ → <b>superimposed preeclampsia</b>'])
S(k+'#1',exp='<p><b>แกนที่ใช้แยก:</b> ถาม 2 อย่าง คือ<b>สูงก่อนหรือหลัง 20 สัปดาห์</b> และ<b>มี proteinuria หรืออวัยวะผิดปกติหรือไม่</b></p><table><tr><th>กลุ่ม</th><th>เริ่มเมื่อใด</th><th>Proteinuria/อวัยวะ</th></tr><tr><td><b>Chronic HT</b></td><td>ก่อนท้องหรือ &lt; 20 สัปดาห์ หรือคงอยู่ &gt; 12 สัปดาห์หลังคลอด</td><td>ไม่มีของใหม่</td></tr><tr><td><b>Gestational HT</b></td><td>หลัง 20 สัปดาห์</td><td>ไม่มี</td></tr><tr><td><b>Preeclampsia–eclampsia</b></td><td>หลัง 20 สัปดาห์</td><td>มีอย่างใดอย่างหนึ่ง · ชัก = eclampsia</td></tr><tr><td><b>Superimposed</b></td><td>มี chronic HT อยู่ก่อน</td><td>เกิดใหม่หรือแย่ลง</td></tr></table><p><b>ทำไมใช้ 20 สัปดาห์:</b> preeclampsia เกิดจากรกฝังตัวตื้น แล้วปล่อยสารที่ทำลาย endothelium จึงแสดงอาการในครึ่งหลัง ความดันสูงก่อนหน้านั้นมักเป็นโรคเดิม (ยกเว้น molar pregnancy) · ไม่มี proteinuria ก็วินิจฉัยได้ ถ้า platelet &lt; 100,000, Cr &gt; 1.1, LFT 2 เท่า, pulmonary edema หรืออาการทางสมอง/ตา</p><p><b>ที่ไฟล์เขียน:</b> 3 กลุ่ม คือ chronic HT · PIH (gestational HT, preeclampsia, eclampsia) · PAH (superimposed preeclampsia/eclampsia) เป็นศัพท์เก่า เนื้อหาโรคเท่ากับ 4 กลุ่มของ ACOG</p>')

k=R+'9'
Q(k,
interp='ถาม<b>อาการและอาการแสดง</b>ของน้ำคร่ำมาก 5 อย่าง อย่างละ 1 คะแนน บางปีถามเฉพาะ signs จึงควรเขียนแยก 2 หัวข้อ และให้น้ำหนักสิ่งที่ตรวจพบทางหน้าท้องก่อน',
trap='มักเขียน<b>สาเหตุ (GDM, GI obstruction) หรือภาวะแทรกซ้อน (PPH, cord prolapse)</b> แทน signs และใส่ symptoms ในปีที่ถามเฉพาะ signs — สิ่งที่ปลอดภัยคือสิ่งที่<b>ดู คลำ ฟัง วัด</b>ได้ เช่น size &gt; date และ fluid thrill',
summary=[
'<b>Symptoms</b>: แน่นตึงท้อง หายใจลำบากโดยเฉพาะนอนราบ และมดลูกหดรัดตัวก่อนกำหนด',
'<b>Signs จากการวัดและคลำ</b>: size &gt; date, หน้าท้องตึง, fluid thrill, คลำส่วนทารกยาก',
'<b>Signs จากการฟัง</b>: เสียงหัวใจทารกเบาหรือไกล เพราะน้ำคั่นระหว่างทารกกับผนังหน้าท้อง',
'<b>Edema</b> ที่ขา vulva หรือหน้าท้อง จากมดลูกกดหลอดเลือดดำใหญ่ ให้วัด BP แยก preeclampsia ด้วย',
'ยืนยันด้วย ultrasound ตาม RTCOG OB 66-030: <b>AFI ≥ 24 cm หรือ DVP ≥ 8 cm</b>',
'หาสาเหตุ: <b>เบาหวาน, ทารกกลืนไม่ได้, แฝด TTTS, fetal anemia/hydrops</b> หลายรายไม่พบสาเหตุ (idiopathic)',
'ระวัง <b>preterm labor, PROM, cord prolapse, abruption และ PPH จาก atony</b>'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> คำว่า “distal fetal heart sound” ในไฟล์น่าจะหมายถึง <b>distant (muffled)</b> ตอนสอบใช้คำนี้แทน และถ้าปีนั้นถามเฉพาะ signs ให้ตอบ 5 signs ตามไฟล์โดยไม่ปน symptoms',
mnemonic='<b>"โต-ตึง-ไกล-ยาก-บวม"</b> — size &gt; date · fluid thrill · distant FHS · คลำทารกยาก · edema',
variants=[
'ท้องโตเร็วใน 1–2 สัปดาห์ที่ GA 20 สัปดาห์ แฝด monochorionic → <b>TTTS</b> ตรวจ ultrasound ด่วน',
'น้ำคร่ำมาก ไม่เห็น stomach ของทารก คิดถึงอะไร → <b>esophageal atresia</b>',
'น้ำคร่ำมาก ถุงน้ำแตกพรวด FHR ช้าลงทันที → <b>PV หา cord prolapse</b> และคิดถึง abruption',
'GA 28 สัปดาห์ น้ำคร่ำมาก ไม่พบทารกผิดปกติ ตรวจอะไรในแม่ → <b>คัดกรองเบาหวาน</b>'])
S(k+'#1',exp='<p><b>ทุกอาการมาจากมดลูกที่ถูกยืดด้วยน้ำ:</b> น้ำคร่ำมากเมื่อทารกปัสสาวะมากหรือกลืนได้น้อย</p><p><b>Symptoms</b></p><ul><li><b>Abdominal discomfort:</b> ผนังมดลูกและหน้าท้องถูกยืดเร็ว</li><li><b>Dyspnea:</b> ยอดมดลูกดันกะบังลม ปอดขยายได้น้อย</li><li><b>Abnormal/preterm contraction:</b> กล้ามเนื้อมดลูกยืดเกินจึงหดรัดตัว</li></ul><p><b>Signs</b></p><ul><li><b>Size &gt; date:</b> ปริมาตรในมดลูกมากกว่าอายุครรภ์</li><li><b>Fluid thrill:</b> เคาะด้านหนึ่งแล้วคลื่นน้ำส่งถึงอีกด้าน</li><li><b>Distant fetal heart sounds:</b> น้ำกั้นเสียงให้เบาลง</li><li><b>คลำส่วนทารกยาก:</b> ท้องตึงและทารกลอยในน้ำ</li><li><b>Edema:</b> มดลูกกด inferior vena cava และหลอดเลือดดำในอุ้งเชิงกราน</li></ul><p><b>สาเหตุที่ต้องหา:</b> diabetes, GI obstruction, neural tube defect, TTTS, fetal anemia/hydrops · <b>ภาวะแทรกซ้อน:</b> preterm labor, PROM, malpresentation, cord prolapse, abruption, PPH</p><p><b>ที่ไฟล์เขียน:</b> symptoms 3 อย่าง (abdominal discomfort, shortness of breath, abnormal uterine contraction) · signs 5 อย่าง (size &gt; date, edema, fluid thrill, distal fetal heart sound, difficulty in defining fetal parts)</p>')

k=R+'10'
Q(k,
interp='ถาม<b>ปัจจัยเสี่ยงของรกลอกตัวก่อนกำหนด</b> 5 อย่าง อย่างละ 1 คะแนน เลือกจากกลุ่มหลอดเลือด กลุ่มมดลูกยืดแล้วยุบเร็ว และการบาดเจ็บ ไม่ได้ถามอาการหรือภาวะแทรกซ้อน',
trap='สลับกับ <b>placenta previa</b> บ่อย เช่นเขียน prior C/S เป็นตัวแรก ให้จำว่า abruption เด่นที่ <b>ความดันสูง บาดเจ็บ บุหรี่ โคเคน</b> ส่วน previa เด่นที่แผลในโพรงมดลูก และอย่าเขียน DIC หรือ fetal death ซึ่งเป็นผลตามมา',
summary=[
'<b>Prior abruption</b> เสี่ยงสูงที่สุด ตารางในไฟล์ให้ RR 10–188',
'<b>Preeclampsia (RR 2.1–4.0) และ chronic HT (1.8–3.0)</b> เป็นปัจจัยที่พบคู่กันบ่อย จึงต้องวัด BP ทุกราย',
'<b>มดลูกยืดเกินแล้วยุบเร็ว</b>: multifetal gestation และ hydramnios (RR 2–8)',
'<b>PROM (2.4–4.9) และ chorioamnionitis (3.0)</b> ทำให้ decidua อักเสบ หลอดเลือดเปราะและเลือดออก',
'<b>Smoking (1.4–1.9) และ cocaine</b> ทำให้หลอดเลือดหดและ decidua ขาดเลือด',
'<b>Abdominal trauma</b> แม้ไม่มีแผลภายนอก ต้อง monitor ทารกและการหดรัดตัวของมดลูกต่อเนื่องช่วงแรก',
'อาการคลาสสิก: <b>เลือดออก + ปวดท้อง + มดลูกเกร็งแข็ง</b> วินิจฉัยทางคลินิก ultrasound ปกติก็ตัดไม่ได้'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> ตอนสอบเลือก prior abruption, preeclampsia/HT, PROM, multiple pregnancy, smoking/cocaine ส่วน <b>low birthweight ในไฟล์</b>เป็นสิ่งที่พบร่วมมากกว่าสาเหตุ ไม่ควรใช้เป็นตัวหลัก และ trauma ใช้แทนได้',
mnemonic='<b>"HT PACTS"</b> — Hypertension · Trauma · Prior abruption · Age/parity · Cocaine · Twin/hydramnios · Smoking',
variants=[
'GA 34 สัปดาห์ BP 170/110 ปวดท้องมาก มดลูกแข็ง เลือดออก → <b>abruption จาก severe preeclampsia</b>',
'แฝดคนแรกคลอดแล้วเลือดออกมาก คนที่สอง FHR ตก → <b>abruption จากมดลูกยุบตัวเร็ว</b>',
'GA 30 สัปดาห์ รถชน ไม่มีเลือดออก ทำอะไร → <b>monitor FHR และ contraction</b>',
'เคยมี abruption ท้องใหม่แนะนำอะไร → <b>เลิกบุหรี่ คุมความดัน</b> และเฝ้าระวังใกล้ชิด'])
S(k+'#1',exp='<p><b>กลไกร่วม:</b> หลอดเลือดใน decidua basalis ฉีก เลือดเซาะแยกรกจากผนังมดลูก ปัจจัยเสี่ยงจึงเป็นสิ่งที่<b>ทำให้หลอดเลือดเปราะ หรือเกิดแรงเฉือนที่รก</b></p><ul><li><b>Prior abruption:</b> ปัญหาหลอดเลือดที่ผนังมดลูกมักยังอยู่ (RR 10–188)</li><li><b>Preeclampsia/chronic HT:</b> spiral artery เสื่อมและแตกง่าย</li><li><b>PROM และ chorioamnionitis:</b> การอักเสบทำลาย decidua และน้ำที่ลดเร็วทำให้มดลูกหด</li><li><b>Multiple pregnancy, polyhydramnios:</b> มดลูกยุบเร็วหลังแฝดคนแรกคลอดหรือถุงน้ำแตก พื้นที่เกาะเล็กลงแต่รกไม่หดตาม</li><li><b>Advanced age/multiparity:</b> RR 1.3–2.3 หลอดเลือดมดลูกเสื่อมสะสม</li><li><b>Smoking, cocaine:</b> หลอดเลือดหดเกร็ง decidua ขาดเลือดและตาย</li><li><b>Abdominal trauma:</b> มดลูกยืดหยุ่นแต่รกไม่ยืด จึงเกิดแรงเฉือน ไม่อยู่ในรายการของไฟล์แต่สำคัญทางคลินิก</li></ul><p><b>ที่ไฟล์เขียน:</b> prior abruption, preeclampsia, chronic HT, PROM, multiple pregnancy, advanced maternal age, multiparity, smoking, low birthweight, polyhydramnios พร้อมตาราง RR ที่มี chorioamnionitis, single umbilical artery 3.4, cocaine และ leiomyoma เพิ่ม</p>')

k=R+'11'
Q(k,
interp='ถาม<b>ปัจจัยเสี่ยงของรกเกาะต่ำ</b> 5 อย่าง อย่างละ 1 คะแนน แนวคำตอบคือสิ่งที่ทำให้เยื่อบุส่วนบนของมดลูกเสียหาย หรือรกต้องการพื้นที่เกาะมากขึ้น',
trap='มักหยิบปัจจัยของ <b>abruption</b> มาตอบ เช่น hypertension, trauma, PROM ซึ่งไม่ทำให้รกเกาะต่ำ ปัจจัยที่<b>ใช้ได้ทั้งสองโรค</b>คืออายุมาก multiparity สูบบุหรี่ และครรภ์แฝด ส่วน prior C/S คือตัวแยกของ previa',
summary=[
'<b>Prior cesarean หรือผ่าตัดมดลูก</b> (myomectomy, ขูดมดลูก) สำคัญที่สุด และเสี่ยงเพิ่มตามจำนวนครั้ง',
'<b>Advanced maternal age และ multiparity</b> เยื่อบุและหลอดเลือดมดลูกเสื่อมสะสม',
'<b>Smoking</b> ทำให้รกขยายพื้นที่ชดเชยออกซิเจนที่ลดลง',
'<b>Large placenta หรือครรภ์แฝด</b> พื้นที่รกกว้างจนลงมาถึงปากมดลูกได้แม้ฝังตัวตำแหน่งปกติ',
'<b>ART/IVF, uterine leiomyoma, prior previa</b> และ elevated MSAFP ใช้เป็นตัวสำรองได้',
'Previa + เคยผ่าคลอด 1/2/3 ครั้ง เสี่ยง <b>placenta accreta spectrum</b> ราว 3/11/40% (RTCOG OB 67-037)',
'อาการ: <b>เลือดแดงสด ไม่ปวด</b> ครึ่งหลังของครรภ์ ห้าม PV จนกว่าจะรู้ตำแหน่งรกจาก ultrasound'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> ตอนสอบเขียน <b>prior C/S, อายุมาก, multiparity, smoking, ครรภ์แฝดหรือรกใหญ่</b> ก่อน ส่วน elevated MSAFP เป็นสิ่งที่พบร่วมจากรกผิดปกติ ไม่ใช่สาเหตุ จึงใช้เป็นตัวสุดท้าย',
mnemonic='<b>"SCAMP"</b> — Smoking · C/S หรือผ่าตัดมดลูก · Age มาก · Multiparity/Multiple pregnancy · Placenta ใหญ่',
variants=[
'G4 เคยผ่าคลอด 3 ครั้ง previa รกเกาะด้านหน้าทับแผล กังวลอะไรที่สุด → <b>placenta accreta spectrum</b>',
'GA 20 สัปดาห์ รกห่าง internal os 1 cm ไม่มีอาการ → <b>ตรวจ TVS ซ้ำไตรมาส 3</b> ส่วนใหญ่เลื่อนขึ้น',
'GA 32 สัปดาห์ เลือดแดงสดไม่ปวด ทำอะไรก่อน → <b>ultrasound หาตำแหน่งรก ห้าม PV</b>',
'GA 36 สัปดาห์ รกคลุม os ทั้งหมด วางแผนอย่างไร → <b>นัดผ่าคลอด</b> และเตรียมเลือด'])
S(k+'#1',exp='<p><b>กลไก:</b> ตัวอ่อนปกติฝังที่ส่วนบนของมดลูกซึ่งเลือดเลี้ยงดี ถ้า<b>เยื่อบุส่วนบนเสียหาย หรือรกต้องแผ่กว้าง</b> รกจะเกาะหรือขยายลงมาใกล้ internal os</p><ul><li><b>Prior cesarean/myomectomy/D&amp;C:</b> แผลเป็นทำให้ decidua ไม่สมบูรณ์ และส่วนล่างที่มีแผลรั้งไม่ให้รกเลื่อนขึ้น</li><li><b>Advanced maternal age:</b> หลอดเลือดมดลูกแข็งตัว เลือดเลี้ยงลด รกจึงขยาย</li><li><b>Multiparity:</b> เยื่อบุตรงที่รกเคยเกาะเปลี่ยนแปลงสะสมทุกครรภ์</li><li><b>Smoking:</b> carbon monoxide ทำให้ออกซิเจนลด รกโตชดเชย</li><li><b>Large placenta/multiple pregnancy:</b> พื้นที่รกมากกว่าปกติ</li><li><b>Leiomyoma, ART:</b> โพรงมดลูกผิดรูป หรือวางตัวอ่อนค่อนมาทางส่วนล่าง</li><li><b>Prior previa:</b> ปัจจัยเดิมยังอยู่จึงเกิดซ้ำได้</li><li><b>Elevated MSAFP:</b> บอกว่ารอยต่อรก-มดลูกผิดปกติ เป็น marker</li></ul><p><b>ที่ไฟล์เขียน:</b> prior cesarean delivery/myomectomy, advanced maternal age, multiparity, smoking, large placenta, uterine leiomyomas, elevated MSAFP, ART รวม <b>8 อย่าง</b> (หน้าไฟล์ตัดตรงนี้)</p>')
save('patch_sa_01b')
