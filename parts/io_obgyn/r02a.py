from r02c import *
P=[]
P.append(page("R02-1","PPROM 32 และ 34 สัปดาห์ · สายสะดือย้อย (เคส 1, 2, 27)",["Preterm labor & PROM","Fetal surveillance & FGR"],
intro('น้ำเดินก่อนกำหนดตัดสินใจด้วย 2 คำถาม: <b>อายุครรภ์เท่าไร</b> และ <b>มีข้อบ่งชี้ต้องคลอดทันทีหรือไม่</b> (ติดเชื้อ ทารกไม่ดี รกลอกตัว สายสะดือย้อย) เคส 27 คือภาวะแทรกซ้อนที่ต้องลงมือภายในนาทีแรก {{R:1}}')
+cs(1,'PPROM 32 สัปดาห์','A p1 · B p1–4',
q('วินิจฉัยอย่างไร และส่งตรวจอะไร',ul('<b>ซัก</b>: สี กลิ่น ปริมาณ นานเท่าไร มีเลือดปน <b>กลั้นได้ไหม</b> (แยกปัสสาวะ) ไข้ เจ็บมดลูก','<b>Sterile speculum</b>: pooling ที่ posterior fornix ให้ไอหรือเบ่งดูน้ำไหลจาก os · ดู dilatation, effacement · <b>มีสายสะดือย้อยไหม</b>','<b>ยืนยัน</b>: pH (เป็นด่าง) · <b>Fern test</b> · Nile blue (เซลล์ไขมันทารกติดสีส้ม)','ผลลบแต่ยังสงสัย: ultrasound ดูปริมาณน้ำคร่ำ','หาการติดเชื้อ: CBC, UA, UC, rectovaginal swab หา GBS, cervical swab')),
pt(1,2),q('วินิจฉัย','<p>G1P0 GA 32 weeks with <b>preterm premature rupture of membranes (PPROM)</b></p>'),
q('รักษาอย่างไร',ul('รับไว้ พัก <b>ห้าม PV/PR</b>','<b>Expectant</b>: เฝ้าไข้ ชีพจร มดลูกกดเจ็บ น้ำมีกลิ่น · NST ทุกวัน ดูการหดรัดตัว','<b>Steroid</b>: dexamethasone 6 mg IM q12h × 4','<b>ATB ยืด latency</b>: ampicillin 2 g IV q6h 48 ชม. → amoxicillin 250 mg q8h 5 วัน <b>ร่วมกับ</b> erythromycin 250 mg q6h 7 วัน (ไฟล์ B ใช้ azithromycin)','เข้าสู่การคลอด: ให้ GBS prophylaxis','<b>คลอดทันทีเมื่อ</b> ติดเชื้อในโพรงมดลูก ทารกไม่ดี รกลอก หรือเข้า active labor','<b>Chorioamnionitis</b>: ampicillin 2 g q6h + gentamicin 240 mg/วัน ± metronidazole แล้วให้คลอด ไม่ให้ tocolytic')),
df('ไฟล์ A เขียน amoxicillin/erythromycin <b>250 g</b> ที่ถูกคือ <b>mg</b> · ไฟล์ A ให้กลับบ้านได้ถ้าน้ำหยุดไหล แต่แนวทางปัจจุบัน<b>ดูแลในโรงพยาบาล</b>เพราะติดเชื้อและสายสะดือย้อยเกิดได้เร็ว'),
gl('RTCOG OB 67-035 (2567)','<p>&lt; 34 สัปดาห์ expectant + ampicillin/erythromycin 48 ชม. แล้วกินต่อครบ 7 วัน <b>ห้าม co-amoxiclav</b> · 34–36<sup>+6</sup> ให้คลอดหรือรอได้ไม่เกิน 37 · MgSO₄ ปกป้องสมองเมื่อจะคลอด <b>&lt; 32 สัปดาห์</b> {{R:2}}</p>'))
+cs(2,'PROM 34 สัปดาห์ ท่าก้น','A p2 · B p5',
q('ซักประวัติเพิ่ม',ul('น้ำ: สี กลิ่น ปริมาณ เลือดปน กลั้นได้ไหม ทำอะไรอยู่ มีการกระแทกไหม','เจ็บครรภ์ ลูกดิ้น ไข้ ตกขาว','STI บุหรี่ เหล้า ยา ปัญหาระหว่างฝากครรภ์ ผล lab เดิม')),
q('ตรวจร่างกายอะไร เพื่ออะไร',tb(['ตรวจ','เพื่อ'],['Vital signs','ติดเชื้อ ช็อก preeclampsia'],['ท้อง: fundal height, Leopold, กดเจ็บ','ท่าทารก ขนาด การติดเชื้อ'],['FHR','สุขภาพทารก'],['<b>Sterile speculum</b>','pooling, pH/fern/Nile blue, swab, ปากมดลูก, สายสะดือย้อย'],['เลี่ยง PV','ลด chorioamnionitis'])),
pt(2,2),
q('รักษาอย่างไร',ul('รับไว้ คุยข้อดีข้อเสียของ<b>คลอดเลย</b>กับ<b>รอ</b> ปรึกษากุมารแพทย์ · NST ทุกวัน เฝ้าการติดเชื้อ','Steroid 1 คอร์ส<b>ถ้ายังไม่เคยได้</b>','<b>ไม่ต้องยับยั้งการคลอด</b>เพราะ ≥ 34 สัปดาห์ · ไม่ต้องให้ MgSO₄ และไม่ต้องให้ ATB ยืด latency','เจ็บครรภ์: GBS prophylaxis ampicillin 2 g IV แล้ว 1 g q4h','คลอดเมื่อครบ steroid หรือรอไม่เกิน 37 สัปดาห์ · ท่าก้นพิจารณาผ่าคลอด')),
df('ไฟล์ B เขียน dexamethasone <b>q6h</b> ที่ถูกคือ <b>6 mg q12h × 4</b> · ไฟล์ A ให้ ATB ยืด latency ที่ 34 สัปดาห์ แต่ประโยชน์ชัดเฉพาะ <b>&lt; 34 สัปดาห์</b>'))
+cs(27,'สายสะดือย้อย','A p30 · B p33',
q('รักษาอย่างไร',ol('<b>เรียกคนช่วย</b> แจ้งห้องผ่าตัด วิสัญญี กุมารแพทย์ · NPO NSS 1,000 mL จองเลือด','<b>ใช้นิ้วดันส่วนนำขึ้นและค้างมือไว้</b>จนทารกคลอด','จัดท่า <b>Trendelenburg หรือ knee–chest</b> หนุนก้นสูง','<b>เติมกระเพาะปัสสาวะ</b> NSS 500–750 mL ทาง Foley เบอร์ 16 แล้ว clamp','<b>หยุด oxytocin</b> · ให้ O₂','<b>เลี่ยงจับสายสะดือ</b> เพราะทำให้เส้นเลือดหดตัว · ติดตาม FHR','<b>ผ่าคลอดฉุกเฉิน</b>')),
ex('ปล่อยน้ำในกระเพาะปัสสาวะก่อนลงมีด · ปากมดลูกเปิดหมดและส่วนนำต่ำพอจึงช่วยคลอดทางช่องคลอดได้ถ้าเร็วกว่า · อาจให้ <b>terbutaline 0.25 mg SC</b> ลดการบีบตัวระหว่างรอ'))
+fin(['GA &lt; 34 = รอ + steroid + ATB · 34–36<sup>+6</sup> = คลอดหรือรอไม่เกิน 37 · ≥ 37 = คลอด','ติดเชื้อ = คลอดทุก GA','ตรวจด้วย speculum เท่านั้น จนกว่าจะเจ็บครรภ์จริง','dexamethasone <b>6 mg q12h × 4</b>','สายสะดือย้อย: ดันส่วนนำ → ก้นสูง → เติมกระเพาะปัสสาวะ → C/S'],'PROM 3 ตรวจ: <b>Pool–pH–Fern</b> · Prolapse: <b>Push–Position–Pee(bladder)–Prep OR</b>'),[F,G['pt']]))
P.append(page("R02-2","Preeclampsia with severe features (เคส 5, 8, 12 ตอนท้าย)",["Hypertensive disorders in pregnancy","Multifetal gestation & amniotic fluid"],
intro('สามเคสนี้ใช้คำตอบชุดเดียวกัน: <b>กันชัก · ลดความดัน · ประเมินแม่และลูก · ให้คลอด</b> แล้วเฝ้าต่อหลังคลอดอย่างน้อย 24–72 ชม. สิ่งที่เปลี่ยนคือโรคร่วม: รกลอกตัว วัยรุ่นฝากครรภ์ช้า และครรภ์แฝดท่าก้นน้ำเดิน {{R:1}}')
+box('แม่แบบคำตอบที่ใช้ได้ทุกเคส','A p6–10, 15–16 · B p9–13, 18–19',tb(['หัวข้อ','เขียนอะไร'],
['รับไว้','ห้องคลอดหรือ ICU · NPO · foley บันทึก I/O · เฝ้าปวดหัว ตามัว จุกลิ้นปี่'],
['Lab','CBC, platelet, UA, <b>UPCR</b>, BUN, Cr, uric acid, AST/ALT, LDH, coagulogram, จองเลือด'],
['ทารก','continuous EFM, ultrasound'],
['<b>MgSO₄</b>','load <b>5 g IV ช้า ๆ ไม่เกิน 1 g/นาที</b> → <b>2 g/ชม.</b> (ไตไม่ดีลดเหลือ 1 g/ชม.) ให้ต่อ<b>ระหว่างผ่าตัดและถึง 24 ชม. หลังคลอด</b>'],
['เฝ้าพิษ','<b>DTR ยังมี · RR ≥ 12–14 · ปัสสาวะ ≥ 30 mL/ชม.</b>'],
['ยาแก้','<b>10% calcium gluconate 10 mL IV</b> ช้า ๆ'],
['ลดความดัน','เมื่อ <b>≥ 160 หรือ ≥ 110</b> เป้า 130–150/80–100 · <b>hydralazine 5–10 mg IV</b> ซ้ำ 20–30 นาที หรือ <b>labetalol 20 mg IV</b> หรือ <b>nifedipine 10 mg กิน</b>'],
['สารน้ำ','จำกัด เสี่ยง <b>pulmonary edema</b>'],
['คลอด','epidural ถ้าไม่มีข้อห้าม · ลดระยะเบ่งด้วย forceps/vacuum · C/S ตามข้อบ่งชี้ทางสูติ'],
['หลังคลอด','oxytocin drip <b>ห้าม methylergonovine</b> · วัด BP ต่อ <b>72 ชม.</b> และนัด 7–10 วัน'])
+df('ไฟล์ A เขียน antidote เป็น 10% CaCl หรือ 5% calcium gluconate ที่ใช้มาตรฐานคือ <b>10% calcium gluconate 10 mL</b>')
+gl('RTCOG OB 63-021 (2563)','<p>severe: BP ≥ 160/110 · platelet &lt; 100,000 · LFT &gt; 2 เท่าหรือปวดชายโครงขวา · Cr &gt; 1.1 · pulmonary edema · ปวดหัวไม่ตอบสนองยา · ตามัว · วัด ≥ 160/110 ซ้ำในไม่กี่นาทีและ<b>รักษาภายใน 1 ชม.</b> · คลอด: ไม่ severe ≥ 37 · <b>severe ≥ 34 หลัง stabilize</b> · หยุด MgSO₄ เมื่อ reflex หาย RR ≤ 14 หรือปัสสาวะ ≤ 25 mL/ชม. {{R:2}}</p>'))
+cs(5,'Severe PE + สงสัยรกลอกตัว 37 สัปดาห์','A p6–7 · B p9–10',
q('วินิจฉัยและภาวะร่วม','<p>G2P1 GA 37 wk, advanced maternal age, <b>preeclampsia with severe features + possible abruptio placentae</b></p>'+ul('ภาวะแทรกซ้อน: <b>ช็อก · consumptive coagulopathy (DIC) · ไตวายเฉียบพลัน · Couvelaire uterus</b>')),
ex('จับรกลอกจาก 3 อย่าง: เลือดออก + <b>หดถี่กว่า 2 นาทีและแรง (tachysystole)</b> + ถุงน้ำตึง · DBP ≥ 110 ค่าเดียวเข้าเกณฑ์ severe แม้ SBP 150 (วัดซ้ำยืนยัน)'),
q('Management ถึงหลังคลอด','<p>ใช้แม่แบบข้างบน แล้วเพิ่ม</p>'+ul('<b>เจาะถุงน้ำ (amniotomy)</b> ดูว่ามีเลือดปนไหม เร่งการคลอดและลดแรงดัน','<b>ไม่ให้ oxytocin เร่ง</b>เพราะหดถี่อยู่แล้ว','ตรวจ PT, aPTT, <b>fibrinogen</b> เตรียม LPRC 2–4 unit','เลือดออกคุมไม่ได้หลังคลอด: ตัดมดลูก','แจ้งกุมารแพทย์')))
+cs(8,'วัยรุ่นไม่ได้ฝากครรภ์ → severe PE ครบกำหนด','A p9–10 · B p12–13',
q('Part 1 ความเสี่ยงจากใบฝากครรภ์ และซักอะไร','<p>G1P0 39 wk, <b>teenage, poor/late ANC, excessive weight gain</b></p>'+ul('เจ็บครรภ์: เริ่มเมื่อไร ถี่แค่ไหน นานเท่าไร · น้ำเดิน มูกเลือด ลูกดิ้น','<b>ปวดหัว ตามัว จุกลิ้นปี่ เหนื่อย นอนราบไม่ได้</b>','ครรภ์ก่อน แท้ง ไข้ โรคประจำตัว แพ้ยา ผ่าตัด')),
pt(8,2),q('ตรวจอะไร',ul('BP, BT, RR, PR · ปอด หัวใจ บวม <b>DTR</b>','ท้อง: fundal height, Leopold, contraction, FHR · PV ครบ + pelvimetry','CBC, UA, UPCR หรือ urine 24 ชม., LFT, uric acid, Cr, BUN · ultrasound')),
pt(8,3),q('วินิจฉัยและรักษา','<p>G1P0 GA 39 wk <b>preeclampsia with severe features</b> → แม่แบบข้างบน และ<b>ให้คลอดเลย</b> โดยประเมิน <b>3P</b> และเร่งด้วย amniotomy/oxytocin</p>'),
df('ไฟล์ A ให้ประเมิน Bishop score แต่ลายมือเขียวแก้ว่า <b>ใช้เมื่อจะชักนำ</b> รายนี้เข้าสู่การคลอดแล้ว จึงประเมิน <b>Power–Passage–Passenger</b>'))
+cs('12 (Part 4)','แฝดท่าก้นคู่ + PPROM + severe PE','A p15–16 · B p18–19',
q('วินิจฉัย','<p>G1P0 34 wk twin pregnancy, <b>PPROM, preeclampsia with severe features, both breech</b></p>'),
q('รักษา','<p>ยืนยัน 2 เรื่องก่อน: <b>BP ซ้ำใน 15 นาที + UPCR</b> และ <b>speculum (pooling, fern, pH)</b> แล้วใช้แม่แบบข้างบน + <b>C/S</b> เพราะแฝดคนแรกไม่ใช่ท่าหัว</p>'+ul('<b>ไม่รอต่อ</b>: severe PE ≥ 34 สัปดาห์เป็นข้อบ่งชี้ให้คลอด','หลังคลอด: เสี่ยง <b>atony</b> จากแฝด + MgSO₄ ให้ oxytocin drip เฝ้า V/S ทุก 15 นาที'),
ex('ไฟล์ B เขียนว่าถ้าวัดซ้ำแล้วไม่ใช่ severe รอได้ถึง 37 สัปดาห์ ใช้กับ PE ไม่รุนแรง แต่รายนี้<b>น้ำเดินที่ 34 สัปดาห์ด้วย</b> จึงให้คลอดก็สมเหตุสมผล')))
+fin(['MgSO₄ 4–6 g load → 1–2 g/ชม. ถึง <b>24 ชม. หลังคลอด</b>','เฝ้า <b>reflex–หายใจ–ปัสสาวะ</b> · แก้ด้วย 10% Ca gluconate 10 mL','ลด BP เมื่อ ≥ 160/110 ภายใน 1 ชม.','severe ≥ 34 wk = คลอด · HELLP/eclampsia คลอดทุก GA หลัง stabilize','ห้าม ergot ในความดันสูง','เลือดออก + หดถี่ + PE = คิดถึง abruption'],'<b>M-A-D</b>: Magnesium · Antihypertensive · Delivery'),[F,G['ht']]))
P.append(page("R02-3","เลือดออกครึ่งหลังของการตั้งครรภ์: previa · abruption (เคส 6, 7)",["Antepartum hemorrhage"],
intro('แยกด้วยคำถามเดียวก่อน: <b>เจ็บหรือไม่เจ็บ</b> ไม่เจ็บ = placenta previa · เจ็บและมดลูกแข็ง = abruption และ<b>ห้าม PV จนกว่าจะรู้ตำแหน่งรก</b> เคส 26 (มะเร็งปากมดลูก) เปิดเรื่องเหมือนกันแต่คำตอบอยู่ที่ speculum ดูหน้า R02-9 {{R:1}}')
+box('ซักประวัติเลือดออกครึ่งหลัง + เหตุผล (ออกซ้ำทั้งเคส 7 และ 26)','A p8, 29 · B p11, 32',tb(['ถาม','เพื่อ'],['ปริมาณ สี ลิ่ม กลิ่น ยังออกไหม','ความรุนแรง · ตกขาวหรือติดเชื้อ'],['หน้ามืด ใจสั่น เหนื่อย','<b>ช็อก / เลือดออกซ่อนในมดลูก</b>'],['<b>ปวดท้อง ท้องแข็ง</b>','abruption, uterine rupture, เจ็บครรภ์'],['<b>ลูกดิ้น</b>','fetal well-being'],['กระแทก หกล้ม <b>เพศสัมพันธ์</b>','abruption · รอยโรคเฉพาะที่'],['น้ำเดิน','PROM · vasa previa'],['เคยเลือดออกแบบนี้ ผล US เดิม','previa (warning bleed)'],['เคยผ่าคลอด ผ่าตัดมดลูก','previa, accreta, rupture'],['<b>ความดันสูง บุหรี่ cocaine</b> น้ำคร่ำมาก แฝด','ปัจจัยเสี่ยง abruption'],['ยาละลายลิ่มเลือด โรคเลือด','coagulopathy'],['ตกขาว STI <b>เคยตรวจคัดกรองปากมดลูก</b>','cervicitis, มะเร็งปากมดลูก']))
+cs(6,'Placenta previa 31 สัปดาห์','A p7 · B p10',
q('วินิจฉัย','<p>G6P5 GA 31 wk, advanced maternal age, grand multiparity, <b>placenta previa with bleeding</b>, breech</p>'),
q('รักษา',ul('รับไว้ พัก <b>ห้าม PV/PR/สวนล้าง/เพศสัมพันธ์</b>','CBC, จองเลือด · นับผ้าอนามัย · V/S · NST, BPP นับลูกดิ้น','<b>Steroid</b> dexamethasone 6 mg q12h × 4 · มีเจ็บครรภ์พิจารณา tocolytic (nifedipine)','เลือดหยุด 2–3 วันและทุกอย่างคงที่ กลับบ้านได้ พร้อมคำเตือน: เลือดออก เจ็บถี่ น้ำเดิน ลูกดิ้นน้อย มาทันที','<b>นัด C/S</b> เตรียม LPRC 4 unit','<b>เคยผ่าคลอด + รกเกาะต่ำด้านหน้า = ระวัง accreta</b> อาจต้องตัดมดลูก','เสนอทำหมัน')),
df('ไฟล์ A นัด C/S เมื่อ term · ACOG แนะนำ previa ที่ไม่มีภาวะแทรกซ้อน <b>36<sup>+0</sup>–37<sup>+6</sup> สัปดาห์</b> ไฟล์ B ใช้ 37 ซึ่งอยู่ในช่วงนี้'),
gl('RTCOG OB 67-037 (2567)','<p>previa + เคย C/S 1/2/3/4 ครั้ง เสี่ยงรกเกาะลึก ~<b>11/40/61/67%</b> (นับตาม ACOG · RTCOG เขียน 3/11/40% เพราะนับรวมครั้งนี้) · สงสัย accreta คลอด 34–35<sup>+6</sup> สัปดาห์ {{R:2}}</p>'))
+cs(7,'Abruptio placentae หลังตกบันได 30 สัปดาห์','A p8–9 · B p11–12',
q('Part 1 ซักประวัติพร้อมเหตุผล','<p>ใช้ตารางข้างบน</p>'),
pt(7,2),
q('วินิจฉัย และปัจจัยเสี่ยง 5 ข้อ','<p>G2P1 30 wk, AMA, history of trauma, second-half bleeding, <b>suspected abruptio placentae</b></p>'+ul('<b>เคยรกลอกตัวมาก่อน</b> (เสี่ยงสูงสุด)','อายุมาก · ครรภ์หลายครั้ง','<b>Preeclampsia / ความดันสูงเรื้อรัง</b>','<b>บุหรี่ cocaine</b>','น้ำคร่ำมาก แฝด PROM · กระแทกท้อง · myoma')),
pt(7,3),q('ดูแลอย่างไร',ul('<b>Expectant เพราะ preterm และแม่ลูกคงที่</b> รับไว้จนครบกำหนดหรือมีข้อบ่งชี้ <b>ไม่ให้กลับบ้าน</b>','IV crystalloid NPO · CBC, Cr, M/G, <b>coagulogram, fibrinogen, clot observation</b>','EFM ต่อเนื่อง · steroid','ยังไม่เจาะถุงน้ำ · ไม่ให้ oxytocin')),
pt(7,4),q('ทำอย่างไร',ol('<b>เรียกทีม · เปิดเส้นใหญ่ 2 เส้น · crystalloid bolus · O₂</b>','CBC, coag, fibrinogen จอง/ให้ <b>LPRC + FFP</b> · foley','EFM ต่อเนื่อง แจ้งกุมารแพทย์','<b>C/S ฉุกเฉิน</b> · เลือดคุมไม่ได้ <b>ตัดมดลูก</b>','หลังคลอด oxytocin 20 unit ใน 1,000 mL · เฝ้า PPH')),
df('ไฟล์ A เขียนว่าให้ tocolytic ได้เมื่อมีข้อบ่งชี้ ไฟล์ B ไม่ให้ · โดยทั่วไป<b>สงสัยรกลอก = หลีกเลี่ยง tocolytic</b> เพราะบังอาการเลวลง')
+ex('ultrasound ปกติ<b>ตัด abruption ไม่ได้</b> (ไวราวครึ่งเดียว) วินิจฉัยจากอาการ · ปริมาณเลือดที่เห็นอาจน้อยกว่าที่เสียจริง'))
+fin(['ไม่เจ็บ = previa · เจ็บ + แข็ง = abruption','ก่อนรู้ตำแหน่งรก <b>ห้าม PV</b>','preterm + คงที่ = รอ + steroid · ไม่คงที่ = คลอดทุก GA','abruption ตรวจ fibrinogen เสมอ','previa + เคย C/S = คิดถึง accreta'],'Abruption เสี่ยง <b>“HT–สูบ–กระแทก–เคยเป็น–มดลูกโป่ง”</b>'),[F,G['pas']]))
P.append(page("R02-4","ไตรมาสแรก: ectopic แตก · mole · septic abortion + กฎหมายทำแท้ง (เคส 3, 13, 18)",["Early pregnancy loss & ectopic pregnancy","Gestational trophoblastic disease","Contraception & abortion"],
intro('ขาดประจำเดือน + เลือดออกให้ตอบ 3 คำถามตามลำดับ: <b>ท้องไหม → vital signs คงที่ไหม → ท้องอยู่ที่ไหนและปกติไหม</b> เคส 13 เพิ่มเรื่องกฎหมาย ซึ่ง<b>คำตอบในไฟล์เก่าล้าสมัยแล้ว</b> {{R:1}}')
+cs(3,'Ruptured ectopic + ช็อก','A p3 · B p6',
q('วินิจฉัย','<p>G1P0 6 wk, abnormal bleeding, <b>suspected ruptured ectopic pregnancy with hypovolemic shock, anemia, peritonitis</b></p>'),
q('วินิจฉัยแยกโรค',ul('Threatened/complete abortion','<b>Ruptured corpus luteum cyst</b>','Twisted ovarian cyst','Acute appendicitis')),
q('รักษา',ol('<b>ABC · เส้นใหญ่ 2 เส้น</b> NSS/RL 1,000 mL เร็ว · O₂ · foley','<b>UPT</b>, CBC, M/G จองเลือด 2–4 unit, anti-HIV · FAST/TVS เฉพาะถ้าไม่เสียเวลา','<b>ผ่าตัดฉุกเฉิน: salpingectomy</b> · ATB ก่อนลงมีด · ส่งชิ้นเนื้อ','<b>ไม่ใช้ methotrexate</b> เพราะแตกและช็อก','<b>Rh ลบ ให้ anti-D</b>','บอกว่าเสี่ยงเป็นซ้ำ ~10% ท้องครั้งหน้าต้อง<b>มาตรวจเร็ว</b>')),
ex('ผู้ป่วยช็อก: แนวผ่าตัดขึ้นกับความชำนาญและความคงที่ ไฟล์ A ใช้ laparoscopy ไฟล์ B ใช้ explore laparotomy ถ้าต้องเลือกข้อเดียวในรายช็อก<b>ตอบ laparotomy</b>'),
gl('ACOG PB 193 (2018)','<p>MTX ใช้ได้เมื่อ <b>vital signs คงที่ ไม่แตก มาติดตามได้</b> · ข้อห้ามสัมพัทธ์: หัวใจเต้น β-hCG &gt; 5,000 ก้อน &gt; 4 cm {{R:2}}</p>'))
+cs(18,'Molar pregnancy','A p21–22 · B p24–25',
q('Part 1 ซักประวัติ และตรวจร่างกาย 2 อย่าง',ul('เลือด: ปริมาณ สี ลิ่ม <b>มีเม็ดคล้ายถุงน้ำหลุดออกมาไหม</b> ซีด','ประจำเดือน UPT เพศสัมพันธ์ คุมกำเนิด · <b>แพ้ท้องรุนแรง</b> · ใจสั่น มือสั่น · ปวดหัว บวม','<b>ตรวจท้อง</b>: ขนาดมดลูกเทียบ GA · <b>ตรวจภายใน</b>: แหล่งเลือด ปากมดลูก ก้อนปีกมดลูก')),
pt(18,2)+fig('r02_mole','TVS: โพรงมดลูกมีถุงน้ำเล็กจำนวนมาก และรังไข่โตสองข้าง'),
q('วินิจฉัย และส่งตรวจเพิ่ม','<p>G1P0 9 wk, size &gt; dates, <b>molar pregnancy with bilateral theca lutein cysts</b></p>'+ul('<b>β-hCG</b> · CBC · blood group <b>Rh</b> · BUN/Cr, electrolyte, LFT · coag · <b>thyroid function</b> · <b>CXR</b> · anti-HIV, HBsAg, syphilis')),
pt(18,3),q('รักษาและติดตาม',ol('แก้ซีด ความดันสูง ไทรอยด์เป็นพิษก่อน','<b>Suction curettage</b> NPO เตรียม PRC ≥ 4 unit ATB ป้องกัน · <b>ให้ oxytocin เมื่อเริ่มดูดแล้ว</b> · ส่งชิ้นเนื้อ','<b>ไม่ผ่า theca lutein cyst</b> ยุบเองเมื่อ hCG ลด · ผ่าเมื่อบิดหรือแตก','<b>β-hCG ภายใน 24–48 ชม. → ทุกสัปดาห์จนปกติ 3 ครั้งติด</b> = remission','หลัง remission: ไฟล์ให้ทุกเดือน 6 เดือน แล้วทุก 2 เดือนอีก 6 เดือน','<b>คุมกำเนิดตลอดช่วงติดตาม</b> ยาเม็ดรวมใช้ได้ <b>เลี่ยงห่วงจนกว่า hCG ปกติ</b>','CXR ซ้ำเมื่อสงสัย GTN')),
df('ไฟล์ติดตาม 1 ปีเป็นแบบเดิม · ปัจจุบันติดตาม<b>สั้นลง</b>ตามชนิดและเวลาที่ hCG ลด โดยทั่วไป complete ไม่เกิน ~6 เดือนหลัง hCG ปกติ และ partial สั้นกว่านั้น {{R:3}} ถ้าช้อยมีแต่ 1 ปีให้ตอบตามไฟล์')
+ex('<b>GTN</b>: hCG คงที่ 4 ครั้งใน 3 สัปดาห์ · เพิ่ม ≥ 10% 3 ครั้งใน 2 สัปดาห์ · พบ choriocarcinoma · รายนี้เสี่ยงสูงเพราะ hCG &gt; 100,000 มดลูกโตกว่า GA และ theca lutein cyst'))
+cs(13,'วัยรุ่น 14 ปี: ตั้งครรภ์ → ขอยุติ → septic abortion','A p16–17 · B p19–20',
q('Part 1 ซักและตรวจ พร้อมเหตุผล',tb(['ซัก / ตรวจ','เพื่อ'],['อาเจียน: ปริมาณ น้ำดี เลือด กินได้ไหม ปัสสาวะ','ความรุนแรง ขาดน้ำ'],['ท้องเสีย ไข้ อาหาร ยา','GI, food poisoning, ยา'],['ปวดหัว อาเจียนพุ่ง ตามัว','increased ICP'],['<b>เพศสัมพันธ์ UPT</b> เลือดออก ปวดท้อง','ตั้งครรภ์ mole ectopic'],['<b>อยู่กับใคร ใครเป็นคู่ ถูกบังคับไหม</b>','ความรุนแรงและล่วงละเมิดในเด็ก'],['V/S ปากแห้ง skin turgor capillary refill','ขาดน้ำ ช็อก'],['ท้อง PV neuro DTR','ก้อน acute abdomen · ตั้งครรภ์ · ICP · เกลือแร่'])),
pt(13,2),
q('ทำได้หรือไม่ และกฎหมายมาตรา 305','<p><b>ทำได้</b> (ไฟล์ B) — LMP 2 เดือนก่อน แต่รอบเดือนไม่สม่ำเสมอ ต้อง <b>ultrasound ยืนยันว่าไม่เกิน 12 สัปดาห์</b>และอยู่ในมดลูกก่อน</p>'),
gl('ป.อ. มาตรา 301, 305 (แก้ไข พ.ศ. 2564)','<p>แพทย์ทำตามเกณฑ์แพทยสภา ไม่มีความผิดเมื่อ</p>'+ol('เสี่ยงต่อ<b>สุขภาพกายหรือจิต</b>ของหญิง','ทารกเสี่ยงมากที่จะ<b>พิการหรือป่วยรุนแรง</b>','หญิง<b>ยืนยันต่อแพทย์</b>ว่าตั้งครรภ์จากความผิดเกี่ยวกับเพศ','<b>ไม่เกิน 12 สัปดาห์</b> และหญิงยืนยันจะยุติ','<b>เกิน 12 ไม่เกิน 20 สัปดาห์</b> ยืนยันหลังได้รับการตรวจและคำปรึกษาทางเลือก')+'<p>{{R:4}} {{R:5}}</p>'),
df('ไฟล์ A ตอบ "ไม่ได้" ตามกฎหมายเดิม <b>ห้ามใช้แล้ว</b> · ผู้ป่วย 14 ปี ต้องให้<b>ผู้ปกครองหรือผู้แทนโดยชอบธรรมร่วมยินยอม</b>ตามแนวปฏิบัติ พร้อมทีมสหวิชาชีพ/OSCC และประเมินการล่วงละเมิด'),
pt(13,3),
q('วินิจฉัย และรักษา','<p><b>Septic abortion with septic shock</b></p>'+ol('รับไว้ NPO · <b>crystalloid 30 mL/kg</b> · O₂ foley ± <b>norepinephrine</b>','<b>เพาะเชื้อก่อน ATB</b>: hemoculture, cervical swab, UC · CBC, Cr, LFT, coag, lactate, HIV, HBV, syphilis, GC/CT','<b>ATB ภายใน 1 ชม.</b>: ampicillin 2 g q6h + gentamicin 240 mg/วัน + metronidazole 500 mg q8h','PV ดูรอยฉีก วัตถุแปลกปลอม หนอง · <b>TVS ชิ้นเนื้อค้าง</b> · X-ray ท่าตั้งดู<b>ลมใต้กะบังลม</b> (มดลูกทะลุ)','<b>บาดทะยัก</b>: TT 0.5 mL + antitoxin','<b>เอาชิ้นเนื้อติดเชื้อออกหลังได้ ATB</b> (MVA ≤ 12–14 สัปดาห์)','<b>ตัดมดลูก</b>เมื่อไม่ตอบสนอง ทะลุ มีแก๊สในเนื้อมดลูก','IV จนไข้ลง 24–48 ชม. แล้วเปลี่ยนเป็นกิน · คุมกำเนิดก่อนกลับ')),
gl('Surviving Sepsis 2021','<p>ช็อกจากติดเชื้อ: ATB <b>ภายใน 1 ชม.</b> crystalloid อย่างน้อย 30 mL/kg ใน 3 ชม. เป้า MAP ≥ 65 · norepinephrine ตัวแรก {{R:6}}</p>'))
+fin(['ช็อก + UPT บวก + cul-de-sac โป่ง = ผ่าตัดเลย','size &gt; dates + hCG สูงมาก + snowstorm = mole → <b>suction</b>','ติดตาม hCG ทุกสัปดาห์จนปกติ 3 ครั้ง + คุมกำเนิด','ยุติครรภ์ ≤ 12 สัปดาห์<b>ทำได้เมื่อหญิงยืนยัน</b>','septic abortion: เพาะเชื้อ → ATB → น้ำ → <b>ขูด</b>'],'ม.305 จำ <b>“กาย–จิต · ลูกพิการ · ถูกล่วงละเมิด · 12 · 20”</b>'),
[F,G['ect'],G['gtd'],G['law'],G['ab'],G['ssc']]))
P.append(page("R02-5","แพ้ท้องรุนแรงในครรภ์แฝด + ใบสั่งยา (เคส 12, 14)",["Antenatal care & prenatal diagnosis","Multifetal gestation & amniotic fluid"],
intro('Hyperemesis วินิจฉัยหลัง<b>ตัดโรคอื่น</b>แล้ว และต้องถามต่อเสมอว่า<b>ทำไมถึงแพ้มาก</b>: แฝดหรือ mole เคสนี้มดลูกโตกว่า GA จึงเป็นเบาะแส {{R:1}}')
+cs(12,'Hyperemesis + twin 8 สัปดาห์','A p14–16 · B p17–19',
q('Part 1A ซักประวัติ + เหตุผล',tb(['ถาม','เพื่อ'],['เริ่มเมื่อไร กี่ครั้ง กินได้ไหม หน้ามืด <b>ปัสสาวะน้อย</b>','ความรุนแรง ขาดน้ำ → ต้อง admit ไหม'],['สี น้ำดี เลือด','สาเหตุ GI'],['<b>อาเจียนพุ่ง ปวดหัว ตามัว</b>','increased ICP'],['ท้องเสีย ไข้ อาหาร ยา เหล้า','gastroenteritis, toxin'],['ปวดท้อง ตำแหน่ง','acute abdomen, appendicitis, ตับอ่อน ถุงน้ำดี'],['<b>LMP ครั้งก่อนหน้า เพศสัมพันธ์ UPT</b> คัดเต้านม','ตั้งครรภ์'],['น้ำหนักลด','ความรุนแรง'])),
q('Part 1B ตรวจร่างกายสำคัญ 2 อย่าง',ul('<b>Vital signs</b>: ขาดน้ำ ช็อก','<b>ตรวจท้อง</b> (ไฟล์ B): acute abdomen และคลำยอดมดลูก · ไฟล์ A ตอบ PV')+ex('ตอบ <b>V/S + ตรวจท้อง</b> ปลอดภัยกว่า เพราะยังไม่รู้ว่าท้องและไม่ควร PV ก่อนตรวจหน้าท้อง')),
pt(12,2),
q('วินิจฉัย และ lab 2 อย่าง','<p><b>Pregnancy with hyperemesis gravidarum</b>, hypovolemia</p>'+ul('<b>Electrolyte</b> + CBC','<b>Ultrasound</b> (TVS) หาแฝด/mole','เพิ่ม: <b>UA ketone</b>')),
pt(12,3),
q('วินิจฉัยและรักษา','<p>G1P0 8 wk <b>twin pregnancy with hyperemesis gravidarum</b>, hypovolemia, ketonuria</p>'+ol('รับไว้ <b>RL/NSS 1,000 mL เร็ว</b> ประเมินซ้ำ บันทึก I/O','<b>Thiamine 100 mg IV ก่อนให้น้ำเกลือผสม dextrose</b>','CBC, BUN/Cr, electrolyte, LFT, glucose · แก้ K, Cl','<b>Vitamin B6</b> เป็นตัวแรก → เพิ่ม <b>dimenhydrinate 50 mg</b> → <b>metoclopramide 10 mg IV q8h</b>','อาหารอ่อน ทีละน้อยหลายมื้อ เลี่ยงมัน','ไม่ดีขึ้น: แยก gastroenteritis, cholecystitis, pancreatitis, hepatitis, PUD, <b>thyrotoxicosis</b>')),
df('ไม่มีไฟล์ใดพูดถึง <b>thiamine</b> ต้องเพิ่ม: ให้ dextrose ในคนขาด thiamine ทำให้เกิด <b>Wernicke encephalopathy</b>')
+df('แพ้ท้องอาเจียนมากโดยทั่วไปได้ <b>hypochloremic metabolic alkalosis</b> · โจทย์ให้ acidosis เพราะ<b>อดอาหารจนเกิด ketoacidosis และช็อก</b> ตอบตามค่าในโจทย์')
+gl('ACOG PB 189 (2018)','<p>First line: <b>vitamin B6 10–25 mg วันละ 3–4 ครั้ง ± doxylamine</b> · ต่อด้วย dimenhydrinate, metoclopramide, promethazine, ondansetron {{R:2}}</p>')
+'<p>Part 4 (34 สัปดาห์ PPROM + severe PE) อยู่หน้า <b>R02-2</b></p>')
+cs(14,'เขียนใบสั่งยาแพ้ท้อง','A p17 · B p20',
tb(['ยา','วิธีใช้','จำนวน (ไฟล์ B)'],['<b>Vitamin B6 (50 mg)</b>','1 tab po bid pc','60'],['<b>Dimenhydrinate (50 mg)</b>','1 tab po tid <b>ac</b>','90'],['Metoclopramide (10 mg)','1 tab po q8h prn','–'],['<s>Diazepam (5 mg)</s>','1 tab hs — <b>ไฟล์ B ขีดทิ้ง</b>','–']),
df('ไฟล์ A ยังมี <b>diazepam</b> ไม่ควรสั่งเป็นประจำในครรภ์ ตัดออกตามไฟล์ B · dimenhydrinate ไฟล์ A = ก่อนอาหาร ไฟล์ B = หลังอาหาร ใช้<b>ก่อนอาหาร 30 นาที</b>เพื่อกันคลื่นไส้'),
ex('องค์ประกอบใบสั่งยา: ชื่อยา ความแรง รูปแบบ จำนวนต่อครั้ง ทาง ความถี่ เวลา <b>จำนวนรวม</b> ลายเซ็น · ถามแพ้ยาก่อนเสมอ'))
+fin(['Hyperemesis = อาเจียนมาก + <b>น้ำหนักลด &gt; 5% + ketonuria</b> หลังตัดโรคอื่น','แพ้มาก + มดลูกโต → US หา <b>แฝด / mole</b>','<b>Thiamine ก่อน dextrose</b>','ยา: B6 → dimenhydrinate → metoclopramide','ตรวจแรก: V/S + ท้อง'],'<b>“น้ำ–ไทอามีน–เกลือแร่–ยา–หาเหตุ”</b>'),[F,G['nvp']]))
save('/home/claude/w/io/R02a.json',P)
