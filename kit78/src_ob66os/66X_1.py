# ข้อสอบเก่า OSCE OB-GYN MDCU66 RoX ข้อ 1–6 (OALL หน้า 1)
from mlib import *
m=M('66X_1','osce','MDCU66','RoX','OALL')
def K(n,y0,y1):
  """แคปคีย์แล้วลบลายน้ำสีเทาจางให้เป็นพื้นขาว"""
  from PIL import Image
  crop('OALL',1,f'kos66_66X_1_{n}',y0,y1,.088,.499,dpi=200);p=R+f'img/kos66_66X_1_{n}.jpg'
  Image.open(p).convert('L').point(lambda v:255 if v>165 else int(v*.9)).save(p,quality=85)
K('2',.164,.296);K('3',.315,.446);K('4',.466,.559);K('6',.637,.750)

ANC=('A 36-year-old woman, G2P0-1-0-1, is at 34 weeks of gestation by first-trimester ultrasound. She came to the labor room 5 hours ago with regular labor pain; you are the doctor on duty.<br>'
'<table><tr><th>Sheet 1</th><th>First visit, 10 weeks</th></tr>'
'<tr><td>History</td><td>Vaginal birth at 32 weeks 4 years ago, 1,700 g. This pregnancy followed transfer of one embryo</td></tr>'
'<tr><td>Body</td><td>150 cm, 41 kg before pregnancy</td></tr>'
'<tr><td>Tests</td><td>Hb 10.4 g/dL, MCV 74 fL; O Rh positive; HBsAg positive; HIV, VDRL negative. Hb typing: patient EA, E 27%; husband A<sub>2</sub>A, A<sub>2</sub> 2.6%. Urine culture: group B streptococcus &gt; 100,000 CFU/mL</td></tr></table>'
'<table><tr><th>Sheet 2</th><th>Weight (kg)</th><th>BP</th><th>Urine protein</th><th>Fundus (cm)</th></tr>'
'<tr><td>16 wk</td><td>42</td><td>102/64</td><td>negative</td><td>19</td></tr>'
'<tr><td>28 wk (Hb 9.8, ferritin 8 ng/mL)</td><td>46</td><td>110/70</td><td>negative</td><td>32</td></tr>'
'<tr><td>34 wk</td><td>48</td><td>144/92, then 146/94 after 4 h</td><td>2+</td><td>37</td></tr></table>'
'<table><tr><th>Yellow sheet</th><th>Ultrasound</th></tr>'
'<tr><td>12 wk</td><td>Two fetuses, one placenta, thin membrane with T sign</td></tr>'
'<tr><td>34 wk</td><td>A (lower): buttocks first, 2,150 g, deepest pocket 4.5 cm. B: transverse, 1,560 g, pocket 3 cm (10th percentile 1,950 g). Placenta posterior, high</td></tr></table>'
'No headache. Contractions every 3 min, cervix 3 cm, 80% effaced, membranes intact, FHR category I. Platelets, creatinine and AST are normal.')
m.Q('1',1,'Written case — three antenatal sheets of a woman in the labor room',ANC,ANC,
'จากใบฝากครรภ์ครั้งแรก ใบฝากครรภ์ครั้งที่ 2 เป็นต้นไป และใบสีเหลือง (ผลอัลตราซาวน์) ของ รพ.จุฬาฯ หากท่านเป็นแพทย์ที่อยู่ห้องคลอดในตอนนั้น จงเขียนปัญหาทั้งหมดของผู้ป่วย รายนี้',
'<b>คีย์/บันทึกในไฟล์:</b> ไม่มีเฉลย มีแต่โจทย์ · หัวไฟล์เขียนว่า "OSCE 12 ข้อ ข้อละ 4 นาที"<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> ไฟล์ไม่ได้แปะใบฝากครรภ์ทั้งสามใบและไม่บอกว่ามีปัญหาอะไร เว็บแต่งข้อมูลในตารางทุกค่า ให้มีปัญหา 14 ข้อ และให้เธออยู่ห้องคลอดตามโจทย์ · คะแนนเว็บแบ่งเอง',
[[sub('List all the problems and risk factors this woman has at this moment, using diagnostic terms.',10,
'<b>ก. ปัญหาเฉียบพลันในห้องคลอด (2 ข้อ)</b><br>1. <b>Preterm labor</b> ที่ 34 สัปดาห์ (หดทุก 3 นาที เปิด 3 cm บาง 80%)<br>2. <b>Preeclampsia without severe features</b> (144/92 และ 146/94 ห่างกัน 4 ชั่วโมง, protein 2+, เพิ่งสูงหลัง 20 สัปดาห์)<br>'
'<b>ข. จากใบเหลือง (3 ข้อ)</b><br>3. <b>Monochorionic diamniotic (MCDA) twin pregnancy</b><br>4. <b>Malpresentation</b>: twin A breech, twin B transverse lie<br>5. <b>Selective fetal growth restriction ของ twin B</b> (1,560 g &lt; P10, น้ำหนักต่างกัน 27%)<br>'
'<b>ค. จากใบฝากครรภ์ครั้งแรก (7 ข้อ)</b><br>6. <b>Advanced maternal age</b> (36 ปี)<br>7. <b>Previous preterm birth</b> (32 สัปดาห์)<br>8. <b>Pregnancy after infertility treatment (IVF)</b><br>9. <b>Underweight</b> (BMI 41 ÷ 1.5² = 18.2)<br>10. <b>Hepatitis B carrier</b> (HBsAg positive)<br>11. <b>Hb E trait</b> (สามีปกติ จึงไม่ใช่คู่เสี่ยง)<br>12. <b>GBS bacteriuria</b> → ต้องได้ยาปฏิชีวนะระหว่างคลอด<br>'
'<b>ง. จากใบครั้งที่ 2 เป็นต้นไป (2 ข้อ)</b><br>13. <b>Iron deficiency anemia</b> (Hb 9.8, ferritin 8)<br>14. <b>Inadequate weight gain</b> (41 → 48 = 7 kg)<br>'
'สิ่งที่ปกติ ไม่ต้องเขียน: ตำแหน่งรก, น้ำคร่ำทั้งสองถุง, FHR, เกล็ดเลือด, ไต, ตับ, HIV, VDRL',
'คำว่า<b>แพทย์ห้องคลอด</b>เปลี่ยนวิธีเรียง เรื่องที่ต้องลงมือในชั่วโมงนี้อยู่บนสุด · เส้นตัดที่ใช้: อายุ ≥ 35 · BMI &lt; 18.5 · Hb &lt; 11/10.5/11 g/dL ไตรมาส 1/2/3 · ferritin &lt; 15 · preterm labor = หดสม่ำเสมอร่วมกับปากมดลูกเปลี่ยนหรือเปิด ≥ 2 cm (RTCOG 2567) · <b>T sign</b> = เยื่อบางไม่มีเนื้อรกแทรก จึงเป็นรกเดียวกัน · น้ำหนักต่างคิดจาก (2,150 − 1,560) ÷ 2,150 = 27% เกิน 25% · แอ่งน้ำ 4.5 และ 3.0 cm ปกติทั้งคู่ จึง<b>ไม่ใช่ twin-twin transfusion</b> ซึ่งต้อง &lt; 2 และ &gt; 8 cm',
'ได้เต็ม = ครบเป็นชื่อการวินิจฉัย และมี preterm labor, preeclampsia กับ MCDA twin อยู่ต้นรายการ · ได้บางส่วน = เขียนค่าดิบ เช่น BP 144/92 หรือเขียนแค่ twins · ไม่ได้ = ไล่แต่ใบครั้งแรก พลาดปัญหาที่กำลังเกิดในห้องคลอด',
[H('ปัญหาเฉียบพลัน',30),CR(P('Preterm labor','เจ็บครรภ์(คลอด)?ก่อนกำหนด','preterm labou?r')),CR(P('Preeclampsia (without severe features)','ครรภ์เป็นพิษ','pre-?eclampsia')),
H('ใบเหลือง',30),CR(P('MCDA twin pregnancy','แฝด','twin|\\bMCDA|monochorionic')),P('Malpresentation: twin A breech / twin B transverse','ท่าก้น|ท่าขวาง','breech|malpresent|transverse'),P('Selective FGR / discordant growth ของ twin B','โตช้า','growth restrict|\\bs?FGR|IUGR|discordan'),
H('ใบครั้งแรก',28),P('Advanced maternal age','อายุมาก','advanced maternal age|elderly'),P('Previous preterm birth','เคยคลอดก่อนกำหนด','previous preterm|prior preterm|history of preterm'),P('IVF / infertility','เด็กหลอดแก้ว|มีบุตรยาก','\\bIVF|infertil|\\bART\\b'),P('Underweight','น้ำหนักน้อย|ผอม','underweight|low BMI'),P('Hepatitis B carrier','พาหะไวรัสตับอักเสบบี','hepatitis B|\\bHBV|HBsAg'),P('Hb E trait','พาหะฮีโมโกลบินอี','Hb ?E trait|heterozygous Hb ?E'),P('GBS bacteriuria / colonization','เชื้อ GBS','\\bGBS|group B strep'),
H('ใบครั้งต่อ ๆ ไป',12),P('Iron deficiency anemia','ซีด|โลหิตจาง','an(a)?emia'),P('Inadequate weight gain','น้ำหนักขึ้นน้อย','weight gain')],
gray='จงเขียนปัญหาทั้งหมดของผู้ป่วย รายนี้')]],
'หญิง 36 ปี เจ็บครรภ์ที่ 34 สัปดาห์ มีใบฝากครรภ์สามใบ งานคือ<b>แปลทุกบรรทัดเป็นชื่อปัญหา</b> ในฐานะหมอห้องคลอด จึงต้อง<b>เอาเรื่องที่กำลังเกิดขึ้นไว้บนสุด</b> แล้วค่อยไล่ความเสี่ยงเดิม',
'ใบสามใบนี้ต่อกันเป็นเรื่องเดียว ตัวอ่อนหนึ่งตัวที่ย้ายกลับไปแบ่งเป็นสองหลังเปลือกนอกที่จะกลายเป็นรกก่อตัวแล้ว (วันที่ 4–8) แฝดจึง<b>ใช้รกแผ่นเดียวแต่แยกถุง</b> เนื้อรกที่แบ่งให้สองคนไม่เท่ากัน คนที่ได้ส่วนน้อยจึงโตช้า ส่วนมดลูกที่ยืดเร็วกว่าครรภ์เดี่ยวเริ่มบีบตัวก่อนเวลา ซ้ำกับประวัติที่เคยคลอด 32 สัปดาห์มาแล้ว มวลรกที่มากขึ้นยังปล่อยสารที่ทำร้ายผนังหลอดเลือดแม่ ความดันจึงขึ้นพร้อมโปรตีนในปัสสาวะ <b>สามเรื่องใหญ่มีรากเดียวกันคือครรภ์แฝด</b> อีกด้านคือแม่ผอม น้ำหนักขึ้นน้อย และเหล็กหมด ทั้งที่ต้องเลี้ยงทารกสองคน เธอจึงเริ่มการคลอดด้วยเลือดสำรองต่ำ ขณะที่มดลูกซึ่งยืดมากมักล้าหลังคลอดและเสียเลือดมากกว่าครรภ์เดี่ยว นี่คือเหตุที่หมอห้องคลอดต้องรู้ค่า Hb ก่อนใคร ข้อมูลที่ดูเก่าอย่างเชื้อในปัสสาวะตอน 10 สัปดาห์กลับเป็นคำสั่งของวันนี้ เพราะเชื้อปริมาณนั้นบอกว่า<b>ช่องคลอดมีเชื้ออยู่มาก</b>และจะถึงตัวทารกตอนคลอด แม้เคยรักษาจนปัสสาวะสะอาดแล้วก็ไม่ต้องเพาะเชื้อซ้ำ ถือว่าเป็นพาหะไปตลอดครรภ์นี้ · <b>ไฟล์ไม่มีเฉลย</b> เขียนเพียงว่า <b>"จงเขียนปัญหาทั้งหมด"</b>',
['เขียน <b>twin-twin transfusion syndrome</b> เพราะรกเดียวและตัวไม่เท่ากัน — จะถูกถ้าเป็นแฝดที่ถุงหนึ่งน้ำลึกสุด <b>&lt; 2 cm อีกถุง &gt; 8 cm</b> แต่ทั้งสองถุงของเธอปกติ',
'เขียน <b>gestational hypertension</b> — จะถูกถ้าเป็นหญิงที่ความดันสูงหลัง 20 สัปดาห์โดย<b>ไม่มีโปรตีนในปัสสาวะ</b>และผลเลือดปกติ',
'เขียน <b>couple at risk for thalassemia disease</b> — จะถูกถ้าสามีเป็น<b>พาหะ β-thalassemia (Hb A<sub>2</sub> &gt; 3.5%)</b> สามีของเธอ Hb A<sub>2</sub> 2.6% จึงปกติ',
'เขียน <b>dichorionic twins</b> เพราะเห็นเยื่อกั้นสองถุง — จะถูกถ้าภาพ 12 สัปดาห์เห็น<b>เนื้อรกแทรกเป็นรูปสามเหลี่ยม (lambda sign)</b> ที่โคนเยื่อกั้น หรือทารกต่างเพศกัน'],
'<b>ใบเหลืองไม่เขียนคำว่าแฝดให้</b> ต้องอ่านจาก two fetuses แล้วระบุชนิดรกด้วย คำว่า twins อย่างเดียวยังไม่ครบ · ความดันของวันนี้ซ่อนอยู่แถวสุดท้าย ถ้าอ่านแค่ใบครั้งแรกจะไม่เห็น · ยอดมดลูก 37 cm มากกว่าอายุครรภ์เพราะแฝด <b>ไม่ใช่ความผิดปกติอีกข้อ</b>',
['แกน: <b>กำลังเกิด → ตัวเด็กและรก → โรคแม่ → ประวัติ → เลือด</b> แล้วใส่ตัวเลขในวงเล็บ',
'ทางคลอด: แฝดคนแรก<b>ไม่ใช่ท่าศีรษะ → cesarean section</b>',
'ที่ 34 สัปดาห์ไม่ยับยั้งการคลอด และไม่ต้องให้ MgSO<sub>4</sub> เพื่อสมองทารก (ใช้เมื่อ &lt; 32 สัปดาห์) · steroid พิจารณาได้ถ้ายังไม่เคยได้ · เฝ้า<b>อาการนำก่อนชัก</b>ทุกชั่วโมง',
'GBS: <b>penicillin G 5 ล้านยูนิต IV แล้ว 2.5–3 ล้านยูนิตทุก 4 ชั่วโมง</b>จนคลอด',
'ซีดและมดลูกยืดมาก: จองเลือด เปิดเส้นสองเส้น เตรียม <b>oxytocin และ TXA</b> · <b>เลี่ยง methylergometrine</b> เพราะความดันสูง',
'ทารกสองคนได้ <b>HBIG และวัคซีนตับอักเสบบีภายใน 12 ชั่วโมง</b> · กุมารแพทย์สองทีม',
'ความดันถึง <b>160/110</b> เมื่อไร กลายเป็น severe features → ให้ MgSO<sub>4</sub> และลดความดันทันที ตรวจเกล็ดเลือด ตับ ไตซ้ำ'],
'<b>ไฟล์ไม่มีใบและไม่มีเฉลย ทุกค่าเว็บแต่ง</b> จึงมั่นใจต่ำว่าจะตรงใบจริง แต่มั่นใจสูงเรื่องเกณฑ์แต่ละข้อ · ใบจริงอาจเป็นครรภ์เดี่ยวที่เสี่ยงคนละแบบ ตอนสอบ<b>อ่านแถวสุดท้ายของใบต่อเนื่องและใบเหลืองก่อน</b> แล้วจึงย้อนไปใบแรก',
'<b>"เจ็บ ดัน แฝด ขวาง เล็ก"</b> = เรื่องด่วน 5 ข้อ · <b>"แก่ ก่อน หลอด ผอม บี อี จีบีเอส"</b> · <b>"ซีด ไม่ขึ้น"</b>',
'แนวทาง RTCOG OB 67-035 คลอดก่อนกำหนด (2567), OB 66-029 การดูแลฝากครรภ์ (2566), OB 68-039 โลหิตจาง (2568); Williams Obstetrics 26th ed. (2022) บท Multifetal Pregnancy',
['ใบเดียวกัน แต่ twin A ท่าศีรษะ twin B ท่าขวาง น้ำหนักใกล้กัน → <b>คลอดทางช่องคลอดได้</b> แล้วหมุนหรือดึงเท้าคนที่สอง',
'แอ่งน้ำ 1 cm กับ 9 cm ที่ 20 สัปดาห์ → <b>twin-twin transfusion</b> ส่งทำ laser',
'เจ็บครรภ์แบบเดียวกันที่ 29 สัปดาห์ → <b>steroid, nifedipine, MgSO<sub>4</sub></b> และยา GBS',
'เธอ BP 168/112 ปวดศีรษะ → <b>MgSO<sub>4</sub> + hydralazine หรือ labetalol</b> ให้ความดันคงที่แล้วผ่าคลอด'],
topic='case',long=True,flag='⚠ ไฟล์มีแต่โจทย์ ไม่มีใบฝากครรภ์ ใบ ultrasound และเฉลย · เว็บแต่งตารางและเฉลยทั้งหมด')

