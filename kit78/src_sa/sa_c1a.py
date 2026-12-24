from _sv import *
_A=json.load(open('/tmp/case.json'))
def X(k,n,reps,tail=''):
  # แก้เฉพาะจุดจาก exp เดิม เก็บเนื้อหาที่ถูกไว้ครบ
  e=[s for s in _A[k]['subs'] if s['key']==f'{k}#{n}'][0]['exp']
  for a,b in reps:
    assert e.count(a)==1,(k,n,a,e.count(a));e=e.replace(a,b)
  if tail:
    assert e.endswith('</ul>');e=e[:-5]+tail+'</ul>'
  S(f'{k}#{n}',exp=e)

# ---------- PPROM 32 wk
k='ไฟล์ดำ||ข้อ 1'
Q(k,
trap='<b>ห้ามตรวจภายในด้วยนิ้ว</b> ถ้ายังไม่เจ็บครรภ์ เพราะเพิ่มการติดเชื้อและทำให้คลอดเร็วขึ้น · อายุครรภ์ 32 สัปดาห์ยังอยู่กลุ่ม <b>expectant</b> ไม่ใช่ 34–36<sup>+6</sup> · ให้ steroid ได้ แต่ <b>เลยเกณฑ์ MgSO<sub>4</sub></b> ซึ่งใช้เมื่อ &lt; 32 สัปดาห์ · tocolytic ไม่ใช่การรักษาหลัก และห้ามเมื่อสงสัยติดเชื้อ',
summary=[
'แกนของเคส: <b>PPROM 32 สัปดาห์ที่ยังไม่ติดเชื้อและไม่เจ็บครรภ์ → expectant</b> พร้อมยา 2 ตัว คือ antibiotic และ steroid',
'ยืนยันด้วย <b>sterile speculum</b> เห็นน้ำจาก os หรือ pooling ร่วมกับ nitrazine หรือ fern · Nile blue และ U/S ช่วยเมื่อไม่แน่ใจ',
'ลำดับคิด: <b>ติดเชื้อไหม → เจ็บครรภ์หรือทารกแย่ไหม → อายุครรภ์เท่าไร</b>',
'RTCOG OB 67-035 (2567): <b>ampicillin ร่วมกับ erythromycin 48 ชม.</b> แล้วกินต่อจนครบ 7 วัน · ห้าม co-amoxiclav',
'Steroid 1 course: <b>dexamethasone 6 mg IM q 12 h × 4</b> หรือ betamethasone 12 mg IM q 24 h × 2',
'ถึง 34 สัปดาห์ <b>คลอดหรือรอต่อได้ แต่ไม่เกิน 37</b> · ติดเชื้อ รกลอก หรือทารกแย่ คลอดทันที',
'เจ็บครรภ์ก่อน 37 สัปดาห์ให้ <b>GBS prophylaxis</b>: penicillin G 5 ล้านยูนิต แล้ว 2.5–3 ล้าน q 4 h หรือ ampicillin 2 g แล้ว 1 g q 4 h'],
opinion='เห็นด้วยกับไฟล์เรื่องการวินิจฉัย <b>ความมั่นใจสูง</b> · ไฟล์ให้รอจนถึง term ทางเดียว แต่ RTCOG 2567 และ ACOG PB 217 ให้เสนอคลอดได้ตั้งแต่ <b>34 สัปดาห์ และรอไม่เกิน 37</b> · ไฟล์ให้ azithromycin 1 g ทุกวัน 7 วัน สูตรมาตรฐานคือ <b>1 g ครั้งเดียว</b> · RTCOG ใช้ erythromycin ส่วน ACOG ยอมให้ azithromycin แทน ตอนสอบเขียน ampicillin ร่วมกับ macrolide ครบ 7 วัน',
mnemonic='<b>"SAGE"</b> ใน PPROM ก่อน 34 สัปดาห์ — Steroid · Antibiotic ยืด latency · GBS prophylaxis ตอนคลอด · Expectant จนมีข้อบ่งชี้',
variants=[
'PPROM 30 สัปดาห์ ปากมดลูกเปิด 6 cm เจ็บครรภ์ถี่ → <b>เพิ่ม MgSO<sub>4</sub> 4 g แล้ว 1 g/ชม. และ GBS prophylaxis</b>',
'วันที่ 3 ไข้ 38.6 °C มดลูกกดเจ็บ FHR 175 → <b>IAI ให้ ampicillin ร่วมกับ gentamicin แล้วให้คลอด</b>',
'น้ำเดิน 32 สัปดาห์ เคยแพ้ penicillin แบบ anaphylaxis ต้องคลอด → <b>GBS ใช้ clindamycin ถ้าเชื้อไว ไม่ไวใช้ vancomycin</b>',
'Nitrazine บวกแต่ไม่เห็น pooling และ fern ลบ เพิ่งมีเพศสัมพันธ์ → <b>นึกถึงผลบวกลวงจากอสุจิ</b>'])
S(k+'#2',exp='<ul><li><b>ทำไมเป็น PPROM:</b> ถุงน้ำแตก<b>ก่อนเจ็บครรภ์คลอด</b> = PROM และเกิดก่อน 37 สัปดาห์ = <b>preterm</b> PROM · เคสนี้ 32 สัปดาห์ น้ำใสไหลมาก และยังไม่เจ็บครรภ์ จึงครบทั้งสองเงื่อนไข</li><li><b>แยกจากภาวะใกล้เคียง:</b> preterm labor มีมดลูกหดรัดตัวและปากมดลูกเปลี่ยน · ปัสสาวะเล็ดกลั้นได้บางครั้งและ pH เป็นกรด · ตกขาวไม่ทำให้เกิด pooling</li><li><b>เขียนให้ได้คะแนนเต็ม:</b> ตาม format ไฟล์ดำ G_P_ GA __ wks with … แล้วต่อท้ายภาวะแทรกซ้อนถ้ามี เช่น with chorioamnionitis · เขียนแค่ “PROM” โดยไม่บอกว่า preterm จะเสียคะแนน เพราะอายุครรภ์เป็นตัวกำหนดการรักษา</li></ul>')
X(k,3,[
('<li>นอกไฟล์: GA 32 wk ยังไม่ถึงเกณฑ์ MgSO<sub>4</sub> ของ RTCOG (≤ 32 wk ตอนคลอด) แต่ถ้าคลอดก่อนครบ 32 wk ให้ได้</li>','<li><b>MgSO<sub>4</sub> ในเคสนี้:</b> อายุครรภ์ครบ 32 สัปดาห์แล้ว จึง<b>เลยเกณฑ์</b>ของทั้ง RTCOG OB 67-035 (2567) และ ACOG ที่ให้เมื่อจะคลอดก่อน 32 สัปดาห์ · ถ้าอายุครรภ์น้อยกว่านี้และใกล้คลอดให้ 4 g IV แล้ว 1 g/ชม. ไม่เกิน 24 ชม.</li><li><b>Macrolide:</b> RTCOG ใช้ erythromycin · ACOG ยอมให้ azithromycin 1 g PO ครั้งเดียวแทนได้ · ห้าม amoxicillin-clavulanate เพราะเพิ่ม necrotizing enterocolitis ในทารก</li>'),
('<b>คลอดช่วง 24–32 wk ให้ MgSO<sub>4</sub> for neuroprotection</b>','<b>คลอดช่วง 24 ถึงก่อน 32 wk ให้ MgSO<sub>4</sub> for neuroprotection</b>')])

