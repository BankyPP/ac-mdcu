import sys;sys.path.insert(0,'parts/sigyne/y6');from mk6 import *
RE="Berek & Novak's Gynecology 17th ed. (2025) — Reproductive physiology; Williams Gynecology 4th ed. (2020) — Reproductive endocrinology"
PC="International Evidence-based Guideline for PCOS (2023); Berek & Novak's Gynecology 17th ed. (2025) — Polycystic ovary syndrome; Williams Gynecology 4th ed. (2020) — Polycystic ovarian syndrome and hyperandrogenism"
MT="ACOG Clinical Practice Guideline 13 (2026) — Menopause; The Menopause Society Nonhormone Therapy Position Statement (2023); Berek & Novak's Gynecology 17th ed. (2025) — Menopause"
GS="ACOG Clinical Practice Guideline 13 (2026) — Menopause; Berek & Novak's Gynecology 17th ed. (2025) — Menopause; Williams Gynecology 4th ed. (2020) — Menopausal transition and the mature woman"

F('SI127|Ro419–420|28',
interp='ให้บอก<b>ความต่างหลักระหว่าง GnRH agonist กับ antagonist</b> — ยาทั้งสองจบที่ estrogen ต่ำเหมือนกัน จึงต้องดูว่า<b>ช่วงแรกหลังเริ่มยา</b>ฮอร์โมนไปทางไหน',
why='GnRH agonist จับ receptor แล้ว<b>กระตุ้นก่อน</b> ทำให้ LH, FSH และ E2 พุ่ง (<b>flare 1–2 สัปดาห์</b>) เมื่อกระตุ้นต่อเนื่อง receptor จะลดจำนวน (down-regulation) จึงกดแกน HPO ได้ใน 2–4 สัปดาห์ ส่วน antagonist <b>แย่งจับ receptor</b> กดได้ภายในชั่วโมงถึงวันโดยไม่มี flare ปลายทางของทั้งคู่คือ hypoestrogenism จึงร้อนวูบวาบ ช่องคลอดแห้ง และมวลกระดูกลดเหมือนกัน',
tail='ไฟล์เฉลย E ว่า antagonist <b>"block receptors immediately with no flare"</b>',
wrong=dict(
A='Antagonist ให้ได้ทาง<b>ฉีดใต้ผิวหนัง</b> (cetrorelix, ganirelix) หรือ<b>กิน</b> (elagolix, relugolix) — ไม่มีสถานการณ์ใดที่ต้องพ่นจมูก เพราะยาพ่นคือ <b>agonist</b> เช่น nafarelin',
B='ทั้งสองกลุ่ม<b>ลด estradiol ได้</b> agonist แค่ช้ากว่าเพราะรอ down-regulation — ไม่มีสถานการณ์ใดที่ antagonist ลดได้ฝ่ายเดียว เพราะ agonist ก็ใช้รักษา <b>endometriosis และ myoma</b> ด้วยฤทธิ์นี้',
C='Hot flush เกิดจาก <b>estrogen ต่ำ</b> จึงพบได้ทั้งสองกลุ่ม และเป็นเหตุให้ใช้ add-back therapy — ไม่มีสถานการณ์ใดที่พบเฉพาะ antagonist เพราะ<b>ปลายทางของยาเหมือนกัน</b>',
D='Galactorrhea มาจาก <b>prolactin สูง</b> เช่น prolactinoma หรือยาต้าน dopamine — ไม่มีสถานการณ์ใดที่เป็นความต่างของสองยานี้ เพราะทั้งคู่ออกฤทธิ์ที่ <b>gonadotroph</b> ไม่ใช่ lactotroph'),
trap='จำว่า agonist แปลว่ากระตุ้น จึงคิดว่าไม่ทำให้ estrogen ต่ำ — ที่จริง agonist <b>กระตุ้นก่อนแล้วกดทีหลัง</b> ผลระยะยาวจึงเหมือนกัน ต่างกันแค่ <b>flare ช่วงต้น</b>',
summary=['Agonist = <b>flare 1–2 สัปดาห์ แล้วกด</b>; antagonist = <b>กดทันที ไม่มี flare</b> และหยุดยาแล้วฟื้นเร็ว','Agonist: <b>leuprolide, goserelin, triptorelin</b> (ฉีด) และ nafarelin (พ่นจมูก)','Antagonist: <b>cetrorelix, ganirelix</b> (ฉีด) และ elagolix, relugolix (กิน)','ใช้ agonist ใน <b>endometriosis, myoma ก่อนผ่าตัด, central precocious puberty</b> และกดรังไข่ใน IVF','IVF ใช้ antagonist <b>กัน LH surge ก่อนเก็บไข่</b> ช่วยลดความเสี่ยง OHSS และใช้ยาสั้นกว่า','ผลข้างเคียงร่วม: hot flush ช่องคลอดแห้ง <b>มวลกระดูกลด</b> จึงจำกัดเวลาใช้และติดตาม BMD','ใช้นานเกิน 6 เดือนควรให้ <b>add-back (estrogen + progestin ขนาดต่ำ หรือ norethindrone)</b>'],
opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — เป็นจุดต่างเดียวใน 5 ตัวที่เกิดจากกลไกจริง ช่วง flare มีผลทางคลินิก เช่น <b>ปวดหรือเลือดออกเพิ่มชั่วคราว</b>ในเดือนแรก จึงควรบอกผู้ป่วยไว้ก่อนเริ่มยา',
mnemonic='<b>"Agonist = พุ่งก่อนดับ · Antagonist = ดับเลย"</b>',guide=RE+"; Berek & Novak's Gynecology 17th ed. (2025) — Endometriosis",
variants=['หญิง endometriosis ฉีด leuprolide ครั้งแรก 5 วัน ปวดมากขึ้น เพราะอะไร → <b>flare effect</b>','หญิงใช้ GnRH agonist 6 เดือน ต้องใช้ต่อ ควรเพิ่มอะไร → <b>add-back therapy</b>','หญิงทำ IVF เสี่ยง OHSS สูงใน antagonist cycle ใช้อะไร trigger แทน hCG → <b>GnRH agonist</b>','เด็กหญิง 6 ปี เต้านมโต LH ตอบสนองแบบ pubertal ใช้ยาอะไร → <b>GnRH agonist แบบออกฤทธิ์ยาว</b>'])