m.Q('2',1,'Electronic fetal monitoring — a second labor at 8 cm with ruptured membranes',
'A 32-year-old married Thai woman, G2P1, at 39 weeks of gestation has had labor pain for 8 hours. Her membranes ruptured spontaneously 4 hours ago with about 80 mL of clear fluid. On vaginal examination, the cervix is 8 cm dilated and 90% effaced, and the head is at station +1. She has received no oxytocin, opioid or epidural. Her BP is 116/72 mmHg, PR 84/min and BT 36.9 °C. An electronic fetal monitoring tracing is shown.',
'A 32-year-old G2P1 at 39 weeks is 8 cm dilated, station +1, with clear fluid for 4 hours and no drugs given. Her tracing is shown.',
'หญิงไทยคู่ 32 ปี G2P1 GA 39 weeks เจ็บครรภ์มา 8 ชม. ถุงน้ำคร่ำแตกเองเมื่อ 4 ชม. ก่อน น้ำคร่ำใสดี 80 cc ตรวจ PV dilate 8 cm, eff 90%, station +1 ติด EFM ได้ดังภาพ 1. จงบรรยาย tracing 2. จงวินิจฉัย tracing [ตอบ: early deceleration หรือ EFM cat I] 3. บอกสาเหตุที่พบได้บ่อยที่สุดของ tracing แบบนี้ 4. tracing นี้จัดเป็น reassuring หรือ non-reassuring',
'<b>คีย์/บันทึกในไฟล์:</b> ข้อ 2 [ตอบ: early deceleration หรือ EFM cat I] · ข้อ 1, 3 และ 4 ไม่ได้จดคำตอบ<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> ไฟล์เขียนว่า "ได้ดังภาพ" แต่ไม่ได้แปะภาพ เว็บเขียนคำบรรยายแถบให้ตรงกับคำตอบ ตัวเลข baseline, variability และช่วงห่างการบีบตัวเว็บแต่งเอง · เติม V/S และว่าไม่ได้ยา · คะแนนเว็บแบ่ง 4/2.5/2/1.5',
[[sub('Describe this tracing systematically.',4,
'ไล่แถบล่างก่อนแล้วขึ้นแถบบน<br>1. <b>Uterine contraction</b>: สม่ำเสมอ <b>ทุก 3 นาที</b> นานราว 50 วินาที = 3–4 ครั้งใน 10 นาที คลายถึงเส้นฐาน ไม่มี tachysystole<br>2. <b>Baseline FHR 135 bpm</b> (ปกติ 110–160)<br>3. <b>Variability 10 bpm = moderate</b> (6–25)<br>4. <b>Acceleration</b>: มี 1 ครั้งระหว่างมดลูกคลาย<br>5. <b>Periodic change = early deceleration</b>: ค่อย ๆ ลงใช้เวลา ≥ 30 วินาที เหลือราว 115 bpm <b>จุดต่ำสุดตรงกับยอด contraction</b> แล้วค่อย ๆ กลับพร้อมกับที่มดลูกคลาย รูปเหมือนกันทุกครั้ง<br>6. <b>ไม่มี</b> late, variable หรือ prolonged deceleration',
'แถบล่างมาก่อนเพราะ<b>ชนิดของ deceleration นิยามจากความสัมพันธ์กับการบีบตัว</b> ไม่รู้ว่ายอดอยู่ตรงไหนก็เรียกชื่อไม่ได้ · baseline อ่านเป็นค่าเฉลี่ยใน 10 นาทีโดยตัดช่วงที่ขึ้นหรือลงออก ปัดเป็นเลขลงท้าย 0 หรือ 5 · variability วัดยอดถึงท้องของรอยหยัก<b>ในช่วงที่มดลูกพัก</b> ไม่วัดตอนเส้นกำลังลง · การเขียนสิ่งที่ไม่มีก็ได้คะแนน เพราะการไม่มี late และ variable เป็นเงื่อนไขของ Category I',
'ได้เต็ม = contraction + baseline + variability + acceleration + deceleration พร้อมบอกว่าจุดต่ำสุดตรงยอด · ได้บางส่วน = บอกชนิด deceleration แต่ขาดตัวเลข baseline หรือ variability · ไม่ได้ = อ่านเป็น late หรือ variable',
[P('Contraction สม่ำเสมอทุก 3 นาที','ทุก 3 นาที','3 ?min|contraction'),CR(P('Baseline 135 bpm','พื้นฐาน.{0,10}13','baseline.{0,15}13')),P('Moderate variability','ความแปรปรวน','variability|moderate'),P('บอกเรื่อง acceleration','ช่วงเร่ง','accelerat'),CR(P('ลงช้า จุดต่ำสุดตรงยอด contraction = early deceleration','ตรงกับยอด|ตรงยอด','early decel|mirror')),P('ไม่มี late หรือ variable deceleration','ไม่มี.{0,10}late','no late|no variable')],
gray='1. จงบรรยาย tracing'),
sub('What is your diagnosis of this tracing?',2.5,
'<b>Early deceleration = EFM Category I (normal tracing)</b><br>ครบเกณฑ์ Category I ทุกข้อ<br>• baseline 135 อยู่ใน 110–160<br>• variability 10 bpm = moderate<br>• <b>ไม่มี late และไม่มี variable deceleration</b><br>• early deceleration และ acceleration มีหรือไม่มีก็ยังเป็น Category I',
'ไฟล์ให้ตอบ<b>อย่างใดอย่างหนึ่งก็ได้</b> แต่เขียนคู่กันปลอดภัยกว่า เพราะชื่อแรกบอกลักษณะ ชื่อหลังบอกความหมาย · ระบบสามกลุ่มจัดจาก baseline, variability และ deceleration รวมกัน · <b>Category III</b> คือ absent variability ร่วมกับ recurrent late, recurrent variable หรือ bradycardia หรือเป็น sinusoidal · ทุกอย่างที่ไม่เข้าสองกลุ่มนี้เป็น Category II · early deceleration เป็นการช้าลงชนิดเดียวที่ไม่ทำให้หลุดจาก Category I',
'ได้เต็ม = early deceleration หรือ EFM Category I (เขียนคู่กันดีที่สุด) · ได้บางส่วน = ตอบว่า deceleration โดยไม่ระบุชนิด · ไม่ได้ = late deceleration, Category II หรือ III',
[CR(P('Early deceleration หรือ Category I','กลุ่ม(ที่)? ?1','early decel|cat(egory)?\\.? ?(I|1)\\b')),P('ให้เหตุผลตามเกณฑ์ Category I','ครบเกณฑ์','110|moderate|no late')],
gray='2. จงวินิจฉัย tracing [ตอบ: early deceleration หรือ EFM cat I]',key='early deceleration หรือ EFM cat I',kimg=['kos66_66X_1_2']),
sub('What is the most common cause of this tracing pattern?',2,
'<b>Fetal head compression</b> (ศีรษะทารกถูกกดขณะมดลูกบีบตัว)<br>มดลูกบีบ → ศีรษะถูกกดกับปากมดลูกและเชิงกราน → ความดันในกะโหลกขึ้นชั่วครู่ → <b>vagus nerve ทำงาน</b> → หัวใจช้าลง → มดลูกคลาย หัวใจกลับเท่าเดิม<br>หลักฐานในเคส: เปิด 8 cm, <b>station +1</b> และไม่มีถุงน้ำรองศีรษะแล้ว',
'เป็น<b>รีเฟล็กซ์ของเส้นประสาท</b> จึงเริ่มและจบพร้อมแรงกด ไม่มีช่วงรอเหมือนภาวะขาดออกซิเจน · พบมากช่วงปากมดลูกใกล้เปิดหมดและตอนเบ่ง เพราะศีรษะลงลึกและถูกบีบรอบด้าน · เทียบกับชนิดอื่น: <b>variable มาจากสายสะดือถูกกด</b> ส่วน late มาจากรกแลกเปลี่ยนออกซิเจนไม่พอ ซึ่งต้องรอให้ออกซิเจนในเลือดลูกตกก่อน เส้นจึงลงหลังยอดเสมอ',
'ได้เต็ม = fetal head compression · ได้บางส่วน = vagal stimulation โดยไม่บอกว่าศีรษะถูกกด · ไม่ได้ = cord compression หรือ uteroplacental insufficiency',
[CR(P('Fetal head compression','ศีรษะ.{0,15}ถูกกด|กดศีรษะ','head compress')),P('ผ่าน vagus nerve','เวกัส','vag')],
gray='3. บอกสาเหตุที่พบได้บ่อยที่สุดของ tracing แบบนี้'),
sub('Is this tracing reassuring or non-reassuring, and what would you do next?',1.5,
'<b>Reassuring</b><br>1. <b>ดำเนินการคลอดต่อ</b> ไม่ต้องให้ oxygen ไม่ต้องพลิกตัวเพื่อแก้กราฟ ไม่ต้องผ่าคลอด<br>2. เตรียมคลอดได้เลย เพราะเป็นครรภ์หลังและเปิด 8 cm แล้ว<br>3. เฝ้า FHR ทุก <b>30 นาที</b> และทุก <b>15 นาที</b>เมื่อเปิดหมด ตรวจภายในเมื่ออยากเบ่ง<br>4. อ่านใหม่ทันทีเมื่อจุดต่ำสุดเลื่อนไปหลังยอด เส้นแคบ ≤ 5 bpm น้ำคร่ำมีขี้เทา หรือเลือดออก',
'Moderate variability บอกว่าสมองทารกได้ออกซิเจนพอใน<b>ขณะนั้น</b> จึงเรียก reassuring ได้โดยไม่ต้องรอ acceleration · early deceleration ไม่สัมพันธ์กับเลือดเป็นกรด จึงไม่มีอะไรให้แก้ · คำว่า reassuring เป็นคำเก่า ให้เขียน <b>Category I</b> กำกับ · ความถี่ 30/15 นาทีเป็นของหญิงเสี่ยงต่ำ ถ้าเสี่ยงสูงใช้ 15/5 นาที (RTCOG 2563)',
'ได้เต็ม = reassuring และให้คลอดต่อ · ได้บางส่วน = ตอบ reassuring แต่สั่งแก้ไขเหมือนกราฟผิดปกติ · ไม่ได้ = non-reassuring',
[CR(P('Reassuring','น่าไว้ใจ','(^|[^-n])reassuring')),P('ให้คลอดต่อและเฝ้า FHR','คลอดต่อ|เฝ้า','continue|monitor')],
gray='4. tracing นี้จัดเป็น reassuring หรือ non-reassuring')]],
'ครรภ์หลัง 39 สัปดาห์ เปิด 8 cm ศีรษะลงถึง +1 และน้ำแตกแล้ว มีแถบ EFM หนึ่งแผ่น ถามสี่ข้อต่อกันคือ<b>บรรยาย วินิจฉัย สาเหตุ และ reassuring หรือไม่</b> ตรวจภายในเป็นเบาะแสว่า<b>ศีรษะกำลังถูกกด</b>',
'หลักคิดคือถามว่า<b>เส้นหัวใจลงพร้อมแรงบีบ หรือรอให้แรงบีบผ่านไปก่อน</b> การลงพร้อมกันเหมือนกดกริ่งแล้วไฟติดทันที แปลว่ามีสายตรงจากแรงกดไปถึงหัวใจ ซึ่งก็คือเส้นประสาท ถ้าเป็นเรื่องออกซิเจน ต้องมีเวลาให้เลือดที่ค้างในรกถูกใช้จนหมดก่อน เส้นจึงลงช้ากว่าเสมอ และกลับช้ากว่าด้วยเพราะต้องรอเลือดใหม่ไหลเข้ารก กราฟแผ่นนี้ลงและขึ้นเป็นภาพกลับหัวของโหนกมดลูกทุกครั้ง คำตอบจึงไม่ใช่เรื่องขาดออกซิเจน เมื่อย้อนดูเคส ศีรษะผ่านระดับ ischial spine แล้ว น้ำคร่ำไหลออกไปส่วนหนึ่งจึงไม่มีเบาะรอง แรงบีบจึงลงที่กะโหลกเต็มที่ <b>ข้อมูลตรวจภายในจึงทำนายกราฟไว้ล่วงหน้า</b> น้ำใสยังบอกว่าไม่มีขี้เทาที่ชวนให้กังวล ครรภ์หลังที่เปิด 8 cm ศีรษะมักลงเร็ว รูปนี้จึงอาจเห็นชัดขึ้นเรื่อย ๆ จนคลอดโดยยังปกติ สิ่งที่ทำให้มั่นใจที่สุดคือเส้นที่ยังหยักดีระหว่างมดลูกพัก เพราะเส้นหยักเกิดจากสมองส่วนที่ไวต่อการขาดออกซิเจน ถ้าสมองส่วนนั้นยังทำงาน การลงสั้น ๆ เพียง 20 ครั้งต่อนาทีก็ไม่ใช่สัญญาณอันตราย · ไฟล์จดเฉพาะข้อสองว่า <b>"early deceleration หรือ EFM cat I"</b> ข้ออื่นไม่มีเฉลย',
['ตอบ <b>late deceleration</b> เพราะเส้นลงช้าและเกิดทุกครั้ง — จะถูกถ้าเป็นแถบที่จุดต่ำสุดมา<b>หลังยอด contraction</b> เช่น หญิงครรภ์เป็นพิษที่รกทำงานไม่ดี',
'ตอบ <b>variable deceleration จากสายสะดือ</b> เพราะน้ำเดินแล้ว — จะถูกถ้าเป็นเส้นที่<b>ดิ่งลงภายใน 30 วินาที</b> รูปตัว V และแต่ละครั้งไม่เหมือนกัน',
'ตอบ <b>Category II</b> เพราะเห็น deceleration — จะถูกถ้าเป็นแถบที่มี <b>variable หรือ late เป็นครั้งคราว</b> หรือเส้นแกว่ง ≤ 5 bpm',
'ตอบ <b>non-reassuring แล้วให้ oxygen กับพลิกตัว</b> — จะถูกถ้าเป็น recurrent late deceleration หลัง epidural ที่<b>ความดันแม่ตก</b>'],
'ข้อแรกถามให้<b>บรรยาย ไม่ใช่วินิจฉัย</b> เขียนคำว่า early deceleration คำเดียวได้คะแนนไม่ครบ ต้องมีเลข baseline, variability และระยะห่าง contraction · เลข <b>80 cc คือปริมาณน้ำคร่ำที่ไหลออก</b> ไม่ใช่ภาวะน้ำคร่ำน้อย อย่าโยงไปหาสายสะดือถูกกด',
['แกน: <b>ลงพร้อมบีบ ขึ้นพร้อมคลาย = early = ศีรษะถูกกด = ปกติ</b>',
'ลำดับอ่าน: contraction → baseline → variability → accel → decel → <b>Category</b> → แผน',
'ลงช้าหรือเร็ว: onset ถึงจุดต่ำสุด <b>≥ 30 วินาที</b> = early หรือ late · &lt; 30 วินาที = variable',
'Prolonged deceleration = ลง ≥ 15 bpm นาน <b>2–10 นาที</b> · เกิน 10 นาทีคือ baseline ใหม่',
'Category II: หาเหตุ <b>นอนตะแคง ให้สารน้ำ หยุด oxytocin</b> ตรวจสายสะดือย้อย กระตุ้นศีรษะทารก ถ้ามี acceleration แปลว่ายังไม่เป็นกรด',
'Category III: แก้พร้อมเตรียมคลอด ไม่ดีขึ้นให้<b>คลอดทางที่เร็วที่สุด</b>',
'Early ที่เกิดตอนเปิดน้อยและศีรษะยังสูง ให้ตรวจซ้ำว่า<b>อ่านชนิดผิดหรือไม่</b>'],
'<b>เห็นด้วยกับไฟล์ ความมั่นใจสูง</b> ข้อ 1, 3 และ 4 ไฟล์ไม่ได้จด แต่คำตอบตามมาจากคีย์ข้อ 2 และตรงกับสถานีเดียวกันของ MDCU67 · แถบจริงในปีนั้นจดว่าเส้นแกว่งค่อนข้างแคบ ตอนสอบ<b>วัดตัวเลขเอง</b> ถ้า ≤ 5 bpm ให้ตอบ Category II',
'<b>"พร้อม–หลัง–แหลม"</b> = early จากศีรษะ · late จากรก · variable จากสายสะดือ',
'RTCOG OB 63-025 การเฝ้าระวังทารกในครรภ์ระยะคลอด (2563); ACOG Clinical Practice Guideline No. 10 Intrapartum Fetal Heart Rate Monitoring (2025)',
['เปิดหมด เบ่งอยู่ เส้นลงเร็วรูปตัว V เหลือ 80 ทุกครั้ง → <b>recurrent variable deceleration</b> Category II ตรวจสายสะดือและเปลี่ยนท่า',
'แถบเดียวกันแต่หดทุก 90 วินาทีระหว่างได้ oxytocin → มี <b>tachysystole</b> ลดหรือหยุดยาแม้ FHR ยังดี',
'เส้นเป็นคลื่นเรียบเท่ากัน 4 รอบต่อนาทีนาน 20 นาที → <b>sinusoidal = Category III</b> นึกถึงทารกซีด',
'FHR 175 นาน 15 นาที แม่ไข้ 38.4 °C → <b>fetal tachycardia</b> สงสัย intraamniotic infection'],
topic='efm',flag='⚠ ไฟล์ไม่มีรูป tracing เว็บแต่งคำบรรยายแถบ และเฉลยข้อ 1, 3, 4 เอง',
imgAlt='แถบ EFM ยาว 20 นาที · แถบล่าง (มดลูก): โหนกมนสูงใกล้เคียงกัน ห่างกันลูกละ 3 นาที กว้างราว 50 วินาที ระหว่างลูกกลับถึงเส้นฐาน · แถบบน (หัวใจทารก): ช่วงที่มดลูกพักเส้นอยู่ราว 135 ครั้งต่อนาที มีรอยหยักสูงต่ำต่างกันราว 10 ครั้งต่อนาที มีช่วงพุ่งขึ้นถึง 155 นาน 20 วินาทีหนึ่งครั้ง · ทุกครั้งที่มีโหนก เส้นค่อย ๆ โค้งลงใช้เวลาราว 30 วินาที เหลือราว 115 ตรงกับยอดโหนกพอดี แล้วโค้งกลับมาที่ 135 พร้อมกับที่โหนกหมด ทุกลูกหน้าตาเหมือนกัน',
imgNeed='early deceleration EFM tracing baseline 135 moderate variability category I')