# ---------- PROM 34 wk ท่าก้น
k='ไฟล์ดำ||ข้อ 2'
Q(k,
trap='34 สัปดาห์<b>ไม่ใช่กลุ่ม 24–33<sup>+6</sup></b> จึงไม่ให้ antibiotic ยืด latency, MgSO<sub>4</sub> หรือ tocolytic · dexamethasone ต้อง <b>q 12 h × 4</b> ไม่ใช่ q 6 h · <b>ท่าก้น</b>เปลี่ยน 2 อย่าง คือเสี่ยงสายสะดือย้อยเมื่อน้ำเดิน และถ้าจะให้คลอดต้องวางแผนผ่าคลอด ไม่ใช่เร่งด้วย oxytocin',
summary=[
'แกนของเคส: <b>late preterm PROM 34 สัปดาห์ เลือกคลอดหรือ expectant ก็ได้</b> แต่ต้องบอกเหตุผลและเกณฑ์หยุดรอ',
'RTCOG OB 67-035 (2567): 34–36<sup>+6</sup> สัปดาห์ <b>คลอดหรือรอ ไม่เกิน 37 สัปดาห์</b>',
'ระหว่างรอเฝ้าไข้ มดลูกกดเจ็บ เลือดออก และทำ NST ทุกวัน · คลอดทันทีเมื่อ<b>ติดเชื้อ เจ็บครรภ์ รกลอก สายสะดือย้อย หรือทารกแย่</b>',
'Steroid 1 course <b>เฉพาะคนที่ยังไม่เคยได้</b> · ไม่ให้ในเบาหวานก่อนตั้งครรภ์หรือ chorioamnionitis',
'<b>ไม่ให้</b> antibiotic ยืด latency, MgSO<sub>4</sub> และ tocolytic ที่ ≥ 34 สัปดาห์',
'GBS prophylaxis ตอนคลอดก่อน 37 สัปดาห์: <b>ampicillin 2 g IV แล้ว 1 g q 4 h</b> หรือ penicillin G',
'ประวัติต้องแยก 3 เรื่อง: <b>infection, labor, fetal compromise</b> และตรวจด้วย sterile speculum ไม่ PV'],
opinion='เห็นด้วยกับไฟล์เกือบทั้งหมด <b>ความมั่นใจปานกลางถึงสูง</b> · ที่ผิดคือ dexamethasone q 6 h ต้องเป็น <b>6 mg q 12 h × 4</b> · RTCOG 2567 และ ACOG PB 217 ให้เลือกได้ 2 ทาง จึงควรเขียนเป็น counselling ไม่ฟันธงทางเดียว · steroid ช่วงนี้งานวิจัยหลักใช้ betamethasone (ACOG CO 713) ส่วนไทยใช้ dexamethasone ได้ · อย่าลืมเขียนแผนผ่าคลอดเพราะ<b>ท่าก้น</b>',
mnemonic='<b>"34 ตัด 3"</b> — ครบ 34 สัปดาห์ตัด 3 อย่างทิ้ง: ยายืด latency · MgSO<sub>4</sub> · tocolytic (เหลือ steroid กับ GBS prophylaxis)',
variants=[
'PROM 35 สัปดาห์ ตรวจด้วย speculum เห็นสายสะดือในช่องคลอด → <b>ดันส่วนนำขึ้นและผ่าคลอดฉุกเฉิน</b>',
'PROM 38 สัปดาห์ ท่าหัว ปากมดลูกไม่พร้อม → <b>ชักนำคลอดทันทีหรือไม่เกิน 12 ชม.</b>',
'PROM 35 สัปดาห์ เป็น T1DM ยังไม่เคยได้ steroid → <b>ไม่ให้ late preterm steroid</b>',
'PROM 35 สัปดาห์ เลือกรอ วันที่ 2 ไข้ 38.5 °C น้ำคร่ำมีกลิ่น → <b>ให้ antibiotic รักษา IAI และให้คลอด</b>'])
S(k+'#1',exp='<ul><li><b>ซักไปทำไม:</b> คำตอบแยก 3 เรื่องที่เปลี่ยนการรักษา PROM ทันที คือ <b>infection</b> (ไข้ ปวดท้อง น้ำหรือตกขาวมีกลิ่น), <b>in labor</b> (ท้องแข็งถี่ มูกเลือด) และ <b>fetal compromise</b> (ลูกดิ้นน้อยลง)</li><li><b>ลักษณะน้ำบอกอะไร:</b> ใสไหลไม่หยุดและกลั้นไม่ได้ = เข้ากับน้ำคร่ำ · เขียว = ขี้เทา · มีกลิ่น = ติดเชื้อ · ปนเลือด = นึกถึงรกลอกหรือใกล้คลอด · <b>เวลาที่เริ่ม</b>ใช้นับ 18 ชม. สำหรับ GBS prophylaxis</li><li><b>ประวัติที่มักลืม:</b> เคยได้ steroid ในครรภ์นี้หรือยัง เคยเป็นเบาหวานไหม ผล GBS และการแพ้ penicillin เพราะใช้เลือกยาใน part ถัดไป</li><li>ไฟล์เขียนต่อถึง PE และ lab แม้ part นี้ถามแค่ประวัติ: V/S, Leopold, FHR, <b>sterile speculum exam ห้าม PV/PR</b>, pH, fern, Nile blue, cervical swab culture, CBC, UA, UC, GBS swab, TAS</li></ul>')
X(k,2,[
('<li>ACOG 2020: expectant ที่ 34–36<sup>+6</sup> wk ไม่เพิ่มการติดเชื้อมากนัก แต่ถ้ามีไข้ ติดเชื้อ เจ็บครรภ์ หรือ status แม่/ลูกไม่ดีให้ terminate</li>','<li><b>ข้อมูลที่ใช้ counselling</b> (ACOG PB 217 ปี 2020 อ้าง PPROMT trial): การรอ<b>ไม่ได้เพิ่ม neonatal sepsis</b> ชัดเจน แต่แม่มีไข้และเลือดออกก่อนคลอดมากกว่า · ส่วนการให้คลอดทันทีทำให้ทารกหายใจลำบากและผ่าคลอดมากขึ้น · ถ้ามีไข้ ติดเชื้อ เจ็บครรภ์ หรือแม่ลูกไม่ดีให้ terminate</li>'),
('(ให้เฉพาะคลอด 24–32 wk)','(ให้เฉพาะเมื่อจะคลอดก่อน 32 wk)')])

