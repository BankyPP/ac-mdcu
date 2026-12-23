import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
CDC="CDC STI Treatment Guidelines 2021 — "
BN="Berek & Novak's Gynecology 17th ed. (2025) — Genitourinary infections"
WG="Williams Gynecology 4th ed. (2020) — Gynecologic infection"
F('SI132|Ro404|26',
interp="ถามว่าการใช้ <b>antibiotic ต่อเนื่องนาน</b>ทำให้การติดเชื้อใดกำเริบ — ต้องรู้ว่ายาฆ่าแบคทีเรียกำจัด <b>lactobacilli</b> แต่ไม่ฆ่าเชื้อรา และโรคใดเกิดจากเชื้อที่มีอยู่ในตัวแล้ว",
why="Antibiotic กว้าง เช่น amoxicillin, cephalosporin, tetracycline ฆ่า <b>Lactobacillus</b> ที่คอยแย่งที่เกาะและสร้างสารยับยั้งเชื้ออื่น แต่<b>ไม่มีฤทธิ์ต่อ Candida</b> ซึ่งเป็นเชื้อประจำถิ่นในลำไส้และช่องคลอด ยีสต์จึงเพิ่มจำนวน เปลี่ยนเป็น hyphae แทรกเยื่อบุแล้วเกิดอาการคัน เสี่ยงมากในคนที่มี Candida อยู่ก่อน คำว่า <b>flare</b> จึงหมายถึงเชื้อเดิมกำเริบ ต่างจาก syphilis, chlamydia และ trichomoniasis ที่ต้องรับเชื้อใหม่ทางเพศสัมพันธ์",
tail="ไฟล์เฉลย E และรุ่นพี่ตอบ <b>candidiasis</b> ตรงกัน (ช้อยเดิมจดได้ 3 ข้อ)",
wrong=dict(
A="Trichomoniasis เกิดจาก protozoa ที่<b>รับจากคู่นอน</b> การกิน antibiotic ไม่ทำให้เชื้อเกิดขึ้นเอง และ metronidazole ยังฆ่าเชื้อนี้ด้วย — จะถูกถ้าเป็นหญิงที่อาการกลับมาหลัง<b>ร่วมเพศกับคู่ที่ไม่ได้รักษา</b>",
B="Syphilis เกิดจาก T. pallidum ที่รับจากแผลของคู่นอน และ<b>ไวต่อ antibiotic หลายตัว</b> เช่น penicillin, doxycycline — จะถูกถ้าเป็นหญิงติดเชื้อ <b>HIV ที่ไม่ได้รักษา syphilis ครบ</b> แล้วผื่นฝ่ามือฝ่าเท้ากลับมา",
C="BV เสีย lactobacilli เหมือนกัน แต่ปัจจัยที่ชัดคือ<b>การสวนล้างและคู่นอนใหม่</b> และ antibiotic หลายตัวยังกด anaerobe ด้วย — จะถูกถ้าเป็นหญิงที่<b>สวนล้างช่องคลอดเป็นประจำ</b> แล้วตกขาวคาวและพบ clue cell",
D="Chlamydia เป็น <b>obligate intracellular bacteria</b> จากเพศสัมพันธ์ และยากลุ่ม tetracycline กับ macrolide ยังรักษาได้ — จะถูกถ้าเป็นหญิง 20 ปีที่<b>กลับไปหาคู่นอนที่ไม่ได้รักษา</b> แล้ว NAAT บวกซ้ำ"),
trap="เลือก <b>BV</b> เพราะทั้งคู่เริ่มจาก lactobacilli ลดลง — แยกด้วยตัวกระตุ้น: <b>antibiotic → Candida</b> เพราะยาไม่ฆ่าเชื้อรา ส่วน <b>douching หรือคู่นอนใหม่ → BV</b> และตัวที่เหลือต้องรับเชื้อทางเพศสัมพันธ์",
summary=[
"Antibiotic ฆ่า lactobacilli แต่<b>ไม่ฆ่า Candida</b> → VVC มักเริ่มระหว่างหรือหลังได้ยาไม่นาน",
"ปัจจัยเสี่ยงอื่นของ VVC: <b>เบาหวาน ตั้งครรภ์ estrogen สูง steroid HIV</b>",
"ไม่ต้องให้ยาเชื้อรา<b>ป้องกันทุกราย</b>ที่กิน antibiotic แต่พิจารณาในคนที่เคยเป็นซ้ำทุกครั้งที่ได้ยา",
"อาการหลัก: <b>คัน แสบ vulva แดงบวม ตกขาวเป็นก้อน</b> กลิ่นปกติ pH ≤4.5",
"รักษาครั้งแรกไม่ซับซ้อน: <b>fluconazole 150 mg ครั้งเดียว</b> หรือ clotrimazole สอด",
"อาการรุนแรง: <b>fluconazole 150 mg 2–3 ครั้งห่างกัน 72 ชม.</b> หรือ topical azole 7–14 วัน",
"Probiotic และโยเกิร์ต<b>ยังไม่มีหลักฐานพอ</b>ว่าป้องกันหรือรักษา VVC จึงไม่ใช้แทนยาเชื้อรา"],
opinion="เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่ — CDC 2021 ระบุการใช้ antibiotic เป็นปัจจัยกระตุ้น VVC ส่วน C (BV) มีกลไก lactobacilli ร่วม แต่<b>ความสัมพันธ์กับ antibiotic อ่อนกว่า</b>",
mnemonic="<b>\"ฆ่าเชื้อดี เหลือเชื้อรา\"</b> = antibiotic นาน → Candida",
guide=CDC+"Vulvovaginal Candidiasis; "+BN+"; "+WG,
variants=[
"หญิงกิน doxycycline รักษาสิว 3 เดือน คันช่องคลอดมาก → <b>vulvovaginal candidiasis</b>",
"หญิงได้ clindamycin 7 วัน ถ่ายเหลววันละ 8 ครั้ง ไข้ → <b>Clostridioides difficile infection</b>",
"หญิงได้ fluconazole แล้วไม่ดีขึ้น KOH เห็นแต่ budding yeast → <b>เพาะเชื้อ สงสัย C. glabrata</b>",
"หญิงกิน warfarin เป็น VVC ควรเลี่ยงยาใด → <b>fluconazole/miconazole เพราะ INR สูงขึ้น</b>"])

