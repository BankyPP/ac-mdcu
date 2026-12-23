import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
F('SI133|Ro402|4',
 interp='ถามสิ่งตรวจพบที่<b>ไม่ใช่</b>ของ endometriosis → หลักคือโรคนี้ทำให้อักเสบเรื้อรังและเกิดพังผืด อวัยวะจึง<b>ยึดติด (fixed)</b> ช้อยที่บอกว่าก้อนขยับได้อิสระคือคำตอบ',
 why='รอยโรคที่ฝังตามเยื่อบุช่องท้องมีเลือดออกทุกรอบเดือน กระตุ้น<b>การอักเสบ fibrosis และ adhesion</b> ตำแหน่งที่พบบ่อยคือ cul-de-sac, uterosacral ligament และรังไข่ ผลคือมดลูกถูกดึงไปด้านหลังจน <b>fixed retroverted</b> uterosacral ข้างหนึ่งหดรั้งทำให้ cervix เบี้ยว คลำได้ nodule ใน cul-de-sac และ endometrioma ติดแน่นหลังมดลูก ก้อนปีกมดลูกที่<b>ขยับได้และอยู่หน้ามดลูก</b>จึงไม่เข้ากัน ให้คิดถึง dermoid, functional cyst หรือ myoma มีก้าน',
 tail='คีย์รุ่นพี่ทำตัวแดงที่ <b>Movable adnexal mass at anterior uterus</b> เพราะโรคนี้ “มักเป็น fixed ไม่ freely movable” ตรงกับไฟล์เฉลย E',
 wrong=dict(
  A='ข้อความถูก: พังผืดใน cul-de-sac ดึงมดลูกไปติดกับ rectum จน<b>คว่ำหลังและโยกไม่ได้</b> ต่างจาก retroverted uterus ปกติที่พบได้ราว 20% ของหญิงทั่วไปและ<b>ยังขยับได้</b>',
  B='ข้อความถูก: เยื่อบุที่ฝังลึกทะลุมาถึงผนังช่องคลอด เห็นเป็น<b>ตุ่มสีน้ำเงินคล้ำที่ posterior fornix</b> จากเลือดเก่าใต้เยื่อบุ เห็นได้ด้วย speculum และ<b>ตัดชิ้นเนื้อยืนยันได้</b>',
  C='ข้อความถูก: คลำได้ปุ่มแข็งกดเจ็บใน <b>cul-de-sac หรือ uterosacral ligament</b> เป็นลักษณะของ deep endometriosis ตรวจชัดขึ้นด้วย <b>rectovaginal exam</b> และช่วงมีประจำเดือน',
  D='ข้อความถูก: uterosacral ligament ข้างที่เป็นโรค<b>หดสั้นไม่เท่ากัน</b> จึงดึง cervix เบี้ยวไปด้านข้าง เป็นอาการแสดงที่<b>ค่อนข้างจำเพาะ</b>และอยู่ในสไลด์ที่รุ่นพี่แปะ'),
 trap='เห็นคำว่า adnexal mass แล้วนึกถึง endometrioma จึงคิดว่าเป็นอาการแสดงจริง — ให้อ่านคำขยาย: <b>movable + anterior</b> ตรงข้ามกับ endometrioma ที่ <b>fixed + posterior</b> และอย่าลืมว่าโจทย์ถาม EXCEPT',
 summary=[
  'ตรวจภายในของ endometriosis: <b>fixed RV uterus, cervix เบี้ยว, nodule ใน CDS/uterosacral, fixed adnexal mass</b>',
  'อาการหลัก: <b>dysmenorrhea ที่มากขึ้น, deep dyspareunia, dyschezia, ปวดเรื้อรัง, มีบุตรยาก</b>',
  'ตรวจร่างกาย<b>ปกติไม่ได้ตัดโรค</b> เพราะ superficial lesion คลำไม่ได้',
  'ภาพแรก = <b>TVS</b> เห็น endometrioma แบบ <b>ground-glass</b>; ใช้ MRI เมื่อต้องวางแผน deep disease',
  'ACOG CPG 11 (2026): <b>วินิจฉัยทางคลินิกแล้วเริ่มยาได้</b> ไม่บังคับส่องกล้อง และไม่ใช้ CA-125 วินิจฉัย',
  'รอยโรคนอกอุ้งเชิงกราน: <b>catamenial pneumothorax</b>, ปัสสาวะเป็นเลือดช่วงมีเมนส์, ก้อนที่แผลผ่าคลอด',
  'มดลูก<b>โตสม่ำเสมอ นุ่ม กดเจ็บ แต่ยังขยับได้</b> → คิดถึง adenomyosis'],
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ และสไลด์ Diagnostic approach ที่แปะระบุ bluish nodule, lateral placement of cervix, fixed R/V uterus, <b>fixed adnexal mass</b> และ CDS nodularity ครบทุกช้อยที่เหลือ',
 mnemonic='<b>"Endometriosis = Everything fixed"</b> — มดลูกติด ก้อนติด CDS เป็นปุ่ม',
 guide='ACOG Clinical Practice Guideline No. 11: Diagnosis of Endometriosis (2026); ESHRE Guideline Endometriosis (2022); Berek & Novak\'s Gynecology 17th ed. (2025)',
 variants=[
  'หญิง 24 ปี ก้อนขยับได้หน้ามดลูก US มีไขมันและ calcification → <b>dermoid cyst</b>',
  'หญิง 42 ปี HMB ปวดเมนส์ มดลูกโตกลม นุ่ม กดเจ็บ → <b>adenomyosis</b>',
  'หญิง 33 ปี เจ็บเวลาถ่ายช่วงมีเมนส์ คลำปุ่มใน rectovaginal septum → <b>deep endometriosis ทำ TVS/MRI</b>',
  'หญิง 30 ปี ปวดเมนส์มาก ตรวจภายในและ TVS ปกติ → <b>ยังเป็น endometriosis ได้ ให้ยาก่อน</b>'])