# ---------- Ruptured ectopic
k='ไฟล์ดำ||ข้อ 3'
Q(k,
trap='คะแนนหายเมื่อ<b>รอ TVS หรือผล β-hCG จนผ่าตัดช้า</b> ทั้งที่ shock และท้องแข็งเกร็งแล้ว ให้ทำ UPT ข้างเตียงระหว่าง resuscitate · <b>ห้าม methotrexate และ expectant</b> เมื่อแตกหรือ unstable · เขียน Dx ต้องมีคำว่า ruptured และ hypovolemic shock · “PR 18/min” ในโจทย์คือ RR ที่พิมพ์ผิด',
summary=[
'แกนของเคส: <b>ขาดประจำเดือน + เลือดออก + ปวดท้อง + shock = ruptured ectopic</b> จนกว่าจะพิสูจน์ได้ว่าไม่ใช่',
'หลักฐานว่าแตก: <b>BP 80/50, PR 110, ซีด, guarding, cul-de-sac โป่ง</b> จากเลือดในช่องท้อง',
'DDx: abortion, <b>ruptured corpus luteum cyst</b>, adnexal torsion, appendicitis, PID/TOA',
'<b>Resuscitate พร้อมเตรียมห้องผ่าตัด</b>: IV เส้นใหญ่ 2 เส้น, RLS 1,000 mL, จองเลือด, UPT, CBC, blood group และ Rh',
'Unstable → <b>emergency laparotomy ร่วมกับ salpingectomy</b> · ถ้า stable และทีมพร้อมใช้ laparoscopy',
'<b>Cefazolin 2 g IV</b> ภายใน 60 นาทีก่อนลงมีด · Rh negative พิจารณา anti-D',
'หลังผ่าตัดบอกว่า<b>เสี่ยงเป็นซ้ำราว 10%</b> ครรภ์หน้าให้มาทำ TVS เร็ว และคุยเรื่องคุมกำเนิดก่อนกลับบ้าน'],
opinion='เห็นด้วยกับไฟล์ทั้ง Dx, DDx และการรักษา <b>ความมั่นใจสูง</b> · โรคที่เหมือนที่สุดคือ ruptured corpus luteum cyst แต่ไม่เปลี่ยนแผนเพราะยังต้องผ่าตัด · เรื่อง <b>anti-D</b> ยังไม่ชัด: RTCOG 2566 และ ACOG 2024 ให้งดได้เมื่อแท้งก่อน 12 สัปดาห์ แต่ไม่ได้ระบุถึง ectopic จึงเขียนว่า “พิจารณาให้ถ้า Rh negative” ปลอดภัยกว่า',
mnemonic='<b>"แตก = ตัด"</b> — ectopic ที่แตกหรือ shock ไปตัดท่อนำไข่เลย ไม่ใช่ MTX ไม่ใช่รอดู',
variants=[
'Ectopic 3 cm ไม่มี FHR β-hCG 2,000 V/S ปกติ มาติดตามได้ → <b>methotrexate 50 mg/m² IM</b>',
'UPT บวก TVS ไม่เห็นถุงครรภ์ β-hCG 900 ไม่ปวดท้อง → <b>PUL ตรวจ β-hCG ซ้ำที่ 48 ชม.</b>',
'เคยตัดท่อนำไข่ขวาแล้ว ectopic ข้างซ้าย stable อยากมีบุตร → <b>พิจารณา salpingostomy แล้วตาม β-hCG</b>',
'Shock ปวดท้อง UPT ลบ วันที่ 24 ของรอบเดือน → <b>ruptured corpus luteum cyst</b>'])
S(k+'#1',exp='<ul><li><b>ทำไมเป็น ectopic:</b> ขาดประจำเดือน 6 สัปดาห์ในคนไม่คุมกำเนิด + เลือดออกกะปริบกะปรอย + ปวดท้อง = <b>triad ของ ectopic pregnancy</b></li><li><b>ทำไมบอกว่าแตกแล้ว:</b> shock (BP 80/50, PR 110) และซีดมาก<b>ไม่สมกับเลือดที่ออกทางช่องคลอด</b> แปลว่าเสียเลือดในช่องท้อง · guarding, rebound และ cervical motion tenderness จากเลือดระคาย peritoneum · <b>cul-de-sac โป่งตึง</b>จากเลือดขังใน pouch of Douglas</li><li><b>เขียนตาม format ไฟล์ดำ:</b> G_P_ GA __ wk with … ใส่ภาวะแทรกซ้อนให้ครบ คือ shock, anemia, peritonitis · โจทย์ไม่ได้บอก parity ตรง ๆ ไฟล์ใช้ G1P0 เพราะเพิ่งแต่งงาน 5 เดือนและไม่มีประวัติครรภ์ก่อน</li></ul>')

