import sys;sys.path.insert(0,'parts/sigyne/y6');from mk6 import *
BN="Berek & Novak's Gynecology 17th ed. (2025)";WG="Williams Gynecology 4th ed. (2020)"
# 5
S('SI134|Ro408|41','SI133|Ro406|21',
interp='ถามโครงสร้างที่<b>ยังอยู่ครบ (intact)</b> หลัง <b>subtotal hysterectomy</b> → การผ่าแบบนี้เอาตัวมดลูกออกแต่เหลือ cervix จึงต้องหาเอ็นที่ยึด cervix ไม่ใช่เอ็นที่ยึดตัวมดลูก',
why='Subtotal hysterectomy ตัดที่ระดับใกล้ <b>internal os</b> ต้องตัด round ligament เปิด broad ligament และผูก uterine vessels ส่วนที่เลี้ยงตัวมดลูก แต่<b>ไม่เลาะลงไปข้าง cervix</b> ตัวพยุงระดับ I คือ <b>uterosacral และ cardinal ligament</b> จึงอยู่ครบและยังยึด cervix ไว้กับ sacrum และผนังเชิงกราน ส่วน IP ligament กับ ovarian vessels ขึ้นกับว่าตัดรังไข่ด้วยไหม ข้อสอบชุดเดิมให้ทำ <b>BSO ร่วม</b> สองอย่างนี้จึงถูกตัดด้วย',
tail='ไฟล์เฉลยไฮไลต์ <b>"Uterosacral ligament"</b> และไฟล์โจทย์จด "US ligament" ต่อท้ายคำถาม',
wrong=dict(
A='ข้อความถูก: <b>ovarian vessels ถูกผูกเมื่อทำ BSO</b> ร่วมด้วย เพราะวิ่งใน IP ligament มาเลี้ยงรังไข่ แต่ถ้าเก็บรังไข่ไว้หลอดเลือดหลักยังอยู่ จึงไม่ใช่จุดแยกของการเหลือ cervix',
B='ข้อความถูก: <b>uterine vessels ต้องถูกผูก</b>อย่างน้อยแขนงที่ขึ้นไปเลี้ยงตัวมดลูกก่อนตัด มิฉะนั้นจะเสียเลือดมาก ส่วนตอ cervix ยังได้เลือดจากแขนงที่ลงล่าง',
C='ข้อความถูก: <b>broad ligament ต้องเปิดและตัด</b> เพราะเป็น peritoneum สองชั้นหุ้มข้างมดลูก ถ้าไม่เปิดจะเข้าไม่ถึงหลอดเลือดและมองไม่เห็น ureter ที่แผ่นด้านใน',
D='ข้อความถูก: <b>IP ligament ถูกตัดเมื่อเอารังไข่ออก</b> ถ้าเก็บรังไข่จะตัดที่ utero-ovarian ligament แทนและ IP ยังอยู่ จึงเป็นเรื่องของ BSO ไม่ใช่เรื่องของ subtotal'),
trap='มองหาเอ็นที่ไม่เกี่ยวกับมดลูก เช่น IP ligament แล้วตอบทันที — คำว่า <b>subtotal</b> ชี้ไปที่ cervix ที่เหลือ เอ็นที่อยู่แน่นอนไม่ว่าจะตัดรังไข่หรือไม่คือ <b>uterosacral กับ cardinal</b>',
opinion='เห็นด้วยกับคำตอบ E ความมั่นใจ<b>ปานกลางถึงสูง</b> — คีย์ตรงกัน แต่โจทย์รอบ 408 ไม่ได้เขียน BSO ถ้าเก็บรังไข่ A กับ D ก็ยังอยู่ E จึงดีที่สุดเพราะ<b>จริงทั้งสองกรณี</b>และเป็นจุดต่างจาก total')
R('SI134|Ro408|41')
# 6
F('SI127|Ro411–412|12',
interp='มีไข้ 38–39 °C <b>2 สัปดาห์หลัง total abdominal hysterectomy</b> ถามสาเหตุที่น่าจะเป็นที่สุด → ใช้<b>ช่วงเวลาหลังผ่าตัด</b>แยกไข้จากปฏิกิริยาเนื้อเยื่อ ปอด และการติดเชื้อแผล',
why='ไข้หลังผ่าตัดแยกด้วยเวลา 24–48 ชั่วโมงแรกมักเป็น<b>การอักเสบจากเนื้อเยื่อบาดเจ็บ</b>และหายเอง หลังจากนั้นจึงเป็นการติดเชื้อมากขึ้น TAH เปิดช่องคลอดเข้าสู่อุ้งเชิงกราน เชื้อประจำถิ่นทั้ง <b>aerobe และ anaerobe</b> จึงปนที่รอยเย็บ เกิด <b>vaginal cuff cellulitis</b> ซึ่งมักแสดงอาการหลังกลับบ้านเป็นวันถึงสัปดาห์ ด้วยไข้ ปวดท้องน้อย ตกขาวเหม็น และ cuff บวมแดงกดเจ็บ ต้องตรวจภายในและทำ US/CT เมื่อสงสัยหนอง',
tail='ไฟล์เฉลย A และเตือนว่า <b>"Fever alone is not diagnostic"</b>',
wrong=dict(
B='ปฏิกิริยาต่อเนื้อเยื่อบาดเจ็บทำให้ไข้ต่ำจาก cytokine และหาย<b>ภายใน 48 ชั่วโมง</b> ไม่ใช่ 2 สัปดาห์ — จะถูกถ้าเป็นหญิงหลัง TAH <b>วันแรก</b> ไข้ 38 °C ดูสบายดี ตรวจร่างกายปกติ',
C='Ureteric injury ทำให้มีไข้จาก urinoma ได้ แต่ควรมี<b>ปวดบั้นเอว</b> ปัสสาวะรั่วหรือ creatinine ขึ้น — จะถูกถ้าเป็นหญิงหลัง TAH 7 วัน ไข้ ปวดเอวข้างเดียว และภาพพบ <b>hydronephrosis</b>',
D='Pneumonia มักเกิดในสัปดาห์แรกและต้องมี<b>ไอ เสมหะ หอบ หรือ crepitation</b> — จะถูกถ้าเป็นหญิงสูบบุหรี่หลังผ่าตัด 4 วัน ไข้ ไอเสมหะเขียว และ CXR มี <b>infiltrate ใหม่</b>',
E='Atelectasis พบใน 1–2 วันแรกจากหายใจตื้น และหลักฐานว่า<b>ทำให้เกิดไข้มีน้อย</b> — จะถูกถ้าเป็นหญิงหลังดมยาวันแรก SpO<sub>2</sub> ลดเล็กน้อย เสียงปอดลดที่<b>ฐานสองข้าง</b> ไม่มีเสมหะ'),
trap='ท่องชุด 5W แล้วเลือกปอดเป็นอย่างแรก — 5W ใช้ได้ต่อเมื่อดู<b>วันที่หลังผ่าตัด</b> ที่ 2 สัปดาห์ให้คิดถึงการติดเชื้อที่แผลก่อน และหลังตัดมดลูกแบบ total แผลที่ต้องดูคือ <b>vaginal cuff</b>',
summary=['ไข้ <b>วันที่ 0–2</b>: tissue trauma; ไข้สูงเร็วผิดปกติให้ระวัง necrotizing infection จาก GAS/Clostridium',
'<b>วันที่ 3–7</b>: UTI, pneumonia, แผลหน้าท้องติดเชื้อ, เส้นเลือดดำอักเสบจากสาย',
'<b>หลัง 1 สัปดาห์</b>: cuff cellulitis, pelvic abscess, infected hematoma, VTE',
'Cuff cellulitis: <b>cuff บวมแดงกดเจ็บ ตกขาวหนอง</b> ไม่มีก้อน; ถ้าคลำก้อนให้หา abscess',
'รักษา: ยาครอบคลุม <b>gram-negative + anaerobe</b> อาการน้อยใช้ยากินได้ ไข้สูงให้ยาฉีด',
'<b>Cuff abscess</b> ไม่ดีขึ้นใน 48–72 ชั่วโมง → ระบายผ่าน cuff หรือใช้ภาพนำทาง',
'ป้องกัน: <b>cefazolin ภายใน 60 นาทีก่อนลงมีด</b>, เตรียมช่องคลอดด้วยน้ำยา และรักษา BV ก่อนผ่าตัด'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — เวลา 2 สัปดาห์ตัด B และ E ออกชัดเจน ข้อจำกัดคือโจทย์ไม่ให้ผลตรวจ cuff ในชีวิตจริงต้องแยก <b>UTI, pelvic abscess และ VTE</b> ก่อนสรุปตามที่ไฟล์เตือน',
mnemonic='<b>"วันแรกเนื้อช้ำ · สองสัปดาห์ดู cuff"</b>',
guide='ACOG Practice Bulletin 195 (2018) Prevention of Infection After Gynecologic Procedures; '+BN+' — Postoperative Management',
variants=['หลัง TAH 10 วัน ไข้ คลำก้อนนุ่มกดเจ็บเหนือ cuff US พบโพรงหนอง 6 cm → <b>ยาฆ่าเชื้อ + ระบายหนอง</b>',
'หลัง hysterectomy 3 สัปดาห์ มีน้ำใสไหลจากช่องคลอดตลอดเวลา ไม่มีไข้ → <b>vesicovaginal fistula</b>',
'หลัง TAH 18 ชั่วโมง ไข้ 40 °C แผลปวดมาก มี crepitus → <b>necrotizing infection ผ่าตัดด่วน</b>',
'หลังตัดมดลูก 6 สัปดาห์ มีเพศสัมพันธ์แล้วเลือดออก ลำไส้โผล่ → <b>vaginal cuff dehiscence</b>'])
# 7
S('SI134|Ro401|32','SI133|Ro404|13',tail='ไฟล์ Ro401 ไม่มีเฉลย',
wrong=dict(
B='IP ligament เสี่ยงเพราะ ureter อยู่ใกล้ ovarian vessels แต่จะถูกหนีบ<b>เฉพาะเมื่อตัดรังไข่ด้วย</b> — จะถูกถ้าเป็นหญิง 52 ปี ทำ <b>BSO</b> จากก้อนรังไข่ที่ติดผนังเชิงกราน โดยไม่ได้หา ureter ก่อนหนีบ',
C='Pelvic brim คือจุดที่ ureter ข้าม iliac vessels มองเห็นง่ายและ<b>อยู่ไกลจากคีมที่หนีบมดลูก</b> — จะถูกถ้าเป็นหญิงมะเร็งที่ผ่า<b>เลาะ common iliac node</b> หรือเปิดหา ureter ใกล้ sacral promontory',
D='ใกล้ UVJ โดนได้ตอน<b>เลาะ bladder หรือเย็บมุม cuff</b> แต่พบน้อยกว่าจุดที่ลอดใต้ uterine artery — จะถูกถ้าเป็นหญิงที่ถูกเย็บห้ามเลือดลึกที่<b>มุมช่องคลอดด้านหน้า</b>หลังเอามดลูกออกแล้ว',
E='Uterosacral ligament อยู่ด้านหลัง ureter ทอดด้านข้าง โดนเมื่อหนีบหรือเย็บกว้าง แต่ไม่ใช่จุดบ่อยสุด — จะถูกถ้าเป็นหญิง 65 ปี ยอดช่องคลอดหย่อน ทำ <b>uterosacral ligament suspension</b>'),
trap='จำว่า IP ligament อันตรายแล้วตอบเป็นอันดับแรก — ให้ดูว่าหัตถการนั้นต้องหนีบอะไร<b>ทุกราย</b>: ตัดมดลูกต้องผูก <b>uterine artery</b> เสมอ แต่ IP ligament ถูกตัดเฉพาะรายที่เอารังไข่ออก',
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> แม้รอบ 401 ไม่มีเฉลย — ureter ลอดใต้ uterine artery ห่าง cervix ราว 1.5–2 cm ตรงจุดที่ต้องหนีบทุกราย บางตำราให้ <b>pelvic brim</b> เด่นขึ้นเมื่อทำ BSO ร่วมด้วย')
# 8
F('SI127|Ro409–410|7',
interp='ถามว่า ligament ใดตรงกับ <b>parametrium</b> → ต้องรู้ว่า parametrium คือ connective tissue <b>ข้าง cervix</b> ใต้ broad ligament และส่วนที่หนาตัวของมันมีชื่อเรียกว่าอะไร',
why='Parametrium คือเนื้อเยื่อเกี่ยวพันข้าง cervix และช่องคลอดส่วนบน ระหว่างแผ่น broad ligament ส่วนฐาน ส่วนที่หนาตัวเป็นแผ่นยึด cervix กับผนังเชิงกรานคือ <b>cardinal (Mackenrodt, transverse cervical) ligament</b> ข้างในมี <b>uterine artery และ vein</b> และมี ureter ลอดผ่าน จึงเป็นทางที่มะเร็งปากมดลูกลามออกข้าง ถ้าลามถึงแต่ยังไม่ชิดผนังเชิงกรานคือ <b>FIGO IIB</b> ซึ่งรักษาด้วย chemoradiation ไม่ใช่ผ่าตัด',
tail='ไฟล์เฉลย A และโยงว่า <b>"Parametrial invasion defines stage IIB"</b>',
wrong=dict(
B='Broad ligament เป็น <b>peritoneum สองชั้น</b>คลุมข้างมดลูก parametrium อยู่ใต้และระหว่างชั้นนี้ ไม่ใช่ตัวแผ่นเอง — จะถูกถ้าเป็นการหาโครงสร้างที่แบ่งเป็น <b>mesosalpinx, mesovarium และ mesometrium</b>',
C='Round ligament วิ่งจาก<b>มุมมดลูก</b>ผ่าน inguinal canal ไป labia majora ไม่ได้อยู่ข้าง cervix — จะถูกถ้าเป็นหญิงครรภ์ 20 สัปดาห์ เจ็บแปลบขาหนีบเวลาลุก หาเอ็นที่<b>ถูกยืด</b>เมื่อมดลูกโต',
D='Uterosacral ligament ยึด cervix ไปทาง<b>ด้านหลังถึง sacrum</b> บางตำรารวมเป็น parametrium ส่วนหลัง แต่คู่ตรงคือ cardinal — จะถูกถ้าเป็นหญิงปวดระดู RV พบ<b>ปุ่มเจ็บหลัง cervix</b> หาเอ็นที่เป็นโรค',
E='IP ligament แขวน<b>รังไข่</b>กับผนังเชิงกรานและมี ovarian vessels อยู่คนละระดับกับ cervix — จะถูกถ้าเป็นหญิงปวดท้องเฉียบพลันจาก <b>ovarian torsion</b> หาเอ็นที่บิดพร้อม utero-ovarian ligament'),
trap='ชื่อ broad ligament ฟังดูกว้างและอยู่ข้างมดลูกจึงถูกเลือกบ่อย — แยกว่า broad เป็น<b>เยื่อบุคลุม</b> ส่วน parametrium เป็น<b>เนื้อเยื่อข้างใน</b> ที่พยุง cervix และมีหลอดเลือดมดลูกวิ่งอยู่ คือ cardinal',
summary=['Parametrium = connective tissue <b>ข้าง cervix</b>; ส่วนหนาตัวคือ <b>cardinal ligament</b>',
'ในแผ่นนี้มี <b>uterine artery พาดเหนือ ureter</b> ห่างข้าง cervix ราว 1.5–2 cm',
'ตรวจด้วย<b>นิ้วทาง rectum (RV exam)</b> คลำหนาแข็งข้าง cervix = สงสัยลาม และ MRI ช่วยประเมิน',
'มะเร็งปากมดลูก: <b>IIB = parametrium</b> · IIIB = ถึงผนังเชิงกรานหรือ hydronephrosis',
'<b>Radical hysterectomy</b> ตัด parametrium + ช่องคลอดส่วนบน ใช้กับ IA2–IB2 และบางราย IIA1',
'Simple hysterectomy ตัด<b>ชิดมดลูก</b> จึงไม่ได้เอา parametrium ออกกว้าง และ ureter ไม่ต้องเลาะออก',
'<b>Cardinal + uterosacral = level I support</b> ถ้าอ่อนแรงจะเกิด uterine หรือ vault prolapse'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — เป็นการจับคู่มาตรฐานที่ใช้อธิบายการลามของมะเร็งปากมดลูก แม้ศัลยแพทย์มะเร็งจะนับ <b>uterosacral เป็น parametrium ส่วนหลัง</b> แต่ชื่อเดียวที่ตรงสุดยังเป็น cardinal',
mnemonic='<b>"Parametrium = Cardinal = สะพานที่ Ureter ลอด"</b>',
guide='FIGO staging of cervical cancer (2018); '+WG+' — Anatomy; '+BN+' — Cervical Cancer',
variants=['มะเร็งปากมดลูก 5 cm RV คลำ parametrium ขวาหนาแต่ไม่ถึงผนัง → <b>IIB รักษาด้วย concurrent chemoradiation</b>',
'มะเร็งปากมดลูกก้อน 3 cm ไม่ลามออกข้าง ผ่าตัดแบบใด → <b>radical hysterectomy + ประเมิน node</b>',
'โครงสร้างใดลอดใต้ uterine artery ใน cardinal ligament → <b>ureter</b>',
'หญิง 70 ปี ปากมดลูกหย่อนพ้น introitus เอ็นใดอ่อนแรง → <b>cardinal และ uterosacral</b>'])
TR.pop('SI134|Ro408|41')
save('N25_2')
