from _sv import *
B='short ans รวม||'
k=B+'51'
Q(k,
interp='ถาม<b>ชื่อท่าอุ้มให้นมบุตร</b> ท่าละ 1 คะแนน เขียนครบ 4 ท่าจึงเต็ม — ถามเฉพาะท่า ไม่ได้ถามวิธีดูว่าลูกงับถูก แต่เติมหลักการ latch สั้น ๆ ได้',
trap='คนมักสับสน <b>cradle กับ cross-cradle</b> — ดูว่าแขนข้างไหนประคองลูก ถ้าให้นมเต้าขวาแล้วใช้แขนขวาคือ cradle ถ้าใช้<b>แขนซ้ายคือ cross-cradle</b> อีกจุดคือลืมท่านอนตะแคง ซึ่งเหมาะกับแม่หลังผ่าคลอด',
summary=[
'<b>Cradle hold</b>: ลูกนอนขวางตัก ศีรษะอยู่ในข้อพับแขนข้างเดียวกับเต้าที่ดูด',
'<b>Cross-cradle hold</b>: ใช้แขนฝั่งตรงข้ามเต้าประคองต้นคอ คุมศีรษะได้ดี เหมาะกับทารกแรกเกิดหรือตัวเล็ก',
'<b>Football (clutch) hold</b>: หนีบลูกไว้ข้างลำตัว ไม่กดแผลผ่าคลอด เหมาะกับลูกแฝดและเต้านมใหญ่',
'<b>Side-lying</b>: นอนตะแคงหันเข้าหากัน แม่ได้พัก เหมาะกับกลางคืนและหลังผ่าคลอด',
'เพิ่มได้: <b>laid-back</b> แม่เอนหลัง ลูกคว่ำบนอก ให้ลูกหาเต้าเองตามสัญชาตญาณ',
'ทุกท่าต้อง<b>หู ไหล่ สะโพกของลูกอยู่แนวเดียวกัน</b> ท้องลูกชิดท้องแม่ และรองรับทั้งตัว',
'งับถูก = <b>อ้าปากกว้าง คางชิดเต้า งับลึกถึงลานนม</b> และแม่ไม่เจ็บหัวนมหลังผ่านช่วงดูดแรก ๆ'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> — 4 ท่านี้เป็นชุดมาตรฐานที่สอนกัน ท่า lying down ในไฟล์คือ side-lying ตอนสอบเขียนชื่ออังกฤษพร้อมคำอธิบายไทยสั้น ๆ และ<b>จับคู่ท่ากับสถานการณ์</b> เช่น football กับหลังผ่าคลอด จะดูเข้าใจจริง',
mnemonic='<b>“ขวาง – ไขว้ – หนีบ – นอน”</b> = cradle · cross-cradle · football · side-lying',
variants=[
'หลังผ่าคลอดวันแรก เจ็บแผลเมื่อลูกนอนพาดท้อง แนะนำท่าใด → <b>football hold หรือ side-lying</b>',
'แม่ลูกแฝดอยากให้นมพร้อมกัน 2 คน ใช้ท่าใดสะดวก → <b>football hold สองข้าง</b>',
'ทารกตัวเล็ก งับหลุดบ่อย ต้องคุมศีรษะ ใช้ท่าใด → <b>cross-cradle hold</b>',
'หัวนมแตกและเจ็บทุกครั้งที่ให้นม สาเหตุที่พบบ่อยคืออะไร → <b>งับตื้น ต้องแก้ท่าและ latch</b>'])
S(k+'#1',exp='<p><b>ทำไมต้องรู้หลายท่า:</b> ท่าที่เหมาะทำให้ลูกงับลึก น้ำนมระบายดี ลดหัวนมแตก เต้านมคัด และ mastitis แม่จึงให้นมได้นานขึ้น</p><table><tr><th>ท่า</th><th>วิธีอุ้ม</th><th>เหมาะกับ</th></tr><tr><td>Cradle</td><td>ขวางตัก ศีรษะในข้อพับแขนข้างเดียวกับเต้า</td><td>ลูกที่งับเก่งแล้ว ครบกำหนด</td></tr><tr><td>Cross-cradle</td><td>ขวางตัก แขนตรงข้ามประคองต้นคอ มืออีกข้างพยุงเต้า</td><td>แรกเกิด ตัวเล็ก เพิ่งฝึกงับ</td></tr><tr><td>Football (clutch)</td><td>ลูกอยู่ใต้รักแร้ ขาชี้ไปหลังแม่</td><td>หลังผ่าคลอด เต้าใหญ่ ลูกแฝด</td></tr><tr><td>Side-lying</td><td>นอนตะแคงหันหน้าเข้าหากัน</td><td>หลังผ่าคลอด ให้นมกลางคืน แม่อ่อนเพลีย</td></tr></table><p><b>หลักร่วมทุกท่า:</b> ลำตัวลูกแนบแม่ หู ไหล่ สะโพกตรงแนว เอาลูกเข้าหาเต้า<b>ไม่ใช่โน้มเต้าเข้าหาลูก</b> · งับดีจะเห็นลานนมด้านบนมากกว่าด้านล่าง ริมฝีปากล่างบานออก และได้ยินเสียงกลืน</p><p><b>ความปลอดภัย:</b> ท่านอนตะแคงเสี่ยงเมื่อแม่ง่วงมากหรือได้ยากดประสาท ให้มีคนช่วยดู และวางลูกกลับที่นอนของตัวเองหลังดูดเสร็จ</p><p><b>ที่ไฟล์เขียน:</b> cradle hold · cross-cradle hold · football hold · lying down</p>')

k=B+'52'
Q(k,
interp='ถาม<b>นิยามของ NIPT</b> คะแนนอยู่ที่ 3 คำสำคัญ คือเจาะเลือดแม่ ตรวจ cell-free fetal DNA และใช้<b>คัดกรอง aneuploidy</b> — ขาดคำว่าคัดกรองจะเสียคะแนนทันที',
trap='คนมักเขียนว่า NIPT ใช้<b>วินิจฉัย</b> Down syndrome ซึ่งผิด เป็นแค่ screening และเข้าใจว่า DNA มาจากตัวทารก ทั้งที่มาจาก<b>รก</b> — จึงเกิดผลบวกลวงจาก confined placental mosaicism ได้',
summary=[
'NIPT = <b>เจาะเลือดแม่</b>ตรวจชิ้นส่วน cell-free fetal DNA ในพลาสมา จึงไม่เสี่ยงแท้งจากหัตถการ',
'DNA นี้มาจาก <b>trophoblast ของรก</b> ไม่ได้มาจากเซลล์ทารกโดยตรง ผลจึงอาจไม่ตรงกับตัวทารก',
'ใช้คัดกรอง <b>trisomy 21, 18, 13</b> และบางชุดตรวจรวม sex chromosome aneuploidy',
'ตรวจได้ตั้งแต่ราว <b>GA 10 สัปดาห์</b> (RTCOG OB 66-029 ระบุหลัง 10 สัปดาห์)',
'Sensitivity ต่อ T21 <b>&gt; 99%</b> แต่ ค่า PPV ขึ้นกับอายุแม่และความชุกของโรค',
'ผลเสี่ยงสูง → <b>ยืนยันด้วย CVS หรือ amniocentesis</b> ห้ามตัดสินใจยุติครรภ์จาก NIPT อย่างเดียว',
'<b>Fetal fraction ต่ำ</b> จากแม่อ้วนหรือตรวจเร็วเกินไป → no-call ให้คำปรึกษาและพิจารณาตรวจยืนยัน'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> — ACOG PB 226 (2020) ถือเป็น screening ไม่ใช่ diagnostic และทราบว่ามีประกาศใหม่ของ ACOG ม.ค. 2026 ที่ยังไม่ได้อ่านต้นฉบับ ตอนสอบเขียนคำว่า <b>screening</b> ให้เด่น แล้วเติมว่าผลบวกต้องยืนยัน',
mnemonic='<b>“เลือดแม่ – DNA รก – แค่คัดกรอง”</b> ครบ 3 คำ = 3 คะแนน',
variants=[
'NIPT เสี่ยงสูง T21 GA 12 สัปดาห์ ทำอะไรต่อ → <b>ให้คำปรึกษาและเสนอ CVS หรือรอทำ amniocentesis</b>',
'NIPT บวก T18 แต่ amniocentesis ปกติ อธิบายอย่างไร → <b>confined placental mosaicism</b>',
'แม่ BMI 42 ได้ผล no-call เกิดจากอะไร → <b>fetal fraction ต่ำ</b>',
'NIPT เสี่ยงต่ำ แต่ NT 4.5 mm ทำอะไร → <b>เสนอตรวจยืนยันและดูหัวใจทารก ไม่หยุดที่ NIPT</b>'])
S(k+'#1',exp='<p><b>Non-invasive:</b> ใช้เลือดแม่ ไม่ต้องแทงเข็มเข้าถุงน้ำคร่ำหรือรก จึงไม่มีความเสี่ยงแท้งจากหัตถการ</p><p><b>Cell-free fetal DNA:</b> trophoblast ที่ตายตามปกติปล่อยชิ้น DNA สั้น ๆ เข้ากระแสเลือดแม่ และหายไปเร็วหลังคลอด จึงไม่ปนจากครรภ์ก่อน สัดส่วนนี้เรียก <b>fetal fraction</b> โดยทั่วไปต้องได้ราว 4% ขึ้นไป เพิ่มตามอายุครรภ์ และลดลงเมื่อแม่น้ำหนักมาก</p><p><b>หลักการอ่านผล:</b> sequencing แล้วนับชิ้น DNA ของแต่ละโครโมโซม ถ้าทารกมี trisomy 21 สัดส่วนชิ้นจากโครโมโซม 21 จะ<b>เกินที่คาดไว้เล็กน้อย</b></p><p><b>ทำไมเป็นแค่ screening:</b></p><ul><li><b>บวกลวง:</b> confined placental mosaicism, vanishing twin, mosaicism ของแม่ หรือมะเร็งของแม่</li><li><b>ลบลวง:</b> fetal fraction ต่ำ หรือทารก mosaic</li><li><b>ไม่ครอบคลุม:</b> ความพิการทางโครงสร้างและ NTD จึงยังต้องทำอัลตราซาวด์ 18–22 สัปดาห์</li></ul><p><b>ยืนยัน:</b> CVS ราว 10–13 สัปดาห์ หรือ amniocentesis ตั้งแต่ 15 สัปดาห์ ถ้าสงสัยความผิดปกติเฉพาะที่รก amniocentesis ให้ข้อมูลใกล้ตัวทารกกว่า</p><p><b>ที่ไฟล์เขียน:</b> เจาะ maternal blood เพื่อ sequence DNA fragment จาก cell-free fetal DNA มักใช้ screening aneuploidy</p>')

k=B+'53'
Q(k,
interp='ให้<b>นิยาม 4 คำของความพิการแต่กำเนิด</b> คำละ 1 คะแนน จุดให้คะแนนคือบอกได้ว่าเนื้อเยื่อ<b>เดิมปกติหรือผิดตั้งแต่ต้น</b> และสาเหตุมาจากภายในหรือภายนอก',
trap='คู่ที่สลับกันบ่อยคือ <b>deformation กับ disruption</b> เพราะมาจากภายนอกทั้งคู่ — ถามว่าเนื้อเยื่อถูก<b>กดจนผิดรูป</b>แต่ยังอยู่ครบ (deformation) หรือถูก<b>ทำลายจนขาดหาย</b> (disruption) เช่น amniotic band',
summary=[
'<b>Malformation</b>: กระบวนการสร้างอวัยวะผิดจากภายในตั้งแต่แรก เช่น cleft lip, NTD, CHD',
'<b>Deformation</b>: อวัยวะสร้างมาปกติ แต่ถูกแรงกลกดจนผิดรูป เช่น clubfoot จาก oligohydramnios',
'<b>Disruption</b>: เนื้อเยื่อที่เคยปกติถูกทำลายจากปัจจัยภายนอก เช่น amniotic band ทำนิ้วขาด',
'<b>Dysplasia</b>: เซลล์จัดตัวเป็นเนื้อเยื่อผิดปกติ มักพบหลายตำแหน่ง เช่น achondroplasia',
'<b>พยากรณ์</b>: deformation มักดีขึ้นได้เมื่อหมดแรงกด ส่วน dysplasia มักคงอยู่ตลอดชีวิต',
'<b>โอกาสเกิดซ้ำ</b>: malformation และ dysplasia สูงกว่า เพราะมีพันธุกรรมเกี่ยวข้อง ส่วน disruption มักต่ำ',
'<b>Sequence</b> คือความผิดปกติต่อเนื่องจากจุดเริ่มเดียว เช่น Potter sequence จากไม่มีไต'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> — แต่ไฟล์อธิบาย disruption ว่าขัดขวางการเจริญเติบโต ซึ่งอ่านแล้วใกล้ malformation ตอนสอบเติมคำว่า<b>เนื้อเยื่อเดิมปกติ</b> และยกตัวอย่างคำละ 1 โรค จะแยกกันชัด',
mnemonic='<b>“Mal สร้างผิด · De ถูกกด · Dis ถูกทำลาย · Dys เซลล์เรียงผิด”</b>',
variants=[
'ทารกนิ้วขาดเป็นวง มีแถบเนื้อเยื่อรัดแขนอยู่ จัดเป็นชนิดใด → <b>disruption จาก amniotic band</b>',
'น้ำคร่ำน้อยจาก PPROM นาน ทารกเท้าปุก จัดเป็นชนิดใด → <b>deformation</b>',
'ทารกแขนขาสั้น ศีรษะโต ตรวจพบ FGFR3 mutation จัดเป็นชนิดใด → <b>dysplasia (achondroplasia)</b>',
'แม่คุมเบาหวานไม่ดีช่วงแรก ทารกเป็น spina bifida → <b>malformation</b>'])
S(k+'#1',exp='<p><b>วิธีคิด:</b> ถาม 2 คำถาม คือ <b>เดิมสร้างมาปกติไหม</b> และ <b>ผิดที่ระดับอวัยวะหรือระดับเนื้อเยื่อ</b></p><table><tr><th>ชนิด</th><th>กลไก</th><th>ตัวอย่าง</th></tr><tr><td>Malformation</td><td>intrinsic ผิดตั้งแต่ morphogenesis ส่วนใหญ่ช่วง 3–8 สัปดาห์หลังปฏิสนธิ</td><td>cleft lip, NTD, CHD</td></tr><tr><td>Deformation</td><td>แรงกดภายนอกต่ออวัยวะปกติ มักเกิดช่วงท้าย</td><td>clubfoot, Potter facies จาก oligohydramnios, plagiocephaly</td></tr><tr><td>Disruption</td><td>ทำลายเนื้อเยื่อที่เคยปกติ จากการรัด ขาดเลือด หรือติดเชื้อ</td><td>amniotic band, vascular disruption (gastroschisis บางทฤษฎี)</td></tr><tr><td>Dysplasia</td><td>เซลล์จัดเรียงเป็นเนื้อเยื่อผิด (dyshistogenesis)</td><td>achondroplasia, ectodermal dysplasia</td></tr></table><p><b>ทำไมต้องแยก:</b> ใช้ให้คำปรึกษา deformation มักแก้ได้ด้วยการจัดท่าหรือใส่เฝือก และเกิดซ้ำน้อยถ้าสาเหตุหมดไป · malformation และ dysplasia ควร<b>หาสาเหตุทางพันธุกรรม</b>และบอกโอกาสเกิดซ้ำ</p><p><b>ความผิดปกติซ้อนกันได้:</b> ไม่มีไต (malformation) → น้ำคร่ำน้อย → เท้าปุก (deformation) เรียกรวมว่า sequence</p><p><b>ที่ไฟล์เขียน:</b> deformation แรงภายนอกทำให้ผิดรูป · disruption ปัจจัยภายนอกขัดขวาง · malformation ผิดปกติภายในกระบวนการเจริญ · dysplasia ผิดที่เซลล์ซึ่งจะเจริญเป็น tissue</p>')

k=B+'(หน้า 11)'
Q(k,
interp='ถาม<b>กลไกหยุดเลือด 4 อย่าง</b> อย่างละ 1 คะแนน เป็นโน้ตไม่มีเลขข้อ แต่คำตอบมี uterine contraction จึงหมายถึงการหยุดเลือดที่<b>ตำแหน่งรกเกาะหลังคลอด</b> ไม่ใช่ hemostasis ทั่วไป',
trap='คนมักตอบเฉพาะ <b>platelet กับ coagulation</b> เหมือนแผลทั่วไป แล้วลืมกล้ามเนื้อมดลูกซึ่งสำคัญที่สุด — จำว่าเลือดแข็งตัวปกติแต่<b>มดลูกไม่หดรัด</b>ก็ยังตกเลือดมากได้ จึงต้องคลึงมดลูกก่อน',
summary=[
'<b>Uterine contraction</b>: ใยกล้ามเนื้อที่สานกันบีบ spiral arteries เรียกว่า living ligature เป็นกลไกหลัก',
'<b>Vasoconstriction</b>: หลอดเลือดที่ขาดหดตัว ลดเลือดที่ไหลมายังตำแหน่งรกเกาะ',
'<b>Platelet plug</b>: เกล็ดเลือดเกาะ collagen แล้วรวมตัวอุดรูรั่วไว้ชั่วคราว',
'<b>Coagulation cascade</b>: สร้าง fibrin เสริมให้ลิ่มแข็งแรง ในครรภ์ fibrinogen สูงขึ้นรอไว้',
'เทียบกับ 4T: กลไกแรกเสีย = <b>Tone</b> ส่วน platelet หรือ coagulation เสีย = <b>Thrombin</b>',
'<b>Tissue ที่ค้าง</b>ทำให้มดลูกหดไม่เต็มที่ จึงต้องตรวจรกให้ครบทุกครั้ง',
'ป้องกัน: <b>oxytocin 10 U IM หรือ IV ช้า</b> หลังทารกคลอด (RTCOG OB 63-020 ซึ่งมีฉบับใหม่กว่าแล้ว)'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจปานกลางถึงสูง</b> เพราะเป็นโน้ตไม่มีเลขข้อและไม่มีบริบทเขียนไว้ ถ้าคำถามจริงถาม hemostasis ทั่วไป ให้ตอบ vascular spasm, platelet plug, coagulation และ fibrinolysis แทน ตอนสอบเขียน <b>uterine contraction เป็นอันดับแรก</b>',
mnemonic='<b>“บีบ – หด – อุด – แข็ง”</b> = contraction · vasoconstriction · platelet · coagulation',
variants=[
'หลังคลอดมดลูกนิ่ม เลือดออก 1,200 mL กลไกใดเสีย → <b>uterine contraction (atony)</b>',
'มดลูกแข็งดี ไม่มีแผลฉีก เลือดไหลไม่แข็งตัว fibrinogen 90 → <b>coagulopathy เช่น DIC</b>',
'รกเกาะต่ำ รกออกครบแต่ยังเลือดออก เพราะอะไร → <b>lower segment กล้ามเนื้อน้อย หดบีบหลอดเลือดไม่ดี</b>',
'มดลูกหดดี เลือดแดงสดไหลตลอดหลังใช้คีม → <b>แผลฉีกช่องทางคลอด (Trauma)</b>'])
S(k+'#1',exp='<p><b>ทำไมต้องหยุดเลือดให้เร็ว:</b> ครรภ์ครบกำหนดมีเลือดผ่านมดลูกราว 600–800 mL/นาที เมื่อรกลอก ปลาย spiral arteries เปิดอยู่ทันที ร่างกายจึงใช้ 4 กลไกพร้อมกัน</p><ul><li><b>Uterine contraction:</b> ใยกล้ามเนื้อมดลูกสานเป็นตาข่ายรอบหลอดเลือด เมื่อหดรัดจึงบีบเส้นเลือดเหมือนผูกไว้ (<b>living ligature</b>) ได้ผลทันทีโดยไม่ต้องรอลิ่มเลือด</li><li><b>Vasoconstriction:</b> ผนังหลอดเลือดที่บาดเจ็บหดตัว แต่ spiral arteries ที่ปรับสภาพแล้วเหลือกล้ามเนื้อน้อย จึงช่วยได้จำกัด</li><li><b>Platelet clot:</b> เกล็ดเลือดเกาะผ่าน von Willebrand factor แล้วรวมกันเป็น plug</li><li><b>Coagulation cascade:</b> tissue factor จาก decidua กระตุ้นให้เกิด thrombin และ fibrin ตรึง plug ให้อยู่ถาวร</li></ul><p><b>โยงกับการรักษา:</b> atony เป็นสาเหตุ PPH ที่พบบ่อยที่สุด จึงเริ่มจาก<b>คลึงมดลูกและให้ uterotonic</b> ส่วน tranexamic acid 1 g IV ภายใน 3 ชม. ช่วยไม่ให้ fibrin ถูกสลาย และ balloon tamponade กดหลอดเลือดแทนกล้ามเนื้อ</p><p><b>ที่ไฟล์เขียน:</b> uterine contraction · vasoconstriction · platelet clot · coagulation cascade activation</p>')

k=B+'GYN 1'
Q(k,
interp='ถาม<b>ทฤษฎีการเกิด endometriosis 4 ทฤษฎีพร้อมคำอธิบาย</b> ทฤษฎีละ 1 คะแนน เขียนแต่ชื่อได้แค่บางส่วน ไฟล์ติดดาว 5 ดวง — ควรบอกด้วยว่าแต่ละทฤษฎีอธิบายรอยโรคตำแหน่งใด',
trap='คนมักเขียน Sampson แล้วบอกว่า<b>พิสูจน์แล้ว</b> ทั้งที่ยังเป็นสมมติฐาน และสลับ metaplasia กับการแพร่กระจาย — metaplasia คือ<b>เซลล์ที่อยู่ตรงนั้นเปลี่ยนชนิดเอง</b> ส่วน spread คือเซลล์เดินทางมาจากมดลูก',
summary=[
'<b>Sampson (retrograde menstruation)</b>: เลือดประจำเดือนย้อนทางท่อนำไข่ เซลล์ไปฝังที่ peritoneum และรังไข่',
'<b>Hematogenous/lymphatic spread</b>: เซลล์ไปตามเลือดหรือน้ำเหลือง อธิบายรอยโรคไกล เช่น ปอด',
'<b>Coelomic metaplasia</b>: เยื่อบุที่มีต้นกำเนิดเดียวกันเปลี่ยนเป็น endometrium อธิบายรายที่ไม่มีประจำเดือน',
'<b>Immune dysfunction</b>: กำจัดเซลล์ที่อยู่ผิดที่ไม่ได้ จึงฝังตัวและอักเสบเรื้อรัง',
'ทฤษฎีสำรอง: <b>induction, Müllerian remnants, stem cell, direct implantation</b> ที่แผลผ่าคลอดหรือ episiotomy',
'เลือดย้อนพบได้ถึง <b>90% ของผู้หญิง</b> แต่เป็นโรคราว 10% จึงต้องมีปัจจัยอื่นร่วม',
'ปัจจัยเพิ่มเลือดย้อน: <b>ประจำเดือนมาเร็ว รอบสั้น เลือดมาก และทางออกอุดกั้น</b>'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> ว่าเป็น 4 ทฤษฎีที่สไลด์สอน และยังไม่มีทฤษฎีใดอธิบายได้ทุกตำแหน่ง — RTCOG มี GY 63-015 เรื่องนี้แต่ยังไม่ได้อ่าน ตอนสอบเขียน<b>ชื่อ + กลไก + ตำแหน่งที่อธิบายได้</b> ทฤษฎีละ 1 บรรทัด',
mnemonic='<b>“ย้อน – ลอย – แปลง – ภูมิเพี้ยน”</b> = Sampson · spread · metaplasia · immune',
variants=[
'หญิงไอเป็นเลือดทุกครั้งที่มีประจำเดือน ทฤษฎีใดอธิบาย → <b>hematogenous/lymphatic spread</b>',
'วัยรุ่น imperforate hymen พบ endometriosis ทฤษฎีใด → <b>Sampson เพราะเลือดย้อนมากขึ้น</b>',
'ก้อนที่แผลผ่าคลอด ปวดตามรอบเดือน เกิดจากอะไร → <b>direct (iatrogenic) implantation</b>',
'MRKH ไม่มี endometrium แต่มีรอยโรคที่ peritoneum → <b>coelomic metaplasia</b>'])
S(k+'#1',exp='<p><b>ภาพรวม:</b> สาเหตุแท้จริงยังไม่ทราบ แต่ละทฤษฎีอธิบายรอยโรคได้บางตำแหน่ง จึงเชื่อว่า<b>เกิดร่วมกันหลายกลไก</b></p><ul><li><b>Sampson:</b> เซลล์ที่หลุดยังมีชีวิต ไหลย้อนไปเกาะ peritoneum ที่ตำแหน่งต่ำ จึงพบมากที่<b>รังไข่ cul-de-sac และ uterosacral ligament</b> และอธิบายว่าทำไมทางออกอุดกั้นจึงเสี่ยงเพิ่ม</li><li><b>Hematogenous/lymphatic:</b> เซลล์เข้าหลอดเลือดหรือน้ำเหลืองคล้าย benign metastasis ใช้อธิบาย<b>ปอด สมอง และต่อมน้ำเหลือง</b> ซึ่งเลือดย้อนไปไม่ถึง</li><li><b>Coelomic metaplasia:</b> peritoneum ผิวรังไข่ และ Müllerian duct มาจาก coelomic epithelium เหมือนกัน เมื่อถูกกระตุ้นจึงเปลี่ยนเป็น endometrium ได้</li><li><b>Immune dysfunction:</b> NK cell ทำงานลดลง macrophage หลั่ง cytokine และ VEGF แทนที่จะเก็บกวาด รอยโรคจึงอยู่รอดและสร้างหลอดเลือดใหม่</li></ul><p><b>ทฤษฎีอื่นที่ใช้ตอบแทนได้:</b> induction (สารจากเลือดประจำเดือนชักนำให้เนื้อเยื่อเปลี่ยน), Müllerian remnants, stem cell, iatrogenic implantation และพันธุกรรม</p><p><b>เหตุที่ต้องมีหลายปัจจัย:</b> เลือดย้อนพบราว 90% ของผู้หญิง แต่เป็นโรคเพียงส่วนน้อย</p><p><b>ที่ไฟล์เขียน:</b> Sampson’s theory · hematogenous and lymphatic spread · coelomic metaplasia · immune dysfunction และเขียนกำกับ Sampson ว่าน่าเชื่อที่สุด</p>')

k=B+'GYN 2'
Q(k,
interp='ถาม<b>นิยาม premature ovarian insufficiency</b> คะแนนอยู่ที่ 3 ส่วน คืออายุ &lt; 40 ปี ประจำเดือนขาดหรือผิดปกติ ≥ 4 เดือน และ <b>FSH สูงระดับหมดประจำเดือน</b> — ไม่ได้ถามสาเหตุหรือการรักษา',
trap='คนมักเขียนแค่<b>หมดประจำเดือนก่อน 40 ปี</b> แล้วขาดผล FSH หรือสลับกับ early menopause ซึ่งอายุ 40–44 ปี — และ POI <b>ไม่ใช่หมดถาวร</b> ราว 5–10% ยังตกไข่และตั้งครรภ์เองได้',
summary=[
'<b>อายุ &lt; 40 ปี</b> และรังไข่ทำงานลดลงจนประจำเดือนผิดปกติ',
'<b>Amenorrhea หรือ oligomenorrhea ≥ 4 เดือน</b> โดยตัดการตั้งครรภ์ออกแล้ว',
'<b>ตามไฟล์ (Novak) และ ACOG CO 605</b>: FSH ระดับหมดประจำเดือน 2 ครั้ง ห่างกันอย่างน้อย 1 เดือน',
'<b>ESHRE/ASRM 2024</b>: FSH &gt; 25 IU/L ครั้งเดียวพอ ตรวจซ้ำใน 4–6 สัปดาห์เมื่อยังไม่แน่ใจ',
'สาเหตุ: <b>ส่วนใหญ่ไม่ทราบ</b> ที่ต้องหาคือ Turner, FMR1 premutation, autoimmune, เคมีบำบัด และผ่าตัดรังไข่',
'ตรวจต่อ: <b>karyotype, FMR1, 21-hydroxylase antibody และ TSH</b> เพื่อหาสาเหตุและโรคร่วม',
'รักษา: <b>hormone therapy ถึงราวอายุ 50–51 ปี</b> ป้องกันกระดูกพรุนและโรคหัวใจ ถ้าไม่มีข้อห้าม'],
opinion='เห็นด้วยกับไฟล์ <b>ความมั่นใจปานกลางถึงสูง</b> เพราะเกณฑ์ FSH ขัดกัน: ACOG CO 605 (2014) และ Novak ใช้ 2 ครั้ง ESHRE 2016 ใช้ &gt; 25 IU/L 2 ครั้ง ส่วน ESHRE/ASRM 2024 ใช้ครั้งเดียว ตอนสอบเขียน <b>2 ครั้ง</b>ตามไฟล์ แล้ววงเล็บเกณฑ์ใหม่',
mnemonic='<b>“40 – 4 – FSH”</b> — อายุ &lt; 40 ปี · ขาดระดู ≥ 4 เดือน · FSH สูง',
variants=[
'หญิง 32 ปี ขาดระดู 5 เดือน UPT ลบ FSH 58 ทำอะไรต่อ → <b>ตรวจซ้ำยืนยัน แล้วส่ง karyotype และ FMR1</b>',
'หญิง 42 ปี ขาดระดู 12 เดือน FSH 70 เรียกว่าอะไร → <b>early menopause ไม่ใช่ POI</b>',
'หญิง 28 ปี ขาดระดู FSH 2 estradiol ต่ำ BMI 16 → <b>functional hypothalamic amenorrhea</b>',
'POI อายุ 30 ปี ไม่มีข้อห้าม ให้ฮอร์โมนถึงเมื่อไร → <b>ราวอายุ 50–51 ปี</b>'])
S(k+'#1',exp='<ul><li><b>อายุ &lt; 40 ปี:</b> ต่ำกว่าอายุหมดประจำเดือนปกติราว 50–51 ปีมาก ช่วง 40–44 ปีเรียก early menopause</li><li><b>ขาดระดู ≥ 4 เดือน:</b> follicle เหลือน้อยหรือไม่ตอบสนอง estradiol จึงต่ำและไม่ตกไข่สม่ำเสมอ ต้องตัดตั้งครรภ์ก่อน และจำไว้ว่า<b>ยาคุมฮอร์โมนบดบังทั้งระดูและ FSH</b></li><li><b>FSH สูง:</b> ขาด negative feedback จาก estradiol และ inhibin ต่อมใต้สมองจึงหลั่ง FSH เพิ่ม บอกว่าปัญหาอยู่ที่<b>รังไข่ ไม่ใช่สมอง</b></li></ul><table><tr><th>แหล่ง</th><th>เกณฑ์ FSH</th></tr><tr><td>ไฟล์ (Novak)</td><td>&gt; 30–40 mIU/mL 2 ครั้ง</td></tr><tr><td>ACOG CO 605 (2014)</td><td>ระดับ menopause 2 ครั้ง ห่าง ≥ 1 เดือน</td></tr><tr><td>ESHRE 2016</td><td>&gt; 25 IU/L 2 ครั้ง ห่าง &gt; 4 สัปดาห์</td></tr><tr><td>ESHRE/ASRM 2024</td><td>&gt; 25 IU/L ครั้งเดียว ซ้ำ 4–6 สัปดาห์ถ้าไม่แน่ใจ</td></tr></table><p><b>ทำไมเดิมให้ตรวจ 2 ครั้ง:</b> POI ทำงานเป็นช่วง ๆ FSH จึงแกว่งได้ และเหตุนี้ราว 5–10% ยังตั้งครรภ์เอง ผู้ที่ไม่ต้องการบุตรจึง<b>ยังต้องคุมกำเนิด</b></p><p><b>ที่ไฟล์เขียน:</b> loss of ovarian function before the age of 40 · amenorrhea ≥ 4 เดือน ร่วมกับ FSH ระดับ menopause 2 ครั้ง (&gt; 30–40 mIU/mL)</p>')

k=B+'GYN 3'
Q(k,
interp='ถาม<b>ชื่อมะเร็งรังไข่กลุ่ม epithelial–stromal 5 ชนิด</b> ชนิดละ 1 คะแนน ต้องเป็นชนิดร้ายเท่านั้น และต้องไม่ปนกลุ่ม germ cell หรือ sex cord–stromal ซึ่งเป็นคนละต้นกำเนิด',
trap='คนมักเขียน <b>Brenner tumor</b> เฉย ๆ ทั้งที่ส่วนใหญ่ benign ต้องเขียน malignant Brenner และมักใส่ borderline หรือ granulosa cell tumor — แยกด้วยต้นกำเนิด <b>granulosa เป็น sex cord–stromal</b>',
summary=[
'<b>High-grade serous</b>: พบบ่อยที่สุดราว 70% ส่วนใหญ่เริ่มจาก fimbria ของท่อนำไข่ (STIC) สัมพันธ์กับ BRCA1/2',
'<b>Low-grade serous</b>: โตช้า มาจาก borderline tumor ตอบสนองต่อเคมีบำบัดไม่ดี',
'<b>Mucinous</b>: ก้อนใหญ่ข้างเดียว ต้องแยก metastasis จากทางเดินอาหาร',
'<b>Endometrioid</b>: สัมพันธ์กับ endometriosis และอาจพบร่วมกับมะเร็งเยื่อบุโพรงมดลูกได้',
'<b>Clear cell</b>: สัมพันธ์กับ endometriosis เสี่ยง VTE และแคลเซียมสูง ดื้อ platinum มากกว่า',
'<b>Malignant Brenner</b>: เซลล์คล้าย urothelium พบน้อยมาก ส่วน Brenner ทั่วไปเป็น benign',
'Marker กลุ่ม epithelial คือ <b>CA-125</b> ส่วน mucinous ดู CEA และ CA19-9 ร่วม'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> — ต่างแค่ชื่อ ไฟล์ใช้ cystadenocarcinoma ส่วน WHO ปัจจุบันใช้ <b>serous / mucinous carcinoma</b> รับได้ทั้งคู่ ตอนสอบเขียนคำว่า <b>malignant</b> หน้า Brenner และไม่นับ low-grade กับ high-grade เป็น 2 ชนิด',
mnemonic='<b>“S-M-E-C-B”</b> — Serous · Mucinous · Endometrioid · Clear cell · Brenner (malignant)',
variants=[
'หญิง 62 ปี ascites ก้อนสองข้าง CA-125 1,500 BRCA1 บวก ชนิดใด → <b>high-grade serous carcinoma</b>',
'หญิง 48 ปี มี endometrioma เดิม ก้อนมี solid part และเป็น DVT → <b>clear cell carcinoma</b>',
'ก้อน mucinous สองข้างขนาดเล็ก CEA สูง ต้องหาอะไร → <b>มะเร็งทางเดินอาหารที่แพร่มา</b>',
'หญิง 55 ปี เลือดออกหลังหมดระดู inhibin สูง → <b>granulosa cell tumor ไม่ใช่กลุ่ม epithelial</b>'])
S(k+'#1',exp='<p><b>หลักจำแนก:</b> เรียกชื่อตามเยื่อบุที่เซลล์มะเร็งไปเหมือน กลุ่มนี้รวมกันราว <b>90% ของมะเร็งรังไข่</b> และพบมากหลังหมดประจำเดือน</p><table><tr><th>ชนิด</th><th>คล้ายเยื่อบุ</th><th>จุดเด่น</th></tr><tr><td>Serous</td><td>ท่อนำไข่</td><td>high-grade มี TP53 mutation และ psammoma bodies ได้ มักพบระยะลุกลาม</td></tr><tr><td>Mucinous</td><td>ทางเดินอาหารหรือ endocervix</td><td>ก้อนใหญ่ข้างเดียว ต้องแยก metastasis</td></tr><tr><td>Endometrioid</td><td>endometrium</td><td>เกี่ยวกับ endometriosis และ Lynch syndrome</td></tr><tr><td>Clear cell</td><td>เยื่อบุช่วงตั้งครรภ์ (hobnail cell)</td><td>endometriosis, VTE, hypercalcemia</td></tr><tr><td>Malignant Brenner</td><td>urothelium</td><td>Brenner ส่วนใหญ่ benign ชนิดร้ายพบน้อย</td></tr></table><p><b>ใช้แทนได้:</b> undifferentiated carcinoma และ carcinosarcoma ส่วน seromucinous carcinoma ใน WHO 2020 ถูกจัดเข้ากับ endometrioid แล้ว จึงไม่ควรเลือกเป็น 1 ใน 5</p><p><b>ทำไมต้องแยกชนิด:</b> high-grade serous ทุกรายควร<b>ตรวจ BRCA</b> เพราะใช้เลือก PARP inhibitor และตรวจญาติ ส่วน endometrioid และ clear cell ควรคิดถึง Lynch syndrome</p><p><b>ที่ไฟล์เขียน:</b> serous cystadenocarcinoma (low/high grade) · mucinous cystadenocarcinoma · endometrioid adenocarcinoma · clear cell adenocarcinoma · Brenner’s tumor</p>')

k=B+'GYN 4'
Q(k,
interp='ถาม<b>ชื่อมะเร็งรังไข่กลุ่ม germ cell 5 ชนิด</b> ชนิดละ 1 คะแนน ต้องเป็นชนิดร้าย จึงไม่นับ mature cystic teratoma — รู้ tumor marker คู่กันไว้จะช่วยจำชื่อได้ครบ',
trap='คนมักใส่ <b>seminoma</b> ซึ่งเป็นชื่อในอัณฑะของเนื้องอกชนิดเดียวกับ dysgerminoma จึงนับซ้ำ และเขียน teratoma เฉย ๆ — ต้องระบุ <b>immature teratoma</b> เพราะ mature ส่วนใหญ่เป็น benign',
summary=[
'<b>Dysgerminoma</b>: พบบ่อยที่สุดในกลุ่มร้าย เป็นสองข้างราว 10–15% marker คือ LDH ไวต่อเคมีบำบัดและรังสี',
'<b>Yolk sac (endodermal sinus) tumor</b>: AFP สูง เห็น Schiller–Duval bodies โตเร็วจนปวดท้องเฉียบพลันได้',
'<b>Immature teratoma</b>: ให้ grade ตามปริมาณ immature neuroepithelium',
'<b>Embryonal carcinoma</b>: พบน้อย AFP และ hCG สูงได้ทั้งคู่ในรายเดียวกัน',
'<b>Non-gestational choriocarcinoma</b>: hCG สูงโดยไม่ได้ตั้งครรภ์ และแพร่ทางเลือดเร็ว',
'<b>Mixed germ cell tumor</b>: มีมากกว่า 1 ชนิดปนกัน รักษาตามส่วนที่ร้ายที่สุด',
'พบใน<b>วัยรุ่นและหญิงอายุน้อย</b> รักษาแบบเก็บภาวะเจริญพันธุ์ ตามด้วย BEP เมื่อมีข้อบ่งชี้'],
opinion='<b>ต่างจากไฟล์เล็กน้อย</b> ไฟล์นับ seminoma เป็นอีกชนิด แต่ในรังไข่คือ dysgerminoma จึงนับซ้ำ และ york sac / embryonic carcinoma ที่ถูกคือ yolk sac / embryonal carcinoma <b>ความมั่นใจสูง</b> ไฟล์มีชนิดที่ถูกเกิน 5 แล้ว ตอนสอบตัด seminoma ออก',
mnemonic='<b>“D-LDH · Y-AFP · C-hCG · E-ทั้งคู่”</b> แล้วเติม immature teratoma และ mixed',
variants=[
'หญิง 19 ปี ก้อนรังไข่ solid LDH สูง AFP ปกติ → <b>dysgerminoma</b>',
'หญิง 16 ปี ก้อนโตเร็ว AFP 8,000 พบ Schiller–Duval bodies → <b>yolk sac tumor</b>',
'หญิง 20 ปี อยากมีบุตร มะเร็ง germ cell ข้างเดียว ผ่าตัดอย่างไร → <b>unilateral salpingo-oophorectomy พร้อม staging</b>',
'หญิง 17 ปี primary amenorrhea พบ dysgerminoma ตรวจอะไรเพิ่ม → <b>karyotype หา gonadal dysgenesis ที่มี Y</b>'])
S(k+'#1',exp='<p><b>ที่มา:</b> เกิดจาก primordial germ cell ถ้ายังไม่พัฒนาเป็นเนื้อเยื่อใดได้ dysgerminoma ถ้าพัฒนาไปทางถุงไข่แดง รก หรือเนื้อเยื่อตัวอ่อน จะได้ชนิดอื่น จึง<b>หลั่ง marker ตามเนื้อเยื่อที่เลียนแบบ</b></p><table><tr><th>ชนิด</th><th>Tumor marker</th><th>จุดเด่น</th></tr><tr><td>Dysgerminoma</td><td>LDH (± hCG)</td><td>พบบ่อยสุด bilateral ราว 10–15% ไวต่อรังสีและเคมี</td></tr><tr><td>Yolk sac tumor</td><td>AFP</td><td>Schiller–Duval bodies</td></tr><tr><td>Embryonal carcinoma</td><td>AFP, hCG</td><td>พบน้อย อายุน้อย</td></tr><tr><td>Choriocarcinoma</td><td>hCG</td><td>non-gestational</td></tr><tr><td>Immature teratoma</td><td>(± AFP)</td><td>grade จาก immature neuroepithelium</td></tr><tr><td>Mixed germ cell tumor</td><td>ตามส่วนประกอบ</td><td>ปนตั้งแต่ 2 ชนิด</td></tr></table><p><b>ใช้แทนได้:</b> polyembryoma และ mature cystic teratoma ที่กลายเป็นมะเร็ง ซึ่งมักเป็น squamous cell carcinoma ในหญิงอายุมาก</p><p><b>การรักษา:</b> ส่วนใหญ่เป็นข้างเดียวและไวต่อเคมี จึงทำ <b>fertility-sparing surgery</b> แล้วให้ BEP (bleomycin, etoposide, cisplatin) เมื่อมีข้อบ่งชี้ และติดตามด้วย marker</p><p><b>ที่ไฟล์เขียน:</b> endodermal sinus tumor · embryonic carcinoma · dysgerminoma (ขีดเน้น) · choriocarcinoma · immature teratoma · mixed germ cell tumor · seminoma (ไม่ควรนับ)</p>')

k=B+'GYN 5'
Q(k,
interp='ถาม<b>ประโยชน์ของฮอร์โมนรวมที่ไม่ใช่การคุมกำเนิด</b> ต้องได้ 5 อย่าง อย่างละ 1 คะแนน ควรกระจายทั้งเรื่องประจำเดือน ผิวหนัง และ<b>การลดความเสี่ยงมะเร็ง</b>',
trap='คนมักเขียนว่าลด<b>มะเร็งเต้านมหรือปากมดลูก</b> ซึ่งกลับกัน 2 ชนิดนี้เสี่ยงเพิ่มเล็กน้อยขณะใช้ ที่ลดคือ<b>เยื่อบุโพรงมดลูกและรังไข่</b> และไมเกรนที่มี aura เป็นข้อห้าม ไม่ใช่ข้อบ่งใช้',
summary=[
'<b>ประจำเดือน</b>: คุมรอบให้มาสม่ำเสมอ ลด heavy menstrual bleeding และภาวะซีดจากขาดเหล็ก',
'<b>ความปวด</b>: ลด dysmenorrhea รวมทั้งจาก endometriosis และ adenomyosis เพราะเยื่อบุบางและ prostaglandin ลด',
'<b>Hyperandrogenism</b>: ลดสิวและขนดก RTCOG GY 67-034 ให้ COC เป็นยาแรกของ PCOS',
'<b>มะเร็ง</b>: ลดมะเร็งเยื่อบุโพรงมดลูกและรังไข่ ผลคงอยู่นานหลายปีหลังหยุดยา',
'<b>รังไข่</b>: ลดการเกิด functional cyst ใหม่ แต่ไม่ได้ทำให้ cyst ที่มีอยู่แล้วยุบเร็วขึ้น',
'<b>ทดแทนฮอร์โมน</b>: ใช้ใน hypogonadism หรือ POI บางราย เพื่อรักษามวลกระดูก',
'อื่น ๆ: <b>ลด PMS/PMDD, menstrual migraine ที่ไม่มี aura และ benign breast disease</b>'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> — ไฟล์จดเฉพาะการลด endometrial cancer เว็บเติม <b>ovarian cancer</b> ซึ่งหลักฐานแข็งแรงพอกัน ตอนสอบเขียน 2 มะเร็งนี้เสมอ และเมื่อเขียน menstrual migraine ให้กำกับว่าไม่มี aura',
mnemonic='<b>“เลือด – ปวด – สิว – ซีสต์ – มะเร็ง 2 ที่”</b> (เยื่อบุมดลูก + รังไข่)',
variants=[
'หญิง 22 ปี PCOS ระดูห่าง สิวมาก ไม่มีข้อห้าม ยังไม่อยากมีบุตร ให้อะไร → <b>COC</b>',
'หญิง 27 ปี BRCA1 บวก ยังไม่ผ่าตัดรังไข่ COC ช่วยลดมะเร็งใด → <b>มะเร็งรังไข่</b>',
'หญิง 30 ปี migraine with aura ขอ COC คุมสิว → <b>ไม่ให้ เพราะเสี่ยง stroke (MEC 4)</b>',
'กลไกที่ COC ลดสิวคืออะไร → <b>estrogen เพิ่ม SHBG ทำให้ free testosterone ลด</b>'])
S(k+'#1',exp='<p><b>คิดจาก 3 กลไก:</b></p><ul><li><b>Progestin ทำให้ endometrium บาง</b> → เลือดน้อยลง prostaglandin ลดจึงปวดน้อยลง และเยื่อบุไม่ถูก estrogen กระตุ้นฝ่ายเดียว จึงลดมะเร็งเยื่อบุโพรงมดลูกได้ราว 30–50%</li><li><b>กดการตกไข่</b> → functional cyst เกิดน้อยลง ผิวรังไข่ไม่ต้องฉีกและซ่อมซ้ำ ลดมะเร็งรังไข่ราว 20% ต่อการใช้ทุก 5 ปี และราวครึ่งหนึ่งเมื่อใช้นาน</li><li><b>Estrogen เพิ่ม SHBG และกด LH</b> → androgen อิสระลดลง สิวและขนดกดีขึ้น โดยขนต้องรอราว 6 เดือน</li></ul><p><b>รายการตามไฟล์:</b> menstrual cycle disorders เช่น PCOS และ heavy menstrual bleeding · dysmenorrhea จาก endometriosis/adenomyosis · ลด ovarian cyst · acne/hirsutism รวม adrenal hyperplasia · ทดแทนฮอร์โมนใน hypogonadism/POI</p><p><b>เพิ่มเติม:</b> มะเร็งลำไส้ใหญ่ลดลงเล็กน้อย · PMS/PMDD และ benign breast disease ลดลง</p><p><b>ชั่งกับความเสี่ยง:</b> ประโยชน์เหล่านี้ใช้ได้เมื่อไม่มีข้อห้าม เช่น เคย VTE, migraine with aura หรือสูบบุหรี่ ≥ 15 มวน/วันเมื่ออายุ ≥ 35 ปี</p><p><b>ที่ไฟล์เขียน:</b> 5 รายการข้างต้น และจดเพิ่มว่า<b>ลดโอกาสเกิด endometrial cancer</b></p>')

k=B+'GYN 6'
Q(k,
interp='ถาม<b>ปัจจัยเสี่ยงของมะเร็งเยื่อบุโพรงมดลูก 5 อย่าง</b> อย่างละ 1 คะแนน เกือบทั้งหมดอธิบายได้ด้วย <b>estrogen ที่ไม่มี progesterone ต้าน</b> จึงคิดจากกลไกแล้วไล่รายการได้',
trap='คนมักใส่ <b>COC หรือการสูบบุหรี่</b> ซึ่งกลับลดความเสี่ยงของมะเร็งนี้ และสับสนกับปากมดลูกซึ่งเสี่ยงจาก HPV และคู่นอนหลายคน — ถามว่าปัจจัยนั้น<b>เพิ่ม estrogen หรือทำให้ไม่ตกไข่</b>หรือไม่',
summary=[
'<b>Estrogen จากภายนอก</b>: estrogen therapy ที่ไม่มี progestin และ tamoxifen',
'<b>Obesity</b>: ไขมันเปลี่ยน androstenedione เป็น estrone น้ำหนักเกิน &gt; 50 lb เสี่ยงราว 10 เท่า (ไฟล์)',
'<b>ไม่ตกไข่</b>: chronic anovulation และ PCOS ทำให้ไม่มี progesterone มาต้าน',
'<b>สัมผัส estrogen นาน</b>: menarche ก่อน 12 ปี menopause หลัง 52 ปี และ nulliparity',
'<b>พันธุกรรม</b>: Lynch syndrome เสี่ยงตลอดชีวิตราว 40–60% และมักเป็นตอนอายุน้อย',
'<b>โรคร่วม</b>: DM, hypertension, เคยฉายรังสีอุ้งเชิงกราน และ hyperplasia with atypia',
'<b>ปัจจัยป้องกัน</b>: COC, progestin, LNG-IUS และมีบุตรหลายคน ส่วนการสูบบุหรี่ลดเสี่ยงได้แต่ไม่แนะนำ'],
opinion='เห็นด้วยกับเฉลยในไฟล์ <b>ความมั่นใจสูง</b> — ตัวเลขเท่าความเสี่ยงมาจากตารางที่แปะในไฟล์ ใช้ประกอบได้แต่ไม่จำเป็น ตอนสอบเลือก <b>obesity, unopposed estrogen, PCOS, nulliparity, late menopause</b> แล้วเติม Lynch syndrome เพราะเป็นกลุ่มที่ไม่ใช่ estrogen',
mnemonic='<b>“อ้วน – ไม่ตก – ไม่มีลูก – หมดช้า – ยา – Lynch”</b> ไล่ตามการสะสม estrogen',
variants=[
'หญิง 58 ปี BMI 38 เลือดออกหลังหมดระดู ตรวจอะไร → <b>TVS และเก็บชิ้นเนื้อเยื่อบุโพรงมดลูก</b>',
'หญิง 36 ปี PCOS ระดูห่าง 4 เดือน เลือดออกกะปริบกะปรอย → <b>endometrial biopsy แม้อายุ &lt; 45 ปี</b>',
'หญิงมีมดลูก ต้องใช้ estrogen รักษาร้อนวูบวาบ → <b>ให้ progestogen ร่วมเสมอ</b>',
'มะเร็งเยื่อบุตอนอายุ 42 ปี พ่อเป็นมะเร็งลำไส้ใหญ่ → <b>สงสัย Lynch syndrome ตรวจ MMR</b>'])
S(k+'#1',exp='<p><b>กลไกหลัก:</b> estrogen กระตุ้นให้เยื่อบุแบ่งตัว ถ้าไม่มี progesterone มาหยุด จะเกิด <b>hyperplasia → atypia → endometrioid carcinoma</b></p><ul><li><b>Unopposed estrogen/tamoxifen:</b> tamoxifen ต้าน estrogen ที่เต้านม แต่<b>กระตุ้นที่เยื่อบุมดลูก</b></li><li><b>Obesity:</b> aromatase ในไขมันสร้าง estrone เพิ่ม และ SHBG ลดลง ไฟล์ให้ 21–50 lb = 3 เท่า, &gt; 50 lb = 10 เท่า</li><li><b>Chronic anovulation/PCOS:</b> ไม่มี corpus luteum จึงไม่มี progesterone</li><li><b>Nulliparity:</b> ไม่เคยมีช่วง progesterone สูงระหว่างตั้งครรภ์ เสี่ยง 2 เท่าเทียบกับมีบุตร 1 คน</li><li><b>Early menarche (&lt; 12)/late menopause (&gt; 52):</b> มีรอบเดือนและรอบไม่ตกไข่มากขึ้น หมดช้าเสี่ยง 2.4 เท่า</li><li><b>Lynch syndrome:</b> mismatch repair เสีย เป็นเส้นทางที่ไม่ต้องพึ่ง estrogen</li><li><b>DM, HT:</b> มักมาคู่กับอ้วน และ insulin สูงกระตุ้นเซลล์</li><li><b>Pelvic radiation:</b> ทำลาย DNA เกิดมะเร็งภายหลังหลายปี</li></ul><p><b>ใช้ต่อ:</b> RTCOG GY 65-025 ให้เก็บชิ้นเนื้อเมื่ออายุ &gt; 45 ปีที่เลือดออกผิดปกติ หรือน้อยกว่านั้นแต่มีปัจจัยเสี่ยงข้างต้น</p><p><b>ที่ไฟล์เขียน:</b> unopposed estrogen (tamoxifen) · obesity · late menopause · early menarche · nulliparous · chronic anovulation · Lynch syndrome · pelvic radiation · DM · HT</p>')
save('patch_sa_03b')