m.Q('3',1,'Written case — a mass at the cervix in a 40-year-old mother of three',
'A 40-year-old married Thai woman with three children has had vaginal bleeding for 2 months. A speculum examination is done, and a picture of the findings is shown. On rectovaginal examination, the parametrium is thickened on both sides, and on the right side it is attached to the lateral pelvic side wall.',
'A 40-year-old P3 has bled for 2 months. Her cervix is shown. Both parametria are thick; the right reaches the pelvic side wall.',
'หญิงไทยคู่ 40 ปี บุตร 3 คน มีเลือดออกทางช่องคลอดมา 2 เดือน ตรวจภายในพบดังรูป (ภาพตรวจ speculum พบก้อนใหญ่ๆ เต็มปากมดลูก) ตรวจ rectovaginal examination พบ parametrium หนาทั้งสองข้าง ข้างขวาชิด lateral pelvic sidewall 1. บอกขั้นตอนต่อไปที่สำคัญเพื่อการวินิจฉัยมา 1 ขั้นตอน 2. หากผลที่ได้ในข้อ 1. เป็น malignancy ให้บอก clinical diagnosis [ตอบ: cervical carcinoma stage IIIB] พร้อม investigation เบื้องต้นอื่นๆ เพิ่มเติม',
'<b>คีย์/บันทึกในไฟล์:</b> ข้อ 2 [ตอบ: cervical carcinoma stage IIIB] · ข้อ 1 และรายการ investigation ไม่ได้จดคำตอบ<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> ไฟล์ไม่ได้แปะรูป มีแค่วงเล็บว่าพบก้อนใหญ่เต็มปากมดลูก เว็บจึงใช้ภาพจากข้อเดียวกันของปี 68 RoB และไม่บอกในโจทย์ว่าเห็นอะไร · ข้อ 2 ของไฟล์ถามสองเรื่องในบรรทัดเดียว เว็บแยกเป็นสองข้อย่อย · ข้อมูลผู้ป่วยตามไฟล์ทั้งหมด · คะแนนเว็บแบ่งเอง 2.5/3/4.5',
[[sub('What is the single most important next step to establish the diagnosis?',2.5,
'<b>Cervical punch biopsy</b> ส่งตรวจพยาธิวิทยา<br>• ตัดจาก<b>ขอบก้อนที่ติดกับเนื้อดี</b> 2–3 ชิ้น ไม่เอาตรงกลางที่เป็นเนื้อตาย แช่ formalin<br>• เตรียมก๊อซและ <b>Monsel solution</b> ไว้ก่อนตัด เพราะก้อนเปราะเลือดออกง่าย ไม่หยุดให้ pack ช่องคลอด',
'มองเห็นก้อนแล้ว คำถามที่เหลือคือเป็นเนื้อชนิดใด มีแต่<b>ชิ้นเนื้อ</b>ที่ตอบได้ และทีมรักษาเริ่มฉายแสงไม่ได้ถ้าไม่มีผลนี้ · Pap smear เก็บแค่เซลล์ผิว ซึ่งในก้อนใหญ่มักเป็นเลือดกับเนื้อตาย จึง<b>ให้ผลลบลวงได้</b> · conization ใช้กับรอยโรคที่มองไม่เห็นหรือสงสัยลุกลามระดับกล้องจุลทรรศน์ ทำในก้อนใหญ่จะเสียเลือดมากโดยไม่ได้ข้อมูลเพิ่ม · MRI บอกขอบเขตแต่<b>ไม่บอกชนิดเซลล์</b> จึงทำหลังตัดชิ้นเนื้อ',
'ได้เต็ม = punch biopsy ของปากมดลูก · ได้บางส่วน = เขียนว่าตัดชิ้นเนื้อโดยไม่ระบุตำแหน่ง · ไม่ได้ = Pap smear, HPV test, colposcopy, MRI หรือขูดมดลูก',
[CR(P('Cervical punch biopsy','ตัดชิ้นเนื้อ','biops')),P('ตัดขอบก้อน เลี่ยงเนื้อตาย','ขอบก้อน','edge|margin|necro'),P('เตรียมห้ามเลือด','ห้ามเลือด|ก๊อซ','monsel|pack')],
gray='1. บอกขั้นตอนต่อไปที่สำคัญเพื่อการวินิจฉัยมา 1 ขั้นตอน'),
sub('If that result shows malignancy, what is the clinical diagnosis, including the stage?',3,
'<b>Cervical carcinoma, FIGO stage IIIB</b> (เขียนว่า at least IIIB จนกว่าผลภาพจะครบ)<br>• มะเร็งปฐมภูมิอยู่ที่<b>ปากมดลูก</b><br>• parametrium หนาสองข้าง = พ้นปากมดลูกออกด้านข้างแล้ว<br>• <b>ข้างขวาติด lateral pelvic side wall</b> = เกณฑ์ของ IIIB แม้ข้างซ้ายยังไม่ถึง',
'ระยะตัดสินจาก<b>จุดที่โรคไปไกลที่สุด</b> ไม่ใช่จากขนาดก้อนหรือจำนวนข้างที่เป็น · FIGO 2018: IIA ลามช่องคลอด 2/3 บน · IIB เข้า parametrium แต่ยังไม่ถึงผนัง · IIIA ถึงช่องคลอด 1/3 ล่าง · <b>IIIB ถึงผนังเชิงกราน หรือมี hydronephrosis/ไตไม่ทำงานจากก้อน</b> · IIIC มีต่อมน้ำเหลือง · IVA เข้าเยื่อบุกระเพาะปัสสาวะหรือ rectum · IVB แพร่ไกล · การตรวจทางทวารหนักจำเป็น เพราะ PV ธรรมดาคลำ parametrium ได้ไม่ถึงผนัง',
'ได้เต็ม = cervical carcinoma stage IIIB · ได้บางส่วน = บอก cervical cancer แต่ไม่บอกระยะ หรือบอก IIB · ไม่ได้ = endometrial carcinoma, myoma หรือ cervical polyp',
[CR(P('Cervical carcinoma','มะเร็งปากมดลูก','cervical (carcinoma|cancer)|\\bca cervix')),CR(P('Stage IIIB','ระยะ\\s*(3|สาม)','III\\s?-?b|3b')),P('เหตุผล: ถึง pelvic side wall','ผนังเชิงกราน','side ?wall|pelvic wall')],
gray='2. หากผลที่ได้ในข้อ 1. เป็น malignancy ให้บอก clinical diagnosis',key='cervical carcinoma stage IIIB',kimg=['kos66_66X_1_3']),
sub('What other initial investigations would you request?',4.5,
'<b>1. ความพร้อมของผู้ป่วย</b><br>• <b>CBC</b> และหมู่เลือด: ซีดจากเลือดออก 2 เดือน<br>• <b>BUN, creatinine, electrolytes</b>: ท่อไตถูกกดไหม ให้ cisplatin ได้ไหม<br>• <b>LFT</b> · <b>anti-HIV</b> · UPT เพราะยังอยู่ในวัยเจริญพันธุ์<br>'
'<b>2. โรคไปถึงไหนในเชิงกราน</b><br>• <b>MRI pelvis</b>: ขนาดก้อน parametrium ผนังเชิงกราน<br>• <b>IVP</b> หรือ CT urography / ultrasound ไต: hydronephrosis<br>• <b>Cystoscopy</b> และ <b>proctoscopy</b>: เยื่อบุกระเพาะปัสสาวะและ rectum<br>'
'<b>3. โรคไปไกลไหม</b><br>• <b>CXR</b><br>• <b>CT chest–whole abdomen</b> หรือ PET/CT: ต่อมน้ำเหลือง pelvic และ para-aortic ตับ ปอด',
'ทุกตัวต้องตอบว่า<b>ผลนั้นเปลี่ยนอะไร</b> · Hb ต่ำทำให้เนื้องอกขาดออกซิเจนและตอบสนองต่อรังสีแย่ลง จึงแก้ก่อน · ท่อไตวิ่งผ่าน parametrium ข้างปากมดลูกพอดี ตันข้างเดียวอีกข้างยังทำงานแทน <b>Cr จึงปกติได้ทั้งที่ไตบวม</b> ต้องดูภาพเสมอ · ต่อมน้ำเหลือง para-aortic โตทำให้ต้องขยายขอบเขตฉายแสง · ตั้งแต่ FIGO 2018 ใช้ผลภาพจัดระยะได้ IVP และการส่องกล้องจึงทำ<b>เมื่อสงสัยหรือไม่มี MRI/CT</b> แต่ยังเป็นรายการที่ข้อสอบเก่าให้คะแนน',
'ได้เต็ม = เลือดครบ (CBC, BUN/Cr, LFT) + ดูทางเดินปัสสาวะ + cystoscopy/proctoscopy + CXR หรือ CT/MRI · ได้บางส่วน = มีแต่เลือดหรือมีแต่ภาพ · ไม่ได้ = Pap smear, colposcopy หรือ CA-125 เป็นคำตอบหลัก',
[H('เลือด',35),P('CBC','ความเข้มข้นเลือด','\\bcbc\\b'),CR(P('BUN, creatinine','ค่าไต','\\bbun\\b|\\bcr\\b|creatinine')),P('LFT','ค่าตับ','\\blft\\b|liver'),P('Anti-HIV','เอชไอวี','HIV'),
H('ในเชิงกราน',40),CR(P('ดู hydronephrosis: IVP, CT หรือ ultrasound ไต','ไตบวม','\\bivp\\b|hydroneph|urograph')),P('Cystoscopy','ส่องกล้องกระเพาะปัสสาวะ','cystoscop'),P('Proctoscopy / sigmoidoscopy','ส่องกล้องทวาร','proctoscop|sigmoidoscop'),P('MRI pelvis','เอ็มอาร์ไอ','\\bmri\\b'),
H('แพร่ไกล',25),P('CXR','เอกซเรย์ปอด','\\bcxr\\b|chest x'),P('CT หรือ PET/CT','เอกซเรย์คอมพิวเตอร์','\\bct\\b|\\bpet')],
gray='พร้อม investigation เบื้องต้นอื่นๆ เพิ่มเติม')]],
'หญิง 40 ปี เลือดออก 2 เดือน มีภาพ speculum กับผลตรวจทางทวารหนัก ถามสามอย่างคือ<b>ขั้นตอนเดียวที่ยืนยันโรค ระยะทางคลินิก และการตรวจก่อนรักษา</b> คำที่ให้คะแนนระยะคือ<b>ข้างขวาชิดผนังเชิงกราน</b>',
'ลองนึกภาพปากมดลูกเป็นเสากลางห้อง มี parametrium เป็นผ้าขึงไปหาผนังสองข้าง โรคที่โตจนพ้นเสาจะไหลไปตามผ้า ผ้านุ่มจึงแข็งหนา และเมื่อถึงผนังก้อนก็ถูกตรึง ขยับไม่ได้ <b>ท่อไตลอดอยู่ในผ้าผืนเดียวกัน</b> จึงถูกบีบก่อนที่ผู้ป่วยจะรู้ตัว ภาพนี้อธิบายคำถามทั้งสามข้อต่อกัน ก้อนที่เห็นกับตาต้องรู้ชนิดเซลล์ก่อน ระยะมาจากนิ้วที่คลำถึงผนัง และการตรวจต่อจากนั้นไล่ตามของที่อยู่รอบเสา คือท่อไตด้านข้าง กระเพาะปัสสาวะด้านหน้า และ rectum ด้านหลัง ระยะนี้เปลี่ยนการรักษาทันที เพราะผ่าตัดให้ได้ขอบเนื้อดีไม่ได้แล้ว ต้องใช้<b>รังสีร่วมกับ cisplatin</b> ยาตัวนี้ขับทางไตและเป็นพิษต่อไต ผล Cr จึงเป็นใบผ่านทาง ไม่ใช่การเจาะเลือดตามธรรมเนียม ต้นเรื่องคือ HPV ชนิดเสี่ยงสูงที่ค้างหลายปีโดยไม่มีใครตรวจพบ เลือดที่ออกสองเดือนจึงเป็นอาการช้า ไม่ใช่อาการแรกของโรค ก้อนที่งอกออกมามีเส้นเลือดใหม่ผนังบาง แตะเบา ๆ ก็ออก และปลายก้อนโตเร็วกว่าเลือดจะไปเลี้ยงจึงเปื่อยมีกลิ่น หญิงวัย 40 ปีมักคิดว่าเป็นรอบเดือนผิดปกติ <b>การเปิด speculum ตั้งแต่ครั้งแรกที่เลือดออกผิดปกติ</b>จึงเป็นโอกาสที่จะพบโรคก่อนถึงผนัง · ไฟล์จดไว้แค่ <b>"cervical carcinoma stage IIIB"</b> ส่วนขั้นตอนต่อไปและรายการตรวจไม่มีเฉลย',
['ตอบ <b>colposcopy</b> เป็นขั้นต่อไป — จะถูกถ้าเป็นหญิงที่ผลคัดกรองเป็น HSIL แต่<b>ปากมดลูกดูปกติ</b>ด้วยตาเปล่า ต้องใช้กล้องหาจุดตัด',
'ตอบ <b>fractional curettage</b> เพราะเลือดออกผิดปกติ — จะถูกถ้าเป็นหญิง 40 ปีที่ปากมดลูกปกติ <b>เยื่อบุโพรงหนา</b> และเก็บเนื้อด้วย Pipelle ไม่ได้',
'ให้ระยะ <b>IIB</b> — จะถูกถ้าเป็นก้อนที่ parametrium หนาแต่<b>ยังสอดนิ้วระหว่างก้อนกับผนังได้</b>ทั้งสองข้าง และไตไม่บวม',
'ให้ระยะ <b>IVA</b> เพราะก้อนใหญ่มาก — จะถูกถ้า<b>ชิ้นเนื้อจากเยื่อบุกระเพาะปัสสาวะหรือ rectum พบมะเร็ง</b> ขนาดก้อนไม่ใช่เกณฑ์ของระยะ IV'],
'ไฟล์ขอ<b>มา 1 ขั้นตอน</b> เขียนหลายอย่างเผื่อไว้ เช่น Pap smear + biopsy จะถูกมองว่าตัดสินใจไม่ได้ · ข้อสองมีสองคำถามซ่อนในบรรทัดเดียว หลายคนตอบระยะแล้ว<b>ลืมเขียนรายการตรวจ</b> · parametrium หนาจากการอักเสบก็มีได้ จึงต้องรอผลชิ้นเนื้อก่อนเรียกระยะ',
['แกน: <b>เห็นก้อน ตัดเลย → คลำถึงผนัง = IIIB → เลือด ไต กล้อง ภาพ → ฉายแสงพร้อมยา</b>',
'รักษา IIIB: <b>concurrent chemoradiation</b> = ฉายภายนอก + cisplatin รายสัปดาห์ 40 mg/m<sup>2</sup> + brachytherapy',
'ผ่าตัดเป็นหลักได้เฉพาะ<b>ก้อนจำกัดที่ปากมดลูกหรือ IIA1 ขนาดไม่เกิน 4 cm</b>',
'ก้อนเลือดออกมากวันนี้: <b>pack ช่องคลอด ให้เลือด</b> แล้วส่งฉายแสงห้ามเลือด ไม่รีบตัดมดลูก',
'ชนิดเซลล์: <b>squamous cell carcinoma พบมากที่สุด</b> รองลงมาคือ adenocarcinoma ซึ่งซ่อนในคอมดลูกได้ ปากมดลูกอาจดูโตแข็งโดยไม่มีแผล',
'ท่อไตตันสองข้าง: Cr สูง ปัสสาวะน้อย → <b>nephrostomy หรือ stent</b> ก่อนเริ่มยา',
'หลังรักษา: นัดทุก 3–6 เดือนใน 2 ปีแรก ตรวจ<b>เลือดออกซ้ำ ขาบวม ปวดหลัง</b>'],
'<b>เห็นด้วยกับไฟล์เรื่อง stage IIIB ความมั่นใจสูง</b> · อีกสองข้อไฟล์ไม่ได้จด เว็บตอบ punch biopsy และรายการตรวจให้ตรงกับเฉลยสถานีเดียวกันของ MDCU68 RoB · ตอนสอบเติมคำว่า <b>at least</b> และเขียน CBC, BUN, Cr, LFT, CXR, IVP, cystoscopy, proctoscopy ให้ครบก่อน แล้วค่อยต่อด้วย MRI กับ CT',
'<b>"ตัดก่อน ผนัง 3B"</b> แล้วไล่รอบเสา: <b>ข้าง = ไต · หน้า = กระเพาะ · หลัง = ทวาร · ไกล = ปอด</b>',
"FIGO Staging of Carcinoma of the Cervix Uteri (2018); Berek & Novak's Gynecology 16th ed. (2020)",
['ก้อน 2 cm อยู่ในปากมดลูก parametrium นุ่มสองข้าง อยากมีลูก → ระยะ <b>IB2</b> คุยเรื่อง radical hysterectomy หรือส่งศูนย์ที่ทำ fertility-sparing',
'PV คลำได้ก้อนลงถึงช่องคลอด 1/3 ล่าง parametrium ไม่ถึงผนัง → <b>IIIA</b>',
'ชิ้นเนื้อรายงานแค่ necrotic tissue แต่ก้อนชัด → <b>ตัดซ้ำที่ขอบก้อน</b> ไม่สรุปว่าปกติ',
'ครรภ์ 12 สัปดาห์พบก้อนแบบเดียวกัน → <b>punch biopsy ได้</b> แต่ไม่ทำ endocervical curettage และใช้ MRI แทน CT'],
topic='spot',flag='⚠ ไฟล์ไม่มีรูปปากมดลูก เว็บใช้ภาพจากปี 68 RoB ข้อ 6 · ขั้นตอนวินิจฉัยและรายการตรวจเว็บเฉลยเอง',
img='qos66_68B_1_6',
imgNote='ภาพจากข้อเดียวกันของปี 68 RoB เพราะไฟล์ปี 66 ไม่ได้แปะรูป')

