from _save import save,mkap
K=lambda n:'MDCU73|RoD|'+n
P={}
P[K('49')]=dict(
interp='เด็กโรคตับเรื้อรังแบบ<b>น้ำดีคั่ง PT และ aPTT ยาวทั้งคู่ แต่เกล็ดเลือดปกติ</b> — ถามสาเหตุที่เข้าที่สุด ต้องใช้หลักว่า<b>vitamin K ละลายในไขมัน</b> และรู้ว่า factor ใดอยู่ใน PT กับ aPTT',
why='Vitamin K ต้องอาศัย<b>น้ำดีในการดูดซึม</b> เมื่อ cholestasis น้ำดีลงลำไส้น้อยจึงขาด ตับเติม γ-carboxyl ให้ <b>factor II, VII, IX, X</b> ไม่ได้ VII ครึ่งชีวิตสั้นสุดราว 6 ชั่วโมง <b>PT จึงยาวก่อน</b> พอขาดมาก II, IX, X ลดตามทำให้ aPTT ยาวด้วย ส่วนเกล็ดเลือดและ fibrinogen ปกติซึ่งค้าน DIC พิสูจน์โดยให้ <b>vitamin K ทางฉีด</b> PT ควรดีขึ้นใน 24 ชั่วโมง ถ้าไม่ดีขึ้นแปลว่าตับสร้าง factor ไม่ไหว · ไฟล์จดช้อยเดียวคือ <b>"Vit k def"</b> จึงถือเป็นคำตอบ A ส่วนโจทย์เดิมเขียนว่า <b>"PT,PTT prolong"</b>',
wrong=dict(
B='Hemophilia A ขาด factor VIII จึง<b>aPTT ยาวตัวเดียว PT ปกติ</b> และไม่เกี่ยวกับตับ — จะถูกถ้าเป็นเด็กชาย 1 ปีเริ่มเดิน <b>เข่าบวมเลือดออกในข้อ</b> น้าชายเป็นเหมือนกัน aPTT 90 PT ปกติ',
C='DIC ทำให้ PT และ aPTT ยาวได้ แต่ต้องมี<b>เกล็ดเลือดต่ำ fibrinogen ต่ำ D-dimer สูง</b> — จะถูกถ้าเป็นเด็ก 3 ปี septic shock <b>เลือดซึมรอยเจาะ platelet 30,000</b> fibrinogen 80',
D='vWD มี<b>เลือดออกตามเยื่อบุ</b> PT ปกติ aPTT ปกติหรือยาวเล็กน้อย — จะถูกถ้าเป็นเด็กหญิง 13 ปี<b>ประจำเดือนมากและกำเดาบ่อย</b> แม่เป็นเหมือนกัน vWF activity ต่ำ',
E='Factor VII deficiency ทำให้ <b>PT ยาวตัวเดียว</b> เพราะ VII ไม่อยู่ใน intrinsic pathway — จะถูกถ้าเป็นเด็ก 4 ปีตับปกติ <b>กำเดาไหลบ่อย PT 30 aPTT ปกติ</b> และให้ vitamin K แล้วไม่ดีขึ้น'),
trap='เห็น <b>PT และ aPTT ยาวทั้งคู่</b>แล้วเลือก DIC — ให้ดู<b>เกล็ดเลือด</b>ก่อน ถ้าปกติ DIC น่าจะเป็นน้อย แล้วใช้คำว่า<b>cholestatic</b> เชื่อมไปที่การดูดซึมวิตามินละลายในไขมัน',
summary=[
'Cholestasis → ขาดวิตามินละลายในไขมัน: <b>A = ตา · D = rickets · E = ataxia, reflex หาย · K = เลือดออก</b>',
'อ่านผล: <b>PT เดี่ยว = VII หรือขาด K ระยะแรก · aPTT เดี่ยว = VIII, IX, XI · ยาวคู่ = ขาด K มาก ตับวาย DIC</b>',
'แยกสามภาวะ: <b>ขาด K = V, VIII ปกติ · ตับวาย = V ต่ำ VIII ปกติหรือสูง · DIC = V, VIII ต่ำทั้งคู่</b>',
'รักษา: <b>vitamin K1 ช้า ๆ ทาง IV หรือ SC</b> เพราะกินแล้วดูดซึมไม่ดี เลี่ยง IM ขณะเลือดยังแข็งตัวผิดปกติ',
'เลือดออกรุนแรง: <b>vitamin K IV + FFP 10–15 mL/kg</b> หรือ prothrombin complex ไม่รอ vitamin K ออกฤทธิ์',
'ดูแลระยะยาว: <b>เสริมวิตามิน A, D, E, K ชนิดผสมน้ำ และ MCT oil</b> แล้วติดตาม INR กับระดับวิตามิน',
'ทารกเหลืองนาน &gt;2 สัปดาห์พร้อมเลือดออก: คิดถึง <b>biliary atresia + late VKDB</b> ตรวจ direct bilirubin ทันที'],
opinion='เห็นด้วยกับคำตอบ A <b>ความมั่นใจปานกลางถึงสูง</b> — คีย์ในไฟล์มีช้อยเดียวและไม่มีผลเกล็ดเลือด เว็บเติม cholestatic กับเกล็ดเลือดปกติให้ชัด ต้นฉบับที่เขียนแค่ chronic liver disease อาจเป็น<b>ตับสร้าง factor ไม่ได้</b>ด้วย',
mnemonic='<b>"น้ำดีไม่ลง → K ไม่เข้า → 2, 7, 9, 10 ตก → PT ยาวก่อน"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Cholestasis; Vitamin K deficiency; Disorders of hemostasis)',
variants=[
'เด็ก biliary atresia INR 2.4 ได้ vitamin K IV แล้ว 24 ชม. INR 1.1 → <b>ยืนยันขาด vitamin K ตับยังสร้างได้</b>',
'เด็กตับอักเสบเฉียบพลัน สับสน INR 3 ไม่ลดหลังได้ vitamin K → <b>acute liver failure ส่งศูนย์ปลูกถ่ายตับ</b>',
'ทารก 5 สัปดาห์นมแม่ล้วน ไม่ได้ฉีดยาแรกเกิด ซึม กระหม่อมโป่ง → <b>late VKDB เลือดออกในสมอง</b>',
'เด็ก cholestasis เดินเซ reflex หาย → <b>vitamin E deficiency</b> ตรวจระดับในเลือดและเสริม'])
P[K('50')]=dict(
interp='เด็ก 10 ปี<b>ปวดลิ้นปี่เรื้อรังจนตื่นกลางดึก อาเจียน น้ำหนักลด ซีดเล็กน้อย</b> และแม่เพิ่งเป็น duodenal ulcer = โรคกรดกลุ่ม <b>gastritis/peptic ulcer จาก H. pylori</b> — ถามวินิจฉัยที่ใกล้ที่สุดในช้อย',
why='<b>H. pylori</b> มักติดในวัยเด็กจาก<b>คนในบ้าน โดยเฉพาะแม่</b> ทางปากหรืออุจจาระ แม่ที่เป็น duodenal ulcer จึงเป็นเบาะแสสำคัญ เชื้อทำให้ antral gastritis กระตุ้น gastrin และกรด จนเกิดแผลใน duodenum ได้ ปวดลิ้นปี่จน<b>ตื่นกลางดึก</b> อาเจียน น้ำหนักลด และซีด เป็น <b>alarm features</b> ที่ต้องส่องกล้องพร้อมตัดชิ้นเนื้อ ไม่ควรให้ยาลดกรดแล้วรอ ในช้อยไม่มี peptic ulcer จึงเลือก gastritis ที่เป็นกลไกเดียวกัน · ตรงคีย์ในไฟล์ตอบ A ซึ่ง<b>ไฮไลต์คำว่า "ulcer"</b> และผู้จดเขียนว่า <b>"ปล.มีน้ำหนักลดด้วย"</b>',
wrong=dict(
B='Chronic pancreatitis ปวดลิ้นปี่<b>ร้าวไปหลัง เป็นหลังอาหารมัน</b> มี steatorrhea หรือปวดซ้ำจากยีน — จะถูกถ้าเป็นเด็ก 10 ปี<b>lipase สูงซ้ำหลายครั้ง อุจจาระมันลอย</b> CT เห็นหินปูนที่ตับอ่อน',
C='Abdominal migraine ปวด<b>รอบสะดือเป็นพัก ๆ นาน ≥1 ชั่วโมง</b> ช่วงระหว่างครั้งปกติดี ไม่ผอม — จะถูกถ้าเป็นเด็ก 8 ปีปวดเป็นรอบทุกเดือน <b>ซีด คลื่นไส้ แพ้แสง</b> แม่เป็น migraine',
D='IBD ทำให้น้ำหนักลดและซีดได้ แต่เด่นที่<b>ท้องเสียเรื้อรัง ถ่ายเลือด ปวด RLQ</b> — จะถูกถ้าเป็นเด็ก 13 ปีท้องเสีย 3 เดือน <b>แผลรอบทวาร โตช้า calprotectin สูง</b>',
E='Functional dyspepsia ต้อง<b>ไม่มีสัญญาณอันตราย</b> และตรวจแล้วไม่พบโรค — จะถูกถ้าเป็นเด็ก 12 ปี<b>อิ่มเร็ว จุกลิ้นปี่หลังอาหาร 3 เดือน</b> น้ำหนักขึ้นดี หลับได้ ตรวจปกติ'),
trap='คิดว่าปวดท้องเรื้อรังในเด็กเป็น <b>functional</b> เสมอ หรือหา "peptic ulcer" ไม่เจอแล้วลังเล — <b>ปวดจนตื่น น้ำหนักลด ซีด</b> คือ organic และประวัติแม่เป็น ulcer ชี้ไปที่ H. pylori',
summary=[
'Alarm ของปวดท้องเรื้อรัง: <b>ตื่นกลางดึก น้ำหนักลด อาเจียนมาก เลือดออก ซีด ไข้ โตช้า ปวดห่างสะดือ</b>',
'H. pylori ในเด็ก: ยืนยันด้วย <b>EGD + ชิ้นเนื้อ พร้อมเพาะเชื้อหรือตรวจความไวยา</b> ไม่ใช้ test and treat',
'EGD อาจเห็น <b>antral nodularity</b> และแผลที่ duodenal bulb; ในเด็กไม่ใช้ serology วินิจฉัย',
'รักษา: เลือกตามผลความไวยา เช่น <b>PPI + amoxicillin + metronidazole หรือ clarithromycin 14 วัน</b>',
'ตรวจว่าหายขาด: <b>UBT หรือ stool antigen อย่างน้อย 4 สัปดาห์หลังจบยา</b> โดยหยุด PPI ก่อน 2 สัปดาห์',
'ซีดจาก H. pylori: <b>ดูดซึมเหล็กลดหรือเลือดออกแฝง</b> คิดถึงเมื่อขาดเหล็กแล้วไม่ตอบสนองต่อยาเหล็ก',
'สาเหตุ ulcer อื่น: <b>NSAID, steroid ร่วม NSAID, stress ในผู้ป่วยหนัก, Zollinger-Ellison, Crohn</b>'],
opinion='เห็นด้วยกับคำตอบ A ตามคีย์ในไฟล์ <b>ความมั่นใจปานกลางถึงสูง</b> — อาการจริงเข้ากับ <b>peptic ulcer disease</b> มากที่สุด แต่ไม่มีในช้อย gastritis จาก H. pylori จึงใกล้สุด ช้อย E ต้นฉบับจดว่า "จำไม่ได้" ถ้าเดิมเป็น PUD คำตอบจะเปลี่ยน',
mnemonic='<b>"แม่เป็น ulcer + ลูกปวดจนตื่น = H. pylori ส่องกล้อง"</b>',
guide='Joint ESPGHAN/NASPGHAN Guidelines for Management of Helicobacter pylori in Children and Adolescents (update 2023, JPGN 2024); Rome IV Criteria (2016); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก 9 ปีปวดรอบสะดือ โตดี ตรวจและแลปปกติ พ่อแม่ขอตรวจ H. pylori → <b>ไม่ตรวจเพื่อ test and treat</b>',
'เด็กปวดลิ้นปี่เรื้อรัง ปวดท้องเฉียบพลัน หน้าท้องแข็ง ฟิล์มมี free air → <b>perforated ulcer ผ่าตัด</b>',
'รักษา H. pylori ครบ 14 วันแล้ว 6 สัปดาห์ต่อมา ตรวจอะไร → <b>urea breath test หรือ stool antigen</b>',
'เด็กแผลหลายตำแหน่งถึง jejunum ท้องเสีย H. pylori ลบ → <b>วัด fasting gastrin หา gastrinoma</b>'])
P[K('51')]=dict(
interp='ทารกหญิงมี<b>scalp defect ปากแหว่ง VSD และส้นเท้านูน (rocker-bottom)</b> = <b>trisomy 13 (Patau)</b> — ช้อยไม่มี 47,+13 จึงต้องอ่าน karyotype ว่าแบบใดได้ 13q เกินมา',
why='<b>Scalp defect (aplasia cutis)</b> เป็นเบาะแสที่ชี้ trisomy 13 มากกว่า 18 เมื่อรวมกับปากแหว่งและ VSD จึงเข้ากับ Patau ส่วนใหญ่ราว 80% เป็น 47,+13 อีกราว 20% เป็น <b>Robertsonian translocation</b> สูตร <b>46,XX,-14,+t(13q;14q)</b> อ่านว่ามี 13 ปกติสองแท่ง 14 หายไปหนึ่งแท่ง แล้วมีแท่งรวม 13q กับ 14q มาแทน จึงได้ <b>13q สามชุด แต่ 14q สองชุดเท่าปกติ</b> จำนวน 46 จึงไม่ได้แปลว่าปกติ ต้องตรวจ karyotype พ่อแม่ต่อ เพราะอาจเป็นพาหะ 45 แท่ง · ตรงคีย์ในไฟล์ <b>ไฮไลต์ชมพูข้อ 4</b> ซึ่งคือ D ในเว็บ',
wrong=dict(
A='Trisomy 18 มี VSD และ rocker-bottom ได้เหมือนกัน แต่เด่นที่<b>กำนิ้วซ้อน ท้ายทอยนูน คางเล็ก</b> — จะถูกถ้าเป็นทารกหญิง 1,900 g ครบกำหนด <b>นิ้วชี้ทับนิ้วกลาง อกสั้น VSD</b>',
B='XY เป็น<b>เพศชาย</b> จึงขัดกับโจทย์ตั้งแต่ต้น และ trisomy 21 ไม่มี scalp defect — จะถูกถ้าเป็นทารก<b>ชาย</b>ตัวอ่อน หน้าแบน ตาเฉียงขึ้น <b>single palmar crease และ AVSD</b>',
C='del(5q) ไม่ใช่กลุ่มอาการนี้ และอย่าสับสนกับ <b>5p- (cri-du-chat)</b> — จะถูกถ้าเป็นหญิงสูงอายุ<b>ซีด MCV สูง เกล็ดเลือดปกติหรือสูง</b> ไขกระดูกเป็น MDS with isolated del(5q)',
E='t(14q;21q) ให้ <b>21q สามชุด</b> จึงเป็น Down syndrome แบบ translocation — จะถูกถ้าเป็นทารกหญิงตัวอ่อน <b>ตาเฉียง ลิ้นยื่น AVSD</b> และแม่เป็นพาหะ 45 แท่ง'),
trap='เห็น <b>rocker-bottom + VSD</b> แล้วเลือก +18 หรือเห็น 46 แล้วคิดว่าปกติ — ให้ยึด <b>scalp defect กับปากแหว่ง = 13</b> แล้วหาช้อยที่มี 13q ในแท่งเชื่อม',
summary=[
'Patau: <b>holoprosencephaly ตาเล็ก ปากแหว่งเพดานโหว่ scalp defect นิ้วเกิน</b> หัวใจผิดปกติราว 80%',
'แยกจาก 18: <b>13 = หน้าแนวกลาง + scalp defect + นิ้วเกิน · 18 = กำนิ้วซ้อน + ท้ายทอยนูน + SGA</b>',
'อ่านสูตร: <b>46 + แท่งเชื่อม = unbalanced เป็นโรค · 45 + แท่งเชื่อม = balanced เป็นพาหะ</b>',
'Robertsonian เกิดกับ <b>acrocentric 13, 14, 15, 21, 22</b> แขนยาวเชื่อมกัน แขนสั้นหายไปโดยไม่เกิดโรค',
'พบ translocation → <b>karyotype พ่อแม่</b>; ถ้าทั้งคู่ปกติแสดงว่าเกิดใหม่ ความเสี่ยงซ้ำจึงต่ำ',
'พาหะ t(13;14) พบบ่อยสุดในคน <b>เสี่ยงได้ลูกเป็น Patau ราว ≤1%</b> แต่แท้งซ้ำหรือมีบุตรยากได้มากขึ้น',
'หลังคลอด: <b>echo, ultrasound สมองและไต ตรวจตา</b> ส่วนใหญ่เสียชีวิตในปีแรก จึงวางเป้าหมายดูแลกับครอบครัว'],
opinion='เห็นด้วยกับคำตอบ D ตามคีย์ในไฟล์ <b>ความมั่นใจสูง</b> — เป็นช้อยเดียวที่ทำให้มี 13q สามชุด จุดที่ไม่เข้าคือโจทย์จด <b>hypertelorism</b> แต่ Patau แบบฉบับมักตาชิด (hypotelorism) น่าจะจดคลาดเคลื่อน และไม่เปลี่ยนคำตอบ',
mnemonic='<b>"13 = Scalp + Cleft + Polydactyly · เห็น 46 ให้ดูแท่งเชื่อมก่อนบอกว่าปกติ"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Cytogenetics); Smith\'s Recognizable Patterns of Human Malformation 8th ed. (2021)',
variants=[
'พ่อปกติทุกอย่าง karyotype 45,XY,der(13;14) แปลว่า → <b>พาหะ balanced Robertsonian translocation</b>',
'ทารก 47,XX,+13 พ่อแม่ถามว่าต้องเจาะโครโมโซมตนเองไหม → <b>ไม่จำเป็น เพราะเป็น nondisjunction</b>',
'แม่เป็นพาหะ t(21;21) ถามโอกาสที่ลูกคลอดมีชีพจะเป็น Down syndrome → <b>เกือบ 100% ให้คำปรึกษาก่อนมีบุตร</b>',
'ทารกร้องเสียงแหลมคล้ายแมว ศีรษะเล็ก ตาห่าง → <b>5p deletion (cri-du-chat syndrome)</b>'])
P[K('52')]=dict(
interp='เด็ก 2 ปีมี<b>continuous murmur ที่ right upper sternal border ดังสุดตอนนั่ง และเบาลงเมื่อหันคอ</b> = เสียงที่<b>เปลี่ยนตามท่าและหลอดเลือดดำที่คอ</b> — ถามชนิดของเสียง โดยเว็บตอบต่างจากคีย์',
why='Venous hum เกิดจากเลือดใน<b>internal jugular vein ไหลเร็วลง SVC</b> ตามแรงโน้มถ่วงเมื่อนั่ง จึงได้ยินเสียงฮัมต่อเนื่องที่<b>ใต้หรือเหนือไหปลาร้าขวา</b> เมื่อนอนหงาย กด vein หรือหันคอ การไหลเปลี่ยน เสียงจึง<b>เบาหรือหาย</b> ส่วน PDA เป็นรูต่อระหว่าง aorta กับ pulmonary artery ไหลตลอดรอบหัวใจ เสียงอยู่ใต้ไหปลาร้า<b>ซ้าย</b>และไม่เบาลงเพราะหันคอ · คีย์ในไฟล์ตอบ C โดย<b>ขีดฆ่า "right" แก้เป็น "Left"</b> แล้วกากบาท B แต่เว็บตอบ B เพราะข้อความพิมพ์เดิมเป็น right และมีคำว่า <b>"softer when the neck is turned"</b>',
wrong=dict(
A='Carotid bruit ในเด็กเป็นเสียง<b>systolic สั้นเหนือไหปลาร้า</b> ไม่ต่อเนื่อง ลดเมื่อเหยียดไหล่ไปหลัง — จะถูกถ้าเป็นเด็ก 6 ปีสบายดี มี<b>early systolic murmur ที่คอเหนือ clavicle</b> หายเมื่อเหยียดไหล่',
C='PDA เป็น continuous จริง แต่เป็น <b>machinery ใต้ไหปลาร้าซ้าย พร้อม bounding pulse</b> ไม่ขึ้นกับการหันคอ — จะถูกถ้าเป็นเด็ก 2 ปีคลอดก่อนกำหนด <b>pulse pressure กว้าง เสียงคงที่ทุกท่า</b>',
D='AR เป็น <b>early diastolic decrescendo</b> ที่ left sternal border ฟังชัดเมื่อโน้มตัวหายใจออก ไม่ใช่ continuous — จะถูกถ้าเป็นเด็ก 12 ปีเคยเป็น rheumatic fever <b>ชีพจรแรงแล้วยุบเร็ว</b>',
E='Peripheral pulmonary stenosis เป็น <b>systolic ejection murmur ร้าวไปรักแร้และหลังสองข้าง</b> — จะถูกถ้าเป็นทารก 3 สัปดาห์ดูดี โตดี ได้ยินเสียงเบาที่<b>รักแร้และหลัง</b> ซึ่งหายก่อน 6 เดือน'),
trap='จำว่า <b>continuous murmur = PDA</b> แล้วตอบทันที หรือแก้โจทย์ให้เข้ากับโรคที่จำได้ — ให้ดู<b>ข้าง (ขวาหรือซ้าย) และการเปลี่ยนตามท่า/คอ</b> ก่อนเสมอ PDA ไม่หายเมื่อหันคอ',
summary=[
'Venous hum: <b>continuous ใต้ไหปลาร้าขวา ดังตอนนั่ง หายเมื่อนอนหรือกด jugular vein</b> พบบ่อยอายุ 3–8 ปี',
'ทดสอบข้างเตียง: <b>ให้นอนหงาย หันศีรษะ หรือกด jugular vein เบา ๆ</b> ถ้าเสียงหายก็ยืนยันได้ทันที',
'Innocent murmur ชนิดอื่น (Still, pulmonary flow) เป็น <b>systolic และดังขึ้นเมื่อนอนหงาย</b> สวนทางกับ venous hum',
'PDA: <b>machinery murmur ใต้ไหปลาร้าซ้าย + bounding pulse + pulse pressure กว้าง</b> เสียงดังสุดราว S2',
'ต้องตรวจต่อเมื่อ: <b>≥3/6, thrill, diastolic เดี่ยว, S2 ผิดปกติ, click, femoral pulse เบา</b> หรือโตช้า',
'Continuous murmur ที่เป็นโรค: <b>PDA, coronary AV fistula, AVM, collateral, BT shunt</b> ไม่หายเมื่อเปลี่ยนท่า',
'ครบลักษณะ innocent: <b>อธิบายครอบครัว ไม่ต้องทำ echo ไม่จำกัดกิจกรรม</b> และไม่ต้องให้ IE prophylaxis'],
opinion='ไม่เห็นด้วยกับคีย์ C ตอบ <b>B ความมั่นใจสูง</b> ตามข้อความพิมพ์เดิม — คีย์แก้โจทย์เป็น Left จึงได้ PDA แต่ต่อให้เป็นซ้าย PDA ก็<b>ไม่ดังสุดตอนนั่งหรือเบาลงเมื่อหันคอ</b> อายุ 2 ปีเล็กกว่าช่วงพบบ่อยเล็กน้อย ไม่ใช่ข้อค้าน',
mnemonic='<b>"นั่งดัง นอนหาย หันคอเบา = Venous hum · ซ้าย ดังทุกท่า ชีพจรแรง = PDA"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (History and physical examination in cardiac evaluation); Park\'s Pediatric Cardiology for Practitioners',
variants=[
'เด็ก 5 ปีมีเสียงดนตรีสั่น ๆ systolic 2/6 ที่ LLSB ดังขึ้นเมื่อนอน S2 ปกติ → <b>Still murmur ไม่ต้องรักษา</b>',
'เด็ก 3 ปี PDA ขนาดปานกลาง หัวใจซ้ายโต ไม่มีเขียว → <b>ปิดด้วย transcatheter device</b>',
'เด็กเสียงต่อเนื่องใต้ไหปลาร้าขวา นอนแล้วหาย ผู้ปกครองขอ echo → <b>อธิบายว่าปกติ ไม่ต้องส่ง</b>',
'เด็ก 7 ปี S2 แยกกว้างคงที่ systolic ejection murmur ที่ LUSB → <b>atrial septal defect ส่ง echo</b>'])
save(P,'data_ped','zq73D5_02')
