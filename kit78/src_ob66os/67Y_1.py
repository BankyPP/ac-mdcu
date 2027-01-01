from mlib import *
m=M('67Y_1','osce','MDCU67','RoY','OALL')
K=lambda n,p,*a:crop('OALL',p,f'kos66_67Y_1_{n}',*a,dpi=170)
K('1',15,.495,.83,.12,.878);K('2',16,.302,.61,.12,.878);K('3a',16,.64,.917,.12,.878);K('3b',17,.083,.165,.12,.878);K('4',17,.255,.405,.12,.878)
K('5a',17,.44,.917,.12,.878);K('5b',18,.112,.137,.12,.878);K('6',18,.168,.222,.12,.878)
crop('OALL',15,'qos66_67Y_1_1',.3465,.481,.1905,.454,dpi=220)
crop('OALL',15,'qos66_67Y_1_1b',.3475,.4935,.5485,.7945,dpi=220)
crop('OALL',16,'qos66_67Y_1_2',.1235,.2905,.3425,.686,dpi=220)

m.Q('1',15,'Two ultrasound images from a preconception visit',
'A 30-year-old woman, G0P0, comes to the hospital to prepare for having a child. She has been married for 3 months and has regular sexual intercourse without contraception. She feels well and has no other symptoms. A pelvic examination and a transvaginal ultrasound have been done. Two labeled images are shown: the uterus (first image) and the right adnexa (second image). The lesion in the second image measures 8 cm.',
'A 30-year-old G0P0, married 3 months, is well and wants a child. TVS images of the uterus and right adnexa (8 cm) are shown.',
'1. ผู้ป่วยหญิง30 ปี แต่งงานมา 3 เดือน มีเพศสัมพันธ์สม่ำเสมอ ไม่คุมกำเนิด มาที่รพ. เตรียมตัวสำหรับการมีบุตร ไม่เคยมีลูกมาก่อน อาการอื่นๆปกติดี ตรวจภายในและทำ trans-vaginal ultrasound [รูป 2 รูป] 1.1) บรรยายลักษณะที่พบใน ultrasound [ในรูปจะlabelมาให้] 1.2) จงให้การวินิจฉัย 1.3) วางแผนการรักษาในรายนี้',
'<b>คีย์/บันทึกในไฟล์:</b> 1.1) - Normal Uterus - Rt.Ovarian cyst, size 8 cm, Uniloculated cyst, Ground glass appearance, No solid part, No papillary projection · 1.2) - Right endometriotic cyst Noted* 1.อย่าลืมระบุข้าง 2.ถ้าตอบว่าเป็น Right Ovarian cyst จะได้แค่ครึ่งเดียว · 1.3) - Counseling - Enucleation หรือ Cystectomy ก็ได้ (เพราะคนไข้อยากมีบุตรอยู่) - ดูว่ามี Tubal pregnancy หรือไม่ - ให้คนไข้ตั้งครรภ์ภายใน 6 เดือนหลังการรักษา<br><b>ลายมือ/สไลด์ที่แปะ:</b> รูป ultrasound 2 รูป ไม่มีลายมือ<br><b>ที่ปรับในเว็บ:</b> เขียน G0P0 จาก “ไม่เคยมีลูกมาก่อน” · ใส่ label ข้างและขนาดไว้ในโจทย์เพราะรูปในห้องสอบมี label · ตัดลายน้ำใต้รูปแรกออก · “Tubal pregnancy” ในคีย์น่าจะจดเพี้ยนจาก tubal patency เว็บจึงเฉลยทั้งสองความหมาย · ไฟล์ไม่บอกคะแนนย่อย เว็บแบ่ง 4 / 2 / 4',
[[sub('Describe what you see in the two ultrasound images.',4,
'<b>ภาพมดลูก</b><br>1. <b>Normal uterus</b>: ขนาดรูปร่างปกติ เนื้อ myometrium สม่ำเสมอ ไม่มีก้อน เส้น endometrium บางเรียบ<br>'
'<b>ภาพปีกมดลูกขวา</b><br>2. <b>Right ovarian cyst</b> ก้อนถุงน้ำกลม ขอบเรียบชัด<br>3. เส้นผ่านศูนย์กลาง <b>8 cm</b><br>4. <b>Unilocular</b>: มีช่องเดียว ไม่เห็น septum<br>5. <b>Ground-glass appearance</b>: จุดเทาละเอียดสม่ำเสมอเต็มถุง (homogeneous low-level echoes)<br>6. <b>No solid part</b><br>7. <b>No papillary projection</b> ที่ผนังด้านใน<br>ควรพูดเพิ่ม: ไม่เห็นน้ำในช่องท้อง และต้องเปิด color Doppler ดูเลือดเลี้ยงในถุง',
'คีย์นับคะแนนเป็นคำ จึงเขียนสั้น ๆ <b>บรรทัดละหนึ่งลักษณะ</b> ดีกว่าเขียนเป็นย่อหน้า · มดลูกปกติเป็นหนึ่งในคำที่คีย์นับ เพราะเธอกำลังจะมีบุตร โพรงมดลูกที่ไม่มีก้อนหรือติ่งเนื้อจึงเป็นข้อมูลที่ต้องรายงาน · ถุงน้ำใสธรรมดาจะดำสนิท แต่ถุงนี้เป็น<b>สีเทาเท่ากันทั้งใบ</b> แปลว่าของเหลวข้างในข้น · สองคำปฏิเสธท้ายสุดคือการบอกว่า <b>ไม่พบลักษณะที่ชวนคิดถึงมะเร็ง</b> · ช่องดำเล็กด้านบนขวาอยู่นอกผนังถุง จึงไม่นับเป็นถุงหลายช่อง',
'ได้เต็ม = มดลูกปกติ + right ovarian cyst 8 cm + unilocular + ground-glass + ไม่มี solid และ papillary · ได้บางส่วน = ขาดขนาด ข้าง หรือคำปฏิเสธ · ไม่ได้ = บรรยายเป็นก้อนตัน หรือเขียนแต่ชื่อโรค',
[P('Normal uterus','มดลูก.{0,12}ปกติ','normal uterus|uterus.{0,15}normal'),CR(P('Right ovarian cyst','รังไข่.{0,6}ขวา|ถุงน้ำ.{0,12}ขวา','(right|\\brt\\.?) ?ovarian')),P('ขนาด 8 cm','8 ?ซม','8 ?cm'),P('Unilocular','ช่องเดียว|ถุงเดี่ยว','unilocul'),CR(P('Ground-glass appearance','กระจกฝ้า','ground.?glass|low.?level echo')),P('No solid part','ไม่มี(ส่วน|ก้อน)ตัน','no solid'),P('No papillary projection','ไม่มี(ติ่ง|papillary)','no papill')],
gray='1.1) บรรยายลักษณะที่พบใน ultrasound [ในรูปจะlabelมาให้]',key='Normal Uterus · Rt.Ovarian cyst, size 8 cm, Uniloculated cyst, Ground glass appearance, No solid part, No papillary projection',kimg=['kos66_67Y_1_1']),
sub('What is your diagnosis of the lesion in the right adnexa?',2,
'<b>Right endometriotic cyst</b> (= right ovarian endometrioma) ขนาด 8 cm<br>• เขียนแค่ right ovarian cyst ได้<b>ครึ่งเดียว</b>ตามที่ผู้จดเตือน<br>• โรคอื่นที่ต้องแยก: hemorrhagic cyst, mature cystic teratoma<br>• <b>ไม่เขียน infertility</b> เพราะพยายามมีบุตรเพียง 3 เดือน',
'<b>Right ovarian cyst เป็นแค่ตำแหน่งของก้อน</b> ยังไม่บอกว่าเป็นโรคอะไร จึงได้ไม่เต็ม · ลักษณะเนื้อฝ้าเท่ากันในถุงเดี่ยวของหญิงก่อนหมดระดู ใช้วินิจฉัยจากภาพได้โดยไม่ต้องส่องกล้องยืนยันก่อน (ACOG CPG 11, 2026) · หญิงที่เป็นโรคนี้ส่วนหนึ่ง<b>ไม่มีอาการเลย</b> การที่เธอสบายดีจึงไม่ค้าน · hemorrhagic cyst ให้ลายใยและยุบใน 6–8 สัปดาห์ ส่วน teratoma มีจุดสว่างจากไขมันหรือเส้นผม',
'ได้เต็ม = Right endometriotic cyst หรือ right endometrioma · ได้บางส่วน = right ovarian cyst (ครึ่งเดียว) หรือไม่ระบุข้าง · ไม่ได้ = ตอบ functional cyst, dermoid หรือมะเร็งรังไข่',
[CR(P('Endometriotic cyst / endometrioma','ช็อกโกแลต','endometriotic|endometrioma|chocolate')),CR(P('ระบุข้างขวา','ข้างขวา','\\bright\\b|\\brt\\b'))],
gray='1.2) จงให้การวินิจฉัย',key='Right endometriotic cyst · Noted* 1.อย่าลืมระบุข้าง 2.ถ้าตอบว่าเป็น Right Ovarian cyst จะได้แค่ครึ่งเดียว'),
sub('Outline your treatment plan for this woman.',4,
'1. <b>Counseling พร้อมสามี</b>: เป็นถุงเลือดเก่าที่รังไข่ ส่วนใหญ่ไม่ใช่มะเร็ง ทำให้มีบุตรยากขึ้นและกลับเป็นซ้ำได้ ผ่าตัดช่วยเอาก้อนออกแต่<b>อาจลดจำนวนไข่ที่เหลือ</b><br>'
'2. <b>ตรวจก่อนผ่าตัด</b>: <b>urine pregnancy test</b> (เธอไม่ได้คุมกำเนิด) · AMH หรือ antral follicle count · semen analysis ของสามี · CBC, G/M<br>'
'3. <b>Ovarian cystectomy หรือ enucleation</b>: <b>ผ่าแบบเก็บรังไข่ เลือก laparoscopic ก่อน</b> ลอกผนังถุงออกทั้งใบ เลาะพังผืด จี้เท่าที่จำเป็น ส่งพยาธิวิทยา<br>'
'4. <b>ดูท่อนำไข่ไปพร้อมกัน</b>: <b>chromopertubation</b> ดูว่าท่อเปิดหรือไม่ (tubal patency) และดูด้วยตาว่าไม่มีก้อนท้องนอกมดลูก<br>'
'5. <b>ให้ตั้งครรภ์ภายใน 6 เดือนหลังรักษา</b>: เริ่มได้เมื่อแผลหายดี มีเพศสัมพันธ์ทุก 1–2 วันช่วงไข่ตก <b>ไม่ให้ COC, progestin หรือ GnRH analog</b> ระหว่างนี้<br>'
'6. เตรียมตั้งครรภ์: <b>folic acid 0.4 mg วันละครั้ง</b> ตรวจ thalassemia ทั้งคู่ HIV, syphilis, HBsAg<br>'
'7. นัดดูผลชิ้นเนื้อและแผล · ยังไม่ท้องใน 6–12 เดือน → ส่งต่อคลินิกมีบุตรยาก',
'ถุงใหญ่ 8 cm ในคนที่กำลังจะท้องมีโอกาสแตกหรือบิดขั้ว และทำให้เก็บไข่ยากถ้าต้องทำ IVF ภายหลัง จึงมีเหตุให้ผ่าแม้ไม่ปวด · <b>เจาะดูดอย่างเดียวกลับเป็นซ้ำสูง</b> เพราะเยื่อบุยังติดที่ผนัง · คีย์เขียน “ดูว่ามี Tubal pregnancy หรือไม่” ชุดอื่นของเรื่องเดียวกันเขียน chromopertubation จึงน่าจะหมายถึง<b>ท่อเปิดหรือไม่</b> แต่ UPT ก็ต้องทำอยู่แล้วก่อนดมยาในคนที่ไม่คุมกำเนิด · ช่วง 6 เดือนแรกเป็นช่วงที่พังผืดยังกลับมาน้อย · แนวทางไม่ตรงกันทั้งหมด: ESHRE 2022 ให้พิจารณาผ่าเป็นราย ๆ',
'ได้เต็ม = counseling + cystectomy/enucleation แบบเก็บรังไข่ + ดูท่อนำไข่ + ให้มีบุตรใน 6 เดือน · ได้บางส่วน = บอกผ่าตัดถูกแต่ขาดคำแนะนำเรื่องมีบุตร · ไม่ได้ = ตัดรังไข่ทิ้ง เจาะดูดอย่างเดียว หรือให้ยาคุม',
[P('Counseling','อธิบาย|ให้คำปรึกษา','counsel'),CR(P('Cystectomy / enucleation แบบเก็บรังไข่','ลอกผนังถุง|เลาะถุง','cystectomy|enucleat')),P('ตรวจท่อนำไข่ / ตัดการตั้งครรภ์','ท่อนำไข่|ฉีดสี','chromopertubation|tubal|pregnancy test|\\bupt'),CR(P('ตั้งครรภ์ภายใน 6 เดือนหลังรักษา','ภายใน 6 เดือน|รีบมีบุตร','6 ?m')),P('ประเมินไข่สำรองและสามี','ไข่สำรอง|สามี','\\bAMH|antral|semen'),P('ไม่ให้ยากดไข่ตก','ไม่ให้.{0,12}(COC|ยาคุม|ฮอร์โมน)','(no|avoid).{0,12}(coc|hormon)')],
gray='1.3) วางแผนการรักษาในรายนี้',key='Counseling · Enucleation หรือ Cystectomy ก็ได้ (เพราะคนไข้อยากมีบุตรอยู่) · ดูว่ามี Tubal pregnancy หรือไม่ · ให้คนไข้ตั้งครรภ์ภายใน 6 เดือนหลังการรักษา')]],
'หญิงแข็งแรงวัย 30 ปี มาเตรียมมีบุตรหลังแต่งงาน 3 เดือน แล้วพบก้อน 8 cm ที่ปีกมดลูกขวา ถามสามขั้น คือ<b>บรรยายภาพ บอกโรคพร้อมข้าง และวางแผนรักษา</b> โดยแผนต้องไม่ขัดกับ<b>ความตั้งใจจะมีบุตร</b>',
'เซลล์เยื่อบุโพรงมดลูกที่หลุดไปเกาะผิวรังไข่ยังทำงานตามรอบเดือน ทุกครั้งที่ระดูมา เลือดหยดลงในแอ่งที่ปิดอยู่แล้วค้างไว้ น้ำถูกดูดกลับไปเรื่อย ๆ เหลือเม็ดเลือดแตกกับ hemosiderin เป็นของเหลวข้นสีช็อกโกแลต คลื่นเสียงที่วิ่งผ่านจึงเจออนุภาคเล็กเท่า ๆ กันทุกที่ ได้ภาพ<b>ฝ้าเทาเสมอกันทั้งใบ</b> ถุงโตจากการสะสม ไม่ใช่จากเซลล์งอก ผนังด้านในจึงเรียบ ก้อนถึง 8 cm ได้โดยไม่ปวด เพราะความปวดขึ้นกับตำแหน่งที่รอยโรคฝังลึกหรือรั้งเส้นประสาท ไม่ใช่ขนาดถุง ส่วนเหตุที่การรักษาต้องลงท้ายด้วยการรีบมีบุตร คือรอยโรคขนาดเล็กที่มองไม่เห็นยังเหลืออยู่ในอุ้งเชิงกราน และมีรอบเดือนเมื่อไรก็ถูกกระตุ้นอีก <b>การตั้งครรภ์จึงเป็นทั้งเป้าหมายและช่วงพักของโรค</b> การลอกผนังออกทำให้ได้ชิ้นเนื้อมายืนยันด้วย แต่แนวลอกอยู่ชิดชั้นที่มีไข่อ่อน หมอจึงต้องรู้ไข่สำรองก่อนลงมือ · ไฟล์เขียน <b>"Right endometriotic cyst"</b> และ <b>"Enucleation หรือ Cystectomy ก็ได้ (เพราะคนไข้อยากมีบุตรอยู่)"</b>',
['ตอบแค่ <b>right ovarian cyst</b> — จะถูกถ้าเป็นก้อนที่ภาพ<b>ยังบอกชนิดไม่ได้</b> เช่น ถุงน้ำใสผนังบาง 4 cm ที่ต้องนัดดูซ้ำ แต่ภาพฝ้าทั้งใบบอกชนิดได้แล้ว',
'ตอบ <b>corpus luteum cyst ที่มีเลือดออก</b> — จะถูกถ้าเป็นหญิงที่ปวดข้างเดียวทันทีในครึ่งหลังของรอบ ภาพเป็น<b>เส้นใยสานกันหรือลิ่มเลือดหดตัว</b> และหายไปเมื่อตรวจซ้ำ',
'วางแผน<b>นัดตรวจซ้ำอย่างเดียว</b> — จะถูกถ้าเป็นถุงฝ้าขนาด<b>เล็กราว 2–3 cm</b> ในคนไม่มีอาการ ซึ่งลองมีบุตรไปก่อนได้',
'ให้ <b>dienogest ต่อเนื่อง</b> — จะถูกถ้าเป็นหญิงที่<b>ปวดระดูมากและยังไม่พร้อมมีบุตร</b> ยานี้ลดปวดและลดการเป็นซ้ำ แต่ระหว่างใช้จะไม่ท้อง',
'เลือก <b>ตัดรังไข่ข้างขวา</b>เพราะก้อนใหญ่ — จะถูกถ้าเป็นหญิงวัยหมดระดู หรือภาพมี<b>ส่วนตันที่มีเลือดเลี้ยง</b> ในคนที่ยังไม่มีบุตรต้องเหลือเนื้อรังไข่ไว้ให้มากที่สุด'],
'ผู้จดเตือนสองเรื่องซ้อนกัน คือ<b>ลืมข้าง</b> กับ<b>ตอบกว้างเกินไป</b> ให้เขียนสามคำติดกันเสมอ: Right + endometriotic + cyst · คำว่าแต่งงาน 3 เดือนหลอกให้เริ่มตรวจภาวะมีบุตรยากเต็มชุด ทั้งที่ยังไม่ครบเวลา · ข้อวางแผน อย่าหยุดที่ชื่อผ่าตัด',
['แกน: <b>ฝ้าเทาทั้งใบ + ช่องเดียว + ผนังเรียบ</b> = endometrioma → ก้อนใหญ่ + อยากมีบุตร → cystectomy',
'ต้องส่งต่อมะเร็งนรีเวชเมื่อมี <b>ส่วนตันที่มีเลือดเลี้ยง</b> ascites หรือก้อนในวัยหมดระดู',
'นับเป็นมีบุตรยากที่ <b>12 เดือน</b> (อายุ ≥ 35 ปีใช้ 6 เดือน) ตาม RTCOG 2565',
'อาการคู่โรค: <b>dysmenorrhea, deep dyspareunia, dyschezia</b> · PV พบมดลูกคว่ำหลังยึดติด หรือตุ่มที่ uterosacral ligament',
'CA-125 <b>ไม่ใช้วินิจฉัย</b> เพราะขึ้นได้ทั้งใน endometriosis อุ้งเชิงกรานอักเสบ และช่วงมีระดู',
'ก่อนผ่าซ้ำหรือผ่าสองข้าง: คุยเรื่อง<b>เก็บไข่แช่แข็ง</b>ก่อน เพราะเสี่ยงรังไข่เสื่อมก่อนวัย',
'ระหว่างรอผ่า: ปวดท้องเฉียบพลัน อาเจียน หรือหน้ามืด <b>มาโรงพยาบาลทันที</b> (ถุงแตกหรือบิดขั้ว)'],
'<b>เห็นด้วยกับคีย์ 1.1 และ 1.2 ความมั่นใจสูง</b> รูปตรงกับคำในคีย์ · 1.3 มั่นใจปานกลาง เพราะก้อนไม่มีอาการ บางแนวทางให้ลองมีบุตรก่อนได้ · คำว่า Tubal pregnancy ในคีย์น่าจะจดผิด ตอนสอบเขียน <b>“UPT และ chromopertubation”</b> จะครอบทั้งสองความหมาย',
'<b>"ขวา–แปด–ช่องเดียว–ฝ้า–ไม่ตัน–ไม่ติ่ง"</b> · แผนสี่คำ <b>"คุย–ลอก–ดูท่อ–หกเดือน"</b>',
'ACOG Clinical Practice Guideline No. 11: Diagnosis of Endometriosis (2026); ACOG Practice Bulletin No. 174: Adnexal Masses (2016); ESHRE Guideline: Endometriosis (2022); แนวทาง RTCOG GY 65-023 (2565)',
['UPT บวก โพรงมดลูกว่าง มีก้อนข้างรังไข่และน้ำในช่องท้อง → <b>สงสัย ectopic pregnancy</b> รักษาเรื่องนี้ก่อนเรื่องถุง',
'ฉีดสีแล้วไหลออกดีทั้งสองข้าง อสุจิปกติ → <b>ให้ลองมีบุตรเอง 6 เดือน</b>ก่อนส่งต่อคลินิก',
'ท้อง 8 สัปดาห์แล้วพบถุงฝ้า 5 cm ไม่ปวด → <b>เฝ้าดูด้วย ultrasound</b> ไม่ผ่าตัดระหว่างนี้',
'อายุ 44 ปี มีบุตรครบแล้ว ถุงฝ้า 9 cm ปวดมาก → พิจารณา <b>ตัดรังไข่ข้างนั้น</b> ได้'],
topic='spot',img=['qos66_67Y_1_1','qos66_67Y_1_1b'],
imgNote='ภาพ transvaginal ultrasound 2 ภาพ (ภาพที่ 1 = มดลูก · ภาพที่ 2 = ปีกมดลูกขวา)',
imgFull='ภาพที่ 1: มดลูกตัดตามยาว เนื้อกล้ามเนื้อสม่ำเสมอ เส้น endometrium สว่างบางอยู่กลาง ไม่เห็นก้อน = normal uterus · ภาพที่ 2: ถุงกลมช่องเดียว ผนังเรียบ ข้างในเทาละเอียดเท่ากัน ไม่มีส่วนตันหรือ papillary projection ช่องดำเล็กด้านบนขวาอยู่นอกผนังถุง = right endometrioma')