m.Q('4',1,'Microscopy — discharge that returns despite vaginal tablets in a 45-year-old woman',
'A 45-year-old married Thai woman, P2, has had vaginal discharge on and off with itching of the vagina. She always buys vaginal tablets and treats herself; she last used them 3 days ago and is no better. She lives with her husband, who has no symptoms, and they do not use condoms. She drinks beer at weekends. She has no fever or abdominal pain, there is no cervical motion tenderness, her last period was 10 days ago and she has no drug allergy. An image of her fresh wet smear is shown.',
'A 45-year-old has on-and-off discharge and itching. Vaginal tablets 3 days ago did not help. Her fresh wet smear is shown.',
'หญิง 45 ปี ตกขาวเป็นๆ หายๆ และคันบริเวณช่องคลอด ซื้อยาเหน็บมาใช้เองตลอด ครั้งล่าสุดเมื่อ 3 วันก่อนไม่ดีขึ้น ทำ wet smear ได้ผลดังรูป 1. บรรยายสิ่งที่พบ 2. ให้การวินิจฉัย [ตอบ: Trichomoniasis] 3. ให้การรักษาและคำแนะนำ',
'<b>คีย์/บันทึกในไฟล์:</b> ข้อ 2 [ตอบ: Trichomoniasis] · ข้อ 1 และ 3 ไม่ได้จดคำตอบ<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> ไฟล์เขียนว่า "ได้ผลดังรูป" แต่ไม่ได้แปะรูป เว็บใช้ภาพตัวอย่างเรื่องเดียวกันจากไฟล์ R01 แทน และเขียนคำอ่านให้ตรงกับภาพนี้ · เติมสามี การดื่มเบียร์ LMP ไม่แพ้ยา และผลตรวจที่ปกติ เพื่อให้สั่งยาและให้คำแนะนำได้ · คะแนนเว็บแบ่งเอง 3/2/5',
[[sub('Describe the findings in this wet smear.',3,
'<b>Fresh saline wet smear กำลังขยายสูง</b><br>1. <b>Trichomonas vaginalis</b> ตรงที่ลูกศรชี้: ตัวรูปรีคล้ายลูกแพร์ เนื้อเป็นเม็ดละเอียด ใหญ่กว่าเม็ดเลือดขาว · <b>flagella</b> ที่ปลายด้านหนึ่งเห็นไม่ชัดในภาพนิ่ง ของสดเห็นว่ายกระตุก<br>2. <b>WBC หลายเซลล์</b>: กลม นิวเคลียสเป็นกลีบ<br>3. <b>Squamous epithelial cells</b>: แผ่นใหญ่ ยังเห็นเส้นขอบ นิวเคลียสเล็ก<br>4. <b>RBC</b>: ภาพนี้ไม่เห็นชัด สไลด์อื่นของโรคนี้อาจพบประปราย<br>ไม่พบ clue cell, budding yeast หรือ pseudohyphae',
'เริ่มจากสิ่งที่<b>ใหญ่และรู้จักแน่</b>คือ epithelial cell แล้วใช้เทียบขนาดตัวอื่น · ตัวเชื้อใหญ่กว่า WBC ไม่มาก จุดแยกคือรูปรี ปลายมีหาง และไม่มีนิวเคลียสเป็นกลีบ · การว่ายคือหลักฐานที่ชัดที่สุด แต่<b>หายไปเมื่อสไลด์เย็นหรือแห้ง</b> จึงต้องส่องภายใน 1 ชั่วโมง · หยด KOH จะทำลายตัวเชื้อ จึงใช้แผ่นน้ำเกลือดูโรคนี้ · เขียนสิ่งที่ไม่พบด้วย เพราะแปลว่าได้มองหาอีกสองโรคแล้ว',
'ได้เต็ม = trichomonad พร้อมรูปร่างหรือขนาดเทียบ WBC + WBC + epithelial cell · ได้บางส่วน = เขียนแต่ชื่อเชื้อ · ไม่ได้ = clue cell หรือ pseudohyphae',
[CR(P('Trichomonas: รูปรีหรือลูกแพร์ ใหญ่กว่า WBC','ทริโคโมแนส|ลูกแพร์|พยาธิในช่องคลอด','trichomon|flagell|trophozoite')),P('WBC หลายเซลล์','เม็ดเลือดขาว','\\bWBCs?\\b|white blood|\\bPMN'),P('Squamous epithelial cells','เยื่อบุ|เซลล์แบน','squamous|epitheli'),P('ไม่พบ clue cell หรือเชื้อรา','ไม่พบ','no clue|no (yeast|hypha)')],
gray='1. บรรยายสิ่งที่พบ'),
sub('What is the diagnosis of this patient?',2,
'<b>Vaginal trichomoniasis</b> จากเชื้อ <b>Trichomonas vaginalis</b> = <b>โรคติดต่อทางเพศสัมพันธ์</b><br>• เห็นตัวเชื้อในของสด = ยืนยันโรคได้เลย<br>• ยาเหน็บไม่หาย เพราะเชื้ออยู่นอกช่องคลอดด้วย และสามียังไม่ได้รักษา<br>• ไม่มีไข้ ไม่เจ็บเมื่อโยกปากมดลูก จึงไม่ใช่ PID',
'เชื้อนี้<b>เห็นเมื่อไรคือเป็นโรค</b> ต่างจาก Candida ซึ่งอยู่ในช่องคลอดคนปกติได้ · แต่สไลด์ลบตัดโรคไม่ได้ เพราะ wet smear ไวเพียง 44–68% ถ้ายังสงสัยให้ส่ง <b>NAAT</b> · ช่วยยืนยันด้วย pH &gt; 4.5 ส่วนเชื้อรา pH ≤ 4.5 · ติดเชื้อโดยไม่มีอาการได้นานเป็นเดือนถึงปี การพบในคู่สมรสจึง<b>บอกไม่ได้ว่าใครติดมาเมื่อไร</b> ต้องอธิบายก่อนที่คำว่าโรคติดต่อจะทำให้ทะเลาะกัน',
'ได้เต็ม = trichomoniasis หรือ Trichomonas vaginitis · ได้บางส่วน = vaginitis เฉย ๆ · ไม่ได้ = candidiasis, bacterial vaginosis หรือ PID',
[CR(P('Trichomoniasis','พยาธิในช่องคลอด|ทริโคโม','trichomon')),P('เป็นโรคติดต่อทางเพศสัมพันธ์','โรคติดต่อทางเพศ','\\bST[ID]\\b|sexually transmitted')],
gray='2. ให้การวินิจฉัย [ตอบ: Trichomoniasis]',key='Trichomoniasis',kimg=['kos66_66X_1_4']),
sub('Give the treatment and advice for this woman.',5,
'<b>ยา</b><br>1. <b>Metronidazole 400 mg 1 tab PO bid pc × 7 วัน (#14)</b><br>2. ทางเลือก: <b>metronidazole 2 g PO ครั้งเดียว</b> (400 mg 5 เม็ด) หรือ tinidazole 2 g PO ครั้งเดียว<br>3. <b>หยุดยาเหน็บที่ซื้อมา</b><br>'
'<b>สามี</b><br>4. <b>รักษาสามีพร้อมกันแม้ไม่มีอาการ</b>: metronidazole 2 g PO ครั้งเดียว<br>5. <b>งดเพศสัมพันธ์จนทั้งคู่กินยาครบและไม่มีอาการ</b><br>'
'<b>พูดกับเธอ</b><br>6. “<b>งดเหล้าเบียร์</b>ระหว่างกินยาและอีก 24 ชั่วโมงหลังเม็ดสุดท้ายนะคะ อาจหน้าแดง ใจสั่น อาเจียน” (ใช้ tinidazole งด 72 ชั่วโมง)<br>7. “ยาทำให้ขมปากคลื่นไส้ได้ กินหลังอาหาร และ<b>กินให้ครบ 7 วัน</b>แม้หายคันแล้ว”<br>8. “ตกขาวแต่ละโรคใช้ยาคนละตัว <b>คราวหน้าอย่าซื้อยาเอง</b> ให้มาตรวจก่อน” ไม่สวนล้างช่องคลอด<br>9. “เชื้ออยู่โดยไม่มีอาการได้นาน <b>ไม่ได้แปลว่าใครเพิ่งไปติดมา</b>ค่ะ”<br>'
'<b>ตรวจเพิ่มและติดตาม</b><br>10. เสนอตรวจ <b>anti-HIV, syphilis, HBsAg, NAAT หา GC/CT</b> และคัดกรองมะเร็งปากมดลูกถ้าถึงรอบ<br>11. ไม่ดีขึ้นใน 1 สัปดาห์ให้กลับมา · ตรวจซ้ำที่ <b>3 เดือน</b>',
'ยาต้อง<b>เข้ากระแสเลือด</b>จึงถึงเชื้อใน urethra และต่อมข้างท่อปัสสาวะ ยาเหน็บรวมทั้ง metronidazole gel จึงหายไม่ถึงเกณฑ์ · CDC 2021 แนะนำ 7 วันในหญิงเพราะล้มเหลวน้อยกว่าครั้งเดียว ส่วน RTCOG 2565 ให้เลือกได้ทั้งสองแบบ · ไม่รักษาสามี เธอจะติดซ้ำจากเตียงเดียวกัน · CDC 2021 ไม่บังคับงดเหล้าแล้วเพราะหลักฐานอ่อน แต่<b>ข้อสอบ MDCU ให้คะแนนข้อนี้</b>และฉลากยายังเขียนไว้ · โรคนี้เพิ่มโอกาสรับ HIV จึงต้องตรวจเลือด',
'ได้เต็ม = metronidazole ชนิดกินพร้อมขนาดและจำนวนวัน + รักษาคู่ + งดเพศสัมพันธ์ + งดเหล้า + ไม่ซื้อยาใช้เอง · ได้บางส่วน = ยาถูกแต่ขาดเรื่องสามี · ไม่ได้ = clotrimazole หรือให้ยาเหน็บต่อ',
[H('ยา',35),CR(P('Metronidazole ชนิดกิน ขนาดและระยะเวลาครบ','เมโทรนิดาโซล','metronidazole.{0,40}(400|500|2 ?g)|tinidazole')),P('กินให้ครบ','ให้ครบ|จนครบ','complete'),
H('คู่นอน',30),CR(P('รักษาสามีพร้อมกัน','รักษา(สามี|คู่|แฟน)','partner|husband')),P('งดเพศสัมพันธ์จนหายทั้งคู่','งดเพศสัมพันธ์|งดมีเพศสัมพันธ์','abstain|no sex'),
H('คำแนะนำ',35),P('งดเหล้า พร้อมเหตุผล','งดเหล้า|งดแอลกอฮอล์','alcohol|disulfiram'),P('ไม่ซื้อยาใช้เอง ไม่สวนล้าง','(อย่า|ไม่)ซื้อยา|สวนล้าง','self.?medicat|douch'),P('ตรวจโรคติดต่อทางเพศสัมพันธ์อื่น','ตรวจ.{0,12}(HIV|เลือด)','HIV|syphilis'),P('นัดติดตาม','ตรวจซ้ำ|กลับมา|นัด','follow.?up|retest')],
gray='3. ให้การรักษาและคำแนะนำ')]],
'หญิง 45 ปี ตกขาวและคันเป็น ๆ หาย ๆ รักษาเองด้วยยาเหน็บตลอดแล้วไม่หาย มีภาพ wet smear ให้อ่าน คำตอบคือ <b>trichomoniasis</b> คะแนนก้อนใหญ่อยู่ที่<b>ยากิน สามี และการเลิกซื้อยาเอง</b>',
'ประโยคว่า<b>ซื้อยาเหน็บมาใช้เองตลอด</b>เป็นเบาะแส ไม่ใช่แค่ฉากหลัง ยาเหน็บที่ร้านขายส่วนใหญ่ฆ่าเชื้อรา ถ้าเป็นเชื้อราจริงควรดีขึ้นใน 3 วัน การไม่ดีขึ้นจึงถามกลับว่าเชื้อคืออะไร โปรโตซัวตัวนี้ไม่มีผนังแบบเชื้อรา ยากลุ่ม azole สำหรับเชื้อราจึงแทบไม่มีผล มันเกาะเยื่อบุ ปล่อยเอนไซม์จนผิวถลอก ร่างกายส่งเม็ดเลือดขาวมาเต็ม จึงคัน แสบ และตกขาวมาก ส่วนที่ซ่อนในท่อปัสสาวะจะไหลกลับลงมาทุกครั้งที่อาการซา <b>วงจรนี้มีสองแหล่ง คือท่อปัสสาวะของเธอและตัวสามี</b> ซึ่งมักไม่มีอาการเพราะปัสสาวะชะเชื้อออกบางส่วน แผนที่ปิดได้ทั้งสองแหล่งมีทางเดียวคือยากินสองคนพร้อมกัน metronidazole ถูกเชื้อที่ไม่ใช้ออกซิเจนเปลี่ยนเป็นสารที่ทำลาย DNA เซลล์คนไม่เปลี่ยนยานี้จึงปลอดภัย วัย 45 ปียังเป็นช่วงที่ตกขาวเรื้อรังต้องนึกถึงปากมดลูกด้วย การเปิด speculum ดูจึง<b>ไม่ควรถูกแทนด้วยสไลด์แผ่นเดียว</b> ผิวที่ถลอกยังเป็นประตูให้ HIV เข้าได้ง่ายขึ้น และหญิงแต่งงานแล้วมักไม่ถูกถามเรื่องนี้ การเสนอตรวจเลือดจึงต้องพูดเป็นเรื่องปกติที่ทำกับทุกคนที่พบเชื้อนี้ · ไฟล์จดแค่ข้อสองว่า <b>"Trichomoniasis"</b> ข้อบรรยายและการรักษาไม่มีเฉลย',
['ตอบ <b>vulvovaginal candidiasis</b> เพราะคัน — จะถูกถ้าเป็นหญิงที่ตกขาวเป็นก้อนขาว และสไลด์เห็น<b>สาย pseudohyphae กับยีสต์แตกหน่อ</b> ไม่ใช่ตัวมีหางว่ายอยู่',
'ตอบ <b>bacterial vaginosis</b> — จะถูกถ้าเป็นหญิงที่ตกขาวบางสีเทากลิ่นคาว เซลล์เยื่อบุ<b>ขอบเลือนเพราะแบคทีเรียเกาะ</b> และแทบไม่มี WBC',
'ให้ <b>ยาเหน็บตัวใหม่ที่แรงกว่า</b> — จะถูกถ้าเป็น candidiasis ที่ใช้ยาเดิมไม่ครบ เช่น clotrimazole 100 mg ต่อให้ครบ 7 วัน <b>trichomoniasis ต้องใช้ยากิน</b>',
'รักษาเธอคนเดียวเพราะ<b>สามีไม่มีอาการ</b> — จะถูกถ้าเป็น bacterial vaginosis ครั้งแรก ซึ่งโดยทั่วไปไม่ต้องรักษาคู่ที่เป็นชาย'],
'โจทย์หน้าตานี้ในปีอื่น (หญิง 45 ปี คัน ใช้ยาเหน็บเอง) เคยเฉลยเป็น <b>candidiasis</b> อย่าจำคำตอบจากเรื่องเล่า ให้<b>ตัดสินจากสไลด์เท่านั้น</b> · ยาเหน็บเมื่อ 3 วันก่อนอาจทิ้งผงยาและผลึกไว้ในสไลด์ อย่านับเป็นเชื้อ และยาที่ค้างอยู่ทำให้ <b>pH แปลผลยาก</b>',
['แกน: <b>ตัวมีหาง → ยากิน → สองคนพร้อมกัน → งดเหล้า งดร่วม งดซื้อเอง</b>',
'pH: <b>ไม่เกิน 4.5 = เชื้อรา</b> · เกิน 4.5 = trichomoniasis หรือ bacterial vaginosis',
'Strawberry cervix จำเพาะแต่<b>เห็นด้วยตาเปล่าแค่ราว 2%</b> ไม่เห็นก็ไม่ค้าน',
'กินครบแล้วยังเป็น: ไล่ถาม<b>สามีได้กินไหม ร่วมเพศก่อนครบไหม</b> แล้วให้ 7 วันซ้ำ จากนั้นจึงใช้ 2 g วันละครั้ง 7 วัน',
'ตั้งครรภ์: <b>ใช้ metronidazole ได้</b> โรคนี้สัมพันธ์กับน้ำเดินและคลอดก่อนกำหนด',
'คนที่ติด HIV: ให้สูตร 7 วันเสมอ ตรวจซ้ำ 3 เดือน และ<b>คัดกรองโรคนี้ทุกปี</b>',
'ตกขาวเรื้อรังทุกราย: เปิด speculum ดู<b>ก้อน แผล สิ่งแปลกปลอม</b> ก่อนโทษเชื้อ'],
'<b>เห็นด้วยกับไฟล์ ความมั่นใจสูง</b> เพราะคีย์จดชื่อโรคไว้ชัด · การบรรยายภาพและคำแนะนำไฟล์ไม่ได้จด เว็บทำให้ตรงกับสถานีเดียวกันของ MDCU67 RoD ซึ่งให้คะแนน<b>งดเหล้า รักษาคู่ และไม่ซื้อยาเอง</b> · ตอนสอบเลือกสูตร 7 วัน และเขียนขนาดให้ครบ',
'<b>"หางว่าย = กินคู่ งดเหล้า งดรัก งดร้านยา"</b> (ยากินทั้งคู่ · 24 ชั่วโมง · จนหายทั้งคู่)',
'RTCOG GY 65-024 ภาวะตกขาว (2565); CDC Sexually Transmitted Infections Treatment Guidelines (2021)',
['สไลด์แผ่นเดียวกันเปลี่ยนเป็นเส้นใยขาดเป็นท่อนกับยีสต์แตกหน่อ → <b>candidiasis</b> ให้ clotrimazole สอดครบ 7 วัน',
'ส่องช้าไป 3 ชั่วโมง เห็นแต่เซลล์กลม pH 5.5 → <b>เก็บใหม่ส่องทันทีหรือส่ง NAAT</b> ไม่อ่านว่าลบ',
'สามีมีหนองไหลจากท่อปัสสาวะ → ตรวจและรักษา <b>gonorrhea และ chlamydia</b> ของทั้งคู่เพิ่ม',
'เคยแพ้ metronidazole แบบผื่นลมพิษ → ไม่ใช้ tinidazole แทน <b>ส่งทำ desensitization</b>'],
topic='micro',flag='⚠ ไฟล์ไม่มีรูป wet smear เว็บใช้ภาพตัวอย่างเรื่องเดียวกันจากไฟล์ R01 แทน · การบรรยายภาพ การรักษา และคำแนะนำเว็บเฉลยเอง',
img='obr01_tv_wet',imgNote='ภาพตัวอย่างเรื่องเดียวกันจากไฟล์ R01 (ไฟล์ข้อสอบไม่ได้แปะรูป)',
imgFull='ตัวที่ลูกศรชี้: รูปรี เนื้อเป็นเม็ดละเอียด ใหญ่กว่า WBC ข้างเคียง = <b>Trichomonas vaginalis</b> (flagella เห็นไม่ชัดในภาพนิ่ง) · เซลล์กลมนิวเคลียสเป็นกลีบ = WBC · แผ่นใหญ่ด้านบนและล่าง = squamous epithelial cell · ภาพตัวอย่างจากไฟล์ R01')

