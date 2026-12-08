import sys,json,os; sys.path.insert(0,'/home/claude/ac-mdcu/parts')
from l29_common import mk, save
OUT='parts/fill/l29_r02.json'
Q=json.load(open('/home/claude/ac-mdcu/'+OUT)) if os.path.exists('/home/claude/ac-mdcu/'+OUT) else {}
G_IH='Holcomb and Ashcraft’s Pediatric Surgery 7th ed. (2020) — Inguinal hernias and hydroceles; Khan FA, et al. Assessment and Management of Inguinal Hernias in Children. Pediatrics 2023;152(1):e2023062510 (AAP Clinical Report)'

# ---------------- 11 ----------------
mk(Q, 11, [9],
stem='A 3-year-old boy has an intermittent groin bulge, absent today. His silk glove sign is positive. What is felt?',
opts=['Fluid within the tunica vaginalis around the testis',
      'Two layers of an empty hernia sac rubbing together',
      'A thickened vas deferens from chronic epididymitis',
      'A retractile testis gliding up into the inguinal canal',
      'An enlarged lymph node rolling under the fingertip'],
interp='เด็กชาย 3 ปี มีก้อนขาหนีบเป็น ๆ หาย ๆ วันตรวจไม่มีก้อน แต่ <b>silk glove sign บวก</b> → ถามว่านิ้วผู้ตรวจคลำได้อะไร ต้องรู้ว่า sign นี้คือการคลำ<b>ผนังถุง processus vaginalis ที่เปิดค้าง</b> (ถุง hernia ว่าง) ถูกันบน spermatic cord',
why='Silk glove sign ใช้ตอน<b>ก้อนไม่โผล่ขณะตรวจ</b>: วางนิ้วชี้บน spermatic cord ตรงระดับ <b>pubic tubercle</b> แล้วคลึงไปมาด้านข้างเทียบกับอีกข้าง — ถ้ามี <b>patent processus vaginalis (PPV)</b> ซึ่งก็คือถุง hernia ที่ว่างอยู่ <b>ผนัง peritoneum สองชั้นของถุงจะเสียดสีกัน</b> รู้สึกลื่นเหมือนถูผ้าไหมสองชั้นเข้าหากัน หรือคลำได้ cord หนากว่าอีกข้าง · ความหมายคือ<b>หลักฐานของ PPV → indirect inguinal hernia</b> ซึ่งเป็นชนิด 95–99% ในเด็ก ใช้ร่วมกับประวัติก้อนเป็น ๆ หาย ๆ ชัดตอนร้องหรือเบ่ง (intra-abdominal pressure สูง) · เป็น sign ที่ขึ้นกับผู้ตรวจ ใช้เสริม ไม่ได้แทนประวัติ — ประวัติชัดหรือมีรูปถ่ายก้อนก็นัดผ่าได้ ไม่ต้อง lab/US · สิ่งที่<b>ไม่ได้</b>คลำคือน้ำ (hydrocele = cystic ส่องไฟผ่าน get above ได้) vas deferens ที่ปกติคลำเป็นเส้นแข็ง หรือต่อมน้ำเหลือง · สไลด์หน้า 9 ลายมือ 79 <b>": คลำได้ patent process. vag. , rubbing กับ spermatic cord."</b>',
wrong={
'A':'น้ำใน tunica vaginalis คือ hydrocele — คลำเป็นก้อน cystic นุ่มตึง ส่องไฟผ่าน และ get above mass ได้ คือมีก้อนให้คลำจริง ไม่ใช่ความรู้สึกเยื่อบางถูกันบน cord ที่ไม่มีก้อน · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึงน้ำรอบอัณฑะ เพราะ sign นี้คลำผนังถุงที่อยู่เหนืออัณฑะบน cord แม้ communicating hydrocele จะมี PPV ให้ sign บวกได้ สิ่งที่คลำก็ยังเป็นผนังถุง ไม่ใช่น้ำ',
'C':'Vas deferens ปกติคลำได้เป็นเส้นกลมแข็งคล้ายเชือกอยู่ใน cord (ลายมือ 78 เขียนกำกับ spermatic cord ว่า "แข็งๆ") ส่วน vas หนาเป็นปุ่มพบใน chronic หรือ TB epididymitis ของผู้ใหญ่ ไม่ได้ให้ความรู้สึกลื่นเหมือนผ้าไหม · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึง vas หนาจาก epididymitis เพราะ sign นี้นิยามจากผนัง PPV สองชั้นเสียดสีกัน ไม่ใช่ความแข็งของท่อ',
'D':'Retractile testis คืออัณฑะที่ cremasteric reflex ดึงขึ้นไปขาหนีบ ประเมินโดยดึงอัณฑะลงถุงแล้วดูว่าอยู่ได้หลังปล่อย ไม่ได้ประเมินด้วยการคลึง cord และไม่ทำให้รู้สึกเยื่อถูกัน · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึงอัณฑะเลื่อนขึ้นลง เพราะ sign นี้ทำขณะอัณฑะอยู่ในถุงและคลำเฉพาะ cord เหนืออัณฑะ',
'E':'ต่อมน้ำเหลืองขาหนีบคลำเป็นก้อนกลมแข็งกลิ้งได้ อยู่ใต้หรือขนานกับ inguinal ligament ในชั้นใต้ผิวหนัง ถ้าอักเสบจะแดงเจ็บ ไม่ได้อยู่ใน cord และไม่ยุบเวลาหยุดร้อง · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึงต่อมน้ำเหลือง เพราะ sign นี้ไม่ใช่การคลำก้อน แต่เป็นความรู้สึกผนังถุงสองชั้นเสียดสีกันบน cord'},
trap='คำว่า silk ชวนนึกถึงความนุ่มลื่นของน้ำใน hydrocele หรือคิดว่าคลำได้ vas — ให้จำว่า sign นี้ใช้ตอน<b>ไม่มีก้อน</b> สิ่งที่คลำคือ<b>ถุงว่าง</b> = ผนัง PPV สองชั้นถูกัน จึงบอก hernia ไม่ใช่ hydrocele',
summary=['Silk glove sign = คลำ cord ที่ pubic tubercle คลึงด้านข้าง รู้สึกผนัง PPV สองชั้น (ถุง hernia ว่าง) ถูกันเหมือนผ้าไหม หรือ cord หนากว่าอีกข้าง',
 'ใช้เมื่อตรวจไม่เห็นก้อน · บวก = หลักฐาน PPV → สนับสนุน indirect inguinal hernia (95–99% ของ hernia เด็ก)',
 'อาการหลัก: ก้อนขาหนีบ ± ถุงอัณฑะ เป็น ๆ หาย ๆ ไม่เจ็บ ชัดตอนร้องหรือเบ่ง',
 'Dx จาก Hx + PE ไม่ต้อง lab/imaging routine · รูปถ่ายก้อนจากผู้ปกครองช่วยยืนยัน',
 'แยก hydrocele: cystic · transillumination + · get above mass ได้',
 'สไลด์หน้า 9 ลายมือ 78: "คลำว่ามี processus vaginalis, spermatic cord" · "~คล้ายไหม" · ลายมือ 79: "คล้าย silk"'],
opinion='เห็นด้วยกับคำตอบ B ความมั่นใจสูง — Holcomb 7e อธิบาย silk glove sign ว่าเป็นการเสียดสีของผนังถุง PPV ขณะคลึง cord ตรงกับลายมือทั้งสองไฟล์ในสไลด์หน้า 9 · จุดต่างเล็กน้อย: ลายมือเขียนว่า PPV "rubbing กับ spermatic cord" ส่วนตำราอธิบายว่าเป็นผนังถุงสองชั้นถูกันเอง ทั้งสองแบบหมายถึง PPV เหมือนกัน · sign นี้ขึ้นกับผู้ตรวจ แนวปฏิบัติปัจจุบัน (AAP Clinical Report 2023) ยังวินิจฉัยจากประวัติและตรวจร่างกายเป็นหลัก',
mnemonic='<b>‘Silk = Sac ว่าง’ — คลึงแล้วลื่น = ถุง PPV สองชั้นถูกัน</b>',
guide=G_IH,
variants=['เด็กชาย 4 ปี แม่เล่าก้อนขาหนีบซ้ายโผล่ตอนเบ่งอุจจาระ ตรวจไม่เห็นก้อนแม้ให้เป่าลูกโป่ง แต่ cord ซ้ายหนากว่าขวา → occult indirect inguinal hernia นัด herniotomy แบบ elective',
 'ทารกชาย 2 เดือน ถุงอัณฑะขวาบวมตึงใส ส่องไฟผ่าน คลำขอบบนของก้อนได้ใต้ external ring → hydrocele เฝ้าดูได้',
 'เด็กชาย 3 ปี ก้อนแข็งกลิ้งได้ใต้ inguinal ligament แดงเจ็บ มีแผลติดเชื้อที่เท้าข้างเดียวกัน → inguinal lymphadenitis',
 'เด็กชาย 5 ปี ถุงอัณฑะว่างตอนตรวจ ดึงอัณฑะลงถุงได้และอยู่ได้หลังปล่อย → retractile testis ติดตามทุกปี'])

# ---------------- 12 ----------------
mk(Q, 12, [9],
stem='A 2-year-old boy is referred because his mother has repeatedly seen a right groin swelling that appears when he cries or strains and disappears while he sleeps. In clinic, no swelling is visible even during vigorous crying, and both testes are in the scrotum. Rolling the right spermatic cord over the pubic tubercle reveals a thickened cord with a smooth, silky sensation that is absent on the left. What is the most likely underlying abnormality?',
opts=['Weakness of the transversalis fascia in the inguinal floor',
      'A patent processus vaginalis',
      'Retraction of a normal testis by the cremaster',
      'An encysted hydrocele of the spermatic cord',
      'A lipoma of the spermatic cord'],
interp='เด็กชาย 2 ปี ก้อนขาหนีบขวาโผล่ตอนร้อง/เบ่ง หายตอนหลับ วันตรวจไม่เห็นก้อน อัณฑะอยู่ในถุงทั้งสองข้าง แต่ cord ขวาหนาและลื่นแบบผ้าไหม → ถามความผิดปกติพื้นฐาน ต้องแปล silk glove sign ว่าเป็น PPV ซึ่งเป็นกลไกของ indirect hernia',
why='ประวัติก้อนเป็น ๆ หาย ๆ ตามความดันในท้อง + ตรวจไม่เห็นก้อน + <b>silk glove sign บวกข้างเดียว</b> = หลักฐานว่ามี<b>ถุง peritoneum ว่างค้างอยู่ใน cord</b> คือ <b>patent processus vaginalis (PPV)</b> · Processus vaginalis เป็นถุง peritoneum ที่ยื่นตาม testis ลงผ่าน deep ring ช่วงเดือนที่ 7 ปกติส่วนบนจะปิดหลังคลอดเหลือเพียง tunica vaginalis หุ้มอัณฑะ ถ้าไม่ปิด → <b>รูกว้างให้ลำไส้ลงมา = indirect inguinal hernia</b> (lateral ต่อ inferior epigastric vessels) · <b>รูแคบผ่านได้แค่น้ำ = communicating hydrocele</b> จึงเป็น spectrum เดียวกัน · ในเด็ก hernia เกือบทั้งหมดเป็น congenital จาก PPV ไม่ใช่ผนังท้องอ่อนแบบผู้ใหญ่ การรักษาจึงแค่ผูกถุงที่ deep ring ไม่ต้องซ่อม floor · การแปลผลนี้พอให้นัด herniotomy แบบ elective ได้โดยไม่ต้อง US · สไลด์หน้า 9 ลายมือ 78 <b>"คลำว่ามี processus vaginalis, spermatic cord"</b>',
wrong={
'A':'Transversalis fascia อ่อนบริเวณ Hesselbach triangle คือกลไกของ <b>direct</b> inguinal hernia ซึ่งเป็น acquired defect พบในผู้ใหญ่ ก้อนโผล่ medial ต่อ inferior epigastric vessels และไม่ลงถุงอัณฑะ แทบไม่พบในเด็ก · จะถูกถ้าชายอายุ 68 ปีไอเรื้อรังจาก COPD มีก้อนกลมโผล่ตรงหัวหน่าวด้าน medial ต่อ inferior epigastric vessels เวลายืน ไม่ลงถุงอัณฑะ',
'C':'Cremaster หดดึงอัณฑะปกติขึ้นไปขาหนีบคือ retractile testis ทำให้ถุงอัณฑะดูว่างเป็นครั้งคราว ไม่ทำให้มีก้อนโผล่ตอนร้องขณะที่อัณฑะยังอยู่ในถุง และไม่ทำให้ cord หนาลื่น · จะถูกถ้าเด็กชาย 5 ปีที่แม่เห็นถุงอัณฑะขวาว่างตอนอาบน้ำเย็น ตรวจพบอัณฑะที่ขาหนีบ ดึงลงถุงได้และอยู่ได้หลังปล่อย',
'D':'Encysted hydrocele of the cord คือ processus ส่วนกลางค้างเป็นถุงน้ำปิดหัวท้าย คลำได้ก้อนรี cystic ขนาดคงที่บน cord ส่องไฟผ่าน get above ได้ ไม่หายตอนหลับและไม่ให้ความรู้สึกเยื่อถูกัน · จะถูกถ้าเด็กชาย 3 ปีมีก้อนรีนุ่มขนาดคงที่เหนืออัณฑะ แยกจากอัณฑะได้ ส่องไฟผ่าน และขยับลงตามเมื่อดึงอัณฑะ',
'E':'Lipoma of the cord คือไขมัน preperitoneal ที่เลื่อนเข้า inguinal canal ตาม cord พบในผู้ใหญ่ คลำเป็นก้อนนุ่มไม่ยุบตามการร้องหรือนอน และไม่มีถุง peritoneum ให้เสียดสี · จะถูกถ้าชายอายุ 50 ปีมีก้อนนุ่มขาหนีบขนาดคงที่ไม่ยุบเมื่อนอน ผ่าตัดพบก้อนไขมันใน cord โดยไม่มีถุง hernia'},
trap='เห็นเด็กโตแล้วนึกว่าผนังท้องอ่อนแบบผู้ใหญ่ (direct) หรือเห็นก้อนหายแล้วนึกว่าอัณฑะเลื่อน — ตัวตัดสินคือ <b>cord ลื่นแบบผ้าไหม + อัณฑะอยู่ในถุง</b> = ถุง PPV ว่าง → indirect hernia แบบ congenital',
summary=['ก้อนขาหนีบเป็น ๆ หาย ๆ ตามการร้อง/เบ่ง + silk glove sign บวก = PPV → indirect inguinal hernia',
 'PPV: ถุง peritoneum ตาม testis ลงเดือนที่ 7 · ปกติส่วนบนปิดหลังคลอด เหลือ tunica vaginalis',
 'รูกว้าง = hernia (ลำไส้ลงได้) · รูแคบ = communicating hydrocele (ผ่านได้แค่น้ำ) — spectrum เดียวกัน',
 'Direct hernia = transversalis fascia อ่อนใน Hesselbach triangle · medial ต่อ IEV · acquired · ไม่ลงถุงอัณฑะ · แทบไม่พบในเด็ก',
 'Hernia เด็กรักษาด้วย herniotomy (ผูกถุงที่ deep ring) ไม่ต้องซ่อม floor/ mesh',
 'สไลด์หน้า 9 ลายมือ 79: "คลำได้ patent.... rubbing กับ spermatic cord" · "(เด็ก skin บาง)"'],
opinion='เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ประวัติก้อนตามความดันในท้อง + cord หนาลื่นข้างเดียวขณะอัณฑะอยู่ในถุง ตรงกับ PPV ตามสไลด์หน้า 9 และ Holcomb 7e · ลายมือ 79 เขียน "(เด็ก skin บาง)" ซึ่งอธิบายว่าทำไมคลำได้ชัดในเด็ก · ข้อสังเกต: AAP Clinical Report 2023 ระบุว่าการพบ PPV โดยบังเอิญ (เช่นข้างตรงข้ามระหว่างส่องกล้อง) ยังไม่มีหลักฐานพอให้ผ่าทุกราย แต่ในโจทย์มีอาการก้อนชัด จึงเป็น hernia ที่ต้องผ่า',
mnemonic='<b>‘เด็ก = ถุงค้าง (PPV) · ผู้ใหญ่ = ผนังพัง (transversalis)’</b>',
guide=G_IH,
variants=['ทารกชาย 6 เดือน ถุงอัณฑะขวาเล็กตอนเช้าใหญ่ตอนเย็น ส่องไฟผ่าน ไม่เคยเห็นไส้ → communicating hydrocele จาก PPV รูแคบ',
 'เด็กหญิง 1 ปี ก้อนนุ่มที่ labia majora ขวาโผล่ตอนร้อง → indirect inguinal hernia จาก canal of Nuck ที่ไม่ปิด',
 'เด็กหญิงหน้าตาภายนอกเป็นหญิงอายุ 2 ปี hernia สองข้าง ผ่าตัดพบ gonad ลักษณะ testis ในถุง → สงสัย complete androgen insensitivity ส่ง karyotype',
 'ชาย 30 ปี ก้อนขาหนีบลงถุงอัณฑะตั้งแต่เด็ก โผล่ lateral ต่อ IEV → indirect hernia จาก PPV ที่ค้างมาถึงวัยผู้ใหญ่'])

