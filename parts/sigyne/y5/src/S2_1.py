import sys;sys.path.insert(0,'parts/sigyne/y5');from mk import *
import mk
m='SI130|Ro411–412|17'
B(m,['ต่ำกว่าทั้งจุดตัด 25 และ 40','ผ่าน ESHRE 2024','estradiol 60 ยังไม่ต่ำ','40–45 ปีเรียก early menopause','FSH &gt;40 สองครั้งห่าง ≥4 สัปดาห์','FMR1 premutation','21-hydroxylase antibody','ถึงอายุหมดประจำเดือนปกติราว 50 ปี','MHT ไม่คุมกำเนิด','ขณะกิน COC แปลไม่ได้','POI จากเคมีบำบัด','adrenal insufficiency','ตรวจ UPT','Turner mosaic'])
S('SI133|Ro407|6',m,tail='คีย์รุ่นพี่ตีกรอบแดงที่ FSH 55 E 45 และเขียนว่า <b>"Ov. insuf : FSH↑, E↓"</b>',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — รุ่นพี่ตีกรอบ FSH 55 E 45 ตรงไฟล์ · โน้ตพิมพ์ในคีย์เขียน "Age &gt; 40yo" ซึ่งน่าจะพิมพ์ผิด เพราะ POI ต้อง<b>อายุน้อยกว่า 40 ปี</b> · โน้ตเดียวกันจดเกณฑ์ใหม่ FSH &gt;25 ไว้ด้วย ทำให้ C กับ D ก้ำกึ่ง แต่ E ผ่านทุกเกณฑ์')
R('SI133|Ro407|6',rec='ตัวพิมพ์: 6. ข้อใดเป็น ovarian insufficiency · ช้อย 1. FSH 15 E 75 2. FSH 25 E 70 3. FSH 35 E 65 4. FSH 45 E 60 5. FSH 55 E 45 · ไม่มีลายมือหรือไฮไลต์',
 key_='ตัวพิมพ์: โจทย์และช้อยเหมือนไฟล์ที่ rotate จด · กรอบแดงล้อมช้อย 5. FSH 55 E 45 (คำตอบ) · ลายมือสีเขียว: “ข้อนี้น่าจะเอาแค่ Ov. insuf : FSH↑, E↓” ลากลูกศรไปที่ช้อย 5<br>คำอธิบายพิมพ์: POI (Primary Ovarian Insufficiency) - Age &gt; 40yo - Oligomenorrhea/Amenorrhea &gt;4 months - FSH &gt; 25 IU/L (วัด 2 ครั้ง มากกว่า 4 weeks ) ถ้าอันเก่าเอา FSH &gt; 40 IU/L - +/- Estradiol &lt; 50 pg/mL<br>แผนผังลายมือสีเขียว “ภาวะ Amenorrhea” แตกเป็น 2 ทาง · “เกณฑ์ Estrogen” (วงกลม) → Random ≥ 40 · PCT : withdraw bleed ภายใน 2-7 วัน · Endometrial thickness ≥ 6 mm. → ปีกกา “E ยังดี.” · “เกณฑ์ FSH, LH” (วงกลม) → &gt; 20 : เยอะเกิน.')

m='SI130|Ro411–412|21'
B(m,['clue cells คือ squamous cell ที่มีแบคทีเรียเกาะ','ละลาย epithelial cells และ WBC','gram-negative intracellular diplococci','trichomonads เคลื่อนไหวแบบกระตุก','กลิ่นคาวปลา (whiff test)','Nugent score ของ BV','ตรวจข้างเตียงไม่ได้','หญิงใช้ vaginal swab','คัดกรองปีละครั้ง','doxycycline 100 mg วันละ 2 ครั้ง 7 วัน','tubal infertility','ส่ง NAAT หา chlamydia และ gonorrhea','gonococcal urethritis','ส่ง NAAT','เพาะเชื้อราและแยก species'])
S('SI131|Ro415–416|27',m,tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ตอบ <b>chlamydia gram stain</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — รุ่นพี่ตอบ chlamydia gram stain ตรงไฟล์ · recall มีช้อย <b>"liquid nitrogen"</b> ซึ่งคือไนโตรเจนเหลวที่ใช้จี้รอยโรค ไม่ใช่วิธีตรวจเชื้อ น่าจะจดเพี้ยนจากช้อยอื่น · D ยังเห็นเชื้อได้แม้ความไวในหญิงต่ำ จึงไม่ใช่คำตอบ')

m='SI130|Ro411–412|24'
B(m,['bladder scan ได้','ช่วงที่ต้องถ่ายเองได้','ถอดที่ 6 ชม.','หลัง vaginal hysterectomy + anterior repair','หัตถการเล็กถอดในห้องผ่าตัด','ตัด pelvic autonomic nerve บางส่วน','ซ่อม bladder dome','ควรถ่ายได้ใน 4–6 ชม.','เสี่ยงถ่ายไม่ออก','ทบทวนทุกวันว่ายังต้องใช้ไหม','งดน้ำใส 2 ชม.','สวนปัสสาวะครั้งเดียว','คาสายราว 1–2 สัปดาห์','ใส่กลับหรือสอนสวนเอง','CAUTI ส่ง urine culture'])
S('SI131|Ro415–416|29',m,tail='ไฟล์เฉลย A แม้คีย์รุ่นพี่ไฮไลต์ 24 ชม. เพราะ<b>โน้ตรุ่นพี่เองบอกว่า adnexal ถอดได้เลย</b>',
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลาง</b> — recall ของ rotate นี้จดแค่หัวข้อ "คำแนะนำการถอด urinary catheter" จำช้อยไม่ได้ ส่วน<b>คีย์รุ่นพี่</b>ไฮไลต์ 24 ชม. (E) · 24 ชม. เหมาะกับ laparoscopic hysterectomy แต่คำว่า routine กับ rapid recovery ชี้ไปที่ถอดทันทีตาม ERAS')

m='SI130|Ro411–412|25'
B(m,['ไม่พบความผิดปกติราว 1 ใน 3','ไวต่อความปวดมากขึ้น (hyperalgesia)','กระตุ้นกันสองทาง','ต้องนาน 6 เดือนขึ้นไป','ปวดเชิงกราน ≥6 เดือน','pelvic congestion','nerve entrapment (ilioinguinal, pudendal)','ส่องกล้องเฉพาะราย','กายภาพบำบัด + CBT/sex therapy','ใช้ชีวิตได้ดีขึ้นและปวดลดลง','IBS ร่วม','nerve entrapment/trigger point','bladder pain syndrome','เพิ่ม gabapentin หรือ SNRI'])
S('SI129|Ro411–412|10',m,tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ตอบ <b>poor response to traditional gyn therapy</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — recall จำได้ 2 ช้อย คือ C ที่รุ่นพี่ตอบ และ "CPP &lt;6 months" ที่รุ่นพี่แก้เป็น <b>more than</b> จึงตัด E ได้แน่ · A, B, D ไฟล์เติมเอง แต่ขัดกับ ACOG PB 218 (2020) ทุกข้อ คำตอบไม่เปลี่ยน')

m='SI130|Ro411–412|26'
B(m,['มดลูกโตกลมนุ่ม','หายเองใน 1–3 รอบ','ปวดมากขึ้นเรื่อย ๆ','ปวดเรื้อรังไม่ตามรอบเดือน','เริ่ม 6 เดือน–2 ปีหลัง menarche','prostaglandin F2α และ leukotriene','NSAIDs ตัวแรก','โดยไม่ต้องตรวจภายในหรือทำ US ทุกราย','ไม่ดีขึ้นหลังรักษา 3–6 เดือน','obstructive müllerian anomaly','มักดีขึ้นหลังมีบุตร','ibuprofen หรือ naproxen','ประเมินหา endometriosis','imperforate hymen','เลี่ยง NSAIDs'])
S('SI129|Ro409–410|15',m,tail='ไฟล์เฉลย E ตรงกับรุ่นพี่ที่ตอบ <b>primary dysmenorrhea</b>',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — recall จดเพิ่มว่าปวด<b>ร้าวหลังและต้นขา</b> หายด้วย paracetamol ซึ่งเป็นภาพของ primary โดยตรง · ช้อยเดิมมี Mittelschmerz, acute cystitis และ acute PID เป็นตัวลวง ไม่มีตัวใดปวดพร้อมประจำเดือนทุกรอบ')

m='SI130|Ro411–412|27'
B(m,['ขาด pituitary','ตัด compartment 1 ไปแล้ว','ทางออกไม่ใช่แล้ว','ผลเลือดออกตัดชั้นแรกแล้ว','มี estrogen พอ + ทางออกเปิด','ทางออกปกติแต่ estrogen ต่ำ','ไม่ออกทั้งสองแบบ','FSH สูง = compartment 2','UPT, TSH, prolactin เสมอ','MPA 10 mg/วัน 5–10 วัน','นานเกิน 3 เดือน','chronic anovulation','compartment 4 (functional hypothalamic)','Sheehan, compartment 3','compartment 1'],why=mk._E[m]['why'].split(' · recall จดว่า')[0])
op='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — '
S('SI129|Ro411–412|6',m,tail='ไฟล์เฉลย B ตรงกับรุ่นพี่ที่ตอบ <b>2,3,4</b>',
 opinion=op+'รุ่นพี่ตอบ 2,3,4 ตรงไฟล์ · recall เป็นหญิง<b>อายุ 30 ปี ขาดประจำเดือน 6 เดือน</b>ที่เคยปกติมาก่อน ไม่ได้จดว่าอ้วน แต่ผลทดสอบเหมือนกันคือได้ COC แล้วมีเลือดออก จึงตัดได้แค่ compartment 1 เท่าเดิม')
S('SI129|Ro415–416|22',m,tail='ไฟล์เฉลย B และรุ่นพี่เลือก <b>2,3,4</b> ตรงกัน',
 opinion=op+'ช้อยที่ rotate จดคือ 1,2,3,4 / 2,3,4 / 1,2,3 / 1,2 / 3,4 รุ่นพี่เลือก <b>2,3,4</b> · ช้อยเดิม 3 ใน 5 ยังมีเลข 1 อยู่ จึงตัดทิ้งได้จากเลือดที่ออก เหลือเทียบแค่ 2,3,4 กับ 3,4 ซึ่งผลนี้ยังตัดรังไข่ไม่ได้')

m='SI130|Ro413–414|1'
B(m,['ช่วงแรกมักเลือดออกกะปริบกะปรอย','androgen อ่อน','เพิ่มเสี่ยง VTE','GnRH agonist ราว 3 เดือน + ธาตุเหล็ก','ไม่มี flare','เริ่มยาช่วง mid-luteal','กระดูกบางลง','เพิ่ม add-back (estrogen + progestin ขนาดต่ำ)','ผ่าได้เลย','vasopressin','flare effect','เพิ่ม add-back therapy','leiomyosarcoma','dienogest เป็นทางเลือกที่เหมาะ'])
S('SI131|Ro411–412|13',m,tail='ไฟล์เฉลย E ตรงกับรุ่นพี่ที่ตอบ <b>leuprolide acetate</b>',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — รุ่นพี่ตอบ leuprolide acetate ตรงไฟล์ · recall จดช้อยเป็น <b>POPs</b> แทน dienogest ซึ่งเป็น progestin เหมือนกัน คุมเลือดได้แต่ไม่ลดก้อนแน่นอน จึงไม่กระทบคำตอบ · สอดคล้องกับ ACOG PB 228 (2021)')

m='SI130|Ro413–414|3'
B(m,['เลือดออกหลังร่วมเพศหรือตกขาวปนเลือด','ไม่ทำให้ขาดประจำเดือนตั้งแต่แรก','outflow obstruction','เยื่อสีน้ำเงินโป่งที่ปากช่องคลอด','พบที่ส่วนบนของช่องคลอดบ่อยที่สุด','แยกจาก cervical agenesis','ใช้ dilator กันตีบ','อย่าเจาะดูดเลือด','hematosalpinx และ endometriosis','müllerian agenesis','OHVIRA','ช่องคลอดตีบซ้ำ','pyocolpos'])
S('SI131|Ro411–412|14',m,tail='ไฟล์เฉลย C ตรงกับรุ่นพี่ที่ตอบ <b>transverse vaginal septum</b>',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — รุ่นพี่จดว่าช้อยตรงกับข้อสอบเก่า ต่างแค่อายุ 17 ปี และตอบ septum · ไฟล์เตือนว่าไม่ได้ให้ผลตรวจ hymen จึงแยกจาก <b>imperforate hymen</b> จากประวัติไม่ได้ แต่ภาวะนั้นไม่มีในช้อย')
S('SI129|Ro401–402|5',m,tail='ไฟล์เฉลย C เพราะ septum เป็น<b>สาเหตุอุดตันเพียงตัวเดียว</b>ในช้อย',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — recall เป็นหญิง 17 ปี คลำก้อน<b>กลางตัวเหนือหัวหน่าว</b> ซึ่งเข้ากับมดลูกที่คั่งเลือดมากกว่าก้อนรังไข่ · ไม่ได้จดว่ารุ่นพี่ตอบอะไร แต่ช้อยอื่นคือ cervical polyp, cancer และ submucous myoma ล้วนมีแต่ทำให้เลือดออก')
S('SI128|Ro407–408|18',m,tail='ไฟล์เฉลย C เขียนว่า <b>"suggests outflow obstruction"</b> (ไม่มีบันทึกรุ่นพี่)',
 opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — ปีนี้ไม่มีบันทึกรุ่นพี่ให้เทียบ แต่ตัดสินได้จากคำว่า <b>never menstruated</b> · A, B, D, E เป็นโรคที่เกิดหลังมีประจำเดือนแล้วทั้งหมด · สิ่งที่ขาดคือประวัติปวดเป็นรอบเดือนและผลดูปากช่องคลอด')

m='SI130|Ro413–414|6'
B(m,['ureter ข้าม iliac vessels','จุดเสี่ยงอันดับสอง','เปิด broad ligament เพื่อหา ureter','เป็นการบาดเจ็บของ bladder','ใต้ uterine artery (บ่อยสุด)','เปิด retroperitoneum ให้เห็น ureter บีบตัว','myoma ที่ cervix หรือใน broad ligament','ความร้อนจากเครื่องจี้','CT urography','ขาดส่วนล่างใกล้ bladder → ureteroneocystostomy','ไม่ตัดการบาดเจ็บจากความร้อน','กดห้ามเลือดแล้วหา ureter ก่อน','ureter อุดตัน','ureteroneocystostomy พร้อมใส่ stent','ureter ซ้ายถูกรัด'])
S('SI129|Ro401–402|26',m,tail='ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ตอบ <b>uterine artery</b>',
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — รุ่นพี่ตอบ uterine artery ตรงไฟล์ · recall ยังมีช้อย <b>vaginal angles</b> และส่วนที่เปิดเข้า trigone ซึ่ง ureter ผ่านจริงและเสี่ยงตอนเย็บมุมช่องคลอด แต่พบน้อยกว่าจุดที่ลอดใต้หลอดเลือด')

m='SI130|Ro413–414|9'
B(m,['ข้างเดียว ปวดบิดเป็นพัก ๆ','รังไข่โตเป็นตัวถ่วงให้บิด','พบราว 70%','ไข้ต่ำเมื่อรังไข่เริ่มตาย','เลือดออกทางช่องคลอดไม่ใช่อาการของโรค','tumor markers ไม่ช่วย','เห็นขั้วบิดตอนผ่าตัด','หลังมีเพศสัมพันธ์','cervical motion tenderness','ยังสงสัย torsion ส่องกล้อง','whirlpool sign จำเพาะต่อ torsion','ectopic pregnancy','รังไข่เริ่มตายจากการบิดนาน'])
S('SI128|Ro411–412|14',m,tail='ไฟล์เฉลย A โดยเขียนว่าเลือดออก <b>"points to pregnancy complications"</b>',
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ปีนี้ไม่มีบันทึกรุ่นพี่ · ไฟล์ยอมรับว่า<b>ไข้</b> (E) ก็พบไม่บ่อยในระยะแรก จึงเป็นคู่แข่งเดียว แต่ไข้ต่ำอธิบายได้จากเนื้อตายของรังไข่ ส่วนเลือดออกทางช่องคลอดไม่มีกลไกเชื่อมกับการบิดขั้ว')

m='SI130|Ro413–414|12'
B(m,['Co-test ซ้ำ 1 ปี','รักษาเกินจำเป็น','รักษา CIN 2–3','ผลปกติเมื่อคัดกรองด้วย cytology','HPV บวกหรือไม่ทราบ อายุ ≥25','LSIL + HPV ลบ','ASC-H, HSIL, AGC','เพิ่ม endocervical + endometrial sampling','LSIL (cytology) ≈ koilocyte','≥4% → colposcopy','เยื่อบุฝ่อ','cytology ซ้ำ 6 เดือน 2 ครั้ง','endocervical sampling + endometrial biopsy','ห้ามทำ ECC','ยังต้อง colposcopy'])
S('SI129|Ro401–402|X6',m,tail='ไฟล์เฉลย A ตรงกับรุ่นพี่ที่ตอบ <b>colposcopy</b>',
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — recall จำช้อยได้สองตัวคือ colposcopy (รุ่นพี่ตอบ) กับ <b>reflex HPV testing</b> ซึ่งเป็นขั้นตอนของ ASC-US ไม่ใช่ LSIL · RTCOG GY 68-038 ให้ LSIL ที่ไม่ทราบผล HPV ส่องกล้องได้เลย เมื่ออายุ 25 ปีขึ้นไป')
S('SI128|Ro401–402|4',m,tail='ไฟล์เฉลย A โดยหมายเหตุว่า <b>"Assumes age ≥25"</b> (ไม่มีบันทึกรุ่นพี่)',
 opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> ภายใต้ข้อสมมติว่า<b>อายุ ≥25 ปี</b> ซึ่งไฟล์เขียนกำกับไว้เอง · ถ้าอายุน้อยกว่านั้นต้องตาม cytology และ B จะเหมาะเฉพาะเมื่อผล HPV ลบ · ปีนี้ไม่มีบันทึกรุ่นพี่ แต่คำตอบตรง RTCOG GY 68-038')

m='SI130|Ro413–414|13'
B(m,['endotoxin (LOS) กระตุ้นการอักเสบแรง','เยื่อบุ squamous ของช่องคลอด','ตัวร่วมมากกว่าตัวก่อโรคหลัก','ชนิดหลายเชื้อ','Chlamydia เด่นสุด','polymicrobial','ราว 10–15%','ท่อตันราว 8%, 20%, 40%','NAAT จาก vaginal swab','doxycycline 100 mg วันละ 2 ครั้ง 7 วัน','รักษาคู่นอนใน 60 วัน','Chlamydia ในอดีต','ceftriaxone + doxycycline + metronidazole','Fitz-Hugh–Curtis syndrome','NAAT คัดกรอง'])
S('SI132|Ro404|15',m,tail='ไฟล์เฉลย E ตรงกับรุ่นพี่ที่ตอบ <b>chlamydia</b>',
 opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — รุ่นพี่จดว่าช้อยตรงกับข้อสอบเก่าทั้งหมดและตอบ chlamydia · คู่แข่งเดียวคือ A เพราะ gonococcus ก่อ PID ได้จริง แต่คำว่า <b>silent</b> ตัดออก เนื่องจากมักมีไข้และหนองชัดจนต้องมาพบแพทย์')
save('S2_1')