m.Q('2',16,'Genital lesion at a first antenatal visit',
'A 22-year-old woman, G1P0 at 12 weeks of gestation by crown-rump length, attends her first antenatal visit. For 1 week she has noticed a sore near her vagina that does not hurt. She has no fever, no rash and no burning on urination. She has lived with a new partner for 4 months, and he has not been tested for any infection. She has had no blood tests in this pregnancy, has taken no antibiotic, and has no known drug allergy. A photograph of the examination finding is shown.',
'A 22-year-old G1P0 at 12 weeks, at her first antenatal visit, has had a painless genital sore for 1 week. A photograph is shown.',
'2. ผู้ป่วยหญิงตั้งครรภ์ ให้รูป lesion มาดังนี้ 2.1) บรรยายรอยโรค [ต้องตอบครบ 4 อย่างถึงจะได้เต็ม] 2.2) วินิจฉัย 2.3) จงบอกการตรวจที่สำคัญที่สุดมา 1 อย่าง 2.4) จงบอกการส่งตรวจอื่นๆเพิ่มเติม และ การรักษาในผู้ป่วย',
'<b>คีย์/บันทึกในไฟล์:</b> 2.1) - Shallow ulcer, Raise border, Clean base, well-defined border at perineum · 2.2) - Primary syphilis · 2.3) - Dark field microscopy · 2.4) -ส่งตรวจ VDRL, FTA-ABS, Anti-HIV - Benzathine penicillin G 2.4 million unit IM single dose - รักษา partner - นัดมา U/S เพื่อดูว่าทารกมี congenital syphilis หรือไม่ - Repeat titer @ GA24-32 wks<br><b>ลายมือ/สไลด์ที่แปะ:</b> รูปแผลหนึ่งรูป ไม่มีลายมือ<br><b>ที่ปรับในเว็บ:</b> ไฟล์บอกแค่ว่าเป็นหญิงตั้งครรภ์ เว็บเติมอายุ อายุครรภ์ 12 สัปดาห์ (ให้ตรงกับคีย์ที่นัดเจาะซ้ำช่วง 24–32 สัปดาห์) ระยะเวลา อาการไม่เจ็บ คู่ใหม่ และประวัติแพ้ยา · แยกข้อ 2.4 เป็นการส่งตรวจกับการรักษา · ท้ายข้อ 2.4 ตัดคำต่อท้าย “ผู้ป่วย” ออกหนึ่งคำ (ข้อความเต็มอยู่ในรูปแคปไฟล์) · ไฟล์ไม่บอกคะแนนย่อย เว็บแบ่ง 3 / 2 / 1 / 2 / 2',
[[sub('Describe the lesion shown in the photograph.',3,
'คีย์ต้องครบ <b>4 คำ + ตำแหน่ง</b><br>1. <b>Shallow ulcer</b>: แผลตื้น มีแผลเดียว รูปกลมรี<br>2. <b>Raised border</b>: ขอบแผลยกนูน<br>3. <b>Clean base</b>: ก้นแผลสะอาด แดงชื้น ไม่มีหนองหรือเนื้อตาย<br>4. <b>Well-defined border</b>: ขอบเขตชัด<br>5. ตำแหน่ง <b>perineum</b> ระหว่างปากช่องคลอดกับทวารหนัก ค่อนไปทางขวาของผู้ป่วย<br>'
'เติมได้: ไม่เห็นตุ่มน้ำหรือแผลบริวาร · <b>ต้องคลำต่อ</b>ว่าขอบแข็งไหม (induration) กดเจ็บไหม ต่อมน้ำเหลืองขาหนีบโตไหม และวัดขนาดเป็น cm',
'ไฟล์กำกับว่า<b>ต้องครบสี่อย่างถึงจะได้เต็ม</b> จึงเขียนเป็นข้อ ๆ ให้ผู้ตรวจนับได้ · แต่ละคำใช้แยกโรค: ตื้นและสะอาดแยกจาก chancroid ที่ก้นมีหนอง ขอบยกชัดแยกจากรอยถลอก แผลเดียวแยกจาก herpes · บรรยายแผลเปิดทุกชนิดด้วยโครงเดียวกัน คือ <b>จำนวน ตำแหน่ง ขนาด รูปร่าง ขอบ ก้นแผล ผิวรอบ</b> · ความแข็งต้องใช้มือคลำ รูปถ่ายบอกไม่ได้ จึงไม่ควรเขียนว่าเห็น',
'ได้เต็ม = shallow + raised border + clean base + well-defined ที่ perineum · ได้บางส่วน = ได้ 2–3 คำ หรือไม่บอกตำแหน่ง · ไม่ได้ = เขียนแต่ชื่อโรค หรือบอกว่าเป็นก้อนหรือตุ่มน้ำ',
[CR(P('Shallow ulcer','แผลตื้น','shallow|superficial ulcer')),CR(P('Raised border','ขอบ(แผล)?(ยก|นูน)','rai?sed?.{0,8}(border|edge|margin)')),CR(P('Clean base','(ก้นแผล|ฐาน)สะอาด','clean')),CR(P('Well-defined border','ขอบเขตชัด|ขอบชัด','well.?defined')),P('ตำแหน่ง perineum','ฝีเย็บ','perine')],
gray='2.1) บรรยายรอยโรค [ต้องตอบครบ 4 อย่างถึงจะได้เต็ม]',key='Shallow ulcer, Raise border, Clean base, well-defined border at perineum',kimg=['kos66_67Y_1_2']),
sub('What is the most likely diagnosis?',2,
'<b>Primary syphilis</b> (แผลนี้เรียกว่า <b>chancre</b>) ใน G1P0 อายุครรภ์ 12 สัปดาห์<br>• เชื้อคือ <i>Treponema pallidum</i> ซึ่งผ่านรกไปหาทารกได้<br>• โรคที่ต้องแยก: genital herpes, chancroid, แผลถลอก',
'<b>แผลเดียว ไม่เจ็บ ขอบยก ก้นสะอาด</b> คือภาพของ chancre · เชื้อใช้เวลาฟักตัวเฉลี่ยราว 3 สัปดาห์ (10–90 วัน) เข้าได้กับคู่ใหม่ 4 เดือน · ต้องเขียนคำว่า <b>primary</b> เพราะระยะเป็นตัวกำหนดจำนวนเข็มยา: primary, secondary และ early latent ใช้เข็มเดียว ส่วน late latent ใช้สามเข็ม · ไม่มีไข้หรือผื่นฝ่ามือฝ่าเท้าจึงยังไม่ใช่ secondary · herpes เจ็บแสบและเป็นกลุ่ม ส่วน chancroid เจ็บมากและก้นแผลสกปรก',
'ได้เต็ม = primary syphilis หรือ syphilitic chancre · ได้บางส่วน = syphilis โดยไม่บอกระยะ · ไม่ได้ = genital herpes, chancroid หรือ condyloma',
[CR(P('Syphilis / chancre','ซิฟิลิส','syphilis|chancre\\b')),CR(P('ระบุระยะ primary','ระยะ(ที่)? ?(1|แรก)','primary')),P('บอก DDx อย่างน้อย 1 โรค','เริม','herpes|chancroid')],
gray='2.2) วินิจฉัย',key='Primary syphilis'),
sub('Which single test is the most important for confirming the diagnosis?',1,
'<b>Dark-field microscopy</b> จากน้ำเหลืองที่ก้นแผล<br>• ล้างแผลด้วย normal saline ซับแห้ง บีบเบา ๆ ให้น้ำเหลืองซึม แตะลง slide แล้ว<b>ส่องทันที</b><br>• ผลบวก: เห็น <b>spirochete</b> เป็นเกลียวถี่ หมุนและงอตัวได้<br>• ทำไม่ได้ในที่นั้น: ส่ง <b><i>T. pallidum</i> PCR</b> จากแผลแทน',
'เป็นการ<b>เห็นตัวเชื้อโดยตรง</b> จึงบวกได้ตั้งแต่ก่อนร่างกายสร้าง antibody · แผลเพิ่งเป็น 1 สัปดาห์ VDRL อาจยังลบ การเลือกผลเลือดเป็นคำตอบข้อนี้จึงเสี่ยงพลาด · ห้ามใช้แอลกอฮอล์หรือ povidone-iodine เช็ดก่อนเก็บ เพราะฆ่าเชื้อจนไม่เคลื่อนไหว · เชื้อบางเกินกว่าจะเห็นด้วยกล้องธรรมดาหรือ Gram stain และเพาะเลี้ยงในห้องปฏิบัติการทั่วไปไม่ได้ · ผลลบครั้งเดียว<b>ไม่ตัดโรค</b> ต้องดูเลือดประกอบ',
'ได้เต็ม = dark-field microscopy · ได้บางส่วน = PCR จากแผล หรือ treponemal test ในเลือด · ไม่ได้ = Gram stain, Tzanck smear หรือเพาะเชื้อ',
[CR(P('Dark-field microscopy','กล้องพื้นมืด','dark.?field')),P('เก็บน้ำเหลืองจากก้นแผล ส่องทันที','น้ำเหลือง','serous|exudate|spirochete')],
gray='2.3) จงบอกการตรวจที่สำคัญที่สุดมา 1 อย่าง',key='Dark field microscopy'),
sub('What other investigations would you send?',2,
'1. <b>VDRL (หรือ RPR) พร้อม titer</b> เก็บในวันที่ฉีดยา ไว้เทียบหลังรักษา<br>2. <b>FTA-ABS (หรือ TPHA)</b> ยืนยันว่าเป็นเชื้อนี้จริง · ลบทั้งคู่ให้เจาะซ้ำใน 2–4 สัปดาห์<br>3. <b>Anti-HIV</b> ทั้งเธอและคู่<br>'
'4. STI อื่น: HBsAg, anti-HCV, NAAT หา gonorrhea กับ chlamydia, HSV PCR จากแผลเมื่อภาพไม่ชัด<br>'
'5. <b>เลือดฝากครรภ์ครั้งแรก</b>ที่ยังไม่เคยตรวจ: CBC, MCV/DCIP, ABO/Rh, UA<br>'
'6. <b>Ultrasound ทารก</b>: นัดตรวจละเอียดที่ 18–22 สัปดาห์ ดู<b>ตับโต รกหนา ascites, hydrops</b> ซึ่งบอกว่าทารกติดเชื้อแล้ว',
'VDRL กับ FTA-ABS <b>ทำหน้าที่คนละอย่าง</b>: ตัวแรกวัด antibody ต่อไขมันที่หลุดจากเซลล์ ขึ้นลงตามความรุนแรงแต่บวกลวงได้ ตัวหลังจำเพาะต่อเชื้อแต่บวกค้างแม้รักษาหาย จึงต้องส่งคู่กัน · <b>แผลเปิดเพิ่มโอกาสรับและแพร่ HIV</b> และรับมาทางเดียวกัน · ตับเป็นอวัยวะแรกที่แสดงความผิดปกติใน ultrasound แต่มักเห็นหลัง 20 สัปดาห์ ตรวจวันนี้ปกติจึงยังสรุปไม่ได้ · thalassemia กับหมู่เลือดไม่เกี่ยวกับแผล แต่เธอยังไม่เคยตรวจเลย',
'ได้เต็ม = VDRL + FTA-ABS + anti-HIV และนัด ultrasound ทารก · ได้บางส่วน = ส่งแต่ VDRL · ไม่ได้ = ไม่ส่งเลือดเลย',
[CR(P('VDRL/RPR พร้อม titer','วีดีอาร์แอล','vdrl|\\brpr\\b')),P('FTA-ABS / TPHA','ยืนยัน','fta|tpha|treponemal')
,CR(P('Anti-HIV','เอชไอวี','hiv')),P('Ultrasound หา congenital syphilis','อัลตราซาวด์','ultrasound|hydrops'),P('STI อื่น / เลือดฝากครรภ์','หนองใน|ฝากครรภ์','hbsag|gonorrh|chlamydia|\\bcbc\\b')],
gray='2.4) จงบอกการส่งตรวจอื่นๆเพิ่มเติม',key='VDRL, FTA-ABS, Anti-HIV · นัดมา U/S เพื่อดูว่าทารกมี congenital syphilis หรือไม่'),
sub('How would you treat and follow up this patient?',2,
'1. <b>Benzathine penicillin G 2.4 million units IM single dose</b> แบ่งสะโพกข้างละ 1.2 ล้านยูนิต ฉีดวันนี้ ทวนเรื่องแพ้ยาก่อน · ในครรภ์พิจารณาเข็มที่สองห่าง 1 สัปดาห์ได้<br>'
'2. ถ้าแพ้ penicillin: <b>desensitization แล้วให้ penicillin</b> ไม่ใช้ doxycycline<br>'
'3. เตือน <b>Jarisch–Herxheimer reaction</b> ใน 24 ชม.: ไข้ หนาวสั่น ปวดเมื่อย ให้กิน paracetamol และกลับมาถ้าปวดท้องหรือมีเลือดออก<br>'
'4. <b>รักษา partner</b>: ตรวจและฉีดยาไปพร้อมกันแม้ผลเลือดยังลบ เพราะมีเพศสัมพันธ์กันใน 90 วันก่อนพบแผล · งดเพศสัมพันธ์จนรักษาครบและแผลหายทั้งคู่<br>'
'5. <b>Repeat titer ที่ 24–32 สัปดาห์</b> (ตามคีย์ ควรใกล้ 28–32) และตอนคลอด เป้าหมายลดลง ≥ 4 เท่า พร้อมตรวจ HIV ซ้ำ<br>'
'6. <b>นัด ultrasound</b> ดูทารก และแจ้งกุมารแพทย์ให้ตรวจทารกแรกเกิด<br>'
'“โรคนี้รักษาหายค่ะ ยาที่ฉีดไปถึงน้องในท้องด้วย ต้องพาแฟนมารักษาพร้อมกันนะคะ ไม่อย่างนั้นจะติดกลับมาอีก”',
'<b>Penicillin รักษาได้ทั้งแม่และทารก</b> ยาอื่นยังพิสูจน์ไม่ได้ว่ารักษาทารกในครรภ์ได้ (CDC 2021) · ฉีดที่ 12 สัปดาห์ถือว่าเร็ว โอกาสป้องกัน congenital syphilis จึงสูง · Jarisch–Herxheimer คือไข้จากเชื้อแตกตัวพร้อมกัน ไม่ใช่แพ้ยา · titer ลดช้า CDC จึงให้ตรวจซ้ำ<b>ไม่เร็วกว่า 8 สัปดาห์หลังรักษา</b> ช่วง 24–32 สัปดาห์ในคีย์เข้าเกณฑ์นี้ · titer เพิ่ม ≥ 4 เท่า แปลว่ารักษาล้มเหลวหรือติดซ้ำ',
'ได้เต็ม = benzathine penicillin G 2.4 ล้านยูนิต IM ครั้งเดียว + รักษาคู่ + ตรวจ titer ซ้ำ · ได้บางส่วน = บอก penicillin โดยไม่มีขนาดหรือทางให้ · ไม่ได้ = doxycycline, acyclovir หรือรอดูให้แผลหายเอง',
[CR(P('Benzathine penicillin G IM ครั้งเดียว','เพนิซิลลิน','benzathine|penicillin')),CR(P('ขนาด 2.4 ล้านยูนิต','2\\.4 ?ล้าน','2\\.4 ?(million|mu)')),CR(P('รักษาคู่นอน','คู่นอน|แฟน|สามี','partner')),P('Repeat titer','เจาะเลือดซ้ำ','repeat titer|titer'),P('นัด ultrasound ดูทารก','ดูทารก','ultrasound'),P('แพ้ยา → desensitization','ลดภูมิไว','desensit')],
gray='และ การรักษาในผู้ป่วย',key='Benzathine penicillin G 2.4 million unit IM single dose · รักษา partner · นัดมา U/S · Repeat titer @ GA24-32 wks')]],
'หญิงท้องแรก 12 สัปดาห์ มาฝากครรภ์พร้อมแผลที่ไม่เจ็บ มีรูปให้หนึ่งรูป ถามตั้งแต่บรรยาย วินิจฉัย ยืนยัน จนถึงรักษา ผู้จดย้ำว่าบรรยาย<b>ต้องครบสี่อย่าง</b> และข้อสุดท้ายต้องคิดถึง<b>แม่ คู่นอน และทารก</b>พร้อมกัน',
'<i>T. pallidum</i> ไชผ่านเยื่อบุที่ถลอกแล้วเพิ่มจำนวนช้ามากตรงจุดนั้น ร่างกายส่งเซลล์พลาสมากับลิมโฟไซต์มาล้อมหลอดเลือดเล็กจนเลือดผ่านได้น้อย ผิวด้านบนจึงหลุดเป็นแอ่งตื้น ขอบนูนขึ้นเพราะเซลล์อักเสบอัดอยู่ใต้ผิว ส่วนก้นแผลสะอาดเพราะเชื้อนี้ไม่ดึงเม็ดเลือดขาวชนิดสร้างหนอง <b>แผลจึงดูน่ากลัวน้อยกว่าที่เป็นจริง</b> ขณะที่แผลยังอยู่ เชื้อเข้ากระแสเลือดไปแล้ว และรกในไตรมาสแรกก็ยอมให้ผ่านได้ เหตุที่ทารกมักยังไม่มีอาการคือภูมิคุ้มกันของเขายังไม่พร้อมจะสร้างการอักเสบ พอเลยกลางครรภ์จึงเห็นตับโต ตัวบวม หรือเสียชีวิตในครรภ์ <b>การฉีดยาตั้งแต่ 12 สัปดาห์จึงได้ผลดีที่สุด</b> และไม่ต้องรอผลเลือดก่อนเริ่ม ลำดับคำถามในข้อนี้ก็เดินตามเหตุผลเดียวกัน คือเห็นแผล หาเชื้อจากแผล เก็บเลือดไว้เป็นค่าตั้งต้น ฉีดยา แล้วตามดูว่าทั้งสามคนปลอดภัย · ไฟล์เขียน <b>"Primary syphilis"</b>, <b>"Dark field microscopy"</b> และ <b>"Benzathine penicillin G 2.4 million unit IM single dose"</b>',
['ตอบ <b>genital herpes</b> เพราะเป็นแผลตื้นเหมือนกัน — จะถูกถ้าเป็นแผล<b>เล็กหลายแผลที่แสบมาก</b> เคยเป็นตุ่มน้ำมาก่อน และก้นแผลเป็นรอยถลอก ไม่มีขอบยก',
'ตอบ <b>chancroid</b> — จะถูกถ้าเป็นแผลที่<b>เจ็บ ขอบรุ่ยไม่เรียบ ก้นมีหนองปนเลือด</b> และขาหนีบบวมแดงเป็นฝี รักษาด้วย azithromycin หรือ ceftriaxone',
'ตอบ <b>VDRL เป็นการตรวจที่สำคัญที่สุด</b> — จะถูกถ้าเป็นหญิงที่<b>ไม่มีแผลให้เก็บน้ำเหลือง</b> เช่น latent syphilis ซึ่งต้องอาศัยผลเลือดทั้งหมด',
'สั่ง benzathine penicillin G <b>สัปดาห์ละเข็ม สามสัปดาห์</b> — จะถูกถ้าเป็น <b>late latent syphilis</b> หรือเลือดบวกโดยไม่รู้ว่าติดมานานเท่าไร',
'ให้ <b>doxycycline 14 วัน</b> — จะถูกถ้าเป็นคนที่<b>ไม่ได้ตั้งครรภ์และแพ้ penicillin</b> ในหญิงท้องยานี้มีผลต่อฟันและกระดูกทารก'],
'คำว่า<b>แผลตื้นก้นสะอาด</b>ทำให้หลายคนตอบ herpes แต่ตัวแยกคือเจ็บหรือไม่เจ็บกับจำนวนแผล · ข้อ 2.4 มีสองคำถามในบรรทัดเดียว ต้องเขียนทั้งฝั่งตรวจและฝั่งรักษา · นัด ultrasound เร็วเกินไปจะยังไม่เห็นอะไร อย่าใช้ผลปกติที่ 12 สัปดาห์บอกแม่ว่าน้องไม่ติด',
['แกน: <b>แผลเดียวไม่เจ็บ → dark-field → penicillin → คู่ + titer + ultrasound</b>',
'ระยะของโรค: primary แผล · secondary ผื่นฝ่ามือฝ่าเท้า <b>condyloma lata</b> · latent ไม่มีอาการ · tertiary หัวใจและสมอง',
'VDRL บวกลวง: <b>SLE, antiphospholipid syndrome</b>, ติดเชื้อไวรัส, ตัวการตั้งครรภ์เอง มัก titer ต่ำ',
'<b>ตรวจเลือดซ้ำ 28–32 สัปดาห์ทุกคน</b> แม้ครั้งแรกลบ (RTCOG 2566)',
'เห็น hydrops หรือตับโตใน ultrasound: รักษาใน<b>โรงพยาบาลที่ดูแลทารกได้</b> เพราะหลังฉีดอาจคลอดก่อนกำหนด',
'ทารกแรกเกิดต้องเทียบ <b>RPR ลูกกับแม่</b> และตรวจร่างกาย แม่ต้องได้ penicillin ก่อนคลอด ≥ 30 วันจึงนับว่าเพียงพอ',
'รายงานโรคและตรวจ<b>คู่นอนทุกคนในช่วง 3 เดือน</b>ก่อนมีแผล'],
'<b>เห็นด้วยกับคีย์ทุกข้อ ความมั่นใจสูง</b> รูปตรงกับคำบรรยายทั้งสี่คำ · จุดที่ปรับ: คีย์ให้ตรวจ titer ซ้ำที่ 24–32 สัปดาห์ ส่วน CDC 2021 ให้ห่างจากการรักษาอย่างน้อย 8 สัปดาห์และซ้ำตอนคลอด ไม่ขัดกัน · ตอนสอบเขียน <b>ชื่อยา ขนาด ทางให้ จำนวนครั้ง</b>ให้ครบ',
'<b>"ตื้น–นูน–สะอาด–ชัด"</b> คือแผล · <b>"ส่อง–เลือด–ฉีด–แฟน–ลูก"</b> คือลำดับที่ต้องตอบ',
'CDC STI Treatment Guidelines (2021) บท Syphilis และ Syphilis During Pregnancy; RTCOG OB 66-029 การดูแลฝากครรภ์ (2566); Williams Obstetrics 26th ed. (2022) บท Sexually Transmitted Infections',
['ฉีดยาแล้ว 4 ชม. ไข้ 38.8 °C หนาวสั่น ไม่มีผื่นลมพิษ → <b>Jarisch–Herxheimer</b> ให้ paracetamol และเฝ้าดู',
'ฝากครรภ์ VDRL 1:2 แต่ TPHA ลบ ไม่มีแผล → <b>น่าจะบวกลวง</b> ตรวจซ้ำและหาโรค autoimmune',
'ฉีดยาเข็มแรกก่อนคลอด 10 วัน → ทารกนับว่า<b>แม่รักษาไม่เพียงพอ</b> ต้องตรวจและรักษาทารก',
'แผลหายเองก่อนมาตรวจ มีผื่นฝ่ามือ RPR 1:64 → <b>secondary syphilis</b> ฉีดยาขนาดเดียวกัน 1 เข็ม'],
topic='spot',img='qos66_67Y_1_2',imgNote='ภาพถ่ายบริเวณ perineum ในท่า lithotomy (ซ้ายของรูป = ขวาของผู้ป่วย)',
imgFull='แผลเดียวที่ perineum ใต้ปากช่องคลอดค่อนไปทางขวาของผู้ป่วย รูปกลมรี ตื้น ขอบเขตชัด ขอบยกนูน ก้นแผลแดงสะอาดเป็นมัน ไม่มีหนองหรือตุ่มน้ำ = syphilitic chancre · มุมล่างขวาคือทวารหนักกับติ่งผิวหนัง')