m.Q('5',1,'Counseling — a request for emergency contraceptive pills at a community hospital',
'An examiner and a simulated patient are in the room. You are the doctor at a community hospital. A 36-year-old Thai woman comes alone and asks for emergency contraceptive pills. The nurse recorded weight 58 kg, height 157 cm and BP 118/76 mmHg. Levonorgestrel tablets, copper intrauterine devices, implants and injectable contraceptives are available at the hospital today. She will give any other information only if you ask for it. The examiner is observing.',
'A 36-year-old woman comes alone to a community hospital and asks for emergency contraceptive pills. BP is 118/76 mmHg.',
'คุณเป็นแพทย์ประจำโรงพยาบาลชุมชนแห่งหนึ่ง มีคนไข้หญิง 36 ปี มาขอยาคุมกำเนิดฉุกเฉิน จง counselling',
'<b>คีย์/บันทึกในไฟล์:</b> ไม่มีเฉลย มีแต่โจทย์ 1 บรรทัดครึ่ง<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> ไฟล์ให้แค่อายุ สถานที่ และคำขอ เว็บแต่งน้ำหนัก BP ยาที่มี และบทผู้ป่วยทั้งหมด · สถานีเรื่องเดียวกันของ MDCU67 RoB มีผู้จดว่าผู้ป่วยอยู่ใน safe period เว็บจึงแต่งเคสนี้ให้มาช่วงกลางรอบเพื่อฝึกอีกทางหนึ่ง · แยกเป็นสามข้อย่อย คะแนนเว็บแบ่งเอง 3/4/3',
[[sub('Take a focused history before you advise her.',3,
'<b>เริ่ม</b><br>1. “สวัสดีครับ ผมเป็นแพทย์เวรวันนี้ ขอทราบชื่อกับอายุนะครับ เราคุยกันในห้องนี้<b>เป็นความลับ</b> มีคำถามส่วนตัวที่ผมถามทุกคน ไม่สะดวกข้อไหนบอกได้ครับ”<br>'
'<b>สี่คำถามที่ตัดสินว่าต้องใช้ยาไหม</b><br>2. “<b>มีเพศสัมพันธ์ครั้งที่กังวลเมื่อไรครับ วันและเวลา</b>” · เกิดอะไรขึ้น ไม่ได้ป้องกัน ถุงยางขาด หรือลืมยาคุม<br>3. “ในรอบเดือนนี้<b>มีครั้งอื่นที่ไม่ได้ป้องกันอีกไหม</b> กินยาฉุกเฉินไปแล้วหรือยัง”<br>4. “<b>ประจำเดือนครั้งสุดท้ายวันแรกวันไหน</b> มาเท่าเดิมไหม” รอบกี่วัน ตรงไหม<br>5. ตอนนี้มีโอกาสท้องอยู่แล้วไหม คลื่นไส้ คัดเต้านม · ให้นมลูกอยู่ไหม<br>'
'<b>ความปลอดภัยและโรคติดต่อ</b><br>6. “เป็นคู่ประจำหรือไม่ครับ <b>เต็มใจไหม</b> มีใครบังคับหรือทำร้ายไหม” · คู่มีคนอื่นไหม เคยตรวจ HIV ไหม · ตกขาวผิดปกติ แผล ปวดท้องน้อย<br>'
'<b>เลือกวิธีคุมระยะยาว</b><br>7. มีลูกกี่คน คลอดอย่างไร เคยท้องนอกมดลูกไหม <b>อยากมีลูกอีกไหม</b><br>8. คุมกำเนิดวิธีไหนมาบ้าง ทำไมเลิก · <b>กินยาฉุกเฉินบ่อยแค่ไหน กินอย่างไร</b><br>9. <b>สูบบุหรี่กี่มวน</b> ความดันสูง <b>ไมเกรนที่เห็นแสงวาบ</b> ลิ่มเลือด โรคตับ มะเร็งเต้านม · ยากันชัก ยาวัณโรค สมุนไพร แพ้ยา<br>'
'<b>ทวน</b><br>10. “ถุงยางขาดเมื่อคืนก่อน ประมาณ 30 ชั่วโมง วันนี้เป็นวันที่ 14 ของรอบ ถูกไหมครับ มีอะไรที่กังวลที่สุดไหม”',
'<b>เวลาที่ผ่านมากับวันของรอบ</b>เป็นสองตัวเลขที่กำหนดทุกอย่าง ตัวแรกบอกว่ายังทันวิธีไหน ตัวหลังบอกว่าเสี่ยงแค่ไหน · ถามครั้งอื่นในรอบเดียวกัน เพราะถ้าผ่านมาเกิน 5 วันแล้ว ยาวันนี้ช่วยครั้งนั้นไม่ได้และอาจท้องอยู่แล้ว · ยากันชักและ rifampicin เร่งการทำลาย levonorgestrel ที่ตับ จึงควรใช้<b>ห่วงทองแดง</b> · บุหรี่ ไมเกรนมีแสงวาบ และลิ่มเลือด <b>ไม่ห้ามยาฉุกเฉิน</b> แต่ห้ามยาคุมที่มี estrogen ในอนาคต · ไม่ต้องตรวจภายในหรือเจาะเลือดก่อนให้ยา ตรวจ UPT เมื่อประวัติชวนสงสัย',
'ได้เต็ม = เวลาที่มีเพศสัมพันธ์ + LMP และรอบ + ครั้งอื่นในรอบ + แผนมีบุตร + บุหรี่/ไมเกรน + ความยินยอมและ STI · ได้บางส่วน = ได้เวลาและ LMP แต่ไม่รู้ข้อห้ามของ estrogen · ไม่ได้ = จ่ายยาโดยไม่ถาม LMP',
[H('สื่อสาร',15),P('แนะนำตัว บอกว่าเป็นความลับ','ความลับ','confiden|introduce'),
H('ความเสี่ยงตั้งครรภ์',45),CR(P('เวลาที่มีเพศสัมพันธ์ และป้องกันอย่างไร','เพศสัมพันธ์.{0,25}เมื่อไร|ถุงยางขาด','unprotected|last (SI|intercourse)')),CR(P('LMP รอบเดือน','ประจำเดือนครั้งสุดท้าย|รอบกี่วัน','\\bLMP|menstrua')),P('ครั้งอื่นในรอบนี้ หรือกินยาไปแล้ว','ครั้งอื่น|กินยาฉุกเฉินไปแล้ว','other unprotected'),
H('ความปลอดภัยและ STI',15),P('เต็มใจ ไม่ถูกบังคับ','เต็มใจ|บังคับ','consent|force'),P('คู่นอนและอาการของโรคติดต่อ','ตกขาว|คู่มีคนอื่น|ตรวจ HIV','partner|\\bSTI'),
H('วิธีระยะยาว',25),P('ลูกและแผนมีบุตร','อยากมีลูก','parity|future pregnan'),CR(P('บุหรี่ ไมเกรน ลิ่มเลือด','บุหรี่|ไมเกรน|ลิ่มเลือด','smok|migraine|VTE')),P('ยาที่ใช้ประจำ','ยากันชัก|ยาวัณโรค','antiepileptic|rifampi')],
gray='มีคนไข้หญิง 36 ปี มาขอยาคุมกำเนิดฉุกเฉิน จง counselling'),
sub('Counsel her on emergency contraception today.',4,
'<b>บอกความเสี่ยง</b><br>1. “รอบของคุณ 28 วัน ตอนนี้วันที่ 14 <b>ตรงกับช่วงไข่ตกพอดี โอกาสท้องสูง</b> ควรป้องกันวันนี้เลยครับ ผ่านมา 30 ชั่วโมงยังทันทุกวิธี”<br>'
'<b>ให้เลือกสองทาง</b><br>2. <b>ห่วงอนามัยทองแดง</b> “ใส่ได้ภายใน <b>5 วัน</b> ได้ผลดีที่สุด พลาดราว 0.1% และคุมต่อได้หลายปี ใส่วันนี้ได้เลย”<br>'
'3. <b>ยา levonorgestrel 1.5 mg กินครั้งเดียวทันที</b> “แผงที่ร้านขายมี 2 เม็ด เม็ดละ 0.75 mg ให้<b>กินสองเม็ดพร้อมกัน</b> ไม่ต้องรอ 12 ชั่วโมงแบบที่เคยทำครับ” ดีที่สุดใน <b>72 ชั่วโมง</b> ใช้ได้ถึง 120 ชั่วโมงแต่ผลลดลง<br>'
'<b>สิ่งที่ต้องรู้ก่อนกิน</b><br>4. ยา<b>เลื่อนไข่ตก ไม่ใช่ยาทำแท้ง</b> ถ้าไข่ตกไปแล้วยาช่วยได้น้อย จึงไม่ได้ผลทุกครั้ง<br>5. อาจคลื่นไส้ ปวดหัว เลือดกะปริบ ประจำเดือนเร็วหรือช้าราว 1 สัปดาห์ · <b>อาเจียนภายใน 3 ชั่วโมงให้กินซ้ำ</b><br>6. “<b>ไมเกรนกับบุหรี่ไม่ห้ามยาตัวนี้</b> กินได้ครับ”<br>7. ไม่ป้องกันเพศสัมพันธ์ครั้งต่อไป และไม่กันโรคติดต่อ<br>'
'<b>ติดตาม</b><br>8. “ประจำเดือนช้าเกิน 1 สัปดาห์ หรือครบ <b>3 สัปดาห์</b>แล้วยังไม่มา ให้ตรวจครรภ์ <b>ปวดท้องน้อยข้างเดียวหรือเลือดออกผิดปกติ</b>ให้มาทันที”<br>9. “ช่วยเล่าให้ผมฟังหน่อยครับ ว่าจะกินยาอย่างไร” แล้วให้กินต่อหน้าได้เลย',
'อสุจิรอได้ราว 5 วัน วันที่ 12–14 ของรอบ 28 วันจึงเป็น<b>ช่วงที่โอกาสท้องสูงสุด</b> ต่างจากคนที่มาวันที่ 5 ซึ่งเสี่ยงต่ำ · levonorgestrel กด LH surge จึงได้ผลเฉพาะ<b>ก่อน LH พุ่ง</b> ใกล้ไข่ตกแบบนี้ผลลดลง ห่วงทองแดงทำให้อสุจิและไข่ใช้การไม่ได้ จึงได้ผลไม่ขึ้นกับวันของรอบ · กินพร้อมกันได้ผลเท่ากับแบ่งสองครั้งและไม่ลืมเม็ดที่สอง · ulipristal 30 mg ได้ผลดีกว่าช่วง 72–120 ชั่วโมงและในคน BMI ≥ 30 ถ้าหาได้ · ถ้าท้องอยู่แล้วยาไม่ทำให้ทารกพิการ',
'ได้เต็ม = บอกว่าเสี่ยงสูงเพราะกลางรอบ + เสนอห่วงทองแดงและ levonorgestrel 1.5 mg ครั้งเดียวทันที + อาเจียนให้กินซ้ำ + ติดตามตรวจครรภ์ · ได้บางส่วน = ให้ยาถูกขนาดแต่ไม่เสนอห่วง หรือไม่บอกวันตรวจครรภ์ · ไม่ได้ = บอกว่าไม่ต้องกิน หรือปฏิเสธยาเพราะไมเกรน',
[H('ประเมิน',15),P('บอกว่าเสี่ยงสูงเพราะอยู่กลางรอบ','ไข่ตกพอดี|โอกาสท้องสูง','mid.?cycle|ovulat|high risk'),
H('วิธีและขนาด',45),CR(P('Levonorgestrel 1.5 mg ครั้งเดียวทันที','(สองเม็ด|2 เม็ด)พร้อมกัน','levonorgestrel.{0,10}1\\.5')),P('ภายใน 72 ชั่วโมง ใช้ได้ถึง 120','72 ชั่วโมง','72 ?h'),CR(P('เสนอ copper IUD ภายใน 5 วัน','ห่วง(อนามัย)?ทองแดง','copper IUD|Cu.?IUD')),
H('ข้อควรรู้',25),P('ไม่ใช่ยาทำแท้ง ไม่ได้ผล 100%','ไม่ใช่ยาทำแท้ง|ไม่ได้ผลทุกครั้ง','not abort'),P('อาเจียนใน 3 ชั่วโมงกินซ้ำ','อาเจียน','vomit'),P('ไม่คุ้มครองครั้งต่อไป ไม่กันโรค','ครั้งต่อไป|ไม่กันโรค','next'),
H('ติดตาม',15),CR(P('ตรวจครรภ์เมื่อประจำเดือนไม่มา','ตรวจครรภ์|ตรวจการตั้งครรภ์','pregnancy test|\\bUPT')),P('อาการที่ต้องมาทันที / ให้ทวนกลับ','มาทันที|เล่าให้','ectopic|teach.?back')],
gray='จง counselling'),
sub('Counsel her on regular contraception and the remaining health issues.',3,
'<b>เริ่มจากสิ่งที่เธอบอก</b><br>1. “คุณมีลูกสองคนและไม่อยากมีเพิ่ม ปีนี้ใช้ยาฉุกเฉินมาสามครั้ง <b>ยานี้พลาดบ่อยกว่าวิธีประจำ</b>ครับ ผมอยากให้มีวิธีที่ไม่ต้องลุ้นทุกเดือน”<br>'
'<b>วิธีที่เหมาะ</b><br>2. <b>ห่วงทองแดง</b>: ใส่วันนี้ได้ผลทั้งฉุกเฉินและระยะยาว ไม่มีฮอร์โมน ประจำเดือนอาจมากขึ้น<br>3. <b>ยาฝัง</b> (3–5 ปีตามชนิด) หรือ<b>ยาฉีดทุก 3 เดือน</b>: เริ่มได้ทันทีหลังกินยาฉุกเฉิน<br>4. <b>หมันหญิงหรือหมันชาย</b>: ถาวร เมื่อทั้งคู่มั่นใจ นัดคุยพร้อมสามีได้<br>'
'<b>วิธีที่ห้าม</b><br>5. “<b>ยาคุมเม็ดฮอร์โมนรวม แผ่นแปะ และวงแหวน ใช้ไม่ได้</b>ครับ เพราะคุณมีไมเกรนที่เห็นแสงวาบ อายุเกิน 35 และสูบบุหรี่ เสี่ยงเส้นเลือดสมองตีบ”<br>'
'<b>ระหว่างรอ</b><br>6. เริ่มวิธีฮอร์โมนหลัง levonorgestrel: <b>ใช้ถุงยางหรืองด 7 วัน</b> และตรวจครรภ์ที่ 3 สัปดาห์<br>7. สอนถุงยาง: ดูวันหมดอายุ บีบปลายไล่ลม <b>ไม่ใช้น้ำมันหรือโลชั่น</b>เป็นสารหล่อลื่น<br>'
'<b>เรื่องอื่น</b><br>8. เสนอตรวจ <b>anti-HIV, syphilis, HBsAg</b> โดยบอกว่าเสนอทุกคน<br>9. <b>เลิกบุหรี่</b> ให้สายด่วน 1600 · คัดกรองมะเร็งปากมดลูกถ้ายังไม่ได้ตรวจ<br>'
'<b>ปิด</b><br>10. “วันนี้เลือกวิธีไหนดีครับ ยังไม่ตัดสินใจก็ได้” ให้เอกสาร <b>นัด 3 สัปดาห์</b> และบอกว่ากลับมาได้ทุกเมื่อโดยไม่ต้องอาย',
'ยาฉุกเฉินเป็นเข็มขัดสำรอง ใช้ซ้ำได้ไม่อันตราย แต่<b>รวมทั้งปีพลาดมากกว่าวิธีประจำ</b> · US MEC 2024: ไมเกรนมี aura = <b>category 4</b> ของ estrogen, สูบบุหรี่อายุ ≥ 35 = 3 ถึง 4 ตามจำนวนมวน ส่วน progestin อย่างเดียวและห่วงใช้ได้ · หลัง levonorgestrel เริ่มฮอร์โมนได้ทันที แต่หลัง <b>ulipristal ต้องรอ 5 วัน</b>เพราะแย่งตัวรับกัน · ก่อนใส่ห่วงดูว่าไม่มีหนองที่ปากมดลูก ไม่ต้องรอผลเพาะเชื้อ · การให้เลือกเองทำให้ใช้ต่อนานกว่าการสั่ง',
'ได้เต็ม = เสนอวิธีระยะยาว ≥ 2 วิธี + ห้าม estrogen พร้อมเหตุผล + วิธีเสริม 7 วัน + STI + นัด · ได้บางส่วน = แนะนำวิธีระยะยาวแต่ไม่พูดเรื่องข้อห้าม · ไม่ได้ = จ่ายยาคุมฮอร์โมนรวม หรือตำหนิที่ใช้ยาฉุกเฉินบ่อย',
[H('วิธีประจำ',55),CR(P('เสนอวิธีระยะยาว: ห่วง ยาฝัง ยาฉีด','ยาฝัง|ห่วง|ยาฉีด','implant|\\bIUD|DMPA|LARC')),P('หมันเป็นทางเลือกถาวร','หมัน','steriliz|vasectomy'),CR(P('ห้ามยาคุมที่มี estrogen เพราะไมเกรน aura + บุหรี่','ฮอร์โมนรวม.{0,40}ไม่ได้|ใช้ไม่ได้','estrogen|\\bCHC|\\bCOC')),P('ถุงยางหรืองด 7 วันหลังเริ่ม','7 วัน','7 days|backup'),
H('สุขภาพอื่น',30),P('ตรวจ HIV syphilis HBsAg','ตรวจเลือด|เอชไอวี','HIV|syphilis'),P('เลิกบุหรี่','เลิกบุหรี่','smoking cessation|quit'),P('สอนใช้ถุงยางให้ถูก','สอนถุงยาง|หมดอายุ','condom'),
H('ปิดการคุย',15),P('ให้เลือกเอง ไม่ตำหนิ','เลือก','choice|choose'),P('นัดติดตาม','นัด','follow.?up')],
gray='จง counselling')]],
'หญิง 36 ปี มาคนเดียวที่โรงพยาบาลชุมชน ขอยาคุมฉุกเฉิน สถานีวัดว่า<b>ถามเวลาและวันของรอบก่อนให้คำตอบ</b> แล้ว<b>พาไปถึงวิธีคุมกำเนิดประจำ</b>ที่ปลอดภัยกับไมเกรนและบุหรี่ของเธอ ซึ่งเธอจะไม่พูดเอง',
'คำขอยาเป็นแค่ประตู ข้างหลังมีสามห้อง ห้องแรกคือ<b>ครั้งนี้จะท้องไหม</b> ตอบได้ด้วยปฏิทินกับนาฬิกา ไข่จะตกราววันที่ 14 ในรอบ 28 วัน อสุจิที่เข้าไปเมื่อ 30 ชั่วโมงก่อนยังมีชีวิตรออยู่ นี่คือจังหวะที่เสี่ยงที่สุดของเดือน ยาทำงานเหมือนคนไปกดเลื่อนนาฬิกาปลุกของรังไข่ ถ้านาฬิกากำลังจะดังหรือดังไปแล้ว การกดก็ช่วยได้น้อย จึง<b>ต้องเสนอห่วงทองแดงควบคู่</b> ไม่ใช่พูดถึงเฉพาะยา ห้องที่สองคือเหตุที่ทำให้ต้องมาซ้ำ เธอพึ่งถุงยางกับยาฉุกเฉินสลับกันมาทั้งปี ถ้าจบที่ยาหนึ่งแผง อีกสองเดือนก็กลับมาอีก ห้องที่สามคืออันตรายที่เธอไม่รู้ว่าเกี่ยวข้อง คนส่วนใหญ่จะขอยาคุมรายเดือนต่อจากนี้ แต่ estrogen เพิ่มการแข็งตัวของเลือด เมื่อรวมกับหลอดเลือดสมองที่ไวอยู่แล้วจากไมเกรนชนิดเห็นแสง และบุหรี่ที่ทำลายผนังหลอดเลือด <b>ความเสี่ยงเส้นเลือดสมองตีบจะทวีกัน</b> คำถามเรื่องไมเกรนจึงไม่ใช่เรื่องนอกทาง แม้ไม่เปลี่ยนการให้ยาวันนี้ โรงพยาบาลชุมชนอาจเป็นที่เดียวที่เธอมาถึง สิ่งที่เริ่มได้ในห้องนี้จึงควรเริ่มเลย เพราะคนที่นัดกลับมาใส่ห่วงหรือยาฝังภายหลังหายไปไม่น้อย · <b>ไฟล์ไม่มีเฉลย</b> มีเพียงคำสั่งว่า <b>"มาขอยาคุมกำเนิดฉุกเฉิน จง counselling"</b>',
['สอนให้<b>กินเม็ดที่สองห่างไป 12 ชั่วโมง</b>ตามฉลากเก่า — ที่ถูกคือกินสองเม็ดพร้อมกันทันที ได้ผลเท่ากันและไม่มีเม็ดให้ลืม',
'ไม่ให้ยาเพราะ<b>สูบบุหรี่และเป็นไมเกรน</b> — ที่ถูกคือให้ได้ ข้อห้ามนั้นเป็นของยาคุมที่มี estrogen ซึ่งกินทุกวัน ไม่ใช่ levonorgestrel ครั้งเดียว',
'บอกว่า <b>“กินแล้วไม่ท้องแน่นอน”</b> — ที่ถูกคือบอกว่าลดโอกาสได้แต่ไม่ทั้งหมด พร้อมวันที่ต้องตรวจครรภ์',
'ดุว่า <b>“ทำไมกินบ่อยขนาดนี้”</b> — ที่ถูกคือชื่นชมที่รีบมา แล้วถามว่าอะไรทำให้วิธีประจำเดิมใช้ไม่ได้ผล',
'ให้ยาแล้ว<b>จบการคุย</b> — ที่ถูกคือถามว่าอยากมีลูกอีกไหม แล้วเสนอวิธีที่เริ่มได้ในวันเดียวกัน'],
'คนที่ท่องมาว่า<b>วันต้นรอบไม่ต้องกินยา</b>อาจตอบแบบนั้นโดยไม่ถาม LMP เคสนี้ตรงข้าม · ถ้าเธอไม่พูดเรื่องไมเกรน ให้ถามว่า “ปวดหัวแล้วเห็นแสงวาบหรือภาพหายไหม” เพราะเธอจะตอบว่าไม่มีโรคประจำตัว · อย่าใช้เวลาทั้งหมดกับยา <b>คะแนนหนึ่งในสามอยู่ที่วิธีประจำ</b>',
['แกน: <b>กี่ชั่วโมง + วันที่เท่าไรของรอบ → ยาหรือห่วง → วิธีประจำ → ตรวจโรค → นัด</b>',
'ผลดีสุดไปน้อยสุด: <b>ห่วงทองแดง</b> → ulipristal 30 mg → levonorgestrel 1.5 mg',
'เกิน 72 ชั่วโมงแต่ไม่เกิน 5 วัน: <b>ห่วงทองแดงหรือ ulipristal</b> ก่อน levonorgestrel',
'ห้ามใส่ห่วง: ตั้งครรภ์ หนองที่ปากมดลูกหรือ PID เลือดออกไม่ทราบสาเหตุ <b>โพรงมดลูกผิดรูป</b>',
'กินยากันชักกลุ่มเร่งเอนไซม์หรือ rifampicin: <b>เลือกห่วงทองแดง</b>',
'ให้นมลูก: levonorgestrel <b>กินได้ ไม่ต้องหยุดให้นม</b>',
'ถูกบังคับ: เพิ่มการดูแลทางนิติเวช <b>ยากัน HIV ภายใน 72 ชั่วโมง</b> และวัคซีนตับอักเสบบี'],
'<b>ไฟล์ไม่มีเฉลย บทผู้ป่วยเว็บแต่ง</b> มั่นใจสูงเรื่องยาและข้อห้ามเพราะตรงกับ ACOG และ US MEC · ในข้อสอบจริงผู้ป่วยอาจอยู่ต้นรอบแบบที่จดใน MDCU67 RoB ซึ่งคำตอบคือเสี่ยงต่ำ ไม่จำเป็นต้องกิน ตอนสอบ<b>ให้ LMP เป็นตัวตัดสิน</b> ไม่ใช่ชื่อสถานี',
'<b>"ชั่วโมง–วันรอบ–ยาหรือห่วง–ประจำ–เลือด–นัด"</b> · ไมเกรนเห็นแสง = <b>ไม่เอา estrogen</b>',
'ACOG Practice Bulletin No. 152: Emergency Contraception (2015); CDC U.S. Medical Eligibility Criteria และ U.S. Selected Practice Recommendations for Contraceptive Use (2024)',
['คนเดียวกันแต่ LMP 4 วันก่อน รอบตรง 28 วัน → โอกาสท้องต่ำ <b>ไม่จำเป็นต้องกิน แต่ให้ได้ถ้ากังวล</b> แล้วคุยวิธีประจำ',
'มาหลังมีเพศสัมพันธ์ 4 วัน → <b>ห่วงทองแดง</b>วันนี้ หรือ ulipristal ถ้าไม่เอาห่วง',
'กิน carbamazepine ประจำ → <b>ห่วงทองแดง</b> เพราะยาเร่งทำลาย levonorgestrel',
'UPT วันนี้เป็นบวก → <b>ไม่ให้ยาฉุกเฉิน</b> หาอายุครรภ์ ตัดท้องนอกมดลูก แล้วคุยทางเลือกโดยไม่ตัดสิน'],
topic='advice',ex=1,flag='⚠ ไฟล์มีแต่โจทย์ 1 บรรทัดครึ่ง ไม่มีเฉลย เว็บแต่งบทผู้ป่วยและคำตอบทั้งหมด',
sp='จากไฟล์: หญิง 36 ปี มาขอยาคุมกำเนิดฉุกเฉินที่โรงพยาบาลชุมชน<br>Claude แต่ง (บอกเมื่อถูกถามเท่านั้น): <b>ถุงยางขาดเมื่อคืนก่อน ราว 30 ชั่วโมงที่แล้ว</b>กับสามี เต็มใจ หลั่งข้างใน รู้ตอนถอดออก ไม่มีครั้งอื่นในรอบนี้ ยังไม่ได้กินยาอะไร · <b>LMP วันแรก 13 วันก่อน</b> (วันนี้เป็นวันที่ 14) รอบ 28 วันตรง นาน 4 วัน ปริมาณเท่าเดิม · ลูก 2 คน คลอดเองทั้งคู่ คนเล็ก 6 ขวบ ไม่เคยแท้งหรือท้องนอกมดลูก <b>ไม่อยากมีลูกเพิ่ม</b> ไม่ได้ให้นม · เคยกินยาคุมเม็ดหลังคลอดแล้วปวดหัวหนักขึ้นจึงเลิกเอง ใช้ถุงยางบ้างไม่ใช้บ้าง <b>ปีนี้กินยาฉุกเฉิน 3 ครั้ง</b> กินเม็ดแรกแล้วอีก 12 ชั่วโมงจึงกินเม็ดที่สอง ครั้งล่าสุด 3 เดือนก่อน<br>สุขภาพ: <b>สูบบุหรี่วันละ 10 มวน</b> · <b>ปวดหัวข้างเดียวเดือนละครั้ง ก่อนปวดเห็นแสงซิกแซกราว 20 นาที</b> ไม่เคยบอกหมอ (ถามว่ามีโรคประจำตัวไหมจะตอบว่าไม่มี) · ไม่เคยเป็นลิ่มเลือด ความดันสูง โรคตับ หรือมะเร็งเต้านม · ไม่กินยาประจำ ไม่แพ้ยา · สามีขับรถส่งของ กลับบ้านสัปดาห์ละครั้ง ไม่เคยตรวจเลือด เธอไม่มีตกขาวผิดปกติหรือปวดท้องน้อย · คัดกรองปากมดลูก 4 ปีก่อนปกติ<br>ท่าที: รีบ อยากได้ยาแล้วกลับ เปิดด้วย “ขอยาคุมฉุกเฉินแผงหนึ่งค่ะหมอ” ถ้าอธิบายดีจะนั่งฟังต่อ<br><b>จะถามหมอ</b>: “กินแล้วไม่ท้องแน่ใช่ไหม” → ลดโอกาสแต่ไม่ 100% · “กินบ่อยแล้วมดลูกพังไหม” → ไม่ แต่พลาดบ่อยกว่าวิธีประจำ · “ขอยาคุมรายเดือนด้วยได้ไหม” → ชนิดฮอร์โมนรวมไม่ได้ เพราะไมเกรนเห็นแสงและบุหรี่ · “ใส่ห่วงเจ็บไหม” → หน่วงช่วงสั้น ๆ กินยาแก้ปวดได้ · “ถ้าท้องไปแล้วยาทำให้ลูกพิการไหม” → ไม่')

