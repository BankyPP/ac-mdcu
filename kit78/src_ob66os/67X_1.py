from mlib import *
m=M('67X_1','osce','MDCU67','RoX','OALL')

ANC=('A 36-year-old woman, G3P1-1-0-1, is at 32 weeks of gestation by early ultrasound.<br>'
'<table><tr><th>Item</th><th>Record</th></tr>'
'<tr><td>Body</td><td>158 cm, 54 kg before pregnancy</td></tr>'
'<tr><td>Medical</td><td>Seizures since age 12; sodium valproate until 10 weeks, then levetiracetam. BP 148/94 and 150/92 before pregnancy, untreated</td></tr>'
'<tr><td>Past births</td><td>2020: spontaneous labor, 30 weeks, 1,300 g, died on day 4. 2023: forceps, 39 weeks, 3,300 g, anal sphincter torn and repaired</td></tr>'
'<tr><td>Blood (10 weeks)</td><td>Hb 11.4 g/dL, MCV 74 fL, Hb typing EA; husband MCV 65 fL, HbA<sub>2</sub> 5.8%. VDRL 1:16, TPHA reactive, no treatment recorded; HBsAg, HIV negative</td></tr>'
'<tr><td>Blood (28 weeks)</td><td>Hb 9.4 g/dL, ferritin 9 ng/mL; 75-g OGTT 84/148/126 mg/dL</td></tr>'
'<tr><td>Ultrasound</td><td>12 weeks: two fetuses, one placenta, thin membrane meeting it at a right angle. 22 weeks: normal anatomy, cervix 19 mm. 32 weeks: twin A breech, 1,850 g; twin B cephalic, 1,300 g (3rd percentile); deepest pockets 5 and 4 cm; normal cord Doppler</td></tr></table>'
'<table><tr><th>GA</th><th>Weight (kg)</th><th>BP</th><th>Urine protein</th><th>Fundus (cm)</th></tr>'
'<tr><td>10</td><td>55</td><td>146/92</td><td>negative</td><td>–</td></tr>'
'<tr><td>28</td><td>65</td><td>142/90</td><td>negative</td><td>32</td></tr>'
'<tr><td>32 (today)</td><td>67</td><td>168/112, then 166/110 after 15 min</td><td>3+</td><td>37</td></tr></table>'
'She feels well. Platelets, creatinine and AST are normal.')
m.Q('1',8,'Written case — an antenatal record of a 36-year-old woman at 32 weeks',ANC,ANC,
'1 identify risk',
'<b>คีย์/บันทึกในไฟล์:</b> ไม่มีเฉลย ไฟล์จดแค่ชื่อสถานี · หัวหน้าเขียนว่า "OSCE สูติ" และท้ายหน้าเขียนว่า "ปล. มีอาจารย์มาเฉลยตอนสอบเสร็จให้ ลองถามจากเพื่อนๆดูนะว่ามีใครจดไว้ไหม"<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> ไฟล์ไม่ได้แปะใบฝากครรภ์ ไม่บอกว่ามีความเสี่ยงอะไรหรือกี่ข้อ เว็บแต่งใบทั้งใบและกำหนดให้มี 15 ข้อ · คำถามภาษาอังกฤษและคะแนนเว็บแต่งเอง ให้ทุกข้อน้ำหนักใกล้เคียงกัน',
[[sub('List all the risk factors and problems in this antenatal record, using diagnostic terms.',10,
'<b>ตัวแม่ (4 ข้อ)</b><br>1. <b>Advanced maternal age</b> (36 ปี, ≥ 35)<br>2. <b>Epilepsy</b> (ตอนนี้ใช้ levetiracetam)<br>3. <b>First-trimester valproate exposure</b> (ได้ยาจนถึง 10 สัปดาห์ = teratogen)<br>4. <b>Chronic hypertension</b> (≥ 140/90 ตั้งแต่ก่อนท้องและที่ 10 สัปดาห์)<br>'
'<b>ประวัติครรภ์ (3 ข้อ)</b><br>5. <b>Previous spontaneous preterm birth</b> (30 สัปดาห์)<br>6. <b>Previous neonatal death</b> (เสียชีวิตวันที่ 4)<br>7. <b>Previous obstetric anal sphincter injury (OASIS)</b> หลังใช้ forceps<br>'
'<b>ผลเลือด (3 ข้อ)</b><br>8. <b>Syphilis</b> ยังไม่มีบันทึกการรักษา (VDRL 1:16 + TPHA reactive)<br>9. <b>Iron deficiency anemia</b> (Hb 9.4 g/dL, ferritin 9)<br>10. <b>Couple at risk of β-thalassemia/HbE</b> (แม่ HbE trait, สามี β-thalassemia trait) ทารกเสี่ยง 25%<br>'
'<b>Ultrasound (4 ข้อ)</b><br>11. <b>Monochorionic diamniotic (MCDA) twin pregnancy</b> (รกเดียว + T sign)<br>12. <b>Short cervix</b> (19 mm ที่ 22 สัปดาห์, ≤ 25)<br>13. <b>Breech presentation ของแฝดคนแรก</b><br>14. <b>Twin growth discordance with fetal growth restriction of twin B</b>: (1,850 − 1,300) ÷ 1,850 = 30%<br>'
'<b>วันนี้ (1 ข้อ)</b><br>15. <b>Superimposed preeclampsia with severe features</b> (168/112 และ 166/110 + protein 3+ เพิ่งเกิด) = <b>เรื่องที่ต้องจัดการทันที</b><br>'
'ค่าที่ปกติ ไม่ต้องเขียน: BMI 21.6, น้ำหนัก +13 kg, OGTT, HBsAg, HIV, น้ำคร่ำ, Doppler · ยอดมดลูก 37 cm สูงเพราะแฝด',
'ไล่ทีละแถวแล้ว<b>แปลค่าเป็นชื่อโรค</b> · ความดันสูงก่อน 20 สัปดาห์ = chronic hypertension แล้วมี proteinuria ใหม่หลัง 20 สัปดาห์ = superimposed · severe เพราะถึง <b>160/110</b> วัดซ้ำยังสูง ไม่ต้องรอ 4 ชั่วโมงและไม่ต้องมีอาการ · OGTT 75 g ใช้เส้น 92/180/153 เธอไม่ถึงสักค่า จึงไม่ใช่ GDM · MCV 74 มาจาก HbE trait ได้ แต่ ferritin &lt; 15 บอกว่า<b>ขาดเหล็กซ้อนอยู่จริง</b> · เยื่อบางชนรกเป็นมุมฉากคือ T sign = ใช้รกร่วมกัน · น้ำคร่ำ 5 และ 4 cm อยู่ในช่วงปกติทั้งคู่ จึงยังไม่ใช่ TTTS · VDRL บวกต้องมี treponemal test ยืนยัน ซึ่ง TPHA บวกแล้ว',
'ได้เต็ม = ครบ 15 ข้อเป็นชื่อการวินิจฉัย · ได้บางส่วน = เขียนค่าดิบ เช่น VDRL 1:16, CL 19 mm, BP 168/112 ได้ครึ่งหนึ่งของข้อนั้น · ไม่ได้ = ไม่เขียน หรือเขียนโรคที่ใบนี้ไม่มี เช่น GDM',
[H('ตัวแม่',25),P('Advanced maternal age','อายุมาก','advanced maternal age|elderly gravid'),P('Epilepsy','ลมชัก','epilep|seizure disorder'),P('First-trimester valproate exposure','ได้ยา.{0,20}ไตรมาสแรก','valpro|teratogen'),CR(P('Chronic hypertension','ความดัน(โลหิต)?สูงเรื้อรัง','chronic (hypertension|HT)|\\bCHT')),
H('ประวัติครรภ์',18),P('Previous preterm birth','เคยคลอดก่อนกำหนด','(previous|prior|history of).{0,15}preterm'),P('Previous neonatal death','ทารก.{0,12}เสียชีวิต','neonatal death'),P('Previous OASIS','หูรูด.{0,8}ฉีก','OASIS|sphincter|(third|fourth|3rd|4th).degree'),
H('ผลเลือด',20),P('Syphilis','ซิฟิลิส','syphilis'),P('Iron deficiency anemia','โลหิตจาง','an(a)?emia'),P('Couple at risk of β-thalassemia/HbE','คู่เสี่ยง','couple at risk|thal.{0,12}HbE|HbE trait'),
H('Ultrasound',25),CR(P('MCDA twin pregnancy','แฝด','MCDA|monochorionic|twin pregnancy')),P('Short cervix','ปากมดลูกสั้น','short cervix'),P('Breech of the first twin','ท่าก้น','breech|malpresentation'),P('Growth discordance / FGR of twin B','โตช้า|ขนาดต่างกัน','discordan|growth restriction|\\bFGR|\\bIUGR'),
H('วันนี้',12),CR(P('Superimposed preeclampsia with severe features','ครรภ์เป็นพิษ.{0,15}(ซ้อน|รุนแรง)','superimposed|severe pre-?eclampsia|pre-?eclampsia with severe'))],
gray='1 identify risk')]],
'หญิง 36 ปี ครรภ์แฝด 32 สัปดาห์ มีใบฝากครรภ์หนึ่งใบกับความเสี่ยง 15 ข้อ วัดว่า<b>เปลี่ยนค่าดิบเป็นชื่อโรค</b>ได้ครบใน 4 นาที และเห็นว่าแถวสุดท้ายคือ<b>เรื่องด่วนของวันนี้</b>',
'ใบนี้อ่านง่ายขึ้นเมื่อมองเป็นสามเส้นเรื่อง เส้นแรกคือ<b>หลอดเลือด</b> แม่ความดันสูงมาก่อน ผนังหลอดเลือดแข็งและปรับตัวรับรกได้ไม่ดี ครรภ์แฝดเพิ่มเนื้อรกเป็นเท่าตัว สารจากรกที่ทำร้ายผนังหลอดเลือดจึงมากตาม เมื่อสองอย่างมาเจอกัน preeclampsia ที่ซ้อนขึ้นมาจึงเกิดเร็วและแรง เส้นที่สองคือ<b>การใช้รกร่วมกัน</b> แฝดสองคนแบ่งพื้นที่รกไม่เท่ากัน คนที่ได้น้อยโตช้า และหลอดเลือดที่เชื่อมถึงกันทำให้เรื่องของคนหนึ่งกระทบอีกคนได้ทันที จึงต้องรู้ชนิดรกตั้งแต่ไตรมาสแรก เส้นที่สามคือ<b>การคลอดก่อนเวลา</b> เคยคลอด 30 สัปดาห์ มดลูกยืดเกิน และปากมดลูกสั้น ทั้งสามข้อชี้ทางเดียวกัน ถ้าต้องคลอดในสัปดาห์นี้เพราะความดัน ทารกทั้งสองจะเป็นทารกก่อนกำหนดที่ต้องมีทีมเด็กสองชุดรอรับ เรื่องที่เหลือเป็นงานที่ตกค้าง เช่น ผลซิฟิลิสตั้งแต่ 10 สัปดาห์ที่ยังไม่มีใครรักษา เชื้อผ่านรกได้ทุกอายุครรภ์และทารกรับเชื้อไปแล้วหลายเดือน หรือคู่เสี่ยงที่พลาดช่วงตรวจวินิจฉัยทารก การเขียนเป็นชื่อโรคจึง<b>ทำให้ทีมเห็นทั้งเรื่องด่วนและเรื่องค้าง</b>ในหน้าเดียว · <b>ไฟล์ไม่มีเฉลย</b> จดไว้เพียง <b>"identify risk"</b>',
['เขียน <b>gestational hypertension</b> — จะถูกถ้าเป็นหญิงที่ความดัน<b>เพิ่งสูงหลัง 20 สัปดาห์และไม่มีโปรตีน</b> แต่เธอสูงมาตั้งแต่ก่อนท้อง',
'เขียน <b>twin–twin transfusion syndrome</b> เพราะแฝดขนาดต่างกัน — จะถูกถ้าเป็น MCDA ที่<b>ถุงหนึ่งน้ำน้อย ≤ 2 cm อีกถุงน้ำมาก ≥ 8 cm</b>',
'เขียน <b>dichorionic twins</b> — จะถูกถ้าเป็นแฝดที่เห็น<b>เนื้อรกแทรกโคนเยื่อเป็นสามเหลี่ยม</b> (lambda sign) หรือมีรกสองอันแยกกัน',
'เขียน <b>β-thalassemia trait</b> ให้แม่ — จะถูกถ้าเป็นหญิงที่ <b>HbA<sub>2</sub> &gt; 3.5%</b> แบบสามี ส่วน typing ของเธอเป็น EA คือพาหะ HbE',
'เขียน <b>biologic false positive VDRL</b> — จะถูกถ้าเป็นหญิงที่ VDRL บวกไทเทอร์ต่ำแต่ <b>TPHA ไม่ทำปฏิกิริยา</b> เช่น คนเป็น SLE'],
'สามข้อที่<b>ต้องคำนวณหรือจับคู่เอง</b>คือ น้ำหนักแฝดที่ต่างกัน 30% คู่เสี่ยงที่ต้องอ่านผลสามีด้วย และ valproate ที่หยุดไปแล้วแต่ผ่านช่วงสร้างอวัยวะไปแล้ว · ยอดมดลูก 37 cm กับน้ำหนักที่เพิ่ม 13 kg <b>ไม่ใช่ความผิดปกติใหม่</b> เพราะเป็นครรภ์แฝด เขียนไปก็เสียเวลา · โรคลมชักกับความดันสูงอยู่ในใบเดียวกัน ให้เขียนแยก อย่ารวบเป็น eclampsia เพราะ<b>ยังไม่ได้ชักในครรภ์นี้</b>',
['แกน: ไล่ <b>อายุ → โรคและยา → ครรภ์ก่อน → เลือดแม่และสามี → ultrasound → ตารางความดัน</b>',
'เรื่องด่วน: <b>admit, MgSO<sub>4</sub>, ลดความดันภายใน 1 ชั่วโมง</b> และ steroid · คลอดเมื่อแม่คงที่และถึง 34 สัปดาห์ หรือเร็วกว่านั้นถ้าแย่ลง',
'ทางคลอด: แฝดคนแรกไม่ใช่ท่าหัว → <b>cesarean section</b> ซึ่งเลี่ยงหูรูดฉีกซ้ำได้ด้วย',
'ซิฟิลิสไม่รู้ระยะเวลา: <b>benzathine penicillin 2.4 ล้านยูนิต IM สัปดาห์ละครั้ง 3 ครั้ง</b> รักษาสามี และตรวจทารก',
'MCDA: ultrasound <b>ทุก 2 สัปดาห์ตั้งแต่ 16 สัปดาห์</b> ดูน้ำคร่ำ กระเพาะปัสสาวะ และการเติบโต',
'ครรภ์หน้า: <b>เปลี่ยนยากันชักและเริ่ม folic acid ก่อนท้อง</b> ส่วน aspirin เริ่มก่อน 16 สัปดาห์',
'ซีดและคู่เสี่ยง: <b>ให้เหล็ก 200 mg/วัน</b>ได้แม้เป็นพาหะ HbE · เกิน 32 สัปดาห์แล้ว จึงวางแผน<b>ตรวจเลือดทารกทั้งสองหลังคลอด</b>'],
'<b>ไฟล์ไม่มีเฉลย</b> ใบนี้เว็บแต่งทั้งใบ ของจริงน่าจะเป็นปัญหาคนละชุด · มั่นใจสูงว่าค่าแต่ละค่าแปลถูก เพราะใช้เกณฑ์ RTCOG/ACOG · ข้อ valproate กับ neonatal death บางคนรวมกับข้ออื่น ตอนสอบ<b>แยกเขียนเป็นคนละข้อ</b> เขียนเกินมักไม่โดนหัก แต่ขาดเสียคะแนน',
'<b>"แก่ ชัก ยา ดัน"</b> → <b>"ก่อนกำหนด ตาย ฉีก"</b> → <b>"ซิฟ ซีด คู่เสี่ยง"</b> → <b>"แฝด สั้น ก้น เล็ก"</b> → ดันพุ่งวันนี้',
'แนวทาง RTCOG OB 66-029 การดูแลฝากครรภ์ (2566), OB 63-021 ความดันโลหิตสูงในครรภ์ (2563 · มี OB 69-046 แล้ว ยังไม่ได้อ่าน) และ OB 68-039 โลหิตจาง (2568); Williams Obstetrics 26th ed. (2022)',
['ใบเดียวกันแต่เธอชักเกร็งกระตุกตอนรอตรวจ → <b>รักษาแบบ eclampsia ก่อน</b> ให้ MgSO<sub>4</sub> ไม่โทษลมชักเดิม',
'Twin A น้ำคร่ำ 1 cm ไม่เห็นกระเพาะปัสสาวะ twin B 10 cm ที่ 20 สัปดาห์ → <b>TTTS</b> ส่งศูนย์ที่ทำ fetoscopic laser ได้',
'สามี Hb typing และ MCV ปกติ → <b>ไม่ใช่คู่เสี่ยง</b> เหลือแค่แม่เป็นพาหะ HbE ให้คำแนะนำตามปกติ',
'ความดัน 146/92 คงที่ โปรตีนลบ ผลเลือดปกติ → <b>chronic hypertension</b> อย่างเดียว เฝ้าความดันและการเติบโตของทารก'],
topic='case',long=True,flag='⚠ ไฟล์จดแค่ชื่อสถานี "identify risk" เว็บแต่งใบฝากครรภ์และความเสี่ยงทั้ง 15 ข้อ')