R('SI133|Ro402|4',rec='All of the followings are clinical signs of endometriosis except · 1.Lateral placement of cervix or uterus · 2.Bluish nodule in vagina · 3.Fixed retroverted uterus · 4.Movable adnexal mass at anterior uterus · 5.Nodule in culdesac',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–5 เหมือนไฟล์โจทย์ (except ตัวแดง) · <b>ตัวหนาแดงที่ 4. Movable adnexal mass at anterior uterus</b> · ตัวพิมพ์แดง: "Movable adnexal mass at anterior uterus : น่าจะเป็น functional/benign ovarian cyst หรือ myoma มากกว่า เพราะการเกิด endometriosis มักเป็น adhesion กับอวัยวะข้างเคียงมากกว่า จึงมักเป็นรูปแบบ fixed ไม่ freely movable" · สไลด์ Diagnostic approach: Clinical Suspicion: Based on history &amp; symptoms · Pelvic Exam Findings: Bluish nodules at vagina or cervix, lateral placement of cervix, fixed R/V uterus, fixed adnexal mass, or nodularity at CDS · Imaging: Ultrasound (First-line): Ovarian endometriomas; MRI: Deep infiltrating endometriosis (DIE) · Laparoscopy with histologic confirmation (no longer gold standard) · สไลด์ Clinical presentations: Pain — Progressive dysmennorhea, Chronic pelvic pain (non-cyclic), Deep dyspareunia, Specific organ involvements (Tenesmus, diarrhea, dyschezia, or hematochezia; Dysuria or hematuria; Perimenstrual dyspenia or chest pain (catamenial pneumothorax)) · Mass — Ovarian : endometrioma, Uterine : adenomyosis, DIE : rectovaginal septal mass · Infertility — Mechanism: pelvic adhesion chronic inflammation or ovarian damage · ภาพวาดอุ้งเชิงกรานแสดงตำแหน่งรอยโรค: adhesions, white fibrotic, atypical vesicular, superficial, powder-burn, red-flame, blue-black และ deep endometriotic lesions, ovarian cyst (endometrioma), fluid in the pouch of Douglas, retrograde menstruation · ลายมือ: ไม่มี')

F('SI133|Ro402|19',
 interp='ปวดท้อง<b>วันที่ 14 ของรอบ</b> กินยาแก้ปวดแล้วดีขึ้น มีของเหลวใน cul-de-sac <b>เล็กน้อย</b> = ปวดช่วงตกไข่ (<b>mittelschmerz</b>) → ถามการดูแลภาวะปกติที่หายเอง',
 why='เมื่อ follicle แตกปล่อยไข่ จะมี<b>น้ำใน follicle และเลือดเล็กน้อย</b>ไหลเข้าช่องท้อง ร่วมกับ prostaglandin ทำให้ระคายเยื่อบุช่องท้อง ปวดข้างเดียวกลางรอบ มักนาน<b>ไม่กี่ชั่วโมงถึง 1–2 วัน</b> แล้วหายเอง เมื่อระบบแข็งตัวของเลือดปกติจะไม่เกิด hemoperitoneum มาก ของเหลวเล็กน้อยจึงเป็นเรื่องปกติ ดูแลด้วย<b>การอธิบายให้มั่นใจ NSAID และบอกอาการที่ต้องกลับมา</b> ผ่าตัดเก็บไว้เมื่อ orthostasis ซีดมาก หรือมีของเหลวปริมาณมาก',
 tail='คีย์รุ่นพี่ตอบ <b>1. Reassure</b> เขียนว่าน่าจะเป็น Mid-ovulatory pain ตรงกับไฟล์เฉลย A',
 wrong=dict(
  B='Culdocentesis เจาะดูดของเหลวผ่าน posterior fornix เป็นหัตถการรุกล้ำที่<b>แทบไม่ใช้แล้ว</b>เมื่อมี US — จะถูกถ้าเป็นหญิงขาดเมนส์ 7 สัปดาห์ UPT บวก สงสัย <b>ectopic แตก ในที่ที่ไม่มี ultrasound</b>',
  C='Antibiotics ใช้เมื่อมีการติดเชื้อ แต่รายนี้ไม่มีไข้ ตกขาว หรือ cervical motion tenderness — จะถูกถ้าเป็นหญิง 22 ปี ปวดท้องน้อย <b>CMT บวก ตกขาวเป็นหนอง</b> เข้าเกณฑ์รักษา PID แบบ empirical',
  D='Diagnostic laparoscopy ใช้เมื่อปวดรุนแรงไม่หายหรือสงสัยภาวะฉุกเฉิน แต่รายนี้<b>ดีขึ้นด้วยยาแก้ปวด</b> — จะถูกถ้าเป็นหญิง 25 ปี ปวดบิดฉับพลัน อาเจียน US พบก้อน 7 cm สงสัย <b>torsion</b>',
  E='Methotrexate ใช้รักษา <b>ectopic pregnancy ที่ยังไม่แตก</b> ซึ่งวันที่ 14 ของรอบที่ปกติไม่เข้ากัน — จะถูกถ้าเป็นหญิงขาดเมนส์ 6 สัปดาห์ คงที่ ก้อน 2.5 cm ไม่มี cardiac activity <b>β-hCG 1,500</b>'),
 trap='เห็น fluid in cul-de-sac แล้วคิดว่าเป็นเลือดออกที่ต้องเจาะหรือผ่า — ดู<b>ปริมาณ + วันของรอบ + อาการดีขึ้นไหม</b> ถ้าเล็กน้อย กลางรอบ และตอบสนองต่อยาแก้ปวด คือ<b>ตกไข่ตามปกติ</b>',
 summary=[
  'Mittelschmerz = <b>ปวดข้างเดียวกลางรอบ</b> จาก follicle แตก หายเองภายใน 1–2 วัน และสลับข้างได้ในแต่ละรอบ',
  'US พบ <b>free fluid เล็กน้อยใน cul-de-sac</b> ได้ในหญิงปกติช่วงตกไข่',
  'ดูแล: <b>reassure + NSAID/paracetamol</b> และนัดกลับเมื่อปวดเพิ่ม เป็นลม หรือมีไข้',
  'ต้องผ่าตัดเมื่อ <b>orthostatic hypotension, ซีดมาก, ของเหลวปริมาณมาก</b> หรือเป็น torsion',
  'หญิงวัยเจริญพันธุ์ที่ปวดท้องทุกราย: ตรวจ <b>UPT</b> ก่อนสรุปว่าเป็นแค่การตกไข่ตามปกติ',
  'เป็นซ้ำทุกเดือนจนรบกวนชีวิต → <b>COC กดการตกไข่</b> และได้คุมกำเนิดไปพร้อมกัน',
  'Functional cyst แตกที่ hemodynamic คงที่: <b>เฝ้าดู ให้ยาแก้ปวด และทำภาพซ้ำ</b> ได้โดยไม่ต้องผ่า'],
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และหน้า Berek & Novak ที่แปะ ซึ่งให้เฝ้าดูเมื่อ<b>ของเหลวน้อย ไม่ซีด ไม่ตั้งครรภ์</b> คำถามที่จดเขียนว่า investigate แต่ช้อยเป็นการจัดการ จึงตอบ reassure ได้',
 mnemonic='<b>"กลางรอบ + น้ำนิด + กินยาแล้วดี = Reassure"</b>',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Acute pelvic pain; Williams Gynecology 4th ed. (2020) — Pelvic pain',
 variants=[
  'หญิง 23 ปี ปวดกลางรอบทุกเดือนจนขาดเรียน ต้องการคุมกำเนิด → <b>combined oral contraceptive</b>',
  'หญิง 26 ปี ปวดวันที่ 14 หน้ามืด BP 85/50 ของเหลวเต็มท้อง → <b>resuscitate แล้วผ่าตัด</b>',
  'หญิง 20 ปี von Willebrand disease ปวดกลางรอบ Hb ลด → <b>hemoperitoneum จากการตกไข่</b>',
  'หญิง 28 ปี ปวดข้างเดียววันที่ 14 รอบก่อนปวดอีกข้าง → <b>mittelschmerz</b>'])
R('SI133|Ro402|19',rec='ผญ ปวดท้องวันที่ 14 รอบเดือน กินยาแก้ปวดแล้วดีขึ้น , u/s ละ few fluid in cul de sac invest อะไรดี · 1. Reasure · 2. Antibiotic · 3. cudocentesis',
 key_='ตัวพิมพ์: โจทย์เหมือนไฟล์โจทย์ (investigate อะไรดี) · <b>1. Reassure (ตัวอักษรสีเขียวน้ำทะเล)</b> · 2. Antibiotic · 3. culdocentesis · ตัวพิมพ์: "Mid cycle pelvic pain น่าจะเป็น <b>Mid-ovulatory pain (Mittelschmerz)</b> นึกถึง <b>ruptured ovarian cyst</b> มากที่สุด ซึ่งคนที่ coagulation ของเลือดปกติเลือดที่ bleed จาก ruptured ovarian cyst จะมีปริมาณน้อย, หยุดได้เองและอาจเลือดไปตกค้างที่ cul de sac เล็กน้อย (ไม่มี massive hemoperitoneum) · คนนี้มี few fluid in cul de sac น่าจะ observe อาการ monitor v/s และ reassure มากกว่าการผ่าตัด (แต่ถ้ามี large amount of fluid in cul de sac, orthostatic hypotension, signs of anemia ควรเข้าผ่าตัด)" · ภาพตำราที่แปะ 2 ส่วน (กำกับว่า "Berek Novak\'s gynecology 6th edition"): หัวข้อ Leaking or Rupture of an Ovarian Cyst ไฮไลต์เหลืองว่า ปวดจาก follicle แตกตอนตกไข่เรียก mittelschmerz, เลือดรั่วเล็กน้อย, coagulation ปกติไม่น่าเกิด hemoperitoneum, ถุงน้ำแตกที่ hemodynamic คงที่เฝ้าดูได้ และ hemorrhagic cyst ที่ vital signs แย่ลงต้องผ่าตัด · หัวข้อ Management: orthostasis, significant anemia หรือ free fluid มาก มักต้อง laparoscopy/laparotomy ส่วนของเหลวน้อยและคงที่เฝ้าดูได้ · ลายมือ: ไม่มี')

F('SI133|Ro402|26',
 interp='Dermoid ขวา<b>บิดขั้วและเนื้อดำตายแล้ว</b>ตามที่เห็นตอนผ่า → ถามว่าจะตัดมากน้อยแค่ไหน หลักคือ<b>เอาเนื้อตายออกให้หมด</b> แต่เก็บมดลูกและรังไข่อีกข้าง',
 why='Adnexal torsion อุดหลอดเลือดดำและน้ำเหลืองก่อน รังไข่จึงบวมและ<b>สีคล้ำจากเลือดคั่ง</b> ซึ่งยังฟื้นได้ แนวทางปัจจุบัน (ACOG CO 783) จึงให้ <b>detorsion และเก็บรังไข่</b>แม้ดูดำ แต่เมื่อเป็น <b>necrosis ชัด</b> คือเนื้อเปื่อยยุ่ย ไม่มีโครงสร้างรังไข่เหลือ การทิ้งไว้เสี่ยงติดเชื้อและเลาะถุงไม่ได้ จึงทำ <b>unilateral salpingo-oophorectomy</b> รังไข่ซ้ายข้างเดียวยังสร้างฮอร์โมนและตกไข่ได้พอ',
 tail='คีย์รุ่นพี่ตอบ <b>3. Right Salpingo Oophorectomy</b> เพราะเป็น necrotic tissue และยังเหลือ left ovary ตรงกับไฟล์เฉลย B',
 wrong=dict(
  A='คลายบิดแล้วเฝ้าดูใช้เมื่อรังไข่แค่บวมคล้ำ และ dermoid ที่เหลือ<b>ทำให้บิดซ้ำได้</b> จึงมักเลาะถุงด้วย — จะถูกถ้าเป็นหญิง 18 ปี บิดขั้ว 6 ชั่วโมง รังไข่บวมม่วง <b>ไม่มีก้อน</b> และสีดีขึ้นหลังคลาย',
  C='ระบายถุงน้ำทำให้<b>ไขมันและเส้นผมรั่ว</b> เกิด chemical peritonitis ทั้งยังเหลือเนื้อตายและผนังถุงไว้ — จะถูกถ้าเป็นหญิง 35 ปี <b>tubo-ovarian abscess 8 cm</b> ให้ยาฉีดแล้วไม่ดีขึ้น ต้องระบายหนอง',
  D='Cystectomy เป็นตัวเลือกแรกของ dermoid เมื่อ<b>เนื้อรังไข่ยังมีชีวิต</b> แต่รายนี้รังไข่ตายไปแล้วจึงไม่พอ — จะถูกถ้าเป็นหญิง 23 ปี dermoid บิดขั้ว หลังคลายแล้ว<b>สีรังไข่กลับมาชมพู</b> และอยากมีบุตร',
  E='ตัดมดลูกและรังไข่สองข้างเป็น overtreatment ทำให้<b>หมดประจำเดือนและมีบุตรไม่ได้</b>โดยไม่จำเป็น — จะถูกถ้าเป็นหญิง 62 ปี ก้อนบิดขั้ว <b>frozen section พบมะเร็งรังไข่</b> ต้องทำ staging'),
 trap='จำแนวทางใหม่ว่าต้อง detorsion เสมอแล้วเลือก cystectomy — ให้แยกคำ: <b>dark/blue-black แต่คงรูป = เก็บ</b> ส่วน <b>necrosis เปื่อยยุ่ย = ตัดข้างนั้น</b> โจทย์ระบุ necrotic ตรง ๆ จึงเป็น SO',
 summary=[
  'Torsion: ปวดบิดฉับพลัน คลื่นไส้ ก้อนปีกมดลูก; เสี่ยงมากเมื่อก้อน <b>≥5 cm</b> และ <b>dermoid</b> พบบ่อย',
  'วินิจฉัยด้วยอาการ + US: <b>รังไข่โตบวม, follicle เรียงขอบ, whirlpool sign</b>; <b>มี flow ก็ยังเป็นได้</b>',
  'รักษามาตรฐาน: <b>laparoscopic detorsion + cystectomy</b> โดยเร็ว เก็บรังไข่แม้สีคล้ำ',
  'ทำ <b>unilateral SO</b> เมื่อเนื้อตายชัด สงสัยมะเร็ง หรือหมดประจำเดือนแล้ว',
  'เนื้อดำ<b>ไม่ได้แปลว่าตายเสมอ</b> หลังคลายส่วนใหญ่รังไข่ยังทำงานได้เมื่อติดตามด้วย US',
  'Dermoid สองข้างราว <b>10–15%</b> จึงต้องตรวจรังไข่ซ้ายด้วย; กลายเป็นมะเร็งราว <b>1–2%</b>',
  'ถ้า dermoid แตกระหว่างผ่า ให้<b>ล้างช่องท้องด้วยน้ำเกลืออุ่นปริมาณมาก</b> ป้องกัน chemical peritonitis'],
 opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจปานกลางถึงสูง</b> — ตรงคีย์รุ่นพี่และคำว่า necrotic แต่ ACOG CO 783 (2019) เตือนว่า<b>สีดำอย่างเดียวไม่พอให้ตัด</b> ในวัยเจริญพันธุ์จริงควร detorsion แล้วประเมินก่อน จึงค่อยเลือก B',
 mnemonic='<b>"คล้ำ = คลาย · เน่า = เอาออก (ข้างเดียว)"</b>',
 guide='ACOG Committee Opinion No. 783: Adnexal Torsion in Adolescents (2019); Berek & Novak\'s Gynecology 17th ed. (2025) — Acute pelvic pain; Williams Gynecology 4th ed. (2020)',
 variants=[
  'หญิง 16 ปี torsion 8 ชั่วโมง รังไข่บวมสีน้ำเงินดำแต่คงรูป → <b>detorsion เก็บรังไข่</b>',
  'หญิง 60 ปี torsion ของถุงน้ำรังไข่ 9 cm → <b>salpingo-oophorectomy ส่ง frozen section</b>',
  'หญิง 21 ปี ปวดบิดฉับพลัน US รังไข่โต แต่ Doppler ยังมี flow → <b>ยังสงสัย torsion ส่องกล้องได้</b>',
  'หลังเลาะ dermoid แล้วถุงแตก ไขมันกระจาย → <b>ล้างด้วยน้ำเกลืออุ่นปริมาณมาก</b>'])
R('SI133|Ro402|26',rec='Ultrasound ละเจอ torsion of right dermoid cyst ผ่าเข้าไปละเจอว่า มี เนื้อดำ necrosis management · 1. BSO + TAH · 2. Right Cystectomy · 3. Right Salpigooophorectomy',
 key_='ตัวพิมพ์: โจทย์เหมือนไฟล์โจทย์ · 1. BSO + TAH — "overtreatment ไปหน่อย ถ้าเป็น CA ก็ควรตัดให้หมด แต่เคสนี้แค่ necrosis ละก็ต้องดูอายุผู้ป่วย + ความต้องการมีบุตรด้วย" (ตัวแดง) · 2. Right Cystectomy — "ไม่พอน้า รายนี้มี necrosis แล้ว ovarian tissue ก็น่าจะไปแล้วด้วย ปล่อยไว้ก็เพิ่ม risk infection อีก" (ตัวแดง) · <b>3. Right Salpingo Oophorectomy (ตัวหนาสีเขียวน้ำทะเล)</b> — "ตัดท่อนำไข่ + รังไข่ข้างขวาเลย เพราะมี necrotic tissue ละ แล้วก็ยังเหลือ left ovary ไว้สร้าง hormone + มดลูกก็ยังอยู่ เพราะงั้นมีลูกได้ไม่มีปัญหา" (ตัวม่วง) · ลายมือ: ไม่มี')

F('SI133|Ro407|13',
 interp='ปวดท้องน้อย 1 วัน <b>LMP 16 วันก่อน</b> รอบสม่ำเสมอ มีมูก<b>ใสยืดเป็นเส้น</b>เมื่อ 2 วันก่อน และของเหลวใน cul-de-sac เล็กน้อย → ทุกอย่างชี้ไปที่<b>การตกไข่</b> ถามการจัดการ',
 why='ก่อนตกไข่ <b>estrogen สูงสุด</b> ทำให้มูกปากมดลูกใส ลื่น ยืดได้ยาว (<b>spinnbarkeit</b>) จึงเป็นสัญญาณปกติ ไม่ใช่ตกขาวติดเชื้อ จากนั้น LH surge ทำให้ follicle แตก น้ำและเลือดเล็กน้อยระคายเยื่อบุช่องท้อง เกิด <b>mittelschmerz</b> ซึ่งตรงกับวันที่ 14–16 เมื่อไม่มีไข้ CMT หรือตกขาวเป็นหนอง จึงแค่<b>เฝ้าดู ให้ยาแก้ปวด</b> และตรวจ UPT เพื่อความปลอดภัย',
 tail='คีย์รุ่นพี่วงแดง cervical swab แต่<b>ลายมือเขียววง 1.Observe</b> เขียน “น่าจะตอบนี้มากกว่า” และ “Classic triad ของ Mittelshmerz” ตรงกับไฟล์เฉลย C',
 wrong=dict(
  A='Antibiotics ใช้เมื่อมีหลักฐานของ PID หรือ cervicitis ซึ่งรายนี้ไม่มี<b>ไข้ CMT หรือหนอง</b> — จะถูกถ้าเป็นหญิง 21 ปี เปลี่ยนคู่นอน ปวดท้องน้อย <b>โยกปากมดลูกเจ็บ</b> และมี mucopurulent discharge',
  B='Cervical swab/NAAT ใช้หา <b>chlamydia และ gonorrhea</b> เมื่อสงสัย cervicitis แต่มูกใสยืดคือมูกปกติช่วงตกไข่ — จะถูกถ้าเป็นหญิง 23 ปี <b>ตกขาวเป็นหนองจาก os</b> ปากมดลูกแตะแล้วเลือดออกง่าย',
  D='ส่องกล้องเป็นการผ่าตัดที่ต้องดมยาสลบ ใช้เมื่อสงสัยภาวะที่รอไม่ได้ — จะถูกถ้าเป็นหญิง 28 ปี ปวดบิดฉับพลัน อาเจียน US พบ<b>รังไข่ขวาบวมโต 8 cm</b> สงสัย torsion',
  E='Culdocentesis ใช้พิสูจน์เลือดในช่องท้องเมื่อ<b>ไม่มี ultrasound</b> แต่รายนี้ US เห็นแล้วว่ามีของเหลวแค่เล็กน้อย — จะถูกถ้าเป็นหญิงขาดเมนส์ 6 สัปดาห์ UPT บวก ใกล้ช็อก ใน<b>โรงพยาบาลที่ไม่มีเครื่อง US</b>'),
 trap='คำว่า vaginal discharge ทำให้นึกถึง STI แล้วเลือก swab หรือ ATB — ให้อ่านลักษณะ: <b>ใส ยืด = estrogen ก่อนตกไข่</b>; <b>เหลืองเขียว เป็นหนอง = cervicitis</b> แล้วเทียบกับวันของรอบเดือน',
 summary=[
  'สามอย่างที่ชี้ mittelschmerz: <b>ปวดกลางรอบ + มูกใสยืดนำมาก่อน + free fluid เล็กน้อย</b>',
  'มูกช่วงตกไข่: <b>ใส ลื่น ยืดได้ยาว และเห็น ferning</b> เมื่อแห้งบนสไลด์; หลังตกไข่จะข้นเหนียวจาก progesterone',
  'LH surge → ไข่ตกราว <b>36 ชั่วโมง</b>หลังเริ่ม surge และ corpus luteum เริ่มสร้าง progesterone',
  'เกณฑ์ขั้นต่ำ PID ของ CDC: ปวดท้องน้อยร่วมกับ <b>CMT, uterine หรือ adnexal tenderness</b>',
  'Cervicitis: <b>mucopurulent discharge หรือเลือดออกง่ายเมื่อแตะ</b> → NAAT หา GC/CT',
  'ดูแล mittelschmerz: <b>observe, NSAID, UPT</b> และให้กลับมาเมื่อปวดเพิ่ม มีไข้ หรือหน้ามืด',
  'อายุ <b>&lt;25 ปีที่มีเพศสัมพันธ์</b>ยังควรคัดกรอง chlamydia/gonorrhea รายปี แม้ไม่มีอาการ'],
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ตัวพิมพ์เลือก cervical swab (ช้อย B) เพราะคิดว่าเป็น STI แต่<b>ลายมือสีเขียวในไฟล์เดียวกันแก้เป็น Observe</b> และให้เหตุผลว่า physiologic ซึ่งตรงกับเว็บ',
 mnemonic='<b>"มูกใสยืด → ไข่ตก → ปวดกลางรอบ = Observe"</b>',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Acute pelvic pain; Williams Gynecology 4th ed. (2020); CDC STI Treatment Guidelines (2021) — PID, Cervicitis',
 variants=[
  'หญิง 22 ปี ตกขาวเป็นหนอง ปากมดลูกแตะเลือดออก ไม่ปวดท้อง → <b>cervicitis ส่ง NAAT และให้ยา</b>',
  'หญิงอยากมีบุตร เห็นมูกใสยืด ควรทำอย่างไร → <b>มีเพศสัมพันธ์วันนั้นและ 1–2 วันถัดไป</b>',
  'หญิง 28 ปี LMP 16 วัน ปวดมากขึ้น หน้ามืด Hb 8 → <b>สงสัย hemoperitoneum ประเมินผ่าตัด</b>',
  'หญิง 24 ปี ปวดท้องน้อย CMT บวก ไข้ 38.5 °C UPT ลบ → <b>PID เริ่ม antibiotics ทันที</b>'])
R('SI133|Ro407|13',rec='28 year old woman, presented with pelvic pain for 1 day, LMP 16 days ago, regular mens, she also concern that she had clear stringy vaginal discharge 2 days ago. Pelvic ultrasound show minimal fluid in cul de sac (ไม่มี v/s ให้) · 1.Observe · 2.Culdocentesis · 3.Cervical swab · 4.Diagnostic laparoscopy · 5.ATB',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–5 เหมือนไฟล์โจทย์ · <b>วงแดงที่ 3.Cervical swab</b> และ <b>วงเขียวที่ 1.Observe</b> · ขีดเส้นใต้เขียว: pelvic pain for 1 day, LMP 16 days ago, clear stringy vaginal discharge 2 days ago, minimal fluid in cul de sac · ตัวพิมพ์อธิบาย: "ผู้ป่วยอายุน้อย มี discharge แบบเส้นใส อาจเป็นการติดเชื้อทางเพศสัมพันธ์ และอาการเพิ่งเริ่ม 1 วัน US มีเพียง minimal fluid ขั้นตอนเริ่มต้นเชิงวินิจฉัยควรเก็บ cervical swab เพื่อหาเชื้อ และช่วยในการตัดสินใจการให้ยา หากพบสัญญาณรุนแรง (ไข้สูง, peritonitis, hemodynamic instability) อาจต้อง laparoscopy/culdocentesis หรือให้ ATB ฉุกเฉิน แต่ในกรณีนี้เริ่มจาก swab และประเมินอาการก่อนเหมาะสมกว่า" · ลายมือเขียว: ข้าง Observe "น่าจะตอบนี้มากกว่า" · "Classic triad ของ Mittelshmerz. (Ovulation pain)." → "Physiologic" ลูกศรชี้กลับไปที่ Observe')

F('SI133|Ro407|39',
 interp='ถาม<b>สาเหตุทางนรีเวชที่พบบ่อยที่สุดของปวดท้องน้อยเฉียบพลัน</b> → เป็นข้อระบาดวิทยา ให้แยกก่อนว่าช้อยใดปวดแบบ <b>acute</b> และช้อยใดปวดแบบเรื้อรัง',
 why='ในหญิงไม่ตั้งครรภ์ สาเหตุที่พบบ่อยคือ <b>PID, ถุงน้ำรังไข่แตก, ovarian torsion และ myoma เสื่อมหรือบิดขั้ว</b> PID เกิดจากเชื้อขึ้นจากปากมดลูก (<b>N. gonorrhoeae, C. trachomatis</b> และเชื้อในช่องคลอด) ทำให้ปวดท้องน้อยสองข้างเฉียบพลัน พบมากในอายุ 15–25 ปี ส่วน endometrioma ขนาดใหญ่และพังผืดให้ปวด<b>เรื้อรังตามรอบเดือน</b> จะปวดเฉียบพลันก็ต่อเมื่อแตก บิด หรือติดเชื้อ ซึ่งพบน้อยกว่ามาก',
 tail='คีย์รุ่นพี่ทำตัวแดงที่ <b>1.PID</b> พร้อมแปะบทความที่ไฮไลต์ว่า PID อยู่ในกลุ่มสาเหตุที่พบบ่อยสุด ตรงกับไฟล์เฉลย D',
 wrong=dict(
  A='Myoma degeneration ปวดเฉียบพลันเฉพาะจุดได้ แต่<b>พบน้อยกว่า PID</b> และมักเกิดในก้อนใหญ่หรือตอนตั้งครรภ์ — จะถูกถ้าเป็นหญิงตั้งครรภ์ 20 สัปดาห์ มี fibroid 8 cm <b>กดเจ็บตรงก้อน</b> ไข้ต่ำ',
  B='Endometrioma ขนาดใหญ่ทำให้<b>ปวดเรื้อรัง ปวดประจำเดือน</b> และปวดลึกเวลามีเพศสัมพันธ์ ลายมือรุ่นพี่เขียนว่า chronic — จะถูกถ้าเป็นหญิง 35 ปี ปวดประจำเดือนมา 3 ปี US พบ <b>ground-glass 7 cm</b>',
  C='Endometrioma ติดเชื้อปวดเฉียบพลันพร้อมไข้ได้จริง แต่<b>พบไม่บ่อย</b> มักตามหลังเจาะดูดไข่หรือหัตถการ — จะถูกถ้าเป็นหญิง 33 ปี มี endometrioma หลัง <b>oocyte retrieval 5 วัน</b> ไข้สูง ก้อนกดเจ็บ',
  E='พังผืดร่วมกับ endometriotic cyst ดึงรั้งอวัยวะทำให้<b>ปวดเรื้อรังและมีบุตรยาก</b> มากกว่าปวดทันที — จะถูกถ้าเป็นหญิง 34 ปี ปวดท้องน้อยเกิน 6 เดือน <b>มดลูกคว่ำหลังโยกไม่ได้</b> และมีบุตรยาก'),
 trap='สามช้อยเป็น endometriosis จึงชวนคิดว่าคำตอบอยู่ในกลุ่มนี้ — ให้ขีดคำว่า <b>acute</b> ก่อน endometriosis คือสาเหตุสำคัญของ <b>chronic</b> pelvic pain ส่วน acute ให้นึกถึง<b>ติดเชื้อ แตก บิด</b>',
 summary=[
  'Acute pelvic pain ทางนรีเวช: <b>PID, cyst แตก/เลือดออก, torsion, ectopic, myoma degeneration</b>',
  'คัดแยกแรก: <b>vital signs + UPT</b>; UPT บวกให้คิดถึง <b>ectopic หรือแท้ง</b>จนกว่าจะพิสูจน์ได้',
  'เกณฑ์รักษา PID แบบ empirical: ปวดท้องน้อย + <b>CMT หรือ uterine หรือ adnexal tenderness</b>',
  'PID ผู้ป่วยนอก: <b>ceftriaxone 500 mg IM ครั้งเดียว + doxycycline + metronidazole 14 วัน</b>',
  'รับไว้ในโรงพยาบาลเมื่อ <b>ตั้งครรภ์, TOA, ไข้สูงอาเจียน, กินยาไม่ได้หรือไม่ดีขึ้นใน 72 ชั่วโมง</b>',
  'ผลระยะยาวของ PID: <b>มีบุตรยากจากท่อนำไข่, ectopic pregnancy, ปวดเรื้อรัง</b>',
  'นอกนรีเวชที่ต้องตัดออก: <b>appendicitis, cystitis, นิ่วท่อไต, diverticulitis</b>'],
 opinion='เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูงในช้อยชุดนี้</b> — ตรงคีย์รุ่นพี่และบทความที่แปะ แต่บางประชากร <b>ถุงน้ำรังไข่แตก</b>พบบ่อยพอ ๆ กัน ถ้าของจริงมีช้อยนี้ต้องชั่งน้ำหนักใหม่ ในช้อยที่เหลือเป็น endometriosis เกือบทั้งหมด',
 mnemonic='<b>"Acute = ติดเชื้อ แตก บิด · Chronic = endometriosis"</b>',
 guide='CDC STI Treatment Guidelines (2021) — Pelvic inflammatory disease; Berek & Novak\'s Gynecology 17th ed. (2025) — Acute pelvic pain; Williams Gynecology 4th ed. (2020)',
 variants=[
  'หญิง 21 ปี PID ไข้ 39 °C US พบก้อนหนองปีกมดลูก 6 cm → <b>รับไว้ให้ยาฉีด (TOA)</b>',
  'หญิง 23 ปี PID ปวดชายโครงขวา ค่า LFT ปกติ US ถุงน้ำดีปกติ → <b>Fitz-Hugh–Curtis syndrome</b>',
  'หญิง 31 ปี ปวดท้องน้อยนาน 1 ปี ส่องกล้องพบโรคใดบ่อยสุด → <b>endometriosis</b>',
  'หญิง 26 ปี ปวดฉับพลัน ขาดเมนส์ 6 สัปดาห์ ตรวจอะไรก่อน → <b>UPT แล้วตามด้วย TVS</b>'])
R('SI133|Ro407|39',rec='Which is most common cause for acute pelvic pain · 1.PID · 2. Infect endometriosis cyst · 3. Large endometrioma · 4. Endometriosis cyst with pelvic adhesion',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–4 เหมือนไฟล์โจทย์ · <b>ตัวอักษรแดงที่ 1.PID</b> · ลายมือเขียว: ข้างข้อ 2 "Chronic + Acute." · ข้างข้อ 3–4 "Chronic." · บทความที่แปะ (1. Introduction): Acute pelvic pain (APP) is defined as lower abdominal or pelvic pain of less than three months\' duration … ไฮไลต์แดง: "The most frequent gynaecological causes of acute pelvic pain in non-pregnant women are pelvic inflammatory disease, ruptured ovarian cysts, ovarian torsion, and degeneration or torsion of uterine leiomyomas" … spontaneous abortion, ectopic pregnancy, and placental disorders are the most frequent in pregnant patients … Non-gynaecological causes: acute appendicitis, cystitis, diverticulitis, nephrolithiasis · Table 1 Gynaecological causes of acute pelvic pain — Not Pregnant: Ovarian torsion, Ovarian follicle rupture/haemorrhage, PID, Uterine myomas degeneration/torsion, Endometriosis, Endometriosis cyst rupture, Ovarian hyperstimulation syndrome, Gynaecological cancers, Ovarian vein thrombosis · Pregnant: Ectopic pregnancy, Uterine rupture, Uterine torsion, Placental disorders, Spontaneous abortion')
save('A6_3')