LR=('A 24-year-old woman, G1P0 at 39 weeks of gestation with normal antenatal care, was admitted in spontaneous labor. Regular painful contractions began at 02:00 on day 1. Her height is 150 cm and the estimated fetal weight is 3,500 g. The fetus is single and cephalic. She has had no epidural, no sedation and no oxytocin. Her labor record is shown; it is now 16:00 on day 2.<br>'
'<table><tr><th>Day, time</th><th>Cervix (cm)</th><th>Station</th><th>Contractions</th><th>FHR</th><th>Note</th></tr>'
'<tr><td>1, 08:00</td><td>2</td><td>−2</td><td>every 5 min, 35 s</td><td>140</td><td>membranes intact</td></tr>'
'<tr><td>1, 16:00</td><td>3</td><td>−2</td><td>every 5 min, 35 s</td><td>144</td><td>membranes intact</td></tr>'
'<tr><td>2, 00:00</td><td>4</td><td>−1</td><td>every 5 min, 35 s</td><td>142</td><td>LOP</td></tr>'
'<tr><td>2, 04:00</td><td>6</td><td>−1</td><td>every 5 min, 30 s</td><td>146</td><td>membranes ruptured, clear; LOP</td></tr>'
'<tr><td>2, 08:00</td><td>8</td><td>−1</td><td>every 5 min, 30 s</td><td>144</td><td>LOP</td></tr>'
'<tr><td>2, 12:00</td><td>10</td><td>0</td><td>every 5 min, 30 s</td><td>148</td><td>starts pushing; OP</td></tr>'
'<tr><td>2, 14:00</td><td>10</td><td>+1</td><td>every 5 min, 30 s</td><td>146</td><td>OP, caput 1+</td></tr>'
'<tr><td>2, 16:00</td><td>10</td><td>+2</td><td>every 5 min, 30 s</td><td>148, category I</td><td>OP, caput 2+, molding 1+</td></tr></table>'
'At 16:00 BP is 118/74 mmHg, PR 92/min and BT 37.2 °C. Clinical pelvimetry has not been recorded.')
m.Q('3',16,'Labor record — a 24-year-old primigravida who has been pushing since noon',LR,LR,
'3. Labor record [โจทย์จะให้ใบAttend มา 1 หน้าเต็มๆ ซึ่งมีเยอะ ต้องดูให้เร็ว] 3.1) จงบอกความผิดปกติ ของ Labor record นี้ 3.2) จงบอกสาเหตุที่เป็นไปได้ในผู้ป่วย 3.3) การรักษา',
'<b>คีย์/บันทึกในไฟล์ (หน้า 16–17):</b> 3.1) - Prolong latent phase - Protracted active phase of dilatation - Protracted descent - Prolong second stage · 3.2) - Suspect CPD - Fetal malpresentation [ในโจทย์หัวเด็กเป็นท่า OP] - Hypotonic uterine contraction · 3.3) - ประเมิน 3P - ถ้าไม่มีภาวะ CPD ให้ใช้สูติศาสตร์หัตถการช่วยคลอด - ถ้ามีภาวะ CPD ให้เอาไป C/S<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> ไฟล์ไม่ได้แปะใบ labor record เว็บแต่งตารางสองวันให้ตรงกับคีย์ครบสี่ความผิดปกติและสามสาเหตุ · เติมอายุ ส่วนสูง EFW และสัญญาณชีพ · ท้ายข้อ 3.2 ตัดคำต่อท้าย “ผู้ป่วย” ออกหนึ่งคำ (ข้อความเต็มอยู่ในรูปแคปไฟล์) · ไฟล์ไม่บอกคะแนนย่อย เว็บแบ่ง 4 / 2.5 / 3.5',
[[sub('What are the abnormalities of labor in this record?',4,
'1. <b>Prolonged latent phase</b>: วันที่ 1 เวลา 02:00 ถึงวันที่ 2 เวลา 00:00 (เปิด 4 cm) = <b>22 ชั่วโมง</b> เกิน 20 ชั่วโมงในครรภ์แรก<br>'
'2. <b>Protracted active phase of dilatation</b>: วันที่ 2 เวลา 00:00–12:00 เปิด 4 → 10 cm ใช้ 12 ชั่วโมง = <b>0.5 cm/ชม.</b> (ควร ≥ 1.2)<br>'
'3. <b>Protracted descent</b>: 12:00–16:00 ศีรษะลง 0 → +2 ใช้ 4 ชั่วโมง = <b>0.5 cm/ชม.</b> (ควร ≥ 1)<br>'
'4. <b>Prolonged second stage</b>: เปิดหมดและเริ่มเบ่ง 12:00 ถึง 16:00 = <b>4 ชั่วโมง</b> เกิน 3 ชั่วโมงในครรภ์แรก<br>'
'• ถ้านับ active phase จาก 6 cm ตาม ACOG 2024: latent ยาว 26 ชั่วโมง และ 6 → 10 cm = 0.5 cm/ชม. ชื่อทั้งสี่ยังเหมือนเดิม<br>'
'สิ่งที่พบร่วม: หดรัดตัวห่างและสั้น ท่า OP · <b>ไม่มี arrest</b> เพราะทุกแถวยังคืบหน้า · FHR Category I และสัญญาณชีพปกติ',
'วิธีทำให้ทันเวลา: อ่านช่อง<b>ปากมดลูก</b>จากบนลงล่างจนครบ 10 cm ก่อน แล้วค่อยอ่านช่อง <b>station</b> ต่อจากแถวนั้น · latent phase นับจากเริ่มเจ็บสม่ำเสมอ ซึ่งอยู่ในเนื้อเรื่อง <b>ไม่ได้อยู่ในตาราง</b> ใครเริ่มนับที่ 08:00 จะได้แค่ 16 ชั่วโมงแล้วตอบว่าปกติ · protracted descent ประเมินช่วงท้ายของการเปิดและระยะที่สอง · เกณฑ์ second stage ของ ACOG คือเบ่งเกิน 3 ชม.ในครรภ์แรก 2 ชม.ในครรภ์หลัง ตำราเดิมใช้ 2 และ 1 ชม.เมื่อไม่มี epidural เคสนี้เกินทั้งสองแบบ',
'ได้เต็ม = ครบสี่ชื่อพร้อมช่วงเวลา · ได้บางส่วน = ได้ 2–3 ชื่อ หรือไม่บอกเวลาและอัตรา · ไม่ได้ = ตอบ arrest of dilatation หรือ arrest of descent เป็นหลัก',
[CR(P('Prolonged latent phase','ระยะ latent นาน','prolong(ed)? latent')),CR(P('Protracted active phase dilatation','ปากมดลูกเปิดช้า','protract.{0,15}(active|dilat)')),CR(P('Protracted descent','ศีรษะลงช้า','protract.{0,12}descent')),CR(P('Prolonged second stage','ระยะที่สองนาน','prolong(ed)? second')),P('บอกช่วงเวลาหรืออัตรา','ชั่วโมง|cm/ชม','hour|cm/h')],
gray='3.1) จงบอกความผิดปกติ ของ Labor record นี้',key='Prolong latent phase · Protracted active phase of dilatation · Protracted descent · Prolong second stage',kimg=['kos66_67Y_1_3a','kos66_67Y_1_3b']),
sub('What are the possible causes of these abnormalities in this woman?',2.5,
'ไล่ตาม 3P พร้อมหลักฐานจากใบ<br>'
'1. <b>Power: hypotonic uterine contraction</b> ทุก 5 นาที นาน 30–35 วินาทีมาตลอด = 2 ครั้งใน 10 นาที (ควร 3–5 ครั้ง นาน 40–60 วินาที) · เบ่ง 4 ชั่วโมงแล้วแม่ล้า<br>'
'2. <b>Passenger: persistent occiput posterior (OP)</b> ไม่หมุนมาด้านหน้า คีย์เรียก fetal malpresentation ชื่อที่ตรงกว่าคือ <b>malposition</b> เพราะส่วนนำยังเป็นศีรษะ<br>'
'3. <b>Passage: suspected cephalopelvic disproportion (CPD)</b> แม่สูง 150 cm ทารก 3,500 g เริ่มมี caput 2+ molding 1+ และยังไม่มีผลตรวจเชิงกราน<br>'
'4. ตรวจหาเพิ่ม: กระเพาะปัสสาวะเต็ม ขาดน้ำ ก้อนขวางทางคลอด',
'<b>แรงที่อ่อนมาตั้งแต่แถวแรก</b>อธิบายความช้าได้ทุกช่วง · ท่า OP ทำให้ศีรษะก้มไม่เต็มที่ เส้นผ่านศูนย์กลางที่ต้องผ่านจึงเปลี่ยนจากราว 9.5 เป็น 11.5 cm และต้องหมุนไกลกว่าเดิม · คำว่า <b>suspect</b> ในคีย์มีความหมาย: แรงยังไม่เคยพอ ศีรษะยังลงได้ถึง +2 และ molding แค่ 1+ จึงยังไม่มีสิทธิ์ฟันธงว่าผิดสัดส่วน · สามสาเหตุหนุนกัน แรงอ่อนทำให้ไม่หมุน ไม่หมุนทำให้ดูเหมือนคับ',
'ได้เต็ม = hypotonic contraction + OP + สงสัย CPD · ได้บางส่วน = ได้หนึ่งหรือสองข้อ · ไม่ได้ = เขียน 3P ลอย ๆ โดยไม่บอกว่าอะไรผิด',
[CR(P('Hypotonic uterine contraction','หดรัดตัว(ห่าง|ไม่พอ|น้อย)','hypotonic|inadequate')),CR(P('Malposition (OP)','ท่าผิด|ท้ายทอยอยู่ด้านหลัง','occiput posterior|malposition|malpresentation|\\bOP\\b')),CR(P('Suspect CPD','ผิดสัดส่วน|ไม่ได้สัดส่วน','disproportion|\\bCPD')),P('สาเหตุอื่น: กระเพาะปัสสาวะเต็ม ขาดน้ำ','กระเพาะปัสสาวะเต็ม|ขาดน้ำ','bladder|dehydrat')],
gray='3.2) จงบอกสาเหตุที่เป็นไปได้ในผู้ป่วย',key='Suspect CPD · Fetal malpresentation [ในโจทย์หัวเด็กเป็นท่า OP] · Hypotonic uterine contraction'),
sub('How would you manage her now?',3.5,
'<b>ขั้นที่ 1: ประเมิน 3P ทันที</b> แจ้งอาจารย์แพทย์<br>'
'• Power: คลำการหดรัดตัวเต็ม 10 นาที ดูแรงเบ่ง · Passenger: คลำหน้าท้องว่าศีรษะเหลือเหนือหัวหน่าวไหม PV ดู position station molding ยืนยันท่าด้วย ultrasound · Passage: <b>clinical pelvimetry</b><br>'
'• <b>สวนปัสสาวะ</b> ให้ RLS IV ระงับปวด เฝ้า EFM ต่อเนื่อง<br>'
'<b>ขั้นที่ 2A: ไม่มี CPD → สูติศาสตร์หัตถการช่วยคลอด (operative vaginal delivery)</b><br>'
'• ตอนนี้เข้าเงื่อนไข: เปิดหมด น้ำแตก station +2 รู้ท่า<br>'
'• ลอง <b>manual rotation</b> จาก OP มา OA แล้วทำ <b>vacuum extraction</b> (หรือ forceps โดยผู้ชำนาญ) พร้อม pudendal nerve block<br>'
'• แรงหดยังอ่อน: <b>oxytocin 10 U ใน RLS 1,000 mL เริ่ม 2 mU/min</b> เพื่อให้มีแรงช่วยตอนดึงและลดเลือดออกหลังคลอด<br>'
'• ห้องผ่าตัดต้องพร้อม <b>หยุดเมื่อดึงแล้วศีรษะไม่ลง</b><br>'
'<b>ขั้นที่ 2B: มี CPD หรือช่วยคลอดไม่สำเร็จ → cesarean section</b><br>'
'• ให้หยุดเบ่ง NPO, G/M PRC, cefazolin 2 g IV ก่อนลงมีด <b>ไม่ให้ oxytocin และไม่ใช้เครื่องมือฝืน</b><br>'
'<b>ขั้นที่ 3: หลังคลอด</b> oxytocin 10 U IM เฝ้า <b>PPH</b> ตรวจแผลถึงหูรูด และให้กุมารแพทย์รับทารก',
'คีย์วางทางแยกไว้ที่คำถามเดียว คือ<b>ผิดสัดส่วนหรือไม่</b> เพราะเครื่องมือเพิ่มแรงได้แต่ขยายกระดูกไม่ได้ · สิ่งที่หนุนให้ลองทางช่องคลอด: ลงต่ำถึง +2 molding 1+ FHR ดี · ACOG CPG 8 (2024) ไม่ให้ผ่าเพราะตัวเลขชั่วโมงอย่างเดียวถ้ายังคืบหน้า แต่เบ่ง 4 ชม.แล้วต้องมีคนตัดสินใจ <b>ไม่ใช่เฝ้าต่อเฉย ๆ</b> · ทำ vacuum ในท่า OP หลุดง่ายและฉีกถึงหูรูดมากกว่า OA จึงหมุนก่อน · มดลูกทำงานมา 38 ชั่วโมงแล้ว หลังคลอดจึงเสี่ยงหดไม่ดี',
'ได้เต็ม = ประเมิน 3P แล้วแยกสองทาง ไม่มี CPD ช่วยคลอด มี CPD ผ่าคลอด · ได้บางส่วน = ตอบทางเดียวโดยไม่ประเมินก่อน · ไม่ได้ = ให้เบ่งต่อโดยไม่ทำอะไร หรือใช้เครื่องมือทั้งที่ผิดสัดส่วน',
[CR(P('ประเมิน 3P','ประเมิน 3P','\\b3 ?P|power.{0,200}passage')),P('ตรวจเชิงกราน','เชิงกราน','pelvimetry'),CR(P('ไม่มี CPD → operative vaginal delivery','หัตถการช่วยคลอด|เครื่องดูดสุญญากาศ|คีม','operative vaginal|vacuum|forceps')),CR(P('มี CPD → cesarean section','ผ่าคลอด|ผ่าตัดคลอด','cesarean|\\bc/?s\\b')),P('แก้ท่า OP / แรงหดรัดตัว','หมุน','manual rotation|oxytocin'),P('เฝ้า FHR และเตรียมรับ PPH','ตกเลือด','\\bPPH|\\bEFM')],
gray='3.3) การรักษา',key='ประเมิน 3P · ถ้าไม่มีภาวะ CPD ให้ใช้สูติศาสตร์หัตถการช่วยคลอด · ถ้ามีภาวะ CPD ให้เอาไป C/S')]],
'ครรภ์แรกเจ็บมาเกือบสองวัน มีใบบันทึกแปดแถว ต้องหาให้ครบ<b>สี่ความผิดปกติที่เรียงต่อกันตั้งแต่ระยะ latent ถึงระยะเบ่ง</b> แล้วบอกสาเหตุและทางเลือกการคลอด ผู้จดเตือนว่าใบเต็มหน้า <b>ต้องอ่านให้เร็ว</b>',
'ทั้งสี่ชื่อเป็นเรื่องเดียวกันที่เล่าคนละช่วง มดลูกบีบเพียงสองครั้งในสิบนาทีตั้งแต่ต้น ปากมดลูกจึงใช้เวลานุ่มและบางนานกว่าปกติ พอเข้าช่วงเปิดเร็วก็เปิดได้แค่ครึ่งเซนติเมตรต่อชั่วโมง ศีรษะที่ลงมาช้าแล้วยัง<b>เอาท้ายทอยไว้ด้านหลัง</b> หน้าผากไปยันใต้หัวหน่าว แรงเบ่งส่วนหนึ่งจึงเสียไปกับการดันกระดูกแทนที่จะดันศีรษะให้ก้มและหมุน ระยะที่สองเลยยืดออก ความต่างระหว่างช้ากับตันอยู่ที่ว่าศีรษะยังขยับไหม ในใบนี้ลงหนึ่งระดับทุกสองชั่วโมง และกะโหลกเพิ่งเริ่มเกยกันเล็กน้อย จึงเป็น<b>การคลอดที่ช้าแต่ยังไปได้</b> นี่ทำให้การตัดสินใจขึ้นกับมือที่ตรวจเชิงกราน ถ้ากว้างพอ เครื่องมือช่วยแทนแรงที่ขาดได้ ถ้าแคบ ทุกแรงที่เติมจะไปลงที่มดลูกส่วนล่างกับศีรษะเด็ก อีกเรื่องที่ตารางบอกทางอ้อมคือน้ำแตกมาแล้ว 12 ชั่วโมง ยิ่งรอยิ่งเสี่ยงติดเชื้อ แม้วันนี้ยังไม่มีไข้ · คีย์เขียนว่า <b>"ถ้าไม่มีภาวะ CPD ให้ใช้สูติศาสตร์หัตถการช่วยคลอด"</b> และ <b>"ถ้ามีภาวะ CPD ให้เอาไป C/S"</b>',
['ตอบ <b>arrest of descent</b> เพราะเบ่งนาน — จะถูกถ้าเป็นหญิงที่ <b>station เท่าเดิมตั้งแต่เปิดหมดจนถึงตอนนี้</b> แม้เบ่งเต็มที่ แต่ศีรษะของเธอยังลงได้ทุกสองชั่วโมง',
'ตอบ <b>secondary arrest of dilatation</b> — จะถูกถ้าเป็นตารางที่มี<b>เลขเซนติเมตรซ้ำกันเกิน 2 ชั่วโมง</b>ในระยะ active เช่น 8, 8, 8',
'<b>ผ่าคลอดทันที</b>เพราะเบ่งครบ 4 ชั่วโมง — จะถูกถ้าเป็นหญิงที่ตรวจเชิงกรานแล้วแคบ <b>molding 3+</b> หรือศีรษะยังคลำได้มากเหนือหัวหน่าว',
'เพิ่ม <b>oxytocin แล้วให้เบ่งต่อ</b>อย่างเดียว — จะถูกถ้าเป็นหญิงที่<b>เพิ่งเปิดหมดไม่ถึง 1 ชั่วโมง</b> แรงหดอ่อนและไม่ผิดสัดส่วน เธอเลยเวลานั้นมาแล้ว',
'ให้ <b>pethidine แล้วพักให้หลับ</b> — จะถูกถ้าเป็นช่วง<b>ระยะ latent ในวันแรก</b>ที่แม่เหนื่อยและทารกปกติ พักแล้วส่วนใหญ่ตื่นมาเข้าระยะ active แต่ใกล้คลอดแล้วยานี้กดการหายใจทารก'],
'ใบเต็มหน้าทำให้<b>หยุดหาเมื่อเจอข้อแรก</b> คีย์มีถึงสี่ชื่อ ให้ไล่จนถึงแถวสุดท้ายเสมอ · ข้อสาเหตุ คนมักตอบ CPD คำเดียวเพราะแม่ตัวเล็ก แล้วลืมช่องการหดรัดตัวซึ่งผิดทุกแถว · OP เป็น malposition ส่วน malpresentation คือก้น หน้า หรือไหล่นำ เขียน <b>“malposition (OP)”</b> จะปลอดภัย',
['แกน: <b>latent &gt; 20 ชม. · เปิด &lt; 1.2 cm/ชม. · ลง &lt; 1 cm/ชม. · เบ่ง &gt; 3 ชม.</b> (ครรภ์แรก)',
'ครรภ์หลังใช้: <b>&gt; 14 ชม. · &lt; 1.5 · &lt; 2 · &gt; 2 ชม.</b> ตามลำดับเดียวกัน',
'Protracted = ช้าแต่ขยับ · <b>arrest = ไม่ขยับเลย</b>ในเวลาที่กำหนด',
'เงื่อนไขก่อนใช้เครื่องมือ: เปิดหมด น้ำแตก <b>engage รู้ท่า ไม่ผิดสัดส่วน</b> กระเพาะปัสสาวะว่าง แม่ยินยอม',
'สัญญาณผิดสัดส่วน: <b>molding 3+ caput โตแต่หัวไม่ลง</b> Bandl ring ปัสสาวะปนเลือด',
'OP คลอดเองได้เป็นหน้าหงาย แต่<b>ปวดหลังมาก ระยะสองนาน ฉีกลึก</b>',
'ช่วยคลอดแล้ว: ตรวจหนังศีรษะทารกหา <b>subgaleal hemorrhage</b> และเฝ้าตัวเหลือง'],
'<b>เห็นด้วยกับคีย์ทั้งสามข้อ ความมั่นใจสูง</b> ยกเว้นคำว่า malpresentation ซึ่งที่ถูกคือ malposition · ตัวเลขในตารางเว็บแต่ง ข้อสอบจริงอาจต่าง จึงให้จำเกณฑ์ · ตอนสอบ<b>เขียนทั้งสองทาง คือมี CPD และไม่มี CPD</b> ตามโครงของคีย์ จะได้คะแนนครบกว่าการเลือกทางเดียว',
'เกณฑ์ครรภ์แรก <b>"20 – 1.2 – 1 – 3"</b> เรียงตามเวลาคลอด · แล้วถามคำเดียว <b>"คับไหม"</b> ไม่คับช่วยดึง คับผ่า',
'ACOG Clinical Practice Guideline No. 8: First and Second Stage Labor Management (2024); ACOG Practice Bulletin No. 219: Operative Vaginal Birth (2020); Williams Obstetrics 26th ed. (2022) บท Abnormal Labor',
['ตารางเดิมแต่ station 0 ตลอดระยะเบ่ง 4 ชม. molding 3+ → <b>arrest of descent จาก CPD</b> ผ่าคลอด',
'เบ่ง 1 ชม. station +2 ท่า OP FHR ตกเหลือ 70 bpm นาน 5 นาที → <b>vacuum หรือ forceps ทันที</b>',
'ได้ epidural เบ่งมา 3 ชม. ศีรษะยังลงเรื่อย ๆ FHR ดี → <b>เบ่งต่อได้อีกระยะ</b>โดยประเมินถี่',
'ดึง vacuum สามครั้ง ศีรษะไม่ลงเลย → <b>หยุดแล้วผ่าคลอด</b> ไม่เปลี่ยนไปใช้ forceps ดึงต่อ'],
topic='efm',page2='17',long=True,flag='⚠ ไฟล์มีแต่เฉลย ไม่มีใบ labor record เว็บแต่งตารางให้ตรงกับความผิดปกติและสาเหตุในคีย์')

