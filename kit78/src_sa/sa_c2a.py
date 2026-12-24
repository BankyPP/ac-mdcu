from _sv import *
k='MDCU77|RoA|MEQ 1'
Q(k,
trap='คนมักเรียงลำดับผิดตอนอาการทรุด คือ<b>รอให้แม่ stable ก่อนแล้วค่อยผ่า</b> ทั้งที่ต้องกู้ชีพและผ่าคลอดไปพร้อมกัน · เลือดที่เห็นน้อยไม่ได้แปลว่าเบา เพราะอาจเป็น <b>concealed abruption</b> · ห้าม PV จนกว่าจะรู้ตำแหน่งรก (เคสนี้ U/S ยืนยันแล้วว่าไม่ใช่ previa) · มดลูกบีบทุก 4 นาทีหลังล้ม = ระคายจากรกลอก <b>ไม่ให้ tocolytic เป็นประจำ</b> · os ปิดและ FHR 80 = C/S ไม่ใช่ชักนำคลอด',
summary=[
'แกนของเคส: <b>abruption ใช้อาการของแม่และลูกตัดสิน</b> · stable + ก่อนกำหนด = เฝ้าใน รพ. · shock หรือ FHR ผิดปกติ = คลอดทันที',
'แยกจาก previa: abruption <b>ปวดท้อง มดลูกแข็งกดเจ็บ เลือดคล้ำ</b> · previa เลือดแดงสดไม่เจ็บ · U/S ปกติตัด abruption ทิ้งไม่ได้',
'ปัจจัยเสี่ยง: <b>เคยรกลอก</b>, HT/preeclampsia, trauma, บุหรี่/cocaine, PPROM, ติดเชื้อในโพรงมดลูก, อายุมาก, แฝด, น้ำคร่ำมาก',
'ช่วง stable: IV 2 เส้น, CBC, coagulogram, fibrinogen, crossmatch, <b>EFM ≥ 4 ชม. หลัง trauma</b> และ ≥ 24 ชม. ถ้ายังบีบตัวหรือมีเลือดออก · Rh ลบให้ anti-D',
'RTCOG OB 67-035 (2567): steroid ที่ 24–33<sup>+6</sup> สัปดาห์ <b>dexamethasone 5–6 mg IM q 12 h × 4</b> · MgSO<sub>4</sub> 4 g แล้ว 1 g/ชม. เมื่อจะคลอดก่อน 32 สัปดาห์',
'ช่วง shock: <b>emergency C/S + เลือด PRC:FFP:Plt 1:1:1</b> · cryoprecipitate เมื่อ fibrinogen &lt; 200 mg/dL · TXA 1 g IV ภายใน 3 ชม. เมื่อเกิด PPH',
'ระวังตามมา: <b>DIC, Couvelaire uterus, PPH</b>, ไตวายเฉียบพลัน, Sheehan syndrome'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ · วินิจฉัย traumatic abruption <b>ความมั่นใจสูง</b> · จุดที่ยังตีความได้: tocolytic ในรายที่ stable (ACOG PB 171 ห้ามชัดเมื่อเลือดออกจนไม่คงที่หรือทารกไม่ดี) และ<b>อายุครรภ์ที่ควรให้คลอด</b> ซึ่ง ACOG CO 831 (2021 ฉบับปัจจุบันที่แทน CO 764) ให้พิจารณาเป็นราย ๆ · ตอนสอบเขียน expectant พร้อม<b>เกณฑ์ให้คลอดทันที</b>',
mnemonic='<b>"PAIN = Abruption · PAINLESS = Previa"</b> และเมื่อทรุดให้ทำ <b>"3 พร้อมกัน"</b> — กู้ชีพ · ขอเลือด · เข้าห้องผ่าตัด',
variants=[
'รกลอก 36 สัปดาห์ ทารกเสียชีวิตแล้ว แม่ stable ปากมดลูกเปิด 4 cm → <b>คลอดทางช่องคลอด เจาะถุงน้ำ ± oxytocin</b> พร้อมเฝ้า DIC',
'ถุงน้ำแตกแล้วเลือดออกทันที ไม่ปวดท้อง FHR ทรุดเร็วทั้งที่แม่ปกติ → <b>vasa previa ผ่าคลอดฉุกเฉิน</b>',
'หลังผ่าคลอดจากรกลอก เลือดซึมทุกแผล fibrinogen 110 mg/dL → <b>DIC ให้ cryoprecipitate</b> ร่วมกับ PRC และ FFP',
'32 สัปดาห์ เคยผ่าคลอด 2 ครั้ง เลือดแดงสดไม่เจ็บ รกคลุม os → <b>previa ห้าม PV และหา placenta accreta</b>'])
S(k+'#3',exp='<ul><li><b>หลักการ</b>: ประเมินความรุนแรงของ abruption ก่อน — ถ้า <b>แม่ hemodynamically stable + ทารก reassuring + ไม่มี coagulopathy</b> และ GA ยังไม่ครบกำหนด (&lt; 34–36 wk) → <b>expectant management</b> ใน รพ.พร้อมให้ steroid (ตรงกับที่โจทย์ข้อถัดไปให้ไว้); ถ้าไม่ stable หรือ GA ≥ 34–36 wk → deliver</li><li>ที่ปากมดลูกปิดและไม่มีเลือดออกต่อ แต่ความเสี่ยง abruption ลุกลามยังมี: <b>ลักษณะตัวชี้ว่าแย่ลง</b> — BP ลด/PR เพิ่ม, uterine tone เพิ่ม, fundal height สูงขึ้น (เลือดคั่งหลังรก), FHR ผิดปกติ, DIC</li><li><b>Monitoring หลัง trauma</b> (Williams 26th): continuous EFM ≥ 4 h (ถ้ามี contraction &gt; 1 ครั้ง/10 นาที, เลือดออก, กดเจ็บ ฯลฯ ให้ต่อเนื่อง ≥ 24 h)</li><li><b>Corticosteroid</b> ที่ 24–34 wk ที่เสี่ยงคลอด: dexamethasone 6 mg IM q 12 h × 4 (RTCOG) หรือ betamethasone 12 mg IM q 24 h × 2 (ACOG CO 713); ให้ course เดียว</li><li><b>Tocolysis</b>: ACOG PB 171 (2016) ห้ามใช้เมื่อมี maternal bleeding with hemodynamic instability หรือ non-reassuring fetal status; abruption ที่ stable ไม่แนะนำให้ใช้เป็นประจำ (อาจบดบังการลุกลามของ abruption) · ตัวยา β-agonist (terbutaline) หลีกเลี่ยงเพราะ tachycardia/hypotension บดบังภาวะ shock</li><li><b>Anti-D</b> ถ้า Rh negative (300 μg ภายใน 72 ชม.); Kleihauer–Betke เพื่อปรับขนาดเมื่อมี fetomaternal hemorrhage ปริมาณมาก</li><li><b>เวลาให้คลอด</b>: ACOG CO 831 (2021 ฉบับปัจจุบัน แทน CO 818 และ CO 764) — ข้อมูลกำหนดเวลาคลอดของ chronic abruption ยังไม่พอ ให้ individualize ตามสถานการณ์ทางคลินิก (ไม่มี GA ตายตัว); ถ้าแม่ไม่ stable/fetal compromise/DIC → คลอดทันที</li><li>การตรวจ PV: ทำได้เพราะ U/S ยืนยันรก anterior upper segment แล้ว (ไม่ใช่ previa)</li></ul>')
k='MDCU77|RoA|MEQ 2'
Q(k,
trap='คนมักตอบ herpes เพราะเจ็บและหลายแผลเหมือนกัน ให้ดูว่า<b>ไม่มีตุ่มน้ำนำ ฐานเป็นหนอง ต่อมขาหนีบโต</b> แล้วยืนยันด้วย Gram stain · โจทย์เตือนให้เขียน dx เต็มรูป <b>“female 40 years, para 0-0-0-0”</b> · ยาทุกตัวต้องครบ dose + route + duration · ciprofloxacin ห้ามในหญิงตั้งครรภ์จึงต้องตรวจ UPT · ลืมตรวจ HIV กับ syphilis · COC ไม่ป้องกัน STI · bubo ต้องดูดหรือ I&amp;D',
summary=[
'แกนของเคส: <b>แผลเจ็บ + ต่อมขาหนีบโต + gram-negative coccobacilli เรียงแบบ school of fish</b> = chancroid จาก <i>H. ducreyi</i>',
'<b>เจ็บ</b>: chancroid (แผลลึก ฐานหนอง), HSV (ตุ่มน้ำเป็นกลุ่มแล้วแตกเป็นแผลตื้น)',
'<b>ไม่เจ็บ</b>: syphilis (แผลเดี่ยว ขอบแข็ง), LGV (แผลเล็กหายเร็วแล้วเกิด bubo), donovanosis (แดงแบบเนื้อสด เลือดออกง่าย)',
'ตรวจ: Gram stain/culture จากแผล, HSV PCR, darkfield หรือ syphilis serology, <b>anti-HIV</b>, GC/CT NAAT, UPT',
'CDC 2021 เลือก 1 สูตร: <b>azithromycin 1 g PO ครั้งเดียว</b> · ceftriaxone 250 mg IM ครั้งเดียว · ciprofloxacin 500 mg PO bid 3 วัน · erythromycin base 500 mg PO tid 7 วัน',
'นัดดูแผลที่ <b>3–7 วัน</b> ไม่ดีขึ้นให้ทบทวน dx, การติดเชื้อร่วม, HIV และเชื้อดื้อยา · ผล HIV/syphilis ลบให้ตรวจซ้ำที่ 3 เดือน',
'รักษาคู่ที่มีเพศสัมพันธ์ภายใน <b>10 วันก่อนเริ่มมีอาการ</b> แม้ไม่มีอาการ · งดเพศสัมพันธ์จนแผลหาย แล้วใช้ถุงยางทุกครั้ง'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ · <b>chancroid มั่นใจสูงหลังเห็นผล Gram stain</b> แต่ก่อนมีผลอยู่แค่ปานกลาง เพราะภาพและประวัติคล้าย HSV · สูตรยาตาม CDC 2021 มั่นใจสูง ต่างกันแค่ erythromycin ซึ่ง CDC ให้ tid ส่วนแนวทางไทยบางฉบับให้ qid · ไม่พบ CPG ของ RTCOG ที่ตรงเรื่องนี้ · ตอนสอบเขียน <b>azithromycin 1 g PO single dose</b> เป็นสูตรแรก',
mnemonic='<b>"ducreyi = do cry"</b> แผลเจ็บจนร้องไห้ · syphilis แผลแข็งแต่เงียบ ไม่เจ็บ',
variants=[
'แผลเดี่ยวขอบแข็งไม่เจ็บ 1 สัปดาห์ RPR และ TPHA บวก → <b>benzathine penicillin G 2.4 ล้าน unit IM ครั้งเดียว</b>',
'ตุ่มน้ำเป็นกลุ่มขึ้นที่เดิมปีละ 3 ครั้ง มีแสบนำก่อน → <b>recurrent HSV ให้ valacyclovir 500 mg PO bid 3 วัน</b>',
'แผลเล็กหายเอง แล้วต่อมขาหนีบบวมข้างเดียวมี groove sign → <b>LGV ให้ doxycycline 100 mg PO bid 21 วัน</b>',
'ตุ่มหนองบุ๋มกลางที่อวัยวะเพศ มีไข้และต่อมน้ำเหลืองโต → <b>สงสัย mpox ส่ง PCR จากรอยโรคและแยกผู้ป่วย</b>'])
k='MDCU77|RoA|Long case 1'
Q(k,
trap='หญิงวัยเจริญพันธุ์ที่อาเจียนต้อง<b>ตัดการตั้งครรภ์ก่อน</b> ที่ ER ให้แค่ metoclopramide แล้วส่งกลับจึงพลาด · จุดเสียคะแนนใหญ่คือให้ dextrose โดย<b>ไม่ให้ thiamine ก่อน</b> · hypochloremic alkalosis ต้องได้ NSS + KCl ไม่ใช่ D5W อย่างเดียว · มดลูก 12 สัปดาห์แต่ U/S ได้ 8 สัปดาห์ อธิบายด้วยแฝด และต้องแยก <b>mole</b> · HG ไม่ใช่ข้อบ่งชี้ยุติการตั้งครรภ์',
summary=[
'แกนของเคส: <b>ท้อง + อาเจียนจนขาดน้ำ + ketonuria + หาสาเหตุอื่นไม่ได้</b> = hyperemesis gravidarum และแฝดทำให้ hCG สูงกว่าปกติ',
'เกณฑ์เดิม: <b>น้ำหนักลด ≥ 5% ของก่อนท้อง</b> + ketonuria · Windsor definition เน้นเริ่มก่อน 16 สัปดาห์และกินดื่มตามปกติไม่ได้',
'ต้องตัด: mole, hyperthyroidism, gastroenteritis, PUD, <b>pancreatitis, hepatitis</b>, pyelonephritis และโรคทางสมอง',
'สารน้ำ: <b>NSS 1,000 mL ใน 1–2 ชม. แล้ว 125–150 mL/ชม.</b> · เติม KCl 20–40 mEq/L เมื่อมีปัสสาวะ · ตาม electrolytes ทุก 12–24 ชม.',
'<b>Thiamine 100 mg IV ก่อนหรือพร้อม dextrose</b> วันละครั้ง 2–3 วัน กัน Wernicke encephalopathy',
'ยาตาม ACOG PB 189 (2018): <b>pyridoxine ± doxylamine</b> → dimenhydrinate/promethazine/metoclopramide → ondansetron → methylprednisolone 16 mg q 8 h 3 วัน (เลี่ยงก่อน 10 สัปดาห์)',
'ดื้อยาและน้ำหนักลดต่อ → <b>enteral ก่อน parenteral</b> · ครรภ์แฝดระบุ chorionicity ตั้งแต่ไตรมาสแรก'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ · dx <b>hyperemesis gravidarum with dehydration ความมั่นใจสูง</b> · ที่ตีความได้คือ “PE สำคัญ 2 อย่าง” เราเลือก vital signs/hydration กับท้อง-ภายใน เพราะโจทย์ช่วงถัดไปให้ข้อมูลชุดนี้ และลำดับยาหลัง pyridoxine ซึ่งแต่ละตำราเรียงต่างกัน (เราใช้ ACOG PB 189) · ตอนสอบเขียน<b>สารน้ำ + thiamine + ยาเป็นขั้น</b>ให้ครบ',
mnemonic='<b>"น้ำ–เกลือ–B1–ยา–อาหาร"</b> — NSS · KCl · Thiamine ก่อน glucose · antiemetic เป็นขั้น · nutrition',
variants=[
'อาเจียนมา 4 สัปดาห์ ได้ D5W แล้วสับสน เดินเซ ตากระตุก → <b>Wernicke encephalopathy ให้ thiamine ขนาดสูง IV ทันที</b>',
'TSH ต่ำ FT4 สูง คอไม่โต TRAb ลบ ท้อง 10 สัปดาห์ → <b>gestational transient thyrotoxicosis รักษาประคับประคอง ไม่ให้ยาต้านไทรอยด์</b>',
'มดลูกโตเกินอายุครรภ์ U/S เป็น snowstorm → <b>complete mole ทำ suction curettage แล้วตาม hCG</b>',
'K 2.6 mEq/L และ EKG พบ QT ยาว → <b>แก้ K และ Mg ก่อน เลี่ยง ondansetron</b>'])
S(k+'#2',exp='<ul><li><b>Vital signs + hydration</b> ตอบได้ทันทีว่าต้องนอน รพ. ไหม: ชีพจรเร็ว, postural hypotension (SBP ลด ≥ 20 หรือ DBP ลด ≥ 10 mmHg เมื่อลุก), เยื่อบุแห้ง, ปัสสาวะน้อย = เสียน้ำมากพอที่จะต้องให้ IV fluid · ไข้ทำให้คิดถึงการติดเชื้อมากกว่า HG · น้ำหนักเทียบก่อนท้องใช้ดูว่าลด ≥ 5% หรือยัง</li><li><b>ตรวจท้อง ± ตรวจภายใน</b> บอกทั้งสาเหตุและโรคที่ต้องแยก: มดลูกโตเกินอายุครรภ์คิดถึงแฝดหรือ <b>mole</b> · กดเจ็บ epigastrium/RUQ คิดถึงกระเพาะ ตับอ่อน ตับ ถุงน้ำดี · กดเจ็บ RLQ คิดถึง appendicitis · ดูว่าปากมดลูกปิดและมีเลือดหรือไม่</li><li><b>ตรวจเพิ่มเมื่อสงสัย</b>: คอโต มือสั่น (hyperthyroidism) · ตัวตาเหลือง (hepatitis) · nystagmus, ataxia, สับสน (<b>Wernicke encephalopathy</b>)</li><li>ถ้าให้เลือกแค่ 2 อย่าง เลือกอย่างแรกที่บอก<b>ความรุนแรง</b> และอย่างที่สองที่บอก<b>สาเหตุ</b></li></ul>')
k='MDCU77|RoA|Long case 2'
Q(k,
trap='ประจำเดือนยังมาทุก 2–3 เดือน จึง<b>ยังไม่ใช่ postmenopause</b> (ต้องขาดครบ 12 เดือน) และเป็น stage −1 ไม่ใช่ −2 หรือ +1a · FSH แกว่งได้ ห้ามใช้ค่าเดียวตัดสิน · ต่อมไทรอยด์โต + ร้อน เหงื่อออก ต้อง<b>ตรวจ TSH/FT4 แยก hyperthyroidism</b> ก่อนโทษวัยทอง · มีมดลูกห้ามให้ estrogen เดี่ยว · ตัดมดลูกแล้วให้เดี่ยวได้ แต่อย่าลืมข้อยกเว้น endometriosis กับ subtotal hysterectomy',
summary=[
'แกนของเคส: <b>50 ปี ขาดประจำเดือน ≥ 60 วัน + FSH 60 + ร้อนวูบวาบ</b> = late menopausal transition, STRAW+10 <b>stage −1</b>',
'STRAW+10: −2 รอบต่างกัน ≥ 7 วัน · <b>−1 ขาด ≥ 60 วัน และ FSH ≥ 25 IU/L</b> · 0 = ประจำเดือนครั้งสุดท้าย · +1a = ปีแรกหลังจากนั้น',
'RTCOG GY 64-022 (2564): ข้อบ่งชี้ MHT คือ <b>VMS ปานกลางถึงรุนแรง, GSM</b>, ขาด estrogen ก่อน 45 ปี, ป้องกันกระดูกพรุน · มีมดลูกต้องได้ progestogen ≥ 10–14 วัน/เดือน',
'รูปแบบ: ยังมีประจำเดือนใช้ <b>cyclic</b> · หมดแล้วใช้ continuous combined · <b>ตัดมดลูกแล้วใช้ estrogen เดี่ยว</b>',
'ACOG CPG 13 (2026): เริ่ม<b>ก่อน 60 ปี หรือภายใน 10 ปี</b>หลังหมดประจำเดือน · ประเมินที่ 3 เดือน แล้วทุก 12 เดือน · ไม่กำหนดระยะสูงสุด',
'ข้อห้าม: <b>เลือดออกไม่ทราบสาเหตุ, มะเร็งเต้านม/เยื่อบุ, VTE, stroke/MI</b>, โรคตับ active, ตั้งครรภ์',
'ไม่ใช้ฮอร์โมน: <b>SSRI/SNRI, fezolinetant, elinzanetant</b> (ตรวจ LFT), gabapentin · clonidine ไม่ใช่ยาหลัก · GSM อย่างเดียวใช้ vaginal estrogen'],
opinion='ไม่มีเฉลยในไฟล์ให้เทียบ · late transition <b>stage −1 ความมั่นใจสูง</b> · อาจารย์บางท่านอาจรับคำว่า climacteric หรือ stage −2 แต่ขาดเกิน 60 วันตรงกับ −1 · แหล่งต่างกัน: “ขนาดต่ำสุด ระยะสั้นที่สุด ตามปีละครั้ง” เป็นหลักเดิม ส่วน <b>ACOG CPG 13 ปรับเป็นราย ๆ</b> และนัดที่ 3 เดือนก่อน · RTCOG มีฉบับใหม่ GY 68-037 กับ 69-040 ที่ยังไม่ได้อ่าน · ตอนสอบเขียน E+P พร้อมเหตุผลเรื่องเยื่อบุ',
mnemonic='<b>"มีมดลูก = E+P · ไม่มีมดลูก = E"</b> และ <b>"60-60-10"</b> — ขาด 60 วันคือ stage −1 · เริ่มก่อน 60 ปี หรือภายใน 10 ปี',
variants=[
'52 ปี ร้อนวูบวาบมาก เคยเป็น DVT → <b>ไม่ให้ MHT ใช้ SSRI/SNRI หรือ fezolinetant</b> หลังตรวจ LFT',
'60 ปี ช่องคลอดแห้ง เจ็บขณะมีเพศสัมพันธ์ ไม่มีอาการร้อน → <b>low-dose vaginal estrogen ไม่ต้องเติม progestogen</b>',
'ใช้ continuous combined MHT มา 9 เดือน ยังมีเลือดออก → <b>ทำ TVS และเก็บชิ้นเนื้อเยื่อบุโพรงมดลูก</b>',
'38 ปี ขาดประจำเดือน FSH สูงซ้ำ 2 ครั้ง → <b>POI ให้ฮอร์โมนทดแทนจนถึงอายุหมดประจำเดือนเฉลี่ยราว 51 ปี</b>'])
save('patch_sa_c2a')
