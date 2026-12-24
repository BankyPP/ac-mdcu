import sys;sys.path.insert(0,'parts/sigyne/y6');from mk6 import *
AM="Williams Gynecology 4th ed. (2020) — Amenorrhea; Berek & Novak's Gynecology 17th ed. (2025) — Amenorrhea; ESHRE Guideline: Premature Ovarian Insufficiency (2024)"
RE="Berek & Novak's Gynecology 17th ed. (2025) — Reproductive physiology; Williams Gynecology 4th ed. (2020) — Reproductive endocrinology"
PC="International Evidence-based Guideline for PCOS (2023); Berek & Novak's Gynecology 17th ed. (2025) — Polycystic ovary syndrome; Williams Gynecology 4th ed. (2020) — Polycystic ovarian syndrome and hyperandrogenism"

F('SI134|Ro403|37',
interp='ระดูไม่สม่ำเสมอและ<b>ขาดมา 6 เดือน</b> ตรวจร่างกายปกติ UPT ลบ = <b>secondary amenorrhea ที่ตัดการตั้งครรภ์แล้ว</b> — ถามเลือดที่ต้องส่งเป็นชุดแรกเพื่อหาต้นเหตุ',
why='Secondary amenorrhea คือระดูขาด ≥3 เดือนในคนที่เคยมาสม่ำเสมอ หรือ <b>≥6 เดือน</b>ในคนที่มาไม่สม่ำเสมอ ขั้นแรกคือ UPT เมื่อลบแล้วส่ง <b>TSH และ prolactin</b> เพราะโรคไทรอยด์กับ hyperprolactinemia พบบ่อย รักษาได้ และตรวจร่างกายอาจไม่พบอะไร กลไกคือ TRH ที่สูงใน hypothyroidism กระตุ้น prolactin แล้ว <b>prolactin กด GnRH</b> จึงไม่ตกไข่ ถ้าทั้งคู่ปกติจึงดู FSH/E2 หรือ progestin challenge ต่อ',
tail='ไฟล์ Key 403 ติ๊ก A ลายมือเขียน <b>"Approach 2° amenorrhea"</b> และขีดเส้นใต้ UPT negative',
wrong=dict(
B='ขาดระดูมา 6 เดือน ถ้าตั้งครรภ์จริง <b>UPT ต้องบวกแล้ว</b> เจาะเลือดซ้ำจึงไม่ได้ข้อมูลเพิ่ม — จะถูกถ้าเป็นหญิง 27 ปี ระดูขาด 5 สัปดาห์ ปวดท้องน้อยข้างเดียว และ<b>ยังไม่ได้ตรวจการตั้งครรภ์</b>',
C='Karyotype หาความผิดปกติของโครโมโซม ใช้หลังรู้ว่า<b>รังไข่ล้มเหลว</b>หรือไม่มีมดลูก — จะถูกถ้าเป็นหญิง 28 ปี ระดูขาด 8 เดือน TSH/PRL ปกติ และ <b>FSH 70 IU/L ตรวจซ้ำยังสูง</b>',
D='17-OHP ใช้คัดกรอง <b>non-classic CAH</b> แต่โจทย์ตรวจร่างกายปกติ ไม่มี androgen เกิน — จะถูกถ้าเป็นหญิง 20 ปี ระดูห่าง <b>ขนดก สิวมาก</b>ตั้งแต่วัยรุ่น TSH/PRL ปกติ และพี่สาวเป็น CAH',
E='Cortisol สุ่มเจาะแกว่งตามเวลาของวันจึง<b>แปลผลไม่ได้</b> — ไม่มีสถานการณ์ใดที่ส่งเป็นชุดแรกของระดูขาด เพราะแม้สงสัย Cushing ก็ต้องใช้ <b>1-mg DST หรือ 24-hr UFC</b>'),
trap='เห็นระดูขาดแล้วเลือก β-hCG ทันที ซึ่งถูกเฉพาะตอน<b>ยังไม่รู้ผลการตั้งครรภ์</b> — โจทย์ให้ UPT negative มาแล้วเพื่อบอกว่าผ่านขั้นนั้น ขั้นต่อไปจึงเป็น <b>TSH + prolactin</b> ไม่ใช่ตรวจการตั้งครรภ์ซ้ำ',
summary=['ลำดับตรวจ secondary amenorrhea: <b>UPT → TSH + prolactin → FSH/E2</b> ± progestin challenge','เกณฑ์: ขาด <b>≥3 เดือน</b>ถ้าเคยมาสม่ำเสมอ หรือ <b>≥6 เดือน</b>ถ้ามาไม่สม่ำเสมอ','TSH สูง → รักษา <b>hypothyroidism ก่อน</b> แล้ว prolactin ที่สูงร่วมมักลดลงเอง','Prolactin สูง: ทวนยา (<b>antipsychotic, metoclopramide</b>) ตรวจซ้ำ แล้วทำ MRI pituitary เมื่อไม่มีสาเหตุอื่น','FSH สูง + E2 ต่ำ อายุ &lt;40 = <b>POI</b>; FSH ต่ำหรือปกติ + E2 ต่ำ = hypothalamic/pituitary','Progestin challenge แล้วเลือดมา = มี <b>estrogen พอ แต่ไม่ตกไข่</b> เช่น PCOS','ให้ E+P แล้วเลือดยังไม่มา = <b>ปัญหาที่มดลูกหรือทางออก</b> เช่น Asherman syndrome ยืนยันด้วย hysteroscopy'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — คีย์ทั้งสองไฟล์ของ Ro403 เลือก PRL + TSH ตรงกัน ในเวชปฏิบัติมักส่ง <b>FSH พร้อมกันในครั้งเดียว</b>เพื่อไม่ต้องนัดซ้ำ แต่ไม่มีในช้อยจึงไม่กระทบคำตอบ',
mnemonic='<b>"ระดูขาด: ท้องไหม → ไทรอยด์/น้ำนม → รังไข่ → มดลูก"</b>',guide=AM,
variants=['หญิง 31 ปี ระดูขาด 7 เดือน UPT ลบ TSH และ PRL ปกติ ส่งอะไรต่อ → <b>FSH และ estradiol</b>','หญิง 26 ปี ระดูขาด มีน้ำนมไหล ตามัวด้านข้าง PRL 250 → <b>MRI pituitary</b>','หญิง 22 ปี นักวิ่งมาราธอน BMI 16.5 ระดูขาด FSH, LH, E2 ต่ำ → <b>functional hypothalamic amenorrhea</b>','หญิง 35 ปี กิน risperidone ระดูขาด PRL สูง ทำอะไรก่อน → <b>ปรึกษาจิตแพทย์เรื่องเปลี่ยนยา</b>'])
R('SI134|Ro403|37',k1='ลายมือ: “Approach 2° amenorrhea” เขียนข้างช้อย · ขีดเส้นใต้คำว่า UPT negative · เครื่องหมายถูกที่ A · รูป/สไลด์ที่แปะ: ไม่มี')

F('SI124|Ro403–404|19',
interp='ถามสรีรวิทยาว่า<b>ความยาวและความสมบูรณ์ของ luteal phase</b> ถูกกำหนดจากอะไร — ต้องรู้ว่า corpus luteum มาจากไหน และทำไมคุณภาพช่วง follicular จึงส่งผลถึงหลังตกไข่',
why='Corpus luteum คือ <b>granulosa และ theca cell ของ follicle ที่เพิ่งตกไข่</b>แล้วเปลี่ยนมาสร้าง progesterone ถ้า FSH ช่วงต้นรอบพอ follicle จะมี granulosa cell มากและมี <b>LH receptor</b> พอ corpus luteum จึงทำงานได้ราว <b>14 วัน</b> ถ้า follicle โตไม่ดี progesterone จะต่ำหรือหมดเร็ว (luteal phase defect) ช่วงหลังตกไข่ยังต้องมี LH pulse ค้ำไว้ และถ้าตั้งครรภ์ hCG จะเข้ามารับช่วงต่อ',
tail='ไฟล์เฉลย D ส่วนบันทึกรุ่นพี่จำคำตอบว่า <b>"size of antral (follicle)"</b> ซึ่งหมายถึงเรื่องเดียวกัน',
wrong=dict(
A='Prolactin รบกวนรอบเดือนเฉพาะเมื่อ<b>สูงผิดปกติ</b>โดยไปกด GnRH ระดับปกติไม่ได้เป็นตัวตั้งความยาว luteal phase — ไม่มีสถานการณ์ใดที่เป็นปัจจัยหลักในรอบปกติ เพราะ <b>corpus luteum พึ่ง LH</b>',
B='Cervical mucus ใสยืดช่วงใกล้ตกไข่จาก estrogen และช่วยให้ <b>sperm ผ่าน</b> จึงเป็นผลของฮอร์โมน ไม่ใช่ตัวกำหนด — ไม่มีสถานการณ์ใดที่ mucus กำหนด luteal phase เพราะ<b>ไม่ได้สร้างฮอร์โมน</b>',
C='จำนวน primordial follicle คือ <b>ovarian reserve</b> บอกปริมาณ ไม่ได้บอกคุณภาพ — ไม่มีสถานการณ์ใดที่กำหนด luteal phase โดยตรง เพราะแต่ละรอบใช้ <b>dominant follicle ใบเดียว</b>',
E='Endometrium <b>ตอบสนองต่อ</b> estrogen และ progesterone จึงเป็นปลายทาง — ไม่มีสถานการณ์ใดที่เยื่อบุกำหนดอายุ corpus luteum เพราะแม้<b>ตัดมดลูกแล้วรังไข่ยังตกไข่เป็นรอบ</b>'),
trap='มองว่า luteal phase เป็นเรื่องหลังตกไข่ล้วน ๆ จึงเลือก prolactin — ให้ไล่ย้อนว่า <b>corpus luteum คือ follicle ใบเดิม</b> คุณภาพก่อนตกไข่จึงเป็นตัวกำหนด ส่วนช้อยอื่น<b>ไม่ได้สร้าง corpus luteum</b>',
summary=['Follicle ดี → corpus luteum ดี → <b>progesterone พอราว 14 วัน</b> เยื่อบุจึงพร้อมรับตัวอ่อน','<b>Luteal phase ค่อนข้างคงที่</b> ความยาวรอบที่ต่างกันมาจาก follicular phase เป็นหลัก','วันตกไข่ประมาณได้จาก <b>ความยาวรอบลบ 14</b> เช่น รอบ 35 วัน ตกไข่ราววันที่ 21','FSH เพิ่ม granulosa cell, aromatase และ <b>LH receptor</b> เตรียมไว้ก่อน LH surge จึงสร้าง progesterone ต่อได้','Progesterone สูงสุด<b>ราว 7 วันหลังตกไข่</b> (mid-luteal) เจาะเพื่อยืนยันว่ามีการตกไข่','ไม่ตั้งครรภ์ → <b>luteolysis</b> progesterone ตก เยื่อบุหลุด; ตั้งครรภ์ → hCG จาก trophoblast ค้ำ corpus luteum ต่อ','รกรับหน้าที่สร้าง progesterone แทนช่วงราว <b>7–9 สัปดาห์</b> (luteal–placental shift)'],
opinion='เห็นด้วยกับคำตอบ D <b>ความมั่นใจสูง</b> — ตรงทั้งเฉลยในไฟล์และสิ่งที่รุ่นพี่จำได้ ข้อควรรู้คือ<b>ยังไม่มีการตรวจมาตรฐาน</b>ที่วินิจฉัย luteal phase defect ได้แน่นอน จึงใช้เป็นหลักสรีรวิทยามากกว่าการวินิจฉัยในคลินิก',
mnemonic='<b>"Follicle ดี = Luteum ดี"</b> เพราะเป็นเซลล์ชุดเดียวกัน',guide=RE,
variants=['หญิงรอบเดือน 32 วันสม่ำเสมอ น่าจะตกไข่วันที่เท่าไร → <b>ราววันที่ 18</b>','หญิงรอบ 28 วัน เจาะ progesterone เพื่อยืนยันตกไข่วันใด → <b>ราววันที่ 21</b>','ตัด corpus luteum ตอนตั้งครรภ์ 6 สัปดาห์ ต้องให้อะไร → <b>progesterone ทดแทน</b>','ผู้หญิงทำ IVF ได้ GnRH analogue กดการหลั่ง LH ต้องเสริมอะไรหลังเก็บไข่ → <b>luteal phase support ด้วย progesterone</b>'])

F('SI124|Ro407–408|23',
interp='ให้เลือก<b>รูปแบบ gonadotropin ที่พบบ่อยใน PCOS</b> — ต้องเชื่อม GnRH pulse ที่ถี่ขึ้นกับการหลั่ง LH และแยกจากรูปแบบของ ovarian insufficiency กับ hypothalamic amenorrhea',
why='PCOS มี <b>GnRH pulse ถี่กว่าปกติ</b> ซึ่งกระตุ้น pituitary ให้หลั่ง LH มากกว่า FSH จึงเห็น <b>LH สูงขณะที่ FSH ปกติหรือค่อนไปทางต่ำ</b> LH ที่สูงร่วมกับ insulin กระตุ้น theca cell สร้าง androgen ส่วน FSH ที่ไม่พอทำให้ follicle หยุดโตกลางทาง จึงไม่ตกไข่และมี follicle เล็กจำนวนมาก อัตราส่วน <b>LH:FSH &gt;2</b> พบได้บ่อยโดยเฉพาะในคนผอม แต่<b>ไม่ใช่เกณฑ์วินิจฉัย</b>',
tail='ไฟล์เฉลย B พร้อมระบุว่า LH:FSH <b>"often &gt;2 (not required for diagnosis)"</b>',
wrong=dict(
A='PCOS ไม่ตกไข่จึงไม่มี corpus luteum ทำให้ <b>progesterone ต่ำ</b> และ LH มักสูง ช้อยนี้จึงกลับด้านทั้งสองตัว — จะถูกถ้าเป็นหญิงปกติช่วง <b>mid-luteal phase</b> ที่ progesterone สูงและกด LH ลง',
C='LH และ FSH ต่ำทั้งคู่ = <b>hypogonadotropic hypogonadism</b> สมองหลั่ง GnRH น้อย estrogen จึงต่ำ — จะถูกถ้าเป็นหญิง 21 ปี นักบัลเลต์ <b>BMI 16 อดอาหาร</b> ระดูขาด 8 เดือน และไม่มีขนดก',
D='FSH สูงเด่นแปลว่า<b>รังไข่เริ่มหมด follicle</b> inhibin B ลดจึงปล่อยเบรก FSH ก่อน LH — จะถูกถ้าเป็นหญิง 45 ปี รอบเริ่มสั้นลงและไม่สม่ำเสมอ ร้อนวูบวาบเป็นบางคืน (<b>perimenopause</b>)',
E='สูงมากทั้งคู่ = <b>hypergonadotropic hypogonadism</b> เพราะขาด E2 และ inhibin มายับยั้ง — จะถูกถ้าเป็นหญิง 34 ปี ระดูขาด 6 เดือน ร้อนวูบวาบ E2 ต่ำมาก (<b>POI</b>)'),
trap='จำแค่ว่า "ไม่ตกไข่ = gonadotropin ผิดปกติ" แล้วเลือกสูงทั้งคู่ — ให้ดูว่ารังไข่ยังทำงานไหม: <b>PCOS มี estrogen อยู่ FSH จึงไม่สูง</b> ส่วนสูงทั้งคู่คือรังไข่หมด และต่ำทั้งคู่คือ<b>สมองไม่สั่ง</b>',
summary=['PCOS: <b>LH สูง FSH ปกติ</b> androgen สูง estrogen ไม่ต่ำ progesterone ต่ำเพราะไม่ตกไข่','POI/menopause: <b>FSH และ LH สูง</b> โดย FSH เด่นกว่า ร่วมกับ E2 ต่ำ','Hypothalamic amenorrhea: <b>FSH, LH, E2 ต่ำหรือปกติค่อนต่ำ</b> จากเครียด น้ำหนักลด ออกกำลังหนัก','LH + insulin → <b>theca cell สร้าง androgen</b>; insulin ยังลด SHBG ทำให้ free testosterone เพิ่ม','วินิจฉัยใช้ <b>Rotterdam 2 ใน 3</b>: oligo/anovulation, hyperandrogenism, polycystic ovary (หรือ AMH ในผู้ใหญ่)','<b>LH:FSH ratio ไม่อยู่ในเกณฑ์</b> ค่าปกติไม่ตัด PCOS ออก','Estrogen ที่ไม่มี progesterone คาน → เสี่ยง <b>endometrial hyperplasia</b> ต้องป้องกันเยื่อบุด้วย progestin'],
opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — เป็นแบบฉบับตามตำราและตรงเฉลยในไฟล์ แต่ International PCOS Guideline 2023 <b>ไม่ใช้ LH หรือ LH:FSH วินิจฉัย</b> จึงควรจำเป็นพยาธิสรีรวิทยา ไม่ใช่การตรวจที่ต้องส่งทุกราย',
mnemonic='<b>"PCOS = LH นำ · หมดไข่ = FSH นำ · สมองหลับ = ต่ำทั้งคู่"</b>',guide=PC,
variants=['หญิง 29 ปี ระดูขาด 5 เดือน FSH 65, LH 40, E2 ต่ำ → <b>premature ovarian insufficiency</b>','หญิง 24 ปี PCOS ให้ progestin 10 วันแล้วหยุด คาดว่าเกิดอะไร → <b>มี withdrawal bleeding</b>','หญิง 19 ปี anosmia ไม่มีเต้านม LH/FSH ต่ำ → <b>Kallmann syndrome</b>','หญิง PCOS เลือดออกกะปริบกะปรอยมา 1 ปี เยื่อบุหนา ควรทำอะไร → <b>endometrial sampling</b>'])

F('SI126|Ro415–416|38',
interp='หญิง<b>อ้วนและระดูห่าง</b>ที่สงสัย PCOS มี ovulatory dysfunction แล้ว 1 ข้อ — ถามเลือดที่ช่วย<b>เติมเกณฑ์ข้อที่สอง</b>ให้ครบ Rotterdam ไม่ใช่การตรวจหาโรคที่เลียนแบบ',
why='Rotterdam ใช้ 2 ใน 3 คือ oligo/anovulation, <b>hyperandrogenism ทางคลินิกหรือทางเลือด</b> และ polycystic ovary (หรือ AMH สูงในผู้ใหญ่) เมื่อมีระดูห่างแล้ว testosterone ที่สูงจึงทำให้ครบเกณฑ์ได้เลย ความอ้วนเพิ่ม insulin ซึ่งกระตุ้น theca cell และ<b>ลด SHBG</b> จึงควรดู <b>total กับ free testosterone</b> (หรือ free androgen index) เพราะ total อย่างเดียวอาจดูปกติ ก่อนสรุปต้องตัดโรคไทรอยด์ prolactin สูง และ non-classic CAH',
tail='ไฟล์เฉลย A และย้ำว่า <b>"LH:FSH ratio is not a diagnostic criterion"</b>',
wrong=dict(
B='LH มักสูงใน PCOS จริง แต่หลั่งเป็นจังหวะ แกว่งมาก และ<b>คนอ้วนอาจปกติ</b> จึงไม่อยู่ในเกณฑ์ — ไม่มีสถานการณ์ใดที่ LH ยืนยัน PCOS เพราะ Rotterdam <b>ไม่นับ gonadotropin</b>',
C='Progesterone ช่วง mid-luteal บอกแค่ว่า<b>ตกไข่หรือไม่</b> ซึ่งระดูห่างบอกอยู่แล้ว — จะถูกถ้าเป็นหญิง 26 ปี ขนดกชัด <b>แต่รอบเดือน 28 วันสม่ำเสมอ</b> สงสัยว่าไม่ตกไข่จริง',
D='Estrogen ใน PCOS มัก<b>ปกติ</b> เพราะ androgen ถูกเปลี่ยนเป็น estrone ในไขมัน — ไม่มีสถานการณ์ใดที่ยืนยัน PCOS เพราะ <b>estrogen ไม่ใช่เกณฑ์</b> มีที่ใช้คู่กับ FSH ตอนสงสัย POI',
E='Cortisol ใช้สืบค้น <b>Cushing syndrome</b> ที่อ้วนและระดูผิดปกติได้เหมือนกัน — ไม่มีสถานการณ์ใดที่ยืนยัน PCOS เพราะเป็นการตัดโรคอื่น ส่งเมื่อมี <b>striae ม่วง ช้ำง่าย กล้ามเนื้อต้นขาอ่อนแรง</b>'),
trap='จำว่า LH:FSH &gt;2 เป็นตัววินิจฉัย PCOS แล้วเลือก LH — ให้ยึดเกณฑ์ปัจจุบันซึ่งมีแต่ <b>ovulation, androgen, ovary/AMH</b> และแยกว่า <b>"ยืนยัน" = testosterone</b> ส่วน "ตัดโรคอื่น" = TSH, PRL, 17-OHP',
summary=['Rotterdam <b>2 ใน 3</b>: ระดูห่าง/ไม่ตกไข่, androgen สูง (คลินิกหรือเลือด), PCOM หรือ AMH สูง','ตรวจเลือดชุดยืนยัน: <b>total + free testosterone</b>; ถ้าปกติแต่ยังสงสัยอาจเพิ่ม androstenedione, DHEAS','มี<b>ระดูผิดปกติ + ขนดกชัด</b>แล้ว วินิจฉัยได้โดยไม่ต้องมีผล testosterone หรืออัลตราซาวด์','Testosterone <b>สูงมากและ virilize เร็ว</b> → หาเนื้องอกรังไข่หรือต่อมหมวกไตก่อน','COC เพิ่ม SHBG และกด androgen ต้อง<b>หยุดราว 3 เดือน</b>ก่อนเจาะจึงแปลผลได้','PCOS ทุกราย: วัด BMI, BP, lipid และ <b>75-g OGTT</b> เพราะเสี่ยงเบาหวานและโรคหัวใจสูง','วัยรุ่นต้องมี<b>ทั้งระดูผิดปกติและ androgen สูง</b> ไม่ใช้ภาพรังไข่หรือ AMH วินิจฉัย'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจสูง</b> — ใน 5 ตัวมี testosterone ตัวเดียวที่อยู่ในเกณฑ์ Rotterdam และ PCOS Guideline 2023 จุดที่ต้องระวังคือ<b>คนอ้วน SHBG ต่ำ</b> total testosterone อาจไม่สูง จึงควรดู free ด้วย',
mnemonic='<b>"ยืนยันด้วย T · ตัดออกด้วย TSH-PRL-17OHP"</b>',guide=PC,
variants=['หญิง 23 ปี ระดูห่าง ขนดก total testosterone ปกติ SHBG ต่ำ ดูค่าใดต่อ → <b>free testosterone/FAI</b>','หญิง 30 ปี เสียงห้าว clitoromegaly ใน 4 เดือน testosterone สูงมาก → <b>ภาพรังไข่และต่อมหมวกไตหาเนื้องอก</b>','หญิง 25 ปี ระดูห่าง + ขนดกชัด TSH, PRL, 17-OHP ปกติ → <b>วินิจฉัย PCOS ได้เลย</b>','หญิง PCOS BMI 33 ตรวจเบาหวานด้วยวิธีใดไวสุด → <b>75-g OGTT</b>'])

S('SI134|Ro408|3','SI131|Ro409–410|12',
interp='หญิง 30 ปี ระดูขาดรวม 2 ปี 4 เดือน เคยมาปกติก่อนกินยาคุม และ<b>หยุดยาแล้วระดูขาดอีก</b> = <b>secondary amenorrhea</b> — ถามฮอร์โมนในเลือดชุดแรกที่ควรส่งหาต้นเหตุ',
why='ระดูที่มาขณะกินยาคุมเป็น <b>withdrawal bleeding</b> บอกแค่ว่าเยื่อบุและทางออกใช้ได้ ไม่ได้บอกว่าแกน HPO ทำงาน และยาคุม<b>ไม่ทำให้ระดูขาดถาวร</b> ถ้าหยุดเกิน 3 เดือนแล้วไม่มาต้องหาโรค ลำดับคือ UPT แล้ว <b>TSH + prolactin</b> เพราะ hypothyroidism เพิ่ม TRH ซึ่งกระตุ้น prolactin แล้ว prolactin กด GnRH ทั้งคู่พบบ่อยและรักษาได้ ถ้าปกติจึงส่ง FSH/E2 แยก POI จาก hypothalamic amenorrhea',
tail='ไฟล์ Key 134 รวม ไฮไลต์ข้อ b <b>"ตรวจ serum TSH and PRL"</b>',
wrong=dict(
A='FSH/LH แยก<b>รังไข่ล้มเหลวกับสมองไม่สั่ง</b> เป็นขั้นหลังตัดไทรอยด์กับ prolactin แล้ว — จะถูกถ้าเป็นหญิง 33 ปี ระดูขาด 8 เดือน ร้อนวูบวาบ <b>TSH และ PRL ปกติแล้ว</b>',
C='E2 ค่าเดียวแกว่งตามวันและ<b>บอกตำแหน่งโรคไม่ได้</b> ต้องแปลคู่กับ FSH — ไม่มีสถานการณ์ใดที่ส่ง E2 เดี่ยวเป็นชุดแรก เพราะ E2 ต่ำพบได้ทั้ง <b>POI และ hypothalamic amenorrhea</b>',
D='Testosterone/DHEAS ใช้หาแหล่ง <b>androgen เกิน</b>จากรังไข่หรือต่อมหมวกไต แต่โจทย์ไม่มีขนดก สิว หรือเสียงห้าว — จะถูกถ้าเป็นหญิง 30 ปี ระดูขาดร่วมกับ<b>ขนดกเร็ว เสียงห้าว</b> ใน 6 เดือน',
E='17-OHP คัดกรอง <b>non-classic CAH</b> ซึ่งมักระดูผิดปกติและขนดกตั้งแต่วัยรุ่น ไม่ใช่เคยมาปกติมาก่อน — จะถูกถ้าเป็นหญิง 19 ปี ระดูห่างตั้งแต่เริ่มมี <b>ขนดกและสิวรุนแรง</b> และมีญาติเป็น CAH'),
trap='เชื่อว่าระดูขาดเพราะ "ยาคุมตกค้าง" (post-pill amenorrhea) แล้วรอดู หรือข้ามไปส่ง FSH/LH ก่อน — ยาคุมเพียง<b>บังโรคเดิมไว้</b> ให้เริ่มหาโรคที่พบบ่อยและแก้ง่ายก่อน คือ <b>ไทรอยด์และ prolactin</b>',
opinion='เห็นด้วยกับคำตอบ B <b>ความมั่นใจสูง</b> — ตรงคีย์ที่ไฮไลต์ b และข้อ 2 ของ rotate เดียวกันใช้โจทย์เดิมถามขั้นถัดไป ในชีวิตจริงต้อง<b>ตรวจ UPT ก่อน</b> และหลายแห่งส่ง FSH พร้อมกันได้เมื่อหยุดยาคุมแล้ว')

L6='SI125|Ro405–406|21'
F(L6,
interp='ถามตัวที่<b>จุดชนวน LH surge กลางรอบ</b>โดยตัด LH ออกจากช้อยแล้ว — ต้องรู้ว่า feedback ของฮอร์โมนจากรังไข่ต่อ pituitary <b>เปลี่ยนจากลบเป็นบวก</b>เมื่อใด',
why='เกือบทั้งรอบ estradiol กด LH/FSH แบบ negative feedback แต่เมื่อ dominant follicle สร้าง <b>E2 สูงราว 200 pg/mL ขึ้นไปค้างนานประมาณ 50 ชั่วโมง</b> ผลจะกลับเป็น <b>positive feedback</b> เพิ่ม GnRH receptor และความไวของ pituitary จึงหลั่ง LH ออกมามาก ไข่ตกราว <b>34–36 ชั่วโมงหลังเริ่ม surge</b> progesterone ที่ขึ้นเล็กน้อยก่อนตกไข่ช่วยเสริม surge แต่ไม่ใช่ตัวเริ่ม',
tail='ไฟล์เฉลย E และบันทึกว่าช้อยต้นฉบับคือ <b>FSH, progesterone, testosterone, estrogen</b>',
wrong=dict(
A='Corpus luteum <b>เกิดหลังตกไข่</b> และ progesterone ขนาดสูงกลับกด LH — ไม่มีสถานการณ์ใดที่เป็นตัวเริ่ม surge เพราะ<b>ลำดับเวลากลับกัน</b> จึงใช้ progestin คุมกำเนิดได้',
B='Inhibin A สูงช่วง luteal phase มีหน้าที่<b>กด FSH</b>ไม่ให้ follicle ชุดใหม่โต — ไม่มีสถานการณ์ใดที่กระตุ้น LH surge เพราะ inhibin <b>ออกฤทธิ์ยับยั้ง</b>และจาก corpus luteum ก็เกิดหลังตกไข่แล้ว',
C='ก่อนตกไข่ GnRH pulse จะ<b>ถี่ขึ้น</b>ซึ่งหนุน LH ส่วน pulse ช้าลงเป็นลักษณะของ luteal phase และหนุน FSH — ไม่มีสถานการณ์ใดที่ pulse ช้าลงทำให้เกิด surge เพราะ<b>ลดการหลั่ง LH</b>',
D='FSH เลี้ยง follicle ให้โตและสร้าง E2 แล้วมี <b>FSH surge เล็ก ๆ พร้อม LH</b> แต่เป็นผลร่วม — ไม่มีสถานการณ์ใดที่ FSH ขึ้นลำพังจุด surge ได้ เพราะต้องผ่าน <b>estradiol ที่สูงค้าง</b>ก่อน'),
trap='จำว่า estrogen กด LH จึงไม่กล้าเลือก — ให้ดู<b>ระดับและระยะเวลา</b>: ต่ำหรือปานกลาง = กด, <b>สูงค้างราว 2 วัน = กระตุ้น</b> ส่วน progesterone เด่นหลังตกไข่จึงเป็นผลของ surge ไม่ใช่เหตุ',
summary=['LH surge เริ่มจาก <b>E2 ≥200 pg/mL นานราว 50 ชม.</b> → เปลี่ยนจาก negative เป็น positive feedback','ไข่ตก <b>34–36 ชม. หลังเริ่ม surge</b> และราว 10–12 ชม. หลัง LH ถึงจุดสูงสุด','ชุดตรวจ LH ในปัสสาวะบวก → คาดว่าตกไข่ใน<b> 1–2 วัน</b> ควรมีเพศสัมพันธ์ช่วงนั้น','หน้าที่ LH surge: ไข่ทำ <b>meiosis I ต่อจนถึง metaphase II</b>, ผนัง follicle แตก, เกิด luteinization','Two-cell theory: <b>theca (LH) สร้าง androgen</b> → <b>granulosa (FSH) เปลี่ยนเป็น E2</b> ด้วย aromatase','<b>hCG หรือ GnRH agonist</b> ใช้แทน LH surge เพื่อกระตุ้นให้ไข่ตกในการรักษามีบุตรยาก','Progestin ในยาคุม<b>ยับยั้ง LH surge</b> จึงไม่ตกไข่; estrogen ในยาคุมกด FSH เป็นหลัก'],
opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ช้อยต้นฉบับของ Ro405–406 มี estrogen เป็นคำตอบอยู่แล้ว ข้อความในเว็บเพิ่มคำว่า "sustained high" ซึ่ง<b>แม่นกว่าเดิม</b>เพราะ estrogen ระดับต่ำให้ผลตรงข้าม',
mnemonic='<b>"E2 200 ค้าง 50 ชม. → LH พุ่ง → 36 ชม. ไข่ตก"</b>',guide=RE,
variants=['หญิงรักษามีบุตรยาก follicle โต 18 mm ต้องการให้ไข่ตก ให้ยาอะไร → <b>hCG trigger</b>','หญิงเริ่มมี LH surge เช้าวันนี้ ไข่น่าจะตกอีกนานเท่าไร → <b>ราว 34–36 ชั่วโมงต่อมา</b>','ฮอร์โมนใดกระตุ้น aromatase ใน granulosa cell → <b>FSH</b>','หญิงต้องการคุมกำเนิดฉุกเฉินก่อน LH surge ยาตัวใดเลื่อนการตกไข่ → <b>levonorgestrel หรือ ulipristal acetate</b>'])
S('SI124|Ro411–412|10',L6,tail='บันทึกท้ายไฟล์เฉลยของ Ro411–412 จดช้อยจริงว่า <b>GnRH, estrogen, FSH, progesterone</b> โดยไม่มี LH',
opinion='เห็นด้วยกับคำตอบ E <b>ความมั่นใจสูง</b> — ช้อยจริงของ Ro411–412 มี GnRH ซึ่งชวนลังเล เพราะ GnRH เป็นตัวสั่ง pituitary แต่สิ่งที่<b>เปลี่ยนจังหวะปกติให้กลายเป็น surge</b> คือ estradiol จาก dominant follicle')
save('N15_1')