m.Q('2',8,'Electronic fetal monitoring — a primigravida 20 minutes after an epidural',
'A 28-year-old woman, G1P0 at 39 weeks of gestation with a normal antenatal course, is in spontaneous active labor. Her cervix is 6 cm dilated, the head is at station 0, and the membranes ruptured 2 hours ago with clear fluid. Epidural analgesia was started 20 minutes ago, and she is now comfortable and lying on her back. Before the epidural her BP was 122/76 mmHg and the fetal heart rate tracing was normal. Now BP is 84/48 mmHg, PR 108/min, BT 36.9 °C and SpO<sub>2</sub> 98%. She has received no oxytocin, and she has no vaginal bleeding or pain between contractions. A 20-minute strip from external electronic fetal monitoring is described.',
'A 28-year-old G1P0 at 39 weeks, 6 cm, had an epidural 20 min ago. BP fell from 122/76 to 84/48. Her EFM strip is described.',
'2 อ่าน EFM',
'<b>คีย์/บันทึกในไฟล์:</b> ไม่มีเฉลย ไฟล์จดแค่ชื่อสถานี<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี และไฟล์ไม่ได้แปะแถบ EFM<br><b>ที่ปรับในเว็บ:</b> ไฟล์ไม่บอกว่าแถบเป็นแบบไหน เว็บเลือกแบบที่สอนบ่อยและยังไม่มีใน OSCE ชุดใกล้กัน แล้วแต่งประวัติ สัญญาณชีพ และคำบรรยายแถบทั้งหมด · ข้อย่อยที่สามเรื่องการแก้ไขเป็นส่วนที่เว็บเพิ่ม ไฟล์เขียนแค่ "อ่าน" · คะแนนเว็บแบ่ง 5 / 2 / 3',
[[sub('Describe this fetal heart rate tracing systematically.',5,
'1. <b>ชนิดและคุณภาพ</b>: external EFM ระยะคลอด ยาว 20 นาที ความเร็วกระดาษ 1 cm/min เส้นต่อเนื่อง อ่านได้<br>'
'2. <b>Uterine contraction</b>: 8 ครั้งใน 20 นาที = 4 ครั้ง/10 นาที นานราว 60 วินาที คลายตัวเต็มที่ <b>ไม่มี tachysystole</b><br>'
'3. <b>Baseline FHR 135 bpm</b> = ปกติ (110–160)<br>'
'4. <b>Variability 8–12 bpm = moderate</b><br>'
'5. <b>Acceleration</b>: ไม่มี<br>'
'6. <b>Deceleration: late decelerations</b> ค่อย ๆ ลง ใช้ราว 40 วินาทีถึงจุดต่ำสุด เหลือ 110–115 bpm (ลึก 20–25) <b>จุดต่ำสุดตามหลังยอด contraction ราว 30 วินาที</b> และกลับถึง baseline หลังมดลูกคลายแล้ว รูปร่างเหมือนกันทุกครั้ง · เกิด 6 จาก 8 ครั้ง = 75% = <b>recurrent</b><br>'
'<b>สรุป: recurrent late decelerations with moderate variability</b>',
'แยกชนิดด้วยสองคำถาม · <b>ลงช้าหรือเร็ว</b>: ตั้งแต่เริ่มลงถึงต่ำสุด ≥ 30 วินาที = early หรือ late น้อยกว่านั้น = variable · <b>ต่ำสุดเมื่อไร</b>: ตรงยอด contraction = early เลยยอดไป = late · นับสัดส่วนเสมอ เพราะ <b>≥ 50% ของ contraction ในช่วง 20 นาที</b>จึงเรียก recurrent ซึ่งใช้ตัดสินกลุ่ม · late มักตื้นเพียง 10–30 bpm จึงถูกมองข้ามง่าย ความตื้นไม่ได้แปลว่าไม่อันตราย · ไม่มี acceleration ในระยะคลอดไม่นับเป็นความผิดปกติด้วยตัวเอง (RTCOG OB 63-025)',
'ได้เต็ม = contraction + baseline + variability + acceleration + late deceleration พร้อมเวลาเทียบยอดและสัดส่วน · ได้บางส่วน = ตอบ late deceleration คำเดียว หรือบรรยายครบแต่ไม่ให้ชื่อ · ไม่ได้ = อ่านเป็น early หรือ variable deceleration',
[P('Contraction 4 ครั้ง/10 นาที ไม่มี tachysystole','หดรัดตัว','contraction|tachysystole'),P('Baseline 135 ปกติ','เส้นฐาน','baseline'),CR(P('Moderate variability','แปรปรวนปานกลาง','moderate|variability')),P('บอกเรื่อง acceleration','ไม่มี accel','accel'),CR(P('Late deceleration','ตามหลังยอด|ช้ากว่ายอด','late decel')),P('เหตุผล: ลงช้า จุดต่ำสุดหลังยอด contraction','จุดต่ำสุด|ค่อย ๆ ลง','gradual|nadir'),P('Recurrent (≥ 50%)','75%|6 จาก 8','recurrent')],
gray='อ่าน EFM'),
sub('To which fetal heart rate category does this tracing belong, and what is your reasoning?',2,
'<b>Category II (indeterminate)</b><br>• <b>ไม่ใช่ Category I</b> เพราะมี late decelerations<br>• <b>ไม่ใช่ Category III</b> เพราะ variability ยัง moderate · Category III ต้องมี <b>absent variability</b> ร่วมกับ recurrent late, recurrent variable หรือ bradycardia หรือเป็น sinusoidal<br>• แปลว่า <b>non-reassuring</b>: เลือดไปรกลดลง แต่ตอนนี้ทารกยังไม่น่าเป็นกรด จึงมีเวลาแก้เหตุก่อน',
'Variability ที่ยังดีแปลว่าสมองส่วนคุมหัวใจของทารกยังได้ออกซิเจนพอ เป็น<b>ตัวบอกว่าขณะนั้นไม่น่ามี acidemia</b> ได้น้ำหนักเท่ากับการเห็น acceleration · ระบบสามกลุ่มเปลี่ยนได้ตลอดเวลา แถบเดียวกันอาจกลายเป็น Category I หลังแก้ความดัน หรือเป็น Category III เมื่อ variability หายไป จึงต้อง<b>ประเมินซ้ำ ไม่ใช่ตัดสินครั้งเดียว</b> · เกณฑ์ตรงกันทั้ง RTCOG 2563 และ ACOG CPG 10 (2025)',
'ได้เต็ม = Category II พร้อมเหตุผลเรื่อง variability · ได้บางส่วน = Category II แต่ไม่มีเหตุผล หรือบอกแค่ non-reassuring · ไม่ได้ = Category I หรือ Category III',
[CR(P('Category II','กลุ่ม(ที่)? ?2','cat(egory)?\\.? ?(II|2)\\b')),P('ไม่ใช่ III เพราะ variability ยังปกติ','variability ยัง','moderate|absent'),P('Non-reassuring','ไม่น่าไว้วางใจ','non-?reassuring|indeterminate')],
gray='อ่าน EFM'),
sub('What would you do now to correct the cause of this pattern?',3,
'<b>เหตุ: แม่ความดันตกหลัง epidural + นอนหงาย</b> → เลือดไปรกไม่พอ (uteroplacental insufficiency)<br>'
'<b>ทำพร้อมกันทันที</b><br>1. “คุณแม่คะ ความดันต่ำลงหลังฉีดยา หมอขอให้<b>นอนตะแคงซ้าย</b>นะคะ หัวใจลูกช้าลงเป็นช่วง ๆ กำลังแก้ให้ค่ะ”<br>2. <b>RLS 500–1,000 mL IV bolus</b><br>3. เรียกวิสัญญี <b>ลดหรือหยุดยา epidural</b> และให้ <b>ephedrine หรือ phenylephrine IV</b> เมื่อความดันไม่ขึ้นเร็ว<br>4. วัด BP ทุก 2–5 นาทีจนคงที่ ดูระดับชาและการหายใจ<br>5. <b>PV</b>: ปากมดลูก station คลำหา cord prolapse และดูเลือดออก<br>6. Continuous EFM แจ้งอาจารย์แพทย์และกุมารแพทย์<br>'
'<b>ประเมินซ้ำ</b><br>7. ความดันขึ้นและ late หายไป → <b>คลอดทางช่องคลอดต่อ</b><br>8. ไม่ดีขึ้น → <b>fetal scalp stimulation</b> หาเหตุอื่น · variability หายหรือ bradycardia = Category III → คลอดทางที่เร็วที่สุด ซึ่งที่ 6 cm คือ <b>cesarean section</b><br>'
'O<sub>2</sub>: RTCOG 2563 ยังรวมไว้ ACOG 2025 ไม่ให้เป็นประจำ เธอ SpO<sub>2</sub> 98% จึงไม่จำเป็น',
'Epidural กั้น sympathetic หลอดเลือดขาขยาย เลือดค้างที่ขา ท่านอนหงายให้มดลูก<b>ทับ inferior vena cava</b> ซ้ำ เลือดกลับหัวใจจึงลดสองทาง · หลอดเลือดรกปรับตัวเองไม่ได้ เลือดที่ไปหาลูกจึงลดตามความดันแม่ตรง ๆ <b>แก้แม่ก่อนจึงเท่ากับแก้ลูก</b> · เธอไม่ได้ oxytocin จึงไม่มียาให้หยุด และ contraction ไม่ถี่เกิน จึงไม่ต้องใช้ terbutaline · Terbutaline ยังทำให้ความดันตกลงอีก · การผ่าคลอดทันทีทั้งที่ยังไม่แก้ความดันเพิ่มความเสี่ยงให้แม่โดยไม่จำเป็น',
'ได้เต็ม = บอกเหตุว่าความดันตก + ตะแคง + IV fluid + vasopressor + ประเมินซ้ำพร้อมเกณฑ์ผ่าคลอด · ได้บางส่วน = ตอบ intrauterine resuscitation กว้าง ๆ โดยไม่แก้ความดัน · ไม่ได้ = ผ่าคลอดทันที หรือเฝ้าดูเฉย ๆ',
[CR(P('เหตุคือแม่ความดันตกหลัง epidural','ความดัน(ตก|ต่ำ)','hypotension')),CR(P('นอนตะแคง','ตะแคง','left lateral|lateral')),CR(P('IV fluid bolus','สารน้ำ|น้ำเกลือ','\\bRLS|bolus|hydrat')),P('Ephedrine หรือ phenylephrine','ยาเพิ่มความดัน','ephedrine|phenylephrine|vasopressor'),P('ตามวิสัญญี ลดยา epidural','วิสัญญี','anesth'),P('PV หา cord prolapse','ตรวจภายใน','\\bPV\\b|cord'),P('ประเมินซ้ำ และผ่าคลอดเมื่อเป็น Category III','ประเมินซ้ำ|ผ่าคลอด','cesarean|reassess')],
gray='(เว็บเพิ่ม ไฟล์เขียนแค่ "อ่าน EFM")')]],
'ครรภ์แรก 39 สัปดาห์ เพิ่งได้ epidural แล้วความดันตก มีแถบ EFM ให้อ่าน จุดตัดสินคือ<b>จุดต่ำสุดของหัวใจทารกมาหลังยอด contraction</b> และ <b>variability ยังดี</b> จึงเป็น Category II ที่ยังแก้ได้',
'ทุกครั้งที่มดลูกบีบ เลือดที่วิ่งเข้ารกจะหยุดชั่วครู่ ทารกปกติใช้ออกซิเจนที่ค้างในรกไปได้จนมดลูกคลาย เหมือนกลั้นหายใจสั้น ๆ เมื่อแม่ความดันตก ถังสำรองนี้เติมไม่เต็มตั้งแต่ก่อนบีบ ออกซิเจนจึงหมดกลางทาง ตัวรับที่หลอดเลือดใหญ่ของทารกรับรู้ว่าออกซิเจนต่ำ สั่งหลอดเลือดส่วนปลายหด ความดันทารกขึ้น แล้ว vagus จึงกดหัวใจให้ช้าลง <b>ลำดับหลายขั้นนี้กินเวลา</b> เส้นกราฟจึงลาดและมาช้ากว่ายอดทุกครั้งเท่า ๆ กัน ต่างจากสายสะดือถูกหนีบที่ความดันทารกพุ่งทันทีจนเส้นดิ่ง ส่วนศีรษะถูกกดเป็น reflex ตรง จึงเกิดพร้อมแรงบีบ เมื่อขาดออกซิเจนนานขึ้น กล้ามเนื้อหัวใจและสมองเริ่มเป็นกรด รอยหยักบนเส้นจะจางลงก่อน แล้วจึงเรียบ ดังนั้น <b>late บอกว่ามีปัญหา ส่วน variability บอกว่าเหลือเวลาเท่าไร</b> ทารกครบกำหนดที่โตดีมีสำรองมาก จึงทนได้นานกว่าทารกโตช้าหรือแม่ครรภ์เป็นพิษ ซึ่งแถบอาจเปลี่ยนเป็นเส้นเรียบได้ในเวลาไม่นาน ในรายนี้เหตุเพิ่งเริ่ม 20 นาทีและกลับได้ การแก้ความดันแม่จึงได้ผลเร็วกว่าการผ่าตัด · <b>ไฟล์ไม่มีเฉลย</b> และไม่มีภาพ จดไว้เพียง <b>"อ่าน EFM"</b>',
['ตอบ <b>early deceleration</b> — จะถูกถ้าเป็นเส้นที่ลาดลงเหมือนกัน แต่<b>ต่ำสุดตรงยอด contraction พอดี</b> มักเห็นตอนเปิดมากและศีรษะลงต่ำ ไม่ต้องรักษา',
'ตอบ <b>variable deceleration</b> — จะถูกถ้าเป็นเส้นที่<b>ดิ่งถึงจุดต่ำสุดใน &lt; 30 วินาที</b> รูปตัว V หรือ U ไม่ซ้ำกัน พบหลังน้ำเดินหรือน้ำคร่ำน้อย',
'ตอบ <b>Category III</b> แล้วผ่าคลอดทันที — จะถูกถ้าเป็นแถบเดียวกันที่<b>เส้นระหว่าง contraction เรียบสนิท</b> และแก้แล้วไม่ฟื้น',
'ให้ <b>terbutaline</b> — จะถูกถ้าเป็นหญิงที่มดลูกบีบ<b>เกิน 5 ครั้งใน 10 นาที</b>หลังหยุด oxytocin แล้ว ของเธอ 4 ครั้งและความดันต่ำอยู่',
'ตอบ <b>prolonged deceleration</b> — จะถูกถ้าเป็นเส้นที่ตกครั้งเดียวแล้ว<b>ค้างนาน 2 ถึง &lt; 10 นาที</b> ซึ่งพบหลัง epidural ได้เช่นกัน แต่ของเธอกลับขึ้นทุกครั้งหลังมดลูกคลาย'],
'อย่าเริ่มที่ชื่อ deceleration แล้วหยุด คะแนนส่วนใหญ่อยู่ที่<b>ไล่ครบทุกหัวข้อพร้อมตัวเลข</b> · แถบที่ฝึกอ่านมักเป็น late กับเส้นเรียบ จนจำว่า <b>late = Category III</b> ทั้งที่ต้องดู variability คู่กันเสมอ · สัญญาณชีพในเนื้อเรื่องไม่ได้ใส่มาประดับ เหตุของ late มักซ่อนอยู่ตรงนั้น',
['แกน: <b>ลาดลง + ต่ำสุดหลังยอด = late = เลือดไปรกไม่พอ</b> แล้วดู variability เพื่อจัดกลุ่ม',
'ลำดับบรรยาย: <b>contraction → baseline → variability → accel → decel → category</b>',
'Variability: absent เรียบ · minimal ≤ 5 · <b>moderate 6–25</b> · marked &gt; 25 bpm',
'เหตุของ late ฝั่งแม่: <b>ความดันตก ช็อก ซีดมาก</b> · ฝั่งมดลูก: tachysystole · ฝั่งรก: preeclampsia, abruption, FGR, เกินกำหนด',
'Tachysystole: หยุด oxytocin แล้วจึงให้ <b>terbutaline 0.25 mg SC</b>',
'Scalp stimulation ได้ acceleration = <b>ไม่น่าเป็นกรดขณะนั้น</b> · ไม่ได้ ไม่ได้แปลว่าเป็นกรดเสมอ',
'กันความดันตกหลัง epidural: <b>ไม่นอนหงายราบ</b> ให้สารน้ำ วัดความดันถี่ช่วงแรก'],
'<b>ไฟล์ไม่มีเฉลยและไม่มีรูป</b> ข้อสอบจริงอาจเป็นแถบแบบอื่น เว็บเลือก late deceleration มาฝึก · สำหรับแถบที่บรรยายไว้ <b>ความมั่นใจสูง</b>ว่าเป็น Category II · เรื่อง O<sub>2</sub> แนวทางไทยกับ ACOG ขัดกัน ตอนสอบเขียนว่าให้เมื่อแม่ SpO<sub>2</sub> ต่ำ',
'<b>"Early ตรงยอด · Late เลยยอด · Variable ดิ่ง"</b> และ <b>"หยักยังอยู่ = ยังมีเวลา"</b>',
'RTCOG OB 63-025 การเฝ้าระวังทารกในครรภ์ระยะคลอด (2563); ACOG Clinical Practice Guideline No. 10: Intrapartum Fetal Heart Rate Monitoring (2025); Williams Obstetrics 26th ed. (2022)',
['แก้ความดันเป็น 118/70 แล้ว late หาย variability 10 bpm → <b>คลอดทางช่องคลอดต่อ</b> เฝ้า EFM ต่อเนื่อง',
'Late ซ้ำ ปวดท้องตลอดเวลา มดลูกแข็ง เลือดคล้ำออก → <b>placental abruption</b> ให้สารน้ำ จองเลือด คลอดเร็วที่สุด',
'Late ทุกครั้งและเส้นเรียบ 30 นาทีหลังแก้ครบ → <b>Category III</b> ผ่าคลอดฉุกเฉินที่ 6 cm',
'เปิดหมด ศีรษะ +3 แล้วเป็น Category III → <b>vacuum หรือ forceps extraction</b> เร็วกว่าผ่า'],
topic='efm',flag='⚠ ไฟล์จดแค่ "อ่าน EFM" ไม่มีรูป เว็บแต่งเคส แถบ EFM และข้อย่อยเรื่องการแก้ไขเอง',
imgAlt='แถบ external EFM ยาว 20 นาที พิมพ์กำกับความเร็วกระดาษ 1 cm/min · <b>เส้นล่าง (มดลูก)</b>: มีโหนก 8 ลูก ห่างกันราว 2 นาทีครึ่ง กว้างลูกละราว 1 นาที ระหว่างลูกกลับถึงเส้นพื้น · <b>เส้นบน (หัวใจทารก)</b>: ช่วงก่อนเริ่มโหนกแต่ละลูกอยู่ราว 135 ครั้ง/นาที มีรอยหยักขึ้นลง 8–12 ครั้ง/นาที ไม่มีช่วงพุ่งขึ้นเกิน 15 · โหนก 6 ใน 8 ลูกมีเส้นบนโค้งลาดลง เริ่มหลังโหนกเริ่มไปแล้วราว 20 วินาที ใช้เวลาราว 40 วินาทีจึงถึงจุดต่ำสุดที่ 110–115 ซึ่งอยู่ถัดจากยอดโหนกไปราว 30 วินาที แล้วโค้งกลับมาที่ 135 หลังโหนกหมดไปแล้ว · ทั้ง 6 ครั้งหน้าตาเหมือนกัน',
imgNeed='electronic fetal monitoring strip with recurrent late decelerations and moderate variability, baseline 135 bpm')

