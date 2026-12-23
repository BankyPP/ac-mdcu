from _sv import *
k='MDCU77|RoD|MEQ 1'
Q(k,
trap='พลาดบ่อยคือ<b>คง ACEI/ARB ไว้</b> หรือเริ่ม aspirin ช้า · ไม่เก็บ <b>baseline UPCR, Cr, platelet</b> จึงแยก superimposed preeclampsia ทีหลังไม่ได้ · ตอนประเมิน severe ลืม <b>BP ≥ 160/110</b> ซึ่งไฟล์ก็ไม่ได้เขียน · 34 สัปดาห์ + severe แล้วยัง expectant หรือรอ steroid · หยุด MgSO<sub>4</sub> ทันทีหลังคลอดทั้งที่ต้องต่อ 24 ชม. · เอาเวลาคลอดของ chronic HT มาใช้กับ superimposed',
summary=[
'แกนของเคส: <b>ความดันสูงก่อน 20 สัปดาห์ = chronic HT</b> → เก็บ baseline, ป้องกันและเฝ้าหา superimposed preeclampsia, กำหนดเวลาคลอด',
'ครั้งแรก: วัด BP ซ้ำห่าง 4 ชม., CBC, Cr, K, AST/ALT, <b>UPCR (≥ 0.3) หรือ 24 ชม. (≥ 300 mg)</b>, EKG ± echo, US',
'ยา: <b>labetalol, nifedipine, methyldopa</b> · เริ่มยา ACOG ≥ 140/90, RTCOG OB 63-021 (2563) ≥ 160/110 หรือ ≥ 150/100 ถ้ามี end-organ damage',
'Aspirin: <b>RTCOG 150 mg เริ่ม 11–14<sup>+6</sup> สัปดาห์</b> ถึง 36 สัปดาห์หรือคลอด · ACOG 81 mg เริ่ม 12–28 สัปดาห์จนคลอด',
'ทารก: anomaly scan 18–22 สัปดาห์, growth ทุก 3–4 สัปดาห์ช่วงท้าย, <b>NST/BPP จากราว 32 สัปดาห์</b>',
'คลอด chronic HT (ACOG CO 831): <b>ไม่ใช้ยา 38–39<sup>+6</sup>, ใช้ยา 37–39<sup>+6</sup></b>, คุมยาก 36–37<sup>+6</sup> สัปดาห์',
'Superimposed: <b>severe ≥ 34 สัปดาห์ คลอดหลัง stabilize</b> พร้อม MgSO<sub>4</sub> · ไม่ severe คลอด 37 สัปดาห์'],
opinion='เห็นด้วยกับไฟล์เรื่องชุดตรวจ ยา และการแยก severe <b>ความมั่นใจสูง</b> · ที่ต่าง: ไฟล์ให้ aspirin ถึง 28 สัปดาห์ (<b>ACOG จนคลอด, RTCOG ถึง 36 สัปดาห์หรือคลอด</b>), คลอดเมื่อใช้ยา 38–39<sup>+6</sup> (ACOG เริ่มได้ที่ 37), และไม่เขียน BP เป็น severe feature · 34 สัปดาห์ + severe ไม่รอ steroid · RTCOG มี OB 69-046 (2569) แทนแล้ว ยังไม่ได้อ่าน · รายละเอียดผู้ป่วยแต่งเติมเพราะไฟล์จดไม่ครบ',
mnemonic='<b>"37 ไม่แรง 34 แรง"</b> — superimposed ไม่ severe คลอด 37, severe คลอด 34 สัปดาห์ · aspirin เริ่มก่อน 16 สัปดาห์',
variants=[
'10 สัปดาห์ BP 150/96 กิน enalapril อยู่ → <b>หยุด ACEI เปลี่ยนเป็น labetalol หรือ nifedipine</b>',
'24 สัปดาห์ BP 146/94 ครั้งแรก ก่อนหน้านี้ปกติ ไม่มีโปรตีนและ lab ปกติ → <b>gestational hypertension ไม่ใช่ chronic HT</b>',
'29 สัปดาห์ superimposed severe แต่แม่และทารกคงที่ → <b>รับไว้ MgSO<sub>4</sub> + steroid แล้ว expectant ถึง 34 สัปดาห์</b>',
'หลังคลอด 5 วัน BP 156/102 ให้นมบุตร → <b>nifedipine ชนิดออกฤทธิ์ยาวหรือ enalapril และตามใกล้ชิด</b>'])
S(k+'#2',exp='<p><b>หลักเขียน problem list:</b> เรียงตามความสำคัญ และให้แต่ละปัญหา<b>ผูกกับแผนดูแล</b>ที่จะถามต่อ คือ ปัญหา → ความเสี่ยง → สิ่งที่จะทำ</p><ul><li><b>Chronic HT</b> → คุม BP และทบทวนยา หยุด ACEI/ARB เปลี่ยนเป็น labetalol, nifedipine หรือ methyldopa</li><li><b>เสี่ยง superimposed preeclampsia ราว 20–25%</b> และสูงขึ้นเมื่อเป็น HT มานาน มีโรคไตหรือ DM ร่วม → aspirin ขนาดต่ำ + เทียบ UPCR, Cr, platelet กับ baseline</li><li><b>เสี่ยงต่อทารกและรก</b>: FGR, oligohydramnios, abruption, คลอดก่อนกำหนดจากการรักษา, stillbirth → growth scan และ NST/BPP</li><li><b>End-organ damage</b>: ผลปกติให้เขียนกำกับว่าไม่พบ ถ้าพบ Cr สูง, proteinuria หรือ LVH ให้แยกเป็นอีกปัญหา เพราะเกณฑ์เริ่มยาและความเสี่ยงเปลี่ยน</li></ul><p><b>ข้อควรระวัง:</b> อย่าเขียน preeclampsia เป็นปัญหาปัจจุบันในไตรมาสแรก เพราะวินิจฉัยได้หลัง 20 สัปดาห์ ให้เขียนเป็น<b>ความเสี่ยง</b> · ไฟล์ไม่ได้เฉลยส่วนนี้ไว้</p>')
S(k+'#3',exp='<ul><li><b>Aspirin ขนาดต่ำ</b>: chronic HT เป็นกลุ่มเสี่ยงสูง · <b>RTCOG OB 63-021 (2563)</b> ให้ 150 mg ก่อนนอน เริ่ม 11–14<sup>+6</sup> สัปดาห์ ถึง 36 สัปดาห์หรือคลอด (ฉบับเดียวกันระบุว่าหลักฐานลด preterm preeclampsia ในกลุ่ม chronic HT ยังไม่ชัด) · <b>ACOG PB 222 (2020)/CO 743</b> ให้ 81 mg เริ่ม 12–28 สัปดาห์ ดีที่สุดก่อน 16 สัปดาห์ และต่อจนคลอด · <b>สองแหล่งขัดกัน</b>เรื่องขนาดและช่วงเวลา · ไฟล์เขียน up to 28 wk ถ้าอ่านว่าหยุดที่ 28 สัปดาห์จะสั้นกว่าทั้งสองแหล่ง</li><li><b>ยาลดความดัน</b>: labetalol, nifedipine ชนิดออกฤทธิ์ยาว, methyldopa · <b>ห้าม</b> ACEI, ARB, direct renin inhibitor เพราะเป็นพิษต่อทารก และเลี่ยง atenolol</li><li><b>เริ่มยาเมื่อไร ขัดกัน</b>: ACOG หลัง CHAP trial (2022) เริ่มที่ ≥ 140/90 เป้า &lt; 140/90 ลดผลเสียโดยไม่เพิ่ม SGA (เดิม PB 203 ปี 2019 ใช้ ≥ 160/110) · RTCOG 2563 เริ่มที่ ≥ 160/110 หรือ ≥ 150/100 เมื่อมี end-organ damage · RTCOG มีฉบับ OB 69-046 (2569) แทนแล้ว ยังไม่ได้อ่าน</li><li>BP &lt; 140/90 โดยไม่ใช้ยา: <b>ไม่จำเป็นต้องเริ่มยา</b> แต่ตามต่อทุกครั้งที่ฝากครรภ์</li><li><b>Superimposed preeclampsia</b> (หลัง 20 สัปดาห์): proteinuria ใหม่หรือเพิ่มขึ้นฉับพลัน, BP ที่เคยคุมได้สูงขึ้นกะทันหัน หรือมี severe feature (platelet &lt; 100,000, Cr &gt; 1.1 หรือเพิ่มเท่าตัว, LFT ≥ 2 เท่า, pulmonary edema, อาการทางสมองหรือสายตา)</li><li><b>เฝ้าระวังทารก</b>: anomaly scan 18–22 สัปดาห์ · growth scan ทุก 3–4 สัปดาห์ตั้งแต่ราว 28–32 สัปดาห์ · NST/AFI/BPP ตั้งแต่ราว 32 สัปดาห์ หรือเร็วกว่าถ้ามี FGR หรือคุม BP ไม่ได้</li><li><b>กำหนดคลอด</b>: ACOG CO 831 (2021) ไม่ใช้ยา 38<sup>0/7</sup>–39<sup>6/7</sup>, คุมได้ด้วยยา 37<sup>0/7</sup>–39<sup>6/7</sup>, คุมยาก 36<sup>0/7</sup>–37<sup>6/7</sup> · RTCOG 2563 ไม่ใช้ยา 38–39 และใช้ยา 37–39 สัปดาห์ · ไฟล์ใช้ 38–39<sup>+6</sup> · คลอดทางช่องคลอดได้ C/S ตามข้อบ่งชี้ทางสูติศาสตร์</li></ul>')
k='MDCU77|RoD|MEQ 2'
Q(k,
trap='ข้ามขั้นสำคัญคือ <b>LMP และ urine pregnancy test</b> ซึ่งไฟล์ไม่ได้เขียน แต่ต้องตัด ectopic ก่อนเสมอ · PID เป็น <b>clinical diagnosis</b> เริ่มยาได้เลยไม่ต้องรอผลเพาะเชื้อ · TOA ต้องมียาคลุม <b>anaerobe</b> และรับไว้ในโรงพยาบาล · ไม่ใช่ TOA ทุกรายต้องผ่า ให้ดูการตอบสนองที่ 48–72 ชม. · ลืมรักษา<b>คู่นอน</b>และคัดกรองโรคติดต่อทางเพศสัมพันธ์อื่น',
summary=[
'แกนของเคส: หญิงอายุน้อย<b>ปวดท้องน้อย + CMT หรือกดเจ็บมดลูก/ปีกมดลูก</b> = PID จน US พบ TOA จึงต้อง admit',
'Minimum criteria (CDC 2021): ปวดท้องน้อย + <b>อย่างน้อย 1 อย่าง</b> ใน CMT, uterine หรือ adnexal tenderness',
'เพิ่มความจำเพาะ: <b>BT &gt; 38.3 °C</b>, mucopurulent discharge, WBC มากใน saline, ESR/CRP สูง, พบ GC/CT',
'Specific: ชิ้นเนื้อพบ endometritis, <b>TVS/MRI ท่อหนามีน้ำหรือ tubo-ovarian complex</b>, Doppler hyperemia, laparoscopy',
'ส่งตรวจ: <b>UPT</b>, CBC, BUN/Cr, NAAT GC/CT, cervical G/S + culture, hemoculture, UA, HIV, VDRL, HBsAg, TVS',
'TOA: <b>ceftriaxone 1 g IV OD + doxycycline 100 mg q12h + metronidazole 500 mg q12h</b> รวม 14 วัน · เปลี่ยนเป็นยากินเมื่อดีขึ้น 24–48 ชม.',
'ระบายหนองหรือผ่าเมื่อ<b>ไม่ดีขึ้น 48–72 ชม., ก้อนโตขึ้น, แตก</b> · คู่นอนใน 60 วันต้องตรวจและรักษา งดเพศสัมพันธ์จนครบ'],
opinion='เห็นด้วยกับไฟล์ทั้งประวัติ การวินิจฉัย และสูตรยา <b>ความมั่นใจสูง</b> · สูตร <b>ceftriaxone + doxycycline + metronidazole ของไฟล์เป็นสูตรฉีดสำหรับผู้ป่วยในอันดับแรกของ CDC 2021</b> จึงเขียนได้เต็ม ส่วน cefoxitin หรือ cefotetan + doxycycline เป็นอีกทางเลือก · ที่ไฟล์ขาดคือ UPT และ NAAT ควรเติม · รายละเอียดประวัติและผล US แต่งเติมเพราะไฟล์จดไม่ครบ',
mnemonic='<b>"เจ็บ ปาก ปีก มด"</b> — ปากมดลูก ปีกมดลูก มดลูก เจ็บอย่างน้อย 1 = PID · ยา <b>"CDM"</b> Ceftriaxone, Doxycycline, Metronidazole',
variants=[
'PID อาการน้อย กินยาได้ ไม่มี TOA → <b>OPD: ceftriaxone 500 mg IM ครั้งเดียว + doxycycline + metronidazole 14 วัน</b>',
'PID ในคนใส่ IUD มา 2 ปี → <b>ไม่ต้องถอดทันที พิจารณาถอดถ้าไม่ดีขึ้นใน 48–72 ชม.</b>',
'ปวดท้องน้อยข้างเดียว UPT บวก โพรงมดลูกว่าง มีก้อนปีกมดลูก → <b>ectopic pregnancy</b>',
'กำลังรักษา TOA แล้วท้องแข็งทั่ว BP 80/50 → <b>ruptured TOA กู้ชีพและผ่าตัดฉุกเฉิน</b>'])
S(k+'#5',exp='<ul><li><b>สูตรในไฟล์</b>: ceftriaxone 1 g IV OD + doxycycline 100 mg IV/PO q12h + metronidazole 500 mg IV/PO q12h รวม 14 วัน — <b>ตรงกับสูตรฉีดสำหรับผู้ป่วยในที่ CDC 2021 วางไว้อันดับแรก</b></li><li><b>สูตรผู้ป่วยในอื่น</b>: cefotetan 2 g IV q12h หรือ cefoxitin 2 g IV q6h + doxycycline 100 mg q12h · หรือ clindamycin 900 mg IV q8h + gentamicin (2 mg/kg แล้ว 1.5 mg/kg q8h หรือ 3–5 mg/kg OD)</li><li><b>TOA ต่างจาก PID ธรรมดา</b>: เฝ้าในโรงพยาบาลเกิน 24 ชม. · เปลี่ยนเป็นยากินเมื่ออาการดีขึ้น 24–48 ชม. · ยากินต้องมีตัวคลุม anaerobe คือ metronidazole หรือ clindamycin คู่กับ doxycycline จนครบ <b>14 วัน</b></li><li><b>สูตรผู้ป่วยนอก</b> (ไม่ใช้ใน TOA): ceftriaxone 500 mg IM ครั้งเดียว (1 g ถ้า ≥ 150 kg) + doxycycline 100 mg กิน bid + metronidazole 500 mg กิน bid 14 วัน</li><li><b>ผ่าตัดหรือระบายหนอง</b>: ไม่ตอบสนองใน 48–72 ชม., ปวดต่อเนื่อง, ก้อนใหญ่ (มัก ≥ 7–8 cm) ไม่ยุบหรือโตขึ้น · สงสัยแตก = ผ่าตัดฉุกเฉิน · อายุน้อยให้เลือก image-guided drainage หรือ laparoscopy แบบอนุรักษ์ก่อน</li><li><b>คู่นอนใน 60 วันก่อนมีอาการ</b> (ถ้าเกิน 60 วันใช้คู่ล่าสุด): ตรวจและรักษา chlamydia/gonorrhea ทันที · งดเพศสัมพันธ์จนรักษาครบและอาการหาย</li><li><b>ติดตาม</b>: ถ้าพบ GC/CT ตรวจซ้ำที่ 3 เดือน · บอกความเสี่ยงระยะยาว คือ มีบุตรยากจากท่อนำไข่, ectopic pregnancy, ปวดอุ้งเชิงกรานเรื้อรัง</li></ul>')
k='MDCU77|RoD|Long 1'
Q(k,
trap='อย่าตอบ benign cyst หรือ <b>cystectomy</b> ในหญิงหมดระดูที่ก้อนมี solid + septum หนา + ascites · ส่ง marker แค่ CA-125 ทั้งที่ก้อนสองข้างต้องแยก<b>มะเร็งแพร่มาจาก GI</b> · staging ไม่ครบ ต้องมี washing, TAH + BSO, omentectomy, ต่อมน้ำเหลือง · บอกเคมีแต่ไม่บอก<b>ขนาด รอบ และเงื่อนไข</b> · <b>ห้ามเจาะก้อนผ่านหน้าท้อง</b>เมื่อจะผ่าอยู่แล้ว เก็บเนื้อก่อนเฉพาะวางแผน neoadjuvant',
summary=[
'แกนของเคส: หมดระดู + <b>ก้อนสองข้าง multilocular มี solid, septum หนา, ascites</b> = มะเร็งรังไข่ชนิด epithelial จนกว่าพยาธิจะบอกว่าไม่ใช่',
'<b>RMI = U × M × CA-125</b> · รายนี้ U 3, M 3 (หมดระดู) · เกิน 200 = เสี่ยงสูง ส่ง gynecologic oncologist',
'ก่อนผ่า: CXR ± CT, lab เตรียมผ่าตัด · <b>CA-125, HE4, CA19-9, CEA</b>, LDH, AFP, β-hCG',
'ผ่าตัด: <b>washing + biopsy, TAH + BSO, omentectomy</b>, pelvic + para-aortic LN · โรคลุกลาม = cytoreduction ไม่ให้เหลือก้อน',
'ผ่าไม่หมดหรือไม่แข็งแรง: ได้เนื้อยืนยันก่อน → <b>neoadjuvant 3–4 รอบ → interval debulking</b>',
'เคมี: <b>carboplatin AUC 5–6 + paclitaxel 175 mg/m² ทุก 3 สัปดาห์ 6 รอบ</b> · งดได้เฉพาะ IA/IB low grade · ตรวจ BRCA/HRD เพื่อใช้ PARP inhibitor',
'ติดตาม: <b>ทุก 3–4 เดือน 2 ปี</b> → ทุก 6 เดือนจนครบ 5 ปี → ปีละครั้ง'],
opinion='เห็นด้วยกับไฟล์เรื่องวินิจฉัย การส่งตรวจ และเคมี 6 รอบ <b>ความมั่นใจสูง</b> · ที่ควรเติม: ก้อนสองข้าง + ascites น่าจะลุกลาม เป้าคือ <b>cytoreduction</b> ไม่ใช่ staging อย่างเดียว · LION trial พบว่าเลาะต่อมที่ไม่โตในโรคลุกลามไม่เพิ่ม survival แต่<b>ตอนสอบยังเขียน pelvic + para-aortic ตามไฟล์</b> · เงื่อนไข "ไม่ใช่ IA/IB" ย่อไป IC, grade 3, clear cell ก็ต้องให้เคมี · ไฟล์ไม่กล่าว BRCA และไม่บอกคะแนนจริง',
mnemonic='<b>"ล้าง-ตัด-ตัก-ต่อม-ตาม"</b> — washing, TAH + BSO, omentectomy, lymph node แล้วตามด้วย Carbo-Taxol 6 รอบ',
variants=[
'อายุ 22 ปี ก้อนเนื้อตันรังไข่ข้างเดียว 12 cm AFP สูงมาก → <b>yolk sac tumor ตัดข้างเดียว + staging แล้วให้ BEP</b>',
'ก้อนรังไข่ตันสองข้าง CEA สูง จุกลิ้นปี่ น้ำหนักลด → <b>Krukenberg ส่องกล้องทางเดินอาหารก่อนผ่า</b>',
'อายุ 28 ปี อยากมีบุตร serous carcinoma stage IA low grade → <b>USO + staging เก็บมดลูกและรังไข่อีกข้าง ไม่ต้องให้เคมี</b>',
'อายุ 52 ปี หมดระดู ถุงน้ำใสช่องเดียวผนังเรียบ 4 cm CA-125 ปกติ → <b>ติดตามด้วย US ไม่ต้องรีบผ่า</b>'])
k='MDCU77|RoD|Long 2'
Q(k,
trap='ห้ามเด็ดขาดคือ<b>ตรวจภายในด้วยนิ้วหรือ PR</b> ก่อนรู้ตำแหน่งรก · เลือดหยุดแล้วเลย<b>ลืม steroid และจองเลือด</b> ทั้งที่ 31 สัปดาห์และเลือดออกซ้ำได้ · ให้ tocolysis ทั้งที่ไม่คงที่หรือสงสัย abruption · วางแผนชักนำคลอด ทั้งที่รกคลุม os ต้อง C/S · ลืม <b>Rh/anti-D</b>, บอกความเสี่ยงรกเกาะลึก, pelvic rest, ทำหมัน และแจ้งกุมารแพทย์',
summary=[
'แกนของเคส: <b>เลือดออกครึ่งหลังแบบไม่ปวด + US รกคลุม internal os</b> = placenta previa · ปัจจัยเสี่ยงคือ grand multipara และอายุ ≥ 35 ปี',
'รับไว้: IV, CBC, <b>group match LPRC 2–4 ยูนิต</b>, Rh, TAS/TVS, NST · ห้าม PV ด้วยนิ้วและ PR',
'RTCOG OB 67-035 (2567): steroid 24–33<sup>+6</sup> สัปดาห์ เช่น <b>dexamethasone 6 mg IM q12h × 4</b> · MgSO<sub>4</sub> ถ้าจะคลอดก่อน 32 สัปดาห์',
'Nifedipine 10 mg <b>เฉพาะเมื่อหดรัดตัวและแม่ลูกคงที่</b> · Rh ลบให้ anti-D',
'<b>Emergency C/S</b> เมื่อเลือดออกมาก ไม่คงที่ หรือ FHR ผิดปกติ',
'เลือดหยุดและคงที่ → กลับบ้านได้ นัด <b>elective C/S 36–37<sup>+6</sup> สัปดาห์</b> (ACOG CO 831) · ไฟล์ 37 สัปดาห์',
'หา accreta: RTCOG OB 67-037 (2567) เคย C/S 1 ครั้ง + previa <b>เสี่ยงราว 3%</b> · สงสัยให้คลอด 34–35<sup>+6</sup> สัปดาห์'],
opinion='เห็นด้วยกับไฟล์เกือบทั้งหมด <b>ความมั่นใจสูง</b> · ที่ปรับ: US เห็นรกคลุม os แล้วจึงเขียน <b>placenta previa ไม่ใช่ suspected</b> และใส่ breech ด้วย · เติม Rh/anti-D, MgSO<sub>4</sub>, การหา accreta · เวลาคลอดไฟล์ 37 สัปดาห์อยู่ในช่วง ACOG CO 831 (36–37<sup>+6</sup>) <b>ไม่ขัดกัน</b> · bed rest เขียนตามไฟล์ได้แต่หลักฐานว่าช่วยมีจำกัด · คะแนนจริงของแต่ละส่วนไม่ทราบ',
mnemonic='<b>"Where IS FARMER"</b> — Where, Investigation, Set OR, Food/fluid, Activity, Record, Medication, Extra Rescue',
variants=[
'33 สัปดาห์ เลือดออกร่วมกับปวดท้องตลอดเวลา มดลูกแข็งกดเจ็บ → <b>placental abruption ไม่ให้ tocolysis</b>',
'Previa เคย C/S 2 ครั้ง US มี lacunae → <b>placenta accreta spectrum วางแผน cesarean hysterectomy โดยไม่ดึงรก</b>',
'20 สัปดาห์ ตรวจพบรกคลุม os ไม่มีเลือดออก → <b>TVS ซ้ำราว 32 สัปดาห์ ส่วนใหญ่รกพ้น os</b>',
'น้ำแตกแล้วเลือดออกทันที FHR เป็น sinusoidal แม่ปกติ → <b>vasa previa ทำ C/S ฉุกเฉิน</b>'])
S('MDCU77|RoD|Long 2#2',exp='<ul><li><b>หลักการจัดการ placenta previa ที่มี APH</b>: (1) ประเมินและแก้ hemodynamic (IV, เลือด) (2) ประเมิน fetal status (3) ห้ามตรวจ digital PV — ตรวจ speculum อย่างระมัดระวังเฉพาะเมื่อจำเป็นเพื่อ exclude local cause (4) conservative management ถ้าเลือดหยุด/ mother-fetus stable และ GA &lt; 36–37 wk เพื่อยืดอายุครรภ์ (5) เร่งคลอดทาง C/S เมื่อเลือดออกมาก/ ไม่คงที่ หรือ GA ถึง</li><li><b>Dexamethasone 6 mg IM q12h × 4</b> (RTCOG OB 67-035 ปี 2567: 24–33<sup>+6</sup> wk; ผู้ป่วยอายุ 31 wk มีโอกาสคลอดก่อนกำหนด) · ใช้ MgSO<sub>4</sub> neuroprotection ถ้าคลอดก่อน 32 wk (4 g IV loading, 1 g/h)</li><li><b>Nifedipine</b> (CCB tocolytic) ตามไฟล์: 10 mg q15 min × 3 แล้ว 10 mg q6h ถ้ามี contraction (ตามไฟล์ "ถ้ามีอาการเจ็บครรภ์คลอด") · ไม่ให้ถ้า BP ต่ำ/ เลือดออกมากไม่คงที่/ สงสัย abruption · ระวัง hypotension</li><li><b>Blood</b>: group match LPRC 2–4 unit (ไฟล์) · ถ้าเลือดออกมาก: massive transfusion protocol, tranexamic acid ได้</li><li><b>Mode/ timing</b>: Previa ต้อง <b>C/S</b> เสมอ (placenta cover os); ที่นี่มี <b>breech</b> ด้วยจึงยิ่งเป็นข้อบ่งชี้ · elective C/S ไฟล์ = 37 wk (ACOG CO 831 (2021) ซึ่งเป็นฉบับปัจจุบันแทน CO 764: 36 0/7–37 6/7 wk สำหรับ previa ไม่ซับซ้อน; 34 0/7–35 6/7 wk ถ้าสงสัย accreta spectrum ตรงกับ ACOG OCC 7 (2018) และ RTCOG OB 67-037 (2567)) · ผู้ป่วย grand multipara + previa เสี่ยง PPH สูง (atony + placental bed bleeding) — เตรียม uterotonic, balloon tamponade/ B-Lynch, hysterectomy</li><li><b>Placenta accreta spectrum</b>: รกเกาะด้านหน้า/ เคยผ่าตัดมดลูก → US/ MRI หา accreta, เตรียม hysterectomy (ไฟล์: "placenta adherens ... อาจต้องตัดมดลูก") · <b>ทำหมัน</b> ขณะผ่า C/S (ต้องให้คำปรึกษาและยินยอม)</li><li><b>Where IS FARMER</b> (Siriraj) = สูตรจำหัวข้อ order/ plan: Where (ที่ไหน ER/ward/ห้องคลอด), Investigation, Set OR/procedure, Food &amp; fluid, Activity, Record (V/S, I/O, observe), Medication, Extra rescue (consult/ notify ped) — ใช้เป็นโครงเขียนคำตอบ management</li></ul>')
save('patch_sa_c3b')