m.Q('4',17,'Electronic fetal monitoring — a multiparous woman whose labor is being augmented',
'A 31-year-old woman, G2P1 at 40 weeks of gestation with a normal antenatal course, is in active labor. Her first child was born vaginally, weighing 3,300 g, and the estimated weight of this fetus is 3,200 g. Oxytocin is running at 8 mU/min. Her membranes ruptured spontaneously 30 minutes ago with clear fluid. Just before that, the cervix was 5 cm dilated and the head was at station −1; she has not been examined since. She is lying on her back. BP is 118/72 mmHg, PR 86/min, BT 36.9 °C and SpO<sub>2</sub> 98%. There is no vaginal bleeding. A 20-minute strip from external electronic fetal monitoring is described.',
'A 31-year-old G2P1 at 40 weeks, 5 cm, on oxytocin 8 mU/min, had clear membrane rupture 30 min ago. Her EFM strip is described.',
'4. EFM 4.1) ให้บรรยาย Tracing ที่เห็น [ตามหนังสือรุ่นพี่เลย] 4.2) การรักษาในผู้ป่วย',
'<b>คีย์/บันทึกในไฟล์:</b> 4.1) - ที่ควรระวังคือ แยก Late deceleration กับ Variable Deceleration ให้ออก ซึ่งในข้อนี้เป็น Variable deceleration · 4.2) - PV ดู ว่า cord ถูกกดทับหรือไม่ - Intrauterine resuscitation &gt;&gt; Off oxytocin, Hydration, O2, นอนตะแคงซ้าย - ถ้ามี CPD เอาไป C/S<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี และไฟล์ไม่ได้แปะแถบ EFM<br><b>ที่ปรับในเว็บ:</b> ใส่คำบรรยายแถบแทนรูป โดยให้ค่าอื่นปกติเพื่อไม่ให้มีความผิดปกติเกินคีย์ · แต่งประวัติ ให้กำลังได้ oxytocin เพราะคีย์สั่งหยุดยา · ตัดชื่อเจ้าของหนังสือในวงเล็บข้อ 4.1 และตัดคำต่อท้าย “ผู้ป่วย” ในข้อ 4.2 · ไฟล์ไม่บอกคะแนนย่อย เว็บแบ่ง 5 / 5',
[[sub('Describe and interpret this fetal heart rate tracing.',5,
'1. <b>Baseline FHR 145 bpm</b> ปกติ (110–160)<br>2. <b>Variability 8–12 bpm = moderate</b><br>3. <b>Acceleration</b>: มี 2 ครั้ง ช่วงที่ไม่มีการตกของหัวใจ<br>'
'4. <b>Deceleration: variable decelerations</b> ลงเร็ว<b>ไม่ถึง 30 วินาที</b>ถึงจุดต่ำสุด เหลือ 75–90 bpm (ลึก 55–70) นาน 30–50 วินาที กลับเร็ว รูปร่างไม่เหมือนกันทุกครั้ง เวลาเริ่มไม่ตรงกับ contraction เหมือนกันทุกครั้ง มีส่วนนูน (shoulder) ก่อนและหลัง · เกิด 6 จาก 8 contraction = <b>recurrent</b> (≥ 50%)<br>'
'5. <b>Uterine contraction</b>: 8 ครั้งใน 20 นาที (4 ครั้ง/10 นาที) ไม่มี tachysystole คลายตัวดี<br>'
'<b>สรุป: Category II</b> จาก recurrent variable decelerations นึกถึง <b>umbilical cord compression</b>',
'คีย์เตือนให้แยกกับ late ใช้สามข้อ: <b>ความเร็ว</b> late ค่อย ๆ ลง ≥ 30 วินาที ส่วน variable ดิ่ง · <b>เวลา</b> late จุดต่ำสุดตามหลังยอด contraction เท่ากันทุกครั้ง ส่วน variable ไม่แน่นอน · <b>รูปร่าง</b> late เหมือนกันหมด ส่วน variable เป็น V, U หรือ W ปนกัน · เป็น Category II เพราะมี recurrent variable แต่ variability ยัง moderate ซึ่งบอกว่า<b>ขณะนี้ยังไม่น่าเป็นกรด</b> ถ้า variability หายไปจะกลายเป็น Category III (RTCOG 2563)',
'ได้เต็ม = ครบห้าหัวข้อ เรียก variable deceleration และสรุป Category II · ได้บางส่วน = ตอบ variable deceleration คำเดียว · ไม่ได้ = late หรือ early deceleration',
[P('Baseline 145 ปกติ','14\\d','baseline'),P('Moderate variability','แกว่ง','moderate|variability'),P('บอกเรื่อง acceleration','เต้นเร็วขึ้น','accel'),CR(P('Variable deceleration','ลงเร็ว','variable decel')),P('เหตุผล: ลงเร็ว < 30 วินาที รูปร่างไม่เหมือนกัน'.replace('<','&lt;'),'30 วินาที|ไม่เหมือนกัน','abrupt|30 ?s'),P('Contraction 4 ครั้ง/10 นาที ไม่มี tachysystole','หดรัดตัว','contraction|tachysystole'),P('Category II','กลุ่ม(ที่)? ?2','cat(egory)?\\.? ?(II|2)\\b'),P('นึกถึง cord compression','สายสะดือ','cord')],
gray='4.1) ให้บรรยาย Tracing ที่เห็น [ตามหนังสือรุ่นพี่เลย]',key='Variable deceleration (ที่ควรระวังคือ แยก Late deceleration กับ Variable Deceleration ให้ออก)',kimg=['kos66_67Y_1_4']),
sub('How would you manage this patient now?',5,
'<b>ทำทันที พร้อมเรียกคนช่วย</b><br>'
'1. <b>PV ดูสายสะดือ</b>: คลำหา cord prolapse พร้อมดูปากมดลูกและ station · <b>ถ้าคลำได้</b> ใช้นิ้วดันศีรษะขึ้นค้างไว้ จัดก้นสูง เตรียมผ่าคลอดฉุกเฉิน<br>'
'2. <b>Intrauterine resuscitation</b><br>'
'• <b>Off oxytocin</b><br>• <b>นอนตะแคงซ้าย</b> ไม่ดีขึ้นลองตะแคงขวาหรือคุกเข่าโก้งโค้ง<br>• <b>Hydration</b>: RLS 500 mL IV ใน 15–20 นาที วัด BP ซ้ำ<br>• <b>O<sub>2</sub></b> mask with bag 10 L/min ตามคีย์ (แนวทางใหม่ให้เฉพาะเมื่อแม่ SpO<sub>2</sub> ต่ำ)<br>'
'3. ยังตกซ้ำ: <b>amnioinfusion</b> NSS อุ่น 500 mL ผ่าน IUPC · มดลูกหดถี่เกินให้ terbutaline 0.25 mg SC<br>'
'4. <b>Continuous EFM</b> ประเมินซ้ำใน 15–30 นาที แจ้งอาจารย์แพทย์และกุมารแพทย์<br>'
'<b>ตัดสินใจวิธีคลอด</b><br>'
'5. ดีขึ้น → คลอดทางช่องคลอดต่อ เริ่ม oxytocin ใหม่ในขนาดต่ำเมื่อจำเป็น<br>'
'6. <b>มี CPD</b> แก้แล้วไม่ดีขึ้น หรือเป็น Category III → <b>cesarean section</b><br>'
'7. เปิดหมดและศีรษะต่ำแล้ว → vacuum หรือ forceps จะเร็วกว่า',
'<b>น้ำเพิ่งเดิน 30 นาทีขณะศีรษะอยู่ −1</b> และยังไม่ได้ตรวจซ้ำ เป็นเวลาที่สายสะดือไหลลงมาได้มากที่สุด PV จึงมาก่อนทุกข้อ · การหยุด oxytocin ลดเวลาที่สายถูกบีบ ตะแคงเปลี่ยนตำแหน่งที่ศีรษะกดทับ น้ำเกลือเพิ่มเลือดไปรก · amnioinfusion แทนน้ำคร่ำที่หายไป ช่วยหนุนสายให้ลอยพ้นแรงกด · O<sub>2</sub>: RTCOG 2563 ยังรวมไว้ ส่วน <b>ACOG CPG 10 (2025) ไม่ให้เป็นประจำ</b> เธอ SpO<sub>2</sub> 98% จึงไม่ได้ประโยชน์ชัด · เธอเคยคลอดเอง 3,300 g และทารกครั้งนี้เล็กกว่า โอกาสผิดสัดส่วนจึงต่ำ แต่ยังต้องตรวจตามคีย์',
'ได้เต็ม = PV หา cord + หยุด oxytocin + ตะแคง + ให้น้ำ + เงื่อนไขผ่าคลอด · ได้บางส่วน = ทำ resuscitation แต่ลืม PV หรือลืมหยุดยา · ไม่ได้ = เพิ่ม oxytocin เฝ้าดูเฉย ๆ หรือผ่าคลอดทันทีโดยไม่แก้',
[CR(P('PV ดูสายสะดือ','คลำ.{0,15}สายสะดือ|ตรวจภายใน','\\bPV\\b|cord prolapse')),CR(P('Off oxytocin','หยุด oxytocin|หยุดยาเร่ง','(off|stop|discontinue) oxytocin')),CR(P('นอนตะแคงซ้าย','ตะแคง','left lateral')),P('Hydration','ให้น้ำเกลือ|สารน้ำ','hydrat|\\brls\\b'),P('O2 ตามคีย์ พร้อมข้อจำกัด','ออกซิเจน','\\bo ?2\\b|oxygen|mask'),P('Amnioinfusion เมื่อยังตกซ้ำ','เติมน้ำคร่ำ','amnioinfusion'),P('เฝ้า EFM ประเมินซ้ำ','ประเมินซ้ำ','continuous efm|monitor'),CR(P('C/S เมื่อ CPD หรือแก้ไม่ดีขึ้น','ผ่าคลอด','cesarean|\\bc/?s\\b'))],
gray='4.2) การรักษาในผู้ป่วย',key='PV ดู ว่า cord ถูกกดทับหรือไม่ · Intrauterine resuscitation: Off oxytocin, Hydration, O2, นอนตะแคงซ้าย · ถ้ามี CPD เอาไป C/S')]],
'ครรภ์ที่สองกำลังได้ oxytocin น้ำเพิ่งเดินครึ่งชั่วโมง แล้วหัวใจทารกตกเป็นช่วง ถามสองเรื่องคือ<b>อ่านแถบ</b>กับ<b>แก้ไข</b> คะแนนข้อแรกหมุนรอบการแยก <b>variable ออกจาก late</b> ส่วนข้อหลังเริ่มที่การตรวจภายใน',
'น้ำคร่ำทำหน้าที่เป็นเบาะให้สายสะดือลอยพ้นจากศีรษะกับผนังมดลูก พอถุงแตกเบาะนี้แฟบลง มดลูกที่ถูกเร่งให้บีบแรงจึงหนีบสายได้เป็นครั้งคราว เส้นเลือดดำผนังบางตีบก่อน เลือดกลับหัวใจทารกลดลง หัวใจเร่งสั้น ๆ เห็นเป็นไหล่นูน จากนั้นเส้นเลือดแดงตีบตาม ความดันทารกพุ่งขึ้น ตัวรับความดันสั่งหัวใจช้าลงในไม่กี่วินาที <b>เส้นกราฟจึงดิ่งเหมือนตกหน้าผา</b> เมื่อคลายก็ย้อนลำดับเดิม ท่าของสายและแรงกดเปลี่ยนไปทุกครั้ง รูปร่างกับเวลาจึงไม่ซ้ำกัน ต่างจากรกทำงานไม่พอที่ต้องรอออกซิเจนลดก่อน เส้นจึงลาดและมาช้าเท่าเดิมทุกครั้ง การรักษาคือ<b>เอาแรงกดออกจากสาย</b> ไม่ใช่ให้ยา ตรวจดูว่าสายย้อยหรือไม่ ลดแรงบีบ เปลี่ยนท่า แล้วให้เวลาทารกฟื้น ส่วน variability ที่ยังปกติบอกว่ามีเวลาแก้ ยังไม่ต้องรีบผ่า แต่ถ้าปล่อยให้หนีบซ้ำเป็นชั่วโมง กรดจะสะสมได้ · คีย์เขียน <b>"ซึ่งในข้อนี้เป็น Variable deceleration"</b> และ <b>"PV ดู ว่า cord ถูกกดทับหรือไม่"</b>',
['ตอบ <b>late deceleration</b> — จะถูกถ้าเป็นเส้นที่<b>ลาดลงช้า จุดต่ำสุดเลยยอด contraction ทุกครั้ง</b>และหน้าตาเหมือนกันหมด เช่น preeclampsia หรือรกลอกตัว',
'ตอบ <b>early deceleration</b> — จะถูกถ้าเป็นเส้นที่<b>ค่อย ๆ ลงและต่ำสุดตรงยอด contraction</b> เหมือนเงาสะท้อน เกิดจากศีรษะถูกกด ไม่ต้องรักษา',
'สรุปเป็น <b>Category III</b> แล้วผ่าคลอด — จะถูกถ้าเป็นแถบเดียวกันที่ <b>variability หายไปจนเส้นเรียบ</b> ซึ่งแก้แล้วไม่ดีขึ้นต้องคลอดเร็วที่สุด',
'ให้ <b>เพิ่ม oxytocin</b> เพื่อให้คลอดเร็ว — จะถูกถ้าเป็นหญิงที่แรงหดรัดตัวไม่พอและแถบเป็น <b>Category I</b> ในรายที่สายถูกหนีบยิ่งทำให้ตกถี่ขึ้น',
'ตอบ <b>prolonged deceleration</b> — จะถูกถ้าเป็นการตกครั้งเดียวที่<b>ค้างนาน 2 นาทีขึ้นไป</b> เช่น สายย้อยถูกกดแน่น มดลูกแตก หรือแม่ชัก แต่ของเธอแต่ละครั้งกลับขึ้นก่อนครบหนึ่งนาที'],
'คำว่า<b>ตกหลังมดลูกบีบ</b>ทำให้หลายคนรีบตอบ late ทั้งที่ variable บางครั้งก็มาช้าได้ ให้ดูความชันขาลงก่อนดูเวลา · สั่ง resuscitation ครบทุกข้อแต่<b>ไม่ได้ตรวจภายใน</b> อาจปล่อยสายย้อยไว้ · ก่อนตอบว่าตะแคงซ้าย ให้บอกด้วยว่าจะเปลี่ยนข้างถ้าไม่ดีขึ้น',
['แกน: <b>ดิ่งเร็ว + รูปไม่ซ้ำ = variable = สายถูกกด</b> → PV → หยุดยา ตะแคง ให้น้ำ',
'นิยาม variable: ลด ≥ 15 bpm นาน <b>≥ 15 วินาทีแต่ &lt; 2 นาที</b> ถึงจุดต่ำสุดใน &lt; 30 วินาที',
'นาน 2 ถึง &lt; 10 นาที = <b>prolonged deceleration</b> · ≥ 10 นาที = baseline เปลี่ยน',
'Category II ที่<b>ยังมี moderate variability หรือ acceleration</b> เฝ้าและแก้ได้ก่อน',
'Cord prolapse: <b>ดันส่วนนำค้าง ก้นสูง</b> เติมน้ำในกระเพาะปัสสาวะ 500 mL ถ้ารอนาน แล้วผ่าคลอด',
'ก่อนเจาะถุงน้ำหรือเมื่อน้ำเดินเอง: <b>ฟัง FHR ทันทีทุกครั้ง</b> และตรวจภายในถ้าศีรษะยังสูง',
'ไม่แน่ใจเรื่องกรด: <b>fetal scalp stimulation</b> ได้ acceleration แปลว่ายังไม่น่าเป็นกรด'],
'<b>เห็นด้วยกับคีย์ว่าเป็น variable และต้อง PV ก่อน ความมั่นใจสูง</b> · จุดที่ขัดกันคือ O<sub>2</sub>: คีย์กับ RTCOG 2563 ให้ แต่ ACOG 2025 ไม่ให้เป็นประจำ · ตอนสอบเขียน O<sub>2</sub> ตามคีย์แล้ววงเล็บว่า <b>เมื่อแม่ SpO<sub>2</sub> ต่ำ</b> · แถบในไฟล์ไม่มี เว็บจึงบรรยายแทน',
'<b>"Variable = ดิ่ง = สาย"</b> · แก้ตามลำดับ <b>"ตรวจ–หยุด–ตะแคง–น้ำ–ลม"</b> แล้วค่อยคิดผ่า',
'RTCOG OB 63-025 การเฝ้าระวังทารกในครรภ์ระยะคลอด (2563); ACOG Clinical Practice Guideline No. 10: Intrapartum Fetal Heart Rate Monitoring (2025)',
['PV คลำได้สายเต้นในช่องคลอด ปากมดลูก 5 cm → <b>ดันศีรษะขึ้นค้างไว้และผ่าคลอดฉุกเฉิน</b>',
'หยุด oxytocin และตะแคงแล้วหายตก variability ดี → <b>คลอดทางช่องคลอดต่อ</b> เฝ้า EFM ต่อเนื่อง',
'บีบ 7 ครั้งใน 10 นาทีหลังเพิ่มยา หัวใจตก → <b>tachysystole</b> หยุดยา ไม่ดีขึ้นให้ terbutaline',
'แม่ BP 80/50 หลัง epidural เส้นลาดลงช้าหลังทุกยอด → <b>late จากความดันตก</b> ให้น้ำและ ephedrine'],
topic='efm',flag='⚠ ไฟล์ไม่มีรูป EFM และไม่มีประวัติ เว็บใช้คำบรรยายแถบและแต่งเคสให้ตรงกับคีย์',
imgAlt='แถบ external EFM ยาว 20 นาที · <b>เส้นบน (หัวใจทารก)</b>: ระหว่างการบีบตัวเส้นอยู่ราว 145 ครั้ง/นาที ยิกขึ้นลงราว 8–12 ครั้ง/นาที มีช่วงที่ขึ้นไปถึง 165 นานราว 20 วินาทีสองครั้ง · มีช่วงที่เส้นตกหกครั้ง แต่ละครั้งดิ่งลงภายในราว 10–20 วินาที เหลือ 75–90 ครั้ง/นาที ค้างสั้น ๆ แล้วพุ่งกลับ รวมนาน 30–50 วินาที บางครั้งเป็นรูปตัว V บางครั้งเป็นตัว U บางครั้งเริ่มพร้อมการบีบตัว บางครั้งเริ่มช้ากว่า มีรอยนูนเล็ก ๆ ก่อนและหลังช่วงที่ตก · <b>เส้นล่าง (มดลูก)</b>: บีบตัว 8 ครั้ง ห่างราว 2 นาทีครึ่ง นานครั้งละราว 50 วินาที ลงถึงเส้นฐานทุกครั้ง',
imgNeed='fetal heart rate tracing recurrent variable decelerations moderate variability')