LR=('A 33-year-old woman, G3P2-0-0-2 at 39 weeks of gestation, is in spontaneous labor with a single fetus in cephalic presentation. Both children were born vaginally, weighing 2,900 and 3,100 g. Her height is 157 cm, her 75-g OGTT was normal, and the estimated fetal weight is 4,100 g. She has had no epidural and no oxytocin.<br>'
'<table><tr><th>Time</th><th>Cervix (cm)</th><th>Station</th><th>Contractions</th><th>FHR (/min)</th><th>Note</th></tr>'
'<tr><td>06:00</td><td>4</td><td>−2</td><td>every 3 min, 45 s</td><td>138</td><td>membranes intact</td></tr>'
'<tr><td>08:00</td><td>6</td><td>−2</td><td>every 3 min, 45 s</td><td>142</td><td></td></tr>'
'<tr><td>10:00</td><td>7</td><td>−1</td><td>every 2–3 min, 50 s, strong</td><td>140</td><td>membranes ruptured, clear; LOT</td></tr>'
'<tr><td>12:00</td><td>8</td><td>−1</td><td>every 2–3 min, 50 s, strong</td><td>144</td><td>LOT</td></tr>'
'<tr><td>14:00</td><td>8</td><td>−1</td><td>every 2–3 min, 55 s, strong</td><td>146</td><td>LOT, caput 1+, molding 1+</td></tr>'
'<tr><td>16:00</td><td>8</td><td>−1</td><td>every 2–3 min, 55 s, strong</td><td>150, category I</td><td>LOT, caput 2+, molding 2+, anterior lip swollen</td></tr></table>'
'It is now 16:00. BP is 120/74 mmHg, PR 96/min and BT 37.1 °C. Her bladder is empty and the urine is clear. She has no pain between contractions and no transverse groove on the abdomen. The sacral promontory cannot be reached and the ischial spines are not prominent.')
m.Q('3',8,'Labor record — a 33-year-old woman in her third labor at 16:00',LR,LR,
'3 อ่าน Labor record',
'<b>คีย์/บันทึกในไฟล์:</b> ไม่มีเฉลย ไฟล์จดแค่ชื่อสถานี<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี และไฟล์ไม่ได้แปะ labor record<br><b>ที่ปรับในเว็บ:</b> แต่งผู้คลอดและตารางทั้งใบ เลือกเป็นครรภ์หลังเพื่อฝึกเกณฑ์ที่ต่างจากครรภ์แรก · ไฟล์ไม่เขียนคำถามย่อย เว็บใช้โครงเดียวกับสถานี labor record ปีอื่น คือความผิดปกติ สาเหตุ และการดูแล · คะแนนเว็บแบ่ง 3 / 3 / 4',
[[sub('What are the abnormalities of labor in this record?',3,
'1. <b>Arrest of dilatation (secondary arrest) ใน active phase</b>: 12:00–16:00 ค้างที่ <b>8 cm นาน 4 ชั่วโมง</b> ทั้งที่น้ำแตกแล้วและมดลูกบีบแรงพอ<br>'
'• Friedman: ไม่เปิดเพิ่ม ≥ 2 ชั่วโมง = เข้า · ACOG 2024: ≥ 6 cm น้ำแตก แรงพอ ไม่เปิดเพิ่ม ≥ 4 ชั่วโมง = เข้าพอดี<br>'
'2. <b>Protracted active phase dilatation</b> ก่อนหน้านั้น: 08:00–12:00 เปิด 6 → 8 cm = <b>0.5 cm/ชม.</b> ช้ากว่าเกณฑ์ครรภ์หลัง <b>1.5 cm/ชม.</b><br>'
'3. <b>สัญญาณทางคลอดติดขัด</b>: station ค้าง −1 ตั้งแต่ 10:00 (6 ชั่วโมง) · caput และ molding เพิ่มจาก 0 เป็น 2+ · ขอบหน้าปากมดลูกบวม<br>'
'4. <b>Persistent occiput transverse (LOT)</b> ไม่หมุนเลย 6 ชั่วโมง<br>'
'ส่วนที่ปกติ: แรงและความถี่การหดรัดตัว, FHR Category I, น้ำคร่ำใส, V/S แม่ · ยังไม่ถึงระยะที่สอง จึงไม่มี prolonged second stage',
'ทุก 2–3 นาที = <b>4 ครั้งใน 10 นาที</b> นาน 50–55 วินาที คลำแรง ถือว่าพอ จึงใช้เส้น 4 ชั่วโมง ถ้าแรงไม่พอ ACOG ให้รอ ≥ 6 ชั่วโมงหลังให้ oxytocin · คนที่เคยคลอดควรเปิดเร็วกว่าครรภ์แรก เลขเดียวกันนี้จึงผิดปกติมากกว่า · ช่วง 06:00–08:00 เปิด 1 cm/ชม. ก่อน 6 cm ยังไม่นับว่าช้าตาม ACOG · <b>ไม่เรียก arrest of descent</b> เพราะเกณฑ์นั้นใช้เมื่อปากมดลูกเปิดหมด แต่ต้องเขียน station ที่ค้างไว้เป็นหลักฐานประกอบ',
'ได้เต็ม = arrest of dilatation พร้อมเวลาและบอกว่าแรงพอ + protraction ก่อนหน้า + สัญญาณติดขัด · ได้บางส่วน = บอกว่าคลอดช้าหรือบอกชื่อโดยไม่มีตัวเลข · ไม่ได้ = prolonged second stage หรือ hypotonic contraction',
[CR(P('Arrest of dilatation ที่ 8 cm นาน 4 ชั่วโมง','ค้างที่ 8|ไม่เปิดเพิ่ม','arrest of dilat|secondary arrest|arrest of cervical')),P('Protracted active phase ช่วง 08:00–12:00','เปิดช้า','protract'),P('ใช้เกณฑ์ครรภ์หลัง 1.5 cm/ชม.','1\\.5','1\\.5'),P('Station ค้าง / caput molding เพิ่ม','ศีรษะไม่ลง|station ค้าง','molding|caput|no descent'),P('Occiput transverse ไม่หมุน','ไม่หมุน','occiput transverse|\\bLOT|\\bOT\\b')],
gray='อ่าน Labor record'),
sub('What are the likely causes of these abnormalities in this woman?',3,
'ไล่ตาม <b>3P</b> แล้วอ้างหลักฐานจากใบ<br>'
'<b>Passenger (เด่นที่สุด)</b><br>1. <b>ทารกตัวโต EFW 4,100 g</b> หนักกว่าลูกสองคนก่อนราว 1 kg<br>2. <b>Malposition: persistent OT</b> ไม่หมุนเป็น OA ต้องคลำหา <b>asynclitism</b> และศีรษะเงย (brow) ร่วม<br>'
'<b>Passage</b><br>3. เชิงกรานคลำได้ปกติ และเคยผ่านได้เพียง 3,100 g → รวมกับข้อ 1–2 เป็น <b>relative cephalopelvic disproportion (CPD)</b> = ข้อสรุป<br>'
'<b>Power</b><br>4. แรงพอ จึง<b>ไม่ใช่สาเหตุ</b><br>'
'<b>ต้องตรวจตัดออก</b>: ก้อนขวางทาง (myoma ส่วนล่าง ถุงน้ำรังไข่), hydrocephalus, มือหรือแขนลงมาคู่ศีรษะ · กระเพาะปัสสาวะว่างแล้ว',
'การเคยคลอดเองพิสูจน์ว่าเชิงกราน<b>พอสำหรับศีรษะขนาดนั้น</b> ไม่ได้รับประกันขนาดต่อไป · ศีรษะที่อยู่ท่าขวางใช้เส้นผ่านศูนย์กลางกว้างกว่าที่ช่องกลางเชิงกรานรับได้ จึงค้างเหนือ ischial spine · molding 2+ คือกระดูกเกยแต่ยังดันแยกได้ บอกว่าศีรษะถูกบีบอยู่ · ขอบปากมดลูกบวมเป็น<b>ผล</b>ของการถูกหนีบ ไม่ใช่เหตุ · OGTT ปกติ ทารกโตจึงน่าจะเป็นจากพันธุกรรมและลำดับครรภ์ แต่ EFW คลาดเคลื่อนได้ ให้ใช้ร่วมกับการตรวจเสมอ',
'ได้เต็ม = ทารกโต + malposition → CPD และบอกว่าแรงพอไม่ใช่เหตุ · ได้บางส่วน = เขียน 3P ครบแต่ไม่อ้างข้อมูลในใบ · ไม่ได้ = โทษแรงหดรัดตัวไม่พอ หรือบอกว่าเคยคลอดแล้วจึงไม่มี CPD',
[CR(P('CPD','ผิดสัดส่วน','\\bCPD|disproportion')),CR(P('ทารกตัวโต','ตัวโต|4,100','macrosom|large')),P('Malposition OT / asynclitism','ท่าผิด|ไม่หมุน','malposition|\\bOT\\b|asynclit'),P('แรงหดรัดตัวพอ ไม่ใช่สาเหตุ','แรงพอ','adequate contraction'),P('ก้อนขวางทางหรือ hydrocephalus','ก้อนขวางทาง','hydroceph|myoma|tumor')],
gray='อ่าน Labor record'),
sub('How would you manage her now?',4,
'<b>คำตอบหลัก: cesarean section</b> เพราะ arrest of dilatation จาก CPD ทั้งที่แรงพอ<br>'
'<b>ทำทันที</b><br>1. แจ้งอาจารย์แพทย์ วิสัญญี กุมารแพทย์ ห้องผ่าตัด · <b>ไม่ให้ oxytocin</b><br>2. ประเมินซ้ำครั้งเดียวให้จบ: คลำศีรษะเหนือหัวหน่าว, position, asynclitism, molding, เชิงกราน<br>3. เฝ้า <b>สัญญาณมดลูกจะแตก</b>: ปวดไม่หยุด, Bandl ring, ปัสสาวะเป็นเลือด, FHR เปลี่ยน · continuous EFM นอนตะแคงซ้าย<br>4. “ปากมดลูกไม่เปิดเพิ่มมา 4 ชั่วโมงแล้วค่ะ ลูกคนนี้ตัวใหญ่กว่าพี่ ๆ และศีรษะติดอยู่ รอต่อเสี่ยงมดลูกแตก หมอแนะนำ<b>ผ่าคลอด</b>นะคะ” ขอ<b>ใบยินยอม</b><br>'
'<b>เตรียมผ่าตัด</b><br>5. NPO, RLS 1,000 mL IV 120 mL/ชม. เข็มเบอร์ใหญ่, retain Foley catheter<br>6. CBC, <b>จองเลือด PRC 2 ยูนิต</b><br>7. <b>Cefazolin 2 g IV ภายใน 60 นาทีก่อนลงมีด + azithromycin 500 mg IV</b><br>'
'<b>ระหว่างและหลังผ่า</b><br>8. ระวังแผลมดลูกฉีกต่อลงล่าง เพราะส่วนล่างยืดบาง<br>9. <b>เตรียมรับตกเลือด</b>: oxytocin หลังทารกคลอด, TXA และ uterotonic ตัวที่สองพร้อมใช้<br>10. ทารกตัวโต: ตรวจการบาดเจ็บและน้ำตาลหลังคลอด',
'แรงพออยู่แล้ว oxytocin จึงเพิ่มได้แค่ความเสี่ยง โดยเฉพาะ<b>ครรภ์หลังที่ทางคลอดติด มดลูกมักบีบสู้จนแตก</b> ต่างจากครรภ์แรกที่มักล้าแล้วบีบเบาลง · ยังเปิดไม่หมด vacuum และ forceps จึงทำไม่ได้ · FHR Category I ให้เวลาเตรียมให้ครบ ไม่ใช่เหตุให้รอ · ครรภ์หลายครั้ง ทารกโต และคลอดนานเป็นเหตุ uterine atony ทั้งสามข้อ จึงเตรียมยาและเลือดไว้ก่อน · ถ้าแรงไม่พอและไม่มีสัญญาณติดขัด ทางเลือกจะเป็น augmentation',
'ได้เต็ม = cesarean section พร้อมเหตุผล + ไม่ให้ oxytocin + เฝ้ามดลูกแตก + เตรียมผ่าตัด · ได้บางส่วน = ตอบผ่าคลอดโดยไม่บอกเหตุหรือไม่เตรียมอะไร · ไม่ได้ = ให้ oxytocin แล้วรอ หรือใช้ vacuum ที่ 8 cm',
[CR(P('Cesarean section','ผ่า(ตัด)?คลอด|ผ่าท้องคลอด','c(a)?esarean|\\bc/?s\\b')),CR(P('ไม่ให้ oxytocin','ไม่ให้ oxytocin|ไม่ให้ยาเร่ง','no oxytocin|avoid oxytocin')),P('เฝ้าสัญญาณ uterine rupture','มดลูก(จะ)?แตก','rupture|bandl'),P('แจ้งทีม ขอใบยินยอม','ใบยินยอม|แจ้งอาจารย์','consent|notify'),P('NPO IV fluid Foley','งดน้ำ|สวนปัสสาวะ','\\bNPO|foley|\\bRLS'),P('CBC จองเลือด','จองเลือด','\\bCBC|cross|G/M'),P('Antibiotic ก่อนลงมีด','ยาปฏิชีวนะ','cefazolin|antibiotic'),P('เตรียมรับตกเลือดหลังคลอด','ตกเลือด','\\bPPH|uterotonic|hemorrhage')],
gray='อ่าน Labor record')]],
'ครรภ์ที่สาม เคยคลอดเองสองครั้ง แต่คราวนี้<b>ค้างที่ 8 cm นาน 4 ชั่วโมงทั้งที่มดลูกบีบแรงพอ</b> ต้องหาความผิดปกติ บอกเหตุ แล้วเลือกทางคลอด จุดที่หลอกคือประวัติคลอดง่ายทำให้ไม่นึกถึง CPD',
'ปากมดลูกเปิดได้เพราะศีรษะกดลงมาสม่ำเสมอเหมือนลิ่ม เมื่อศีรษะติดอยู่เหนือช่องแคบ แรงบีบก็ไม่ได้ส่งไปที่ปากมดลูก แต่ย้อนไปยืด<b>มดลูกส่วนล่าง</b>ให้บางลงทุกครั้ง ศีรษะที่หนีบขอบปากมดลูกไว้กับหัวหน่าวทำให้เลือดดำไหลกลับไม่ได้ ขอบหน้าจึงบวมและยิ่งเปิดยาก ใบนี้เล่าเรื่องเดียวกันทุกคอลัมน์ ช้าก่อน แล้วหยุด แล้วหัวเริ่มบวม ระหว่างนั้นแรงไม่เคยตก ตัดเรื่องแรงออกได้ก็เหลือเพียง<b>ขนาดและท่า</b> ส่วนประวัติคลอดเองสองครั้งเป็นดาบสองคม ช่วยบอกว่าเชิงกรานไม่ได้ผิดรูป แต่ทำให้ทีมชะล่าใจรอนานเกิน มดลูกที่ผ่านการคลอดมาแล้วจะบีบสู้สิ่งกีดขวางแรงขึ้นเรื่อย ๆ จนปลายทางเป็นการแตก ไม่ใช่การล้า ทารกที่โตกว่าพี่ราวหนึ่งกิโลกรัมมีทั้งศีรษะที่กว้างและไหล่ที่หนากว่า แม้ดันศีรษะผ่านไปได้ก็ยังเสี่ยงติดไหล่ต่อ และการที่ท้ายทอยค้างอยู่ด้านข้างบอกว่าศีรษะยังลงไม่ถึงพื้นเชิงกราน ซึ่งเป็นที่ที่กล้ามเนื้อจะช่วยหมุนให้ตรง การเปลี่ยนท่าแม่หรือรอให้หมุนเองจึงหวังผลได้น้อยหลังค้างมานานขนาดนี้ การตัดสินใจที่ 4 ชั่วโมงจึงไม่ใช่ความใจร้อน แต่เป็น<b>ช่วงที่แม่และลูกยังปกติทั้งคู่</b> ซึ่งปลอดภัยที่สุดในการผ่า · <b>ไฟล์ไม่มีเฉลย</b> จดไว้เพียง <b>"อ่าน Labor record"</b>',
['ตอบ <b>hypotonic uterine dysfunction แล้วให้ oxytocin</b> — จะถูกถ้าเป็นหญิงที่บีบทุก 5 นาที นาน 30 วินาที และ<b>ไม่มี caput หรือ molding</b>',
'ตอบ <b>prolonged latent phase</b> — จะถูกถ้าเป็นครรภ์หลังที่เจ็บสม่ำเสมอ<b>เกิน 14 ชั่วโมง</b>แล้วยังไม่เข้า active phase (ครรภ์แรก 20 ชั่วโมง)',
'เลือก <b>vacuum extraction</b> — จะถูกถ้าเป็นหญิงที่<b>เปิดหมด ศีรษะลงถึง +2 ขึ้นไป</b> และไม่มีสัญญาณ CPD',
'เลือก<b>รอต่ออีก 2 ชั่วโมง</b> เพราะ FHR ปกติ — จะถูกถ้าเป็นหญิงที่ได้ oxytocin แล้ว<b>แรงยังไม่พอ</b> ซึ่ง ACOG ให้ครบ 6 ชั่วโมงก่อนเรียก arrest',
'ตอบ <b>arrest of descent</b> เพราะ station ค้าง −1 — จะถูกถ้าเป็นครรภ์หลังที่<b>เปิดหมดแล้ว ศีรษะไม่ลงเลยเกิน 1 ชั่วโมง</b>ทั้งที่เบ่งดี ของเธอยังเปิดแค่ 8 cm'],
'เผลอใช้เส้น <b>1.2 cm/ชม. ของครรภ์แรก</b>กับทุกคน ดู G P ก่อนคิดอัตรา · เห็นคำว่าเปิด 8 cm แล้วรีบบอกว่าใกล้คลอด ทั้งที่ไม่ขยับมา 4 ชั่วโมง · caput บวมทำให้นิ้วแตะเจอเร็ว จึงอาจ<b>อ่าน station ต่ำเกินจริง</b> ให้คลำหน้าท้องเทียบ · ใบที่พิมพ์ช่องหดรัดตัวเต็มทุกแถวมีไว้ให้<b>ตัดเรื่องแรงออก</b> อย่าเขียน 3P แบบท่องมาโดยไม่ชี้ว่าข้อไหนใช้กับเธอ',
['แกน: <b>G P → คิดอัตรา → ดูแรง → ดู station, molding → 3P → ทางคลอด</b>',
'เปิดช้า (Friedman): ครรภ์แรก &lt; 1.2 · <b>ครรภ์หลัง &lt; 1.5 cm/ชม.</b> · ลงช้า &lt; 1 และ &lt; 2 cm/ชม.',
'Arrest ระยะที่หนึ่ง (ACOG 2024): ≥ 6 cm + น้ำแตก + <b>แรงพอ 4 ชม. หรือแรงไม่พอ 6 ชม.</b>หลังให้ oxytocin',
'แรงพอ = <b>3–5 ครั้ง/10 นาที นาน 40–60 วินาที</b> หรือ ≥ 200 Montevideo units',
'สัญญาณมดลูกแตกแล้ว: <b>FHR ตก การหดรัดตัวหาย ศีรษะลอยขึ้น</b> แม่ช็อก → เปิดหน้าท้องทันที',
'ระยะที่สองเกินเกณฑ์: เบ่ง <b>&gt; 2 ชม. ในครรภ์หลัง</b> และ &gt; 3 ชม. ในครรภ์แรก',
'Molding: 1+ ขอบชิดกัน · <b>2+ เกยแต่ดันแยกได้</b> · 3+ เกยและดันแยกไม่ได้'],
'<b>ไฟล์ไม่มีเฉลยและไม่มีใบจริง</b> ตารางเว็บแต่งเอง ของจริงอาจเป็นความผิดปกติแบบอื่น · ความมั่นใจสูงสำหรับใบนี้ เพราะเข้าเกณฑ์ทั้ง Friedman และ ACOG · ตอนสอบ<b>เขียนเวลา ตัวเลข และคำว่าแรงพอ</b>กำกับทุกครั้ง เพราะเป็นเหตุผลที่ทำให้ผ่าแทนการเร่ง',
'<b>"แรงพอ 4 · แรงไม่พอ 6"</b> ชั่วโมง · เคยคลอดง่ายไม่ได้แปลว่าคราวนี้ผ่าน <b>ลูกโต = CPD ได้</b>',
'ACOG Clinical Practice Guideline No. 8: First and Second Stage Labor Management (2024); Williams Obstetrics 26th ed. (2022) บท Abnormal Labor',
['ใบเดียวกันแต่บีบทุก 5 นาที นาน 30 วินาที ไม่มี molding → <b>oxytocin augmentation</b> ขนาดระวังเพราะครรภ์หลัง',
'PV คลำได้สันจมูกและขอบตา ศีรษะค้าง −1 → <b>brow presentation</b> ค้างแบบนี้ผ่าคลอด',
'16:00 เจ็บแปลบแล้วการบีบหายไป FHR 70 คลำส่วนเด็กชัดที่หน้าท้อง → <b>uterine rupture</b> ผ่าเปิดหน้าท้องทันที',
'เปิด 5 → 10 cm ใน 20 นาทีแล้วคลอด → <b>precipitous labor</b> เฝ้าแผลฉีกช่องคลอดและตกเลือดหลังคลอด'],
topic='case',long=True,flag='⚠ ไฟล์จดแค่ "อ่าน Labor record" เว็บแต่งตารางทั้งใบและคำถามย่อยเอง')