# ---------------- 13 ----------------
mk(Q, 13, [9, 16],
stem='An 8-month-old boy has had an intermittent right inguinoscrotal swelling for 2 weeks that enlarges with crying and at times disappears completely. Today a soft, nontender swelling fills the right hemiscrotum; the testis is palpable at its lower pole, and the examiner cannot palpate an upper border of the swelling because it continues into the inguinal canal. He is feeding well and afebrile. What is the most likely diagnosis?',
opts=['Non-communicating scrotal hydrocele',
      'Encysted hydrocele of the spermatic cord',
      'Indirect inguinal hernia',
      'Acute inguinal lymphadenitis',
      'Torsion of the appendix testis'],
interp='ทารกชาย 8 เดือน ก้อนขาหนีบ–ถุงอัณฑะขวาโตตอนร้อง บางครั้งหายหมด วันนี้ก้อนนุ่มไม่เจ็บ คลำอัณฑะได้ที่ขั้วล่าง และ <b>คลำขอบบนไม่ได้เพราะก้อนต่อเข้า inguinal canal</b> → ถามวินิจฉัย ต้องใช้หลัก get above mass แยก hernia กับ hydrocele',
why='หลักตรวจก้อนถุงอัณฑะข้อแรกคือ<b>คลำขอบบนของก้อน (get above the mass) ได้หรือไม่</b> — ถ้าก้อนต่อเนื่องขึ้นไปใน inguinal canal จนนิ้วจับเหนือก้อนไม่ได้ แปลว่าก้อนมาจากช่องท้องผ่าน deep ring = <b>inguinal hernia</b> (เด็กเกือบทั้งหมดเป็น indirect ผ่าน PPV) · ส่วน <b>hydrocele</b> น้ำอยู่ใน tunica vaginalis รอบอัณฑะ จึง<b>คลำขอบบนได้</b>ใต้ external ring เนื้อ cystic และส่องไฟผ่าน · ประวัติช่วยเสริม: ก้อนโตตอนร้องและ<b>หายหมด</b>ได้ = มีของจากช่องท้องเข้าออก ขณะที่ non-communicating hydrocele ขนาดคงที่ และ communicating hydrocele เปลี่ยนขนาดช้า ๆ ตามท่าทางในวัน · <b>transillumination ใช้แยกไม่ได้เด็ดขาดในทารก</b> เพราะลำไส้บางมีลมก็ส่องผ่านได้ · ยืนยันด้วย Hx + PE แล้วนัด herniotomy เร็ว · สไลด์หน้า 9 ลายมือ 79 <b>"• get above mass ไม่ได้"</b> เทียบหน้า 16 ลายมือ 78 <b>"- can get above mass"</b>',
wrong={
'A':'Non-communicating hydrocele คือน้ำค้างใน tunica vaginalis ที่ส่วนบนของ processus ปิดแล้ว ก้อนจึงขนาดคงที่ ไม่ยุบหาย เนื้อ cystic ตึง ส่องไฟผ่าน และคลำขอบบนได้ใต้ external ring · จะถูกถ้าทารกชาย 3 เดือนมีถุงอัณฑะขวาบวมใสตึงขนาดเท่าเดิมทั้งวัน ส่องไฟผ่าน และคลำขอบบนของก้อนได้ชัด',
'B':'Encysted hydrocele of the cord คือ processus ส่วนกลางค้างเป็นถุงน้ำแยกเดี่ยวบน cord ปลายบนและล่างปิด จึงคลำขอบบนได้ แยกจากอัณฑะ ขนาดคงที่ และเลื่อนลงตามเมื่อดึงอัณฑะ ไม่ยุบหายตอนหยุดร้อง · จะถูกถ้าเด็กชาย 2 ปีมีก้อนรี cystic ขนาดคงที่อยู่เหนืออัณฑะในขาหนีบ ส่องไฟผ่าน คลำขอบบนได้ และขยับลงเมื่อดึงอัณฑะ',
'D':'Inguinal lymphadenitis เป็นต่อมน้ำเหลืองอักเสบใต้ผิวหนังบริเวณใต้ inguinal ligament มักมีไข้ ก้อนแดง ร้อน กดเจ็บ ไม่ลงถุงอัณฑะ และไม่ยุบตามการร้อง · จะถูกถ้าทารกชาย 10 เดือนมีไข้ 2 วัน ก้อนแข็งแดงกดเจ็บใต้ขาหนีบขวา ถุงอัณฑะปกติ และมีผื่นผ้าอ้อมติดเชื้อข้างเดียวกัน',
'E':'Torsion of the appendix testis เกิดในเด็กวัยก่อนรุ่น (~7–12 ปี) ปวดถุงอัณฑะเฉียบพลัน กดเจ็บจุดเดียวที่ขั้วบนของอัณฑะ อาจเห็น blue dot sign ไม่ใช่ก้อนนุ่มไม่เจ็บที่ยุบหายได้ · จะถูกถ้าเด็กชาย 10 ปีปวดถุงอัณฑะซ้ายเฉียบพลัน กดเจ็บเฉพาะขั้วบน เห็นจุดสีน้ำเงินใต้ผิว และ cremasteric reflex ยังปกติ'},
trap='เห็นก้อนอยู่ในถุงอัณฑะ นุ่ม ไม่เจ็บ แล้วตอบ hydrocele เพราะพบบ่อยในทารก — ให้ตรวจขอบบนก่อนเสมอ: <b>คลำเหนือก้อนไม่ได้ + ก้อนหายหมดได้ = hernia</b> · อย่าพึ่ง transillumination อย่างเดียวในทารก',
summary=['Get above the mass ไม่ได้ (ก้อนต่อเข้า inguinal canal) = inguinal hernia · get above ได้ = hydrocele/ ก้อนในถุงอัณฑะ',
 'Hernia เด็ก: ก้อนเป็น ๆ หาย ๆ ตามการร้อง หายหมดได้ · ส่วนใหญ่เป็น indirect ผ่าน PPV',
 'Hydrocele: cystic · transillumination + · คลำขอบบนได้ · non-communicating ขนาดคงที่ · communicating เล็กเช้าใหญ่เย็น',
 'Encysted hydrocele of the cord: ถุงน้ำแยกบน cord · คลำขอบบนได้ · เลื่อนตามเมื่อดึงอัณฑะ',
 'Transillumination ไม่ใช่ตัวตัดสินในทารก — ลำไส้บางมีลมส่องผ่านได้',
 'สไลด์หน้า 16 ลายมือ 78: "- transillumination +ve · - can get above mass · - cystic consistency" · ลายมือ 79 หน้า 9: "• get above mass ไม่ได้"'],
opinion='เห็นด้วยกับคำตอบ C ความมั่นใจสูง — คลำขอบบนไม่ได้ + ก้อนหายหมดได้ตามการร้อง ตรงกับ hernia ตามลายมือ 79 สไลด์หน้า 9 และตรงข้ามกับเกณฑ์ hydrocele ในหน้า 16 · Holcomb 7e ใช้หลักเดียวกัน และ AAP Clinical Report 2023 วินิจฉัยจาก Hx + PE เป็นหลัก · ข้อจำกัด: hydrocele ขนาดใหญ่ที่ยื่นเข้า canal (abdominoscrotal) อาจคลำขอบบนไม่ได้เช่นกัน แต่จะขนาดคงที่และไม่หายหมด ต่างจากโจทย์',
mnemonic='<b>‘จับหัวได้ = น้ำ · จับหัวไม่ได้ = ไส้’</b>',
guide=G_IH,
variants=['ทารกชาย 5 เดือน ก้อนถุงอัณฑะคลำขอบบนไม่ได้ แต่ขนาดคงที่ตลอดวัน ตึง ส่องไฟผ่าน และกดแล้วนูนขึ้นในท้องน้อย → abdominoscrotal hydrocele ผ่าตัด',
 'ทารกหญิง 3 เดือน ก้อนแข็งเล็กกลิ้งได้ไม่เจ็บที่ labia ขวา ดันกลับไม่ได้ → ovary ใน hernia sac ทำ US ดูเลือดเลี้ยง และผ่าตัดภายในไม่กี่วัน',
 'ทารกชาย 7 เดือน ก้อนขาหนีบยุบไม่ได้ ร้องกวน 3 ชม. ผิวสีปกติ ไม่อาเจียนเขียว → incarcerated hernia ให้ sedation แล้วลด manual reduction'])

