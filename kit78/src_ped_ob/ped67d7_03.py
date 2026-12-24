from _save import save,mkap
K=lambda n:'MDCU67|RoD|'+n
P={}
P[K('GI5')]=dict(
interp='เด็ก 5 ปีติดเชื้อจากแม่ <b>HBsAg และ HBeAg บวก HBV DNA สูงมาก แต่ ALT ปกติตลอด</b> = ไวรัสมากแต่ภูมิยังไม่โจมตีตับ — ถามว่าอยู่ระยะใดของ chronic HBV',
why='HBV ไม่ได้ทำลายเซลล์ตับโดยตรง ความเสียหายเกิดจาก <b>T cell ที่มาโจมตีเซลล์ติดเชื้อ</b> ทารกที่ติดจากแม่มีภูมิที่ยังทนต่อไวรัส เชื้อจึงเพิ่มจำนวนเต็มที่ <b>HBeAg บวก DNA มักเกิน 10 ล้าน IU/mL</b> แต่ ALT ปกติและชิ้นเนื้ออักเสบน้อย ระยะนี้อยู่ได้ <b>10–30 ปี</b> แล้วจึงเข้าสู่ระยะที่ ALT สูง ช่วงนี้ยาทำให้เกิด HBeAg seroconversion ได้น้อย จึงติดตามเป็นหลัก · ตรงคีย์ในไฟล์ตอบ A <b>"immunotolerant phase"</b> จากโจทย์เดิมที่จดว่า LFT ปกติ ส่วนผลเลือดเว็บเรียบเรียงใหม่เพราะต้นฉบับขัดกันเอง',
wrong=dict(
B='Precore mutant หยุดสร้าง HBeAg แต่ไวรัสยังเพิ่มจำนวน จึงต้องพบ <b>HBeAg ลบ</b> ซึ่งตรงข้ามกับที่นี่ — จะถูกถ้าเป็นชาย 42 ปี <b>HBeAg ลบ anti-HBe บวก DNA 200,000 IU/mL</b> ALT ขึ้น ๆ ลง ๆ',
C='Immune-active คือช่วงที่ภูมิโจมตีตับ <b>ALT สูงค้าง</b>และชิ้นเนื้ออักเสบ — จะถูกถ้าเป็นเด็ก 12 ปี HBeAg บวก DNA 5 ล้าน IU/mL และ <b>ALT 120 U/L ติดต่อกันเกิน 6 เดือน</b> ซึ่งต้องพิจารณารักษา',
D='Inactive carrier ALT ปกติเหมือนกัน แต่<b>ไวรัสต้องน้อย</b>และ HBeAg หายไปแล้ว — จะถูกถ้าเป็นหญิง 25 ปี HBsAg บวก <b>HBeAg ลบ anti-HBe บวก DNA 300 IU/mL</b> และ ALT ปกติหลายครั้ง',
E='หายจากการติดเชื้อต้อง<b>ไม่มี HBsAg แล้ว</b> เหลือแต่ภูมิ — จะถูกถ้าเป็นชาย 30 ปีเคยเหลืองตอนวัยรุ่น ตรวจพบ <b>HBsAg ลบ anti-HBs บวก และ anti-HBc total บวก</b> พร้อม ALT ปกติ'),
trap='เห็น <b>ALT ปกติ</b> แล้วตอบ inactive carrier ทันที — สองระยะนี้ ALT ปกติเหมือนกัน ต้องดู <b>HBeAg กับ DNA</b>: บวกและสูงมากคือ tolerant ส่วนลบและต่ำกว่า 2,000 IU/mL คือ inactive',
summary=[
'อ่านระยะด้วยสามตัว: <b>HBeAg (บวก/ลบ) · HBV DNA (สูง/ต่ำ) · ALT (ปกติ/สูง)</b> และต้องติดตามหลายครั้ง',
'สี่ระยะ: <b>tolerant (e+ ALT ปกติ) → active (e+ ALT สูง) → inactive (e– DNA ต่ำ) → e– hepatitis (DNA และ ALT สูง)</b>',
'ชื่อใหม่ของ EASL: tolerant = <b>HBeAg-positive chronic infection</b> ส่วน active = HBeAg-positive chronic hepatitis',
'เสี่ยงเรื้อรังตามอายุที่ติด: <b>แรกเกิดราว 90% · 1–5 ปี 25–50% · ผู้ใหญ่ &lt;5%</b> จึงต้องป้องกันตั้งแต่ห้องคลอด',
'ทารกจากแม่ HBsAg บวก: <b>HBIG 0.5 mL + วัคซีนเข็มแรกภายใน 12 ชั่วโมง</b> แล้วตรวจ HBsAg และ anti-HBs ที่ 9–12 เดือน',
'ติดตามระยะ tolerant: <b>ALT, HBeAg และ DNA ทุก 6–12 เดือน</b> เมื่อ ALT เริ่มสูงค้างจึงประเมินการรักษา',
'ดูแลร่วม: <b>วัคซีน hepatitis A ตรวจคนในบ้าน</b> และไปโรงเรียนได้ตามปกติ ไม่ต้องแยกเด็กหรือแยกจานชาม'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูงตามโจทย์บนเว็บ</b> — ต้นฉบับจดทั้ง HBsAg และ anti-HBs บวก กับ <b>HBcAg ซึ่งปกติไม่ตรวจในเลือด</b> เว็บจึงเปลี่ยนเป็น HBeAg ตัด anti-HBs และเติม DNA ช้อย chronic hepatitis B เดิมกว้างเกินจนซ้อนกับ A จึงปรับเป็นชื่อระยะ',
mnemonic='<b>"e บวก DNA ล้น ALT เงียบ = Tolerant · e ลบ DNA น้อย ALT เงียบ = Inactive"</b>',
guide='AASLD 2018 Hepatitis B Guidance; EASL Clinical Practice Guidelines on HBV infection (2017, 2025); AAP Red Book 2024–2027 (Hepatitis B)',
variants=[
'ทารกแม่ HBsAg บวก ตรวจที่ 9 เดือน HBsAg ลบ anti-HBs 3 mIU/mL → <b>ฉีดวัคซีนซ้ำ 1 เข็มหรือครบชุดแล้วตรวจใหม่</b>',
'ผลเลือด เด็ก HBsAg ลบ anti-HBc ลบ anti-HBs 200 mIU/mL → <b>มีภูมิจากวัคซีน ไม่เคยติดเชื้อ</b>',
'หญิงตั้งครรภ์ 28 สัปดาห์ HBeAg บวก DNA 10 ล้าน IU/mL → <b>tenofovir ลดการติดสู่ลูก ร่วมกับ HBIG และวัคซีน</b>',
'วัยรุ่นตาเหลือง ALT 1,800 HBsAg บวก anti-HBc IgM บวก → <b>acute hepatitis B รักษาประคับประคอง</b>'])
P[K('GI6')]=dict(
interp='เด็กวัยเรียน<b>เหลืองและบวม 1 เดือน ม้ามโต ALP ต่ำ TB/DB 16/5 แต่ AST/ALT แค่ 140/100</b> = โรคตับเรื้อรังที่มี hemolysis ร่วม ชี้ <b>Wilson disease</b> — ถามสิ่งที่ต้องส่งตรวจ',
why='TB 16 แต่ DB 5 แปลว่ามี <b>indirect ราว 11</b> จากเม็ดเลือดแดงแตก ส่วนบวมและม้ามโตบอกว่า albumin ต่ำและ portal pressure สูง AST/ALT สูงเล็กน้อย<b>ไม่สมกับความเหลือง</b> และ <b>ALP ต่ำ</b> ทั้งที่เด็กกำลังโตควรสูง ชุดนี้ชี้ Wilson: ATP7B เสีย ทองแดงคั่งในตับแล้วทะลักสู่เลือดจนเม็ดเลือดแดงแตก จึงส่ง <b>urine copper 24 ชั่วโมง</b> (&gt;100 µg เข้าได้ เด็ก &gt;40 น่าสงสัย) คู่กับ ceruloplasmin และ slit lamp หา KF ring · ตรงคีย์ในไฟล์ตอบ A <b>"urine copper"</b> จากโจทย์ที่จด ALP ต่ำและตับไม่โต',
wrong=dict(
B='Anti-HBc IgM บอก<b>การติดเชื้อ HBV ระยะเฉียบพลัน</b> ซึ่ง ALT มักสูงหลักพันและตับโตกดเจ็บ — จะถูกถ้าเป็นวัยรุ่นเหลืองมา 5 วัน คลื่นไส้ เบื่ออาหาร <b>ALT 1,900 U/L</b> และเพิ่งสักด้วยเข็มไม่สะอาด',
C='HBsAg หา HBV ได้ และควรส่งเป็นพื้นฐานของโรคตับ แต่อธิบาย <b>ALP ต่ำกับ hemolysis</b> ไม่ได้ — จะถูกถ้าเป็นเด็ก 8 ปี<b>แม่เป็นพาหะ HBV ไม่เคยได้วัคซีนหรือ HBIG</b> ตรวจพบ ALT 90 โดยไม่เหลือง',
D='DAT ช่วยแยก hemolysis แต่ใน Wilson จะ<b>ให้ผลลบ</b> และตรวจอย่างเดียวไม่บอกโรคตับ — จะถูกถ้าเป็นเด็ก 6 ปีซีดเหลืองเร็วหลังเป็นหวัด <b>Hb 5 มี spherocyte AST/ALT เกือบปกติ</b> ไม่บวม',
E='ANA ใช้หา <b>autoimmune hepatitis</b> แต่ titer ต่ำพบใน Wilson ได้ จึงหลอกได้ — จะถูกถ้าเป็นเด็กหญิง 13 ปีเหลือง <b>ALT 850 IgG สูง</b> ประจำเดือนขาด และแม่เป็น autoimmune thyroiditis'),
trap='เห็นเหลืองแล้วไล่ส่ง <b>hepatitis B</b> หรือเห็น indirect สูงแล้วคิดแค่ hemolysis — ให้มองทั้งชุด: <b>เหลืองมาก + ALP ต่ำ + เอนไซม์ตับสูงนิดเดียว + ม้ามโต</b> ในเด็กเกิน 3 ปี = Wilson จนกว่าจะพิสูจน์ได้',
summary=[
'คิดถึง Wilson ในเด็ก <b>&gt;3 ปีที่มีโรคตับไม่ทราบสาเหตุ</b> โดยเฉพาะเมื่อมี DAT-negative hemolysis ร่วม',
'Acute liver failure จาก Wilson: <b>ALP/total bilirubin &lt;4 และ AST/ALT &gt;2.2</b> ช่วยชี้ แต่ในเด็กแม่นน้อยกว่าผู้ใหญ่',
'ตรวจชุดแรก: <b>ceruloplasmin (&lt;20 mg/dL), urine Cu 24 ชั่วโมง, slit lamp</b> แล้วรวมเป็น Leipzig score ≥4',
'Urine copper <b>สูงได้ใน autoimmune hepatitis และน้ำดีคั่งเรื้อรัง</b> จึงต้องแปลร่วมกับ ceruloplasmin และยีน ATP7B',
'ตับไม่โตไม่ได้แปลว่าตับดี: <b>ตับแข็งแล้วหดเล็ก</b> ส่วนม้ามโตกับเกล็ดเลือดต่ำบอก portal hypertension',
'รักษา: <b>D-penicillamine + pyridoxine หรือ trientine</b> เลี่ยงตับสัตว์และหอย และต้องกินยาตลอดชีวิต',
'ตับวายที่มี<b>ซึมจาก encephalopathy</b> ยาขับทองแดงมักไม่ทัน ให้ส่งศูนย์ปลูกถ่ายตับทันที; พี่น้องต้องคัดกรองทุกคน'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ALP ต่ำกับ indirect bilirubin สูงในโรคตับชี้ Wilson ตรงกับ MDCU67 RoB และ MDCU69 RoC ข้อสังเกตคือ <b>AST/ALT ที่นี่ 1.4 ไม่ถึง 2.2</b> และของจริงควรส่ง DAT, HBsAg และ ANA ไปพร้อมกัน',
mnemonic='<b>"เหลืองล้น ALP ต่ำ เม็ดแดงแตก Coombs ลบ = Wilson → ฉี่หาทองแดง"</b>',
guide='AASLD 2022 Practice Guidance on Wilson Disease; ESPGHAN Position Paper: Wilson Disease in Children (2018); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก 11 ปีเหลือง ซึม INR 4 DAT ลบ ALP 25 bilirubin 30 → <b>fulminant Wilson ส่งปลูกถ่ายตับด่วน</b>',
'น้องสาว 6 ปีของเด็ก Wilson ไม่มีอาการ → <b>คัดกรอง ceruloplasmin, urine Cu, slit lamp หรือยีน ATP7B</b>',
'เด็ก Wilson กิน D-penicillamine แล้วบวม โปรตีนในปัสสาวะ 4+ → <b>nephrotic จากยา เปลี่ยนเป็น trientine</b>',
'วัยรุ่นหญิงโรคตับ IgG 2 เท่า anti-smooth muscle บวก interface hepatitis → <b>prednisolone ± azathioprine</b>'])
P[K('GI7')]=dict(
interp='ทารก 8 เดือน<b>ไข้สูง ชัก อาเจียน ถ่ายเป็นมูกเลือด และอุจจาระมี RBC กับ WBC จำนวนมาก</b> = bacillary dysentery — ถามเชื้อหรือโรคที่อธิบายได้ครบทั้งลำไส้และการชัก',
why='Shigella บุกเข้าเซลล์เยื่อบุ<b>ลำไส้ใหญ่</b> กระจายจากเซลล์สู่เซลล์และกระตุ้นการอักเสบรุนแรง จึงได้แผลตื้น <b>มูกเลือด และ WBC เต็มอุจจาระ</b> พร้อมไข้สูง เชื้อเพียง 10–100 ตัวก็ติดได้ อาการชักพบได้บ่อยในเด็กเล็ก เกี่ยวกับ<b>ไข้สูง hyponatremia หรือ hypoglycemia</b> และเกิดได้แม้เชื้อไม่สร้าง Shiga toxin ยืนยันด้วย stool culture หรือ PCR แล้วให้ <b>azithromycin หรือ ceftriaxone</b> ตามความไว โดยไม่ต้องรอผลถ้าป่วยหนัก · ตรงคีย์ในไฟล์ตอบ A <b>"shigellosis"</b> โดยเว็บเพียงแปลโจทย์เป็นอังกฤษ',
wrong=dict(
B='Meckel ทำให้เลือดออกจากแผลของเยื่อบุกระเพาะผิดที่ <b>ไม่มีไข้และไม่มี WBC</b> — จะถูกถ้าเป็นเด็กชาย 2 ปี<b>ถ่ายเลือดแดงคล้ำจำนวนมากโดยไม่ปวดท้อง</b> ซีดเร็ว แต่ยังเล่นได้และไม่ถ่ายเหลว',
C='Intussusception ถ่ายมูกเลือดและอาเจียนได้ แต่มัก<b>ไม่มีไข้สูงตั้งแต่แรกและไม่มี WBC มาก</b> — จะถูกถ้าเป็นทารก 8 เดือน<b>ร้องงอขาเป็นพัก ๆ สลับซึม คลำก้อนที่ท้องขวาบน</b> ultrasound เห็น target sign',
D='V. cholerae หลั่ง toxin โดยไม่บุกเยื่อบุ อุจจาระจึงเป็น<b>น้ำซาวข้าว ไม่มีเลือดหรือ WBC</b> และมักไม่มีไข้ — จะถูกถ้าเป็นเด็ก 4 ปีในพื้นที่ระบาด <b>ถ่ายน้ำปริมาณมากจนช็อก</b>ภายในไม่กี่ชั่วโมง',
E='Amebiasis ถ่ายมูกเลือดได้ แต่<b>ค่อยเป็นค่อยไป ไข้ต่ำ และเห็น WBC น้อย</b> เพราะเชื้อย่อยเม็ดเลือดขาว — จะถูกถ้าเป็นเด็ก 7 ปีถ่ายมูกเลือด 2 สัปดาห์ ตรวจพบ <b>trophozoite ที่กิน RBC</b>'),
trap='เห็น<b>ทารก + อาเจียน + มูกเลือด</b> แล้วเลือก intussusception — ตัวแยกคือ<b>ไข้สูงกับ WBC จำนวนมาก</b> ซึ่งบอกว่าเป็นการติดเชื้อรุกล้ำ แต่ถ้าร้องเป็นพักหรือคลำก้อนได้ต้องทำ ultrasound ด้วย',
summary=[
'<b>ไข้สูง + ชัก + มูกเลือด = Shigella</b> จนกว่าจะพิสูจน์เป็นอื่น เชื้ออื่นที่คล้ายคือ Salmonella และ Campylobacter',
'เด็กไข้และชักต้องตรวจ <b>glucose, Na และประเมิน meningitis</b> ทำ LP เมื่อซึม คอแข็ง หรือกระหม่อมโป่ง',
'ยา: <b>azithromycin 3–5 วัน หรือ ceftriaxone</b> เมื่อป่วยหนัก เลือกตามความไว เพราะเชื้อดื้อยาเพิ่มขึ้นมาก',
'ร่วมกับ <b>ORS, กินนมต่อ และ zinc 10–14 วัน</b> ห้าม loperamide เพราะเชื้อค้างและเสี่ยง toxic megacolon',
'ภาวะแทรกซ้อน: <b>HUS จาก S. dysenteriae type 1, rectal prolapse, encephalopathy, reactive arthritis</b>',
'ถ้าสงสัย <b>EHEC (เลือดมาก ไข้ต่ำหรือไม่มีไข้)</b> ให้ชะลอยาปฏิชีวนะและเฝ้าดู Hb, platelet, creatinine',
'ป้องกัน: <b>ล้างมือด้วยสบู่ และหยุดไปสถานรับเลี้ยงเด็ก</b> จนไม่ถ่ายเหลวและทำตามเกณฑ์สาธารณสุขของพื้นที่'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูง</b> — ไข้สูง ชัก และ WBC มากไปทางเดียวกันหมด ช้อยไม่มี Salmonella ซึ่งพบบ่อยกว่าในทารกไทยและ<b>แยกจากอาการอย่างเดียวไม่ได้</b> ของจริงจึงต้องส่ง stool culture ก่อนสรุปเชื้อ',
mnemonic='<b>"Shigella = ไข้ ชัก มูกเลือด WBC เต็ม · Cholera = น้ำซาวข้าว ไม่มีไข้"</b>',
guide='IDSA Clinical Practice Guidelines for Infectious Diarrhea (2017); AAP Red Book 2024–2027 (Shigella Infections); Nelson Textbook of Pediatrics 22nd ed.',
variants=[
'เด็ก 4 ปีถ่ายเป็นเลือดหลังกินเนื้อบดไม่สุก 6 วันต่อมาซีด เกล็ดเลือดต่ำ ปัสสาวะน้อย → <b>HUS จาก EHEC</b>',
'เด็ก 6 ปีถ่ายมูกเลือดหลังได้ amoxicillin-clavulanate 10 วัน → <b>ตรวจ C. difficile toxin และหยุดยาเดิม</b>',
'ทารก 2 เดือนกินนมแม่ มูกเลือดปนเล็กน้อย ไม่มีไข้ โตดี → <b>food protein-induced allergic proctocolitis</b>',
'เด็ก sickle cell ถ่ายเหลวมีไข้ แล้วปวดหน้าแข้งไม่ยอมเดิน → <b>Salmonella osteomyelitis</b>'])
P[K('GI8')]=dict(
interp='เด็ก <b>biliary atresia ที่ Kasai ไม่สำเร็จ PT และ aPTT ยาว แต่กลับปกติหลังฉีด vitamin K</b> — ถามสาเหตุ โดยผลหลังให้ยาเป็นตัวแยกระหว่างดูดซึมไม่ได้กับตับสร้างไม่ไหว',
why='Vitamin K ละลายในไขมัน ต้องมี<b>น้ำดีในลำไส้</b>จึงดูดซึมได้ เมื่อ Kasai ไม่สำเร็จน้ำดีไม่ลงลำไส้ จึงขาด vitamin K ทำให้ตับเติม gamma-carboxyl ให้ <b>factor II, VII, IX, X</b> ไม่ได้ PT ยาวก่อนเพราะ factor VII half-life สั้นสุด แล้ว aPTT จึงยาวตาม การฉีดยาข้ามลำไส้ ถ้าตับยังสร้างโปรตีนได้ <b>PT จะดีขึ้นใน 6–24 ชั่วโมง</b> ถ้าไม่ดีขึ้นแปลว่าตับสังเคราะห์ไม่ไหวและควรประเมินปลูกถ่ายตับ · ตรงคีย์ในไฟล์ตอบ A <b>"Vitamin K deficiency"</b> ส่วนผลหลังให้ vitamin K เว็บเติมเองเพื่อให้ตัดตับวายได้',
wrong=dict(
B='ตับวายทำให้ PT/aPTT ยาวได้จริงและพบใน biliary atresia ระยะท้าย แต่<b>ฉีด vitamin K แล้วไม่ดีขึ้น</b> — จะถูกถ้าเป็นเด็ก 14 เดือนหลัง Kasai ล้มเหลว มี ascites albumin 1.9 <b>INR 2.6 เท่าเดิมหลัง vitamin K</b>',
C='DIC ใช้ทั้ง factor, fibrinogen และเกล็ดเลือดจนหมด <b>vitamin K แก้ไม่ได้</b> — จะถูกถ้าเป็นเด็กหลัง Kasai ที่มี cholangitis ช็อกจากเชื้อ เลือดซึมทุกรอยเจาะ <b>platelet 30,000 fibrinogen ต่ำ D-dimer สูง</b>',
D='Factor XII อยู่ใน intrinsic pathway จึงทำให้ <b>aPTT ยาวอย่างเดียว PT ปกติ</b> และไม่ทำให้เลือดออก — จะถูกถ้าเป็นเด็ก 5 ปีแข็งแรง ตรวจก่อนผ่าตัดพบ <b>aPTT 90 วินาที PT ปกติ</b> ไม่เคยเลือดออก',
E='Heparin ปนมักทำให้ <b>aPTT และ thrombin time ยาวเด่น</b> และไม่เกี่ยวกับ vitamin K — จะถูกถ้าเป็นเด็กที่<b>ดูดเลือดจากสายที่ล็อกด้วย heparin</b> aPTT ยาวมาก แต่เจาะซ้ำจากเส้นอื่นแล้วปกติ'),
trap='เห็น <b>biliary atresia + failed Kasai</b> แล้วตอบตับวายทันที — ให้ดู<b>ผลหลังฉีด vitamin K</b> ก่อน แก้ได้คือขาด vitamin K แก้ไม่ได้คือตับสร้างไม่ไหว และเด็กคนเดียวกันอาจมีทั้งสองอย่างในระยะท้าย',
summary=[
'กฎแยก: <b>INR ดีขึ้นหลัง vitamin K ฉีด = ดูดซึมไม่ได้ · ไม่ดีขึ้น = ตับสังเคราะห์ไม่ไหว</b> จึงควรลองฉีดก่อนตัดสิน',
'Factor ช่วยแยก: <b>factor V ปกติในขาด vitamin K แต่ต่ำในตับวาย</b> ส่วน factor VIII ต่ำใน DIC แต่ไม่ต่ำในตับวาย',
'ฉีดทาง <b>IV ช้า ๆ</b> ไม่ใช้ยากินในรายน้ำดีคั่งมาก และเลี่ยง IM เมื่อ INR ยาว เพราะเสี่ยงก้อนเลือดในกล้ามเนื้อ',
'น้ำดีคั่งต้องเสริม <b>vitamin A, D, E, K และนมที่มี MCT</b> เพราะ MCT ดูดซึมได้โดยไม่ต้องใช้น้ำดี',
'ขาดตัวอื่นที่พบร่วม: <b>E = เดินเซ reflex หาย · D = rickets กระดูกหัก · A = ตาแห้ง มองกลางคืนไม่ชัด</b>',
'ทารกเหลืองที่<b>เลือดออกในสมองหรือสะดือเลือดซึม</b> ให้ vitamin K ทันทีและหา cholestasis แม้เคยฉีดตอนแรกเกิด',
'Kasai สำเร็จดูจาก <b>bilirubin &lt;2 mg/dL ภายใน 3 เดือน</b> ถ้าไม่ถึงให้ส่งประเมินปลูกถ่ายตับตั้งแต่เนิ่น ๆ'],
opinion='เห็นด้วยกับคีย์ A <b>ความมั่นใจสูงตามโจทย์บนเว็บ</b> — PT/aPTT แก้ได้ด้วย vitamin K ตัดตับวายเดี่ยว ๆ ออก แต่ต้นฉบับ<b>ไม่ได้บอกผลหลังให้ยา</b>และมีช้อยเดียว ถ้าไม่มีข้อมูลนี้ B ก็เป็นไปได้ เพราะ failed Kasai ลงเอยด้วยตับแข็ง',
mnemonic='<b>"ฉีด K แล้วหาย = ขาด K · ฉีด K แล้วเฉย = ตับไม่ไหว"</b>',
guide='Nelson Textbook of Pediatrics 22nd ed. (Cholestasis; Vitamin K deficiency); NASPGHAN/ESPGHAN Guideline for the Evaluation of Cholestatic Jaundice in Infants (2017)',
variants=[
'ทารก 6 สัปดาห์กินนมแม่ ไม่ได้ vitamin K แรกเกิด ซึม ชัก กระหม่อมโป่ง → <b>late VKDB ให้ vitamin K IV และ FFP</b>',
'เด็ก cholestasis เรื้อรัง เดินเซ ไม่มี ankle jerk → <b>ขาด vitamin E ให้ชนิดละลายน้ำ (TPGS)</b>',
'เด็กหลัง Kasai มีไข้ เหลืองมากขึ้น อุจจาระซีดลง → <b>ascending cholangitis เพาะเลือดแล้วให้ยาปฏิชีวนะ IV</b>',
'เด็ก cystic fibrosis ช้ำง่าย PT ยาว platelet ปกติ → <b>ขาด vitamin K จากตับอ่อนหลั่งเอนไซม์ไม่พอ</b>'])
save(P,'data_ped','zq67D7_03')