m.Q('4',8,'Manikin — a laboring woman asks for pain relief in a community hospital',
'An examiner and a pelvic manikin are in the delivery room of a community hospital. The manikin represents a 22-year-old woman, G1P0 at 39 weeks of gestation, who weighs 54 kg. Her cervix has just become fully dilated, the fetal head is at station +2 in the occiput anterior position, and she is pushing well. She has severe pain in the vagina and perineum, epidural analgesia is not available, and an episiotomy is planned because the perineum is tight. You and your senior have chosen a pudendal nerve block. An intravenous line is running, her bladder is empty, and the fetal heart rate is 142/min. On the table are 1% lidocaine without adrenaline, 10-mL syringes, a 15-cm needle with a needle guide, sterile gloves, antiseptic solution, drapes and toothed forceps. The examiner is observing.',
'A 22-year-old G1P0 at 39 weeks, 54 kg, fully dilated at station +2, needs a pudendal nerve block before episiotomy.',
'4 Pudendal nerve block • บอก contraindication ด้วย',
'<b>คีย์/บันทึกในไฟล์:</b> ไม่มีเฉลย ไฟล์จดชื่อหัตถการกับคำสั่งหนึ่งบรรทัดว่า "บอก contraindication ด้วย"<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> แต่งผู้คลอด น้ำหนัก ระดับศีรษะ เหตุที่ต้องฉีด และอุปกรณ์ทั้งหมด · ไฟล์ไม่บอกคะแนนและไม่บอกว่าต้องทดสอบยาชา เว็บรวมการทดสอบไว้ท้ายข้อย่อยแรก · คะแนนเว็บแบ่ง 8 / 2',
[[sub('Demonstrate the pudendal nerve block on this manikin, explaining each step until you are ready for the episiotomy.',8,
'<b>เตรียม</b><br>1. “สวัสดีครับ หมอจะฉีดยาชาผ่านช่องคลอดสองข้าง ให้ช่องคลอดส่วนล่างและฝีเย็บชาครับ ยังรู้สึกท้องแข็งและเบ่งได้ตามปกติ” <b>ขอความยินยอม</b><br>2. ถาม<b>แพ้ยาชา โรคเลือด ยาละลายลิ่มเลือด</b> · ดู V/S, FHR, สายน้ำเกลือ, อุปกรณ์กู้ชีพ และกระเพาะปัสสาวะว่าง<br>'
'3. อ่านฉลากออกเสียง “<b>1% lidocaine เท่ากับ 10 mg/mL</b> ใช้ข้างละ 10 mL รวม <b>200 mg</b> เพดาน 4.5 mg/kg ของคน 54 kg คือ 243 mg ครับ”<br>4. ท่า lithotomy ล้างมือ <b>ถุงมือปราศจากเชื้อ</b> ทาน้ำยาฆ่าเชื้อ ปูผ้า ดูดยาและไล่อากาศ รอจังหวะมดลูกคลาย<br>'
'<b>ฉีดข้างซ้ายของผู้คลอด</b><br>5. สอดนิ้วชี้กับนิ้วกลางมือซ้าย คลำ <b>ischial spine</b> ที่ราว 4 นาฬิกา ไล่ตามเอ็น <b>sacrospinous ligament</b> ที่ทอดไปหา sacrum<br>6. มือขวาสอด<b>ปลอกนำเข็ม</b>ไปตามนิ้ว เข็มยังซ่อนอยู่ นิ้วกั้นระหว่างเข็มกับศีรษะทารก วางปลายปลอกชิดเยื่อบุ<b>ใต้ปลาย spine</b><br>'
'7. ดันเข็มผ่านเยื่อบุ <b>ดูดก่อนฉีด</b> ไม่มีเลือด ฉีด 1 mL<br>8. ดันถึงเอ็น ดูด ฉีด 3 mL → <b>ดันทะลุเอ็น</b>จนแรงต้านหายวูบ ดูด ฉีดอีก 3 mL<br>9. ถอยเข็มเข้าปลอก ย้ายไป<b>เหนือปลาย spine</b> ดูด ฉีดที่เหลือ 3 mL<br>10. “ถ้าดูดได้เลือด ผม<b>ไม่ฉีด</b> ถอยแล้วเปลี่ยนตำแหน่งครับ”<br>'
'<b>ฉีดอีกข้าง</b><br>11. สลับมือ <b>ทำข้างขวาแบบเดียวกัน</b><br>12. ถามระหว่างฉีด “<b>หูอื้อ ชารอบปาก</b> เวียนหัว ใจสั่นไหมครับ” มีเมื่อไรหยุดทันที<br>'
'<b>หลังฉีด</b><br>13. ทิ้งเข็มในกล่องของมีคม <b>ฟัง FHR</b> วัด BP และชีพจร<br>14. รอราว <b>5 นาที</b> แล้วทดสอบ: หนีบเบา ๆ ที่ฝีเย็บและช่องคลอดส่วนล่าง<b>ทีละข้าง</b> ไม่เจ็บ และเขี่ยข้างทวารหนักแล้วหูรูดไม่ขมิบ (anal wink หาย)<br>15. ชาทั้งสองข้างจึงตัดฝีเย็บ · ไม่ชาให้ฉีดเฉพาะที่ที่ฝีเย็บ โดย<b>เหลือยาได้อีกราว 4 mL</b> · บันทึกยา ขนาด เวลา',
'ปลาย ischial spine เป็นจุดที่ใช้ได้เพราะเส้นประสาทอ้อมมาอยู่<b>หลังเอ็นตรงนี้พอดี</b> ก่อนแตกแขนง ยาจุดเดียวจึงได้ทั้งเขต · แบ่งฉีดเป็นหลายชั้นเพราะความลึกของเส้นประสาทแต่ละคนต่างกัน และบางแขนงวิ่งเหนือ spine · หลอดเลือด internal pudendal อยู่ชิดกัน จึง<b>ดูดทุกครั้งที่ปลายเข็มขยับ</b> ไม่ใช่ครั้งเดียว · นับขนาดเป็น mg ตั้งแต่ต้น เพราะถ้าชาไม่พอยังต้องเติมที่ฝีเย็บ ยาสองที่นับรวมกัน · ใช้ 1% ไม่ใช้ 2% เพราะปริมาตรเท่ากันแต่ยาเป็นสองเท่า เกินเพดานทันที · รีบตัดฝีเย็บก่อนทดสอบทำให้เจ็บเท่ากับไม่ได้ฉีด',
'ได้เต็ม = ขนาดยาไม่เกินเพดาน + คลำ ischial spine + ผ่าน sacrospinous ligament + ดูดทุกครั้ง + สองข้าง + ทดสอบก่อนตัด · ได้บางส่วน = ตำแหน่งถูกแต่ลืมดูดหรือทำข้างเดียว · ไม่ได้ = ฉีดเฉพาะผิวฝีเย็บ หรือฉีดโดยไม่คลำจุดอ้างอิง',
[H('เตรียม',25),P('อธิบายและขอความยินยอม','ยินยอม|อธิบาย','consent|explain'),CR(P('ถามแพ้ยาชาและเลือดออกง่าย','แพ้ยาชา|โรคเลือด','allerg|anticoag')),P('1% lidocaine ข้างละ 10 mL ไม่เกิน 4.5 mg/kg','ข้างละ 10|เพดาน','lidocaine|xylocaine|4\\.5 ?mg'),P('ปราศจากเชื้อ','ปราศจากเชื้อ|น้ำยาฆ่าเชื้อ','steril|aseptic|antiseptic'),
H('ฉีดยา',50),CR(P('คลำ ischial spine','ปลาย ?spine','ischial spine')),CR(P('ผ่าน sacrospinous ligament','ทะลุเอ็น','sacrospinous')),P('ปลอกนำเข็มและนิ้วกั้นศีรษะทารก','ปลอกนำเข็ม','needle guide|trumpet'),CR(P('ดูดก่อนฉีดทุกครั้ง','ดูดก่อนฉีด','aspirat')),CR(P('ทำทั้งสองข้าง','สองข้าง|อีกข้าง','bilateral|both sides|other side')),P('ถามอาการพิษยาชา','หูอื้อ|ชารอบปาก','tinnitus|perioral|toxicity'),
H('หลังฉีด',25),P('ฟัง FHR และวัด V/S','ฟัง ?FHR|เสียงหัวใจ','\\bFHR|fetal heart'),P('รอราว 5 นาที','5 นาที','5 ?min|wait'),CR(P('ทดสอบว่าชาก่อนตัดฝีเย็บ','หนีบ|ทดสอบ','pinch|pin.?prick|anal wink')),P('ไม่ชาให้เติมโดยนับขนาดรวม','ฉีดเฉพาะที่|เหลือยา','infiltrat|maximum')],
gray='4 Pudendal nerve block'),
sub('What are the contraindications to this procedure?',2,
'<b>ห้ามทำ</b><br>1. <b>แพ้ยาชาเฉพาะที่</b> (lidocaine หรือกลุ่ม amide)<br>2. <b>เลือดแข็งตัวผิดปกติ</b> เกล็ดเลือดต่ำมาก หรือได้ยาละลายลิ่มเลือดขนาดรักษา<br>3. <b>ติดเชื้อตรงทางที่เข็มผ่าน</b> เช่น ฝีในช่องคลอด ฝี ischiorectal<br>4. <b>ผู้คลอดปฏิเสธ</b> หรืออยู่นิ่งไม่ได้จนเข็มเป็นอันตราย<br>'
'<b>ไม่ควรเลือก</b><br>5. ต้องให้ทารกออก<b>ทันที</b>จนรอยาออกฤทธิ์ไม่ได้<br>6. ได้ยาชามาใกล้เพดานแล้ว<br>7. คลำ ischial spine ไม่ได้เพราะศีรษะลงมาบัง → ฉีดเฉพาะที่ที่ฝีเย็บแทน<br>'
'“คนนี้ไม่แพ้ยา ไม่มีโรคเลือด ไม่มีการติดเชื้อ <b>ทำได้ครับ</b>”',
'จำจากสองเรื่อง คือ <b>ตัวยา</b> (แพ้ เกินขนาด) กับ<b>ทางที่เข็มผ่าน</b> (เลือดไม่แข็งตัว ติดเชื้อ) · หลอดเลือดข้าง ischial spine อยู่ลึก กดจากภายนอกไม่ได้ เลือดจึงเซาะขึ้นไปหลังเยื่อบุช่องท้องได้โดยไม่เห็น · เข็มที่ผ่านหนองพาเชื้อไปหลังเอ็นเป็นฝีลึก · คนที่บอกว่าแพ้ยาชาให้ถามอาการ <b>ใจสั่นหลังทำฟันมักมาจาก adrenaline</b> ไม่ใช่แพ้จริง · เคยผ่าคลอด ท่าก้น และความดันต่ำไม่ห้าม เพราะยาไม่ได้กั้น sympathetic',
'ได้เต็ม = อย่างน้อย 3 ข้อ รวมแพ้ยาชา เลือดแข็งตัวผิดปกติ และติดเชื้อที่ตำแหน่งแทง · ได้บางส่วน = 1–2 ข้อ · ไม่ได้ = ตอบสิ่งที่เป็นข้อบ่งชี้ หรือข้อห้ามของ epidural เช่น ความดันต่ำ',
[CR(P('แพ้ยาชา','แพ้ยาชา','allerg|hypersens')),CR(P('เลือดแข็งตัวผิดปกติ','แข็งตัวผิดปกติ|ละลายลิ่มเลือด','coagulopath|anticoag')),P('ติดเชื้อตรงที่แทง','ติดเชื้อ|ฝี','infect|abscess'),G('อื่น ๆ อย่างน้อย 1 ข้อ',1,P('ผู้คลอดปฏิเสธ/ไม่ร่วมมือ','ปฏิเสธ|ไม่ยินยอม|อยู่นิ่ง','refus'),P('ต้องคลอดทันที','รอยา','immediate|urgent'),P('คลำ ischial spine ไม่ได้','คลำ.{0,20}ไม่ได้','cannot palpate'))],
gray='บอก contraindication ด้วย')]],
'ครรภ์แรกเปิดหมด เจ็บฝีเย็บมากและจะตัดฝีเย็บ ไม่มี epidural ให้ใช้ ต้อง<b>ฉีดยาชาสองข้างให้ถูกที่แล้วพิสูจน์ว่าชา</b> และบอก<b>ข้อห้าม</b>ตามที่ไฟล์สั่งเพิ่มไว้หนึ่งบรรทัด',
'ระยะที่สองเปลี่ยนที่มาของความเจ็บ จากปากมดลูกที่ยืดมาเป็น<b>ช่องคลอดส่วนล่างและฝีเย็บที่ถูกศีรษะดัน</b> สัญญาณส่วนนี้วิ่งตาม pudendal nerve ซึ่งรวมจาก S2–4 เส้นประสาทนี้ออกจากเชิงกรานทางช่องใหญ่ อ้อมหลังเอ็นที่ขึงจาก sacrum มาเกาะ ischial spine แล้วกลับเข้ามาทางช่องเล็ก เหมือนสายไฟที่พาดหลังราว เราจับราวได้จากในช่องคลอดก็รู้ว่าสายอยู่ตรงไหน ยาที่วางหน้าราวจึงไม่ถึงสาย ข้อดีของวิธีนี้เข้ากับโรงพยาบาลชุมชน ใช้คนเดียวกับยาขวดเดียว ความดันไม่ตก ขาไม่อ่อนแรง ผู้คลอดยังเบ่งได้ ข้อจำกัดคือไม่ช่วยตอนมดลูกบีบ และ<b>สำเร็จไม่ครบสองข้างพบบ่อย</b> การทดสอบจึงเป็นขั้นที่กันไม่ให้ตัดฝีเย็บทั้งที่ยังเจ็บ ยาบางส่วนผ่านไปถึงทารกได้ จึงฟังหัวใจทารกซ้ำหลังฉีด เวลาที่ฉีดก็สำคัญ ฉีดเร็วไปยาหมดฤทธิ์ก่อนเย็บแผล ฉีดช้าไปศีรษะลงมาบังจนคลำ spine ไม่เจอและไม่เหลือเวลารอยา ช่วงที่เพิ่งเปิดหมดในครรภ์แรกจึงพอดี เพราะยังมีเวลาเบ่งอีกนาน ส่วนอันตรายหลักคือยาเข้าหลอดเลือดแล้วไปถึงสมองกับหัวใจ การดูดก่อนฉีด การคุมขนาด และการคุยตลอดจึงเป็นเรื่องเดียวกัน · ไฟล์สั่งให้ทำ <b>"Pudendal nerve block"</b> และ <b>"บอก contraindication ด้วย"</b> แต่ไฟล์ไม่มีเฉลย',
['หันปลายเข็มออก<b>ด้านนอกของ ischial spine</b> — ที่ถูกคือใต้และด้านในของปลาย spine เพราะยิ่งออกนอกยิ่งใกล้ <b>sciatic nerve</b> ผู้คลอดอาจขาอ่อนแรงชั่วคราว',
'แทง<b>พ้นเยื่อบุแล้วฉีดหมด 10 mL</b> — ที่ถูกคือแบ่งฉีดแล้ว<b>ผ่านเอ็นก่อนฉีดส่วนสำคัญ</b> ยาที่กองหน้าเอ็นไม่ทำให้ชา',
'ฉีดขณะมดลูกบีบและ<b>ผู้คลอดกำลังเบ่ง</b> — ที่ถูกคือ<b>รอช่วงมดลูกคลาย</b> ศีรษะไม่ดันลงมาชนเข็มและผู้คลอดอยู่นิ่งกว่า',
'ฉีดเสร็จแล้ว<b>ตัดฝีเย็บทันที</b> — ที่ถูกคือรอราว 5 นาทีแล้ว<b>หนีบทดสอบทั้งสองข้าง</b>ก่อน',
'ทำครบแล้วออกจากห้องโดย<b>ไม่พูดข้อห้าม</b> — ที่ถูกคือตอบอย่างน้อยสามข้อ คือ<b>แพ้ยาชา เลือดไม่แข็งตัว ติดเชื้อ</b> เพราะไฟล์ขอไว้ตรง ๆ'],
'ซักข้อห้ามกับผู้คลอดตอนเตรียมแล้ว <b>ยังต้องตอบอาจารย์อีกครั้ง</b>เป็นรายการ เพราะเป็นคะแนนคนละส่วน · มีดและกรรไกรตัดฝีเย็บไม่อยู่ในงานนี้ จบที่พิสูจน์ว่าชา · ผู้คลอดยังร้องตอนท้องแข็งหลังฉีด <b>ไม่ได้แปลว่าฉีดพลาด</b> ให้ดูผลหนีบที่ฝีเย็บ · ขวดบนโต๊ะเป็นแบบไม่ผสม adrenaline ถ้าเป็นแบบผสม <b>เพดานขนาดคนละค่า</b> ต้องอ่านฉลากก่อนคิดเลข',
['แกน: <b>ถามแพ้ → คลำ spine → ผ่านเอ็น → ดูดทุกครั้ง → สองข้าง → ทดสอบ</b>',
'แบ่งยาต่อข้าง: <b>เยื่อบุ 1 · เอ็น 3 · หลังเอ็น 3 · เหนือ spine 3</b> = 10 mL',
'คิดเพดาน: <b>น้ำหนัก × 4.5 mg</b> หาร 10 = mL ของ 1% · 54 kg ได้ราว 24 mL รวมทุกตำแหน่ง',
'ใช้ได้กับ: ตัดและเย็บฝีเย็บ, outlet forceps หรือ vacuum, <b>ช่วยคลอดท่าก้น</b>',
'ไม่พอสำหรับ: เจ็บมดลูกบีบ ล้วงรก <b>เย็บปากมดลูกหรือช่องคลอดส่วนบน</b>',
'พิษยาชา: หยุดฉีด เรียกคนช่วย ให้ออกซิเจน คุมชักด้วย benzodiazepine แล้วให้ <b>20% lipid emulsion</b>',
'แทรกซ้อนหลังคลอด: ปวดก้นลึก ซีด = <b>hematoma</b> · ไข้ ปวดสะโพกร้าวขาหลายวันต่อมา = ฝีลึก'],
'<b>ไฟล์ไม่มีเฉลย</b> มั่นใจสูงเรื่องตำแหน่ง การดูดก่อนฉีด และข้อห้ามสามข้อแรก · ปานกลางเรื่องแบ่งยากี่จุด เพราะแต่ละที่สอนต่างกัน บางที่ฉีดจุดเดียวหลังเอ็น ตอนสอบ<b>พูดให้ได้ว่าผ่านเอ็น ดูดก่อน และไม่เกินเพดาน</b> · เคสเว็บแต่งเอง',
'<b>"Spine–เอ็น–ดูด–ดัน สองข้าง"</b> · ห้ามเมื่อ <b>"แพ้ – เลือด – หนอง – ไม่ยอม"</b>',
'Williams Obstetrics 26th ed. (2022) บท Obstetrical Analgesia and Anesthesia; ACOG Practice Bulletin No. 209: Obstetric Analgesia and Anesthesia (2019)',
['กินยา warfarin จากลิ้นหัวใจเทียม INR 2.8 → <b>ไม่ทำ</b> ใช้ยาชาเฉพาะที่ที่ฝีเย็บซึ่งกดห้ามเลือดได้',
'ฉีดข้างแรกแล้วบอกว่าลิ้นชา พูดไม่ชัด → <b>หยุดฉีด</b> ให้ออกซิเจน เฝ้า EKG เตรียม lipid emulsion',
'หนีบข้างขวายังเจ็บ ข้างซ้ายชา จะตัดฝีเย็บเฉียงขวา → <b>เติมยาเฉพาะข้างขวา</b> ไม่เกิน 4 mL แล้วทดสอบใหม่',
'เปิด 5 cm ปวดมดลูกบีบมาก → <b>ไม่ใช่ข้อบ่งชี้</b>ของ block นี้ ให้ opioid หรือส่งต่อทำ epidural'],
topic='proc',ex=1,proc=1,flag='⚠ ไฟล์จดแค่ชื่อหัตถการกับคำสั่งให้บอก contraindication เว็บแต่งเคส อุปกรณ์ และขั้นตอน',
sp='จากไฟล์: แสดงการทำ pudendal nerve block และบอก contraindication<br>Claude แต่ง: หุ่นเชิงกรานมีศีรษะทารกที่ +2 <b>คลำ ischial spine ได้</b>สองข้าง · บนโต๊ะมี 1% lidocaine ไม่ผสม adrenaline, syringe 10 mL 2 อัน, เข็มยาว 15 cm พร้อมปลอกนำเข็ม, ถุงมือ น้ำยาฆ่าเชื้อ ผ้าปู, toothed forceps, กล่องทิ้งของมีคม<br>ตอบเมื่อถูกถาม: หนัก 54 kg <b>ไม่แพ้ยา</b> เคยเย็บแผลใช้ยาชาได้ · ไม่มีโรคเลือด ไม่กินยาละลายลิ่มเลือด เกล็ดเลือด 230,000 · ไม่มีฝีหรือตกขาวเหม็น · ยินยอมให้ทำ “จะยังเบ่งได้ไหมคะ” → ได้ แค่ฝีเย็บชา<br>ผลที่อาจารย์บอก: ดูดแล้ว<b>ไม่มีเลือด</b>ทั้งสองข้าง · ไม่มีหูอื้อหรือชารอบปาก · หลังฉีด FHR 140/min BP 114/72 mmHg · ที่ 5 นาที หนีบไม่เจ็บสองข้าง anal wink หาย<br>คำถามที่อาจารย์อาจถาม: “ยาเหลือใช้ได้อีกเท่าไร” → 43 mg หรือราว 4 mL ของ 1% · “ข้อห้ามมีอะไร” → แพ้ยาชา เลือดแข็งตัวผิดปกติ ติดเชื้อที่แทง ไม่ยินยอม · “เคยผ่าคลอดทำได้ไหม” → ได้')