# ---------------- 14 ----------------
mk(Q, 14, [9],
stem='A 3-month-old boy born at term is brought for a right inguinal bulge that appears when he cries. The bulge reduces easily with gentle pressure, he feeds and grows well, and examination shows no tenderness or skin changes. His parents ask when the hernia should be repaired. What is the most appropriate timing?',
opts=['Emergently, within the next few hours',
      'After discharge from neonatal intensive care',
      'Only once it causes pain or other symptoms',
      'After observing to age two for spontaneous closure',
      'Electively within the next two to four weeks'],
interp='ทารกครบกำหนดอายุ 3 เดือน มี <b>reducible</b> inguinal hernia ดันกลับง่าย ไม่มีอาการ ไม่มี sign incarceration → ถามจังหวะผ่าตัด ต้องรู้ว่า hernia ไม่หายเองและเสี่ยง incarceration สูงสุดในขวบปีแรก จึงผ่าแบบ elective แต่ไม่รอ',
why='Inguinal hernia ในเด็กเกิดจาก PPV ที่ไส้ลงได้แล้ว <b>ไม่ปิดเอง</b> (ต่างจาก umbilical hernia และ hydrocele) การรักษาเดียวคือผ่าตัด · คำถามคือ "เร็วแค่ไหน" — <b>reducible ไม่ใช่ emergency</b> ไม่ต้องผ่าคืนนี้ แต่<b>ความเสี่ยง incarceration สูงสุดในขวบปีแรก</b> (โดยเฉพาะทารกเล็ก/ คลอดก่อนกำหนด) และ incarceration อาจทำให้ลำไส้ขาดเลือด อัณฑะขาดเลือดจาก cord ถูกกด หรือ ovary บิดในเด็กหญิง · ข้อมูล cohort (CMAJ 2008) พบว่ารอผ่าเกิน ~14 วันในเด็กเล็กเพิ่มความเสี่ยง incarceration ราว 2 เท่า จึงนัด<b>ผ่าแบบ elective ในไม่กี่สัปดาห์</b> (~2–4 สัปดาห์) · ข้อยกเว้นคือ<b>ทารกคลอดก่อนกำหนดที่ยังอยู่ NICU</b> ซึ่ง AAP 2023 และ HIP trial (JAMA 2024) สนับสนุนให้เลื่อนไปผ่าหลังจำหน่าย เพราะลดภาวะแทรกซ้อนทางหายใจ · ระหว่างรอสอนผู้ปกครองให้รู้อาการ incarceration (ก้อนแข็งดันไม่กลับ ร้องกวน อาเจียน) แล้วมาทันที · สไลด์หน้า 9 ลายมือ 79 <b>"reducible ไม่ emer แต่ก็ within 2-4 wk"</b>',
wrong={
'A':'ผ่าภายในไม่กี่ชั่วโมงใช้เมื่อมี incarceration ที่ลดไม่ได้ หรือมี sign strangulation (ผิวแดงคล้ำ ไข้ อาเจียนเขียว ท้องอืด) — hernia ที่ดันกลับง่ายและเด็กสบายดีไม่ต้องผ่าฉุกเฉินกลางคืน · จะถูกถ้าทารกชาย 5 เดือนมีก้อนขาหนีบแข็งดันไม่กลับ ผิวเหนือก้อนแดงคล้ำ อาเจียนเขียว และท้องอืด',
'B':'เลื่อนไปผ่าหลังจำหน่ายจาก NICU เป็นแนวทางของทารกคลอดก่อนกำหนดที่ยังนอนโรงพยาบาล เพื่อลดปัญหา apnea และการใส่ท่อช่วยหายใจซ้ำ (AAP 2023, HIP trial 2024) ไม่เกี่ยวกับทารกครบกำหนดที่อยู่บ้าน · จะถูกถ้าทารกคลอดอายุครรภ์ 27 สัปดาห์ยังอยู่ NICU มี reducible inguinal hernia ไม่มี incarceration',
'C':'Watchful waiting จนมีอาการเป็นทางเลือกของผู้ใหญ่ที่ hernia ไม่มีอาการหรืออาการน้อย (HerniaSurge 2018) เพราะ incarceration ในผู้ใหญ่ต่ำ — ในทารก hernia ไม่ปิดเองและ incarceration สูงจึงไม่ใช้ · จะถูกถ้าชายอายุ 74 ปีมี inguinal hernia ขนาดเล็กดันกลับได้ ไม่มีอาการ ขอไม่ผ่าตัด',
'D':'รอดูถึงอายุ 2 ปีให้ปิดเองเป็นธรรมชาติของ hydrocele ในทารกที่ส่วนใหญ่หายภายใน 1–2 ปี ไม่ใช่ inguinal hernia ที่ไส้ลงได้แล้ว PPV ไม่ปิดเอง · จะถูกถ้าทารกชาย 4 เดือนมีถุงอัณฑะบวมใสขนาดคงที่ ส่องไฟผ่าน คลำขอบบนได้ ไม่มีอาการ'},
trap='สับสน "ไม่ emergency" กับ "รอได้นาน" หรือเอาธรรมชาติของ hydrocele/ umbilical hernia มาใช้ — inguinal hernia เด็ก <b>ไม่หายเอง</b> ยิ่งรอยิ่งเสี่ยง incarceration จึงผ่า elective เร็ว (ยกเว้น preterm ใน NICU)',
summary=['Reducible inguinal hernia เด็ก: ไม่ emergency แต่ผ่า elective เร็ว ~2–4 สัปดาห์',
 'Hernia ไม่ปิดเอง · incarceration สูงสุดในขวบปีแรก โดยเฉพาะทารกเล็กและ preterm',
 'รอผ่าเกิน ~14 วันในเด็กเล็ก → incarceration ราว 2 เท่า (CMAJ 2008)',
 'Preterm ใน NICU: เลื่อนไปผ่าหลังจำหน่าย (AAP 2023 · HIP trial JAMA 2024)',
 'Incarceration ที่ลดไม่ได้/ strangulation → ผ่าฉุกเฉิน · ลดได้ → ผ่าใน 24–48 ชม.',
 'สไลด์หน้า 9 ลายมือ 79: "reducible ไม่ emer แต่ก็ within 2-4 wk" → "กลัว complication"'],
opinion='เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงกับลายมือ 79 สไลด์หน้า 9 และ Holcomb 7e ที่ให้ผ่าทารกครบกำหนดแบบ elective ไม่นานหลังวินิจฉัย · ตัวเลข 2–4 สัปดาห์เป็นแนวปฏิบัติ ไม่ใช่เกณฑ์ตายตัว บางสถาบันนัดเร็วกว่านั้น · สไลด์ไม่ได้พูดถึงทารก preterm ใน NICU ซึ่งปัจจุบัน AAP Clinical Report 2023 และ HIP trial (JAMA 2024) สนับสนุนให้เลื่อนผ่าไปหลังจำหน่าย',
mnemonic='<b>‘ไม่ฉุกเฉิน แต่ไม่รอ — 2–4 สัปดาห์’</b>',
guide=G_IH + '; Zamakhshary M, et al. Risk of incarceration of inguinal hernia among infants and young children awaiting elective surgery. CMAJ 2008;179(10):1001–5; HIP Trial Writing Group. Effect of Early vs Late Inguinal Hernia Repair on Serious Adverse Event Rates in Preterm Infants. JAMA 2024;331(12):1035–44',
variants=['ทารกคลอด 26 สัปดาห์ มี BPD ยังอยู่ NICU พบ reducible hernia สองข้าง → นัดผ่าหลังจำหน่ายพร้อมสอนอาการ incarceration',
 'เด็กชาย 6 ปี hernia ขวาดันกลับได้ ไม่มีอาการ → ยังต้องผ่า elective เพราะ PPV ไม่ปิดเอง ไม่มี watchful waiting แบบผู้ใหญ่',
 'ทารกหญิง 2 เดือน ก้อนแข็งเล็กใน labia ดันกลับไม่ได้ ไม่เจ็บ → ovary ใน sac ผ่าภายในไม่กี่วันเพราะเสี่ยง ovarian torsion',
 'ทารกชาย 4 เดือน ระหว่างรอผ่าตัดมีก้อนแข็งดันไม่กลับ ร้องกวน 3 ชม. → incarceration มา รพ. ทันทีเพื่อ manual reduction'])

# ---------------- 15 ----------------
mk(Q, 15, [9, 41],
stem='A 7-month-old boy has a reducible right inguinal hernia that appears when he cries. He also has a soft 1-cm umbilical hernia. His mother notes that his older sister’s navel bulge closed by itself, and his grandmother advises waiting for both to resolve. Examination shows no tenderness, and he is thriving. What is the most appropriate advice?',
opts=['Observe both hernias until four to five years of age',
      'Repair both hernias together under one anesthetic now',
      'Arrange early groin repair and observe the navel',
      'Request groin ultrasound before deciding on surgery',
      'Reassess at age two, as most such swellings resolve'],
interp='ทารก 7 เดือนมีสอง hernia: <b>inguinal (reducible)</b> + <b>umbilical 1 cm</b> ข้อมูลล่อคือประสบการณ์ของพี่สาวและคำแนะนำให้รอทั้งคู่ → ถามคำแนะนำ ต้องแยก natural history: สะดือปิดเองได้ ขาหนีบไม่ปิดเอง',
why='สอง hernia นี้<b>ธรรมชาติต่างกันคนละขั้ว</b>: <b>umbilical hernia</b> เกิดจาก umbilical ring ยังปิดไม่สนิท ส่วนใหญ่<b>ปิดเองภายใน 3–5 ปี</b> incarceration พบน้อยมาก จึงเฝ้าดูได้ ผ่าเมื่อยังอยู่หลังอายุ 4–5 ปี มีอาการ หรือ fascial defect &gt;1.5 cm — ส่วน <b>inguinal hernia</b> เกิดจาก PPV ที่ไส้ลงได้แล้ว <b>ไม่ปิดเอง</b> และ incarceration สูงที่สุดในขวบปีแรก จึงต้อง<b>นัดผ่า elective เร็ว</b> (~2–4 สัปดาห์) · ประสบการณ์ของพี่สาวถูกต้องสำหรับสะดือ แต่เอามาใช้กับขาหนีบไม่ได้ · defect สะดือ 1 cm ในทารก 7 เดือนยังไม่เข้าเกณฑ์ผ่า จึงไม่ต้องผ่าพร้อมกัน (การผ่าพร้อมกันเหมาะเมื่อสะดือเข้าเกณฑ์แล้ว) · วินิจฉัย inguinal hernia จาก Hx + PE พอ ไม่ต้อง US · สไลด์หน้า 9 ลายมือ 79 <b>"กลัว complication"</b> ขณะที่หน้า 41 ลายมือ 79 จัด hydrocele/ umbilical hernia เป็น <b>"} advice (ไม่รีบ)"</b>',
wrong={
'A':'การรอถึงอายุ 4–5 ปีเป็นเกณฑ์ของ umbilical hernia เท่านั้น เพราะ umbilical ring ปิดเองได้ — inguinal hernia ที่ไส้ลงได้แล้วไม่ปิดเอง และรอนานยิ่งเสี่ยง incarceration · ไม่มีสถานการณ์ใดที่เด็กมี inguinal hernia ที่ไส้ลงได้แล้วควรเฝ้าดูถึงอายุ 4–5 ปี เพราะ PPV ที่กว้างพอให้ไส้ผ่านไม่ obliterate เองและความเสี่ยง incarceration สะสมตลอดเวลาที่รอ',
'B':'ผ่าทั้งสองตำแหน่งในการดมยาครั้งเดียวสมเหตุผลเมื่อ<b>ทั้งคู่</b>เข้าเกณฑ์ผ่าตัด — สะดือ 1 cm ในทารก 7 เดือนยังมีโอกาสปิดเองสูง ผ่าตอนนี้จึงเกินจำเป็น · จะถูกถ้าเด็กชาย 5 ปีมี reducible inguinal hernia ร่วมกับ umbilical hernia ที่ยังไม่ปิดและ fascial defect 2 cm',
'D':'US ขาหนีบไม่จำเป็นเมื่อประวัติและตรวจร่างกายเห็นก้อนดันกลับได้ชัด เพราะผลไม่เปลี่ยนการตัดสินใจผ่า · จะถูกถ้าเด็กชาย 3 ปีมีประวัติก้อนขาหนีบไม่ชัด ผู้ปกครองไม่มีรูปถ่าย ตรวจหลายครั้งไม่พบก้อน และ silk glove sign ไม่ชัด จึงใช้ US หา PPV ก่อนตัดสินใจผ่า',
'E':'รอดูถึงอายุ 2 ปีเพราะส่วนใหญ่หายเองเป็นธรรมชาติของ congenital hydrocele ที่ส่วนใหญ่หายภายใน 1–2 ปี ไม่ใช่ inguinal hernia · จะถูกถ้าทารกชาย 7 เดือนมีถุงอัณฑะขวาบวมใสขนาดคงที่ ส่องไฟผ่าน คลำขอบบนได้ ไม่มีอาการ'},
trap='ข้อมูลล่อ 3 ชั้น: สะดือพี่หายเอง · ยายให้รอ · มีสะดือจุ่นร่วม → ชวนให้รอทั้งคู่หรือผ่าทั้งคู่ — ให้แยกทีละตำแหน่ง: <b>ขาหนีบ = ไม่หายเอง ผ่าเร็ว · สะดือ = หายเองได้ รอ 4–5 ปี</b>',
summary=['คนละโรค คนละธรรมชาติ: inguinal hernia ไม่ปิดเอง → elective repair เร็ว · umbilical hernia ปิดเองส่วนใหญ่ใน 3–5 ปี → เฝ้าดู',
 'เกณฑ์ผ่า umbilical hernia: ยังอยู่หลังอายุ 4–5 ปี · มีอาการ/ incarceration · fascial defect &gt;1.5 cm',
 'Inguinal hernia เด็ก: incarceration สูงสุดขวบปีแรก · reducible → ผ่าใน ~2–4 สัปดาห์',
 'ผ่าพร้อมกันได้เมื่อทั้งสองเข้าเกณฑ์ผ่าตัด',
 'Hydrocele ทารก: ส่วนใหญ่หายใน 1–2 ปี (เฝ้าดู q3–6 เดือน)',
 'สไลด์หน้า 41: "Some common conditions can be managed expectedly – Hydrocele – Umbilical hernia" · ลายมือ 79 "} advice (ไม่รีบ)"'],
opinion='เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 41 แยกชัดว่า hydrocele และ umbilical hernia "managed expectedly" ส่วน incarcerated hernia อยู่ในกลุ่ม urgent และลายมือ 79 หน้า 9 ให้ reducible hernia ผ่าใน 2–4 สัปดาห์ · Holcomb 7e และ AAP Clinical Report 2023 สอดคล้องกัน · สไลด์ใช้คำว่า "expectedly" ซึ่งน่าจะหมายถึง expectantly (เฝ้าดู) ความหมายไม่เปลี่ยน',
mnemonic='<b>‘สะดือรอได้ ขาหนีบรอไม่ได้’</b>',
guide=G_IH + '; Holcomb and Ashcraft’s Pediatric Surgery 7th ed. (2020) — Umbilical and other abdominal wall hernias',
variants=['เด็ก 6 ปี umbilical hernia defect 1 cm ยังไม่ปิด ไม่มีอาการ → เข้าเกณฑ์ผ่า (เกินอายุ 4–5 ปี)',
 'ทารก 4 เดือน umbilical hernia ดันกลับได้ แม่อยากเอาเหรียญกดสะดือ → ไม่แนะนำ strapping เพราะไม่ช่วยปิดและทำผิวหนังอักเสบ',
 'ทารกชาย 7 เดือน hernia ขาหนีบซ้ายร่วม hydrocele ขวาขนาดคงที่ → ผ่าเฉพาะขาหนีบซ้าย ส่วน hydrocele ขวาเฝ้าดู',
 'เด็กหญิง 2 ปี ก้อนแข็งเหนือสะดือแนวกลางท้อง เจ็บเป็นครั้งคราว → epigastric hernia ไม่ปิดเอง นัดผ่า'])