# ---------- AUB → hyperplasia without atypia
k='ไฟล์ดำ||ข้อ 4@p7'
Q(k,
trap='อายุ 43 ปียังไม่ถึง 45 แต่<b>อ้วนและเลือดออกผิดปกติ จึงเข้าเกณฑ์เก็บชิ้นเนื้อ</b> คนมักตอบแค่ TVS · LMP 6 สัปดาห์ต้องทำ <b>UPT ก่อน</b>แม้ทำหมันแล้ว · ผล <b>without atypia</b> จึงไม่ตัดมดลูกเป็นทางแรก · โจทย์สั่งให้บอก dose และ route เขียนแค่ “ให้ progestin” ได้ไม่เต็ม',
summary=[
'แกนของเคส: <b>AUB ในหญิงอ้วนวัย 40+ → เก็บชิ้นเนื้อ → hyperplasia without atypia → progestin</b>',
'RTCOG GY 65-025 (2565): เก็บชิ้นเนื้อเมื่อ <b>อายุ &gt; 45 หรืออายุน้อยกว่าที่มีความเสี่ยง</b> เช่น อ้วน PCOS หรือยาไม่ได้ผล · UPT ก่อนเสมอ',
'คิดสาเหตุตาม <b>PALM-COEIN</b> โดยต้องมี hyperplasia/malignancy อยู่ใน DDx',
'ทางแรกคือ <b>LNG-IUS 52 mg ใส่ในโพรงมดลูก</b> · ไม่ใส่ห่วงใช้ MPA 10–20 mg PO ต่อเนื่องทุกวัน',
'รักษา <b>อย่างน้อย 6 เดือน ตรวจชิ้นเนื้อทุก 6 เดือนจนปกติ 2 ครั้งติด</b> (RCOG GTG 67)',
'ตัดมดลูกเมื่อ<b>กลายเป็น atypia, ไม่หายใน 12 เดือน, เป็นซ้ำ หรือเลือดออกไม่หยุด</b>',
'แก้ที่เหตุ: <b>unopposed estrogen</b> จึงต้องลดน้ำหนัก และให้ ferrous sulfate แก้ซีด'],
opinion='เห็นด้วยกับไฟล์เรื่อง Dx และ LNG-IUS <b>ความมั่นใจปานกลางถึงสูง</b> · จุดขัดกัน: ไฟล์ให้ MPA แบบ cyclic 14 วัน แต่ RCOG GTG 67 (2016) <b>ไม่ให้ใช้ cyclic</b> ส่วนการตรวจซ้ำ 3–6 เดือนมาจาก ACOG 2023 ซึ่งเขียนสำหรับ <b>EIN ที่มี atypia</b> ไม่ใช่กลุ่มนี้ · ยังไม่พบ RTCOG ที่ตรงเรื่อง ตอนสอบเขียน continuous และนัดชิ้นเนื้อที่ 6 เดือน',
mnemonic='<b>GOMTONI</b> (ความเสี่ยงของ hyperplasia/มะเร็งเยื่อบุ) — Genetic · Obesity · Menarche เร็ว/Menopause ช้า · Tamoxifen · Ovary (granulosa cell tumor, PCOS) · Nulliparous · Idiopathic',
variants=[
'ผลชิ้นเนื้อเป็น atypical hyperplasia อายุ 48 มีบุตรพอ → <b>total hysterectomy ห้ามเหลือปากมดลูก</b>',
'อายุ 30 PCOS เป็น atypical hyperplasia อยากมีบุตร → <b>progestin แล้วตรวจชิ้นเนื้อทุก 3–6 เดือน</b>',
'ชิ้นเนื้อปกติแต่ยังเลือดออก TVS เห็นก้อนในโพรงมดลูก → <b>hysteroscopy ร่วมกับตัดชิ้นเนื้อ</b>',
'ใส่ LNG-IUS ครบ 12 เดือน ชิ้นเนื้อยังเป็น hyperplasia → <b>แนะนำตัดมดลูก</b>'])
S(k+'#2',exp='<ul><li><b>กรอบคิด PALM-COEIN:</b> <b>P</b>olyp · <b>A</b>denomyosis · <b>L</b>eiomyoma · <b>M</b>alignancy &amp; hyperplasia · <b>C</b>oagulopathy · <b>O</b>vulatory dysfunction · <b>E</b>ndometrial · <b>I</b>atrogenic · <b>N</b>ot yet classified</li><li><b>เรียงตามน้ำหนักในเคสนี้:</b> อ้วนมากและใกล้หมดประจำเดือน → ไม่ตกไข่ → <b>unopposed estrogen → hyperplasia/มะเร็งเยื่อบุ</b>เด่นที่สุด รองลงมาคือ polyp และ ovulatory dysfunction</li><li><b>ที่น้ำหนักน้อยลง:</b> มดลูกขนาดปกติและไม่ปวดประจำเดือน ทำให้ adenomyosis และ myoma ก้อนใหญ่เป็นไปได้น้อย แต่ submucous myoma ยังซ่อนได้</li><li>Pregnancy ตัดได้ค่อนข้างมากเพราะทำหมันแล้ว แต่ต้อง<b>ยืนยันด้วย UPT</b></li></ul>')
S(k+'#4',exp='<ul><li><b>อ่านผลชิ้นเนื้อ:</b> ต่อมเยื่อบุเพิ่มจำนวนมากกว่า stroma แต่<b>เซลล์ไม่มี nuclear atypia</b> และผล ECC ปกติ จึงเป็น endometrial hyperplasia without atypia ไม่ใช่มะเร็งและไม่ลามจากปากมดลูก</li><li><b>WHO ปัจจุบันมี 2 กลุ่ม:</b> <b>without atypia</b> เสี่ยงเป็นมะเร็งต่ำ (RCOG GTG 67: &lt; 5% ใน 20 ปี และส่วนใหญ่ยุบเองได้) กับ <b>atypical hyperplasia/EIN</b> ที่เสี่ยงสูงและพบมะเร็งซ่อนร่วมได้บ่อย</li><li>คำว่า <b>simple/complex</b> เป็นระบบเก่า ยังเห็นในข้อสอบ แต่สิ่งที่เปลี่ยนการรักษาคือ<b>มี atypia หรือไม่</b> ต้องเขียนคำว่า “without atypia” ให้ครบ</li><li>ลงใน PALM-COEIN เป็น <b>AUB-M</b> และเขียนโรคร่วมต่อท้าย คือ anemia และ obesity</li></ul>')
X(k,6,[],'<li><b>จุดที่แหล่งขัดกับไฟล์:</b> RCOG GTG 67 (2016) ซึ่งเขียนตรงกลุ่ม without atypia ระบุว่า<b>ไม่ควรใช้ progestogen แบบ cyclic</b> ให้ MPA 10–20 mg/วัน หรือ norethisterone 10–15 mg/วัน แบบต่อเนื่อง ≥ 6 เดือน · ตรวจชิ้นเนื้ออย่างน้อยทุก 6 เดือน ปกติ 2 ครั้งติดจึงหยุดติดตามได้ · BMI ≥ 35 หรือใช้ยากิน เมื่อปกติ 2 ครั้งแล้วพิจารณาตรวจต่อปีละครั้ง</li>')

