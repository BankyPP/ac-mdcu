import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
F('SI133|Ro408|12',
 interp='หญิงมีเพศสัมพันธ์ ไม่คุมกำเนิด <b>ปวดเฉียบพลัน LMP 3 สัปดาห์</b> รอบปกติ กดเจ็บปีกมดลูกและ <b>cul-de-sac โป่ง</b> → มีเลือดในอุ้งเชิงกราน ถามแหล่งเลือดที่เข้ากับช่วงรอบเดือนที่สุด',
 why='Cul-de-sac โป่งแปลว่ามี<b>ของเหลวปริมาณมากพอควร</b>ขังอยู่ เมื่อเป็นวันที่ 21 ของรอบ แหล่งเลือดที่พบบ่อยสุดคือ <b>corpus luteum รั่วหรือแตก</b> คู่แข่งสำคัญคือ ectopic pregnancy ซึ่งมักมีอาการ<b>หลังขาดประจำเดือน 6–8 สัปดาห์จาก LMP</b> รายนี้ยังไม่ถึงกำหนดเมนส์และรอบก่อนมาปกติจึงเป็นไปได้น้อย แต่การไม่คุมกำเนิดทำให้<b>ต้องตรวจ β-hCG ก่อนเสมอ</b> จากนั้นใช้ vital signs และ Hb ตัดสินว่าจะเฝ้าดูหรือผ่าตัด',
 tail='คีย์รุ่นพี่ทำตัวแดงที่ <b>3. leakage corpus luteal</b> เขียนว่า LMP 3 wks อยู่ช่วง luteal phase ตรงกับไฟล์เฉลย E',
 wrong=dict(
  A='PID with TOA ค่อย ๆ เป็นหลายวัน มี<b>ไข้ ตกขาวเป็นหนอง CMT</b> มักเริ่มช่วงมีหรือเพิ่งหมดประจำเดือน — จะถูกถ้าเป็นหญิง 24 ปี ปวดสองข้าง 5 วัน ไข้ 38.8 °C US พบ<b>ก้อนผนังหนามีหนองที่ปีกมดลูก</b>',
  B='Ectopic pregnancy ให้ภาพเดียวกันได้ แต่ปกติแสดงอาการ<b>หลังขาดประจำเดือน</b> — จะถูกถ้าเป็นหญิงไม่คุมกำเนิด <b>LMP 7 สัปดาห์ก่อน</b> เลือดออกกะปริบกะปรอย ปวดข้างเดียว CDS โป่ง และ <b>UPT บวก</b>',
  C='Dermoid แตกเองพบน้อย ราว <b>1–2%</b> มักบิดขั้วมากกว่า ของที่รั่วเป็นไขมันทำให้ peritonitis — จะถูกถ้าเป็นหญิง 28 ปี รู้ว่ามี<b>ก้อนไขมันในรังไข่</b> ปวดทั่วท้องฉับพลัน ท้องแข็ง CT เห็น<b>ไขมันลอยในช่องท้อง</b>',
  D='Torsion ปวดบิดเป็นพักพร้อมอาเจียน เพราะ<b>ขาดเลือด ไม่ใช่เลือดออก</b> จึงไม่ทำให้ CDS โป่ง — จะถูกถ้าเป็นหญิง 25 ปี ปวดฉับพลันขณะออกกำลัง อาเจียน คลำ<b>ก้อนปีกมดลูก 8 cm</b> US พบ whirlpool sign'),
 trap='เห็น sexually active + ไม่คุมกำเนิด แล้วรีบตอบ ectopic — ให้ดู<b>เวลา</b>: LMP 3 สัปดาห์ยังไม่ขาดเมนส์ ectopic มักมาที่ <b>6–8 สัปดาห์</b> แต่ในชีวิตจริงห้ามข้าม UPT ไม่ว่าคำตอบคืออะไร',
 summary=[
  'LMP <b>3 สัปดาห์</b> + ปวดเฉียบพลัน + CDS โป่ง → <b>leaking/ruptured corpus luteum</b>',
  'LMP <b>6–8 สัปดาห์</b> + เลือดออก + UPT บวก → <b>ectopic pregnancy</b>; ตำแหน่งบ่อยสุดคือ ampulla ของท่อนำไข่',
  'CDS โป่งเจ็บตอนตรวจภายใน = <b>เลือดหรือหนอง</b>ใน pouch of Douglas',
  'β-hCG ในเลือดตรวจพบได้ราว <b>8–10 วันหลังตกไข่</b> จึงอาจบวกก่อนขาดเมนส์',
  'Dermoid มีภาวะแทรกซ้อนบ่อยสุดคือ <b>torsion</b> ส่วนการแตกเองพบน้อยแต่ทำให้ <b>chemical peritonitis</b>',
  'TOA: <b>ไข้ WBC สูง ก้อนปีกมดลูกเจ็บ</b> → รับไว้ให้ antibiotics ทางหลอดเลือด ระบายเมื่อไม่ดีขึ้น',
  'Corpus luteum รั่วที่คงที่ → <b>analgesic + ตรวจ Hb ซ้ำ</b>; ไม่คงที่ → ผ่าตัดเก็บรังไข่'],
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ ซึ่งให้เหตุผลว่า dermoid แตก (ช้อย C) พบน้อยและของเหลวไม่มาก CDS จึงไม่น่าโป่ง เงื่อนไขเดียวคือ <b>UPT ต้องลบ</b> เพราะโจทย์บอกว่าไม่คุมกำเนิด',
 mnemonic='<b>"3 สัปดาห์ = luteum · 6–8 สัปดาห์ = ectopic"</b>',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Acute pelvic pain; ACOG Practice Bulletin No. 193: Tubal Ectopic Pregnancy (2018); Williams Gynecology 4th ed. (2020)',
 variants=[
  'หญิง 28 ปี LMP 7 สัปดาห์ CDS โป่ง BP 80/50 UPT บวก → <b>ผ่าตัด ruptured ectopic ทันที</b>',
  'หญิง 22 ปี ปวดหลังเมนส์หมด ไข้ ก้อนปีกมดลูกเจ็บสองข้าง → <b>PID with TOA</b>',
  'หญิง 30 ปี LMP 3 สัปดาห์ ปวดหลังมีเพศสัมพันธ์ UPT ลบ คงที่ → <b>corpus luteum รั่ว เฝ้าดู</b>',
  'หญิง 27 ปี ปวดฉับพลัน CT พบไขมันลอยรอบตับ → <b>ruptured dermoid ผ่าตัดล้างช่องท้อง</b>'])