# ---------------- 16 ----------------
mk(Q, 16, [9, 41],
stem='A 9-month-old boy is brought 4 hours after his known right inguinal hernia became firm and would not go back in. He is irritable but consolable, has not vomited, and is afebrile with normal vital signs. The groin swelling is tense and mildly tender, the overlying skin is normal in color, and the abdomen is soft and not distended. What is the most appropriate next step?',
opts=['Emergency groin exploration without any attempt at reduction',
      'Sedation and manual reduction, then repair within one to two days',
      'Groin ultrasound to confirm the sac contents before intervening',
      'Discharge with elective repair scheduled in two to four weeks',
      'Intravenous fluids and nasogastric decompression with serial examinations'],
interp='ทารก 9 เดือน hernia ขาหนีบดันไม่กลับมา 4 ชม. = <b>incarcerated</b> แต่ไม่อาเจียน ไม่มีไข้ ผิวสีปกติ ท้องไม่อืด = <b>ยังไม่มี sign strangulation</b> → ถาม initial management ต้องรู้ลำดับ: sedation + manual reduction ก่อน แล้วผ่าเมื่อบวมยุบ',
why='Incarcerated hernia ในเด็กแยกด้วยคำถามเดียวคือ<b>มี sign strangulation หรือไม่</b> (ผิวแดงคล้ำ/ บวมแดง ไข้ อาเจียนเขียว ท้องอืด peritonitis เลือดออกทางทวาร shock) · ถ้า<b>ไม่มี</b> → ให้ analgesia/ <b>sedation</b> จัดท่าศีรษะต่ำเล็กน้อย แล้วทำ <b>manual reduction (taxis)</b> แบบสองมือ: มือหนึ่งประคองคอถุงที่ external ring ให้ตรง อีกมือบีบไล่ของในถุงขึ้นช้า ๆ ต่อเนื่อง ไม่ใช้แรงกระแทก ส่วนใหญ่สำเร็จ · หลังลดได้ให้นอนสังเกตอาการ (ระวัง peritonitis จากลำไส้ที่ขาดเลือดแต่ถูกดันกลับ) แล้ว<b>ผ่า herniotomy ใน 24–48 ชม.</b> เมื่อถุงและ cord ยุบบวม เนื้อเยื่อไม่เปื่อย ผ่าง่ายและปลอดภัยขึ้น — ไม่ปล่อยกลับไปรอหลายสัปดาห์เพราะ incarcerate ซ้ำได้ · ลดไม่สำเร็จหรือมี sign strangulation → <b>ผ่าฉุกเฉิน</b> · ภาวะแทรกซ้อนที่ต้องเฝ้าคือลำไส้ขาดเลือดและอัณฑะขาดเลือดจาก cord ถูกกด · สไลด์หน้า 41 <b>"Early recognition of urgent conditions and knowing the initial management – Incarcerated hernia"</b>',
wrong={
'A':'ผ่าทันทีโดยไม่ลองลดเป็นแนวทางเมื่อมี <b>sign strangulation</b> หรือ peritonitis เพราะการดันลำไส้ที่ตายแล้วกลับท้องอันตราย — ในโจทย์ยังไม่มี sign เหล่านี้ การลดก่อนแล้วผ่าแบบไม่บวมปลอดภัยกว่า · จะถูกถ้าทารกชาย 6 เดือนก้อนขาหนีบดันไม่กลับ 18 ชม. ผิวเหนือก้อนแดงคล้ำ มีไข้ อาเจียนเขียว และท้องอืดกดเจ็บ',
'C':'US ไม่จำเป็นก่อนลดเมื่อวินิจฉัย incarcerated hernia ได้จากประวัติ hernia เดิมและตรวจร่างกาย การรอ US ทำให้ลดช้า · US มีที่ใช้เมื่อสงสัย ovary ในถุงซึ่งไม่ควรดันแรงและต้องดูเลือดเลี้ยง · จะถูกถ้าทารกหญิง 3 เดือนมีก้อนแข็งเล็กกลิ้งได้ใน labia majora ดันไม่กลับ ไม่เจ็บ และไม่ร้องกวน',
'D':'นัดผ่า elective ใน 2–4 สัปดาห์ใช้กับ hernia ที่ดันกลับง่ายและไม่เคย incarcerate — ทารกในโจทย์ยังมีของติดค้างในถุง ส่งกลับบ้านเสี่ยงลำไส้และอัณฑะขาดเลือด · จะถูกถ้าทารกชาย 3 เดือนมี hernia ขาหนีบขวาโผล่ตอนร้อง ดันกลับง่าย ไม่เจ็บ และไม่เคยติดค้าง',
'E':'NG decompression + IV fluid + ตรวจซ้ำคือ non-operative trial ของ adhesive small bowel obstruction ที่ไม่มี sign strangulation ไม่ใช่การแก้ hernia ที่ติดค้าง ซึ่งต้องลดหรือผ่าจึงจะหาย · จะถูกถ้าเด็ก 5 ปีหลังผ่าตัดไส้ติ่งแตก 2 เดือน ปวดบิด อาเจียน ท้องอืด ไม่มีไข้ ไม่มี peritonitis และไม่มี hernia'},
trap='คิดว่า hernia ติดค้าง = ผ่าทันทีเสมอแบบผู้ใหญ่ หรือกลัวทำ taxis — ในเด็ก ถ้า<b>ไม่มี sign strangulation ให้ sedation + taxis ก่อน</b> แล้วผ่าใน 24–48 ชม. ผ่าทันทีเฉพาะลดไม่ได้หรือมี strangulation',
summary=['Incarcerated hernia เด็ก ไม่มี sign strangulation → analgesia/ sedation + manual reduction (taxis) → admit สังเกต → herniotomy ใน 24–48 ชม.',
 'Sign strangulation: ผิวแดงคล้ำ · ไข้ · อาเจียนเขียว · ท้องอืด/ peritonitis · เลือดออกทางทวาร · shock → ผ่าฉุกเฉิน ห้ามดัน',
 'ลดไม่สำเร็จ → ผ่าฉุกเฉิน',
 'รอ 24–48 ชม. ให้ถุงและ cord ยุบบวม เนื้อเยื่อไม่เปื่อย — ไม่รอหลายสัปดาห์เพราะ incarcerate ซ้ำได้',
 'ภาวะแทรกซ้อน: ลำไส้ขาดเลือด · อัณฑะขาดเลือดจาก cord ถูกกด · ovary บิดในเด็กหญิง',
 'สไลด์หน้า 41 take-home: initial management ของ incarcerated hernia เป็นเรื่องที่ต้องรู้ · สไลด์หน้า 9: Complications: Incarceration, Strangulation'],
opinion='เห็นด้วยกับคำตอบ B ความมั่นใจสูง — Holcomb 7e และแนวปฏิบัติศัลยกรรมเด็กทั่วไปให้ sedation + taxis เมื่อไม่มี strangulation แล้วผ่าใน 24–48 ชม. · สไลด์ไม่ได้ลงรายละเอียดวิธีจัดการ บอกเพียงหน้า 41 ว่าต้องรู้ initial management และหน้า 9 ระบุ complication incarceration/ strangulation · ตัวเลข 24–48 ชม. เป็นแนวปฏิบัติที่ยอมรับกว้าง บางสถาบันผ่าในวันถัดไปหรือก่อนจำหน่าย',
mnemonic='<b>‘ติดแต่ไม่ตาย → นอน (sedate) – ดัน (taxis) – รอบวมยุบ – ผ่า 24–48 ชม.’</b>',
guide=G_IH + '; Sabiston Textbook of Surgery 21st ed. (2022) — Pediatric surgery',
variants=['ทารกชาย 5 เดือน incarcerated hernia 3 ชม. ให้ sedation แล้วลดไม่สำเร็จสองครั้ง → ผ่าตัดฉุกเฉิน',
 'ทารกหลังลดสำเร็จ 6 ชม. เริ่มมีไข้ ท้องอืด กดเจ็บทั่วท้อง → สงสัยลำไส้ขาดเลือดที่ถูกดันกลับ ผ่าสำรวจช่องท้อง',
 'ผ่าตัด incarcerated hernia พบอัณฑะสีคล้ำหลังคลาย cord แล้วสีดีขึ้น → เก็บอัณฑะไว้ ไม่ตัดทิ้ง และนัดติดตามขนาด'])

# ---------------- 17 ----------------
mk(Q, 17, [9],
stem='A 6-year-old boy has a reducible right indirect inguinal hernia confirmed on examination. His father, who recently underwent mesh repair of his own inguinal hernia, asks for the same stronger repair with mesh to prevent recurrence. The surgeon plans an open approach. Which procedure is most appropriate?',
opts=['Lichtenstein tension-free onlay mesh repair',
      'Shouldice multilayer repair of the posterior wall',
      'McVay repair of the floor to Cooper ligament',
      'Totally extraperitoneal preperitoneal mesh repair',
      'Herniotomy with high ligation of the sac'],
interp='เด็ก 6 ปี indirect inguinal hernia ดันกลับได้ พ่อขอ mesh แบบที่ตัวเองผ่า (ข้อมูลล่อ) ศัลยแพทย์เลือก open → ถามหัตถการที่เหมาะ ต้องรู้ว่า hernia เด็กเป็น <b>PPV</b> ผนังหลังปกติ จึงทำแค่ <b>herniotomy</b>',
why='Hernia เด็กเป็น <b>congenital</b>: ปัญหาคือ<b>ถุง PPV ค้าง</b> ส่วน <b>posterior wall (transversalis fascia) ยังแข็งแรงปกติ</b> — ต่างจากผู้ใหญ่ที่เป็นการเสื่อมของผนัง (acquired) จึงต้องเสริม floor ด้วย mesh หรือ tissue repair · การรักษาเด็กจึงเป็น <b>herniotomy</b>: เปิด inguinal canal แยกถุงออกจาก vas และ vessels แล้ว<b>ผูกตัดถุงที่ระดับ deep ring (high ligation)</b> จบ ไม่ต้องซ่อม floor · recurrence หลัง herniotomy ต่ำ (~1%) · การใส่ mesh ในเด็กไม่เพิ่มประโยชน์แต่เพิ่มความเสี่ยง: พังผืดรัด vas (ส่งผลต่อ fertility) cord ถูกรั้ง ติดเชื้อ ปวดเรื้อรัง และผนังที่ยังโตไม่เต็มที่ · tissue repair แบบผู้ใหญ่ (Shouldice/ Bassini/ McVay) ก็ไม่จำเป็นเพราะ floor ไม่ได้เสีย · ข้อยกเว้นในวัยรุ่นที่ deep ring กว้างมากอาจเย็บ deep ring ให้แคบลงเพิ่ม (Marcy) · สไลด์หน้า 9 ลายมือ 79 <b>"(ไม่เหมือน adult-herniorrhaphy)"</b>',
wrong={
'A':'Lichtenstein คือการเย็บ mesh ทับ posterior wall แบบ tension-free เป็นมาตรฐาน open repair ของผู้ใหญ่ที่ผนังเสื่อม — เด็กมีผนังหลังปกติ mesh ไม่เพิ่มประโยชน์แต่เสี่ยงพังผืดรัด vas · จะถูกถ้าชายอายุ 58 ปีมี primary unilateral inguinal hernia ที่มีอาการ และเลือกผ่าตัดแบบเปิด',
'B':'Shouldice คือ tissue repair ที่เย็บ transversalis fascia ซ้อนหลายชั้น เป็น non-mesh repair ที่ดีที่สุดของผู้ใหญ่ — ใช้แก้ floor ที่อ่อน ไม่จำเป็นในเด็กที่ floor ปกติ · จะถูกถ้าชายอายุ 40 ปีมี primary indirect inguinal hernia ข้างเดียว และปฏิเสธการใส่ mesh',
'C':'McVay เย็บ conjoint tendon/ transversalis เข้ากับ Cooper ligament ซ่อมได้ทั้ง inguinal floor และปิด femoral canal ใช้เมื่อเลี่ยง mesh เช่นแผลปนเปื้อน — ไม่ใช่การรักษา PPV ในเด็ก · จะถูกถ้าหญิงอายุ 72 ปีมี strangulated femoral hernia ต้องตัดต่อลำไส้ในแผลเดียวกันจึงเลี่ยง mesh',
'D':'TEP เป็นการส่องกล้องวาง mesh ใน preperitoneal space ของผู้ใหญ่ เหมาะกับ bilateral หรือ recurrent หลัง open repair — ในเด็กการส่องกล้องที่ใช้คือปิด deep ring ด้วยไหม (LPEC/ purse-string) ไม่ใช่ mesh · จะถูกถ้าชายอายุ 50 ปีมี inguinal hernia สองข้างที่มีอาการและแข็งแรงพอดมยาสลบ'},
trap='เชื่อว่า mesh = แข็งแรงกว่าเสมอ (ความเชื่อของผู้ปกครองที่ผ่าเอง) — ให้ถามว่า "พยาธิสภาพอยู่ที่ไหน": เด็กอยู่ที่<b>ถุง</b> (PPV) ผู้ใหญ่อยู่ที่<b>ผนัง</b> → เด็กผูกถุงพอ',
summary=['Hernia เด็ก = PPV · floor ปกติ → herniotomy (high ligation ที่ deep ring) ไม่ต้อง mesh/ tissue repair',
 'Mesh ในเด็ก: เสี่ยงพังผืดรัด vas (fertility) · cord ถูกรั้ง · ติดเชื้อ · ปวดเรื้อรัง · ไม่ลด recurrence',
 'Recurrence หลัง herniotomy ต่ำ ~1%',
 'ผู้ใหญ่: Lichtenstein (open mesh) · TEP/ TAPP (bilateral, recurrent, หญิง) · Shouldice (non-mesh ที่ดีที่สุด) · McVay (femoral/ ปนเปื้อน)',
 'วัยรุ่นที่ deep ring กว้าง → herniotomy + เย็บ deep ring แคบลง (Marcy)',
 'สไลด์หน้า 9 ลายมือ 79: "ผูกตัดถุง patent ออก" · "(ไม่เหมือน adult-herniorrhaphy)" · ลายมือ 78: "ไปผูกตัดถุง processus vaginalis"'],
opinion='เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 9 ระบุ Open – Herniotomy และลายมือทั้งสองไฟล์ตรงกันว่าผูกตัดถุงอย่างเดียว ไม่เหมือน adult herniorrhaphy · Holcomb 7e และ AAP Clinical Report 2023 ใช้ open high ligation หรือ laparoscopic closure เป็นมาตรฐาน ไม่มีที่ใช้ของ mesh ในเด็กเล็ก · ส่วนผู้ใหญ่ตาม HerniaSurge 2018 ใช้ mesh เป็นหลัก — ความต่างนี้คือหัวใจของข้อ',
mnemonic='<b>‘เด็กผูกถุง ผู้ใหญ่ซ่อมผนัง’</b>',
guide=G_IH + '; HerniaSurge Group. International guidelines for groin hernia management. Hernia 2018;22:1–165',
variants=['วัยรุ่นชาย 16 ปี indirect hernia ผ่าตัดพบ deep ring กว้างมาก → herniotomy + เย็บ deep ring ให้แคบลง (Marcy repair)',
 'เด็กชาย 4 ปี hernia ร่วมกับอัณฑะข้างเดียวกันค้างที่ขาหนีบ → orchidopexy พร้อมผูกถุง PPV ในการผ่าตัดเดียว',
 'ผ่าตัด herniotomy เด็กชาย 2 ปี พบ vas deferens ติดผนังถุง → เลาะถุงออกจาก vas อย่างระวัง ห้ามจับ vas ด้วย forceps',
 'หญิงอายุ 45 ปี inguinal hernia ข้างเดียว → พิจารณา laparo-endoscopic mesh repair เพราะเสี่ยงมี femoral hernia ร่วม'])