m.Q('5',17,'Counseling — a planned procedure in a 35-year-old unmarried woman',
'An examiner and a simulated patient are in the room. A 35-year-old woman, G0P0, is not married and has never had sexual intercourse. She has had irregular vaginal bleeding for 2 months, and her urine pregnancy test is negative. Ultrasound shows an endometrial thickness of 30 mm; the myometrium and both ovaries are normal. Endometrial sampling through a speculum was attempted in the clinic but was stopped because it was too painful. Her Hb is 11.8 g/dL and her vital signs are normal. Fractional curettage is now planned. A consent form is on the table. Talk to her and obtain informed consent. The examiner is observing.',
'A 35-year-old virgin has irregular bleeding for 2 months and a 30-mm endometrium. Office sampling failed because of pain.',
'5. Counseling ผู้ป่วยหญิง 35 ปี ยังไม่แต่งงาน ไม่เคยมีSI มีเลือดออกผิดปกติ ทำ ultrasound เยื่อบุโพรงมดลูกหนา 30 mm ทำ endometrial sampling จาก speculum ไม่ได้เพราะคนไข้เจ็บ จงขอ informed consent ทำ fractional curettage [ข้อนี้ชีวิตไม่ง่ายเพราะ โจทย์จริงยาว 1หน้ากระดาษA4!] [อาจารย์บอกว่าบางคนเห็นโจทย์ยาวๆ เลยไม่อ่าน เลยนึกว่าให้ซักประวัติไปเรื่อยๆ จบชีวิตจ้า ระวังด้วยๆ]',
'<b>คีย์/บันทึกในไฟล์ (หน้า 17–18):</b> - แนะนำตัวเอง/มองหน้าสบตา/สื่อสารเข้าใจ [3อันนี้มีอยู่ในทุกข้อที่ต้องคุยกับผู้ป่วย] - ซักประวัติ &gt;&gt;&gt;โรคประจำตัว,ยาที่ใช้ประจำ [จะดูพวกโรคเลือด,ยาต้านเกร็ดเลือด] &gt;&gt;&gt;ไม่ต้องไปถามพวกแต่งงานยัง มีลูกยัง มีSIยัง เพราะโจทย์ให้มาแล้ว - แจ้งผลการวินิจฉัยว่าคนไข้เป็นอะไร [U/S เจอว่าเยื่อบุโพรงมดลูกหนา30mm] - เหตุผลที่จะทำการขูดมดลูก? ทำไมต้องทำ? - รายละเอียดเกี่ยวกับการผ่าตัด [มาเช้าเย็นกลับบ้านได้], ขั้นตอนการทำมีอะไรบ้าง - Complicationที่สามารถเกิดขึ้นได้ &gt;&gt; ระยะสั้น; แพ้ยา/เจ็บ/มดลูกทะลุ &gt;&gt;ระยะยาว; Asherman’s syndrome - การดูแลตัวเองหลังการผ่าตัด [ไม่ต้องหยุดงาน ยกเว้นมีเลือดออกเยอะต้องหยุด2-3วัน] - อาการหลังขูดมดลูก[ปวดท้องน้อยได้, มีเลือดออกได้บ้าง] - ถ้ามีเลือดออกมาก, มีไข้, ตกขาวกลิ่นเหม็น, ให้กลับมาหาหมอ - มีอะไรจะสอบถามไหม [ถ้าเรายังซักไม่ครบ แล้วถามข้อนี้ก่อน คนไข้จะถามสิ่งที่เรายังไม่ได้พูด แต่คะแนนจะหายไปครึ่งนึงในแต่ละข้อที่ต้องให้คนไข้ถาม] - ถามคนไข้ว่าจะยินยอมการผ่าตัดไหม [ซึ่งคนไข้ไม่ยอม!! ให้ตายก็ไม่ยอม] ปล.อาจารย์บอกว่าถ้าคนไข้ไม่ยอมแปลว่าcounselingยังไม่ดี[ซึ่งส่วนใหญ่เจอว่าคนไข้ไม่ยอม] - ให้คนไข้เซ็นใบ Inform consent [ส่วนใหญ่มักไม่ผ่านมาถึงตรงนี้ T__T ]<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> โจทย์จริงยาวหนึ่งหน้า ไฟล์จดไว้ย่อ ๆ เว็บเติมระยะเวลาเลือดออก UPT ลบ Hb และบทผู้ป่วยจำลองที่ปฏิเสธก่อนแล้วเปลี่ยนใจได้ · ตัดชื่ออาจารย์ออก · แยกเป็นสามข้อย่อยตามลำดับการคุย ไฟล์ไม่บอกคะแนนย่อย เว็บแบ่ง 3 / 3.5 / 3.5',
[[sub('Open the consultation, ask only the history you need, and explain the result and the reason for the procedure.',3,
'<b>เปิดการคุย</b><br>1. “สวัสดีค่ะ หมอเป็นแพทย์ที่ดูแลคุณวันนี้ ขอทราบชื่อและอายุนะคะ” นั่งระดับเดียวกัน <b>มองหน้าสบตา</b> ใช้คำง่าย บอกว่าเรื่องที่คุยเป็นความลับ<br>'
'2. “ครั้งก่อนตรวจแล้วเจ็บจนต้องหยุด หมอเข้าใจว่ากลัวนะคะ วันนี้คุยกันอย่างเดียวค่ะ”<br>'
'<b>ซักเฉพาะที่เปลี่ยนแผน</b> (ไม่เกิน 1 นาที)<br>'
'3. “มี<b>โรคประจำตัว</b>ไหมคะ โดยเฉพาะ<b>โรคเลือด</b> เลือดหยุดยาก เบาหวาน หัวใจ หอบหืด”<br>'
'4. “กิน<b>ยาประจำ</b>อะไรไหมคะ เช่น<b>ยาต้านเกล็ดเลือด</b> ยาละลายลิ่มเลือด ฮอร์โมน สมุนไพร” · แพ้ยาไหม เคยดมยาสลบไหม<br>'
'5. <b>ไม่ถามซ้ำ</b>เรื่องแต่งงาน มีลูก หรือเพศสัมพันธ์ เพราะรู้จากใบแล้ว<br>'
'<b>แจ้งผลและเหตุผล</b><br>'
'6. “ผลอัลตราซาวด์พบว่า<b>เยื่อบุโพรงมดลูกหนา 30 มิลลิเมตร</b> ซึ่งหนากว่าที่ควรเป็นมากค่ะ น่าจะเป็นที่มาของเลือดที่ออกไม่เป็นรอบ”<br>'
'7. “สาเหตุมีตั้งแต่ฮอร์โมนไม่สมดุล ติ่งเนื้อ <b>เยื่อบุหนาตัวผิดปกติ ไปจนถึงมะเร็งเยื่อบุโพรงมดลูก</b> ดูจากภาพแยกกันไม่ได้”<br>'
'8. “ต้อง<b>ได้ชิ้นเนื้อไปส่องกล้อง</b>จึงจะรู้และรักษาถูก ทำที่ห้องตรวจไม่ไหว หมอจึงแนะนำ<b>ขูดมดลูกตอนที่คุณหลับ</b>ค่ะ” หยุดให้เธอพูด',
'ผู้จดเล่าว่าคนที่ไม่อ่านโจทย์ให้จบ<b>ซักประวัติไปเรื่อยจนหมดเวลา</b> งานจริงคือขอความยินยอม จึงซักแค่สองหมวดที่คีย์ให้คะแนน · โรคเลือดกับยาต้านเกล็ดเลือดทำให้เลือดออกมากตอนขูด และเลือดออกผิดปกติเองก็อาจเกิดจากโรคเลือด · ก่อนหมดระดูไม่มีเส้นตัดความหนาค่าเดียว แต่ <b>30 mm เกินทุกช่วงของรอบเดือน</b> · อายุ 35 ปียังต่ำกว่า 45 ที่แนวทาง RTCOG 2565 ใช้เก็บชิ้นเนื้อทุกราย แต่เลือดออกไม่เป็นรอบร่วมกับเยื่อบุหนามากถือว่าเสี่ยงพอ · บอกว่ายังไม่รู้ผล ดีกว่าบอกว่าเป็นมะเร็งหรือไม่เป็น',
'ได้เต็ม = แนะนำตัวสบตา + ซักโรคและยา + แจ้ง 30 mm + เหตุผลที่ต้องได้ชิ้นเนื้อ · ได้บางส่วน = ซักยาวจนไม่ได้บอกเหตุผล · ไม่ได้ = ขอให้เซ็นโดยไม่อธิบายว่าเป็นอะไร',
[H('สื่อสาร',30),P('แนะนำตัว สบตา','แนะนำตัว|สวัสดี|สบตา','introduce|eye contact'),P('ใช้คำง่าย รับความกลัว','เข้าใจว่ากลัว|คำง่าย','empath|plain'),
H('ซักเท่าที่จำเป็น',25),CR(P('โรคประจำตัว โดยเฉพาะโรคเลือด','โรคประจำตัว|โรคเลือด','underlying|bleeding disorder')),P('ยาประจำ ยาต้านเกล็ดเลือด','ยาต้านเกล็ดเลือด|ยาประจำ|ละลายลิ่มเลือด','antiplatelet|anticoag'),P('แพ้ยา / เคยดมยา','แพ้ยา','allerg'),
H('แจ้งผลและเหตุผล',45),CR(P('เยื่อบุโพรงมดลูกหนา 30 mm','เยื่อบุ.{0,15}หนา','30 ?mm|thick')),CR(P('อาจเป็น hyperplasia หรือมะเร็ง','มะเร็ง|หนาตัวผิดปกติ','hyperplasia|cancer|malignan')),P('ต้องได้ชิ้นเนื้อจึงรู้สาเหตุ','ชิ้นเนื้อ','tissue|biopsy')],
gray='แนะนำตัวเอง/มองหน้าสบตา/สื่อสารเข้าใจ · ซักประวัติ · แจ้งผลการวินิจฉัย · เหตุผลที่จะทำการขูดมดลูก? ทำไมต้องทำ?',key='แนะนำตัว สบตา สื่อสารเข้าใจ · ซักโรคประจำตัว ยาที่ใช้ประจำ (โรคเลือด ยาต้านเกล็ดเลือด) ไม่ต้องถามเรื่องแต่งงาน มีลูก SI · แจ้งว่าเยื่อบุโพรงมดลูกหนา 30 mm · ทำไมต้องทำ',kimg=['kos66_67Y_1_5a','kos66_67Y_1_5b']),
sub('Explain how the procedure will be done and its possible complications.',3.5,
'<b>รายละเอียด</b><br>'
'1. “<b>มาเช้าเย็นกลับบ้านได้</b>ค่ะ งดน้ำงดอาหารตามเวลาที่แจ้ง และต้องมีคนพากลับ”<br>'
'2. “ทำในห้องผ่าตัด มี<b>วิสัญญีแพทย์ให้ยาระงับความรู้สึก</b> หมอเริ่มเมื่อคุณหลับแล้วเท่านั้น”<br>'
'3. “ใส่เครื่องมือเล็กทางช่องคลอด <b>ไม่มีแผลหน้าท้อง</b> ใช้เครื่องมือขูดเก็บเนื้อเยื่อ<b>สองที่ คือคอมดลูกก่อน แล้วโพรงมดลูก</b> แยกคนละขวดส่งตรวจทางพยาธิวิทยา ใช้เวลาไม่นานค่ะ”<br>'
'4. “การสอดเครื่องมืออาจทำให้<b>เยื่อพรหมจารีมีรอยฉีก</b>ได้ หมอจะใช้ขนาดเล็กที่สุด และออกเอกสารทางการแพทย์ให้ได้ค่ะ”<br>'
'<b>ภาวะแทรกซ้อนระยะสั้น</b><br>'
'5. <b>แพ้ยา</b>หรือผลข้างเคียงจากยาสลบ · <b>เจ็บ</b>หน่วงท้องน้อยหลังตื่น<br>'
'6. <b>มดลูกทะลุ</b> พบน้อย ส่วนใหญ่เฝ้าดูได้ บางรายต้องส่องกล้องหรือผ่าตัด<br>'
'7. เลือดออก ติดเชื้อ ปากมดลูกหรือช่องคลอดฉีก<br>'
'<b>ภาวะแทรกซ้อนระยะยาว</b><br>'
'8. <b>Asherman’s syndrome</b>: “พังผืดในโพรงมดลูก ทำให้ประจำเดือนน้อยลงหรือมีลูกยาก พบได้น้อย หมอจะขูดเบาที่สุดเท่าที่ได้ชิ้นเนื้อพอค่ะ”<br>'
'9. “ตรงไหนยังไม่ชัด ให้หมอวาดรูปให้ดูไหมคะ”',
'คำว่า <b>fractional</b> แปลว่าแยกส่วน เก็บคอมดลูกก่อนใส่เครื่องมือเข้าโพรง เนื้อจากข้างบนจึงไม่ปนลงมา และบอกได้ว่าโรคลามถึงคอมดลูกหรือยัง · <b>มดลูกทะลุ</b>มักเกิดที่ยอดมดลูกตอนวัดความลึกหรือขูด ลดได้ด้วยการตรวจดูว่ามดลูกคว่ำหน้าหรือหลังก่อนเริ่ม · Asherman เกิดเมื่อชั้น basalis ถูกขูดหาย ผนังสองด้านจึงเชื่อมกัน สำคัญกับเธอเพราะ<b>ยังไม่เคยมีบุตร</b> · เรื่องเยื่อพรหมจารีคีย์ไม่ได้เขียน แต่เป็นผลที่เกิดได้จริงในคนไม่เคยมีเพศสัมพันธ์ ปิดไว้แล้วมารู้ทีหลังเท่ากับความยินยอมไม่สมบูรณ์',
'ได้เต็ม = มาเช้าเย็นกลับ + ให้ยาระงับความรู้สึก + ขั้นตอนเก็บสองที่ + แทรกซ้อนสั้น (แพ้ยา เจ็บ ทะลุ) และยาว (Asherman) · ได้บางส่วน = บอกแต่ขั้นตอนหรือแต่ระยะสั้น · ไม่ได้ = บอกว่าไม่มีความเสี่ยง',
[H('ขั้นตอน',50),P('มาเช้าเย็นกลับบ้านได้','เย็นกลับ|กลับบ้านได้','day (case|surgery)'),CR(P('ให้ยาระงับความรู้สึกโดยวิสัญญี','วิสัญญี|ระงับความรู้สึก|ยาสลบ','anesth')),P('ทำทางช่องคลอด ไม่มีแผลหน้าท้อง','ไม่มีแผล|ทางช่องคลอด','transvaginal|no incision'),CR(P('เก็บเนื้อเยื่อคอมดลูกและโพรงมดลูก ส่งตรวจ','สองที่|คอมดลูก.{0,20}โพรงมดลูก','endocervi')),
H('ภาวะแทรกซ้อน',50),P('แพ้ยา / จากยาสลบ','แพ้ยา','drug allergy|anesthetic'),P('เจ็บ เลือดออก ติดเชื้อ','เลือดออก ติดเชื้อ|เจ็บ','pain|bleeding|infection'),CR(P('มดลูกทะลุ','ทะลุ','perforat')),CR(P('Asherman’s syndrome','พังผืดในโพรง','asherman|intrauterine adhesion'))],
gray='รายละเอียดเกี่ยวกับการผ่าตัด [มาเช้าเย็นกลับบ้านได้], ขั้นตอนการทำมีอะไรบ้าง · Complicationที่สามารถเกิดขึ้นได้',key='มาเช้าเย็นกลับบ้านได้ · ขั้นตอนการทำ · ระยะสั้น: แพ้ยา/เจ็บ/มดลูกทะลุ · ระยะยาว: Asherman’s syndrome'),
sub('Explain care after the procedure, respond to her concerns and ask for her decision.',3.5,
'<b>หลังขูดมดลูก</b><br>'
'1. “<b>ไม่ต้องหยุดงาน</b>ค่ะ ยกเว้นเลือดออกเยอะหรือเพลียให้พัก <b>2–3 วัน</b> วันที่ดมยาห้ามขับรถ”<br>'
'2. “<b>ปวดท้องน้อยได้</b>และ<b>มีเลือดออกได้บ้าง</b> กินยาแก้ปวดได้ค่ะ” งดสวนล้างและใช้ผ้าอนามัยแบบแผ่น<br>'
'3. “<b>เลือดออกมาก มีไข้ ตกขาวกลิ่นเหม็น</b> หรือปวดท้องมากขึ้น ให้กลับมาหาหมอทันที”<br>'
'4. <b>นัดฟังผลชิ้นเนื้อ 1–2 สัปดาห์</b> ผลนี้กำหนดการรักษาขั้นต่อไป<br>'
'<b>เปิดให้ถาม แล้วขอการตัดสินใจ</b><br>'
'5. “มีอะไรอยากถามหมอไหมคะ” → “แล้ว<b>ยินยอมทำไหมคะ</b>”<br>'
'<b>เมื่อเธอตอบว่า “ไม่ทำค่ะ”</b><br>'
'6. ไม่เถียง ถามเหตุ: “<b>กังวลเรื่องไหนที่สุดคะ</b>” แล้วตอบตรงเรื่องนั้น<br>'
'• กลัวเจ็บ → “ครั้งนี้หลับก่อน ต่างจากคราวก่อนที่ตื่นอยู่ค่ะ”<br>'
'• กลัวเสียเยื่อพรหมจารี → “อาจมีรอยฉีกเล็ก ๆ จากการรักษา หมอบันทึกไว้เป็นหลักฐานให้”<br>'
'• “รอดูก่อนได้ไหม” → “<b>ถ้าเป็นมะเร็งระยะแรก รักษาตอนนี้มีโอกาสหายสูง รอแล้วอาจลาม</b> และไม่มีการตรวจอื่นแทนชิ้นเนื้อได้ค่ะ”<br>'
'7. เสนอให้ญาติมาฟังด้วย ให้เวลาคิด แล้ว<b>ถามซ้ำ</b><br>'
'8. ยินยอม → ให้<b>ทวนด้วยคำของเธอเอง</b>ว่าจะทำอะไร เพราะอะไร เสี่ยงอะไร แล้ว<b>เซ็นใบ informed consent</b> พร้อมพยาน นัดวันและพบวิสัญญี<br>'
'9. ยังไม่ยินยอม → <b>เคารพการตัดสินใจ</b> บันทึกว่าได้บอกผลของการไม่ทำ นัดคุยใหม่ใน 1 สัปดาห์ และบอกอาการที่ต้องมาก่อน',
'ผู้จดเล่าว่าส่วนใหญ่<b>จบที่คนไข้ไม่ยอม</b> และอาจารย์ถือว่าเป็นเพราะ counseling ยังไม่ดีพอ การปฏิเสธจึงเป็นบททดสอบ ไม่ใช่จุดจบ · คนที่ปฏิเสธมักมีเรื่องเดียวที่ค้างใจ ถามให้เจอแล้วตอบเรื่องนั้น ได้ผลกว่าพูดความเสี่ยงซ้ำ · <b>ถามว่ามีคำถามไหมเร็วเกินไปเสียครึ่งคะแนน</b> เพราะเธอจะถามเรื่องที่ยังไม่ได้พูด จึงควรพูดให้ครบก่อน · โน้มใจด้วยข้อเท็จจริงได้ แต่ห้ามขู่หรือเซ็นแทน ความยินยอมต้องมาจากความเข้าใจและสมัครใจ · ไข้กับตกขาวเหม็นบอก endometritis',
'ได้เต็ม = ดูแลหลังทำ + อาการที่ต้องกลับมา + เปิดให้ถาม + จัดการเมื่อปฏิเสธ + ให้เซ็น consent · ได้บางส่วน = ยอมรับคำปฏิเสธทันทีโดยไม่ถามเหตุ · ไม่ได้ = บังคับ ขู่ หรือบอกว่าไม่ทำก็ไม่เป็นไร',
[H('หลังทำ',40),P('ไม่ต้องหยุดงาน เว้นเลือดออกเยอะพัก 2–3 วัน','หยุดงาน|2–3 วัน','off work|rest'),P('ปวดท้องน้อยและเลือดออกได้บ้าง','ปวดท้องน้อย','cramp|spotting'),CR(P('กลับมาเมื่อเลือดออกมาก ไข้ ตกขาวเหม็น','ไข้.{0,20}ตกขาว|ตกขาว.{0,8}เหม็น','fever|heavy bleeding')),P('นัดฟังผลชิ้นเนื้อ','ฟังผล','follow.?up|result'),
H('ตอบข้อกังวลและขอความยินยอม',60),CR(P('เปิดให้ถาม','อยากถาม|มีคำถาม','question')),CR(P('ถามเหตุที่ปฏิเสธและตอบตรงเรื่อง','กังวลเรื่อง(ไหน|อะไร)|ถามเหตุ','concern|why')),P('บอกผลเสียของการไม่ทำ','รอ.{0,12}ลาม|รักษา(ได้)?ช้า','delay|progress'),P('ทวนความเข้าใจ','ทวน','teach.?back'),CR(P('ขอการตัดสินใจและเซ็นใบยินยอม','ยินยอม|เซ็น','consent'))],
gray='การดูแลตัวเองหลังการผ่าตัด · อาการหลังขูดมดลูก · มีอะไรจะสอบถามไหม · ถามคนไข้ว่าจะยินยอมการผ่าตัดไหม · ให้คนไข้เซ็นใบ Inform consent',key='ไม่ต้องหยุดงาน ยกเว้นเลือดออกเยอะหยุด 2–3 วัน · ปวดท้องน้อยและเลือดออกได้บ้าง · เลือดออกมาก ไข้ ตกขาวกลิ่นเหม็นให้กลับมา · มีอะไรจะสอบถามไหม · ถามว่ายินยอมไหม (คนไข้ไม่ยอม) · ให้เซ็น informed consent')]],
'หญิงโสด 35 ปี เยื่อบุโพรงมดลูกหนา 30 mm เก็บชิ้นเนื้อที่ห้องตรวจไม่ได้ งานเดียวของสถานีคือ<b>ให้ข้อมูลจนเธอยินยอมขูดมดลูก</b> ผู้จดเตือนสองเรื่อง คือ<b>อ่านโจทย์ยาวให้จบ</b> และคนไข้จำลองถูกสั่งให้ปฏิเสธ',
'เยื่อบุที่หนาถึง 30 mm แปลว่าถูกกระตุ้นให้โตนานโดยไม่ได้หลุดลอกพร้อมกัน สาเหตุที่พบบ่อยในวัยนี้คือไข่ไม่ตก มี estrogen แต่ขาด progesterone ชั้นบนที่เลือดเลี้ยงไม่ถึงจึงหลุดเป็นหย่อม เลือดเลยออกไม่เป็นรอบ ต่อมที่โตต่อเนื่องเป็นเดือนอาจเปลี่ยนเป็น hyperplasia แล้วกลายเป็นมะเร็งได้ <b>เครื่องอัลตราซาวด์วัดความหนาได้แต่มองไม่เห็นรูปร่างเซลล์</b> จึงเลี่ยงการเก็บชิ้นเนื้อไม่ได้ ส่วนวิธีเก็บเปลี่ยนจากห้องตรวจเป็นห้องผ่าตัดเพราะความเจ็บ ไม่ใช่เพราะโรครุนแรงขึ้น ประโยคนี้ควรพูดให้เธอได้ยิน เพราะคำว่าผ่าตัดทำให้คนตกใจ เหตุที่ลำดับการคุยมีผลต่อคะแนนก็มาจากธรรมชาติของการตัดสินใจ คนเราจะยอมรับความเสี่ยงเมื่อเห็นก่อนว่าจะได้อะไร จึงต้องพูด<b>ผลและเหตุผลก่อน</b> ตามด้วยวิธีและความเสี่ยง แล้วปิดด้วยการดูแลตัวเอง ถ้าเธอยังส่ายหน้า แปลว่ามีข้อหนึ่งที่เรายังไม่ได้ยิน · ไฟล์เขียนว่า <b>"ถ้าคนไข้ไม่ยอมแปลว่า counseling ยังไม่ดี"</b> และ <b>"ให้คนไข้เซ็นใบ Inform consent"</b>',
['<b>ซักประวัติยาวแบบสถานี history taking</b> — ที่ถูกคือถามโรคประจำตัว ยา และแพ้ยา ไม่เกินหนึ่งนาที แล้วเข้าเรื่องผลตรวจ เพราะโจทย์สั่งให้ขอความยินยอม',
'ถามซ้ำว่า <b>“แต่งงานหรือยัง เคยมีเพศสัมพันธ์ไหม”</b> — ที่ถูกคือแสดงว่าอ่านแฟ้มแล้ว การถามเรื่องนี้ซ้ำทำให้เธออึดอัดและไม่ได้คะแนน',
'พอเธอปฏิเสธก็<b>จบการคุยทันที</b> — ที่ถูกคือถามว่ากังวลเรื่องใด ตอบตรงนั้น แล้วถามใหม่ คนไข้จำลองเปลี่ยนใจได้เมื่อคำอธิบายตรงจุด',
'ขู่ว่า <b>“ไม่ทำก็ตายนะคะ”</b> — ที่ถูกคือบอกข้อเท็จจริงว่าการรู้ผลช้าทำให้รักษายากขึ้น การขู่ทำลายความไว้ใจและทำให้ความยินยอมไม่สมัครใจ',
'บอกความเสี่ยงเฉพาะ<b>วันผ่าตัด</b> — ที่ถูกคือพูดถึงระยะยาวด้วย คือพังผืดในโพรงมดลูกที่กระทบประจำเดือนและการมีบุตร เพราะเธออายุ 35 ปีและยังไม่เคยตั้งครรภ์'],
'อย่าเพิ่งถามว่า<b>“มีคำถามไหม”</b>จนกว่าจะพูดครบ เพราะหัวข้อที่เธอต้องเป็นคนถามได้คะแนนแค่ครึ่ง · จับเวลาให้ถึงใบยินยอม: เปิดและซัก 1 นาที ผลกับเหตุผล 1 นาที วิธีกับความเสี่ยง 1 นาที <b>ที่เหลือเป็นของข้อกังวล</b> · คำอังกฤษทุกคำต้องแปล',
['แกน: <b>ผล → เหตุผล → วิธี → ความเสี่ยง → ดูแลตัวเอง → ถาม → ยินยอม → เซ็น</b>',
'องค์ประกอบ informed consent: <b>ข้อมูลครบ เข้าใจ ตัดสินใจเองได้ สมัครใจ</b> และมีทางเลือกรวมถึงการไม่ทำ',
'อายุ &gt; 45 ปีเลือดออกผิดปกติ <b>เก็บชิ้นเนื้อทุกราย</b> · อายุน้อยกว่าเมื่ออ้วน PCOS หรือไม่ตอบสนองยา',
'ทางเลือกอื่นที่ได้ชิ้นเนื้อ: <b>hysteroscopy พร้อม biopsy</b> ในการดมยาครั้งเดียว เห็นติ่งเนื้อได้ด้วย',
'ตรวจก่อนทำ: UPT, CBC, กลุ่มเลือด · <b>สงสัยโรคเลือดให้ส่ง coagulation และ vWF</b>',
'ผลปกติหรือ hyperplasia ไม่มี atypia: คุมด้วย <b>progestin</b> และเก็บชิ้นเนื้อติดตาม',
'ผลเป็นมะเร็ง: ส่ง <b>gynecologic oncologist</b> คุยเรื่องเก็บมดลูกได้เฉพาะระยะแรกเกรดต่ำ'],
'<b>เห็นด้วยกับลำดับในคีย์ ความมั่นใจสูง</b> · สิ่งที่เว็บเพิ่มคือเรื่องเยื่อพรหมจารีและการเก็บสองตำแหน่ง · ต่างเล็กน้อย: อาจารย์ถือว่าไม่ยอม = ยังคุยไม่ดี แต่ในชีวิตจริง<b>ผู้ป่วยปฏิเสธได้แม้เราอธิบายครบ</b> ตอนสอบให้โน้มใจหนึ่งรอบด้วยเหตุผลก่อนเสมอ',
'<b>"ซักสอง บอกสอง เสี่ยงสอง"</b> = โรคกับยา · ผลกับเหตุ · สั้นกับยาว แล้ว <b>"ถามเหตุ–ขอเซ็น"</b>',
'RTCOG GY 65-025 ภาวะเลือดออกผิดปกติจากโพรงมดลูก (2565); ACOG Committee Opinion No. 819: Informed Consent and Shared Decision Making (2021); Williams Gynecology 4th ed. (2020)',
['กิน clopidogrel หลังใส่ขดลวดหัวใจ 2 เดือน → <b>ปรึกษาแพทย์หัวใจก่อน</b> ไม่ให้หยุดยาเอง',
'อายุ 15 ปี ต้องขูดมดลูกเพราะเลือดออกไม่หยุด → ขอ<b>ความยินยอมจากผู้ปกครองร่วมกับตัวเธอ</b>',
'หมดสติ เลือดออกมากจนช็อก ไม่มีญาติ → <b>รักษาฉุกเฉินได้</b>โดยแพทย์บันทึกเหตุผลไว้ในเวชระเบียน',
'หลังขูด 3 เดือน ประจำเดือนไม่มา UPT ลบ ปวดท้องเป็นรอบ → <b>สงสัย Asherman syndrome</b> ส่ง hysteroscopy'],
topic='advice',ex=1,page2='18',
sp='บทผู้ป่วยจำลอง (ท่าทีปฏิเสธมาจากไฟล์ รายละเอียด Claude แต่ง): อายุ 35 ปี พนักงานบัญชี โสด อยู่กับแม่ ไม่เคยมีเพศสัมพันธ์ ไม่เคยตั้งครรภ์ · เลือดออกไม่เป็นรอบ 2 เดือน บางวันเต็มแผ่น 3 แผ่น บางวันกะปริบกะปรอย ก่อนหน้านี้รอบห่าง 45–60 วัน · <b>ไม่มีโรคประจำตัว ไม่มีโรคเลือด</b> ไม่เคยเลือดออกง่าย · ไม่กินยาประจำ กิน <b>ibuprofen</b> เวลาปวดท้อง · ไม่แพ้ยา ไม่เคยผ่าตัดหรือดมยา · ไม่มีมะเร็งในครอบครัว · อยากมีลูกในอนาคตถ้าแต่งงาน<br>ท่าที: นั่งกอดอก ตอบสั้น เมื่อถูกถามว่ายินยอมไหมครั้งแรก ตอบ <b>“ไม่ทำค่ะ”</b> ทุกครั้ง<br>เหตุที่ปฏิเสธ (บอกเมื่อถูกถามว่ากังวลเรื่องไหน): กลัวเจ็บเหมือนครั้งก่อน และกลัวเยื่อพรหมจารีขาด แม่จะว่า<br>คำถามและคำตอบสั้น: “เป็นมะเร็งใช่ไหมคะ” → ยังไม่รู้ ต้องรอชิ้นเนื้อ · “กินยาแทนได้ไหม” → ยาคุมเลือดได้แต่ไม่บอกว่าเป็นโรคอะไร · “ต้องนอนโรงพยาบาลไหม” → มาเช้าเย็นกลับ · “ลางานกี่วัน” → ไม่ต้องหยุด เว้นเลือดออกมาก 2–3 วัน · “ขูดแล้วมีลูกได้ไหม” → ส่วนใหญ่ได้ พังผืดพบน้อย · “ถ้าไม่ทำล่ะคะ” → ไม่รู้สาเหตุ ถ้าเป็นมะเร็งจะรักษาช้า<br>ยินยอมและเซ็นเมื่อผู้สอบถามเหตุที่กลัว ตอบครบทั้งสองเรื่อง และบอกผลเสียของการไม่ทำ · ถ้าผู้สอบขู่หรือรีบให้เซ็น ให้ปฏิเสธต่อ')