LR=('A 28-year-old woman, G1P0, at 38 weeks of gestation came with labor pain and bloody show. She is 158 cm tall and the estimated fetal weight is 3,200 g. The fetus is single and cephalic. She has had no epidural and no oxytocin. Her labor record is shown; it is now 18:00.<br>'
'<table><tr><th>Time</th><th>Cervix (cm)</th><th>Station</th><th>Contractions</th><th>Note</th></tr>'
'<tr><td>06:00</td><td>3</td><td>-2</td><td>every 3 min, 45 s</td><td>membranes intact</td></tr>'
'<tr><td>08:00</td><td>6</td><td>-1</td><td>every 3 min, 45 s</td><td>ROP; last voided</td></tr>'
'<tr><td>11:00</td><td>7</td><td>-1</td><td>every 4 min, 35 s</td><td>membranes ruptured, clear; pethidine 50 mg IM</td></tr>'
'<tr><td>14:00</td><td>8</td><td>-1</td><td>every 5 min, 30 s</td><td>ROP</td></tr>'
'<tr><td>16:00</td><td>8</td><td>-1</td><td>every 5 min, 30 s</td><td>ROP</td></tr>'
'<tr><td>18:00</td><td>8</td><td>-1</td><td>every 5 min, 25 s</td><td>ROP; no caput or molding; bladder palpable</td></tr></table>'
'FHR has been 140-146/min, category I. At 18:00 BP is 118/74 mmHg, PR 96/min and BT 37.2 °C, her lips are dry, the ischial spines are not prominent and the sacral promontory is not reached.')
m.Q('6',1,'Labor record — a 28-year-old woman at 38 weeks with pain and bloody show',LR,LR,
'หญิง 28 ปี GA 38 weeks มาด้วยเจ็บครรภ์และมูกเลือดออกทางช่องคลอด ให้ labor record with labor curve 1. จงวินิจฉัยความผิดปกติของ labor curve [ตอบ: protracted active phase dilatation, secondary arrest of dilatation] 2. จงบอกเหตุส่งเสริม/เหตุชวนเกิดของความผิดปกติแบบนี้ 3. แนวทางการรักษา',
'<b>คีย์/บันทึกในไฟล์:</b> ข้อ 1 [ตอบ: protracted active phase dilatation, secondary arrest of dilatation] · ข้อ 2 และ 3 ไม่ได้จดคำตอบ<br><b>ลายมือ/สไลด์ที่แปะ:</b> ไม่มี<br><b>ที่ปรับในเว็บ:</b> ไฟล์บอกว่าให้ labor record พร้อม labor curve แต่ไม่ได้แปะทั้งสองอย่าง เว็บแต่งตารางให้ตรงกับความผิดปกติทั้งสองข้อ ไม่ได้ทำกราฟ · เติมว่าเป็นครรภ์แรก ส่วนสูง EFW V/S ผลตรวจเชิงกราน และเบาะแสของสาเหตุในช่องหมายเหตุ · คะแนนเว็บแบ่งเอง 3/3/4',
[[sub('What are the abnormalities of the labor curve?',3,
'1. <b>Protracted active phase dilatation</b>: 08:00–14:00 เปิด 6 → 8 cm = 2 cm ใน 6 ชั่วโมง = <b>0.33 cm/ชม.</b> (ครรภ์แรกควร ≥ 1.2)<br>'
'2. <b>Secondary arrest of dilatation ที่ 8 cm</b>: 14:00, 16:00 และ 18:00 ได้ 8 cm เท่าเดิม = <b>หยุด 4 ชั่วโมง</b> (เกณฑ์ Friedman ≥ 2 ชั่วโมง)<br>'
'บนกราฟ: เส้นเอียงน้อยลงหลัง 08:00 แล้ว<b>ราบเป็นแนวนอน</b>ตั้งแต่ 14:00<br>'
'ปกติ: ช่วง 06:00–08:00 เปิด 3 → 6 cm = 1.5 cm/ชม., FHR Category I, น้ำคร่ำใส · ยังไม่เข้าระยะที่สอง จึงเรียก arrest of descent ไม่ได้',
'ลบเลขทีละคู่แล้วหารด้วยชั่วโมง ค่าที่ได้บอกชื่อเอง <b>ยังเพิ่มแต่ช้า = protraction · ไม่เพิ่มเลย = arrest</b> · secondary แปลว่าเคยคืบหน้าใน active phase มาก่อนแล้วจึงหยุด · ACOG CPG 8 (2024) ใช้ชื่อ active-phase arrest เมื่อเปิด ≥ 6 cm น้ำแตกแล้ว และไม่เปิดเพิ่ม <b>4 ชั่วโมงทั้งที่แรงพอ</b> หรือ 6 ชั่วโมงเมื่อแรงไม่พอทั้งที่ให้ oxytocin แล้ว เธอแรงไม่พอและยังไม่ได้ยา จึง<b>ยังไม่ครบเกณฑ์ผ่าคลอดของ ACOG</b> แม้เรียก secondary arrest ตาม Friedman ได้',
'ได้เต็ม = protracted active phase dilatation + secondary arrest of dilatation พร้อมช่วงเวลา · ได้บางส่วน = ตอบข้อเดียว · ไม่ได้ = prolonged latent phase หรือ arrest of descent',
[CR(P('Protracted active phase dilatation','เปิดช้า','protract.{0,20}(active|dilat)')),CR(P('Secondary arrest of dilatation','ปากมดลูกหยุด|หยุดเปิด','arrest.{0,10}dilat')),P('บอกช่วงเวลาหรืออัตรา','ชั่วโมง','cm/(ชม|h)|hour'),P('ระบุว่าหยุดที่ 8 cm','8 ?(cm|เซน)','8 ?cm')],
gray='1. จงวินิจฉัยความผิดปกติของ labor curve',key='protracted active phase dilatation, secondary arrest of dilatation',kimg=['kos66_66X_1_6']),
sub('What are the predisposing or contributing factors for this type of labor abnormality?',3,
'<b>Power</b><br>1. <b>Hypotonic uterine dysfunction</b>: จากทุก 3 นาที 45 วินาที เหลือทุก 5 นาที 25–30 วินาที = <b>เหตุหลักของเธอ</b><br>2. ได้ <b>pethidine</b> (ยากดประสาท) · ในรายอื่นคือ epidural<br>3. <b>ขาดน้ำ อ่อนล้า</b> ปากแห้ง PR 96 · ความกลัวและปวด<br>'
'<b>Passenger</b><br>4. <b>Malposition: ROP</b> ไม่หมุนมา 10 ชั่วโมง ศีรษะไม่แนบปากมดลูก<br>5. เหตุที่พบในรายอื่น: ทารกตัวโต ท่าหน้าผากหรือหน้า ศีรษะเอียง แฝด น้ำคร่ำมาก<br>'
'<b>Passage</b><br>6. <b>กระเพาะปัสสาวะเต็ม</b> คลำได้ ไม่ได้ปัสสาวะ 10 ชั่วโมง<br>7. เหตุที่พบในรายอื่น: <b>CPD</b> เชิงกรานแคบ ก้อน myoma หรือก้อนรังไข่ขวาง ของเธอยังไม่มีหลักฐาน<br>'
'<b>ปัจจัยของแม่</b><br>8. <b>ครรภ์แรก</b> · ในรายอื่นคืออายุมาก อ้วน chorioamnionitis',
'โจทย์ใช้คำว่า<b>เหตุส่งเสริม/เหตุชวนเกิดของความผิดปกติแบบนี้</b> จึงตอบกว้างกว่าที่เห็นในใบได้ แต่ต้องชี้ว่าข้อไหนมีหลักฐาน · แรงที่พอคือ <b>3–5 ครั้งใน 10 นาที นาน 40–60 วินาที</b> เธอเหลือ 2 ครั้ง · กระเพาะปัสสาวะเต็มกินที่ในเชิงกรานและลดการหดตัวของมดลูก · ท่า OP ทำให้เส้นผ่านศูนย์กลางที่ผ่านเชิงกรานเพิ่มจาก 9.5 เป็นราว 11.5 cm · ไม่มี caput และ molding กับเชิงกรานที่ตรวจได้กว้างทำให้ <b>CPD น่าเป็นน้อย</b>',
'ได้เต็ม = ครบ 3P โดยมี hypotonic contraction + malposition + CPD เป็นเหตุที่ต้องคิดถึง และปัจจัยเสริมอย่างน้อยหนึ่งข้อ · ได้บางส่วน = ตอบหนึ่งถึงสอง P · ไม่ได้ = เขียน 3P ลอย ๆ ไม่บอกว่าผิดอย่างไร',
[CR(P('Hypotonic / inadequate uterine contraction','หดรัดตัว(ไม่พอ|ไม่ดี|น้อย)','hypotonic|inadequate (uterine )?contraction|inertia')),CR(P('Fetal malposition (occiput posterior)','ท่าผิด|ท้ายทอยอยู่ด้านหลัง','malposition|occiput posterior|\\bR?OP\\b')),P('Cephalopelvic disproportion / ก้อนขวาง','ผิดสัดส่วน|เชิงกรานแคบ','\\bCPD|disproportion'),P('กระเพาะปัสสาวะเต็ม','กระเพาะปัสสาวะเต็ม','full bladder'),P('ยากดประสาทหรือ epidural','ยากดประสาท','pethidine|sedat|epidural|opioid'),P('ขาดน้ำ อ่อนล้า ครรภ์แรก','ขาดน้ำ|อ่อนล้า|ครรภ์แรก','dehydrat|exhaust|nullipar|primi')],
gray='2. จงบอกเหตุส่งเสริม/เหตุชวนเกิดของความผิดปกติแบบนี้'),
sub('How would you manage her at 18:00?',4,
'<b>1. ประเมินซ้ำและแก้สิ่งที่แก้ได้ทันที</b><br>• ทบทวน <b>3P</b>: คลำมดลูก 10 นาที, PV ดู position, caput, molding, เชิงกราน, EFW<br>• <b>สวนปัสสาวะ</b> · <b>RLS 1,000 mL IV 120 mL/ชม.</b> แก้ขาดน้ำ · NPO เผื่อผ่าตัด<br>• นอนตะแคงหรือเปลี่ยนท่า ให้กำลังใจ ระงับปวด · continuous EFM<br>• CBC จองเลือด แจ้งอาจารย์แพทย์<br>'
'<b>2. ไม่มี CPD และ FHR ดี → oxytocin augmentation</b> = คำตอบของเธอ<br>• <b>Oxytocin 10 U ใน RLS 1,000 mL IV ผ่านเครื่องปรับหยด เริ่ม 2 mU/min (12 mL/ชม.)</b><br>• เพิ่ม <b>1–2 mU/min ทุก 30 นาที</b> จนหดตัว 3–5 ครั้งใน 10 นาที นาน 40–60 วินาที<br>• น้ำแตกแล้ว จึงไม่ต้อง amniotomy (ถ้ายังไม่แตกให้เจาะ)<br>• <b>หยุดยา</b>เมื่อหดเกิน 5 ครั้งใน 10 นาที หรือ FHR ผิดปกติ<br>'
'<b>3. นัดจุดตัดสินใจ</b><br>• PV ซ้ำทุก 2–4 ชั่วโมง เปิดเพิ่ม → รอคลอดทางช่องคลอด<br>• ไม่เปิดเพิ่ม <b>4 ชั่วโมงหลังแรงพอ</b> (หรือ 6 ชั่วโมงถ้าแรงยังไม่พอ) → <b>cesarean section</b><br>'
'<b>4. ผ่าคลอดเลยเมื่อ</b> CPD ชัด, FHR Category III หรือสงสัยมดลูกแตก<br>'
'<b>5. ระหว่างรอและหลังคลอด</b>: วัดไข้เป็นระยะ น้ำแตกครบ <b>18 ชั่วโมง</b>ให้ยาป้องกัน GBS ถ้าไม่ทราบผลเชื้อ · หลังคลอดเฝ้า PPH จากมดลูกล้า',
'เลือก oxytocin เพราะ<b>สิ่งที่ขาดคือแรง</b> ส่วนช่องทางและขนาดเด็กยังไม่มีข้อค้าน · ให้โดยไม่ตรวจเชิงกรานก่อนเสี่ยงมดลูกแตกถ้าทางตันจริง · ยามีครึ่งชีวิตสั้น ระดับคงที่ราว 30–40 นาที จึง<b>ไม่เพิ่มถี่กว่าทุก 30 นาที</b> · ผ่าคลอดตอนนี้เร็วไป เพราะหญิงที่หยุดเปิดจากแรงไม่พอจำนวนมากคลอดเองได้หลังได้ยา · ใช้ vacuum ไม่ได้ เพราะยังเปิดไม่หมด · ยาที่เตรียม: terbutaline 250 µg SC เมื่อหดถี่จนหัวใจทารกช้า',
'ได้เต็ม = ประเมิน 3P + สวนปัสสาวะและสารน้ำ + oxytocin พร้อมวิธีให้เมื่อไม่มี CPD + เกณฑ์ผ่าคลอด · ได้บางส่วน = ตอบ oxytocin หรือผ่าคลอดคำเดียว · ไม่ได้ = vacuum/forceps หรือรอต่อโดยไม่ทำอะไร',
[H('ประเมินและแก้ทันที',35),CR(P('ประเมิน 3P ตัด CPD ก่อน','ทบทวน 3 ?P|ประเมิน 3 ?P','3 ?P\\b|CPD')),P('สวนปัสสาวะ','สวนปัสสาวะ','cathet|empty bladder'),P('IV fluid NPO','สารน้ำ|งดน้ำ','\\bRLS|IV fluid|\\bNPO'),
H('เร่งคลอด',40),CR(P('Oxytocin augmentation','เร่งคลอด','oxytocin|augment')),P('ขนาดเริ่มและการเพิ่มยา','ทุก 30 นาที','mU/min'),P('EFM และเกณฑ์หยุดยา','หยุดยา','\\bEFM|tachysystole'),
H('จุดตัดสินใจ',25),P('PV ซ้ำตามเวลา','ทุก 2–4 ชั่วโมง|ตรวจภายในซ้ำ','PV ซ้ำ|re-?examin'),CR(P('Cesarean section เมื่อมี CPD หรือไม่คืบหน้าหลังแรงพอ','ผ่า(ตัด)?คลอด','c(a)?esarean|\\bC/?S\\b'))],
gray='3. แนวทางการรักษา')]],
'ครรภ์แรก 28 ปี ที่ 38 สัปดาห์ เปิดช้าแล้ว<b>ค้างที่ 8 cm นาน 4 ชั่วโมง</b> มีสามคำถามคือ<b>ชื่อความผิดปกติ เหตุส่งเสริม และแนวทางรักษา</b> คำตอบของสองข้อหลังซ่อนอยู่ในช่องหดรัดตัวและช่องหมายเหตุ',
'ให้มองมดลูกเป็นเครื่องยนต์ ช่วงเช้าเครื่องเดินดี ปากมดลูกจึงเปิดเร็วตามเกณฑ์ หลัง 11 โมง<b>รอบเครื่องค่อย ๆ ตก</b> พร้อมกับสามเรื่องที่เกิดไล่กัน คือได้ยาแก้ปวดที่กดประสาท ไม่ได้ปัสสาวะ และไม่มีใครเติมน้ำ เส้นกราฟเริ่มเอียงน้อยลงก่อน แล้วจึงราบ ลำดับนี้สำคัญ เพราะบอกว่า<b>แรงตกมาก่อนการหยุด</b> ไม่ใช่ชนทางตันแล้วค่อยหมดแรง ถ้าเป็นทางตันเรามักเห็นมดลูกบีบแรงขึ้น ศีรษะบวม กระดูกเกยกัน และแม่ปวดไม่หยุด ซึ่งเธอไม่มีเลย ท่าท้ายทอยหลังเป็นส่วนเสริม เพราะศีรษะที่ไม่แนบทำให้ปากมดลูกไม่ถูกยืด รีเฟล็กซ์ที่เรียก oxytocin ของร่างกายก็เบาลง แรงยิ่งตก เป็นวงจรที่ตัดได้ด้วยการเติมแรงจากภายนอก เมื่อแรงกลับมา ศีรษะจะถูกดันลงถึงพื้นเชิงกรานซึ่งช่วยหมุนท้ายทอยมาด้านหน้าเอง <b>การให้ oxytocin จึงแก้ได้ทั้งแรงและท่า</b> และเป็นการทดสอบว่าทางกว้างพอจริงหรือไม่ · ไฟล์เฉลยข้อหนึ่งว่า <b>"protracted active phase dilatation, secondary arrest of dilatation"</b> ข้อสองและสามไม่ได้จด',
['ตอบ <b>prolonged latent phase</b> เพราะเจ็บมาทั้งวัน — จะถูกถ้าเป็นครรภ์แรกที่เจ็บสม่ำเสมอ<b>เกิน 20 ชั่วโมงแล้วยังไม่เข้า active phase</b>',
'ตอบ <b>arrest of descent</b> เพราะ station −1 ตลอด — จะถูกถ้าเป็นหญิงที่<b>เปิดหมดและเบ่งแล้ว</b>ศีรษะไม่ลง เธอยังอยู่ระยะที่หนึ่ง',
'เลือก <b>cesarean section ทันที</b> — จะถูกถ้าเป็นหญิงที่หยุดเปิด 4 ชั่วโมง<b>ทั้งที่แรงถึง 200 Montevideo units</b> หรือมี molding 3+ กับเชิงกรานแคบ',
'เลือก <b>ให้ยานอนหลับแล้วพัก</b> — จะถูกถ้าเป็นหญิงที่เปิด 2 cm หดไม่เป็นจังหวะ <b>ยังอยู่ latent phase</b> ที่ 8 cm การพักทำให้เสี่ยงติดเชื้อโดยเปล่าประโยชน์'],
'กราฟสองส่วนต้อง<b>ให้สองชื่อ</b> ตอบ arrest อย่างเดียวได้ครึ่งเดียว · ข้อสามคนมักเขียน “oxytocin หรือ C/S” โดยไม่บอกว่าเลือกเมื่อไร ให้เขียนเป็น<b>ทางแยก: ไม่มี CPD กับมี CPD</b> · ช่องหมายเหตุที่เขียนว่า bladder palpable ไม่ใช่ข้อมูลประกอบ เป็นเหตุที่แก้ได้ใน 2 นาที',
['แกน: <b>เอียงน้อย = ช้า · ราบ = หยุด → หา 3P → ไม่คับเติมแรง คับผ่า</b>',
'Active phase เริ่ม: Friedman ราว 3–4 cm · <b>ACOG 2024 ที่ 6 cm</b> ช่วงที่คิดในใบนี้ผิดปกติทั้งสองแบบ',
'เกณฑ์ครรภ์หลัง: เปิด <b>≥ 1.5 cm/ชม.</b> ช้ากว่านี้ให้ระวังก่อนเร่ง เพราะมดลูกแตกง่ายกว่า',
'ห้ามเร่งด้วย oxytocin: CPD, ท่าขวาง, รกเกาะต่ำ, <b>เคยผ่าคลอดแบบ classical</b>, FHR Category III',
'ถ้าคลำแรงไม่ชัด: ใส่ <b>IUPC</b> ตั้งเป้า ≥ 200 Montevideo units',
'ค้างนานเสี่ยง: <b>intraamniotic infection, PPH, แผลฉีก</b> ทารกติดเชื้อ จึงลดจำนวน PV',
'สัญญาณอันตรายระหว่างเร่ง: <b>ปวดไม่คลาย รอยคอดหน้าท้อง เลือดออก</b> FHR ช้า → หยุดยา ประเมินมดลูกแตก'],
'<b>เห็นด้วยกับไฟล์ตามเกณฑ์ Friedman ความมั่นใจสูง</b> · เกณฑ์ ACOG 2024 ต่างออกไป คือต้องแรงพอ 4 ชั่วโมงหรือได้ oxytocin 6 ชั่วโมงก่อนจึงเรียก active-phase arrest · สาเหตุและการรักษาไฟล์ไม่ได้จด ใบจริงอาจมีเหตุต่างจากนี้ ตอนสอบ<b>เขียนครบ 3P แล้วแยกทางตาม CPD</b>',
'<b>"ช้า–หยุด · แรงตก หัวหงาย ฉี่เต็ม · เติมแรงก่อน ผ่าทีหลัง"</b> (3P ของเธอ)',
'ACOG Clinical Practice Guideline No. 8 First and Second Stage Labor Management (2024); แนวทาง RTCOG OB 65-028 การชักนำการคลอด (2565); Williams Obstetrics 26th ed. (2022)',
['ได้ oxytocin 3 ชั่วโมง หดทุก 2–3 นาที เปิดจาก 8 เป็น 10 cm → <b>ให้เบ่งคลอดทางช่องคลอด</b> เตรียมป้องกัน PPH',
'แรงพอครบ 4 ชั่วโมงแล้วยัง 8 cm → <b>cesarean section</b> ให้ cefazolin 2 g IV ก่อนลงมีด',
'ใบเดียวกันแต่ยังไม่น้ำแตก ศีรษะแนบดี → <b>amniotomy ร่วมกับ oxytocin</b>',
'ระหว่างเร่งหด 7 ครั้งใน 10 นาที FHR ลงเหลือ 90 → <b>หยุด oxytocin นอนตะแคง ให้ terbutaline 250 µg SC</b>'],
topic='case',long=True,flag='⚠ ไฟล์ไม่มี labor record และ labor curve เว็บแต่งตารางทั้งใบให้ตรงกับคีย์ข้อ 1 · ข้อ 2 และ 3 เว็บเฉลยเอง')
m.save()