R('SI133|Ro408|12',rec='เจ็บ acute, LMP 3wk, sexually active ไม่คุมกำเนิด, tenderness at adenexa, CDS bulging, เมนมาปกติ อะไรเป็นไปได้มากสุด · 1. ectopic pregnancy · 2. rupture dermoid cyst · 3. leakage corpus luteal · 4. Acute PID with TOA',
 key_='ตัวพิมพ์: โจทย์เหมือนไฟล์โจทย์ · ตัวแดงใต้โจทย์: "เดาว่าเหมือนข้อสอบเก่ามั้ง แต่โจทย์จริงน่าจะต้องมีข้อมูลมากกว่านี้ให้แยกข้อ 2 กับ 3 ได้ชัดกว่านี้นะ" · 1. ectopic pregnancy — "LMP พึ่งจะ 3 wks ก่อน เมนส์มาปกติด้วยไม่น่าตั้งท้อง" · 2. rupture dermoid cyst — "จริงๆถ้าโจทย์มีแค่นี้มันก็พอตอบได้นะก็เป็น acute onset, เจอใน reproductive age, CDS bulging แต่ให้ข้อ 3 มากกว่าเพราะ rupture dermoid ไม่ได้เกิดบ่อยเกิด torsion มากกว่า ละปกติ fluid มันไม่เยอะ CDS น่าจะยังไม่เต่งชัดมาก" · <b>3. leakage corpus luteal (ตัวหนาแดง)</b> — "ตรงกับอาการในโจทย์หมด LMP 3 wks ตอนนี้ก็น่าจะอยู่ช่วง luteal phase ก็ตรงกับคนไข้ ส่วนเรื่องเมน corpus luteal cyst สร้าง progesterone อาจจะทำให้เกิด menstrual irregularity ได้แต่ไม่ใช่อาการที่พบบ่อยถ้ามีก็ทำให้เกิดวันคลาดเคลื่อนนิดเดียว ดังนั้นพบเมนมาปกติได้" · 4. Acute PID with TOA — "อาการไม่ควร Acute แบบนี้" · ลายมือ: ไม่มี')

