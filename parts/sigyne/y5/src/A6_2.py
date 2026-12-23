import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
F('SI133|Ro408|30',
 interp='ก้อนถุงน้ำ<b>กลางเชิงกราน</b>ที่<b>หายไปทันทีหลังใส่ Foley</b> → สิ่งที่เห็นคือปัสสาวะในกระเพาะปัสสาวะ ไม่ใช่เนื้องอก ถามการวินิจฉัยที่อธิบายการหายไปหลังระบายปัสสาวะ',
 why='กระเพาะปัสสาวะเมื่อโป่งตึงจะยกตัวพ้นหัวหน่าวเป็น<b>ก้อนกลางท้องน้อย ผิวเรียบ นุ่มแบบถุงน้ำ เคาะทึบ</b> และเห็นใน ultrasound เป็นถุงน้ำ anechoic จึงเลียนแบบถุงน้ำรังไข่ได้ เมื่อใส่สายสวนแล้วก้อนยุบหมด แปลว่าของเหลวต่อกับทางเดินปัสสาวะส่วนล่าง = <b>urinary retention (distended bladder)</b> ถุงน้ำชนิดอื่นไม่เชื่อมกับกระเพาะปัสสาวะจึงไม่หาย หลักปฏิบัติคือ<b>ให้ปัสสาวะทิ้งก่อนตรวจภายในหรือผ่าตัดทุกครั้ง</b> แล้วจึงหาสาเหตุของปัสสาวะไม่ออก',
 tail='ไฟล์เฉลย A และคีย์รุ่นพี่ตอบ <b>urinary retention</b> พร้อมเขียนว่า foley ทำให้ urine ออกและก้อนยุบ',
 wrong=dict(
  B='Urachal cyst เป็นถุงน้ำที่เหลือจาก <b>urachus ระหว่างสะดือกับยอดกระเพาะปัสสาวะ</b> มักไม่ต่อกับโพรงกระเพาะปัสสาวะ จึงไม่ยุบหลังสวน — จะถูกถ้าเป็นหญิง 20 ปี ก้อน<b>กลางท้องใต้สะดือ</b>ที่ยังคลำได้หลังสวนปัสสาวะ มีไข้และเจ็บ',
  C='Seroma คือน้ำเหลืองคั่ง<b>ใต้แผลผ่าตัด</b> ไม่เชื่อมกับทางเดินปัสสาวะ — จะถูกถ้าเป็นหญิงหลังผ่าตัดมดลูกทางหน้าท้อง 7 วัน มีก้อนนุ่มใต้แผล <b>ไม่แดงไม่มีไข้</b> และมีน้ำใสสีเหลืองซึม',
  D='Pelvic kidney คือไตที่ไม่เคลื่อนขึ้นตามปกติ เป็น<b>ก้อนเนื้อค่อนไปด้านข้าง</b> มี renal sinus ใน US จึงไม่หายหลังสวน — จะถูกถ้าเป็นหญิง 25 ปี ก้อนเนื้อในเชิงกรานรูปถั่ว และ<b>ไม่พบไตข้างนั้นที่ตำแหน่งปกติ</b>',
  E='Ovarian cyst เลียนแบบได้มากที่สุดเพราะเป็นถุงน้ำใน US เหมือนกัน แต่ขนาด<b>ไม่เปลี่ยนหลังระบายปัสสาวะ</b> — จะถูกถ้าเป็นหญิง 28 ปี ก้อนถุงน้ำปีกมดลูก 8 cm ที่<b>ยังเห็นเท่าเดิมเมื่อกระเพาะปัสสาวะว่าง</b>'),
 trap='เห็นคำว่า cystic pelvic mass แล้วตอบ ovarian cyst ก่อนอ่านถึงประโยค Foley — ให้ถือ<b>การหายไปหลังสวนปัสสาวะ</b>เป็นคำชี้ขาด และจำว่าก้อน<b>กลางตัว</b>ให้คิดถึงกระเพาะปัสสาวะและมดลูกก่อนรังไข่',
 summary=[
  'ก้อนกลางท้องน้อยที่<b>หายหลังใส่ Foley</b> = distended bladder จาก urinary retention',
  '<b>Empty bladder ก่อนเสมอ</b>: ก่อน PV, ก่อน TVS และก่อนลงมีดผ่าตัดทางนรีเวช',
  'สาเหตุในหญิง: <b>หลังผ่าตัดหรือคลอด ยา anticholinergic/opioid เบาหวาน</b> และโรคระบบประสาท',
  'สาเหตุอุดกั้นทางนรีเวช: <b>fibroid ก้อนใหญ่, POP รุนแรง, retroverted gravid uterus ค้าง, hematocolpos</b>',
  'Acute retention: ปวดและปัสสาวะไม่ออก; chronic retention: <b>ไม่ปวด มี overflow incontinence</b>',
  'จัดการ: <b>ใส่สายสวนระบายทันที</b> จดปริมาณ ตรวจ UA และไต แล้วแก้สาเหตุ',
  'หลังระบายเฝ้า <b>post-obstructive diuresis และ hematuria</b> โดยเฉพาะรายที่คั่งมานาน'],
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ และไม่มีช้อยอื่นที่<b>หายไปทันทีหลังสวนปัสสาวะ</b> Ro408 จดได้ช้อยเดียว ช้อย B–E จึงเป็นของที่เติม ข้อจริงอาจมี cystocele เป็นตัวลวง',
 mnemonic='<b>"Foley เข้า ก้อนหาย = กระเพาะปัสสาวะ"</b>',
 guide='Williams Gynecology 4th ed. (2020) — Pelvic mass; Berek & Novak\'s Gynecology 17th ed. (2025) — Preoperative evaluation',
 variants=[
  'หญิง 14 สัปดาห์ มดลูกคว่ำหลัง ปัสสาวะไม่ออก ทำอะไรก่อน → <b>ใส่สายสวนปัสสาวะ แล้วดันมดลูกกลับ</b>',
  'เด็กหญิง 14 ปี ไม่มีเมนส์ ปัสสาวะไม่ออก เยื่อพรหมจารีโป่งสีม่วง → <b>imperforate hymen</b>',
  'หญิง 70 ปี เบาหวาน ปัสสาวะเล็ดตลอด PVR 500 mL → <b>overflow incontinence</b>',
  'หลังถอดสายสวนวันแรกหลังตัดมดลูก ปวดท้องน้อย ปัสสาวะไม่ออก → <b>bladder scan แล้วสวนระบาย</b>'])
