import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
F('SI133|Ro407|8',
 interp='ถามปัจจัยที่<b>ไม่</b>เพิ่มความเสี่ยง endometriosis → ต้องไล่ทีละช้อยว่าทำให้ <b>ประจำเดือนไหลย้อนหรือได้ estrogen มากขึ้น</b>หรือไม่ ตัวที่ทำให้มีประจำเดือนน้อยครั้งลงคือคำตอบ',
 why='ทฤษฎีหลักคือ <b>retrograde menstruation (Sampson)</b> เซลล์เยื่อบุไหลย้อนผ่านท่อนำไข่ไปฝังที่เยื่อบุช่องท้อง แล้วโตด้วย estrogen ดังนั้นยิ่ง<b>มีประจำเดือนบ่อย นาน หรือมาก</b>ตลอดชีวิตยิ่งเสี่ยง ได้แก่ menarche เร็ว รอบสั้น HMB ไม่เคยคลอด และทางออกของเลือดอุดตัน ส่วน <b>oligomenorrhea</b> คือรอบห่างเกิน 35–38 วัน จำนวนครั้งที่เลือดไหลย้อนจึงน้อยลง ไม่จัดเป็นปัจจัยเสี่ยง',
 tail='คีย์รุ่นพี่กรอบ <b>Oligomenorrhea</b> พร้อมลายมือว่า “ควรจะเป็น HMB มากกว่า” ตรงกับไฟล์เฉลย C',
 wrong=dict(
  A='ข้อความถูก: HMB เป็นปัจจัยเสี่ยง เพราะเลือดปริมาณมากทำให้<b>ไหลย้อนเข้าช่องท้องมากขึ้น</b> และได้รับเยื่อบุที่มีชีวิตซ้ำทุกเดือน ลายมือรุ่นพี่ก็โยงช้อยนี้กับคำว่า <b>retrograde</b>',
  B='ข้อความถูก: ประวัติในแม่ พี่สาว หรือน้องสาวเพิ่มความเสี่ยงชัดเจน งานคลาสสิกพบราว <b>7 เท่า</b>ของคนทั่วไป สะท้อนการถ่ายทอดแบบ <b>polygenic/multifactorial</b> และสไลด์ในไฟล์เขียนว่า familial history',
  D='ข้อความถูก: งานสังเกตพบว่าผู้ที่ดื่มแอลกอฮอล์มีความเสี่ยงสูงขึ้น<b>เล็กน้อย (ราว 1.2 เท่า)</b> อาจผ่านระดับ <b>estrogen ที่สูงขึ้น</b> หลักฐานอ่อนกว่าปัจจัยเรื่องประจำเดือน แต่รุ่นพี่เขียนเพิ่มไว้ในรายการเสี่ยง',
  E='ข้อความถูก: <b>BMI ต่ำสัมพันธ์กับความเสี่ยงสูงขึ้น</b> และ BMI สูงสัมพันธ์แบบผกผันในหลายการศึกษา แม้กลไกยังไม่ชัดเพราะไขมันสร้าง estrogen ได้ สไลด์ในไฟล์จัด <b>Low BMI เป็น risk factor</b>'),
 trap='เห็น low BMI แล้วคิดว่าผอม = estrogen น้อย = ไม่เสี่ยง จึงเลือกผิด — ในโรคนี้ข้อมูลกลับกันคือ <b>ผอมเสี่ยงกว่าอ้วน</b> ให้ใช้หลัก<b>จำนวนครั้งและปริมาณประจำเดือน</b>เป็นตัวตัดสินก่อนเสมอ',
 summary=[
  'กลไกหลัก: <b>retrograde menstruation</b> + ภูมิคุ้มกันกำจัดเซลล์ไม่หมด + estrogen กระตุ้นให้รอยโรคโต',
  'เสี่ยงเพิ่มจากประจำเดือน: <b>menarche เร็ว, menopause ช้า, รอบสั้น ≤27 วัน, HMB</b> และเลือดออกนาน',
  'เสี่ยงเพิ่มอื่น: <b>nulliparity, low BMI, ญาติสายตรงเป็น</b> และแอลกอฮอล์ (หลักฐานระดับอ่อน)',
  '<b>Müllerian anomaly ที่อุดทางออก</b> เช่น imperforate hymen หรือ transverse septum ทำให้เลือดไหลย้อนมาก พบโรคตั้งแต่วัยรุ่น',
  'ปัจจัยป้องกัน: <b>หลายครรภ์ ให้นมบุตรนาน menarche ช้า</b> และกินผักผลไม้มาก',
  'COC <b>กดการตกไข่และทำให้เยื่อบุบาง</b> จึงลดเลือดไหลย้อนและใช้รักษาอาการปวดได้',
  'พบราว <b>10% ของหญิงวัยเจริญพันธุ์</b> และสูงถึงราว 30–50% ในกลุ่มที่มีบุตรยากหรือปวดเรื้อรัง'],
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และสไลด์ที่แปะ ซึ่งระบุ low BMI กับ HMB เป็นปัจจัยเสี่ยงชัดเจน ช้อยที่เถียงได้มีแค่ alcohol เพราะหลักฐานเป็นงานสังเกต แต่ก็ยังโน้มไปทางเพิ่มความเสี่ยง',
 mnemonic='<b>"เมนส์มาก-บ่อย-นาน = เสี่ยง · เมนส์ห่าง = ไม่เสี่ยง"</b>',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Endometriosis; Williams Gynecology 4th ed. (2020) — Endometriosis; ESHRE Guideline Endometriosis (2022)',
 variants=[
  'เด็กหญิง 13 ปี imperforate hymen ปวดท้องทุกเดือน เสี่ยงโรคใดตามมา → <b>endometriosis จากเลือดไหลย้อน</b>',
  'หญิง 30 ปี คลอด 3 ครั้ง ให้นมบุตรนาน ผลต่อความเสี่ยง endometriosis → <b>ลดความเสี่ยง</b>',
  'ทฤษฎีใดอธิบาย endometriosis ที่ปอดได้ดีที่สุด → <b>แพร่ทางหลอดเลือดและน้ำเหลือง</b>',
  'หญิง 24 ปี แม่เป็น endometriosis ปวดประจำเดือนมากขึ้น ภาพแรกที่ควรทำ → <b>transvaginal ultrasound</b>'])