F('SI133|Ro408|13',
 interp='ปวดท้องน้อยเฉียบพลัน กดเจ็บปีกมดลูก แต่ <b>LMP เพียง 2 สัปดาห์ก่อน</b> → ต่างจากข้อที่ LMP 3 สัปดาห์ตรงที่ยังอยู่ช่วง<b>ตกไข่</b> ถามโครงสร้างที่แตกในวันนั้น',
 why='วันที่ 14 ของรอบ 28 วันคือช่วงที่ <b>dominant follicle ขนาดราว 18–25 mm แตก</b>ปล่อยไข่ น้ำใน follicle กับเลือดเล็กน้อยระคายเยื่อบุช่องท้องจนปวดข้างเดียวและกดเจ็บปีกมดลูก (<b>mittelschmerz</b>) ส่วน <b>corpus luteum เกิดหลังตกไข่</b> และมักแตกวันที่ 20–26 จึงยังเร็วไป ต้องตรวจ β-hCG และ US ก่อนสรุป เพราะโจทย์ให้ข้อมูลน้อย และ torsion หรือ ectopic ที่ LMP คลาดเคลื่อนยังเป็นไปได้',
 tail='ไฟล์เฉลย C แต่คีย์รุ่นพี่เขียนว่าถ้าจำ LMP ไม่ผิด<b>ก็ตอบ dermoid</b> เพราะ corpus luteum ต้อง 3 สัปดาห์',
 wrong=dict(
  A='Corpus luteum <b>เพิ่งเริ่มสร้างหลังตกไข่</b> ยังไม่มีหลอดเลือดเต็มที่ จึงมักแตกช้ากว่านี้ราว 1 สัปดาห์ — จะถูกถ้าเป็นหญิง 27 ปี ปวดฉับพลันหลังมีเพศสัมพันธ์ <b>LMP 3 สัปดาห์ก่อน</b> UPT ลบ มีเลือดใน CDS',
  B='Dermoid แตกเองพบน้อยราว 1–2% และ<b>ไม่สัมพันธ์กับวันของรอบ</b> รุ่นพี่เลือกเพราะตัดช้อยอื่นออก — จะถูกถ้าเป็นหญิง 26 ปี มีก้อน 9 cm ที่เห็น<b>ไขมันและฟัน</b> ปวดทั่วท้องฉับพลัน ท้องเกร็ง',
  D='TOA เป็นภาวะแทรกซ้อนของ PID มี<b>ไข้ ตกขาว และปวดมาหลายวัน</b> ซึ่งไม่มีในประวัติ — จะถูกถ้าเป็นหญิง 22 ปี ไข้ 39 °C ปวดท้องน้อย 1 สัปดาห์ CMT บวก และ US พบ<b>ก้อนหนองปีกมดลูก</b>',
  E='Ectopic pregnancy ต้องมีการปฏิสนธิก่อน ซึ่งที่ 2 สัปดาห์จาก LMP <b>ไข่เพิ่งตก</b>จึงเป็นไปไม่ได้ถ้าวันถูก — จะถูกถ้าเป็นหญิง 30 ปี <b>ขาดเมนส์ 7 สัปดาห์</b> ปวดข้างเดียว UPT บวก มดลูกว่าง'),
 trap='สองข้อออกติดกันและช้อยเหมือนกัน จึงเผลอตอบ corpus luteum ซ้ำ — ตัวเปลี่ยนคำตอบคือ <b>LMP 2 กับ 3 สัปดาห์</b> ให้ถามว่า<b>วันนั้นรังไข่มีอะไรอยู่</b>: follicle หรือ corpus luteum',
 summary=[
  '<b>LMP 2 สัปดาห์</b> → follicle แตก (mittelschmerz); <b>LMP 3 สัปดาห์</b> → corpus luteum แตก',
  'Follicular phase ยาวไม่เท่ากันในแต่ละคน ส่วน <b>luteal phase คงที่ราว 14 วัน</b>',
  'รอบ 35 วันจะตกไข่ราว<b>วันที่ 21</b> จึงต้องถามความยาวรอบก่อนแปลความ LMP',
  'Mittelschmerz ปวดไม่กี่ชั่วโมงถึง <b>2 วัน</b> รักษาด้วย NSAID; ถ้าปวดมากหรือไม่หายต้องหา <b>torsion</b>',
  'ถ้าไม่มีช้อย follicle แตก ให้ถือ <b>corpus luteum</b> เป็นตัวรอง เพราะ functional cyst แตกบ่อยกว่า dermoid มาก',
  'Dermoid: <b>torsion บ่อยสุด</b> ส่วนแตก ติดเชื้อ และกลายเป็นมะเร็งพบน้อย',
  'ตรวจทุกราย: <b>β-hCG, CBC, TVS</b> เพราะเลือดออกจาก ectopic อาจถูกจำเป็นประจำเดือน'],
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลาง</b> — คีย์รุ่นพี่ตอบ dermoid (ช้อย B) เพราะในชุดจริงไม่มีช้อย follicle แตก ช้อย C <b>ไฟล์รวมเติมภายหลัง</b> ถ้าข้อสอบจริงไม่มี ควรเลือก A มากกว่า B เพราะ dermoid แตกพบน้อยมาก',
 mnemonic='<b>"2 wk = Follicle · 3 wk = Luteum"</b> — ไข่ตกก่อน แล้ว corpus luteum จึงเกิด',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Acute pelvic pain; Williams Gynecology 4th ed. (2020) — Pelvic pain',
 variants=[
  'หญิงรอบ 35 วัน ปวดข้างเดียววันที่ 21 มูกใสยืด → <b>mittelschmerz เพราะตกไข่ช้า</b>',
  'หญิง 24 ปี LMP 2 สัปดาห์ ปวดบิดไม่หาย อาเจียน รังไข่โต 7 cm → <b>ovarian torsion</b>',
  'หญิงรอบ 28 วัน ปวดวันที่ 22 US ถุงมี flow รอบวง → <b>corpus luteum cyst</b>',
  'หญิง 29 ปี จำว่า LMP 2 สัปดาห์ เลือดน้อยผิดปกติ UPT บวก → <b>สงสัย ectopic pregnancy</b>'])
