import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
POP="ACOG Practice Bulletin No. 214: Pelvic Organ Prolapse (2019); Berek & Novak's Gynecology 17th ed. (2025) — Pelvic organ prolapse; Williams Gynecology 4th ed. (2020) — Pelvic organ prolapse"
UI="ACOG Practice Bulletin No. 155: Urinary Incontinence in Women (2015); Berek & Novak's Gynecology 17th ed. (2025) — Lower urinary tract disorders; Williams Gynecology 4th ed. (2020) — Urinary incontinence"
K='SI133|Ro401|11'
F(K,
interp="หญิงหมดระดู 66 ปี POP-Q จุดต่ำสุดคือ <b>Aa และ Ap = 0 (ระดับ hymen)</b> = stage II และ<b>ไม่มีข้อมูลว่ามีอาการ</b> — ถามการดูแล ซึ่งตัดสินจากอาการ ไม่ใช่จากตัวเลข stage อย่างเดียว",
why="POP-Q ใช้ hymen เป็นศูนย์ จุดที่ยื่นต่ำสุดอยู่ในช่วง <b>−1 ถึง +1 cm = stage II</b> prolapse มักเริ่มมีอาการก้อนตุงเมื่อเลย hymen ออกมา ที่ระดับ 0 หลายคนจึงไม่รู้สึกอะไร โรคนี้<b>ไม่อันตรายต่อชีวิต</b>และจำนวนมากคงที่หรือดีขึ้นเอง หลักคือไม่มีอาการ → สังเกตอาการ ร่วมกับ pelvic floor muscle training ลดน้ำหนัก และรักษาท้องผูก เมื่อมีก้อนกวนใจ ปัสสาวะไม่สุด หรือมีแผล จึงเสนอ <b>pessary หรือผ่าตัด</b>",
tail="ไฟล์เฉลย E ตรงกับรุ่นพี่ที่ตอบ <b>Observe</b> และจดว่า \"ดูไม่มีอาการ คิด POP Q ได้ stage 2\"",
wrong={
"A":"การผ่าตัดใส่ <b>mesh</b> ทางช่องคลอดเสี่ยง mesh โผล่ ปวด และเจ็บเวลาร่วมเพศ จึงไม่ใช่ทางเลือกแรก ยิ่งไม่มีอาการยิ่งไม่ควร — จะถูกถ้าเป็นหญิง 60 ปี <b>vault prolapse เป็นซ้ำ</b>หลังซ่อมแล้ว เลือก sacrocolpopexy ด้วย mesh ทางหน้าท้อง",
"B":"Anterior colporrhaphy ซ่อมเฉพาะ<b>ผนังหน้า (cystocele)</b> ทำเมื่อมีอาการและเลือกผ่าตัด อีกทั้งรายนี้ผนังหลังลงมาระดับเดียวกัน — จะถูกถ้าเป็นหญิง 58 ปี ก้อนตุงกวนใจ <b>Ba +3 ผนังอื่นปกติ</b> และไม่ต้องการ pessary",
"C":"Vaginal hysterectomy ใช้เมื่อ<b>มดลูกหย่อนมีอาการ</b>และต้องเย็บยึดยอดช่องคลอดร่วมด้วย รายนี้ไม่มีข้อมูลว่า apical หย่อน — จะถูกถ้าเป็นหญิง 64 ปี แข็งแรง <b>C +4 ก้อนออกมาทั้งวัน</b> และเลือกผ่าตัด",
"D":"Pessary เป็นทางเลือกแรกของคนที่<b>มีอาการ</b> แต่ต้องถอดล้างและอาจเกิดแผลหรือตกขาว จึงไม่ใส่ให้คนที่สบายดี — จะถูกถ้าเป็นหญิง 72 ปี <b>รู้สึกก้อนตุงถ่วง</b> เดินไม่สะดวก และไม่อยากผ่าตัด"},
trap="เห็นตาราง POP-Q แล้วคิดว่าต้องรักษาเพราะเป็น stage II — ให้ถามก่อนว่า<b>มีอาการกวนใจไหม</b> stage บอกระดับการยื่น แต่<b>อาการเป็นตัวสั่งการรักษา</b> ไม่มีอาการ = observe ได้แม้ถึง hymen",
summary=[
"POP ที่<b>ไม่มีอาการ → observe</b> ร่วมกับ pelvic floor muscle training และแก้ปัจจัยเสี่ยง",
"POP-Q stage: <b>I เหนือ −1 cm, II ระหว่าง −1 ถึง +1, III เกิน +1, IV ≥ TVL −2 cm</b>",
"จุดวัด: <b>Aa/Ba ผนังหน้า, Ap/Bp ผนังหลัง, C/D ยอด</b> และ gh, pb, tvl; ค่าลบ = ยังอยู่เหนือ hymen",
"อาการมักเริ่มเมื่อก้อน<b>ถึงหรือเลย hymen</b>: ก้อนตุง ถ่วง ปัสสาวะไม่สุด ต้องใช้นิ้วดันช่วยถ่าย",
"มีอาการ → เสนอ <b>pessary</b> ได้แทบทุก stage หรือผ่าตัดตามความต้องการ",
"ต้องรักษาแม้ไม่มีก้อนกวนใจ เมื่อมี <b>urinary retention, hydronephrosis</b> หรือแผลที่ก้อน",
"นัดติดตามตามอาการ และให้<b>กลับมาเมื่อก้อนโต ปัสสาวะลำบาก</b> หรือมีเลือดออกจากก้อน"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจปานกลางถึงสูง</b> — ตรงคีย์รุ่นพี่และ ACOG PB 214 · รุ่นพี่เองก็เขียนว่ามีอาการก็ใส่ pessary · ตัวเลขที่จดน่าจะคลาด เพราะ <b>Ba ต้องไม่อยู่สูงกว่า Aa</b> แต่ stage ไม่เปลี่ยน",
mnemonic="<b>\"POP ไม่บ่น ไม่ต้องทำ · บ่นเมื่อไร pessary ก่อน\"</b>",
guide=POP,
variants=[
"POP-Q: Ba −2, C −6, Bp −3, TVL 9 → <b>stage I</b>",
"POP-Q: C +7, TVL 8 มดลูกออกมาทั้งหมด → <b>stage IV (procidentia)</b>",
"หญิง 70 ปี ก้อนยื่น stage III ไม่รู้สึกกวนใจ แต่ ultrasound พบ hydronephrosis สองข้าง → <b>ต้องลดก้อนด้วย pessary หรือผ่าตัด</b>",
"หญิง 50 ปี prolapse stage I ขอวิธีดูแลตัวเอง → <b>pelvic floor muscle training</b> และเลี่ยงการเบ่ง"])
R(K,
rec='ตัวพิมพ์: "11. 66 year old woman, menopause, POP-Q: Aa 0, Ba −1, Ap 0, Bp −1, TVL 7 (ของจริงเป็นตาราง 9 ช่อง)-&gt; management??" · ช้อย: 1. Observe · 2. Passery insertion · 3. Anterior colporrhaphy · ไม่มีลายมือหรือไฮไลต์',
key_='โจทย์เดียวกัน · <b>1. Observe</b> (ตัวแดง = คำตอบ) ตามด้วยข้อความ "ดูไม่มีอาการ คิด POP Q ได้ stage 2 เอาจริงๆน่าจะ conservative แต่ก้อนก็ถึง hymen แล้วอ่ะ55555แล้วแต่ศรัทธา มีอาการก็ใส่ passery เอา" · 2. Passery insertion · 3. Anterior colporrhaphy')

K='SI133|Ro401|28'
F(K,
interp="ผู้หญิง<b>ไอแล้วปัสสาวะเล็ด</b> (stress) และยัง<b>รู้สึกปวดปัสสาวะทันทีทันใด</b> (urgency) อาการสองแบบอยู่ในคนเดียวกัน — ถามชนิดของ urinary incontinence ตามนิยาม",
why="แรงดันในท้องที่เพิ่มขณะไอชนะแรงปิดของ urethra ที่ขาดตัวพยุง จึงเล็ดเป็น <b>stress urinary incontinence (SUI)</b> ส่วนการปวดทันทีเกิดจาก detrusor บีบตัวเอง ถ้าเล็ดตามมาเรียก <b>urgency urinary incontinence (UUI)</b> มีทั้งสองแบบ = <b>mixed urinary incontinence (MUI)</b> การตรวจพื้นฐานคือ UA, PVR, cough stress test และ bladder diary แล้วเริ่มรักษาอาการที่<b>รบกวนมากกว่า</b>ก่อน โดย pelvic floor muscle training กับ bladder training ใช้ได้ทั้งคู่",
tail="ไฟล์รวมเฉลย Mixed ตรงกับรุ่นพี่ที่จด <b>\"MUI (ปัสสาวะเล็ด SUI + ปวดทันที UUI)\"</b>",
wrong={
"A":"SUI อธิบายได้เฉพาะ<b>การเล็ดตอนไอ จาม ยกของ</b> แต่ไม่อธิบายความรู้สึกปวดทันที — จะถูกถ้าเป็นหญิง 45 ปี คลอดบุตร 3 คน เล็ดเฉพาะตอนไอหรือกระโดด <b>ไม่มี urgency</b> และ cough stress test บวก",
"B":"UUI คือเล็ด<b>พร้อมหรือหลังปวดทันที</b> ไปห้องน้ำไม่ทัน ไม่ได้เล็ดเพราะแรงไอ — จะถูกถ้าเป็นหญิง 62 ปี ปวดกะทันหันแล้ว<b>ราดก่อนถึงห้องน้ำ</b> ปัสสาวะบ่อยทั้งวันทั้งคืน และไอแล้วไม่เล็ด",
"D":"OAB คือกลุ่มอาการ <b>urgency</b> มักมีปัสสาวะบ่อยและ nocturia จะมีเล็ดหรือไม่ก็ได้ แต่ไม่รวมการเล็ดตอนไอ — จะถูกถ้าเป็นหญิง 55 ปี ปวดกลั้นยาก วันละ 12 ครั้ง <b>ไม่เคยเล็ด</b> และ UA ปกติ",
"E":"Overflow เกิดจากปัสสาวะค้างจนล้น มัก<b>หยดตลอด</b> เบ่งนาน ไม่สุด และ PVR สูง — จะถูกถ้าเป็นหญิง 60 ปี เบาหวานนาน ปัสสาวะหยดทั้งวัน และ <b>PVR 500 mL</b>"},
trap="คำว่า \"ไอ\" มาก่อนจึงรีบตอบ SUI แล้วไม่อ่านท่อนหลัง — ให้แยกสองคำถามคือ <b>\"เล็ดตอนออกแรงไหม\"</b> และ <b>\"ปวดทันทีไหม\"</b> ตอบใช่ทั้งคู่ = mixed และระวังว่า OAB คือชื่อกลุ่มอาการ ไม่ใช่ชนิดของการเล็ด",
summary=[
"<b>SUI</b> = เล็ดตอนไอ จาม ออกแรง; <b>UUI</b> = เล็ดพร้อมปวดทันที; <b>MUI</b> = มีทั้งสองแบบ",
"<b>OAB</b> = urgency ± frequency ± nocturia โดยไม่มีติดเชื้อ แบ่งเป็น dry และ wet",
"ตรวจทุกราย: <b>UA, PVR, cough stress test</b> และ bladder diary; แยก UTI ออกก่อนเสมอ",
"Urodynamics ไม่จำเป็นใน SUI ตรงไปตรงมา แต่ใช้เมื่อ<b>อาการซับซ้อน เคยผ่าตัด หรือ PVR สูง</b>",
"SUI: pelvic floor muscle training → pessary → <b>midurethral sling</b>",
"UUI: bladder training → <b>antimuscarinic หรือ β3-agonist (mirabegron)</b> → onabotulinumtoxinA หรือ neuromodulation",
"MUI: รักษา<b>อาการเด่นก่อน</b> และบอกก่อนผ่า sling ว่า urgency อาจไม่หายหรือแย่ลงได้"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจปานกลางถึงสูง</b> — คีย์รุ่นพี่ของ rotate นี้ตอบ MUI (หมายเหตุไฟล์รวมที่ว่าตอบ SUI ไม่ตรงกับภาพ) · ตามนิยามเคร่งครัด MUI ต้อง<b>เล็ดพร้อม urgency</b> ถ้าปวดแต่ไม่เล็ดจะเป็น SUI + OAB dry",
mnemonic="<b>\"ไอเล็ด = Stress · ปวดราด = Urge · ทั้งสอง = Mixed · หยดล้น = Overflow\"</b>",
guide=UI,
variants=[
"หญิง 48 ปี ไอแล้วเล็ดทันที PVR 30 mL ไม่ตอบสนองต่อการฝึกขมิบ อยากหายขาด → <b>midurethral sling</b>",
"หญิง 65 ปี urgency เล็ด มีต้อหินมุมปิด ควรเลือกยาใด → <b>mirabegron แทน antimuscarinic</b>",
"หญิง 30 ปี ปวดปัสสาวะทันที แสบขัด 2 วัน → <b>UA/urine culture หา UTI ก่อน</b>",
"หญิงปัสสาวะไหลตลอดเวลาหลังตัดมดลูก 10 วัน → <b>urinary fistula</b>"])
R(K,
rec='ตัวพิมพ์: "28. ไอมี่ปัสสาวะเล็ดและมีความรู้สึกปวดปัสสาวะทันที" · ช้อย: 1. SUI · 2. UUI · 3. MUI · 4. OAB · ไม่มีลายมือหรือไฮไลต์',
key_='โจทย์และช้อยเหมือนไฟล์ rotate · <b>"3. MUI (ปัสสาวะเล็ด SUI + ปวดทันที UUI)"</b> (ตัวแดง = คำตอบ) · 1. SUI · 2. UUI · 4. OAB')

K='SI133|Ro402|24'
F(K,
interp="ราว 1 สัปดาห์หลังผ่าตัดมี<b>ปัสสาวะไหลออกทางช่องคลอด</b> = สงสัย <b>genitourinary fistula</b> (VVF หรือ ureterovaginal) — ถามการตรวจที่ควรทำก่อนเพื่อยืนยันและแยกตำแหน่ง",
why="การผ่าตัดเชิงกรานโดยเฉพาะ hysterectomy อาจทำให้กระเพาะปัสสาวะหรือ ureter ขาดเลือด เนื้อตายหลุดใน 5–14 วันจึงเริ่มรั่ว ขั้นแรกคือ <b>dye test</b> ทำข้างเตียงได้ ใส่ methylene blue เข้ากระเพาะปัสสาวะแล้ววาง tampon <b>เปื้อนฟ้า = vesicovaginal fistula</b> ถ้าไม่ฟ้าแต่เปียก หรือกิน phenazopyridine แล้ว<b>เปื้อนส้ม = ureterovaginal fistula</b> จากนั้นจึงทำ cystoscopy และ CT urography/IVP ดูตำแหน่งและทางเดินปัสสาวะส่วนบนก่อนซ่อม",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่จดว่า <b>\"1st line investigation เพราะ non-invasive\"</b>",
wrong={
"A":"Urine culture หา<b>เชื้อก่อโรค</b> ควรส่งก่อนซ่อม fistula แต่ไม่บอกว่ามีรูรั่วหรือรั่วจากไหน — จะถูกถ้าเป็นหญิงหลังผ่าตัด 3 วัน คาสายสวน <b>ไข้ ปัสสาวะแสบ</b> pyuria และไม่มีน้ำไหลจากช่องคลอด",
"B":"IVP เห็น ureter และไตจึงช่วยหา <b>ureteral injury</b> แต่ฉีดสี ได้รังสี และอาจไม่เห็น VVF รูเล็ก จึงเป็นขั้นที่สอง — จะถูกถ้าเป็นหญิงหลังตัดมดลูก dye test <b>เปื้อนส้มไม่เปื้อนฟ้า</b> ต้องหาตำแหน่ง ureter ที่รั่ว",
"C":"Urinalysis ดู<b>เม็ดเลือดขาว nitrite และเลือด</b> ไม่เห็นทางเชื่อมผิดปกติ — จะถูกถ้าเป็นหญิงหลังถอดสายสวน ปัสสาวะแสบขัด ปวดหัวหน่าว ปัสสาวะออกทาง urethra ตามปกติ สงสัย <b>cystitis</b>",
"E":"Pelvic MRI เห็นเนื้อเยื่ออ่อนดีแต่แพงและไม่จำเป็นในขั้นแรก ใช้เมื่อ<b>รอยโรคซับซ้อน</b> — จะถูกถ้าเป็นหญิงมะเร็งปากมดลูก<b>หลังฉายแสง 2 ปี</b> มี fistula และต้องแยกมะเร็งกลับเป็นซ้ำก่อนวางแผนซ่อม"},
trap="เห็น \"urine\" แล้วเลือก UA หรือคิดว่าต้องเห็นภาพจึงเลือก IVP — ให้ถามก่อนว่า<b>น้ำนั้นรั่วจากกระเพาะปัสสาวะหรือ ureter</b> ซึ่ง dye test ตอบได้ทันที จำว่า <b>ฟ้า = VVF, ส้ม = UVF</b>",
summary=[
"ปัสสาวะไหลทางช่องคลอดหลังผ่าตัด 1–2 สัปดาห์ → <b>dye test ก่อน</b>",
"Double-dye: <b>ฟ้า = vesicovaginal, ส้ม = ureterovaginal</b>, เปื้อนทั้งสอง = อาจมีทั้งคู่",
"ไม่แน่ใจว่าน้ำเป็นปัสสาวะ → ส่ง <b>creatinine ของน้ำ</b> เทียบกับ serum; สูงกว่ามาก = ปัสสาวะ",
"สาเหตุในประเทศพัฒนาแล้ว: <b>hysterectomy</b>; ในที่ห่างไกล: คลอดติดขัดนาน; อื่น ๆ: ฉายแสง มะเร็ง",
"ประเมินต่อด้วย <b>cystoscopy + CT urography</b> เพราะ VVF อาจมี ureter บาดเจ็บร่วมราว 10%",
"VVF เล็กพบเร็ว → <b>คาสายสวน 2–6 สัปดาห์</b> อาจปิดเอง; ไม่ปิดจึงผ่าตัดซ่อมเมื่อเนื้อเยื่อหายอักเสบ",
"UVF → ใส่ <b>ureteral stent</b> หรือ reimplant (ureteroneocystostomy)"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และตำรา · จุดที่ควรแก้คือข้อความเว็บที่รุ่นพี่แปะว่า methylene blue ให้ทางหลอดเลือดดำ การทดสอบ VVF ที่ใช้ทั่วไป<b>ใส่ผ่านสายสวนเข้ากระเพาะปัสสาวะ</b>",
mnemonic="<b>\"ฟ้าในกระเพาะ → ฟ้า = VVF · ส้มทางปาก → ส้ม = UVF\"</b>",
guide="Berek & Novak's Gynecology 17th ed. (2025) — Lower urinary tract disorders: fistula; Williams Gynecology 4th ed. (2020) — Genitourinary fistula",
variants=[
"หลังตัดมดลูก 10 วัน tampon ไม่เปื้อนฟ้าแต่เปื้อนส้ม → <b>ureterovaginal fistula</b>",
"หลังตัดมดลูก 2 วัน ปวดเอวขวา ไข้ ultrasound พบ hydronephrosis → <b>ureteral ligation/injury</b>",
"VVF ขนาด 3 mm พบหลังผ่าตัด 8 วัน → เริ่มด้วย <b>คาสายสวนปัสสาวะต่อเนื่อง</b>",
"หลังคลอดติดขัด 3 วัน ปัสสาวะไหลทางช่องคลอดตลอดเวลา → <b>obstetric VVF จาก pressure necrosis</b>"])
R(K,
rec='ตัวพิมพ์: "24 ผ่าตัดมาประมาณ 1 สัปดาห์ มี urine ออกมาจาก vagina invest อะไร" · ช้อย: 1. UA · 2. Dye test · 3. IVP · ไม่มีลายมือหรือไฮไลต์',
key_='"MCQ" · โจทย์เดียวกัน (investigate อะไร) · 1. UA — ตัวแดง "for urinary tract infection" · <b>2. Dye test</b> (ตัวหนาสีเขียว = คำตอบ) — ตัวม่วง "1st line investigation เพราะ non-invasive" · 3. IVP — ตัวแดง "ใช้ดู anatomy ของ kidney &amp; ureter -&gt; Dx ureterovaginal fistula แต่เป็น 2nd line (แพง)" · ข้อความตัวม่วง <b>Methylene blue dye test</b>: ใช้เมื่อสงสัย vesicovaginal fistula (ไฮไลต์เหลือง) specificity ดีมาก "Methylene blue is infused intravenously and a tampon is placed within the vagina. If the tampon turns blue, the test is positive for a vesicovaginal fistula." · <b>Double dye test</b>: ใช้วินิจฉัย vesicovaginal and ureterovaginal fistula (ไฮไลต์เหลือง) กิน phenazopyridine (Pyridium) ให้ปัสสาวะเป็นสีส้ม และใส่ indigo carmine หรือ methylene blue เข้ากระเพาะปัสสาวะผ่านสายสวน · tampon ฟ้า = vesicovaginal, ส้ม = ureterovaginal, ฟ้าและส้ม = ทั้งสองอย่างร่วมกัน · Ref: emedicine.medscape.com/article/452934-workup#c6')

K='SI133|Ro404|12'
F(K,
interp="หญิง 65 ปีมี<b>ก้อนตุงที่ปากช่องคลอด ปัสสาวะลำบาก</b> และตรวจเห็น cervix ยื่นพ้นปากช่องคลอด = <b>uterine prolapse ที่มีอาการ</b> — ถามการดูแลที่เหมาะที่สุด",
why="Cervix ที่เลยปากช่องคลอดแปลว่า<b>ตัวพยุงยอด (uterosacral–cardinal ligament) อ่อน</b> ก้อนที่ลงมาดึง urethra ให้หักงอ จึงปัสสาวะไม่พุ่งและค้าง เมื่อมีอาการต้องลดก้อน วิธีแรกที่เสนอได้แทบทุกคนคือ <b>pessary</b> เพราะไม่ต้องผ่าตัด ได้ผลทันที ใส่สำเร็จราวสามในสี่ และปัสสาวะมักดีขึ้นเมื่อก้อนกลับเข้าที่ คนที่แข็งแรงและไม่อยากใช้อุปกรณ์จึงเลือกผ่าตัดที่มี<b>การยึดยอดช่องคลอด</b>ร่วมด้วย",
tail="ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ไฮไลต์ <b>Pessary insertion</b> และเขียนลายมือว่า \"POP\"",
wrong={
"A":"การตัดมดลูกอย่างเดียว<b>ไม่ได้ซ่อมตัวพยุง</b> ยอดช่องคลอดจึงหย่อนซ้ำได้ ต้องทำ apical suspension ร่วม — จะถูกถ้าเป็นหญิง 60 ปี แข็งแรง <b>ใส่ pessary แล้วหลุดหลายขนาด</b> เลือกตัดมดลูกพร้อมเย็บยึดยอดช่องคลอด",
"B":"สายสวนระบายปัสสาวะค้างได้<b>ชั่วคราว</b> แต่ก้อนยังดึง urethra อยู่ พอถอดก็ค้างอีก — จะถูกถ้าเป็นหญิง 70 ปี prolapse แล้ว<b>ปัสสาวะไม่ออก 10 ชั่วโมง</b> ปวดหัวหน่าว กระเพาะปัสสาวะโป่ง ต้องระบายก่อน",
"D":"Excision ใช้ตัด<b>ก้อนเนื้อหรือถุงน้ำ</b> แต่สิ่งที่ยื่นออกมาคือปากมดลูกปกติที่หย่อนลงมา — จะถูกถ้าเป็นหญิง 42 ปี มี<b>ถุงน้ำ Gartner duct</b> ที่ผนังด้านหน้าข้าง ตุงออกมาและเจ็บเวลาร่วมเพศ",
"E":"Biopsy ใช้เมื่อเห็น<b>แผลหรือก้อนน่าสงสัย</b>บน cervix รายนี้ไม่มีรอยโรคที่บรรยายไว้ — จะถูกถ้าเป็นหญิง 65 ปี prolapse มี<b>แผลขอบแข็งไม่หาย</b>หลังใช้ estrogen และดันก้อนกลับแล้ว 6 สัปดาห์"},
trap="เห็น cervix โผล่แล้วคิดว่าต้องตัดมดลูก แต่ช้อยเขียนแค่ total hysterectomy ซึ่ง<b>ไม่มีการยึดยอด</b> และผู้ป่วยอายุ 65 ปี — เริ่มจากวิธีที่<b>เสี่ยงน้อยและทำได้ทันที</b>คือ pessary แล้วค่อยเสนอผ่าตัด",
summary=[
"POP ที่มีอาการ: เสนอ <b>pessary เป็นทางเลือกแรก</b> ได้ทุกราย ควบคู่กับทางเลือกผ่าตัด",
"ชนิดที่ใช้บ่อย: <b>ring</b> สำหรับ stage I–III; <b>Gellhorn, donut, cube</b> สำหรับ stage III–IV",
"ใส่พอดีเมื่อ<b>สอดนิ้วรอบได้หนึ่งนิ้ว</b> เบ่ง ไอ เดินแล้วไม่หลุด และปัสสาวะออก",
"ดูแล: ถอดล้างเอง หรือนัดตรวจราว <b>ทุก 3 เดือน</b>; ให้ vaginal estrogen ลดแผล",
"ปัสสาวะค้างจาก <b>urethral kinking</b> มักดีขึ้นเมื่อลดก้อน แต่ SUI ที่ซ่อนอยู่อาจโผล่",
"ผ่าตัด: vaginal hysterectomy + <b>uterosacral/sacrospinous suspension</b> หรือ sacrocolpopexy",
"ผู้สูงอายุที่ไม่ต้องการมีเพศสัมพันธ์ทางช่องคลอด → <b>colpocleisis</b> ผ่าสั้นและสำเร็จสูง"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่และ ACOG PB 214 · ผ่าตัดก็รับได้ถ้าเธอแข็งแรงและต้องการ แต่ช้อย A เป็น total hysterectomy เฉย ๆ ซึ่ง<b>ไม่ใช่การซ่อม prolapse ที่ครบ</b>",
mnemonic="<b>\"POP มีอาการ: Pessary ก่อน · Procedure ทีหลัง (ต้องยึดยอด)\"</b>",
guide=POP,
variants=[
"หญิง 82 ปี โรคหัวใจรุนแรง procidentia ใส่ pessary ไม่อยู่ ไม่มีเพศสัมพันธ์ → <b>colpocleisis</b>",
"ใส่ ring pessary แล้วปัสสาวะไม่ออก → <b>ถอดและเปลี่ยนเป็นขนาดเล็กลง</b>",
"ใส่ pessary 6 เดือน มีตกขาวปนเลือดและแผลถลอก → <b>พัก pessary ให้ vaginal estrogen</b>",
"หญิง 55 ปี vault prolapse หลังตัดมดลูก ยังมีเพศสัมพันธ์ ต้องการผลอยู่นาน → <b>sacrocolpopexy</b>"])
R(K,
rec='ตัวพิมพ์: "31. A 65-year-old woman is experiencing a bulging lump at her vaginal opening and difficulty with her urinary stream. A pelvic exam revealed her cervix is extending out of the vaginal opening. The question is about the most probable way to manage this condition." · ช้อย: Biopsy · Excision · Catheterization · Pessary insertion · Total hysterectomy · ไม่มีลายมือหรือไฮไลต์',
key_='"12." (วงเขียว) โจทย์เดียวกัน ไฮไลต์เหลืองที่ "a bulging lump at her vaginal opening and difficulty with her urinary stream" และ "cervix is extending out of the vaginal opening" · ลายมือแดง: "POP" · 1. Biopsy · 2. Excision · 3. Catheterization · <b>4. Pessary insertion</b> (ไฮไลต์เหลือง = คำตอบ) · 5. Total hysterectomy')

K='SI133|Ro406|8'
F(K,
interp="ช่องคลอดหรือมดลูกที่หย่อนออกมามี<b>แผลเหมือนถลอกบนส่วนที่ยื่น</b> และภาพระบุ decubitus ulcer = แผลจากการเสียดสีบน<b>เยื่อบุที่ฝ่อ</b> — ถามยาทาที่เหมาะ",
why="ส่วนที่ยื่นออกมาแห้ง ถูกกางเกงเสียดสี และเลือดดำไหลกลับไม่ดี ในวัยหมดระดูเยื่อบุบางเพราะขาด estrogen จึงเกิด <b>decubitus ulcer</b> ซึ่งเป็นแผลกดทับ ไม่ใช่การติดเชื้อ <b>Vaginal estrogen cream</b> ทำให้เยื่อบุหนาขึ้น เพิ่ม glycogen และเลือดเลี้ยง แผลจึงหาย แต่ต้อง<b>ดันก้อนกลับเข้าที่</b>ด้วย pessary หรือ vaginal pack เพื่อตัดแรงเสียดสี ถ้าไม่หายใน 2–4 สัปดาห์ให้ biopsy แยกมะเร็งก่อนผ่าตัดซ่อม",
tail="ไฟล์เฉลย D ตรงกับรุ่นพี่ที่จดว่า estrogen <b>\"เพื่อช่วยเพิ่มความหนาของผนังช่องคลอด\"</b>",
wrong={
"A":"Clotrimazole ฆ่า<b>เชื้อรา</b> ใช้กับ vulvovaginal candidiasis ไม่ช่วยให้แผลกดทับหาย — จะถูกถ้าเป็นหญิง 35 ปี เพิ่งได้ antibiotic คันมาก <b>ตกขาวเป็นก้อนคล้ายนม</b> และ KOH เห็น pseudohyphae",
"B":"Dicloxacillin เป็นยากินคลุม <b>Staphylococcus</b> แผลนี้ไม่มีหนอง แดงร้อน หรือไข้ จึงไม่ต้องใช้ — จะถูกถ้าเป็นหญิง 30 ปี <b>ขุมขนอักเสบเป็นฝี</b>ที่ vulva มี cellulitis รอบแผล เชื้อเป็น MSSA",
"C":"Doxycycline ใช้กับ <b>chlamydia</b>, LGV และเป็นส่วนหนึ่งของยา PID ไม่เกี่ยวกับแผลเสียดสี — จะถูกถ้าเป็นหญิง 24 ปี <b>mucopurulent cervicitis</b> NAAT พบ C. trachomatis และไม่ตั้งครรภ์",
"E":"Triamcinolone เป็น steroid ลดการอักเสบ แต่ทำให้<b>เยื่อบุบางลงและแผลหายช้า</b> จึงตรงข้ามกับที่ต้องการ — จะถูกถ้าเป็นหญิง 40 ปี ผื่น <b>eczema</b> ที่ vulva คัน ไม่มีแผลเปิด"},
trap="เห็นแผลแดงแล้วคิดว่าติดเชื้อหรืออักเสบจนเลือก antibiotic หรือ steroid — ให้ดู<b>ตำแหน่ง</b>คืออยู่บนก้อนที่ยื่นและเป็นรอยถลอก แปลว่า<b>เสียดสี + เยื่อบุฝ่อ</b> จึงต้องเติม estrogen และดันก้อนกลับ",
summary=[
"แผลบน prolapse = <b>decubitus ulcer</b> → vaginal estrogen + ดันก้อนกลับ (pessary/pack)",
"กลไก: <b>แรงเสียดสี + เลือดดำคั่ง + เยื่อบุฝ่อ</b>จากขาด estrogen พบมากใน stage III–IV",
"แผลไม่หายใน 2–4 สัปดาห์ ขอบแข็งนูน หรือเลือดออกง่าย → <b>biopsy แยกมะเร็ง</b>",
"ให้แผล<b>หายก่อนผ่าตัดซ่อม</b> เพื่อลดการติดเชื้อและแผลแยก ส่วนมากใช้เวลา 2–6 สัปดาห์",
"Vaginal estrogen ขนาดต่ำดูดซึมเข้าเลือดน้อย <b>ไม่ต้องให้ progestogen คู่</b>เป็น routine",
"ใช้ antibiotic เฉพาะเมื่อมี <b>cellulitis หนอง หรือไข้</b>; ทำแผลด้วยน้ำเกลือได้ตามปกติ",
"ภาวะร่วมที่ต้องตรวจใน procidentia: <b>urinary retention และ hydronephrosis</b> จาก ureter ถูกดึงรั้ง"],
opinion="เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงคีย์รุ่นพี่ที่เขียนเหตุผลตัดทุกช้อย · โจทย์จดว่า vaginal vault prolapse แต่<b>ภาพที่แนบเห็น cervix</b> จึงเป็น uterine prolapse คำตอบไม่เปลี่ยน · อย่าลืมว่ายาอย่างเดียวไม่พอ ต้องดันก้อนกลับด้วย",
mnemonic="<b>\"แผลบนก้อนหย่อน: Estrogen + ดันกลับ + ไม่หายให้ Biopsy\"</b>",
guide=POP,
variants=[
"แผลบน procidentia ขอบนูนแข็ง ใช้ estrogen 6 สัปดาห์ไม่ดีขึ้น → <b>biopsy</b>",
"หญิง 66 ปี ช่องคลอดแห้ง เจ็บเวลาร่วมเพศ เยื่อบุซีดบาง → <b>vaginal estrogen ขนาดต่ำ</b>",
"หญิงใช้ pessary มีแผลถลอกที่ผนังช่องคลอด → <b>ถอดพัก + vaginal estrogen</b> แล้วเปลี่ยนขนาด",
"หญิง 74 ปี procidentia พร้อม creatinine สูง ควรตรวจอะไร → <b>ultrasound KUB หา hydronephrosis</b>"])
R(K,
rec='ตัวพิมพ์: "8. Vaginal vault prolapse แล้ว มี ulcer ที่มันยื่นออกมา เป็นเหมือนแผลถลอก" · รูปที่แปะ: ก้อนอวัยวะเชิงกรานหย่อนออกมานอกปากช่องคลอด มือสวมถุงมือประคอง มีแผลแดงสดตื้น ลูกศรชี้ "Cervix", "Decubitus ulcers", "Enterocele" · ใต้รูปเขียน "ประมาณนี้" · ช้อย: 1. Dicloxacillin · 2. Doxycycline · 3. Triamcinolone cream · 4. Clotrimazole cream · 5. Estrogen cream',
key_='โจทย์ รูป และช้อยเหมือนไฟล์ rotate · <b>5. Estrogen cream</b> (กากบาทที่เลข 5 ขีดเส้นใต้ และเครื่องหมายถูก = คำตอบ) · ลายมือ: "แผลกดทับ" ข้างรูป · ตัวพิมพ์น้ำเงิน: "เกิดจากอวัยวะในอุ้งเชิงกรานหย่อนยื่นพ้นออกมานอกช่องคลอด แล้วไปเสียดสีกับกางเกงทำให้เกิดแผล" · ลายมือน้ำเงินคร่อมช้อย 1–2: "ไม่ต้องใช้ยา ∵ ไม่ได้เกิดจากการติดเชื้อ bact." · ข้างช้อย 3: "steroid → อาจทำให้ช่องคลอดผิวบางลง แล้วทำให้แผลหายช้า" · ข้างช้อย 4: "Tx. fungal" · ใต้ช้อย 5: "↳ เพื่อช่วยเพิ่มความหนาของผนังช่องคลอด"')
save('A10_2')