m.Q('5',8,'Manikin — heavy vaginal bleeding after removal of a cervical polyp',
'An examiner and a pelvic manikin are in the outpatient procedure room. The manikin represents a 46-year-old woman, P2, who came with spotting after intercourse for 3 months. Ten minutes ago a 2.5-cm polyp on a thick stalk was twisted off at the external os, and she has bled heavily since then. Firm pressure and Monsel solution have not stopped the bleeding, which wells up from the cut stalk just inside the os, and no single vessel can be seen to suture. Blood loss is about 350 mL, BP is 100/64 mmHg and PR 112/min. The vaginal walls are intact and her urine pregnancy test is negative. One intravenous line is running, she is in the lithotomy position, and a nurse is helping you. On the table are a bivalve speculum, sterile gloves, lubricating gel, antiseptic solution, cotton balls, packing forceps, two rolls of vaselined gauze, scissors, a Foley catheter with a urine bag, sanitary pads and a jar of 10% formalin. The examiner is observing.',
'A 46-year-old P2 bleeds heavily after polypectomy at the external os. Pressure failed. Blood loss 350 mL, BP 100/64, PR 112.',
'5 Vaginal packing • ผู้ป่วยทำ polypectomy แล้ว vaginal bleeding มาก • บอกการ manage หลังจากทำ',
'<b>คีย์/บันทึกในไฟล์:</b> ไม่มีเฉลย ไฟล์จดชื่อหัตถการกับสองบรรทัด คือ "ผู้ป่วยทำ polypectomy แล้ว vaginal bleeding มาก" และ "บอกการ manage หลังจากทำ"<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> แต่งอายุ อาการนำ ขนาดติ่ง ปริมาณเลือด สัญญาณชีพ และอุปกรณ์ · เติมว่ากดและทา Monsel solution แล้วไม่หยุด เพื่อให้ packing เป็นขั้นที่เหมาะจริง · ขั้นตอนเขียนตาม CTA ของ MDCU · คะแนนเว็บแบ่ง 6 / 4',
[[sub('Demonstrate vaginal packing on this manikin, describing each step aloud.',6,
'<b>ก่อนทำ</b><br>1. “เลือดยังออกจากขั้วติ่งเนื้อค่ะ หมอจะ<b>ใส่ผ้าก๊อซยาวกดไว้ในช่องคลอด</b> จะแน่นและหน่วง ต้องคาสายปัสสาวะด้วย ตกลงนะคะ” <b>ขอความยินยอม</b><br>2. บอกพยาบาล “เปิดเส้นเบอร์ใหญ่<b>เส้นที่สอง</b> เจาะ CBC, coagulogram, จองเลือด วัด V/S ทุก 5 นาทีค่ะ”<br>3. ถาม<b>แพ้ยา แพ้ iodine ยาละลายลิ่มเลือด</b> โรคเลือด · ยืนยันว่า<b>ผนังช่องคลอดไม่ฉีกทะลุ</b><br>'
'4. ล้างมือ ถุงมือปราศจากเชื้อ ทำความสะอาด ปูผ้า <b>ใส่ Foley catheter คาไว้</b> เห็นปัสสาวะก่อนเป่าบอลลูน<br>'
'<b>ระหว่างทำ</b><br>5. ใส่ <b>speculum</b> ที่หล่อลื่นแล้ว กางจนเห็นปากมดลูก ล็อก<br>6. เช็ดลิ่มเลือดและทาน้ำยาฆ่าเชื้อ ดูจุดที่ออกอีกครั้ง เอาสำลีออกครบ<br>7. ใช้ packing forceps จับปลาย <b>vaselined gauze ม้วนยาว</b> วางชั้นแรก<b>กดแนบขั้วติ่งที่ปากมดลูก</b> แล้วเติม posterior, anterior และ lateral fornix ให้เต็ม<br>'
'8. <b>พับทบเป็นชั้น แน่นเท่ากัน</b>จากในออกนอก ไม่เหลือช่องว่าง<br>9. <b>ถอย speculum ทีละน้อย</b>พร้อมอัดตามจนถึงเหนือปากช่องคลอด<br>10. หมดม้วนให้<b>ผูกปมต่อ</b>และนับออกเสียง<br>11. ตัดส่วนเกิน <b>เหลือปลายให้เห็น</b><br>'
'<b>หลังใส่</b><br>12. เฝ้า 5–10 นาที <b>ไม่มีเลือดซึมผ่าน</b> ปัสสาวะไหลดี คลำหน้าท้อง<b>ยอดมดลูกไม่โตขึ้น</b><br>13. เช็ดทำความสะอาด ใส่แผ่นรอง เอาขาลงช้า ๆ วัด V/S ซ้ำ<br>14. บันทึกจำนวนม้วน เวลาใส่ เวลาที่ต้องเอาออก · ติ่งเนื้อใส่ <b>10% formalin ส่งพยาธิวิทยา</b>',
'ติ่งที่มีก้านหนามักมี<b>หลอดเลือดแดงเลี้ยงกลางก้าน</b> เมื่อบิดขาด ปลายหดเข้าไปในคอมดลูก จึงเห็นเลือดเอ่อแต่ไม่เห็นเส้นให้เย็บ · ก๊อซชั้นแรกต้องแนบขั้วพอดี ถ้าอัดเฉพาะช่องคลอดส่วนนอก เลือดจะขังข้างในแล้วดูเหมือนหยุด · เลือดที่ขั้วอยู่ในคอมดลูกยังไหล<b>ย้อนขึ้นโพรงมดลูก</b>ได้ จึงคลำยอดมดลูกและถามเรื่องปวดบีบ · Foley ใส่ก่อนเพราะก๊อซแน่นกดท่อปัสสาวะ · ผนังช่องคลอดฉีกทะลุเป็นข้อห้ามเพราะก๊อซอาจเข้าช่องท้อง',
'ได้เต็ม = ขอคนช่วยและเปิดเส้น + Foley ก่อน + เห็นจุดเลือดออก + ก๊อซม้วนยาวแน่นเป็นชั้นจากในออกนอก + เหลือปลาย + เฝ้าดูว่าเลือดหยุด · ได้บางส่วน = อัดแน่นแต่ลืม Foley หรือไม่นับ · ไม่ได้ = อัดเฉพาะปากช่องคลอด หรือยัดสำลีหลายก้อน',
[H('ก่อนทำ',35),P('อธิบายและขอความยินยอม','ยินยอม|ตกลง','consent|explain'),CR(P('ขอคนช่วย เปิดเส้นเพิ่ม เจาะเลือด จองเลือด','จองเลือด|เส้นที่สอง','\\bCBC|cross.?match|second (iv|line)')),P('ถามแพ้ยา ยาละลายลิ่มเลือด ดูข้อห้าม','แพ้ยา|ไม่ฉีก','allerg|contraindic|anticoag'),P('ถุงมือปราศจากเชื้อ','ปราศจากเชื้อ','steril|aseptic'),CR(P('ใส่ Foley catheter คาไว้','สายปัสสาวะ|สายสวน','foley')),
H('ใส่ก๊อซ',45),CR(P('Speculum เห็นปากมดลูกและจุดเลือดออก','เห็นปากมดลูก','speculum')),P('เช็ดลิ่มเลือดก่อน','เช็ดลิ่มเลือด|เช็ดเลือด','clean|swab|clot'),P('Vaselined gauze ม้วนยาว ไม่ใช่หลายชิ้น','ม้วนยาว','vaselin|roll'),CR(P('ชั้นแรกกดที่ขั้วติ่ง/เติม fornix','กดแนบขั้ว|กดตรงแผล','fornix')),CR(P('แน่นเป็นชั้นจากในออกนอก','เป็นชั้น|แน่น','layer|tight|firm')),P('ถอย speculum พร้อมอัด','ถอย speculum','withdraw'),P('ผูกต่อ นับ และเหลือปลาย','นับ|เหลือปลาย','count|tail|\\bknot'),
H('หลังใส่',20),CR(P('เฝ้าดูว่าเลือดหยุด','เลือดซึม|เฝ้า','observe|no bleeding')),P('V/S ซ้ำ และดูยอดมดลูก','V/S ซ้ำ|ยอดมดลูก','vital|fundus'),P('บันทึกจำนวนและเวลา ส่งชิ้นเนื้อ','บันทึก|พยาธิ','record|patholog|formalin')],
gray='5 Vaginal packing • ผู้ป่วยทำ polypectomy แล้ว vaginal bleeding มาก'),
sub('How would you manage the patient after the packing?',4,
'<b>1. Admit เฝ้าใกล้ชิด</b> (เสียเลือด 350 mL ชีพจร 112)<br>• Bed rest, <b>NPO ไว้ก่อน</b>เผื่อเข้าห้องผ่าตัด<br>• <b>V/S ทุก 15 นาที × 4 → 30 นาที × 2 → ทุก 1 ชม.</b> ดูแผ่นรอง ยอดมดลูก และปัสสาวะ ≥ 0.5 mL/kg/ชม.<br>'
'<b>2. สารน้ำและเลือด</b><br>• <b>RLS 1,000 mL IV load</b> ราว 500 mL แล้วปรับตาม V/S ต่อ 120 mL/ชม.<br>• CBC ตอนนี้และ<b>ซ้ำใน 6 ชม.</b>, PT/INR · G/M PRC 2 U ให้เมื่อ <b>Hb &lt; 7</b> หรือยังเลือดออก/ไม่คงที่<br>'
'<b>3. ยา</b><br>• <b>Tranexamic acid 1 g IV ช้าใน 10 นาที</b> แล้ว q 8 h จนเลือดหยุด (ไม่มีประวัติลิ่มเลือดอุดตัน)<br>• Paracetamol 500 mg 1 tab PO q 6 h prn เมื่อกินได้ · เลี่ยง NSAIDs และ aspirin<br>• <b>ยาปฏิชีวนะป้องกัน</b>ตามที่ MDCU สอน เลือกตัวยาหลังถามแพ้ยา<br>'
'<b>4. เอาก๊อซออกใน 12–24 ชม. โดยแพทย์</b><br>• ให้ยาแก้ปวดก่อน ดึงช้า ๆ <b>นับครบตามที่บันทึก</b> มีก๊อซใหม่และ speculum พร้อม ดูซ้ำว่าไม่ออก แล้วจึงถอด Foley<br>'
'<b>5. เลือดไม่หยุดหรือออกซ้ำ</b><br>• ตามอาจารย์ เข้าห้องผ่าตัด: <b>จี้หรือเย็บขั้วติ่งภายใต้ hysteroscopy</b>, Foley balloon กดในคอมดลูก · ไม่หยุดทำ uterine artery embolization ทางเลือกสุดท้ายคือ hysterectomy<br>'
'<b>6. หาสาเหตุและแนะนำ</b><br>• <b>ฟังผลชิ้นเนื้อ</b>: endocervical polyp, submucous myoma ที่ยื่นออกมา หรือมะเร็ง<br>• <b>TVS และพิจารณา endometrial biopsy</b> เพราะอายุเกิน 45 ปี · Pap smear/HPV ถ้าเกินกำหนด<br>'
'• “ห้ามดึงผ้าเอง กดเรียกเมื่อเลือดชุ่มแผ่น หน้ามืด ไข้ ปวดบีบท้องน้อย หลังกลับบ้าน<b>งดเพศสัมพันธ์และสวนล้าง 2 สัปดาห์</b> แล้วมาฟังผลนะคะ”',
'Packing ซื้อเวลา ไม่ได้ปิดหลอดเลือด แผนจึงต้องตอบสามเรื่อง คือ <b>เลือดยังออกไหม จะเอาออกเมื่อไร และจะทำอะไรถ้าออกอีก</b> · ชีพจร 112 กับเลือด 350 mL ต้อง admit ไม่ใช่เฝ้าสั้น ๆ แล้วกลับบ้าน · ค่า Hb แรกยังไม่ตกเพราะเลือดที่เหลือเข้มข้นเท่าเดิม จึงต้องเจาะซ้ำ · ก๊อซค้างนานเสี่ยง toxic shock และแผลกดทับ · ติ่งที่เลือดออกมากผิดปกติให้นึกถึง <b>submucous myoma ที่มีก้าน</b>ซึ่งต้นขั้วอยู่ในโพรงมดลูก การรักษาต่อจึงต่างกัน',
'ได้เต็ม = admit เฝ้า V/S และเลือดซึม + สารน้ำ CBC ซ้ำ จองเลือด + แพทย์เอาออกใน 12–24 ชั่วโมง + แผนเมื่อเลือดไม่หยุด + ฟังผลชิ้นเนื้อ · ได้บางส่วน = บอกแค่เวลาเอาออกกับยาแก้ปวด · ไม่ได้ = ให้กลับบ้านและดึงก๊อซออกเอง',
[CR(P('Admit เฝ้า V/S และเลือดซึม','นอนโรงพยาบาล|เฝ้า','admit|observe')),P('สารน้ำ CBC ซ้ำ จองเลือด','สารน้ำ|จองเลือด','\\bCBC|\\bRLS|PRC|G/M'),P('Tranexamic acid','ยาห้ามเลือด','tranexamic|\\bTXA'),P('ยาแก้ปวดและยาปฏิชีวนะ','ยาแก้ปวด|ยาปฏิชีวนะ','paracetamol|antibiotic'),CR(P('แพทย์เอาก๊อซออกใน 12–24 ชั่วโมง นับครบ','เอาก๊อซออก|เอาออก','(remove|off).{0,25}(12|24)')),CR(P('แผนเมื่อไม่หยุด: เย็บ/จี้ขั้ว balloon embolization','เข้าห้องผ่าตัด|เย็บขั้ว|จี้','hysteroscop|emboli|balloon|sutur')),CR(P('ส่งและฟังผลชิ้นเนื้อ','ผลชิ้นเนื้อ|พยาธิ','patholog|biopsy result')),P('หาสาเหตุในโพรงมดลูก','โพรงมดลูก','\\bTVS|endometrial|ultrasound'),P('คำแนะนำอาการที่ต้องเรียก/กลับมา','กดเรียก|หน้ามืด','warning|return')],
gray='บอกการ manage หลังจากทำ')]],
'หญิง 46 ปี เลือดออกมากหลังบิดติ่งเนื้อที่ปากมดลูก กดและทายาแล้วไม่หยุด ต้อง<b>อัดก๊อซให้ถึงขั้วติ่ง</b> แล้วตอบ<b>แผนดูแลต่อ</b> ซึ่งไฟล์เขียนเป็นคำสั่งแยกไว้อีกบรรทัด',
'ติ่งเนื้อปากมดลูกส่วนใหญ่มาจากเยื่อบุในคอมดลูกที่งอกยื่นออกมา มีแกนเป็นเนื้อเยื่อเกี่ยวพันกับหลอดเลือด ก้านบางบิดขาดแล้วหลอดเลือดเกลียวปิดตัวเอง เลือดจึงออกนิดเดียว แต่<b>ก้านหนามีหลอดเลือดแดงที่แรงดันสูงกว่า</b> และขั้วหดกลับเข้าไปในช่องที่มือกดไม่ถึง ติ่งที่เห็นอาจเป็นปลายของเนื้องอกกล้ามเนื้อที่ถูกมดลูกบีบไล่ลงมา ซึ่งต้นขั้วอยู่สูงกว่าที่คิด คำว่าเลือดออกมากในไฟล์จึงบอกสองอย่าง คือต้องห้ามเลือดเดี๋ยวนี้ และ<b>ต้องสงสัยชนิดของติ่ง</b> ช่องคลอดเป็นท่อที่ล้อมปากมดลูกไว้ เมื่ออัดก๊อซเต็ม แรงจะส่งจากทุกด้านไปที่ขั้ว เหมือนยัดผ้ารอบก๊อกที่รั่ว แรงนี้พอให้ลิ่มเลือดเกาะ แต่ลิ่มเลือดต้องใช้เวลาหลายชั่วโมงจึงแข็งแรง ดึงเร็วไปก็หลุด ทิ้งนานไปเชื้อก็โต กรอบ 12–24 ชั่วโมงมาจากสองเรื่องนี้ ช่วงที่ก๊อซอยู่ข้างใน ตาเรามองไม่เห็นแผล <b>ชีพจร ยอดมดลูก และ Hb จึงเป็นตาแทน</b> เมื่อเลือดหยุดแล้วยังเหลือคำถามว่าในโพรงมดลูกมีอะไรอีกไหม เพราะติ่งที่ปากมดลูกพบร่วมกับติ่งในโพรงได้ และวัย 46 ปีเยื่อบุผิดปกติพบได้แล้ว · ไฟล์เขียนว่า <b>"ผู้ป่วยทำ polypectomy แล้ว vaginal bleeding มาก"</b> และ <b>"บอกการ manage หลังจากทำ"</b> แต่ไฟล์ไม่มีเฉลย',
['ลงมืออัดก๊อซทันทีโดย<b>ไม่สนชีพจร 112</b> — ที่ถูกคือสั่งเปิดเส้นที่สอง เจาะเลือด และจองเลือด<b>ไปพร้อมกัน</b> เพราะเธอเริ่มเสียเลือดมากแล้ว',
'อัดแน่นเฉพาะ<b>ช่องคลอดส่วนล่าง</b> — ที่ถูกคือชั้นแรกต้องแนบ<b>ขั้วติ่งที่ปากมดลูก</b> ไม่เช่นนั้นเลือดขังอยู่หลังก๊อซ',
'ตอบการดูแลว่า<b>ให้ยาแล้วกลับบ้าน พรุ่งนี้ดึงเอง</b> — ที่ถูกคือ admit และ<b>แพทย์เป็นคนเอาออก</b> วิธีกลับบ้านใช้กับคนที่ซึมน้อยและสัญญาณชีพปกติ',
'เลือดหยุดแล้ว<b>ทิ้งติ่งเนื้อ</b> — ที่ถูกคือใส่ 10% formalin ส่งตรวจทุกชิ้น เพราะ<b>มะเร็งบางรายหน้าตาเหมือนติ่งธรรมดา</b>',
'อัดก๊อซซ้ำไปเรื่อย ๆ เมื่อ<b>เลือดยังชุ่มผ่าน</b> — ที่ถูกคือตามอาจารย์และเข้าห้องผ่าตัด<b>จี้หรือเย็บขั้ว</b> เพราะเป็นหลอดเลือดแดงที่แรงกดเอาไม่อยู่'],
'สถานี packing ปีอื่นเริ่มจากก้อนมะเร็ง แต่ข้อนี้เป็น<b>ติ่งเนื้อที่เอาออกไปแล้ว</b> อย่าท่องแผนฉายแสงมาตอบ · แผ่นรองแห้งไม่ได้แปลว่าเลือดหยุด ปวดบีบท้องน้อยกับยอดมดลูกที่โตขึ้นบอกว่า<b>เลือดขังในโพรงมดลูก</b> · เห็นเส้นเลือดชัดเมื่อไร เย็บหรือจี้ดีกว่าอัด',
['แกน: <b>เปิดเส้น → Foley → เห็นขั้ว → ม้วนยาวแน่นจากใน → เหลือปลาย → เฝ้า → เอาออก 12–24 ชม.</b>',
'บันไดห้ามเลือดหลังตัดติ่ง: <b>กด → Monsel หรือ silver nitrate → จี้/เย็บขั้ว → pack → embolization</b>',
'ห้าม pack เมื่อ<b>ผนังช่องคลอดฉีกทะลุ</b> · เลือดหลังคลอดจากมดลูกไม่หดใช้ uterotonic ก่อน',
'เรียกแพทย์: เลือดชุ่มผ่านก๊อซ, <b>BP &lt; 90/60, PR &gt; 120</b>, ไข้ ≥ 38 °C, ปัสสาวะน้อย',
'ติ่งคอมดลูก: แดง นุ่ม ก้านบาง เลือดออกหลังร่วมเพศ · <b>myoma ยื่น: แข็ง ก้านหนา ปวดบีบ ประจำเดือนมาก</b>',
'กันไว้ก่อนตัด: ดูความหนาก้าน <b>ผูกหรือหนีบขั้วก่อน</b>ถ้าหนา และตัดในห้องผ่าตัดเมื่อสงสัย myoma'],
'<b>ไฟล์ไม่มีเฉลย</b> ความมั่นใจสูงเรื่องขั้นตอน packing เพราะตรงกับ CTA ของ MDCU · เวลาเอาออกแต่ละที่เขียน 12–24 หรือไม่เกิน 48 ชั่วโมง ตอนสอบตอบ <b>12–24 ชั่วโมง</b> · ยาปฏิชีวนะหลักฐานยังน้อย แต่ควรพูดเพราะเป็นแบบที่สอน · V/S เว็บแต่งให้เข้ากับคำว่าเลือดออกมาก',
'<b>"เส้น–ฉี่–เห็นขั้ว–อัด–หาง–เฝ้า"</b> · หลังทำ <b>"นอน น้ำ เลือด ยา ดึง ผล"</b>',
'MDCU Clinical Task Assessment 3-1 Vaginal Packing; Berek &amp; Novak\'s Gynecology 16th ed. (2020)',
['หลัง pack 4 ชั่วโมง แผ่นรองแห้ง แต่ปวดบีบ ยอดมดลูกโตขึ้น ชีพจร 124 → <b>เลือดขังในโพรงมดลูก</b> เปิดก๊อซและเข้าห้องผ่าตัด',
'ผลชิ้นเนื้อเป็น leiomyoma → <b>submucous myoma</b> นัด TVS หรือ hysteroscopy ตัดขั้วที่เหลือ',
'ติ่งก้านบาง ตัดแล้วซึม 5 mL ชีพจร 78 → <b>กดหรือทา Monsel solution</b> พอ ไม่ต้อง pack',
'ตัดติ่งขณะตั้งครรภ์ 14 สัปดาห์แล้วเลือดออกมาก → <b>กดและเย็บขั้ว</b> ปรึกษาสูติแพทย์ เลี่ยงสิ่งที่เข้าคอมดลูก'],
topic='proc',ex=1,proc=1,flag='⚠ ไฟล์จดแค่ชื่อหัตถการกับสถานการณ์หลัง polypectomy เว็บแต่งเคส สัญญาณชีพ และแผนการดูแล',
sp='จากไฟล์: ผู้ป่วยทำ polypectomy แล้วเลือดออกทางช่องคลอดมาก · ให้ทำ vaginal packing และบอกการดูแลหลังทำ<br>Claude แต่ง: อุปกรณ์ = bivalve speculum เจล ถุงมือปราศจากเชื้อ น้ำยาฆ่าเชื้อ สำลี packing forceps <b>vaselined gauze 2 ม้วน</b> กรรไกร Foley 16 Fr พร้อมถุง แผ่นรอง ขวด 10% formalin ที่มีติ่งเนื้อวางรอ<br>ตอบเมื่อถูกถาม: ไม่แพ้ยา ไม่แพ้ iodine ไม่มีโรคเลือด ไม่กินยาละลายลิ่มเลือด ไม่เคยมีลิ่มเลือดอุดตัน · ประจำเดือนมามากขึ้นใน 1 ปี ไม่ได้ตั้งครรภ์ · ยินยอมให้ทำ<br>ผลที่อาจารย์บอก: ผนังช่องคลอดไม่ฉีก <b>เลือดเอ่อจากขั้วที่ปากมดลูก</b> ไม่เห็นเส้นเลือด · ปัสสาวะใส 120 mL · ใช้ 1 ม้วนครึ่ง ต่อปม 1 ปม · ครบ 10 นาทีไม่มีเลือดซึม ยอดมดลูกไม่โต BP 108/70 mmHg PR 98/min · Hb 10.8 g/dL<br>คำถามที่อาจารย์อาจถาม: “ให้กลับบ้านได้ไหม” → ไม่ได้ เสียเลือดมากและชีพจรยังเร็ว · “เอาออกเมื่อไร ใครเอาออก” → 12–24 ชั่วโมง แพทย์เป็นคนเอาออก · “ถ้าดึงแล้วออกอีก” → อัดใหม่ แล้วจี้หรือเย็บขั้วในห้องผ่าตัด · ผู้ป่วยถาม “เป็นมะเร็งไหมคะ” → ส่วนใหญ่ไม่ใช่ แต่ต้องรอผลชิ้นเนื้อ')