R('SI133|Ro408|13',rec='เจ็บ acute, LMP 2 wk, tenderness at adnexa ที่เหลือไม่บอก สองข้อติดกันเลย อะไรเป็นไปได้มากสุด · 1. Eopic pregnancy · 2. rupture dermoid cyst · 3. leakage corpus luteal · 4. Acute PID with TOA',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–4 เหมือนไฟล์โจทย์ (ไม่มีช้อยใดทำสี) · ตัวแดง: "เหตุผลเหมือนข้อ12เลยจ้า ถ้ากรณีคนไข้จำLMPไม่ผิดก็ตอบ<b>dermoid</b>เพราะว่าถ้าcopusก็ต้อง 3week ช้อย1เมนพี่พึ่งมาเองนะ ส่วนข้ออาการacuteไปนิด" · ลายมือ: ไม่มี')

F('SI133|Ro408|31',
 interp='ปวดท้องน้อยร่วมกับ <b>psoas sign บวก</b> → อาการแสดงนี้บอกว่ามีการอักเสบ<b>ชิดกล้ามเนื้อ iliopsoas</b> หลังเยื่อบุช่องท้อง ถามโรคที่ทำให้เกิดบ่อยที่สุด',
 why='Psoas sign ตรวจโดยให้นอนตะแคงซ้ายแล้ว<b>เหยียดสะโพกขวาไปด้านหลัง</b> หรือให้งอสะโพกต้านแรง ถ้าเจ็บ RLQ แปลว่ากล้ามเนื้อ psoas ถูกระคาย สาเหตุคลาสสิกคือ <b>retrocecal appendicitis</b> ซึ่งไส้ติ่งวางทับ psoas พอดี ตำแหน่งนี้ทำให้กดหน้าท้องเจ็บไม่ชัด จึงต้องอาศัย psoas sign ช่วย ความไวต่ำแต่<b>จำเพาะค่อนข้างสูง</b> สาเหตุอื่นคือ psoas abscess ส่วนโรครังไข่และเลือดในอุ้งเชิงกรานอยู่ใน peritoneum จึงมักไม่ทำให้บวก',
 tail='คีย์รุ่นพี่ตอบ <b>Appendicitis</b> เขียนว่า inflam near psoas muscle ตรงกับไฟล์เฉลย C',
 wrong=dict(
  A='Ectopic pregnancy ให้<b>เลือดในช่องท้อง CMT และ adnexal tenderness</b> ไม่ใช่การระคายกล้ามเนื้อ psoas — จะถูกถ้าเป็นหญิง 28 ปี ขาดเมนส์ 7 สัปดาห์ เลือดออกกะปริบกะปรอย ปวดข้างเดียวร้าวไหล่ <b>UPT บวก</b>',
  B='Ovarian torsion ปวดบิดฉับพลันและอาเจียน แต่รังไข่<b>อยู่ในช่องเยื่อบุช่องท้อง</b>ไม่ทับ psoas — จะถูกถ้าเป็นหญิง 23 ปี ปวดเป็นพักฉับพลัน คลำก้อนปีกมดลูก US พบ<b>รังไข่โตบวม whirlpool sign</b>',
  D='Endometriosis ปวด<b>เรื้อรังตามรอบเดือน</b> ตรวจพบ uterosacral nodule มากกว่า psoas sign — จะถูกถ้าเป็นหญิง 32 ปี ปวดประจำเดือนมากขึ้น 2 ปี เจ็บลึกเวลามีเพศสัมพันธ์ และ<b>มดลูกคว่ำหลังติดแน่น</b>',
  E='Corpus luteum แตกให้<b>เลือดใน cul-de-sac</b> ช่วง luteal phase ปวดฉับพลันโดยไม่มีไข้ — จะถูกถ้าเป็นหญิง 26 ปี ปวดหลังมีเพศสัมพันธ์ <b>LMP 3 สัปดาห์ก่อน</b> UPT ลบ US พบของเหลวใน CDS'),
 trap='เรียนวอร์ดนรีเวชจึงไม่คิดถึงโรคนอกระบบสืบพันธุ์ — หญิงปวดท้องน้อยเฉียบพลันต้องมี <b>appendicitis</b> ในรายการเสมอ และอย่าสลับ <b>psoas (เหยียดสะโพก)</b> กับ <b>obturator (หมุนสะโพกเข้าใน)</b>',
 summary=[
  '<b>Psoas sign</b>: เหยียดสะโพกขวาแล้วเจ็บ RLQ → <b>retrocecal appendix</b> หรือ psoas abscess',
  '<b>Obturator sign</b>: งอและหมุนสะโพกเข้าในแล้วเจ็บ → <b>pelvic appendix</b>',
  '<b>Rovsing sign</b>: กด LLQ แล้วเจ็บ RLQ; <b>McBurney point</b>: 1/3 ด้านนอกของเส้น ASIS–สะดือ',
  'ลำดับอาการ: ปวดรอบสะดือ (visceral T8–T10) → เบื่ออาหาร คลื่นไส้ → <b>ย้ายมา RLQ ใน 12–24 ชั่วโมง</b>',
  'หญิงวัยเจริญพันธุ์: <b>UPT + ultrasound</b> ก่อน แล้ว CT เมื่อไม่ชัด; ตั้งครรภ์ใช้ <b>US แล้ว MRI</b>',
  'แยก PID: <b>CMT, ปวดสองข้าง, ตกขาวเป็นหนอง</b>, ปวดไม่ย้ายที่ และมักเริ่มช่วงมีประจำเดือน',
  'รักษา: <b>antibiotics + laparoscopic appendectomy</b>; ถ้าเป็นฝีก้อนใหญ่ให้ระบายผ่านภาพนำทางก่อน'],
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และเป็นความหมายตรงของ psoas sign ไฟล์จดได้แค่คำว่า “Psoas sign +” กับ<b>ช้อยเดียว</b> ช้อย A, B, D, E จึงเป็นของที่เติมเพื่อฝึกแยกโรค',
 mnemonic='<b>"Psoas = เหยียด (retrocecal) · Obturator = หมุนเข้า (pelvic)"</b>',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Acute pelvic pain; Williams Gynecology 4th ed. (2020) — Pelvic pain; Sabiston Textbook of Surgery 21st ed. (2022) — Appendix',
 variants=[
  'หญิง 24 ปี ปวดรอบสะดือแล้วย้ายมา RLQ หมุนสะโพกเข้าในแล้วเจ็บ → <b>pelvic appendicitis</b>',
  'หญิงตั้งครรภ์ 20 สัปดาห์ สงสัยไส้ติ่ง US มองไม่เห็น → <b>MRI ไม่ใช้ contrast</b>',
  'หญิง 50 ปี เบาหวาน ไข้ ปวดหลัง เดินงอสะโพก psoas sign บวก → <b>psoas abscess ทำ CT</b>',
  'หญิง 21 ปี ปวดท้องน้อยสองข้าง CMT บวก ตกขาวเป็นหนอง → <b>PID เริ่มยาเลย</b>'])
R('SI133|Ro408|31',rec='Psoas sign + · 1. appendicitis',
 key_='ตัวพิมพ์: Psoas sign + · <b>1. Appendicitis (ตัวอักษรแดง)</b> · ตัวแดง: "Psoas sign +&gt;inflam near psoas muscle &gt; most common is appendicitis" · ภาพที่แปะ Clinical features (ไฮไลต์เหลือง): Migrating abdominal pain: Initial diffuse periumbilical pain (visceral peritoneum, T8–T10) · Localizes to the RLQ within ~12–24 hours (parietal peritoneum) · Associated nonspecific symptoms: Nausea, Anorexia, Vomiting, Low-grade fever, Diarrhea · Clinical signs of appendicitis: McBurney point tenderness (RLQ tenderness), RLQ guarding and/or rigidity, Rebound tenderness, Rovsing sign: RLQ pain elicited on deep palpation of the LLQ, Psoas sign: flexing the right hip with stretched leg against resistance หรือ passive extension of the right hip when the patient is positioned on their left side, Obturator sign: RLQ pain on passive internal rotation of the right hip with the hip and knee flexed · ลายมือ: ไม่มี')

F('SI133|Ro401|10',
 interp='<b>Postcoital bleeding</b> และตรวจภายในพบ<b>ก้อนที่ปากมดลูก</b> → เห็นรอยโรคด้วยตาแล้ว จึงพ้นขั้นคัดกรอง ถามขั้นต่อไปที่ให้การวินิจฉัยทางพยาธิ',
 why='Postcoital bleeding กับก้อนที่ปากมดลูกต้องถือว่าเป็น<b>มะเร็งปากมดลูกจนกว่าจะพิสูจน์ได้</b> เนื้องอกมีหลอดเลือดเปราะจึงเลือดออกเมื่อสัมผัส ขั้นต่อไปคือ <b>cervical punch biopsy จากก้อนโดยตรง</b> เลือกขอบที่ยังมีชีวิต เลี่ยงกลางก้อนที่ตาย ส่วน HPV และ cytology เป็น<b>การคัดกรองในคนไม่มีรอยโรค</b> เนื้อตายและเลือดทำให้ผลลบลวงได้ เมื่อผลเป็นมะเร็งจึงประเมินระยะตาม <b>FIGO 2018</b> ด้วยการตรวจภายในและ MRI/CT',
 tail='คีย์รุ่นพี่ทำตัวแดงที่ <b>4. Cervical biopsy</b> เพราะเห็น lesion ชัดเจนสามารถทำ biopsy ได้เลย ตรงกับไฟล์เฉลย A',
 wrong=dict(
  B='Pap smear เป็นการ<b>คัดกรองในคนไม่มีอาการ</b> ก้อนมะเร็งที่มีเลือดและเนื้อตายให้ผลลบลวงได้ จึงทำให้ช้า — จะถูกถ้าเป็นหญิง 35 ปี ไม่มีอาการ <b>ปากมดลูกปกติ</b> มาตรวจคัดกรองในที่ไม่มี HPV test',
  C='Colposcopy ใช้<b>หารอยโรคที่ตาเปล่าไม่เห็น</b>เมื่อผลคัดกรองผิดปกติ แต่รายนี้เห็นก้อนแล้ว — จะถูกถ้าเป็นหญิง 32 ปี <b>HPV 16 บวกหรือ cytology เป็น HSIL</b> ขณะที่ปากมดลูกดูปกติ',
  D='Conization ตัดเป็นรูปกรวยเพื่อวินิจฉัยหรือรักษา <b>CIN และ microinvasion</b> ถ้าทำในก้อนมะเร็งจะเลือดออกมากและรบกวนการรักษา — จะถูกถ้าเป็นหญิง 34 ปี biopsy เป็น <b>CIN 3</b> มองไม่เห็นขอบบนของรอยโรค',
  E='HPV testing บอกแค่<b>การติดเชื้อที่เสี่ยง</b> ไม่ใช่การวินิจฉัยก้อน และผลลบก็ไม่ตัดมะเร็ง — จะถูกถ้าเป็นหญิง 30 ปี ไม่มีอาการ ปากมดลูกปกติ ต้องการคัดกรอง ซึ่ง RTCOG แนะนำ <b>primary HPV ทุก 5 ปี</b>'),
 trap='เลือก colposcopy เพราะจำว่าเป็นขั้นก่อน biopsy — นั่นใช้เมื่อ<b>ผลคัดกรองผิดปกติแต่ตาเปล่าไม่เห็นรอยโรค</b> ถ้า<b>เห็นก้อนแล้วให้ตัดชิ้นเนื้อเลย</b> ไม่ต้องรอ Pap, HPV หรือ colposcopy',
 summary=[
  'กฎหลัก: <b>เห็นรอยโรคที่ปากมดลูก → biopsy ทันที</b> ไม่ขึ้นกับผล Pap หรือ HPV',
  'ตัดที่<b>ขอบรอยโรคต่อกับเนื้อดี</b> เลี่ยงส่วนที่เน่าตาย ห้ามเลือดด้วย Monsel solution หรือกดด้วยผ้าก๊อซ',
  'มะเร็งปากมดลูก: <b>squamous cell carcinoma ราว 70–75%</b> รองลงมา adenocarcinoma; ต้นเหตุหลัก <b>HPV 16/18</b>',
  'หลังยืนยันมะเร็ง: ตรวจ <b>parametrium</b> และ MRI/PET-CT เพื่อกำหนด <b>FIGO 2018</b> stage',
  'รักษาคร่าว ๆ: <b>IA–IB2, IIA1 ผ่าตัด</b>; <b>IB3, IIA2 ถึง IVA ใช้ chemoradiation</b>; IVB ให้ยา',
  'Postcoital bleeding สาเหตุอื่น: <b>cervicitis, ectropion, polyp, vaginal atrophy</b>',
  'RTCOG 2568: เริ่มคัดกรองอายุ <b>25 ปี</b>; HPV 16/18 บวก → <b>colposcopy</b> แม้ cytology ปกติ'],
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และหลักของ RTCOG, ASCCP, NCCN ที่ให้ตัดชิ้นเนื้อเมื่อเห็นรอยโรค ข้อควรระวังคือถ้าก้อนมีลักษณะเป็น<b>ติ่งมีก้าน</b>อาจเป็น polyp ซึ่งก็ตัดออกส่งตรวจเช่นกัน',
 mnemonic='<b>"เห็นก้อน = ตัดชิ้นเนื้อ · ไม่เห็นก้อน = คัดกรอง"</b>',
 guide='RTCOG GY 68-038 Gynecologic Cancer Screening (2568); NCCN Guidelines: Cervical Cancer (ฉบับปัจจุบัน); FIGO staging of cervical cancer (2018); Berek & Novak\'s Gynecology 17th ed. (2025)',
 variants=[
  'หญิง 45 ปี biopsy เป็น SCC ก้อน 5 cm ไม่ลาม parametrium → <b>stage IB3 ให้ chemoradiation</b>',
  'หญิง 36 ปี HSIL cytology ปากมดลูกปกติ → <b>colposcopy + biopsy</b>',
  'หญิง 28 ปี เลือดออกหลังร่วมเพศ มีติ่งแดงมีก้านที่ os → <b>polypectomy ส่งพยาธิ</b>',
  'หญิง 50 ปี SCC ลามถึงผนังอุ้งเชิงกราน มี hydronephrosis → <b>stage IIIB ให้ chemoradiation</b>'])
R('SI133|Ro401|10',rec='Post-coidal bleeding, PV เจอก้อนที่ cervix. What should do next? · 1. HPV testing · 2. Pap smear · 3. Colopscopy · 4. Cervical biopsy',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–4 เหมือนไฟล์โจทย์ · <b>4. Cervical biopsy (ตัวอักษรแดง)</b> — "ในคนนี้เห็นน่าจะเห็น lesion ชัดเจนสามารถทำ biopsy ได้เลย" (บรรทัดนี้ถูกตัดขอบล่างในภาพ) · ลายมือ: ไม่มี')
T('SI133|Ro401|10',['Cervix','Onco'])
save('A6_4')