# ---------------- 18 ----------------
mk(Q, 18, [9, 10],
stem='A 2-year-old boy undergoes open repair of an indirect inguinal hernia. Which step is essential?',
opts=['Reinforcing the inguinal floor with mesh',
      'Narrowing the deep ring with transversalis sutures',
      'Repairing the posterior wall at Hesselbach triangle',
      'Closing the femoral canal against Cooper ligament',
      'Ligating the sac at the level of the deep ring'],
interp='เด็กชาย 2 ปี ผ่าตัดเปิด indirect inguinal hernia → ถามขั้นตอนที่ขาดไม่ได้ ต้องรู้ว่า herniotomy แก้ที่ PPV จึงหัวใจคือ<b>ผูกถุงให้สูงถึงระดับ deep ring</b> (high ligation) ไม่ใช่ซ่อมผนัง',
why='Herniotomy มีเป้าหมายเดียวคือ<b>ปิด PPV ที่จุดสูงสุด</b>: ลงแผลตามรอยพับผิวหนังขาหนีบ (ทารกเล็ก external ring เกือบทับ deep ring อาจไม่ต้องเปิด external oblique) → หา cord แล้ว<b>แยกถุงซึ่งอยู่ด้าน anteromedial ออกจาก vas และ testicular vessels อย่างนุ่มนวล</b> (ไม่จับ vas ด้วย forceps) → เปิดดูของในถุง → บิดถุงแล้วเย็บผูก <b>transfix ที่คอถุงระดับ deep ring</b> (สังเกตจาก preperitoneal fat) → ตัดถุงส่วนเกิน · ถ้าผูกต่ำกว่า deep ring จะเหลือ diverticulum → <b>recurrence</b> · ปลายล่างของถุงเปิดทิ้งไว้ (ไม่ต้องลอกออกจากอัณฑะ) และดึงอัณฑะกลับลงถุงทุกครั้งกันอัณฑะค้างขึ้นสูงจากแผล · ไม่ต้องซ่อม floor หรือใส่ mesh เพราะผนังหลังของเด็กปกติ · ภาวะแทรกซ้อนสำคัญ: บาดเจ็บ vas, testicular atrophy, iatrogenic ascent, recurrence (~1%) · สไลด์หน้า 9 ลายมือ 78 <b>"ไปผูกตัดถุง processus vaginalis"</b> และหน้า 10 ลายมือ 79 ชี้ตำแหน่ง <b>"deep ring"</b>',
wrong={
'A':'เสริม floor ด้วย mesh คือ Lichtenstein ของผู้ใหญ่ที่ผนังหลังเสื่อม — เด็กผนังปกติ mesh ไม่จำเป็นและเสี่ยงพังผืดรัด vas · จะถูกถ้าชายอายุ 65 ปีมี direct inguinal hernia ข้างเดียวที่มีอาการ และผ่าตัดแบบเปิด',
'B':'เย็บ transversalis ให้ deep ring แคบลง (Marcy repair) ใช้เพิ่มจาก high ligation เมื่อ deep ring ถูกถ่างกว้างมากในวัยรุ่น/ ผู้ใหญ่ตอนต้น — ในเด็ก 2 ปี ring ไม่ได้กว้างผิดปกติ ผูกถุงอย่างเดียวพอ · จะถูกถ้าวัยรุ่นชาย 16 ปีมี indirect hernia มานาน ผ่าตัดพบ deep ring กว้างจนสอดได้สองนิ้ว',
'C':'ซ่อม posterior wall ที่ Hesselbach triangle เป็นการรักษา direct hernia ซึ่งพบน้อยมากในเด็ก (มักพบหลังเคยผ่า indirect หรือมี connective tissue disorder) ไม่ใช่ indirect ที่ผ่าน deep ring · จะถูกถ้าเด็กชาย 8 ปีที่เคยทำ herniotomy มีก้อนโผล่ใหม่ ผ่าตัดพบ defect medial ต่อ inferior epigastric vessels โดย deep ring ปิดดี',
'D':'ปิด femoral canal กับ Cooper ligament คือการซ่อม femoral hernia ซึ่งพบน้อยในเด็กและมักวินิจฉัยผิดเป็น indirect ก่อน ก้อนอยู่ใต้ inguinal ligament medial ต่อ femoral vein · จะถูกถ้าเด็กหญิง 7 ปีที่ก้อนกลับมาหลัง herniotomy ตรวจพบก้อนใต้ inguinal ligament ชิด femoral vein'},
trap='เห็นคำว่า repair แล้วนึกถึงการ "เสริม/ ซ่อมผนัง" แบบผู้ใหญ่ — hernia เด็กไม่มีผนังเสีย หัวใจคือ<b>ผูกถุงให้สูงถึง deep ring</b> ผูกต่ำ = recurrence',
summary=['Herniotomy = แยกถุงจาก vas/ vessels → high ligation ที่คอถุงระดับ deep ring → ตัดถุง',
 'ผูกต่ำกว่า deep ring → เหลือ diverticulum → recurrence',
 'ปลายล่างของถุงเปิดทิ้ง · ดึงอัณฑะกลับลงถุงทุกครั้ง (กัน iatrogenic ascent)',
 'ไม่ซ่อม floor/ ไม่ใส่ mesh · Marcy (เย็บ ring แคบ) เฉพาะวัยรุ่นที่ ring กว้าง',
 'Direct/ femoral hernia ในเด็กพบน้อย มักพบเมื่อก้อนกลับมาหลัง herniotomy',
 'สไลด์หน้า 9 ลายมือ 79: "ผูกตัดถุง patent ออก" · ลายมือ 78: "ไปผูกตัดถุง processus vaginalis"'],
opinion='เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 9 ระบุ Open – Herniotomy และลายมือทั้งสองไฟล์ให้ความหมายเดียวกันว่าผูกตัดถุง processus vaginalis ส่วนหน้า 10 ชี้ deep ring ซึ่งเป็นระดับที่ต้องผูก · Holcomb 7e เน้น high ligation เป็นขั้นตอนหลัก · สไลด์ไม่ได้เขียนคำว่า high ligation ตรง ๆ ลายมือ 79 มีคำว่า high แต่ส่วนต่อไปอ่านไม่ออก จึงไม่ใช้เป็นจุดตัดสิน',
mnemonic='<b>‘High & tight — ผูกถุงให้ถึง deep ring’</b>',
guide=G_IH,
variants=['ระหว่าง herniotomy ทารกหญิง 3 เดือน พบ ovary และท่อนำไข่ติดผนังถุง (sliding hernia) → ดันกลับแล้วเย็บปิดคอถุงแบบ purse-string โดยไม่ตัดผนังส่วนที่มีอวัยวะ',
 'หลัง herniotomy 6 เดือน อัณฑะข้างเดียวกันอยู่สูงในขาหนีบ → iatrogenic ascent ทำ orchidopexy',
 'เด็กชาย 3 ปี hernia กลับเป็นซ้ำหลัง herniotomy ผ่าตัดพบถุงเหลือเหนือรอยผูกเดิม → ผูกถุงใหม่ให้สูงถึง deep ring'])

# ---------------- 19 ----------------
mk(Q, 19, [9, 10],
stem='A 3-year-old boy with a reducible right inguinal hernia and no previous groin surgery is scheduled for repair. His parents ask what laparoscopic percutaneous extracorporeal closure offers compared with open herniotomy. What is the main advantage of this approach for him?',
opts=['Can be done under local anesthesia alone',
      'Avoids dissection through a previously operated groin',
      'Eliminates any risk of testicular complications',
      'Inspection of the contralateral internal ring',
      'Localization and orchidopexy of an intra-abdominal testis'],
interp='เด็กชาย 3 ปี hernia ขวา ยังไม่เคยผ่าขาหนีบ วางแผน LPEC → ถามข้อดีหลักของการส่องกล้องเทียบ open herniotomy สำหรับเด็กในโจทย์ ต้องรู้ว่าการมองจากในท้อง<b>เห็น deep ring ทั้งสองข้าง</b>',
why='LPEC คือการส่องกล้องผ่านสะดือแล้ว<b>สอดเข็มผ่านผิวหนัง</b>ร้อยไหมอ้อมรอบ deep ring ในชั้นนอก peritoneum (เลี่ยง vas และ vessels) แล้ว<b>ผูกปมนอกช่องท้องใต้ผิวหนัง</b> = high ligation ของ PPV จากด้านใน · ข้อดีที่โดดเด่นที่สุดคือ<b>มองเห็น internal ring ข้างตรงข้าม</b>ได้ทันที — พบ contralateral PPV ได้บ่อยในเด็กที่มีอาการข้างเดียว และปิดได้ในการดมยาครั้งเดียว ลดโอกาส <b>metachronous contralateral hernia</b> ที่รายงานราว 5–15% หลังผ่าเปิดข้างเดียว (สูงกว่าในทารก) · ข้อดีอื่น: แผลเล็ก ไม่ต้องเลาะ cord โดยตรง เหมาะกับ recurrent hernia และเห็น direct/ femoral hernia ที่ไม่คาดคิด · recurrence ใกล้เคียง open ในมือผู้ชำนาญ · ข้อจำกัด: ต้อง GA + pneumoperitoneum · AAP 2023 ยังไม่มีหลักฐานพอให้ปิด contralateral PPV ที่ไม่มีอาการทุกราย ให้ตัดสินร่วมกับครอบครัวก่อนผ่าตัด · สไลด์หน้า 9 ลายมือ 79 <b>"laparo ข้อดี → เห็น 2 ข้าง//"</b>',
wrong={
'A':'การส่องกล้องในเด็กต้อง<b>ดมยาสลบ</b>เพราะต้องเป่าลมเข้าช่องท้อง (pneumoperitoneum) — local anesthesia อย่างเดียวเป็นข้อดีของ open repair ในผู้ใหญ่ · จะถูกถ้าชายอายุ 82 ปีมีโรคหัวใจรุนแรงและ inguinal hernia ที่มีอาการ ผ่าตัดแบบเปิดด้วย Lichtenstein',
'B':'เลี่ยงการเลาะผ่านพังผืดจากแผลเดิมเป็นข้อดีจริงของ laparoscopy แต่ใช้เฉพาะเด็กที่เคยผ่าขาหนีบมาก่อน — เด็กในโจทย์ไม่เคยผ่า · จะถูกถ้าเด็กชาย 4 ปีมี inguinal hernia กลับเป็นซ้ำหลังเคยทำ open herniotomy ข้างเดียวกัน',
'C':'ไม่มีวิธีใดตัดความเสี่ยงต่ออัณฑะได้ทั้งหมด — laparoscopy ลดการจับ cord แต่ยังเกิด testicular atrophy, iatrogenic ascent หรือเข็มแทงโดน vessels ได้แม้พบน้อย · ไม่มีสถานการณ์ใดที่การผ่าตัด hernia แบบใดก็ตามปราศจากความเสี่ยงต่ออัณฑะทั้งหมด เพราะทุกวิธีต้องปิดถุงที่อยู่ชิด vas และ testicular vessels',
'E':'หาและดึงอัณฑะในช่องท้องลงถุงเป็นบทบาทของ diagnostic laparoscopy ใน non-palpable testis ไม่เกี่ยวกับเด็กในโจทย์ที่อัณฑะไม่ได้มีปัญหา · จะถูกถ้าเด็กชาย 1 ปีคลำอัณฑะซ้ายไม่ได้ทั้งในถุงอัณฑะและขาหนีบภายใต้การดมยา'},
trap='ข้อดีที่ "ฟังดูดี" แต่ไม่จริงหรือไม่เกี่ยวกับเด็กในโจทย์ (ไม่มีความเสี่ยงเลย, ใช้ local ได้, เคยผ่ามาก่อน) — ให้ยึดสิ่งที่กล้องทำได้แต่แผลเปิดข้างเดียวทำไม่ได้: <b>มองเห็นอีกข้าง</b>',
summary=['ข้อดีหลักของ laparoscopic repair: เห็น contralateral internal ring → ปิด PPV อีกข้างในการดมยาครั้งเดียว',
 'Metachronous contralateral hernia หลัง open ข้างเดียว ราว 5–15% (สูงในทารก)',
 'LPEC = เข็มผ่านผิวหนังร้อยไหมรอบ deep ring นอก peritoneum ผูกปมใต้ผิวหนัง (extracorporeal) · intracorporeal = เย็บ purse-string/ N-shaped ในท้อง',
 'ข้อดีอื่น: แผลเล็ก · ไม่เลาะ cord โดยตรง · ดีใน recurrent · เห็น direct/ femoral ที่ไม่คาดคิด',
 'ข้อจำกัด: ต้อง GA + pneumoperitoneum · recurrence ใกล้เคียง open',
 'AAP 2023: ปิด contralateral PPV ที่ไม่มีอาการ — หลักฐานไม่พอ ตัดสินร่วมกับครอบครัว',
 'สไลด์หน้า 9 ลายมือ 79: "bilateral hernia" · "laparo ข้อดี → เห็น 2 ข้าง//" · หน้า 10 ลายมือ 79: "Extracorporeal"'],
opinion='เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ลายมือ 79 สไลด์หน้า 9 เขียนตรงว่า laparo ข้อดีคือเห็น 2 ข้าง และ AAP Clinical Report 2023 ระบุว่า laparoscopic repair อย่างน้อยได้ผลเท่า open high ligation · จุดที่ควรรู้เพิ่ม: เห็น contralateral PPV ไม่ได้แปลว่าต้องปิดทุกราย เพราะ PPV ส่วนใหญ่ไม่กลายเป็น hernia AAP 2023 ให้คุยกับครอบครัวก่อนผ่าตัด',
mnemonic='<b>‘Lap = Look both sides’</b>',
guide=G_IH + '; Takehara H, et al. Laparoscopic percutaneous extraperitoneal closure for inguinal hernia in children. J Pediatr Surg 2006;41:1999–2003',
variants=['ทารกชาย 2 เดือนมี hernia ขวา ครอบครัวกังวลเรื่องดมยาซ้ำ → เลือกส่องกล้องเพื่อตรวจและปิดข้างซ้ายในคราวเดียวหลังคุยข้อดีข้อเสีย',
 'เด็กหญิง 5 ปี hernia สองข้าง → laparoscopic repair ปิดได้ทั้งสองข้างผ่านแผลเดียวกัน',
 'ระหว่าง LPEC เด็กชาย 3 ปีพบ defect medial ต่อ inferior epigastric vessels โดย deep ring ปิดดี → direct hernia ที่ไม่คาดคิด ต้องซ่อม posterior wall'])