R('SI133|Ro407|8',rec='ไม่ใช่ Risk factor ของ Endometriosis · 1.Low BMI · 2.Oligomenorrhea · 3.Heavy menstrual bleeding · 4.Alcohol',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–4 เหมือนไฟล์โจทย์ · <b>กรอบสี่เหลี่ยมแดงที่ 2.Oligomenorrhea</b> · ลายมือ: ติ๊กถูกที่ Low BMI, Heavy menstrual bleeding (→ Retrograde) และ Alcohol · ลายมือข้าง Oligomenorrhea: "ควรจะเป็น HMB มากกว่า" · สไลด์ Risk factors: Nulliparity · Low BMI · Prolonged estrogen exposure: early menarche, late menopause, short cycle, HMB · Familial history · Obstruction of menstrual flow (i.e. some Müllerian anomalies) · ลายมือบนสไลด์: Nulliparity "เวลา ♀ มีบุตร ; รกจะสร้าง P มาก (Anti-proliferative to endometrium) → ทำให้ไม่มี ปจด. ∴ คน nulliparity (ไม่มีบุตร) เลยเสี่ยง" · Low BMI "↑ genetic predisposing ให้เกิด endometriosis" · short cycle "เช่นในภาวะ anovulation โดยในรอบที่ไข่ไม่ตก ร่างกายจะมีแต่ E จึงเพิ่ม ค.เสี่ยง ก.เป็น endometriosis" · HMB "เพิ่ม ค.เสี่ยง ก.เกิด retrograde menstruation มากกว่าคนทั่วไป" · Obstruction "→ Sampson\'s theory" · เขียนเติมท้ายรายการ "• Alcohol"')
T('SI133|Ro407|8',['Pelvic pain & endometriosis'])

F('SI133|Ro407|9',
 interp='ถามปัจจัยที่<b>เพิ่ม</b>ความเสี่ยง endometriosis โดยช้อยอื่นล้วนทำให้<b>ประจำเดือนน้อยลงหรือไม่ตกไข่</b> → ใช้วิธีตัดตัวที่ป้องกันออก แล้วเหลือปัจจัยด้านพฤติกรรมเพียงตัวเดียว',
 why='Endometriosis เป็นโรคที่<b>พึ่ง estrogen</b> และเริ่มจากเลือดประจำเดือนไหลย้อน ตัวที่ลดจำนวนรอบหรือทำให้เยื่อบุบางจึงเป็นฝ่ายป้องกัน ทั้งการตั้งครรภ์ COC รอบห่าง และ menarche ช้า ส่วน<b>แอลกอฮอล์</b>เพิ่ม estrogen ในเลือดได้จากการเปลี่ยน metabolism ที่ตับและเพิ่ม aromatization meta-analysis ปี 2013 พบว่าผู้ดื่มเสี่ยงสูงขึ้นราว <b>1.2 เท่า</b> แม้เป็นข้อมูลเชิงสังเกตที่ยังพิสูจน์เหตุไม่ได้',
 tail='คีย์รุ่นพี่วง <b>4. Alcohol consumption</b> พิมพ์เหตุผลว่า “เชื่อมกับระดับ estrogen” ตรงกับไฟล์เฉลย D',
 wrong=dict(
  A='การตั้งครรภ์ทำให้<b>ขาดประจำเดือนและ progesterone สูง</b> เยื่อบุเปลี่ยนเป็น decidua จึงเป็นฝ่ายป้องกัน — ไม่มีสถานการณ์ใดที่การตั้งครรภ์เพิ่มความเสี่ยงโรคนี้ เพราะ<b>ยิ่งคลอดหลายครั้งความเสี่ยงยิ่งลด</b>',
  B='Oligomenorrhea คือรอบห่าง มีเลือดออก<b>น้อยครั้งต่อปี</b> โอกาสเลือดไหลย้อนจึงลด — จะถูกถ้าเป็นหญิงที่มี<b>รอบสั้นไม่เกิน 27 วัน</b>และเลือดออกนานเกิน 7 วัน ซึ่งเป็นรูปแบบประจำเดือนที่เพิ่มความเสี่ยงจริง',
  C='COC <b>กดการตกไข่และทำให้เยื่อบุบาง</b> เลือดน้อยลง ใช้เป็นยาแรกคุมอาการปวดของ endometriosis ด้วย — ไม่มีสถานการณ์ใดที่ COC จัดเป็นสาเหตุ เพราะ progestin ในเม็ดยา<b>ต้านการโตของเยื่อบุ</b>',
  E='Menarche ช้าทำให้<b>จำนวนรอบตลอดชีวิตน้อยลง</b> จึงเป็นปัจจัยป้องกัน — จะถูกถ้าเป็นหญิงที่มีประจำเดือนครั้งแรก<b>อายุ 9–10 ปี</b> คือ early menarche ซึ่งได้รับ estrogen และเลือดไหลย้อนนานกว่า'),
 trap='เลือก oligomenorrhea เพราะจำว่า anovulation ทำให้ estrogen เด่น — นั่นคือความเสี่ยงของ <b>endometrial hyperplasia/cancer</b> ไม่ใช่ endometriosis ซึ่งต้องอาศัย<b>เลือดประจำเดือนไหลย้อนซ้ำ ๆ</b>',
 summary=[
  'ในช้อยชุดนี้ <b>alcohol</b> เป็นตัวเดียวที่ข้อมูลโน้มไปทางเพิ่มความเสี่ยง ที่เหลือเป็นฝ่ายป้องกัน',
  'ปัจจัยเสี่ยงที่หลักฐานแน่นกว่า: <b>early menarche, รอบสั้น, HMB, nulliparity, ญาติสายตรง</b>',
  'ปัจจัยป้องกันในสไลด์: <b>multiparity, lactation, high BMI, กินผักผลไม้มาก</b>',
  'ให้นมบุตร → prolactin สูง → <b>กด HPO axis</b> → ไม่ตกไข่และไม่มีประจำเดือน',
  '<b>Anovulation + unopposed estrogen</b> เสี่ยง endometrial hyperplasia; <b>ประจำเดือนบ่อยและมาก</b>เสี่ยง endometriosis',
  'รักษาอาการปวดขั้นแรก: <b>NSAID ร่วมกับ COC หรือ progestin</b> เริ่มจากการวินิจฉัยทางคลินิกได้',
  'ESHRE 2022: ยากดฮอร์โมน<b>ไม่ช่วยเพิ่มโอกาสตั้งครรภ์</b> จึงไม่ให้เพื่อรักษาภาวะมีบุตรยาก'],
 opinion='เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูงในช้อยชุดนี้</b> — ตรงคีย์รุ่นพี่ที่วง alcohol และช้อยอื่นเป็นฝ่ายป้องกันทั้งหมด แต่ในเวชปฏิบัติ alcohol เป็น<b>ปัจจัยเสี่ยงอ่อน</b>จากงานสังเกต ไม่ใช่ตัวหลักที่ใช้คัดกรอง',
 mnemonic='<b>"ท้อง ยาคุม เมนส์ห่าง เมนส์มาช้า = กัน · เหล้า = เสี่ยง"</b>',
 guide='Berek & Novak\'s Gynecology 17th ed. (2025) — Endometriosis; Williams Gynecology 4th ed. (2020) — Endometriosis; ESHRE Guideline Endometriosis (2022)',
 variants=[
  'หญิง 26 ปี menarche 9 ปี รอบ 24 วัน เลือดออก 8 วัน เสี่ยงโรคใดเพิ่ม → <b>endometriosis</b>',
  'หญิง 45 ปี อ้วน รอบห่าง 3 เดือนมานาน เสี่ยงมะเร็งใด → <b>endometrial cancer จาก unopposed estrogen</b>',
  'หญิง 25 ปี endometriosis ปวดประจำเดือน ยังไม่อยากมีบุตร ยาแรก → <b>COC หรือ progestin ± NSAID</b>',
  'กลไกที่การให้นมบุตรลดความเสี่ยง endometriosis → <b>prolactin กด HPO axis จนไม่มีประจำเดือน</b>'])
R('SI133|Ro407|9',rec='Risk factor ของ Endometriosis (ไม่ได้จดซ้ำคนละข้อกับข้างบน) · 1.Oral contraceptive pills · 2.Pregnancy · 3.Oligomenorrhea · 4.Alcohol consumption · 5.Late menarche',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–5 เหมือนไฟล์โจทย์ · <b>วงแดงที่ 4. Alcohol consumption</b> · กากบาทเขียวที่ 1, 2, 3 · ตัวพิมพ์อธิบาย: "Alcohol consumption มีงานวิจัยที่ชี้ว่าช่วยเพิ่มความเสี่ยง (เชื่อมกับระดับ estrogen) จึงถือเป็นปัจจัยเสี่ยง" · สไลด์ Risk factors: Nulliparity · Low BMI · Prolonged estrogen exposure: early menarche, late menopause, short cycle, HMB · Familial history · Obstruction of menstrual flow (i.e. some Müllerian anomalies) · สไลด์ Protective factors: Multiparity · Lactation · High BMI · Diet high in vegetables and fruits (ติ๊กถูก) · ลายมือ: ลูกศรโยง Low BMI กับ High BMI "contraversy" · Lactation "เวลาให้นมบุตร → ↑Prolactin → ↓HPO axis → pseudomenopause" · High BMI "fat จะสร้าง E ได้มาก"')
T('SI133|Ro407|9',['Pelvic pain & endometriosis'])

F('SI133|Ro407|15',
 interp='วัยรุ่น 17 ปีมี <b>solid pelvic mass</b> ถามการตรวจ<b>แรก</b> → แม้ก้อนเนื้อตันในวัยนี้ชวนคิดถึง germ cell tumor แต่ลำดับต้องเริ่มจากการตัดการตั้งครรภ์ออกก่อน',
 why='หญิงที่มีประจำเดือนแล้วทุกคนที่มาด้วยก้อนในเชิงกรานต้องตรวจ <b>urine β-hCG ก่อน</b> เพราะมดลูกที่ตั้งครรภ์คลำเป็นก้อนกลางเชิงกรานได้ และ ectopic pregnancy ทำให้เกิดก้อนที่ปีกมดลูก ผลยังกำหนดว่าจะใช้รังสีหรือยาใดได้ จากนั้นทำ <b>pelvic ultrasound</b> แยกว่ามาจากมดลูกหรือรังไข่ ก้อนตันหรือถุงน้ำ แล้วจึงส่ง <b>AFP, β-hCG, LDH</b> เมื่อสงสัย malignant germ cell tumor ซึ่งเป็นมะเร็งรังไข่กลุ่มที่พบบ่อยสุดในวัยนี้',
 tail='คีย์รุ่นพี่วง <b>1. Urine pregnancy test</b> และเขียนว่าหลังตรวจครรภ์แล้วจึงทำ pelvic ultrasound ตรงกับไฟล์เฉลย B',
 wrong=dict(
  A='AFP, β-hCG, LDH ใช้แยก<b>ชนิดของ germ cell tumor</b> และติดตามหลังรักษา แต่ส่งหลังเห็นก้อนรังไข่ตันจากภาพแล้ว — จะถูกถ้าเป็นเด็กหญิง 15 ปี <b>UPT ลบ</b> และ US พบก้อนรังไข่เนื้อตัน 12 cm',
  C='CT มี<b>รังสีและให้รายละเอียดรังไข่ด้อยกว่า ultrasound</b> จึงไม่ใช่ตัวแรก ใช้ดูการแพร่กระจายก่อนผ่าตัด — จะถูกถ้าเป็นหญิง 17 ปี UPT ลบ US พบก้อนรังไข่ตันร่วมกับ <b>ascites และสงสัยแพร่กระจาย</b>',
  D='Diagnostic laparoscopy เป็นหัตถการรุกล้ำ และก้อนตันที่อาจเป็นมะเร็ง<b>เสี่ยงแตกจนเปลี่ยน stage</b> — จะถูกถ้าเป็นหญิง 17 ปี UPT ลบ ปวดท้องน้อยบิดรุนแรงเฉียบพลัน US สงสัย <b>ovarian torsion</b>',
  E='Ultrasound เป็น<b>ภาพแรก</b>ของก้อนในเชิงกรานจริง แต่ทำหลังรู้ผล β-hCG เพื่อแปลภาพถูก — จะถูกถ้าเป็นหญิง 17 ปี มีก้อนในเชิงกรานและ<b>ตรวจ UPT แล้วได้ผลลบ</b> จึงต้องแยกตำแหน่งและลักษณะก้อน'),
 trap='เห็นอายุ 17 กับคำว่า solid แล้วรีบตอบ tumor markers เพราะนึกถึง dysgerminoma — คำว่า <b>first</b> ถามลำดับ ให้ท่อง <b>UPT → US → markers</b> และอย่าข้าม UPT เพียงเพราะเป็นวัยรุ่น',
 summary=[
  'ก้อนในเชิงกรานของหญิงวัยมีประจำเดือน: <b>UPT → pelvic ultrasound → tumor markers ตามลักษณะก้อน</b>',
  'ก้อนรังไข่<b>เนื้อตันในวัยรุ่น</b>ให้คิดถึง germ cell tumor; ชนิดร้ายที่พบบ่อยสุดคือ <b>dysgerminoma</b>',
  'Markers: dysgerminoma → <b>LDH</b>; yolk sac → <b>AFP</b>; choriocarcinoma → <b>β-hCG</b>; immature teratoma → AFP อาจสูง',
  'Germ cell tumor ที่พบบ่อยสุดโดยรวมคือ <b>mature cystic teratoma</b> ซึ่งไม่ร้ายและมักเป็นถุงน้ำมีไขมัน',
  'วัยรุ่นที่ยังไม่มีเพศสัมพันธ์ใช้ <b>transabdominal ultrasound</b> ขณะกระเพาะปัสสาวะเต็มแทน TVS',
  'มะเร็ง germ cell ระยะแรก: <b>unilateral salpingo-oophorectomy + staging</b> เก็บมดลูกและรังไข่อีกข้าง',
  'ก้อนรังไข่ในเด็กที่มี<b>หน้าอกโตก่อนวัยหรือเลือดออก</b>ให้คิดถึง juvenile granulosa cell tumor'],
 opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และ ACOG PB 174 ที่ให้ตรวจการตั้งครรภ์ในหญิงวัยเจริญพันธุ์ที่มีก้อนปีกมดลูก ช้อย E (ultrasound) เป็นคู่แข่ง แต่เป็น<b>ขั้นถัดไป</b> ไม่ใช่ขั้นแรก',
 mnemonic='<b>"ก้อน + มีเมนส์ → ฉี่ก่อน (UPT) แล้วค่อยส่อง (US) แล้วค่อยเจาะ (marker)"</b>',
 guide='ACOG Practice Bulletin No. 174: Evaluation and Management of Adnexal Masses (2016); Berek & Novak\'s Gynecology 17th ed. (2025) — Adnexal masses; Williams Gynecology 4th ed. (2020)',
 variants=[
  'หญิง 17 ปี UPT ลบ US พบก้อนรังไข่ตัน 10 cm LDH สูง AFP ปกติ → <b>dysgerminoma</b>',
  'หญิง 19 ปี ก้อนรังไข่โตเร็ว AFP 5,000 ng/mL → <b>yolk sac tumor</b>',
  'หญิง 16 ปี ก้อนกลางเชิงกรานขนาด 14 สัปดาห์ UPT บวก ทำอะไรต่อ → <b>ultrasound ยืนยันการตั้งครรภ์</b>',
  'หญิง 18 ปี dysgerminoma ระยะ IA ข้างขวา อยากมีบุตร → <b>right salpingo-oophorectomy + staging</b>'])
R('SI133|Ro407|15',rec='17 ปี มาด้วย pelvic mass (solid) - appropriate investigation คือ · 1. Urine pregnancy test · 2. U/S · 3. CT',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–3 เหมือนไฟล์โจทย์ · <b>วงแดงที่ 1. Urine pregnancy test</b> · ตัวพิมพ์อธิบาย: "ในผู้หญิงวัยรุ่นหรือเจริญพันธุ์ทุกคนที่มาด้วย pelvic mass ก่อนการตรวจเพิ่มเติม ควรตรวจการตั้งครรภ์ (urine β-hCG) ด้วยเสมอในกรณีที่สงสัย หลังจากตรวจครรภ์แล้วจึงทำ pelvic ultrasound เพื่อจำแนกชนิดของ mass" · ลายมือ: ไม่มี')
T('SI133|Ro407|15',['Ovary','Onco'])

F('SI133|Ro407|32',
 interp='หญิง 27 ปี พบ<b>ก้อนถุงน้ำปีกมดลูก 10 cm</b> ถามขั้น<b>แรก</b>ของการสืบค้น โดยไม่มี ultrasound ในช้อย → ต้องเลือกการตรวจที่ทำก่อนทุกอย่างในวัยเจริญพันธุ์',
 why='ก้อนถุงน้ำในวัยเจริญพันธุ์ส่วนใหญ่เป็น <b>functional cyst, dermoid หรือ endometrioma</b> แต่ภาวะเกี่ยวกับครรภ์ต้องตัดออกก่อน เพราะ <b>ectopic pregnancy</b> และ corpus luteum ของครรภ์อ่อนก็เป็นก้อนปีกมดลูกได้ ทั้งยังเปลี่ยนแผนยา ภาพ และการผ่าตัด เมื่อ UPT ลบแล้วใช้ TVS ดู morphology ตาม IOTA ก้อน 10 cm ไม่น่ายุบเองและเสี่ยง <b>torsion</b> จึงมักจบที่ผ่าตัด ส่วน CA-125 ในวัยนี้จำเพาะต่ำ สูงได้จาก endometriosis, PID หรือประจำเดือน',
 tail='คีย์รุ่นพี่ทำตัวแดงที่ <b>1. UPT</b> พร้อมเขียนว่า “Mass ในผู้หญิงวัยเจริญพันธุ์ อย่าลืม Rule out pregnancy” ตรงกับไฟล์เฉลย D',
 wrong=dict(
  A='CA-125 มีประโยชน์ที่สุด<b>หลังหมดประจำเดือน</b> ในวัย 27 ปีให้ผลบวกลวงบ่อย จึงส่งหลังเห็นลักษณะน่าสงสัยจากภาพ — จะถูกถ้าเป็นหญิง <b>62 ปี</b> ก้อนรังไข่ 10 cm หลาย locule มี solid part ต้องคำนวณ RMI',
  B='Colonoscopy ใช้หา<b>มะเร็งลำไส้ปฐมภูมิ</b>เมื่อสงสัยก้อนรังไข่เป็น metastasis — จะถูกถ้าเป็นหญิง 55 ปี ก้อนรังไข่สองข้างเนื้อตัน <b>ถ่ายเป็นเลือด น้ำหนักลด</b> และ CEA สูงกว่า CA-125 มาก',
  C='CT มีรังสีและแยกรายละเอียดภายในถุงน้ำสู้ ultrasound ไม่ได้ ใช้ <b>ดูการแพร่กระจาย</b>ก่อนผ่าตัด — จะถูกถ้าเป็นหญิง 60 ปี TVS พบก้อนลักษณะมะเร็งร่วมกับ <b>ascites</b> และกำลังวางแผน staging',
  E='AFP, LDH ใช้เมื่อสงสัย malignant germ cell tumor ซึ่งมักเป็น<b>ก้อนเนื้อตันโตเร็ว</b>ในอายุไม่เกิน 30 ปี ไม่ใช่ถุงน้ำล้วน — จะถูกถ้าเป็นหญิง 20 ปี UPT ลบ US พบ<b>ก้อนรังไข่ตัน 12 cm</b>'),
 trap='ก้อนใหญ่ 10 cm ทำให้รีบคิดเรื่องมะเร็งแล้วเลือก CA-125 หรือ CT — ในหญิง<b>วัยเจริญพันธุ์</b>คำถาม first step มีคำตอบคงที่คือ <b>UPT</b> ไม่ว่าก้อนจะใหญ่แค่ไหน แล้วจึงตามด้วย TVS',
 summary=[
  'First step ของก้อนปีกมดลูกในวัยเจริญพันธุ์ = <b>pregnancy test</b>; ภาพแรก = <b>transvaginal ultrasound</b>',
  'ถุงน้ำ unilocular ผนังบางในวัยเจริญพันธุ์ <b>&lt;5 cm</b> มักยุบเอง ไม่ต้องติดตาม; <b>5–7 cm</b> ติดตามด้วย US',
  '<b>&gt;7–10 cm มีอาการ หรือไม่ยุบ</b> → พิจารณา MRI หรือผ่าตัด โดยเลือก cystectomy เก็บรังไข่',
  'CA-125 สูงลวงได้จาก <b>endometriosis, PID, fibroid, ตั้งครรภ์ และช่วงมีประจำเดือน</b>',
  'ภาพจำ: dermoid = <b>echogenic มีเงา</b>; endometrioma = <b>ground-glass</b>; hemorrhagic cyst = <b>ลายตาข่าย</b>',
  'ลักษณะน่ากังวล: <b>solid part, ≥4 papillary projections, flow แรง, ascites</b>',
  'ก้อนใหญ่ที่ปวดบิดฉับพลันร่วมกับคลื่นไส้ให้คิดถึง <b>torsion</b> → ผ่าตัดด่วน ไม่ต้องรอ marker'],
 opinion='เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และ ACOG PB 174 ไม่มี ultrasound ให้เลือก ช้อยอื่นทั้งหมดเป็นการตรวจที่ทำ<b>หลังรู้ผลครรภ์และเห็นภาพก้อนแล้ว</b> จึงไม่มีคู่แข่งจริง',
 mnemonic='<b>"วัยเจริญพันธุ์ + ก้อน = UPT มาก่อนเสมอ"</b>',
 guide='ACOG Practice Bulletin No. 174: Evaluation and Management of Adnexal Masses (2016); Berek & Novak\'s Gynecology 17th ed. (2025) — Adnexal masses; Williams Gynecology 4th ed. (2020)',
 variants=[
  'หญิง 27 ปี UPT ลบ ก้อน 10 cm TVS เห็นไขมันและเงา → <b>mature cystic teratoma ทำ cystectomy</b>',
  'หญิง 25 ปี UPT บวก ปวดท้องน้อย มดลูกว่าง ก้อนข้างรังไข่ → <b>ectopic pregnancy</b>',
  'หญิง 30 ปี ถุงน้ำ unilocular 4 cm ไม่มีอาการ → <b>ให้ความมั่นใจ มักยุบเอง</b>',
  'หญิง 65 ปี ถุงน้ำรังไข่ 6 cm มี septum ตรวจเลือดใดเพื่อคิด RMI → <b>CA-125</b>'])
R('SI133|Ro407|32',rec='27 years old woman present with 10cm cystic mass at adnexa. What is first step of investigation · 1.UPT · 2.CA125 · 3.AFP, LDH · 4.Colonoscopy · 5.CT',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–5 เหมือนไฟล์โจทย์ · <b>ตัวอักษรสีแดงที่ 1.UPT</b> · ตัวพิมพ์แดง: "Mass ในผู้หญิงวัยเจริญพันธุ์ อย่าลืม Rule out pregnancy" · ลายมือ: ไม่มี')

F('SI133|Ro408|9',
 interp='พบ<b>ถุงน้ำปีกมดลูกสองข้าง</b>จาก TVS คู่สมรสทำหมันแล้ว ไม่บอกอายุและไม่มีลักษณะมะเร็ง → ถามว่าควรผ่าตัดแบบใด หัวใจคือ<b>เก็บรังไข่ไว้สร้างฮอร์โมน</b>',
 why='ถุงน้ำที่ดูไม่ร้ายในวัยก่อนหมดประจำเดือน เมื่อมีข้อบ่งชี้ผ่าตัด (ใหญ่ มีอาการ หรือไม่ยุบ) ให้ทำ <b>ovarian cystectomy</b> เอาเฉพาะถุงน้ำออกและเก็บเนื้อรังไข่ คำว่า vasectomy ชวนคิดว่าไม่ต้องการบุตรแล้วจึงตัดรังไข่ได้ แต่รังไข่ยังสร้าง estrogen การทำ BSO ก่อนวัยทำให้เกิด <b>surgical menopause</b> เพิ่มความเสี่ยงกระดูกพรุนและโรคหัวใจหลอดเลือด ส่วนก้อนสองข้างในวัย<b>ใกล้หรือหลังหมดประจำเดือน</b>จึงโน้มไปทาง BSO',
 tail='คีย์รุ่นพี่ทำตัวแดงทั้ง <b>cystectomy 2 ข้าง</b> และ BSO โดยแยกตามอายุ ส่วนไฟล์เฉลยเลือก C',
 wrong=dict(
  A='ตัดมดลูกพร้อม BSO เกินจำเป็นเมื่อยังไม่มีมะเร็งหรือโรคของมดลูก และเพิ่ม<b>ภาวะแทรกซ้อนกับเวลาฟื้นตัว</b> — จะถูกถ้าเป็นหญิง 60 ปี ก้อนรังไข่สองข้าง <b>frozen section เป็น carcinoma</b> ต้องทำ staging surgery',
  B='ถุงน้ำอาจเป็น functional cyst ที่รอดูได้ แต่ต้อง<b>นัดทำ ultrasound ซ้ำ</b> การไม่ติดตามเลยในก้อนสองข้างไม่ปลอดภัย — จะถูกถ้าเป็นหญิง 28 ปี ถุงน้ำ <b>unilocular ผนังบาง 2–3 cm</b> ไม่มีอาการ',
  D='BSO ตัดฮอร์โมนทันทีและยังไม่มีหลักฐานมะเร็ง จึงไม่เหมาะกับวัยก่อนหมดประจำเดือน — จะถูกถ้าเป็นหญิง <b>58 ปีหมดประจำเดือนแล้ว</b> มีถุงน้ำรังไข่ซับซ้อนสองข้างและต้องผ่าเพื่อวินิจฉัย',
  E='ตัดท่อนำไข่สองข้าง<b>ไม่ได้เอาถุงน้ำที่รังไข่ออก</b> และใช้เพื่อทำหมันหรือลดเสี่ยงมะเร็ง ซึ่งสามีทำหมันแล้ว — จะถูกถ้าเป็นหญิง 32 ปี ก้อนปีกมดลูกสองข้างเป็น <b>hydrosalpinx</b> ก่อนทำ IVF'),
 trap='คำว่า<b>สามีทำหมันแล้ว</b>หลอกให้คิดว่าไม่ต้องใช้รังไข่จึงตัด BSO — การไม่อยากมีบุตร<b>ไม่เท่ากับ</b>ไม่ต้องการฮอร์โมน ให้ตัดสินจาก<b>อายุ/ภาวะหมดประจำเดือน</b>และลักษณะมะเร็งจากภาพ',
 summary=[
  'ถุงน้ำไม่ร้ายในวัยก่อนหมดประจำเดือนที่ต้องผ่า → <b>cystectomy เก็บรังไข่</b> โดยส่องกล้องเป็นหลัก',
  'สองข้าง + <b>peri/postmenopause</b> → ประเมินมะเร็งด้วย TVS + CA-125 แล้วมักทำ <b>BSO</b>',
  'BSO ก่อนวัยหมดประจำเดือน → <b>vasomotor symptoms, กระดูกพรุน, เสี่ยงโรคหัวใจ</b> และควรได้ฮอร์โมนทดแทนถ้าไม่มีข้อห้าม',
  'ถุงน้ำสองข้างที่ไม่ร้าย: <b>endometrioma, dermoid (สองข้างราว 10–15%), theca lutein cyst</b>',
  'Theca lutein cyst เกิดจาก <b>hCG สูง</b> เช่น mole หรือแฝด → ยุบเองเมื่อ hCG ลด ไม่ต้องผ่า',
  'ก่อนผ่าทุกราย: <b>UPT, ดู morphology, ส่ง marker เมื่อสงสัยมะเร็ง</b>',
  'สงสัยมะเร็ง → <b>ห้ามทำถุงน้ำแตก</b> เอาออกทั้งก้อน ส่ง frozen section และปรึกษา gynecologic oncologist'],
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลาง</b> — คีย์รุ่นพี่ให้ได้ทั้ง cystectomy (วัยเจริญพันธุ์) และ BSO (ใกล้หรือหลังหมดประจำเดือน) โจทย์ไม่บอกอายุและขนาด ในทางปฏิบัติถุงน้ำเล็กลักษณะดี<b>ควรติดตามด้วย US ก่อนผ่า</b>',
 mnemonic='<b>"ยังมีเมนส์ = เลาะถุง เก็บไข่ · หมดเมนส์ = เอาไข่ออก"</b>',
 guide='ACOG Practice Bulletin No. 174: Evaluation and Management of Adnexal Masses (2016); Berek & Novak\'s Gynecology 17th ed. (2025) — Benign ovarian disease; Williams Gynecology 4th ed. (2020)',
 variants=[
  'หญิง 29 ปี molar pregnancy ถุงน้ำรังไข่หลาย locule สองข้าง → <b>theca lutein cyst รักษา mole แล้วยุบเอง</b>',
  'หญิง 34 ปี endometrioma สองข้าง 5 cm ปวดมาก เตรียมผ่า ต้องคุยเรื่องใด → <b>ovarian reserve อาจลด</b>',
  'หญิง 42 ปี ทำ BSO จาก endometriosis รุนแรง หลังผ่าควรพิจารณา → <b>ฮอร์โมนทดแทน</b>',
  'หญิง 57 ปี ถุงน้ำสองข้างซับซ้อน CA-125 สูงมาก → <b>ส่งต่อ gynecologic oncologist</b>'])
R('SI133|Ro408|9',rec='แฟนทำหมันแล้ว ตัวเรา TVS เจอ cystic lesion at adenexa 2 ข้างเลย ทำอะไรดี · 1. cystectomy 2 ข้าง · 2. salpingectomy 2 ข้าง · 3. BSO · 4. Hysterectomy with BSO',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–4 เหมือนไฟล์โจทย์ · <b>ตัวหนาแดงที่ 1. cystectomy 2 ข้าง และ 3. BSO</b> · ตัวพิมพ์แดง: "ข้อนี้จำเป็นต้องดูอายุประกอบด้วย ถ้าเกิดเป็น reproductive age อยู่ก็สงสัย benign มากกว่าอาจจะเป็น functional cyst ถ้าแบบนี้ก็ควรทำ cystectomy 2 ข้างก็พอ ถึงไม่อยากมีลูกแต่ก็ยังไม่ควรทำ BSO เพื่อ preserve hormone function ไว้ก่อนไม่งั้นทำ BSO ก็จะทำให้เกิด early menopause ถ้าเป็น postmenopause/perimenopause มี bilateral lesion ก็จะเริ่มสงสัย malignancy มากขึ้นอันนี้ก็ควรทำ BSO แต่จะยังไม่ทำ hysterectomy ถ้าแค่สงสัยยังไม่ confirm malignancy ไปถาม อ. มาแล้วถ้าสำหรับการ treatment BSO อย่างเดียวพอแล้ว ตัด uterus ออกไปไม่ได้ช่วยอะไรกับตัวโรคและเสี่ยง complication จากการผ่าตัด + recovery time สูงขึ้น แต่ในชีวิตจริงเห็น TAH BSO เยอะเพราะคุยกับคนไข้ก่อนแล้วคนไข้อยากให้เอาออกเพิ่มเองเฉยๆแต่ในทางการแพทย์ไม่มี indication นะ" · ลายมือ: ไม่มี')

F('SI133|Ro408|10',
 interp='ถุงน้ำปีกมดลูก<b>สองข้างมีเลือดออกในก้อน</b> ไม่บอกอายุและสัญญาณชีพ → ถือว่าอาการคงที่เพราะยังทำ TVS ได้ ถามขั้นถัดไป คือ<b>ประเมินความเสี่ยงมะเร็ง</b>ก่อนเลือกวิธีรักษา',
 why='เลือดในถุงน้ำพบได้ทั้ง hemorrhagic corpus luteum, endometrioma และเนื้องอกรังไข่ เมื่อเป็น<b>สองข้างและ complex</b> ในรายที่คงที่ ให้ประเมินมะเร็งด้วย <b>RMI = U × M × CA-125</b> โดย U จากภาพ 5 อย่าง (multilocular, solid, bilateral, ascites, metastasis) ให้ 0, 1 หรือ 3 และ M = 1 ก่อนหรือ 3 หลังหมดประจำเดือน ค่า <b>&gt;200 เสี่ยงสูง</b> จึงทำ CT และส่ง gynecologic oncologist CA-125 จึงเป็นตัวที่กำหนดทางเดินต่อ',
 tail='คีย์รุ่นพี่ทำตัวแดงที่ <b>3. CA125, CA19-9</b> และเขียนว่า “ต้องดูอายุในโจทย์” ตรงกับไฟล์เฉลย E',
 wrong=dict(
  A='การปรึกษา gynecologic oncologist ทำเมื่อประเมินแล้ว<b>เสี่ยงมะเร็งสูง</b> จึงเป็นขั้นหลังได้ CA-125 — จะถูกถ้าเป็นหญิง 63 ปี ก้อนสองข้างมี solid part, ascites และ <b>RMI 600</b>',
  B='รอ 1 ปีนานเกินไปสำหรับก้อน complex ที่ยังไม่รู้ชนิด hemorrhagic cyst ปกตินัดซ้ำราว <b>6–12 สัปดาห์</b> — จะถูกถ้าเป็นหญิง 35 ปี ถุงน้ำ <b>unilocular ผนังบาง 6 cm</b> คงที่ ไม่มีอาการ และต้องติดตามรายปี',
  C='CT ให้รายละเอียดภายในก้อนรังไข่สู้ TVS ไม่ได้ จึงเก็บไว้<b>ดูการแพร่กระจาย</b>หลัง RMI สูง — จะถูกถ้าเป็นหญิง 60 ปี TVS พบก้อนมะเร็งรังไข่และ<b>CA-125 สูงมาก</b> กำลังวางแผนผ่าตัด staging',
  D='ผ่าตัดห้ามเลือดใช้เมื่อ<b>เลือดยังออกหรือปวดไม่หาย</b> และการเลาะก้อนที่ยังไม่ตัดมะเร็งเสี่ยงทำให้แตก — จะถูกถ้าเป็นหญิง 26 ปี UPT ลบ hemorrhagic cyst แตก <b>Hb ลดลงต่อเนื่อง</b> แต่ความดันยังคงที่'),
 trap='คำว่า bleeding ทำให้รีบเลือกผ่าตัดหยุดเลือด — ให้แยก <b>เลือดในถุง</b> (คงที่ ประเมินต่อได้) กับ <b>เลือดในช่องท้อง</b> (ไม่คงที่ ต้องผ่าทันที) และดูอายุก่อนส่ง CA-125 เพราะวัยเจริญพันธุ์มีผลบวกลวงสูง',
 summary=[
  '<b>RMI = U × M × CA-125</b>; U = 0/1/3, M = 1 (ก่อน) หรือ 3 (หลังหมดประจำเดือน); <b>&gt;200</b> ส่ง onco',
  'Ultrasound score 5 อย่าง: <b>multilocular, solid, bilateral, ascites, metastasis</b>',
  'Hemorrhagic cyst: <b>ลายตาข่าย (reticular) ไม่มี flow ข้างใน</b> มักยุบเองใน 6–12 สัปดาห์',
  'วัยเจริญพันธุ์ คงที่ ก้อน <b>&lt;7 cm</b> ไม่มีลักษณะมะเร็ง → conservative และ US ซ้ำ',
  '<b>Vital signs ไม่คงที่</b> หรือ hemoperitoneum มาก → resuscitate และผ่าตัดทันทีโดยไม่รอ marker',
  'CA19-9 สูงได้ใน <b>mucinous tumor และ dermoid</b>; CA-125 เด่นใน <b>serous carcinoma</b>',
  'CA-125 ปกติ<b>ไม่ตัดมะเร็งระยะแรก</b> เพราะ stage I พบค่าสูงเพียงราวครึ่งเดียวของผู้ป่วย'],
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจปานกลาง</b> — ตรงคีย์รุ่นพี่ (CA125, CA19-9) ซึ่งตั้งบนสมมติฐานว่าคงที่และหมดประจำเดือน ถ้าเป็นวัยเจริญพันธุ์ คีย์เองก็เขียนว่าก้อน &lt;7 cm <b>ปล่อยไว้ได้</b>และนัด US ซ้ำ',
 mnemonic='<b>"คงที่ = คิด RMI · ไม่คงที่ = เข้าห้องผ่าตัด"</b>',
 guide='ACOG Practice Bulletin No. 174: Evaluation and Management of Adnexal Masses (2016); RCOG Green-top Guideline No. 34: Ovarian cysts in postmenopausal women (2016); Berek & Novak\'s Gynecology 17th ed. (2025)',
 variants=[
  'หญิง 60 ปี ก้อนสองข้างมี solid part CA-125 = 50 คิด RMI → <b>3 × 3 × 50 = 450 เสี่ยงสูง</b>',
  'หญิง 27 ปี ถุงน้ำ 4 cm ลายตาข่าย ไม่มี flow ข้างใน ปวดเล็กน้อย → <b>US ซ้ำ 6–12 สัปดาห์</b>',
  'หญิง 30 ปี ถุงน้ำแตก BP 80/50 เลือดเต็มท้อง UPT ลบ → <b>ผ่าตัดด่วน</b>',
  'หญิง 48 ปี ก้อนรังไข่ mucinous หลาย locule marker ที่มักสูง → <b>CA19-9 และ CEA</b>'])
R('SI133|Ro408|10',rec='TVS เจอ cystic lesion at adnexa 2 ข้าง เหมือนข้อบน แต่รอบนี้เหมือนจะเจอ sign ว่ามี bleed ในก้อนด้วย ทำอะไรดี · 1. laparoscopic cystectomy stop bleed · 2. Consult onco gyne · 3. CA125, CA19-9 · 4. CT',
 key_='ตัวพิมพ์: โจทย์และช้อย 1–4 เหมือนไฟล์โจทย์ · <b>ตัวหนาแดงที่ 3. CA125, CA19-9</b> · ใต้ช้อย: "ต้องดูอายุในโจทย์" · ตัวพิมพ์แดง: "ดูอายุเหมือนเดิม ละอันนี้ต้องดู clinical คนไข้อีกทีว่าที่ bleed ในก้อนคือ bleed จน V/S unstable เลยมั้ยแต่เดาว่าถ้าจากโจทย์มานั่งทำ TVS ได้อยู่ก็น่าจะ stable แหละ ละถ้า bleed จน unstable สิ่งที่ควรทำคือ Explor lap ไปเลยไม่ควรทำ laparo ข้อ 1 ไม่น่าตอบได้เลยไม่น่ามีคำตอบ" · แผนภูมิที่แปะ (Ovarian cyst on ultrasound): Premenopausal → &lt;5 cm simple asymptomatic: reassurance no further action required; 5–7 cm simple asymptomatic: repeat ultrasound 3–4 months → no change or decrease in size / increase in size or symptomatic; &gt;7 cm symptomatic complex in nature: referral gynaecologist · Postmenopausal → Ca125 and calculate RMI → RMI &lt;25 (&lt;5cm, simple, unilateral, Ca125 &lt;30): surveillance repeat USS and Ca125 3–4 months; RMI 25–200: referral gynaecologist/gynae onc for laparoscopy; RMI &gt;200: referral gynae onc for staging laparotomy · ตัวพิมพ์แดงต่อ: "ถ้าเป็น reproductive age ให้ดูขนาด cyst อีกทีถ้าไม่มีอาการ + น้อยกว่า 7 cm ก็ทำ conservative treatment ได้ถึงเป็น hemorrhagic cyst ก็ไม่ต้องทำอะไรปล่อยไว้ได้ ถ้าก้อนเกิน 7 cm จะเสี่ยง torsion อันนี้ก็ควรทำ cystectomy ถ้าเป็น postmenopausal อันนี้ควรเจาะ CA125 เพื่อมาคำนวน RMI ดูแนวโน้มว่าน่าจะเป็น malignancy ขนาดไหน ถึงเป็น tumor marker แต่ใน ovarian cyst เอามาใช้ predict malignancy ได้นะตามรูปบน ถ้าคำนวน RMI แล้วโอกาส malignancy สูงค่อยทำ CT กับ consult gyne onco ต่อ" · ลายมือ: ไม่มี')

F('SI133|Ro408|11',
 interp='ถามลักษณะ ultrasound ของก้อนปีกมดลูกที่<b>เป็นข้อบ่งชี้ให้ผ่าตัด</b> → แปลว่าให้หา <b>malignant feature</b> แล้วตัดลักษณะที่ไม่ร้ายหรือขนาดที่ยังติดตามได้ออก',
 why='มะเร็งรังไข่สร้าง<b>หลอดเลือดใหม่ผิดปกติ ความต้านทานต่ำ</b> จึงเห็น flow แรงใน Doppler ตาม <b>IOTA simple rules</b> ลักษณะร้าย (M) คือ irregular solid tumor, ascites, papillary ≥4 อัน, irregular multilocular-solid ≥100 mm และ <b>very strong flow (color score 4)</b> ส่วนลักษณะดี (B) คือ unilocular, solid ส่วนใหญ่สุด &lt;7 mm, acoustic shadow, smooth multilocular &lt;100 mm และ<b>ไม่มี flow</b> ก้อนที่มีลักษณะร้ายไม่ควรรอดู ต้องผ่าเพื่อได้ชิ้นเนื้อ',
 tail='คีย์รุ่นพี่ทำตัวหนาแดงทั้ง <b>vascular flow ใน Doppler</b> และ bilat ส่วนไฟล์เฉลยเลือก Doppler ข้อเดียว',
 wrong=dict(
  A='ก้อนสองข้างเป็น<b>คะแนนหนึ่งใน RMI</b> แต่ไม่อยู่ใน IOTA และพบบ่อยในโรคไม่ร้าย เช่น endometrioma หรือ theca lutein cyst — จะถูกถ้าเป็นหญิง 65 ปี ก้อนสองข้างร่วมกับ <b>solid part และ CA-125 สูง</b> จน RMI &gt;200',
  B='ขนาด 5 cm ยังเล็กพอจะ<b>ติดตามด้วย ultrasound</b>ในวัยก่อนหมดประจำเดือน รุ่นพี่เขียนว่าต้องมากกว่า 7 cm — จะถูกถ้าเป็นหญิง 30 ปี ถุงน้ำ <b>11 cm ไม่ยุบ</b>หลังติดตามและเริ่มปวดถ่วง',
  D='Unilocular คือถุงเดียวไม่มีผนังกั้น เป็น <b>B-feature ของ IOTA</b> โอกาสมะเร็งต่ำมากและมักเป็น functional cyst — ไม่มีสถานการณ์ใดที่ความเป็น unilocular เองชี้ให้ผ่า เพราะเป็น<b>ลักษณะไม่ร้าย</b> ต้องมีอาการหรือขนาดใหญ่ร่วม',
  E='ผนังบางเรียบเป็นลักษณะของ <b>simple cyst</b> ที่ไม่ร้าย ต่างจากผนังหนาไม่เรียบที่น่าสงสัย — ไม่มีสถานการณ์ใดที่ผนังบางเป็นข้อบ่งชี้ผ่าตัด เพราะยิ่ง<b>บางเรียบยิ่งโน้มไปทางติดตาม</b>ได้'),
 trap='ลังเลระหว่าง bilateral กับ Doppler flow เพราะเป็นลักษณะร้ายทั้งคู่ — ให้ถามว่าใช้เกณฑ์ใด: <b>RMI นับ bilateral แต่ไม่นับ flow</b> ส่วน <b>IOTA นับ flow แต่ไม่นับ bilateral</b> เมื่อถามภาพล้วนจึงยึด IOTA',
 summary=[
  'IOTA <b>M-features</b>: irregular solid, ascites, papillary ≥4, irregular multilocular-solid ≥10 cm, <b>color score 4</b>',
  'IOTA <b>B-features</b>: unilocular, solid &lt;7 mm, acoustic shadow, smooth multilocular &lt;10 cm, <b>no flow</b>',
  'แปลผล: มี M อย่างเดียว = <b>ร้าย</b>; มี B อย่างเดียว = <b>ไม่ร้าย</b>; มีทั้งคู่หรือไม่มีเลย = สรุปไม่ได้',
  'RMI ultrasound score: <b>multilocular, solid, bilateral, ascites, metastasis</b> (ไม่มี Doppler)',
  'ข้อบ่งชี้ผ่าตัด: <b>สงสัยมะเร็ง, torsion/แตก, มีอาการ, ใหญ่ขึ้นหรือไม่ยุบ</b>',
  'Flow พบได้ในก้อนไม่ร้าย เช่น <b>corpus luteum แบบ ring of fire</b> จึงต้องดูตำแหน่งและความแรง',
  'สงสัยมะเร็ง → <b>ผ่าตัดโดย gynecologic oncologist</b> ไม่เจาะดูดถุงน้ำ เพราะเซลล์อาจกระจาย'],
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลาง</b> — คีย์รุ่นพี่เขียนว่า “ควรจะตอบได้ทั้ง 2 ข้อ” คือ C และ A (bilat) ขึ้นกับเกณฑ์ แต่ flow แรงเป็น <b>M-feature ของ IOTA โดยตรง</b> ขณะที่ก้อนสองข้างไม่ร้ายพบได้บ่อย จึงเลือก C',
 mnemonic='<b>"IOTA ดู flow · RMI ดู bilateral"</b>',
 guide='ACOG Practice Bulletin No. 174: Evaluation and Management of Adnexal Masses (2016); IOTA simple rules (Timmerman 2008); Berek & Novak\'s Gynecology 17th ed. (2025) — Adnexal masses',
 variants=[
  'หญิง 58 ปี ก้อน multilocular-solid ขอบขรุขระ 12 cm มี ascites → <b>IOTA malignant ส่ง gyne onco</b>',
  'หญิง 28 ปี ถุงน้ำผนังหนา flow รอบวงแบบ ring of fire หลังตกไข่ → <b>corpus luteum</b>',
  'หญิง 24 ปี ก้อนมี acoustic shadow และไขมัน → <b>dermoid cyst (B-feature)</b>',
  'หญิง 33 ปี ถุงน้ำ unilocular ผนังบาง 6 cm ไม่มี flow ไม่ปวด → <b>ติดตามด้วย ultrasound</b>'])
R('SI133|Ro408|11',rec='เจอ sign อะไรใน U/S adnexa ที่เป็น indication ที่นำไปสู่การผ่า · 1. bilat · 2. ใหญ่ 5 cm · 3. มี vascular flow ใน Doppler · 4. Unilonulated · 5. Thin wall',
 key_='ตัวพิมพ์: โจทย์เหมือนไฟล์โจทย์ · <b>1. bilat (ตัวหนาแดง) "malignant feature"</b> · 2. ใหญ่ 5 cm "ต้องมากกว่า 7 cm" · <b>3. มี vascular flow ใน Doppler (ตัวหนาแดง) "malignant feature"</b> · 4. Uniloculated "benign feature" · 5. Thin wall "benign feature" · ตัวพิมพ์แดง: "มันควรจะตอบได้ทั้ง 2 ข้อนะอาจจะต้องดูโจทย์เต็มอีกทีว่า indication ที่ผ่าคืออิงจากเกณฑ์ไรมั้ย ถ้าคำนวณ RMI จะเอา bilat มาคิดแต่ไม่มี vascular flow ส่วน IOTA simple rule มี vascular flow แต่ไม่มี bilat" · สไลด์ศิริราช "Ovarian masses" ภาพ US ฝั่ง Benign 4 ภาพ ลายมือ: "unilat" "unilobular cyst" "septum [อ่านไม่ออก]" "vascular growth : low [อ่านไม่ออก]" · ฝั่ง Malignant 6 ภาพ ลายมือ: "multilobulated cyst" "[อ่านไม่ออก]" "solid component" "high grow vascular" "bilat" "cul de sac nodule" · สไลด์ RMI: CA 125 can be raised in menstruation, pregnancy, uterine fibroids, endometriosis &amp; adenomyosis, pelvic inflammatory disease, liver cirrhosis, pancreatitis, cancer · RMI = CA125 x U x M; U= 0 (ultrasound score 0), U= 1 (score 1), U= 3 (score 2-5); M=1 premenopausal, M=3 postmenopausal; Ultrasound Score: Multilocular cysts, Solid areas, Bilateral lesions, Ascites, Metastases; RMI &gt; 200 requires specialist consultation. At RMI 200, 78% of ovarian cancer can be detected and it is 87% accurate. (RCOG Guideline 62) · สไลด์ The IOTA simple rules — Malignant: Irregular solid, Irregular multilocular solid ≥100 mm, ≥4 papillations, Ascites, Very rich vascularization Color score = 4 · Benign: Unilocular cyst, Smooth multilocular cyst &lt;100 mm, Largest solid component &lt;7 mm, Shadows, No detectable flow (Color score = 1)')
T('SI133|Ro408|11',['Ovary','Onco'])
save('A6_1')