m.Q('6',8,'Manikin — a 33-year-old woman attending a well-woman clinic',
'An examiner and a pelvic manikin are in the outpatient room. The manikin represents a 33-year-old married woman, P1 by vaginal delivery, who attends a well-woman clinic for a pelvic examination and a Pap smear. Her last Pap smear, 3 years ago, was normal. Her last menstrual period began 12 days ago, she uses condoms, and she has no symptoms, known disease or drug allergy. She has emptied her bladder, she is in the lithotomy position, and a female nurse is present. On the table are bivalve speculums of three sizes, clean gloves, normal saline, lubricating gel, gauze, a wooden spatula, an endocervical brush, a labeled vial of liquid-based cytology solution and a cytology request form. The examiner is observing.',
'A 33-year-old P1 without symptoms attends for a pelvic examination and Pap smear. Her last Pap smear 3 years ago was normal.',
'6 PV & PAP',
'<b>คีย์/บันทึกในไฟล์:</b> ไม่มีเฉลย ไฟล์จดแค่ชื่อสถานี "PV &amp; PAP"<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> แต่งผู้รับการตรวจ ประวัติคัดกรอง และอุปกรณ์ทั้งหมด · ไฟล์ไม่บอกว่าหุ่นมีรอยโรคหรือไม่ เว็บให้เป็นหุ่นปกติเพื่อฝึกลำดับให้ครบ · ขั้นตอนเขียนตาม CTA ของ MDCU ใช้ชุด liquid-based cytology · แยกเป็นสองข้อย่อย คะแนนเว็บแบ่ง 6 / 4',
[[sub('Demonstrate the external and speculum examinations and collect the Pap smear, explaining each step aloud.',6,
'<b>ก่อนตรวจ</b><br>1. “สวัสดีค่ะ หมอขอทราบชื่อกับวันเกิดนะคะ วันนี้จะตรวจภายในและเก็บเซลล์ปากมดลูก จะตึง ๆ ไม่ควรเจ็บ เจ็บบอกได้ หมอหยุดทันที <b>อนุญาตให้ตรวจนะคะ</b>” มีพยาบาลหญิงอยู่ด้วย<br>'
'2. ถามสั้น ๆ: ประจำเดือนครั้งสุดท้าย เลือดออกหลังร่วมเพศ ตกขาว และ <b>48 ชั่วโมงที่ผ่านมาสวนล้าง เหน็บยา หรือร่วมเพศไหม</b><br>3. คลุมผ้า จัดไฟ ถอดแหวนนาฬิกา ล้างมือ <b>สวมถุงมือสะอาด</b><br>'
'<b>ตรวจภายนอก</b><br>4. “หมอจะแตะที่ต้นขาก่อนนะคะ” ดู mons pubis, labia, perineum, รอบทวารหนัก <b>คลำต่อมน้ำเหลืองขาหนีบ</b><br>5. แหวก labia minora ดู clitoris, urethra, introitus คลำ <b>Bartholin gland</b> ที่ 4 และ 8 นาฬิกา ให้เบ่งดูผนังหย่อน<br>'
'<b>Speculum</b><br>6. เลือกขนาดกลาง ลองกลไกกาง–ล็อก หล่อลื่นด้วย<b>น้ำเกลือ ไม่ใช้เจล</b><br>7. ให้หายใจออกและเบ่งลงก้นเบา ๆ สอด<b>เอียง 45 องศา กดไปทางผนังหลัง</b> ครึ่งทางหมุนเป็นแนวขวาง ดันจนสุดแล้วกาง เห็นปากมดลูกทั้งหมดจึงล็อก<br>8. รายงาน “ผนังช่องคลอดสีชมพู ตกขาวเล็กน้อยไม่มีกลิ่น <b>ปากมดลูกเรียบ ไม่มีก้อนหรือแผล</b>”<br>'
'<b>เก็บเซลล์</b><br>9. มูกมากให้ซับเบา ๆ ด้วยก๊อซ ไม่ถู<br>10. <b>Spatula</b> ปลายยาวเข้า os หมุนแนบ <b>squamocolumnar junction ครบ 360 องศา</b> แกว่งในขวดราว 10 ครั้ง<br>11. <b>Endocervical brush</b> สอดจนเหลือขนแปรงแถวล่าง หมุนทางเดียว <b>¼–½ รอบ</b> แกว่งในขวด 10 ครั้ง<br>12. ปิดฝาแน่น <b>ตรวจชื่อ HN บนขวดกับใบส่ง</b> เขียนอายุ LMP วิธีคุมกำเนิด ผลครั้งก่อน<br>'
'<b>ถอด speculum</b><br>13. คลายล็อก ถอยพ้นปากมดลูกก่อนแล้วค่อยหุบ หมุนเอียงออก ดูผนังช่องคลอดหน้าและหลังระหว่างถอย',
'มะเร็งปากมดลูกเริ่มที่ <b>transformation zone</b> การหมุนให้ครบรอบจึงสำคัญกว่าการขูดแรง · brush เก็บเซลล์ในคลองซึ่ง spatula เข้าไม่ถึง ทำทีหลังเพราะ<b>เลือดออกง่าย</b> เลือดที่บังเซลล์ทำให้ผลอ่านไม่ได้ · เจลมากเกินปนในขวดลดจำนวนเซลล์ที่อ่านได้ น้ำเกลือจึงปลอดภัยกว่า · กดไปทางผนังหลังเพราะผนังหน้ามี urethra ซึ่งเจ็บง่าย · ดูปากมดลูกก่อนเก็บเซลล์เสมอ เพราะ<b>เห็นก้อนต้องเปลี่ยนเป็น biopsy</b> · LMP วันที่ 12 เหมาะ เพราะไม่มีเลือดประจำเดือนปน',
'ได้เต็ม = ขออนุญาต + ภายนอก + speculum ถูกวิธีจนเห็นปากมดลูก + spatula 360 องศา + brush + ติดฉลาก · ได้บางส่วน = เก็บเซลล์ครบแต่ข้ามภายนอก ใช้เจล หรือไม่ตรวจฉลาก · ไม่ได้ = เก็บเซลล์โดยไม่เห็นปากมดลูก หรือไม่ขออนุญาต',
[H('ก่อนตรวจ',20),CR(P('แนะนำตัว ขออนุญาต มีผู้ช่วยหญิง','อนุญาต|ยินยอม','consent|permission|chaperone')),P('ถาม LMP การสวนล้าง เหน็บยา','สวนล้าง|เหน็บยา','douch|\\bLMP'),P('ล้างมือ สวมถุงมือ คลุมผ้า','ถุงมือ|คลุมผ้า','glove|drape'),
H('ภายนอกและ speculum',40),P('ตรวจอวัยวะเพศภายนอกและขาหนีบ','ภายนอก|ขาหนีบ','external|inguinal'),P('Bartholin gland และ urethra','ต่อมบาร์โธลิน','bartholin|urethra'),P('หล่อลื่นด้วยน้ำเกลือ ไม่ใช้เจล','น้ำเกลือ|ไม่ใช้เจล','saline|no gel'),CR(P('สอด speculum เอียงแล้วหมุน จนเห็นปากมดลูก','เอียง|หมุนเป็นแนวขวาง','speculum|oblique')),P('รายงานผนังช่องคลอดและปากมดลูก','ปากมดลูกเรียบ|รายงาน','cervix|report'),
H('เก็บเซลล์',40),CR(P('Spatula รอบ squamocolumnar junction 360 องศา','360|ครบรอบ','spatula|squamocolumnar|transformation')),CR(P('Endocervical brush หมุน ¼–½ รอบ','แปรง','brush')),P('แกว่งเซลล์ในขวด','แกว่ง','rinse|swirl|vial'),CR(P('ตรวจชื่อ HN และใบส่ง','ชื่อ HN|ฉลาก','label|request')),P('ถอด speculum พ้นปากมดลูกก่อนหุบ','คลายล็อก|ค่อยหุบ','withdraw|remove')],
gray='6 PV & PAP'),
sub('Complete the pelvic examination with your hands, then report your findings and close the visit.',4,
'<b>Bimanual examination (PV)</b><br>1. ใส่เจลที่นิ้ว “หมอจะใช้นิ้วตรวจต่อ และกดหน้าท้องเบา ๆ นะคะ” สอดนิ้วชี้กับนิ้วกลาง อีกมือวางเหนือหัวหน่าว<br>'
'2. <b>ช่องคลอดและปากมดลูก</b>: ก้อน ความแข็ง โยกปากมดลูกดู <b>cervical motion tenderness</b><br>3. <b>มดลูก</b>: ดันปากมดลูกขึ้น กดหน้าท้องลงหา บอก<b>ขนาด ทิศ ผิว การเคลื่อนไหว กดเจ็บ</b><br>4. <b>ปีกมดลูกทั้งสองข้าง</b>: เลื่อนนิ้วไป lateral fornix มือบนกดจากข้างสะดือลงมาหากัน หาก้อนและกดเจ็บ<br>5. <b>Cul-de-sac</b>: โป่ง ปุ่มแข็ง เจ็บ<br>'
'6. บอกว่าจะทำ <b>rectovaginal examination</b> เมื่อสงสัยก้อน endometriosis หรือมะเร็ง ในรายนี้ไม่จำเป็น<br>7. ถอนนิ้ว ดูเลือดหรือตกขาวที่ถุงมือ<br>'
'<b>จบการตรวจ</b><br>8. เช็ดทำความสะอาด เอาขาลงพร้อมกัน <b>ให้แต่งตัวก่อนคุย</b> ทิ้งถุงมือ ล้างมือ<br>'
'9. <b>รายงาน</b>: “ภายนอกปกติ ปากมดลูกเรียบ โยกไม่เจ็บ มดลูกคว่ำหน้า ขนาดปกติ เคลื่อนไหวดี ปีกมดลูกไม่มีก้อน cul-de-sac ไม่เจ็บ เก็บ Pap smear แล้วค่ะ”<br>'
'10. บอกผู้รับการตรวจ: “ตรวจด้วยมือปกติค่ะ ส่วนเซลล์ต้องรอผล <b>นัดฟังผล 2–4 สัปดาห์</b> ผลปกติแล้วตรวจครั้งต่อไป<b>อีก 2 ปี หรืออีก 5 ปีถ้าใช้ HPV test</b>”<br>'
'11. “วันนี้อาจมีเลือดจาง ๆ 1–2 วัน ถ้าเลือดออกมาก ปวดท้อง มีไข้ หรือ<b>เลือดออกหลังร่วมเพศ</b> ให้มาก่อนนัดนะคะ” ถามข้อสงสัยแล้วบันทึก',
'PV ต้องทำ<b>หลังเก็บเซลล์</b> เพราะเจลและการคลำรบกวนตัวอย่าง · มือที่หน้าท้องเป็นมือที่หาอวัยวะ ส่วนนิ้วในช่องคลอดเป็นตัวดันขึ้นมาให้เจอ จึงต้องกดลึกพอแต่ช้า · รังไข่วัยเจริญพันธุ์คลำได้บ้างขนาดราวเม็ดอัลมอนด์ แต่<b>คลำได้หลังหมดระดูต้องตรวจต่อ</b> · โยกปากมดลูกเจ็บบอกการอักเสบของเยื่อบุช่องท้องในอุ้งเชิงกราน · คุยหลังแต่งตัวทำให้จำคำแนะนำได้และรักษาความเป็นส่วนตัว · รอบตรวจใช้ RTCOG 2564 ส่วน ACOG ให้ cytology ทุก 3 ปี หรือ HPV ทุก 5 ปีในวัย 30–65 ปี จึง<b>ไม่ตรงกัน</b>',
'ได้เต็ม = คลำปากมดลูก มดลูก ปีกมดลูกสองข้าง และ cul-de-sac + รายงานผล + นัดฟังผลและบอกรอบครั้งหน้า · ได้บางส่วน = ตรวจครบแต่ไม่รายงานหรือไม่นัด · ไม่ได้ = สอดนิ้วโดยไม่ใช้มือที่หน้าท้อง หรือบอกว่าผล Pap ปกติทันที',
[H('Bimanual',60),CR(P('ใช้สองมือ มือหน้าท้องช่วย','หน้าท้อง','bimanual')),P('ปากมดลูก: ก้อนและโยกเจ็บ','โยกปากมดลูก|โยกไม่เจ็บ','motion tenderness|cervi'),CR(P('มดลูก: ขนาด ทิศ การเคลื่อนไหว กดเจ็บ','ขนาด','uter(us|ine).{0,20}(size|position)')),CR(P('ปีกมดลูกทั้งสองข้าง','ปีกมดลูก','adnexa')),P('Cul-de-sac','ถุงหลังมดลูก','cul.?de.?sac'),
H('จบการตรวจ',40),P('ให้แต่งตัว ล้างมือ','แต่งตัว|ล้างมือ','dress'),CR(P('รายงานสิ่งที่ตรวจพบ','รายงาน','report|normal')),P('นัดฟังผล Pap smear','ฟังผล','result|follow'),P('รอบคัดกรองครั้งต่อไป','อีก 2 ปี|อีก 5 ปี','interval|every'),P('อาการที่ต้องมาก่อนนัด','เลือดออก(มาก|หลัง)','postcoital|bleeding')],
gray='6 PV & PAP')]],
'หญิง 33 ปีไม่มีอาการ มาตรวจประจำ สถานีวัด<b>ลำดับ ภายนอก → speculum → Pap smear → PV</b> ให้ครบใน 4 นาที พร้อมพูดทุกขั้นและ<b>รายงานผลกับนัดฟังผล</b> ไม่มีรอยโรคให้พบ คะแนนจึงอยู่ที่ความครบ',
'เชื้อ HPV ชอบเซลล์ที่กำลังแบ่งตัวตรงรอยต่อระหว่างเยื่อบุแบน ๆ ด้านนอกกับเยื่อบุต่อมด้านใน รอยต่อนี้เลื่อนตามอายุ วัยมีประจำเดือนและหลังคลอดมักเห็นอยู่ด้านนอก พอใกล้หมดระดูจะหดเข้าไปในคลอง <b>เครื่องมือสองชิ้นจึงแบ่งงานกัน</b> แผ่นไม้ดูแลด้านนอก แปรงดูแลด้านใน เชื้อที่ค้างอยู่หลายปีค่อย ๆ เปลี่ยนเซลล์ไปทีละขั้น ช่วงนี้ไม่มีอาการและตาเปล่ามองไม่เห็น การเก็บเซลล์เป็นรอบจึงจับได้ก่อนเป็นมะเร็ง และ<b>พลาดครั้งหนึ่งยังจับได้รอบหน้า</b> ตราบใดที่มาตามนัด ส่วนการคลำด้วยมือไม่ได้หามะเร็งระยะต้น แต่ตอบเรื่องมดลูกโต ก้อนที่รังไข่ และการอักเสบ ทั้งสองอย่างจึงแทนกันไม่ได้ เหมือนตรวจบ้านที่ต้องดูทั้งผิวผนังและเคาะโครงสร้าง ลำดับดู เก็บ แล้วค่อยคลำ ถูกวางไว้เพื่อไม่ให้ขั้นหลังทำลายตัวอย่างของขั้นก่อน ส่วนการพูดคุยตลอดไม่ใช่มารยาทอย่างเดียว คนที่เกร็งกล้ามเนื้อพื้นเชิงกรานจะเจ็บและคลำไม่ได้ผล คนที่เจ็บหรืออายในครั้งแรกมักไม่กลับมาอีก การตรวจที่นุ่มนวลจึงเป็นส่วนหนึ่งของการป้องกันมะเร็งด้วย · <b>ไฟล์ไม่มีเฉลย</b> จดไว้เพียง <b>"PV &amp; PAP"</b>',
['ทำ <b>PV ก่อน</b>ตามลำดับคำในชื่อสถานี — ที่ถูกคือ<b>เก็บ Pap smear ให้เสร็จก่อนคลำ</b> เพราะเจลและเลือดทำให้อ่านเซลล์ไม่ได้',
'ป้ายเซลล์จาก<b>ผนังช่องคลอดหรือ posterior fornix</b> — ที่ถูกคือ <b>squamocolumnar junction</b> เซลล์จากผนังใช้ดูตกขาว ไม่ได้ใช้คัดกรองมะเร็ง',
'หมุน brush <b>หลายรอบให้ได้เซลล์มาก ๆ</b> — ที่ถูกคือ ¼–½ รอบ หมุนมากแล้ว<b>เลือดบังเซลล์</b> จนต้องนัดมาเก็บใหม่',
'<b>หุบ speculum ทั้งที่ยังคาอยู่ที่ปากมดลูก</b> — ที่ถูกคือถอยพ้นก่อนแล้วจึงหุบ มิฉะนั้นใบจะหนีบปากมดลูกหรือผนังช่องคลอด',
'บอกผู้รับการตรวจว่า<b>ไม่เป็นมะเร็งแน่นอน</b> — ที่ถูกคือบอกว่า<b>ตาเห็นปกติ แต่ต้องรอผลเซลล์</b> แล้วนัดวันฟังผล'],
'ทำเงียบ ๆ บนหุ่นแล้วอาจารย์<b>ไม่รู้ว่าตรวจอะไร</b> ให้พูดสิ่งที่เห็นและคลำทุกขั้น · หุ่นบางตัวใส่รอยโรคไว้ <b>เห็นก้อนเมื่อไรเปลี่ยนเป็นตัดชิ้นเนื้อ</b> ไม่ฝืนทำ Pap ให้จบ · ถุงน้ำสีเหลืองนวลเล็ก ๆ ที่ปากมดลูกเป็น Nabothian cyst ไม่ต้องรักษา',
['แกน: <b>ขอ → ดูนอก → ส่อง → ป้าย 360 → แปรงครึ่งรอบ → คลำ → รายงาน → นัด</b>',
'เลื่อนเก็บเซลล์เมื่อ<b>มีประจำเดือนมากหรือติดเชื้อชัด</b> · ก่อนตรวจ 48 ชั่วโมงงดสวนล้าง เหน็บยา ร่วมเพศ',
'รอบคัดกรอง RTCOG 2564: <b>cytology ทุก 2 ปี หรือ HPV ทุก 5 ปี</b>',
'ASC-US อายุ ≥ 25: <b>reflex HPV</b> บวก → colposcopy ลบ → ตรวจอีก 3 ปี · LSIL ≥ 25 → colposcopy',
'HSIL หรือ ASC-H: <b>colposcopy + ECC</b> ไม่ใช่ทำ Pap ซ้ำ',
'ผลคลำปกติ: มดลูกยาวราว 7–8 cm <b>ผิวเรียบ เคลื่อนได้ ไม่เจ็บ</b> · ตึงแน่นติดไปด้านหลังและเจ็บ cul-de-sac นึกถึง endometriosis',
'ผิวขรุขระโตแข็ง = <b>myoma</b> · โตสม่ำเสมอ นุ่ม ประจำเดือนขาด = ตรวจการตั้งครรภ์ก่อนเสมอ'],
'<b>ไฟล์ไม่มีเฉลย</b> ความมั่นใจสูงเรื่องลำดับและวิธีเก็บเซลล์ เพราะตรงกับ CTA ของ MDCU · ไม่แน่ใจว่าหุ่นจริงมีรอยโรคหรือไม่ เพราะปีเดียวกันโรเตอื่นมีก้อนซ่อนอยู่ ตอนสอบ<b>พูดผลของปากมดลูกก่อนหยิบ spatula</b> แล้วเลือกทางต่อ',
'<b>"นอก–ส่อง–ป้าย–แปรง–คลำ–บอก–นัด"</b> · ไม้ 360 องศา แปรงครึ่งรอบ <b>เก็บก่อนคลำ</b>',
'MDCU Clinical Task Assessment: Pelvic Examination &amp; Pap smear; แนวทาง RTCOG GY 64-017 การคัดกรองมะเร็งปากมดลูก (2564) และ GY 64-020 ผลคัดกรองผิดปกติ (2564)',
['เปิด speculum แล้วพบก้อน 2 cm เลือดออกเมื่อแตะ → <b>cervical punch biopsy</b> แล้วทำ PV ร่วมกับ PR',
'ผลกลับมาว่า unsatisfactory เพราะเลือดบัง → <b>นัดเก็บใหม่</b> ไม่แปลว่าปกติหรือผิดปกติ',
'โยกปากมดลูกเจ็บมาก ไข้ 38.6 °C ตกขาวเป็นหนอง → <b>PID</b> เก็บตรวจเชื้อ เริ่มยาปฏิชีวนะ เลื่อน Pap smear',
'อายุ 58 ปี หลังหมดระดู คลำปีกมดลูกซ้ายได้ 4 cm → <b>ส่ง TVS และ CA-125</b> ไม่รอปีหน้า'],
topic='proc',ex=1,proc=1,flag='⚠ ไฟล์จดแค่ชื่อสถานี "PV &amp; PAP" เว็บแต่งเคส และให้หุ่นเป็นปกติ',
sp='จากไฟล์: สถานีชื่อ PV &amp; PAP ไม่มีรายละเอียดอื่น<br>Claude แต่ง: หุ่นเชิงกรานปกติ · บนโต๊ะมี bivalve speculum 3 ขนาด ถุงมือสะอาด น้ำเกลือ เจล ก๊อซ <b>wooden spatula, endocervical brush</b> ขวด liquid-based cytology ที่ติดชื่อแล้ว ใบส่งตรวจ<br>ตอบเมื่อถูกถาม: หญิง 33 ปี LMP 12 วันก่อน ประจำเดือนปกติ · ไม่มีเลือดออกหลังร่วมเพศ ตกขาวปกติ · <b>ไม่ได้สวนล้าง เหน็บยา หรือร่วมเพศใน 48 ชั่วโมง</b> · ไม่แพ้ยา · คลอดเอง 1 คน ใช้ถุงยาง · อนุญาตให้ตรวจ<br>ผลที่อาจารย์บอก: ภายนอกปกติ ขาหนีบไม่โต Bartholin คลำไม่ได้ เบ่งไม่หย่อน · ปากมดลูกสีชมพู เรียบ รูเปิดเป็นแนวขวาง มี Nabothian cyst 3 mm ที่ 10 นาฬิกา · มดลูกคว่ำหน้า ขนาดปกติ เคลื่อนไหวดี โยกไม่เจ็บ · ปีกมดลูกไม่มีก้อน<br>คำถามที่อาจารย์หรือผู้ป่วยอาจถาม: “ทำไมไม่ใช้เจล” → ปนตัวอย่าง อ่านเซลล์ยาก · “ตุ่มเหลืองคืออะไร” → ต่อมเมือกอุดตัน ไม่ใช่โรค · “ฉีดวัคซีน HPV แล้วยังต้องตรวจไหมคะ” → ต้องตรวจ เพราะวัคซีนไม่ครอบคลุมทุกสายพันธุ์ · “ต้องมาทุกปีไหม” → ผลปกติมาอีก 2 ปี หรือ 5 ปีถ้าใช้ HPV test')
m.save()