S('SI132|Ro403|4','SI133|Ro408|30',
 tail='ไฟล์เฉลย A และรุ่นพี่ตอบ <b>urinary retention</b> ของก้อน 20×12 cm ที่คลำไม่ได้หลังใส่ Foley',
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ข้อที่จดจาก Ro403 ระบุก้อน 20×12 cm คลำไม่ได้หลังใส่ Foley และมีช้อย cystocele เป็นตัวลวง ซึ่งไม่ใช่เพราะ cystocele <b>โป่งทางช่องคลอด</b> ไม่ใช่ก้อนใหญ่ในท้อง')
S('SI128|Ro403–404|21','SI133|Ro408|30',
 tail='ไฟล์เฉลย A และรุ่นพี่ตอบ <b>urinary retention</b> จากช้อยที่จำได้ คือ pelvic kidney, urinary retention, serocele',
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงกับที่รุ่นพี่ตอบ ตัวลวงที่จำได้จริงคือ pelvic kidney (ช้อย D) ซึ่งเป็น<b>ก้อนเนื้อที่ไม่ยุบหลังสวนปัสสาวะ</b> ส่วน serocele ในไฟล์น่าจะตรงกับ seroma ในช้อย C')
R('SI133|Ro408|30',rec='คลำเจอก้อนที่ pelvic สอด foley เสร็จฉี่ออก คลำก้อนไม่เจอแล้ว เป็นอะไรดี · 1. urinary retention',
 key_='ตัวพิมพ์: โจทย์เหมือนไฟล์โจทย์ · <b>1. urinary retention (ตัวอักษรแดง)</b> · ตัวพิมพ์แดง: "Urinary retention&gt; distend bladder foley&gt; urine out from bladder &gt; decrease distend" · รูปข้อสอบเก่าที่แปะ: "ตรวจร่างกายเจอ Cystic mass 20*12 cm. เมื่อตอนก่อนผ่าตัดใส่ foley หลัง scrub in พบ no mass palpable จงวินิจฉัย · 1. Urinary retention (ไฮไลต์เหลืองที่เลข 1) · 2. Cystocele" · ลายมือสีม่วงบนรูป: "bladder" และ "urine leak จาก bladder [อ่านไม่ออก] vagina"')
for k in('SI133|Ro408|30','SI132|Ro403|4','SI128|Ro403–404|21'): T(k,['Pelvic floor'])

F('SI133|Ro401|14',
 interp='ปวด<b>เหนือหัวหน่าว 3 วัน + ปัสสาวะบ่อย</b> คลำไม่พบก้อน → อาการชี้ไปที่กระเพาะปัสสาวะมากกว่าอวัยวะสืบพันธุ์ ถามการตรวจที่เหมาะที่สุดเพื่อยืนยัน <b>acute cystitis</b>',
 why='Acute cystitis เกิดจากเชื้อในลำไส้ โดยเฉพาะ <b>E. coli</b> ขึ้นทาง urethra ที่สั้นของหญิง เยื่อบุอักเสบทำให้ปวด suprapubic ปัสสาวะบ่อย และแสบขัด การตรวจที่ตรงและไม่รุกล้ำคือ <b>urinalysis</b> ดู <b>pyuria (WBC ≥10/mm³ หรือราว &gt;5/HPF), nitrite, leukocyte esterase</b> ส่ง urine culture เมื่อเป็นซ้ำ ตั้งครรภ์ หรือไม่ตอบสนองต่อยา การที่คลำไม่พบก้อนลดความจำเป็นของภาพถ่าย แต่ควรทำ <b>UPT</b> ร่วมในวัยเจริญพันธุ์',
 tail='คีย์รุ่นพี่ทำตัวแดงที่ <b>2. Urinalysis</b> ไม่มีคำอธิบายเพิ่ม ตรงกับไฟล์เฉลย',
 wrong=dict(
  A='Hysteroscopy ส่องดู<b>โพรงมดลูก</b> ใช้กับ AUB หรือ polyp และห้ามทำเมื่อมีการติดเชื้อในอุ้งเชิงกราน — จะถูกถ้าเป็นหญิง 38 ปี <b>เลือดออกระหว่างรอบ</b> และ SIS เห็นติ่งในโพรงมดลูก',
  C='TVS ดูมดลูกและปีกมดลูกได้ดี แต่รายนี้อาการเด่นทางปัสสาวะและ<b>ไม่มีก้อนหรือ adnexal tenderness</b> — จะถูกถ้าเป็นหญิง 25 ปี ปวดท้องน้อยข้างเดียว <b>คลำก้อนปีกมดลูกได้</b> UPT ลบ',
  D='CT abdomen มีรังสีและเกินจำเป็นใน lower UTI ที่ไม่ซับซ้อน — จะถูกถ้าเป็นหญิง 45 ปี ไข้ 39 °C ปวดเอว รักษา pyelonephritis ด้วยยาฉีด <b>72 ชั่วโมงแล้วยังไข้</b> สงสัยฝีรอบไตหรือนิ่วอุดกั้น',
  E='Wet smear ใช้หา <b>clue cell, trichomonad, hyphae</b> เมื่อมีตกขาวผิดปกติ ซึ่งไม่มีในประวัติ — จะถูกถ้าเป็นหญิง 30 ปี <b>ตกขาวเขียวเป็นฟอง คันช่องคลอด</b> แสบตอนปัสสาวะไหลผ่านปากช่องคลอด'),
 trap='อยู่ในข้อสอบนรีเวชจึงเลือก TVS โดยอัตโนมัติ — ให้หา<b>อาการนำของระบบ</b>ก่อน ปวด suprapubic + ปัสสาวะบ่อย + ไม่มีก้อน = <b>เริ่มที่ปัสสาวะ</b> แล้วค่อยทำ TVS เมื่อ UA ปกติหรือมี adnexal sign',
 summary=[
  'Suprapubic pain + frequency/dysuria + ไม่มีตกขาว = <b>acute cystitis</b> → <b>urinalysis</b> เป็นตัวแรก',
  'UA ที่สนับสนุน: <b>pyuria, nitrite (จำเพาะสูง), leukocyte esterase (ไวกว่า)</b> ± hematuria',
  'Urine culture เมื่อ<b>ตั้งครรภ์ เป็นซ้ำ มีไข้/ปวดเอว รักษาไม่ดีขึ้น</b> หรือเป็น complicated UTI',
  'ยาแรก: <b>nitrofurantoin 100 mg bid 5 วัน</b> หรือ <b>fosfomycin 3 g ครั้งเดียว</b>; TMP-SMX 3 วันถ้าเชื้อดื้อต่ำ',
  'มี<b>ไข้ หนาวสั่น CVA tenderness</b> = pyelonephritis → ใช้ยาที่เข้าเนื้อไต ไม่ใช้ nitrofurantoin/fosfomycin',
  'แสบขัดแต่ culture ลบให้คิดถึง <b>urethritis จาก chlamydia/gonorrhea, HSV, vaginitis</b>',
  'ปวด suprapubic เรื้อรัง <b>ปวดเมื่อปัสสาวะเต็ม ดีขึ้นเมื่อถ่าย</b> UA ปกติ → bladder pain syndrome'],
 opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และเฉลยไฟล์รวม อาการทางเดินปัสสาวะเด่นและคลำไม่พบก้อน ในทางปฏิบัติควรส่ง <b>UPT พร้อมกัน</b> เพราะไม่มีข้อมูล LMP แต่ไม่มีในช้อย',
 mnemonic='<b>"ปวดเหนือหัวหน่าว + ฉี่บ่อย = ตรวจฉี่ (UA) ก่อนส่องมดลูก"</b>',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Pelvic pain, Urinary tract infection; Williams Gynecology 4th ed. (2020); IDSA/ESCMID Acute Uncomplicated Cystitis and Pyelonephritis (2010)',
 variants=[
  'หญิง 28 ปี cystitis ไม่ซับซ้อน ไม่แพ้ยา ยาแรก → <b>nitrofurantoin 5 วัน</b>',
  'หญิง 28 ปี ปัสสาวะแสบ ไข้ 39 °C เคาะเจ็บที่เอว → <b>acute pyelonephritis ส่ง urine culture</b>',
  'หญิง 22 ปี ปัสสาวะแสบ pyuria แต่ culture ลบ คู่นอนใหม่ → <b>NAAT หา chlamydia/gonorrhea</b>',
  'หญิง 40 ปี ปวดเมื่อปัสสาวะเต็ม 1 ปี ถ่ายแล้วดีขึ้น UA ปกติ → <b>bladder pain syndrome</b>'])
S('SI133|Ro406|19','SI133|Ro401|14',
 tail='คีย์รุ่นพี่กาข้อ <b>2. Urinalysis</b> และลายมือเขียน “cystitis” กับ “UTI” วง U/A',
 opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — รุ่นพี่ไฮไลต์ Mass not palpable กับ frequent urination แล้วสรุปเป็น cystitis/UTI ซึ่งเป็น<b>สองคำชี้ขาด</b>ของข้อนี้ TVS (ช้อย C) เหมาะเมื่อคลำก้อนได้หรือ UA ปกติ')
_r='A female patient has abdominal pain for 3 days. The pain is located at the suprapubic area. Mass not palpable. The patient also has frequent urination. What investigation is the most appropriate in this patient? · 1. Hysteroscopy · 2. Urinalysis · 3. Transvaginal ultrasound · 4. CT abdomen'
R('SI133|Ro401|14',rec=_r,key_='ตัวพิมพ์: โจทย์และช้อย 1–4 เหมือนไฟล์โจทย์ · <b>ตัวอักษรแดงที่ 2. Urinalysis</b> · ลายมือ: ไม่มี')
R('SI133|Ro406|19',rec=_r,key_='ตัวพิมพ์: โจทย์และช้อย 1–4 เหมือนไฟล์โจทย์ · ไฮไลต์เหลือง: "Mass not palpable" และ "has frequent urination" · ขีดเส้นใต้เกือบทั้งโจทย์ · <b>กากบาทเลข 2 ขีดเส้นใต้ Urinalysis และติ๊กแดง</b> · ลายมือ: "Acute" เหนือ for 3 days · "Acute cystitis" · "UTI" · "U/A" (วงกลม)')
for k in('SI133|Ro401|14','SI133|Ro406|19'): T(k,['Pelvic pain & endometriosis'])

F('SI133|Ro401|16',
 interp='ปวดท้องน้อย 1 สัปดาห์ <b>LMP 3 สัปดาห์ก่อน</b> (luteal phase) มี<b>ของเหลวใน cul-de-sac</b> และ BP 110/70 คงที่ → ถามโรคที่อธิบายทั้งช่วงรอบเดือนและเลือดในอุ้งเชิงกราน',
 why='หลังตกไข่ราววันที่ 14 follicle กลายเป็น <b>corpus luteum</b> ที่มีหลอดเลือดมากและผนังเปราะ จึงแตกหรือรั่วบ่อยใน<b>วันที่ 20–26 ของรอบ</b> มักตามหลังเพศสัมพันธ์ ออกแรง หรือใช้ยากันเลือดแข็ง เลือดไหลลงที่ต่ำสุดคือ cul-de-sac ทำให้ปวดท้องน้อยและพบของเหลว ต้องตรวจ <b>β-hCG ทุกราย</b>เพราะ ectopic pregnancy ให้ภาพเดียวกัน เมื่อคงที่และ Hb ไม่ลด รักษาแบบเฝ้าดูและให้ยาแก้ปวด ผ่าตัดเมื่อไม่คงที่หรือเลือดออกต่อ',
 tail='คีย์รุ่นพี่ทำตัวแดงที่ <b>1. Ruptured corpus luteum cyst</b> ตรงกับไฟล์เฉลย D',
 wrong=dict(
  A='Torsion ของ dermoid ปวดบิด<b>รุนแรงฉับพลัน คลื่นไส้</b> คลำก้อนปีกมดลูกได้ และมักไม่มีเลือดในช่องท้อง — จะถูกถ้าเป็นหญิง 24 ปี ปวดบิดข้างเดียว 6 ชั่วโมง US พบ<b>ก้อนมีไขมัน 8 cm ไม่มี flow</b>',
  B='Endometrioma เป็นถุงเลือดเก่าที่ทำให้<b>ปวดประจำเดือนเรื้อรัง</b> ถ้าไม่แตกจะไม่มีของเหลวอิสระ — จะถูกถ้าเป็นหญิง 32 ปี ปวดประจำเดือนมากขึ้น 2 ปี เจ็บลึกเวลามีเพศสัมพันธ์ US พบ <b>ground-glass cyst</b>',
  C='Appendicitis เริ่มปวดรอบสะดือแล้ว<b>ย้ายไป RLQ ใน 24 ชั่วโมง</b> มีไข้ เบื่ออาหาร ไม่ค่อยลากยาวเป็นสัปดาห์ — จะถูกถ้าเป็นหญิง 20 ปี ปวดย้ายมา RLQ 18 ชั่วโมง ไข้ต่ำ <b>กดเจ็บที่ McBurney</b> WBC สูง',
  E='Myoma ทำให้<b>ประจำเดือนมากและปวดถ่วง</b> มดลูกโตขรุขระ ไม่ทำให้มีของเหลวใน cul-de-sac — จะถูกถ้าเป็นหญิง 40 ปี HMB มดลูกโตขนาด 14 สัปดาห์ <b>ผิวไม่เรียบ</b> และไม่มีของเหลวในอุ้งเชิงกราน'),
 trap='เห็นเลือดใน cul-de-sac แล้วไม่ดู LMP — ให้<b>นับวันของรอบก่อน</b>: ราววันที่ 14 = follicle แตก (mittelschmerz), ราววันที่ 21 = <b>corpus luteum</b>, ขาดประจำเดือน = ectopic จนกว่าจะพิสูจน์ได้',
 summary=[
  '<b>LMP 3 สัปดาห์ + ปวดท้องน้อย + free fluid + UPT ลบ</b> = ruptured corpus luteum cyst',
  'พบบ่อย<b>วันที่ 20–26 ของรอบ</b> ข้างขวามากกว่าซ้าย และมักมีเพศสัมพันธ์หรือออกแรงนำมาก่อน',
  'ต้องแยก <b>ectopic pregnancy ทุกราย</b> ด้วย β-hCG เพราะอาการและ US เหมือนกันมาก',
  'US: ถุงผนังหนาไม่เรียบมี <b>flow รอบวง (ring of fire)</b> และของเหลวขุ่นในอุ้งเชิงกราน',
  'คงที่ Hb ไม่ลด → <b>observe, analgesic, ตรวจ Hb ซ้ำทุก 4–6 ชั่วโมง</b>; ไม่คงที่หรือเลือดออกต่อ → <b>laparoscopy</b>',
  'กลุ่มเสี่ยงเลือดออกมาก: <b>ใช้ warfarin/DOAC หรือ von Willebrand disease</b>',
  'ป้องกันเป็นซ้ำในรายเสี่ยงด้วย<b>ยาที่กดการตกไข่</b> เช่น COC เมื่อไม่มีข้อห้าม'],
 opinion='เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และช่วง luteal phase พอดี จุดที่ไม่เข้าชุดคือ<b>ปวดนาน 1 สัปดาห์</b> ซึ่งนานกว่าปกติ แต่เลือดที่รั่วช้า ๆ อธิบายได้ และช้อยอื่นไม่ทำให้มีของเหลวอิสระ',
 mnemonic='<b>"วันที่ 14 = follicle · วันที่ 21 = corpus luteum · ขาดเมนส์ = ectopic"</b>',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Acute pelvic pain; Williams Gynecology 4th ed. (2020) — Pelvic pain, Benign adnexal mass',
 variants=[
  'หญิง 30 ปี กิน warfarin ปวดท้องฉับพลันวันที่ 22 ของรอบ Hb 7 → <b>corpus luteum แตก มี hemoperitoneum</b>',
  'หญิง 25 ปี ขาดเมนส์ 6 สัปดาห์ ปวดท้องน้อย free fluid UPT บวก → <b>ruptured ectopic pregnancy</b>',
  'หญิง 27 ปี corpus luteum แตก BP 80/50 ชีพจร 130 → <b>resuscitate และผ่าตัดห้ามเลือด</b>',
  'หญิง 27 ปี corpus luteum แตก คงที่ Hb เท่าเดิม 6 ชั่วโมง → <b>เฝ้าดูและให้ยาแก้ปวด</b>'])
S('SI133|Ro406|20','SI133|Ro401|16',
 tail='คีย์รุ่นพี่กาข้อ <b>1</b> เขียน “corpus luteum cyst” และกากบาททิ้ง torsion กับ myoma',
 opinion='เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ที่เขียน corpus luteum cyst ใต้โจทย์และตัด torsion (ช้อย A) เพราะควรเกิด<b>ภายใน 1 วัน</b> ไม่ใช่ลากมาสัปดาห์ สิ่งที่โจทย์ขาดคือผล β-hCG')
_r='41. A female patient has lower abdominal pain for 1 week. BP: 110/70 PV: Fluid in cul de sac. Her LMP was 3 weeks ago. What is the most likely diagnosis? · 1. Ruptured corpus luteum cyst · 2. Torsion of mature cystic teratoma · 3. Myoma uteri'
R('SI133|Ro401|16',rec=_r,key_='ตัวพิมพ์: โจทย์และช้อย 1–3 เหมือนไฟล์โจทย์ · <b>ตัวอักษรแดงที่ 1. Ruptured corpus luteum cyst</b> · ลายมือ: ไม่มี')
R('SI133|Ro406|20',rec=_r,key_='ตัวพิมพ์: โจทย์และช้อย 1–3 เหมือนไฟล์โจทย์ · ขีดเส้นใต้ BP, PV, Fluid in cul de sac, LMP was 3 weeks ago, most likely diagnosis · <b>กาที่เลข 1 Ruptured corpus luteum cyst</b> · กากบาทท้ายข้อ 2 และข้อ 3 · ลายมือ: "Acute" ข้าง for 1 week · "corpus luteum cyst" ใต้โจทย์ · ข้างข้อ 1 [อ่านไม่ออก] · ข้างข้อ 2 "[อ่านไม่ออก] within 1 day"')

F('SI133|Ro404|18',
 interp='<b>LMP 3 สัปดาห์ก่อน ปวด LLQ</b> และมีของเหลวใน cul-de-sac โจทย์สั้นไม่มีสัญญาณชีพหรือผล UPT → ใช้<b>วันของรอบเดือน</b>จับว่าโครงสร้างใดในรังไข่แตกแล้วเลือดออก',
 why='LMP 3 สัปดาห์เท่ากับราว<b>วันที่ 21 ของรอบ</b> อยู่กลาง luteal phase ซึ่งรังไข่มี <b>corpus luteum</b> ที่หลอดเลือดงอกเข้าไปเต็มที่ ถ้าเลือดออกในถุงจนความดันสูงผนังจะแตก ปวดข้างเดียวฉับพลันแล้วเลือดลงไปขังใน cul-de-sac พบ<b>ข้างขวาบ่อยกว่า</b> เพราะ sigmoid ช่วยรองรับรังไข่ซ้าย แต่ปวด LLQ ก็เกิดได้ และตำแหน่งซ้ายช่วยตัด appendicitis ออก ก่อนสรุปต้องได้ <b>β-hCG ลบ</b> เพราะเลือดเล็กน้อยก่อนหน้าอาจถูกนับเป็นประจำเดือนทั้งที่เป็น ectopic',
 tail='คีย์รุ่นพี่ไฮไลต์ <b>“rupture corpus luteal cyst (เหมือนข้อสอบเก่า)”</b> ตรงกับไฟล์เฉลย D',
 wrong=dict(
  A='Dermoid บิดขั้วทำให้<b>ปวดบิดเป็นพัก ๆ พร้อมอาเจียน</b> สัมพันธ์กับขนาดก้อน ไม่สัมพันธ์กับวันของรอบ — จะถูกถ้าเป็นหญิง 22 ปี ปวด LLQ ทันทีขณะออกกำลัง อาเจียน US พบ<b>รังไข่ซ้ายบวมโตและก้อนมีไขมัน</b>',
  B='Endometrioma ทำให้ปวดเรื้อรังสัมพันธ์กับประจำเดือน ถ้าแตกจะปวดรุนแรงได้แต่<b>พบน้อยกว่ามาก</b> — จะถูกถ้าเป็นหญิง 34 ปี รู้ว่ามี <b>ground-glass cyst 6 cm</b> มาก่อน แล้วปวดทั่วท้องฉับพลันพร้อมของเหลวสีช็อกโกแลต',
  C='Appendix อยู่<b>ด้านขวา</b> จึงไม่อธิบาย LLQ pain และไม่สัมพันธ์กับ LMP — จะถูกถ้าเป็นหญิง 19 ปี ปวดรอบสะดือแล้วย้ายมา <b>RLQ</b> เบื่ออาหาร ไข้ 37.9 °C และ rebound tenderness',
  E='Myoma ปวดฉับพลันได้เมื่อ <b>degeneration หรือ torsion ของก้อนมีก้าน</b> แต่ไม่ทำให้มีเลือดใน cul-de-sac — จะถูกถ้าเป็นหญิงตั้งครรภ์ 18 สัปดาห์ รู้ว่ามี fibroid ปวดเฉพาะจุดบนก้อน ไข้ต่ำ (<b>red degeneration</b>)'),
 trap='เห็น LLQ pain แล้วคิดถึง diverticulitis หรือปัดโรครังไข่เพราะจำว่า corpus luteum แตกข้างขวา — ข้างขวาแค่<b>พบบ่อยกว่า</b> ตัวตัดสินจริงคือ <b>LMP 3 สัปดาห์ + ของเหลวใน cul-de-sac</b>',
 summary=[
  'ข้อมูลที่ใช้ตัดสินมี 2 อย่าง: <b>วันที่ 21 ของรอบ</b> และ<b>เลือดใน cul-de-sac</b> → corpus luteum แตก',
  'Corpus luteum มีอายุราว <b>14 วัน</b> ถ้าไม่ตั้งครรภ์จะฝ่อ; ถ้าโตเกิน <b>3 cm</b> เรียก corpus luteum cyst',
  'ปวดข้างขวาบ่อยกว่าซ้าย เพราะ <b>rectosigmoid เป็นเบาะรองรังไข่ซ้าย</b>',
  'ของเหลวใน cul-de-sac: เลือดไม่แข็งตัว = <b>hemoperitoneum</b>; หนอง = PID; ใส = follicle แตกหรือ ascites',
  'ตรวจที่ต้องได้: <b>vital signs, β-hCG, CBC, TVS</b>; ใช้ CT เมื่อสงสัยโรคลำไส้',
  'ผ่าตัดเมื่อ <b>hypotension, Hb ลดต่อเนื่อง, hemoperitoneum มาก</b> → cystectomy หรือจี้หยุดเลือด เก็บรังไข่',
  'ถ้าตั้งครรภ์และจำเป็นต้องตัด corpus luteum ก่อน 10 สัปดาห์ ต้อง<b>ให้ progesterone ทดแทน</b>'],
 opinion='เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ที่จดว่าเหมือนข้อสอบเก่า โดย Ro404 จดได้<b>เฉพาะคำตอบ</b> ช้อยอื่นนำมาจากข้อคู่ใน Ro401 หากของจริงมี ectopic pregnancy ในช้อย ผล UPT จะเป็นตัวชี้ขาด',
 mnemonic='<b>"LMP 3 wk + เลือดใน CDS = Corpus luteum (UPT ลบก่อนนะ)"</b>',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Acute pelvic pain; Williams Gynecology 4th ed. (2020) — Benign adnexal mass',
 variants=[
  'หญิง 29 ปี LMP 3 สัปดาห์ เลือดออกกะปริบกะปรอย ปวด LLQ UPT บวก → <b>สงสัย ectopic ทำ TVS</b>',
  'หญิง 60 ปี ปวด LLQ ไข้ ท้องผูก WBC สูง → <b>acute diverticulitis ทำ CT</b>',
  'หญิงตั้งครรภ์ 7 สัปดาห์ ถูกตัด corpus luteum ที่แตก ต้องให้อะไร → <b>progesterone จนถึงราว 10 สัปดาห์</b>',
  'เจาะ cul-de-sac ได้เลือดไม่แข็งตัว แปลว่าอะไร → <b>มี hemoperitoneum</b>'])
R('SI133|Ro404|18',rec='47 LMP 3week ก่อน, LLQ pain, fluid in CDS · Ans: rupture corpus luteal cyst (เหมือนข้อสอบเก่า) · ไม่มีช้อย',
 key_='ตัวพิมพ์: 18. LMP 3week ก่อน, LLQ pain, fluid in CDS (Cul de sac) (วงเขียวที่เลข 18) · <b>ไฮไลต์เหลือง: "rupture corpus luteal cyst (เหมือนข้อสอบเก่า)"</b> · สไลด์ที่แปะ: "Corpus luteum cyst - Leading to a hemoperitoneum if ruptured" · ลายมือ: ไม่มี')
save('A6_2')