# ---------- Adenomyosis
k='ไฟล์ดำ||ข้อ 4@p9'
Q(k,
trap='มดลูก<b>โตสมมาตรแบบ globular ร่วมกับปวดประจำเดือน = adenomyosis</b> ถ้าโตขรุขระเป็นก้อนให้คิด myoma · หน้ามืดเป็นลมต้องดูว่า<b>ซีดจนต้องให้เลือดไหม</b>ก่อนเลือกยา · อย่าเขียนเก็บชิ้นเนื้อเพราะ “เกิน 40” อย่างเดียว เกณฑ์คืออายุ 45 หรืออายุน้อยกว่าที่มีความเสี่ยงหรือยาไม่ได้ผล · ทำหมันแล้วก็ใช้ LNG-IUS ได้ เพราะใช้เพื่อรักษา',
summary=[
'แกนของเคส: <b>ประจำเดือนมาก + ปวดประจำเดือนที่เพิ่งเป็น + มดลูก globular = adenomyosis</b>',
'มดลูกโต<b>นุ่ม สมมาตร มักไม่เกิน 12–14 สัปดาห์</b> พบบ่อยในหญิงเคยมีบุตรวัย 40+',
'ยืนยันด้วย <b>TVS ก่อน</b> · MRI เมื่อแยกกับ myoma ไม่ได้ · ผลแน่ชัดได้จากชิ้นเนื้อมดลูก',
'ประเมินซีดก่อน: <b>CBC, ferritin</b> ให้เหล็กกิน และให้เลือดเมื่อซีดมากหรืออาการไม่คงที่',
'ยาทางแรก <b>LNG-IUS 52 mg</b> ลดได้ทั้งเลือดและปวด แต่หลุดง่ายขึ้นถ้ามดลูกโตเกิน 12 สัปดาห์ · ทางเลือก dienogest 2 mg/วัน, COC ต่อเนื่อง หรือ GnRH agonist ระยะสั้น',
'ลดปวดและเลือดช่วงมีประจำเดือน: <b>mefenamic acid 500 mg tid</b> และ tranexamic acid 1 g tid ไม่เกิน 5 วัน',
'มีบุตรพอและยาไม่ได้ผล → <b>hysterectomy เป็นวิธีเดียวที่หายขาด</b>'],
opinion='เห็นด้วยกับไฟล์เรื่อง Dx, LNG-IUS และ hysterectomy <b>ความมั่นใจสูง</b> แม้ไม่มีผล U/S ยืนยัน · ไฟล์ไม่ได้เขียน <b>TVS</b> ควรเติม · คำตอบเว็บแนะนำเก็บชิ้นเนื้อเพราะอายุ &gt; 40 แต่ RTCOG 2565 ใช้ &gt; 45 และ ACOG ใช้ ≥ 45 จึงเป็น<b>ทางเลือกเมื่อมีความเสี่ยงหรือรักษาไม่ได้ผล</b> ไม่ใช่ข้อบังคับในวัย 42',
mnemonic='<b>"Adeno = กลม นุ่ม ปวด · Myoma = ก้อน แข็ง ขรุขระ"</b>',
variants=[
'อายุ 38 มดลูกโต 14 สัปดาห์ ผิวขรุขระ แข็ง เลือดออกมาก ไม่ปวดประจำเดือน → <b>leiomyoma ยืนยันด้วย TVS</b>',
'Adenomyosis อายุ 33 อยากมีบุตร ปวดมาก → <b>เลี่ยงตัดมดลูก ใช้ยาคุมอาการแล้ววางแผนตั้งครรภ์</b>',
'ใส่ LNG-IUS แล้วหลุด 2 ครั้ง มดลูก 14 สัปดาห์ มีบุตรพอ → <b>hysterectomy</b>',
'Hb 6 หน้ามืด เลือดยังออกมาก → <b>รับไว้ใน รพ. ให้เลือด และหยุดเลือดด้วยยาก่อน</b>'])
S(k+'#1',exp='<ul><li><b>Adenomyosis:</b> ต่อมและ stroma ของ endometrium แทรกใน myometrium ทำให้กล้ามเนื้อรอบ ๆ หนาตัว มดลูกจึงโต <b>globular นุ่ม สมมาตร</b> มักไม่เกิน 12–14 สัปดาห์ · เลือดออกในเนื้อมดลูกทุกรอบทำให้<b>ประจำเดือนมากและปวดแบบ secondary dysmenorrhea</b> · พบบ่อยในหญิงเคยมีบุตรวัย 40+</li><li><b>แยกจาก leiomyoma:</b> โตไม่สมมาตร ผิวขรุขระ แข็ง และมักไม่ปวดประจำเดือนเด่น · <b>แยกจาก endometriosis:</b> มดลูกไม่โต มักมี adnexal mass หรือก้อนกดเจ็บหลังมดลูก</li><li><b>หน้ามืดเป็นลม</b> บ่งว่าอาจซีดจากเสียเลือด จึงใส่ symptomatic anemia ต่อท้าย และยืนยันด้วย CBC</li><li>ไฟล์เขียนแค่ suspected adenomyosis ถือว่าถูก เพราะยังไม่มีภาพถ่ายหรือชิ้นเนื้อยืนยัน</li></ul>')
S(k+'#2',exp='<ul><li><b>แนวของไฟล์:</b> CBC และให้เหล็ก → LNG-IUS หรือ continuous COC → NSAID → hysterectomy เป็นทางเลือก โดยใช้ GnRH agonist ลดขนาดมดลูกก่อนผ่าตัด → นัด 6 เดือน พร้อม Pap/HPV ถ้าไม่ได้ตรวจมานาน</li><li><b>LNG-IUS</b> ลดทั้งเลือดและอาการปวดได้ดี และใช้ได้แม้ทำหมันแล้วเพราะเป้าหมายคือรักษา · มดลูกโตเกิน 12 สัปดาห์ห่วงหลุดง่ายขึ้น จึงต้องบอกล่วงหน้า</li><li><b>TVS</b> ช่วยยืนยัน: ผนังมดลูกหนาไม่เท่ากัน, myometrial cyst, junctional zone ไม่ชัด · MRI ใช้เมื่อยังแยกกับ myoma ไม่ได้</li><li><b>เก็บชิ้นเนื้อเยื่อบุเมื่อไร:</b> RTCOG GY 65-025 (2565) ใช้อายุ &gt; 45 ปี หรืออายุน้อยกว่านั้นที่มีความเสี่ยง (อ้วน, PCOS, unopposed estrogen) หรือยาไม่ได้ผล · ACOG ใช้ ≥ 45 ปี · อายุ 42 จึง<b>ไม่บังคับ</b>ถ้าไม่มีความเสี่ยง แต่ทำได้ก่อนเริ่มฮอร์โมนหรือก่อนตัดมดลูก</li><li><b>Hysterectomy</b> เป็นการรักษาหายขาดวิธีเดียว เหมาะเมื่อมีบุตรครบแล้วและยาไม่ได้ผลหรือไม่ต้องการใช้ยา</li></ul>')