# ---------------- 20 ----------------
mk(Q, 20, [9, 10, 11],
stem='A 4-year-old girl undergoes laparoscopic repair of a right inguinal hernia. Through the umbilical camera, the surgeon passes a suture around the peritoneal margin of the open internal ring using only intra-abdominal instruments, then ties the knot inside the abdomen so the opening closes like a drawstring. Which technique is being performed?',
opts=['Intracorporeal purse-string closure',
      'Laparoscopic percutaneous extracorporeal closure',
      'Totally extraperitoneal mesh repair',
      'Transabdominal preperitoneal mesh repair',
      'Open herniotomy with high ligation'],
interp='เด็กหญิง 4 ปี ส่องกล้องซ่อม hernia เย็บไหมรอบขอบ peritoneum ของ internal ring ด้วยเครื่องมือในท้องทั้งหมด <b>ผูกปมในท้อง</b> ให้รูรูดปิดแบบหูรูดถุง → ถามชื่อเทคนิค ต้องแยก intracorporeal กับ extracorporeal (LPEC) จากตำแหน่งผูกปม',
why='การส่องกล้องซ่อม hernia เด็กมีสองกลุ่มใหญ่ ทั้งคู่ไม่ใช้ mesh แต่<b>ปิด PPV ที่ deep ring</b> เหมือน high ligation: <b>(1) intracorporeal suture</b> — เย็บด้วย needle holder ในช่องท้องทั้งหมด ร้อยไหมเป็นวงรอบขอบรู (<b>purse-string</b>) หรือเป็นรูป N/ Z แล้ว<b>ผูกปมในท้อง</b> · <b>(2) extracorporeal/ percutaneous</b> เช่น <b>LPEC</b> — สอดเข็มผ่านผิวหนังร้อยไหมรอบ ring นอก peritoneum แล้ว<b>ผูกปมนอกช่องท้องใต้ผิวหนัง</b> · ตัวแยกคือ<b>ไหมผ่านผิวหนังหรือไม่ และผูกปมที่ไหน</b> · ในเด็กหญิงไม่มี vas และ vessels ที่ deep ring จึงเย็บรอบได้เต็มวง (เด็กชายต้องเลี่ยง vas/ vessels ที่ขอบล่าง) · TEP/ TAPP เป็นเทคนิคผู้ใหญ่ที่วาง mesh · สไลด์หน้า 9 <b>"Intracorporeal suture – purse string, N"</b> และหน้า 11 ลายมือ 78 <b>"เย็บจากด้านใน"</b>',
wrong={
'B':'LPEC ใช้เข็มพิเศษสอดผ่านผิวหนังเหนือ deep ring ภายใต้กล้อง ร้อยไหมอ้อมรอบ ring ในชั้นนอก peritoneum แล้ว<b>ผูกปมนอกช่องท้องใต้ผิวหนัง</b> ต่างจากโจทย์ที่ใช้เครื่องมือในท้องและผูกปมในท้อง · จะถูกถ้าเด็กชาย 3 ปีที่ศัลยแพทย์สอดเข็มผ่านผิวหนังขาหนีบ ร้อยไหมรอบ deep ring นอก peritoneum แล้วผูกปมใต้ผิวหนังนอกช่องท้อง',
'C':'TEP เป็นการส่องกล้องใน preperitoneal space โดย<b>ไม่เข้าช่องท้อง</b> แล้ววาง mesh คลุม myopectineal orifice ใช้ในผู้ใหญ่ ไม่ได้เย็บรอบ internal ring จากในท้อง · จะถูกถ้าชายอายุ 52 ปีมี inguinal hernia สองข้าง ศัลยแพทย์ขยาย preperitoneal space ด้วย balloon แล้ววาง mesh โดยไม่เข้าช่องท้อง',
'D':'TAPP เข้าช่องท้องเหมือนโจทย์ แต่เปิด peritoneal flap แล้ว<b>วาง mesh</b> ใน preperitoneal space ก่อนเย็บ flap ปิด เป็นเทคนิคผู้ใหญ่ ไม่ใช่การรูดปิดรูด้วยไหมอย่างเดียว · จะถูกถ้าหญิงอายุ 45 ปีมี inguinal hernia ส่องกล้องผ่านช่องท้อง เปิด peritoneum เหนือ deep ring วาง mesh แล้วเย็บปิด peritoneum',
'E':'Open herniotomy ลงแผลที่ขาหนีบ เลาะถุงจากด้านนอกแล้วผูกที่ระดับ deep ring ไม่ได้ใช้กล้องหรือเครื่องมือในช่องท้อง · จะถูกถ้าเด็กชาย 2 ปีที่ศัลยแพทย์ลงแผลตามรอยพับขาหนีบ แยกถุงออกจาก vas และ vessels แล้วผูกคอถุงที่ deep ring'},
trap='ภาพ LPEC กับ intracorporeal ดูคล้ายกันมากบนจอ (ไหมรอบ deep ring ทั้งคู่) — ตัวแยกคือ<b>ปมอยู่ที่ไหน</b>: ในท้อง = intracorporeal · ใต้ผิวหนัง (เข็มผ่านผิว) = extracorporeal/ LPEC · มี mesh = TEP/ TAPP ของผู้ใหญ่',
summary=['Intracorporeal: เย็บและผูกปมในช่องท้องทั้งหมด (purse-string, N/ Z) ปิด deep ring',
 'Extracorporeal (LPEC): เข็มผ่านผิวหนัง ร้อยไหมรอบ ring นอก peritoneum ผูกปมใต้ผิวหนัง',
 'ทั้งสองแบบ = high ligation จากด้านใน ไม่ใช้ mesh · ข้อดีร่วม: เห็นอีกข้าง',
 'TEP (ไม่เข้าช่องท้อง) และ TAPP (เข้าช่องท้อง เปิด flap) = mesh repair ของผู้ใหญ่',
 'เด็กหญิง: ไม่มี vas/ vessels ที่ ring เย็บรอบได้เต็มวง · ตรวจ ovary/ ท่อนำไข่ใน sac',
 'สไลด์หน้า 10 ลายมือ 79: "Extracorporeal" · หน้า 11 ลายมือ 79: "Intracorporeal." · ลายมือ 78: "เย็บจากด้านใน"'],
opinion='เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 9 แบ่ง MIS เป็น LPEC กับ Intracorporeal suture – purse string, N และภาพหน้า 10 กับ 11 ลายมือทั้งสองไฟล์ติดป้าย Extracorporeal กับ Intracorporeal แยกกันชัด · ลายมือ 78 หน้า 11 สะกด "intracoporeal" ตกตัว r ความหมายไม่เปลี่ยน · ตาม Holcomb 7e ทั้งสองเทคนิคได้ผลใกล้เคียงกัน การเลือกขึ้นกับความถนัดของศัลยแพทย์',
mnemonic='<b>‘ปมใน = Intra · ปมใต้ผิว = Extra (LPEC) · มี mesh = ผู้ใหญ่’</b>',
guide=G_IH + '; Takehara H, et al. J Pediatr Surg 2006;41:1999–2003 (LPEC)',
variants=['เด็กหญิงอายุ 3 ปี hernia สองข้าง ระหว่างส่องกล้องเห็นรังไข่อยู่ใกล้รูข้างขวา → ดันกลับแล้วปิดรูทั้งสองข้างในการดมยาครั้งเดียว',
 'เด็กหญิงลักษณะภายนอกปกติ hernia สองข้าง ส่องกล้องไม่พบมดลูก gonad อยู่ที่ deep ring → สงสัย complete androgen insensitivity ส่ง karyotype',
 'เด็กชาย 2 ปี LPEC ข้างขวา ศัลยแพทย์ร้อยไหมเลี่ยง vas และ testicular vessels ที่ขอบล่างของ ring → ป้องกันบาดเจ็บ cord'])

save(Q, OUT)

# ===== แก้หลังตรวจอิสระ (reviewer) — ทับค่าหลัง mk =====
def _rep(n, fld, old, new, key=None):
    q = Q[str(n)]
    if key is not None:
        assert old in q[fld][key], (n, fld, key, old); q[fld][key] = q[fld][key].replace(old, new)
    elif isinstance(q[fld], list):
        hit = [i for i, s in enumerate(q[fld]) if old in s]; assert hit, (n, fld, old)
        for i in hit: q[fld][i] = q[fld][i].replace(old, new)
    else:
        assert old in q[fld], (n, fld, old); q[fld] = q[fld].replace(old, new)
def _set(n, fld, val, key=None):
    if key is not None: Q[str(n)][fld][key] = val
    else: Q[str(n)][fld] = val
# Q11 — opinion/ wrong A, C กระชับ
_set(11, 'opinion', 'เห็นด้วยกับคำตอบ B ความมั่นใจสูง — Holcomb 7e อธิบาย silk glove sign ว่าเป็นผนังถุง PPV สองชั้นเสียดสีกันขณะคลึง cord ตรงกับลายมือทั้งสองไฟล์ในสไลด์หน้า 9 · ลายมือ 79 เขียนว่า "rubbing กับ spermatic cord" ต่างจากตำราเล็กน้อย แต่หมายถึง PPV เหมือนกัน · sign นี้ขึ้นกับผู้ตรวจ AAP Clinical Report 2023 ยังวินิจฉัยจาก Hx + PE เป็นหลัก')
_set(11, 'wrong', 'น้ำใน tunica vaginalis คือ hydrocele — คลำเป็นก้อน cystic ตึง ส่องไฟผ่าน get above ได้ คือมีก้อนจริง ไม่ใช่ความรู้สึกเยื่อบางถูกันบน cord ที่ไม่มีก้อน · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึงน้ำรอบอัณฑะ เพราะ sign นี้คลำผนังถุงบน cord เหนืออัณฑะ แม้ communicating hydrocele ให้ sign บวกได้ สิ่งที่คลำก็ยังเป็นผนังถุง', key='A')
_set(11, 'wrong', 'Vas deferens ปกติคลำเป็นเส้นกลมแข็งใน cord (ลายมือ 78 กำกับ spermatic cord ว่า "แข็งๆ") vas หนาเป็นปุ่มพบใน chronic หรือ TB epididymitis ของผู้ใหญ่ ไม่ลื่นแบบผ้าไหม · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึง vas หนา เพราะ sign นี้นิยามจากผนัง PPV สองชั้นเสียดสีกัน ไม่ใช่ความแข็งของท่อ', key='C')
# Q12 — opinion/ wrong A กระชับ
_set(12, 'opinion', 'เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ก้อนตามความดันในท้อง + cord หนาลื่นข้างเดียวขณะอัณฑะอยู่ในถุง ตรงกับ PPV ตามสไลด์หน้า 9 และ Holcomb 7e · ลายมือ 79 "(เด็ก skin บาง)" อธิบายว่าทำไมคลำได้ชัดในเด็ก · AAP Clinical Report 2023: PPV ที่พบโดยบังเอิญยังไม่มีหลักฐานพอให้ปิดทุกราย แต่ผู้ป่วยในโจทย์มีก้อนชัด = hernia ที่ต้องผ่า')
_set(12, 'wrong', 'Transversalis fascia อ่อนใน Hesselbach triangle คือกลไกของ <b>direct</b> inguinal hernia แบบ acquired ของผู้ใหญ่ ก้อนโผล่ medial ต่อ inferior epigastric vessels ไม่ลงถุงอัณฑะ แทบไม่พบในเด็ก · จะถูกถ้าชายอายุ 68 ปีไอเรื้อรังจาก COPD มีก้อนกลมโผล่ตรงหัวหน่าวด้าน medial ต่อ inferior epigastric vessels เวลายืน ไม่ลงถุงอัณฑะ', key='A')
# Q13 — opinion กระชับ
_set(13, 'opinion', 'เห็นด้วยกับคำตอบ C ความมั่นใจสูง — คลำขอบบนไม่ได้ + ก้อนหายหมดได้ตามการร้อง ตรงกับลายมือ 79 สไลด์หน้า 9 และตรงข้ามเกณฑ์ hydrocele ในหน้า 16 (Holcomb 7e ใช้หลักเดียวกัน) · ข้อจำกัด: hydrocele ใหญ่ที่ยื่นเข้า canal (abdominoscrotal) ก็คลำขอบบนไม่ได้ แต่ขนาดคงที่และไม่หายหมด ต่างจากโจทย์')
# Q15 — wrong A กระชับ
_set(15, 'wrong', 'รอถึงอายุ 4–5 ปีเป็นเกณฑ์ของ umbilical hernia เท่านั้น เพราะ umbilical ring ปิดเองได้ — inguinal hernia ที่ไส้ลงได้แล้วไม่ปิดเอง ยิ่งรอยิ่งเสี่ยง incarceration · ไม่มีสถานการณ์ใดที่ควรเฝ้าดู inguinal hernia ที่ไส้ลงได้แล้วถึงอายุ 4–5 ปี เพราะ PPV ที่กว้างพอให้ไส้ผ่านไม่ปิดเอง และความเสี่ยง incarceration สะสมตลอดที่รอ', key='A')
# Q16 — opinion กระชับ
_set(16, 'opinion', 'เห็นด้วยกับคำตอบ B ความมั่นใจสูง — Holcomb 7e ให้ sedation + taxis เมื่อไม่มี strangulation แล้วผ่าใน 24–48 ชม. · สไลด์ไม่ได้ลงรายละเอียดวิธีจัดการ บอกเพียงหน้า 41 ว่าต้องรู้ initial management และหน้า 9 ระบุ Incarceration, Strangulation · 24–48 ชม. เป็นแนวปฏิบัติที่ยอมรับกว้าง บางสถาบันผ่าก่อนจำหน่ายในวันถัดไป')
# Q17 — opinion ตัดท่อนซ้ำ
_rep(17, 'opinion', ' — ความต่างนี้คือหัวใจของข้อ', '')
# Q18 — wrong C กระชับ
_rep(18, 'wrong', ' (มักพบหลังเคยผ่า indirect หรือมี connective tissue disorder)', '', key='C')
# ===== ตัดความยาว 8 ธ.ค. (เพดาน lenchk) — ทับทั้งช่อง =====
def _rr(s,pairs):
    for a,b in pairs:
        assert a in s,(a,); s=s.replace(a,b)
    return s