F('SI132|Ro404|27',
interp="หญิง 35 ปี <b>ปวดใต้ชายโครงขวา (RUQ)</b> และเคยเป็น <b>gonococcal PID</b> เมื่อ 8 เดือนก่อน — ถามโรคที่เชื่อมอาการของช่องท้องส่วนบนกับการติดเชื้อในอุ้งเชิงกราน",
why="Fitz-Hugh–Curtis syndrome คือ <b>perihepatitis</b> ที่ตามหลัง PID จาก N. gonorrhoeae หรือ C. trachomatis เชื้อหรือการอักเสบลามทาง paracolic gutter ขวา ทางน้ำเหลืองหรือกระแสเลือดไปที่ <b>Glisson capsule</b> โดยไม่ลงเนื้อตับ LFT จึงมักปกติหรือสูงเล็กน้อย ระยะเฉียบพลันเจ็บ RUQ แบบ pleuritic ร้าวไหล่ขวา ระยะเรื้อรังเหลือพังผืดแบบ <b>violin string</b> ระหว่างผิวตับกับผนังหน้าท้อง จึงปวดได้หลัง PID หลายเดือน",
tail="ไฟล์เฉลย A และรุ่นพี่ตอบ <b>Fitz-Hugh–Curtis</b> ตรงกัน",
wrong=dict(
B="Viral hepatitis อักเสบที่<b>เนื้อตับ</b> จึงอ่อนเพลีย คลื่นไส้ ตัวเหลือง และ AST/ALT สูงมาก — จะถูกถ้าเป็นหญิง 35 ปี เบื่ออาหาร ปัสสาวะเข้ม ตาเหลือง <b>ALT 1,500 U/L</b> และ anti-HAV IgM บวก",
C="Pelvic adhesion เป็นผลของ PID ได้จริง แต่ให้<b>ปวดท้องน้อยเรื้อรัง</b> dyspareunia หรือมีบุตรยาก ไม่ใช่ RUQ — จะถูกถ้าเป็นหญิงเคย PID ที่ปวดท้องน้อยทุกวัน 8 เดือน <b>มดลูกขยับได้น้อย</b> และช่องท้องส่วนบนปกติ",
D="Gallstone ปวด RUQ เป็นพัก ๆ <b>หลังกินอาหารมัน</b>ครั้งละไม่กี่ชั่วโมง และไม่เกี่ยวกับ PID — จะถูกถ้าเป็นหญิง 42 ปี อ้วน ปวดหลังมื้อเย็น 2 ชม. แล้วหายเอง และ US พบ<b>นิ่วเคลื่อนที่มี acoustic shadow</b>",
E="Acute cholecystitis ปวดต่อเนื่องเกิน 4–6 ชม. มีไข้ WBC สูง และ <b>Murphy sign บวก</b> — จะถูกถ้าเป็นหญิงที่ไข้ 38.5 °C ปวด RUQ 12 ชม. และ US พบนิ่วกับ<b>ผนังถุงน้ำดีหนาเกิน 3 mm</b>"),
trap="เห็น RUQ pain ในหญิงวัย 35 ปีแล้วเลือก <b>gallstone หรือ cholecystitis</b> — คำว่า <b>gonococcal PID</b> ถูกใส่มาเพื่อชี้ perihepatitis และช้อย pelvic adhesion ก็มาจาก PID เช่นกัน แต่<b>ตำแหน่งปวดไม่ตรง</b>",
summary=[
"PID + <b>RUQ pain</b> = Fitz-Hugh–Curtis syndrome จนกว่าจะตัดออกได้",
"เชื้อ: <b>C. trachomatis</b> พบบ่อยกว่าในปัจจุบัน และ <b>N. gonorrhoeae</b> ตามที่บรรยายดั้งเดิม",
"พบราว <b>4–14%</b> ของผู้ป่วย PID และพบสูงกว่าในวัยรุ่น",
"LFT <b>ปกติหรือสูงเล็กน้อย</b>; US ถุงน้ำดีปกติ; contrast CT อาจเห็น <b>hepatic capsular enhancement</b>",
"Laparoscopy: ระยะแรกมี exudate ที่ผิวตับ ระยะหลังเป็นพังผืด <b>violin string</b>",
"รักษาแบบ PID: <b>ceftriaxone + doxycycline 14 วัน + metronidazole</b>; พังผืดที่ปวดเรื้อรังพิจารณา adhesiolysis",
"ต้องตัดโรคอื่นของ RUQ: <b>UPT, LFT, US ถุงน้ำดี</b> และภาพปอดเมื่อเจ็บตอนหายใจ พร้อมตรวจและรักษาคู่นอน"],
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่ — ช่วงห่าง 8 เดือนเข้ากับ<b>ระยะพังผืดเรื้อรัง</b>หรือ PID ซ้ำ แม้ในชีวิตจริง D (gallstone) พบบ่อยกว่าและต้อง US ก่อนสรุป แต่ประวัติ PID ทำให้ A ตรงที่สุด",
mnemonic="<b>\"PID ขึ้นตับ = Fitz-Hugh–Curtis · สายไวโอลินที่ Glisson\"</b>",
guide=CDC+"Pelvic Inflammatory Disease; Berek & Novak's Gynecology 17th ed. (2025) — Pelvic inflammatory disease; "+WG,
variants=[
"หญิง 20 ปี ไข้ ปวดท้องน้อย โยกปากมดลูกเจ็บ และเจ็บ RUQ LFT ปกติ → <b>PID ร่วมกับ perihepatitis</b>",
"ผ่าตัดส่องกล้องพบเส้นพังผืดระหว่างตับกับผนังหน้าท้อง เคยติดเชื้อใด → <b>chlamydia หรือ gonorrhea</b>",
"หญิงเคย PID 3 ครั้ง ตั้งครรภ์ 6 สัปดาห์ ปวดท้องน้อยขวา → <b>ต้องคิดถึง ectopic pregnancy</b>",
"หญิง PID มีก้อน adnexa 7 cm มีไข้ → <b>tubo-ovarian abscess รับไว้ให้ยา IV</b>"])
FH='SI132|Ro404|27'
S('SI132|Ro408|13',FH,
tail="ไฟล์เฉลย A บันทึกว่า 408 กับ 404 เป็น<b>ข้อเดียวกัน ช้อยตรงกัน</b> และรุ่นพี่ตอบ Fitz-Hugh–Curtis",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — rotate 408 ออกซ้ำกับ 404 ในปีเดียวกันและคีย์รุ่นพี่ตรงกัน ช้อย E (cholecystitis) ต้องมี<b>ไข้และ Murphy sign</b> ซึ่งไม่ได้ให้มา จึงไม่มีอะไรแข่งกับ perihepatitis หลัง PID")
S('SI131|Ro409–410|15',FH,
tail="ไฟล์เฉลย A และรุ่นพี่ SI131 rotate 409–410 ตอบ <b>Fitz-Hugh–Curtis</b> ตรงกัน",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่ SI131 — โจทย์ไม่ให้ค่าตับหรือ US แต่ B (hepatitis) ควรมี<b>ตัวเหลืองหรือ ALT สูง</b> และ C อธิบายได้แค่ปวดท้องน้อย ประวัติ gonococcal PID จึงเป็นตัวตัดสิน")
S('SI128|Ro407–408|4',FH,
tail="ไฟล์เฉลย A โดยใช้บันทึกร่วมกับ rotate 411–412 ที่ระบุว่าเป็น<b>ข้อสอบเก่าที่ออกบ่อยมาก</b>",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — บันทึกในไฟล์อ้างถึง rotate 411–412 เท่านั้น ไม่ได้จดคีย์ของ 407–408 แยก แต่<b>RUQ pain หลัง PID</b> เป็นรูปแบบคลาสสิก และช้อย D กับ E ไม่มีข้อมูลถุงน้ำดีสนับสนุน")
S('SI128|Ro411–412|29',FH,
tail="ไฟล์เฉลย A พร้อมบันทึกรุ่นพี่ว่า <b>\"ข้อสอบเก่าออกบ่อยมาก\"</b>",
opinion="เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — รุ่นพี่ย้ำว่าออกบ่อยและ SI131–132 ก็ออกซ้ำด้วยคำตอบเดิม ข้อควรระวังคือเวชปฏิบัติจริงต้อง<b>ตัด gallstone (D) ด้วย US</b> และตรวจการตั้งครรภ์ก่อนสรุป")

F('SI132|Ro406|6',
interp="ถามการติดเชื้อที่ <b>พบ WBC จำนวนมากใน wet smear น้อยที่สุด (LEAST likely)</b> — ต้องแยกโรคที่เยื่อบุ<b>อักเสบ</b>ออกจากโรคที่เป็นเพียงการเสียสมดุลของเชื้อประจำถิ่น",
why="WBC ใน wet smear บอกว่ามี<b>การอักเสบ</b> BV เป็น biofilm ของ anaerobe ที่เกาะผิวเซลล์โดยไม่รุกราน และเชื้อสร้างสารที่กดการดึงดูด neutrophil จึงเห็น clue cell แต่ <b>WBC น้อยมาก</b> โดยทั่วไปไม่เกินจำนวน epithelial cell ถ้าพบ WBC มากคู่กับ clue cell ต้องหาการติดเชื้อร่วม ส่วน Trichomonas ทำลายเยื่อบุ และ gonorrhea กับ chlamydia ทำให้ปากมดลูกมีหนอง WBC จึงมาก Candida อักเสบได้ตั้งแต่น้อยถึงปานกลาง",
tail="ไฟล์เฉลย B แต่<b>คีย์รุ่นพี่ (รุ่น 405) ตอบ VVC</b>",
wrong=dict(
A="ข้อความถูก: VVC มี <b>WBC ได้บ้างถึงปานกลาง</b> เพราะ hyphae แทรกเยื่อบุและกระตุ้น neutrophil แม้หลายรายเห็นน้อย จึงมีโอกาสพบ WBC มากกว่า BV ที่ไม่รุกรานเยื่อบุ",
C="ข้อความถูก: Trichomoniasis พบ <b>WBC มากเป็นปกติ</b> เพราะเชื้อทำลายเซลล์ squamous จนเกิด vaginitis ตกขาวจึงเป็นหนองเหลืองเขียว และเป็นเหตุผลที่ต้องหาเชื้อเคลื่อนที่เมื่อเห็น WBC เต็มจอ",
D="ข้อความถูก: Chlamydial cervicitis ทำให้มี <b>mucopurulent discharge</b> จากปากมดลูกไหลลงมาปน จึงพบ WBC เกิน 10 ตัวต่อ high-power field ใน vaginal fluid ได้ แม้ไม่เห็นเชื้อ เพราะอยู่ในเซลล์",
E="ข้อความถูก: Gonorrhea ทำให้ปากมดลูกมี<b>หนองข้นและ neutrophil จำนวนมาก</b> โดยเชื้ออยู่ใน neutrophil เห็นเป็น gram-negative intracellular diplococci เมื่อย้อม Gram ไม่ใช่ใน wet smear"),
trap="เลือก <b>VVC</b> เพราะจำว่า Candida ก็มี WBC น้อย — ให้เทียบที่<b>กลไก</b>: Candida แทรกเยื่อบุจึงแดงบวมและมี WBC ได้ ส่วน BV ลงท้าย <b>-osis ไม่ใช่ -itis</b> เพราะไม่มีการอักเสบ จึงน้อยที่สุด",
summary=[
"BV: clue cell มาก lactobacilli หาย <b>WBC น้อย</b> เพราะไม่ใช่การอักเสบจริง",
"Trichomoniasis: <b>WBC มาก + trichomonad เคลื่อนที่</b> + pH &gt;5",
"Candidiasis: pseudohyphae และ budding yeast <b>WBC แปรผัน</b> ส่วนใหญ่ไม่มาก pH ปกติ",
"Cervicitis (GC/CT): WBC <b>&gt;10/HPF</b> ใน vaginal fluid โดยไม่พบเชื้อในช่องคลอด → ส่ง <b>NAAT</b>",
"Aerobic vaginitis: <b>WBC มาก + parabasal cell</b> + cocci หรือ coliform และ lactobacilli หาย",
"Clue cell ร่วมกับ WBC มาก → หา<b>การติดเชื้อร่วม</b> โดยเฉพาะ trichomoniasis และ cervicitis",
"ปวดท้องน้อย + WBC มากในตกขาว ช่วย<b>สนับสนุน PID</b>; ถ้าไม่มี WBC เลยและไม่มี mucopus โอกาสเป็น PID ต่ำ"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ตอบ VVC (A) ซึ่งพบ WBC น้อยได้จริง แต่ BV เป็นโรคที่<b>นิยามว่าไม่อักเสบ</b> จึงพบ WBC มากน้อยที่สุด และเป็นตัวเดียวที่ WBC มากทำให้ต้องหาโรคร่วม",
mnemonic="<b>\"-osis ไม่มีหนอง · -itis มี WBC\"</b>",
guide=CDC+"Bacterial Vaginosis; Trichomoniasis; Cervicitis; "+BN+"; "+WG,
variants=[
"Wet smear เห็น clue cell และ WBC เต็มจอ ทำอะไรต่อ → <b>ตรวจ NAAT หา TV, GC, CT</b>",
"หญิง 28 ปี WBC มาก ปากมดลูกมีมูกหนอง ไม่เจ็บท้อง → <b>cervicitis</b>",
"หญิง 58 ปี WBC มาก parabasal cell เด่น เยื่อบุแดงเป็นหนอง → <b>desquamative inflammatory vaginitis</b>",
"หญิงปวดท้องน้อย wet smear ไม่มี WBC และไม่มี mucopus → <b>หาสาเหตุอื่นนอกจาก PID</b>"])

F('SI132|Ro406|7',
interp="หญิงมี<b>แผลเจ็บที่ labia เป็น ๆ หาย ๆ 1 ปี</b> ตรวจพบแผลตื้นเล็กหลายแผล = <b>recurrent genital herpes</b> — ถามยาที่ควรให้ จึงต้องใช้ antiviral ไม่ใช่ antibiotic",
why="HSV-2 หรือ HSV-1 หลบอยู่ใน <b>sacral ganglia</b> แล้วกำเริบเป็นตุ่มน้ำที่แตกเป็น<b>แผลตื้น เจ็บ หลายแผล</b> ตำแหน่งเดิม ยา acyclovir ยับยั้ง viral DNA polymerase จึงลดเวลาที่มีแผลและการปล่อยเชื้อ แต่ไม่กำจัดเชื้อแฝง แบบ <b>episodic</b> ให้ 800 mg วันละ 2 ครั้ง 5 วัน เริ่มภายใน 1 วันหลังมีแผลหรือช่วง prodrome แบบ <b>suppressive</b> ให้ 400 mg วันละ 2 ครั้งทุกวัน ลดการกำเริบได้ 70–80% และเหมาะเมื่อเป็นบ่อย",
tail="ไฟล์เฉลย C และเฉลยรุ่น 405 ตอบ <b>acyclovir (genital herpes)</b> ตรงกัน",
wrong=dict(
A="Benzathine penicillin G รักษา <b>syphilis</b> ซึ่งแผลมักเดี่ยว ก้นแข็ง ไม่เจ็บ และหายเองไม่กลับเป็นซ้ำที่เดิม — จะถูกถ้าเป็นหญิงที่มี<b>แผลเดี่ยวขอบนูนแข็งไม่เจ็บ</b> 1 สัปดาห์ และ RPR 1:32",
B="Metronidazole คลุม <b>anaerobe และ Trichomonas</b> ไม่มีฤทธิ์ต่อไวรัส — จะถูกถ้าเป็นหญิงที่ตกขาวเหลืองเขียวเป็นฟอง คัน vulva แดง <b>ไม่มีแผล</b> และ wet mount เห็นเชื้อเคลื่อนที่",
D="การให้ความมั่นใจอย่างเดียวไม่พอ เพราะยาช่วย<b>ลดอาการ การกำเริบ และการแพร่เชื้อ</b> — จะถูกถ้าเป็นหญิงที่มี<b>vestibular papillomatosis</b> ตุ่มเล็กสมมาตรสองข้าง ไม่เจ็บ ไม่เป็นแผล ซึ่งเป็นลักษณะปกติ",
E="Ceftriaxone ใช้กับ <b>gonorrhea และ chancroid</b> ซึ่งแผล chancroid ลึก ขอบยุ่ย ก้นมีหนอง ไม่กลับเป็นซ้ำเป็นปี — จะถูกถ้าเป็นหญิงที่มี<b>แผลลึกเจ็บมากกับต่อมน้ำเหลืองขาหนีบเป็นหนอง</b> โดยให้ 250 mg IM"),
trap="เห็นแผลที่อวัยวะเพศแล้วให้ <b>penicillin</b> ทันที — คำตัดสินคือ <b>เจ็บ หลายแผล ตื้น เป็นซ้ำ</b> ซึ่งเป็น herpes ส่วน chancre ไม่เจ็บและ chancroid เจ็บแต่ลึกมีหนอง อย่างไรก็ตามยังต้องส่ง <b>syphilis และ HIV</b> ทุกราย",
summary=[
"Herpes: <b>ตุ่มน้ำ → แผลตื้นเจ็บหลายแผล</b> เป็นซ้ำที่เดิม มักมี prodrome แสบหรือเสียว",
"ยืนยันด้วย <b>NAAT/PCR หรือ culture จากแผล</b> และแยกชนิด HSV-1/2; ไม่ใช้ Tzanck เพราะไวต่ำ",
"ครั้งแรก: <b>acyclovir 400 mg วันละ 3 ครั้ง 7–10 วัน</b> หรือ valacyclovir 1 g วันละ 2 ครั้ง",
"กำเริบแบบ episodic: <b>acyclovir 800 mg วันละ 2 ครั้ง 5 วัน</b> หรือ valacyclovir 500 mg วันละ 2 ครั้ง 3 วัน",
"Suppressive: <b>acyclovir 400 mg วันละ 2 ครั้ง</b> หรือ valacyclovir 500 mg–1 g วันละครั้ง ทบทวนทุกปี",
"ตั้งครรภ์เคยเป็น herpes: suppressive ตั้งแต่ <b>36 สัปดาห์</b>; มีแผลหรือ prodrome ตอนเจ็บครรภ์ → <b>cesarean</b>",
"แพร่เชื้อได้แม้<b>ไม่มีแผล</b> จึงใช้ถุงยางสม่ำเสมอ บอกคู่นอน และงดร่วมเพศช่วงมีอาการ"],
opinion="เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> ตรงคีย์รุ่นพี่และ CDC 2021 — แผลเจ็บเป็นซ้ำตลอดปีมี herpes เป็นคำอธิบายหลัก แต่ควร<b>ยืนยันด้วย PCR ครั้งหนึ่ง</b>เพราะ Behçet disease ก็เป็นแผลเจ็บซ้ำได้หากมีแผลในปากร่วม",
mnemonic="<b>\"เจ็บ–ตื้น–หลายแผล–เป็นซ้ำ = Herpes → Acyclovir\"</b>",
guide=CDC+"Genital Herpes; Berek & Novak's Gynecology 17th ed. (2025) — Genital ulcer disease; "+WG,
variants=[
"หญิงเป็น genital herpes กำเริบปีละ 8 ครั้งและคู่นอนไม่ติดเชื้อ ควรให้ยาแบบใด → <b>suppressive acyclovir ทุกวัน</b>",
"หญิงครรภ์ 39 สัปดาห์เจ็บครรภ์ ตรวจพบตุ่มน้ำใหม่ที่ vulva → <b>ผ่าคลอด</b>",
"หญิงแผลในปากซ้ำ แผลอวัยวะเพศซ้ำ และ uveitis → <b>Behçet disease</b>",
"หญิงติดเชื้อครั้งแรก ปัสสาวะไม่ออก แสบมาก → <b>ให้ antiviral และใส่สายสวนชั่วคราว</b>"])

F('SI132|Ro406|9',
interp="ให้เลือกข้อความที่ถูกเรื่อง <b>vaginal pH</b> ทั้งด้านสรีรวิทยาและวิธีวัด — ต้องแยก<b>สาเหตุที่แท้จริงของ pH ที่สูงขึ้น</b> และสิ่งปนเปื้อนที่ทำให้ค่าเชื่อถือไม่ได้",
why="ค่าปกติ 3.8–4.5 มาจาก lactic acid ของ lactobacilli สิ่งที่เป็นด่างปนลงมาจึงทำให้สูงลวง <b>เลือดมี pH ราว 7.4</b> จึงไม่วัดหรือไม่แปลผลเมื่อมีเลือดปน เช่นเดียวกับ semen และน้ำคร่ำ วิธีที่ถูกคือป้ายตกขาวจาก<b>ผนังช่องคลอดด้านข้าง</b>ลงกระดาษ pH โดยตรง <b>ก่อนผสม saline หรือ KOH</b> เมื่อ flora เสีย lactobacilli ลด กรดจึงลดและ pH สูงขึ้น ส่วนหลังหมดระดู pH สูงเพราะ estrogen และ glycogen ต่ำ ไม่ใช่เพราะเซลล์หลุดลอก",
tail="ไฟล์เฉลย B แต่<b>คีย์รุ่นพี่ (รุ่น 405) ทำสีแดงที่ข้อ d</b> ทั้งที่คำอธิบายเขียนว่ากรดลดลง",
wrong=dict(
A="pH หลังหมดระดูสูงขึ้นจริง แต่สาเหตุคือ <b>estrogen ต่ำ → glycogen และ lactobacilli ลด</b> ไม่ใช่การหลุดลอก ซึ่งกลับลดลงเพราะเยื่อบุบาง — ไม่มีสถานการณ์ใดที่ exfoliation เพิ่ม pH เพราะเซลล์ที่หลุดให้ glycogen แก่ lactobacilli",
C="pH 4.0 ในหญิงหมดระดูบอกว่ายังมี <b>estrogen effect</b> เช่น ใช้ MHT หรือ vaginal estrogen จึงไม่ผิดปกติในตัวเอง — ไม่มีสถานการณ์ใดที่ค่านี้อย่างเดียวคือโรค เพราะ<b>ความผิดปกติในวัยนี้คือค่าสูง</b>",
D="เมื่อ flora เสียสมดุล <b>lactobacilli ลดและ lactic acid ลด</b> ความเป็นกรดจึงลดลงและ pH สูงขึ้น — ไม่มีสถานการณ์ใดที่ BV เพิ่มความเป็นกรด เพราะเกณฑ์ Amsel ใช้ <b>pH &gt;4.5</b>",
E="Saline มี pH ต่างจากตกขาวและ<b>เจือจางกรด</b> ทำให้ค่าเปลี่ยน ต้องวัดจากตกขาวโดยตรงก่อนผสม — ไม่มีสถานการณ์ใดที่วัดหลังผสม NSS แล้วใช้ได้ เพราะค่าที่อ่านเป็นของ<b>สารละลายผสม</b> ไม่ใช่ของช่องคลอด"),
trap="เลือก D เพราะจำว่า flora เสียแล้ว <b>pH เพิ่ม</b> แล้วสับกับคำว่า <b>acidity เพิ่ม</b> — pH กับความเป็นกรดสวนทางกัน และ A ก็หลอกด้วยผลที่ถูกแต่<b>เหตุผลผิด</b> จึงต้องอ่านทั้งสองส่วนของประโยค",
summary=[
"<b>pH สูง = กรดน้อย</b>; vaginal pH ปกติในวัยเจริญพันธุ์ 3.8–4.5 จาก lactic acid ของ lactobacilli",
"อ่านค่าเชื่อถือไม่ได้เมื่อมี <b>เลือด semen น้ำคร่ำ cervical mucus</b> หรือสารหล่อลื่นปน",
"เก็บจาก<b>ผนังด้านข้าง</b> เลี่ยงมูกปากมดลูกและ posterior fornix แล้วแตะกระดาษ pH ทันที",
"ลำดับที่โต๊ะตรวจ: <b>pH → saline wet mount → KOH + whiff test</b>",
"หลังหมดระดู pH สูงจาก <b>estrogen ต่ำ</b>; ค่ากลับเป็นกรดเมื่อได้ vaginal estrogen",
"BV, trichomoniasis และ atrophic vaginitis pH <b>&gt;4.5</b>; candidiasis pH <b>≤4.5</b> จึงใช้ pH แบ่งกลุ่มโรคก่อนส่องกล้อง",
"pH มี<b>ความไวสูงแต่จำเพาะต่ำ</b>ต่อ BV ต้องใช้ร่วมกับ Amsel ข้ออื่นให้ครบ 3 ใน 4"],
opinion="เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — คีย์รุ่นพี่ทำสีแดงที่ d (ตรงกับ D) แต่ขัดกับคำอธิบายของตัวเองที่ว่า <b>acidity ลดเมื่อ lactobacilli ถูกรบกวน</b> จึงน่าจะสับคำว่า pH กับ acidity และเป็นการจดผิดมากกว่าเจตนา",
mnemonic="<b>\"วัด pH: แห้ง–ข้าง–ไม่มีเลือด–ก่อนน้ำเกลือ\"</b>",
guide=CDC+"Diseases Characterized by Vulvovaginal Itching, Burning, Irritation, Odor, or Discharge; "+BN+"; "+WG,
variants=[
"หญิง 58 ปีใช้ vaginal estrogen 3 เดือน pH 4.2 แปลว่าอะไร → <b>ตอบสนองต่อ estrogen ดี</b>",
"หญิงร่วมเพศเมื่อเช้า ตกขาวปกติ pH 6 → <b>อาจสูงลวงจาก semen ให้วัดซ้ำ</b>",
"หญิงตกขาวเทา pH 5.5 มีเลือดกะปริบกะปรอย จะวินิจฉัย BV อย่างไร → <b>ใช้ clue cell, whiff หรือ Nugent</b>",
"หยด KOH แล้วได้กลิ่นคาว ผลนี้เรียกว่าอะไร → <b>whiff test บวก</b>"])
save('B7_2')