# ---------- Severe PE + abruption
k='ไฟล์ดำ||ข้อ 5'
Q(k,
trap='<b>DBP 110 = severe range</b> แม้ SBP 150 และไม่มีอาการ ต้องวัดซ้ำในไม่กี่นาทีแล้วให้ยาลดความดัน · urine protein 1+ <b>ยังไม่ถึงเกณฑ์ proteinuria</b> ต้องส่ง UPCR · มดลูกหดถี่จากรกลอกอยู่แล้ว <b>ไม่เร่ง oxytocin</b> · ลืมเจาะ fibrinogen เท่ากับพลาด DIC · หลังคลอดห้าม ergot',
summary=[
'แกนของเคส: <b>severe preeclampsia ที่ทำให้รกลอก ใน active labor 37 สัปดาห์ → stabilize แล้วให้คลอด</b>',
'รกลอก: <b>เลือดออก + ปวด + หดรัดตัวถี่ + ถุงน้ำตึง</b> · previa ไม่ปวด · มดลูกแตกมี peritoneal sign',
'<b>MgSO<sub>4</sub></b> 4–6 g IV แล้ว 1–2 g/ชม. ถึง 24 ชม. หลังคลอด · แก้พิษด้วย 10% calcium gluconate 10 mL IV ช้า ๆ',
'BP ≥ 160/110 ให้ยาภายใน <b>30–60 นาที</b>: labetalol 20 mg IV, hydralazine 5 mg IV หรือ nifedipine 10 mg PO',
'เตรียมเลือดและตรวจ <b>platelet, PT/aPTT, fibrinogen</b> · &lt; 200 mg/dL เสี่ยงตกเลือดรุนแรง',
'<b>เจาะถุงน้ำแล้วคลอดทางช่องคลอด</b> ถ้าแม่ stable และ FHR ปกติ · ผ่าคลอดเมื่อทารกแย่หรือแม่ไม่คงที่',
'หลังคลอด: <b>oxytocin ห้าม methylergometrine</b> และวัด BP ซ้ำภายใน 72 ชม. กับ 7–10 วัน'],
opinion='เห็นด้วยกับไฟล์เรื่อง Dx และแผนคลอด <b>ความมั่นใจปานกลางถึงสูง</b> · MgSO<sub>4</sub> 5 g ใน 15 นาทีของไฟล์ <b>เข้าเกณฑ์ RTCOG OB 63-021</b> (≤ 1 g/นาที) แต่ ACOG PB 222 ใช้ 20–30 นาที · นัด 2 สัปดาห์ช้าไปตาม ACOG CO 736 · protein 1+ ไม่ถึงเกณฑ์ แต่ BP ระดับนี้<b>รักษาแบบ severe เหมือนกัน</b> · RTCOG มีฉบับใหม่ OB 69-046 (2569) ควรเช็กซ้ำ',
mnemonic='<b>"MAD-ABC"</b> — MgSO<sub>4</sub> · Antihypertensive · Deliver | ARM · Blood พร้อม · Coag/fibrinogen',
variants=[
'รกลอก 37 สัปดาห์ เปิด 5 cm FHR 70/นาทีไม่ฟื้น → <b>ผ่าคลอดฉุกเฉิน</b>',
'รกลอก ทารกเสียชีวิตแล้ว แม่ stable fibrinogen 120 → <b>แก้ coagulopathy แล้วคลอดทางช่องคลอด</b>',
'ได้ MgSO<sub>4</sub> อยู่ reflex หาย RR 8 → <b>หยุดยา ให้ calcium gluconate และช่วยหายใจ</b>',
'หลังคลอดมดลูกไม่หดรัดตัว BP 160/100 เป็นหอบหืด → <b>ใช้ oxytocin/misoprostol เลี่ยง ergot และ carboprost</b>'])
S(k+'#1',exp='<ul><li><b>ความรุนแรง:</b> SBP ≥ 160 หรือ <b>DBP ≥ 110</b> คือ severe range (ยืนยันซ้ำห่าง 4 ชม. หรือภายในไม่กี่นาทีถ้าจะให้ยา) เคสนี้ DBP 110 จึง severe แม้ไม่มีอาการ · เกณฑ์อื่น: platelet &lt; 100,000, LFT สูง 2 เท่าหรือปวด RUQ, Cr &gt; 1.1, pulmonary edema, ปวดศีรษะไม่ตอบสนองยา, ตามัว</li><li><b>จุดที่ต้องระวังเรื่อง proteinuria:</b> RTCOG OB 63-021 (2563) และ ACOG PB 222 ใช้ dipstick <b>≥ 2+</b>, UPCR ≥ 0.3 หรือ ≥ 300 mg/24 ชม. ดังนั้น <b>1+ ต้องส่ง UPCR ยืนยัน</b> · ถ้าไม่มี proteinuria จริง ACOG เรียก gestational hypertension with severe-range BP แต่<b>รักษาแบบเดียวกับ preeclampsia with severe features</b></li><li><b>ภาวะร่วม abruptio placentae:</b> เลือดออกครึ่งหลัง + ปวดท้อง + หดรัดตัวถี่แรง + <b>ถุงน้ำตึง</b>หรือมดลูกแข็ง โดยความดันสูงเป็นปัจจัยเสี่ยงสำคัญ</li><li><b>DDx เลือดออกครึ่งหลัง:</b> placenta previa = ไม่ปวด · abruptio = ปวด · uterine rupture = ปวดท้องและมี peritoneal irritation</li></ul>')
X(k,2,[('RR &lt; 12 → cardiac arrest','กดการหายใจ → cardiac arrest')],'<li><b>เทียบ RTCOG OB 63-021 (2563):</b> loading 4–6 g IV ช้า <b>ไม่เกิน 1 g/นาที</b> สูตร 5 g ใน 15 นาทีของไฟล์จึงใช้ได้ · หยุดยาเมื่อ reflex หาย, ปัสสาวะ ≤ 25 mL/ชม. หรือ <b>RR ≤ 14</b> ส่วนแหล่งอเมริกามักใช้ RR &lt; 12 · รักษา BP ≥ 160/110 ภายใน 1 ชม. · มีฉบับใหม่ OB 69-046 (2569) ให้เช็กตัวเลขซ้ำ</li><li><b>ติดตามหลังคลอด:</b> ACOG CO 736 ให้วัด BP ภายใน 72 ชม. ถ้าเคย severe และภายใน 7–10 วันในรายอื่น เพราะ eclampsia หลังคลอดมักเกิดช่วงแรก</li>')
save('patch_sa_c1a')