P8='SI125|Ro409–410|23'
F(P8,
interp='หญิง<b>ระดูห่างและขนดก</b>เข้าเกณฑ์ PCOS ได้แล้ว แต่ PCOS เป็น <b>diagnosis of exclusion</b> — ถามเลือดที่ใช้<b>ตัดโรคเลียนแบบที่พบบ่อย</b> ไม่ใช่เลือดที่สนับสนุน PCOS',
why='โรคที่ทำให้ไม่ตกไข่หรือ androgen สูงคล้าย PCOS ได้แก่ <b>โรคไทรอยด์ hyperprolactinemia และ non-classic CAH</b> จึงต้องส่ง <b>TSH, prolactin และ 17-OHP</b> ทุกราย ร่วมกับ UPT เมื่อระดูขาด ส่วน FSH/E2 ใช้เมื่อระดูขาดนานหรือสงสัย POI/hypothalamic และตรวจ Cushing หรือเนื้องอกเฉพาะเมื่อมีลักษณะชี้ ทั้งไทรอยด์และ prolactin <b>รักษาแล้วรอบเดือนกลับมาได้</b> จึงห้ามข้าม',
tail='ไฟล์เฉลย B เพราะ <b>"PCOS is a diagnosis of exclusion"</b> และให้ส่ง 17-OHP กับ pregnancy test ด้วย',
wrong=dict(
A='Testosterone ช่วย<b>สนับสนุน PCOS</b> และ LH มักสูงในโรคนี้ — ไม่มีสถานการณ์ใดที่คู่นี้ตัดโรคเลียนแบบได้ เพราะ <b>non-classic CAH ก็ testosterone สูง</b>เหมือนกัน',
C='FSH/E2 แยก POI และ hypothalamic amenorrhea ซึ่งมัก<b>ไม่มีขนดก</b> จึงไม่ใช่ชุดหลักในรายนี้ — จะถูกถ้าเป็นหญิง 36 ปี ระดูห่างแล้วขาดไป 5 เดือน <b>ร้อนวูบวาบ</b> ไม่มีขนดก ก่อนจะสรุปว่าเป็น PCOS',
D='hCG ตัดการตั้งครรภ์ได้จริง แต่ progesterone บอกแค่ว่าไม่ตกไข่ และคำว่า only ทำให้<b>ขาดไทรอยด์กับ prolactin</b> — ไม่มีสถานการณ์ใดที่สองตัวนี้พอ เพราะ<b>โรคต่อมไร้ท่อยังไม่ถูกตัด</b>',
E='AMH สูงใน PCOS และใช้<b>แทนภาพ PCOM ในผู้ใหญ่</b>ได้ — ไม่มีสถานการณ์ใดที่คู่นี้ตัดโรคเลียนแบบ เพราะทั้งคู่สะท้อน<b>จำนวน follicle</b> ไม่ใช่ไทรอยด์หรือ prolactin'),
trap='เห็นชื่อ PCOS แล้วรีบเลือก testosterone + LH — อ่านกริยาให้ดี: <b>exclude mimics = TSH, prolactin, 17-OHP</b> ส่วน <b>support diagnosis = testosterone</b> ร่วมกับอัลตราซาวด์หรือ AMH',
summary=['ตัดก่อนวินิจฉัย PCOS ทุกราย: <b>TSH, prolactin, 17-OHP</b> และ urine pregnancy test ถ้าระดูขาด','17-OHP เจาะ<b>ตอนเช้า ช่วง follicular phase</b> เพราะหลังตกไข่ค่าจะสูงลวง; ค่าสูงก้ำกึ่งยืนยันด้วย ACTH stimulation test','สงสัย <b>Cushing</b>: striae ม่วง ช้ำง่าย ต้นแขนต้นขาอ่อนแรง ความดันสูง → 1-mg DST','สงสัย<b>เนื้องอก</b>: virilize เร็วเป็นเดือน testosterone หรือ DHEAS สูงมาก → ทำภาพรังไข่/ต่อมหมวกไต','ระดูขาดนาน ผอม หรือร้อนวูบวาบ → เพิ่ม <b>FSH และ E2</b> แยก hypothalamic amenorrhea กับ POI','Rotterdam 2 ใน 3 ใช้ได้<b>หลังตัดโรคอื่นแล้ว</b>เท่านั้น เพราะโรคเลียนแบบก็ครบเกณฑ์ได้','ระดูห่าง + ขนดกครบ 2 ข้อแล้ว <b>ไม่จำเป็นต้องทำอัลตราซาวด์</b>เพื่อวินิจฉัย'],
opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ตรง International PCOS Guideline 2023 สิ่งที่ช้อยขาดคือ <b>17-OHP</b> ซึ่งสำคัญเพราะมีขนดก แต่ไฟล์ก็เขียนกำกับไว้แล้ว และไม่มีช้อยใดครบกว่านี้',
mnemonic='<b>"ก่อนเรียก PCOS ต้องผ่าน T-P-17"</b> = TSH, Prolactin, 17-OHP',guide=PC,
variants=['หญิง 22 ปี ระดูห่าง ขนดก 17-OHP เช้าสูงก้ำกึ่ง ทำอะไรต่อ → <b>ACTH stimulation test</b>','หญิง 27 ปี สงสัย PCOS แต่ TSH 25 → <b>รักษา hypothyroidism แล้วประเมินรอบเดือนใหม่</b>','หญิง 30 ปี ระดูห่าง ขนดก หน้ากลม striae ม่วง → <b>1-mg dexamethasone suppression test</b>','หญิง 24 ปี ระดูขาด 3 เดือน สงสัย PCOS ตรวจอะไรเป็นอย่างแรก → <b>urine pregnancy test</b>'])
S('SI124|Ro405–406|24',P8,tail='ไฟล์ SI124 ของ Ro405–406 ให้คำตอบ <b>TSH and prolactin</b> โดยไม่มีบันทึกเพิ่มท้ายข้อ',
opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ช้อย C ใกล้ที่สุดเพราะ FSH/E2 ก็ใช้ตัด POI ได้ แต่คนที่<b>ขนดก</b>มี androgen สูงอยู่แล้ว โอกาสเป็น POI จึงน้อยกว่าไทรอยด์และ prolactin มาก')
S('SI124|Ro411–412|18',P8,tail='ไฟล์ SI124 ของ Ro411–412 ตอบ B เช่นกัน คือคู่ <b>TSH + prolactin</b> ไม่ใช่คู่ที่ใช้ยืนยันโรค',
opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — คนที่พลาดข้อนี้ใน Ro411–412 น่าจะเลือก A เพราะเป็นคู่คลาสสิกของ PCOS ให้ถามตัวเองว่า <b>"ผลผิดปกติแล้วเปลี่ยนชื่อโรคไหม"</b> TSH กับ prolactin เปลี่ยน')

F('SI126|Ro415–416|26',
interp='หญิง 15 ปี ลักษณะเพศปกติ <b>ปวดท้องน้อยเป็นรอบ</b> มีก้อนสีน้ำเงินโป่งที่ introitus แต่ดูไม่ออกว่าเป็นอะไร = <b>ทางออกของเลือดประจำเดือนตัน</b> — ถามการตรวจ ไม่ใช่การรักษา',
why='เต้านมและขนปกติแปลว่ารังไข่ทำงาน เลือดประจำเดือนจึงคั่งเหนือจุดอุดตันเป็น <b>hematocolpos/hematometra</b> สาเหตุที่คิดถึงก่อนคือ imperforate hymen แต่ต้องแยก <b>transverse vaginal septum</b> และ vaginal agenesis ที่ผ่าตัดต่างกัน <b>Ultrasound</b> เป็นภาพแรกเพราะไม่มีรังสี เห็นเลือดคั่ง มดลูก รังไข่ และไต ในคนที่ยังไม่มีเพศสัมพันธ์ใช้ทางหน้าท้องหรือ transperineal/transrectal ถ้ายังไม่ชัดจึงทำ <b>MRI pelvis</b>',
tail='ไฟล์เฉลย B และให้ผ่าตัดด้วย <b>"hymenotomy in the operating room"</b> หลังยืนยันแล้ว',
wrong=dict(
A='MRI brain ใช้หารอยโรคที่ hypothalamus/pituitary แต่รายนี้<b>แกนฮอร์โมนทำงานปกติ</b> — จะถูกถ้าเป็นหญิง 16 ปี ไม่มีเต้านม ปวดหัว ตามัว <b>FSH/LH ต่ำ</b> ไม่มีก้อนที่ปากช่องคลอด',
C='FSH/LH แยก gonadal failure กับ hypogonadotropic hypogonadism เมื่อ<b>เต้านมไม่ขึ้น</b> ไม่ช่วยบอกตำแหน่งอุดตัน — จะถูกถ้าเป็นหญิง 15 ปี ตัวเตี้ย <b>Tanner 1</b> ไม่มีอาการปวดเป็นรอบ',
D='กรีดกากบาทเป็นวิธีเปิด imperforate hymen แต่ต้อง<b>รู้ก่อนว่าเป็นอะไร</b>และทำใน OR — ไม่มีสถานการณ์ใดที่กรีดในคลินิกเป็น investigation เพราะเป็นการรักษา และ<b>เสี่ยงติดเชื้อ</b>',
E='Karyotype ใช้เมื่อ<b>ไม่มีมดลูกหรือ FSH สูง</b> เช่น AIS หรือ Turner แต่ปวดเป็นรอบแปลว่ามีเยื่อบุทำงาน — จะถูกถ้าเป็นหญิง 17 ปี เต้านมดี <b>ขนหัวหน่าวน้อยมาก</b> ช่องคลอดตันสั้น US ไม่พบมดลูก'),
trap='จำว่าเยื่อสีน้ำเงินโป่ง = cruciate incision แล้วเลือกเลย — คำถามขอ <b>investigation</b> และโจทย์บอกว่า <b>"cannot be clearly identified"</b> จึงต้องทำภาพก่อนลงมีด ถ้าถามการรักษาจึงตอบ hymenectomy',
summary=['ปวดเป็นรอบ + ลักษณะเพศปกติ + ไม่มีระดู = <b>outflow obstruction</b> ไม่ใช่ปัญหาฮอร์โมน','ภาพแรกคือ <b>ultrasound</b> ดู hematocolpos, hematometra, มดลูก และไต; ไม่ชัดใช้ <b>MRI pelvis</b>','Imperforate hymen: เยื่อบาง<b>สีน้ำเงินโป่ง</b>มากขึ้นเมื่อเบ่ง (Valsalva)','Transverse septum: เห็น<b>วง hymen ปกติ</b> ช่องคลอดสั้น เยื่อหนาสีชมพู ไม่ค่อยโป่ง','MRKH: มดลูกไม่เจริญ <b>มักไม่ปวดเป็นรอบ</b> และพบไตผิดปกติร่วมได้ราวหนึ่งในสาม','รักษา imperforate hymen: <b>hymenectomy ใน OR</b> ห้ามเจาะดูดเพราะติดเชื้อและรูปิดซ้ำได้ง่าย เลือดจึงคั่งอีก','ปล่อยไว้นานเลือดย้อนเข้าท่อนำไข่ เสี่ยง <b>endometriosis</b> และปัสสาวะไม่ออกจากก้อนกดท่อปัสสาวะ'],
opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ถ้าเห็นเยื่อโป่งชัดเจน<b>วินิจฉัยจากการตรวจร่างกายได้</b> แต่ข้อนี้กำหนดว่าระบุไม่ได้ จึงต้องมีภาพก่อน และ Ro ปีอื่นที่ใช้เคสเดียวกันแต่ถามการรักษาตอบ hymenectomy ไม่ขัดกัน',
mnemonic='<b>"น้ำเงินโป่ง: ถามตรวจ = US · ถามรักษา = เปิดใน OR"</b>',guide="ACOG Committee Opinion 780 (2019) — Diagnosis and management of hymenal variants; Berek & Novak's Gynecology 17th ed. (2025) — Congenital anomalies; Williams Gynecology 4th ed. (2020) — Anatomic disorders",
variants=['หญิง 14 ปี ปวดเป็นรอบ เห็นวง hymen ปกติ ช่องคลอดตันลึก 3 cm ทำภาพใดวางแผนผ่าตัด → <b>MRI pelvis</b>','หญิง 16 ปี เต้านมปกติ ไม่ปวดท้อง ไม่มีช่องคลอด US ไม่พบมดลูก → <b>karyotype + testosterone แยก MRKH กับ AIS</b>','ยืนยัน MRKH แล้วต้องดูอวัยวะใดเพิ่ม → <b>ไตและกระดูกสันหลัง</b>','หญิง 13 ปี ระดูมาแล้วแต่ปวดมากขึ้นทุกเดือน ช่องคลอดโป่งข้างเดียว ไตขวาหาย → <b>OHVIRA</b>'])

F('SI124|Ro405–406|13',
interp='ถามแบบ <b>NOT</b>: ยาใด<b>ไม่ใช้เป็น MHT รักษา vasomotor symptoms</b> — ต้องหาตัวที่ไม่มีฤทธิ์ estrogen ที่ศูนย์คุมอุณหภูมิ ส่วนอีก 4 ตัวเป็นสูตรที่ใช้จริง',
why='Hot flush เกิดเพราะ<b>ขาด estrogen ที่ hypothalamus</b> ยาที่ได้ผลจึงต้องมีฤทธิ์ estrogen ที่สมอง <b>SERM</b> เช่น raloxifene เป็น agonist ที่กระดูกแต่<b>เป็น antagonist ที่สมองและเต้านม</b> จึงไม่ลดและอาจเพิ่ม hot flush ใช้รักษากระดูกพรุนในหญิงหมดระดูแทน ส่วนสูตร MHT จริงคือ E+P ถ้ามีมดลูก, estrogen เดี่ยวหลังตัดมดลูก และ <b>tibolone</b> ข้อยกเว้นคือ CEE + bazedoxifene ซึ่งเป็น estrogen คู่กับ SERM ไม่ใช่ SERM เดี่ยว',
tail='ไฟล์เฉลย C ว่า raloxifene เดี่ยว <b>"does not relieve (and may worsen) hot flushes"</b>',
wrong=dict(
A='ข้อความถูก: E+P ขนาดต่ำเป็น<b>สูตรมาตรฐานของคนมีมดลูก</b> estrogen ลด hot flush ส่วน progestin กันเยื่อบุหนา เช่น หญิง 52 ปี ร้อนวูบวาบทุกคืน เริ่มที่<b>ขนาดต่ำสุดที่คุมอาการได้</b>',
B='ข้อความถูก: tibolone เป็นยากินที่ metabolite มี<b>ฤทธิ์ estrogen, progestogen และ androgen</b> จึงใช้ได้โดยไม่ต้องเติม progestin เหมาะกับคนหมดระดู ≥1 ปี แต่<b>ห้ามในคนเคยเป็นมะเร็งเต้านม</b>',
D='ข้อความถูก: estrogen ทุกวัน + <b>progestin 12–14 วันต่อเดือน</b> คือสูตร sequential มีเลือดออกเป็นรอบ เหมาะกับช่วง <b>perimenopause หรือเพิ่งหมดระดู</b> ที่ใช้ continuous แล้วเลือดมักออกกะปริบ',
E='ข้อความถูก: ตัดมดลูกแล้ว<b>ไม่มีเยื่อบุให้ป้องกัน</b> จึงใช้ estrogen เดี่ยวได้ และเสี่ยงมะเร็งเต้านมน้อยกว่าสูตรรวม ผู้มีเสี่ยง VTE นิยมใช้ <b>แบบแผ่นหรือเจลทาผิวหนัง</b>'),
trap='จำว่า SERM ใช้ในหญิงหมดระดูจึงนับเป็น HRT — ต้องถามว่า<b>ใช้รักษาอะไร</b>: raloxifene รักษา<b>กระดูกและลดมะเร็งเต้านม</b> แต่ hot flush แย่ลง ส่วน estrogen เดี่ยวผิดเฉพาะคนยังมีมดลูก',
summary=['SERM เดี่ยว <b>ไม่ลด hot flush</b> และอาจทำให้แย่ลง เพราะต้าน estrogen ที่ hypothalamus','Raloxifene: ลด<b>กระดูกสันหลังหัก</b>และมะเร็งเต้านมชนิด ER บวก แต่เพิ่ม <b>VTE</b> จึงห้ามในคนเคยมีลิ่มเลือด','Tamoxifen: antagonist ที่เต้านม แต่ <b>agonist ที่เยื่อบุมดลูก</b> จึงเสี่ยง endometrial cancer','มีมดลูก → <b>estrogen + progestogen</b>; ไม่มีมดลูก → <b>estrogen เดี่ยว</b> ทั้งแบบกินและแบบแผ่น','Ospemifene เป็น SERM กินสำหรับ <b>dyspareunia จาก GSM</b> ไม่ใช่ hot flush','CEE + bazedoxifene: SERM ทำหน้าที่<b>กันเยื่อบุแทน progestin</b> ใช้ในคนมีมดลูก','ใช้ estrogen ไม่ได้ → <b>SSRI/SNRI, fezolinetant, elinzanetant</b> ซึ่งไม่ใช่ฮอร์โมน'],
opinion='เห็นด้วยกับคำตอบ C <b>ความมั่นใจสูง</b> — คำว่า alone สำคัญ เพราะ SERM ที่จับคู่กับ estrogen (<b>CEE + bazedoxifene</b>) ใช้รักษา hot flush ได้จริง ส่วนอีก 4 สูตรเป็น MHT มาตรฐานทั้งหมด',
mnemonic='<b>"SERM ช่วยกระดูก ไม่ช่วยร้อน"</b>',guide=MT,
variants=['หญิง 60 ปี กระดูกสันหลังบาง เสี่ยงมะเร็งเต้านมสูง ไม่มี hot flush → <b>raloxifene</b>','หญิง 63 ปี กิน raloxifene แล้วขาบวมข้างเดียว คิดถึงภาวะใด → <b>DVT</b>','หญิงมะเร็งเต้านมกิน tamoxifen มีเลือดออกทางช่องคลอด → <b>TVS + endometrial sampling</b>','หญิงกิน tamoxifen ร้อนวูบวาบ เลี่ยงยาต้านซึมเศร้าตัวใด → <b>paroxetine (ยับยั้ง CYP2D6)</b>'])
save('N15_2')