m.Q('6',18,'Manikin — a 26-year-old primigravida who can no longer push effectively',
'An examiner is in the delivery room with a pelvic manikin and a fetal head. A 26-year-old woman, G1P0 at 39 weeks of gestation, has been pushing for 3 hours and is exhausted. The cervix is fully dilated, the membranes ruptured 5 hours ago with clear fluid, and the head is at station +3 in the occiput anterior position with no molding. The pelvis is clinically adequate and the estimated fetal weight is 3,100 g. The fetal heart rate is 144/min with moderate variability. She has agreed to vacuum extraction. She is already in the lithotomy position, and a bilateral pudendal nerve block has been given and is working. On the table are metal (Malmström) cups No. 3, 4 and 5 with a chain and disc, a short and a long rubber tube, a traction bar with a pin, a vacuum pump with its bottle, chlorhexidine cream, a urinary catheter, sterile drapes, episiotomy scissors and cord clamps. The examiner acts as your assistant.',
'Manikin: an exhausted 26-year-old G1P0, fully dilated, OA, station +3, pudendal block working. Metal vacuum cups are provided.',
'6. Vacuum extraction โดยให้มาถึงตรงคนไข้ขึ้นขาหยั่งและฉีด Pudendal nerve blockแล้ว [เน้นย้ำ 500 ล้านที ว่าอย่าลืมไปฝึกจับเวลาการร้อยโซ่ให้ดีควรจะทำได้ไม่เกิน30วิ]',
'<b>คีย์/บันทึกในไฟล์:</b> ไม่มีขั้นตอน มีแต่โจทย์กับคำเตือนให้ฝึกจับเวลาการร้อยโซ่ไม่เกิน 30 วินาที<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี (คำว่า “การร้อยโซ่” พิมพ์ตัวหนา)<br><b>ที่ปรับในเว็บ:</b> แต่งผู้คลอด ข้อบ่งชี้ ผลตรวจภายใน และรายการอุปกรณ์ให้เข้าเงื่อนไขครบ · จุดเริ่มสถานี (ขึ้นขาหยั่งและฉีด pudendal nerve block แล้ว) ตามไฟล์ · ใช้ถ้วยโลหะแบบมีโซ่ตามที่ไฟล์เล่า · ขั้นตอนยึด MDCU Clinical Task Assessment เรื่อง vacuum extraction · คะแนนรวมไว้ข้อเดียวเพราะไฟล์ถามข้อเดียว',
[[sub('Demonstrate the vacuum extraction from this point until the baby is born, and explain each step.',10,
'<b>ก่อนเริ่ม</b><br>'
'1. “สวัสดีครับ ผมเป็นแพทย์ที่จะช่วยคลอดนะครับ คุณแม่เบ่งมานาน ผมจะใช้<b>เครื่องดูดสุญญากาศช่วยดึงศีรษะน้อง</b> ต้องช่วยกันเบ่งตอนมดลูกบีบนะครับ หลังคลอดน้องจะมีรอยนูนที่ศีรษะ ยุบเองได้ครับ” ถามว่าชาดีแล้วและแพ้อะไรไหม<br>'
'2. ใส่หมวก mask ล้างมือ ชุดและถุงมือ sterile ทาน้ำยา ปูผ้า <b>สวนปัสสาวะ</b><br>'
'3. <b>PV ทวนเงื่อนไข</b> พูดออกมาทีละข้อ: เปิดหมด · น้ำแตกแล้ว · ศีรษะลงต่ำ +3 · ท่า OA · ไม่มี CPD · ทารกมีชีวิต · ให้ผู้ช่วย<b>ฟัง FHR</b><br>'
'<b>ต่อเครื่องมือ: ร้อยโซ่ภายใน 30 วินาที</b><br>'
'4. เลือกถ้วย<b>ใหญ่ที่สุดที่ใส่ได้ ปกติเบอร์ 5</b><br>'
'5. จับปลายโซ่ที่ติดแผ่นโลหะ <b>สอดจากในถ้วยออกทางรูท่อ</b> → ลอดสายยางสั้น → สวมสายสั้นกับถ้วย → ลอดโซ่เข้า <b>traction bar</b> แล้วสวมสายสั้นกับ bar<br>'
'6. <b>ดึงโซ่ให้ตึง แล้วเสียบหมุดล็อก</b> → ต่อสายยางยาวที่อีกด้านโดยเก็บปลายโซ่ที่เหลือไว้ในสาย ส่งปลายให้ผู้ช่วยต่อขวดสุญญากาศ<br>'
'7. <b>ทดสอบรอยรั่ว</b>: เปิดเครื่อง ให้ถ้วยดูดฝ่ามือ<br>'
'<b>วางถ้วย</b><br>'
'8. ทา Hibitane cream <b>เฉพาะด้านนอกถ้วย</b> · นิ้วชี้กับนิ้วกลางมือซ้ายกดฝีเย็บลง มือขวาถือถ้วย<b>ตะแคงแนวตั้ง</b>สอดเข้าไป แล้วพลิกให้แนบหนังศีรษะ<br>'
'9. วางที่ <b>flexion point</b>: คร่อม <b>sagittal suture</b> ให้อยู่กลางถ้วย ใกล้ occiput หน้าต่อ posterior fontanelle ไม่ทับ anterior fontanelle · <b>ปุ่มบนถ้วยหันไปทาง occiput</b> ไว้ดูการหมุน<br>'
'10. ใช้นิ้ว<b>กวาดรอบขอบถ้วย</b> “ไม่มีปากมดลูกหรือผนังช่องคลอดติดเข้ามาครับ”<br>'
'<b>ลดความดัน</b><br>'
'11. สั่งผู้ช่วย “เริ่ม <b>0.2 kg/cm<sup>2</sup></b> ครับ” เพิ่มครั้งละ 0.2 <b>ทุก 2 นาที จนถึง 0.8</b> รออีก 2 นาทีให้เกิด <b>chignon</b> เต็มถ้วย · กวาดขอบถ้วยซ้ำและฟัง FHR ทุกครั้งที่เพิ่ม<br>'
'<b>ดึง</b><br>'
'12. มือซ้ายอยู่ในช่องคลอด <b>นิ้วโป้งกดถ้วย นิ้วที่เหลือแตะหนังศีรษะ</b> มือขวาจับ traction bar รอมดลูกบีบ “เบ่งครับ” แล้วดึงด้วยแรงแขน <b>สายตั้งฉากกับถ้วยตลอด</b> ไม่บิด ไม่โยก ไม่ทิ้งน้ำหนักตัว<br>'
'13. ครั้งแรกคือ <b>test traction</b>: ศีรษะต้องลงตาม ถ้าไม่ลงให้หยุด · มดลูกคลายให้ผ่อนแรง ถือสายตึงไว้พอศีรษะไม่ถอย<br>'
'14. ทิศดึง: <b>ลงล่างก่อน</b> จน subocciput อยู่ใต้ symphysis แล้ว<b>ค่อย ๆ ยกขึ้น</b>ไปทางหน้าท้องแม่<br>'
'15. ฝีเย็บตุงและตึงมาก ตัด <b>mediolateral episiotomy</b> เมื่อจำเป็น จากนั้นมือซ้ายเปลี่ยนมา <b>save perineum</b><br>'
'<b>คลอดและหลังคลอด</b><br>'
'16. ทำคลอดศีรษะด้วย <b>modified Ritgen maneuver</b> · ศีรษะพ้นแล้ว “<b>ปิดเครื่องครับ</b>” รอถ้วยหลุดเอง ไม่งัด · เช็ดเมือก คลำสายสะดือพันคอ ทำคลอดไหล่และลำตัว<br>'
'17. ให้ <b>oxytocin 10 U IM</b> ตัดสายสะดือ ทำคลอดรก ตรวจปากมดลูก ช่องคลอด และ<b>หูรูดทวารหนัก</b> เย็บแผล<br>'
'18. ส่งทารกให้กุมารแพทย์ ดูหนังศีรษะหา <b>subgaleal hemorrhage</b> · วัด V/S เฝ้า PPH บันทึกเวลา จำนวนครั้งที่ดึงและหลุด<br>'
'<b>พูดเกณฑ์หยุด</b>: “ดึง 3 ครั้งไม่ลง ถ้วยหลุด 2–3 ครั้ง หรือเกินราว 20 นาที ผมจะ<b>หยุดแล้วผ่าคลอด</b>ครับ”',
'โซ่คือสิ่งที่รับแรงดึงจริง ส่วนสายยางแค่นำลมออก จึงต้อง<b>ดึงโซ่ให้ตึงก่อนล็อก</b> ถ้าหย่อน แรงไปลงที่สายยางแล้วหลุด · ความดัน 0.8 kg/cm<sup>2</sup> เท่ากับราว 590 mmHg ถ้วยเบอร์ 5 (กว้าง 5 cm พื้นที่ราว 19.6 cm<sup>2</sup>) จึงรับแรงได้ราว 15–16 kg · flexion point อยู่ราว 3 cm หน้าต่อ posterior fontanelle ดึงตรงนี้คางจะชิดอก วางค่อนไปข้างหน้าศีรษะจะเงยและถ้วยหลุด · ค่อย ๆ ลดความดันเป็นวิธีของถ้วยโลหะ ปัจจุบัน<b>ลดถึงระดับทำงานในครั้งเดียวก็ได้</b> ใช้เวลาสั้นกว่าและจำเป็นเมื่อ FHR ผิดปกติ · ไม่ตัดฝีเย็บเป็นประจำ เลือกตัดเมื่อจำเป็น',
'ได้เต็ม = ร้อยโซ่ถูกและทัน 30 วินาที + วางถ้วยถูกจุด + เช็กเนื้อเยื่อ + ดึงตามแรงบีบและตั้งฉาก + ปิดเครื่องหลังศีรษะคลอด · ได้บางส่วน = ทำได้แต่ไม่พูดเงื่อนไข ไม่ฟัง FHR หรือไม่บอกเกณฑ์หยุด · ไม่ได้ = ร้อยโซ่ไม่สำเร็จ ดึงขณะมดลูกคลาย หรือวางถ้วยทับ anterior fontanelle',
[H('เตรียมและทวนเงื่อนไข',20),P('อธิบายและขอให้ช่วยเบ่ง','สวัสดี|ช่วยกันเบ่ง|อธิบาย','explain'),P('สวนปัสสาวะ','สวนปัสสาวะ','catheter|bladder'),CR(P('PV ทวน: เปิดหมด น้ำแตก station ท่า ไม่มี CPD','เปิดหมด','fully dilat')),P('ฟัง FHR','ฟัง.{0,8}(FHR|หัวใจ)','\\bFHR|fetal heart'),
H('ต่อเครื่องมือ',25),P('เลือกถ้วยเบอร์ 5 หรือใหญ่สุดที่ใส่ได้','เบอร์ 5|ใหญ่ที่สุด','(no\\.?|size) ?5|largest'),CR(P('ร้อยโซ่ผ่านถ้วย สายสั้น และ traction bar','ร้อยโซ่|ลอดโซ่|โซ่.{0,60}ลอด','chain')),P('ดึงโซ่ตึงและเสียบหมุดล็อก','หมุด|โซ่ให้ตึง','\\bpin\\b|taut'),P('ทดสอบรอยรั่ว','รอยรั่ว','leak'),
H('วางถ้วยและลดความดัน',25),P('หล่อลื่นเฉพาะด้านนอก สอดแนวตั้ง','ด้านนอกถ้วย|แนวตั้ง','lubric|hibitane'),CR(P('วางที่ flexion point คร่อม sagittal suture ใกล้ occiput','ใกล้ occiput|คร่อม','flexion point|sagittal suture')),CR(P('กวาดขอบถ้วย ไม่มีเนื้อเยื่อแม่ติด','กวาดรอบ|ผนังช่องคลอดติด','maternal tissue|sweep')),P('ลดความดันทีละ 0.2 ทุก 2 นาทีถึง 0.8 kg/cm2','ทุก 2 นาที','0\\.8|500.{0,5}600'),
H('ดึงและทำคลอด',30),CR(P('ดึงพร้อมมดลูกบีบและแม่เบ่ง ตั้งฉากกับถ้วย','มดลูกบีบ.{0,120}ดึง|ตั้งฉาก','with contraction|perpendicular')),P('ดึงลงล่างแล้วยกขึ้นตามแนวช่องคลอด','ลงล่าง','downward|pelvic curve|axis'),P('Save perineum / episiotomy เมื่อจำเป็น','ฝีเย็บ','save perineum|episiotomy'),P('ปิดเครื่องหลังศีรษะคลอด','ปิดเครื่อง','release|off (the )?vacuum'),P('ตรวจทารกและแผล ป้องกัน PPH','ตรวจ.{0,40}หูรูด|กุมารแพทย์','subgaleal|oxytocin|sphincter'),CR(P('บอกเกณฑ์หยุด','จะหยุด|หยุดแล้วผ่าคลอด','abandon|stop.{0,30}(pull|pop)|cesarean'))],
gray='Vacuum extraction โดยให้มาถึงตรงคนไข้ขึ้นขาหยั่งและฉีด Pudendal nerve blockแล้ว',kimg=['kos66_67Y_1_6'])]],
'หุ่นเป็นหญิงครรภ์แรกที่เบ่งจนหมดแรง ศีรษะลงต่ำและท่าดี เริ่มสถานี<b>หลังขึ้นขาหยั่งและฉีดยาชาแล้ว</b> คะแนนจึงไปอยู่ที่การประกอบเครื่อง วางถ้วย และดึง ผู้จดย้ำหนักสุดเรื่อง<b>ร้อยโซ่ให้ทัน 30 วินาที</b>',
'ศีรษะผ่านเชิงกรานได้ง่ายที่สุดเมื่อคางชิดอก เพราะหันด้านแคบสุดลงมา ถ้วยที่อยู่ตรงจุดก้มทำหน้าที่เหมือนมือจับที่ดึงแล้วศีรษะก้มเอง แถมหมุนตามพื้นเชิงกรานได้เองด้วย <b>ตำแหน่งถ้วยจึงสำคัญกว่าแรงแขน</b> แรงที่พาเด็กออกมาจากสามแหล่งพร้อมกัน คือมดลูกบีบ แม่เบ่ง และเราดึง ถ้าดึงตอนมดลูกคลายก็เหลือแรงเดียว หนังศีรษะต้องรับเองทั้งหมด หลอดเลือดดำที่ทอดผ่านใต้ aponeurosis จึงขาดและเลือดซึมไปได้ทั้งศีรษะ สายที่เอียงทำให้ขอบถ้วยเผยอ ลมเข้า ถ้วยดีดหลุด ซึ่งเป็นจังหวะที่ทารกบาดเจ็บมากที่สุด ส่วนเหตุที่ค่อย ๆ ลดความดันกับถ้วยโลหะ คือให้หนังศีรษะค่อย ๆ บวมเข้าไปเต็มโพรงจนเกาะแน่น ทิศดึงที่ลงก่อนแล้วจึงขึ้นมาจาก<b>ช่องคลอดที่โค้งไปข้างหน้า</b> เธอเบ่งมา 3 ชั่วโมงโดยเด็กยังดีอยู่ จึงมีเวลาพอจะทำทีละขั้นให้ถูก การซ้อมร้อยโซ่ก็มีเหตุผลทางคลินิก วันที่หัวใจเด็กตกจริง เวลาที่เสียไปกับการประกอบเครื่องคือ<b>เวลาที่เด็กขาดออกซิเจน</b> · ไฟล์ไม่มีเฉลย มีแต่คำเตือนว่า <b>"อย่าลืมไปฝึกจับเวลาการร้อยโซ่ให้ดีควรจะทำได้ไม่เกิน30วิ"</b>',
['<b>ร้อยโซ่แล้วไม่ดึงให้ตึงก่อนเสียบหมุด</b> — ที่ถูกคือดึงจนแผ่นโลหะแนบก้นถ้วยแล้วจึงล็อก โซ่หย่อนทำให้ถ้วยแกว่งและแรงดึงไปไม่ถึงศีรษะ',
'<b>ทาครีมด้านในถ้วยหรือบนหนังศีรษะ</b> — ที่ถูกคือทาเฉพาะด้านนอก ด้านในต้องแห้งพอให้เกาะ ไม่เช่นนั้นถ้วยลื่นหลุดตั้งแต่ดึงครั้งแรก',
'<b>วางถ้วยตรงที่เห็นชัดที่สุด</b>ซึ่งมักเป็นกลางกระหม่อม — ที่ถูกคือสอดไปทางด้านหลังจนถึงใกล้ occiput โดยแนวรอยต่อกลางศีรษะผ่ากลางถ้วย',
'<b>ใช้น้ำหนักตัวโหนหรือโยกซ้ายขวา</b> — ที่ถูกคือออกแรงจากต้นแขน ดึงตรงแนวสาย พร้อมแรงเบ่งเท่านั้น',
'<b>ถ้วยหลุดแล้วรีบสวมใหม่ดึงแรงขึ้น</b> — ที่ถูกคือหยุดคิดก่อนว่าถ้วยผิดที่ มีเนื้อเยื่อคั่น หรือคับ ตรวจหนังศีรษะ แล้วนับครั้งที่หลุด'],
'โจทย์ให้เริ่มหลังฉีดยาชา อย่าเสียเวลาสาธิต pudendal block ซ้ำ แค่<b>ถามว่าชาแล้วหรือยัง</b> · แต่ห้ามข้ามการทวนเงื่อนไข เพราะอาจารย์จะรอฟัง · บนหุ่นไม่มีเวลารอ 2 นาทีจริง ให้<b>พูดตัวเลขความดันออกเสียง</b>แล้วไปต่อ · ตรวจขอบถ้วยสองรอบ คือก่อนและหลังเปิดเครื่อง',
['แกน: <b>ร้อยโซ่ → PV → วางใกล้ occiput → กวาดขอบ → ลดความดัน → ดึงตามแรงบีบ → ปิดเครื่อง</b>',
'ลำดับโซ่: <b>แผ่นโลหะ–ถ้วย–สายสั้น–คันดึง–หมุด–สายยาว–ขวด</b>',
'ข้อบ่งชี้: ระยะที่สองนาน · แม่หมดแรงหรือ<b>ห้ามเบ่งจากโรคหัวใจ/สมอง</b> · FHR ผิดปกติขณะศีรษะต่ำ',
'ห้าม: <b>&lt; 34 สัปดาห์ ท่าหน้าหรือก้น</b> สงสัยเลือดออกง่ายหรือกระดูกเปราะในทารก ผิดสัดส่วน',
'เลือกเครื่อง: vacuum <b>แม่ฉีกน้อยกว่า</b> แต่หนังศีรษะทารกช้ำกว่า · forceps เร็วและไม่ต้องรอแรงดูด',
'ก้อนที่ศีรษะ: caput บวมข้าม suture ยุบใน 2 วัน · <b>cephalohematoma ไม่ข้าม</b> · subgaleal ข้าม โตเร็ว ช็อกได้',
'หลังทำ: <b>antibiotic ครั้งเดียว</b> (amoxicillin-clavulanate IV) ลดการติดเชื้อของแม่'],
'ไฟล์<b>ไม่มีคีย์ขั้นตอน</b> เฉลยยึดแบบประเมินของ MDCU ความมั่นใจสูงเรื่องลำดับ · จุดที่ตำราต่างกันคือระยะวางถ้วย: MDCU ให้ขอบถ้วยห่าง posterior fontanelle ราว 2 cm ตำราให้<b>จุดกลางถ้วยอยู่ที่ 3 cm</b> ตอนสอบพูดว่าใกล้ occiput คร่อม sagittal suture ใช้ได้ทั้งสองแบบ',
'โซ่: <b>"ถ้วย–สั้น–คัน–หมุด–ยาว"</b> · ดึง: <b>"บีบ–เบ่ง–ดึง ฉากเสมอ"</b> · หยุด: สามดึง สามหลุด ยี่สิบนาที',
'MDCU Clinical Task Assessment 9 Vacuum Extraction; ACOG Practice Bulletin No. 219: Operative Vaginal Birth (2020); Williams Obstetrics 26th ed. (2022) บท Operative Vaginal Delivery',
['ทารก 32 สัปดาห์ เปิดหมด FHR ผิดปกติ ศีรษะ +3 → <b>ใช้ forceps ไม่ใช้ vacuum</b> โดยผู้ชำนาญ',
'FHR เหลือ 60 ค้าง ศีรษะ +3 มีแต่ถ้วยโลหะ → <b>ลดความดันถึงระดับทำงานเลย</b> ไม่รอทีละขั้น',
'หลังคลอด 2 ชม. ทารกซีด ศีรษะบวมนุ่มถึงหลังหู → <b>subgaleal hemorrhage</b> ให้สารน้ำและเลือดด่วน',
'ศีรษะ station 0 ท่า OT เบ่งมา 3 ชม. → <b>ไม่เหมาะกับ vacuum ของแพทย์ทั่วไป</b> ผ่าคลอดหรือส่งต่อทันที'],
topic='proc',ex=1,proc=1,flag='⚠ ไฟล์จดแค่ชื่อหัตถการและคำเตือนเรื่องร้อยโซ่ เว็บแต่งเคสและขั้นตอนทั้งหมด',
sp='จากไฟล์: เริ่มหลังขึ้นขาหยั่งและฉีด pudendal nerve block แล้ว · ผู้สอบต้องร้อยโซ่เอง ควรไม่เกิน 30 วินาที<br>Claude แต่ง: อุปกรณ์ = <b>หุ่นเชิงกรานพร้อมศีรษะทารก</b> ถ้วยโลหะเบอร์ 3, 4, 5 โซ่ติดแผ่นโลหะ สายยางสั้นและยาว traction bar พร้อมหมุด ขวดและเครื่องสุญญากาศ Hibitane cream สายสวนปัสสาวะ ผ้าปู กรรไกรตัดฝีเย็บ clamp สองตัว · วางชิ้นส่วนแยกกันทุกชิ้น<br>อาจารย์เล่นเป็นผู้ช่วย ต่อขวด เปิดและปิดเครื่อง ฟัง FHR <b>เมื่อถูกสั่งเท่านั้น</b><br>คำตอบเมื่อถูกถาม: ชาดีแล้ว ไม่แพ้ยา · PV เปิดหมด น้ำแตกใส OA +3 molding 0 เชิงกรานกว้างพอ · FHR 144/min และ 140/min หลังลดความดัน · มดลูกบีบทุก 2–3 นาที · เข็มความดันขึ้นตามที่สั่ง ไม่มีรอยรั่วถ้าต่อถูก · ดึงครั้งแรกศีรษะลงตาม คลอดในการดึงครั้งที่สาม<br>คำถามท้าย: “ถ้าดึงแล้วไม่ลงทำอย่างไร” → หยุดและผ่าคลอด ไม่เปลี่ยนไปใช้ forceps ต่อเป็นประจำ · “กลัวอะไรที่สุดในทารก” → subgaleal hemorrhage')
m.save()