Q["11"]["interp"]="""เด็กชาย 3 ปี ก้อนขาหนีบเป็น ๆ หาย ๆ วันตรวจไม่มีก้อน แต่ <b>silk glove sign บวก</b> → ถามว่านิ้วคลำได้อะไร ต้องรู้ว่าคือ<b>ผนังถุง processus vaginalis ที่เปิดค้าง</b> ถูกันบน spermatic cord"""
Q["11"]["why"]=_rr(Q["11"]["why"],[("รู้สึกลื่นเหมือนถูผ้าไหมสองชั้นเข้าหากัน หรือคลำได้ cord หนากว่าอีกข้าง","ลื่นเหมือนผ้าไหมถูกัน หรือ cord หนากว่าอีกข้าง"),("ประวัติก้อนเป็น ๆ หาย ๆ ชัดตอนร้องหรือเบ่ง (intra-abdominal pressure สูง)","ประวัติก้อนเป็น ๆ หาย ๆ ตอนร้องหรือเบ่ง"),("แล้วคลึงไปมาด้านข้างเทียบกับอีกข้าง","แล้วคลึงไปมาเทียบอีกข้าง")])
Q["11"]["opinion"]="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — Holcomb 7e อธิบาย silk glove sign ว่าเป็นผนังถุง PPV สองชั้นเสียดสีกัน ตรงลายมือสไลด์หน้า 9 · ลายมือ 79 "rubbing กับ spermatic cord" ก็หมายถึง PPV · sign ขึ้นกับผู้ตรวจ วินิจฉัยหลักยังเป็น Hx + PE (AAP 2023)"""
Q["11"]["variants"]=["""เด็กชาย 4 ปี แม่เห็นก้อนขาหนีบซ้ายตอนเบ่ง ตรวจไม่เห็นก้อน แต่ cord ซ้ายหนากว่าขวา → occult indirect hernia นัด herniotomy elective""","""ทารกชาย 2 เดือน ถุงอัณฑะขวาบวมตึงใส ส่องไฟผ่าน คลำขอบบนได้ → hydrocele เฝ้าดูได้""","""เด็กชาย 3 ปี ก้อนแข็งใต้ inguinal ligament แดงเจ็บ มีแผลติดเชื้อที่เท้าข้างเดียวกัน → inguinal lymphadenitis""","""เด็กชาย 5 ปี ถุงอัณฑะว่างตอนตรวจ ดึงลงถุงได้และอยู่ได้หลังปล่อย → retractile testis ติดตามทุกปี"""]
Q["11"]["wrong"]["A"]="""น้ำใน tunica vaginalis คือ hydrocele — คลำเป็นก้อน cystic ส่องไฟผ่าน get above ได้ ไม่ใช่ความรู้สึกเยื่อถูกันบน cord · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึงน้ำรอบอัณฑะ เพราะ sign นี้คลำผนังถุงบน cord เหนืออัณฑะ"""
Q["11"]["wrong"]["C"]="""Vas deferens ปกติคลำเป็นเส้นกลมแข็งใน cord (ลายมือ 78 กำกับ spermatic cord ว่า "แข็งๆ") ไม่ลื่น · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึง vas หนา เพราะ sign นี้นิยามจากผนัง PPV สองชั้นเสียดสีกัน ไม่ใช่ความแข็งของท่อ"""
Q["11"]["wrong"]["D"]="""Retractile testis คืออัณฑะที่ cremasteric reflex ดึงขึ้นขาหนีบ ประเมินโดยดึงลงถุง ไม่ใช่การคลึง cord · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึงอัณฑะเลื่อนขึ้นลง เพราะ sign นี้ทำขณะอัณฑะอยู่ในถุงและคลำเฉพาะ cord"""
Q["11"]["wrong"]["E"]="""ต่อมน้ำเหลืองขาหนีบคลำเป็นก้อนกลมแข็งกลิ้งได้ใต้ผิวหนังแนว inguinal ligament ไม่อยู่ใน cord · ไม่มีสถานการณ์ใดที่ silk glove sign บวกหมายถึงต่อมน้ำเหลือง เพราะ sign นี้ไม่ใช่การคลำก้อน แต่เป็นผนังถุงสองชั้นเสียดสีกันบน cord"""
Q["12"]["interp"]="""เด็กชาย 2 ปี ก้อนขาหนีบขวาโผล่ตอนร้อง หายตอนหลับ วันตรวจไม่เห็นก้อน อัณฑะอยู่ในถุง แต่ cord ขวาหนาลื่นแบบผ้าไหม → ถามความผิดปกติพื้นฐาน ต้องแปล silk glove sign ว่าเป็น PPV กลไกของ indirect hernia"""
Q["12"]["why"]=_rr(Q["12"]["why"],[("ลงผ่าน deep ring ช่วงเดือนที่ 7 ปกติส่วนบนจะปิดหลังคลอดเหลือเพียง tunica vaginalis หุ้มอัณฑะ","ลงผ่าน deep ring ปกติส่วนบนจะปิดเหลือเพียง tunica vaginalis")])
Q["12"]["opinion"]="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — ก้อนตามความดันในท้อง + cord หนาลื่นข้างเดียว ตรงกับ PPV ตามสไลด์หน้า 9 และ Holcomb 7e · ลายมือ 79 "(เด็ก skin บาง)" อธิบายว่าคลำได้ชัด · AAP 2023: PPV ที่พบโดยบังเอิญไม่ต้องปิดทุกราย แต่โจทย์มีก้อนชัด = hernia ต้องผ่า"""
Q["12"]["variants"]=["""ทารกชาย 6 เดือน ถุงอัณฑะขวาเล็กตอนเช้าใหญ่ตอนเย็น ส่องไฟผ่าน → communicating hydrocele จาก PPV รูแคบ""","""เด็กหญิง 1 ปี ก้อนนุ่มที่ labia majora ขวาโผล่ตอนร้อง → indirect hernia จาก canal of Nuck ที่ไม่ปิด""","""เด็กหญิง 2 ปี hernia สองข้าง ผ่าตัดพบ gonad ลักษณะ testis ในถุง → สงสัย complete androgen insensitivity ส่ง karyotype""","""ชาย 30 ปี ก้อนขาหนีบลงถุงอัณฑะตั้งแต่เด็ก โผล่ lateral ต่อ IEV → indirect hernia จาก PPV ที่ค้างถึงวัยผู้ใหญ่"""]
Q["12"]["wrong"]["A"]="""Transversalis fascia อ่อนใน Hesselbach triangle คือกลไกของ <b>direct</b> hernia แบบ acquired ก้อนโผล่ medial ต่อ IEV ไม่ลงถุงอัณฑะ · จะถูกถ้าชาย 68 ปีไอเรื้อรังจาก COPD มีก้อนกลมโผล่ตรงหัวหน่าว medial ต่อ IEV เวลายืน ไม่ลงถุงอัณฑะ"""
Q["12"]["wrong"]["C"]="""Cremaster ดึงอัณฑะปกติขึ้นขาหนีบคือ retractile testis ถุงดูว่างเป็นครั้งคราว ไม่ทำให้มีก้อนโผล่ขณะอัณฑะอยู่ในถุง · จะถูกถ้าเด็กชาย 5 ปีที่แม่เห็นถุงอัณฑะขวาว่างตอนอาบน้ำเย็น ตรวจพบอัณฑะที่ขาหนีบ ดึงลงถุงได้และอยู่ได้หลังปล่อย"""
Q["12"]["wrong"]["D"]="""Encysted hydrocele of the cord คือ processus ส่วนกลางค้างเป็นถุงน้ำปิดหัวท้าย ขนาดคงที่ get above ได้ ไม่หายตอนหลับ · จะถูกถ้าเด็กชาย 3 ปีมีก้อนรีนุ่มขนาดคงที่เหนืออัณฑะ แยกจากอัณฑะได้ ส่องไฟผ่าน และขยับลงตามเมื่อดึงอัณฑะ"""
Q["12"]["wrong"]["E"]="""Lipoma of the cord คือไขมัน preperitoneal ที่เลื่อนเข้า canal ตาม cord พบในผู้ใหญ่ ก้อนนุ่มไม่ยุบตามการร้อง ไม่มีถุงให้เสียดสี · จะถูกถ้าชาย 50 ปีมีก้อนนุ่มขาหนีบขนาดคงที่ไม่ยุบเมื่อนอน ผ่าตัดพบก้อนไขมันใน cord โดยไม่มีถุง hernia"""
Q["13"]["interp"]="""ทารกชาย 8 เดือน ก้อนขาหนีบ–ถุงอัณฑะขวาโตตอนร้อง บางครั้งหายหมด คลำอัณฑะได้ที่ขั้วล่าง <b>คลำขอบบนไม่ได้เพราะก้อนต่อเข้า inguinal canal</b> → ถามวินิจฉัย ใช้หลัก get above mass แยก hernia กับ hydrocele"""
Q["13"]["opinion"]="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — คลำขอบบนไม่ได้ + ก้อนหายหมดได้ ตรงกับลายมือ 79 สไลด์หน้า 9 และตรงข้ามเกณฑ์ hydrocele หน้า 16 (Holcomb 7e เช่นกัน) · abdominoscrotal hydrocele ก็คลำขอบบนไม่ได้ แต่ขนาดคงที่ไม่หายหมด ต่างจากโจทย์"""
Q["13"]["wrong"]["A"]="""Non-communicating hydrocele คือน้ำค้างใน tunica vaginalis ที่ส่วนบนปิดแล้ว ขนาดคงที่ ไม่ยุบหาย ส่องไฟผ่าน คลำขอบบนได้ · จะถูกถ้าทารกชาย 3 เดือนมีถุงอัณฑะขวาบวมใสตึงขนาดเท่าเดิมทั้งวัน ส่องไฟผ่าน และคลำขอบบนของก้อนได้ชัด"""
Q["13"]["wrong"]["B"]="""Encysted hydrocele of the cord คือถุงน้ำแยกเดี่ยวบน cord ปลายบนล่างปิด คลำขอบบนได้ ขนาดคงที่ เลื่อนลงตามเมื่อดึงอัณฑะ · จะถูกถ้าเด็กชาย 2 ปีมีก้อนรี cystic ขนาดคงที่เหนืออัณฑะในขาหนีบ ส่องไฟผ่าน คลำขอบบนได้ และขยับลงเมื่อดึงอัณฑะ"""
Q["13"]["wrong"]["D"]="""Inguinal lymphadenitis เป็นต่อมน้ำเหลืองอักเสบใต้ inguinal ligament มีไข้ ก้อนแดงร้อนกดเจ็บ ไม่ยุบตามการร้อง · จะถูกถ้าทารกชาย 10 เดือนไข้ 2 วัน ก้อนแข็งแดงกดเจ็บใต้ขาหนีบขวา ถุงอัณฑะปกติ มีผื่นผ้าอ้อมติดเชื้อข้างเดียวกัน"""
Q["13"]["wrong"]["E"]="""Torsion of appendix testis พบวัย ~7–12 ปี ปวดเฉียบพลัน กดเจ็บจุดเดียวที่ขั้วบน ไม่ใช่ก้อนนุ่มที่ยุบหายได้ · จะถูกถ้าเด็กชาย 10 ปีปวดถุงอัณฑะซ้ายเฉียบพลัน กดเจ็บเฉพาะขั้วบน เห็นจุดสีน้ำเงินใต้ผิว cremasteric reflex ปกติ"""
Q["14"]["interp"]="""ทารกครบกำหนด 3 เดือน มี <b>reducible</b> inguinal hernia ไม่มีอาการ ไม่มี sign incarceration → ถามจังหวะผ่าตัด ต้องรู้ว่า hernia ไม่หายเองและ incarceration สูงสุดในขวบปีแรก จึงผ่า elective แต่ไม่รอ"""
Q["14"]["why"]=_rr(Q["14"]["why"],[(" และ incarceration อาจทำให้ลำไส้ขาดเลือด อัณฑะขาดเลือดจาก cord ถูกกด หรือ ovary บิดในเด็กหญิง",""),("พบว่ารอผ่าเกิน ~14 วันในเด็กเล็กเพิ่มความเสี่ยง incarceration ราว 2 เท่า","รอเกิน ~14 วันเสี่ยง incarceration ราว 2 เท่า")])
Q["14"]["opinion"]="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — ตรงกับลายมือ 79 สไลด์หน้า 9 และ Holcomb 7e ที่ให้ผ่า elective ไม่นานหลังวินิจฉัย · 2–4 สัปดาห์เป็นแนวปฏิบัติ ไม่ใช่เกณฑ์ตายตัว · สไลด์ไม่ได้พูดถึง preterm ใน NICU ซึ่ง AAP 2023 และ HIP trial 2024 ให้เลื่อนไปผ่าหลังจำหน่าย"""
Q["14"]["variants"]=["""ทารกคลอด 26 สัปดาห์ มี BPD ยังอยู่ NICU พบ reducible hernia สองข้าง → นัดผ่าหลังจำหน่าย สอนอาการ incarceration""","""เด็กชาย 6 ปี hernia ดันกลับได้ ไม่มีอาการ → ยังต้องผ่า elective เพราะ PPV ไม่ปิดเอง ไม่ใช้ watchful waiting""","""ทารกหญิง 2 เดือน ก้อนแข็งเล็กใน labia ดันไม่กลับ ไม่เจ็บ → ovary ใน sac ผ่าภายในไม่กี่วัน เสี่ยง torsion""","""ทารกชาย 4 เดือนระหว่างรอผ่า ก้อนแข็งดันไม่กลับ ร้องกวน 3 ชม. → incarceration มา รพ. ทันทีเพื่อ manual reduction"""]
Q["14"]["wrong"]["A"]="""ผ่าภายในไม่กี่ชั่วโมงใช้เมื่อ incarceration ลดไม่ได้หรือมี sign strangulation — hernia ที่ดันกลับง่ายและเด็กสบายดีไม่ต้องผ่าฉุกเฉิน · จะถูกถ้าทารกชาย 5 เดือนมีก้อนขาหนีบแข็งดันไม่กลับ ผิวเหนือก้อนแดงคล้ำ อาเจียนเขียว และท้องอืด"""
Q["14"]["wrong"]["B"]="""เลื่อนไปผ่าหลังจำหน่ายจาก NICU เป็นแนวทางของทารกคลอดก่อนกำหนดที่ยังนอน รพ. เพื่อลด apnea (AAP 2023, HIP trial 2024) ไม่ใช่ทารกครบกำหนด · จะถูกถ้าทารกคลอด 27 สัปดาห์ยังอยู่ NICU มี reducible inguinal hernia ไม่มี incarceration"""
Q["14"]["wrong"]["C"]="""Watchful waiting เป็นทางเลือกของผู้ใหญ่ที่ hernia อาการน้อย (HerniaSurge 2018) เพราะ incarceration ต่ำ — ทารก hernia ไม่ปิดเองและ incarceration สูง · จะถูกถ้าชาย 74 ปีมี inguinal hernia ขนาดเล็กดันกลับได้ ไม่มีอาการ ขอไม่ผ่าตัด"""
Q["15"]["opinion"]="""เห็นด้วยกับคำตอบ C ความมั่นใจสูง — สไลด์หน้า 41 ให้ hydrocele และ umbilical hernia "managed expectedly" ลายมือ 79 หน้า 9 ให้ reducible hernia ผ่าใน 2–4 สัปดาห์ ตรงกับ Holcomb 7e และ AAP 2023 · "expectedly" น่าจะหมายถึง expectantly"""
Q["15"]["wrong"]["A"]="""รอถึงอายุ 4–5 ปีเป็นเกณฑ์ของ umbilical hernia เพราะ umbilical ring ปิดเองได้ — inguinal hernia ไม่ปิดเอง · ไม่มีสถานการณ์ใดที่ควรเฝ้าดู inguinal hernia ที่ไส้ลงได้แล้วถึงอายุ 4–5 ปี เพราะ PPV ที่กว้างพอให้ไส้ผ่านไม่ปิดเอง"""
Q["15"]["wrong"]["B"]="""ผ่าสองตำแหน่งในการดมยาครั้งเดียวสมเหตุผลเมื่อ<b>ทั้งคู่</b>เข้าเกณฑ์ผ่า — สะดือ 1 cm ในทารก 7 เดือนยังปิดเองได้สูง · จะถูกถ้าเด็กชาย 5 ปีมี reducible inguinal hernia ร่วมกับ umbilical hernia ที่ยังไม่ปิดและ fascial defect 2 cm"""
Q["15"]["wrong"]["D"]="""US ไม่จำเป็นเมื่อประวัติและตรวจเห็นก้อนดันกลับได้ชัด เพราะไม่เปลี่ยนการตัดสินใจ · จะถูกถ้าเด็กชาย 3 ปีประวัติก้อนขาหนีบไม่ชัด ไม่มีรูปถ่าย ตรวจหลายครั้งไม่พบก้อน silk glove sign ไม่ชัด จึงใช้ US หา PPV ก่อนตัดสินใจผ่า"""
Q["12"]["variants"]=["""ทารกชาย 6 เดือน ถุงอัณฑะขวาเล็กตอนเช้าใหญ่ตอนเย็น ส่องไฟผ่าน → communicating hydrocele จาก PPV รูแคบ""","""เด็กหญิง 1 ปี ก้อนนุ่มที่ labia majora ขวาโผล่ตอนร้อง → indirect hernia จาก canal of Nuck ที่ไม่ปิด""","""เด็กหญิง 2 ปี hernia สองข้าง ผ่าตัดพบ gonad ลักษณะ testis ในถุง → สงสัย complete androgen insensitivity ส่ง karyotype""","""ชาย 30 ปี ก้อนขาหนีบลงถุงอัณฑะตั้งแต่เด็ก lateral ต่อ IEV → indirect hernia จาก PPV ค้างถึงผู้ใหญ่"""]
Q["14"]["variants"]=["""ทารกคลอด 26 สัปดาห์ยังอยู่ NICU มี reducible hernia สองข้าง → นัดผ่าหลังจำหน่าย สอนอาการ incarceration""","""เด็กชาย 6 ปี hernia ดันกลับได้ ไม่มีอาการ → ยังต้องผ่า elective เพราะ PPV ไม่ปิดเอง ไม่ใช้ watchful waiting""","""ทารกหญิง 2 เดือน ก้อนแข็งเล็กใน labia ดันไม่กลับ ไม่เจ็บ → ovary ใน sac ผ่าภายในไม่กี่วัน เสี่ยง torsion""","""ทารก 4 เดือนรอผ่า ก้อนแข็งดันไม่กลับ ร้องกวน 3 ชม. → incarceration มา รพ. ทันทีเพื่อ manual reduction"""]
Q["16"]["interp"]="""ทารก 9 เดือน hernia ดันไม่กลับ 4 ชม. = <b>incarcerated</b> แต่ไม่อาเจียน ไม่มีไข้ ผิวปกติ ท้องไม่อืด = <b>ไม่มี sign strangulation</b> → ถาม initial management: sedation + manual reduction ก่อน แล้วผ่าเมื่อบวมยุบ"""
Q["16"]["why"]=_rr(Q["16"]["why"],[("จัดท่าศีรษะต่ำเล็กน้อย ",""),("แบบสองมือ: มือหนึ่งประคองคอถุงที่ external ring ให้ตรง อีกมือบีบไล่ของในถุงขึ้นช้า ๆ ต่อเนื่อง ไม่ใช้แรงกระแทก ส่วนใหญ่สำเร็จ","สองมือ: ประคองคอถุงที่ external ring อีกมือบีบไล่ขึ้นช้า ๆ ต่อเนื่อง ส่วนใหญ่สำเร็จ"),("เมื่อถุงและ cord ยุบบวม เนื้อเยื่อไม่เปื่อย ผ่าง่ายและปลอดภัยขึ้น","เมื่อบวมยุบ ผ่าง่ายและปลอดภัยขึ้น"),(" · ภาวะแทรกซ้อนที่ต้องเฝ้าคือลำไส้ขาดเลือดและอัณฑะขาดเลือดจาก cord ถูกกด","")])
Q["16"]["opinion"]="""เห็นด้วยกับคำตอบ B ความมั่นใจสูง — Holcomb 7e ให้ sedation + taxis เมื่อไม่มี strangulation แล้วผ่าใน 24–48 ชม. · สไลด์หน้า 41 บอกเพียงว่าต้องรู้ initial management และหน้า 9 ระบุ Incarceration, Strangulation · บางสถาบันผ่าก่อนจำหน่ายในวันถัดไป"""
Q["16"]["wrong"]["A"]="""ผ่าทันทีโดยไม่ลองลดใช้เมื่อมี <b>sign strangulation</b> หรือ peritonitis เพราะดันลำไส้ที่ตายกลับท้องอันตราย — โจทย์ยังไม่มี sign เหล่านี้ · จะถูกถ้าทารกชาย 6 เดือนก้อนขาหนีบดันไม่กลับ 18 ชม. ผิวแดงคล้ำ มีไข้ อาเจียนเขียว และท้องอืดกดเจ็บ"""
Q["16"]["wrong"]["C"]="""US ไม่จำเป็นก่อนลดเมื่อวินิจฉัยจากประวัติและตรวจได้ การรอทำให้ลดช้า · US มีที่ใช้เมื่อสงสัย ovary ในถุงซึ่งไม่ควรดันแรง · จะถูกถ้าทารกหญิง 3 เดือนมีก้อนแข็งเล็กกลิ้งได้ใน labia majora ดันไม่กลับ ไม่เจ็บ และไม่ร้องกวน"""
Q["16"]["wrong"]["D"]="""นัดผ่า elective ใน 2–4 สัปดาห์ใช้กับ hernia ที่ดันกลับง่ายไม่เคย incarcerate — ทารกในโจทย์ยังมีของค้างในถุง · จะถูกถ้าทารกชาย 3 เดือนมี hernia ขาหนีบขวาโผล่ตอนร้อง ดันกลับง่าย ไม่เจ็บ และไม่เคยติดค้าง"""
Q["16"]["wrong"]["E"]="""NG + IV fluid + ตรวจซ้ำคือ non-operative trial ของ adhesive SBO ไม่ใช่การแก้ hernia ติดค้างซึ่งต้องลดหรือผ่า · จะถูกถ้าเด็ก 5 ปีหลังผ่าตัดไส้ติ่งแตก 2 เดือน ปวดบิด อาเจียน ท้องอืด ไม่มีไข้ ไม่มี peritonitis และไม่มี hernia"""
Q["17"]["why"]=_rr(Q["17"]["why"],[("(ส่งผลต่อ fertility) cord ถูกรั้ง ติดเชื้อ ปวดเรื้อรัง และผนังที่ยังโตไม่เต็มที่","(ต่อ fertility) ติดเชื้อ ปวดเรื้อรัง")])
Q["17"]["opinion"]="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 9 ระบุ Open – Herniotomy ลายมือว่าผูกตัดถุงอย่างเดียว ไม่เหมือน adult herniorrhaphy · Holcomb 7e และ AAP 2023 ใช้ high ligation หรือ laparoscopy ไม่ใช้ mesh ในเด็ก ต่างจากผู้ใหญ่ที่ใช้ mesh (HerniaSurge 2018)"""
Q["17"]["variants"]=["""วัยรุ่นชาย 16 ปี indirect hernia พบ deep ring กว้างมาก → herniotomy + เย็บ deep ring ให้แคบ (Marcy)""","""เด็กชาย 4 ปี hernia ร่วมกับอัณฑะข้างเดียวกันค้างที่ขาหนีบ → orchidopexy พร้อมผูกถุงในการผ่าตัดเดียว""","""herniotomy เด็ก 2 ปี พบ vas ติดผนังถุง → เลาะถุงออกจาก vas อย่างระวัง ห้ามจับ vas ด้วย forceps""",Q["17"]["variants"][3]]
Q["17"]["wrong"]["A"]="""Lichtenstein คือเย็บ mesh ทับ posterior wall แบบ tension-free มาตรฐาน open repair ผู้ใหญ่ — เด็กผนังหลังปกติ mesh เสี่ยงพังผืดรัด vas · จะถูกถ้าชาย 58 ปีมี primary unilateral inguinal hernia ที่มีอาการ และเลือกผ่าแบบเปิด"""
Q["17"]["wrong"]["B"]="""Shouldice คือ tissue repair เย็บ transversalis fascia ซ้อนหลายชั้น เป็น non-mesh repair ที่ดีที่สุดของผู้ใหญ่ — ไม่จำเป็นในเด็กที่ floor ปกติ · จะถูกถ้าชาย 40 ปีมี primary indirect inguinal hernia ข้างเดียว และปฏิเสธการใส่ mesh"""
Q["17"]["wrong"]["C"]="""McVay เย็บ conjoint tendon/ transversalis เข้ากับ Cooper ligament ปิดได้ทั้ง floor และ femoral canal — ไม่ใช่การรักษา PPV · จะถูกถ้าหญิง 72 ปีมี strangulated femoral hernia ต้องตัดต่อลำไส้ในแผลเดียวกันจึงเลี่ยง mesh"""
Q["17"]["wrong"]["D"]="""TEP คือส่องกล้องวาง mesh ใน preperitoneal space ของผู้ใหญ่ เหมาะกับ bilateral หรือ recurrent — เด็กใช้กล้องปิด deep ring ด้วยไหม (LPEC) ไม่ใช่ mesh · จะถูกถ้าชาย 50 ปีมี inguinal hernia สองข้างที่มีอาการและแข็งแรงพอดมยาสลบ"""
Q["18"]["why"]=_rr(Q["18"]["why"],[(" (ทารกเล็ก external ring เกือบทับ deep ring อาจไม่ต้องเปิด external oblique)","")])
Q["18"]["opinion"]="""เห็นด้วยกับคำตอบ E ความมั่นใจสูง — สไลด์หน้า 9 ระบุ Open – Herniotomy ลายมือทั้งสองไฟล์ว่าผูกตัดถุง processus vaginalis หน้า 10 ชี้ deep ring ที่ต้องผูก ตรงกับ Holcomb 7e ที่เน้น high ligation · ลายมือ 79 มีคำว่า high แต่ส่วนต่ออ่านไม่ออก จึงไม่ใช้ตัดสิน"""
Q["18"]["wrong"]["B"]="""เย็บ transversalis ให้ deep ring แคบ (Marcy) ใช้เพิ่มจาก high ligation เมื่อ ring ถูกถ่างกว้างมากในวัยรุ่น — เด็ก 2 ปี ring ไม่กว้างผิดปกติ · จะถูกถ้าวัยรุ่นชาย 16 ปีมี indirect hernia ผ่าตัดพบ deep ring กว้างจนสอดได้สองนิ้ว"""
Q["18"]["wrong"]["C"]="""ซ่อม posterior wall ที่ Hesselbach triangle คือรักษา direct hernia ซึ่งพบน้อยมากในเด็ก · จะถูกถ้าเด็กชาย 8 ปีที่เคยทำ herniotomy มีก้อนใหม่ ผ่าตัดพบ defect medial ต่อ IEV โดย deep ring ปิดดี"""
Q["18"]["wrong"]["D"]="""ปิด femoral canal กับ Cooper ligament คือซ่อม femoral hernia พบน้อยในเด็ก ก้อนอยู่ใต้ inguinal ligament medial ต่อ femoral vein · จะถูกถ้าเด็กหญิง 7 ปีที่ก้อนกลับมาหลัง herniotomy ตรวจพบก้อนใต้ inguinal ligament ชิด femoral vein"""
Q["19"]["why"]=_rr(Q["19"]["why"],[(" (สูงกว่าในทารก)",""),("ข้อดีอื่น: แผลเล็ก ไม่ต้องเลาะ cord โดยตรง เหมาะกับ recurrent hernia และเห็น direct/ femoral hernia ที่ไม่คาดคิด","ข้อดีอื่น: ไม่ต้องเลาะ cord โดยตรง เหมาะกับ recurrent hernia")])
Q["19"]["opinion"]="""เห็นด้วยกับคำตอบ D ความมั่นใจสูง — ลายมือ 79 สไลด์หน้า 9 ว่า laparo ข้อดีคือเห็น 2 ข้าง และ AAP 2023 ระบุว่า laparoscopic repair ได้ผลอย่างน้อยเท่า open · แต่เห็น contralateral PPV ไม่ได้แปลว่าต้องปิดทุกราย เพราะส่วนใหญ่ไม่กลายเป็น hernia ให้คุยกับครอบครัวก่อน"""
Q["19"]["wrong"]["A"]="""การส่องกล้องในเด็กต้อง<b>ดมยาสลบ</b>เพราะต้องทำ pneumoperitoneum — local anesthesia เป็นข้อดีของ open repair ในผู้ใหญ่ · จะถูกถ้าชายอายุ 82 ปีมีโรคหัวใจรุนแรงและ inguinal hernia ที่มีอาการ ผ่าตัดแบบเปิดด้วย Lichtenstein"""
Q["19"]["wrong"]["C"]="""ไม่มีวิธีใดตัดความเสี่ยงต่ออัณฑะได้ทั้งหมด — laparoscopy ลดการจับ cord แต่ยังเกิด testicular atrophy หรือ ascent ได้ · ไม่มีสถานการณ์ใดที่การผ่าตัด hernia ปราศจากความเสี่ยงต่ออัณฑะ เพราะทุกวิธีต้องปิดถุงที่ชิด vas และ vessels"""
Q["20"]["interp"]="""เด็กหญิง 4 ปี ส่องกล้องซ่อม hernia เย็บไหมรอบขอบ internal ring ด้วยเครื่องมือในท้อง <b>ผูกปมในท้อง</b> รูดปิดแบบหูรูดถุง → ถามชื่อเทคนิค แยก intracorporeal กับ extracorporeal (LPEC) จากตำแหน่งผูกปม"""
Q["20"]["opinion"]="""เห็นด้วยกับคำตอบ A ความมั่นใจสูง — สไลด์หน้า 9 แบ่ง MIS เป็น LPEC กับ Intracorporeal suture – purse string, N และหน้า 10–11 ลายมือทั้งสองไฟล์ติดป้าย Extracorporeal กับ Intracorporeal แยกชัด · Holcomb 7e: สองเทคนิคได้ผลใกล้เคียงกัน เลือกตามความถนัด"""
Q["20"]["wrong"]["B"]="""LPEC สอดเข็มผ่านผิวหนังร้อยไหมอ้อม deep ring นอก peritoneum แล้ว<b>ผูกปมนอกช่องท้องใต้ผิวหนัง</b> ต่างจากโจทย์ · จะถูกถ้าเด็กชาย 3 ปีที่ศัลยแพทย์สอดเข็มผ่านผิวหนังขาหนีบ ร้อยไหมรอบ deep ring นอก peritoneum แล้วผูกปมใต้ผิวหนัง"""
Q["20"]["wrong"]["C"]="""TEP ส่องกล้องใน preperitoneal space <b>ไม่เข้าช่องท้อง</b> วาง mesh ในผู้ใหญ่ ไม่ได้เย็บรอบ internal ring · จะถูกถ้าชาย 52 ปีมี inguinal hernia สองข้าง ศัลยแพทย์ขยาย preperitoneal space ด้วย balloon แล้ววาง mesh โดยไม่เข้าช่องท้อง"""
Q["20"]["wrong"]["D"]="""TAPP เข้าช่องท้องเหมือนโจทย์ แต่เปิด peritoneal flap แล้ว<b>วาง mesh</b> เป็นเทคนิคผู้ใหญ่ ไม่ใช่รูดปิดด้วยไหม · จะถูกถ้าหญิง 45 ปีมี inguinal hernia ส่องกล้องผ่านช่องท้อง เปิด peritoneum เหนือ deep ring วาง mesh แล้วเย็บปิด peritoneum"""
save(Q, OUT)
